import * as T from 'three'
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js'
import { consoleProduct } from './products'
import type { ConsoleProductId } from './products'

type V = [number, number, number]
export const consoleMarkings = new Map<string, string>()

const mat = (name: string, color: string, metalness = 0.08, roughness = 0.5) =>
  Object.assign(new T.MeshStandardMaterial({ color, metalness, roughness }), { name })

function materials() {
  return {
    white: mat('console-matte-white', '#f2f3f5', 0.02, 0.52),
    gloss: Object.assign(
      new T.MeshPhysicalMaterial({ color: '#f6f7f9', roughness: 0.14, metalness: 0.02, clearcoat: 0.92, clearcoatRoughness: 0.1 }),
      { name: 'console-gloss-white' },
    ),
    shell: mat('console-graphite-shell', '#1c2023', 0.09, 0.56),
    shellDark: mat('console-matte-dark', '#14171a', 0.06, 0.68),
    black: mat('console-recess-black', '#070a0d', 0.04, 0.72),
    core: Object.assign(
      new T.MeshPhysicalMaterial({ color: '#0d1116', roughness: 0.16, metalness: 0.06, clearcoat: 0.88, clearcoatRoughness: 0.12 }),
      { name: 'console-black-center' },
    ),
    grille: mat('console-vent-grille', '#1a1f23', 0.12, 0.55),
    metal: mat('console-port-metal', '#8c969f', 0.84, 0.24),
    chrome: Object.assign(
      new T.MeshPhysicalMaterial({ color: '#cfd6dc', metalness: 0.94, roughness: 0.16, clearcoat: 0.35 }),
      { name: 'console-stand-chrome' },
    ),
    contact: mat('console-port-contacts', '#c2a666', 0.8, 0.32),
    green: Object.assign(
      new T.MeshStandardMaterial({ color: '#5ed122', emissive: '#2f820b', emissiveIntensity: 0.55, roughness: 0.42, metalness: 0.05, side: T.DoubleSide }),
      { name: 'xbox-green-vent-interior' },
    ),
    blue: Object.assign(
      new T.MeshStandardMaterial({ color: '#3aa8ff', emissive: '#1688ff', emissiveIntensity: 1.65, roughness: 0.25, metalness: 0.04 }),
      { name: 'playstation-blue-light-guide' },
    ),
  }
}

type Mats = ReturnType<typeof materials>

function part(p: T.Object3D, geometry: T.BufferGeometry, material: T.Material, pos: V = [0, 0, 0], rot: V = [0, 0, 0]) {
  const mesh = new T.Mesh(geometry, material)
  mesh.position.set(...pos)
  mesh.rotation.set(...rot)
  mesh.castShadow = true
  mesh.receiveShadow = true
  p.add(mesh)
  return mesh
}

function group(p: T.Object3D, name: string, pos: V = [0, 0, 0], rot: V = [0, 0, 0]) {
  const g = new T.Group()
  g.name = name
  g.position.set(...pos)
  g.rotation.set(...rot)
  p.add(g)
  return g
}

function box(p: T.Object3D, size: V, pos: V, m: T.Material, radius = 0, segments = 4) {
  const geo = radius > 0
    ? new RoundedBoxGeometry(...size, segments, Math.min(radius, ...size.map(v => v * 0.45)))
    : new T.BoxGeometry(...size)
  return part(p, geo, m, pos)
}

function disc(p: T.Object3D, radius: number, depth: number, pos: V, m: T.Material, rot: V = [Math.PI / 2, 0, 0], segments = 64) {
  return part(p, new T.CylinderGeometry(radius, radius, depth, segments), m, pos, rot)
}

