// Original, seamless detail in local metres. No photographic sources. The fields
// repeat at both boundaries, including the samples used to differentiate height.
import sharp from 'sharp'

const mix = (a, b, t) => a + (b - a) * t
const byte = x => Math.round(255 * Math.min(1, Math.max(0, x)))
const smooth = v => v*v*(3-2*v)
const wrap = x => x - Math.floor(x)
const tau = 2 * Math.PI
function noise(width, height, seed) {
  let state = seed
  const grid = Float32Array.from({length: width*height}, () => {
    state ^= state << 13
    state ^= state >>> 17
    state ^= state << 5
    return state / 2147483648
  })
  return (u, v) => {
    const x = wrap(u)*width, y = wrap(v)*height
    const i = Math.floor(x), j = Math.floor(y)
    const k = (i+1)%width, a = j*width, b = (j+1)%height*width, t = smooth(x-i)
    return mix(mix(grid[a+i],grid[a+k],t),mix(grid[b+i],grid[b+k],t),smooth(y-j))
  }
}

const body = noise(5,6,88971), pores = noise(85,119,65185), grit = noise(183,185,15997)
const fibres = noise(7,157,28261), bands = noise(4,36,7401), mottling = noise(23,27,17719)
const cut = noise(43,46,27123), dune = noise(7,14,15381)

// height in texels, perceptual roughness multiplier, optional sRGB multiplier
function sample(pattern, u, v) {
  const b = body(u,v), m = mottling(u,v), p = pores(u,v), g = grit(u,v), c = cut(u,v)
  const striation = fibres(u,v), r = bands(u,v)
  const sand = .46*p + .24*g + .3*c
  const matrix = .46*b + .38*m + .16*c
  switch (pattern) {
    case 'float': // subdued broad roller wave in glazing
      return [1.13*b+.045*m+.022*r,.82+.077*b+.058*m]
    case 'wave': {
      const wind = dune(u,v+.016*m)
      return [1.1*wind+.17*r+.32*m+.061*striation,.8+.095*wind+.089*m]
    }
    case 'vitreous':
      return [.69*b+.19*m+.042*p+.046*c,.8+.1*m+.1*p+.093*b]
    case 'paint':
      return [1.19*b+.17*m+.066*p+.032*g,.806+.088*b+.094*p+.075*c]
    case 'satin':
      return [.35*b+.144*m+.061*p+.088*g,.802+.101*p+.116*g+.078*m]
    case 'mill':
      return [.61*b+.11*r+.104*striation+.028*g,.782+.099*b+.174*striation+.081*r+.061*g]
    case 'frost': {
      // Uneven cryogenic deposits. A thin, colder film shows through the
      // chalky blooms. Distort their boundaries with smaller ice crystals.
      const patch = dune(u+.018*m+.007*p, v+.023*c)
      const cover = smooth(Math.min(1,Math.max(0,.57+.39*patch+.25*m+.13*c+.11*p)))
      const crystal = .46*g+.33*p+.21*c
      const t = .868+.118*cover+.041*crystal+.018*m
      return [.91*cover+.43*patch+.15*m+.246*crystal, .68+.186*cover+.113*crystal+.057*m,
        t-.029*(1-cover), t, t+.042*(1-cover)]
    }
    case 'cast':
      return [.19*m+.19*c+.113*p+.115*g,.81+.138*sand+.106*m+.081*g]
    case 'oxide': {
      const bloom = Math.max(0, .19+matrix+.21*p)
      return [.35*b+.29*m+.14*p,.734+.19*bloom+.1*p,.969-.208*bloom,.965-.057*bloom,.908+.08*bloom]
    }
    case 'foil': {
      const folds = Math.abs(dune(u+.015*m,v+.012*c)+.18*m)
      return [2.01*folds+.25*Math.abs(m)+.13*c,.726+.264*folds+.124*p]
    }
    case 'anneal': {
      // Discoloured thermal oxide on hot hardware, with independent machining lines.
      const hot = .69*b+.22*m+.23*r, ash = .94+.041*g+.024*striation
      return [.9*b+.18*m+.11*striation+.053*g,.789+.16*hot+.097*striation+.059*g,
        ash-.31*Math.max(0,hot),ash-.156*Math.abs(hot)-.026,ash+.35*Math.min(0,hot)]
    }
    case 'sinter': {
      const t = .939+.053*b+.064*sand+.028*m
      return [.24*m+.13*c+.21*p+.113*g,.84+.107*m+.18*sand,t,t,t+.009*m]
    }
    case 'grain': {
      const y = v+.012*body(u,v)+.005*r+.0008*p
      const late = Math.pow(.5+.5*Math.sin(tau*y*22+1.7*m),5)
      const vessels = fibres(u,y)
      const t = .948+.057*vessels+.035*b-.125*late
      return [.137*r+.106*vessels-.179*late+.031*g,.803+.133*vessels+.134*late+.064*b,
        t+.021,t,t-.037*late-.014]
    }
    case 'vein': {
      const line = Math.exp(-Math.abs(Math.sin(tau*(u+2*v+.11*b+.018*m+.006*c)))*14)
      const t = .976+.02*m+.021*b-.17*line
      return [.19*b+.047*m+.04*p-.094*line,.797+.079*p+.136*line+.097*b,t,t+.005*line,t+.043*line]
    }
    case 'fossil': {
      const bed = bands(u,v+.009*b+.004*m)
      const voids = Math.max(0,p+.2*c-.5)
      const t = .943+.033*b+.032*m+.043*bed+.024*p-.25*voids
      return [.42*matrix+.25*bed+.116*sand-.61*voids,.837+.077*m+.102*p+.137*voids,t+.009,t,t-.014]
    }
    case 'crystal': {
      const t = .951+.032*b+.027*m+.097*p+.068*g-.23*Math.max(0,c-.52)
      return [.19*m+.099*c+.09*p+.096*g,.813+.126*p+.147*c+.11*g,t,t+.011*p,t+.031*c]
    }
    case 'lime':
      return [.43*b+.19*m+.172*c+.079*p+.088*g,.849+.117*sand+.079*m+.049*b]
    case 'aggregate': {
      const pinholes = Math.max(0,p+.28*c-.55)
      const t = .938+.038*b+.036*m+.03*sand-.22*pinholes
      return [.32*b+.177*m+.13*c+.121*p+.061*g-.69*pinholes,.813+.155*sand+.09*b+.094*pinholes,t,t,t]
    }
    case 'clay': {
      const t = .927+.064*matrix+.062*sand-.14*Math.max(0,p-.58)
      return [.59*matrix+.182*p+.142*g+.106*c,.849+.154*sand+.092*m,t+.027,t,t-.023]
    }
    case 'slate':
      return [.44*b+.28*m+.13*c+.111*p+.13*bands(u,v+.023*m),.825+.16*sand+.1*m+.067*b]
    case 'moss': {
      const t = .915+.066*b+.053*m+.04*c+.053*sand
      return [.47*m+.28*c+.177*g,.854+.113*m+.14*sand,t+.039*b,t,t-.022*b]
    }
    case 'grit': {
      const t = .943+.036*b+.039*m+.086*sand
      return [.29*m+.177*c+.183*p+.223*g,.849+.139*sand+.073*m+.071*g,t,t,t]
    }
    case 'elastomer':
      return [.09*c+.097*p+.132*g,.863+.104*p+.089*g+.088*c]
    case 'warp':
    case 'twill': {
      const x = u*32, y = v*32, carbon = pattern === 'twill'
      const across = (Math.floor(x)+Math.floor(y))%(carbon?4:2) < (carbon?2:1)
      const filaments = Math.sin(Math.PI*wrap(across?x:y))
      const t = .781+.17*filaments+(across?.041:0)+.024*g
      return [.411*filaments+(across?.043:-.043)+.032*g,.94-.213*filaments+.051*g,t,t,t]
    }
    default: throw Error('Unknown surface ' + pattern)
  }
}

