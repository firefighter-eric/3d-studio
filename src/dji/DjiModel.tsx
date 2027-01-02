import { useLayoutEffect } from 'react'
import { useManagedGLTF } from '../components/useManagedGLTF'
import type { DjiId } from './specs'
import { djiFile } from './specs'
import { applyOfficialFinish } from './officialFinishes'

export function DjiModel({ id, variant = 'default' }: { id: DjiId; variant?: string }) {
  const info = djiFile(id, variant)
  const { clone: model } = useManagedGLTF(info.file, '/vendor/draco/')
  useLayoutEffect(() => applyOfficialFinish(model, id), [model, id])
  return <primitive object={model} scale={4.5 / Math.max(...info.dimensions)} dispose={null} />
}
