// Original launch roar. Filtered air, broad low-frequency resonances and short
// pressure impulses, with no part of the recording sampled or redistributed.
export const sampleRate = 48000
const seconds = 30
const fadeSeconds = 1
const envelope = [
  .97, 1, .94, 1.03, .96, .84, .8, .84, .89, .98, 1.04, 1, .99, .99, 1.09,
  1.11, 1.13, 1.08, 1.12, 1.15, 1.13, 1.21, 1.18, 1.13, 1.11, 1.06, 1, 1.04, 1, .985,
]
const voices = [
  [19, .47], [33, .989], [53, 1.14], [87, 1.09], [140, 1.044], [225, .89], [365, .595], [595, .31],
  [965, .171], [1570, .101], [2580, .087], [4170, .057], [6800, .031], [11000, .016],
]
function noiseSource(seed: number) {
  let n = seed
  return () => {
    n ^= n<<13
    n ^= n>>>17
    n ^= n<<5
    return n / 2147483648
  }
}

export function synthesize() {
  const rand = noiseSource(0x6283c1d)
  const length = sampleRate * seconds
  const fade = sampleRate * fadeSeconds
  const size = length + fade
  const channel = new Float32Array(size)
  for (const [freq, level] of voices) {
    const w = 2 * Math.PI * freq / sampleRate
    const alpha = Math.sin(w) / 3.6
    const k = alpha / (1 + alpha)
    const x = 2 * Math.cos(w) / (1 + alpha), y = -(1 - alpha) / (1 + alpha)
    const gain = level * Math.sqrt(3 / Math.max(k, .0001))
    let p1 = 0, p2 = 0, f1 = 0, f2 = 0, air = 1, target = 1
    const interval = Math.round(sampleRate * (.043 + .037 * rand()))
    for (let j = 0; j < size; j++) {
      const v = rand()
      const f = k * (v - p2) + x * f1 + y * f2
      if (j%interval===0) target = 1 + rand() * .364
      air += (target - air) * .0011
      channel[j] += gain * f*air
      f2 = f1
      f1 = f
      p2 = p1
      p1 = v
    }
  }
  let envelope1 = 0, pop = 0, last = 1, air = 1, low = 0, mid = 0, sensor = 0, wind = 0, hot = 0, drift = 0, hiss = 0, crackle = 0, peak = 0
  for (let j = 0;j<size;j++) {
    const time = (j / sampleRate)%seconds
    const cycle = (time + 2.81)%3
    const ignition = Math.exp(-Math.pow(cycle / .15, 2)) + .58 * Math.exp(-Math.pow((3 - cycle) / .135, 2))
    const i = Math.floor(time), f = time - i, smooth = f * f*(3 - 2 * f)
    const intensity = envelope[i] + (envelope[(i + 1)%seconds] - envelope[i]) * smooth
    if (rand()>.9971) {
      pop = rand()
      crackle = rand()**2
    }
    pop *= .984
    crackle *= .985
    if (j%417===0) hot = rand()
    if (j%124===0) hiss = rand()
    wind += (hot - wind) * .011
    drift += (hiss - drift) * .034
    if (j%847===0) last = .96 + .218 * rand()
    air += (last - air) * .003
    envelope1 += (Math.abs(channel[j]) - envelope1) * .028
    const source = channel[j] * (air + .089 * ignition) + pop * (2.53 + rand() * .86) * (1 + ignition)
    low += .021 * (source - low)
    mid += .135 * (source - mid)
    peak += .136 * (source * source - peak)
    const pulse = (.029 * peak - .168) + .13 * pop
    const pressure = (.936 * source + pulse + .019 * envelope1 * (mid - low)) * (1 + .30 * wind)
      + (.441 * drift + 1.12 * crackle - .124) * (source - low) + .33 * crackle * rand()
    sensor += .204 * (.932 * Math.tanh(.1185 * pressure * intensity) - sensor)
    channel[j] = sensor
  }
  // Constant-power overlap at t = 0. The noise source runs through both ends.
  for (let i = 0; i < fade; i++) {
    const a = i / fade * Math.PI * .5
    channel[i] = channel[length + i] * Math.cos(a) + channel[i] * Math.sin(a)
  }
  return channel.slice(0, length)
}
