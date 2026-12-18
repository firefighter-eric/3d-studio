"""V2 Mini perimeter hardware. Each wheel pod has a pair of canted covers.
Fittings, thicknesses and the unpictured faces are visual estimates.
"""


def momentum_wheel(parent, d):
    s = skin()
    turn(
        s,
        "graphite",
        [
            (0, -0.044),
            (0.123, -0.044),
            (0.161, -0.023),
            (0.17, -0.018),
            (0.174, -0.011),
            (0.174, 0.024),
            (0.166, 0.03),
            (0.126, 0.05),
            (0, 0.05),
        ],
        80,
    )
    drum(s, "low-glint", 0.163, -0.033, -0.021, 80, bevel=0.004)
    ring(s, "black-rail", 0.17, -0.012, 0.005, 80)
    ring(s, "black-screw", 0.169, 0.018, 0.004, 80)
    for i in range(5):
        a = tau * i / 5
        rod(s, "black-screw", radial(a, 0.015, -0.05), radial(a, 0.153, -0.034), 0.006, 8)
    for i in range(8):
        a = tau * i / 8
        box(s, "black-screw", radial(a, 0.172, 0), (0.033, 0.015, 0.03), a, 0.003)
        bolt(s, "titanium", a, 0.173, 0, 0.006, 0.01, 0, 8)
    drum(s, "black-rail", 0.023, -0.067, -0.035, 40, bevel=0.003)
    drum(s, "low-glint", 0.016, -0.071, -0.066, 32)
    for d1 in (-1, 1):
        rod(s, "titanium", (d1 * 0.023, -0.03, 0.042), (d1 * 0.075, 0.015, 0.081), 0.006, 12)
    ob = finish(s, "wheel-cover", parent, (d * 0.301, -0.311, 0.118))
    ob.rotation_euler.y = d * 0.454


def mini_wheels(bus, front):
    g = node(
        "forward-wheels" if front else "rear-wheels",
        bus,
        (0, -2.034 if front else 2.034, 0),
        0 if front else pi,
    )
    s = skin()
    box(s, "black-rail", (0, -0.092, 0.173), (1.022, 0.152, 0.147), bevel=0.014)
    bolt(s, "graphite", 0, -0.024, 0.179, 0.093, 0.341, 0, 72)
    bolt(s, "black-rail", 0, 0.25, 0.179, 0.105, 0.04, 0, 72)
    bolt(s, "black-screw", 0, 0.305, 0.179, 0.083, 0.024, 0, 72)
    bolt(s, "low-glint", 0, 0.317, 0.179, 0.028, 0.057, 0, 32)
    for d in (-1, 1):
        momentum_wheel(g, d)
        box(s, "graphite", (d * 0.324, -0.147, 0.159), (0.447, 0.105, 0.101), bevel=0.008)
        box(s, "black-rail", (d * 0.123, -0.194, 0.159), (0.067, 0.023, 0.117), bevel=0.005)
        for side in (-1, 1):
            bolt(s, "black-screw", 0, 0.205, 0.16 + side * 0.043, 0.008, 0.011, d * 0.123, 8)
        x = 0.487 * d
        profile = [
            (0.063, 0.009),
            (0.066, 0.012),
            (0.066, 0.268),
            (0.061, 0.277),
            (0.042, 0.277),
            (0.04, 0.273),
            (0.04, 0.017),
            (0.045, 0.009),
            (0.063, 0.009),
        ]
        turn(s, "graphite", profile, 64, (x, -0.162, 0))
        for t in (0.017, 0.268):
            ring(s, "black-screw", 0.055, t, 0.005, 64, 8, (x, -0.162, 0))
        # Windowed side braces, transverse pivots and tie rods.
        for side in (-1, 1):
            u = d * (0.301 + side * 0.161)
            z = 0.118 - side * 0.065
            p = (u, -0.311, z)
            q = (d * (0.517 if side > 0 else 0.164), -0.148, 0.25)
            r = (u, -0.206, 0.078)
            for a, b in ((p, q), (q, r), (r, p)):
                rod(s, "low-glint", a, b, 0.014, 8)
            rod(s, "black-screw", p, (u - d * side * 0.046, -0.311, z), 0.022, 20)
            for j in (1, 2):
                rod(
                    s,
                    "graphite",
                    Vector(p).lerp(Vector(q), j / 3),
                    Vector(p).lerp(Vector(r), j / 3),
                    0.006,
                    8,
                )
    finish(s, "wheel-support", g)
    if not front:
        return
    s = skin()
    for d in (-1, 1):
        p = (d * 0.142, -0.575, 0.117)
        rod(s, "graphite", (d * 0.31, -0.176, 0.26), p, 0.018, 8)
        rod(s, "black-rail", (d * 0.487, -0.175, 0.221), p, 0.012, 8)
        rod(s, "low-glint", (d * 0.111, -0.184, 0.093), (d * 0.112, -0.588, 0.049), 0.019, 8)
        pipe(
            s,
            "seal",
            [(d * 0.404, -0.111, 0.184), (d * 0.398, -0.356, 0.24), (d * 0.251, -0.531, 0.166), p],
            0.006,
        )
        pipe(
            s,
            "black-screw",
            [
                (d * 0.107, -0.257, 0.157),
                (d * 0.115, -0.439, 0.162),
                (d * 0.086, -0.487, 0.132),
                (d * 0.079, -0.58, 0.113),
            ],
            0.005,
        )
    bolt(s, "low-glint", 0, 0.361, 0.127, 0.081, 0.219, 0, 64)
    box(s, "black-rail", (0, -0.587, 0.122), (0.359, 0.022, 0.235), bevel=0.01)
    for d in (-1, 1):
        for k in (-1, 1):
            bolt(s, "black-screw", 0, 0.596, 0.122 + k * 0.095, 0.005, 0.003, d * 0.158, 8)
    finish(s, "argon-cradle", g)
    s = skin()
    # Recessed annular face inside a very short, flared rim.
    drum(s, "black-rail", 0.064, -0.016, 0.031, 64, bevel=0.004)
    turn(
        s,
        "graphite",
        [
            (0.063, 0),
            (0.069, 0.006),
            (0.069, 0.032),
            (0.06, 0.039),
            (0.056, 0.069),
            (0.054, 0.074),
            (0.044, 0.074),
            (0.043, 0.048),
            (0.043, 0.027),
            (0.061, 0.027),
        ],
        80,
    )
    ring(s, "titanium", 0.057, 0.063, 0.001, 80)
    turn(
        s,
        "purple-glass",
        [(0.049, 0.038), (0.044, 0.059), (0.037, 0.061), (0.028, 0.046), (0.028, 0.031), (0.048, 0.03)],
        80,
    )
    drum(s, "low-glint", 0.024, 0.03, 0.064, 64, bevel=0.003)
    drum(s, "black-screw", 0.011, 0.058, 0.069, 48, bevel=0.002)
    drum(s, "shadow", 0.006, 0.068, 0.07, 32)
    for i in range(12):
        a = tau * i / 12
        bolt(s, "black-screw", a, 0.067, 0.017, 0.0027, 0.004, 0, 8)
    faceplate = finish(s, "argon-head", g, (0, -0.594, 0.122))
    faceplate.rotation_euler.x = pi / 2


