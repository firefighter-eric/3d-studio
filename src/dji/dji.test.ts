import test from 'node:test'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { createHash } from 'node:crypto'
import { Box3, Matrix4, Ray, Vector3 } from 'three'
import { createModelIO } from '../../scripts/assets/gltf'
import { getBounds } from '@gltf-transform/functions'
import { DJI_PRODUCTS, djiFile, djiReference, filterDjiProducts, isDjiId } from './specs'
import reconstructions from './reconstructions.json'
import { assetById, createInstances, readAdditions, saveAdditions } from '../data/catalog'

test('DJI collection includes both generations of Osmo 360 and Neo', () => {
  assert.equal(DJI_PRODUCTS.length, 24)
  assert.equal(new Set(DJI_PRODUCTS.map(product => product.id)).size, 24)
  for (const slug of ['osmo-pocket-3', 'osmo-action-4', 'osmo-action-5-pro', 'mini-4-pro', 'mavic-3-pro', 'mic-mini', 'osmo-mobile-8', 'rs-4', 'rs-3-mini']) assert.equal(isDjiId(`dji-${slug}`), false, slug)
  const pockets = filterDjiProducts('Osmo 相机', 'reconstructed', 'pocket')
  assert.deepEqual(pockets.map(p => p.slug).sort(), ['osmo-pocket-4', 'osmo-pocket-4p'])
  for (const product of pockets) assert.deepEqual(product.variants.map(v => v.label), ['横屏', '竖屏'])
  assert.equal(filterDjiProducts('全部', 'official', '').length, 3)
  assert.equal(filterDjiProducts('全部', 'reconstructed', '').length, 21)
  assert.deepEqual(['Osmo 相机', '无人机', '稳定器', '麦克风', '飞行眼镜', '扫地机器人'].map(category => filterDjiProducts(category, 'all', '').length), [6, 9, 5, 2, 1, 1])
  assert.deepEqual(filterDjiProducts('Osmo 相机', 'all', 'Osmo 360').map(p => p.id).sort(), ['dji-360-2', 'dji-osmo-360'])
  assert.deepEqual(filterDjiProducts('全部', 'all', '初代 Osmo 360').map(p => p.id), ['dji-osmo-360'])
  assert.deepEqual(filterDjiProducts('全部', 'all', 'Osmo 360 2').map(p => p.id), ['dji-360-2'])
  assert.deepEqual(filterDjiProducts('无人机', 'all', 'neo').map(p => p.id).sort(), ['dji-neo', 'dji-neo-2'])
  assert.deepEqual(filterDjiProducts('全部', 'all', '扫地机')[0].variants.map(v => v.key), ['default', 'robot', 'station'])
  assert.equal(filterDjiProducts('无人机', 'all', ' MAvic 4 PRO ')[0].id, 'dji-mavic-4-pro')
  assert.equal(filterDjiProducts('麦克风', 'official', '').length, 0)
})


test('every non-official DJI pose has a Blender reconstruction with a reference envelope', () => {
  const studies = DJI_PRODUCTS.filter(p => p.quality === 'reconstructed')
  assert.deepEqual(Object.keys(reconstructions).sort(), studies.map(p => p.slug).sort())
  for (const product of studies) {
    const study = djiReference(product.slug)!
    assert.deepEqual(Object.keys(study.boundsMm).sort(), product.variants.map(v => v.key).sort(), product.name)
  }
})

// DJI quotes some airframe dimensions with the propellers removed.
// Check the actual decoded positions, excluding both blades and retainers.
// Each dimension is in millimetres, in the viewer's X,Y,Z order.
function checkAirframe(scene: import('@gltf-transform/core').Scene, expected: number[], label: string) {
  const removable = new Set(['Composite blade', 'Orange safety tip', 'Propeller retainer', 'Hub paint'])
  const lo = new Vector3(Infinity, Infinity, Infinity)
  const hi = new Vector3(-Infinity, -Infinity, -Infinity)
  const p = new Vector3()
  scene.traverse(node => {
    const world = new Matrix4().fromArray(node.getWorldMatrix())
    for (const prim of node.getMesh()?.listPrimitives() ?? []) {
      if (removable.has(prim.getMaterial()?.getName() ?? '')) continue
      const positions = prim.getAttribute('POSITION')!.getArray()!
      for (let i = 0; i < positions.length; i += 3) {
        p.fromArray(positions, i).applyMatrix4(world)
        lo.min(p)
        hi.max(p)
      }
    }
  })
  const size = hi.sub(lo).multiplyScalar(1000).toArray()
  assert.equal(expected.length, 3)
  for (const [i, mm] of expected.entries()) {
    assert.ok(Math.abs(size[i] - mm) < .2, `${label} bare airframe axis ${i} is ${size[i]}, expected ${mm} mm`)
  }
}

