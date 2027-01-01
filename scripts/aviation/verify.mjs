import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { createModelIO } from '../assets/gltf.ts'
import { measure, digest } from '../assets/study.mjs'
import { unpackGlb } from '../assets/meshopt.mjs'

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
  return { ...record, motions, sourceBytes: raw.length, sourceSHA256: digest(raw) }
}
