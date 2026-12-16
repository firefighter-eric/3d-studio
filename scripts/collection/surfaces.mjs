import sharp from 'sharp'

// Synthesise a small tile of moulded grip rubber. Normal maps in the
// workshop use a 24 mm repeat. The domain wraps before computing slopes.
export async function cameraFinishes(dir, random, brand) {
  const n = 768
  const period = 24
  const cells = Array.from({length: period*period}, () => [random(), random(), .7+random()*.3])
  const h = new Float32Array(n*n)
  const index = (x, y, size) => ((x+size)%size) + size*((y+size)%size)
  for (let j=0; j<n; j++) for (let i=0; i<n; i++) {
    const u = i/n * period, v = j/n * period
    const x = u + .06*Math.sin(v*8*Math.PI/period) + .014*Math.cos(v*48*Math.PI/period)
    const y = v + .07*Math.cos(u*14*Math.PI/period) + .016*Math.sin(u*48*Math.PI/period)
    let nearest = 10, next = 10, top = 0
    for (let a=-2; a<=2; a++) for (let b=-2; b<=2; b++) {
      const X=Math.floor(x)+a, Y=Math.floor(y)+b
      const [p,q,height] = cells[index(X,Y,period)]
      const d = (x-X-.1-.8*p)**2 + (y-Y-.1-.8*q)**2
      if (d < nearest) { next=nearest; nearest=d; top=height }
      else if (d < next) next=d
    }
    const bend = Math.min(1, 5.6*(Math.sqrt(next)-Math.sqrt(nearest)))
    h[j*n+i] = top * (.68*(bend*(2-bend)) + .32*(1-Math.sqrt(nearest))) + .064*random()
  }
  if (brand === 'hasselblad') {
    // Broken folds in the leatherette, including a shorter cross-grain.
    // Wrap the strokes through the edges of this normal-map tile.
    for (let i=0;i<h.length;i++) h[i] *= .28
    for (let j=0;j<730;j++) {
      const x = random()*n, y = random()*n
      const t = random()*Math.PI, length = 25 + 207*random()**2
      const depth = .25 + random()*.92
      const wave = 2+random()*9
      const c = Math.cos(t), s = Math.sin(t)
      for (let t=0;t<length;t+=.55) {
        const a = wave*Math.sin(t*.027) + .71*Math.sin(t*.19)
        const fade = Math.sin(Math.PI*t/length)**.65
        for (let d=-4;d<=4;d++) {
          const X = Math.round(x+t*c-(a+d)*s), Y = Math.round(y+t*s+(a+d)*c)
          const v = index(X,Y,n)
          h[v] = Math.min(h[v], .26 - fade*depth*Math.exp(-.32*d*d))
        }
      }
    }
  }
  const tile = Buffer.alloc(3*n*n)
  for(let y=0; y<n; y++) for(let x=0; x<n; x++) {
    const a=1.47*(h[index(x-1,y,n)]-h[index(x+1,y,n)])
    const b=1.47*(h[index(x,y+1,n)]-h[index(x,y-1,n)])
    const scale=127.5/Math.hypot(a,b,1)
    const k=3*(y*n+x)
    tile[k]=Math.round(127.5+scale*a)
    tile[k+1]=Math.round(127.5+scale*b)
    tile[k+2]=Math.round(127.5+scale)
  }
  await sharp(tile,{raw:{width:n,height:n,channels:3}}).png().toFile(dir+'/grip.png')

  // Angle-dependent colour is approximated by a low-frequency coating
  // gradient, leaving the glass surface to carry real-time highlights.
  const size=256
  const filter = Buffer.alloc(size*size*3)
  for(let y=0; y<size; y++) for(let x=0; x<size; x++) {
    const t=x/(size-1), v=y/(size-1)
    const falloff = 1-.24*((t-.5)**2+(v-.5)**2)
    const values = brand === 'hasselblad' ? [
      4 + 15*(1-v)**2 + t*8,
      21 + 49*v*(1-t*.74) + 6*t,
      27 + 27*v + 9*t,
    ] : brand === 'canon' ? [
      12 + 17*(1-t)**2 + 9*v,
      37 + 21*t + 7*(1-v),
      49 + 23*t + 11*(1-v),
    ] : [
      13+108*(1-t)**3*(1-v)**3,
      32+69*t+38*(1-v),
      82+125*(1-t*.66)*(1-v)+12*Math.sin(3*t+2*v)
    ]
    values.forEach((c,i)=>{filter[3*(y*size+x)+i]=Math.round(c*falloff)})
  }
  await sharp(filter,{raw:{width:size,height:size,channels:3}}).png().toFile(dir+'/filter.png')
}

