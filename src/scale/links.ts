import { assetById, MAX_ADDITIONS, type AssetId } from '../data/catalog'

// The orbit graphic represents Earth at 1:1,000,000. The four moonbase
// props have no physical spec. Neither is a metre-scale exhibit.
const excluded = new Set(['flight16-earth', 'rocket', 'launchpad', 'basalt', 'antenna'])
export const measurable = (id: string): id is AssetId => Object.hasOwn(assetById, id) && !excluded.has(id)
export const samples: AssetId[] = ['unitree-g1', 'tesla-model-3']
export function comparisonIds(ids: readonly string[]) {
  return ids.filter(measurable).slice(0, MAX_ADDITIONS)
}

export function comparisonHash(ids: readonly string[], figure = true) {
  return '#scenes/moonbase?scale=real&models=' + comparisonIds(ids).join(',') + (figure ? '' : '&figure=0')
}

export function fromBase(ids: readonly string[]) {
  const metric = comparisonIds(ids)
  return comparisonHash(ids.length ? metric : samples)
}