function rounded(w: number, h: number, r: number) {
  const s = new T.Shape()
  const x = -w / 2
  const y = -h / 2
  s.moveTo(x + r, y)
  s.lineTo(x + w - r, y)
  s.quadraticCurveTo(x + w, y, x + w, y + r)
  s.lineTo(x + w, y + h - r)
  s.quadraticCurveTo(x + w, y + h, x + w - r, y + h)
  s.lineTo(x + r, y + h)
  s.quadraticCurveTo(x, y + h, x, y + h - r)
  s.lineTo(x, y + r)
  s.quadraticCurveTo(x, y, x + r, y)
  s.closePath()
  return s
}

function circleShape(r: number, segments = 96) {
  const s = new T.Shape()
  for (let i = 0; i < segments; i++) {
    const a = (i / segments) * Math.PI * 2
    const x = Math.cos(a) * r
    const y = Math.sin(a) * r
    if (i === 0) s.moveTo(x, y)
    else s.lineTo(x, y)
  }
  s.closePath()
  return s
}

function circleHole(s: T.Shape, cx: number, cy: number, r: number, segments = 12) {
  const p = new T.Path()
  for (let i = 0; i < segments; i++) {
    const a = -(i / segments) * Math.PI * 2
    const x = cx + Math.cos(a) * r
    const y = cy + Math.sin(a) * r
    if (i === 0) p.moveTo(x, y)
    else p.lineTo(x, y)
  }
  p.closePath()
  s.holes.push(p)
}

function extrude(s: T.Shape, depth: number, bevel = 0, curveSegments = 16, bevelSegments = 3) {
  return new T.ExtrudeGeometry(s, {
    depth,
    bevelEnabled: bevel > 0,
    bevelSize: bevel,
    bevelThickness: bevel,
    bevelSegments,
    steps: 1,
    curveSegments,
  })
}

function tube(p: T.Object3D, points: V[], radius: number, m: T.Material, tubularSegments = 64, radialSegments = 8) {
  return part(p, new T.TubeGeometry(new T.CatmullRomCurve3(points.map(point => new T.Vector3(...point))), tubularSegments, radius, radialSegments, false), m)
}

function marking(p: T.Object3D, name: string, svg: string, size: [number, number], pos: V, rot: V = [0, 0, 0]) {
  const m = mat(`console-marking-${name}`, '#ffffff', 0.04, 0.52)
  m.transparent = true
  m.depthWrite = false
  consoleMarkings.set(m.name, svg)
  part(p, new T.PlaneGeometry(...size), m, pos, rot)
}

function textMark(p: T.Object3D, text: string, size: [number, number], pos: V, color = '#767e83', rot: V = [0, 0, 0]) {
  const width = Math.max(240, text.length * 92)
  marking(
    p,
    text,
    `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="128"><text x="${width / 2}" y="94" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="600" font-size="84" letter-spacing="10" fill="${color}">${text}</text></svg>`,
    size,
    pos,
    rot,
  )
}

function xboxButton(p: T.Object3D, pos: V, radius: number, m: Mats, darkOnLight = false) {
  // Subtle recessed bezel + clean vector emblem
  disc(p, radius + 0.9, 0.5, [pos[0], pos[1], pos[2] - 0.15], darkOnLight ? m.grille : m.black, [Math.PI / 2, 0, 0], 48)
  disc(p, radius + 0.1, 0.65, [pos[0], pos[1], pos[2] + 0.02], darkOnLight ? m.shellDark : m.shell, [Math.PI / 2, 0, 0], 48)
  const bg = darkOnLight ? '#181c1f' : '#e6eaed'
  const fg = darkOnLight ? '#e4e7ea' : '#181c1f'
  marking(
    p,
    darkOnLight ? 'xbox-power-dark' : 'xbox-power',
    `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256"><defs><clipPath id="ball"><circle cx="128" cy="128" r="114"/></clipPath></defs><circle cx="128" cy="128" r="114" fill="${bg}"/><g fill="${fg}" clip-path="url(#ball)"><path d="M40 20Q128 74 214 246L185 246Q116 129 24 54Z"/><path d="M216 20Q128 74 42 246L71 246Q140 129 232 54Z"/></g></svg>`,
    [radius * 1.88, radius * 1.88],
    [pos[0], pos[1], pos[2] + 0.42],
  )
}

