"""S37 windward view. Shape and exposed blanket locations estimated from photos."""

S37_FORE = [
    (41.156, 0.166),
    (41.274, 1.62),
    (41.388, 3.01),
    (41.443, 3.12),
    (43.154, 3.573),
    (43.283, 3.485),
    (44.31, 2.787),
    (46.78, 0.963),
    (47.94, 0.139),
]
S37_AFT = [
    (0.166, 0.175),
    (0.199, 3.488),
    (0.236, 3.73),
    (0.29, 3.769),
    (7.389, 3.769),
    (7.492, 3.735),
    (12.759, 0.526),
    (13.22, 0.108),
]

finishes.update({"silica-felt": ("d5d2c9", 0.03, 0.882), "tile-tape": ("585858", 0.18, 0.562)})


def s37_extent(z):
    if z < 38:
        return pi / 2 + 0.031
    if z < 41:
        return pi / 2 + 0.031 + 0.136 * (z - 38)
    return 2.037 + min(0.383, 0.106 * (z - 41))


def underlay_patch(s, row):
    # Place the light blanket below the ceramic face but above the black liner.
    first = len(s["v"])
    for x, y, h in row:
        r = sqrt(x * x + y * y)
        s["v"].append((x * (1 + 0.016 / r), y * (1 + 0.016 / r), h))
    face(s, "silica-felt", list(range(first, first + 6)))


def damaged_courses(ship):
    # Ringwatchers counted 26 + 26 + 17 on the hull. Individual locations
    # and the split between rows are approximate, especially at the flank.
    missing = {}
    for row, first, n in (
        (220, -3, 7),
        (204, -4, 9),
        (199, 0, 3),
        (189, -1, 4),
        (181, 0, 3),
        (220, -13, 4),
        (210, -16, 7),
        (189, -15, 6),
        (164, -15, 9),
        (180, -29, 3),
        (164, -30, 4),
        (147, -28, 5),
        (118, -27, 5),
    ):
        missing.setdefault(row, []).extend(range(first, first + n))
    shield(ship, 52.1, missing=missing)


def s37_wing(s, fore, side, stations):
    # Hexagonal return rows follow the sweep and relief of both leading edges.
    z0, x0, y0, _ = stations[0]
    gap_rows = (11, 26) if fore else (15, 42, 53)
    for k in range(1, 80):
        z = z0 + 0.2055 * k
        if z > stations[-1][0] - 0.17:
            break
        for (a, x, y, w), (b, u, v, l) in zip(stations, stations[1:]):
            if a <= z < b:
                f = (z - a) / (b - a)
                px = x + (u - x) * f
                py = y + (v - y) * f
                span = w + (l - w) * f
                break
        for j in range(18):
            p = 0.159 + 0.23734 * (j + 0.5 * (k % 2))
            if p > span - 0.154:
                break
            gap = k in gap_rows and j in (1, 2)
            key = "silica-felt" if gap else "tile-" + str((k * j * 17 + 3 * j + k) % 4)
            begin = len(s["v"])
            for t in circle(0, tau, 6)[:-1]:
                q = p + 0.134 * sin(t)
                s["v"].append(
                    (side * (px - x0 + q), py - y0 - 0.344 * (1 - 0.32 * q / span), z - z0 - 0.134 * cos(t))
                )
            face(s, key, list(range(begin, begin + 6))[::side])
    if not fore:
        box(s, "tile-tape", (side * 1.74, -0.313, 0.119), (3.465, 0.117, 0.164), bevel=0.041)
