import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { SPACECRAFT } from '../src/spacecraft/specs.ts'
import { pack } from './spacecraft/pack.ts'

const replay = process.argv.includes('--rebuild')
const requested = process.argv.slice(2).filter(id => id !== '--rebuild')
if (requested.some(id => !SPACECRAFT.some(spec => spec.id === id))) throw new Error('Unknown spacecraft ID')

await mkdir('public/models', { recursive: true })
const manifestPath = 'src/spacecraft/manifest.json'
const manifest: Record<string, unknown> = requested.length ? JSON.parse(await readFile(manifestPath, 'utf8')) : {}
for (const spec of SPACECRAFT) {
  if (!requested.length || requested.includes(spec.id)) manifest[spec.id] = await pack(spec, replay)
}
await writeFile(manifestPath, JSON.stringify(manifest, null, 2) + '\n')
