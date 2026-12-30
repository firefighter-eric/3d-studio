import test from 'node:test'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { digest } from '../assets/study.mjs'
import { catalogue, directory, inspect } from './verify.mjs'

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
