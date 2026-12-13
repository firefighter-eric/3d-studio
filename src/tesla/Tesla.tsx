import { BackSide } from 'three'
import { ContactShadows, Environment, Lightformer } from '@react-three/drei'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { teslaPath, teslaProduct, type TeslaId } from './products'
import manifest from './manifest.json'

export function TeslaModel({ id }: { id: TeslaId }) {
  const { clone } = useManagedGLTF(teslaPath(id) + '.glb', '/vendor/draco/')
  return <primitive object={clone} dispose={null} />
}

// Bake a continuous studio horizon once. The dark flag between the softboxes
// picks out the shoulder and the stamped lower door line as the car turns.
export function TeslaLighting({ floor, highland }: { floor: number; highland: boolean }) {
  if (highland) return <>
    <Environment frames={1} resolution={256}>
      <mesh>
        <sphereGeometry args={[12, 48, 24]} />
        <shaderMaterial side={BackSide} toneMapped={false} vertexShader={`
          varying vec3 direction;
          void main() {
            direction = position;
            gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
          }`} fragmentShader={`
          varying vec3 direction;
          void main() {
            vec3 v = normalize(direction);
            float elevation = v.y + 0.035 * v.z;
            float light = 0.042 + 1.24 * smoothstep(-0.10, 0.38, elevation);
            light += 0.15 * smoothstep(0.15, 0.42, -elevation);
            light += 2.30 * exp(-pow(abs(elevation - 0.18) * 7.5, 2.0));
            gl_FragColor = vec4(vec3(0.97, 0.985, 1.0) * light, 1.0);
          }`} />
      </mesh>
      <Lightformer position={[-3, 5, 3]} rotation={[Math.PI / 2, 0, .4]} scale={[4, 7, 1]} intensity={3.8} />
    </Environment>
    <directionalLight position={[-4, 6, 5]} intensity={.88} />
    <directionalLight position={[4, 4, -6]} intensity={.49} color="#eef3ff" />
    <mesh position={[0, floor, 0]} rotation={[-Math.PI / 2, 0, 0]}>
      <planeGeometry args={[5, 9]} />
      <shaderMaterial transparent depthWrite={false} vertexShader={`
        varying vec2 point;
        void main() {
          point = position.xy;
          gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
        }`} fragmentShader={`
        varying vec2 point;
        void main() {
          // Normalized display length is seven. Use a broad shadow under the
          // floorpan and small contact patches at the two axle stations.
          vec2 offset = abs(point) - vec2(.72, 2.66);
          float shade = .89 * (1.0 - smoothstep(-.12, 1.09, length(max(offset, 0.0))));
          vec2 tire = vec2(abs(point.x) - 1.175, abs(point.y + .081) - 2.132);
          float contact = 1.0 - smoothstep(.08, .36, length(tire * vec2(1.0, .76)));
          gl_FragColor = vec4(.018, .016, .021, mix(shade, .98, contact));
        }`} />
    </mesh>
  </>
  return <>
    <hemisphereLight args={['#fffdfa', '#929bad', 1.05]} />
    <directionalLight position={[4, 7, 3]} intensity={1.45} />
    <directionalLight position={[-6, 3, -2]} intensity={1.2} color="#e5eeff" />
    <Environment frames={1} resolution={256}>
      <Lightformer form="rect" position={[0, 5, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[7, 11, 1]} intensity={2.4} />
      <Lightformer form="rect" position={[0, 2, 6]} scale={[9, 2, 1]} intensity={2} />
      {[-1, 1].map(s => <Lightformer key={s} form="rect" position={[s * 5, 2, -1]} rotation={[0, -s * Math.PI / 2, 0]} scale={[10, 1.35, 1]} intensity={3} />)}
    </Environment>
    <ContactShadows position={[0, floor, 0]} frames={1} scale={10} blur={2.2} opacity={.6} far={1.6} resolution={512} />
  </>
}

export function TeslaDetails({ id }: { id: TeslaId }) {
  const car = teslaProduct(id)
  const meta = manifest[id]
  return <>
    <div className="spacecraft-features">{car.features.map(f => <span key={f}>{f}</span>)}</div>
    <dl className="model-details">
      <div><dt>参考版本</dt><dd>{car.edition}</dd></div>
      <div><dt>长 × 宽 × 高</dt><dd>{car.length} × {car.width} × {car.height} mm</dd></div>
      <div><dt>轴距</dt><dd>{car.wheelbase} mm</dd></div>
      <div><dt>三角面</dt><dd>{meta.triangles.toLocaleString()}</dd></div>
      <div><dt>模型文件</dt><dd>GLB · {(meta.bytes / 1048576).toFixed(2)} MiB</dd></div>
    </dl>
    <p className="sidebar-footnote">车宽不含后视镜。按公开尺寸与照片近似复原外观。
      {id === 'tesla-model-3' ? <>座舱按车窗可见范围简化建模。<a href="https://www.tesla.cn/model3" target="_blank" rel="noreferrer">中国版规格 ↗</a>　</> : '未制作内饰。'}
      <a href={car.source} target="_blank" rel="noreferrer">Tesla 车主手册 ↗</a>
    </p>
  </>
}
