import { addNormalMapTangents } from './normal-map-tangents.ts'
import { createHash } from 'node:crypto'
import { mkdir, readFile, writeFile, copyFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join as joinPath } from 'node:path'
import { GLTFExporter } from 'three/examples/jsm/exporters/GLTFExporter.js'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { dedup, draco, getBounds, join, prune, textureCompress, weld } from '@gltf-transform/functions'
import draco3d from 'draco3dgltf'
import sharp from 'sharp'
import products from '../src/dji/products.json'
import reconstructions from '../src/dji/reconstructions.json'
import { buildDjiStudy, surfaceLabels } from '../src/dji/build.ts'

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
const cache = process.env.DJI_SOURCE_CACHE || joinPath(tmpdir(), '3d-studio-dji-sources')
await mkdir(cache, { recursive: true }); await mkdir('public/models/dji', { recursive: true })
await mkdir('public/vendor/draco', { recursive: true })
for (const file of ['draco_wasm_wrapper.js', 'draco_decoder.wasm']) await copyFile(`node_modules/three/examples/jsm/libs/draco/gltf/${file}`, `public/vendor/draco/${file}`)
const hash = (bytes: Uint8Array) => createHash('sha256').update(bytes).digest('hex')
const escapeXml = (s: string) => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')

const requested = process.argv.slice(2)
let manifest: Record<string, unknown> = {}
if (requested.length) {
  try { manifest = JSON.parse(await readFile('src/dji/manifest.json', 'utf8')) } catch { manifest = {} }
}
const selected = requested.length
  ? products.filter(p => requested.includes(p.id) || requested.includes(p.slug))
  : products
if (requested.length && !selected.length) throw new Error(`No DJI products matched: ${requested.join(', ')}`)

