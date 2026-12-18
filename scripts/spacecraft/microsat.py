"""MicroSat-2 spacecraft bus, payload truss and antenna frames. Metres."""

finishes.update(
    {
        "micron-carbon": ("303139", 0.341, 0.464),
        "micron-pitch": ("16161c", 0.174, 0.512),
        "micron-veins": ("484950", 0.53, 0.37),
        "ceramic-cloth": ("eeeae3", 0.064, 0.608),
        "rivets": ("918a82", 0.68, 0.351),
        "thermal-red": ("712432", 0.275, 0.43),
        "blanket": ("292932", 0.51, 0.31),
        "micro-blanket": ("faf9f4", 0.219, 0.437),
        "micron-foil": ("dd9339", 0.731, 0.278),
        "micron-bronze": ("9e5127", 0.636, 0.346),
        "relay": ("213458", 0.533, 0.139),
        "burgundy": ("4d1924", 0.533, 0.225),
        "wire": ("b3a584", 0.424, 0.46),
    }
)
TT_AXIS = 1.04


def wrapped_box(s, key, at, sizes, n=16):
    # Shallow, individually folded edges around the hardware. No texture map.
    x, y, z = at
    w, d, h = [u / 2 for u in sizes]
    for j in range(4):
        a = j * pi / 2
        width, depth = (w, d) if j % 2 == 0 else (d, w)
        rows = []
        for k in range(n + 1):
            v = 2 * k / n - 1
            row = []
            for i in range(n + 1):
                u = 2 * i / n - 1
                f = (
                    0.0023
                    * (1 - abs(u) ** 10)
                    * (1 - abs(v) ** 9)
                    * (sin(11 * u + v * 4 + 1.5 * sin(v * 6)) + cos(8 * v - u) + 0.76 * sin(u * 24 - v * 13))
                )
                b, c, _ = radial(a, depth + f, 0, width * u)
                row.append((x + b, y + c, z + h * v))
            rows.append(row)
        loft(s, key, rows, False)
    for sign in (-1, 1):
        box(s, key, (x, y, z + (h - 0.00055) * sign), (2 * w, 2 * d, 0.0011))


def microsat_core(root):
    s = skin()
    box(s, "ceramic-cloth", (0.126, 0, TT_AXIS), (0.7, 0.7, 1.10), bevel=0.019)
    finish(s, "microsat-bus", root)
    s = skin()
    for d in (-1, 1):
        y = 0.349 * d
        # Rounded covers and two inset circular inserts on each avionics face.
        for z in (0.746, 1.334):
            box(s, "steel", (0.13, y, z), (0.563, 0.023, 0.456), bevel=0.014)
            box(s, "micro-blanket", (0.13, y + d * 0.009, z), (0.55, 0.027, 0.442), bevel=0.014)
            for r, t, k in (
                (0.154, 0.382, "ivory"),
                (0.139, 0.389, "brushed-aluminium"),
                (0.126, 0.392, "ceramic-cloth"),
            ):
                rod(s, k, (0.167, 0.35 * d, z), (0.167, t * d, z), r, 80)
            for j in range(14):
                u = j * tau / 14
                x, h = 0.167 + 0.147 * cos(u), z + 0.147 * sin(u)
                rod(s, "titanium", (x, 0.376 * d, h), (x, 0.387 * d, h), 0.005, 9)
            for sign in (-1, 1):
                for i in range(7):
                    x = 0.126 + 0.087 * (i - 3)
                    h = z + 0.2 * sign
                    rod(s, "rivets", (x, 0.368 * d, h), (x, 0.378 * d, h), 0.006, 8)
        for x in (-0.212, 0.463):
            box(s, "brushed-aluminium", (x, 0.345 * d, TT_AXIS), (0.038, 0.044, 1.108), bevel=0.006)
            for i in range(15):
                z = 0.536 + i * 0.073
                rod(s, "micron-veins", (x, 0.363 * d, z), (x, 0.37 * d, z), 0.006, 8)
        for z in (0.483, 1.596):
            box(s, "micron-carbon", (0.129, 0.344 * d, z), (0.772, 0.06, 0.047), bevel=0.005)
            for x in (-0.196, 0.177, 0.456):
                box(s, "titanium", (x, 0.345 * d, z), (0.059, 0.091, 0.06), bevel=0.009)
                rod(s, "steel", (x, d * 0.383, z), (x, d * 0.404, z), 0.017, 19)
    for z in (0.53, 0.984, 1.126, 1.545):
        box(s, "ivory", (0.476, 0, z), (0.012, 0.637, 0.011))
    for j in range(2):
        z = 0.757 + j * 0.566
        box(s, "brushed-aluminium", (0.473, 0, z), (0.031, 0.561, 0.358), bevel=0.014)
        for i in range(10):
            box(s, "ceramic-cloth", (0.488, (i - 4.5) * 0.0548, z), (0.009, 0.052, 0.347), bevel=0.002)
    for z in (0.542, 1.488):
        for sign in (-1, 1):
            y = sign * 0.282
            rod(s, "micron-carbon", (0.47, y, z), (0.527, y, z), 0.043, 38)
            rod(s, "brushed-aluminium", (0.52, y, z), (0.546, y, z), 0.032, 32)
            for j in range(6):
                a = tau * j / 6
                p, q = y + 0.024 * sin(a), z + 0.024 * cos(a)
                rod(s, "titanium", (0.545, p, q), (0.55, p, q), 0.0038, 7)
    finish(s, "avionics-enclosure", root)


