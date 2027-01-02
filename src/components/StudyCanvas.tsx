import { Suspense, useEffect, useImperativeHandle, useLayoutEffect, useMemo, useRef, useState, type ReactNode, type Ref } from 'react'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { OrbitControls } from '@react-three/drei'
import type { OrbitControls as Orbit } from 'three-stdlib'
import { Box3, DataTexture, EquirectangularReflectionMapping, FloatType, MathUtils, PCFShadowMap, PerspectiveCamera,
  RGBAFormat, Vector3, type DirectionalLight } from 'three'
import { CanvasBoundary, ContextLossGuard, RenderReady, type ViewActions } from './StudioCanvas'
import { exteriorNear, rememberOrbit } from './orbitFraming'
import { ModelStage, type OnVRReady } from './ModelStage'
import { frameShot } from '../architecture/framing'
import type { Shot } from '../architecture/specs'
import '../architecture/building.css'

const fromZUp = ([x,y,z]:number[]) => new Vector3(x,z,-y)
const up = new Vector3(0,1,0)

function cityReflection(t:number, v:number) {
  if (v < -.09) return
  const x = t*31/(Math.PI*2), n = Math.floor(x), u = x-n
  const height = .08 + .32 * Math.sin(1.526*n+.17)**4
  if (u > .88 || v > height) return
  const open = Math.cos(560*v) > -.32 && Math.sin(42*u) < .8
  const k = (.29 + .17 * Math.cos(n*7.643)) * (u<.46 ? .64 : 1) * (open ? .52 : 1.26)
  return [k,k*1.12,k*1.29]
}

function daylight(city = false) {
  // Original linear HDR panorama for reflections in glass and polished metal.
  const w = city ? 1024 : 512, h = w/2, a = new Float32Array(w*h*4)
  for (let j=0;j<h;j++) for (let i=0;i<w;i++) {
    const t = i*Math.PI*2/w, v = j*2/h-1
    const skyline = .02*Math.sin(21*t)+.037*Math.cos(8*t)+.008*Math.cos(103*t)
    const mist = .21*Math.max(0,Math.sin(21*t+41*v)*Math.cos(48*v-9*t)+.18)*Math.exp(-12*(v-.27)**2)
    const k = MathUtils.clamp(v*1.8,0,1)
    const rgb = (city && cityReflection(t,v)) || (v < -.09 ? [.23,.216,.202] : v < skyline ? [.089,.123,.12]
      : [1.59-1.31*k+mist,1.83-1.33*k+mist,2.12-1.09*k+mist])
    a.set([...rgb,1], (j*w+i)*4)
  }
  const tex = new DataTexture(a,w,h,RGBAFormat,FloatType)
  tex.mapping = EquirectangularReflectionMapping
  tex.needsUpdate = true
  return tex
}

export type Playback = 'rest' | 'play' | 'pause'

type Lighting = {
  city?: boolean; sun?: number[]; sunEnergy?: number
  reflections?: () => DataTexture
  floor: number | null; height: number; span: number; view: Shot; playback: Playback
}
function Pavilion({ city, reflections, sun, sunEnergy, height, span, floor, view, playback }: Lighting) {
  const texture = useMemo(() => reflections?.() ?? daylight(city), [city, reflections])
  const light = useRef<DirectionalLight>(null)
  const { scene, invalidate } = useThree()
  const p = fromZUp(sun ?? [-.73,-.61,.94]).normalize().multiplyScalar(span*2)
  const center = useMemo(() => new Vector3(0,height*.43,0),[height])
  useLayoutEffect(() => {
    const sun = light.current!
    sun.target.position.copy(center)
    sun.target.updateMatrixWorld()
    sun.shadow.autoUpdate = false
    scene.environment = texture
    scene.environmentIntensity = .87
    invalidate()
    return () => { scene.environment = null }
  }, [scene, texture, invalidate, center])
  // A cutaway changes the shadow casters. A paused joint can also be
  // reset without resuming playback. Redraw for both state transitions.
  useLayoutEffect(() => {
    light.current!.shadow.needsUpdate = true
    invalidate()
  }, [view, playback, invalidate])
  useEffect(() => () => texture.dispose(), [texture])
  const r = span * .79
  // Keep moving shadows legible without repainting a 2k shadow map on
  // every frame of a high-refresh display. Refresh once more on pause.
  const untilRefresh = useRef(0)
  useFrame((_,dt) => {
    if (playback !== 'play') return
    untilRefresh.current -= dt
    if (untilRefresh.current <= 0) {
      light.current!.shadow.needsUpdate = true
      untilRefresh.current = 1/15
    }
  })
  return <>
    <hemisphereLight args={['#e0ebff','#5f5952',.31]}/>
    <directionalLight ref={light} position={p.add(center)} color="#fff1dc" intensity={sunEnergy ?? 4.64}
      castShadow shadow-mapSize={[2048,2048]} shadow-normalBias={span*.00036} shadow-bias={-.00012}
      shadow-camera-left={-r} shadow-camera-right={r} shadow-camera-top={r} shadow-camera-bottom={-r}
      shadow-camera-near={span*.1} shadow-camera-far={span*4} />
    <mesh visible={floor != null} position-y={(floor ?? 0) - span*.00018} rotation-x={-Math.PI/2} receiveShadow>
      <planeGeometry args={[span*8,span*8]}/>
      <shadowMaterial transparent opacity={.145} color="#254059" depthWrite={false}/>
    </mesh>
  </>
}

