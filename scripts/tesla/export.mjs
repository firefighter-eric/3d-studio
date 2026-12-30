import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { createHash } from 'node:crypto'
import { createModelIO } from '../assets/gltf.ts'
import { packGlb, usesLegacyDraco } from '../assets/meshopt.mjs'
import { dedup, draco as dracoCompression, getBounds, prune, weld } from '@gltf-transform/functions'
import sharp from 'sharp'
import { TESLA, isTesla } from '../../src/tesla/products.ts'
import { archiveIntermediate } from '../assets/archive.mjs'

const mac = '/Applications/Blender.app/Contents/MacOS/Blender'
const blender = process.env.BLENDER_PATH || (existsSync(mac) ? mac : 'blender')
const io = await createModelIO({ encodeDraco: true })
const master = process.argv.includes('--master')
const requested = process.argv.slice(2).filter(arg => arg !== '--master')
if (master && (requested.length !== 1 || requested[0] !== 'tesla-model-3')) {
  throw new Error('Use --master tesla-model-3 for the high-density Blender file')
}
for (const id of requested) if (!isTesla(id)) throw new Error('Unknown vehicle ' + id)
const path = 'src/tesla/manifest.json'
const manifest = requested.length && existsSync(path) ? JSON.parse(await readFile(path, 'utf8')) : {}
await mkdir('public/models/tesla', { recursive: true })
const run = (script, ...args) => execFileSync(blender, ['-b', '--factory-startup', '--python-exit-code', '1',
  '-P', script, '--', ...args], { stdio: 'inherit' })
for (const spec of TESLA) {
  const { id } = spec
  if (requested.length && !requested.includes(id)) continue
  const target = 'public/models/tesla/' + id
  const base = 'output/tesla/' + id
  if (!existsSync(base + '-guides.blend')) throw new Error('Run the prepared ' + id + ' guide script in Blender MCP first')
  if (master) {
    run('scripts/tesla/studio.py', '--master', JSON.stringify(spec))
    continue
  }
  run('scripts/tesla/studio.py', JSON.stringify(spec))
  const doc = await io.read(base + '.glb')
  doc.getRoot().getAsset().copyright = '3D Studio exterior study. Tesla vehicle designs and marks belong to Tesla.'
  // Spend more time on connectivity compression for the million-triangle
  // sedan. Retain the same position and normal precision as the other cars.
  const speed = id === 'tesla-model-3' ? 3 : 5
  await doc.transform(weld(), dedup(), prune())
  if (usesLegacyDraco('tesla/' + id)) await doc.transform(dracoCompression({
    quantizePosition: 16, quantizeNormal: 12, encodeSpeed: speed, decodeSpeed: speed,
  }))
  const bytes = await packGlb(await io.writeBinary(doc))
  await writeFile(target + '.glb', bytes)
  const root = (await io.readBinary(bytes)).getRoot()
  const { min, max } = getBounds(root.listScenes()[0])
  const draws = root.listNodes().flatMap(n => n.getMesh()?.listPrimitives() || [])
  manifest[id] = {
    bytes: bytes.length, sha256: createHash('sha256').update(bytes).digest('hex'),
    boundsMetres: max.map((v, i) => v - min[i]), draws: draws.length,
    triangles: draws.reduce((sum, p) => sum + p.getIndices().getCount() / 3, 0),
  }
  run('scripts/render-glb-preview.py', '--input', target + '.glb', '--output', base + '.png',
    '--width', '1350', '--height', '900', '--fill', '1.02', '--fov', '21',
    '--azimuth', '50', '--elevation', '12', '--exposure', '.55', '--samples', '24')
  await sharp(base + '.png').resize(900, 600).webp({ quality: 96 }).toFile(target + '.webp')
}
if (!master) {
  await writeFile(path, JSON.stringify(manifest, null, 2) + '\n')
  for (const { id } of TESLA) {
    if (!requested.length || requested.includes(id)) await archiveIntermediate(`output/tesla/${id}.glb`)
  }
}
