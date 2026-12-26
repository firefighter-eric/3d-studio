"""Starbase Pad 2 launch mount. Exterior study, local zero at the bridge soffit.

Twenty linked cassettes span the gaps between adjacent outer engine bells.
The two supply heads, shields and service stairs stay with the ground assembly.
"""

finishes.update(
    {
        "m2-plate": ("777777", 0.541, 0.525),
        "m2-stain": ("6a6461", 0.411, 0.644),
        "m2-oxide": ("635550", 0.425, 0.683),
        "m2-cap": ("bcb8b4", 0.446, 0.423),
        "m2-liner": ("4c4646", 0.539, 0.571),
        "m2-hood": ("bcbec0", 0.421, 0.488),
        "m2-light": ("dbdcda", 0.403, 0.404),
        "m2-foil": ("9c9fa2", 0.585, 0.433),
        "m2-door": ("737373", 0.446, 0.397),
        "m2-streak": ("85807b", 0.238, 0.654),
    }
)


def m2_transition(s, key, inner, outer, lo, hi, a, b, n=11):
    # Radial webs and the transition from the round throat to the four edge beams.
    def pt(r, t, z):
        if r < 0:
            r = -r / max(abs(cos(t)), abs(sin(t)))
        return radial(t, r, z)

    rings = []
    for t in circle(a, b, n):
        rings.append([pt(inner, t, lo), pt(inner, t, hi), pt(outer, t, hi), pt(outer, t, lo)])
    loft(s, key, rings, caps=True, smooth=False)


def m2_water_tiles(parent):
    deck = node("m2-top-deck", parent)
    # One linked 1 m wear tile with 36 real counterbores. The dark visible
    # plane is below all openings, leaving parallax in the angled close-ups.
    s = skin()
    for j in range(6):
        for k in range(6):
            x, y = (j - 2.5) * 0.166, (k - 2.5) * 0.166
            # Include all four corners, even on the perimeter of a tile.
            dirs = [(cos(a), sin(a)) for a in [i * pi / 8 for i in range(16)]]
            rims = [
                [
                    (x + u * 0.083 / max(abs(u), abs(v)), y + v * 0.083 / max(abs(u), abs(v)), 0)
                    for u, v in dirs
                ]
            ]
            for r, z in ((0.019, 0), (0.013, -0.005), (0.013, -0.029)):
                rims.append([(x + r * u, y + r * v, z) for u, v in dirs])
            loft(s, "m2-plate", rims[:2], smooth=False)
            loft(s, "sb-zinc", rims[1:3])
            loft(s, "m2-liner", rims[2:])
    box(s, "sb-black", (0, 0, -0.05), (0.996, 0.996, 0.041), bevel=0.004)
    for d in (-1, 1):
        for k in range(2):
            c = (d * 0.495, 0, -0.016)
            box(s, "m2-liner", c if not k else (c[1], c[0], c[2]), (0.006, 0.99, 0.032), k * pi / 2)
    src = None
    i = 0
    for a in range(-11, 11):
        for b in range(-11, 11):
            if abs(a + 0.5) < 7 and abs(b + 0.5) < 7:
                continue
            at = (a + 0.5, b + 0.5, 8.42)
            i += 1
            if src:
                sb_link(src, deck, "m2-plate", i, at)
            else:
                src = finish(s, "m2-plate-01", deck, at)
    deck["panels"] = i
    deck["holesPerPanel"] = 36
    # Plate seams, cap strips and triangular corner keys.
    s = skin()
    for x in (-9, -7, 0, 7, 9):
        for sign in (-1, 1):
            for i in range(7, 11):
                box(s, "sb-shoe", (x, sign * (i + 0.5), 8.421), (0.024, 0.993, 0.009))
                box(s, "sb-shoe", (sign * (i + 0.5), x, 8.421), (0.993, 0.024, 0.009))
    for d in (-1, 1):
        for x in (-10.817, 10.817):
            sb_bolts(s, (x, d * 0.13, 8.42), (x, 10.877 * d, 8.42), 34, 0.026, 0.02)
            sb_bolts(s, (d * 0.13, x, 8.42), (10.877 * d, x, 8.42), 34, 0.026, 0.02)
    finish(s, "m2-deck-trim", parent)


