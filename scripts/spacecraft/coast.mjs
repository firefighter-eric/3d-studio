// Boca Chica. Synthesize a colour plate and a much smaller height/material
// raster from the same analytic surface. No imagery or network input.
// Local coordinates (u,v) follow the causeway, +X/+Y follow the launch mount.
import sharp from 'sharp'

const [u0,u1,v0,v1] = [-3840,1600,-1404,1284]
const yaw = .64, co = Math.cos(yaw), si = Math.sin(yaw)
const clamp = x => Math.max(0,Math.min(1,x))
const mix = (a,b,f) => a + (b-a)*f
function smooth(a,b,x) {
  const t = clamp((x-a)/(b-a))
  return t*t*(3-2*t)
}

function hash(x,y) {
  let h = Math.imul(x,354785617) ^ Math.imul(y,668265263)
  h = Math.imul(h ^ (h >>> 13),1274126177)
  return ((h ^ (h >>> 16)) >>> 0) / 2147483648 - 1
}
function noise(x,y) {
  const i=Math.floor(x),j=Math.floor(y)
  const a=smooth(0,1,x-i),b=smooth(0,1,y-j)
  return mix(mix(hash(i,j),hash(i+1,j),a),mix(hash(i,j+1),hash(i+1,j+1),a),b)
}

// Smooth the bends traced from FAA figure 2-7. Refine the last bend with
// the January overhead, which shows both launch mounts and the service spur.
const bends = [
  [-3900,-675],[-3330,-412],[-2879,-195],[-2776,-128],[-2517,75],
  [-2442,127],[-2358,151],[-2232,160],[-1960,149],[-1570,118],
  [-1450,115],[-885,135],[-313,159],[-159,175],[-85,188],[-43,191],
  [5,188],[36,183],[72,169],[110,148],[177,104],[231,65],[363,-33],
  [424,-80],[530,-161],[600,-213],[705,-293],[803,-357],[918,-419]
]
function road(u) {
  if (u > 918) return -419
  let j = 0
  while (bends[j+1][0] < u) j++
  const [a,b] = bends[j], [c,d] = bends[j+1]
  const [p,q] = bends[Math.max(0,j-1)], [s,t] = bends[Math.min(bends.length-1,j+2)]
  const h = (u-a)/(c-a), ea = (d-q)/(c-p), eb = (t-b)/(s-a)
  return mix(b,d,h*h*(3-2*h)) + h*(1-h)*(c-a)*((1-h)*ea-h*eb)
}

const pad = [
  [-118,151],[-100,98],[-82,45],[-49,-44],[-33,-82],[50,-33],[104,3],[160,57],
  [257,46],[268,23],[211,-6],[262,-22],[303,-12],[341,-23],[345,-52],[383,-47],
  [454,15],[482,77],[520,105],[523,181],[370,187],[199,184],[37,182],[-39,172]
]
const spur = [[479,252],[491,286],[566,243],[583,279],[617,287],[636,270],[664,263],
              [674,218],[615,205],[578,184],[550,194],[534,224]]
function inside(loop,x,y) {
  let hit=false
  for(let i=0,j=loop.length-1;i<loop.length;j=i++) {
    const [a,b]=loop[i], [p,q]=loop[j]
    if ((b>y)!==(q>y) && x<(p-a)*(y-b)/(q-b)+a) hit=!hit
  }
  return hit
}
function yard(x,y) {
  return x > -122 && x < 678 && y > -85 && y < 293 && (inside(pad,x,y) || inside(spur,x,y) ||
    Math.hypot(x-29,y-220)<34)
}
function shore(v) {
  return 748+.276*v+15*Math.sin(v*.0049)+8*Math.sin(v*.0121)-.000035*v*v
}
function patch(u,v,a,b,r,s) {
  const i=(u-a)/r,j=(v-b)/s
  return Math.max(0,1-i*i-j*j)
}

