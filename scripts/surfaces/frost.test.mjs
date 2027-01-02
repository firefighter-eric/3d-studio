import test from 'node:test'
import assert from 'node:assert/strict'
import { project } from './projection.mjs'
import { tile } from './tiles.mjs'
import sharp from 'sharp'

test('frost keeps its scale around a welded barrel, including both meridians', () => {
  const positions = [], triangles = []
  const count = 384, radius = 4.53, pitch = 3.531
  for (let i=0; i<count; i++) {
    const a = 2*Math.PI*i/count
    const x = radius*Math.cos(a), z = radius*Math.sin(a)
    positions.push(x,4,z,x,6,z)
    const j = 2*i, k = 2*((i+1)%count)
    triangles.push(j,k,k+1,j,k+1,j+1)
  }
  const uv = project(new Float32Array(positions),triangles,[1,1,1],pitch,radius)
  assert.equal(uv.length,count*4)
  for (let i=0; i<count; i++) {
    const across = Math.abs(uv[4*i]-uv[(4*i+4)%uv.length])*pitch
    const along = Math.abs(uv[4*i+1]-uv[4*i+3])*pitch
    assert.ok(Math.abs(across-2*Math.PI*radius/count)<.00001)
    assert.ok(Math.abs(along-2)<.00001)
  }
  const fitting = [0,1,0, .1,1,0, 0,2,.1]
  assert.deepEqual(project(fitting,null,[1,1,1],pitch,radius),project(fitting,null,[1,1,1],pitch))
})

test('ice thickness also varies at a distance, independently of the normal map', async () => {
  const { png } = await tile('frost')
  const { channels } = await sharp(await sharp(png.tint).resize(24,24).png().toBuffer()).stats()
  assert.ok(channels[0].stdev > 4 && channels[2].mean > channels[0].mean)
})
