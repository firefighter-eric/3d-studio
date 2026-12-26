#include <metal_stdlib>
using namespace metal;
using vec2 = float2;
using vec3 = float3;
using vec4 = float4;
// The build script inserts common, material, exhaust and air from the browser renderer.
// __SHARED__

struct Cue {
    float x, y, scale, angle, height, elevation, azimuth, alpha, kind, u, jet, beam;
};
struct Vertex {
    packed_float3 p, n, albedo;
    float metal, rough;
};
struct Projected {
    float4 clip [[position]];
    float3 n;
    float3 albedo;
    float4 material;
    float3 local;
    float phase;
};
vertex Projected project(uint id [[vertex_id]], const device Vertex *mesh [[buffer(0)]],
                         constant Cue &c [[buffer(1)]]) {
    Vertex v = mesh[id];
    float3 xyz = v.p;
    xyz.z -= c.height;
    float squeeze = c.kind == 2 ? .79f : c.kind == 3 ? .88f : c.kind == 1 ? .9f : 1.f;
    float3 p = viewBasis(xyz, c.azimuth, c.elevation, c.angle, squeeze);
    float2 film = float2(c.x, c.y) + p.xy * float2(c.scale, -c.scale);
    Projected o;
    o.clip = float4(film * float2(1.f / 270.f, -1.f / 480.f) + float2(-1, 1), .5f - p.z * .001f, 1);
    o.n = viewBasis(v.n, c.azimuth, c.elevation, c.angle, 1.f);
    o.material = float4(v.metal, v.rough, c.alpha, c.kind);
    o.albedo = v.albedo;
    o.local = v.p;
    o.phase = c.u;
    return o;
}
fragment half4 surface(Projected v [[stage_in]]) {
    return half4(lighting(v.n, v.material, v.albedo, v.local, v.phase));
}

