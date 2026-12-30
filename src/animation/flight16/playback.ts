import { duration, fps, frames, type Layer } from './motion'

export const clampFrame = (value: number) => Math.max(0, Math.min(frames - 1, Math.round(value)))
export function timecode(frame: number) {
  const pad = (n: number) => String(n).padStart(2, '0')
  return '00:' + pad(Math.floor(frame / fps)) + ':' + pad(frame % fps)
}

type AudioStatus = 'off' | 'preparing' | 'on'
export type State = {
  frame: number
  layer: Layer
  speed: number
  playing: boolean
  sound: AudioStatus
}
export const initial: State = { frame: 0, layer: 'all', speed: 1, playing: false, sound: 'off' }

// The rAF callback obtains time from the audio clock when the user has opted
// into sound. It never advances the animation by counting display refreshes.
export class Playback {
  private state = { ...initial }
  private animation = 0
  private origin = 0
  private audio?: AudioContext
  private worker?: Worker
  private track?: AudioBuffer
  private node?: AudioBufferSourceNode
  private gain?: GainNode

  constructor(
    private draw: (frame: number, layer: Layer) => void,
    private publish: (state: State) => void,
    private notify: (message: string) => void,
  ) {}

  private now() {
    return this.node && this.audio ? this.audio.currentTime : performance.now() * .001
  }

  private tick = () => {
    if (!this.state.playing) return
    const frame = Math.floor(((this.now() - this.origin) * this.state.speed % duration) * fps)
    if (frame !== this.state.frame && frame >= 0) {
      this.state = { ...this.state, frame }
      this.draw(frame, this.state.layer)
      this.publish(this.state)
    }
    this.animation = requestAnimationFrame(this.tick)
  }

  private silence() {
    const audio = this.audio
    if (audio && this.node && this.gain) {
      const t = audio.currentTime
      this.gain.gain.cancelScheduledValues(t)
      this.gain.gain.setTargetAtTime(0, t, .008)
      this.node.stop(t + .045)
      this.node = undefined
      this.gain = undefined
    }
  }

  private update(patch: Partial<State>) {
    cancelAnimationFrame(this.animation)
    this.silence()
    const s = this.state = { ...this.state, ...patch }
    this.draw(s.frame, s.layer)
    if (s.playing) {
      if (s.sound === 'on' && this.audio && this.track) {
        const audio = this.audio
        const gain = this.gain = audio.createGain()
        gain.gain.setValueAtTime(0, audio.currentTime)
        gain.gain.linearRampToValueAtTime(.38, audio.currentTime + .03)
        const node = this.node = audio.createBufferSource()
        node.buffer = this.track
        node.loop = true
        node.playbackRate.value = s.speed
        node.connect(gain).connect(audio.destination)
        node.start(0, s.frame / fps)
      }
      this.origin = this.now() - s.frame / (fps * s.speed)
      this.animation = requestAnimationFrame(this.tick)
    }
    this.publish(s)
  }

  toggle() { this.update({ playing: !this.state.playing }) }
  pause() { if (this.state.playing) this.update({ playing: false }) }
  seek(frame: number) { this.update({ frame: clampFrame(frame), playing: false }) }
  step(delta: number) { this.seek(this.state.frame + delta) }
  speed(speed: number) { this.update({ speed }) }
  layer(layer: Layer) {
    this.state = { ...this.state, layer }
    this.draw(this.state.frame, layer)
    this.publish(this.state)
  }

  private soundError = () => {
    this.worker?.terminate()
    this.worker = undefined
    this.update({ sound: 'off' })
    this.notify('此设备暂时无法播放合成音效，仍可静音观看。')
  }

  sound() {
    this.notify('')
    if (this.state.sound !== 'off') {
      this.worker?.terminate()
      this.worker = undefined
      this.update({ sound: 'off' })
      return
    }
    try {
      // Chrome and Safari require a user gesture to create/resume the context.
      const audio = this.audio ??= new AudioContext()
      void audio.resume().catch(() => { if (this.audio === audio) this.soundError() })
      if (this.track) {
        this.update({ sound: 'on' })
        return
      }
      const worker = this.worker = new Worker(new URL('./synth.worker.ts', import.meta.url), { type: 'module' })
      worker.onerror = this.soundError
      worker.onmessage = ({ data }) => {
        if (this.worker !== worker) return
        worker.terminate()
        this.worker = undefined
        const track = this.track = audio.createBuffer(1, data.samples.length, data.sampleRate)
        track.copyToChannel(data.samples, 0)
        this.update({ sound: 'on' })
      }
      this.update({ sound: 'preparing' })
    } catch { this.soundError() }
  }

  dispose() {
    this.worker?.terminate()
    this.worker = undefined
    cancelAnimationFrame(this.animation)
    this.silence()
    void this.audio?.close().catch(() => {})
    this.track = this.audio = undefined
  }
}
