"""Second short tank, January 2020. Frost and rigging are an optional display state."""

finishes.update(
    {
        "field-ice": ("eff0ee", 0.014, 0.768),
        "deep-ice": ("e5e5e4", 0.054, 0.818),
        "rim-ice": ("d4d6d5", 0.142, 0.677),
        "yellow-webbing": ("f1cf45", 0.056, 0.616),
        "yellow-selvedge": ("e6ad21", 0.073, 0.515),
        "yellow-stitch": ("fae998", 0.038, 0.752),
        "valve-enamel": ("184dad", 0.189, 0.291),
        "valve-blue": ("132966", 0.184, 0.407),
        "signal": ("184fc5", 0.124, 0.373),
    }
)


def second_pressings(tank, lid, base):
    bottom = node("second-base", tank)
    early_pressing(bottom, "second-low-cap", base[:5], 12, 0.058, True)
    early_pressing(bottom, "second-low-cone", base[4:9], 12, 0.058, True, True)
    early_pressing(bottom, "second-low-shoulder", base[8:], 24, 0.106, True)
    s = skin()
    for j in (3, 4, 6, 8):
        r, z = base[j]
        ring(s, "early-line", r, z, 0.018, 216)
    drum(s, "test-grey", 0.426, 1.682, 1.771, 96, bevel=0.014)
    for j in range(24):
        drum(s, "titanium", 0.023, 1.653, 1.704, 6, radial(tau * j / 24, 0.391, 0))
    turn(s, "early-inner", [(4.479, 4.824), (4.469, 4.289), (4.497, 4.249), (4.505, 4.249)], 192)
    finish(s, "second-lower-rings", bottom)

    early_pressing(tank, "second-upper-shoulder", lid[:5], 24, 0.066)
    early_pressing(tank, "second-upper-cone", lid[4:8], 12, 0.173, stitches=True)
    early_pressing(tank, "second-upper-cap", lid[7:], 12, 0.173)
    s = skin()
    for k in (4, 6, 7):
        r, z = lid[k]
        ring(s, "early-line", r, z, 0.016, 240)
        ring(s, "test-alloy", r, z + 0.014, 0.011, 240)
    turn(s, "test-alloy", [(4.495, 7.776), (4.49, 7.79), (4.437, 7.791), (4.398, 7.775)], 216)
    drum(s, "test-weld", 0.235, 10.18, 10.302, 80, bevel=0.012)
    drum(s, "test-grey", 0.114, 10.283, 10.404, 72, bevel=0.007)
    for i in range(12):
        drum(s, "test-weld", 0.014, 10.28, 10.332, 6, radial(tau * i / 12, 0.189, 0))
    for i in range(8):
        a = tau * i / 8 - 0.069
        for x in (-0.057, 0.057):
            plate(s, "test-shade", a, 2.346, 9.316, 0.032, 0.233, 0.14, 0.009, x)
        axle(s, a, 2.38, 9.388, 0.183, 0.024)
    for a in (-0.296, 0.851, 1.834, 2.816, 4.187, 5.017):
        for x in (-0.077, 0.077):
            plate(s, "early-line", a, 4.486, 7.689, 0.023, 0.203, 0.222, 0.008, x)
        axle(s, a, 4.572, 7.686, 0.233, 0.033)
        for j in range(7):
            bolt(s, "test-weld", a + 0.021, 4.488, 7.227 + j * 0.069, 0.013, 0.031, n=7)
    for a in (-0.274, 1.15, -1.64, 3.573):
        for j in range(13):
            for d in (-1, 1):
                bolt(s, "early-brown", a, 4.484, 5.294 + j * 0.078, 0.018, 0.037, d * 0.047, n=7)
    finish(s, "jan2-hardpoints", tank)


