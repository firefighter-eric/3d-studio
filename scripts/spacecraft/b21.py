"""Starship / booster hybrid short article. December 2021, before the platform is removed."""


def b21_seats(root):
    s = skin()
    # The oblique support plates in the lift video have tapered windows,
    # widening towards the rim. Keep the inner return on every window.
    for i in range(12):
        a = tau * i / 12
        d = pi / 12

        def fence(z):
            row = [radial(a + t, 0.678, z) for t in circle(d, -d, 10)[:-1]]
            row.extend(radial(a - d, r, z) for r in circle(0.678, 0.267, 10)[:-1])
            row.extend(radial(a + t, 0.267, z) for t in circle(-d, d, 10)[:-1])
            row.extend(radial(a + d, r, z) for r in circle(0.267, 0.678, 10)[:-1])
            return row

        def cut(k, z):
            row = []
            for j in range(4):
                x = 1 if j in (0, 3) else -1
                y = 1 if j < 2 else -1
                for t in circle(j * pi / 2, (j + 1) * pi / 2, 10)[:-1]:
                    v = k * (y * 0.111 + 0.046 * sin(t))
                    u = k * (x * 0.052 + 0.046 * cos(t)) * (1 + 1.744 * v)
                    row.append(radial(a, 0.469 + v, z, u))
            return row

        loft(s, "test-alloy", [fence(-0.164), cut(1.061, -0.164), cut(1, -0.154)])
        loft(s, "test-shade", [cut(1, -0.154), cut(0.979, -0.037), cut(1.061, -0.019)])
        loft(s, "test-weld", [cut(1.061, -0.019), fence(-0.019)])
        for d in (-1, 1):
            drum(s, "titanium", 0.013, -0.183, -0.155, 6, radial(a + 0.2618, 0.511 + 0.097 * d, 0))
    turn(
        s,
        "test-rolled",
        [(0.652, -0.159), (0.666, -0.179), (0.7, -0.177), (0.714, -0.159), (0.718, 0.073), (0.694, 0.088)],
        104,
    )
    ring(s, "test-tack", 0.71, -0.064, 0.015, 96)
    turn(
        s,
        "test-alloy",
        [(0.113, -0.153), (0.176, -0.191), (0.182, -0.202), (0.262, -0.202), (0.281, -0.163), (0.278, 0.039)],
        72,
    )
    drum(s, "test-shade", 0.17, -0.171, -0.01, 60)
    for j in range(16):
        drum(s, "titanium", 0.012, -0.221, -0.194, 6, radial(j * tau / 16, 0.219, 0))
    turn(
        s,
        "test-tack",
        [(0, -0.431), (0.069, -0.422), (0.114, -0.403), (0.148, -0.348), (0.157, -0.265), (0.153, -0.127)],
        56,
    )
    ring(s, "steel", 0.134, -0.361, 0.011, 60)
    plate(s, "test-weld", 0, 0.607, -0.193, 0.197, 0.044, 0.143, 0.012)
    group = node("b21-seats", root)
    seat = finish(s, "b21-seat-1", group, openings=12)
    for i in range(3):
        a = i * tau / 3
        branch = linked(seat, group, "b21-seat-" + str(i + 1)) if i else seat
        branch.location = radial(a, 2.926, 5.337)
        branch.rotation_euler = (-0.559, 0, a)


