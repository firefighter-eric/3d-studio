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
