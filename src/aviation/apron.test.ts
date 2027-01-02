import test from 'node:test'
import assert from 'node:assert/strict'
import { EquirectangularReflectionMapping } from 'three'
import { apronReflections } from './apron'

test('the apron lights the underside, glass horizon and overhead reflections differently', () => {
  const texture = apronReflections()
  assert.equal(texture.mapping, EquirectangularReflectionMapping)
  const { data, width, height } = texture.image
  assert.ok(data instanceof Float32Array)
  assert.equal(width, height*2)
  let peak = 0, sky = 0, ground = 0
  for (let i=0; i<data.length; i+=4) {
    const r = data[i], g = data[i+1], b = data[i+2]
    if (!Number.isFinite(r+g+b) || Math.min(r,g,b)<0 || data[i+3]!==1) assert.fail('invalid HDR sample')
    peak = Math.max(peak, r,g,b)
    if (i < data.length/2) ground += r+g+b
    else sky += r+g+b
  }
  assert.ok(peak>4 && sky>ground*2)
  texture.dispose()
})
