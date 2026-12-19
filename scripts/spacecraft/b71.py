"""B7.1 in July 2022, with a removable compression fixture. Photo-based exterior."""


def b71_disk(root):
    # An impression of the covered thirteen-position plate. The underside of
    # the short article is obscured in July. Do not import the flying engines.
    disk = node("b71-face", root, (0, 0, 5.428))

    def seats(name, n, r, pitch, angle, r0, r1, cut):
        group = node(name, disk)
        s = skin()
        at = r - 0.084
        d = pi / n

        def outline(z):
            ring_points = [radial(t, r1, z) for t in circle(d, -d, 14)[:-1]]
            ring_points.extend(radial(-d, x, z) for x in circle(r1, r0, 14)[:-1])
            ring_points.extend(radial(t, r0, z) for t in circle(-d, d, 14)[:-1])
            ring_points.extend(radial(d, x, z) for x in circle(r0, r1, 14)[:-1])
            return [(x, y + at, z) for x, y, z in ring_points]

        def portal(z, radius):
            return [
                (radius * cos(t), -0.084 - radius * sin(t), z) for t in circle(pi / 4, pi * 2.25, 56)[:-1]
            ]

        loft(s, "test-alloy", [outline(0), portal(0, cut + 0.024), portal(0.004, cut + 0.011)])
        loft(
            s,
            "test-tack",
            [portal(0.004, cut + 0.011), portal(0.017, cut), portal(0.119, cut), portal(0.134, cut + 0.016)],
        )
        loft(s, "test-grey", [portal(0.134, cut + 0.016), outline(0.134)])
        ring(s, "titanium", cut + 0.016, 0.002, 0.006, 52, 8, (0, -0.084, 0))
        drum(s, "b21-fluid", cut + 0.004, 0.071, 0.114, 56, (0, -0.084, 0), 0.008)
        # Bolt circles and two colours of temporary covers seen on a contemporary bare plate.
        ring(s, "test-alloy", 0.049, 0.073, 0.007, 36, 8, (0, -0.084, 0))
        ring(s, "test-weld", cut + 0.052, 0, 0.004, 56, 6, (0, -0.084, 0))
        for j in range(12):
            u = j * tau / 12
            x = (cut + 0.071) * cos(u)
            y = -0.084 + (cut + 0.071) * sin(u)
            drum(s, "test-weld", 0.012, -0.005, 0.008, 7, (x, y, 0))
        for j in range(4):
            x = 0.086 * (j - 1.5)
            drum(s, "engine-alloy", 0.011, -0.009, 0.001, 6, (x, at - r1 + 0.065, 0))
        y = pitch + 0.013
        drum(s, "titanium", 0.089, -0.013, 0.003, 42, (0.084, y, 0), 0.003)
        drum(s, "crown-bronze", 0.071, -0.017, -0.009, 40, (0.084, y, 0), 0.004)
        for i in range(n):
            a = tau * i / n + angle
            if i == 0:
                master = finish(s, name + "-1", group)
            part = master if not i else linked(master, group, name + "-" + str(i + 1))
            part.location = radial(a, at, 0)
            part.rotation_euler.z = a

    seats("b71-perimeter", 10, 1.791, 0.257, 0.184, 1.036, 2.088, 0.109)
    seats("b71-inner", 3, 0.717, 0.199, -0.183, 0.185, 1.036, 0.107)
    s = skin()
    drum(s, "test-tack", 0.191, -0.015, 0.13, 76, bevel=0.006)
    drum(s, "engine-alloy", 0.052, -0.047, 0.007, 9, bevel=0.006)
    ring(s, "test-grey", 1.035, 0.001, 0.018, 136)
    ring(s, "test-weld", 2.031, 0, 0.007, 172)
    # Stagger adjacent arc-shaped recesses and their socket heads.
    for i in range(10):
        a = tau * i / 10 + 0.184 + pi / 10
        for k in range(3):
            ring(s, "test-tack", 1.635 + 0.052 * k, 0, 0.006, 18, 6, arc=(a - 0.102, a + 0.102))
        for j in range(8):
            u = j * pi / 4
            drum(
                s, "test-weld", 0.014, -0.004, 0.006, 7, radial(a, 1.272 + 0.092 * cos(u), 0, 0.146 * sin(u))
            )
    finish(s, "b71-lands", disk)


