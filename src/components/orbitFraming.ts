import type { OrbitControls } from 'three-stdlib'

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
