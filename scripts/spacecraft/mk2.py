"""Cocoa, October 2019. Three separate shells, as seen before the Florida work stopped."""

finishes.update(
    {
        "cocoa-brushed": ("c4c5c1", 0.72, 0.367),
        "cocoa-tint": ("ffffff", 0.913, 0.213),
        "cocoa-mirror": ("d1d0cc", 0.922, 0.168),
        "cocoa-stock": ("c9cace", 0.913, 0.213),
        "cocoa-pewter": ("bcbec1", 0.897, 0.205),
        "cocoa-wall": ("737374", 0.763, 0.434),
        "cocoa-interior": ("222225", 0.132, 0.79),
        "cocoa-haz": ("948276", 0.829, 0.358),
        "cocoa-mill": ("76787b", 0.887, 0.283),
        "cocoa-night": ("242529", 0.58, 0.455),
        "cocoa-yard": ("53433d", 0.569, 0.478),
        "cocoa-red": ("823c2b", 0.481, 0.543),
    }
)

PITCH = 1.829


def cocoa_port(root, a, course, covered):
    """Weld surround, perforated mounting land and, on the upper port, a twin-cut cover."""
    s = skin()
    z = PITCH * (course + 0.5)
    xrad, yrad = (0.565, 0.494) if covered else (0.503, 0.369)
    count = 32 if covered else 28
    steps = count * 4
    phi = circle(0, tau, steps)[:-1]

    def p(u, v, depth):
        return radial(a + u / 4.5, 4.5 + depth, z + v)

    def boundary(kind, d):
        return [
            p(kind * cos(t) / max(abs(cos(t)), abs(sin(t))), kind * sin(t) / max(abs(cos(t)), abs(sin(t))), d)
            for t in phi
        ]

    def arc(w, d, dents=0):
        return [
            p(
                (xrad + w) * cos(t),
                (yrad + w) * sin(t),
                d + dents * (0.6 * sin(16 * t) + 0.37 * sin(21 * t + 0.43)),
            )
            for t in phi
        ]

    # The two-sided rolled sheet stops at the perimeter of a square service patch.
    m = PITCH / 2
    outside = [a + m / 4.5, a + tau - m / 4.5]
    turn(s, "cocoa-stock", [(4.5, z - m), (4.5, z + m)], 256, arc=outside)
    # The opposing wall is deep in the closed barrel, away from the gallery environment.
    turn(s, "cocoa-interior", [(4.472, z + m), (4.472, z - m)], 200, arc=outside)
    if covered:
        loft(s, "cocoa-stock", [boundary(m, 0), arc(0.239, 0), arc(0.197, 0), arc(0.175, 0.003, 0.0017)])
    else:
        # Paint a heat-affected zone directly on the curved patch to avoid coplanar decals.
        tint = skin()
        shades = []
        rows = []
        for f in circle(0, 1, 20):
            row = []
            for t in phi:
                side = m / max(abs(cos(t)), abs(sin(t)))
                u = ((1 - f) * side + f * (xrad + 0.175)) * cos(t)
                v = ((1 - f) * side + f * (yrad + 0.175)) * sin(t)
                grain = (
                    0.46 * sin(68 * u + 1.62 * cos(6 * v))
                    + 0.24 * sin(187 * u + 14 * v)
                    + 0.30 * cos(119 * u - 36 * v)
                )
                edge = max(0, min(1, (0.364 - abs(u) + 0.047 * grain) * 9)) * max(0, min(1, (-v - 0.392) * 9))
                heat = edge * (0.78 + 0.195 * grain) * min(1, (m + v) * 13)
                shades.extend((0.584 - 0.31 * heat, 0.591 - 0.417 * heat, 0.617 - 0.5 * heat, 1))
                row.append(
                    p(u, v, f**12 * (0.003 + 0.0017 * (0.6 * sin(16 * t) + 0.37 * sin(21 * t + 0.43))))
                )
            rows.append(row)
        loft(tint, "cocoa-tint", rows)
        skin_obj = finish(tint, "cocoa-discoloration", root)
        colors = skin_obj.data.color_attributes.new(name="Weld tint", type="BYTE_COLOR", domain="POINT")
        colors.data.foreach_set("color", shades)
        tree = material("cocoa-tint").node_tree
        color = tree.nodes.new(type="ShaderNodeVertexColor")
        color.layer_name = "Weld tint"
        shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
        tree.links.new(color.outputs["Color"], shader.inputs["Base Color"])
    loft(s, "cocoa-haz", [arc(0.175, 0.003, 0.0017), arc(0.166, 0.011, 0.005), arc(0.134, 0.012, 0.012)])
    loft(s, "cocoa-pewter", [arc(0.134, 0.012, 0.012), arc(0.10, 0.018, 0.009), arc(0.079, 0.024)])
    loft(s, "cocoa-mirror", [arc(0.079, 0.024), arc(0.074, 0.035), arc(0.068, 0.037)])
    loft(s, "cocoa-wall", [arc(0.068, -0.039), arc(0.097, -0.034), arc(0.19, -0.028), boundary(m, -0.028)])
    loft(s, "steel", [arc(0, 0.037), arc(-0.008, 0.032), arc(-0.008, -0.033), arc(0, -0.039)])

    # One sector per through-hole. Follow the curved outer/inner edges all the way round.
    for i in range(count):
        t0, t1 = i * tau / count, (i + 1) * tau / count
        angle = (t0 + t1) / 2
        outline = []
        for t in circle(t0, t1, 4)[:-1]:
            outline.append(((xrad + 0.068) * cos(t), (yrad + 0.068) * sin(t)))
        for d in circle(0.068, 0, 4)[:-1]:
            outline.append(((xrad + d) * cos(t1), (yrad + d) * sin(t1)))
        for t in circle(t1, t0, 4)[:-1]:
            outline.append((xrad * cos(t), yrad * sin(t)))
        for d in circle(0, 0.068, 4)[:-1]:
            outline.append(((xrad + d) * cos(t0), (yrad + d) * sin(t0)))

        def small(r, depth):
            return [
                p((xrad + 0.034) * cos(angle) + r * cos(t), (yrad + 0.034) * sin(angle) + r * sin(t), depth)
                for t in circle(angle - pi / 4, angle + 7 * pi / 4, 16)[:-1]
            ]

        loft(
            s,
            "cocoa-stock",
            [
                [p(u, v, 0.037) for u, v in outline],
                small(0.0213, 0.037),
                small(0.0185, 0.037),
                small(0.014, 0.034),
            ],
        )
        loft(s, "engine-alloy", [small(0.014, 0.034), small(0.014, -0.035)])
        loft(
            s,
            "cocoa-wall",
            [small(0.014, -0.035), small(0.018, -0.039), [p(u, v, -0.039) for u, v in outline]],
        )

    if covered:
        # The plate sits a little behind the lip. Each cutout occupies its own half ellipse.
        for side in (-1, 1):
            u0 = side * 0.31
            w, h = (0.083, 0.11) if side == -1 else (0.094, 0.141)
            start = 0 if side == 1 else pi

            def rim(d):
                points = [
                    p(0.562 * cos(t), 0.491 * sin(t), d)
                    for t in circle(start - pi / 2, start + pi / 2, 64)[:-1]
                ]
                return points + [p(0, side * y, d) for y in circle(0.491, -0.491, 32)[:-1]]

            def rectangle(b, d):
                pts = []
                for i in range(96):
                    # Link both outboard corners to a wider arc, so the transition
                    # between the ellipse and an offset rectangular cut cannot fold.
                    if i <= 22:
                        fraction = 0.25 * i / 22
                    elif i <= 42:
                        fraction = 0.25 + 0.5 * (i - 22) / 20
                    elif i <= 64:
                        fraction = 0.75 + 0.25 * (i - 42) / 22
                    else:
                        fraction = 1 + (i - 64) / 32
                    alpha = -pi / 2 + start + pi * fraction
                    x, y = cos(alpha), sin(alpha)
                    m = max(abs(x), abs(y))
                    pts.append(p(u0 + (w + b) * x / m, (h + b) * y / m, d))
                return pts

            # Resample the curved metal between the seal and the rectangular cuts.
            rows = []
            for f in circle(0, 1, 13):
                row = []
                for v0, v1 in zip(rim(0.021), rectangle(0.024, 0.021)):
                    x, y, pos_z = Vector(v0).lerp(Vector(v1), f)
                    scale = 4.521 / sqrt(x * x + y * y)
                    row.append((scale * x, scale * y, pos_z))
                rows.append(row)
            loft(s, "cocoa-pewter", rows + [rectangle(0.011, 0.021), rectangle(0.009, 0.023)])
            loft(s, "rim", [rectangle(0.009, 0.023), rectangle(0, 0.015)], smooth=False)
            loft(
                s,
                "engine-alloy",
                [rectangle(0, 0.015), rectangle(0, -0.052), rectangle(0.008, -0.061)],
                smooth=False,
            )
            loft(s, "cocoa-wall", [rectangle(0.008, -0.061), rim(-0.061)])
    else:
        # Small grip crossing the left edge, and the visible irregular heat tint under the lip.
        pipe(
            s,
            "steel",
            [
                p(-0.521, -0.083, 0.032),
                p(-0.434, -0.083, 0.069),
                p(-0.434, 0.082, 0.071),
                p(-0.518, 0.082, 0.032),
            ],
            0.009,
            12,
        )
    finish(s, "cocoa-cover" if covered else "cocoa-opening", root, holes=count)


