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

// An original wide-angle road scene, with a rider and a time / mode overlay.
async function desert() {
  let hills='',gravel=''
  for (const [color,amp,base] of [['#a98762',37,198],['#d4a469',72,206],['#bc8249',55,218]]) {
    let last=0, ridge='M0 300'
    for(let x=0;x<=1280;x+=3) {
      last = .87*last+random()*9-4
      const y = base+97*((x-460)/790)**2-(amp+31*Math.cos(x/54))*Math.exp(-((x-962)**2)/85000)+last
      ridge+='L'+x+' '+y.toFixed(1)
    }
    hills+='<path fill="'+color+'" d="'+ridge+' L1280 720H0Z"/>'
  }
  for(let i=0;i<4000;i++){
    const x=random()*1280,y=random()**2*515+205
    gravel+='<path stroke="'+(random()>.4?'#fff3d5':'#352921')+'" stroke-width="'+(y/200)+'" opacity=".15" d="M'+x+' '+y+'l'+(x-430)*.013+' '+(y-200)*.014+'"/>'
  }
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720">
    <defs>
      <linearGradient id="sky" x1="0" y1=".43" x2=".47" y2="-.1"><stop stop-color="#fff4da"/><stop offset=".58" stop-color="#98bdce"/><stop offset="1" stop-color="#377cb4"/></linearGradient>
      <linearGradient id="tar"><stop stop-color="#51565a"/><stop offset=".4" stop-color="#918278"/><stop offset="1" stop-color="#525251"/></linearGradient>
      <radialGradient id="sun"><stop stop-color="#fff"/><stop offset=".24" stop-color="#ffffc8" stop-opacity=".7"/><stop offset="1" stop-color="#ffc5a5" stop-opacity="0"/></radialGradient>
    </defs>
    <rect width="1280" height="600" fill="url(#sky)"/>${hills}
    <path fill="#cdab7d" d="M0 286Q502 94 1280 353V720H0Z"/>
    <path fill="url(#tar)" d="M0 480Q160 245 453 191Q696 185 1280 632V720H0Z"/>
    <path fill="#ffdda6" d="M244 720Q351 265 449 192Q368 253 228 720M281 720Q365 244 455 192Q388 241 297 720M468 193Q625 194 1240 720H1260Q626 192 468 193"/>
    <path fill="#0f2135" opacity=".63" d="M0 668L166 432L218 437L84 720H0ZM541 375L662 333 869 371 972 385 1110 477 902 460 840 506 708 451Z"/>
    ${gravel}<circle fill="url(#sun)" cx="192" cy="203" r="218"/><circle cx="192" cy="203" r="32" fill="#fff6cf"/>
    <g transform="rotate(-32 590 302)">
      <g stroke="#17212a" fill="none"><ellipse cx="579" cy="351" rx="14" ry="51" stroke-width="17"/><ellipse cx="601" cy="514" rx="31" ry="71" stroke-width="28"/>
      <path d="M536 291L572 302L646 301M551 302L552 397 615 491 622 385 558 352" stroke-width="15" stroke-linejoin="round"/></g>
      <path fill="#152334" d="M548 252L520 278 533 326 551 324 547 339 532 360 550 421 540 434 566 437 568 402 580 374 613 391 631 462 654 457 645 363 614 328 634 307 649 303 632 260 607 244Z"/>
      <ellipse fill="#15202a" cx="572" cy="224" rx="34" ry="39"/>
      <path fill="#415463" d="M542 218Q559 182 603 210L591 198 572 191 550 199ZM548 253L596 257 603 317 562 310Z"/>
      <path fill="#46b2c0" d="M555 350H634L620 364 586 360 561 359Z"/><rect x="570" y="372" width="40" height="10" fill="#fe5432"/>
    </g>
    <g fill="white" font-family="Arial,sans-serif" font-size="48" font-weight="bold">
      <path d="M38 40H94V107H27V54Z"/><text font-size="32" fill="#395679" x="37" y="88">SD</text><text x="121" y="91">3h15m</text>
      <rect x="1128" y="38" width="105" height="62" rx="8" fill="none" stroke="white" stroke-width="7"/><text x="1180" y="86" text-anchor="middle" font-size="42">100</text>
      <rect x="34" y="335" width="82" height="64" rx="6"/><path fill="#342f2c" d="M64 348L97 367 64 387Z"/>
      <path d="M1145 345h92m-92 41h92" stroke="white" stroke-width="7"/><circle cx="1168" cy="345" r="12"/><circle cx="1211" cy="386" r="12"/>
      <circle cx="66" cy="651" r="37" fill="none" stroke="#fff" stroke-width="6"/><circle cx="66" cy="651" r="16"/>
      <text text-anchor="middle" x="640" y="670">8K30/UW</text><path d="M1158 647a38 37 0 1 1 7 29" fill="none" stroke="white" stroke-width="6"/>
      <path d="M1140 628l16 29 17-28Z"/>
    </g></svg>`
  await sharp(Buffer.from(svg)).png().toFile(out+'desert.png')
}
await desert()

// The pupil, barrel baffles and dichroic tint follow a convex optical surface.
// Reflections still respond to the viewer's environment via glTF PBR.
async function objective(){
  const size=768, pixels=Buffer.alloc(size*size*3)
  const gauss=(t,width)=>Math.exp(-((t/width)**2))
  for(let j=0;j<size;j++) for(let i=0;i<size;i++){
    const x=2*i/size-1,y=2*j/size-1,r=Math.hypot(x,y)
    const phase = Math.cos(184*r)*.5+.5
    const ring = gauss(r-.695,.018)+.28*gauss(r-.64,.01)+.15*gauss(r-.39,.012)+.15*gauss(r-.23,.012)
    const ar = gauss(x+.62,.47)*gauss(y+.4,.51)+.65*gauss(x-.46,.25)*gauss(y-.44,.3)
    const inner = gauss(r-.47,.28)
    const glint=gauss(x+.095,.045)*gauss(y+.064,.088)+gauss(x-.035,.032)*gauss(y-.02,.025)
    const k=3*(j*size+i)
    for(let c=0;c<3;c++) pixels[k+c]=Math.min(255,5+glint*134+(41+ar*90)*ring+ar*[80,152,148][c]+inner*([3,12,13][c]+phase*6))
  }
  await sharp(pixels,{raw:{width:size,height:size,channels:3}}).png().toFile(out+'optic.png')
}
await objective()

// Original sunrise, two crops for the rotating OLED.
async function summit(vertical) {
  const w=vertical?720:1280,h=vertical?1280:720
  let paths=''
  const line=(x,y,c,u,v,a)=>'<path fill="'+c+'" d="M'+x+' '+y+'L'+u+' '+v+' '+a+' '+v+'Z"/>'
  const peakX=w*.537,peakY=h*.368
  let drift=0
  for(let i=0;i<860;i++){
    const x=i*w/860, dx=x-peakX
    drift=.78*drift+random()-.5
    const z=h*(.67+.02*Math.sin(i*.029))+drift*12
    paths+=line(peakX+dx*.04,peakY+Math.abs(dx)*.019+drift*5,
      (dx< -w*.18+drift*16?['#f4b067','#d07947','#d58956','#efb165']:dx<-w*.01+drift*15?
       ['#995a43','#925e51','#603d3a','#875044']:['#2b354f','#343f58','#4a5167','#26304c'])[Math.floor(random()*4)],x-45,z,x+42)
  }
  for(let i=0;i<6;i++){
    const t=i/5,ratio=h*(.635+.085*i)
    let path='M-10 '+h
    for(let x=-10;x<w+16;x+=4){
      drift=.77*drift+random()-.5
      const y=ratio+(.05*Math.cos(x/147+i*.8)+.02*Math.sin(x/44+i*1.5))*h+drift*8
      path+='L'+x+' '+y
    }
    paths+='<path d="'+path+' L'+(w+8)+' '+h+'Z" fill="'+['#586074','#cc9c74','#8c6657','#614340','#3a3240','#1e2537'][i]+'"/>'
  }
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">
    <defs>
      <linearGradient id="dawn" x2=".05" y2=".8"><stop stop-color="#304f7d"/><stop offset=".43" stop-color="#758caa"/><stop offset=".74" stop-color="#ffd1a1"/><stop offset="1" stop-color="#bc9079"/></linearGradient>
      <linearGradient id="mist" x2="0" y2="1"><stop stop-color="#ffddb0" stop-opacity="0"/><stop offset=".64" stop-color="#ffddb0" stop-opacity=".38"/><stop offset="1" stop-color="#ffddb0" stop-opacity="0"/></linearGradient>
    </defs>
    <rect width="100%" height="100%" fill="url(#dawn)"/>${paths}
    <rect width="100%" height="${h*.45}" y="${h*.29}" fill="url(#mist)"/>
    <g fill="#fff" font-family="Arial,sans-serif" font-size="47" font-weight="bold">
     <path d="M41 44h28v26H41Z M82 44h28v26H82Z M41 83h28v26H41Z M82 83h28v26H82Z"/>
     <g transform="translate(37 ${h*.5})"><circle cy="-40" r="9"/><circle r="9"/><circle cy="40" r="9"/></g>
     <rect x="${w-36}" y="${h*.39}" width="11" height="${h*.23}" rx="5"/>
     <circle cx="${w-30}" cy="${h*.5}" r="14"/>
     <rect x="38" y="${h-92}" width="67" height="49" rx="9"/><circle cx="71" cy="${h-67}" r="16" fill="#313444"/>
     <text x="125" y="${h-46}">${vertical?'9:16':'16:9'}</text><text text-anchor="end" x="${w-116}" y="${h-46}">24/25</text>
     <path transform="translate(${w-76} ${h-69})" d="M0 24L-25 1C-52-26-16-43 0-21C17-43 52-28 25 0Z" stroke="white" fill="none" stroke-width="6"/>
    </g></svg>`
  await sharp(Buffer.from(svg)).png().toFile(out+(vertical?'vertical':'summit')+'.png')
}
await summit(false)
await summit(true)

