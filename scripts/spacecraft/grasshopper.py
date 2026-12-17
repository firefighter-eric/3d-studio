"""Grasshopper, McGregor test article. No launch stand or temporary access equipment."""

finishes.update(
    {
        "gantry-blue": ("135489", 0.42, 0.345),
        "brace-blue": ("236293", 0.43, 0.348),
        "pin-blue": ("37729f", 0.53, 0.318),
        "cfrp": ("23272c", 0.421, 0.329),
        "gold-wrap": ("c8ae7a", 0.57, 0.385),
        "matte-alloy": ("aeb6bd", 0.59, 0.427),
        "blue-bell": ("353944", 0.556, 0.428),
    }
)


def grass_tank(parent):
    s = skin()
    r = 1.83
    turn(
        s,
        "ceramic-white",
        [
            (0, 5.741),
            (0.988, 5.833),
            (1.609, 6.126),
            (1.785, 6.216),
            (r, 6.278),
            (r, 31.958),
            (1.821, 32.027),
            (1.779, 32.103),
            (0.73, 33.036),
            (0.618, 33.115),
            (0.443, 33.18),
            (0.281, 33.218),
            (0, 33.247),
        ],
        224,
    )
    for z in (
        6.312,
        8.371,
        10.574,
        12.726,
        14.815,
        16.884,
        18.948,
        21.113,
        23.209,
        25.364,
        27.512,
        29.701,
        31.854,
    ):
        ring(s, "ivory", 1.829, z, 0.0075, 176, 8)
    for z, r0, w in (
        (6.257, 1.831, 0.031),
        (19.372, 1.833, 0.041),
        (19.415, 1.833, 0.015),
        (31.913, 1.831, 0.034),
    ):
        band(s, "ivory", r0, z, w, 192)
    for i in range(52):
        a = tau * (i + 0.1) / 52
        bolt(s, "titanium", a, 1.828, 31.834, 0.024, 0.009, n=8)
        bolt(s, "steel", a, 1.828, 6.377, 0.019, 0.01)
        if i % 13 == 2:
            hatch(s, a, 31.592, 0.189, 0.239, r, "enamel")
    drum(s, "ivory", 0.148, 33.212, 33.267, 64, bevel=0.021)
    drum(s, "steel", 0.031, 33.263, 33.487, 28)
    drum(s, "enamel", 0.036, 33.455, 33.5, 36, bevel=0.009)
    finish(s, "hopper-tank", parent)
    # A single low wordmark. The other elevation has the exposed tube and clips.
    s = skin()
    spacex(s, 0, 1.842, 11.347, 1.278, True)
    finish(s, "hopper-wordmark", parent)
    s = skin()
    a = pi + 0.632
    for dx in (-0.035, 0.035):
        rod(s, "steel", radial(a, 1.899, 6.094, dx), radial(a, 1.899, 31.892, dx), 0.0335, 16)
    for j in range(44):
        z = 6.439 + j * 0.585
        plate(s, "ivory", a, 1.85, z, 0.166, 0.082, 0.093, 0.016)
        plate(s, "gold-wrap", a, 1.929, z, 0.198, 0.055, 0.028, 0.009)
        for d in (-1, 1):
            bolt(s, "steel", a, 1.929, z, 0.013, 0.024, d * 0.08)
    for z in (6.479, 16.039, 25.168, 31.799):
        plate(s, "titanium", a, 1.901, z, 0.197, 0.302, 0.146, 0.035)
        plate(s, "gold-wrap", a, 1.973, z, 0.156, 0.118, 0.017, 0.006)
    for d in (-1, 1):
        t = a + d * 0.19
        pipe(s, "steel", [radial(a, 1.91, 16.064), radial(t, 1.927, 16.063), radial(t, 1.949, 16.224)], 0.029)
        bolt(s, "titanium", t, 1.812, 16.238, 0.124, 0.178, n=32)
        bolt(s, "rim", t, 1.986, 16.238, 0.092, 0.045, n=24)
        bolt(s, "shadow", t, 2.025, 16.238, 0.061, 0.027, n=32)
    finish(s, "exposed-vertical-line", parent)


