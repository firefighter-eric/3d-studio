import test from 'node:test'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { assemblies } from './assemblies.mjs'
import { catalogue, digest, directory, inspect } from './verify.mjs'

test('Blender assemblies use one ordered scene, one export and the same archive order', () => {
  const lifecycle = 'start()\nbuild(root)\nexport_scene()'
  const parts = 'common()\n# Assembly: podium\ndef podium(root): pass\n# Assembly: tower\ndef tower(root): pass'
  assert.equal(assemblies('standalone', lifecycle, 'a'), null)
  const {scripts,archive} = assemblies(parts, lifecycle, 'a')
  assert.equal(scripts.length, 2)
  assert.match(scripts[0], /start\(\)[\s\S]*podium\(root\)\n/)
  assert.doesNotMatch(scripts[0], /def tower|export_scene/)
  assert.match(scripts[1], /assembly_token"\)=="a"[\s\S]*assembly_next[\s\S]*tower\(root\)\n[\s\S]*export_scene/)
  assert.doesNotMatch(scripts[1], /def podium|start\(\)/)
  assert.match(scripts[0], /assembly_next"\]=2/)
  assert.match(scripts[1], /assembly_next"\)!=2/)
  const constants = 'STEP=tau/24\nTOKEN="truss"\n'
  for (const script of assemblies(constants + parts, lifecycle, 'a').scripts) {
    assert.ok(script.startsWith(constants))
    assert.doesNotMatch(script.slice(constants.length), /\b(STEP|TOKEN)\s*=/)
  }
  assert.match(archive, /def build\(root\):\n    podium\(root\)\n    tower\(root\)/)
  assert.throws(() => assemblies(parts.replaceAll('tower','podium'), lifecycle, 'a'))
  assert.throws(() => assemblies(parts.replace('def tower','def wrong'), lifecycle, 'a'))
  assert.throws(() => assemblies(parts, '', 'a'))
})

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
