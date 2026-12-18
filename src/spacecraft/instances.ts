import * as THREE from 'three'

/** Keep articulated source nodes, draw their repeated engine parts in batches. */
export function instanceEngines(root: THREE.Object3D) {
  const batches: { array: THREE.Object3D; sources: THREE.Mesh[]; mesh: THREE.InstancedMesh }[] = []
  const arrays: THREE.Object3D[] = []
  root.traverse(object => {
    if (object.userData.engineCount && /^(merlin-1[bcd]|merlin-2|raptor-booster|raptor-ship|rvac-ship)(?:_\d+)?$/.test(object.name)) arrays.push(object)
  })
  for (const array of arrays) {
    const name = array.name
    const engines = [...array.children]
    const slots = engines.map(engine => {
      const meshes: THREE.Mesh[] = []
      engine.traverse(object => { if (object instanceof THREE.Mesh) meshes.push(object) })
      return meshes
    })
    for (let i = 0; i < slots[0].length; i++) {
      const sources = slots.map(parts => parts[i]), first = sources[0]
      const mesh = new THREE.InstancedMesh(first.geometry, first.material, engines.length)
      mesh.name = `${name}-batch-${i}`; mesh.castShadow = true; mesh.receiveShadow = true; mesh.frustumCulled = false
      sources.forEach(source => { source.visible = false })
      array.add(mesh); batches.push({ array, sources, mesh })
    }
  }
  const inverse = new THREE.Matrix4(), matrix = new THREE.Matrix4()
  const update = () => {
    for (const batch of batches) {
      batch.array.updateWorldMatrix(true, true)
      inverse.copy(batch.array.matrixWorld).invert()
      batch.sources.forEach((source, i) => batch.mesh.setMatrixAt(i, matrix.multiplyMatrices(inverse, source.matrixWorld)))
      batch.mesh.instanceMatrix.needsUpdate = true
    }
  }
  update()
  return { update, dispose: () => batches.forEach(({mesh})=>mesh.dispose()) }
}

/** Batch the rigid copies after posing the satellite. Changing pose creates a fresh clone. */
export function instanceSatelliteParts(root: THREE.Object3D) {
  const groups = new Map<string, THREE.Mesh[]>()
  root.updateWorldMatrix(true, true)
  root.traverseVisible(part => {
    if (!(part instanceof THREE.Mesh) || part instanceof THREE.InstancedMesh || part instanceof THREE.SkinnedMesh ||
        part.morphTargetInfluences || Array.isArray(part.material) || part.material.transparent ||
        part.matrixWorld.determinant() <= 0) return
    const key = part.geometry.uuid + '/' + part.material.uuid
    const list = groups.get(key) ?? []
    list.push(part)
    groups.set(key, list)
  })
  const inverse = root.matrixWorld.clone().invert()
  const local = new THREE.Matrix4()
  const batches: THREE.InstancedMesh[] = []
  for (const parts of groups.values()) {
    if (parts.length < 2) continue
    const { geometry, material, castShadow, receiveShadow } = parts[0]
    const batch = new THREE.InstancedMesh(geometry, material, parts.length)
    batch.name = parts[0].name + '-copies'
    batch.castShadow = castShadow
    batch.receiveShadow = receiveShadow
    parts.forEach((part, i) => {
      batch.setMatrixAt(i, local.multiplyMatrices(inverse, part.matrixWorld))
      part.visible = false
    })
    batches.push(batch)
    root.add(batch)
  }
  return () => {
    for (const batch of batches) {
      batch.removeFromParent()
      batch.dispose()
    }
    for (const parts of groups.values()) for (const part of parts) part.visible = true
  }
}
