"""Short Super Heavy test tank BN2.1. Removable fixture, side cover and fluted lower band."""

BN21_FLOOR = 7.97
BN21_TOP = 19.065


def bn21_disk(root):
    s = skin()

    # Build curved sectors around each real hole. The visible face is the underside.
    def pierced(a, inner, outer, r, cut, lo, hi):
        da = pi / 8
        at = radial(a, r, 0)

        def perimeter(z):
            out = [radial(a + t, outer, z) for t in circle(da, -da, 16)[:-1]]
            out.extend(radial(a - da, q, z) for q in circle(outer, inner, 16)[:-1])
            out.extend(radial(a + t, inner, z) for t in circle(-da, da, 16)[:-1])
            out.extend(radial(a + da, q, z) for q in circle(inner, outer, 16)[:-1])
            return out

        def rim(radius, z):
            return [
                radial(a, r + radius * sin(t), z, radius * cos(t))
                for t in circle(pi / 4, 9 * pi / 4, 64)[:-1]
            ]

        loft(
            s,
            "test-rolled" if r < 1.2 else "test-tack",
            [perimeter(lo), rim(cut + 0.031, lo), rim(cut + 0.009, lo)],
        )
        loft(
            s,
            "stand-edge",
            [rim(cut + 0.009, lo), rim(cut, lo + 0.012), rim(cut, hi - 0.012), rim(cut + 0.009, hi)],
        )
        loft(s, "test-grey", [rim(cut + 0.009, hi), rim(cut + 0.042, hi), perimeter(hi)])
        ring(s, "test-alloy", cut + 0.022, lo, 0.009, 48, 7, at)

    for i in range(8):
        a = tau * i / 8
        pierced(a, 1.363, 1.905, 1.65, 0.112, 8.001, 8.067)
        # Eight inner apertures sit slightly out of phase with the mounting pads.
        # The close photo shows one extra opening inboard of the fourth one.
        b = a - 0.1745
        pierced(b, 0.81, 1.363, 1.021, 0.081, 8.001, 8.067)
        if i == 3:
            pierced(b, 0.337, 0.81, 0.665, 0.081, 8.001, 8.067)
        else:
            turn(s, "test-rolled", [(0.337, 8.001), (0.81, 8.001)], 16, arc=(b - pi / 8, b + pi / 8))
            turn(s, "test-grey", [(0.81, 8.067), (0.337, 8.067)], 16, arc=(b - pi / 8, b + pi / 8))
        # Small turned lands around the centre and the inner openings.
        for k in range(3):
            ring(s, "test-alloy", 0.119 + k * 0.014, 8.001, 0.0034, 44, 6, radial(b, 1.021, 0))
        if i % 2 == 0:
            b = a + 0.283
            ring(s, "test-weld", 0.166, 8.001, 0.006, 56, 8, radial(b, 0.924, 0))
            for k in range(5):
                ring(s, "test-alloy", 0.152 - 0.025 * k, 8.001, 0.003, 48, 6, radial(b, 0.924, 0))
        # Outboard rectangular bosses straddle the larger holes with short four-hole end plates.
        for d in (-1, 1):
            plate(s, "test-rolled", a, 1.65, 7.975, 0.153, 0.078, 0.381, 0.016, d * 0.259)
            plate(s, "test-alloy", a, 1.65, 7.944, 0.148, 0.04, 0.303, 0.008, d * 0.259)
            for e in (-1, 1):
                pt = radial(a, 1.65 + e * 0.126, 0, d * 0.259)
                drum(s, "engine-alloy", 0.031, 7.907, 7.936, 16, pt, 0.003)
                drum(s, "test-grey", 0.019, 7.897, 7.909, 6, pt)
            plate(s, "test-rolled", a, 1.65 + d * 0.164, 7.983, 0.41, 0.071, 0.069, 0.012)
        # Shallow curved machined panels between the bosses.
        for j in (-1, 1):
            b = a + pi / 8 + j * 0.0915

            def recess(rx, ry, h):
                edge = []
                for m in range(4):
                    u = (1 if m in (0, 3) else -1) * (rx - 0.031)
                    v = (1 if m in (0, 1) else -1) * (ry - 0.031)
                    for t in circle(m * pi / 2, (m + 1) * pi / 2, 5):
                        r = 1.673 + v + 0.031 * sin(t)
                        edge.append(radial(b + (u + 0.031 * cos(t)) / 1.673, r, h))
                return edge

            loft(s, "test-weld", [recess(0.137, 0.212, 8.002), recess(0.133, 0.211, 7.99)])
            loft(
                s,
                "test-alloy",
                [recess(0.133, 0.211, 7.99), recess(0.125, 0.202, 7.984), recess(0.119, 0.196, 7.984)],
            )
            loft(
                s,
                "steel",
                [recess(0.119, 0.196, 7.984), recess(0.113, 0.19, 7.989), [radial(b, 1.673, 7.989)]],
            )
            for k in range(1, 4):
                loft(
                    s,
                    "test-rolled",
                    [
                        recess(0.115 - 0.017 * k, 0.19 - 0.025 * k, 7.988),
                        recess(0.111 - 0.017 * k, 0.184 - 0.025 * k, 7.987),
                    ],
                )
    # Interrupted annular cuts between the inner apertures, with ridged
    # tooling marks in the unoccupied parts of each quadrant.
    for k in range(4):
        a = k * pi / 2
        for r, angle, rad in ((1.207, 0, 0.148), (0.676, 0.214, 0.108)):
            b = a + angle
            for j in range(4):
                ring(s, "test-alloy", rad - 0.022 * j, 8 - 0.00042 * j, 0.0025, 52, 6, radial(b, r, 0))
        gaps = [radial(a + ang, 1.021, 0) for ang in (-0.1745, 0.6109, 1.3963)]
        if k == 1:
            gaps.append(radial(a + 0.6109, 0.665, 0))
        for j in range(6):
            for m in range(3):
                b = a + (0.257, 0.765, 1.139)[m]
                angle = (0.321, 0.199, 0.183)[m] - 0.023 * j
                ra = (0.951, 0.804, 1.121)[m]
                radius = (0.282, 0.29, 0.242)[m] - j * 0.032

                def flute(t, d):
                    z = 7.9991 - d * 0.27
                    v = ra + (radius + d) * cos(t)
                    u = (angle + d) * sin(t + 0.176 * sin(2 * t))
                    # Leave a crescent next to the aperture instead of crossing it.
                    if m == 0:
                        v += 0.081 * cos(2 * t + 0.418)
                        u += 0.076 * cos(t - 1.31)
                    elif m == 1:
                        v -= 0.083 * cos(2 * t - 1)
                    return radial(b + u, v, z)

                ts = circle(0, tau, 66)[:-1]
                row = [flute(t, 0) for t in ts]
                if all(
                    (point[0] - x) ** 2 + (point[1] - y) ** 2 > 0.112**2 for point in row for x, y, h in gaps
                ):
                    loft(s, "test-grey", [row, [flute(t, 0.005) for t in ts]])
    drum(s, "test-weld", 0.345, 7.978, 8.067, 80, bevel=0.011)
    box(s, "test-rolled", (0, 0, 7.955), (0.512, 0.274, 0.087), -0.059, 0.021)
    for j in (-1, 1):
        for k in (-1, 1):
            drum(s, "engine-alloy", 0.028, 7.891, 7.925, 8, radial(-0.059, 0.072 * j, 0, 0.193 * k))
    turn(
        s, "test-grey", [(1.892, 8.017), (1.919, 8.005), (1.938, 8.018), (1.942, 8.061), (1.907, 8.067)], 160
    )
    finish(s, "bn21-plate", root, perimeterHoles=8, innerHoles=9)
    s = skin()
    bowl = [
        (1.921, 8.038),
        (1.987, 8.097),
        (2.051, 8.158),
        (2.432, 8.273),
        (2.862, 8.459),
        (3.287, 8.691),
        (3.695, 9.007),
        (3.962, 9.269),
        (4.169, 9.614),
        (4.338, 9.937),
        (4.471, 10.37),
    ]
    turn(s, "test-shade", bowl, 192)
    for i in range(28):
        a = tau * i / 28
        tube(s, "test-weld", [radial(a, r, h - 0.009) for r, h in bowl], 0.014, 8)
    for z in (8.217, 9.532, 10.217):
        ring(s, "test-tack", 4.404, z, 0.07, 144, 9)
    finish(s, "bn21-lower-dome", root)


