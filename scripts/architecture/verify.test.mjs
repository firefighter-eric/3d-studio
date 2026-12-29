import test from 'node:test'
import sharp from 'sharp'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { assemblies } from './assemblies.mjs'
import { catalogue, checkComponents, digest, directory, inspect, io } from './verify.mjs'

test('each assembly carries its own helpers with shared dependencies in source order', () => {
  const lifecycle = 'start()\nbuild(root)\nexport_scene()'
  const design = `HEIGHT=45
# Assembly helpers
def course(s):
    return HEIGHT
def cornice(s):
    return course(s)
def dial(s):
    return s
# Assembly: wall
def wall(root):
    cornice(root)
# Assembly: tower
def tower(root):
    dial(root)`
  const {scripts,archive} = assemblies(design, lifecycle, 'b')
  assert.match(scripts[0], /^HEIGHT=45[\s\S]*def course[\s\S]*def cornice[\s\S]*def wall/)
  assert.doesNotMatch(scripts[0], /def dial/)
  assert.match(scripts[1], /^HEIGHT=45[\s\S]*def dial[\s\S]*def tower/)
  assert.doesNotMatch(scripts[1], /def course|def cornice/)
  assert.ok(archive.startsWith(design))
  assert.throws(() => assemblies(design.replace('def dial', 'def course'), lifecycle, 'b'))
  assert.throws(() => assemblies(design.replace('def dial', 'H=3\ndef dial'), lifecycle, 'b'))
})