def b21_cone(parent):
    root = node("b21-underbody", parent)
    s = skin()
    # Roll a truncated cone out through the open bottom. The rim overlaps
    # the narrow inner wall above the edge, as can be seen during hoisting.
    profile = [
        (1.125, 3.844),
        (1.191, 3.911),
        (1.238, 3.984),
        (1.429, 4.117),
        (1.81, 4.395),
        (2.099, 4.61),
        (2.43, 4.856),
        (2.83, 5.137),
        (3.244, 5.438),
        (3.796, 5.842),
        (4.081, 6.03),
        (4.248, 6.231),
        (4.362, 6.414),
        (4.413, 6.676),
        (4.458, 6.769),
    ]
    turn(s, "test-rolled", profile, 192)
    for r, z in (profile[2], profile[5], profile[8]):
        ring(s, "test-weld", r, z, 0.019, 160, 8)
        ring(s, "test-grey", r - 0.028, z - 0.022, 0.009, 160, 8)
    # Recessed foot and three smaller eyes under the central pad.
    turn(
        s,
        "test-grey",
        [
            (0, 3.789),
            (0.381, 3.799),
            (0.422, 3.842),
            (0.56, 3.819),
            (0.874, 3.839),
            (1.194, 3.834),
            (1.223, 3.861),
            (1.197, 3.911),
        ],
        144,
    )
    for j in range(36):
        a = tau * j / 36
        drum(s, "test-tack", 0.023, 3.796, 3.852, 8, radial(a, 1.109, 0))
    for j in range(3):
        a = tau * (j + 0.5) / 3
        for d in (-1, 1):
            plate(s, "titanium", a, 0.672, 3.775, 0.084, 0.134, 0.422, 0.014, 0.134 * d)
            pt = radial(a, 0.713, 0, 0.121 * d)
            drum(s, "test-alloy", 0.058, 3.672, 3.781, 24, pt, 0.008)
            rod(
                s,
                "test-grey",
                radial(a, 0.667, 3.702, 0.125 * d),
                radial(a, 0.757, 3.702, 0.125 * d),
                0.054,
                18,
            )
        for r, z1, z2 in ((0.138, 3.739, 3.838), (0.096, 3.553, 3.761), (0.142, 3.492, 3.562)):
            drum(s, "test-shade", r, z1, z2, 48, radial(a, 0.894, 0), 0.01)
        plate(s, "test-weld", a + pi / 3, 0.519, 3.716, 0.487, 0.082, 0.154, 0.015)
        for d in (-1, 1):
            rod(
                s,
                "steel",
                radial(a + pi / 3, 0.514, 3.698, d * 0.173),
                radial(a + pi / 3, 0.514, 3.614, d * 0.173),
                0.046,
                16,
            )
        ring(s, "engine-alloy", 0.213, 3.853, 0.026, 54, 8, radial(a, 0.768, 0))
    for d in (-1, 1):
        pipe(
            s,
            "carbon",
            [
                radial(d * 0.74, 1.192, 3.799),
                radial(d * 0.811, 1.607, 4.207),
                radial(d * 0.786, 2.367, 4.751),
                radial(d * 0.698, 2.492, 4.861),
                radial(d * 0.696, 3.064, 5.217),
                radial(d * 0.708, 3.392, 5.501),
                radial(d * 0.734, 3.913, 5.861),
                radial(d * 0.823, 4.466, 5.964),
            ],
            0.014,
            9,
        )

    # Follow the shallow cone seen in the 13:45 lift. The central pad
    # and the outer skirt differ by just over a metre at this scale.
    def fit_cone(points):
        return [(x, y, z + max(0, 0.305 - 0.104 * max(0, sqrt(x * x + y * y) - 1.238))) for x, y, z in points]

    s["v"] = fit_cone(s["v"])
    finish(s, "b21-lower-dome", root)
    s = skin()
    # Pairs of longitudinal stitch lines follow the slant of the cone.
    for j in range(5):
        a = tau * j / 60
        tube(s, "test-weld", [radial(a, r + 0.002, z - 0.001) for r, z in profile], 0.007, 6)
        for m in range(21):
            r = 1.288 + m * 0.118
            z = 4.01 + 0.731 * (r - 1.283)
            for d in (-1, 1):
                rod(
                    s,
                    "test-tack",
                    radial(a, r - 0.011, z + 0.011, 0.033 * d),
                    radial(a, r + 0.014, z - 0.021, 0.033 * d),
                    0.014,
                    6,
                )
    s["v"] = fit_cone(s["v"])
    b21_series(s, root, "b21-stitch", 12)
    b21_seats(root)


