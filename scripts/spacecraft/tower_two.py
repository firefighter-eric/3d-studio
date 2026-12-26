"""Tower 2 as seen at Flight 16. Fixed assets only; carriage and SQD have separate rigs."""

finishes.update(
    {
        "t2-board": ("afa79c", 0.02, 0.852),
        "t2-form": ("aca59b", 0.018, 0.836),
        "t2-fresh": ("b2aba0", 0.023, 0.819),
    }
)


def t2_plinth(root):
    s = skin()

    def footprint(x, y, z, b):
        return [
            (x - b, -y, z),
            (x, -y + b, z),
            (x, y - b, z),
            (x - b, y, z),
            (-x + b, y, z),
            (-x, y - b, z),
            (-x, -y + b, z),
            (-x + b, -y, z),
        ]

    loft(
        s,
        "sb-base",
        [
            footprint(x, y, z, b)
            for x, y, z, b in (
                (9.155, 9.254, 0, 0.524),
                (9.155, 9.254, 1.566, 0.524),
                (8.83, 8.97, 2.176, 0.496),
                (8.83, 8.97, 10.612, 0.496),
                (8.672, 8.812, 11.006, 0.442),
            )
        ],
        smooth=False,
        caps=True,
    )
    box(s, "sb-concrete", (0, 0, 11.174), (17.379, 17.642, 0.448), bevel=0.067)
    for side in (-1, 1):
        for d in (-1, 1):
            sb_box_joint(s, d * T2_LEG, side * T2_LEG, 11.365, 2.864, 2.861, 0.096)
    for j in range(4):
        a = j * pi / 2
        r = 8.97 if not j % 2 else 8.83
        for k in range(6):
            for i in range(5):
                x = (k - 2.5) * 2.722
                h = 2.997 + 1.667 * i
                key = ("sb-concrete", "t2-form", "t2-board", "t2-fresh", "t2-board")[
                    (k * k + i * 11 + k * i * 13 + j * 31) % 5
                ]
                plate(s, key, a, r, h, 2.712, 1.652, 0.073, 0.018, x)
                for dx in (-0.939, 0.939):
                    for dz in (-0.568, 0.568):
                        bolt(s, "sb-expansion", a, r + 0.036, h + dz, 0.032, 0.016, x + dx)
        for h in (2.181, 5.512, 8.846, 10.515):
            plate(s, "sb-expansion", a, r + 0.039, h, 16.463, 0.014, 0.014)
        for u in (-1, 1):
            plate(s, "t2-form", a, r + 0.027, 6.407, 0.282, 8.48, 0.178, 0.033, u * 8.136)
    for d in (-1, 1):
        x1 = 6.487 * d
        sb_line(s, "t2-board", (x1, 12.262, 11.311), (x1, 22.577, 4.036), 0.139, 0.197)
        box(s, "sb-base", (x1, 15.841, 0.388), (0.182, 13.293, 0.767), bevel=0.026)
        for k in range(7):
            y = 9.713 + k * 1.871
            h = min(10.919, 11.11 - 0.705 * (y - 12.227))
            box(s, "sb-base", (x1, y, h / 2), (0.183, 0.029, h), bevel=0.005)
        for i in range(13):
            y = 9.371 + i * 0.958
            for k in range(3):
                bolt(s, "sb-base", d * pi / 2, 6.457, 1.107 + k * 1.019, 0.039, 0.016, y * d)
    for x in (-6.51, 6.51):
        for j in range(5):
            box(s, "sb-expansion", (x, -9.153, 1.219 + 1.922 * j), (1.164, 0.619, 0.698), bevel=0.058)
        for i in range(23):
            box(s, "sb-zinc", (x, -9.481, 1.549 + 0.358 * i), (1.104, 0.226, 0.054), bevel=0.013)
    # Chamfered shelter projecting behind the tower.
    loft(
        s,
        "sb-concrete",
        [
            [(x, y, h) for x, y in ((-6.452, 8.61), (6.452, 8.61), (6.452, v), (-6.452, v))]
            for v, h in ((22.542, 0), (22.542, 4.014), (12.288, 11.309))
        ],
        caps=True,
        smooth=False,
    )
    for i in range(6):
        sb_line(
            s,
            "sb-base",
            (-6.202, 13.121 + i * 1.647, 10.769 - i * 1.174),
            (6.202, 13.121 + i * 1.647, 10.769 - i * 1.174),
            0.071,
            0.05,
        )
    for x in (-3.149, 3.149):
        box(s, "sb-shadow", (x, 22.559, 1.916), (5.63, 0.092, 3.857), bevel=0.021)
        for i in range(12):
            box(s, "sb-shoe", (x, 22.613, 0.193 + i * 0.309), (5.557, 0.086, 0.282), bevel=0.021)
        for d in (-1, 1):
            box(s, "sb-flange", (x + d * 2.754, 22.691, 1.97), (0.195, 0.318, 3.94), bevel=0.018)
        box(s, "sb-zinc", (x, 22.708, 3.854), (5.717, 0.474, 0.138), bevel=0.038)
        box(s, "sb-ivory", (x, 22.926, 3.824), (1.628, 0.172, 0.092), bevel=0.012)
    finish(s, "t2-plinth", root)


