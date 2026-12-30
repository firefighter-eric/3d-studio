// Offline volume lighting only. No spacecraft, pad or ground is stored in
// the nine texture sheets. Weather is blended independently of playback mode.
import { mkdirSync } from 'node:fs'
import { readIntermediate } from '../assets/archive.mjs'
import { resolve } from 'node:path'
import sharp from 'sharp'

const cache = resolve(process.argv[2] ?? 'output/spacecraft/flight16/production/build')
const dst = resolve(process.argv[3] ?? 'public/animations/flight16')
mkdirSync(dst, { recursive: true })
const near = await readIntermediate(resolve(cache, 'near.rgba'))
const w = 360, h = 640, cut = 144
const step = w * h * 4
if (near.length !== step * 180) throw Error('Expected 180 cloud samples')
for (let i = 0; i < 9; i++) {
  const sheet = Buffer.alloc(w * 5 * (h - cut) * 4 * 4)
  for (let f = 0; f < 20; f++) {
    const left = (f % 5) * w, top = Math.floor(f / 5) * (h - cut)
    for (let j = 0; j < h - cut; j++) {
      const from = (i * 20 + f) * step + (j + cut) * w * 4
      near.copy(sheet, ((top+j)*5*w+left)*4, from, from + w * 4)
    }
  }
  const detail = await sharp(sheet, { raw: { width: w*5, height: (h-cut)*4, channels: 4 } })
    .webp({ quality: 83, alphaQuality: 76, effort: 5 })
    .toFile(resolve(dst,'cloud-' + i + '.webp'))
  console.log('cloud',i,detail.size)
}
await sharp(await readIntermediate(resolve(cache,'high.rgba')), {raw: {width:720,height:1280,channels:4}})
  .extract({ left:528, top:0, width:192, height:512 }).webp({quality:92,alphaQuality:97,effort:5})
  .toFile(resolve(dst,'cirrus.webp'))
await sharp(resolve(cache,'bank.png')).resize({width:1620}).webp({quality:95,alphaQuality:94,effort:5})
  .toFile(resolve(dst,'shore.webp'))
