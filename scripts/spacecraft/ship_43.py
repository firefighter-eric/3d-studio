"""Flight 16 S43 appendages. Visible fittings approximated from the webcast."""


def ship43_pins(ship):
    # Local negative Y points away from the ship. Keep the reaction surface
    # level and clear of the flap knuckles in both inspection configurations.
    base = node("s43-pin-starboard", ship, (4.501, 0, 38.743), az=pi / 2, catchHeight=38.743)
    s = skin()
    for dx in (-0.289, 0, 0.289):
        for z in (-0.177, 0.989):
            bolt(s, "engine-alloy", 0, 0.09, z, 0.075, 0.163, dx, 16)
            bolt(s, "s43-seam", 0, 0.166, z, 0.035, 0.032, dx, 8)
    rows = []
    for z, r, w in (
        (-0.062, 0.168, 0.676),
        (0.011, 0.944, 0.605),
        (0.066, 1.011, 0.583),
        (0.233, 0.949, 0.562),
        (0.731, 0.468, 0.407),
        (0.92, 0.258, 0.361),
        (1.137, 0.037, 0.199),
    ):
        rows.append(
            [
                (u * w, -r * v, z)
                for u, v in (
                    (-0.817, -0.334),
                    (-1, 0.516),
                    (-0.72, 0.964),
                    (-0.44, 1),
                    (0.44, 1),
                    (0.72, 0.964),
                    (1, 0.516),
                    (0.817, -0.334),
                )
            ]
        )
    loft(s, "s43-black", rows, caps=True, smooth=False)
    box(s, "f16-blue-steel", (0, -0.592, 0.022), (0.956, 0.785, 0.108), bevel=0.031)
    for i in range(6):
        box(
            s,
            "f16-edge" if i % 2 else "f16-tack",
            ((i - 2.5) * 0.145, -0.635, -0.039),
            (0.126, 0.698, 0.054),
            bevel=0.014,
        )
    for d in (-1, 1):
        box(s, "s43-seam", (d * 0.453, -0.601, 0.053), (0.051, 0.713, 0.134), bevel=0.018)
        for j in range(5):
            y = 0.319 + j * 0.127
            rod(s, "titanium", (d * 0.474, -y, 0.052), (d * 0.501, -y, 0.052), 0.019, 10)
    finish(s, "s43-load-saddle", base)
    s = skin()
    for j in range(6):
        for i in range(7 - j // 2 - j % 2):
            x = 0.129 * (i - (6 - j // 2 - j % 2) * 0.5)
            h = 0.162 + 0.126 * j
            rows = []
            for inset, thickness in ((0.991, 0.009), (0.938, 0.034)):
                row = []
                for k in range(6):
                    a = (k + 0.5) * pi / 3
                    u = x + 0.074 * inset * cos(a)
                    z = h + 0.079 * inset * sin(a)
                    r = 1.183 - 0.981 * z - 0.086 * u * u
                    row.append((u, -r - thickness, z))
                rows.append(row)
            loft(s, "s43-seal", rows, caps=True, smooth=False)
    finish(s, "s43-pin-blanket", base)
    port = linked(base, ship, "s43-pin-port")
    port.rotation_euler.z = -pi / 2
    port.location.x = -4.501
    s = skin()
    for d in (-1, 1):
        for angle, h, w in ((1.387, 39.957, 0.713), (2.704, 40.041, 0.604)):
            a = d * angle
            r = ship_radius(h, 52.1)
            plate(s, "s43-seal", a, r + 0.059, h, w + 0.098, 0.874, 0.22, 0.077)
            plate(s, "s43-black", a, r + 0.181, h, w, 0.725, 0.055, 0.021)
            for k in range(5):
                plate(s, "s43-seam", a, r + 0.227, h + (k - 2) * 0.116, w * 0.92, 0.036, 0.053, 0.012)
        for k in range(2):
            bolt(s, "titanium", d * 1.658, 4.543, 36.716 + 0.19 * k, 0.089, 0.088, n=16)
            bolt(s, "s43-black", d * 1.658, 4.607, 36.716 + 0.19 * k, 0.048, 0.043, n=14)
    finish(s, "s43-forward-patches", ship)


def ship43_marks(ship):
    # Curved letter strokes track the lee-side barrel and the shoulder profile.
    s = skin()

    def stroke(key, az, z, path, width, dr):
        for (a, b), (u, v) in zip(path, path[1:]):
            dx = u - a
            dy = v - b
            k = width * 0.5 / sqrt(dx * dx + dy * dy)
            rows = []
            for t in circle(0, 1, 7):
                row = []
                for d in (1, -1):
                    x = a + dx * t - d * k * dy
                    h = z + b + dy * t + d * k * dx
                    r = ship_radius(h, 52.1)
                    row.append(radial(az + x / r, r + dr, h))
                rows.append(row)
            loft(s, key, rows, closed=False)

    paths = [
        [
            (0.665, 0.77),
            (0.665, 0.866),
            (0.605, 0.949),
            (0.513, 0.99),
            (0.163, 0.99),
            (0.065, 0.94),
            (0.019, 0.86),
            (0.019, 0.684),
            (0.094, 0.585),
            (0.197, 0.543),
            (0.496, 0.472),
            (0.607, 0.414),
            (0.666, 0.34),
            (0.666, 0.149),
            (0.613, 0.061),
            (0.521, 0.012),
            (0.161, 0.012),
            (0.065, 0.061),
            (0.019, 0.144),
            (0.019, 0.213),
        ],
        [(0.934, 0.993), (0.935, 0.447), (1.588, 0.447)],
        [(1.534, 1.031), (1.534, -0.036)],
        [(1.835, 0.993), (2.395, 0.993), (2.473, 0.918), (2.473, 0.116), (2.399, 0.016), (1.814, 0.016)],
        [(1.972, 0.543), (2.474, 0.543)],
    ]
    for path in paths:
        stroke("s43-white", -1.816, 30.992, [((x - 1.237) * 0.42, y * 0.51) for x, y in path], 0.052, 0.098)
    finish(s, "s43-flight-number", ship)
    s = skin()
    stroke("s43-black", pi, 40.033, [(-0.431, 0.324), (0.473, -0.281)], 0.129, 0.027)
    for i in range(16):
        path = []
        for t in (i / 16, (i + 1) / 16):
            path.append((-0.517 + t * 1.749, -0.351 + t * 1.28 - 0.454 * t * t))
        stroke("s43-black", pi, 40.033, path, 0.142 - 0.0079 * i, 0.028)
    finish(s, "s43-lee-emblem", ship)


def ship43_feed(ship):
    s = skin()
    for d in (-1, 1):
        a = pi + d * 0.281
        raceway(s, a, 2.521, 33.271, 0.492, 0.343, key="steel-A")
        for rho, h in ((4.731, 19.4), (4.742, 28.392), (4.757, 31.725)):
            service_cover(s, a, h, 0.414, 0.607, rho + 0.107)
        for x in (-0.178, 0.178):
            rod(s, "f16-dressed-steel", radial(a, 4.826, 3.321, x), radial(a, 4.826, 32.429, x), 0.023, 10)
        for i in range(16):
            h = 3.752 + i * 1.76
            for b in (-1, 1):
                bolt(s, "steel-B", a, 4.836, h, 0.026, 0.044, 0.135 * b, 8)
        for h, k in ((2.642, 0.503), (3.153, 0.408), (31.69, 0.623), (32.772, 0.742)):
            b = pi + d * k
            for r, w, l, key in (
                (4.466, 0.186, 0.139, "titanium"),
                (4.579, 0.142, 0.079, "f16-dressed-steel"),
                (4.648, 0.093, 0.03, "s43-seal"),
            ):
                bolt(s, key, b, r, h, w, l, n=22)
        for a in (pi + d * 0.762, pi + d * 1.021):
            for i in range(3):
                for h in (19.413, 31.57):
                    z = h + 0.168 * i
                    bolt(s, "weld", a, 4.508, z, 0.071, 0.048, n=14)
                    bolt(s, "shadow", a, 4.542, z, 0.04, 0.024, n=12)
        for h, z in ((32.581, 0.29), (3.437, 0.232)):
            for j in range(38):
                a = pi + d * j * 0.0314
                plate(s, "steel-C", a, 4.531, h, 0.115, z, 0.063, 0.009)
        for a, h, w in ((1.792, 9.23, 0.073), (1.943, 26.3, 0.034)):
            band(s, "s43-white", 4.59, h, 1.41, 8, arc=(a * d - w, a * d + w))
        # Aft vertical TPS strip bordering the silver risers.
        a = pi + d * 1.063
        raceway(s, a, 7.527, 33.188, 0.53, 0.102, key="s43-black")
    finish(s, "s43-lee-pipe-covers", ship)
    s = skin()
    for a in (-0.208, 0.208):
        plate(s, "f16-blue-steel", pi + a, 4.541, 1.329, 1.214, 1.242, 0.174, 0.066)
        for x in (-0.27, 0.27):
            for z in (0.991, 1.647):
                for r, k, w in (
                    (4.621, "weld", 0.211),
                    (4.67, "engine-alloy", 0.163),
                    (4.721, "f16-graphite", 0.129),
                ):
                    bolt(s, k, pi + a, r, z, w, 0.076, x, 22)
    for i in range(10):
        plate(s, "engine-alloy", pi, 4.576, 0.874 + i * 0.1, 0.38, 0.041, 0.232, 0.011)
    finish(s, "s43-umbilical-plate", ship)


def ship43_adapters(ship):
    # Bridge the shared Raptor 3 tops and the inner deck. One editable
    # sleeve per engine, with a separate set of annular supports.
    support = node("s43-engine-supports", ship)
    s = skin()
    turn(
        s,
        "engine-alloy",
        [(0.216, 2.759), (0.285, 2.826), (0.314, 2.944), (0.312, 3.124), (0.486, 3.408), (0.514, 3.521)],
        42,
    )
    for h, r in ((2.862, 0.324), (3.232, 0.408), (3.44, 0.507)):
        drum(s, "titanium", r, h - 0.039, h + 0.039, 40, bevel=0.013)
        ring(s, "weld", r, h, 0.014, 42, 6)
    for k in range(12):
        a = k * tau / 12
        drum(s, "steel-C", 0.027, 3.376, 3.428, 8, radial(a, 0.464, 0))
        if k % 3 == 0:
            rod(s, "f16-blue-steel", radial(a, 0.254, 2.899), radial(a, 0.716, 3.494), 0.07, 14)
    for d in (-1, 1):
        pipe(
            s,
            "bell-alloy",
            [
                (0.235 * d, 0.02, 2.673),
                (0.419 * d, 0.069, 2.993),
                (0.456 * d, 0.171, 3.241),
                (0.524 * d, 0.439, 3.321),
                (0.524 * d, 0.469, 3.49),
            ],
            0.048,
            12,
        )
    master = finish(s, "s43-collar-01", support)
    for i in range(6):
        holder = master if not i else linked(master, support, f"s43-collar-{i + 1:02d}")
        a = (i % 3 + (0.5 if i >= 3 else 0)) * tau / 3
        holder.location = radial(a, 2.983 if i >= 3 else 1.089, 0)
        holder.rotation_euler.z = a
    s = skin()
    for d in (-1, 1):
        for h in (2.236, 2.445):
            pipe(
                s,
                "bell-alloy",
                [
                    (d * 0.233, -1.064, h),
                    (d * 0.429, -1.596, h + 0.335),
                    (d * 0.349, -2.849, h + 0.478),
                    (d * 0.244, -4.322, h + 0.593),
                ],
                0.072,
                14,
            )
        for j in range(7):
            x = 0.253 * d
            box(s, "f16-blue-steel", (x, -2.278 - j * 0.288, 2.84), (0.36, 0.061, 0.339), bevel=0.015)
            rod(s, "engine-alloy", (x, -2.278 - j * 0.288, 2.841), (x, -2.278 - j * 0.288, 3.487), 0.045, 12)
        rod(s, "titanium", (d * 0.19, -1.449, 2.75), (d * 0.28, -4.262, 3.09), 0.069, 14)
    flight16_repeat(ship, "s43-tail-radials", s, 3)


def ship43_skirt(ship):
    s = skin()
    for z in (0.228, 1.473, 2.89, 3.377):
        ring(s, "bell-alloy", 4.407, z, 0.052, 128, 7)
    for r in (1.96, 4.24):
        ring(s, "f16-graphite", r, 3.387, 0.163, 76, 9)
    finish(s, "s43-engine-bay", ship)
    s = skin()
    rod(s, "f16-blue-steel", (0, -4.357, 0.165), (0, -4.357, 3.388), 0.035, 10)
    for h in (0.114, 0.203, 0.459, 2.644, 2.97, 3.113, 3.284):
        for x in (-0.035, 0.035):
            bolt(s, "f16-tack", 0, 4.476, h, 0.016, 0.045, x)
    plate(s, "s43-smoked", 0, 4.381, 0.207, 0.234, 0.142, 0.125, 0.014)
    flight16_repeat(ship, "s43-inner-doublers", s, 96)
    s = skin()
    for d in (-1, 1):
        x = d * 0.158
        rod(s, "engine-alloy", (x, -4.32, 0.139), (x, -4.32, 2.942), 0.071, 12)
        for j in range(12):
            z = 0.341 + j * 0.212
            bolt(s, "f16-dressed-steel", 0, 4.247, z, 0.019, 0.046, x, 8)
        pipe(
            s,
            "bell-alloy",
            [(x, -4.244, 0.374), (x, -4.256, 0.841), (x, -4.017, 1.078), (x, -4.048, 3.47)],
            0.047,
            14,
        )
    box(s, "f16-graphite", (0, -4.314, 0.147), (0.581, 0.34, 0.281), bevel=0.044)
    for x in (-0.183, 0.183):
        drum(s, "titanium", 0.089, 0.009, 0.213, 16, (x, -4.193, 0))
    flight16_repeat(ship, "s43-aft-blocks", s, 6, pi / 6)


def flight16_ship(root):
    workshop["forebody"] = 13.7
    ship = node("ship", root, generation=3, serial="S43")
    ship43_shell(ship)
    ship43_tiles(ship)
    for side in (-1, 1):
        ship43_flap(ship, True, side)
        ship43_flap(ship, False, side)
    ship43_pins(ship)
    ship43_feed(ship)
    ship43_marks(ship)
    ship43_skirt(ship)
    ship43_adapters(ship)
    ship_three_cluster(ship)
