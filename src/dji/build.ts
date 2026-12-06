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
  const root: V = [side * (front ? 34 : 31), front ? 48 : 57, front ? 53 : -49]
  const yaw = front ? (folded ? 171 : 67) : (folded ? 12 : 132)
  const arm = group(hull, (front ? 'front' : 'rear') + (side > 0 ? '-right-arm' : '-left-arm'),
    root, [0, side * T.MathUtils.degToRad(yaw), 0])
  const length = front ? 127 : 115, rise = front ? -4 : 13
  cylinder(hull, 9.5, 11, root, m.dark)
  sectionShell(arm, [
    [-7, 7, -7, 6], [0, 11, -9, 8], [10, 12, -8, 8], [24, 9, -6, 6.5],
    [length * .47, 7.3, rise * .42 - 5, rise * .42 + 5.5, side * 2],
    [length * .77, 6.2, rise * .78 - 4.8, rise * .78 + 4.8, side * 3],
    [length - 13, 7.5, rise - 6, rise + 5, side * 2], [length - 4, 12, rise - 8, rise + 6],
    [length + 4, 12, rise - 8, rise + 6], [length + 10, 7, rise - 5, rise + 4],
  ], skin)
  cylinder(arm, 7.2, 1.2, [0, 8.2, 0], m.dark)
  cylinder(arm, 4.4, 1.4, [0, 8.7, 0], m.silver)
  const nacelle = group(arm, 'motor-pod', [0, rise, length])
  if (front) {
    const leg = group(nacelle, 'landing-leg', [0, -5, 0], [0, 0, side * .09])
    cylinder(leg, 7.2, 33, [0, -16, 0], skin, [.12, 0, 0], 2.8)
    sphere(leg, [3.5, 2.4, 3.8], [0, -32.2, -2], m.dark)
  }
  cylinder(nacelle, 10.6, 9, [0, 8, 0], m.dark, [0, 0, 0], 11.8)
  cylinder(nacelle, 10, 6, [0, 15, 0], m.black)
  ring(nacelle, 9.9, .65, [0, 16, 0], m.silver, [Math.PI / 2, 0, 0])
  // Stowed blades pivot on their hub pins and lie alongside the arm.
  const bladeAngle = folded ? Math.PI : side * (front ? .40 : -.60)
  for (const sign of [-1, 1]) {
    const rotation = folded ? bladeAngle - sign * .085 : bladeAngle + (sign > 0 ? Math.PI : 0)
    const blade = group(nacelle, 'folding-blade', [sign * 2.6, 19, 0], [0, rotation, 0])
    sectionShell(blade, [[0, 2.8, -1, 1], [9, 4.2, -1, 1.5], [24, 7.4, -1.2, 2, 2.6],
      [43, 7.2, -.7, 1.6, 4.5], [61, 4.6, -.4, 1, 5.6], [71, 2.7, -.2, .7, 5.9]], m.dark)
    sectionShell(blade, [[71, 2.7, -.2, .7, 5.9], [74, 1.25, 0, .5, 6.1], [74.6, .4, .1, .4, 6.1]], m.orange)
  }
  sphere(nacelle, [6.8, 3.0, 6.8], [0, 20, 0], m.black)
  ring(nacelle, 4.2, .35, [0, 21.6, 0], m.silver, [Math.PI / 2, 0, 0])
}

function mavic4(folded: boolean, m: Mats) {
  const hull = new T.Group()
  const skin = m.shell.clone()
  skin.name = 'mavic-basalt-grey'; skin.color.set('#6d7276'); skin.roughness = .42; skin.metalness = .22
  const belly = skin.clone()
  belly.name = 'mavic-lower-shell'; belly.color.set('#43484c'); belly.roughness = .48
  // Low tail, arched battery deck, then a raised brow with room beneath for the Infinity Gimbal.
  sectionShell(hull, [
    [-94, 12, 38, 46], [-90, 22, 31, 53], [-80, 30, 25, 59], [-65, 33, 20, 65],
    [-43, 35, 17, 70], [-16, 36, 16, 74], [10, 37, 18, 76], [31, 39, 25, 75],
    [48, 40, 36, 72], [64, 36, 49, 69], [73, 29, 54, 66], [78, 19, 57, 63], [80, 9, 59, 62],
  ], skin, .76, { skin: belly, seam: m.dark })
  const pack: ShellSection[] = [[-85, 12, 44, 55], [-72, 21, 46, 64], [-46, 23, 51, 73],
    [-14, 23, 55, 78], [9, 22, 55, 79], [21, 18, 60, 78], [25, 14, 65, 76]]
  sectionShell(hull, pack, m.dark, .55)
  sectionShell(hull, pack.map(([z, w, b, t]) => [z, w - .7, b + 1.1, t + 1.1]), skin, .55)
  cylinder(hull, 4.7, .9, [0, 79.8, -10], m.dark)
  ring(hull, 4.7, .3, [0, 80.2, -10], m.silver, [Math.PI / 2, 0, 0])
  for (let i = 0; i < 4; i++) cylinder(hull, .65, .7, [(i - 1.5) * 2.4, 79.6, -16.5], m.green)
  label(hull, 'DJI', [16, 6.2], [0, 74.6, 39], 'transparent', [-Math.PI / 2 + .14, 0, 0], false, '#d8dfe2')
  for (const side of [-1, 1]) {
    const port = group(hull, 'side-intake', [side * 35.6, 43, -26], [0, side * (Math.PI / 2 - .035), 0])
    box(port, [29, 7.5, 1.5], [0, 0, 0], m.dark, .7)
    for (let i = -3; i <= 3; i++) box(port, [1.4, 6, .7], [i * 3.6, 0, .85], belly, .3, [0, 0, -.22])
    // Sculpted side yokes seat the spherical Infinity Gimbal cleanly beneath the brow.
    const cheek = group(hull, 'gimbal-yoke', [side * 27.5, 0, 0])
    sectionShell(cheek, [[44, 4, 36, 56], [52, 6, 27, 56], [62, 5.6, 19, 53],
      [73, 5.5, 17, 47], [79, 4.5, 21, 43], [82, 2.5, 28, 39]], skin)
    cylinder(cheek, 8, 4.2, [side * 1.8, 33, 70], m.dark, [0, 0, Math.PI / 2])
    ring(cheek, 7.6, .4, [side * 3.9, 33, 70], m.silver, [0, Math.PI / 2, 0])
    lens(hull, 4.6, [side * 31.5, 65.6, 51], m, [-.89, side * .45, 0], m.dark)
    lens(hull, 3.7, [side * 27, 52, -77], m, [-.4, side * 2.55, 0], m.dark)
    mavicArm(hull, side, true, folded, m, skin); mavicArm(hull, side, false, folded, m, skin)
  }
  const camera = group(hull, 'spherical-three-camera-gimbal', [0, 33, 70])
  sphere(camera, [25.5, 29.2, 25.5], [0, 0, 0], m.shell)
  sectionShell(camera, [[12, 19, -24, 24], [17, 20, -24, 24], [21.4, 18, -22.5, 21.8],
    [22.1, 16.4, -21.4, 20.4]], m.black, .55)
  lens(camera, 9.6, [0, 5.5, 22.4], m, [0, 0, 0], m.chrome)
  for (const side of [-1, 1]) lens(camera, 6.6, [side * 8.2, -10.8, 22.4], m, [0, 0, 0], m.silver)
  label(camera, 'HASSELBLAD', [19, 2.6], [0, 17.6, 22.35], 'transparent', [0, 0, 0], false, '#d8dfe2')
  return hull
}

