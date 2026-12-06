import { useManagedGLTF } from '../components/useManagedGLTF'
import type { DjiId } from './specs'
import { djiFile } from './specs'

export function DjiModel({ id, variant = 'default' }: { id: DjiId; variant?: string }) {
  const info = djiFile(id, variant)
  const { clone: model } = useManagedGLTF(info.file, '/vendor/draco/')
  return <primitive object={model} scale={4.5 / Math.max(...info.dimensions)} dispose={null} />
}
