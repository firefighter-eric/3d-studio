"""Super Heavy B3. The July 2021 ground article, without the launch stand."""


def b3_crown(parent):
    s = skin()
    # Open upper collar, before installation of grid fins on the next booster.
    for i in range(4):
        a = i // 2 * pi - 0.209 - (i % 2) * pi / 3
        barrel_window(s, a, 67.844, 1.744, 1.492, 1.153, 0.994, 0.128, wall=0.066, lip=0.036)
        right = a + 0.872 / 4.5
        gap = (2 if i % 2 == 0 else 1) * pi / 3 - 1.744 / 4.5
        arc = (right, right + gap)
        turn(s, "mill-steel", [(4.5, 67.098), (4.5, 68.59)], 46, arc=arc)
        turn(s, "titanium", [(4.434, 68.59), (4.434, 67.098)], 46, arc=arc)
        for b in circle(*arc, 6)[1:-1]:
            plate(s, "brushed-steel", b, 4.36, 66.872, 0.083, 3.216, 0.199, 0.019)
        for d in (-1, 1):
            plate(s, "steel", a, 4.379, 67.829, 0.09, 1.372, 0.195, 0.012, d * 0.685)
            for j in range(10):
                bolt(s, "titanium", a + d * 0.148, 4.498, 67.207 + j * 0.136, 0.022, 0.03, n=8)
        # Two sizes of brackets at the top rim.
        b = a + gap / 2 + 0.872 / 4.5
        large = i % 2 == 0
        plate(s, "weld", b, 4.505, 67.747, 0.51, 1.374, 0.092, 0.036)
        for d in (-1, 1):
            plate(s, "bell-alloy", b, 4.573, 67.751, 0.073, 1.264, 0.197, 0.02, d * 0.178)
            rod(
                s,
                "steel",
                radial(b, 4.54, 67.292, d * 0.179),
                radial(b, 4.887 if large else 4.722, 68.059, d * 0.179),
                0.061,
                12,
            )
        for z in [67.59, 68.043] if large else [67.905]:
            for key, r, depth, size in (
                ("engine-alloy", 4.51, 0.194, 0.221),
                ("rim", 4.686, 0.173, 0.175),
                ("titanium", 4.843, 0.025, 0.126),
                ("shadow", 4.868, 0.015, 0.086),
            ):
                bolt(s, key, b, r, z, size, depth, n=36)
    turn(
        s,
        "rim",
        [
            (4.477, 68.515),
            (4.506, 68.541),
            (4.502, 68.59),
            (4.486, 68.6),
            (4.409, 68.6),
            (4.404, 68.551),
            (4.442, 68.529),
        ],
        192,
    )
    turn(s, "tinted-steel", [(4.5, 66.764), (4.5, 67.1), (4.434, 67.1), (4.434, 65.103)], 180)
    ring(s, "weld", 4.494, 66.766, 0.013, 160, 7)
    # Ribbed edge and the segmented upper dome, visible down through the openings.
    for z in (65.422, 66.184, 67.12):
        ring(s, "steel", 4.404, z, 0.065, 158, 9)
    turn(s, "brushed-steel", [(4.473 * cos(t), 65.105 + 1.792 * sin(t)) for t in circle(0, pi / 2, 28)], 136)
    for j in range(16):
        a = j * tau / 16
        tube(
            s,
            "weld",
            [radial(a, 4.473 * cos(t), 65.105 + 1.792 * sin(t)) for t in circle(0.015, 1.41, 24)],
            0.019,
            7,
        )
    for r, z in ((2.971, 66.443), (0.796, 66.868)):
        ring(s, "weld", r, z, 0.023, 116, 8)
    drum(s, "weld", 0.542, 66.843, 66.942, 64, bevel=0.016)
    drum(s, "steel", 0.401, 66.93, 66.997, 64, bevel=0.01)
    finish(s, "b3-crown", parent, openings=4)
    # The close-up shows lines of dark spot welds continuing down past the rim.
    s = skin()
    for j in range(10):
        a = (j + 0.5) * tau / 160
        for z in (
            65.43,
            65.544,
            65.672,
            65.798,
            65.924,
            66.05,
            66.176,
            66.302,
            66.428,
            66.554,
            66.68,
            66.818,
            66.949,
        ):
            bolt(s, "weld", a, 4.473, z, 0.016, 0.043, n=6)
        for z in (42.878, 43.045, 43.746, 44.016, 44.463):
            bolt(s, "weld", a, 4.473, z, 0.018, 0.043, n=6)
    welds = finish(s, "weld-heads-01", parent)
    for j in range(1, 16):
        linked(welds, parent, "weld-heads-" + str(j + 1).zfill(2)).rotation_euler.z = j * tau / 16


