"""Surface cable cover and the separate three-line rack visible beside it."""


def s26_raceway(parent):
    # The centre box has a stepped octagonal edge. Fit the back of the
    # folded cover to the barrel without sinking its two side flats.
    s = skin()
    a = S26_RACE
    for lo, hi in ((5.43, 19.64), (19.64, 26.997)):
        profile = [
            (-0.197, 4.478),
            (-0.193, 4.522),
            (-0.112, 4.653),
            (-0.094, 4.663),
            (0.094, 4.663),
            (0.112, 4.653),
            (0.193, 4.522),
            (0.197, 4.478),
        ]
        loft(
            s,
            "s26-raceway",
            [[radial(a, r, h, x) for x, r in profile] for h in (lo, hi)],
            smooth=False,
            caps=True,
        )
        for i in range(1, round((hi - lo) * 0.984)):
            z = lo + i * 0.99
            plate(s, "s26-weld", a, 4.575, z, 0.348, 0.017, 0.194, 0.004)
            for d in (-1, 1):
                bolt(s, "titanium", a, 4.516, z, 0.015, 0.021, 0.197 * d)
    finish(s, "s26-raceway", parent)
    s = skin()
    for h, sign in ((4.994, -1), (26.591, 1)):
        plate(s, "s26-seat", a, 4.524, h, 0.516, 1.069, 0.135, 0.022)
        plate(s, "s26-clean", a, 4.608, h, 0.474, 0.973, 0.109, 0.024)
        box(
            s,
            "s26-raceway",
            radial(a, 4.647, h - 0.182 * sign),
            (0.312, 0.139, 0.709),
            a,
            0.02,
            -0.225 * sign,
        )
        for d in (-1, 1):
            for x in (-0.205, 0.205):
                bolt(s, "s26-seat", a, 4.651, h + 0.44 * d, 0.02, 0.028, x)
    finish(s, "s26-end-covers", parent)
    s = skin()
    path = [
        (-0.628, -0.346),
        (-0.388, -0.531),
        (0.378, -0.531),
        (0.628, -0.331),
        (0.628, 0.355),
        (0.376, 0.542),
        (-0.372, 0.542),
        (-0.628, 0.355),
    ]

    def rim(r, t):
        return [radial(a, r, 19.599 + h * t, x * t) for x, h in path]

    for key, t, u, r, v in (
        ("s26-seat", 1.045, 1.054, 4.426, 4.606),
        ("s26-heat", 1.054, 1.049, 4.606, 4.685),
        ("s26-clean", 1.049, 0.985, 4.685, 4.732),
        ("s26-raceway", 0.985, 0.918, 4.732, 4.733),
    ):
        loft(s, key, [rim(r, t), rim(v, u)], smooth=False)
    loft(s, "s26-satin-steel", [rim(4.733, 0.918), rim(4.762, 0.902)], smooth=False, caps=True)
    for i, (x, h) in enumerate(path):
        for k in range(5):
            t = k / 5
            u, y = path[(i + 1) % 8]
            bolt(s, "s26-seat", a, 4.721, 19.599 + h + (y - h) * t, 0.012, 0.028, x + (u - x) * t, 9)
    plate(s, "tt14-abraded", a, 4.764, 19.603, 0.671, 0.291, 0.011, 0.004)
    for d in (-1, 1):
        plate(s, "s26-white", a, 4.773, 19.613, 0.267, 0.215, 0.008, 0.003, 0.157 * d)
    finish(s, "s26-junction", parent)


def s26_socket(s, a, x, z):
    # Machine an actual counterbore into each collar. The centre and the
    # black annulus sit behind the rim even in the grazing-angle view.
    def arc(r, w):
        return [radial(a, r, z + w * sin(t), x + w * cos(t)) for t in circle(0, tau, 36)[:-1]]

    loft(s, "s26-seat", [arc(4.565, 0.149), arc(4.626, 0.149), arc(4.637, 0.141)])
    loft(
        s,
        "s26-clean",
        [arc(4.637, 0.141), arc(4.637, 0.124), arc(4.705, 0.124), arc(4.713, 0.116), arc(4.713, 0.096)],
        smooth=False,
    )
    loft(s, "s26-graphite", [arc(4.713, 0.096), arc(4.701, 0.09), arc(4.611, 0.09)])
    loft(s, "shadow", [arc(4.611, 0.09), arc(4.611, 0.043)])
    bolt(s, "s26-seat", a, 4.58, z, 0.043, 0.082, x, n=28)


