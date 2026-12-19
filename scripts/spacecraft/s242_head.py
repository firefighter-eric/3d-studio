"""Sleeved upper course and four lifting eyes on S24.2, 2023 assembly campaign."""

finishes.update(
    {
        "s242-plate": ("875d47", 0.686, 0.457),
        "s242-washer": ("c1af96", 0.794, 0.281),
        "s242-grey": ("979694", 0.813, 0.314),
        "s242-oxide": ("514439", 0.644, 0.37),
        "s242-rail": ("9c9c9d", 0.808, 0.328),
    }
)


def s242_petals(parent):
    s = skin()

    def profile(t):
        return 0.846 + 3.277 * sin(t), 12.763 + 1.244 * cos(t) ** 1.36

    # Eighteen tapered gores. The cap is a separate pressed disk with a narrow lap.
    path = [profile(t) for t in circle(pi / 2, 0, 32)]
    phase = 0.112
    for i, key in enumerate(("tt14-bright", "tt14-finish", "test-alloy")):
        a = phase + i * tau / 18
        turn(s, key, path, 20, arc=(a, a + tau / 18))
        turn(s, "tt14-inner", [(r, z - 0.032) for r, z in path[::-1]], 16, arc=(a, a + tau / 18))
        tube(s, "test-weld", [radial(a, r, z) for r, z in path], 0.019, 10)
        tube(s, "s242-grey", [radial(a, r, z - 0.032) for r, z in path], 0.012, 8)
    part = finish(s, "s242-petal-sector-1", parent)
    for i in range(1, 6):
        linked(part, parent, "s242-petal-sector-" + str(i + 1)).rotation_euler.z = i * tau / 6
    s = skin()
    turn(
        s,
        "test-rolled",
        [
            (0.87, 13.963),
            (0.89, 13.995),
            (0.858, 14.009),
            (0.8, 14.016),
            (0.744, 14.029),
            (0.617, 14.038),
            (0.357, 14.044),
            (0, 14.049),
        ],
        144,
    )
    turn(s, "s242-grey", [(0, 13.998), (0.653, 13.991), (0.793, 13.975), (0.887, 13.947)], 144)
    ring(s, "test-tack", 0.862, 14.01, 0.012, 128)
    ring(s, "tt14-abraded", 0.83, 14.016, 0.006, 128)
    ring(s, "s242-rail", 0.839, 13.952, 0.027, 128)
    turn(
        s,
        "s242-plate",
        [
            (4.1, 12.706),
            (4.514, 12.706),
            (4.584, 12.732),
            (4.596, 12.78),
            (4.59, 12.805),
            (4.153, 12.805),
            (4.112, 12.788),
            (4.1, 12.706),
        ],
        288,
        smooth=False,
    )
    ring(s, "s242-oxide", 4.13, 12.796, 0.023, 240)
    ring(s, "s242-washer", 4.577, 12.803, 0.008, 240)
    finish(s, "s242-crown", parent)

    lugs = node("s242-lugs", parent)
    s = skin()

    def tab(outer, r, h):
        row = []
        for t in circle(0, tau, 64)[:-1]:
            ct, st = cos(t), sin(t)
            c = max(abs(ct), abs(st))
            x, y = (0.184 * ct / c, 0.189 * st / c) if outer else (r * ct, r * st)
            if outer and st > 0.015:
                y *= 2.14
                x *= 1.404
            row.append((x, y - 4.748, h))
        return row

    loft(
        s,
        "s242-plate",
        [
            tab(True, 0, 12.715),
            tab(True, 0, 12.814),
            tab(False, 0.101, 12.814),
            tab(False, 0.101, 12.715),
            tab(True, 0, 12.715),
        ],
        smooth=False,
    )
    turn(
        s,
        "s242-washer",
        [
            (0.146, 12.811),
            (0.142, 12.834),
            (0.136, 12.84),
            (0.092, 12.84),
            (0.086, 12.828),
            (0.086, 12.713),
            (0.106, 12.71),
            (0.109, 12.716),
        ],
        64,
        at=(0, -4.748, 0),
    )
    for x in (-0.153, 0.153):
        drum(s, "s242-oxide", 0.039, 12.806, 12.827, 32, (x, -4.476, 0))
        drum(s, "bell-alloy", 0.029, 12.823, 12.864, 6, (x, -4.476, 0))
    lug = finish(s, "s242-lug-1", lugs, az=-138 * pi / 180)
    for i, angle in enumerate((-78, -42, 78)):
        linked(lug, lugs, "s242-lug-" + str(i + 2)).rotation_euler.z = angle * pi / 180


