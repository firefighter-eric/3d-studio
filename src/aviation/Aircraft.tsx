import { useEffect, useLayoutEffect, useMemo, useRef } from 'react'
import { useFrame, useThree } from '@react-three/fiber'
import type { Box3 } from 'three'
import { batchStudy } from '../components/batchStudy'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { aircraftPath, type AircraftId } from './specs'
import { linkMechanisms, type Playback } from './motion'

type Props = { id: AircraftId; bounds?: Box3; playback?: Playback }
export function Aircraft({ id, bounds, playback = 'rest' }: Props) {
  const { scene } = useManagedGLTF(aircraftPath(id) + '.glb', false, { clone:false })
  const model = useMemo(() => batchStudy(scene, !!bounds), [scene,bounds])
  const pose = useMemo(() => linkMechanisms(model.joints), [model])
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
  useFrame((_, dt) => {
    if (playback !== 'play') return
    elapsed.current += Math.min(dt, .08)
    pose(elapsed.current)
  })
  useEffect(() => model.dispose, [model])
  return <primitive object={model.root} dispose={null} />
}