def m2_base(parent):
    # Three levels. Clear the opening all the way through the underside.
    base = node("m2-bridge", parent)
    s = skin()
    for d in (-1, 1):
        for x in (-10.19, 10.19):
            box(s, "sb-flange", (x, d * 8.252, 0.48), (1.61, 4.827, 0.96), bevel=0.045)
            box(s, "sb-shadow", (x, d * 8.252, 0.164), (1.84, 5.08, 0.328), bevel=0.028)
            for j in range(8):
                box(s, "sb-shoe", (x, d * (6.368 + 0.54 * j), 0.475), (1.715, 0.117, 0.654), bevel=0.012)
    for i in range(4):
        a = i * pi / 2
        for z, h, r, w in (
            (0.207, 0.414, 10.569, 21.895),
            (4.112, 0.396, 10.67, 21.932),
            (7.619, 0.527, 10.66, 21.971),
            (8.108, 0.413, 10.737, 22),
        ):
            plate(s, "sb-primer", a, r, z, w, h, 0.51, 0.026)
        # The side beam appears as a deep, dark face above the trench.
        plate(s, "sb-flange", a, 10.53, 3.819, 21.13, 6.978, 0.536, 0.072)
        for j in range(12):
            u = (j - 5.5) * 1.745
            for z, h in ((2.171, 3.444), (5.833, 2.894)):
                plate(s, "sb-flange" if (j + i) % 4 else "sb-primer", a, 10.819, z, 1.72, h, 0.052, 0.014, u)
                for e in (-1, 1):
                    for f in (-1, 1):
                        bolt(s, "sb-shoe", a, 10.842, z + f * (h / 2 - 0.117), 0.037, 0.026, u + 0.746 * e)
            for k in (-1, 1):
                u1 = u + 0.825 * k
                plate(s, "sb-primer", a, 10.87, 7.136, 0.083, 0.725, 0.143, 0.013, u1)
        for t in range(16):
            sb_line(
                s,
                "sb-flange",
                radial(a, 9.1, 7.71, (t - 7.5) * 1.257),
                radial(a, 10.95, 8.061, (t - 7.5) * 1.257),
                0.144,
                0.361,
                True,
            )
        for r, lo, hi in ((5.309, 0.097, 4.248), (5.269, 4.248, 7.931), (5.187, 7.931, 8.346)):
            m2_transition(s, "sb-shadow", r, -10.82, lo, hi, a - pi / 4, a + pi / 4, 56)
    finish(s, "m2-edge-beams", base)
    s = skin()
    for z in (0.423, 2.158, 4.176, 6.339, 7.817):
        turn(
            s,
            "sb-shoe",
            [
                (5.456, z - 0.09),
                (5.148, z - 0.09),
                (5.125, z - 0.067),
                (5.125, z + 0.067),
                (5.148, z + 0.09),
                (5.456, z + 0.09),
            ],
            192,
        )
    for z in (1.667, 3.778, 5.846):
        ring(s, "sb-warm", 5.197, z, 0.111, 192, 12)
    finish(s, "m2-throat-rings", base)
    s = skin()
    for t in range(-1, 2):
        a = t * 0.1034
        m2_transition(
            s, "m2-liner" if t else "sb-flange", 5.277, 5.346, 0.271, 7.776, a - 0.0503, a + 0.0503, 7
        )
        for z in (0.677, 2.481, 4.531, 6.751):
            bolt(s, "sb-rail", a, 5.232, z, 0.03, 0.084)
    for d in (-1, 1):
        a = 0.149 * d
        plate(s, "sb-shadow", a, 5.198, 3.964, 0.063, 7.491, 0.204, 0.011)
        sb_line(s, "sb-primer", radial(a, 5.41, 0.317), radial(a, 10.713, 0.317), 0.291, 0.623, True)
    for j in range(6):
        a = (j - 2.5) * 0.049
        bolt(s, "sb-rail", a, 5.087, 5.259, 0.104, 0.224, n=16)
        bolt(s, "sb-black", a, 5.079, 5.259, 0.073, 0.018, n=16)
    src = finish(s, "m2-flame-liner-01", base)
    for i in range(1, 20):
        sb_link(src, base, "m2-flame-liner", i + 1, origin, i * pi / 10)


