import { useState } from 'react'

export function useViewPreference(key: 'sidebar-collapsed' | 'model-list') {
  const storageKey = `3d-studio:${key}:v1`
  const [enabled, setEnabled] = useState(() => {
    try { return localStorage.getItem(storageKey) === 'true' }
    catch { return false }
  })
  function update(next: boolean) {
    setEnabled(next)
    try { localStorage.setItem(storageKey, String(next)) }
    catch { /* The view still works when storage is disabled. */ }
  }
  return [enabled, update] as const
}
