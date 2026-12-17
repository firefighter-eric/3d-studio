"""Raptor family display engines. Distinct nozzle contours, two powerheads and external feed lines."""


def raptor(parent, vacuum=False):
    r = 1.18 if vacuum else 0.548
    length = 1.85 if vacuum else 1.29
    master = node("rvac" if vacuum else "raptor", parent)
    gimbal = node("engine-gimbal", master, (0, 0, length), articulation="gimbal")
    s = skin()
    rings = 88 if vacuum else 64

    def contour(t):
        return 0.158 + (r - 0.158) * (1 - t) * (0.94 * t + 1)

    lip = 0.017
    profile = [(contour(t), length * (t - 1)) for t in circle(0, 1, 26)]
    turn(s, "engine-alloy", profile, rings)
    turn(s, "heat", [(x - lip * 0.86, y) for x, y in profile[::-1]], rings)
    turn(
        s,
        "steel",
        [(r - lip, -length + 0.055), (r - lip, -length), (r, -length), (r + 0.003, -length + 0.027)],
        rings,
    )
    ring(s, "rim", r - 0.008, -length + 0.015, 0.012, rings, 8)
    drum(s, "shadow", 0.152, -0.012, 0.005, 48)
    for k, t in enumerate(
        (0.081, 0.39, 0.61, 0.78, 0.91, 0.981) if vacuum else (0.128, 0.54, 0.761, 0.86, 0.97)
    ):
        ring(
            s,
            "steel" if k % 2 else "bell-alloy",
            contour(t),
            length * (t - 1),
            0.015 if t < 0.87 else 0.023,
            64,
            6,
        )
    for k in range(16 if vacuum else 12):
        a = tau * k / (16 if vacuum else 12)
        tube(
            s,
            "bell-alloy",
            [radial(a, contour(t) + 0.004, length * (t - 1)) for t in circle(0.076, 0.886, 10)],
            0.0065,
            6,
        )
    for k in range(6):
        t = 0.816 + k * 0.025
        ring(s, "engine-alloy", contour(t) - lip * 0.87, length * (t - 1), 0.004, 48, 6)
    finish(s, "vacuum-extension" if vacuum else "sea-level-nozzle", gimbal)
    s = skin()
    scale = (2.9 - length) / 1.61
    turn(
        s,
        "bell-alloy",
        [
            (0.16, -0.025),
            (0.162, 0.07),
            (0.23, 0.168),
            (0.217, 0.286),
            (0.174, 0.297),
            (0.174, 1.23),
            (0.112, 1.34),
            (0.112, 1.595),
        ],
        48,
    )
    for j, z in enumerate((0.04, 0.266, 0.51, 0.565, 0.89, 1.16, 1.21, 1.38, 1.51)):
        ring(s, "titanium" if j % 3 else "steel", 0.207 if z < 1.3 else 0.119, z, 0.027, 36, 8)
    for i in range(16):
        a = tau * i / 16
        rod(s, "steel", radial(a, 0.198, 1.207), radial(a, 0.198, 1.31), 0.015, 6)
    for d in (-1, 1):
        x = 0.305 * d
        z = 0.71 if d < 0 else 0.884
        at = (x, 0.016, z)
        turn(
            s,
            "titanium",
            [
                (0.012, -0.23),
                (0.112, -0.14),
                (0.136, -0.096),
                (0.14, 0.023),
                (0.187, 0.053),
                (0.187, 0.145),
                (0.144, 0.17),
                (0.144, 0.286),
                (0.096, 0.317),
                (0.096, 0.381),
                (0.028, 0.381),
            ],
            32,
            at,
        )
        for offset, size in ((-0.065, 0.146), (0.096, 0.193), (0.246, 0.145), (0.347, 0.098)):
            ring(s, "steel", size, offset, 0.014, 32, 6, at)
        pipe(
            s,
            "bell-alloy",
            [
                (x, 0.02, z - 0.166),
                (x, -0.185, z - 0.235),
                (x * 0.86, -0.25, 0.175),
                (0.102 * d, -0.175, 0.029),
            ],
            0.069,
            12,
        )
        pipe(
            s,
            "rim",
            [(x, 0.02, z + 0.355), (x, -0.115, z + 0.44), (x * 0.56, -0.21, 1.3), (0, -0.09, 1.383)],
            0.043,
            12,
        )
        for j in range(4):
            t = 0.02 * j
            pipe(
                s,
                "brass" if j == 2 else "engine-alloy",
                [
                    (x, 0.16, z + 0.034),
                    (x * 0.81, 0.272, 0.58 + t),
                    (d * (0.156 + t), 0.216 + t, 0.268),
                    (d * 0.218, 0.162, -0.16),
                ],
                0.009,
                6,
            )
        box(s, "titanium", (0.242 * d, -0.227, 1.091), (0.145, 0.106, 0.17), bevel=0.022)
        rod(s, "engine-alloy", (d * 0.23, -0.135, -0.06), (d * 0.375, -0.111, 0.424), 0.032, 12)
        rod(s, "steel", (d * 0.375, -0.111, 0.424), (d * 0.437, -0.099, 0.648), 0.022, 12)
    for a in (0, pi):
        pipe(
            s,
            "titanium",
            [
                radial(a, 0.157, 1.1),
                radial(a, 0.289, 0.885),
                radial(a, 0.328, 0.476),
                radial(a, 0.276, 0.137),
                radial(a, 0.166, 0),
            ],
            0.054,
            14,
        )
    body = finish(s, "dual-powerhead", gimbal)
    body.scale.z = scale
    return master


def super_heavy_engines(parent):
    layout = []
    for count, radius, phase in ((20, 3.78, 0), (10, 2.22, 0.5), (3, 0.76, 0)):
        for i in range(count):
            a = tau * (i + phase) / count
            layout.append((radial(a, radius, 0), a))
    motors(parent, "raptor-booster", layout, raptor(parent))


def ship_engines(parent):
    for name, radius, offset in (("raptor-ship", 1.09, 0), ("rvac-ship", 2.98, 0.5)):
        layout = []
        for i in range(3):
            a = tau * (i + offset) / 3
            layout.append((radial(a, radius, 0.118), a))
        motors(parent, name, layout, raptor(parent, name == "rvac-ship"))
