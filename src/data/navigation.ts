import { comparisonIds, samples } from '../scale/links'
import { assets, games, scenes } from './catalog'
import type { AssetId } from './catalog'
import { isProduct } from '../collection/products'
import { compatibleLenses, type LensId } from '../collection/optics'
import { djiProduct, isDjiId } from '../dji/specs'

export const tabLabels = { models: '模型', scenes: '场景', animations: '动画', games: '游戏' }
export const sectionUnits = { scenes: '个场景', animations: '部动画', games: '款游戏' }
export type Tab = keyof typeof tabLabels
export type ModelView = { solo?: boolean; lens?: LensId; variant?: string }
export type Route = { tab: Tab; detail?: string; modelView?: ModelView; comparison?: { ids: AssetId[]; figure: boolean } }

export const sections = {
  models: assets,
  scenes,
  animations: [
    { id: 'starship-flight-16', name: '星舰双回收 · 第 16 飞' },
    { id: 'falcon-heavy-recovery', name: '猎鹰重型：双芯归来' },
    { id: 'starship-recovery', name: '星舰：发射与回收' },
  ],
  games,
}

export function readRoute(hash: string): Route {
  const [path, query] = hash.replace(/^#/, '').split('?')
  const [section, id] = path.split('/')
  const tab = Object.hasOwn(sections, section) ? section as Tab : 'models'
  const detail = sections[tab].find(item => item.id === id)?.id
  if (tab === 'scenes' && detail === 'moonbase' && query) {
    const params = new URLSearchParams(query)
    if (params.get('scale') === 'real') {
      const ids = comparisonIds(params.get('models')?.split(',') ?? samples)
      return { tab, detail, comparison: { ids, figure: params.get('figure') !== '0' || !ids.length } }
    }
  }
  if (tab === 'models' && detail && query) {
    const params = new URLSearchParams(query)
    const modelView: ModelView = {}
    if (params.get('solo') === '1') modelView.solo = true
    const variant = params.get('variant')
    if (variant && variant !== 'default' && isDjiId(id) && djiProduct(id).variants.some(item => item.key === variant)) {
      modelView.variant = variant
    }
    const lens = isProduct(id) && compatibleLenses(id).find(key => key === params.get('lens'))
    if (lens) modelView.lens = lens
    if (Object.keys(modelView).length) return { tab, detail, modelView }
  }
  return { tab, detail }
}

export function modelViewHash(id: AssetId, { solo, variant, lens }: ModelView) {
  const params = new URLSearchParams()
  if (solo) params.set('solo', '1')
  if (variant && variant !== 'default') params.set('variant', variant)
  if (lens) params.set('lens', lens)
  return `#models/${id}${params.size ? `?${params}` : ''}`
}

export function pageTitle({ tab, detail, comparison }: Route) {
  if (comparison) return '真实比例 · 场景 · 3D Studio'
  const name = detail && sections[tab].find(item => item.id === detail)?.name
  return [name, tabLabels[tab], '3D Studio'].filter(Boolean).join(' · ')
}
