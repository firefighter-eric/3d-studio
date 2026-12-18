"""SN1 on the transporter, 25 February 2020. Angles measured from the umbilical side."""

finishes.update(
    {
        "sn1-wrapping": ("a8a4ac", 0.32, 0.53),
        "sn1-tape": ("dedce2", 0.09, 0.491),
        "sn1-strap": ("ae5863", 0.16, 0.56),
        "sn1-boot": ("2c2930", 0.15, 0.573),
        "sn1-stock": ("c9c8c4", 0.814, 0.281),
        "sn1-lap": ("aba69f", 0.761, 0.337),
    }
)


def sn1_dome(body):
    # Crown in the transfer movie, with staggered rows of triangular welds and a flat lifting boss.
    s = skin()
    z = 25.55
    rings = [
        (4.501, 0),
        (4.417, 0.038),
        (4.198, 0.181),
        (3.121, 0.938),
        (2.88, 1.095),
        (2.178, 1.601),
        (1.69, 1.842),
        (1.213, 1.992),
        (0.874, 2.056),
        (0.451, 2.082),
    ]
    for j in range(16):
        a = tau * j / 16
        for m, subset in enumerate([rings[:5], rings[4:]]):
            b = a + m * pi / 16
            turn(
                s,
                "sn1-stock" if (j + m) % 3 else "brushed-steel",
                [(r, z + h) for r, h in subset],
                12,
                arc=(b, b + pi / 8),
            )
            tube(s, "weld", [radial(b, r + 0.006, z + h + 0.003) for r, h in subset], 0.013)
            if not m:
                for d in (-1, 1):
                    tube(
                        s,
                        "sn1-lap",
                        [
                            radial(a + pi / 16, 4.067, z + 0.277),
                            radial(a + pi / 16 + 0.064 * d, 3.75, z + 0.503),
                            radial(a + pi / 16 + 0.119 * d, 3.457, z + 0.709),
                        ],
                        0.012,
                        7,
                    )
        if j % 2:
            bolt(s, "weld", a, 4.469, 25.404, 0.081, 0.058, n=24)
            bolt(s, "titanium", a, 4.51, 25.404, 0.044, 0.044)
    for r, h in (rings[1], rings[4], rings[7]):
        ring(s, "weld", r, z + h, 0.015, 168)
    drum(s, "titanium", 0.548, 27.559, 27.671, 96, bevel=0.016)
    drum(s, "steel", 0.434, 27.66, 27.71, 80, bevel=0.013)
    for j in range(18):
        drum(s, "bell-alloy", 0.021, 27.657, 27.692, 6, radial(tau * j / 18, 0.481, 0))
    for j in range(3):
        plate(s, "weld", j * tau / 3, 0.256, 27.712, 0.162, 0.036, 0.137, 0.008)
    finish(s, "high-forward-dome", body)


def sn1_shell(body):
    s = skin()
    shell_sections(s, 0, 3.65, 2, dent=0.005)
    shell_sections(s, 5.475, 25.55, 11, dent=0.009, polish=True)
    for h in (3.65, 5.475, 9.125, 16.425, 23.725):
        ring(s, "sn1-lap", 4.5, h, 0.016, 160)
        band(s, "brushed-steel", 4.516, h + 0.079, 0.054, 154)
    for i in range(14):
        t = -0.202 - 0.424 * (i % 2) - 0.172 * (i % 3)
        for a in [t, t + pi]:
            band(s, "weld", 4.515, i * 1.825 + 0.912, 1.801, 3, (a - 0.002, a + 0.002))
    finish(s, "sn1-barrel", body, courses=14)
    s = skin()
    # Four unequal openings below the fixtures. Build the whole course around their reveals.
    cuts = [(-0.62, 0.229, 0.359), (-0.058, 0.255, 0.383), (0.13, 0.265, 0.217), (0.385, 0.28, 0.228)]
    for j, (a, w, h) in enumerate(cuts):
        b = cuts[(j + 1) % 4][0] + (tau if j == 3 else 0)
        barrel_window(s, a, 4.169, 0.692, 0.89, w, h, 0.023, key="sn1-stock", lip=0.009)
        start = a + 0.346 / 4.5
        end = b - 0.346 / 4.5
        turn(s, "sn1-stock", [(4.5, 3.724), (4.5, 4.614)], max(3, int(28 * (end - start))), arc=(start, end))
        turn(
            s,
            "brushed-steel",
            [(4.457, 4.614), (4.457, 3.724)],
            max(3, int(28 * (end - start))),
            arc=(start, end),
        )
        for sign in (-1, 1):
            for k in (-1, 0, 1):
                bolt(s, "bell-alloy", a, 4.487, 4.169 + h * 0.406 * k, 0.016, 0.029, sign * (w / 2 + 0.049))
    for lo, hi in ((3.65, 3.724), (4.614, 5.475)):
        turn(s, "sn1-stock", [(4.5, lo), (4.5, hi)], 180)
        turn(s, "brushed-steel", [(4.457, hi), (4.457, lo)], 180)
    finish(s, "skirt-access", body, apertures=4)


