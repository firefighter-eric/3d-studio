import { useEffect, useMemo } from 'react'
import { useFrame, useThree } from '@react-three/fiber'
import { Mesh, ShaderMaterial, type Group } from 'three'
import { Reflector } from 'three/examples/jsm/objects/Reflector.js'
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js'

// Keep the original PBR water in the GLB. The building viewer adds one shared
// reflection pass for both the rippled lake and the glass roofs under it.
const shader = {
  name: 'Theatre pool',
  uniforms: { tDiffuse: { value: null }, color: { value: null }, textureMatrix: { value: null } },
  vertexShader: `
    uniform mat4 textureMatrix;
    varying vec4 reflected;
    varying vec2 ripple;
    varying float incidence;
    void main() {
      vec4 p = vec4(position, 1.0);
      reflected = textureMatrix * p;
      ripple = normal.xy;
      incidence = abs(normalize((modelMatrix * p).xyz - cameraPosition).y);
      gl_Position = projectionMatrix * modelViewMatrix * p;
    }
  `,
  fragmentShader: `
    uniform sampler2D tDiffuse;
    uniform vec3 color;
    varying vec4 reflected;
    varying vec2 ripple;
    varying float incidence;
    void main() {
      vec2 uv = reflected.xy / reflected.w + 0.33 * ripple;
      vec4 surface = texture2D(tDiffuse, uv);
      float a = 0.125 + 0.73 * pow(1.0 - clamp(incidence, 0.0, 1.0), 3.2);
      gl_FragColor = vec4(surface.rgb * color, surface.a * a);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }
  `,
}

export function theatrePool(root: Group, level: number) {
  const parts = root.children.filter((p): p is Mesh =>
    p instanceof Mesh && ['Arc.lake-water', 'Arc.gallery-water'].includes(p.material.name))
  if (parts.length !== 2) return
  // Both meshes are authored in metres with a shared, untransformed origin.
  // mergeGeometries allocates new arrays. Never rotate the cached GLTF.
  const geometry = mergeGeometries(parts.map(p => p.geometry))
  if (!geometry) return
  geometry.translate(0, -level, 0).rotateX(Math.PI / 2)
  const mirror = new Reflector(geometry, {
    shader, color: 0xd2e8eb, textureWidth: 896, textureHeight: 768, multisample: 0,
  })
  mirror.rotation.x = -Math.PI / 2
  mirror.position.y = level + .009
  mirror.renderOrder = 3
  const mat = mirror.material as ShaderMaterial
  mat.transparent = true
  mat.depthWrite = false
  mat.polygonOffset = true
  mat.polygonOffsetFactor = -1
  mat.polygonOffsetUnits = -1
  return mirror
}

export function LakeReflection({ root, level, hidden }: { root: Group; level: number; hidden?: string[] }) {
  const gl = useThree(s => s.gl)
  const mirror = useMemo(() => gl.extensions.has('EXT_color_buffer_float')
    ? theatrePool(root, level) : undefined, [root, level, gl])
  useFrame(({ camera }) => {
    if (!mirror) return
    // A single view reflection cannot be reused for both eyes in VR.
    mirror.visible = !gl.xr.isPresenting && !hidden?.includes('lake') &&
      camera.position.y > level + .02 && Math.hypot(camera.position.x, camera.position.z) > 70
  })
  useEffect(() => () => {
    mirror?.geometry.dispose()
    mirror?.dispose()
  }, [mirror])
  return mirror ? <primitive object={mirror} dispose={null} /> : null
}
