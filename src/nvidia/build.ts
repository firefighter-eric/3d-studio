import * as T from 'three'
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js'
import { nvidiaProduct } from './products'
import type { NvidiaProductId } from './products'

type V = [number, number, number]
const Y = new T.Vector3(0, 1, 0)
const material = (name: string, color: string, metalness = .65, roughness = .38) => {
  const m = new T.MeshStandardMaterial({ color, metalness, roughness }); m.name = name; return m
}
function materials() {
  return {
    shell: material('graphite-anodized-aluminum', '#2d3238', 0.78, 0.34),
    dark: material('dark-machined-metal', '#14191e', 0.56, 0.38),
    black: material('black-polymer', '#080c10', 0.1, 0.56),
    gold: Object.assign(
      new T.MeshPhysicalMaterial({ color: '#c4b180', metalness: 0.88, roughness: 0.25, clearcoat: 0.2, clearcoatRoughness: 0.28 }),
      { name: 'champagne-brushed-metal' },
    ),
    goldFacet: Object.assign(
      new T.MeshPhysicalMaterial({ color: '#b5a170', metalness: 0.9, roughness: 0.22, clearcoat: 0.25 }),
      { name: 'champagne-faceted-grille' },
    ),
    silver: material('stainless-steel', '#9ea8b0', 0.88, 0.24),
    pcb: material('solder-mask', '#0e3a2d', 0.22, 0.48),
    copper: material('copper-traces', '#cfa95c', 0.9, 0.26),
    blue: material('coolant-supply', '#2c5882', 0.28, 0.36),
    red: material('coolant-return', '#8b3e30', 0.28, 0.36),
    green: Object.assign(material('status-green', '#89cc2d', 0.2, 0.28), { emissive: new T.Color('#6bac16'), emissiveIntensity: 0.7 }),
  }
}
type Mats = ReturnType<typeof materials>
export const nvidiaLabels = new Map<string, { text: string; background: string; color: string; porous?: boolean }>()
function part(p: T.Object3D, geometry: T.BufferGeometry, m: T.Material, position: V = [0, 0, 0], rotation: V = [0, 0, 0]) {
  const mesh = new T.Mesh(geometry, m); mesh.position.set(...position); mesh.rotation.set(...rotation)
  mesh.castShadow = true; mesh.receiveShadow = true; p.add(mesh); return mesh
}
function group(p: T.Object3D, name: string, pos: V = [0, 0, 0], rot: V = [0, 0, 0]) {
  const g = new T.Group(); g.name = name; g.position.set(...pos); g.rotation.set(...rot); p.add(g); return g
}
function box(p: T.Object3D, size: V, pos: V, m: T.Material, radius = 0) {
  return part(p, radius ? new RoundedBoxGeometry(...size, 2, Math.min(radius, ...size.map(v => v * .45))) : new T.BoxGeometry(...size), m, pos)
}
function cylinder(p: T.Object3D, r: number, h: number, pos: V, m: T.Material, rot: V = [0, 0, 0], segments = 12) {
  return part(p, new T.CylinderGeometry(r, r, h, segments), m, pos, rot)
}
function beam(p: T.Object3D, a: V, b: V, width: number, depth: number, m: T.Material) {
  const va = new T.Vector3(...a), vb = new T.Vector3(...b), delta = vb.clone().sub(va)
  const mesh = box(p, [width, delta.length(), depth], va.add(vb).multiplyScalar(.5).toArray(), m)
  mesh.quaternion.setFromUnitVectors(Y, delta.normalize()); return mesh
}
function cable(p: T.Object3D, points: V[], r: number, m: T.Material) {
  return part(p, new T.TubeGeometry(new T.CatmullRomCurve3(points.map(v => new T.Vector3(...v))), 18, r, 6, false), m)
}
function screw(p: T.Object3D, pos: V, m: Mats, r = 2, rot: V = [0, 0, 0]) {
  const g = group(p, '', pos, rot)
  cylinder(g, r, .8, [0, 0, 0], m.silver, [Math.PI / 2, 0, 0], 8)
  box(g, [r * 1.1, r * .22, .2], [0, 0, .5], m.black)
}
function label(p: T.Object3D, text: string, size: [number, number], pos: V, background = '#181f24', color = '#d9decf', rot: V = [0, 0, 0]) {
  const name = `marking-${text}-${background}`
  const m = material(name, background, .22, .5)
  nvidiaLabels.set(name, { text, background, color })
  part(p, new T.PlaneGeometry(...size), m, pos, rot)
}
function vents(p: T.Object3D, width: number, height: number, pos: V, m: Mats, count = 16, rot: V = [0, 0, 0]) {
  const g = group(p, '', pos, rot)
  box(g, [width, height, 1], [0, 0, 0], m.black)
  const spacing = height / count
  for (let i = 0; i < count; i++) {
    const slat = box(g, [width-3, spacing*.27, Math.min(3.2,spacing*.56)], [0,-height/2+(i+.5)*spacing,.95], m.shell)
    slat.rotation.x = -.35
  }
}
function port(p: T.Object3D, width: number, height: number, pos: V, m: Mats, rot: V = [0, 0, 0], contact = false) {
  const g = group(p, '', pos, rot)
  box(g, [width, height, 2], [0, 0, 0], m.silver, .5)
  box(g, [width - 2, height - 2, 1], [0, 0, 1.2], m.black, .4)
  if (contact) for (let i = 0; i < 4; i++) box(g, [1, 1, .4], [-width / 4 + i * width / 6, -height / 4, 1.8], m.copper)
}
function rack(id: NvidiaProductId, m: Mats) {
  const root = new T.Group(), ultra = id === 'nvidia-gb300-nvl72'
  const frame = group(root, 'rack-frame')
  box(frame, [600, 48, 1100], [0, 24, 0], m.dark, 4)
  box(frame, [600, 42, 1100], [0, 2219, 0], m.shell, 3)
  for (const x of [-281, 281]) for (const z of [-530, 530]) box(frame, [38, 2160, 38], [x, 1128, z], m.shell, 2)
  for (const x of [-297, 297]) {
    box(frame, [6, 2080, 1005], [x, 1110, 0], m.dark)
    for (const z of [-480, 480]) box(frame, [8, 2080, 7], [x * .997, 1110, z], m.shell)
    for (const y of [300, 1950]) {
      const g = group(frame, '', [x * 1.008, y, 0], [0, Math.sign(x) * Math.PI / 2, 0])
      vents(g, 420, 90, [0, 0, 0], m, 18)
    }
  }
  const compute = group(root, 'compute-trays-18')
  const switches = group(root, 'nvlink-switch-trays-9')
  // 18 compute trays surround the central 9-tray NVLink switch bank.
  for (let i = 0; i < 27; i++) {
    const isSwitch = i >= 9 && i < 18, y = 230 + i * 53
    const p = isSwitch ? switches : compute
    box(p, [508, 49, 960], [0, y, 20], m.dark)
    box(p, [510, 43, 14], [0, y, 508], isSwitch ? m.shell : m.gold, 5)
    for (const x of [-234, 234]) {
      box(p, [15, 27, 19], [x, y, 524], m.black, 3)
      box(p, [5, 21, 5], [x, y, 536], isSwitch ? m.silver : m.gold, 1)
    }
    const ports = isSwitch ? 12 : ultra ? 8 : 6
    for (let j = 0; j < ports; j++) {
      const x = (j - (ports - 1) / 2) * (isSwitch ? 31 : 45)
      port(p, 22, 10, [x, y + 3, 517], m)
      box(p, [3, 2, 1], [x - 8, y + 11, 519], m.green)
      if (isSwitch && j % 2 === 0) cable(p, [[x, y + 3, 521], [x + 10, y - 1, 565], [235, y - 12, 555]], 2, m.black)
    }
    vents(p, isSwitch ? 350 : 300, 7, [0, y - 13, 517], m, 2)
    for (const x of [-258, 258]) screw(p, [x, y, 519], m, 2.5)
    // Rear quick disconnects, compute exhaust, and liquid branches.
    for (const x of [-218, 218]) {
      cylinder(p, 7, 15, [x, y, -477], m.silver, [Math.PI / 2, 0, 0])
      cable(p, [[x, y, -487], [x * 1.1, y, -530], [x > 0 ? 245 : -245, y + 14, -530]], 4, x > 0 ? m.red : m.blue)
    }
    vents(p, 360, 28, [0, y, -465], m, 6, [0, Math.PI, 0])
  }
  const power = group(root, 'power-shelves')
  for (let shelf = 0; shelf < 3; shelf++) {
    const y = 1810 + shelf * 105
    for (let i = 0; i < 6; i++) {
      const x = (i - 2.5) * 80
      box(power, [77, 96, 600], [x, y, 195], m.black, 2)
      vents(power, 68, 64, [x, y + 8, 497], m, 10)
      box(power, [43, 10, 13], [x, y - 30, 506], m.shell, 2)
      box(power, [4, 4, 2], [x + 29, y - 31, 502], m.green)
    }
  }
  for (const y of [1720, 2125]) {
    box(power, [506, 47, 45], [0, y, 495], m.gold, 10)
    vents(power, 380, 21, [0, y, 519], m, 5)
    for (let i = 0; i < 6; i++) cable(power, [[-160 + i * 50, y, 523], [-190 + i * 40, y + 21, 562], [230, y - 11, 550]], 3, m.black)
  }
  const plumbing = group(root, 'rear-cooling-manifolds')
  for (const x of [-245, 245]) {
    cylinder(plumbing, 12, 2040, [x, 1090, -529], x < 0 ? m.blue : m.red)
    for (const y of [115, 2150]) {
      cylinder(plumbing, 18, 25, [x, y, -529], m.silver)
      cylinder(plumbing, 11, 29, [x, y, -545], m.silver, [Math.PI / 2, 0, 0])
    }
  }
  for (let i = 0; i < 8; i++) cable(plumbing, [[-160 + i * 43, 160, -485], [-155 + i * 43, 1000, -500], [-155 + i * 43, 2140, -494]], 5, m.black)
  label(root, 'NVIDIA', [145, 30], [-142, 2188, 551], '#30343b')
  label(root, ultra ? 'GB300 NVL72' : 'GB200 NVL72', [172, 27], [127, 2188, 551], '#30343b', '#b9cf90')
  return root
}