def sn1_vessels(body):
    rack = node("sn1-bottles", body)
    for i, (a, r, bottom, top) in enumerate(
        ((-0.224, 0.311, 4.02, 7.447), (0.61, 0.231, 4.079, 5.575), (0.757, 0.229, 4.101, 5.563))
    ):
        s = skin()
        radius = 4.5 + r + 0.101
        pos = radial(a, radius, 0)
        h = top - bottom
        step = r * 0.68
        curve = [(r * cos(t), bottom + step * (1 + sin(t))) for t in circle(-pi / 2, 0, 15)]
        curve.extend([(r * cos(t), top - step * (1 - sin(t))) for t in circle(0, pi / 2, 15)])
        turn(s, "sn1-boot" if not i else "sn1-wrapping", curve, 56, pos)
        z1 = top - (0.968 if not i else 0.147)
        if not i:
            turn(s, "sn1-wrapping", [(r + 0.008, bottom + 0.204), (r + 0.009, z1)], 60, pos)
            turn(s, "sn1-tape", [(r + 0.013, 5.611), (r + 0.014, 5.848)], 56, pos, arc=(a - 0.824, a + 0.662))
            for j in range(4):
                start = a - 1.14 + j * 0.113
                turn(
                    s,
                    "sn1-tape" if j != 1 else "sn1-wrapping",
                    [(r + 0.016, 4.102 + j * 0.143), (r + 0.018, 4.234 + j * 0.143)],
                    36,
                    pos,
                    arc=(start, start + 1.572 + 0.217 * cos(j)),
                )
            for j in range(7):
                ring(s, "sn1-boot", r - 0.001, 6.578 + 0.091 * j, 0.007, 56, 7, pos)
        for z in (bottom + step + 0.064, bottom + h * 0.424, z1):
            drum(s, "sn1-strap" if i else "bell-alloy", r + 0.015, z - 0.023, z + 0.022, 56, pos, 0.004)
            plate(s, "bell-alloy", a, radius + r + 0.019, z, 0.069, 0.035, 0.021, 0.003)
        for d in (-1, 1):
            u = bottom if d < 0 else top
            z = u - d * (step + 0.047)
            for off in (-1, 1):
                x = off * (r + 0.03)
                brace(
                    s,
                    "engine-alloy",
                    radial(a, 4.483, z - d * 0.132, x),
                    radial(a, radius + 0.067, z + d * 0.053, x),
                    0.061,
                    0.051,
                    a,
                    0.005,
                )
                bolt(s, "rim", a, radius + 0.068, z + d * 0.053, 0.033, 0.023, x)
                plate(s, "sn1-stock", a, 4.49, z, 0.079, 0.552, 0.082, 0.007, x)
            plate(s, "titanium", a, 4.572, z, r * 2, 0.223, 0.176, 0.009)
            drum(s, "rim", 0.057, u - 0.085, u + 0.051, 24, pos, 0.011)
            drum(s, "weld", 0.088, u - 0.021, u + 0.023, 8, pos, 0.004)
            pipe(
                s,
                "bell-alloy",
                [
                    radial(a, radius, u),
                    radial(a, radius, u + d * 0.272),
                    radial(a, radius - 0.121, u + d * 0.38, r + 0.169),
                    radial(a, 4.518, u + d * 0.27, r + 0.162),
                    radial(a, 4.462, z, r + 0.162),
                ],
                0.024,
            )
        finish(s, "wrapped-vessel-" + str(i + 1), rack)
    s = skin()
    for dx, z, length in ((0.33, 2.588, 1.58), (-1.745, 8.518, 0.431)):
        a = dx / 3.25
        plate(s, "engine-alloy", a, 4.602, z, 0.409, length, 0.244, 0.051)
        for j in range(8):
            t = z + length * ((j + 0.443) / 8 - 0.5)
            plate(
                s,
                "sn1-tape",
                a,
                4.674 + 0.012 * cos(j),
                t,
                0.45 + 0.031 * sin(j),
                length * 0.149,
                0.289,
                0.04,
                0.023 * sin(j * 1.7),
            )
            if j % 2:
                plate(s, "sn1-boot", a, 4.828, t, 0.038, 0.086, 0.036, 0.003, 0.141 * cos(j))
        for side in (-1, 1):
            plate(s, "weld", a, 4.537, z + side * length * 0.477, 0.556, 0.074, 0.12, 0.013)
    finish(s, "taped-couplings", body)


