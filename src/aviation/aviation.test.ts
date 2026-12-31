import test from 'node:test'
import assert from 'node:assert/strict'
import { BoxGeometry, Group, Mesh, PerspectiveCamera, Quaternion, Vector3 } from 'three'
import { batchStudy } from '../components/batchStudy'
import { DEFAULT_MODEL_FILTERS, filterModels, libraryModelById } from '../data/model-library'
import { readRoute } from '../data/navigation'
import { comparisonHash } from '../scale/links'
import { measure } from '../scale/layout'
import { linkMechanisms } from './motion'
import { followJoints } from './follow'
import { aircraft, airAsset, airframe, aircraftPath, motionLabel } from './specs'
import published from './published.json'

test('the aviation catalogue connects each measured model to its own views and references', () => {
  const subset = filterModels({ ...DEFAULT_MODEL_FILTERS, type:'aircraft', brand:'aviation', source:'reconstructed' })
  assert.deepEqual(Object.keys(published), aircraft)
  assert.deepEqual(new Set(subset.map(model => model.id)), new Set(aircraft))
  for (const id of aircraft) {
    const study = airframe(id), spec = airAsset(id)
    const model = libraryModelById[id]
    for (const key of Object.keys(spec.motions)) assert.ok(motionLabel(id, key), id + ' / ' + key)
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

test('leading-edge panels and the boarding ladder have distinct display labels', () => {
  assert.equal(published['northrop-b-2a'].motions.lift, 2)
  assert.equal(published['sukhoi-su-57'].motions.leadingEdge, 4)
  assert.equal(motionLabel('northrop-b-2a', 'lift'), '登机梯')
  assert.equal(motionLabel('sukhoi-su-57', 'leadingEdge'), '可动边条与前缘翼面')
  assert.equal(motionLabel('chengdu-j-20', 'elevator'), '鸭翼')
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

test('detail tracking uses current joint position and preserves pan, orbit and reset', () => {
  const scene = new Group(), airframe = new Group(), support = new Group(), pod = new Group()
  scene.add(airframe)
  airframe.add(support)
  support.add(pod)
  airframe.position.set(2, 1, 0)
  airframe.userData = { part:'body', motion:'rise' }
  support.position.set(1, 0, 0)
  pod.position.set(0, 1, -2)
  pod.userData = { part:'tilt', motion:'tilt' }
  const model = batchStudy(scene, true)
  const [body, tilt] = model.joints
  const track = followJoints(model.joints)
  const at = [3, 2, 3]
  const camera = new PerspectiveCamera()
  const target0 = new Vector3(3, 3, -2), position0 = target0.clone().add(new Vector3(3, 4, 0))
  const target = target0.clone().add(new Vector3(0, 0, 1))
  camera.position.copy(target).add(new Vector3(-4, 0, -3))
  const orbit = { target0, position0, target, object: camera, enabled: true }
  const before = [camera.position, target, position0, target0].map(p => p.clone())
  body.position.y += 2
  tilt.rotation.x = Math.PI/2
  for (let i = 0; i < 3; ++i) track(orbit, 'tilt', at)
  const delta = new Vector3(0, 1, 1)
  const changed = () => [camera.position, target, position0, target0].map((p, i) => p.clone().sub(before[i]))
  for (const v of changed()) assert.ok(v.distanceTo(delta) < 1e-8)
  body.position.y = 1
  tilt.rotation.x = 0
  orbit.enabled = false
  track(orbit, 'tilt', at)
  for (const v of changed()) assert.ok(v.distanceTo(delta) < 1e-8)
  orbit.enabled = true
  track(orbit, 'tilt', at)
  for (const v of changed()) assert.ok(v.length() < 1e-8)
  model.dispose()
})

test('the visor moves first, rides the nose through both droop settings and returns last', () => {
  const nose = new Group(), visor = new Group()
  nose.position.set(.01, 3.683, 24.404)
  nose.userData = {
    motion:'nose', axis:[1,0,0], degrees:12.5,
    sequence:[0,0, .295,0, .512,.4, .606,.4, .916,1, 1,1],
  }
  visor.position.set(0,1.547,2.284)
  visor.userData = {
    motion:'visor', axis:[1,0,0], degrees:-3.745, travel:[0,-.817,-.474],
    sequence:[0,0, .263,1, 1,1],
  }
  nose.add(visor)
  const rest = visor.position.clone(), delta = new Vector3(0,-.474,.817)
  const setTime = linkMechanisms([nose,visor])
  function check(stroke: number, angle: number, travel: number, returning = false) {
    const time = 4*Math.acos(1-2*stroke)/Math.PI
    setTime(returning ? 8-time : time)
    const point = rest.clone().addScaledVector(delta,travel)
      .applyAxisAngle(new Vector3(1,0,0), angle*Math.PI/180)
      .add(nose.position)
    assert.ok(visor.getWorldPosition(new Vector3()).distanceTo(point) < 1e-7)
    assert.ok(Math.abs(visor.rotation.x + 3.745*travel*Math.PI/180) < 1e-7)
  }
  check(0,0,0)
  check(.263/4,0,.15625)
  check(.28,0,1)
  check(.55,5,1)
  check(1,12.5,1)
  check((.606+.916)/2,8.75,1,true)
  check(.54,5,1,true)
  check(.28,0,1,true)
  check(0,0,0,true)
})

test('a sequenced joint can hold full travel and close before the end of the stroke', () => {
  const cover = new Group()
  cover.userData = {
    motion:'gear', axis:[0,1,0], degrees:90, travel:[0,0,.25],
    sequence:[0,0, .09,1, .412,1, .587,0, 1,0],
  }
  const setTime = linkMechanisms([cover])
  const poses = [[0,0],[.045,.5],[.1,1],[.4,1],[.4995,.5],[.8,0],[1,0]]
  for (const [stroke,fraction] of poses) {
    const t = 4*Math.acos(1-2*stroke)/Math.PI
    for (const at of [t,8-t]) {
      setTime(at)
      assert.ok(Math.abs(cover.rotation.z + fraction*Math.PI/2) < 1e-7)
      assert.ok(Math.abs(cover.position.y - .25*fraction) < 1e-7)
    }
  }
})
