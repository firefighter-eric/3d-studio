import { useLayoutEffect, useRef, useState, useSyncExternalStore } from 'react'
import type { RefObject } from 'react'
import { ArrowUpRight, Box, Clapperboard, Gamepad2, Layers, PanelLeft, PanelLeftClose, PanelLeftOpen, X } from 'lucide-react'
import { modelFilterOptions } from '../data/model-library'
import type { ModelLibraryState } from '../data/model-library'
import { sections, tabLabels } from '../data/navigation'
import type { Route, Tab } from '../data/navigation'
import { OrbitLogo } from './Interface'
import { useViewPreference } from './useViewPreference'

const icons = { models: Box, scenes: Layers, animations: Clapperboard, games: Gamepad2 }
const tabs = Object.keys(tabLabels) as Tab[]
const groups = { brand: '品牌', type: '类型' }
type Group = keyof typeof groups
type DrawerRef = RefObject<HTMLDialogElement | null>
type FilterProps = { filters: ModelLibraryState; updateFilters: (filters: ModelLibraryState) => void }

const compact = matchMedia('(max-width: 639px)')
function onResize(notify: () => void) {
  compact.addEventListener('change', notify)
  return () => compact.removeEventListener('change', notify)
}

export function DrawerButton({ drawer }: { drawer: DrawerRef }) {
  return <button className="open-sidebar" aria-label="打开侧栏" aria-haspopup="dialog" aria-controls="studio-menu" onClick={() => drawer.current?.showModal()}>
    <PanelLeft size={21} aria-hidden="true" />
  </button>
}

function ModelFilters({ filters, updateFilters }: FilterProps) {
  const [group, setGroup] = useState<Group>(filters.type !== 'all' && filters.brand === 'all' ? 'type' : 'brand')
  const active = useRef<HTMLButtonElement>(null)
  const value = filters[group]
  const [all, ...options] = modelFilterOptions(filters, group)

  useLayoutEffect(() => {
    const button = active.current
    if (!button) return
    const drawer = button.closest('dialog')
    const reveal = () => button.scrollIntoView({ block: 'nearest' })
    reveal()
    drawer?.addEventListener('toggle', reveal)
    return () => drawer?.removeEventListener('toggle', reveal)
  }, [group, value])

  const optionButton = (option: typeof all) => (
    <button key={option.value} ref={option.value === value ? active : null}
      aria-pressed={option.value === value}
      onClick={() => updateFilters({ ...filters, [group]: option.value })}>
      <span>{option.label}</span><small>{option.count}</small>
    </button>
  )
  return <div className="sidebar-filters">
    <div className="segment-control" role="group" aria-label="筛选方式">
      {(['brand', 'type'] as const).map(key =>
        <button key={key} aria-pressed={group === key} onClick={() => setGroup(key)}>{groups[key]}</button>
      )}
    </div>
    <div className="sidebar-options" role="group" aria-label={`${groups[group]}筛选`}>
      {optionButton(all)}
      <div key={group} className="sidebar-list">{options.map(optionButton)}</div>
    </div>
  </div>
}

interface Props extends FilterProps {
  drawer: DrawerRef
  route: Route
  navigate: (tab: Tab, detail?: string) => void
}

export function StudioNavigation({ route, navigate, filters, updateFilters, drawer }: Props) {
  const [collapsed, setCollapsed] = useViewPreference('sidebar-collapsed')
  const narrow = useSyncExternalStore(onResize, () => compact.matches)
  const { tab, detail } = route
  const useDrawer = narrow || (tab === 'games' && !!detail)
  const rail = !useDrawer && collapsed
  const label = useDrawer ? '关闭侧栏' : rail ? '展开侧栏' : '收起侧栏'
  const ToggleIcon = useDrawer ? X : rail ? PanelLeftOpen : PanelLeftClose
  const go = (section: Tab, id?: string) => {
    drawer.current?.close()
    navigate(section, id)
  }
  const home = <button className="studio-home" aria-label="3D Studio 首页" onClick={() => go('models')}><OrbitLogo />3D Studio</button>
  const contents = <div className="sidebar-content">
    <div className="sidebar-header">
      {!rail && home}
      <button className="sidebar-toggle" aria-label={label} title={label}
        onClick={() => useDrawer ? drawer.current?.close() : setCollapsed(!collapsed)}>
        <ToggleIcon size={19} aria-hidden="true" />
      </button>
    </div>
    <nav aria-label="主导航" className="sidebar-nav">
      {tabs.map(key => {
        const Icon = icons[key]
        return <button key={key} aria-current={tab === key ? 'page' : undefined}
          aria-label={tabLabels[key]} title={rail ? tabLabels[key] : undefined} onClick={() => go(key)}>
          <Icon size={20} aria-hidden="true" />{!rail && tabLabels[key]}
        </button>
      })}
    </nav>
    {!rail && (tab === 'models'
      ? <ModelFilters filters={filters} updateFilters={next => { drawer.current?.close(); updateFilters(next) }} />
      : <div className="sidebar-options sidebar-shortcuts" role="group" aria-label={`${tabLabels[tab]}快捷入口`}>
          {sections[tab].map(item =>
            <button key={item.id} aria-current={item.id === detail ? 'page' : undefined} onClick={() => go(tab, item.id)}>
              <span>{item.name}</span><ArrowUpRight size={15} aria-hidden="true" />
            </button>
          )}
        </div>)}
  </div>

  if (!useDrawer) return <aside className="studio-sidebar" data-collapsed={rail} aria-label="工作室侧栏">{contents}</aside>
  return <>
    {detail && <header className="compact-header"><DrawerButton drawer={drawer} />{home}</header>}
    <dialog className="studio-drawer" id="studio-menu" ref={drawer} aria-label="工作室侧栏"
      onKeyDown={event => event.stopPropagation()}
      onClick={event => { if (event.target === event.currentTarget) event.currentTarget.close() }}>
      {contents}
    </dialog>
  </>
}
