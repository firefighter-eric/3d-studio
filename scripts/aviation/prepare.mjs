import { randomUUID } from 'node:crypto'
import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { resolve } from 'node:path'
import { assemblies } from '../architecture/assemblies.mjs'
import { writeSurfaceMaps } from './surface-maps.mjs'

const [, , id, action = 'prepare'] = process.argv
if (!/^[a-z0-9-]+$/.test(id ?? '') || !['prepare', 'archive'].includes(action)) {
  throw Error('Use node scripts/aviation/prepare.mjs <aircraft> [archive]')
}
const out = resolve('output/aviation', id)
await mkdir(out, { recursive: true })
const base = resolve(out, id)
const source = name => readFile('scripts/aviation/' + name + '.py', 'utf8')
const model = await source(id)
const life = await source('build')
const preamble = [
  'MODEL=' + JSON.stringify(id), 'TARGET=' + JSON.stringify(base),
  'import bpy, math, mathutils', 'workshop = {}', 'materials = {}', '',
].join('\n')
// Common functions are included on demand so that each MCP edit can be
// checked and run separately. The archive uses every section in order.
const shared = model.includes('# Airliner tools\n') ? await source('airliner') : ''
let body = model.replace('# Airliner tools\n', () => shared)
if (body.includes('# Surface tools\n')) {
  const finishes = await source('finishes')
  body = body.replace('# Surface tools\n', () => finishes)
  await writeSurfaceMaps(base)
}
const group = assemblies(body, life, randomUUID())
const archive = group?.archive ?? life.replace('build(root)', () => body)
await writeFile(base + '.py', preamble + archive)
if (action === 'prepare') {
  for (const [i, code] of (group?.scripts ?? [archive]).entries()) {
    const file = base + '.part' + (i+1) + '.py'
    await writeFile(file, preamble + code)
    console.log('MCP', file)
  }
} else {
  const mac = '/Applications/Blender.app/Contents/MacOS/Blender'
  execFileSync(process.env.BLENDER_PATH || (existsSync(mac) ? mac : 'blender'),
    ['-b', '--factory-startup', '--python-exit-code', '1', '-P', base + '.py'], { stdio: 'inherit' })
}
