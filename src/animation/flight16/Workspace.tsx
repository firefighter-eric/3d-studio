import { useEffect, useRef, useState } from 'react'
import type { CSSProperties } from 'react'
import {
  ArrowUpRight, ChevronDown, Maximize, Minimize, Pause, Play, RotateCcw,
  StepBack, StepForward, Volume2, VolumeX,
} from 'lucide-react'
import { BackButton } from '../../components/Interface'
import { cast, sources } from './credits'
import { prepareFilm } from './gpu'
import { frames, fps, type Layer } from './motion'
import { initial, Playback, timecode } from './playback'
import './flight.css'

const layers: [Layer, string, string][] = [
  ['all', '全部航迹', '中间是升空的火箭，右侧是助推器，左侧是翻身回落的星舰。'],
  ['stack', '升空', '沿粉红色尾焰向上看，火箭从塔旁升起，逐渐飞出画面。'],
  ['booster', '一级回收', '助推器从右上方接近，点火减速，向塔臂收拢。'],
  ['ship', '二级回收', '星舰从左侧横向下落，翻身点火后竖直回到塔架。'],
]

function Notes() {
  return <details className="mission-sources">
    <summary><span>关于这次重建<span>原作、机位与时间</span></span><ChevronDown size={16} /></summary>
    <div>
      <p>参考天文摄影师 Andrew McCarthy 在星基地海岸拍摄的多重曝光作品。第 16 飞的升空、助推器返回、星舰次日返回发生在不同时间。画面里同一条线上连续出现的箭体，是同一枚火箭在不同时刻的位置。</p>
      <p>三条航迹按参考镜头配准，影像里的比例、姿态及点火亮度为目测近似。网页使用模型库的远景网格、独立渲染的云层和前景，飞行器与塔架实时绘制。声音由程序合成。</p>
      <div>{sources.map(([name,url]) => <a key={url} href={url} target="_blank" rel="noreferrer">{name}<ArrowUpRight size={14} /></a>)}</div>
    </div>
  </details>
}

