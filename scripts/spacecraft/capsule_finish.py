"""Common hard surfaces and insulation details for the Dragon exterior studies."""

finishes.update(
    {
        "capsule-ceramic": ("eee9df", 0.118, 0.532),
        "capsule-silk": ("f6f3ed", 0.143, 0.458),
        "insulation-tape": ("e4ddce", 0.231, 0.427),
        "latch-alloy": ("aaa39c", 0.672, 0.315),
        "rust-seal": ("86482e", 0.284, 0.417),
        "charred-rim": ("523c35", 0.451, 0.487),
        "foil-gold": ("e8a238", 0.794, 0.273),
        "foil-silver": ("b8b7ae", 0.789, 0.348),
        "optical-port": ("0f253b", 0.538, 0.153),
    }
)


def radius_at(profile, z):
    if z <= profile[0][1]:
        return profile[0][0]
    for (r0, z0), (r1, z1) in zip(profile, profile[1:]):
        if z0 <= z <= z1 and z1 > z0:
            return r0 + (z - z0) * (r1 - r0) / (z1 - z0)
    return profile[-1][0]


def round_loop(w, h, r, n=10):
    points = []
    r = min(w / 2, h / 2, r)
    for j in range(4):
        for a in circle(j * pi / 2, (j + 1) * pi / 2, n):
            points.append(
                (
                    (w * 0.5 - r) * (1 if j in (0, 3) else -1) + r * cos(a),
                    (h * 0.5 - r) * (1 if j in (0, 1) else -1) + r * sin(a),
                )
            )
    return points


def wrap_patch(s, key, profile, a, z, w, h, b, depth, bulge=0, n=16):
    # A small patch on a tapered body needs several rows to avoid entering the skin.
    rows = []
    g = radius_at(profile, z)
    for t in circle(-1, 1, n * 2):
        dz = t * h * 0.5
        rise = max(0, abs(dz) - h / 2 + b)
        half = (w / 2 - b + sqrt(max(0, b * b - rise * rise))) / g
        row = []
        for u in circle(-1, 1, n):
            r = radius_at(profile, z + dz) + depth + bulge * (1 - u**4) * (1 - t**4)
            row.append(radial(a + half * u, r, z + dz))
        rows.append(row)
    loft(s, key, rows, closed=False)


def capsule_lid(s, profile, a, z, w, h, b, edge="latch-alloy", paint="capsule-silk", extra=0):
    for x, key, r in ((0, edge, 0.007), (0.012, "insulation-tape", 0.011), (0.022, paint, 0.016)):
        wrap_patch(
            s, key, profile, a, z, w - 2 * x, h - 2 * x, max(0.006, b - x), r + extra, 0.009 if x else 0
        )


def foil_sheet(s, key, width, height, b, at, steps, depth):
    # Triangulated specular creases in the mesh keep the blanket portable.
    # Edge folds ease into the clamps instead of leaving an unsupported edge.
    x0, y0, z0 = at
    for j in range(steps + 1):
        v = 2 * j / steps - 1
        y = height * 0.5 * v
        t = max(0, abs(y) - height / 2 + b)
        half = width * 0.5 - b + sqrt(max(0, b * b - t * t))
        row = []
        for i in range(steps + 1):
            u = 2 * i / steps - 1
            x = half * u
            fold = (
                sin(18 * x + 5 * y + 2 * sin(11 * y))
                + 0.7 * sin(37 * y - 7 * x + 1.13 * sin(13 * x))
                + 0.47 * sin(41 * x + 38 * y)
            )
            fold += 0.173 * sin(74 * x - 34 * y + 3.9 * cos(y * 54)) + 0.027 * sin(i * 103.14 + j * 74.63)
            ridge = abs(sin(17 * y - 2 * sin(9 * x))) ** 0.36 - 0.7
            if key == "foil-gold":
                # Near-flat fields break into sharp folds towards the stitched edges.
                p = sin(tau * (x / width + 0.5) * 4)
                q = sin(tau * (y / height + 0.5) * 4)
                fold = 0.63 * fold + 1.216 * ridge + 0.764 * abs(sin(23 * x + 23 * y + sin(11 * y))) ** 0.4
                fold *= min(1, abs(p * q) * 2.19)
            z = z0 + depth * (fold + 0.482 * ridge) * (1 - u**12) * (1 - v**12)
            row.append(len(s["v"]))
            s["v"].append((x + x0, y + y0, z))
        if j:
            for k in range(steps):
                p, q, r, m = last[k], last[k + 1], row[k + 1], row[k]
                if sin(k * 97.3 + j * 91.1) > 0:
                    face(s, key, [p, q, r])
                    face(s, key, [p, r, m])
                else:
                    face(s, key, [p, q, m])
                    face(s, key, [q, r, m])
        last = row


def capsule_stencil(ink, mid, az, z, word, height, width, spacing, color):
    glyphs.update(
        {
            "N": [
                [
                    (0, 0),
                    (0, 1),
                    (0.225, 1),
                    (0.818, 0.29),
                    (0.818, 1),
                    (1, 1),
                    (1, 0),
                    (0.798, 0),
                    (0.177, 0.733),
                    (0.177, 0),
                ]
            ],
            "D": [
                [
                    (0, 0),
                    (0, 1),
                    (0.714, 1),
                    (1, 0.765),
                    (1, 0.197),
                    (0.738, 0),
                    (0.17, 0),
                    (0.17, 0.182),
                    (0.648, 0.182),
                    (0.793, 0.263),
                    (0.793, 0.681),
                    (0.627, 0.807),
                    (0.193, 0.807),
                    (0.193, 0),
                ]
            ],
            "R": [
                [
                    (0, 0),
                    (0, 1),
                    (0.852, 1),
                    (1, 0.879),
                    (1, 0.565),
                    (0.785, 0.44),
                    (1, 0),
                    (0.769, 0),
                    (0.512, 0.477),
                    (0.512, 0.57),
                    (0.802, 0.662),
                    (0.802, 0.813),
                    (0.189, 0.813),
                    (0.189, 0),
                ]
            ],
            "G": [
                [
                    (1, 0.799),
                    (0.27, 0.799),
                    (0.17, 0.661),
                    (0.17, 0.271),
                    (0.244, 0.166),
                    (0.795, 0.166),
                    (0.795, 0.392),
                    (0.535, 0.392),
                    (0.535, 0.548),
                    (1, 0.548),
                    (1, 0),
                    (0.173, 0),
                    (0, 0.164),
                    (0, 0.852),
                    (0.15, 1),
                    (1, 1),
                ]
            ],
            "A-solid": [
                [(0, 0), (0.409, 1), (0.611, 1), (1, 0), (0.771, 0), (0.5, 0.754), (0.216, 0)],
                [(0.22, 0.248), (0.81, 0.248), (0.772, 0.409), (0.292, 0.409)],
            ],
        }
    )
    for i, ch in enumerate(word):
        off = (i - (len(word) - 1) * 0.5) * spacing
        if ch == "O":
            path = [
                radial(az + (off + 0.421 * width * cos(t)) / mid, mid, z + 0.415 * height * sin(t))
                for t in circle(0, tau, 32)
            ]
            tube(ink, color, path, 0.005, 6)
        else:
            for stroke in glyphs["A-solid" if ch == "A" else ch]:
                decal(
                    ink, color, az, mid, z, [(off + width * (x - 0.5), height * (y - 0.5)) for x, y in stroke]
                )
