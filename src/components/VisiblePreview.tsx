import { lazy, Suspense, useCallback, useEffect, useRef, useState } from 'react'
import type { AssetId } from '../data/catalog'

const LazyModelCanvas = lazy(() => import('./StudioCanvas').then(module => ({ default: module.ModelCanvas })))

const MAX_CONCURRENT_PREVIEWS = 2
const previewCache = new Map<AssetId, string>()
const activeSlots = new Set<string>()
const waitingQueue: { token: string; grant: () => void }[] = []

function pumpQueue() {
  while (activeSlots.size < MAX_CONCURRENT_PREVIEWS && waitingQueue.length > 0) {
    const next = waitingQueue.shift()!
    activeSlots.add(next.token)
    next.grant()
  }
}

function requestSlot(token: string, grant: () => void) {
  if (activeSlots.has(token)) return
  if (activeSlots.size < MAX_CONCURRENT_PREVIEWS) {
    activeSlots.add(token)
    grant()
  } else if (!waitingQueue.some(item => item.token === token)) {
    waitingQueue.push({ token, grant })
  }
}

function releaseSlot(token: string) {
  const index = waitingQueue.findIndex(item => item.token === token)
  if (index >= 0) waitingQueue.splice(index, 1)
  if (activeSlots.delete(token)) pumpQueue()
}

// Cap concurrent WebGL contexts for cards without static artwork, then cache
// the rendered frame as an image and unmount the Canvas immediately.
export function VisiblePreview({ id, alt }: { id: AssetId; alt: string }) {
  const host = useRef<HTMLDivElement>(null)
  const token = useRef(`${id}-${Math.random().toString(36).slice(2)}`).current
  const [visible, setVisible] = useState(false)
  const [granted, setGranted] = useState(false)
  const [snapshot, setSnapshot] = useState<string | undefined>(() => previewCache.get(id))

  useEffect(() => {
    setSnapshot(previewCache.get(id))
  }, [id])

  useEffect(() => {
    if (snapshot) return
    const node = host.current
    if (!node) return
    const observer = new IntersectionObserver(([entry]) => setVisible(entry.isIntersecting), { rootMargin: '80px' })
    observer.observe(node)
    return () => observer.disconnect()
  }, [snapshot])

  useEffect(() => {
    if (snapshot || !visible) {
      releaseSlot(token)
      setGranted(false)
      return
    }
    requestSlot(token, () => setGranted(true))
    return () => {
      releaseSlot(token)
      setGranted(false)
    }
  }, [visible, snapshot, token])

  const handleSnapshot = useCallback((url: string) => {
    previewCache.set(id, url)
    setSnapshot(url)
    releaseSlot(token)
    setGranted(false)
  }, [id, token])

  if (snapshot) {
    return <img src={snapshot} alt={alt} width="600" height="450" decoding="async" />
  }

  return <div ref={host} className="canvas-shell" data-preview-visible={visible}>
    {visible && granted ? (
      <Suspense fallback={<div className="canvas-loading" role="status"><span />准备三维预览…</div>}>
        <LazyModelCanvas id={id} compact onSnapshot={handleSnapshot} />
      </Suspense>
    ) : (
      <div className="canvas-loading" role="status"><span />准备三维预览…</div>
    )}
  </div>
}
