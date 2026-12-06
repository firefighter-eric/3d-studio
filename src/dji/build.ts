/** Photo-based exterior studies. These are intentionally NOT manufacturer CAD.
 * Authored in millimetres; the exporter converts to approximate metres.
 * Official DJI assets never pass through this builder.
 */
import * as T from 'three'
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'

type V = [number, number, number]
export interface StudySpec { slug: string; name: string; family: string }
export interface SurfaceLabel { text: string; background: string; screen?: boolean; color?: string }
export const surfaceLabels = new Map<string, SurfaceLabel>()

function materials() {
  const make = (name: string, color: string, roughness: number, metalness = 0) => new T.MeshStandardMaterial({ name, color, roughness, metalness })
  return {
    shell: make('graphite-polymer', '#353a3e', .42, .18), dark: make('rubber', '#1b2024', .68, .08),
    black: make('black-anodized', '#12161a', .26, .55), silver: make('brushed-alloy', '#9ca5ab', .26, .86),
    chrome: make('machined-steel', '#d0d6da', .16, .92),
    light: make('light-grey-polymer', '#b9bcb8', .4, .08), white: make('warm-grey-polymer', '#e2e4df', .38, .04),
    red: make('record-red', '#d14530', .3, .12), orange: make('propeller-tip', '#e06e28', .36, .1),
    gold: make('pogo-gold', '#d8b460', .24, .92),
    glass: new T.MeshPhysicalMaterial({ name: 'coated-optical-glass', color: '#102430', roughness: .04, metalness: .18, clearcoat: 1, clearcoatRoughness: .03 }),
    green: new T.MeshStandardMaterial({ name: 'status-led', color: '#8ae89c', emissive: '#42c468', emissiveIntensity: .8, roughness: .25 }),
  }
}
type Mats = ReturnType<typeof materials>

function part(parent: T.Object3D, geo: T.BufferGeometry, mat: T.Material, pos: V = [0, 0, 0], rot: V = [0, 0, 0]) {
  const mesh = new T.Mesh(geo, mat); mesh.position.set(...pos); mesh.rotation.set(...rot); parent.add(mesh); return mesh
}
function box(p: T.Object3D, size: V, pos: V, mat: T.Material, radius = 1.2, rot: V = [0, 0, 0]) {
  return part(p, new RoundedBoxGeometry(...size, 3, Math.min(radius, ...size.map(x => x / 2 - .01))), mat, pos, rot)
}
function cylinder(p: T.Object3D, radius: number, length: number, pos: V, mat: T.Material, rot: V = [0, 0, 0], bottom = radius) {
  return part(p, new T.CylinderGeometry(radius, bottom, length, 48), mat, pos, rot)
}
function sphere(p: T.Object3D, size: V, pos: V, mat: T.Material) {
  const mesh = part(p, new T.SphereGeometry(1, 48, 32), mat, pos); mesh.scale.set(...size); return mesh
}
function ring(p: T.Object3D, r: number, tube: number, pos: V, mat: T.Material, rot: V = [0, 0, 0]) {
  return part(p, new T.TorusGeometry(r, tube, 10, 72), mat, pos, rot)
}
function group(p: T.Object3D, name: string, pos: V = [0, 0, 0], rot: V = [0, 0, 0]) {
  const g = new T.Group(); g.name = name; g.position.set(...pos); g.rotation.set(...rot); p.add(g); return g
}
function beam(p: T.Object3D, a: V, b: V, width: number, depth: number, mat: T.Material) {
  const start = new T.Vector3(...a), end = new T.Vector3(...b), delta = end.clone().sub(start)
  const mesh = box(p, [width, delta.length(), depth], start.clone().add(end).multiplyScalar(.5).toArray(), mat, Math.min(width, depth) * .3)
  mesh.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), delta.normalize()); return mesh
}
function label(p: T.Object3D, text: string, size: [number, number], pos: V, bg = 'transparent', rot: V = [0, 0, 0], screen = false, color?: string) {
  const key = `label:${text}:${bg}:${screen}:${color || ''}`
  surfaceLabels.set(key, { text, background: bg, screen, color })
  const mat = new T.MeshStandardMaterial({
    name: key,
    color: '#ffffff',
    roughness: screen ? .14 : .45,
    metalness: screen ? .08 : .05,
    transparent: bg === 'transparent',
    depthWrite: bg !== 'transparent',
  })
  return part(p, new T.PlaneGeometry(...size), mat, pos, rot)
}
function screw(p: T.Object3D, pos: V, m: Mats, r = .9, rot: V = [0, 0, 0]) {
  const g = group(p, 'fastener', pos, rot)
  cylinder(g, r, .5, [0, 0, 0], m.silver, [Math.PI / 2, 0, 0])
  box(g, [r * .95, .21, .16], [0, 0, .28], m.black, .05)
  box(g, [.21, r * .95, .16], [0, 0, .29], m.black, .05)
}
function lens(p: T.Object3D, r: number, pos: V, m: Mats, rot: V = [0, 0, 0], accent?: T.Material) {
  const g = group(p, 'lens-assembly', pos, rot)
  // Precision stepped CNC anodized barrel + chamfered trim ring + recessed
  // optical baffle + aperture ring + convex multi-coated sapphire glass dome.
  const section = [
    [.54, -.04], [.58, .12], [.64, .18], [.72, .22], [.78, .26],
    [.86, .27], [.93, .23], [.98, .19], [1, .13], [1, -.12], [.54, -.12], [.54, -.04],
  ]
  const bezel = new T.LatheGeometry(section.map(([radius, z]) => new T.Vector2(radius * r, z * r)).reverse(), 64)
  part(g, bezel, m.black, [0, 0, 0], [Math.PI / 2, 0, 0])
  ring(g, r * .88, r * .026, [0, 0, r * .255], accent || m.silver)
  ring(g, r * .67, r * .018, [0, 0, r * .19], m.chrome)
  cylinder(g, r * .6, r * .08, [0, 0, r * .02], m.dark, [Math.PI / 2, 0, 0])
  ring(g, r * .36, r * .022, [0, 0, r * .07], m.black)
  cylinder(g, r * .24, r * .05, [0, 0, r * .05], m.black, [Math.PI / 2, 0, 0])
  sphere(g, [r * .58, r * .58, r * .19], [0, 0, r * .08], m.glass)
  return g
}
function slots(p: T.Object3D, pos: V, count: number, length: number, m: Mats, rot: V = [0, 0, 0], spacing = 1.8) {
  const g = group(p, 'ventilation', pos, rot)
  for (let i = 0; i < count; i++) box(g, [length, .55, .35], [0, (i - (count - 1) / 2) * spacing, 0], m.black, .2)
}
function screen(p: T.Object3D, w: number, h: number, pos: V, m: Mats, text = 'OSMO', rot: V = [0, 0, 0], depth = 2.2) {
  const g = group(p, 'display', pos, rot)
  // Subtle chamfered anodized rim + flush black display glass + active OLED face.
  box(g, [w + .6, h + .6, depth * .65], [0, 0, -depth * .12], m.silver, Math.min(2.2, Math.min(w, h) * .12))
  box(g, [w, h, depth], [0, 0, 0], m.black, Math.min(2, Math.min(w, h) * .1))
  label(g, text, [w - 2.4, h - 2.4], [0, 0, depth / 2 + .08], '#091218', [0, 0, 0], true)
  return g
}