function Framing({ view, span, rotate, actions, hero, bounds, underside }: { underside:boolean; view: Shot; bounds: Box3; span: number; rotate: boolean; actions: Ref<ViewActions>; hero:boolean }) {
  const camera = useThree(s => s.camera) as PerspectiveCamera
  const { width,height } = useThree(s => s.size)
  const invalidate = useThree(s => s.invalidate)
  const ref = useRef<Orbit>(null)
  const previous = useRef<Shot | null>(null)
  useLayoutEffect(() => {
    const controls = ref.current!
    const restore = previous.current === view ? rememberOrbit(controls) : undefined
    previous.current = view
    const { eye, target, fov, maxPolarAngle } = frameShot(view,bounds,width,height,hero,hero || underside)
    controls.maxPolarAngle = underside ? Math.PI : maxPolarAngle
    camera.up.copy(up)
    if (view.roll) camera.up.applyAxisAngle(eye.clone().sub(target).normalize(),MathUtils.degToRad(view.roll))
    camera.fov = fov
    camera.position.copy(eye)
    camera.far = span*32
    camera.updateProjectionMatrix()
    controls.target.copy(target)
    controls.update()
    controls.saveState()
    restore?.()
    invalidate()
  },[camera,invalidate,view,span,width,height,hero,bounds,underside])
  useFrame(({gl}) => {
    if (!ref.current || gl.xr.isPresenting) return
    const distance = camera.position.distanceTo(ref.current.target)
    const near = exteriorNear(camera, bounds, MathUtils.clamp(distance*.002,.003,span*.0025))
    if (near !== camera.near) { camera.near = near; camera.updateProjectionMatrix() }
  })
  useImperativeHandle(actions, () => {
    const move = (factor:number, angle:number) => {
      const c = ref.current!
      camera.position.sub(c.target).multiplyScalar(factor).applyAxisAngle(up,angle).add(c.target)
      c.update()
      invalidate()
    }
    return {
      reset(){ ref.current?.reset(); invalidate() },
      zoom(d){ move(d > 0 ? .76 : 1/.76,0) },
      rotate(d){ move(1,d*.23) },
    }
  },[camera,invalidate])
  return <OrbitControls makeDefault ref={ref} enableDamping enablePan autoRotate={rotate} autoRotateSpeed={.68}
    minDistance={.17} maxDistance={span*15} />
}

// For local visual reviews, report the frame rate during continuous orbit.
function Performance({ report }: { report:(text:string)=>void }) {
  const stats = useRef({ time:0, frames:0 })
  useFrame(({gl},dt) => {
    const row = stats.current
    if (dt>.25) { row.time=0; row.frames=0; return }
    row.time += dt
    if (++row.frames>4 && row.time>=1) {
      report(Math.round(row.frames/row.time)+' fps · '+gl.info.render.calls+' draws')
      row.time=0
      row.frames=0
    }
  })
  return null
}

export type StudyControls = {
  shot: string; rotate: boolean; actions: Ref<ViewActions>; onVRReady: OnVRReady
}
type Props = StudyControls & {
  id: string; path: string; label: string; asset: { size: number[]; bytes: number }
  spec: { shots: Record<string, Shot>; sun?: number[]; sunEnergy?: number; city?: boolean }
  floor?: number | null; underside?: boolean; playback?: Playback
  reflections?: () => DataTexture
  children: (bounds: Box3, view: Shot) => ReactNode
}
export function StudyCanvas({ id, shot, rotate, actions, onVRReady, path, label, asset, spec, reflections,
  floor = 0, playback = 'rest', underside = false, children }: Props) {
  const playing = playback === 'play'
  const [ready,setReady] = useState(false)
  const [rate,setRate] = useState('')
  const stats = import.meta.env.DEV && new URLSearchParams(location.search).has('stats')
  const bounds = useMemo(() => new Box3(), [])
  const span = Math.max(...asset.size)
  const view = spec.shots[shot] ?? spec.shots.hero
  return <CanvasBoundary><div className="canvas-shell building-stage" data-model={id} data-view={shot} data-playing={playing} data-rendered={ready}>
    <Canvas camera={{ position:[0,span,span*2], fov:38, far:span*32 }} shadows={{ type:PCFShadowMap }}
      dpr={[1,1.65]} frameloop={rotate || playing ? 'always':'demand'} gl={{ antialias:true, alpha:true }}
      aria-label={label}>
      <ContextLossGuard onLost={() => setReady(false)} onRestored={() => setReady(true)} />
      <Suspense fallback={null}>
        <Pavilion span={span} view={view} city={spec.city} sun={spec.sun} sunEnergy={spec.sunEnergy} reflections={reflections}
          height={asset.size[1]} floor={floor} playback={playback} />
        <ModelStage onVRReady={onVRReady}>{children(bounds,view)}</ModelStage>
        <Framing underside={underside} bounds={bounds} view={view} span={span} rotate={rotate} actions={actions} hero={shot==='hero'}/>
        {stats && (rotate || playing) && <Performance report={setRate} />}
        <RenderReady onReady={() => setReady(true)} />
      </Suspense>
    </Canvas>
    {stats && (rotate || playing) && <output style={{position:'absolute',top:114,left:20,background:'#fff',color:'#222',padding:6}}>{rate || '计时中…'}</output>}
    {!ready && <div className="building-preview" role="status">
      <img src={path + '.webp'} alt="" fetchPriority="high" decoding="async" />
      <div>正在加载三维模型 · {(asset.bytes / 1048576).toFixed(2)} MiB</div>
    </div>}
  </div></CanvasBoundary>
}
