"""C207 on Polaris Dawn, September 2024. Viewer poses live on separate pivots."""

finishes.update(
    {
        "eva-dark": ("272a32", 0.39, 0.424),
        "eva-rail": ("838995", 0.749, 0.257),
        "eva-pad": ("41424c", 0.078, 0.644),
        "eva-lining": ("e4e3de", 0.03, 0.563),
        "eva-cover": ("b8bcc5", 0.455, 0.371),
        "eva-seal": ("424854", 0.279, 0.524),
        "terminal-lens": ("144160", 0.574, 0.133),
    }
)


def skywalker(top):
    s = skin()
    turn(
        s,
        "eva-dark",
        [
            (0.529, 6.879),
            (0.608, 6.879),
            (0.652, 6.903),
            (0.663, 6.91),
            (0.66, 6.925),
            (0.629, 6.939),
            (0.575, 6.938),
            (0.552, 6.929),
            (0.544, 6.911),
            (0.529, 6.879),
        ],
        184,
    )
    turn(
        s,
        "eva-rail",
        [
            (0.578, 6.929),
            (0.576, 6.944),
            (0.547, 6.944),
            (0.536, 6.935),
            (0.529, 6.916),
            (0.523, 6.896),
            (0.524, 6.732),
            (0.56, 6.71),
        ],
        166,
    )
    ring(s, "titanium", 0.641, 6.931, 0.005, 182)
    ring(s, "steel", 0.55, 6.941, 0.004, 166)
    for i in range(44):
        a = tau * i / 44
        p = radial(a, 0.62, 0)
        drum(s, "engine-alloy", 0.012, 6.93, 6.939, 12, p)
        drum(s, "steel", 0.0065, 6.938, 6.942, 6, p)
    finish(s, "eva-sill", top)
    for sign in (-1, 1):
        s = skin()
        for y in (-0.398, 0.409):
            x = 0.378 if y > 0 else 0.404
            box(s, "titanium", (sign * x, y, 6.939), (0.092, 0.094, 0.049), 0.73 * sign, 0.012)
            drum(s, "steel", 0.028, 6.957, 6.981, 32, (sign * x, y, 0), 0.004)
        # Bent side handholds and lower curved return seen from the cover camera.
        pipe(
            s,
            "eva-rail",
            [
                (sign * x, y, z)
                for x, y, z in [
                    (0.404, -0.398, 6.939),
                    (0.391, -0.358, 7.061),
                    (0.366, -0.295, 7.192),
                    (0.349, -0.202, 7.285),
                    (0.341, -0.126, 7.312),
                    (0.337, 0.187, 7.312),
                    (0.341, 0.245, 7.294),
                    (0.352, 0.29, 7.243),
                    (0.379, 0.408, 6.96),
                ]
            ],
            0.012,
            18,
        )
        pipe(
            s,
            "eva-rail",
            [
                (sign * x, y, z)
                for x, y, z in [
                    (0.374, 0.376, 7.036),
                    (0.384, 0.271, 7.095),
                    (0.393, 0.12, 7.114),
                    (0.398, -0.134, 7.13),
                    (0.374, -0.292, 7.168),
                ]
            ],
            0.009,
            14,
        )
        for x, y, z in ((0.363, 0.339, 7.122), (0.389, -0.342, 7.096)):
            rod(s, "steel", (sign * x - 0.017, y, z), (sign * x + 0.017, y, z), 0.015, 12)
        finish(s, "port-rail" if sign < 0 else "starboard-rail", top)
    s = skin()
    pipe(
        s,
        "eva-rail",
        [
            (-0.382, -0.39, 6.957),
            (-0.332, -0.428, 7.027),
            (-0.19, -0.513, 7.067),
            (0, -0.536, 7.079),
            (0.19, -0.513, 7.067),
            (0.332, -0.428, 7.027),
            (0.382, -0.39, 6.957),
        ],
        0.013,
        18,
    )
    # A short curved guard across the far edge of the opening.
    turn(
        s,
        "eva-cover",
        [
            (0.512, 6.94),
            (0.548, 6.94),
            (0.553, 7.042),
            (0.552, 7.064),
            (0.537, 7.077),
            (0.526, 7.077),
            (0.512, 7.058),
            (0.512, 6.94),
        ],
        46,
        arc=(-0.389, 0.389),
    )
    for d in (-1, 1):
        plate(s, "eva-dark", d * 0.352, 0.538, 7.002, 0.031, 0.13, 0.043, 0.006)
        bolt(s, "steel", d * 0.352, 0.557, 7.026, 0.006, 0.009, n=9)
    finish(s, "bridge-grip", top)


