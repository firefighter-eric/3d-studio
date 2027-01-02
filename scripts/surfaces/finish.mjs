import assert from 'node:assert/strict'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { archiveIntermediate, readIntermediate } from '../assets/archive.mjs'
import { extendGlb, packGlb, unpackGlb } from '../assets/meshopt.mjs'
import { createModelIO } from '../assets/gltf.ts'
import { project } from './projection.mjs'
import { tile } from './tiles.mjs'
import finishes from './finishes.json' with { type: 'json' }

const unit = v => +Math.min(1,Math.max(0,v)).toFixed(6)
const keyOf = name => name.replace(/^Arc\./,'').replace(/\.\d+$/,'')
const coat = 'KHR_materials_clearcoat'

export function assignments(recipe) {
  const groups = new Map()
  for (const [finish,names] of Object.entries(recipe.groups)) {
    assert.ok(Object.hasOwn(finishes,finish), 'Unknown finish ' + finish)
    for (const name of names) {
      assert.ok(!groups.has(name), 'Ambiguous surface ' + name)
      groups.set(name, { ...finishes[finish], ...recipe.tune?.[name], finish })
    }
  }
  return groups
}

function response(material, surface, json) {
  const pbr = material.pbrMetallicRoughness ??= {}
  const { metal, rough, gain } = surface
  // Keep variation between painted panels, cut edges and seams within a family.
  if (!pbr.metallicRoughnessTexture) {
    pbr.metallicFactor = unit(.21*(pbr.metallicFactor ?? 1) + .79*metal)
    pbr.roughnessFactor = unit(.25*(pbr.roughnessFactor ?? 1) + .75*rough)
  }
  if (pbr.baseColorFactor && !material.emissiveTexture) {
    for (let i=0; i<3; i++) pbr.baseColorFactor[i] = unit(pbr.baseColorFactor[i]*gain[i])
  }
  const layer = material.extensions?.[coat]
  if (surface.coat || layer) {
    material.extensions ??= {}
    material.extensions[coat] = { ...layer,
      clearcoatFactor: unit(surface.coat ?? 0),
      clearcoatRoughnessFactor: unit(surface.clear ?? 0) }
    json.extensionsUsed ??= []
    if (!json.extensionsUsed.includes(coat)) json.extensionsUsed.push(coat)
  }
  // Uniform optical coating on selected lens elements. No reflection or
  // lighting is baked into the original pupil or image textures.
  if (surface.filmIor != null) {
    assert.ok(surface.finish === 'optic' && surface.filmIor >= 1 && surface.filmIor <= 2)
    const film = 'KHR_materials_iridescence'
    material.extensions ??= {}
    material.extensions[film] = {
      iridescenceFactor:1, iridescenceIor:surface.filmIor,
      iridescenceThicknessMinimum:400, iridescenceThicknessMaximum:400,
    }
    json.extensionsUsed ??= []
    if (!json.extensionsUsed.includes(film)) json.extensionsUsed.push(film)
  }
  if (material.normalTexture) {
    const normal = material.normalTexture
    normal.scale = +((normal.scale ?? 1) * (surface.normalGain ?? 1.16)).toFixed(6)
  }
  material.extras ??= {}
  material.extras.studioFinish = surface.finish
  return pbr
}

function embedder({json,append}) {
  const indices = new Map()
  return (pattern, part, png) => {
    const name = 'finish-' + pattern + '-' + part
    if (!indices.has(name)) {
      json.images ??= []
      json.textures ??= []
      const source = json.images.push({ name, mimeType:'image/png', bufferView:append(png) })-1
      indices.set(name, json.textures.push({name,source})-1)
    }
    return { index:indices.get(name) }
  }
}

