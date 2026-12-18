"""Exterior details shared by the early full stacks."""


def serrated_grid(parent, bays=6, label="scalloped-b4-grid"):
    # The first fit check shows a square outer frame with scalloped lower
    # edges, visible even looking straight across from the other grid fin.
    s = skin()
    mid = 2.336
    half = 1.795
    pitch = half * 2 / bays
    corners = [(-half, half), (half, half), (half, -half), (-half, -half)]
    for p, q in zip(corners, corners[1:] + corners[:1]):
        rows = []
        for j in range(bays * 8 + 1):
            t = j / (bays * 8)
            x, y = (p[0] * (1 - t) + q[0] * t, p[1] * (1 - t) + q[1] * t)
            bottom = -0.591 + 0.193 * sqrt(max(0, 1 - ((j % 8) / 4 - 1) ** 2))
            rows.append(
                [
                    (x * m, y * m - mid, z)
                    for m, z in (
                        (1, bottom + 0.014),
                        (1, 0.078),
                        (0.996, 0.092),
                        (0.976, 0.092),
                        (0.974, 0.071),
                        (0.974, bottom + 0.014),
                        (0.986, bottom),
                    )
                ]
            )
        loft(s, "carbon-satin", rows, smooth=False)
    for d in (-1, 1):
        for k in range(1 - bays, bays):
            offset = pitch * k
            x1, x2 = max(-half, -half - offset), min(half, half - offset)
            rows = []
            for z, r in ((-0.391, 0.009), (-0.292, 0.017), (0.079, 0.017), (0.09, 0.008)):
                rows.append(
                    [
                        (x, d * (x + offset) - mid + b * r, z)
                        for x, b in ((x1, -1), (x2, -1), (x2, 1), (x1, 1))
                    ]
                )
            loft(s, "engine-alloy", rows, caps=True, smooth=False)
    for d in (-1, 1):
        rod(s, "titanium", (d * 0.172, -0.393, 0), (d * 0.987, -0.741, -0.092), 0.119, 12)
    finish(s, label, parent, edgeBays=bays)


def external_chine(parent, i, a, top, small=False, dish=False):
    # Faceted sheet cladding. Terminate each with a slanted, flush upper face.
    radius = 4.485
    depth, width = (0.712, 0.569) if small else (1.106, 1.093)
    lo = 1.491
    shoulder = top - depth * 1.42
    s = skin()
    outline = [
        (-0.5, -0.048),
        (-0.505, 0.053),
        (-0.104, 0.958),
        (-0.068, 1),
        (0.068, 1),
        (0.104, 0.958),
        (0.505, 0.053),
        (0.5, -0.048),
    ]

    def section(z, slope=0):
        return [radial(a, radius + v * depth, z - slope * max(0, v), width * u) for u, v in outline]

    loft(
        s,
        "steel-C",
        [section(lo), section(lo + 0.045), section(shoulder - 0.064), section(top, 1.42 * depth)],
        smooth=False,
        caps=True,
    )
    for z in circle(lo + 0.136, shoulder - 0.126, 11):
        loft(s, "weld", [section(z - 0.008), section(z + 0.008)], smooth=False, closed=False)
    for sign in (-1, 1):
        rod(
            s,
            "steel-B",
            radial(a, 4.528, lo, sign * width * 0.504),
            radial(a, 4.528, top - 0.089, sign * width * 0.504),
            0.021,
            7,
        )
    if dish:
        # Round pad set into the inclined plane, tilted with the top face.
        p = radial(a, radius + 0.281 * depth, top - 0.399 * depth)
        q = radial(a, radius + 0.318 * depth, top - 0.359 * depth)
        rod(s, "weld", p, q, 0.218, 32)
        rod(s, "engine-alloy", q, radial(a, radius + 0.337 * depth, top - 0.347 * depth), 0.191, 32)
    finish(s, "booster-chine-" + str(i), parent, smallChine=small, antennaPad=dish)


