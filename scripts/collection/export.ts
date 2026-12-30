import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { existsSync } from 'node:fs'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { createModelIO } from '../assets/gltf.ts'
import { packGlb, usesLegacyDraco } from '../assets/meshopt.mjs'
import { dedup, draco, flatten, getBounds, instance, join, prune, textureCompress, uninstance } from '@gltf-transform/functions'
import sharp from 'sharp'
import { addNormalMapTangents } from '../normal-map-tangents.ts'
import { archiveIntermediate, readIntermediate } from '../assets/archive.mjs'
import { products, modelPath } from '../../src/collection/products.ts'
import { standingHero, standingProduct } from '../../src/collection/views.ts'

const requested = process.argv.slice(2)
if (!requested.length || requested.some(key => !products.some(p => p.id === key))) {
  throw Error('Pass one or more known collection IDs')
}
const io = await createModelIO({ encodeDraco: true })
const mac = '/Applications/Blender.app/Contents/MacOS/Blender'
const blender = process.env.BLENDER_PATH || (existsSync(mac) ? mac : 'blender')
const manifestPath = 'src/collection/manifest.json'
const manifest = existsSync(manifestPath) ? JSON.parse(await readFile(manifestPath, 'utf8')) : {}
const digest = (bytes: Uint8Array) => createHash('sha256').update(bytes).digest('hex')
const stripSuffix = (name: string) => name.replace(/\.\d{3,}$/, '')
await mkdir('public/models/collection', {recursive: true})

