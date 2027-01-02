// Original seamless material samples. No photographic textures. The same
// repeat is measured in metres in Blender, independent of panel tessellation.
import { resolve } from 'node:path'
import sharp from 'sharp'

const mix = (a,b,t) => a + (b-a)*t
const smooth = x => x*x*(3-2*x)
const sat = x => Math.max(0, Math.min(1,x))
const byte = x => Math.round(sat(x)*255)
const tau = Math.PI*2

// Periodic value noise with independently controllable rolling and cross-grain.
function field(nx, ny, seed) {
  const values = new Float32Array(nx*ny)
  let n = seed
  for (let i=0; i<values.length; i++) {
    n ^= n<<13; n ^= n>>>17; n ^= n<<5
    values[i] = n/2147483648
  }
  return (u,v) => {
    const x=u*nx, y=v*ny, i=Math.floor(x), j=Math.floor(y)
    const a=i%nx, b=(i+1)%nx, c=(j%ny)*nx, d=((j+1)%ny)*nx
    const s=smooth(x-i), t=smooth(y-j)
    return mix(mix(values[c+a],values[c+b],s),mix(values[d+a],values[d+b],s),t)
  }
}

// Each sample yields height, perceptual roughness multiplier, and optionally
// an sRGB tint. Height gradients are converted to tangent-space normals below.
const cloud = field(7,5,7267), ripple = field(21,32,19919)
const scuff = field(53,47,34037), grain = field(207,211,8311)
const rolled = field(8,191,1937), polish = field(3,87,94211)
const fleck = field(91,87,14737)
const surfaces = {
  paint: {
    size:512,
    sample(u,v) {
      // Broad, shallow waviness in the reflection below the sprayed top coat.
      const w=cloud(u,v), d=ripple(u,v), f=grain(u,v), g=scuff(u,v)
      return [1.26*w+.31*d+.038*f+.077*g, .795+.068*w+.048*d+.086*f+.043*g]
    },
  },
  satin: {
    size:512,
    sample(u,v) {
      const w=cloud(u,v), d=ripple(u,v), g=scuff(u,v), f=grain(u,v)
      return [.53*w+.22*d+.09*g+.105*f, .76+.122*w+.076*d+.058*g+.09*f]
    },
  },
  alloy: {
    size:384,
    sample(u,v) {
      const s=rolled(u,v), b=polish(u,v), g=grain(u,v), p=cloud(u,v)
      return [.46*p+.09*s+.041*b+.027*g, .73+.12*p+.16*s+.09*b+.067*g]
    },
  },
  temper: {
    size:384, color:true,
    sample(u,v) {
      // Oxide blooms, soot speckle and irregular flow lines along the nozzle.
      const w=cloud(u,v), f=rolled(u,v), d=ripple(u,v), b=grain(u,v)
      const t=.57*w+.24*d+.14*f+.16*polish(u,v)
      const ash=.93+.054*b+.035*f
      return [.87*w+.17*d+.102*f+.065*b, .74+.156*t+.135*f+.081*b,
        ash-.23*Math.max(0,t), ash-.12*Math.abs(t)-.031, ash+.25*Math.min(0,t)]
    },
  },
  rubber: {
    size:256, color:true,
    sample(u,v) {
      const p=scuff(u,v), s=fleck(u,v), f=grain(u,v), w=cloud(u,v)
      const tooth=.90+.039*w+.041*p+.044*s+.055*f
      return [.044*p+.071*s+.109*f, .855+.069*p+.058*s+.069*f, tooth,tooth,tooth]
    },
  },
  liner: {
    size:256, color:true,
    sample(u,v) {
      // Staggered perforations. Pitch and cavity depth are visual estimates.
      const y=v*32, x=u*32+.5*(Math.floor(y)%2)
      const hole=smooth(sat((.33-Math.hypot(x%1-.5,y%1-.5))/.17))
      const face=.99-.68*hole
      return [-.68*hole,.72+.255*hole,face,face,face]
    },
  },
  weave: {
    size:256, color:true,
    sample(u,v) {
      // Two-over-two twill interlacing. Keep the average stable in mipmaps.
      const x=u*32, y=v*32, warp=((Math.floor(x)+Math.floor(y))%4)<2
      const thread=Math.sin(Math.PI*((warp?x:y)%1))
      const t=.71+.22*thread+(warp?.053:0)
      return [.40*thread+.05*(warp?1:-1),.94-.22*thread,t,t,t]
    },
  },
}
export const surfaceTypes = Object.keys(surfaces)

export function materialPixels(kind) {
  const { size, color, sample } = surfaces[kind]
  const n=size*size, height=new Float32Array(n)
  const images={ normal:Buffer.alloc(n*3), mr:Buffer.alloc(n*3,255) }
  if (color) images.tint=Buffer.alloc(n*3)
  for(let i=0;i<n;i++) {
    const [h,r,red,green,blue]=sample((i%size+.5)/size,(Math.floor(i/size)+.5)/size)
    height[i]=h
    images.mr[3*i+1]=byte(r)
    if (color) images.tint.set([byte(red),byte(green),byte(blue)],3*i)
  }
  // Image rows run downwards. Blender and glTF both use +Y (OpenGL) normals.
  for(let i=0;i<n;i++) {
    const x=i%size
    const dx=(height[i+(x?-1:size-1)]-height[i+(x===size-1?1-size:1)])*.5
    const dy=(height[(i+size)%n]-height[(i+n-size)%n])*.5
    const scale=.5/Math.hypot(dx,dy,1)
    images.normal.set([byte(.5+dx*scale),byte(.5+dy*scale),byte(.5+scale)],3*i)
  }
  return {size,images}
}

export async function writeSurfaceMaps(base) {
  for (const kind of surfaceTypes) {
    const { size,images }=materialPixels(kind)
    await Promise.all(Object.entries(images).map(([key,pixels]) =>
      sharp(pixels,{raw:{width:size,height:size,channels:3}})
        .png({compressionLevel:9}).toFile(resolve(base+'-'+kind+'-'+key+'.png'))))
  }
}
