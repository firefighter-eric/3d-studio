"""COTS 2 stack. Match the photographed fairings, stage breaks and 2012 paint."""

finishes.update(
    {
        "blizzard": ("f5f6f6", 0.12, 0.62),
        "early-blue": ("265c9a", 0.18, 0.33),
        "falcon-red": ("982e2b", 0.22, 0.39),
        "nozzle-cloth": ("666567", 0.52, 0.57),
    }
)


def cots_engines(parent):
    master = node("square-merlin", parent)
    early_merlin(master, open_frame=False)
    pitch = 1.077
    motors(
        parent,
        "merlin-1c",
        [
            ((pitch * x, pitch * y, 0), 3 * pi / 4 if x > 0 else pi / 4)
            for y in (-1, 0, 1)
            for x in (-1, 0, 1)
        ],
        master,
    )
    s = skin()
    # Rounded corner blisters blend the square footprint into the cylindrical shell.
    turn(s, "ceramic-white", [(1.823, 0.833), (1.83, 0.899), (1.83, 4.054), (1.824, 4.11)], 192)
    drum(s, "carbon-satin", 1.823, 1.212, 1.248, 128)
    for i in range(4):
        a = pi / 4 + i * pi / 2
        rows = []
        for z, w, push in (
            (0.82, 0.593, 0.356),
            (0.887, 0.595, 0.36),
            (1.526, 0.603, 0.348),
            (1.75, 0.598, 0.326),
            (2.00, 0.552, 0.26),
            (2.314, 0.45, 0.166),
            (2.595, 0.305, 0.08),
            (2.84, 0.138, 0.021),
            (2.914, 0.032, 0.002),
        ):
            rows.append(
                [
                    radial(a, sqrt(1.825**2 - (t * w) ** 2) + push * sqrt(max(0, 1 - t * t)), z, t * w)
                    for t in circle(-1, 1, 36)
                ]
            )
        loft(s, "enamel", rows, closed=False)
        for j in (0, 2):
            tube(s, "ivory", rows[j], 0.009, 8)
        for d in (-1, 1):
            tube(s, "ivory", [row[1 if d < 0 else -2] for row in rows], 0.008, 6)
        # Dark recesses behind the outboard bells.
        loft(
            s,
            "carbon-satin",
            [rows[0], [(x * 0.992, y * 0.992, 0.851) for x, y, z in rows[0]]],
            closed=True,
            caps=True,
        )
        b = a - pi / 4
        plate(s, "titanium", b, 1.838, 1.43, 0.339, 0.667, 0.084, 0.032)
        plate(s, "ivory", b, 1.917, 1.562, 0.191, 0.481, 0.147, 0.033)
        for j in (-1, 1):
            bolt(s, "steel", b, 1.996, 1.51 + 0.132 * j, 0.045, 0.035, n=12)
        for d in (-1, 1):
            rod(s, "steel", radial(b, 1.717, 1.24, 0.361 * d), radial(b, 1.579, 0.815, 0.377 * d), 0.047)
        hatch(s, b - 0.421, 3.014, 0.315, 0.389, 1.83, "enamel")
    for z in (3.678, 3.911, 4.044):
        band(s, "ivory", 1.834, z, 0.033, 176)
    for j in range(60):
        bolt(s, "titanium", tau * j / 60, 1.834, 3.922, 0.011, 0.006)
    finish(s, "square-thrust-fairings", parent)


