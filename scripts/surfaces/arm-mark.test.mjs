import assert from 'node:assert/strict'
import test from 'node:test'
import sharp from 'sharp'
import { createModelIO } from '../assets/gltf.ts'
import { components } from './projection.mjs'

test('Mavic registration is confined to one arm in both poses and leaves the moulding UVs active', async () => {
  const io = await createModelIO()
  for (const pose of ['default','folded']) {
    const root = (await io.read('public/models/dji/mavic-4-pro-'+pose+'.glb')).getRoot()
    const parts = root.listMeshes().flatMap(mesh => mesh.listPrimitives())
    const arm = parts.find(p => p.getMaterial().getName() === 'Folding arm finish')
    const finish = arm.getMaterial()
    assert.ok(parts.some(p => p.getMaterial().getName() === 'Laser mark'))
    assert.equal(finish.getMetallicRoughnessTextureInfo().getTexCoord(),0)
    assert.equal(finish.getNormalTextureInfo().getTexCoord(),0)
    assert.equal(finish.getBaseColorTextureInfo().getTexCoord(),1)
    assert.deepEqual(parts.filter(p => p.getAttribute('TEXCOORD_1')), [arm])

    const uv = arm.getAttribute('TEXCOORD_1')
    assert.equal(uv.getCount(),arm.getAttribute('POSITION').getCount())
    assert.equal(uv.getCount(),arm.getAttribute('TEXCOORD_0').getCount())
    const find = components(uv.getCount(), arm.getIndices().getArray())
    const active = new Set()
    for (let i=0; i<uv.getCount(); i++) {
      const [u,v] = uv.getElement(i,[])
      assert.ok(u>0 && u<1 && v>0 && v<1)
      if (u>.03 || v>.03) active.add(find(i))
    }
    assert.equal(active.size,1)
    const {data,info} = await sharp(finish.getBaseColorTexture().getImage()).raw().toBuffer({resolveWithObject:true})
    let ink = 0
    for (let i=0; i<data.length; i+=info.channels) {
      if (data[i] === 160 && data[i+1] === 160 && data[i+2] === 160) continue
      const x = (i/info.channels % info.width)/info.width
      const y = Math.floor(i/info.channels / info.width)/info.height
      assert.ok(x>.30 && x<.77 && y>.33 && y<.67)
      ink++
    }
    assert.ok(ink>info.width*info.height*.02 && ink<info.width*info.height*.04)
  }
})
