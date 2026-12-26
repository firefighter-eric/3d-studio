"""Turned Christmas ornaments, with wire bails and raised decoration."""


def bead(s, key, p, r, n=12, m=7):
    profile = [(r * sin(j * pi / m), -r * cos(j * pi / m)) for j in range(m + 1)]
    turn(s, key, profile, n, p)


def bail(s, r, z):
    # Scalloped brass cap, pressed vertical flutes and a wire suspension loop.
    turn(
        s,
        "Brass",
        [
            (r * 0.96, z),
            (r, z + r * 0.14),
            (r * 0.934, z + r * 0.607),
            (r * 0.836, z + r * 0.746),
            (0, z + r * 0.751),
        ],
        24,
    )
    for i in range(16):
        a = tau * i / 16
        rod(s, "Gilt", radial(a, r * 0.966, z - 0.12 * r), radial(a, r * 0.895, z + 0.582 * r), r * 0.079, 7)
    ring(s, "Gilt", r * 0.969, z + 0.091 * r, 0.069 * r, 28, 5)
    ring(s, "Aged", r * 0.829, z + 0.715 * r, 0.077 * r, 28, 5)
    tube(
        s,
        "Brass",
        [(r * 0.511 * sin(t), 0, z + r * (1.105 + 0.544 * cos(t))) for t in circle(-2.571, 2.571, 22)],
        0.062 * r,
        7,
    )
    return z + r * 1.649


def glass_ball(key, detail):
    s = skin()
    r = 0.08
    if detail == "pleat":
        # Alternating convex and recessed blown flutes, half a turn of twist.
        rows = []
        count = 144 if MASTER else 60
        for t in circle(0.018, pi - 0.138, 68 if MASTER else 22):
            row = []
            for k in range(count):
                a = tau * k / count
                profile = 0.937 + 0.063 * cos(12 * a)
                row.append(radial(a + 0.456 * t, r * (1 - (1 - profile) * sin(t)) * sin(t), -r * cos(t)))
            rows.append(row)
        loft(s, key, rows, caps=True)
        for j in range(6):
            tube(
                s,
                "Champagne",
                [
                    radial(0.456 * t + j * tau / 6, 1.003 * r * sin(t), -r * cos(t))
                    for t in circle(0.022, pi - 0.151, 53)
                ],
                0.000849,
                6,
            )
    else:
        bead(s, key, (0, 0, 0), r, 104 if MASTER else 44, 62 if MASTER else 26)
    if detail == "filigree":
        # A linked gold arabesque, set onto the sphere in latitude/longitude.
        for sign in (-1, 1):
            paths = [[], []]
            for j in range(209):
                a = tau * j / 208
                b = sign * (0.147 + 0.105 * cos(8 * a))
                paths[0].append(radial(a, 0.08041 * cos(b), 0.08041 * sin(b)))
                t = sign * (0.337 + 0.072 * cos(8 * a + pi))
                paths[1].append(radial(a, 0.0804 * cos(t), 0.0804 * sin(t)))
            for path in paths:
                tube(s, "Gilt", path, 0.000726, 6)
            ring(s, "Champagne", 0.069956, sign * 0.03984, 0.000634, 74, 6)
        for j in range(8):
            a = j * tau / 8
            path = [
                radial(a + u, 0.08033 * cos(v), 0.08033 * sin(v))
                for u, v in ((0, 0.14), (0.086, 0), (0, -0.14), (-0.086, 0), (0, 0.14))
            ]
            pipe(s, "Brass", path, 0.00113, 8)
            bead(s, "Opal", radial(a, 0.080633, 0), 0.00296, 10, 5)
    if detail == "pearls":
        for j in range(10):
            a = tau * j / 10
            for b in (-1.16, -0.875, -0.345, 0.285, 0.86, 1.144):
                p = radial(a + 0.39 * b, 0.080421 * cos(b), 0.080421 * sin(b))
                bead(s, "Gilt", p, 0.00169 if abs(b) > 0.4 else 0.00371, 9, 5)
    cap = bail(s, 0.01311, 0.07882)
    proto = fir_prototype(s, "bauble-" + key + "-" + detail)
    proto["hook"] = cap
    return proto


def drops(key):
    # Tapered onion finial with narrow turned collars and a glass pendant.
    s = skin()
    profile = [
        (0, -0.188),
        (0.0062, -0.178),
        (0.0081, -0.1741),
        (0.0082, -0.169),
        (0.0065, -0.165),
        (0.0075, -0.161),
        (0.0151, -0.119),
        (0.0272, -0.091),
        (0.0296, -0.084),
        (0.0281, -0.081),
        (0.0138, -0.068),
        (0.0139, -0.056),
        (0.0253, -0.052),
        (0.0251, -0.048),
        (0.0217, -0.045),
        (0.0246, -0.034),
        (0.0348, -0.023),
        (0.0452, -0.014),
        (0.0538, -0.002),
        (0.0583, 0.012),
        (0.0586, 0.025),
        (0.0562, 0.033),
        (0.0507, 0.041),
        (0.038, 0.049),
        (0.0221, 0.054),
        (0.0156, 0.063),
        (0.0114, 0.077),
    ]
    turn(s, key, profile, 78 if MASTER else 38)
    for r, z in (profile[2], profile[8], profile[12], profile[15], profile[19], profile[20], profile[24]):
        ring(s, "Gilt", r, z, 0.00151, 32, 6)
    for j in range(10):
        tube(s, "Champagne", [radial(j * tau / 10, r + 0.0005, z) for r, z in profile[14:20]], 0.000941, 6)
    cap = bail(s, 0.0118, 0.074)
    proto = fir_prototype(s, "finial-" + key)
    proto["hook"] = cap
    return proto


