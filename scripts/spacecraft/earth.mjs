// NASA Earth Observatory plates. Filenames, attribution, source URLs and
// the fixed daylight assumption are documented in STARSHIP_FLIGHT_16.md.
// Preparation is offline. Keep the untouched reference downloads outside Git.
import { createHash } from 'node:crypto'
import { readFile } from 'node:fs/promises'
import { resolve } from 'node:path'
import sharp from 'sharp'

const sources = [
  ['world.topo.bathy.200412.3x5400x2700.jpg', 'a9f0088972dee0254610af851c4d6838ca3f2cf79176987e0a5713e2c15ec042'],
  ['BlackMarble_2016_01deg.jpg', 'd87de751a264e4f8ff69c68de5dab9606daee87a6f15ae743c93200743bd7ec1'],
  ['gebco_08_rev_elev_5400x2700.jpg', '97828a87bcb6549a527232455e478c5f9e4556f761b37d620a46446da17593ab'],
  ['cloud_combined_2048.jpg', 'daddaad84d7a33bbbc86cdda3f591099f57cee8607b7bcf3b67eb7e4f7a1c793'],
]

async function plate([name, digest]) {
  const source = resolve(process.env.EARTH_PLATES || 'output/spacecraft/flight16/refs', name)
  const data = await readFile(source)
  if (createHash('sha256').update(data).digest('hex') !== digest) throw Error('Unexpected input: '+name)
  return sharp(data)
}

const clamp = x => Math.max(0, Math.min(1, x))
const byte = v => Math.round(255*clamp(v/255))
const blend = (a,b,t) => a+(b-a)*t
function smooth(x) {
  const t=clamp(x)
  return t*t*(3-2*t)
}

function daylight(x,y,w,h) {
  const phi = Math.PI * (.5-(y+.5)/h)
  const delta = 2*Math.PI * ((x+.5)/w - .5 - 122/360)
  const mu = .9175*Math.cos(phi)*Math.cos(delta) - .3977*Math.sin(phi)
  return smooth((mu+.128)/.264)*(.362+.638*Math.sqrt(Math.max(0,mu)))
}

// The mission map separates land and sea even on the unlit hemisphere.
// Reuse its red channel at native resolution. Match the day plate's terminator
// so a studio reflection cannot turn the night ocean white.
export async function earthRoughness(track) {
  const { data, info: { width, height, channels } } = await sharp(track).raw().toBuffer({resolveWithObject:true})
  const mr = Buffer.alloc(width*height*3, 255)
  for (let y=0; y<height; y++) for (let x=0; x<width; x++) {
    const p = y*width+x
    const land = smooth((data[p*channels]-36)/92)
    const sea = blend(.81, .285, smooth(daylight(x,y,width,height)*1.36))
    mr[3*p+1] = byte(255*blend(sea, .862, land))
  }
  return sharp(mr,{raw:{width,height,channels:3}}).png({compressionLevel:9}).toBuffer()
}

export async function earthMaps(dir) {
  const [surface, night, relief, cirrus] = await Promise.all(sources.map(plate))
  const width = 4608, height = width/2
  const rgb = await surface.resize(width,height).raw().toBuffer()
  const dark = await night.resize(width,height).raw().toBuffer()
  const ice = await cirrus.clone().resize(width,height).greyscale().raw().toBuffer()
  const hills = await relief.clone().resize(width,height).greyscale().raw().toBuffer()
  const display = Buffer.alloc(rgb.length)
  const lights = Buffer.alloc(rgb.length)
  for (let y=0; y<height; y++) for (let x=0; x<width; x++) {
    const p=y*width+x, i=p*3
    const r=rgb[i], g=rgb[i+1], b=rgb[i+2]
    const sun=daylight(x,y,width,height)
    // The night composite has a stable dark-ocean floor even in regions
    // where very deep trenches in the colour bathymetry are almost black.
    const isOcean=Math.max(1-smooth((dark[i]+dark[i+1]-11)/14),
      smooth((b-r-4)/10)*(1-smooth((g-91)/61)))*(1-smooth(hills[p]/7))
    const vapour=ice[y*width+(x+2)%width]/255
    const shadow=1-.336*vapour*sun
    const lift=7+10*isOcean
    // A sliver of blue remains in the unlit ocean. Reduce reflection from
    // Antarctic snow and use an emissive pass for the city lights alone.
    const luma=Math.max(0,(dark[i]*.78+dark[i+1]*.22)-36)
    const lamp=255*(1-Math.exp(-luma/109))*(1-smooth(sun*2))*(1-.64*vapour)
    lights[i]=byte(lamp*1.13)
    lights[i+1]=byte(lamp*.814)
    lights[i+2]=byte(lamp*(.485+.091*Math.sin(p)))
    rgb[i]=byte(blend(3+.045*r,.91*r+lift*.58,sun)*shadow)
    rgb[i+1]=byte(blend(7+.053*g,.955*g+lift,sun)*shadow)
    rgb[i+2]=byte(blend(16+.082*b,b+lift*1.74,sun)*shadow)
    // Flat blue mission graphic. Keep shelf relief but no clouds or city lights.
    const h=clamp(.802+(.00114*(r+g+b)-hills[p]*.00137)*.53)
    display[i]=byte(blend(h*172,3+b*.13,isOcean))
    display[i+1]=byte(blend(h*192,7+b*.336,isOcean))
    display[i+2]=byte(blend(h*215,18+b*.586,isOcean))
  }

  const w=2048,h=w/2
  const mask=await cirrus.greyscale().raw().toBuffer()
  const clouds=Buffer.alloc(w*h*4)
  for(let y=0;y<h;y++) for(let x=0;x<w;x++) {
    const i=y*w+x, sun=daylight(x,y,w,h)
    const v=mask[i]/255
    const t=sun*(.91+.09*v)
    clouds[4*i]=byte(21+228*t)
    clouds[4*i+1]=byte(30+222*t)
    clouds[4*i+2]=byte(47+208*t)
    clouds[4*i+3]=byte(Math.pow(v,.92)*(166+85*sun))
  }
  const paths = Object.fromEntries(['day','city','track','cloud','relief'].map(
    channel=>[channel,resolve(dir, 'earth-'+channel+(channel==='cloud'||channel==='relief'?'.png':'.jpg'))],
  ))
  const data = bytes => sharp(bytes,{raw:{width,height,channels:3}})
  await Promise.all([
    data(rgb).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(paths.day),
    data(lights).resize(3072).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(paths.city),
    data(display).resize(2304).jpeg({quality:91}).toFile(paths.track),
    sharp(clouds,{raw:{width:w,height:h,channels:4}}).png({palette:true,colours:256,effort:7,dither:.17,compressionLevel:9}).toFile(paths.cloud),
    relief.resize(321,161,{fit:'fill'}).greyscale().png().toFile(paths.relief),
  ])
  return paths
}
