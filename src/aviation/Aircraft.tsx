import { useEffect, useLayoutEffect, useMemo, useRef } from 'react'
import { useFrame, useThree } from '@react-three/fiber'
import type { Box3 } from 'three'
import type { OrbitControls } from 'three-stdlib'
import { followJoints } from './follow'
import { batchStudy } from '../components/batchStudy'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { aircraftPath, airframe, type AircraftId } from './specs'
import { linkMechanisms, type Playback } from './motion'

type Props = { id: AircraftId; bounds?: Box3; playback?: Playback; shot?: string }
export function Aircraft({ id, bounds, playback = 'rest', shot }: Props) {
  const { scene } = useManagedGLTF(aircraftPath(id) + '.glb', false, { clone:false })
  const { shots, follow } = airframe(id)
  const { model, pose, track } = useMemo(() => {
    const model = batchStudy(scene, !!bounds)
    const pose = linkMechanisms(model.joints)
    const track = bounds && follow ? followJoints(model.joints) : undefined
    return { model, pose, track }
  }, [scene, bounds, follow])
  const invalidate = useThree(s => s.invalidate)
  const elapsed = useRef(0)
  useLayoutEffect(() => {
    elapsed.current = 0
    bounds?.setFromObject(model.root)
  }, [bounds, model])
  useLayoutEffect(() => {
    if (playback === 'rest') {
      elapsed.current = 0
      pose(0)
    }
    invalidate()
  }, [pose, playback, invalidate])
  useFrame(({ gl, controls }, dt) => {
    if (playback === 'play') {
      elapsed.current += Math.min(dt, .08)
      pose(elapsed.current)
    }
    // A view can change while paused. XR uses the headset's pose.
    if (track && shot && follow?.[shot] && controls && !gl.xr.isPresenting) {
      track(controls as OrbitControls, follow[shot], shots[shot].at)
    }
  })
  useEffect(() => model.dispose, [model])
  return <primitive object={model.root} dispose={null} />
}
