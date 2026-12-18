"""Dual 12.8 m photovoltaic blankets. The root spacing is an estimate from public imagery."""


def mini_drive(bus, d):
    s = skin()
    for j in (-1, 1):
        y = 0.169 * j
        box(s, "black-rail", (1.267 * d, y, 0.327), (0.151, 0.079, 0.134), bevel=0.011)
        for k in (-1, 1):
            rod(
                s,
                "black-screw",
                (d * (1.267 + k * 0.042), y, 0.391),
                (d * (1.267 + k * 0.042), y, 0.406),
                0.013,
                8,
            )
        for x in (1.213, 1.315):
            rod(s, "graphite", (x * d, y, 0.338), (1.309 * d, 0.046 * j, 0.445), 0.025, 12)
    for k, r, start, end in (
        ("low-glint", 0.108, 1.237, 1.396),
        ("black-rail", 0.113, 1.325, 1.374),
    ):
        rod(s, k, (start * d, 0, 0.416), (end * d, 0, 0.416), r, 64)
    for i in range(12):
        a = tau * i / 12
        r = 0.099
        rod(
            s,
            "black-screw",
            (1.373 * d, r * cos(a), 0.416 + r * sin(a)),
            (1.381 * d, r * cos(a), 0.416 + r * sin(a)),
            0.007,
            8,
        )
    finish(s, "array-drive", bus)
    # A separate sleeve lets the shaft turn inside a true annular bearing.
    s = skin()
    turn(
        s,
        "graphite",
        [
            (0.089, 1.389),
            (0.089, 1.417),
            (0.094, 1.424),
            (0.094, 1.447),
            (0.091, 1.451),
            (0.055, 1.451),
            (0.054, 1.448),
            (0.054, 1.389),
            (0.089, 1.389),
        ],
        80,
    )
    ring(s, "shield-edge", 0.089, 1.409, 0.003, 80)
    ring(s, "black-screw", 0.074, 1.452, 0.002, 80)
    sleeve = finish(s, "drive-sleeve", bus, (0, 0, 0.416))
    sleeve.rotation_euler.y = d * pi / 2


def mini_lattice(g):
    # Two levels of open trusses pivot on common pins. The vented web is real geometry.
    s = skin()
    for side in (-1, 1):
        box(s, "black-rail", (1.494, 0.218 * side, 0), (0.049, 0.431, 0.093), bevel=0.009)
        for z in (-0.041, 0.041):
            rod(s, "graphite", (1.481, side * 0.065, z), (1.53, side * 0.37, z), 0.017, 12)
        rod(s, "black-screw", (1.503, side * 0.396, -0.101), (1.503, side * 0.396, 0.139), 0.026, 24)
    rod(s, "graphite", (1.463, 0, 0), (1.558, 0, 0), 0.076, 64)
    rod(s, "black-screw", (1.4, 0, 0), (1.484, 0, 0), 0.051, 80)
    finish(s, "array-fork", g)
    lattice = skin()
    strap = skin()
    # Each bay has a single diagonal per window. Alternate the diagonal to avoid overdraw.
    for i in range(5):
        left = 1.503 + i * 2.895
        right = left + 2.895
        for d in (-1, 1):
            y0 = d * 0.396
            y1 = -y0
            z = 0.047 * d
            for a in (-1, 1):
                rod(lattice, "graphite", (left, y0, z + a * 0.032), (right, y1, z + a * 0.032), 0.009, 8)
            for j in range(36):
                u = j / 36
                v = (j + 1) / 36
                r = 0.032 if j % 2 else -0.032
                rod(
                    lattice,
                    "black-screw",
                    (left + 2.895 * u, y0 * (1 - 2 * u), z + r),
                    (left + 2.895 * v, y0 * (1 - 2 * v), z - r),
                    0.005,
                    6,
                )
            for k in (0, 0.5):
                if k and d < 0:
                    continue
                x = left + 2.895 * k
                y = y0 * (1 - 2 * k)
                rod(strap, "graphite", (x, y, -0.105), (x, y, 0.108), 0.019, 24)
                for a in (-1, 1):
                    drum(
                        strap,
                        "black-screw",
                        0.032,
                        a * 0.092 - 0.008,
                        a * 0.092 + 0.008,
                        32,
                        (x, y, 0),
                        0.003,
                    )
                    drum(strap, "steel", 0.011, a * 0.105 - 0.006, a * 0.105 + 0.006, 8, (x, y, 0))
                if x >= 3.19:
                    rod(strap, "shield-edge", (x, y, 0.106), (x, y, 0.195), 0.009, 12)
                    box(strap, "nadir-damper", (x, y, 0.194), (0.149, 0.059, 0.014), bevel=0.003)
    for d in (-1, 1):
        rod(strap, "graphite", (15.978, d * 0.396, -0.096), (15.978, d * 0.396, 0.201), 0.018, 24)
    for x in (3.207, 15.971):
        box(strap, "mirror-hemming", (x, 0, 0.195), (0.019, 4.099, 0.015), bevel=0.004)
        for d in (-1, 1):
            target = 0.396 * d * (1 - 2 * (x - 1.503) / 2.895) if x < 4 else 0.396 * d
            rod(strap, "shield-edge", (x, 0.317 * d, 0.192), (x, target, 0.047 * d), 0.012, 14)
    finish(lattice, "open-diagonals", g)
    finish(strap, "array-pins", g)


def mini_arrays(bus):
    for d in (-1, 1):
        mini_drive(bus, d)
    group = node("solar-pair", bus)
    right = node("east-array", group, (0, 0, 0.416), solarTurn=0.925)
    mini_lattice(right)
    bay = segment_strip(4.1, 0.8, 26, 5, "intercell-dark")
    sail = node("photovoltaic-area", right, (3.19, 0, 0.202), length=12.8, width=4.1)
    for i in range(16):
        label = "wing-strip-" + str(i + 1)
        panel = linked(first, sail, label) if i else finish(bay, label, sail, cells=130)
        if not i:
            first = panel
            panel.rotation_euler = (-pi / 2, 0, -pi / 2)
        panel.location = (0.8 * (i + 0.5), 0, 0)
    left = linked(right, group, "west-array")
    left.rotation_euler.z = pi
    left["solarTurn"] = -0.925