function foldedDroneArm(hull: T.Group, side: number, front: boolean, folded: boolean, m: Mats,
  body: T.Material, tipMat: T.Material, opts: { root: V; tip: V; legLen: number; propR: number; motorR: number }) {
  const a = opts.root
  const b: V = [...opts.tip]
  if (folded) {
    const length = new T.Vector3(...a).distanceTo(new T.Vector3(...b))
    b[0] = side * (front ? 46 : 43)
    b[1] = front ? -4 : 11
    b[2] = a[2] - (front ? 1 : -1) * Math.sqrt(Math.max(100, length ** 2 - (b[0] - a[0]) ** 2 - (b[1] - a[1]) ** 2))
  }
  const arm = group(hull, `arm-${side}-${front ? 1 : -1}`)
  const delta = new T.Vector3(...b).sub(new T.Vector3(...a))
  const spar = group(arm, 'tapered-spar', a)
  spar.quaternion.setFromUnitVectors(new T.Vector3(0, 0, 1), delta.clone().normalize())
  const l = delta.length(), w = front ? 6.6 : 5.4
  sectionShell(spar, [
    [-4, w * .95, -5.2, 5.2], [5, w * 1.25, -6.0, 5.8], [l * .25, w, -4.8, 4.8],
    [l * .78, w * .68, -3.6, 3.8], [l - 8, w * .96, -4.6, 4.6], [l + 2, w * 1.15, -5.2, 4.8],
  ], body, .62)
  // Integrated low-profile folding pivot cap (no oversized protruding silver cylinder).
  cylinder(arm, 6.8, 10.5, a, m.dark)
  cylinder(arm, 4.6, 11.2, a, body)
  // Teardrop aerodynamic landing leg under front motor pods.
  if (front) {
    const leg = group(arm, 'landing-leg', [b[0], b[1] - 3, b[2]], [0, 0, side * .06])
    cylinder(leg, 5.4, opts.legLen, [0, -opts.legLen / 2, 1.5], body, [.1, 0, 0], 2.4)
    sphere(leg, [2.8, 2.0, 3.4], [0, -opts.legLen, 3.0], m.dark)
  } else {
    cylinder(arm, 4.2, 6, [b[0], b[1] - 6, b[2]], m.dark, [0, 0, 0], 2.6)
  }
  // Brushless motor nacelle + swept folding 2-blade propeller.
  const pod = group(arm, 'motor-pod', b)
  cylinder(pod, opts.motorR * 1.04, 7.5, [0, 4.5, 0], m.dark, [0, 0, 0], opts.motorR * 1.15)
  cylinder(pod, opts.motorR * .96, 4.2, [0, 9.5, 0], m.black)
  ring(pod, opts.motorR * .94, .45, [0, 10.6, 0], m.silver, [Math.PI / 2, 0, 0])
  const rotorYaw = folded ? (front ? -Math.PI / 2 : Math.PI / 2) : side * .62 + (front ? .28 : -.28)
  for (const sign of [-1, 1]) {
    const rot = folded ? rotorYaw - sign * .09 : rotorYaw + (sign > 0 ? Math.PI : 0)
    const blade = group(pod, 'folding-blade', [sign * 2.2, 12.6, 0], [0, rot, 0])
    const r = opts.propR
    sectionShell(blade, [
      [0, 2.4, -.8, .8], [r * .14, 3.6, -.9, 1.2], [r * .36, 6.2, -1.0, 1.6, 2.0],
      [r * .66, 5.8, -.6, 1.3, 3.4], [r * .88, 3.8, -.35, .85, 4.2], [r * .95, 2.2, -.2, .55, 4.4],
    ], m.dark)
    sectionShell(blade, [[r * .95, 2.2, -.2, .55, 4.4], [r * .99, 1.0, 0, .4, 4.5], [r, .35, .05, .3, 4.5]], tipMat)
  }
  sphere(pod, [5.2, 2.4, 5.2], [0, 13.5, 0], m.black)
  ring(pod, 3.2, .3, [0, 14.8, 0], m.silver, [Math.PI / 2, 0, 0])
}

