"""SN3 as rolled to the pad in March 2020. No Raptor and no ground jack."""


def fluorescent_marks(s, a, z, scale=1):
    # The +Y stencil can be seen beside the lower elbow on the forward rack.
    key = "pink"
    for w, h in ((0.172, 0.049), (0.049, 0.172)):
        plate(s, key, a, 4.514, z, w * scale, h * scale, 0.009, 0, -0.105 * scale)
    for d in (-1, 1):
        brace(
            s,
            key,
            radial(a, 4.513, z + 0.083 * scale, (0.101 + d * 0.075) * scale),
            radial(a, 4.513, z - 0.014 * scale, 0.105 * scale),
            0.047 * scale,
            0.011,
            a,
            0.003,
        )
    plate(s, key, a, 4.514, z - 0.057 * scale, 0.043 * scale, 0.114 * scale, 0.011, 0, 0.105 * scale)


def sn3_risers(body):
    s = skin()
    for i, (z, h, r) in enumerate(((2.487, 3.638, 0.283), (5.481, 1.537, 0.229), (11.796, 3.601, 0.284))):
        # The lowest bottle has a sideways return and saddle of its own.
        at = (-0.235, -4.846, z)
        profile = []
        for t in circle(-pi / 2, pi / 2, 30):
            v = (h * 0.5 - r * 0.66) * (1 if t > 0 else -1) + 0.66 * r * sin(t)
            profile.append((r * cos(t), v))
        turn(s, "carbon-satin", profile, 68, at)
        for d in (-1, 1):
            k = z + d * (h * 0.5 - r * 0.67)
            for off, w in ((0, 0.022), (0.061, 0.012)):
                ring(s, "carbon", r - 0.008, k - z - d * off, w, 64, 8, at)
            plate(s, "titanium", 0, 4.692, k, 0.697, 0.516, 0.41, 0.041, -0.235)
            plate(s, "mill-steel", 0, 4.789, k + d * 0.153, 0.762, 0.047, 0.507, 0.006, -0.235)
            for dx in (-0.333, 0.333):
                t = dx - 0.235
                brace(s, "steel", (t, -4.527, k - d * 0.32), (t, -5.027, k + d * 0.147), 0.036, 0.066)
                for u in (k - d * 0.127, k + 0.038 * d):
                    bolt(s, "titanium", 0, 4.865, u, 0.027, 0.056, t, n=8)
            v = z + d * h * 0.5
            drum(s, "steel", 0.069, v - 0.071, v + 0.054, 28, (-0.235, -4.846, 0))
            drum(s, "weld", 0.083, v - 0.017, v + 0.01, 8, (-0.235, -4.846, 0))
            if (not i and d < 0) or (i == 2 and d > 0):
                end = 0.298 if d < 0 else 13.873
                pipe(
                    s,
                    "brushed-steel",
                    [(-0.235, -4.846, v), (-0.235, -4.846, end), (0.453, -4.802, end), (0.511, -4.424, end)],
                    0.036,
                    17,
                )
            else:
                pipe(
                    s,
                    "rim",
                    [(-0.235, -4.846, v), (-0.235, -4.842, v + d * 0.144), (-0.127, -4.413, v + 0.162 * d)],
                    0.029,
                    12,
                )
        if i == 2:
            turn(s, "enamel", [(r + 0.003, -0.091), (r + 0.003, 0.091)], 68, at)
            plate(s, "carbon", 0, 5.129, z, 0.185, 0.214, 0.011, 0, -0.339)
    for j in range(2):
        r = 4.563 + j * 0.063
        pipe(
            s,
            "brushed-steel",
            [radial(0.103, r, 0.441), radial(0.103, r, 13.813), radial(0.103, 4.344, 13.95)],
            0.023,
        )
        for z in circle(0.527, 13.854, 17):
            plate(s, "titanium", 0.103, r, z, 0.241, 0.051, 0.159, 0.009)
            bolt(s, "rim", 0.103, r + 0.079, z, 0.019, 0.031, 0.075)
    for r, mat in ((4.536, "weld"), (4.576, "steel"), (4.686, "bell-alloy")):
        bolt(s, mat, 0.106, r, 0.33, 0.105, 0.139 if r < 4.6 else 0.117, n=34)
    for j in range(3):
        rod(
            s,
            "weld",
            radial(0, 4.68, 0.331, 0.161 + j * 0.054),
            radial(0, 4.904, 0.331, 0.161 + j * 0.054),
            0.021,
        )
    for z in (1.287, 2.601, 5.182, 8.521, 12.572):
        plate(s, "brushed-steel", 0.154, 4.536, z, 0.264, 0.348, 0.142, 0.024)
        for dx in (-0.065, 0.065):
            bolt(s, "engine-alloy", 0.154, 4.603, z, 0.036, 0.036, dx, n=12)
    for i in range(2):
        pipe(
            s,
            "yellow-cord",
            [
                radial(0.124, r, z, x + i * 0.028)
                for r, z, x in (
                    (4.579, 1.377, 0.121),
                    (4.66, 1.23, 0.224),
                    (4.747, 0.752, 0.181),
                    (4.731, 0.892, 0.121),
                    (4.697, 1.257, 0.016),
                    (4.676, 0.348, -0.16),
                )
            ],
            0.008,
            7,
        )
    fluorescent_marks(s, 0.023, 0.518, 0.923)
    finish(s, "forward-bank", body, vessels=3)


