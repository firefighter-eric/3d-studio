import { findProduct, type ProductId } from './products'

type BodyId = Extract<ReturnType<typeof findProduct>, { type: 'camera' }>['id']
export type LensId = Extract<ReturnType<typeof findProduct>, { type: 'lens' }>['id']
type Position = [number, number, number]

// Millimetres in delivered glTF axes. Body registration is measured from
// horizontal centre, base and centre of depth. Lens length ends at the
// machined seat. Its locking lugs extend farther into the camera.
const mounts: Partial<Record<BodyId, { seat: Position, lenses: Partial<Record<LensId, number>> }>> = {
  'canon-eos-r5-ii': { seat: [18.14, 44.5, 27.99], lenses: { 'canon-rf-50mm-l': 108, 'canon-rf-24-70mm-l': 125.7 } },
  'hasselblad-x2d-ii': { seat: [21.48, 45.84, 25.37], lenses: { 'hasselblad-xcd-55v': 72, 'hasselblad-xcd-35-100e': 138 } },
  'sony-alpha-1-ii': { seat: [12.95, 40.8, 19.59], lenses: { 'sony-fe-50mm-gm': 96, 'sony-fe-24-70mm-gm-ii': 119.9 } },
}

function findMount(id: ProductId) {
  const item = findProduct(id)
  return item.type === 'camera' ? mounts[item.id] : undefined
}

export function compatibleLenses(id: ProductId) {
  return Object.keys(findMount(id)?.lenses ?? {}) as LensId[]
}

export function assembly(id: ProductId, lens?: LensId) {
  const mount = findMount(id)
  const length = lens && mount?.lenses[lens]
  if (!mount || !lens || !length) return
  const [w,h,d] = findProduct(id).boundsMm
  const [lw,lh,ld] = findProduct(lens).boundsMm
  const [x,y,z] = mount.seat
  const offset: Position = [x, y - lh/2, z + length - ld/2]
  const lo = [Math.min(-w/2,x-lw/2), Math.min(0,y-lh/2), Math.min(-d/2,z+length-ld)]
  const hi = [Math.max(w/2,x+lw/2), Math.max(h,y+lh/2), Math.max(d/2,z+length)]
  const boundsMm = hi.map((v,i) => v-lo[i])
  const centre = hi.map((v,i) => (v+lo[i])/2)
  // The parent positions the origin at the centre of the unmounted body.
  const shift: Position = [-centre[0]/1000,(h/2-centre[1])/1000,-centre[2]/1000]
  const local: Position = [offset[0]/1000,offset[1]/1000,offset[2]/1000]
  return { boundsMm, shift, local, lens, length, seat: mount.seat }
}