await sharp(out+'optic.png').flop().linear([1.57,1.48,1.31],[6,7,8]).png().toFile(out+'pocket-optic.png')

// Live stereo level and charge indicators on the Mic 3.
const channels=[0,1].map(i=>`<g transform="translate(${25+i*485} 40)">
  <rect width="430" height="244" rx="30" fill="#22272a"/>
  <text x="36" y="71" font-size="44" font-weight="600">TX${i+1}</text>
  <rect x="286" y="32" width="99" height="47" rx="8" fill="none" stroke="white" stroke-width="6"/><rect x="295" y="42" width="${i?74:67}" height="28" rx="5" fill="#68e38d"/>
  <rect x="32" y="108" width="360" height="54" rx="6" fill="#42494f"/>
  <rect x="32" y="108" width="${i?222:308}" height="54" rx="6" fill="#64e26a"/>
  <rect x="287" y="108" width="${i?2:46}" height="54" fill="#ffcd60"/>
  <text x="32" y="214" font-size="38">-24　　 -12　　 0</text>
</g>`).join('')
await sharp(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="960" height="320"><rect width="100%" height="100%" fill="#040609"/><g font-family="Arial,sans-serif" fill="#fafafa">${channels}</g></svg>`)).png().toFile(out+'audio.png')

// An overhead grass-court illustration for the phone and its remote monitor.
async function court(){
  let turf='',strings=''
  for(let i=0;i<8500;i++){
    const x=random()*1536,y=random()*864
    turf+='<path stroke="'+(random()>.68?'#a3ad59':'#172507')+'" opacity="'+(.09+random()*.28)+'" stroke-width="'+(.73+random()*4)+'" d="M'+x+' '+y+'l-3 -9"/>'
  }
  for(let i=-5;i<=5;i++)strings+='<path d="M'+i*9+' -71v142M-60 '+i*12+'h120" stroke-width="1.5" stroke="#efede1" opacity=".85"/>'
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="864">
   <defs>
    <linearGradient id="grass" x2=".22" y2="1"><stop stop-color="#182807"/><stop offset=".42" stop-color="#40551a"/><stop offset="1" stop-color="#152406"/></linearGradient>
    <linearGradient id="cloth" x2=".45" y2=".65"><stop stop-color="#fff"/><stop offset=".55" stop-color="#efe9dc"/><stop offset="1" stop-color="#a4967e"/></linearGradient>
    <linearGradient id="tan" x2=".73" y2="1"><stop stop-color="#ffe0b7"/><stop offset=".61" stop-color="#c7815a"/><stop offset="1" stop-color="#754332"/></linearGradient>
    <clipPath id="net"><ellipse rx="51" ry="69"/></clipPath>
    <g id="racket"><path d="M-32 53L0 124 32 53M0 124V230" stroke-width="9" stroke="#b8bec3" fill="none"/>
     <path d="M0 152v92" stroke-width="17" stroke="#ffffe4"/><ellipse rx="52" ry="71" fill="none" stroke="white" stroke-width="7"/><g clip-path="url(#net)">${strings}</g></g>
    <g id="player">
     <path d="M-8 88Q53 139 119 111L210 220 259 237 268 210 223 188 152 71 68 38Z" fill="url(#tan)"/>
     <path d="M9 92L80 151 226 275 272 268 254 244 169 161 57 41Z" fill="url(#tan)"/>
     <path d="M195 193L217 169 234 187 282 184Q322 190 291 210L246 237 230 229Z M201 258L236 230 253 247 305 241Q343 256 299 278L245 292Z" fill="url(#cloth)"/>
     <path d="M-73 60L32 -3 115 44 88 100 64 147 -28 129Z" fill="#e9e2d3"/>
     <path d="M-76 75L-105 -83Q-79 -136 -36 -117L55 -19 61 67 11 105Z" fill="url(#cloth)"/>
     <path d="M-67 -61L-54 52 41 100 -58 87Z" fill="#696154" opacity=".31"/>
     <path d="M-32 -101L61 -41 138 -62 160 -49 143 -25 52 2 -46 -44Z" fill="url(#tan)"/>
     <path d="M-52 -21Q-3 10 71 47L150 -6 166 7 165 24 78 81 -48 36Z" fill="url(#tan)"/>
     <path d="M-102 -85L-58 -122 -11 -97 -28 -40 -53 -8 -73 -16Z" fill="#f5f4ee"/>
     <ellipse cx="-64" cy="-125" rx="55" ry="61" fill="#633a25"/>
     <path d="M-47 -173Q-4 -164 1 -132L10 -119 -1 -110 -15 -75 -50 -70 -61 -84Z" fill="url(#tan)"/>
     <path d="M-117 -107Q-135 -182 -84 -194Q-21 -219 -8 -165Q61 -182 51 -157L0 -137 -55 -166 -78 -121Z" fill="url(#cloth)"/>
    </g>
   </defs>
   <rect width="1536" height="864" fill="url(#grass)"/>${turf}
   <g transform="rotate(-10 768 432)">
   <path d="M-120 351H1730" stroke-width="11" stroke="#f3eedf"/>
   <path d="M399 397L828 176 940 207 1438 48 1568 63 1301 239 1220 280 1444 353 1335 422 1027 568 568 523Z" fill="#080d04" opacity=".82"/>
   <use href="#player" transform="translate(680 340) scale(-1.11 1.15) rotate(12)"/>
   <use href="#player" transform="translate(869 349) scale(1.25) rotate(14)"/>
   <use href="#racket" transform="translate(536 626) rotate(161)"/>
   <use href="#racket" transform="translate(974 117) rotate(-14)"/>
   <circle cx="1053" cy="168" r="18" fill="#d6ef38"/><path d="M1039 158q13 15 21 20" stroke="white" stroke-width="2" fill="none"/>
   </g>
   <g fill="white" font-family="Arial,sans-serif" font-size="32" font-weight="600">
    <rect x="652" y="37" width="180" height="54" rx="19" fill="#e23734"/><text x="686" y="77">00:09</text>
    <text x="52" y="73">▣ 90%</text>
    <circle cx="1403" cy="436" r="84" fill="#0c0c0f" opacity=".49"/><rect x="1371" y="406" rx="13" width="64" height="64" fill="#ff3827"/>
    <circle cx="1405" cy="726" r="48"/>
    <text x="1208" y="224">4</text><text x="1208" y="310">2</text><text x="1190" y="401" fill="#f9db22">1x</text>
   </g>
   </svg>`
  const bytes=await sharp(Buffer.from(svg)).png().toBuffer()
  await sharp(bytes).png().toFile(out+'court.png')
  await sharp(bytes).extract({left:302,top:0,width:864,height:864}).resize(536).png().toFile(out+'remote.png')
}
await court()

