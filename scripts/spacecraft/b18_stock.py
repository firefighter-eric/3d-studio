"""Visible shell, closures and welded channels shared by the two V3 test articles."""

finishes.update(
    {
        "b18-crown": ("bbbbba", 0.843, 0.254),
        "b18-iris": ("595b5f", 0.72, 0.415),
        "b18-weld": ("847668", 0.755, 0.375),
        "b18-doubler": ("c9c4b9", 0.786, 0.426),
        "b18-hot": ("9f9287", 0.739, 0.403),
        "b18-stamp": ("625e58", 0.635, 0.433),
        "b18-pad": ("272b2f", 0.61, 0.394),
        "b18-oxide": ("262320", 0.642, 0.395),
        "b18-side": ("485056", 0.767, 0.371),
        "b18-strap": ("2158a9", 0.303, 0.379),
        "b18-shadow": ("0f1217", 0.216, 0.813),
        "b18-safety": ("be3926", 0.126, 0.381),
        "b18-milled": ("aaa99f", 0.724, 0.336),
    }
)


def b18_repeat(s, owner, label, n, phase=0):
    group = node(label, owner)
    master = finish(s, label + "-1", group, az=phase)
    for i in range(1, n):
        linked(master, group, label + "-" + str(i + 1)).rotation_euler.z = phase + i * tau / n
    return group


def b18_hats(parent, label, n, base, top):
    # The end of each channel floats over a flared tab at the barrel joint.
    s = skin()
    half = [
        (-0.093, 0),
        (-0.074, 0.003),
        (-0.067, 0.01),
        (-0.062, 0.024),
        (-0.049, 0.085),
        (-0.042, 0.097),
        (-0.032, 0.103),
        (-0.022, 0.104),
    ]
    profile = half + [(-x, r) for x, r in half[::-1]]
    for d in (-1, 1):
        rows = []
        for h in (base, base + 0.173, (base + top) * 0.5, top - 0.133, top):
            row = []
            for x, r in profile:
                dy = r * (0.931 if h == base else 1)
                z = h + (0.813 * r if h == base else (-0.568 * r if h == top else 0))
                row.append((x * (1 + 0.011 * d), -4.503 - dy - d * 0.0027, z))
            rows.append(row)
        loft(s, "b18-crown" if d > 0 else "tt14-inner", rows[::d], closed=False)
        if d < 0:
            inside = rows
        else:
            for i in (0, -1):
                loft(s, "b18-milled", [inside[i], rows[i]][:: 1 + 2 * i], closed=False)
    for d in (-1, 1):
        for i in range(round((top - base) / 0.081)):
            bolt(s, "b18-hot", 0, 4.497, base + 0.037 + 0.081 * i, 0.009, 0.012, 0.084 * d, 6)
    for h in (base, top):
        plate(s, "b18-weld", 0, 4.512, h, 0.078, 0.087, 0.018, 0.005)
        bolt(s, "b18-pad", 0, 4.513, h, 0.021, 0.026, n=8)
    b18_repeat(s, parent, label, n, tau / (2 * n))


def b18_dome(parent, label, z, depth, front, cap, inner="b18-shadow"):
    # Shallow heads are estimated from the visible shoulder. Keep the
    # underside of the closure dark inside the enclosed barrel.
    head = node(label, parent, (0, 0, z))
    if not front:
        head.rotation_euler.x = pi
    s = skin()
    profile = [
        (4.48, 0),
        (4.391, 0.154),
        (4.198, 0.328),
        (3.956, 0.461),
        (3.718, 0.563),
        (3.23, 0.71),
        (2.781, 0.828),
        (2.316, 0.901),
        (1.67, 0.955),
        (1.167, 0.978),
        (0.705, 1),
    ]
    p = [(r, h * depth) for r, h in profile if r > cap + 0.084] + [(cap, depth)]
    for i in range(len(p) - 1):
        turn(s, ("tt14-finish", "test-alloy", "b18-crown")[i % 3], p[i : i + 2], 192)
    turn(
        s,
        inner,
        [(0, depth - 0.05)] + [(r - 0.037, h - 0.052) for r, h in p[::-1]] + [(4.478, -0.054)],
        192,
    )
    for r, h in p[::3]:
        ring(s, "b18-weld", r - 0.009, h, 0.022, 192, 7)
        ring(s, "b18-doubler", r - 0.022, h + 0.014, 0.012, 184, 6)
    ring(s, "b18-stamp", cap, depth, 0.027, 167, 8)
    finish(s, label + "-shoulder", head)
    s = skin()
    for side in (-1, 1):
        tube(s, "test-weld", [radial(0.057 * side, r + 0.004, h + 0.007) for r, h in p[:4]], 0.013, 8)
    tube(s, "b18-hot", [radial(0, r + 0.001, h + 0.006) for r, h in p[3:]], 0.01, 8)
    b18_repeat(s, head, label + "-gores", 16)
    s = skin()
    turn(
        s,
        "b18-doubler",
        [
            (cap + 0.108, depth - 0.048),
            (cap + 0.059, depth + 0.021),
            (cap + 0.052, depth + 0.077),
            (cap + 0.019, depth + 0.099),
            (cap - 0.068, depth + 0.099),
            (cap - 0.124, depth + 0.063),
        ],
        152,
    )
    drum(s, "b18-iris", cap - 0.08, depth - 0.005, depth + 0.064, 160, bevel=0.012)
    count = 48 if cap < 1 else 96
    for j in range(count):
        drum(s, "b18-side", 0.018, depth + 0.092, depth + 0.121, 6, radial(j * tau / count, cap - 0.024, 0))
    finish(s, label + "-plate", head)
    return head


def b18_joints(s, h, i):
    ring(s, "test-weld", 4.493, h, 0.018, 240)
    ring(s, "test-alloy", 4.492, h + 0.017, 0.013, 244, 6)
    angle = (-0.57, 0.141, 1.321, -1.115, 0.221)[i % 5]
    band(s, "test-weld", 4.504, h - 0.914, 1.825, 2, (angle - 0.002, angle + 0.002))
    for d in (-1, 1):
        for k in range(24):
            bolt(s, "b18-weld", angle, 4.494, h - 0.048 - 0.074 * k, 0.011, 0.014, d * 0.041, 6)


def b18_witness(s, a, lo, hi):
    for j in range(round((hi - lo) / 0.078)):
        z = lo + 0.038 + j * 0.078
        k = "b18-weld" if j % 4 else "b18-hot"
        for d in (-1, 1):
            bolt(s, k, a, 4.491, z, 0.012 if j % 5 else 0.016, 0.014, d * 0.093, 6)


def b18_reinforce(s, a, h, radius, rows):
    for i in range(rows):
        r = radius + 0.066 * i
        n = round(tau * r / 0.105)
        for j in range(n):
            t = tau * (j + 0.19 * i) / n
            k = max(abs(cos(t)), abs(sin(t)))
            span = r / (0.851 + 0.149 * k if i < rows - 1 else 0.065 + 0.935 * k)
            u = a + cos(t) * span / 4.5
            plate(
                s,
                "b18-hot" if i % 2 else "b18-stamp",
                u,
                4.504,
                h + span * sin(t),
                0.076,
                0.031,
                0.017,
                0.006,
            )
