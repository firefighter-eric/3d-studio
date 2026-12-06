/** Photo-based exterior studies. These are intentionally NOT manufacturer CAD.
 * Authored in millimetres; the exporter converts to approximate metres.
 * Official DJI assets never pass through this builder.
 */
import * as T from 'three'
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'

type V = [number, number, number]
export interface StudySpec { slug: string; name: string; family: string }
export interface SurfaceLabel { text: string; background: string; screen?: boolean }
export const surfaceLabels = new Map<string, SurfaceLabel>()

function materials() {
  const make = (name: string, color: string, roughness: number, metalness = 0) => new T.MeshStandardMaterial({ name, color, roughness, metalness })
  return {
    shell: make('graphite-polymer', '#363a3b', .4, .12), dark: make('rubber', '#141919', .72),
    black: make('black-anodized', '#080d11', .27, .35), silver: make('brushed-alloy', '#737d80', .29, .8),
    light: make('light-grey-polymer', '#b9bcb8', .4, .08), white: make('warm-grey-polymer', '#d0d1cc', .42),
    red: make('record-red', '#c85335', .32), orange: make('propeller-tip', '#d27834', .5),
    glass: new T.MeshPhysicalMaterial({ name: 'coated-optical-glass', color: '#243c42', roughness: .09, metalness: .32, clearcoat: 1, clearcoatRoughness: .08 }),
    green: new T.MeshStandardMaterial({ name: 'status-led', color: '#acd278', emissive: '#62a642', emissiveIntensity: .5, roughness: .3 }),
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
function label(p: T.Object3D, text: string, size: [number, number], pos: V, bg = '#252b2d', rot: V = [0, 0, 0], screen = false) {
  const key = `label:${text}:${bg}:${screen}`
  surfaceLabels.set(key, { text, background: bg, screen })
  return part(p, new T.PlaneGeometry(...size), new T.MeshStandardMaterial({ name: key, color: '#ffffff', roughness: screen ? .22 : .6, metalness: screen ? .12 : 0 }), pos, rot)
}
function screw(p: T.Object3D, pos: V, m: Mats, r = .9, rot: V = [0, 0, 0]) {
  const g = group(p, 'fastener', pos, rot)
  cylinder(g, r, .5, [0, 0, 0], m.silver, [Math.PI / 2, 0, 0])
  box(g, [r * .95, .21, .16], [0, 0, .28], m.black, .05)
  box(g, [.21, r * .95, .16], [0, 0, .29], m.black, .05)
}
function lens(p: T.Object3D, r: number, pos: V, m: Mats, rot: V = [0, 0, 0]) {
  const g = group(p, 'lens-assembly', pos, rot)
  // Stepped retaining bezel around a recessed optical element. The inner
  // wall and glass catch real highlights as the viewing direction changes.
  const section = [[.59,.12],[.65,.24],[.81,.27],[.9,.22],[.97,.21],[1,.14],[1,-.10],[.59,-.10],[.59,.12]]
  const bezel = new T.LatheGeometry(section.map(([radius,z]) => new T.Vector2(radius*r,z*r)).reverse(),48)
  part(g,bezel,m.black,[0,0,0],[Math.PI/2,0,0])
  ring(g, r*.88,r*.025,[0,0,r*.225],m.silver)
  cylinder(g,r*.61,r*.07,[0,0,r*.055],m.dark,[Math.PI/2,0,0])
  sphere(g,[r*.58,r*.58,r*.14],[0,0,r*.12],m.glass)
  ring(g,r*.38,r*.016,[0,0,r*.217],m.black)
  return g
}
function slots(p: T.Object3D, pos: V, count: number, length: number, m: Mats, rot: V = [0, 0, 0], spacing = 1.8) {
  const g = group(p, 'ventilation', pos, rot)
  for (let i = 0; i < count; i++) box(g, [length, .55, .35], [0, (i - (count - 1) / 2) * spacing, 0], m.black, .2)
}
function screen(p: T.Object3D, w: number, h: number, pos: V, m: Mats, text = 'OSMO', rot: V = [0, 0, 0]) {
  const g = group(p, 'display', pos, rot)
  box(g, [w, h, 3], [0, 0, 0], m.black, 2)
  label(g, text, [w - 3, h - 3], [0, 0, 1.6], '#0d2029', [0, 0, 0], true)
  return g
}

function pocket(spec: StudySpec, variant: string, m: Mats) {
  const root = new T.Group(), pro = spec.slug.endsWith('4p')
  const h = pro ? 99 : 96
  const grip = group(root,'contoured-handgrip',[0,0,0],[-Math.PI/2,0,0])
  sectionShell(grip,[[0,13,-10,10],[2,15.8,-12.5,12.5],[9,16.4,-13.2,13.2],
    [32,16,-13,14],[55,16.3,-13.9,14],[h-5,17,-14,14],[h,15,-12,12]],m.shell,.51)
  box(root, [30, h - 10, 1], [0, h / 2, -13.7], m.dark, .4)
  box(root, [33.5, 1, 27.6], [0, 8, 0], m.black, .4)
  for (const x of [-16.7, 16.7]) slots(root, [x, 40, 0], 7, 12, m, [0, Math.sign(x) * Math.PI / 2, 0], 2.4)
  const wide = (pro && variant === 'default') || (!pro && variant === 'alternate')
  screen(root, wide ? 46 : 29, wide ? 28 : 48, [0, 70, 15], m, '4K  60', [0, 0, 0])
  cylinder(root, 5, 3, [-7, 28, 15.5], m.black, [Math.PI / 2, 0, 0]); ring(root, 4, .6, [-7, 28, 17.2], m.silver)
  cylinder(root, 3.4, 1.4, [8, 28, 15], m.orange, [Math.PI / 2, 0, 0]); cylinder(root, 2.3, 1.5, [8, 28, 15.5], m.black, [Math.PI / 2, 0, 0])
  if (pro) for (const x of [-7, 7]) cylinder(root, 3.2, 1, [x, 45, 14.7], m.dark, [Math.PI / 2, 0, 0])
  label(root, 'OSMO', [17, 5], [0, 13, 14.2]); box(root, [8, 3.1, .4], [0, 5, 14], m.black, 1)
  for (const x of [-10, 10]) screw(root, [x, 7, -14.4], m)
  cylinder(root, 11, 8, [0, h + 3, 0], m.black)
  ring(root, 10.5, .7, [0, h + 5, 0], m.silver, [Math.PI / 2, 0, 0])
  const gimbal = group(root, 'three-axis-gimbal')
  beam(gimbal, [11, h + 6, -2], [21, h + 26, -2], 9, 12, m.shell)
  cylinder(gimbal, 10, 11, [18, h + 29, -2], m.dark, [0, 0, Math.PI / 2])
  box(gimbal, [30, pro ? 45 : 28, 27], [0, h + 28, 0], m.shell, 7)
  if (pro) for (const dy of [-10.3, 10.3]) lens(gimbal, 8.8, [0, h + 28 + dy, 14], m)
  else { box(gimbal, [24, 23, 2], [0, h + 28, 14], m.black, 5); lens(gimbal, 8.8, [0, h + 28, 16], m) }
  label(gimbal, 'DJI', [11, 5], [0, h + 28, -13.6], '#363a3b', [0, Math.PI, 0])
  return root
}

function action(spec: StudySpec, m: Mats) {
  const root = new T.Group()
  sectionShell(root,[[-15.5,32,5,45],[-13,35,2.8,47],[-9,36.5,1.5,48.5],
    [11,36.5,1.5,48.5],[14,35.8,2.4,47.8],[15.5,33,4,46]],m.shell,.31)
  box(root, [71, 45, 2], [0, 25, 15.4], m.dark, 5)
  box(root, [71, 1, 30], [0, 6.5, 0], m.black, .4)
  screen(root, 27, 31, [-19, 27, 17], m, '4K / 60')
  const outer = part(root, new T.CylinderGeometry(18.8, 18.8, 5, 8), m.black, [17, 28, 19], [Math.PI / 2, Math.PI / 8, 0])
  outer.name = 'octagonal-lens-protector'; lens(root, 16.8, [17, 28, 22], m)
  label(root, 'ACTION 6', [27, 4.3], [-15, 7, 16.5], '#141919')
  screen(root, 65, 38, [0, 26, -16], m, '4K  60', [0, Math.PI, 0])
  box(root, [11, 1.8, 8], [22, 48.5, -1], m.dark, 2); cylinder(root, 2.3, .3, [22, 49.5, -1], m.red)
  box(root, [1, 30, 20], [36.6, 24, 0], m.dark, .4)
  slots(root, [-36.6, 27, 0], 7, 9, m, [0, -Math.PI / 2, 0])
  cylinder(root, 2.3, .5, [30, 7, 16.7], m.black, [Math.PI / 2, 0, 0])
  box(root, [30, 3, 20], [0, 1.8, 0], m.black, 1.3)
  for (const x of [-12, 12]) screw(root, [x, 4, 15], m)
  return root
}

function panorama(spec: StudySpec, m: Mats) {
  const root = new T.Group(), second = spec.slug === '360-2'
  const outer = group(root,'panoramic-housing',[0,0,0],[-Math.PI/2,0,0])
  sectionShell(outer,[[0,23,-12,12],[3,28,-15,15],[10,30,-16,16],
    [47,30.5,-16.5,16.5],[78,30,-16,16],[86,27,-14.5,14.5],[89,23,-12,12]],second?m.shell:m.dark,.47)
  box(root, [56, 34, 1], [0, 23, 16.4], m.black, .4)
  for (const side of [-1, 1]) {
    const optical = lens(root, 21, [0, 65, side * 18], m, side === 1 ? [0, 0, 0] : [0, Math.PI, 0])
    sphere(optical, [14, 14, 8], [0, 0, 5], m.glass)
  }
  screen(root, 48, 27, [0, 25, 18], m, '8K  360°')
  for (const x of [-16, 16]) cylinder(root, 2.7, .8, [x, 7.5, 17], x < 0 && second ? m.red : m.silver, [Math.PI / 2, 0, 0])
  label(root, second ? 'OSMO 360 II' : 'OSMO 360', [36, 8], [0, 27, -16.6], '#141919', [0, Math.PI, 0])
  slots(root, [-30.5, 35, 0], 9, 12, m, [0, -Math.PI / 2, 0])
  box(root, [1, 35, 21], [30.5, 28, 0], m.dark, .4)
  cylinder(root, 3, 1, [0, 0, 0], m.silver)
  return root
}

function nano(m: Mats) {
  const root = new T.Group()
  sectionShell(root,[[-14,23,44,68],[-11,28,41,71],[-5,30,40,72],
    [8,30,40,72],[13,28,41,71],[14.4,24,43,69]],m.shell,.48)
  lens(root, 14, [16, 56, 16], m)
  label(root, 'DJI', [14, 10], [-11, 56, 14.5], '#363a3b', [0, 0, -Math.PI / 2])
  box(root, [4.1, 7.1, 1], [-23, 56, 14.1], m.dark, 1.3)
  box(root, [1.4, 3.8, .45], [-23, 56, 14.7], m.green, .6)
  cylinder(root, .55, .5, [-17, 56, 14.5], m.black, [Math.PI / 2, 0, 0])
  box(root, [9.2, .85, 4.4], [-12, 71.9, 0], m.dark, .4)
  box(root, [57, 36, 17], [0, 20, -3], m.shell, 6)
  screen(root, 52, 31, [0, 20, 7], m, '4K  NANO')
  for (const side of [-1, 1]) {
    box(root, [1.1, 4.6, 7], [side * 28.6, 29, -3], m.dark, .5)
  }
  box(root, [45, 2, 14], [0, 39, -3], m.black, .5)
  for (const x of [-16, 16]) cylinder(root, 3.5, .6, [x, 50, -14.2], m.silver, [Math.PI / 2, 0, 0])
  slots(root, [-30, 56, 0], 5, 9, m, [0, -Math.PI / 2, 0])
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
  const w = flagship ? 114 : 102, h = flagship ? 37 : 34, depth = 48
  const tray = group(root, 'charging-case')
  // The molded perimeter is open at the top, with a separate charging tray.
  const caseMetal = m.shell.clone()
  caseMetal.name = 'satin-charging-case'; caseMetal.color.set('#70716f'); caseMetal.metalness = .48
  const loop = (width:number,depth:number,r:number) => {
    const shape = new T.Shape(), x=width/2, z=depth/2
    shape.moveTo(-x+r,-z);shape.lineTo(x-r,-z);shape.quadraticCurveTo(x,-z,x,-z+r)
    shape.lineTo(x,z-r);shape.quadraticCurveTo(x,z,x-r,z);shape.lineTo(-x+r,z)
    shape.quadraticCurveTo(-x,z,-x,z-r);shape.lineTo(-x,-z+r);shape.quadraticCurveTo(-x,-z,-x+r,-z)
    return shape
  }
  const wall = loop(w-1,depth-1,7)
  wall.holes.push(loop(w-6.5,depth-6.5,4.5))
  part(tray,new T.ExtrudeGeometry(wall,{depth:h-1,bevelEnabled:true,bevelSize:.5,bevelThickness:.5,bevelSegments:2,curveSegments:8}),caseMetal,[0,.5,0],[-Math.PI/2,0,0])
  box(tray,[w-4,3,depth-4],[0,2,0],caseMetal,1.4)
  const insert = loop(w-8,depth-8,4)
  for (const x of [-(flagship?35:31),0,flagship?35:31]) {
    const socket = loop(x===0?32:28,x===0?24:20,3)
    const well = new T.Path(socket.getPoints(8).map(v=>new T.Vector2(v.x+x,v.y)))
    insert.holes.push(well)
  }
  part(tray,new T.ExtrudeGeometry(insert,{depth:4,bevelEnabled:false,curveSegments:8}),m.dark,[0,h-10,0],[-Math.PI/2,0,0])
  const lid = group(tray, 'open-hinged-lid', [0, h - 1, -depth / 2], [-.35, 0, 0])
  box(lid, [w, depth, 5], [0, depth / 2, -1], caseMetal, 3)
  box(lid, [w - 8, depth - 9, 4], [0, depth / 2, 2.2], m.black, 3)
  for (const x of [-28, 0, 28]) box(lid, [22, 13, 3], [x, 12, 5], m.dark, 3)
  cylinder(tray, 2.5, w - 21, [0, h, -depth / 2], m.silver, [0, 0, Math.PI / 2])
  box(tray, [25, 15, 2], [0, h - 5, depth / 2 + .6], m.shell, 2)
  box(tray, [16, .6, .6], [0, h - 9, depth / 2 + 1.8], m.black, .2)
  for (let i = 0; i < 4; i++) sphere(tray, [.6, .6, .3], [-7.5 + i * 5, 10, depth / 2 + .2], m.green)
  box(tray, [10, 3.4, 1], [0, 11, -depth / 2 - .1], m.black, 1)
  for (const side of [-1, 1]) {
    const tx = group(root, `transmitter-${side}`, [side * (flagship ? 35 : 31), 27, 0], [0, side * -.15, 0])
    const mat = second && side < 0 ? m.white : m.shell
    box(tx, [flagship ? 24 : 22, flagship ? 31 : 25, 15], [0, 8, 0], mat, flagship ? 5 : 6)
    box(tx, [15, 22, 3], [0, 8, -9], m.black, 2)
    label(tx, 'DJI', [12, 8], [0, 9, 7.7], second && side < 0 ? '#d0d1cc' : '#363a3b')
    for (let x = -6; x <= 6; x += 2.4) for (let z = -3; z <= 3; z += 2) cylinder(tx, .45, .3, [x, flagship ? 24 : 21, z], m.black)
    cylinder(tx, 1.8, .6, [11.4, 7, 0], m.black, [0, 0, Math.PI / 2]); sphere(tx, [.5, 1.5, .25], [-7, 16, 7.6], m.green)
  }
  const rx = group(root, 'receiver', [0, 24, 1])
  box(rx, [flagship ? 28 : 27, flagship ? 29 : 21, 19], [0, 8, 0], m.dark, 4)
  if (flagship || s) screen(rx, 21, 15, [0, 10, 10], m, flagship ? '-12 dB' : 'RX')
  else label(rx, 'DJI', [15, 7], [0, 9, 9.7], '#141919')
  cylinder(rx, 4, 5, [16, 12, 0], m.silver, [0, 0, Math.PI / 2])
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
