import { MathUtils, Vector3, type Box3 } from 'three'
import type { Shot } from './specs'

const fromZUp = ([x,y,z]:number[]) => new Vector3(x,z,-y)

export function frameShot(view: Shot, bounds: Box3, width: number, height: number, hero: boolean) {
  const eye = fromZUp(view.eye), target = fromZUp(view.at)
  const vertical = view.frame[1]/view.frame[0]
  const clear = hero ? Math.max(.52, 1-181/height) : 1
  const factor = Math.max(height/width, vertical/clear)
  const requested = 2 * Math.atan(18 * factor / view.lens)
  // A dolly backwards can cross an aisle, wall or slab. At an interior
  // viewpoint, keep the measured eye and crop the edges on tall screens.
  const interior = !hero && bounds.containsPoint(eye)
  const limit = MathUtils.degToRad(interior ? 94 : 65)
  if (!interior && requested > limit) {
    eye.sub(target).multiplyScalar(Math.tan(requested/2)/Math.tan(limit/2)).add(target)
  }
  // Leave enough orbit range for the authored view up into a canopy.
  const polar = Math.atan2(Math.hypot(eye.x-target.x, eye.z-target.z),eye.y-target.y)
  const maxPolarAngle = Math.max(Math.PI*.555, polar + .001)
  return { eye, target, fov: MathUtils.radToDeg(Math.min(requested,limit)), maxPolarAngle }
}
