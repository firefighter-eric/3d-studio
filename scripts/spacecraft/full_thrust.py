"""B1019 as photographed before its first landing, December 2015."""

finishes.update(
    {
        "coated-alloy": ("e7e6e1", 0.29, 0.421),
        "matte-white": ("efefec", 0.115, 0.522),
        "steel-band": ("bfbbae", 0.934, 0.198),
        "carbon-liner": ("323136", 0.334, 0.456),
    }
)


def aluminium_fin(parent, i, a, h):
    pivot = node("grid-fin-" + str(i), parent, radial(a, 2.038, h), a, articulation="grid-fin", azimuth=a)
    s = skin()

    # Early aluminium frame tapers in at both ends. Clip each strip to the octagon.
    def strut(p, q, half, depth, mat):
        direction = Vector(q) - Vector(p)
        w = Vector((-direction[1], direction[0])).normalized() * half
        border = [Vector(p) + w, Vector(p) - w, Vector(q) - w, Vector(q) + w]
        loft(
            s,
            mat,
            [[(x, y, z - 0.863) for x, z in reversed(border)] for y in (-depth, depth)],
            smooth=False,
            caps=True,
        )

    outline = [
        (-0.563, -0.526),
        (-0.39, -0.689),
        (0.39, -0.689),
        (0.563, -0.526),
        (0.563, 0.516),
        (0.304, 0.725),
        (-0.304, 0.725),
        (-0.563, 0.516),
    ]
    for p, q in zip(outline, outline[1:] + outline[:1]):
        strut(p, q, 0.027, 0.12, "coated-alloy")
        rod(s, "ivory", (p[0], -0.118, p[1] - 0.863), (q[0], -0.118, q[1] - 0.863), 0.013, 10)
    for sign in (-1, 1):
        for k in range(-8, 9):
            line = k * 0.182
            crossings = []
            for p, q in zip(outline, outline[1:] + outline[:1]):
                f = p[1] - sign * p[0] - line
                g = q[1] - sign * q[0] - line
                if (f < 0) != (g < 0):
                    crossings.append(Vector(p).lerp(Vector(q), f / (f - g)))
            if len(crossings) == 2:
                strut(crossings[0], crossings[1], 0.007, 0.102, "coated-alloy")
    for d in (-1, 1):
        box(s, "coated-alloy", (d * 0.211, 0, -0.055), (0.127, 0.295, 0.414), bevel=0.046)
        rod(s, "titanium", (d * 0.227, 0, -0.082), (d * 0.327, 0, -0.082), 0.105, 28)
        rod(s, "steel", (d * 0.305, 0, -0.082), (d * 0.354, 0, -0.082), 0.066, 8)
        for k in range(6):
            t = k * pi / 3
            rod(
                s,
                "steel",
                (d * 0.271, 0.117 * cos(t), -0.077 + 0.117 * sin(t)),
                (d * 0.286, 0.117 * cos(t), -0.077 + 0.117 * sin(t)),
                0.009,
                8,
            )
    rod(s, "steel", (-0.233, 0, -0.082), (0.239, 0, -0.082), 0.081, 32)
    box(s, "enamel", (0, 0.009, 0.043), (0.211, 0.31, 0.273), bevel=0.046)
    rod(s, "titanium", (0, -0.044, 0.042), (0, 0.276, 0.042), 0.117, 32)
    finish(s, "chamfered-aluminium-lattice", pivot)


