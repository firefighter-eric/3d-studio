import type { Shot } from '../architecture/specs'
import published from './published.json'
import { studies } from './studies'

export type AircraftId = keyof typeof studies
export type AircraftStudy = {
  name: string; english: string; maker: string; category: string; aliases: string[]
  about: string; sizing: string; limits: string; sources: string[][]
  shots: Record<string, Shot>; shotGroups: Record<string, string[]>
  /** View name to the unique moving part carrying its focal point. */
  follow?: Record<string, string>
  sun?: number[]; sunEnergy?: number
}
const motionLabels: Record<string,string> = {
  fan:'风扇', liftFan:'升力风扇盖板与辅助舱门', propeller:'螺旋桨', rotor:'旋翼', rise:'整机抬升', sweep:'机翼后掠', tilt:'短舱倾转', canopy:'座舱盖',
  flap:'襟翼', brake:'减速板', gear:'起落架', rudder:'方向舵', hatch:'舱门', elevator:'升降舵',
  aileron:'副翼', nozzle:'喷口', visor:'风挡罩', nose:'机头', lift:'登机梯', leadingEdge:'前缘增升面',
}

// The same animation channel may drive a canard, an elevon or an
// all-moving tail. Name the surface being displayed on this airframe.
const specificLabels: Partial<Record<AircraftId, Record<string, string>>> = {
  'chengdu-j-20': { elevator:'鸭翼', rudder:'全动垂尾' },
  'lockheed-sr-71a': { elevator:'内侧升降副翼', aileron:'外侧升降副翼', rudder:'双垂尾' },
  'boeing-747-8i': { brake:'扰流板' },
  'northrop-b-2a': { elevator:'内侧升降副翼与尾板', aileron:'外侧升降副翼', hatch:'辅助进气门' },
  'lockheed-f-22a': { elevator:'全动平尾' },
  concorde: { elevator:'内侧升降副翼', aileron:'外侧升降副翼', visor:'遮风罩', nose:'下垂机鼻' },
  'grumman-f-14d': { elevator:'全动平尾' },
  'xian-y-20': { flap:'缝翼与襟翼', hatch:'货舱尾门与平台', brake:'扰流板' },
  'sukhoi-su-57': { elevator:'全动平尾', rudder:'全动垂尾', leadingEdge:'可动边条与前缘翼面', nozzle:'矢量喷口' },
  'avic-ag600': { hatch:'投水舱门' },
  'north-american-p-51d': { hatch:'轮舱内门与着陆灯' },
  'shenyang-j-35a': { elevator:'全动平尾' },
  'airbus-belugaxl': { hatch:'主货舱门与举升臂', lift:'登机梯与扶手' },
  'bell-boeing-v-22': { hatch:'装卸坡道与支杆', gear:'起落架与轮舱门' },
  'lockheed-f-35b': { fan:'升力风扇转子', flap:'襟副翼', elevator:'全动平尾', hatch:'机腹舱门', nozzle:'下转喷口与护罩' },
}
export function motionLabel(id: AircraftId, key: string) {
  return specificLabels[id]?.[key] ?? motionLabels[key]
}

export function isAircraft(id: string): id is AircraftId {
  return Object.hasOwn(studies, id)
}
export const aircraft = Object.keys(studies).filter(isAircraft)
export const airframe = (id: AircraftId): AircraftStudy => studies[id]
export const airAsset = (id: AircraftId) => published[id]
export const aircraftPath = (id: AircraftId) => '/models/aviation/' + id
