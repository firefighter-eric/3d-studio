// Original coatings for the Hawthorne C1 exhibit. Windward streaks follow
// meridians, with a deeper bloom around the rim of the ablator. The line of
// demarcation and island boundaries are estimates, not telemetry or scans.
import sharp from 'sharp'

const clamp = x => Math.max(0, Math.min(1, x))
export function speck(x, y) {
  let k = Math.imul(x, 1501247) ^ Math.imul(y, 1043021)
  k = Math.imul(k ^ (k >>> 14), 1664525)
  return ((k ^ k >>> 16) >>> 0) / 2147483648 - 1
}
const ease = x => x*x*(3-2*x)
const mix = (x, y, t) => x + (y-x)*t
export function field(x, y, n) {
  const i = Math.floor(x), j = Math.floor(y)
  const a = ease(x-i), b = ease(y-j)
  const left = (i+n)%n, right = (left+1)%n
  return mix(mix(speck(left,j),speck(right,j),a),mix(speck(left,j+1),speck(right,j+1),a),b)
}

function paint(u, v, grain) {
  const z = v * 3.2
  const flick = field(63*u,30*v,63)
  const trail = u + flick*.0005 + .0018*Math.sin(Math.PI*18*u+v*4)
  const smoke = field(37*u,6*v,37)*.5 + field(102*trail,6*v,102)*.33 +
    field(555*trail,10*v,555)*.14 + grain*.08
  const side = clamp((-Math.cos(2*Math.PI*(u-.485))-.047 + smoke*.45)*2.7)
  const weather = field(33*u,19*v,33)*6 + field(94*u,45*v,94)*6 +
    field(257*u,v*105,257)*7 + field(977*u,331*v,977)*5 + grain*7
  const fade = (1-clamp((z-.46)*2.2))
  const ash = clamp(side*(.55+smoke*1.12+grain*.18+flick*.21) + .24*fade + smoke*.081)
  const line = Math.abs(Math.sin(u*Math.PI*24))
  const seam = (1-clamp(9*line))*14
  const light = weather - seam - Math.max(0,smoke*25) - 12*fade
  return [233+light-ash*71,227+light-ash*110,216+light-ash*132]
}

function char(u, v, grain) {
  const r = Math.hypot(u-.5,v-.5)*4.52
  const a = Math.atan2(u-.5,.5-v)
  const f = n => field(u*n, v*n, n)
  const frost = f(15)*.41 + f(51)*.35 + f(163)*.25 + f(729)*.24 + grain*.19
  const soot = clamp((r-2.018+.076*frost)*11)
  const chips = clamp((frost-.36)*4) * clamp(1.22 - 1.6*Math.min(
    Math.abs(r-.74)*8, Math.abs(r-1.4)*7, Math.abs(Math.sin(a*12))*3 + Math.max(0,1.4-r)*9,
    Math.abs(Math.sin(a*6))*2.9 + Math.abs(r-1.1)*.86))
  const light = frost*28 + f(9)*4 + 105*chips*(1-soot)
  return [27+light+135*soot,24+light+99*soot,23+light+62*soot]
}

export async function c101Maps(dir, exhibit) {
  const maps = {}
  for (const [key, shade, w, h] of [['back-shell', paint, 3072, 1024], ['pica-x', char, 1536, 1536]]) {
    const width = exhibit ? w/2 : w, height = exhibit ? h/2 : h
    const buffer = Buffer.alloc(width*height*3)
    for (let y=0;y<height;y++) for (let x=0;x<width;x++) {
      const rgb = shade((x+.5)/width, 1-(y+.5)/height, speck(x,y))
      for (let i=0;i<3;i++) buffer[3*(y*width+x)+i] = Math.round(clamp(rgb[i]/255)*255)
    }
    maps[key] = dir+'/c101-'+key+'.jpg'
    await sharp(buffer,{raw:{width,height,channels:3}}).jpeg({quality:exhibit ? 83 : 93}).toFile(maps[key])
  }
  return maps
}
