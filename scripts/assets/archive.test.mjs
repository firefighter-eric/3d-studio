import assert from 'node:assert/strict'
import { createHash, randomBytes } from 'node:crypto'
import { link, mkdir, mkdtemp, readFile, readdir, rm, symlink, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import test from 'node:test'
import { zstdDecompressSync } from 'node:zlib'
import { archiveIntermediate, readIntermediate, restoreIntermediate } from './archive.mjs'

const digest = data => createHash('sha256').update(data).digest('hex')
const path = 'output/test.glb'
const source = Buffer.alloc(524288, 117)

async function fixture(t) {
  const cwd = process.cwd()
  const dir = await mkdtemp(join(tmpdir(), '3d-archive-'))
  t.after(async () => {
    process.chdir(cwd)
    await rm(dir, { recursive: true })
  })
  process.chdir(dir)
  await mkdir('output')
  await writeFile(path, source)
}

test('archive round trips, restores exclusively and preserves different previous versions', async t => {
  await fixture(t)
  const first = await archiveIntermediate(path)
  assert.equal(first.sha256, digest(source))
  assert.equal(first.bytes, source.length)
  assert.ok(first.compressed < first.bytes)
  await assert.rejects(readFile(path), { code: 'ENOENT' })
  assert.deepEqual(await readIntermediate(path), source)
  assert.equal(await archiveIntermediate(path), undefined)
  await restoreIntermediate(path)
  assert.deepEqual(await readFile(path), source)
  await assert.rejects(restoreIntermediate(path), /destination exists/)
  await archiveIntermediate(path)
  assert.deepEqual(await readdir('output'), ['test.glb.zst'])
  const edited = Buffer.alloc(1048576, 89)
  await writeFile(path, edited)
  assert.deepEqual(await readIntermediate(path), edited)
  await archiveIntermediate(path)
  assert.deepEqual(await readIntermediate(path), edited)
  const history = path + '.zst.' + first.sha256 + '.zst'
  assert.deepEqual(zstdDecompressSync(await readFile(history)), source)
  await restoreIntermediate(history)
  assert.deepEqual(await readFile(path), source)
  await rm(path)
  await restoreIntermediate(path + '.zst')
  assert.deepEqual(await readFile(path), edited)
})

test('a mislabeled historical archive cannot overwrite or restore the wrong version', async t => {
  await fixture(t)
  await archiveIntermediate(path)
  const fake = path + '.zst.' + 'a'.repeat(64) + '.zst'
  await writeFile(fake, await readFile(path + '.zst'))
  await assert.rejects(restoreIntermediate(fake), /version mismatch/)
  await assert.rejects(readFile(path), { code: 'ENOENT' })
  assert.deepEqual(await readIntermediate(path), source)
})

test('never replace an unreadable archive or remove an incompressible original', async t => {
  await fixture(t)
  await writeFile(path + '.zst', 'broken')
  await assert.rejects(archiveIntermediate(path))
  assert.deepEqual(await readFile(path), source)
  assert.equal(await readFile(path + '.zst', 'utf8'), 'broken')
  await rm(path + '.zst')
  await archiveIntermediate(path)
  const corrupted = await readFile(path + '.zst')
  corrupted[corrupted.length - 1] ^= 1
  await writeFile(path + '.zst', corrupted)
  await assert.rejects(readIntermediate(path))
  await assert.rejects(restoreIntermediate(path))
  assert.deepEqual(await readdir('output'), ['test.glb.zst'])
  const random = randomBytes(200)
  await writeFile(path, random)
  assert.equal(await archiveIntermediate(path), undefined)
  assert.deepEqual(await readFile(path), random)
})

test('archive only scoped intermediates and reject symlinks and shared inodes', async t => {
  await fixture(t)
  for (const file of ['test.glb', 'output/test.blend', 'output/test.blend1', 'output/test.mp4',
    'output/../other.glb', 'output/other.mesh', 'output/.cache/copy.glb']) {
    await assert.rejects(archiveIntermediate(file), /Not a local intermediate/)
  }
  await symlink('test.glb', 'output/alias.glb')
  await symlink('.', 'output/elsewhere')
  await assert.rejects(archiveIntermediate('output/alias.glb'), /regular file/)
  await assert.rejects(archiveIntermediate('output/elsewhere/test.glb'), /local intermediate/)
  await link(path, 'output/twin.glb')
  await assert.rejects(archiveIntermediate(path), /regular file/)
  assert.deepEqual(await readFile(path), source)
})
