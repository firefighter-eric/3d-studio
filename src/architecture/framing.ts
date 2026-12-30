import { MathUtils, Vector3, type Box3 } from 'three'
import type { Shot } from './specs'

const fromZUp = ([x,y,z]:number[]) => new Vector3(x,z,-y)

export function frameShot(view: Shot, bounds: Box3, width: number, height: number, hero: boolean, reserveControls = hero) {
  const eye = fromZUp(view.eye), target = fromZUp(view.at)
  const vertical = view.frame[1]/view.frame[0]
  // On a touch display the shot picker can occupy the top 120 px.
  // Portrait compositions use the full vertical frame for the spire.
  const reserved = vertical >= 1 ? 236 : 196
  const clear = reserveControls ? Math.max(.40, 1-reserved/height) : 1
  const factor = Math.max(height/width, vertical/clear)
  const requested = 2 * Math.atan(18 * factor / view.lens)
  // Moving backwards along an upward sightline can put the camera
  // underground even outside the site boundary. Keep these viewpoints
  // and interior shots fixed, cropping the edges on tall screens.
  const fixed = !hero && (eye.y < target.y || bounds.containsPoint(eye))
  const limit = MathUtils.degToRad(fixed ? 94 : 65)
  if (!fixed && requested > limit) {
    eye.sub(target).multiplyScalar(Math.tan(requested/2)/Math.tan(limit/2)).add(target)
  }
  // Leave enough orbit range for the authored view up into a canopy.
  const polar = Math.atan2(Math.hypot(eye.x-target.x, eye.z-target.z),eye.y-target.y)
  const maxPolarAngle = Math.max(Math.PI*.555, polar + .001)
  return { eye, target, fov: MathUtils.radToDeg(Math.min(requested,limit)), maxPolarAngle }
}
