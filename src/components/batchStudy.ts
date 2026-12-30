import { Group, InstancedMesh, Matrix4, Mesh, MeshStandardMaterial, type Object3D } from 'three'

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

// Combine placements only within a rigid frame. Moving nodes keep their
// original local pivot and parent frame, even when their ancestors also move.
export function batchStudy(scene: Object3D, articulated = false) {
  const root = new Group()
  const joints: Group[] = []
  const mounts = new Map<Object3D, { group: Group; inverse: Matrix4 }>()
  const copies = new Map<string, { parent: Group; template: Mesh; transforms: Matrix4[]; layers: string[] }>()
  const layered = new Map<Mesh, string[]>()
  scene.updateWorldMatrix(true, true)
  scene.traverseVisible(part => {
    const frame = part.parent && mounts.get(part.parent)
    let parent = frame?.group ?? root
    let inverse = frame?.inverse
    if (articulated && part.userData.motion) {
      const base = new Group()
      base.matrixAutoUpdate = false
      if (part.parent) base.matrix.copy(part.parent.matrixWorld)
      if (inverse) base.matrix.premultiply(inverse)
      parent.add(base)
      const pivot = new Group()
      pivot.position.copy(part.position)
      pivot.quaternion.copy(part.quaternion)
      pivot.scale.copy(part.scale)
      pivot.userData = { ...part.userData }
      base.add(pivot)
      parent = pivot
      inverse = part.matrixWorld.clone().invert()
      joints.push(pivot)
      mounts.set(part, { group: pivot, inverse })
    } else if (frame) mounts.set(part, frame)
    if (!(part instanceof Mesh)) return
    const matrix = part.matrixWorld.clone()
    if (inverse) matrix.premultiply(inverse)
    // WebGL selects winding once per draw, so mirrored copies need a
    // separate draw with the reflection on the mesh itself.
    const layers = displayLayers(part)
    const key = JSON.stringify([parent.id, part.geometry.uuid, part.material.uuid, matrix.determinant() < 0, layers])
    const batch = copies.get(key) ?? { parent, template: part, transforms: [] as Matrix4[], layers }
    batch.transforms.push(matrix)
    copies.set(key, batch)
  })
  const batches: InstancedMesh[] = []
  for (const { parent, template, transforms, layers } of copies.values()) {
    const { geometry, material, name } = template
    const mesh = transforms.length > 1 ? new InstancedMesh(geometry, material, transforms.length) : new Mesh(geometry, material)
    mesh.name = name
    mesh.matrixAutoUpdate = false
    if (mesh instanceof InstancedMesh) {
      const local = new Matrix4()
      if (transforms[0].determinant() < 0) mesh.matrix.makeScale(-1,1,1)
      // The X reflection is its own inverse. Each local transform has
      // positive determinant, and mesh × local equals the source matrix.
      transforms.forEach((m,i) => mesh.setMatrixAt(i, local.multiplyMatrices(mesh.matrix, m)))
      mesh.instanceMatrix.needsUpdate = true
      batches.push(mesh)
    } else mesh.matrix.copy(transforms[0])
    mesh.receiveShadow = true
    mesh.castShadow = !(material instanceof MeshStandardMaterial && material.transparent)
    if (layers.length) layered.set(mesh, layers)
    parent.add(mesh)
  }
  function setHidden(hidden: readonly string[] = []) {
    for (const [mesh,layers] of layered) {
      mesh.visible = !layers.some(tag => hidden.includes(tag))
    }
  }
  return { root, joints, setHidden, dispose: () => batches.forEach(m => m.dispose()) }
}
