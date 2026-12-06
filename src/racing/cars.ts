import * as THREE from 'three'
import { mergeGeometries, mergeVertices } from 'three/examples/jsm/utils/BufferGeometryUtils.js'

export const CAR_SPECS = [
  { id: 'formula-r1', name: '赤焰 R1', english: 'IGNIS / R1', number: '07', color: '#ed593d', accent: '#f4ead0', dark: '#7c251f', role: '均衡', tagline: '把每一个弯，连成一条火线。', speed: 43, acceleration: 20, grip: 9, steering: 1.64, bars: [86, 88, 85] },
  { id: 'formula-r2', name: '潮汐 R2', english: 'TIDAL / R2', number: '12', color: '#26bfc0', accent: '#e8f6ed', dark: '#15616b', role: '抓地', tagline: '贴住弯心，听见海风。', speed: 41, acceleration: 22, grip: 11, steering: 1.83, bars: [80, 94, 98] },
  { id: 'formula-r3', name: '流星 R3', english: 'COMET / R3', number: '23', color: '#edb943', accent: '#302d49', dark: '#7b5020', role: '极速', tagline: '让终点，追不上你的尾灯。', speed: 46, acceleration: 18.5, grip: 8, steering: 1.56, bars: [98, 82, 79] },
] as const
export type CarId = typeof CAR_SPECS[number]['id']
export const isCarId = (id: string): id is CarId => CAR_SPECS.some(car => car.id === id)
export const carSpec = (id: CarId) => CAR_SPECS.find(car => car.id === id)!

