import { Pause, Play, RotateCcw } from 'lucide-react'
import { StudyCanvas, type StudyControls } from '../components/StudyCanvas'
import { Aircraft } from './Aircraft'
import { apronReflections } from './apron'
import { airAsset, aircraftPath, airframe, motionLabel, type AircraftId } from './specs'
import type { Playback } from './motion'
import './aviation.css'

type Props = StudyControls & { id: AircraftId; playback: Playback }
export function AircraftCanvas({ id, playback, ...controls }: Props) {
  const spec = airframe(id), asset = airAsset(id)
  return <StudyCanvas {...controls} id={id} path={aircraftPath(id)} label={spec.name + '飞机三维视图'}
    spec={spec} asset={asset} playback={playback} underside
    reflections={'finishes' in asset ? apronReflections : undefined}>
    {bounds => <Aircraft id={id} bounds={bounds} playback={playback} shot={controls.shot} />}
  </StudyCanvas>
}

export function MotionControls({ playback, set }: { playback: Playback; set: (state: Playback) => void }) {
  const playing = playback === 'play'
  const label = playing ? '暂停演示' : playback === 'rest' ? '部件演示' : '继续演示'
  return <div className="aircraft-motion" role="group" aria-label="活动部件">
    <button type="button" onClick={() => set(playing ? 'pause' : 'play')} aria-pressed={playing} aria-label={label}>
      {playing ? <Pause size={14}/> : <Play size={14}/>}<span>{label}</span>
    </button>
    {playback !== 'rest' && <button type="button" onClick={() => set('rest')} aria-label="部件复位" title="部件复位">
      <RotateCcw size={14}/>
    </button>}
  </div>
}

export function AircraftDetails({ id }: { id: AircraftId }) {
  const spec = airframe(id), asset = airAsset(id)
  const [width, height, length] = asset.size
  return <>
    <dl className="model-details architecture-data">
      <div><dt>制造商</dt><dd>{spec.maker}</dd></div>
      <div><dt>类型</dt><dd>{spec.category}</dd></div>
      <div><dt>长 × 宽 × 高</dt><dd>{[length,width,height].map(m=>Number(m.toFixed(3))).join(' × ')} m</dd></div>
      <div><dt>活动部件</dt><dd>{Object.keys(asset.motions).map(key => motionLabel(id, key) ?? key).join('、')}</dd></div>
      <div><dt>模型文件</dt><dd>GLB · {(asset.bytes / 1048576).toFixed(2)} MiB · 米制</dd></div>
    </dl>
    <p className="sidebar-footnote">{spec.limits}</p>
    <details className="building-references">
      <summary>尺寸和照片来源</summary>
      {spec.sources.map(([label,url]) => <a href={url} key={url} target="_blank" rel="noreferrer">{label} ↗</a>)}
    </details>
  </>
}
