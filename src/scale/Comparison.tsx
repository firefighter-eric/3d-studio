import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import { Check, Glasses, Link2, Maximize2, Minimize2, PersonStanding, Plus, Ruler, X } from 'lucide-react'
import type { Vector3 } from 'three'
import { assetById, MAX_ADDITIONS, type AssetId } from '../data/catalog'
import { DEFAULT_MODEL_FILTERS, filterModels, libraryModelById, MODEL_BRANDS } from '../data/model-library'
import type { VRViewer } from '../components/ModelStage'
import { BackButton, ModelSearch, ViewToolbar } from '../components/Interface'
import type { ViewActions } from '../components/StudioCanvas'
import { MetricCanvas } from './MetricCanvas'
import { comparisonHash, measurable, samples } from './links'
import { nameOfSize, type Lineup, type Subject } from './layout'
import './scale.css'

function Picker({ ids, figure }: { ids: AssetId[]; figure: boolean }) {
  const [query, setQuery] = useState('')
  const results = filterModels({ ...DEFAULT_MODEL_FILTERS, query }).filter(m => measurable(m.id))
  const full = ids.length >= MAX_ADDITIONS
  return <div className="scene-asset-picker">
    <ModelSearch label="搜索真实比例模型" placeholder="搜索并加入对比" value={query} onChange={setQuery} />
    {full ? <p className="sidebar-footnote">已达 {MAX_ADDITIONS} 件，移除一件后可以再加入。</p>
      : <div key={query} className="scene-asset-options" role="group" aria-label="加入对比">
        {results.map(m => <button key={m.id} aria-label={'加入对比 ' + m.name}
          onClick={() => { location.hash = comparisonHash([...ids, m.id], figure) }}>
          <span className="scene-asset-thumb"><img loading="lazy" src={m.preview} width="40" height="34" alt="" /></span>
          <span className="scene-asset-name"><strong>{m.name}</strong><small>{MODEL_BRANDS[m.brand]}</small></span>
          <Plus size={15}/>
        </button>)}
        {!results.length && <p className="scene-asset-empty">没有匹配的米制模型。</p>}
      </div>}
  </div>
}

const focusLabel = ({ subject, height, floor }: Lineup['items'][number]) => label(subject)
  + (floor < 0 ? ' · 地上 ' + nameOfSize(height + floor) : ' · 高 ' + nameOfSize(height))

