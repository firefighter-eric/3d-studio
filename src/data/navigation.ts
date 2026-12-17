import { assets, games, scenes } from './catalog'

export const tabLabels = { models: '模型', scenes: '场景', animations: '动画', games: '游戏' }
export const sectionUnits = { scenes: '个场景', animations: '部动画', games: '款游戏' }
export type Tab = keyof typeof tabLabels
export type Route = { tab: Tab; detail?: string }

export const sections = {
  models: assets,
  scenes,
  animations: [
    { id: 'falcon-heavy-recovery', name: '猎鹰重型：双芯归来' },
    { id: 'starship-recovery', name: '星舰：发射与回收' },
  ],
  games,
}

export function readRoute(hash: string): Route {
  const [section, id] = hash.replace(/^#/, '').split('?')[0].split('/')
  const tab = Object.hasOwn(sections, section) ? section as Tab : 'models'
  return { tab, detail: sections[tab].find(item => item.id === id)?.id }
}

export function pageTitle({ tab, detail }: Route) {
  const name = detail && sections[tab].find(item => item.id === detail)?.name
  return [name, tabLabels[tab], '3D Studio'].filter(Boolean).join(' · ')
}