function pocket(spec: StudySpec, variant: string, m: Mats) {
  const root = new T.Group(), pro = spec.slug.endsWith('4p')
  const h = pro ? 100 : 96
  // Split ergonomic contoured grip: lower quick-release handle base + recessed seam + main body.
  const grip = group(root, 'contoured-handgrip', [0, 0, 0], [-Math.PI / 2, 0, 0])
  sectionShell(grip, [
    [0, 12.6, -10, 10], [2.2, 15.2, -12.2, 12.2], [11.6, 15.8, -12.7, 12.7], [12.4, 15.1, -12.1, 12.1],
  ], m.shell, .52)
  sectionShell(grip, [
    [12.0, 14.9, -11.9, 11.9], [14.2, 14.9, -11.9, 11.9],
  ], m.black, .52)
  sectionShell(grip, [
    [13.8, 15.2, -12.2, 12.2], [14.8, 16.0, -12.9, 12.9], [36, 16.1, -13.1, 13.6],
    [60, 16.4, -13.5, 13.8], [h - 5, 16.8, -13.6, 13.6], [h - 1.5, 15.4, -12.4, 12.4], [h, 13.8, -11.2, 11.2],
  ], m.shell, .52)
  // Recessed rear tactile elastomer grip inlay (strictly inside shell contour).
  box(root, [21, 66, 1.0], [0, 50, -13.2], m.dark, .5)
  for (let i = -8; i <= 8; i++) box(root, [16, .45, .35], [0, 50 + i * 3.2, -13.7], m.black, .15)
  // Left microSD recess & side acoustic vents.
  box(root, [.7, 13, 2.2], [-16.1, 56, -1], m.black, .4)
  for (const x of [-16.15, 16.15]) slots(root, [x, 38, 0], 6, 9, m, [0, Math.sign(x) * Math.PI / 2, 0], 2.0)
  // Bottom USB-C port with machined collar.
  box(root, [8.6, 3.3, .8], [0, 6.2, 12.65], m.silver, 1.3)
  box(root, [7.0, 2.1, .9], [0, 6.2, 12.75], m.black, .8)
  // Rotating 2-inch OLED touchscreen with rear pivot collar bridging cleanly to the grip.
  const wide = (pro && variant === 'default') || (!pro && variant === 'alternate')
  cylinder(root, 8.2, 2.8, [0, 71, 13.6], m.black, [Math.PI / 2, 0, 0])
  ring(root, 8.2, .35, [0, 71, 14.5], m.silver)
  screen(root, wide ? 45 : 27, wide ? 27 : 45, [0, 71, 16.0], m, '4K  60', [0, 0, 0], 2.4)
  // Concave 5D thumb joystick + brushed bezel collar.
  cylinder(root, 5.2, 2.0, [-6.6, 31, 14.1], m.dark, [Math.PI / 2, 0, 0])
  cylinder(root, 4.4, 2.4, [-6.6, 31, 14.8], m.black, [Math.PI / 2, 0, 0])
  ring(root, 4.1, .45, [-6.6, 31, 16.0], m.silver)
  // Signature shutter/record button with orange accent ring.
  cylinder(root, 3.6, 1.5, [7.2, 31, 14.0], m.orange, [Math.PI / 2, 0, 0])
  cylinder(root, 2.5, 1.8, [7.2, 31, 14.3], m.black, [Math.PI / 2, 0, 0])
  // Pro dual function & zoom tactile buttons + front stereo mic pinholes.
  if (pro) {
    for (const x of [-6.6, 7.2]) {
      cylinder(root, 2.8, 1.1, [x, 45.5, 13.9], m.dark, [Math.PI / 2, 0, 0])
      ring(root, 2.7, .22, [x, 45.5, 14.4], m.black)
    }
  }
  for (const x of [-5, 5]) cylinder(root, .6, .4, [x, 91, 13.6], m.black, [Math.PI / 2, 0, 0])
  cylinder(root, .9, .3, [0, 91, 13.65], m.green, [Math.PI / 2, 0, 0])
  label(root, 'OSMO', [18, 4.6], [0, 19.5, 13.4], 'transparent', [0, 0, 0], false, '#cfd6da')
  // Stepped 3-axis motorized yaw neck.
  cylinder(root, 11.2, 5.5, [0, h + 2.4, 0], m.black)
  cylinder(root, 10.4, 3.2, [0, h + 6.2, 0], m.dark)
  ring(root, 10.6, .55, [0, h + 4.8, 0], m.silver, [Math.PI / 2, 0, 0])
  // Sculpted curved L-arm gimbal yoke (yaw -> roll elbow -> pitch motor).
  const gimbal = group(root, 'three-axis-gimbal')
  const armCurve = new T.CatmullRomCurve3([
    new T.Vector3(0, h + 6.5, -1.5),
    new T.Vector3(12, h + 8.5, -2.0),
    new T.Vector3(19.5, h + 15.5, -2.0),
    new T.Vector3(19.5, h + 30, -1.5),
  ])
  part(gimbal, new T.TubeGeometry(armCurve, 32, 4.2, 20, false), m.shell)
  cylinder(gimbal, 9.2, 9.5, [18.5, h + 30.5, -1.5], m.dark, [0, 0, Math.PI / 2])
  ring(gimbal, 9.1, .45, [23.3, h + 30.5, -1.5], m.silver, [0, Math.PI / 2, 0])
  cylinder(gimbal, 5.4, 1.2, [23.4, h + 30.5, -1.5], m.black, [0, 0, Math.PI / 2])
  // Dual-lens Pro camera head with recessed glass fascia & distinct wide/tele optics.
  box(gimbal, [29, pro ? 44 : 28, 24], [0, h + 30.5, 0], m.shell, 6.2)
  box(gimbal, [22.5, pro ? 37.5 : 22, 1.4], [0, h + 30.5, 11.6], m.black, 4.5)
  if (pro) {
    lens(gimbal, 8.8, [0, h + 39.8, 12.1], m, [0, 0, 0], m.chrome)
    lens(gimbal, 7.6, [0, h + 21.4, 12.1], m, [0, 0, 0], m.silver)
    sphere(gimbal, [.9, .9, .4], [8.5, h + 47.5, 12.2], m.green)
  } else {
    lens(gimbal, 8.8, [0, h + 30.5, 12.2], m, [0, 0, 0], m.chrome)
  }
  label(gimbal, 'DJI', [11, 4.8], [0, h + 30.5, -12.15], 'transparent', [0, Math.PI, 0], false, '#cfd6da')
  return root
}

