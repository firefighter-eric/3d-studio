"""Vector paint bonded to cylindrical skins. Widths are arc lengths, not chords."""

# Each outline is drawn in its own 1 x 1 cell. Open counters are separate strokes.
glyphs = {
    "S": [
        [
            (0.05, 0.94),
            (0.12, 1),
            (0.92, 1),
            (1, 0.9),
            (1, 0.72),
            (0.81, 0.72),
            (0.81, 0.82),
            (0.2, 0.82),
            (0.2, 0.6),
            (0.88, 0.6),
            (1, 0.49),
            (1, 0.1),
            (0.92, 0),
            (0.08, 0),
            (0, 0.09),
            (0, 0.28),
            (0.19, 0.28),
            (0.19, 0.18),
            (0.8, 0.18),
            (0.8, 0.41),
            (0.1, 0.41),
            (0.02, 0.49),
        ]
    ],
    "P": [
        [(0, 0), (0.21, 0), (0.21, 0.35), (0.88, 0.35), (1, 0.46), (1, 0.89), (0.9, 1), (0, 1)],
        [(0.21, 0.53), (0.79, 0.53), (0.79, 0.82), (0.21, 0.82)],
    ],
    "A": [[(0.02, 0.2), (0.43, 0.2), (0.52, 0.39), (0.13, 0.39)], [(0.34, 1), (0.58, 1), (1, 0), (0.74, 0)]],
    "C": [
        [
            (1, 0.8),
            (0.22, 0.8),
            (0.22, 0.2),
            (1, 0.2),
            (1, 0),
            (0.12, 0),
            (0, 0.12),
            (0, 0.88),
            (0.12, 1),
            (1, 1),
        ]
    ],
    "E": [
        [(0, 1), (1, 1), (1, 0.81), (0, 0.81)],
        [(0, 0.59), (0.74, 0.59), (0.74, 0.42), (0.21, 0.42), (0.21, 0.19), (1, 0.19), (1, 0), (0, 0)],
    ],
    "X": [
        [(0, 1), (0.31, 1), (0.54, 0.65), (0.39, 0.48)],
        [(0.51, 0.32), (0.66, 0.48), (1, 0), (0.73, 0)],
        [
            (-0.07, 0),
            (0.19, 0.36),
            (0.5, 0.71),
            (0.9, 1.03),
            (1.33, 1.29),
            (1.74, 1.45),
            (1.22, 1.18),
            (0.81, 0.87),
            (0.46, 0.48),
            (0.2, 0),
        ],
    ],
    "F": [
        [
            (0, 0),
            (0.22, 0),
            (0.22, 0.39),
            (0.81, 0.39),
            (0.81, 0.58),
            (0.22, 0.58),
            (0.22, 0.81),
            (1, 0.81),
            (1, 1),
            (0, 1),
        ]
    ],
    "9": [
        [
            (0.48, 0),
            (0.73, 0),
            (1, 0.52),
            (1, 0.9),
            (0.87, 1),
            (0.13, 1),
            (0, 0.9),
            (0, 0.46),
            (0.13, 0.36),
            (0.66, 0.36),
        ],
        [(0.22, 0.55), (0.79, 0.55), (0.79, 0.81), (0.22, 0.81)],
    ],
    "H": [
        [
            (0, 0),
            (0.21, 0),
            (0.21, 0.4),
            (0.77, 0.4),
            (0.77, 0),
            (1, 0),
            (1, 1),
            (0.77, 1),
            (0.77, 0.6),
            (0.21, 0.6),
            (0.21, 1),
            (0, 1),
        ]
    ],
}


def decal(s, key, az, r, z, points, curved=False):
    # Triangulate first, then subdivide the longer edges. Otherwise the chords
    # of a wide letter cut through the paint under it.
    from mathutils.geometry import tessellate_polygon

    loop = [Vector((x, y, 0)) for x, y in points]

    def patch(a, b, c):
        if max(abs(a.x - b.x), abs(b.x - c.x), abs(c.x - a.x)) > 0.085 * r or (
            curved and max(a.y, b.y, c.y) - min(a.y, b.y, c.y) > 0.178
        ):
            ab, bc, ca = (a + b) / 2, (b + c) / 2, (c + a) / 2
            for tri in ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca)):
                patch(*tri)
            return
        base = len(s["v"])
        s["v"].extend(radial(az + p.x / r, r, z + p.y) for p in (a, b, c))
        front = (b - a).cross(c - a).z > 0
        face(s, key, [base, base + 1, base + 2] if front else [base, base + 2, base + 1])

    for indices in tessellate_polygon([loop]):
        patch(*(loop[i] for i in indices))


