import type { SpacecraftId, SpacecraftView } from './specs'

type Shot = { target: [number, number, number]; offset: [number, number, number] }

const standard = [['full', '全貌'], ['upper', '上面级'], ['engines', '发动机']] as const
export function inspectionViews(id: SpacecraftId): ReadonlyArray<readonly [SpacecraftView, string]> {
  if (id === 'falcon-9') return [...standard, ['fins', '栅格翼']]
  return standard
}

// All stacks are displayed 5.8 units tall, rotated -0.45 radians in the gallery.
export function spacecraftShot(id: SpacecraftId, view: SpacecraftView, separated: boolean,
  width: number, height: number): Shot {
  const fit = Math.max(1, .52 * height / width)
  const narrow = width < 590
  if (view === 'engines') {
    if (id === 'falcon-9') {
      const d = Math.max(narrow ? 1.28 : 1, .95 * height / width)
      return { target: [0, -2.848, 0], offset: [.19*d, -.81*d, .3*d] }
    }
    return { target: [0, -2.82, 0], offset: id === 'falcon-heavy'
      ? [0, separated ? -3.98 : -2.48, 1.6] : [.85, -1.38, 1.3] }
  }
  if (view === 'fins') {
    const az = Math.PI / 4 - .45, radius = 1.992 * 5.8 / 70
    const d = narrow ? .68 : .51
    return {
      target: [Math.sin(az)*radius, (41.98 / 70 - .5)*5.8, Math.cos(az)*radius],
      offset: [d*Math.sin(az + .43), .11*d, d*Math.cos(az + .43)],
    }
  }
  const ship = id === 'starship'
  if (view === 'upper') {
    const y = separated ? 2.35 : 1.75
    const factor = fit * (id === 'falcon-9' && separated ? narrow ? 1.48 : 1.16 : 1)
    return { target: [0, y, 0], offset: [(ship ? 3.2 : 2.2)*factor, 2.7*factor-y, (ship ? 3.9 : 4.5)*factor] }
  }
  const y = narrow ? separated ? .42 : .05 : separated ? -.2 : -.55
  const factor = fit * (separated ? narrow ? 1.6 : 1.4 : narrow ? 1.43 : 1.22)
  if (id === 'falcon-9') {
    const centered = width < 650
    const d = (separated ? 11.45 : 9.95) * (centered ? Math.max(1.24, height / Math.max(150, height-220)) : 1.21)
    return { target: [0, (separated ? .414 : 0) - (centered ? -.125 : .41), 0],
      offset: [.22*d, .063*d, .976*d] }
  }
  return { target: [0, y, 0], offset: [(ship ? 6.8 : 4.8)*factor, factor-y, (ship ? 8.6 : 10)*factor] }
}