function port(p: T.Object3D, type: 'usb-a' | 'usb-c' | 'hdmi' | 'ethernet' | 'power' | 'expansion', pos: V, m: Mats) {
  const sizes = { 'usb-a': [12.5, 5.2], 'usb-c': [8.4, 3.0], hdmi: [14, 5.6], ethernet: [14, 11.8], power: [17, 7.5], expansion: [27, 5.0] }
  const [w, h] = sizes[type]
  box(p, [w + 2.2, h + 2.2, 1.4], pos, m.black, type === 'usb-c' ? 1.8 : 0.9, 3)
  const frame = rounded(w, h, type === 'usb-c' ? h * 0.48 : 0.85)
  frame.holes.push(rounded(w - 1.3, h - 1.1, type === 'usb-c' ? (h - 1.1) * 0.48 : 0.42))
  part(p, extrude(frame, 1.15, 0.08, 12, 2), m.metal, [pos[0], pos[1], pos[2] + 0.58])
  if (type === 'usb-c' || type === 'usb-a') {
    box(p, [w * 0.68, h * 0.2, 0.7], [pos[0], pos[1] - (type === 'usb-a' ? h * 0.16 : 0), pos[2] + 0.88], m.grille, 0.2, 2)
  }
  if (type === 'power') {
    for (const dx of [-4, 4]) disc(p, 1.05, 0.55, [pos[0] + dx, pos[1], pos[2] + 1.5], m.metal, [Math.PI / 2, 0, 0], 16)
  } else {
    const count = type === 'ethernet' ? 8 : 4
    for (let i = 0; i < count; i++) {
      box(p, [0.58, 0.42, 0.25], [pos[0] - w / 3 + i * (w / (type === 'ethernet' ? 11 : 5)), pos[1] - h / 4, pos[2] + 1.55], m.contact)
    }
  }
}

function rearConnections(root: T.Object3D, xbox: boolean, w: number, h: number, d: number, m: Mats) {
  const p = group(root, 'rear-ports-and-exhaust', [0, 0, -d / 2 - 0.3], [0, Math.PI, 0])
  const panelWidth = xbox ? Math.min(w - 14, 126) : 44
  box(p, [panelWidth, h - 24, 1.2], [0, h / 2 + 2, 0], m.shellDark, 2.2, 3)
  for (let y = h * 0.48; y < h - 18; y += 5.2) {
    box(p, [panelWidth - 8, 2.4, 0.7], [0, y, 0.72], m.black, 0.5, 2)
    for (const x of [-panelWidth * 0.28, 0, panelWidth * 0.28]) box(p, [1.1, 2.4, 0.85], [x, y, 0.9], m.grille)
  }
  const y0 = 26
  port(p, 'power', [0, y0, 0.9], m)
  port(p, 'hdmi', [0, y0 + 23, 0.9], m)
  port(p, 'ethernet', [0, y0 + 47, 0.9], m)
  for (const dy of [72, 85]) port(p, 'usb-a', [0, y0 + dy, 0.9], m)
  if (xbox) port(p, 'expansion', [0, y0 + 107, 0.9], m)
  for (const x of [-panelWidth / 2 + 4.5, panelWidth / 2 - 4.5]) {
    for (const y of [16, h - 14]) {
      disc(p, 1.25, 0.4, [x, y, 0.9], m.black, [Math.PI / 2, 0, 0], 12)
      box(p, [1.3, 0.24, 0.2], [x, y, 1.18], m.metal)
    }
  }
}