def frost_star():
    s = skin()
    # Clear negative space between milled brass snow crystals.
    for i in range(6):
        u = Vector((sin(i * tau / 6), 0, cos(i * tau / 6)))
        left = Vector((-u.z, 0, u.x))
        rod(s, "Champagne", ZERO, u * 0.105, 0.00387, 8)
        for j in (0.046, 0.068, 0.083):
            for d in (-1, 1):
                root = u * j
                end = root + (0.118 - j) * 0.463 * (u + left * d)
                rod(s, "Gilt", root, end, 0.00266, 7)
                bead(s, "Opal", end, 0.00328, 9, 5)
        path = [u * 0.012, u * 0.026 + left * 0.013, u * 0.046, u * 0.026 - left * 0.013, u * 0.012]
        tube(s, "Opal", path, 0.0027, 7)
        bead(s, "Brass", u * 0.104, 0.00484)
    bead(s, "Frosted", ZERO, 0.0104, 18, 9)
    proto = fir_prototype(s, "crystal")
    proto["hook"] = 0.104
    return proto


# A wired velvet bow, pine cones and berry sprays.
def velvet_bow():
    s = skin()
    m = 14 if MASTER else 8

    def fabric(rows):
        loft(s, "Velvet", rows, closed=False)
        for k in (0, m):
            tube(s, "Braid", [row[k] for row in rows], 0.00131, 7)

    for d in (-1, 1):
        # A single strip doubles back on itself. The two outer rims follow
        # the actual roll of the cloth all the way through the knot.
        def loop(t, w):
            a = t * pi
            r = sin(a) ** 0.779
            x = d * (0.007 + r * (0.158 + 0.008 * d) + 0.012 * w * r)
            z = (0.053 + 0.011 * d) * r + w * (0.013 + 0.045 * r) + 0.005 * w * sin(5 * a)
            y = -sin(2 * a) * 0.046 + 0.006 * cos(w * 7.853 + t * 5) * (1.18 - r) - 0.013 * (1 - w * w) * r
            return (x, y, z)

        count = 54 if MASTER else 28
        fabric([[loop(j / count, 2 * k / m - 1) for k in range(m + 1)] for j in range(count + 1)])

        def tail(t, w):
            length = 0.217 + 0.023 * d
            u = length * t - 0.033 * (1 - abs(w)) * t**13
            phi = t * 2.941 + d * sin(t * 5.01) * 0.42
            x = d * (0.014 + u * 0.313 + 0.013 * sin(8.41 * t)) + w * (0.024 + 0.018 * t) * cos(phi)
            y = (
                0.007
                - 0.045 * sin(3.44 * t)
                + 0.024 * sin(8.72 * t + d)
                + w * (0.023 + 0.018 * t) * sin(phi)
                + 0.0043 * cos(w * 5.74)
            )
            return (x, y, -u)

        count = 48 if MASTER else 23
        fabric([[tail(j / count, 2 * k / m - 1) for k in range(m + 1)] for j in range(count + 1)])
    # The pinched and rolled centre and its linen tie.
    rows = []
    for j in range(13):
        q = (j - 6) / 6
        rows.append(
            [
                (q * 0.024, sin(a) * (0.043 - 0.006 * q * q), cos(a) * (0.035 + 0.005 * q * q))
                for a in circle(0, tau, 33)[:-1]
            ]
        )
    loft(s, "Plum", rows, caps=True)
    for k in (1, 11):
        tube(s, "Braid", rows[k] + [rows[k][0]], 0.00147, 7)
    return fir_prototype(s, "burgundy-bow")


