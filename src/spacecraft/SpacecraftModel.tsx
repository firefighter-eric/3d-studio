import { useEffect, useMemo } from 'react'
import { useManagedGLTF } from '../components/useManagedGLTF'
import type { SpacecraftId } from './specs'
import { applyInspectionPose } from './assemblies'
import { refineSpacecraftSurfaces } from './surfaces'
import { instanceEngines } from './instances'

export function SpacecraftModel({ id, separated = false }: { id: SpacecraftId; separated?: boolean }) {
  const { scene } = useManagedGLTF(`/models/${id}.glb`, undefined, { clone: false })
  const model = useMemo(() => {
    const clone = scene.clone(true)
    clone.traverse(object => { if ('isMesh' in object) { object.castShadow = true; object.receiveShadow = true } })
    if (separated) applyInspectionPose(clone, id)
    const dispose = refineSpacecraftSurfaces(clone)
    const engines = instanceEngines(clone)
    return { clone, dispose: () => { engines.dispose(); dispose() } }
  }, [scene, id, separated])
  useEffect(() => model.dispose, [model])
  return <primitive object={model.clone} dispose={null} />
}