def b3_belt(parent, name, z, height):
    # 12 identical gores. Keep weld heads on the master, down to the edge of each strap.
    band_root = node(name, parent, (0, 0, z))
    s = skin()
    for j in range(8):
        a = (j + 0.5) * tau / 96
        plate(s, "weld", a, 4.51, 0, 0.177, height, 0.055, 0.01)
        plate(s, "sheen-steel", a, 4.583, 0, 0.109, height - 0.054, 0.145, 0.012)
        for d in (-1, 1):
            k = height / 2 * d
            plate(s, "mill-steel", a, 4.52, k, 0.114, 0.118, 0.09, 0.014)
            bolt(s, "titanium", a, 4.554, k, 0.034, 0.034, n=10)
            bolt(s, "rim", a, 4.582, k, 0.024, 0.018)
            for v in range(6):
                bolt(s, "weld", a, 4.501, k + (v + 1) * d * 0.068, 0.016, 0.016, n=6)
    part = finish(s, name + "-1", band_root, webs=8)
    for i in range(1, 12):
        linked(part, band_root, name + "-" + str(i + 1)).rotation_euler.z = i * tau / 12


def b3_barrel(parent):
    s = skin()
    shell_sections(s, 4.725, 66.775, 34, dent=0.009, polish=True)
    # Long longitudinal lines stand proud of the skin on simple split saddles.
    for a in (0.077, pi + 0.077):
        for lo, hi in ((9.048, 41.042), (45.471, 66.301)):
            for dx, r in ((-0.047, 0.041), (0.048, 0.028)):
                pipe(
                    s,
                    "engine-alloy" if dx < 0 else "rim",
                    [
                        radial(a, q, z, dx)
                        for q, z in ((4.44, lo), (4.592, lo + 0.137), (4.592, hi - 0.159), (4.401, hi))
                    ],
                    r,
                    10,
                )
            for z in circle(lo + 0.356, hi - 0.353, round((hi - lo) / 1.83)):
                plate(s, "titanium", a, 4.572, z, 0.281, 0.053, 0.191, 0.009)
                bolt(s, "steel", a, 4.613, z, 0.026, 0.071, 0.105)
            plate(s, "steel", a, 4.558, hi - 0.189, 0.31, 0.432, 0.168, 0.025)
        for z in [14.73, 24.865, 31.738, 48.17, 60.61]:
            plate(s, "mill-steel", a + 0.126, 4.51, z, 0.35, 0.203, 0.057, 0.017)
            for d in (-1, 1):
                bolt(s, "titanium", a + 0.126, 4.53, z, 0.044, 0.065, d * 0.075, n=14)
        for z in (40.48, 63.771):
            pipe(
                s,
                "steel",
                [
                    radial(a, r, z + h, t)
                    for t, r, h in (
                        (-0.02, 4.675, 0),
                        (-0.41, 4.634, 0.591),
                        (-0.558, 4.54, 1.045),
                        (-0.57, 4.451, 1.205),
                    )
                ],
                0.031,
                12,
            )
        twin_port(s, a - 0.821, 43.882, scale=0.874)
        twin_port(s, a + 1.356, 40.342, scale=0.556)
    for z in (4.779, 43.074, 66.834):
        band(s, "weld", 4.517, z, 0.023, 164)
        band(s, "tinted-steel", 4.513, z - 0.046, 0.047, 164)
    for j in range(16):
        a = j * tau / 16
        for z in [39.797, 44.537, 63.121]:
            bolt(s, "weld", a, 4.46, z, 0.102, 0.059, n=20)
            bolt(s, "brushed-steel", a, 4.502, z, 0.075, 0.027, n=16)
    finish(s, "b3-rolled-steel", parent, ringCourses=36)
    b3_belt(parent, "common-band", 42.121, 0.914)
    b3_belt(parent, "skirt-band", 5.743, 1.023)


