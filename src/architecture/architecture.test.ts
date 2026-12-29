import assert from 'node:assert/strict'
import test from 'node:test'
import { Box3, BoxGeometry, Group, InstancedMesh, Matrix4, Mesh, MeshStandardMaterial, PerspectiveCamera, Vector3 } from 'three'
import { exteriorNear } from '../components/orbitFraming'
import { arrange, measure, streetView } from '../scale/layout'
import { comparisonHash } from '../scale/links'
import { readRoute } from '../data/navigation'
import { DEFAULT_MODEL_FILTERS, filterModels, libraryModelById } from '../data/model-library'
import { buildings, envelope, shadowFloor, study } from './specs'
import { batchBuilding } from './Building'
import { poolMirror } from './LakeReflection'
import { frameShot } from './framing'
import published from './published.json'

test('building links, photo credits and camera presets are available for the exact asset list', () => {
  assert.deepEqual(Object.keys(published), buildings)
  const set = filterModels({ ...DEFAULT_MODEL_FILTERS, type:'building', brand:'architecture', source:'reconstructed' })
  assert.deepEqual(new Set(set.map(b=>b.id)),new Set(buildings))
  for (const id of buildings) {
    const record = study(id), model = libraryModelById[id]
    assert.equal(model.triangles,envelope(id).triangles)
    assert.ok(record.sources.length>1)
    for (const [label,url] of record.sources) assert.ok(label && /^https?:/.test(new URL(url).protocol))
    assert.ok(record.shots.hero && Object.keys(record.shots).length>=4)
    for (const shot of Object.values(record.shots)) {
      assert.ok(shot.label && shot.lens>0 && shot.eye.length===3 && shot.at.length===3)
      assert.ok(shot.frame[0]>0 && shot.frame[1]>0)
    }
    if (record.shotGroups) {
      const menu = Object.values(record.shotGroups).flat()
      assert.deepEqual(menu.sort(), Object.keys(record.shots).sort(), id + ' lists each shot exactly once')
    }
    assert.deepEqual(readRoute(comparisonHash([id])).comparison?.ids,[id])
    const [width,height,depth] = envelope(id).size
    const box = new Box3().setFromCenterAndSize(new Vector3(0,height/2,0),new Vector3(width,height,depth))
    const reference = { subject:'person' as const, bounds:new Box3(new Vector3(-.24,0,-.13),new Vector3(.24,1.75,.13)) }
    const row = arrange([{subject:id,bounds:box},reference])
    const person = row.items.find(s=>s.subject==='person')!
    assert.ok(row.street && Number.isFinite(row.street.length()))
    assert.equal(person.x,row.street.x)
    assert.ok(person.height===1.75 && Math.abs(streetView(row.street).position.y-row.street.y-1.62)<.0001)
    const multi = arrange([{subject:id,bounds:box},reference,{subject:'tesla-model-3',bounds:box}])
    assert.equal(multi.street,undefined)
    assert.ok(multi.width>width*2)
  }
})

test('the exterior shadow follows the plinth and returns to the shaft bottom in section', () => {
  const m = study('great-pyramid-giza')
  assert.equal(shadowFloor(m, m.shots.hero.hide), 40.329)
  assert.equal(shadowFloor(m, m.shots.north.hide), 40.329)
  assert.equal(shadowFloor(m, m.shots.meridian.hide), 0)
  assert.equal(shadowFloor(m, m.shots.horizon.hide), null)
  assert.equal(shadowFloor(m), 0)
  assert.equal(shadowFloor(study('colosseum')), 0)
})

