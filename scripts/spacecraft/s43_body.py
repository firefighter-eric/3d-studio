"""S43 lee-side access, deployment slot and steel shell. Dimensions are estimates."""


def ship43_slot(parent):
    bay = node("s43-payload-port", parent, (0, 0, 34.16), az=pi)

    # Top and bottom rolled segments physically end at the port. Both sides
    # of the cut are closed with a curved stadium-shaped return.
    def loop(r, b, square=False):
        edge = []
        for d in (1, -1):
            for u in circle(-3.673, 3.673, 78)[:-1]:
                edge.append(radial(d * u / 4.5, r, -d * b))
            for a in circle(-pi / 2, pi / 2, 32)[:-1]:
                v, y = cos(a), sin(a)
                unit = max(abs(v), abs(y)) if square else 1
                x = 3.673 + v * (1.111 if square else b) / unit
                edge.append(radial(d * x / 4.5, r, d * b * y / unit))
        return edge

    s = skin()
    for r, sign, k in ((4.502, 1, "steel-C"), (4.461, -1, "engine-alloy")):
        turn(s, k, [(r, -0.773), (r, 0.773)][::sign], 142, arc=(4.784 / 4.5, tau - 4.784 / 4.5))
        loft(s, k, [loop(r, 0.773, True), loop(r, 0.657), loop(r, 0.469)][::sign])
    loft(
        s,
        "f16-dressed-steel",
        [loop(r, t) for r, t in ((4.5, 0.665), (4.541, 0.641), (4.556, 0.538), (4.56, 0.482), (4.551, 0.47))],
    )
    loft(
        s,
        "s43-seam",
        [loop(r, t) for r, t in ((4.552, 0.476), (4.545, 0.449), (4.397, 0.444), (4.362, 0.464))],
    )
    loft(s, "s43-seal", [loop(4.364, 0.457), loop(4.361, 0.49), loop(4.462, 0.522)])
    for d in (-1, 1):
        for i in range(22):
            t = (i + 0.5) * pi / 22 - pi / 2
            bolt(s, "weld", d * (3.673 + 0.579 * cos(t)) / 4.5, 4.546, d * 0.579 * sin(t), 0.021, 0.018, n=8)
    finish(s, "s43-cargo-sill", bay)
    s = skin()
    for d in (-1, 1):
        for i in range(10):
            a = (i + 0.5) * 0.0102
            for h in (0.531, 0.609):
                bolt(s, "f16-tack", a, 4.548, d * h, 0.012, 0.018, n=6)
    row = finish(s, "s43-stitches-01", bay, az=-0.816)
    for i in range(1, 16):
        linked(row, bay, f"s43-stitches-{i + 1:02d}").rotation_euler.z = (i - 8) * 0.102
    s = skin()
    for d in (-1, 1):
        rows = []
        for a in circle(-pi / 2, pi / 2, 22):
            half = (3.673 + 0.425 * cos(a)) / 4.5
            rows.append([radial(p, 4.414 + 0.022 * d, 0.425 * sin(a)) for p in circle(-half, half, 94)])
        loft(s, "steel-B" if d > 0 else "f16-blue-steel", rows[::d], closed=False)
    loft(s, "s43-black", [loop(4.438, 0.43), loop(4.391, 0.43)])
    for a in (-0.626, -0.391, -0.156, 0.156, 0.391, 0.626):
        plate(s, "f16-dressed-steel", a, 4.435, 0.002, 0.384, 0.621, 0.03, 0.014)
        for z in (-0.244, 0.244):
            bolt(s, "f16-graphite", a, 4.451, z, 0.042, 0.023, n=10)
    # In the port frame -Y is outward, so the stored Y-up transform moves
    # the cover inward and then up behind the upper course for orbital inspection.
    finish(s, "s43-shutter", bay, articulation="door", stowedOffset=[0, 1.174, -0.316])
    s = skin()
    for d in (-1, 1):
        x = d * 2.512
        for z in (-0.54, -0.659):
            box(s, "titanium", (x, -0.706, z), (0.352, 5.364, 0.086), bevel=0.011)
        for t in (-1, 1):
            box(s, "engine-alloy", (x + t * 0.188, -0.741, -0.434), (0.036, 5.42, 0.284), bevel=0.012)
        box(s, "s43-seam", (d * 3.389, 0.096, 0.756), (0.294, 2.326, 3.303), bevel=0.025)
    for i in range(10):
        x = (i - 4.5) * 0.665
        h = -0.983
        box(s, "engine-alloy", (x, 0.323, h), (0.552, 3.42, 0.042), bevel=0.012)
    finish(s, "s43-internal-rails", bay)
    s = skin()
    for r, l, k in (
        (0.072, 0.182, "titanium"),
        (0.083, 0.155, "s43-seam"),
        (0.086, 0.102, "f16-dressed-steel"),
    ):
        rod(s, k, (-l, 0, 0), (l, 0, 0), r, 20)
    for d in (-1, 1):
        rod(s, "f16-graphite", (d * 0.158, 0, 0), (d * 0.169, 0, 0), 0.085, 24)
    rollers = node("s43-rollers", bay)
    sample = finish(s, "s43-roller-01", rollers)
    for i in range(48):
        roller = sample if not i else linked(sample, rollers, f"s43-roller-{i + 1:02d}")
        roller.location = (2.512 * (1 if i < 24 else -1), -3.26 + (i % 24) * 0.222, -0.437)


def ship43_shell(ship):
    s = skin()
    drum(s, "engine-alloy", 4.458, 3.48, 3.544, 146, bevel=0.021)
    turn(s, "steel-C", [(4.38, 0.061), (4.414, 0.005), (4.482, 0.009), (4.511, 0.063), (4.497, 0.245)], 184)
    turn(s, "s43-smoked", [(4.411, 3.482), (4.428, 0.169), (4.421, 0.025)], 135)
    rolled_bands(s, 0.232, 33.387, 18)
    rolled_bands(s, 34.933, 38.401, 2)
    turn(s, "f16-blue-steel", [(4.44, 38.44), (4.459, 34.927)], 116)
    turn(s, "f16-blue-steel", [(4.459, 33.395), (4.44, 29.32)], 116)
    for h in (33.387, 34.933, 38.397):
        ring(s, "weld", 4.502, h, 0.013, 132, 6)
    for i in range(7):
        a = 38.394 + i * 1.83
        t = a + 1.83
        turn(
            s,
            ("steel-B", "steel-A", "steel-C")[i % 3],
            [(ship_radius(h, 52.1) + 0.003 * sin((h - a) * pi / 1.83), h) for h in circle(a, t, 9)],
            128,
        )
        turn(s, "weld", [(ship_radius(h, 52.1) + 0.009, h) for h in (a, a + 0.019)], 126)
        for j in range(6):
            az = pi + (j - 2.5) * 0.4
            tube(s, "weld", [radial(az, ship_radius(h, 52.1), h) for h in circle(a, t, 7)], 0.011, 6)
    finish(s, "s43-shell", ship)
    ship43_slot(ship)
    frost = node("s43-launch-frost", ship, hideOnInspection=True, hideWhenStowed=True)
    flight16_frost(
        frost, "s43-oxygen-frost", 3.74, 18.135, 2.504, (1.53, tau - 1.53), radius=4.536, width=0.193
    )
    flight16_frost(frost, "s43-methane-frost", 18.444, 31.206, 1.51, (1.958, tau - 1.958), radius=4.535)