def b3_skirt(parent):
    # Replicate the perforated sheet and stud runs between successive outer stations.
    root = node("skirt-sectors", parent)
    s = skin()
    span = tau * 4.5 / 20
    for d in (-1, 1):
        barrel_window(
            s,
            d * tau / 80,
            3.617,
            span / 2,
            1.424,
            0.109 if d < 0 else 0.091,
            0.239 if d < 0 else 0.317,
            0.04,
            wall=0.057,
            lip=0.009,
        )
        for x in (0.063, 0.231, 0.403, 0.548):
            a = d * x / 4.5
            for j in range(19):
                bolt(s, "weld", a, 4.497, 3.002 + j * 0.081, 0.013, 0.018)
        for j in range(10):
            bolt(s, "titanium", d * (j + 0.5) * tau / 400, 4.499, 2.997, 0.023, 0.029, n=8)
            bolt(s, "steel", d * (j + 0.5) * tau / 400, 4.499, 2.997, 0.012, 0.041)
    for z in (3.14, 4.453):
        turn(
            s,
            "titanium",
            [(4.46, z - 0.022), (4.184, z - 0.022), (4.184, z + 0.022), (4.46, z + 0.022)],
            16,
            arc=(-pi / 20, pi / 20),
        )
    plate(s, "red", 0, 4.512, 3.242, 0.115, 0.09, 0.009, 0.004)
    plate(s, "ivory", 0, 4.517, 3.242, 0.069, 0.047, 0.007)
    plate(s, "engine-alloy", 0, 4.235, 3.668, 0.124, 1.626, 0.291, 0.003)
    for d in (-1, 1):
        rod(s, "steel", radial(0, 4.339, 3.996), radial(0, 3.713, 3.103, 0.313 * d), 0.061)
        rod(s, "titanium", radial(0, 3.755, 3.128, 0.373 * d), radial(0, 3.841, 2.927), 0.045, 8)
    part = finish(s, "service-sheet-01", root, openings=2)
    for i in range(1, 20):
        linked(part, root, "service-sheet-" + str(i + 1).zfill(2)).rotation_euler.z = tau * i / 20
    s = skin()
    turn(s, "mill-steel", [(4.5, 4.326), (4.5, 4.729), (4.442, 4.729), (4.442, 4.326)], 180)
    turn(
        s,
        "steel",
        [(4.447, 2.95), (4.238, 2.947), (4.21, 2.903), (4.476, 2.903), (4.502, 2.923), (4.504, 2.961)],
        180,
    )
    ring(s, "weld", 4.5, 4.725, 0.02, 176)
    for i in range(10):
        a = i * tau / 10 + 0.16
        pipe(
            s,
            "bell-alloy",
            [
                radial(a, r, z, dx)
                for r, z, dx in (
                    (4.426, 4.737, -0.086),
                    (4.6, 4.737, -0.086),
                    (4.614, 3.8, -0.086),
                    (4.614, 3.8, 0.086),
                    (4.614, 4.737, 0.086),
                    (4.426, 4.737, 0.086),
                )
            ],
            0.035,
            12,
        )
        for dx in (-0.086, 0.086):
            plate(s, "weld", a, 4.521, 4.732, 0.118, 0.193, 0.191, 0.017, dx)
            bolt(s, "rim", a, 4.587, 4.732, 0.052, 0.044, dx, 8)
    # Visible external umbilical junction, with ground hoses omitted.
    a = 1.182
    for r, size, depth, key in [
        (4.423, 0.542, 0.102, "weld"),
        (4.518, 0.471, 0.094, "rim"),
        (4.604, 0.302, 0.236, "steel"),
        (4.822, 0.34, 0.068, "weld"),
        (4.89, 0.244, 0.01, "shadow"),
    ]:
        bolt(s, key, a, r, 6.956, size, depth, n=56)
    for i in range(16):
        t = tau * i / 16
        bolt(s, "engine-alloy", a, 4.606, 6.956 + 0.421 * sin(t), 0.026, 0.035, 0.421 * cos(t))
    finish(s, "b3-lower-rail", parent)


