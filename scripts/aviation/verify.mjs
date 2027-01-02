import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { createModelIO } from '../assets/gltf.ts'
import { measure, digest } from '../assets/study.mjs'
import { unpackGlb } from '../assets/meshopt.mjs'
import { surfaceTypes } from './surface-maps.mjs'

const io = await createModelIO()
export const directory = 'public/models/aviation'
export const catalogue = 'src/aviation/published.json'

const vec = value => Array.isArray(value) && value.length === 3 && value.every(Number.isFinite)

// Blender can triangulate a cap with collinear rim vertices into empty
// faces. Inspect the exported coordinates once per mesh, including shared
// meshes. Small hardware has valid sub-millimetre faces, so use no epsilon.
export function checkFaces(label, positions, indices) {
  assert.ok(positions.length > 0 && positions.length % 3 === 0, label + ' incomplete vertex')
  const count = indices?.length ?? positions.length / 3
  assert.ok(count > 0 && count % 3 === 0, label + ' incomplete triangle')
  for (let i = 0; i < count; i += 3) {
    const a = indices ? 3 * indices[i] : 3 * i
    const b = indices ? 3 * indices[i + 1] : a + 3
    const c = indices ? 3 * indices[i + 2] : a + 6
    const x = positions[b] - positions[a], u = positions[c] - positions[a]
    const y = positions[b+1] - positions[a+1], v = positions[c+1] - positions[a+1]
    const z = positions[b+2] - positions[a+2], w = positions[c+2] - positions[a+2]
    const nx = y*w - z*v, ny = z*u - x*w, nz = x*v - y*u
    if (!Number.isFinite(nx) || !Number.isFinite(ny) || !Number.isFinite(nz)) assert.fail(label + ' invalid vertex at triangle ' + i / 3)
    if (nx === 0 && ny === 0 && nz === 0) assert.fail(label + ' zero area at triangle ' + i / 3)
  }
}

// Test the actual GLB UV coordinates after float32 conversion and the V
// flip. If a single triangle collapses, the normal map has no tangent frame
// there, even when the other triangles in the same primitive are fine.
export function checkSurfaceUV(label, uv, indices) {
  assert.ok(uv.length > 0 && uv.length % 2 === 0, label + ' incomplete UV pair')
  for (let i=0; i<uv.length; i++) {
    if (!Number.isFinite(uv[i])) assert.fail(label + ' invalid UV at vertex ' + Math.floor(i/2))
  }
  const count = indices?.length ?? uv.length / 2
  assert.ok(count > 0 && count % 3 === 0, label + ' incomplete UV triangle')
  for (let i = 0; i < count; i += 3) {
    const a = 2 * (indices ? indices[i] : i)
    const b = 2 * (indices ? indices[i+1] : i+1)
    const c = 2 * (indices ? indices[i+2] : i+2)
    const det = (uv[b]-uv[a])*(uv[c+1]-uv[a+1]) - (uv[c]-uv[a])*(uv[b+1]-uv[a+1])
    if (!Number.isFinite(det)) assert.fail(label + ' invalid UV at triangle ' + i / 3)
    if (det === 0) assert.fail(label + ' collapsed UVs at triangle ' + i / 3)
  }
}