def b71_underbody(tank):
    root = node("b71-rear", tank)
    b71_disk(root)
    s = skin()
    z = B21_FOOT
    turn(s, "test-weld", [(2.04, 5.434), (2.073, 5.39), (2.142, 5.392), (2.194, 5.459), (2.205, 5.608)], 192)
    profile = [
        (2.175, 5.495),
        (2.293, 5.581),
        (2.599, 5.673),
        (2.966, 5.831),
        (3.412, 6.083),
        (3.811, 6.416),
        (4.081, 6.759),
        (4.265, 7.115),
        (4.408, 7.536),
        (4.466, 7.947),
    ]
    turn(s, "test-shade", profile, 192)
    for r, h in (profile[1], profile[4], profile[7]):
        ring(s, "test-weld", r, h, 0.024, 160, 7)
    for i in range(40):
        a = tau * i / 40
        tube(s, "test-weld", [radial(a, r, h - 0.009) for r, h in profile], 0.011, 7)
    turn(
        s,
        "test-shade",
        [
            (4.456, z + 2.98),
            (4.463, z + 0.064),
            (4.194, z + 0.018),
            (4.192, z),
            (4.499, z),
            (4.505, z + 0.063),
        ],
        192,
    )
    ring(s, "test-grey", 4.283, z, 0.044, 160, 8)
    finish(s, "b71-skirt", root)
    s = skin()
    for d in (-1, 1):
        plate(s, "titanium", 0, 4.33, 5.411, 0.069, 0.381, 0.332, 0.009, d * 0.343)
        brace(s, "engine-alloy", (0.342 * d, -4.299, 5.247), (0.336 * d, -4.432, 6.714), 0.046, 0.097)
        for j in range(6):
            drum(s, "titanium", 0.024, z - 0.013, z + 0.099, 7, (d * (0.053 + j * 0.088), -4.311, 0))
    drum(s, "test-weld", 0.162, z - 0.014, z + 0.162, 36, (0, -4.311, 0))
    for i in range(5):
        plate(s, "titanium", i * tau / 100, 4.391, z + 1.366, 0.024, 2.699, 0.166, 0.004)
    b21_series(s, root, "b71-clamp", 20)


def b71_flutes(parent, name, N, lo, hi, join, up):
    # The upper and lower reinforcement belts have different pitches.
    s = skin()

    def band_row(h, amount):
        return [
            (x, -4.503 - y * amount, h)
            for x, y in [
                (-0.09, -0.012),
                (-0.082, 0.027),
                (-0.064, 0.075),
                (-0.058, 0.082),
                (0.058, 0.082),
                (0.064, 0.075),
                (0.082, 0.027),
                (0.09, -0.012),
            ]
        ]

    loft(
        s,
        "test-alloy",
        [
            band_row(h, y)
            for h, y in (
                (lo, 0.164),
                (lo + 0.038, 0.907),
                (lo + 0.115, 1),
                (hi - 0.148, 1),
                (hi - 0.04, 0.9),
                (hi, 0.273),
            )
        ],
        closed=False,
        smooth=False,
    )
    for d in (-1, 1):
        rod(s, "test-weld", (d * 0.064, -4.557, lo + 0.026), (d * 0.064, -4.557, hi - 0.044), 0.008, 7)
        for h in (lo + 0.079, hi - 0.079, join + 0.057, join - 0.063):
            bolt(s, "titanium", 0, 4.563, h, 0.012, 0.029, d * 0.037, 7)
        # The spot rows end beneath the channel rather than forming a dark solid stripe.
        for j in range(31):
            h = (lo - 0.074 * j - 0.078) if up else (hi + 0.086 * j + 0.048)
            bolt(s, "test-tack", 0, 4.484, h, 0.014 if j % 7 else 0.02, 0.026, d * 0.071, 7)
    plate(s, "test-weld", 0, 4.577, join, 0.146, 0.017, 0.024, 0.002)
    for j in range(2):
        h = (hi - 0.097 - j * 0.082) if up else (lo + 0.074 + j * 0.082)
        plate(s, "test-tack", 0, 4.568, h, 0.154, 0.036, 0.045, 0.005)
    if up:
        brace(s, "test-grey", (0, -4.566, hi - 0.112), (0, -4.702, hi + 0.063), 0.061, 0.077)
    b21_series(s, parent, name, N, pi / N)


