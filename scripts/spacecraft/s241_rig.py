"""The September 2022 removable load ring with loose, paired fabric slings."""

finishes.update(
    {
        "head-blue": ("393b43", 0.648, 0.408),
        "head-cover": ("4f515a", 0.614, 0.417),
        "sling-olive": ("574f40", 0.045, 0.911),
        "sling-wrap": ("443f37", 0.048, 0.82),
        "sling-edging": ("7b6c57", 0.032, 0.779),
        "sling-aubergine": ("584961", 0.119, 0.668),
        "skirt-rail": ("cac9c5", 0.19, 0.449),
    }
)


def skirt_cap(parent, z):
    rig = node("s241-head", parent, at=(0, 0, z))
    s = skin()
    for key, p in (
        (
            "head-blue",
            [
                (4.79, 6.216),
                (4.85, 6.14),
                (4.927, 6.141),
                (4.927, 6.598),
                (4.857, 6.664),
                (4.79, 6.665),
                (4.79, 6.216),
            ],
        ),
        (
            "head-cover",
            [
                (4.798, 6.622),
                (5.686, 6.628),
                (5.768, 6.658),
                (5.766, 6.712),
                (5.694, 6.728),
                (4.798, 6.707),
                (4.798, 6.622),
            ],
        ),
        (
            "head-blue",
            [
                (4.41, 7.317),
                (4.644, 7.317),
                (4.72, 7.379),
                (4.716, 8.296),
                (4.622, 8.354),
                (3.866, 8.348),
                (3.866, 7.576),
                (4.41, 7.317),
            ],
        ),
        (
            "head-cover",
            [
                (3.804, 8.29),
                (4.963, 8.289),
                (5.012, 8.32),
                (5.012, 8.429),
                (4.962, 8.481),
                (3.806, 8.481),
                (3.789, 8.422),
                (3.804, 8.29),
            ],
        ),
    ):
        turn(s, key, p, 224, smooth=False)
    for r, h, key in (
        (4.923, 6.174, "skirt-latch"),
        (4.93, 6.202, "head-cover"),
        (4.75, 7.364, "head-cover"),
        (5.016, 8.346, "skirt-latch"),
        (5.012, 8.414, "skirt-tube"),
        (3.824, 8.459, "head-blue"),
    ):
        ring(s, key, r, h, 0.024, 224, 6)
    finish(s, "s241-load-ring", rig)
    s = skin()
    d = pi / 20
    for h in (7.238, 7.769):
        points = [radial(-d + 0.009, 5.763, 6.708), radial(-d + 0.009, 5.763, h - 0.099)]
        points.extend(
            radial(-d + 0.026 - 0.017 * cos(t), 5.763, h - 0.099 + 0.099 * sin(t))
            for t in circle(0.012, pi / 2, 6)
        )
        points.extend(radial(a, 5.763, h) for a in circle(-d + 0.029, d - 0.029, 10))
        points.extend(
            radial(d - 0.026 + 0.017 * cos(t), 5.763, h - 0.099 + 0.099 * sin(t))
            for t in circle(pi / 2, 0.012, 6)
        )
        points.append(radial(d - 0.009, 5.763, 6.712))
        if h < 7.7:
            points = points[1:]
            points = points[:-1]
        tube(s, "skirt-rail", points, 0.023, 10)
    for k in (-1, 1):
        a = k * (d - 0.009)
        plate(s, "head-cover", a, 5.373, 6.597, 0.096, 0.135, 1.083, 0.012)
        plate(s, "skirt-tube", a, 5.802, 6.681, 0.087, 0.196, 0.078, 0.011)
        bolt(s, "skirt-latch", a, 5.825, 6.655, 0.019, 0.037, n=7)
        for x in (0.289, 0.519):
            brace(
                s, "head-blue", (k * x, -4.857, 6.341), (k * 0.896 * x, -4.611, 8.367), 0.074, 0.113, b=0.009
            )
        brace(s, "head-cover", (k * 0.452, -4.853, 6.694), (k * 0.749, -4.691, 8.265), 0.046, 0.069, b=0.007)
        for h in (6.768, 8.195):
            bolt(s, "titanium", 0, 4.84 - 0.155 * (h - 6.768), h, 0.026, 0.059, k * 0.521, 8)
        plate(s, "skirt-rail", 0, 4.722, 7.703, 0.115, 0.204, 0.022, 0.004, k * 0.289)
        plate(s, "b21-hose", 0, 4.735, 7.733, 0.111, 0.049, 0.008, 0.001, k * 0.289)
    for j in range(15):
        plate(s, "head-cover", 0, 5.314, 6.728, 0.059, 0.052, 0.846, 0.004, (j - 7) * 0.105)
    for r in (3.982, 4.847):
        for j in range(6):
            drum(s, "skirt-latch", 0.027, 8.467, 8.484, 7, radial((j - 2.5) * 0.044, r, 0))
    b21_series(s, rig, "s241-rail", 20, pi / 20)
    return rig


