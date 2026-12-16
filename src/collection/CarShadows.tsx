import type { ProductId } from './products'
import { findProduct } from './products'

// A shallow ground patch at each axle prevents a blurred studio shadow
// from visually detaching the tyres at low viewing angles.
export function CarShadows({ id, floor }: { id: ProductId; floor: number }) {
  const car = findProduct(id)
  if (!('axleMm' in car)) return null
  const length = car.boundsMm[2]
  const scale = 7 / length
  return <>{car.axleMm.flatMap((axle, i) => [-1, 1].map(s =>
    <mesh key={3 * i + s} position={[s * car.trackMm[i] * scale / 2, floor + .009, (length / 2 - axle) * scale]}
      rotation={[-Math.PI/2,0,0]}>
      <planeGeometry args={[.78, .9]} />
      <shaderMaterial transparent depthWrite={false} vertexShader={`
        varying vec2 p;
        void main() {
          p = uv*2.0-1.0;
          gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
        }`} fragmentShader={`
        varying vec2 p;
        void main() {
          gl_FragColor = vec4(.014, .013, .018, .94 * (1.0 - smoothstep(.24, 1., length(p))));
        }`} />
    </mesh>
  ))}</>
}
