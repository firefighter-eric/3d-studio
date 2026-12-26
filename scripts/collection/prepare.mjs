// Compose a self-contained script for the Blender MCP session. Replay in a
// separate factory process for an editable file without unrelated scenes.
import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { resolve } from 'node:path'
import sharp from 'sharp'
import { cameraFinishes, driverKnit, lensCoating, pancakeCoating, textileFinishes } from './surfaces.mjs'
import { products } from '../../src/collection/products.ts'

const [id, action] = process.argv.slice(2)
const product = products.find(p => p.id === id)
if (!product) throw Error('Unknown model: ' + id)
const dir = resolve('output/collection',id)
await mkdir(dir,{recursive:true})
const target = resolve(dir,id)
if (id === 'christmas-tree-5m') {
  // The fir shares the metre-based mesh helpers. Keep the repeated needle
  // sprays linked through Blender and the web exporter instead of joining them.
  const files = ['../spacecraft/workshop', 'fir/materials', 'fir/canopy',
    'fir/ornaments', 'fir/finishes', 'models/' + id]
  const parts = await Promise.all(files.map(f => readFile('scripts/collection/' + f + '.py', 'utf8')))
  const master = action === 'archive' || action === 'detail'
  const call = 'build_fir(*' + JSON.stringify([product.name, product.source, id, target]) + ')'
  const source = ['MASTER = ' + (master ? 'True' : 'False'), ...parts, call].join('\n\n') + '\n'
  const script = target + (master ? '-detail' : '') + '.py'
  await writeFile(script, source)
  if (action === 'archive') {
    const app = '/Applications/Blender.app/Contents/MacOS/Blender'
    execFileSync(process.env.BLENDER_PATH || (existsSync(app) ? app : 'blender'),
      ['-b','--factory-startup','--disable-autoexec','--python-exit-code','1',
        '--python-expr','import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)',
        '-P', script, '-P', 'scripts/collection/fir/studio.py', '--', 'archive', target], {stdio:'inherit'})
  }
} else if (action === 'archive') {
  const app = '/Applications/Blender.app/Contents/MacOS/Blender'
  execFileSync(process.env.BLENDER_PATH || (existsSync(app) ? app : 'blender'),
    ['-b','--factory-startup','--python-exit-code','1','-P',target+'.py'],{stdio:'inherit'})
} else {
  // Point-sampled fine grain, tiled in physical coordinates in workshop.py.
  let seed=435
  const random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
  const pixels=Buffer.alloc(256*256*3)
  for(let i=0;i<pixels.length;i+=3){
    const a=random()-.5, b=random()-.5
    pixels[i]=Math.round(127.5+45*a)
    pixels[i+1]=Math.round(127.5+45*b)
    pixels[i+2]=Math.round(127.5+Math.sqrt(127.5**2-45**2*(a*a+b*b)))
  }
  await sharp(pixels,{raw:{width:256,height:256,channels:3}}).png().toFile(dir+'/grain.png')
  if (id === 'tesla-cybertruck') {
    // Directional micro-scratches. Pack the tangent-space normal rather
    // than painting the highlights into the stainless steel base colour.
    const steel = Buffer.alloc(512 * 512 * 3)
    for (let y = 0; y < 512; y++) {
      const seedPhase = random()*Math.PI*2
      const bias = 46*(random()-.5)
      const cycles = 1+Math.floor(random()*6)
      for (let x = 0; x < 512; x++) {
        const idx = 3*(512*y+x)
        const nx = 11*(random()-.5)
        const ny = bias + 19*Math.sin(seedPhase + cycles*x*Math.PI/256) + 14*(random()-.5)
        steel[idx] = Math.round(127.5 + nx)
        steel[idx+1] = Math.round(127.5 + ny)
        steel[idx+2] = Math.round(127.5 + Math.sqrt(127.5**2 - nx**2 - ny**2))
      }
    }
    await sharp(steel,{raw:{width:512,height:512,channels:3}}).png().toFile(dir+'/brush.png')
  }
  if (id === 'bmw-m4-competition') {
    // Two yarns over, two under, 3 mm repeats on the physical UV grid.
    const cloth=Buffer.alloc(256 * 256 * 3)
    for(let y=0;y<256;y++) for(let x=0;x<256;x++) {
      const a=(x+y)/32, b=(x-y)/32
      const warp=((Math.floor(a)-Math.floor(b)+16)%4)<2
      const t=warp ? a : b
      const luma=Math.round(15+(warp ? 18 : 30)*Math.abs(Math.sin(Math.PI*t))+4*Math.cos(16*Math.PI*t))
      const n=3*(256*y+x)
      cloth[n]=luma
      cloth[n+1]=luma+1
      cloth[n+2]=luma+4
    }
    await sharp(cloth,{raw:{width:256,height:256,channels:3}}).png().toFile(dir+'/carbon.png')
  }
  if (id === 'meta-quest-3') {
    await textileFinishes(dir,random,['twill','knit'])
    await pancakeCoating(dir)
  }
  if (id === 'apple-airpods-max') {
    await textileFinishes(dir,random,['knit','twill'])
    await driverKnit(dir,random)
  }
  if (id === 'tesla-optimus') await textileFinishes(dir,random,['knit','twill'])
  const optics = product.type === 'camera' || product.type === 'lens'
  if (product.type === 'camera') await cameraFinishes(dir, random, product.brand)
  if (product.type === 'lens') await lensCoating(dir, product.brand)
  const shared = product.type === 'car' ? ['automotive'] : product.type === 'lens' ? ['camera','lens'] : optics ? ['camera'] : product.type === 'console' ? ['handheld'] : []
  if (product.type === 'robot') shared.push('robot')
  if (product.type === 'glasses') shared.push('../dji/mechanisms')
  if ('meshSource' in product) {
    execFileSync('python3',['scripts/collection/unitree-source.py', id], {stdio:['ignore', 'ignore', 'inherit']})
    shared.push('unitree')
  }
  const files=['../dji/workshop','forms',...shared,'models/'+id,'../dji/master']
  const parts=await Promise.all(files.map(f=>readFile('scripts/collection/'+f+'.py','utf8')))
  // Car assemblies do not use DJI logo, small connector or gimbal tooling.
  if (product.type === 'car') parts[0]=parts[0].split('def arc_print(')[0]
  if (product.type === 'robot') parts[0]=parts[0].split('def arc_print(')[0]
  if (optics) parts[0]=parts[0].split('def logo(')[0]
  // The Cybertruck has its own tyre block pattern, wheel covers and
  // steer-by-wire interior. Only the brake pack and finishes are shared.
  if (id === 'tesla-cybertruck') parts[2]=parts[2].split('def rolling_stock(')[0]
  // Keep the independent lens families out of each other's MCP session.
  if (product.type === 'lens') {
    const camera = parts[2], lens = parts[3]
    if (product.brand !== 'canon') parts[2] = camera.split('def canon_mark(')[0]
    if (product.brand === 'hasselblad') {
      parts[2] = camera.split('def hotshoe(')[0]
      parts[3] = lens.split('def front_cell(')[0] + 'def xcd_finishes(' + lens.split('def xcd_finishes(')[1]
    } else parts[3] = lens.split('def xcd_finishes(')[0]
  }
  if ('meshSource' in product) {
    const notice=await readFile('public/models/collection/unitree-LICENSE.txt','utf8')
    const frames=await readFile(dir+'/frames.json','utf8')
    parts.unshift('UNITREE_FRAMES='+frames+'\nMESH_ORIGIN='+JSON.stringify(product.meshSource)+'\nUNITREE_NOTICE='+JSON.stringify(notice))
  }
  const script=parts.join('\n')
  const args=JSON.stringify([product.name,product.source,id,dir,target])
  await writeFile(target+'.py',script+'\nbuild(*'+args+')\n')
}
