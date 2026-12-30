import test from 'node:test'
import assert from 'node:assert/strict'
import { BoxGeometry, Group, Mesh, Quaternion, Vector3 } from 'three'
import { batchStudy } from '../components/batchStudy'
import { DEFAULT_MODEL_FILTERS, filterModels, libraryModelById } from '../data/model-library'
import { readRoute } from '../data/navigation'
import { comparisonHash } from '../scale/links'
import { measure } from '../scale/layout'
import { linkMechanisms } from './motion'
import { aircraft, airAsset, airframe, aircraftPath } from './specs'
import published from './published.json'

test('the aviation catalogue connects each measured model to its own views and references', () => {
  const subset = filterModels({ ...DEFAULT_MODEL_FILTERS, type:'aircraft', brand:'aviation', source:'reconstructed' })
  assert.deepEqual(Object.keys(published), aircraft)
  assert.deepEqual(new Set(subset.map(model => model.id)), new Set(aircraft))
  for (const id of aircraft) {
    const study = airframe(id), spec = airAsset(id)
    const model = libraryModelById[id]
    assert.equal(model.triangles, spec.triangles)
    assert.equal(model.download, aircraftPath(id) + '.glb')
    assert.equal(model.preview, aircraftPath(id) + '.webp')
    assert.ok(study.sources.length >= 2)
    for (const [label, url] of study.sources) assert.ok(label && /^https?:$/.test(new URL(url).protocol))
    assert.ok(study.shots.hero && Object.keys(study.shots).length >= 10)
    assert.deepEqual(Object.values(study.shotGroups).flat().sort(), Object.keys(study.shots).sort())
    for (const shot of Object.values(study.shots)) {
      assert.ok(shot.label && shot.lens > 0 && shot.eye.length === 3 && shot.at.length === 3)
      assert.ok(shot.frame[0] > 0 && shot.frame[1] > 0)
      assert.ok(new Vector3(...shot.eye).distanceTo(new Vector3(...shot.at)) > .17)
    }
    assert.deepEqual(readRoute(comparisonHash([id])).comparison?.ids,[id])
    assert.ok(filterModels({ ...DEFAULT_MODEL_FILTERS, query: study.english }).some(m => m.id === id))
  }
})

test('an aircraft registration is searchable without matching the B9 booster query', () => {
  for (const query of ['B-919A','B919A','COMAC C919','C-919','东航']) {
    assert.ok(filterModels({ ...DEFAULT_MODEL_FILTERS, query }).some(m => m.id === 'comac-c919'))
  }
  assert.ok(!filterModels({ ...DEFAULT_MODEL_FILTERS, query:'B9' }).some(m => m.id === 'comac-c919'))
})

test('nested hinges preserve mounted axes, local spin, parent translation and immutable shared geometry', () => {
  const scene = new Group(), nacelle = new Group(), carrier = new Group(), fan = new Group()
  scene.rotation.y = .32
  scene.position.set(1,2,3)
  nacelle.position.x = 1.25
  nacelle.rotation.y = .76
  nacelle.userData = { motion:'tilt', axis:[1,0,0], travel:[.2,.4,.1], degrees:90 }
  carrier.position.set(0,.12,.85)
  fan.rotation.x = .34
  fan.userData = { motion:'fan', axis:[0,1,0], degrees:180 }
  carrier.add(fan)
  nacelle.add(carrier)
  scene.add(nacelle)
  const blade = new Mesh(new BoxGeometry(.07,.92,.1))
  blade.position.y = .45
  const opposite = blade.clone()
  opposite.position.y *= -1
  fan.add(blade,opposite)
  scene.add(blade.clone())
  const a = batchStudy(scene, true), b = batchStudy(scene)
  const rest = measure(scene)
  const expectRest = (root: Group) => {
    const box = measure(root)
    assert.ok(box.min.distanceTo(rest.min) < 1e-6 && box.max.distanceTo(rest.max) < 1e-6)
  }
  expectRest(a.root)
  expectRest(b.root)
  assert.equal(a.joints.length,2)
  assert.equal(b.joints.length,0)
  const pose = linkMechanisms(a.joints)
  pose(4)
  const [joint,rotor] = a.joints
  assert.ok(joint.position.distanceTo(new Vector3(1.45,.1,-.4)) < 1e-10)
  const tilted = nacelle.quaternion.clone().multiply(new Quaternion().setFromAxisAngle(new Vector3(1,0,0),Math.PI/2))
  assert.ok(joint.quaternion.angleTo(tilted) < 1e-6)
  pose(.5)
  const turned = fan.quaternion.clone().multiply(new Quaternion().setFromAxisAngle(new Vector3(0,0,-1),Math.PI/2))
  assert.ok(rotor.quaternion.angleTo(turned) < 1e-6)
  assert.ok(measure(a.root).max.distanceTo(rest.max) > .03)
  expectRest(b.root)
  expectRest(scene)
  pose(0)
  expectRest(a.root)
  a.dispose()
  b.dispose()
})