def spacex(s, az, r, z, w, vertical=True, color="navy", base="ceramic-white", swoosh="seam"):
    for i, ch in enumerate("SPACEX"):
        x0 = (0 if vertical else (i - 2.5) * 1.24) * w
        h = w * (0.66 if vertical else 0.60)
        y0 = (2.5 - i) * w * 1.29 if vertical else 0
        for j, path in enumerate(glyphs[ch]):
            ink = base if ch == "P" and j else swoosh if ch == "X" and j == 2 else color
            decal(s, ink, az, r + j * 0.0015, z, [(x0 + (x - 0.5) * w, y0 + (y - 0.5) * h) for x, y in path])


def flag(s, az, r, z, w):
    h = w / 1.9

    def stripe(ink, rad, x1, x2, y1, y2):
        band(s, ink, rad, z + (y1 + y2) / 2, y2 - y1, 32, (az + x1 / r, az + x2 / r))

    stripe("enamel", r, -w / 2, w / 2, -h / 2, h / 2)
    for i in range(0, 13, 2):
        stripe("red", r + 0.002, -w / 2, w / 2, h * (i / 13 - 0.5), h * ((i + 1) / 13 - 0.5))
    stripe("navy", r + 0.004, -w / 2, -0.1 * w, h * (0.5 - 7 / 13), h / 2)
    for j in range(9):
        for k in range(6 - j % 2):
            x = w * (-0.5 + 0.4 * (k + 0.5 + 0.5 * (j % 2)) / 6)
            y = h * (0.5 - (j + 1) * 7 / 130)
            path = [
                (x + h * size * sin(i * pi / 5), y + h * size * cos(i * pi / 5))
                for i in range(10)
                for size in [0.027 if i % 2 == 0 else 0.011]
            ]
            decal(s, "enamel", az, r + 0.006, z, path)


finishes.update(
    {
        "blizzard": ("f5f6f6", 0.12, 0.62),
        "early-blue": ("265c9a", 0.18, 0.33),
        "falcon-red": ("982e2b", 0.22, 0.39),
    }
)


def falcon_crest(
    ink, a, r, z, ink_base="enamel", colour="falcon-red", round_nine=False, crest_only=False, show_flag=True
):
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
    glyphs["stencil-A"] = [
        [(0, 0), (0.392, 1), (0.608, 1), (1, 0), (0.782, 0), (0.5, 0.747), (0.218, 0)],
        [(0.205, 0.24), (0.795, 0.24), (0.728, 0.409), (0.272, 0.409)],
    ]
    for i, ch in enumerate("FALCON"):
        for j, path in enumerate(glyphs["stencil-A" if ch == "A" else ch]):
            decal(
                ink,
                ink_base if ch == "O" and j else "carbon",
                a,
                r + 0.003 * j,
                z - 0.254,
                [((x - 0.5) * 0.239 + (i - 2.5) * 0.404, y * 0.208) for x, y in path],
            )
    if crest_only:
        return
    if round_nine:
        for m, dx, rx, ry, offset in (
            ("carbon", 0, 0.285, 0.211, 0),
            (ink_base, -0.016, 0.158, 0.158, 0.003),
        ):
            decal(
                ink,
                m,
                a,
                r + offset,
                z - 0.64,
                [(dx + rx * cos(t), ry * sin(t)) for t in circle(0, tau, 36)[:-1]],
            )
        decal(
            ink,
            "carbon",
            a,
            r + 0.001,
            z - 0.64,
            [
                (0.282, 0),
                (0.246, -0.159),
                (0.176, -0.277),
                (0.064, -0.354),
                (-0.065, -0.398),
                (-0.247, -0.42),
                (-0.093, -0.362),
                (0.014, -0.278),
                (0.081, -0.166),
                (0.114, -0.095),
                (0.129, -0.058),
            ],
        )
        if show_flag:
            flag(ink, a, r, z - 1.861, 1.899)
        return
    for j, path in enumerate(glyphs["9"]):
        decal(
            ink,
            ink_base if j else "navy",
            a,
            r + 0.003 * j,
            z - 1.007,
            [((x - 0.5) * 0.506, y * 0.535) for x, y in path],
        )
    if show_flag:
        flag(ink, a, r, z - 1.811, 1.564)
