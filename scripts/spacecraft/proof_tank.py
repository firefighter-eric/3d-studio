"""Exterior detailing for the short Boca Chica proof articles."""

finishes.update(
    {
        "test-orange": ("ed744e", 0.04, 0.54),
        "test-pink": ("e55573", 0.11, 0.581),
        "test-black": ("28282d", 0.501, 0.422),
        "test-blue": ("154382", 0.397, 0.36),
        "test-alloy": ("c3c3c4", 0.832, 0.279),
        "test-rolled": ("c5c4bd", 0.819, 0.247),
        "test-weld": ("8a8781", 0.809, 0.351),
        "test-tack": ("79756f", 0.726, 0.376),
        "test-grey": ("a3a4aa", 0.802, 0.291),
        "test-shade": ("7a7770", 0.71, 0.412),
        "stand-edge": ("3f4145", 0.657, 0.358),
    }
)


def proof_wall(parent, prefix, stations, joints, rows=0):
    """Outside of each piece of rolled stock with a narrow heated strip on each side of the weld."""
    s = skin()
    for i in range(len(stations) - 1):
        low = stations[i]
        high = stations[i + 1]
        key = "test-rolled" if i % 3 == 0 else "test-alloy"

        def sheet(t, a):
            drop = 0.009 * (1 - t) ** 6 + 0.005 * t**5
            roll = 0.005 * (cos(12 * a + t + i) + 0.8 * sin(6 * a - 2 * t + i) + 0.488 * sin(27 * a - 3 * t))
            return radial(a, 4.5 - drop + roll * sin(pi * t), low + (high - low) * t)

        loft(
            s,
            key,
            [
                [sheet(t, a) for a in circle(0, tau, 192)[:-1]]
                for t in (0, 0.009, 0.027, 0.088, 0.242, 0.469, 0.725, 0.889, 0.976, 0.991, 1)
            ],
        )
        a = joints[i]
        band(s, "test-weld", 4.508, (low + high) / 2, high - low, 3, (a - 0.0019, a + 0.0019))
        for j in range(int((high - low) * 8)):
            bolt(s, "test-tack", a, 4.487, low + 0.067 + 0.122 * j, 0.015, 0.032, 0.042, n=6)
        if i:
            band(s, "test-grey", 4.503, low - 0.026, 0.029, 192)
            ring(s, "test-weld", 4.497, low, 0.017, 192)
            ring(s, "test-alloy", 4.494, low + 0.024, 0.013, 192)
    finish(s, prefix + "-sheets", parent)
    if not rows:
        return
    group = node(prefix + "-spots", parent)
    s = skin()
    for i in range(8):
        a = tau * (i + 0.38) / 192
        for j in range(rows):
            z = stations[0] + 0.093 + 0.078 * j
            bolt(s, "test-tack", a, 4.486, z, 0.014 if j % 5 else 0.018, 0.029, n=7)
        for h in (0.154, 1.761, 1.893):
            bolt(s, "test-weld", a, 4.49, h + stations[0], 0.018, 0.027, 0.04, n=6)
    row = finish(s, prefix + "-spot-sector-1", group)
    for i in range(1, 24):
        linked(row, group, prefix + "-spot-sector-" + str(i + 1)).rotation_euler.z = tau * i / 24


def test_plate(s, a, h, edge=0.97):
    # Slightly proud of the cylindrical sheet, with a continuous visible gasket.
    for r, key, size, depth in (
        (4.504, "test-weld", edge + 0.068, 0.112),
        (4.564, "seal", edge, 0.027),
        (4.594, "test-alloy", edge - 0.046, 0.054),
    ):
        plate(s, key, a, r, h, size, size, depth, 0.013)
    for d in (-1, 1):
        for j in range(10):
            x = (0.405 - j * 0.09) * edge
            for u, v in ((x, d * 0.449 * edge), (d * 0.449 * edge, x)):
                bolt(s, "titanium", a, 4.603, h + v, 0.032, 0.035, u, n=12)
                bolt(s, "bell-alloy", a, 4.634, h + v, 0.021, 0.029, u, n=6)


