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

test('C101 ink follows both slopes of the capsule including the upper tip of the X', async () => {
  const io = await createModelIO()
  const root = (await io.read('public/models/dragon-c101.glb')).getRoot()
  const mesh = root.listMeshes().find(m => m.getName() === 'c101-lettering-mesh')
  const bands = new Set()
  for (const part of mesh.listPrimitives()) {
    const xyz = part.getAttribute('POSITION').getArray()
    const n = part.getAttribute('NORMAL').getArray()
    assert.equal(n.length, xyz.length)
    for (let i=0; i<xyz.length; i+=3) {
      const r = Math.hypot(xyz[i],xyz[i+2])
      // Two segments of C1 from scripts/spacecraft/c101.py.
      const slope = xyz[i+1] <= 2.776 ? (1.55-1.165)/(2.776-1.409) : (1.165-1.144)/(2.826-2.776)
      bands.add(slope)
      const len = Math.hypot(1,slope)
      assert.ok(Math.hypot(n[i]-xyz[i]/r/len,n[i+1]-slope/len,n[i+2]-xyz[i+2]/r/len) < 1e-6)
    }
  }
  assert.equal(bands.size, 2)
})
