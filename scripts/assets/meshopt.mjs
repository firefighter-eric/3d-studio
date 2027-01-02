// Pack the final GLB, never the editable scene. Do not reorder, quantize, simplify,
// run a vertex filter, or use TRIANGLES (which may rotate individual triangles).
import { createHash } from 'node:crypto'
import { mkdir, readFile, realpath, writeFile } from 'node:fs/promises'
import { dirname, resolve } from 'node:path'
import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer'
import existing from './legacy-draco.json' with { type: 'json' }

// Only reproduce explicitly recorded pre-existing recipes. New models keep full
// precision even if a sibling model uses Draco or the source is unusually large.
const legacy = new Set(existing)
export const usesLegacyDraco = key => legacy.has(key)

const ext = 'EXT_meshopt_compression'
const codecs = [ext, 'KHR_meshopt_compression', 'KHR_draco_mesh_compression']
const digest = data => createHash('sha256').update(data).digest('hex')
const padding = length => (4 - length % 4) % 4

// Blender's JSON writer escapes non-ASCII text, including both UTF-16 surrogate
// halves. Retain that spelling for Chinese part names and other annotations.
function serialize(json, ascii) {
  const text = JSON.stringify(json)
  return ascii ? text.replace(/[\u007f-\uffff]/g, ch => '\\u' + ch.charCodeAt(0).toString(16).padStart(4, '0')) : text
}

function parse(bytes) {
  const data = Buffer.from(bytes.buffer, bytes.byteOffset, bytes.byteLength)
  if (data.length < 28) throw Error('Expected a self-contained GLB 2.0 with JSON and BIN chunks')
  const end = 20 + data.readUInt32LE(12)
  if (data.toString('ascii', 0, 4) !== 'glTF' || data.readUInt32LE(4) !== 2 ||
      data.readUInt32LE(8) !== data.length || data.toString('ascii', 16, 20) !== 'JSON' ||
      data.toString('ascii', end + 4, end + 8) !== 'BIN\0' || end + 8 + data.readUInt32LE(end) !== data.length) {
    throw Error('Expected a self-contained GLB 2.0 with JSON and BIN chunks')
  }
  const text = data.toString('utf8', 20, end)
  const ascii = text.includes('\\u') && !/[\u007f-\uffff]/.test(text)
  // Blender spells small numbers e.g. 4.37e-08. JSON.stringify would otherwise
  // change them to 4.37e-8 and break the original file's checksum on unpack.
  let json = JSON.parse(text)
  if (serialize(json, ascii) !== text.trimEnd()) {
    json = JSON.parse(text, (_, value, context) => typeof value === 'number' && context.source !== String(value)
      ? JSON.rawJSON(context.source) : value)
  }
  return { json, text, ascii, bin: data.subarray(end + 8) }
}

function glb(json, bin, ascii) {
  const text = Buffer.from(serialize(json, ascii))
  const length = text.length + padding(text.length)
  const data = Buffer.alloc(28 + length + bin.length)
  data.write('glTF')
  data.writeUInt32LE(2, 4)
  data.writeUInt32LE(data.length, 8)
  data.writeUInt32LE(length, 12)
  data.write('JSON', 16)
  text.copy(data, 20)
  data.fill(0x20, 20 + text.length, 20 + length)
  data.writeUInt32LE(bin.length, 20 + length)
  data.write('BIN\0', 24 + length)
  bin.copy(data, 28 + length)
  return data
}

// Append materials/UVs after the existing binary payload. In particular the
// embedded legacy Draco streams must never be decoded and quantized again.
export function extendGlb(bytes) {
  const { text, bin, ascii } = parse(bytes)
  const json = JSON.parse(text)
  if (json.buffers.length !== 1 || json.buffers[0].uri || json.buffers[0].byteLength > bin.length) {
    throw Error('Unpack the self-contained model before extending it')
  }
  const blocks = [bin]
  let end = bin.length
  function append(block, target) {
    const view = { buffer: 0, byteOffset: end, byteLength: block.length }
    if (target) view.target = target
    const pad = padding(block.length)
    blocks.push(block, Buffer.alloc(pad))
    end += block.length + pad
    json.buffers[0].byteLength = end
    return json.bufferViews.push(view) - 1
  }
  return { json, append, encode: () => glb(json, Buffer.concat(blocks, end), ascii) }
}

// For tightly packed views infer stride only if every accessor agrees.
function strideOf(view, accessors) {
  if (view.target === 34962 && view.byteStride) return view.byteStride
  const sizes = new Set(accessors.map(a => {
    const component = ({ 5121: 1, 5123: 2, 5125: 4, 5126: 4 })[a.componentType]
    return component * ({ SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 })[a.type]
  }))
  return sizes.size === 1 ? [...sizes][0] : 0
}