function action(spec: StudySpec, m: Mats) {
  const root = new T.Group()
  // Precision rugged action-camera unibody (70.5 × 44.2 × 31.6 mm) with uniform edge radii.
  box(root, [70.5, 44.2, 31.6], [0, 22.1, 0], m.shell, 6.2)
  // Recessed dark elastomer front fascia strictly inside the body contour (zero overhang).
  box(root, [61.5, 35.6, 1.4], [0, 22.1, 15.35], m.dark, 4.2)
  // Flush front square OLED status display on left + transparent ACTION 6 silkscreen.
  screen(root, 24.5, 25.0, [-16.2, 24.8, 15.95], m, '4K / 60', [0, 0, 0], 1.6)
  label(root, 'ACTION 6', [25, 4.6], [-16.2, 8.6, 16.18], 'transparent', [0, 0, 0], false, '#d8dfe2')
  // Recessed color-temperature sensor & front mic pinhole.
  cylinder(root, 1.9, .6, [-1.4, 8.6, 15.95], m.black, [Math.PI / 2, 0, 0])
  sphere(root, [1.2, 1.2, .45], [-1.4, 8.6, 16.25], m.glass)
  cylinder(root, .7, .4, [-5.6, 8.6, 16.05], m.black, [Math.PI / 2, 0, 0])
  // Iconic chamfered octagonal knurled lens protector on right.
  const octShape = new T.Shape()
  const octR = 16.8
  for (let i = 0; i < 8; i++) {
    const a = Math.PI / 8 + i * Math.PI / 4
    const x = Math.cos(a) * octR, y = Math.sin(a) * octR
    if (i === 0) octShape.moveTo(x, y); else octShape.lineTo(x, y)
  }
  octShape.closePath()
  const octHole = new T.Path(); octHole.absarc(0, 0, 13.6, 0, Math.PI * 2, true); octShape.holes.push(octHole)
  const octGeo = new T.ExtrudeGeometry(octShape, { depth: 4.8, bevelEnabled: true, bevelSize: .9, bevelThickness: .9, bevelSegments: 3, curveSegments: 32 })
  const outer = part(root, octGeo, m.dark, [15.4, 22.4, 15.4])
  outer.name = 'octagonal-lens-protector'
  // Subtle rubber grip ribs on the octagon faces + crimson/silver lens accent.
  ring(root, 14.4, .45, [15.4, 22.4, 20.8], m.red)
  lens(root, 14.3, [15.4, 22.4, 19.6], m, [0, 0, 0], m.chrome)
  // Flush rear full-bleed touchscreen.
  screen(root, 58.5, 34.5, [0, 22.1, -15.65], m, '4K  60', [0, Math.PI, 0], 1.6)
  // Top quick-record button with signature crimson ring + stereo mic grille.
  box(root, [12.5, 1.4, 8.6], [19.5, 44.3, 0], m.dark, 2.2)
  ring(root, 3.2, .45, [19.5, 45.05, 0], m.red, [Math.PI / 2, 0, 0])
  cylinder(root, 2.7, .7, [19.5, 45.0, 0], m.black)
  slots(root, [-14, 44.25, 0], 4, 10, m, [Math.PI / 2, 0, 0], 1.5)
  // Flush side battery door (right) and quick-switch USB-C door (left) — zero overhang.
  box(root, [.7, 27.5, 18.5], [35.2, 22.1, 0], m.dark, .4)
  box(root, [.5, 8, 3.2], [35.55, 22.1, 0], m.black, .3)
  box(root, [.7, 24, 17.5], [-35.2, 22.1, 0], m.dark, .4)
  cylinder(root, 2.4, .7, [-35.45, 27.5, 0], m.black, [0, 0, Math.PI / 2])
  ring(root, 2.4, .28, [-35.7, 27.5, 0], m.silver, [0, Math.PI / 2, 0])
  slots(root, [-35.3, 15.5, 0], 4, 7.5, m, [0, -Math.PI / 2, 0], 1.6)
  // Bottom magnetic quick-release base with twin stainless latch clips.
  box(root, [27, 1.5, 14.5], [0, .75, 0], m.black, 1.2)
  for (const x of [-10.2, 10.2]) box(root, [4.2, 1.2, 9.5], [x, .6, 0], m.silver, .5)
  return root
}

function panorama(spec: StudySpec, m: Mats) {
  const root = new T.Group(), second = spec.slug === '360-2'
  // Sleek compact panoramic candy-bar housing (50 × 86 × 30 mm) with smooth rounded corners.
  box(root, [50, 86, 30], [0, 44, 0], second ? m.shell : m.dark, 8.2)
  // Smooth contour-matched anodized mid-frame seam ring (exact 8.2 mm corner radius).
  const seam = new T.Shape()
  const sw = 25.1, sh = 43.1, sr = 8.2
  seam.moveTo(-sw + sr, -sh); seam.lineTo(sw - sr, -sh); seam.quadraticCurveTo(sw, -sh, sw, -sh + sr)
  seam.lineTo(sw, sh - sr); seam.quadraticCurveTo(sw, sh, sw - sr, sh); seam.lineTo(-sw + sr, sh)
  seam.quadraticCurveTo(-sw, sh, -sw, sh - sr); seam.lineTo(-sw, -sh + sr); seam.quadraticCurveTo(-sw, -sh, -sw + sr, -sh)
  const seamHole = new T.Path()
  const iw = 23.6, ih = 41.6, ir = 7.0
  seamHole.moveTo(-iw + ir, -ih); seamHole.lineTo(iw - ir, -ih); seamHole.quadraticCurveTo(iw, -ih, iw, -ih + ir)
  seamHole.lineTo(iw, ih - ir); seamHole.quadraticCurveTo(iw, ih, iw - ir, ih); seamHole.lineTo(-iw + ir, ih)
  seamHole.quadraticCurveTo(-iw, ih, -iw, ih - ir); seamHole.lineTo(-iw, -ih + ir); seamHole.quadraticCurveTo(-iw, -ih, -iw + ir, -ih)
  seam.holes.push(seamHole)
  part(root, new T.ExtrudeGeometry(seam, { depth: 1.4, bevelEnabled: false, curveSegments: 24 }), m.black, [0, 44, -.7])
  // Dual opposing hemispherical fisheye optics (front & rear).
  for (const side of [-1, 1]) {
    const optical = lens(root, 18.2, [0, 64.5, side * 14.8], m, side === 1 ? [0, 0, 0] : [0, Math.PI, 0], m.chrome)
    // Protruding multi-coated hemispherical fisheye front element.
    sphere(optical, [12.8, 12.8, 9.2], [0, 0, 4.0], m.glass)
    ring(optical, 12.6, .35, [0, 0, 4.2], m.black)
  }
  // Flush front OLED touchscreen cleanly inset inside body width (zero overhang).
  screen(root, 37.5, 23.0, [0, 26.5, 14.75], m, '8K  360°', [0, 0, 0], 1.6)
  // Tactile shutter (orange ring) & mode buttons + status LED pill below screen.
  cylinder(root, 3.1, 1.0, [-10.5, 9.5, 14.85], second ? m.orange : m.silver, [Math.PI / 2, 0, 0])
  cylinder(root, 2.2, 1.2, [-10.5, 9.5, 15.05], m.black, [Math.PI / 2, 0, 0])
  cylinder(root, 2.8, 1.0, [10.5, 9.5, 14.85], m.dark, [Math.PI / 2, 0, 0])
  ring(root, 2.7, .28, [10.5, 9.5, 15.35], m.silver)
  box(root, [4.6, 1.1, .5], [0, 9.5, 15.0], m.green, .4)
  // Rear recessed elastomer grip pad + transparent OSMO 360 II silkscreen.
  box(root, [35, 25, .8], [0, 24, -14.85], m.dark, 3.2)
  label(root, second ? 'OSMO 360 II' : 'OSMO 360', [30, 5.2], [0, 24, -15.32], 'transparent', [0, Math.PI, 0], false, '#d2d8dc')
  // Flush side stereo mic vents (left) and battery/microSD door (right).
  slots(root, [-25.05, 42, 0], 7, 10, m, [0, -Math.PI / 2, 0], 1.7)
  box(root, [.7, 32, 16], [24.95, 32, 0], m.dark, .4)
  box(root, [.5, 7.5, 3.2], [25.25, 32, 0], m.black, .3)
  // Recessed bottom 1/4"-20 stainless tripod thread & magnetic quick-release base.
  box(root, [24, 1.4, 14], [0, .7, 0], m.black, 1.2)
  cylinder(root, 3.4, 1.6, [0, .8, 0], m.chrome)
  cylinder(root, 2.2, 1.7, [0, .75, 0], m.black)
  return root
}