function batchStatic(p: T.Object3D) {
  for (const child of [...p.children]) if (!(child instanceof T.Mesh)) batchStatic(child)
  const batches = new Map<T.Material, T.BufferGeometry[]>()
  for (const child of [...p.children]) {
    if (!(child instanceof T.Mesh) || Array.isArray(child.material)) continue
    child.updateMatrix()
    const geometry = child.geometry.index ? child.geometry.toNonIndexed() : child.geometry.clone()
    geometry.applyMatrix4(child.matrix)
    const list = batches.get(child.material) || []; list.push(geometry); batches.set(child.material, list)
    child.geometry.dispose(); p.remove(child)
  }
  for (const [m, geometries] of batches) {
    const merged = mergeGeometries(geometries)
    if (!merged) throw new Error(`Cannot batch ${m.name}`)
    const mesh = part(p, merged, m); mesh.name = m.name
    for (const g of geometries) g.dispose()
  }
  // Unnamed helper groups can be collapsed without losing useful hierarchy.
  for (const child of [...p.children]) if (!(child instanceof T.Mesh) && !child.name) {
    child.updateMatrix()
    for (const mesh of [...child.children]) { mesh.applyMatrix4(child.matrix); p.add(mesh) }
    p.remove(child)
  }
  if (p.children.filter(child => child instanceof T.Mesh).length > batches.size) {
    // Rebatch once after removing transformed helper groups.
    const holder = new T.Group()
    for (const child of [...p.children]) if (child instanceof T.Mesh) holder.add(child)
    batchStatic(holder)
    for (const child of [...holder.children]) p.add(child)
  }
}

export function buildNvidiaModel(id: NvidiaProductId) {
  if (id !== 'nvidia-gb300-nvl72') throw new Error('Use the Blender generator for this model')
  const m = materials()
  const model = rack(id, m)
  model.name = id
  batchStatic(model)
  model.scale.setScalar(.001)
  model.updateMatrixWorld(true)
  // Download contract: metres, Y up, front +Z, centered X/Z, floor at Y=0.
  const bounds = new T.Box3().setFromObject(model), center = bounds.getCenter(new T.Vector3())
  model.position.set(-center.x, -bounds.min.y, -center.z)
  model.userData = { product: nvidiaProduct(id).name, provenance: '3D Studio exterior reconstruction', engineeringAccuracy: false }
  return model
}
