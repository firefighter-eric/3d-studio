import { ArrowLeft, ArrowUpRight, Check, Mouse, MoveUpRight, RotateCcw, RotateCw, Search, X, ZoomIn, ZoomOut } from 'lucide-react'
import { useEffect, useRef } from 'react'
import type { ReactNode, RefObject } from 'react'
import type { ViewActions } from './StudioCanvas'

export function OrbitLogo() { return <svg viewBox="0 0 40 32" fill="none" aria-hidden="true"><ellipse cx="20" cy="16" rx="18" ry="7.2" transform="rotate(-30 20 16)" stroke="currentColor" strokeWidth="1.5" /><ellipse cx="20" cy="16" rx="17" ry="7.5" transform="rotate(28 20 16)" stroke="currentColor" strokeOpacity=".42" strokeWidth="1.35" /><circle cx="20" cy="16" r="3" fill="currentColor" /></svg> }
export function PageHeading({ title, count, children }: { title: string; count: string; children: ReactNode }) {
  return <div className="page-heading">
    {children}
    <h1>{title}</h1>
    <span role="status">{count}</span>
  </div>
}
export function SelectionButton({ selected, onClick, label, compact = false }: { selected: boolean; onClick: () => void; label: string; compact?: boolean }) {
  return <button type="button" className={`selection-control ${compact ? 'compact' : ''} ${selected ? 'selected' : ''}`} onClick={onClick} aria-pressed={selected} aria-label={compact ? `${selected ? '取消选择' : '选择'}${label}` : `${selected ? '已加入待选列表' : '加入待选列表'}：${label}`}>
    <span className="checkbox-mark" aria-hidden="true">{selected && <Check size={14} strokeWidth={2.5} />}</span>
    {!compact && <span>{selected ? '已加入待选列表' : '加入待选列表'}</span>}
  </button>
}
export function ModelSearch({ label, placeholder, value, onChange, shortcut }: { shortcut?: boolean; label: string; placeholder: string; value: string; onChange: (value: string) => void }) {
  const input = useRef<HTMLInputElement>(null)
  useEffect(() => {
    if (!shortcut) return
    const focusSearch = (event: KeyboardEvent) => {
      if (event.key !== '/' || event.ctrlKey || event.metaKey || event.altKey || event.isComposing || event.defaultPrevented) return
      if (event.target instanceof Element && event.target.closest('input, textarea, select, [contenteditable], dialog')) return
      event.preventDefault()
      input.current?.focus({ preventScroll: true })
      input.current?.select()
    }
    window.addEventListener('keydown', focusSearch)
    return () => window.removeEventListener('keydown', focusSearch)
  }, [shortcut])
  return <div className="model-search">
    <Search size={19} aria-hidden="true" />
    <input ref={input} type="search" aria-keyshortcuts={shortcut ? '/' : undefined} aria-label={label} placeholder={placeholder} value={value} onChange={event => onChange(event.target.value)} />
    {shortcut && !value && <kbd aria-hidden="true">/</kbd>}
    {value && <button type="button" aria-label="清除搜索" onClick={() => { onChange(''); input.current?.focus() }}><X size={16} aria-hidden="true" /></button>}
  </div>
}
export function BackButton({ children, onClick }: { children: ReactNode; onClick: () => void }) { return <button className="back-button" onClick={onClick}><ArrowLeft size={16} />{children}</button> }
export function InteractionHint({ pan = false }: { pan?: boolean }) {
  return <span className="interaction-hint">
    <Mouse size={16} aria-hidden="true" />
    <span className="pointer-hint">{pan ? '拖动环绕 · 右键平移 · 滚轮缩放' : '拖动环绕 · 滚轮缩放'}</span>
    <span className="touch-hint">{pan ? '单指环绕 · 双指平移或捏合缩放' : '单指环绕 · 双指捏合缩放'}</span>
  </span>
}
export function ViewToolbar({ actions, autoRotate, setAutoRotate }: { actions: RefObject<ViewActions | null>; autoRotate: boolean; setAutoRotate: (value: boolean) => void }) {
  return <div className="view-toolbar" role="toolbar" aria-label="三维视角控制">
    <button aria-label="放大" title="放大" onClick={() => actions.current?.zoom(1)}><ZoomIn size={18} /></button>
    <button aria-label="缩小" title="缩小" onClick={() => actions.current?.zoom(-1)}><ZoomOut size={18} /></button>
    <span className="toolbar-divider" />
    <button aria-label="向右旋转" title="向右旋转" onClick={() => actions.current?.rotate(1)}><MoveUpRight size={18} /></button>
    <button aria-label="自动旋转" title="自动旋转" aria-pressed={autoRotate} className={autoRotate ? 'active' : ''} onClick={() => setAutoRotate(!autoRotate)}><RotateCw size={18} /></button>
    <button aria-label="恢复视角" title="恢复视角" onClick={() => { setAutoRotate(false); actions.current?.reset() }}><RotateCcw size={18} /></button>
  </div>
}
export function ModelLink({ onClick, children = '查看模型' }: { onClick: () => void; children?: ReactNode }) { return <button className="text-link" onClick={onClick}>{children}<ArrowUpRight size={17} /></button> }
