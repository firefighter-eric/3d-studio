import assert from 'node:assert/strict'
import { createModelIO } from '../assets/gltf.ts'
import { measure } from '../assets/study.mjs'
export { digest, checkComponents } from '../assets/study.mjs'

export const io = await createModelIO({ encodeDraco: true })
export const directory = 'public/models/architecture'
export const catalogue = 'src/architecture/published.json'

export async function inspect(id, study) {
  const { record, layers, exteriorBase, exteriorMask } = await measure(io, directory, id, study)
  if (exteriorMask) {
    const { layer, level } = study.exteriorBase
    assert.ok(exteriorMask.size && layers.has(layer) && !exteriorMask.has(layer), id + ' exterior plinth')
    assert.ok(level >= 0 && level <= study.grade, id + ' exterior datum')
    assert.ok(Math.abs(exteriorBase - level) <= study.control.tolerance,
      id + ' exterior shadow floor measured ' + exteriorBase)
  }
  for (const layer of study.metricHide ?? []) {
    assert.ok(layers.has(layer), id + ' / scale unknown display layer ' + layer)
  }
  for (const [key, view] of Object.entries(study.shots)) {
    for (const layer of view.hide ?? []) {
      assert.ok(layers.has(layer), id + ' / ' + key + ' unknown display layer ' + layer)
    }
  }
  return record
}