def gas_pack(parent, a):
    s = skin()
    # Two horizontal dark pressure bottles either side of a gold strap.
    for z in (5.465, 5.904):
        x = 1.502
        tube(
            s,
            "cfrp",
            [radial(a, 2.581, z, u * x) for u in (-1, -0.98, -0.953, -0.907, 0.907, 0.953, 0.98, 1)],
            [0.064, 0.126, 0.177, 0.204, 0.204, 0.177, 0.126, 0.064],
            48,
        )
        for j in range(-11, 12):
            t = 0.104 * j
            if j:
                rod(
                    s,
                    "carbon-satin",
                    radial(a, 2.581, z, t - 0.004),
                    radial(a, 2.581, z, t + 0.004),
                    0.205,
                    40,
                )
        for dx in (-1.313, 0, 1.313):
            rod(
                s,
                "gold-wrap" if not dx else "engine-alloy",
                radial(a, 2.581, z, dx - 0.057),
                radial(a, 2.581, z, dx + 0.057),
                0.211,
                48,
            )
        for d in (-1, 1):
            rod(s, "brass", radial(a, 2.581, z, d * 1.482), radial(a, 2.581, z, d * 1.612), 0.066, 16)
            plate(s, "gantry-blue", a, 2.527, z, 0.107, 0.394, 0.309, 0.043, d * 1.576)
            pipe(
                s,
                "steel",
                [
                    radial(a, 2.581, z, d * 1.608),
                    radial(a, 2.581, z, d * 1.698),
                    radial(a, 2.361, z - 0.163, d * 1.728),
                    radial(a, 2.276, 5.224, d * 1.22),
                ],
                0.018,
                12,
            )
    for d in (-1, 1):
        brace(
            s,
            "brace-blue",
            radial(a, 2.587, 6.153, d * 1.575),
            radial(a, 1.319, 6.199, d * 1.269),
            0.105,
            0.104,
            a,
        )
        plate(s, "pin-blue", a, 2.403, 5.607, 0.097, 1.256, 0.242, 0.022, d * 1.576)
        bolt(s, "steel", a, 2.544, 6.162, 0.042, 0.024, d * 1.576)
    finish(s, "double-bottle-rack", parent)


