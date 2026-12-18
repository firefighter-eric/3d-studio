"""Starlink v1.5. The antenna and interface positions are from the October 2021 view.
Perimeter hardware is measured relative to the central bus, not its estimated envelope.
"""

finishes.update(
    {
        "silver-film": ("d8e0e5", 0.419, 0.169),
        "silica-film": ("f4f7f9", 0.232, 0.133),
        "edge-patch": ("a3b0b9", 0.791, 0.239),
        "sail-ruby": ("64211a", 0.18, 0.47),
        "backsheet": ("26272a", 0.136, 0.528),
        "coverlay": ("373337", 0.337, 0.316),
        "ivory": ("6a7077", 0.398, 0.379),
    }
)


def laser_platform(bus):
    s = skin()
    outline = [
        [-1.305, 0.627],
        [-1.312, 0.524],
        [-1.45, 0.416],
        [-1.566, 0.416],
        [-1.573, 0.315],
        [-1.806, 0.314],
        [-1.82, -0.169],
        [-1.719, -0.214],
        [-1.711, -0.442],
        [-1.288, -0.47],
        [-1.263, -0.553],
        [-1.241, -0.59],
        [-1.172, -0.622],
        [-0.895, -0.545],
        [-0.278, -0.543],
        [-0.18, -0.607],
        [-0.036, -0.607],
        [0.067, -0.534],
        [0.271, -0.534],
        [0.325, -0.576],
        [0.715, -0.575],
        [0.743, -0.491],
        [0.959, -0.49],
        [0.996, -0.574],
        [1.166, -0.629],
        [1.306, -0.477],
        [1.636, -0.442],
        [1.656, 0.512],
        [1.531, 0.55],
        [1.401, 0.55],
        [1.396, 0.63],
        [0.205, 0.627],
        [0.169, 0.533],
        [-0.155, 0.533],
        [-0.176, 0.626],
    ]
    for key, z, h in (
        ("silver-film", 0.026, 0.012),
        ("aluminium-face", 0.038, 0.034),
        ("seal", 0.072, 0.005),
        ("magnesium", 0.077, 0.039),
        ("brushed-aluminium", 0.116, 0.007),
    ):
        clip_plate(s, key, outline, z, h, 0.0015)
    for x, y, w, h, nx, ny in (
        (-1.13, 0.374, 0.407, 0.253, 1, 2),
        (0.001, -0.322, 0.534, 0.366, 1, 2),
        (0.438, -0.167, 0.277, 0.359, 1, 2),
        (0.854, -0.139, 0.375, 0.382, 1, 1),
        (1.176, 0.363, 0.186, 0.475, 1, 2),
        (1.495, -0.146, 0.273, 0.376, 2, 1),
    ):
        clipped_pad(s, "seal", x, y, 0.016, w, h, 0.012, 0.015)
        for i in range(nx):
            for j in range(ny):
                xx = x + (i - (nx - 1) / 2) * w / nx
                yy = y + (j - (ny - 1) / 2) * h / ny
                clipped_pad(s, "silver-film", xx, yy, 0.01, w / nx - 0.012, h / ny - 0.012, 0.009, 0.005)
                for d in (-1, 1):
                    for k in (-1, 0, 1):
                        drum(
                            s,
                            "engine-alloy",
                            0.006,
                            0.008,
                            0.011,
                            12,
                            (xx + k * (w / nx - 0.042) / 2, yy + d * (h / ny - 0.042) / 2, 0),
                        )
    for x, y, w, h in ((-1.006, 0.369, 0.104, 0.241), (1.498, -0.032, 0.259, 0.114)):
        for k in (-1, 1):
            for d in (-1, 1):
                box(
                    s,
                    "seal",
                    (x + k * w * 0.232, y + d * h * 0.247, 0.008),
                    (0.014 if w < h else 0.097, 0.093 if w < h else 0.013, 0.006),
                    bevel=0.001,
                )
    for k in (-1, 0, 1):
        for x, y, az in ((1.05, 0.326 + k * 0.135, pi), (0.982, -0.139 + k * 0.114, 0)):
            clipped_pad(s, "carbon-satin", x, y, 0.016, 0.095, 0.094, 0.012, 0.009)
            box(s, "brushed-aluminium", (x + 0.003, y, 0.013), (0.071, 0.066, 0.014), az, 0.003)
            rod(s, "steel", (x - 0.037, y, 0.007), (x + 0.037, y, 0.007), 0.004, 10)
    for d in (-1, 1):
        box(s, "seam", (d * 0.248, 0.205, 0.022), (0.006, 0.286, 0.011))
        for x, y in (
            (1.24 * d, -0.49),
            (0.178 * d, 0.462),
            (0.24 * d, 0.498),
            (0.097 * d, 0.542),
            (-1.44, 0.34 * d),
        ):
            drum(s, "titanium", 0.012, 0.019, 0.028, 16, (x, y, 0))
            drum(s, "carbon", 0.006, 0.018, 0.021, 6, (x, y, 0))
    finish(s, "notched-shell", bus)
    stack_fittings(bus, [(-1.306, -0.615, -0.26), (1.31, -0.615, 0.26), (0, 0.6, pi)], 0.26)
    s = skin()
    box(s, "engine-alloy", (-0.105, -0.59, 0.102), (0.126, 0.059, 0.126), bevel=0.01)
    bolt(s, "polished-face", 0, 0.6, 0.121, 0.061, 0.023, -0.105, 56)
    finish(s, "thruster-saddle", bus)
    hall_head(bus, (-0.105, -0.674, 0.121), scale=0.774)


