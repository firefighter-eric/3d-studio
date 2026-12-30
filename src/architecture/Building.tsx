import { useEffect, useLayoutEffect, useMemo } from 'react'
import type { Box3, Object3D } from 'three'
import { batchStudy } from '../components/batchStudy'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { buildingPath, study, type BuildingId } from './specs'
import { LakeReflection } from './LakeReflection'

export function batchBuilding(scene: Object3D) {
  return batchStudy(scene)
}

const theatreWater = ['Arc.lake-water', 'Arc.gallery-water'] as const

export function Building({ id, bounds, hidden }: { id: BuildingId; bounds?: Box3; hidden?: string[] }) {
  const { scene } = useManagedGLTF(buildingPath(id) + '.glb', '/vendor/draco/', { clone:false })
  const model = useMemo(() => batchBuilding(scene), [scene])
  useLayoutEffect(() => {
    bounds?.setFromObject(model.root)
  }, [bounds, model])
  useLayoutEffect(() => { model.setHidden(hidden) }, [model, hidden])
  useEffect(() => model.dispose, [model])
  const pool = study(id).reflectingPool
  const level = id === 'national-centre-performing-arts' ? study(id).grade : pool?.level
  return <>
    <primitive object={model.root} dispose={null} />
    {bounds && level != null && <LakeReflection root={model.root} level={level} water={pool?.materials ?? theatreWater} hidden={hidden} />}
  </>
}
