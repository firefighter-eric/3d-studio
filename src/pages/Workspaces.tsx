import { isAircraft, airframe } from '../aviation/specs'
import { AircraftCanvas, AircraftDetails, MotionControls } from '../aviation/AircraftCanvas'
import type { Playback } from '../aviation/motion'
import { isBuilding, study } from '../architecture/specs'
import { BuildingCanvas, BuildingDetails } from '../architecture/BuildingCanvas'
import { BuildingShots } from '../architecture/BuildingShots'
import { comparisonHash, fromBase, measurable } from '../scale/links'
import { useRef, useState } from 'react'
import { ArrowRight, ArrowUpRight, Box, Check, Download, Layers, Moon, Plus, Sun, Trash2, Undo2 } from 'lucide-react'
import { assetById, baseInstances, MAX_ADDITIONS } from '../data/catalog'
import type { AssetId, SceneInstance } from '../data/catalog'
import { ModelCanvas, WorldCanvas } from '../components/StudioCanvas'
import type { VRViewer } from '../components/ModelStage'
import { ModelViewer } from '../components/ModelViewer'
import { cast as flight16Cast } from '../animation/flight16/credits'
import type { ModelView } from '../data/navigation'
import { TriangleCount } from '../components/TriangleCount'
import type { PhoneView, ViewActions } from '../components/StudioCanvas'
import { BackButton, InteractionHint, ModelSearch, SelectionButton, ViewToolbar } from '../components/Interface'
import { isCarId,carSpec } from '../racing/cars'
import { inspectionControl, inspectionPoseForView } from '../spacecraft/assemblies'
import { isSpacecraftId, spacecraftSpec } from '../spacecraft/specs'
import { inspectionViews } from '../spacecraft/views'
import type { SpacecraftView } from '../spacecraft/specs'
import spacecraftManifest from '../spacecraft/manifest.json'
import { isAppleProductId, appleProduct } from '../apple/specs'
import { AppleDetails } from '../apple/AppleDetails'
import { isGeForceProductId, isNvidiaProductId, nvidiaProduct } from '../nvidia/specs'
import { ProductDetails } from '../collection/Collection'
import { findProduct, isProduct, modelPath } from '../collection/products'
import { compatibleLenses } from '../collection/optics'
import { firViews, productViews, type ExhibitView } from '../collection/views'
import { isTesla } from '../tesla/products'
import { highlandViews, type HighlandView } from '../tesla/highland-views'
import { TeslaDetails } from '../tesla/Tesla'
import { NvidiaDetails, NvidiaSourceNote } from '../nvidia/NvidiaDetails'
import { isConsoleProductId, consoleProduct } from '../consoles/specs'
import { ConsoleDetails, ConsoleSourceNote } from '../consoles/ConsoleDetails'
import { isDjiId, djiProduct, djiFile, djiReference } from '../dji/specs'
import { DjiCanvas } from '../dji/DjiCanvas'
import { DEFAULT_MODEL_FILTERS, filterModels, libraryModelById, MODEL_BRANDS, MODEL_TYPES, MODEL_SOURCES } from '../data/model-library'

const phoneViews: ReadonlyArray<readonly [PhoneView, string]> = [['pair', '双机全貌'], ['reverse', '另一侧'], ['camera', '相机特写']]

interface ModelWorkspaceProps {
  id: AssetId
  modelView: ModelView
  updateModelView: (changes: ModelView) => void
  selected: boolean
  toggleSelection: () => void
  back: () => void
  play: () => void
  add: () => void
}

