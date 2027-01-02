// Preserve the original, editable type. Where the tapered arm crosses the
// first letters, print the buried parts from the same triangles onto the paint.
import assert from 'node:assert/strict'
import { Matrix4, Vector3 } from 'three'
import sharp from 'sharp'
import { components } from './projection.mjs'

const size = 384, samples = 4, grid = size*samples
const clip = v => Math.max(.02,Math.min(.98,v))

// Same front arm stations as scripts/dji/models/mavic-4-pro.py, in glTF axes.
function plane(folded) {
  const root = new Vector3(36.14,folded ? 65.12 : 48.63,46.93)
  const tip = folded ? new Vector3(46.95,62.05,-111.49) : new Vector3(179.87,48.12,102.46)
  const x = tip.clone().sub(root).normalize()
  const z = x.clone().cross(new Vector3(0,1,0)).normalize()
  const y = z.clone().cross(x)
  const center = root.lerp(tip,.51).addScaledVector(z,8.06).addScaledVector(y,-.26)
  return new Matrix4().makeBasis(x,y,z).setPosition(center).invert()
}

function positions(root, name) {
  const nodes = root.listNodes().filter(n => n.getMesh()?.listPrimitives()[0].getMaterial().getName() === name)
  assert.equal(nodes.length,1)
  const node = nodes[0], part = node.getMesh().listPrimitives()[0]
  const xyz = part.getAttribute('POSITION'), transform = new Matrix4().fromArray(node.getMatrix())
  const points = Array.from({length:xyz.getCount()}, (_,i) =>
    new Vector3().fromArray(xyz.getElement(i,[])).applyMatrix4(transform).multiplyScalar(1000))
  return { points, indices:part.getIndices().getArray(), index:root.listMeshes().indexOf(node.getMesh()) }
}

// Only the outer side of the front arm uses the centre of this second UV set.
// Fan the returns out into the blank margin before crossing the rear seam.
function chart(point) {
  if (!point) return [.025,.025]
  const {x,y,z} = point
  const u = Math.abs(z)>4 ? .025 : clip(.5+(x+20)/32)
  const v = Math.abs(z)>1.5 ? (y<0 ? .975 : .025) : clip(.5-y/16)
  return [u,v]
}

function isolate(mesh) {
  const {points,indices} = mesh
  const find = components(points.length,indices)
  const good = new Set()
  for (const [i,{x,y,z}] of points.entries()) {
    if (x>=-35 && x<=0 && Math.abs(y)<4 && Math.abs(z)<1.5) good.add(find(i))
  }
  assert.equal(good.size,1,'Expected one connected front arm')
  for (let i=0; i<points.length; i++) if (!good.has(find(i))) points[i] = null
}

// Evaluate coverage in the print window. For each covered subpixel use the
// arm's interpolated depth relative to the letter plane, in millimetres.
function raster(mesh, paint, hit) {
  const {points,indices} = mesh
  const uv = points.map(p => chart(p).map(v => v*grid-.5))
  for (let t=0; t<indices.length; t+=3) {
    const i = indices[t], j = indices[t+1], k = indices[t+2]
    if (paint && !points[i]) continue
    if (!paint && [i,j,k].some(l=>Math.abs(points[l].z)>.025)) continue
    const [x,y] = uv[i], [b,c] = uv[j], [d,e] = uv[k]
    const den = (b-x)*(e-y) - (c-y)*(d-x)
    if (Math.abs(den)<1e-8) continue
    const u0 = Math.max(Math.ceil(Math.min(x,b,d)), grid*.3)
    const u1 = Math.min(Math.max(x,b,d),grid*.76)
    const v0 = Math.max(Math.ceil(Math.min(y,c,e)), grid*.33)
    const v1 = Math.min(Math.max(y,c,e),grid*.67)
    for (let v=Math.ceil(v0); v<=v1; v++) for (let u=Math.ceil(u0); u<=u1; u++) {
      const s = ((u-x)*(e-y)-(v-y)*(d-x))/den
      const r = ((b-x)*(v-y)-(c-y)*(u-x))/den
      if (s<0 || r<0 || r+s>1) continue
      const z = points[i].z*(1-s-r) + points[j].z*s + points[k].z*r
      hit(v*grid+u, z)
    }
  }
}

export async function printMavicArm(root, {json,append}, embed) {
  const arm = positions(root,'Folding arm finish'), mark = positions(root,'Laser mark')
  const folded = !arm.points.some(p=>p.x>100)
  const frame = plane(folded)
  for (const mesh of [arm,mark]) for (const point of mesh.points) point.applyMatrix4(frame)
  isolate(arm)
  const ink = new Uint8Array(grid*grid), visible = new Uint8Array(grid*grid)
  raster(mark,false, p=>{ink[p]=1})
  raster(arm,true,(p,z)=>{
    if (ink[p] && z>=-.035 && z<.4) visible[p]=1
  })
  // No other part, including the reverse of the arm, may pick up the lettering.
  raster(arm,true,(p,z)=>{ if (visible[p]) assert.ok(z>-.04 && z<.4) })
  const pixels = new Uint8Array(size*size)
  let covered = 0
  for (let i=0; i<visible.length; i++) if (visible[i]) {
    pixels[Math.floor(i/grid/samples)*size + Math.floor(i%grid/samples)]++
    covered++
  }
  assert.ok(covered>900 && covered<grid*grid*.04, 'Check Mavic arm registration')
  const prim = json.meshes[arm.index].primitives[0]
  const pbr = json.materials[prim.material].pbrMetallicRoughness
  const source = json.materials[json.meshes[mark.index].primitives[0].material].pbrMetallicRoughness
  assert.ok(prim.attributes.TEXCOORD_0 != null && prim.attributes.TEXCOORD_1 == null && !pbr.baseColorTexture)
  const coords = Float32Array.from(arm.points.flatMap(chart))
  prim.attributes.TEXCOORD_1 = json.accessors.push({
    bufferView:append(Buffer.from(coords.buffer),34962), componentType:5126,
    count:arm.points.length, type:'VEC2',
  })-1
  // Split out a neutral sRGB texel, retaining the exact linear substrate colour.
  const neutral = ((160/255+.055)/1.055)**2.4
  const data = Buffer.alloc(size*size*3)
  for (let c=0; c<3; c++) {
    const factor = pbr.baseColorFactor[c] / neutral
    pbr.baseColorFactor[c] = factor
    const tint = source.baseColorFactor[c]/factor
    assert.ok(tint<=1 && factor<=1)
    for (let i=0; i<pixels.length; i++) {
      const linear = neutral+(tint-neutral)*pixels[i]/(samples*samples)
      data[3*i+c] = Math.round(255*(1.055*linear**(1/2.4)-.055))
    }
  }
  const png = await sharp(data,{raw:{width:size,height:size,channels:3}}).png({compressionLevel:9}).toBuffer()
  const link = embed(folded?'mavic-stowed':'mavic-open','tint',png)
  pbr.baseColorTexture = { ...link,texCoord:1 }
  json.images[json.textures[link.index].source].extras = { armPrint:frame.toArray() }
}