const label = (id: Subject) => id === 'person' ? '人物参照' : assetById[id].name
export default function Comparison({ ids, figure }: { ids: AssetId[]; figure: boolean }) {
  const subjects = useMemo<Subject[]>(() => figure ? [...ids, 'person'] : ids, [ids,figure])
  const actions = useRef<ViewActions>(null)
  const frame = useRef<HTMLDivElement>(null)
  const [current, setCurrent] = useState<{ subjects: Subject[]; layout: Lineup }>()
  const layout = current?.subjects === subjects ? current.layout : undefined
  const setLayout = useMemo(() => (row: Lineup) => setCurrent({ subjects, layout: row }), [subjects])
  const [step, setStep] = useState(1)
  const [focus, setFocus] = useState(-1)
  const [auto, setAuto] = useState(false)
  const [eye, setEye] = useState(false)
  const [measure, setMeasure] = useState(false)
  const [points, setPoints] = useState<Vector3[]>([])
  const [vr, setVR] = useState<VRViewer | null>(null)
  const [immersive, setImmersive] = useState(false)
  const [screen, setScreen] = useState(false)
  const [share, setShare] = useState<'done'|'manual'>()
  const [error, setError] = useState('')
  const selected = layout?.items.find(v => v.index === focus)
  useLayoutEffect(() => {
    setFocus(-1); setAuto(false); setEye(false); setPoints([]); setMeasure(false); setShare(undefined)
  }, [subjects])
  useEffect(() => {
    if (!share) return
    const timer = setTimeout(() => setShare(undefined), share === 'done' ? 2200 : 10000)
    return () => clearTimeout(timer)
  }, [share])
  useEffect(() => {
    const change = () => setScreen(document.fullscreenElement === frame.current)
    const escape = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        if (!document.fullscreenElement) setScreen(false)
        setMeasure(false); setPoints([])
      }
    }
    document.addEventListener('fullscreenchange', change)
    window.addEventListener('keydown', escape)
    return () => {
      document.removeEventListener('fullscreenchange', change)
      window.removeEventListener('keydown', escape)
    }
  }, [])
  const aim = (index: number) => {
    if (index === focus && !eye) actions.current?.reset()
    setFocus(index); setAuto(false); setEye(false)
    if (frame.current && frame.current.getBoundingClientRect().bottom < 140) frame.current.scrollIntoView({ block: 'center' })
  }
  const toggleVR = async () => {
    if (!vr) return
    if (immersive) return vr.exit()
    setError(''); setAuto(false); setMeasure(false); setPoints([]); setImmersive(true)
    try { await vr.enter() } catch { setError('无法启动 VR，请检查设备连接和浏览器权限。') }
    finally { setImmersive(false) }
  }
  const toggleScreen = async () => {
    setError('')
    if (screen) {
      if (document.fullscreenElement === frame.current) await document.exitFullscreen().catch(() => {})
      setScreen(false)
    } else {
      // Keep the same WebGL canvas mounted, even on browsers without native fullscreen.
      setScreen(true)
      if (document.fullscreenEnabled) await frame.current?.requestFullscreen().catch(() => {})
    }
  }
  const feedback = !points.length ? '点击模型或地面选起点' : points.length === 1 ? '选择终点'
    : '直线距离 ' + nameOfSize(points[0].distanceTo(points[1]))
  return <>
    <div className="workspace-heading scale-heading"><BackButton onClick={() => { location.hash = '#scenes' }}>返回场景</BackButton>
      <a className="text-link" href="#scenes/moonbase">切换到展示比例</a>
    </div>
    <section className="workspace-layout scene-workspace metric" data-wide={screen}>
      <div ref={frame} className="workspace-canvas" data-measure={measure}>
        <MetricCanvas subjects={subjects} layout={layout} onLayout={setLayout} actions={actions} focus={focus}
          eye={eye} step={step} setStep={setStep} autoRotate={auto} onVRReady={setVR} points={points}
          mark={measure ? p => setPoints(previous => previous.length === 1 ? [...previous, p] : [p]) : undefined}/>
        <div className="metric-tools">
          <button aria-pressed={focus === -1 && !eye} onClick={() => aim(-1)}>全景</button>
          {layout?.street && <button aria-pressed={focus === -2} onClick={() => aim(-2)}>楼前</button>}
          <button aria-pressed={eye} onClick={() => { if (focus === -2) setFocus(-1); setEye(!eye); setAuto(false) }}>平视</button>
          <button aria-pressed={measure} onClick={() => { setMeasure(!measure); setPoints([]); setAuto(false) }}>
            <Ruler size={16} />测距</button>
          {vr && <button onClick={toggleVR} aria-label={immersive ? '退出 VR' : '进入等身 VR'}><Glasses size={17}/></button>}
          <button onClick={toggleScreen} aria-label={screen ? '退出全屏' : '全屏对比'}>
            {screen ? <Minimize2 size={16}/> : <Maximize2 size={16}/>}</button>
        </div>
        <div className="metric-hud" role="status">
          {error || (measure ? feedback : focus === -2 ? '楼前 · 视线高度 1.62 m' : eye ? '视线高度 1.62 m' : selected ? focusLabel(selected) : '')}
          {measure && points.length > 0 && <button onClick={() => setPoints([])}>重测</button>}
        </div>
        <ViewToolbar actions={actions} autoRotate={auto} setAutoRotate={value => {
          setAuto(value)
          if (value) { setMeasure(false); setPoints([]) }
        }} />
        <div className="metric-foot"><span>1 ∶ 1</span><span>地面大格 {nameOfSize(step)}</span></div>
      </div>
      <aside className="workspace-sidebar">
        <div className="sidebar-title">
          <div className="scale-title"><h1>真实比例</h1><button className="text-link" onClick={async () => {
            try { await navigator.clipboard.writeText(location.href); setShare('done') }
            catch { setShare('manual') }
          }}>{share === 'done' ? <Check size={14}/> : <Link2 size={14}/>}{share === 'done' ? '已复制' : '复制链接'}</button></div>
          {share === 'manual' && <input aria-label="对比链接" readOnly value={location.href} onFocus={e => e.target.select()}/>}
          <p>一单位等于一米。点击名称拉近镜头。</p>
        </div>
        <div className="metric-options">
          <button aria-pressed={figure} disabled={!ids.length} onClick={() => { location.hash = comparisonHash(ids,!figure) }}><PersonStanding size={16}/>1.75 m 参照</button>
          <a href={comparisonHash(samples)}>人车</a>
          <a href={comparisonHash(['dji-osmo-360','tesla-model-3','super-heavy-b23'])}>车与火箭</a>
        </div>
        <div className="scene-added-heading"><span>宽 × 高 × 深</span><strong>{ids.length} / {MAX_ADDITIONS}</strong></div>
        <ul className="metric-row">
          {layout?.items.map(({ subject, index, width, height, depth, floor = 0 }) => <li key={index}>
            <button aria-pressed={focus === index} aria-label={'聚焦 ' + label(subject)} onClick={() => aim(index)}>
              {subject === 'person' ? <PersonStanding size={30}/> : <img width="36" height="36" src={libraryModelById[subject].preview} alt="" />}
              <span>{label(subject)}<small>{[width,height,depth].map(nameOfSize).join(' × ').replaceAll(/ (m|km|mm)\b/g, '\u00a0$1')}</small>
                {floor < 0 && <small>地上 {nameOfSize(height + floor)} · 地下 {nameOfSize(-floor)}</small>}
              </span>
            </button>
            {subject !== 'person' && <button aria-label={'移除 ' + label(subject)} onClick={() => {
              location.hash = comparisonHash(ids.filter((_,i) => i !== index), figure)
            }}><X size={15}/></button>}
          </li>)}
        </ul>
        <Picker ids={ids} figure={figure} />
        <p className="sidebar-footnote">尺寸取自模型默认构型的外轮廓，包含伸出部件。测距受点选位置影响。重建尺寸有估差，缩比地球与无实物尺度的概念道具不参与。此处的调整不会改动发射基地。</p>
        {vr && <p className="sidebar-footnote">VR 中用摇杆移动，按扳机回到起点。设备不支持地面定位时，按 1.62 m 视线高度估算。</p>}
      </aside>
    </section>
  </>
}