function nano(m: Mats) {
  const root = new T.Group()
  // Upper wearable camera capsule: true stadium/pebble profile (56 × 29 × 26 mm).
  box(root, [56, 29, 26], [0, 54.5, 0], m.shell, 11.2)
  // Right-offset wide-angle optical assembly with brushed accent ring.
  lens(root, 12.2, [13.5, 54.5, 12.8], m, [0, 0, 0], m.chrome)
  // Upright horizontal transparent DJI silkscreen (no sideways rotation, no sticker patch).
  label(root, 'DJI', [14, 5.6], [-10.0, 54.5, 13.12], 'transparent', [0, 0, 0], false, '#d8dfe2')
  // Vertical recessed LED status pill + mic pinhole + flush top shutter button.
  box(root, [3.4, 7.2, .9], [-20.5, 54.5, 12.75], m.dark, 1.2)
  box(root, [1.2, 4.0, .5], [-20.5, 54.5, 13.2], m.green, .5)
  cylinder(root, .6, .4, [-15.8, 54.5, 13.0], m.black, [Math.PI / 2, 0, 0])
  box(root, [10.5, 1.0, 5.4], [-11, 69.1, 0], m.dark, 1.2)
  // Rear magnetic contact rings on the wearable capsule.
  for (const x of [-13.5, 13.5]) {
    cylinder(root, 3.6, .6, [x, 54.5, -12.95], m.silver, [Math.PI / 2, 0, 0])
    cylinder(root, 2.4, .7, [x, 54.5, -13.0], m.black, [Math.PI / 2, 0, 0])
  }
  // Precision interlocking magnetic dock rail with gold pogo contacts (clean zero-gap seat).
  box(root, [44, 4.4, 20.5], [0, 39.2, 0], m.black, 1.6)
  for (let i = -2; i <= 2; i++) cylinder(root, .65, .6, [i * 3.2, 39.2, 10.3], m.gold, [Math.PI / 2, 0, 0])
  // Lower Multifunctional Vision Dock: matching 56 mm width, rounded compact form.
  box(root, [56, 36, 23.5], [0, 19.2, 0], m.shell, 7.2)
  // Flush front OLED live-view screen strictly inside the rounded dock face.
  screen(root, 44.5, 26.5, [0, 19.2, 11.45], m, '4K  NANO', [0, 0, 0], 1.6)
  // Tactile dual magnetic quick-release side buttons + USB-C port.
  for (const side of [-1, 1]) {
    box(root, [1.4, 7.5, 9.5], [side * 28.0, 26.5, 0], m.dark, .6)
    box(root, [.5, 4.2, 6.2], [side * 28.65, 26.5, 0], m.black, .3)
  }
  box(root, [.8, 7.2, 3.1], [28.0, 11.5, 0], m.silver, 1.1)
  box(root, [.9, 5.8, 1.9], [28.1, 11.5, 0], m.black, .7)
  // Bottom quick-release mount recess.
  box(root, [24, 1.4, 13], [0, .7, 0], m.black, 1.1)
  return root
}

function propeller(p: T.Object3D, radius: number, m: Mats, blades = 2, folded = false) {
  for (let i = 0; i < blades; i++) {
    const azimuth = folded ? (i === 0 ? -.09 : .09) : i * Math.PI * 2 / blades
    const g = group(p, `blade-${i}`, [0, 0, folded ? (i === 0 ? 2 : -2) : 0], [0, azimuth, 0])
    const shape = new T.Shape(); shape.moveTo(1, -2); shape.bezierCurveTo(radius * .23, -radius * .12, radius * .63, -radius * .17, radius, -radius * .07)
    shape.quadraticCurveTo(radius * 1.04, -radius * .012, radius * .94, radius * .035)
    shape.bezierCurveTo(radius * .65, radius * .08, radius * .35, radius * .035, 1, 2); shape.closePath()
    const geo = new T.ExtrudeGeometry(shape, { depth: .7, bevelEnabled: true, bevelSize: .25, bevelThickness: .2, bevelSegments: 2, curveSegments: 14 })
    part(g, geo, m.dark, [0, 0, 0], [Math.PI / 2, 0, .045])
    if (blades === 2) box(g, [3.6, .8, 2.5], [radius * .93, .4, -radius * .01], m.orange, .6)
  }
}
function motor(p: T.Object3D, pos: V, radius: number, bladeRadius: number, m: Mats, angle = 0, blades = 2, folded = false) {
  const g = group(p, 'motor-and-propeller', pos)
  cylinder(g, radius, 9, [0, 0, 0], m.silver)
  cylinder(g, radius * 1.02, 4, [0, 5, 0], m.dark)
  for (let i = 0; i < 16; i++) {
    const a = i * Math.PI / 8
    box(g, [1.4, 4, .7], [Math.sin(a) * (radius + .1), .3, Math.cos(a) * (radius + .1)], m.black, .15, [0, a, 0])
  }
  const rotor = group(g, 'rotor', [0, 8, 0], [0, angle, 0]); propeller(rotor, bladeRadius, m, blades, folded)
  cylinder(rotor, radius * .42, 2, [0, 1, 0], m.shell); screw(rotor, [0, 2.2, 0], m, 1.1, [-Math.PI / 2, 0, 0])
}

// Longitudinal stations (millimetres in the part's local frame). Offset lets
// the arm shoulder and the blade sweep sideways without twisting the section.
type ShellSection = [z: number, halfWidth: number, bottom: number, top: number, offset?: number]
function sectionShell(parent: T.Object3D, stations: ShellSection[], material: T.Material,
  exponent = .76, lower?: { skin: T.Material; seam: T.Material }) {
  const angles = Array.from({ length: 40 }, (_, j) => j * 9)
  if (lower) angles.push(193, 194.5, 345.5, 347)
  angles.sort((a, b) => a - b)
  const sides = angles.length, points: number[] = [], indices: number[] = []
  const geometry = new T.BufferGeometry()
  for (const [z, width, bottom, top, offset = 0] of stations) {
    for (let j = 0; j < sides; j++) {
      const angle = T.MathUtils.degToRad(angles[j])
      const c = Math.cos(angle), s = Math.sin(angle)
      points.push(offset + width * Math.sign(c) * Math.abs(c) ** exponent,
        (top + bottom) / 2 + (top - bottom) / 2 * Math.sign(s) * Math.abs(s) ** exponent, z)
    }
  }
  for (let j = 0; j < sides; j++) {
    const start = indices.length
    for (let i = 0; i < stations.length - 1; i++) {
      const a = i * sides + j, b = i * sides + (j + 1) % sides
      indices.push(a, b, a + sides, b, b + sides, a + sides)
    }
    if (lower) {
      const seam = angles[j] === 193 || angles[j] === 345.5
      geometry.addGroup(start, indices.length - start, seam ? 2 : angles[j] >= 194.5 && angles[j] < 345.5 ? 1 : 0)
    }
  }
  const capStart = indices.length
  const last = (stations.length - 1) * sides
  for (let j = 1; j < sides - 1; j++) indices.push(0, j + 1, j, last, last + j, last + j + 1)
  if (lower) geometry.addGroup(capStart, indices.length - capStart, 0)
  geometry.setAttribute('position', new T.Float32BufferAttribute(points, 3))
  geometry.setIndex(indices)
  geometry.computeVertexNormals()
  const mesh = new T.Mesh(geometry, lower ? [material, lower.skin, lower.seam] : material)
  parent.add(mesh)
  return mesh
}

function mavicArm(hull: T.Group, side: number, front: boolean, folded: boolean, m: Mats, skin: T.Material) {
  const root: V = [side * (front ? 35 : 32), front ? 48 : 57, front ? 54 : -49]
  const yaw = front ? (folded ? 171 : 67) : (folded ? 12 : 132)
  const arm = group(hull, (front ? 'front' : 'rear') + (side > 0 ? '-right-arm' : '-left-arm'),
    root, [0, side * T.MathUtils.degToRad(yaw), 0])
  const length = front ? 127 : 115, rise = front ? -4 : 13
  cylinder(hull, 10, 12, root, m.dark)
  sectionShell(arm, [
    [-7,7,-7,6], [0,11,-9,8], [10,12,-8,8], [24,9,-6,6.5],
    [length*.47,7.3,rise*.42-5,rise*.42+5.5,side*2],
    [length*.77,6.2,rise*.78-4.8,rise*.78+4.8,side*3],
    [length-13,7.5,rise-6,rise+5,side*2], [length-4,12,rise-8,rise+6],
    [length+4,12,rise-8,rise+6], [length+10,7,rise-5,rise+4],
  ], skin)
  cylinder(arm, 7.5, 1, [0,8.1,0], m.dark)
  cylinder(arm, 4.6, 1, [0,8.7,0], skin)
  const nacelle = group(arm, 'motor-pod', [0,rise,length])
  if (front) {
    const leg = group(nacelle, 'landing-leg', [0,-5,0], [0,0,side*.09])
    cylinder(leg, 7.4, 33, [0,-16,0], skin, [.12,0,0], 3)
    sphere(leg, [3.6,2.4,4], [0,-32,-2], m.dark)
  }
  cylinder(nacelle, 10.5, 9, [0,8,0], m.dark, [0,0,0], 12)
  cylinder(nacelle, 10, 6, [0,15,0], m.black)
  ring(nacelle, 9.8, .65, [0,16,0], m.silver, [Math.PI / 2,0,0])
  // Stowed blades pivot on their hub pins and lie alongside the arm.
  const bladeAngle = folded ? Math.PI : side * (front ? .40 : -.60)
  for (const sign of [-1,1]) {
    const rotation = folded ? bladeAngle - sign * .085 : bladeAngle + (sign > 0 ? Math.PI : 0)
    const blade = group(nacelle, 'folding-blade', [sign*2.6,19,0], [0,rotation,0])
    sectionShell(blade, [[0,2.8,-1,1], [9,4.2,-1,1.5], [24,7.4,-1.2,2,2.6],
      [43,7.2,-.7,1.6,4.5], [61,4.6,-.4,1,5.6], [71,2.7,-.2,.7,5.9]], m.dark)
    sectionShell(blade, [[71,2.7,-.2,.7,5.9],[74,1.25,0,.5,6.1],[74.6,.4,.1,.4,6.1]], m.orange)
  }
  sphere(nacelle, [7,3.2,7], [0,20,0], m.black)
}

