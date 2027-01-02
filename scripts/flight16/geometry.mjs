// Run from the project root with node --import tsx. Geometry only comes from the project GLBs.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { resolve } from 'node:path'
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'meshoptimizer'
import { Matrix3, Matrix4, Vector3 } from 'three'
import { distanceFinish, embeddedFinishes } from './finishes.mjs'
import { applyInspectionPose } from '../../src/spacecraft/assemblies.ts'

const out = resolve(process.argv[2] ?? 'output/spacecraft/flight16/production/build')
mkdirSync(out, { recursive: true })
const { placements } = JSON.parse(readFileSync('src/spacecraft/flight16-layout.json'))
const whiteStage = 'super-heavy-b23', darkStage = 'starship-s43'
const model = async (id, pose, location) => {
  const b = readFileSync('public/models/' + id + '.glb')
  const { scene } = await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).register(embeddedFinishes)
    .parseAsync(b.buffer.slice(b.byteOffset, b.byteOffset + b.length), '')
  if (pose) applyInspectionPose(scene, id)
  if (id === 'starbase-ship-qd' && pose) {
    // Mid-swing, seen nearly end-on in the fixed camera.
    scene.getObjectByName('sqd-swing').rotateY(.41)
  }
  const [x, y, z] = location
  scene.position.set(x, z, -y)
  scene.updateMatrixWorld(true)
  return { scene, pose }
}

// Return to the Z-up basis of the editable Blender files. Flatten linked meshes once,
// never one copy per time sample. Inputs are rigid static meshes with a PBR material.
async function writeModel(label, contents) {
  const objects = []
  let nv = 0, ni = 0
  for (const piece of contents) {
    const { scene, pose } = await piece
    scene.traverseVisible(obj => {
      if (!obj.isMesh) return
      const { index, attributes } = obj.geometry
      if (!index || !attributes.normal || obj.isSkinnedMesh || obj.isInstancedMesh || Array.isArray(obj.material))
        throw Error('Unexpected primitive in ' + obj.name)
      objects.push({ obj, pose })
      nv += attributes.position.count
      ni += index.count
    })
  }
  console.log(label, objects.length, nv, ni / 3)
  const buffer = new ArrayBuffer(8 + 4 * (nv * 11 + ni))
  new Uint32Array(buffer, 0, 2).set([nv, ni])
  const vertices = new Float32Array(buffer, 8, 11 * nv)
  const indices = new Uint32Array(buffer, 8 + vertices.byteLength)
  const m = new Matrix4(), n = new Matrix3(), pos = new Vector3(), normal = new Vector3()
  let v = 0, t = 0
  for (const { obj, pose } of objects) {
    m.makeRotationX(Math.PI / 2).multiply(obj.matrixWorld)
    n.getNormalMatrix(m)
    const [r, g, b, metal, rough] = distanceFinish(obj.material, pose)
    const { attributes: { position: p, normal: a }, index } = obj.geometry
    const start = v / 11
    for (let j = 0; j < p.count; j++) {
      pos.fromBufferAttribute(p, j).applyMatrix4(m)
      normal.fromBufferAttribute(a, j).applyNormalMatrix(n)
      pos.toArray(vertices, v)
      normal.toArray(vertices, v + 3)
      vertices[v + 6] = r
      vertices[v + 7] = g
      vertices[v + 8] = b
      vertices[v + 9] = metal
      vertices[v + 10] = rough
      v += 11
    }
    for (let i = 0; i < index.count; i++) indices[t++] = index.getX(i) + start
  }
  writeFileSync(resolve(out, label + '.mesh'), Buffer.from(buffer))
}
const base = [0, 0, 0]
const ground = ['starbase-tower-2', 'starbase-chopsticks', 'starbase-ship-qd']
if (!process.argv[3] || process.argv[3] === 'vehicles') {
  await writeModel('stack', [model(whiteStage, false, base),
    model(darkStage, false, [0, 0, placements[darkStage][2] - placements[whiteStage][2]])])
  await writeModel('ship', [model(darkStage, true, base)])
  await writeModel('booster', [model(whiteStage, true, base)])
}
if (!process.argv[3] || process.argv[3] === 'ground')
  await writeModel('ground', ground.map(id => model(id, id === 'starbase-ship-qd', placements[id])))