def mirror_patches(bus):
    group = node("dielectric-panels", bus)
    for i, (x, y, w, h) in enumerate(
        (
            (-1.164, -0.07, 0.568, 0.552),
            (-0.582, 0.343, 0.557, 0.538),
            (-0.577, -0.252, 0.561, 0.553),
            (0.664, 0.344, 0.547, 0.468),
        )
    ):
        s = skin()
        clipped_pad(s, "engine-alloy", 0, 0, 0.014, w, h, 0.014, 0.034)
        clipped_pad(s, "polished-face", 0, 0, 0.009, w - 0.01, h - 0.01, 0.007, 0.033)
        # Four stepped corner lands interrupt the mirror film. The silhouettes differ by bay.
        a, b, c = w / 2 - 0.009, h / 2 - 0.009, 0.108 if i != 3 else 0.094
        corners = []
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            path = [
                (a - c, b),
                (a - c, b - 0.032),
                (a - c * 0.57, b - 0.032),
                (a - c * 0.57, b - 0.071),
                (a - 0.021, b - 0.071),
                (a - 0.021, b - c),
                (a, b - c),
            ]
            if (i + sx + 2 * sy) % 3 == 0:
                path = [(a - c, b), (a, b - c)]
            corners.extend([(u * sx, v * sy) for u, v in (path if sx * sy < 0 else path[::-1])])
            for p, q in ((0.026, 0.078), (0.077, 0.021)):
                drum(s, "seal", 0.005, 0.006, 0.011, 14, (sx * (a - p), sy * (b - q), 0))
        clip_plate(s, "edge-patch", corners, 0.008, 0.003, 0.0007)
        clip_plate(s, "silica-film", [(u * 0.989, v * 0.989) for u, v in corners], 0.006, 0.003, 0.0006)
        finish(s, "mirror-panel-" + str(i + 1), group, (x, y, 0))