def winter_film(root, lid, base):
    ice = node("jan-ice", root)
    angles = circle(0, tau, 864)[:-1]

    def flake(a):
        return (
            0.478 * sin(13 * a)
            + 0.264 * cos(33 * a + 0.28)
            + 0.138 * sin(71 * a)
            + 0.191 * cos(129 * a)
            + 0.115 * sin(241 * a - 0.159)
        )

    def grain(a, seed):
        k = sin(a + seed) * 1093.37 + cos(7 * a - seed) * 139.85
        return (sin(k) * 1286.442) % 1

    def side(a, t):
        floor = (
            5.061
            + 0.086 * flake(a)
            + 0.061 * sin(7 * a + 2.151)
            + 0.025 * cos(a * 28)
            + 0.029 * (grain(a, 0.7) - 0.5)
        )
        high = (
            6.755
            + 0.039 * flake(a + 0.314)
            + 0.109 * sin(2 * a + 0.482)
            + 0.022 * sin(11 * a)
            + 0.024 * (grain(a, 1.8) - 0.5)
        )
        z = floor + (high - floor) * t
        r = (
            4.538
            + 0.004 * flake(a + 0.009 * sin(t * 78))
            + 0.0035 * cos(8 * a + t)
            + 0.005 * sin(34 * a + t * 7)
            + 0.003 * (grain(a, t * 2.276) - 0.5)
        )
        return radial(a, r, z)

    s = skin()
    for v, w, f, key in (
        (0, 0.034, 4, "deep-ice"),
        (0.034, 0.974, 24, "field-ice"),
        (0.974, 1, 3, "deep-ice"),
    ):
        loft(s, key, [[side(a, t) for a in angles] for t in circle(v, w, f)])
    for t in (0, 1):
        bias = 0.033 if t else -0.033
        rows = [
            [side(a, t) for a in angles],
            [radial(a, 4.529, side(a, t)[2] + bias * 0.63) for a in angles],
            [radial(a, 4.472, side(a, t)[2] + bias) for a in angles],
        ]
        loft(s, "rim-ice", rows if t else rows[::-1])
    # The fringe of small irregular deposits overlaps the advancing edge.
    for j in range(720):
        a = tau * (j + 0.35 * cos(71 * j)) / 720
        h = 0.009 + 0.052 * grain(a, 0.513) ** 2
        mid = side(a, 1)[2] + 0.011
        r = 0.008 + 0.013 * grain(a, 0.178)
        rod(s, "rim-ice", radial(a, 4.513, mid - 0.026), radial(a, 4.488, mid + h), r, 6)
    finish(s, "second-frost-line", ice)

    s = skin()
    turn(s, "field-ice", [(min(4.448, r + 0.022) if r else 0, z - 0.036) for r, z in base], 256)
    for i in range(3, 9, 2):
        r, z = base[i]
        ring(s, "deep-ice", r + 0.017, z - 0.042, 0.012, 224)
    finish(s, "second-frost-under", ice)
    s = skin()
    # The frost climbing the shoulder breaks into fine streaks under the light.
    angles = circle(0, tau, 2304)[:-1]
    rows = [[radial(a, r + 0.021, z + 0.016) for a in angles] for r, z in lid[1:4]]
    for t in (0, 0.43, 0.78, 1):
        row = []
        for a in angles:
            streak = 0.57 * grain(a, 1.62) + 0.215 * (
                grain(a - tau / 2304, 1.62) + grain(a + tau / 2304, 1.62)
            )
            rate = (
                0.152
                + 0.066 * cos(15 * a + 0.291)
                + 0.137 * flake(a)
                + 0.321 * (streak - 0.5)
                + 0.239 * grain(a, 0.17) ** 7
            )
            u = max(0.014, min(0.62, rate)) * (0.57 + 0.275 * cos(5 * a - 0.217) + 0.126 * sin(11 * a))
            r, z = lid[4]
            r2, z2 = lid[5]
            row.append(radial(a, r + 0.022 + (r2 - r) * u * t, z + 0.015 + (z2 - z) * u * t))
        rows.append(row)
    loft(s, "deep-ice", rows)
    loft(s, "rim-ice", [rows[-1], [(x * 0.989, y * 0.989, z - 0.051) for x, y, z in rows[-1]]])
    finish(s, "second-shoulder-rime", ice)