// DJI lists an unfolded size with propellers but does not specify an
// azimuth. On the Mini 5 Pro the quoted width and length correspond to
// the estimated envelope swept by a 152.4 mm disc at each of four hubs.
// The actual static GLB dimensions are checked independently.
function checkMiniSweep(scene: import('@gltf-transform/core').Scene) {
  const hubs = Array.from({ length: 4 }, () => new Box3())
  scene.traverse(node => {
    const m = new Matrix4().fromArray(node.getWorldMatrix())
    const point = new Vector3()
    for (const primitive of node.getMesh()?.listPrimitives() ?? []) {
      if (primitive.getMaterial()?.getName() !== 'Propeller retainer') continue
      const pos = primitive.getAttribute('POSITION')!.getArray()!
      for (let i = 0; i < pos.length; i += 3) {
        point.fromArray(pos, i).applyMatrix4(m)
        hubs[Number(point.x > 0) + 2*Number(point.z > 0)].expandByPoint(point)
      }
    }
  })
  assert.ok(hubs.every(h => !h.isEmpty()), 'Mini 5 Pro requires four propeller bridges')
  const size = new Box3().setFromPoints(hubs.map(h => h.getCenter(new Vector3()))).getSize(new Vector3())
  assert.ok(Math.abs(size.x*1000 + 152.4 - 380) < .2, 'Mini 5 Pro estimated swept width')
  assert.ok(Math.abs(size.z*1000 + 152.4 - 304) < .2, 'Mini 5 Pro estimated swept length')
}

// The circular lens caps use radial UVs, with one vertex at the optical
// centre. Probe outwards on the decoded mesh, where a solid fairing can
// otherwise obscure the lens while bounds and material tests still pass.
function checkOptics(scene: import('@gltf-transform/core').Scene, expected: number, label: string, objectiveAxis?: 'y' | 'z') {
  const glass = new Set(['Curved sensor glass', 'Main objective', 'Hasselblad glass'])
  const housings = new Set(['Moulded upper shell', 'Lower case', 'Folding arm finish',
    'Air dual lens frame', 'Gimbal cladding', 'Camera face', 'Infinity grey', 'Continuous moulding', 'Osmo 360 graphite'])
  const probes: Ray[] = []
  const objectives: Vector3[] = []
  scene.traverse(node => {
    const world = new Matrix4().fromArray(node.getWorldMatrix())
    for (const prim of node.getMesh()?.listPrimitives() ?? []) {
      if (!glass.has(prim.getMaterial()?.getName() ?? '')) continue
      const positions = prim.getAttribute('POSITION')!.getArray()!
      const normals = prim.getAttribute('NORMAL')!.getArray()!
      const uv = prim.getAttribute('TEXCOORD_0')!.getArray()!
      for (let i = 0; i < uv.length; i += 2) {
        if (Math.abs(uv[i] - .5) + Math.abs(uv[i+1] - .5) > .003) continue
        const centre = new Vector3().fromArray(positions, i/2*3).applyMatrix4(world)
        const axis = new Vector3().fromArray(normals, i/2*3).transformDirection(world)
        if (prim.getMaterial()?.getName() === 'Main objective') objectives.push(axis)
        probes.push(new Ray(centre.addScaledVector(axis, .00008), axis))
      }
    }
  })
  assert.equal(probes.length, expected, label + ' lens centres')
  // In the Avata's panoramic pose both lenses turn with the camera head.
  if (objectiveAxis) {
    assert.equal(objectives.length, 2, label + ' dual lenses')
    assert.ok(objectives[0][objectiveAxis] * objectives[1][objectiveAxis] < -.999, label + ' lens orientation')
  }
  const hit = new Vector3(), a = new Vector3(), b = new Vector3(), c = new Vector3()
  scene.traverse(node => {
    const world = new Matrix4().fromArray(node.getWorldMatrix())
    for (const prim of node.getMesh()?.listPrimitives() ?? []) {
      const name = prim.getMaterial()?.getName() ?? ''
      if (!housings.has(name)) continue
      const positions = prim.getAttribute('POSITION')!.getArray()!
      const indices = prim.getIndices()!.getArray()!
      for (let j = 0; j < indices.length; j += 3) {
        a.fromArray(positions, indices[j]*3).applyMatrix4(world)
        b.fromArray(positions, indices[j+1]*3).applyMatrix4(world)
        c.fromArray(positions, indices[j+2]*3).applyMatrix4(world)
        for (const ray of probes) {
          if (ray.intersectTriangle(a, b, c, false, hit) && ray.origin.distanceTo(hit) < .01) {
            assert.fail(`${label} has a lens behind ${name} near ${ray.origin.toArray()}`)
          }
        }
      }
    }
  })
}

