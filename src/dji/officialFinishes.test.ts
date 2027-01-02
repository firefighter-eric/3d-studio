import test from 'node:test'
import assert from 'node:assert/strict'
import {
  Group, Mesh, MeshBasicMaterial, MeshPhysicalMaterial, MeshStandardMaterial, ShaderLib, Texture,
} from 'three'
import type { DjiId } from './specs'
import { applyOfficialFinish } from './officialFinishes'

function atlas(id: DjiId, name: string) {
  const packed = new Texture()
  const source = new MeshStandardMaterial({ name, metalnessMap: packed, roughnessMap: packed, normalMap: new Texture() })
  source.normalScale.set(1, -1)
  const model = new Group()
  const shell = new Mesh(undefined, source)
  const fitting = new Mesh(undefined, [source, new MeshBasicMaterial()])
  const original = fitting.material
  model.add(shell, fitting)
  let disposed = 0
  packed.addEventListener('dispose', () => assert.fail('shared texture released'))
  source.addEventListener('dispose', () => assert.fail('source material released'))
  const cleanup = applyOfficialFinish(model, id)
  assert.ok(cleanup)
  const material = shell.material
  assert.notEqual(source, material)
  assert.equal(fitting.material[0], material)
  assert.equal(fitting.material[1], original[1])
  assert.equal(material.normalMap, source.normalMap)
  assert.equal(material.roughnessMap, packed)
  assert.equal(material.metalnessMap, packed)
  assert.deepEqual(source.normalScale.toArray(), [1, -1])
  assert.ok(material.normalScale.x > 1 && material.normalScale.y === -material.normalScale.x)
  assert.equal(source.color.getHex(), 0xffffff)
  const shader = { fragmentShader: ShaderLib.standard.fragmentShader }
  type Args = Parameters<MeshStandardMaterial['onBeforeCompile']>
  material.onBeforeCompile(shader as Args[0], {} as Args[1])
  const body = shader.fragmentShader
  const position = body.indexOf('float finishCenter')
  assert.ok(position > body.indexOf('#include <roughnessmap_fragment>'))
  assert.ok(position > body.indexOf('#include <metalnessmap_fragment>'))
  assert.ok(position < body.indexOf('#include <normal_fragment_begin>'))
  assert.match(body, /smoothstep\(0.18, 0.83, metalnessFactor\)/)
  assert.notEqual(source.customProgramCacheKey(), material.customProgramCacheKey())
  material.addEventListener('dispose', () => { disposed++ })
  cleanup()
  assert.equal(disposed, 1)
  assert.equal(shell.material, source)
  assert.equal(fitting.material, original)
  return material.customProgramCacheKey()
}

test('Inspire 3 separates the atlas highlights and keeps the optical cover transparent', () => {
  atlas('dji-inspire-3', 'default')
  const glass = new MeshPhysicalMaterial({ name: 'PBR', transparent: true, opacity: .21, depthWrite: false })
  const axle = new MeshPhysicalMaterial({ name: '转轴' })
  const copper = new MeshPhysicalMaterial({ name: '铜线' })
  const model = new Mesh(undefined, [glass, axle, copper])
  for (let pass = 0; pass < 2; pass++) {
    const cleanup = applyOfficialFinish(model, 'dji-inspire-3')
    const [window, shaft, winding] = model.material
    assert.equal(window.opacity, glass.opacity)
    assert.equal(window.transparent, true)
    assert.equal(window.depthWrite, false)
    assert.ok(window.roughness < .15 && shaft.roughness > window.roughness)
    assert.ok(winding.metalness > shaft.metalness)
    assert.ok(winding.color.r > winding.color.b)
    cleanup!()
    assert.deepEqual(model.material, [glass, axle, copper])
  }
  assert.equal(applyOfficialFinish(model, 'dji-mavic-4-pro'), undefined)
  assert.equal(model.material[0], glass)
})

test('RS 4 Pro keeps the camera translucent, the grip matte and the connectors metallic', () => {
  assert.notEqual(atlas('dji-rs-4-pro', 'ronin704'), atlas('dji-inspire-3', 'default'))
  const camera = new MeshStandardMaterial({ name: 'cam', opacity: .5, transparent: true })
  const cable = new MeshStandardMaterial({ name: 'usb' })
  const plug = new MeshStandardMaterial({ name: 'jinshu' })
  const model = new Mesh(undefined, [camera, cable, plug])
  const cleanup = applyOfficialFinish(model, 'dji-rs-4-pro')
  const [guide, sheath, connector] = model.material
  assert.equal(guide.opacity, .5)
  assert.equal(guide.transparent, true)
  assert.ok(sheath.roughness > connector.roughness && sheath.metalness < connector.metalness)
  cleanup!()
  assert.equal(model.material[1], cable)
})

test('RS 4 Mini tones down the body specular response and preserves the printed mask', () => {
  atlas('dji-rs-4-mini', 'jishen')
  const packed = new Texture()
  const body = new MeshPhysicalMaterial({ name: 'jishen', metalnessMap: packed, roughnessMap: packed })
  body.specularColor.setScalar(2)
  const decal = new MeshPhysicalMaterial({ name: '材质.002', transparent: true, map: new Texture() })
  const model = new Mesh(undefined, [body, decal])
  const cleanup = applyOfficialFinish(model, 'dji-rs-4-mini')
  assert.ok(model.material[0].specularColor.r < body.specularColor.r)
  assert.equal(model.material[1].transparent, true)
  assert.equal(model.material[1].map, decal.map)
  cleanup!()
  assert.equal(body.specularColor.r, 2)
})
