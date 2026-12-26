import { writeFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { cycle, maxExposures, pose, stride } from '../../src/animation/flight16/motion.ts'
import { synthesize } from '../../src/animation/flight16/sound.ts'

const out = resolve(process.argv[2] || 'output/spacecraft/flight16/production/build')
const cues = new Float32Array(cycle * maxExposures * stride)
for (let f = 0; f < cycle; f++) cues.set(pose(f).flat(), f * maxExposures * stride)
writeFileSync(resolve(out, 'cues.bin'), Buffer.from(cues.buffer))
writeFileSync(resolve(out, 'air.f32'), Buffer.from(synthesize().buffer))
