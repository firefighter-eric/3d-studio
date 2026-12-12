import { BufferGeometry, Float32BufferAttribute, Mesh, Raycaster, Vector3 } from 'three'
import sharp from 'sharp'
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFile } from 'node:fs/promises'
import { createRequire } from 'node:module'
import { test } from 'node:test'
import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { getBounds } from '@gltf-transform/functions'
import { NVIDIA_PRODUCTS, GEFORCE_PRODUCTS, nvidiaModelInfo, nvidiaModelUrl, isNvidiaProductId } from './specs'
import { assetById, createInstances } from '../data/catalog'

const require = createRequire(import.meta.url)
const draco = require('draco3dgltf') as { createDecoderModule: () => Promise<unknown> }
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'draco3d.decoder': await draco.createDecoderModule() })

test('NVIDIA products resolve through the shared catalog and scene placement contract', () => {
  assert.equal(new Set(NVIDIA_PRODUCTS.map(p => p.id)).size, NVIDIA_PRODUCTS.length)
  assert.equal(isNvidiaProductId('nvidia-unregistered-product'), false)
  const instances = createInstances(NVIDIA_PRODUCTS.map(p => p.id), [])
  assert.equal(instances.length, NVIDIA_PRODUCTS.length)
  for (const product of NVIDIA_PRODUCTS) {
    assert.ok(isNvidiaProductId(product.id))
    assert.equal(assetById[product.id].name, product.name)
    const instance = instances.find(i => i.assetId === product.id)!
    assert.ok(instance && instance.scale > 0 && instance.scale <= 3)
    assert.equal(instance.position[1], 0)
    assert.ok(product.source.startsWith('https://www.nvidia.com/'))
  }
})

test('GeForce generations retain their distinct FE cooling layouts and compact 5090 thickness', async () => {
  const expected = {
    'nvidia-gtx-1080-ti': ['radial-blower:front'],
    'nvidia-rtx-2080-ti': ['axial-fan:front', 'axial-fan:front'],
    'nvidia-rtx-3090': ['axial-fan:front', 'axial-fan:rear'],
    'nvidia-rtx-4090': ['axial-fan:front', 'axial-fan:rear'],
    'nvidia-rtx-5090': ['axial-fan:front', 'axial-fan:front'],
  }
  const hashes = new Set<string>()
  for (const product of GEFORCE_PRODUCTS) {
    const info = nvidiaModelInfo(product.id)
    hashes.add(info.sha256)
    const document = await io.read(`public${nvidiaModelUrl(product.id)}`)
    const nodes = document.getRoot().listNodes(), fans = nodes.filter(node => node.getExtras().kind)
    assert.deepEqual(fans.map(node => `${node.getExtras().kind}:${node.getExtras().face}`).sort(), [...expected[product.id]].sort())
    for (const fan of fans) {
      const z = fan.getWorldTranslation()[2]
      assert.ok(fan.getExtras().face === 'rear' ? z < 0 : z > 0, 'cooling assemblies must be on their declared side of the card')
      if (product.id === 'nvidia-rtx-2080-ti') assert.equal(fan.getExtras().blades, 13)
    }
    for (const name of ['pcb-and-pcie-contacts', 'io-bracket-and-display-ports', 'power-connectors']) assert.ok(nodes.some(node => node.getName() === name), name)
    assert.ok(info.dimensions[0] > .26 && info.dimensions[0] < .33, 'download preserves desktop card scale in metres')
  }
  assert.equal(hashes.size, 5, 'each generation must ship a distinct model')
  assert.ok(nvidiaModelInfo('nvidia-rtx-5090').dimensions[2] < nvidiaModelInfo('nvidia-rtx-4090').dimensions[2] * .8, '5090 FE uses a thinner dual-slot cooler')
})