def payload_frame(root):
    s = skin()
    # The rails surround the box and carry the offset communications panels.
    for d in (-1, 1):
        y = 0.405 * d
        for x in (-0.369, 0.303):
            box(s, "micron-carbon", (x, y, TT_AXIS), (0.043, 0.048, 1.604), bevel=0.008)
            for j in range(4):
                z = 0.267 + j * 0.515
                box(s, "micron-veins", (x, y, z), (0.071, 0.082, 0.089), bevel=0.014)
                rod(s, "steel", (x, y, z), (x, 0.463 * d, z), 0.02, 19)
                rod(s, "titanium", (x, 0.458 * d, z), (x, 0.468 * d, z), 0.012, 8)
        for j in range(3):
            z = 0.267 + j * 0.515
            x0, x1 = (-0.369, 0.303) if j != 1 else (0.303, -0.369)
            rod(s, "micron-carbon", (x0, y, z), (x1, y, z + 0.515), 0.019, 20)
            for u in (0.074, 0.883):
                rod(
                    s,
                    "micron-veins",
                    (x0 + (x1 - x0) * u, y, z + 0.515 * u),
                    (x0 + (x1 - x0) * (u + 0.044), y, z + 0.515 * (u + 0.044)),
                    0.022,
                    24,
                )
        for z in (0.242, 1.838):
            box(s, "micron-carbon", (-0.034, y, z), (0.793, 0.053, 0.046), bevel=0.007)
            for x in (-0.358, 0.309):
                rod(s, "micron-carbon", (x, 0, z), (x, y, z), 0.025)
            rod(s, "micron-veins", (-0.356, 0, z), (0.308, y, z), 0.018, 14)
        for h, t in ((0.253, 0.478), (1.824, 1.59)):
            rod(s, "micron-pitch", (-0.372, y, h), (-0.172, y, t), 0.027)
            rod(s, "micron-carbon", (0.295, y, h), (0.436, y, t), 0.017)
        for z in (0.53, 1.578):
            box(s, "micron-foil", (-0.32, y, z), (0.082, 0.074, 0.072), bevel=0.011)
            rod(s, "micron-pitch", (-0.327, y, z), (0.11, d * 0.564, z + 0.116), 0.023, 18)
            rod(s, "steel", (0.081, d * 0.557, z + 0.112), (0.122, d * 0.568, z + 0.123), 0.023, 18)
        for i in range(4):
            v = 0.012 * i
            tube(
                s,
                "micron-pitch" if i % 3 else "wire",
                [
                    (-0.419 + v, 0.403 * d, 0.353),
                    (-0.448 + v, 0.409 * d, 0.417),
                    (-0.456 + v, 0.428 * d, 0.591),
                    (-0.445 + v, 0.421 * d, 0.703),
                    (-0.413 + v, 0.432 * d, 0.763),
                    (-0.396 + v, 0.439 * d, 0.866),
                    (-0.413 + v, 0.431 * d, 1.189),
                    (-0.392 + v, 0.418 * d, 1.274),
                    (-0.403 + v, 0.413 * d, 1.404),
                    (-0.421 + v, 0.412 * d, 1.592),
                    (-0.364 + v, 0.399 * d, 1.765),
                ],
                0.0054,
                11,
            )
        for z in (0.715, 0.939, 1.154):
            box(s, "carbon", (-0.406, y, z), (0.09, 0.081, 0.022), bevel=0.007)
        for x, z, dz in ((-0.385, 0.247, -1), (-0.389, 1.832, 1)):
            rod(s, "brushed-aluminium", (x, y, z), (x - 0.091, y, z + 0.054 * dz), 0.022, 16)
            box(s, "carbon", (x - 0.096, y, z + 0.058 * dz), (0.058, 0.073, 0.045), bevel=0.008)
            rod(s, "brass", (x - 0.113, y, z + 0.052 * dz), (x - 0.136, y, z + 0.071 * dz), 0.012, 14)
    for h in (0.26, 1.82):
        rod(s, "carbon", (-0.381, -0.399, h), (-0.381, 0.4, h), 0.031)
    for z in (0.254, 1.84):
        plate(s, "brushed-aluminium", pi / 2, 0.31, z, 0.909, 0.066, 0.033, 0.009)
    finish(s, "truss-and-harnesses", root)