function mavic4(folded: boolean, m: Mats) {
  const hull = new T.Group()
  const skin = m.shell.clone()
  skin.name = 'mavic-basalt-grey'; skin.color.set('#696c6e'); skin.roughness = .46
  const belly = skin.clone()
  belly.name = 'mavic-lower-shell'; belly.color.set('#474c4f')
  // Low tail, arched battery deck, then a raised brow with room beneath for the gimbal.
  sectionShell(hull, [
    [-94,12,38,46],[-90,22,31,53],[-80,30,25,59],[-65,33,20,65],
    [-43,35,17,70],[-16,36,16,74],[10,37,18,76],[31,39,25,75],
    [48,40,36,72],[64,36,49,69],[73,29,54,66],[78,19,57,63],[80,9,59,62],
  ], skin, .76, { skin: belly, seam: m.dark })
  const pack: ShellSection[] = [[-85,12,44,55],[-72,21,46,64],[-46,23,51,73],
    [-14,23,55,78],[9,22,55,79],[21,18,60,78],[25,14,65,76]]
  sectionShell(hull, pack, m.dark, .55)
  sectionShell(hull, pack.map(([z,w,b,t]) => [z,w-.7,b+1.1,t+1.1]), skin, .55)
  cylinder(hull, 4.7, .9, [0,79.8,-10], m.dark)
  for (let i = 0; i < 4; i++) cylinder(hull, .65, .7, [(i-1.5)*2.4,79.5,-16], m.green)
  for (const side of [-1,1]) {
    const port = group(hull, 'side-intake', [side*35.6,43,-26], [0,side*(Math.PI/2-.035),0])
    box(port,[29,7.5,1.5],[0,0,0],m.dark,.7)
    for (let i=-3;i<=3;i++) box(port,[1.4,6,.7],[i*3.6,0,.85],belly,.3,[0,0,-.22])
    // The side yokes seat the camera beneath the brow, leaving clearance around the globe.
    const cheek = group(hull, 'gimbal-yoke', [side*27.5,0,0])
    sectionShell(cheek,[ [44,4,36,56],[52,6,27,56],[62,5.6,19,53],
      [73,5.5,17,47],[79,4.5,21,43],[82,2.5,28,39] ],skin)
    cylinder(cheek,8,4,[side*1.8,33,70],m.dark,[0,0,Math.PI/2])
    lens(hull,4.6,[side*31.5,65.6,51],m,[-.89,side*.45,0])
    lens(hull,3.7,[side*27,52,-77],m,[-.4,side*2.55,0])
    mavicArm(hull,side,true,folded,m,skin); mavicArm(hull,side,false,folded,m,skin)
  }
  const camera = group(hull,'spherical-three-camera-gimbal',[0,33,70])
  sphere(camera,[25.5,29.5,26],[0,0,0],m.shell)
  sectionShell(camera, [[12,19,-24,24],[17,20,-24,24],[21.4,18,-22.5,21.8],
    [22.1,16.4,-21.4,20.4]], m.black, .55)
  lens(camera,9.7,[0,6,22.6],m)
  for (const side of [-1,1]) lens(camera,6.7,[side*8,-11,22.6],m)
  label(camera,'HASSELBLAD',[19,2.6],[0,17.5,22.2],'#080d11')
  return hull
}

function foldable(spec: StudySpec, variant: string, m: Mats) {
  const folded = variant === 'folded'
  if (spec.slug === 'mavic-4-pro') return mavic4(folded, m)
  const root = new T.Group(), air = spec.slug === 'air-3s'
  const lito = spec.slug.startsWith('lito'), mini = spec.slug === 'mini-5-pro'
  const factor = air ? 1.05 : .78, body = lito ? m.white : m.light.clone()
  if (air) { body.name = 'air-urban-grey'; body.color.set('#8a8e8c') }
  const hull = group(root, 'fuselage', [0, 46, 0]); hull.scale.setScalar(factor)
  const waist = air ? 34 : mini ? 31 : 33
  const roof = air ? 22 : mini ? 18 : 16
  sectionShell(hull, [
    [-66,13,-5,9],[-59,24,-11,15],[-38,waist-2,-15,roof],[-10,waist,-17,roof+2],
    [18,waist+2,-16,roof+1],[39,waist+3,-11,roof],[54,29,-5,roof-2],[62,23,1,roof-5],
    [66,15,7,roof-7],
  ],body,.69)
  sectionShell(hull,[[-60,12,6,15],[-47,20,10,21],[-20,22,12,26],
    [-3,21,14,26],[6,17,16,24],[10,12,17,22]],body,.55)
  cylinder(hull, 4.2, .8, [0, 27, -18], m.dark)
  for (let i = 0; i < 4; i++) box(hull, [2.3, .45, 1.2], [-5 + i * 3.4, 27.2, -28], m.green, .2)
  label(hull, 'DJI', [16, 7], [0, roof+1.55, 15], lito ? '#d0d1cc' : mini ? '#b9bcb8' : '#363a3b', [-Math.PI / 2, 0, 0])
  for (const side of [-1, 1]) {
    slots(hull, [side * 34.5, 3, -2], 9, 17, m, [0, side * Math.PI / 2, 0], 1.8)
    lens(hull, 6, [side * 23, 13, 58], m, [.1, side * .24, 0])
    screw(hull, [side * 22, -15, 43], m)
    if (air || mini || spec.slug === 'lito-x1') lens(hull, 4, [side * 30, 3, -49], m, [0, side * 2.8, 0])
  }
  if (air || mini) box(hull, [24, 9, 3], [0, 19, 62], m.black, 3)
  const cam = group(hull, 'stabilized-camera', [0, -17, 60])
  beam(cam, [-19, 9, -9], [-19, -13, 1], 5, 6, m.silver); beam(cam, [-19, -13, 1], [0, -13, 1], 5, 6, m.silver)
  if (air) {
    box(cam, [27, 42, 23], [0, -2, 8], m.black, 6); lens(cam, 9, [0, 8, 21], m); lens(cam, 8.5, [0, -12, 21], m)
  } else {
    box(cam, [31, 26, 25], [0, -3, 8], m.black, 7); lens(cam, mini ? 11 : 9, [0, -3, 22], m)
  }
  for (const side of [-1, 1]) for (const front of [-1, 1]) {
    const a: V = [side * 31, 4, front * 41]
    const b: V = [side * (front > 0 ? 116 : 110), front > 0 ? -4 : 8, front * 102]
    if (folded) {
      const length = new T.Vector3(...a).distanceTo(new T.Vector3(...b))
      b[0] = side * (front > 0 ? 50 : 47); b[1] = front > 0 ? -5 : 12
      b[2] = a[2] - front * Math.sqrt(length**2 - (b[0]-a[0])**2 - (b[1]-a[1])**2)
    }
    const arm = group(hull, `arm-${side}-${front}`)
    const delta = new T.Vector3(...b).sub(new T.Vector3(...a))
    const spar = group(arm,'tapered-spar',a)
    spar.quaternion.setFromUnitVectors(new T.Vector3(0,0,1),delta.clone().normalize())
    const l = delta.length(), w = front > 0 ? 6.4 : 5.3
    sectionShell(spar,[[-2,w,-5,5],[5,w*1.28,-6,5.7],[l*.25,w,-4.8,4.8],
      [l*.78,w*.7,-3.7,3.9],[l-6,w*.94,-4.4,4.4],[l,w,-4,4]],body)
    cylinder(arm, 8, 12, a, m.silver)
    if (front > 0) beam(arm, [b[0], b[1], b[2]], [b[0], b[1] - 29, b[2] + 8], 5, 6, body)
    box(arm, [5, 3, 6], [b[0], b[1] - (front > 0 ? 28 : 7), b[2] + (front > 0 ? 8 : 0)], m.dark, 1)
    motor(arm, b, 9.5, 61, m, folded ? -front*Math.PI/2 : side*.65+front*.25, 2, folded)

  }
  return root
}

