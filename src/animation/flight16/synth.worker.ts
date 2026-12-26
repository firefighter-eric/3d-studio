import { sampleRate, synthesize } from './sound'

const samples = synthesize()
postMessage({ samples, sampleRate }, { transfer: [samples.buffer] })
