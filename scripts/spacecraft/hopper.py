"""Starhopper, as flown in August 2019. Silver bottles and a short flight dome."""

finishes.update(
    {
        "hopper-steel": ("c4c6c5", 0.87, 0.219),
        "bare-steel": ("c0bfbb", 0.89, 0.255),
        "silver-weld": ("aba597", 0.81, 0.319),
        "film-steel": ("b7b3aa", 0.86, 0.293),
        "rolled-steel": ("cfd1d0", 0.86, 0.261),
        "soot": ("473e38", 0.51, 0.52),
    }
)


def jacket(parent):
    # Bending of the thin jacket at the joins breaks up reflected straight lines.
    # Shared edge positions avoid both pinholes and an exaggerated seam border.
    s, w = skin(), skin()
    bands = (4.32, 5.915, 9.008, 12.086, 15.03)
    for i in range(4):
        low, high = bands[i], bands[i + 1]
        for k in range(15):
            phase = k * 1.73 + i * 2.77
            start = (k + 0.272) * tau / 15

            def point(u, v):
                a = start + u * tau / 15
                z = low + (high - low) * v
                edge = sin(pi * u) * sin(pi * v)
                curve = 3.4 * sin(4 * u + phase - 5 * v) + 1.8 * cos(9 * v + 2 * phase)
                roll = sin(6 * u + 8 * v + curve) * cos(2 * v + phase)
                crease = 0.039 / (1 + 4 * (6 * u - 4 * v + 1.47 * sin(phase + 9 * v) - 1.4) ** 2)
                dent = 0.012 * roll + crease - 0.014 * sin(7 * u - 4 * v + phase)
                dent += 0.006 * cos(13 * u + phase - 9 * v + 1.44 * curve) * sin(16 * v + phase)
                wave = 0.004 * sin(13 * a + z) * cos(1.3 * z + 0.3) + 0.002 * cos(31 * a - z)
                # Limit actual stretch into the neighbouring service fittings.
                displacement = wave + edge * dent
                return radial(a, 4.5 + displacement / sqrt(1 + (displacement / 0.031) ** 2), z)

            sheet = ("hopper-steel", "bare-steel", "rolled-steel", "hopper-steel", "bare-steel")[
                (k * 3 + i * 4) % 5
            ]
            loft(s, sheet, [[point(u, v) for u in circle(0, 1, 24)] for v in circle(0, 1, 26)], closed=False)
            tube(w, "silver-weld", [point(0, v) for v in circle(0, 1, 24)], 0.009, 6)
            for h in range(2 if i == 0 else 1):
                v = 1 - h
                tube(w, "silver-weld", [point(u, v) for u in circle(0, 1, 20)], 0.012, 6)
            for j in range(11):
                z = low + (0.039 + j * 0.091) * (high - low)
                bolt(w, "rim", start + 0.006, 4.487, z, 0.013, 0.036, n=8)
    finish(s, "rolled-sheet-jacket", parent)
    band(w, "film-steel", 4.508, 4.36, 0.073, 192)
    ring(w, "silver-weld", 4.489, 4.324, 0.028, 192)
    finish(w, "overlap-and-stitch-lines", parent)


