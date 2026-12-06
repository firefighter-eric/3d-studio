import { useManagedGLTF } from '../components/useManagedGLTF'
import type { CarId } from './cars'

export function FormulaCar({ id }: { id: CarId }) {
  const { clone: car } = useManagedGLTF(`/models/${id}.glb`)
  return <primitive object={car} dispose={null} />
}