def falcon_crest(ink, a, r, z, ink_base="enamel", colour="falcon-red"):
    # Outlines of the early FALCON stencil and its stylised swept bird.
    glyphs.update(
        {
            "L": [[(0, 1), (0.199, 1), (0.199, 0.2), (1, 0.2), (1, 0), (0, 0)]],
            "O": [
                [((1 + cos(t)) / 2, (1 + sin(t)) / 2) for t in circle(0, tau, 32)[:-1]],
                [(0.5 + 0.311 * cos(t), 0.5 + 0.335 * sin(t)) for t in circle(0, tau, 24)[:-1]],
            ],
            "N": [
                [
                    (0, 0),
                    (0, 1),
                    (0.215, 1),
                    (0.803, 0.326),
                    (0.803, 1),
                    (1, 1),
                    (1, 0),
                    (0.787, 0),
                    (0.193, 0.68),
                    (0.193, 0),
                ]
            ],
        }
    )
    decal(
        ink,
        colour,
        a,
        r,
        z,
        [
            (-1.154, 0.884),
            (-0.519, 0.537),
            (-0.05, 0.421),
            (0.39, 0.449),
            (0.834, 0.327),
            (0.994, 0.177),
            (0.83, 0.236),
            (0.59, 0.236),
            (0.515, 0.181),
            (0.548, 0.288),
            (0.26, 0.334),
            (-0.004, 0.323),
            (-0.31, 0.39),
            (-0.064, 0.26),
            (-0.473, 0.358),
            (-0.806, 0.565),
            (-0.54, 0.562),
            (-0.901, 0.71),
        ],
    )
    # Early vehicle stencil has a complete left diagonal, unlike the SpaceX A.
    letter_a = [
        [(0, 0), (0.392, 1), (0.608, 1), (1, 0), (0.782, 0), (0.5, 0.747), (0.218, 0)],
        [(0.205, 0.24), (0.795, 0.24), (0.728, 0.409), (0.272, 0.409)],
    ]
    for i, ch in enumerate("FALCON"):
        for j, path in enumerate(letter_a if ch == "A" else glyphs[ch]):
            decal(
                ink,
                ink_base if ch == "O" and j else "carbon",
                a,
                r + 0.003 * j,
                z - 0.254,
                [((x - 0.5) * 0.239 + (i - 2.5) * 0.404, y * 0.208) for x, y in path],
            )
    for j, path in enumerate(glyphs["9"]):
        decal(
            ink,
            ink_base if j else "navy",
            a,
            r + 0.003 * j,
            z - 1.007,
            [((x - 0.5) * 0.506, y * 0.535) for x, y in path],
        )
    flag(ink, a, r, z - 1.811, 1.564)


def cots_booster(root):
    lower = node("first-stage", root)
    cots_engines(lower)
    s = skin()
    turn(s, "ceramic-white", [(1.823, 4.048), (1.83, 4.081), (1.83, 14.194)], 192)
    turn(
        s,
        "blizzard",
        [
            (1.83, 14.194),
            (1.83, 29.922),
            (1.808, 30.009),
            (1.598, 30.223),
            (1.147, 30.466),
            (0.509, 30.593),
            (0, 30.628),
        ],
        192,
    )
    for i, z in enumerate(
        [4.109, 6.781, 9.382, 12.262, 14.106, 14.189, 17.351, 20.464, 23.534, 26.679, 29.875]
    ):
        ring(s, "ivory" if i % 3 == 0 else "ceramic-white", 1.83, z, 0.008, 144, 6)
    for a in (pi / 2, 3 * pi / 2):
        plate(s, "ceramic-white", a, 1.866, 16.819, 0.141, 27.076, 0.121, 0.036)
        for z in circle(3.536, 30.005, 25):
            plate(s, "ivory", a, 1.924, z, 0.209, 0.067, 0.056, 0.018)
            for d in (-1, 1):
                bolt(s, "steel", a, 1.953, z, 0.013, 0.009, d * 0.073)
        plate(s, "ivory", a, 1.871, 14.125, 0.211, 0.735, 0.182, 0.041)
        hatch(s, a - 0.224, 14.042, 0.266, 0.318, 1.83, "ceramic-white")
    finish(s, "short-tank-and-raceways", lower)
    s = skin()
    turn(s, "enamel", [(1.815, 29.923), (1.83, 29.95), (1.83, 35.779), (1.811, 35.801), (1.777, 35.801)], 192)
    turn(s, "carbon-satin", [(1.777, 35.801), (1.777, 29.978), (1.798, 29.937), (1.815, 29.923)], 160)
    for i in range(36):
        a = tau * i / 36
        plate(s, "carbon", a, 1.769, 32.794, 0.046, 5.498, 0.042)
        for z in (30.031, 35.61):
            bolt(s, "steel", a, 1.831, z, 0.012, 0.009)
        if i % 3 == 0:
            plate(s, "ivory", a, 1.856, 35.54, 0.13, 0.561, 0.108, 0.04)
            plate(s, "titanium", a, 1.891, 35.677, 0.081, 0.19, 0.046, 0.014)
            bolt(s, "steel", a, 1.909, 35.724, 0.022, 0.018)
        if i % 6 == 0:
            hatch(s, a + 0.327, 34.863, 0.269, 0.414, 1.83, "enamel")
    for z in (30.142, 35.361, 35.739):
        band(s, "ivory", 1.836, z, 0.023, 160)
    finish(s, "white-interstage", lower)
    ink = skin()
    for a in (0, pi):
        spacex(ink, a, 1.841, 8.977, 1.26, color="early-blue", swoosh="early-blue")
        falcon_crest(ink, a, 1.838, 33.197)
    finish(ink, "cots-2-paint", lower)
    return lower


