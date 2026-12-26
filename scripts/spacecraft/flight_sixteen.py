"""Flight 16 shared exterior treatments. Coordinates are in metres.

Keep the launch configuration as the portable GLB default. Optional inspection
transforms are local, absolute and already converted to the glTF coordinate basis.
"""

finishes.update(
    {
        "f16-rime": ("ebece9", 0.048, 0.762),
        "f16-fogged-steel": ("c5c9ca", 0.446, 0.592),
        "f16-thin-ice": ("d7dbdc", 0.162, 0.681),
        "f16-dressed-steel": ("d1cfca", 0.826, 0.244),
        "f16-blue-steel": ("90959c", 0.863, 0.298),
        "f16-tack": ("948274", 0.734, 0.431),
        "f16-heat": ("736154", 0.721, 0.477),
        "f16-graphite": ("39383b", 0.478, 0.505),
        "f16-edge": ("b6a795", 0.807, 0.337),
        "f16-painted": ("e6e1d7", 0.279, 0.45),
    }
)


def flight16_repeat(parent, label, source, count, start=0, **properties):
    """A linked ring of repeating editable bays, positioned about the stage axis."""
    group = node(label, parent, count=count, **properties)
    part = finish(source, label + "-01", group, az=start)
    for i in range(1, count):
        copy = linked(part, group, f"{label}-{i + 1:02d}")
        copy.rotation_euler.z = start + tau * i / count
    return group


def flight16_frost(parent, name, lower, upper, seed, arc=None, radius=4.524, width=0.21):
    # Both free edges are irregular. Avoid a coplanar white cylinder over
    # the steel by curling the shallow rims inside the rolled skin.
    s = skin()
    angles = circle(*(arc or (0, tau)), 384)
    if not arc:
        angles.pop()

    def point(a, z, t, delta):
        x = a + seed
        scallop = (
            0.46 * sin(x * 12) + 0.23 * sin(x * 45 + z) + 0.19 * cos(x * 83) - 0.5 * max(0, sin(34 * x)) ** 12
        )
        y = z + delta + width * scallop
        r = radius + 0.0022 * cos(49 * x + 4 * t) + 0.0014 * sin(108 * x + 13 * t)
        return radial(a, r, y)

    def edge(z, d):
        rows = []
        for t, dr in ((0, -0.054), (0.012, -0.004), (0.078, 0.001), (0.235, 0)):
            row = []
            for a in angles:
                x, y, h = point(a, z, t, t * d)
                row.append((x + dr * sin(a), y - dr * cos(a), h))
            rows.append(row)
        return rows

    lo = edge(lower, 1)
    hi = edge(upper, -1)[::-1]
    for rim in (lo, hi):
        loft(s, "f16-fogged-steel", rim[:2], closed=not arc)
        loft(s, "f16-thin-ice", rim[1:], closed=not arc)
    count = max(2, round((upper - lower) / 1.3))
    centre = [
        [point(a, z, i / count, 0) for a in angles]
        for i, z in enumerate(circle(lower + 0.235, upper - 0.235, count)[1:-1], 1)
    ]
    loft(s, "f16-rime", [lo[-1], *centre, hi[0]], closed=not arc)
    finish(s, name, parent)