export async function packGlb(bytes) {
  const { json, text, ascii, bin } = parse(bytes)
  if (json.extensionsUsed?.some(name => codecs.includes(name))) return bytes
  if (json.buffers.length !== 1 || json.buffers[0].uri ||
      bin.length - json.buffers[0].byteLength < 0 || bin.length - json.buffers[0].byteLength > 3) {
    throw Error('Expected a single embedded buffer')
  }
  // Third-party tools may preserve custom JSON formatting or nonzero alignment
  // bytes. Leave such inputs untouched if a byte-exact reconstruction is unsafe.
  const canonical = serialize(json, ascii)
  if (canonical + ' '.repeat(padding(Buffer.byteLength(canonical))) !== text ||
      bin.subarray(json.buffers[0].byteLength).some(value => value !== 0)) return bytes
  await MeshoptEncoder.ready
  const accessors = json.bufferViews.map(() => [])
  for (const a of json.accessors) if (a.bufferView != null) accessors[a.bufferView].push(a)
  const blocks = [], rawOffsets = {}
  let length = 0, encodedViews = 0
  for (const [index, view] of json.bufferViews.entries()) {
    const start = view.byteOffset ?? 0
    let block = bin.subarray(start, start + view.byteLength)
    const stride = strideOf(view, accessors[index])
    const indices = view.target === 34963
    const supported = indices ? [2, 4].includes(stride) :
      view.target === 34962 && stride >= 4 && stride <= 256 && stride % 4 === 0
    if (supported && !view.extensions && block.length % stride === 0 && block.length > 160) {
      const mode = indices ? 'INDICES' : 'ATTRIBUTES'
      const count = block.length / stride
      const encoded = MeshoptEncoder.encodeGltfBuffer(block, count, stride, mode, 0)
      // Small views may cost more in JSON metadata than they save.
      if (encoded.length + 160 < block.length) {
        view.buffer = 1
        view.extensions = { [ext]: { buffer: 0, byteOffset: length, byteLength: encoded.length,
          byteStride: stride, count, mode } }
        block = encoded
        encodedViews++
      }
    }
    if (view.buffer === 0 && view.byteOffset !== length) {
      rawOffsets[index] = view.byteOffset ?? null
      view.byteOffset = length
    }
    const pad = padding(block.length)
    blocks.push(block, Buffer.alloc(pad))
    length += block.length + pad
  }
  if (!encodedViews || length >= bin.length) return bytes
  // The virtual buffer retains all original offsets for compressed views. For
  // uncompressed views (e.g. textures) retain just the offsets that moved.
  const originalLength = json.buffers[0].byteLength
  json.buffers[0].byteLength = length
  json.buffers.push({ byteLength: originalLength, extensions: { [ext]: { fallback: true } },
    extras: { rawOffsets, sourceSha256: digest(bytes) } })
  json.extensionsUsed = [...(json.extensionsUsed ?? []), ext]
  json.extensionsRequired = [...(json.extensionsRequired ?? []), ext]
  const packed = glb(json, Buffer.concat(blocks, length), ascii)
  if (packed.length >= bytes.length) return bytes
  if (!(await unpackGlb(packed)).equals(bytes)) throw Error('GLB round trip changed the source')
  return packed
}

// Exact, portable pre-Meshopt GLB for offline consumers and provenance checks.
export async function unpackGlb(bytes) {
  const { json, ascii, bin } = parse(bytes)
  if (!json.extensionsUsed?.includes(ext)) return bytes
  await MeshoptDecoder.ready
  const fallback = json.buffers.pop()
  if (!fallback.extensions?.[ext]?.fallback || !fallback.extras?.sourceSha256) {
    throw Error('Expected a 3D Studio lossless GLB')
  }
  const { rawOffsets, sourceSha256 } = fallback.extras
  const original = Buffer.alloc(fallback.byteLength + padding(fallback.byteLength))
  for (const [index, view] of json.bufferViews.entries()) {
    const encoded = view.extensions?.[ext]
    if (encoded) {
      const block = bin.subarray(encoded.byteOffset, encoded.byteOffset + encoded.byteLength)
      const start = view.byteOffset ?? 0
      MeshoptDecoder.decodeGltfBuffer(original.subarray(start, start + view.byteLength),
        encoded.count, encoded.byteStride, block, encoded.mode)
      view.buffer = 0
      delete view.extensions
    } else {
      const start = view.byteOffset ?? 0
      if (Object.hasOwn(rawOffsets, index)) {
        if (rawOffsets[index] == null) delete view.byteOffset
        else view.byteOffset = rawOffsets[index]
      }
      bin.copy(original, view.byteOffset ?? 0, start, start + view.byteLength)
    }
  }
  json.buffers[0].byteLength = fallback.byteLength
  for (const key of ['extensionsUsed', 'extensionsRequired']) {
    json[key] = json[key].filter(name => name !== ext)
    if (!json[key].length) delete json[key]
  }
  const result = glb(json, original, ascii)
  if (digest(result) !== sourceSha256) throw Error('Original GLB SHA-256 mismatch')
  return result
}

// For tools lacking Meshopt support. Keep this apart from editable intermediates.
if (import.meta.main) {
  const [id, ...extra] = process.argv.slice(2)
  if (extra.length || !/^[a-z0-9-]+(\/[a-z0-9-]+)?$/.test(id ?? '')) {
    throw Error('Pass one model ID, e.g. super-heavy-b23 or architecture/apple-park')
  }
  const source = 'public/models/' + id + '.glb'
  const target = 'output/unpacked/' + id + '.glb'
  const bytes = await readFile(source)
  const original = await unpackGlb(bytes)
  if (original === bytes) throw Error('This model does not use Meshopt: ' + source)
  await mkdir(dirname(target), { recursive: true })
  if (await realpath(dirname(target)) !== dirname(resolve(target))) throw Error('Refusing symlink: ' + target)
  await writeFile(target, original, { flag: 'wx' })
  console.log(target, original.length, digest(original))
}