def oval_lid(s):
    # Six ribs stiffen an obround plate around an open central slot.
    def rim(r, dx, z):
        return [
            (dx * d + r * cos(a), r * sin(a), z)
            for d in (-1, 1)
            for a in circle(pi * d / 2 - pi, pi * d / 2, 24)
        ]

    # Start at the top-left and travel counterclockwise.
    loft(
        s,
        "graphite",
        [
            rim(0.076, 0.059, 0.038),
            rim(0.076, 0.059, 0.051),
            rim(0.029, 0.026, 0.051),
            rim(0.029, 0.026, 0.038),
            rim(0.076, 0.059, 0.038),
        ],
        smooth=False,
    )
    for r, w in ((0.075, 0.059), (0.029, 0.026)):
        path = rim(r, w, 0.037)
        tube(s, "black-screw", path + path[:1], 0.0024, 8)
    for d in (-1, 1):
        for k in (-1, 1):
            rod(s, "black-screw", (d * 0.044, k * 0.022, 0.037), (d * 0.109, k * 0.056, 0.037), 0.0025, 8)
            rod(s, "black-screw", (d * 0.021, k * 0.029, 0.037), (d * 0.049, k * 0.075, 0.037), 0.0023, 8)
            drum(s, "titanium", 0.0044, 0.034, 0.038, 12, (d * 0.119, k * 0.038, 0))
        rod(s, "black-screw", (0, 0.026 * d, 0.037), (0, 0.075 * d, 0.037), 0.0022, 8)