const tiles = new Map()
export function tile(pattern) {
  if (!tiles.has(pattern)) tiles.set(pattern, generate(pattern))
  return tiles.get(pattern)
}

async function generate(pattern) {
  const size = ['fossil','grain','vein','anneal','mill','frost'].includes(pattern) ? 384 : 256
  const n = size*size, height = new Float32Array(n)
  const images = { normal: Buffer.alloc(3*n), mr: Buffer.alloc(3*n,255) }
  let roughness = 0
  for (let i=0; i<n; i++) {
    const [z,r,red,green,blue] = sample(pattern,(i%size+.5)/size,(Math.floor(i/size)+.5)/size)
    height[i] = z
    roughness += images.mr[i*3+1] = byte(r)
    if (red != null) {
      images.tint ??= Buffer.alloc(3*n)
      images.tint.set([byte(red),byte(green),byte(blue)],i*3)
    }
  }
  // glTF tangent space uses +Y. Account for downward PNG row order.
  for (let i=0; i<n; i++) {
    const x = i%size
    const dx = (height[i+(x?-1:size-1)]-height[i+(x<size-1?1:1-size)])*.5
    const dy = (height[(i+size)%n]-height[(i+n-size)%n])*.5
    const k = .5/Math.hypot(dx,dy,1)
    images.normal.set([byte(.5+dx*k),byte(.5+dy*k),byte(.5+k)],i*3)
  }
  const png = {}
  for (const [key,pixels] of Object.entries(images)) {
    png[key] = await sharp(pixels,{raw:{width:size,height:size,channels:3}}).png({compressionLevel:9}).toBuffer()
  }
  return { size, png, roughness:roughness/(n*255) }
}