// Ronin operator display. This is a static UI illustration.
const statusPanel=`<svg xmlns="http://www.w3.org/2000/svg" width="512" height="504">
<rect width="100%" height="100%" fill="#0c1016"/>
<g fill="#e4edf4" font-family="Arial,sans-serif" font-weight="600">
<text x="30" y="50" font-size="30">BT　 M1</text><text x="387" y="50" font-size="31">86%</text>
<path d="M465 22h25v31h-25Z" fill="#77ca7c"/>
<rect x="22" y="82" width="468" height="138" rx="21" fill="#232932"/>
<text x="109" y="174" font-size="71" text-anchor="middle">PF</text>
<text x="198" y="142" font-size="29">Pan follow</text>
<text x="198" y="184" font-size="25" fill="#9ca7b6">Medium</text>
<path d="M440 123l19 23-19 23" fill="none" stroke="#8895a4" stroke-width="7"/>
<g fill="#242a31"><rect x="22" y="240" width="141" height="148" rx="22"/><rect x="185" y="240" width="142" height="148" rx="22"/><rect x="349" y="240" width="141" height="148" rx="22"/></g>
<g fill="none" stroke="#edf5ff" stroke-width="7">
<circle cx="92" cy="303" r="30"/><path d="M92 261v84M50 303h84"/>
<rect x="230" y="282" width="54" height="45" rx="8"/><circle cx="257" cy="304" r="12"/>
<path d="M386 320l21-46 23 46 22-46" stroke="#81dc92"/>
</g>
<g text-anchor="middle" font-size="22"><text x="92" y="368">Balance</text><text x="256" y="368">Control</text><text x="420" y="368">Tune</text></g>
<path d="M26 434H485" stroke="#5a6574" stroke-width="3"/><path d="M114 434H384" stroke="#9ddaff" stroke-width="6"/>
<circle cx="257" cy="434" r="9"/><text x="256" y="480" font-size="20" text-anchor="middle">0.0°</text>
</g></svg>`
await sharp(Buffer.from(statusPanel)).png().toFile(out+'rs-status.png')

