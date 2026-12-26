"""External B23 details for ascent and the Tower 2 return, December 2026."""


def b23_service(parent):
    # The tower camera sees a pair of small closures and the vertical
    # umbilical fairing between the two load-bearing grid fins.
    s = skin()
    for side in (-1, 1):
        a = pi + 0.359 * side
        h = 68.172
        for r, w, l, key in (
            (4.458, 0.381, 0.087, "weld"),
            (4.536, 0.27, 0.062, "f16-dressed-steel"),
            (4.593, 0.111, 0.053, "f16-graphite"),
        ):
            bolt(s, key, a, r, h, w, l, n=36)
        for k in range(16):
            b = k * pi / 8
            bolt(s, "titanium", a + 0.069 * sin(b), 4.535, h + 0.31 * cos(b), 0.014, 0.028)
    a = pi - 0.157
    for j in range(2):
        dx = (j - 0.5) * 0.137
        pipe(
            s,
            "steel",
            [
                radial(a, r, z, dx)
                for r, z in (
                    (4.447, 61.601),
                    (4.655, 61.776),
                    (4.661, 67.338),
                    (4.749, 67.721),
                    (4.461, 68.046),
                )
            ],
            0.054,
            14,
        )
    for z in (62.039, 63.379, 64.991, 66.492, 67.41):
        plate(s, "engine-alloy", a, 4.589, z, 0.349, 0.094, 0.249, 0.017)
        for d in (-1, 1):
            bolt(s, "f16-dressed-steel", a, 4.709, z, 0.02, 0.031, 0.137 * d)
    for az, h in (
        (-0.462, 63.211),
        (0.651, 67.491),
        (-2.304, 49.221),
        (2.506, 32.545),
        (0.42, 29.3),
        (-0.748, 23.77),
    ):
        service_cover(s, az, h, 0.442, 0.576, 4.515)
    finish(s, "b23-service-boxes", parent)
    # Fastener and heat marks around the crown brackets.
    s = skin()
    for k in range(8):
        for d in (-1, 1):
            x = (k - 3.5) * 0.041
            bolt(s, "f16-tack", 0, 4.489, 72.069 + 0.048 * d, 0.018, 0.027, x)
            for j in range(4):
                bolt(s, "f16-heat", 0, 4.485, 68.497 + 0.125 * j, 0.014, 0.031, (0.21 + 0.041 * k) * d)
    for d in (-1, 1):
        plate(s, "f16-graphite", 0, 4.483, 68.794, 0.095, 0.718, 0.091, 0.011, d * 0.146)
    flight16_repeat(parent, "b23-clip-rows", s, 20)

    s = skin()
    # Indexing marks in the two short vertical rows on either side
    # of the aft weld, and a lighter pattern along the top shoulder.
    for d in (-1, 1):
        for start, n in ((4.391, 18), (23.073, 8), (58.009, 12), (66.149, 17)):
            for i in range(n):
                bolt(
                    s,
                    "f16-tack" if i % 4 else "steel-C",
                    0,
                    4.495,
                    start + i * 0.094,
                    0.013,
                    0.016,
                    d * 0.053,
                )
        for z in (5.656, 12.113, 26.931, 32.125, 48.151, 60.337, 63.183):
            bolt(s, "weld", 0, 4.486, z, 0.022, 0.028, d * 0.04, 8)
    flight16_repeat(parent, "b23-skirt-spots", s, 60, 0.014)


def b23_chines(parent):
    # Catch footage shows a narrow, striated strip and a bright crease
    # following the angled edge of each fairing. Keep long and short runs.
    for i, az in enumerate((1.027, 2.798, -2.798, -1.027), 1):
        z1 = 30.332 if abs(az) > 2 else 22.97
        group = node(f"b23-chine-{i}", parent, az=az)
        s = skin()
        for d in (-1, 1):
            x = 0.17 * d
            rod(s, "f16-edge", radial(0, 5.822, 4.664, x), radial(0, 5.822, z1 - 2.061, x), 0.022, 10)
            path = [
                radial(0, r, z1 - 1.49 * (r - 4.477), x * width)
                for r, width in ((4.514, 3.49), (5.21, 2.33), (5.75, 1.3), (5.83, 1))
            ]
            tube(s, "f16-blue-steel", path, 0.026, 12)
        for j in range(round((z1 - 6.91) / 0.378)):
            z = 4.826 + 0.378 * j
            plate(s, "weld" if j % 4 else "f16-edge", 0, 5.829, z, 0.322, 0.017, 0.018, 0.004)
            for d in (-1, 1):
                bolt(s, "f16-heat", 0, 5.832, z + 0.052, 0.011, 0.014, 0.129 * d)
        for h in (5.215, 9.749, z1 - 3.124):
            service_cover(s, 0, h, 0.269, 0.41, 5.827)
        finish(s, f"b23-chine-ridges-{i}", group)


