import { StudyCanvas, type StudyControls } from '../components/StudyCanvas'
import { Building } from './Building'
import { buildingPath, envelope, shadowFloor, study, type BuildingId } from './specs'

export function BuildingCanvas({ id, ...controls }: StudyControls & { id: BuildingId }) {
  const spec = study(id)
  const view = spec.shots[controls.shot] ?? spec.shots.hero
  return <StudyCanvas {...controls} id={id} path={buildingPath(id)} label={spec.name + '建筑三维视图'}
    asset={envelope(id)} spec={spec} floor={shadowFloor(spec,view.hide)}>
    {(bounds,shot) => <Building id={id} bounds={bounds} hidden={shot.hide} />}
  </StudyCanvas>
}

export function BuildingDetails({ id }: { id: BuildingId }) {
  const spec = study(id), asset = envelope(id)
  return <>
    <dl className="model-details architecture-data">
      <div><dt>所在地</dt><dd>{spec.place}</dd></div>
      <div><dt>设计</dt><dd>{spec.author}</dd></div>
      <div><dt>宽 × 高 × 深</dt><dd>{asset.size.map(m=>Number(m.toFixed(3))).join(' × ')} m</dd></div>
      {spec.grade != null && <div><dt>地上 / 地下</dt><dd>{Number((asset.size[1]-spec.grade).toFixed(3))} m / {spec.grade} m</dd></div>}
      <div><dt>模型文件</dt><dd>GLB · {(asset.bytes / 1048576).toFixed(2)} MiB · 米制</dd></div>
    </dl>
    <p className="sidebar-footnote">{spec.limits}</p>
    <details className="building-references">
      <summary>尺寸和照片来源</summary>
      {spec.sources.map(([label,url]) => <a href={url} key={url} target="_blank" rel="noreferrer">{label} ↗</a>)}
    </details>
  </>
}
