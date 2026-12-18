"""May 2015 pad abort assembly. Exclude the ground pedestal below the fin roots."""

finishes.update(
    {
        "gold-glass": ("273449", 0.287, 0.183),
        "abort-white": ("f3f0e8", 0.09, 0.472),
        "patched-shell": ("ede7dc", 0.112, 0.486),
        "abort-tape": ("dfd2bf", 0.083, 0.489),
        "liner": ("626167", 0.508, 0.45),
        "rim-rubber": ("25262b", 0.296, 0.374),
        "abort-cover": ("e4ded1", 0.142, 0.422),
        "aft-interior": ("39383a", 0.386, 0.481),
    }
)
PAD_JOIN = 3.38
PAD_LIP = PAD_JOIN + BELT


def abort_dome(body):
    s = skin()
    # Continue the tangent at the last conical ring into a continuous white dome.
    profile = [
        (0.552, 3.753),
        (0.503, 3.803),
        (0.439, 3.86),
        (0.373, 3.904),
        (0.314, 3.938),
        (0.252, 3.968),
        (0.196, 3.989),
        (0.124, 4.007),
        (0.069, 4.016),
        (0, 4.02),
    ]
    turn(s, "baked-ceramic", profile, 248)
    ring(s, "flight-tape", 0.551, 3.754, 0.003, 182)
    finish(s, "smooth-abort-dome", body)


def abort_hardware(body):
    s = skin()
    # Rectangular off-white strips visible across the front of the preflight article.
    for a, z, w, h in [
        (-0.323, 0.851, 0.194, 1.066),
        (-0.097, 1.347, 0.938, 0.196),
        (0.196, 0.896, 0.126, 0.897),
    ]:
        wrap_patch(s, "abort-tape", FLIGHT_PROFILE, a, z, w, h, 0.009, 0.004, n=18)
    for a in (-0.442, 0, 0.442):
        outline = []
        for x, y in round_loop(0.495, 0.752, 0.12):
            outline.append(test_skin(a + x / radius_at(FLIGHT_PROFILE, 1.949), 1.949 + y, 0.002))
        tube(s, "ivory", outline + [outline[0]], 0.002, 7)
    plate(s, "ivory", 0, 1.341, 2.301, 0.104, 0.064, 0.129, 0.012)
    bolt(s, "latch-alloy", 0, 1.4, 2.308, 0.021, 0.016, n=12)

    # Umbilical connector faces remain, the two large lines are ground equipment.
    a = -0.354
    for level in (0.529, 0.749):
        r = radius_at(FLIGHT_PROFILE, level)
        plate(s, "latch-alloy", a, r + 0.009, level, 0.245, 0.209, 0.068, 0.016)
        for key, offset, radius, depth in [
            ("ivory", 0.019, 0.104, 0.048),
            ("brushed-aluminium", 0.062, 0.081, 0.032),
            ("rim-rubber", 0.093, 0.066, 0.008),
            ("brass", 0.099, 0.05, 0.004),
            ("tungsten", 0.102, 0.043, 0.004),
        ]:
            bolt(s, key, a, r + offset, level, radius, depth, n=46)
        for j in range(12):
            u = j * tau / 12
            bolt(s, "steel", a, r + 0.064, level + 0.091 * sin(u), 0.006, 0.01, dx=0.091 * cos(u), n=6)
        for j in range(6):
            u = tau * j / 6
            bolt(s, "brass", a, r + 0.105, level + 0.026 * sin(u), 0.005, 0.009, dx=0.026 * cos(u), n=10)
    finish(s, "abort-tape-and-sockets", body)

    # The narrow interconnect cover breaks at the belt, leaving the lower shoe on the trunk.
    hood = skin()
    a = 0.327
    states = [
        (0.307, 1.824, 0.213),
        (0.327, 1.835, 0.218),
        (0.418, 1.837, 0.22),
        (0.711, 1.811, 0.214),
        (0.798, 1.785, 0.211),
        (0.856, 1.752, 0.201),
        (0.898, 1.728, 0.188),
        (0.926, 1.695, 0.161),
        (0.934, 1.682, 0.153),
    ]
    rows = []
    for z, r, w in states:
        rows.append(
            [
                radial(a, r + d, z, t * w)
                for t, d in [
                    (-1, -0.08),
                    (-1, 0.078),
                    (-0.961, 0.112),
                    (-0.841, 0.136),
                    (-0.624, 0.143),
                    (0.624, 0.143),
                    (0.841, 0.136),
                    (0.961, 0.112),
                    (1, 0.078),
                    (1, -0.08),
                ]
            ]
        )
    loft(hood, "abort-cover", rows, caps=True)
    for d in (-1, 1):
        tube(hood, "ivory", [radial(a, r + 0.104, z, w * 0.972 * d) for z, r, w in states], 0.0038, 8)
    plate(hood, "seam", a, 1.913, 0.307, 0.359, 0.009, 0.103, 0.003)
    finish(hood, "upper-bridge", body)