def b21_shell(parent):
    z = B21_FOOT
    t = B21_CROWN
    proof_wall(
        parent,
        "b21-wall",
        [z, z + 1.819, z + 3.647, z + 5.429, z + 7.282, z + 9.098, t],
        [-0.254, 1.073, -0.578, 2.353, -0.355, 1.415],
    )
    s = skin()
    # Open skirt and a narrow rolled foot, below the lower bulkhead.
    turn(
        s,
        "test-shade",
        [(4.461, z + 1.858), (4.461, z + 0.032), (4.471, z), (4.494, z), (4.501, z + 0.022)],
        192,
    )
    for h in (0.032, 1.81, 2.889, 5.409, 6.501):
        ring(s, "test-alloy", 4.505, z + h, 0.012, 192, 7)
    for j in range(20):
        a = tau * j / 20
        plate(s, "test-weld", a, 4.443, z + 0.026, 0.812, 0.044, 0.193, 0.008)
        for k in range(8):
            x = 0.091 * (k - 3.5)
            bolt(s, "test-tack", a, 4.462, z + 0.087, 0.016, 0.049, x)
        # Interrupted black datum marks across the lower course.
        if j % 4 != 0:
            for d in (-1, 1):
                plate(s, "b21-decal", a, 4.508, z + 0.335, 0.163, 0.027, 0.007, 0.002, d * 0.146)
            plate(s, "b21-decal", a, 4.507, z + 0.295, 0.021, 0.137, 0.009, 0.001)
    # The hand-applied #1 arrow can be read near the skirt in the November lift.
    a = -0.339
    for d in (-1, 1):
        rod(
            s,
            "b21-decal",
            radial(a, 4.511, z + 0.714, -0.072 + 0.027 * d),
            radial(a, 4.511, z + 0.838, -0.053 + 0.027 * d),
            0.008,
            7,
        )
        rod(
            s,
            "b21-decal",
            radial(a, 4.511, z + 0.777 + 0.021 * d, -0.125),
            radial(a, 4.511, z + 0.777 + 0.021 * d, 0.001),
            0.008,
            7,
        )
        rod(s, "b21-decal", radial(a, 4.51, z + 0.433), radial(a, 4.511, z + 0.509, d * 0.049), 0.007, 6)
    for x0, h0, x1, h1 in (
        (0.034, 0.807, 0.071, 0.843),
        (0.071, 0.843, 0.075, 0.719),
        (0.031, 0.719, 0.113, 0.719),
        (0, 0.439, 0, 0.669),
    ):
        rod(s, "b21-decal", radial(a, 4.51, z + h0, x0), radial(a, 4.51, z + h1, x1), 0.008, 7)
    finish(s, "b21-skirt", parent)
    s = skin()
    # Bands of formed channel stock separated by a smooth field of spot welds.
    for low, high in ((z + 1.821, z + 2.881), (z + 6.526, t - 0.022)):

        def shape(y, depth):
            return [
                (x, -4.508 - (r - 4.508) * depth, y)
                for x, r in (
                    (-0.091, 4.499),
                    (-0.088, 4.52),
                    (-0.076, 4.571),
                    (-0.066, 4.579),
                    (0.066, 4.579),
                    (0.076, 4.571),
                    (0.088, 4.52),
                    (0.091, 4.499),
                )
            ]

        loft(
            s,
            "test-alloy",
            [shape(low, 0.24), shape(low + 0.027, 1), shape(high - 0.015, 1), shape(high, 0.471)],
            closed=False,
            smooth=False,
        )
        for side in (-1, 1):
            rod(
                s,
                "test-weld",
                (0.077 * side, -4.539, low + 0.013),
                (0.077 * side, -4.539, high - 0.017),
                0.008,
                7,
            )
        for h in (low + 0.045, high - 0.089, high - 0.174):
            bolt(s, "test-tack", 0, 4.572, h, 0.014, 0.012, 0, 8)
        if high > t - 0.1:
            for y in (t - 1.843, t - 3.659):
                plate(s, "test-tack", 0, 4.58, y, 0.152, 0.014, 0.007, 0.002)
    plate(s, "test-shade", 0, 4.412, z + 0.756, 0.059, 1.498, 0.094, 0.009)
    b21_series(s, parent, "b21-flute", 96, pi / 96)
    s = skin()
    for j in range(4):
        a = tau * (j + 0.48) / 192
        for k in range(71):
            h = 0.122 + 0.089 * k
            if 1.789 < h < 2.914:
                continue
            size = 0.021 if k in (1, 4, 14, 17, 33, 34, 59, 62, 63) else 0.013
            if k % 7 == 0 and j % 2:
                size += 0.006
            bolt(s, "test-tack", a, 4.481, z + h, size, 0.031, n=7)
        for k in range(4):
            h = 1.017 + 0.097 * k
            bolt(s, "test-weld", a, 4.498, z + h, 0.018, 0.02, 0.032, n=8)
    b21_series(s, parent, "b21-tack", 48)
    s = skin()
    turn(
        s,
        "test-grey",
        [
            (4.497, t - 0.063),
            (4.501, t - 0.017),
            (4.481, t),
            (4.413, t),
            (4.41, t - 0.046),
            (4.413, t - 0.641),
            (4.451, t - 1.692),
        ],
        192,
    )
    turn(
        s,
        "test-rolled",
        [
            (4.473, t - 0.739),
            (4.324, t - 0.58),
            (3.971, t - 0.437),
            (3.026, t - 0.252),
            (1.818, t - 0.142),
            (0.831, t - 0.065),
            (0.41, t - 0.048),
            (0, t - 0.048),
        ],
        144,
    )
    for a in circle(0, tau, 24)[:-1]:
        tube(
            s,
            "test-weld",
            [
                radial(a, r, t - h)
                for r, h in ((0.298, 0.039), (1.801, 0.128), (3.021, 0.237), (3.991, 0.423), (4.406, 0.582))
            ],
            0.013,
            8,
        )
    ring(s, "test-tack", 4.475, t, 0.016, 192)
    for d in (-1, 1):
        x = d * 0.489
        pt = (x, 0, 0)
        for r, l, h in (
            (0.141, -0.067, 0.033),
            (0.05, 0.011, 0.57),
            (0.11, 0.412, 0.464),
            (0.083, 0.551, 0.872),
            (0.061, 0.782, 0.952),
        ):
            drum(s, "test-grey", r, t + l, t + h, 28, pt, 0.007)
        for r, y, span in (
            (0.138, -0.166, 0.136),
            (0.195, -0.083, 0.093),
            (0.127, 0.005, 0.092),
            (0.15, 0.088, 0.083),
        ):
            rod(s, "test-blue" if d < 0 else "b21-hose", (x, y, t + 0.651), (x, y + span, t + 0.651), r, 36)
        drum(s, "titanium", 0.085, t + 0.933, t + 0.967, 32, pt, 0.005)
        pipe(
            s,
            "carbon",
            [
                (x, -0.109, t + 0.607),
                (x + 0.116 * d, -0.164, t + 0.329),
                (x + 0.057 * d, -0.117, t + 0.083),
                (x, -0.008, t + 0.025),
            ],
            0.019,
            8,
        )
    finish(s, "b21-crown", parent)