def bn21_side(root, tank):
    s = skin()
    z = 12.466
    a = -pi / 3
    lo, hi = 11.639, 13.424
    edges = (a + 1.071 / 4.5, a + tau - 1.071 / 4.5)
    turn(s, "test-rolled", [(4.5, lo), (4.5, hi)], 224, arc=edges)
    turn(s, "stand-edge", [(4.466, hi), (4.466, lo)], 176, arc=edges)

    def ring_path(rx, ry, d, wall=False):
        out = []
        for t in circle(0, tau, 128)[:-1]:
            h = hi - z if sin(t) > 0 else z - lo
            scale = max(abs(cos(t)), abs(sin(t))) if wall else 1
            u = rx * cos(t) / scale
            v = (h if wall else ry) * sin(t) / scale
            out.append(radial(a + u / 4.5, 4.5 + d, z + v))
        return out

    loft(
        s,
        "test-rolled",
        [ring_path(1.071, 1, 0, True), ring_path(0.923, 0.768, 0), ring_path(0.79, 0.644, 0.006)],
    )
    loft(
        s,
        "test-weld",
        [ring_path(0.79, 0.644, 0.006), ring_path(0.766, 0.628, 0.013), ring_path(0.741, 0.614, 0.008)],
    )
    loft(
        s,
        "test-alloy",
        [ring_path(0.741, 0.614, 0.008), ring_path(0.647, 0.527, 0.029), ring_path(0.611, 0.518, 0.039)],
    )
    loft(
        s,
        "test-grey",
        [ring_path(0.611, 0.518, 0.039), ring_path(0.585, 0.492, 0.079), ring_path(0.499, 0.406, 0.077)],
    )
    loft(
        s,
        "steel",
        [
            ring_path(0.499, 0.406, 0.077),
            ring_path(0.477, 0.392, 0.099),
            ring_path(0.419, 0.342, 0.099),
            ring_path(0.41, 0.329, 0.091),
        ],
    )
    loft(
        s,
        "titanium",
        [ring_path(0.41, 0.329, 0.091), ring_path(0.409, 0.328, -0.091), ring_path(0.564, 0.473, -0.112)],
    )
    loft(
        s,
        "stand-edge",
        [ring_path(0.564, 0.473, -0.112), ring_path(0.779, 0.622, -0.034), ring_path(1.071, 1, -0.034, True)],
    )
    for i in range(18):
        b = tau * i / 18
        u = 0.534 * cos(b)
        v = 0.442 * sin(b)
        bolt(s, "test-weld", a + u / 4.5, 4.555, z + v, 0.025, 0.03, n=14)
        bolt(s, "titanium", a + u / 4.5, 4.576, z + v, 0.019, 0.017, n=8)
    for d in (-1, 1):
        for i in range(7):
            x = (0.809 - 0.017 * (3 - i) ** 2) * d
            y = z + (3 - i) * 0.112
            plate(s, "test-weld", a + x / 4.5, 4.514, y, 0.263, 0.058, 0.055, 0.012)
            plate(s, "test-rolled", a + x / 4.5, 4.545, y, 0.231, 0.049, 0.036, 0.007)
        for i in range(4):
            b = (i - 1.5) * 0.284
            plate(
                s,
                "test-alloy",
                a + b / 4.5,
                4.524,
                z + d * (0.661 - 0.602 * b * b),
                0.127,
                0.034,
                0.034,
                0.005,
            )
    finish(s, "bn21-hatch", tank)
    # The transfer pictures show a lid. The earlier installation picture shows the opening.
    s = skin()
    loft(
        s,
        "test-rolled",
        [
            ring_path(0.469, 0.383, 0.107),
            ring_path(0.451, 0.37, 0.122),
            ring_path(0.313, 0.251, 0.122),
            ring_path(0.261, 0.221, 0.127),
            [radial(a, 4.627, z)],
        ],
    )
    loft(
        s,
        "test-grey",
        [[radial(a, 4.582, z)], ring_path(0.469, 0.383, 0.082), ring_path(0.469, 0.383, 0.107)],
    )
    for d in (-1, 1):
        b = a + d * 0.177 / 4.5
        pipe(
            s,
            "test-tack",
            [
                radial(b, 4.616, z - 0.095),
                radial(b, 4.67, z - 0.092),
                radial(b, 4.67, z + 0.092),
                radial(b, 4.616, z + 0.095),
            ],
            0.014,
            9,
        )
    finish(s, "bn21-cover", root)


