import { writeFileSync } from 'node:fs'
import { readIntermediate } from '../assets/archive.mjs'
import { resolve } from 'node:path'
import { MeshoptSimplifier as simplify } from 'meshoptimizer'

// Only the distant fixed camera uses these derivatives. Inspectable GLBs are unchanged.
// Layout: vertex/index counts, six float32s (P,N) + five normalized bytes
// (diffuse RGB, metallic, roughness) padded to 32 bytes, then 16-bit indices.
const dir=resolve(process.argv[2]??'output/spacecraft/flight16/production/build')
const dest=resolve(process.argv[3]??'public/animations/flight16')
await simplify.ready
for (const [name,target] of [['ground',48000],['stack',17700],['ship',8200],['booster',11200]]) {
  const mesh=await readIntermediate(resolve(dir,name+'.mesh'))
  const count=mesh.readUInt32LE(0)
  const v=new Float32Array(mesh.buffer,mesh.byteOffset+8,count*11)
  const i=new Uint32Array(mesh.buffer,mesh.byteOffset+8+v.byteLength,mesh.readUInt32LE(4))
  const [ix,e]=simplify.simplifySloppy(i,v,11,null,target*3,.025)
  const [map,num]=simplify.compactMesh(ix)
  if (!num || num>65535 || !ix.length) throw Error('Invalid distance mesh for '+name)
  const buf=Buffer.alloc(8+num*32+ix.length*2)
  buf.writeUInt32LE(num,0)
  buf.writeUInt32LE(ix.length,4)
  for (let j=0;j<map.length;j++) {
    const a=map[j]
    if(a>=num)continue
    for(let k=0;k<6;k++)buf.writeFloatLE(v[j*11+k],8+a*32+k*4)
    for(let k=0;k<5;k++)buf[8+a*32+24+k]=Math.round(Math.min(1,Math.max(0,v[j*11+6+k]))*255)
  }
  for(let j=0;j<ix.length;j++)buf.writeUInt16LE(ix[j],8+num*32+j*2)
  writeFileSync(resolve(dest,name+'.bin'),buf)
  console.log(name,num,ix.length/3,e,buf.length)
}