def crown(parent):
    s, c = skin(), skin()
    turn(s, "titanium", [(4.487, 14.974), (4.501, 15.03), (4.46, 15.157), (4.212, 15.731)], 192)
    for z, r in ((15.032, 4.49), (15.683, 4.234)):
        ring(s, "silver-weld", r, z, 0.024, 192)

    def cap(t):
        return (4.216 * (1 - t), 15.718 + 2.206 * (1 - (1 - t) ** 2))

    for i in range(36):
        a = tau * i / 36
        turn(
            s,
            ("rolled-steel", "bare-steel", "hopper-steel")[i % 3],
            [cap(t) for t in circle(0, 1, 30)],
            8,
            arc=(a, a + tau / 36),
        )
        tube(s, "silver-weld", [radial(a, *cap(t)) for t in circle(0, 0.923, 25)], 0.011, 6)
        for t in (0.052, 0.32, 0.452, 0.719):
            r, z = cap(t)
            drum(s, "rim", 0.024, z - 0.024, z + 0.027, 10, radial(a, r, 0))
    drum(s, "film-steel", 0.779, 17.834, 17.942, 96, bevel=0.012)
    for j in range(22):
        drum(s, "rim", 0.026, 17.934, 17.974, 8, radial(j * tau / 22, 0.697, 0))
    for x, y in ((0.64, 0.231), (-0.692, -0.146)):
        drum(s, "steel", 0.129, 17.922, 18.013, 36, (x, y, 0), 0.015)
        drum(s, "engine-alloy", 0.072, 18.003, 18.246, 32, (x, y, 0))
        drum(s, "ivory", 0.086, 18.233, 18.30, 32, (x, y, 0), 0.013)
    finish(s, "fluted-dome", parent)
    # The paired tanks are tilted to follow the cap. Route their lines to the centre flange.
    for k, a in enumerate((-0.63, 0.894, 2.53, 3.92)):
        for d in (-1, 1) if k in (0, 2) else (0,):
            x = 0.405 * d
            p = Vector(radial(a, 3.89, 16.63, x))
            q = Vector(radial(a, 2.68, 17.599, x))
            v = q - p
            n = v.normalized()
            u = Vector((cos(a), sin(a), 0))
            w = n.cross(u)
            rings = []
            for t in circle(-pi / 2, pi / 2, 26):
                f = (0.834 if t >= 0 else 0.166) + 0.167 * sin(t)
                rings.append(
                    [
                        tuple(p + v * f + (u * cos(phi) + w * sin(phi)) * (0.324 * cos(t)))
                        for phi in circle(0, tau, 36)[:-1]
                    ]
                )
            loft(c, "brushed-aluminium", rings)
            for t in (0.224, 0.782):
                rod(c, "steel", p + v * (t - 0.021), p + v * (t + 0.021), 0.337, 36)
                rod(c, "engine-alloy", p + v * t, p + v * t - Vector((0, 0, 0.65)), 0.156, 24)
            for t in (0.18, 0.852):
                rod(c, "rim", p + v * t, p + v * (t + 0.018), 0.327, 36)
            rod(c, "titanium", q - n * 0.087, q + n * 0.073, 0.088, 24)
            pipe(
                c,
                "engine-alloy",
                [
                    q,
                    radial(a, 2.499, 17.691, x),
                    radial(a, 1.943, 17.574, x),
                    radial(a, 1.02, 17.881, x),
                    radial(a, 0.529, 18, x * 0.417),
                ],
                0.028,
                9,
            )
    finish(c, "crown-bottles", parent)


def hopper_leg(parent, i):
    s = skin()

    # The cut through each sloping tube is level at the ground.
    def radius(z):
        return 8.876 - 0.339 * z

    def section(z, scale=1):
        return [
            radial(0, radius(z) - 0.527 * scale * cos(t), z, 0.501 * scale * sin(t))
            for t in circle(0, tau, 72)[:-1][::-1]
        ]

    loft(s, "rolled-steel", [section(t) for t in circle(0.009, 15.274, 35)], caps=True)
    for z in (0, 1.97, 4.319, 7.61, 10.92, 14.23):
        loft(
            s,
            "silver-weld",
            [
                section(z, 1.003),
                section(z + 0.012, 1.028),
                section(z + 0.038, 1.028),
                section(z + 0.052, 1.003),
            ],
        )

    # Wrap the tapered side fairing from spar to spar. Internal ribs show on its inner face.
    def rib(t):
        z = 2.24 + 12.019 * t
        return (radius(z), z), (4.329, 4.36 + 9.899 * t)

    for d in (-1, 1):
        spar = radial(0, 8.033, 1.945, d * 0.169)
        boss = radial(0, 3.163, 4.813, d * 2.972)
        rod(s, "steel", spar, boss, 0.148, 32)
        sleeved(s, spar, boss, 0.148, [("silver-weld", 0.053, 0.127, 1.156), ("rim", 0.848, 0.958, 1.112)])
        edge = [radial(0, r, z, d * w) for t in circle(0, 1, 36) for (r, z), w in zip(rib(t), (0.331, 0.185))]
        for i1 in range(0, len(edge) - 2, 2):
            n = i1
            row = [edge[n], edge[n + 1]]
            if d < 0:
                row.reverse()
            nxt = [edge[n + 2], edge[n + 3]]
            if d < 0:
                nxt.reverse()
            loft(s, "film-steel" if i1 % 18 == 0 else "bare-steel", [row, nxt], closed=False)
        for t in circle(0.005, 0.944, 9):
            (r, z), (r1, z1) = rib(t)
            brace(s, "steel", radial(0, r, z, d * 0.341), radial(0, r1, z1, d * 0.193), 0.085, 0.092)
        rod(s, "steel", radial(0, 8.061, 1.831, d * 0.234), radial(0, 4.28, 4.54, d * 0.151), 0.093, 20)
    loft(
        s,
        "steel",
        [[radial(0, r, z, d * w) for d in (-1, 1)] for (r, z), w in zip(rib(0), (0.331, 0.185))],
        closed=False,
    )
    # Small service fitting near the lower tube joint.
    bolt(s, "engine-alloy", 0, radius(3.415) + 0.474, 3.415, 0.093, 0.146, n=36)
    bolt(s, "titanium", 0, radius(3.415) + 0.58, 3.415, 0.099, 0.072, n=12)
    bolt(s, "shadow", 0, radius(3.415) + 0.642, 3.415, 0.049, 0.017, n=24)
    finish(s, "tripod-" + str(i + 1), parent, origin, pi / 3 + i * tau / 3, articulation="fixed-leg")


