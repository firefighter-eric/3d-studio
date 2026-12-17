import { useEffect, useMemo } from 'react'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { canSeparate, spacecraftSpec, type SpacecraftId } from './specs'
import { refineSpacecraftSurfaces } from './surfaces'
import { instanceEngines } from './instances'

export function SpacecraftModel({ id, separated = false }: { id: SpacecraftId; separated?: boolean }) {
  const { scene } = useManagedGLTF(`/models/${id}.glb`, undefined, { clone: false })
  const model = useMemo(() => {
    const clone = scene.clone(true)
    clone.traverse(object => { if ('isMesh' in object) { object.castShadow = true; object.receiveShadow = true } })
    if (separated && canSeparate(id)) {
      if (id === 'starship') {
        clone.getObjectByName('hotstage')!.position.y += 5
        clone.getObjectByName('ship')!.position.y += 13
      } else if (id === 'falcon-9-v1-0' || id === 'falcon-9-air-dragon') {
        clone.getObjectByName('second-stage')!.position.y += id === 'falcon-9-air-dragon' ? 5.4 : 5.3
        clone.getObjectByName('dragon')!.position.y += 7.05
        clone.getObjectByName('dragon-capsule')!.position.y += 1.08
        clone.getObjectByName('nose-cover')!.position.y += 2.16
      } else {
        if (id === 'falcon-heavy' || id === 'falcon-9-s5' || id === 'falcon-9-s9') {
          clone.getObjectByName('side-booster-left')!.position.x -= 6
          clone.getObjectByName('side-booster-right')!.position.x += 6
        }
        // Give the short air-launch vehicle's upper bell enough clearance.
        const scale = id === 'falcon-9-air' ? .9 : spacecraftSpec(id).height / 70
        clone.getObjectByName('second-stage')!.position.y += 6 * scale
        for (const [name, x] of [['fairing-left', 4.5], ['fairing-right', -4.5]] as const) {
          const fairing = clone.getObjectByName(name)!
          fairing.position.x += x * scale
          fairing.position.y += 10 * scale
        }
      }
    }
    const dispose = refineSpacecraftSurfaces(clone)
    const engines = instanceEngines(clone)
    return { clone, dispose: () => { engines.dispose(); dispose() } }
  }, [scene, id, separated])
  useEffect(() => model.dispose, [model])
  return <primitive object={model.clone} dispose={null} />
}
