import test from 'node:test'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { digest } from '../assets/study.mjs'
import { catalogue, checkFaces, directory, inspect } from './verify.mjs'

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