def patch_ring(body):
    # The lower edge has a welded pad between two long lap strips.
    sector = node("lower-doublers", body)
    s = skin()
    for dx in (-0.93, 0.93):
        b = dx / 4.5
        plate(s, "brushed-steel", b, 4.491, 0.104, 0.904, 0.208, 0.084, 0.008)
        for z in (0.027, 0.133, 0.164):
            for k in range(17):
                bolt(s, "weld", b, 4.525, z, 0.012, 0.017, (k - 8) * 0.052, n=6)
    plate(s, "brushed-steel", 0, 4.505, 0.127, 1.013, 0.249, 0.107, 0.021)
    for i in (-1, 1):
        for j in (-1, 1):
            z = 0.124
            for x in (0.13, 0.366):
                rod(
                    s,
                    "weld",
                    radial(0, 4.564, z, 0.254 * i),
                    radial(0, 4.563, z + 0.092 * j, x * i),
                    0.012,
                    7,
                )
        bolt(s, "weld", 0, 4.554, 0.12, 0.035, 0.023, i * 0.414, 10)
        plate(s, "titanium", 0, 4.542, 0.049, 0.221, 0.037, 0.046, 0.01, 0.119 * i)
    part = finish(s, "welded-tab-1", sector, az=0.127)
    for j in range(1, 8):
        linked(part, sector, "welded-tab-" + str(j + 1)).rotation_euler.z = j * pi / 4 + 0.127


def reverse_instruments(parent):
    s = skin()
    for a, z, h in (
        (1.946, 25.716, 2.731),
        (2.97, 11.785, 3.124),
        (2.97, 7.719, 1.562),
        (2.97, 5.348, 1.566),
    ):
        pods(s, a, z, h, 0.238)
        for d in (-1, 1):
            plate(s, "steel", a, 4.562, z, 0.048, h + 0.166, 0.235, 0.011, d * 0.311)
    for a in (1.536, 3.85):
        for k in range(3):
            dx = (k - 1) * 0.067
            pipe(
                s,
                "brushed-steel" if k else "bell-alloy",
                [
                    radial(a, r, z, dx)
                    for r, z in ((4.385, 4.327), (4.57, 4.664), (4.591, 26.773), (4.392, 27.023))
                ],
                0.026,
            )
        for z in circle(4.571, 26.374, 19):
            plate(s, "steel", a, 4.541, z, 0.362, 0.064, 0.193, 0.015)
            for d in (-1, 1):
                bolt(s, "titanium", a, 4.62, z, 0.024, 0.057, d * 0.135)
        for d in (-1, 1):
            plate(s, "weld", a + 0.12 * d, 4.517, 23.127, 0.434, 0.592, 0.043, 0.019)
            plate(s, "mill-steel", a + 0.12 * d, 4.539, 23.127, 0.288, 0.439, 0.029, 0.012)
    # In the lifting footage a dark square cover and a bare line are on the reverse.
    for a, z in ((2.298, 20.785), (2.307, 8.994)):
        plate(s, "titanium", a, 4.497, z, 0.958, 0.974, 0.091, 0.023)
        plate(s, "carbon-satin" if z > 10 else "weld", a, 4.567, z, 0.882, 0.868, 0.072, 0.023)
        for d in (-1, 1):
            for v in (-1, 1):
                bolt(s, "steel", a, 4.576, z + 0.362 * v, 0.038, 0.046, d * 0.36)
    for d in (-1, 1):
        rod(s, "weld", radial(2.309, 4.561, 9.028, d * 0.18), radial(2.309, 4.553, 20.659, d * 0.18), 0.018)
    finish(s, "rear-service-line", parent)


