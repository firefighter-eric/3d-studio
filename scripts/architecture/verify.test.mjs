import test from 'node:test'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { catalogue, digest, directory, inspect } from './verify.mjs'

const builds = JSON.parse(await readFile(catalogue, 'utf8'))
for (const [id,record] of Object.entries(builds)) {
  test(id + ' keeps its measured extents, authored parts and matching preview', async () => {
    const spec = JSON.parse(await readFile('scripts/architecture/' + id + '.json', 'utf8'))
    const actual = await inspect(id,spec)
    const preview = await readFile(directory + '/' + id + '.webp')
    assert.equal(preview.toString('ascii',8,12),'WEBP')
    assert.deepEqual({ ...actual, previewSHA256: digest(preview) },record)
  })
}
