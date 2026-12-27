import { Box3, InstancedMesh, Matrix4, Mesh, Vector3, type Object3D } from 'three'
import type { AssetId } from '../data/catalog'

export type Subject = AssetId | 'person'
export type Size = { width: number; height: number; depth: number }
export type Stand = Size & { subject: Subject; index: number; x: number; shift: Vector3 }
export type Lineup = Size & { items: Stand[] }

// Measure actual vertices. Bounding boxes of rotated instances can be much
// larger than their contents, especially for sloping branches and towers.
export function measure(root: Object3D) {
  const bounds = new Box3()
  const matrix = new Matrix4(), instance = new Matrix4(), point = new Vector3()
  root.updateWorldMatrix(true, true)
  root.traverseVisible(mesh => {
    if (!(mesh instanceof Mesh)) return
    const positions = mesh.geometry.getAttribute('position')
    const count = mesh instanceof InstancedMesh ? mesh.count : 1
    for (let i = 0; i < count; i++) {
      matrix.copy(mesh.matrixWorld)
      if (mesh instanceof InstancedMesh) {
        mesh.getMatrixAt(i, instance)
        matrix.multiply(instance)
      }
      for (let j = 0; j < positions.count; j++) {
        bounds.expandByPoint(point.fromBufferAttribute(positions, j).applyMatrix4(matrix))
      }
    }
  })
  if (bounds.isEmpty() || !Number.isFinite(bounds.getSize(point).length())) throw Error('Missing metric geometry')
  return bounds
}

// Place each front edge on z = 0 so close-ups of a camera beside a skyscraper
// remain reachable. Do not alter any mesh or the saved display transforms.
export function arrange(objects: { subject: Subject; bounds: Box3 }[]): Lineup {
  const items = objects.map(({ subject, bounds }, index) => {
    const { x: width, y: height, z: depth } = bounds.getSize(new Vector3())
    const shift = new Vector3(-(bounds.min.x + bounds.max.x) / 2, -bounds.min.y, -bounds.max.z)
    return { subject, index, x: 0, width, height, depth, shift }
  }).sort((a,b) => a.height - b.height)
  let width = 0, height = 0, depth = 0
  items.forEach((item,i) => {
    if (i) width += .18 * Math.max(item.width, items[i-1].width, Math.min(item.height, items[i-1].height))
    item.x = width + item.width / 2
    width += item.width
    height = Math.max(height, item.height)
    depth = Math.max(depth, item.depth)
  })
  for (const item of items) {
    item.x -= width / 2
    item.shift.x += item.x
  }
  return { items, width, height, depth }
}

export const nameOfSize = (v: number) => v < 1
  ? Number((v * 1000).toFixed(1)) + ' mm'
  : v >= 1000 ? Number((v / 1000).toFixed(3)) + ' km' : Number(v.toFixed(3)) + ' m'

export function niceStep(span: number) {
  const base = 10 ** Math.floor(Math.log10(span))
  return base * (span >= base * 5 ? 5 : span >= base * 2 ? 2 : 1)
}

export const fieldOfView = 38
export function framing(subject: Size & { x?: number }, w: number, h: number, eye: boolean) {
  const { x = 0, width, depth, height } = subject
  const tan = Math.tan(fieldOfView * Math.PI / 360)
  // Fit the projected box between the toolbar, the ruler and the upper edge.
  const elevation = eye ? 0 : Math.min(.58, .175 + .32 * depth / Math.max(height, width, depth))
  const c = Math.cos(elevation), s = Math.sin(elevation)
  const clear = Math.max(.4, 1 - 166 / h)
  const distance = Math.max((height * c + depth * s) / clear, width * h / w / .89, .04) / (2 * tan)
    + (height * s + depth * c) / 2
  const target = new Vector3(x, eye ? Math.min(1.62, height / 2) : height / 2, -depth / 2)
  if (eye) return { target, position: new Vector3(x, 1.62, Math.max(1, distance - depth / 2)) }
  return { target, position: target.clone().add(new Vector3(0, distance * s, distance * c)) }
}
