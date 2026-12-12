import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { GLTFExporter } from 'three/examples/jsm/exporters/GLTFExporter.js'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { dedup, draco, getBounds, prune, weld } from '@gltf-transform/functions'
import draco3d from 'draco3dgltf'
import sharp from 'sharp'
import { buildConsoleModel, consoleMarkings } from '../src/consoles/build.ts'
import { CONSOLE_PRODUCTS } from '../src/consoles/products.ts'

class NodeFileReader {
  result: ArrayBuffer | null = null
  onloadend: (() => void) | null = null
  onerror: ((error: unknown) => void) | null = null
  readAsArrayBuffer(blob: Blob) { blob.arrayBuffer().then(value => { this.result = value; this.onloadend?.() }).catch(error => this.onerror?.(error)) }
}
Object.defineProperty(globalThis, 'FileReader', { value: NodeFileReader, configurable: true })
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({
  'draco3d.decoder': await draco3d.createDecoderModule(), 'draco3d.encoder': await draco3d.createEncoderModule(),
})
const only = process.argv[2]
if (only && !CONSOLE_PRODUCTS.some(p => p.id === only)) throw new Error(`Unknown console: ${only}`)
const manifestFile = 'src/consoles/manifest.json'
const manifest: Record<string, unknown> = only ? JSON.parse(await readFile(manifestFile, 'utf8')) : {}

async function source(id: typeof CONSOLE_PRODUCTS[number]['id']) {
  if (id !== 'microsoft-xbox-series-s') {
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
  const model = buildConsoleModel(id)
  const raw = await new GLTFExporter().parseAsync(model, { binary: true }) as ArrayBuffer
  return io.readBinary(new Uint8Array(raw))
}

await mkdir('public/models/consoles', { recursive: true })
for (const product of CONSOLE_PRODUCTS) {
  if (only && product.id !== only) continue
  consoleMarkings.clear()
  const document = await source(product.id)
  for (const material of document.getRoot().listMaterials()) {
    const svg = consoleMarkings.get(material.getName())
    if (!svg) continue
    const png = await sharp(Buffer.from(svg)).png().toBuffer()
    material.setBaseColorTexture(document.createTexture(material.getName()).setImage(png).setMimeType('image/png')).setBaseColorFactor([1, 1, 1, 1])
  }
  // Three's untextured plane UVs need conversion when artwork is attached here.
  for (const mesh of document.getRoot().listMeshes()) for (const primitive of mesh.listPrimitives()) {
    if (!consoleMarkings.has(primitive.getMaterial()?.getName() || '')) continue
    const uv = primitive.getAttribute('TEXCOORD_0')
    if (!uv) continue
    const array = uv.getArray()!.slice()
    for (let i = 1; i < array.length; i += 2) array[i] = 1 - array[i]
    primitive.setAttribute('TEXCOORD_0', uv.clone().setArray(array))
  }
  document.getRoot().getAsset().copyright = `Original exterior reconstruction by 3D Studio. ${product.brandName} product designs and trademarks belong to their respective owners. Not an official CAD model.`
  document.getRoot().listScenes()[0].setName(product.name)
  await document.transform(weld(), dedup(), prune({ keepLeaves: true, keepAttributes: true }), draco({ quantizePosition: 16, quantizeNormal: 12, quantizeTexcoord: 14 }))
  const bounds = getBounds(document.getRoot().listScenes()[0])
  let triangles = 0, meshes = 0
  for (const node of document.getRoot().listNodes()) for (const primitive of node.getMesh()?.listPrimitives() || []) {
    triangles += (primitive.getIndices()?.getCount() || primitive.getAttribute('POSITION')!.getCount()) / 3; meshes++
  }
  const output = await io.writeBinary(document)
  await writeFile(`public/models/consoles/${product.id}.glb`, output)
  manifest[product.id] = {
    bytes: output.length, triangles, meshes, materials: document.getRoot().listMaterials().length,
    dimensions: bounds.max.map((value, i) => value - bounds.min[i]), units: 'metres',
    sha256: createHash('sha256').update(output).digest('hex'), source: product.source,
    technicalSource: product.technicalSource, referenceChecked: product.id !== 'microsoft-xbox-series-s' ? '2026-12-12' : '2026-09-07',
    provenance: 'original exterior reconstruction', engineeringAccuracy: false,
  }
  console.log(`${product.name}: ${(output.length / 1048576).toFixed(2)} MB, ${triangles} triangles, ${meshes} meshes`)
}
await writeFile(manifestFile, JSON.stringify(manifest, null, 2) + '\n')
