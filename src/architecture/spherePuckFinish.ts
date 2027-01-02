import { Mesh, MeshStandardMaterial, Vector3, type Camera, type Object3D } from 'three'

// In the single-model viewer the Sphere is in metres. At panorama distance
// even the nearest 78 mm disc is a couple of pixels across. Keep all 1.21
// million discs and their supports, using the mean finish at that distance.
const radius = 258 * .3048
const center = new Vector3(0, 366 * .3048 - radius, 0)
const hardware = /^Arc\.(?:puck|grid|tubes|wear|tray|service|steel-cast|bead)(?:\.\d+)?$/

// Mean green channel of the generated roughness tiles. Blue is solid white.
// Use full shading if a future edit introduces a different texture.
const meanRoughness = new Map([['finish-satin-mr', .8037], ['finish-paint-mr', .8088]])

export function spherePuckFinish(root: Object3D) {
  const bindings: Array<{ mesh: Mesh; source: MeshStandardMaterial; mean: MeshStandardMaterial }> = []
  const materials = new Map<MeshStandardMaterial, MeshStandardMaterial>()
  root.traverse(mesh => {
    if (!(mesh instanceof Mesh)) return
    const source = mesh.material
    if (!(source instanceof MeshStandardMaterial) || !hardware.test(source.name) ||
      !source.userData.studioFinish || source.map || source.emissiveMap) return
    const factor = source.roughnessMap ? meanRoughness.get(source.roughnessMap.name) : 1
    if (factor === undefined) return
    let mean = materials.get(source)
    if (!mean) {
      mean = new MeshStandardMaterial().copy(source)
      mean.roughnessMap = mean.metalnessMap = mean.normalMap = null
      mean.roughness *= factor
      materials.set(source, mean)
    }
    bindings.push({ mesh, source, mean })
  })
  let distant = false
  function setDistant(next: boolean) {
    if (distant === next) return
    distant = next
    for (const { mesh, source, mean } of bindings) mesh.material = distant ? mean : source
  }
  return {
    update(camera: Camera, pixels: number, fullDetail: boolean) {
      const nearest = camera.position.distanceTo(center) - radius
      const focalPixels = pixels * .5 * camera.projectionMatrix.elements[5]
      // Enter below 2 px and leave above 3 px, to prevent flicker on zoom.
      setDistant(!fullDetail && nearest > 0 && .078 * focalPixels < nearest * (distant ? 3 : 2))
    },
    dispose() {
      setDistant(false)
      materials.forEach(material => material.dispose())
    },
  }
}
