def payload_test(root):
    base = node("s242-aft", root)
    bay = node("s242-bay", root, spreadX=0.0, spreadZ=2.643)
    cap = node("s242-cap", root, spreadX=0.0, spreadZ=5.286)
    s242_sockets(cap)
    s242_petals(cap)
    s242_carriage(bay)
    s242_gate(bay)
    s242_barrel(base, True)
    s242_barrel(bay, False)


def s242_gate(parent):
    # Lay the long cutout out on the sheet *before* rolling. Its straight
    # half-span and end radius give a 7.34 m chord on the 9 m cylinder.
    s = skin()
    reach = 3.8725
    theta = reach / 4.5
    z0 = 4.72
    t0, t1 = 3.658, 5.484
    curve = circle(-pi / 2, pi / 2, 40)

    def edge(r, margin):
        width = 0.416 + margin
        result = []
        for d in (1, -1):
            for t in curve:
                result.append(radial(d * (reach + width * cos(t)) / 4.5, r, z0 + d * width * sin(t)))
            for t in circle(theta, -theta, 128)[1:-1]:
                result.append(radial(d * t, r, z0 + d * width))
        return result

    for key, r, sign in (("tt14-bright", 4.5, 1), ("tt14-inner", 4.476, -1)):
        start = len(s["v"])
        for span in ((t0, z0 - 0.416), (z0 + 0.416, t1)):
            turn(s, key, [(r, z) for z in span[::sign]], 128, arc=(-theta, theta))
        right = theta + 0.24
        turn(s, key, [(r, z) for z in (t0, t1)[::sign]], 292, arc=(right, tau - right))
        for d in (1, -1):
            rows = []
            for t in curve:
                a = theta + 0.416 * cos(t) / 4.5
                rows.append([radial(d * u, r, z0 + 0.416 * sin(t)) for u in circle(a, right, 22)])
            for h, position in ((t0, 0), (t1, len(rows) + 1)):
                rows.insert(position, [radial(d * u, r, h) for u in circle(theta, right, 22)])
            loft(s, key, rows[:: d * sign], closed=False)
        s.setdefault("cylinder", []).append((start, len(s["v"]), sign))
    loft(s, "test-weld", [edge(4.475, 0.009), edge(4.478, 0.002), edge(4.514, 0), edge(4.52, 0.004)])
    # Doubler along the straight run, two deeper reinforcing steps at the ends.
    loft(
        s,
        "tt14-abraded",
        [edge(4.498, 0.166), edge(4.51, 0.166), edge(4.512, 0.034), edge(4.526, 0.014), edge(4.521, 0.003)],
    )
    loft(s, "s242-oxide", [edge(4.513, 0.03), edge(4.514, 0.016)])
    for d in (1, -1):

        def shoulder(r, w):
            shape = [(3.319, -0.416 - w), (reach - 0.334, -0.416 - w)]
            shape.extend((reach + (0.416 + w) * cos(t), (0.416 + w) * sin(t)) for t in curve)
            shape.extend(((reach - 0.334, 0.416 + w), (3.319, 0.416 + w)))
            return [radial(d * x / 4.5, r, z0 + d * h) for x, h in shape]

        for i in range(2):
            w = 0.352 - i * 0.094
            r = 4.513 + i * 0.009
            loft(
                s,
                "s242-grey" if not i else "tt14-abraded",
                [shoulder(r - 0.021, w), shoulder(r, w), shoulder(r, 0.032), shoulder(r - 0.009, 0.031)],
                closed=False,
            )
        for t in circle(-1.46, 1.46, 22):
            a = d * (reach + 0.664 * cos(t)) / 4.5
            bolt(s, "test-tack", a, 4.517, z0 + 0.664 * sin(t), 0.014, 0.017, n=8)
        for i in range(9):
            plate(s, "test-weld", d * 1.07, 4.512, z0 + 0.141 * (i - 4), 0.226, 0.018, 0.014, 0.005)
            for z in (4.089, 5.338):
                plate(s, "test-tack", d * (0.788 + i * 0.0171), 4.533, z, 0.019, 0.141, 0.008, 0.003)
    finish_plate = finish(s, "s242-reveals", parent)
    smooth_course(finish_plate, s)

    s = skin()
    for d in (-1, 1):
        a = d * 24.22 * pi / 180
        plate(s, "s242-rail", a, 4.601, z0, 0.083, 1.758, 0.087, 0.009)
        plate(s, "engine-alloy", a, 4.648, z0, 0.024, 1.715, 0.02, 0.006)
        for h in (3.877, 5.56):
            plate(s, "test-weld", a, 4.543, h, 0.186, 0.214, 0.085, 0.011)
            for x in (-0.059, 0.059):
                bolt(s, "titanium", a, 4.576, h, 0.024, 0.066, x)
            axle(s, a, 4.604, h, 0.149, 0.033)
    finish(s, "s242-stays", parent)
    # Linked rows of spot welds on the upper and lower running edges.
    s = skin()
    for i in range(8):
        a = (i + 0.5) * theta / 80
        for d in (-1, 1):
            bolt(s, "s242-oxide", a, 4.51, z0 + d * 0.456, 0.011, 0.014, n=8)
            bolt(s, "test-weld", a, 4.497, z0 + d * 0.603, 0.013, 0.013, n=8)
    seed = finish(s, "s242-sill-1", parent, az=-theta)
    for i in range(1, 20):
        linked(seed, parent, "s242-sill-" + str(i + 1)).rotation_euler.z = -theta + i * theta / 10