// Per linked mesh, use the first placement's metric scale. A scaled instance
// keeps the same grain attached to it when a hinge moves in the viewer.
function chartBuilder(root, {json,append}) {
  const scales = new Map()
  root.listScenes()[0].traverse(node => {
    const mesh = node.getMesh()
    if (mesh && !scales.has(mesh)) scales.set(mesh, node.getWorldScale().map(Math.abs))
  })
  const meshes = root.listMeshes()
  return ({prim,i,j}, pitch, radius) => {
    const mesh = meshes[i], primitive = mesh.listPrimitives()[j]
    const positions = primitive.getAttribute('POSITION')
    assert.equal(positions.getCount(), json.accessors[prim.attributes.POSITION].count)
    const uv = project(positions.getArray(), primitive.getIndices()?.getArray(), scales.get(mesh), pitch, radius)
    const bufferView = append(Buffer.from(uv.buffer),34962)
    prim.attributes.TEXCOORD_0 = json.accessors.push({
      bufferView, componentType:5126, count:positions.getCount(), type:'VEC2',
    })-1
  }
}

// Keep stencil triangles and replace only their shading normals. For curved
// shoulders use the same (radius, height) meridian as the Blender shell.
function shellSlope(profile, y) {
  if (!profile) return 0
  const i = profile.findIndex(([,h], index) => index && h >= y)
  assert.ok(i > 0 && y >= profile[0][1], 'Print outside shell profile')
  const [r0,h0] = profile[i-1], [r1,h1] = profile[i]
  assert.ok(h1 > h0)
  return (r0-r1)/(h1-h0)
}

function shellPrints({ cylindricalPrints = [], printProfiles = {} }, root, {json,append}) {
  const names = [...cylindricalPrints, ...Object.keys(printProfiles)]
  const seen = new Set()
  let ink
  const meshes = root.listMeshes()
  json.meshes.forEach((mesh,i) => {
    const name = mesh.name?.replace(/-mesh$/, '')
    if (!names.includes(name)) return
    seen.add(name)
    mesh.primitives.forEach((prim,j) => {
      const part = meshes[i].listPrimitives()[j]
      const xyz = part.getAttribute('POSITION').getArray()
      const normal = new Float32Array(xyz.length)
      assert.ok(prim.attributes.NORMAL != null && prim.attributes.TANGENT == null)
      for (let k=0; k<xyz.length; k+=3) {
        const r = Math.hypot(xyz[k],xyz[k+2])
        assert.ok(r>0)
        const slope = shellSlope(printProfiles[name],xyz[k+1])
        const length = Math.hypot(1,slope)
        normal[k] = xyz[k]/r/length
        normal[k+1] = slope/length
        normal[k+2] = xyz[k+2]/r/length
      }
      const bufferView = append(Buffer.from(normal.buffer),34962)
      prim.attributes.NORMAL = json.accessors.push({
        bufferView, componentType:5126, count:normal.length/3, type:'VEC3',
      })-1
      const source = json.materials[prim.material]
      if (source.name === 'carbon') {
        ink ??= json.materials.push({ ...structuredClone(source), name:'carbon-ink' })-1
        prim.material = ink
      }
    })
  })
  assert.deepEqual(seen, new Set(names))
  // The Falcon stencil also needs its own copy of the interstage ink.
  if (cylindricalPrints.length) assert.ok(ink != null)
}