// Metric of the two uniform 3-D lattices. One cell spans two reference pixels.
constexpr sampler trilinear(coord::normalized, address::repeat, filter::linear);
constexpr sampler volumeClamp(coord::normalized, address::clamp_to_edge, filter::linear);
constant float3 lattice = float3(320, 384, 152);
constant float3 inverseField = .5f / lattice;
float3 originFor(int frame) { return float3(-50, frame < 0 ? -105.f : 260.f, -152); }
struct Billow {
    float4 sphere;
    float4 change;
};
typedef texture3d<half, access::sample> Grid;
// Three-dimensional cellular distance. The volume is periodic, rotated at
// each octave and transported with the plume so individual curls stay coherent.
kernel void worley(uint3 cell [[thread_position_in_grid]], Grid rng [[texture(0)]],
                   texture3d<half, access::write> dst [[texture(1)]]) {
    float3 p = (float3(cell) + .5f) * (.0625f);
    int3 k = int3(floor(p));
    float closest = 4;
    for (int z = -1; z <= 1; z++)
        for (int y = -1; y <= 1; y++)
            for (int x = -1; x <= 1; x++) {
                int3 b = k + int3(x, y, z);
                uint3 index = uint3((b + 12) % 12);
                float3 center = float3(b) + .056f + .888f * float3(rng.read(index).xyz);
                closest = min(closest, dot(center - p, center - p));
            }
    dst.write(half4(sqrt(closest)), cell);
}
float3 turn(float3 p) {
    return float3(dot(p, float3(0, .8, .6)), dot(p, float3(-.8, .36, -.48)), dot(p, float3(-.6, -.48, .64)));
}
float curl(Grid cells, float3 p) { return .538f - float(cells.sample(trilinear, p / 12.f, level(0)).x); }
float4 randomCell(Grid tex, float3 p) {
    float3 f = fract(p);
    float3 s = f * f * (3.f - 2.f * f);
    float3 a = s * s + (1.f - s) * (1.f - s);
    float noiseScale = rsqrt(a.x * a.y * a.z);
    return (float4(tex.sample(trilinear, (p + s - f + .5f) / 128.f, level(0))) - .5f) * .599f * noiseScale +
           .5f;
}
float2 readField(Grid field, float3 uv) { return float2(field.sample(volumeClamp, uv, level(0)).xy); }
float3 sunDir(bool high) {
    return high ? normalize(float3(-.58, -.86, -.22)) : normalize(float3(.59, -.84, -.14));
}
kernel void densityMap(uint3 cell [[thread_position_in_grid]], constant int &frame [[buffer(0)]],
                       constant Billow *centers [[buffer(1)]], Grid rng [[texture(0)]],
                       texture3d<half, access::write> field [[texture(1)]], Grid cells [[texture(4)]]) {
    bool high = frame < 0;
    float time = high ? 0.f : float(frame) / 750.f;
    float3 p = originFor(frame) + (float3(cell) + .5f) * 2.f;
    if ((high && (p.x < 402 || p.y > 380)) || (!high && p.y < 474 - time * 230 && p.x > 203)) {
        field.write(half4(-44, 0, 0, 0), cell);
        return;
    }
    float3 samplePoint = p;
    float3 flow = float3(mix(-38.f, 13.f, sm(140, 441, p.x)), mix(-167.f, -80.f, sm(430, 865, p.y)), -14);
    float3 wind = turn(p - flow * time);
    float3 warp = randomCell(rng, wind * .011f + time * .42f).xyz - .5f;
    float3 middle = randomCell(rng, turn(wind.zxy * .024f + warp * .67f) - time * .53f).yzx - .5f;
    float3 fine = randomCell(rng, turn(wind.yzx * .058f + middle * .63f) + time * .79f).xyz - .5f;
    float3 offsets = high ? float3(17, 8, 3) : float3(28, 13, 5);
    samplePoint += warp * offsets.x + middle * offsets.y + fine * offsets.z;
    float dist = -110, dust = 0;
    for (int j = 0; j < 64; j++) {
        Billow b = centers[j];
        if (b.sphere.w == 0)
            break;
        float4 ball = b.sphere + float4(b.change.xy, -15.f, b.change.z) * time;
        float3 delta = samplePoint - ball.xyz;
        float d = ball.w - length(delta);
        float k = high ? 8 : 12;
        float weight = sm(-k, k, d - dist);
        float h = max(0.f, k - abs(d - dist)) / k;
        dust = mix(dust, b.change.w, weight);
        dist = max(d, dist) + .25f * k * h * h;
    }
    if (dist > -34.f) {
        float3 q = turn(wind.zxy + warp * 17.f + middle * 8.5f + fine * 3.9f);
        float scale = high ? .64f : 1.01f;
        float3 w1 = q / (46.f * scale) + time * float3(-.14, .5, -.4);
        float3 w2 = turn(w1.yxz * 2.13f) + time * float3(.23, .42, .28);
        float3 w3 = turn(w2.xzy * 2.04f) - time * .45f;
        float3 w4 = turn(w3.zyx * 2.17f) + time * .23f;
        dist += scale * (41.f * curl(cells, w1) + 19.f * curl(cells, w2) + 8.5f * curl(cells, w3) +
                         4.f * curl(cells, w4));
        dist -= high ? 8.f : 10.43f;
        dist -= 6.2f * dust;
        if (!high) {
            float g = sm(4, 145, p.x) * sm(279, 163, p.x);
            dist -= g * 7.f * sm(899, 760, p.y);
        }
        dust = saturate(dust + .22f * warp.y + .10f * middle.x);
    }
    field.write(half4(dist, dust, 0, 0), cell);
}
kernel void lightMap(uint3 cell [[thread_position_in_grid]], constant int &frame [[buffer(0)]],
                     Grid field [[texture(1)]], texture3d<half, access::write> light [[texture(2)]]) {
    float3 uv = (float3(cell) + .5f) / lattice;
    float2 q = readField(field, uv);
    bool high = frame < 0;
    if (q.x < -16 || q.x > 53) {
        light.write(half4(q.x < 0 ? 1.h : 0.h), cell);
        return;
    }
    float3 ds = inverseField * sunDir(high);
    float total = 0, dist = 1, step = 1.95;
    for (int i = 0; i < 10; i++) {
        float3 s = uv + ds * (dist + step * .5f);
        if (s.y < 0 || s.z < 0 || s.x > 1)
            break;
        float2 a = readField(field, s);
        total += step * sm(-6, 12, a.x) * mix(.103f, .062f, a.y);
        dist += step;
        step *= 1.43f;
        if (total > 5.f)
            break;
    }
    light.write(half4(exp(-total)), cell);
}
kernel void integrate(uint2 pixel [[thread_position_in_grid]], constant int &frame [[buffer(0)]],
                      Grid rng [[texture(0)]], Grid field [[texture(1)]], Grid light [[texture(2)]],
                      texture2d<half, access::write> dst [[texture(3)]], Grid cells [[texture(4)]]) {
    bool high = frame < 0;
    float time = high ? 0.f : float(frame) / 750.f;
    float2 p = (float2(pixel) + .5f) * (540.f / dst.get_width());
    if ((high && (p.x < 404 || p.y > 380)) || (!high && p.y < 270)) {
        dst.write(half4(0), pixel);
        return;
    }
    float3 uv = float3((p - originFor(frame).xy) * inverseField.xy, 0);
    float3 litDir = sunDir(high);
    float j = hash12(float2(pixel) + .6236f);
    float z = -151.f + j * 2.f;
    float through = 1.f;
    float3 glow = 0;
    float2 motion = float2(mix(-38.f, 13.f, sm(140, 441, p.x)), mix(-167.f, -80.f, sm(430, 865, p.y)));
    for (int step = 0; step < 220; step++) {
        if (z >= 151.f || through < .005)
            break;
        uv.z = (z + 152.f) * inverseField.z;
        float2 s = readField(field, uv);
        if (s.x < -11.f) {
            z += clamp((-s.x - 8.f) * .62f, 1.4f, 14.f);
            continue;
        }
        float3 rel = float3(p - motion * time, z + 14.f * time);
        float3 n = turn(rel.zxy * .091f) + time * .72f;
        float3 h = randomCell(rng, n).xyz - .5f;
        float3 wind = turn(n.zyx * 2.19f) + .52f * h;
        float noiseVal = 4.27f * curl(cells, wind) + 2.15f * curl(cells, turn(wind.yzx * 2.37f)) + .69f * h.x;
        float dust = high ? 0 : sm(.099f, 1.09f, s.y);
        float dist = s.x + noiseVal * (high ? .94f : 1.24f);
        float dz = 1.18f + .6f * dust + sm(3, 19, dist);
        float dens = sm(-4.f - dust * 7.f, 6.f, dist) * mix(.232f, .062f, dust);
        if (dens > .00001f) {
            float T = float(light.sample(volumeClamp, uv, level(0)).x);
            float key = powr(T, .735f);
            float3 back = uv + litDir * inverseField * 5.f;
            float scatter = sm(-1.f, 11.f, s.x - readField(field, back).x + .33f * noiseVal);
            float3 radiance;
            if (high) {
                radiance = mix(float3(.084, .139, .267), float3(.575, .558, .592), key) + .078 * scatter;
            } else {
                float warm = sm(.08, .82, time);
                float upper = sm(990, 522, p.y);
                float3 ambient = mix(float3(.193, .114, .051), float3(.372, .284, .182), upper);
                float3 direct = mix(float3(.712, .545, .342), float3(.847, .68, .456), upper);
                float3 steam =
                    mix(ambient, direct, key) + float3(.142, .13, .088) * scatter * (.3 + .6 * key);
                float3 haze = mix(float3(.124, .058, .028), float3(.371, .199, .09), key);
                haze += float3(.077, .052, .031) * scatter + float3(.076, .073, .069) * upper;
                float3 reddish = mix(float3(.127, .042, .017), float3(.272, .084, .036), dust);
                radiance = mix(steam, haze, dust) + warm * reddish;
                float reflected = sm(542, 748, p.y) * sm(904, 705, p.y) * sm(314, 398, p.x);
                float3 sandBounce = (.07f + .51f * warm) * float3(.38, .219, .144);
                radiance += reflected * sandBounce;
                radiance *= 1.f + warm * float3(.136f, .052f, .042f) * sm(529, 766, p.y);
                radiance *= mix(.866f, .998f, sm(966, 592, p.y));
                float aureole =
                    1.f - .245f * sm(313, 410, p.x) * sm(896, 645, p.y) * (1.f - sm(.25, .78, time));
                radiance *= (.913f + .062f * sm(.22, .92, time)) * aureole;
                radiance *= 1.f + .127f * (h.z - .2f) + .059f * noiseVal;
            }
            float opacity = 1.f - exp(-dens * dz);
            glow += radiance * opacity * through;
            through *= 1.f - opacity;
        }
        z += dz;
    }
    dst.write(half4(float4(glow, 1.f - through)), pixel);
}