def orbital_booster(parent, top, first=False, recovered=False):
    booster = node("booster", parent)
    s = skin()
    start = top - 3.832
    if not recovered:
        rolled_bands(s, 2.382, start, 35)
    turn(
        s,
        "steel-C",
        [(4.28, 2.72), (4.291, 1.485), (4.399, 1.41), (4.483, 1.414), (4.502, 1.47), (4.502, 2.408)],
        148,
    )
    drum(s, "ceramic-black", 4.373, 2.793, 3.11, 128, bevel=0.04)
    detail = skin()
    for j in range(5):
        a = tau * (j + 0.5) / 20
        rod(detail, "engine-alloy", radial(a, 2.83, 2.779), radial(a, 4.323, 2.779), 0.071, 8)
        rod(detail, "titanium", radial(a, 4.319, 1.651), radial(a, 3.402, 2.834), 0.053, 8)
        if recovered:
            continue
        plate(detail, "steel-B", a, 4.513, 1.689, 0.334, 0.325, 0.118, 0.033)
        for k in (-1, 1):
            bolt(detail, "titanium", a, 4.549, 1.681, 0.034, 0.04, 0.092 * k)
    for k in range(0 if recovered else 20):
        plate(detail, "steel-C", k * tau / 80, 4.503, 2.227, 0.061, 1.399, 0.071, 0.011)
    segment = finish(detail, "orbital-shields-0", booster)
    for j in range(1, 4):
        linked(segment, booster, "orbital-shields-" + str(j)).rotation_euler.z = tau * j / 4
    for h in (1.48, 2.39, 4.204, 14.99, top - 29.89, start):
        ring(s, "weld", 4.504, h, 0.026, 128, 6)
    # The circumferential doubler is deliberately more muted than the tank.
    band(s, "bell-alloy", 4.509, top - 28.456, 1.06, 146)
    for az in (0, pi):
        a = az + 0.189
        for j in (-1, 1):
            pipe(
                s,
                "steel-A",
                [
                    radial(a, r, z, j * 0.087)
                    for r, z in ((4.274, 2.188), (4.584, 2.706), (4.575, top - 1.312), (4.326, top - 0.82))
                ],
                0.064,
                10,
            )
        for h in circle(3.624, top - 1.79, 37):
            plate(s, "titanium", a, 4.571, h, 0.409, 0.064, 0.192, 0.013)
        for z in (top - 27.422, top - 12.78, top - 5.154):
            service_cover(s, az - 0.316, z, 0.59, 0.69)
        for z in (top - 30.118, top - 32.82, top - 5.131):
            bolt(s, "weld", az - 1.102, 4.496, z, 0.201, 0.057, 0, 20)
            bolt(s, "carbon", az - 1.102, 4.548, z, 0.137, 0.025, 0, 24)
    finish(s, "orbital-tankage", booster)
    s = skin()
    turn(
        s,
        "steel-C",
        [
            (4.498, start - 0.02),
            (4.5, top - 0.057),
            (4.478, top),
            (4.416, top),
            (4.376, top - 0.064),
            (4.371, start),
        ],
        152,
    )
    turn(
        s,
        "engine-alloy",
        [(4.383 * cos(t), start + 0.447 + 1.786 * sin(t)) for t in circle(0, pi / 2, 26)],
        128,
    )
    detail = skin()
    for i in range(11):
        a = tau * i / 88
        # The stiffener has a narrow raised flange instead of a painted line.
        plate(detail, "steel-C", a, 4.55, top - 1.851, 0.041, 3.597, 0.148, 0.009)
        plate(detail, "steel-A", a, 4.624, top - 1.879, 0.099, 3.566, 0.03, 0.006)
        for z in (start + 0.278, top - 0.134):
            bolt(detail, "titanium", a, 4.635, z, 0.022, 0.034, n=6)
    segment = finish(detail, "orbital-stringers-0", booster)
    for j in range(1, 8):
        linked(segment, booster, "orbital-stringers-" + str(j)).rotation_euler.z = tau * j / 8
    for i in range(12):
        a = tau * i / 12
        plate(s, "titanium", a, 4.351, top - 0.397, 0.423, 0.763, 0.173, 0.036)
        plate(s, "steel-C", a, 4.355, top - 0.126, 0.478, 0.13, 0.198, 0.026)
    ring(s, "titanium", 4.43, top - 0.056, 0.043, 132, 7)
    finish(s, "orbital-ribbed-collar", booster)
    for i in range(4):
        a = tau * (i + 0.5) / 4
        if not recovered:
            external_chine(booster, i + 1, a, 25.548 if first else 26.727, first and i % 2 == 1, not first)
        fin = grid_super(booster, i + 1, a, top - 1.212, 0.963, custom=True)
        serrated_grid(fin, 7, "orbital-grid")
    super_heavy_engines(booster)
    return booster


