import { MathUtils, PerspectiveCamera, Vector3 } from 'three'
import { teslaProduct } from './products'

// Camera fit to the Chinese RWD configurator. Distances in mm and focal
// lengths/principal-point offsets in pixels of the 1920 x 1080 reference.
export const highlandViews = {
  front: { label: '前侧', yaw: 49.51, pitch: 2.65, distance: 8390, lens: 1943, dx: 55, dy: -31 },
  side: { label: '正侧', yaw: 89.85, pitch: 1.45, distance: 7674, lens: 1679, dx: 0, dy: -33 },
  rear: { label: '后侧', yaw: 135.30, pitch: 1.50, distance: 9504, lens: 2207, dx: -56, dy: -22 },
  // Straight-on inspection view, independent of the configurator images.
  back: { label: '正后', yaw: 180, pitch: 2.1, distance: 9900, lens: 2020, dx: 0, dy: -20 },
  wheel: { label: '前轮', yaw: 119, pitch: 0, distance: 2440, lens: 2075, dx: 77, dy: 28 },
} as const
export type HighlandView = keyof typeof highlandViews

export function frameHighland(camera: PerspectiveCamera, view: HighlandView, aspect: number) {
  const car = teslaProduct('tesla-model-3')
  const scale = 7 / car.length
  const { yaw, pitch, distance, lens, dx, dy } = highlandViews[view]
  const wheel = view === 'wheel'
  const target = wheel ? new Vector3(900, 334.35 - car.height / 2, car.length / 2 - car.front) : new Vector3(0, 720 - car.height / 2, 0)
  target.multiplyScalar(scale)
  const height = wheel ? Math.max(1320, 1000 / aspect)
    : view === 'back' ? Math.max(628, 700 / aspect) : Math.max(803, 1330 / aspect)
  const width = height * aspect
  camera.fov = MathUtils.radToDeg(2 * Math.atan(height / (2 * lens)))
  camera.setViewOffset(width, height, -dx, -dy, width, height)
  camera.position.setFromSphericalCoords(distance * scale, MathUtils.degToRad(90 - pitch), MathUtils.degToRad(yaw)).add(target)
  return target
}
