import test from 'node:test'
import assert from 'node:assert/strict'
import { existsSync } from 'node:fs'
import { getBounds, NodeIO } from '@gltf-transform/core'
import { Box3, BoxGeometry, BufferGeometry, Float32BufferAttribute, Group, InstancedMesh, Matrix4,
  Mesh, MeshBasicMaterial, PerspectiveCamera, Quaternion, Vector3 } from 'three'
import { createInstances, MAX_ADDITIONS } from '../data/catalog'
import { libraryModelById } from '../data/model-library'
import { readRoute } from '../data/navigation'
import { presentAtScale } from '../components/modelVR'
import { comparisonHash, fromBase, measurable, samples } from './links'
import { arrange, fieldOfView, framing, measure, nameOfSize, niceStep } from './layout'

test('metric links preserve repeats and do not edit the stage or admit unscaled assets', () => {
  const stored = createInstances(['tesla-model-3', 'rocket', 'tesla-model-3'], [])
  const before = structuredClone(stored)
  const c = readRoute(fromBase(stored.map(i => i.assetId))).comparison
  assert.deepEqual(c, { ids: ['tesla-model-3', 'tesla-model-3'], figure: true })
  assert.deepEqual(stored, before)
  assert.equal(readRoute('#scenes/moonbase').comparison, undefined)
  assert.deepEqual(readRoute('#scenes/moonbase?scale=real').comparison?.ids, samples)
  const junk = ['flight16-earth', 'basalt', 'launchpad', 'antenna', 'rocket', 'constructor', '__proto__', 'person']
  assert.deepEqual(readRoute(comparisonHash(junk, false)).comparison, { ids: [], figure: true })
  const many = readRoute(comparisonHash([...junk, ...Array(30).fill('falcon-9')],false)).comparison!
  assert.equal(many.ids.length, MAX_ADDITIONS)
  assert.equal(many.figure, false)
  for (const m of Object.values(libraryModelById)) {
    if (measurable(m.id)) assert.ok(m.download && existsSync('public' + m.download), m.id)
  }
})

test('Blender reference really runs from the floor to 1.750 metres', async () => {
  const doc = await new NodeIO().read('public/models/architecture/scale-figure.glb')
  const { min, max } = getBounds(doc.getRoot().listScenes()[0])
  assert.ok(Math.abs(min[1]) < 1e-5 && Math.abs(max[1] - 1.75) < 1e-5)
})

test('measure transformed vertices including repeated instances, excluding hidden shapes', () => {
  const scene = new Group()
  scene.position.set(-2,10,-3)
  const triangle = new BufferGeometry()
  triangle.setAttribute('position', new Float32BufferAttribute([0,0,0, 1,0,0, 0,1,0],3))
  const instances = new InstancedMesh(triangle,new MeshBasicMaterial(),2)
  instances.setMatrixAt(0, new Matrix4().makeRotationZ(Math.PI/4))
  instances.setMatrixAt(1, new Matrix4().makeTranslation(5, -2, 4))
  const hidden = new Mesh(new BoxGeometry(80,80,80))
  hidden.visible = false
  scene.add(instances, hidden)
  const { min,max } = measure(scene)
  assert.ok(min.distanceTo(new Vector3(-2 - Math.SQRT1_2,8,-3)) < 1e-6)
  assert.ok(max.distanceTo(new Vector3(4,10 + Math.SQRT1_2,1)) < 1e-6)
  assert.throws(() => measure(new Group()))
})

test('all sizes share a baseline and individual framing changes only the camera', () => {
  const box = (w:number,h:number,d:number) => new Box3().setFromCenterAndSize(new Vector3(-3,8,-5),new Vector3(w,h,d))
  const input = [
    { subject: 'super-heavy-b23' as const, bounds: box(17.55,72.3,14.43) },
    { subject: 'dji-osmo-360' as const, bounds: box(.061,.081,.0363) },
    { subject: 'person' as const, bounds: box(.47,1.75,.30) },
    { subject: 'starbase-coast' as const, bounds: box(5968,26.7,5404) },
  ]
  const row = arrange(input)
  assert.deepEqual(row.items.map(s => s.index), [1,2,3,0])
  let end = -Infinity
  for (const item of row.items) {
    const bound = input[item.index].bounds.clone().translate(item.shift)
    assert.equal(bound.min.y, 0)
    assert.equal(bound.max.z, 0)
    assert.ok(bound.min.x > end)
    end = bound.max.x
    const eye = framing(item, 340, 440, true)
    assert.equal(eye.position.y,1.62)
    assert.ok(eye.target.y <= item.height && eye.position.z > 0)
    for (const [w,h] of [[286,395],[960,712],[1500,400]]) {
      const camera = new PerspectiveCamera(fieldOfView,w/h,.00001,1e6)
      const { target,position } = framing(item,w,h,false)
      camera.position.copy(position)
      camera.lookAt(target)
      camera.updateMatrixWorld(true)
      for (const a of [bound.min,bound.max]) for (const b of [bound.min,bound.max]) for (const c of [bound.min,bound.max]) {
        const p = new Vector3(a.x,b.y,c.z).project(camera)
        assert.ok(Math.abs(p.x) < .91 && Math.abs(p.y) <= 1 - 165 / h && Math.abs(p.z) <= 1)
      }
    }
  }
  assert.equal(nameOfSize(row.items[0].height),'81 mm')
  assert.equal(nameOfSize(1.75),'1.75 m')
  assert.equal(nameOfSize(5968),'5.968 km')
  assert.deepEqual([.009,.06,.21,1100].map(niceStep),[.005,.05,.2,1000])
})

test('room-scale VR never resizes and restores the camera for both reference spaces', () => {
  for (const floor of [true,false]) {
    const model = new Group(), camera = new PerspectiveCamera(41,1,.1,600)
    const controls = { enabled:true }
    const walk = presentAtScale(model,camera,controls,{x:10,z:32},floor)
    const head = {position:new Vector3(1,1.4,2),orientation:new Quaternion()}
    walk.frame(head,.03,[])
    const start = model.position.clone()
    assert.ok(start.distanceTo(new Vector3(-9,floor ? 0 : -.22,-30)) < 1e-6)
    head.position.x++
    walk.frame(head,.03,[])
    assert.deepEqual(model.position,start)
    walk.frame(head,.03,[{ gamepad:{ axes:[0,0,0,-1] } }])
    assert.ok(model.position.z > -30)
    assert.deepEqual(model.scale.toArray(),[1,1,1])
    walk.recenter()
    walk.frame(head,.03,[])
    assert.equal(model.position.x,-8)
    walk.restore()
    assert.ok(controls.enabled)
    assert.equal(camera.far,600)
    assert.equal(model.position.length(),0)
  }
})
