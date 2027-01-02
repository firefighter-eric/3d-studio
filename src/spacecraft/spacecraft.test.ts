import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import sharp from 'sharp'
import { readFile } from 'node:fs/promises'
import test from 'node:test'
import { Box3, DataTexture, InstancedMesh, Matrix4, Mesh, MeshStandardMaterial, type Object3D, PerspectiveCamera, Raycaster, Triangle, Vector3 } from 'three'
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'meshoptimizer'
import { refineSpacecraftSurfaces } from './surfaces'
import { applyInspectionPose, inspectionControl, inspectionPoseForView } from './assemblies'
import { isHeavyFalconStudy, SPACECRAFT, type SpacecraftView } from './specs'
import finishes from '../../scripts/surfaces/finishes.json'
import manifest from './manifest.json'
import flight16 from './flight16-layout.json'
import { assetById, createInstances } from '../data/catalog'
import { inspectionViews, spacecraftMaxDistance, spacecraftShot } from './views'
import { LEG_ANGLE, PAD_TOP, REST_HEIGHT } from '../animation/falcon-heavy/mission'
import { instanceEngines, instanceRigidParts } from './instances'

// Inspect the exported openings. An uncut shell can otherwise cover the glazing
// or the dark interiors even with all of the expected child nodes present.
function assertTestCapsule(body: Object3D) {
  const cavities = body.getObjectByName('escape-pods')!
  assert.equal(cavities.children.length, 4)
  for (const pod of cavities.children) assert.equal(pod.userData.nozzles, 2)
  const glasses = body.getObjectByName('flight-ports')!
  assert.equal(glasses.userData.windows, 5)
  assert.equal(glasses.userData.recesses, 12)
  for (const a of [0, .444, -.444, Math.PI/2, -Math.PI/2]) {
    const axis = new Vector3(Math.sin(a), 0, Math.cos(a))
    const eye = body.localToWorld(axis.clone().multiplyScalar(3).setY(1.932))
    const hit = new Raycaster(eye, axis.negate()).intersectObject(body)[0]
    assert.equal(hit.object.parent, glasses)
  }
  for (const a of [.98, Math.PI-.98, Math.PI+.98, -.98]) for (const side of [-1, 1]) {
    const axis = new Vector3(Math.sin(a), 0, Math.cos(a))
    const rim = axis.clone().multiplyScalar(1.57).setY(1.159)
    rim.addScaledVector(new Vector3(Math.cos(a), 0, -Math.sin(a)), .144 * side)
    const normal = axis.multiplyScalar(.457).setY(-.889).transformDirection(body.matrixWorld)
    const eye = body.localToWorld(rim).add(normal)
    const hit = new Raycaster(eye, normal.negate()).intersectObject(body)[0]
    assert.equal(hit.object.parent?.parent, cavities)
    assert.ok(hit.distance > 1.10, 'The line of sight must continue past each lip')
  }
}

function assertTransport(scene: Object3D, turned: Object3D, triangles: number, axleCount: number) {
  const chassis = scene.getObjectByName('mt-spmt')!
  const { halfTrack, axlesPerLane, turnRadius } = chassis.userData
  assert.equal(axlesPerLane, axleCount)
  assert.ok(halfTrack > 3 && halfTrack < 5)
  let pairs = 0
  chassis.traverse(pivot => {
    if (!pivot.name.startsWith('mt-steer-')) return
    const moving = turned.getObjectByName(pivot.name)!
    const center = pivot.getWorldPosition(new Vector3())
    assert.ok(center.distanceTo(moving.getWorldPosition(new Vector3())) < .0001)
    // The extended axle in the turn must pass through the same point on
    // the ground for the inner and outer wheels, fore and aft.
    const axis = new Vector3(1, 0, 0).transformDirection(moving.matrixWorld)
    const target = new Vector3(turnRadius, 0, 0).sub(center).normalize()
    assert.ok(axis.dot(target) > .999999)
    for (const pose of [pivot, moving]) {
      const tyres = pose.children.filter(o => o.name.startsWith('mt-wheel-'))
      assert.equal(tyres.length, 2)
      for (const tyre of tyres) {
        const box = new Box3().setFromObject(tyre, true)
        assert.ok(Math.abs(box.min.y) < .0002 && Math.abs(box.max.y - .772) < .0002)
      }
    }
    pairs++
  })
  assert.equal(pairs, axleCount * 4)
  let calls = 0, total = 0
  const dispose = instanceRigidParts(turned)
  turned.traverseVisible(part => {
    if (!(part instanceof Mesh)) return
    calls++
    total += part.geometry.index!.count / 3 * (part instanceof InstancedMesh ? part.count : 1)
  })
  assert.equal(total, triangles)
  assert.ok(calls < 190)
  dispose()
}

// Fit checks can open two distinct GLBs. Each needs its own image inventory,
// texture indices and buffer views, even when the finishes have the same names.
async function loadAssembly(id: keyof typeof manifest) {
  const bytes = await readFile(new URL(`../../public/models/${id}.glb`, import.meta.url))
  assert.equal(bytes.readUInt32LE(0), 0x46546c67)
  assert.equal(bytes.readUInt32LE(4), 2)
  assert.equal(bytes.readUInt32LE(8), bytes.length)
  assert.equal(bytes.length, manifest[id].bytes)
  assert.ok(bytes.length < 12 * 1024 * 1024, 'Avoid accidental unbounded asset growth')
  const json = JSON.parse(bytes.toString('utf8', 20, 20 + bytes.readUInt32LE(12)))
  assert.ok(json.buffers.every((buffer: { uri?: string }) => !buffer.uri))
  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
  const coatings: Record<string, Record<string, number[]>> = {
    'flight16-webcast-studio': { 'mcc-simulation': [2304, 1296], 'webcast-legends': [2048, 768] },
    'starbase-raptor-gallery': {
      'mcc-simulation': [2304, 1296], 'webcast-legends': [2048, 768], 'gallery-bells': [2304, 1920],
    },
    'flight16-earth': {
      'finish-ocean-mr': [2304, 1152],
      'earth-day': [4608, 2304], 'earth-city': [3072, 1536], 'earth-track': [2304, 1152], 'earth-cloud': [2048, 1024],
    },
    'starbase-coast': { 'coast-colour': [4096, 2024], 'coast-surfaces': [2048, 1012] },
    'dragon-c101': { 'c101-back-shell': [3072, 1024], 'c101-pica-x': [1536, 1536] },
    'hawthorne-mission-control': {
      'c101-back-shell': [1536, 512], 'c101-pica-x': [768, 768], 'mcc-simulation': [2304, 1296],
    },
  }
  // Original decals, terrain and screens have a fixed inventory. Only embedded
  // material tiles from the finish palette can extend it.
  const maps: Record<string, number[]> = { ...coatings[id] }
  const patterns = new Set(Object.values(finishes).flatMap(f => 'pattern' in f ? [f.pattern] : []))
  for (const image of json.images ?? []) {
    if (!image.name?.startsWith('finish-')) continue
    if (id === 'flight16-earth' && image.name === 'finish-ocean-mr') continue
    const match = /^finish-([a-z]+)-(mr|normal|tint)$/.exec(image.name)
    assert.ok(match && patterns.has(match[1]), image.name)
    const size = ['fossil', 'grain', 'vein', 'anneal', 'mill', 'frost'].includes(match[1]) ? 384 : 256
    maps[image.name] = [size, size]
  }
  if (Object.keys(maps).length) {
    // Decode embedded maps from their actual GLB buffer in Node, which
    // does not provide an HTMLImageElement for the browser image loader.
    assert.deepEqual(json.images.map((image: {name: string}) => image.name).sort(), Object.keys(maps).sort())
    loader.register(parser => ({
      name: 'test-embedded-map',
      async loadTexture(index: number) {
        const image = json.images[json.textures[index].source]
        assert.equal(image.uri, undefined)
        assert.equal(image.mimeType, image.name === 'earth-cloud' || image.name.startsWith('finish-') ? 'image/png' : 'image/jpeg')
        const bufferView = await parser.getDependency('bufferView', image.bufferView)
        const { data, info } = await sharp(Buffer.from(bufferView)).ensureAlpha().raw().toBuffer({ resolveWithObject: true })
        assert.deepEqual([info.width, info.height], maps[image.name])
        const texture = new DataTexture(new Uint8Array(data.buffer, data.byteOffset, data.byteLength), info.width, info.height)
        texture.name = image.name
        return texture
      },
    }))
  } else {
    assert.ok(!json.images?.length, 'No missing runtime texture or font dependencies')
  }
  const buffer = bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength) as ArrayBuffer
  const { scene } = await loader.parseAsync(buffer, '')
  return { bytes, json, scene }
}

