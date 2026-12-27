import assert from 'node:assert/strict'
import test from 'node:test'
import { Box3, BoxGeometry, Group, Mesh, MeshStandardMaterial, Vector3 } from 'three'
import { arrange, measure, streetView } from '../scale/layout'
import { comparisonHash } from '../scale/links'
import { readRoute } from '../data/navigation'
import { DEFAULT_MODEL_FILTERS, filterModels, libraryModelById } from '../data/model-library'
import { buildings, envelope, study } from './specs'
import { batchBuilding } from './Building'
import published from './published.json'

test('building links, photo credits and camera presets are available for the exact asset list', () => {
  assert.deepEqual(Object.keys(published), buildings)
  const set = filterModels({ ...DEFAULT_MODEL_FILTERS, type:'building', brand:'architecture', source:'reconstructed' })
  assert.deepEqual(new Set(set.map(b=>b.id)),new Set(buildings))
  for (const id of buildings) {
    const record = study(id), model = libraryModelById[id]
    assert.equal(model.triangles,envelope(id).triangles)
    assert.ok(record.sources.length>1)
    for (const [label,url] of record.sources) assert.ok(label && /^https?:/.test(new URL(url).protocol))
    assert.ok(record.shots.hero && Object.keys(record.shots).length>=4)
    for (const shot of Object.values(record.shots)) {
      assert.ok(shot.label && shot.lens>0 && shot.eye.length===3 && shot.at.length===3)
      assert.ok(shot.frame[0]>0 && shot.frame[1]>0)
    }
    assert.deepEqual(readRoute(comparisonHash([id])).comparison?.ids,[id])
    const [width,height,depth] = envelope(id).size
    const box = new Box3().setFromCenterAndSize(new Vector3(0,height/2,0),new Vector3(width,height,depth))
    const reference = { subject:'person' as const, bounds:new Box3(new Vector3(-.24,0,-.13),new Vector3(.24,1.75,.13)) }
    const row = arrange([{subject:id,bounds:box},reference])
    const person = row.items.find(s=>s.subject==='person')!
    assert.ok(row.street && Number.isFinite(row.street.length()))
    assert.equal(person.x,row.street.x)
    assert.ok(person.height===1.75 && Math.abs(streetView(row.street).position.y-row.street.y-1.62)<.0001)
    const multi = arrange([{subject:id,bounds:box},reference,{subject:'tesla-model-3',bounds:box}])
    assert.equal(multi.street,undefined)
    assert.ok(multi.width>width*2)
  }
})

test('batching linked glass and cladding keeps every vertex in its original world position', () => {
  const scene = new Group(), group = new Group(), box = new BoxGeometry(2,4,1)
  const glass = new MeshStandardMaterial({transparent:true,opacity:.52})
  scene.add(group)
  group.position.set(.8,16.2,-2)
  group.rotation.y = .59
  for (let i=0;i<5;i++) {
    const copy = new Mesh(box,glass)
    copy.position.set(i*5,2,0)
    copy.rotation.y = .14*i
    group.add(copy)
  }
  group.add(new Mesh(box,new MeshStandardMaterial()))
  const before = measure(scene)
  const model = batchBuilding(scene)
  assert.equal(model.root.children.length,2)
  const after = measure(model.root)
  assert.ok(before.min.distanceTo(after.min)<.00001 && before.max.distanceTo(after.max)<.00001)
  model.dispose()
  assert.ok(scene.children[0]===group && group.children.length===6)
  assert.ok(before.equals(measure(scene)))
})
