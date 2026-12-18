"""Flight 5, October 2024. The points below the grid fins are display geometry."""


def b12_supports(booster):
    s = skin()
    plate(s, "weld", 0, 4.48, 64.58, 0.971, 1.488, 0.131, 0.058)
    plate(s, "engine-alloy", 0, 4.542, 64.578, 0.735, 1.329, 0.093, 0.039)
    for d in (-1, 1):
        for z in circle(64.012, 65.183, 8):
            bolt(s, "steel", 0, 4.58, z, 0.032, 0.043, d * 0.3, 8)
        web = []
        for z, r, h in [(63.994, 4.66, 0.136), (64.517, 5.028, 0.123), (64.77, 5.221, 0.081)]:
            web.append(
                [(d * h + u, -v, z) for u, v in ((-0.047, r), (0.047, r), (0.047, 4.571), (-0.047, 4.571))]
            )
        loft(s, "bell-alloy", web, caps=True, smooth=False)
    for r, t, k, size in (
        (4.559, 4.718, "steel-C", 0.257),
        (4.697, 5.301, "titanium", 0.188),
        (5.261, 5.404, "engine-alloy", 0.21),
        (5.403, 5.438, "steel-A", 0.183),
        (5.439, 5.444, "carbon-satin", 0.124),
    ):
        bolt(s, k, 0, r, 64.798, size, t - r, 0, 28)
    for t in range(8):
        bolt(s, "rim", 0, 5.434, 64.798 + 0.152 * sin(t * pi / 4), 0.017, 0.021, 0.152 * cos(t * pi / 4))
    a = finish(s, "catch-pin-port", booster)
    linked(a, booster, "catch-pin-starboard").rotation_euler.z = pi


def fifth_seal(ship, fore):
    # Small staggered hexagons across a curved cover and one straight line
    # of rectangular edge pieces. Backing is visible in the gaps.
    s = skin()
    lo, hi = (38.391, 45.562) if fore else (0.832, 13.54)

    def surface(a, z, r):
        return (ship_radius(z, 50) - 0.036 + r * sin(a), -r * cos(a), z)

    for z0, z1 in ((lo - 0.065, lo), (lo, hi), (hi, hi + 0.066)):
        rows = [
            [surface(a, z, 0.377 if lo <= z <= hi else 0.30) for a in circle(0.025, 1.655, 13)]
            for z in circle(z0, z1, 53 if z1 - z0 > 1 else 1)
        ]
        loft(s, "insulation", rows, closed=False)
    pitch = 0.157
    n = int((hi - lo) / pitch)
    count = 0
    for j in range(4):
        for k in range(n):
            a = 0.264 + j * 0.348
            z = lo + (k + 0.5 + 0.5 * (j % 2)) * pitch
            if z + 0.078 > hi:
                continue
            if j == 3:
                uv = [(-0.109, -0.076), (0.339, -0.076), (0.339, 0.076), (-0.109, 0.076)]
            else:
                uv = [(0.224 * cos(t * pi / 3), 0.087 * sin(t * pi / 3)) for t in range(6)]
            start = len(s["v"])
            for u, v in uv:
                s["v"].append(surface(a + u, z + v, 0.403))
            face(s, "tile-" + str((k * j + 3 * k + j) % 4), list(range(start, start + len(uv))))
            count += 1
    stem = ("fore" if fore else "aft") + "-seal-"
    cover = finish(s, stem + "starboard", ship, cells=count)
    linked(cover, ship, stem + "port").scale.x = -1