def winter_valves(rig):
    s = skin()
    p = (-0.551, -0.107, 0)
    pipe(
        s,
        "early-line",
        [(0, 0, 10.376), (-0.021, 0, 10.494), (-0.546, -0.114, 10.617), (-0.551, -0.107, 11.201)],
        0.046,
        22,
    )
    for x in (-0.091, -0.344, -0.593):
        rod(s, "test-black", (x - 0.054, -0.104, 10.597), (x + 0.057, -0.087, 10.597), 0.073, 24)
    for i in (-1, 1):
        rod(s, "test-black", (i * 0.242, 0.198, 10.218), (-0.486, -0.121, 10.874), 0.016, 12)
    for k, key, r, z, d in (
        (14, "early-cold", 0.076, 10.981, 0.129),
        (48, "early-blue", 0.126, 11.077, 0.048),
        (48, "valve-blue", 0.139, 11.111, 0.124),
        (48, "valve-enamel", 0.153, 11.204, 0.129),
        (60, "valve-blue", 0.138, 11.306, 0.044),
        (22, "early-cold", 0.063, 11.344, 0.137),
        (28, "test-alloy", 0.086, 11.451, 0.049),
    ):
        drum(s, key, r, z, z + d, k, p, 0.006)
    box(s, "valve-enamel", (-0.555, -0.105, 11.235), (0.357, 0.227, 0.162), bevel=0.021)
    box(s, "ivory", (-0.555, -0.258, 11.226), (0.144, 0.016, 0.069), bevel=0.005)
    for d in (-1, 1):
        for j in (-1, 1):
            rod(
                s,
                "early-line",
                (-0.554 + d * 0.154, -0.212, 11.232 + j * 0.052),
                (-0.554 + d * 0.154, -0.234, 11.232 + j * 0.052),
                0.012,
            )
    rod(s, "early-end", (-0.56, -0.107, 11.444), (-0.34, -0.108, 11.449), 0.021, 14)
    pipe(
        s,
        "signal",
        [
            (-0.344, -0.108, 11.449),
            (-0.177, -0.089, 11.429),
            (0.104, -0.069, 11.343),
            (0.349, -0.031, 11.121),
            (0.538, 0.011, 10.878),
            (0.674, 0.102, 10.629),
        ],
        0.012,
        10,
    )
    pipe(
        s,
        "early-dark",
        [(0.674, 0.102, 10.629), (0.78, 0.107, 10.36), (0.727, 0.119, 10.207), (0.459, 0.091, 10.173)],
        0.02,
        10,
    )
    pipe(
        s,
        "test-black",
        [(-0.626, -0.126, 10.623), (-0.707, -0.122, 10.604), (-0.764, -0.126, 10.539)],
        0.055,
        24,
    )
    drum(s, "early-line", 0.078, 10.202, 10.636, 32, (0.032, -0.078, 0), 0.006)
    pipe(
        s,
        "valve-blue",
        [(0.026, -0.074, 10.623), (0.361, -0.076, 10.651), (0.474, -0.097, 10.526), (0.533, -0.03, 10.175)],
        0.014,
        12,
    )
    finish(s, "blue-instrument", rig)
    s = skin()
    pipe(
        s,
        "field-ice",
        [
            (0, 0, 1.711),
            (0.01, 0, 1.407),
            (0.083, -0.066, 1.201),
            (0.062, -0.069, 0.578),
            (0.176, -0.173, 0.384),
            (0.774, -0.232, 0.228),
        ],
        0.069,
        24,
    )
    for z in (1.284, 1.541):
        drum(s, "rim-ice", 0.139, z - 0.031, z + 0.043, 48, (0.043, -0.043, 0), 0.007)
    rod(s, "field-ice", (-0.116, 0, 1.403), (0.189, 0, 1.403), 0.064, 20)
    finish(s, "lower-frozen-fitting", rig)


