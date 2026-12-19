// The curved front element, stops and pupil are separate meshes. These maps
// supply the interference fringes and the soft reflections within the glass.
import sharp from 'sharp'

const mix = (a,b,t) => a+(b-a)*t
const smooth = x => x*x*(3-2*x)
const clamp = x => Math.min(1,Math.max(0,x))
const g = (x,s) => Math.exp(-((x/s)**2))

export async function optics(out, tele, single) {
  const n = 512
  const pupil = Buffer.alloc(n*n*3), crown = Buffer.alloc(n*n*3)
  const prefix = out + (tele ? 'tele' : single ? 'single' : 'wide')
  for (let j=0;j<n;j++) for (let i=0;i<n;i++) {
    const x=2*i/n-1, y=2*j/n-1, r=Math.hypot(x,y), k=(j*n+i)*3
    const band=tele ? .66 : .634
    const halo=g(r-band,.072)+.45*g(r-band+.118,.017)
    const striae=(.6+.4*Math.sin(r*151))*g(r-.89,.16)
    // The longer lens shows a wider upper catchlight. In the wide lens the
    // return is strongest on the lower edge of the inner optical element.
    const highlight=tele
      ? g(y+.43-.20*x*x,.22)*g(x,.8)+.72*g(y-.47+.18*x*x,.12)*g(x,.53)
      : g(y-.395+.24*x*x,single ? .31 : .177)*g(x,.58)+.32*g(y+.38,.23)*g(x,.61)
    const white=g(y+(tele ? .28 : -.32)+x*x*.083,.061)*g(x,.408)
    const cyan=g(r-.47,.049)*g(y-.37,.096)
    const veil=g(x+.36,.74)*g(y+.61,.55)
    const arc=g(r-.874,.014)*.55+g(r-.799,.009)*.23
    const grooves=tele ? g(r-.621,.031)+g(r-.71,.012) : g(r-.465,.051)+.53*g(r-.61,.018)
    const top=smooth(clamp((.2-y)*.85))*(.85+.15*g(x,.92))
    const offset=g(x-(tele ? -.38 : .44),.42)*g(y+.33,.68)
    for (let c=0;c<3;c++) {
      pupil[k+c]=Math.min(255,14+striae*16+(16+34*veil)*halo+white*134
        +highlight*(single ? [249,251,251] : [121,194,157])[c]+[25,43,43][c]*veil+cyan*[51,53,74][c])
      crown[k+c]=Math.min(255,[11,14,16][c]+arc*17+grooves*(58-19*top)
        +top*(tele ? [72,90,74] : [48,57,43])[c]+offset*[6,19,22][c])
    }
  }
  const format = {raw:{width:n,height:n,channels:3}}
  await sharp(pupil,format).png().toFile(prefix+'-pupil.png')
  await sharp(crown,format).png().toFile(prefix+'-ar.png')
}

// Original scenes for the two playback screens. Both aspect ratios use the
// same summit profile and interface type size, cropped about the optical axis.
function hash(x,y) {
  let a=Math.imul(x,1597334677)^Math.imul(y,3812015801)
  a=Math.imul(a^(a>>>16),0x7feb352d)
  return ((a^(a>>>15))>>>0)/4294967296
}
function noise(x,y) {
  const i=Math.floor(x),j=Math.floor(y),u=smooth(x-i),v=smooth(y-j)
  return mix(mix(hash(i,j),hash(i+1,j),u),mix(hash(i,j+1),hash(i+1,j+1),u),v)
}
function profile(points,u) {
  const n=points.length-1, x=clamp(u)*n
  const i=Math.min(n-1,Math.floor(x))
  return mix(points[i],points[i+1],x-i)
}
function ridge(x,y) {
  let f=0
  for (let a=1;a<33;a*=2) {
    f+=(.48-Math.abs(noise(x*a,5+y*a)-.5)*2)/a**.73
  }
  return f
}
const cone = [.81,.81,.797,.776,.735,.695,.642,.593,.524,.459,.403,.37,.361,.366,.388,.43,.47,.52,.565,.584,.559,.598,.655,.69,.704]
const peak = [.343,.35,.325,.34,.356,.365,.377,.38,.395,.367,.369,.345,.315,.25,.134,.085,.18,.245,.262,.346,.372,.38,.354,.377,.366,.37,.363,.364,.362,.375,.367]
const sky = [[59,96,162],[219,192,188],[252,189,151]]
const sunset = [[140,169,192],[231,212,197],[252,191,148]]
const rock = [36,44,74], gold = [252,145,86]

