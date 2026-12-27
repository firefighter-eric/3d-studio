import { useLayoutEffect, useState } from 'react'
import type { ReactNode } from 'react'
import { ArrowRight, ArrowUpRight, Boxes, ChevronDown, LayoutGrid, List, Search, SlidersHorizontal, X } from 'lucide-react'
import { comparisonIds, comparisonHash } from '../scale/links'
import { assetById } from '../data/catalog'
import type { AssetId } from '../data/catalog'
import { DEFAULT_MODEL_FILTERS, filterModels, modelFilterOptions, MODEL_BRANDS, MODEL_SORTS, MODEL_SOURCES, MODEL_TYPES } from '../data/model-library'
import type { ModelLibraryState } from '../data/model-library'
import { VisiblePreview } from '../components/VisiblePreview'
import { TriangleCount } from '../components/TriangleCount'
import { ModelSearch, PageHeading, SelectionButton } from '../components/Interface'
import { useViewPreference } from '../components/useViewPreference'

interface Props {
  menuButton: ReactNode
  selected: AssetId[]
  toggleSelection: (id: AssetId) => void
  viewModel: (id: AssetId) => void
  addSelected: () => void
  filters: ModelLibraryState
  updateFilters: (filters: ModelLibraryState) => void
  restoreFocus?: AssetId
}

export function ModelLibrary({ menuButton, selected, toggleSelection, viewModel, addSelected, filters, updateFilters, restoreFocus }: Props) {
  const [filtersOpen, setFiltersOpen] = useState(false)
  const [list, setList] = useViewPreference('model-list')
  const results = filterModels(filters)
  const change = (value: Partial<ModelLibraryState>) => updateFilters({ ...filters, ...value })
  const reset = () => updateFilters({ ...DEFAULT_MODEL_FILTERS })
  const { brand, type, source, sort } = filters
  const activeCount = [brand, type, source].filter(value => value !== 'all').length + Number(sort !== 'recommended')
  useLayoutEffect(() => {
    if (restoreFocus) document.getElementById(`view-${restoreFocus}`)?.focus({ preventScroll: true })
  }, [restoreFocus])
  return <div className="model-library">
    <header className="model-toolbar" data-expanded={filtersOpen}>
      <PageHeading title="模型库" count={`${results.length} 个模型`}>{menuButton}</PageHeading>
      <ModelSearch shortcut label="搜索全部模型" placeholder="搜索模型、品牌或型号" value={filters.query} onChange={query => change({ query })} />
      <button className="model-filter-toggle" aria-expanded={filtersOpen} aria-controls="model-advanced-filters" onClick={() => setFiltersOpen(open => !open)}>
        <SlidersHorizontal size={16} aria-hidden="true" />筛选{activeCount > 0 && ` (${activeCount})`}
      </button>
      <div id="model-advanced-filters" className="model-filter-row">
        {filtersOpen && (['brand', 'type'] as const).map(group =>
          <div className="compact-filter" key={group}>
            <select aria-label={group === 'brand' ? '模型品牌' : '模型类型'} value={filters[group]} onChange={event => change({ [group]: event.target.value })}>
              {modelFilterOptions(filters, group).map(({ value, label, count }) =>
                <option key={value} value={value}>{label}{value === 'all' ? '' : ` · ${count}`}</option>
              )}
            </select>
            <ChevronDown size={16} aria-hidden="true" />
          </div>
        )}
        <div>
          <select aria-label="模型来源" value={source} onChange={event => change({ source: event.target.value as ModelLibraryState['source'] })}>
            <option value="all">全部来源</option>
            {Object.entries(MODEL_SOURCES).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
          </select>
          <ChevronDown size={16} aria-hidden="true" />
        </div>
        <div>
          <select aria-label="模型排序" value={sort} onChange={event => change({ sort: event.target.value as ModelLibraryState['sort'] })}>
            {Object.entries(MODEL_SORTS).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
          </select>
          <ChevronDown size={16} aria-hidden="true" />
        </div>
      </div>
      <div className="model-views segment-control" role="group" aria-label="显示方式">
        <button aria-label="网格视图" title="网格视图" aria-pressed={!list} onClick={() => setList(false)}><LayoutGrid size={18} aria-hidden="true" /></button>
        <button aria-label="列表视图" title="列表视图" aria-pressed={list} onClick={() => setList(true)}><List size={19} aria-hidden="true" /></button>
      </div>
      {activeCount > 0 && <div className="model-applied" role="group" aria-label="当前筛选和排序">
        {brand !== 'all' && <button onClick={() => change({ brand: 'all' })}>{MODEL_BRANDS[brand]}<X size={14} /></button>}
        {type !== 'all' && <button onClick={() => change({ type: 'all' })}>{MODEL_TYPES[type]}<X size={14} /></button>}
        {source !== 'all' && <button onClick={() => change({ source: 'all' })}>{MODEL_SOURCES[source]}<X size={14} /></button>}
        {sort !== 'recommended' && <button onClick={() => change({ sort: 'recommended' })}>{MODEL_SORTS[sort]}<X size={14} /></button>}
        <button className="model-clear-filters" onClick={reset}>清除筛选</button>
      </div>}
    </header>
    <div className={list ? 'model-list' : 'model-grid'}>{results.map(model => {
      const checked = selected.includes(model.id)
      return <article className={`model-card ${checked ? 'is-selected' : ''}`} data-model-id={model.id} key={model.id}>
        <div className="model-card-preview">
          {model.preview ? <img src={model.preview} alt={`${model.name}三维模型预览`} width="600" height="450" loading="lazy" decoding="async" /> : <VisiblePreview id={model.id} alt={`${model.name}三维模型预览`} />}
        </div>
        <div className="model-card-copy">
          <h2><button id={`view-${model.id}`} aria-label={`查看${model.name}`} onClick={() => viewModel(model.id)}>
            {model.name}<ArrowUpRight size={17} aria-hidden="true" />
          </button></h2>
          <div className="model-card-meta">
            <span>{MODEL_BRANDS[model.brand]} · {MODEL_TYPES[model.type]}</span>
            <span className="model-card-source">{MODEL_SOURCES[model.source]}</span>
            <TriangleCount count={model.triangles} />
          </div>
          {(list || results.length === 1) && <p>{model.description}</p>}
        </div>
        <SelectionButton compact selected={checked} onClick={() => toggleSelection(model.id)} label={model.name} />
      </article>
    })}</div>
    {!results.length && <div className="model-empty"><Search size={30} /><h2>没有找到匹配的模型</h2><p>试试其他名称，或调整品牌、类型和来源。</p><button className="button secondary" onClick={reset}>查看全部模型<ArrowRight size={17} /></button></div>}
    {selected.length > 0 && <div className="selection-tray"><div><Boxes size={20} /><span>已选择 <strong>{selected.length}</strong> 个模型</span><span className="selected-names">{selected.map(id => assetById[id].name).join('、')}</span></div>
      {comparisonIds(selected).length > 0 && <a className="compare-selection" href={comparisonHash(selected)}>
        真实比例{comparisonIds(selected).length !== selected.length && ' (' + comparisonIds(selected).length + ')'}
      </a>}
      <button className="button primary" onClick={addSelected}>加入发射基地<ArrowRight size={17} /></button></div>}
    <p className="model-library-note">官网展示模型保留来源信息。外观重建模型依据公开资料制作，局部细节近似。</p>
  </div>
}