kernel void writeField(texture2d<half, access::read> src [[texture(0)]],
                       texture2d<float, access::write> dst [[texture(1)]],
                       uint2 pixel [[thread_position_in_grid]]) {
    float4 s = float4(src.read(pixel));
    float3 srgb = powr(saturate(s.xyz / max(.00001f, s.w)), float3(1.f / 2.2f));
    dst.write(float4(srgb, s.w), pixel);
}

Exhaust jets(float2 p, constant Cue *list, int group) {
    float3 flame = 0, aura = 0;
    for (int i = 1; i < 40; i++) {
        Cue c = list[i];
        int type = int(c.kind);
        if (type == 0 || (group == 1 && type > 1))
            break;
        if ((group == 2 && type == 1) || c.alpha <= 0)
            continue;
        float hull = c.height * c.scale * cos(c.elevation);
        float2 a = p - float2(c.x, c.y);
        if (abs(a.y) > hull + c.jet * 1.55f + 25 ||
            abs(a.x) > 22.f + abs(sin(c.angle)) * (hull + 1.2f * c.jet))
            continue;
        float2 q = spin(a, -c.angle) - float2(0, hull - .32f);
        float y = q.y, x = q.x;
        if (y < -17.f || y > c.jet * 1.55f + 18 || abs(x) > 24)
            continue;
        Exhaust plume = burn(q, c.alpha, type, c.u, c.jet, c.beam);
        flame += plume.flame;
        aura += plume.aura;
    }
    return {flame, aura};
}

