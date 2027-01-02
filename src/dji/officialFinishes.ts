import { Mesh, MeshPhysicalMaterial, MeshStandardMaterial } from 'three'
import type { Material, Object3D } from 'three'
import type { DjiId } from './specs'

type RGB = [number, number, number]
interface Finish {
  atlas: string
  center: number
  body: number
  metal: number
  slope: number
  normal: number
  tint: RGB
  specular?: number
  parts: Record<string, { roughness: number; metalness: number; tint?: RGB; specular?: number }>
}

// Viewer adjustments for the original DJI material names. Rebuilds carry their own finishes.
const finishes: Partial<Record<DjiId, Finish>> = {
  'dji-inspire-3': {
    atlas: 'default', center: 0.426, body: 0.477, metal: 0.344, slope: 1.185,
    normal: 1.203, tint: [0.93, 0.948, 0.971],
    parts: {
      'PBR': { roughness: 0.089, tint: [0.006, 0.013, 0.021], metalness: 0, specular: 1.09 },
      '铜线': { roughness: 0.273, metalness: 0.944, tint: [0.384, 0.167, 0.051] },
      '转轴': { roughness: 0.315, metalness: 0.681, tint: [0.028, 0.031, 0.036] },
    },
  },
}

function grade(source: MeshStandardMaterial, finish: Finish) {
  if (source.name === finish.atlas && source.metalnessMap && source.roughnessMap) {
    const material = source.clone()
    material.normalScale.multiplyScalar(finish.normal)
    material.color.setRGB(...finish.tint).multiply(source.color)
    if (material instanceof MeshPhysicalMaterial && finish.specular !== undefined) {
      material.specularColor.setScalar(finish.specular)
    }
    // Keep the manufacturer's occlusion, normal and packed G/B channels. The
    // metal mask separates the two highlights without another texture fetch.
    const hook = '#include <metalnessmap_fragment>'
    const response = `${hook}
      float finishCenter = mix(${finish.body}, ${finish.metal}, smoothstep(0.18, 0.83, metalnessFactor));
      roughnessFactor = clamp(finishCenter + (roughnessFactor - ${finish.center}) * ${finish.slope}, 0.085, 0.96);`
    material.onBeforeCompile = shader => {
      shader.fragmentShader = shader.fragmentShader.replace(hook, response)
    }
    material.customProgramCacheKey = () => response
    return material
  }
  if (!Object.hasOwn(finish.parts, source.name)) return source
  const part = finish.parts[source.name]
  const material = source.clone()
  material.roughness = part.roughness
  material.metalness = part.metalness
  if (part.tint) material.color.setRGB(...part.tint)
  if (material instanceof MeshPhysicalMaterial && part.specular !== undefined) {
    material.specularColor.setScalar(part.specular)
  }
  return material
}

/** Apply to a scene clone only. Its original materials and all textures are loader-owned. */
export function applyOfficialFinish(root: Object3D, id: DjiId) {
  const finish = finishes[id]
  if (!finish) return
  const originals = new Map<Mesh, Material | Material[]>()
  const owned = new Map<Material, Material>()
  const edit = (source: Material): Material => {
    if (!(source instanceof MeshStandardMaterial)) return source
    const existing = owned.get(source)
    if (existing) return existing
    const replacement = grade(source, finish)
    if (replacement !== source) owned.set(source, replacement)
    return replacement
  }
  root.traverse(object => {
    if (!(object instanceof Mesh)) return
    const original = object.material
    originals.set(object, original)
    object.material = Array.isArray(original) ? original.map(edit) : edit(original)
  })
  return () => {
    originals.forEach((material, mesh) => { mesh.material = material })
    owned.forEach(material => material.dispose())
  }
}