def project_marks(s):
    # Bond ink and fittings to the compound curvature by retaining their
    # original radial offset from a cylindrical 9 m body.
    for i, (x, y, z) in enumerate(s["v"]):
        scale = 1 + (ship_radius(z, 50) - 4.5) / sqrt(x * x + y * y)
        s["v"][i] = (x * scale, y * scale, z)


def flight_serial(ship, number):
    s = skin()
    two = [
        [
            (0, 0.826),
            (0.156, 1),
            (0.832, 1),
            (1, 0.83),
            (1, 0.564),
            (0.858, 0.414),
            (0.213, 0.217),
            (0.213, 0.182),
            (1, 0.182),
            (1, 0),
            (0, 0),
            (0, 0.352),
            (0.799, 0.59),
            (0.799, 0.816),
            (0.207, 0.816),
            (0.207, 0.693),
            (0, 0.693),
        ]
    ]
    four = [
        [(0.563, 1), (0.788, 1), (0.245, 0.371), (1, 0.371), (1, 0.2), (0, 0.2), (0, 0.364)],
        [(0.628, 0.709), (0.821, 0.709), (0.821, 0), (0.628, 0)],
    ]
    numbers = {
        "2": two,
        "4": four,
        "5": [
            [
                (0.025, 0.983),
                (0.962, 0.983),
                (0.962, 0.799),
                (0.223, 0.799),
                (0.223, 0.616),
                (0.846, 0.616),
                (1, 0.499),
                (1, 0.128),
                (0.836, 0),
                (0.142, 0),
                (0, 0.128),
                (0, 0.293),
                (0.213, 0.293),
                (0.213, 0.183),
                (0.789, 0.183),
                (0.789, 0.427),
                (0.025, 0.427),
            ]
        ],
    }
    for direction in (-1, 1):
        a = pi + direction * 0.868
        for j, paths in enumerate((glyphs["S"], numbers[number[0]], numbers[number[1]])):
            for path in paths:
                decal(
                    s,
                    "carbon",
                    a,
                    4.518,
                    39.579,
                    [((y - 0.5) * 0.48, (1.5 - j * 1.173 - x) * 0.346) for x, y in path],
                )
    project_marks(s)
    finish(s, "s" + number + "-serials", ship)


def aft_marking(ship, z=39.34):
    ink = skin()
    for k, outline in enumerate(glyphs["X"]):
        decal(ink, "carbon", pi, 4.519 + k * 0.001, z, [((x - 0.497) * 1.065, y * 0.629) for x, y in outline])
    # Blue circular patches below the X in SpaceX's April 2023 overhead view.
    for dx in (-0.409, 0, 0.409):
        for offset in (0, 0.463):
            a = pi + dx / 4.5
            h = z - 0.253 - offset - (0.244 if dx == 0 else 0)
            for key, r, size in (("weld", 4.498, 0.183), ("steel-B", 4.518, 0.172), ("navy", 4.531, 0.149)):
                bolt(ink, key, a, r, h, size, 0.021, 0, 6)
    for d in (-1, 1):
        bolt(ink, "steel", pi + d * 0.164, 4.49, z + 0.544, 0.079, 0.052, 0, 12)
    project_marks(ink)
    finish(ink, "leeward-emblem", ship, roundPatches=6)