def static_hub(body):
    s = skin()
    for i in range(3):
        a = 0.671 + i * tau / 3
        at = radial(a, 0.847, 0)
        turn(
            s,
            "titanium",
            [(0.243, 3.007), (0.242, 2.731), (0.268, 2.711), (0.409, 2.711), (0.428, 2.737), (0.432, 3.13)],
            60,
            at,
        )
        drum(s, "engine-alloy", 0.25, 2.976, 3.011, 48, at)
        for r, z in ((0.412, 2.756), (0.253, 2.778), (0.421, 2.92)):
            ring(s, "brushed-steel", r, z, 0.017, 48, 7, at)
        for j in range(14):
            dx = 0.334 * cos(j * tau / 14)
            dy = 0.334 * sin(j * tau / 14)
            drum(s, "steel", 0.027, 2.674, 2.727, 6, (at[0] + dx, at[1] + dy, 0))
        for d in (-1, 1):
            plate(s, "engine-alloy", a, 1.099, 3.017, 0.229, 0.22, 0.447, 0.03, d * 0.543)
            brace(
                s,
                "brushed-steel",
                radial(a, 1.146, 2.933, 0.523 * d),
                radial(a, 2.193, 3.475, d * 0.381),
                0.142,
                0.122,
                a,
            )
    for r, z in (
        (1.521, 3.101),
        (2.327, 2.974),
        (2.424, 3.032),
        (2.32, 3.083),
        (4.247, 1.347),
        (4.248, 2.511),
        (4.259, 3.981),
    ):
        ring(s, "steel", r, z, 0.039, 137, 9)
    for j in range(18):
        a = j * tau / 18
        plate(s, "weld", a, 2.364, 2.917, 0.081, 0.078, 0.324, 0.01)
        rod(s, "brushed-steel", radial(a, 2.443, 2.937), radial(a, 2.57, 3.686), 0.025)
        if j % 3 == 1:
            plate(s, "titanium", a, 3.968, 3.226, 0.408, 0.512, 0.689, 0.027)
            for d in (-1, 1):
                for k in (0, 1):
                    x = d * (0.079 + 0.046 * k)
                    pipe(
                        s,
                        "steel" if d == 1 else "ivory",
                        [
                            radial(a, r, z, x + t)
                            for r, z, t in (
                                (2.283, 3.024, 0.041),
                                (2.671, 2.849, -0.149),
                                (3.002, 2.782, -0.066),
                                (3.243, 3.014, -0.121),
                                (3.903, 3.152, 0.039),
                            )
                        ],
                        0.018,
                        8,
                    )
                    bolt(s, "titanium", a + pi, -3.811, 3.32 - 0.173 * k, 0.058, 0.252, d * 0.117, n=12)
    finish(s, "bare-test-hub", body, unoccupied=3)


def third_ship(root):
    finishes.update({"pink": ("ff8291", 0.066, 0.492), "yellow-cord": ("d5b531", 0.137, 0.536)})
    body = node("tank-section", root)
    s = skin()
    shell_sections(s, 0, 27.375, 15, dent=0.009, polish=True)
    for i in range(4):
        a = 0.058 + i * pi / 2
        band(s, "pink", 4.523, 25.448, 3.839, 3, (a - 0.005, a + 0.005))
        for z in (23.563, 25.063, 26.773):
            bolt(s, "weld", a, 4.507, z, 0.055, 0.037, n=8)
        for d in (-1, 1):
            bolt(s, "titanium", a + 0.113 * d, 4.475, 26.812, 0.092, 0.098, n=24)
            tube(
                s,
                "weld",
                [
                    radial(a + 0.346 * d, 4.522, z, x)
                    for x, z in ((-0.347, 27.338), (0, 26.874), (0.347, 27.338))
                ],
                0.025,
                8,
            )
    band(s, "pink", 4.522, 8.271, 1.48, 3, (0.022, 0.034))
    finish(s, "rolled-tank", body, ringCourses=15)
    plate_welds(body)
    early_cap(body, 27.375)
    sn3_risers(body)
    patch_ring(body)
    reverse_instruments(body)
    reclaimed_skirt(body, refitted=False)
    test_bay(body, [])
    static_hub(body)