def crown_valve(parent, prefix, at):
    s = skin()
    for key, r, low, high in (
        ("steel", 0.145, -0.027, 0.061),
        ("bell-alloy", 0.061, 0.055, 0.802),
        ("titanium", 0.101, 0.212, 0.575),
        ("test-alloy", 0.097, 0.631, 0.81),
    ):
        drum(s, key, r, low, high, 48, bevel=0.006)
    for level in (0.187, 0.561, 0.732):
        drum(s, "steel", 0.135, level - 0.018, level + 0.024, 44, bevel=0.004)
        ring(s, "titanium", 0.114, level - 0.025, 0.012, 44)
        for i in range(10):
            drum(s, "bell-alloy", 0.012, level - 0.024, level + 0.035, 6, radial(tau * i / 10, 0.113, 0))
    rod(s, "test-weld", (-0.792, 0, 0.401), (0.083, 0, 0.401), 0.037, 28)
    for x, r, w in (
        (-0.55, 0.094, 0.031),
        (-0.624, 0.146, 0.131),
        (-0.716, 0.185, 0.084),
        (-0.816, 0.147, 0.119),
        (-0.933, 0.082, 0.153),
    ):
        rod(s, "test-blue", (x - w * 0.53, 0, 0.401), (x + w * 0.53, 0, 0.401), r, 42)
    for j in range(12):
        a = tau * j / 12
        y = 0.156 * cos(a)
        z = 0.401 + 0.156 * sin(a)
        rod(s, "navy", (-0.78, y, z), (-0.657, y, z), 0.017, 8)
    for j in range(6):
        box(s, "navy", (-0.618 - 0.011 * j, 0, 0.401), (0.016, 0.282, 0.26), bevel=0.007)
    for i in range(2):
        x = -0.992 + 0.22 * i
        pipe(
            s,
            "seal",
            [
                (x, 0, 0.382),
                (x, -0.08, 0.218),
                (x - 0.02, -0.07, 0.077),
                (x + 0.121, 0.02, -0.111),
                (x + 0.298, 0.02, -0.15),
            ],
            0.011,
            8,
        )
    for i in (-1, 1):
        rod(s, "test-grey", (0, 0, 0.222), (0.227, 0.208 * i, -0.051), 0.021)
    finish(s, prefix + "-vent", parent, at, actuators=1)


def proof_frame(root, offset=0, cleats=True):
    stand = node("test-stand", root, az=offset)
    s = skin()
    for low, high in ((0, 0.269), (4.029, 4.38)):
        for z in (low, high - 0.035):
            turn(
                s,
                "stand-edge",
                [(4.699, z), (4.699, z + 0.035), (4.187, z + 0.035), (4.187, z), (4.699, z)],
                180,
                smooth=False,
            )
        turn(
            s,
            "test-black",
            [
                (4.533, low + 0.031),
                (4.533, high - 0.031),
                (4.482, high - 0.031),
                (4.482, low + 0.031),
                (4.533, low + 0.031),
            ],
            180,
            smooth=False,
        )
    finish(s, "stand-steel-rims", stand)
    s = skin()
    plate(s, "test-black", 0, 4.4, 2.16, 0.381, 3.907, 0.344, 0.018)
    for z in (0.313, 3.976):
        plate(s, "stand-edge", 0, 4.433, z, 0.511, 0.128, 0.44, 0.018)
        for d in (-1, 1):
            bolt(s, "bell-alloy", 0, 4.645, z, 0.031, 0.048, d * 0.166)
    for k in range(6):
        a = tau * k / 48
        plate(s, "test-black", a, 4.404, 4.211, 0.037, 0.342, 0.436, 0.006)
        for j in (-1, 1):
            drum(s, "titanium", 0.021, 4.344, 4.403, 6, radial(a, 4.615, 0, 0.06 * j))
    leg = finish(s, "frame-post-1", stand)
    for i in range(1, 8):
        linked(leg, stand, "frame-post-" + str(i + 1)).rotation_euler.z = tau * i / 8
    s = skin()
    for a in (0, pi / 8, pi / 4, pi, 9 * pi / 8, 5 * pi / 4) if cleats else ():
        for d in (-1, 1):
            brace(
                s,
                "stand-edge",
                radial(a, 4.61, 4.331),
                radial(a, 4.638, 4.736, d * 0.121),
                0.042,
                0.044,
                a,
                0.009,
            )
    for i in (0, 2, 4, 6):
        a = i * pi / 4
        for d in (-1, 1):
            b = a + (1 + d) * pi / 8
            start = radial(b, 4.369, 3.955, -d * 0.204)
            end = radial(a + pi / 8, 4.239, 0.28, d * 0.172)
            brace(s, "test-black", start, end, 0.316, 0.323, b - 0.178 * d, 0.014)
            brace(
                s,
                "stand-edge",
                radial(b, 4.369, 3.973, -d * 0.196),
                radial(b - d * 0.091, 4.337, 3.559),
                0.371,
                0.376,
                b - 0.178 * d,
                0.018,
            )
        plate(s, "stand-edge", a + pi / 8, 4.243, 0.303, 0.598, 0.183, 0.57, 0.022)
    finish(s, "frame-diagonals", stand)
    return stand
