import assert from 'node:assert/strict'
import { test } from 'node:test'
import { createHash } from 'node:crypto'
import { createRequire } from 'node:module'
import { readFile } from 'node:fs/promises'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { getBounds } from '@gltf-transform/functions'
import sharp from 'sharp'
import { PerspectiveCamera, Vector3 } from 'three'
import { assetById, createInstances, readAdditions, saveAdditions } from '../data/catalog'
import { DEFAULT_MODEL_FILTERS, filterModels } from '../data/model-library'
import { products, modelPath } from './products'
import { frameProduct, productViews, type ProductView } from './views'
import manifest from './manifest.json'

const decoder = await createRequire(import.meta.url)('draco3dgltf').createDecoderModule()
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'draco3d.decoder': decoder})
const digest = (data: Uint8Array) => createHash('sha256').update(data).digest('hex')

test('each exhibit has a unique delivery, searchable card and grounded scene instance', () => {
  assert.deepEqual(Object.keys(manifest).sort(), products.map(p => p.id).sort())
  assert.equal(new Set(Object.values(manifest).map(m => m.sha256)).size, products.length)
  for (const p of products) {
    const matches = filterModels({ ...DEFAULT_MODEL_FILTERS, brand: p.brand, type: p.type,
      source: 'meshSource' in p ? 'derived' : 'reconstructed', query: p.name })
    const item = matches.find(m => m.id === p.id)
    assert.equal(item?.download, modelPath(p.id) + '.glb')
    assert.equal(item?.preview, modelPath(p.id) + '.webp')
    const [instance] = createInstances([p.id], [])
    assert.equal(instance.position[1], 0)
    assert.ok(Math.abs(instance.scale * Math.max(...p.boundsMm) - 2500) < .01)
    assert.ok(p.source.startsWith('https://') && p.photos.startsWith('https://'))
  }
})

test('small camera and lens exhibits survive reload without admitting arbitrary scales', () => {
  const original = Object.getOwnPropertyDescriptor(globalThis, 'localStorage')
  const values = new Map<string,string>()
  Object.defineProperty(globalThis, 'localStorage', { configurable: true, value: {
    setItem: (key: string, value: string) => values.set(key,value),
    getItem: (key: string) => values.get(key) ?? null,
  } })
  try {
    for (const p of products) {
      const [instance] = createInstances([p.id], [])
      const bad = { ...instance, scale: Math.max(3, instance.scale)+1 }
      saveAdditions([instance, bad, { ...instance, scale: 0 }, { ...instance, assetId: 'constructor' as typeof instance.assetId }])
      assert.deepEqual(readAdditions(), [instance])
    }
    assert.ok(assetById['sony-alpha-1-ii'].sceneScale > 3)
  } finally {
    if (original) Object.defineProperty(globalThis, 'localStorage', original)
    else Reflect.deleteProperty(globalThis, 'localStorage')
  }
})

test('presets fit the whole product on landscape and portrait screens', () => {
  for (const p of products) for (const aspect of [.61, 1.65]) {
    const scale = assetById[p.id].viewScale / 2000
    const [w,h,d] = p.boundsMm.map(v => v * scale)
    for (const view of Object.keys(productViews) as ProductView[]) {
      const camera = new PerspectiveCamera(35, aspect, .1, 1000)
      frameProduct(camera, p.id, view, aspect)
      camera.lookAt(0,0,0)
      camera.updateMatrixWorld()
      assert.ok(camera.position.length() < 104)
      for (const x of [-w,w]) for (const y of [-h,h]) for (const z of [-d,d]) {
        const projected = new Vector3(x,y,z).project(camera)
        assert.ok(Math.abs(projected.x) <= .9 && Math.abs(projected.y) <= (p.type === 'robot' && h > Math.max(w, d) ? .65 : .7) && Math.abs(projected.z) < 1, p.id + ' / ' + view)
      }
    }
  }
})