function foldable(spec: StudySpec, variant: string, m: Mats) {
  const folded = variant === 'folded'
  if (spec.slug === 'mavic-4-pro') return mavic4(folded, m)
  const root = new T.Group(), air = spec.slug === 'air-3s', mini = spec.slug === 'mini-5-pro', lito = spec.slug.startsWith('lito')
  const factor = air ? 1.04 : mini ? .78 : .84
  const upper = m.light.clone()
  const lower = m.shell.clone()
  if (air) {
    upper.name = 'air-slate-upper'; upper.color.set('#8f9496'); upper.roughness = .40; upper.metalness = .16
    lower.name = 'air-slate-belly'; lower.color.set('#474c50'); lower.roughness = .48
  } else if (mini) {
    upper.name = 'mini-pearl-upper'; upper.color.set('#cfd2cd'); upper.roughness = .38; upper.metalness = .08
    lower.name = 'mini-mid-belly'; lower.color.set('#858a8c'); lower.roughness = .46
  } else {
    upper.name = 'lito-alabaster-upper'; upper.color.set('#e5e6e2'); upper.roughness = .34; upper.metalness = .08
    lower.name = 'lito-charcoal-belly'; lower.color.set('#444a4f'); lower.roughness = .44
  }
  const hull = group(root, 'fuselage', [0, 46, 0]); hull.scale.setScalar(factor)
  if (air) {
    // DJI Air 3S: sleek shark-nose fuselage with arched brow & recessed dual-cam gimbal cavity.
    sectionShell(hull, [
      [-74, 12, -3, 10], [-65, 24, -10, 17], [-42, 33, -15, 23], [-10, 35, -16, 26],
      [18, 36, -14, 25], [40, 35, -6, 24], [55, 31, 6, 22], [65, 24, 12, 20], [70, 13, 14, 18],
    ], upper, .72, { skin: lower, seam: m.dark })
    // Flush top battery pack with recessed perimeter seam + power button + 4 LEDs.
    const pack: ShellSection[] = [[-64, 12, 9, 17], [-50, 21, 13, 24], [-18, 23, 17, 29], [4, 21, 18, 29], [16, 15, 20, 27]]
    sectionShell(hull, pack, m.dark, .55)
    sectionShell(hull, pack.map(([z, w, b, t]) => [z, w - .6, b + .9, t + .9]), upper, .55)
    cylinder(hull, 4.0, .8, [0, 29.8, -14], m.dark)
    for (let i = 0; i < 4; i++) cylinder(hull, .65, .6, [(i - 1.5) * 2.5, 29.7, -22], m.green)
    label(hull, 'DJI', [15, 5.8], [0, 25.1, 32], 'transparent', [-Math.PI / 2 + .08, 0, 0], false, '#383e42')
    // Recessed forward LiDAR optical glass visor bar on nose brow.
    box(hull, [24, 5.2, 2.6], [0, 16.2, 67.2], m.black, 2.0)
    box(hull, [20, 3.0, 1.4], [0, 16.2, 68.1], m.glass, 1.2)
    // Integrated sculpted nose cheek cradles framing the vertical dual-camera gimbal cleanly!
    for (const side of [-1, 1]) {
      sectionShell(hull, [
        [36, 4.5, -12, 16, side * 22], [48, 5.2, -16, 18, side * 21],
        [58, 4.5, -15, 16, side * 19], [64, 2.8, -8, 12, side * 17],
      ], upper, .6)
      lens(hull, 5.0, [side * 25.5, 15.5, 55.5], m, [-.35, side * .45, 0], m.dark)
      lens(hull, 3.8, [side * 25, 8, -56], m, [-.2, side * 2.65, 0], m.dark)
      slots(hull, [side * 34.8, 3, -4], 8, 16, m, [0, side * Math.PI / 2, 0], 1.8)
    }
    // 3-axis gimbal mounted directly into the nose roof & cheek bay (zero detached sticks!).
    const cam = group(hull, 'stabilized-camera', [0, -5, 52])
    cylinder(cam, 7.5, 6, [0, 14, -4], m.dark)
    beam(cam, [0, 12, -4], [-14, 10, -4], 4.8, 5.2, m.black)
    beam(cam, [-14, 10, -4], [-14, -1, 1], 4.6, 5.2, m.black)
    cylinder(cam, 5.2, 4.5, [-13.5, -1, 1], m.dark, [0, 0, Math.PI / 2])
    box(cam, [25, 36, 21], [0, -1, 3], m.black, 5.6)
    box(cam, [20, 31, 1.2], [0, -1, 13.4], m.dark, 4.2)
    lens(cam, 8.2, [0, 7.5, 13.8], m, [0, 0, 0], m.chrome)
    lens(cam, 7.6, [0, -9.5, 13.8], m, [0, 0, 0], m.silver)
    for (const side of [-1, 1]) for (const front of [true, false]) {
      foldedDroneArm(hull, side, front, folded, m, upper, m.orange, {
        root: [side * 32, front ? 3 : 8, front ? 38 : -42],
        tip: [side * (front ? 118 : 110), front ? -3 : 10, front ? 104 : -98],
        legLen: 28, propR: 62, motorR: 9.2,
      })
    }
  } else if (mini) {
    // DJI Mini 5 Pro: iconic compact Mini silhouette with sculpted frog-eye brow sensors & nested vertical-capable gimbal.
    sectionShell(hull, [
      [-66, 11, -3, 10], [-56, 22, -10, 16], [-34, 30, -14, 20], [-8, 31, -15, 22],
      [18, 32, -13, 21], [40, 32, -5, 20], [54, 28, 5, 19], [62, 21, 11, 17], [66, 11, 13, 15],
    ], upper, .68, { skin: lower, seam: m.dark })
    // Subtle flush battery lid on rear-top + 4 green LEDs + crisp dark transparent DJI silkscreen.
    const pack: ShellSection[] = [[-60, 11, 8, 15], [-42, 19, 12, 21], [-12, 20, 15, 24], [8, 17, 16, 23]]
    sectionShell(hull, pack, m.dark, .55)
    sectionShell(hull, pack.map(([z, w, b, t]) => [z, w - .6, b + .8, t + .8]), upper, .55)
    cylinder(hull, 3.6, .7, [0, 24.8, -18], m.dark)
    for (let i = 0; i < 4; i++) cylinder(hull, .6, .5, [(i - 1.5) * 2.2, 24.7, -25], m.green)
    label(hull, 'DJI', [15, 5.6], [0, 21.6, 26], 'transparent', [-Math.PI / 2 + .06, 0, 0], false, '#383d40')
    // Signature Mini 5 Pro sculpted frog-eye omnidirectional vision sensor domes on the front brow!
    for (const side of [-1, 1]) {
      sphere(hull, [8.5, 7.2, 8.5], [side * 22.5, 13.5, 52], upper)
      lens(hull, 5.6, [side * 23.5, 13.5, 58.5], m, [-.12, side * .32, 0], m.dark)
      lens(hull, 3.6, [side * 23, 8, -48], m, [-.15, side * 2.7, 0], m.dark)
      slots(hull, [side * 31.2, 2, -4], 7, 14, m, [0, side * Math.PI / 2, 0], 1.7)
      // Sculpted lower chin cheeks framing the compact 3-axis gimbal cleanly.
      sectionShell(hull, [
        [34, 4.0, -10, 12, side * 20], [46, 4.6, -13, 13, side * 19],
        [56, 3.8, -10, 11, side * 17],
      ], upper, .6)
    }
    // Integrated compact vertical-capable 3-axis single-camera gimbal nestled inside nose recess.
    const cam = group(hull, 'stabilized-camera', [0, -4, 48])
    cylinder(cam, 6.8, 5, [0, 11, -4], m.dark)
    beam(cam, [0, 10, -4], [-13, 8, -3], 4.2, 4.6, m.silver)
    beam(cam, [-13, 8, -3], [-13, -2, 2], 4.2, 4.6, m.silver)
    cylinder(cam, 4.8, 4, [-12.5, -2, 2], m.dark, [0, 0, Math.PI / 2])
    box(cam, [26, 24, 21], [0, -2, 3], m.black, 6.4)
    lens(cam, 9.6, [0, -2, 13.4], m, [0, 0, 0], m.chrome)
    for (const side of [-1, 1]) for (const front of [true, false]) {
      foldedDroneArm(hull, side, front, folded, m, upper, m.orange, {
        root: [side * 29, front ? 2 : 7, front ? 36 : -39],
        tip: [side * (front ? 112 : 104), front ? -3 : 9, front ? 98 : -92],
        legLen: 25, propR: 58, motorR: 8.6,
      })
    }
  } else {
    // DJI Lito X1: distinct futuristic alabaster-white sleek fuselage with wrap-around dark optical visor & silver-tip blades.
    sectionShell(hull, [
      [-68, 10, -2, 8], [-56, 23, -9, 15], [-30, 32, -13, 19], [0, 34, -14, 20],
      [26, 33, -10, 19], [46, 29, -2, 17], [58, 23, 5, 15], [64, 14, 8, 13],
    ], upper, .78, { skin: lower, seam: m.dark })
    // Flush sculpted battery hump & sleek recessed dark optical visor band across nose.
    const pack: ShellSection[] = [[-56, 10, 7, 13], [-36, 18, 11, 19], [-6, 19, 13, 22], [14, 15, 14, 21]]
    sectionShell(hull, pack, m.dark, .6)
    sectionShell(hull, pack.map(([z, w, b, t]) => [z, w - .6, b + .8, t + .8]), upper, .6)
    for (let i = 0; i < 4; i++) cylinder(hull, .55, .5, [(i - 1.5) * 2.2, 22.8, -20], m.green)
    label(hull, 'DJI', [14, 5.4], [0, 20.6, 26], 'transparent', [-Math.PI / 2 + .07, 0, 0], false, '#2b3035')
    // Continuous wrap-around gloss visor band on sculpted nose brow.
    box(hull, [38, 6.4, 6.5], [0, 10.6, 58.6], m.black, 2.8)
    box(hull, [34, 3.8, 1.6], [0, 10.6, 61.5], m.glass, 1.5)
    for (const side of [-1, 1]) {
      lens(hull, 3.8, [side * 11.5, 10.6, 61.8], m, [0, side * .18, 0], m.dark)
      lens(hull, 3.4, [side * 24, 6, -48], m, [-.1, side * 2.75, 0], m.dark)
      slots(hull, [side * 33.2, 2, -6], 6, 14, m, [0, side * Math.PI / 2, 0], 1.8)
    }
    // Sleek compact rounded chin gimbal tucked tightly beneath the dark visor brow.
    const cam = group(hull, 'stabilized-camera', [0, -3.5, 48])
    cylinder(cam, 6.4, 5.5, [0, 9.5, -2], m.dark)
    beam(cam, [0, 8, -2], [12.5, 6, -2], 4.0, 4.4, m.dark)
    beam(cam, [12.5, 6, -2], [12.5, -2.5, 2], 4.0, 4.4, m.dark)
    box(cam, [24, 22, 20], [0, -2.5, 2.5], m.dark, 7.5)
    lens(cam, 8.8, [0, -2.5, 12.6], m, [0, 0, 0], m.silver)
    for (const side of [-1, 1]) for (const front of [true, false]) {
      foldedDroneArm(hull, side, front, folded, m, upper, m.silver, {
        root: [side * 30, front ? 1 : 6, front ? 34 : -38],
        tip: [side * (front ? 108 : 102), front ? -2 : 8, front ? 96 : -90],
        legLen: 23, propR: 56, motorR: 8.4,
      })
    }
  }
  return root
}

