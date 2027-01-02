// Append a chart without cutting seams or changing a single source index. Choose
// one plane per connected patch. Preserve mill/wood direction on vertical parts.
// The oblique alternatives keep returns and smoothly bevelled edges visible.
const unit = ([x,y,z]) => {
  const length = Math.hypot(x,y,z)
  return [x/length,y/length,z/length]
}
const cross = ([x,y,z],[a,b,c]) => [y*c-z*b,z*a-x*c,x*b-y*a]
const planes = [
  [0,0,1],[1,0,0],[0,1,0],
  [.089,.151,1],[1,.089,-.151],[-.151,1,.089],
  [1,.653,.817],[-.81,1,.744],[.746,-.917,1],[.921,.787,-1],
  [.314,-.271,1],[-1,.287,.357],[.367,1,-.309],
].map(axis => {
  const n = unit(axis)
  const u = unit(cross(Math.abs(n[1])>.9 ? [0,0,-1] : [0,1,0],n))
  return { n, u, v:cross(n,u) }
})

export function components(count, indices) {
  const parent = new Uint32Array(count)
  for (let i=0; i<count; i++) parent[i] = i
  function find(i) {
    while (parent[i] !== i) {
      parent[i] = parent[parent[i]]
      i = parent[i]
    }
    return i
  }
  const length = indices?.length ?? count
  const at = i => indices ? indices[i] : i
  for (let i=0; i<length; i+=3) {
    const a = find(at(i))
    parent[find(at(i+1))] = a
    parent[find(at(i+2))] = a
  }

  return find
}

export function project(position, indices, scale, pitch, radius = 0) {
  const count = position.length/3
  const find = components(count, indices)
  const length = indices?.length ?? count
  const at = i => indices ? indices[i] : i
  // Linked components often include many thousands of tiny isolated quads.
  // Keep only the best score per island rather than a vertices × planes table.
  const which = new Uint8Array(count)
  const first = new Uint32Array(count), next = new Uint32Array(length/3)
  for (let t=0; t<length/3; t++) {
    const k = find(at(3*t))
    next[t] = first[k]
    first[k] = t+1
  }
  const scores = new Float64Array(planes.length)
  const [sx,sy,sz] = scale
  for (let k=0; k<count; k++) {
    if (!first[k]) continue
    scores.fill(0)
    for (let j=first[k]; j; j=next[j-1]) {
      const i = (j-1)*3
      const a = 3*at(i), b = 3*at(i+1), c = 3*at(i+2)
      const x = (position[b]-position[a])*sx, y = (position[b+1]-position[a+1])*sy, z = (position[b+2]-position[a+2])*sz
      const u = (position[c]-position[a])*sx, v = (position[c+1]-position[a+1])*sy, w = (position[c+2]-position[a+2])*sz
      const nx = y*w-z*v, ny = z*u-x*w, nz = x*v-y*u
      const area = Math.hypot(nx,ny,nz)
      if (area === 0) continue
      for (let p=0; p<planes.length; p++) {
        const n = planes[p].n
        const projected = Math.abs(nx*n[0]+ny*n[1]+nz*n[2])
        // A narrow edge must not collapse just because a large face dominates.
        scores[p] += projected < area*.00001 ? -1e12 : projected - Math.max(0,.18*area-projected)*3
      }
    }
    let best = -Infinity
    for (let p=0; p<planes.length; p++) {
      if (scores[p]>best) {
        best = scores[p]
        which[k] = p
      }
    }
  }
  const uv = new Float32Array(count*2)
  function place(i,k,cos,sin) {
    const {u,v} = planes[which[k]]
    const x = (position[3*i]-position[3*k])*sx/pitch
    const y = (position[3*i+1]-position[3*k+1])*sy/pitch
    const z = (position[3*i+2]-position[3*k+2])*sz/pitch
    const s = u[0]*x+u[1]*y+u[2]*z
    const t = -v[0]*x-v[1]*y-v[2]*z
    // De-correlate adjacent panels without amplifying world-coordinate rounding.
    uv[2*i] = cos*s-sin*t+(k%109)/109
    uv[2*i+1] = sin*s+cos*t+(k%131)/131
  }
  for (let i=0; i<count; i++) place(i,find(i),1,0)

  // An almost straight run of vertices on a floor plate can become exactly
  // collinear after writing the floats or changing the V origin on import.
  // Retry only affected islands. Never move a vertex or alter a shared edge.
  const flip = y => Math.fround(1-y)
  function collapsed(i) {
    const a = at(i), b = at(i+1), c = at(i+2)
    const x = uv[2*b]-uv[2*a], y = uv[2*c]-uv[2*a]
    const s = uv[2*a+1], t = uv[2*b+1], r = uv[2*c+1]
    if (x*(r-s)!==y*(t-s) && x*(flip(r)-flip(s))!==y*(flip(t)-flip(s))) return false
    const ax = position[3*b]-position[3*a], ay = position[3*b+1]-position[3*a+1], az = position[3*b+2]-position[3*a+2]
    const bx = position[3*c]-position[3*a], by = position[3*c+1]-position[3*a+1], bz = position[3*c+2]-position[3*a+2]
    return ax*by!==ay*bx || ax*bz!==az*bx || ay*bz!==az*by
  }
  function needsRotation(k) {
    for (let j=first[k]; j; j=next[j-1]) if (collapsed(3*(j-1))) return true
    return false
  }
  // These cryogenic skins share welded vertices across the back of the
  // cylinder. Fold two half-circumferences onto one chart to keep both
  // joins continuous without splitting geometry. Offset V slightly around
  // the shell to break bilateral repetition. Domes and fittings stay planar.
  function wrapBand(k) {
    for (let j=first[k]; j; j=next[j-1]) {
      for (let t=3*(j-1); t<3*j; t++) {
        const i = at(t)
        const r = Math.hypot(position[3*i]*sx,position[3*i+2]*sz)
        if (Math.abs(r-radius) > radius*.022) return
      }
    }
    for (let j=first[k]; j; j=next[j-1]) {
      for (let t=3*(j-1); t<3*j; t++) {
        const i = at(t)
        const x = position[3*i]*sx, y = position[3*i+1]*sy, z = position[3*i+2]*sz
        uv[2*i] = radius*Math.atan2(Math.abs(z),x)/pitch
        uv[2*i+1] = (.13*z-y)/pitch
      }
    }
  }
  for (let k=0; k<count; k++) {
    if (!first[k]) continue
    if (radius > 0) wrapBand(k)
    if (!needsRotation(k)) continue
    for (let step=1; step<=64; step++) {
      const angle = step*.000911
      const cos = Math.cos(angle), sin = Math.sin(angle)
      for (let j=first[k]; j; j=next[j-1]) {
        const i = 3*(j-1)
        for (let t=i; t<i+3; t++) place(at(t),k,cos,sin)
      }
      if (!needsRotation(k)) break
      if (step===64) throw Error('Check the projected chart near vertex '+k)
    }
  }
  return uv
}
