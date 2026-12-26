import { memo, useEffect, useLayoutEffect, useMemo, useCallback } from 'react'
import { useThree } from '@react-three/fiber'
import { Environment, Lightformer } from '@react-three/drei'
import * as THREE from 'three'

// Derive every point from a bulb in the actual GLB. Project the glow just in
// front of its housing so branches, ornaments and the trunk can obscure it.
function lightCentres(root: THREE.Group) {
  const point = new THREE.Vector3(), matrix = new THREE.Matrix4()
  const positions: number[] = []
  root.updateMatrixWorld(true)
  root.traverse(mesh => {
    if (!(mesh instanceof THREE.InstancedMesh) || mesh.material.name !== 'Incandescent') return
    for (let i = 0; i < mesh.count; i++) {
      mesh.getMatrixAt(i, matrix)
      point.set(0,.028,0).applyMatrix4(matrix).applyMatrix4(mesh.matrixWorld)
      positions.push(point.x, point.y, point.z)
    }
  })
  return new Float32Array(positions)
}

const bulbVertex = `
  uniform float pixels;
  void main() {
    vec4 p = modelViewMatrix * vec4(position, 1.0);
    p.xyz -= normalize(p.xyz) * 0.011 * length(modelMatrix[0].xyz);
    gl_Position = projectionMatrix * p;
    gl_PointSize = clamp(pixels * .078 * projectionMatrix[1].y * length(modelMatrix[0].xyz) / max(.01, -p.z), 3.0, 179.0);
  }
`
const bulbFragment = `
  void main() {
    vec2 v = 2.0 * gl_PointCoord - 1.0;
    float r = length(v);
    float halo = (exp(-6.0 * r) + .27 * exp(-3.5 * r)) * (1.0 - smoothstep(.50,1.,r));
    gl_FragColor = vec4(1., .527, .139, halo * .55);
  }
`

// A single reflection capture near a foreground ornament gives the glossy
// lacquer its string-light highlights without per-frame shadow passes.
const FirReflections = memo(function FirReflections({ points, daylight }: { points: Float32Array; daylight: boolean }) {
  // The environment captures once, in a layout effect. Fill the instance
  // matrices at attachment so that the very first capture already has bulbs.
  const lights = useCallback((mesh: THREE.InstancedMesh | null) => {
    if (!mesh) return
    const centre = new THREE.Vector3(0, 1.085, .894)
    const p = new THREE.Vector3(), transform = new THREE.Matrix4()
    let count = 0
    for (let i = 0; i < points.length; i += 3) {
      p.fromArray(points, i).sub(centre)
      const r = p.length()
      if (r < .11 || r > 1.32) continue
      const size = .055 / Math.max(.39, r)
      transform.makeScale(size, size, size).setPosition(p.setLength(6.5))
      mesh.setMatrixAt(count++, transform)
    }
    mesh.count = count
    mesh.instanceMatrix.needsUpdate = true
  }, [points])
  return (
    <Environment resolution={256} frames={1} environmentIntensity={daylight ? 1.1 : .76}>
      <Lightformer intensity={3.45} color="#ffedcf" position={[-3.2, 3, 4.2]} scale={[2.4,5.1,1]} />
      <Lightformer intensity={2.9} color="#e0ebff" position={[4.2,1,3]} scale={[1.2,5.4,1]} />
      <Lightformer intensity={4.5} color="#ffcf93" position={[2,4,-3.5]} scale={[3.1,4.2,1]} />
      <Lightformer intensity={2.4} position={[0,5.2,0]} rotation={[Math.PI / 2,0,0]} scale={[5,5,1]} />
      <Lightformer intensity={.82} color="#ffc592" position={[0,-4.7,0]} rotation={[-Math.PI / 2,0,0]} scale={[6,6,1]} />
      <instancedMesh ref={lights} args={[undefined, undefined, points.length / 3]}>
        <sphereGeometry args={[1, 8, 6]} />
        <meshBasicMaterial color={[22, 8.5, 2.3]} toneMapped={false} />
      </instancedMesh>
    </Environment>
  )
})

export function FirModel({ original, model, daylight }: {
  original: THREE.Group; model: THREE.Group; daylight?: boolean
}) {
  const height = useThree(state => state.size.height * state.viewport.dpr)
  const uniforms = useMemo(() => ({ pixels: { value: height } }), [height])
  const positions = useMemo(() => lightCentres(original), [original])
  useLayoutEffect(() => {
    const matrix = new THREE.Matrix4(), p = new THREE.Vector3(), tint = new THREE.Color()
    // Tint individual clusters by depth in the canopy. Only write to
    // the clone's instance buffers, leaving cached materials untouched.
    model.traverse(mesh => {
      if (!(mesh instanceof THREE.InstancedMesh) || mesh.material.name !== 'Needle') return
      mesh.geometry.computeBoundingSphere()
      for (let i = 0; i < mesh.count; i++) {
        mesh.getMatrixAt(i, matrix)
        p.copy(mesh.geometry.boundingSphere!.center).applyMatrix4(matrix)
        const radius = 1.448 * Math.max(.01, (4.62 - p.y) / 4.13) ** .864
        const rim = THREE.MathUtils.smoothstep(Math.hypot(p.x, p.z) / radius, .37, 1.04)
        const value = (.178 + rim * .947) * (.936 + .1 * Math.sin(i * 74.59))
        mesh.setColorAt(i, tint.setRGB(value, value, value))
      }
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true
    })
  }, [model])
  useEffect(() => () => {
    model.traverse(mesh => {
      if (mesh instanceof THREE.InstancedMesh) mesh.dispose()
    })
  }, [model])
  return <>
    <primitive object={model} dispose={null} />
    {daylight !== undefined && <FirReflections points={positions} daylight={daylight} />}
    {daylight === false && <points renderOrder={2}>
      <bufferGeometry><bufferAttribute attach="attributes-position" args={[positions, 3]} /></bufferGeometry>
      <shaderMaterial uniforms={uniforms} vertexShader={bulbVertex} fragmentShader={bulbFragment} transparent depthWrite={false}
        blending={THREE.AdditiveBlending} toneMapped={false} />
    </points>}
  </>
}

export const FirStudio = memo(function FirStudio({ daylight, floor }: { daylight: boolean; floor: number }) {
  return <>
    <hemisphereLight args={[daylight ? '#fff7eb' : '#d5e4fa', '#704125', daylight ? 1.75 : .77]} />
    <directionalLight color="#ffe2bd" position={[-4,6,5]} intensity={daylight ? 2.15 : 1.46} />
    <directionalLight color="#bedaff" position={[5,3,-4]} intensity={daylight ? 2.6 : 1.73} />
    <directionalLight color="#ffb36d" position={[-6,-2,-2]} intensity={daylight ? 1.05 : .74} />
    <mesh position={[0,floor,0]} rotation={[-Math.PI/2,0,0]}>
      <planeGeometry args={[6,6]} />
      <shaderMaterial transparent depthWrite={false}
        vertexShader="varying vec2 v;void main(){v=uv-.5;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}"
        fragmentShader="varying vec2 v;void main(){gl_FragColor=vec4(.008,.018,.018,.76*(1.-smoothstep(.195,.493,length(v))));}" />
    </mesh>
  </>
})