test('the Giza section drawing stays out of scale comparisons while the shaft fixes the datum', () => {
  const id = 'great-pyramid-giza'
  const model = study(id)
  const ground = model.grade!
  const scene = new Group()
  const underground = new Mesh(new BoxGeometry(2,ground,2))
  underground.position.y = ground / 2
  underground.userData.display_layer = 'underground'
  const summit = new Mesh(new BoxGeometry(10,1,10))
  summit.position.y = ground + 137
  const drawing = new Mesh(new BoxGeometry(80,12,.02))
  drawing.userData.display_layer = 'earth'
  const section = new Mesh(new BoxGeometry(.02,12,120))
  section.userData.display_layer = 'section-wall'
  scene.add(underground, summit, drawing, section)
  const batch = batchBuilding(scene)
  batch.setHidden(model.metricHide)
  const bounds = measure(batch.root)
  assert.equal(bounds.max.x, 5)
  assert.equal(bounds.max.z, 5)
  assert.ok(Math.abs(bounds.min.y) < .001)
  const row = arrange([{ subject:id, bounds }])
  assert.ok(row.street && Math.abs(row.street.y) < .001)
  assert.equal(row.floor, -41.6)
  batch.setHidden(model.shots.meridian.hide)
  assert.equal(measure(batch.root).max.z, 60)
  batch.dispose()
})

test('the theatre reflection follows both water meshes without changing the shared geometry', () => {
  const root = new Group()
  const shell = new BoxGeometry(1,.01,3).translate(2,7.4,0)
  const roof = new BoxGeometry(1,.01,5).translate(-2,7.4,1)
  const first = new MeshStandardMaterial(), second = new MeshStandardMaterial()
  const names = ['Arc.lake-water', 'Arc.gallery-water']
  first.name = 'Arc.lake-water'
  second.name = 'Arc.gallery-water'
  root.add(new Mesh(shell, first))
  assert.equal(poolMirror(root,7.4,names), undefined)
  root.add(new Mesh(roof, second))
  const before = new Box3().setFromObject(root)
  const mirror = poolMirror(root,7.4,names)
  assert.ok(mirror)
  const copy = new Box3().setFromObject(mirror)
  assert.ok(copy.getSize(new Vector3()).distanceTo(before.getSize(new Vector3())) < .0001)
  assert.ok(Math.abs(copy.min.y - before.min.y - .009) < .0001)
  assert.ok(new Box3().setFromObject(root).equals(before))
  assert.notEqual(mirror.geometry.attributes.position.array, shell.attributes.position.array)
  mirror.geometry.dispose()
  mirror.dispose()
  shell.dispose()
  roof.dispose()
  first.dispose()
  second.dispose()
})

test('the Taj channel reflects only its own surface, keeping the raised tank separate', () => {
  const pool = study('taj-mahal').reflectingPool
  assert.ok(pool)
  const root = new Group()
  const basin = new MeshStandardMaterial(), channel = new MeshStandardMaterial()
  basin.name = 'Arc.edge-water'
  channel.name = 'Arc.charbagh-water.001'
  const tank = new BoxGeometry(17, .02, 17).translate(0, 7.797, 204.1)
  root.add(new Mesh(tank, basin))
  assert.equal(poolMirror(root, pool.level, pool.materials), undefined)
  const rill = new BoxGeometry(5.088, .004, 128.331).translate(0, 7.076, 127.9345)
  const source = new Mesh(rill, channel)
  root.add(source)
  const before = new Box3().setFromObject(source)
  const mirror = poolMirror(root, pool.level, pool.materials)
  assert.ok(mirror)
  const bounds = new Box3().setFromObject(mirror)
  assert.ok(bounds.getSize(new Vector3()).distanceTo(before.getSize(new Vector3())) < .0001)
  assert.ok(Math.abs(mirror.position.y - 7.085) < .0001)
  assert.ok(new Box3().setFromObject(source).equals(before))
  assert.notEqual(mirror.geometry.attributes.position.array, rill.attributes.position.array)
  mirror.geometry.dispose()
  mirror.dispose()
  tank.dispose()
  rill.dispose()
  basin.dispose()
  channel.dispose()
})

