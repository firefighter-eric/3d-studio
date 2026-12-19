"""Ribbed sections and open circular hardpoints of the short B6 assembly."""

finishes.update(
    {
        "b6-web": ("b4b2b0", 0.855, 0.252),
        "b6-fold": ("d5d4cf", 0.801, 0.314),
        "b6-shadow": ("747275", 0.746, 0.434),
        "b6-tack": ("948c7e", 0.764, 0.361),
        "b6-lug": ("b3a28b", 0.795, 0.415),
    }
)


def b61_channel(base, tip, upper):
    # Folded steel, with the open ends returned into the wall. Keep both
    # skins and the two lips separate so the cavity survives a close-up.
    s = skin()
    section = [
        (-0.116, 0.003),
        (-0.093, 0.004),
        (-0.074, 0.011),
        (-0.067, 0.023),
        (-0.052, 0.107),
        (-0.046, 0.119),
        (-0.032, 0.123),
        (0.032, 0.123),
        (0.046, 0.119),
        (0.052, 0.107),
        (0.067, 0.023),
        (0.074, 0.011),
        (0.093, 0.004),
        (0.116, 0.003),
    ]

    def make(d):
        rows = []
        for k in range(6):
            row = []
            for x, y in section:
                t = y / 0.123
                h0 = base + (0.119 if upper else 0.052) * t
                h1 = tip - (0.039 if upper else 0.101) * t
                z = [h0, h0 + 0.109, h0 + 0.322, h1 - 0.326, h1 - 0.102, h1][k]
                row.append((x * (1 - 0.078 * d), -4.502 - y + 0.006 * d, z))
            rows.append(row)
        return rows

    inside = make(1)
    outside = make(0)
    loft(s, "b6-shadow", inside[::-1], closed=False)
    for i in range(len(section) - 1):
        key = "b6-fold" if 4 <= i <= 8 else "b6-web"
        loft(s, key, [row[i : i + 2] for row in outside], closed=False, smooth=False)
    for i in (0, -1):
        loft(s, "test-alloy", [inside[i], outside[i]][:: 1 + 2 * i], closed=False)
        loft(
            s,
            "test-alloy",
            [[row[i] for row in rows] for rows in (inside, outside)][:: 1 + 2 * i],
            closed=False,
        )
    n = round((tip - base) / 0.096)
    for d in (-1, 1):
        for i in range(n):
            bolt(s, "b6-tack", 0, 4.493, base + (i + 0.5) * (tip - base) / n, 0.013, 0.019, d * 0.093, 7)
        for z in (base + 0.048, tip - 0.046):
            plate(s, "tt14-witness", 0, 4.509, z, 0.029, 0.058, 0.021, 0.004, d * 0.104)
    if not upper:
        # Splice near the middle of the long lower member.
        for z in (2.572, 2.877):
            plate(s, "test-weld", 0, 4.625, z, 0.093, 0.048, 0.018, 0.004)
            bolt(s, "test-grey", 0, 4.63, z, 0.017, 0.019, n=8)
        for d in (-1, 1):
            plate(s, "b6-lug", 0, 4.513, 2.719, 0.034, 0.453, 0.024, 0.004, d * 0.099)
            for j in range(5):
                bolt(s, "tt14-inner", 0, 4.52, 2.581 + j * 0.069, 0.013, 0.018, d * 0.099, 7)
    return s


def b61_ribs(parent, upper):
    n = 90 if upper else 102
    name = "b61-upper-rib" if upper else "b61-bottom-rib"
    group = node(name + "s", parent)
    pieces = {}
    for j in range(n):
        # A close pair of holes on either side of the barrel. Stop the
        # five nearest stringers below the rounded surround of each one.
        if upper:
            delta = min(min(abs(j - k), n - abs(j - k)) for k in (0, 30, 45, 75))
            high = [11.008, 11.025, 11.226][delta] if delta < 3 else 12.692
        else:
            high = 5.149
        label = name + "-" + str(j + 1)
        a = tau * j / n
        if high in pieces:
            linked(pieces[high], group, label).rotation_euler.z = a
        else:
            s = b61_channel(8.586 if upper else 0.028, high, upper)
            pieces[high] = finish(s, label, group, az=a)


def b61_liner(s, angle, z, r, upper):
    # The flanged aperture sits against a curved cylinder. Following that
    # radius keeps its ends seated even in the two oblique assembly views.
    def circle_row(size, depth):
        return [
            radial(angle + size * cos(t) / 4.5, 4.5 + depth, z + size * sin(t))
            for t in circle(0, tau, 96)[:-1]
        ]

    depth = 0.084 if upper else 0.063
    scale = 1 if upper else 0.86
    for key, profile in (
        ("b6-tack", [(0.186, -0.007), (0.178, 0.006), (0.147, 0.011)]),
        ("test-alloy", [(0.147, 0.011), (0.141, 0.022), (0.112, 0.026), (0.102, 0.043)]),
        ("b6-web", [(0.102, 0.043), (0.094, depth), (0.064, depth + 0.011), (0.031, depth + 0.011)]),
        ("test-grey", [(0.031, depth + 0.011), (0.012, depth + 0.008), (0.003, depth), (0.001, -0.058)]),
        ("tt14-inner", [(0.001, -0.058), (0.032, -0.067), (0.1, -0.051), (0.122, -0.02)]),
    ):
        loft(s, key, [circle_row(r + size * scale, d) for size, d in profile])
    for j in range(36 if upper else 24):
        t = tau * (j + 0.5) / (36 if upper else 24)
        a = angle + (r + 0.067 * scale) * cos(t) / 4.5
        h = z + (r + 0.067 * scale) * sin(t)
        bolt(s, "test-weld", a, 4.5 + depth, h, 0.021, 0.023, n=10)
        bolt(s, "steel", a, 4.518 + depth, h, 0.014, 0.014, n=6)
    if upper:
        for side in (-1, 1):
            # Narrow bridge plates above and below the bore.
            for i in range(-3, 4):
                a = 0.031 * i
                h = z + side * (0.692 - 0.022 * abs(i))
                plate(s, "b6-web", a, 4.515, h, 0.137, 0.117, 0.037, 0.006)
                bolt(s, "tt14-inner", a, 4.529, h, 0.014, 0.016, n=8)
        for d in (-1, 1):
            plate(s, "b6-lug", 0, 4.553, z + 0.601, 0.077, 0.098, 0.118, 0.009, d * 0.102)
            bolt(s, "engine-alloy", 0, 4.606, z + 0.601, 0.021, 0.026, d * 0.101, 6)
    else:
        for i in range(34):
            t = tau * i / 34
            a = angle + 0.183 * cos(t)
            h = z + 0.687 * sin(t)
            plate(s, "b6-tack", a, 4.508, h, 0.16, 0.027, 0.017, 0.005)
            for d in (-1, 1):
                bolt(s, "tt14-witness", a, 4.512, h, 0.011, 0.017, d * 0.062, n=8)
        for j in range(12):
            a = angle + 0.124 * cos(tau * j / 12)
            bolt(s, "test-weld", a, 4.495, z + 0.559 * sin(tau * j / 12), 0.021, 0.03, n=8)