function guarded(spec: StudySpec, m: Mats) {
  const root = new T.Group(), flip = spec.slug === 'flip', avata = spec.slug === 'avata-360'
  if (flip) {
    // DJI Flip: vertical sculpted pearl-grey fuselage, flush top battery, real ToF forehead visor,
    // integrated chin gimbal, and authentic full-coverage carbon-spoke prop guards.
    const upper = m.light.clone(); upper.name = 'flip-pearl-grey'; upper.color.set('#d1d4d0'); upper.roughness = .38
    const lower = m.shell.clone(); lower.name = 'flip-dark-chassis'; lower.color.set('#464b4f'); lower.roughness = .48
    const carbon = m.dark.clone(); carbon.name = 'flip-carbon-spoke'; carbon.color.set('#282d32'); carbon.roughness = .42; carbon.metalness = .25
    // Sculpted vertical central fuselage (zero floating plates!).
    sectionShell(root, [
      [-48, 10, 14, 42], [-42, 16, 8, 49], [-24, 18.5, 5, 53], [6, 18.5, 5, 54],
      [28, 17.5, 8, 52], [40, 15, 14, 48], [46, 10.5, 20, 42],
    ], upper, .62, { skin: lower, seam: m.dark })
    // Flush integrated top battery deck contour + power button + 4 LEDs + crisp dark transparent DJI FLIP silkscreen.
    const deck: ShellSection[] = [[-36, 9, 44, 51], [-22, 13.5, 48, 55.2], [8, 13.5, 49, 55.6], [22, 11.5, 48, 54.4]]
    sectionShell(root, deck, m.dark, .5)
    sectionShell(root, deck.map(([z, w, b, t]) => [z, w - .6, b + .8, t + .8]), upper, .5)
    cylinder(root, 3.2, .7, [0, 56.2, -10], m.dark)
    for (let i = 0; i < 4; i++) cylinder(root, .55, .5, [(i - 1.5) * 2.1, 56.0, -17], m.green)
    label(root, 'DJI FLIP', [22, 5.4], [0, 55.8, 12], 'transparent', [-Math.PI / 2 + .06, 0, 0], false, '#32373b')
    // Real recessed 3D ToF / IR forehead optical visor seamlessly set into upper nose (NO "SENSOR" placard!).
    box(root, [21, 9.5, 3.2], [0, 40.5, 43.2], m.black, 2.8)
    box(root, [17.5, 6.2, 1.4], [0, 40.5, 44.5], m.glass, 1.8)
    for (const side of [-1, 1]) lens(root, 2.6, [side * 4.8, 40.5, 44.8], m, [0, 0, 0], m.dark)
    // Integrated 3-axis front camera gimbal nestled directly under the brow.
    const cam = group(root, 'front-gimbal', [0, 17.5, 47])
    cylinder(cam, 6.2, 5, [0, 9, -3], m.dark)
    beam(cam, [0, 8, -3], [-12, 6, -1], 3.8, 4.4, m.dark)
    beam(cam, [-12, 6, -1], [-12, -2, 2], 3.8, 4.4, m.dark)
    box(cam, [23, 21, 19], [0, -2, 2.5], m.black, 5.8)
    lens(cam, 8.8, [0, -2, 12.2], m, [0, 0, 0], m.chrome)
    // Rear cooling vents cleanly inset on the curved tail (zero floating screws!).
    slots(root, [0, 28, -46.8], 7, 16, m, [0, Math.PI, 0], 1.8)
    // 4 foldable enclosed carbon-spoke prop guards.
    const r = 43, spanX = 52, spanZ = 51
    for (const side of [-1, 1]) for (const front of [-1, 1]) {
      const x = side * spanX, z = front * spanZ
      // Contoured folding boom arm joining fuselage cleanly to motor hub.
      beam(root, [side * 15, 16, front * 24], [x, 14, z], 7.5, 6.2, upper)
      cylinder(root, 5.4, 7.5, [side * 16.5, 16, front * 25], m.dark)
      const cage = group(root, 'propeller-guard', [x, 14, z])
      // Airfoil outer duct shroud ring (top & bottom connected rim).
      const rim = new T.Shape(); rim.absarc(0, 0, r + 2.4, 0, Math.PI * 2, false)
      const hole = new T.Path(); hole.absarc(0, 0, r, 0, Math.PI * 2, true); rim.holes.push(hole)
      part(cage, new T.ExtrudeGeometry(rim, { depth: 8.5, bevelEnabled: true, bevelSize: .55, bevelThickness: .55, bevelSegments: 3, curveSegments: 56 }), upper, [0, 7.5, 0], [Math.PI / 2, 0, 0])
      // Inner top hub protection ring + 16 slender radial tensioned carbon spokes.
      ring(cage, 10.5, .9, [0, 8.4, 0], carbon, [Math.PI / 2, 0, 0])
      for (let i = 0; i < 16; i++) {
        const a = i * Math.PI * 2 / 16
        beam(cage, [Math.sin(a) * 10.5, 8.4, Math.cos(a) * 10.5], [Math.sin(a + .12) * r, 7.6, Math.cos(a + .12) * r], .85, 1.2, carbon)
        if (i % 4 === 0) {
          beam(cage, [Math.sin(a) * 8, -1.0, Math.cos(a) * 8], [Math.sin(a) * r, -.5, Math.cos(a) * r], 2.0, 1.8, upper)
        }
      }
      motor(root, [x, 14, z], 6.4, r - 3.5, m, side * .65 + front * .25, 3)
      cylinder(root, 6.8, 5, [x, 10.5, z], m.dark, [0, 0, 0], 5.2)
    }
    return root
  }

  if (!avata) {
    // DJI Neo 2: ultra-compact palm-sized vlog cinewhoop with molded solid ducts,
    // arched top finger-guard bridges, flush circular mode button, and clean micro-visor (zero billboards/floating dots!).
    const upper = m.light.clone(); upper.name = 'neo2-pearl-silver'; upper.color.set('#d8dad6'); upper.roughness = .36
    const lower = m.shell.clone(); lower.name = 'neo2-charcoal-belly'; lower.color.set('#555a5e'); lower.roughness = .46
    sectionShell(root, [
      [-47, 11, 12, 26], [-40, 17, 7, 32], [-20, 20.5, 5, 35.5], [10, 20.5, 5, 35.5],
      [30, 19, 7, 34], [41, 15, 11, 31], [47, 9, 15, 27],
    ], upper, .62, { skin: lower, seam: m.dark })
    // Iconic Neo flush circular backlit mode selector button + status LED ring on top!
    cylinder(root, 6.2, .9, [0, 35.6, 14], m.dark)
    ring(root, 5.2, .35, [0, 36.1, 14], m.green, [Math.PI / 2, 0, 0])
    cylinder(root, 3.6, 1.0, [0, 35.7, 14], upper)
    for (let i = 0; i < 4; i++) cylinder(root, .55, .5, [(i - 1.5) * 2.1, 35.6, -24], m.green)
    label(root, 'DJI NEO 2', [22, 4.8], [0, 35.8, -6], 'transparent', [-Math.PI / 2, 0, 0], false, '#353a3e')
    // Flush micro-sensor dark glass visor curved cleanly into nose brow (NO sticking-up "SENSOR" sign!).
    box(root, [18, 4.6, 2.2], [0, 27.2, 43.2], m.black, 1.8)
    box(root, [14.5, 2.6, 1.0], [0, 27.2, 44.0], m.glass, 1.0)
    // Integrated 2-axis front camera gimbal cleanly tucked into lower nose cheeks.
    for (const side of [-1, 1]) {
      sectionShell(root, [[24, 3.2, 7, 25, side * 14], [38, 3.5, 8, 22, side * 13], [46, 2.5, 11, 19, side * 12]], upper, .6)
    }
    const cam = group(root, 'front-gimbal', [0, 15.5, 43])
    box(cam, [20, 18, 17], [0, 0, 2], m.black, 5.2)
    lens(cam, 8.0, [0, 0, 10.6], m, [0, 0, 0], m.chrome)
    // Rear vents cleanly inside curved tail (zero floating screws!).
    slots(root, [0, 19, -46.2], 5, 14, m, [0, Math.PI, 0], 1.7)
    // 4 molded solid-wall cinewhoop prop ducts with integrated arched top finger-guard bridges.
    const r = 32.5, spanX = 39.5, spanZ = 38.5
    for (const side of [-1, 1]) for (const front of [-1, 1]) {
      const x = side * spanX, z = front * spanZ
      beam(root, [side * 15, 12, front * 22], [x, 10, z], 8.2, 6.4, upper)
      const duct = group(root, 'propeller-guard', [x, 10, z])
      // Solid curved-wall molded cinewhoop shroud.
      const wall = new T.Shape(); wall.absarc(0, 0, r + 2.5, 0, Math.PI * 2, false)
      const hole = new T.Path(); hole.absarc(0, 0, r, 0, Math.PI * 2, true); wall.holes.push(hole)
      part(duct, new T.ExtrudeGeometry(wall, { depth: 12.5, bevelEnabled: true, bevelSize: .65, bevelThickness: .65, bevelSegments: 3, curveSegments: 52 }), upper, [0, 11.5, 0], [Math.PI / 2, 0, 0])
      // Sleek arched top finger-guard inner ring + 4 slim aerodynamic bridges (clean, never cluttered).
      ring(duct, r * .55, .95, [0, 13.8, 0], upper, [Math.PI / 2, 0, 0])
      for (let i = 0; i < 4; i++) {
        const a = i * Math.PI / 2 + Math.PI / 4
        beam(duct, [Math.sin(a) * r * .55, 13.8, Math.cos(a) * r * .55], [Math.sin(a) * (r + .8), 11.8, Math.cos(a) * (r + .8)], 1.6, 1.5, upper)
        beam(duct, [Math.sin(a) * 6.5, .4, Math.cos(a) * 6.5], [Math.sin(a) * r, .4, Math.cos(a) * r], 2.2, 1.8, lower)
      }
      motor(root, [x, 10, z], 5.8, r - 3.2, m, side * .7 + front * .3, 3)
      cylinder(root, 6.2, 5, [x, 7.5, z], m.dark, [0, 0, 0], 4.8)
    }
    return root
  }

  // DJI Avata 360: stealth matte-graphite FPV cinewhoop with thick-walled aerodynamic prop ducts
  // and twin-fisheye 360° panoramic nose gimbal pod.
  const upper = m.shell.clone(); upper.name = 'avata-stealth-graphite'; upper.color.set('#383e44'); upper.roughness = .38; upper.metalness = .24
  const lower = m.dark.clone(); lower.name = 'avata-carbon-belly'; lower.color.set('#1f2428'); lower.roughness = .48
  sectionShell(root, [
    [-64, 12, 14, 30], [-54, 20, 9, 37], [-26, 23, 7, 42], [10, 23, 7, 41],
    [38, 21, 10, 38], [54, 17, 14, 34], [62, 11, 18, 29],
  ], upper, .64, { skin: lower, seam: m.black })
  // Flush top battery pack with recessed perimeter seam + 4 green charge LEDs + AVATA 360 transparent silkscreen.
  const pack: ShellSection[] = [[-52, 11, 31, 38], [-32, 16.5, 36, 44], [2, 16.5, 37, 44.5], [18, 13.5, 36, 42.5]]
  sectionShell(root, pack, m.black, .55)
  sectionShell(root, pack.map(([z, w, b, t]) => [z, w - .6, b + .8, t + .8]), upper, .55)
  for (let i = 0; i < 4; i++) cylinder(root, .65, .6, [(i - 1.5) * 2.5, 45.2, -26], m.green)
  label(root, 'AVATA 360', [26, 5.2], [0, 44.6, 2], 'transparent', [-Math.PI / 2 + .04, 0, 0], false, '#d8dfe2')
  // Rear heat-sink louver vents.
  slots(root, [0, 22, -63.4], 7, 18, m, [0, Math.PI, 0], 1.9)
  // Thick-walled aerodynamic FPV cinewhoop prop ducts + high-pitch 3-blade rotors + orange front nav strips.
  const r = 45.5, spanX = 54, spanZ = 52
  for (const side of [-1, 1]) for (const front of [-1, 1]) {
    const x = side * spanX, z = front * spanZ
    beam(root, [side * 16, 13, front * 28], [x, 12, z], 9.5, 7.5, lower)
    const duct = group(root, 'propeller-guard', [x, 12, z])
    const wall = new T.Shape(); wall.absarc(0, 0, r + 3.2, 0, Math.PI * 2, false)
    const hole = new T.Path(); hole.absarc(0, 0, r, 0, Math.PI * 2, true); wall.holes.push(hole)
    part(duct, new T.ExtrudeGeometry(wall, { depth: 14.5, bevelEnabled: true, bevelSize: .85, bevelThickness: .85, bevelSegments: 3, curveSegments: 56 }), upper, [0, 12.5, 0], [Math.PI / 2, 0, 0])
    ring(duct, r + 1.4, .95, [0, 13.4, 0], m.dark, [Math.PI / 2, 0, 0])
    // 4 aerodynamic bottom stator cross-arms supporting the FPV brushless motor.
    for (let i = 0; i < 4; i++) {
      const a = i * Math.PI / 2 + Math.PI / 4
      beam(duct, [Math.sin(a) * 7.5, -.8, Math.cos(a) * 7.5], [Math.sin(a) * r, -.5, Math.cos(a) * r], 2.6, 2.2, lower)
    }
    if (front > 0) {
      box(duct, [12, 2.0, 1.4], [side * 18, 6, r + 2.8], m.orange, .6, [0, side * .38, 0])
    }
    motor(root, [x, 12, z], 7.0, r - 3.5, m, side * .6 + front * .2, 3)
    cylinder(root, 7.4, 6, [x, 8.5, z], m.black, [0, 0, 0], 5.6)
  }
  // Twin shock-damper forks cradling the streamlined front/rear dual-fisheye 360° camera capsule.
  for (const side of [-1, 1]) {
    sectionShell(root, [
      [44, 4.0, 11, 31, side * 17.5], [58, 4.2, 13, 30, side * 17.0], [70, 3.2, 16, 28, side * 16.5],
    ], upper, .6)
    cylinder(root, 5.2, 3.2, [side * 17.5, 22, 68], m.dark, [0, 0, Math.PI / 2])
    ring(root, 4.8, .35, [side * 19.2, 22, 68], m.silver, [0, Math.PI / 2, 0])
  }
  const camera = group(root, 'front-gimbal', [0, 22, 68])
  box(camera, [27, 36, 25], [0, 0, 0], m.black, 8.2)
  for (const dir of [-1, 1]) {
    const opt = lens(camera, 13.5, [0, 0, dir * 12.2], m, dir === 1 ? [0, 0, 0] : [0, Math.PI, 0], m.chrome)
    sphere(opt, [9.2, 9.2, 6.2], [0, 0, 3.2], m.glass)
  }
  return root
}

