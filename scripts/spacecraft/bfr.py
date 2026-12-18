"""Nine-metre diameter BFR concepts. Shared outer stage and early Raptor displays."""

finishes.update(
    {
        "bfr-white": ("f3f4f6", 0.129, 0.292),
        "gelcoat": ("e4e7e9", 0.228, 0.316),
        "bfr-belly": ("676d75", 0.323, 0.383),
        "bfr-edge": ("949ca5", 0.412, 0.326),
        "cabin-black": ("0a1117", 0.277, 0.199),
        "cabin-a": ("202930", 0.455, 0.108),
        "cabin-b": ("303e4a", 0.517, 0.116),
        "cabin-c": ("151d2a", 0.411, 0.099),
        "engine-alloy": ("94999e", 0.737, 0.325),
        "heat": ("88847d", 0.647, 0.453),
    }
)


def concept_motors(parent, name, layout, radius, height):
    vacuum = name == "rvac-ship"
    master = raptor(parent, vacuum)
    ratio = radius / (1.18 if vacuum else 0.548)
    master.scale = (ratio, ratio, height / 2.9)
    # The 2017 engine illustration shows polished circumferential stiffeners.
    s = skin()
    r = 1.18 if vacuum else 0.548
    length = 1.85 if vacuum else 1.29
    for t in (0.018, 0.031, 0.043, 0.274, 0.338, 0.49):
        rr = 0.158 + (r - 0.158) * (1 - t) * (0.94 * t + 1)
        ring(s, "brushed-aluminium" if t < 0.2 else "steel", rr, length * (t - 1), 0.006, 72, 6)
    finish(s, "jacket-bands", master.children[0])
    motors(parent, name, layout, master)


def bfr_booster_layout():
    # Visual estimate. Three hexagonal courses without the six outer
    # corner positions give the 31 outlets listed in the presentation.
    layout = []
    for u in range(-3, 4):
        for v in range(-3, 4):
            if u * u + u * v + v * v > 7:
                continue
            x = 1.376 * (u + 0.5 * v)
            y = 1.376 * sqrt(3) * v * 0.5
            layout.append(((x, y, 0.009), (u - v) * pi / 3))
    return layout


def bfr_covers(booster):
    s = skin()
    for z, q in (
        (1.31, 0.954),
        (1.423, 0.993),
        (1.633, 1),
        (2.14, 0.989),
        (3.266, 0.937),
        (5.94, 0.66),
        (7.856, 0.422),
        (9.23, 0.219),
        (10.715, 0.081),
        (11.29, 0.016),
    ):
        # Sample each narrow fillet rather than smoothing across a single long quad.
        a = 0.017 + 0.176 * q**0.48
        row = []
        for t in circle(-1, 1, 32):
            w = max(0, 1 - t * t)
            r = 4.495 + 0.862 * q * (w * w * 0.566 + w**5 * 0.434)
            row.append(radial(a * t, r, z))
        if z == 1.31:
            rows = [[radial(a * t, 4.498, 1.31) for t in circle(-1, 1, 32)]]
        rows.append(row)
    loft(s, "bfr-white", rows, closed=False)
    for d in (-1, 1):
        path = [row[0 if d < 0 else -1] for row in rows[1:]]
        tube(s, "gelcoat", path, 0.017, 7)
    for i in range(6):
        a = (i - 2.5) * 0.041
        r = 4.578 + 0.286 * (1 - ((i - 2.5) / 3) ** 2)
        drum(s, "titanium", 0.042, 1.272, 1.319, 8, radial(a, r, 0))
    unit = finish(s, "aft-chine-1", booster, az=pi / 4)
    for i in range(1, 4):
        linked(unit, booster, "aft-chine-" + str(i + 1)).rotation_euler.z = pi / 4 + i * pi / 2


def bfr_ring(booster, h):
    s = skin()
    turn(
        s,
        "steel",
        [(4.452, h - 3.94), (4.481, h - 3.895), (4.48, h - 0.063), (4.454, h - 0.013), (4.41, h)],
        168,
    )
    turn(s, "engine-alloy", [(4.412, h), (4.31, h), (4.234, h - 0.128), (4.234, h - 3.797)], 168)
    for z in (h - 3.793, h - 0.185):
        ring(s, "brushed-aluminium", 4.476, z, 0.033, 152)
        ring(s, "brushed-aluminium", 4.237, z, 0.046, 152)
    # Recessed fittings break up the reflective band seen in the profile view.
    for i in range(4):
        a = pi / 4 + i * pi / 2
        for r, key, w, dz in (
            (4.486, "titanium", 0.337, 2.981),
            (4.494, "engine-alloy", 0.313, 2.927),
            (4.502, "carbon-satin", 0.276, 2.804),
        ):
            band(s, key, r, h - 1.827, dz, 26, (a - w, a + w))
        for d in (-1, 1):
            plate(s, "engine-alloy", a + d * 0.226, 4.524, h - 1.925, 0.159, 2.614, 0.173, 0.014)
            for j in range(8):
                bolt(s, "brushed-aluminium", a + d * 0.226, 4.609, h - 3.095 + j * 0.338, 0.047, 0.017)
        for j in range(7):
            z = h - 3.082 + j * 0.38
            band(s, "titanium", 4.573, z, 0.054, 24, (a - 0.214, a + 0.214))
            for j in range(6):
                plate(s, "steel", a - 0.191 + j * 0.076, 4.565, z + 0.137, 0.033, 0.3, 0.057, 0.006)
        axle(s, a, 4.51, h - 0.586, 1.936, 0.136, "engine-alloy")
    for j in range(48):
        a = j * tau / 48
        plate(s, "titanium", a, 4.221, h - 1.91, 0.051, 3.69, 0.103, 0.015)
        drum(s, "steel", 0.036, h - 0.049, h - 0.006, 8, radial(a, 4.348, 0))
        for z in (h - 3.668, h - 0.104):
            bolt(s, "engine-alloy", a, 4.474, z, 0.027, 0.014)
    turn(
        s,
        "titanium",
        [
            (4.292, h - 3.714),
            (3.972, h - 3.655),
            (3.524, h - 3.343),
            (2.417, h - 2.794),
            (1.482, h - 2.495),
            (0.525, h - 2.403),
            (0, h - 2.386),
        ],
        136,
    )
    ring(s, "brushed-aluminium", 3.915, h - 3.571, 0.039)
    drum(s, "engine-alloy", 0.679, h - 2.41, h - 2.227, 46, bevel=0.041)
    finish(s, "bfr-interstage", booster)