function seriesX(m: Mats) {
  const root = new T.Group()
  const body = group(root, 'series-x-tower')
  const [w, h, d] = consoleProduct('microsoft-xbox-series-x').dimensions // 151 x 301 x 151 mm

  // Main carbon-black tower: compensate outer bevel so exact final width/depth = 151 x 151 mm
  const bevel = 1.4
  const wallT = 4.6
  const walls = rounded(w - bevel * 2, d - bevel * 2, 3.6)
  walls.holes.push(rounded(w - wallT * 2, d - wallT * 2, 2.2))
  part(body, extrude(walls, h - 6.8, bevel, 24, 4), m.shell, [0, 3.6, 0], [-Math.PI / 2, 0, 0])

  // Solid recessed bottom skirt & signature circular integrated stand
  box(body, [w - 4, 4.2, d - 4], [0, 4.4, 0], m.shellDark, 1.8, 3)
  disc(body, 61, 2.8, [0, 1.4, 0], m.shellDark, [0, 0, 0], 80)
  part(body, new T.TorusGeometry(58, 0.9, 12, 80), m.black, [0, 0.9, 0], [Math.PI / 2, 0, 0])

  // Signature concave top dish built cleanly per-cell (zero long-triangle crease artifacts)
  const top = group(root, 'concave-green-top-vent')
  const spacing = 12.2
  const holeR = 4.55
  const dishDepth = 6.2
  const dishRadius = 72.0
  const topMat = mat('xbox-matte-top-grille', '#171c1f', 0.05, 0.72)

  // Solid inner border collar around the 11x11 array
  const rimFrame = rounded(w - wallT * 2 + 1.0, d - wallT * 2 + 1.0, 2.0)
  rimFrame.holes.push(rounded(spacing * 11 - 0.1, spacing * 11 - 0.1, 1.2))
  part(top, extrude(rimFrame, 3.0, 0.2, 16, 2), topMat, [0, h - 3.6, 0], [-Math.PI / 2, 0, 0])

  // Deep interior fan shroud & 7-blade exhaust rotor visible through the apertures
  box(top, [w - 10, 1.5, d - 10], [0, h - 22, 0], m.black, 1, 2)
  disc(top, 59, 1.8, [0, h - 19, 0], m.shellDark, [0, 0, 0], 64)
  disc(top, 18, 3.2, [0, h - 16.5, 0], m.grille, [0, 0, 0], 40)
  for (let i = 0; i < 7; i++) {
    const a = (i * Math.PI * 2) / 7
    const blade = box(top, [36, 1.6, 12], [Math.cos(a) * 34, h - 17, Math.sin(a) * 34], m.grille, 0.5, 2)
    blade.rotation.set(0.26, -a, 0)
  }

  // Build each cell as a tilted concave tile with a circular bore + vivid Xbox green inner sleeve
  const cellShape = rounded(spacing + 0.08, spacing + 0.08, 0.1)
  circleHole(cellShape, 0, 0, holeR, 18)
  const cellTemplate = extrude(cellShape, 2.4, 0, 12, 1)
  cellTemplate.rotateX(-Math.PI / 2)

  for (let row = -5; row <= 5; row++) {
    for (let col = -5; col <= 5; col++) {
      const x = col * spacing
      const z = row * spacing
      const r2 = (x * x + z * z) / (dishRadius * dishRadius)
      const falloff = Math.max(0, 1 - r2)
      const dip = dishDepth * falloff * falloff
      const slope = r2 < 1 ? (4 * dishDepth * falloff) / (dishRadius * dishRadius) : 0
      const tile = cellTemplate.clone()
      const pos = tile.getAttribute('position')
      for (let i = 0; i < pos.count; i++) {
        const wx = x + pos.getX(i)
        const wz = z + pos.getZ(i)
        const wr2 = (wx * wx + wz * wz) / (dishRadius * dishRadius)
        const wDip = dishDepth * Math.max(0, 1 - wr2) ** 2
        pos.setY(i, pos.getY(i) - wDip)
      }
      tile.computeVertexNormals()
      part(top, tile, topMat, [x, h - 3.0, z])

      // Green inner sleeve starts just 1.1mm below the top lip so the iconic green parallax glows cleanly
      const sleeve = part(top, new T.CylinderGeometry(holeR - 0.12, holeR - 0.25, 6.2, 18, 1, true), m.green, [x, h - 4.8 - dip, z])
      sleeve.rotation.set(-slope * z * 0.4, 0, slope * x * 0.4)
    }
  }
  cellTemplate.dispose()

  // Front fascia: crisp disc slot recess, eject button, illuminated Xbox button, USB-A & pairing button
  const front = group(root, 'front-disc-drive-and-controls')
  box(front, [4.2, 130, 0.8], [-44, 112, d / 2 - 0.15], m.shellDark, 1.0, 3)
  box(front, [2.2, 126, 1.0], [-44, 112, d / 2 + 0.05], m.black, 0.5, 2)
  disc(front, 2.3, 0.7, [-44, 38, d / 2 + 0.2], m.shellDark, [Math.PI / 2, 0, 0], 24)
  disc(front, 1.35, 0.85, [-44, 38, d / 2 + 0.28], m.metal, [Math.PI / 2, 0, 0], 20)
  xboxButton(front, [45, 263, d / 2 + 0.05], 8.2, m, false)
  port(front, 'usb-a', [44, 36, d / 2 - 0.15], m)
  disc(front, 2.2, 0.65, [44, 51, d / 2 + 0.2], m.black, [Math.PI / 2, 0, 0], 24)
  textMark(front, 'XBOX', [28, 6.2], [0, 14, d / 2 + 0.22], '#6d777d')

  rearConnections(root, true, w, h, d, m)
  return root
}