export default function Flight16({ back }: { back: () => void }) {
  const [state, setState] = useState(initial)
  const [status, setStatus] = useState<'loading'|'ready'|'failed'>('loading')
  const [attempt, setAttempt] = useState(0)
  const [expanded, setExpanded] = useState(false)
  const [notice, setNotice] = useState('')
  const shell = useRef<HTMLDivElement>(null)
  const canvas = useRef<HTMLCanvasElement>(null)
  const player = useRef<Playback | null>(null)
  const scrubbing = useRef(false)
  const restoreView = useRef(false)
  const { frame, layer, sound, playing, speed } = state
  const ready = status === 'ready'
  useEffect(() => {
    const surface = canvas.current!
    const controller = new AbortController()
    const { signal } = controller
    const stop = () => {
      controller.abort()
      player.current?.dispose()
      player.current = null
    }
    const fail = (reason: unknown) => {
      if (signal.aborted) return
      console.error('Flight 16', reason)
      stop()
      setState(initial)
      setStatus('failed')
    }
    surface.addEventListener('webglcontextlost', fail, { signal })
    prepareFilm(surface, signal, fail).then(draw => {
      if (signal.aborted) return
      const active = player.current = new Playback(draw, setState, setNotice)
      setStatus('ready')
      if (!document.hidden && !matchMedia('(prefers-reduced-motion: reduce)').matches) active.toggle()
    }).catch(fail)
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) player.current?.pause()
    }, { signal })
    window.addEventListener('keydown', event => {
      if (event.code === 'Escape' && !document.fullscreenElement) {
        setExpanded(false)
        return
      }
      const p = player.current
      if (!p || event.altKey || event.metaKey || event.ctrlKey ||
        (event.target as HTMLElement).closest('button, input, a, select, summary, [contenteditable]')) return
      if (event.code === 'Space') p.toggle()
      else if (event.code === 'Home') p.seek(0)
      else if (event.code === 'ArrowLeft' || event.code === 'ArrowRight')
        p.step((event.code === 'ArrowLeft' ? -1 : 1) * (event.shiftKey ? fps : 1))
      else return
      event.preventDefault()
    }, { signal })
    document.addEventListener('fullscreenchange', () => {
      setExpanded(document.fullscreenElement === shell.current)
    }, { signal })
    return stop
  }, [attempt])

  useEffect(() => {
    if (expanded) {
      restoreView.current = true
      return
    }
    if (!restoreView.current) return
    restoreView.current = false
    const id = requestAnimationFrame(() => shell.current?.scrollIntoView({ block: 'nearest' }))
    return () => cancelAnimationFrame(id)
  }, [expanded])

  const fullscreen = async () => {
    setNotice('')
    try {
      if (document.fullscreenElement) await document.exitFullscreen()
      else if (expanded) setExpanded(false)
      else if (shell.current?.requestFullscreen) await shell.current.requestFullscreen()
      else setExpanded(true)
    } catch { setExpanded(!expanded) }
  }
  const action = playing ? '暂停动画' : '播放动画'
  const soundLabel = sound === 'off' ? '开启音效' : sound === 'preparing' ? '正在合成音效' : '关闭音效'
  const fullLabel = expanded ? '退出全屏' : '全屏观看'
  return <>
    <div className="workspace-heading"><BackButton onClick={back}>返回动画</BackButton><span>FLIGHT ARCHIVE / 003</span></div>
    <div className="f16-workspace" data-animation="starship-flight-16" data-rendered={ready}
      data-time={(frame / fps).toFixed(3)} data-playing={playing} data-layer={layer}>
      <div ref={shell} className="f16-player" data-expanded={expanded}>
        <div className="f16-gate">
          <img className="f16-poster" alt="多重曝光构图下的星舰升空与两级回收" src="/animations/flight16/poster.webp" />
          <canvas key={attempt} ref={canvas} aria-label="第 16 飞双回收三维动画" role="img"
            style={{ visibility: ready ? 'visible' : 'hidden' }} onClick={() => player.current?.toggle()} />
          {!ready && <div className="f16-message" role="status">
            {status === 'loading' ? '正在载入飞行镜头…' : <>未能载入三维画面，请检查网络和 WebGL 2 支持。
              <button onClick={() => { setStatus('loading'); setAttempt(v => v + 1) }}>重新载入</button></>}
          </div>}
        </div>
        <div className="f16-controls">
          <input className="f16-scrub" type="range" min={0} max={frames - 1} step={1} value={frame}
            disabled={!ready} aria-label="动画进度" aria-valuetext={`第 ${frame + 1} 帧，共 ${frames} 帧`}
            style={{ '--progress': `${frame / (frames - 1) * 100}%` } as CSSProperties}
            onPointerDown={() => { scrubbing.current = playing; player.current?.pause() }}
            onChange={e => player.current?.seek(e.target.valueAsNumber)}
            onPointerCancel={() => { scrubbing.current = false }}
            onPointerUp={() => { if (scrubbing.current) player.current?.toggle(); scrubbing.current = false }} />
          <div className="f16-row">
            <button onClick={() => player.current?.toggle()} disabled={!ready} aria-label={action} title={action}>
              {playing ? <Pause fill="currentColor" /> : <Play fill="currentColor" />}
            </button>
            <button onClick={() => player.current?.seek(0)} disabled={!ready} aria-label="回到起点" title="回到起点"><RotateCcw /></button>
            <button onClick={() => player.current?.step(-1)} disabled={!ready || !frame} aria-label="上一帧" title="上一帧"><StepBack /></button>
            <button onClick={() => player.current?.step(1)} disabled={!ready || frame >= frames-1} aria-label="下一帧" title="下一帧"><StepForward /></button>
            <time title={'分、秒、帧 · ' + timecode(frame)}>{timecode(frame).slice(0, 5)}<span> / 00:30</span><small>{String(frame + 1).padStart(3, '0')} 帧</small></time>
            <label><select value={speed} disabled={!ready} aria-label="播放速度"
              onChange={e => player.current?.speed(Number(e.target.value))}>
              {[.25,.5,1].map(s => <option key={s} value={s}>{s}×</option>)}
            </select><ChevronDown /></label>
            <button disabled={!ready} onClick={() => player.current?.sound()} aria-label={soundLabel}
              title={soundLabel} aria-pressed={sound === 'on'}>
              {sound === 'off' ? <VolumeX /> : <Volume2 />}
            </button>
            <button onClick={fullscreen} aria-label={fullLabel} title={fullLabel}>{expanded ? <Minimize /> : <Maximize />}</button>
          </div>
          {(notice || sound === 'preparing') && <small role="status">{notice || '正在合成音效…'}</small>}
        </div>
      </div>
      <div className="f16-companion">
        <div className="f16-intro">
          <div className="catalog-id">STARBASE &nbsp; / &nbsp; FLIGHT 16</div>
          <h1>星舰双回收</h1>
          <p>从同一处海岸，看两级火箭先后回到塔架。30 秒的多重曝光，记录跨越两天的飞行。</p>
        </div>
        <section className="f16-selection">
          <h2>选择航迹<span>实时 3D</span></h2>
          <div role="group" aria-label="航迹显示">
            {layers.map(([id,name]) => <button key={id} disabled={!ready} aria-pressed={id === layer}
              onClick={() => player.current?.layer(id)}>{name}</button>)}
          </div>
          <p>{layers.find(s => s[0] === layer)?.[2]}</p>
        </section>
        <section className="f16-cast">
          <h2>镜头里的模型<span>06</span></h2>
          <div>{cast.map(([id,label]) => <a key={id} href={'#models/'+id} title={'查看'+label}>
            <img src={'/models/thumbnails/'+id+'.webp'} alt="" loading="lazy" />
            <span>{label}<ArrowUpRight size={12} /></span>
          </a>)}</div>
        </section>
      </div>
    </div>
    <div className="mission-help f16-help"><span>空格 播放 / 暂停<span>·</span>← → 逐帧<span>·</span>按住 Shift 跳转 1 秒</span>
      <a href={sources[0][1]} target="_blank" rel="noreferrer">参考摄影 · Andrew McCarthy<ArrowUpRight size={14} /></a>
    </div>
    <Notes />
  </>
}