def cocoa_stock(root):
    """Panel boundaries are welded into the skin. Reflective ripples are in the geometry."""
    s = skin()
    for i in range(15):
        z = i * PITCH
        count = 12
        if i in (5, 12):
            cocoa_port(root, -0.174 if i == 12 else 0.231, i, i == 12)
        else:
            offset = (i % 2) * 0.199 + 0.137 + 0.022 * sin(i)
            for j in range(count):
                a0 = offset + j * tau / count

                def pt(a, t):
                    wave = (
                        0.007 * sin(a * 13 + 4 * t + i)
                        + 0.008 * cos(21 * a + 0.31 * cos(t * 7) + i)
                        + 0.003 * sin(47 * a - 6 * t + 0.3 * i)
                    )
                    ripple = 0.011 * cos(9 * a + z) * cos(8 * t) * sin(t * pi) ** 3
                    dent = (0.009 + 0.004 * sin(17 * a)) * cos(t * pi) ** 44
                    return radial(a, 4.5 + wave * sin(pi * t) + ripple - dent, z + t * PITCH)

                key = ("cocoa-stock", "cocoa-mirror", "cocoa-stock", "cocoa-pewter", "cocoa-mirror")[
                    (i * 3 + j) % 5
                ]
                loft(
                    s,
                    key,
                    [
                        [pt(a, t) for a in circle(a0, a0 + tau / count, 16)]
                        for t in (0, 0.017, 0.053, 0.119, 0.228, 0.411, 0.616, 0.769, 0.908, 0.961, 0.99, 1)
                    ],
                    closed=False,
                )
                tube(s, "cocoa-mill", [pt(a0, t) for t in circle(0, 1, 13)], 0.007, 6)
            turn(s, "cocoa-interior" if 1 < i < 13 else "cocoa-wall", [(4.472, z + PITCH), (4.472, z)], 144)
        if i:
            band(s, "cocoa-haz", 4.503, z, 0.019, 192)
            band(s, "cocoa-mill", 4.504, z + 0.012, 0.006, 192)
            band(s, "cocoa-wall", 4.459, z, 0.044, 144)
    for z in (0, 15 * PITCH):
        turn(
            s,
            "steel",
            [
                (4.453, z - 0.014),
                (4.508, z - 0.014),
                (4.511, z + 0.002),
                (4.454, z + 0.002),
                (4.453, z - 0.014),
            ],
            192,
        )
    for i in range(36):
        bolt(s, "engine-alloy", i * tau / 36, 4.479, 15 * PITCH - 0.082, 0.013, 0.024, n=8)
    for i in (3, 10, 11):
        for j in range(32):
            a = -0.681 + 0.044 * j
            bolt(s, "cocoa-haz", a, 4.488, (i + 0.53) * PITCH, 0.011, 0.024, n=8)
    finish(s, "cocoa-courses", root, courses=15)

    # Recessed surfaces and structure are schematic behind the two open ends.
    s = skin()
    for d in (-1, 1):
        upper = d > 0
        z = 23.903 if upper else 3.015
        dome = [(4.476 * cos(t), z + d * 1.875 * sin(t)) for t in circle(0, pi / 2, 32)]
        turn(s, "cocoa-brushed", dome if upper else dome[::-1], 160)
        for j in range(24):
            a = tau * j / 24
            tube(s, "cocoa-mill", [radial(a, r + 0.004, h + d * 0.004) for r, h in dome[:-2]], 0.009, 6)
        ring(s, "engine-alloy", 4.414, z, 0.064, 144, 8)
        for j in range(2):
            ring(s, "steel", 4.44, z + d * (1.513 + j * 1.106), 0.037, 144, 8)
        drum(s, "steel", 0.324, z + 1.857 * d - 0.037, z + 1.857 * d + 0.037, 64, bevel=0.014)
    finish(s, "cocoa-bulkheads", root)