function seriesS(m: Mats) {
  const root = new T.Group()
  const [w, h, d] = consoleProduct('microsoft-xbox-series-s').dimensions // 65 x 275 x 151 mm
  const body = group(root, 'series-s-white-enclosure')

  // Seamless Robot White chassis with soft 3.6mm outer bevels
  const shellThickness = 4.6
  box(body, [w - shellThickness + 1.2, h, d], [shellThickness / 2 - 0.6, h / 2, 0], m.white, 3.6, 5)

  // Left-face precision faceplate with 96-segment true circular opening (fixes jagged polygon bug)
  const ventY = 186
  const ventR = 59.5
  const cover = rounded(d - 0.6, h - 0.6, 3.2)
  circleHole(cover, 0, ventY - h / 2, ventR + 0.7, 96)
  part(body, extrude(cover, shellThickness, 0.55, 24, 3), m.white, [-w / 2 + shellThickness + 0.5, h / 2, 0], [0, -Math.PI / 2, 0])

  // Flush-mounted matte-black circular cooling grille (strictly recessed/flush, never floating outside body!)
  const vent = group(root, 'circular-side-cooling-grille', [-w / 2 + 0.35, ventY, 0], [0, -Math.PI / 2, 0])

  // Inner dark shroud cavity + curved 9-blade axial fan + hub + stator struts
  disc(vent, ventR + 0.6, 1.0, [0, 0, -5.2], m.black, [Math.PI / 2, 0, 0], 96)
  part(vent, new T.CylinderGeometry(ventR + 0.6, ventR + 0.6, 5.2, 96, 1, true), m.black, [0, 0, -2.6], [Math.PI / 2, 0, 0])
  disc(vent, 17, 2.4, [0, 0, -3.5], m.grille, [Math.PI / 2, 0, 0], 48)
  for (let i = 0; i < 9; i++) {
    const a = (i * Math.PI * 2) / 9
    const blade = box(vent, [26, 9.5, 1.5], [Math.cos(a) * 35, Math.sin(a) * 35, -3.5], m.grille, 0.6, 2)
    blade.rotation.set(0.22, 0.16, a + 0.42)
  }
  for (let i = 0; i < 3; i++) {
    const a = (i * Math.PI * 2) / 3 + 0.5
    const strut = box(vent, [56, 2.2, 1.0], [Math.cos(a) * 28, Math.sin(a) * 28, -2.0], m.shellDark, 0.4, 2)
    strut.rotation.z = a
  }

  // Smooth 96-segment outer black ring + flush precision circular micro-perforation disc
  const grilleShape = circleShape(ventR + 0.15, 96)
  const holePitch = 4.6
  for (let row = -12; row <= 12; row++) {
    for (let col = -12; col <= 12; col++) {
      const hx = (col + (row % 2 === 0 ? 0 : 0.5)) * holePitch
      const hy = row * (holePitch * 0.866)
      if (Math.hypot(hx, hy) < ventR - 3.6) circleHole(grilleShape, hx, hy, 1.38, 12)
    }
  }
  part(vent, extrude(grilleShape, 1.1, 0, 12, 1), m.shellDark, [0, 0, -1.25])

  // Subtle dark-grey flush border ring transitioning smoothly between white shell and black vent
  part(vent, new T.TorusGeometry(ventR + 0.35, 0.55, 12, 96), m.black, [0, 0, -0.1])

  // Front fascia: crisp dark-on-white Xbox button, pairing button, USB-A, subtle XBOX logo
  const front = group(root, 'front-power-pairing-and-usb')
  xboxButton(front, [0, 246, d / 2 - 0.05], 6.8, m, true)
  port(front, 'usb-a', [0, 27, d / 2 - 0.15], m)
  disc(front, 1.9, 0.5, [0, 41, d / 2 + 0.2], m.shellDark, [Math.PI / 2, 0, 0], 24)
  textMark(front, 'XBOX', [24, 5.2], [0, 227, d / 2 + 0.18], '#8a9297')

  // Secondary lower side intake dots (recessed cleanly flush on left side)
  const intake = group(root, 'secondary-side-intake', [-w / 2 - 0.02, 52, 0], [0, -Math.PI / 2, 0])
  for (let row = 0; row < 10; row++) {
    for (let col = 0; col < 23; col++) {
      disc(intake, 0.82, 0.35, [(col - 11) * 4.9, (row - 4.5) * 4.9, 0], m.shellDark, [Math.PI / 2, 0, 0], 10)
    }
  }

  // Low-profile rubber feet
  for (const x of [-18, 18]) {
    for (const z of [-54, 54]) {
      disc(body, 5.2, 1.4, [x, 0.7, z], m.shellDark, [0, 0, 0], 24)
    }
  }

  rearConnections(root, true, w, h, d, m)
  return root
}

