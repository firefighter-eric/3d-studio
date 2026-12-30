import { useLayoutEffect, useRef, type ReactNode } from 'react'
import { ChevronDown } from 'lucide-react'
import type { Study } from './specs'

interface Props {
  building: Pick<Study, 'shots' | 'shotGroups'>
  controls?: ReactNode
  active: string
  choose: (key: string) => void
}

export function BuildingShots({ building, active, choose, controls }: Props) {
  const track = useRef<HTMLDivElement>(null)
  const keys = Object.keys(building.shots)
  const option = (key: string) => <option value={key} key={key}>{building.shots[key].label}</option>

  useLayoutEffect(() => {
    const row = track.current!
    const selected = row.querySelector<HTMLButtonElement>('[aria-pressed=true]')
    if (!selected) return
    // Keep the active stop visible without scrolling the page or viewer.
    const reveal = () => {
      const left = selected.offsetLeft, right = left + selected.offsetWidth
      if (left < row.scrollLeft || right > row.scrollLeft + row.clientWidth) {
        row.scrollLeft = (left + right - row.clientWidth) / 2
      }
    }
    reveal()
    const observer = new ResizeObserver(reveal)
    observer.observe(row)
    return () => observer.disconnect()
  }, [active, building])

  return <div className="model-view-options building-shots" role="group" aria-label={controls ? "飞机观察位置" : "建筑观察位置"}>
    {controls}
    <label className="shot-picker">
      <span aria-hidden="true">全部机位</span><ChevronDown size={14} aria-hidden="true" />
      <select aria-label="全部机位" value={active} onChange={event => choose(event.target.value)}>
        {building.shotGroups
          ? Object.entries(building.shotGroups).map(([title, list]) =>
            <optgroup key={title} label={title}>{list.map(option)}</optgroup>)
          : keys.map(option)}
      </select>
    </label>
    <div ref={track} className="shot-track">
      {keys.map(key => <button key={key} type="button" aria-pressed={key === active}
        onClick={() => choose(key)}>{building.shots[key].label}</button>)}
    </div>
  </div>
}
