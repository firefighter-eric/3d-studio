"""2014 unveiling mock-up. The windowed leaf rises parallel on paired lift arms."""

ROUND_COWL = True
finishes.update(
    {
        "baked-ceramic": ("f9faf9", 0.074, 0.211),
        "gold-glass": ("b89454", 0.763, 0.139),
        "warm-seam": ("dbdbc9", 0.441, 0.375),
        "show-carbon": ("222631", 0.449, 0.325),
        "show-purple": ("262681", 0.187, 0.34),
        "silk-print": ("313347", 0.209, 0.39),
        "show-skirt": ("232530", 0.201, 0.41),
    }
)


def show_entry(body, s, glass, edge):
    for d in (-1, 1):
        a, b = sorted([d * 0.347, d * edge])
        aperture_cell(s, glass, a, b, 1.951, 2.851, 0.514 * d, 2.413, 0.18, 0.263)
    # Map the outer rectangular boundary to the rounded door and its elliptical light.
    outside = []
    rays = []
    for k in range(4):
        for i in range(30):
            u = i / 30
            a, v = ((1, u), (1 - u, 1), (0, 1 - u), (u, 0))[k]
            outside.append(((2 * a - 1) * 0.347, 1.951 + 0.9 * v))
            t = (k + u - 0.5) * pi / 2
            rays.append((cos(t), sin(t)))

    def perimeter(x, y, scale, port):
        if port:
            z = 2.404 + 0.247 * scale * y
            return 0.155 * scale * x / early_radius(0, z), z
        r = scale / ((x**8 + y**8) ** 0.125)
        z = 2.401 + 0.443 * r * y
        return 0.413 * r * x / early_radius(0, z), z

    def loop(size, depth, port=False):
        return [shoulder(*perimeter(x, y, size, port), depth) for x, y in rays]

    rows = []
    for t in circle(0, 1, 12):
        row = []
        for (a, z), (x, y) in zip(outside, rays):
            u, h = perimeter(x, y, 1, False)
            row.append(shoulder(a + (u - a) * t, z + (h - z) * t))
        rows.append(row)
    loft(s, "baked-ceramic", rows)
    loft(
        s,
        "show-carbon",
        [
            loop(1, 0),
            loop(0.996, -0.014),
            loop(0.989, -0.093),
            loop(0.938, -0.137),
            loop(0.937, -0.19),
            loop(0.954, -0.221),
        ],
    )
    loft(s, "titanium", [loop(0.963, -0.104), loop(0.948, -0.133), loop(0.934, -0.139)])
    loft(s, "seal", [loop(0.937, -0.166), loop(0.927, -0.181), loop(0.936, -0.189)])
    lift = node("show-lift", body, (0, -1.165, 2.616))
    pivot = node("show-hatch", lift, (0, -0.223, -0.493), articulation="parallel-door")
    bars = skin()
    for d in (-1, 1):
        x = 0.312 * d
        for t in (0, -0.059):
            rod(bars, "carbon-satin", (x, t, 0), (x, t - 0.223, -0.493), 0.019, 22)
        for y, z in ((0, 0), (-0.223, -0.493)):
            rod(bars, "engine-alloy", (x - 0.038, y, z), (x + 0.038, y, z), 0.034, 28)
            rod(bars, "steel", (x - 0.04, y, z), (x + 0.04, y, z), 0.018, 20)
        rod(s, "show-carbon", (x, -1.165, 2.616), (d * 0.442, -1.141, 2.612), 0.031, 20)
    finish(bars, "show-lift-arms", lift)
    leaf = skin()
    for depth, paint in ((0.003, "baked-ceramic"), (-0.107, "seal")):
        rows = []
        for t in circle(0, 1, 16):
            row = []
            for x, y in rays:
                a, z = perimeter(x, y, 0.986, False)
                u, h = perimeter(x, y, 1, True)
                row.append(shoulder(a + t * (u - a), z + t * (h - z), depth))
            rows.append(row)
        loft(leaf, paint, rows if depth > 0 else rows[::-1])
    loft(leaf, "ivory", [loop(0.986, -0.108), loop(0.99, -0.015), loop(0.989, -0.002), loop(0.986, 0.003)])
    loft(leaf, "latch-alloy", [loop(1, 0.003, True), loop(0.962, -0.005, True), loop(0.934, -0.034, True)])
    loft(
        leaf,
        "gold-glass",
        [
            loop(0.965, -0.007, True),
            loop(0.615, -0.005, True),
            loop(0.266, -0.003, True),
            [shoulder(0, 2.404, -0.003)],
        ],
    )
    loft(
        leaf,
        "carbon",
        [loop(0.901, -0.031, True), loop(0.908, -0.114, True), loop(1, -0.12, True), loop(1, -0.107, True)],
    )
    loft(leaf, "gold-glass", [[shoulder(0, 2.404, -0.049)], loop(0.912, -0.049, True)])
    for d in (-1, 1):
        box(leaf, "show-carbon", (d * 0.312, -1.459, 2.123), (0.067, 0.179, 0.059), bevel=0.022)
    for a, z, w, h in ((0, 2.073, 0.224, 0.061), (0.172, 2.386, 0.056, 0.123)):
        for k, key in enumerate(("titanium", "rim", "seal")):
            wrap_patch(
                leaf, key, RED_PROFILE, a, z, w - k * 0.012, h - k * 0.012, 0.023, 0.009 + 0.006 * k, 0.006
            )
    leaf["v"] = [(x, y + 1.388, z - 2.123) for x, y, z in leaf["v"]]
    finish(leaf, "show-glazed-door", pivot)