// In the manual's plan view the top bridge replaces one carbon spoke.
// In profile, both rows slope down towards the gap between the guards.
function checkFlipGuards(scene: import('@gltf-transform/core').Scene) {
  const guards = Array.from({ length: 4 }, () => ({
    upper: new Set<number>(), lower: new Set<number>(), inner: -Infinity, outer: -Infinity,
  }))
  const point = new Vector3()
  scene.traverse(node => {
    const matrix = new Matrix4().fromArray(node.getWorldMatrix())
    for (const prim of node.getMesh()?.listPrimitives() ?? []) {
      if (prim.getMaterial()?.getName() !== 'Flip carbon ribs') continue
      const xyz = prim.getAttribute('POSITION')!.getArray()!
      for (let i = 0; i < xyz.length; i += 3) {
        point.fromArray(xyz, i).applyMatrix4(matrix).multiplyScalar(1000)
        const front = point.z > 0
        const guard = guards[Number(point.x > 0) + 2 * Number(front)]
        const dx = (front ? 82.54 : 59.84) - Math.abs(point.x)
        const dz = (front ? 59.1 : -59.1) - point.z
        if (Math.hypot(dx, dz) < 52) continue
        const upper = point.y > 27
        const phase = front ? 21 : (upper ? -34 : -36)
        const slot = (Math.atan2(dz, dx) * 180 / Math.PI - phase) / 22.5
        assert.ok(Math.abs(slot - Math.round(slot)) < .07, 'Flip spoke alignment')
        const row = upper ? guard.upper : guard.lower
        row.add((16 + Math.round(slot)) % 16)
        if (Math.abs(point.z) < 10) guard.inner = Math.max(guard.inner, point.y)
        if (Math.abs(point.z) > 108) guard.outer = Math.max(guard.outer, point.y)
      }
    }
  })
  for (const guard of guards) {
    assert.equal(guard.lower.size, 16, 'Flip lower spoke count')
    assert.equal(guard.upper.size, 15, 'Flip upper spoke count')
    assert.ok(!guard.upper.has(0), 'Flip spoke crosses the bridge')
    const rise = guard.outer - guard.inner
    assert.ok(rise > 3.5 && rise < 5.5, 'Flip outer edge should sit higher than the inner edge')
  }
}

// Four separate tips must reach the stated 83.1 mm diameter. The
// manufacturer's front view shows one blade nearly edge-on.
function checkAvataProps(scene: import('@gltf-transform/core').Scene) {
  const rotors = Array.from({ length: 4 }, () => [] as Vector3[])
  scene.traverse(node => {
    const world = new Matrix4().fromArray(node.getWorldMatrix())
    for (const prim of node.getMesh()?.listPrimitives() ?? []) {
      if (prim.getMaterial()?.getName() !== 'Composite blade') continue
      const xyz = prim.getAttribute('POSITION')!.getArray()!
      for (let j = 0; j < xyz.length; j += 3) {
        const point = new Vector3().fromArray(xyz, j).applyMatrix4(world).multiplyScalar(1000)
        rotors[Number(point.x > 0) + 2 * Number(point.z > 0)].push(point)
      }
    }
  })
  for (const points of rotors) {
    const centre = new Box3().setFromPoints(points).getCenter(new Vector3())
    const lengths = new Float64Array(4)
    for (const p of points) {
      const x = p.x - centre.x, z = p.z - centre.z
      const sector = Number(x > 0) + 2 * Number(z > 0)
      lengths[sector] = Math.max(lengths[sector], Math.hypot(x, z))
    }
    for (const radius of lengths) assert.ok(Math.abs(radius * 2 - 83.1) < .2, 'Avata blade tips')
  }
}

