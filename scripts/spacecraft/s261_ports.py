"""TT13 access covers and the large turned-down connection in the December photograph."""

finishes.update(
    {
        "tt13-oxide": ("9b7653", 0.619, 0.419),
        "tt13-gasket": ("3c3838", 0.495, 0.397),
        "tt13-bright": ("e1d9ce", 0.761, 0.329),
        "tt13-painted": ("d1cece", 0.32, 0.47),
        "tt13-witness": ("a8a198", 0.795, 0.382),
    }
)


def tt13_cover(body):
    s = skin()
    # A curved seat left by the larger patch around the silver access cover.
    for j in range(40):
        t = tau * j / 40
        y = 0.657 * sin(t)
        a = 0.196 * cos(t)
        plate(s, "tt13-witness", a, 4.506, y, 0.106, 0.031, 0.024, 0.007)
        for sign in (-1, 1):
            bolt(s, "skirt-spot", a, 4.499, y, 0.016, 0.024, sign * 0.06, 8)
        if abs(sin(t)) < 0.722:
            plate(s, "test-tack", 1.163 * a, 4.508, y, 0.117, 0.021, 0.016, 0.006)
    for key, r, h, d in (
        ("skirt-heat", 0.581, 4.445, 0.079),
        ("test-grey", 0.541, 4.507, 0.049),
        ("tt13-gasket", 0.469, 4.541, 0.036),
        ("tt13-oxide", 0.428, 4.555, 0.046),
        ("steel", 0.411, 4.594, 0.045),
        ("tt13-bright", 0.364, 4.637, 0.016),
    ):
        bolt(s, key, 0, h, 0, r, d, n=88)
    for j in range(28):
        u = tau * j / 28
        x = 0.488 * cos(u)
        z = 0.488 * sin(u)
        bolt(s, "titanium", 0, 4.551, z, 0.027, 0.036, x, 12)
        bolt(s, "test-alloy", 0, 4.584, z, 0.018, 0.023, x, n=6)
        if j % 7 == 0:
            plate(s, "tt13-gasket", 0, 4.639, z * 0.813, 0.093, 0.077, 0.069, 0.012, x * 0.813)
    for d in (-1, 1):
        for h in (0.083, 0.168):
            bolt(s, "skirt-spot", 0, 4.649, h, 0.017, 0.009, 0.169 * d, n=7)
        plate(s, "test-tack", 0, 4.653, 0.114, 0.011, 0.091, 0.008, 0.002, 0.169 * d)
    finish(s, "tt13-access", body, (0, 0, 8.235), 42.719 * pi / 180)


def tt13_ports(body, skirt):
    tt13_cover(body)
    s = skin()
    # Visible blanked-off pipes, arranged in unequal pairs. Some carry a
    # short tape tab. Keep these distinct from the open apertures below.
    for i, (deg, h) in enumerate(
        (
            (10.49, 7.973),
            (17.2, 7.83),
            (26.5, 8.021),
            (30.59, 10.067),
            (37.29, 10.279),
            (27.3, 7.106),
            (27.53, 6.765),
            (-3.611, 6.396),
            (-1.211, 6.423),
            (-7.011, 4.067),
            (-6.796, 3.376),
            (51.389, 4.383),
            (59.089, 4.447),
        )
    ):
        a = deg * pi / 180
        r = 0.087 if i >= 11 else 0.108 if i in (7, 8) else 0.145
        bolt(s, "test-weld", a, 4.478, h, r + 0.02, 0.057, n=36)
        bolt(s, "tt13-gasket", a, 4.533, h, r, 0.047, n=36)
        bolt(s, "test-alloy", a, 4.572, h, r - 0.021, 0.028, n=36)
        if i in (4, 7, 9, 10):
            plate(s, "tt13-painted", a, 4.549, h + r + 0.061, 0.092, 0.128, 0.081, 0.012)
            bolt(s, "skirt-stamp", a, 4.583, h + r + 0.082, 0.017, 0.016, n=8)
    for a, h in ((-14.113, 5.112), (3.991, 5.575), (3.891, 5.331)):
        bolt(s, "test-weld", pi * a / 180, 4.491, h, 0.074, 0.017, n=28)
        bolt(s, "skirt-recess", pi * a / 180, 4.505, h, 0.061, 0.009, n=28)
    # Narrow join plates near the quick disconnect.
    for a in (0.031, 0.062):
        plate(s, "tt13-witness", a, 4.503, 6.033, 0.057, 0.423, 0.022, 0.004)
        for d in (-1, 1):
            bolt(s, "test-tack", a, 4.505, 6.033 + d * 0.182, 0.013, 0.017, n=7)
    for j in range(32):
        t = tau * j / 32
        a = 0.134 * cos(t)
        h = 4.448 + 0.679 * sin(t)
        plate(s, "skirt-heat", a, 4.504, h, 0.059, 0.034, 0.019, 0.004)
        if abs(sin(t)) < 0.553:
            plate(s, "skirt-heat", 1.19 * a, 4.504, h, 0.065, 0.025, 0.019, 0.004)
    finish(s, "tt13-service-caps", body)
    s = skin()
    angle = 63.47 * pi / 180
    for key, r, w, h in (("skirt-latch", 4.503, 0.239, 0.353), ("ivory", 4.515, 0.211, 0.287)):
        plate(s, key, angle, r, 0.529, w, h, 0.016, 0.004)
    for j in range(5):
        plate(s, "test-grey", angle, 4.524, 0.458 + 0.034 * j, 0.13 if j % 2 else 0.161, 0.009, 0.007, 0.001)
    bolt(s, "tt13-gasket", -12.211 * pi / 180, 4.483, 1.664, 0.163, 0.083, n=36)
    bolt(s, "test-alloy", -12.211 * pi / 180, 4.541, 1.664, 0.141, 0.039, n=36)
    finish(s, "tt13-tag", skirt)


def tt13_elbow(body):
    height = 4.448
    skirt_disconnect(body, 0, height)
    s = skin()
    # The mouth turns down into a flared face. Recess the return skin so
    # the port still reads as open when viewed along the vertical axis.
    for rev, key in ((1, "skirt-tube"), (-1, "skirt-latch")):
        rows = []
        for t in circle(0, pi / 2, 25):
            r = 0.113 + 0.005 * rev
            pitch = 4.705 + 0.249 * sin(t)
            z = height + 0.046 - 0.249 * (1 - cos(t))
            rows.append(
                [
                    (-0.218 + r * cos(a), -pitch - r * sin(t) * sin(a), z + r * cos(t) * sin(a))
                    for a in circle(0, tau, 42)[:-1]
                ]
            )
        loft(s, key, rows[::rev])
    seat = (-0.218, -4.954, height - 0.203)
    for key, p in (
        ("tt13-bright", [(0.111, -0.161), (0.168, -0.161), (0.168, -0.137), (0.125, -0.106), (0.118, 0)]),
        ("tt13-gasket", [(0.108, 0), (0.108, -0.138), (0.111, -0.196)]),
        ("tt13-oxide", [(0.111, -0.196), (0.199, -0.196), (0.202, -0.168), (0.196, -0.151), (0.146, -0.148)]),
    ):
        turn(s, key, p, 60, seat)
    ring(s, "brass", 0.159, -0.195, 0.009, 56, 7, seat)
    for j in range(14):
        t = tau * j / 14
        drum(
            s,
            "titanium",
            0.012,
            -0.211,
            -0.13,
            6,
            (seat[0] + 0.178 * cos(t), seat[1] + 0.178 * sin(t), seat[2]),
        )
    finish(s, "tt13-elbow", body)
