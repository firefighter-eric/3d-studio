import assert from 'node:assert/strict'
import { readFile, readdir } from 'node:fs/promises'
import test from 'node:test'
import { Document, NodeIO } from '@gltf-transform/core'
import { draco } from '@gltf-transform/functions'
import sharp from 'sharp'
import { createModelIO } from '../assets/gltf.ts'
import { assignments, finishGlb } from './finish.mjs'
import { project } from './projection.mjs'
import { tile } from './tiles.mjs'
import finishes from './finishes.json' with { type: 'json' }

test('metric charts retain the front and perpendicular returns of indexed and separate parts', () => {
  const vertices = [1,0,0, 2,0,0, 2,1,0, 2,1,1, 9,0,2, 9,0,4, 9,3,2]
  const indices = [0,1,2, 1,2,3, 4,5,6]
  const uv = project(vertices,indices,[1,1,1],.5)
  assert.equal(uv.length,14)
  for (let i=0; i<indices.length; i+=3) {
    const [a,b,c] = indices.slice(i,i+3).map(k => k*2)
    const area = (uv[b]-uv[a])*(uv[c+1]-uv[a+1])-(uv[c]-uv[a])*(uv[b+1]-uv[a+1])
    assert.ok(Math.abs(area)>.1)
  }
  const flat = project(vertices.slice(0,9),null,[3,2,1],.5)
  assert.deepEqual([...flat],[0,0,6,0,6,-4])
})

test('shallow floor-plate faces survive Float32 UV storage and a flipped texture origin', () => {
  const positions = [-7,0,0, .125,0,-17, 1.125000238418579,0,-16, 2.125,0,-15]
  const triangles = [0,1,2, 1,2,3]
  const uv = project(positions,triangles,[1,1,1],1)
  for (const flip of [false,true]) {
    const v = i => flip ? Math.fround(1-uv[i]) : uv[i]
    assert.notEqual((uv[4]-uv[2])*(v(7)-v(3)),(uv[6]-uv[2])*(v(5)-v(3)))
  }
  assert.deepEqual(triangles,[0,1,2, 1,2,3])
  assert.deepEqual(positions,[-7,0,0, .125,0,-17, 1.125000238418579,0,-16, 2.125,0,-15])
})

test('Draco compression alone does not disable relief on architectural finishes', async () => {
  // Use the same compressed, untextured mesh for both paths. The material
  // contract determines whether the model requires precomputed tangents.
  const doc = new Document()
  const buffer = doc.createBuffer()
  const pos = doc.createAccessor().setBuffer(buffer).setType('VEC3')
    .setArray(new Float32Array([0,0,0, 1,0,0, 0,1,0]))
  const indices = doc.createAccessor().setBuffer(buffer).setType('SCALAR')
    .setArray(new Uint16Array([0,1,2]))
  const face = doc.createPrimitive().setMaterial(doc.createMaterial('panel'))
    .setAttribute('POSITION', pos).setIndices(indices)
  doc.createScene().addChild(doc.createNode().setMesh(doc.createMesh().addPrimitive(face)))
  const io = await createModelIO({encodeDraco:true})
  await doc.transform(draco())
  const source = Buffer.from(await io.writeBinary(doc))
  const json = bytes => JSON.parse(bytes.toString('utf8',20,20+bytes.readUInt32LE(12)))
  const original = json(source).meshes[0].primitives[0].extensions.KHR_draco_mesh_compression
  assert.ok(original)
  for (const files of [undefined, ['architecture/test'], ['dji/test']]) {
    const output = json(await finishGlb(source, {files,groups:{paintedSteel:['panel']}}))
    const primitive = output.meshes[0].primitives[0]
    const material = output.materials[0]
    assert.deepEqual(primitive.extensions.KHR_draco_mesh_compression,original)
    assert.ok(primitive.attributes.TEXCOORD_0 != null)
    assert.ok(material.pbrMetallicRoughness.metallicRoughnessTexture)
    if (files?.[0] === 'dji/test') {
      assert.equal(material.normalTexture,undefined)
      assert.equal(material.extras.studioProjected,true)
    } else {
      assert.ok(material.normalTexture)
      assert.equal(material.extras.studioProjected,undefined)
    }
  }
})

test('an unpacked NodeIO view and its Buffer slice produce identical finishes', async () => {
  const doc = new Document()
  const xyz = doc.createAccessor().setType('VEC3').setBuffer(doc.createBuffer())
    .setArray(new Float32Array([0,0,0, 1,0,0, 0,1,0]))
  const face = doc.createPrimitive().setMaterial(doc.createMaterial('panel')).setAttribute('POSITION', xyz)
  doc.createScene().addChild(doc.createNode().setMesh(doc.createMesh().addPrimitive(face)))
  const bytes = await new NodeIO().writeBinary(doc)
  const storage = new Uint8Array(bytes.length+16).fill(123)
  storage.set(bytes,8)
  const recipe = { groups:{ sign:['panel'] } }
  const result = await finishGlb(storage.subarray(8,-8),recipe)
  assert.deepEqual(result, await finishGlb(Buffer.from(bytes),recipe))
  assert.deepEqual(storage.subarray(8,-8),new Uint8Array(bytes))
})