def grass_cage(first):
    s = skin()
    turn(
        s,
        "gantry-blue",
        [
            (1.311, 5.973),
            (1.827, 6.045),
            (2.132, 6.085),
            (2.136, 6.201),
            (2.061, 6.238),
            (1.771, 6.246),
            (1.722, 6.213),
        ],
        144,
    )
    for z, r, key in (
        (6.164, 2.13, "pin-blue"),
        (6.244, 1.837, "brushed-aluminium"),
        (5.976, 1.498, "engine-alloy"),
    ):
        ring(s, key, r, z, 0.041, 144)
    for j in range(68):
        a = tau * j / 68
        x, y, z = radial(a, 1.952, 6.208)
        drum(s, "steel", 0.031, 0, 0.047, 6, (x, y, z))
    for i in range(4):
        a = i * pi / 2
        for z, r in ((2.761, 2.407), (5.178, 2.493)):
            brace(s, "gantry-blue", radial(a, r, z, -r), radial(a, r, z, r), 0.241, 0.187, a)
            for d in (-1, 1):
                plate(s, "pin-blue", a, r, z, 0.343, 0.311, 0.278, 0.058, d * (r - 0.132))
                bolt(s, "titanium", a, r + 0.133, z, 0.061, 0.034, d * (r - 0.132), n=12)
        for d in (-1, 1):
            p = radial(a, 2.405, 2.788, 2.333 * d)
            q = radial(a, 2.49, 5.177, 2.411 * d)
            brace(s, "gantry-blue", p, q, 0.201, 0.19, a)
            brace(s, "brace-blue", radial(a, 2.414, 2.756), q, 0.136, 0.152, a)
            brace(s, "brace-blue", radial(a, 2.388, 5.201), p, 0.136, 0.152, a)
            brace(s, "gantry-blue", q, radial(a, 1.316, 6.144, 1.386 * d), 0.176, 0.16, a)
            brace(
                s,
                "gantry-blue",
                radial(a, 2.425, 2.769, d * 1.828),
                radial(a, 0.503, 3.204, d * 0.399),
                0.199,
                0.184,
                a,
            )
            for t in (0.804, 1.883):
                plate(s, "pin-blue", a, 2.413, 2.916, 0.186, 0.487, 0.246, 0.039, t * d)
                bolt(s, "steel", a, 2.532, 2.921, 0.038, 0.028, t * d)
            # Removable screen in the deck. Actual open gaps between bars.
            for j in range(14):
                r = 1.393 + j * 0.067
                rod(s, "matte-alloy", radial(a, r, 2.862, d * r), radial(a, r, 2.862), 0.009, 6)
            for j in range(21):
                dx = d * (0.041 + j * 0.105)
                rod(
                    s,
                    "matte-alloy",
                    radial(a, max(abs(dx), 1.405), 2.851, dx),
                    radial(a, 2.418, 2.851, dx),
                    0.008,
                    6,
                )
        plate(s, "gantry-blue", a, 2.498, 2.847, 0.46, 0.716, 0.373, 0.053)
        bolt(s, "brushed-aluminium", a, 2.681, 2.679, 0.083, 0.038, n=16)
        brace(s, "brace-blue", radial(a, 2.336, 5.181), radial(a, 1.986, 6.175), 0.206, 0.148, a)
        for j in range(4):
            t = a + 0.187 * (j - 1.5)
            pipe(
                s,
                "rim" if j % 2 else "matte-alloy",
                [
                    radial(t, 1.459, 5.967),
                    radial(t, 1.538, 5.284),
                    radial(t + 0.152, 1.951, 4.858),
                    radial(a, 2.309, 4.412, (j - 1.5) * 0.214),
                    radial(a, 2.294, 3.477, (j - 1.5) * 0.173),
                    radial(a, 1.588, 3.24, (j - 1.5) * 0.158),
                    radial(a, 0.658, 3.64, (j - 1.5) * 0.117),
                ],
                0.033 if j % 2 else 0.061,
                12,
            )
        # Foil-clad lines, guards and a flexible loop are prominent from beneath the rack.
        for d in (-1, 1):
            x = d * 0.202
            pipe(
                s,
                "brushed-aluminium",
                [
                    radial(a, 2.278, 5.141, x * 1.71),
                    radial(a, 2.634, 4.941, x * 1.757),
                    radial(a, 2.727, 4.603, x * 1.213),
                    radial(a, 2.628, 4.238, x * 0.893),
                    radial(a, 2.687, 3.843, x * 1.361),
                    radial(a, 2.636, 3.553, x * 0.499),
                    radial(a, 2.492, 3.057, x * 0.453),
                ],
                0.059,
                18,
            )
            pipe(
                s,
                "rim",
                [
                    radial(a, 2.421, 5.215, d * 1.495),
                    radial(a, 2.647, 4.97, d * 1.229),
                    radial(a, 2.671, 5.096, d * 0.906),
                    radial(a, 2.694, 5.059, d * 0.177),
                    radial(a, 2.791, 3.729, d * 0.248),
                    radial(a, 2.534, 3.208, d * 0.084),
                ],
                0.011,
                10,
            )
            for z, r, v in [(4.973, 2.586, 1.709), (4.317, 2.639, 0.958), (3.108, 2.509, 0.476)]:
                drum(s, "titanium", 0.072, -0.037, 0.037, 26, radial(a, r, z, x * v), 0.009)
                ring(s, "rim", 0.07, 0, 0.011, 26, 6, radial(a, r, z, x * v))
        bolt(s, "steel", a, 2.636, 2.937, 0.117, 0.107, n=28)
        bolt(s, "brass", a, 2.73, 2.937, 0.072, 0.067, n=12)
        bolt(s, "shadow", a, 2.796, 2.937, 0.052, 0.008, n=24)
    finish(s, "blue-support-cage", first)
    for i in range(4):
        gas_pack(first, pi * i / 2)