def first_return_leg(parent, i, a):
    # The long A-frame surrounds the independent telescopic shaft and its dark lining.
    leg = node(
        "landing-leg-" + str(i), parent, radial(a, 1.843, 2.269), a, articulation="landing-leg", azimuth=a
    )
    brace = node("leg-brace-" + str(i), parent, radial(a, 1.94, 6.76), a, articulation="leg-brace", azimuth=a)
    s = skin()
    for z, r, high, paint in (
        (0, 0.185, 1.16, "carbon-liner"),
        (1.10, 0.154, 2.137, "titanium"),
        (2.095, 0.117, 3.388, "steel"),
    ):
        drum(s, paint, r, z, high, 56, bevel=0.018)
        ring(s, "seal", r, high - 0.042, 0.011, 48)
    finish(s, "coaxial-leg-damper", brace)
    s = skin()
    sections = [
        (-0.426, 0.964, 0.204),
        (-0.341, 1.013, 0.294),
        (0.199, 1.004, 0.344),
        (1.76, 0.841, 0.384),
        (4.50, 0.606, 0.392),
        (6.577, 0.431, 0.376),
        (7.359, 0.378, 0.314),
        (7.745, 0.298, 0.293),
        (7.892, 0.211, 0.253),
    ]
    for d in (-1, 1):

        def loc(z, w, depth, k, v):
            x = d * w * k
            return (x, 1.843 - sqrt(1.851**2 - x * x) - depth * v, z)

        rows = []
        for z, w, t in sections:
            rows.append(
                [
                    loc(z, w, t, k, v)
                    for k, v in (
                        (0.326, 0.832),
                        (0.471, 1),
                        (0.909, 0.882),
                        (1, 0.718),
                        (1, 0.182),
                        (0.647, 0.109),
                        (0.378, 0.248),
                    )
                ][::d]
            )
        loft(s, "matte-white", rows, caps=True)
        for k, v in ((0.417, 0.811), (0.939, 0.736)):
            tube(s, "ivory", [loc(z, w, t, k, v) for z, w, t in sections], 0.024)
        for z, w, t in sections[1:7]:
            x, y, h = loc(z, w, t, 0.814, 0.965)
            rod(s, "steel", (x, y + 0.047, h), (x, y - 0.006, h), 0.012, 8)
        box(s, "carbon-liner", (d * 0.807, -0.058, 0), (0.324, 0.226, 0.421), bevel=0.04)
        for q, size, f in ((0.902, 0.14, "titanium"), (0.962, 0.114, "ivory"), (0.99, 0.076, "steel")):
            rod(s, f, (d * 0.753, -0.083, 0.042), (d * q, -0.083, 0.042), size, 24 if q < 0.98 else 6)
    for key, off in (("carbon-liner", 0.084), ("ceramic-white", 0.009)):
        rows = []
        for z, w, t in sections:
            rows.append([(u * w * 0.488, -t * (1.026 - 0.101 * u * u) + off, z) for u in circle(-1, 1, 14)])
        loft(s, key, rows if off < 0.05 else rows[::-1], closed=False)
    for z, w, t in sections[2:-1]:
        tube(
            s,
            "ivory",
            [(u * w * 0.441, -t * (1.026 - 0.101 * u * u) + 0.009, z) for u in circle(-1, 1, 12)],
            0.009,
        )
    box(s, "titanium", (0, -0.155, 7.623), (0.507, 0.188, 0.185), bevel=0.061)
    box(s, "ceramic-black", (0, -0.177, 7.886), (0.476, 0.344, 0.113), bevel=0.045)
    for d in (-1, 1):
        box(s, "steel", (d * 0.25, -0.171, 7.725), (0.048, 0.12, 0.198), bevel=0.022)
    finish(s, "white-deployment-shell", leg)


