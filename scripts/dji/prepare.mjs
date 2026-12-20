// Compose the actual scene code as plain Python for Blender MCP safe mode.
// No access to external Python modules or user files is required in Blender.
import { readFile, writeFile } from 'node:fs/promises'
import { resolve } from 'node:path'
import './maps.mjs'

const catalog = JSON.parse(await readFile('src/dji/products.json', 'utf8'))
const slug = process.argv[2]
const product = catalog.find(p => p.slug === slug && p.quality === 'reconstructed')
if (!product) throw new Error('Expected a reconstructed DJI slug')
const read = name => readFile('scripts/dji/'+name+'.py','utf8')
const libraries = {
  pocket: ['pocket'], mic: ['soundcase'], rs: ['cinema'], cinema: ['cinema'],
  foldable: ['flight'], guarded: ['flight', 'mechanisms'], goggles: ['flight', 'mechanisms'], vacuum: ['flight', 'mechanisms'],
}
if (slug === 'osmo-360') await import('./panorama-maps.mjs')
if (product.family === 'pocket') {
  const { optics, playback } = await import('./pocket-maps.mjs')
  const single = slug === 'osmo-pocket-4'
  for (const portrait of [true, false]) await playback('output/dji/', portrait, single)
  for (const tele of single ? [false] : [true, false]) await optics('output/dji/', tele, single)
}
const parts = libraries[product.family] ?? []
const code = (await Promise.all(['workshop', ...parts, 'models/'+slug, 'master'].map(read))).join('\n')
for(const variant of product.variants) {
  const target = resolve('output/dji', slug+'-'+variant.key)
  const args = [product.name, product.source, variant.key, resolve('output/dji'), target]
  await writeFile(target+'.py', code+'\nbuild(*'+JSON.stringify(args)+')\n')
}
