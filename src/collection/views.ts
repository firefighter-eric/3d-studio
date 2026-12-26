import { MathUtils, PerspectiveCamera, Vector3 } from 'three'
import { assembly, type LensId } from './optics'
import { findProduct, type ProductId } from './products'

export const productViews = {
  hero: '前侧', front: '正面', side: '正侧', rear: '后侧', back: '正后',
} as const
export type ProductView = keyof typeof productViews

// Targets in the delivered GLB's metre frame, Y up. Full-tree views
// reserve room for the two rows of controls and for the orbit toolbar.
export const firViews = {
  hero: '全貌', back: '背面', topper: '树顶星', needles: '针叶', cones: '松果', bauble: '彩球', bow: '蝴蝶结', base: '底座',
} as const
export type ExhibitView = ProductView | keyof typeof firViews
export type FirView = keyof typeof firViews

interface FirDetail {
  target: [number, number, number]
  az: number
  el: number
  height: number
  width: number
}
export const firDetails: Record<Exclude<FirView, 'hero' | 'back'>, FirDetail> = {
  topper: {target: [-.01,4.741,.05], az: 5, el: 4, height: .74, width: .637},
  needles: {target: [.181,4.212,.205], az: -21, el: 6, height: .142, width: .167},
  cones: {target: [-.188,2.383,.805], az: -11, el: 6, height: .36, width: .305},
  bauble: {target: [.003,1.09,1.186], az: 6, el: 6, height: .369, width: .332},
  bow: {target: [.397,1.626,1.003], az: 17, el: 5, height: .513, width: .54},
  base: {target: [0,.312,.34], az: -7, el: 3, height: 1.01, width: 1.536},
}

export function frameFir(camera: PerspectiveCamera, view: ExhibitView, width: number, height: number) {
  const detail = Object.hasOwn(firDetails, view) ? firDetails[view as keyof typeof firDetails] : undefined
  const frame: FirDetail = detail ?? {
    target: [0,2.45,0], az: view === 'back' ? 176 : 7, el: 3.2, height: 5.43, width: 3.39,
  }
  const scale = 1.4
  const target = new Vector3(...frame.target).sub(new Vector3(0, 2.5, 0)).multiplyScalar(scale)
  const usable = Math.max(.39, 1 - (detail ? 172 : width < 550 ? 224 : 206) / height)
  const span = Math.max(frame.height / usable, frame.width * height / width)
  camera.fov = detail ? 24 : 19
  const distance = scale * span / (2 * Math.tan(MathUtils.degToRad(camera.fov / 2)))
  const normal = new Vector3().setFromSphericalCoords(distance, MathUtils.degToRad(90 - frame.el), MathUtils.degToRad(frame.az))
  // On a phone the two top toolbars take more height than the orbit bar.
  target.y += scale * span * (width < 550 ? 15 : 4) / height
  camera.position.copy(target).add(normal)
  camera.updateProjectionMatrix()
  return target
}

// Aim near the midpoint of the standing pose, so the feet stay in
// proportion to the head. Share the hero angle with the thumbnail.
export const standingHero = [-34, 5] as const
export function standingProduct(id: ProductId) {
  const { type, boundsMm: [w, h, d] } = findProduct(id)
  return (type === 'robot' || type === 'nature') && h > Math.max(w, d)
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
