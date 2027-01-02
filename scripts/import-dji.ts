import { addNormalMapTangents } from './normal-map-tangents.ts'
import { archiveIntermediate, readIntermediate } from './assets/archive.mjs'
import { createHash } from 'node:crypto'
import { mkdir, readFile, writeFile, copyFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join as joinPath } from 'node:path'
import { createModelIO } from './assets/gltf.ts'
import { packGlb, usesLegacyDraco } from './assets/meshopt.mjs'
import { packFinished } from './surfaces/finish.mjs'
import { dedup, draco, getBounds, join, prune, textureCompress } from '@gltf-transform/functions'
import sharp from 'sharp'
import products from '../src/dji/products.json'
import reconstructions from '../src/dji/reconstructions.json'

const io = await createModelIO({ encodeDraco: true })
const cache = process.env.DJI_SOURCE_CACHE || joinPath(tmpdir(), '3d-studio-dji-sources')
await mkdir(cache, { recursive: true }); await mkdir('public/models/dji', { recursive: true })
await mkdir('public/vendor/draco', { recursive: true })
for (const file of ['draco_wasm_wrapper.js', 'draco_decoder.wasm']) await copyFile(`node_modules/three/examples/jsm/libs/draco/gltf/${file}`, `public/vendor/draco/${file}`)
const hash = (bytes: Uint8Array) => createHash('sha256').update(bytes).digest('hex')
const requested = process.argv.slice(2)
let manifest: Record<string, unknown> = {}
if (requested.length) {
  try { manifest = JSON.parse(await readFile('src/dji/manifest.json', 'utf8')) } catch { manifest = {} }
}
const selected = requested.length
  ? products.filter(p => requested.includes(p.id) || requested.includes(p.slug))
  : products
if (requested.length && !selected.length) throw new Error(`No DJI products matched: ${requested.join(', ')}`)

for (const product of selected) {
  const variants: Record<string, unknown> = {}
  for (const variant of product.variants) {
    let document
    let sourceSha256: string | undefined
    if ('source' in variant && variant.source) {
      const path = joinPath(cache, `${product.slug}-${variant.key}.glb`)
      let raw: Uint8Array
      try { raw = await readFile(path) } catch {
        const response = await fetch(variant.source)
        if (!response.ok) throw new Error(`${product.name}: ${response.status}`)
        raw = new Uint8Array(await response.arrayBuffer())
        if (hash(raw) !== variant.sourceSha256) throw new Error(`${product.name}: source changed; review it before updating the pinned digest`)
        await writeFile(path, raw)
      }
      sourceSha256 = hash(raw)
      if (sourceSha256 !== variant.sourceSha256) throw new Error(`${product.name}: cached source digest mismatch`)
      document = await io.readBinary(raw)
      await addNormalMapTangents(document)
    } else {
      if (product.quality !== 'reconstructed' || !Object.hasOwn(reconstructions, product.slug)) {
        throw new Error('Missing DJI source or Blender reconstruction for ' + product.slug)
      }
      const path = joinPath('output/dji', product.slug + '-' + variant.key + '.glb')
      document = await io.readBinary(await readIntermediate(path))
      const root = document.getRoot()
      if (root.listScenes().length !== 1 || root.listScenes()[0].getName().replace(/\.\d{3}$/, '') !== product.name + ' | ' + variant.key)
        throw new Error('Unexpected Blender scene in ' + path)
      // Retain named motion axes. join() batches only siblings at each level.
      for (const node of root.listNodes()) {
        if (node.getMesh()) continue
        const name = node.getName().replace(/\.\d{3,}$/, '')
        if (!name.startsWith('axis-') || !node.listChildren().length) throw new Error('Unexpected non-mesh in ' + path)
        node.setName(name)
      }
      for (const material of root.listMaterials()) material.setName(material.getName().replace(/\.\d{3,}$/, ''))
      // Editable labels and moulded details stay separate in the Blender master.
      // Batch them for the viewer and construct MikkTSpace after triangulation.
      await document.transform(dedup(), join(), prune())
      await addNormalMapTangents(document)
    }
    const scene = document.getRoot().listScenes()[0]
    const origin = document.createNode(product.id)
    const existing = scene.listChildren()
    scene.addChild(origin)
    for (const child of existing) origin.addChild(child)
    const multiplier = product.quality === 'official' ? product.sourceScale : 1
    origin.setScale([multiplier, multiplier, multiplier])
    const initial = getBounds(scene)
    origin.setTranslation([-(initial.min[0] + initial.max[0]) / 2, -initial.min[1], -(initial.min[2] + initial.max[2]) / 2])
    scene.setName(product.name)
    document.getRoot().getAsset().copyright = product.quality === 'official' ? 'DJI. Public product-viewer asset; no separate redistribution license supplied.' : '3D Studio exterior reconstruction. DJI product design and trademarks belong to DJI.'
    origin.setExtras({ product: product.name, provenance: product.quality, source: product.source, engineeringAccuracy: false,
      ...(Object.hasOwn(reconstructions, product.slug) ? { authoring: 'Blender MCP', variant: variant.key } : {}) })
    await document.transform(dedup(), prune({ keepLeaves: true }))
    if (usesLegacyDraco('dji/' + product.slug + '-' + variant.key)) await document.transform(
      textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [4096, 4096], quality: 95 }),
      draco({ quantizePosition: 16, quantizeNormal: 12, quantizeTexcoord: 14 }))
    const bytes = await io.writeBinary(document)
    const output = product.quality === 'reconstructed'
      ? await packFinished(product.id, bytes, variant.key)
      : await packGlb(bytes)
    // Measure the encoded delivery, since Draco removes zero-area triangles.
    const delivery = await io.readBinary(output)
    const bounds = getBounds(delivery.getRoot().listScenes()[0]), dimensions = bounds.max.map((value, i) => value - bounds.min[i])
    let triangles = 0, meshes = 0
    for (const node of delivery.getRoot().listNodes()) for (const primitive of node.getMesh()?.listPrimitives() || []) {
      triangles += (primitive.getIndices()?.getCount() || primitive.getAttribute('POSITION')!.getCount()) / 3; meshes++
    }
    const file = `/models/dji/${product.slug}-${variant.key}.glb`
    await writeFile(`public${file}`, output)
    variants[variant.key] = { file, bytes: output.length, triangles, meshes, textures: delivery.getRoot().listTextures().length, dimensions, sha256: hash(output), ...(sourceSha256 ? { sourceSha256 } : {}) }
    console.log(`${product.name} / ${variant.key}: ${(output.length / 1048576).toFixed(2)} MB, ${Math.round(triangles).toLocaleString()} triangles`)
  }
  manifest[product.id] = { quality: product.quality, units: 'metres', dimensionAccuracy: product.quality === 'official' ? 'manufacturer visualization' : Object.hasOwn(reconstructions, product.slug) ? 'photo reconstruction with dimensional references' : 'estimated exterior proportions', variants }
}
const ordered: Record<string, unknown> = {}
for (const product of products) if (Object.hasOwn(manifest, product.id)) ordered[product.id] = manifest[product.id]
await writeFile('src/dji/manifest.json', JSON.stringify(ordered, null, 2) + '\n')
for (const { slug, variants } of selected) {
  for (const variant of variants) {
    if (!('source' in variant && variant.source)) await archiveIntermediate(`output/dji/${slug}-${variant.key}.glb`)
  }
}
