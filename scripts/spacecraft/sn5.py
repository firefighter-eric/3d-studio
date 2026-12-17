"""SN5 in the August 2020 hop. The weights, one off-axis bell and the six feet are visible."""


def pods(s, a, z, h, r, dx=0):
    at = radial(a, 4.508 + r, z, dx)
    profile = []
    for t in circle(-pi / 2, pi / 2, 22):
        y = (h / 2 - r) * (1 if t >= 0 else -1) + r * sin(t)
        profile.append((r * cos(t), y))
    turn(s, "carbon-satin", profile, 48, at)
    for d in (-1, 1):
        ring(s, "engine-alloy", r, d * h * 0.286, 0.033, 48, 8, at)
        ring(s, "rim", r, d * h * 0.297, 0.012, 48, 8, at)
        drum(s, "titanium", 0.076, d * h * 0.5 - 0.069, d * h * 0.5 + 0.079, 20, at)
        plate(s, "steel", a, 4.531, z + d * h * 0.292, r * 2 + 0.162, 0.139, 0.186, 0.024, dx)
        t = z + d * h * 0.5
        pipe(
            s,
            "rim",
            [
                radial(a, 4.508 + r, t, dx),
                radial(a, 4.508 + r, t + d * 0.172, dx),
                radial(a, 4.492, t + d * 0.242, dx),
            ],
            0.041,
            10,
        )


def side_banks(parent):
    s = skin()
    for a in (1.401, 4.85):
        for d in (-1, 1):
            plate(s, "titanium", a, 4.556, 3.344, 0.048, 5.191, 0.276, 0.012, d * 0.644)
            for z in (1.139, 2.51, 3.713, 4.394, 5.691):
                bolt(s, "steel", a, 4.651, z, 0.042, 0.077, d * 0.644)
            pods(s, a, 2.641, 3.113, 0.253, d * 0.309)
            pods(s, a, 5.371, 1.512, 0.216, d * 0.27)
            for j in range(3):
                x = d * (0.664 + j * 0.079)
                pipe(
                    s,
                    "engine-alloy" if j == 1 else "steel",
                    [
                        radial(a, 4.305, 0.237, x),
                        radial(a, 4.519, 0.538, x),
                        radial(a, 4.516, 4.516, x),
                        radial(a, 4.438, 6.178, x),
                    ],
                    0.034,
                    9,
                )
        for z in (0.686, 2.114, 3.481, 5.111, 5.994):
            plate(s, "bell-alloy", a, 4.531, z, 1.731, 0.096, 0.118, 0.014)
    for a in (4.887, 2.666):
        joint_cover(s, a, 5.893, 26.42, 0.349, 0.122)
        for j in range(2):
            x = 0.231 + j * 0.091
            pipe(
                s,
                "engine-alloy" if not j else "steel",
                [
                    radial(a, 4.323, 0.101, x),
                    radial(a, 4.571, 0.309, x),
                    radial(a, 4.564, 26.416, x),
                    radial(a, 4.086, 26.79, x),
                ],
                0.042,
                12,
            )
        for z in circle(1, 26.389, 23):
            plate(s, "steel", a, 4.546, z, 0.634, 0.059, 0.184, 0.019, 0.196)
        plate(s, "mill-steel", a, 4.556, 10.775, 0.544, 0.965, 0.202, 0.052)
        for z in (7.644, 9.133, 11.011):
            bolt(s, "rim", a, 4.394, z, 0.165, 0.356, n=32)
            bolt(s, "seal", a, 4.746, z, 0.102, 0.022, n=32)
    finish(s, "sn5-side-bottles-and-rails", parent)


