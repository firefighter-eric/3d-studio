import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { createRequire } from 'node:module'
import { readFile } from 'node:fs/promises'
import { test } from 'node:test'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { getBounds } from '@gltf-transform/functions'
import sharp from 'sharp'
import { createInstances } from '../data/catalog'
import { DEFAULT_MODEL_FILTERS, filterModels } from '../data/model-library'
import { TESLA, teslaPath } from './products'
import manifest from './manifest.json'

const draco = createRequire(import.meta.url)('draco3dgltf')
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'draco3d.decoder': await draco.createDecoderModule() })
const near = (m: number, mm: number, tolerance = 1) => assert.ok(Math.abs(m * 1000 - mm) < tolerance, `${m} m vs ${mm} mm`)

test('Tesla exhibits are individually searchable, downloadable and placeable', () => {
  assert.deepEqual(new Set(Object.keys(manifest)), new Set(TESLA.map(p => p.id)))
  assert.equal(new Set(Object.values(manifest).map(p => p.sha256)).size, TESLA.length)
  for (const p of TESLA) {
    const results = filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'tesla', type: 'car', source: 'reconstructed', query: '特斯拉 ' + p.name })
    assert.deepEqual(results.map(r => r.id), [p.id])
    assert.equal(results[0].download, teslaPath(p.id) + '.glb')
    const [item] = createInstances([p.id], [])
    assert.equal(item.position[1], 0)
    assert.ok(item.scale * p.length < 3000)
  }
})

for (const p of TESLA) test(p.name + ' GLB preserves ground, envelope, wheelbase and tracks', async () => {
  const stem = 'public' + teslaPath(p.id)
  const preview = await sharp(stem + '.webp').metadata()
  assert.deepEqual([preview.width, preview.height, preview.hasAlpha], [900, 600, true])
  const bytes = await readFile(stem + '.glb')
  const meta = manifest[p.id]
  assert.equal(bytes.length, meta.bytes)
  assert.equal(createHash('sha256').update(bytes).digest('hex'), meta.sha256)
  const root = (await io.readBinary(bytes)).getRoot()
  const nodes = root.listNodes()
  const draws = nodes.flatMap(n => n.getMesh()?.listPrimitives() || [])
  assert.equal(draws.length, meta.draws)
  assert.equal(draws.reduce((v, mesh) => v + mesh.getIndices()!.getCount() / 3, 0), meta.triangles)
  assert.ok(meta.triangles <= 300000 && draws.length <= 56 && bytes.length < 2 * 1048576)
  const { min, max } = getBounds(root.listScenes()[0])
  near(min[1], 0)
  near(max[1], p.height)
  near(max[0] - min[0], p.mirrors)
  near(max[2], p.length / 2)
  near(min[2], -p.length / 2)
  const shell = getBounds(nodes.find(n => n.getName() === 'coachwork · Enamel')!)
  near(shell.max[0] - shell.min[0], p.width)
  for (const [i, axle] of ['front', 'rear'].entries()) {
    for (const side of ['left', 'right']) {
      const tire = getBounds(nodes.find(n => n.getName() === axle + '-' + side + ' · Rubber')!)
      near(tire.min[1], 0)
      near((tire.max[2] + tire.min[2]) / 2, p.length / 2 - p.front - i * p.wheelbase)
      near(Math.abs(tire.max[0] + tire.min[0]), p.track[i])
      const [width, ratio, inch] = p.tires[i]
      near(tire.max[1], width * ratio / 50 + inch * 25.4)
    }
  }
})
