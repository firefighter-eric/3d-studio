import test from 'node:test'
import assert from 'node:assert/strict'
import { materialPixels, surfaceTypes } from './surface-maps.mjs'

test('aircraft samples carry unit tangent normals and independent roughness', () => {
  for (const key of surfaceTypes) {
    const { size, images: { normal, mr, tint } } = materialPixels(key)
    assert.equal(normal.length, size*size*3)
    assert.equal(mr.length, normal.length)
    if (tint) assert.equal(tint.length, normal.length)
    let min = 255, max = 0, tilted = false
    for (let i = 0; i < normal.length; i += 3) {
      const x = normal[i]-127.5, y = normal[i+1]-127.5, z = normal[i+2]-127.5
      if (z <= 0 || Math.abs(Math.hypot(x,y,z)-127.5) > .9) assert.fail(key + ' invalid normal')
      if (Math.max(Math.abs(x),Math.abs(y)) > 2) tilted = true
      if (mr[i] !== 255 || mr[i+2] !== 255) assert.fail(key + ' unexpectedly affects AO or metallic')
      min = Math.min(min, mr[i+1])
      max = Math.max(max, mr[i+1])
    }
    assert.ok(tilted && max-min > 24, key + ' lost microstructure')
  }
})