// The Neo's camera is exposed from above as well as from the front.
// A complete roof over the gimbal can still pass a forward optical test.
function checkNeoOpening(scene: import('@gltf-transform/core').Scene) {
  const ray = new Ray(new Vector3(0, .05, .058), new Vector3(0, -1, 0))
  const hit = new Vector3(), a = new Vector3(), b = new Vector3(), c = new Vector3()
  let first = -Infinity, surface = ''
  scene.traverse(node => {
    const matrix = new Matrix4().fromArray(node.getWorldMatrix())
    for (const prim of node.getMesh()?.listPrimitives() ?? []) {
      const pos = prim.getAttribute('POSITION')!.getArray()!, idx = prim.getIndices()!.getArray()!
      for (let j = 0; j < idx.length; j += 3) {
        a.fromArray(pos, idx[j]*3).applyMatrix4(matrix)
        b.fromArray(pos, idx[j+1]*3).applyMatrix4(matrix)
        c.fromArray(pos, idx[j+2]*3).applyMatrix4(matrix)
        if (ray.intersectTriangle(a, b, c, false, hit) && hit.y > first) {
          first = hit.y
          surface = prim.getMaterial()?.getName() ?? ''
        }
      }
    }
  })
  assert.equal(surface, 'Camera face', 'Neo 2 upper camera opening is blocked')
  assert.ok(first > .025 && first < .029, 'Neo 2 camera height changed')
}

// Distances from the probe origins to the first surface of a decoded GLB,
// in millimetres. Skip triangles outside the band occupied by the part.
function surfaceDistances(scene: import('@gltf-transform/core').Scene, probes: Ray[], low: number, high: number, material?: string) {
  const hit = new Vector3(), a = new Vector3(), b = new Vector3(), c = new Vector3()
  const distances = probes.map(() => Infinity)
  scene.traverse(node => {
    const matrix = new Matrix4().fromArray(node.getWorldMatrix())
    for (const prim of node.getMesh()?.listPrimitives() ?? []) {
      if (material && prim.getMaterial()?.getName() !== material) continue
      const pos = prim.getAttribute('POSITION')!.getArray()!, idx = prim.getIndices()!.getArray()!
      for (let i = 0; i < idx.length; i += 3) {
        a.fromArray(pos, idx[i]*3).applyMatrix4(matrix).multiplyScalar(1000)
        b.fromArray(pos, idx[i+1]*3).applyMatrix4(matrix).multiplyScalar(1000)
        c.fromArray(pos, idx[i+2]*3).applyMatrix4(matrix).multiplyScalar(1000)
        if (Math.min(a.y, b.y, c.y) > high || Math.max(a.y, b.y, c.y) < low) continue
        for (const [j, ray] of probes.entries()) {
          if (ray.intersectTriangle(a, b, c, false, hit)) {
            distances[j] = Math.min(ray.origin.distanceTo(hit), distances[j])
          }
        }
      }
    }
  })
  return distances
}

function bottomDepths(scene: import('@gltf-transform/core').Scene, points: [number, number][]) {
  const up = new Vector3(0, 1, 0)
  const probes = points.map(([x, z]) => new Ray(new Vector3(x, -1, z), up))
  return surfaceDistances(scene, probes, -1, 5).map(distance => distance - 1)
}

// On the unloaded RS 5 the centre hole must reveal the lower plate.
// The three smaller sockets face forward, below the two support pads.
function checkRS5Mount(scene: import('@gltf-transform/core').Scene) {
  const top = [-16.91, 0, 16.91].map(dx =>
    new Ray(new Vector3(19.06 + dx, 401, 70.02), new Vector3(0, -1, 0)))
  const end = [-6.71, 0, 6.71].map(dx =>
    new Ray(new Vector3(19.06 + dx, 380.2, 148), new Vector3(0, 0, -1)))
  const [left, hole, right, ...sockets] = surfaceDistances(scene, [...top, ...end], 375, 402)
  for (const pad of [left, right]) assert.ok(pad > 2.4 && pad < 2.8, 'RS 5 camera support pad')
  assert.ok(hole > 14 && hole < 15, 'RS 5 empty upper plate opening')
  for (const bore of sockets) assert.ok(bore > 5.5 && bore < 6.9, 'RS 5 front mount socket')
}

