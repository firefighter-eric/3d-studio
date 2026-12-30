import { MathUtils, Quaternion, Vector3, type Group } from 'three'

// Blender writes user extras verbatim, but converts mesh and pivot
// coordinates from Z-up to Y-up during glTF export.
const fromBlender = ([x,y,z]: number[]) => new Vector3(x,z,-y)
const rotating = new Set(['fan', 'propeller', 'rotor'])
export type { Playback } from '../components/StudyCanvas'

// Optional pairs give the common stroke and local travel, in order.
// Repeated travel holds a part still while another part is moving.
function fraction(stroke: number, sequence?: readonly number[]) {
  if (!sequence) return stroke
  for (let i = 2; i < sequence.length; i += 2) {
    if (stroke <= sequence[i]) {
      const t = MathUtils.smoothstep(stroke, sequence[i-2], sequence[i])
      return MathUtils.lerp(sequence[i-1], sequence[i+1], t)
    }
  }
  return sequence[sequence.length-1]
}

export function linkMechanisms(joints: Group[]) {
  const links = joints.map(joint => {
    const { axis, motion, degrees, travel, sequence } = joint.userData
    return {
      joint, sequence, spinning: rotating.has(motion), angle: MathUtils.degToRad(degrees),
      axis: fromBlender(axis).normalize(), travel: travel && fromBlender(travel),
      rest: joint.quaternion.clone(), origin: joint.position.clone(),
    }
  })
  const rotation = new Quaternion()
  // Always evaluate against the rest state, including for a nested rotor.
  // Only use the calibrated [0,1] interval, with a smooth turnaround at each end.
  return (time: number) => {
    const stroke = .5 - .5*Math.cos(time*Math.PI/4)
    for (const { joint, spinning, angle, axis, travel, rest, origin, sequence } of links) {
      const position = fraction(stroke, sequence)
      rotation.setFromAxisAngle(axis, angle * (spinning ? time : position))
      joint.quaternion.copy(rest).multiply(rotation)
      if (travel) joint.position.copy(origin).addScaledVector(travel, position)
    }
  }
}
