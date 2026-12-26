"""A foreground plate for the fixed camera. Local axes only, no survey coordinates."""

finishes.update(
    {
        "coast-silt": ("795437", 0.019, 0.94),
        "coast-sand": ("936f4e", 0.01, 0.872),
        "coast-loam": ("6c5031", 0.012, 0.92),
        "coast-root": ("4a371e", 0.01, 0.88),
        "coast-grass": ("67602c", 0.0, 0.79),
        "coast-seed": ("c39149", 0.005, 0.79),
        "coast-straw": ("997533", 0.0, 0.81),
        "coast-leaf": ("85823d", 0.0, 0.73),
        "coast-shadow": ("3d391c", 0.01, 0.89),
        "coast-stone": ("96775b", 0.06, 0.804),
        "coast-shell": ("c5ab89", 0.018, 0.72),
        "coast-shale": ("523f2f", 0.035, 0.77),
        "coast-timber": ("81512f", 0.007, 0.793),
        "coast-bark": ("5d341b", 0.0, 0.88),
        "coast-crack": ("3d2416", 0.0, 0.92),
        "coast-grain": ("b58755", 0.005, 0.862),
        "coast-iron": ("382820", 0.61, 0.64),
        "coast-zinc": ("9d8875", 0.52, 0.54),
        "coast-strand": ("675039", 0.016, 0.82),
        "coast-fibre": ("58402b", 0.0, 0.99),
        "coast-twist": ("886a4a", 0.02, 0.8),
    }
)


def bank_rand(seed):
    n = 15361.2319 * sin(511.62 * seed + 8.256)
    return n - int(n) + (1 if n < 0 else 0)


def bank_level(x, y):
    # Crown above two scuffed wheel paths, then a bank descending toward the shore.
    path = y + 9.8 - 0.133 * x
    cover = min(1, max(0, (path - 0.66) * 0.62))
    crown = max(0, 1 - abs(path - 7.5) * 0.128)
    macro = 0.082 * crown + cover * (0.064 + 0.023 * sin(x * 1.74 - y) + 0.028 * cos(y * 1.23 + 0.6 * x))
    track = max(0, 1 - abs(abs(path) - 0.81) * 3.7)
    ripple = 0.011 * sin(x * 5.1 + y * 3.8) + 0.008 * cos(7.5 * y - x * 1.82) + 0.007 * sin(24 * x + 11 * y)
    return 0.183 + macro + ripple - 0.041 * track


def bank_terrain(parent):
    s = skin()
    nx, ny = 168, 288
    for j in range(ny + 1):
        for i in range(nx + 1):
            x = (i - nx / 2) / 12
            y = (j - ny / 2) / 12
            jitter = j * (nx + 1) + i
            if i != 0 and i != nx:
                x += (bank_rand(jitter * 3) - 0.5) * 0.052
            if j != 0 and j != ny:
                y += (bank_rand(jitter * 3 + 1) - 0.5) * 0.052
            z = bank_level(x, y)
            s["v"].append((x, y, z))
            if i and j:
                key = "coast-sand"
                a = len(s["v"]) - 1
                face(s, key, [a - nx - 2, a - nx - 1, a], True)
                face(s, key, [a - nx - 2, a, a - 1], True)
    boundary = list(range(nx)) + [k * (nx + 1) + nx for k in range(ny)]
    boundary += [ny * (nx + 1) + nx - i for i in range(nx)] + [j * (nx + 1) for j in range(ny, 0, -1)]
    for i, index in enumerate(boundary):
        nxt = boundary[(i + 1) % len(boundary)]
        p = s["v"][index]
        q = s["v"][nxt]
        first = len(s["v"])
        for xx, yy, zz in (p, q):
            s["v"].extend([(xx, yy, zz * 0.60), (xx, yy, 0.0)])
        face(s, "coast-silt", [index, first, first + 2, nxt])
        face(s, "coast-root", [first, first + 1, first + 3, first + 2])
    box(s, "coast-root", (0, 0, 0.009), (14, 24, 0.018))
    grade = finish(s, "bank-grade", parent, surveyed=False, roadWidth=2.94)
    # Store the shoulder's washed channels and compacted wheel tracks directly
    # on the vertices. A self-contained GLB needs no remote sand texture.
    shades = []
    for idx, point in enumerate(s["v"]):
        x, y, z = point
        u = y + 9.8 - 0.133 * x + 0.065 * sin(1.87 * x)
        grit = bank_rand(idx + 173)
        track = min(1, max(0, 1.19 - abs(abs(u) - 0.81 + 0.034 * (grit - 0.5)) * 5.78))
        bank = min(1, max(0, (u - 1.28 + 0.14 * sin(2.73 * x) + 0.31 * grit) * 1.62))
        gust = sin(0.8 * x + 0.26 * y + sin(y * 0.62)) + cos(1.43 * y - 0.55 * x + sin(1.16 * x))
        stain = (
            0.184 * sin(3.36 * x + 1.17 * y + 1.9 * gust)
            + 0.147 * cos(y * 5.832 + sin(x * 3.72))
            + grit * 0.32
        )
        root = 0.213 + 0.096 * gust + stain
        substrate = 0.192 * (1 - 0.21 * bank)
        v = substrate * max(0.12, 0.44 + 0.56 * grit + 0.43 * stain - 0.34 * track)
        moss = bank * min(1, max(0, root))
        shades.extend((v * (1 - 0.54 * moss), v * (0.521 - 0.07 * moss), v * (0.259 - 0.16 * moss), 1))
    colors = grade.data.color_attributes.new(name="Ground", type="BYTE_COLOR", domain="POINT")
    colors.data.foreach_set("color", shades)
    tree = material("coast-sand").node_tree
    tint = tree.nodes.new(type="ShaderNodeVertexColor")
    tint.layer_name = "Ground"
    shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    tree.links.new(tint.outputs["Color"], shader.inputs["Base Color"])

    return s["v"]