test('Blender assemblies use one ordered scene, one export and the same archive order', () => {
  const lifecycle = 'start()\nbuild(root)\nexport_scene()'
  const parts = 'common()\n# Assembly: podium\ndef podium(root): pass\n# Assembly: tower\ndef tower(root): pass'
  assert.equal(assemblies('standalone', lifecycle, 'a'), null)
  const {scripts,archive} = assemblies(parts, lifecycle, 'a')
  assert.equal(scripts.length, 2)
  assert.match(scripts[0], /start\(\)[\s\S]*podium\(root\)\n/)
  assert.doesNotMatch(scripts[0], /def tower|export_scene/)
  assert.match(scripts[1], /assembly_token"\)=="a"[\s\S]*assembly_next[\s\S]*tower\(root\)\n[\s\S]*export_scene/)
  assert.doesNotMatch(scripts[1], /def podium|start\(\)/)
  assert.match(scripts[0], /assembly_next"\]=2/)
  assert.match(scripts[1], /assembly_next"\)!=2/)
  const constants = 'STEP=tau/24\nTOKEN="truss"\n'
  for (const script of assemblies(constants + parts, lifecycle, 'a').scripts) {
    assert.ok(script.startsWith(constants))
    assert.doesNotMatch(script.slice(constants.length), /\b(STEP|TOKEN)\s*=/)
  }
  assert.match(archive, /def build\(root\):\n    podium\(root\)\n    tower\(root\)/)
  assert.throws(() => assemblies(parts.replaceAll('tower','podium'), lifecycle, 'a'))
  assert.throws(() => assemblies(parts.replace('def tower','def wrong'), lifecycle, 'a'))
  assert.throws(() => assemblies(parts, '', 'a'))
})

test('published plan dimensions exclude overhangs and account for repeated components', () => {
  const control = { counts:{ head:3 }, meshSizes:{ slab:[20,3,12] }, tolerance:.005 }
  const placements = new Map([['head',3]])
  const bounds = new Map([['slab',{ min:[-13,1,-4], max:[7,4,8] }]])
  checkComponents('study',control,placements,bounds)
  assert.throws(() => checkComponents('study',control,new Map([['head',2]]),bounds),/head placements/)
  assert.throws(() => checkComponents('study',control,placements,new Map()),/slab bounds/)
  bounds.get('slab').max[0] += .06
  assert.throws(() => checkComponents('study',control,placements,bounds),/slab axis 0/)
})

test('Potala switchback links contain their two horizontal courses only', async () => {
  const root = (await io.read(directory + '/potala-palace.glb')).getRoot()
  const links = root.listNodes().filter(node => node.getExtras().part === 'level-connector')
  assert.equal(links.length, 8)
  for (const link of links) {
    const mesh = link.getMesh()
    const length = link.getExtras().span
    assert.ok(mesh && length > 5 && length < 8)
    let low = Infinity, high = -Infinity, triangles = 0
    for (const p of mesh.listPrimitives()) {
      const positions = p.getAttribute('POSITION')
      triangles += (p.getIndices() ?? positions).getCount() / 3
      low = Math.min(low, positions.getMin([])[0])
      high = Math.max(high, positions.getMax([])[0])
    }
    assert.equal(triangles, 24, link.getName())
    assert.ok(Math.abs(low) < .001 && Math.abs(high - length) < .001, link.getName())
  }
})

function lampRepeats(primitive) {
  const plate = primitive.getAttribute('TEXCOORD_1').getArray()
  const image = primitive.getAttribute('TEXCOORD_0').getArray()
  const ix = primitive.getIndices().getArray()
  const bands = new Float64Array(720)
  // The horizontal base of each pair of triangles spans an exact
  // fraction of a turn. Count it only once, including the polar fan.
  for (let i = 0; i < ix.length; i += 3) {
    for (let j = 0; j < 3; j++) {
      const a = ix[i+j]*2, b = ix[i+(j+1)%3]*2
      if (plate[a+1] < .99 || plate[b+1] < .99) continue
      const row = Math.round((1-image[a+1])*bands.length)
      bands[row] += Math.abs(plate[b]-plate[a])
    }
  }
  return bands
}

test('Sphere keeps the two UV sets aligned with the light array after compression', async () => {
  const root = (await io.read(directory + '/sphere-las-vegas.glb')).getRoot()
  const nodes = root.listNodes()
  const part = name => nodes.find(n => n.getExtras().part === name)
  const mesh = part('exosphere-phosphor').getMesh()
  const [primitive] = mesh.listPrimitives()
  const surface = primitive.getMaterial()
  assert.equal(surface.getAlphaMode(), 'BLEND')
  assert.equal(surface.getEmissiveTextureInfo().getTexCoord(), 0)
  assert.equal(surface.getBaseColorTextureInfo().getTexCoord(), 1)
  // The subpixel lamp array should look continuous at street distance
  // but keep the darker plate visible between emitters at close range.
  const aperture = sharp(surface.getBaseColorTexture().getImage())
  const { width, height } = await aperture.metadata()
  // A bilinear blit of the last 3×3 mip into a single texel samples
  // only the centre. Use even halving steps right down to 1×1.
  assert.equal(width, height)
  assert.ok(width >= 256 && Number.isInteger(Math.log2(width)))
  const alpha = (await aperture.stats()).channels[3]
  assert.ok(alpha && alpha.mean > 230 && alpha.min < 90 && alpha.max === 255)
  const array = lampRepeats(primitive)
  let count = 1 // separate module at the pole
  for (const [row, span] of array.entries()) {
    const whole = Math.round(span)
    assert.ok(whole > 0 && Math.abs(span-whole) < .01, 'incomplete lamp row ' + row)
    count += whole
  }
  assert.equal(count, 1_210_473)
  assert.equal(count, part('led-pucks').getExtras().pucks)
  const sum = (name, field) => nodes.filter(n => n.getExtras().part === name)
    .reduce((total, n) => total + n.getExtras()[field], 0)
  assert.equal(sum('audience-bank', 'chairs'), 17_186)
  assert.equal(sum('suite-seating', 'chairs'), 414)
  assert.equal(sum('escalator', 'steps'), 892)
})

const builds = JSON.parse(await readFile(catalogue, 'utf8'))
for (const [id,record] of Object.entries(builds)) {
  test(id + ' keeps its measured extents, authored parts and matching preview', async () => {
    const spec = JSON.parse(await readFile('scripts/architecture/' + id + '.json', 'utf8'))
    const actual = await inspect(id,spec)
    const preview = await readFile(directory + '/' + id + '.webp')
    assert.equal(preview.toString('ascii',8,12),'WEBP')
    assert.deepEqual({ ...actual, previewSHA256: digest(preview) },record)
  })
}
