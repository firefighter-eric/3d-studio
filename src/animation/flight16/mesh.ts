import { frames } from './motion'

export function readMesh(bytes: ArrayBuffer) {
  const header = new DataView(bytes)
  const vertices = header.getUint32(0, true)
  const count = header.getUint32(4, true)
  const size = vertices * 32
  if (!vertices || vertices > 65535 || !count || count % 3 || size + 8 + count * 2 !== bytes.byteLength) {
    throw Error('Invalid Flight 16 distance mesh')
  }
  const indices = new Uint16Array(bytes, size + 8)
  for (const i of indices) if (i >= vertices) throw Error('Index outside Flight 16 mesh')
  return { data: new Uint8Array(bytes, 8, size), indices }
}

// 900 frames, sampled every fifth frame. Twenty samples fit a 2k texture.
export const sheets = frames / 100
export function fieldsAt(frame: number) {
  const f = Math.min(frames - 1, Math.max(0, frame))
  const a = Math.floor(f / 100)
  const b = Math.floor(Math.min(frames - 1, f + 5) / 100)
  return { a, b, prefetch: (a + 1) % sheets }
}