def b23_quick_plates(parent):
    # The pad approaches between the two short chines, on the side
    # away from Tower 2. These are exterior faces only, not plumbing diagrams.
    pair = node("b23-tail-interfaces", parent, faceRadius=4.749, halfAngle=0.316, centerZ=5.034)
    s = skin()

    def casing(key, r, end, scale):
        outline = [
            (-0.261, -0.426),
            (0.261, -0.426),
            (0.373, -0.311),
            (0.408, -0.145),
            (0.408, 0.218),
            (0.283, 0.741),
            (0.188, 0.841),
            (-0.188, 0.841),
            (-0.283, 0.741),
            (-0.408, 0.218),
            (-0.408, -0.145),
            (-0.373, -0.311),
        ]
        rows = [
            [(x * size, -y, z * size) for x, z in outline]
            for y, size in ((r, scale * 0.98), (r + 0.011, scale), (end - 0.009, scale), (end, scale * 0.975))
        ]
        loft(s, key, rows, caps=True, smooth=False)

    casing("f16-blue-steel", 4.462, 4.596, 1.005)
    casing("f16-graphite", 4.588, 4.622, 0.964)
    casing("f16-dressed-steel", 4.614, 4.656, 0.919)

    # Stepped sealing faces and the counterbore of each connector.
    def port(x, z, r, depth, n):
        rings = [
            (1.064, 0.01),
            (1.10, 0.11),
            (1.1, 0.24),
            (1.078, 0.31),
            (0.973, 0.35),
            (0.964, 0.675),
            (0.90, 0.79),
            (0.902, 0.935),
            (0.891, 1),
            (0.723, 1),
            (0.696, 0.924),
            (0.704, 0.495),
        ]
        rows = [
            [
                (x + r * size * cos(b * tau / n), -4.647 - h * depth, z + r * size * sin(b * tau / n))
                for b in range(n)
            ]
            for size, h in rings
        ]
        loft(s, "titanium", rows[:5])
        loft(s, "f16-blue-steel", rows[4:8])
        loft(s, "rim", rows[7:10])
        loft(s, "f16-graphite", rows[9:])
        bolt(s, "carbon", 0, 4.649, z, r * 0.719, depth * 0.57, x, n)
        bolt(s, "f16-tack", 0, 4.651 + depth * 0.53, z, r * 0.494, depth * 0.217, x, n)
        bolt(s, "f16-graphite", 0, 4.65 + depth * 0.725, z, r * 0.377, depth * 0.088, x, n)

    port(0, 0, 0.267, 0.102, 104)
    for sign in (-1, 1):
        port(sign * 0.153, 0.419, 0.086, 0.092, 48)
        port(sign * 0.154, 0.631, 0.057, 0.074, 40)
        for k in range(6):
            b = k * tau / 6
            bolt(s, "rim", 0, 4.697, 0.419 + 0.028 * cos(b), 0.005, 0.026, sign * 0.153 + 0.028 * sin(b), 9)
        for z in (-0.331, 0.301, 0.741):
            x = sign * (0.182 if z > 0.4 else 0.285)
            bolt(s, "f16-heat", 0, 4.647, z, 0.029, 0.027, x, 14)
            bolt(s, "titanium", 0, 4.668, z, 0.022, 0.029, x, 6)
    for k in range(18):
        a = (k + 0.5) * tau / 18
        x, z = 0.321 * cos(a), 0.321 * sin(a)
        bolt(s, "f16-blue-steel", 0, 4.652, z, 0.023, 0.014, x, 16)
        bolt(s, "f16-heat", 0, 4.664, z, 0.017, 0.022, x, 6)
        bolt(s, "f16-edge", 0, 4.685, z, 0.009, 0.006, x, 10)
    for x, h in ((0, 0.553), (0, 0.713), (0.292, 0.225), (-0.292, 0.225)):
        port(x, h, 0.039, 0.051, 24)
    src = finish(s, "b23-qd-1", pair, (0, 0, 5.034), -0.316)
    linked(src, pair, "b23-qd-2").rotation_euler.z = 0.316


def b23_skirt(parent):
    b23_quick_plates(parent)
    s = skin()
    for j in range(5):
        az = 0.037 * (j - 2)
        plate(s, "f16-painted", az, 4.529, 3.342, 0.145, 0.327, 0.118, 0.018)
        for h in (3.241, 3.446):
            bolt(s, "f16-tack", az, 4.582, h, 0.017, 0.03)
    for d in (-1, 1):
        dx = 0.531 * d
        plate(s, "f16-graphite", 0, 4.514, 3.259, 0.239, 0.391, 0.183, 0.033, dx)
        pipe(
            s,
            "titanium",
            [radial(0, r, z, dx) for r, z in ((4.32, 2.77), (4.583, 2.996), (4.617, 3.288), (4.493, 3.52))],
            0.046,
            12,
        )
    flight16_repeat(parent, "b23-skirt-shields", s, 20, pi / 20)
    s = skin()
    for j in range(10):
        a = (j + 0.5) * tau / 10
        rod(s, "engine-alloy", radial(a, 1.68, 2.839), radial(a, 3.482, 2.834), 0.026, 9)
        for r in (1.751, 3.404):
            drum(s, "rim", 0.041, 2.778, 2.843, 8, radial(a, r, 0))
    finish(s, "b23-thrust-shield", parent)


def flight16_booster(root):
    booster = third_generation_booster(root, include_fins=False, skirt_ports=False)
    for index, angle in enumerate((pi / 2, -pi / 2, 0), 1):
        grid = block_three_fin(booster, angle, index, index < 3, bearing_only=True)
        b23_grid(grid, index < 3)
    booster["serial"] = "B23"
    b23_crown(booster)
    b23_dimpling(booster)
    b23_catch(booster)
    b23_service(booster)
    b23_chines(booster)
    b23_skirt(booster)
    # The aft pale band survives the return. The other two surfaces
    # disappear in the inspection pose to reveal the steel and welds.
    flight16_frost(booster, "b23-residual-frost", 4.364, 7.121, 0.29, width=0.146)
    layer = node("b23-ascent-frost", booster, hideOnInspection=True)
    flight16_frost(layer, "b23-lower-rime", 6.956, 47.799, 1.19, radius=4.535)
    flight16_frost(layer, "b23-upper-rime", 48.127, 68.434, 0.52)