def laser_back(bus):
    s = skin()
    # Split blankets and perimeter connectors. The back of the 2021 drawing is not visible.
    for i in range(8):
        x = (i - 3.5) * 0.306
        clipped_pad(s, "titanium", x, 0.079, 0.119, 0.297, 0.756, 0.031, 0.014)
        clipped_pad(s, "aluminium-face", x, 0.079, 0.148, 0.289, 0.746, 0.013, 0.014)
        for d in (-1, 1):
            box(s, "polished-face", (x + d * 0.073, 0.078, 0.163), (0.139, 0.683, 0.006), bevel=0.002)
            for j in (-1, 1):
                drum(s, "rim", 0.006, 0.16, 0.167, 14, (x + d * 0.124, 0.079 + j * 0.352, 0))
        rod(s, "steel", (x - 0.126, 0.081, 0.169), (x + 0.126, 0.081, 0.169), 0.004, 12)
        w = 0.194 if i in (3, 4) else 0.267
        box(s, "titanium", (x, -0.394, 0.158), (w, 0.134, 0.073), bevel=0.007)
        for j in range(9):
            box(s, "steel", (x + (j - 4) * w * 0.097, -0.399, 0.196), (0.011, 0.104, 0.008), bevel=0.002)
        for d in (-1, 1):
            u = x + d * 0.061
            rod(s, "brass", (u, -0.35, 0.161), (u, -0.305, 0.161), 0.012, 24)
            pipe(
                s,
                "carbon-satin",
                [(u, -0.317, 0.162), (u, -0.274, 0.184), (u, -0.231, 0.184), (u, -0.197, 0.154)],
                0.0072,
            )
    for j in (-1, 1):
        for k in range(4):
            x = j * (0.232 + k * 0.288)
            clipped_pad(s, "titanium", x, 0.508, 0.123, 0.263, 0.095, 0.075, 0.011)
            clipped_pad(s, "carbon-satin", x, 0.506, 0.194, 0.247, 0.092, 0.009, 0.011)
            for t in (-1, 0, 1):
                xx = x + t * 0.096
                pipe(
                    s,
                    "seal",
                    [(xx, 0.473, 0.147), (xx, 0.536, 0.218), (xx, 0.593, 0.233), (xx, 0.618, 0.245)],
                    0.0053,
                )
        x = j * 1.424
        clipped_pad(s, "titanium", x, 0.005, 0.122, 0.32, 0.654, 0.058, 0.026)
        for k in range(4):
            clipped_pad(s, "polished-face", x, k * 0.148 - 0.218, 0.17, 0.301, 0.141, 0.016, 0.01)
            rod(
                s,
                "engine-alloy",
                (x - 0.13, k * 0.148 - 0.218, 0.186),
                (x + 0.13, k * 0.148 - 0.218, 0.186),
                0.0041,
                12,
            )
    finish(s, "zenith-packs", bus)


def laser_sail(bus):
    s = skin()
    # Leave the central mating bore open at the root.
    for d in (-1, 1):
        rod(s, "steel", (d * 0.083, 0.596, 0.214), (d * 1.389, 0.596, 0.214), 0.013, 32)
        box(s, "titanium", (d * 0.7395, 0.604, 0.258), (1.320, 0.018, 0.016), bevel=0.001)
        box(s, "engine-alloy", (d * 0.089, 0.573, 0.187), (0.021, 0.094, 0.132), bevel=0.003)
        rod(s, "steel", (d * 0.074, 0.586, 0.215), (d * 0.099, 0.586, 0.215), 0.024, 32)

    for i in range(10):
        x = (i - 4.5) * 0.261
        box(s, "magnesium", (x, 0.561, 0.166), (0.081, 0.08, 0.096), bevel=0.006)
        rod(s, "titanium", (x - 0.051, 0.596, 0.214), (x + 0.051, 0.596, 0.214), 0.027, 32)
        for d in (-1, 1):
            box(s, "brushed-aluminium", (x + d * 0.034, 0.6, 0.237), (0.019, 0.036, 0.056), bevel=0.003)
    clipped_pad(s, "brushed-aluminium", 0.587, 0.719, 0.098, 0.706, 0.164, 0.032, 0.039)
    for x in (0.312, 0.864):
        box(s, "engine-alloy", (x, 0.649, 0.114), (0.068, 0.121, 0.043), bevel=0.006)
    finish(s, "blanket-hinges", bus)
    sail = node("laser-sail", bus, (0, 0.604, 0.265), span=8.1)
    section = segment_strip(2.8, 0.50625, 18, 3, "sail-ruby")
    for i in range(16):
        name = "laser-bay-" + str(i + 1)
        if not i:
            first = finish(section, name, sail, cells=54)
        a = linked(first, sail, name) if i else first
        a.location.z = (i + 0.5) * 0.50625
    # Four knuckle pairs visible in the 2021 projection. At the tip
    # the last pair of diagonals meets at one pin, without a return leg.
    s = skin()
    stroke = (8.084 - 0.3) / 3.5
    for i in range(4):
        z = 0.3 + i * stroke
        for d in (-1, 1):
            x = d * 0.203
            y = 0.055 + d * 0.012
            end = (0, y, 8.084) if i == 3 else (-x, y, z + stroke)
            p = Vector((x, y, z))
            q = Vector(end)
            normal = Vector((stroke, 0, 2 * x)).normalized()
            # Silver margins on the dark channel flanges pick up reflected light.
            rod(s, "titanium", p, q, 0.011, 8)
            for edge in (-1, 1):
                offset = normal * edge * 0.009 + Vector((0, 0.005, 0))
                rod(s, "steel", p + offset, q + offset, 0.0024, 8)
            for k in (0, 1):
                if k and d < 0:
                    continue
                dx, zz = (x, z) if not k else (0, z + 0.5 * stroke)
                box(s, "carbon-satin", (dx, 0.012, zz), (0.069, 0.019, 0.041), bevel=0.0031)
                rod(s, "engine-alloy", (dx, 0.016, zz), (dx, 0.068, zz), 0.016, 24)
                rod(s, "steel", (dx, 0.064, zz), (dx, 0.083, zz), 0.019, 32)
                rod(s, "polished-face", (dx, 0.083, zz), (dx, 0.087, zz), 0.01, 8)
                rod(s, "seal", (dx, 0.087, zz), (dx, 0.088, zz), 0.0045, 6)
            if not i:
                rod(s, "titanium", (d * 0.172, 0.05, 0), p, 0.011, 10)
                rod(s, "steel", (d * 0.172, -0.009, 0), (d * 0.172, 0.073, 0), 0.015, 18)
    finish(s, "scissor-spine", sail)