function statusDisplay(text: string) {
  const sound = text === '-12 dB' || text === 'RX'
  const meter = (row: number, level: number) => Array.from({ length: 22 }, (_, i) =>
    `<rect x="${120 + i * 37}" y="${row}" width="26" height="52" rx="6" fill="${i >= level ? '#1b262c' : i > 17 ? '#e59a48' : '#58d68d'}"/>`).join('')
  const graphic = sound
    ? `<text x="120" y="182" fill="#9fb2bc" font-size="34" font-weight="600" letter-spacing="2">TX 1  ·  48kHz 32-bit</text>${meter(206, 17)}<text x="120" y="388" fill="#9fb2bc" font-size="34" font-weight="600" letter-spacing="2">TX 2  ·  SAFETY</text>${meter(412, 13)}`
    : `<circle cx="512" cy="340" r="158" fill="none" stroke="#1e2d35" stroke-width="14"/>
       <path d="M354 340a158 158 0 0 1 258-122" fill="none" stroke="#4fd1a5" stroke-width="14" stroke-linecap="round"/>
       <circle cx="512" cy="340" r="88" fill="none" stroke="#2d414b" stroke-width="4" stroke-dasharray="10 10"/>
       <path d="M442 340h140m-70-70v140" stroke="#c8dad5" stroke-width="5" stroke-linecap="round"/>
       <circle cx="512" cy="340" r="12" fill="#4fd1a5"/>`
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="640">
    <defs>
      <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1115"/><stop offset="1" stop-color="#05090c"/></linearGradient>
    </defs>
    <rect width="1024" height="640" fill="url(#bg)"/>
    <rect x="20" y="20" width="984" height="600" rx="28" fill="none" stroke="#1c2a32" stroke-width="3"/>
    <g fill="#e4eff2" font-family="Helvetica,Arial,sans-serif" font-size="38" font-weight="600">
      ${graphic}
      <text x="64" y="88" letter-spacing="3">${escapeXml(text)}</text>
      <rect x="852" y="54" width="84" height="34" rx="7" fill="none" stroke="#9db2bc" stroke-width="4"/>
      <rect x="940" y="64" width="7" height="14" rx="2" fill="#9db2bc"/>
      <rect x="860" y="61" width="60" height="20" rx="3" fill="#58d68d"/>
    </g>
  </svg>`
}

function viewfinderDisplay(text: string) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="640">
    <defs>
      <linearGradient id="frame" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="#0c1722"/>
        <stop offset="0.48" stop-color="#173042"/>
        <stop offset="0.82" stop-color="#2c4959"/>
        <stop offset="1" stop-color="#15212b"/>
      </linearGradient>
      <radialGradient id="bokeh1" cx="0.68" cy="0.38" r="0.46">
        <stop offset="0" stop-color="#e8b878" stop-opacity="0.52"/>
        <stop offset="0.5" stop-color="#88a9b8" stop-opacity="0.18"/>
        <stop offset="1" stop-color="#0c1722" stop-opacity="0"/>
      </radialGradient>
      <radialGradient id="bokeh2" cx="0.28" cy="0.62" r="0.38">
        <stop offset="0" stop-color="#58b8c8" stop-opacity="0.34"/>
        <stop offset="1" stop-color="#0c1722" stop-opacity="0"/>
      </radialGradient>
      <linearGradient id="vignette" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#000000" stop-opacity="0.52"/>
        <stop offset="0.22" stop-color="#000000" stop-opacity="0"/>
        <stop offset="0.78" stop-color="#000000" stop-opacity="0"/>
        <stop offset="1" stop-color="#000000" stop-opacity="0.64"/>
      </linearGradient>
    </defs>
    <rect width="1024" height="640" fill="url(#frame)"/>
    <rect width="1024" height="640" fill="url(#bokeh1)"/>
    <rect width="1024" height="640" fill="url(#bokeh2)"/>
    <circle cx="696" cy="242" r="92" fill="#f3cfa0" opacity="0.14"/>
    <circle cx="776" cy="300" r="46" fill="#ffd9a8" opacity="0.16"/>
    <circle cx="290" cy="378" r="68" fill="#7bd8e6" opacity="0.12"/>
    <rect width="1024" height="640" fill="url(#vignette)"/>
    <g stroke="#ffffff" stroke-opacity="0.15" stroke-width="1.5">
      <line x1="341" y1="92" x2="341" y2="548"/><line x1="683" y1="92" x2="683" y2="548"/>
      <line x1="48" y1="213" x2="976" y2="213"/><line x1="48" y1="427" x2="976" y2="427"/>
    </g>
    <g stroke="#f0f5f7" stroke-opacity="0.82" stroke-width="3" fill="none" stroke-linecap="round">
      <path d="M446 278v-28h28M578 278v-28h-28M446 362v28h28M578 362v28h-28"/>
      <path d="M512 302v36M494 320h36" stroke-width="2" stroke-opacity="0.65"/>
    </g>
    <rect x="34" y="28" width="196" height="44" rx="10" fill="#091016" fill-opacity="0.68" stroke="#ffffff" stroke-opacity="0.18" stroke-width="1.5"/>
    <text x="132" y="59" fill="#f2f6f8" font-family="Helvetica,Arial,sans-serif" font-size="27" font-weight="700" text-anchor="middle" letter-spacing="1.5">${escapeXml(text)}</text>
    <rect x="246" y="28" width="128" height="44" rx="10" fill="#091016" fill-opacity="0.58" stroke="#ffffff" stroke-opacity="0.16" stroke-width="1.5"/>
    <text x="310" y="59" fill="#9cd3b8" font-family="Helvetica,Arial,sans-serif" font-size="24" font-weight="600" text-anchor="middle">D-Log M</text>
    <g fill="#f2f6f8" font-family="Helvetica,Arial,sans-serif">
      <rect x="902" y="36" width="76" height="30" rx="6" fill="none" stroke="#e4edf0" stroke-width="3.5"/>
      <rect x="982" y="45" width="6" height="12" rx="2" fill="#e4edf0"/>
      <rect x="909" y="42" width="52" height="18" rx="3" fill="#63d690"/>
      <text x="886" y="60" font-size="25" font-weight="600" text-anchor="end" fill="#dce7eb">86%</text>
      <circle cx="56" cy="590" r="10" fill="#e84b3c"/>
      <text x="80" y="601" font-size="31" font-weight="700" letter-spacing="2">00:12:48</text>
      <text x="512" y="600" font-size="25" font-weight="600" text-anchor="middle" fill="#c9d9e0" letter-spacing="1.5">ISO 200   ·   1/120   ·   F2.0</text>
      <rect x="854" y="568" width="132" height="42" rx="10" fill="#e84b3c" fill-opacity="0.9"/>
      <text x="920" y="598" font-size="25" font-weight="700" text-anchor="middle" fill="#ffffff" letter-spacing="2">REC</text>
    </g>
  </svg>`
}