function guarded(spec: StudySpec, m: Mats) {
  const root = new T.Group(), flip = spec.slug === 'flip', avata = spec.slug === 'avata-360', neo2 = spec.slug === 'neo-2'
  const body = flip || neo2 ? m.light : m.shell, r = flip ? 43 : avata ? 47 : 32, span = r + 7
  const y = flip ? 30 : avata ? 25 : 20
  const half = avata ? 63.5 : 46.5
  const top = y + (flip ? 26 : 15), low = y - (flip ? 26 : 15)
  sectionShell(root,[[-half,12,low+7,top-6],[-half*.78,18,low+1,top-1],
    [-half*.25,flip?19:22,low,top],[half*.42,flip?18:22,low+1,top],
    [half*.85,18,low+4,top-1],[half,14,low+8,top-4]],body,.6)
  box(root, [29, 2, 52], [0, y + (flip ? 29 : 16), -10], body, 4)
  label(root, flip ? 'DJI FLIP' : avata ? 'AVATA 360' : neo2 ? 'DJI NEO 2' : 'DJI NEO', [27, 8], [0, y + (flip ? 30.2 : 17.2), 9], flip || !neo2 && !avata ? '#b9bcb8' : '#363a3b', [-Math.PI / 2, 0, 0])
  for (const side of [-1, 1]) for (const front of [-1, 1]) {
    const x = side * span, z = front * span
    beam(root, [side * 13, 12, front * 31], [x, 11, z], 8, 7, body)
    const cage = group(root, 'propeller-guard', [x, 16, z])
    const shape = new T.Shape(); shape.absarc(0, 0, r + 2.2, 0, Math.PI * 2, false)
    const hole = new T.Path(); hole.absarc(0, 0, r, 0, Math.PI * 2, true); shape.holes.push(hole)
    part(cage, new T.ExtrudeGeometry(shape, { depth: flip ? 4 : 9, bevelEnabled: true, bevelSize: .5, bevelThickness: .5, bevelSegments: 2, curveSegments: 48 }), body, [0, 4, 0], [Math.PI / 2, 0, 0])
    ring(cage, r + .8, 1.1, [0, flip ? 8 : 9, 0], body, [Math.PI / 2, 0, 0])
    const spokes = flip ? 18 : neo2 ? 9 : 5
    if (neo2) ring(cage,r*.61,.76,[0,10.7,0],body,[Math.PI/2,0,0])
    for (let i = 0; i < spokes; i++) {
      const a = i * Math.PI * 2 / spokes
      beam(cage, [Math.sin(a) * 8, flip ? 9 : 1, Math.cos(a) * 8], [Math.sin(a + (flip ? .14 : .03)) * r, flip ? 8 : 7, Math.cos(a + (flip ? .14 : .03)) * r], flip ? .85 : 1.4, flip ? 1.4 : 1.7, body)
    }
    if (flip || neo2) for (let i=0;i<4;i++) {
      const a = i*Math.PI/2+.4
      beam(cage,[Math.sin(a)*r,0,Math.cos(a)*r],[Math.sin(a)*r,8,Math.cos(a)*r],1.8,2,body)
    }
    motor(root, [x, 14, z], 6.5, r - 3, m, side * .7, 3)
    box(root, [9, 6, 11], [x, 5, z], m.dark, 2)
  }
  const camera = group(root, 'front-gimbal', [0, avata ? 18 : 14, avata ? 70 : 53])
  box(camera, [29, avata ? 47 : 26, 25], [0, 0, 0], m.black, 7)
  lens(camera, avata ? 16 : 11, [0, 0, 14], m)
  if (avata) lens(camera, 16, [0, 0, -15], m, [0, Math.PI, 0])
  if (flip || neo2) { box(root, [27, 12, 2], [0, y + 17, 48], m.black, 3); label(root, 'SENSOR', [20, 4], [0, y + 17, 49.2], '#080d11') }
  slots(root, [0, y, -47], 8, 24, m, [0, Math.PI, 0])
  for (const x of [-12, 12]) screw(root, [x, y + 10, -47.8], m)
  return root
}

function mobile(spec: StudySpec, m: Mats) {
  const root = new T.Group(), pro = spec.slug.endsWith('8p')
  box(root, [33, 129, 32], [0, 70, 0], m.shell, 11)
  box(root, [24, 89, 1], [0, 61, -16.1], m.dark, .4)
  label(root, 'DJI', [12, 9], [0, 30, 16.2], '#363a3b')
  if (pro) screen(root, 25, 32, [0, 108, 17], m, 'TRACK')
  else box(root, [27, 17, 1.3], [0, 118, 16.3], m.dark, .5)
  cylinder(root, 5.3, 3.2, [-4, pro ? 79 : 99, 17], m.dark, [Math.PI / 2, 0, 0])
  ring(root, 4, .4, [-4, pro ? 79 : 99, 19], m.silver)
  for (const [x, y] of [[9, pro ? 80 : 100], [9, pro ? 66 : 85]]) cylinder(root, 2.5, 1.1, [x, y, 17], y < 90 ? m.red : m.silver, [Math.PI / 2, 0, 0])
  cylinder(root, 7, 7, [-19, 105, 0], m.black, [0, 0, Math.PI / 2])
  for (let i=0;i<9;i++) box(root,[.9,65,.75],[(i-4)*2.4,63,-16.6],m.shell,.3)
  const arm = group(root, 'three-axis-arm')
  cylinder(arm, 17, 24, [0, 145, 0], m.dark); ring(arm, 17, .6, [0, 146, 0], m.silver, [Math.PI / 2, 0, 0])
  beam(arm, [0, 154, 0], [39, 163, 0], 17, 18, m.shell)
  cylinder(arm, 11, 21, [39, 163, 0], m.silver, [Math.PI / 2, 0, 0])
  beam(arm, [41, 165, 0], [70, 226, 0], 13, 18, m.shell)
  cylinder(arm, 17, 26, [65, 231, 0], m.dark, [0, 0, Math.PI / 2])
  beam(arm, [56, 234, 0], [8, 248, 0], 12, 16, m.shell)
  box(arm, [38, 25, 10], [0, 247, 7], m.black, 5)
  for (const y of [214, 281]) box(arm, [28, 7, 19], [0, y, 13], m.shell, 2)
  box(arm, [153, 72, 8], [0, 249, 19], m.black, 9)
  screen(arm, 145, 66, [0, 249, 23.4], m, 'OSMO  MOBILE')
  box(arm, [17, 10, 13], [0, 207, 18], m.shell, 3); lens(arm, 3.3, [2, 207, 25.4], m)
  cylinder(root, 11, 6, [0, 4, 0], m.dark)
  return root
}