def diagonal_dish(bus, name, at, anchor):
    s = skin()
    profile = [(0.203 * t, 0.063 * t * t) for t in circle(0, 1, 29)]
    turn(s, "silica-film", profile[::-1] + [(r, z - 0.006) for r, z in profile], 96)
    ring(s, "aluminium-face", 0.202, 0.06, 0.004, 112, 10)
    drum(s, "engine-alloy", 0.042, -0.062, 0.011, 64, bevel=0.004)
    drum(s, "ivory", 0.024, 0.011, 0.111, 48, bevel=0.004)
    drum(s, "polished-face", 0.031, 0.087, 0.119, 48, bevel=0.002)
    for i in range(12):
        a = i * tau / 12
        rod(s, "brushed-aluminium", radial(a, 0.021, -0.033), radial(a, 0.126, 0.019), 0.004, 10)
        rod(s, "brushed-aluminium", radial(a, 0.124, 0.019), radial(a, 0.201, 0.054), 0.0032, 10)
        if i % 4 == 0:
            box(s, "titanium", radial(a, 0.21, 0.058), (0.047, 0.036, 0.019), a, 0.003)
            drum(s, "rim", 0.007, 0.059, 0.071, 16, radial(a, 0.216, 0))
    dish = finish(s, name, bus, at)
    dish.rotation_euler.x = pi
    x, y, z = at
    u, v = anchor
    s = skin()
    clipped_pad(s, "aluminium-face", u, v, 0.12, 0.138, 0.131, 0.054, 0.018)
    drum(s, "titanium", 0.064, 0.15, 0.211, 48, (u, v, 0), 0.004)
    for d in (-1, 1):
        points = [(u, v + d * 0.045, 0.194), ((u + x) * 0.5, (v + y) * 0.5 + d * 0.046, 0.237), (x, y, 0.218)]
        pipe(s, "magnesium", points, 0.026, 14)
        pipe(s, "carbon", [(a, b + d * 0.025, c + 0.009) for a, b, c in points], 0.007)
    # Two gimballed stages sit between the yoke and the hub.
    d = 1 if x > 0 else -1
    angle = -1.102 if d > 0 else -0.37
    midx, midy = (1.814, -0.318) if d > 0 else (-1.73, 0.416)
    axis = node(name + "-saddle", bus, (midx, midy, 0.146), angle)
    cradle = skin()
    clipped_pad(cradle, "engine-alloy", 0, 0, -0.049, 0.239, 0.079, 0.098, 0.011)
    for i in (-1, 1):
        box(cradle, "polished-face", (i * 0.106, 0.051, 0.002), (0.018, 0.17, 0.13), bevel=0.004)
        rod(cradle, "steel", (i * 0.071, 0, 0), (i * 0.143, 0, 0), 0.055, 64)
        for k in range(4):
            h = i * (0.119 + k * 0.008)
            rod(cradle, "engine-alloy", (h, 0, 0), (h + i * 0.003, 0, 0), 0.057, 64)
        for a in circle(0, tau, 10)[:-1]:
            rod(
                cradle,
                "rim",
                (i * 0.142, 0.042 * cos(a), 0.042 * sin(a)),
                (i * 0.147, 0.042 * cos(a), 0.042 * sin(a)),
                0.004,
                8,
            )
    finish(cradle, "yoke-and-bearings", axis)
    for i in (-1, 1):
        rod(s, "titanium", (u, v + i * 0.052, 0.091), (midx, midy + i * 0.076, 0.106), 0.02, 12)
        rod(s, "aluminium-face", (midx, midy + i * 0.026, 0.133), (x, y, 0.192), 0.031, 18)
        rod(s, "titanium", (midx, midy + i * 0.027, 0.173), (x, y, 0.217), 0.011, 14)
    base = (u, v, 0.085)
    direction = Vector((midx - u, midy - v, 0))
    side = Vector((-direction.y, direction.x, 0)).normalized()
    outline = []
    for t, sx in ((0, -1), (0.83, -1), (0.966, -0.66), (0.966, 0.66), (0.83, 1), (0, 1)):
        p = Vector(base) + direction * t + side * (sx * (0.09 - 0.03 * t))
        outline.append((p.x, p.y))
    clip_plate(s, "brushed-aluminium", outline, 0.063, 0.029, 0.004)
    for k in range(6):
        z = 0.196 + k * 0.006
        ring(s, "titanium", 0.06, z, 0.003, 48, 8, (midx, midy, 0))
    drum(s, "link-alloy", 0.061, 0.156, 0.234, 64, (midx, midy, 0), 0.003)
    drum(s, "brushed-aluminium", 0.057, 0.18, 0.241, 48, (x, y, 0), 0.003)
    for k in range(4):
        ring(s, "titanium", 0.054, 0.2 + k * 0.012, 0.004, 48, 8, (x, y, 0))
    finish(s, name + "-carrier", bus)