function checkPocket(scene: import('@gltf-transform/core').Scene, dual: boolean, portrait: boolean) {
  // The viewer centres each assembly by its full depth, including the roll motor.
  const socketZ = dual ? 6.97 : 2.61
  const [tongue, left, right] = bottomDepths(scene, [0, .87, -.87].map(dz => [.17, socketZ + dz]))
  assert.ok(tongue > .7 && tongue < 1.2, 'Pocket USB-C tongue hidden or absent')
  for (const gap of [left, right]) assert.ok(gap > 2.5 && gap < 4, 'Pocket USB-C opening obstructed')

  // Sample the lower edge of the function keys, where a centred pivot would expose them.
  const front = (x: number, y: number, z = 60) => new Ray(new Vector3(x, y, z), new Vector3(0, 0, -1))
  const [display, ...keys] = surfaceDistances(scene, [front(.2, 67), front(-7.32, 46.8), front(7.32, 46.8)], 40, 70)
  for (const key of keys) {
    const depth = key - display
    assert.ok(portrait ? Math.abs(depth) < .05 : depth > 4 && depth < 5, `Pocket key depth ${depth} mm`)
  }
  // A second face immediately under the image causes flicker when orbiting in WebGL.
  const [backing] = surfaceDistances(scene, [front(.2, 67, 60 - display - .005)], 65, 69)
  assert.ok(backing > .3 && backing < 1, `Pocket OLED backing clearance ${backing} mm`)
  for (const height of dual ? [148.07, 126.44] : [131.97]) {
    const [pupil, glass] = surfaceDistances(scene, [front(.12, height), front(dual ? 4 : 2.8, height)], height - 1, height + 1)
    assert.ok(pupil - glass > .65 && pupil - glass < 1.5, `Pocket lens at ${height} mm has recess ${pupil - glass} mm`)
  }
  checkPocketSides(scene)
}

// Smoothing a microphone bore into either side of the 33.5 mm grip creates
// a long diagonal highlight across the flat wall below it.
function checkPocketSides(scene: import('@gltf-transform/core').Scene) {
  const sides = new Set<number>()
  const position = new Vector3(), normal = new Vector3()
  scene.traverse(node => {
    const world = new Matrix4().fromArray(node.getWorldMatrix())
    for (const prim of node.getMesh()?.listPrimitives() ?? []) {
      if (prim.getMaterial()?.getName() !== 'Pocket graphite body') continue
      const xyz = prim.getAttribute('POSITION')!.getArray()!, normals = prim.getAttribute('NORMAL')!.getArray()!
      const indices = prim.getIndices()!.getArray()!
      for (let i = 0; i < indices.length; i += 3) {
        let side = 0, alignment = 1
        for (let j = i; j < i + 3; j++) {
          const offset = indices[j] * 3
          position.fromArray(xyz, offset).applyMatrix4(world).multiplyScalar(1000)
          if (Math.abs(Math.abs(position.x) - 16.75) > .01 || position.y < 40.2 || position.y > 83.3) {
            side = 0
            break
          }
          side = Math.sign(position.x)
          alignment = Math.min(alignment, side * normal.fromArray(normals, offset).transformDirection(world).x)
        }
        if (!side) continue
        sides.add(side)
        assert.ok(alignment > .998, `Pocket grip surface normal tilted on side ${side}`)
      }
    }
  })
  assert.equal(sides.size, 2, 'expected both flat Pocket grip walls')
}

// A full-width bar across the latch can hide the channel in the bottom view.
function checkPanoramicShoe(scene: import('@gltf-transform/core').Scene) {
  for (const side of [-1, 1]) {
    const [lip, seat, channel, a, b] = bottomDepths(scene, [
      [16.5 * side, 0], [16.5 * side, 4], [20.3 * side, 0], [6 * side, 4.05], [6 * side, -4.05],
    ])
    assert.ok(lip < .25 && seat > .45 && seat < .83, 'Osmo 360 latch step')
    assert.ok(channel > 1.5 && channel < 2.1, 'Osmo 360 clear outer channel')
    assert.ok(a < .05 && b < .05, 'Osmo 360 exposed contacts')
  }
}