function rs(m: Mats) {
  const root = new T.Group()
  for (let i = 0; i < 3; i++) { const a = i * Math.PI * 2 / 3; beam(root, [0, 27, 0], [Math.sin(a) * 89, 4, Math.cos(a) * 89], 11, 12, m.shell) }
  cylinder(root, 14, 142, [0, 101, 0], m.dark)
  for (let i=0;i<15;i++) ring(root,14,.48,[0,61+i*5.8,0],m.shell,[Math.PI/2,0,0])
  for (const y of [36, 46, 165]) ring(root, 14, .7, [0, y, 0], m.silver, [Math.PI / 2, 0, 0])
  box(root, [41, 67, 39], [0, 204, 0], m.shell, 9)
  screen(root, 28, 35, [0, 213, 20.6], m, 'RONIN  RS5')
  cylinder(root, 4.4, 2, [-8, 184, 21], m.black, [Math.PI / 2, 0, 0]); cylinder(root, 2.7, 1.5, [8, 184, 21], m.red, [Math.PI / 2, 0, 0])
  cylinder(root, 10, 9, [-24, 211, 0], m.dark, [0, 0, Math.PI / 2])
  cylinder(root, 22, 29, [0, 250, 0], m.dark)
  beam(root, [0, 263, 0], [70, 273, 0], 16, 27, m.shell)
  beam(root, [70, 273, 0], [80, 366, 0], 15, 26, m.shell)
  cylinder(root, 24, 29, [80, 372, 0], m.dark, [Math.PI / 2, 0, 0])
  beam(root, [80, 372, 8], [0, 372, 8], 16, 22, m.shell)
  beam(root, [0, 369, 8], [0, 357, 65], 14, 20, m.shell)
  cylinder(root, 20, 27, [0, 358, 70], m.dark, [0, 0, Math.PI / 2])
  box(root, [90, 6, 49], [27, 355, 70], m.black, 2)
  for (const x of [-14, 0, 14, 28, 42, 56]) box(root, [1, .4, 5], [x, 358.4, 88], m.silver, .15)
  for (const [x, y, z] of [[0, 249, 23], [80, 372, 16], [58, 350, 83]]) box(root, [9, 5, 3], [x, y, z], m.red, 1)
  label(root, 'RONIN', [34, 8], [42, 275, 14], '#363a3b')
  label(root, 'DJI', [17, 9], [0, 99, 14.4], '#141919')
  return root
}

function cinema(m: Mats) {
  const root = new T.Group()
  sectionShell(root,[[-88,44,21,117],[-82,53,16,126],[-44,55,16,130],
    [8,55,16,126],[41,52,20,120],[57,42,27,111],[63,32,34,102]],m.shell,.44)
  box(root, [93, 97, 36], [0, 72, -104], m.dark, 5)
  slots(root, [57, 69, 0], 22, 70, m, [0, Math.PI / 2, 0], 3.6)
  box(root, [2, 68, 85], [-57, 76, 0], m.black, .6)
  for (let i = 0; i < 12; i++) cylinder(root, 3.2, 1.7, [-59, 56 + Math.floor(i / 4) * 14, -31 + i % 4 * 17], i === 1 ? m.red : m.silver, [0, 0, Math.PI / 2])
  for (const side of [-1, 1]) {
    beam(root, [side * 59, 72, 0], [side * 89, 100, 14], 11, 16, m.silver)
    box(root, [27, 77, 32], [side * 90, 74, 13], m.dark, 10)
    cylinder(root, 5, 2, [side * 90, 101, 30], m.red, [Math.PI / 2, 0, 0])
  }
  beam(root, [0, 119, 43], [0, 151, 37], 13, 16, m.black); beam(root, [0, 151, 37], [0, 151, -51], 15, 14, m.dark)
  beam(root, [0, 145, -40], [0, 182, -51], 8, 8, m.silver)
  screen(root, 91, 59, [0, 188, -53], m, 'RONIN  4D', [-.15, 0, 0])
  const camera = group(root, 'four-axis-camera', [0, 100, 101])
  for (const side of [-1,1]) {
    const x = side*43
    beam(root,[x,36,43],[x,79,98],10,12,m.shell)
    beam(root,[x,48,40],[x,91,95],8,8,m.dark)
    for (const [y,z] of [[42,42],[85,97]]) {
      cylinder(root,10.4,7,[x,y,z],m.dark,[0,0,Math.PI/2])
      cylinder(root,5.4,1,[x+side*3.7,y,z],m.silver,[0,0,Math.PI/2])
    }
  }
  box(camera, [87, 76, 70], [0, 0, 0], m.dark, 12)
  cylinder(camera, 35, 71, [0, 0, 48], m.black, [Math.PI / 2, 0, 0])
  for (const z of [24, 33, 53, 73]) ring(camera, 35, 1.5, [0, 0, z], m.silver)
  lens(camera, 34, [0, 0, 85], m)
  // Hollow four-sided matte box: the lens sits behind the lip.
  for (const side of [-1,1]) {
    box(camera,[3.2,78,21],[side*47,0,89],m.black,1.2,[0,side*.21,0])
    box(camera,[94,3.2,21],[0,side*38,89],m.black,1.2,[-side*.15,0,0])
  }
  box(camera, [47, 23, 34], [0, 55, 38], m.shell, 5); lens(camera, 6, [10, 55, 56], m)
  label(root, 'DJI  RONIN 4D', [67, 13], [0, 108, -123], '#141919', [0, Math.PI, 0])
  return root
}

