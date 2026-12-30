import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { SPACECRAFT } from '../src/spacecraft/specs.ts'
import { pack } from './spacecraft/pack.ts'
import { archiveIntermediate } from './assets/archive.mjs'

const replay = process.argv.includes('--rebuild')
const requested = process.argv.slice(2).filter(id => id !== '--rebuild')
if (requested.some(id => !SPACECRAFT.some(spec => spec.id === id))) throw new Error('Unknown spacecraft ID')

await mkdir('public/models', { recursive: true })
const manifestPath = 'src/spacecraft/manifest.json'
const manifest: Record<string, unknown> = requested.length ? JSON.parse(await readFile(manifestPath, 'utf8')) : {}
const selected = SPACECRAFT.filter(spec => !requested.length || requested.includes(spec.id))
for (const spec of selected) manifest[spec.id] = await pack(spec, replay)
await writeFile(manifestPath, JSON.stringify(manifest, null, 2) + '\n')
for (const { id } of selected) await archiveIntermediate(`output/spacecraft/${id}/${id}.glb`)