def grass_foot(parent, i):
    a = i * pi / 2 + pi / 4
    foot = node("fixed-leg-" + str(i + 1), parent, az=a, articulation="fixed-leg")
    s = skin()
    p = radial(0, 8.418, 0.214)
    joint = radial(0, 4.29, 4.966)
    x, y, _ = p
    drum(s, "matte-alloy", 0.360, 0, 0.083, 72, (x, y, 0), 0.022)
    drum(s, "brushed-aluminium", 0.316, 0.079, 0.113, 56, (x, y, 0), 0.013)
    for j in range(12):
        t = tau * j / 12
        drum(s, "steel", 0.023, 0.108, 0.134, 6, (x + 0.27 * cos(t), y + 0.27 * sin(t), 0))
    plate(s, "steel", 0, 8.392, 0.166, 0.369, 0.142, 0.286, 0.027)
    axle(s, 0, 8.418, 0.214, 0.411, 0.103)
    axle(s, 0, 4.29, 4.966, 0.602, 0.133, "gold-wrap")
    sleeved(
        s,
        p,
        joint,
        0.163,
        [
            ("brushed-aluminium", 0, 1, 1),
            ("matte-alloy", 0.018, 0.112, 1.036),
            ("titanium", 0.109, 0.115, 1.041),
            ("rim", 0.479, 0.484, 1.016),
            ("titanium", 0.88, 0.897, 1.038),
            ("steel", 0.896, 0.986, 1.043),
        ],
    )
    for d in (-1, 1):
        shoulder = radial(0, 4.29, 4.966, d * 0.208)
        anchor = radial(0, 3.66, 2.866, d * 0.308)
        axle(s, 0, 3.66, 2.866, 0.199, 0.165, "gantry-blue", d * 0.308)
        brace(s, "brace-blue", anchor, shoulder, 0.122, 0.13, 0)
        brace(s, "gantry-blue", anchor, radial(0, 2.815, 2.775, d * 0.593), 0.153, 0.218, 0)
        brace(s, "matte-alloy", shoulder, radial(0, 1.792, 3.117, d * 1.733), 0.157, 0.184, 0)
        brace(
            s,
            "matte-alloy",
            radial(0, 8.397, 0.239, d * 0.115),
            radial(0, 1.81, 2.799, d * 1.711),
            0.177,
            0.201,
            0,
        )
        brace(
            s,
            "gold-wrap",
            radial(0, 4.211, 4.725, d * 0.096),
            radial(0, 4.404, 4.924, d * 0.096),
            0.082,
            0.233,
            0,
        )
    sleeved(
        s,
        radial(0, 3.655, 2.857),
        radial(0, 3.34, 5.371),
        0.167,
        [("cfrp", 0, 0.892, 1), ("titanium", 0.847, 0.93, 1.074), ("steel", 0.926, 1, 0.801)],
    )
    axle(s, 0, 3.66, 2.866, 0.372, 0.179, "gantry-blue")
    sleeved(
        s,
        radial(0, 3.011, 5.574),
        joint,
        0.099,
        [
            ("rim", 0, 1, 0.474),
            ("pin-blue", 0, 0.618, 1),
            ("steel", 0.573, 0.633, 1.046),
            ("gold-wrap", 0.03, 0.061, 1.026),
        ],
    )
    brace(s, "brace-blue", radial(0, 3.016, 5.579), radial(0, 3.397, 5.197), 0.216, 0.216, 0)
    for d in (-1, 1):
        pipe(
            s,
            "titanium",
            [
                radial(0, 2.779, 5.406, d * 0.199),
                radial(0, 3.008, 5.781, d * 0.099),
                radial(0, 3.426, 5.617, d * 0.054),
                radial(0, 3.621, 5.255, d * 0.035),
            ],
            0.013,
            8,
        )
    finish(s, "raked-beams-and-cylinder", foot)


def hopper_merlin(first):
    engine = node("hopper-merlin", first, (0, 0, 1.274))
    merlin(engine)
    g = next(c for c in engine.children if c["part"] == "engine-gimbal")
    s = skin()

    # Soot-dark lower jacket over the reusable workshop bell.
    def jacket(t):
        return 0.444 * (1 - 0.33 * t - 0.87 * t * t + 0.46 * t**4) + 0.011

    turn(s, "blue-bell", [(jacket(u), 1.18 * (u - 1)) for u in circle(0.016, 0.72, 34)], 96)
    for t in (0.327, 0.508, 0.717):
        band(s, "steel", jacket(t) + 0.006, 1.18 * (t - 1), 0.024, 112)
    finish(s, "dark-nozzle-jacket", g)
    s = skin()
    drum(s, "engine-alloy", 0.376, 3.084, 3.701, 72, bevel=0.082)
    for z, r in ((3.121, 0.358), (3.488, 0.376), (3.627, 0.369)):
        ring(s, "titanium", r, z, 0.031, 64)
    for j in range(8):
        a = j * tau / 8
        rod(s, "steel", radial(a, 0.302, 3.187), radial(a, 0.788, 3.23), 0.063, 16)
        rod(s, "gantry-blue", radial(a, 0.567, 3.289), radial(a, 1.392, 6.067), 0.093, 20)
        pipe(
            s,
            "matte-alloy",
            [
                radial(a, 0.249, 3.395),
                radial(a, 0.421, 3.909),
                radial(a, 0.948, 5.026),
                radial(a + 0.263, 1.134, 5.521),
                radial(a + 0.263, 1.043, 6.014),
            ],
            0.077,
            16,
        )
    ring(s, "brace-blue", 0.647, 3.237, 0.096, 72, 10)
    finish(s, "exposed-single-drive-mount", first)


def grasshopper(root):
    first = node("test-article", root)
    grass_tank(first)
    grass_cage(first)
    hopper_merlin(first)
    for i in range(4):
        grass_foot(first, i)
