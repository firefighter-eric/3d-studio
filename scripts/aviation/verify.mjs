import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { createModelIO } from '../assets/gltf.ts'
import { measure, digest } from '../assets/study.mjs'
import { unpackGlb } from '../assets/meshopt.mjs'

const io = await createModelIO()
export const directory = 'public/models/aviation'
export const catalogue = 'src/aviation/published.json'

const vec = value => Array.isArray(value) && value.length === 3 && value.every(Number.isFinite)

export async function inspect(id, study) {
  const { root, record } = await measure(io, directory, id, study)
  const motions = {}
  for (const node of root.listNodes()) {
    const { motion, axis, degrees, travel, part } = node.getExtras()
    if (!motion) continue
    const label = id + ' / ' + part
    assert.ok(vec(axis) && Math.abs(Math.hypot(...axis)-1) < .001, label + ' hinge direction')
    assert.ok(Number.isFinite(degrees) && (degrees || travel), label + ' motion range')
    assert.ok(!travel || vec(travel), label + ' displacement')
    assert.ok(node.getScale().every(v => v > 0), label + ' hinge scale')
    assert.ok(node.listChildren().length || node.getMesh(), label + ' mobile part missing')
    motions[motion] = (motions[motion] ?? 0) + 1
  }
  assert.ok(Object.keys(motions).length > 0, id + ' missing motion')
  if (study.vertexColors) {
    assert.ok(root.listMeshes().some(mesh => mesh.listPrimitives().some(p =>
      p.getAttribute('COLOR_0'))), id + ' missing vertex colors')
  }
  const raw = await unpackGlb(await readFile(directory + '/' + id + '.glb'))
  return { ...record, motions, sourceBytes: raw.length, sourceSHA256: digest(raw) }
}
