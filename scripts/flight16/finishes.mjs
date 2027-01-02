// The fixed Flight 16 camera cannot resolve individual grains. Integrate each
// embedded finish once, like the last mip level, for the existing vertex format.
import sharp from 'sharp'
import { Color, Texture } from 'three'

const linear = Array.from({ length: 256 }, (_, i) => new Color(i / 255, 0, 0).convertSRGBToLinear().r)

export function embeddedFinishes(parser) {
  return {
    name: 'flight16-embedded-finishes',
    async loadTexture(index) {
      const { textures, images } = parser.json
      const image = images[textures[index].source]
      const kind = /^finish-[a-z]+-(tint|mr|normal)$/.exec(image?.name)?.[1]
      if (!kind || image.uri || image.mimeType !== 'image/png' || image.bufferView == null)
        throw Error('Unexpected Flight 16 texture ' + image?.name)
      const bytes = await parser.getDependency('bufferView', image.bufferView)
      const data = await sharp(Buffer.from(bytes)).ensureAlpha().raw().toBuffer()
      const sum = [0, 0, 0]
      for (let i = 0; i < data.length; i += 4) {
        for (let c = 0; c < 3; c++) {
          const v = data[i + c]
          sum[c] += kind === 'tint' ? linear[v] : v / 255
        }
      }
      const texture = new Texture()
      texture.name = image.name
      texture.userData.mean = sum.map(v => v / (data.length / 4))
      return texture
    },
  }
}

export function distanceFinish(mat, returning) {
  // Match the viewer's return tint. G and B in a glTF MR map are linear.
  const color = (returning && mat.userData.returnTone) || mat.color.toArray()
  const tint = mat.map?.userData.mean
  return [
    ...color.map((v, i) => v * (tint?.[i] ?? 1)),
    mat.metalness * (mat.metalnessMap?.userData.mean[2] ?? 1),
    mat.roughness * (mat.roughnessMap?.userData.mean[1] ?? 1),
  ]
}