def s242_sockets(parent):
    # Build one sector including both skins. Each flange looks through the real wall.
    sockets = node("s242-sockets", parent)
    s = skin()
    angles = circle(0, tau, 80)[:-1]
    z0 = 12.474

    def path(r, u):
        pts = []
        for t in angles:
            c, b = cos(t), sin(t)
            k = max(abs(c), abs(b))
            m = (1 - u) * 0.091
            pts.append(
                radial(
                    m * c / 4.5 + u * pi * c / (24 * k), r, z0 + m * b + u * b / k * (0.26 if b > 0 else 1.5)
                )
            )
        return pts

    for sign, r, key in ((1, 4.5, "tt14-cold"), (-1, 4.477, "tt14-inner")):
        first = len(s["v"])
        rows = [path(r, u) for u in circle(1, 0, 7)]
        loft(s, key, rows if sign == 1 else rows[::-1])
        s.setdefault("cylinder", []).append((first, len(s["v"]), sign))

    def face_at(r, radius):
        return [radial(0, r, z0 + radius * sin(t), radius * cos(t)) for t in angles]

    loft(s, "s242-rail", [path(4.5, 0), face_at(4.533, 0.116), face_at(4.547, 0.098), face_at(4.681, 0.098)])
    loft(
        s,
        "test-rolled",
        [
            face_at(r, radius)
            for r, radius in [
                (4.64, 0.098),
                (4.651, 0.12),
                (4.653, 0.143),
                (4.661, 0.148),
                (4.702, 0.148),
                (4.711, 0.143),
                (4.712, 0.088),
                (4.706, 0.083),
            ]
        ],
    )
    loft(s, "engine-alloy", [face_at(4.706, 0.083), face_at(4.488, 0.083), path(4.477, 0)])
    for j in range(10):
        t = tau * j / 10
        bolt(s, "engine-alloy", 0, 4.709, z0 + 0.12 * sin(t), 0.011, 0.009, 0.12 * cos(t), n=12)
        bolt(s, "bell-alloy", 0, 4.716, z0 + 0.12 * sin(t), 0.008, 0.008, 0.12 * cos(t))
    for j in range(5):
        t = tau * (j + 0.5) / 120
        drum(s, "s242-washer", 0.025, 12.8, 12.82, 12, radial(t, 4.417, 0))
        drum(s, "s242-oxide", 0.012, 12.818, 12.829, 6, radial(t, 4.417, 0))
    for a in (0.085, 0.177):
        for depth, w, d, key in (
            (4.508, 0.069, 0.026, "test-weld"),
            (4.562, 0.021, 0.094, "s242-grey"),
            (4.608, 0.061, 0.019, "s242-rail"),
        ):
            plate(s, key, a, depth, 11.985, w, 1.471, d, 0.003)
        for h in (11.293, 12.638):
            plate(s, "test-tack", a, 4.548, h, 0.048, 0.059, 0.115, 0.006)
            bolt(s, "engine-alloy", a, 4.588, h, 0.017, 0.038)
        for j in range(14):
            bolt(s, "test-tack", a, 4.497, 11.316 + j * 0.102, 0.01, 0.015, 0.054, n=8)
    plate(s, "tt14-inner", 0, 4.416, 11.661, 0.044, 1.367, 0.121, 0.009)
    plate(s, "s242-rail", 0, 4.349, 11.662, 0.104, 1.36, 0.026, 0.005)
    plate(s, "s242-grey", 0, 4.474, 11.109, 0.063, 0.174, 0.06, 0.009)
    for d in (-1, 1):
        brace(s, "test-weld", (0.05 * d, -4.35, 12.283), (0.205 * d, -4.115, 12.695), 0.057, 0.061)
    a0 = -5.78 * pi / 180
    sector = finish(s, "s242-socket-1", sockets, az=a0)
    smooth_course(sector, s)
    for i in range(1, 24):
        linked(sector, sockets, "s242-socket-" + str(i + 1)).rotation_euler.z = a0 + i * tau / 24
    s = skin()
    turn(s, "tt14-hem", [(4.477, 11.017), (4.477, 10.974), (4.5, 10.974), (4.5, 10.978)], 240)
    ring(s, "test-tack", 4.495, 10.985, 0.009, 240)
    finish(s, "s242-cap-weld", parent)