def phased_panel(parent, d):
    # The red-edged panels face away from the bus, with the ribbed substrate
    # visible in the PAZ side elevation. Internal element pattern is indicative.
    s = skin()
    n = 12

    def poly(r, z):
        return [(r * cos((i + 0.5) * tau / n), r * sin((i + 0.5) * tau / n), z) for i in range(n)]

    loft(
        s,
        "thermal-red",
        [poly(r, z) for r, z in ((0.423, -0.028), (0.434, -0.025), (0.436, 0.011), (0.426, 0.016))],
        smooth=False,
        caps=True,
    )
    loft(s, "ivory", [poly(0.424, -0.037), poly(0.424, -0.029)], smooth=False, caps=True)
    loft(s, "ceramic-cloth", [poly(0.422, 0.016), poly(0.415, 0.021)], smooth=False, caps=True)
    for i in range(n):
        a = tau * i / n
        for z in (-0.036, 0.021):
            rod(s, "micron-veins", radial(a, 0.402, z), radial(a, 0.447, z), 0.005, 9)
        plate(s, "carbon", a, 0.421, -0.006, 0.022, 0.067, 0.019, 0.002)
        for j in range(4):
            b = a + (j - 1.5) * 0.107
            drum(s, "rivets", 0.0048, -0.041, -0.036, 9, radial(b, 0.388, 0))
        # Step down from the mount to the peripheral flange.
        p = []
        for r, h in ((0.081, 0.067), (0.147, 0.058), (0.224, 0.052), (0.314, 0.042), (0.403, 0.036)):
            p.append(
                [
                    radial(a, r, z, t)
                    for z, t in ((-0.035, 0.0034), (-h, 0.0034), (-h, -0.0034), (-0.035, -0.0034))
                ]
            )
        loft(s, "micro-blanket", p, smooth=False, caps=True)
        if not i % 2:
            ring(s, "ivory", 0.065, -0.037, 0.0019, 36, 6, radial(a, 0.198, 0))
    for radius, depth in ((0.08, 0.081), (0.217, 0.051), (0.354, 0.043), (0.397, 0.042)):
        turn(
            s,
            "micro-blanket",
            [
                (radius + 0.003, -0.035),
                (radius + 0.003, -depth),
                (radius - 0.003, -depth),
                (radius - 0.003, -0.035),
            ],
            132,
        )
    drum(s, "brushed-aluminium", 0.087, -0.092, -0.039, 92, bevel=0.006)
    drum(s, "micron-carbon", 0.073, -0.097, -0.088, 82, bevel=0.004)
    for i in range(20):
        a = tau * i / 20
        drum(s, "rivets", 0.005, -0.097, -0.089, 8, radial(a, 0.079, 0))
    for i in range(14):
        y = (i - 6.5) * 0.052
        for j in range(14):
            x = (j - 6.5) * 0.052
            if x * x + y * y < 0.129:
                box(s, "enamel" if (i + j) % 7 else "micro-blanket", (x, y, 0.0215), (0.0516, 0.0516, 0.001))
    # Pair of flexible leads running between the centre plate and the edge electronics.
    for sign in (-1, 1):
        pipe(
            s,
            "micron-pitch",
            [
                (sign * x, y, z)
                for x, y, z in [
                    (0.041, -0.009, -0.091),
                    (0.079, -0.089, -0.107),
                    (0.097, -0.165, -0.111),
                    (0.111, -0.203, -0.089),
                    (0.132, -0.262, -0.053),
                    (0.139, -0.314, -0.04),
                ]
            ],
            0.0045,
            10,
        )
        box(s, "steel", (sign * 0.142, -0.316, -0.048), (0.027, 0.043, 0.02), 0.42 * sign, 0.004)
    ob = finish(
        s,
        "broadband-upper" if d < 0 else "broadband-lower",
        parent,
        (-0.608, 0.443 * d, TT_AXIS - 0.469 * d),
        0.217 * d,
    )
    ob.rotation_euler.y = -pi / 2
    ob["sides"] = n