def sn1_fittings(body):
    s = skin()
    for i, a in enumerate((0.113, 0.384, -0.964, -0.821, -0.688)):
        k = 4.939 if i < 2 else 7.99
        band(s, "sn1-lap", 4.512, k, 0.613, 9, (a - 0.052, a + 0.052))
        for j in (-1, 1):
            dx = j * 0.17
            plate(s, "mill-steel", a, 4.55, k + 0.055, 0.123, 0.502, 0.129, 0.021, dx)
            for z in (-0.156, 0.059, 0.232):
                bolt(s, "engine-alloy", a, 4.594, k + z, 0.052, 0.049, dx, 18)
                bolt(s, "steel", a, 4.633, k + z, 0.029, 0.03, dx)
            brace(
                s,
                "steel",
                radial(a, 4.623, k + 0.162, dx),
                radial(a, 4.853, k - 0.18, dx * 0.211),
                0.08,
                0.091,
                a,
            )
        axle(s, a, 4.819, k - 0.123, 0.344, 0.086)
        pipe(
            s,
            "bell-alloy",
            [
                radial(a, 4.819, k - 0.08),
                radial(a, 4.749, k - 0.328),
                radial(a, 4.531, k - 0.391, 0.142),
                radial(a, 4.541, k - 0.652, 0.128),
            ],
            0.023,
        )
        for j in range(3):
            x = 0.052 * j - 0.041
            pipe(
                s,
                "titanium" if j == 2 else "weld",
                [
                    radial(a, 4.735, k + 0.1, x),
                    radial(a, 4.941, k + 0.121, x - 0.114),
                    radial(a, 4.859, k - 0.19, 0.088 + x),
                    radial(a, 4.513, k - 0.317, x),
                ],
                0.017,
            )
    for j in range(16):
        a = 0.403 + j * pi / 8
        bolt(s, "weld", a, 4.48, 6.395, 0.132, 0.05, n=32)
        bolt(s, "engine-alloy", a, 4.52, 6.395, 0.101, 0.048, n=36)
        bolt(s, "titanium", a, 4.56, 6.395, 0.052, 0.037, n=10)
    finish(s, "sn1-junctions", body)
    s = skin()
    for a in (-1.245, 0.262):
        for z in (4.61, 24.68):
            plate(s, "sn1-stock", a, 4.529, z, 0.287, 0.212, 0.162, 0.018)
            for d in (-1, 1):
                bolt(s, "bell-alloy", a, 4.603, z, 0.037, 0.029, 0.072 * d, n=12)
        for d in (-1, 1):
            plate(s, "sn1-stock", a, 4.491, 14.64, 0.082, 20.078, 0.082, 0.011, 0.076 * d)
            rod(
                s,
                "titanium",
                radial(a, 4.563, 4.61, 0.063 * d),
                radial(a, 4.563, 24.68, 0.063 * d),
                0.027,
                12,
            )
        for j in range(15):
            z = 4.841 + j * 1.39
            plate(s, "engine-alloy", a, 4.574, z, 0.277, 0.049, 0.117, 0.011)
            for d in (-1, 1):
                bolt(s, "rim", a, 4.611, z, 0.029, 0.053, 0.102 * d)
    for j in (-1, 0, 1):
        tube(
            s,
            "titanium" if not j else "brushed-steel",
            [
                radial(a, 4.571 + abs(j) * 0.045, z + j * 0.044)
                for a, z in [
                    (-0.814, 7.689),
                    (-0.658, 7.129),
                    (-0.606, 7.012),
                    (-0.402, 7.303),
                    (-0.316, 7.848),
                    (-0.021, 8.471),
                    (0.067, 8.271),
                    (0.243, 5.527),
                ]
            ],
            0.021,
        )
    for a, z in ((-0.814, 7.689), (-0.606, 7.012), (-0.021, 8.471), (0.243, 5.527)):
        plate(s, "weld", a, 4.551, z, 0.057, 0.187, 0.184, 0.011)
    for a, k, w, h in (
        (-2.142, 8.163, 0.827, 0.93),
        (-0.635, 17.449, 0.566, 0.521),
        (-0.675, 22.971, 0.422, 0.638),
    ):
        plate(s, "weld", a, 4.514, k, w, h, 0.103, 0.013)
        plate(s, "engine-alloy", a, 4.562, k, w * 0.764, h * 0.73, 0.042, 0.012)
        for j in range(9):
            plate(s, "titanium", a, 4.589, k + (j - 4) * h * 0.073, w * 0.722, h * 0.028, 0.023, 0.005)
    finish(s, "sn1-risers", body)