def wrapped_pair(s, a):
    # Unequal insulation folds catch the light along the two crimped edges.
    for j in range(2):
        b = a + 0.473 + j * 0.17

        def fold(t, v):
            r = 0.345 * (
                1 + 0.105 * cos(17 * t + 3 * v + j) + 0.049 * sin(57 * t - 2 * v) + 0.041 * cos(9 * v + t * 3)
            )
            k = 0.78 + 0.22 * min(1, min(t, 1 - t) * 17)
            return radial(
                b,
                4.839 + r * k * cos(v) + 0.058 * sin(t * 8),
                5.926 + t * 3.597 + 0.031 * sin(4 * v + 8 * t),
                r * sin(v) + 0.035 * sin(14 * t),
            )

        loft(
            s,
            "rim",
            [[fold(t, v) for v in circle(0, tau, 32)[:-1]] for t in circle(0, 1, 44)],
            smooth=False,
            caps=True,
        )
        for t in (0.042, 0.369, 0.81, 0.942):
            tube(s, "bell-alloy", [fold(t, v) for v in circle(0, tau, 32)], 0.016, 7)
        pipe(
            s,
            "brushed-steel",
            [
                radial(b, r, z, x)
                for r, z, x in (
                    (4.858, 5.963, 0.03),
                    (4.827, 5.363, 0.059),
                    (4.573, 3.967, 0.12),
                    (4.452, 3.9, 0.132),
                )
            ],
            0.046,
            18,
        )


def b3_bottles(parent):
    a = -1.225
    s = skin()
    plate(s, "steel", a, 4.925, 4.651, 1.73, 0.073, 1.038, 0.013)
    for r in (4.55, 5.243):
        plate(s, "bell-alloy", a, r, 8.385, 1.291, 0.073, 0.078, 0.007)
        for d in (-1, 1):
            bolt(s, "titanium", a, r + 0.037, 8.385, 0.026, 0.023, 0.6 * d)
    for x in (-0.597, 0, 0.597):
        plate(s, "steel", a, 4.836, 8.366, 0.076, 0.114, 0.894, 0.008, x)
    for d in (-1, 1):
        at = radial(a, 5.013, 4.712, 0.292 * d)
        turn(
            s,
            "carbon-satin",
            [
                (0.081, 0),
                (0.227, 0.046),
                (0.263, 0.114),
                (0.266, 0.151),
                (0.266, 3.588),
                (0.241, 3.649),
                (0.182, 3.706),
                (0.051, 3.743),
                (0, 3.743),
            ],
            48,
            at,
        )
        for z in (0.167, 3.572):
            ring(s, "carbon", 0.26, z, 0.017, 48, 7, at)
        drum(s, "titanium", 0.185, -0.041, 0.062, 46, at, 0.007)
        ring(s, "rim", 0.198, 0.021, 0.016, 46, 7, at)
        drum(s, "titanium", 0.079, 3.679, 3.882, 32, at, 0.017)
        t = a - 0.979
        center = Vector(at) + Vector(radial(t, 0.266, 1.859))
        box(s, "ivory", center, (0.154, 0.018, 0.116), t, 0.005)
        for x in (-0.307, 0.307):
            rod(
                s,
                "titanium",
                radial(a, 4.554, 8.361, x + 0.292 * d),
                radial(a, 5.013, 8.687, 0.292 * d),
                0.036,
                8,
            )
            rod(
                s, "rim", radial(a, 5.013, 8.687, 0.292 * d), radial(a, 5.243, 8.394, x + 0.292 * d), 0.029, 8
            )
        pipe(
            s,
            "weld",
            [
                radial(a, q, z, d * x)
                for q, z, x in ((4.479, 7.871, 0.727), (5.004, 8.641, 0.295), (5.018, 8.36, 0.293))
            ],
            0.029,
        )
    for x in (-0.631, 0, 0.631):
        for d in (-1, 1):
            brace(
                s,
                "brushed-steel",
                radial(a, 4.721, 3.395, x + 0.149 * d),
                radial(a, 5.332, 4.614, x + 0.149 * d),
                0.042,
                0.148,
                a,
                0.005,
            )
        brace(s, "steel", radial(a, 4.712, 3.419, x), radial(a, 5.302, 4.556, x), 0.307, 0.143, a, 0.009)
        for z in (3.449, 4.019, 4.321, 4.529):
            plate(s, "rim", a, 4.799 + (z - 3.419) * 0.523, z, 0.31, 0.038, 0.065, 0.007, x)

        plate(s, "titanium", a, 4.702, 3.993, 0.231, 1.272, 0.459, 0.046, x)
        for d in (-1, 1):
            dx = x + d * 0.121
            rod(s, "engine-alloy", radial(a, 4.711, 3.492, dx), radial(a, 5.256, 4.552, dx), 0.131, 6)
            for z in (3.537, 3.867):
                bolt(s, "rim", a, 4.883, z, 0.061, 0.117, dx, 8)
        for z in (4.191, 4.423):
            plate(s, "shadow", a, 4.923 + (z - 3.854) * 0.531, z, 0.166, 0.143, 0.061, 0.015, x)
        pipe(
            s,
            "brushed-steel",
            [
                radial(a, r, z, x - 0.069)
                for r, z in ((5.281, 4.569), (5.332, 4.338), (5.002, 3.958), (4.81, 4.593))
            ],
            0.018,
        )
    finish(s, "test-bottles", parent, cylinders=2)
    s = skin()
    wrapped_pair(s, a)
    finish(s, "reflective-wraps", parent)