def optical_pod(parent):
    s = skin()
    wrapped_box(s, "blanket", (0, 0, 0.097), (0.189, 0.178, 0.132), 13)
    box(s, "micron-carbon", (0, 0, 0.149), (0.184, 0.167, 0.081), bevel=0.013)
    drum(s, "brushed-aluminium", 0.069, 0.183, 0.218, 64, bevel=0.004)
    turn(
        s,
        "micron-pitch",
        [(0.063, 0.218), (0.07, 0.223), (0.066, 0.275), (0.06, 0.287), (0.051, 0.287), (0.049, 0.243)],
        66,
    )
    ring(s, "titanium", 0.061, 0.279, 0.004, 66)
    for i in range(6):
        ring(s, "micron-veins", 0.068, 0.225 + i * 0.007, 0.0014, 66)
    turn(s, "relay", [(0.05, 0.231), (0.044, 0.254), (0.03, 0.261), (0, 0.263)], 84)
    for j in range(12):
        a = tau * j / 12
        drum(s, "micron-veins", 0.0041, 0.187, 0.193, 8, radial(a, 0.079, 0))
        drum(s, "steel", 0.002, 0.192, 0.194, 6, radial(a, 0.079, 0))
    for sign in (-1, 1):
        box(s, "steel", (0.093 * sign, 0, 0.153), (0.011, 0.064, 0.071), bevel=0.003)
        rod(s, "micron-veins", (0.096 * sign, 0, 0.151), (0.109 * sign, 0, 0.151), 0.016, 28)
    return finish(s, "tracker-fore", parent)