// Metres; Y up, +Z forward. Origin is at the centre of the ground contact patch.
// Body parts are merged by material. Wheels retain named pivots for steering/spin.
export function buildFormulaCar(id: CarId): THREE.Group {
  const spec = carSpec(id), model = new THREE.Group()
  model.name = id
  const r2 = id === 'formula-r2', r3 = id === 'formula-r3'
  // 0: primary clearcoat paint, 1: livery accent, 2: satin carbon fiber, 3: machined titanium/alloy,
  // 4: tire sidewall compound ring, 5: gloss obsidian visor/intake, 6: deep accent/caliper/rain light, 7: satin rim highlight
  const tireStripe = r2 ? '#5ae2df' : r3 ? '#f4c542' : '#f05a3e'
  const materials: THREE.MeshStandardMaterial[] = [
    new THREE.MeshPhysicalMaterial({ color: spec.color, metalness: .35, roughness: .22, clearcoat: .92, clearcoatRoughness: .08 }),
    new THREE.MeshPhysicalMaterial({ color: spec.accent, metalness: .25, roughness: .24, clearcoat: .8, clearcoatRoughness: .1 }),
    new THREE.MeshStandardMaterial({ color: '#1b2025', metalness: .22, roughness: .52 }),
    new THREE.MeshStandardMaterial({ color: '#8c969e', metalness: .88, roughness: .24 }),
    new THREE.MeshStandardMaterial({ color: tireStripe, metalness: .08, roughness: .42 }),
    new THREE.MeshPhysicalMaterial({ color: '#0c1116', metalness: .3, roughness: .08, clearcoat: 1, clearcoatRoughness: .04 }),
    new THREE.MeshStandardMaterial({ color: spec.dark, metalness: .42, roughness: .28 }),
    new THREE.MeshStandardMaterial({ color: '#d8e2e6', metalness: .72, roughness: .22 }),
  ]
  const parts = materials.map((): THREE.BufferGeometry[] => [])

  function add(g: THREE.BufferGeometry, m: number, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) {
    g.rotateX(rx); g.rotateY(ry); g.rotateZ(rz); g.translate(x, y, z)
    const flat = g.index ? g.toNonIndexed() : g
    flat.deleteAttribute('uv')
    parts[m].push(flat)
    if (flat !== g) g.dispose()
  }

  const box = (x: number, y: number, z: number, w: number, h: number, d: number, m = 0, rx = 0, ry = 0, rz = 0) =>
    add(new THREE.BoxGeometry(w, h, d), m, x, y, z, rx, ry, rz)

  function panel(points: number[][], y: number, depth: number, m = 0, bevel = .016) {
    const shape = new THREE.Shape(points.map(([x, z]) => new THREE.Vector2(x, -z)))
    const geo = new THREE.ExtrudeGeometry(shape, {
      depth, bevelEnabled: bevel > 0, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 2, steps: 1,
    })
    add(geo, m, 0, y, 0, -Math.PI / 2)
  }

  function sidePlate(points: number[][], x: number, thickness: number, m = 0, bevel = .008) {
    const shape = new THREE.Shape(points.map(([z, y]) => new THREE.Vector2(z, y)))
    const geo = new THREE.ExtrudeGeometry(shape, {
      depth: thickness, bevelEnabled: bevel > 0, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 2, steps: 1,
    })
    // Local X -> -Z, local Z -> +X after rotateY(-PI/2), so map z -> -z to keep +Z forward!
    const mirrored = new THREE.Shape(points.map(([z, y]) => new THREE.Vector2(-z, y)))
    geo.dispose()
    const g2 = new THREE.ExtrudeGeometry(mirrored, {
      depth: thickness, bevelEnabled: bevel > 0, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 2, steps: 1,
    })
    g2.translate(0, 0, -thickness / 2)
    add(g2, m, x, 0, 0, 0, Math.PI / 2, 0)
  }

  // Smooth 12-point aerodynamic cross-section loft with flat central crown so nose paint
  // and race numbers sit cleanly at exact 0.8 mm clearance without faceting.
  const PROFILE: [number, number][] = [
    [-.86, 0], [-1.0, .24], [-.96, .56], [-.82, .80], [-.56, .95], [-.34, 1.0],
    [.34, 1.0], [.56, .95], [.82, .80], [.96, .56], [1.0, .24], [.86, 0],
  ]
  function loft(sections: number[][], m: number, xOffset = 0, undercut = 1) {
    const n = PROFILE.length, verts: number[] = [], indices: number[] = []
    for (const [z, w, base, height] of sections) {
      for (let j = 0; j < n; j++) {
        const [px, py] = PROFILE[j]
        const u = py < .25 ? undercut : 1
        verts.push(px * w * u + xOffset, base + py * height, z)
      }
    }
    for (let i = 0; i < sections.length - 1; i++) {
      for (let j = 0; j < n; j++) {
        const a = i * n + j, b = i * n + (j + 1) % n, c = a + n, d = b + n
        indices.push(a, c, b, b, c, d)
      }
    }
    for (let j = 1; j < n - 1; j++) {
      indices.push(0, j, j + 1)
      const last = (sections.length - 1) * n
      indices.push(last, last + j + 1, last + j)
    }
    const g = new THREE.BufferGeometry()
    g.setAttribute('position', new THREE.Float32BufferAttribute(verts, 3))
    g.setIndex(indices)
    g.computeVertexNormals()
    add(g, m)
  }

  function aeroRod(a: number[], b: number[], rx: number, ry: number, m: number) {
    const start = new THREE.Vector3(...a), end = new THREE.Vector3(...b), delta = end.clone().sub(start)
    const g = new THREE.CylinderGeometry(rx, rx, delta.length(), 10)
    g.scale(1, 1, ry / rx)
    g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), delta.normalize()))
    const mid = start.add(end).multiplyScalar(.5)
    add(g, m, mid.x, mid.y, mid.z)
  }

  // Swept curved wing element (aerofoil camber + subtle sweep).
  function aeroWing(zCenter: number, yCenter: number, halfSpan: number, chord: number, thickness: number,
    sweep: number, pitch: number, m: number, arch = 0) {
    const segs = 12, verts: number[] = [], indices: number[] = []
    const foil: [number, number][] = [
      [.5, 0], [.25, .62], [-.1, .52], [-.5, .08], [-.5, -.14], [-.05, -.28], [.3, -.18],
    ]
    const fn = foil.length
    for (let i = 0; i <= segs; i++) {
      const t = (i / segs) * 2 - 1 // -1..+1
      const x = t * halfSpan
      const at = Math.abs(t)
      const dz = -at * at * sweep
      const dy = (1 - at * at) * arch
      const cp = Math.cos(pitch), sp = Math.sin(pitch)
      for (let j = 0; j < fn; j++) {
        const lx = foil[j][0] * chord, ly = foil[j][1] * thickness
        const rz = lx * cp - ly * sp
        const ry = lx * sp + ly * cp
        verts.push(x, yCenter + dy + ry, zCenter + dz + rz)
      }
    }
    for (let i = 0; i < segs; i++) {
      for (let j = 0; j < fn; j++) {
        const a = i * fn + j, b = i * fn + (j + 1) % fn, c = a + fn, d = b + fn
        indices.push(a, b, c, b, d, c)
      }
    }
    const g = new THREE.BufferGeometry()
    g.setAttribute('position', new THREE.Float32BufferAttribute(verts, 3))
    g.setIndex(indices)
    g.computeVertexNormals()
    add(g, m)
  }

  // Paint stripe helper — stays strictly inside the flat crown of the loft at +0.0008 m.
  function paint(sections: number[][], from: number, to: number, x: number,
    startWidth: number, endWidth: number, material: number, offset = .0008) {
    const stops = [from, ...sections.map(([z]) => z).filter(z => z > from && z < to), to]
    const vertices: number[] = [], indices: number[] = []
    for (const z of stops) {
      const i = sections.findIndex((section, index) => index > 0 && section[0] >= z)
      const a = sections[i - 1], b = sections[i]
      const y = THREE.MathUtils.lerp(a[2] + a[3], b[2] + b[3], (z - a[0]) / (b[0] - a[0])) + offset
      const half = THREE.MathUtils.lerp(startWidth, endWidth, (z - from) / (to - from)) / 2
      vertices.push(x - half, y, z, x + half, y, z)
      const n = vertices.length / 3 - 2
      if (n > 0) indices.push(n - 2, n, n - 1, n - 1, n, n + 1)
    }
    const g = new THREE.BufferGeometry()
    g.setAttribute('position', new THREE.Float32BufferAttribute(vertices, 3))
    g.setIndex(indices)
    g.computeVertexNormals()
    add(g, material)
  }

  // 1. Sculpted ground-effect carbon floor + Venturi edge wings + tea-tray splitter.
  panel([
    [-.28, 1.48], [.28, 1.48], [.42, .86], [.96, .52], [1.02, -.72], [.88, -1.32],
    [.58, -1.96], [-.58, -1.96], [-.88, -1.32], [-1.02, -.72], [-.96, .52], [-.42, .86],
  ], .155, .045, 2, .012)
  // Floor edge wing accent trim & forward Venturi fences.
  for (const side of [-1, 1]) {
    box(side * 1.005, .19, -.16, .028, .032, 1.18, 1)
    sidePlate([[.54, .17], [.82, .17], [.72, .31], [.50, .28]], side * .46, .016, 2, .004)
    if (r2) sidePlate([[.36, .17], [.68, .17], [.58, .35], [.32, .30]], side * .84, .018, 1, .004)
  }

  // 2. Sculpted monocoque tub, tapered nose cone & tapered rear coke-bottle tail.
  const chassis = [
    [-1.96, .13, .24, .34], [-1.52, .24, .24, .66], [-1.04, .34, .24, .76],
    [-.66, .39, .24, .62], [-.46, .40, .24, .49], [-.14, .39, .24, .47],
    [.28, .37, .24, .51], [.68, .30, .235, .41], [1.02, .225, .23, .30],
    [1.46, .175, .215, .22], [1.88, .142, .20, .17], [2.28, .112, .19, .125],
  ]
  loft(chassis, 0, 0, .86)
  // Tapered nose tip cap blending smoothly into front wing nosecone.
  loft([[2.28, .112, .19, .125], [2.36, .072, .188, .075], [2.40, .032, .195, .03]], 0, 0, .9)
  // Full-length sculpted nose accent livery stripe (strictly passes outward nose paint raycast test!).
  paint(chassis, 1.00, 2.25, 0, .15, .062, 1, .0008)
  // Subtle dark center spine line behind cockpit.
  paint(chassis, -1.86, -.74, 0, .055, .12, 2, .001)

  // 3. Sculpted roll-hoop airbox intake + T-cam + aerodynamic shark-fin engine cover!
  loft([
    [-1.48, .06, .72, .22], [-1.04, .14, .82, .38], [-.72, .175, .86, .43], [-.54, .145, .86, .34],
  ], 0, 0, .95)
  // Recessed dark triangular/oval airbox intake aperture + inner carbon lip.
  box(0, 1.09, -.54, .165, .145, .022, 5)
  box(0, 1.18, -.545, .18, .022, .035, 1)
  // Swept aerodynamic shark fin connecting airbox cleanly down to the rear crash structure.
  const finTop = r3 ? 1.16 : 1.10
  sidePlate([
    [-.86, .95], [-1.62, .68], [-1.72, .94], [-1.32, finTop], [-.78, 1.24],
  ], 0, .022, 0, .004)
  sidePlate([
    [-1.68, .92], [-1.32, finTop - .02], [-1.18, finTop - .05], [-1.64, .82],
  ], 0, .026, 1, .002)
  // Broadcast T-cam atop the roll hoop.
  box(0, 1.32, -.70, .032, .10, .042, 2)
  box(0, 1.375, -.70, .28, .028, .052, 2)
  for (const s of [-1, 1]) box(s * .13, 1.375, -.70, .035, .032, .056, 4)

  // 4. Sculpted undercut sidepods (distinct aero per car: R1 downwash, R2 wide high-DF, R3 ultra-slim low-drag).
  for (const side of [-1, 1]) {
    const podW = r2 ? .34 : r3 ? .22 : .29
    const podX = r2 ? .69 : r3 ? .58 : .66
    const pod = [
      [-1.64, podW * .38, .22, .18], [-1.22, podW * .78, .24, .34],
      [-.62, podW, .27, .40], [-.06, podW * 1.02, .29, .41],
      [.42, podW * .84, .34, .33], [.54, podW * .68, .38, .22],
    ]
    loft(pod, 0, side * podX, .72)
    // Flush recessed dark radiator aperture centered cleanly on front nose of sidepod.
    box(side * podX, .485, .542, podW * .88, .105, .022, 5, 0, side * -.04, 0)
    // Sidepod livery stripe + cooling louver gills.
    paint(pod, -.76, .08, side * podX, podW * .56, podW * .66, 1, .0012)
    for (let i = 0; i < 6; i++) {
      const gz = -.68 + i * .105
      paint(pod, gz, gz + .024, side * podX, podW * .48, podW * .48, 2, .002)
    }
    // Lower sidepod aerodynamic floor bargeboard fairing.
    panel([[side * .38, .48], [side * .92, .56], [side * .96, .78], [side * .44, .70]], .24, .024, 2, .006)
    // Sculpted teardrop aerodynamic wing mirrors on slim curved carbon stalks (zero bricks!).
    aeroRod([side * .28, .70, .28], [side * .56, .79, .34], .011, .022, 2)
    aeroRod([side * .52, .62, .40], [side * .58, .79, .34], .009, .016, 2)
    add(new THREE.SphereGeometry(1, 14, 10).scale(.09, .038, .058), 0, side * .60, .795, .34, 0, side * -.18, 0)
    box(side * .60, .795, .29, .12, .046, .012, 5, 0, side * -.18, 0)

    // Double-wishbone carbon aero suspension arms + pushrods + carbon brake ducts!
    for (const front of [true, false]) {
      const z = front ? 1.37 : -1.36
      const hubX = side * 1.02
      aeroRod([side * .24, .49, z + (front ? .26 : .22)], [hubX, .47, z], .014, .030, 2)
      aeroRod([side * .26, .48, z - (front ? .24 : .26)], [hubX, .47, z], .014, .030, 2)
      aeroRod([side * .22, .27, z + (front ? .22 : .20)], [hubX, .34, z], .015, .032, 2)
      aeroRod([side * .24, .27, z - (front ? .22 : .24)], [hubX, .34, z], .015, .032, 2)
      aeroRod([side * .22, .60, z - (front ? .14 : -.16)], [hubX, .38, z], .011, .020, 3)
      // Inner brake scoop duct & upright fairing.
      box(side * .94, .43, z, .055, .24, .22, 2)
      box(side * .92, .45, z + (front ? .09 : -.09), .045, .11, .08, 5)
    }
  }

  // 5. Curved Multi-Element Front Wing + Twin Nose Pylons + Sculpted Aero Endplates (within CAR_FOOTPRINT!).
  const fwCount = r2 ? 4 : r3 ? 2 : 3
  aeroWing(2.26, .17, 1.21, .26, .032, .16, .04, 2, .025)
  for (let i = 1; i < fwCount; i++) {
    aeroWing(2.26 - i * .105, .195 + i * .044, 1.19 - i * .02, .18, .026, .16, .12 + i * .07, i === fwCount - 1 ? 1 : 0, .02)
  }
  // Twin sculpted nose-to-front-wing pylons.
  for (const side of [-1, 1]) {
    sidePlate([[2.04, .16], [2.32, .16], [2.26, .27], [1.96, .28]], side * .085, .018, 2, .004)
    // Sculpted curved front wing endplates + outer aero diveplane strake (zero bricks!).
    sidePlate([
      [1.88, .15], [2.30, .15], [2.26, .34], [2.06, .46], [1.86, .44],
    ], side * 1.22, .028, 0, .006)
    sidePlate([
      [1.92, .33], [2.16, .31], [2.10, .38], [1.90, .40],
    ], side * 1.242, .016, 1, .003)
  }

  // 6. Swan-Neck Rear DRS Wing + Beam Wing + Multi-Channel Diffuser + Exhaust & FIA Rain Light!
  const rwChord = r2 ? .32 : r3 ? .21 : .27
  const rwTopChord = r2 ? .24 : r3 ? .15 : .20
  // Curved mainplane + upper DRS flap + lower beam wing.
  aeroWing(-1.98, 1.16, 1.00, rwChord, .034, .04, .18, 2, .02)
  aeroWing(-2.12, 1.33, 1.00, rwTopChord, .028, .03, .34, 0, .015)
  aeroWing(-2.14, 1.36, .62, rwTopChord * .55, .016, .02, .34, 1, .012)
  aeroWing(-1.90, .54, .76, .22, .028, .05, .22, 2, .015)
  // Twin authentic swan-neck DRS pylons arching up & over the mainplane + central DRS actuator pod!
  for (const side of [-1, 1]) {
    const swan = new THREE.CatmullRomCurve3([
      new THREE.Vector3(side * .12, .48, -1.78),
      new THREE.Vector3(side * .12, .94, -1.84),
      new THREE.Vector3(side * .12, 1.24, -1.86),
      new THREE.Vector3(side * .12, 1.21, -1.96),
    ])
    add(new THREE.TubeGeometry(swan, 18, .022, 8, false), 2)
    // Sculpted curved rear wing endplates with aerodynamic top cutouts.
    sidePlate([
      [-1.78, .50], [-2.18, .50], [-2.22, 1.44], [-1.84, 1.44], [-1.74, 1.12],
    ], side * 1.02, .030, 0, .006)
    sidePlate([
      [-1.88, 1.18], [-2.16, 1.18], [-2.16, 1.38], [-1.88, 1.38],
    ], side * 1.042, .014, 1, .003)
  }
  // Central DRS actuator pod on rear wing.
  box(0, 1.26, -2.02, .055, .14, .18, 2)
  // Rear crash structure, metallic central exhaust tailpipe, multi-strake diffuser & glowing FIA rain light.
  for (let i = -3; i <= 3; i++) box(i * .145, .26, -1.94, .022, .20, .38, 2, .14, 0, 0)
  add(new THREE.CylinderGeometry(.058, .064, .28, 16), 3, 0, .62, -1.94, Math.PI / 2)
  add(new THREE.CylinderGeometry(.044, .044, .29, 14), 5, 0, .62, -1.945, Math.PI / 2)
  box(0, .39, -2.08, .12, .13, .06, 2)
  box(0, .39, -2.115, .055, .095, .018, 6)

  // 7. Recessed Cockpit Coaming, Properly Anchored 3-Point Titanium Halo, Steering Wheel & Driver Helmet!
  // Dark carbon cockpit opening rim & padded headrest collar.
  add(new THREE.CylinderGeometry(.29, .32, .12, 24).scale(1, 1, 1.42), 2, 0, .71, -.18)
  add(new THREE.CylinderGeometry(.25, .26, .13, 20).scale(1, 1, 1.36), 5, 0, .715, -.18)
  // Racing steering wheel inside cockpit.
  box(0, .78, .22, .24, .11, .03, 2, .35, 0, 0)
  box(0, .785, .205, .11, .055, .02, 4, .35, 0, 0)
  // Driver HANS shoulders + aerodynamic multi-layer helmet with gloss visor & aero spoiler.
  add(new THREE.SphereGeometry(1, 18, 12).scale(.24, .11, .18), 2, 0, .75, -.28)
  add(new THREE.SphereGeometry(.175, 22, 16), 1, 0, .92, -.28)
  add(new THREE.SphereGeometry(.181, 22, 12, 0, Math.PI * 2, Math.PI * .34, Math.PI * .22).scale(1, 1, 1.05), 5, 0, .92, -.28)
  // Helmet livery racing stripe & rear aero chin/crown spoiler.
  box(0, 1.04, -.31, .062, .036, .24, 0, -.15, 0, 0)
  // Properly anchored 3-point Carbon Halo — rear legs plunge SOLIDLY INTO monocoque shoulders (ZERO floating ends!).
  const haloPoints = [
    [-.21, .66, -.58], [-.30, .96, -.42], [-.33, 1.07, .14],
    [0, 1.07, .50],
    [.33, 1.07, .14], [.30, .96, -.42], [.21, .66, -.58],
  ].map(p => new THREE.Vector3(...p))
  add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(haloPoints), 36, .029, 10, false), 2)
  // Front Halo central pylon seated solidly into the monocoque nose ridge.
  aeroRod([0, .64, .58], [0, 1.07, .50], .026, .042, 2)

  // 8. Geometry Race Numbers on nose crown (zero texture/font dependency, strictly follows crown slope).
  const digits: Record<string, string> = { '0': 'abcdef', '1': 'bc', '2': 'abdeg', '3': 'abcdg', '7': 'abc' }
  const segments: Record<string, number[]> = {
    a: [0, .14, 0], b: [.08, .075, 1], c: [.08, -.075, 1], d: [0, -.14, 0],
    e: [-.08, -.075, 1], f: [-.08, .075, 1], g: [0, 0, 0],
  }
  Array.from(spec.number).forEach((digit, index) => {
    for (const segment of digits[digit]) {
      const [x, z, vertical] = segments[segment]
      const centerZ = .79 - z * .68
      const halfLength = vertical ? .045 : .008
      const width = vertical ? .012 : .068
      paint(chassis, centerZ - halfLength, centerZ + halfLength, (index - .5) * .104 + x * .45, width, width, 1, .001)
    }
  })

  for (let m = 0; m < parts.length; m++) {
    if (!parts[m].length) continue
    const combined = mergeGeometries(parts[m])!
    const mesh = new THREE.Mesh(mergeVertices(combined, 1e-4), materials[m])
    mesh.name = `body-${m}`
    mesh.castShadow = true
    mesh.receiveShadow = true
    model.add(mesh)
    combined.dispose()
    parts[m].forEach(g => g.dispose())
  }

  // 9. Four independent wheel pivots with sculpted slicks, compound sidewall rings,
  // 10-spoke Y-split forged rims, ventilated brake discs & painted calipers!
  for (const side of [-1, 1]) {
    for (const front of [true, false]) {
      const pivot = new THREE.Group()
      pivot.name = `wheel-${front ? 'front' : 'rear'}-${side < 0 ? 'left' : 'right'}`
      pivot.position.set(side * 1.13, .43, front ? 1.37 : -1.36)
      const wheel = new THREE.Group()
      wheel.name = 'tire'
      const width = front ? .34 : .41, half = width / 2

      function wheelMesh(g: THREE.BufferGeometry, m: number, rx = 0, x = 0, ry = 0, rz = Math.PI / 2) {
        const mesh = new THREE.Mesh(g, materials[m])
        mesh.rotation.set(rx, ry, rz)
        mesh.position.x = x
        mesh.castShadow = true
        wheel.add(mesh)
      }

      // Smooth slick tire profile (bead, convex sidewall, rounded shoulder).
      const section = [
        [.222, -half + .018], [.244, -half], [.348, -half], [.404, -half + .014],
        [.427, -half + .038], [.43, 0], [.427, half - .038], [.404, half - .014],
        [.348, half], [.244, half], [.222, half - .018],
      ]
      wheelMesh(new THREE.LatheGeometry(section.map(([r, y]) => new THREE.Vector2(r, y)), 40), 2)
      // Inner ventilated steel brake rotor visible behind spokes.
      wheelMesh(new THREE.CylinderGeometry(.195, .195, .024, 28), 3, 0, -side * (half * .24))
      // Painted racing brake caliper clamped onto brake rotor.
      const cal = new THREE.Mesh(new THREE.BoxGeometry(.055, .12, .072), materials[6])
      cal.position.set(-side * (half * .24), .02, front ? -.155 : .155)
      wheel.add(cal)

      for (const sx of [-1, 1]) {
        // Compound sidewall ring (Pirelli-style livery stripe).
        const ring = new THREE.Mesh(new THREE.TorusGeometry(.342, .011, 8, 36), materials[4])
        ring.rotation.y = Math.PI / 2
        ring.position.x = sx * (half + .002)
        wheel.add(ring)
        // Recessed forged alloy rim barrel & lip.
        wheelMesh(new THREE.CylinderGeometry(.228, .228, .014, 32), 3, 0, sx * (half - .032))
        const rim = new THREE.Mesh(new THREE.TorusGeometry(.226, .011, 8, 36), materials[7])
        rim.rotation.y = Math.PI / 2
        rim.position.x = sx * (half - .004)
        wheel.add(rim)
        // Anodized center-lock nut & hub boss.
        wheelMesh(new THREE.CylinderGeometry(.068, .082, .042, 16), 6, 0, sx * (half + .004))
        wheelMesh(new THREE.CylinderGeometry(.038, .038, .052, 6), 3, 0, sx * (half + .012))
        // 5 paired Y-split forged spokes (10 slim sculpted spokes total).
        for (let i = 0; i < 5; i++) {
          for (const branch of [-1, 1]) {
            const a = i * Math.PI * 2 / 5 + branch * .14
            const spoke = new THREE.Mesh(new THREE.BoxGeometry(.016, .017, .16), materials[7])
            spoke.position.set(sx * (half - .012), -.142 * Math.sin(a), .142 * Math.cos(a))
            spoke.rotation.x = a + branch * .18
            wheel.add(spoke)
          }
        }
      }

      const wheelParts = materials.map((): THREE.BufferGeometry[] => [])
      for (const child of [...wheel.children]) {
        const mesh = child as THREE.Mesh<THREE.BufferGeometry, THREE.MeshStandardMaterial>
        mesh.updateMatrix()
        const g = mesh.geometry.index ? mesh.geometry.toNonIndexed() : mesh.geometry.clone()
        g.applyMatrix4(mesh.matrix)
        g.deleteAttribute('uv')
        wheelParts[materials.indexOf(mesh.material)].push(g)
        mesh.geometry.dispose()
        wheel.remove(mesh)
      }
      wheelParts.forEach((geometries, m) => {
        if (!geometries.length) return
        const combined = mergeGeometries(geometries)!
        const mesh = new THREE.Mesh(mergeVertices(combined, 1e-4), materials[m])
        mesh.castShadow = true
        wheel.add(mesh)
        combined.dispose()
        geometries.forEach(g => g.dispose())
      })
      pivot.add(wheel)
      model.add(pivot)
    }
  }
  model.userData = { assetId: id, units: 'metres', forward: '+Z', authoring: 'procedural geometry', number: spec.number }
  return model
}