export async function finishGlb(bytes, recipe) {
  // NodeIO returns a Uint8Array view. An uncompressed input passes through
  // unpackGlb unchanged, so retain the view boundaries and Buffer methods.
  const raw = await unpackGlb(Buffer.from(bytes.buffer, bytes.byteOffset, bytes.byteLength))
  const payload = extendGlb(raw)
  const { json } = payload
  const groups = assignments(recipe)
  let chart
  if (recipe.cylindricalPrints || recipe.printProfiles) {
    const io = await createModelIO()
    const root = (await io.readBinary(raw)).getRoot()
    shellPrints(recipe,root,payload)
    chart = chartBuilder(root,payload)
  }
  const bindings = json.materials.map(() => [])
  json.meshes.forEach((mesh,i) => mesh.primitives.forEach((prim,j) => {
    bindings[prim.material].push({prim,i,j})
  }))
  const embed = embedder(payload)
  for (const [i,material] of json.materials.entries()) {
    const key = keyOf(material.name), surface = groups.get(key)
    assert.ok(surface, 'Unassigned material ' + material.name)
    assert.ok(!material.extras?.studioFinish, 'Reapply only to the original export')
    const pbr = response(material,surface,json)
    const { pattern, pitch, bump } = surface
    if (!pattern || recipe.smooth?.includes(key) || pbr.metallicRoughnessTexture) continue
    const parts = bindings[i]
    const oldUV = parts.filter(({prim}) => prim.attributes.TEXCOORD_0 != null)
    if (oldUV.length && oldUV.length !== parts.length) continue
    if (!oldUV.length) {
      if (!chart) {
        const io = await createModelIO()
        chart = chartBuilder((await io.readBinary(raw)).getRoot(),payload)
      }
      const repeat = pitch*(recipe.scale ?? 1)
      for (const part of parts) chart(part,repeat,surface.radius)
    }
    // An existing map owns its UVs. Use those coordinates for gloss variation
    // and preserve the authored normal, tangent basis, decals and emission.
    if (pattern === 'ocean') {
      const { earthRoughness } = await import('../spacecraft/earth.mjs')
      const track = json.images.find(im => im.name === 'earth-track')
      assert.ok(track && oldUV.length, 'Expected the registered Earth plates and UVs')
      const view = json.bufferViews[track.bufferView]
      const start = 28 + raw.readUInt32LE(12) + (view.byteOffset ?? 0)
      const png = await earthRoughness(raw.subarray(start,start+view.byteLength))
      pbr.metallicRoughnessTexture = embed(pattern,'mr',png)
      pbr.roughnessFactor = 1
      continue
    }
    const { png,roughness } = await tile(pattern)
    pbr.metallicRoughnessTexture = embed(pattern,'mr',png.mr)
    pbr.roughnessFactor = unit(pbr.roughnessFactor/roughness)
    if (!material.normalTexture && !oldUV.length) {
      // A new tangent basis on the archived Draco payload could require a
      // vertex split. Keep these projections for roughness and colour only.
      if (parts.some(({prim}) => prim.extensions?.KHR_draco_mesh_compression)) {
        material.extras.studioProjected = true
      } else {
        material.normalTexture = { ...embed(pattern,'normal',png.normal), scale:bump }
      }
    }
    if (png.tint && !pbr.baseColorTexture && !oldUV.length && !material.emissiveTexture) {
      pbr.baseColorTexture = embed(pattern,'tint',png.tint)
    }
  }
  const result = payload.encode()
  const before = raw.subarray(28+raw.readUInt32LE(12))
  const after = result.subarray(28+result.readUInt32LE(12))
  assert.ok(after.subarray(0,before.length).equals(before), 'Original embedded data changed')
  return result
}

// Reusable from each exporter. Re-open the verified archive before web packing.
export async function packFinished(id, bytes, variant = 'default') {
  assert.match(id,/^[a-z0-9-]+$/)
  assert.match(variant,/^[a-z0-9-]+$/)
  const recipe = await readFile(new URL('./recipes/'+id+'.json',import.meta.url),'utf8')
    .catch(error => { if (error.code !== 'ENOENT') throw error })
  if (!recipe) return packGlb(bytes)
  const result = await finishGlb(bytes, JSON.parse(recipe))
  return archiveFinished(id, variant, result)
}

export async function archiveFinished(id, variant, result) {
  assert.match(id,/^[a-z0-9-]+$/)
  assert.match(variant,/^[a-z0-9-]+$/)
  const dir = 'output/surfaces/'+id
  await mkdir(dir,{recursive:true})
  const path = dir+'/'+variant+'.glb'
  await writeFile(path,result,{flag:'wx'}).catch(async error => {
    if (error.code !== 'EEXIST' || !(await readFile(path)).equals(result)) throw error
  })
  await archiveIntermediate(path)
  const restored = await readIntermediate(path)
  assert.ok(restored.equals(result),id+' intermediate changed')
  const website = await packGlb(restored)
  assert.ok((await unpackGlb(website)).equals(restored),id+' package changed')
  return website
}