def m2_one_arm(parent):
    # A sector centred between two engine sockets. The rounded pad ends
    # 1 mm below the mesh of the common heat shield at world Z 17.439.
    sector = node("m2-station-01", parent)
    s = skin()
    for d in (-1, 1):
        a, b = sorted((0.071 * d, pi * 0.05 * d))
        # Split the surface at the corner of the square for the key sectors.
        m2_transition(s, "m2-stain", 5.212, 6.89, 8.346, 8.418, a, b, 8)
        m2_transition(s, "sb-primer", 5.223, 5.351, 8.232, 8.379, a, b, 7)
        x = d * 0.391
        box(s, "sb-primer", (x, -6.089, 8.436), (0.082, 1.726, 0.143), bevel=0.011)
        sb_bolts(s, (x, -5.343, 8.504), (x, -6.818, 8.504), 7, 0.025, 0.024)
        for i in range(8):
            y = -5.349 - i * 0.206
            for k in range(2):
                px = x + d * (0.107 + 0.118 * k)
                drum(s, "sb-warm", 0.023, 8.416, 8.422, 12, (px, y, 0))
                drum(s, "sb-black", 0.016, 8.421, 8.424, 12, (px, y, 0))
    box(s, "sb-black", (0, -6.052, 8.365), (0.715, 1.669, 0.047))
    # Guides and the fixed rear of each cassette.
    for d in (-1, 1):
        x = 0.279 * d
        box(s, "sb-flange", (x, -6.164, 8.452), (0.099, 1.411, 0.152), bevel=0.012)
        rod(s, "sb-zinc", (x, -5.414, 8.532), (x, -6.795, 8.532), 0.028, 12)
    for i in range(6):
        box(s, "sb-flange", (0, -6.478 - 0.074 * i, 8.504), (0.449, 0.042, 0.204), bevel=0.009)
    finish(s, "m2-guide", sector)
    slide = node("m2-slider", sector, inspectionOffset=[0, 0, 1.116], radius=4.2, padTop=8.738)
    s = skin()
    # Bridging fork, replaceable contact shoe, trunnion, side cheeks.
    box(s, "sb-flange", (0, -4.771, 8.509), (0.303, 1.319, 0.167), bevel=0.031)
    box(s, "sb-shoe", (0, -4.209, 8.625), (0.152, 0.241, 0.084), bevel=0.014)
    box(s, "m2-oxide", (0, -4.2, 8.684), (0.141, 0.174, 0.051), bevel=0.014)
    box(s, "sb-zinc", (0, -4.2, 8.721), (0.13, 0.151, 0.034), bevel=0.009)
    for d in (-1, 1):
        x = d * 0.053
        box(s, "m2-liner", (x, -4.878, 8.451), (0.055, 1.285, 0.167), bevel=0.018)
        box(s, "sb-shoe", (x, -4.85, 8.612), (0.048, 0.941, 0.049), bevel=0.014)
        for j in range(5):
            drum(s, "titanium", 0.017, 8.63, 8.651, 6, (x, -4.487 - 0.135 * j, 0))
        rod(s, "sb-flange", (0, -5.185, 8.566), (d * 0.219, -5.185, 8.566), 0.126, 32)
        rod(s, "sb-zinc", (d * 0.218, -5.185, 8.566), (d * 0.234, -5.185, 8.566), 0.091, 32)
        rod(s, "m2-liner", (d * 0.234, -5.185, 8.566), (d * 0.242, -5.185, 8.566), 0.052, 6)
        for z in (8.466, 8.573):
            rod(s, "titanium", (d * 0.148, -5.297, z), (d * 0.148, -5.693, z), 0.053, 20)
    box(s, "sb-shoe", (0, -5.422, 8.559), (0.403, 0.41, 0.212), bevel=0.025)
    finish(s, "m2-jaw", slide)
    # Folding cover pivots above the guide bridge, clear of the two BQDs.
    s = skin()
    for d in (-1, 1):
        x = 0.277 * d
        sb_line(s, "sb-primer", (x, 0.035, -0.071), (x, 1.106, 0.025), 0.041, 0.116)
    box(s, "m2-stain", (0, 0.58, 0.025), (0.611, 1.193, 0.071), bevel=0.024, tilt=0.082)
    for j in range(5):
        box(s, "m2-oxide", (0, 0.138 + j * 0.202, 0.031 + j * 0.0166), (0.56, 0.015, 0.013), bevel=0.005)
    rod(s, "sb-rail", (-0.41, 0, 0), (0.41, 0, 0), 0.081, 24)
    finish(s, "m2-arm-visor", sector, (0, -6.791, 8.806), inspectionTurn=[-0.061, 0, 0])
    return sector


