// Original microtexture and illustrative viewfinder. No product photos in the GLB.
import { mkdir } from 'node:fs/promises'
import sharp from 'sharp'
const out = 'output/dji/'
await mkdir(out, { recursive: true })
let seed = 8921
function random() {
  seed = (Math.imul(1664525, seed) + 1013904223) >>> 0
  return seed / 4294967296
}
const n = 384
const bumps = Float32Array.from({ length: n*n }, () => random()+random()-1)
const height = (x,y) => bumps[((y+n)%n)*n+(x+n)%n]
const data = Buffer.alloc(n*n*3)
for(let y=0; y<n; y++) for(let x=0; x<n; x++) {
  const dx = (height(x+1,y)-height(x-1,y))*.65
  const dy = (height(x,y-1)-height(x,y+1))*.65
  const m = 127/Math.hypot(dx,dy,1)
  const i = 3*(y*n+x)
  data[i] = 128+m*dx
  data[i+1] = 128+m*dy
  data[i+2] = 128+m
}
await sharp(data, { raw:{width:n,height:n,channels:3} }).png().toFile(out+'grain.png')

async function ocean(name,w) {
  const h = 720
  const rays = Array.from({length:55},()=>{
    const x=random()*w
    return '<path d="M'+x+' 0 l'+(random()*65+3)+' 0 L'+(x*1.7-.6*w)+' 660Z" fill="#b7ecfa" opacity=".025"/>'
  }).join('')
  const glints = Array.from({length:1800},()=>{
    const x=random()*w, y=random()**2*130
    return '<ellipse cx="'+x+'" cy="'+y+'" rx="'+(random()*18+1)+'" ry="'+(random()*3+.4)+'" fill="#ecffff" opacity="'+random()*.4+'"/>'
  }).join('')
  const drawing = `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">
    <defs>
      <linearGradient id="sea" x2="0" y2="1"><stop stop-color="#044370"/><stop offset=".12" stop-color="#1c75a0"/><stop offset=".39" stop-color="#058cb6"/><stop offset=".78" stop-color="#054684"/><stop offset="1" stop-color="#031d3f"/></linearGradient>
      <linearGradient id="body" x2=".32" y2="1"><stop stop-color="#437aa0"/><stop offset=".4" stop-color="#061f38"/><stop offset=".68" stop-color="#305f7f"/><stop offset=".75" stop-color="#b4cfdd"/><stop offset="1" stop-color="#276796"/></linearGradient>
      <path id="swim" d="M-160 0Q-170 -28 -65 -36Q-54 -52 -60 -70Q-28 -65 -21 -36Q12 -42 132 11Q151 5 182 -4L153 20L177 46Q140 36 127 24Q61 2 -13 7L19 54Q-16 49 -49 12Q-108 21 -147 14L-186 11Q-190 2 -160 0" fill="url(#body)"/>
    </defs>
    <rect width="100%" height="100%" fill="url(#sea)"/>${rays}${glints}
    <use href="#swim" transform="translate(${w*.27} 370) rotate(-4) scale(.57)" opacity=".58"/>
    <use href="#swim" transform="translate(${w*.73} 312) rotate(-8) scale(.86)" opacity=".75"/>
    <use href="#swim" transform="translate(${w*.49} 372) rotate(7) scale(1.08)"/>
    <g fill="white" font-family="Arial,sans-serif" font-size="46" font-weight="600">
      <circle cx="66" cy="66" r="25" fill="none" stroke="#fff" stroke-width="6"/><circle cx="66" cy="66" r="12"/>
      <text x="110" y="82">41m49s</text>
      <rect x="${w-145}" y="40" width="98" height="52" rx="9" fill="none" stroke="white" stroke-width="5"/>
      <path d="M${w-39} 54h8v22h-8z"/>
      <text x="${w-96}" y="80" font-size="37" text-anchor="middle">100</text>
      <rect x="40" y="334" width="74" height="52" rx="10"/><path d="M68 344l27 16-27 16Z" fill="#174774"/>
      <path d="M${w-115} 348h72m-72 24h72" stroke="white" stroke-width="6"/><circle cx="${w-94}" cy="348" r="9"/><circle cx="${w-64}" cy="372" r="9"/>
      <rect x="40" y="625" width="57" height="46" rx="7"/><path d="M103 636l24-13v48l-24-13Z"/>
      <text x="50%" y="665" text-anchor="middle">4K60/RS/W</text><text x="${w-42}" y="534" text-anchor="end">F2.0</text>
      <rect x="${w-124}" y="601" width="92" height="86" rx="23" fill="#071525" opacity=".87"/><text x="${w-78}" y="660" text-anchor="middle">1x</text>
    </g></svg>`
  await sharp(Buffer.from(drawing)).png().toFile(out+name+'.png')
}
await ocean('action-front',720)
await ocean('action-back',1280)

