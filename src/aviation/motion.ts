import { MathUtils, Quaternion, Vector3, type Group } from 'three'

// Blender writes user extras verbatim, but converts mesh and pivot
// coordinates from Z-up to Y-up during glTF export.
const fromBlender = ([x,y,z]: number[]) => new Vector3(x,z,-y)
const rotating = new Set(['fan', 'propeller', 'rotor'])
export type { Playback } from '../components/StudyCanvas'

export function linkMechanisms(joints: Group[]) {
  const links = joints.map(joint => {
    const { axis, motion, degrees, travel } = joint.userData
    return {
      joint, spinning: rotating.has(motion), angle: MathUtils.degToRad(degrees),
      axis: fromBlender(axis).normalize(), travel: travel && fromBlender(travel),
      rest: joint.quaternion.clone(), origin: joint.position.clone(),
    }
  })
  const rotation = new Quaternion()
  // Always evaluate against the rest state, including for a nested rotor.
  // Only use the calibrated [0,1] interval, with a smooth turnaround at each end.
  return (time: number) => {
    const stroke = .5 - .5*Math.cos(time*Math.PI/4)
    for (const { joint, spinning, angle, axis, travel, rest, origin } of links) {
      rotation.setFromAxisAngle(axis, angle * (spinning ? time : stroke))
      joint.quaternion.copy(rest).multiply(rotation)
      if (travel) joint.position.copy(origin).addScaledVector(travel, stroke)
    }
  }
}
