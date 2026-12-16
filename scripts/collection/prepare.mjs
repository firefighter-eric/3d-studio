// Compose a self-contained script for the Blender MCP session. Replay in a
// separate factory process for an editable file without unrelated scenes.
import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { resolve } from 'node:path'
import sharp from 'sharp'
import { products } from '../../src/collection/products.ts'

const [id, action] = process.argv.slice(2)
const product = products.find(p => p.id === id)
if (!product) throw Error('Unknown model: ' + id)
const dir = resolve('output/collection',id)
await mkdir(dir,{recursive:true})
const target = resolve(dir,id)
if (action === 'archive') {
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
  const shared = product.type === 'car' ? ['automotive'] : []
  const files=['../dji/workshop','forms',...shared,'models/'+id,'../dji/master']
  const parts=await Promise.all(files.map(f=>readFile('scripts/collection/'+f+'.py','utf8')))
  // Car assemblies do not use DJI logo, small connector or gimbal tooling.
  if (product.type === 'car') parts[0]=parts[0].split('def arc_print(')[0]
  const script=parts.join('\n')
  const args=JSON.stringify([product.name,product.source,id,dir,target])
  await writeFile(target+'.py',script+'\nbuild(*'+args+')\n')
}