function mobile(spec: StudySpec, m: Mats) {
  const root = new T.Group(), pro = spec.slug.endsWith('8p')
  // Contoured ergonomic smartphone gimbal handle with subtle palm swell & angled neck.
  const grip = group(root, 'contoured-handle', [0, 0, 0], [-Math.PI / 2, 0, 0])
  sectionShell(grip, [
    [6, 12.2, -11.5, 11.5], [14, 15.0, -14.2, 14.2], [44, 15.6, -15.4, 14.8],
    [80, 16.0, -15.8, 15.6], [116, 16.4, -15.4, 16.2], [130, 15.6, -14.6, 15.4], [136, 13.8, -13.0, 13.6],
  ], m.shell, .54)
  // Recessed rear elastomer grip pad + sculpted forefinger trigger.
  box(root, [18, 72, 1.0], [0, 62, -15.3], m.dark, .6)
  for (let i = -7; i <= 7; i++) box(root, [14, .55, .35], [0, 62 + i * 3.8, -15.8], m.black, .2)
  box(root, [10, 16, 4.5], [0, 108, -15.8], m.black, 2.2, [.22, 0, 0])
  // Bottom 1/4"-20 tripod foot & brushed metallic collar.
  cylinder(root, 12.0, 6, [0, 3, 0], m.dark)
  ring(root, 12.0, .4, [0, 6.2, 0], m.silver, [Math.PI / 2, 0, 0])
  // Front control deck: flush OLED status panel, concave 5D joystick, crimson shutter & mode buttons, transparent DJI silkscreen.
  label(root, 'DJI', [14, 5.4], [0, 31, 15.2], 'transparent', [0, 0, 0], false, '#cfd6da')
  if (pro) screen(root, 23, 29, [0, 110, 16.0], m, 'TRACK', [0, 0, 0], 1.6)
  else box(root, [24, 16, 1.2], [0, 116, 15.8], m.dark, 1.2)
  cylinder(root, 5.2, 2.0, [-5.2, pro ? 80 : 98, 15.6], m.dark, [Math.PI / 2, 0, 0])
  cylinder(root, 4.4, 2.4, [-5.2, pro ? 80 : 98, 16.2], m.black, [Math.PI / 2, 0, 0])
  ring(root, 4.1, .42, [-5.2, pro ? 80 : 98, 17.5], m.silver)
  cylinder(root, 3.0, 1.4, [7.6, pro ? 81 : 99, 15.8], m.red, [Math.PI / 2, 0, 0])
  cylinder(root, 2.1, 1.6, [7.6, pro ? 81 : 99, 16.1], m.black, [Math.PI / 2, 0, 0])
  cylinder(root, 2.6, 1.2, [7.6, pro ? 68 : 86, 15.7], m.dark, [Math.PI / 2, 0, 0])
  ring(root, 2.5, .25, [7.6, pro ? 68 : 86, 16.3], m.silver)
  // Left side knurled zoom/focus wheel.
  cylinder(root, 6.4, 5.4, [-17.4, 104, 0], m.black, [0, 0, Math.PI / 2])
  ring(root, 6.2, .35, [-20.1, 104, 0], m.silver, [0, Math.PI / 2, 0])
  for (let i = 0; i < 12; i++) {
    const a = i * Math.PI * 2 / 12
    box(root, [4.6, .65, .55], [-17.4, 104 + Math.cos(a) * 6.4, Math.sin(a) * 6.4], m.dark, .2, [a, 0, 0])
  }
  // Smooth curved 3-axis folding gimbal arm + stepped anodized motor drums.
  const arm = group(root, 'three-axis-arm')
  cylinder(arm, 16.2, 22, [0, 146, 0], m.dark)
  ring(arm, 16.2, .55, [0, 138, 0], m.silver, [Math.PI / 2, 0, 0])
  ring(arm, 16.2, .55, [0, 155, 0], m.silver, [Math.PI / 2, 0, 0])
  const lowerCurve = new T.CatmullRomCurve3([
    new T.Vector3(0, 155, 0),
    new T.Vector3(24, 158, 0),
    new T.Vector3(41, 166, 0),
  ])
  part(arm, new T.TubeGeometry(lowerCurve, 24, 7.2, 20, false), m.shell)
  cylinder(arm, 11.5, 20, [41, 166, 0], m.dark, [Math.PI / 2, 0, 0])
  ring(arm, 11.2, .5, [41, 166, 10.1], m.silver)
  const upperCurve = new T.CatmullRomCurve3([
    new T.Vector3(41, 166, 0),
    new T.Vector3(58, 192, 0),
    new T.Vector3(67, 230, 0),
  ])
  part(arm, new T.TubeGeometry(upperCurve, 28, 6.8, 20, false), m.shell)
  cylinder(arm, 16.0, 23, [65, 232, 0], m.dark, [0, 0, Math.PI / 2])
  ring(arm, 15.8, .55, [76.5, 232, 0], m.silver, [0, Math.PI / 2, 0])
  const topCurve = new T.CatmullRomCurve3([
    new T.Vector3(60, 235, 0),
    new T.Vector3(34, 246, 1),
    new T.Vector3(0, 248, 5),
  ])
  part(arm, new T.TubeGeometry(topCurve, 24, 6.0, 20, false), m.shell)
  // Sculpted magnetic smartphone clamp gripping top & bottom edges cleanly.
  cylinder(arm, 13.5, 6.5, [0, 248, 8.5], m.silver, [Math.PI / 2, 0, 0])
  box(arm, [34, 24, 8], [0, 248, 10], m.black, 4.5)
  for (const y of [210, 286]) {
    box(arm, [28, 5.6, 17], [0, y, 16], m.silver, 2.0)
    box(arm, [24, 2.4, 15], [0, y + (y > 248 ? -2.2 : 2.2), 16.5], m.dark, .8)
  }
  // Realistic titanium-framed flagship smartphone with edge-to-edge HUD + rear triple-camera island!
  const titanium = m.silver.clone(); titanium.name = 'phone-titanium-frame'; titanium.color.set('#aeb5ba'); titanium.roughness = .24; titanium.metalness = .88
  box(arm, [154, 73, 7.6], [0, 248, 19.2], titanium, 9.5)
  box(arm, [150, 69, 7.9], [0, 248, 19.2], m.black, 8.6)
  screen(arm, 146, 65, [0, 248, 22.4], m, 'OSMO  MOBILE', [0, 0, 0], 1.6)
  // Rear triple-camera bump on back of smartphone.
  box(arm, [26, 26, 2.8], [-51, 262, 14.4], m.dark, 4.5)
  for (const [cx, cy] of [[-57, 268], [-57, 256], [-45, 262]]) lens(arm, 4.4, [cx, cy, 13.2], m, [0, Math.PI, 0], m.chrome)
  // Sleek magnetic AI Tracking Module clipped cleanly below the phone clamp with recessed optics & fill light.
  box(arm, [22, 11.5, 13.5], [0, 201.5, 19], m.dark, 3.2)
  lens(arm, 3.6, [-4.2, 201.5, 25.6], m, [0, 0, 0], m.silver)
  box(arm, [7.5, 5.0, .8], [5.2, 201.5, 25.8], m.white, 1.2)
  sphere(arm, [.8, .8, .4], [0, 205.2, 25.8], m.green)
  return root
}