function mic(spec: StudySpec, m: Mats) {
  const root = new T.Group(), flagship = spec.slug === 'mic-3', second = spec.slug.includes('2'), s = spec.slug.endsWith('2s')
  const w = flagship ? 112 : 96, h = flagship ? 38 : 33, depth = flagship ? 49 : 44
  const corner = flagship ? 8 : 11
  const tray = group(root, 'charging-case')
  const caseMat = flagship
    ? new T.MeshPhysicalMaterial({ name: 'satin-charging-case', color: '#5b6166', metalness: .62, roughness: .28, clearcoat: .2, clearcoatRoughness: .25 })
    : new T.MeshStandardMaterial({ name: 'matte-pebble-case', color: '#42474c', metalness: .16, roughness: .42 })
  const loop = (width: number, d: number, r: number) => {
    const shape = new T.Shape(), x = width / 2, z = d / 2
    shape.moveTo(-x + r, -z); shape.lineTo(x - r, -z); shape.quadraticCurveTo(x, -z, x, -z + r)
    shape.lineTo(x, z - r); shape.quadraticCurveTo(x, z, x - r, z); shape.lineTo(-x + r, z)
    shape.quadraticCurveTo(-x, z, -x, z - r); shape.lineTo(-x, -z + r); shape.quadraticCurveTo(-x, -z, -x + r, -z)
    return shape
  }
  const wall = loop(w - 1.6, depth - 1.6, corner)
  wall.holes.push(loop(w - 7.4, depth - 7.4, Math.max(4, corner - 3)))
  part(tray, new T.ExtrudeGeometry(wall, { depth: h - 1.8, bevelEnabled: true, bevelSize: .8, bevelThickness: .8, bevelSegments: 4, curveSegments: 24 }), caseMat, [0, .8, 0], [-Math.PI / 2, 0, 0])
  const floor = loop(w - 2.4, depth - 2.4, Math.max(4, corner - .8))
  part(tray, new T.ExtrudeGeometry(floor, { depth: 3.0, bevelEnabled: true, bevelSize: .5, bevelThickness: .5, bevelSegments: 2, curveSegments: 24 }), caseMat, [0, .5, 0], [-Math.PI / 2, 0, 0])
  // Interior charging bay deck with 3 exact socket wells and subtle gold contact pins.
  const txX = flagship ? 34.5 : 29.5
  const insert = loop(w - 7.8, depth - 7.8, Math.max(3.5, corner - 3.5))
  for (const x of [-txX, 0, txX]) {
    const socket = loop(x === 0 ? (flagship ? 31 : 27) : (flagship ? 25.5 : 22), x === 0 ? 22 : 17.5, 3.5)
    const well = new T.Path(socket.getPoints(16).map(v => new T.Vector2(v.x + x, v.y)))
    insert.holes.push(well)
  }
  part(tray, new T.ExtrudeGeometry(insert, { depth: 4, bevelEnabled: false, curveSegments: 20 }), m.dark, [0, h - 8.5, 0], [-Math.PI / 2, 0, 0])
  // Open hinged lid with clean flush inner liner (no floating blocks).
  const lid = group(tray, 'open-hinged-lid', [0, h - .8, -depth / 2], [-.30, 0, 0])
  box(lid, [w, depth, 5.4], [0, depth / 2, -1.2], caseMat, flagship ? 4.2 : 6.0)
  box(lid, [w - 8, depth - 8.5, 2.4], [0, depth / 2, 1.2], m.dark, 3.2)
  // Subtle recessed inner contour cushion ring inside the lid.
  const liner = loop(w - 13, depth - 13, 3.5)
  liner.holes.push(loop(w - 17, depth - 17, 2.5))
  part(lid, new T.ExtrudeGeometry(liner, { depth: 1.0, bevelEnabled: true, bevelSize: .3, bevelThickness: .3, bevelSegments: 2, curveSegments: 16 }), m.black, [0, depth / 2, 2.2])
  // Precision brushed steel rear hinge barrel & USB-C port.
  cylinder(tray, 2.2, w - 28, [0, h - .2, -depth / 2 + .2], m.silver, [0, 0, Math.PI / 2])
  box(tray, [9.5, 3.4, 1.0], [0, 10, -depth / 2 - .1], m.silver, 1.2)
  box(tray, [7.8, 2.1, 1.1], [0, 10, -depth / 2 - .15], m.black, .7)
  // Refined front release clasp (flagship) vs sleek contoured thumb groove (Mini 2S).
  if (flagship) {
    box(tray, [21, 9.2, 1.4], [0, h - 7.5, depth / 2 + .1], m.black, 2.2)
    box(tray, [18, 6.8, 1.6], [0, h - 7.5, depth / 2 + .45], m.shell, 1.8)
    box(tray, [10, .8, .5], [0, h - 7.5, depth / 2 + 1.3], m.silver, .3)
  } else {
    box(tray, [20, 3.2, 1.0], [0, h - 3.6, depth / 2 + .15], m.black, 1.4)
  }
  // 4-LED battery status bar cleanly flush on front face.
  for (let i = 0; i < 4; i++) sphere(tray, [.65, .65, .38], [-7.5 + i * 5, 10.5, depth / 2 + .26], m.green)
  // Dual wireless transmitters (TX1 & TX2) with recessed metallic acoustic mesh tops.
  for (const side of [-1, 1]) {
    const tx = group(root, `transmitter-${side}`, [side * txX, flagship ? 28 : 23, 0], [0, side * -.12, 0])
    const whiteTx = second && side < 0
    const bodyMat = whiteTx ? m.white : m.shell
    const tw = flagship ? 23 : 20, th = flagship ? 30 : 23, td = flagship ? 14.5 : 12.5
    box(tx, [tw, th, td], [0, th / 2 - 4, 0], bodyMat, flagship ? 4.4 : 5.6)
    // Flush front gloss trim panel (flagship) + transparent DJI silkscreen.
    if (flagship) box(tx, [tw - 6.5, th - 8, .5], [0, th / 2 - 4, td / 2 - .1], m.dark, 2.4)
    label(tx, 'DJI', [11, 4.6], [0, th / 2 - 4, td / 2 + .26], 'transparent', [0, 0, 0], false, whiteTx ? '#2b3034' : '#d6dcdf')
    // Recessed acoustic capsule & fine metallic mesh grille on top (never protruding dots).
    const topY = th - 4.2
    box(tx, [tw - 7.5, 1.0, td - 5.5], [0, topY, 0], m.black, 1.6)
    box(tx, [tw - 9.0, .6, td - 6.8], [0, topY + .35, 0], m.silver, 1.2)
    const cols = flagship ? 6 : 5
    for (let i = 0; i < cols; i++) {
      const gx = (i - (cols - 1) / 2) * 2.0
      box(tx, [.55, .4, td - 8.2], [gx, topY + .68, 0], m.black, .15)
    }
    // Rear magnetic clip bar + side tactile buttons + status LED pill.
    box(tx, [tw - 9, th - 9, 2.4], [0, th / 2 - 4, -td / 2 - 1.1], m.black, 1.4)
    cylinder(tx, 1.5, .7, [side * (tw / 2 + .1), th / 2 - 2, 0], flagship ? m.red : m.dark, [0, 0, Math.PI / 2])
    cylinder(tx, 1.3, .7, [side * (tw / 2 + .1), th / 2 - 7, 0], m.dark, [0, 0, Math.PI / 2])
    box(tx, [1.0, 2.8, .4], [-tw / 2 + 3.6, th - 9.2, td / 2 + .15], m.green, .4)
  }
  // Centered Receiver (RX) raised cleanly above front case rim with knurled encoder dial.
  const rx = group(root, 'receiver', [0, flagship ? 28 : 23, 1])
  const rw = flagship ? 28 : 25, rh = flagship ? 27 : 21, rd = flagship ? 18 : 16
  box(rx, [rw, rh, rd], [0, rh / 2 - 4, 0], m.dark, 4.2)
  if (flagship || s) screen(rx, rw - 6, rh - 10, [0, rh / 2 - 2.5, rd / 2 + .1], m, flagship ? '-12 dB' : 'RX', [0, 0, 0], 1.4)
  else label(rx, 'DJI', [14, 5.5], [0, rh / 2 - 3, rd / 2 + .15], 'transparent', [0, 0, 0], false, '#d6dcdf')
  // Precision knurled rotary gain encoder dial on right side of RX.
  const dialX = rw / 2 + 2.0, dialY = rh / 2 - 2.5, dialR = flagship ? 3.8 : 3.0
  cylinder(rx, dialR, 4.2, [dialX, dialY, 0], m.black, [0, 0, Math.PI / 2])
  cylinder(rx, dialR * .84, 4.5, [dialX + .15, dialY, 0], m.silver, [0, 0, Math.PI / 2])
  for (let i = 0; i < 14; i++) {
    const a = i * Math.PI * 2 / 14
    box(rx, [3.6, .5, .45], [dialX, dialY + Math.cos(a) * dialR, Math.sin(a) * dialR], m.silver, .15, [a, 0, 0])
  }
  return root
}

export function buildDjiStudy(spec: StudySpec, variant = 'default') {
  const m = materials()
  let result: T.Group
  switch (spec.family) {
    case 'pocket': result = pocket(spec, variant, m); break
    case 'action': result = action(spec, m); break
    case 'panorama': result = panorama(spec, m); break
    case 'nano': result = nano(m); break
    case 'foldable': result = foldable(spec, variant, m); break
    case 'guarded': result = guarded(spec, m); break
    case 'mobile': result = mobile(spec, m); break
    case 'rs': result = rs(m); break
    case 'cinema': result = cinema(m); break
    case 'mic': result = mic(spec, m); break
    default: throw new Error(`No exterior study for ${spec.slug}`)
  }
  result.name = `dji-${spec.slug}-exterior-study`
  result.scale.setScalar(.001)
  result.userData = { provenance: 'Photo-based exterior approximation', product: spec.name, engineeringAccuracy: false }
  return result
}
