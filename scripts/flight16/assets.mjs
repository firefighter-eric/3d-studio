// Rebuild WebGL meshes from the actual GLBs. Only --textures needs Blender and Metal.
import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { closeSync, mkdirSync, mkdtempSync, openSync, readFileSync, renameSync, rmSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import sharp from 'sharp'
import { cast } from '../../src/animation/flight16/credits.ts'
import { groups } from '../../src/animation/flight16/motion.ts'
import { readMesh, sheets } from '../../src/animation/flight16/mesh.ts'

const src = 'scripts/flight16'
const out = 'public/animations/flight16'
const models = cast.map(([id]) => 'public/models/' + id + '.glb')
const shaders = ['common', 'material', 'exhaust', 'air'].map(name => 'src/animation/flight16/' + name + '.glsl')
const inputs = [
  ...models, ...shaders,
  ...['motion.ts', 'tracks.json'].map(file => 'src/animation/flight16/' + file),
  ...['geometry.mjs', 'finishes.mjs', 'timing.mjs', 'plumes.mjs', 'foreground.py', 'render.mm', 'assets.metal',
    'lod.mjs', 'atmosphere.mjs', 'assets.mjs'].map(file => join(src, file)),
]
const meshes = groups.map(name => name + '.bin')
const textures = ['cirrus.webp', 'shore.webp', 'poster.webp', ...Array.from({ length: sheets }, (_, i) => 'cloud-' + i + '.webp')]
const hash = path => createHash('sha256').update(readFileSync(path)).digest('hex')
const run = (cmd, args, opts = {}) => execFileSync(cmd, args, { stdio: 'inherit', ...opts })
const task = (name, ...args) => run(process.execPath, ['--import', 'tsx', join(src, name), ...args])

async function bakeTextures(dir) {
  const binary = join(dir, 'render'), metal = join(dir, 'textures.metal')
  const shared = shaders.map(path => readFileSync(path, 'utf8')).join('\n')
  writeFileSync(metal, readFileSync(join(src, 'assets.metal'), 'utf8').replace('// __SHARED__', shared))
  run('xcrun', ['--sdk', 'macosx', 'clang++', '-Wall', '-std=c++20', '-O3', '-fobjc-arc',
    '-framework', 'Foundation', '-framework', 'Metal', join(src, 'render.mm'), '-o', binary])
  task('timing.mjs', dir)
  task('plumes.mjs', dir)
  const bank = join(dir, 'bank.png')
  run(process.env.BLENDER || '/Applications/Blender.app/Contents/MacOS/Blender',
    ['-b', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1', '-P',
      join(src, 'foreground.py'), '--', bank])
  writeFileSync(join(dir, 'coast.rgba'), await sharp(bank).ensureAlpha().raw().toBuffer())
  for (const file of ['high', 'near']) {
    const fd = openSync(join(dir, file + '.rgba'), 'wx')
    try { run(binary, [file, dir, metal], { stdio: ['ignore', fd, 'inherit'] }) }
    finally { closeSync(fd) }
  }
  task('atmosphere.mjs', dir, dir)
  const raw = { width: 1080, height: 1920, channels: 4 }
  const pixels = execFileSync(binary, ['poster', dir, metal], { maxBuffer: raw.width * raw.height * 4 + 1 })
  if (pixels.length !== raw.width * raw.height * 4) throw Error('Incomplete cover image')
  await sharp(pixels, { raw }).removeAlpha().webp({ quality: 93, effort: 6 }).toFile(join(dir, 'poster.webp'))
}

if (process.argv.slice(2).some(flag => flag !== '--textures')) throw Error('Expected optional --textures')
const bake = process.argv.includes('--textures')
if (bake && process.platform !== 'darwin') throw Error('Texture baking requires macOS with Metal')
const manifestFile = join(out, 'manifest.json')
mkdirSync(out, { recursive: true })
mkdirSync('output', { recursive: true })
const dir = mkdtempSync('output/.flight16-')
try {
  const { placements } = JSON.parse(readFileSync('src/spacecraft/flight16-layout.json', 'utf8'))
  const manifest = {
    placements: Object.fromEntries(Object.entries(placements).filter(([id]) => models.includes('public/models/' + id + '.glb'))),
    inputs: Object.fromEntries(inputs.map(path => [path, hash(path)])),
    assets: {},
  }
  if (!bake) {
    // Geometry-only updates must not silently accept missing or modified textures.
    const prior = JSON.parse(readFileSync(manifestFile, 'utf8'))
    for (const file of textures) {
      if (hash(join(out, file)) !== prior.assets[file]) throw Error(file + ' changed. Rebuild with --textures')
    }
  }
  task('geometry.mjs', dir)
  task('lod.mjs', dir, dir)
  for (const file of meshes) readMesh(Uint8Array.from(readFileSync(join(dir, file))).buffer)
  if (bake) await bakeTextures(dir)
  const generated = new Set(bake ? [...meshes, ...textures] : meshes)
  for (const file of [...meshes, ...textures]) manifest.assets[file] = hash(join(generated.has(file) ? dir : out, file))
  for (const path of inputs) if (hash(path) !== manifest.inputs[path]) throw Error(path + ' changed during build')
  writeFileSync(join(dir, 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n')
  for (const file of [...generated, 'manifest.json']) renameSync(join(dir, file), join(out, file))
} finally {
  rmSync(dir, { recursive: true, force: true })
}