function rs(m: Mats) {
  const root = new T.Group()
  const carbon = m.shell.clone(); carbon.name = 'rs5-carbon-arm'; carbon.color.set('#2c3136'); carbon.roughness = .34; carbon.metalness = .28
  // Contoured 3-leg folding metal tripod with tapered legs & rubber non-slip feet.
  cylinder(root, 15.5, 14, [0, 32, 0], m.black)
  ring(root, 15.5, .45, [0, 38.5, 0], m.silver, [Math.PI / 2, 0, 0])
  for (let i = 0; i < 3; i++) {
    const a = i * Math.PI * 2 / 3 + Math.PI / 6
    const tip: V = [Math.sin(a) * 94, 4, Math.cos(a) * 94]
    const leg = group(root, `tripod-leg-${i}`, [Math.sin(a) * 10, 29, Math.cos(a) * 10])
    const delta = new T.Vector3(...tip).sub(new T.Vector3(Math.sin(a) * 10, 29, Math.cos(a) * 10))
    leg.quaternion.setFromUnitVectors(new T.Vector3(0, 0, 1), delta.clone().normalize())
    const len = delta.length()
    sectionShell(leg, [[0, 6.2, -5.5, 5.5], [len * .5, 5.2, -4.6, 4.6], [len - 6, 4.2, -3.6, 3.6], [len, 3.8, -3.4, 3.4]], m.shell, .55)
    sphere(root, [4.6, 3.8, 4.6], tip, m.dark)
  }
  // Ergonomic BG30 battery grip with elastomer ribs, silver collars & crimson release latch.
  cylinder(root, 15.2, 134, [0, 105, 0], m.dark)
  for (let i = 0; i < 16; i++) ring(root, 15.3, .45, [0, 56 + i * 6.0, 0], m.black, [Math.PI / 2, 0, 0])
  for (const y of [40, 168]) ring(root, 15.4, .65, [0, y, 0], m.silver, [Math.PI / 2, 0, 0])
  box(root, [8, 5, 4], [0, 166, -15.5], m.red, 1.2)
  label(root, 'DJI', [15, 5.8], [0, 102, 15.7], 'transparent', [0, 0, 0], false, '#cfd6da')
  // Sculpted control head with 1.8" OLED touchscreen, concave 5D joystick, crimson record button & RSA NATO rails.
  box(root, [42, 68, 39], [0, 206, 0], m.shell, 8.5)
  screen(root, 27, 34, [0, 215, 19.6], m, 'RONIN  RS5', [0, 0, 0], 1.6)
  cylinder(root, 4.6, 2.2, [-8.5, 185, 19.8], m.black, [Math.PI / 2, 0, 0])
  ring(root, 4.3, .38, [-8.5, 185, 21.0], m.silver)
  cylinder(root, 3.2, 1.5, [8.5, 185, 19.8], m.red, [Math.PI / 2, 0, 0])
  cylinder(root, 2.2, 1.8, [8.5, 185, 20.1], m.black, [Math.PI / 2, 0, 0])
  // Front knurled focus dial wheel & rear sculpted trigger.
  cylinder(root, 9.2, 8.0, [-23, 212, 0], m.black, [0, 0, Math.PI / 2])
  ring(root, 9.0, .4, [-27.1, 212, 0], m.silver, [0, Math.PI / 2, 0])
  for (let i = 0; i < 14; i++) {
    const a = i * Math.PI * 2 / 14
    box(root, [6.5, .75, .65], [-23, 212 + Math.cos(a) * 9.2, Math.sin(a) * 9.2], m.dark, .2, [a, 0, 0])
  }
  box(root, [11, 22, 6], [0, 204, -20.5], m.black, 2.5, [.2, 0, 0])
  // Side RSA NATO rail mount.
  box(root, [4.5, 32, 14], [22.2, 208, 0], m.black, 1.4)
  for (const y of [199, 217]) cylinder(root, 1.8, 1.2, [24.6, y, 0], m.gold, [0, 0, Math.PI / 2])
  // Stepped pan motor drum with crimson auto-lock switch.
  cylinder(root, 22.5, 28, [0, 253, 0], m.dark)
  ring(root, 22.5, .6, [0, 241, 0], m.silver, [Math.PI / 2, 0, 0])
  ring(root, 22.5, .6, [0, 265, 0], m.silver, [Math.PI / 2, 0, 0])
  box(root, [10, 5.2, 3.2], [0, 253, 22.4], m.red, 1.2)
  // Curved carbon-fiber Roll Arm sweeping cleanly from Pan motor to Roll motor.
  const panToRoll = new T.CatmullRomCurve3([
    new T.Vector3(0, 266, 0),
    new T.Vector3(56, 272, 0),
    new T.Vector3(76, 286, 0),
    new T.Vector3(82, 372, 0),
  ])
  part(root, new T.TubeGeometry(panToRoll, 40, 10.5, 20, false), carbon)
  label(root, 'RONIN', [34, 6.2], [40, 273, 10.8], 'transparent', [0, 0, 0], false, '#d2d8dc')
  // Roll motor drum with brushed chamfer ring & red axis-lock lever.
  cylinder(root, 23.5, 30, [82, 374, 0], m.dark, [Math.PI / 2, 0, 0])
  ring(root, 23.5, .65, [82, 374, 15.1], m.silver)
  ring(root, 23.5, .65, [82, 374, -15.1], m.silver)
  box(root, [10, 5.2, 3.2], [82, 374, 15.6], m.red, 1.2)
  // Sculpted carbon-fiber Tilt Arm sweeping cleanly from Roll motor to Tilt motor.
  const rollToTilt = new T.CatmullRomCurve3([
    new T.Vector3(82, 374, 9),
    new T.Vector3(34, 374, 9),
    new T.Vector3(2, 370, 18),
    new T.Vector3(0, 358, 70),
  ])
  part(root, new T.TubeGeometry(rollToTilt, 36, 9.2, 20, false), carbon)
  // Tilt motor drum with brushed ring & fine-tune tension knob.
  cylinder(root, 20.5, 26, [0, 358, 70], m.dark, [0, 0, Math.PI / 2])
  ring(root, 20.5, .6, [-13.1, 358, 70], m.silver, [0, Math.PI / 2, 0])
  cylinder(root, 7.5, 4.5, [-15.2, 358, 70], m.black, [0, 0, Math.PI / 2])
  // Dual-layer Arca-Swiss + Manfrotto machined quick-release camera plate with ruler ticks, knob & red lock!
  box(root, [94, 7.5, 52], [32, 353, 70], m.black, 2.2)
  box(root, [84, 5.0, 42], [32, 359, 70], m.dark, 1.6)
  for (let i = 0; i < 9; i++) box(root, [1.0, .4, 5.5], [-4 + i * 9, 361.7, 86], m.silver, .15)
  cylinder(root, 5.5, 6.0, [79, 353, 86], m.silver, [Math.PI / 2, 0, 0])
  box(root, [11, 5.2, 3.2], [58, 351, 96.4], m.red, 1.2)
  return root
}

