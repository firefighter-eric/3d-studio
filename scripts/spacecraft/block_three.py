"""B19 exterior. All stations and details are visual estimates from the rollout photos."""


def trussed_crown(booster):
    assembly = node("integral-interstage", booster, openBays=20)
    s = skin()
    # The dome remains visible between the sloping supports.
    turn(s, "steel-C", [(4.492 * cos(t), 69.247 + 1.885 * sin(t)) for t in circle(0, pi / 2, 30)], 152)
    for a in (0.218, 0.375, 0.681, 1.119):
        ring(s, "weld", 4.496 * cos(a), 69.247 + 1.887 * sin(a), 0.014, 136, 7)
    for i in range(20):
        a = tau * i / 20
        tube(
            s,
            "weld",
            [radial(a, 4.498 * cos(t), 69.247 + 1.888 * sin(t)) for t in circle(0.02, 1.334, 18)],
            0.012,
            6,
        )
    drum(s, "titanium", 0.447, 71.107, 71.157, 68, bevel=0.021)
    turn(
        s,
        "steel-B",
        [
            (4.335, 71.997),
            (4.474, 71.991),
            (4.508, 72.024),
            (4.508, 72.264),
            (4.476, 72.3),
            (4.33, 72.3),
            (4.319, 72.27),
            (4.319, 72.032),
            (4.335, 71.997),
        ],
        164,
    )
    for z in (72.019, 72.247):
        ring(s, "weld", 4.508, z, 0.018, 168, 6)
    finish(s, "crown-rim-and-dome", assembly)
    s = skin()
    plate(s, "titanium", 0, 4.511, 68.852, 0.336, 0.849, 0.113, 0.036)
    for d in (-1, 1):
        p = radial(0, 4.573, 69.19, d * 0.042)
        q = radial(d * 0.119, 4.41, 72.076)
        ray = Vector(q) - Vector(p)
        tube(
            s,
            "steel-A",
            [Vector(p) + ray * t for t in (0, 0.054, 0.111, 0.873, 0.935, 1)],
            [0.048, 0.087, 0.107, 0.107, 0.083, 0.051],
            18,
        )
        plate(s, "bell-alloy", d * 0.119, 4.382, 72.061, 0.221, 0.28, 0.219, 0.029)
        for z in (68.515, 68.679, 68.853, 69.042):
            bolt(s, "rim", 0, 4.561, z, 0.021, 0.019, d * 0.088)
    bolt(s, "engine-alloy", 0, 4.538, 69.165, 0.078, 0.062, n=18)
    sector = finish(s, "crown-strut-01", assembly, braces=2)
    for i in range(1, 20):
        linked(sector, assembly, "crown-strut-" + str(i + 1).zfill(2)).rotation_euler.z = tau * i / 20


