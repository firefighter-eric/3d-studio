"""SN4. First static fire, with no mass simulator or ground equipment."""


def fourth_racks(parent):
    s = skin()
    # Three short vessels, a short pair and long pair, and two high on the reverse.
    for a, z, num, h, r in (
        (-1.643, 5.26, 1, 1.521, 0.213),
        (-1.643, 7.706, 1, 1.476, 0.209),
        (-1.643, 10.473, 1, 1.561, 0.212),
        (1.304, 5.392, 2, 1.547, 0.196),
        (1.292, 11.784, 2, 3.427, 0.245),
        (2.828, 25.572, 2, 2.708, 0.261),
    ):
        for j in range(num):
            dx = (j - 0.5 * (num - 1)) * (2 * r + 0.129)
            pods(s, a, z, h, r, dx)
            for d in (-1, 1):
                plate(s, "mill-steel", a, 4.601, z, 0.046, h + 0.354, 0.158, 0.011, dx + d * (r + 0.036))
                plate(
                    s,
                    "brushed-steel",
                    a,
                    4.679,
                    z + d * (h / 2 + 0.115),
                    2 * r + 0.221,
                    0.065,
                    0.457,
                    0.013,
                    dx,
                )
                for sign in (-1, 1):
                    bolt(s, "weld", a, 4.884, z + d * (h / 2 + 0.115), 0.026, 0.048, dx + sign * (r + 0.054))
            if a < 0 or a > 2:
                turn(s, "ivory", [(r + 0.004, -0.065), (r + 0.004, 0.066)], 44, radial(a, 4.508 + r, z, dx))
    for a, lo, top, x in (
        (-1.649, 4.03, 12.577, -0.39),
        (1.319, 3.571, 13.388, 0.721),
        (2.681, 0.129, 26.982, -0.369),
    ):
        for index in range(3):
            dx = x + 0.068 * index
            pipe(
                s,
                "engine-alloy" if index == 1 else "steel",
                [
                    radial(a, r, z, dx)
                    for r, z in ((4.36, lo), (4.594, lo + 0.148), (4.599, top - 0.239), (4.426, top))
                ],
                0.03,
            )
        for z in circle(lo + 0.251, top - 0.273, round(top - lo)):
            plate(s, "titanium", a, 4.524, z, 0.364, 0.054, 0.227, 0.008, x + 0.081)
            bolt(s, "rim", a, 4.624, z, 0.025, 0.034, x - 0.05)
    for z in (10.783, 15.126):
        tube(
            s,
            "ivory",
            [radial(2.677, 4.631, z + 0.441 * cos(t), 0.441 * sin(t)) for t in circle(0, tau, 56)],
            0.035,
            8,
        )
        for d in (-1, 1):
            bolt(s, "steel", 2.677, 4.381, z, 0.061, 0.295, 0.441 * d, n=18)
    for a in (2.442, -2.752):
        joint_cover(s, a, 0.544, 24.421, 0.206, 0.09)
        for z in (4.11, 12.849, 22.743):
            bolt(s, "mill-steel", a, 4.487, z, 0.133, 0.234, n=32)
            bolt(s, "engine-alloy", a, 4.708, z, 0.093, 0.033, n=32)
    finish(s, "bottle-racks", parent, vessels=9)


