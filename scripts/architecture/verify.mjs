import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFile } from 'node:fs/promises'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import draco from 'draco3dgltf'

export const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({
  'draco3d.decoder': await draco.createDecoderModule(),
  'draco3d.encoder': await draco.createEncoderModule(),
})
export const digest = data => createHash('sha256').update(data).digest('hex')
export const directory = 'public/models/architecture'
export const catalogue = 'src/architecture/published.json'

// A roof overhang or an extended bridge can be much wider than the plan
// dimension on a drawing. Check named mesh extents independently, in the
// same world frame as the complete model. Count linked placements too.
export function checkComponents(id, control, placements, bounds) {
  for (const [part, count] of Object.entries(control.counts ?? {})) {
    assert.equal(placements.get(part), count, id + ' / ' + part + ' placements')
  }
  for (const [part, expected] of Object.entries(control.meshSizes ?? {})) {
    const box = bounds.get(part)
    assert.ok(box && expected.length === 3, id + ' / ' + part + ' bounds')
    for (const [k, target] of expected.entries()) {
      const size = box.max[k] - box.min[k]
      assert.ok(Math.abs(size - target) <= control.tolerance,
        id + ' / ' + part + ' axis ' + k + ' measured ' + size + ' expected ' + target)
    }
  }
}

export async function inspect(id, study) {
  const data = await readFile(directory + '/' + id + '.glb')
  const root = (await io.readBinary(data)).getRoot()
  assert.equal(root.listScenes().length, 1)
  const scene = root.listScenes()[0]
  const source = scene.listChildren()[0].getExtras()
  assert.equal(source.part, id)
  assert.equal(source.authoring, 'Blender MCP')
  assert.equal(source.units, 'metres')
  const min = [Infinity,Infinity,Infinity], max = min.map(v => -v)
  const parts = new Map()
  const layers = new Set()
  const bounds = new Map(Object.keys(study.control.meshSizes ?? {}).map(part =>
    [part, { min: [...min], max: [...max] }]))
  let triangles = 0, instances = 0
  const exteriorMask = study.exteriorBase == null ? null : new Set(study.shots.hero.hide)
  let exteriorBase = Infinity
  // Inspect the exported vertices, with all ancestor transformations applied.
  scene.traverse(node => {
    const { part, display_layer: layer } = node.getExtras()
    if (layer) layers.add(layer)
    if (part) parts.set(part, (parts.get(part) ?? 0) + 1)
    const box = bounds.get(part)
    const mesh = node.getMesh()
    if (!mesh) return
    instances++
    let exterior = !!exteriorMask
    if (exteriorMask) {
      for (let p = node; p; p = p.getParentNode()) {
        if (exteriorMask.has(p.getExtras().display_layer)) { exterior = false; break }
      }
    }
    const m = node.getWorldMatrix(), v = []
    for (const p of mesh.listPrimitives()) {
      const positions = p.getAttribute('POSITION')
      assert.ok(positions && p.getMaterial() && p.getAttribute('NORMAL'), id + ' / ' + part)
      assert.equal(p.getMode(), 4)
      triangles += (p.getIndices() ?? positions).getCount() / 3
      for (let i=0, n=positions.getCount();i<n;i++) {
        positions.getElement(i,v)
        for (let k=0;k<3;k++) {
          const a = v[0]*m[k] + v[1]*m[4+k] + v[2]*m[8+k] + m[12+k]
          if (exterior && k === 1) exteriorBase = Math.min(exteriorBase,a)
          min[k] = Math.min(a,min[k])
          max[k] = Math.max(a,max[k])
          if (box) {
            box.min[k] = Math.min(a,box.min[k])
            box.max[k] = Math.max(a,box.max[k])
          }
        }
      }
    }
  })
  checkComponents(id, study.control, parts, bounds)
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
  const size = max.map((v,i) => +(v-min[i]).toFixed(4))
  assert.ok(Math.abs(min[1]) <= .02, id + ' floor at ' + min[1])
  assert.ok(Number.isSafeInteger(Math.round(triangles)) && Math.abs(triangles-Math.round(triangles))<.001)
  assert.ok(triangles > 100000, id + ' detail regression')
  for (const name of study.parts) assert.ok(parts.has(name), id + ' / ' + name)
  for (const [axis, metres] of study.control.size.entries()) {
    assert.ok(Math.abs(metres-size[axis]) <= study.control.tolerance,
      id + ' exported envelope ' + size + ' expected ' + study.control.size)
  }
  return { size, triangles: Math.round(triangles), instances, meshes: root.listMeshes().length,
    bytes: data.length, sha256: digest(data) }
}
