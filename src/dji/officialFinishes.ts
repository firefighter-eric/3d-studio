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
  'dji-rs-4-pro': {
    atlas: 'ronin704', center: 0.429, body: 0.49, metal: 0.327, slope: 1.178,
    normal: 1.258, tint: [0.979, 0.991, 1.019],
    parts: {
      '??': { roughness: 0.486, metalness: 0.035 },
      'cam': { roughness: 0.328, metalness: 0.071, tint: [0.035, 0.041, 0.047] },
      '材质.001': { roughness: 0.341, metalness: 0.75, tint: [0.084, 0.078, 0.071] },
      '材质': { roughness: 0.151, metalness: 0.115, tint: [0.006, 0.009, 0.014] },
      'usb': { roughness: 0.478, metalness: 0.067, tint: [0.018, 0.019, 0.022] },
      'jinshu': { roughness: 0.25, metalness: 0.902, tint: [0.57, 0.592, 0.62] },
    },
  },
  'dji-rs-4-mini': {
    atlas: 'jishen', center: 0.49, body: 0.527, metal: 0.383, slope: 1.153,
    normal: 1.214, tint: [0.988, 1.004, 1.025], specular: 1.21,
    parts: {
      '材质.002': { roughness: 0.393, metalness: 0.059 },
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