for (const product of NVIDIA_PRODUCTS) test(`${product.name}: shipping GLB decodes, matches manifest, is grounded and has no remote assets`, async () => {
  const info = nvidiaModelInfo(product.id)
  const bytes = await readFile(new URL(`../../public${nvidiaModelUrl(product.id)}`, import.meta.url))
  assert.equal(bytes.subarray(0, 4).toString(), 'glTF')
  assert.equal(bytes.readUInt32LE(4), 2)
  assert.equal(bytes.readUInt32LE(8), bytes.length)
  assert.equal(bytes.length, info.bytes)
  assert.equal(createHash('sha256').update(bytes).digest('hex'), info.sha256)
  assert.ok(bytes.length < 2 * 1048576, 'each model must fit the 2 MiB web budget')
  assert.equal(info.units, 'metres')
  assert.equal(info.engineeringAccuracy, false)
  const json = JSON.parse(bytes.subarray(20, 20 + bytes.readUInt32LE(12)).toString())
  assert.ok(json.buffers.every((buffer: { uri?: string }) => !buffer.uri))
  assert.ok(json.images.every((image: { uri?: string; bufferView?: number }) => !image.uri && image.bufferView !== undefined))
  const document = await io.readBinary(bytes), bounds = getBounds(document.getRoot().listScenes()[0])
  assert.ok(Math.abs(bounds.min[1]) < .001, 'floor pivot must remain grounded')
  for (const axis of [0, 2]) assert.ok(Math.abs(bounds.min[axis] + bounds.max[axis]) < .001, 'centered X/Z pivot')
  const dimensions = bounds.max.map((v, i) => v - bounds.min[i])
  dimensions.forEach((value, i) => {
    assert.ok(Number.isFinite(value) && value > 0)
    assert.ok(Math.abs(value - info.dimensions[i]) < .001)
    // These two products have published exterior sizes; small fittings are approximate.
    if (product.id === 'nvidia-dgx-spark' || product.id === 'nvidia-dgx-b300') assert.ok(Math.abs(value / (product.dimensions[i] / 1000) - 1) < .035)
  })
  let triangles = 0, draws = 0
  for (const node of document.getRoot().listNodes()) for (const primitive of node.getMesh()?.listPrimitives() || []) {
    assert.ok(primitive.getMaterial(), 'every primitive needs a material')
    const position = primitive.getAttribute('POSITION')!
    assert.ok(position.getMin([]).every(Number.isFinite) && position.getMax([]).every(Number.isFinite))
    triangles += (primitive.getIndices()?.getCount() || position.getCount()) / 3; draws++
  }
  assert.equal(triangles, info.triangles)
  assert.equal(draws, info.meshes)
  assert.ok(draws <= 40, 'detail must be batched for shared scenes')
  assert.ok(triangles > 5000 && triangles < 300000)
})

// Probe the shipped, Draco-decoded geometry. Node tags alone cannot tell us
// whether a shroud closed over the impeller or a bracket obscured a socket.
async function inspectHardware(id: typeof NVIDIA_PRODUCTS[number]['id']) {
  const preview = await sharp(`public/models/nvidia/${id}.webp`).metadata()
  assert.deepEqual([preview.width, preview.height], [900, 600])
  const doc = await io.read(`public${nvidiaModelUrl(id)}`)
  const nodes = doc.getRoot().listNodes()
  const meshes = nodes.flatMap(node => (node.getMesh()?.listPrimitives() ?? []).map(primitive => {
    const geometry = new BufferGeometry()
    geometry.setAttribute('position', new Float32BufferAttribute(primitive.getAttribute('POSITION')!.getArray()!, 3))
    geometry.setIndex(Array.from(primitive.getIndices()!.getArray()!))
    const mesh = new Mesh(geometry)
    mesh.name = node.getName()
    mesh.matrixWorld.fromArray(node.getWorldMatrix())
    return mesh
  }))
  type Point = [number, number, number]
  function hit(origin: Point, direction: Point) {
    return new Raycaster(new Vector3(...origin).multiplyScalar(.001), new Vector3(...direction))
      .intersectObjects(meshes, false)[0]?.object.name
  }
  return { hit, nodes }
}

test('GTX 1080 Ti exposes the blower, transparent duct window and four display sockets', async () => {
  const { hit, nodes } = await inspectHardware('nvidia-gtx-1080-ti')
  const blower = nodes.find(node => node.getExtras().kind === 'radial-blower')!
  const [x, y] = blower.getWorldTranslation().map(v => v * 1000)
  assert.equal(hit([x, y, 150], [0, 0, -1]), 'spun-aluminium-hub')
  assert.equal(hit([x + 29, y, 150], [0, 0, -1]), 'centrifugal-impeller')
  assert.equal(hit([x - 100, y, 150], [0, 0, -1]), 'inspection-window')
  for (let i = 0; i < 4; i++) assert.equal(hit([-200, 24.5 + 20 * i, -13], [1, 0, 0]), 'socket-inserts')
})

test('RTX 2080 Ti has two exposed 13-blade rotors and a fifth USB-C aperture', async () => {
  const { hit, nodes } = await inspectHardware('nvidia-rtx-2080-ti')
  for (const side of ['left', 'right']) {
    const fan = nodes.find(n => n.getName() === 'axial-' + side)!
    const [x, y] = fan.getWorldTranslation().map(v => v * 1000)
    assert.equal(hit([x, y, 150], [0, 0, -1]), 'motor-cap-' + side)
    assert.equal(hit([x + 29, y, 150], [0, 0, -1]), 'axial-' + side)
  }
  assert.equal(hit([-200, 104.5, -13], [1, 0, 0]), 'socket-inserts')
  assert.equal(hit([0, 66, 150], [0, 0, -1]), 'turing-black-waist')
})