function alpine(w,h,portrait,lake) {
  const data=Buffer.alloc(3*w*h)
  const colors=lake ? sunset : sky
  const horizon=.565
  for (let i=0;i<w;i++) {
    const u=.5+(i/w-.5)*(portrait ? .558 : 1)
    const f=noise(18*u,11)+.53*noise(79*u,4)+.29*noise(166*u,7)-.86
    const crest=profile(lake ? peak : cone,u)+f*(lake ? .033 : .012)
    const shore=.558-.048*Math.abs(2*u-1)**1.2-.043*g(u-.084,.14)+f*.012
    const bluff=.86-.066*g(u-.46,.12)+.031*Math.sin(9*u)-.043*f
    for (let j=0;j<h;j++) {
      const v=j/h, k=(j*w+i)*3
      const water=lake && v>horizon
      const ripple=water ? (noise(i/39,j*1.7)-.5)*(v-horizon)*.021 : 0
      const t=water ? horizon*2-v+ripple : v
      const a=clamp(t/(lake ? .44 : .78))
      const cloud=(noise(7*u,t*23)+.3*noise(u*43,t*112)-.65)*15*a
      const grain=(hash(i,j)-.5)*8
      if (t<crest) {
        for (let c=0;c<3;c++) {
          const color=a<.8 ? mix(colors[0][c],colors[1][c],a/.8) : mix(colors[1][c],colors[2][c],5*a-4)
          data[k+c]=Math.min(255,color+grain+cloud)
        }
        continue
      }
      const z=t-(lake ? .062 : .326)
      const x=(u-(lake ? .515 : .501))/(z+.046)
      const face=ridge(10*x+noise(u*24,t*9)*.95,11*z)
      const scree=ridge(47*u,57*t)
      const noiseLight=.52*face+.45*scree
      const sunlit=lake ? .527-u-.072*z+.009*face : .515-u-.132*z+.061*face
      const light=clamp((sunlit+.048*noiseLight)*28+.26)*clamp((lake ? .435-t : .648-t)*6.8)
      const frost=clamp(.035+noiseLight*1.93+.45*g(t-.42-.065*Math.sin(18*u),.025))
      const fog=lake ? .025 : .65*g(t-.729-.024*Math.sin(7*u),.085)*(.81+.26*noise(9*u,t*29))
      const soil=.32*noise(u*139+23*t,t*22)+.68*noise(u*38+8*t,t*5)+.21*noise(u*391,t*32)
      for (let c=0;c<3;c++) {
        const stone=rock[c]+(lake ? 0 : 16)+noiseLight*48+frost*(lake ? 69 : 18)
        let color=mix(stone,gold[c]+noiseLight*68+13*frost,light)
        if (lake) {
          if (t>shore) color=[24,30,48][c]+soil*11
          else if (t>.549-.109*g(u-.073,.2)-.08*g(u-.89,.1)+.023*f) color=[39,34,39][c]+[53,21,12][c]*soil
          if (water) color=color*.78+310*ripple
        } else {
          color=mix(color,[194,165,167][c],fog)
          if (t>bluff) color=[28,25,38][c]+[169,94,54][c]*soil*clamp((1.106-v)*3.5)*(.65+.5*g(u-.37,.19))
        }
        data[k+c]=Math.max(0,Math.min(255,color+grain))
      }
    }
  }
  // Compensate for the dielectric face and emissive contribution of the OLED.
  for (let k=0;k<data.length;k++) data[k]=Math.round(229*(data[k]/255)**1.19)
  return data
}

export async function playback(out,portrait,lake) {
  const w=portrait ? 628 : 1112, h=portrait ? 1112 : 628
  const art=alpine(w,h,portrait,lake)
  const hud=`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">
    <defs><linearGradient id="foot" x2="0" y2="1"><stop stop-opacity="0"/><stop offset="1" stop-opacity=".4"/></linearGradient></defs>
    <rect width="${w}" height="134" y="${h-134}" fill="url(#foot)"/>
    <g fill="white" font-family="Arial" font-size="53" font-weight="bold" stroke="#101724" stroke-opacity=".34" stroke-width="1.6">
      <path d="M42 40h27v21H42zM80 40h27v21H80zM42 71h27v21H42zM80 71h27v21H80z"/>
      <g transform="translate(34 ${h/2})"><circle cy="-38" r="11"/><circle r="11"/><circle cy="38" r="11"/></g>
      <rect x="${w-44}" y="${h*.38}" width="14" height="${h*.24}" rx="7"/>
      <rect x="39" y="${h-88}" width="74" height="49" rx="8"/>
      <path transform="translate(52 ${h-82})" d="M0 0L9-15H34L44 0Z"/>
      <circle cx="75" cy="${h-64}" r="20" fill="#222531"/>
      <circle cx="75" cy="${h-64}" r="13" fill="#fff"/>
      <text x="126" y="${h-44}" transform="translate(27 0) scale(.79 1)">${portrait ? '9:16' : '16:9'}</text>
      <text x="0" y="${h-44}" transform="translate(${w-143} 0) scale(.81 1)" text-anchor="end">24/25</text>
      <path transform="translate(${w-77} ${h-65})" d="M0 29L-26 3C-46-25-15-44 0-22C15-44 46-25 26 3Z" stroke="white" stroke-opacity="1" fill="none" stroke-width="5"/>
    </g></svg>`
  await sharp(art,{raw:{width:w,height:h,channels:3}}).blur(.66).composite([{input:Buffer.from(hud)}])
    .png().toFile(out+(lake ? 'lake' : 'alpine')+(portrait ? '-portrait' : '')+'.png')
}