for (const p of products) test(p.id + ' preserves scale, material landmarks and provenance after compression', async () => {
  const summary = manifest[p.id]
  const prefix = 'public' + modelPath(p.id)
  const bytes = await readFile(prefix + '.glb')
  assert.equal(bytes.length, summary.bytes)
  assert.equal(digest(bytes), summary.sha256)
  const preview = await readFile(prefix + '.webp')
  assert.equal(digest(preview), summary.previewSha256)
  const { width, height, hasAlpha } = await sharp(preview).metadata()
  assert.deepEqual([width,height,hasAlpha], [900,600,true])
  const root = (await io.readBinary(bytes)).getRoot()
  const [scene] = root.listScenes()
  assert.equal(root.listScenes().length, 1)
  assert.equal(scene.getName(), p.name)
  const [origin] = scene.listChildren()
  assert.equal(origin.getName(), p.id)
  const details = {product: p.name, source: p.source, photos: p.photos, engineeringAccuracy: false, authoring: 'Blender MCP'}
  if ('meshSource' in p) {
    const lock = JSON.parse(await readFile('scripts/collection/unitree-lock.json', 'utf8'))
    const notice = await readFile('public/models/collection/unitree-LICENSE.txt')
    assert.equal(digest(notice), '84aac59fd3246e3ddc49d1387644e8fcf43b0def4f0b9fe687f372e90446df2d')
    assert.equal(lock.notice, digest(notice))
    assert.equal(root.getAsset().copyright, notice.toString('utf8'))
    assert.equal(p.meshSource, lock.source + '/blob/' + lock.revision + '/' + lock.models[p.id].urdf)
    assert.deepEqual(origin.getExtras(), {...details, provenance: 'derived', meshSource: p.meshSource,
      license: 'BSD-3-Clause', modifications: 'Static display pose, shading, materials and additional visible details.'})
  } else {
    assert.deepEqual(origin.getExtras(), {...details, provenance: 'reconstructed'})
  }
  const { min, max } = getBounds(scene)
  assert.ok(Math.abs(min[1]) < .0001)
  for (const i of [0,2]) assert.ok(Math.abs(min[i] + max[i]) < .0002)
  for (const [i,mm] of p.boundsMm.entries()) {
    const actual = max[i] - min[i]
    assert.ok(Math.abs(actual - summary.dimensions[i]) < .00001)
    assert.ok(Math.abs(actual * 1000 - mm) < Math.max(.32, mm * .001), p.id + ' axis ' + i + ' measured ' + actual * 1000)
  }
  const draws = root.listNodes().flatMap(n => n.getMesh()?.listPrimitives() ?? [])
  if (p.id === 'meta-ray-ban-wayfarer-gen-2') {
    for (const side of ['left', 'right']) {
      const hinge = root.listNodes().find(n => n.getName() === 'axis-temple-' + side)
      assert.ok(hinge && hinge.listChildren().length > 0)
      assert.ok(Math.abs(hinge.getTranslation()[0]*1000 - (side === 'left' ? -66.71 : 66.71)) < .05)
    }
    const lens = root.listMaterials().find(m => m.getName() === 'G-15 green')
    assert.equal(lens?.getAlphaMode(), 'BLEND')
    const green = lens!.getBaseColorFactor()
    assert.ok(green[1] > green[0] && green[1] > green[2] && green[3] < 1)
  }
  if (p.id === 'unitree-go2') {
    // The calf and foot assets contain overlapping soles. Only the dedicated
    // foot mesh should survive, once per leg, touching the display floor.
    const levels = [Infinity, Infinity, Infinity, Infinity]
    let soleTriangles = 0
    for (const node of root.listNodes()) for (const primitive of node.getMesh()?.listPrimitives() ?? []) {
      if (primitive.getMaterial()?.getName() !== 'Rubber sole') continue
      soleTriangles += primitive.getIndices()!.getCount() / 3
      const vertices = primitive.getAttribute('POSITION')!
      const matrix = node.getWorldMatrix()
      const point: [number, number, number] = [0, 0, 0]
      for (let i = 0; i < vertices.getCount(); i++) {
        const [x,y,z] = vertices.getElement(i, point)
        const world = (k: number) => matrix[k]*x + matrix[k+4]*y + matrix[k+8]*z + matrix[k+12]
        const quadrant = Number(world(0) > 0) + 2 * Number(world(2) > 0)
        levels[quadrant] = Math.min(levels[quadrant], world(1))
      }
    }
    assert.equal(soleTriangles, 4 * 4404)
    assert.ok(levels.every(y => Math.abs(y) < .0001))
  }
  assert.equal(draws.length, summary.draws)
  assert.equal(root.listTextures().length, summary.textures)
  assert.equal(draws.reduce((n, mesh) => n + mesh.getIndices()!.getCount()/3, 0), summary.triangles)
  assert.ok(summary.triangles > 50000 && draws.length <= 96 && bytes.length < 10 * 1048576)
  for (const name of p.landmarks) assert.ok(draws.some(m => m.getMaterial()?.getName() === name), name)
  for (const mesh of draws) {
    assert.ok(mesh.getAttribute('NORMAL'))
    if (mesh.getMaterial()?.getNormalTexture()) assert.ok(mesh.getAttribute('TANGENT'))
  }
})