def bank_anchor(terrain, x, y):
    # Match the exact triangular face under the centre of a pebble.
    ix = int((x + 7) * 12)
    iy = int((y + 12) * 12)
    for j in (iy, iy + 1, iy - 1):
        for i in (ix, ix + 1, ix - 1):
            if i < 0 or i >= 168 or j < 0 or j >= 288:
                continue
            a = j * 169 + i
            for ib, ic in ((a + 1, a + 170), (a + 170, a + 169)):
                ax, ay, az = terrain[a]
                bx, by, bz = terrain[ib]
                cx, cy, cz = terrain[ic]
                det = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
                u = ((x - ax) * (cy - ay) - (cx - ax) * (y - ay)) / det
                v = ((bx - ax) * (y - ay) - (x - ax) * (by - ay)) / det
                if u >= 0 and v >= 0 and u + v <= 1:
                    return az + (bz - az) * u + (cz - az) * v
    return bank_level(x, y)


def bank_sedge(parent, seed):
    """Folded, hooked blades and seeded heads. Each linked patch shares one root."""
    s = skin()
    for i in range(157):
        m = seed * 7902 + i * 19
        a = bank_rand(m) * tau
        span = 0.344 * sqrt(bank_rand(m + 1))
        x = cos(a) * span
        y = sin(a) * span
        a += bank_rand(m + 6) * 2.3
        size = bank_rand(m + 2)
        h = (0.078 + 0.176 * size) * (1.063 - span * 1.38)
        long = i % 27 == 0
        if long:
            h *= 1.64
        w = (0.0012 if long else 0.0042) * (0.57 + 0.93 * bank_rand(m + 3))
        shade = bank_rand(m + 4)
        key = (
            "coast-straw"
            if shade > 0.73
            else "coast-grass"
            if shade > 0.41
            else "coast-shadow"
            if shade > 0.25
            else "coast-leaf"
        )
        lean = 0.192 if long else 0.24 + 0.73 * bank_rand(m + 7)
        start = len(s["v"])
        dx = cos(a)
        dy = sin(a)
        for k in range(4):
            t = k / 3
            bend = lean * h * t * t
            xx = x + dx * bend + 0.029 * t * t
            yy = y + dy * bend - 0.009 * t * t
            zz = -0.039 + h * (t - 0.28 * lean * t * t * t)
            w1 = w * (1 - 0.83 * t)
            s["v"].extend(
                [
                    (xx - dy * w1, yy + dx * w1, zz),
                    (xx + 0.35 * w1 * dx, yy + 0.35 * w1 * dy, zz + 0.001),
                    (xx + dy * w1, yy - dx * w1, zz),
                ]
            )
            if k:
                j = start + 3 * k
                face(s, key, [j - 3, j - 2, j + 1, j], True)
                face(s, key, [j - 2, j - 1, j + 2, j + 1], True)
        if long:
            tip = s["v"][-2]
            for side in (-1, 1):
                offset = h * (0.09 + 0.02 * side)
                rod(
                    s,
                    "coast-seed",
                    tip,
                    (tip[0] + 0.01 + side * 0.005, tip[1] + side * 0.007, tip[2] + offset),
                    0.00235,
                    5,
                )
    return finish(s, "bank-sedge-patch-" + str(seed), parent)


