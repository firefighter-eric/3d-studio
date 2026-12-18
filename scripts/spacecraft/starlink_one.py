"""Starlink V1.0 nadir face and side hardware, keyed to the first commercial batch."""


def network_chassis(platform):
    plate_outline = [
        (-1.4, -0.443),
        (-1.233, -0.443),
        (-1.175, -0.527),
        (-0.623, -0.527),
        (-0.596, -0.476),
        (-0.363, -0.476),
        (-0.318, -0.611),
        (0.053, -0.611),
        (0.095, -0.535),
        (1.108, -0.535),
        (1.185, -0.451),
        (1.298, -0.451),
        (1.4, -0.361),
        (1.4, 0.321),
        (1.381, 0.344),
        (0.98, 0.344),
        (0.951, 0.378),
        (0.951, 0.591),
        (0.924, 0.619),
        (0.167, 0.619),
        (0.14, 0.493),
        (-0.088, 0.493),
        (-0.155, 0.619),
        (-1.102, 0.619),
        (-1.144, 0.592),
        (-1.144, 0.438),
        (-1.295, 0.438),
        (-1.331, 0.396),
        (-1.331, 0.159),
        (-1.4, 0.13),
    ]
    s = skin()
    for material_key, z, h in (
        ("brushed-aluminium", 0.031, 0.021),
        ("titanium", 0.052, 0.007),
        ("magnesium", 0.059, 0.039),
        ("engine-alloy", 0.098, 0.006),
        ("aluminium-face", 0.104, 0.006),
    ):
        clip_plate(s, material_key, plate_outline, z, h, 0.0014)
    for i in range(20):
        x = (i - 9.5) * 0.121
        for d in (-1, 1):
            y = d * 0.307
            drum(s, "engine-alloy", 0.00391, 0.107, 0.112, 12, (x, y, 0))
            drum(s, "steel", 0.00272, 0.111, 0.113, 6, (x, y, 0))
    for side in (-1, 1):
        for i in range(8):
            y = (i - 3.5) * 0.061 - 0.104
            box(s, "steel", (1.4 * side, y, 0.08), (0.0049, 0.039, 0.026), bevel=0.0011)
            for k in (-1, 1):
                rod(
                    s,
                    "seal",
                    (side * 1.399, y + 0.013 * k, 0.08),
                    (side * 1.404, y + 0.013 * k, 0.08),
                    0.003,
                    9,
                )
    finish(s, "v1-sheet-and-edge-bays", platform)
    stack_fittings(platform, [(-1.314, -0.579, -0.22), (1.307, -0.579, 0.297), (0.022, 0.58, pi)])


