"""Removable load fixture and paired access decks as shown in the December cryo view."""


def s39_platform(rig):
    s = skin()

    def channel(z, r, depth, h, k):
        # Wide flanges on either side of a narrow vertical return.
        b = r - depth
        t = min(0.039, h * 0.23)
        turn(
            s,
            k,
            [
                (b + 0.008, z),
                (r - 0.008, z),
                (r, z + 0.009),
                (r, z + t),
                (r - 0.094, z + t),
                (r - 0.094, z + h - t),
                (r, z + h - t),
                (r, z + h - 0.01),
                (r - 0.012, z + h),
                (b, z + h),
                (b, z + h - t),
                (r - 0.154, z + h - t),
                (r - 0.154, z + t),
                (b, z + t),
                (b + 0.008, z),
            ],
            248,
            smooth=False,
        )

    channel(17.065, 5.204, 0.542, 0.157, "s391-joint")
    channel(17.624, 5.309, 0.621, 0.147, "s391-blue")
    channel(19.09, 4.852, 0.724, 0.173, "s391-blue")
    channel(19.601, 4.746, 0.539, 0.142, "s391-spar")
    # The deck is open in the centre. Leave space for the mast on the tank.
    turn(
        s,
        "s391-walk",
        [(1.078, 19.688), (4.684, 19.688), (4.684, 19.732), (1.078, 19.732), (1.078, 19.688)],
        228,
        smooth=False,
    )
    for r in (1.08, 4.702):
        for z in (19.793, 20.237, 20.739):
            ring(s, "s391-spar", r, z, 0.031, 172)
        band(s, "s391-spar", r, 19.807, 0.131, 200)
    for i in range(10):
        a = tau * i / 10
        rod(s, "s391-spar", radial(a, 1.076, 19.712), radial(a, 1.076, 20.739), 0.027)
    for i in range(40):
        a = pi * i / 20
        x = radial(a, 4.701, 0)
        drum(s, "s391-spar", 0.029, 19.733, 20.74, 12, x)
        drum(s, "s391-walk", 0.049, 19.746, 19.888, 14, x)
    for r in (1.223, 2.056, 3.11, 4.295):
        ring(s, "skirt-heat", r, 19.73, 0.009, 182)
    finish(s, "s391-platform", rig)
    s = skin()
    # At the very top the blue radial cross pieces extend beneath the walkway.
    brace(s, "s391-joint", (0, -1.07, 19.541), (0, -4.569, 19.541), 0.121, 0.331)
    brace(s, "s391-walk", (0, -1.112, 19.739), (0, -4.62, 19.739), 0.028, 0.024, b=0.004)
    plate(s, "s391-blue", 0, 4.397, 19.431, 0.225, 0.413, 0.234, 0.018)
    plate(s, "s391-blue", 0, 4.38, 19.573, 0.363, 0.081, 0.454, 0.008)
    # The contact strip engages the inside of the top lip and avoids the six lifting links.
    plate(s, "s391-clamp", 0, 4.138, 18.316, 0.342, 0.179, 0.467, 0.019)
    plate(s, "s391-joint", 0, 4.14, 18.751, 0.215, 0.835, 0.244, 0.017)
    plate(s, "s391-blue", 0, 4.147, 19.06, 0.365, 0.093, 0.421, 0.017)
    for k in (-1, 1):
        for dx in (-0.138, 0.138):
            drum(s, "titanium", 0.023, 19.609, 19.664, 6, (dx, -4.38 + k * 0.133, 0))
    b18_repeat(s, rig, "s391-spokes", 20, 0)
    s = skin()
    for d in (-1, 1):
        da = 0.129 * d
        brace(s, "s391-blue", radial(0, 5.039, 17.741), radial(da, 4.579, 19.131), 0.184, 0.257)
        brace(s, "s391-joint", radial(0.009 * d, 5.175, 17.733), radial(da, 4.719, 19.112), 0.253, 0.062)
    for z, r, w in ((17.791, 5.068, 0.604), (19.033, 4.587, 0.538)):
        plate(s, "s391-blue", 0, r, z, w, 0.191, 0.37, 0.022)
    plate(s, "s391-spar", 0, 5.255, 17.819, 0.36, 0.202, 0.067, 0.009)
    for dx in (-0.116, 0, 0.116):
        bolt(s, "titanium", 0, 5.28, 17.831, 0.026, 0.037, dx, n=8)
    for d in (-1, 1):
        plate(s, "s391-joint", d * 0.117, 4.618, 18.984, 0.268, 0.286, 0.178, 0.018)
        for z in (18.951, 19.046):
            bolt(s, "s391-walk", d * 0.117, 4.693, z, 0.022, 0.043, n=8)
    b18_repeat(s, rig, "s391-head-braces", 20, pi / 20)
    # A narrow lower walkway follows the blue loading ring.
    s = skin()
    turn(
        s,
        "s391-walk",
        [(5.233, 17.627), (5.772, 17.627), (5.772, 17.695), (5.221, 17.695), (5.233, 17.627)],
        256,
        smooth=False,
    )
    for h in (17.721, 18.18, 18.691):
        ring(s, "s391-walk", 5.724, h, 0.022, 220, 8)
    for i in range(40):
        a = tau * i / 40
        r = radial(a, 5.727, 0)
        drum(s, "s391-walk", 0.023, 17.68, 18.696, 10, r)
        drum(s, "s391-clamp", 0.038, 17.693, 17.833, 10, r)
        brace(s, "s391-spar", radial(a, 5.159, 17.195), radial(a, 5.71, 17.65), 0.047, 0.053, a, 0.006)
    finish(s, "s391-gallery", rig)
    s = skin()
    for a in (0.785, 2.354, 3.926, 5.497):
        plate(s, "s391-walk", a, 5.249, 18.527, 0.297, 0.48, 0.188, 0.021)
        plate(s, "s391-spar", a, 5.326, 18.491, 0.207, 0.325, 0.081, 0.008)
        bolt(s, "b18-milled", a, 5.329, 18.517, 0.06, 0.089, n=16)
        pipe(
            s,
            "s391-spar",
            [radial(a, 5.268, 18.289), radial(a, 5.223, 17.958), radial(a, 5.146, 17.687)],
            0.02,
        )
        brace(s, "s391-walk", radial(a, 5.258, 18.398), radial(a, 4.825, 18.398), 0.052, 0.052, a)
    finish(s, "s391-indicators", rig)