// Cast through both gold parts of each spring contact in the shipped mesh.
// USB-C and expansion pins also use the Contact material, away from the wells.
function checkMicDock(scene: import('@gltf-transform/core').Scene, mini: boolean) {
  const centreZ = mini ? 18.946 : 18.814
  const [tx, ty, rx, ry] = mini ? [34.24, 0, 11.62, 2.75] : [35.1, .285, 14.46, 1.64]
  const probes: {ray: Ray, crossings: number[]}[] = []
  for (const x of [-tx, tx, rx]) {
    for (const dx of [-1.05, 1.05]) {
      for (const dy of x === rx ? [-1.05, 1.05] : [-2.16, 0, 2.16]) {
        const origin = new Vector3(x + dx, 16.6, centreZ - (x === rx ? ry : ty) - dy)
        probes.push({ray: new Ray(origin, new Vector3(0, 1, 0)), crossings: []})
      }
    }
  }
  const a = new Vector3(), b = new Vector3(), c = new Vector3(), hit = new Vector3()
  scene.traverse(node => {
    const matrix = new Matrix4().fromArray(node.getWorldMatrix())
    for (const prim of node.getMesh()?.listPrimitives() ?? []) {
      if (prim.getMaterial()?.getName() !== 'Contact') continue
      const pos = prim.getAttribute('POSITION')!.getArray()!, idx = prim.getIndices()!.getArray()!
      for (let j = 0; j < idx.length; j += 3) {
        a.fromArray(pos, idx[j]*3).applyMatrix4(matrix).multiplyScalar(1000)
        b.fromArray(pos, idx[j+1]*3).applyMatrix4(matrix).multiplyScalar(1000)
        c.fromArray(pos, idx[j+2]*3).applyMatrix4(matrix).multiplyScalar(1000)
        for (const probe of probes) {
          if (probe.ray.intersectTriangle(a, b, c, false, hit) && hit.y < 18) probe.crossings.push(hit.y)
        }
      }
    }
  })
  for (const {ray, crossings} of probes) {
    const levels = crossings.sort((a, b) => a - b).filter((y, i, all) => !i || y - all[i-1] > .003)
    assert.equal(levels.length, 4, 'missing mic pin or pad near ' + ray.origin.toArray())
    assert.ok(levels[2] - levels[1] < .04, 'mic contact separation near ' + ray.origin.toArray())
  }
}

function checkMechanisms(scene: import('@gltf-transform/core').Scene, slug: string, variant: string) {
  const axes = new Map<string, import('@gltf-transform/core').Node>()
  scene.traverse(node => {
    if (node.getName().startsWith('axis-')) axes.set(node.getName().slice(5), node)
  })
  function axis(name: string) {
    const node = axes.get(name)
    assert.ok(node && node.listChildren().length, `${slug} missing ${name}`)
    return node
  }
  if (slug === 'neo' || slug === 'neo-2') {
    const objective = axis('camera-pitch')
    assert.ok(objective.listChildren().some(n => n.getMesh()?.listPrimitives().some(p => p.getMaterial()?.getName() === 'Main objective')))
    const [track, spacing, radius] = slug === 'neo' ? [89.2, 62.2, 25.4] : [98.1, 65.32, 28.5]
    for (const side of ['left', 'right']) {
      const front = axis('rotor-front-' + side), rear = axis('rotor-rear-' + side)
      assert.ok(Math.abs((front.getTranslation()[2] - rear.getTranslation()[2])*1000 - spacing) < .05)
      for (const rotor of [front, rear]) {
        assert.ok(Math.abs(rotor.getTranslation()[0]*2000 - (side === 'left' ? -track : track)) < .05)
        // A detached blade or a misplaced pivot clips the stationary guard.
        let reach = 0
        const hub = new Vector3().fromArray(rotor.getWorldTranslation())
        const point = new Vector3()
        rotor.traverse(child => {
          const transform = new Matrix4().fromArray(child.getWorldMatrix())
          for (const p of child.getMesh()?.listPrimitives() ?? []) {
            const material = p.getMaterial()!.getName()
            assert.ok(!/hoop|guard|shroud/i.test(material))
            if (material !== 'Composite blade') continue
            const positions = p.getAttribute('POSITION')!.getArray()!
            for (let i = 0; i < positions.length; i += 3) {
              point.fromArray(positions, i).applyMatrix4(transform).sub(hub)
              reach = Math.max(reach, Math.hypot(point.x, point.z)*1000)
            }
          }
        })
        assert.ok(Math.abs(reach - radius) < .45, slug + ' rotor reach ' + reach)
      }
    }
  } else if (slug === 'goggles-3') {
    for (const side of ['left','right']) {
      axis('antenna-' + side)
      axis('diopter-' + side)
    }
    axis('tension')
  } else if (slug === 'romo-p') {
    assert.equal(axes.has('station'), variant !== 'robot')
    assert.equal(axes.has('robot'), variant !== 'station')
    for (const name of ['station','robot']) {
      if (!axes.has(name)) continue
      let transparent = false
      axis(name).traverse(node => {
        for (const p of node.getMesh()?.listPrimitives() ?? []) {
          const m = p.getMaterial()
          if (m?.getName() === 'Clear polycarbonate' && m.getAlphaMode() === 'BLEND' && m.getBaseColorFactor()[3] < .4) transparent = true
        }
      })
      assert.ok(transparent, name + ' cover must reveal its interior')
    }
    if (variant !== 'station') {
      for (const mechanism of ['brush', 'drum', 'wheel', 'mop']) for (const side of ['left','right']) {
        assert.equal(axis(mechanism + '-' + side).getParentNode(), axis('robot'))
      }
    }
  }
}

