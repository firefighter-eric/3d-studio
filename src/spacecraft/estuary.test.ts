import test from 'node:test'
import assert from 'node:assert/strict'
import { Mesh, MeshStandardMaterial, ShaderLib, Texture } from 'three'
import { refineSpacecraftSurfaces } from './surfaces'

test('the coast uses its survey maps and an isolated, disposable shoreline program', () => {
  const colour = new Texture(), gloss = new Texture()
  const shore = new MeshStandardMaterial({ map: colour, roughnessMap: gloss })
  shore.name = 'bc-flats'
  shore.userData.studioFinish = 'earth'
  const original = shore.customProgramCacheKey()
  const dry = shore.clone(), plain = shore.clone(), mapped = shore.clone()
  dry.name = 'bc-road'
  plain.userData = {}
  mapped.normalMap = new Texture()
  const mesh = new Mesh(undefined, [shore, dry, plain, mapped, shore])
  const dispose = refineSpacecraftSurfaces(mesh)
  const [wet, road, base, bump, duplicate] = mesh.material
  assert.equal(wet.map, colour)
  assert.equal(wet.roughnessMap, gloss)
  assert.equal(wet, duplicate)
  assert.notEqual(wet.customProgramCacheKey(), original)
  for (const m of [shore, road, base, bump]) assert.equal(m.customProgramCacheKey(), original)
  const program = { fragmentShader: ShaderLib.standard.fragmentShader }
  const args = [program, {}] as unknown as Parameters<typeof wet.onBeforeCompile>
  wet.onBeforeCompile(...args)
  assert.match(program.fragmentShader, /vec2 estuary = vRoughnessMapUv/)
  assert.match(program.fragmentShader, /smoothstep\(\.65, 2\.65, pixel\)/)
  let freed = 0
  wet.addEventListener('dispose', () => { freed++ })
  gloss.addEventListener('dispose', () => assert.fail('source texture was released'))
  dispose()
  assert.equal(freed, 1)
})