def b21_lines(tank, base):
    t = B21_CROWN
    anchors = node("b21-anchors", tank)
    for i, a in enumerate((-pi / 6, pi / 6, 5 * pi / 6, 7 * pi / 6)):
        s = skin()
        for d in (-1, 1):
            plate(s, "test-alloy", a, 4.613, t - 0.529, 0.414, 0.944, 0.093, 0.017, 0.232 * d)
            brace(
                s,
                "test-shade",
                radial(a, 4.603, t - 0.985, 0.427 * d),
                radial(a, 4.815, t - 0.103, 0.128 * d),
                0.091,
                0.124,
                a,
            )
            bolt(s, "test-tack", a, 4.641, t - 0.687, 0.047, 0.146, 0.265 * d, 8)
        plate(s, "b21-strut", a, 4.747, t - 0.434, 0.656, 0.16, 0.184, 0.022)
        bolt(s, "titanium", a, 4.729, t - 0.402, 0.156, 0.181, 0, 24)
        rod(s, "test-shade", radial(a, 4.761, t - 0.699, -0.179), radial(a, 4.761, t - 0.699, 0.179), 0.044)
        finish(s, "b21-lift-" + str(i + 1), anchors)
        s = skin()
        bend = -1 if i % 2 == 0 else 1
        # Keep the tension straps on the removable rig.
        for d in (-1, 1):
            path = []
            for j in range(52):
                u = j / 51
                sag = sin(pi * u)
                z = t - 0.648 - u * (t - 3.916)
                r = 4.774 + 0.964 * u - 0.295 * sag
                dx = d * 0.079 + 0.168 * bend * u + 0.042 * sag
                path.append(radial(a, r, z, dx))
            tube(s, "b21-lanyard" if (i + d) % 3 else "b21-strut", path, 0.043 if d < 0 else 0.029, 8)
            for j in (9, 35, 46):
                rod(s, "b21-strut", path[j - 1], path[j], 0.056, 10)
            plate(s, "titanium", a, 5.765, 3.244, 0.19, 0.128, 0.283, 0.013, 0.167 * bend)
        finish(s, "b21-strap-" + str(i + 1), base)


def hybrid_booster(root):
    tank = node("b21-barrel", root)
    b21_shell(tank)
    b21_cone(tank)
    base = b21_base(root)
    b21_lines(tank, base)
