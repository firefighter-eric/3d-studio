"""Access platforms, bolted joints and ladders. Load beams.py first."""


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