test('distant cladding resolves at millimetre depth while close-ups keep their near plane', () => {
  const camera = new PerspectiveCamera(40, 1.3, .55, 7200)
  const box = new Box3(new Vector3(-85, 0, -112), new Vector3(85, 172, 112))
  camera.position.set(0, 124, 550)
  const near = exteriorNear(camera, box, camera.near)
  assert.ok(near < 550-112)
  camera.near = near
  camera.updateProjectionMatrix()
  const depth24 = (z: number) =>
    Math.round((new Vector3(0,0,-z).applyMatrix4(camera.projectionMatrix).z + 1) / 2 * (2 ** 24 - 1))
  assert.ok(depth24(575.003) > depth24(575))
  camera.position.set(0, 1.62, 110)
  assert.equal(exteriorNear(camera, box, .003), .003)
  camera.position.z = 113
  camera.aspect = 5
  assert.ok(exteriorNear(camera, box, .003) < .1)
  assert.equal(exteriorNear(camera, new Box3(), .003), .003)
})

test('batching linked glass and cladding keeps every vertex in its original world position', () => {
  const scene = new Group(), group = new Group(), box = new BoxGeometry(2,4,1)
  const glass = new MeshStandardMaterial({transparent:true,opacity:.52})
  scene.add(group)
  group.position.set(.8,16.2,-2)
  group.rotation.y = .59
  for (let i=0;i<5;i++) {
    const copy = new Mesh(box,glass)
    copy.position.set(i*5,2,0)
    copy.rotation.y = .14*i
    group.add(copy)
  }
  group.add(new Mesh(box,new MeshStandardMaterial()))
  const before = measure(scene)
  const model = batchBuilding(scene)
  assert.equal(model.root.children.length,2)
  const after = measure(model.root)
  assert.ok(before.min.distanceTo(after.min)<.00001 && before.max.distanceTo(after.max)<.00001)
  model.dispose()
  assert.ok(scene.children[0]===group && group.children.length===6)
  assert.ok(before.equals(measure(scene)))
})

test('cutaways split shared geometry by inherited layers and restore the complete model', () => {
  const scene = new Group(), roof = new Group(), membrane = new Group()
  const geometry = new BoxGeometry(.37, .44, .03), material = new MeshStandardMaterial()
  const panel = (name: string) => {
    const mesh = new Mesh(geometry, material)
    mesh.name = name
    return mesh
  }
  const surface = panel('display')
  surface.userData.display_layer = 'light'
  roof.userData.display_layer = 'dome'
  membrane.userData.display_layer = 'skin'
  const mirrored = panel('return')
  mirrored.scale.x = -1
  membrane.add(panel('tile'), panel('copy'), mirrored)
  roof.add(membrane, panel('truss'))
  scene.add(surface, roof, panel('column'))

  const model = batchBuilding(scene)
  const visible = () => model.root.children.filter(p => p.visible).map(p => p.name).sort()
  const full = ['column', 'display', 'return', 'tile', 'truss']
  assert.deepEqual(visible(), full)
  const tiles = model.root.getObjectByName('tile')
  assert.ok(tiles instanceof InstancedMesh && tiles.count === 2)
  model.setHidden(['light', 'skin'])
  assert.deepEqual(visible(), ['column', 'truss'])
  model.setHidden(['dome'])
  assert.deepEqual(visible(), ['column', 'display'])
  // A second canvas can show the same cached GLB at full scale.
  const comparison = batchBuilding(scene)
  assert.ok(comparison.root.children.every(p => p.visible))
  assert.deepEqual(visible(), ['column', 'display'])
  model.setHidden()
  assert.deepEqual(visible(), full)
  scene.traverse(p => assert.ok(p.visible))
  comparison.dispose()
  model.dispose()
  geometry.dispose()
  material.dispose()
})

