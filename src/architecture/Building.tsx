import { useEffect, useLayoutEffect, useMemo } from 'react'
import { Group, InstancedMesh, Matrix4, Mesh, MeshStandardMaterial, type Box3, type Object3D } from 'three'
import { useManagedGLTF } from '../components/useManagedGLTF'
import { buildingPath, study, type BuildingId } from './specs'
import { LakeReflection } from './LakeReflection'

// GLTFLoader can put an object's extras on the group above its material
// primitives. Keep both the object's own tags and all enclosing layers.
function displayLayers(part: Object3D) {
  const tags = new Set<string>()
  for (let p: Object3D | null = part; p; p = p.parent) {
    const tag = p.userData.display_layer
    if (typeof tag === 'string') tags.add(tag)
  }
  return [...tags].sort()
}

// Render static linked parts once per geometry and material. Keep all source
// hierarchy in the download and leave the cached scene untouched.
export function batchBuilding(scene: Object3D) {
  const root = new Group()
  const copies = new Map<string, { parts: Mesh[]; layers: string[] }>()
  const layered = new Map<Mesh, string[]>()
  scene.updateWorldMatrix(true, true)
  scene.traverseVisible(part => {
    if (!(part instanceof Mesh)) return
    // WebGL selects winding once per draw. Reflected copies of a grandstand
    // need a separate draw with the reflection on the mesh itself.
    const parity = part.matrixWorld.determinant() < 0 ? 'mirror' : 'direct'
    const layers = displayLayers(part)
    const key = JSON.stringify([part.geometry.uuid, part.material.uuid, parity, layers])
    const batch = copies.get(key) ?? { parts: [], layers }
    batch.parts.push(part)
    copies.set(key, batch)
  })
  const batches: InstancedMesh[] = []
  for (const { parts, layers } of copies.values()) {
    const { geometry, material, name } = parts[0]
    const mesh = parts.length > 1 ? new InstancedMesh(geometry, material, parts.length) : new Mesh(geometry, material)
    mesh.name = name
    if (mesh instanceof InstancedMesh) {
      const local = new Matrix4()
      mesh.matrixAutoUpdate = false
      if (parts[0].matrixWorld.determinant() < 0) mesh.matrix.makeScale(-1,1,1)
      // The X reflection is its own inverse. Each local transform has
      // positive determinant, and mesh × local equals the source matrix.
      parts.forEach((p,i) => mesh.setMatrixAt(i, local.multiplyMatrices(mesh.matrix, p.matrixWorld)))
      mesh.instanceMatrix.needsUpdate = true
      batches.push(mesh)
    } else {
      mesh.matrixAutoUpdate = false
      mesh.matrix.copy(parts[0].matrixWorld)
    }
    mesh.receiveShadow = true
    mesh.castShadow = !(material instanceof MeshStandardMaterial && material.transparent)
    if (layers.length) layered.set(mesh, layers)
    root.add(mesh)
  }
  function setHidden(hidden: readonly string[] = []) {
    for (const [mesh,layers] of layered) {
      mesh.visible = !layers.some(tag => hidden.includes(tag))
    }
  }
  return { root, setHidden, dispose: () => batches.forEach(m => m.dispose()) }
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
