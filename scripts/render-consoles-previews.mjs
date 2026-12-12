// Render studio-grade product previews directly from the shipped GLB files
// using local Blender Cycles (Metal GPU / CPU fallback) and sharp.
import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { mkdir, readFile, rm } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import sharp from 'sharp'

const blender = process.env.BLENDER_PATH
  || (existsSync('/Applications/Blender.app/Contents/MacOS/Blender') ? '/Applications/Blender.app/Contents/MacOS/Blender' : 'blender')

const renderer = fileURLToPath(new URL('./render-glb-preview.py', import.meta.url))
const manifest = JSON.parse(await readFile(new URL('../src/consoles/manifest.json', import.meta.url), 'utf8'))
const outDir = fileURLToPath(new URL('../public/models/consoles/', import.meta.url))
await mkdir(outDir, { recursive: true })

const angles = {
  'microsoft-xbox-series-x': { azimuth: -28, elevation: 34, fill: 0.83, exposure: 1.55 },
  'microsoft-xbox-series-s': { azimuth: -38, elevation: 14, fill: 0.78, exposure: 0.32 },
  'sony-ps5-slim': { azimuth: 30, elevation: 10, fill: 0.86, exposure: 0.95 },
  'sony-ps5-pro': { azimuth: -34, elevation: 9, fill: 0.86, exposure: 1.0 },
}

const only = process.argv[2]
if (only && !Object.hasOwn(manifest, only)) throw new Error(`Unknown console: ${only}`)
for (const id of Object.keys(manifest)) {
  if (only && id !== only) continue
  const glb = join(outDir, `${id}.glb`)
  const tmpPng = join(tmpdir(), `3d-studio-${id}.png`)
  const cfg = angles[id] || { azimuth: 30, elevation: 16, fill: 0.78, exposure: 0.15 }
  try {
    execFileSync(blender, [
      '--background', '--factory-startup', '--python', renderer, '--',
      '--input', glb,
      '--output', tmpPng,
      '--width', '1350',
      '--height', '900',
      '--azimuth', String(cfg.azimuth),
      '--elevation', String(cfg.elevation),
      '--fill', String(cfg.fill),
      '--exposure', String(cfg.exposure),
      '--samples', '64',
    ], { stdio: 'inherit' })
    await sharp(tmpPng)
      .resize(900, 600, { kernel: 'lanczos3' })
      .webp({ quality: 95, alphaQuality: 100 })
      .toFile(join(outDir, `${id}.webp`))
    console.log(`${id}: rendered 900 × 600 Cycles studio preview`)
  } finally {
    await rm(tmpPng, { force: true })
  }
}