def bay_wiring(parent, a):
    s = skin()
    # Circular external bundles at the edge of the central mount and a second set in the skirt.
    for j in range(5):
        r = 2.196 + 0.062 * j
        ring(s, "steel" if j % 2 else "brushed-steel", r, 2.61 + 0.031 * (j % 2), 0.026, 146, 9)
    # Terminate both low runs at saddles either side of the six stowed feet.
    for j in range(6):
        a = 0.143 + j * tau / 6
        for z in (0.478, 0.92):
            tube(
                s,
                "bell-alloy",
                [radial(t, 4.229, z) for t in circle(a + 0.105, a + tau / 6 - 0.105, 32)],
                0.037,
                9,
            )
            for d in (-1, 1):
                plate(s, "titanium", a + d * 0.106, 4.279, z, 0.098, 0.121, 0.249, 0.012)
    for z in (1.988, 2.475, 3.099, 3.992):
        ring(s, "bell-alloy", 4.229, z, 0.037, 183, 7)
    for j in range(18):
        b = j * tau / 18
        plate(s, "titanium", b, 2.319, 2.585, 0.067, 0.063, 0.381, 0.01)
        rod(s, "steel", radial(b, 2.311, 2.612), radial(b, 2.428, 3.594), 0.022, 8)
        if j % 3 == 0:
            for k in range(3):
                dx = k * 0.042 + 0.042
                pipe(
                    s,
                    "ivory" if k else "steel",
                    [
                        radial(b, r, z, t + dx)
                        for r, z, t in (
                            (2.43, 2.64, 0),
                            (2.739, 2.631, 0.12),
                            (3.081, 2.903, 0.06),
                            (3.443, 2.964, 0.041),
                            (3.921, 2.688, 0.147),
                            (4.231, 2.681, 0.118),
                        )
                    ],
                    0.016,
                    8,
                )
            plate(s, "bell-alloy", b, 4.19, 2.793, 0.334, 0.499, 0.232, 0.041)
            for d in (-1, 1):
                bolt(s, "titanium", b + pi, -4.322, 2.795, 0.059, 0.322, d * 0.076, 12)
    for i in range(3):
        b = a + tau * i / 3
        at = radial(b, 0.92, 0)
        turn(
            s,
            "brushed-steel",
            [(0.213, 3.01), (0.214, 2.906), (0.255, 2.833), (0.354, 2.833), (0.372, 2.855), (0.377, 3.019)],
            48,
            at,
        )
        if i:
            drum(s, "engine-alloy", 0.214, 2.966, 3.014, 48, at)
        for j in range(12):
            t = j * tau / 12
            drum(s, "titanium", 0.024, 2.802, 2.851, 6, (at[0] + 0.303 * sin(t), at[1] - 0.303 * cos(t), 0))
        for d in (-1, 1):
            plate(s, "engine-alloy", b, 1.128, 2.989, 0.149, 0.149, 0.422, 0.061, d * 0.491)
    for d in (-1, 1):
        for j in range(6):
            offsets = (
                (0.924, 2.336, 0.296),
                (1.384, 2.661, 0.331),
                (1.719, 2.43, 0.438),
                (1.914, 2.499, 0.711),
                (2.208, 2.591, 0.248),
            )
            pipe(
                s,
                "bell-alloy" if j % 3 else "steel",
                [radial(a, r, z + 0.026 * j, d * (x + 0.018 * j)) for r, z, x in offsets],
                0.014,
                8,
            )
    finish(s, "triple-mount-and-looms", parent)


def sn4_clips(parent):
    # Scalloped cable saddles and braided wires are visible through the open skirt.
    s = skin()
    for j in range(3):
        a = j * tau / 12
        plate(s, "brushed-steel", a, 2.309, 2.578, 0.059, 0.071, 0.441, 0.009)
        for d in (-1, 1):
            drum(s, "weld", 0.028, 2.529, 2.588, 8, radial(a, 2.309 + d * 0.18, 0))
        for z in (0.511, 0.902, 1.941, 2.517, 3.16):
            plate(s, "rim", a, 4.274, z, 0.086, 0.144, 0.151, 0.009)
            bolt(s, "engine-alloy", a + pi, -4.197, z, 0.032, 0.04)
        for d in (-1, 1):
            pipe(
                s,
                "ivory" if j else "steel",
                [
                    radial(a, r, z, x + d * 0.045)
                    for r, z, x in (
                        (2.36, 2.648, 0.137),
                        (2.643, 2.32, 0.214),
                        (3.029, 2.36, 0.076),
                        (3.281, 2.832, 0.214),
                        (3.949, 2.202, 0.153),
                        (4.305, 2.465, 0.122),
                    )
                ],
                0.018,
                9,
            )
        plate(s, "mill-steel", a, 3.505, 3.876, 0.386, 0.242, 0.568, 0.03)
        for x in (-0.107, 0.107):
            drum(s, "steel", 0.078, 3.69, 3.784, 16, radial(a, 3.544, 0, x))
            pipe(
                s,
                "brushed-steel",
                [
                    radial(a, r, z, x)
                    for r, z in ((3.544, 3.731), (3.541, 3.317), (3.768, 3.129), (4.308, 3.213))
                ],
                0.029,
            )
        for r in (1.608, 1.743, 1.889):
            rod(s, "rim", radial(a, r, 3.201), radial(a, r, 3.319), 0.038, 10)
    for j in range(6):
        a = (j + 0.046) * tau / 24
        plate(s, "brushed-steel", a, 4.308, 0.137, 0.153, 0.175, 0.135, 0.008)
        for t in (-0.039, 0.039):
            bolt(s, "engine-alloy", a + pi, -4.253, 0.137, 0.024, 0.049, t)
    part = finish(s, "skirt-loom-1", parent)
    for j in range(1, 4):
        linked(part, parent, "skirt-loom-" + str(j + 1)).rotation_euler.z = j * pi / 2


