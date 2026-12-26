"""Thin, removable surface frost based on the last quiet frames before ignition."""


def s26_ice(parent):
    layer = node("s26-frost", parent)

    # Roll the uneven edges back into the hull on both sides. Keep
    # the raceway, pipe clips and steel sockets proud of the ice.
    def skin_point(a, t):
        lower = 7.25 + 0.047 * sin(13 * a) + 0.032 * cos(39 * a) + 0.019 * sin(95 * a)
        lower -= 0.128 * max(0, sin(23 * a + 0.43)) ** 12 + 0.073 * max(0, cos(43 * a + 0.3)) ** 6
        upper = 9.37 + 0.069 * sin(7 * a + 0.73) + 0.044 * cos(31 * a) + 0.031 * sin(93 * a + 1.53)
        z = (1 - t) * lower + t * upper
        noise = 0.0022 * cos(47 * a + 5 * t) + 0.0016 * sin(123 * a - 9 * t) + 0.0008 * sin(211 * a + 17 * t)
        depth = 0.022 + noise - 0.031 * abs(2 * t - 1) ** 65
        return radial(a, 4.5 + depth, z)

    s = skin()
    angles = circle(0, tau, 512)[:-1]
    levels = (
        0,
        0.003,
        0.009,
        0.02,
        0.056,
        0.119,
        0.213,
        0.319,
        0.417,
        0.523,
        0.631,
        0.705,
        0.799,
        0.868,
        0.932,
        0.974,
        0.989,
        0.997,
        1,
    )
    rows = [[skin_point(a, t) for a in angles] for t in levels]
    # The thin grey margins follow the uneven rim, unlike a flat decal.
    loft(s, "s26-haze-ice", rows[:3])
    loft(s, "s26-frost", rows[2:-2])
    loft(s, "s26-haze-ice", rows[-3:])
    finish(s, "s26-lower-frost", layer)

    # The bright trace near the tip is visible in the pre-burn clip. Its
    # extent around the obscured side of the nose is an estimate.
    s = skin()

    def crown(a, t):
        z = 48.36 + 0.073 * t + 0.006 * sin(23 * a) + 0.004 * cos(49 * a + t)
        return radial(a, s26_radius(z) + 0.015 - 0.022 * t**8, z)

    loft(
        s,
        "s26-frost",
        [
            [crown(a, t) for a in circle(0, tau, 192)[:-1]]
            for t in (-1, -0.887, -0.725, -0.397, 0, 0.521, 0.777, 0.916, 1)
        ],
    )
    finish(s, "s26-tip-trace", layer)


def ship26_static_fire(root):
    # Keep mounting heights in the same coordinates as the photo checks.
    barrel = node("s26-barrel", root)
    s26_hull(barrel)
    s26_nose(node("s26-nose", root))
    s26_skirt(node("s26-skirt", root))
    fittings = node("s26-fittings", root)
    s26_raceway(fittings)
    s26_rack(fittings)
    s26_witnesses(fittings)
    s26_ice(root)
