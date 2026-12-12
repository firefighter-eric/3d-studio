import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { copyFile, mkdir, readFile, writeFile } from 'node:fs/promises'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { dedup, draco, getBounds, prune, weld } from '@gltf-transform/functions'
import draco3d from 'draco3dgltf'
import sharp from 'sharp'
import { NVIDIA_PRODUCTS, isNvidiaProductId } from '../src/nvidia/products.ts'

const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({
  'draco3d.decoder': await draco3d.createDecoderModule(),
  'draco3d.encoder': await draco3d.createEncoderModule(),
})
const requested = process.argv.slice(2)
for (const id of requested) if (!isNvidiaProductId(id)) throw new Error(`Unknown NVIDIA product: ${id}`)
const products = NVIDIA_PRODUCTS.filter(product => !requested.length || requested.includes(product.id))
const manifest: Record<string, unknown> = requested.length ? JSON.parse(await readFile('src/nvidia/manifest.json', 'utf8')) : {}
await mkdir('public/models/nvidia', { recursive: true })
await mkdir('public/vendor/draco', { recursive: true })
for (const file of ['draco_wasm_wrapper.js', 'draco_decoder.wasm']) await copyFile(`node_modules/three/examples/jsm/libs/draco/gltf/${file}`, `public/vendor/draco/${file}`)
const xml = (s: string) => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')

// Keep the SVG bytes stable so that a partial and a full rebuild agree.
async function source(product: typeof NVIDIA_PRODUCTS[number]) {
  const mac = '/Applications/Blender.app/Contents/MacOS/Blender'
  const blender = process.env.BLENDER_PATH || (existsSync(mac) ? mac : 'blender')
  const dir = 'output/nvidia'
  await mkdir(dir, { recursive: true })
  const badge = `<svg xmlns="http://www.w3.org/2000/svg" width="768" height="112">
      <rect width="768" height="112" fill="#151618"/>
      <text x="384" y="77" font-family="Arial,sans-serif" font-weight="bold" font-size="58" letter-spacing="4" text-anchor="middle" fill="#d4d5d3">NVIDIA  ·  ${xml(product.name)}</text></svg>`
  await sharp(Buffer.from(badge)).png().toFile(`${dir}/${product.id}.png`)
  execFileSync(blender, ['--background', '--factory-startup', '--python-exit-code', '1',
    '--python', product.family === 'GPU' ? 'scripts/build-gpu.py' : 'scripts/build-systems.py', '--', dir, product.id, ...product.dimensions.map(String)], { stdio: 'inherit' })
  return io.read(`${dir}/${product.id}.glb`)
}

for (const product of products) {
  const document = await source(product)
  document.getRoot().getAsset().copyright = '3D Studio exterior reconstruction. NVIDIA product designs and trademarks belong to NVIDIA. Not an official NVIDIA CAD asset.'
  document.getRoot().listScenes()[0].setName(product.name)
  // Embedded textures and Draco geometry; the runtime decoder ships locally.
  await document.transform(weld(), dedup(), prune({ keepLeaves: true, keepAttributes: true }), draco({ quantizePosition: 16, quantizeNormal: 12, quantizeTexcoord: 14 }))
  const scene = document.getRoot().listScenes()[0], bounds = getBounds(scene)
  let triangles = 0, meshes = 0
  for (const node of document.getRoot().listNodes()) for (const primitive of node.getMesh()?.listPrimitives() || []) {
    triangles += (primitive.getIndices()?.getCount() || primitive.getAttribute('POSITION')!.getCount()) / 3; meshes++
  }
  const output = await io.writeBinary(document)
  await writeFile(`public/models/nvidia/${product.id}.glb`, output)
  manifest[product.id] = {
    bytes: output.length, triangles, meshes, materials: document.getRoot().listMaterials().length,
    dimensions: bounds.max.map((v, i) => v - bounds.min[i]), units: 'metres',
    sha256: createHash('sha256').update(output).digest('hex'), source: product.source,
    technicalSource: product.technicalSource, referenceChecked: '2026-12-12',
    provenance: 'original exterior reconstruction', engineeringAccuracy: false,
  }
  console.log(`${product.name}: ${(output.length / 1048576).toFixed(2)} MB, ${Math.round(triangles)} triangles, ${meshes} meshes`)
}
await writeFile('src/nvidia/manifest.json', JSON.stringify(manifest, null, 2) + '\n')