// Read the delivered materials, not the Blender recipe. A shader that looks
// right in Blender can silently lose factors or UVs during glTF conversion.
function checkFinishes(id, root) {
  const tagged = root.listMaterials().filter(mat => mat.getExtras().aircraftFinish)
  const expected = root.listScenes()[0].listChildren()[0].getExtras().surfaceMaterials
  if (expected === undefined && !tagged.length) return {}
  assert.equal(tagged.length, expected, id + ' finish count')
  const mapped = new Set()
  const types = new Set()
  for (const mat of tagged) {
    const label = id + ' / ' + mat.getName()
    const kind = mat.getExtras().aircraftFinish
    types.add(kind)
    if (kind === 'glass') {
      assert.ok(mat.getExtension('KHR_materials_clearcoat')?.getClearcoatFactor() > 0, label + ' coating')
      continue
    }
    if (kind === 'chrome' || kind === 'trim') continue
    assert.ok(surfaceTypes.includes(kind), label + ' unknown surface')
    assert.ok(mat.getNormalTexture() && mat.getNormalScale() > 0, label + ' missing relief')
    assert.ok(mat.getMetallicRoughnessTexture() && mat.getRoughnessFactor() > 0, label + ' missing roughness')
    if (mat.getBaseColorTexture()) {
      assert.ok(mat.getBaseColorFactor().slice(0,3).some(v => v < 1), label + ' missing pigment')
    }
    mapped.add(mat)
  }
  for (const mesh of root.listMeshes()) {
    for (const prim of mesh.listPrimitives()) {
      if (!mapped.has(prim.getMaterial())) continue
      const uv = prim.getAttribute('TEXCOORD_0')
      const label = id + ' / ' + mesh.getName()
      assert.equal(uv?.getCount(), prim.getAttribute('POSITION').getCount(), label + ' UV count')
      checkSurfaceUV(label, uv.getArray(), prim.getIndices()?.getArray())
    }
  }
  for (const texture of root.listTextures()) {
    assert.ok(!texture.getURI() && texture.getImage()?.length, id + ' texture must be embedded')
  }
  return { finishes: { materials: tagged.length, mapped: mapped.size, images: root.listTextures().length,
    types: [...types].sort() } }
}

export async function inspect(id, study) {
  const { root, record } = await measure(io, directory, id, study)
  for (const mesh of root.listMeshes()) {
    for (const p of mesh.listPrimitives()) {
      checkFaces(id + ' / ' + mesh.getName(), p.getAttribute('POSITION').getArray(), p.getIndices()?.getArray())
    }
  }
  const motions = {}
  const joints = new Map()
  for (const node of root.listNodes()) {
    const { motion, axis, degrees, travel, part, sequence } = node.getExtras()
    if (!motion) continue
    joints.set(part, (joints.get(part) ?? 0) + 1)
    const label = id + ' / ' + part
    assert.ok(vec(axis) && Math.abs(Math.hypot(...axis)-1) < .001, label + ' hinge direction')
    assert.ok(Number.isFinite(degrees) && (degrees || travel), label + ' motion range')
    assert.ok(!travel || vec(travel), label + ' displacement')
    if (sequence !== undefined || (id === 'concorde' && ['nose','visor'].includes(motion))) {
      assert.ok(Array.isArray(sequence) && sequence.length >= 4 && sequence.length % 2 === 0,
        label + ' stroke / displacement pairs')
      assert.ok(sequence.every(n => Number.isFinite(n) && n >= 0 && n <= 1), label + ' stroke limits')
      assert.deepEqual(sequence.slice(0, 2), [0, 0], label + ' resting position')
      assert.equal(sequence.at(-2), 1, label + ' last stroke')
      // A door may have fully opened and already closed at this point.
      assert.ok(sequence.some((value, i) => i%2 && value === 1), label + ' full travel')
      if (id === 'concorde') assert.equal(sequence.at(-1), 1, label + ' final position')
      for (let i = 2; i < sequence.length; i += 2) {
        assert.ok(sequence[i] > sequence[i-2], label + ' stroke order')
      }
    }
    assert.ok(node.getScale().every(v => v > 0), label + ' hinge scale')
    assert.ok(node.listChildren().length || node.getMesh(), label + ' mobile part missing')
    motions[motion] = (motions[motion] ?? 0) + 1
  }
  assert.ok(Object.keys(motions).length > 0, id + ' missing motion')
  for (const [key, part] of Object.entries(study.follow ?? {})) {
    assert.ok(Object.hasOwn(study.shots, key), id + ' unknown tracking view ' + key)
    assert.equal(joints.get(part), 1, id + ' unique camera joint ' + part)
  }
  if (study.vertexColors) {
    assert.ok(root.listMeshes().some(mesh => mesh.listPrimitives().some(p =>
      p.getAttribute('COLOR_0'))), id + ' missing vertex colors')
  }
  const raw = await unpackGlb(await readFile(directory + '/' + id + '.glb'))
  return { ...record, motions, ...checkFinishes(id, root), sourceBytes: raw.length, sourceSHA256: digest(raw) }
}