def b3_tail(parent):
    # Exterior mock-up of the early 20 + 8 + 1 bolt circles. Only three bells.
    s = skin()
    turn(
        s,
        "titanium",
        [(0, 3.019), (2.307, 3.019), (2.563, 3.125), (2.873, 3.512), (3.49, 4.166), (4.454, 4.297)],
        160,
    )
    for r, z in ((1.018, 3.018), (2.551, 3.082), (2.647, 3.219), (3.412, 4.011), (4.213, 4.231)):
        ring(s, "engine-alloy", r, z, 0.063, 144)
    for j in range(112):
        a = tau * j / 112
        rod(s, "bell-alloy", radial(a, 2.542, 3.104), radial(a, 3.476, 4.139), 0.042, 7)
    layout = []
    for n, r, phase in ((20, 3.84, 0), (8, 1.848, 0.5), (1, 0, 0)):
        for i in range(n):
            a = (i + phase) * tau / n
            at = radial(a, r, 0)
            installed = n == 1 or (n == 8 and i in (1, 5))
            if installed:
                layout.append((at, a))
            turn(
                s,
                "steel",
                [
                    (0.172, 3.136),
                    (0.171, 2.894),
                    (0.203, 2.863),
                    (0.34, 2.865),
                    (0.36, 2.894),
                    (0.359, 3.094 if n != 20 else 3.921),
                    (0.322, 3.122 if n != 20 else 4.206),
                ],
                40,
                at,
            )
            ring(s, "titanium", 0.342, 2.894, 0.028, 36, 7, at)
            drum(
                s,
                "engine-alloy" if installed else "shadow",
                0.186,
                2.871 if installed else 3.09,
                3.172,
                32,
                at,
                0.016,
            )
            for k in range(10):
                b = tau * k / 10
                drum(
                    s,
                    "bell-alloy",
                    0.023,
                    2.829,
                    2.879,
                    6,
                    (at[0] + 0.282 * sin(b), at[1] - 0.282 * cos(b), 0),
                )
            if n == 1:
                continue
            for d in (-1, 1):
                if n == 20:
                    pipe(
                        s,
                        "steel",
                        [
                            radial(a, q, z, d * x)
                            for q, z, x in (
                                (2.531, 3.234, 0.104),
                                (2.77, 3.138, 0.161),
                                (3.158, 3.573, 0.229),
                                (3.533, 3.763, 0.214),
                                (3.614, 3.411, 0.169),
                            )
                        ],
                        0.056,
                        10,
                    )
                    rod(
                        s,
                        "titanium",
                        radial(a, 3.721, 3.419, d * 0.267),
                        radial(a, 4.101, 3.061, d * 0.368),
                        0.054,
                    )
                else:
                    pipe(
                        s,
                        "bell-alloy",
                        [
                            radial(a, q, z, d * x)
                            for q, z, x in (
                                (0.631, 3.06, 0.213),
                                (0.859, 2.866, 0.314),
                                (1.411, 2.827, 0.348),
                                (1.809, 2.95, 0.231),
                            )
                        ],
                        0.048,
                        10,
                    )
    finish(s, "bare-mounts", parent, unoccupied=26)
    motors(parent, "raptor-booster", layout, raptor(parent))


def booster_three(root):
    body = node("booster", root)
    b3_barrel(body)
    b3_crown(body)
    b3_skirt(body)
    b3_bottles(body)
    b3_tail(body)
