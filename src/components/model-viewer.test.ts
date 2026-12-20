import test from 'node:test'
import assert from 'node:assert/strict'
import { BoxGeometry, Color, Group, Mesh, PerspectiveCamera, Quaternion, Scene, Vector3 } from 'three'
import { OrbitControls } from 'three-stdlib'
import { modelViewHash, readRoute } from '../data/navigation'
import { presentModel } from './modelVR'
import { rememberOrbit } from './orbitFraming'

test('solo links keep supported configurations and ignore incompatible or untrusted parameters', () => {
  assert.equal(modelViewHash('starship', { solo: true }), '#models/starship?solo=1')
  assert.equal(modelViewHash('starship', { solo: false, variant: 'default' }), '#models/starship')
  const camera = { solo: true, lens: 'sony-fe-50mm-gm' } as const
  assert.deepEqual(readRoute(modelViewHash('sony-alpha-1-ii', camera)).modelView, camera)
  const drone = { solo: true, variant: 'folded' }
  assert.deepEqual(readRoute(modelViewHash('dji-mavic-4-pro', drone)).modelView, drone)
  assert.deepEqual(readRoute('#models/sony-alpha-1-ii?solo=1&lens=canon-rf-50mm-l').modelView, { solo: true })
  for (const path of ['models', 'models/unknown', 'scenes/moonbase', 'games/starflight']) {
    assert.equal(readRoute('#' + path + '?solo=1').modelView, undefined)
  }
  assert.equal(readRoute('#models/dji-inspire-3?solo=no&variant=__proto__').modelView, undefined)
})

const close = (a: Vector3, b: Vector3) => assert.ok(a.distanceTo(b) < 1e-6, a.toArray() + ' vs ' + b.toArray())

test('resizing preserves user orbit, zoom ratio and pan while reset uses the new fit', () => {
  const camera = new PerspectiveCamera()
  camera.position.set(0, 0, 10)
  const orbit = new OrbitControls(camera)
  orbit.saveState()
  assert.equal(rememberOrbit(orbit), undefined)
  orbit.target.set(1, .5, 0)
  camera.position.copy(orbit.target).add(new Vector3(3, 0, 4))
  orbit.update()
  const restore = rememberOrbit(orbit)!
  orbit.target.set(0, 2, 0)
  camera.position.set(0, 2, 20)
  orbit.update()
  orbit.saveState()
  restore()
  close(orbit.target, new Vector3(1, 2.5, 0))
  close(camera.position, new Vector3(7, 2.5, 8))
  orbit.reset()
  close(orbit.target, new Vector3(0, 2, 0))
  close(camera.position, new Vector3(0, 2, 20))
})

test('VR scales each exhibit to fit, anchors it in the room and restores the studio on exit', () => {
  for (const length of [.01, 7, 124]) {
    const scene = new Scene()
    const background = new Color('white')
    scene.background = background
    const model = new Group()
    const body = new Mesh(new BoxGeometry(length, length * .25, length * .5))
    body.position.set(3, -1.2, .6)
    model.add(body)
    const floor = new Mesh()
    scene.add(model, floor)
    const camera = new PerspectiveCamera(35, 1.7, .1, 100)
    camera.position.set(5, 3, 10)
    camera.lookAt(0, 0, 0)
    camera.setViewOffset(800, 600, -30, 21, 800, 600)
    const initial = camera.clone()
    const orbit = { enabled: true }
    const vr = presentModel(model, scene, camera, orbit)
    assert.ok(!floor.visible && !orbit.enabled && body.visible)
    assert.ok(!camera.view?.enabled)
    const head = { position: new Vector3(0, 1.6, 0), orientation: new Quaternion() }
    vr.frame(head, .01, [])
    const center = () => body.getWorldPosition(new Vector3())
    close(center(), new Vector3(0, 1.52, -1.55))
    assert.ok(Math.abs(model.scale.x * length - 1.12) < 1e-6)
    assert.ok(model.quaternion.angleTo(initial.quaternion.clone().invert()) < 1e-6)
    head.position.x += .25
    head.orientation.setFromAxisAngle(new Vector3(0, 1, 0), Math.PI / 2)
    vr.frame(head, .01, [])
    close(center(), new Vector3(0, 1.52, -1.55))
    const turn = model.quaternion.clone()
    vr.frame(head, 1, [{ gamepad: { axes: [0, 0, .8, -1] } }])
    assert.ok(model.quaternion.angleTo(turn) > 0 && model.scale.x * length > 1.12)
    close(center(), new Vector3(0, 1.52, -1.55))
    vr.recenter()
    vr.frame(head, .01, [])
    close(center(), new Vector3(-1.3, 1.52, 0))
    camera.position.set(2, 2, 2)
    vr.restore()
    close(center(), body.position)
    close(model.scale, new Vector3(1, 1, 1))
    close(camera.position, initial.position)
    assert.ok(floor.visible && orbit.enabled)
    assert.equal(scene.background, background)
    assert.deepEqual(camera.view, initial.view)
    assert.equal(camera.near, initial.near)
    assert.ok(camera.projectionMatrix.equals(initial.projectionMatrix))
  }
})