export function ModelWorkspace({ id, modelView, updateModelView, selected, toggleSelection, back, play, add }: ModelWorkspaceProps) {
  const asset = libraryModelById[id], actions = useRef<ViewActions>(null)
  const [vr, setVR] = useState<VRViewer | null>(null)
  const [inspectionShot, setInspectionShot] = useState('hero')
  const [playback, setPlayback] = useState<Playback>('rest')
  const inspection = isBuilding(id) ? study(id) : isAircraft(id) ? airframe(id) : null
  const car = isCarId(id) ? carSpec(id) : null
  const spacecraft = isSpacecraftId(id) ? spacecraftSpec(id) : null
  const apple = isAppleProductId(id) ? appleProduct(id) : null
  const nvidia = isNvidiaProductId(id) ? nvidiaProduct(id) : null
  const consoleItem = isConsoleProductId(id) ? consoleProduct(id) : null
  const dji = isDjiId(id) ? djiProduct(id) : null
  const control = spacecraft && inspectionControl(spacecraft.id)
  const modelInfo = isSpacecraftId(id) ? spacecraftManifest[id] : null
  const [autoRotate, setAutoRotate] = useState(false), [separated, setSeparated] = useState(false)
  const [view, setView] = useState<SpacecraftView>('full')
  const [productView, setProductView] = useState<ExhibitView>('hero')
  const [daylight, setDaylight] = useState(false)
  const fir = id === 'christmas-tree-5m'
  const { variant = 'default', lens } = modelView
  const lenses = isProduct(id) ? compatibleLenses(id) : []
  const [highlandView, setHighlandView] = useState<HighlandView>('front')
  const [phoneView, setPhoneView] = useState<PhoneView>('pair')
  const djiStudy = dji && djiReference(dji.slug)
  const djiInfo = dji ? djiFile(dji.id, variant) : null
  const download = djiInfo?.file ?? asset.download
  const triangles = (djiInfo?.triangles ?? asset.triangles) + (lens ? libraryModelById[lens].triangles : 0)
  return <>
    <div className="workspace-heading"><BackButton onClick={back}>返回模型库</BackButton><span>{MODEL_BRANDS[asset.brand]} / {MODEL_TYPES[asset.type]}</span></div>
    <section className="workspace-layout model-workspace">
      <ModelViewer id={id} name={asset.name} triangles={triangles} view={modelView} update={updateModelView} vr={vr}
        canvas={isAircraft(id)
          ? <AircraftCanvas id={id} shot={inspectionShot} playback={playback} rotate={autoRotate} actions={actions} onVRReady={setVR} />
          : isBuilding(id)
          ? <BuildingCanvas id={id} shot={inspectionShot} rotate={autoRotate} actions={actions} onVRReady={setVR} />
          : dji
          ? <DjiCanvas key={variant} id={dji.id} variant={variant} autoRotate={autoRotate} ref={actions} onVRReady={setVR} />
          : <ModelCanvas id={id} ref={actions} solo={modelView.solo} autoRotate={autoRotate} separated={separated} view={view}
              productView={productView} daylight={daylight} lens={lens} highlandView={highlandView} onVRReady={setVR}
              phoneView={id === 'apple-iphone-17-pro' ? phoneView : undefined} />}>
        {inspection && <BuildingShots building={inspection} active={inspectionShot}
          controls={isAircraft(id) && <MotionControls playback={playback} set={setPlayback} />} choose={key => {
          setAutoRotate(false)
          if (key === inspectionShot) actions.current?.reset()
          else setInspectionShot(key)
        }} />}
        {isProduct(id) && <div className="model-view-options" role="group" aria-label={fir ? '圣诞树灯光与观察位置' : '产品观察位置'}>
          {fir && <button className="fir-light" aria-label={daylight ? '切换到夜景' : '切换到日光'} onClick={() => setDaylight(on => !on)}>
            {daylight ? <Moon size={14} /> : <Sun size={14} />}{daylight ? '夜景' : '日光'}
          </button>}
          {(Object.entries(fir ? firViews : productViews) as [ExhibitView, string][]).map(([key, label]) =>
            <button key={key} aria-pressed={productView === key} onClick={() => {
              setAutoRotate(false)
              if (key === productView) actions.current?.reset()
              else setProductView(key)
            }}>{label}</button>)}
        </div>}
        {id === 'tesla-model-3' && <div className="model-view-options" role="group" aria-label="Model 3 观察位置">
          {(Object.keys(highlandViews) as HighlandView[]).map(key =>
            <button key={key} aria-pressed={highlandView === key} onClick={() => {
              setAutoRotate(false)
              if (key === highlandView) actions.current?.reset()
              else setHighlandView(key)
            }}>{highlandViews[key].label}</button>)}
        </div>}
        {spacecraft && <div className="model-view-options" role="group" aria-label="航天模型观察位置">{inspectionViews(spacecraft.id).map(([value, label]) => <button key={value} aria-pressed={view === value} onClick={() => {
          setAutoRotate(false)
          const pose = inspectionPoseForView(spacecraft.id, value)
          if (pose !== undefined) setSeparated(pose)
          setView(value)
        }}>{label}</button>)}</div>}
        {id === 'apple-iphone-17-pro' && <div className="model-view-options" role="group" aria-label="手机模型观察位置">{phoneViews.map(([value, label]) => <button key={value} aria-pressed={phoneView === value} onClick={() => { setAutoRotate(false); setPhoneView(value) }}>{label}</button>)}</div>}
        {dji && dji.variants.length > 1 && <div className="model-view-options" role="group" aria-label="产品模型构型">{dji.variants.map(item => <button key={item.key} aria-pressed={item.key === variant} onClick={() => { updateModelView({ variant: item.key }); setAutoRotate(false) }}>{item.label}</button>)}</div>}
        <ViewToolbar actions={actions} autoRotate={autoRotate} setAutoRotate={setAutoRotate} />
        <div className="workspace-hint"><InteractionHint pan={!!(inspection || isProduct(id) || isTesla(id) || dji || spacecraft || consoleItem || id === 'nvidia-b300-sxm' || (nvidia && isGeForceProductId(nvidia.id)))} /></div>
      </ModelViewer>
      <aside className="workspace-sidebar">
        <div className="sidebar-title"><span className="catalog-id">{MODEL_BRANDS[asset.brand]} · {MODEL_TYPES[asset.type]}</span><h1>{asset.name}</h1><p>{asset.description}</p></div>
        <div className="model-detail-source">
          <span className={`model-source ${asset.source}`}>{MODEL_SOURCES[asset.source]}</span>
          <span>{download ? 'GLB' : '实时生成'}</span>
          <span aria-live="polite" aria-atomic="true"><TriangleCount count={triangles} combined={!!lens} /></span>
        </div>
        {lenses.length > 0 && <div className="lens-picker" role="group" aria-label="镜头试装">
          <span>镜头试装</span>
          <button type="button" aria-pressed={!lens} onClick={() => { updateModelView({ lens: undefined }); setAutoRotate(false) }}>仅机身</button>
          {lenses.map(key => <button type="button" key={key} aria-pressed={key === lens}
            onClick={() => { updateModelView({ lens: key }); setAutoRotate(false) }}>{findProduct(key).name}</button>)}
          {lens && <a href={`#models/${lens}`}>查看镜头详情<ArrowUpRight size={13} /></a>}
        </div>}
        <div className="model-actions">
          <button className="button primary full-width" onClick={add}><Plus size={18} />{lens ? '将机身加入发射基地' : '加入发射基地'}</button>
          {measurable(id) && <a className="button secondary full-width" href={comparisonHash([id])}>真实比例对比<ArrowUpRight size={15}/></a>}
          {download && <a className="button secondary full-width" href={download} download={dji ? `${dji.slug}-${variant}.glb` : true}><Download size={17} />{dji && dji.variants.length > 1 ? '下载当前构型 GLB' : lens ? '下载机身 GLB' : '下载模型 GLB'}</a>}
          {lens && <a className="button secondary full-width" href={modelPath(lens) + '.glb'} download><Download size={17} />下载镜头 GLB</a>}
          <SelectionButton selected={selected} onClick={toggleSelection} label={asset.name} />
        </div>
        {!isTesla(id) && !isProduct(id) && <p className="detail-description">{asset.detail}</p>}
        {isAircraft(id) ? <AircraftDetails id={id} /> : isBuilding(id) ? <BuildingDetails id={id} /> : spacecraft ? <>
          <div className="spacecraft-features">{spacecraft.features.map(feature => <span key={feature}>{feature}</span>)}</div>
          <dl className="model-details spacecraft-details">
            <div><dt>构型</dt><dd>{spacecraft.configuration}</dd></div>
            {'sizeText' in spacecraft
              ? <div><dt>{spacecraft.sizeLabel}</dt><dd>{spacecraft.sizeText}</dd></div>
              : <div><dt>高度 / 直径</dt><dd>{spacecraft.height} m / {spacecraft.diameter} m</dd></div>}
            {'equipment' in spacecraft
              ? <div><dt>主要结构</dt><dd>{spacecraft.equipment}</dd></div>
              : 'solar' in spacecraft
              ? <div><dt>太阳翼</dt><dd>{spacecraft.solar}</dd></div>
              : <div><dt>发动机</dt><dd>{spacecraft.engines}</dd></div>}
            <div><dt>模型文件</dt><dd>GLB · {(modelInfo!.bytes / 1048576).toFixed(2)} MiB · 米制</dd></div>
          </dl>
          {control && <button className="button secondary full-width separation-button" aria-pressed={separated} onClick={() => { setSeparated(!separated); setView(!separated && spacecraft.id === 'starlink-darksat' ? 'coupling' : control.view); setAutoRotate(false) }}><Layers size={17} />{separated ? control.close : control.open}<span>{separated ? 'ON' : 'OFF'}</span></button>}
        </> : dji ? <>
          <div className="spacecraft-features">{dji.features.map(feature => <span key={feature}>{feature}</span>)}</div>
          <dl className="model-details"><div><dt>当前构型</dt><dd>{dji.variants.find(item => item.key === variant)?.label}</dd></div><div><dt>模型文件</dt><dd>GLB · {(djiInfo!.bytes / 1048576).toFixed(2)} MB</dd></div><div><dt>使用方式</dt><dd>环绕查看 · 场景组合</dd></div></dl>
        </> : isProduct(id) ? <ProductDetails id={id} /> : isTesla(id) ? <TeslaDetails id={id} /> : apple ? <AppleDetails id={apple.id} /> : nvidia ? <NvidiaDetails id={nvidia.id} /> : consoleItem ? <ConsoleDetails id={consoleItem.id} /> : <dl className="model-details"><div><dt>创作方式</dt><dd>{car ? '程序化建模 · GLB' : '原创设计'}</dd></div><div><dt>使用方式</dt><dd>查看 · 场景组合{id === 'rocket' || id === 'basalt' || car ? ' · 游戏' : ''}</dd></div></dl>}
        {id === 'starship' && <a className="button secondary full-width" href="#animations/starship-recovery">观看发射与回收<ArrowRight size={17} /></a>}
        {flight16Cast.some(([model]) => model === id) && <a className="button secondary full-width" href="#animations/starship-flight-16">观看第 16 飞双回收<ArrowRight size={17} /></a>}
        {id === 'falcon-heavy' && <a className="button secondary full-width" href="#animations/falcon-heavy-recovery">观看双助推器回收<ArrowRight size={17} /></a>}
        {car && <div className="formula-spec-list">{['极速', '加速', '操控'].map((name, i) => <div key={name}><span>{name}</span><div><i style={{ width: `${car.bars[i]}%` }} /></div></div>)}</div>}
        {(id === 'rocket' || id === 'basalt' || car) && <button className="button secondary full-width" onClick={play}>{car ? '驾驶赛车' : '玩游戏'}<ArrowRight size={18} /></button>}
        {inspection || isTesla(id) || isProduct(id) ? null : spacecraft ? <p className="sidebar-footnote">依公开资料制作的外观展示模型，局部细节为近似复原。<a href={spacecraft.source} target="_blank" rel="noreferrer">{spacecraft.sourceLabel}<ArrowUpRight size={11} /></a></p> : dji ? <p className="sidebar-footnote">{dji.quality === 'official' ? '来自 DJI 官网的展示模型，版权归 DJI。' : djiStudy ? djiStudy.reference : '依据 DJI 产品照片制作，外壳、接口与比例为近似复原，非官方 CAD。'} 真实比例对比使用默认构型。<a href={dji.source} target="_blank" rel="noreferrer">DJI 官方产品参考<ArrowUpRight size={11} /></a></p> : apple ? <p className="sidebar-footnote">来自 Apple 官网的 AR 展示模型，已转换为 GLB。下载保留米制；可在真实比例视图中比较。<a href={apple.source} target="_blank" rel="noreferrer">Apple 官方产品页面<ArrowUpRight size={11} /></a></p> : nvidia ? <NvidiaSourceNote id={nvidia.id} /> : consoleItem ? <ConsoleSourceNote id={consoleItem.id} /> : <p className="sidebar-footnote">拖动查看各个角度，双指捏合可缩放。工具栏也支持键盘操作。</p>}
      </aside>
    </section>
  </>
}