def hatch_lining(cabin):
    s = skin()
    turn(
        s,
        "eva-seal",
        [
            (0.525, 6.861),
            (0.516, 6.83),
            (0.51, 6.578),
            (0.505, 6.558),
            (0.505, 6.522),
            (0.531, 6.51),
            (0.612, 6.524),
        ],
        164,
    )
    for z in (6.568, 6.724, 6.813):
        ring(s, "eva-dark", 0.518, z, 0.011, 154)
    turn(
        s,
        "eva-lining",
        [
            (0.512, 6.557),
            (0.487, 6.545),
            (0.487, 6.529),
            (0.496, 6.52),
            (0.612, 6.485),
            (0.785, 6.444),
            (0.963, 6.373),
            (1.091, 6.244),
            (1.151, 6.054),
            (1.202, 5.876),
            (1.237, 5.499),
            (1.243, 5.167),
        ],
        176,
    )
    # Scalloped inner rim, textile covers and socket heads.
    for j in range(34):
        a = tau * j / 34
        drum(s, "titanium", 0.006, 6.489, 6.517, 8, radial(a, 0.566, 0))
        plate(s, "eva-cover", a, 0.513, 6.659, 0.077, 0.114, 0.013, 0.006)
        for d in (-1, 1):
            bolt(s, "latch-alloy", a, 0.504, 6.652 + d * 0.043, 0.005, 0.008, n=8)
    for j in range(26):
        a = tau * j / 26
        tube(
            s,
            "ivory",
            [
                radial(a, r, z)
                for r, z in (
                    (0.783, 6.441),
                    (0.959, 6.37),
                    (1.087, 6.242),
                    (1.149, 6.053),
                    (1.199, 5.876),
                    (1.232, 5.507),
                )
            ],
            0.004,
            8,
        )
    for az in (-0.67, -2.333, 2.81):
        pipe(
            s,
            "eva-dark",
            [
                radial(az + x, r, z)
                for x, r, z in [
                    (-0.236, 0.713, 6.473),
                    (-0.248, 0.71, 6.377),
                    (-0.192, 0.704, 6.344),
                    (0.178, 0.704, 6.344),
                    (0.227, 0.71, 6.379),
                    (0.23, 0.713, 6.475),
                ]
            ],
            0.023,
            16,
        )
    for h in (6.639, 6.78):
        for d in (-1, 1):
            pipe(
                s,
                "eva-dark",
                [(d * 0.482, -0.153, h), (d * 0.429, -0.14, h), (d * 0.419, 0.114, h), (d * 0.473, 0.16, h)],
                0.013,
                14,
            )
            box(s, "eva-pad", (d * 0.433, -0.014, h), (0.047, 0.172, 0.034), bevel=0.009)
    finish(s, "inside-coaming", cabin)