# Broad, blunt side fairings with the pointed shoulder and a shallow tip radius.
PAD_FIN = [
    (1.818, 0.018),
    (2.266, 0.019),
    (2.329, 0.029),
    (2.361, 0.053),
    (2.38, 0.094),
    (2.389, 0.172),
    (2.389, 0.609),
    (2.379, 1.125),
    (2.373, 1.406),
    (2.36, 1.503),
    (2.336, 1.596),
    (2.281, 1.773),
    (2.187, 2.034),
    (2.084, 2.299),
    (1.992, 2.531),
    (1.889, 2.779),
    (1.846, 2.859),
    (1.82, 2.905),
]


def stabilizers(trunk):
    group = node("abort-fins", trunk)
    s = skin()
    rows = []
    for r, z in PAD_FIN:
        w = 0.177 * min(1, max(0.071, (r - 1.784) / 0.243))
        rows.append(
            [
                radial(0, 1.782 + u * (r - 1.782), z, t * w)
                for u, t in [
                    (0, -1),
                    (0.066, -0.92),
                    (0.194, -0.713),
                    (0.875, -0.553),
                    (0.956, -0.503),
                    (0.994, -0.387),
                    (1, -0.251),
                    (1, 0.251),
                    (0.994, 0.387),
                    (0.956, 0.503),
                    (0.875, 0.553),
                    (0.194, 0.713),
                    (0.066, 0.92),
                    (0, 1),
                ]
            ]
        )
    loft(s, "abort-white", rows, caps=True)
    # Tapered mounting strip instead of an oversized rectangular foot.
    for d in (-1, 1):
        points = []
        for z in circle(0.031, 2.901, 48):
            r = radius_at(PAD_FIN, z)
            w = 0.177 * min(1, max(0.071, (r - 1.784) / 0.243))
            points.append(radial(0, 1.81, z, 0.919 * d * w))
        tube(s, "patched-shell", points, 0.018, 10)
        for q in (0.048, 1.563, 2.826):
            r = radius_at(PAD_FIN, q)
            w = 0.177 * min(1, max(0.071, (r - 1.784) / 0.243))
            rod(
                s,
                "flight-tape",
                radial(0, 1.816, q, 0.917 * w * d),
                radial(0, r - 0.025, q, 0.543 * w * d),
                0.003,
                7,
            )
        plate(s, "abort-cover", d * 0.096, 1.821, 0.236, 0.039, 0.403, 0.025, 0.011)
        for z in (0.095, 0.277, 0.382):
            bolt(s, "ivory", d * 0.096, 1.824, z, 0.006, 0.013, n=7)
    plate(s, "abort-cover", 0, 1.829, 2.916, 0.085, 0.113, 0.037, 0.006)
    bolt(s, "latch-alloy", 0, 1.842, 2.942, 0.021, 0.033, n=16)
    master = finish(s, "abort-stabilizer-1", group)
    for i in range(1, 4):
        linked(master, group, "abort-stabilizer-" + str(i + 1)).rotation_euler.z = i * pi / 2


