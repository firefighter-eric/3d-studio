import { test } from 'node:test'
import assert from 'node:assert/strict'
import { open } from 'node:fs/promises'
import type { GLTF } from '@gltf-transform/core'
import { act, createElement } from 'react'
import { createRoot, extend, type Catalogue } from '@react-three/fiber'
import * as THREE from 'three'
import { AssetModel } from '../components/Models'
import { djiProduct, djiFile, isDjiId } from '../dji/specs'
import { filterModels, libraryModels, modelLibraryHash, readModelFilters } from './model-library'

// Reading only the JSON chunk also works for Draco assets and avoids loading
// the library's binary buffers. Count each occurrence of shared meshes.
async function glbTriangles(path: string) {
  const file = await open('public' + path)
  try {
    const header = Buffer.alloc(20)
    await file.read(header)
    assert.equal(header.toString('ascii', 16, 20), 'JSON')
    const chunk = Buffer.alloc(header.readUInt32LE(12))
    await file.read(chunk)
    const gltf: GLTF.IGLTF = JSON.parse(chunk.toString())
    let total = 0
    function visit(index: number) {
      const node = gltf.nodes![index]
      node.children?.forEach(visit)
      if (node.mesh === undefined) return
      const instances = node.extensions?.EXT_mesh_gpu_instancing as { attributes: Record<string, number> } | undefined
      const copies = instances ? gltf.accessors![Object.values(instances.attributes)[0]].count : 1
      for (const p of gltf.meshes![node.mesh].primitives) {
        const count = gltf.accessors![p.indices ?? p.attributes.POSITION].count
        if ((p.mode ?? 4) === 4) total += copies * count / 3
        else if (p.mode === 5 || p.mode === 6) total += copies * Math.max(0, count - 2)
      }
    }
    gltf.scenes![gltf.scene ?? 0].nodes!.forEach(visit)
    return total
  } finally {
    await file.close()
  }
}

test('model cards and selectable configurations match their exported triangle counts', async () => {
  for (const model of libraryModels) {
    assert.ok(Number.isSafeInteger(model.triangles) && model.triangles > 0, model.id)
    if (model.download) assert.equal(model.triangles, await glbTriangles(model.download), model.id)
    if (!isDjiId(model.id)) continue
    for (const { key } of djiProduct(model.id).variants) {
      const file = djiFile(model.id, key)
      if (key === 'default') assert.equal(file.triangles, model.triangles)
      else assert.equal(file.triangles, await glbTriangles(file.file), file.file)
    }
  }
})

test('originals are counted in their default pose, including instanced parts', async () => {
  const originals = libraryModels.filter(model => !model.download)
  // Use real Three geometries. No WebGL drawing or text rasterisation is needed.
  extend(THREE as unknown as Catalogue)
  const scene = new THREE.Scene()
  const canvas = { width: 512, height: 512 } as HTMLCanvasElement
  const gl = { domElement: canvas, render() {}, setPixelRatio() {}, setSize() {}, shadowMap: {}, xr: new THREE.EventDispatcher() }
  const root = createRoot(canvas)
  await root.configure({ gl, scene, frameloop: 'never', size: { width: 512, height: 512, top: 0, left: 0 } })
  const context = { fillText() {}, fillRect() {} }
  Object.assign(globalThis, { IS_REACT_ACT_ENVIRONMENT: true, document: { createElement: () => ({ getContext: () => context }) } })
  try {
    await act(async () => {
      root.render(originals.map(({ id }) => createElement('group', { key: id, name: id }, createElement(AssetModel, { id }))))
    })
    for (const { id, triangles } of originals) {
      let actual = 0
      scene.getObjectByName(id)!.traverseVisible(part => {
        if (!(part instanceof THREE.Mesh)) return
        const geometry = part.geometry
        actual += (geometry.index ?? geometry.attributes.position).count / 3 * (part instanceof THREE.InstancedMesh ? part.count : 1)
      })
      assert.equal(triangles, actual, id)
    }
  } finally {
    await act(async () => root.unmount())
    Reflect.deleteProperty(globalThis, 'document')
    Reflect.deleteProperty(globalThis, 'IS_REACT_ACT_ENVIRONMENT')
  }
})

test('triangle sorts round-trip with filters and use numerical order', () => {
  for (const sort of ['faces-asc', 'faces-desc']) {
    const hash = '#models?brand=spacex&sort=' + sort
    const filters = readModelFilters(hash)
    assert.equal(modelLibraryHash(filters), hash)
    const models = filterModels(filters)
    assert.ok(models.length > 1 && models.every(m => m.brand === 'spacex'))
    const counts = models.map(m => m.triangles)
    assert.deepEqual(counts, [...counts].sort((a, b) => sort === 'faces-asc' ? a - b : b - a))
  }
})