def s30_marks(ship):
    s = skin()
    three = [
        (0, 1),
        (0.87, 1),
        (1, 0.87),
        (1, 0.59),
        (0.9, 0.5),
        (1, 0.41),
        (1, 0.1),
        (0.88, 0),
        (0, 0),
        (0, 0.19),
        (0.78, 0.19),
        (0.78, 0.404),
        (0.33, 0.404),
        (0.33, 0.591),
        (0.78, 0.591),
        (0.78, 0.81),
        (0, 0.81),
    ]
    zero = [(0.16, 0), (0.84, 0), (1, 0.16), (1, 0.85), (0.84, 1), (0.16, 1), (0, 0.85), (0, 0.16)]
    for d in (-1, 1):
        a = pi + d * 0.837
        for j, outline in enumerate((glyphs["S"][0], three, zero)):
            decal(
                s,
                "carbon",
                a,
                4.521,
                38.615,
                [((0.5 - y) * 0.455, (j * 1.162 + x - 1.65) * 0.364) for x, y in outline],
                True,
            )
        decal(
            s,
            "steel-B",
            a,
            4.532,
            38.615,
            [((0.5 - y) * 0.278, 0.427 + (x - 0.5) * 0.189) for x, y in zero],
            True,
        )
        plate(s, "carbon", a, 4.541, 39.627, 0.247, 0.405, 0.147, 0.052)
        for off in (0.246, 0.517):
            plate(s, "carbon-satin", pi + d * off, 4.534, 42.88, 0.739, 0.833, 0.15, 0.061)
    # Small angular silhouette from the lee-side photograph. No texture embedding.
    for i, (key, shape) in enumerate(
        (
            (
                "carbon",
                [
                    (0, 0),
                    (13, -6),
                    (12, -10),
                    (-6, -3),
                    (-9, 7),
                    (7, 15),
                    (10, 30),
                    (25, 41),
                    (34, 42),
                    (37, 35),
                    (31, 36),
                    (27, 27),
                    (34, 27),
                    (44, 40),
                    (44, 44),
                    (47, 40),
                    (51, 46),
                    (52, 42),
                    (55, 44),
                    (54, 40),
                    (57, 41),
                    (54, 37),
                    (46, 32),
                    (35, 20),
                    (31, 18),
                    (36, 10),
                    (33, 2),
                    (40, -6),
                    (29, -6),
                    (23, 5),
                    (15, 1),
                    (15, -8),
                    (7, -6),
                    (10, -2),
                    (12, 4),
                    (16, 11),
                    (6, 12),
                    (-6, 5),
                ],
            ),
            ("seam", [(11, 24), (25, 40), (33, 41), (24, 25), (23, 7), (14, 3), (18, 13), (7, 13)]),
            ("enamel", [(11, 24), (26, 24), (33, 25), (46, 39), (33, 21), (22, 17)]),
            ("titanium", [(22, 17), (33, 10), (28, 3), (23, 6)]),
            ("steel-A", [(7, 14), (-6, 6), (-7, 2), (-8, 6), (4, 14), (12, 18)]),
            ("seam", [(-7, 3), (-4, -3), (10, -7), (-2, -2)]),
            ("seal", [(10, 13), (19, 11), (14, 4), (10, -3), (7, -5), (8, 3)]),
            ("ivory", [(10, 13), (22, 14), (19, 9), (9, 4)]),
            (
                "carbon",
                [
                    (8, 18),
                    (5, 21),
                    (8, 22),
                    (6, 25),
                    (9, 25),
                    (8, 30),
                    (11, 29),
                    (10, 33),
                    (14, 32),
                    (13, 36),
                    (17, 35),
                    (18, 39),
                    (20, 37),
                    (24, 39),
                ],
            ),
            ("enamel", [(18, 28), (24, 37), (32, 40), (34, 37), (28, 38)]),
            ("steel-A", [(26, 21), (35, 24), (44, 38), (51, 40), (33, 21)]),
        )
    ):
        decal(
            s,
            key,
            pi + 1.112,
            4.519 + i * 0.0021,
            38.615,
            [((x - 22) * 0.014, (y - 16) * 0.017) for x, y in shape],
            True,
        )
    project_marks(s)
    finish(s, "s30-markings", ship)


def fifth_flight(root):
    booster = orbital_booster(root, 69.2)
    b12_supports(booster)
    vented_adapter(root, detachable=True)
    workshop["s30"] = True
    ship = flight_ship(root, 71, 0.65)
    vented_skirt(ship, "s30-skirt-panels")
    s30_marks(ship)
    for fore in (True, False):
        fifth_seal(ship, fore)
