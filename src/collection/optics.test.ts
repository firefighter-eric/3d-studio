import assert from 'node:assert/strict'
import { test } from 'node:test'
import { PerspectiveCamera, Vector3 } from 'three'
import { assembly, compatibleLenses } from './optics'
import { products, findProduct } from './products'
import { frameProduct, productViews, type ProductView } from './views'

test('interchangeable lenses register on their own camera and frame without clipping', () => {
  const available = products.filter(p => p.type === 'lens')
  assert.ok(available.length > 0)
  for (const lens of available) {
    const bodies = products.filter(p => compatibleLenses(p.id).includes(lens.id))
    assert.ok(bodies.length > 0)
    for (const product of products) {
      assert.equal(assembly(product.id), undefined)
      if (!bodies.includes(product)) assert.equal(assembly(product.id, lens.id), undefined)
    }
    for (const body of bodies) {
      const kit = assembly(body.id, lens.id)!
      assert.equal(findProduct(body.id).type, 'camera')
      assert.equal(body.brand, lens.brand)
      const [w,h,d] = lens.boundsMm
      assert.ok(d > kit.length && kit.length > d * .8)
      assert.ok(Math.abs(kit.local[0]*1000-kit.seat[0]) < .001)
      assert.ok(Math.abs(kit.local[1]*1000+h/2-kit.seat[1]) < .001)
      assert.ok(Math.abs(kit.local[2]*1000+d/2-kit.length-kit.seat[2]) < .001)
      assert.ok(kit.boundsMm[2] > d && w <= kit.boundsMm[0])
      const scale = 7000 / Math.max(...body.boundsMm)
      const shift = new Vector3(...kit.shift)
      shift.y -= body.boundsMm[1]/2000
      for (const aspect of [.56, 1, 1.8]) for (const view of Object.keys(productViews) as ProductView[]) {
        const camera = new PerspectiveCamera(35, aspect, .1, 1000)
        frameProduct(camera, body.id, view, aspect, lens.id)
        camera.lookAt(0,0,0)
        camera.updateMatrixWorld()
        assert.ok(camera.position.length() < 104)
        for (const item of [body,lens]) {
          const [width,height,depth]: number[] = item.boundsMm.map(mm => mm/2000)
          for (const x of [-width,width]) for (const y of [0,2*height]) for (const z of [-depth,depth]) {
            const v: Vector3 = new Vector3(x,y,z).add(shift)
            if (item === lens) v.add(new Vector3(...kit.local))
            v.multiplyScalar(scale).project(camera)
            assert.ok(Math.abs(v.x) <= .9 && Math.abs(v.y) <= .7 && Math.abs(v.z) < 1, item.id + '/' + view)
          }
        }
      }
    }
  }
})