function SceneAssetPicker({ selected, toggleSelection, addSelected, full }: { selected: AssetId[]; toggleSelection: (id: AssetId) => void; addSelected: () => void; full: boolean }) {
  const [query, setQuery] = useState('')
  const list = useRef<HTMLDivElement>(null)
  const results = filterModels({ ...DEFAULT_MODEL_FILTERS, query })
  return <div className="scene-asset-picker">
    <ModelSearch label="搜索场景素材" placeholder="搜索模型、品牌或型号" value={query} onChange={value => {
      setQuery(value)
      if (list.current) list.current.scrollTop = 0
    }} />
    <div className="scene-asset-options" role="group" aria-label="可加入场景的模型" ref={list}>
      {results.map(model => <button key={model.id} type="button" aria-pressed={selected.includes(model.id)} onClick={() => toggleSelection(model.id)}>
        <span className="scene-asset-thumb" aria-hidden="true">
          {model.preview ? <img src={model.preview} alt="" width="40" height="34" loading="lazy" /> : <Box size={17} />}
        </span>
        <span className="scene-asset-name"><strong>{model.name}</strong><small>{MODEL_BRANDS[model.brand]} · {MODEL_TYPES[model.type]}</small><TriangleCount count={model.triangles} /></span>
        <span className="checkbox-mark" aria-hidden="true">{selected.includes(model.id) && <Check size={13} />}</span>
      </button>)}
      {!results.length && <p className="scene-asset-empty">没有找到匹配的模型。</p>}
    </div>
    <div className="scene-asset-footer">
      <p role="status">{results.length} 个匹配 · 已选 {selected.length} 个</p>
      <button className="button primary full-width" disabled={!selected.length || full} onClick={addSelected}><Plus size={18} />{full ? '新增空间已满' : '加入选中的模型'}</button>
    </div>
  </div>
}

