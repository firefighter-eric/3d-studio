import { Aircraft } from '../aviation/Aircraft'
import { isAircraft } from '../aviation/specs'
import { Building } from '../architecture/Building'
import { isBuilding, study } from '../architecture/specs'
import { Suspense, useCallback, useImperativeHandle, useLayoutEffect, useMemo, useRef, useState, type Ref } from 'react'
import { Canvas, useFrame, useThree, type ThreeEvent } from '@react-three/fiber'
import { Line, OrbitControls } from '@react-three/drei'
import type { OrbitControls as Orbit } from 'three-stdlib'
import { Box3, Group, MathUtils, Mesh, PerspectiveCamera, Vector3 } from 'three'
import { libraryModelById } from '../data/model-library'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { exteriorNear, rememberOrbit } from '../components/orbitFraming'
import { ModelStage, type OnVRReady } from '../components/ModelStage'
import { CanvasBoundary, ContextLossGuard, RenderReady, StudioLights, type ViewActions } from '../components/StudioCanvas'
import { isSpacecraftId } from '../spacecraft/specs'
import { SpacecraftModel } from '../spacecraft/SpacecraftModel'
import { arrange, fieldOfView, framing, gridSheet, measure, niceStep, streetView, type Lineup, type Subject } from './layout'

// Read the GLB before the product viewer's fit-to-card transform. The
// spacecraft viewer already preserves metres and batches the repeated parts.
function MetricGLB({ url }: { url: string }) {
  const { clone } = useManagedGLTF(url, '/vendor/draco/')
  return <primitive object={clone} dispose={null} />
}
function SubjectModel({ id }: { id: Subject }) {
  if (id === 'person') return <MetricGLB url="/models/architecture/scale-figure.glb" />
  // Keep below-grade geometry even when it is hidden in the exterior shot.
  if (isAircraft(id)) return <Aircraft id={id} />
  if (isBuilding(id)) return <Building id={id} hidden={study(id).metricHide} />
  if (isSpacecraftId(id)) return <SpacecraftModel id={id} />
  return <MetricGLB url={libraryModelById[id].download!} />
}

const bounds = new Map<Subject, Box3>()
function Exhibits({ subjects, onLayout }: Pick<Props, 'subjects' | 'onLayout'>) {
  const row = useRef<Group>(null)
  useLayoutEffect(() => {
    const groups = row.current!.children
    const layout = arrange(subjects.map((subject, index) => {
      const group = groups[index]
      // Orient cars broadside before measuring the unplaced model.
      group.position.set(0, 0, 0)
      if (!bounds.has(subject)) bounds.set(subject, measure(group))
      return { subject, bounds: bounds.get(subject)! }
    }))
    for (const item of layout.items) groups[item.index].position.copy(item.shift)
    row.current!.updateMatrixWorld(true)
    onLayout(layout)
  }, [subjects, onLayout])
  return <group ref={row}>{subjects.map((id,i) =>
    <group key={i} rotation-y={id !== 'person' && libraryModelById[id].type === 'car' ? Math.PI/2 : 0}>
      <SubjectModel id={id} />
    </group>)}</group>
}

function Grid({ layout, step }: { layout: Lineup; step: number }) {
  const sheet = useMemo(() => gridSheet(layout), [layout])
  const uniforms = useMemo(() => ({ spacing: { value: step } }), [step])
  return <>
    <mesh rotation-x={-Math.PI/2}>
      <shapeGeometry args={[sheet]} />
      <shaderMaterial transparent depthWrite={false} uniforms={uniforms}
        vertexShader={`
          varying vec2 pos;
          void main(){
            pos = position.xy;
            gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.);
          }`}
        fragmentShader={`
          varying vec2 pos;
          uniform float spacing;
          float grid(vec2 p) {
            vec2 fw = max(fwidth(p),vec2(.00001));
            vec2 dist = abs(fract(p - .5) - .5) / fw;
            return max(0., 1.-min(dist.x,dist.y)) * (1. - smoothstep(.2,1.,max(fw.x,fw.y)));
          }
          void main(){
            vec2 p = pos / spacing;
            float lines = .23 * grid(p) + .095 * grid(p*5.);
            gl_FragColor = vec4(.12, .23, .26, lines);
            #include <colorspace_fragment>
          }`} />
    </mesh>
    {layout.items.map(({ width, depth, x, index, front = 0, floor = 0 }) =>
      <mesh key={index} position={[x, floor, front-depth/2]} rotation-x={-Math.PI/2} renderOrder={1} raycast={() => {}}>
        <planeGeometry args={[width * 1.48, depth * 1.53]} />
        <shaderMaterial depthWrite={false} transparent
          vertexShader="varying vec2 v;void main(){v=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}"
          fragmentShader="varying vec2 v;void main(){gl_FragColor=vec4(.06,.11,.14,.24*(1.-smoothstep(.05,1.,length(v))));}" />
      </mesh>)}
  </>
}

type Props = {
  subjects: Subject[]
  actions: Ref<ViewActions>
  focus: number
  eye: boolean
  autoRotate: boolean
  layout?: Lineup
  onLayout: (row: Lineup) => void
  onVRReady: OnVRReady
  step: number
  setStep: (value: number) => void
  points: Vector3[]
  mark?: (v: Vector3) => void
}