def hop_dome(parent, name):
    s = skin()
    # The shoulder and support pedestal are separate from the box visible in July photographs.
    turn(
        s,
        "steel",
        [
            (4.496, 27.169),
            (4.464, 27.237),
            (4.155, 27.293),
            (3.521, 27.51),
            (2.451, 27.882),
            (1.23, 28.044),
            (0, 28.133),
        ],
        176,
    )
    for r, z in ((4.433, 27.24), (3.561, 27.492), (2.451, 27.878), (1.607, 27.996)):
        ring(s, "weld", r, z, 0.022, 164)
    for j in range(26):
        a = j * tau / 26
        tube(
            s,
            "weld",
            [
                radial(a, r, z)
                for r, z in ((4.46, 27.242), (4.155, 27.293), (3.52, 27.51), (2.451, 27.882), (1.23, 28.044))
            ],
            0.011,
            7,
        )
    drum(s, "titanium", 1.114, 27.88, 28.689, 88, bevel=0.024)
    ring(s, "steel", 1.096, 28.468, 0.066)
    ring(s, "weld", 1.117, 28.135, 0.037)
    for j in range(8):
        a = tau * j / 8
        brace(s, "bell-alloy", radial(a, 1.044, 28.455), radial(a, 1.943, 27.874), 0.13, 0.168, a)
        plate(s, "steel", a, 1.903, 27.888, 0.306, 0.202, 0.286, 0.033)
    for a in (1.448, 3.473, 5.954):
        for d in (-1, 1):
            pipe(
                s,
                "bell-alloy",
                [
                    radial(a, 1.094, 28.219, d * 0.204),
                    radial(a, 2.288, 28.099, d * 0.196),
                    radial(a, 3.545, 27.624, d * 0.219),
                    radial(a, 4.149, 27.257, d * 0.131),
                ],
                0.078,
                12,
            )
        # Low saddles at the rim, tucked beneath the curved pipe runs.
        plate(s, "weld", a, 4.147, 27.276, 0.642, 0.103, 0.375, 0.023)
        plate(s, "mill-steel", a, 4.124, 27.344, 0.602, 0.134, 0.185, 0.032)
        for d in (-1, 1):
            bolt(s, "steel", a, 4.22, 27.356, 0.035, 0.048, d * 0.229)
    for i in range(64):
        drum(s, "rim", 0.026, 27.213, 27.291, 8, radial(i * tau / 64, 4.302, 0))
    finish(s, name, parent)


def sn5_ballast(parent):
    s = skin()
    box(s, "engine-alloy", (0, 0, 28.632), (2.785, 2.372, 0.106), 0.129, 0.032)
    box(s, "ivory", (0, 0, 29.331), (2.761, 2.354, 1.338), 0.129, 0.042)
    for j in range(4):
        a = j * pi / 2 + 0.129
        is_side = j % 2 == 1
        for x in (-1, 1):
            for z in (28.781, 29.893):
                bolt(
                    s,
                    "steel",
                    a,
                    1.361 if is_side else 1.161,
                    z,
                    0.028,
                    0.052,
                    x * (1.061 if is_side else 1.253),
                    8,
                )
    finish(s, "mass-simulator", parent)


def silo(parent):
    barrel = node("sn5-barrel", parent, (0, 0, 0.68))
    s = skin()
    shell_sections(s, 0, 17.713, 10)
    drum_start = 17.713
    band(s, "brushed-steel", 4.508, drum_start + 0.875, 1.75, 168)
    for z in (drum_start, drum_start + 1.747):
        ring(s, "weld", 4.499, z, 0.021, 160)
    shell_sections(s, 19.463, 26.499, 4)
    for z in (1.221, 1.37, 6.784, 22.138):
        for i in range(28):
            a = tau * i / 28
            bolt(s, "titanium", a, 4.465, z, 0.021, 0.053, n=8)
    for a, z in ((0.798, 6.456), (-0.467, 15.949), (-0.312, 22.322), (3.914, 14.812)):
        plate(s, "weld", a, 4.495, z, 0.742, 1.119, 0.041, 0.01)
        plate(s, "mill-steel", a, 4.507, z, 0.716, 1.066, 0.043, 0.012)
        for d in (-1, 1):
            for k in range(6):
                bolt(s, "titanium", a, 4.52, z - 0.447 + k * 0.177, 0.016, 0.031, 0.314 * d)
    finish(s, "sn5-welded-silo", barrel)
    side_banks(barrel)
    hop_dome(parent, "sn5-dome")
    sn5_ballast(parent)
    test_bay(barrel, [(pi / 2, 0.946)], "sn5-raptor")
    short_legs(parent)
