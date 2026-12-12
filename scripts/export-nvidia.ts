import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { copyFile, mkdir, readFile, writeFile } from 'node:fs/promises'
import { GLTFExporter } from 'three/examples/jsm/exporters/GLTFExporter.js'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { dedup, draco, getBounds, prune, weld } from '@gltf-transform/functions'
import draco3d from 'draco3dgltf'
import sharp from 'sharp'
import { buildNvidiaModel, nvidiaLabels } from '../src/nvidia/build.ts'
import { NVIDIA_PRODUCTS, isGeForceProductId, isNvidiaProductId } from '../src/nvidia/products.ts'

class NodeFileReader {
  result: ArrayBuffer | null = null
  onloadend: (() => void) | null = null
  onerror: ((error: unknown) => void) | null = null
  readAsArrayBuffer(blob: Blob) { blob.arrayBuffer().then(value => { this.result = value; this.onloadend?.() }).catch(error => this.onerror?.(error)) }
}
Object.defineProperty(globalThis, 'FileReader', { value: NodeFileReader, configurable: true })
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

// Original texture artwork only: no product photographs embedded in the GLBs.
// Staggered perforations with a rolled rim; one tile is reused over the metal.
const tileSize = 256
const colorPixels = Buffer.alloc(tileSize*tileSize*3), normalPixels = Buffer.alloc(colorPixels.length)
for (let y=0;y<tileSize;y++) for (let x=0;x<tileSize;x++) {
  const row = Math.floor(y/32), dx = ((x + (row%2)*16)%32 - 16)/32
  const dy = (y%32-16)/32 * .866, distance = Math.hypot(dx,dy)
  const opening = Math.min(1, Math.max(0,(distance-.21)/.065))
  const lip = Math.exp(-((distance-.27)**2)/.0007)
  const i = (y*tileSize+x)*3
  const slope = .72*lip/Math.max(distance,.001), nx = -dx*slope, ny = dy*slope
  const len = Math.hypot(nx,ny,1)
  for (let c=0;c<3;c++) {
    colorPixels[i+c] = Math.round([42,43,36][c] + opening*[125,112,84][c] + lip*15)
    normalPixels[i+c] = Math.round(127.5*(1+[nx,ny,1][c]/len))
  }
}
const pngTile = (pixels: Buffer) => sharp(pixels,{raw:{width:tileSize,height:tileSize,channels:3}}).png().toBuffer()
const [porousImage, porousNormal] = await Promise.all([pngTile(colorPixels),pngTile(normalPixels)])
const blenderModels = new Set<string>(['nvidia-gtx-1080-ti', 'nvidia-rtx-2080-ti', 'nvidia-rtx-3090', 'nvidia-rtx-4090'])

async function source(product: typeof NVIDIA_PRODUCTS[number]) {
  if (blenderModels.has(product.id)) {
    const mac = '/Applications/Blender.app/Contents/MacOS/Blender'
    const blender = process.env.BLENDER_PATH || (existsSync(mac) ? mac : 'blender')
    const dir = 'output/nvidia'
    await mkdir(dir, { recursive: true })
    const badge = `<svg xmlns="http://www.w3.org/2000/svg" width="768" height="112">
      <rect width="768" height="112" fill="#151618"/>
      <text x="384" y="77" font-family="Arial,sans-serif" font-weight="bold" font-size="58" letter-spacing="4" text-anchor="middle" fill="#d4d5d3">NVIDIA  ·  ${xml(product.name)}</text></svg>`
    await sharp(Buffer.from(badge)).png().toFile(`${dir}/${product.id}.png`)
    execFileSync(blender, ['--background', '--factory-startup', '--python-exit-code', '1',
      '--python', 'scripts/build-gpu.py', '--', dir, product.id, ...product.dimensions.map(String)], { stdio: 'inherit' })
    return io.read(`${dir}/${product.id}.glb`)
  }
  const model = buildNvidiaModel(product.id)
  const raw = await new GLTFExporter().parseAsync(model, { binary: true }) as ArrayBuffer
  return io.readBinary(new Uint8Array(raw))
}

for (const product of products) {
  nvidiaLabels.clear()
  const document = await source(product)
  for (const material of document.getRoot().listMaterials()) {
    const artwork = nvidiaLabels.get(material.getName())
    if (!artwork) continue
    const png = artwork.porous ? porousImage : await sharp(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="192"><path fill="${artwork.background}" d="M0 0h1024v192H0z"/><text x="512" y="128" fill="${artwork.color}" font-family="Arial,sans-serif" font-size="${artwork.text.length > 11 ? 82 : 103}" font-weight="600" letter-spacing="5" text-anchor="middle">${xml(artwork.text)}</text></svg>`)).png().toBuffer()
    const texture = document.createTexture(material.getName()).setImage(png).setMimeType('image/png')
    material.setBaseColorTexture(texture).setBaseColorFactor([1, 1, 1, 1])
    if (artwork.porous) material.setNormalTexture(document.createTexture('perforation-rims').setImage(porousNormal).setMimeType('image/png')).setNormalScale(.65)
  }
  // Textures are attached after Three exports the untextured geometry. Convert
  // its bottom-left UV origin to glTF's image convention so labels read upright.
  for (const mesh of document.getRoot().listMeshes()) for (const primitive of mesh.listPrimitives()) {
    if (!nvidiaLabels.has(primitive.getMaterial()?.getName() || '')) continue
    const uv = primitive.getAttribute('TEXCOORD_0')
    if (!uv) continue
    const array = uv.getArray()!.slice()
    for (let i = 1; i < array.length; i += 2) array[i] = 1 - array[i]
    primitive.setAttribute('TEXCOORD_0', uv.clone().setArray(array))
  }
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
    technicalSource: product.technicalSource, referenceChecked: blenderModels.has(product.id) ? '2026-12-12' : isGeForceProductId(product.id) ? '2026-09-07' : '2026-09-06',
    provenance: 'original exterior reconstruction', engineeringAccuracy: false,
  }
  console.log(`${product.name}: ${(output.length / 1048576).toFixed(2)} MB, ${Math.round(triangles)} triangles, ${meshes} meshes`)
}
await writeFile('src/nvidia/manifest.json', JSON.stringify(manifest, null, 2) + '\n')
