import assert from 'node:assert/strict'
import test from 'node:test'
import sharp from 'sharp'
import { MeshStandardMaterial } from 'three'
import { distanceFinish, embeddedFinishes } from './finishes.mjs'

test('distance colours average linear light and retain the return tone and MR channels', async () => {
  const material = new MeshStandardMaterial({ roughness: .6, metalness: .8 })
  material.userData.returnTone = [.8, .3, .1]
  assert.deepEqual(distanceFinish(material, false), [1, 1, 1, .8, .6])
  const png = await sharp(Buffer.from([0, 128, 255, 255, 128, 0]),
    { raw: { width: 2, height: 1, channels: 3 } }).png().toBuffer()
  const loader = embeddedFinishes({
    json: {
      textures: [{ source: 1 }, { source: 0 }],
      images: ['mr', 'tint'].map(kind => ({ name: 'finish-anneal-' + kind, mimeType: 'image/png', bufferView: 0 })),
    },
    getDependency(type, view) {
      assert.equal(type, 'bufferView')
      assert.equal(view, 0)
      return png
    },
  })
  material.map = await loader.loadTexture(0)
  material.roughnessMap = material.metalnessMap = await loader.loadTexture(1)
  const [r, g, b, metal, rough] = distanceFinish(material, true)
  assert.ok(Math.abs(r - .4) < 1e-6 && Math.abs(g - .3 * .21586) < 1e-5 && Math.abs(b - .05) < 1e-6)
  assert.equal(metal, .4)
  assert.equal(rough, .6 * (128 / 255))
  assert.equal(distanceFinish(material, false)[0], .5)
})

test('the fixed camera only bakes known embedded material tiles', async () => {
  const loader = embeddedFinishes({
    json: { textures: [{ source: 0 }], images: [{ name: 'finish-anneal-tint', uri: 'unpacked.png' }] },
  })
  await assert.rejects(loader.loadTexture(0), /Unexpected Flight 16 texture/)
})