test('every shipped DJI variant decodes, is self-contained, and agrees with its manifest', async () => {
  const io = await createModelIO()
  for (const product of DJI_PRODUCTS) {
    const digests = new Set<string>()
    for (const variant of product.variants) {
      const info = djiFile(product.id, variant.key)
      const bytes = await readFile(new URL(`../../public${info.file}`, import.meta.url))
      assert.equal(bytes.toString('ascii', 0, 4), 'glTF', product.name)
      assert.equal(bytes.length, info.bytes)
      assert.equal(createHash('sha256').update(bytes).digest('hex'), info.sha256)
      digests.add(info.sha256)
      const json = JSON.parse(bytes.subarray(20, 20 + bytes.readUInt32LE(12)).toString())
      assert.ok(json.buffers.every((buffer: { uri?: string }) => !buffer.uri), `${product.name}: external buffer`)
      assert.ok(json.images.every((image: { uri?: string }) => !image.uri), `${product.name}: external image`)
      const document = await io.readBinary(bytes), scene = document.getRoot().listScenes()[0]
      checkMechanisms(scene, product.slug, variant.key)
      if (product.family === 'pocket') checkPocket(scene, product.slug === 'osmo-pocket-4p', variant.key === 'alternate')
      if (product.family === 'panorama') checkPanoramicShoe(scene)
      if (product.slug === 'osmo-360') {
        const [socket] = surfaceDistances(scene, [new Ray(new Vector3(), new Vector3(0, 1, 0))], 0, 7)
        assert.ok(socket > 5 && socket < 6.1, 'Open 1/4-20 thread')
        const heights = [-5.87, -8.59, -11.31].map(z => 40.5 + z)
        const vents = heights.map(y => new Ray(new Vector3(32, y, 0), new Vector3(-1, 0, 0)))
        const depths = surfaceDistances(scene, vents, 28, 36)
        assert.ok(depths.every(d => d > 3.7 && d < 4.3), 'Three recessed speaker slots')
        const walls = heights.map(y => new Ray(new Vector3(29, y, 0), new Vector3(0, 1, 0)))
        const lining = surfaceDistances(scene, walls, 28, 36, 'Recess')
        assert.ok(lining.every(d => d > .56 && d < .63), 'Dark inner walls of the speaker slots')
      }
      if (product.slug === 'rs-5') checkRS5Mount(scene)
      if (product.family === 'mic') checkMicDock(scene, product.slug === 'mic-mini-2s')
      if (product.slug === 'flip') checkFlipGuards(scene)
      if (product.slug === 'neo-2') checkNeoOpening(scene)
      if (product.slug === 'avata-360') checkAvataProps(scene)
      if (product.slug === 'mini-5-pro' && variant.key === 'default') checkMiniSweep(scene)
      const bounds = getBounds(scene)
      assert.ok(Math.abs(bounds.min[1]) < .0001, `${product.name}: model must rest at ground level`)
      for (let i = 0; i < 3; i++) {
        const size = bounds.max[i] - bounds.min[i]
        assert.ok(Number.isFinite(size) && size > .01 && size < 2, `${product.name}: invalid display scale`)
        assert.ok(Math.abs(size - info.dimensions[i]) < .0001, `${product.name}: incorrect bounds`)
      }
      let triangles = 0
      for (const node of document.getRoot().listNodes()) for (const primitive of node.getMesh()?.listPrimitives() ?? []) triangles += (primitive.getIndices()?.getCount() ?? primitive.getAttribute('POSITION')!.getCount()) / 3
      assert.equal(triangles, info.triangles)
      assert.ok(triangles > 15000 && document.getRoot().listMaterials().length >= 2)
      assert.ok(document.getRoot().listTextures().length >= 1)
      assert.equal(document.getRoot().listTextures().length, info.textures)
      assert.equal(document.getRoot().listNodes().find(node => node.getName() === product.id)!.getExtras().engineeringAccuracy, false)
      const study = djiReference(product.slug)
      if (study) {
        const root = document.getRoot()
        const extras = root.listNodes().find(n => n.getName() === product.id)!.getExtras()
        assert.equal(product.quality, 'reconstructed')
        assert.equal(extras.authoring, 'Blender MCP')
        assert.equal(extras.variant, variant.key)
        const target = (study.boundsMm as Record<string, number[]>)[variant.key]
        assert.equal(target?.length, 3, product.name + ' lacks a reference envelope')
        for (const [i, mm] of target.entries()) {
          assert.ok(Math.abs(info.dimensions[i] * 1000 - mm) < .15, product.name + ' changed envelope')
        }
        if ('optics' in study) {
          assert.ok(typeof study.optics === 'number' && study.optics > 0)
          const axis = product.slug === 'avata-360' ? (variant.key === 'panorama' ? 'y' : 'z')
            : product.slug === 'osmo-360' ? 'z' : undefined
          checkOptics(scene, study.optics, product.name + ' ' + variant.key, axis)
        }
        if ('airframeMm' in study) {
          const reference = (study.airframeMm as Record<string, number[]>)[variant.key]
          assert.ok(reference, product.name + ' missing bare airframe dimensions')
          checkAirframe(root.getDefaultScene()!, reference, product.name + ' ' + variant.key)
        }
        const names = new Set(root.listMaterials().map(m => m.getName()))
        for (const landmark of study.landmarks) assert.ok(names.has(landmark), product.name + ' lost ' + landmark)
        // Symmetric parts can share one mesh under separate movable nodes.
        const draws = root.listNodes().flatMap(node => node.getMesh()?.listPrimitives() ?? [])
        assert.equal(draws.length, info.meshes)
        assert.ok(draws.some(p => p.getMaterial()?.getNormalTexture()), product.name + ' lost its surface finish')
        for (const primitive of draws) {
          const finish = primitive.getMaterial()!
          if (finish.getMetallicRoughnessTexture()) {
            assert.equal(primitive.getAttribute('TEXCOORD_0')?.getCount(), primitive.getAttribute('POSITION')?.getCount())
          }
          if (finish.getExtras().studioProjected) {
            assert.ok(finish.getMetallicRoughnessTexture())
            assert.equal(finish.getNormalTexture(), null)
          }
          if (!finish.getNormalTexture()) continue
          assert.equal(primitive.getAttribute('TANGENT')?.getCount(), primitive.getAttribute('POSITION')?.getCount())
        }
      }
      if (product.quality === 'official') {
        for (const mesh of document.getRoot().listMeshes()) for (const primitive of mesh.listPrimitives()) {
          if (!primitive.getMaterial()?.getNormalTexture()) continue
          const tangent = primitive.getAttribute('TANGENT')
          assert.equal(tangent?.getType(), 'VEC4', product.name + ' needs tangent space for its normal map')
          assert.equal(tangent?.getCount(), primitive.getAttribute('POSITION')?.getCount())
        }
        assert.equal(info.sourceSha256, variant.sourceSha256)
        assert.equal(new URL(variant.source!).hostname, 'www-cdn.djiits.com')
      } else assert.equal(variant.source, undefined)
    }
    assert.equal(digests.size, product.variants.length, `${product.name}: duplicate variant files`)
  }
})

test('DJI models join the shared scene and survive local layout persistence', () => {
  const original = Object.getOwnPropertyDescriptor(globalThis, 'localStorage')
  const storage = new Map<string, string>()
  Object.defineProperty(globalThis, 'localStorage', { configurable: true, value: { getItem: (key: string) => storage.get(key) ?? null, setItem: (key: string, value: string) => storage.set(key, value) } })
  try {
    const selected = ['dji-osmo-pocket-4p', 'dji-osmo-pocket-4', 'dji-mavic-4-pro', 'dji-mic-3',
      'dji-neo', 'dji-neo-2', 'dji-romo-p', 'dji-goggles-3', 'dji-osmo-360', 'dji-360-2'] as const
    const instances = createInstances([...selected], [])
    assert.equal(instances.length, selected.length)
    instances.forEach(instance => { assert.ok(instance.scale > 0 && instance.scale <= 3); assert.ok(assetById[instance.assetId]) })
    saveAdditions(instances)
    assert.deepEqual(readAdditions(), instances)
  } finally {
    if (original) Object.defineProperty(globalThis, 'localStorage', original)
    else Reflect.deleteProperty(globalThis, 'localStorage')
  }
})