def fluted_base(parent):
    group = node("bn21-ribs", parent)
    s = skin()
    # Each vertical channel has a folded lip, concave crown and angled termination.
    shape = [
        (-0.106, 4.491),
        (-0.086, 4.509),
        (-0.061, 4.569),
        (-0.049, 4.588),
        (0, 4.596),
        (0.049, 4.588),
        (0.061, 4.569),
        (0.086, 4.509),
        (0.106, 4.491),
    ]
    loft(
        s,
        "test-rolled",
        [
            [radial(0, 4.492 + (r - 4.492) * k, z, x) for x, r in shape]
            for z, k in (
                (7.977, 0.61),
                (7.999, 0.962),
                (8.051, 1),
                (9.596, 1),
                (9.688, 0.913),
                (9.738, 1),
                (10.479, 1),
                (10.534, 0.922),
                (10.572, 0.414),
                (10.593, 0.094),
            )
        ],
        closed=False,
        smooth=False,
    )
    for d in (-1, 1):
        rod(s, "test-weld", radial(0, 4.503, 8.062, d * 0.099), radial(0, 4.503, 10.543, d * 0.099), 0.011, 7)
        rod(
            s, "test-tack", radial(0, 4.506, 10.568, d * 0.099), radial(0, 4.513, 10.523, d * 0.041), 0.014, 7
        )
    for h in (8.064, 9.698, 10.473):
        bolt(s, "test-tack", 0, 4.558, h, 0.018, 0.043, n=9)
    item = finish(s, "bn21-rib", group)
    for i in range(1, 100):
        linked(item, group, "bn21-rib-" + str(i + 1)).rotation_euler.z = i * tau / 100