def b71_skin(tank):
    t = B21_CROWN
    z = B21_FOOT
    # Seven visible courses. The centre band on the July photo has
    # staggered spots and a horizontal heat-affected seam.
    proof_wall(
        tank,
        "b71-tank",
        [z, z + 1.029, z + 2.258, z + 4.04, z + 5.526, t - 3.654, t - 2.26, t],
        [0.074, 0.228, 1.401, 2.792, -1.491, -2.947, 0.687],
    )
    b71_flutes(tank, "b71-top-rib", 96, t - 3.654, t - 0.229, t - 2.26, True)
    b71_flutes(tank, "b71-low-rib", 100, z + 0.044, z + 2.603, z + 2.258, False)
    s = skin()
    for h in (z + 0.03, z + 2.242, z + 2.586, z + 4.061, z + 5.482, t - 3.662, t - 0.051):
        ring(s, "test-tack", 4.501, h, 0.011, 200, 7)
    for j in range(100):
        a = tau * j / 100
        for d in (-1, 1):
            for h in (z + 5.464, z + 5.619, t - 3.744):
                bolt(s, "test-tack", a, 4.483, h, 0.016, 0.031, 0.069 * d, 7)
        if j % 5 == 0:
            for k in range(7):
                bolt(s, "test-weld", a, 4.501, z + 5.009 + k * 0.064, 0.021, 0.014, -0.05)
    for h, a in ((z + 0.477, -0.43), (z + 1.119, 0.177), (z + 0.406, -0.11), (z + 4.785, 0.263)):
        plate(s, "test-black", a, 4.583, h, 0.113, 0.172, 0.028, 0.011)
        for d in (-1, 1):
            bolt(s, "steel", a, 4.594, h + 0.057 * d, 0.014, 0.015, n=6)
    finish(s, "b71-sockets", tank)
    s = skin()
    # Open internal rim. No grid-fin sockets or hot staging structure.
    turn(s, "test-shade", [(4.455, t - 0.023), (4.447, t - 1.869)], 200)
    turn(
        s,
        "test-rolled",
        [
            (4.504, t - 0.346),
            (4.514, t - 0.086),
            (4.507, t - 0.026),
            (4.459, t),
            (4.322, t),
            (4.284, t - 0.027),
            (4.276, t - 0.152),
            (4.404, t - 0.163),
        ],
        200,
    )
    for h, r in ((0.188, 4.501), (0.242, 4.481), (0.452, 4.453), (1.528, 4.454)):
        ring(s, "test-weld", r, t - h, 0.02, 180, 7)
    profile = [
        (4.451, t - 1.664),
        (4.278, t - 1.371),
        (4.002, t - 1.098),
        (3.728, t - 0.907),
        (3.065, t - 0.641),
        (2.482, t - 0.492),
        (1.692, t - 0.333),
        (0.965, t - 0.24),
        (0.324, t - 0.203),
        (0, t - 0.195),
    ]
    turn(s, "test-alloy", profile, 192)
    for i in range(96):
        a = tau * i / 96
        drum(s, "titanium", 0.016, t - 0.041, t + 0.012, 8, radial(a, 4.397, 0))
        plate(s, "test-shade", a, 4.381, t - 0.731, 0.042, 1.343, 0.129, 0.006)
        if not i % 4:
            tube(s, "test-weld", [radial(a, r, h + 0.002) for r, h in profile[:-1]], 0.012, 8)
    for r, h in (profile[3], profile[6], profile[8]):
        ring(s, "test-weld", r, h, 0.012, 112)
    drum(s, "test-tack", 0.358, t - 0.24, t - 0.168, 88, bevel=0.018)
    for j in range(14):
        drum(s, "titanium", 0.016, t - 0.193, t - 0.151, 6, radial(j * tau / 14, 0.285, 0))
    finish(s, "b71-bulkhead", tank)
    # Branched silver pipe and small red actuator visible with the cap off.
    s = skin()
    for r, h1, h2 in (
        (0.143, -0.19, -0.037),
        (0.069, -0.043, 0.87),
        (0.099, 0.642, 0.77),
        (0.133, 0.829, 0.92),
    ):
        drum(s, "test-grey", r, h1, h2, 40, bevel=0.009)
    rod(s, "steel", (-0.446, 0, 0.733), (0.731, 0, 0.733), 0.051, 20)
    for d in (-1, 1):
        rod(s, "titanium", (d * 0.316, 0, 0.593), (d * 0.316, 0, 0.896), 0.061, 20)
        for h in (0.624, 0.835):
            drum(s, "test-weld", 0.107, h - 0.022, h + 0.032, 24, (d * 0.316, 0, 0), 0.006)
    rod(s, "crown-hook", (0.489, 0, 0.733), (0.684, 0, 0.733), 0.165, 32)
    rod(s, "test-rolled", (0.606, 0, 0.733), (0.674, 0, 0.733), 0.172, 32)
    pipe(
        s,
        "carbon",
        [(0.538, 0, 0.719), (0.487, -0.044, 0.434), (0.089, -0.015, 0.302), (0.064, 0.019, -0.13)],
        0.014,
        8,
    )
    finish(s, "b71-crown-valve", tank, (0, 0, t))


def compression_article(root):
    stand = b21_base(root)
    b71_hat(stand)
    tank = node("b71-article", root)
    b71_skin(tank)
    b71_underbody(tank)