def flight_ship(root, base, fold, first=False):
    ship = node("ship", root, (0, 0, base))
    workshop["forebody"] = 13.452
    starship_hull(ship, 50, door=False, conduit_top=23.725)
    shield(ship, 50)
    ship_engines(ship)
    for side in (-1, 1):
        ship_flap(ship, True, side, 50, True, fold + 0.061)
        ship_flap(ship, False, side, 50, True, fold)
    s = skin()
    h = 28.022
    # Narrow closed payload slot with clipped lower corners.
    for key, r, k in (("weld", 4.519, 1.049), ("titanium", 4.531, 1.018), ("steel-C", 4.54, 0.976)):
        rows = []
        for dz, w in ((-0.386, 2.613), (-0.139, 3.016), (0.203, 3.016), (0.289, 2.988), (0.368, 2.841)):
            rows.append([radial(pi + x * k / 4.5, r, h + k * dz) for x in circle(-w, w, 92)])
        loft(s, key, rows, closed=False)
    for d in (-1, 1):
        for a in circle(0.02, 0.632, 18):
            bolt(s, "weld", pi + d * a, 4.541, h + 0.408, 0.016, 0.022, n=5)
        if first:
            for j in (-1, 0, 1):
                plate(
                    s, "steel-B", pi + d * (0.713 + 0.022 * j), 4.539, h - 0.722, 0.048, 7.377, 0.144, 0.011
                )
            for z in circle(h - 4.252, h + 2.821, 12):
                plate(s, "weld", pi + d * 0.713, 4.565, z, 0.334, 0.069, 0.113, 0.009)
        for z in (1.318, 4.477, 6.231, 9.742, 12.055):
            box(s, "titanium", (4.482 * d, 0.249, z), (0.447, 0.614, 0.147), 0, 0.031)
        for z in (23.277, 26.154, 31.067):
            service_cover(s, pi + d * 1.028, z, 0.336, 0.516)
    # Repeating spot-weld tracks terminate in rounded arcs on the aft skirt.
    tracks = skin()
    for k in range(8):
        a = (k + 0.5) * pi / 96
        for d in (-1, 1):
            for i in range(0, 66, 2):
                z = 0.272 + i * 0.107
                bolt(tracks, "weld", a + d * 0.009, 4.499, z, 0.011, 0.017, n=4)
        for z in (0.379, 1.377, 3.421, 5.143, 6.621):
            tube(
                tracks,
                "weld",
                [radial(a + 0.009 * cos(t), 4.512, z + 0.042 * sin(t)) for t in circle(pi, tau, 6)],
                0.006,
                4,
            )
    group = finish(tracks, "aft-weld-strip-0", ship, az=pi / 2)
    for k in range(1, 12):
        linked(group, ship, "aft-weld-strip-" + str(k)).rotation_euler.z = pi / 2 + k * pi / 12
    for h in (1.188, 3.252, 4.996, 6.477):
        band(s, "weld", 4.511, h, 0.039, 80, (pi * 0.51, pi * 1.49))
    for z in (7.845, 8.293):
        for r, k in ((4.503, 0.121), (4.537, 0.097)):
            bolt(s, "engine-alloy" if r > 4.52 else "steel-B", pi + 0.322, r, z, k, 0.042, n=18)
    finish(s, "sealed-payload-hatch", ship, sideStiffeners=first)
    return ship


def vented_skirt(ship, part):
    s = skin()
    # The two small banks of dark recesses appear on the unshielded skirt.
    for i in range(15):
        a = pi + (i - 7) * 0.146
        z = 3.482 if i not in (2, 6, 7, 8, 12) else 4.454
        plate(s, "titanium", a, 4.52, z, 0.172, 0.292, 0.068, 0.028)
        plate(s, "shadow", a, 4.559, z, 0.11, 0.202, 0.021, 0.009)
        for h in (-0.112, 0.112):
            bolt(s, "bell-alloy", a, 4.55, z + h, 0.016, 0.019, n=6)
    for d in (-1, 1):
        a = pi + 0.982 * d
        for r, size, key in (
            (4.477, 0.462, "weld"),
            (4.532, 0.415, "rim"),
            (4.576, 0.326, "engine-alloy"),
            (4.612, 0.263, "carbon"),
        ):
            bolt(s, key, a, r, 22.028, size, 0.057, 0, 32)
        for j in range(12):
            t = tau * j / 12
            bolt(s, "steel", a, 4.575, 22.028 + 0.371 * cos(t), 0.022, 0.024, 0.371 * sin(t), 8)
        pipe(
            s,
            "steel-B",
            [
                radial(pi + d * 0.197, r, z)
                for z, r in ((0.532, 4.407), (1.037, 4.587), (10.85, 4.587), (11.429, 4.427))
            ],
            0.043,
            9,
        )
        plate(s, "steel-C", pi + d * 0.61, 4.49, 1.353, 0.327, 0.394, 0.181, 0.052)
        bolt(s, "carbon-satin", pi + d * 0.61, 4.559, 1.322, 0.1, 0.042, n=20)
        bolt(s, "navy", pi + d * 0.61, 4.599, 1.322, 0.073, 0.017, n=24)
    finish(s, part, ship, recesses=15)
