import { createHash } from 'node:crypto'
import { readFile, writeFile } from 'node:fs/promises'
import { NodeIO } from '@gltf-transform/core'
import { EXTMeshoptCompression, KHRMaterialsClearcoat, KHRMaterialsEmissiveStrength, KHRMaterialsSpecular } from '@gltf-transform/extensions'
import { MeshoptDecoder } from 'meshoptimizer'
import { dedup, getBounds, prune, weld } from '@gltf-transform/functions'
import { prepare } from './prepare.mjs'
import { readIntermediate } from '../assets/archive.mjs'
import { packFinished } from '../surfaces/finish.mjs'
import type { SPACECRAFT } from '../../src/spacecraft/specs.ts'

const hash = (bytes: Uint8Array) => createHash('sha256').update(bytes).digest('hex')

export async function pack(spec: typeof SPACECRAFT[number], replay: boolean) {
  const { id } = spec
  if (replay) await prepare(id, 'build')
  const raw = 'output/spacecraft/' + id + '/' + id
  const io = new NodeIO().registerExtensions([KHRMaterialsEmissiveStrength, KHRMaterialsClearcoat, EXTMeshoptCompression])
    .registerDependencies({ 'meshopt.decoder': MeshoptDecoder })
  if (id === 'flight16-earth') io.registerExtensions([KHRMaterialsSpecular])
  const document = await io.readBinary(await readIntermediate(raw + '.glb'))
  const root = document.getRoot(), [scene] = root.listScenes()
  if (root.listScenes().length !== 1 || scene.getName().replace(/\.\d+$/, '') !== 'Flight | ' + id ||
      scene.listChildren().length !== 1 || scene.listChildren()[0].getExtras().part !== id) {
    throw Error('Unexpected scene in ' + id)
  }
  scene.setName(spec.name)
  for (const object of root.listNodes()) {
    const {part, ...props} = object.getExtras()
    if (typeof part !== 'string') throw Error('Unknown part ' + object.getName())
    // Object and material names in a shared Blender session may have .001 suffixes.
    // Restore the published rig names before Three.js assigns instance suffixes.
    object.setName(part).setExtras(props)
    object.getMesh()?.setName(part + '-mesh')
  }
  // A linked Blender master may be emitted after its copies. Flight rigs use
  // the physical order of the numbered pivots, including the outer twenty.
  for (const assembly of root.listNodes()) {
    if (!assembly.getExtras().engineCount) continue
    const engines = assembly.listChildren().sort((a,b) => a.getName().localeCompare(b.getName()))
    if (engines.length !== assembly.getExtras().engineCount) throw Error('Engine array size changed')
    for (const engine of engines) assembly.removeChild(engine)
    for (const engine of engines) assembly.addChild(engine)
  }
  const vehicle = scene.listChildren()[0]
  vehicle.setExtras({...vehicle.getExtras(), title: spec.name, configuration: spec.configuration,
    authoring: 'Blender MCP', engineeringAccuracy: false})
  for (const mat of root.listMaterials()) {
    mat.setName(mat.getName().replace(/^Space\./, '').replace(/\.\d+$/, ''))
  }
  // Preserve hinge origins and linked engine meshes for both the viewer and animation.
  await document.transform(weld(), dedup(), prune({ keepLeaves: true, keepAttributes: true }))
  const bytes = await packFinished(id, await io.writeBinary(document))
  const output = (await io.readBinary(bytes)).getRoot()
  const bounds = getBounds(output.listScenes()[0])
  const dimensions = bounds.max.map((x, i) => x - bounds.min[i])
  let triangles = 0, meshes = 0, hullTiles = 0
  for (const node of output.listNodes()) {
    hullTiles += Number(node.getExtras().tileCount || 0)
    for (const primitive of node.getMesh()?.listPrimitives() ?? []) {
      triangles += (primitive.getIndices() ?? primitive.getAttribute('POSITION')!).getCount() / 3
      meshes++
    }
  }
  if (!triangles || Math.abs(dimensions[1] - spec.height) > .1 || Math.abs(bounds.min[1]) > .05 ||
      bytes.length >= 12 * 1024 * 1024) throw Error(JSON.stringify({ id, bounds, bytes: bytes.length, triangles }))
  await writeFile('public/models/' + id + '.glb', bytes)
  const record = { bytes: bytes.length, triangles, meshes, hullTiles, dimensions, units:'metres',
    sha256: hash(await readFile('public/models/' + id + '.glb')), builder: 'Blender MCP' }
  console.log(id, record)
  return record
}