def fittings(parent):
    s = skin()
    # Round access cover and the two hoops next to the vertical service line.
    for a, z, scale in ((-0.057, 11.376, 1), (2.547, 11.37, 0.833)):
        for key, dep, r, h in (
            ("silver-weld", 4.412, 0.759, 0.108),
            ("film-steel", 4.519, 0.681, 0.089),
            ("titanium", 4.604, 0.62, 0.051),
            ("bare-steel", 4.65, 0.559, 0.012),
        ):
            bolt(s, key, a, dep, z, r * scale, h, n=80)
        for j in range(26):
            dx = cos(j * tau / 26) * 0.648 * scale
            y = z + sin(j * tau / 26) * 0.648 * scale
            bolt(s, "rim", a, 4.599, y, 0.033, 0.041, dx, 8)
        for d in (-1, 1):
            plate(s, "steel", a, 4.549, z, 0.271, 0.186, 0.119, 0.032, d * 0.755)
    a = 0.37
    for j in range(2):
        x = -0.064 + j * 0.128
        pipe(
            s,
            "titanium" if j else "brushed-aluminium",
            [
                radial(a, 4.372, 4.249, x),
                radial(a, 4.61, 4.34, x),
                radial(a, 4.597, 14.289, x),
                radial(a, 4.423, 15.42, x),
            ],
            0.047,
            18,
        )
    for i in range(16):
        plate(s, "silver-weld", a, 4.553, 4.61 + i * 0.676, 0.351, 0.074, 0.218, 0.016)
    for j in range(3):
        z = 10.193 + 1.188 * j
        plate(s, "steel", a + 0.239, 4.53, z + 0.171, 0.239, 0.452, 0.213, 0.035)
        pipe(
            s,
            "rim",
            [
                radial(a, 4.569, z + 0.163, -0.058),
                radial(a, 4.787, z),
                radial(a, 4.76, z, 0.86),
                radial(a, 4.394, z + 0.009, 1.09),
            ],
            0.049,
            14,
        )
    for z, dx in ((12.432, 0.282), (11.089, 1.237), (14.257, 1.237)):
        bolt(s, "engine-alloy", a + dx / 4.5, 4.412, z, 0.162, 0.235, n=36)
        bolt(s, "seal", a + dx / 4.5, 4.644, z, 0.109, 0.026, n=36)
    finish(s, "access-cover-and-riser", parent)


def hopper_skirt(parent, flight=True):
    if flight:
        motors(parent, "raptor-hopper", [((0, 0, 3.749), 0)], raptor(parent))
    s = skin()
    turn(
        s,
        "soot",
        [(0, 6.509), (1.153, 6.527), (3.773, 7.361), (4.422, 7.36), (4.422, 4.32), (4.493, 4.32)],
        144,
    )
    for r, z in ((4.321, 4.369), (4.349, 5.399), (4.349, 6.311), (1.166, 6.443), (0.648, 6.401)):
        ring(s, "engine-alloy", r, z, 0.084, 144)
    for i in range(18):
        a = tau * i / 18
        brace(s, "engine-alloy", radial(a, 4.314, 4.401), radial(a, 4.314, 7.285), 0.16, 0.183, a)
        if flight and i % 3 == 1:
            pipe(
                s,
                "steel",
                [
                    radial(a, 4.32, 5.847),
                    radial(a, 2.873, 5.965),
                    radial(a, 1.943, 5.46),
                    radial(a, 0.402, 5.884),
                ],
                0.094,
                20,
            )
            for d in (-1, 1):
                rod(s, "bell-alloy", radial(a, 1.138, 6.427), radial(a + d * 0.30, 4.283, 5.441), 0.105, 24)
        for j in range(6):
            at = radial(a + tau / 108 * j, 4.236, 0)
            drum(s, "rim", 0.04, 4.296, 4.365, 8, at)
    finish(s, "hopper-thrust-frame", parent)


def starhopper(parent):
    jacket(parent)
    crown(parent)
    for i in range(3):
        hopper_leg(parent, i)
    fittings(parent)
    hopper_skirt(parent)
