import * as T from 'three'
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js'
import { isGeForceProductId, nvidiaProduct } from './products'
import type { NvidiaProductId } from './products'
import { buildGeForceModel } from './geforce'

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
    die: Object.assign(
      new T.MeshPhysicalMaterial({ color: '#273d47', metalness: 0.92, roughness: 0.12, clearcoat: 0.85, clearcoatRoughness: 0.08 }),
      { name: 'silicon-die' },
    ),
    hbm: material('memory-package', '#333a40', 0.72, 0.28),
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
/**
 * Builds NVIDIA's signature 3D sculpted triangular/diamond faceted champagne-gold
 * lattice grille (used on DGX Spark and DGX B300) with real depth and crisp light-catching facets.
 */
function diamondGrille(
  p: T.Object3D,
  width: number,
  height: number,
  depth: number,
  pos: V,
  m: Mats,
  cols: number,
  rows: number,
) {
  const g = group(p, '', pos)
  // Deep matte-black air plenum backing behind the 3D faceted lattice
  box(g, [width - 1, height - 1, 1.2], [0, 0, -depth * 0.55], m.black)

  const cellW = width / cols
  const cellH = height / rows
  const barT = Math.min(cellW, cellH) * 0.17
  const diagLen = Math.hypot(cellW * 0.5, cellH)
  const diagAngle = Math.atan2(cellW * 0.5, cellH)

  // Horizontal chamfered bars
  for (let r = 0; r <= rows; r++) {
    const y = -height / 2 + r * cellH
    box(g, [width, barT * 0.85, depth * 0.72], [0, y, -depth * 0.14], m.goldFacet, barT * 0.18)
  }

  // Interlaced diagonal faceted struts creating crisp 3D triangular cells + subtle faceted ridge
  for (let r = 0; r < rows; r++) {
    const cy = -height / 2 + (r + 0.5) * cellH
    for (let c = 0; c < cols; c++) {
      const x0 = -width / 2 + c * cellW
      const shift = r % 2 === 0 ? 0 : 0.5
      // Left-leaning strut
      const b1 = box(g, [barT, diagLen + 0.3, depth], [x0 + cellW * 0.25, cy, 0], m.goldFacet, barT * 0.22)
      b1.rotation.z = (shift ? 1 : -1) * diagAngle
      // Right-leaning strut
      const b2 = box(g, [barT, diagLen + 0.3, depth], [x0 + cellW * 0.75, cy, 0], m.goldFacet, barT * 0.22)
      b2.rotation.z = (shift ? -1 : 1) * diagAngle
    }
  }
  return g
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
function fan(p: T.Object3D, radius: number, pos: V, m: Mats, rot: V = [0, 0, 0]) {
  const g = group(p, '', pos, rot)
  box(g, [radius * 2.14, radius * 2.14, 7], [0, 0, -4], m.dark, 3)
  cylinder(g, radius, 1, [0, 0, 0], m.black, [Math.PI / 2, 0, 0], 32)
  const profile = new T.Shape()
  profile.moveTo(radius*.15,-radius*.08)
  profile.bezierCurveTo(radius*.48,-radius*.32,radius*.82,-radius*.19,radius*.93,radius*.12)
  profile.quadraticCurveTo(radius*.9,radius*.32,radius*.75,radius*.31)
  profile.quadraticCurveTo(radius*.45,radius*.08,radius*.13,radius*.14)
  profile.closePath()
  for (let i = 0; i < 7; i++) {
    const blade = new T.ExtrudeGeometry(profile,{depth:1,bevelEnabled:false,curveSegments:7})
    const vertices = blade.getAttribute('position')
    for (let j=0;j<vertices.count;j++) vertices.setZ(j,vertices.getZ(j)+vertices.getY(j)*.12)
    blade.computeVertexNormals()
    part(g,blade,m.shell,[0,0,1],[0,0,i*Math.PI*2/7])
  }
  cylinder(g, radius * .2, 3, [0, 0, 2], m.dark, [Math.PI / 2, 0, 0], 20)
  for (const ratio of [.4, .65, .88]) part(g, new T.TorusGeometry(radius * ratio, .7, 5, 32), m.silver, [0, 0, 4])
  for (const a of [0, Math.PI / 2]) { const rib = box(g, [1, radius * 1.95, 1], [0, 0, 4], m.silver); rib.rotation.z = a }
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

function gpu(m: Mats) {
  const root = new T.Group()
  // Multi-layer high-density green SXM carrier PCB with gold perimeter grounding ring
  box(root, [140, 2.8, 150], [0, 5.2, 0], m.pcb, 2.2)
  for (const side of [-1, 1]) {
    box(root, [134, 0.25, 1.4], [0, 6.68, side * 72.5], m.copper)
    box(root, [1.4, 0.25, 144], [side * 67.5, 6.68, 0], m.copper)
  }

  const core = group(root, 'blackwell-ultra-package')
  // Organic substrate + copper interposer frame
  box(core, [88, 2.2, 94], [0, 7.6, 2], m.black, 1.2)
  box(core, [78, 1.1, 82], [0, 8.85, 2], m.pcb, 0.6)
  box(core, [68, 1.0, 68], [0, 9.5, 2], m.copper, 0.6)

  // Dual reticle-sized Blackwell Ultra silicon dies + central NV-HBI silicon interconnect bridge
  for (const x of [-13.4, 13.4]) {
    box(core, [24.2, 2.1, 41], [x, 10.95, 2], m.die, 0.45)
    // Micro-patterned streaming multiprocessor grid etched delicately into the mirror silicon surface
    for (let r = 0; r < 8; r++) {
      for (let c = 0; c < 5; c++) {
        box(core, [3.4, 0.12, 3.8], [x - 8.2 + c * 4.1, 12.04, -13.5 + r * 4.4], (r + c) % 4 === 0 ? m.copper : m.hbm)
      }
    }
  }
  // Central NV-HBI bridge joining the two dies
  box(core, [2.6, 1.5, 36], [0, 10.65, 2], m.silver, 0.25)

  // 8x stacked HBM3e memory cubes (4 per side) with layered silicon stack banding
  for (const x of [-33.2, 33.2]) {
    for (let i = 0; i < 4; i++) {
      const z = -26 + i * 18.5
      box(core, [10.6, 2.5, 13.6], [x, 10.85, z], m.hbm, 0.45)
      for (let layer = 0; layer < 4; layer++) {
        box(core, [10.85, 0.2, 13.85], [x, 10.0 + layer * 0.56, z], m.silver)
      }
    }
  }

  // Fine perimeter micro-capacitors directly on the package substrate
  for (const side of [-1, 1]) {
    for (let i = 0; i < 16; i++) {
      const x = -36 + i * 4.8
      box(core, [1.8, 0.8, 1.2], [x, 9.1, 2 + side * 40], m.copper)
    }
  }

  // Machined stainless steel retention stiffener ring with recessed chamfers & Torx fasteners
  for (const x of [-48, 48]) box(root, [5.6, 5.2, 110], [x, 10.2, 0], m.silver, 1.1)
  for (const z of [-53, 53]) box(root, [101, 5.2, 5.6], [0, 10.2, z], m.silver, 1.1)
  for (const x of [-48, 48]) for (const z of [-53, 53]) screw(root, [x, 13.1, z], m, 3.1, [-Math.PI / 2, 0, 0])

  // Exposed annular gold lands around the four board mounting points
  for (const x of [-63.5, 63.5]) {
    for (const z of [-67.5, 67.5]) {
      part(root, new T.TorusGeometry(2.5, 0.72, 8, 28), m.copper, [x, 6.65, z], [Math.PI / 2, 0, 0])
      cylinder(root, 1.75, 0.2, [x, 6.62, z], m.black, [0, 0, 0], 24)
    }
  }

  // Dense VRM power delivery chokes, DrMOS stages, ceramic capacitors & high-speed copper trace buses
  const components = group(root, 'power-delivery-and-passives')
  for (const side of [-1, 1]) {
    for (let i = 0; i < 14; i++) {
      const z = -58 + i * 8.9
      box(components, [7.8, 3.4, 6.2], [side * 59.5, 8.2, z], m.dark, 0.65)
      box(components, [6.2, 0.3, 4.6], [side * 59.5, 9.95, z], m.shell, 0.2)
      for (const dx of [-4.2, 4.2]) box(components, [1.1, 1.2, 5.2], [side * 59.5 + dx, 7.1, z], m.silver)
      // Companion MLCC ceramic cap beside each power phase
      box(components, [2.2, 1.2, 1.4], [side * 52.8, 7.2, z], m.copper, 0.2)
    }
  }
  for (const side of [-1, 1]) {
    for (let i = 0; i < 24; i++) {
      const x = -53 + i * 4.6
      box(components, [2.4, 1.5, 3.0], [x, 7.2, side * 62.5], i % 3 === 0 ? m.copper : m.hbm, 0.25)
      box(components, [0.9, 0.14, 7.6], [x, 6.68, side * 67.5], m.copper)
    }
  }

  // Bottom SXM high-speed mezzanine connectors & thermal standoffs
  for (const x of [-58, 58]) for (const z of [-67, 67]) cylinder(root, 3.1, 3.6, [x, 3.2, z], m.copper, [0, 0, 0], 20)
  for (const x of [-38, 0, 38]) {
    box(root, [28, 3.6, 114], [x, 1.9, 0], m.black, 0.8)
    box(root, [24, 0.6, 108], [x, 0.25, 0], m.copper)
  }
  label(root, 'NVIDIA  B300', [52, 6.2], [0, 6.72, -59.5], '#0e3a2d', '#d4d8c5', [-Math.PI / 2, 0, 0])
  return root
}

function server(m: Mats) {
  const root = new T.Group()
  box(root, [473, 437, 874], [0, 220.5, -4], m.shell, 2)
  box(root, [482.6, 442, 8], [0, 221, 441], m.dark)
  const bezel = group(root, 'gold-front-bezel')
  // Outer machined champagne-gold frame framing the deep 3D sculpted triangular grille
  for (const y of [118, 430]) box(bezel, [446, 11, 17], [0, y, 444.2], m.gold, 2.5)
  for (const x of [-217.5, 217.5]) box(bezel, [11, 322, 17], [x, 274, 444.2], m.gold, 2.5)
  diamondGrille(bezel, 424, 300, 12, [0, 274, 446.5], m, 18, 12)
  box(bezel, [116, 26, 4], [-143, 143, 451.8], m.gold, 2)
  label(bezel, 'NVIDIA', [106, 20], [-143, 143, 454.0], '#b5a170', '#1c2023')
  const io = group(root, 'front-io-and-removable-trays')
  for (let i = 0; i < 8; i++) port(io, 27, 13, [(i - 3.5) * 47, 97, 447], m, [0, 0, 0], true)
  for (const y of [27, 63]) {
    vents(io, 421, 24, [0, y, 446], m, 6)
    for (const x of [-216, 216]) box(io, [8, 23, 5], [x, y, 449], m.silver, 1)
  }
  for (const x of [-236, 236]) for (const y of [20, 116, 324, 424]) screw(root, [x, y, 447], m, 3)
  // Sheet-metal seams, service panels, embossing and fasteners on both sides.
  for (const side of [-1, 1]) {
    const g = group(root, 'side-service-panels', [side * 237, 220, -8], [0, side * Math.PI / 2, 0])
    for (let i = 0; i < 4; i++) {
      box(g, [167, 247, 1.4], [-310 + i * 207, -15, 0], m.dark, 5)
      box(g, [163, 243, 1.6], [-310 + i * 207, -15, 1], m.shell, 4)
      for (const y of [-155, 155]) screw(g, [-310 + i * 207, y, 2], m, 2.5)
    }
    for (const y of [-190, 120, 192]) box(g, [840, 1, 1], [0, y, 1], m.dark)
  }
  for (let i = 0; i < 5; i++) box(root, [420, 1, 3], [0, 439.3, -330 + i * 151], m.silver)
  const rear = group(root, 'rear-fans-and-power', [0, 0, -452.1], [0, Math.PI, 0])
  box(rear, [470, 437, 4], [0, 220, -3], m.dark)
  for (const y of [191, 334]) for (const x of [-146, 0, 146]) fan(rear, 60, [x, y, 0], m)
  for (let i = 0; i < 12; i++) port(rear, 29, 24, [(i % 6 - 2.5) * 71, i < 6 ? 35 : 86, 0], m)
  label(rear, 'DGX B300', [86, 15], [0, 428, 1])
  return root
}

function spark(m: Mats) {
  const root = new T.Group()
  // Recessed anodized black plinth with low-profile rubber base (total height 50.5 mm)
  box(root, [142, 3.8, 142], [0, 1.9, 0], m.black, 5)
  // Main champagne-gold CNC unibody shell (recessed front face to house the 3D faceted grille)
  box(root, [150, 42.6, 140], [0, 25.1, -5], m.gold, 4.2)
  // Machined outer front perimeter bezel (top, bottom, left, right) around the recessed 3D grille
  box(root, [150, 4.2, 12], [0, 44.3, 69], m.gold, 1.8)
  box(root, [150, 4.2, 12], [0, 5.9, 69], m.gold, 1.8)
  for (const x of [-72.6, 72.6]) box(root, [4.8, 42.6, 12], [x, 25.1, 69], m.gold, 1.8)

  // Precision dark shadow reveal line + chamfered champagne-gold top lid
  box(root, [148.6, 1.1, 148.6], [0, 46.8, 0], m.dark, 3.6)
  box(root, [150, 3.2, 150], [0, 48.9, 0], m.gold, 1.6)

  // Signature DGX Spark 3D sculpted triangular/diamond champagne-gold lattice front grille!
  const frontGrille = group(root, 'sculpted-diamond-front-grille')
  diamondGrille(frontGrille, 139, 34.4, 7.2, [0, 25.1, 71.2], m, 13, 3)

  // Twin vertical matte-black accent pods with chamfered gold rail tabs & crisp NVIDIA badge
  for (const x of [-58.5, 58.5]) {
    box(frontGrille, [16.5, 34.2, 2.8], [x, 25.1, 73.6], m.black, 3.2)
    box(frontGrille, [3.6, 26.5, 2.6], [x + Math.sign(x) * 4.0, 25.1, 74.6], m.gold, 1.3)
  }
  label(frontGrille, 'NVIDIA', [22, 4.8], [-59.5, 25.1, 75.25], '#080c10', '#d8cfa8', [0, 0, Math.PI / 2])

  // Precision rear I/O panel: 4x USB-C, HDMI, RJ45, dual QSFP ConnectX-7, power button + top exhaust
  const rear = group(root, 'rear-connectivity', [0, 0, -75.05], [0, Math.PI, 0])
  box(rear, [140, 38, 1.2], [0, 25, 0], m.dark, 4)
  for (const x of [-54, -37, -20, -3]) port(rear, 9, 4, [x, 19, 0.5], m)
  port(rear, 15, 7, [-47, 35, 0.5], m)
  port(rear, 14, 12, [15, 21, 0.5], m, [0, 0, 0], true)
  for (const x of [37, 58]) port(rear, 17, 10, [x, 24, 0.5], m, [0, 0, 0], true)
  cylinder(rear, 3.3, 1.2, [-65, 35, 0.5], m.silver, [Math.PI / 2, 0, 0], 20)
  box(rear, [1.2, 2.2, 1], [-65, 35, 1.3], m.green)
  vents(rear, 89, 4.5, [13, 39, 0.5], m, 2)
  return root
}

function station(m: Mats) {
  const root = new T.Group()
  box(root, [164, 12, 388], [0, 6, 0], m.black, 5)
  box(root, [180, 437, 430], [0, 231.5, 0], m.shell, 10)
  box(root, [172, 425, 5], [0, 231, 213], m.dark, 12)
  for (const y of [132, 330]) {
    box(root, [158, 184, 4], [0, y, 216], m.black, 20)
    vents(root, 138, 158, [0, y, 218.1], m, 58)
  }
  const face = group(root, 'crossed-front-fascia')
  // Broad triangular metal cheeks form the characteristic X around the vents.
  for (const side of [-1, 1]) {
    const shape = new T.Shape()
    shape.moveTo(side * 84, 346); shape.lineTo(side * 5, 232); shape.quadraticCurveTo(0, 228, side * 5, 221); shape.lineTo(side * 84, 110); shape.closePath()
    part(face, new T.ExtrudeGeometry(shape, { depth: 3, bevelEnabled: true, bevelSize: 1.5, bevelThickness: 1, bevelSegments: 2, steps: 1 }), m.shell, [0, 0, 219])
  }
  label(root, 'NVIDIA', [44, 9], [-65, 154, 223.5], '#30343b', '#c4b998', [0, 0, Math.PI / 2])
  label(root, 'DGX STATION', [71, 8], [0, 433, 216.5], '#151b20', '#a5aca9')
  for (const x of [-29, -10, 10, 29]) port(root, x < 0 ? 12 : 8, x < 0 ? 6 : 4, [x, 29, 217], m)
  cylinder(root, 4.5, 1, [61, 30, 218], m.black, [Math.PI / 2, 0, 0]); box(root, [1, 3, .4], [61, 30, 219], m.green)
  for (const side of [-1, 1]) {
    const g = group(root, 'side-panel', [side * 90, 225, -2], [0, side * Math.PI / 2, 0])
    box(g, [386, 382, .6], [0, 0, 0], m.dark, 8)
    box(g, [380, 376, .7], [0, 0, .7], m.shell, 8)
    vents(g, 90, 214, [-130, 1, 1.3], m, 46)
    for (const x of [-181, 181]) for (const y of [-182, 182]) screw(g, [x, y, 1.4], m)
  }
  const rear = group(root, 'rear-connectivity-and-exhaust', [0, 0, -215.2], [0, Math.PI, 0])
  box(rear, [157, 410, 1], [0, 230, 0], m.dark, 3)
  for (const y of [245, 368]) fan(rear, 50, [0, y, 1], m)
  for (let i = 0; i < 4; i++) port(rear, 11, 7, [-58, 242 + i * 20, 1], m)
  for (const x of [-36, 0, 36]) port(rear, 21, 12, [x, 166, 1], m, [0, 0, 0], true)
  for (let i = 0; i < 4; i++) vents(rear, 117, 10, [0, 100 + i * 14, 1], m, 2)
  port(rear, 29, 22, [-46, 52, 1], m); vents(rear, 69, 44, [27, 52, 1], m, 9)
  return root
}

// Collapse static detail geometry by material. Named assemblies remain in the
// GLB for inspection, while thousands of screws/vents never become draw calls.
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
  const m = materials()
  const model = isGeForceProductId(id) ? buildGeForceModel(id, nvidiaLabels) : id.endsWith('nvl72') ? rack(id, m) : id === 'nvidia-dgx-b300' ? server(m) : id === 'nvidia-b300-sxm' ? gpu(m) : id === 'nvidia-dgx-spark' ? spark(m) : station(m)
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
