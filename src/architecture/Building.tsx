import { useFrame } from '@react-three/fiber'
import { useEffect, useLayoutEffect, useMemo } from 'react'
import type { Box3, Object3D } from 'three'
import { batchStudy } from '../components/batchStudy'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { buildingPath, study, type BuildingId } from './specs'
import { LakeReflection } from './LakeReflection'
import { spherePuckFinish } from './spherePuckFinish'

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
    {id === 'sphere-las-vegas' && bounds && <SpherePucks root={model.root} unlit={!!hidden?.includes('light')} />}
    {bounds && level != null && <LakeReflection root={model.root} level={level} water={pool?.materials ?? theatreWater} hidden={hidden} />}
  </>
}

function SpherePucks({ root, unlit }: { root: Object3D; unlit: boolean }) {
  const finish = useMemo(() => spherePuckFinish(root), [root])
  useEffect(() => finish.dispose, [finish])
  useFrame(({ camera, gl }) => finish.update(camera, gl.domElement.height, unlit || gl.xr.isPresenting))
  return null
}