def block_three_fin(parent, heading, index, catch, *, bearing_only=False):
    # The fin sits on a round pod without the exposed, downward actuator of V1.
    support = node(
        "grid-fin-hinge-" + str(index), parent, radial(heading, 4.517, 65.25), heading, catchFin=catch
    )
    s = skin()
    for key, depth, length, r in (
        ("titanium", -0.161, 0.234, 0.618),
        ("engine-alloy", 0.039, 0.134, 0.531),
        ("steel-C", 0.131, 0.076, 0.492),
        ("carbon-satin", 0.188, 0.472, 0.344),
    ):
        bolt(s, key, 0, depth, 0, r, length, n=64)
    for t in circle(0, 15 * pi / 8, 15):
        bolt(s, "steel", 0, 0.157, 0.454 * cos(t), 0.029, 0.078, 0.454 * sin(t))
    if catch:
        for d in (-1, 1):
            rod(s, "bell-alloy", (d * 0.187, -0.361, -0.043), (d * 1.212, -0.738, -0.013), 0.12, 14)
        bolt(s, "steel", 0, 0.403, -0.353, 0.163, 0.527, n=26)
        bolt(s, "titanium", 0, 0.886, -0.353, 0.206, 0.112, n=26)
        bolt(s, "engine-alloy", 0, 0.993, -0.353, 0.144, 0.039, n=22)
    for key, r, y in (("weld", 0.239, -0.041), ("steel", 0.208, 0.04), ("carbon", 0.138, 0.084)):
        bolt(s, key, 0, y, 2.156, r, 0.082, n=28)
    finish(s, "integrated-bearing", support)
    grid = node("booster-grid-fin-" + str(index), support, articulation="grid-fin")
    s = skin()
    if bearing_only:
        return grid
    # Cut each inner vane back to the frame. The scalloped trailing edges
    # line up with each half diamond viewed from below.
    half = 1.825
    pitch = 2 * half / 9
    offset = 2.433

    def coord(u, v, z):
        return (u, v - offset + (0.193 * z if not catch else 0), z)

    corners = [(-half, half), (half, half), (half, -half), (-half, -half)]
    for p, q in zip(corners, corners[1:] + corners[:1]):
        rows = []
        for j in range(91):
            t = j / 90
            bottom = -0.362 + 0.157 * sqrt(max(0, 1 - ((j % 10) / 5 - 1) ** 2))
            u, v = [l + (r - l) * t for l, r in zip(p, q)]
            rows.append(
                [
                    coord(u * m, v * m, z)
                    for m, z in (
                        (1, bottom + 0.014),
                        (1, 0.161),
                        (0.996, 0.173),
                        (0.978, 0.173),
                        (0.974, 0.154),
                        (0.974, bottom + 0.014),
                        (0.986, bottom),
                    )
                ]
            )
        loft(s, "carbon-satin", rows, smooth=False)
    for d in (1, -1):
        for j in range(-8, 9):
            k = pitch * j
            left = max(-half, -half - k)
            right = min(half, half - k)
            rows = []
            for z, t in ((-0.217, 0.008), (-0.172, 0.016), (0.152, 0.016), (0.169, 0.008)):
                rows.append(
                    [
                        coord(u, d * (u + k) + b * t, z)
                        for u, b in ((left, -1), (right, -1), (right, 1), (left, 1))
                    ]
                )
            loft(s, "engine-alloy", rows, smooth=False, caps=True)
    finish(s, "raked-grid" if not catch else "side-grid", grid, edgeBays=9)


def booster_cladding(booster, index, az, high):
    s = skin()
    top = 30.332 if high else 22.97

    # Long faceted chine with a clipped foot and a descending leading edge.
    def cross_section(z, depth=1, slant=0):
        return [
            radial(az, 4.477 + r * depth, z - slant * max(0, r), x)
            for x, r in (
                (-0.61, -0.06),
                (-0.615, 0.089),
                (-0.235, 1.259),
                (-0.167, 1.352),
                (0.167, 1.352),
                (0.235, 1.259),
                (0.615, 0.089),
                (0.61, -0.06),
            )
        ]

    loft(
        s,
        "steel-C",
        [
            cross_section(4.042, 0.427),
            cross_section(4.675),
            cross_section(top - 2.073),
            cross_section(top, 1, 1.49),
        ],
        caps=True,
        smooth=False,
    )
    for z in circle(4.816, top - 2.15, 14 if high else 10):
        loft(
            s,
            "weld",
            [cross_section(z - 0.009, 1.008), cross_section(z + 0.009, 1.008)],
            closed=False,
            smooth=False,
        )
    for d in (-1, 1):
        rod(
            s,
            "steel-A",
            radial(az, 4.547, 4.16, d * 0.614),
            radial(az, 4.55, top - 0.198, d * 0.614),
            0.026,
            8,
        )
    finish(s, "angled-chine-" + str(index), booster, longChine=high)


