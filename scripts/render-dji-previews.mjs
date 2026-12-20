// Render studio-grade DJI previews directly from the shipped GLB files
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
const products = JSON.parse(await readFile(new URL('../src/dji/products.json', import.meta.url), 'utf8'))
const requested = process.argv.slice(2)
const selected = requested.length
  ? products.filter(p => requested.includes(p.id) || requested.includes(p.slug))
  : products
if (requested.length && !selected.length) throw new Error(`Unknown DJI product(s): ${requested.join(', ')}`)

const modelDir = fileURLToPath(new URL('../public/models/dji/', import.meta.url))
const outDir = fileURLToPath(new URL('../public/models/dji/thumbnails/', import.meta.url))
await mkdir(outDir, { recursive: true })

const angles = {
  'osmo-pocket-4p': { azimuth: 28, elevation: 14, fill: 0.84, exposure: 0.40 },
  'osmo-pocket-4': { azimuth: 24, elevation: 10, fill: 0.84, exposure: 0.44 },
  'osmo-action-6': { azimuth: 26, elevation: 16, fill: 0.80, exposure: 0.42 },
  'osmo-360': { azimuth: 31, elevation: -9, fill: 0.82, exposure: 0.35 },
  '360-2': { azimuth: 26, elevation: 15, fill: 0.82, exposure: 0.42 },
  'nano': { azimuth: 24, elevation: 15, fill: 0.80, exposure: 0.42 },
  'mic-3': { azimuth: 28, elevation: 24, fill: 0.80, exposure: 0.35 },
  'mic-mini-2s': { azimuth: 28, elevation: 24, fill: 0.80, exposure: 0.35 },
  'mavic-4-pro': { azimuth: 32, elevation: 22, fill: 0.82, exposure: 0.25 },
  'air-3s': { azimuth: 32, elevation: 24, fill: 0.82, exposure: 0.25 },
  'mini-5-pro': { azimuth: 32, elevation: 24, fill: 0.82, exposure: 0.25 },
  'lito-x1': { azimuth: 32, elevation: 24, fill: 0.82, exposure: 0.25 },
  'flip': { azimuth: 32, elevation: 28, fill: 0.82, exposure: 0.25 },
  'neo': { azimuth: 26, elevation: 29, fill: 0.84, exposure: 0.12 },
  'goggles-3': { azimuth: 34, elevation: 18, fill: 0.85, exposure: 0.4 },
  'romo-p': { azimuth: 24, elevation: 18, fill: 0.91, exposure: 0.05 },
  'neo-2': { azimuth: 32, elevation: 28, fill: 0.82, exposure: 0.25 },
  'avata-360': { azimuth: 32, elevation: 26, fill: 0.82, exposure: 0.35 },
  'ronin-4d': { azimuth: 34, elevation: 16, fill: 0.82, exposure: 0.40 },
  'rs-5': { azimuth: 30, elevation: 14, fill: 0.84, exposure: 0.40 },
  'osmo-mobile-8p': { azimuth: 28, elevation: 14, fill: 0.84, exposure: 0.38 },
}

for (const product of selected) {
  const glb = join(modelDir, `${product.slug}-default.glb`)
  const tmpPng = join(tmpdir(), `3d-studio-dji-${product.slug}.png`)
  const cfg = angles[product.slug] || { azimuth: 28, elevation: 18, fill: 0.82, exposure: 0.35 }
  try {
    execFileSync(blender, [
      '--background', '--factory-startup', '--python', renderer, '--',
      '--input', glb,
      '--output', tmpPng,
      '--width', '1200',
      '--height', '900',
      '--azimuth', String(cfg.azimuth),
      '--elevation', String(cfg.elevation),
      '--fill', String(cfg.fill),
      '--exposure', String(cfg.exposure),
      '--samples', '48',
    ], { stdio: 'inherit' })
    await sharp(tmpPng)
      .resize(600, 450, { kernel: 'lanczos3' })
      .webp({ quality: 95, alphaQuality: 100 })
      .toFile(join(outDir, `${product.slug}.webp`))
    console.log(`${product.name}: rendered 600 × 450 Cycles studio preview`)
  } finally {
    await rm(tmpPng, { force: true })
  }
}