def cots_upper(root):
    upper = node("second-stage", root)
    motor = node("merlin-vacuum", upper, (0, 0, 31.847))
    pivot = bell(motor, 1.192, 2.456, vacuum=True, lining="niobium")
    s = skin()
    turn(s, "titanium", [(0.308, -0.126), (0.246, 0.048), (0.317, 0.195), (0.321, 0.691), (0.448, 0.911)], 80)
    for i in range(8):
        a = tau * i / 8
        pipe(
            s,
            "steel",
            [
                radial(a, 0.292, 0.296),
                radial(a, 0.452, 0.492),
                radial(a, 0.467, 0.827),
                radial(a, 0.829, 1.477),
            ],
            0.042,
            14,
        )
        for d in (-1, 1):
            rod(s, "engine-alloy", radial(a, 0.398, 0.746), radial(a + d * 0.29, 1.429, 1.661), 0.029)
        rod(s, "steel", radial(a, 0.306, 0.143), radial(a, 0.725, -0.758), 0.021)
    for h in (0.192, 0.295, 0.644, 0.811):
        ring(s, "steel", 0.336, h, 0.019, 48, 6)
    finish(s, "vacuum-suspension", pivot)
    s = skin()
    turn(
        s,
        "brushed-aluminium",
        [(0, 35.787), (0.501, 35.808), (1.203, 35.931), (1.648, 36.178), (1.785, 36.372)],
        144,
    )
    turn(
        s,
        "ceramic-white",
        [
            (1.756, 36.378),
            (1.756, 35.84),
            (1.814, 35.818),
            (1.83, 35.839),
            (1.83, 39.178),
            (1.803, 39.256),
            (1.382, 39.497),
            (0.612, 39.692),
            (0, 39.737),
        ],
        176,
    )
    turn(s, "enamel", [(1.829, 39.19), (1.83, 40.823), (1.792, 40.898), (1.732, 40.898), (1.73, 39.219)], 160)
    for z, h in ((35.986, 0.11), (36.481, 0.132), (39.176, 0.244), (40.859, 0.038)):
        band(s, "brushed-aluminium", 1.834, z, h, 160)
    for i in range(24):
        a = tau * i / 24
        plate(s, "titanium", a, 1.707, 40.054, 0.038, 1.535, 0.044)
        bolt(s, "steel", a, 1.838, 39.179, 0.015, 0.009)
        plate(s, "ivory", a, 1.843, 36.068, 0.184, 0.373, 0.102, 0.032)
        if i % 4 == 0:
            hatch(s, a, 40.16, 0.224, 0.201, 1.83, "ceramic-white")
            plate(s, "titanium", a, 1.69, 40.742, 0.224, 0.242, 0.113, 0.019)
    for d in (-1, 1):
        a = d * pi / 2
        for j in (-1, 0, 1):
            pipe(
                s,
                "insulation",
                [
                    radial(a, 1.65, 35.903, j * 0.128),
                    radial(a, 1.938, 36.163, j * 0.128),
                    radial(a, 1.956, 39.356, j * 0.128),
                    radial(a, 1.934, 39.77, j * 0.128),
                    radial(a, 1.753, 39.807, j * 0.128),
                ],
                0.043,
                14,
            )
        for z in (36.312, 36.524, 37.348, 38.464, 39.197):
            plate(s, "titanium", a, 1.935, z, 0.41, 0.064, 0.133, 0.028)
    finish(s, "stage-two-and-dragon-adapter", upper)


def falcon_cots(root):
    cots_booster(root)
    cots_upper(root)
    dragon_on_ascent(root, 40.9)