kernel void compose(
    constant Cue *cues [[buffer(0)]], constant int &index [[buffer(1)]],
    texture2d<half, access::read> tower [[texture(0)]], texture2d<half, access::read> ascent [[texture(1)]],
    texture2d<half, access::read> descent [[texture(2)]], texture2d<half, access::write> dst [[texture(3)]],
    texture2d<half, access::read> cirrus [[texture(4)]], texture2d<half, access::read> start [[texture(5)]],
    texture2d<half, access::read> plume [[texture(6)]], texture2d<float, access::sample> coast [[texture(7)]],
    uint2 pixel [[thread_position_in_grid]]) {
    float2 p = (float2(pixel) + .5f) * (540.f / dst.get_width());
    float3 sky = over(float4(cirrus.read(pixel)), skyline(p));
    float4 air = fog(p, float(index), float4(plume.read(pixel)), float4(start.read(pixel)));
    Exhaust lift = jets(p, cues, 1);
    Exhaust brake = jets(p, cues, 2);
    float3 frame = over(float4(ascent.read(pixel)), sky + lift.flame) + lift.aura;
    frame = over(air, frame);
    float4 steel = float4(tower.read(pixel));
    frame = over(float4(descent.read(pixel)), frame + brake.flame) + brake.aura;
    frame = over(steel * towerCoverage(p), frame);
    if (p.y > 872.f) {
        float4 plate = coast.sample(volumeClamp, float2(p.x / 540.f, (p.y - 880.f) / 80.f), level(0));
        frame = over(beach(p, plate), frame);
    }
    dst.write(half4(float4(frame, 1)), pixel);
}

// Gentle finite aperture and chromatic offsets. All passes are linear until here.
kernel void lens(texture2d<half, access::sample> source [[texture(0)]],
                 texture2d<float, access::write> output [[texture(1)]], constant int &index [[buffer(1)]],
                 uint2 pixel [[thread_position_in_grid]]) {
    float2 uv = (float2(pixel) + .5f) / float2(output.get_width(), output.get_height());
    float2 step = 1.f / float2(1080, 1920);
    float2 axis = uv - .5f;
    float3 base = float3(source.sample(volumeClamp, uv, level(0)).rgb);
    float3 scatter = 0, glow = 0;
    float radius = 1.29f + .41f * length(axis);
    for (int j = 0; j < 8; j++) {
        float angle = float(j) * M_PI_F * .25f;
        float2 offset = step * float2(cos(angle), sin(angle));
        float3 near = float3(source.sample(volumeClamp, uv + offset * radius, level(0)).rgb);
        float3 mid = float3(source.sample(volumeClamp, uv + offset * 3.1f, level(0)).rgb);
        float3 far = float3(source.sample(volumeClamp, uv + offset * 7.4f, level(0)).rgb);
        scatter += near;
        glow += max(mid - .87f, 0.f) + max(far - 1.f, 0.f) * .31f;
    }
    float3 filtered = base * .22f + scatter * .0975f + glow * .0029f;
    filtered.b += .105f * (float(source.sample(volumeClamp, uv + axis * step * 1.2f, level(0)).b) - base.b);
    filtered.r += .12f * (float(source.sample(volumeClamp, uv - axis * step * 1.2f, level(0)).r) - base.r);
    float t = float(index % 900);
    float grain = hash12(float2(pixel) + float2(t * 13.764, 7.4 * t)) - .5f;
    float3 display = powr(saturate(filtered), float3(1.f / 2.2f));
    display = display * 1.017f - .008f;
    display += grain * (.009f + .024f * sm(.598, .96, uv.y));
    output.write(float4(display, 1), pixel);
}