def abort_trunk(trunk):
    exterior, liner = skin(), skin()
    r = 1.817
    turn(
        exterior,
        "abort-white",
        [(1.794, 0), (1.806, 0.004), (1.814, 0.009), (r, 0.017), (r, 3.474), (1.802, 3.492)],
        240,
    )
    turn(
        exterior,
        "rim-rubber",
        [
            (1.805, 3.451),
            (1.833, 3.453),
            (1.856, 3.469),
            (1.866, 3.506),
            (1.868, 3.604),
            (1.862, 3.659),
            (1.85, PAD_LIP),
            (1.831, PAD_LIP),
            (1.826, 3.65),
            (1.804, 3.608),
            (1.733, 3.536),
            (1.695, 3.524),
        ],
        240,
    )
    ring(exterior, "carbon", 1.862, 3.478, 0.004, 224)
    ring(exterior, "seal", 1.861, 3.66, 0.003, 224)
    ring(exterior, "ivory", 1.816, 0.043, 0.006, 224)
    # Tonal patches visible at the pad. Vary the arc and length per side.
    for a, z, w, h in [
        (-0.377, 2.738, 1.495, 0.242),
        (0.783, 1.552, 2.482, 0.473),
        (1.917, 2.277, 0.813, 0.492),
        (-2.113, 2.183, 1.228, 0.367),
        (2.471, 0.829, 0.622, 0.313),
        (0.398, 1.876, 0.203, 1.927),
    ]:
        band(
            exterior,
            "patched-shell" if h > 0.885 else "abort-tape",
            r + 0.002 + (h > 0.885) * 0.0015,
            z,
            h,
            54,
            arc=(a - 0.5 * w / r, a + 0.5 * w / r),
        )
    for j in range(32):
        a = tau * j / 32
        rod(exterior, "flight-tape", radial(a, r, 0.042), radial(a, r, 3.453), 0.0021, 6)
    for j in range(8):
        a = (j + 0.5) * tau / 8
        plate(exterior, "ivory", a, 1.818, 0.124, 0.112, 0.248, 0.024, 0.011)
        plate(exterior, "patched-shell", a, 1.83, 0.124, 0.091, 0.224, 0.017, 0.005)
        plate(exterior, "abort-white", a, 1.843, 0.128, 0.079, 0.098, 0.032, 0.012)
        for z in (0.051, 0.213):
            bolt(exterior, "latch-alloy", a, 1.835, z, 0.009, 0.009, n=8)
    finish(exterior, "unpowered-barrel", trunk)

    # The dark circular end is partially in shadow in the separation photographs.
    # Keep the inner skin, ledges and bolt rows deliberately schematic.
    turn(
        liner,
        "aft-interior",
        [
            (1.694, 3.524),
            (1.694, 3.475),
            (1.754, 3.402),
            (1.755, 0.122),
            (1.743, 0.073),
            (1.723, 0.038),
            (1.723, 0.016),
            (1.739, 0.013),
            (1.784, 0.002),
            (1.794, 0),
        ],
        216,
    )
    for z in (0.184, 1.483, 2.784, 3.283):
        turn(
            liner,
            "liner",
            [
                (1.76, z + 0.037),
                (1.713, z + 0.026),
                (1.701, z + 0.017),
                (1.701, z - 0.017),
                (1.713, z - 0.026),
                (1.76, z - 0.037),
            ],
            180,
        )
    for j in range(32):
        a = j * tau / 32
        plate(liner, "liner", a, 1.74, 1.751, 0.024, 3.356, 0.031, 0.006)
        for z in (0.126, 1.498, 2.789, 3.278):
            bolt(liner, "titanium", a, 1.69, z, 0.009, 0.064, n=8)
    for i in range(112):
        a = tau * i / 112
        for z, radius in ((0, 1.773), (3.519, 1.708)):
            drum(liner, "latch-alloy", 0.011, z, z + 0.012, 9, radial(a, radius, 0))
    finish(liner, "test-liner", trunk)
    shoe = skin()
    a = 0.327
    for key, q, w, h, d in [
        ("ivory", 3.401, 0.431, 0.173, 0.163),
        ("abort-cover", 3.562, 0.461, 0.213, 0.191),
    ]:
        plate(shoe, key, a, 1.907, q, w, h, d, 0.045)
    plate(shoe, "abort-white", a, 1.919, 3.655, 0.439, 0.051, 0.169, 0.017)
    for d in (-1, 1):
        bolt(shoe, "ivory", a, 1.986, 3.574, 0.017, 0.019, dx=0.187 * d, n=16)
    finish(shoe, "lower-bridge", trunk)
    stabilizers(trunk)


def escape_test(root):
    body = test_article(root, PAD_JOIN, False)
    abort_dome(body)
    abort_hardware(body)
    abort_trunk(node("test-trunk", root))
