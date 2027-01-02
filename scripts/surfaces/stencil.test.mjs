import test from 'node:test'
import assert from 'node:assert/strict'
import { createModelIO } from '../assets/gltf.ts'
import recipe from './recipes/falcon-x.json' with { type:'json' }

test('Falcon X markings follow the shell normal without inheriting the interstage weave', async () => {
  const io = await createModelIO()
  const root = (await io.read('public/models/falcon-x.glb')).getRoot()
  const prints = new Set(recipe.cylindricalPrints)
  let ink = 0, carbon = 0
  for (const mesh of root.listMeshes()) {
    const painted = prints.has(mesh.getName().replace(/-mesh$/, ''))
    for (const part of mesh.listPrimitives()) {
      const mat = part.getMaterial()
      if (mat.getName() === 'carbon') {
        assert.ok(!painted && mat.getNormalTexture())
        carbon++
      }
      if (mat.getName() === 'carbon-ink') {
        assert.ok(painted && !mat.getNormalTexture())
        ink++
      }
      if (!painted) continue
      const xyz = part.getAttribute('POSITION').getArray()
      const n = part.getAttribute('NORMAL').getArray()
      assert.equal(xyz.length,n.length)
      for (let i=0; i<xyz.length; i+=3) {
        const r = Math.hypot(xyz[i],xyz[i+2])
        assert.ok(Math.hypot(n[i]-xyz[i]/r,n[i+1],n[i+2]-xyz[i+2]/r)<1e-6)
      }
    }
  }
  assert.ok(carbon > 0 && ink === 2)
})
