import test from 'node:test'
import assert from 'node:assert/strict'
import * as THREE from 'three'
import { createRefCounter, disposeObjectResources } from './useManagedGLTF'

test('createRefCounter shares references and only evicts once the last holder releases', async () => {
  const counter = createRefCounter(20)
  let evictions = 0
  assert.equal(counter.acquire('/models/a.glb'), 1)
  assert.equal(counter.acquire('/models/a.glb'), 2)
  assert.equal(counter.release('/models/a.glb', () => { evictions++ }), 1)
  await new Promise(resolve => setTimeout(resolve, 35))
  assert.equal(evictions, 0)

  // Re-acquiring inside the grace period cancels pending eviction (StrictMode / rapid switch).
  assert.equal(counter.release('/models/a.glb', () => { evictions++ }), 0)
  assert.equal(counter.acquire('/models/a.glb'), 1)
  await new Promise(resolve => setTimeout(resolve, 35))
  assert.equal(evictions, 0)

  assert.equal(counter.release('/models/a.glb', () => { evictions++ }), 0)
  await new Promise(resolve => setTimeout(resolve, 35))
  assert.equal(evictions, 1)
  assert.equal(counter.count('/models/a.glb'), 0)
})

test('disposeObjectResources disposes geometries, materials and textures once each', () => {
  let geoDisposes = 0
  let matDisposes = 0
  let texDisposes = 0

  const geometry = new THREE.BoxGeometry(1, 1, 1)
  const originalGeoDispose = geometry.dispose.bind(geometry)
  geometry.dispose = () => { geoDisposes++; originalGeoDispose() }

  const texture = new THREE.DataTexture(new Uint8Array(4), 1, 1)
  const originalTexDispose = texture.dispose.bind(texture)
  texture.dispose = () => { texDisposes++; originalTexDispose() }

  const material = new THREE.MeshStandardMaterial({ map: texture })
  const originalMatDispose = material.dispose.bind(material)
  material.dispose = () => { matDisposes++; originalMatDispose() }

  const root = new THREE.Group()
  root.add(new THREE.Mesh(geometry, material), new THREE.Mesh(geometry, [material]))
  disposeObjectResources(root)

  assert.equal(geoDisposes, 1)
  assert.equal(matDisposes, 1)
  assert.equal(texDisposes, 1)
})