def loom_connectors(parent):
    s = skin()
    for idx, a in enumerate((1.21, 1.638, 2.083, 2.476, -1.62, -0.87)):
        r = 2.783 if idx > 2 else 2.996
        z = 3.273 if idx > 2 else 3.122
        plate(s, "titanium", a, r, z + 0.172, 0.525, 0.43, 0.29, 0.03)
        for d in (-1, 1):
            for e in (-1, 1):
                rod(
                    s,
                    "brushed-steel",
                    radial(a, r + 0.147 * d, z + 0.41, 0.21 * e),
                    radial(a, r + 0.168 * d, z - 0.137, 0.21 * e),
                    0.022,
                    7,
                )
            brace(
                s,
                "brushed-steel",
                radial(a, r - 0.162, z - 0.133, 0.21 * d),
                radial(a, r + 0.162, z - 0.133, 0.21 * d),
                0.031,
                0.043,
                a,
            )
            brace(
                s,
                "rim",
                radial(a, r + 0.162 * d, z - 0.137, 0.21),
                radial(a, r + 0.162 * d, z - 0.137, -0.21),
                0.031,
                0.043,
                a,
            )
            rod(
                s,
                "steel",
                radial(a, r - 0.162, z - 0.137, d * 0.21),
                radial(a, r + 0.162, z - 0.137, -0.21 * d),
                0.012,
                7,
            )
        for t in range(5):
            x = -0.134 + 0.051 * t
            pipe(
                s,
                "ivory" if t == 0 else "brushed-steel",
                [
                    radial(a, q, v + t * 0.027, u + x)
                    for q, v, u in (
                        (r - 0.145, z + 0.136, 0),
                        (r - 0.36, z + 0.113, -0.196),
                        (r - 0.494, z - 0.321, -0.182),
                        (2.251, 2.729, -0.392),
                        (2.076, 2.737, -0.421),
                        (1.993, 3.422, -0.461),
                    )
                ],
                0.011,
            )
    for i, a in enumerate((-0.399, 0.239, -1.518, 1.976)):
        for c in range(4):
            t = 0.027 * c
            path = []
            for k in range(23):
                u = k / 22
                path.append(
                    radial(
                        a + 0.756 * u,
                        2.624 + 0.137 * cos(8 * u + i) + t,
                        2.577 + 0.163 * sin(4 * u + i) + 0.009 * c,
                    )
                )
            path.insert(0, radial(a, 2.32, 2.617))
            path.append(radial(a + 0.756, 2.33, 2.613))
            tube(s, "ivory" if c % 2 else "bell-alloy", path, 0.013, 7)
    finish(s, "junctions-and-looped-cables", parent)


def fourth_ship(root):
    parent = node("tank-section", root)
    body = skin()
    shell_sections(body, 0, 27.375, 15, dent=0.0084, polish=True)
    for a, z in ((-0.171, 22.387), (-0.523, 11.821), (0.081, 11.893), (2.139, 20.247), (0.012, 10.127)):
        plate(body, "witness", a, 4.514, z, 0.21, 0.136, 0.018)
        plate(body, "witness", a, 4.513, z - 0.127, 0.052, 0.137, 0.018)
    finish(body, "sn4-barrel", parent, ringCourses=15)
    trial_tiles(parent, "upper-coupon", -0.798, 20.821, [2, 3, 2], 0.316, False)
    for i, a in enumerate((-0.977, -0.651)):
        trial_tiles(parent, "lower-coupon-" + str(i + 1), a, 1.017, [2, 3, 2], 0.32, False)
    plate_welds(parent)
    early_cap(parent, 27.375)
    fourth_racks(parent)
    reclaimed_skirt(parent)
    test_bay(parent, [(-2.575, 0.92)], "sn4-raptor")
    bay_wiring(parent, -2.575)
    sn4_clips(parent)
    loom_connectors(parent)
