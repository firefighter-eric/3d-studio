import { TESLA } from '../../src/tesla/products.ts'
import { readFile, mkdir, writeFile } from 'node:fs/promises'
import { resolve } from 'node:path'

const designs = { 'tesla-model-3': 'highland', 'tesla-model-x': 'palladium_x', 'tesla-model-s': 'palladium_s', 'tesla-model-y': 'juniper' }
const output = resolve('output/tesla')
await mkdir(output, { recursive: true })
for (const spec of TESLA) {
  const design = await readFile('scripts/tesla/' + designs[spec.id] + '.py', 'utf8')
  const guides = await readFile('scripts/tesla/guides.py', 'utf8')
  const target = JSON.stringify(resolve(output, spec.id + '-guides.blend'))
  await writeFile(resolve(output, spec.id + '-guides.py'),
    'spec = ' + JSON.stringify(spec) + '\ndestination = ' + target + '\nguide_suffix = "-guides"\n' + design.split('\ndef ')[0] + '\n' + guides)
}