def exhibit_feet(root, body):
    group = node("display-feet", root)
    s = skin()
    turn(
        s,
        "show-skirt",
        [
            (0, 0.171),
            (0.238, 0.176),
            (0.658, 0.204),
            (1.028, 0.257),
            (1.32, 0.322),
            (1.576, 0.392),
            (1.72, 0.451),
            (1.788, 0.492),
            (1.823, 0.531),
            (1.841, 0.578),
            (1.845, 0.644),
        ],
        232,
    )
    for d in (-1, 1):
        at = radial(pi * (d + 1) / 2, 0.688, 0)
        path = []
        for t in circle(0, tau, 72):
            x, y = at[0] + 0.134 * sin(t), at[1] + 0.134 * cos(t)
            r = sqrt(x * x + y * y)
            z = 0.204 + (r - 0.658) * (0.14324 if r > 0.658 else 0.06666)
            path.append((x, y, z - 0.0012))
        tube(s, "carbon", path, 0.0046, 8)
    finish(s, "round-display-shield", body)
    for i in range(4):
        a = pi / 4 + i * pi / 2
        if i:
            linked(master, group, "show-leg-" + str(i + 1)).rotation_euler.z = a
            continue
        s = skin()
        p = (0, -1.548, 0)
        turn(
            s,
            "carbon",
            [
                (0, 0),
                (0.174, 0),
                (0.177, 0.012),
                (0.16, 0.076),
                (0.154, 0.083),
                (0.119, 0.089),
                (0.094, 0.077),
            ],
            88,
            p,
        )
        drum(s, "brass", 0.126, 0.062, 0.087, 72, p, 0.006)
        for j in range(12):
            at = radial(j * tau / 12, 0.119, 0)
            drum(s, "steel", 0.008, 0.084, 0.098, 8, (at[0], p[1] + at[1], 0))
        rod(s, "brushed-aluminium", (0, -1.544, 0.083), (0, -1.481, 0.469), 0.057, 56)
        rod(s, "steel", (0, -1.51, 0.322), (0, -1.461, 0.64), 0.076, 56)
        rod(s, "titanium", (0, -1.512, 0.32), (0, -1.509, 0.337), 0.081, 56)
        rod(s, "show-carbon", (0, -1.481, 0.44), (0, -1.462, 0.616), 0.127, 56)
        master = finish(s, "show-leg-1", group, az=a)


