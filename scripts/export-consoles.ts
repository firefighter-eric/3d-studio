import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { createModelIO } from './assets/gltf.ts'
import { packGlb, usesLegacyDraco } from './assets/meshopt.mjs'
import { dedup, draco, getBounds, prune, weld } from '@gltf-transform/functions'
import sharp from 'sharp'
import { CONSOLE_PRODUCTS } from '../src/consoles/products.ts'
import { archiveIntermediate } from './assets/archive.mjs'

const io = await createModelIO({ encodeDraco: true })
const only = process.argv[2]
if (only && !CONSOLE_PRODUCTS.some(p => p.id === only)) throw new Error(`Unknown console: ${only}`)
const manifestFile = 'src/consoles/manifest.json'
const manifest: Record<string, unknown> = only ? JSON.parse(await readFile(manifestFile, 'utf8')) : {}

async function source(id: typeof CONSOLE_PRODUCTS[number]['id']) {
  const mac = '/Applications/Blender.app/Contents/MacOS/Blender'
  const blender = process.env.BLENDER_PATH || (existsSync(mac) ? mac : 'blender')
  const dir = 'output/consoles'
  await mkdir(dir, { recursive: true })
  await sharp(`scripts/${id.slice(id.indexOf('-') + 1)}-io.svg`).png().toFile(`${dir}/${id}-io.png`)
  execFileSync(blender, ['--background', '--factory-startup', '--python-exit-code', '1',
    '--python', id.startsWith('sony-') ? 'scripts/build-ps5.py' : 'scripts/build-xbox.py', '--', dir, id], { stdio: 'inherit' })
  const doc = await io.read(`${dir}/${id}.glb`)
  // Preserve the original embedded texture name when regenerating the Pro.
  if (id === 'sony-ps5-pro') doc.getRoot().listTextures()[0].setName('ps5-pro-io')
  return doc
}

await mkdir('public/models/consoles', { recursive: true })
for (const product of CONSOLE_PRODUCTS) {
  if (only && product.id !== only) continue
  const document = await source(product.id)
  document.getRoot().getAsset().copyright = `Original exterior reconstruction by 3D Studio. ${product.brandName} product designs and trademarks belong to their respective owners. Not an official CAD model.`
  document.getRoot().listScenes()[0].setName(product.name)
  await document.transform(weld(), dedup(), prune({ keepLeaves: true, keepAttributes: true }))
  if (usesLegacyDraco('consoles/' + product.id)) await document.transform(draco({ quantizePosition: 16, quantizeNormal: 12, quantizeTexcoord: 14 }))
  const bounds = getBounds(document.getRoot().listScenes()[0])
  let triangles = 0, meshes = 0
  for (const node of document.getRoot().listNodes()) for (const primitive of node.getMesh()?.listPrimitives() || []) {
    triangles += (primitive.getIndices()?.getCount() || primitive.getAttribute('POSITION')!.getCount()) / 3; meshes++
  }
  const output = await packGlb(await io.writeBinary(document))
  await writeFile(`public/models/consoles/${product.id}.glb`, output)
  manifest[product.id] = {
    bytes: output.length, triangles, meshes, materials: document.getRoot().listMaterials().length,
    dimensions: bounds.max.map((value, i) => value - bounds.min[i]), units: 'metres',
    sha256: createHash('sha256').update(output).digest('hex'), source: product.source,
    technicalSource: product.technicalSource, referenceChecked: '2026-12-12',
    provenance: 'original exterior reconstruction', engineeringAccuracy: false,
  }
  console.log(`${product.name}: ${(output.length / 1048576).toFixed(2)} MB, ${triangles} triangles, ${meshes} meshes`)
}
await writeFile(manifestFile, JSON.stringify(manifest, null, 2) + '\n')
for (const { id } of CONSOLE_PRODUCTS) {
  if (!only || id === only) await archiveIntermediate(`output/consoles/${id}.glb`)
}