def network_face(parent, coating):
    # The left pair are offset along Y. The notch under the right aperture exposes fittings.
    group = node("earth-antennas", parent)
    for i, (x, y) in enumerate(((-1.134, -0.10), (-0.585, -0.177), (-0.565, 0.364), (1.127, -0.094))):
        flat_aperture(group, "phased-face-" + str(i + 1), (x, y, 0.011), 0.505, 0.5, coating)
    s = skin()
    for i, (cx, cy, w, h, cols, rows) in enumerate(
        (
            (-0.095, -0.454, 0.425, 0.285, 2, 2),
            (-0.099, -0.114, 0.445, 0.379, 2, 3),
            (-0.988, 0.385, 0.262, 0.429, 1, 4),
            (1.301, 0.245, 0.162, 0.104, 1, 1),
        )
    ):
        clipped_pad(s, "seal", cx, cy, 0.025, w, h, 0.007, 0.019)
        clipped_pad(
            s,
            "aluminium-face" if i % 2 else "brushed-aluminium",
            cx,
            cy,
            0.021,
            w - 0.007,
            h - 0.007,
            0.007,
            0.018,
        )
        for side in (-1, 1):
            x = cx + side * (w / 2 - 0.017)
            for t in (-1, 0, 1):
                y = cy + t * (h / 2 - 0.022)
                drum(s, "engine-alloy", 0.006, 0.019, 0.023, 12, (x, y, 0))
                drum(s, "rim", 0.0035, 0.017, 0.021, 6, (x, y, 0))
            if i != 3:
                x = cx + side * (w / 2 - 0.093)
                for j in range(rows):
                    y = cy + (j - (rows - 1) / 2) * h / (rows + 0.42)
                    if i == 1 and side == -1:
                        continue
                    box(s, "steel", (x, y, 0.014), (0.071, 0.036, 0.016), bevel=0.0035)
                    box(s, "brushed-aluminium", (x, y + 0.002, 0.005), (0.061, 0.024, 0.007), bevel=0.0023)
                    for d in (-1, 1):
                        drum(s, "seam", 0.0031, 0.001, 0.004, 10, (x + 0.023 * d, y, 0))
        for j in range(cols):
            x = cx + (j - 0.5 * (cols - 1)) * 0.143
            for d in (-1, 1):
                if i != 3:
                    box(s, "seam", (x, cy + d * (h / 2 - 0.009), 0.015), (0.062, 0.029, 0.025), bevel=0.0033)
                    box(s, "rim", (x, cy + d * (h / 2 - 0.009), 0.005), (0.057, 0.024, 0.008), bevel=0.0011)
    for x in (-0.288, 0.131):
        box(s, "seal", (x, 0.287, 0.029), (0.014, 0.286, 0.006), bevel=0.0025)
        for d in (-1, 1):
            drum(s, "titanium", 0.007, 0.025, 0.031, 18, (x, 0.287 + d * 0.143, 0))
        for j in range(4):
            z = 0.234 + j * 0.051
            box(s, "magnesium", (x, z, 0.027), (0.013, 0.011, 0.005), bevel=0.0013)
    for j in range(4):
        for i in range(3):
            x = 0.28 + j * 0.184
            y = 0.132 + i * 0.099
            if j == 3 and i < 2:
                continue
            drum(s, "polished-face", 0.013, 0.024, 0.032, 22, (x, y, 0), 0.002)
            drum(s, "magnesium", 0.006, 0.022, 0.025, 14, (x, y, 0))
    for x, y in ((-1.269, -0.39), (1.263, -0.399), (0.04, 0.46)):
        for j in (-1, 0, 1):
            pos = (x + 0.078 * j, y, 0)
            drum(s, "engine-alloy", 0.012, 0.028, 0.034, 24, pos)
            drum(s, "carbon-satin", 0.008, 0.027, 0.029, 10, pos)
    finish(s, "latches-and-conduits", parent)


def broadband_ends(bus, coating):
    # The 2019 separation camera sees the end reflectors omitted from the nadir drawings.
    node_end = node("gateway-dishes", bus)
    for d in (-1, 1):
        side = "left" if d < 0 else "right"
        dish = reflector(node_end, side + "-reflector", (1.497 * d, -0.012, 0.133), d * pi / 2, coating)
        dish.scale = (1.285,) * 3
        s = skin()
        box(s, "brushed-aluminium", (1.386 * d, -0.012, 0.103), (0.071, 0.161, 0.061), bevel=0.0048)
        rod(s, "engine-alloy", (1.395 * d, -0.012, 0.125), (1.464 * d, -0.012, 0.125), 0.042, 36)
        rod(s, "brushed-aluminium", (1.411 * d, -0.012, 0.124), (1.428 * d, -0.012, 0.124), 0.049, 44)
        for q in (-1, 1):
            yy = -0.012 + q * 0.064
            box(s, "steel", (1.39 * d, yy, 0.128), (0.076, 0.015, 0.086), bevel=0.0021)
            for x in (1.37, 1.414):
                drum(s, "titanium", 0.005, 0.168, 0.175, 8, (x * d, yy, 0))
            pipe(
                s,
                "seal",
                [
                    (1.454 * d, 0, 0.119),
                    (1.434 * d, yy, 0.153),
                    (1.403 * d, yy + 0.023 * q, 0.141),
                    (1.376 * d, yy + 0.045 * q, 0.109),
                ],
                0.0041,
            )
            drum(s, "titanium", 0.009, 0.109, 0.119, 8, (1.376 * d, yy + 0.045 * q, 0))
        ribs = skin()
        for j in range(5):
            a = j * tau / 5
            # Work in the tilted dish frame so all the braces end behind the reflecting surface.
            rod(ribs, "titanium", radial(a, 0.018, -0.038), radial(a, 0.081, 0.0169), 0.0013, 10)
        finish(ribs, side + "-rear-ribs", dish)
        finish(s, side + "-gimbal", bus)
    star_tracker(bus, "tracking-head", (1.389, -0.254, 0.151), pi / 2)
    star_tracker(bus, "aft-tracking-head", (1.366, 0.256, 0.15), pi / 2)


