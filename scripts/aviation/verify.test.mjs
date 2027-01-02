import test from 'node:test'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { digest } from '../assets/study.mjs'
import { catalogue, checkFaces, checkSurfaceUV, directory, inspect } from './verify.mjs'

test('aircraft caps reject collinear points without excluding tiny detail', () => {
  const points = new Float32Array([0,0,0, 1,0,0, 2,0,0, 0,1e-8,0])
  checkFaces('trim', points, new Uint16Array([0,1,3]))
  checkFaces('rivet', new Float32Array([0,0,0, 1e-7,0,0, 0,1e-7,0]))
  assert.throws(() => checkFaces('rod', points, []), /incomplete triangle/)
  assert.throws(() => checkFaces('rim', points.subarray(0, 8), [0,1,2]), /incomplete vertex/)
  assert.throws(() => checkFaces('glass', points.subarray(0,9)), /glass zero area at triangle 0/)
  assert.throws(() => checkFaces('liner', points, [0,1,3, 0,2,1]), /liner zero area at triangle 1/)
  assert.throws(() => checkFaces('tip', points, [0,3,3]), /zero area/)
  assert.throws(() => checkFaces('tip', points, [1,2]), /incomplete triangle/)
  assert.throws(() => checkFaces('fin', points), /incomplete triangle/)
  assert.throws(() => checkFaces('frame', points, [0,2,6]), /invalid vertex/)
  assert.throws(() => checkFaces('edge', [0,0,0, 1,1,1, NaN,0,1]), /invalid vertex/)
})

test('aircraft surface maps require area on every indexed triangle, regardless of winding', () => {
  const uv = new Float32Array([0,0, 1,1, 2,2, 0,1e-8])
  checkSurfaceUV('foil', uv, new Uint16Array([0,1,3, 3,2,0]))
  checkSurfaceUV('flip', new Float32Array([1,2, 2,3, 3,1]))
  assert.throws(() => checkSurfaceUV('tyre', uv, [0,1,3, 0,1,2]), /tyre collapsed UVs at triangle 1/)
  assert.throws(() => checkSurfaceUV('rim', uv.subarray(0,6)), /collapsed UVs/)
  assert.throws(() => checkSurfaceUV('probe', uv, [0,1,4]), /invalid UV/)
  assert.throws(() => checkSurfaceUV('rail', [0,0, 1,1, Infinity,0]), /invalid UV/)
  assert.throws(() => checkSurfaceUV('spare', [0,0, 1,1, 0,1, 0,NaN], [0,1,2]), /invalid UV at vertex 3/)
  assert.throws(() => checkSurfaceUV('clip', uv, []), /incomplete UV triangle/)
  assert.throws(() => checkSurfaceUV('pipe', uv.subarray(0,7)), /incomplete UV pair/)
})

const builds = JSON.parse(await readFile(catalogue, 'utf8'))
for (const [id,record] of Object.entries(builds)) {
  test(id + ' preserves the MCP export, real dimensions, placements, hinges and preview', async () => {
    const study = JSON.parse(await readFile('scripts/aviation/' + id + '.json', 'utf8'))
    const actual = await inspect(id, study)
    const preview = await readFile(directory + '/' + id + '.webp')
    assert.equal(preview.toString('ascii',8,12),'WEBP')
    assert.deepEqual({ ...actual, previewSHA256: digest(preview) }, record)
  })
}
