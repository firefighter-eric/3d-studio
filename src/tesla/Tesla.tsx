import { ContactShadows, Environment, Lightformer } from '@react-three/drei'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { teslaPath, teslaProduct, type TeslaId } from './products'
import manifest from './manifest.json'

export function TeslaModel({ id }: { id: TeslaId }) {
  const { clone } = useManagedGLTF(teslaPath(id) + '.glb', '/vendor/draco/')
  return <primitive object={clone} dispose={null} />
}

export function TeslaLighting({ floor }: { floor: number }) {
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
      <div><dt>模型文件</dt><dd>GLB · {(meta.bytes / 1048576).toFixed(2)} MB</dd></div>
    </dl>
    <p className="sidebar-footnote">车宽不含后视镜。按公开尺寸与照片近似复原外观，未制作内饰。<a href={car.source} target="_blank" rel="noreferrer">Tesla 车主手册 ↗</a></p>
  </>
}