def laser_link(root):
    bus = node("laser-platform", root)
    laser_platform(bus)
    mirror_patches(bus)
    laser_back(bus)
    laser_sail(bus)
    diagonal_dish(bus, "fore-dish", (-1.829, 0.698, 0.131), (-1.687, 0.261))
    diagonal_dish(bus, "aft-dish", (2.148, -0.483, 0.131), (1.547, -0.344))
    s = skin()
    for x, y, d in ((-1.797, 0.088, -1), (1.617, 0.256, 1)):
        tip = (x + d * 0.291, y + 0.062, 0.076)
        for k in (-1, 1):
            p = (x - d * 0.169, y + 0.141 * k, 0.022)
            q = (x + 0.066 * d, y + 0.13 * k, 0.021)
            rod(s, "polished-face", p, q, 0.012, 8)
            rod(s, "steel", q, tip, 0.011, 8)
            rod(s, "aluminium-face", q, (x, y, 0.147), 0.011, 8)
        eye = (x + 0.099 * d, y - 0.094, 0.079)
        rod(s, "magnesium", tip, eye, 0.008, 10)
        rod(s, "steel", eye, (x + 0.066 * d, y - 0.13, 0.021), 0.009, 10)
        rod(s, "steel", eye, (x, y, 0.147), 0.008, 10)
        box(s, "titanium", (x, y, 0.132), (0.063, 0.11, 0.038), bevel=0.004)
        drum(s, "rim", 0.014, 0.069, 0.089, 16, (eye[0], eye[1], 0))

        rod(s, "titanium", tip, (x + d * 0.256, y + 0.061, 0.14), 0.016, 16)
        st = star_tracker(bus, "tracker-" + str(d), (x + d * 0.257, y + 0.061, 0.137), d * pi / 2 + 0.182)
        st.scale = (0.701,) * 3
    finish(s, "tracker-brackets", bus)
    for label, at, az, twist in [
        ("side", (0.855, -0.481, 0.104), 0, -0.432),
        ("fore", (-1.706, -0.278, 0.103), -pi / 2, 0.502),
        ("aft", (1.603, 0.506, 0.103), pi / 2, -0.298),
    ]:
        laser_unit(bus, label, at, az, twist)
