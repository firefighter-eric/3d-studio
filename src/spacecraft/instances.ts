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

// A GLB can reference the same chassis, wheels and lights from separate
// vehicle meshes. A newly projected UV accessor gives each a new geometry
// UUID even when the chart is identical. Never edit the loader's geometry.
function sameChart(a: THREE.BufferGeometry, b: THREE.BufferGeometry) {
  if (a.index !== b.index || a.groups.length || b.groups.length ||
      a.drawRange.start !== b.drawRange.start || a.drawRange.count !== b.drawRange.count) return false
  const keys = Object.keys(a.attributes)
  if (keys.length !== Object.keys(b.attributes).length ||
      keys.some(k => k !== 'uv' && a.attributes[k] !== b.attributes[k])) return false
  const x = a.attributes.uv, y = b.attributes.uv
  if (!(x instanceof THREE.BufferAttribute && y instanceof THREE.BufferAttribute) ||
      !(x.array instanceof Float32Array && y.array instanceof Float32Array) ||
      x.itemSize !== 2 || y.itemSize !== 2 || x.count !== y.count ||
      x.normalized !== y.normalized || x.gpuType !== y.gpuType) return false
  for (let i = 0; i < x.array.length; i++) if (x.array[i] !== y.array[i]) return false
  return true
}

function chartKeys() {
  const keys = new Map<THREE.BufferGeometry, string>()
  const charts = new Map<THREE.BufferGeometry['attributes'][string], THREE.BufferGeometry[]>()
  return (geometry: THREE.BufferGeometry) => {
    const key = keys.get(geometry)
    if (key) return key
    const position = geometry.attributes.position
    const candidates = charts.get(position) ?? []
    const match = candidates.find(other => sameChart(geometry, other))
    if (!match) {
      candidates.push(geometry)
      charts.set(position, candidates)
    }
    const id = (match ?? geometry).uuid
    keys.set(geometry, id)
    return id
  }
}

/** Batch rigid copies after posing. Changing pose creates a fresh clone. */
export function instanceRigidParts(root: THREE.Object3D) {
  const groups = new Map<string, THREE.Mesh[]>()
  const chartKey = chartKeys()
  root.updateWorldMatrix(true, true)
  root.traverseVisible(part => {
    if (!(part instanceof THREE.Mesh) || part instanceof THREE.InstancedMesh || part instanceof THREE.SkinnedMesh ||
        part.morphTargetInfluences || Array.isArray(part.material) || part.material.transparent ||
        part.matrixWorld.determinant() <= 0) return
    const id = part.material.userData.studioFinish ? chartKey(part.geometry) : part.geometry.uuid
    const key = [id, part.material.uuid, part.castShadow, part.receiveShadow].join('/')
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