export function SceneWorkspace({ additions, selected, toggleSelection, addSelected, undo, clear, back, goModels }: { additions: SceneInstance[]; selected: AssetId[]; toggleSelection: (id: AssetId) => void; addSelected: () => void; undo: () => void; clear: () => void; back: () => void; goModels: () => void }) {
  const actions = useRef<ViewActions>(null), [autoRotate, setAutoRotate] = useState(false)
  const instances = [...baseInstances, ...additions]
  const full = additions.length >= MAX_ADDITIONS
  return <>
    <div className="workspace-heading"><BackButton onClick={back}>返回场景</BackButton><a className="text-link" href={fromBase(additions.map(item => item.assetId))}>切换到真实比例<ArrowUpRight size={15}/></a></div>
    <section className="workspace-layout scene-workspace">
      <div className="workspace-canvas"><WorldCanvas instances={instances} ref={actions} autoRotate={autoRotate} /><div className="canvas-label"><Layers size={15} />静海发射基地</div><ViewToolbar actions={actions} autoRotate={autoRotate} setAutoRotate={setAutoRotate} /><div className="workspace-hint"><InteractionHint pan /></div><span className="instance-count">{instances.length} 个模型实例</span></div>
      <aside className="workspace-sidebar">
        <div className="sidebar-title"><h1>静海发射基地</h1><p>选择模型，加入这片空间。</p></div>
        <SceneAssetPicker selected={selected} toggleSelection={toggleSelection} addSelected={addSelected} full={full} />
        <p className="sidebar-footnote">新素材会依次排列在基地前方。最多新增 {MAX_ADDITIONS} 个实例，布局自动保存在本机。</p>
        <div className="scene-added-heading"><span>本次新增</span><strong>{additions.length} / {MAX_ADDITIONS}</strong></div>
        {additions.length > 0 ? <><ul className="added-list">{additions.map((instance, i) => <li key={instance.id}>
          <span>{assetById[instance.assetId].name}</span><small>{String(i + 1).padStart(2, '0')}</small>
          <TriangleCount count={libraryModelById[instance.assetId].triangles} />
        </li>)}</ul><div className="scene-edit-actions"><button onClick={undo}><Undo2 size={15} />撤销上一个</button><button onClick={clear}><Trash2 size={15} />清空新增</button></div></> : <p className="empty-note">还没有新增模型。</p>}
        <button className="text-link" onClick={goModels}>浏览全部模型<ArrowUpRight size={15} /></button>
      </aside>
    </section>
  </>
}
