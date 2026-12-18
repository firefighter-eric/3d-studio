"""SN7.2 in January 2021. The split follows the circumferential weld seen during assembly."""

finishes.update(
    {
        "thin-bright": ("cfceca", 0.841, 0.258),
        "thin-satin": ("c8c8c6", 0.808, 0.316),
        "thin-haze": ("bdbdc1", 0.831, 0.32),
        "inside-stock": ("626366", 0.756, 0.503),
        "rail": ("c25e45", 0.23, 0.458),
        "witness-blue": ("27528d", 0.239, 0.578),
        "ladder-grip": ("343538", 0.17, 0.736),
    }
)


def port_course(root):
    """Unroll the service belt around the hole. Both skins terminate on the same rounded reveal."""
    s = skin()
    a, z = -0.629, 6.895
    lo, hi = 5.985, 7.805
    edges = (a + 0.91 / 4.5, a + tau - 0.91 / 4.5)
    turn(s, "thin-satin", [(4.5, lo), (4.5, hi)], 288, arc=edges)
    turn(s, "inside-stock", [(4.472, hi), (4.472, lo)], 288, arc=edges)

    def trace(size, r, flat=0):
        path = []
        for b in circle(-pi / 4, 7 * pi / 4, 128)[:-1]:
            scale = max(abs(cos(b)), abs(sin(b))) if flat == 4 else 1
            if flat == 8:
                scale = max(abs(cos(b)), abs(sin(b)), abs(cos(b - pi / 4)), abs(sin(b - pi / 4)))
            u, v = cos(b) * size / scale, sin(b) * size / scale
            path.append(radial(a + u / 4.5, r, z + v))
        return path

    loft(s, "thin-satin", [trace(0.91, 4.5, 4), trace(0.788, 4.5, 8), trace(0.731, 4.5)])
    loft(s, "test-weld", [trace(0.731, 4.5), trace(0.706, 4.512), trace(0.681, 4.508)])
    loft(
        s,
        "thin-bright",
        [trace(0.681, 4.508), trace(0.627, 4.523, 8), trace(0.593, 4.524), trace(0.565, 4.53)],
    )
    loft(
        s,
        "test-alloy",
        [
            trace(0.565, 4.53),
            trace(0.557, 4.552),
            trace(0.54, 4.555),
            trace(0.509, 4.551),
            trace(0.486, 4.543),
        ],
    )
    loft(s, "test-weld", [trace(0.486, 4.543), trace(0.449, 4.544), trace(0.44, 4.559)])
    loft(
        s,
        "thin-bright",
        [
            trace(0.44, 4.559),
            trace(0.433, 4.582),
            trace(0.414, 4.59),
            trace(0.339, 4.59),
            trace(0.329, 4.581),
        ],
    )
    loft(s, "test-grey", [trace(0.329, 4.581), trace(0.326, 4.571), trace(0.326, 4.422), trace(0.338, 4.411)])
    loft(
        s,
        "inside-stock",
        [
            trace(0.338, 4.411),
            trace(0.472, 4.411),
            trace(0.498, 4.472),
            trace(0.684, 4.472),
            trace(0.91, 4.472, 4),
        ],
    )
    for i in range(36):
        b = tau * (i + 0.5) / 36
        u, v = 0.381 * cos(b), 0.381 * sin(b)
        t = a + u / 4.5
        bolt(s, "test-weld", t, 4.583, z + v, 0.013, 0.009, n=14)
        bolt(s, "thin-satin", t, 4.59, z + v, 0.007, 0.006, n=8)
    for d in (-1, 1):
        for j in range(-5, 6):
            y = 0.125 * j
            t = a + d * (0.752 - 0.076 * max(0, abs(j) - 2)) / 4.5
            plate(s, "test-shade", t, 4.517, z + y, 0.206, 0.026, 0.05, 0.007)
            plate(s, "test-alloy", t, 4.554, z + y, 0.195, 0.036, 0.048, 0.005)
            for x in (-0.074, 0.074):
                bolt(s, "test-grey", t, 4.566, z + y, 0.022, 0.019, x, n=10)
                bolt(s, "test-weld", t, 4.579, z + y, 0.012, 0.016, x)
        for j in range(-2, 3):
            t = a + j * 0.033
            plate(s, "test-weld", t, 4.503, z + 0.693 * d, 0.109, 0.027, 0.033, 0.009)
        for k in range(14):
            t = a + d * 0.204
            bolt(s, "test-weld", t, 4.491, 6.094 + 0.118 * k, 0.012, 0.019, n=8)
    finish(s, "sn72-opening", root)

    s = skin()

    def rail(t, x):
        return radial(a, 4.178 - 1.189 * t, 6.815 - 3.327 * t, x - 0.277)

    for d in (-1, 1):
        x = 0.179 * d
        brace(s, "rail", rail(0, x), rail(1, x), 0.057, 0.081, a, 0.009)
        for t in (0, 0.99):
            brace(s, "ladder-grip", rail(t - 0.003, x), rail(t + 0.013, x), 0.067, 0.089, a, 0.012)
        rod(s, "titanium", rail(0.127, x), radial(a, 4.476, 6.384, x - 0.277), 0.013)
    for i in range(11):
        t = 0.061 + i * 0.086
        rod(s, "brushed-aluminium", rail(t, -0.179), rail(t, 0.179), 0.018, 20)
        for d in (-1, 1):
            rod(s, "test-tack", rail(t, 0.205 * d), rail(t, 0.216 * d), 0.013, 6)
    finish(s, "sn72-access-ladder", root)


