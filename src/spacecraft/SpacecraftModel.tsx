import { useEffect, useLayoutEffect, useMemo } from 'react'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { spacecraftSpec, type SpacecraftId } from './specs'
import { applyInspectionPose } from './assemblies'
import { refineSpacecraftSurfaces } from './surfaces'
import { instanceEngines, instanceRigidParts } from './instances'

export function SpacecraftModel({ id, separated = false, stowed = false }: { id: SpacecraftId; separated?: boolean; stowed?: boolean }) {
  const { scene } = useManagedGLTF(`/models/${id}.glb`, undefined, { clone: false })
  const model = useMemo(() => {
    const clone = scene.clone(true)
    clone.traverse(object => { if ('isMesh' in object) { object.castShadow = true; object.receiveShadow = true } })
    if (separated || stowed) applyInspectionPose(clone, id, stowed)
    const dispose = refineSpacecraftSurfaces(clone, separated && !stowed)
    const spec = spacecraftSpec(id)
    // These models reuse more than engine meshes, including B3's skirt and weld strips.
    if (('flight' in spec && spec.flight === 16) || (id.startsWith('starship-sn') && 'fixed' in spec) || 'removableStand' in spec ||
        'lidRise' in spec || 'iceLayer' in spec || id === 'super-heavy-b3' || id === 'starship-mk2' ||
        id === 'starship-flight-10' || ('kind' in spec && spec.kind === 'satellite')) {
      return { clone, dispose, batchRigid: true }
    }
    const engines = instanceEngines(clone)
    return { clone, dispose: () => { engines.dispose(); dispose() }, batchRigid: false }
  }, [scene, id, separated, stowed])
  useLayoutEffect(() => {
    if (model.batchRigid) return instanceRigidParts(model.clone)
  }, [model])
  useEffect(() => model.dispose, [model])
  return <primitive object={model.clone} dispose={null} />
}
