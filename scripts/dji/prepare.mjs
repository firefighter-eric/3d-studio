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
  mic: ['soundcase'], rs: ['cinema'], cinema: ['cinema'],
  foldable: ['flight'], guarded: ['flight'],
}
const parts = libraries[product.family] ?? []
const code = (await Promise.all(['workshop', ...parts, 'models/'+slug, 'master'].map(read))).join('\n')
for(const variant of product.variants) {
  const target = resolve('output/dji', slug+'-'+variant.key)
  const args = [product.name, product.source, variant.key, resolve('output/dji'), target]
  await writeFile(target+'.py', code+'\nbuild(*'+JSON.stringify(args)+')\n')
}
