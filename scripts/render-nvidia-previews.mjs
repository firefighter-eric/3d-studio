// Render studio-grade NVIDIA previews directly from the shipped GLB files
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
const manifest = JSON.parse(await readFile(new URL('../src/nvidia/manifest.json', import.meta.url), 'utf8'))
const requested = process.argv.slice(2)
for (const id of requested) if (!Object.hasOwn(manifest, id)) throw new Error(`Unknown NVIDIA product: ${id}`)
const ids = Object.keys(manifest).filter(id => !requested.length || requested.includes(id))
const outDir = fileURLToPath(new URL('../public/models/nvidia/', import.meta.url))
await mkdir(outDir, { recursive: true })

const angles = {
  'nvidia-rtx-5090': { azimuth: -23, elevation: 15, fill: 0.86, exposure: 1.24 },
  'nvidia-rtx-4090': { azimuth: -24, elevation: 15, fill: 0.86, exposure: 1.24 },
  'nvidia-rtx-3090': { azimuth: -21, elevation: 15, fill: 0.86, exposure: 1.24 },
  'nvidia-rtx-2080-ti': { azimuth: -17, elevation: 15, fill: 0.86, exposure: 1.24 },
  'nvidia-gtx-1080-ti': { azimuth: -22, elevation: 15, fill: 0.86, exposure: 1.24 },
  'nvidia-gb200-nvl72': { azimuth: 20, elevation: 10, fill: 0.84, exposure: 0.35 },
  'nvidia-gb300-nvl72': { azimuth: 20, elevation: 10, fill: 0.84, exposure: 0.35 },
  'nvidia-dgx-b300': { azimuth: 26, elevation: 18, fill: 0.78, exposure: 0.25 },
  'nvidia-b300-sxm': { azimuth: 28, elevation: 38, fill: 0.78, exposure: 0.30 },
  'nvidia-dgx-spark': { azimuth: 28, elevation: 22, fill: 0.78, exposure: 0.20 },
  'nvidia-dgx-station': { azimuth: 24, elevation: 12, fill: 0.82, exposure: 0.50 },
}

for (const id of ids) {
  const glb = join(outDir, `${id}.glb`)
  const tmpPng = join(tmpdir(), `3d-studio-${id}.png`)
  const cfg = angles[id] || { azimuth: 22, elevation: 15, fill: 0.82, exposure: 0.42 }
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
      '--samples', '48',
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
