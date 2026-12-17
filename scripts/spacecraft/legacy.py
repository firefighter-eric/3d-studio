"""Early Octaweb generation. The first Vandenberg flight predates the legs and fins."""


def vintage_interstage(first, r, lo, hi, polished=False):
    s = skin()
    turn(
        s,
        "enamel",
        [(r - 0.012, lo), (r, lo + 0.041), (r, hi - 0.029), (r - 0.014, hi), (r - 0.054, hi)],
        176,
    )
    turn(s, "carbon", [(r - 0.054, hi), (r - 0.054, lo + 0.016), (r - 0.012, lo)], 160)
    for j in range(40):
        a = tau * j / 40
        plate(s, "carbon-satin", a, r - 0.056, (hi + lo) / 2, 0.056, hi - lo - 0.083, 0.048)
        for z in (lo + 0.066, hi - 0.185):
            bolt(s, "steel", a, r + 0.003, z, 0.016, 0.009)
        if j % 5 == 0 and not polished:
            plate(s, "ivory", a, r + 0.022, hi - 0.228, 0.258, 0.455, 0.129, 0.032)
            plate(s, "ceramic-white", a, r + 0.097, hi - 0.161, 0.153, 0.319, 0.068, 0.024)
            plate(s, "titanium", a, r + 0.103, hi - 0.35, 0.077, 0.115, 0.057, 0.019)
            bolt(s, "steel", a, r + 0.131, hi - 0.122, 0.032, 0.019)
            rod(s, "steel", radial(a, r - 0.073, hi - 0.519), radial(a, r - 0.148, hi - 0.163), 0.04)
        elif j % 10 == 1:
            hatch(s, a, hi - 0.839, 0.314, 0.416, r, "enamel")
    for z in (hi - 0.365, hi - 0.046, lo + 0.129):
        band(s, "ivory", r + 0.004, z, 0.018, 176)
    finish(s, "early-octaweb-interstage", first)
    if polished:
        return
    ink = skin()
    for a in (0, pi):
        falcon_crest(ink, a, r + 0.008, lo + 3.029)
    finish(ink, "early-falcon-insignia", first)


def first_octaweb(parent):
    r = 1.83
    first = node("first-stage", parent)
    cradle = node("octaweb-carrier", first, az=pi / 8)
    cradle.scale.x = cradle.scale.y = r / 1.85
    octaweb(cradle)
    s = skin()
    # At the first flight's engine end, the broad skirt stops one bell length above the exits.
    turn(s, "ivory", [(1.769, 1.542), (1.815, 1.542), (r, 1.592), (r, 1.904), (r - 0.004, 1.934)], 176)
    drum(s, "ceramic-white", r, 1.913, 4.258, 176, bevel=0.018)
    for z in (1.634, 1.907, 2.603, 3.864, 4.182):
        ring(s, "ivory", r, z, 0.009, 128, 6)
    for j in range(16):
        a = tau * (j + 0.5) / 16
        tube(s, "ivory", [radial(a, r + 0.002, z) for z in (1.819, 4.162)], 0.006, 6)
        if j % 2 == 0:
            for d in (-1, 1):
                # Broad oval access covers seen in the head-on telephoto.
                angle = a + d * 0.148
                for key, k, off in (("seam", 1, 0.005), ("enamel", 0.954, 0.011)):
                    decal(
                        s,
                        key,
                        angle,
                        r + off,
                        3.182,
                        [(0.233 * k * cos(t), 0.325 * k * sin(t)) for t in circle(0, tau, 36)[:-1]],
                    )
                for t in circle(0, tau, 8)[:-1]:
                    bolt(s, "steel", angle + cos(t) * 0.105, r + 0.012, 3.182 + sin(t) * 0.283, 0.009, 0.005)
        else:
            hatch(s, a, 2.227, 0.271, 0.285, r, "ceramic-white")
        for z in (1.731, 2.576):
            bolt(s, "titanium", a, r + 0.005, z, 0.014, 0.009)
    for i in range(4):
        a = pi / 4 + i * pi / 2
        plate(s, "brass", a, r + 0.063, 1.751, 0.377, 0.394, 0.193, 0.049)
        plate(s, "steel", a, r + 0.161, 1.864, 0.192, 0.217, 0.089, 0.039)
        for d in (-1, 1):
            rod(
                s,
                "titanium",
                radial(a, r + 0.18, 1.756, d * 0.127),
                radial(a, r + 0.035, 2.498, d * 0.14),
                0.03,
            )
            bolt(s, "titanium", a, r + 0.178, 1.679, 0.043, 0.051, d * 0.106)
        for j in range(3):
            bolt(s, "seal", a + 0.289, r, 2.193 + 0.138 * j, 0.038, 0.009, n=20)
    finish(s, "pale-octaweb-skirt", first)
    s = skin()
    drum(s, "ceramic-white", r, 4.238, 17.315, 192, bevel=0.009)
    turn(
        s,
        "blizzard",
        [(r, 17.311), (r, 39.417), (1.806, 39.551), (1.445, 39.857), (0.753, 40.083), (0, 40.139)],
        192,
    )
    for i, z in enumerate(
        [
            4.276,
            6.841,
            9.699,
            12.54,
            15.245,
            17.182,
            17.31,
            20.08,
            22.98,
            25.65,
            28.378,
            31.148,
            33.949,
            36.692,
            39.272,
        ]
    ):
        ring(s, "ivory" if i in (0, 5, 6, 14) else "ceramic-white", r, z, 0.007, 128, 6)
    for a in (pi / 2, 3 * pi / 2):
        plate(s, "enamel", a, r + 0.045, 20.932, 0.136, 36.693, 0.157, 0.046)
        for z in circle(2.922, 39.109, 29):
            plate(s, "ivory", a, r + 0.097, z, 0.204, 0.059, 0.086, 0.017)
            for d in (-1, 1):
                bolt(s, "titanium", a, r + 0.143, z, 0.013, 0.009, 0.069 * d)
        for z in (4.099, 17.173, 38.919):
            plate(s, "ceramic-white", a, r + 0.109, z, 0.258, 0.433, 0.139, 0.039)
            hatch(s, a - 0.213, z + 0.115, 0.247, 0.31, r, "ceramic-white")
    finish(s, "vandenberg-first-tank", first)
    ink = skin()
    for a in (0, pi):
        spacex(ink, a, r + 0.011, 9.31, 1.238, color="early-blue")
    finish(ink, "low-wordmark", first)
    vintage_interstage(first, r, 39.39, 45.788)
    return first


