import { ArrowUpRight } from 'lucide-react'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { findProduct, modelPath, type ProductId } from './products'
import { FirModel } from './Fir'
import manifest from './manifest.json'

export function ProductModel({ id, daylight }: { id: ProductId; daylight?: boolean }) {
  const { clone, scene } = useManagedGLTF(modelPath(id) + '.glb', '/vendor/draco/')
  if (id === 'christmas-tree-5m') return <FirModel original={scene} model={clone} daylight={daylight} />
  return <primitive object={clone} dispose={null} />
}

export function ProductDetails({ id }: { id: ProductId }) {
  const item = findProduct(id)
  const info = manifest[id]
  return <>
    <div className="spacecraft-features">{item.features.map(f => <span key={f}>{f}</span>)}</div>
    <dl className="model-details">
      <div><dt>{item.brand === 'original' ? '设计' : '参考版本'}</dt><dd>{item.edition}</dd></div>
      <div><dt>{item.dimensionLabel}</dt><dd>{item.dimension}</dd></div>
      <div><dt>模型文件</dt><dd>GLB · {(info.bytes / 1048576).toFixed(2)} MiB</dd></div>
    </dl>
    <p className="sidebar-footnote">{item.note} 下载文件采用米制，可在真实比例视图中比较。
      <a href={item.source} target="_blank" rel="noreferrer">{item.brand === 'original' ? '冷杉枝叶参考' : '官方产品资料'}<ArrowUpRight size={11} /></a>
      {item.brand === 'original' && <a href={item.photos} target="_blank" rel="noreferrer">五米树形参考<ArrowUpRight size={11} /></a>}
      {'meshSource' in item && <>
        <a href={item.meshSource} target="_blank" rel="noreferrer">宇树原始网格与装配<ArrowUpRight size={11} /></a>
        <a href="/models/collection/unitree-LICENSE.txt" target="_blank" rel="noreferrer">BSD-3-Clause 许可<ArrowUpRight size={11} /></a>
      </>}
    </p>
  </>
}