def bank_shingle(parent, seed, terrain):
    s = skin()
    for j in range(514):
        n = j * 90 + seed * 86171
        x = (bank_rand(n) - 0.5) * 13.74
        y = -11.87 + bank_rand(n + 1) * 3.78
        if j % 9 == 0:
            y = -8.1 + 18.95 * bank_rand(n + 5)
        base = bank_anchor(terrain, x, y)
        uneven = bank_rand(n + 6)
        r = 0.009 + 0.055 * uneven * uneven
        stretch = 0.36 + 0.52 * bank_rand(n + 2)
        colors = ("coast-stone", "coast-shell", "coast-loam", "coast-shale", "coast-silt")
        key = colors[int(bank_rand(n + 3) * len(colors)) % 5]
        spin = tau * bank_rand(n + 4)
        incline = 0.21 + 0.68 * bank_rand(n + 5)
        rings = []
        for rad, z in ((0.61, -0.39), (1, 0.11), (0.73, 0.57), (0.18, 0.93)):
            row = []
            for k in range(7):
                a = tau * k / 7 + 0.17 * z
                thick = r * rad * (0.75 + 0.4 * bank_rand(n + 11 + k))
                xx = cos(a) * thick
                yy = sin(a) * thick * stretch
                row.append(
                    (
                        x + cos(spin) * xx - sin(spin) * yy,
                        y + sin(spin) * xx + cos(spin) * yy,
                        z * r * incline + 0.13 * xx + base - 0.006,
                    )
                )
            rings.append(row)
        loft(s, key, rings, smooth=True, caps=True)
    return finish(s, "bank-shingle-" + str(seed), parent)


def bank_cover(parent, terrain):
    lawn = node("bank-dune-grass", parent)
    grit = node("bank-gravel", parent)
    for n in range(9):
        bank_shingle(grit, n, terrain)
    sedges = [bank_sedge(lawn, n) for n in range(10)]
    for i in range(738):
        j = (246 + i) * 13
        x = (bank_rand(j + 10) - 0.5) * 12.55
        y = -7.75 + bank_rand(j + 11) * 18.85 + 0.04 * x
        if i % 4 == 2:
            x = (bank_rand(j + 10) - 0.5) * 5.91
            y = -7.2 + bank_rand(j + 11) * 5
        size = 0.718 + 0.64 * bank_rand(j + 7)
        src = sedges[i % len(sedges)]
        o = src if i < len(sedges) else linked(src, lawn, "bank-dune-" + str(i))
        o.location = (x, y, bank_level(x, y) - 0.016)
        o.rotation_euler.z = tau * bank_rand(j + 1)
        o.scale = (size, size * (0.62 + 0.75 * bank_rand(j + 3)), size * (0.508 + 0.62 * bank_rand(j + 2)))