def bn21_cap(root):
    s = skin()
    for i in range(6):
        a = (i + 0.5) * tau / 6
        # The upper triangular ears are anchored at both corners.
        loft(
            s,
            "fixture-edge",
            [
                [radial(a, r, z, x * w) for x, r in [(1, 4.607), (1, 4.491), (-1, 4.491), (-1, 4.607)]]
                for z, w in [(18.601, 0.031), (18.665, 0.14), (18.978, 0.338), (19.057, 0.302)]
            ],
            caps=True,
            smooth=False,
        )
        plate(s, "fixture-weld", a, 4.607, 18.998, 0.598, 0.126, 0.069, 0.013)
        for x in (-0.173, 0, 0.173):
            bolt(s, "fixture-stroke", a, 4.627, 19.005, 0.038, 0.027, x, 18)
        plate(s, "test-tack", i * tau / 6, 4.503, 18.791, 0.043, 0.311, 0.026, 0.008)
    turn(
        s,
        "test-rolled",
        [(4.431, 18.984), (4.512, 19.031), (4.508, 19.066), (4.462, 19.067), (4.44, 19.053), (4.44, 17.213)],
        176,
    )
    profile = [(4.455 * cos(t), 17.123 + 1.772 * sin(t)) for t in circle(0, pi / 2, 29)]
    turn(s, "test-alloy", profile, 176)
    for i in range(18):
        a = tau * (i + 0.5) / 18
        tube(s, "test-weld", [radial(a, r, h + 0.006) for r, h in profile[:-2]], 0.012, 7)
    for r, h in ((4.204, 17.699), (3.371, 18.286), (1.347, 18.817)):
        ring(s, "test-weld", r, h, 0.019, 128, 8)
    for j in range(24):
        a = j * tau / 24
        plate(s, "test-grey", a, 4.401, 18.193, 0.057, 1.675, 0.094, 0.008)
    ring(s, "test-tack", 4.39, 17.351, 0.082, 128, 8)
    drum(s, "steel", 0.57, 18.821, 18.915, 80, bevel=0.021)
    for i in range(20):
        a = tau * i / 20
        drum(s, "titanium", 0.019, 18.914, 18.939, 6, radial(a, 0.492, 0))
    for key, r, lo, hi in (
        ("test-rolled", 0.161, 18.891, 19.122),
        ("test-blue", 0.178, 19.074, 19.327),
        ("test-blue", 0.214, 19.275, 19.308),
        ("fixture-stroke", 0.047, 19.303, 19.422),
        ("test-blue", 0.091, 19.407, 19.454),
    ):
        drum(s, key, r, lo, hi, 40, (-0.078, 0, 0), 0.008)
    for key, r, lo, hi in (
        ("test-blue", 0.073, 18.913, 19.21),
        ("steel", 0.09, 19.128, 19.161),
        ("fixture-post", 0.068, 19.208, 19.292),
    ):
        drum(s, key, r, lo, hi, 30, (0.309, 0, 0), 0.004)
    finish(s, "bn21-crown", root)


