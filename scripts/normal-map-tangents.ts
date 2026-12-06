import type { Document } from '@gltf-transform/core'
import { tangents, unweld, weld } from '@gltf-transform/functions'
import * as MikkTSpace from 'three/examples/jsm/libs/mikktspace.module.js'

// A mirrored UV seam may need two tangent directions at the same vertex.
// Generate per triangle corner, then re-index with the new attribute included.
export async function addNormalMapTangents(document: Document) {
  await MikkTSpace.ready
  const primitives = document.getRoot().listMeshes().flatMap(mesh => mesh.listPrimitives())
  const unneeded = primitives.filter(p => !p.getAttribute('TANGENT') && !p.getMaterial()?.getNormalTexture())
  await document.transform(unweld(), tangents({ generateTangents: MikkTSpace.generateTangents }))
  for (const primitive of unneeded) {
    const tangent = primitive.getAttribute('TANGENT')
    if (tangent) {
      primitive.setAttribute('TANGENT', null)
      if (tangent.listParents().length === 1) tangent.dispose()
    }
  }
  await document.transform(weld())
}
