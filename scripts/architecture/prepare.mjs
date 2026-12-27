import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { resolve } from 'node:path'
import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'

const [, , id, action] = process.argv
if (!/^[a-z0-9-]+$/.test(id ?? '')) throw Error('Missing model id')
const out = resolve('output/architecture', id)
await mkdir(out, { recursive: true })
const base = resolve(out, id)
const sources = ['../spacecraft/workshop', ...(id === 'scale-figure' ? [] : ['architecture']), id, 'build']
const programs = await Promise.all(sources.map(s => readFile('scripts/architecture/' + s + '.py', 'utf8')))
const py = ['MODEL=' + JSON.stringify(id), 'TARGET=' + JSON.stringify(base), ...programs].join('\n')
await writeFile(base + '.py', py)
if (action === 'archive') {
  const app = '/Applications/Blender.app/Contents/MacOS/Blender'
  execFileSync(process.env.BLENDER_PATH || (existsSync(app) ? app : 'blender'),
    ['-b', '--factory-startup', '--python-exit-code', '1', '-P', base + '.py'], { stdio: 'inherit' })
}
