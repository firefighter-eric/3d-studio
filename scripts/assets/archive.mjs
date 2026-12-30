// Local authoring intermediates only. Public GLBs and editable sources are never targets.
import { createHash, randomUUID } from 'node:crypto'
import { createReadStream, createWriteStream } from 'node:fs'
import { link, lstat, readFile, readdir, realpath, rename, rm, unlink, utimes } from 'node:fs/promises'
import { dirname, relative, resolve, sep } from 'node:path'
import { pipeline } from 'node:stream/promises'
import { promisify } from 'node:util'
import { constants, createZstdCompress, createZstdDecompress, zstdDecompress } from 'node:zlib'

const decompress = promisify(zstdDecompress)
const archiveSuffix = /\.zst(?:\.([a-f0-9]{64})\.zst)?$/
const flightIntermediate = /^spacecraft\/flight16\/production\/(build|release)\/((booster|ground|ship|stack)\.mesh|(near|high|coast)\.rgba|air\.f32)$/
const options = { params: { [constants.ZSTD_c_compressionLevel]: 7, [constants.ZSTD_c_checksumFlag]: 1 } }
const sha = () => createHash('sha256')
const missing = error => {
  if (error.code !== 'ENOENT') throw error
}

function eligible(path) {
  const name = relative('output', path).split(sep).join('/')
  return !name.split('/').some(part => part.startsWith('.') || part === 'node_modules')
    && (name.endsWith('.glb') || flightIntermediate.test(name))
}

async function checkPath(path) {
  if (!eligible(path) || await realpath(dirname(path)) !== dirname(resolve(path))) {
    throw Error('Not a local intermediate: ' + path)
  }
}

async function regular(path) {
  const stat = await lstat(path, { bigint: true }).catch(missing)
  if (stat && (!stat.isFile() || stat.nlink !== 1n)) throw Error('Not a private regular file: ' + path)
  return stat
}

async function unchanged(path, before) {
  const after = await regular(path)
  if (!after || ['ino', 'dev', 'size', 'ctimeNs', 'mtimeNs'].some(key => before[key] !== after[key])) {
    throw Error('File changed during archiving: ' + path)
  }
}

// A fresh export takes precedence. Never fall back to an older copy on a read error.
export async function readIntermediate(path) {
  const bytes = await readFile(path).catch(missing)
  return bytes ?? decompress(await readFile(path + '.zst'))
}

async function inspect(archive) {
  const hash = sha()
  const decoder = createZstdDecompress()
  let bytes = 0
  decoder.on('data', chunk => { bytes += chunk.length })
  await pipeline(createReadStream(archive), decoder, hash)
  const sha256 = hash.digest('hex')
  const version = archive.match(archiveSuffix)?.[1]
  if (version && version !== sha256) throw Error('Archive version mismatch: ' + archive)
  return { bytes, sha256 }
}

// Keep the previous revision when re-exporting a different model at the same path.
async function install(temp, archive, sha256) {
  const prior = await regular(archive)
  if (!prior) return link(temp, archive)
  const previous = await inspect(archive)
  await unchanged(archive, prior)
  if (sha256 === previous.sha256) return
  const history = archive + '.' + previous.sha256 + '.zst'
  if (await regular(history)) {
    if ((await inspect(history)).sha256 !== previous.sha256) throw Error('Conflicting history: ' + history)
  } else {
    await link(archive, history)
  }
  await rename(temp, archive)
}

export async function archiveIntermediate(path) {
  await checkPath(path)
  const before = await regular(path)
  if (!before) return // Already archived, or optional input was not produced.
  const temp = path + '.' + randomUUID() + '.tmp'
  const archive = path + '.zst'
  try {
    const hash = sha()
    const source = createReadStream(path)
    source.on('data', chunk => hash.update(chunk))
    await pipeline(source, createZstdCompress(options),
      createWriteStream(temp, { flags: 'wx', mode: Number(before.mode) & 0o777, flush: true }))
    const packed = await regular(temp)
    if (packed.size >= before.size) return
    const restored = await inspect(temp)
    if (restored.bytes !== Number(before.size) || restored.sha256 !== hash.digest('hex')) {
      throw Error('Archive round trip failed: ' + path)
    }
    await unchanged(path, before)
    await utimes(temp, before.atime, before.mtime)
    await install(temp, archive, restored.sha256)
    await unchanged(path, before)
    await unlink(path)
    return { path, ...restored, compressed: Number((await lstat(archive)).size) }
  } finally {
    await rm(temp, { force: true })
  }
}

export async function restoreIntermediate(input) {
  const path = input.replace(archiveSuffix, '')
  await checkPath(path)
  const archive = path === input ? path + '.zst' : input
  const before = await regular(archive)
  if (!before || await regular(path)) throw Error('Missing archive or destination exists: ' + path)
  const temp = path + '.' + randomUUID() + '.tmp'
  try {
    const decoder = createZstdDecompress()
    const hash = sha()
    decoder.on('data', chunk => hash.update(chunk))
    await pipeline(createReadStream(archive), decoder,
      createWriteStream(temp, { flags: 'wx', mode: Number(before.mode) & 0o777, flush: true }))
    const version = archive.match(archiveSuffix)?.[1]
    if (version && version !== hash.digest('hex')) throw Error('Archive version mismatch: ' + archive)
    await unchanged(archive, before)
    await utimes(temp, before.atime, before.mtime)
    await link(temp, path) // No overwrite, even if another tool just created the file.
  } finally {
    await rm(temp, { force: true })
  }
}

async function* walk(dir, verify) {
  if (dir === 'output' && !await lstat(dir).catch(missing)) return
  if (await realpath(dir) !== resolve(dir)) throw Error('Refusing symlink: ' + dir)
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    if (entry.name.startsWith('.') || entry.name === 'node_modules') continue
    const path = dir + '/' + entry.name
    if (entry.isDirectory()) yield* walk(path, verify)
    if (entry.isFile() && (verify ? archiveSuffix.test(path) && eligible(path.replace(archiveSuffix, '')) : eligible(path))) {
      yield path
    }
  }
}

if (import.meta.main) {
  const args = process.argv.slice(2)
  if (args[0] === '--restore' && args.length > 1) {
    for (const file of args.slice(1)) await restoreIntermediate(file)
  } else {
    const mode = args[0]
    if (args.length > 1 || !['--verify', '--apply', '--dry-run', undefined].includes(mode)) {
      throw Error('Choose --dry-run, --apply, --verify or --restore output/path.glb [...]')
    }
    let count = 0, bytes = 0, compressed = 0
    for await (const path of walk('output', mode === '--verify')) {
      const info = await regular(path)
      const record = mode === '--apply' ? await archiveIntermediate(path)
        : mode === '--verify' ? { path, ...await inspect(path), compressed: Number(info.size) }
        : { path, bytes: Number(info.size) }
      if (!record) continue
      console.log(JSON.stringify(record))
      count++
      bytes += record.bytes
      compressed += record.compressed ?? 0
    }
    console.error({ mode: mode ?? '--dry-run', count, bytes, compressed })
  }
}