def big_booster(root, h):
    booster = node("booster", root)
    s = skin()
    turn(
        s,
        "bfr-white",
        [(4.454, 1.286), (4.492, 1.339), (4.5, 1.489), (4.5, h - 3.956), (4.485, h - 3.908)],
        176,
    )
    turn(s, "bfr-edge", [(4.321, 3.956), (4.338, 1.415), (4.372, 1.277), (4.427, 1.247), (4.473, 1.31)], 176)
    for j in range(1, 7):
        band(s, "gelcoat", 4.503, 1.422 + (h - 5.36) * j / 7, 0.016, 176)
    for i in range(6):
        a = i * pi / 3
        for z in (8.016, 31.177, h - 7.361):
            plate(s, "gelcoat", a, 4.499, z, 0.507, 0.531, 0.049, 0.023)
            plate(s, "bfr-white", a, 4.524, z, 0.447, 0.466, 0.026, 0.012)
            for x in (-0.173, 0.173):
                bolt(s, "bfr-edge", a, 4.534, z, 0.019, 0.012, x)
    # Engine cluster above the straight open skirt.
    drum(s, "titanium", 4.351, 3.649, 3.798, 168)
    for j in range(72):
        a = j * tau / 72
        plate(s, "engine-alloy", a, 4.307, 2.52, 0.035, 2.236, 0.071, 0.009)
        drum(s, "steel", 0.033, 1.217, 1.261, 8, radial(a, 4.405, 0))
    ring(s, "steel", 4.335, 1.736, 0.043, 128)
    finish(s, "bfr-booster-shell", booster)
    bfr_covers(booster)
    bfr_ring(booster, h)
    concept_motors(booster, "raptor-booster", bfr_booster_layout(), 0.603, 3.837)
    return booster


def bfr_curve(z, height):
    if height == 48:
        t = max(0, min(1, (z - 29.73) / 18.27))
        return 4.5 * max(0, 1 - t * t) ** 0.752, 2.519 * t**2.166
    t = max(0, min(1, (z - height + 16.38) / 16.38))
    return 4.5 * max(0, 1 - t * t) ** 0.719, 0.657 * t**2.132


def cabin_point(a, z, depth, height):
    r, shift = bfr_curve(z, height)
    return ((r + depth) * sin(a), shift - (r + depth) * cos(a), z)


def glass_decks(parent, height, belts):
    s = skin()
    count = 0
    for z, h, spread, cols, tiers in belts:
        wide = tiers > 1
        z0 = z - h / 2
        # Curved frames are built in shell coordinates. This prevents the
        # aft edge of the glazing cutting into the steeply tapering nose.
        for w, p, key in ((0.018, 0.01, "gelcoat"), (0.011, 0.022, "bfr-edge"), (0, 0.029, "cabin-black")):
            rows = []
            for a in circle(-spread - w, spread + w, cols * 4):
                rows.append([cabin_point(a, b, p, height) for b in circle(z + h / 2 + w, z0 - w, 8)])
            loft(s, key, rows, closed=False)
        for i in range(cols):
            left = -spread + 2 * spread * i / cols
            right = left + 2 * spread / cols
            pad = 0.0038 if wide else 0.006
            for j in range(tiers):
                lo = z0 + j * h / tiers + 0.018
                hi = z0 + (j + 1) * h / tiers - 0.018
                rows = []
                for v in circle(0, 1, 6):
                    inset = pad + (0.0023 if wide else 0.0075) * (2 * v - 1) ** 8
                    rows.append(
                        [
                            cabin_point(a, lo + (hi - lo) * v, 0.052 + 0.014 * sin(pi * v), height)
                            for a in circle(left + inset, right - inset, 6)
                        ]
                    )
                key = ("cabin-b", "cabin-c", "cabin-a")[(2 * i + j * 3 + i // 5) % 3]
                loft(s, key, rows, closed=False)
                count += 1
            if i > 0:
                path = [cabin_point(left, b, 0.062, height) for b in circle(z0, z0 + h, 8)]
                tube(s, "brushed-aluminium" if wide else "seam", path, 0.013 if wide else 0.024, 7)
        for j in range(tiers + 1):
            path = [
                cabin_point(a, z0 + h * j / tiers, 0.058, height) for a in circle(-spread, spread, cols * 4)
            ]
            tube(s, "brushed-aluminium" if wide else "titanium", path, 0.014, 7)
    finish(s, "cabin-glazing", parent, rows=len(belts), panes=count)