test('opposite grandstand quadrants keep winding and position when batched', () => {
  const scene = new Group(), group = new Group()
  group.position.set(19,6.087,-42)
  group.rotation.y = .33
  scene.add(group)
  const seat = new BoxGeometry(.44,.87,.51), material = new MeshStandardMaterial()
  seat.translate(63.57,.44,97.11)
  for (const [x,z] of [[1,1],[1,-1],[-1,1],[-1,-1]]) {
    const part = new Mesh(seat,material)
    part.scale.set(x,1,z)
    group.add(part)
  }
  const before = measure(scene)
  const model = batchBuilding(scene)
  const after = measure(model.root)
  assert.equal(model.root.children.length,2)
  assert.ok(before.min.distanceTo(after.min)<.00001 && before.max.distanceTo(after.max)<.00001)
  const remaining = new Set(group.children)
  for (const batch of model.root.children) {
    assert.ok(batch instanceof InstancedMesh)
    const local = new Matrix4()
    for (let i=0; i<batch.count; i++) {
      batch.getMatrixAt(i,local)
      assert.ok(local.determinant()>0)
      const world = local.premultiply(batch.matrixWorld)
      const match = [...remaining].find(p=>p.matrixWorld.elements.every((v,j)=>Math.abs(v-world.elements[j])<.00001))
      assert.ok(match)
      remaining.delete(match)
    }
  }
  assert.equal(remaining.size,0)
  model.dispose()
  seat.dispose()
  material.dispose()
})

test('a portrait crop cannot back a stadium visitor through the seats or gallery wall', () => {
  const bounds = new Box3(new Vector3(-148.2,0,-166.15),new Vector3(148.2,69.21,166.15))
  const { shots } = study('beijing-national-stadium')
  for (const name of ['stairs','infield','film','gallery','track','terrace']) {
    const shot = shots[name]
    const [x,y,z] = shot.eye
    for (const [w,h] of [[390,580],[630,683],[1536,864]]) {
      const { eye,target,fov,maxPolarAngle } = frameShot(shot,bounds,w,h,false)
      assert.deepEqual(eye.toArray(),[x,z,-y])
      assert.ok(eye.clone().sub(target).angleTo(new Vector3(0,1,0))<=maxPolarAngle)
      assert.ok(fov>0 && fov<=94.001)
    }
  }
  const hero = frameShot(shots.hero,bounds,390,640,true)
  assert.ok(hero.fov<=65.001)
  assert.ok(hero.eye.distanceTo(hero.target)>new Vector3(...shots.hero.eye).distanceTo(new Vector3(...shots.hero.at)))
})

test('a low exterior shot stays above grade when the viewport is taller than the reference', () => {
  const bounds = new Box3(new Vector3(-104,0,-108),new Vector3(145,112,106))
  const shot = study('sphere-las-vegas').shots.grid
  const [x,y,z] = shot.eye
  const position = new Vector3(x,z,-y)
  assert.ok(!bounds.containsPoint(position))
  for (const [w,h] of [[1500,844],[630,683],[356,603]]) {
    const { eye, target, fov, maxPolarAngle } = frameShot(shot,bounds,w,h,false)
    assert.deepEqual(eye, position)
    assert.ok(eye.y > 0 && eye.y < target.y)
    assert.ok(eye.clone().sub(target).angleTo(new Vector3(0,1,0)) <= maxPolarAngle)
    assert.ok(fov > 0 && fov <= 94.001)
  }
})

test('the cross and tower tips clear the shot picker on a narrow touch screen', () => {
  for (const id of ['sagrada-familia','burj-khalifa','eiffel-tower','shanghai-tower'] as const) {
    const [width,height,depth] = envelope(id).size
    const bounds = new Box3(new Vector3(-width/2,0,-depth/2),new Vector3(width/2,height,depth/2))
    for (const [w,h] of [[286,468],[356,557],[480,520],[662,510]]) {
      const { eye,target,fov } = frameShot(study(id).shots.hero,bounds,w,h,true)
      const camera = new PerspectiveCamera(fov,w/h,.05,1e5)
      camera.position.copy(eye)
      camera.lookAt(target)
      camera.updateMatrixWorld()
      const top = new Vector3(0,height,0).project(camera)
      assert.ok((1-top.y)*h/2 > 124, id+' at '+w+'×'+h)
    }
  }
})