async function checkOpposedFans(id: 'nvidia-rtx-3090' | 'nvidia-rtx-4090', blades: number) {
  const { hit, nodes } = await inspectHardware(id)
  for (const [face, sign] of [['intake', 1], ['exhaust', -1]] as const) {
    const fan = nodes.find(node => node.getName() === 'axial-' + face)!
    assert.equal(fan.getExtras().blades, blades)
    const [x, y] = fan.getWorldTranslation().map(v => v * 1000)
    assert.equal(hit([x, y, sign * 150], [0, 0, -sign]), 'motor-cap-' + face)
    assert.equal(hit([x + 29, y, sign * 150], [0, 0, -sign]), 'axial-' + face)
  }
  for (let i = 0; i < 4; i++) assert.equal(hit([-200, 24.5 + 20 * i, -23], [1, 0, 0]), 'socket-inserts')
  assert.ok(Math.abs(nvidiaModelInfo(id).dimensions[2] * 1000 - 61) < 1)
}

test('RTX 3090 retains opposite nine-blade fans and open triple-slot I/O', () =>
  checkOpposedFans('nvidia-rtx-3090', 9))

test('RTX 4090 uses seven linked blades on each face and four bracket exhaust windows', async () => {
  await checkOpposedFans('nvidia-rtx-4090', 7)
  const { hit, nodes } = await inspectHardware('nvidia-rtx-4090')
  for (const name of ['rotor-rim-intake', 'rotor-rim-exhaust']) {
    const bounds = getBounds(nodes.find(n => n.getName() === name)!)
    assert.ok(bounds.max[0] - bounds.min[0] > .11)
  }
  for (let i = 0; i < 4; i++) {
    assert.equal(hit([-200, 25 + 21 * i, 6], [1, 0, 0]), 'baffles')
    assert.equal(hit([-200, 35.5 + 21 * i, 6], [1, 0, 0]), 'io-bracket-and-display-ports')
  }
})

test('RTX 5090 exposes two rear fin banks, both front fans and the recessed power socket', async () => {
  const { hit, nodes } = await inspectHardware('nvidia-rtx-5090')
  for (const side of ['left', 'right']) {
    const fan = nodes.find(n => n.getName() === 'axial-' + side)!
    const [x, y] = fan.getWorldTranslation().map(v => v * 1000)
    assert.equal(fan.getExtras().blades, 7)
    assert.equal(hit([x, y, 150], [0, 0, -1]), 'motor-cap-' + side)
    assert.equal(hit([x + 29, y, 150], [0, 0, -1]), 'axial-' + side)
    assert.equal(hit([x, y, -150], [0, 0, 1]), 'through-fins-' + side)
  }
  assert.equal(hit([22, 200, 0], [0, -1, 0]), 'power-connectors')
  assert.equal(hit([5, 200, 0], [0, -1, 0]), 'slotted-spine')
  for (let i = 0; i < 4; i++) assert.equal(hit([-200, 24.5 + 20 * i, -13], [1, 0, 0]), 'socket-inserts')
})

test('B300 SXM exposes the paired dies, eight HBM stacks, open mounting holes and underside contacts', async () => {
  const { hit } = await inspectHardware('nvidia-b300-sxm')
  for (const sign of [-1, 1]) {
    assert.equal(hit([10 * sign, 80, 0], [0, -1, 0]), sign < 0 ? 'compute-die-a' : 'compute-die-b')
    for (let j = 0; j < 4; j++) {
      assert.equal(hit([28 * sign, 80, (j - 1.5) * 12.55], [0, -1, 0]), 'eight-hbm3e-stacks')
    }
    assert.equal(hit([52.68 * sign, 80, 0], [0, -1, 0]), 'power-inductors')
    assert.equal(hit([50 * sign, -80, 23], [0, 1, 0]), 'sxm-connectors')
    assert.equal(hit([46.46 * sign, -80, 23.46], [0, 1, 0]), 'plated-contacts')
    for (const [x, z] of [[65.4, 70.65], [65.4, -70.65], [66.1, 0], [48, 48], [48, -48]]) {
      assert.equal(hit([x * sign, 80, z], [0, -1, 0]), undefined)
      assert.equal(hit([(x + 2.2) * sign, 80, z], [0, -1, 0]), 'plated-through-holes')
    }
  }
})

