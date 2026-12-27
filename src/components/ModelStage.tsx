import { useEffect, useRef, type ReactNode } from 'react'
import { useFrame, useThree } from '@react-three/fiber'
import { Group, PerspectiveCamera } from 'three'
import { presentAtScale, presentModel, type WalkStart } from './modelVR'

export interface VRViewer {
  enter: () => Promise<void>
  exit: () => void
}
export type OnVRReady = (viewer: VRViewer | null) => void

export function ModelStage({ children, onVRReady, walkStart }: { children: ReactNode; onVRReady?: OnVRReady; walkStart?: () => WalkStart }) {
  const model = useRef<Group>(null)
  const get = useThree(state => state.get)
  const exhibit = useRef<ReturnType<typeof presentModel> | null>(null)

  useFrame(({ gl }, dt, frame) => {
    if (!frame || !exhibit.current) return
    const space = gl.xr.getReferenceSpace()
    const pose = space && frame.getViewerPose(space)
    if (pose) exhibit.current.frame(pose.transform, dt, frame.session.inputSources)
  })

  useEffect(() => {
    if (!onVRReady || !window.isSecureContext || !navigator.xr) return
    const system = navigator.xr
    let disposed = false
    let active: XRSession | undefined
    const viewer: VRViewer = {
      exit() { void active?.end().catch(() => {}) },
      async enter() {
        const session = await system.requestSession('immersive-vr', walkStart ? { optionalFeatures: ['local-floor'] } : undefined)
        const floor = !!walkStart && await session.requestReferenceSpace('local-floor').then(() => true, () => false)
        if (disposed) {
          await session.end()
          return
        }
        active = session
        const { gl, scene, camera, controls, invalidate } = get()
        try {
          if (!model.current || !(camera instanceof PerspectiveCamera) || !controls ||
            !('enabled' in controls) || typeof controls.enabled !== 'boolean') throw new Error('Viewer unavailable')
          const ended = new Promise<void>(resolve => session.addEventListener('end', () => resolve(), { once: true }))
          const orbit = controls as { enabled: boolean }
          exhibit.current = walkStart ? presentAtScale(model.current, camera, orbit, walkStart(), floor)
            : presentModel(model.current, scene, camera, orbit)
          session.addEventListener('select', exhibit.current.recenter)
          // Fiber switches to its XR animation loop on Three's sessionstart.
          gl.xr.setReferenceSpaceType(floor ? 'local-floor' : 'local')
          await gl.xr.setSession(session)
          await ended
        } catch (error) {
          await session.end().catch(() => {})
          throw error
        } finally {
          if (exhibit.current) {
            session.removeEventListener('select', exhibit.current.recenter)
            exhibit.current.restore()
            exhibit.current = null
          }
          active = undefined
          invalidate()
        }
      },
    }

    const check = async () => {
      const supported = await system.isSessionSupported('immersive-vr').catch(() => false)
      if (!disposed) onVRReady(supported ? viewer : null)
    }
    void check()
    system.addEventListener('devicechange', check)
    return () => {
      disposed = true
      system.removeEventListener('devicechange', check)
      viewer.exit()
      onVRReady(null)
    }
  }, [get, onVRReady, walkStart])

  return <group ref={model}>{children}</group>
}