def t2_cladding(root):
    curtain = node("t2-curtain", root, (0, 0, T2_SILL), hideOnInspection=True)
    s = skin()
    p = T2_PITCH
    # Thin seams, folded edges and a recessed centre panel on the hot face.
    for j in range(9):
        x = (j - 4) * 1.201
        key = ("sb-rail", "sb-shoe", "sb-rail", "sb-zinc", "sb-rail")[j % 5]
        box(s, key, (x, -6.484, p / 2), (1.187, 0.13, p - 0.018), bevel=0.026)
        for d in (-1, 1):
            box(s, "sb-shoe", (x + d * 0.562, -6.58, p / 2), (0.067, 0.134, p - 0.023), bevel=0.017)
        for k in range(6):
            for d in (-1, 1):
                bolt(s, "sb-zinc", 0, 6.645, 0.403 + k * 1.211, 0.02, 0.015, x + d * 0.562)
    for h in (0.067, p - 0.067):
        box(s, "sb-flange", (0, -6.628, h), (10.796, 0.195, 0.133), bevel=0.016)
        box(s, "sb-cap", (0, -6.722, h + 0.039), (10.793, 0.019, 0.027))
    screen = finish(s, "t2-screen-01", curtain)
    for i in range(1, 10):
        sb_link(screen, curtain, "t2-screen", i + 1, (0, 0, i * p))
    s = skin()
    for d in (-1, 1):
        for j in range(3):
            y = -4.437 + j * 1.533
            box(s, "sb-rail", (d * 6.284, y, p / 2), (0.148, 1.519, p - 0.016), bevel=0.027)
            box(s, "sb-shoe", (d * 6.431, y + 0.733, p / 2), (0.171, 0.048, p - 0.021), bevel=0.014)
        box(s, "sb-shadow", (d * 6.388, -2.934, 0.132), (0.159, 4.626, 0.207), bevel=0.019)
    half = finish(s, "t2-side-01", curtain)
    for i in range(1, 9):
        sb_link(half, curtain, "t2-side", i + 1, (0, 0, i * p))


def t2_sheaves(crown):
    s = skin()
    # Two flared flanges enclose a continuous cable groove on each wheel.
    turn(
        s,
        "sb-shoe",
        [
            (0.27, -0.164),
            (0.411, -0.176),
            (0.464, -0.108),
            (1.021, -0.091),
            (1.038, -0.173),
            (1.139, -0.174),
            (1.141, -0.104),
            (1.043, -0.062),
            (1.019, 0),
            (1.043, 0.062),
            (1.141, 0.104),
            (1.139, 0.174),
            (1.038, 0.173),
            (1.021, 0.091),
            (0.464, 0.108),
            (0.411, 0.176),
            (0.27, 0.164),
        ],
        52,
    )
    for i in range(10):
        a = i * tau / 10
        for d in (-1, 1):
            plate(s, "sb-primer", a, 0.697, d * 0.104, 0.104, 0.073, 0.637, 0.016)
            drum(s, "sb-zinc", 0.043, d * 0.164 - 0.033, d * 0.164 + 0.033, 8, radial(a, 0.325, 0))
    drum(s, "sb-rail", 0.277, -0.217, 0.217, 35, bevel=0.024)
    wheel = finish(s, "t2-block-01", crown)
    wheel.rotation_euler.y = pi / 2
    for i in range(16):
        item = wheel if not i else linked(wheel, crown, f"t2-block-{i + 1:02d}")
        item.location = ((1 if i < 8 else -1) * (3.531 + (i % 8) * 0.406), -9.114, 3.359)