def mini_laser(bus, label, at, az):
    g = node(label, bus, at, az)
    s = skin()
    box(s, "black-rail", (0, 0.022, 0.143), (0.355, 0.093, 0.234), bevel=0.009)
    for d in (-1, 1):
        box(s, "graphite", (d * 0.169, -0.084, 0.119), (0.013, 0.158, 0.208), bevel=0.005)
        box(s, "black-screw", (d * 0.164, -0.006, 0.262), (0.041, 0.059, 0.012), bevel=0.003)
        for i in range(4):
            x = d * 0.163
            rod(
                s,
                "black-screw",
                (x, -0.015, 0.054 + i * 0.05),
                (d * 0.178, -0.015, 0.054 + i * 0.05),
                0.005,
                8,
            )
    clipped_pad(s, "graphite", 0, -0.119, 0.234, 0.345, 0.221, 0.019, 0.039)
    clipped_pad(s, "low-glint", 0, -0.124, 0.222, 0.315, 0.194, 0.014, 0.037)
    drum(s, "black-rail", 0.078, 0.185, 0.222, 64, (-0.052, -0.125, 0), 0.003)
    ring(s, "black-screw", 0.076, 0.213, 0.004, 64, 10, (-0.052, -0.125, 0))
    for i in range(8):
        a = tau * i / 8
        drum(s, "titanium", 0.004, 0.219, 0.228, 12, (-0.052 + 0.091 * cos(a), -0.125 + 0.091 * sin(a), 0))
    for j in range(2):
        pipe(
            s,
            "seal",
            [
                (0.144, -0.153, 0.094),
                (0.128, -0.174, 0.181),
                (0.107, -0.175, 0.214),
                (0.04 - j * 0.034, -0.197, 0.213),
                (-0.009 - j * 0.033, -0.187, 0.193),
            ],
            0.004,
        )
    finish(s, "laser-frame", g)
    s = skin()
    clipped_pad(s, "black-rail", 0, 0.012, 0.187, 0.292, 0.137, 0.013, 0.022)
    oval_lid(s)
    drum(s, "low-glint", 0.044, 0.078, 0.194, 48, (-0.101, 0.006, 0), 0.005)
    for h in (0.086, 0.17):
        rod(s, "graphite", (-0.094, 0.006, h), (0.045, 0, 0.123), 0.029, 24)
    rod(s, "graphite", (-0.094, 0.006, 0.127), (0.131, 0, 0.127), 0.041, 48)
    box(s, "low-glint", (0.046, 0.005, 0.12), (0.124, 0.113, 0.129), bevel=0.016)
    box(s, "graphite", (0.046, -0.045, 0.12), (0.113, 0.041, 0.115), bevel=0.009)
    for k in (-1, 1):
        for d in (-1, 1):
            bolt(s, "black-screw", 0, 0.064, 0.12 + d * 0.047, 0.0054, 0.006, 0.046 + k * 0.045, 12)
            bolt(s, "carbon", 0, 0.069, 0.12 + d * 0.047, 0.0029, 0.0013, 0.046 + k * 0.045, 6)
    for i in range(12):
        a = tau * i / 12
        rod(
            s,
            "black-screw",
            (0.117, 0.042 * cos(a), 0.127 + 0.042 * sin(a)),
            (0.141, 0.042 * cos(a), 0.127 + 0.042 * sin(a)),
            0.003,
            8,
        )
    head = finish(s, "beam-director", g, (0, -0.142, 0))
    s = skin()
    turn(
        s,
        "graphite",
        [
            (0.055, 0.034),
            (0.059, 0.036),
            (0.059, 0.06),
            (0.057, 0.067),
            (0.054, 0.069),
            (0.049, 0.069),
            (0.048, 0.068),
            (0.047, 0.051),
            (0.046, 0.034),
        ],
        80,
    )
    ring(s, "black-screw", 0.054, 0.068, 0.002, 96)
    turn(s, "track-eye", [(0.047, 0.059), (0.047, 0.066), (0.043, 0.067), (0.041, 0.062), (0.041, 0.052)], 80)
    turn(s, "link-face", [(0.042 * t, 0.067 - 0.0032 * t * t) for t in circle(1, 0, 12)], 96)
    lens = finish(s, "laser-window", head, (0.046, -0.016, 0.12))
    lens.rotation_euler.x = pi / 2


def mini_tracker(bus, d):
    mount = node("navigation-" + str(d), bus, (1.172 * d, -2.056, 0), d * 0.532)
    s = skin()
    clipped_pad(s, "black-rail", -0.016 * d, -0.039, 0.186, 0.281, 0.192, 0.015, 0.026)
    for sign in (-1, 1):
        box(s, "graphite", (0.074 * sign, -0.042, 0.141), (0.013, 0.145, 0.106), bevel=0.003)
        for v in (-1, 1):
            drum(s, "black-screw", 0.009, 0.186, 0.209, 10, (sign * 0.102, -0.039 + v * 0.058, 0))
    drum(s, "low-glint", 0.069, 0.111, 0.188, 48, (0.091 * d, -0.015, 0), 0.005)
    drum(s, "black-rail", 0.061, 0.102, 0.119, 48, (0.091 * d, -0.015, 0))
    finish(s, "tracker-platform", mount)
    s = skin()
    drum(s, "black-rail", 0.052, -0.034, 0.064, 64, bevel=0.003)
    turn(
        s,
        "low-glint",
        [
            (0.042, 0.051),
            (0.054, 0.053),
            (0.057, 0.065),
            (0.054, 0.067),
            (0.062, 0.137),
            (0.068, 0.139),
            (0.068, 0.146),
            (0.064, 0.151),
            (0.044, 0.151),
            (0.04, 0.145),
            (0.038, 0.055),
        ],
        64,
    )
    drum(s, "track-eye", 0.04, 0.065, 0.084, 64)
    for j in range(4):
        ring(s, "black-rail", 0.04, 0.089 + j * 0.012, 0.0027, 64)
    hood = finish(s, "sloping-baffle", mount, (-d * 0.034, -0.041, 0.109))
    hood.rotation_euler.x = pi / 2 + 0.276


def mini_optics(bus):
    finishes["link-face"] = ("686e75", 0.55, 0.144)
    mini_wheels(bus, True)
    mini_wheels(bus, False)
    for d in (-1, 1):
        mini_tracker(bus, d)
        mini_laser(bus, "forward-laser-" + str(1 if d < 0 else 2), (0.918 * d, -2.047, 0), 0)
    mini_laser(bus, "rear-laser", (-0.911, 2.044, 0), pi)