function silkscreenLabel(text: string, background: string, color?: string) {
  const transparent = background === 'transparent'
  const ink = color || (transparent ? '#d6dcde' : '#cdd2d0')
  const bg = transparent ? '' : `<path fill="${background}" d="M0 0h1024v256H0z"/>`
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="256">${bg}<text x="512" y="176" fill="${ink}" font-family="Helvetica,Arial,sans-serif" font-size="${text.length > 12 ? 84 : text.length <= 3 ? 154 : 118}" font-weight="700" font-style="${text === 'DJI' ? 'italic' : 'normal'}" text-anchor="middle" letter-spacing="${text === 'DJI' ? 6 : 10}">${escapeXml(text)}</text></svg>`
}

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
    } else if (Object.hasOwn(reconstructions, product.slug)) {
      const path = joinPath('output/dji', product.slug + '-' + variant.key + '.glb')
      document = await io.read(path)
      const root = document.getRoot()
      if (root.listScenes().length !== 1 || root.listScenes()[0].getName().replace(/\.\d{3}$/, '') !== product.name + ' | ' + variant.key)
        throw new Error('Unexpected Blender scene in ' + path)
      if (root.listNodes().some(n => !n.getMesh())) throw new Error('Unexpected non-mesh in ' + path)
      for (const material of root.listMaterials()) material.setName(material.getName().replace(/\.\d{3}$/, ''))
      // Editable labels and moulded details stay separate in the Blender master.
      // Batch them for the viewer and construct MikkTSpace after triangulation.
      await document.transform(dedup(), join(), prune())
      await addNormalMapTangents(document)
    } else {
      surfaceLabels.clear()
      const study = buildDjiStudy(product, variant.key)
      const raw = await new GLTFExporter().parseAsync(study, { binary: true }) as ArrayBuffer
      document = await io.readBinary(new Uint8Array(raw))
      for (const material of document.getRoot().listMaterials()) {
        const artwork = surfaceLabels.get(material.getName())
        if (!artwork) continue
        const { text, background, screen, color } = artwork
        // Original display artwork: no photographs baked into the reconstruction.
        const status = screen && ['-12 dB', 'RX', 'RONIN  RS5', 'TRACK'].includes(text)
        const image = status ? statusDisplay(text) : screen
          ? viewfinderDisplay(text)
          : silkscreenLabel(text, background, color)
        const texture = document.createTexture(material.getName()).setImage(await sharp(Buffer.from(image)).flip().png().toBuffer()).setMimeType('image/png')
        material.setBaseColorTexture(texture).setBaseColorFactor([1, 1, 1, 1])
        if (background === 'transparent') material.setAlphaMode('BLEND')
        if (screen) material.setEmissiveTexture(texture).setEmissiveFactor([.32, .32, .32])
      }
      // Merge static detail meshes by material while preserving named assemblies.
      await document.transform(weld(), dedup(), join({ keepNamed: true }))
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
    await document.transform(dedup(), prune({ keepLeaves: true }), textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [4096, 4096], quality: 95 }), draco({ quantizePosition: 16, quantizeNormal: 12, quantizeTexcoord: 14 }))
    const output = await io.writeBinary(document)
    // Measure the encoded delivery, since Draco removes zero-area triangles.
    const delivery = await io.readBinary(output)
    const bounds = getBounds(delivery.getRoot().listScenes()[0]), dimensions = bounds.max.map((value, i) => value - bounds.min[i])
    let triangles = 0, meshes = 0
    for (const node of delivery.getRoot().listNodes()) for (const primitive of node.getMesh()?.listPrimitives() || []) {
      triangles += (primitive.getIndices()?.getCount() || primitive.getAttribute('POSITION')!.getCount()) / 3; meshes++
    }
    const file = `/models/dji/${product.slug}-${variant.key}.glb`
    await writeFile(`public${file}`, output)
    variants[variant.key] = { file, bytes: output.length, triangles, meshes, textures: document.getRoot().listTextures().length, dimensions, sha256: hash(output), ...(sourceSha256 ? { sourceSha256 } : {}) }
    console.log(`${product.name} / ${variant.key}: ${(output.length / 1048576).toFixed(2)} MB, ${Math.round(triangles).toLocaleString()} triangles`)
  }
  manifest[product.id] = { quality: product.quality, units: 'metres', dimensionAccuracy: product.quality === 'official' ? 'manufacturer visualization' : Object.hasOwn(reconstructions, product.slug) ? 'photo reconstruction with dimensional references' : 'estimated exterior proportions', variants }
}
const ordered: Record<string, unknown> = {}
for (const product of products) if (Object.hasOwn(manifest, product.id)) ordered[product.id] = manifest[product.id]
await writeFile('src/dji/manifest.json', JSON.stringify(ordered, null, 2) + '\n')
