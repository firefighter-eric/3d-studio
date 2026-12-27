import { Component, Fragment, Suspense, forwardRef, useEffect, useImperativeHandle, useLayoutEffect, useRef, useState } from 'react'
import type { ReactNode } from 'react'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { Environment, Lightformer, OrbitControls } from '@react-three/drei'
import type { OrbitControls as OrbitControlsImpl } from 'three-stdlib'
import * as THREE from 'three'
import { AssetModel } from './Models'
import { ModelStage, type OnVRReady } from './ModelStage'
import { rememberOrbit } from './orbitFraming'
import { bindContextLoss } from './useManagedGLTF'
import { assetById } from '../data/catalog'
import type { AssetId, SceneInstance } from '../data/catalog'
import { isCarId } from '../racing/cars'
import { isSpacecraftId, spacecraftSpec } from '../spacecraft/specs'
import type { SpacecraftId, SpacecraftView } from '../spacecraft/specs'
import { spacecraftMaxDistance, spacecraftShot } from '../spacecraft/views'
import { isAppleProductId, appleDisplayHeight } from '../apple/specs'
import { isGeForceProductId, isNvidiaProductId, nvidiaDisplayHeight } from '../nvidia/specs'
import type { NvidiaProductId } from '../nvidia/specs'
import { isProduct, findProduct, type ProductId } from '../collection/products'
import { CarShadows } from '../collection/CarShadows'
import { assembly, type LensId } from '../collection/optics'
import { frameFir, frameProduct, type ExhibitView, type ProductView } from '../collection/views'
import { FirStudio } from '../collection/Fir'
import { isTesla, teslaProduct } from '../tesla/products'
import { frameHighland, type HighlandView } from '../tesla/highland-views'
import { TeslaLighting } from '../tesla/Tesla'
import { NvidiaLighting } from '../nvidia/NvidiaModel'
import { isConsoleProductId, consoleDisplayHeight } from '../consoles/specs'
import type { ConsoleProductId } from '../consoles/specs'
import { ConsoleLighting } from '../consoles/ConsoleModel'

export interface ViewActions { reset: () => void; zoom: (direction: number) => void; rotate: (direction: number) => void }
export type PhoneView = 'pair' | 'reverse' | 'camera'

class RenderBoundary extends Component<{ children: ReactNode }, { failed: boolean; retryKey: number }> {
  state = { failed: false, retryKey: 0 }
  static getDerivedStateFromError() { return { failed: true } }
  render() {
    if (this.state.failed) {
      return <div className="render-fallback" role="alert">
        <strong>三维视图暂时无法启动</strong>
        <p>请使用支持 WebGL 的浏览器，并打开硬件加速后重试。</p>
        <button className="button secondary" onClick={() => this.setState(s => ({ failed: false, retryKey: s.retryKey + 1 }))}>重试加载</button>
      </div>
    }
    return <Fragment key={this.state.retryKey}>{this.props.children}</Fragment>
  }
}

export function CanvasBoundary({ children }: { children: ReactNode }) { return <RenderBoundary>{children}</RenderBoundary> }

export function ContextLossGuard({ onLost, onRestored }: { onLost: () => void; onRestored: () => void }) {
  const gl = useThree(state => state.gl)
  useEffect(() => bindContextLoss(gl.domElement, onLost, onRestored), [gl, onLost, onRestored])
  return null
}

export function RenderReady({ onReady, onSnapshot }: { onReady: () => void; onSnapshot?: (url: string) => void }) {
  const frames = useRef(0)
  const { gl, scene, camera, invalidate } = useThree()
  useFrame(() => {
    if (frames.current >= 2) return
    frames.current++
    if (frames.current === 2) {
      if (onSnapshot) {
        try {
          gl.render(scene, camera)
          const webp = gl.domElement.toDataURL('image/webp', 0.92)
          onSnapshot(webp.startsWith('data:image/webp') ? webp : gl.domElement.toDataURL('image/png'))
        } catch { /* Fallback to keeping the live canvas visible if toDataURL is blocked. */ }
      }
      onReady()
    } else {
      invalidate()
    }
  })
  return null
}

