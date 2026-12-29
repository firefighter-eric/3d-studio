import published from './published.json'
import { studies } from './studies'

export type BuildingId = keyof typeof studies
export type Shot = { label: string; eye: number[]; at: number[]; lens: number; frame: number[]; roll?: number; hide?: string[] }
export type Study = {
  name: string; english: string; place: string; author: string; about: string
  sizing: string; limits: string; aliases: string[]; sources: string[][]
  shots: Record<string, Shot>; sun?: number[]; city?: boolean; visitor: number[]
  shotGroups?: Record<string, string[]>
  /** Interpretive drawing layers excluded from the physical scale comparison. */
  metricHide?: string[]
  /** Finished exterior grade above the lowest point of a model with a basement. */
  grade?: number
  /** Underside of the exposed plinth when the exterior view hides a basement. */
  exteriorBase?: { layer: string; level: number }
  /** Water and its metre datum for a planar reflection in the single-model viewer. */
  reflectingPool?: { level: number; materials: string[] }
}
export function isBuilding(id: string): id is BuildingId {
  return Object.hasOwn(studies, id)
}
export const buildings = Object.keys(studies).filter(isBuilding)
export const study = (id: BuildingId): Study => studies[id]
export function shadowFloor(model: Study, hidden: string[] = []) {
  const base = model.exteriorBase
  if (!base) return 0
  // Detached passage diagrams have no ground to receive a shadow.
  if (hidden.includes(base.layer)) return null
  const mask = model.shots.hero.hide
  return mask?.length && mask.every(tag => hidden.includes(tag)) ? base.level : 0
}
export const envelope = (id: BuildingId) => published[id]
export const buildingPath = (id: BuildingId) => '/models/architecture/' + id