def m2_stations(parent):
    group = node("m2-cartridges", parent)
    src = m2_one_arm(group)
    for i in range(1, 20):
        sb_link(src, group, "m2-station", i + 1, origin, i * pi / 10)
    s = skin()
    # Constant-width cap ring around the twenty slots. Stop at the square
    # tile bed and split at the corners to preserve the straight seam.
    for i in range(40):
        a = i * pi / 20
        m2_transition(
            s,
            "m2-plate" if i % 3 else "m2-streak",
            6.89,
            -6.993,
            8.346,
            8.416,
            a + 0.00049,
            a + pi / 20 - 0.00049,
            10,
        )
    finish(s, "m2-corner-fills", parent)


def m2_head(parent):
    # The nominal stand-off is deliberate. Contact planes match the lip and
    # the auxiliary passages on the separate flight article to within 2 mm.
    slide = node("m2-bqd-slide", parent, (0, 0, 10.934), inspectionOffset=[0, 0, 1.467], faceRadius=4.75)
    s = skin()
    outline = [
        (-0.317, -0.535),
        (0.317, -0.535),
        (0.494, -0.348),
        (0.494, 0.194),
        (0.31, 0.822),
        (0.156, 0.931),
        (-0.156, 0.931),
        (-0.31, 0.822),
        (-0.494, 0.194),
        (-0.494, -0.348),
    ]
    for key, r, end, scale in (
        ("sb-zinc", 4.844, 4.881, 0.952),
        ("sb-rail", 4.881, 5.076, 1.04),
        ("sb-shadow", 5.076, 5.146, 0.882),
    ):
        loft(
            s,
            key,
            [
                [(x * size, -y, z * size) for x, z in outline]
                for y, size in (
                    (r, 0.972 * scale),
                    (r + 0.01, scale),
                    (end - 0.01, scale),
                    (end, 0.978 * scale),
                )
            ],
            caps=True,
            smooth=False,
        )
    for x, z, r, n in (
        (0, 0, 0.267, 80),
        (-0.153, 0.419, 0.086, 48),
        (0.153, 0.419, 0.086, 48),
        (-0.154, 0.631, 0.057, 36),
        (0.154, 0.631, 0.057, 36),
    ):
        # Collar on a concentric, slightly recessed end face.
        for key, d, h, k in (
            ("sb-primer", 4.794, 0.062, 1.084),
            ("titanium", 4.773, 0.027, 1),
            ("carbon", 4.756, 0.022, 0.902),
        ):
            bolt(s, key, 0, d, z, r * k, h, x, n)
        for key, a, b in (("rim", 0.913, 0.724), ("sb-shadow", 0.724, 0.568)):
            rings = [
                [(x + r * k * cos(i * tau / n), -y, z + r * k * sin(i * tau / n)) for i in reversed(range(n))]
                for k, y in ((a, 4.758), (a - 0.018, 4.75), (b + 0.018, 4.75), (b, 4.759))
            ]
            loft(s, key, rings)
        bolt(s, "sb-black", 0, 4.752, z, r * 0.574, 0.015, x, n)
    for j in range(16):
        a = j * pi / 8
        x, z = 0.343 * sin(a), 0.343 * cos(a)
        bolt(s, "sb-flange", 0, 4.813, z, 0.029, 0.051, x, 12)
        bolt(s, "sb-cap", 0, 4.796, z, 0.019, 0.031, x)
    for start, length, r, key in (
        (5.11, 0.23, 0.384, "m2-oxide"),
        (5.299, 0.441, 0.32, "sb-zinc"),
        (5.724, 0.291, 0.344, "titanium"),
        (5.972, 1.046, 0.313, "sb-rail"),
    ):
        bolt(s, key, 0, start, 0, r, length, n=64)
    for j in range(14):
        bolt(s, "sb-flange", 0, 5.333 + j * 0.026, 0, 0.334, 0.012, n=40)
    for d in (-1, 1):
        for j in range(2):
            x = (0.226 + 0.081 * j) * d
            pipe(
                s,
                "sb-shoe" if j else "sb-zinc",
                [
                    (x, -5.03, 0.478),
                    (x, -5.287, 0.463),
                    (x * 1.56, -5.549, 0.322),
                    (x * 1.56, -6.428, 0.322),
                    (x * 1.32, -6.739, 0.107),
                ],
                0.052,
                12,
            )
        for r in (5.57, 6.217):
            box(s, "sb-rail", (d * 0.407, -r, 0.349), (0.249, 0.049, 0.133), bevel=0.017)
        rod(s, "sb-primer", (d * 0.285, -5.064, -0.277), (d * 0.285, -6.536, -0.277), 0.086, 18)
    finish(s, "m2-bqd-fitting", slide)