def bank_post(parent, j, point, high, eye):
    part = node("bank-timber-" + str(j), parent, point, 0.328, eyeHeight=eye, capHeight=high)
    s = skin()
    # Worn arrises, rough-sawn end, growth streaks and several radial checks.
    perimeter = []
    for k in range(4):
        a = k * pi * 0.5
        for u in range(19):
            d = 0.058 + bank_rand(j * 23 + k * 62 + u) * 0.003
            v = -0.053 + 0.106 * u / 18
            perimeter.append((cos(a) * d - sin(a) * v, sin(a) * d + cos(a) * v))
        perimeter.append((cos(a) * 0.057 - sin(a) * 0.057, sin(a) * 0.057 + cos(a) * 0.057))
    for k in range(14):
        t = k / 13
        for i, xy in enumerate(perimeter):
            x, y = xy
            edge = 1 - 0.072 * max(0, k - 12)
            dx = 0.0017 * sin(2.54 * i + t * 4.72)
            zz = -0.118 + (high + 0.118) * t
            zz += max(0, k - 12) * (0.004 * sin(i * 0.47 + j) + 0.01 * y)
            ix = len(s["v"])
            s["v"].append((edge * x + dx, edge * y + 0.0008 * sin(7 * x + 11 * t), zz))
            if k:
                nex = ix + 1 if i < 79 else ix - 79
                var = bank_rand(64 * j + i)
                shade = (
                    "coast-crack"
                    if k == 1
                    else "coast-grain"
                    if var < 0.102
                    else "coast-timber"
                    if var < 0.77
                    else "coast-bark"
                )
                face(s, shade, [ix - 80, nex - 80, nex, ix], True)
    face(s, "coast-bark", list(range(80))[::-1])
    face(s, "coast-grain", list(range(1040, 1120)))
    for a in (0, pi / 2, pi, 1.5 * pi):
        for k in range(4):
            v = 0.083 * bank_rand(k + 241 * j + 11 * a) - 0.042
            z = high - 0.308 - 0.43 * bank_rand(k + 4 * j + a)
            path = []
            for n in range(10):
                u = v + 0.003 * sin(n * 0.98 + k)
                path.append((0.061 * cos(a) - u * sin(a), 0.061 * sin(a) + u * cos(a), z + 0.031 * n))
            rod_size = [0.00044 + 0.00123 * sin(pi * n / 9) for n in range(10)]
            tube(s, "coast-crack", path, rod_size, 5)
    finish(s, "bank-grain-" + str(j), part)
    s = skin()
    box(s, "coast-iron", (-0.061, 0, eye), (0.007, 0.072, 0.112), bevel=0.003)
    for side in (-1, 1):
        rod(s, "coast-zinc", (-0.064, 0, eye + 0.043 * side), (-0.071, 0, eye + 0.043 * side), 0.009, 6)
    path = [(-0.096 + 0.035 * cos(a), 0, eye + 0.035 * sin(a)) for a in circle(0, tau, 48)]
    tube(s, "coast-iron", path, 0.0059, 12, False)
    rod(s, "coast-iron", (-0.02, 0, eye), (-0.069, 0, eye), 0.0086)
    finish(s, "bank-eye-" + str(j), part)
    s = skin()
    wrap = []
    for a in circle(-0.28, tau * 2 + 0.73, 120):
        d = 0.0715 / max(abs(cos(a)), abs(sin(a)))
        wrap.append((-d * cos(a), -d * sin(a), eye - 0.058 + 0.0029 * a))
    tube(s, "coast-fibre", wrap, 0.0096, 9)
    pipe(
        s,
        "coast-strand",
        [
            (-0.095, 0.043, eye - 0.002),
            (-0.103, 0, eye + 0.013),
            (-0.096, -0.029, eye - 0.035),
            (-0.077, -0.052, eye - 0.063),
            (-0.061, -0.042, eye - 0.132),
        ],
        0.0087,
    )
    finish(s, "bank-wrap-" + str(j), part)
    lean = (0.019, -0.058, 0.014, 0.018, -0.023, 0.019, -0.022)[j]
    part.rotation_euler.y = lean
    dy = eye - 0.012
    dx = -0.096 * cos(lean) + dy * sin(lean)
    return (
        point[0] + dx * cos(0.328),
        point[1] + dx * sin(0.328),
        point[2] + dy * cos(lean) + 0.096 * sin(lean),
    )


def bank_braid(parent, j, p, q):
    s = skin()
    sag = 0.103 + 0.048 * bank_rand(j + 320)
    for n, key in enumerate(("coast-strand", "coast-twist", "coast-fibre")):
        path = []
        for t in circle(0, 1, 252):
            a = tau * (n / 3 + 32 * t)
            dx = 0.0068 * cos(a)
            path.append(
                (
                    p[0] + (q[0] - p[0]) * t + 0.946 * dx,
                    p[1] + (q[1] - p[1]) * t + 0.322 * dx,
                    p[2] + (q[2] - p[2]) * t - 4 * t * (1 - t) * sag + 0.0068 * sin(a),
                )
            )
        tube(s, key, path, 0.00685, 8)
    finish(s, "bank-line-" + str(j), parent, strands=3, sag=sag)


def flight16_camera_bank(parent):
    terrain = bank_terrain(parent)
    rail = node("bank-fence", parent, posts=7, nominalPitch=3.26, cameraY=-16.0, cameraZ=0.59)
    p = origin
    for j in range(7):
        depth = 10 + 3.26 * (j - 1)
        x = 2.817 - 1.108 * (j - 1) + (0.41, 0.058, -0.014, 0.008, 0.119, 0.381, 0.444)[j]
        y = depth - 16
        high = (1.126, 0.945, 0.812, 0.751, 0.676, 0.619, 0.566)[j]
        q = bank_post(rail, j, (x, y, bank_level(x, y) - 0.018), high, high - (0.268 if j < 2 else 0.212))
        if j:
            bank_braid(rail, j, p, q)
        p = q
    s = skin()
    for x, y, h, w in (
        (3.447, -9.21, 0.835, 0.0062),
        (3.59, -9.22, 0.532, 0.0069),
        (-4.63, 0.98, 0.424, 0.012),
    ):
        z = bank_level(x, y) - 0.028
        rod(s, "coast-iron", (x, y, z), (x - 0.078, y, z + h), w, 10)
        rod(s, "coast-zinc", (x - 0.078, y, z + h), (x - 0.08, y, z + h + 0.022), w * 1.21, 8)
    finish(s, "bank-markers", parent)
    bank_cover(parent, terrain)
