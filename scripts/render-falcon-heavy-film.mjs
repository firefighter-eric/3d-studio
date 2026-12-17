// Render from the user's existing Chrome session on a loopback-only Vite server.
// No new browser profile, remote debugging port, or credentials are needed.
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import { createHash } from 'node:crypto'
import { mkdir, readFile, rename, rm, writeFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { join } from 'node:path'
import { createServer } from 'vite'
import sharp from 'sharp'
import { DURATION as duration } from '../src/animation/falcon-heavy/mission.ts'

const folder = fileURLToPath(new URL('../output/videos/', import.meta.url))
const publicFolder = fileURLToPath(new URL('../public/videos/', import.meta.url))
const name = 'falcon-heavy-dual-landing'
const temporary = join(folder, name + '.partial.mp4'), output = join(folder, name + '.mp4')
const width = 1920, height = 1080, fps = 30, frames = Math.round(duration * fps)
const host = '127.0.0.1', port = 5194, origin = 'http://' + host + ':' + port
const hash = bytes => createHash('sha256').update(bytes).digest('hex')
const readInputs = async () => {
  const model = await readFile(new URL('../public/models/falcon-heavy.glb', import.meta.url))
  const sources = await Promise.all(['mission.ts', 'world.ts', 'Canvas.tsx'].map(file =>
    readFile(new URL('../src/animation/falcon-heavy/' + file, import.meta.url))))
  return { modelSha256: hash(model), renderSourceSha256: hash(Buffer.concat(sources)) }
}

const html = `<!doctype html><html lang="zh-CN"><meta charset="UTF-8">
<title>猎鹰重型 · 本地影片导出</title>
<style>body{background:#121820;color:#fff;font:16px system-ui;padding:24px}
iframe{width:${width}px;height:${height}px;transform:scale(.5);transform-origin:0 0;border:0}
button{padding:8px 18px;font:inherit}output{padding-left:16px}</style>
<h2>猎鹰重型 · 双芯归来</h2>
<p>使用本机 Chrome 导出 1920 × 1080 的无声短片。完成前请保留本页。</p>
<p><button disabled>开始渲染</button><output>正在载入模型</output></p>
<iframe title="回收短片" src="/?render=falcon-heavy#animations/falcon-heavy-recovery"></iframe>
<script type="module">
const player = document.querySelector('iframe')
const status = document.querySelector('output')
const start = document.querySelector('button')
const timer = setInterval(async () => {
  const view = player.contentWindow
  if (!view.document.querySelector('.fh-export[data-rendered="true"]') || !view.__falconHeavyFilm) return
  clearInterval(timer)
  await view.document.fonts.ready
  if (view.__falconHeavyFilm.duration !== ${duration}) throw Error('Duration changed')
  status.textContent = '准备就绪'
  start.disabled = false
}, 200)
start.onclick = async () => {
  start.disabled = true
  try {
    const film = player.contentWindow.__falconHeavyFilm
    for (let i = 0; i <= ${frames}; ++i) {
      const poster = i === ${frames}
      status.textContent = poster ? '正在编码和保存海报' : '渲染进度 ' + i + ' / ${frames}'
      const png = film.render(poster ? 45.2 : i / ${fps}, !poster)
      const data = png.slice(png.indexOf(',') + 1)
      const body = Uint8Array.fromBase64 ? Uint8Array.fromBase64(data) : Uint8Array.from(atob(data), c => c.charCodeAt(0))
      const reply = await fetch('/film/' + i, {method:'POST', headers:{'Content-Type':'image/png'}, body})
      if (!reply.ok) throw Error('Frame ' + i + ' failed')
    }
    status.textContent = '已保存全部 ${frames} 帧和海报'
  } catch (error) {
    status.textContent = String(error)
  }
}
</script></html>`

await mkdir(folder, { recursive: true })
await mkdir(publicFolder, { recursive: true })
const inputs = await readInputs()
let encoder, completion, next = 0, busy = false, saved = false

function startEncoder() {
  encoder = spawn(process.env.FFMPEG_PATH || 'ffmpeg', [
    '-hide_banner', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-vcodec', 'png',
    '-framerate', String(fps), '-i', 'pipe:0', '-an', '-c:v', 'libx264', '-preset', 'slow',
    '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', temporary,
  ], { stdio: ['pipe', 'ignore', 'inherit'] })
  completion = once(encoder, 'exit').then(([code]) => {
    if (code !== 0) throw Error('ffmpeg exited with ' + code)
  })
  completion.catch(() => {})
  encoder.stdin.on('error', () => {})
}

async function finalize(png) {
  encoder.stdin.end()
  await completion
  const current = await readInputs()
  if (JSON.stringify(inputs) !== JSON.stringify(current)) throw Error('Render inputs changed')
  const bytes = await readFile(temporary)
  const manifest = {
    title: '猎鹰重型：双芯归来', file: 'output/videos/' + name + '.mp4', distribution: 'local-only',
    width, height, fps, frames, duration, audio: false, bytes: bytes.length, sha256: hash(bytes),
    model: '/models/falcon-heavy.glb', ...inputs,
    reference: 'https://www.youtube.com/watch?v=A0FZIwabctw&t=82s',
    provenance: 'Original project 3D render; public-reference visualization, compressed flight phases, approximate geometry and trajectories.',
  }
  await sharp(png).jpeg({ quality: 93 }).toFile(join(publicFolder, name + '.jpg'))
  await rename(temporary, output)
  await writeFile(join(publicFolder, name + '.json'), JSON.stringify(manifest, null, 2) + '\n')
  saved = true
  console.log('Saved', output, frames, 'frames', bytes.length, 'bytes')
}

const done = Promise.withResolvers()
async function handle(req, res, pass) {
  if (!req.url?.startsWith('/film/')) return pass()
  if (req.headers.host !== host + ':' + port) return res.writeHead(403).end()
  if (req.url === '/film/' && req.method === 'GET') {
    return res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'X-Frame-Options': 'DENY',
      'Cache-Control': 'no-store' }).end(html)
  }
  if (req.method !== 'POST' || req.headers.origin !== origin ||
      req.headers['content-type'] !== 'image/png') return res.writeHead(403).end()
  if (busy || req.url !== '/film/' + next || saved) return res.writeHead(409).end()
  busy = true
  try {
    const chunks = []
    let length = 0
    for await (const chunk of req) {
      length += chunk.length
      if (length > 12 * 1024 * 1024) throw Error('Oversize PNG')
      chunks.push(chunk)
    }
    const data = Buffer.concat(chunks)
    if (data.readUInt32BE(0) !== 0x89504e47 || data.readUInt32BE(16) !== width ||
        data.readUInt32BE(20) !== height) throw Error('Expected 1920 x 1080 PNG')
    if (!next) startEncoder()
    if (next < frames) {
      if (encoder.exitCode !== null) await completion
      if (!encoder.stdin.write(data)) await Promise.race([once(encoder.stdin, 'drain'), completion])
      if (next % 150 === 0) console.log('Rendered', next, '/', frames)
    } else {
      await finalize(data)
    }
    ++next
    res.writeHead(204).end()
    if (saved) done.resolve()
  } catch (error) {
    res.writeHead(500).end()
    done.reject(error)
  } finally {
    busy = false
  }
}

const vite = await createServer({
  server: { host, port, strictPort: true, open: false, cors: false, hmr: false, watch: null },
  plugins: [{ name: 'local-film', configureServer(server) { server.middlewares.use(handle) } }],
})
try {
  await vite.listen()
  console.log('Open in your existing Chrome session and press 开始渲染', origin + '/film/')
  await done.promise
} finally {
  await vite.close()
  if (encoder && encoder.exitCode === null) encoder.kill('SIGTERM')
  if (!saved && encoder) await rm(temporary, { force: true })
}