def fluted_band(lower):
    s = skin()
    for h in (4.103, 5.603, 5.818):
        ring(s, "test-weld", 4.506, h, 0.014, 240)
    for j in range(16):
        a = tau * j / 16 + 0.270
        for d in (-1, 1):
            t = a + d * 0.022
            plate(s, "test-grey", t, 4.503, 6.135, 0.129, 0.082, 0.029, 0.005)
            for x in (-0.047, 0.047):
                bolt(s, "test-weld", t, 4.511, 6.137, 0.011, 0.019, x)
            plate(s, "thin-bright", t, 4.548, 6.164, 0.123, 0.017, 0.098, 0.005)
    finish(s, "sn72-skirt-edges", lower)
    s = skin()
    # Formed channel with rounded returns and narrow feet spot-welded to the band.
    section = [
        (-0.056, 4.494),
        (-0.056, 4.52),
        (-0.031, 4.52),
        (-0.029, 4.523),
        (-0.024, 4.572),
        (-0.021, 4.58),
        (-0.017, 4.583),
        (0.018, 4.583),
        (0.022, 4.58),
        (0.024, 4.576),
        (0.029, 4.524),
        (0.032, 4.52),
        (0.056, 4.52),
        (0.056, 4.494),
    ]
    loft(
        s,
        "thin-bright",
        [
            [(x * f, -r, z) for x, r in section]
            for f, z in ((0.955, 4.085), (1, 4.092), (1, 5.545), (0.955, 5.552))
        ],
        smooth=False,
        caps=True,
    )
    for j in range(18):
        for d in (-1, 1):
            z = 4.137 + 0.0798 * j
            bolt(s, "test-tack", 0, 4.515, z, 0.008, 0.009, 0.044 * d, 8)
            bolt(s, "thin-satin", 0, 4.523, z, 0.005, 0.003, 0.044 * d, 6)
    for k in range(3):
        bolt(s, "test-weld", 0, 4.487, 5.598 + 0.091 * k, 0.012, 0.024, n=7)
    group = node("sn72-flutes", lower)
    flute = finish(s, "sn72-flute-1", group, az=0.0092)
    for j in range(1, 240):
        linked(flute, group, "sn72-flute-" + str(j + 1)).rotation_euler.z = 0.0092 + j * tau / 240


