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
    const values = brand === 'canon' ? [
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
export async function lensCoating(dir) {
  const n=512, data=Buffer.alloc(n*n*3)
  for (let y=0; y<n; y++) for(let x=0; x<n; x++) {
    const u=2*(x+.5)/n-1, v=2*(y+.5)/n-1
    const r=Math.hypot(u,v)
    const g=(centre,spread) => Math.exp(-(((r-centre)/spread)**2))
    const rim = g(.877,.089)*(.81-.49*u-.28*v)
    const blue = g(.66,.119)*(.65+.25*u-.19*v)
    const gold = g(.756,.086)*(.86-.41*v-.09*u)
    const channel = [39+rim*124+blue*23+gold*83,29+rim*112+blue*37+gold*55,36+rim*123+blue*92+gold*13]
    channel.forEach((c,i)=>{data[3*(x+n*y)+i]=Math.min(255,Math.round(c))})
  }
  await sharp(data,{raw:{width:n,height:n,channels:3}}).png().toFile(dir+'/coating.png')
}