def sn1_skirt(body):
    # The pad obscures the underside. Represent the stiffeners and an empty thrust structure.
    bay = node("prototype-bay", body)
    s = skin()
    turn(s, "heat", [(0, 3.338), (1.267, 3.432), (2.001, 3.534), (3.615, 4.129), (4.474, 4.884)], 168)
    turn(s, "titanium", [(4.451, 4.893), (4.451, 0.043), (4.481, 0.028)], 156, arc=(0.496, tau - 0.76))
    turn(s, "titanium", [(4.451, 3.726), (4.451, 0.044), (4.478, 0.03)], 46, arc=(-0.76, 0.496))
    ring(s, "steel", 4.442, 0.075, 0.049, 160)
    turn(s, "bell-alloy", [(4.301, 0.088), (4.366, 0.011), (4.49, 0), (4.501, 0.046)], 168)
    drum(s, "titanium", 1.21, 3.183, 3.452, 128, bevel=0.031)
    for rad in (0.388, 0.793, 1.107):
        ring(s, "steel", rad, 3.185, 0.044, 96)
    for i in range(3):
        a = i * tau / 3
        at = radial(a, 0.681, 0)
        drum(s, "brushed-steel", 0.346, 3.012, 3.202, 72, at, 0.019)
        drum(s, "engine-alloy", 0.257, 2.987, 3.017, 56, at, 0.013)
        for j in range(14):
            t = tau * j / 14
            drum(s, "steel", 0.021, 2.981, 3.021, 6, (at[0] + 0.299 * cos(t), at[1] + 0.299 * sin(t), 0))
    finish(s, "sn1-thrust-boss", bay)
    s = skin()
    for j in range(5):
        a = (j + 0.5) * tau / 120
        plate(s, "titanium", a, 4.375, 1.924, 0.064, 3.7, 0.207, 0.009)
        plate(s, "bell-alloy", a, 4.258, 1.913, 0.152, 3.663, 0.049, 0.009)
        for k in range(15):
            bolt(s, "steel", a, 4.207, 0.221 + 0.239 * k, 0.029, 0.041, n=8)
    for z in (1.093, 2.866):
        for d in (-1, 1):
            turn(
                s,
                "steel",
                [
                    (4.449, z + d * 0.083 + 0.024),
                    (4.152, z + d * 0.083 + 0.024),
                    (4.152, z + d * 0.083 - 0.025),
                    (4.447, z + d * 0.083 - 0.025),
                ],
                16,
                arc=(0, tau / 24),
            )
        for k in range(10):
            u = tau * k / 240
            v = 0.09 if k % 2 else -0.09
            brace(
                s,
                "weld",
                radial(u, 4.213, z + v),
                radial(u + tau / 240, 4.213, z - v),
                0.044,
                0.044,
                u,
                0.013,
            )
    brace(s, "weld", radial(0, 1.162, 3.213), radial(0, 3.786, 4.167), 0.122, 0.121, 0)
    for k in range(12):
        a = tau * (k + 0.501) / 288
        for z in (0.167, 0.294, 0.427, 0.559, 0.683, 0.814, 1.1, 1.445, 1.71, 2.166, 2.811, 3.527):
            bolt(s, "sn1-lap", a, 4.481, z, 0.013, 0.038, n=5)
        for j in range(5):
            bolt(s, "weld", a, 4.493, 6.149 + 0.118 * j, 0.021, 0.026)
    band(s, "weld", 4.521, 6.62, 0.026, 12, (0, tau / 24))
    rib = finish(s, "sn1-stringers-1", bay)
    for i in range(1, 24):
        linked(rib, bay, "sn1-stringers-" + str(i + 1)).rotation_euler.z = tau * i / 24
    s = skin()
    for j in range(18):
        a = -0.639 + 0.085 * j
        for k in range(17):
            h = 3.747 + 0.102 * k
            if 3.907 < h < 4.423 and min(abs(a - b) for b in (-0.62, -0.058, 0.13, 0.385)) < 0.052:
                continue
            bolt(s, "weld", a, 4.49, h, 0.014, 0.024, n=6)
    for i in range(6):
        a = 0.268 + i * pi / 3
        band(s, "sn1-lap", 4.521, 0.909, 0.035, 16, (a - 0.211, a + 0.211))
        for j in range(-3, 4):
            t = a + 0.067 * j
            plate(s, "sn1-lap", t, 4.511, 0.457, 0.034, 0.906, 0.042, 0.004)
            for v in (0.108, 0.448, 0.833):
                bolt(s, "titanium", t, 4.524, v, 0.026, 0.04)
    finish(s, "sn1-base-patches", body)


def first_tank(root):
    body = node("sn1", root)
    sn1_shell(body)
    sn1_dome(body)
    sn1_skirt(body)
    sn1_vessels(body)
    sn1_fittings(body)