function cinema(m: Mats) {
  const root = new T.Group()
  const carbon = m.shell.clone(); carbon.name = 'ronin4d-carbon-chassis'; carbon.color.set('#31363b'); carbon.roughness = .36; carbon.metalness = .28
  // Architectural CNC-machined cinema camera body (clean chamfered block, zero floating artifacts!).
  box(root, [104, 110, 146], [0, 74, -14], carbon, 10)
  // Recessed dark carbon-fiber side panels + properly bounded side cooling louver bay (zero stray lines!).
  box(root, [2.2, 74, 104], [52.2, 74, -14], m.dark, 2.5)
  slots(root, [53.4, 74, -14], 14, 62, m, [0, Math.PI / 2, 0], 3.8)
  // Operator-left cinema control deck with recessed backlit buttons, rotary ND/ISO wheel & SDI ports.
  box(root, [2.4, 76, 106], [-52.2, 74, -14], m.black, 2.5)
  for (let i = 0; i < 12; i++) {
    cylinder(root, 2.8, 1.8, [-53.8, 55 + Math.floor(i / 4) * 14, -44 + (i % 4) * 16], i === 1 ? m.red : m.silver, [0, 0, Math.PI / 2])
  }
  cylinder(root, 8.2, 3.5, [-54.2, 86, 18], m.dark, [0, 0, Math.PI / 2])
  ring(root, 8.0, .4, [-56.0, 86, 18], m.silver, [0, Math.PI / 2, 0])
  // Rear TB50 cinema battery pack + 4 glowing charge LEDs + transparent DJI RONIN 4D silkscreen.
  box(root, [88, 96, 36], [0, 72, -102], m.dark, 6)
  box(root, [74, 82, 4], [0, 72, -119], m.black, 3)
  for (let i = 0; i < 4; i++) cylinder(root, 1.3, .8, [-9 + i * 6, 39, -121.2], m.green, [Math.PI / 2, 0, 0])
  label(root, 'DJI  RONIN 4D', [64, 10], [0, 96, -121.3], 'transparent', [0, Math.PI, 0], false, '#d2d8dc')
  // Rubberized bottom baseplate with 4 anti-slip cinema feet (cleanly grounded at Y=0).
  box(root, [94, 8, 134], [0, 15, -14], m.black, 3)
  for (const sx of [-38, 38]) for (const sz of [-66, 36]) cylinder(root, 8, 11, [sx, 5.5, sz], m.dark)
  // Sculpted Dual Cinema Handgrips on angled rosette arms with wrist contour, thumbwheel & red REC button.
  for (const side of [-1, 1]) {
    cylinder(root, 12, 6, [side * 54, 72, -6], m.silver, [0, 0, Math.PI / 2])
    beam(root, [side * 55, 72, -6], [side * 94, 88, 14], 12, 15, m.black)
    cylinder(root, 8.5, 16, [side * 94, 88, 14], m.silver, [0, 0, Math.PI / 2])
    // Contoured pistol-style cinema grip with ribbed elastomer wrap.
    const grip = group(root, `cinema-handgrip-${side}`, [side * 98, 72, 14], [.14, 0, side * -.08])
    box(grip, [26, 86, 32], [0, -10, 0], m.dark, 9.5)
    for (let i = -5; i <= 5; i++) box(grip, [27.0, 1.2, 24], [0, -14 + i * 5.2, 0], m.black, .5)
    // Upper thumb control deck: crimson record button + silver scroll wheel.
    cylinder(grip, 4.6, 2.2, [0, 24, 16.2], m.red, [Math.PI / 2, 0, 0])
    cylinder(grip, 4.2, 2.0, [side * -6, 10, 16.2], m.silver, [Math.PI / 2, 0, 0])
  }
  // Sleek CNC Top Carrying Handle on NATO rail (solid front & rear pillars — zero clipping!).
  box(root, [30, 5, 110], [0, 131, -14], m.black, 1.5)
  beam(root, [0, 132, 32], [0, 164, 24], 15, 18, m.black)
  beam(root, [0, 132, -56], [0, 164, -52], 14, 16, m.black)
  box(root, [18, 15, 92], [0, 166, -14], m.dark, 5)
  box(root, [20, 10, 62], [0, 166, -14], m.black, 3)
  // Articulated High-Bright Main Monitor mounted cleanly BEHIND its rear casing (mathematically ZERO screen clipping!).
  const monY = 204, monZ = -34
  beam(root, [0, 170, -48], [0, monY, -46], 9, 9, m.silver)
  cylinder(root, 7.5, 14, [0, monY, -45.5], m.dark, [0, 0, Math.PI / 2])
  box(root, [24, 20, 8], [0, monY, -41.5], m.black, 2.5)
  // Screen center at z = -35.5 (back at -37.5, front glass at -33.5) — bracket stays strictly at z <= -37.5!
  screen(root, 96, 60, [0, monY, monZ], m, 'RONIN  4D', [-.14, 0, 0], 4.0)
  // Iconic 4-Axis Active Z-Axis Spring-Damped Gimbal Boom (twin CNC parallel linkages + central damper cylinder).
  for (const side of [-1, 1]) {
    const x = side * 44
    beam(root, [x, 42, 46], [x, 86, 108], 10, 12, carbon)
    beam(root, [x, 58, 42], [x, 102, 104], 8, 9, m.dark)
    for (const [y, z] of [[42, 46], [58, 42], [86, 108], [102, 104]]) {
      cylinder(root, 8.8, 7, [x, y, z], m.dark, [0, 0, Math.PI / 2])
      ring(root, 8.4, .55, [x + side * 3.6, y, z], m.red, [0, Math.PI / 2, 0])
      cylinder(root, 4.4, 7.6, [x, y, z], m.silver, [0, 0, Math.PI / 2])
    }
  }
  // Central Z-axis hydraulic/spring tension strut.
  beam(root, [0, 50, 52], [0, 92, 104], 12, 12, m.black)
  for (let i = 0; i < 6; i++) {
    const t = .22 + i * .11
    ring(root, 8.2, 1.1, [0, 50 + (92 - 50) * t, 52 + (104 - 52) * t], m.silver, [.68, 0, 0])
  }
  // Zenmuse X9 4-Axis Cinema Camera Head + Geared DL Prime Lens + One-Piece Flared Matte Box + LiDAR Module!
  const camera = group(root, 'four-axis-camera', [0, 98, 114])
  box(camera, [84, 76, 68], [0, 0, 0], m.dark, 11)
  box(camera, [88, 14, 52], [0, 0, -2], m.black, 4)
  // Geared cinema prime lens barrel with brushed focus/iris gear rings & crimson index line.
  cylinder(camera, 34, 72, [0, 0, 48], m.black, [Math.PI / 2, 0, 0])
  for (const z of [22, 34, 54, 72]) {
    ring(camera, 34.4, 1.3, [0, 0, z], z === 34 ? m.red : m.silver)
  }
  for (let i = 0; i < 24; i++) {
    const a = i * Math.PI * 2 / 24
    box(camera, [1.5, 1.6, 8], [Math.cos(a) * 35.4, Math.sin(a) * 35.4, 54], m.dark, .3, [0, 0, a])
  }
  lens(camera, 33, [0, 0, 84], m, [0, 0, 0], m.chrome)
  // Seamless one-piece hollow cinema Matte Box (ExtrudeGeometry — ZERO corner gaps!) + top French flag!
  const mbOuter = new T.Shape()
  const mw = 52, mh = 41, mr = 4
  mbOuter.moveTo(-mw + mr, -mh); mbOuter.lineTo(mw - mr, -mh); mbOuter.quadraticCurveTo(mw, -mh, mw, -mh + mr)
  mbOuter.lineTo(mw, mh - mr); mbOuter.quadraticCurveTo(mw, mh, mw - mr, mh); mbOuter.lineTo(-mw + mr, mh)
  mbOuter.quadraticCurveTo(-mw, mh, -mw, mh - mr); mbOuter.lineTo(-mw, -mh + mr); mbOuter.quadraticCurveTo(-mw, -mh, -mw + mr, -mh)
  const mbInner = new T.Path()
  const iw = 47.5, ih = 36.5, ir = 3
  mbInner.moveTo(-iw + ir, -ih); mbInner.lineTo(iw - ir, -ih); mbInner.quadraticCurveTo(iw, -ih, iw, -ih + ir)
  mbInner.lineTo(iw, ih - ir); mbInner.quadraticCurveTo(iw, ih, iw - ir, ih); mbInner.lineTo(-iw + ir, ih)
  mbInner.quadraticCurveTo(-iw, ih, -iw, ih - ir); mbInner.lineTo(-iw, -ih + ir); mbInner.quadraticCurveTo(-iw, -ih, -iw + ir, -ih)
  mbOuter.holes.push(mbInner)
  part(camera, new T.ExtrudeGeometry(mbOuter, { depth: 22, bevelEnabled: true, bevelSize: .8, bevelThickness: .8, bevelSegments: 2, curveSegments: 12 }), m.black, [0, 0, 80])
  // Hinged top carbon French flag above matte box.
  box(camera, [104, 2.2, 24], [0, 44, 112], carbon, .8, [-.26, 0, 0])
  // LiDAR Rangefinder Module cleanly mounted atop X9 via CNC bridge bracket with dual optical windows.
  box(camera, [16, 16, 20], [0, 44, 26], m.black, 2.5)
  box(camera, [52, 22, 32], [0, 56, 36], carbon, 5)
  box(camera, [44, 12, 2], [0, 56, 51.6], m.black, 2.4)
  box(camera, [46, 1.4, 1.2], [0, 64.5, 51.8], m.red, .5)
  lens(camera, 5.4, [-10, 56, 52.6], m, [0, 0, 0], m.silver)
  lens(camera, 5.4, [10, 56, 52.6], m, [0, 0, 0], m.silver)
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