def skirt_sling(s, side):
    # One continuous U with an uneven outer sleeve and a short doubled seam.
    x = side * 0.216
    r = 5.21
    u = 0.123
    base = 1.038 + side * 0.094
    top = 6.427
    line = []
    for d in (-1, 1):
        for j in range(96):
            t = j / 96 if d < 0 else 1 - j / 96
            h = top - (top - base) * t
            y = 0.048 * sin(t * pi) * (1 + side * 0.28) + 0.009 * sin(t * 14 + d + side)
            drift = t * side * 0.023 + 0.014 * sin(t * 7 + side) * sin(pi * t)
            line.append(Vector((x + d * u + drift, -r - y, h)))
        if d < 0:
            for t in circle(-pi, 0, 20)[:-1]:
                line.append(Vector((x + 0.023 * side + u * cos(t), -r, base + u * sin(t))))
    line.append(Vector((x + u, -r, top)))
    rows = []
    for j, c in enumerate(line):
        a = line[min(len(line) - 1, j + 1)] - line[max(0, j - 1)]
        b = a.cross(Vector((0, -1, 0))).normalized()
        v = a.cross(b).normalized()
        row = []
        for t in circle(0, tau, 14)[:-1]:
            # Uneven folds twist around each length of webbing.
            w = (
                0.076
                + 0.003 * sin(2.133 * j + side)
                + 0.005 * sin(4 * t + j * 0.707)
                + 0.004 * sin(3 * t - j * 0.264)
            )
            row.append(
                tuple(c + w * (b * cos(t) + v * sin(t)) + 0.009 * sin(t * 3 + j * 0.58) * a.normalized())
            )
        rows.append(row)
    loft(s, "sling-olive", rows, caps=True)
    tube(s, "sling-wrap", [row[8] for row in rows], 0.004, 5)
    # The purple and khaki ties appear at different heights on the two legs.
    for j in (28, 38, 173, 181):
        pt = line[j]
        radius = 0.083
        drum(
            s,
            "sling-aubergine" if j == 28 else "sling-wrap",
            radius,
            pt.z - 0.027,
            pt.z + 0.027,
            22,
            (pt.x, pt.y, 0),
            0.003,
        )
        ring(s, "sling-edging", radius, pt.z + 0.017, 0.007, 24, 6, (pt.x, pt.y, 0))


def skirt_suspension(rig):
    s = skin()
    h = 6.42
    brace(s, "head-cover", (0, -4.898, 6.269), (0, -5.198, 6.469), 0.256, 0.221, b=0.016)
    axle(s, 0, 5.205, h, 0.712, 0.126, "skirt-latch")
    for d in (-1, 1):
        x = d * 0.213
        for offset in (-0.088, 0.088):
            rod(s, "head-cover", (x + offset - 0.035, -5.206, h), (x + offset + 0.035, -5.206, h), 0.225, 36)
        plate(s, "head-blue", 0, 5.049, h + 0.037, 0.124, 0.387, 0.287, 0.011, x)
        drum(s, "sling-wrap", 0.177, h - 0.177, h + 0.044, 28, (x, -5.202, 0), 0.017)
        skirt_sling(s, d)
    pairs = b21_series(s, rig, "s241-bridle", 20)
    # Keep the pin level while varying the slack around the ring.
    for j, part in enumerate(pairs.children):
        stretch = 0.024 * sin(4.36 * j) + 0.011 * cos(1.569 * j)
        part.scale.z = 1 + stretch
        part.location.z = -h * stretch


def skirt_adapter(stand):
    # The narrow charcoal band above the test stand is distinct from the
    # bottom course of the skirt. Its foot fits inside the studs on the deck.
    s = skin()
    turn(
        s,
        "head-blue",
        [
            (4.237, 0),
            (4.511, 0),
            (4.532, 0.073),
            (4.546, 0.508),
            (4.526, 0.574),
            (4.262, 0.579),
            (4.229, 0.524),
            (4.237, 0),
        ],
        224,
    )
    for h, r in ((0.022, 4.548), (0.492, 4.664), (0.548, 4.635)):
        turn(
            s,
            "head-cover",
            [(4.506, h - 0.014), (r - 0.018, h - 0.014), (r, h - 0.006), (r, h + 0.012), (4.514, h + 0.014)],
            224,
            smooth=False,
        )
    finish(s, "s241-adapter", stand, (0, 0, B21_FOOT))
    s = skin()
    for d in (-1, 1):
        brace(s, "head-cover", (0, -4.535, 0.068), (d * 0.302, -4.542, 0.498), 0.023, 0.037, b=0.004)
        for z in (0.032, 0.482):
            bolt(s, "skirt-tube", 0, 4.534, z, 0.023, 0.044, d * 0.523, 8)
        for k in range(3):
            drum(s, "titanium", 0.021, 0.466, 0.592, 7, radial(d * (0.051 + 0.043 * k), 4.607, 0))
    strip = b21_series(s, stand, "s241-seat", 20)
    strip.location.z = B21_FOOT
