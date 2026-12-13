import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { createRequire } from 'node:module'
import { readFile } from 'node:fs/promises'
import { test } from 'node:test'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { getBounds } from '@gltf-transform/functions'
import sharp from 'sharp'
import { PerspectiveCamera, Vector3 } from 'three'
import { frameHighland, type HighlandView } from './highland-views'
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
  if (p.id === 'tesla-model-3') {
    assert.ok(meta.triangles >= 990_000 && meta.triangles <= 1_010_000, 'Highland detail target is one million triangles')
  } else {
    assert.ok(meta.triangles <= 300_000)
  }
  assert.ok(draws.length <= 56 && bytes.length < 2 * 1048576)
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

test('Highland view presets keep the wheel hubs aligned with the configurator', () => {
  const camera = new PerspectiveCamera()
  // Measured hub centres in the 1120 x 480 crops, or the full 1920 x 1080 close-up.
  const hubs: Record<Exclude<HighlandView, 'back'>, number[][]> = {
    front: [[457.5, 343], [987, 298]], side: [[192, 309], [905, 308]],
    rear: [[132, 304], [596, 341]], wheel: [[1037, 568]],
  }
  for (const aspect of [1.8, .7]) for (const view of Object.keys(hubs) as (keyof typeof hubs)[]) {
    camera.lookAt(frameHighland(camera, view, aspect))
    camera.updateMatrixWorld()
    const close = view === 'wheel'
    const height = close ? Math.max(1320, 1000 / aspect) : Math.max(803, 1330 / aspect)
    for (const [i, [x, y]] of hubs[view].entries()) {
      const hub = new Vector3(910, 334.35 - 721, 1492 - 2875 * i).multiplyScalar(7 / 4720).project(camera)
      assert.ok(Math.abs(hub.x) < 1 && Math.abs(hub.y) < 1)
      const dx = (close ? 960 : 560) + hub.x * height * aspect / 2 - x
      const dy = (close ? 540 : 240) - hub.y * height / 2 - y
      assert.ok(Math.hypot(dx, dy) < 9, `${view} hub ${i} offset ${dx}, ${dy}`)
    }
  }
})

test('Highland rear inspection view keeps both shoulders and the valance in frame', () => {
  const camera = new PerspectiveCamera()
  for (const aspect of [1.8, .7]) {
    camera.lookAt(frameHighland(camera, 'back', aspect))
    camera.updateMatrixWorld()
    for (const y of [177, 969, 1442]) {
      const project = (x: number) => new Vector3(x, y - 721, -2360).multiplyScalar(7 / 4720).project(camera)
      const a = project(925), b = project(-925)
      assert.ok(Math.abs(a.x + b.x) < 1e-6 && Math.abs(a.x) < .9 && Math.abs(a.y) < .85)
    }
  }
})

test('Highland separates the transparent windows from the roof and has visible cabin geometry', async () => {
  const root = (await io.read('public' + teslaPath('tesla-model-3') + '.glb')).getRoot()
  for (const [name, alpha] of Object.entries({ Windscreen: .38, 'Side glass': .39, Backlight: .78 })) {
    const material = root.listMaterials().find(m => m.getName() === name)
    assert.equal(material?.getAlphaMode(), 'BLEND')
    assert.ok(Math.abs(material.getBaseColorFactor()[3] - alpha) < .01, name)
  }
  const roof = root.listNodes().find(n => n.getName() === 'coachwork · Solar glass')!.getMesh()!
  assert.ok(roof.listPrimitives().length > 0)
  for (const panel of roof.listPrimitives()) assert.equal(panel.getMaterial()?.getAlphaMode(), 'OPAQUE')
  // Visual regression bounds from the fitted photo, not factory tolerances.
  const part = (name: string) => getBounds(root.listNodes().find(n => n.getName() === name)!)
  const glass = part('coachwork · Backlight')
  const lights = part('badges · Light guide')
  const lettering = part('badges · Rocker')
  near(glass.max[0] - glass.min[0], 1200, 35)
  near(lights.max[0] + lights.min[0], 0)
  assert.ok(lights.min[1] > .8 && lights.max[1] < .97)
  assert.ok(lettering.min[0] < -.12 && lettering.max[0] > .12 && lettering.max[2] < -2.2)
  const seats = getBounds(root.listNodes().find(n => n.getName() === 'coachwork · Leather')!)
  assert.ok(seats.max[1] > 1.15 && seats.max[1] < 1.36)
  assert.ok(seats.min[2] < -1 && seats.max[2] > .4)
})

test('Highland deck and upright share the lip after Draco decoding', async () => {
  const root = (await io.read('public/models/tesla/tesla-model-3.glb')).getRoot()
  const paint = root.listNodes().find(n => n.getName() === 'coachwork · Enamel')!.getMesh()!.listPrimitives()[0]
  const position = paint.getAttribute('POSITION')!
  const normal = paint.getAttribute('NORMAL')!
  // The sharp edge has two normals at a single position. Check the
  // outer thirds too, where the former independent wraps diverged.
  const samples = new Map<string, number>()
  const aligned = new Set<number>()
  for (let i = 0; i < position.getCount(); i++) {
    const [x, y, z] = position.getElement(i, [0, 0, 0])
    if (Math.abs(x) > .78 || y < .973 || z > -2.09) continue
    const [, up, forward] = normal.getElement(i, [0, 0, 0])
    const key = [x, y, z].join()
    const mask = (samples.get(key) ?? 0) | (up > .65 ? 1 : 0) | (forward < -.8 ? 2 : 0)
    samples.set(key, mask)
    if (mask === 3) aligned.add(Math.round(x * 10))
  }
  for (let tenth = -7; tenth <= 7; tenth++) {
    assert.ok(aligned.has(tenth), `Missing shared lip near ${tenth * 100} mm`)
  }
})

test('Highland rear shoulders crest over the axle and taper towards the lamps', async () => {
  const root = (await io.read('public/models/tesla/tesla-model-3.glb')).getRoot()
  const paint = root.listNodes().find(n => n.getName() === 'coachwork · Enamel')!.getMesh()!.listPrimitives()[0]
  const position = paint.getAttribute('POSITION')!
  const car = TESLA.find(p => p.id === 'tesla-model-3')!
  const axle = car.front + car.wheelbase
  // Inspect a band above the arch lip, excluding the tyre and lower bumper.
  // These are silhouette regression limits, not measurements of a real car.
  const offsets = [-200, 0, 200, 400]
  const widths = [offsets.map(() => 0), offsets.map(() => 0)]
  for (let i = 0; i < position.getCount(); i++) {
    const [x, h, z] = position.getElement(i, [0, 0, 0])
    if (h < .84 || h > .935) continue
    const distance = car.length / 2 - z * 1000 - axle
    const side = widths[x < 0 ? 0 : 1]
    for (const [j, offset] of offsets.entries()) {
      if (Math.abs(distance - offset) <= 20) side[j] = Math.max(side[j], Math.abs(x) * 1000)
    }
  }
  for (const [door, crest, quarter, lamp] of widths) {
    assert.ok(door > 900 && crest > door + 2 && crest > quarter)
    assert.ok(quarter > crest - 10 && quarter > lamp && lamp > 880)
  }
  for (const i of offsets.keys()) assert.ok(Math.abs(widths[0][i] - widths[1][i]) < .2)
})
