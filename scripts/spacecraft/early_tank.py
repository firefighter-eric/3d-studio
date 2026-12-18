"""Shared workshop details from the spring 2020 Starship tank-section photos."""

finishes.update(
    {
        "thermal-pad": ("e0ded7", 0.09, 0.66),
        "test-ceramic": ("373737", 0.11, 0.69),
        "test-carbon": ("222222", 0.14, 0.648),
        "witness": ("d85863", 0.08, 0.52),
        "mill-steel": ("c9c7bf", 0.817, 0.25),
        "sheen-steel": ("cacac5", 0.852, 0.227),
        "tinted-steel": ("c1c1bd", 0.825, 0.251),
        "scorched": ("999c9b", 0.48, 0.384),
        "engine-alloy": ("757975", 0.608, 0.375),
        "titanium": ("9a9d9c", 0.653, 0.34),
        "annealed": ("bfbcbc", 0.86, 0.245),
    }
)


def plate_welds(parent, lo=0, count=15):
    # The tacks follow alternating upright seams and bands of spot welds.
    s = skin()
    for i in range(count):
        z = lo + 1.825 * i
        a = 0.119 if i % 2 == 0 else -0.397
        for b in (a, a + pi):
            band(s, "weld", 4.513, z + 0.916, 1.806, 3, (b - 0.0014, b + 0.0014))
            for sign in (-1, 1):
                for k in range(18):
                    bolt(s, "weld", b + sign * 0.015, 4.484, z + 0.067 + k * 0.099, 0.012, 0.036)
        if i in (2, 5, 9, 12):
            ring(s, "weld", 4.507, z, 0.016, 160, 7)
            ring(s, "annealed", 4.504, z + 0.091, 0.023, 160, 7)
    finish(s, "upright-welds", parent)


def early_cap(parent, z, cap=1.175):
    # Outer shoulder, narrower raised cap, rolled lip and radial joining seams.
    s = skin()
    turn(
        s,
        "mill-steel",
        [(4.477, z - 0.082), (4.494, z - 0.029), (4.463, z + 0.018), (4.379, z + 0.04), (4.333, z - 0.029)],
        180,
    )
    for j in range(24):
        a = j * tau / 24
        sector = (a, a + tau / 24)
        turn(
            s,
            "annealed" if j % 3 else "brushed-steel",
            [(4.437, z - 0.039), (3.831, z + 0.038), (2.982, z + 0.139), (2.098, z + 0.265)],
            10,
            arc=sector,
        )
        tube(
            s,
            "weld",
            [
                radial(a, r, z + h)
                for r, h in [(4.451, -0.003), (3.788, 0.066), (2.93, 0.157), (2.081, 0.281)]
            ],
            0.011,
            7,
        )
    for r, h in ((4.042, 0.03), (2.912, 0.161), (2.096, 0.284)):
        ring(s, "weld", r, z + h, 0.018, 128, 8)
    for i in range(12):
        a = i * tau / 12
        turn(
            s,
            "brushed-steel" if i % 3 else "mill-steel",
            [(2.134 * cos(t), z + 0.242 + (cap - 0.286) * sin(t)) for t in circle(0, pi / 2, 22)],
            14,
            arc=(a, a + tau / 12),
        )
        tube(
            s,
            "weld",
            [radial(a, 2.134 * cos(t), z + 0.242 + (cap - 0.286) * sin(t)) for t in circle(0.015, 1.436, 26)],
            0.012,
            7,
        )
    drum(s, "bell-alloy", 0.363, z + cap - 0.111, z + cap, 60, bevel=0.012)
    ring(s, "steel", 0.276, z + cap - 0.008, 0.012, 60)
    for j in range(12):
        drum(s, "titanium", 0.029, z + cap - 0.009, z + cap + 0.016, 6, radial(tau * j / 12, 0.225, 0))
    for j in range(6):
        a = -0.732 + j * tau / 6
        plate(s, "steel", a, 4.168, z + 0.037, 0.571, 0.142, 0.48, 0.022)
        for d in (-1, 1):
            rod(
                s, "rim", radial(a, 4.252, z + 0.061, 0.18 * d), radial(a, 4.345, z + 0.239, 0.106 * d), 0.032
            )
            bolt(s, "weld", a, 4.46, z - 0.155, 0.051, 0.051, d * 0.164, 10)
        axle(s, a, 4.345, z + 0.215, 0.274, 0.063)
        plate(s, "steel", a, 4.426, z - 0.062, 0.391, 0.289, 0.147, 0.017)
    finish(s, "segmented-cap", parent)