// Metres relative to the concrete apron. Heights around the waterline are
// deliberately continuous. For open water the submerged surface is clipped
// to a gently wind-ruffled level. The colour keeps the submerged sand bars.
function sample(u,v,out,at,grid,gloss) {
  const x=co*u-si*v,y=si*u+co*v
  const wash = noise(u/154,v/191)
  const bank = noise(u/47+11,v/57-27)
  const edge = noise(u/16-4,v/15+9)
  const pebble = noise(u/4.9,v/4.9)
  const fine = hash(Math.floor(u*1.61),Math.floor(v*1.61))
  const grain = fine*5+4*pebble
  const drift = 22*bank + 5*edge + 2*pebble
  const p=u+37*wash+drift, q=v+31*noise(u/220+7,v/186)+drift*.47
  const beach=shore(v)-u + .85*edge+.43*pebble
  const lane=road(u)
  const dst=Math.abs(v-lane)
  // Cusp-shaped sandy shoals between the long flooded swales.
  const channel = v-109+61*Math.sin(u*.0019) + .000078*(u+1360)**2
    + 6*noise(u/199,v/153)+2.3*edge+14*noise(u/337+6,v/236)
  const ridges=Math.sin(.062*channel+1.28*noise(u/461,channel/190)) +
    .232*Math.sin(.129*channel+1.053*wash)
  const field = smooth(-3260,-2244,u)*smooth(387,-177,u)*smooth(-112,212,v)*smooth(1249,804,v)
  const lagoon = patch(p,q + 118*wash + 33*bank,-1576,-651,1291,759)
  const ponds = patch(p,q,-142,137,1095,521)
  const bend = patch(p,q,-1846,-258,914,273)
  const spit = patch(p,q,-496,-204,547,184)
  const dunes = smooth(26,95,beach)*smooth(522,180,beach)
  const north = patch(p,q,-2520,1171,1277,791)
  let z=.127+.584*wash+.263*bank+.136*edge+.075*pebble+.026*fine
  z+=field*(ridges+1.214)-1.841*lagoon-1.13*ponds-.834*north
  z+=.98*spit+.937*bend+.85*patch(p,q,222,-782,459,650)
  z+=1.416*patch(p,q,-3104,18,611,603)
  // Open the channels into the basin by the road. Keep a few
  // interrupted, dry strips on the landward side of the swales.
  z-=field*(.583+.717*noise(u/663-16,v/470+39)+.144*bank)
  z+=.22*patch(p,q,-1904,524,1221,326)
  z+=dunes*(2.593+1.49*noise(u/26,v/43)+1.06*bank+.44*edge)
  z+=1.71*patch(p,q,-1830,-64,825,118)
  z+=1.29*patch(p,q,-881,-716,223,383)+1.17*patch(p,q,-1815,-557,213,128)
  z+=1.38*patch(p,q,-1681,-1337,437,203)+.93*patch(p,q,-1449,-1084,196,176)
  z-=.98*patch(p,q,-1739,289,934,208)+.37*patch(p,q,-559,812,844,354)
  z-=.74*patch(p,q,-895,-55,785,117)+.38*patch(p,q,226,-427,277,247)
  if (beach<83) z=mix(beach*.027,Math.max(.6,z),smooth(36,83,beach))
  // Production area and the launch apron sit above the tide.
  const factory = Math.max(Math.abs(.884*(u+3025)+.467*(v-2))/454,Math.abs(-.467*(u+3025)+.884*(v-2))/227)
  const solar=Math.max(Math.abs(.805*(u+2496)+.594*(v-225))/176,Math.abs(-.594*(u+2496)+.805*(v-225))/46)
  const industrial=yard(x,y)||factory+.012*edge<1
  const margin=smooth(1.173,1,factory)
  const roadside=smooth(38,13,dst)*smooth(0,56,beach)
  z=mix(z,1.877,Math.max(margin,roadside))
  z=mix(z,1.787,smooth(1.622,1,solar))
  if (industrial) z=2.117
  const sea=beach<=0,water=z<0
  if (grid) {
    // 9.84 m (tide) and 11.96 m (apron) are exact levels on a 2 cm grid.
    const h=water ? .018*pebble+(sea ? .041*edge : 0) : Math.min(4.81,z)
    out[at]=Math.round(8+50*h)
    out[at+1]=0
    out[at+2]=industrial ? 255 : !water && solar>1.19 && z>.451 && dst>26 && beach>53 ? 142 : 0
    return
  }
  // The waterline curves across the terrain cells. Drive the specular
  // transition per texel rather than switching the BRDF per whole quad.
  const fill=smooth(.058,-.021,z)
  gloss[at]=255
  gloss[at+1]=Math.round(mix(215,sea ? 91 : 102,fill))
  gloss[at+2]=Math.round(mix(4,sea ? 22 : 19,fill))
  let r,g,b
  if(water) {
    const deep=smooth(.02,1.02,-z)
    const streak=noise(u*.144, v*1.23-.044*u)
    const ripple=grain*.28+3.4*bank+1.7*edge+4.9*streak+1.8*wash
    if (sea) {
      const blue=smooth(28,483,-beach+drift)
      const angle=beach+.5*noise(u/12,v/17)+.094*pebble
      const glint=22*noise(angle/3.8,v/27)*(.65+.27*streak)
      const crest=smooth(.82,.998,Math.cos(.371*angle+.63*edge))*smooth(124,13,-beach)*smooth(-.57,.63,edge+.56*pebble)
      const lit=ripple+glint+crest*100+87*smooth(-5,.1,beach)
      r=25+54*(1-blue)+lit;g=83+47*(1-blue)+lit;b=110+20*(1-blue)+lit
    }else{
      r=mix(115,39,deep)+ripple
      g=mix(126,78,deep)+ripple
      b=mix(119,96,deep)+ripple
    }
  }else{
    const lush=clamp(.11+.95*z+.341*edge+.364*bank+.144*pebble)
    const reed=smooth(-.42,.255,.738*wash+.433*bank+.5*edge+.577*pebble+.191*fine)
    const wet=smooth(.344,0,z)
    const blades=grain+8*edge+8*bank+3.1*wash+3*fine
    const cover=clamp(lush+.12*pebble-.31*wet)*smooth(39,81,beach+drift*.303)
    r=mix(194-wet*67,119-44*reed,cover)+blades
    g=mix(177-wet*57,114-25*reed,cover)+blades
    b=mix(148-wet*43,73-17*reed,cover)+blades
    if (beach<58){
      const surf=14*noise(beach/8,v/64)+grain-31*smooth(14,0,beach)
      const f=smooth(58,42,beach)
      r=mix(r,210+surf,f);g=mix(g,191+surf,f);b=mix(b,161+surf,f)
    }
    if (industrial) {
      const panel=hash(Math.floor(x/7.7),Math.floor(y/6.4))
      const t=171+grain+7*panel+6*bank+6*edge
      r=t+7;g=t+5;b=t
    }
    const ramp=smooth(22,13,dst)*smooth(0,12,beach)
    const t=163+grain*1.6+bank*15
    r=mix(r,t+11,ramp);g=mix(g,t+7,ramp);b=mix(b,t-1,ramp)
  }
  out[at]=Math.round(255*clamp(r/255))
  out[at+1]=Math.round(255*clamp(g/255))
  out[at+2]=Math.round(255*clamp(b/255))
}