export function StudioLights({ shadows = false, product = false, fill = 'warm' }: { shadows?: boolean; product?: boolean; fill?: 'warm' | 'satellite' | 'steel' }) {
  if (product) return <>
    <ambientLight intensity={0.34} />
    <hemisphereLight args={['#e8eef8', '#39424a', 1.2]} />
    <directionalLight position={[5, 8, 6]} intensity={1.8} color="#ffffff" />
    <directionalLight position={[-6, 3, -4]} intensity={2} color="#cedeed" />
    <Environment resolution={256} frames={1}>
      <Lightformer form="rect" intensity={2.5} position={[-4, 4, 5]} scale={[5, 8, 1]} />
      <Lightformer form="rect" intensity={3.2} position={[4, 2, 3]} scale={[.9, 6, 1]} />
      <Lightformer form="rect" intensity={2.4} position={[3, 3, -4]} scale={[3, 5, 1]} />
      <Lightformer form="rect" intensity={2} position={[0, 6, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[6, 6, 1]} />
    </Environment>
  </>
  return <>
    <ambientLight intensity={shadows ? 0.2 : 0.5} />
    <hemisphereLight args={['#dce7e8', '#29252a', shadows ? 0.8 : 1.5]} />
    <directionalLight position={shadows ? [8, 16, 6] : [5, 8, 6]} intensity={shadows ? 2.5 : 3.3} color="#fff0d7" castShadow={shadows} shadow-mapSize={[2048, 2048]} shadow-camera-left={-23} shadow-camera-right={23} shadow-camera-top={23} shadow-camera-bottom={-23} shadow-camera-far={65} shadow-bias={-0.0002} shadow-normalBias={0.035} />
    <directionalLight position={[-6, 3, -4]} intensity={shadows ? 0.8 : 3.7} color="#a6bdc9" />
    {/* Avoid orange reflections on downward-facing antennas and the exposed steel end caps. */}
    {fill !== 'warm' ? <directionalLight position={[-3.4, -7, 2.5]} intensity={fill === 'steel' ? 1.78 : 3.24} color="#f3f7ff" />
      : <directionalLight position={[4, -2, -3]} intensity={1.3} color="#e99859" />}
    <Environment key={fill} resolution={64} frames={1}>
      {fill === 'steel' && <>
        <Lightformer form="rect" intensity={1.78} position={[0, -6, -.8]} rotation={[-Math.PI / 2, 0, 0]} scale={[9, 8, 1]} />
        <Lightformer form="rect" intensity={1.46} position={[-3.65, 0, -4]} rotation={[0, .74, 0]} scale={[3.7, 7.5, 1]} />
      </>}
      <Lightformer form="rect" intensity={3.5} position={[-4, 3, 5]} scale={[3, 8, 1]} />
      <Lightformer form="rect" intensity={2} position={[5, 1, -3]} rotation={[0, Math.PI, 0]} scale={[3, 6, 1]} />
      <Lightformer form="rect" intensity={2} position={[0, 6, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[6, 6, 1]} />
    </Environment>
  </>
}

const consoleViews: Record<ConsoleProductId, [number, number, number]> = {
  'microsoft-xbox-series-s': [-8.9, 3.25, 9.54],
  'microsoft-xbox-series-x': [-5.35, 7.65, 10.35],
  'sony-ps5-slim': [6.5, 1.68, 10.9],
  'sony-ps5-pro': [-7.5, 1.68, 10.25],
}
const phoneCameraTarget = new THREE.Vector3(0.45, 1.36, 0.18)

const Controls = forwardRef<ViewActions, { autoRotate?: boolean; scene?: boolean; interactive?: boolean; car?: boolean; tesla?: boolean; productId?: ProductId; productView?: ExhibitView; lens?: LensId; highland?: HighlandView; spacecraft?: SpacecraftId; view?: SpacecraftView; phoneView?: PhoneView; separated?: boolean; nvidiaId?: NvidiaProductId; consoleId?: ConsoleProductId }>(function Controls({ autoRotate = false, scene = false, interactive = true, car = false, tesla = false, productId, productView, lens, highland, spacecraft, view = 'full', phoneView, separated = false, nvidiaId, consoleId }, ref) {
  const controls = useRef<OrbitControlsImpl>(null)
  const lastPreset = useRef<string | null>(null)
  const inspect = tesla || !!productId || !!consoleId || !!nvidiaId
  const maxDistance = scene ? 90 : productId ? 104 : spacecraft ? spacecraftMaxDistance(spacecraft) : highland ? 48 : 20
  const minDistance = scene ? 12 : productId === 'christmas-tree-5m' ? .18 : spacecraft ? 0.45 : inspect || phoneView ? 2.4 : 5
  const { camera, invalidate, size } = useThree()
  useEffect(() => {
    if (!scene && !interactive) return
    const preset = [productId, productView, lens, highland, spacecraft, view, separated, phoneView, nvidiaId, consoleId].join('/')
    const restore = !scene && lastPreset.current === preset ? rememberOrbit(controls.current) : undefined
    lastPreset.current = preset
    const fit = Math.max(1, (scene ? 1.08 : tesla ? 1.13 : nvidiaId ? isGeForceProductId(nvidiaId) ? 1.26 : 1.04 : consoleId ? .72 : 0.9) / (size.width / size.height))
    const shot = spacecraft && spacecraftShot(spacecraft, view, separated, size.width, size.height)
    if (scene) camera.position.set(25, 23, 31).multiplyScalar(fit)
    else if (shot) {
      camera.position.set(...shot.target).add(new THREE.Vector3(...shot.offset))
      if (camera instanceof THREE.PerspectiveCamera) {
        camera.fov = shot.fov ?? 35
        camera.updateProjectionMatrix()
      }
    } else if (tesla) camera.position.set(8.65, 2.45, 7.6).multiplyScalar(fit)
    else if (nvidiaId) camera.position.set(...(isGeForceProductId(nvidiaId) ? [4.3, 3.2, 10] : nvidiaId === 'nvidia-b300-sxm' ? [4.8, 8, 9] : nvidiaId === 'nvidia-dgx-spark' ? [5.2, 4.2, 10] : nvidiaId === 'nvidia-dgx-b300' ? [4.2, 4.2, 10] : nvidiaId === 'nvidia-dgx-station' ? [-4.2, 1.35, 13.55] : [4.4, 1.6, 14.5]) as [number, number, number]).multiplyScalar(fit)
    else if (consoleId) camera.position.set(...consoleViews[consoleId]).multiplyScalar(fit)
    else if (phoneView === 'reverse') camera.position.set(-4.8, 1.9, -10).multiplyScalar(fit)
    else if (phoneView === 'camera') camera.position.set(1.7, 0.35, 3.55).multiplyScalar(fit).add(phoneCameraTarget)
    else camera.position.set(...(car ? [6.5, 3.7, 9] : [4.8, 1.9, 10]) as [number, number, number]).multiplyScalar(fit)
    if (shot) controls.current?.target.set(...shot.target)
    else controls.current?.target.set(0, scene ? .7 : 0, 0)
    // Leave room for the floating controls below each console.
    if (consoleId && controls.current) controls.current.target.y = -.55
    if (controls.current && (nvidiaId === 'nvidia-dgx-station' || nvidiaId?.endsWith('nvl72'))) {
      controls.current.target.y = -.36
    }
    if (phoneView === 'camera') controls.current?.target.copy(phoneCameraTarget)
    if (productId && productView && camera instanceof THREE.PerspectiveCamera) {
      if (productId === 'christmas-tree-5m') {
        controls.current?.target.copy(frameFir(camera, productView, size.width, size.height))
      } else frameProduct(camera, productId, productView as ProductView, size.width / size.height, lens)
    }
    if (highland && camera instanceof THREE.PerspectiveCamera && controls.current) {
      controls.current.target.copy(frameHighland(camera, highland, size.width / size.height))
    }
    controls.current?.update()
    controls.current?.saveState()
    restore?.()
    invalidate()
  }, [camera, invalidate, interactive, scene, car, tesla, productId, productView, lens, highland, spacecraft, view, phoneView, separated, nvidiaId, consoleId, size.width, size.height])
  useImperativeHandle(ref, () => ({
    reset() { controls.current?.reset(); invalidate() },
    zoom(direction) {
      const target = controls.current?.target || new THREE.Vector3()
      const delta = camera.position.clone().sub(target)
      const length = THREE.MathUtils.clamp(delta.length() * (direction > 0 ? 0.82 : 1.22), minDistance, maxDistance)
      camera.position.copy(target).add(delta.setLength(length)); controls.current?.update(); invalidate()
    },
    rotate(direction) {
      const target = controls.current?.target || new THREE.Vector3()
      const offset = camera.position.clone().sub(target).applyAxisAngle(new THREE.Vector3(0, 1, 0), direction * 0.28)
      camera.position.copy(target).add(offset); controls.current?.update(); invalidate()
    },
  }), [camera, invalidate, maxDistance, minDistance])
  return <OrbitControls ref={controls} makeDefault enabled={interactive} autoRotate={autoRotate} autoRotateSpeed={0.6} enablePan={scene || !!spacecraft || inspect} enableDamping dampingFactor={0.08} minDistance={minDistance} maxDistance={maxDistance} minPolarAngle={0.15} maxPolarAngle={scene ? Math.PI / 2.1 : Math.PI * 0.96} />
})

function OrbitFloor({ y = -2.7 }: { y?: number }) {
  const ticks = useRef<THREE.InstancedMesh>(null)
  useLayoutEffect(() => {
    const mesh = ticks.current
    if (!mesh) return
    const dummy = new THREE.Object3D()
    for (let i = 0; i < 40; i++) {
      const angle = (i / 40) * Math.PI * 2
      dummy.position.set(Math.sin(angle) * 3.7, 0, Math.cos(angle) * 3.7)
      dummy.rotation.set(-Math.PI / 2, 0, -angle)
      dummy.scale.set(1, i % 5 === 0 ? 0.15 / 0.07 : 1, 1)
      dummy.updateMatrix()
      mesh.setMatrixAt(i, dummy.matrix)
    }
    mesh.instanceMatrix.needsUpdate = true
  }, [])
  return <group position={[0, y, 0]}>
    {[2, 2.45, 3.2, 4.1].map((r, i) => <mesh key={r} rotation={[-Math.PI / 2, 0, 0]}><ringGeometry args={[r, r + (i === 1 ? 0.013 : 0.007), 100]} /><meshBasicMaterial color={i === 1 ? '#a4aab2' : '#cfd3d8'} transparent opacity={i === 1 ? 0.7 : 0.55} side={THREE.DoubleSide} /></mesh>)}
    <instancedMesh ref={ticks} args={[undefined, undefined, 40]}>
      <planeGeometry args={[0.012, 0.07]} />
      <meshBasicMaterial color="#b4bac2" transparent opacity={0.6} />
    </instancedMesh>
  </group>
}

export const ModelCanvas = forwardRef<ViewActions, { id: AssetId; onVRReady?: OnVRReady; solo?: boolean; hero?: boolean; compact?: boolean; daylight?: boolean; autoRotate?: boolean; separated?: boolean; view?: SpacecraftView; phoneView?: PhoneView; highlandView?: HighlandView; productView?: ExhibitView; lens?: LensId; onSnapshot?: (url: string) => void }>(function ModelCanvas({ id, onVRReady, solo = false, hero = false, compact = false, daylight = false, autoRotate = false, separated = false, view = 'full', phoneView, highlandView = 'front', productView = 'hero', lens, onSnapshot }, ref) {
  const asset = assetById[id]
  const [displayed, setDisplayed] = useState<string>()
  const [contextLost, setContextLost] = useState(false)
  const car = isCarId(id)
  const spacecraft = isSpacecraftId(id)
  const craft = spacecraft ? spacecraftSpec(id) : null
  const satellite = !!craft && 'kind' in craft && craft.kind === 'satellite'
  const steelFill = id === 'starship-edome' || id === 'starship-edome-2' || id === 'super-heavy-b6-1' || id === 'starship-s24-1' || id === 'starship-s26-1' || id === 'starship-s24-2' || id === 'starship-hot-stage-test' || id === 'super-heavy-b14-1' || id === 'starship-tt16' || id === 'super-heavy-b18-1' || id === 'super-heavy-b18-3' || id === 'starship-s39-1' || id === 'starship-s43-1' || id === 'starship-nc12' || id === 'starship-nc31' || id === 'super-heavy-landing-tank' || id === 'starship-s26' || (!!craft && 'flight' in craft && craft.flight === 16)
  const apple = isAppleProductId(id)
  const nvidia = isNvidiaProductId(id)
  const gameConsole = isConsoleProductId(id)
  const tesla = isTesla(id) ? teslaProduct(id) : null
  const product = isProduct(id) ? findProduct(id) : null
  const kit = product && assembly(product.id, lens)
  const earth = id === 'flight16-earth'
  const fir = id === 'christmas-tree-5m'
  const viewKey = fir ? [id, productView, daylight].join('/') : kit ? id + '/' + kit.lens : id
  const ready = displayed === viewKey
  const y = product ? -product.boundsMm[1] * asset.viewScale / 2000 : tesla ? -tesla.height * asset.viewScale / 2000 : gameConsole ? -consoleDisplayHeight(id) * asset.viewScale / 2 : nvidia ? -nvidiaDisplayHeight(id) * asset.viewScale / 2 : apple ? -appleDisplayHeight(id) * asset.viewScale / 2 : spacecraft ? -2.9 : car ? -.68 : id === 'rocket' ? (hero ? 0.15 : 0.4) : id === 'basalt' ? -1.1 : id === 'launchpad' ? -0.4 : -1.65
  const floorY = spacecraft ? -2.91 : car ? y-.01 : id === 'rocket' ? y-2.255*asset.viewScale*(hero?1:.87) : y-.01
  return <CanvasBoundary><div className="canvas-shell" data-rendered={ready} data-model={id} data-daylight={fir ? daylight : undefined} data-lens={kit?.lens} data-view={view} data-separated={separated}><Canvas camera={{ position: compact ? spacecraft ? id === 'starship' ? [6.8, 0.8, 8.6] : [4.5, 0.8, 10] : [6, 4, 9] : [4.8, 1.9, 10], fov: compact ? 36 : id === 'tesla-model-3' ? 19 : 35 }} dpr={compact ? [1, 1.4] : [1, 1.8]} frameloop={autoRotate ? 'always' : 'demand'} gl={{ antialias: true, alpha: true, preserveDrawingBuffer: import.meta.env.DEV }} aria-label={`${asset.name}三维视图`}>
    <ContextLossGuard onLost={() => setContextLost(true)} onRestored={() => setContextLost(false)} />
    <Suspense fallback={null}>
      {earth && !compact && <color attach="background" args={['#010309']} />}
      {product?.type === 'car' && <CarShadows floor={floorY} id={product.id} />}
      {fir ? <FirStudio daylight={daylight} floor={floorY} /> : tesla || product?.type === 'car' ? <TeslaLighting floor={floorY} highland={id === 'tesla-model-3'} /> : gameConsole ? <ConsoleLighting /> : nvidia ? <NvidiaLighting /> : <StudioLights product={apple || !!product} fill={satellite ? 'satellite' : steelFill ? 'steel' : 'warm'} />}
      {id === 'super-heavy-b2-1' && (view === 'engines' || view === 'coupling') &&
        <directionalLight position={[1.22, -6, 2.48]} intensity={3.8} color="#f6faff" />}
      {id === 'super-heavy-b7-1' && view === 'engines' &&
        <directionalLight position={[1.8, -6, -4.1]} intensity={3.2} color="#f5f8ff" />}
      {(id === 'super-heavy-bn2-1' || id === 'super-heavy-b7-1') && view === 'coupling' &&
        <directionalLight position={[1.66, -7, -1.51]} intensity={id === 'super-heavy-b7-1' ? 1.24 : 3.9} color="#f4f8ff" />}
      <ModelStage onVRReady={onVRReady}>
        <group position={[0, y, 0]} rotation={id === 'rocket' ? [0, 0, hero ? -0.34 : -0.08] : [0, gameConsole || tesla || product ? 0 : nvidia ? .05 : spacecraft ? -0.45 : -0.3, 0]} scale={asset.viewScale * (compact ? 0.98 : id === 'rocket' && !hero ? 0.87 : 1)}>
          <group position={kit?.shift ?? [0, 0, 0]}>
            <AssetModel id={id} daylight={daylight} separated={separated} stowed={view === 'stowed'} />
            {kit && <group position={kit.local}><AssetModel id={kit.lens} /></group>}
          </group>
        </group>
      </ModelStage>
      {!compact && !solo && !earth && !tesla && !product && !apple && !nvidia && !gameConsole && (!spacecraft || view !== 'engines') && (!satellite || view === 'full') && <OrbitFloor y={floorY} />}
      <Controls ref={ref} autoRotate={autoRotate} interactive={!compact} car={car} tesla={!!tesla} productId={product?.id} productView={productView} lens={kit?.lens} highland={id === 'tesla-model-3' ? highlandView : undefined} spacecraft={spacecraft ? id : undefined} view={view} phoneView={phoneView} separated={separated} nvidiaId={nvidia ? id : undefined} consoleId={gameConsole ? id : undefined} />
      <RenderReady key={viewKey} onReady={() => setDisplayed(viewKey)} onSnapshot={onSnapshot} />
    </Suspense>
  </Canvas>{!ready && !contextLost && <div className="canvas-loading" role="status"><span />准备三维视图…</div>}{contextLost && <div className="render-fallback" role="alert"><strong>图形上下文已中断</strong><p>浏览器暂时回收了 WebGL 资源，正在等待恢复或可刷新重试。</p><button className="button secondary" onClick={() => location.reload()}>重新加载</button></div>}</div></CanvasBoundary>
})

export function BaseWorld({ instances }: { instances: SceneInstance[] }) {
  return <group>
    <mesh position={[0, -0.33, 0]} receiveShadow><cylinderGeometry args={[17, 17.5, 0.65, 80]} /><meshStandardMaterial color="#424c4d" roughness={0.97} metalness={0.1} /></mesh>
    <mesh position={[0, 0.005, 0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow><ringGeometry args={[7.25, 8.6, 80]} /><meshStandardMaterial color="#2a3437" roughness={0.9} /></mesh>
    <mesh position={[0, 0.008, 0]} rotation={[-Math.PI / 2, 0, 0]}><ringGeometry args={[7.91, 7.94, 100]} /><meshStandardMaterial color="#879282" /></mesh>
    <mesh position={[0, 0.01, 7]} receiveShadow><boxGeometry args={[2.7, 0.01, 10]} /><meshStandardMaterial color="#2a3437" roughness={0.9} /></mesh>
    {[4.3, 5.5, 6.7, 7.9, 9.1, 10.3, 11.5].map(z => <mesh key={z} position={[0, 0.023, z]}><boxGeometry args={[0.065, 0.02, 0.6]} /><meshStandardMaterial color="#aeb3a0" /></mesh>)}
    {[-1, 1].flatMap(side => Array.from({ length: 4 }, (_, i) => <group key={`${side}-${i}`} position={[side * 2, 0, 4.5 + i * 2]}><mesh position={[0, 0.3, 0]}><cylinderGeometry args={[0.035, 0.065, 0.6, 8]} /><meshStandardMaterial color="#88958a" metalness={0.6} /></mesh><mesh position={[0, 0.62, 0]}><sphereGeometry args={[0.075, 8, 8]} /><meshStandardMaterial color="#d0ed87" emissive="#d0ed87" emissiveIntensity={2} /></mesh></group>))}
    {instances.map(instance => <group key={instance.id} position={instance.position} rotation={instance.rotation} scale={instance.scale}><AssetModel id={instance.assetId} /></group>)}
    {Array.from({ length: 9 }, (_, i) => {
      const x = -14 + i * 3.5, h = 1 + Math.sin(i * 3.2) * 0.4
      return <mesh key={i} position={[x, h * 0.42, -11 - Math.sin(i) * 1.6]} scale={[2.5, h, 2.2]} rotation={[0, i, 0]} castShadow><dodecahedronGeometry args={[1.5, 0]} /><meshStandardMaterial color="#637172" roughness={1} flatShading /></mesh>
    })}
  </group>
}

export const WorldCanvas = forwardRef<ViewActions, { instances: SceneInstance[]; preview?: boolean; autoRotate?: boolean }>(function WorldCanvas({ instances, preview = false, autoRotate = false }, ref) {
  const [ready, setReady] = useState(false)
  const [contextLost, setContextLost] = useState(false)
  return <CanvasBoundary><div className="canvas-shell" data-rendered={ready}><Canvas shadows={{ type: THREE.PCFShadowMap }} camera={{ position: [25, 23, 31], fov: preview ? 42 : 46, near: 0.1, far: 150 }} dpr={[1, 1.5]} frameloop={autoRotate ? 'always' : 'demand'} gl={{ antialias: true, alpha: true, preserveDrawingBuffer: import.meta.env.DEV }} aria-label="静海发射基地三维场景">
    <ContextLossGuard onLost={() => setContextLost(true)} onRestored={() => setContextLost(false)} />
    <Suspense fallback={null}><StudioLights shadows /><BaseWorld instances={instances} /><Controls ref={ref} scene autoRotate={autoRotate} interactive={!preview} /><RenderReady onReady={() => setReady(true)} /></Suspense>
  </Canvas>{!ready && !contextLost && <div className="canvas-loading" role="status"><span />准备三维视图…</div>}{contextLost && <div className="render-fallback" role="alert"><strong>图形上下文已中断</strong><p>浏览器暂时回收了 WebGL 资源，正在等待恢复或可刷新重试。</p><button className="button secondary" onClick={() => location.reload()}>重新加载</button></div>}</div></CanvasBoundary>
})