def t2_crown(root):
    top = node("t2-hoist-house", root, (0, 0, T2_ROOF))
    s = skin()
    for x in (-T2_LEG, T2_LEG):
        for y in (-T2_LEG, T2_LEG):
            box(s, "sb-rail", (x, y, 4.21), (1.523, 1.523, 8.428), bevel=0.067)
            sb_box_joint(s, x, y, 7.944, 1.843, 1.847, 0.199)
        for h in (0.354, 7.783):
            sb_line(s, "sb-primer", (x, -12.96, h), (x, 6.514, h), 1.128, 0.826, True)
        for d in (-1, 1):
            sb_line(s, "sb-shoe", (x, -5.91 * d, 0.837), (x, 5.924 * d, 7.272), 0.546, 0.667)
        sb_line(s, "sb-primer", (x, -12.272, 0.51), (x, -5.934, 7.723), 0.695, 0.861)
        box(s, "sb-shoe", (x, -12.416, 4.111), (0.811, 0.891, 7.539), bevel=0.061)
    for y in (-12.5, -6, 0, 6):
        for z in (0.219, 7.943):
            sb_line(s, "sb-flange", (-6.361, y, z), (6.361, y, z), 0.816, 0.741, True)
    covers = skin()
    for y in (-12.862, 6.402):
        for j in range(24):
            u = (j - 11.5) * 0.519
            box(covers, "sb-rail" if j % 3 else "sb-shoe", (u, y, 4.199), (0.506, 0.211, 6.772), bevel=0.018)
            box(covers, "sb-zinc", (u + 0.235, y - 0.124, 4.241), (0.038, 0.151, 6.72))
        for z in (0.899, 1.277, 7.168):
            box(covers, "sb-flange", (0, y - 0.142, z), (12.713, 0.195, 0.203), bevel=0.018)
    for i in range(4):
        x, y = (6.277 if i % 2 else -6.277), (-12.534 if i // 2 else 5.769)
        drum(s, "sb-shadow", 0.128, 8.403, 10.272, 24, (x, y, 0))
        drum(s, "sb-zinc", 0.171, 10.178, 10.304, 24, (x, y, 0), bevel=0.017)
        drum(s, "sb-red", 0.123, 10.286, 10.478, 22, (x, y, 0), bevel=0.055)
    sb_walk(s, 0, -3.17, 8.461, 13.534, 19.992, "frbl", False)
    for j in range(28):
        x = (j - 13.5) * 0.481
        box(s, "sb-zinc", (x, -3.121, 8.491), (0.048, 19.769, 0.061))
    for i in range(4):
        x = -4.176 + i * 2.784
        box(s, "sb-shoe", (x, 2.455, 8.836), (1.536, 2.398, 0.728), bevel=0.057)
        for j in range(13):
            y = 1.398 + 0.169 * j
            box(s, "sb-flange", (x, y, 9.206), (1.39, 0.099, 0.025))
    for d in (-1, 1):
        sb_walk(s, d * 5.391, -3.226, 0.465, 1.744, 17.48, "frbl")
        for j in range(12):
            box(covers, "sb-shoe", (d * 6.539, -6.481 - 0.49 * j, 4.209), (0.18, 0.478, 6.917), bevel=0.018)
        sb_guard(s, (d * 6.759, -12.905, 7.53), (d * 6.759, 6.572, 7.53))
    for j in range(21):
        x = -6.005 + j * 0.598
        box(s, "sb-shadow", (x, -13.111, 7.842), (0.404, 0.123, 0.271), bevel=0.018)
    finish(covers, "t2-hoist-doors", top, hideOnInspection=True)
    finish(s, "t2-crown-and-overhang", top)
    t2_sheaves(top)
    s = skin()
    for x in (-3.312, 3.312):
        sb_line(s, "sb-flange", (x, -11.819, 1.369), (x, -6.457, 1.369), 0.567, 0.527)
        rod(s, "sb-rail", (x, -9.114, 3.359), (x * 1.932, -9.114, 3.359), 0.237, 32)
        for u in (1, 1.952):
            for v in (-1, 1):
                sb_line(
                    s,
                    "sb-shoe",
                    (x * u, -9.114, 3.357),
                    (x * u, -9.114 + v * 1.403, 0.483),
                    0.238,
                    0.568,
                    True,
                )
    finish(s, "t2-crown-bearings", top)
    s = skin()
    # Scale the straight fall only. The wrap stays over the fixed crown pulley.
    drop = node("t2-hoist-fall", top, (0, 0, 3.359), freeLength=11.02, endZ=126.859)
    for a in range(6):
        angle = a * tau / 6
        x, y = 0.049 * cos(angle), 0.049 * sin(angle)
        rod(s, "sb-cable", (x, y, -11.02), (x, y, 0), 0.028, 7)
    for j in range(5):
        angle = (j + 0.5) * tau / 5
        x, y = 0.046 * cos(angle), 0.046 * sin(angle)
        rod(s, "sb-cable", (x, y + 2.158, -11.02), (x, y + 2.158, 0), 0.031, 7)
    master = finish(s, "t2-rope-01", drop)
    s = skin()
    path = [(0, 1.079 - 1.079 * cos(t), 3.359 + 1.079 * sin(t)) for t in circle(0, pi, 28)]
    tube(s, "sb-cable", path, 0.072, 10)
    crown_wrap = finish(s, "t2-wrap-01", top)
    for i in range(16):
        rope = master if not i else linked(master, drop, f"t2-rope-{i + 1:02d}")
        wrap = crown_wrap if not i else linked(crown_wrap, top, f"t2-wrap-{i + 1:02d}")
        rope.location = ((1 if i < 8 else -1) * (3.531 + (i % 8) * 0.406), -10.193, 0)
        wrap.location = rope.location.copy()
    end = node("t2-hoist-end", top, (0, 0, 3.359 - 11.02), articulation="carriage")
    s = skin()
    for d in (-1, 1):
        x = d * 4.952
        box(s, "sb-flange", (x, -9.114, -0.152), (3.451, 2.625, 0.423), bevel=0.059)
        rod(s, "sb-rail", (x - 1.849, -9.114, -0.497), (x + 1.849, -9.114, -0.497), 0.318, 34)
        for j in range(8):
            u = d * (3.531 + j * 0.406)
            for y in (-10.193, -8.035):
                drum(s, "sb-shoe", 0.129, -0.138, 0.374, 16, (u, y, 0), bevel=0.02)
                drum(s, "sb-zinc", 0.153, 0.214, 0.296, 16, (u, y, 0))
            box(s, "sb-primer", (u, -9.114, -0.626), (0.23, 1.42, 0.812), bevel=0.045)
    finish(s, "t2-hoist-pickups", end)


def t2_service(root):
    s = skin()
    for d in (-1, 1):
        for j in range(4):
            y = -9.962 + j * 0.73
            sb_line(s, "sb-primer", (d * 3.207, y, 11.418), (d * 7.206, y, 11.418), 0.287, 0.35, True)
        sb_box_joint(s, d * 5.008, -9.152, 11.743, 3.709, 3.038, 0.476)
    for j in (11, 15, 18):
        h = T2_SILL + T2_PITCH * j
        sb_walk(s, -7.298, 0, h, 1.32, 13.344, "flb")
        for y in (-4.852, 0, 4.852):
            sb_line(s, "sb-shoe", (-7.977, y, h - 0.233), (-5.82, y, h - 1.981), 0.123, 0.176)
    finish(s, "t2-catwalks", root)
    s = skin()
    box(s, "sb-shadow", (0, 0, 1.415), (2.416, 2.644, 2.86), bevel=0.083)
    for j in range(2):
        box(s, "sb-zinc", ((j - 0.5) * 1.107, -1.348, 1.329), (1.08, 0.107, 2.505), bevel=0.024)
        box(s, "sb-glass", ((j - 0.5) * 1.107, -1.415, 1.672), (0.609, 0.039, 0.611), bevel=0.016)
    sb_guard(s, (-1.249, 1.234, 2.906), (1.249, 1.234, 2.906))
    finish(s, "t2-lift", root, (2.463, -1.391, T2_SILL + T2_PITCH * 4), articulation="elevator")


def flight16_tower(root):
    plan = 0.93
    tower = node("tower-2", root, vehicleAxisY=-24.35, trackX=T2_LEG * plan, guideY=-7.422 * plan)
    tower.scale = (plan, plan, 1)
    t2_plinth(tower)
    t2_body(tower)
    t2_cladding(tower)
    t2_crown(tower)
    t2_service(tower)
