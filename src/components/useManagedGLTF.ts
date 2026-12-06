import { useEffect, useMemo } from 'react'
import { useThree } from '@react-three/fiber'
import { useGLTF } from '@react-three/drei'
import type * as THREE from 'three'

export interface Disposable {
  dispose: () => void
}

export function disposeObjectResources(root: THREE.Object3D) {
  const resources = new Set<Disposable>()
  root.traverse(object => {
    if (!('isMesh' in object)) return
    const mesh = object as THREE.Mesh
    if (mesh.geometry) resources.add(mesh.geometry)
    const materials = Array.isArray(mesh.material) ? mesh.material : [mesh.material]
    for (const material of materials) {
      if (!material) continue
      resources.add(material)
      for (const value of Object.values(material)) {
        if (value && typeof value === 'object' && 'isTexture' in value && typeof (value as Disposable).dispose === 'function') {
          resources.add(value as Disposable)
        }
      }
    }
  })
  resources.forEach(resource => resource.dispose())
}

export function createRefCounter(delayMs = 1500) {
  const entries = new Map<string, { count: number; timer?: ReturnType<typeof setTimeout> }>()
  return {
    acquire(key: string) {
      const entry = entries.get(key) ?? { count: 0 }
      if (entry.timer !== undefined) {
        clearTimeout(entry.timer)
        entry.timer = undefined
      }
      entry.count++
      entries.set(key, entry)
      return entry.count
    },
    release(key: string, onEvict: () => void) {
      const entry = entries.get(key)
      if (!entry) return 0
      entry.count = Math.max(0, entry.count - 1)
      if (entry.count === 0) {
        if (delayMs <= 0) {
          entries.delete(key)
          onEvict()
        } else {
          entry.timer = setTimeout(() => {
            const current = entries.get(key)
            if (!current || current.count > 0) return
            entries.delete(key)
            onEvict()
          }, delayMs)
        }
      }
      return entry.count
    },
    count(key: string) {
      return entries.get(key)?.count ?? 0
    },
  }
}

const gltfCounter = createRefCounter(1500)

/**
 * Load a GLTF/GLB model with shared reference counting and deferred GPU cleanup.
 * Deferring eviction by 1500ms keeps React StrictMode remounts and rapid view
 * switches fast while preventing unbounded GPU memory growth across models.
 */
export function useManagedGLTF(url: string, dracoPath?: string | boolean, options?: { clone?: boolean }) {
  const { scene } = dracoPath === undefined ? useGLTF(url) : useGLTF(url, dracoPath)
  const anisotropy = useThree(state => Math.min(8, state.gl.capabilities.getMaxAnisotropy()))
  const invalidate = useThree(state => state.invalidate)
  useEffect(() => {
    let changed = false
    // Keep lettering, woven straps and fine normal maps legible at glancing angles.
    scene.traverse(object => {
      const mesh = object as THREE.Mesh
      if (!mesh.isMesh) return
      for (const material of Array.isArray(mesh.material) ? mesh.material : [mesh.material]) {
        for (const map of Object.values(material)) {
          if (map?.isTexture && map.anisotropy < anisotropy) {
            map.anisotropy = anisotropy
            map.needsUpdate = true
            changed = true
          }
        }
      }
    })
    if (changed) invalidate()
  }, [scene, anisotropy, invalidate])
  const shouldClone = options?.clone !== false
  const clone = useMemo(() => (shouldClone ? scene.clone(true) : scene), [scene, shouldClone])

  useEffect(() => {
    gltfCounter.acquire(url)
    return () => {
      gltfCounter.release(url, () => {
        useGLTF.clear(url)
        disposeObjectResources(scene)
      })
    }
  }, [url, scene])

  return { scene, clone }
}

export function bindContextLoss(
  canvas: HTMLCanvasElement,
  onLost: () => void,
  onRestored: () => void,
) {
  const handleLost = (event: Event) => {
    event.preventDefault()
    onLost()
  }
  const handleRestored = () => onRestored()
  canvas.addEventListener('webglcontextlost', handleLost, false)
  canvas.addEventListener('webglcontextrestored', handleRestored, false)
  return () => {
    canvas.removeEventListener('webglcontextlost', handleLost, false)
    canvas.removeEventListener('webglcontextrestored', handleRestored, false)
  }
}