def mission_letters():
    glyphs["I"] = [[(0.37, 0), (0.63, 0), (0.63, 1), (0.37, 1)]]
    glyphs["M"] = [
        [
            (0, 0),
            (0.226, 0),
            (0.226, 0.579),
            (0.425, 0.236),
            (0.573, 0.236),
            (0.776, 0.579),
            (0.776, 0),
            (1, 0),
            (1, 1),
            (0.752, 1),
            (0.5, 0.547),
            (0.244, 1),
            (0, 1),
        ]
    ]
    glyphs["D"] = [
        [(0, 0), (0.691, 0), (1, 0.234), (1, 0.755), (0.691, 1), (0, 1)],
        [(0.231, 0.208), (0.605, 0.208), (0.772, 0.325), (0.772, 0.677), (0.605, 0.792), (0.231, 0.792)],
    ]


def cassiope_markings(root):
    # Surface marks travel with their two host petals, even when spread apart.
    mission_letters()
    for part in root.children:
        if not part["part"].startswith("fairing-"):
            continue
        a = pi / 2 if part["part"] == "fairing-left" else -pi / 2
        ink = skin()
        for word, z, w, key in (("CASSIOPE", 63.719, 0.38, "navy"), ("MDA", 62.915, 0.275, "navy")):
            for i, ch in enumerate(word):
                for j, outline in enumerate(glyphs["stencil-A" if ch == "A" else ch]):
                    paint = "enamel" if ch in "OPD" and j else key
                    decal(
                        ink,
                        paint,
                        a,
                        2.608 + 0.003 * j,
                        z,
                        [
                            ((x - 0.5 + (i + 0.5 - len(word) / 2) * 1.169 + 0.263 * y) * w, y * w * 0.911)
                            for x, y in outline
                        ],
                    )
        for i in range(32):
            t = i * pi / 32
            u = (i + 1) * pi / 32
            decal(
                ink,
                "early-blue",
                a,
                2.613,
                63.176,
                [
                    (1.75 * cos(v), 0.443 * k * sin(v) - 0.104 * cos(v))
                    for v, k in ((t, 1), (u, 1), (u, 0.86), (t, 0.86))
                ],
            )
        for i in range(4):
            band(
                ink,
                "early-blue",
                2.607,
                62.948 + 0.061 * i,
                0.029,
                9,
                (a - 0.317 + i * 0.016, a - 0.199 + i * 0.012),
            )
        # Approximate small mission badges under the main name without inventing fine text.
        for x, z, w, key in (
            (-0.977, 61.518, 0.492, "falcon-red"),
            (0.861, 61.543, 0.427, "navy"),
            (0.849, 62.049, 0.227, "brass"),
            (0.627, 62.315, 0.252, "early-blue"),
        ):
            decal(
                ink,
                key,
                a,
                2.608,
                z,
                [
                    (x - w * 0.49, -w * 0.44),
                    (x - w * 0.47, w * 0.491),
                    (x + w * 0.46, w * 0.446),
                    (x + w * 0.43, w * 0.265),
                    (x - w * 0.312, w * 0.235),
                    (x - w * 0.309, -w * 0.317),
                    (x + w * 0.204, -w * 0.426),
                ],
            )
            decal(
                ink,
                "brass" if x > 0 else "falcon-red",
                a,
                2.61,
                z,
                [(x - w * 0.2, w * 0.134), (x + w * 0.335, w * 0.106), (x + w * 0.09, -w * 0.286)],
            )
        decal(
            ink,
            "falcon-red",
            a + 0.227,
            2.618,
            64.19,
            [
                (-0.158, 0.053),
                (-0.068, 0.046),
                (-0.064, 0.148),
                (0, 0.089),
                (0.071, 0.147),
                (0.063, 0.061),
                (0.147, 0.061),
                (0.024, -0.061),
                (0.017, -0.156),
                (-0.014, -0.156),
                (-0.016, -0.061),
            ],
        )
        for angle in (a - 0.723, a - 0.28, a + 0.28, a + 0.723):
            plate(ink, "enamel", angle, 2.625, 60.324, 0.096, 0.162, 0.106, 0.037)
            bolt(ink, "ivory", angle, 2.674, 60.326, 0.032, 0.03, n=16)
        finish(ink, "cassiope-graphics", part)


def cassiope(root):
    first_octaweb(root)
    upper_stage(root, offset=-1.6, radius=1.83, locks=14)
    cassiope_markings(root)
