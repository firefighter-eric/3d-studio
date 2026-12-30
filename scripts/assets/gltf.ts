import { NodeIO } from '@gltf-transform/core'
import { ALL_EXTENSIONS } from '@gltf-transform/extensions'
import { MeshoptDecoder } from 'meshoptimizer'
// @ts-expect-error draco3dgltf exposes no TypeScript declarations.
import draco from 'draco3dgltf'

// Both historical Draco models and lossless Meshopt models use the same readers.
export async function createModelIO({ encodeDraco = false } = {}) {
  await MeshoptDecoder.ready
  const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({
    'draco3d.decoder': await draco.createDecoderModule(),
    'meshopt.decoder': MeshoptDecoder,
  })
  if (encodeDraco) io.registerDependencies({ 'draco3d.encoder': await draco.createEncoderModule() })
  return io
}