def sn72_bottom(lower):
    s = skin()
    bowl = [
        (0.92, 1.997),
        (1.012, 2.018),
        (1.157, 2.081),
        (1.55, 2.351),
        (2.265, 2.892),
        (3.028, 3.495),
        (3.447, 3.843),
        (3.936, 4.358),
        (4.231, 4.864),
        (4.473, 5.308),
    ]
    turn(s, "test-weld", bowl, 240)
    turn(s, "inside-stock", [(r, z + 0.046) for r, z in bowl][::-1] + [(0, 2.044)], 192)
    turn(s, "inside-stock", [(4.47, 5.998), (4.47, 4.109), (4.492, 4.08), (4.504, 4.08)], 240)
    for r, z in [bowl[i] for i in (1, 4, 7)]:
        ring(s, "test-shade", r, z, 0.015, 192)
    drum(s, "test-grey", 0.966, 1.963, 2.024, 128, bevel=0.012)
    drum(s, "test-tack", 0.86, 1.939, 1.969, 128, bevel=0.007)
    for i in range(36):
        drum(s, "titanium", 0.022, 1.933, 1.965, 6, radial(i * tau / 36, 0.918, 0))
    for a in (-0.783, 0.421, 1.971):
        p = radial(a, 0.716, 0)
        drum(s, "steel", 0.102, 1.855, 1.952, 48, p, 0.008)
        drum(s, "test-grey", 0.151, 1.829, 1.867, 48, p, 0.01)
        ring(s, "test-weld", 0.119, 1.829, 0.009, 48, 8, p)
    finish(s, "sn72-cone", lower)
    group = node("sn72-radials", lower)
    s = skin()
    for d in (-1, 1):
        tube(s, "test-weld", [radial(0, r, z - 0.009, d * 0.062) for r, z in bowl], 0.011, 9)
    # Follow the underside of the conical pressing, including the change of slope at the shoulder.
    for key, coords in [
        ("test-grey", [(-0.061, -0.023), (-0.061, 0.004), (0.061, 0.004), (0.061, -0.023)]),
        ("test-shade", [(-0.016, -0.092), (-0.016, -0.011), (0.016, -0.011), (0.016, -0.092)]),
        ("test-alloy", [(-0.041, -0.105), (-0.041, -0.086), (0.041, -0.086), (0.041, -0.105)]),
    ]:
        loft(
            s, key, [[(x, -r, z + y) for x, y in coords[::-1]] for r, z in bowl[1:]], smooth=False, caps=True
        )
    for k in range(20):
        r = 1.195 + 0.118 * k
        z = 2.112 + (r - 1.195) * 0.738 + 0.068 * max(0, r - 2.24)
        for d in (-1, 1):
            drum(s, "test-tack", 0.011, z - 0.061, z + 0.022, 7, (d * 0.044, -r, 0))
    strap = finish(s, "sn72-radial-1", group, az=0.055)
    for j in range(1, 24):
        linked(strap, group, "sn72-radial-" + str(j + 1)).rotation_euler.z = 0.055 + tau * j / 24


def sn72_hoop(s, a, r, z):
    """Open eye, raked outwards from the dome."""
    n = Vector(radial(a, 0.599, 0.801))
    t = Vector(radial(a, 0.801, -0.599))
    u = Vector(radial(a, 0, 0, 1))
    origin = Vector(radial(a, r, z))

    def pt(x, y, h):
        return tuple(origin + x * t + y * u + h * n)

    axis = circle(0, tau, 28)[:-1]
    loft(
        s,
        "test-grey",
        [
            [pt(x, r * cos(phi), 0.092 + r * sin(phi)) for phi in axis]
            for x, r in (
                (-0.023, 0.044),
                (-0.023, 0.071),
                (-0.019, 0.076),
                (0.019, 0.076),
                (0.023, 0.071),
                (0.023, 0.044),
                (0.019, 0.041),
                (-0.019, 0.041),
                (-0.023, 0.044),
            )
        ],
        smooth=False,
    )
    for d in (-1, 1):
        brace(s, "test-weld", pt(0, 0.079 * d, -0.022), pt(0, 0.056 * d, 0.085), 0.04, 0.044, a, 0.004)
    brace(s, "test-alloy", pt(-0.08, 0, 0.003), pt(0.08, 0, 0.003), 0.212, 0.035, a, 0.006)