// Smooth cubic ease helpers for PS5 organic double-curved shells
function batch(root: T.Object3D) {
  for (const child of [...root.children]) if (!(child instanceof T.Mesh)) batch(child)
  const batches = new Map<T.Material, T.BufferGeometry[]>()
  for (const mesh of [...root.children]) {
    if (!(mesh instanceof T.Mesh) || Array.isArray(mesh.material)) continue
    mesh.updateMatrix()
    const geo = mesh.geometry.index ? mesh.geometry.toNonIndexed() : mesh.geometry.clone()
    geo.applyMatrix4(mesh.matrix)
    const list = batches.get(mesh.material) || []
    list.push(geo)
    batches.set(mesh.material, list)
    mesh.geometry.dispose()
    root.remove(mesh)
  }
  for (const [material, geometries] of batches) {
    const geo = mergeGeometries(geometries)
    if (!geo) throw new Error(`Cannot batch ${material.name}`)
    part(root, geo, material).name = material.name
    for (const g of geometries) g.dispose()
  }
}

export function buildConsoleModel(id: Extract<ConsoleProductId, `microsoft-${string}`>) {
  const m = materials()
  const root = id === 'microsoft-xbox-series-x' ? seriesX(m) : seriesS(m)
  root.name = id
  batch(root)
  root.scale.setScalar(0.001)
  root.updateMatrixWorld(true)
  const bounds = new T.Box3().setFromObject(root)
  const center = bounds.getCenter(new T.Vector3())
  root.position.set(-center.x, -bounds.min.y, -center.z)
  root.userData = { product: consoleProduct(id).name, provenance: '3D Studio exterior reconstruction', engineeringAccuracy: false }
  return root
}
