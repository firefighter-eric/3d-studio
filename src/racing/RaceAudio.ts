import type { RaceSimulation } from './race'

export class RaceAudio {
  context: AudioContext | null = null
  master: GainNode | null = null
  engine: OscillatorNode | null = null
  engineGain: GainNode | null = null
  skidGain: GainNode | null = null
  muted = false
  lastEvent = 0
  lastCount = 4

  init() {
    try {
      if (this.context) {
        if (this.context.state === 'suspended') void this.context.resume().catch(() => {})
        return
      }
      const context = new AudioContext()
      this.context = context
      const master = context.createGain()
      master.gain.value = this.muted ? 0 : 0.28
      master.connect(context.destination)
      this.master = master

      const engine = context.createOscillator()
      const filter = context.createBiquadFilter()
      const gain = context.createGain()
      engine.type = 'sawtooth'
      engine.frequency.value = 48
      filter.type = 'lowpass'
      filter.frequency.value = 750
      filter.Q.value = 0.7
      gain.gain.value = 0
      engine.connect(filter)
      filter.connect(gain)
      gain.connect(master)
      engine.start()
      this.engine = engine
      this.engineGain = gain

      const buffer = context.createBuffer(1, Math.max(1, Math.floor(context.sampleRate * 0.4)), context.sampleRate)
      const samples = buffer.getChannelData(0)
      for (let i = 0; i < samples.length; i++) samples[i] = (Math.random() * 2 - 1) * 0.5
      const source = context.createBufferSource()
      const skid = context.createGain()
      const high = context.createBiquadFilter()
      source.buffer = buffer
      source.loop = true
      high.type = 'bandpass'
      high.frequency.value = 1350
      high.Q.value = 0.6
      skid.gain.value = 0
      source.connect(high)
      high.connect(skid)
      skid.connect(master)
      source.start()
      this.skidGain = skid
    } catch {
      /* Racing remains playable when Web Audio is unavailable or blocked. */
      this.context = null
      this.master = null
      this.engine = null
      this.engineGain = null
      this.skidGain = null
    }
  }

  setMuted(muted: boolean) {
    this.muted = muted
    if (this.master && this.context) {
      this.master.gain.setTargetAtTime(muted ? 0 : 0.28, this.context.currentTime, 0.025)
    }
  }

  beep(frequency: number, duration = 0.1, type: OscillatorType = 'sine', volume = 0.2) {
    if (!this.context || !this.master || this.muted) return
    const c = this.context
    const osc = c.createOscillator()
    const gain = c.createGain()
    osc.type = type
    osc.frequency.value = frequency
    gain.gain.setValueAtTime(volume, c.currentTime)
    gain.gain.exponentialRampToValueAtTime(0.001, c.currentTime + duration)
    osc.connect(gain)
    gain.connect(this.master)
    osc.start()
    osc.stop(c.currentTime + duration + 0.01)
    osc.onended = () => {
      osc.disconnect()
      gain.disconnect()
    }
  }

  silence() {
    if (this.context) {
      this.engineGain?.gain.setTargetAtTime(0, this.context.currentTime, 0.03)
      this.skidGain?.gain.setTargetAtTime(0, this.context.currentTime, 0.02)
    }
  }

  update(race: RaceSimulation) {
    if (!this.context) return
    const c = this.context
    const p = race.player
    const active = race.status === 'racing'
    this.engine?.frequency.setTargetAtTime(46 + p.speed * 2.4 + (p.boost > 0 ? 22 : 0), c.currentTime, 0.07)
    this.engineGain?.gain.setTargetAtTime(active ? 0.12 + p.speed * 0.0013 : 0, c.currentTime, 0.06)
    this.skidGain?.gain.setTargetAtTime(active && p.drifting ? 0.18 : 0, c.currentTime, 0.05)
    const count = Math.ceil(race.countdown)
    if (race.status === 'countdown' && count !== this.lastCount) {
      this.lastCount = count
      this.beep(560, 0.12, 'sine', 0.3)
    }
    for (const event of race.events) {
      if (event.seq > this.lastEvent) {
        if (event.racer === 0) {
          if (event.kind === 'pickup' || event.kind === 'drift') this.beep(880, 0.18, 'triangle', 0.28)
          if (event.kind === 'boost') this.beep(180, 0.35, 'sawtooth', 0.12)
          if (event.kind === 'hit') this.beep(90, 0.12, 'triangle', 0.22)
          if (event.kind === 'item') this.beep(640, 0.24, 'sine', 0.25)
          if (event.kind === 'lap') this.beep(1100, 0.35, 'sine', 0.28)
          if (event.kind === 'start' && race.status === 'racing') this.beep(1000, 0.42, 'sine', 0.3)
          if (event.kind === 'finish') this.beep(1320, 0.75, 'triangle', 0.3)
        }
        this.lastEvent = event.seq
      }
    }
  }

  dispose() {
    this.silence()
    if (this.context) void this.context.close().catch(() => {})
    this.context = null
    this.master = null
    this.engine = null
    this.engineGain = null
    this.skidGain = null
  }
}
