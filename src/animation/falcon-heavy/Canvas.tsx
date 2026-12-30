import { Suspense, useEffect, useMemo, useRef } from 'react'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { useGLTF } from '@react-three/drei'
import * as THREE from 'three'
import { CanvasBoundary } from '../../components/StudioCanvas'
import { createRecoveryWorld } from './world'
import type { CameraMode, FlightPlayer } from './mission'

type Props = { player: FlightPlayer; mode: CameraMode; onReady: () => void; onTick: () => void }

function Flight({ player, mode, onReady, onTick }: Props) {
  const { scene: source } = useGLTF('/models/falcon-heavy.glb')
  const world = useMemo(() => createRecoveryWorld(source), [source])
  const frames = useRef(0), tick = useRef(0), previousTime = useRef(-1)
  const { camera, size, invalidate } = useThree()
  useEffect(() => world.dispose, [world])
  useEffect(() => { invalidate() }, [player.time, mode, invalidate])
  useFrame((_, dt) => {
    const sample = player.step(dt)
    world.update(sample, camera as THREE.PerspectiveCamera, mode, size.width / size.height)
    if (frames.current < 3) { frames.current++; if (frames.current === 3) onReady(); else invalidate() }
    tick.current += dt
    if (previousTime.current !== player.time && tick.current >= .075) { previousTime.current = player.time; tick.current = 0; onTick() }
  })
  return <primitive object={world.root} dispose={null} />
}

export function FalconHeavyCanvas(props: Props) {
  return <CanvasBoundary><Canvas aria-label="猎鹰重型双助推器回收三维动画" frameloop={props.player.playing ? 'always' : 'demand'} dpr={[1, 1.5]} shadows="percentage" camera={{ position: [0,100,500], near: .5, far: 40000, fov: 30 }} gl={{ antialias: true, toneMapping: THREE.ACESFilmicToneMapping, toneMappingExposure: 1.0 }}>
    <fog attach="fog" args={['#a7bdc2', 1800, 9000]} />
    <Suspense fallback={null}><Flight {...props} /></Suspense>
  </Canvas></CanvasBoundary>
}