test('DGX Spark has two metal foam panels, twin grips and one recessed row of sockets', async () => {
  const { hit, nodes } = await inspectHardware('nvidia-dgx-spark')
  for (const face of ['front', 'rear']) {
    const mesh = nodes.find(n => n.getName() === 'foam-' + face)!.getMesh()!
    assert.ok(mesh.listPrimitives()[0].getIndices()!.getCount() > 110000)
  }
  for (const s of [-1, 1]) assert.equal(hit([s * 62.1, 27, 120], [0, 0, -1]), 'satin-grips')
  for (const x of [51.1, 43.54, 35.98, 28.42, -32.28, -51.46]) {
    assert.equal(hit([x, 16.7, -120], [0, 0, 1]), 'insulators')
  }
  assert.equal(hit([0, 16, -120], [0, 0, 1]), 'spark-io')
  assert.equal(hit([12.18, 15.17, -120], [0, 0, 1]), 'insulators')
  assert.equal(hit([-8.76, 16.47, -120], [0, 0, 1]), 'interior')
})

test('Station keeps the sculpted waist clear of its two banks of horizontal louvres', async () => {
  const { hit } = await inspectHardware('nvidia-dgx-station')
  for (const side of [-1, 1]) {
    assert.equal(hit([side * 47, 229, 300], [0, 0, -1]), 'titanium-cheeks')
    assert.equal(hit([0, 229 + side * 101.8, 300], [0, 0, -1]), 'louvred-intakes')
  }
  assert.equal(hit([55, 326, -300], [0, 0, 1]), 'insulators')
})

test('DGX B300 AC exposes two banks of OSFP, eight drives, twenty fans and twelve inlets', async () => {
  const { hit } = await inspectHardware('nvidia-dgx-b300')
  assert.equal(hit([0, 220, 550], [0, 0, -1]), 'porous-filter')
  for (const s of [-1, 1]) {
    for (let i = 0; i < 4; i++) {
      assert.equal(hit([s * (81 + i * 31), 85, 550], [0, 0, -1]), 'insulators')
      assert.equal(hit([s * (i + .5) * 15.37 + 5, 49, 550], [0, 0, -1]), 'eight-e1s-drives')
    }
  }
  for (let i = 0; i < 20; i++) {
    assert.equal(hit([(i % 5 - 2) * 85.2, 45 + Math.floor(i / 5) * 87.94, -550], [0, 0, 1]), 'fan-pulls')
  }
  for (let i = 0; i < 12; i++) {
    assert.equal(hit([(i % 6 - 2.5) * 71.3, 381 + Math.floor(i / 6) * 42.24, -550], [0, 0, 1]), 'socket-shields')
  }
})

async function checkRack(id: 'nvidia-gb200-nvl72' | 'nvidia-gb300-nvl72') {
  const { hit } = await inspectHardware(id)
  for (let i = 0; i < 27; i++) {
    const y = 520 + (i + .5) * 44.45
    assert.equal(hit([0, y, -700], [0, 0, 1]), i >= 8 && i < 17 ? 'nine-nvlink-switches' : 'eighteen-compute-trays')
    if (i < 8 || i >= 17) assert.equal(hit([-69, y, 700], [0, 0, -1]), 'cache-carriers')
  }
  for (const bank of [290, 1762]) for (let row = 0; row < 4; row++) {
    assert.equal(hit([22.7, bank + 22.2 + row * 44.45, 700], [0, 0, -1]), 'psu-fan-guards')
  }
  for (const y of [1991, 2035.45]) assert.equal(hit([0, y, 700], [0, 0, -1]), 'dual-management-switches')
  for (const x of [-205, 205]) assert.equal(hit([x, 542.225, -700], [0, 0, 1]), 'coolant-branches-and-looms')
}

test('GB200 NVL72 retains the 10/9/8 tray order and two banks of four power shelves', () =>
  checkRack('nvidia-gb200-nvl72'))

test('GB300 NVL72 exposes smooth NVLink covers, a left air inlet and both FD83 couplings', async () => {
  await checkRack('nvidia-gb300-nvl72')
  const { hit } = await inspectHardware('nvidia-gb300-nvl72')
  for (let i = 8; i < 17; i++) {
    assert.equal(hit([30, 520 + (i + .5) * 44.45, 700], [0, 0, -1]), 'smooth-switch-faces')
  }
  assert.equal(hit([-113, 551.525, 700], [0, 0, -1]), 'ultra-vent-returns')
  for (const x of [-205, 205]) assert.equal(hit([x + 19, 254, -700], [0, 0, 1]), 'fd83-couplings')
})