// Ronin-4D carbon link. Two-over-two twill over a 24 mm square.
const fibre=Buffer.alloc(384*384*3)
for(let j=0;j<384;j++)for(let i=0;i<384;i++){
  const a=i/24,b=j/24
  const warp=((Math.floor(a)+3*Math.floor(b))%4)<2
  const u=warp?a:b
  const v=warp?b:a
  const sheen=Math.sin(Math.PI*(u%1))**.4
  const f=(warp?47:34)+(warp?27:11)*sheen+
    1.7*Math.sin(Math.PI*22*u)+3*Math.cos(v*3.14159)+2.5*(random()-.5)
  const k=(j*384+i)*3
  fibre[k]=f
  fibre[k+1]=f
  fibre[k+2]=f+2
}
await sharp(fibre,{raw:{width:384,height:384,channels:3}}).png().toFile(out+'twill.png')
const viewfinder=`<svg width="1280" height="720" xmlns="http://www.w3.org/2000/svg">
  <g fill="#0b0c0e">
    <path d="M0 0h1280v42H0zM0 677h1280v43H0zM0 0h79v720H0zM1201 0h79v720h-79z"/>
  </g>
  <g fill="#efefef" font-family="Arial,sans-serif" font-size="22" font-weight="bold">
    <text x="25" y="31">24.00</text><text x="211" y="31">EI   800</text><text x="470" y="31">180°</text>
    <text x="662" y="31">T3.0</text><text x="887" y="31">17 mm</text><text x="1110" y="31">5600K</text>
    <text x="19" y="710">A001 C007</text><text x="281" y="710">8K   2.39</text>
    <text x="553" y="710" fill="#ee5552">00:00:32:17</text><text x="844" y="710">ProRes RAW</text>
    <text x="1085" y="710">2h 32min</text><text x="17" y="98">ND</text><text x="21" y="131">–</text>
    <text x="16" y="208">MF</text><text x="12" y="277">LUT</text><text x="1219" y="111">20</text>
    <text x="1219" y="277">10</text><text x="1219" y="438">5</text><text x="1219" y="607">2</text>
  </g>
  <path stroke="#a7b4bc" stroke-width="3" stroke-dasharray="3 14" d="M1235 124V260M1235 299v108M1235 455v115"/>
  <path stroke="#4ce094" stroke-width="9" d="M26 627V439M47 627V411"/>
  <path stroke="#f4c449" stroke-width="9" d="M47 411V369"/>
  <path stroke="#d54941" stroke-width="3" fill="none" d="M80 43h1120v632H80z"/>
  <circle cx="531" cy="703" r="8" fill="#d8433c"/>
</svg>`
await sharp(out+'landscape.png').extract({left:124,top:109,width:1032,height:515})
  .resize(1280,720).composite([{input:Buffer.from(viewfinder)}]).png().toFile(out+'ronin-monitor.png')
