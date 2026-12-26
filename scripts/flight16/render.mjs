// From the project root, on a Mac with Metal, Xcode CLI tools, Blender and ffmpeg.
// Only derived geometry, atmosphere, poster and provenance go into public/.
import { execFileSync, spawn } from 'node:child_process'
import { createHash } from 'node:crypto'
import { closeSync, mkdirSync, openSync, readFileSync, renameSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { pipeline } from 'node:stream/promises'
import sharp from 'sharp'

const preview = process.argv.includes('--preview')
const web = process.argv.includes('--web')
const dir = 'output/spacecraft/flight16/production/release'
const src = 'scripts/flight16'
const out = 'public/videos/flight16'
const movie = 'output/videos/flight16-double-catch' + (preview ? '-preview' : '') + '.mp4'
const width = preview ? 720 : 1080
const height = width * 16 / 9
const staging = join(dir, 'render-' + width + '.mp4')
const ff = ['-nostdin', '-loglevel', 'error', '-y']
const run = (cmd, args, opts = {}) => execFileSync(cmd, args, { stdio: 'inherit', ...opts })
const task = name => run(process.execPath, ['--import', 'tsx', join(src, name), dir])
const hash = name => createHash('sha256').update(readFileSync(name)).digest('hex')

if (process.platform !== 'darwin') throw Error('Offline export requires macOS and Metal. Web playback is portable.')
for (const d of [dir, out, 'output/videos']) mkdirSync(d, { recursive: true })
const binary = join(dir, 'render')
const shaders = ['common','material','exhaust','air'].map(name => 'src/animation/flight16/' + name + '.glsl')
const metal = join(dir, 'offline.metal')
const shared = shaders.map(path => readFileSync(path, 'utf8')).join('\n')
writeFileSync(metal, readFileSync(join(src, 'film.metal'), 'utf8').replace('// __SHARED__', shared))
run('xcrun', ['--sdk', 'macosx', 'clang++', '-Wall', '-std=c++20', '-O3', '-fobjc-arc',
  '-framework', 'Foundation', '-framework', 'Metal', join(src, 'render.mm'), '-o', binary])
for (const taskName of ['geometry.mjs', 'timing.mjs', 'plumes.mjs']) task(taskName)
run(process.env.BLENDER || '/Applications/Blender.app/Contents/MacOS/Blender',
  ['-b', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1', '-P',
    join(src, 'foreground.py'), '--', join(dir, 'bank.png')])
run('ffmpeg', [...ff, '-i', join(dir, 'bank.png'), '-f', 'rawvideo', '-pix_fmt', 'rgba', join(dir, 'coast.rgba')])

if (web) {
  task('lod.mjs')
  for (const [file, range] of [['high', [720, -1, 1, 1]], ['near', [360, 0, 180, 5]]]) {
    const fd = openSync(join(dir, file + '.rgba'), 'w')
    try { run(binary, [...range.map(String), dir, metal, 'clouds'], { stdio: ['ignore', fd, 'inherit'] }) }
    finally { closeSync(fd) }
  }
  task('atmosphere.mjs')
}

// Stream 900 RGBA frames with backpressure. Require both process exits and a
// full decode before replacing a potentially good export from a previous run.
function success(child) {
  return new Promise((resolve, reject) => {
    child.once('error', reject)
    child.once('close', (code, signal) => {
      if (code === 0) resolve()
      else reject(Error(child.spawnfile + ' exited ' + (signal || code)))
    })
  })
}
const render = spawn(binary, [String(width), '0', '900', '1', dir, metal], { stdio: ['ignore','pipe','inherit'] })
const encode = spawn('ffmpeg', [...ff, '-f', 'rawvideo', '-pixel_format', 'rgba', '-video_size',
  width + 'x' + height, '-framerate', '30', '-i', 'pipe:0', '-f', 'f32le', '-ar', '48000', '-ac', '1',
  '-i', join(dir, 'air.f32'), '-af', 'pan=stereo|c0=c0|c1=c0', '-c:a', 'aac', '-b:a', '192k',
  '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-vf',
  'scale=in_range=full:out_range=limited:out_color_matrix=bt709,format=yuv420p',
  '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
  '-crf', preview ? '19' : '16', '-preset', preview ? 'fast' : 'slow',
  '-g', '60', '-movflags', '+faststart', staging], { stdio: ['pipe','ignore','inherit'] })
try {
  await Promise.all([success(render), success(encode), pipeline(render.stdout, encode.stdin)])
} catch (err) {
  render.kill()
  encode.kill()
  throw err
}
const probe = JSON.parse(execFileSync('ffprobe', ['-v', 'error', '-of', 'json', '-show_streams', staging]))
const [v, a] = probe.streams
if (v.width !== width || v.height !== height || v.nb_frames !== '900' || v.r_frame_rate !== '30/1' ||
    v.codec_name !== 'h264' || a.codec_name !== 'aac' || +a.sample_rate !== 48000 ||
    +v.duration !== 30 || Math.abs(+a.duration - 30) > .001) throw Error('Film validation failed')
run('ffmpeg', [...ff, '-xerror', '-i', staging, '-f', 'null', '-'])
renameSync(staging, movie)
console.log('Export verified', movie)
if (!preview) {
  const frame = execFileSync('ffmpeg', [...ff, '-ss', '12.233333', '-i', movie,
    '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], { maxBuffer: width * height * 3 + 1 })
  await sharp(frame, { raw: { width, height, channels: 3 } })
    .webp({ quality: 93, effort: 6 }).toFile(join(out, 'poster.webp'))
  const inputs = [
    ...shaders,
    ...['super-heavy-b23','starship-s43','starbase-tower-2','starbase-ship-qd','starbase-chopsticks',
      'starbase-viewpoint'].map(id => 'public/models/' + id + '.glb'),
    ...['motion.ts','sound.ts','tracks.json'].map(file => 'src/animation/flight16/' + file),
    ...['geometry.mjs','timing.mjs','plumes.mjs','foreground.py','render.mm','film.metal',
      'lod.mjs','atmosphere.mjs','render.mjs'].map(file => join(src, file)),
  ]
  const { placements } = JSON.parse(readFileSync('src/spacecraft/flight16-layout.json', 'utf8'))
  const assets = ['cirrus.webp','shore.webp','poster.webp','ground.bin','booster.bin','stack.bin','ship.bin',
    ...Array.from({ length: 9 }, (_,i) => 'cloud-' + i + '.webp')]
  const manifest = {
    distribution: 'local-only', file: movie, width, height, frames: +v.nb_frames, fps: 30, duration: +v.duration,
    audio: { codec: a.codec_name, rate: +a.sample_rate, channels: a.channels, type: 'synthesized' },
    bytes: readFileSync(movie).length, sha256: hash(movie),
    placements: Object.fromEntries(Object.entries(placements).filter(([id]) => inputs.includes('public/models/' + id + '.glb'))),
    inputs: Object.fromEntries(inputs.map(file => [file, hash(file)])),
    assets: Object.fromEntries(assets.map(file => [file, hash(join(out, file))])),
  }
  writeFileSync(join(out, 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n')
}