def avionics_v1(bus):
    s = skin()
    # Insulated corner pack and the dark annulus between its two neighbours.
    box(s, "aluminium-face", (-0.927, -0.535, 0.138), (0.535, 0.217, 0.156), bevel=0.012)
    box(s, "polished-face", (-0.927, -0.537, 0.214), (0.521, 0.201, 0.01), bevel=0.004)
    box(s, "brushed-aluminium", (-0.116, -0.553, 0.132), (0.406, 0.162, 0.128), bevel=0.006)
    for i in range(4):
        x = -1.147 + 0.147 * i
        for y in (-0.618, -0.455):
            drum(s, "seam", 0.0048, 0.217, 0.221, 8, (x, y, 0))
        box(s, "titanium", (x, -0.642, 0.142), (0.009, 0.005, 0.131), bevel=0.0021)
    box(s, "heat", (-0.478, -0.439, 0.149), (0.284, 0.154, 0.126), bevel=0.009)
    for d in (-1, 1):
        x = -0.475 + d * 0.107
        box(s, "brass", (x, -0.532, 0.113), (0.034, 0.149, 0.121), bevel=0.009)
        pipe(
            s,
            "magnesium",
            [
                (x, -0.535, 0.147),
                (x + 0.02 * d, -0.454, 0.158),
                (x - 0.009 * d, -0.341, 0.152),
                (x - 0.014 * d, -0.302, 0.116),
            ],
            0.007,
        )
        drum(s, "brass", 0.011, 0.108, 0.127, 8, (x - 0.014 * d, -0.302, 0))
    for i in range(5):
        x = (i - 2) * 0.484
        clipped_pad(
            s, "aluminium-face" if i % 2 else "polished-face", x, 0.046, 0.109, 0.48, 0.684, 0.009, 0.029
        )
        for d in (-1, 1):
            xx = x + 0.21 * d
            for j in range(4):
                drum(s, "magnesium", 0.005, 0.117, 0.12, 12, (xx, 0.036 + (j - 1.5) * 0.203, 0))
            box(s, "ivory", (x + 0.149 * d, 0.043, 0.119), (0.009, 0.64, 0.004))
    for j in (2, 3):
        x = (j - 1.5) * 0.633
        pad = 0 if j == 2 else 0.004
        box(s, "backsheet", (x, -0.431, 0.141 + pad), (0.526, 0.117, 0.067), bevel=0.004)
        for i in range(3):
            xx = x + 0.16 * (i - 1)
            box(s, "titanium", (xx, -0.431, 0.176 + pad), (0.009, 0.117, 0.004))
    for j in range(3):
        x = 0.314 + j * 0.263
        for i in range(3):
            u = x + 0.022 * i
            pipe(
                s,
                "thermal-tape" if i == 0 else "seal",
                [
                    (u, -0.382, 0.154),
                    (u, -0.334, 0.154),
                    (u + 0.058, -0.304, 0.128),
                    (u + 0.083, -0.236, 0.116),
                ],
                0.0042,
            )
            drum(s, "steel", 0.008, 0.115, 0.124, 8, (u + 0.083, -0.236, 0))
    for j in range(13):
        x = (j - 6) * 0.175
        box(s, "ceramic-white", (x, 0.345, 0.137), (0.167, 0.063, 0.045), bevel=0.0032)
        for k in range(4):
            box(s, "magnesium", (x + (k - 1.5) * 0.03, 0.345, 0.159), (0.014, 0.045, 0.004), bevel=0.0011)
    for y in (-0.254, 0.256):
        box(s, "engine-alloy", (1.344, y, 0.103), (0.103, 0.175, 0.025), bevel=0.0027)
        for k in range(6):
            box(s, "titanium", (1.461, y + (k - 2.5) * 0.007, 0.074), (0.084, 0.0025, 0.034), bevel=0.0008)
        box(s, "brushed-aluminium", (1.409, y, 0.074), (0.037, 0.061, 0.041), bevel=0.004)
    finish(s, "transverse-electronics", bus)
    hall_head(bus, (-0.475, -0.641, 0.119))


