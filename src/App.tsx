import { lazy, Suspense, useEffect, useLayoutEffect, useRef, useState } from 'react'
import { Check, X } from 'lucide-react'
import { createInstances, MAX_ADDITIONS, readAdditions, saveAdditions } from './data/catalog'
import type { AssetId, SceneInstance } from './data/catalog'
import { PageHeading } from './components/Interface'
import { DrawerButton, StudioNavigation } from './components/StudioNavigation'
import { modelViewHash, pageTitle, readRoute, sections, sectionUnits, tabLabels } from './data/navigation'
import type { ModelView, Tab } from './data/navigation'
import { ModelLibrary } from './pages/ModelLibrary'
import { modelLibraryHash, readModelFilters } from './data/model-library'
import type { ModelLibraryState } from './data/model-library'
import { isCarId } from './racing/cars'
import type { CarId } from './racing/cars'

const Animations = lazy(() => import('./pages/Animations'))
const ModelWorkspace = lazy(() => import('./pages/Workspaces').then(m => ({ default: m.ModelWorkspace })))
const Comparison = lazy(() => import('./scale/Comparison'))
const SceneWorkspace = lazy(() => import('./pages/Workspaces').then(m => ({ default: m.SceneWorkspace })))
const SceneLibrary = lazy(() => import('./pages/Libraries').then(m => ({ default: m.SceneLibrary })))
const GameLibrary = lazy(() => import('./pages/Libraries').then(m => ({ default: m.GameLibrary })))
const FlightGame = lazy(() => import('./pages/FlightGame').then(m => ({ default: m.FlightGame })))
const RacingGame = lazy(() => import('./pages/RacingGame').then(m => ({ default: m.RacingGame })))
export default function App() {
  const [route, setRoute] = useState(() => readRoute(location.hash)), [selected, setSelected] = useState<AssetId[]>([])
  const [modelFilters, setModelFilters] = useState(() => readModelFilters(location.hash))
  const drawer = useRef<HTMLDialogElement>(null)
  const pane = useRef<HTMLDivElement>(null)
  const modelScroll = useRef(0), lastViewedModel = useRef<AssetId | undefined>(undefined)
  const detailScroll = useRef<{ id: string; top: number } | null>(null)
  const [raceCar,setRaceCar]=useState<CarId|undefined>()
  const [additions, setAdditions] = useState<SceneInstance[]>(readAdditions), [toast, setToast] = useState('')
  const toastTimer = useRef<ReturnType<typeof setTimeout> | null>(null)
  useEffect(() => {
    const previousRestoration = history.scrollRestoration
    history.scrollRestoration = 'manual'
    const onHash = () => {
      drawer.current?.close()
      const nextRoute = readRoute(location.hash)
      if (nextRoute.tab === 'models' && !nextRoute.detail) setModelFilters(readModelFilters(location.hash))
      setRoute(nextRoute)
    }
    window.addEventListener('hashchange', onHash)
    return () => { window.removeEventListener('hashchange', onHash); history.scrollRestoration = previousRestoration }
  }, [])
  const inLibrary = route.tab === 'models' && !route.detail
  useLayoutEffect(() => {
    const saved = detailScroll.current
    const returning = saved && saved.id === route.detail && !route.modelView?.solo
    if (pane.current) pane.current.scrollTop = inLibrary ? modelScroll.current : returning ? saved.top : 0
    if (!route.modelView?.solo || saved?.id !== route.detail) detailScroll.current = null
  }, [route.tab, route.detail, route.modelView?.solo, !!route.comparison, inLibrary])
  useEffect(() => {
    if (route.detail && (route.tab === 'games' || route.tab === 'animations')) return
    // Give native scrolling a target until the user focuses a specific control.
    const focusContent = (event: KeyboardEvent) => {
      if (event.target !== document.body || event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey) return
      if (['PageDown', 'PageUp', 'Home', 'End', 'ArrowDown', 'ArrowUp', ' '].includes(event.key)) {
        document.getElementById('main-content')?.focus({ preventScroll: true })
      }
    }
    window.addEventListener('keydown', focusContent)
    return () => window.removeEventListener('keydown', focusContent)
  }, [route])
  useEffect(() => { document.title = pageTitle(route) }, [route])
  useEffect(() => { saveAdditions(additions) }, [additions])
  useEffect(() => () => { if (toastTimer.current) clearTimeout(toastTimer.current) }, [])
  const navigate = (tab: Tab, detail?: string) => {
    if (inLibrary && pane.current) modelScroll.current = pane.current.scrollTop
    const hash = tab === 'models' && !detail ? modelLibraryHash(modelFilters) : `#${tab}${detail ? `/${detail}` : ''}`
    if (location.hash !== hash) location.hash = hash
    else setRoute({ tab, detail })
  }
  const updateModelFilters = (filters: ModelLibraryState) => {
    setModelFilters(filters)
    modelScroll.current = 0
    lastViewedModel.current = undefined
    if (route.detail) {
      location.hash = modelLibraryHash(filters)
    } else {
      history.replaceState(history.state, '', modelLibraryHash(filters))
      if (pane.current) pane.current.scrollTop = 0
    }
  }
  const updateModelView = (changes: ModelView) => {
    // A delayed fullscreenchange must never replace a navigation to another page.
    if (!route.detail || readRoute(location.hash).detail !== route.detail) return
    if (changes.solo && !route.modelView?.solo) detailScroll.current = { id: route.detail, top: pane.current?.scrollTop ?? 0 }
    const hash = modelViewHash(route.detail as AssetId, { ...route.modelView, ...changes })
    history.replaceState(history.state, '', hash)
    setRoute(readRoute(hash))
  }
  const notify = (message: string) => { if (toastTimer.current) clearTimeout(toastTimer.current); setToast(message); toastTimer.current = setTimeout(() => setToast(''), 3800) }
  const toggleSelection = (id: AssetId) => setSelected(current => current.includes(id) ? current.filter(value => value !== id) : [...current, id])
  const addAssets = (ids = selected) => {
    const created = createInstances(ids, additions)
    if (!created.length) { notify(additions.length >= MAX_ADDITIONS ? '新增空间已满，可以撤销或清空新增模型。' : '先选择一件模型，再加入场景。'); return }
    setAdditions([...additions, ...created]); setSelected([]); navigate('scenes', 'moonbase'); notify(`已将 ${created.length} 个模型加入发射基地${created.length < ids.length ? '，新增空间已满' : ''}。`)
  }
  const play = () => navigate('games', 'starflight'), viewModel = (id: AssetId) => { lastViewedModel.current = id; navigate('models', id) }
  const playRace = (car?:CarId)=>{setRaceCar(car);navigate('games','azure-circuit')}
  const menuButton = <DrawerButton drawer={drawer} />
  return <div data-solo={route.modelView?.solo} className={`app-shell ${route.tab === 'games' && route.detail ? route.detail==='azure-circuit'?'racing-route':'combat-route' : ''}`}>
    <a href="#main-content" className="skip-link" onClick={event => { event.preventDefault(); document.getElementById('main-content')?.focus() }}>跳到主要内容</a>
    <StudioNavigation route={route} navigate={navigate} filters={modelFilters} updateFilters={updateModelFilters} drawer={drawer} />
    <div className="studio-pane" ref={pane} onScroll={event => {
      if (inLibrary) modelScroll.current = event.currentTarget.scrollTop
    }}>
      <main id="main-content" tabIndex={-1} className={`main-content ${route.detail ? 'detail-main' : ''}`}>
        {route.tab !== 'models' && !route.detail && (
          <PageHeading title={`${tabLabels[route.tab]}库`} count={`${sections[route.tab].length} ${sectionUnits[route.tab]}`}>{menuButton}</PageHeading>
        )}
        {route.tab === 'models' && !route.detail && <ModelLibrary menuButton={menuButton} selected={selected} toggleSelection={toggleSelection} viewModel={viewModel} addSelected={() => addAssets()} filters={modelFilters} updateFilters={updateModelFilters} restoreFocus={lastViewedModel.current} />}
        <Suspense fallback={<p className="route-loading" role="status"><span />正在加载模块…</p>}>
          {route.tab === 'models' && route.detail && <ModelWorkspace key={route.detail} id={route.detail as AssetId}
            modelView={route.modelView ?? {}} updateModelView={updateModelView}
            selected={selected.includes(route.detail as AssetId)} toggleSelection={() => toggleSelection(route.detail as AssetId)} back={() => navigate('models')} play={()=>isCarId(route.detail!)?playRace(route.detail! as CarId):play()} add={() => addAssets([route.detail as AssetId])} />}
          {route.tab === 'scenes' && !route.detail && <SceneLibrary additions={additions} enter={() => navigate('scenes', 'moonbase')} goModels={() => navigate('models')} />}
          {route.tab === 'scenes' && route.comparison && <Comparison {...route.comparison} />}
          {route.tab === 'scenes' && route.detail && !route.comparison && <SceneWorkspace additions={additions} selected={selected} toggleSelection={toggleSelection} addSelected={() => addAssets()} undo={() => { setAdditions(current => current.slice(0, -1)); notify('已撤销最后加入的模型。') }} clear={() => { setAdditions([]); notify('已清空新增模型，基地初始布局已保留。') }} back={() => navigate('scenes')} goModels={() => navigate('models')} />}
          {route.tab === 'games' && !route.detail && <GameLibrary playGame={play} playRace={()=>playRace()} viewModel={viewModel} />}
          {route.tab === 'animations' && <Animations detail={route.detail} enter={detail => navigate('animations', detail)} back={() => navigate('animations')} />}
          {route.tab === 'games' && route.detail==='starflight' && <FlightGame back={() => navigate('games')} viewModel={() => viewModel('rocket')} />}
          {route.tab === 'games' && route.detail==='azure-circuit' && <RacingGame back={()=>navigate('games')} viewModel={viewModel} initialCar={raceCar}/>}
        </Suspense>
      </main>
      <footer className="site-footer"><span>3D Studio</span><span>让想象，成为可以触碰的世界。</span></footer>
    </div>
    {toast && <div className="toast" role="status"><Check size={18} /><span>{toast}</span><button aria-label="关闭提示" onClick={() => setToast('')}><X size={15} /></button></div>}
  </div>
}