def short_booster(root):
    tank = node("bn21-shell", root)
    proof_wall(tank, "bn21-low", [BN21_FLOOR, 9.792, 11.639], [0.736, 2.122])
    proof_wall(tank, "bn21-high", [13.424, 15.119, 15.368, 17.215, BN21_TOP], [-0.402, 0.176, 2.343, -2.76])
    bn21_side(root, tank)
    s = skin()
    for z in (11.639, 13.424, 13.462, 15.103, 15.356):
        ring(s, "test-tack", 4.496, z, 0.016, 160, 7)
    for z in (10.587, 10.694):
        ring(s, "test-weld", 4.498, z, 0.021, 160, 8)
    turn(
        s, "test-shade", [(4.446, 11.641), (4.446, 7.976), (4.406, 7.957), (4.499, 7.957), (4.5, 7.985)], 176
    )
    turn(s, "stand-edge", [(4.439, 17.362), (4.439, 13.418)], 144)
    for j in range(29):
        a = tau * j / 29
        for k in range(2):
            for d in (-1, 1):
                bolt(s, "test-weld", a, 4.479, 11.969 + 0.05 * k, 0.019, 0.035, d * 0.086, 8)
        for i in range(16):
            b = a + i * 0.013
            h = 13.773 + 0.121 * cos(7 * i + 13 * j)
            bolt(s, "test-tack", b, 4.486, h, 0.011 + 0.004 * cos(i * 7), 0.023, n=6)
    finish(s, "bn21-stitches", tank)
    bn21_disk(tank)
    fluted_base(tank)
    bn21_cap(tank)
    booster_fixture(root)
