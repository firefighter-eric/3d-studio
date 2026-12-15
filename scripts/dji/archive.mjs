import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { readFile } from 'node:fs/promises'
import { resolve } from 'node:path'

// Replay the MCP recipe in an isolated background process to save an editable
// local copy. The GLB used for delivery comes from the MCP session itself.
const mac = '/Applications/Blender.app/Contents/MacOS/Blender'
const app = process.env.BLENDER_PATH || (existsSync(mac) ? mac : 'blender')
const catalog = JSON.parse(await readFile('src/dji/products.json', 'utf8'))
const product = catalog.find(p => p.slug === process.argv[2] && p.quality === 'reconstructed')
if (!product) throw new Error('Expected one reconstructed product')
for (const variant of product.variants) {
  const recipe = resolve('output/dji', product.slug+'-'+variant.key+'.py')
  execFileSync(app, ['-b', '--factory-startup', '--python-exit-code', '1', '-P', recipe], {stdio:'inherit'})
}