def b1019(root):
    first = node("first-stage", root)
    mount = node("early-carrier", first, az=pi / 8)
    mount.scale.x = mount.scale.y = 1.83 / 1.85
    octaweb(mount)
    s = skin()
    r = 1.83
    turn(s, "ceramic-white", [(1.775, 1.511), (1.813, 1.511), (r, 1.603), (r, 18.344)], 192)
    turn(
        s,
        "blizzard",
        [(r, 18.344), (r, 40.524), (1.809, 40.642), (1.513, 40.946), (0.668, 41.165), (0, 41.206)],
        192,
    )
    for i, z in enumerate(
        [
            1.604,
            1.747,
            3.14,
            4.196,
            7.002,
            9.83,
            12.751,
            15.555,
            18.233,
            18.341,
            21.135,
            23.869,
            26.617,
            29.438,
            32.253,
            35.061,
            37.831,
            40.392,
        ]
    ):
        ring(s, "ivory" if i < 4 or i in (8, 9, 17) else "ceramic-white", r, z, 0.008, 128, 6)
    for i in range(4):
        a = pi * i / 2
        for d in (-1, 1):
            angle = a + 0.205 * d
            for z in (2.421, 39.755):
                for paint, b, off in (("seam", 1, 0.004), ("ceramic-white", 0.954, 0.009)):
                    decal(
                        s,
                        paint,
                        angle,
                        r + off,
                        z,
                        [(0.269 * b * cos(t), 0.34 * b * sin(t)) for t in circle(0, tau, 36)[:-1]],
                    )
            plate(s, "steel", a + 0.46 * d, r + 0.012, 1.949, 0.197, 0.743, 0.152, 0.036)
        for k in range(31):
            bolt(s, "titanium", a + k * pi / 62, 1.835, 40.588, 0.011, 0.004)
        if i % 2:
            plate(s, "ceramic-white", a, 1.859, 21.185, 0.161, 38.549, 0.131, 0.039)
            for z in circle(2.139, 40.111, 32):
                plate(s, "ivory", a, 1.916, z, 0.236, 0.048, 0.071, 0.014)
                for d in (-1, 1):
                    bolt(s, "steel", a, 1.954, z, 0.013, 0.008, 0.079 * d)
        else:
            for x in (-0.513, 0.513):
                angle = a + x
                plate(s, "ivory", angle, 1.857, 8.016, 0.285, 0.435, 0.201, 0.058)
                for z in (7.93, 8.119):
                    bolt(s, "titanium", angle, 1.961, z, 0.023, 0.016)
        b = a + pi / 4
        first_return_leg(first, i + 1, b)
        aluminium_fin(first, i + 1, b, 41.452)
        plate(s, "coated-alloy", b, r + 0.024, 41.503, 0.49, 0.449, 0.271, 0.092)
        for d in (-1, 1):
            rod(
                s,
                "steel",
                radial(b, r + 0.098, 41.482, 0.102 * d),
                radial(b, 2.061, 41.472, 0.122 * d),
                0.085,
                28,
            )
        for z in (2.416, 6.671):
            plate(s, "ivory", b, 1.867, z, 0.527, 0.324, 0.196, 0.068)
    finish(s, "full-thrust-tanks", first)
    vintage_interstage(first, r, 40.49, 47.477, polished=True)
    s = skin()
    turn(
        s,
        "steel-band",
        [(1.828, 47.235), (1.853, 47.263), (1.86, 47.288), (1.86, 47.45), (1.849, 47.47), (1.823, 47.47)],
        192,
    )
    for i in range(8):
        a = tau * (i + 0.5) / 8
        plate(s, "titanium", a, 1.867, 47.352, 0.32, 0.233, 0.057, 0.018)
        plate(s, "steel-band", a, 1.923, 47.373, 0.234, 0.176, 0.078, 0.019)
        for d in (-1, 1):
            bolt(s, "steel", a, 1.961, 47.383, 0.023, 0.017, 0.078 * d)
    for a in (0, pi):
        plate(s, "enamel", a, 1.899, 41.174, 0.448, 0.461, 0.231, 0.094)
        for d in (-1, 1):
            bolt(s, "seal", a, 2.018, 41.113, 0.059, 0.014, d * 0.104, 24)
        for d in (-1, 1):
            b = a + d * 1.095
            hatch(s, b, 42.344, 0.351, 0.284, r, "ceramic-white")
            hatch(s, b, 45.915, 0.388, 0.433, r, "enamel")
            for k in range(3):
                bolt(s, "carbon", b, d * 0.01 + 1.844, 46.515 + 0.166 * k, 0.046, 0.011, n=20)
    finish(s, "polished-b1019-clamp", first)
    ink = skin()
    for a in (0, pi):
        spacex(ink, a, r + 0.011, 12.862, 1.201, color="early-blue")
        falcon_crest(ink, a, r + 0.011, 44.296, round_nine=True)
    finish(ink, "b1019-flight-insignia", first)