def microsat_payload(root):
    frames = node("broadband-panels", root)
    cameras = node("optical-link", root)
    for d in (-1, 1):
        phased_panel(frames, d)
        h = TT_AXIS + 0.665 * d
        ob = optical_pod(cameras) if d < 0 else linked(master, cameras, "tracker-aft")
        if d < 0:
            master = ob
        ob.location = (-0.425, d * 0.266, h)
        ob.rotation_euler.x = pi / 2 - 0.246 * d
        # Place optical axes on the two diagonals visible either side of the folded pair.
        ob.rotation_euler.z = -0.51 if d < 0 else pi + 0.51
        s = skin()
        a = (-0.51, 0.421 * d, TT_AXIS - 0.469 * d)
        for sign in (-1, 1):
            rod(s, "micron-pitch", a, (-0.375, d * 0.392, a[2] + sign * 0.209), 0.022, 22)
            rod(s, "micron-carbon", a, (-0.381, -d * 0.241, a[2] + sign * 0.241), 0.018, 20)
            rod(s, "micron-veins", (-0.382, d * 0.33, h), (-0.41, d * 0.357, h + sign * 0.128), 0.026, 16)
        box(s, "carbon", a, (0.078, 0.151, 0.186), bevel=0.012)
        rod(s, "steel", (-0.487, d * 0.268, h), (-0.31, d * 0.306, h), 0.043, 38)
        wrapped_box(s, "micron-foil", (-0.31, 0.281 * d, h), (0.172, 0.202, 0.164), 22)
        wrapped_box(s, "blanket", (-0.266, 0.359 * d, TT_AXIS - 0.275 * d), (0.137, 0.192, 0.154), 14)
        pipe(
            s,
            "micron-pitch",
            [
                (-0.415, d * 0.34, h),
                (-0.45, 0.239 * d, h - 0.11 * d),
                (-0.421, 0.195 * d, h - 0.209 * d),
                (-0.358, 0.217 * d, h - 0.289 * d),
                (-0.242, 0.322 * d, h - 0.314 * d),
            ],
            0.011,
            16,
        )
        for sign in (-1, 1):
            rod(s, "titanium", (-0.38, d * 0.407, h), (-0.391, d * 0.472, h + sign * 0.039), 0.013, 17)
        # The small circular end cap is distinct from the large rectangular camera.
        rod(s, "brushed-aluminium", (-0.37, d * 0.407, h), (-0.383, d * 0.526, h - 0.033 * d), 0.048, 42)
        rod(
            s, "thermal-red", (-0.383, d * 0.526, h - 0.033 * d), (-0.386, d * 0.55, h - 0.038 * d), 0.046, 52
        )
        rod(s, "burgundy", (-0.386, d * 0.55, h - 0.038 * d), (-0.388, d * 0.559, h - 0.04 * d), 0.041, 52)
        finish(s, "microsat-bracket-" + str(d), cameras)


