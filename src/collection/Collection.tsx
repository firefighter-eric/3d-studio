import { ArrowUpRight } from 'lucide-react'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { findProduct, modelPath, type ProductId } from './products'
import manifest from './manifest.json'

export function ProductModel({ id }: { id: ProductId }) {
  const { clone } = useManagedGLTF(modelPath(id) + '.glb', '/vendor/draco/')
  return <primitive object={clone} dispose={null} />
}

export function ProductDetails({ id }: { id: ProductId }) {
  const item = findProduct(id)
  const info = manifest[id]
  return <>
    <div className="spacecraft-features">{item.features.map(f => <span key={f}>{f}</span>)}</div>
    <dl className="model-details">
      <div><dt>参考版本</dt><dd>{item.edition}</dd></div>
      <div><dt>{item.dimensionLabel}</dt><dd>{item.dimension}</dd></div>
      <div><dt>三角面</dt><dd>{info.triangles.toLocaleString()}</dd></div>
      <div><dt>模型文件</dt><dd>GLB · {(info.bytes / 1048576).toFixed(2)} MiB</dd></div>
    </dl>
    <p className="sidebar-footnote">{item.note} 下载文件采用米制，场景中按展示比例缩放。
      <a href={item.source} target="_blank" rel="noreferrer">官方产品资料<ArrowUpRight size={11} /></a>
      {'meshSource' in item && <>
        <a href={item.meshSource} target="_blank" rel="noreferrer">宇树原始网格与装配<ArrowUpRight size={11} /></a>
        <a href="/models/collection/unitree-LICENSE.txt" target="_blank" rel="noreferrer">BSD-3-Clause 许可<ArrowUpRight size={11} /></a>
      </>}
    </p>
  </>
}
