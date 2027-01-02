import assert from 'node:assert/strict'
import test from 'node:test'
import { BoxGeometry, Group, Mesh, MeshPhysicalMaterial, PerspectiveCamera, Texture } from 'three'
import { spherePuckFinish } from './spherePuckFinish'

test('Sphere keeps the screens and hardware intact and restores full detail on approach, cutaway and cleanup', () => {
  const texture = new Texture()
  texture.name = 'finish-satin-mr'
  const original = new MeshPhysicalMaterial({ roughness: .4, roughnessMap: texture, metalnessMap: texture,
    normalMap: new Texture(), clearcoat: .235 })
  original.name = 'Arc.puck.001'
  original.userData.studioFinish = 'anodised'
  const screen = original.clone()
  screen.name = 'Arc.light-field.001'
  const geometry = new BoxGeometry()
  const a = new Mesh(geometry, original), b = a.clone(), field = new Mesh(geometry, screen)
  const scene = new Group().add(a, b, field)
  const camera = new PerspectiveCamera(50, 1, .01, 1000)
  const finish = spherePuckFinish(scene)
  camera.position.set(0, 32.9184, 326)
  finish.update(camera, 1500, false)
  const distant = a.material
  assert.notEqual(distant, original)
  assert.equal(b.material, distant)
  assert.equal(field.material, screen)
  assert.equal(distant.normalMap, null)
  assert.equal(distant.roughness, .4 * .8037)
  assert.equal(distant.metalness, original.metalness)
  assert.equal(a.geometry, geometry)
  finish.update(camera, 1500, true)
  assert.equal(a.material, original)
  finish.update(camera, 1500, false)
  camera.position.z = 128
  finish.update(camera, 1500, false)
  assert.equal(a.material, distant)
  camera.position.z = 80
  finish.update(camera, 1500, false)
  assert.equal(a.material, original)
  assert.equal(original.roughnessMap, texture)
  camera.position.z = 326
  finish.update(camera, 1500, false)
  let disposed = 0
  distant.addEventListener('dispose', () => ++disposed)
  finish.dispose()
  assert.equal(disposed, 1)
  assert.equal(b.material, original)
})