def s242_stringers(parent, kind):
    # Follow the observed pitch of the paired weld tracks. No ribs across
    # the cargo slot. Shorten the nearest pair at the lower access cover.
    group = node("s242-" + kind + "-channels", parent)
    templates = {}
    for i in range(96):
        a = tau * (i + 0.5) / 96
        cut = abs(a - 116 * pi / 180) < 0.129 if kind == "aft" else min(a, tau - a) < 1.02
        tag = "s242-" + kind + "-rib-" + str(i + 1)
        if cut in templates:
            linked(templates[cut], group, tag).rotation_euler.z = a
            continue
        if kind == "aft":
            segments = [(0.034, 0.371), (1.482, 1.805)] if cut else [(0.035, 1.803)]
        else:
            segments = [(1.865, 4.094), (5.354, 10.931)] if cut else [(1.865, 10.931)]
        s = skin()
        for lo, hi in segments:
            z = (lo + hi) / 2
            for x in (-0.091, 0.091):
                plate(s, "s242-rail", 0, 4.431, z, 0.017, hi - lo, 0.106, 0.003, x)
                plate(s, "tt14-inner", 0, 4.469, z, 0.059, hi - lo, 0.019, 0.003, x)
                for k in range(int((hi - lo - 0.028) / 0.09)):
                    h = lo + 0.046 + 0.09 * k
                    bolt(s, "test-tack", 0, 4.492, h, 0.013, 0.018, x, n=6)
            plate(s, "s242-grey", 0, 4.374, z, 0.211, hi - lo, 0.027, 0.004)
            for j in range(int((hi - lo) / 0.431)):
                h = lo + 0.198 + 0.431 * j
                plate(s, "engine-alloy", 0, 4.357, h, 0.142, 0.104, 0.019, 0.008)
                for x in (-0.039, 0, 0.039):
                    if j % 2 == 0:
                        bolt(s, "test-tack", 0, 4.493, h, 0.014, 0.024, x)
        templates[cut] = finish(s, tag, group, az=a)


def s242_barrel(parent, aft):
    s = skin()
    hole = 116 * pi / 180
    for i in [0] if aft else [1, 3, 4, 5]:
        pierced_course(
            s,
            ["tt14-cold", "tt14-bright", "tt14-finish"][i % 3],
            i * 1.829,
            (i + 1) * 1.829 - 0.003,
            [(hole, 0.925, 0.45, 0.45, False)] if aft else [],
        )
    name = "s242-aft" if aft else "s242-bay"
    stock = finish(s, name + "-steel", parent)
    smooth_course(stock, s)
    s = skin()
    for i in [0] if aft else range(1, 6):
        a = (i * 1.692 + 1.893) % tau if i != 2 else 1.59
        z = i * 1.829
        band(s, "test-weld", 4.502, z + 0.917, 1.816, 2, (a - 0.002, a + 0.002))
        ring(s, "test-weld", 4.494, z + 1.815, 0.012, 256)
        band(s, "tt14-abraded", 4.505, z + 1.784, 0.023, 256)
        for k in range(9):
            bolt(s, "test-tack", a, 4.497, z + 0.093 + 0.204 * k, 0.019, 0.018, 0.054)
    for key, z, d in (("test-weld", 0 if aft else 1.829, 1), ("tt14-hem", 1.826 if aft else 10.971, -1)):
        turn(
            s,
            key,
            [(4.493, z), (4.475, z), (4.401, z + 0.018 * d), (4.401, z + 0.05 * d), (4.477, z + 0.042 * d)][
                ::-d
            ],
            240,
            smooth=False,
        )
    finish(s, name + "-join", parent)
    s242_stringers(parent, "aft" if aft else "bay")
    if aft:
        s = skin()
        turn(s, "test-shade", [(4.488, 0.032), (4.52, 0.034), (4.517, 0.062), (4.492, 0.072)], 240)
        for r, w, d, mat in (
            (4.268, 0.506, 0.29, "s242-grey"),
            (4.523, 0.423, 0.04, "test-rolled"),
            (4.553, 0.381, 0.009, "carbon-satin"),
            (4.56, 0.297, 0.022, "tt14-hem"),
            (4.577, 0.274, 0.015, "seal"),
            (4.585, 0.24, 0.011, "carbon-satin"),
        ):
            bolt(s, mat, hole, r, 0.925, w, d, n=96)
        for j in range(24):
            a = j * tau / 24
            bolt(s, "titanium", hole, 4.557, 0.925 + 0.392 * sin(a), 0.015, 0.018, 0.392 * cos(a), n=6)
        bolt(s, "s242-rail", hole, 4.589, 0.925, 0.106, 0.052, n=48)
        bolt(s, "engine-alloy", hole, 4.633, 0.925, 0.075, 0.027, n=32)
        for j in range(3):
            t = j * tau / 3
            rod(
                s,
                "titanium",
                radial(hole, 4.635, 0.925),
                radial(hole, 4.619, 0.925 + 0.201 * sin(t), 0.201 * cos(t)),
                0.021,
            )
        finish(s, "s242-access", parent)
