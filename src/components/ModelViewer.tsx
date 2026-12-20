import { useEffect, useEffectEvent, useRef, useState, type ReactNode } from 'react'
import { Box, Glasses, Link2, Maximize2, Minimize2, X } from 'lucide-react'
import type { AssetId } from '../data/catalog'
import { modelViewHash, type ModelView } from '../data/navigation'
import { TriangleCount } from './TriangleCount'
import type { VRViewer } from './ModelStage'

interface Props {
  id: AssetId
  name: string
  triangles: number
  view: ModelView
  update: (changes: ModelView) => void
  vr: VRViewer | null
  canvas: ReactNode
  children: ReactNode
}

export function ModelViewer({ id, name, triangles, view, update, vr, canvas, children }: Props) {
  const root = useRef<HTMLDivElement>(null)
  const toggle = useRef<HTMLButtonElement>(null)
  const [requested, setRequested] = useState(false)
  const [inVR, setInVR] = useState(false)
  const [notice, setNotice] = useState('')
  const [manualLink, setManualLink] = useState(false)
  const link = location.origin + location.pathname + modelViewHash(id, { ...view, solo: true })
  const solo = !!view.solo
  const canFullscreen = document.fullscreenEnabled && !!HTMLElement.prototype.requestFullscreen
  const showExit = solo && (requested || !canFullscreen)

  useEffect(() => {
    if (!notice) return
    const timer = window.setTimeout(() => setNotice(''), 2800)
    return () => window.clearTimeout(timer)
  }, [notice])

  const leave = () => {
    setRequested(false)
    setNotice('')
    setManualLink(false)
    update({ solo: false })
    toggle.current?.focus({ preventScroll: true })
  }

  const enter = () => {
    // A shared link can open the edge-to-edge layout, but only a click may
    // request browser fullscreen. Keep the same canvas in both layouts.
    if (canFullscreen) {
      void root.current?.requestFullscreen().catch(() => setNotice('浏览器未允许系统全屏，已铺满网页'))
    }
    setRequested(true)
    update({ solo: true })
  }

  const exit = () => {
    if (document.fullscreenElement === root.current) {
      void document.exitFullscreen().catch(() => setNotice('请使用系统返回键或 Esc 退出全屏'))
    } else leave()
  }

  const onNativeExit = useEffectEvent(leave)
  useEffect(() => {
    const element = root.current!
    let wasFullscreen = document.fullscreenElement === element
    const changed = () => {
      const active = document.fullscreenElement === element
      if (wasFullscreen && !active) onNativeExit()
      wasFullscreen = active
    }
    document.addEventListener('fullscreenchange', changed)
    return () => document.removeEventListener('fullscreenchange', changed)
  }, [])

  const onEscape = useEffectEvent(() => {
    if (manualLink) setManualLink(false)
    else if (!document.fullscreenElement) leave()
  })
  useEffect(() => {
    const element = root.current!
    if (!solo) {
      if (document.fullscreenElement === element) void document.exitFullscreen().catch(() => {})
      return
    }
    let timer: number
    const wake = () => {
      element.removeAttribute('data-idle')
      window.clearTimeout(timer)
      timer = window.setTimeout(() => element.setAttribute('data-idle', ''), 3500)
    }
    const onKey = (event: KeyboardEvent) => {
      wake()
      if (event.key === 'Escape' && !event.defaultPrevented) onEscape()
    }
    wake()
    window.addEventListener('keydown', onKey)
    const activity = ['pointermove', 'pointerdown', 'wheel', 'focusin']
    for (const type of activity) element.addEventListener(type, wake, { passive: true, capture: true })
    return () => {
      window.clearTimeout(timer)
      element.removeAttribute('data-idle')
      window.removeEventListener('keydown', onKey)
      for (const type of activity) element.removeEventListener(type, wake, true)
    }
  }, [solo])

  const toggleVR = async () => {
    if (!vr) return
    if (inVR) return vr.exit()
    setInVR(true)
    try {
      await vr.enter()
    } catch {
      setNotice('无法进入 VR，请检查头显连接和浏览器的 VR 权限')
    } finally {
      setInVR(false)
    }
  }

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(link)
      setNotice('已复制单模型链接')
    } catch {
      setManualLink(true)
    }
  }

  return <div className="workspace-canvas model-viewer" ref={root} role="region" aria-label={name + '模型查看器'}>
    {canvas}
    <div className="viewer-header" data-vr={!!vr}>
      <div className="canvas-label">
        <Box size={15} aria-hidden="true" /><span className="viewer-name">{name}</span>
        {solo && <TriangleCount count={triangles} />}
      </div>
      <div className="viewer-actions">
        <button type="button" aria-label="复制单模型链接" title="复制单模型链接" onClick={copy}><Link2 size={17} /></button>
        {vr && <button type="button" onClick={toggleVR} title="摇杆左右旋转、上下缩放，按扳机重新居中">
          <Glasses size={17} aria-hidden="true" />{inVR ? '退出 VR' : '进入 VR'}
        </button>}
        <button type="button" ref={toggle} onClick={showExit ? exit : enter} title={showExit ? '退出全屏 (Esc)' : '全屏查看此模型'}>
          {showExit ? <><Minimize2 size={16} />退出全屏</> : <><Maximize2 size={16} />全屏</>}
        </button>
        {solo && !showExit && <button type="button" aria-label="返回模型详情" title="返回模型详情" onClick={exit}><X size={17} /></button>}
      </div>
    </div>
    {children}
    {notice && <div role="status" className="viewer-message">{notice}</div>}
    {manualLink && <div className="viewer-message">
      <input readOnly autoFocus aria-label="手动复制单模型链接" value={link} onFocus={event => event.target.select()} />
      <button type="button" aria-label="关闭链接" onClick={() => setManualLink(false)}><X size={16} /></button>
    </div>}
  </div>
}
