import { useEffect, useLayoutEffect, useMemo } from 'react'
import { Group, InstancedMesh, Mesh, MeshStandardMaterial, type Box3, type Object3D } from 'three'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { buildingPath, type BuildingId } from './specs'

// Render static linked parts once per geometry and material. Keep all source
// hierarchy in the download and leave the cached scene untouched. The thin
// glazing has a single exterior surface and does not need two-sided blending.
export function batchBuilding(scene: Object3D) {
  const root = new Group()
  const copies = new Map<string, Mesh[]>()
  scene.updateWorldMatrix(true, true)
  scene.traverseVisible(part => {
    if (!(part instanceof Mesh)) return
    const key = part.geometry.uuid + ':' + part.material.uuid
    const parts = copies.get(key) ?? []
    parts.push(part)
    copies.set(key, parts)
  })
  const batches: InstancedMesh[] = []
  for (const parts of copies.values()) {
    const { geometry, material, name } = parts[0]
    const mesh = parts.length > 1 ? new InstancedMesh(geometry, material, parts.length) : new Mesh(geometry, material)
    mesh.name = name
    if (mesh instanceof InstancedMesh) {
      parts.forEach((p,i) => mesh.setMatrixAt(i, p.matrixWorld))
      mesh.instanceMatrix.needsUpdate = true
      batches.push(mesh)
    } else {
      mesh.matrixAutoUpdate = false
      mesh.matrix.copy(parts[0].matrixWorld)
    }
    mesh.receiveShadow = true
    mesh.castShadow = !(material instanceof MeshStandardMaterial && material.transparent)
    root.add(mesh)
  }
  return { root, dispose: () => batches.forEach(m => m.dispose()) }
}

export function Building({ id, bounds }: { id: BuildingId; bounds?: Box3 }) {
  const { scene } = useManagedGLTF(buildingPath(id) + '.glb', '/vendor/draco/', { clone:false })
  const model = useMemo(() => batchBuilding(scene), [scene])
  useLayoutEffect(() => {
    bounds?.setFromObject(model.root)
  }, [bounds, model])
  useEffect(() => model.dispose, [model])
  return <primitive object={model.root} dispose={null} />
}