def s39_rods(rig):
    s = skin()
    turn(
        s,
        "s391-spar",
        [
            (4.109, -0.216),
            (5.244, -0.216),
            (5.244, -0.158),
            (5.134, -0.158),
            (5.134, -0.049),
            (5.237, -0.049),
            (5.237, 0),
            (4.109, 0),
            (4.109, -0.216),
        ],
        280,
        smooth=False,
    )
    ring(s, "b18-milled", 5.23, -0.024, 0.018, 272)
    finish(s, "s391-shoe", rig)
    s = skin()
    r = 4.984
    at = (0, -r, 0)
    drum(s, "s391-spar", 0.061, -0.096, 17.949, 28, at)
    for h in (0.026, 16.955, 17.321, 17.669):
        for k, w, l, d, count in (
            ("s391-joint", 0.198, -0.036, 0.038, 28),
            ("s391-spar", 0.151, 0.032, 0.106, 10),
            ("titanium", 0.118, 0.098, 0.126, 20),
            ("s391-joint", 0.089, 0.112, 0.161, 16),
        ):
            drum(s, k, w, h + l, h + d, count, at, 0.008)
    plate(s, "s391-blue", 0, r, 17.4, 0.321, 0.506, 0.329, 0.026)
    for x in (-0.131, 0.131):
        plate(s, "s391-joint", 0, r, 17.387, 0.054, 0.498, 0.499, 0.013, x)
        for h in (17.327, 17.479):
            bolt(s, "s391-walk", 0, 5.199, h, 0.034, 0.054, x)
    b18_repeat(s, rig, "s391-ties", 20, pi / 20)
    # The metal sleeve joints are staggered on adjacent vertical rods.
    for j in range(4):
        s = skin()
        shift = (0, -0.526, 0, 1.857)[j]
        for h in (16.399, 14.605, 10.813 + shift, 6.561 + shift, 2.121 + shift):
            for key, w, b, t, n in (
                ("s391-spar", 0.097, -0.222, 0.222, 14),
                ("s391-clamp", 0.076, -0.276, -0.211, 12),
                ("s391-clamp", 0.076, 0.208, 0.274, 12),
                ("skirt-spot", 0.098, -0.186, -0.161, 19),
            ):
                drum(s, key, w, h + b, h + t, n, at, 0.009)
        b18_repeat(s, rig, "s391-sleeve-set-" + str(j + 1), 5, (2 * j + 1) * pi / 20)
