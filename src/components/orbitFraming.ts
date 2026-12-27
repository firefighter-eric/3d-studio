import type { Box3, PerspectiveCamera } from 'three'
import type { OrbitControls } from 'three-stdlib'

// At several hundred metres a fixed near plane can round a metal skin and
// its backing plate to the same depth. Bound the gap to the closest possible
// visible surface using even the diagonal ray in a wide viewport.
export function exteriorNear(camera: PerspectiveCamera, bounds: Box3, fallback: number) {
  if (bounds.isEmpty()) return fallback
  const tangent = Math.tan(camera.getEffectiveFOV() * Math.PI / 360)
  const diagonal = Math.hypot(1, tangent, camera.aspect * tangent)
  return Math.max(fallback, .18 * bounds.distanceToPoint(camera.position) / diagonal)
}

// Reapply an inspected angle and pan after fitting a new viewport. Zoom is
// relative to the fit, so a portrait screen can still show a wide model.
export function rememberOrbit(orbit: OrbitControls | null) {
  if (!orbit) return
  const { position0, target0, target, object } = orbit
  const distance = position0.distanceTo(target0)
  if (!distance || (position0.equals(object.position) && target0.equals(target))) return
  const pan = target.clone().sub(target0)
  const offset = object.position.clone().sub(target).divideScalar(distance)
  return () => {
    const nextDistance = position0.distanceTo(target0)
    target.copy(target0).add(pan)
    object.position.copy(target).addScaledVector(offset, nextDistance)
    orbit.update()
  }
}