// Anti-reflection colour varies continuously over the element radius.
// The separate transparent crowns and blades remain real curved geometry.
export async function lensCoating(dir, brand) {
  const n=512, data=Buffer.alloc(n*n*3)
  for (let y=0; y<n; y++) for(let x=0; x<n; x++) {
    const u=2*(x+.5)/n-1, v=2*(y+.5)/n-1
    const r=Math.hypot(u,v)
    const g=(centre,spread) => Math.exp(-(((r-centre)/spread)**2))
    const rim = g(.877,.089)*(.81-.49*u-.28*v)
    const blue = g(.66,.119)*(.65+.25*u-.19*v)
    const gold = g(.756,.086)*(.86-.41*v-.09*u)
    const green = g(.46,.14)*Math.exp(-12*u*u)
    const magenta = g(.28,.059)*Math.exp(-19*u*u)
    const channel = brand === 'hasselblad' ? [
      15+rim*108+magenta*107+blue*31, 14+rim*77+green*99+blue*34, 17+rim*103+green*76+magenta*49+blue*37,
    ] : [39+rim*124+blue*23+gold*83,29+rim*112+blue*37+gold*55,36+rim*123+blue*92+gold*13]
    channel.forEach((c,i)=>{data[3*(x+n*y)+i]=Math.min(255,Math.round(c))})
  }
  await sharp(data,{raw:{width:n,height:n,channels:3}}).png().toFile(dir+'/coating.png')
}

// Tile the yarn crossovers over 24 mm and derive a tangent-space normal
// field. The repeat stays continuous around the curved straps via their UVs.
export async function textileFinishes(dir, random, patterns) {
  const n=512, period=2*Math.PI/n
  const idx=(x,y)=>((x+n)%n)+((y+n)%n)*n
  for(const pattern of patterns) {
    const z=new Float32Array(n*n)
    const out=Buffer.alloc(n*n*3)
    for(let i=0;i<n*n;i++) {
      const x=(i%n)*period, y=Math.floor(i/n)*period
      const w=pattern==='twill'?28*x+14*y:24*x
      const t=pattern==='twill'?32*y-8*x:32*y
      const loops=.51*Math.cos(w+.79*Math.sin(t))+.33*Math.cos(t-.54*Math.sin(w))
      const pile=.24*Math.cos(2*w+.7*Math.sin(t))+.12*Math.sin(3*t)+.053*random()
      const weave=(.5+.5*Math.cos(w))*Math.sin(t/2)*Math.cos(w/2)
      z[i]=pattern==='twill' ? loops+pile+.35*weave :
        .52*Math.cos(w+.64*Math.sin(t))+.23*Math.sin(t)+.41*weave+.52*pile+.19*random()
    }
    for(let y=0;y<n;y++) for(let x=0;x<n;x++) {
      const a=2.19*(z[idx(x-1,y)]-z[idx(x+1,y)])
      const b=2.19*(z[idx(x,y+1)]-z[idx(x,y-1)])
      const k=127.5/Math.hypot(a,b,1), j=3*idx(x,y)
      out[j]=Math.round(127.5+k*a)
      out[j+1]=Math.round(127.5+k*b)
      out[j+2]=Math.round(127.5+k)
    }
    await sharp(out,{raw:{width:n,height:n,channels:3}}).png().toFile(dir+'/'+pattern+'.png')
  }
}

export async function pancakeCoating(dir) {
  // Angle-dependent highlights come from the curved mesh and environment.
  // This low-frequency layer supplies the interference tint across the glass.
  const n=384, out=Buffer.alloc(n*n*3)
  for(let y=0;y<n;y++) for(let x=0;x<n;x++) {
    const u=x/(n-1), v=y/(n-1)
    const q=.51*u+.49*v
    const t=.26+.64*v+.11*Math.cos(4*q)
    const wave=Math.sin(5.1*q-1.4)
    const rgb=[139+58*t+52*Math.cos(q*7.3),104+84*t+31*wave,191+62*t]
    rgb.forEach((c,i)=>{out[3*(x+n*y)+i]=Math.round(Math.min(255,Math.max(0,c)))})
  }
  await sharp(out,{raw:{width:n,height:n,channels:3}}).png().toFile(dir+'/pancake.png')
}

// Change the pitch of the open knit inside each ear cushion. The letters
// are formed by the finer weave, so they stay subtle at normal distances.
export async function driverKnit(dir, random) {
  const w=576, h=768
  for(const side of ['left','right']) {
    const data=Buffer.alloc(3*w*h)
    for(let i=0;i<w*h;i++) {
      const x=(i%w+.5)/w*48-24, y=(Math.floor(i/w)+.5)/h*64-32
      const hole=Math.hypot((x+.36)/7.389,(y+6.59)/6.993)
      const stem=x>=-9.04&&x<=-3.51&&Math.abs(y)<13.325
      const foot=y>8.137&&y<13.325&&x>=-8.83&&x<9.388
      const bowl=(x<-.352 ? (Math.abs(y+6.59)<6.736&&Math.abs(y+6.59)>2.56&&x>=-7.651) :
        (hole<1.10&&hole>.414))
      const leg=y>-.991&&y<13.325&&x>-3.722+y*.596&&x<2.415+y*.563
      const mark=stem||(side==='left'?foot:bowl||leg)
      const f=mark?2.088:1
      const a=x*f*.53+y*f*.433, b=y*f*.433-x*f*.53
      const thread=u=>Math.pow(.5+.5*Math.cos(2*Math.PI*u),2.442)
      const bands=Math.max(thread(a+.083*Math.cos(b*Math.PI*2)),thread(b-.116*Math.cos(a*Math.PI*2)))
      const light=6+4.69*random()+bands*(mark?15.6:23.1)+1.86*Math.cos(a*49.1)
      data[i*3]=light*.781
      data[i*3+1]=light*.884
      data[i*3+2]=light
    }
    await sharp(data,{raw:{width:w,height:h,channels:3}}).png().toFile(dir+'/'+side+'.png')
  }
}
