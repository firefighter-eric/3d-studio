import assert from 'node:assert/strict'
import { readFile, readdir } from 'node:fs/promises'
import test from 'node:test'
import sharp from 'sharp'
import { readRoute } from '../data/navigation'

test('the animation library ships interactive scenes and still covers only', async () => {
  const files = await readdir('public', { recursive: true })
  assert.deepEqual(files.filter(file => /\.(mp4|m4v|mov|webm)$/i.test(file)), [])
  for (const id of ['starship-recovery', 'falcon-heavy-recovery', 'starship-flight-16']) {
    assert.equal(readRoute('#animations/' + id).detail, id)
  }
  const cover = await sharp(await readFile('public/animations/falcon-heavy/poster.jpg')).metadata()
  assert.deepEqual([cover.format, cover.width, cover.height], ['jpeg', 1920, 1080])
})