def foot_2020(s):
    # An early, folded leg. Straight folded strut, open rectangular mount and diagonal webs.
    plate(s, "titanium", 0, 4.213, 0.412, 0.682, 0.567, 0.416, 0.017)
    for dx in (-0.22, 0.22):
        brace(s, "brushed-steel", radial(0, 4.274, 0.263, dx), radial(0, 3.655, 0.719, dx), 0.087, 0.212, 0)
        brace(s, "titanium", radial(0, 4.277, 0.926, dx), radial(0, 3.669, 0.741, dx), 0.073, 0.146)
        plate(s, "mill-steel", 0, 4.082, 0.644, 0.079, 0.841, 0.075, 0.009, dx)
    axle(s, 0, 3.712, 0.711, 0.633, 0.199)
    for z, r, key, h in (
        (0.719, 0.21, "steel", 0.532),
        (1.25, 0.248, "rim", 0.144),
        (1.361, 0.203, "mill-steel", 0.346),
        (1.703, 0.231, "weld", 0.153),
        (1.85, 0.165, "steel", 0.245),
        (2.087, 0.141, "engine-alloy", 0.196),
    ):
        drum(s, key, r, z, z + h, 40, (0, -3.712, 0), 0.011)
    for j in range(12):
        a = tau * j / 12
        rod(
            s,
            "brushed-steel",
            (sin(a) * 0.197, -3.712 + 0.197 * cos(a), 1.257),
            (sin(a) * 0.197, -3.712 + 0.197 * cos(a), 1.747),
            0.018,
            8,
        )
    plate(s, "engine-alloy", 0, 3.712, 2.25, 0.561, 0.105, 0.561, 0.026)
    plate(s, "brushed-steel", 0, 3.712, 2.321, 0.592, 0.083, 0.593, 0.009)
    for d in (-1, 1):
        for x in (-0.245, 0.245):
            drum(s, "titanium", 0.026, 2.36, 2.38, 6, (x, -3.712 + d * 0.241, 0))
        brace(s, "bell-alloy", (d * 0.253, -3.712, 2.24), (0, -3.712, 1.87), 0.034, 0.171)
    for dx in (-0.195, 0.195):
        for r in (3.498, 3.926):
            rod(s, "rim", (dx, -r, 0.213), (dx, -r, 0.646), 0.035, 7)
        brace(s, "steel", (dx, -3.49, 0.192), (dx, -3.93, 0.192), 0.049, 0.062)
    for r in (3.492, 3.933):
        brace(s, "steel", (-0.23, -r, 0.192), (0.23, -r, 0.192), 0.054, 0.056)
    for d in (-1, 1):
        brace(s, "mill-steel", (d * 0.195, -3.512, 0.192), (-d * 0.195, -3.921, 0.192), 0.029, 0.043)
    return s


def reclaimed_skirt(parent, refitted=True):
    legs = node("early-skirt", parent)
    leg = finish(foot_2020(skin()), "folded-foot-1", legs, az=0.143)
    for i in range(1, 6):
        linked(leg, legs, "folded-foot-" + str(i + 1)).rotation_euler.z = 0.143 + i * tau / 6
    edge = node("skirt-marks", parent)
    s = skin()
    for k in range(14):
        a = k * tau / 168
        for base, n in ((0.124, 3), (1.412, 5), (2.921, 9), (5.826, 6)):
            for j in range(n):
                bolt(s, "weld", a, 4.49, base + 0.074 * j, 0.011, 0.026)
        if refitted and k % 4 == 0:
            plate(s, "red", a, 4.514, 3.351, 0.092, 0.064, 0.006)
            plate(s, "enamel", a, 4.521, 3.351, 0.05, 0.037, 0.009)
    head = finish(s, "witness-line-1", edge)
    for j in range(1, 12):
        linked(head, edge, "witness-line-" + str(j + 1)).rotation_euler.z = j * tau / 12
    if not refitted:
        return
    s = skin()
    for a in (-1.459, 1.385):
        plate(s, "brushed-steel", a, 4.562, 2.562, 0.744, 1.333, 0.237, 0.047)
        for x in (-0.19, 0.19):
            plate(s, "ivory", a, 4.694, 2.563, 0.341, 1.257, 0.052, 0.012, x)
            for z in (2.109, 2.987):
                bolt(s, "weld", a, 4.688, z, 0.032, 0.067, x, 8)
    finish(s, "service-blocks", parent)