function Camera({ actions, focus, layout, eye, autoRotate, setStep }: Props & { layout: Lineup }) {
  const camera = useThree(state => state.camera) as PerspectiveCamera
  const { width, height } = useThree(state => state.size)
  const invalidate = useThree(state => state.invalidate)
  const orbit = useRef<Orbit>(null)
  const grid = useRef(0)
  const previous = useRef<{ layout: Lineup; focus: number; eye: boolean } | null>(null)
  const bounds = useMemo(() => {
    const box = new Box3()
    for (const { x, front = 0, floor = 0, width, height, depth } of layout.items) {
      box.expandByPoint(new Vector3(x-width/2, floor, front-depth))
      box.expandByPoint(new Vector3(x+width/2, floor+height, front))
    }
    return box
  }, [layout])
  const selected = layout.items.find(s => s.index === focus) ?? layout
  const extent = Math.max(layout.width, layout.height, layout.depth)
  useLayoutEffect(() => {
    const controls = orbit.current!
    const last = previous.current
    const restore = last?.layout === layout && last.focus === focus && last.eye === eye
      ? rememberOrbit(controls) : undefined
    previous.current = { layout, focus, eye }
    const shot = focus === -2 && layout.street ? streetView(layout.street) : framing(selected, width, height, eye)
    controls.target.copy(shot.target)
    camera.position.copy(shot.position)
    camera.far = Math.max(100, extent * 40)
    camera.updateProjectionMatrix()
    controls.update()
    controls.saveState()
    restore?.()
    invalidate()
  }, [camera, invalidate, selected, width, height, extent, eye, focus, layout])
  useFrame(({ gl }) => {
    if (gl.xr.isPresenting || !orbit.current) return
    const distance = camera.position.distanceTo(orbit.current.target)
    // Preserve the foreground grid when orbiting just above the floor.
    const near = Math.min(Math.max(2, camera.position.y * .55),
      exteriorNear(camera, bounds, MathUtils.clamp(distance * .002, .00005, 2)))
    if (near !== camera.near) {
      camera.near = near
      camera.updateProjectionMatrix()
    }
    const next = niceStep(distance * 2 * Math.tan(fieldOfView * Math.PI / 360) * 100 / height)
    if (next !== grid.current) {
      grid.current = next
      setStep(next)
    }
  })
  useImperativeHandle(actions, () => {
    function move(factor: number, angle: number) {
      const c = orbit.current!
      camera.position.sub(c.target).multiplyScalar(factor).applyAxisAngle(new Vector3(0,1,0), angle).add(c.target)
      c.update()
      invalidate()
    }
    return {
      reset() { orbit.current?.reset(); invalidate() },
      zoom(d) { move(d > 0 ? .72 : 1/.72, 0) },
      rotate(d) { move(1, d * .28) },
    }
  }, [camera, invalidate])
  return <OrbitControls ref={orbit} makeDefault enableDamping enablePan
    autoRotate={autoRotate} autoRotateSpeed={.68} minDistance={.009}
    maxDistance={Math.max(20, extent * 18)} minPolarAngle={.01} maxPolarAngle={Math.PI/2} />
}

function Mark({ point }: { point: Vector3 }) {
  const ref = useRef<Mesh>(null)
  useFrame(({ camera, size }) => ref.current?.scale.setScalar(camera.position.distanceTo(point) * 3.5 / size.height))
  return <mesh ref={ref} position={point} renderOrder={5} raycast={() => {}}>
    <sphereGeometry args={[1, 20, 12]} />
    <meshBasicMaterial color="#e95622" depthTest={false} transparent />
  </mesh>
}

export function MetricCanvas(props: Props) {
  const [ready, setReady] = useState(false)
  const { subjects, layout, mark, points, onVRReady, onLayout, focus } = props
  const walkStart = useCallback(() => {
    if (focus === -2 && layout?.street) {
      const { x,y,z } = streetView(layout.street).position
      return { x, y:y-1.62, z }
    }
    const item = layout?.items.find(item => item.index === focus)
    const { width, height } = item ?? layout ?? { width: 1, height: 1 }
    return { x: item?.x ?? 0, y: Math.max(0, item?.floor ?? 0), z: (item?.front ?? 0) + Math.max(1, width * .84, (height - 1.62) * 1.4) }
  }, [layout, focus])
  const click = mark && ((event: ThreeEvent<MouseEvent>) => {
    if (event.delta > 4) return
    event.stopPropagation()
    mark(event.point.clone())
  })
  return <CanvasBoundary><div className="canvas-shell" data-rendered={ready && !!layout}>
    <Canvas camera={{ fov: fieldOfView, position: [0, 2, 8] }} dpr={[1, 1.6]}
      gl={{ antialias: true, alpha: true }} frameloop={props.autoRotate ? 'always' : 'demand'}
      aria-label="真实比例三维对比">
      <ContextLossGuard onLost={() => setReady(false)} onRestored={() => setReady(true)} />
      <Suspense fallback={null}>
        <StudioLights fill="steel" />
        <ModelStage walkStart={walkStart} onVRReady={onVRReady}>
          <group onClick={click}>
            <Exhibits key={subjects.join(',')} subjects={subjects} onLayout={onLayout} />
            {layout && <Grid layout={layout} step={props.step} />}
          </group>
          {points.map((p, i) => <Mark key={i} point={p} />)}
          {points.length === 2 && <Line points={points} color="#e95622" lineWidth={2} depthTest={false} transparent renderOrder={4} />}
        </ModelStage>
        {layout && <><Camera {...props} layout={layout} /><RenderReady onReady={() => setReady(true)} /></>}
      </Suspense>
    </Canvas>
    {(!ready || !layout) && <div className="canvas-loading" role="status"><span />正在读取米制几何…</div>}
  </div></CanvasBoundary>
}
