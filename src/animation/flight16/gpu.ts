import { groups, maxExposures, pose, stride, type Layer } from './motion'
import { fieldsAt, readMesh, sheets } from './mesh'
import * as shader from './programs'

const base = '/animations/flight16/'

export async function prepareFilm(canvas: HTMLCanvasElement, signal: AbortSignal, onFailure: (e: unknown) => void) {
  const context = canvas.getContext('webgl2', { antialias: false, alpha: false, depth: false })
  if (!context) throw Error('WebGL 2 unavailable')
  const gl = context
  const file = async (path: string) => {
    const response = await fetch(base + path, { signal })
    if (!response.ok) throw Error('Cannot load ' + path)
    return response
  }
  const images = ['shore', 'cirrus', ...Array.from({ length: sheets }, (_, i) => 'cloud-' + i)]
  const [mesh, blobs] = await Promise.all([
    Promise.all(groups.map(async name => readMesh(await (await file(name + '.bin')).arrayBuffer()))),
    Promise.all(images.map(async name => (await file(name + '.webp')).blob())),
  ])
  signal.throwIfAborted()
  const free: (() => void)[] = []
  const dispose = () => {
    for (const fn of free.splice(0).reverse()) fn()
  }
  signal.addEventListener('abort', dispose, { once: true })
  const keep = <T>(object: T | null, destroy: (o: T) => void) => {
    if (!object) throw Error('WebGL allocation failed')
    free.push(() => destroy(object))
    return object
  }
  const program = (vertex: string, fragment: string) => {
    const p = keep(gl.createProgram(), o => gl.deleteProgram(o))
    const compile = (type: number, source: string) => {
      const s = gl.createShader(type)
      if (!s) throw Error('No shader')
      gl.shaderSource(s, shader.header + source)
      gl.compileShader(s)
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) {
        const log = gl.getShaderInfoLog(s)
        gl.deleteShader(s)
        throw Error(log || 'Shader compile error')
      }
      gl.attachShader(p, s)
      gl.deleteShader(s)
    }
    compile(gl.VERTEX_SHADER, vertex)
    compile(gl.FRAGMENT_SHADER, fragment)
    gl.linkProgram(p)
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p) || 'Link error')
    const uniforms = new Map<string, WebGLUniformLocation | null>()
    return (frame: number, images: Record<string, WebGLTexture> = {}) => {
      gl.useProgram(p)
      const locate = (name: string) => {
        if (!uniforms.has(name)) uniforms.set(name, gl.getUniformLocation(p, name))
        return uniforms.get(name)!
      }
      gl.uniform1f(locate('frame'), frame)
      Object.entries(images).forEach(([name, texture], i) => {
        gl.activeTexture(gl.TEXTURE0 + i)
        gl.bindTexture(gl.TEXTURE_2D, texture)
        gl.uniform1i(locate(name), i)
      })
      return locate
    }
  }
  const hull = program(shader.hullVertex, shader.hullFragment)
  const jet = program(shader.jetVertex, shader.jetFragment)
  const sky = program(shader.screen, shader.sky)
  const weather = program(shader.screen, shader.weather)
  const shore = program(shader.screen, shader.shore)
  const lens = program(shader.screen, shader.lens)
  const buffer = () => keep(gl.createBuffer(), o => gl.deleteBuffer(o))
  function array() {
    const vao = keep(gl.createVertexArray(), o => gl.deleteVertexArray(o))
    gl.bindVertexArray(vao)
    return vao
  }
  const cues = buffer()
  const rows = new Float32Array(maxExposures * stride)
  gl.bindBuffer(gl.ARRAY_BUFFER, cues)
  gl.bufferData(gl.ARRAY_BUFFER, rows.byteLength, gl.DYNAMIC_DRAW)
  const models = mesh.map(({ data, indices }) => {
    const vao = array()
    gl.bindBuffer(gl.ARRAY_BUFFER, buffer())
    gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW)
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, buffer())
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, indices, gl.STATIC_DRAW)
    for (const [id, n, offset] of [[0, 3, 0], [1, 3, 12], [2, 3, 24], [3, 2, 27]]) {
      gl.enableVertexAttribArray(id)
      gl.vertexAttribPointer(id, n, id < 2 ? gl.FLOAT : gl.UNSIGNED_BYTE, id >= 2, 32, offset)
    }
    return { vao, count: indices.length }
  })
  const quad = array()
  gl.bindVertexArray(null)
  const instances = (vao: WebGLVertexArrayObject, start: number) => {
    gl.bindVertexArray(vao)
    gl.bindBuffer(gl.ARRAY_BUFFER, cues)
    for (let i = 0; i < 3; i++) {
      gl.enableVertexAttribArray(i + 4)
      gl.vertexAttribPointer(i + 4, 4, gl.FLOAT, false, stride * 4, start * stride * 4 + i * 16)
      gl.vertexAttribDivisor(i + 4, 1)
    }
  }

  function texture() {
    const t = keep(gl.createTexture(), o => gl.deleteTexture(o))
    gl.bindTexture(gl.TEXTURE_2D, t)
    for (const prop of [gl.TEXTURE_MAG_FILTER, gl.TEXTURE_MIN_FILTER])
      gl.texParameteri(gl.TEXTURE_2D, prop, gl.LINEAR)
    for (const prop of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T])
      gl.texParameteri(gl.TEXTURE_2D, prop, gl.CLAMP_TO_EDGE)
    return t
  }
  // The small solid geometry benefits more from multisampling than from a
  // larger full-screen weather pass. Keep mobile GPU memory bounded.
  const hdr = !!(gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'))
  const fmt = hdr ? gl.RGBA16F : gl.RGBA8
  const supported: Int32Array = gl.getInternalformatParameter(gl.RENDERBUFFER, fmt, gl.SAMPLES)
  const samples = supported.includes(4) ? 4 : supported.includes(2) ? 2 : 0
  const w = canvas.width = window.matchMedia('(pointer: coarse)').matches ? 540 : 720
  const h = canvas.height = w * 16 / 9
  const framebuffer = () => {
    const target = keep(gl.createFramebuffer(), o => gl.deleteFramebuffer(o))
    gl.bindFramebuffer(gl.FRAMEBUFFER, target)
    return target
  }
  const renderbuffer = (kind: number, attachment: number) => {
    const value = keep(gl.createRenderbuffer(), o => gl.deleteRenderbuffer(o))
    gl.bindRenderbuffer(gl.RENDERBUFFER, value)
    gl.renderbufferStorageMultisample(gl.RENDERBUFFER, samples, kind, w, h)
    gl.framebufferRenderbuffer(gl.FRAMEBUFFER, attachment, gl.RENDERBUFFER, value)
  }
  function check() {
    if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE)
      throw Error('Incomplete film framebuffer')
  }
  const resolve = framebuffer()
  const scene = texture()
  gl.texStorage2D(gl.TEXTURE_2D, 1, fmt, w, h)
  gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, scene, 0)
  check()
  const target = samples ? framebuffer() : resolve
  if (samples) renderbuffer(fmt, gl.COLOR_ATTACHMENT0)
  renderbuffer(gl.DEPTH_COMPONENT16, gl.DEPTH_ATTACHMENT)
  check()
  gl.viewport(0, 0, w, h)

  // Keep only the opening cloud field and the two adjoining sheets on the GPU.
  // Decode asynchronously, and reject stale completions after a scrub or unmount.
  const upload = async (i: number, target: WebGLTexture) => {
    const bitmap = await createImageBitmap(blobs[i], { premultiplyAlpha: 'none', colorSpaceConversion: 'none' })
    try {
      signal.throwIfAborted()
      gl.bindTexture(gl.TEXTURE_2D, target)
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, bitmap)
      return target
    } finally {
      bitmap.close()
    }
  }
  const [coast, cirrus, first] = await Promise.all([0, 1, 2].map(i => upload(i, texture())))
  const pool = [texture(), texture()]
  const loaded = new Map<number, WebGLTexture>([[0, first]])
  let wanted = 0, layer: Layer = 'all', decoding = false
  async function decodeNext() {
    if (decoding || signal.aborted) return
    const { a, prefetch } = fieldsAt(wanted)
    const missing = [a, prefetch].find(i => !loaded.has(i))
    if (missing === undefined) return
    decoding = true
    try {
      for (const [i, tex] of loaded) {
        if (i !== 0 && i !== a && i !== prefetch) {
          loaded.delete(i)
          pool.push(tex)
        }
      }
      const tex = await upload(missing + 2, pool.pop()!)
      loaded.set(missing, tex)
      decoding = false
      draw(wanted, layer)
    } catch (error) {
      if (!signal.aborted) onFailure(error)
    }
  }

  function draw(frame: number, visible: Layer) {
    if (signal.aborted || gl.isContextLost()) return
    wanted = frame
    layer = visible
    const { a, b } = fieldsAt(frame)
    void decodeNext()
    const current = loaded.get(a), nextTile = loaded.get(b)
    if (!current || !nextTile) return
    const commands = pose(frame, visible)
    const count = [0, 0, 0, 0]
    commands.forEach((row, i) => {
      rows.set(row, i * stride)
      count[row[8]]++
    })
    gl.bindBuffer(gl.ARRAY_BUFFER, cues)
    gl.bufferSubData(gl.ARRAY_BUFFER, 0, rows)
    gl.bindFramebuffer(gl.FRAMEBUFFER, target)
    const premul = () => gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA)
    const plate = () => {
      gl.bindVertexArray(null)
      gl.drawArrays(gl.TRIANGLES, 0, 3)
    }
    const solids = (from: number, to: number, begin: number) => {
      gl.clear(gl.DEPTH_BUFFER_BIT)
      gl.enable(gl.DEPTH_TEST)
      premul()
      hull(frame)
      for (let i = from; i <= to; i++) {
        if (!count[i]) continue
        const model = models[i]
        instances(model.vao, begin)
        gl.drawElementsInstanced(gl.TRIANGLES, model.count, gl.UNSIGNED_SHORT, 0, count[i])
        begin += count[i]
      }
      gl.disable(gl.DEPTH_TEST)
    }
    const expose = (lo: number, hi: number, start: number, amount: number) => {
      if (!amount) return
      const flame = (halo: boolean) => {
        gl.blendFunc(gl.ONE, gl.ONE)
        const uniform = jet(frame)
        gl.uniform1i(uniform('halo'), halo ? 1 : 0)
        instances(quad, start)
        gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, amount)
      }
      flame(false)
      solids(lo, hi, start)
      flame(true)
    }
    gl.disable(gl.BLEND)
    sky(frame, { cirrus })
    plate()
    gl.enable(gl.BLEND)
    expose(1, 1, 1, count[1])
    premul()
    weather(frame, { first, current, nextTile })
    plate()
    expose(2, 3, 1 + count[1], count[2] + count[3])
    solids(0, 0, 0)
    shore(frame, { coast })
    plate()
    gl.disable(gl.BLEND)
    if (samples) {
      gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, resolve)
      gl.blitFramebuffer(0, 0, w, h, 0, 0, w, h, gl.COLOR_BUFFER_BIT, gl.NEAREST)
    }
    gl.bindFramebuffer(gl.FRAMEBUFFER, null)
    lens(frame, { scene })
    plate()
  }
  draw(0, 'all')
  if (gl.getError() !== gl.NO_ERROR) throw Error('Failed to draw Flight 16')
  return draw
}