def instrument_racks(root):
    # Insulated cylindrical pods, tilted end trays and their cable clips are
    # most legible on the outward-looking side of the second PAZ passenger.
    for d in (-1, 1):
        s = skin()
        for sign in (-1, 1):
            h = TT_AXIS + sign * 0.481
            y = d * 0.244
            box(s, "micro-blanket", (-0.311, y, h), (0.215, 0.193, 0.247), bevel=0.046)
            for x, key, r, length in (
                (-0.246, "ivory", 0.127, 0.184),
                (-0.265, "brushed-aluminium", 0.116, 0.187),
                (-0.286, "ceramic-cloth", 0.099, 0.185),
                (-0.302, "enamel", 0.06, 0.191),
            ):
                rod(s, key, (x, y, h), (x, y + d * length, h), r, 68)
            for t in (-1, 1):
                for k in range(6):
                    x = -0.312 + k * 0.022
                    z = h + t * 0.089
                    rod(s, "rivets", (x, y + d * 0.159, z), (x, y + d * 0.19, z), 0.0031, 8)
            for x in (-0.224, -0.341):
                box(s, "micron-carbon", (x, 0.346 * d, h), (0.025, 0.189, 0.281), bevel=0.004)
            if sign != d:
                for i in (-1, 1):
                    p = (-0.497, d * 0.354, h + i * 0.076)
                    q = (-0.376, d * 0.406, h + i * 0.103)
                    rod(s, "carbon", p, q, 0.024, 16)
                    rod(s, "brushed-aluminium", p, (-0.513, 0.391 * d, p[2]), 0.012)
                continue
            # A dark vertical blanket, fastened over the frame, with raised creases.
            x = -0.418
            wrapped_box(s, "blanket", (x, d * 0.369, h - 0.154 * sign), (0.093, 0.104, 0.661), 33)
            for i in range(9):
                z = h + sign * (-0.398 + i * 0.059)
                if not i % 3:
                    box(s, "micron-pitch", (x, d * 0.372, z), (0.118, 0.115, 0.017), bevel=0.006)
                pipe(
                    s,
                    "micron-carbon",
                    [
                        (x - 0.023, d * 0.418, z - 0.035),
                        (x - 0.007, d * 0.428, z - 0.02),
                        (x + 0.026, d * 0.427, z),
                        (x + 0.029, d * 0.419, z + 0.013),
                    ],
                    0.0042,
                    9,
                )
            for k in range(4):
                dz = k * 0.013
                r = 0.355 + k * 0.012
                tube(
                    s,
                    "micron-pitch" if k != 0 else "wire",
                    [
                        (-0.186, r * d, h + 0.208 * sign + dz),
                        (-0.228, r * d, h + sign * 0.249 + dz),
                        (-0.325, r * d, h + 0.29 * sign + dz),
                        (-0.419, r * d, h + 0.304 * sign + dz),
                        (-0.46, r * d, h + 0.287 * sign + dz),
                        (-0.47, r * d, h + 0.215 * sign + dz),
                        (-0.438, r * d, h + 0.139 * sign + dz),
                    ],
                    0.0053,
                )
            wrapped_box(s, "micron-foil", (-0.355, d * 0.366, h + 0.188 * sign), (0.191, 0.159, 0.194), 33)
            for j in range(3):
                box(
                    s,
                    "micron-bronze",
                    (-0.356, d * 0.447, h + (0.123 + 0.067 * j) * sign),
                    (0.166, 0.002, 0.008),
                    bevel=0.0007,
                )
            for t in (-1, 1):
                x = -0.357 + 0.073 * t
                for j in range(3):
                    h0 = h + (0.113 + 0.074 * j) * sign
                    rod(s, "rivets", (x, d * 0.441, h0), (x, d * 0.45, h0), 0.006, 8)
        r = 0.391 * d
        for i in range(4):
            z = TT_AXIS + (i - 1.5) * 0.426
            start = (-0.36, r, z)
            end = (-0.268, r, z + 0.077)
            rod(s, "thermal-red" if i == 2 else "micron-pitch", start, end, 0.014)
            pipe(
                s,
                "micron-pitch",
                [
                    (-0.421, r, z),
                    (-0.462, r, z + 0.026),
                    (-0.464, r, z + 0.074),
                    (-0.458, r, z + 0.084),
                    (-0.404, r, z + 0.091),
                ],
                0.008,
                16,
            )
        # Articulated camera tray with two gold clips, visible beyond the outer rail.
        h = TT_AXIS + 0.865 * d
        box(s, "brushed-aluminium", (-0.243, d * 0.277, h), (0.412, 0.233, 0.037), bevel=0.011, tilt=0.154)
        box(
            s,
            "ceramic-cloth",
            (-0.24, d * 0.277, h + d * 0.024),
            (0.35, 0.204, 0.021),
            bevel=0.009,
            tilt=0.154,
        )
        for n in range(7):
            box(s, "steel", (-0.384 + 0.046 * n, d * 0.278, h + d * 0.033), (0.003, 0.197, 0.007), tilt=0.154)
        for t in (-1, 1):
            y = d * 0.277 + t * 0.099
            rod(s, "titanium", (-0.069, y, h), (0.066, y, h - d * 0.102), 0.016, 18)
            rod(s, "steel", (-0.441, y, h), (-0.465, y, h + 0.063 * d), 0.014, 14)
            rod(s, "micron-carbon", (-0.417, y, h - d * 0.016), (-0.411, y, h - 0.187 * d), 0.016, 16)
            box(s, "brass", (-0.359, y, h - d * 0.018), (0.034, 0.047, 0.028), bevel=0.006)
        # Gold-over-black harness ties beside the long folding rails.
        for h in (0.728, 1.369):
            for i in range(4):
                x = 0.222 - i * 0.017
                pipe(
                    s,
                    "micron-pitch" if i != 0 else "wire",
                    [
                        (x, d * 0.542, h),
                        (x + 0.032, d * 0.491, h + 0.047),
                        (0.291, 0.422 * d, h + 0.055),
                        (0.361, 0.354 * d, h - 0.043),
                    ],
                    0.0047,
                    10,
                )
        finish(s, "flight-equipment-" + str(d), root)