def eva_door(cabin):
    # The leaf swings into the cabin. The stationary bearing sits below the white lip.
    x, h = 0.559, 6.459
    s = skin()
    for side in (-1, 1):
        y = 0.133 * side
        box(s, "eva-cover", (0.579, y, 6.488), (0.066, 0.074, 0.076), bevel=0.009)
        rod(s, "titanium", (x, y - 0.036, h), (x, y + 0.036, h), 0.033, 36)
    rod(s, "steel", (x, -0.191, h), (x, 0.191, h), 0.015, 24)
    drum(s, "eva-pad", 1.24, 5.147, 5.179, 128)
    ring(s, "eva-cover", 1.193, 5.21, 0.049, 146)
    finish(s, "hatch-bearing", cabin)
    leaf = node("eva-hatch-pivot", cabin, (x, 0, h))
    s = skin()
    drum(s, "eva-cover", 0.53, -0.033, 0.039, 182, bevel=0.015)
    drum(s, "eva-lining", 0.469, 0.032, 0.056, 172, bevel=0.008)
    ring(s, "eva-seal", 0.506, 0.04, 0.011, 176)
    ring(s, "steel", 0.485, 0.042, 0.006, 164)
    drum(s, "eva-dark", 0.501, -0.064, -0.019, 182, bevel=0.01)
    drum(s, "eva-pad", 0.456, -0.067, -0.06, 176)
    for d in (-1, 1):
        drum(s, "titanium", 0.132, d * 0.059 - 0.015, d * 0.059 + 0.016, 88, bevel=0.009)
        drum(s, "optical-port", 0.106, d * 0.066 - 0.012, d * 0.066 + 0.012, 86)
        ring(s, "eva-dark", 0.116, d * 0.072, 0.009, 94)
        box(s, "latch-alloy", (0.506, d * 0.069, 0), (0.135, 0.043, 0.035), bevel=0.006)
        rod(s, "titanium", (x, d * 0.043, 0), (x, d * 0.095, 0), 0.027, 30)
    for j in range(30):
        a = (j + 0.5) * tau / 30
        p = radial(a, 0.444, 0)
        drum(s, "latch-alloy", 0.009, 0.055, 0.061, 10, p)
        drum(s, "eva-dark", 0.006, 0.06, 0.063, 6, p)
        drum(s, "titanium", 0.008, -0.07, -0.065, 10, p)
    for d in (-1, 1):
        pipe(
            s,
            "eva-rail",
            [
                (d * 0.29, y, z)
                for y, z in (
                    (-0.122, -0.065),
                    (-0.111, -0.123),
                    (-0.082, -0.141),
                    (0.082, -0.141),
                    (0.111, -0.123),
                    (0.122, -0.065),
                )
            ],
            0.014,
            16,
        )
        rod(s, "eva-dark", (d * 0.29, -0.083, -0.14), (d * 0.29, 0.083, -0.14), 0.018, 20)
    pipe(
        s,
        "steel",
        [(-0.35, -0.157, 0.052), (-0.34, -0.135, 0.109), (-0.337, 0.122, 0.109), (-0.35, 0.147, 0.052)],
        0.013,
        16,
    )
    finish(s, "eva-hatch-disc", leaf, (-x, 0, 0))


def terminal(trunk):
    # Optical link demonstrator. Housing and installation angle are illustrative.
    s = skin()
    for d in (-1, 1):
        box(s, "foil-silver", (d * 0.177, -0.374, 0.251), (0.109, 0.212, 0.51), bevel=0.022)
        rod(s, "brushed-aluminium", (d * 0.181, -0.342, 0.046), (d * 0.187, 0.104, 0.314), 0.021, 12)
        box(s, "trunk-frame", (d * 0.187, -0.117, 0.301), (0.042, 0.511, 0.179), bevel=0.016)
    box(s, "eva-cover", (0, 0, 0.266), (0.353, 0.346, 0.275), bevel=0.033)
    drum(s, "titanium", 0.149, 0.111, 0.176, 72, bevel=0.018)
    turn(
        s,
        "eva-dark",
        [(0.088, 0.134), (0.092, 0.022), (0.106, -0.034), (0.118, -0.034), (0.123, 0.064), (0.121, 0.126)],
        80,
    )
    ring(s, "steel", 0.117, -0.028, 0.006, 92)
    drum(s, "terminal-lens", 0.091, 0.03, 0.041, 74, bevel=0.003)
    for j in range(14):
        box(s, "trunk-frame", ((j - 6.5) * 0.022, 0, 0.427), (0.009, 0.267, 0.067), bevel=0.004)
    finish(s, "trunk-terminal", trunk, radial(0.41, 1.26, 0.627), 0.41)


def polaris_dawn(root):
    trunk = d2_trunk(root)
    terminal(trunk)
    capsule = node("dragon-capsule", root, resilience=True)
    d2_hull(capsule, True)
    d2_doors(capsule)
    c207_markings(capsule, "polaris-markings")
    nose_cover(capsule)
    deck = node("forward-bay", capsule)
    docking_deck(deck)
    skywalker(node("skywalker", deck))
    cabin = node("eva-entry", capsule)
    hatch_lining(cabin)
    eva_door(cabin)
