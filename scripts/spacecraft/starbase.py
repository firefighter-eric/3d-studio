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


def sb_steps(s, start, end, width, count):
    p, q = Vector(start), Vector(end)
    delta = (q - p) / count
    d = Vector((delta.x, delta.y, 0)).normalized()
    side = Vector((-d.y, d.x, 0)) * (width * 0.5)
    for i in range(count):
        t = p + (i + 0.5) * delta
        sb_line(s, "sb-rail", t - side, t + side, Vector((delta.x, delta.y, 0)).length + 0.018, 0.057)
        a = t - 0.119 * d + Vector((0, 0, 0.028))
        sb_line(s, "sb-zinc", a - side, a + side, 0.029, 0.014)
    for u in (1, -1):
        a = p + u * side
        b = q + u * side
        sb_line(s, "sb-flange", a, b, 0.117, 0.251, True)
        sb_guard(s, a, b, 1.615, 1.032)


def sb_walk(s, x, y, z, w, d, guard="", grate=True):
    # Top of gratings is the reference plane. Open structure reads through
    # the deck from the cameras under the tower and underneath the carrier.
    x1, x2 = x - w / 2, x + w / 2
    y1, y2 = y - d / 2, y + d / 2
    corners = [(x1, y1, z), (x2, y1, z), (x2, y2, z), (x1, y2, z)]
    for i, t in enumerate("frbl"):
        p, q = corners[i], corners[(i + 1) % 4]
        if t in guard:
            sb_guard(s, p, q)
        dz = Vector((0, 0, 0.102))
        sb_line(s, "sb-primer", Vector(p) - dz, Vector(q) - dz, 0.137, 0.207, True)
    if not grate:
        box(s, "sb-shoe", (x, y, z - 0.037), (w, d, 0.074))
        return
    for u in circle(x1, x2, max(2, round(w / 0.156)))[1:-1]:
        box(s, "sb-rail", (u, y, z - 0.032), (0.052, d, 0.063))
    for t in circle(y1, y2, max(2, round(d / 0.368)))[1:-1]:
        box(s, "sb-warm", (x, t, z - 0.074), (w, 0.044, 0.045))


def sb_bolts(s, p, q, n, r=0.035, depth=0.032, key="sb-cap"):
    for i in range(n):
        x, y, z = Vector(p).lerp(Vector(q), i / max(n - 1, 1))
        drum(s, "sb-flange", r * 1.347, z - 0.007, z + 0.011, 10, (x, y, 0))
        drum(s, key, r, z + 0.009, z + depth, 6, (x, y, 0))


def sb_box_joint(s, x, y, z, w, d, h):
    box(s, "sb-flange", (x, y, z), (w, d, h), bevel=0.014)
    for u in (-1, 1):
        y1 = y + u * (d * 0.5 - 0.104)
        sb_bolts(
            s,
            (x - w * 0.5 + 0.115, y1, z + h / 2),
            (x + w * 0.5 - 0.115, y1, z + h / 2),
            max(2, round(w / 0.31)),
        )


def sb_ladder(s, x, y, z, h, width=0.581, caged=True):
    for d in (-1, 1):
        box(s, "sb-rail", (x + d * 0.5 * width, y, z + h / 2), (0.06, 0.074, h))
    for a in circle(z, z + h, max(1, round(h / 0.304))):
        rod(s, "sb-zinc", (x - width / 2, y, a), (x + width / 2, y, a), 0.017, 8)
    if caged:
        for v in circle(z + 0.419, z + h - 0.146, max(1, round(h / 1.5))):
            ring(s, "sb-rail", width * 0.709, v, 0.019, 27, 6, (x, y - 0.158, 0), (-1.916, 1.916))
        for t in (-1.636, -0.819, 0, 0.819, 1.636):
            a, b, _ = radial(t, width * 0.709, 0)
            rod(
                s,
                "sb-rail",
                (x + a, y - 0.158 + b, z + 0.417),
                (x + a, y - 0.158 + b, z + h - 0.145),
                0.014,
                6,
            )