test('optical tint follows an offset lens radius without overriding vertex colours', async () => {
  const doc = new Document()
  const pos = doc.createAccessor().setType('VEC3').setBuffer(doc.createBuffer())
    .setArray(new Float32Array([1,-2,0, 5,-2,0, 3,0,0, 3,-4,0, 3,-2,1, 4,-2,1]))
  const face = doc.createPrimitive().setMaterial(doc.createMaterial('lens')).setAttribute('POSITION',pos)
  doc.createScene().addChild(doc.createNode().setMesh(doc.createMesh().addPrimitive(face)))
  const radialTint = [[0,1,1,1],[.5,.5,.25,.75],[1,0,0,0]]
  const recipe = { groups:{ optic:['lens'] }, tune:{ lens:{ radialTint, coat:0 } } }
  const io = new NodeIO()
  const output = await io.readBinary(await finishGlb(await io.writeBinary(doc), recipe))
  const prim = output.getRoot().listMeshes()[0].listPrimitives()[0]
  assert.deepEqual(prim.getAttribute('POSITION').getArray(),pos.getArray())
  assert.deepEqual([...prim.getAttribute('COLOR_0').getArray()], [...Array(12).fill(0),1,1,1,.5,.25,.75])
  face.setAttribute('COLOR_0',pos)
  await assert.rejects(finishGlb(await io.writeBinary(doc),recipe), /COLOR_0/)
})

test('periodic relief is normalized and roughness does not change metalness', async () => {
  for (const pattern of new Set(Object.values(finishes).map(f=>f.pattern).filter(Boolean))) {
    const {png,size,roughness} = await tile(pattern)
    const normal = await sharp(png.normal).raw().toBuffer()
    const mr = await sharp(png.mr).raw().toBuffer()
    assert.equal(normal.length,size*size*3)
    assert.equal(mr.length,normal.length)
    assert.ok(roughness>.6 && roughness<.95)
    let min=255, max=0, slope=0
    for (let i=0; i<normal.length; i+=3) {
      const x=normal[i]-127.5, y=normal[i+1]-127.5, z=normal[i+2]-127.5
      if (z<=0 || Math.abs(Math.hypot(x,y,z)-127.5)>.9 || mr[i]!==255 || mr[i+2]!==255) assert.fail(pattern)
      min = Math.min(min,mr[i+1])
      max = Math.max(max,mr[i+1])
      slope = Math.max(slope,Math.abs(x),Math.abs(y))
    }
    assert.ok(max-min>22 && slope>2,pattern)
  }
})

test('each finish recipe matches the shipped materials and uses only embedded detail', async () => {
  const dir = 'scripts/surfaces/recipes'
  for (const file of await readdir(dir)) {
    if (!file.endsWith('.json')) continue
    const id = file.slice(0,-5)
    const recipe = JSON.parse(await readFile(dir+'/'+file,'utf8'))
    const groups = assignments(recipe)
    const used = new Set()
    for (const path of recipe.files ?? ['architecture/'+id]) {
      assert.match(path,/^[a-z0-9-]+(\/[a-z0-9-]+)?$/)
      const bytes = await readFile('public/models/'+path+'.glb')
      const json = JSON.parse(bytes.toString('utf8',20,20+bytes.readUInt32LE(12)))
      assert.ok(json.materials.length)
      for (const m of json.materials) {
        const name = m.name.replace(/^Arc\./,'').replace(/\.\d+$/,'')
        assert.ok(groups.has(name),path+' '+name)
        assert.equal(m.extras.studioFinish,groups.get(name).finish)
        used.add(name)
        const filmIor = groups.get(name).filmIor
        if (filmIor != null) {
          assert.ok(json.extensionsUsed.includes('KHR_materials_iridescence'))
          const film = m.extensions.KHR_materials_iridescence
          assert.equal(film.iridescenceFactor,1)
          assert.equal(film.iridescenceIor,filmIor)
          assert.equal(film.iridescenceThicknessMinimum,400)
          assert.equal(film.iridescenceThicknessMaximum,400)
        }
        const p = m.pbrMetallicRoughness
        for (const value of [p.metallicFactor??1,p.roughnessFactor??1,...(p.baseColorFactor??[])]) {
          assert.ok(value>=0 && value<=1,path+' '+name)
        }
      }
      for (const mesh of json.meshes) for (const prim of mesh.primitives) {
        const mat = json.materials[prim.material]
        for (const link of [mat.normalTexture,mat.pbrMetallicRoughness.metallicRoughnessTexture]) {
          if (!link) continue
          const uv = prim.attributes['TEXCOORD_'+(link.texCoord??0)]
          assert.equal(json.accessors[uv].count,json.accessors[prim.attributes.POSITION].count)
          const texture = json.textures[link.index]
          const image = json.images[texture.source ?? texture.extensions?.EXT_texture_webp?.source]
          assert.ok(!image.uri && json.bufferViews[image.bufferView])
        }
      }
      if (id==='apple-park') {
        assert.ok(json.images.length>=30)
        await assert.rejects(finishGlb(bytes,recipe),/original export/)
      }
    }
    assert.deepEqual(used,new Set(groups.keys()),id)
    for (const name of [...(recipe.smooth??[]),...Object.keys(recipe.tune??{})]) assert.ok(used.has(name),name)
  }
})