def cocoa_radius(h):
    if h <= 0:
        return 4.5
    if h <= 6.1:
        return 4.5 - 0.79 * (h / 6.1) ** 2
    t = h - 6.1
    return 3.71 - (1.58 / 6.1) * t - 0.02044 * t * t


def cocoa_cones(root, nose):
    s = skin()
    origin_h = 6.1 if nose else -5 * PITCH
    cap = 7.65 if nose else 5 * PITCH + 6.1
    starts = [0, 2.95, 5.82, 7.65] if nose else [i * PITCH for i in range(6)] + [5 * PITCH + 3.05, cap]
    for i, lo in enumerate(starts[:-1]):
        hi = starts[i + 1]
        panels = (16, 16, 8)[i] if nose else (12 if i < 5 else 16)
        offset = (i % 2) * 0.19 + 0.091
        for j in range(panels):
            a0 = offset + j * tau / panels

            def pt(a, t):
                z = lo + (hi - lo) * t
                r = cocoa_radius(z + origin_h)
                delta = (
                    0.009 * cos(7 * a + z * 2)
                    + 0.006 * sin(28 * a + 3 * t)
                    + 0.0021 * sin(43 * a - 8 * t + lo)
                )
                wave = delta * sin(pi * t) - 0.008 * cos(t * pi) ** 44
                return radial(a, r + wave, z)

            key = ("cocoa-mirror", "cocoa-stock", "cocoa-mirror", "cocoa-pewter", "cocoa-stock")[(i + j) % 5]
            loft(
                s,
                key,
                [
                    [pt(a, t) for a in circle(a0, a0 + tau / panels, 192 // panels)]
                    for t in (
                        0,
                        0.016,
                        0.052,
                        0.135,
                        0.221,
                        0.353,
                        0.481,
                        0.634,
                        0.753,
                        0.84,
                        0.905,
                        0.957,
                        0.983,
                        1,
                    )
                ],
                closed=False,
            )
            tube(s, "cocoa-mill", [pt(a0, t) for t in circle(0, 1, 15)], 0.007, 6)
        turn(s, "cocoa-wall", [(cocoa_radius(origin_h + z) - 0.031, z) for z in circle(hi, lo, 8)], 144)
        r = cocoa_radius(origin_h + lo)
        ring(s, "cocoa-mill", r - 0.006, lo, 0.014, 192, 7)
        ring(s, "engine-alloy", r - 0.049, lo + 0.026, 0.028, 144, 7)
        if i == len(starts) - 2:
            for j in range(86):
                z = (hi + lo) / 2
                a = tau * j / 86
                bolt(s, "cocoa-haz", a, cocoa_radius(origin_h + z) - 0.014, z, 0.009, 0.031, n=8)
    for z in (0, cap):
        r = cocoa_radius(origin_h + z)
        turn(
            s,
            "cocoa-stock",
            [
                (r - 0.049, z - 0.018),
                (r + 0.004, z - 0.018),
                (r + 0.008, z + 0.008),
                (r - 0.049, z + 0.008),
                (r - 0.049, z - 0.018),
            ],
            192,
        )
    if nose:
        ring(s, "steel", 0.552, cap - 0.045, 0.023, 96, 9)
    else:
        # Opposite lifting eyes at the narrow end. Keep the centre hollow for high angles.
        for i in range(4):
            a = tau * (i + 0.035) / 4
            pipe(
                s,
                "engine-alloy",
                [
                    radial(a, r + 0.007, cap - 0.155, -0.064),
                    radial(a, r + 0.022, cap + 0.135, -0.064),
                    radial(a, r + 0.022, cap + 0.135, 0.064),
                    radial(a, r + 0.007, cap - 0.155, 0.064),
                ],
                0.019,
                12,
            )
            for x in (-0.064, 0.064):
                plate(s, "cocoa-mill", a, r + 0.023, cap - 0.088, 0.076, 0.149, 0.067, 0.014, x)
        ring(s, "titanium", r + 0.067, cap - 0.461, 0.05, 144, 9)
        # A slight ring of projections is visible inside the open throat from above.
        for j in range(48):
            a = tau * j / 48
            plate(s, "engine-alloy", a, r - 0.028, cap - 0.247, 0.065, 0.412, 0.103, 0.01)
            bolt(s, "titanium", a, r - 0.098, cap - 0.127, 0.022, 0.038, n=10)
    finish(s, "cocoa-point" if nose else "cocoa-transition", root, courses=len(starts) - 1)


def cocoa_stand(root, label, x, height, r, skirt):
    support = node(label, root, (x, 0, 0))
    s = skin()
    # Dark welded steel support hoops. The lower two are partly shrouded in the yard shots.
    depth = 0.39 if not skirt else 1.263 if x else 2.95
    key = "cocoa-yard" if not skirt else "cocoa-night"
    lower = height - depth
    turn(
        s,
        key,
        [
            (r - 0.25, lower),
            (r + 0.112, lower),
            (r + 0.12, lower + 0.036),
            (r + 0.12, height - 0.054),
            (r + 0.104, height - 0.026),
            (r - 0.25, height - 0.026),
            (r - 0.25, lower),
        ],
        192,
        smooth=False,
    )
    for z in (lower + 0.017, height - 0.025):
        turn(
            s,
            key,
            [
                (r - 0.33, z - 0.022),
                (r + 0.17, z - 0.022),
                (r + 0.179, z - 0.015),
                (r + 0.179, z + 0.017),
                (r + 0.17, z + 0.025),
                (r - 0.33, z + 0.025),
                (r - 0.33, z - 0.022),
            ],
            192,
        )
    if skirt:
        for i in range(24):
            a = tau * i / 24
            plate(s, "carbon-satin", a, r + 0.128, (height + lower) / 2, 0.041, depth, 0.033, 0.008)
            for j in range(4):
                bolt(
                    s,
                    "engine-alloy",
                    a,
                    r + 0.138,
                    lower + 0.088 + j * (depth - 0.176) / 3,
                    0.017,
                    0.018,
                    n=8,
                )
    finish(s, label + "-hoop", support)
    s = skin()
    key = "cocoa-night" if skirt else "cocoa-red"
    # Box feet, two flanges on each web, and paired angle braces.
    rim = r - 0.076
    plate(s, key, 0, rim, lower / 2, 0.249, lower, 0.246, 0.014)
    for b in (-0.136, 0.136):
        plate(s, "cocoa-yard", 0, rim + b, lower / 2, 0.29, lower, 0.041, 0.008)
    for z in (0.039, lower - 0.029):
        plate(s, key, 0, rim, z, 0.544, 0.069, 0.492, 0.012)
        for u in (-0.214, 0.214):
            for v in (-0.198, 0.198):
                drum(s, "engine-alloy", 0.039, z + 0.019, z + 0.071, 6, radial(0, rim + u, 0, v), 0.005)
                drum(s, "cocoa-haz", 0.02, z + 0.069, z + 0.096, 12, radial(0, rim + u, 0, v), 0.004)
    for d in (-1, 1):
        brace(
            s,
            key,
            radial(0, rim, lower * 0.35, d * 0.1),
            radial(d * 0.224, rim, lower - 0.03),
            0.122,
            0.153,
            d * 0.216,
            0.008,
        )
    plate(s, "cocoa-yard", 0, rim + 0.161, lower * 0.316, 0.282, 0.307, 0.031, 0.006)
    if not skirt:
        q = tau / 8
        brace(
            s, key, radial(0, rim - 0.078, 0.471), radial(q, rim - 0.078, lower - 0.267), 0.097, 0.103, q / 2
        )
        brace(
            s, key, radial(q, rim + 0.046, 0.471), radial(0, rim + 0.046, lower - 0.267), 0.097, 0.103, q / 2
        )
        brace(s, key, radial(0, rim, 0.285), radial(q, rim, 0.285), 0.117, 0.136, q / 2)
    master = finish(s, label + "-foot", support, az=0.144)
    for j in range(1, 8):
        part = linked(master, support, label + "-foot-" + str(j + 1))
        part.rotation_euler.z = 0.144 + j * tau / 8


def mark_two(root):
    barrel = node("cocoa-barrel", root, (0, 0, 4.22), spreadX=0, spreadZ=0)
    middle = node("cocoa-shoulder", root, (-11.22, 0, 3.34), spreadX=0, spreadZ=29.435)
    nose = node("cocoa-nose", root, (11.22, 0, 3.24), spreadX=0, spreadZ=46.68)
    cocoa_stock(barrel)
    cocoa_cones(middle, False)
    cocoa_cones(nose, True)
    stands = node("cocoa-stands", root)
    cocoa_stand(stands, "barrel-stand", 0, 4.22, 4.5, True)
    cocoa_stand(stands, "shoulder-stand", -11.22, 3.34, 4.5, True)
    cocoa_stand(stands, "point-stand", 11.22, 3.24, 3.71, False)