def sn72_top(upper):
    s = skin()
    lid = [
        (4.492, 9.688),
        (4.277, 9.765),
        (4.104, 9.924),
        (3.906, 10.158),
        (3.672, 10.365),
        (3.338, 10.593),
        (1.95, 11.595),
        (1.793, 11.691),
        (1.628, 11.841),
        (1.083, 12.112),
        (0.795, 12.19),
        (0.506, 12.237),
        (0.215, 12.277),
        (0, 12.28),
    ]
    for N, section, offset in ((24, lid[:6], 0.101), (12, lid[5:8], -0.175), (8, lid[7:], 0.109)):
        for j in range(N):
            a = offset + j * tau / N
            key = ("thin-bright", "thin-satin", "thin-bright", "thin-haze")[j % 4]
            if N == 8:
                key = ("test-grey", "test-rolled", "test-alloy", "test-rolled")[j % 4]
            turn(s, key, section, 240 // N, arc=(a, a + tau / N))
            tube(s, "test-weld", [radial(a, r + 0.003, z + 0.004) for r, z in section if r], 0.009, 8)
            if N == 12 and j % 3 == 0:
                for d in (-1, 1):
                    tube(
                        s,
                        "test-grey",
                        [radial(a, r + 0.004, z + 0.008, 0.064 * d) for r, z in section],
                        0.012,
                        8,
                    )
    for r, z in (lid[5], lid[7]):
        ring(s, "test-weld", r, z, 0.017, 240)
    for i in range(8):
        sn72_hoop(s, -0.208 + tau * i / 8, 2.361, 11.297)
        sn72_hoop(s, 0.171 + tau * i / 8, 3.586, 10.418)
    turn(s, "inside-stock", [(max(0, r - 0.021), z - 0.023) for r, z in lid][::-1], 192)
    turn(s, "inside-stock", [(4.471, 9.687), (4.47, 7.809)], 240)
    turn(s, "test-weld", [(4.48, 9.671), (4.49, 9.72), (4.465, 9.721), (4.253, 9.737)], 240)
    finish(s, "sn72-domed-crown", upper)
    group = node("sn72-belt", upper)
    s = skin()
    for j in range(18):
        a = j * tau / 432
        for d in (-1, 1):
            drum(
                s,
                "test-weld",
                0.016,
                10.564 + 0.029 * d,
                10.609 + 0.029 * d,
                8,
                radial(a, 3.342 - 0.039 * d, 0),
            )
    sector = finish(s, "sn72-belt-1", group)
    for j in range(1, 24):
        linked(sector, group, "sn72-belt-" + str(j + 1)).rotation_euler.z = tau * j / 24

    s = skin()
    p = (0.202, 0, 0)
    drum(s, "test-grey", 0.108, 12.231, 12.302, 64, p, 0.007)
    drum(s, "test-alloy", 0.054, 12.301, 12.553, 48, p, 0.004)
    drum(s, "thin-satin", 0.11, 12.528, 12.571, 64, p, 0.008)
    drum(s, "test-weld", 0.077, 12.57, 12.583, 48, p, 0.002)
    for i in range(8):
        at = radial(tau * i / 8, 0.091, 0)
        drum(s, "test-grey", 0.011, 12.552, 12.594, 6, (p[0] + at[0], at[1], 0))
    rod(s, "steel", (-0.126, -0.264, 12.24), (-0.149, -0.293, 12.369), 0.012)
    finish(s, "sn72-vent-stub", upper)


def seven_two(root):
    frame = proof_frame(root, 0.068, False)
    frame.scale.z = 4.08 / 4.38
    s = skin()
    for j in range(10):
        a = -0.429 + j * tau / 10
        plate(s, "test-weld", a, 4.588, 4.065, 0.098, 0.145, 0.16, 0.009)
        pipe(
            s,
            "test-orange",
            [
                radial(a, 4.62, 4.071, -0.044),
                radial(a, 4.743, 4.047, -0.039),
                radial(a, 4.755, 3.998),
                radial(a, 4.743, 4.047, 0.039),
                radial(a, 4.62, 4.071, 0.044),
            ],
            0.015,
            12,
        )
        bolt(s, "steel", a, 4.66, 4.106, 0.022, 0.024, n=6)
    finish(s, "sn72-lashing-eyes", frame)
    lower = node("sn72-lower", root)
    upper = node("sn72-upper", root)
    proof_wall(lower, "sn72-low", [4.08, 5.576, 5.985], [0.464, -1.146])
    proof_wall(upper, "sn72-high", [7.805, 8.585, 9.72], [-0.448, 0.46])
    s = skin()
    turn(s, "thin-bright", [(4.5, 7.805), (4.472, 7.805)], 240)
    for h in (5.985, 7.77):
        band(s, "test-grey", 4.509, h, 0.036, 240)
        ring(s, "test-weld", 4.504, h + 0.003, 0.011, 240)
    for x in (-0.456, 0.735, 1.582, 2.11):
        for j in range(6):
            bolt(s, "test-weld", x, 4.49, 7.099 + j * 0.122, 0.011, 0.016, n=6)
    for i in range(3):
        bolt(s, "witness-blue", 0.865, 4.491, 6.587 + 0.142 * i, 0.021, 0.015, n=9)
    plate(s, "ivory", 0.57, 4.5, 6.962, 0.129, 0.131, 0.008, 0.003)
    finish(s, "sn72-lower-edge", lower)
    s = skin()
    turn(s, "thin-bright", [(4.47, 7.809), (4.494, 7.809)], 240)
    ring(s, "test-weld", 4.491, 7.82, 0.013, 240)
    band(s, "test-weld", 4.516, 8.566, 0.056, 240)
    finish(s, "sn72-lift-edge", upper)
    port_course(lower)
    fluted_band(lower)
    sn72_bottom(lower)
    sn72_top(upper)
