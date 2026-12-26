import { MathUtils, PerspectiveCamera, Vector3 } from 'three'
import { assembly, type LensId } from './optics'
import { findProduct, type ProductId } from './products'

export const productViews = {
  hero: '前侧', front: '正面', side: '正侧', rear: '后侧', back: '正后',
} as const
export type ProductView = keyof typeof productViews

// Aim near the midpoint of the standing pose, so the feet stay in
// proportion to the head. Share the hero angle with the thumbnail.
export const standingHero = [-34, 5] as const
export function standingProduct(id: ProductId) {
  const { type, boundsMm: [w, h, d] } = findProduct(id)
  return type === 'robot' && h > Math.max(w, d)
}

// Fit the perspective projection of the display envelope in the free area
// between the view selector and toolbar, even on narrow portrait screens.
export function frameProduct(camera: PerspectiveCamera, id: ProductId, view: ProductView, aspect: number, lens?: LensId) {
  const item = findProduct(id)
  const car = item.type === 'car'
  // Look beneath the open Quest strap to keep the optics and lower
  // controls in view. The straight-on presets remain inspection views.
  const quest = id === 'meta-quest-3'
  const upright = standingProduct(id)
  const [yaw, pitch] = {
    hero: upright ? standingHero : quest ? [-31, -16] : item.type === 'glasses' ? [27, 8] : car ? [49, 11] : [32, 16], front: [0, car ? 2.6 : 0], side: [90, car ? 1.75 : 0],
    rear: upright ? [149, 5] : quest ? [146, -26] : car ? [149, 6] : [146, 14], back: [180, car ? 4.9 : 0],
  }[view]
  const toward = new Vector3().setFromSphericalCoords(1, MathUtils.degToRad(90 - pitch), MathUtils.degToRad(yaw))
  const right = new Vector3().crossVectors(camera.up, toward).normalize()
  const up = new Vector3().crossVectors(toward, right)
  const scale = 3.5 / Math.max(...item.boundsMm)
  const bounds = assembly(id, lens)?.boundsMm ?? item.boundsMm
  const [w, h, d] = bounds.map(mm => mm * scale)
  camera.fov = upright ? 18 : car ? (view === 'front' || view === 'back' ? 10 : 16) : 26
  const half = Math.tan(MathUtils.degToRad(camera.fov / 2))
  const verticalFit = upright ? .641 : .695
  let distance = 0
  for (const x of [-w, w]) for (const y of [-h, h]) for (const z of [-d, d]) {
    const p = new Vector3(x, y, z)
    distance = Math.max(distance, p.dot(toward) + Math.max(
      Math.abs(p.dot(right)) / (.895 * aspect), Math.abs(p.dot(up)) / verticalFit,
    ) / half)
  }
  camera.position.copy(toward).multiplyScalar(distance)
  camera.updateProjectionMatrix()
}
