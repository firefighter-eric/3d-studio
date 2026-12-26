import test from 'node:test'
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFile, readdir } from 'node:fs/promises'
import sharp from 'sharp'
import { readRoute } from '../../data/navigation'
import layout from '../../spacecraft/flight16-layout.json'
import { cast } from './credits'
import { fieldsAt, readMesh, sheets } from './mesh'
import { cycle, duration, fps, frames, groups, maxExposures, origin, pose, stride } from './motion'
import { clampFrame, timecode } from './playback'
import { sampleRate, synthesize } from './sound'
import tracks from './tracks.json'
import manifest from '../../../public/videos/flight16/manifest.json'

const root = new URL('../../../', import.meta.url)
const folder = new URL('public/videos/flight16/',root)
const digest = (data: Buffer) => createHash('sha256').update(data).digest('hex')

test('the calibrated gate coordinates are reconstructed at every exposure knot', () => {
  assert.equal(fps, 30)
  assert.equal(cycle / fps, 3)
  assert.equal(frames / cycle, 10)
  assert.equal(duration, 30)
  for (const name of ['stack','ship','booster'] as const) {
    for (const [u, x, y, height, tilt, tail, diameter] of tracks[name]) {
      const rows = pose(origin + (u % 1) * cycle, name)
      const row = rows.find(row => Math.abs(row[9]-u)<1e-7 && row[8] === groups.indexOf(name))
      assert.ok(row, name + ' exposure ' + u)
      const projected = [row[0], row[1], row[2] * row[4] * Math.cos(row[5]), row[3]*180/Math.PI, row[10], row[11]]
      const reference = [x, y, height, tilt, tail, diameter]
      projected.forEach((value,i) => assert.ok(Math.abs(value-reference[i])<1e-6))
    }
  }
})

test('all 900 frames reconstruct the same geometry after a loop, including isolated stages', () => {
  assert.equal(clampFrame(-1), 0)
  assert.equal(clampFrame(900), 899)
  assert.equal(timecode(899), '00:29:29')
  for (let f = 0; f < frames; f++) {
    const all = pose(f)
    assert.deepEqual(all,pose(f+cycle))
    assert.equal(all[0][8], 0)
    assert.ok(all.length < maxExposures)
    for (const row of all) {
      assert.equal(row.length,stride)
      assert.ok(row.every(Number.isFinite))
      assert.ok(row[7]>=0 && row[7]<=1 && row[2]>0)
    }
    for (const part of ['booster','ship','stack'] as const) {
      assert.deepEqual(pose(f,part),all.filter(row => !row[8] || row[8]===groups.indexOf(part)))
    }
    const { a,b,prefetch } = fieldsAt(f)
    assert.ok([a,b,prefetch].every(i => i>=0 && i<sheets))
    assert.ok(a===b || prefetch===b)
  }
  assert.deepEqual(fieldsAt(99), {a:0,b:1,prefetch:1})
  assert.deepEqual(fieldsAt(899), {a:8,b:8,prefetch:0})
})

test('the tower stays put as the ship pitches through upright and both stages converge', () => {
  const cues = pose(origin)
  const ship = cues.filter(row => row[8]===2)
  const booster = cues.filter(row => row[8]===3)
  assert.equal(ship[4][10],0)
  assert.ok(ship[7][3]>1.5 && ship[9][3]<-.4 && Math.abs(ship[12][3])<.02)
  assert.ok(booster[1][0] > booster[4][0] && booster[4][0]>booster[9][0])
  assert.ok(Math.abs(booster[9][0]-ship[12][0])<1)
  assert.deepEqual(pose(877)[0],cues[0])
})

test('web meshes, all six editable sources, shared shaders and the poster have recorded provenance', async () => {
  assert.equal(readRoute('#animations/starship-flight-16').detail, 'starship-flight-16')
  assert.equal(cast.length,6)
  const inputs: Record<string,string> = manifest.inputs
  for (const [id] of cast) {
    assert.ok(inputs['public/models/'+id+'.glb'])
    if (id in manifest.placements) {
      const key = id as keyof typeof manifest.placements
      assert.deepEqual(manifest.placements[key],layout.placements[key])
    }
  }
  for (const [name,hash] of Object.entries(inputs)) {
    assert.equal(digest(await readFile(new URL(name,root))),hash,name+' has changed, rerender with --web')
  }
  const names = Object.keys(manifest.assets)
  assert.deepEqual((await readdir(folder)).sort(),['manifest.json',...names].sort())
  assert.equal(names.length, groups.length + sheets + 3)
  let size = 0
  for (const [name,hash] of Object.entries(manifest.assets)) {
    const data = await readFile(new URL(name,folder))
    size += data.length
    assert.equal(digest(data),hash,name)
    if (name.endsWith('.bin')) {
      const bytes = Uint8Array.from(data).buffer
      const mesh = readMesh(bytes)
      assert.ok(mesh.indices.length > 12000)
      for (let k = 0; k < mesh.data.length; k+=32)
        assert.ok(new Float32Array(bytes,k+8,6).every(Number.isFinite))
    } else {
      const info = await sharp(data).metadata()
      const dimensions = name === 'poster.webp' ? [1080,1920] : name === 'cirrus.webp' ? [192,512]
        : name === 'shore.webp' ? [1620,240] : [1800,1984]
      assert.equal(info.format,'webp')
      assert.deepEqual([info.width,info.height],dimensions,name)
      if (name!=='poster.webp') assert.equal(info.hasAlpha,true)
    }
  }
  assert.ok(size < 5 * 1024 * 1024)
})

test('distance mesh validation rejects truncated or out-of-bounds indices', () => {
  const bytes = new ArrayBuffer(8+32+6)
  const v = new DataView(bytes)
  v.setUint32(0,1,true)
  v.setUint32(4,3,true)
  assert.throws(() => readMesh(bytes.slice(0,-1)),/Invalid/)
  v.setUint16(40,1,true)
  assert.throws(() => readMesh(bytes),/Index outside/)
})

test('synthesized audio fills one loop and has headroom', () => {
  const pcm = synthesize()
  assert.equal(pcm.length,duration*sampleRate)
  let peak = 0, power = 0
  for (const v of pcm) {
    peak = Math.max(peak,Math.abs(v))
    power += v*v
  }
  assert.ok(peak>.3 && peak<1)
  assert.ok(Math.sqrt(power/pcm.length)>.05)
  assert.ok(Math.abs(pcm[pcm.length-1]-pcm[0])<.15)
})

test('the local render, when present, matches the 900-frame portrait master', async context => {
  assert.equal(manifest.distribution,'local-only')
  assert.equal(manifest.file,'output/videos/flight16-double-catch.mp4')
  assert.deepEqual([manifest.width,manifest.height,manifest.fps,manifest.frames,manifest.duration],
    [1080,1920,fps,frames,duration])
  assert.deepEqual(manifest.audio,{codec:'aac',rate:sampleRate,channels:2,type:'synthesized'})
  let data: Buffer
  try { data = await readFile(new URL(manifest.file,root)) }
  catch (e) {
    if ((e as NodeJS.ErrnoException).code !== 'ENOENT') throw e
    context.skip('Only the render workstation retains the local MP4')
    return
  }
  assert.equal(data.toString('ascii',4,8),'ftyp')
  assert.equal(data.length,manifest.bytes)
  assert.equal(digest(data),manifest.sha256)
})