def show_insignia(body):
    from math import atan2

    s = skin()

    # Convert the traced 2014 winged emblem into small curved vector strokes.
    def print_path(outline, paint="show-purple"):
        decal(
            s, paint, 0, 1.534, 1.287, [((x - 190) * 0.00285, (183 - y) * 0.00274) for x, y in outline], True
        )

    wing = [
        (81, 191),
        (73, 175),
        (68, 153),
        (69, 134),
        (77, 119),
        (91, 109),
        (113, 105),
        (132, 107),
        (151, 114),
        (156, 125),
        (168, 130),
        (191, 132),
        (202, 145),
        (181, 142),
        (166, 147),
        (160, 142),
        (152, 137),
        (140, 137),
        (127, 142),
        (133, 131),
        (132, 124),
        (121, 121),
        (104, 125),
        (91, 133),
        (82, 147),
        (79, 165),
    ]
    print_path(wing)
    print_path(
        [
            (239, 130),
            (252, 129),
            (261, 121),
            (264, 110),
            (274, 106),
            (286, 109),
            (300, 116),
            (312, 129),
            (322, 144),
            (327, 163),
            (326, 189),
            (320, 156),
            (306, 140),
            (295, 134),
            (286, 134),
            (285, 142),
            (292, 154),
            (279, 145),
            (270, 143),
            (269, 152),
            (260, 146),
            (250, 146),
        ]
    )
    print_path(
        [
            (186, 67),
            (205, 72),
            (211, 65),
            (216, 72),
            (229, 76),
            (233, 87),
            (242, 111),
            (239, 117),
            (228, 108),
            (216, 105),
            (204, 98),
            (203, 109),
            (208, 128),
            (222, 141),
            (204, 139),
            (192, 127),
            (185, 110),
            (185, 98),
            (195, 89),
            (182, 91),
            (196, 82),
            (178, 75),
            (201, 77),
        ]
    )
    print_path([(216, 93), (223, 95), (226, 100), (220, 99)], "ivory")
    print_path(
        [
            (206, 108),
            (218, 123),
            (241, 136),
            (249, 145),
            (250, 153),
            (245, 162),
            (245, 151),
            (238, 142),
            (211, 124),
        ]
    )
    print_path(
        [
            (127, 216),
            (147, 214),
            (162, 228),
            (187, 242),
            (213, 244),
            (238, 239),
            (276, 221),
            (288, 218),
            (300, 221),
            (311, 229),
            (316, 242),
            (315, 251),
            (309, 264),
            (295, 271),
            (277, 272),
            (266, 268),
            (282, 268),
            (299, 262),
            (308, 256),
            (312, 244),
            (310, 235),
            (302, 227),
            (291, 224),
            (283, 223),
            (258, 234),
            (231, 247),
            (213, 252),
            (188, 253),
            (164, 245),
            (141, 230),
        ]
    )
    capsule_stencil(s, 1.536, 0, 1.281, "DRAGON", 0.078, 0.063, 0.108, "silk-print")
    spacex(s, 0, 1.535, 3.337, 0.167, False, "navy", "enamel", "titanium")
    for a in (-1.031, 1.031):
        flag(s, a, 1.534, 2.319, 0.474)
    for i, (x, y, z) in enumerate(s["v"]):
        t = atan2(x, -y)
        f = 1 + (early_radius(t, z) - 1.525) / sqrt(x * x + y * y)
        s["v"][i] = (f * x, f * y, z)
    for x in (-0.05, 0.05):
        for j in range(4):
            a = 0.368 + x
            z = 0.718 + j * 0.083
            bolt(s, "latch-alloy", a, 1.831, z, 0.032, 0.022, n=20)
            bolt(s, "show-carbon", a, 1.849, z, 0.023, 0.012, n=16)
            bolt(s, "steel", a, 1.857, z, 0.014, 0.011, n=6)
    panel_joint(s, 0.368, 0.843, 0.316, 0.353, 0.019, 0.003, "ivory")
    ring(s, "warm-seam", 0.964, 3.716, 0.006, 196)
    finish(s, "show-graphics", body)


def show_dragon(root):
    shell = node("v2-exhibit", root, (0, 0, 0.15))
    shell.scale.z = 0.95
    early_sidewall(shell, False, open_front=True)
    frame, windows = skin(), skin()
    show_entry(shell, frame, windows, BAY_AZ - bay_angle(1.951))
    finish(frame, "entry-surround", shell)
    finish(windows, "entry-lights", shell, front=2)
    pod_set(shell)
    exhibit_feet(root, shell)
    show_insignia(shell)
    show_cabin(shell)
