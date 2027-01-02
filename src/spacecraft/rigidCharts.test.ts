import test from 'node:test'
import assert from 'node:assert/strict'
import { BufferGeometry, Float32BufferAttribute, Group, InstancedMesh, Mesh, MeshStandardMaterial } from 'three'
import { instanceRigidParts } from './instances'

test('vehicle trim shares identical projected charts without touching the original meshes', () => {
  const root = new Group()
  const paint = new MeshStandardMaterial()
  paint.userData.studioFinish = 'paintedSteel'
  const geometry = new BufferGeometry()
  geometry.setIndex([0, 1, 2])
  geometry.setAttribute('position', new Float32BufferAttribute([0,0,0, 1,0,0, 0,1,0], 3))
  geometry.setAttribute('uv', new Float32BufferAttribute([0,0, 1,0, 0,1], 2))
  geometry.computeVertexNormals()
  function copy() {
    const part = new BufferGeometry()
    part.index = geometry.index
    part.attributes = { ...geometry.attributes, uv: geometry.attributes.uv.clone() }
    return new Mesh(part, paint)
  }
  const body = new Mesh(geometry, paint), twin = copy(), turned = copy(), different = copy()
  const dark = copy(), seam = copy(), trim = copy()
  twin.position.set(4, 0, 0)
  turned.geometry.attributes.uv.setXY(1, 0, 1)
  different.geometry.setIndex([2, 1, 0])
  dark.castShadow = true
  seam.geometry.attributes.normal = geometry.attributes.normal.clone()
  trim.material = paint.clone()
  root.add(body, twin, turned, different, dark, seam, trim)
  const dispose = instanceRigidParts(root)
  const batches = root.children.filter(part => part instanceof InstancedMesh)
  assert.equal(batches.length, 1)
  assert.equal(batches[0].count, 2)
  assert.equal(batches[0].instanceMatrix.getX(0), 1)
  assert.equal(batches[0].instanceMatrix.array[28], 4)
  assert.ok(!body.visible && !twin.visible)
  assert.ok([turned, different, dark, seam, trim].every(part => part.visible))
  dispose()
  assert.equal(root.children.length, 7)
  assert.ok(root.children.every(part => part.visible))
  assert.notEqual(body.geometry.attributes.uv, twin.geometry.attributes.uv)
  assert.equal(turned.geometry.attributes.uv.getY(1), 1)
})