def s26_rack(parent):
    group = node("s26-triplet", parent)
    a = S26_SERVICE
    for j in range(3):
        x = (j - 1) * 0.145
        s = skin()
        z = 25.994 - 0.093 * j
        r = 4.657
        pipe(
            s,
            "tt14-bright" if j != 1 else "s26-warm",
            [
                radial(a, 4.443, 5.493, x - 0.058),
                radial(a, r, 5.554, x),
                radial(a, r, 5.745, x),
                radial(a, r, z - 0.209, x),
                radial(a, r, z, x),
                radial(a, r - 0.028, z + 0.268, x - 0.158),
                radial(a, 4.475, z + 0.271, x - 0.165),
            ],
            0.055,
            22,
        )
        for h in (5.893, 8.862, 12.193, 15.311, 18.671, 22.063, 25.653):
            for dz, thick, key in (
                (0, 0.071, "s26-bronze"),
                (-0.062, 0.062, "engine-alloy"),
                (0.063, 0.062, "s26-seat"),
            ):
                drum(s, key, thick, h + dz - 0.024, h + dz + 0.024, 18, radial(a, r, 0, x), 0.004)
        finish(s, "s26-line-" + str(j + 1), group)
    s = skin()
    for k in range(24):
        h = 5.715 + 0.86 * k
        plate(s, "s26-weld", a, 4.558, h, 0.631, 0.098, 0.095, 0.012)
        plate(s, "s26-seat" if k % 3 else "s26-bronze", a, 4.715, h, 0.562, 0.05, 0.031, 0.008)
        for d in (-1, 1):
            bolt(s, "s26-weld", a, 4.578, h, 0.032, 0.167, 0.251 * d, 13)
            bolt(s, "s26-clean", a, 4.733, h, 0.029, 0.031, 0.251 * d, 6)
    # One dark coupling across the pipe bundle, just below the junction.
    for r, radius, depth, key in (
        (4.599, 0.16, 0.105, "s26-bronze"),
        (4.697, 0.139, 0.092, "s26-seat"),
        (4.785, 0.086, 0.042, "s26-weld"),
    ):
        bolt(s, key, a, r, 17.99, radius, depth, n=20)
    for k in range(6):
        b = k * tau / 6
        bolt(s, "s26-clean", a, 4.783, 17.99 + 0.11 * sin(b), 0.014, 0.027, 0.11 * cos(b))
    finish(s, "s26-retainers", parent)
    s = skin()
    # Two lines of recessed sockets on a softly rounded base.
    for r, w, h, key in (
        (4.483, 1.08, 1.339, "s26-rollmark"),
        (4.524, 0.893, 1.069, "s26-satin-steel"),
        (4.547, 0.764, 1.014, "s26-cold-steel"),
    ):
        plate(s, key, a, r, 4.329, w, h, 0.073, 0.036)
    for t in circle(0, tau, 44)[:-1]:
        bolt(s, "s26-tack", a, 4.541, 4.31 + 0.538 * cos(t), 0.021, 0.042, 0.459 * sin(t), 8)
    for k in range(3):
        z = 4.032 + k * 0.306
        for d in (-1, 1):
            s26_socket(s, a, 0.155 * d, z)
            for j in range(8):
                t = j * pi / 4
                bolt(s, "titanium", a, 4.633, z + 0.132 * cos(t), 0.007, 0.019, 0.155 * d + 0.132 * sin(t))
    finish(s, "s26-disconnect", parent)


def s26_witnesses(parent):
    s = skin()
    for a, h in (
        (-0.999, 18.479),
        (-0.989, 17.674),
        (-1.152, 4.267),
        (-1.116, 4.887),
        (1.053, 8.079),
        (0.621, 19.317),
        (-1.549, 25.164),
        (0.162, 31.718),
        (0.317, 31.592),
    ):
        plate(s, "s26-rollmark", a, 4.491, h, 0.403, 0.302, 0.041, 0.018)
        bolt(s, "s26-clean", a, 4.494, h, 0.131, 0.04, n=32)
        bolt(s, "s26-seat", a, 4.518, h, 0.051, 0.028, n=24)
        for x in (-0.157, 0.157):
            for d in (-1, 1):
                bolt(s, "s26-tack", a, 4.506, h + 0.102 * d, 0.013, 0.02, x)
    a = -1.003
    pipe(
        s,
        "s26-seat",
        [
            radial(a - 0.075, 4.488, 0.05),
            radial(a - 0.052, 4.556, 0.719),
            radial(a, 4.559, 1.371),
            radial(a, 4.559, 4.864),
            radial(a, 4.491, 5.006),
        ],
        0.029,
        12,
    )
    for i in range(7):
        plate(s, "s26-weld", a, 4.541, 1.524 + 0.514 * i, 0.132, 0.061, 0.121, 0.012)
    a = 1.014
    for h in (6.557, 7.758, 8.236):
        bolt(s, "s26-seat", a, 4.464, h, 0.111, 0.087, n=28)
        bolt(s, "s26-clean", a, 4.532, h, 0.065, 0.04, n=11)
    finish(s, "s26-service-marks", parent)
