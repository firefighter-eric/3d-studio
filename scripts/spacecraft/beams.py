"""Common steelwork for the Flight 16 Starbase set. Metres, +Z up, pad toward -Y."""

finishes.update(
    {
        "sb-primer": ("515660", 0.58, 0.446),
        "sb-rail": ("92979f", 0.682, 0.331),
        "sb-shadow": ("292d34", 0.472, 0.535),
        "sb-flange": ("434850", 0.65, 0.401),
        "sb-shoe": ("666975", 0.611, 0.418),
        "sb-warm": ("837e78", 0.498, 0.537),
        "sb-ivory": ("dedfda", 0.385, 0.476),
        "sb-clay": ("a2968d", 0.041, 0.813),
        "sb-concrete": ("b1a99d", 0.015, 0.84),
        "sb-base": ("8a867e", 0.016, 0.887),
        "sb-expansion": ("615e59", 0.07, 0.723),
        "sb-cable": ("41434a", 0.43, 0.41),
        "sb-zinc": ("acb1b4", 0.589, 0.395),
        "sb-cap": ("c3c6c6", 0.672, 0.346),
        "sb-yellow": ("d49a37", 0.38, 0.418),
        "sb-red": ("e03a24", 0.27, 0.29),
        "sb-orange": ("c36231", 0.51, 0.406),
        "sb-rust": ("775447", 0.436, 0.637),
        "sb-black": ("29282a", 0.195, 0.597),
        "sb-glass": ("3b5159", 0.53, 0.158),
    }
)


def sb_link(src, parent, stem, index, at, az=0):
    copy = linked(src, parent, stem + f"-{index:02d}")
    copy.location = at
    copy.rotation_euler.z = az
    return copy


def sb_line(s, key, p, q, w, d=None, flanged=False):
    # Keep the web vertical on a sloped span. Each segment has its own
    # transverse cut at the end, even on very short diagonal gussets.
    p = Vector(p)
    q = Vector(q)
    dv = (q - p).normalized()
    a = Vector((-dv.y, dv.x, 0))
    a = a.normalized() if a.length > 0.0001 else Vector((1, 0, 0))
    b = dv.cross(a)
    w *= 0.5
    h = d * 0.5 if d else w
    if flanged:
        shape = [
            (-1, -1),
            (1, -1),
            (1, -0.823),
            (0.096, -0.823),
            (0.096, 0.823),
            (1, 0.823),
            (1, 1),
            (-1, 1),
            (-1, 0.823),
            (-0.096, 0.823),
            (-0.096, -0.823),
            (-1, -0.823),
        ]
    else:
        shape = [(-0.9, -1), (0.9, -1), (1, -0.9), (1, 0.9), (0.9, 1), (-0.9, 1), (-1, 0.9), (-1, -0.9)]
    offsets = [u * w * a + v * h * b for u, v in shape]
    loft(s, key, [[tuple(t + step) for step in offsets] for t in (p, q)], caps=True, smooth=False)


def sb_guard(s, p, q, gap=1.72, high=1.094, key="sb-rail"):
    a, b = Vector(p), Vector(q)
    n = max(1, round((b - a).length / gap))
    for i in range(n + 1):
        t = a.lerp(b, i / n)
        rod(s, key, t, t + Vector((0, 0, high)), 0.024, 7)
    for h in (0.492, high):
        t = Vector((0, 0, h))
        rod(s, key, a + t, b + t, 0.029, 8)
    z = Vector((0, 0, 0.079))
    sb_line(s, "sb-primer", a + z, b + z, 0.034, 0.139)