// Layered foothills and a reflecting lake for the Nano's Vision Dock.
async function landscape() {
  const w=1280, h=720
  const ridge = (base, peaks, color, fuzz) => {
    let last=0, line='M0 720 '
    for(let x=0;x<=w;x+=2) {
      last=.72*last + (random()-.5)*fuzz
      const t=x*(peaks.length-1)/w, i=Math.min(Math.floor(t),peaks.length-2)
      const y=base-peaks[i]-(t-i)*(peaks[i+1]-peaks[i])+last
      line+='L'+x+' '+y.toFixed(1)
    }
    return '<path fill="'+color+'" d="'+line+' L1280 720Z"/>'
  }
  const ranges = ridge(365,[30,76,103,72,80,66,34,58,77,32,28],'#9f7c82',7)
    +ridge(352,[0,12,22,30,19,24,22,41,113,196,191,164,116,158,140,108,115,175,156,133,93,64,42,32,77,48,28,22,12],'url(#granite)',11)
    +ridge(377,[22,12,30,18,37,14,54,9,31,20,48,23,61,94,108],'#4b424b',12)
    +ridge(394,[32,24,37,30,7,9,19,14,22,18,32,12,26,18,24],'#252735',16)
  let lake=''
  for(let i=0;i<3400;i++) {
    const x=random()*w,y=381+random()*320
    lake+='<path stroke="'+(random()>.4?'#ffe2bd':'#282438')+'" opacity="'+(.04+random()*.21)+'" stroke-width="'+(.4+random()*2)+'" d="M'+x+' '+y+'h'+(3+random()*59)+'"/>'
  }
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720">
  <defs>
    <linearGradient id="sky" x1="0" y1="1" x2=".4" y2="0"><stop stop-color="#fff6cf"/><stop offset=".5" stop-color="#f2b197"/><stop offset="1" stop-color="#84738e"/></linearGradient>
    <linearGradient id="granite" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#353044"/><stop offset=".42" stop-color="#6e5b6b"/><stop offset="1" stop-color="#352933"/></linearGradient>
    <linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#c69c85"/><stop offset="1" stop-color="#211e26"/></linearGradient>
    <radialGradient id="sun"><stop stop-color="#fff7d8"/><stop offset="1" stop-color="#ffedd5" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="1280" height="510" fill="url(#sky)"/>
  <ellipse cx="95" cy="329" rx="614" ry="288" fill="url(#sun)"/>
  ${ranges}
  <rect y="378" width="1280" height="342" fill="url(#water)"/>${lake}
  <path fill="#45322e" d="M0 452L194 481 302 524 581 561 990 682 1280 697V720H0Z"/>
  <path fill="#37292a" d="M1280 468L1180 477 921 543 817 628 519 654 337 720H1280Z"/>
  <g fill="white" font-family="Arial,sans-serif" font-size="45" font-weight="bold">
    <rect x="52" y="51" width="80" height="46" rx="6"/><circle cx="111" cy="74" r="16" fill="#291e22"/>
    <text x="154" y="91">3h15m</text>
    <rect x="1139" y="42" width="96" height="51" rx="6" fill="none" stroke="white" stroke-width="5"/>
    <text x="1186" y="81" text-anchor="middle" font-size="36">100</text>
    <rect x="48" y="341" width="92" height="61" rx="7"/><path d="M83 351l33 21-33 21Z" fill="#382522"/>
    <path d="M1154 357h83m-83 27h83" stroke="#fff" stroke-width="7"/><circle cx="1176" cy="357" r="10"/><circle cx="1217" cy="384" r="10"/>
    <rect x="52" y="620" width="58" height="50" rx="6"/><path d="M116 630l28-13v54l-28-14Z"/>
    <text x="640" y="667" text-anchor="middle">4K60/RS/W</text>
  </g></svg>`
  await sharp(Buffer.from(svg)).png().toFile(out+'landscape.png')
}
await landscape()