def winter_guys(rig):
    band = node("yellow-guys", rig)
    # Positions of the four feet beyond the frame are inferred from the two camera views.
    for j, (a, x, y) in enumerate(
        ((-0.296, -4.515, -8.158), (1.834, 11.787, -5.331), (2.816, 4.425, 5.671), (4.187, -10.986, 7.112))
    ):
        s = skin()
        p = Vector(radial(a, 4.572, 7.686))
        end = Vector((x, y, 0.148))
        v = end - p
        axis = v.normalized()
        tangent = Vector((cos(a), sin(a), 0))
        u = (tangent - axis * axis.dot(tangent)).normalized()
        normal = axis.cross(u)

        def at(t, offset=0, y=0):
            return tuple(p + v * t + u * offset + normal * y)

        def web(lo, hi):
            for dx, key, w in (
                (0, "yellow-webbing", 0.039),
                (-0.042, "yellow-selvedge", 0.004),
                (0.042, "yellow-selvedge", 0.004),
            ):
                loft(
                    s,
                    key,
                    [
                        [at(t, dx + i * w, k * 0.007) for i, k in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
                        for t in (lo, lo + 0.003, hi - 0.003, hi)
                    ],
                    caps=True,
                    smooth=False,
                )
            for t in (lo + 0.019, hi - 0.019):
                for i in (-1, 1):
                    rod(
                        s,
                        "yellow-stitch",
                        at(t - 0.009, -0.039, i * 0.007),
                        at(t + 0.009, 0.039, i * 0.007),
                        0.0027,
                        7,
                    )
                    rod(
                        s,
                        "yellow-stitch",
                        at(t - 0.009, 0.039, i * 0.007),
                        at(t + 0.009, -0.039, i * 0.007),
                        0.0027,
                        7,
                    )

        web(0.018, 0.427)
        web(0.453, 0.985)
        for lo, hi in ((0, 0.019), (0.982, 1)):
            for d in (-1, 1):
                pipe(
                    s,
                    "steel",
                    [at(lo, d * 0.031), at((hi + lo) / 2, d * 0.059), at(hi, d * 0.049)],
                    0.009,
                    10,
                )
            for t in (lo, hi):
                rod(s, "early-end", at(t, -0.057), at(t, 0.057), 0.012, 16)
        for side in (-1, 1):
            brace(s, "steel", at(0.421, 0.059 * side), at(0.459, 0.059 * side), 0.023, 0.053, a, 0.005)
            brace(
                s,
                "test-grey",
                at(0.437, 0.078 * side),
                at(0.455, 0.078 * side, 0.104),
                0.022,
                0.039,
                a,
                0.004,
            )
        for t in (0.427, 0.438, 0.453):
            rod(s, "steel", at(t, -0.078), at(t, 0.078), 0.024, 24)
            for d in (-1, 1):
                rod(s, "early-line", at(t, d * 0.078), at(t, d * 0.087), 0.017, 6)
        rod(s, "early-dark", at(0.455, -0.091, 0.104), at(0.455, 0.091, 0.104), 0.022, 16)
        box(s, "early-dark", (x, y, 0.023), (0.228, 0.306, 0.046), a, 0.009)
        for d in (-1, 1):
            brace(
                s,
                "early-end",
                tuple(end + 0.071 * d * u),
                (x + u.x * 0.071 * d, y + u.y * 0.071 * d, 0.039),
                0.031,
                0.113,
                a,
                0.005,
            )
            for v0 in (-1, 1):
                drum(
                    s,
                    "test-grey",
                    0.013,
                    0.04,
                    0.061,
                    6,
                    (
                        x + 0.071 * d * cos(a) - v0 * 0.111 * sin(a),
                        y + 0.071 * d * sin(a) + v0 * 0.111 * cos(a),
                        0,
                    ),
                )
        finish(s, "guy-strap-" + str(j + 1), band)

    s = skin()
    for a in (0.851, 5.017):
        p = radial(a, 4.57, 7.68)
        q = radial(a, 4.812, 4.142)
        pipe(s, "early-line", [p, radial(a, 4.692, 7.516), radial(a, 4.737, 6.749), q], 0.012, 12)
        axle(s, a, 4.816, 4.138, 0.116, 0.015)
        for d in (-1, 1):
            pipe(
                s,
                "test-weld",
                [
                    radial(a, 4.773, 4.212, d * 0.021),
                    radial(a, 4.826, 4.123, 0.053 * d),
                    radial(a, 4.814, 4.037, d * 0.044),
                ],
                0.012,
                10,
            )
        t = radial(a - 0.053, 4.81, 0.284)
        brace(s, "yellow-webbing", radial(a, 4.814, 4.053), t, 0.086, 0.013, a, 0.003)
        brace(s, "early-end", t, radial(a - 0.053, 4.617, 0.207), 0.088, 0.035, a, 0.007)
        rod(s, "test-weld", radial(a, 4.613, 4.167), q, 0.029, 14)
    finish(s, "straight-straps", rig)


def january_second(root):
    frame = proof_frame(root, 0.558, False)
    frame.scale.z = 4.25 / 4.38
    tank = node("jan-second", root)
    proof_wall(tank, "second", [4.25, 5.368, 5.966, 7.315, 7.79], [-0.592, 0.997, 1.111, -0.712])
    early_skirt(tank, 4.25, 0.941, 0.247)
    early_ports(tank, 4.986, 0.247)
    lid = [
        (4.479, 7.749),
        (4.372, 7.807),
        (4.189, 7.936),
        (3.896, 8.13),
        (3.623, 8.318),
        (2.153, 9.402),
        (1.845, 9.623),
        (1.645, 9.783),
        (1.385, 9.959),
        (1.146, 10.067),
        (0.884, 10.149),
        (0.57, 10.211),
        (0.263, 10.247),
        (0, 10.26),
    ]
    base = [
        (0, 1.739),
        (0.307, 1.755),
        (0.713, 1.784),
        (1.076, 1.895),
        (1.506, 2.106),
        (1.856, 2.358),
        (2.439, 2.778),
        (3.23, 3.351),
        (3.801, 3.763),
        (4.211, 4.056),
        (4.377, 4.338),
        (4.474, 4.831),
    ]
    second_pressings(tank, lid, base)
    winter_film(root, lid, base)
    rig = node("proof-equipment", root)
    winter_guys(rig)
    winter_valves(rig)