for (const item of products.filter(p => requested.includes(p.id))) {
  const { id, name, source, photos } = item
  const raw = 'output/collection/' + id + '/' + id
  const target = 'public' + modelPath(id)
  const document = await io.readBinary(await readIntermediate(raw + '.glb'))
  const root = document.getRoot(), [scene] = root.listScenes()
  const fir = id === 'christmas-tree-5m'
  if (root.listScenes().length !== 1 || stripSuffix(scene.getName()) !== name + ' | ' + id ||
      (!fir && root.listNodes().some(node => !node.getMesh() && !(node.getName().startsWith('axis-') && node.listChildren().length)))) throw Error('Unexpected Blender scene for ' + id)
  for (const node of root.listNodes()) if (!node.getMesh()) node.setName(stripSuffix(node.getName()))
  for (const mat of root.listMaterials()) {
    const label = stripSuffix(mat.getName())
    mat.setName(fir ? label.replace(/^Space\./, '') : label)
  }
  // Keep the editable assembly in Blender, group draws by finish for WebGL.
  // getBounds ignores EXT_mesh_gpu_instancing. Measure the actual placements
  // before batching, and expand them again only in the independent size check.
  const expandedBounds = fir ? getBounds(scene) : undefined
  if (fir) {
    await document.transform(dedup(), instance({ min: 2 }), flatten(), join(), prune())
    root.listExtensionsUsed().find(e => e.extensionName === 'EXT_mesh_gpu_instancing')?.setRequired(true)
    for (const n of root.listNodes()) {
      const name = n.getExtension('EXT_mesh_gpu_instancing') ? n.getMesh()!.getName() : n.getName()
      n.setName(stripSuffix(name.replace(/^Flight\./, '')))
    }
    for (const mesh of root.listMeshes()) {
      mesh.setName(stripSuffix(mesh.getName().replace(/^Flight\./, '')))
    }
  } else {
    await document.transform(dedup(), join(), prune())
  }
  await addNormalMapTangents(document)
  const origin = document.createNode(id)
  for (const child of scene.listChildren()) origin.addChild(child)
  scene.addChild(origin)
  scene.setName(name)
  const initial = expandedBounds ?? getBounds(scene)
  origin.setTranslation([-(initial.min[0] + initial.max[0]) / 2, -initial.min[1], -(initial.min[2] + initial.max[2]) / 2])
  const details = {product: name, source, photos, engineeringAccuracy: false, authoring: 'Blender MCP'}
  if (fir) {
    origin.setExtras({...details, provenance: 'original'})
    root.getAsset().copyright = 'Original Nordmann fir study and ornaments by 3D Studio.'
  } else if ('meshSource' in item) {
    const lock = JSON.parse(await readFile('scripts/collection/unitree-lock.json', 'utf8'))
    const notice = await readFile('public/models/collection/unitree-LICENSE.txt')
    if (digest(notice) !== lock.notice || item.meshSource !== lock.source + '/blob/' + lock.revision + '/' + lock.models[id].urdf) {
      throw Error('Inconsistent Unitree source or notice')
    }
    origin.setExtras({...details, provenance: 'derived', meshSource: item.meshSource, license: 'BSD-3-Clause',
      modifications: 'Static display pose, shading, materials and additional visible details.'})
    root.getAsset().copyright = notice.toString('utf8')
  } else {
    origin.setExtras({product: name, provenance: 'reconstructed', source, photos, engineeringAccuracy: false, authoring: 'Blender MCP'})
    root.getAsset().copyright = '3D Studio exterior reconstruction. Product designs and marks belong to their respective owners.'
  }
  await document.transform(dedup(), prune({ keepLeaves: true }))
  if (usesLegacyDraco('collection/' + id)) await document.transform(
    textureCompress({encoder: sharp, targetFormat: 'webp', resize: [4096,4096], quality: 96}),
    draco({quantizePosition: 16, quantizeNormal: 12, quantizeTexcoord: 14, encodeSpeed: 4, decodeSpeed: 4}))
  const output = await packGlb(await io.writeBinary(document))
  const check = await io.readBinary(output)
  const delivered = check.getRoot()
  const drawCalls = delivered.listNodes().reduce((n, node) => n + (node.getMesh()?.listPrimitives().length ?? 0), 0)
  if (fir) await check.transform(uninstance())
  const {min, max} = getBounds(delivered.listScenes()[0])
  const dimensions = max.map((v,i) => v-min[i])
  const draws = delivered.listNodes().flatMap(n => n.getMesh()?.listPrimitives() || [])
  const triangles = draws.reduce((n,p) => n + p.getIndices()!.getCount()/3, 0)
  const summary = {bytes: output.length, dimensions, triangles, draws: drawCalls,
    textures: delivered.listTextures().length, sha256: digest(output)}
  console.log(id, JSON.stringify(summary))
  const missing = item.landmarks.filter(tag => !delivered.listMaterials().some(m => m.getName() === tag))
  if (missing.length) throw Error('Missing key finishes: ' + missing.join(', '))
  await writeFile(target + '.glb', output)
  const [azimuth, elevation, fill] = standingProduct(id) ? [...standingHero, .956] : item.type === 'glasses' ? [27, 8, .92] : item.type === 'car' ? [49, 12, 1.01] : [33, 17, .91]
  if (fir) {
    execFileSync(blender, ['-b', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1',
      '-P', 'scripts/collection/fir/studio.py', '--', 'thumbnail', raw, target + '.glb'], {stdio: 'inherit'})
  } else execFileSync(blender, ['-b', '--factory-startup', '--python-exit-code', '1', '-P', 'scripts/render-glb-preview.py',
    '--', '--input', target + '.glb', '--output', raw + '.png', '--width', '1350', '--height', '900',
    '--fill', String(fill), '--fov', '21', '--azimuth', String(azimuth), '--elevation', String(elevation),
    '--exposure', '.55', '--samples', '24'], {stdio: 'inherit'})
  const preview = await sharp(raw + '.png').resize(900,600).webp({quality: 96}).toBuffer()
  await writeFile(target + '.webp', preview)
  manifest[id] = {...summary, previewSha256: digest(preview)}
  await writeFile(manifestPath, JSON.stringify(manifest, null, 2) + '\n')
  await archiveIntermediate(raw + '.glb')
  if (fir) await archiveIntermediate(raw + '-detail.glb')
  if ('meshSource' in item) await archiveIntermediate('output/collection/' + id + '/visuals.glb')
}