function axis(knots) {
  const grid=[knots[0][0]]
  for (const [end,n] of knots.slice(1)) {
    const start=grid.at(-1)
    for(let i=1;i<=n;i++) grid.push(+mix(start,end,i/n).toFixed(5))
  }
  return grid
}

export async function coastMaps(folder) {
  const plate=folder+'/coast-colour.jpg', relief=folder+'/coast-height.png'
  const orm=folder+'/coast-surfaces.jpg'
  const cols=axis([[u0],[-498,167],[829,201],[u1,63]])
  const rows=axis([[v0],[-465,58],[366,121],[v1,52]])
  const width=4096,height=2024
  const gloss=Buffer.alloc(width*height*3)
  const bytes=Buffer.alloc(width*height*3)
  for(let j=0;j<height;j++) {
    const v=mix(v1,v0,(j+.5)/height)
    for(let i=0;i<width;i++) sample(mix(u0,u1,(i+.5)/width),v,bytes,3*(j*width+i),false,gloss)
  }
  const geo=Buffer.alloc(rows.length*cols.length*3)
  for(const [j,v] of rows.entries()) for(const [i,u] of cols.entries()) {
    sample(u,v,geo,3*((rows.length-j-1)*cols.length+i),true)
  }
  await Promise.all([
    sharp(bytes,{raw:{width,height,channels:3}}).jpeg({quality:89,chromaSubsampling:'4:4:4'}).toFile(plate),
    sharp(gloss,{raw:{width,height,channels:3}}).resize(2048,1012)
      .jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(orm),
    sharp(geo,{raw:{width:cols.length,height:rows.length,channels:3}}).png().toFile(relief),
  ])
  const roadPoints=[]
  for(let u=u0;u<685;u+=12) roadPoints.push([u,+road(u).toFixed(4)])
  return {cols,rows,road:roadPoints,plate,relief,orm,yaw}
}