def third_generation_booster(root, *, include_fins=True, skirt_ports=True):
    booster = node("booster", root, generation=3)
    s = skin()
    rolled_bands(s, 4.315, 69.263, 35)
    turn(
        s,
        "carbon-satin",
        [(4.389, 3.045), (4.523, 3.049), (4.53, 3.082), (4.518, 4.329), (4.481, 4.398)],
        148,
    )
    drum(s, "carbon-satin", 4.421, 2.839, 3.411, 152, bevel=0.046)
    for r, z in (
        (0.325, 2.814),
        (1.697, 2.834),
        (3.457, 2.835),
        (4.51, 3.174),
        (4.524, 4.248),
        (4.5, 69.226),
    ):
        ring(s, "titanium", r, z, 0.032, 136, 8)
    for h in (5.686, 26.731, 47.91, 58.874, 63.179):
        band(s, "weld", 4.51, h, 0.038, 144)
    raceway(s, pi, 32.153, 69.223, 0.713, 0.215)
    pipe(
        s,
        "engine-alloy",
        [radial(pi, r, h) for r, h in ((4.41, 4.12), (4.586, 5.553), (4.593, 34.823), (4.345, 35.121))],
        0.083,
        12,
    )
    for d in (-1, 1) if skirt_ports else ():
        az = pi + d * 0.316
        for r, key, size in (
            (4.404, "bell-alloy", 0.473),
            (4.526, "titanium", 0.389),
            (4.611, "carbon-satin", 0.301),
        ):
            bolt(s, key, az, r, 5.034, size, 0.114, 0, 6)
        for dz in (-1, 1):
            bolt(s, "steel-C", az, 4.715, 5.034 + dz * 0.126, 0.085, 0.032, dz * 0.128, 14)
        pipe(
            s,
            "titanium",
            [radial(pi, 4.64, 5.31), radial(pi, 4.665, 4.781, 0.255 * d), radial(pi, 4.73, 4.011, 0.573 * d)],
            0.039,
            12,
        )
    finish(s, "block-three-tank", booster)
    # Cable clips and junction plates on the narrow dark service belt. Each
    # segment is instanced from one editable group, including its lower apron.
    part = skin()
    for j in range(5):
        z = 3.692 + j * 0.143
        turn(
            part,
            ("engine-alloy", "titanium", "bell-alloy")[j % 3],
            [(4.582 + 0.038 * cos(t), z + 0.038 * sin(t)) for t in circle(0, tau, 10)],
            16,
            arc=(-pi / 20, pi / 20),
        )
    for a in (-0.113, 0.002, 0.11):
        plate(part, "carbon", a, 4.574, 3.983, 0.205, 0.778, 0.193, 0.033)
        for z in (3.719, 4.181):
            plate(part, "titanium", a, 4.676, z, 0.189, 0.098, 0.044, 0.012)
            for d in (-1, 1):
                bolt(part, "rim", a, 4.692, z, 0.017, 0.034, d * 0.061)
    for a in (-0.051, 0.051):
        pipe(
            part,
            "engine-alloy",
            [radial(a, r, z) for r, z in ((4.614, 3.722), (4.67, 3.378), (4.512, 3.169), (4.427, 2.866))],
            0.024,
            8,
        )
    for a in (-0.076, 0.076):
        plate(part, "carbon-satin", a, 4.512, 3.263, 0.666, 0.542, 0.099, 0.043)
        plate(part, "engine-alloy", a, 4.567, 3.261, 0.093, 0.217, 0.057, 0.027)
    for z in circle(57.931, 69.12, 56):
        bolt(part, "weld", 0, 4.499, z, 0.018, 0.019, 0, 5)
    for z in circle(4.578, 6.751, 17):
        bolt(part, "titanium", 0, 4.497, z, 0.021, 0.022, 0, 6)
    for a in (-0.072, 0.073):
        for d in (-1, 1):
            for z in (3.112, 3.403):
                bolt(part, "titanium", a, 4.558, z, 0.014, 0.018, 0.25 * d, 6)
        plate(part, "shadow", a, 4.591, 3.264, 0.079, 0.194, 0.036, 0.013)
    segment = finish(part, "aft-band-01", booster, az=pi / 20)
    for i in range(1, 20):
        linked(segment, booster, "aft-band-" + str(i + 1).zfill(2)).rotation_euler.z = (i + 0.5) * pi / 10
    for index, a in enumerate((1.027, 2.798, -2.798, -1.027)):
        booster_cladding(booster, index + 1, a, abs(a) > 2)
    if include_fins:
        for i, a in enumerate((pi / 2, -pi / 2, 0)):
            block_three_fin(booster, a, i + 1, i != 2)
    trussed_crown(booster)
    third_generation_cluster(booster)
    return booster
