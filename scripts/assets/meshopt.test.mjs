import assert from 'node:assert/strict'
import { readFile, readdir } from 'node:fs/promises'
import { join } from 'node:path'
import test from 'node:test'
import { packGlb, unpackGlb, usesLegacyDraco } from './meshopt.mjs'

const root = 'public/models'
const header = data => JSON.parse(data.toString('utf8', 20, 20 + data.readUInt32LE(12)))

test('all web models use lossless packaging where smaller, preserving existing Draco assets', async () => {
  const files = (await readdir(root, { recursive: true })).filter(path => path.endsWith('.glb'))
  assert.ok(files.length)
  for (const file of files) {
    const bytes = await readFile(join(root, file))
    const doc = header(bytes)
    assert.ok(await packGlb(bytes) === bytes, file + ': a smaller package is available, rerun its exporter')
    if (doc.extensionsUsed?.includes('KHR_draco_mesh_compression')) {
      assert.ok(usesLegacyDraco(file.replaceAll('\\', '/').slice(0, -4)), file + ': new model uses Draco')
    }
    if (!doc.extensionsUsed?.includes('EXT_meshopt_compression')) continue
    assert.ok(doc.extensionsRequired.includes('EXT_meshopt_compression'), file)
    assert.ok(!doc.extensionsUsed.includes('KHR_draco_mesh_compression'), file)
    for (const view of doc.bufferViews) {
      const encoded = view.extensions?.EXT_meshopt_compression
      if (!encoded) continue
      assert.ok(['ATTRIBUTES', 'INDICES'].includes(encoded.mode) && !encoded.filter, file)
      assert.equal(view.byteLength, encoded.count * encoded.byteStride, file)
      assert.equal(encoded.buffer, 0, file)
      assert.ok(encoded.byteOffset + encoded.byteLength <= doc.buffers[0].byteLength, file)
    }
    // Reconstruct the complete pre-compression file and check the stored SHA-256.
    const original = await unpackGlb(bytes)
    assert.ok(original.length > bytes.length, file)
    assert.ok(!header(original).extensionsUsed?.includes('EXT_meshopt_compression'), file)
  }
})

test('a new mesh retains float bit patterns, exact index order and embedded data', async () => {
  assert.equal(usesLegacyDraco('architecture/new-study'), false)
  const n = 3000
  const size = n * 14 + 3
  const doc = {
    asset: { version: '2.0' },
    buffers: [{ byteLength: size }],
    bufferViews: [
      { buffer: 0, byteLength: n * 12, target: 34962 },
      { buffer: 0, byteOffset: n * 12, byteLength: n * 2, target: 34963 },
      { buffer: 0, byteOffset: n * 14, byteLength: 3 },
    ],
    accessors: [
      { bufferView: 0, componentType: 5126, count: n, type: 'VEC3' },
      { bufferView: 1, componentType: 5123, count: n, type: 'SCALAR' },
    ],
  }
  // Keep Blender's exponent notation even when JS would print a decimal.
  doc.extras = { label: '垂兽', transform: [JSON.rawJSON('4.371138828673793e-08'), JSON.rawJSON('-2.1e-05')] }
  const json = JSON.stringify(doc).replace('垂兽', '\\u5782\\u517d')
  const length = Math.ceil(json.length / 4) * 4
  const data = Buffer.alloc(28 + length + size + 1)
  data.write('glTF')
  data.writeUInt32LE(2, 4)
  data.writeUInt32LE(data.length, 8)
  data.writeUInt32LE(length, 12)
  data.write('JSON' + json.padEnd(length), 16)
  data.writeUInt32LE(size + 1, 20 + length)
  data.write('BIN\0', 24 + length)
  const bin = data.subarray(28 + length)
  for (let i = 0; i < n; i++) {
    bin.writeFloatLE(i / 7, i * 12)
    bin.writeFloatLE(i % 2 ? -0 : 1e-38, i * 12 + 4)
    bin.writeUInt16LE(i, n * 12 + i * 2)
  }
  bin.write('xyz', n * 14)
  const packed = await packGlb(data)
  assert.ok(packed.length < data.length)
  assert.equal(header(packed).bufferViews[1].extensions.EXT_meshopt_compression.mode, 'INDICES')
  assert.ok((await unpackGlb(packed)).equals(data))
  data[data.length - 1] = 123
  assert.ok(await packGlb(data) === data)
})

test('lossless encoding is reproducible for textured, articulated and linked meshes', async () => {
  for (const id of ['flight16-earth', 'super-heavy-b23', 'formula-r1', 'architecture/apple-park']) {
    const packed = await readFile(join(root, id + '.glb'))
    const raw = await unpackGlb(packed)
    assert.ok(raw.length > packed.length, id)
    assert.ok((await packGlb(raw)).equals(packed), id)
    const bad = Buffer.from(packed)
    // A changed scene name or other metadata is as significant as a vertex edit.
    const scene = header(bad).asset.generator
    const offset = bad.indexOf(scene)
    assert.ok(offset >= 20)
    bad[offset] = bad[offset] === 65 ? 66 : 65
    await assert.rejects(unpackGlb(bad), /SHA-256 mismatch/)
  }
  await assert.rejects(packGlb(Buffer.alloc(24)), /self-contained/)
})