for (const spec of SPACECRAFT) test(`${spec.id}: exported GLB is self-contained, correctly scaled and preserves inspectable assemblies`, async () => {
  const { bytes, json, scene } = await loadAssembly(spec.id)
  // Rotating a tapered truss can put a corner of its local box above every vertex.
  const bounds = new Box3().setFromObject(scene, true)
  assert.ok(Math.abs(bounds.getSize(new Vector3()).y - spec.height) < 0.1)
  assert.ok(bounds.min.y >= -0.05, 'The assembly should clear the scene ground')
  let triangles = 0
  scene.traverse(object => {
    if (!(object instanceof Mesh)) return
    const geometry = object.geometry
    for (const value of geometry.attributes.position.array) assert.ok(Number.isFinite(value))
    triangles += (geometry.index?.count ?? geometry.attributes.position.count) / 3
    assert.ok(geometry.attributes.normal, 'Exported surfaces need normals for PBR lighting')
  })
  assert.equal(triangles, manifest[spec.id].triangles)
  const record = manifest[spec.id]
  if ('sha256' in record) {
    assert.equal(createHash('sha256').update(bytes).digest('hex'), record.sha256)
    assert.equal(scene.getObjectByName(spec.id)?.userData.reference, spec.source)
    const card = await sharp(new URL(`../../public/models/thumbnails/${spec.id}.webp`, import.meta.url).pathname).metadata()
    assert.deepEqual([card.width, card.height, card.hasAlpha], [600, 450, true])
    for (const [view] of inspectionViews(spec.id)) for (const separated of [false, true]) {
      for (const [w,h] of [[286, 600], [330, 500], [775, 610]]) {
        const { target, offset } = spacecraftShot(spec.id, view, separated, w, h)
        assert.ok([...target, ...offset].every(Number.isFinite))
        const distance = new Vector3(...offset).length()
        assert.ok(distance >= .45 && distance <= spacecraftMaxDistance(spec.id))
      }
    }
  }
  const control = inspectionControl(spec.id)
  const opened = scene.clone(true)
  applyInspectionPose(opened, spec.id)
  opened.updateMatrixWorld(true)
  if (control) assert.ok(inspectionViews(spec.id).some(([view]) => control.view === view))
  // Project the final meshes into actual phone and desktop camera frames.
  const assertFramed = (mode: SpacecraftView, expanded: boolean, ...roots: Object3D[]) => {
    const scale = assetById[spec.id].viewScale
    const model = new Matrix4().makeRotationY(-.45).multiply(new Matrix4().makeScale(scale, scale, scale))
    model.setPosition(0, -2.9, 0)
    const vertex = new Vector3()
    for (const [w, h] of [[286, 600], [288, 468], [358, 557], [552, 520], [980, 850]]) {
      const shot = spacecraftShot(spec.id, mode, expanded, w, h)
      const camera = new PerspectiveCamera(shot.fov ?? 35, w / h, .1, 1000)
      camera.position.set(...shot.target).add(new Vector3(...shot.offset))
      camera.lookAt(...shot.target)
      camera.updateMatrixWorld()
      const projection = camera.projectionMatrix.clone().multiply(camera.matrixWorldInverse).multiply(model)
      let top = h, bottom = h, edge = 0
      for (const root of roots) root.traverse(object => {
        if (!(object instanceof Mesh)) return
        const transform = projection.clone().multiply(object.matrixWorld)
        const points = object.geometry.attributes.position
        for (let i = 0; i < points.count; i++) {
          vertex.fromBufferAttribute(points, i).applyMatrix4(transform)
          top = Math.min(top, h * (1 - vertex.y) / 2)
          bottom = Math.min(bottom, h * (1 + vertex.y) / 2)
          edge = Math.max(edge, Math.abs(vertex.x))
        }
      })
      assert.ok(top > 108 && bottom > 94 && edge < .975, JSON.stringify({ id: spec.id, mode, expanded, w, h, top, bottom, edge }))
    }
  }
  if (spec.id === 'bfr-2017' || spec.id === 'bfr-2018') {
    const lowerTop = new Box3().setFromObject(opened.getObjectByName('booster')!, true).max.y
    const upper = opened.getObjectByName('ship')!
    // The rear-facing camera must actually sit between the stages. Otherwise the booster
    // can obscure the ship on a narrow viewport even when the landing shoes fit the frame.
    for (const [w, h] of [[288, 468], [320, 640], [358, 557], [552, 520], [980, 850]]) {
      const shot = spacecraftShot(spec.id, 'coupling', true, w, h)
      const eyeY: number = (shot.target[1] + shot.offset[1] + 2.9) * spec.height / 5.8
      assert.ok(eyeY > lowerTop && eyeY < upper.position.y)
    }
  }
  if ('foldingFlaps' in spec || ['grasshopper', 'f9r-dev1', 'starhopper', 'starhopper-nose', 'starship-mk1', 'starship-sn5', 'starship-sn6'].includes(spec.id)) assertFramed('full', false, scene)
  if (spec.id === 'starship-420' || spec.id === 'starship-flight-1' || spec.id === 'starship-flight-2' || spec.id === 'starship-v1' || spec.id === 'starship-v3') {
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, scene.getObjectByName('raptor-booster')!)
    assertFramed('coupling', true, opened.getObjectByName('raptor-ship')!, opened.getObjectByName('rvac-ship')!)
  }
  if (spec.id === 'its-spaceship') {
    assert.equal(control, null)
    assertFramed('full', false, scene)
    const ship = new Box3().setFromObject(scene.getObjectByName('ship')!, true)
    assert.ok(Math.abs(ship.getSize(new Vector3()).z - 49.5) < .04)
    assert.ok(Math.abs(ship.getSize(new Vector3()).x - 17) < .01)
    const left = scene.getObjectByName('solar-fan-left')!, right = scene.getObjectByName('solar-fan-right')!
    const a = new Box3().setFromObject(left, true), b = new Box3().setFromObject(right, true)
    assert.ok(Math.abs(a.min.x + b.max.x) < .01 && b.max.x > 40)
    assert.ok(a.min.y > 8 && a.max.y > 37)
    for (const wing of [left, right]) {
      assert.equal(wing.userData.pleats, 7)
      assert.ok(wing.userData.cells > 1000)
    }
    assert.ok(scene.getObjectByName('solar-drive-collars'))
    assert.equal(scene.getObjectByName('raptor-ship')!.children.length, 3)
    assert.equal(scene.getObjectByName('rvac-ship')!.children.length, 6)
    assert.equal(assetById[spec.id].sceneScale, .034)
    assert.ok(bounds.getSize(new Vector3()).x * assetById[spec.id].sceneScale < 3)
    return
  }
  if (spec.id === 'dragon-1') {
    assert.equal(control?.view, 'fins')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assert.ok(Math.abs(new Box3().setFromObject(scene, true).getSize(new Vector3()).x - 16.5) < .005)
    const capsule = scene.getObjectByName('dragon-capsule')!
    assert.ok(Math.abs(capsule.position.y - 2.8) < .001)
    assert.ok(!scene.getObjectByName('nose-cover'))
    assert.ok(capsule.getObjectByName('grapple-fixture'))
    assert.ok(capsule.getObjectByName('berthing-hatch-foil'))
    assert.equal(capsule.getObjectByName('draco-recesses')!.userData.nozzles, 18)
    assert.ok(Math.abs(new Box3().setFromObject(capsule, true).max.y - 6) < .065)
    const trunk = scene.getObjectByName('unpressurized-trunk')!
    const sleeve = trunk.getObjectByName('trunk-shell')!
    assert.ok(Math.abs(new Box3().setFromObject(sleeve, true).getSize(new Vector3()).x - 3.66) < .01)
    for (const side of ['port', 'starboard']) {
      const name = 'solar-pivot-' + side
      const before = trunk.getObjectByName(name)!, after = opened.getObjectByName(name)!
      assert.ok(before.getWorldPosition(new Vector3()).distanceTo(after.getWorldPosition(new Vector3())) < 1e-5)
      assert.ok(Math.abs(before.quaternion.angleTo(after.quaternion) - .3 * Math.PI) < .001)
      let count = 0
      before.traverse(part => { if (part.userData.cellRows === 20) count++ })
      assert.equal(count, 4)
      const flat = new Box3().setFromObject(before, true).getSize(new Vector3())
      const tipped = new Box3().setFromObject(after, true).getSize(new Vector3())
      assert.ok(Math.abs(flat.x - tipped.x) < .001 && flat.z < .5 && tipped.z > 1.45)
    }
    assert.ok(sleeve.matrixWorld.equals(opened.getObjectByName('trunk-shell')!.matrixWorld))
    return
  }
  if (spec.id === 'crew-dragon' || spec.id === 'cargo-dragon') {
    assert.equal(control?.view, 'coupling')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('coupling', true, opened.getObjectByName('docking-system')!)
    const pivot = scene.getObjectByName('nose-pivot')!, raised = opened.getObjectByName('nose-pivot')!
    assert.ok(pivot.getWorldPosition(new Vector3()).distanceTo(raised.getWorldPosition(new Vector3())) < 1e-5)
    assert.ok(Math.abs(raised.quaternion.angleTo(pivot.quaternion) - 118 * Math.PI / 180) < .001)
    assert.ok(new Box3().setFromObject(raised, true).max.z < -1.03)
    assert.ok(Math.abs(new Box3().setFromObject(pivot, true).max.y - 8.1) < .002)
    assert.ok(scene.getObjectByName('docking-system')!.matrixWorld.equals(opened.getObjectByName('docking-system')!.matrixWorld))
    assert.equal(scene.getObjectByName('soft-capture-ring')!.userData.petals, 3)
    assert.equal(scene.getObjectByName('docking-deck')!.userData.draco, 4)
    // Probe the throats in the shipped asset. Flat paint or a hidden cylinder
    // bridging a recess would be hit before the light reaches its interior.
    for (const x of [-.721, .721]) for (const z of [-.414, .414]) {
      const hit = new Raycaster(new Vector3(x, 9, z), new Vector3(0, -1, 0)).intersectObject(opened)[0]
      assert.ok(hit && hit.point.y < 6.71 && hit.point.y > 6.59)
    }
    for (const a of [0, Math.PI]) for (const side of [-1, 1]) {
      const radius = (angle: number, z: number) => {
        const t = a + side * angle
        const n = new Vector3(Math.sin(t), 0, Math.cos(t))
        const ray = new Raycaster(n.clone().multiplyScalar(3).setY(z), n.negate())
        return 3 - ray.intersectObject(scene)[0].distance
      }
      assert.ok(radius(.579, 4.676) < 1.72 && radius(.501, 4.987) < 1.69 && radius(.49, 5.244) < 1.62)
      assert.ok(radius(1.064, 5.44) > radius(1.57, 5.44) + .12)
      assert.ok(spec.id === 'crew-dragon' ? radius(1.064, 4.989) < 1.78 : radius(1.064, 4.989) > 1.92)
    }
    assert.equal(scene.getObjectByName('capsule-skin')!.userData.draco, 12)
    const trunk = scene.getObjectByName('unpressurized-trunk')!
    assert.ok(Math.abs(new Box3().setFromObject(trunk, true).getSize(new Vector3()).x - 4.94) < .01)
    for (const name of ['solar-half', 'radiator-half']) assert.ok(trunk.getObjectByName(name))
    if (spec.id === 'crew-dragon') {
      assert.equal(scene.getObjectByName('capsule-skin')!.userData.escapePairs, 4)
      assert.equal(scene.getObjectByName('viewports')!.userData.panes, 2)
      assert.equal(scene.getObjectByName('trunk-fins')!.children.length, 4)
      return
    }
    assert.ok(!scene.getObjectByName('viewports'))
    assert.ok(!scene.getObjectByName('escape-fairings'))
    assert.ok(scene.getObjectByName('cargo-side-cheeks'))
    assert.equal(scene.getObjectByName('capsule-skin')!.userData.escapePairs, 0)
    assert.equal(scene.getObjectByName('trunk-fins')!.children.length, 2)
    // Sampling the front silhouette catches the outward kink that a
    // constant-width channel used to make just above the heat shield.
    const widths = Array<number>(17).fill(0)
    const vertex = new Vector3()
    scene.getObjectByName('dragon-capsule')!.traverse(part => {
      if (!(part instanceof Mesh)) return
      const points = part.geometry.attributes.position
      for (let i = 0; i < points.count; i++) {
        vertex.fromBufferAttribute(points, i).applyMatrix4(part.matrixWorld)
        const k = Math.round((vertex.y - 4.2) * 10)
        if (k >= 0 && k < widths.length) widths[k] = Math.max(widths[k], Math.abs(vertex.x))
      }
    })
    assert.ok(widths.every((w, i) => w > 1.5 && (i === 0 || w <= widths[i - 1] + .003)))
    const bay = scene.getObjectByName('irosa-carrier')!
    assertFramed('engines', false, bay)
    assert.equal(bay.userData.arrays, 2)
    assert.ok(bay.getObjectByName('flight-grapple'))
    assert.ok(bay.matrixWorld.equals(opened.getObjectByName('irosa-carrier')!.matrixWorld))
    const limits = new Box3().setFromObject(bay, true)
    assert.ok(limits.min.y > .015 && limits.max.y < 3.108)
    for (const name of ['array-1', 'array-2']) {
      const folded = bay.getObjectByName(name)!
      assert.equal(folded.userData.halves, 2)
      assert.equal(folded.children.length, 2)
      const p = new Vector3()
      folded.traverse(part => {
        if (!(part instanceof Mesh)) return
        const positions = part.geometry.attributes.position
        for (let i = 0; i < positions.count; i++) {
          p.fromBufferAttribute(positions, i).applyMatrix4(part.matrixWorld)
          assert.ok(Math.hypot(p.x, p.z) < 1.64, 'Folded rolls must fit inside the blankets')
        }
      })
      for (const spool of folded.children) assert.equal(spool.userData.restraints, 18)
    }
    return
  }
  if (spec.id === 'red-dragon') {
    assert.equal(control?.view, 'legs')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const body = scene.getObjectByName('mars-capsule')!
    assert.ok(body.matrixWorld.equals(opened.getObjectByName('mars-capsule')!.matrixWorld))
    assert.equal(body.getObjectByName('mars-glazing')!.userData.front, 3)
    assert.equal(body.getObjectByName('mars-glazing')!.userData.flank, 2)
    const ports = body.getObjectByName('powered-landing-bays')!
    assert.equal(ports.children.length, 4)
    for (const pod of ports.children) assert.equal(pod.userData.nozzles, 2)
    assert.ok(body.getObjectByName('mars-shell'))
    assert.ok(!scene.getObjectByName('unpressurized-trunk'))
    for (const panel of ['mars-shell', 'scorched-underside']) {
      const surface = body.getObjectByName(panel)!
      assert.ok(surface instanceof Mesh && surface.geometry.attributes.color.count > 1000)
    }
    const legs = scene.getObjectByName('landing-feet')!
    assert.equal(legs.children.length, 4)
    assert.ok(Math.abs(new Box3().setFromObject(body, true).getSize(new Vector3()).x - 3.7) < .036)
    for (const foot of legs.children) {
      const before = new Box3().setFromObject(foot, true)
      const after = new Box3().setFromObject(opened.getObjectByName(foot.name)!, true)
      assert.ok(Math.abs(before.min.y) < .001 && Math.abs(after.min.y - .344) < .001)
      const seat = body.getObjectByName(foot.name.replace('telescoping-foot-', 'pad-recess-'))!
      const rim = new Box3().setFromObject(seat, true)
      assert.ok(Math.abs(after.min.y - rim.min.y) < .004)
      const axis = after.getCenter(new Vector3()).setY(0)
      assert.ok(axis.distanceTo(rim.getCenter(new Vector3()).setY(0)) < .001)
    }
    return
  }
  if (spec.id === 'dragon-xl') {
    assert.equal(control?.view, 'fins')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assert.ok(Math.abs(new Box3().setFromObject(scene, true).getSize(new Vector3()).x - 16.8) < .006)
    const hull = scene.getObjectByName('xl-pressure-shell')!
    assert.ok(hull.matrixWorld.equals(opened.getObjectByName(hull.name)!.matrixWorld))
    assert.ok(Math.abs(new Box3().setFromObject(hull, true).getSize(new Vector3()).x - 3.65) < .01)
    assert.equal(scene.getObjectByName('soft-capture-ring')!.userData.petals, 3)
    assert.equal(scene.getObjectByName('xl-pallets')!.children.length, 3)
    assert.equal(scene.getObjectByName('xl-side-pods')!.children.length, 4)
    assert.ok(!scene.getObjectByName('nose-cover'))
    // The annulus has four holes. Probe their floors and the adjacent face.
    const faceAt = (x: number, z: number) => {
      const start = scene.getObjectByName('xl-forward')!.localToWorld(new Vector3(x, 10, z))
      const ray = new Raycaster(start, new Vector3(0, -1, 0))
      return ray.intersectObject(scene, true)[0].point.y
    }
    for (const x of [-.921, .921]) for (const z of [-.279, .279]) {
      assert.ok(faceAt(x, z) < faceAt(x, z * 1.85) - .18)
    }
    for (const side of ['port', 'starboard']) {
      const key = 'solar-pivot-' + side
      const flat = scene.getObjectByName(key)!, rotated = opened.getObjectByName(key)!
      assert.ok(flat.getWorldPosition(new Vector3()).distanceTo(rotated.getWorldPosition(new Vector3())) < 1e-5)
      assert.ok(Math.abs(flat.quaternion.angleTo(rotated.quaternion) - .3 * Math.PI) < .001)
      let cells = 0
      flat.traverse(p => { if (p.userData.cells) cells += p.userData.cells })
      assert.equal(cells, 4 * 16 * 24)
      for (const wing of [flat, rotated]) {
        const box = new Box3().setFromObject(wing, true)
        assert.ok(box.min.y > .85)
        assert.ok(Math.min(Math.abs(box.min.x), Math.abs(box.max.x)) > 1.93)
      }
    }
    return
  }
  if (spec.id === 'dragon-v2') {
    assert.equal(control?.view, 'upper')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const before = scene.getObjectByName('show-hatch')!, after = opened.getObjectByName('show-hatch')!
    const lift = after.getWorldPosition(new Vector3()).sub(before.getWorldPosition(new Vector3()))
    assert.ok(lift.y > .879 && lift.y < .993 && lift.z > .04)
    assert.ok(after.getWorldQuaternion(after.quaternion.clone()).angleTo(before.getWorldQuaternion(before.quaternion.clone())) < .001)
    const probe = new Raycaster(new Vector3(0, 2.35, 3), new Vector3(0, 0, -1))
    assert.ok(probe.intersectObject(scene, true)[0].point.z > 1.45)
    assert.ok(probe.intersectObject(opened, true)[0].point.z < 1.12)
    assert.ok(json.extensionsUsed?.includes('KHR_materials_emissive_strength'))
    let backlight = 0
    const cabin = opened.getObjectByName('show-cabin')!
    cabin.traverse(object => {
      if (object instanceof Mesh && object.material.name === 'overhead-strip') {
        backlight = object.material.emissiveIntensity
      }
    })
    assert.ok(backlight > 2)
    assert.equal(cabin.getObjectByName('crew-upper')!.children.length, 4)
    assert.equal(cabin.getObjectByName('crew-lower')!.children.length, 3)
    assert.equal(cabin.getObjectByName('show-displays')!.userData.screens, 5)
    assert.equal(scene.getObjectByName('display-feet')!.children.length, 4)
    assert.ok(cabin.matrixWorld.equals(scene.getObjectByName('show-cabin')!.matrixWorld))
    const cushions: Mesh[] = []
    cabin.traverse(o => {
      if (o instanceof Mesh && o.material.name === 'honey') cushions.push(o)
    })
    assert.equal(cushions.length, 7)
    assertFramed('coupling', true, cabin.getObjectByName('show-displays')!, ...cushions)
    assert.equal(spacecraftShot(spec.id, 'coupling', false, 390, 530).fov, undefined)
    return
  }
  if (spec.id === 'dragonfly') {
    assert.equal(control, null)
    assertFramed('full', false, scene)
    const body = scene.getObjectByName('test-capsule')!
    const bodyBounds = new Box3().setFromObject(body, true)
    assert.ok(Math.abs(bodyBounds.getSize(new Vector3()).x - 3.7) < .052)
    assert.ok(bodyBounds.min.y > -.001 && Math.abs(bodyBounds.max.y - spec.height) < .005)
    assertTestCapsule(body)
    assert.ok(body.getObjectByName('tether-eye'))
    assert.ok(body.getObjectByName('foil-bonnet'))
    assert.ok(!scene.getObjectByName('test-trunk'))
    assert.ok(!scene.getObjectByName('landing-feet'))
    return
  }
  if (spec.id === 'dragon-pad-abort') {
    assert.equal(control?.view, 'full')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const body = scene.getObjectByName('test-capsule')!
    const upper = opened.getObjectByName('test-capsule')!
    assertTestCapsule(body)
    assert.ok(body.getObjectByName('smooth-abort-dome'))
    assert.ok(!body.getObjectByName('tether-eye'))
    assert.ok(Math.abs(upper.position.y - body.position.y - 6.35) < .001)
    const trunk = scene.getObjectByName('test-trunk')!
    assert.equal(trunk.getObjectByName('abort-fins')!.children.length, 4)
    assert.ok(trunk.matrixWorld.equals(opened.getObjectByName('test-trunk')!.matrixWorld))
    const upperLip = new Box3().setFromObject(trunk, true).max.y
    const shield = upper.getObjectByName('test-shield')!
    assertFramed('coupling', true, shield)
    for (const [w, h] of [[286, 600], [358, 557], [552, 520], [980, 850]]) {
      const { target, offset } = spacecraftShot(spec.id, 'coupling', true, w, h)
      const y: number = (target[1] + offset[1] + 2.9) * spec.height / 5.8
      assert.ok(y > upperLip && y < upper.position.y)
    }
    return
  }
  if (spec.id === 'dragon-cupola') {
    assert.equal(control?.view, 'coupling')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('coupling', true, opened.getObjectByName('observatory')!)
    const pivot = scene.getObjectByName('nose-pivot')!, raised = opened.getObjectByName('nose-pivot')!
    assert.ok(pivot.getWorldPosition(new Vector3()).distanceTo(raised.getWorldPosition(new Vector3())) < 1e-5)
    assert.ok(Math.abs(raised.quaternion.angleTo(pivot.quaternion) - 118 * Math.PI / 180) < .001)
    assert.ok(new Box3().setFromObject(raised, true).max.z < -1.03)
    assert.ok(Math.abs(new Box3().setFromObject(pivot, true).max.y - 8.1) < .002)
    assert.ok(scene.getObjectByName('cupola-base')!.matrixWorld.equals(opened.getObjectByName('cupola-base')!.matrixWorld))
    assert.ok(!scene.getObjectByName('soft-capture-ring'))
    assert.ok(scene.getObjectByName('inspiration-markings'))
    const dome = scene.getObjectByName('panoramic-glass')! as Mesh
    const size = new Box3().setFromObject(dome, true).getSize(new Vector3())
    assert.ok(Math.abs(size.y - .46) < .002)
    assert.ok(Math.abs(size.x - 1.17) < .002 && Math.abs(size.z - 1.17) < .002)
    assert.ok(!Array.isArray(dome.material) && dome.material.transparent && dome.material.opacity < .5)
    const ray = new Raycaster(new Vector3(0, 10, 0), new Vector3(0, -1, 0))
    assert.equal(ray.intersectObject(opened)[0].object.name, 'panoramic-glass')
    assert.notEqual(ray.intersectObject(scene)[0].object.name, 'panoramic-glass')
    // Use the sphere containing the glass cap for a conservative clearance
    // check. Test the interiors of lid triangles as well as their vertices.
    const radius = (.585 ** 2 + .46 ** 2) / .92
    const centre = new Vector3(0, 7.475 - radius, 0)
    const swept = pivot.clone(true), facet = new Triangle(), foot = new Vector3()
    let nearest = Infinity
    for (let angle = 0; angle <= 118; angle += 2) {
      swept.quaternion.copy(pivot.quaternion)
      swept.rotateX(-angle * Math.PI/180)
      swept.updateMatrixWorld(true)
      swept.traverse(part => {
        if (!(part instanceof Mesh)) return
        const { index, attributes: { position } } = part.geometry
        const count = index?.count ?? position.count
        for (let i = 0; i < count; i += 3) {
          facet.a.fromBufferAttribute(position, index?.getX(i) ?? i).applyMatrix4(part.matrixWorld)
          facet.b.fromBufferAttribute(position, index?.getX(i+1) ?? i+1).applyMatrix4(part.matrixWorld)
          facet.c.fromBufferAttribute(position, index?.getX(i+2) ?? i+2).applyMatrix4(part.matrixWorld)
          nearest = Math.min(nearest, facet.closestPointToPoint(centre, foot).distanceTo(centre))
        }
      })
    }
    assert.ok(Number.isFinite(nearest) && nearest > radius + .005)
    assert.equal(scene.getObjectByName('docking-deck')!.userData.draco, 4)
    assert.equal(scene.getObjectByName('capsule-skin')!.userData.draco, 12)
    assert.equal(scene.getObjectByName('capsule-skin')!.userData.escapePairs, 4)
    assert.equal(scene.getObjectByName('viewports')!.userData.panes, 2)
    assert.equal(scene.getObjectByName('trunk-fins')!.children.length, 4)
    const trunk = scene.getObjectByName('unpressurized-trunk')!
    assert.ok(Math.abs(new Box3().setFromObject(trunk, true).getSize(new Vector3()).x - 4.94) < .01)
    for (const name of ['solar-half', 'radiator-half']) assert.ok(trunk.getObjectByName(name))
    return
  }
  if (spec.id === 'dragon-polaris') {
    assert.equal(control?.view, 'coupling')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('coupling', true, opened.getObjectByName('skywalker')!)
    const pivot = scene.getObjectByName('nose-pivot')!, raised = opened.getObjectByName('nose-pivot')!
    assert.ok(pivot.getWorldPosition(new Vector3()).distanceTo(raised.getWorldPosition(new Vector3())) < 1e-5)
    assert.ok(Math.abs(raised.quaternion.angleTo(pivot.quaternion) - 118 * Math.PI / 180) < .001)
    assert.ok(new Box3().setFromObject(raised, true).max.z < -1.03)
    assert.ok(Math.abs(new Box3().setFromObject(pivot, true).max.y - 8.1) < .002)
    assert.ok(scene.getObjectByName('skywalker')!.matrixWorld.equals(opened.getObjectByName('skywalker')!.matrixWorld))
    assert.ok(!scene.getObjectByName('soft-capture-ring') && !scene.getObjectByName('panoramic-glass'))
    const hatch = scene.getObjectByName('eva-hatch-pivot')!, open = opened.getObjectByName('eva-hatch-pivot')!
    assert.ok(Math.abs(hatch.quaternion.angleTo(open.quaternion) - 107 * Math.PI / 180) < .001)
    assert.ok(new Box3().setFromObject(open, true).max.y < 6.72)
    for (let i = -1; i < 12; i++) {
      const a = i * Math.PI / 6, r = i === -1 ? 0 : .309
      const eye = new Vector3(r * Math.sin(a), 6.112, r * Math.cos(a))
      const corridor = new Raycaster(eye, new Vector3(0, 1, 0))
      assert.ok(corridor.intersectObject(scene)[0].object.name.startsWith('eva-hatch'))
      assert.equal(corridor.intersectObject(opened).length, 0)
    }
    assert.ok(scene.getObjectByName('trunk-terminal'))
    assert.equal(scene.getObjectByName('docking-deck')!.userData.draco, 4)
    assert.equal(scene.getObjectByName('capsule-skin')!.userData.draco, 12)
    assert.equal(scene.getObjectByName('capsule-skin')!.userData.escapePairs, 4)
    assert.equal(scene.getObjectByName('viewports')!.userData.panes, 2)
    assert.equal(scene.getObjectByName('trunk-fins')!.children.length, 4)
    const trunk = scene.getObjectByName('unpressurized-trunk')!
    assert.ok(Math.abs(new Box3().setFromObject(trunk, true).getSize(new Vector3()).x - 4.94) < .01)
    for (const name of ['solar-half', 'radiator-half']) assert.ok(trunk.getObjectByName(name))
    return
  }
  if (spec.id === 'dragon-usdv') {
    assert.equal(control?.view, 'fins')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const span = new Box3().setFromObject(scene, true).getSize(new Vector3()).x
    assert.ok(Math.abs(span - 22.4) < .01)
    assert.equal(scene.getObjectByName('docking-deck')!.userData.draco, 4)
    assert.equal(scene.getObjectByName('capsule-skin')!.userData.draco, 12)
    assert.equal(scene.getObjectByName('capsule-skin')!.userData.escapePairs, 0)
    assert.equal(scene.getObjectByName('soft-capture-ring')!.userData.petals, 3)
    assert.ok(!scene.getObjectByName('nose-pivot') && !scene.getObjectByName('trunk-fins'))
    const jets = scene.getObjectByName('deorbit-array')!
    assert.equal(jets.children.length, 30)
    assertFramed('engines', false, jets)
    assert.ok(jets.matrixWorld.equals(opened.getObjectByName(jets.name)!.matrixWorld))
    for (let i = 0; i < 30; i++) {
      const a = i * Math.PI / 15
      const depth = (r: number) => {
        const eye = new Vector3(r * Math.sin(a), -.6, r * Math.cos(a))
        return new Raycaster(eye, new Vector3(0, 1, 0)).intersectObject(jets)[0].point.y
      }
      assert.ok(depth(1.51) - depth(1.576) > .086)
    }
    for (const side of ['port', 'starboard']) {
      const wing = scene.getObjectByName('solar-pivot-' + side)!
      const rotated = opened.getObjectByName(wing.name)!
      assert.ok(wing.getWorldPosition(new Vector3()).distanceTo(rotated.getWorldPosition(new Vector3())) < 1e-6)
      assert.ok(Math.abs(wing.quaternion.angleTo(rotated.quaternion) - .3 * Math.PI) < .001)
      assert.equal(wing.userData.panels, 64)
      const edges = new Box3().setFromObject(rotated, true)
      assert.ok(side === 'port' ? edges.max.x < -1.94 : edges.min.x > 1.94)
    }
    return
  }
  if (spec.id === 'starlink-tintin') {
    assert.equal(control?.view, 'full')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const core = scene.getObjectByName('microsat-bus')!
    const dims = new Box3().setFromObject(core, true).getSize(new Vector3())
    assert.ok(dims.distanceTo(new Vector3(.7, 1.1, .7)) < .002)
    assert.ok(core.matrixWorld.equals(opened.getObjectByName(core.name)!.matrixWorld))
    assert.equal(scene.getObjectByName('broadband-panels')!.children.length, 2)
    const unfolded = new Box3().setFromObject(opened, true)
    assert.ok(Math.abs(unfolded.getSize(new Vector3()).z - 17.29) < .01)
    const antennas = new Box3().setFromObject(scene.getObjectByName('broadband-panels')!, true)
    assert.ok(Math.abs(antennas.getSize(new Vector3()).z - 1.777) < .003)
    for (const pose of [scene, opened]) {
      const matrices = new Set<string>()
      const key = (matrix: Matrix4) => matrix.elements.map(n => Math.round(n * 100000)).join(',')
      for (const side of ['fore', 'aft']) {
        for (const leaf of pose.getObjectByName(side + '-leaves')!.children) matrices.add(key(leaf.matrixWorld))
      }
      const shared = new Set<string>()
      pose.traverseVisible(part => {
        if (part instanceof Mesh) shared.add(part.geometry.uuid + '/' + part.material.uuid)
      })
      const dispose = instanceRigidParts(pose)
      let calls = 0, count = 0
      const matrix = new Matrix4()
      pose.traverseVisible(part => {
        if (!(part instanceof Mesh)) return
        calls++
        const instances = part instanceof InstancedMesh ? part.count : 1
        count += instances * (part.geometry.index?.count ?? part.geometry.attributes.position.count) / 3
        if (part instanceof InstancedMesh && instances === 64) {
          for (let i = 0; i < instances; i++) {
            part.getMatrixAt(i, matrix)
            matrices.delete(key(matrix))
          }
        }
      })
      assert.equal(count, triangles)
      assert.equal(calls, shared.size)
      assert.equal(matrices.size, 0)
      dispose()
      assert.ok(pose.getObjectByName('fore-leaf-01')!.children.every(part => part.visible))
    }
    for (const side of ['fore', 'aft']) {
      const wing = opened.getObjectByName(side + '-leaves')!
      const packed = scene.getObjectByName(wing.name)!
      const span = new Box3().setFromObject(wing, true).getSize(new Vector3())
      assert.ok(Math.abs(span.y - 2) < .004 && Math.abs(span.z - 8) < .004)
      assert.equal(wing.children.length, 32)
      assert.ok(new Box3().setFromObject(packed, true).getSize(new Vector3()).z < .205)
      const truss = opened.getObjectByName(side + '-cross-arms')!
      assert.equal(truss.children.length, 10)
      for (const link of truss.children) {
        const lo = link.localToWorld(new Vector3(0, 0, -.828))
        const hi = link.localToWorld(new Vector3(0, 0, .828))
        assert.ok(Math.abs(lo.distanceTo(hi) - 1.656) < .00001)
        assert.ok(Math.abs(Math.abs(hi.z - lo.z) - 1.6) < .0001)
      }
      // Neighbouring fold axes stay together in both poses, without stretching the panels.
      const d = side === 'fore' ? -1 : 1
      for (const state of [wing, packed]) {
        const ends = state.children.map(leaf => {
          const a = leaf.localToWorld(new Vector3(0, 0, d * .125))
          const b = leaf.localToWorld(new Vector3(0, 0, -d * .125))
          assert.ok(Math.abs(a.distanceTo(b) - .25) < .00001)
          return { a, b }
        }).sort((a,b) => d * (b.a.z - a.a.z))
        for (let j = 1; j < ends.length; j++) assert.ok(ends[j-1].b.distanceTo(ends[j].a) < .0001)
      }
    }
    return
  }
  if (spec.id === 'starlink-v0-9') {
    assert.equal(control?.view, 'full')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const bus = scene.getObjectByName('flat-platform')!
    assert.ok(bus.matrixWorld.equals(opened.getObjectByName(bus.name)!.matrixWorld))
    const deck = new Box3().setFromObject(bus.getObjectByName('stepped-deck')!, true)
    assert.ok(Math.abs(deck.getSize(new Vector3()).x - 2.8) < .01)
    assert.equal(bus.getObjectByName('stack-interfaces')!.children.length, 3)
    assert.equal(bus.getObjectByName('earth-antennas')!.children.length, 4)
    assert.equal(bus.getObjectByName('edge-dishes')!.children.length, 2)
    assert.ok(bus.getObjectByName('horizon-camera'))
    const hall = bus.getObjectByName('krypton-hall')!
    const profile = (x: number) => new Raycaster(new Vector3(-.545 + x, .118, 1), new Vector3(0, 0, -1)).intersectObject(hall)[0].distance
    assert.ok(profile(.051) - profile(.077) > .016)
    const wing = scene.getObjectByName('sun-blanket')!
    const extent = new Box3().setFromObject(wing, true).getSize(new Vector3())
    assert.ok(Math.abs(extent.y - 8.1) < .013 && Math.abs(extent.x - 2.8) < .003)
    const folded = opened.getObjectByName(wing.name)!
    assert.equal(folded.children.length, 12)
    const half = new Box3().setFromObject(folded, true)
    assert.ok(Math.abs(half.getSize(new Vector3()).y - 4.05) < .015)
    assert.ok(half.min.y > new Box3().setFromObject(bus, true).max.y)
    // Measure both ends of every panel in glTF coordinates at both poses.
    for (const panels of [wing, folded]) {
      const hinge = panels.getWorldPosition(new Vector3())
      for (let i = 1; i <= 12; i++) {
        const part = panels.getObjectByName('sun-blanket-leaf-' + i)!
        const root = part.localToWorld(new Vector3(0, -.3375, 0))
        const tip = part.localToWorld(new Vector3(0, .3375, 0))
        assert.ok(root.distanceTo(hinge) < .00001)
        assert.ok(Math.abs(tip.distanceTo(root) - .675) < .00001)
        hinge.copy(tip)
      }
    }
    return
  }
  if (spec.id === 'starlink-v1') {
    assert.equal(control?.view, 'full')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const bus = scene.getObjectByName('network-platform')!
    assert.ok(bus.matrixWorld.equals(opened.getObjectByName(bus.name)!.matrixWorld))
    const pivot = scene.getObjectByName('array-bearing')!, rotated = opened.getObjectByName(pivot.name)!
    assert.ok(pivot.position.distanceTo(rotated.position) < .00001)
    assert.ok(Math.abs(pivot.quaternion.angleTo(rotated.quaternion) - Math.PI/2) < .00001)
    const panels = pivot.getObjectByName('v1-blanket')!
    assert.equal(panels.children.length, 12)
    const width = new Box3().setFromObject(panels, true).getSize(new Vector3())
    assert.ok(Math.abs(width.x - 2.8) < .003 && Math.abs(width.y - 8.1) < .013)
    const raised = new Box3().setFromObject(rotated.getObjectByName(panels.name)!, true)
    assert.ok(Math.abs(raised.getSize(new Vector3()).z - width.y) < .001)
    assert.ok(raised.min.y > .245 && raised.max.y < .263)
    assert.equal(bus.getObjectByName('stack-interfaces')!.children.length, 3)
    assert.equal(bus.getObjectByName('gateway-dishes')!.children.filter(o => o.name.endsWith('-reflector')).length, 2)
    for (const side of ['left', 'right']) {
      const ribs = bus.getObjectByName(side + '-rear-ribs') as Mesh
      const positions = ribs.geometry.attributes.position
      for (let i = 0; i < positions.count; i++) {
        const radius = Math.hypot(positions.getX(i), positions.getZ(i))
        assert.ok(positions.getY(i) < .025 * (radius / .09) ** 2 - .0007)
      }
    }
    for (const name of ['tracking-head', 'aft-tracking-head', 'krypton-hall']) assert.ok(bus.getObjectByName(name))
    const faces = bus.getObjectByName('earth-antennas')!
    assert.equal(faces.children.length, 4)
    for (const patch of faces.children) {
      const position = patch.getWorldPosition(new Vector3())
      const hit = new Raycaster(position.setY(-.8), new Vector3(0, 1, 0)).intersectObject(bus)[0]
      assert.equal(hit.object.parent, patch)
      const mesh = hit.object as Mesh
      assert.ok(!Array.isArray(mesh.material) && mesh.material.name === 'radome')
    }
    return
  }
  if (spec.id === 'starlink-darksat') {
    assert.equal(control?.view, 'ring')
    assertFramed('full', false, scene)
    const visibleSurface = (object: Object3D, origin: Vector3, direction: Vector3) => {
      const targets: Mesh[] = []
      object.traverseVisible(part => { if (part instanceof Mesh) targets.push(part) })
      const result = new Raycaster(origin, direction).intersectObjects(targets, false)[0]
      const material = (result.object as Mesh).material
      assert.ok(!Array.isArray(material))
      return material.name
    }
    for (const [w, h] of [[286, 600], [560, 620], [960, 840]]) {
      assert.deepEqual(spacecraftShot(spec.id, 'ring', false, w, h), spacecraftShot(spec.id, 'coupling', true, w, h))
    }
    let count = 0
    for (const [tree, white] of [[scene, false], [opened, true]] as const) {
      const bus = tree.getObjectByName('network-platform')!
      tree.traverse(part => {
        if (part.userData.darkTrial) {
          assert.equal(part.visible, !white)
          if (!white) count++
        }
      })
      const target = white ? 'radome' : 'specular-black'
      for (const face of bus.getObjectByName('earth-antennas')!.children) {
        const center = face.getWorldPosition(new Vector3())
        for (const delta of [0, -.167, .167]) {
          const origin = center.clone().setY(-1)
          origin.x += delta
          assert.equal(visibleSurface(bus, origin, new Vector3(0,1,0)), target)
        }
      }
      for (const side of ['left','right']) {
        const dish = bus.getObjectByName(side + '-reflector')!
        const origin = dish.localToWorld(new Vector3(.046, .275, .014))
        const axis = new Vector3(0, -1, 0).transformDirection(dish.matrixWorld)
        assert.equal(visibleSurface(dish, origin, axis), target)
      }
    }
    assert.equal(count, 8)
    return
  }
  if (spec.id === 'starlink-visorsat') {
    assert.equal(control?.view, 'ring')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const bus = scene.getObjectByName('visor-platform')!
    const deck = new Box3().setFromObject(bus, true)
    assert.equal(bus.getObjectByName('nadir-radomes')!.children.length, 4)
    assert.ok(bus.matrixWorld.equals(opened.getObjectByName(bus.name)!.matrixWorld))
    assert.ok(bus.getObjectByName('starboard-dish') && bus.getObjectByName('slanted-optic'))
    const dishSpace = bus.getObjectByName('starboard-dish')!.matrixWorld.clone().invert()
    const point = new Vector3()
    bus.getObjectByName('outrigger-trays')!.traverse(piece => {
      if (!(piece instanceof Mesh)) return
      const toDish = dishSpace.clone().multiply(piece.matrixWorld)
      const vertices = piece.geometry.attributes.position
      for (let i = 0; i < vertices.count; i++) {
        point.fromBufferAttribute(vertices, i).applyMatrix4(toDish)
        const r = Math.hypot(point.x, point.z)
        if (r < .09) assert.ok(point.y < .025 * (r / .09) ** 2 - .001)
      }
    })
    const span = new Box3().setFromObject(bus.getObjectByName('visor-blanket')!, true).getSize(new Vector3())
    assert.ok(Math.abs(span.y - 8.1) < .013 && Math.abs(span.x - 2.8) < .003)
    for (const label of ['notched', 'extended']) {
      const blade = scene.getObjectByName(label + '-shade')!
      const folded = opened.getObjectByName(blade.name)!
      assert.ok(blade.position.distanceTo(folded.position) < 1e-6)
      assert.ok(Math.abs(blade.quaternion.angleTo(folded.quaternion) - Math.PI/2) < .00001)
      const sheet = new Box3().setFromObject(blade.getObjectByName(label + '-blank')!, true)
      const stowed = new Box3().setFromObject(folded, true)
      assert.ok(sheet.min.y >= 0 && sheet.min.y < .009)
      assert.ok(stowed.max.y < deck.min.y && stowed.min.z > .135)
      // Trace through characteristic changes of width, including the small bottom tab.
      const covered = (x: number, y: number) => !!new Raycaster(new Vector3(x,y,1.1),new Vector3(0,0,-1)).intersectObject(blade)[0]
      if (label === 'notched') {
        assert.ok(covered(.748, .025) && !covered(.589,.025))
        assert.ok(covered(1.087, .163) && !covered(1.087,.257))
      } else assert.ok(covered(-1.46,.169) && !covered(-1.46,.339))
    }
    return
  }
  if (spec.id === 'starlink-v1-5') {
    assert.equal(control?.view, 'ring')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const deck = scene.getObjectByName('laser-platform')!
    assert.equal(deck.getObjectByName('dielectric-panels')!.children.length, 4)
    const wing = deck.getObjectByName('laser-sail')!
    const extent = new Box3().setFromObject(wing, true).getSize(new Vector3())
    assert.ok(Math.abs(extent.y - 8.1) < .035 && Math.abs(extent.x - 2.8) < .005)
    assert.ok(wing.getObjectByName('scissor-spine'))
    assert.ok(deck.getObjectByName('fore-dish')!.position.z < 0 && deck.getObjectByName('aft-dish')!.position.z > 0)
    // A clear line through the centre alone missed a hinge cutting into the bore wall.
    for (const spool of deck.getObjectByName('stack-interfaces')!.children) {
      const base = spool.getWorldPosition(new Vector3())
      for (let i = 0; i <= 24; i++) {
        const a = i * Math.PI / 12, r = i ? .043 : 0
        const origin = base.clone().add(new Vector3(r * Math.cos(a), -.15, r * Math.sin(a)))
        const ray = new Raycaster(origin, new Vector3(0,1,0), 0, .41)
        assert.equal(ray.intersectObject(scene).length, 0, spool.name)
      }
    }
    for (const key of ['side', 'fore', 'aft']) {
      const pivot = key + '-elbow'
      const barrel = key + '-turret'
      const arm = deck.getObjectByName(pivot)!
      const head = deck.getObjectByName(barrel)!
      const turned = opened.getObjectByName(barrel)!
      assert.ok(arm.position.equals(opened.getObjectByName(pivot)!.position))
      assert.ok(head.position.equals(turned.position))
      assert.ok(Math.abs(head.quaternion.angleTo(turned.quaternion) - Math.abs(head.userData.scanAngle)) < .00001)
      for (const [part, model] of [[head, scene], [turned, opened]]) {
        const direction = new Vector3(0,0,1).transformDirection(part.matrixWorld)
        const eye = part.getWorldPosition(new Vector3()).addScaledVector(direction,.92)
        const hit = new Raycaster(eye,direction.negate()).intersectObject(model)[0]
        assert.equal(hit.object.parent?.name, key + '-objective')
        assert.ok(Math.abs(hit.distance - .857) < .001)
      }
    }
    return
  }
  if (spec.id === 'starlink-v2-mini') {
    assert.equal(control?.view, 'full')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const deck = scene.getObjectByName('v2-platform')!
    const body = new Box3().setFromObject(deck.getObjectByName('central-body')!, true).getSize(new Vector3())
    assert.ok(Math.abs(body.x - 2.7) < .018 && Math.abs(body.y - 4.1) < .017 && Math.abs(body.z - .32) < .024)
    assert.equal(deck.getObjectByName('dual-band-antennas')!.children.length, 3)
    for (const key of ['forward-laser-1', 'forward-laser-2', 'rear-laser', 'argon-head', 'forward-wheels', 'rear-wheels']) {
      assert.ok(deck.getObjectByName(key)?.matrixWorld.equals(opened.getObjectByName(key)!.matrixWorld))
    }
    for (const label of ['forward-laser-1', 'forward-laser-2', 'rear-laser']) {
      const station = deck.getObjectByName(label)!
      const eye = station.localToWorld(new Vector3(.046, .12, .87))
      const axis = new Vector3(0,0,-1).transformDirection(station.matrixWorld)
      const hit = new Raycaster(eye, axis).intersectObject(scene)[0]
      assert.ok(hit.object.parent?.name.startsWith('laser-window'))
      assert.ok(Math.abs(hit.distance - .645) < .0001)
    }
    for (const side of ['east-array', 'west-array']) {
      const arm = deck.getObjectByName(side)!
      const posed = opened.getObjectByName(side)!
      assert.ok(arm.position.distanceTo(posed.position) < .00001)
      assert.ok(Math.abs(arm.quaternion.angleTo(posed.quaternion) - .925) < .00001)
      const leaves = arm.children.find(p => p.userData.length === 12.8)!
      const size = new Box3().setFromObject(leaves, true).getSize(new Vector3())
      assert.ok(Math.abs(size.x - 12.8) < .017 && Math.abs(size.y - 4.1) < .004)
      assert.equal(leaves.children.reduce((n,p) => n + p.userData.cells, 0), 2080)
      // Rotate the spar and its whole blanket together, leaving the bus fixed.
      const moved = posed.children.find(p => p.userData.length === 12.8)!
      assert.ok(moved.getWorldPosition(new Vector3()).distanceTo(leaves.getWorldPosition(new Vector3())) > .15)
    }
    return
  }
  if (spec.id === 'starlink-direct') {
    assert.equal(control?.view, 'coupling')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const plate = scene.getObjectByName('cellular-face')!
    const separated = opened.getObjectByName('cellular-face')!
    assertFramed('coupling', true, separated)
    const folded = scene.clone(true)
    applyInspectionPose(folded, spec.id, true)
    folded.updateMatrixWorld(true)
    const carried = folded.getObjectByName('cellular-face')!
    const body = new Box3().setFromObject(scene.getObjectByName('central-body')!, true)
    const carriedFace = new Box3().setFromObject(carried.getObjectByName('cellular-deck')!, true)
    const deployed = new Box3().setFromObject(plate, true)
    assert.ok(deployed.max.y < body.min.y && Math.abs(deployed.min.y) < .003)
    assert.ok(carriedFace.min.y > body.min.y && carriedFace.max.y <= body.max.y + .002)
    assert.ok(carriedFace.min.z > body.max.z)
    assert.ok(carried.getWorldPosition(new Vector3()).y - plate.getWorldPosition(new Vector3()).y > 4.8)
    assert.equal(folded.getObjectByName('mobile-bridge')!.visible, false)
    assert.equal(scene.getObjectByName('mobile-bridge')!.children.length, 2)
    assert.equal(scene.getObjectByName('mobile-bridge')!.visible, true)
    assert.ok(folded.getObjectByName('solar-pair')!.matrixWorld.equals(scene.getObjectByName('solar-pair')!.matrixWorld))
    // Sample the narrow clearance between the two pairs of mating rings.
    // The bridge lands behind the antenna foot and in front of the wheel pod.
    const bridge = scene.getObjectByName('mobile-bridge')!
    const wheels = scene.getObjectByName('rear-wheels')!
    for (const x of [-.537, .537]) {
      for (const [y, sign, seat] of [[2.447, -1, plate], [2.939, 1, wheels]] as const) {
        const origin = new Vector3(x, y, .151005)
        const onArm = new Raycaster(origin, new Vector3(0, 0, sign)).intersectObject(bridge)[0]
        const onSeat = new Raycaster(origin, new Vector3(0, 0, -sign)).intersectObject(seat)[0]
        assert.ok(onArm && onSeat && onArm.distance + onSeat.distance < .00003)
      }
    }
    const radiators = plate.getObjectByName('cellular-pairs')!
    for (const [w, h] of [[286, 600], [390, 557], [980, 850]]) {
      const shot = spacecraftShot(spec.id, 'fins', true, w, h)
      const removeYaw = new Matrix4().makeRotationY(.45)
      const origin = new Vector3(...shot.target).add(new Vector3(...shot.offset))
        .add(new Vector3(0, 2.9, 0)).applyMatrix4(removeYaw).multiplyScalar(spec.height / 5.8)
      const direction = new Vector3(...shot.offset).negate().transformDirection(removeYaw)
      const hit = new Raycaster(origin, direction).intersectObject(opened)[0]
      assert.ok(hit && hit.distance > .88 && hit.distance < 1.12)
      assert.equal(hit.object.parent?.name, 'rear-rails')
    }
    const size = new Box3().setFromObject(plate.getObjectByName('cellular-deck')!, true).getSize(new Vector3())
    assert.ok(Math.abs(size.x - 2.7) < .001 && Math.abs(size.y - 2.3) < .001)
    assert.equal(radiators.children.length, 20)
    assert.equal(radiators.children.reduce((sum, p) => sum + p.userData.patches, 0), 1660)
    const displacement = separated.getWorldPosition(new Vector3()).sub(plate.getWorldPosition(new Vector3()))
    assert.ok(displacement.distanceTo(new Vector3(0, 0, 1.72)) < .00001)
    assert.equal(new Box3().setFromObject(separated, true).intersectsBox(
      new Box3().setFromObject(opened.getObjectByName('central-body')!, true)), false)
    for (const name of ['solar-pair', 'central-body', 'argon-head', 'forward-wheels', 'forward-laser-1']) {
      assert.ok(scene.getObjectByName(name)!.matrixWorld.equals(opened.getObjectByName(name)!.matrixWorld))
    }
    return
  }
  if (spec.id === 'starlink-v3') {
    assert.equal(control?.view, 'mounts')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const bus = scene.getObjectByName('terabit-platform')!
    const size = new Box3().setFromObject(bus.getObjectByName('terabit-hull')!, true).getSize(new Vector3())
    assert.ok(Math.abs(size.x - 2.6) < .001 && Math.abs(size.y - 5) < .001)
    assert.equal(bus.getObjectByName('three-apertures')!.children.length, 3)
    const lasers = bus.getObjectByName('space-lasers')!
    assert.equal(lasers.children.length, 6)
    for (const bank of [-1, 1]) {
      const trio = lasers.children.filter(p => Math.sign(p.position.z) === bank)
      assert.equal(trio.length, 3)
      for (const head of trio) {
        assert.ok(head.matrixWorld.equals(opened.getObjectByName(head.name)!.matrixWorld))
        const eye = head.localToWorld(new Vector3(0, .72, 0))
        const axis = new Vector3(0, -1, 0).transformDirection(head.matrixWorld)
        const hit = new Raycaster(eye, axis).intersectObject(scene)[0]
        assert.ok(hit?.object instanceof Mesh && hit.object.material.name === 'laser-sapphire')
      }
    }
    for (const side of ['left-blanket', 'right-blanket']) {
      const array = bus.getObjectByName(side)!
      assert.equal(array.children.length, 4)
      for (const strip of array.children) {
        const length = new Box3().setFromObject(strip, true).getSize(new Vector3()).x
        assert.ok(Math.abs(length - 19) < .015)
        assert.equal(strip.children.length, 32)
      }
    }
    const pivots: Object3D[] = []
    bus.traverse(p => { if (p.userData.rfPitch !== undefined) pivots.push(p) })
    assert.equal(pivots.length, 4)
    for (const pivot of pivots) {
      const turned = opened.getObjectByName(pivot.name)!
      assert.ok(Math.abs(turned.quaternion.angleTo(pivot.quaternion) - .502) < .00001)
      assert.ok(turned.getWorldPosition(new Vector3()).distanceTo(pivot.getWorldPosition(new Vector3())) < .00001)
      const center = new Vector3(0, .362, 0)
      assert.ok(pivot.localToWorld(center.clone()).distanceTo(turned.localToWorld(center)) > .17)
    }
    return
  }
  if (spec.id === 'starlink-mobile-2') {
    assert.equal(control?.view, 'full')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const hull = new Box3().setFromObject(scene.getObjectByName('mobile-hull')!, true)
    const antenna = new Box3().setFromObject(scene.getObjectByName('outboard-frame')!, true)
    assert.ok(Math.abs(hull.getSize(new Vector3()).x - 2.7) < .001)
    assert.ok(Math.abs(hull.getSize(new Vector3()).y - 4.1) < .001)
    assert.ok(antenna.max.y < hull.min.y - 1.3)
    assert.ok(Math.abs(antenna.getSize(new Vector3()).y - 2.7) < .002)
    assert.equal(scene.getObjectByName('mast-pair')!.children.length, 2)
    const cells = scene.getObjectByName('phone-subpanels')!
    assert.equal(cells.children.length, 25)
    assert.equal(cells.children.reduce((n, part) => n + part.userData.patches, 0), 1600)
    const sample = (x: number, y: number, side: number) =>
      new Raycaster(new Vector3(x, y, side), new Vector3(0, 0, -side)).intersectObject(scene)[0]
    assert.equal(sample(-2.1, 3.96, 1).object.parent?.name, 'shallow-bowl')
    assert.equal(sample(.731, 8.38, 1).object.parent?.name, 'ribbed-box')
    assert.equal(sample(.5845, 1.3853, -1).object.parent?.parent, cells)
    assert.equal(sample(.5845, 1.3853, 1).object.parent?.parent, cells)
    assert.equal(sample(1.8, 6.1, 1), undefined, 'The center of the diamond yoke should be open.')
    assert.ok(Math.abs(bounds.getSize(new Vector3()).x - 29.2) < .005)
    for (const id of ['west-array', 'east-array']) {
      const before = scene.getObjectByName(id)!
      const after = opened.getObjectByName(id)!
      const course = before.children.find(c => c.userData.rows === 15)!
      assert.equal(course.children.length, 60)
      assert.equal(course.children.reduce((n, p) => n + p.userData.cells, 0), 1800)
      const size = new Box3().setFromObject(course, true).getSize(new Vector3())
      assert.ok(Math.abs(size.x - 10.9) < .005 && Math.abs(size.y - 3.25) < .005)
      assert.ok(Math.abs(before.quaternion.angleTo(after.quaternion) - .799) < .00001)
      assert.ok(before.getWorldPosition(new Vector3()).distanceTo(after.getWorldPosition(new Vector3())) < .00001)
      assert.ok(new Box3().setFromObject(after, true).getSize(new Vector3()).z > 2.31)
    }
    for (const id of ['outboard-frame', 'mast-pair', 'mobile-hull', 'single-reflector']) {
      assert.ok(scene.getObjectByName(id)!.matrixWorld.equals(opened.getObjectByName(id)!.matrixWorld))
    }
    return
  }
  if (spec.id === 'starlink-v2') {
    assert.equal(control?.view, 'full')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const tray = new Box3().setFromObject(scene.getObjectByName('gen-two-tray')!, true)
    const size = tray.getSize(new Vector3())
    assert.ok(Math.abs(size.x - 2.7) < .001 && Math.abs(size.y - 6.4) < .001)
    assert.ok(bounds.getSize(new Vector3()).x < 2.74)
    assert.ok(scene.getObjectByName('full-length-spine'))
    let discs = 0
    scene.traverse(part => { if (part.userData.sectors === 6) discs++ })
    assert.equal(discs, 4)
    for (const id of ['north-blanket', 'south-blanket']) {
      const stack = scene.getObjectByName(id)!
      const wing = opened.getObjectByName(id)!
      assert.equal(stack.children.length, 40)
      assert.equal(wing.children.reduce((n, panel) => n + panel.userData.cells, 0), 6400)
      const packed = new Box3().setFromObject(stack, true)
      assert.ok(tray.containsBox(packed))
      assert.ok(packed.getSize(new Vector3()).x < .506)
      const deployed = new Box3().setFromObject(wing, true)
      assert.ok(!tray.intersectsBox(deployed))
      const extent = deployed.getSize(new Vector3())
      assert.ok(Math.abs(extent.x - 20.2) < .002 && Math.abs(extent.y - 6.36) < .002)
      assert.ok(extent.z < .0025)
      // Linked nodes need not be emitted in physical stacking order.
      const layers = stack.children.map(leaf => new Box3().setFromObject(leaf, true))
        .sort((a, b) => a.min.z - b.min.z)
      for (let i = 1; i < layers.length; i++) {
        assert.ok(layers[i].min.z > layers[i - 1].max.z + .0008)
      }
      const x = Math.sign(packed.min.x) * .955
      for (const side of [-1, 1]) {
        const origin = new Vector3(x, 3.56 + 3 * side, .012)
        const end = scene.getObjectByName(side === 1 ? 'large-head' : 'large-tail')!
        const hit = new Raycaster(origin, new Vector3(0, side, 0)).intersectObject(end)[0]
        const clearance = (side > 0 ? hit.point.y - packed.max.y : packed.min.y - hit.point.y)
        assert.ok(clearance > .005 && clearance < .007)
      }
    }
    for (const id of ['large-head', 'large-tail', 'equipment-covers', 'full-length-spine']) {
      assert.ok(scene.getObjectByName(id)!.matrixWorld.equals(opened.getObjectByName(id)!.matrixWorld))
    }
    return
  }
  if (spec.id === 'falcon-x') {
    const motors = scene.getObjectByName('merlin-2')!
    assert.equal(motors.children.length, 3)
    assert.equal(motors.userData.engineCount, 3)
    assert.equal(motors.parent?.name, 'first-stage')
    const plate = new Box3().setFromObject(scene.getObjectByName('pearl-barrel')!, true)
    assert.ok(Math.abs(plate.max.x - 3) < .05 && Math.abs(plate.max.y - 39.386) < .01)
    const tips = motors.children.map(o => new Box3().setFromObject(o, true))
    for (let i = 0; i < 3; ++i) {
      const center = motors.children[i].position
      const radius = tips[i].getSize(new Vector3()).x / 2
      assert.ok(Math.abs(tips[i].min.y) < .001 && center.length() + radius < 3)
      assert.ok(center.distanceTo(motors.children[(i + 1) % 3].position) > 2 * radius)
      const hit = new Raycaster(center.clone().setY(-1), new Vector3(0, 1, 0)).intersectObject(scene)[0]
      assert.ok(hit.point.y > 2, 'Open bell past the lip')
    }
    for (let i = 1; i <= 4; ++i) assert.ok(scene.getObjectByName('skirt-blister-' + i))
    const shell = new Box3().setFromObject(scene.getObjectByName('fairing-left')!, true)
    assert.ok(Math.abs(shell.min.y - 65.99) < .01 && Math.abs(shell.max.x - 5) < .06)
    const chamber = opened.getObjectByName('display-vacuum')!
    const top = new Box3().setFromObject(opened.getObjectByName('first-stage')!, true).max.y
    assert.ok(new Box3().setFromObject(chamber, true).min.y > top)
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, motors)
    assertFramed('coupling', true, chamber)
    const instanced = instanceEngines(scene)
    assert.ok(motors.children.some(o => o instanceof InstancedMesh && o.count === 3))
    instanced.dispose()
    return
  }
  if (spec.id === 'falcon-x-heavy') {
    const names = ['first-stage', 'side-booster-left', 'side-booster-right']
    const cores = names.map(k => scene.getObjectByName(k)!)
    const spread = names.map(k => opened.getObjectByName(k)!)
    const arrays = (items: Object3D[]) => items.map(core => core.children.find(child => child.userData.engineCount === 3)!)
    const main = new Box3().setFromObject(cores[0], true)
    for (const [i, core] of cores.entries()) {
      const array = arrays(cores)[i]
      assert.equal(array.children.length, 3)
      for (const motor of array.children) {
        const origin = motor.getWorldPosition(new Vector3()).setY(-1)
        const hit = new Raycaster(origin, new Vector3(0, 1, 0)).intersectObject(scene)[0]
        assert.ok(hit.point.y > 2)
      }
      if (!i) continue
      const offset = array.children[0].getWorldPosition(new Vector3()).sub(core.position)
      assert.ok(offset.distanceTo(arrays(cores)[0].children[0].position) < .001)
      const b = new Box3().setFromObject(core, true)
      assert.ok(!b.intersectsBox(main), 'Side skins and two halves of each saddle must clear the central core')
      assert.ok(Math.abs(b.max.y - 48.672) < .01)
      assert.equal(core.children.filter(child => child.name.includes('saddle')).length, 2)
      assert.ok(Math.abs(spread[i].position.x) - Math.abs(core.position.x) > 8)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, ...arrays(cores))
    assertFramed('engines', true, ...arrays(spread))
    assertFramed('coupling', true, opened.getObjectByName('display-vacuum')!)
    const instanced = instanceEngines(scene)
    for (const a of arrays(cores)) assert.ok(a.children.some(o => o instanceof InstancedMesh && o.count === 3))
    instanced.dispose()
    return
  }
  if (spec.id === 'falcon-xx') {
    const motors = scene.getObjectByName('merlin-2')!
    assert.equal(motors.children.length, 6)
    assert.equal(motors.userData.engineCount, 6)
    for (const [i, bell] of motors.children.entries()) {
      const center = bell.position
      const rim = new Box3().setFromObject(bell, true).getSize(new Vector3()).x / 2
      assert.ok(Math.abs(center.length() - 3.281) < .001 && center.length() + rim < 5)
      assert.ok(center.distanceTo(motors.children[(i + 1) % 6].position) > 2 * rim)
      const hit = new Raycaster(center.clone().setY(-1), new Vector3(0, 1, 0)).intersectObject(scene)[0]
      assert.ok(hit.point.y > 2, 'Open bell interior beyond lip')
    }
    const first = scene.getObjectByName('first-stage')!
    assert.ok(first.getObjectByName('centre-belly'))
    assert.equal(first.children.filter(child => child.name.startsWith('skirt-blister-')).length, 8)
    const shell = scene.getObjectByName('fairing-left')!
    const cover = new Box3().setFromObject(shell, true)
    const barrel = new Box3().setFromObject(first.getObjectByName('pearl-barrel')!, true)
    assert.ok(Math.abs(cover.min.y - 79.144) < .01)
    assert.ok(Math.abs(cover.max.x - barrel.max.x) < .06)
    assert.ok(shell.getObjectByName('falcon-crest-2'))
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, motors)
    assertFramed('coupling', true, opened.getObjectByName('display-vacuum')!)
    return
  }
  if (spec.id === 'falcon-9-merlin-2') {
    const first = scene.getObjectByName('first-stage')!
    const cluster = first.getObjectByName('merlin-2')!
    assert.equal(cluster.userData.engineCount, 1)
    assert.equal(cluster.children.length, 1)
    assert.ok(cluster.children[0].position.length() < .001)
    assert.ok(first.getObjectByName('short-metal-cuff'))
    const lip = new Box3().setFromObject(cluster, true)
    assert.ok(Math.abs(lip.min.y) < .001 && lip.max.x > 1.28 && lip.max.x < 1.32)
    const contact = new Raycaster(new Vector3(0, -1, 0), new Vector3(0, 1, 0)).intersectObject(scene)[0]
    assert.ok(contact.point.y > 2)
    const upper = scene.getObjectByName('second-stage')!
    assert.ok(upper.getObjectByName('small-falcon-nine'))
    const cover = new Box3().setFromObject(scene.getObjectByName('fairing-left')!, true)
    assert.ok(Math.abs(cover.max.x - 2.6) < .02 && Math.abs(cover.min.y - 41.7) < .01)
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, cluster)
    assertFramed('coupling', true, opened.getObjectByName('display-vacuum')!)
    return
  }
  if (isHeavyFalconStudy(spec.id)) {
    const count = spec.id === 'falcon-9-heavy-2010-study' ? 9 : 1
    const skirt = count === 9 ? 'black-square-apron' : 'short-metal-cuff'
    const names = ['first-stage', 'side-booster-left', 'side-booster-right']
    const cores = names.map(k => scene.getObjectByName(k)!)
    const spread = names.map(k => opened.getObjectByName(k)!)
    const arrays = (items: Object3D[]) => items.map(core => core.children.find(child => child.userData.engineCount === count)!)
    const motors = arrays(cores)
    const main = new Box3().setFromObject(cores[0], true)
    for (const [i, core] of cores.entries()) {
      const array = motors[i]
      assert.ok(core.children.some(o => o.name.startsWith(skirt)))
      assert.equal(array.children.length, count)
      if (count === 9) {
        // The mirrored core picks up float32 transform roundoff in glTF.
        for (const x of [-1.069, 0, 1.069]) for (const z of [-1.069, 0, 1.069]) {
          const slot = new Vector3(x, 0, z)
          assert.ok(array.children.some(m => m.position.distanceTo(slot) < 1e-6))
        }
      }
      for (const motor of array.children) {
        const origin = motor.getWorldPosition(new Vector3()).setY(-1)
        const hit = new Raycaster(origin, new Vector3(0, 1, 0)).intersectObject(scene)[0]
        assert.ok(hit.point.y > (count === 9 ? .97 : 2))
      }
      if (!i) continue
      const b = new Box3().setFromObject(core, true)
      assert.ok(!b.intersectsBox(main), 'Side skins and two halves of each saddle must clear the central core')
      assert.ok(Math.abs(b.max.y - 36.534) < .01)
      assert.equal(core.children.filter(child => child.name.includes('saddle')).length, 2)
      assert.ok(Math.abs(spread[i].position.x) - Math.abs(core.position.x) > 4)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, ...motors)
    assertFramed('engines', true, ...arrays(spread))
    assertFramed('coupling', true, opened.getObjectByName('display-vacuum')!)
    assert.equal(cores.filter(core => core.getObjectByName('lower-flag')).length, 1)
    const batch = instanceEngines(scene)
    for (const cluster of motors) {
      assert.ok(cluster.children.some(c => c instanceof InstancedMesh && c.count === count))
    }
    batch.dispose()
    return
  }
  if (spec.id === 'falcon-9-2010-study') {
    const first = scene.getObjectByName('first-stage')!
    const cluster = first.getObjectByName('merlin-1d')!
    assert.equal(cluster.userData.engineCount, 9)
    assert.equal(cluster.children.length, 9)
    assert.ok(first.getObjectByName('black-square-apron'))
    assert.ok(!first.getObjectByName('short-metal-cuff'))
    const positions = cluster.children.map(m => m.position)
    assert.equal(new Set(positions.map(p => p.x)).size, 3)
    assert.equal(new Set(positions.map(p => p.z)).size, 3)
    for (const p of positions) {
      const hit = new Raycaster(p.clone().setY(-1), new Vector3(0, 1, 0)).intersectObject(scene)[0]
      assert.ok(hit.point.y > .97)
    }
    assert.ok(scene.getObjectByName('second-stage')!.getObjectByName('small-falcon-nine'))
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, cluster)
    assertFramed('coupling', true, opened.getObjectByName('display-vacuum')!)
    const batch = instanceEngines(scene)
    assert.ok(cluster.children.some(c => c instanceof InstancedMesh && c.count === 9))
    batch.dispose()
    return
  }
  if (spec.id === 'starlink-simulator') {
    const unit = scene.getObjectByName('mass-article')!
    const dims = new Box3().setFromObject(unit, true).getSize(new Vector3())
    assert.ok(Math.abs(dims.x - 5.2) < .005 && Math.abs(dims.y - 3.22) < .005)
    assert.ok(dims.z < .18 && dims.z > .15)
    let columns = 0
    unit.traverse(obj => { if (obj.userData.apertureCount === 5) columns++ })
    assert.equal(columns, 32)
    for (const sign of [-1, 1]) for (let col = 0; col < 16; col++) {
      const x = sign * (.133 + .156 * col)
      for (const row of [-1.13, -.691, 0, .691, 1.13]) {
        const ray = new Raycaster(new Vector3(x, row + 1.61, 1), new Vector3(0, 0, -1))
        assert.equal(ray.intersectObject(unit).length, 0, 'Light should pass through each slot')
        ray.ray.origin.x += .047
        assert.ok(ray.intersectObject(unit).length, 'A solid web should separate neighbouring slots')
      }
    }
    const stack = opened.getObjectByName('mass-article')!.parent!.children.filter(o => o.name.startsWith('mass-article'))
    assert.equal(stack.length, 8)
    for (let i = 1; i < stack.length; i++) {
      const a = new Box3().setFromObject(stack[i - 1], true)
      const b = new Box3().setFromObject(stack[i], true)
      assert.ok(a.min.z > b.max.z)
    }
    assertFramed('full', false, unit)
    assertFramed('full', true, opened)
    assertFramed('engines', true, opened)
    const dispose = instanceRigidParts(opened)
    assert.ok(opened.children.some(o => o instanceof InstancedMesh && o.count === 8 * 32))
    dispose()
    assert.equal(unit.parent!.children.filter(o => o.name.startsWith('mass-article')).length, 1)
    return
  }
  if (spec.id === 'falcon-reusable-2011') {
    const groups = ['return-booster', 'return-upper', 'return-capsule']
    const recovery = groups.map(name => opened.getObjectByName(name)!)
    const upper = opened.getObjectByName('return-upper')!
    assert.ok(upper.getObjectByName('swept-gold-shield'))
    assert.ok(upper.getObjectByName('return-nozzle'))
    assert.equal(scene.getObjectByName('merlin-1c')!.children.length, 9)
    for (const part of ['unpressurized-trunk', 'nose-cover']) {
      assert.ok(scene.getObjectByName(part)!.visible)
      assert.equal(opened.getObjectByName(part)!.visible, false)
    }
    let legs = 0, sleeves = 0, ports = 0
    opened.traverse(o => {
      ports += o.userData.jetCount ?? 0
      if (/^(?:shoe|capsule-foot)(?:_\d+)?$/.test(o.name)) {
        assert.ok(Math.abs(new Box3().setFromObject(o, true).min.y) < 1e-4, o.name)
        legs++
      }
      if (o.userData.travel !== undefined) {
        const closed = scene.getObjectByName(o.name)!
        assert.ok(o.position.y > closed.position.y)
        const end = o.getWorldPosition(new Vector3())
        const group = o.parent!.parent!
        const shoe = group.children.find(c => c.name.startsWith('shoe'))!
        assert.ok(end.distanceTo(shoe.getWorldPosition(new Vector3())) < .0001, o.name)
        sleeves++
      }
    })
    assert.deepEqual([legs, sleeves, ports], [12, 16, 8])
    const bounds = recovery.map(group => new Box3().setFromObject(group, true))
    for (const [i, b] of bounds.entries()) {
      assert.ok(Math.abs(b.min.y) < .0001)
      if (i > 0) assert.ok(bounds[i-1].max.x < b.min.x)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, ...recovery)
    assertFramed('engines', false, scene.getObjectByName('merlin-1c')!)
    assertFramed('engines', true, opened.getObjectByName('merlin-1c')!)
    return
  }
  if (spec.id === 'dragon-inflight-abort') {
    const craft = scene.getObjectByName('escape-vehicle')!
    const airborne = opened.getObjectByName('escape-vehicle')!
    const stage = scene.getObjectByName('inert-upper')!
    const base = scene.getObjectByName('first-stage')!
    assert.equal(base.getObjectByName('merlin-1d')!.children.length, 9)
    assert.ok(!scene.getObjectByName('merlin-vacuum'))
    assert.ok(!scene.getObjectByName('landing-leg-1') && !scene.getObjectByName('grid-fin-1'))
    const plume = base.getObjectByName('soot-and-frost')!
    assert.equal(plume.userData.flightNumber, 4)
    assert.ok(plume instanceof Mesh && plume.geometry.hasAttribute('color'))
    assert.ok(Math.abs(new Box3().setFromObject(stage, true).max.y - craft.position.y) < .01)
    assert.equal(craft.getObjectByName('trunk-fins')!.children.length, 4)
    assert.equal(craft.getObjectByName('capsule-skin')!.userData.escapePairs, 4)
    assert.ok(craft.getObjectByName('c205-markings') && !craft.getObjectByName('endeavour-markings'))
    assert.equal(airborne.position.y - craft.position.y, 11)
    const caps = craft.getObjectByName('escape-covers')!
    assert.equal(caps.userData.coverCount, 8)
    assert.equal(airborne.getObjectByName('escape-covers')!.visible, false)
    const pods = craft.getObjectByName('escape-fairings')!
    for (const a of [0, Math.PI]) for (const side of [-1, 1]) for (const pair of [-1, 1]) {
      const angle = a + side * (1.064 + pair * .068)
      const axis = new Vector3(Math.sin(angle), 0, Math.cos(angle))
      const ray = new Raycaster(axis.clone().multiplyScalar(3).setY(craft.position.y + 4.989), axis.negate())
      const cap = ray.intersectObject(craft)[0]
      assert.equal(cap.object, caps)
      assert.ok(ray.intersectObject(pods)[0].distance - cap.distance > .22)
    }
    for (const name of ['dragon-capsule', 'unpressurized-trunk']) {
      assert.ok(airborne.getObjectByName(name)!.matrix.equals(craft.getObjectByName(name)!.matrix))
      assert.ok(new Box3().setFromObject(airborne.getObjectByName(name)!, true).min.y > 68)
    }
    assert.ok(opened.getObjectByName('inert-upper')!.matrixWorld.equals(stage.matrixWorld))
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, base.getObjectByName('merlin-1d')!)
    assertFramed('coupling', true, stage.getObjectByName('trunk-adapter')!)
    return
  }
  if (spec.id === 'starship-flight-10') {
    const rack = scene.getObjectByName('test-payloads')!
    const door = scene.getObjectByName('sliding-payload-door')!
    const raised = opened.getObjectByName('sliding-payload-door')!
    assert.ok(raised.position.y - door.position.y > 1)
    assert.equal(rack.children.length, 8)
    assert.equal(scene.getObjectByName('roller-tracks')!.userData.rollerCount, 24)
    assert.equal(scene.getObjectByName('raptor-ship')!.children.length, 3)
    assert.equal(scene.getObjectByName('rvac-ship')!.children.length, 3)
    assert.equal(record.hullTiles, 15855)
    assert.ok(Math.abs(bounds.min.y) < .0001)
    // Count the exposed hexagonal pads in the actual exported geometry.
    let hull = 0, flap = 0
    scene.traverse(o => {
      if (!(o instanceof Mesh) || o.material.name !== 'silica-felt') return
      const count = (o.geometry.index?.count ?? o.geometry.attributes.position.count) / 12
      if (o.parent?.name.startsWith('flap-skin')) flap += count
      else hull += count
    })
    assert.deepEqual([hull, flap], [69, 20])
    // Test the centre and both radiused ends just above the ejected payload.
    for (const x of [-3.679, -2.333, 0, 2.333, 3.679]) {
      const ray = new Raycaster(new Vector3(x, 34.835, -8), new Vector3(0, 0, 1))
      assert.equal(ray.intersectObject(scene)[0].object.parent, door)
      assert.ok(ray.intersectObject(opened)[0].point.z > -1.7)
    }
    for (let i = 1; i <= 8; i++) {
      const name = 'flight-article-' + i
      const panel = rack.getObjectByName(name)!
      const after = opened.getObjectByName(name)!
      let holes = 0
      panel.traverse(o => { holes += o.userData.apertureCount ?? 0 })
      assert.equal(holes, 160)
      if (i === 1) assert.ok(after.position.z < -4.9)
      else assert.ok(after.matrix.equals(panel.matrix))
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, scene.getObjectByName('rvac-ship')!, scene.getObjectByName('raptor-ship')!)
    return
  }
  if (spec.id === 'super-heavy-b3') {
    assert.equal(control, null)
    const engineArray = scene.getObjectByName('raptor-booster')!
    assert.equal(engineArray.children.length, 3)
    const sectors = scene.getObjectByName('skirt-sectors')!
    assert.equal(sectors.children.length, 20)
    const lift = new Raycaster()
    for (const sector of sectors.children) {
      for (const direction of [-1, 1]) {
        const normal = new Vector3(Math.sin(direction * Math.PI/40), 0, Math.cos(Math.PI/40))
        const eye = sector.localToWorld(normal.clone().multiplyScalar(5).setY(3.617))
        lift.set(eye, normal.negate().transformDirection(sector.matrixWorld))
        lift.far = .6
        assert.equal(lift.intersectObject(sector).length, 0)
        lift.ray.origin.y += .21
        assert.ok(lift.intersectObject(sector).length)
      }
    }
    const dispose = instanceRigidParts(opened)
    for (const count of [20, 16, 12, 3]) {
      assert.ok(opened.children.some(o => o instanceof InstancedMesh && o.count === count))
    }
    dispose()
    assert.equal(scene.getObjectByName('bare-mounts')!.userData.unoccupied, 26)
    const crown = scene.getObjectByName('b3-crown')!
    assert.equal(crown.userData.openings, 4)
    for (let i = 0; i < 4; i++) {
      const a = Math.floor(i / 2) * Math.PI - .209 - i % 2 * Math.PI / 3
      const eye = new Vector3(Math.sin(a) * 6, 67.844, Math.cos(a) * 6)
      const hit = new Raycaster(eye, new Vector3(-Math.sin(a), 0, -Math.cos(a)), 0, 3)
      assert.equal(hit.intersectObject(crown).length, 0)
      hit.ray.origin.y += .69
      assert.ok(hit.intersectObject(crown).length)
    }
    assert.ok(!scene.getObjectByName('hotstage') && !scene.getObjectByName('ship'))
    assertFramed('full', false, scene)
    assertFramed('engines', false, engineArray)
    return
  }
  if (spec.id === 'starship-sn4') {
    assert.equal(control, null)
    assert.equal(scene.getObjectByName('sn4-raptor')!.children.length, 1)
    assert.equal(record.hullTiles, 21)
    const nozzle = scene.getObjectByName('sn4-raptor')!.children[0]
    assert.ok(Math.abs(Math.hypot(nozzle.position.x, nozzle.position.z) - .92) < .01)
    assert.equal(scene.getObjectByName('early-skirt')!.children.length, 6)
    assert.equal(scene.getObjectByName('bottle-racks')!.userData.vessels, 9)
    assert.ok(scene.getObjectByName('service-blocks'))
    assert.ok(!scene.getObjectByName('mass-simulator'))
    assertFramed('full', false, scene)
    assertFramed('engines', false, scene.getObjectByName('prototype-bay')!, scene.getObjectByName('early-skirt')!)
    return
  }
  if (spec.id === 'starship-sn3') {
    assert.equal(control, null)
    assert.equal(scene.getObjectByName('early-skirt')!.children.length, 6)
    assert.equal(scene.getObjectByName('bare-test-hub')!.userData.unoccupied, 3)
    assert.equal(scene.getObjectByName('forward-bank')!.userData.vessels, 3)
    assert.ok(!scene.getObjectByName('service-blocks'))
    assert.ok(!scene.getObjectByName('raptor-ship') && !scene.getObjectByName('sea-level-nozzle'))
    assert.ok(!scene.getObjectByName('mass-simulator') && !record.hullTiles)
    assertFramed('full', false, scene)
    assertFramed('engines', false, scene.getObjectByName('prototype-bay')!)
    return
  }
  if (spec.id === 'starship-sn1') {
    assert.equal(control, null)
    assert.equal(scene.getObjectByName('sn1-barrel')!.userData.courses, 14)
    assert.equal(scene.getObjectByName('skirt-access')!.userData.apertures, 4)
    assert.equal(scene.getObjectByName('sn1-bottles')!.children.length, 3)
    assert.ok(!scene.getObjectByName('raptor-ship') && !scene.getObjectByName('early-skirt'))
    assert.ok(!scene.getObjectByName('mass-simulator') && !record.hullTiles)
    assertFramed('full', false, scene)
    assertFramed('engines', false, scene.getObjectByName('prototype-bay')!)
    return
  }
  if (spec.id === 'starship-sn2') {
    assert.equal(control?.view, 'engines')
    const tank = scene.getObjectByName('sn2-tank')!
    assert.ok(scene.getObjectByName('test-stand')!.visible)
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.equal(opened.getObjectByName('sn2-tank')!.visible, true)
    assert.equal(scene.getObjectByName('sn2-spots')!.children.length, 24)
    assert.equal(scene.getObjectByName('sn2-vent')!.userData.actuators, 1)
    assert.ok(!scene.getObjectByName('raptor-ship') && !record.hullTiles)
    assertFramed('full', false, scene)
    assertFramed('full', true, tank)
    assertFramed('engines', true, tank.getObjectByName('thrust-boss')!)
    return
  }
  if (spec.id === 'starship-sn7') {
    assert.equal(control?.view, 'full')
    for (const part of ['test-stand', 'proof-equipment', 'sn7-ice']) {
      assert.ok(scene.getObjectByName(part)!.visible)
      assert.equal(opened.getObjectByName(part)!.visible, false)
    }
    const tank = opened.getObjectByName('sn7-tank')!
    assert.ok(tank.visible)
    assert.equal(tank.getObjectByName('skirt-fins')!.children.length, 60)
    assert.equal(scene.getObjectByName('sn7-ties')!.children.length, 10)
    assert.ok(!scene.getObjectByName('raptor-ship') && !record.hullTiles)
    assertFramed('full', false, scene)
    assertFramed('full', true, tank)
    assertFramed('engines', true, tank.getObjectByName('sn7-underbelly')!)
    return
  }
  if (spec.id === 'starship-sn7-1') {
    assert.equal(control?.view, 'engines')
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.equal(scene.getObjectByName('sn71-spots')!.children.length, 24)
    assert.equal(scene.getObjectByName('twin-valves')!.userData.actuators, 2)
    assert.equal(scene.getObjectByName('sn71-shoes')!.children.length, 6)
    assert.ok(!scene.getObjectByName('raptor-ship') && !record.hullTiles)
    assertFramed('full', false, scene)
    assertFramed('full', true, opened.getObjectByName('sn71-tank')!)
    assertFramed('engines', true, opened.getObjectByName('sn71-base')!)
    return
  }
  if (spec.id === 'starship-sn7-2') {
    assert.equal(control?.view, 'full')
    assert.equal(scene.getObjectByName('sn72-flutes')!.children.length, 240)
    assert.equal(scene.getObjectByName('sn72-radials')!.children.length, 24)
    const lower = scene.getObjectByName('sn72-lower')!
    const floor = new Box3().setFromObject(lower)
    const lid = new Box3().setFromObject(scene.getObjectByName('sn72-upper')!)
    const raised = new Box3().setFromObject(opened.getObjectByName('sn72-upper')!)
    assert.ok(Math.abs(lid.min.y - floor.max.y) < .022)
    assert.ok(Math.abs(raised.min.y - lid.min.y - spec.lidRise) < .001)
    assert.ok(floor.equals(new Box3().setFromObject(opened.getObjectByName('sn72-lower')!)))
    // A ray through the opening should reach the far side. Its two neighbours hit the rim.
    const a = -.629
    const direction = new Vector3(-Math.sin(a), 0, -Math.cos(a))
    for (const offset of [0, -.398, .398]) {
      const start = direction.clone().multiplyScalar(-5.5).setY(6.895 + offset)
      const hit = new Raycaster(start, direction).intersectObject(scene)[0]
      assert.ok(hit && (offset ? hit.distance < 1.04 : hit.distance > 9.8))
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, lower.getObjectByName('sn72-cone')!)
    return
  }
  if (spec.id === 'starship-test-tank-1') {
    assert.equal(control?.view, 'full')
    const crown = new Box3().setFromObject(scene.getObjectByName('jan-upper')!)
    const base = new Box3().setFromObject(scene.getObjectByName('jan-lower')!)
    const hoisted = new Box3().setFromObject(opened.getObjectByName('jan-upper')!)
    assert.ok(Math.abs(crown.min.y - base.max.y) < .052)
    assert.ok(Math.abs(hoisted.min.y - crown.min.y - spec.lidRise) < .001)
    assert.equal(scene.getObjectByName('jan-lugs')!.children.length, 6)
    assert.equal(scene.getObjectByName('jan-ports')!.children.length, 8)
    assert.equal(scene.getObjectByName('jan-flats')!.children.length, 60)
    assert.ok(scene.getObjectByName('jan-chains')!.children.length > 100)
    for (const hole of scene.getObjectByName('jan-ports')!.children) {
      const axis = new Vector3(0, 0, 1).transformDirection(hole.matrixWorld)
      const eye = axis.clone().multiplyScalar(5.3).setY(5.183)
      const hit = new Raycaster(eye, axis.negate()).intersectObject(scene)[0]
      assert.ok(hit && hit.distance > .755)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, scene.getObjectByName('jan-belly')!)
    return
  }
  if (spec.id === 'starship-test-tank-2') {
    assert.equal(control?.view, 'full')
    for (const name of ['test-stand', 'jan-ice', 'proof-equipment']) {
      assert.ok(scene.getObjectByName(name)!.visible)
      assert.equal(opened.getObjectByName(name)!.visible, false)
    }
    const tank = opened.getObjectByName('jan-second')!
    assert.ok(tank.visible)
    assert.equal(tank.getObjectByName('jan-ports')!.children.length, 8)
    assert.equal(tank.getObjectByName('jan-flats')!.children.length, 60)
    const rig = scene.getObjectByName('yellow-guys')!
    assert.equal(rig.children.length, 4)
    for (const anchor of rig.children) {
      const span = new Box3().setFromObject(anchor, true)
      assert.ok(span.min.y < .012 && span.max.y > 7.61)
    }
    assert.ok(!record.hullTiles && !tank.getObjectByName('raptor-ship'))
    assertFramed('full', false, scene)
    assertFramed('full', true, tank)
    assertFramed('engines', true, tank.getObjectByName('second-base')!)
    return
  }
  if (spec.id === 'starship-mk2') {
    assert.equal(control?.view, 'full')
    assert.equal(scene.getObjectByName('cocoa-stands')!.visible, true)
    assert.equal(opened.getObjectByName('cocoa-stands')!.visible, false)
    const labels = ['cocoa-barrel', 'cocoa-shoulder', 'cocoa-nose']
    const low = labels.map(name => new Box3().setFromObject(scene.getObjectByName(name)!, true))
    assert.ok(low[1].max.x < low[0].min.x && low[2].min.x > low[0].max.x)
    const parts = labels.map(name => opened.getObjectByName(name)!)
    const high = parts.map(group => new Box3().setFromObject(group, true))
    assert.ok(Math.abs(high[0].min.y) < .02)
    for (const i of [1, 2]) {
      assert.equal(parts[i].position.x, 0)
      assert.ok(high[i].min.y - high[i-1].max.y > 1.79)
    }
    for (const [a, z] of [[-.174 - .31/4.5, 22.8625], [-.174 + .31/4.5, 22.8625], [.231, 10.0595]]) {
      const axis = new Vector3(Math.sin(a), 0, Math.cos(a))
      const eye = axis.clone().multiplyScalar(5.28).setY(z)
      const hit = new Raycaster(eye, axis.negate()).intersectObject(parts[0])[0]
      assert.ok(hit && hit.distance > 7, 'Three genuine openings through the outer skin')
    }
    for (const [name, count, x, y, a, h] of [
      ['cocoa-cover', 32, .599, .528, -.174, 22.8625],
      ['cocoa-opening', 28, .537, .403, .231, 10.0595],
    ] as const) {
      const rim = parts[0].getObjectByName(name)!
      for (let i = 0; i < count; i++) {
        const angle = 2 * Math.PI * (i + .5) / count
        const az = a + x * Math.cos(angle) / 4.5
        const axis = new Vector3(Math.sin(az), 0, Math.cos(az))
        const eye = axis.clone().multiplyScalar(5.28).setY(h + y * Math.sin(angle))
        assert.equal(new Raycaster(eye, axis.negate(), 0, 1.3).intersectObject(rim).length, 0)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, ...parts)
    return
  }
  if (spec.id === 'super-heavy-bn1') {
    assert.equal(control?.view, 'full')
    const lower = scene.getObjectByName('bn1-aft')!
    const upper = scene.getObjectByName('bn1-forward')!
    const lifted = opened.getObjectByName('bn1-forward')!
    assert.equal(upper.userData.courses + lower.userData.courses, 36)
    assert.ok(Math.abs(lifted.position.y - upper.position.y - spec.lidRise) < .001)
    assert.equal(scene.getObjectByName('bn1-strakes')!.children.length, 24)
    assert.ok(!scene.getObjectByName('raptor-booster'))
    const band = new Box3().setFromObject(lower.getObjectByName('bn1-aft-skin')!, true)
    const cap = new Box3().setFromObject(upper, true)
    assert.ok(Math.abs(band.max.y - cap.min.y) < .08)
    const axis = new Vector3(Math.sin(.062), 0, Math.cos(.062))
    const eye = axis.clone().multiplyScalar(5.4).setY(6.4015)
    const hit = new Raycaster(eye, axis.negate()).intersectObject(lower)[0]
    assert.ok(hit && hit.distance > 6)
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, scene.getObjectByName('bn1-thrust-ring')!)
    return
  }
  if (spec.id === 'super-heavy-bn2-1') {
    assert.equal(control?.view, 'full')
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.equal(opened.getObjectByName(spec.serviceCover)!.visible, false)
    assert.equal(scene.getObjectByName(spec.serviceCover)!.visible, true)
    assert.equal(scene.getObjectByName('bn21-ribs')!.children.length, 100)
    assert.equal(scene.getObjectByName('fixture-jacks')!.children.length, 9)
    assert.equal(scene.getObjectByName('fixture-bays')!.children.length, 6)
    const tank = opened.getObjectByName('bn21-shell')!
    const face = tank.getObjectByName('bn21-plate')!
    const axis = new Vector3(Math.sin(-Math.PI/3), 0, Math.cos(-Math.PI/3))
    const eye = axis.clone().multiplyScalar(5.55).setY(12.466)
    const ray = new Raycaster(eye, axis.negate())
    assert.ok(ray.intersectObject(scene.getObjectByName(spec.serviceCover)!)[0].distance < 1.2)
    assert.equal(ray.intersectObject(tank).filter(x => x.distance < 4).length, 0)
    const fromBelow = (a: number, r: number) => new Raycaster(
      new Vector3(r * Math.sin(a), 6.14, r * Math.cos(a)), new Vector3(0, 1, 0), 0, 2.35,
    ).intersectObject(face)
    for (let i = 0; i < 8; i++) {
      const a = i * Math.PI / 4
      assert.equal(fromBelow(a, 1.65).length, 0)
      assert.equal(fromBelow(a - .1745, 1.021).length, 0)
      assert.equal(fromBelow(a - .1745, .665).length === 0, i === 3)
      assert.ok(fromBelow(a, 1.38).length > 0)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, tank)
    assertFramed('coupling', true, face)
    return
  }
  if (spec.id === 'super-heavy-b2-1') {
    assert.equal(control?.view, 'engines')
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.ok(Math.abs(bounds.min.y) < .001)
    assert.equal(scene.getObjectByName('b21-cylinders')!.children.length, 20)
    assert.equal(scene.getObjectByName('b21-racks')!.children.length, 10)
    assert.equal(scene.getObjectByName('b21-flutes')!.children.length, 96)
    assert.equal(scene.getObjectByName('b21-anchors')!.children.length, 4)
    const barrel = opened.getObjectByName('b21-barrel')!
    const seats = barrel.getObjectByName('b21-seats')!
    assert.equal(seats.children.length, 3)
    for (const seat of seats.children) {
      const up = new Vector3(0, 1, 0).transformDirection(seat.matrixWorld)
      assert.ok(up.y > .77 && up.y < .92)
      for (let n = 0; n < 12; n++) {
        const hit = (a: number) => new Raycaster(seat.localToWorld(
          new Vector3(.469 * Math.sin(a), -.621, .469 * Math.cos(a)),
        ), up).intersectObject(seat)
        assert.equal(hit(n * Math.PI / 6).length, 0)
        assert.ok(hit((n + .5) * Math.PI / 6).length > 0)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, barrel)
    assertFramed('engines', true, barrel.getObjectByName('b21-underbody')!)
    assertFramed('coupling', true, seats.children[0])
    return
  }
  if (spec.id === 'super-heavy-b7-1') {
    assert.equal(control?.view, 'full')
    const stand = scene.getObjectByName('test-stand')!
    assert.equal(stand.visible, true)
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    for (const view of ['tiles', 'ring', 'engines', 'coupling'] as const) {
      assert.equal(inspectionPoseForView(spec.id, view), true)
    }
    for (const view of ['legs', 'fins', 'upper'] as const) {
      assert.equal(inspectionPoseForView(spec.id, view), false)
    }
    assert.equal(inspectionPoseForView(spec.id, 'full'), undefined)
    assert.equal(stand.getObjectByName('b71-suspensions')!.children.length, 20)
    assert.equal(stand.getObjectByName('b71-walkways')!.children.length, 20)
    assert.equal(stand.getObjectByName('b21-cylinders')!.children.length, 20)
    const barrel = opened.getObjectByName('b71-article')!
    assert.equal(barrel.getObjectByName('b71-top-ribs')!.children.length, 96)
    assert.equal(barrel.getObjectByName('b71-low-ribs')!.children.length, 100)
    const disk = barrel.getObjectByName('b71-face')!
    const holes = [disk.getObjectByName('b71-inner')!, disk.getObjectByName('b71-perimeter')!]
    assert.deepEqual(holes.map(group => group.children.length), [3, 10])
    const cap = stand.getObjectByName('b71-cap')!
    const lower = new Box3().setFromObject(cap, true).min.y
    assert.ok(Math.abs(lower - 15.059) < .04)
    for (const group of holes) for (const seat of group.children) {
      const hole = seat.localToWorld(new Vector3(0, -1, .084))
      const hits = new Raycaster(hole, new Vector3(0, 1, 0)).intersectObject(barrel)
      assert.ok(hits[0].distance > .966 && hits[0].distance < 1.28)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, barrel)
    assertFramed('engines', true, barrel.getObjectByName('b71-rear')!)
    assertFramed('coupling', true, disk)
    return
  }
  if (spec.id === 'starship-edome') {
    assert.equal(control?.view, 'engines')
    assert.equal(inspectionPoseForView(spec.id, 'engines'), true)
    assert.equal(inspectionPoseForView(spec.id, 'legs'), false)
    assert.equal(inspectionPoseForView(spec.id, 'fins'), false)
    const stand = scene.getObjectByName('test-stand')!
    assert.equal(stand.visible, true)
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.equal(stand.getObjectByName('edome-posts')!.children.length, 8)
    assert.equal(stand.getObjectByName('edome-trusses')!.children.length, 8)
    const tank = opened.getObjectByName('edome-tank')!
    assert.equal(tank.getObjectByName('edome-stringers')!.children.length, 100)
    const cover = new Box3().setFromObject(tank.getObjectByName('edome-cover')!, true).getCenter(new Vector3())
    assert.ok(cover.x < -3 && cover.z < -1.9, 'The cover sits across the tank from the outrigger')
    for (const name of ['edome-lower', 'edome-upper']) {
      assert.equal(tank.getObjectByName(name + '-panels')!.children.length, 16)
      const d = name === 'edome-lower' ? 1 : -1
      const y = d === 1 ? 4 : 15
      const hit = (x: number) => new Raycaster(new Vector3(x, y, 0), new Vector3(0, d, 0)).intersectObject(tank)[0].distance
      assert.ok(hit(0) > hit(.11) + .42, 'The pipe mouth must have an open bore')
      assert.ok(hit(1) + .75 < hit(3.8), 'Each dome should be convex')
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, tank)
    assertFramed('engines', true, tank.getObjectByName('edome-lower')!)
    assertFramed('coupling', true, tank.getObjectByName('edome-lower-pipe')!)
    return
  }
  if (spec.id === 'starship-edome-2') {
    assert.equal(control?.view, 'full')
    const aft = scene.getObjectByName('tt14-aft')!
    const upper = scene.getObjectByName('tt14-forward')!
    const lifted = opened.getObjectByName('tt14-forward')!
    assert.equal(aft.getObjectByName('tt14-stringers')!.children.length, 100)
    assert.equal(aft.getObjectByName('tt14-low-rails')!.children.length, 24)
    assert.equal(upper.getObjectByName('tt14-high-rails')!.children.length, 24)
    const top = new Box3().setFromObject(aft, true).max.y
    assert.ok(Math.abs(top - new Box3().setFromObject(upper, true).min.y) < .04)
    assert.ok(Math.abs(lifted.position.y - upper.position.y - spec.lidRise) < .001)
    assert.equal(top, new Box3().setFromObject(opened.getObjectByName('tt14-aft')!, true).max.y)
    // Patches around the six cutouts should reflect as part of the cylinder.
    let sheets = 0
    for (const key of ['tt14-low-stock', 'tt14-upper-stock']) scene.getObjectByName(key)!.traverse(mesh => {
      if (!(mesh instanceof Mesh) || !/^tt14-(bright|cold|finish|inner)$/.test(mesh.material.name)) return
      sheets++
      const side = mesh.material.name === 'tt14-inner' ? -1 : 1
      const { position, normal } = mesh.geometry.attributes
      for (let i = 0; i < position.count; i++) {
        const x = position.getX(i), z = position.getZ(i)
        const dot = side * (x * normal.getX(i) + z * normal.getZ(i)) / Math.hypot(x, z)
        assert.ok(dot > .99999, 'Avoid a faceted highlight across the curved port surround')
      }
    })
    assert.equal(sheets, 7)
    // Each opening is cut through the inner and outer sheet, including the four tapered slots.
    for (const [angle, y, side] of [[0, 4.57, .532], [-90, 6.4, .115],
      ...[45, 135, 225, 315].map(a => [a, 8.535, .124])]) {
      const a = angle * Math.PI/180
      const direction = new Vector3(-Math.sin(a), 0, -Math.cos(a))
      const depth = (dx: number) => {
        const origin = direction.clone().multiplyScalar(-5.1).setY(y)
        origin.x += dx * Math.cos(a)
        origin.z -= dx * Math.sin(a)
        return new Raycaster(origin, direction).intersectObject(scene)[0]?.distance ?? Infinity
      }
      const shell = 5.1 - Math.sqrt(4.5 ** 2 - side ** 2)
      assert.ok(depth(0) > .75, 'Check the clear throat at ' + angle)
      for (const x of [-side, side]) assert.ok(Math.abs(depth(x) - shell) < .009)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, aft.getObjectByName('tt14-bottom')!)
    return
  }
  if (spec.id === 'super-heavy-b6-1') {
    assert.equal(control?.view, 'full')
    const base = scene.getObjectByName('b61-common')!
    const forward = scene.getObjectByName('b61-forward')!
    const lifted = opened.getObjectByName('b61-forward')!
    assert.equal(base.getObjectByName('b61-bottom-ribs')!.children.length, 102)
    assert.equal(forward.getObjectByName('b61-upper-ribs')!.children.length, 90)
    assert.equal(forward.getObjectByName('b61-port-rings')!.children.length, 4)
    assert.ok(Math.abs(lifted.position.y - forward.position.y - spec.lidRise) < .001)
    assert.ok(new Box3().setFromObject(lifted, true).min.y > new Box3().setFromObject(base, true).max.y + 2.53)
    assert.deepEqual(new Box3().setFromObject(base, true), new Box3().setFromObject(opened.getObjectByName('b61-common')!, true))
    // Four opposed holes clear the forward barrel. The lower opening faces the wall across the cavity.
    for (const [yaw, height, r] of [[-60, 11.782, .52], [0, 11.782, .52], [120, 11.782, .52], [180, 11.782, .52], [12.8, 6.377, .341]]) {
      const a = yaw * Math.PI / 180
      const direction = new Vector3(-Math.sin(a), 0, -Math.cos(a))
      for (const offset of [-r - .064, 0, r + .064]) {
        const origin = direction.clone().multiplyScalar(-5.5).setY(height + offset)
        const hit = new Raycaster(origin, direction).intersectObject(scene)[0]
        if (offset) assert.ok(hit && hit.distance < 1.04)
        else assert.ok(!hit || hit.distance > 9.85)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', true, base.getObjectByName('b61-lower-head')!)
    return
  }
  if (spec.id === 'starship-s24-1') {
    assert.equal(control?.view, 'full')
    const stand = scene.getObjectByName('test-stand')!
    assert.equal(stand.visible, true)
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.equal(stand.getObjectByName('s241-bridles')!.children.length, 20)
    assert.equal(stand.getObjectByName('s241-rails')!.children.length, 20)
    assert.equal(stand.getObjectByName('b21-cylinders')!.children.length, 20)
    const adapter = new Box3().setFromObject(stand.getObjectByName('s241-adapter')!, true)
    assert.ok(Math.abs(adapter.max.y - 5.775) < .001)
    const body = opened.getObjectByName('s241-skirt')!
    assert.equal(body.getObjectByName('skirt-stringers')!.children.length, 96)
    assert.equal(body.getObjectByName('skirt-hinges')!.children.length, 2)
    const limits = new Box3().setFromObject(body, true)
    assert.ok(Math.abs(limits.min.y - 5.775) < .001)
    assert.ok(Math.abs(limits.max.y - 13.091) < .001)
    assert.deepEqual(limits, new Box3().setFromObject(scene.getObjectByName('s241-skirt')!, true))
    // Both the detached skirt and the stand have an open axial passage.
    for (const position of [new Vector3(0, -1, 0), new Vector3(-2.75, -1, 0), new Vector3(1.5, -1, 2.3)]) {
      assert.equal(new Raycaster(position, new Vector3(0, 1, 0)).intersectObject(scene).length, 0)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, body)
    assertFramed('coupling', true, body)
    assertFramed('ring', true, body.getObjectByName('skirt-disconnect')!)
    return
  }
  if (spec.id === 'starship-s26-1') {
    assert.equal(control?.view, 'full')
    const oldSkirt = scene.getObjectByName('tt13-skirt')!
    const skirt = opened.getObjectByName('tt13-skirt')!
    const body = scene.getObjectByName('tt13-tank')!
    const lifted = opened.getObjectByName('tt13-tank')!
    const base = new Box3().setFromObject(skirt, true)
    const upper = new Box3().setFromObject(lifted, true)
    assert.deepEqual(base, new Box3().setFromObject(oldSkirt, true))
    assert.ok(Math.abs(base.max.y - 2.865) < .002)
    assert.ok(Math.abs(upper.min.y - base.max.y - spec.lidRise) < .008)
    assert.equal(body.getObjectByName('tt13-upper-stringers')!.children.length, 96)
    assert.equal(skirt.getObjectByName('skirt-stringers')!.children.length, 96)
    assert.equal(body.getObjectByName('skirt-disconnect')!.children.filter(child => child.name.startsWith('skirt-socket-')).length, 6)
    // Check for uninterrupted sightlines through the shell and past the inner ribs.
    for (const [yaw, h] of [[-18.75, 5.061], [0, 5.279], [71.25, 4.742]]) {
      const a = yaw * Math.PI / 180
      const direction = new Vector3(-Math.sin(a), 0, -Math.cos(a))
      const across = new Vector3(Math.cos(a), 0, -Math.sin(a))
      for (let i = 0; i < 12; i++) {
        const t = i * Math.PI / 6
        const origin = direction.clone().multiplyScalar(-5.5).setY(h + .06 * Math.sin(t))
        origin.addScaledVector(across, .055 * Math.cos(t))
        const hit = new Raycaster(origin, direction).intersectObject(body)[0]
        assert.ok(!hit || hit.distance > 1.58, 'Rib obstructs a side port')
      }
      for (const offset of [-.121, 0, .121]) {
        const p = direction.clone().multiplyScalar(-5.5).setY(h + offset)
        const hit = new Raycaster(p, direction).intersectObject(body)[0]
        if (offset) assert.ok(hit && hit.distance < 1.06)
        else assert.ok(!hit || hit.distance > 1.58)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('coupling', true, skirt)
    assertFramed('mounts', true, lifted.getObjectByName('skirt-disconnect')!)
    assertFramed('engines', false, oldSkirt)
    return
  }
  if (spec.id === 'starship-s24-2') {
    assert.equal(control?.view, 'full')
    assert.equal(inspectionPoseForView(spec.id, 'coupling'), true)
    const aft = scene.getObjectByName('s242-aft')!
    const bay = scene.getObjectByName('s242-bay')!
    const cap = scene.getObjectByName('s242-cap')!
    const lifted = opened.getObjectByName('s242-bay')!
    const top = opened.getObjectByName('s242-cap')!
    assert.deepEqual(aft.position, opened.getObjectByName('s242-aft')!.position)
    assert.ok(Math.abs(top.position.y - cap.position.y - spec.lidRise) < .001)
    assert.ok(Math.abs(lifted.position.y - bay.position.y - spec.lidRise / 2) < .001)
    assert.equal(cap.getObjectByName('s242-sockets')!.children.length, 24)
    assert.equal(cap.getObjectByName('s242-lugs')!.children.length, 4)
    assert.equal(bay.getObjectByName('s242-rollers')!.children.length, 24)
    // Probe the rolled steel, lip, internal stringers and rack, avoiding the two temporary stays.
    for (let yaw = -56; yaw <= 56; yaw += 4) {
      if (Math.abs(yaw) === 24) continue
      const a = yaw * Math.PI / 180
      const direction = new Vector3(-Math.sin(a), 0, -Math.cos(a))
      for (const offset of [-.49, -.268, 0, .268, .49]) {
        const p = direction.clone().multiplyScalar(-5.5).setY(4.72 + offset)
        const hit = new Raycaster(p, direction).intersectObject(bay)[0]
        if (Math.abs(yaw) > 54 || Math.abs(offset) > .42) assert.ok(hit && hit.distance < 1.04)
        else assert.ok(!hit || hit.distance > 1.16, `Blocked at ${yaw} / ${offset}`)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('tiles', true, lifted.getObjectByName('s242-stays')!)
    assertFramed('upper', true, top)
    assertFramed('engines', false, aft)
    return
  }
  if (spec.id === 'starship-hot-stage-test') {
    assert.equal(control?.view, 'full')
    const ring = scene.getObjectByName('hsr-ring')!
    assert.equal(ring.getObjectByName('hsr-cells')!.children.length, 84)
    const base = scene.getObjectByName('hsr-dome')!
    const upper = opened.getObjectByName('hsr-skirt')!
    assert.equal(base.getObjectByName('hsr-bearings')!.children.length, 4)
    assert.equal(upper.getObjectByName('hsr-outer')!.children.length, 96)
    assert.deepEqual(base.position, opened.getObjectByName('hsr-dome')!.position)
    assert.ok(Math.abs(opened.getObjectByName('hsr-ring')!.position.y - ring.position.y - spec.lidRise / 2) < .001)
    assert.ok(Math.abs(upper.position.y - spec.lidRise) < .001)
    // The last opening at each wide support is chamfered, but must remain open.
    for (let i = 0; i < 96; i++) {
      const a = i * Math.PI / 48
      const direction = new Vector3(-Math.sin(a), 0, -Math.cos(a))
      const k = Math.min(i % 32, 32 - i % 32)
      for (const z of [5.942, 6.429, 6.911]) {
        const eye = direction.clone().multiplyScalar(-5.244).setY(z)
        const hit = new Raycaster(eye, direction).intersectObject(ring)[0]
        if (k < 2 || k === 16 || z === 6.429) assert.ok(hit && hit.distance < 1.2, `Broken rib at ${i} / ${z}`)
        else assert.ok(!hit || hit.distance > 3, `Obstructed vent at ${i} / ${z}`)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('upper', true, upper)
    assertFramed('engines', false, base)
    return
  }
  if (spec.id === 'super-heavy-b14-1') {
    assert.equal(control?.view, 'full')
    const barrel = scene.getObjectByName('b141-barrel')!
    const head = scene.getObjectByName('b141-head')!
    const feet = scene.getObjectByName('b141-lower')!
    const lifted = opened.getObjectByName('b141-head')!
    assert.equal(head.getObjectByName('b141-catch-pins')!.children.length, 2)
    assert.equal(head.getObjectByName('b141-grid-bearings')!.children.length, 4)
    assert.equal(barrel.getObjectByName('b141-stringers')!.children.length, 74)
    assert.equal(feet.getObjectByName('b141-shoes')!.children.length, 20)
    assert.deepEqual(feet.position, opened.getObjectByName('b141-lower')!.position)
    assert.ok(Math.abs(lifted.position.y - head.position.y - spec.lidRise) < .001)
    assert.ok(Math.abs(opened.getObjectByName('b141-barrel')!.position.y - barrel.position.y - spec.lidRise / 2) < .001)
    for (const deg of [-150, -30, 30, 150]) {
      const a = deg * Math.PI / 180
      const across = new Vector3(Math.cos(a), 0, -Math.sin(a))
      const ray = new Vector3(-Math.sin(a), 0, -Math.cos(a))
      for (const d of [-.694, -.357, -.121, 0, .121, .357, .694]) {
        const eye = ray.clone().multiplyScalar(-5.2).addScaledVector(across, d).setY(19.058)
        const hit = new Raycaster(eye, ray).intersectObject(head)[0]
        if (d === 0 || Math.abs(d) === .357) assert.ok(!hit || hit.distance > 2.7)
        else assert.ok(hit && hit.distance < .85)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('upper', true, lifted)
    assertFramed('mounts', true, lifted.getObjectByName('b141-pin-1')!)
    return
  }
  if (spec.id === 'starship-tt16') {
    assert.equal(control?.view, 'full')
    assert.equal(inspectionPoseForView(spec.id, 'fins'), false)
    assert.equal(inspectionPoseForView(spec.id, 'upper'), true)
    const rig = scene.getObjectByName('test-stand')!
    const tank = scene.getObjectByName('tt16-tank')!
    assert.ok(rig.visible)
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.equal(rig.getObjectByName('tt16-arms')!.children.length, 3)
    assert.equal(tank.getObjectByName('tt16-lugs')!.children.length, 3)
    assert.equal(tank.getObjectByName('tt16-upper-ribs')!.children.length, 96)
    const band = tank.getObjectByName('tt16-lower-ribs')!
    assert.equal(band.children.length, 240)
    const relieved = band.children.filter(rib => rib.scale.y < .9)
    assert.equal(relieved.length, 16)
    assert.equal(relieved.filter(rib => {
      const bounds = new Box3().setFromObject(rib, true)
      return bounds.min.y > 6.33 && bounds.max.y < 6.65
    }).length, 4)
    const hi = new Box3().setFromObject(tank, true).max.y
    assert.ok(Math.abs(hi - 16.752) < .003)
    for (let i = 0; i < 24; i++) {
      const a = i * Math.PI / 12
      for (const r of [.78, 1.26]) {
        const p = new Vector3(.389 * r * Math.cos(a), 8.277 + .304 * r * Math.sin(a), 5.5)
        const hit = new Raycaster(p, new Vector3(0, 0, -1)).intersectObject(tank)[0]
        if (r < 1) assert.ok(!hit || hit.distance > 2, 'Side port blocked by a skin or strap')
        else assert.ok(hit && hit.distance < 1.079)
      }
    }
    // A grazing line through the lower edge must end inside the tank.
    const eye = new Vector3(-.98, 8.433, 7.27)
    for (const y of [8.04, 8.10, 8.152, 8.22, 8.29]) {
      const dir = new Vector3(0, y, 4.5).sub(eye).normalize()
      const hit = new Raycaster(eye, dir).intersectObject(tank)[0]
      assert.ok(hit?.object instanceof Mesh && hit.object.material.name === 'tt16-enclosed')
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, tank)
    assertFramed('fins', false, rig)
    assertFramed('upper', true, tank.getObjectByName('tt16-forward')!)
    assertFramed('mounts', false, tank.getObjectByName('tt16-port-surround')!)
    return
  }
  if (spec.id === 'super-heavy-b18-1') {
    assert.equal(inspectionPoseForView(spec.id, 'fins'), false)
    assert.equal(inspectionPoseForView(spec.id, 'ring'), true)
    const braces = scene.getObjectByName('tt17-braces')!
    const lugs = scene.getObjectByName('tt17-lugs')!
    const shell = scene.getObjectByName('tt17-body')!
    assert.equal(braces.children.length, 5)
    assert.equal(lugs.children.length, 5)
    const sockets = shell.getObjectByName('tt17-inspection-sockets')!
    assert.equal(sockets.children.length, 40)
    assert.equal(sockets.children.filter(socket => new Box3().setFromObject(socket, true).min.y < 1.75).length, 4)
    assert.equal(shell.getObjectByName('tt17-shoes')!.children.length, 20)
    assert.equal(shell.getObjectByName('tt17-crown-ribs')!.children.length, 96)
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    for (const [a, y, w, h] of [[0, 5.294, .396, .314], [-Math.PI / 5, 8.918, .329, .302]]) {
      const normal = new Vector3(Math.sin(a), 0, Math.cos(a))
      for (const scale of [.806, 1.31]) {
        for (let j = 0; j < 18; j++) {
          const phi = j * Math.PI / 9
          const origin = normal.clone().multiplyScalar(5.6)
          origin.addScaledVector(new Vector3(Math.cos(a), 0, -Math.sin(a)), scale * w * Math.cos(phi))
          origin.y = y + scale * h * Math.sin(phi)
          const hit = new Raycaster(origin, normal.clone().negate()).intersectObject(shell)[0]
          if (scale < 1) assert.ok(!hit || hit.distance > 2.05)
          else assert.ok(hit && hit.distance < 1.224)
        }
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, shell)
    assertFramed('fins', false, braces.children[0])
    assertFramed('ring', true, lugs.children[0])
    assertFramed('upper', false, shell.getObjectByName('tt17-forward')!)
    return
  }
  if (spec.id === 'super-heavy-b18-3') {
    const top = scene.getObjectByName('b183-upper')!
    const bottom = scene.getObjectByName('b183-bottom')!
    const raised = opened.getObjectByName('b183-upper')!
    const rim = top.getObjectByName('b183-truss')!
    assert.equal(rim.getObjectByName('b183-pairs')!.children.length, 20)
    assert.equal(rim.getObjectByName('b183-web')!.children.length, 20)
    assert.equal(bottom.getObjectByName('b183-belt')!.children.length, 96)
    assert.ok(bottom.getObjectByName('b183-common'))
    assert.ok(Math.abs(new Box3().setFromObject(bottom, true).max.y - 9.291) < .001)
    assert.ok(new Box3().setFromObject(raised, true).min.y > 9.291 + spec.lidRise - .001)
    assert.ok(Math.abs(raised.position.y - top.position.y - spec.lidRise) < 1e-5)
    assert.deepEqual(new Box3().setFromObject(bottom, true),
      new Box3().setFromObject(opened.getObjectByName('b183-bottom')!, true))
    // Sample the open centre and both tubes of every V. Do not include
    // the dome behind the open frame when checking the line of sight.
    for (let i = 0; i < 20; i++) {
      for (const t of [-.079, 0, .079]) {
        const a = i * Math.PI / 10 + t
        const radial = new Vector3(Math.sin(a), 0, Math.cos(a))
        const origin = radial.clone().multiplyScalar(5.37).setY(19.82)
        const hits = new Raycaster(origin, radial.negate(), 0, 1.45).intersectObject(rim)
        assert.equal(hits.length > 0, t !== 0)
      }
    }
    for (let i = 0; i < 20; i++) {
      for (const radius of [.363, .629]) {
        const p = new Vector3(radius * Math.cos(i * Math.PI / 10), 14.778 + radius * Math.sin(i * Math.PI / 10), 5.5)
        const ray = new Raycaster(p, new Vector3(0, 0, -1))
        const hit = ray.intersectObject(top)[0]
        assert.ok(hit)
        if (radius < .5) assert.ok(hit.distance > 1.18 && hit.distance < 1.739)
        else assert.ok(hit.distance < 1.086)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('upper', false, rim)
    assertFramed('fins', false, rim.getObjectByName('b183-pairs-1')!)
    assertFramed('mounts', true, raised.getObjectByName('b183-fin-well')!)
    assertFramed('coupling', true, opened.getObjectByName('b183-common')!)
    return
  }
  if (spec.id === 'starship-s39-1') {
    assert.equal(control?.open, '查看裸罐')
    for (const view of ['upper', 'legs', 'fins'] as const) assert.equal(inspectionPoseForView(spec.id, view), false)
    for (const view of ['mounts', 'ring', 'tiles', 'engines'] as const) assert.equal(inspectionPoseForView(spec.id, view), true)
    assert.equal(inspectionPoseForView(spec.id, 'full'), undefined)
    for (const part of ['test-stand', 's391-frost', 'proof-equipment']) {
      assert.equal(scene.getObjectByName(part)!.visible, true)
      assert.equal(opened.getObjectByName(part)!.visible, false)
    }
    const tank = opened.getObjectByName('s391-tank')!
    assert.equal(tank.visible, true)
    for (const [name, count] of [['long-hats', 96], ['short-hats', 216], ['sill-webs', 160], ['links', 6]] as const) {
      assert.equal(tank.getObjectByName('s391-' + name)!.children.length, count)
    }
    assert.equal(scene.getObjectByName('s391-ties')!.children.length, 20)
    const forward = new Vector3(Math.sin(.933), 0, Math.cos(.933))
    const side = new Vector3(forward.z, 0, -forward.x)
    for (let j = 0; j < 24; j++) {
      const t = Math.PI * j / 12
      for (const r of [.256, .339]) {
        const origin = forward.clone().multiplyScalar(5.413).setY(8.484 + Math.sin(t) * r)
          .addScaledVector(side, Math.cos(t) * r)
        const ray = new Raycaster(origin, forward.clone().negate(), 0, 1.51)
        assert.equal(ray.intersectObject(tank).length > 0, r > .3)
        assert.ok(ray.intersectObject(scene.getObjectByName('s391-frost')!).length)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, tank)
    assertFramed('upper', false, scene.getObjectByName('s391-platform')!)
    assertFramed('mounts', true, tank.getObjectByName('s391-coaming')!)
    assertFramed('ring', true, tank.getObjectByName('s391-links-1')!)
    return
  }
  if (spec.id === 'starship-s43-1') {
    const upper = scene.getObjectByName('s431-upper')!
    const lower = scene.getObjectByName('s431-base')!
    const lifted = opened.getObjectByName('s431-upper')!
    assert.equal(lower.getObjectByName('s431-short-hats')!.children.length, 216)
    assert.equal(lower.getObjectByName('s431-foot-hats')!.children.length, 96)
    assert.equal(lower.getObjectByName('s431-rollers')!.children.length, 28)
    assert.equal(upper.getObjectByName('s431-nose-straps')!.children.length, 3)
    for (const side of ['left', 'right']) {
      const pin = upper.getObjectByName('s431-pin-' + side)!
      assert.equal(pin.children.find(part => part.children.length > 0)!.children.length, 22)
    }
    assert.ok(Math.abs(lifted.position.y - upper.position.y - spec.lidRise) < 1e-5)
    assert.deepEqual(new Box3().setFromObject(lower, true),
      new Box3().setFromObject(opened.getObjectByName('s431-base')!, true))
    assert.equal(inspectionPoseForView(spec.id, 'coupling'), true)
    // Probe both sides of the lips at the nose and at the lower barrel.
    for (const [y, depth, inside, outside] of [[18.086, 4.388, .19, .268], [8.273, 5.4, .26, .336]]) {
      for (let j = 0; j < 24; j++) {
        const t = Math.PI * j / 12
        for (const r of [inside, outside]) {
          const start = new Vector3(r * Math.cos(t), y + r * Math.sin(t), depth)
          const hits = new Raycaster(start, new Vector3(0, 0, -1), 0, 1.62).intersectObject(upper)
          assert.equal(hits.length > 0, r === outside)
        }
      }
    }
    for (let j = 0; j < 32; j++) {
      const a = (j / 31 - .5) * 1.74
      for (const offset of [-.52, 0, .52]) {
        const radial = new Vector3(Math.sin(a), 0, Math.cos(a))
        const start = radial.clone().multiplyScalar(5.366).setY(9.414 + offset)
        const hits = new Raycaster(start, radial.negate(), 0, 1.45).intersectObject(upper)
        assert.equal(hits.length > 0, offset !== 0)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('tiles', false, upper.getObjectByName('s431-pin-right')!)
    assertFramed('mounts', false, upper.getObjectByName('s431-header-flange')!)
    assertFramed('mounts', true, lifted.getObjectByName('s431-header-flange')!)
    assertFramed('coupling', true, opened.getObjectByName('s431-rollers')!)
    return
  }
  if (spec.id === 'starship-nc12') {
    assert.equal(control?.open, '隐藏支架')
    const cage = scene.getObjectByName('test-stand')!
    const hull = opened.getObjectByName('nc12-hull')!
    assert.equal(cage.visible, true)
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.equal(hull.visible, true)
    for (const part of ['nc-columns', 'nc-ties', 'nc-high-tension', 'nc-lower-braces', 'nc-spokes', 'nc12-cradle-posts']) {
      assert.equal(cage.getObjectByName(part)!.children.length, 6)
    }
    assert.equal(cage.getObjectByName('nc-load-bays')!.children.length, 2)
    assert.equal(cage.getObjectByName('nc12-chain')!.children.length, 48)
    for (const mode of ['upper', 'legs', 'ring', 'fins'] as const) assert.equal(inspectionPoseForView(spec.id, mode), false)
    for (const mode of ['mounts', 'tiles', 'engines'] as const) assert.equal(inspectionPoseForView(spec.id, mode), true)
    assert.equal(inspectionPoseForView(spec.id, 'full'), undefined)
    const radial = new Vector3(Math.sin(-.551), 0, Math.cos(-.551))
    const side = new Vector3(radial.z, 0, -radial.x)
    for (let i = 0; i < 32; i++) {
      const angle = i * Math.PI / 16
      for (const scale of [.91, 1.083]) {
        const start = radial.clone().multiplyScalar(5.42).setY(10.911 + scale * .461 * Math.sin(angle))
          .addScaledVector(side, .401 * scale * Math.cos(angle))
        const hits = new Raycaster(start, radial.clone().negate(), 0, 1.509).intersectObject(hull)
        assert.equal(hits.length > 0, scale > 1)
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, hull)
    assertFramed('mounts', true, hull.getObjectByName('nc12-port')!)
    assertFramed('engines', true, hull.getObjectByName('nc12-blunt-lid')!)
    assertFramed('upper', false, cage.getObjectByName('nc-load-ring')!)
    assertFramed('legs', false, cage.getObjectByName('nc12-ram')!)
    return
  }
  if (spec.id === 'starship-nc31') {
    const rig = scene.getObjectByName('test-stand')!
    const cone = opened.getObjectByName('nc31-body')!
    assert.equal(rig.visible, true)
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.equal(cone.visible, true)
    assert.equal(rig.getObjectByName('nc31-pillars')!.children.length, 6)
    assert.equal(rig.getObjectByName('nc31-load-arms')!.children.length, 2)
    assert.equal(rig.getObjectByName('nc31-mast-bays')!.children.length, 23)
    assert.equal(cone.getObjectByName('nc31-lifting-eyes')!.children.length, 6)
    for (const view of ['upper', 'legs', 'fins', 'ring'] as const) assert.equal(inspectionPoseForView(spec.id, view), false)
    for (const view of ['engines', 'mounts', 'tiles'] as const) assert.equal(inspectionPoseForView(spec.id, view), true)
    assert.equal(inspectionPoseForView(spec.id, 'full'), undefined)
    const intoPort = new Vector3(-1, 0, 0)
    for (let i = 0; i < 32; i++) {
      const t = Math.PI * i / 16
      for (const scale of [.876, 1.132]) {
        const x = Math.cos(t) * scale
        const y = Math.sin(t) * scale
        // The cap aperture follows the local slope. The lower cut-out
        // has a straight centre and two semicircular ends.
        const high = new Vector3(2.167, 19.501 + .233 * y, .268 * x)
        const low = new Vector3(5.391, 5.871 + .213 * y + Math.sign(y) * .232, .213 * x)
        for (const origin of [high, low]) {
          const hits = new Raycaster(origin, intoPort, 0, 1.768).intersectObject(cone)
          assert.equal(hits.length > 0, scale > 1)
        }
      }
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, cone)
    assertFramed('engines', true, cone.getObjectByName('nc31-cap')!, cone.getObjectByName('nc31-lid')!)
    assertFramed('tiles', true, cone.getObjectByName('nc31-lifting-eyes-3')!)
    assertFramed('upper', false, rig.getObjectByName('nc-load-ring')!)
    return
  }
  if (spec.id === 'super-heavy-landing-tank') {
    const rig = scene.getObjectByName('test-stand')!
    const tank = opened.getObjectByName('tt20-tank')!
    assert.equal(rig.visible, true)
    assert.equal(opened.getObjectByName('test-stand')!.visible, false)
    assert.equal(tank.visible, true)
    assert.equal(opened.getObjectByName('tt20-service-lines')!.parent, opened.getObjectByName('test-stand'))
    // Both braces are behind the outside legs from some angles.
    // Check the first visible surface under the crosshair in the two close-ups.
    for (const [view, part] of [['legs', 'tt20-outer-legs'], ['fins', 'tt20-inner-bays']] as const) {
      const shot = spacecraftShot(spec.id, view, false, 980, 850)
      const axis = new Vector3(0, 1, 0)
      const eye = new Vector3(...shot.target).add(new Vector3(...shot.offset))
      eye.y += 2.9
      eye.applyAxisAngle(axis, .45).multiplyScalar(spec.height / 5.8)
      const direction = new Vector3(...shot.offset).applyAxisAngle(axis, .45).normalize().negate()
      const hit = new Raycaster(eye, direction).intersectObject(rig)[0]
      assert.equal(hit?.object.parent?.parent?.name, part)
    }
    assert.equal(rig.getObjectByName('tt20-posts')!.children.length, 6)
    assert.equal(rig.getObjectByName('tt20-grating')!.children.length, 6)
    assert.equal(rig.getObjectByName('tt20-outer-legs')!.children.length, 6)
    assert.equal(tank.getObjectByName('tt20-actuators')!.children.length, 3)
    assert.equal(tank.getObjectByName('tt20-bottom-clamps')!.children.length, 4)
    assert.equal(tank.getObjectByName('tt20-collar-webs')!.children.length, 12)
    for (const view of ['upper', 'legs', 'fins', 'ring'] as const) assert.equal(inspectionPoseForView(spec.id, view), false)
    for (const view of ['engines', 'mounts', 'tiles'] as const) assert.equal(inspectionPoseForView(spec.id, view), true)
    assert.equal(inspectionPoseForView(spec.id, 'full'), undefined)
    const shell = tank.getObjectByName('tt20-insulated-barrel')!
    const span = new Box3().setFromObject(shell, true).getSize(new Vector3())
    for (const width of [span.x, span.z]) assert.ok(Math.abs(spec.diameter - width) < .04)
    assertFramed('full', false, scene)
    assertFramed('full', true, tank)
    assertFramed('upper', false, rig.getObjectByName('tt20-grating')!)
    assertFramed('engines', true, tank.getObjectByName('tt20-actuators')!, tank.getObjectByName('tt20-hub')!)
    assertFramed('mounts', true, tank.getObjectByName('tt20-bottom-clamps')!, tank.getObjectByName('tt20-foot-dish')!)
    return
  }
  if (spec.id === 'starship-s26') {
    assert.equal(control?.open, '隐藏霜层')
    assert.equal(inspectionPoseForView(spec.id, 'ring'), false)
    assert.equal(inspectionPoseForView(spec.id, 'full'), undefined)
    const ice = scene.getObjectByName(spec.iceLayer)!
    assert.equal(ice.visible, true)
    assert.equal(opened.getObjectByName(spec.iceLayer)!.visible, false)
    assert.equal(ice.children.length, 2)
    for (const [name, lo, hi] of [['s26-lower-frost', 7.25, 9.37], ['s26-tip-trace', 48.29, 48.43]] as const) {
      const band = new Box3().setFromObject(ice.getObjectByName(name)!, true)
      assert.ok(Math.abs(band.min.y - lo) < .3 && Math.abs(band.max.y - hi) < .2)
    }
    assert.equal(scene.getObjectByName('s26-courses')!.userData.courses, 20)
    assert.equal(record.hullTiles, 0)
    for (const engine of ['raptor-ship', 'rvac-ship']) {
      const group = opened.getObjectByName(engine)!
      assert.equal(group.children.length, 3)
      assert.equal(group.userData.engineCount, 3)
    }
    for (let i = 1; i <= 3; i++) {
      const line = opened.getObjectByName('s26-line-' + i)!
      const box = new Box3().setFromObject(line, true)
      assert.ok(box.min.y < 5.6 && box.max.y > 26)
    }
    // Cast through each offset opening. Steel covering a dark cap would
    // return a hit at the outside radius instead of the recessed seat.
    for (const column of [-1, 0, 1]) for (const row of [-1, 1]) {
      const azimuth = .288 + column * .084
      const axis = new Vector3(Math.sin(azimuth), 0, Math.cos(azimuth))
      const y = (column === 0 ? 38.567 : 38.756) + row * .222
      const eye = axis.clone().multiplyScalar(6).setY(y)
      const hit = new Raycaster(eye, axis.negate()).intersectObject(scene)[0]
      assert.ok(hit.object instanceof Mesh && hit.object.material.name === 'shadow')
      assert.ok(Math.hypot(hit.point.x, hit.point.z) < 4.28)
    }
    for (const [angle, y] of [[-.445, 20.775], [.691, 26.431]]) {
      const axis = new Vector3(Math.sin(angle), 0, Math.cos(angle))
      const hit = new Raycaster(axis.clone().multiplyScalar(6).setY(y), axis.negate()).intersectObject(opened)[0]
      assert.ok(hit.distance > 1.56 && hit.distance < 1.66)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('tiles', false, scene.getObjectByName('s26-forward-ports')!)
    assertFramed('engines', true, opened.getObjectByName('raptor-ship')!, opened.getObjectByName('rvac-ship')!)
    assertFramed('legs', false, scene.getObjectByName('s26-disconnect')!)
    const dispose = instanceRigidParts(opened)
    let draws = 0, visibleTriangles = 0
    opened.traverseVisible(part => {
      if (!(part instanceof Mesh)) return
      draws++
      visibleTriangles += (part.geometry.index?.count ?? part.geometry.attributes.position.count)
        * (part instanceof InstancedMesh ? part.count : 1) / 3
    })
    let frostTriangles = 0
    ice.traverse(part => {
      if (part instanceof Mesh) frostTriangles += (part.geometry.index?.count ?? part.geometry.attributes.position.count) / 3
    })
    assert.equal(visibleTriangles, triangles - frostTriangles)
    assert.ok(draws < 175, String(draws))
    dispose()
    return
  }
  if ('flight' in spec && spec.flight === 16) {
    const views = inspectionViews(spec.id)
    assert.equal(new Set(views.map(([key]) => key)).size, views.length)
    assert.equal(new Set(views.map(([, label]) => label)).size, views.length)
    assertFramed('full', false, scene)
    if (control) {
      // Interior cutaways intentionally frame only the remaining part of the set.
      const interior = ['hawthorne-mission-control', 'flight16-webcast-studio', 'starbase-raptor-gallery'].includes(spec.id)
      const visible = interior ? opened.getObjectByName(spec.id)!.children.filter(child => child.visible) : [opened]
      assertFramed('full', true, ...visible)
    }
    // Batching must keep the posed geometry intact, including hidden ice layers.
    const count = () => {
      let faces = 0, draws = 0
      opened.traverseVisible(part => {
        if (!(part instanceof Mesh)) return
        faces += (part.geometry.index?.count ?? part.geometry.attributes.position.count) *
          (part instanceof InstancedMesh ? part.count : 1) / 3
        draws++
      })
      return { faces, draws }
    }
    const before = count()
    const dispose = instanceRigidParts(opened)
    const after = count()
    assert.equal(after.faces, before.faces)
    assert.ok(after.draws <= before.draws && after.draws < 500, JSON.stringify({ before, after }))
    dispose()
    assert.deepEqual(count(), before)
  }
  if (spec.id === 'super-heavy-b23') {
    assert.equal(scene.getObjectByName('booster')?.userData.serial, 'B23')
    assert.equal(scene.getObjectByName('integral-interstage')?.userData.openBays, 20)
    assert.equal(scene.getObjectByName('b23-dome-tacks')?.children.length, 48)
    assert.equal(scene.getObjectByName('b23-ascent-frost')?.visible, true)
    assert.equal(opened.getObjectByName('b23-ascent-frost')?.visible, false)
    assert.equal(opened.getObjectByName('b23-residual-frost')?.visible, true)
    assert.equal(inspectionPoseForView(spec.id, 'mounts'), true)
    assert.equal(inspectionPoseForView(spec.id, 'engines'), undefined)
    for (let i = 1; i <= 3; i++) {
      const shaft = scene.getObjectByName('grid-fin-hinge-' + i)!
      assert.equal(shaft.userData.catchFin, i < 3)
      const fin = 'booster-grid-fin-' + i
      assert.ok(scene.getObjectByName(fin)!.quaternion.angleTo(opened.getObjectByName(fin)!.quaternion) > .01)
      const shoe = scene.getObjectByName('b23-catch-' + i)
      if (i < 3) assert.ok(shoe!.position.distanceTo(shaft.position) < .001)
      else assert.equal(shoe, undefined)
    }
    // A pad-side approach must meet the sealing faces first, not the chines.
    const pair = scene.getObjectByName('b23-tail-interfaces')!
    assert.equal(pair.children.length, 2)
    const { centerZ, halfAngle, faceRadius } = pair.userData
    assert.ok(halfAngle > .3 && halfAngle < .33)
    for (const sign of [-1, 1]) {
      const radial = new Vector3(sign * Math.sin(halfAngle), 0, Math.cos(halfAngle))
      for (const height of [centerZ - .214, centerZ + .214]) {
        const start = radial.clone().multiplyScalar(8).setY(height)
        const first = new Raycaster(start, radial.clone().negate()).intersectObject(scene)[0]
        assert.ok(first && pair.children.includes(first.object.parent!))
        assert.ok(Math.abs(8 - first.distance - faceRadius) < .002)
      }
    }
    assertFramed('coupling', false, pair)
    assert.equal(scene.getObjectByName('b23-separation-guides')?.children.length, 6)
    for (let i = 1; i <= 6; i++) {
      const guide = 'b23-guide-shoe-' + i
      assert.ok(Math.abs(scene.getObjectByName(guide)!.position.y - opened.getObjectByName(guide)!.position.y - .193) < .001)
    }
    const cluster = scene.getObjectByName('raptor-booster')!.children
    assert.equal(cluster.length, 33)
    assert.equal(cluster.filter(engine => engine.userData.outerFixed).length, 20)
    assert.ok(cluster.every(engine => engine.userData.generation === 3))
    return
  }
  if (spec.id === 'starship-s43') {
    // Return flecks change the base color factor only. Keep the ceramic
    // texture and the original launch copy intact when toggling the pose.
    const returned = scene.clone(true)
    const originals = new Map<Mesh, MeshStandardMaterial>()
    returned.traverse(part => {
      if (part instanceof Mesh && part.material instanceof MeshStandardMaterial && part.material.userData.returnTone)
        originals.set(part, part.material)
    })
    const release = refineSpacecraftSurfaces(returned, true)
    const tones = new Set<string>()
    try {
      for (const [part, original] of originals) {
        const mat = part.material
        assert.ok(mat instanceof MeshStandardMaterial && original.map && original.normalMap && original.roughnessMap)
        assert.equal(mat.map, original.map)
        assert.equal(mat.normalMap, original.normalMap)
        assert.equal(mat.roughnessMap, original.roughnessMap)
        assert.deepEqual(mat.color.toArray(), mat.userData.returnTone)
        assert.notDeepEqual(mat.color.toArray(), original.color.toArray())
        tones.add(mat.name)
      }
      assert.deepEqual([...tones].sort(), ['s43-tile-fleck', 's43-tile-silver', 's43-tile-warm'])
    } finally {
      release()
    }
    const orbital = scene.clone(true)
    applyInspectionPose(orbital, spec.id, true)
    orbital.updateMatrixWorld(true)
    assert.equal(scene.getObjectByName('ship')?.userData.serial, 'S43')
    assert.equal(inspectionPoseForView(spec.id, 'stowed'), false)
    assert.equal(inspectionPoseForView(spec.id, 'mounts'), true)
    assert.equal(scene.getObjectByName('s43-launch-frost')?.visible, true)
    for (const pose of [opened, orbital]) assert.equal(pose.getObjectByName('s43-launch-frost')?.visible, false)
    for (const pose of [scene, opened, orbital]) {
      for (const side of ['port', 'starboard']) {
        const pin = pose.getObjectByName('s43-pin-' + side)!
        assert.ok(Math.abs(pin.position.y - 38.743) < .001)
        assert.ok(Math.abs(pin.position.x - (side === 'port' ? -4.501 : 4.501)) < .001)
      }
      const shutter = pose.getObjectByName('s43-shutter')!
      assert.ok(Math.abs(shutter.position.y - (pose === orbital ? 1.174 : 0)) < .001)
      // Sightlines must pass through the shell when the shutter is recessed.
      for (const x of [-2.43, 0, 2.43]) {
        const ray = new Raycaster(new Vector3(x, 34.16, -6), new Vector3(0, 0, 1))
        const first = ray.intersectObject(pose)[0]
        if (pose === orbital) assert.ok(!first || first.distance > 6)
        else assert.ok(first && first.distance < 2.5)
      }
    }
    for (const end of ['forward', 'aft']) for (const side of ['left', 'right']) {
      const name = end + '-flap-' + side
      const flap = scene.getObjectByName(name)!
      assert.ok(flap.quaternion.angleTo(opened.getObjectByName(name)!.quaternion) > .7)
      assert.ok(flap.matrixWorld.equals(orbital.getObjectByName(name)!.matrixWorld))
    }
    assert.equal(scene.getObjectByName('s43-rollers')!.children.length, 48)
    for (const set of ['raptor-ship', 'rvac-ship']) assert.equal(scene.getObjectByName(set)!.children.length, 3)
    assert.equal(scene.getObjectByName('s43-engine-supports')!.children.length, 6)
    const tiles = scene.getObjectByName('heat-shield')!
    assert.ok(tiles.userData.tiles > 17000)
    assert.equal(tiles.userData.tiles, record.hullTiles)
    return
  }
  if (spec.id === 'starbase-tower-2') {
    const tower = scene.getObjectByName('tower-2')!
    const placements = flight16.placements
    const towerOrigin = placements['starbase-tower-2']
    assert.equal(tower.userData.vehicleAxisY, -towerOrigin[1])
    const header = async (id: keyof typeof placements, part: string) => {
      const file = await readFile(new URL(`../../public/models/${id}.glb`, import.meta.url))
      const gltf = JSON.parse(file.toString('utf8', 20, 20 + file.readUInt32LE(12)))
      return gltf.nodes.find((item: { name: string }) => item.name === part) as { extras: Record<string, number>; translation: number[] }
    }
    const slide = (await header('starbase-chopsticks', 'cs-carriage')).extras
    const shoulder = (await header('starbase-ship-qd', 'sqd-shoulder')).extras
    const head = await header('starbase-ship-qd', 'sqd-disconnect')
    const arms = placements['starbase-chopsticks']
    const arm = placements['starbase-ship-qd']
    const booster = placements['super-heavy-b23']
    const ship = placements['starship-s43']
    const near = (a: number, b: number) => assert.ok(Math.abs(a - b) < .001, `${a} m vs ${b} m`)
    near(arms[1] + slide.vehicleAxisY, ship[1])
    near(slide.guideX, tower.userData.trackX)
    near(arm[0] + shoulder.vehicleX, ship[0])
    near(arm[1] + shoulder.vehicleY, ship[1])
    near(arm[2] + head.translation[1], ship[2] + head.extras.portZ)
    near(booster[2] + 72.3, ship[2])
    near(ship[2] + flight16.contacts['starship-s43'], flight16.railHeight.stack)
    near(arms[2] + slide.seatZ, flight16.railHeight.stack)
    near(arms[2] + slide.hoistZ, tower.getObjectByName('t2-hoist-fall')!.userData.endZ)
    assert.ok(Math.abs(tower.userData.trackX - 5.5521) < .001)
    const bays = tower.getObjectByName('t2-stack')!
    assert.equal(bays.children.length, 18)
    for (const [i, bay] of bays.children.entries()) {
      assert.ok(Math.abs(bay.position.y - i * 6.84) < .001)
      for (const name of ['t2-tracks', 't2-switchback', 't2-lift-shaft', 't2-riser-rack']) {
        assert.ok(bay.children.some(part => part.name.startsWith(name)))
      }
    }
    const top = tower.getObjectByName('t2-hoist-house')!
    const fall = tower.getObjectByName('t2-hoist-fall')!
    assert.equal(top.children.filter(part => part.name.startsWith('t2-block-')).length, 16)
    assert.equal(fall.children.length, 16)
    assert.ok(Math.abs(new Box3().setFromObject(fall, true).min.y - fall.userData.endZ) < .001)
    assert.equal(tower.getObjectByName('t2-curtain')!.visible, true)
    assert.equal(opened.getObjectByName('t2-curtain')!.visible, false)
    assert.equal(opened.getObjectByName('t2-stack')!.visible, true)
    assert.equal(opened.getObjectByName('t2-hoist-doors')!.visible, false)
    assert.equal(inspectionPoseForView(spec.id, 'ring'), true)
    assert.equal(inspectionPoseForView(spec.id, 'upper'), false)
    assert.equal(inspectionPoseForView(spec.id, 'tiles'), true)
    return
  }
  if (spec.id === 'starbase-chopsticks') {
    const slide = scene.getObjectByName('cs-carriage')!
    const guides = slide.children.filter(v => v.name.startsWith('cs-bogie-'))
    assert.ok(Math.abs(slide.position.z + slide.userData.vehicleAxisY + 34.5) < .001)
    assert.equal(guides.length, 4)
    for (const wheel of guides) {
      assert.ok(Math.abs(Math.abs(wheel.position.x) - slide.userData.guideX) < .001)
      assert.equal(wheel.children.length, 4)
    }
    for (const key of ['cs-port', 'cs-starboard']) {
      const arm = slide.getObjectByName(key)!
      const moved = opened.getObjectByName(key)!
      const side = arm.userData.armSide
      const rail = arm.children[0].children.find(n => n.userData.seatWidth)!
      const center = rail.getWorldPosition(new Vector3())
      assert.ok(Math.abs(center.x - side * 5.254) < .001)
      assert.ok(Math.abs(center.z + slide.userData.vehicleAxisY) < .001)
      assert.equal(rail.children.filter(part => part.name.startsWith('cs-damper-')).length, 17)
      // Both saddles and the full width of each pad must land on the rail.
      for (const x of [4.94, 5.06, 5.254, 5.44]) for (const z of [-.365, 0, .365]) {
        const origin = new Vector3(x * side, 19.6, center.z + z)
        const contact = new Raycaster(origin, new Vector3(0, -1, 0)).intersectObject(arm)[0]
        assert.ok(Math.abs(contact.point.y - slide.userData.seatZ) < .001)
        assert.equal(new Raycaster(origin, new Vector3(0, -1, 0)).intersectObject(moved).length, 0)
      }
      const tip = moved.children[0].children.find(n => n.userData.seatWidth)!.getWorldPosition(new Vector3())
      assert.ok(tip.x * side > 17)
      assert.ok(moved.position.distanceTo(arm.position) < .001)
    }
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', true, opened)
    return
  }
  if (spec.id === 'starbase-ship-qd') {
    const fixed = scene.getObjectByName('sqd-shoulder')!
    const parked = opened.getObjectByName('sqd-shoulder')!
    assert.equal(fixed.position.distanceTo(parked.position), 0)
    const pivot = parked.getObjectByName('sqd-swing')!
    const tip = fixed.getObjectByName('sqd-disconnect')!
    const pulled = pivot.getObjectByName('sqd-disconnect')!
    const axis = tip.getWorldPosition(new Vector3())
    assert.ok(Math.abs(axis.x - fixed.userData.vehicleX) < .001)
    assert.ok(Math.abs(axis.z + fixed.userData.vehicleY) < .001)
    assert.ok(Math.abs(axis.y + fixed.userData.baseZ - tip.userData.portZ - 86.9) < .001)
    assert.ok(Math.abs(tip.position.z - pulled.position.z - tip.userData.travel) < .001)
    assert.ok(Math.abs(pivot.rotation.y + 1.291) < .001)
    const plugs = tip.children.filter(p => p.name.startsWith('sqd-plug-'))
    assert.equal(plugs.length, 8)
    for (const plug of plugs) {
      // Match the two ship-side banks, each with a pair of upper and lower ports.
      const p = plug.position.clone().applyAxisAngle(new Vector3(0, 1, 0), -Math.sign(plug.rotation.y) * .208)
      assert.ok(Math.abs(p.z + 4.8009) < .001)
      assert.ok(Math.abs(Math.abs(p.x) - .27) < .001)
      assert.ok(Math.abs(Math.abs(p.y + .01) - .328) < .001)
    }
    const lane = new Box3().setFromObject(pivot, true)
    assert.ok(lane.max.x < fixed.userData.vehicleX - 7)
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', true, opened)
    return
  }
  if (spec.id === 'starbase-viewpoint') {
    const rail = scene.getObjectByName('bank-fence')!
    const posts = rail.children.filter(child => child.name.startsWith('bank-timber-'))
    assert.equal(rail.userData.posts, 7)
    assert.equal(posts.length, 7)
    assert.deepEqual(bounds.getSize(new Vector3()).toArray().map(Math.round), [14, 1, 24])
    // Check the knot lines against the projected silhouettes, not just the object count.
    const tips = [undefined, 801, 659, 575, 521, 494, 459]
    for (let i = 1; i < posts.length; i++) {
      const post = rail.getObjectByName('bank-timber-' + i)!
      const tip = new Vector3(0, post.userData.capHeight, 0).applyMatrix4(post.matrixWorld)
      const gateX = 540 + 930 * tip.x / (-rail.userData.cameraY - tip.z)
      assert.ok(Math.abs(gateX - tips[i]!) < 6, String(gateX))
      const rope = rail.getObjectByName('bank-line-' + i)!
      assert.equal(rope.userData.strands, 3)
      assert.ok(rope.userData.sag > .09 && rope.userData.sag < .18)
      const line = new Box3().setFromObject(rope, true)
      assert.ok(line.min.y > .35)
      assert.ok(line.max.z - line.min.z > 3)
    }
    let painted = 0
    scene.getObjectByName('bank-grade')!.traverse(part => {
      if (part instanceof Mesh && part.geometry.attributes.color) painted += part.geometry.attributes.color.count
    })
    assert.ok(painted > 47000)
    assert.ok(triangles > 1500000)
    return
  }
  if (spec.id === 'starbase-mount-2') {
    const placements = flight16.placements
    const offset = placements['super-heavy-b23'][2] - placements[spec.id][2]
    const arms = scene.getObjectByName('m2-cartridges')!
    assert.equal(arms.children.length, 20)
    const tiles = scene.getObjectByName('m2-top-deck')!
    assert.equal(tiles.children.length, 288)
    assert.equal(tiles.children.length * tiles.userData.holesPerPanel, 10368)
    const up = new Vector3(0, 1, 0)
    const down = new Vector3(0, -1, 0)
    const { scene: booster } = await loadAssembly('super-heavy-b23')
    booster.position.y = offset
    booster.updateMatrixWorld(true)
    const closed = opened.getObjectByName('m2-cartridges')!
    for (const [i, arm] of arms.children.entries()) {
      // Probe the two actual GLBs from the 1 mm modelling gap.
      const position = new Vector3(0, 8.7385, 4.2).applyMatrix4(arm.matrixWorld)
      const lower = new Raycaster(position, down, 0, .004).intersectObject(arm)[0]
      const upper = new Raycaster(position, up, 0, .004).intersectObject(booster)[0]
      assert.ok(upper && lower && Math.abs(lower.distance + upper.distance - .001) < .0001)
      const jaw = closed.children[i].children.find(o => o.name.startsWith('m2-slider'))!
      assert.ok(new Box3().setFromObject(jaw, true).min.y > 8.3)
      assert.ok(jaw.position.z > 1.1)
    }
    const pair = scene.getObjectByName('m2-quick-disconnects')!
    const parked = opened.getObjectByName(pair.name)!
    const sockets = booster.getObjectByName('b23-tail-interfaces')!
    assert.equal(pair.children.length, 2)
    assert.equal(pair.userData.halfAngle, sockets.userData.halfAngle)
    for (const [i, hood] of pair.children.entries()) {
      const radial = new Vector3(0, 0, 1).transformDirection(hood.matrixWorld)
      assert.ok(radial.z > .9)
      for (const z of [-.214, .214]) {
        const p = radial.clone().multiplyScalar(4.7495).setY(offset + sockets.userData.centerZ + z)
        const face = new Raycaster(p, radial, 0, .002).intersectObject(hood)[0]
        const lip = new Raycaster(p, radial.clone().negate(), 0, .002).intersectObject(sockets)[0]
        assert.ok(face && lip && Math.abs(face.distance + lip.distance - .001) < .0001)
        const door = new Raycaster(p, radial, 0, 1.5).intersectObject(parked.children[i])[0]
        assert.ok(door?.object.parent?.name.startsWith('m2-bqd-shutter'))
      }
      // The shutter must overlap both sills. A gap shows up in the front view
      // even if the centre of the fitting is completely hidden.
      for (const x of [-.46, 0, .46]) for (let j = 0; j <= 125; j++) {
        const p = new Vector3(x, 9.92 + .02 * j, 5.42).applyMatrix4(hood.matrixWorld)
        assert.ok(new Raycaster(p, radial, 0, .92).intersectObject(parked.children[i]).length)
      }
    }
    assert.equal(new Raycaster(new Vector3(0, 14, 0), down).intersectObject(scene).length, 0)
    assertFramed('mounts', false, arms.children[0])
    assertFramed('tiles', false, scene.getObjectByName('m2-bqd-fitting_1')!)
    return
  }
  if (spec.id === 'starbase-pad-2') {
    assert.equal(scene.getObjectByName('p2-seaward')?.visible, true)
    assert.equal(opened.getObjectByName('p2-seaward')?.visible, false)
    assert.equal(opened.getObjectByName('p2-towerward')?.visible, true)
    assert.equal(inspectionPoseForView(spec.id, 'coupling'), true)
    assert.equal(inspectionPoseForView(spec.id, 'legs'), false)
    const ridge = scene.getObjectByName('p2-diverter')!
    const trough = scene.getObjectByName('p2-trough')!
    const origin = flight16.placements[spec.id][2]
    assert.equal(origin + trough.userData.grade, 0)
    assert.equal(ridge.children.filter(o => o.name.startsWith('p2-spillway-')).length, 20)
    for (const name of ['p2-deluge-bank', 'p2-deluge-bank-back']) {
      assert.equal(scene.getObjectByName(name)!.children.length, 20)
    }
    const down = new Vector3(0, -1, 0)
    // Follow both exposed slopes all the way out of the mount footprint.
    for (const sign of [-1, 1]) {
      let previous = 12
      for (const x of [0, 1.3, 3.6, 6.2, 9.1, 14.8, 17, 24]) {
        const ray = new Raycaster(new Vector3(sign * x, 24, .13), down)
        const first = ray.intersectObject(scene)[0]
        assert.ok(first && first.point.y < previous)
        previous = first.point.y
        if (x === 0) assert.ok(previous > 10.3 && previous < 10.5)
      }
      assert.ok(previous < .86)
    }
    const seat = flight16.placements['starbase-mount-2'][2]
    for (const x of [-10.19, 10.19]) for (const z of [-8.252, 8.252]) {
      const p = new Vector3(x, seat - origin, z)
      const hit = new Raycaster(p, down, 0, .01).intersectObject(scene)[0]
      assert.ok(hit && Math.abs(hit.distance - .001) < .0001)
    }
    const concrete = scene.getObjectByName('p2-formwork')!
    let colors = 0
    concrete.traverse(m => { if (m instanceof Mesh) colors += m.geometry.attributes.color.count })
    assert.ok(colors > 25000)
    assertFramed('tiles', true, ridge)
    return
  }
  if (spec.id === 'starbase-tank-farm') {
    assert.equal(scene.getObjectByName('tf-walls')?.visible, true)
    assert.equal(opened.getObjectByName('tf-walls')?.visible, false)
    assert.equal(inspectionPoseForView(spec.id, 'legs'), true)
    assert.equal(inspectionPoseForView(spec.id, 'ring'), false)
    assert.equal(opened.getObjectByName('tf-uprights')!.children.length, 8)
    assert.equal(opened.getObjectByName('tf-coolers')!.children.length, 19)
    const banks = opened.getObjectByName('tf-horizontal')!.children
    assert.deepEqual(banks.map(o => o.children.length).sort((a, b) => a - b), [2, 8, 12])
    const shells = banks.flatMap(o => o.children.map(v => new Box3().setFromObject(v, true)))
    for (const [i, box] of shells.entries()) {
      assert.ok(box.max.z - box.min.z > 34)
      assert.ok(box.min.y > .21 && box.min.y < .25)
      for (const prev of shells.slice(0, i)) assert.ok(!box.intersectsBox(prev))
    }
    assertFramed('mounts', true, opened.getObjectByName('tf-jacket-05')!)
    return
  }
  if (spec.id === 'starbase-deluge-yard') {
    assert.equal(scene.getObjectByName('dy-shield')?.visible, true)
    assert.equal(opened.getObjectByName('dy-shield')?.visible, false)
    assert.equal(inspectionPoseForView(spec.id, 'engines'), true)
    assert.equal(inspectionPoseForView(spec.id, 'fins'), false)
    const west = opened.getObjectByName('dy-five')!
    const east = opened.getObjectByName('dy-six')!
    const returns = opened.getObjectByName('dy-necks')!
    assert.deepEqual([west.children.length, east.children.length, returns.children.length], [5, 6, 11])
    const ground = new Box3().setFromObject(opened.getObjectByName('dy-platform')!, true)
    for (const item of [...west.children, ...east.children, ...opened.getObjectByName('dy-sweeps')!.children]) {
      assert.ok(ground.containsBox(new Box3().setFromObject(item, true)))
    }
    const tall = opened.getObjectByName('dy-standing')!
    const rooflines = tall.children.map(o => new Box3().setFromObject(o, true).max.y).sort((a, b) => a - b)
    assert.deepEqual(rooflines.map(Math.round), [14, 14, 19, 19])
    assert.equal(opened.getObjectByName('dy-valves')!.children.length, 60)
    assert.equal(opened.getObjectByName('dy-racks')!.children.length, 15)
    assertFramed('fins', false, scene.getObjectByName('dy-standing')!)
    assertFramed('engines', true, opened.getObjectByName('dy-sweep-03')!)
    return
  }
  if (spec.id === 'starbase-pad-1') {
    const shaft = opened.getObjectByName('t1-open-frame')!
    const arms = scene.getObjectByName('t1-cut-arms')!
    const scaffolding = scene.getObjectByName('t1-scaffolding')!
    assert.equal(arms.children.length, 2)
    assert.equal(scaffolding.children.length, 25)
    assert.equal(opened.getObjectByName('t1-scaffolding')?.visible, false)
    assert.equal(scaffolding.visible, true)
    assert.equal(opened.getObjectByName('t1-cut-arms')?.visible, true)
    assert.equal(shaft.children.length, 18)
    const roof = scene.getObjectByName('t1-roof')!
    const top = shaft.position.y + shaft.userData.levelHeight * shaft.children.length
    assert.ok(Math.abs(roof.position.y - top) < .001)
    for (const floor of shaft.children) {
      const panel = floor.children.find(o => o.name.startsWith('t1-bracing'))!
      assert.equal(panel.children.filter(o => o.visible).length, 2)
    }
    const sheaves = scene.getObjectByName('t1-upper-blocks')!.children
    assert.equal(sheaves.filter(o => o.name.startsWith('t1-sheave-')).length, 10)
    assert.equal(inspectionPoseForView(spec.id, 'coupling'), true)
    assert.equal(inspectionPoseForView(spec.id, 'mounts'), false)
    assertFramed('upper', false, roof)
    assertFramed('mounts', false, arms, scaffolding)
    return
  }
  if (spec.id === 'starbase-crawler-crane') {
    const boom = scene.getObjectByName('cc-boom')!
    const mast = scene.getObjectByName('cc-derrick')!
    assert.ok(Math.abs(boom.userData.span - 96) < .01)
    assert.ok(Math.abs(mast.userData.span - 42) < .02)
    assert.equal(scene.getObjectByName('cc-stands')!.children.length, 4)
    assert.equal(scene.getObjectByName('cc-onboard-weights')!.children.length, 20)
    assert.equal(inspectionPoseForView(spec.id, 'legs'), false)
    assert.equal(inspectionPoseForView(spec.id, 'fins'), true)
    for (const part of ['cc-crawler-a', 'cc-crawler-02']) {
      const runner = scene.getObjectByName(part)!
      const links = runner.children.find(o => o.name.startsWith('cc-links'))!
      assert.equal(links.children.length, 70)
      assert.ok(links.visible)
      assert.equal(opened.getObjectByName(part)?.children.find(o => o.name.startsWith('cc-links'))?.visible, false)
      const belt = new Box3().setFromObject(links, true)
      assert.ok(Math.abs(belt.min.y) < .002 && Math.abs(belt.max.y - 2.47) < .003)
    }
    for (const name of ['cc-ballast-yoke', 'cc-stands']) {
      assert.ok(Math.abs(new Box3().setFromObject(scene.getObjectByName(name)!, true).min.y) < .001)
    }
    assertFramed('legs', false, scene.getObjectByName('cc-crawler-a')!)
    const wheels = opened.getObjectByName('cc-crawler-a')!
    assertFramed('fins', true, wheels.children.find(o => o.name.startsWith('cc-drive'))!)
    return
  }
  if (spec.id === 'starbase-trench-1') {
    const section = scene.getObjectByName('ft-liner')!
    const origin = flight16.placements[spec.id][2]
    assert.equal(origin + section.userData.grade, 0)
    assert.equal(section.userData.mouthWidth, 18.6)
    assert.equal(scene.getObjectByName('ft-leg-set')!.children.length, 4)
    assert.equal(scene.getObjectByName('ft-piles')!.children.length, 40)
    assert.equal(scene.getObjectByName('ft-shoulders')!.children.length, 40)
    for (const name of ['ft-exposed-wall', 'ft-shoulders']) {
      assert.ok(scene.getObjectByName(name)!.visible)
      assert.equal(opened.getObjectByName(name)!.visible, false)
    }
    for (const name of ['ft-crown', 'ft-a-frames', 'ft-leg-set', 'ft-feed']) {
      assert.ok(opened.getObjectByName(name)!.visible)
    }
    assert.equal(inspectionPoseForView(spec.id, 'fins'), true)
    assert.equal(inspectionPoseForView(spec.id, 'ring'), false)
    assertFramed('upper', false, section)
    assertFramed('ring', false, scene.getObjectByName('ft-crown')!)
    return
  }
  if (spec.id === 'starlink-group-31-3') {
    const rack = scene.getObjectByName(spec.id)!
    assert.equal(rack.userData.spacecraftCount, 24)
    assert.equal(rack.children.length, 12)
    assert.ok(Math.abs(flight16.placements[spec.id][2] - flight16.placements['starship-s43'][2] - 33.81) < .001)
    const pair = opened.getObjectByName('sl31-deck-01')!
    for (let i = 0; i < 12; i++) {
      const name = 'sl31-deck-' + String(i + 1).padStart(2, '0')
      const deck = scene.getObjectByName(name)!
      const shifted = opened.getObjectByName(name)!
      assert.equal(deck.children.length, 2)
      assert.ok(Math.abs(deck.position.y - i * rack.userData.pitch) < .001)
      assert.ok(Math.abs(shifted.position.y - deck.position.y - (i === 0 ? 0 : .035)) < .001)
      assert.equal(shifted.position.z === 0, i !== 0)
      for (const bus of deck.children) {
        assert.equal(bus.userData.sequence, i * 2 + bus.userData.lane)
        assert.ok(Math.abs(bus.position.z - (bus.userData.lane === 1 ? -1.386 : 1.386)) < .001)
        for (const [property,count] of Object.entries({ terminals: 6, apertures: 3, backhaul: 4, blanketStrips: 8, indexPads: 4 })) {
          assert.ok(bus.children.some(o => o.userData[property] === count))
        }
      }
    }
    // A closed door occupies the outer wall. Both satellites must fully clear it.
    assert.ok(new Box3().setFromObject(pair,true).max.z < -4.56)
    assert.equal(inspectionPoseForView(spec.id,'fins'), true)
    assert.equal(inspectionPoseForView(spec.id,'ring'), false)
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const dispose = instanceRigidParts(opened)
    let total = 0, draws = 0
    opened.traverseVisible(mesh => {
      if (!(mesh instanceof Mesh)) return
      draws++
      total += (mesh.geometry.index?.count ?? mesh.geometry.attributes.position.count) / 3 * (mesh instanceof InstancedMesh ? mesh.count : 1)
    })
    assert.equal(total, triangles)
    assert.ok(draws < 90)
    dispose()
    return
  }
  if (spec.id === 'starship-pez-dispenser') {
    const origin = flight16.placements[spec.id][2]
    const base = flight16.placements['starlink-group-31-3'][2]
    const unit = scene.getObjectByName(spec.id)!
    assert.ok(Math.abs(origin + unit.userData.transferHeight - base) < .001)
    const posts = unit.getObjectByName('pez-guide-set')!
    assert.equal(posts.children.length, 4)
    for (const post of posts.children) {
      assert.ok(Math.abs(Math.abs(post.position.x) - 2.512) < .001)
      assert.ok(post.children.some(node => node.userData.sideLugs === 4))
      const grip = post.children.find(node => node.userData.jaws === 2)!
      const advanced = opened.getObjectByName(grip.name)!
      assert.ok(Math.abs(grip.position.y - advanced.position.y - .434) < .001)
    }
    for (const end of ['a','b']) {
      const guide = 'pez-pressure-' + end
      const start = unit.getObjectByName(guide)!
      assert.ok(Math.abs(origin + start.position.y - base - 5.208) < .002)
      assert.ok(Math.abs(start.position.y - opened.getObjectByName(guide)!.position.y - .434) < .001)
      const run = scene.getObjectByName('pez-drive-' + end)!
      assert.ok(run.children.some(node => node.userData.sprockets === 2))
      assert.ok(run.children.some(node => node.children.length === 184))
    }
    assert.equal(unit.getObjectByName('pez-cross-tubes')!.userData.tubes, 2)
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const dispose = instanceRigidParts(opened)
    let faces = 0, draws = 0
    opened.traverseVisible(node => {
      if (!(node instanceof Mesh)) return
      draws++
      faces += (node.geometry.index?.count ?? node.geometry.attributes.position.count) / 3 * (node instanceof InstancedMesh ? node.count : 1)
    })
    assert.equal(faces, triangles)
    assert.ok(draws < 200)
    dispose()
    return
  }
  if (spec.id === 'starbase-coast') {
    assertFramed('full', false, scene)
    const [cx, cy, cz] = flight16.placements[spec.id]
    const land = scene.getObjectByName('bc-estuary')!
    const cut = scene.getObjectByName('bc-cut-banks')!
    assert.deepEqual(scene.getObjectByName(spec.id)!.userData.extent, [5440, 2688])
    assert.equal(land.userData.datum, -cz)
    assert.ok(land.position.distanceTo(new Vector3(-cx, 0, cy)) < .002)
    assert.equal(scene.getObjectByName('bc-highway-4')!.userData.lanes, 2)
    assert.equal(scene.getObjectByName('bc-breakers')!.userData.waveLines, 5)
    assert.ok(scene.getObjectByName('bc-highway-corridor')!.userData.vegetationPatches > 1800)
    const ray = (x: number, y: number) => new Raycaster(new Vector3(x - cx, 42, cy - y), new Vector3(0, -1, 0))
    for (const pad of ['starbase-pad-2', 'starbase-trench-1'] as const) {
      const [x, y, z] = flight16.placements[pad]
      // Rays reach the bottom of both trenches, even near the ends
      // of the oblique opening. The apron on each side stays at grade.
      const theta = pad === 'starbase-pad-2' ? 0 : .735
      for (const offset of [-31, 0, 31]) {
        const probe = ray(x + Math.cos(theta) * offset, y + Math.sin(theta) * offset)
        assert.equal(probe.intersectObject(land).length, 0)
        assert.ok(Math.abs(probe.intersectObject(cut)[0].point.y + cz - z + .04) < .002)
      }
      for (const side of [-1, 1]) {
        const surface = ray(x - side * 15 * Math.sin(theta), y + side * 15 * Math.cos(theta))
        assert.ok(Math.abs(surface.intersectObject(land)[0].point.y + cz + .04) < .002)
      }
    }
    let draws = 0, visibleTriangles = 0
    const dispose = instanceRigidParts(opened)
    opened.traverseVisible(part => {
      if (!(part instanceof Mesh)) return
      draws++
      visibleTriangles += part.geometry.index!.count / 3 * (part instanceof InstancedMesh ? part.count : 1)
    })
    assert.equal(visibleTriangles, triangles)
    assert.ok(draws < 100)
    dispose()
    return
  }
  if (spec.id === 'starbase-build-site') {
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const site = scene.getObjectByName('ps-campus')!
    assert.equal(site.userData.highHalls, 3)
    const office = site.getObjectByName('ps-office')!
    assert.equal(office.userData.floors, 5)
    assert.equal(office.parent?.name, 'ps-starfactory')
    const front = new Box3().setFromObject(office.getObjectByName('ps-office-curtain')!, true)
    assert.ok(Math.abs(front.max.y - front.min.y - 23.76) < .005)
    assert.ok(office.getObjectByName('ps-office-sweep'))
    for (const name of ['ps-gigabay', 'ps-megabay-1', 'ps-megabay-2', 'ps-starfactory', 'ps-parking']) {
      assert.equal(scene.getObjectByName(name)?.parent, site)
    }
    const base = flight16.placements[spec.id]
    // The production slab shares the road's local coordinate frame.
    assert.deepEqual(base.slice(0, 2), [-2427.534, -1804.912])
    assert.ok(Math.abs(site.rotation.y - 1.126) < 1e-5)
    assert.ok(site.position.distanceTo(new Vector3(-146, .16, 96).applyAxisAngle(new Vector3(0, 1, 0), 1.126)) < .002)
    assert.equal(opened.getObjectByName('ps-giga-roof')!.visible, false)
    for (const [gateName, count] of [
      ['ps-giga-door-1', 40], ['ps-giga-door-2', 40],
      ['ps-megabay-1-door', 34], ['ps-megabay-2-door', 34],
    ] as const) {
      const door = scene.getObjectByName(gateName)!, folded = opened.getObjectByName(gateName)!
      assert.equal(door.children.length, count + 1)
      const leaf = (index: number) => folded.getObjectByName(gateName + '-leaf-' + String(index).padStart(2, '0'))!
      const pitch = door.userData.travel / count + .326
      // Each folded edge should still meet the hinge of the next leaf.
      for (let i = 1; i < count; i++) {
        const tip = leaf(i).localToWorld(new Vector3(0, pitch, 0))
        assert.ok(leaf(i + 1).getWorldPosition(new Vector3()).distanceTo(tip) < .001)
      }
      for (const x of [-5.221, 0, 5.221]) for (const h of [3, 25, 48, 64]) {
        const eye = door.localToWorld(new Vector3(x, h, 4.864))
        const axis = new Vector3(0, 0, -1).transformDirection(door.matrixWorld)
        const probe = new Raycaster(eye, axis, 0, 9)
        assert.ok(probe.intersectObject(door).length > 0)
        assert.equal(probe.intersectObject(opened).length, 0)
      }
    }
    let draws = 0, rendered = 0
    const dispose = instanceRigidParts(scene)
    scene.traverseVisible(part => {
      if (!(part instanceof Mesh)) return
      draws++
      rendered += part.geometry.index!.count / 3 * (part instanceof InstancedMesh ? part.count : 1)
    })
    assert.equal(rendered, triangles)
    assert.ok(draws < 280)
    dispose()
    return
  }
  if (spec.id === 'starbase-booster-transport') {
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const stand = scene.getObjectByName('btr-stand')!
    assert.equal(stand.userData.vehicle, 'super-heavy-b23')
    assert.equal(stand.userData.stations, 20)
    const { scene: booster } = await loadAssembly('super-heavy-b23')
    booster.position.y = stand.userData.loadedBase
    booster.rotation.y = stand.userData.vehicleYaw
    booster.updateMatrixWorld(true)
    // Check the exported contact surfaces, including the vehicle's yaw.
    for (let i = 0; i < 20; i++) {
      const lock = stand.getObjectByName('btr-lock-' + String(i + 1).padStart(2, '0'))!
      const a = i * Math.PI / 10
      const probe = new Vector3(4.2 * Math.sin(a), 6.18, 4.2 * Math.cos(a))
      const top = new Raycaster(probe, new Vector3(0, -1, 0), 0, .1).intersectObject(lock)[0]
      probe.y = 6.12
      const plate = new Raycaster(probe, new Vector3(0, 1, 0), 0, .1).intersectObject(booster)[0]
      assert.ok(Math.abs(plate.point.y - top.point.y - .001) < .0002)
    }
    assertTransport(scene, opened, triangles, 12)
    return
  }
  if (spec.id === 'starbase-ship-transport') {
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const stand = scene.getObjectByName('str-stand')!
    assert.equal(stand.userData.vehicle, 'starship-s43')
    assert.equal(stand.userData.stations, 6)
    const { scene: ship } = await loadAssembly('starship-s43')
    ship.position.y = stand.userData.loadedBase
    ship.rotation.y = stand.userData.vehicleYaw
    for (const end of ['aft', 'forward']) for (const sign of [-1, 1]) {
      ship.getObjectByName(end + '-flap-' + (sign > 0 ? 'right' : 'left'))!.rotateY(sign * stand.userData[end + 'Fold'])
    }
    ship.updateMatrixWorld(true)
    const travelWidth = new Box3().setFromObject(ship, true).getSize(new Vector3()).x
    assert.ok(travelWidth > 11.7 && travelWidth < 12.9)
    // Check the exported contact surfaces, including the vehicle's yaw.
    for (let i = 0; i < 6; i++) {
      const lock = stand.getObjectByName('str-shoe-' + String(i + 1).padStart(2, '0'))!
      const a = Math.PI / 6 + i * Math.PI / 3
      const probe = new Vector3(4.314 * Math.sin(a), 3.96, 4.314 * Math.cos(a))
      const top = new Raycaster(probe, new Vector3(0, -1, 0), 0, .1).intersectObject(lock)[0]
      probe.y = 3.89
      const plate = new Raycaster(probe, new Vector3(0, 1, 0), 0, .1).intersectObject(ship)[0]
      assert.ok(Math.abs(plate.point.y - top.point.y - .001) < .0002)
    }
    for (const side of ['left', 'right']) {
      const flap = ship.getObjectByName('aft-flap-' + side)!
      assert.ok(new Box3().setFromObject(flap, true).min.y > stand.userData.padTop + .32)
    }
    assertTransport(scene, opened, triangles, 16)
    return
  }
  if (spec.id === 'dragon-c101') {
    assert.ok(Math.abs(record.dimensions[0] - 3.66) < .001)
    assert.ok(Math.abs(record.dimensions[2] - 3.66) < .001)
    assert.equal(scene.getObjectByName('c101-draco')?.userData.apertures, 18)
    assert.equal(scene.getObjectByName('c101-jet-bays')?.userData.clusters, 4)
    assert.equal(scene.getObjectByName('c101-windows')?.userData.portholes, 4)
    assert.equal(scene.getObjectByName('c101-pica-x')?.userData.courses, 4)
    assert.equal(scene.getObjectByName('c101-crown')?.userData.hoists, 3)
    assert.ok(scene.getObjectByName('c101-recovery-strap') && !scene.getObjectByName('cargo-trunk'))
    assert.ok(new Box3().setFromObject(scene.getObjectByName('c101-pica-x')!, true).max.y < .48)
    const coated = new Set<string>()
    scene.traverse(p => {
      if (!(p instanceof Mesh) || !p.material.map) return
      const attr = p.geometry.getAttribute('uv')
      assert.equal(attr.count, p.geometry.getAttribute('position').count)
      assert.ok(attr.array.every(Number.isFinite))
      // Keep the original cloth and heat shield map check independent of tint.
      if (!p.material.map.name.startsWith('finish-')) coated.add(p.material.name)
    })
    assert.deepEqual(coated, new Set(['c1-cloth', 'c1-pica']))
    return
  }
  if (spec.id === 'hawthorne-mission-control') {
    const group = scene.getObjectByName('mc-floor-grid')!
    const desks = group.children.filter(o => o.name.startsWith('mc-workstation-'))
    const seats = group.children.filter(o => o.name.startsWith('mc-seat-'))
    const screens = group.children.filter(o => o.name.startsWith('mc-lcd-'))
    assert.deepEqual([desks.length, seats.length, screens.length], [24, 24, 24])
    assert.equal(desks.reduce((sum, desk) => sum + desk.userData.monitors, 0), 72)
    for (const screen of screens) {
      assert.ok(screen instanceof Mesh && screen.material.map && screen.geometry.attributes.uv.count === 12)
      assert.ok(desks.some(desk => desk.position.distanceTo(screen.position) < .0001))
    }
    for (const key of ['mc-mullions', 'mc-glazing', 'mc-trusses', 'mc-c101', 'mc-hangers', 'mc-counter', 'mc-apron']) {
      assert.equal(scene.getObjectByName(key)?.visible, true)
      assert.equal(opened.getObjectByName(key)?.visible, false)
    }
    const exhibit = scene.getObjectByName('mc-c101')!
    assert.equal(exhibit.userData.sourceModel, 'dragon-c101')
    assert.ok(new Box3().setFromObject(exhibit, true).min.y > 3.8)
    assert.equal(scene.getObjectByName('mc-glazing')?.userData.bays, 23)
    // Keep the reverse shot forward of the opaque projection wall even
    // on a tall phone, where fitting the width pulls the eye backwards.
    for (const [w, h] of [[286, 600], [358, 557], [980, 850], [1400, 840]]) {
      const shot = spacecraftShot(spec.id, 'coupling', false, w, h)
      const local = new Vector3(...shot.target).add(new Vector3(...shot.offset))
        .applyAxisAngle(new Vector3(0, 1, 0), .45).multiplyScalar(spec.height / 5.8)
      assert.ok(-local.z > -3.91 && -local.z < 8.24)
      assert.ok(local.y + spec.height / 2 > 1.63)
    }
    assert.equal(opened.getObjectByName('mc-projection')?.visible, true)
    assert.equal(inspectionPoseForView(spec.id, 'upper'), true)
    return
  }
  if (spec.id === 'flight16-earth') {
    assert.equal(scene.getObjectByName('earth-centre')?.userData.scaleDenominator, 1_000_000)
    const surface = scene.getObjectByName('earth-surface') as Mesh
    const graphic = scene.getObjectByName('earth-tracking-map') as Mesh
    const clouds = scene.getObjectByName('earth-clouds') as Mesh
    const size = new Box3().setFromObject(surface, true).getSize(new Vector3())
    assert.ok(Math.abs(size.x - 12.756274) < .012 && size.x > size.y)
    assert.ok(!Array.isArray(surface.material) && 'emissiveMap' in surface.material && surface.material.emissiveMap)
    assert.ok(!Array.isArray(surface.material) && 'roughnessMap' in surface.material)
    const map = surface.material.roughnessMap
    assert.ok(map instanceof DataTexture)
    const { data, width, height } = map.image
    assert.ok(data && data.length === width * height * 4)
    const roughness = (lon: number, lat: number) => {
      const x = Math.floor((lon+180)*width/360)
      const y = Math.floor((90-lat)*height/180)
      return data[4*(y*width+x)+1]
    }
    // Daylight Pacific, Australian interior and night Atlantic.
    assert.ok(roughness(155, 0) < 100)
    assert.ok(roughness(132, -25) > 200)
    assert.ok(roughness(-35, 0) > 190)
    assert.ok(!Array.isArray(clouds.material) && clouds.material.transparent)
    assert.ok(json.extensionsUsed.includes('KHR_materials_specular'))
    const marker = scene.getObjectByName('earth-position-marker')!
    assert.equal(marker.userData.elapsedSeconds, 47481)
    let badgeFaces = 0
    marker.traverse(part => {
      if (!(part instanceof Mesh) || part.material.name !== 'geo-beacon') return
      const { index, attributes } = part.geometry
      for (let i = 0; i < index.count; i += 3) {
        const [a, b, c] = [0, 1, 2].map(k => new Vector3().fromBufferAttribute(attributes.position, index.getX(i + k)))
        assert.ok(b.sub(a).cross(c.sub(a)).dot(a) > 0, 'Flight marker must face away from Earth')
        badgeFaces++
      }
    })
    assert.ok(badgeFaces >= 16)
    assert.equal(opened.getObjectByName('earth-realistic')?.visible, false)
    assert.equal(opened.getObjectByName('earth-graphic')?.visible, true)
    assert.equal(inspectionPoseForView(spec.id, 'ring'), true)
    assert.equal(inspectionPoseForView(spec.id, 'fins'), false)
    for (const mesh of [surface, clouds, graphic]) {
      const uv = mesh.geometry.getAttribute('uv')
      const idx = mesh.geometry.index!
      for (let i = 0; i < idx.count; i += 3) {
        const u = [0, 1, 2].map(n => uv.getX(idx.getX(i + n)))
        assert.ok(Math.max(...u) - Math.min(...u) < .006, 'Each longitude seam triangle stays on one side')
      }
    }
    return
  }
  if (spec.id === 'flight16-webcast-studio') {
    assert.equal(scene.getObjectByName('air-anchor')?.userData.laptops, 1)
    assert.equal(scene.getObjectByName('air-keycaps')?.userData.keys, 78)
    assert.equal(scene.getObjectByName('air-seams')?.userData.glazing, 10)
    assert.equal(scene.getObjectByName('air-edits')?.userData.chairs, 14)
    assert.ok(scene.getObjectByName('air-lens-stack'))
    assert.ok(scene.getObjectByName('air-emblem'))
    assert.equal(opened.getObjectByName('air-booth')?.visible, false)
    assert.equal(opened.getObjectByName('air-stage')?.visible, true)
    assert.equal(inspectionPoseForView(spec.id, 'upper'), false)
    assert.equal(inspectionPoseForView(spec.id, 'fins'), true)
    // Guard the broadcast framing against putting the eye behind the prop camera.
    for (const [w, h] of [[286, 600], [358, 557], [980, 850]]) {
      const shot = spacecraftShot(spec.id, 'upper', false, w, h)
      const eye = new Vector3(...shot.target).add(new Vector3(...shot.offset))
      eye.applyMatrix4(new Matrix4().makeRotationY(.45)).multiplyScalar(spec.height / 5.8)
      assert.ok(eye.z > 1 && eye.z < 4)
    }
    return
  }
  if (spec.id === 'starbase-raptor-gallery') {
    assert.equal(scene.getObjectByName('air-anchor')?.userData.laptops, 2)
    assert.ok(scene.getObjectByName('eg-glass-orb'))
    assert.equal(opened.getObjectByName('eg-gallery')?.visible, false)
    assert.equal(opened.getObjectByName('eg-presenters')?.visible, false)
    assert.equal(inspectionPoseForView(spec.id, 'engines'), true)
    assert.equal(inspectionPoseForView(spec.id, 'upper'), false)
    const deck = scene.getObjectByName('eg-platform')!.userData.plinthMetres
    for (const n of [1, 2, 3]) {
      const motor = scene.getObjectByName('eg-exhibit-' + n)!
      const posed = opened.getObjectByName(motor.name)!
      assert.equal(motor.userData.generation, n)
      const live = new Box3().setFromObject(motor, true)
      const line = new Box3().setFromObject(posed, true)
      assert.ok(Math.abs(live.min.y - deck) < .001 && Math.abs(line.min.y) < .001)
      assert.ok(Math.abs(posed.position.x - (n - 2) * 1.66) < .001 && Math.abs(posed.position.z) < .001)
      assert.ok(Math.abs(posed.quaternion.w - 1) < 1e-5)
      assert.equal(!!motor.getObjectByName('eg-loom-' + n), n !== 3)
      if (n === 1) continue
      const label = motor.getObjectByName('eg-reference-number-' + n)!
      assert.equal(label.userData.referenceNumber, n === 2 ? '569' : '1')
      assert.ok(Math.abs(label.position.z + .009) < .0001)
      assert.ok(Math.abs(posed.getObjectByName(label.name)!.position.z) < .0001)
    }
    return
  }
  if (spec.id === 'starship-hls') {
    assert.equal(control?.view, 'tiles')
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const lander = scene.getObjectByName('lander')!
    assert.equal(lander.getObjectByName('split-crew-windows')!.userData.windows, 10)
    for (const engines of ['raptor-ship', 'rvac-ship']) {
      const group = lander.getObjectByName(engines)!
      assert.equal(group.userData.engineCount, 3)
      assert.ok(new Box3().setFromObject(group, true).min.y > 1.95)
    }
    for (let i = 1; i <= 4; i++) {
      const pad = new Box3().setFromObject(lander.getObjectByName('lunar-leg-' + i)!, true)
      assert.ok(Math.abs(pad.min.y) < .001 && pad.max.y > 9.4)
      assert.ok(Math.max(Math.abs(pad.min.x), Math.abs(pad.max.x)) > 7)
    }
    // Width samples from the NASA front illustration, scaled to the 9 m barrel.
    for (const [y, diameter] of [[51.5, 1.38], [48, 5.05], [45, 7.36], [42, 8.76]]) {
      const hit = new Raycaster(new Vector3(5, y, 0), new Vector3(-1, 0, 0))
        .intersectObject(lander.getObjectByName('lunar-shell')!)[0]
      assert.ok(Math.abs(2 * hit.point.x - diameter) < .055)
    }
    // Each triplet is recessed into the hull. A painted black oval would fail.
    for (let i = 0; i < 6; i++) for (const slot of [-1, 0, 1]) {
      const a = (i + .5) * Math.PI / 3 + slot * .911 / 4.5
      const radial = new Vector3(Math.sin(a), 0, Math.cos(a))
      const from = radial.clone().multiplyScalar(5).setY(32.485)
      const hit = new Raycaster(from, radial.negate()).intersectObject(lander)[0]
      assert.ok(hit.distance > .81 && hit.distance < .94)
    }
    for (const [pose, y] of [[scene, .18], [opened, 35.1]] as const) {
      const car = new Box3().setFromObject(pose.getObjectByName('lift-car')!, true)
      const lines = new Box3().setFromObject(pose.getObjectByName('hoist-lines')!, true)
      assert.ok(Math.abs(car.min.y - y) < .005)
      assert.ok(Math.abs(lines.max.y - 38.28) < .001)
      assert.ok(lines.min.y < car.max.y && lines.min.y > car.max.y - .045)
      assert.ok(car.min.z > 4.67)
    }
    return
  }
  if (spec.id === 'starhopper') {
    assert.equal(control, null)
    const root = scene.getObjectByName('starhopper')!
    const legs = root.children.filter(n => n.userData.articulation === 'fixed-leg')
    assert.equal(legs.length, 3)
    for (const leg of legs) {
      const pad = new Box3().setFromObject(leg, true)
      assert.ok(Math.abs(pad.min.y) < .001 && pad.max.y > 14)
    }
    const motor = root.getObjectByName('raptor-hopper')!
    assert.equal(motor.userData.engineCount, 1)
    assert.ok(new Box3().setFromObject(motor, true).min.y > 3.3)
    const shell = new Box3().setFromObject(root.getObjectByName('rolled-sheet-jacket')!, true)
    const { x, z } = shell.getSize(new Vector3())
    for (const diameter of [x, z]) assert.ok(Math.abs(diameter - 9) < .07)
    for (const part of ['fluted-dome','crown-bottles','access-cover-and-riser','hopper-thrust-frame']) {
      assert.ok(root.getObjectByName(part), part)
    }
    return
  }
  if (spec.id === 'starhopper-nose') {
    assert.equal(control, null)
    assert.ok(!scene.getObjectByName('crown-bottles'))
    const root = scene.getObjectByName('starhopper-nose')!
    const legs = root.children.filter(n => n.userData.articulation === 'fixed-leg')
    assert.equal(legs.length, 3)
    for (const leg of legs) {
      const b = new Box3().setFromObject(leg, true)
      assert.ok(Math.abs(b.min.y) < .001 && b.max.y > 17)
    }
    const motors = root.getObjectByName('ground-raptors')!.children
    assert.equal(motors.length, 3)
    const offsets = motors.map(m => new Box3().setFromObject(m, true).getCenter(new Vector3()).x).sort((a,b) => a-b)
    assert.ok(offsets[0] < -1.6 && Math.abs(offsets[1]) < .1 && offsets[2] > 1.6)
    const nose = new Box3().setFromObject(root.getObjectByName('tall-rolled-nose')!, true)
    assert.ok(nose.min.y < 15.56 && Math.abs(nose.max.y - 39) < .001)
    assert.ok(new Box3().setFromObject(root.getObjectByName('hopper-us-flag')!, true).min.y > 20.8)
    return
  }
  if (spec.id === 'starship-mk1') {
    assert.equal(control, null)
    assert.equal(record.hullTiles, 0)
    const bay = scene.getObjectByName('prototype-bay')!
    assert.equal(bay.getObjectByName('raptor-ship')!.children.length, 3)
    assert.equal(bay.children.filter(n => n.name.startsWith('skirt-web-')).length, 12)
    const aft = ['aft-left', 'aft-right'].map(name => new Box3().setFromObject(scene.getObjectByName(name)!, true))
    assert.ok(aft[0].min.x < -8.8 && aft[1].max.x > 8.8 && Math.abs(aft[0].min.x + aft[1].max.x) < .02)
    for (const side of ['left','right']) {
      const fore = new Box3().setFromObject(scene.getObjectByName('canard-' + side)!, true)
      assert.ok(fore.min.y > 36 && fore.max.y < 49)
    }
    assert.ok(scene.getObjectByName('two-port-cover'))
    return
  }
  if (spec.id === 'starship-sn6') {
    const marks = new Box3().setFromObject(scene.getObjectByName('blue-corner-marks')!, true)
    assert.ok(marks.min.y > 23.39 && marks.max.y < 24.1)
    const bottles = new Box3().setFromObject(scene.getObjectByName('sn6-external-racks')!, true)
    assert.ok(bottles.min.x < -4.99 && bottles.max.x > 4.53)
    assert.ok(scene.getObjectByName('sn6-dome') && !scene.getObjectByName('sn5-barrel'))
    const bounds = (name: string) => new Box3().setFromObject(scene.getObjectByName(name)!, true)
    assert.ok(bounds('sn6-shoulder-equipment').max.y < bounds('sn6-plinth').min.y)
    assert.ok(bounds('sn6-plinth').intersectsBox(bounds('mass-simulator')))
    assert.ok(bounds('mass-simulator').getSize(new Vector3()).x < 2.6)
  }
  if (spec.id === 'starship-sn5' || spec.id === 'starship-sn6') {
    const engineName = spec.id === 'starship-sn5' ? 'sn5-raptor' : 'sn6-raptor'
    assert.equal(control?.view, 'legs')
    const engine = scene.getObjectByName(engineName)!
    assert.equal(engine.children.length, 1)
    const motor = new Box3().setFromObject(engine, true)
    assert.ok(motor.min.y > .72 && motor.getCenter(new Vector3()).x > .85)
    assert.ok(motor.equals(new Box3().setFromObject(opened.getObjectByName(engineName)!, true)))
    const block = new Box3().setFromObject(scene.getObjectByName('mass-simulator')!, true)
    assert.ok(block.min.y > 28.5 && Math.abs(block.max.y - 30) < .001)
    for (let index = 1; index <= 6; index++) {
      const name = 'landing-strut-' + index
      const before = new Box3().setFromObject(scene.getObjectByName(name)!, true)
      const after = new Box3().setFromObject(opened.getObjectByName(name)!, true)
      assert.ok(Math.abs(before.min.y) < .0001)
      assert.ok(after.min.y > .715 && after.max.y < 3.47)
      const centre = after.getCenter(new Vector3())
      assert.ok(Math.hypot(centre.x, centre.z) < 4)
      const leg = opened.getObjectByName(name)!
      const vertex = new Vector3()
      leg.traverse(part => {
        if (!(part instanceof Mesh)) return
        const points = part.geometry.attributes.position
        for (let k = 0; k < points.count; k++) {
          vertex.fromBufferAttribute(points,k).applyMatrix4(part.matrixWorld)
          assert.ok(Math.hypot(vertex.x, vertex.z) < 4.18, 'The pad must clear the innermost stiffener')
        }
      })
    }
    return
  }
  if (spec.id === 'starship-sn11') {
    const tall = new Box3().setFromObject(scene.getObjectByName('sn11-tall-field')!, true)
    const size = tall.getSize(new Vector3())
    assert.ok(size.y > 4.41 && size.x < 3.87 && size.x > 3.6)
    const trial = new Box3().setFromObject(scene.getObjectByName('sn11-shoulder')!, true)
    assert.ok(trial.min.y > 33.8 && trial.max.y < 35)
    assert.ok(scene.getObjectByName('sn11-crown-and-access-covers'))
  }
  if (spec.id === 'starship-sn9') {
    const mounts = scene.getObjectByName('bare-retainers')!
    assert.equal(mounts.userData.mountCount, 1078)
    const pins = new Box3().setFromObject(mounts, true)
    const sample = new Box3().setFromObject(scene.getObjectByName('sn9-belt')!, true)
    assert.ok(pins.min.y > sample.max.y + 2.8 && pins.max.y < 24.6)
    const size = sample.getSize(new Vector3())
    assert.ok(size.x > 2.52 && size.y < 1.65)
  }
  if ('foldingFlaps' in spec && spec.id !== 'starship-sn15') {
    const { patches, expected } = {
      'starship-sn8': { patches: ['sn8-test-coupon'], expected: 11 },
      'starship-sn9': { patches: ['sn9-belt'], expected: 73 },
      'starship-sn11': { patches: ['sn11-tall-field','sn11-shoulder','sn11-tank','sn11-aft','sn11-lip'], expected: 384 },
      'starship-sn10': { patches: ['sn10-main-patch', 'sn10-lower-coupon', 'sn10-skirt-upper', 'sn10-skirt-lower'], expected: 238 },
    }[spec.id]
    let count = 0
    for (const name of patches) {
      const patch = scene.getObjectByName(name)!
      count += patch.userData.tileCount
      let tileVertices = 0
      const vertex = new Vector3()
      patch.traverse(part => {
        if (!(part instanceof Mesh) || !/^test-/.test(part.material.name)) return
        const points = part.geometry.attributes.position
        tileVertices += points.count
        for (let k = 0; k < points.count; k++) {
          vertex.fromBufferAttribute(points,k).applyMatrix4(part.matrixWorld)
          const radius = Math.hypot(vertex.x, vertex.z)
          assert.ok(radius > 4.54 && radius < 4.6, 'The tile faces should follow the cylindrical substrate')
        }
      })
      assert.ok(tileVertices >= 6 * patch.userData.tileCount, 'Verify actual tile vertices on each test patch')
    }
    assert.equal(count, expected)
    assert.equal(record.hullTiles, count)
  }
  if (spec.id === 'starship-sn15') {
    assert.equal(record.hullTiles, 853)
    const field = (name: string) => scene.getObjectByName('sn15-' + name)!
    assert.equal(field('upper-field').userData.tileCount, 333)
    assert.equal(field('lower-field').userData.tileCount, 465)
    const upper = new Box3().setFromObject(field('upper-field'), true)
    const lower = new Box3().setFromObject(field('lower-field'), true)
    assert.ok(upper.max.x < lower.max.x - 2 && Math.abs(upper.min.x - lower.min.x) < .1)
    // Adjacent staggered rows interlock by half a hexagon radius. Exclude
    // the fasteners and the wider backing strip from this measurement.
    const faces = (name: string) => {
      const faces = new Box3()
      field(name).traverse(child => {
        if (child instanceof Mesh && /^test-/.test(child.material.name)) faces.expandByObject(child, true)
      })
      return faces
    }
    const overlap = faces('lower-field').max.y - faces('upper-field').min.y
    assert.ok(Math.abs(overlap - .25 / Math.sqrt(3) * (2 * .979 - 1.5)) < .001)
    assert.ok(scene.getObjectByName('starlink-antenna-and-stiffeners'))
    for (const [label, side] of [['fore', 'forward'], ['aft', 'rear']]) {
      const name = label + '-tile-sample'
      const sample = scene.getObjectByName(name)!, folded = opened.getObjectByName(name)!
      assert.equal(sample.userData.tileCount, 12)
      assert.equal(sample.parent?.name, side + '-flap-right')
      assert.deepEqual(sample.position.toArray(), folded.position.toArray())
      const center = (object: typeof sample) => new Box3().setFromObject(object,true).getCenter(new Vector3())
      assert.ok(center(sample).distanceTo(center(folded)) > .9)
    }
  }
  if ('foldingFlaps' in spec) {
    assert.equal(control?.view, spec.id === 'starship-sn9' ? 'full' : 'legs')
    for (const [mode] of inspectionViews(spec.id)) {
      if (spec.id === 'starship-sn9' && ['full', 'fins', 'legs'].includes(mode)) {
        const shot = spacecraftShot(spec.id, mode, true, 785, 625)
        assert.ok(mode === 'full' ? shot.offset[2] < 0 : shot.offset[0] > 1)
        continue
      }
      assert.deepEqual(spacecraftShot(spec.id, mode, false, 785, 625), spacecraftShot(spec.id, mode, true, 785, 625))
    }
    const engines = scene.getObjectByName('raptor-ship')!
    assert.equal(engines.children.length, 3)
    assert.ok(new Box3().setFromObject(engines, true).equals(new Box3().setFromObject(opened.getObjectByName('raptor-ship')!, true)))
    for (let i = 1; i <= 6; i++) {
      const leg = new Box3().setFromObject(scene.getObjectByName('landing-strut-' + i)!, true)
      if (spec.id === 'starship-sn15') assert.ok(Math.abs(leg.min.y) < .001 && leg.max.y < 1.65)
      else assert.ok(leg.min.y > .55 && leg.max.y < 2.45)
    }
    for (const side of ['left', 'right']) for (const end of ['forward','rear']) {
      const part = end + '-flap-' + side
      const before = scene.getObjectByName(part)!, after = opened.getObjectByName(part)!
      const extent = (n: typeof before) => new Box3().setFromObject(n, true).getSize(new Vector3())
      const v = new Vector3(0, 1, 0).applyQuaternion(before.quaternion)
      assert.ok((Math.abs(v.x) > .15) === (end === 'forward'))
      assert.ok(v.distanceTo(new Vector3(0, 1, 0).applyQuaternion(after.quaternion)) < .00001)
      assert.ok(before.position.distanceTo(after.position) < .00001)
      if (spec.id === 'starship-sn9' && part === 'rear-flap-left') assert.ok(before.matrixWorld.equals(after.matrixWorld))
      else assert.ok(extent(after).x < extent(before).x - .35 && extent(after).z > 1.3)
    }
    return
  }
  if (spec.id === 'f9r-dev1') {
    assert.equal(control?.view, 'fins')
    assert.ok(!scene.getObjectByName('second-stage'))
    assert.equal(scene.getObjectByName('merlin-1d')!.children.length, 3)
    for (let i=1; i<=4; i++) {
      const leg = 'test-leg-' + i, fin = 'grid-fin-' + i
      const box = new Box3().setFromObject(opened.getObjectByName(leg)!, true)
      assert.ok(Math.abs(box.min.y) < .001)
      assert.ok(box.equals(new Box3().setFromObject(scene.getObjectByName(leg)!, true)))
      const stowed = new Box3().setFromObject(scene.getObjectByName(fin)!, true)
      const deployed = new Box3().setFromObject(opened.getObjectByName(fin)!, true)
      assert.ok(stowed.min.y < 41 && deployed.min.y > 42 && deployed.max.y < 42.9)
      const center = deployed.getCenter(new Vector3())
      assert.ok(Math.hypot(center.x, center.z) > 2.86)
    }
    return
  }
  if (spec.id === 'grasshopper') {
    assert.ok(!inspectionControl(spec.id) && !scene.getObjectByName('second-stage'))
    const legs = scene.getObjectByName('test-article')!.children.filter(o => o.userData.articulation === 'fixed-leg')
    assert.equal(legs.length, 4)
    const pads = legs.map(leg => new Box3().setFromObject(leg, true))
    assert.ok(pads.every(b => Math.abs(b.min.y) < .0001))
    assert.ok(pads.every(b => Math.max(Math.abs(b.max.x),Math.abs(b.min.x)) > 6))
    const engine = scene.getObjectByName('hopper-merlin')!
    assert.ok(new Box3().setFromObject(engine, true).min.y > 1.24)
    for (const name of ['hopper-tank','hopper-wordmark','double-bottle-rack','blue-support-cage','dark-nozzle-jacket','exposed-vertical-line']) assert.ok(scene.getObjectByName(name),name)
    return
  }
  if (spec.id === 'falcon-1' || spec.id === 'falcon-1e') {
    const extended = spec.id === 'falcon-1e'
    const first = scene.getObjectByName('first-stage')!
    const upper = scene.getObjectByName('second-stage')!
    assert.ok(first.getObjectByName('merlin-1c') && upper.getObjectByName('kestrel'))
    assert.ok(first.getObjectByName('composite-interstage'))
    assert.ok(!first.getObjectByName('landing-leg-1'))
    for (const petal of ['fairing-left','fairing-right']) assert.ok(scene.getObjectByName(petal))
    const shell = new Box3().setFromObject(scene.getObjectByName('fairing-left')!, true)
    assert.ok(Math.abs(shell.max.y - shell.min.y - (extended ? 4.4 : 3.5)) < .01)
    assert.ok(Math.abs(shell.max.z - shell.min.z - (extended ? 1.7 : 1.52)) < .02)
    assert.ok(Math.abs(new Box3().setFromObject(first, true).max.y - (extended ? 20.321 : 15.121)) < .03)
    assert.equal(Boolean(first.getObjectByName('splayed-mounts')), extended)
    assert.equal(Boolean(first.getObjectByName('early-horizontal-wordmark')), !extended)
    assert.ok(Math.abs(new Box3().setFromObject(scene, true).max.y - (extended ? 27.4 : 21.3)) < .001)
    return
  }
  if (spec.id === 'falcon-9') {
    assert.ok(Math.abs(bounds.getSize(new Vector3()).x - 5.2) < .01, 'Standard payload shell diameter')
    const fairing = new Box3().setFromObject(scene.getObjectByName('fairing-left')!, true)
    assert.ok(Math.abs(fairing.max.y - fairing.min.y - 13.1) < .01)
    for (const name of ['block-5-tanks-and-skirt','conformal-flight-markings','octaweb','vacuum-suspension']) {
      assert.ok(scene.getObjectByName(name), name)
    }
    const motors = scene.getObjectByName('merlin-1d')!.children
    const centers = motors.map(m => m.getWorldPosition(new Vector3()))
    assert.equal(centers.filter(p => p.length() < .01).length, 1)
    for (const [i,a] of centers.entries()) for (const b of centers.slice(i+1)) {
      assert.ok(a.distanceTo(b) > .894, 'Adjacent sea-level nozzle lips cannot overlap')
    }
    for (const name of ['first-stage', 'second-stage', 'fairing-left', 'fairing-right', 'merlin-vacuum']) assert.ok(scene.getObjectByName(name), name)
    assert.equal(scene.getObjectByName('merlin-1d')!.children.length, 9)
    for (let i = 1; i <= 4; i++) {
      assert.ok(scene.getObjectByName(`grid-fin-${i}`))
      assert.ok(scene.getObjectByName(`landing-leg-${i}`))
    }
  } else if (spec.id === 'falcon-9-ft') {
    const first = scene.getObjectByName('first-stage')!
    assert.equal(first.getObjectByName('merlin-1d')!.children.length, 9)
    assert.ok(first.getObjectByName('polished-b1019-clamp'))
    assert.ok(Math.abs(new Box3().setFromObject(first, true).max.y - 47.48) < .05)
    for (let i=1; i<=4; i++) {
      const fin = first.getObjectByName('grid-fin-' + i)!
      const limit = new Box3().setFromObject(fin, true)
      assert.equal(fin.userData.articulation, 'grid-fin')
      assert.ok(limit.min.y < fin.position.y - 1.48 && limit.max.y < fin.position.y + .22)
      assert.equal(first.getObjectByName('landing-leg-' + i)!.userData.articulation, 'landing-leg')
      assert.equal(first.getObjectByName('leg-brace-' + i)!.userData.articulation, 'leg-brace')
    }
    for (const side of ['left','right']) {
      const cover = scene.getObjectByName('fairing-' + side)!
      assert.ok(cover.children.some(child => child.name.startsWith('orbcomm-og2')))
      assert.ok(Math.abs(new Box3().setFromObject(cover, true).max.y - 69.8) < .002)
    }
  } else if (spec.id === 'falcon-9-v1-1') {
    const array = scene.getObjectByName('merlin-1d')!
    assert.equal(array.children.length, 9)
    assert.equal(array.children.filter(m => m.position.length() < .01).length, 1)
    assert.equal(array.children.filter(m => Math.abs(m.position.length() - 1.197) < .01).length, 8)
    const first = scene.getObjectByName('first-stage')!
    assert.ok(first.getObjectByName('pale-octaweb-skirt') && first.getObjectByName('early-octaweb-interstage'))
    assert.ok(!first.getObjectByName('grid-fin-1') && !first.getObjectByName('landing-leg-1'))
    for (const side of ['left','right']) {
      const cover = scene.getObjectByName('fairing-' + side)!
      const limits = new Box3().setFromObject(cover, true)
      assert.equal(cover.userData.seamStations, 14)
      assert.ok(Math.abs(limits.max.y - 68.4) < .001 && Math.abs(limits.min.y - 55.3) < .01)
      // Measure the nominal shell diameter separately from the proud latches.
      const barrel = new Box3()
      cover.traverse(part => {
        if (part instanceof Mesh && part.material.name === 'enamel') barrel.expandByObject(part, true)
      })
      assert.ok(Math.abs(barrel.max.z - barrel.min.z - 5.2) < .001)
      const latchSpan = limits.max.z - limits.min.z
      assert.ok(latchSpan > 5.2 && latchSpan < 5.25)
      assert.ok(cover.children.some(child => child.name.startsWith('cassiope-graphics')))
    }
  } else if (spec.id === 'falcon-9-v1-0') {
    const engines = scene.getObjectByName('merlin-1c')!.children
    assert.equal(engines.length, 9)
    const footprint = new Set(engines.map(e => [e.position.x, e.position.z].map(t => t.toFixed(3)).join(',')))
    for (const x of [-1.077, 0, 1.077]) for (const z of [-1.077, 0, 1.077]) {
      assert.ok(footprint.has(x.toFixed(3) + ',' + z.toFixed(3)), 'Square nine-engine arrangement')
    }
    // A front elevation hid an overlap between adjacent exhaust lips. Compare
    // their transformed centres at the small pipe outlets, not the main bells.
    const outlets = engines.map(e => e.localToWorld(new Vector3(.533, .553, .04)))
    for (const [i, point] of outlets.entries()) {
      assert.ok(outlets.slice(i + 1).every(other => other.distanceTo(point) > .16))
    }
    for (const part of ['white-interstage','square-thrust-fairings','merlin-vacuum','array-shroud-port',
      'array-shroud-starboard','dragon-capsule','unpressurized-trunk','nose-cover']) assert.ok(scene.getObjectByName(part),part)
    assert.ok(!scene.getObjectByName('fairing-left') && !scene.getObjectByName('landing-leg-1'))
    const vehicle = new Box3().setFromObject(scene.getObjectByName('dragon')!, true)
    assert.ok(Math.abs(vehicle.max.y - vehicle.min.y - 7.2) < .02)
  } else if (spec.id === 'falcon-9-air' || spec.id === 'falcon-9-air-dragon') {
    const dragon = spec.id === 'falcon-9-air-dragon'
    const first = scene.getObjectByName('first-stage')!
    const upper = scene.getObjectByName('second-stage')!
    const array = first.getObjectByName('merlin-1d')!
    assert.equal(array.children.length, dragon ? 5 : 4)
    assert.equal(array.children.filter(e => e.position.length() < .02).length, dragon ? 1 : 0)
    assert.equal(array.children.filter(e => e.position.length() > .9).length, 4)
    const wings = ['port-wing', 'starboard-wing'].map(n => new Box3().setFromObject(first.getObjectByName(n)!, true))
    assert.ok(wings[0].max.x < 0 && wings[1].min.x > 0)
    assert.ok(Math.abs(wings[0].min.x + wings[1].max.x) < .001 && wings[1].max.x > 6)
    assert.ok(first.getObjectByName('carrier-casing-and-contact-pads'))
    assert.ok(upper.getObjectByName(dragon ? 'dragon-adapter' : 'dark-payload-band'))
    const nozzle = new Box3().setFromObject(upper.getObjectByName('air-vacuum')!, true)
    assert.ok(nozzle.min.y + 5.4 > new Box3().setFromObject(first, true).max.y)
    if (dragon) {
      const vehicle = scene.getObjectByName('dragon')!
      for (const piece of ['nose-cover', 'dragon-capsule', 'smooth-demonstrator-trunk', 'stratolaunch-lettering', 'concept-port-surrounds']) {
        assert.ok(vehicle.getObjectByName(piece))
      }
      assert.ok(!scene.getObjectByName('fairing-left') && !vehicle.getObjectByName('array-shroud-port'))
      const adapter = new Box3().setFromObject(upper, true), craft = new Box3().setFromObject(vehicle, true)
      assert.ok(craft.min.y >= adapter.max.y && craft.min.y - adapter.max.y < .02)
    } else for (const side of ['left', 'right']) {
      assert.ok(scene.getObjectByName('fairing-' + side)!.children.some(o => o.name.startsWith('stratolaunch-lettering')))
    }
  } else if (spec.id === 'falcon-9-s5' || spec.id === 'falcon-9-s9') {
    const outboard = spec.id === 'falcon-9-s5' ? 5 : 9
    const cores = ['first-stage', 'side-booster-left', 'side-booster-right'].map(name => scene.getObjectByName(name)!)
    assert.deepEqual(cores.map(o => o.children.find(c => c.userData.engineCount)!.children.length), [9, outboard, outboard])
    const [main, left, right] = cores.map(o => new Box3().setFromObject(o, true))
    assert.ok(left.max.x < main.min.x && right.min.x > main.max.x, 'Separate couplers must clear each other')
    for (const cap of [left, right]) assert.ok(Math.abs(cap.max.y - 33) < .01)
    for (const side of cores.slice(1)) {
      assert.equal(side.children.some(o => o.name.startsWith('nine-engine-rail')), outboard === 9)
      const engines = side.children.find(c => c.userData.engineCount)!
      const grid = engines.children.map(e => [e.position.x, e.position.z].map(v => Math.round(v)).join(','))
      assert.equal(new Set(grid).size, outboard)
      for (const pos of ['1,0', '-1,0', '0,1', '0,-1']) assert.equal(grid.includes(pos), outboard === 9)
      assert.ok(side.children.some(o => o.name.startsWith('outboard-receiver')))
      assert.ok(side.children.some(o => o.name.startsWith('spun-auxiliary-nose')))
    }
    assert.ok(scene.getObjectByName('black-payload-collar'))
    assert.ok(scene.getObjectByName('second-stage')!.getObjectByName('merlin-1b-vacuum'))
  } else if (spec.id === 'falcon-5' || spec.id === 'falcon-9-2005' || spec.id === 'falcon-9-2005-wide') {
    const cluster = scene.getObjectByName('merlin-1b')!
    const nine = spec.id !== 'falcon-5'
    const wide = spec.id === 'falcon-9-2005-wide'
    assert.equal(cluster.children.length, nine ? 9 : 5)
    if (nine) {
      assert.ok(scene.getObjectByName('nine-engine-rail'))
      const distinct = new Set(cluster.children.map(e => [e.position.x, e.position.z].map(v => Math.round(v)).join(',')))
      for (const x of [-1,0,1]) for (const z of [-1,0,1]) assert.ok(distinct.has(x + ',' + z))
    }
    assert.equal(cluster.children.filter(m => m.position.length() < .01).length, 1)
    assert.ok(scene.getObjectByName('second-stage')!.getObjectByName('merlin-1b-vacuum'))
    assert.ok(scene.getObjectByName('composite-interstage'))
    const petal = new Box3().setFromObject(scene.getObjectByName('fairing-left')!, true)
    assert.equal(Boolean(scene.getObjectByName('black-payload-collar')), wide)
    assert.ok(Math.abs(petal.max.y - (wide ? 53 : 47)) < .001)
    assert.ok(Math.abs(petal.max.x - (wide ? 2.6 : 1.8)) < .02)
  } else if (spec.id === 'falcon-heavy') {
    const cores = ['center-core', 'side-booster-left', 'side-booster-right'].map(name => scene.getObjectByName(name)!)
    assert.ok(cores.every(Boolean), 'Three independently articulated cores must be exported')
    for (const core of cores) {
      const arrays: number[] = [], articulations: Record<string, number> = {}
      core.traverse(object => {
        if (object.userData.engineCount) arrays.push(object.userData.engineCount)
        const kind = object.userData.articulation
        if (kind) articulations[kind] = (articulations[kind] ?? 0) + 1
      })
      assert.deepEqual(arrays, [9])
      assert.equal(articulations['landing-leg'], 4)
      assert.equal(articulations['grid-fin'], 4)
      assert.equal(articulations['leg-brace'], 4)
      core.traverse(leg => {
        if (leg.userData.articulation !== 'landing-leg') return
        const folded = new Box3().setFromObject(leg, true)
        assert.ok(Math.max(core.position.x - folded.min.x, folded.max.x - core.position.x) < 2.11,
          'Folded hardware needs clearance between adjacent cores')
        const rotation = leg.quaternion.clone()
        leg.rotation.set(LEG_ANGLE, leg.userData.azimuth, 0, 'YXZ')
        const deployed = new Box3().setFromObject(leg, true)
        assert.ok(Math.abs(deployed.min.y + REST_HEIGHT - PAD_TOP) < .001, 'Each landing shoe meets the pad')
        leg.quaternion.copy(rotation)
      })
    }
    assert.ok(cores[0].getObjectByName('merlin-vacuum'))
    assert.ok(!cores[1].getObjectByName('merlin-vacuum'), 'Side boosters carry nosecones, not an upper stage')
    assert.equal(cores[1].userData.heightMetres, 47.8)
    assert.equal(cores[1].position.x, -cores[2].position.x)
    assert.ok(Math.abs(cores[2].position.x - cores[1].position.x + spec.diameter - 12.2) < .001)
    for (const [index, label] of ['left','right'].entries()) {
      const side = cores[index + 1]
      const bounds = new Box3().setFromObject(side, true)
      assert.ok(Math.abs(bounds.max.y - side.userData.heightMetres) < .001)
      for (const part of ['nosecone', 'release-lug']) assert.ok(side.getObjectByName(part + '-' + label))
      assert.ok(cores[0].getObjectByName('side-attachments-' + label))
    }
  } else if (spec.id === 'bfr-2018') {
    const booster = scene.getObjectByName('booster')!, ship = scene.getObjectByName('ship')!
    const first = booster.getObjectByName('raptor-booster')!
    const legs = ship.children.filter(piece => piece.name.startsWith('aft-leg-'))
    const upper = opened.getObjectByName('ship')!
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, first)
    assertFramed('coupling', true, upper.getObjectByName('raptor-ship')!, upper.getObjectByName('aft-bay-ring')!,
      ...upper.children.filter(piece => piece.name.startsWith('aft-leg-')))
    const body = new Box3().setFromObject(ship, true)
    assert.ok(Math.abs(body.getSize(new Vector3()).y - 55) < .035)
    assert.ok(Math.abs(new Box3().setFromObject(booster, true).max.y - 67.6) < .01)
    assert.equal(ship.position.y, 63)
    assert.equal(upper.position.y, 145)
    assert.equal(first.children.length, 31)
    assert.equal(legs.length, 3)
    assert.equal(legs.filter(leg => leg.userData.articulation === 'hinged').length, 2)
    assert.equal(legs.filter(leg => leg.userData.articulation === 'fixed').length, 1)
    const center = new Vector3()
    for (const leg of legs) {
      const shoe = leg.children.find(piece => piece.name.startsWith('landing-shoe'))!
      const point = shoe.getWorldPosition(new Vector3())
      assert.ok(Math.abs(Math.hypot(point.x, point.z) - 10.17) < .005)
      assert.ok(Math.abs(new Box3().setFromObject(shoe, true).min.y - 63) < .002)
      center.add(point)
    }
    assert.ok(center.setY(0).length() < .002)
    assert.equal(ship.children.filter(o => o.name.startsWith('forward-fin-')).length, 2)
    assert.equal(ship.children.filter(o => o.name.startsWith('aft-hatch-')).length, 12)
    assert.equal(ship.getObjectByName('cabin-glazing')!.userData.rows, 6)
    assert.equal(ship.getObjectByName('lunar-observation-canopy')!.userData.panels, 39)
    const motors = ship.getObjectByName('raptor-ship')!.children
    assert.equal(motors.length, 7)
    assert.ok(!ship.getObjectByName('rvac-ship'))
    for (const [i, bell] of motors.entries()) {
      const { x, z } = bell.position
      assert.ok(Math.abs(Math.hypot(x, z) - (i ? 1.781 : 0)) < .002)
      const hit = new Raycaster(new Vector3(x, 62.9, z), new Vector3(0, 1, 0)).intersectObject(ship)[0]
      assert.ok(hit.object.parent?.name.startsWith('sea-level-nozzle'))
    }
  } else if (spec.id === 'bfr-2017') {
    const booster = scene.getObjectByName('booster')!, ship = scene.getObjectByName('ship')!
    const first = booster.getObjectByName('raptor-booster')!
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    assertFramed('engines', false, first)
    assertFramed('coupling', true, opened.getObjectByName('raptor-ship')!, opened.getObjectByName('rvac-ship')!)
    assert.ok(Math.abs(new Box3().setFromObject(booster, true).max.y - 58) < .01)
    assert.equal(first.children.length, 31)
    for (const motor of first.children) {
      const { x, z } = motor.position
      const hit = new Raycaster(new Vector3(x, -.5, z), new Vector3(0, 1, 0), 0, 3).intersectObject(booster)[0]
      assert.ok(hit.distance > 2 && hit.object.parent?.name.startsWith('sea-level-nozzle'))
    }
    assert.equal(booster.children.filter(o => o.name.startsWith('aft-chine-')).length, 4)
    assert.equal(ship.position.y, 58)
    assert.equal(opened.getObjectByName('ship')!.position.y, 120)
    assert.equal(ship.getObjectByName('cabin-glazing')!.userData.rows, 5)
    const hull = ship.getObjectByName('continuous-delta-wing')!
    const size = new Box3().setFromObject(hull, true).getSize(new Vector3())
    assert.ok(Math.abs(size.y - 48) < .05 && Math.abs(size.z - 9) < .08 && size.x > 13.5 && size.x < 14.1)
    const inner = ship.getObjectByName('raptor-ship')!.children
    const outer = ship.getObjectByName('rvac-ship')!.children
    assert.equal(inner.length, 2)
    assert.equal(outer.length, 4)
    for (const bell of inner) assert.ok(Math.abs(bell.position.x) < .001 && Math.abs(bell.position.z) > .7)
    for (const bell of outer) assert.ok(Math.abs(bell.position.x) > 1.8 && Math.abs(bell.position.z) > 1.8)
    for (const bell of [...inner, ...outer]) {
      const { x, z } = bell.position
      const hit = new Raycaster(new Vector3(x, 57.9, z), new Vector3(0, 1, 0)).intersectObject(ship)[0]
      assert.ok(hit.object.parent?.name.includes('nozzle') || hit.object.parent?.name.includes('vacuum-extension'))
    }
  } else if (spec.id === 'its-2016') {
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const ring = scene.getObjectByName('raptor-booster')!
    assertFramed('engines', false, ring)
    assertFramed('coupling', true, opened.getObjectByName('raptor-ship')!, opened.getObjectByName('rvac-ship')!)
    const booster = scene.getObjectByName('booster')!, ship = scene.getObjectByName('ship')!
    const shell = new Box3().setFromObject(ship.getObjectByName('winged-composite-shell')!, true)
    assert.ok(Math.abs(shell.getSize(new Vector3()).x - 17) < .01)
    const top = new Box3().setFromObject(booster, true).max.y
    const bells = new Box3().setFromObject(ship, true)
    assert.ok(Math.abs(top - 77.5) < .01 && Math.abs(top - bells.min.y - 5) < .01)
    assert.ok(Math.abs(bells.getSize(new Vector3()).y - 49.5) < .04)
    assert.equal(ship.getObjectByName('passenger-windows')!.userData.rows, 4)
    assert.ok(ship.getObjectByName('triangular-observation-deck'))
    assert.equal(ship.getObjectByName('raptor-ship')!.children.length, 3)
    assert.equal(ship.getObjectByName('rvac-ship')!.children.length, 6)
    assert.equal(booster.children.filter(o => o.name.startsWith('base-fairing-')).length, 3)
    assert.equal(booster.children.filter(o => o.userData.articulation === 'diamond-grid').length, 4)
    for (let i = 1; i <= 4; i++) {
      const part = 'return-fin-' + i
      const before = scene.getObjectByName(part)!, after = opened.getObjectByName(part)!
      assert.ok(before.position.equals(after.position))
      assert.ok(new Box3().setFromObject(before, true).min.y < 60.2)
      const deployed = new Box3().setFromObject(after, true)
      assert.ok(deployed.min.y > 66.4 && deployed.max.y < 67.01)
      assert.ok(deployed.getCenter(new Vector3()).setY(0).length() > 9.4)
    }
    assert.equal(ring.children.length, 42)
    for (const [i, engine] of ring.children.entries()) {
      const { x, z } = engine.position
      const radius = i < 21 ? 5.112 : i < 35 ? 3.537 : i < 41 ? 1.523 : 0
      assert.ok(Math.abs(Math.hypot(x, z) - radius) < .001)
      // The three external covers must leave all the bell throats visible.
      const hit = new Raycaster(new Vector3(x, -.5, z), new Vector3(0, 1, 0), 0, 3)
        .intersectObject(booster)[0]
      assert.ok(hit.distance > 2.4 && hit.object.parent?.name.startsWith('sea-level-nozzle'))
    }
  } else if (spec.id === 'super-heavy') {
    assert.equal(control?.view, 'fins')
    assert.ok(!scene.getObjectByName('ship') && !scene.getObjectByName('hotstage'))
    assertFramed('full', false, scene)
    assertFramed('full', true, opened)
    const array = scene.getObjectByName('raptor-booster')!
    assertFramed('engines', false, array)
    assert.equal(array.children.length, 33)
    const oval = array.children.filter(engine => {
      const part = engine.children[0].children.find(mesh => mesh.name.startsWith('sea-level-nozzle'))!
      assert.equal(Boolean(part.userData.ovalLip), part.scale.x / part.scale.z > 1.09)
      return part.userData.ovalLip
    })
    assert.equal(oval.length, 3)
    assert.ok(oval.every(o => Math.hypot(o.position.x, o.position.z) > 3.7))
    const body = scene.getObjectByName('streaked-steel-rings') as Mesh
    const color = body.geometry.getAttribute('color')
    assert.equal(color.count, body.geometry.attributes.position.count)
    const meanTint = (lo: number, hi: number) => {
      let tone = 0, samples = 0
      for (let i = 0; i < color.count; i++) {
        const y = body.geometry.attributes.position.getY(i)
        if (y >= lo && y < hi) {
          tone += color.getX(i)
          samples++
        }
      }
      return tone / samples
    }
    assert.ok(meanTint(8, 60) - meanTint(0, 8) > .14)
    for (const number of ['340', '321']) assert.ok(scene.getObjectByName('skirt-stencil-' + number))
    const booster = scene.getObjectByName('booster')!
    assert.ok(booster.getObjectByName('exposed-upper-dome'))
    assert.equal(booster.children.filter(piece => piece.name.startsWith('skirt-fairing-')).length, 20)
    assert.equal(booster.children.filter(piece => piece.userData.openedSkin).length, 1)
    for (let i = 1; i <= 4; i++) {
      const name = 'booster-grid-fin-' + i
      const a = scene.getObjectByName(name)!, b = opened.getObjectByName(name)!
      assert.ok(!a.matrixWorld.equals(b.matrixWorld))
      assert.ok(a.getWorldPosition(new Vector3()).distanceTo(b.getWorldPosition(new Vector3())) < 1e-6)
    }
    for (const name of ['catch-pin-port','catch-pin-starboard','exposed-upper-dome']) {
      assert.ok(scene.getObjectByName(name)!.matrixWorld.equals(opened.getObjectByName(name)!.matrixWorld))
    }
  } else {
    const fitCheck = spec.id === 'starship-420'
    const v3 = spec.id === 'starship-v3'
    for (const name of ['booster', 'ship', 'heat-shield']) assert.ok(scene.getObjectByName(name), name)
    const engines = scene.getObjectByName('raptor-booster')!.children
    assert.equal(engines.length, fitCheck ? 29 : 33)
    engines.forEach((engine, index) => {
      assert.equal(engine.name, 'raptor-booster-' + String(index + 1).padStart(2, '0'))
      const { x, z } = engine.position
      const radius = v3
        ? index < 20 ? 4.369 : index < 30 ? 2.541 : .926
        : fitCheck
        ? index < 20 ? 3.84 : index < 28 ? 1.91 : 0
        : index < 20 ? 3.78 : index < 30 ? 2.22 : .76
      assert.ok(Math.abs(Math.hypot(x,z) - radius) < .001)
      if (v3) {
        assert.equal(engine.userData.outerFixed, index < 20)
        assert.equal(engine.userData.generation, 3)
        assert.ok(Math.abs(engine.position.y - (index < 20 ? .247 : index < 30 ? .068 : 0)) < .001)
      }
      for (const other of engines.slice(index + 1)) assert.ok(engine.position.distanceTo(other.position) > (v3 ? 1.19 : 1.11))
    })
    assert.equal(scene.getObjectByName('raptor-ship')!.children.length, 3)
    assert.equal(scene.getObjectByName('rvac-ship')!.children.length, 3)
    const shield = scene.getObjectByName('heat-shield')!
    assert.ok(shield.userData.tileCount > 9000)
    let faces = 0
    shield.traverse(child => {
      if (child instanceof Mesh && /^tile-[0-3]$/.test(child.material.name) &&
          !child.parent?.name.startsWith('thermal-blanket')) faces += child.geometry.index.count / 3
    })
    assert.equal(faces, shield.userData.tileCount * 4, 'Each six-sided tile has four triangles on its top face')
    assert.equal(manifest[spec.id].hullTiles, shield.userData.tileCount)
    const ship = scene.getObjectByName('ship')!
    if (v3) {
      assert.ok(Math.abs(ship.position.y - 72.3) < .001)
      assert.ok(Math.abs(opened.getObjectByName('ship')!.position.y - 96.3) < .001)
      const booster = scene.getObjectByName('booster')!
      const crown = booster.getObjectByName('integral-interstage')!
      assert.ok(!scene.getObjectByName('hotstage') && !scene.getObjectByName('catch-pin-port'))
      assert.equal(crown.children.reduce((n, c) => n + (c.userData.braces ?? 0), 0), 40)
      const limits = new Box3().setFromObject(crown, true)
      assert.ok(Math.abs(limits.max.y - ship.position.y) < .001)
      assert.ok(limits.equals(new Box3().setFromObject(opened.getObjectByName('integral-interstage')!, true)))
      // Pass through the actual open V, then meet the dome below the rim.
      for (let j = 0; j < 20; j++) {
        const a = Math.PI * j / 10
        const n = new Vector3(Math.sin(a), 0, Math.cos(a))
        const ray = new Raycaster(n.clone().multiplyScalar(5.2).setY(70.51), n.negate(), 0, 3)
        const hit = ray.intersectObject(crown, true)[0]
        assert.ok(hit && hit.distance > 1.12 && hit.object.parent?.name === 'crown-rim-and-dome')
      }
      const bearings = booster.children.filter(o => o.name.startsWith('grid-fin-hinge-'))
      assert.equal(bearings.length, 3)
      assert.equal(bearings.filter(b => b.userData.catchFin).length, 2)
      for (const bearing of bearings) {
        assert.ok(bearing.position.y < limits.min.y - 2)
        if (bearing.userData.catchFin) assert.ok(Math.abs(bearing.position.x) > 4.4)
        else assert.ok(bearing.position.z > 4.4)
      }
      assert.equal(booster.children.filter(o => o.userData.longChine).length, 2)
      assert.equal(ship.children.filter(o => o.userData.patch).length, 4)
      assert.equal(ship.children.filter(o => o.name.startsWith('drogue-')).length, 4)
      assert.ok(ship.getObjectByName('payload-slot-and-risers'))
      for (const side of ['left', 'right']) {
        assert.ok(ship.getObjectByName('forward-flap-' + side)!.position.z < -.9)
      }
    } else if (fitCheck) {
      assert.equal(ship.position.y, 69)
      assert.equal(opened.getObjectByName('ship')!.position.y, 93)
      const booster = scene.getObjectByName('booster')!
      const collar = new Box3().setFromObject(booster.getObjectByName('b4-fluted-collar')!, true)
      assert.ok(Math.abs(collar.max.y - ship.position.y) < .001)
      assert.ok(!scene.getObjectByName('hotstage') && !scene.getObjectByName('catch-pin-port'))
      assert.ok(scene.getObjectByName('s20-exposed-hinge-edges'))
      for (let i = 1; i <= 4; i++) {
        const fin = booster.getObjectByName('booster-grid-fin-' + i)!
        assert.equal(fin.children.find(part => part.name.startsWith('scalloped-b4-grid'))?.userData.edgeBays, 6)
        assert.ok(new Box3().setFromObject(fin, true).max.y < ship.position.y)
      }
      assert.ok(new Box3().setFromObject(booster, true).equals(new Box3().setFromObject(opened.getObjectByName('booster')!, true)))
      const y = new Set<number>()
      shield.traverse(part => {
        if (!(part instanceof Mesh) || !/^tile-[0-3]$/.test(part.material.name)) return
        const pos = part.geometry.attributes.position
        for (let i = 0; i < pos.count; i++) y.add(Math.round((pos.getY(i) + part.matrixWorld.elements[13] - 69) * 100))
      })
      for (const seam of [2996, 3736]) {
        assert.ok(![...y].some(height => Math.abs(height - seam) < 16))
        assert.ok([...y].some(height => Math.abs(height - seam) < 60))
      }
    } else if (spec.id === 'starship-flight-1') {
      assert.equal(ship.position.y, 70)
      assert.equal(opened.getObjectByName('ship')!.position.y, 94)
      const booster = scene.getObjectByName('booster')!
      const collar = new Box3().setFromObject(booster.getObjectByName('orbital-ribbed-collar')!, true)
      assert.ok(Math.abs(collar.max.y - ship.position.y) < .001)
      assert.ok(!scene.getObjectByName('hotstage') && !scene.getObjectByName('catch-pin-port'))
      assert.equal(ship.getObjectByName('leeward-emblem')!.userData.roundPatches, 6)
      assert.equal(ship.getObjectByName('sealed-payload-hatch')!.userData.sideStiffeners, true)
      assert.ok(ship.getObjectByName('s24-serials') && booster.getObjectByName('b7-low-housings'))
      // The longitudinal covers must stop short of the slot and both serials.
      const outerSurface = (az: number, z: number) => {
        const radial = new Vector3(-Math.sin(az), 0, -Math.cos(az))
        const ray = new Raycaster(radial.clone().multiplyScalar(6).setY(ship.position.y + z), radial.negate(), 0, 2)
        return ray.intersectObject(ship, true)[0].object
      }
      for (const az of [-.263, 0, .263]) assert.equal(outerSurface(az, 28.02).parent?.name, 'sealed-payload-hatch')
      assert.ok(ship.getObjectByName('s24-painted-shield-edges'))
      for (const az of [-.868, .868]) assert.equal(outerSurface(az, 40.032).name, 's24-serials')
      const chines = booster.children.filter(part => part.name.startsWith('booster-chine-'))
      assert.equal(chines.length, 4)
      assert.equal(chines.filter(part => part.userData.smallChine).length, 2)
      for (let i = 1; i <= 4; i++) {
        const fin = booster.getObjectByName('booster-grid-fin-' + i)!
        assert.equal(fin.children.find(part => part.name.startsWith('orbital-grid'))?.userData.edgeBays, 7)
        assert.ok(new Box3().setFromObject(fin, true).max.y < ship.position.y)
      }
    } else if (spec.id === 'starship-flight-2' || spec.id === 'starship-v1') {
      assert.equal(ship.position.y, 71)
      assert.equal(opened.getObjectByName('ship')!.position.y, 95)
      const booster = scene.getObjectByName('booster')!
      const ring = scene.getObjectByName('hotstage')!
      const bounds = new Box3().setFromObject(ring, true)
      const collar = new Box3().setFromObject(booster.getObjectByName('orbital-ribbed-collar')!, true)
      assert.ok(Math.abs(bounds.min.y - collar.max.y) < .001)
      assert.ok(Math.abs(bounds.max.y - ship.position.y) < .001)
      assert.equal(ring.userData.rows, 2)
      assert.equal(ring.children.reduce((count, bay) => count + (bay.userData.columns || 0), 0), ring.userData.ventsPerRow)
      assert.ok(ring.getObjectByName('interstage-deflector'))
      // A ray should pass through each tier, but hit the middle band.
      for (let group = 0; group < 5; group++) for (let col = -6; col <= 6; col++) {
        const angle = 2 * Math.PI * (group / 5 + col / 80)
        for (const dy of [.4, .89, 1.3]) {
          const n = new Vector3(Math.sin(angle), 0, Math.cos(angle))
          const ray = new Raycaster(n.clone().multiplyScalar(5).setY(69.2 + dy), n.negate(), 0, .72)
          assert.equal(ray.intersectObject(ring, true).length > 0, dy === .89)
        }
      }
      const separated = new Box3().setFromObject(opened.getObjectByName('hotstage')!, true)
      assert.ok(Math.abs(separated.min.y - bounds.min.y - 6) < .001)
      assert.ok(separated.max.y < opened.getObjectByName('ship')!.position.y)
      const caught = spec.id === 'starship-v1'
      assert.equal(ring.userData.detachable, caught)
      assert.equal(ship.getObjectByName(caught ? 's30-skirt-panels' : 's25-skirt-panels')!.userData.recesses, 15)
      assert.equal(ship.getObjectByName('sealed-payload-hatch')!.userData.sideStiffeners, false)
      assert.equal(!!ship.getObjectByName('s25-serials'), !caught)
      assert.ok(!ship.getObjectByName('s24-painted-shield-edges'))
      assert.equal(booster.children.filter(o => o.userData.antennaPad && !o.userData.smallChine).length, 4)
      assert.ok(!booster.getObjectByName('b7-low-housings'))
      assert.equal(!!booster.getObjectByName('catch-pin-port'), caught)
      if (caught) {
        assert.ok(ship.getObjectByName('s30-markings'))
        for (const side of ['port', 'starboard']) {
          const pin = new Box3().setFromObject(booster.getObjectByName('catch-pin-' + side)!, true)
          assert.ok(pin.min.y < 64.7 && pin.max.y > 64.7 && pin.max.y < 65.37)
          assert.ok(side === 'port' ? pin.max.z > 5.1 : pin.min.z < -5.1)
          for (const which of ['fore', 'aft']) {
            const seal = ship.getObjectByName(which + '-seal-' + side)!
            assert.ok(seal.userData.cells > 100)
            const extent = new Box3().setFromObject(seal, true).getSize(new Vector3())
            assert.ok(extent.y > (which === 'fore' ? 6 : 11))
          }
        }
      }
    } else {
      assert.equal(ship.position.y, 72)
      const ring = scene.getObjectByName('hotstage')!
      assert.equal(ring.children.filter(o => o.name.startsWith('vent-pier-')).length, ring.userData.ventCount)
      for (const pin of ['catch-pin-port', 'catch-pin-starboard']) {
        const contact = new Box3().setFromObject(scene.getObjectByName(pin)!, true)
        assert.ok(contact.min.y < 62 * 69/68 && contact.max.y > 62 * 69/68)
      }
    }
    for (const name of ['forward-flap-left', 'forward-flap-right', 'aft-flap-left', 'aft-flap-right']) assert.ok(scene.getObjectByName(name))
    for (let i = 1; i <= (v3 ? 3 : 4); i++) assert.ok(scene.getObjectByName('booster-grid-fin-' + i))
  }
  const originalMeshes: Mesh[]=[]
  scene.traverseVisible(object=>{if(object instanceof Mesh)originalMeshes.push(object)})
  const engines=instanceEngines(scene), visible: Mesh[]=[]
  scene.traverseVisible(object=>{if(object instanceof Mesh)visible.push(object)})
  assert.ok(visible.length < originalMeshes.length*.65, 'instancing should reduce the draw calls of repeated engines')
  const renderedTriangles=visible.reduce((sum,mesh)=>sum+(mesh.geometry.index?.count??mesh.geometry.attributes.position.count)/3*(mesh instanceof InstancedMesh ? mesh.count : 1),0)
  assert.equal(renderedTriangles,triangles,'batching must preserve every visible surface')
  const family = scene.getObjectByName('raptor-booster') ? 'raptor-booster' : scene.getObjectByName('merlin-1b') ? 'merlin-1b' : spec.id==='falcon-9-v1-0' ? 'merlin-1c' : 'merlin-1d'
  const inner = spec.id === 'starship' || spec.id === 'starship-v3'
  const engine=scene.getObjectByName(family + (inner ? '-31' : '-01'))!
  const pivot=engine.children.find(child=>child.name.startsWith('engine-gimbal'))!
  assert.ok(pivot,'engine gimbal remains articulated after export')
  // An open engine mount also has fixed braces. Only match a batch that
  // actually uses geometry from the nozzle under the movable pivot.
  const nozzle = pivot.children.find(child => child.name.includes('nozzle'))!
  assert.ok(nozzle, 'The nozzle belongs to the gimbal')
  const bells: Mesh[] = []
  nozzle.traverse(child => { if (child instanceof Mesh) bells.push(child) })
  const batch=visible.find(mesh => mesh instanceof InstancedMesh && mesh.name.startsWith(family + '-batch') &&
    bells.some(bell => mesh.geometry === bell.geometry)) as InstancedMesh
  assert.ok(batch, 'The gimbaled nozzle is instanced')
  const before=new Matrix4(), after=new Matrix4(), index=inner?30:0
  batch.getMatrixAt(index,before);pivot.rotation.z=.06;engines.update();batch.getMatrixAt(index,after)
  assert.notDeepEqual(before.elements,after.elements,'batched bell should follow the animated pivot')
  assert.ok(after.elements.every(Number.isFinite))
  engines.dispose()
})

test('spacecraft catalog entries can be composed at the same scene scale without sinking into the ground', () => {
  const instances = createInstances(['falcon-9', 'starship', 'falcon-heavy'], [])
  assert.equal(instances.length, 3)
  assert.equal(instances[0].scale, instances[1].scale)
  assert.ok(instances.every(item => item.position[1] === 0 && assetById[item.assetId]))
  assert.notDeepEqual(instances[0].position, instances[1].position)
})