def m2_hood(parent):
    # Folded silver cheeks over the service stair. Profile is sized from
    # the near-side silhouette rather than assuming a square equipment hut.
    s = skin()
    profile = [
        (5.928, 0.996, 13.097),
        (6.048, 1.039, 13.227),
        (7.513, 1.122, 13.194),
        (7.882, 1.181, 13.111),
        (8.48, 1.226, 12.751),
        (9.827, 1.347, 11.808),
        (11.937, 1.461, 9.801),
        (12.67, 1.511, 8.97),
    ]

    def section(r, w, z):
        return [
            (-w, -r, z - 0.207),
            (-w + 0.186, -r, z),
            (w - 0.186, -r, z),
            (w, -r, z - 0.207),
            (w - 0.062, -r, z - 0.234),
            (w - 0.2, -r, z - 0.079),
            (0.197 - w, -r, z - 0.079),
            (0.062 - w, -r, z - 0.233),
        ]

    for i, (p, q) in enumerate(zip(profile, profile[1:])):
        loft(
            s,
            "m2-light" if i % 3 else "m2-hood",
            [section(*p)[::-1], section(*q)[::-1]],
            caps=True,
            smooth=False,
        )
        for d in (-1, 1):

            def side(r, w, z):
                base = 8.415 if r < 11.4 else 8.332
                return [
                    (d * w, -r, base),
                    (d * w, -r, z - 0.19),
                    (d * (w - 0.093), -r, z - 0.19),
                    (d * (w - 0.093), -r, base),
                ][::d]

            loft(s, "m2-hood" if i % 3 else "m2-foil", [side(*p), side(*q)], caps=True, smooth=False)
            a, w, z = p
            b, u, h = q
            sb_line(
                s, "sb-zinc", (d * (w - 0.084), -a, z - 0.092), (d * (u - 0.084), -b, h - 0.092), 0.069, 0.071
            )
            sb_line(s, "sb-cap", (d * w, -a, 8.445), (d * u, -b, 8.445), 0.058, 0.106)
            sb_line(s, "m2-cap", (d * (w + 0.006), -a, 8.447), (d * (w + 0.006), -a, z - 0.244), 0.037, 0.049)
            for j in range(max(1, int((z - 8.56) / 0.342))):
                rod(
                    s,
                    "sb-rail",
                    (d * w, -a, 8.618 + 0.342 * j),
                    (d * (w + 0.051), -a, 8.618 + 0.342 * j),
                    0.018,
                    8,
                )
        a, w, z = p
        sb_line(s, "sb-cap", (-w + 0.18, -a, z), (w - 0.18, -a, z), 0.036, 0.022)
    # Stiffener grid around the mouth. Aperture is left open for the head.
    for d in (-1, 1):
        box(s, "m2-foil", (d * 0.835, -6.015, 10.783), (0.347, 0.224, 4.588), bevel=0.029)
        box(s, "m2-cap", (d * 0.678, -5.862, 11.287), (0.094, 0.089, 2.452), bevel=0.017)
        for j in range(11):
            bolt(s, "sb-cap", 0, 5.839, 10.103 + 0.221 * j, 0.024, 0.032, d * 0.678, 8)
        # Sensors under the overhanging visor.
        box(s, "sb-rail", (d * 0.522, -5.951, 12.637), (0.382, 0.411, 0.209), bevel=0.025)
        bolt(s, "sb-flange", 0, 5.713, 12.592, 0.112, 0.139, d * 0.522, 24)
        bolt(s, "sb-glass", 0, 5.684, 12.592, 0.078, 0.047, d * 0.522, 24)
        bolt(s, "sb-shadow", 0, 5.679, 12.592, 0.052, 0.017, d * 0.522, 24)
        for r in (6.441, 7.163, 7.857):
            rod(s, "sb-flange", (d * 0.547, -r, 8.403), (d * 0.547, -r, 10.498), 0.092, 12)
        sb_line(s, "sb-flange", (d * 0.557, -6.223, 10.421), (d * 0.557, -8.252, 10.421), 0.14, 0.24, True)
    box(s, "m2-hood", (0, -6.086, 12.574), (1.483, 0.248, 0.942), bevel=0.038)
    box(s, "m2-hood", (0, -6.052, 9.371), (1.73, 0.188, 1.824), bevel=0.025)
    box(s, "sb-black", (0, -8.919, 10.537), (1.988, 0.216, 3.417), bevel=0.03)
    for r in (7.371, 7.64, 7.918):
        bolt(s, "sb-shoe", 0, r, 10.934, 0.46, 0.373, n=48)
    finish(s, "m2-bqd-shell", parent)
    # A shutter rises in front of the parked head. Overlapping end stops and
    # a shallow track keep the beam of daylight out at both ends.
    s = skin()
    box(s, "m2-door", (0, -5.888, 9.235), (1.272, 0.091, 2.077), bevel=0.015)
    for j in range(10):
        box(
            s,
            "m2-foil" if j % 4 else "m2-cap",
            (0, -5.822, 8.317 + j * 0.205),
            (1.236, 0.058, 0.196),
            bevel=0.012,
        )
        for d in (-1, 1):
            bolt(s, "sb-shoe", 0, 5.775, 8.317 + j * 0.205, 0.015, 0.024, d * 0.546, 8)
    finish(s, "m2-bqd-shutter", parent, inspectionOffset=[0, 1.954, 0])
    s = skin()
    sb_steps(s, (0, -12.57, 8.423), (0, -9.056, 10.428), 1.088, 12)
    sb_walk(s, 0, -8.484, 10.428, 1.362, 1.103, "rl")
    # The rear landing cantilevers over the front of the bunker.
    box(s, "sb-primer", (0, -11.779, 8.298), (2.862, 2.284, 0.213), bevel=0.033)
    box(s, "m2-hood", (0, -12.63, 8.592), (2.987, 0.184, 0.625), bevel=0.042)
    finish(s, "m2-access-stair", parent)


def launch_mount_two(root):
    m2_base(root)
    m2_water_tiles(root)
    m2_stations(root)
    pair = node("m2-quick-disconnects", root, halfAngle=0.316, centerZ=10.934)
    first = node("m2-bqd-01", pair, az=-0.316)
    m2_head(first)
    m2_hood(first)
    sb_link(first, pair, "m2-bqd", 2, origin, 0.316)