def cone_spray():
    s = skin()
    turn(
        s,
        "Pine",
        [
            (0, -0.099),
            (0.014, -0.091),
            (0.025, -0.053),
            (0.028, 0.005),
            (0.019, 0.043),
            (0.0062, 0.061),
            (0.003, 0.082),
        ],
        16,
    )
    # Individual scales open toward the pendant end in an irregular spiral.
    for i in range(63):
        a = i * 2.399963
        t = (i + 1) / 64
        z = 0.045 - 0.135 * t
        r = 0.009 + 0.023 * sin(t * pi) ** 0.622
        rows = []
        for q in (0, 0.42, 0.76, 1):
            fr = sin(q * 1.919)
            row = []
            for j in range(5):
                w = (j - 2) * 0.5
                h = z - 0.028 * q + 0.0031 * w * w
                row.append(radial(a, r * (0.665 + q * 1.069) - 0.005 * w * w, h, w * (0.007 + 0.009 * fr)))
            rows.append(row)
        loft(s, "Cone" if i % 3 else "Pine", rows, closed=False)
        tube(s, "Grain", rows[-1], 0.00143, 5)
    for d in (-1, 1):
        for i in range(4):
            tip = Vector((d * (0.028 + 0.016 * i), -0.012 + 0.029 * sin(i * 4), 0.05 + 0.032 * cos(i * 4)))
            rod(s, "Bark", (0, 0, 0.07), tip, 0.0027, 6)
            bead(s, "Berry", tip, 0.011 + 0.002 * sin(i * 17), 15, 8)
            bead(s, "Pine", tip + Vector((0, -0.0102, 0)), 0.0024, 7, 4)
    prototype = fir_prototype(s, "cone-and-berries")
    prototype["hook"] = 0.077
    return prototype


# Place the hanging pieces at the tips of the actual twigs.
def fir_decor(root):
    reset_seed(366771)
    ornaments = node("hung-ornaments", root)
    bows = node("wired-bows", root)
    balls = [
        glass_ball("Garnet", "plain"),
        glass_ball("Lacquer", "filigree"),
        glass_ball("Noel", "pearls"),
        glass_ball("MatteGold", "pleat"),
        glass_ball("Opal", "plain"),
        glass_ball("Gilt", "plain"),
        glass_ball("Satin", "plain"),
        glass_ball("SpruceGlass", "pleat"),
    ]
    items = balls + [drops("Garnet"), drops("Gilt"), frost_star(), cone_spray()]
    knot = velvet_bow()
    hooks = skin()
    near = []
    tally = [0 for j in range(13)]
    tips = []
    for p, a, primary, tier, axis in tree_state["tips"]:
        r = Vector((p.x, p.y, 0)).length
        if p.z < 0.521 or p.z > 4.392:
            continue
        v = r / max(0.22, fir_radius(p.z))
        if v > 0.672:
            tips.append((v + jitter(-0.054, 0.051), p, axis))

    def priority_for_sort(t):
        return -t[0]

    tips.sort(key=priority_for_sort)
    # Bias larger decorations to the stronger lower limbs, leaving clear
    # gaps around the crown. Each support is independent and editable.
    for priority, p, axis in tips:
        outer = Vector((p.x, p.y, 0)).normalized()
        yaw = Vector((0, -1)).angle_signed(Vector((outer.x, outer.y)))
        z = p.z
        size = (1.121 - 0.103 * z) * jitter(0.774, 1.291)
        if priority < 0.852:
            size *= 0.669
        a = jitter()
        if a < 0.146 and 0.8 < z < 3.987 and priority > 0.914:
            item = 12
        elif a < 0.216:
            item = 11
        elif a < 0.331:
            item = 10
        elif a < 0.429 and z > 0.781:
            item = 8 + (tally[8] > tally[9])
        else:
            item = (0, 1, 3, 4, 5, 0, 5, 6, 0, 2, 1, 3, 4, 5, 7)[int(jitter(0, 15))]
        if item == 12:
            scale = (1.23 - z * 0.105) * jitter(0.845, 1.127)
            radius = 0.179 * scale
            center = p + outer * 0.019 - 0.038 * UP
        else:
            scale = size
            radius = (0.079 if item < 8 else 0.083 if item == 11 else 0.11) * size
            height = items[item]["hook"] * scale
            center = p - UP * (height + jitter(0.022, 0.073))
        if center.z - radius < 0.343 or (item in (8, 9) and center.z - 0.19 * scale < 0.356):
            continue
        keep = True
        for b, r, kind in near:
            if abs(center.z - b.z) > 0.657:
                continue
            gap = 0.448 if item == kind == 12 else 0.141 if item == kind else 0.073
            if (b - center).length < r + radius + gap:
                keep = False
                break
        if not keep:
            continue
        near.append((center, radius, item))
        tally[item] += 1
        orientation = Quaternion(UP, -yaw + jitter(-0.274, 0.264))
        if item == 12:
            twist = Quaternion((0, 1, 0), jitter(-0.287, 0.287))
            place(knot, bows, center, orientation @ twist, (scale, scale, scale))
            rod(hooks, "Cord", p, center, 0.00474, 7)
        else:
            place(items[item], ornaments, center, orientation, (scale, scale, scale))
            tip = center + UP * height
            tube(
                hooks,
                "Brass",
                [
                    p + 0.019 * axis,
                    p + UP * 0.003,
                    p - 0.009 * axis,
                    tip - UP * 0.001,
                    tip + outer * 0.002,
                    p,
                ],
                0.001039,
                6,
            )
    finish(hooks, "suspension", ornaments)
    ornaments["balls"] = sum(tally[:8])
    ornaments["drops"] = sum(tally[8:10])
    ornaments["snowflakes"] = tally[10]
    ornaments["coneSprays"] = tally[11]
    bows["bows"] = tally[12]
    tree_state["near"] = near
    print("TRIM", len(near), tally)
