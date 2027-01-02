import type { MeshStandardMaterial } from 'three'

// The colour and gloss plates span 5.44 km. Add relief only when the
// projected footprint is small enough to resolve it in a close view.
export function detailEstuary(material: MeshStandardMaterial) {
  if (material.name !== 'bc-flats' || material.userData.studioFinish !== 'earth' ||
      !material.map || !material.roughnessMap || material.normalMap) return

  material.customProgramCacheKey = () => 'boca-estuary-v1'
  material.onBeforeCompile = shader => {
    shader.fragmentShader = `
      float bankGrain(vec2 cell) {
        vec3 p = fract(cell.xyx * vec3(.1031, .1030, .0973));
        p += dot(p, p.yzx + 33.33);
        return fract((p.x + p.y) * p.z) - .5;
      }
      float bankNoise(vec2 p) {
        vec2 cell = floor(p), t = fract(p);
        t = t*t*(3. - 2.*t);
        return mix(mix(bankGrain(cell), bankGrain(cell+vec2(1,0)), t.x),
                   mix(bankGrain(cell+vec2(0,1)), bankGrain(cell+1.), t.x), t.y);
      }
    ` + shader.fragmentShader.replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
      #if defined(USE_ROUGHNESSMAP) && defined(USE_MAP)
        vec2 estuary = vRoughnessMapUv * vec2(5440., 2688.);
        vec2 du = dFdx(estuary), dv = dFdy(estuary);
        float pixel = max(length(du), length(dv));
        float mid = 1. - smoothstep(.65, 2.65, pixel);
        float fine = 1. - smoothstep(.11, .73, pixel);
        // coast.mjs assigns low gloss to the banks and high gloss to
        // the water. Follow its continuous shoreline without hard cuts.
        float water = 1. - smoothstep(.44, .79, roughnessFactor);
        vec2 wind = vec2(estuary.x + .17*estuary.y, estuary.y);
        vec2 waves = vec2(bankNoise(wind*vec2(.51,.146)), .57*bankNoise(wind*vec2(1.79,.43)));
        vec2 soil = vec2(bankNoise(estuary*.39), bankNoise(estuary*1.82));
        vec2 weights = vec2(mid, fine);
        float ripple = dot(waves, weights), bank = dot(soil, weights);
        diffuseColor.rgb *= 1. + mix(.29*bank, .155*ripple, water);
        roughnessFactor = clamp(roughnessFactor + mix(.09*bank, .135*ripple, water), .18, 1.);

        // Compute the slope in the original survey plane. The normal
        // stays attached to the mesh when the scene is turned or scaled.
        vec3 a = cross(dFdy(-vViewPosition), normal);
        vec3 b = cross(normal, dFdx(-vViewPosition));
        vec3 u = a*du.x + b*dv.x, v = a*du.y + b*dv.y;
        // Differentiate heights before applying pixel-footprint weights
        // to avoid nested screen derivatives on mobile GPUs.
        vec2 dx = mix(.043*dFdx(soil), .092*dFdx(waves), water);
        vec2 dy = mix(.043*dFdy(soil), .092*dFdy(waves), water);
        vec3 slope = a*dot(dx,weights) + b*dot(dy,weights);
        normal = normalize(normal - slope / max(max(length(u), length(v)), 1.e-12));
      #endif
    `)
  }
}
