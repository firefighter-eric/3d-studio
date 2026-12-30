import type { Shot } from '../architecture/specs'
import published from './published.json'
import { studies } from './studies'

export type AircraftId = keyof typeof studies
export type AircraftStudy = {
  name: string; english: string; maker: string; category: string; aliases: string[]
  about: string; sizing: string; limits: string; sources: string[][]
  shots: Record<string, Shot>; shotGroups: Record<string, string[]>
  sun?: number[]; sunEnergy?: number
}
export function isAircraft(id: string): id is AircraftId {
  return Object.hasOwn(studies, id)
}
export const aircraft = Object.keys(studies).filter(isAircraft)
export const airframe = (id: AircraftId): AircraftStudy => studies[id]
export const airAsset = (id: AircraftId) => published[id]
export const aircraftPath = (id: AircraftId) => '/models/aviation/' + id