def paddle(bus, pigment="backsheet"):
    # Two insulated covers break around the centre spool. The root rotates on a common X axle.
    s = skin()
    for d in (-1, 1):
        w = 0.76 if d > 0 else 0.988
        x = d * (0.183 + w / 2)
        box(s, "backsheet", (x, 0.488, 0.15), (w, 0.171, 0.083), bevel=0.0058)
        box(s, "aluminium-face", (x, 0.49, 0.194), (w - 0.012, 0.157, 0.012), bevel=0.0029)
        for j in range(5):
            xx = x + (j - 2) * w / 5
            box(s, "seal", (xx, 0.407, 0.162), (0.007, 0.011, 0.047))
            for y in (0.427, 0.516):
                drum(s, "titanium", 0.003, 0.199, 0.201, 8, (xx, y, 0))
    for x in (-1.071, -0.285, 0.278, 0.885):
        for d in (-1, 1):
            u = x + d * 0.041
            box(s, "steel", (u, 0.512, 0.18), (0.026, 0.124, 0.059), bevel=0.004)
            rod(s, "magnesium", (u, 0.493, 0.188), (u, 0.586, 0.254), 0.009, 18)
            rod(s, "magnesium", (u, 0.545, 0.17), (u, 0.586, 0.254), 0.009, 18)
            rod(s, "engine-alloy", (u - 0.014, 0.586, 0.254), (u + 0.014, 0.586, 0.254), 0.019, 28)
            rod(s, "steel", (u - 0.016, 0.586, 0.254), (u + 0.016, 0.586, 0.254), 0.014, 24)
        pipe(s, "seal", [(x, 0.434, 0.194), (x, 0.45, 0.232), (x, 0.518, 0.258), (x, 0.583, 0.254)], 0.005)
        drum(s, "titanium", 0.011, 0.191, 0.209, 12, (x, 0.434, 0))
    finish(s, "four-bearing-brackets", bus)
    pivot = node("array-bearing", bus, (0, 0.586, 0.254))
    s = skin()
    rod(s, "magnesium", (-1.32, 0, 0), (1.32, 0, 0), 0.01, 28)
    box(s, "titanium", (0, 0, 0.026), (2.789, 0.013, 0.009), bevel=0.0021)
    for x in (-1.071, -0.285, 0.278, 0.885):
        rod(s, "titanium", (x - 0.023, 0, 0), (x + 0.023, 0, 0), 0.022, 34)
        box(s, "magnesium", (x, 0, 0.02), (0.037, 0.015, 0.021), bevel=0.0022)
    finish(s, "array-crossbar", pivot)
    panels = node("v1-blanket", pivot, (0, 0, 0.026))
    strip = segment_strip(2.8, 0.675, 18, 4, pigment)
    for j in range(12):
        name = "v1-panel-" + str(j + 1)
        leaf = linked(master, panels, name) if j else finish(strip, name, panels, cells=72)
        if not j:
            master = leaf
        leaf.location = (0, 0, 0.675 * (j + 0.5))


def v1_integrate(root, coating):
    bus = node("network-platform", root)
    network_chassis(bus)
    network_face(bus, coating)
    avionics_v1(bus)
    broadband_ends(bus, coating)
    paddle(root)


def commercial_link(root):
    v1_integrate(root, "radome")
