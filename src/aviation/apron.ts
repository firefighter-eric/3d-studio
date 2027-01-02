import { DataTexture, EquirectangularReflectionMapping, FloatType, RGBAFormat } from 'three'

// A distant airfield, used for lighting only. Separate the cool skylight from
// warm concrete, with a broken horizon to read curvature in the windshields,
// polished lips and struts. Highlights are linear HDR, not painted into the GLB.
export function apronReflections() {
  const w = 1024, h = w/2
  const pixels = new Float32Array(w*h*4)
  for (let i=0; i<w; i++) {
    const t = i*Math.PI*2/w
    const c = Math.cos(t), s = Math.sin(t)
    const bank = .012*Math.cos(11*t) + .021*Math.sin(6*t) + .005*Math.sin(95*t)
    const bay = i*16/w, u = bay%1, phase = Math.floor(bay)
    const roof = .038 + .049*Math.sin(phase*7.1)**2 - .034*Math.abs(u-.5)
    const facade = phase%3 !== 0 && u>.12 && u<.96
    const haze = .48+.48*Math.sin(t*3+.6)
    for (let j=0; j<h; j++) {
      const v = j*2/h-1
      let r, g, b
      if (v < -.052) {
        // The apron and a pair of wide, worn paint lines.
        const light = .128 + .105*Math.min(1,-v*2) + .025*c
        const distance = Math.abs(s/(v-.002))
        const stripe = Math.abs(distance-2.85)<.101 || Math.abs(distance-.82)<.043
        const k = light + (stripe ? .46 : 0)
        r=k*1.07; g=k; b=k*.96
      } else if (facade && v<roof) {
        const window = v > .004 && v < .024 && u*16%1>.17
        const door = u>.34 && u<.66 && v<.003
        const k = window ? .94+1.9*haze : door ? .028 : .13+.29*haze+.032*Math.cos(226*u)
        r=k*.9; g=k; b=k*1.1
      } else if (v < bank) {
        r=.044; g=.068; b=.076
      } else {
        const sky = Math.min(1,Math.max(0,v*1.59))
        const mist = Math.sin(13*t+v*17)+.48*Math.cos(34*t-v*27)+.33*Math.sin(61*t+v*71)
        const cloud = Math.max(0,mist+.08)**2 * Math.exp(-9*(v-.32)**2)
        const sun = Math.exp(46*(.7*c-.714*s-1)-75*(v-.38)**2)
        const glow = .43*cloud + 6.4*sun
        r=1.39-1.19*sky+glow; g=1.62-1.22*sky+glow; b=1.93-1.08*sky+glow*.96
      }
      const offset = (j*w+i)*4
      pixels[offset]=r
      pixels[offset+1]=g
      pixels[offset+2]=b
      pixels[offset+3]=1
    }
  }
  const texture = new DataTexture(pixels,w,h,RGBAFormat,FloatType)
  texture.mapping = EquirectangularReflectionMapping
  texture.needsUpdate = true
  return texture
}
