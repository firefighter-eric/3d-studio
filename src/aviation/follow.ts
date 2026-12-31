import { Vector3, type Group, type Object3D } from 'three'
import type { OrbitControls } from 'three-stdlib'

type Orbit = Pick<OrbitControls, 'target0' | 'position0' | 'target' | 'object' | 'enabled'>

// batchStudy keeps fixed spacers between moving joints. Before the render
// pass, update just this chain so a spacer inherits its parent's latest pose.
function updateMount(node: Object3D) {
  if (node.parent) updateMount(node.parent)
  node.updateWorldMatrix(false, false, true)
}

// Capture each joint in the rest pose. A new close-up can be selected
// halfway through a move, including while the animation is paused.
export function followJoints(joints: Group[]) {
  const mounts = new Map(joints.map(joint => {
    updateMount(joint)
    return [joint.userData.part as string, { joint, inverse: joint.matrixWorld.clone().invert() }]
  }))
  const shift = new Vector3()
  return (orbit: Orbit, part: string, [x,y,z]: number[]) => {
    const mount = mounts.get(part)
    if (!orbit.enabled || !mount) return
    const { joint, inverse } = mount
    updateMount(joint)
    // Track a moving point while keeping the horizon level. Shift
    // the home view too so orbit, zoom, resize and reset stay relative to it.
    shift.set(x,z,-y).applyMatrix4(inverse).applyMatrix4(joint.matrixWorld).sub(orbit.target0)
    orbit.position0.add(shift)
    orbit.target0.add(shift)
    orbit.object.position.add(shift)
    orbit.target.add(shift)
  }
}
