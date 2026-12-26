// The same lighting, projection, combustion and atmospheric functions are
// compiled into the offline Metal pass. Only the pass wiring differs.
import common from './common.glsl?raw'
import material from './material.glsl?raw'
import exhaust from './exhaust.glsl?raw'
import air from './air.glsl?raw'

export const header = `#version 300 es
precision highp float;
precision highp int;
${common}
`
const instance = `
layout(location=4) in vec4 gate; // top of vehicle, projected scale and angle
layout(location=5) in vec4 pose; // height, view angles and opacity
layout(location=6) in vec4 burnInfo;
vec2 ndc(vec2 p) { return p * vec2(1./270., -1./480.) + vec2(-1, 1); }
`

export const hullVertex = instance + `
layout(location=0) in vec3 position;
layout(location=1) in vec3 normal;
layout(location=2) in vec3 paint;
layout(location=3) in vec2 surface;
out vec3 vNormal, vLocal, vColor;
out vec4 vMaterial;
out float age;
out vec2 film;
void main() {
    float kind = burnInfo.x;
    float squeeze = kind == 2. ? .79 : kind == 3. ? .88 : kind == 1. ? .90 : 1.;
    vec3 p = viewBasis(position-vec3(0,0,pose.x), pose.z, pose.y, gate.w, squeeze);
    film = gate.xy + p.xy*vec2(gate.z,-gate.z);
    gl_Position = vec4(ndc(film), -p.z*.002, 1.);
    vNormal = viewBasis(normal, pose.z, pose.y, gate.w, 1.);
    vMaterial = vec4(surface, pose.w, kind);
    vLocal = position;
    vColor = paint;
    age = burnInfo.y;
}`

export const hullFragment = material + air + `
in vec3 vNormal, vLocal, vColor;
in vec4 vMaterial;
in float age;
in vec2 film;
out vec4 color;
void main() {
    color = lighting(vNormal, vMaterial, vColor, vLocal, age);
    if (vMaterial.w == 0.) color *= towerCoverage(film);
}`

// Exhaust footprints are small. Each instanced quad tracks a single nozzle
// group, avoiding a full-screen loop over 30+ exposure times at every pixel.
export const jetVertex = instance + `
out vec2 local;
flat out vec4 plume;
flat out float opacity;
void main() {
    local = vec2((gl_VertexID & 1)==0 ? -24. : 24.,
                 gl_VertexID<2 ? -17. : burnInfo.z*1.55+18.);
    float height = pose.x * gate.z * cos(pose.y);
    vec2 p = gate.xy + spin(local+vec2(0., height-.32),gate.w);
    gl_Position = vec4(ndc(p), 0., 1.);
    plume = burnInfo;
    opacity = pose.w;
}`
export const jetFragment = exhaust + `
in vec2 local;
flat in vec4 plume;
flat in float opacity;
uniform bool halo;
out vec4 color;
void main() {
    if (opacity <= 0. || (plume.x == 2. && plume.y < 6.3)) discard;
    Exhaust e = burn(local, opacity, int(plume.x), plume.y, plume.z, plume.w);
    color = vec4(halo ? e.aura : e.flame,0.);
}`

export const screen = `
out vec2 uv;
out vec2 film;
void main() {
    uv = vec2(gl_VertexID==1 ? 2. : 0., gl_VertexID==2 ? 2. : 0.);
    film = vec2(uv.x, 1.-uv.y)*vec2(540.,960.);
    gl_Position = vec4(uv*2.-1.,0.,1.);
}`
const plate = `
in vec2 uv;
in vec2 film;
out vec4 color;
uniform float frame;
vec4 linearAlpha(vec4 c) { return vec4(toLinear(c.rgb)*c.a,c.a); }
`
export const sky = plate + `
uniform sampler2D cirrus;
void main() {
    vec3 c = skyline(film);
    if (film.x >= 396. && film.y < 384.) {
        vec2 at = (film-vec2(396.,0.))/vec2(144.,384.);
        c = over(linearAlpha(texture(cirrus,at)),c);
    }
    color = vec4(c,1.);
}`

export const weather = plate + air + `
uniform sampler2D first, current, nextTile;
vec4 sampleField(sampler2D field, float tick) {
    vec2 tile = vec2(mod(tick,5.),mod(floor(tick/5.),4.));
    vec2 size = vec2(360.,496.);
    vec2 p = clamp((film-vec2(0.,216.))/1.5,vec2(.5),size-.5);
    return linearAlpha(texture(field,(tile+p/size)/vec2(5.,4.)));
}
void main() {
    if (film.y < 216.) discard;
    float time = min(179., frame/5.);
    float a = floor(time), b = min(179.,a+1.);
    vec4 cloud = mix(sampleField(current,a),sampleField(nextTile,b),fract(time));
    vec4 base = frame > 764. ? sampleField(first,0.) : vec4(0.);
    color = fog(film,frame,cloud,base);
}`
export const shore = plate + air + `
uniform sampler2D coast;
void main() {
    if (film.y <= 872.) discard;
    color = beach(film,texture(coast,(film-vec2(0.,880.))/vec2(540.,80.)));
}`

// Eight blade aperture, softened highlights and subtle lateral colour.
export const lens = plate + `
uniform sampler2D scene;
void main() {
    vec2 px = 1./vec2(1080,1920), axis = uv-.5;
    float radius = 1.29+.41*length(axis);
    vec3 base = texture(scene,uv).rgb;
    vec3 light = base*.22;
    for (int i=0; i<8; i++) {
        float a = float(i)*PI16*.25;
        vec2 offset = px*vec2(cos(a),sin(a));
        light += texture(scene,uv+radius*offset).rgb*.0975;
        if (i%2==0) light += max(texture(scene,uv+offset*3.1).rgb-.87,0.)*.0058;
    }
    light.b += .105*(texture(scene,uv+axis*px*1.2).b-base.b);
    light.r += .12*(texture(scene,uv-axis*px*1.2).r-base.r);
    float grain = hash12(floor(film*2.)+frame*vec2(13.764,7.4))-.5;
    vec3 display = pow(clamp(light,0.,1.),vec3(1./2.2))*1.017-.008;
    color = vec4(display+grain*(.009+.024*sm(.598,.96,1.-uv.y)),1.);
}`