def og2_badges(root):
    mission_letters()
    glyphs["R"] = [glyphs["P"][0], glyphs["P"][1], [(0.456, 0.414), (0.718, 0.44), (1, 0), (0.737, 0)]]
    glyphs["B"] = [
        [
            (0, 0),
            (0.877, 0),
            (1, 0.103),
            (1, 0.409),
            (0.894, 0.511),
            (0.992, 0.61),
            (0.992, 0.889),
            (0.874, 1),
            (0, 1),
        ],
        [(0.214, 0.206), (0.774, 0.206), (0.774, 0.394), (0.214, 0.394)],
        [(0.214, 0.598), (0.774, 0.598), (0.774, 0.804), (0.214, 0.804)],
    ]
    glyphs["G"] = [
        glyphs["C"][0],
        [(0.506, 0.392), (0.79, 0.392), (0.79, 0.166), (1, 0.166), (1, 0.565), (0.506, 0.565)],
    ]
    glyphs["2"] = [
        [
            (0, 0.777),
            (0, 0.89),
            (0.118, 1),
            (0.874, 1),
            (1, 0.882),
            (1, 0.566),
            (0.863, 0.422),
            (0.21, 0.234),
            (0.21, 0.183),
            (1, 0.183),
            (1, 0),
            (0, 0),
            (0, 0.335),
            (0.128, 0.424),
            (0.782, 0.609),
            (0.782, 0.786),
        ]
    ]
    for part in root.children:
        if not part["part"].startswith("fairing-"):
            continue
        a = pi / 2 if part["part"] == "fairing-left" else -pi / 2
        s = skin()
        for word, off, w, h in (("ORBCOMM", -0.24, 0.769, 0.729), ("OG2", 0.59, 0.436, 0.418)):
            for i, ch in enumerate(word):
                for j, path in enumerate(glyphs[ch]):
                    cutout = (ch in "BO" and j > 0) or (ch == "R" and j == 1)
                    decal(
                        s,
                        "enamel" if cutout else "carbon",
                        a,
                        2.609 + 0.003 * j,
                        63.018,
                        [
                            (off - (y - 0.5) * h, ((x - 0.5) + (i + 0.5 - len(word) / 2) * 1.123) * w)
                            for x, y in path
                        ],
                        curved=True,
                    )
        # Upper letters round over the ogive instead of standing clear of it.
        for idx, (x, y, z) in enumerate(s["v"]):
            if z > 64.85:
                t = (z - 64.85) / 5.15
                delta = 2.6 * (sqrt(1 - t * t) * (1 - 0.21 * t * t) - 1)
                factor = 1 + delta / sqrt(x * x + y * y)
                s["v"][idx] = (x * factor, y * factor, z)
        for d in (-1, 1):
            for angle in (a + d * 0.451, a + d * 1.171):
                plate(s, "enamel", angle, 2.641, 59.68, 0.117, 0.252, 0.132, 0.049)
                bolt(s, "ivory", angle, 2.704, 59.635, 0.027, 0.038, n=16)
            angle = a + d * 0.884
            for key, rad, radius in (("ivory", 2.608, 0.283), ("enamel", 2.616, 0.233)):
                decal(
                    s,
                    key,
                    angle,
                    rad,
                    59.35,
                    [(radius * cos(t), radius * sin(t)) for t in circle(0, tau, 36)[:-1]],
                )
        finish(s, "orbcomm-og2", part)


def orbcomm(root):
    b1019(root)
    upper_stage(root, offset=-0.2, radius=1.83, locks=14)
    # Align the base of the second stage with the top of the 156-foot booster.
    second = next(n for n in root.children if n["part"] == "second-stage")
    second.scale.z = (56.7 - 47.501) / (56.9 - 47.395)
    second.location.z = 56.7 - 56.9 * second.scale.z
    og2_badges(root)
