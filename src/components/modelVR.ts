import { Box3, Color, Euler, Group, MathUtils, Mesh, PerspectiveCamera, Quaternion, Scene, Vector3, type QuaternionLike, type Vector3Like } from 'three'

type HeadPose = { position: Vector3Like; orientation: QuaternionLike }
type Controller = { gamepad?: { axes: readonly number[] } }
const up = new Vector3(0, 1, 0)

export type WalkStart = { x: number; z: number; y?: number }

// In local-floor space one unit is already one metre. Position the line of
// exhibits relative to the viewer once and let physical head motion do the rest.
export function presentAtScale(model: Group, camera: PerspectiveCamera, controls: { enabled: boolean },
  start: WalkStart, floor: boolean) {
  const original = camera.clone()
  const enabled = controls.enabled
  controls.enabled = false
  camera.near = .012
  camera.far = Math.max(1000, start.z * 10, camera.far)
  camera.updateProjectionMatrix()
  const direction = new Vector3(), anchor = new Vector3()
  let centered = false
  return {
    recenter() { centered = false },
    frame(head: HeadPose, seconds: number, inputs: Iterable<Controller>) {
      const heading = new Euler().setFromQuaternion(new Quaternion().copy(head.orientation), 'YXZ').y
      if (!centered) {
        const { x, y, z } = head.position
        model.quaternion.setFromAxisAngle(up, heading)
        anchor.set(x, floor ? 0 : y - 1.62, z)
        model.position.set(-start.x, -(start.y ?? 0), -start.z).applyQuaternion(model.quaternion).add(anchor)
        centered = true
      }
      for (const input of inputs) {
        const axes = input.gamepad?.axes
        if (!axes) continue
        const x = axes[2] ?? axes[0] ?? 0, z = axes[3] ?? axes[1] ?? 0
        if (Math.hypot(x, z) < .18) continue
        direction.set(x, 0, z).applyAxisAngle(up, heading)
        model.position.addScaledVector(direction, -1.65 * MathUtils.clamp(seconds, 0, .05))
        break
      }
    },
    restore() {
      model.position.set(0, 0, 0)
      model.quaternion.identity()
      camera.copy(original)
      controls.enabled = enabled
    },
  }
}

// The group is a dedicated, identity-transform wrapper around the exhibit.
// Keep the user's viewing angle but fit even a rocket or a tiny lens into
// the same comfortable space. The exhibit stays put when the viewer moves.
export function presentModel(model: Group, scene: Scene, camera: PerspectiveCamera, controls: { enabled: boolean }) {
  const bounds = new Box3().setFromObject(model)
  const size = bounds.getSize(new Vector3())
  const extent = Math.max(size.x, size.y, size.z)
  if (!(extent > 0 && Number.isFinite(extent))) throw new Error('Missing exhibit bounds')
  const center = bounds.getCenter(new Vector3())
  const initialAngle = camera.quaternion.clone().invert()
  const original = camera.clone()
  const background = scene.background
  const enabled = controls.enabled
  const helpers: Mesh[] = []
  for (const other of scene.children) {
    if (other !== model) other.traverseVisible(part => {
      if (part instanceof Mesh) helpers.push(part)
    })
  }
  for (const item of helpers) item.visible = false
  controls.enabled = false
  scene.background = new Color('#e6e9ef')
  camera.near = .025
  camera.clearViewOffset()

  const anchor = new Vector3()
  const yaw = new Quaternion()
  let centered = false
  let angle = 0
  let zoom = 1

  return {
    recenter() { centered = false },
    frame(head: HeadPose, seconds: number, inputs: Iterable<Controller>) {
      if (!centered) {
        const { x, y, z, w } = head.orientation
        const heading = new Euler().setFromQuaternion(new Quaternion(x, y, z, w), 'YXZ').y
        yaw.setFromAxisAngle(up, heading)
        anchor.set(0, -.08, -1.55).applyQuaternion(yaw).add(head.position)
        centered = true
        angle = 0
        zoom = 1
      }
      const dt = MathUtils.clamp(seconds, 0, .05)
      for (const { gamepad } of inputs) {
        if (!gamepad) continue
        const axes = gamepad.axes
        const horizontal = axes[2] ?? axes[0] ?? 0
        const vertical = axes[3] ?? axes[1] ?? 0
        if (Math.abs(horizontal) > .15) angle += horizontal * dt * 1.6
        if (Math.abs(vertical) > .15) zoom = MathUtils.clamp(zoom * Math.exp(-vertical * dt), .35, 1.65)
      }
      const scale = 1.12 * zoom / extent
      model.scale.setScalar(scale)
      model.quaternion.setFromAxisAngle(up, angle).premultiply(yaw).multiply(initialAngle)
      model.position.copy(center).applyQuaternion(model.quaternion).multiplyScalar(-scale).add(anchor)
    },
    restore() {
      model.position.set(0, 0, 0)
      model.quaternion.identity()
      model.scale.setScalar(1)
      for (const item of helpers) item.visible = true
      scene.background = background
      camera.copy(original)
      controls.enabled = enabled
    },
  }
}
