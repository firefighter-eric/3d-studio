import test from 'node:test'
import assert from 'node:assert/strict'
import { Mesh, MeshPhysicalMaterial, ShaderLib, Texture } from 'three'
import { refineSpacecraftSurfaces } from '../../spacecraft/surfaces'
import { withFlightSoot } from './world'

test('returning Falcon cores keep their own soot coordinates with mapped and procedural coatings', () => {
  const keys = new Set<string>()
  for (const roughnessMap of [new Texture(), null]) {
    const original = new MeshPhysicalMaterial({ roughnessMap, normalMap: new Texture(), clearcoat: .2 })
    original.name = 'ceramic-white'
    const mesh = new Mesh(undefined, original)
    const dispose = refineSpacecraftSurfaces(mesh)
    const base = mesh.material
    const coating = base.onBeforeCompile
    const soot = withFlightSoot(base)
    assert.notEqual(soot, base)
    assert.equal(base.onBeforeCompile, coating)
    assert.equal(soot.roughnessMap, roughnessMap)
    assert.equal(soot.normalMap, original.normalMap)
    assert.ok(soot instanceof MeshPhysicalMaterial)
    assert.equal(soot.clearcoat, original.clearcoat)
    assert.notEqual(soot.customProgramCacheKey(), base.customProgramCacheKey())
    keys.add(soot.customProgramCacheKey())

    const { vertexShader, fragmentShader } = ShaderLib.physical
    const program = { vertexShader, fragmentShader }
    const args = [program, {}] as unknown as Parameters<typeof soot.onBeforeCompile>
    soot.onBeforeCompile(...args)
    for (const shader of [program.vertexShader, program.fragmentShader]) {
      assert.equal(shader.match(/varying vec3 vBoosterPosition;/g)?.length, 1)
      assert.equal(shader.includes('vMetalPosition'), !roughnessMap)
    }
    assert.match(program.vertexShader, /vBoosterPosition = position;/)
    assert.match(program.fragmentShader, /smoothstep\(9\., 32\., vBoosterPosition\.y\)/)
    assert.match(program.fragmentShader, /#include <roughnessmap_fragment>/)
    assert.equal(program.fragmentShader.includes('grainWave'), !roughnessMap)
    soot.dispose()
    dispose()
    original.dispose()
    roughnessMap?.dispose()
    original.normalMap?.dispose()
  }
  assert.equal(keys.size, 2)
})
