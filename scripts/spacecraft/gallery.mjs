// Original patina for the three display bells. Cylindrical atlas with a
// repeated 4-pixel gutter for each row. No part of the photographs is embedded.
import sharp from 'sharp'
import { field, speck } from './scorch.mjs'

const limit = x => Math.max(0, Math.min(1, x))
const mix = (x,y,t) => x+(y-x)*t
const width=2304, strip=640

function metal(index,u,v,salt) {
  const p = 12*Math.cos(u*Math.PI*6+v*3)
  const vein = u+.0016*field(18*u,10*v,18)+.00053*Math.sin(22*v+Math.PI*30*u)
  const large=field(15*u,6*v,15), flakes=field(161*vein,53*v,161)
  const oxide=limit(.51+large*.304+.14*flakes+.191*field(58*u,22*v,58)+.039*salt)
  const water=field(381*vein,6*v,381)+field(87*vein,5*v,87)*.74
  const fine=field(849*u,69*v,849)
  const edges=limit((v-.877)*11)
  const seam=limit(Math.cos(2*Math.PI*17*u)*335-334)
  const foot=limit(.6-v*10)
  const pores=limit(3*(flakes*.67+.41*salt-.63))
  const tint=index===0?[73,54,41,154,135,98]:index===1?[73,87,78,126,133,110]:[48,51,57,59,63,74]
  const wear=index===0?1:index===1 ? .578 : .088
  const shade=wear*(.46*p+salt*10+fine*9+flakes*4+water*15+pores*67-edges*15+seam*15+foot*11)
  return [0,1,2].map(k=>Math.round(255*limit((mix(tint[k],tint[k+3],oxide)+shade)/255)))
}

export async function exhibitAtlas(dir) {
  const pixels=Buffer.alloc(width*strip*9)
  for(let j=0;j<3;j++) for(let y=0;y<strip;y++) {
    const v=limit((y-4)/(strip-8))
    for(let x=0;x<width;x++) {
      const rgb=metal(j,x/width,1-v,speck(x,y+2*j*strip))
      const dst=3*((j*strip+y)*width+x)
      for(let k=0;k<3;k++) pixels[dst+k]=rgb[k]
    }
  }
  const path=dir+'/gallery-bells.jpg'
  await sharp(pixels,{raw:{width,height:strip*3,channels:3}}).jpeg({quality:91,chromaSubsampling:'4:4:4'}).toFile(path)
  return path
}
