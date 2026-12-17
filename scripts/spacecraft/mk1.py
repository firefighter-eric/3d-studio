"""Starship Mk1 presentation article. Bare steel, broad rear flaps, narrow mechanical hinges."""


def mk_radius(z):
    t = max(0, min(1, (z - 36.126) / 13.874))
    return 4.5 * (1 - t * t) ** 0.811


def mk_nose(s):
    stations = (36.126, 38.319, 40.766, 42.579, 44.48, 46.307, 48.077, 49.212, 49.709, 50)
    for k, (lo, hi) in enumerate(zip(stations, stations[1:])):
        for j in range(12):
            a = tau * j / 12
            profile = [(mk_radius(z), z) for z in circle(lo, hi, 7)]
            turn(
                s,
                ("mill-steel", "sheen-steel", "steel")[(k + j // 3) % 3],
                profile,
                14,
                arc=(a, a + tau / 12),
            )
            if k < 8:
                tube(s, "weld", [radial(a, r, z) for r, z in profile], 0.012, 6)
        ring(s, "weld-gold" if k % 2 else "weld", mk_radius(lo), lo, 0.022, 168, 7)
    drum(s, "titanium", 0.224, 49.785, 49.998, 48, bevel=0.033)
    for a in (1.295, 4.874):
        for z in (40.806, 46.434):
            bolt(s, "engine-alloy", a, mk_radius(z) - 0.119, z, 0.098, 0.282, n=36)


def mk_blade(s, d, fore):
    # Root stations and the projected outline of the leading and trailing edges.
    if fore:
        bands = ((4.728, 38.216, 7.58, 37.241), (4.269, 42.496, 6.363, 42.406), (2.79, 46.632, 2.917, 46.72))
    else:
        bands = ((5.061, 0.396, 9.218, 0.504), (5.084, 5.903, 9.154, 5.908), (5.121, 13.926, 5.216, 13.942))
    for i, (lower, upper) in enumerate(zip(bands, bands[1:])):
        count = (4 if fore else 6) if i == 0 else (4 if fore else 8)

        def section(t, scale):
            root, rz, edge, ez = [x + (y - x) * t for x, y in zip(lower, upper)]
            h = 0.174 if fore else 0.245
            coords = [
                (0.0, -0.69),
                (0.008, -0.91),
                (0.026, -1),
                (0.607, -0.939),
                (0.888, -0.72),
                (0.984, -0.553),
                (0.998, -0.362),
                (1, 0.342),
                (0.982, 0.568),
                (0.888, 0.72),
                (0.608, 0.939),
                (0.026, 1),
                (0.008, 0.91),
                (0.0, 0.69),
            ]
            return [
                (d * (root + (edge - root) * u), v * h * scale, rz + (ez - rz) * u) for u, v in coords[::d]
            ]

        for j in range(count):
            t0, t1 = j / count, (j + 1) / count
            loft(
                s,
                "brushed-steel" if j % 4 else "mill-steel",
                [section(t0, 0.974), section(t0 + 0.005, 1), section(t1 - 0.005, 1), section(t1, 0.974)],
                smooth=False,
            )
            loft(s, "weld", [section(t0, 0.996), section(t0 + 0.002, 1.008)], smooth=False)
        if i == 0:
            loft(s, "titanium", [section(0, 0.982), section(0.002, 0.983)], caps=True)
        if i:
            loft(s, "titanium", [section(0.996, 0.979), section(1, 0.973)], caps=True)
        for k in range(count * 3):
            sec = section((k + 0.4) / (count * 3), 1)
            for x, y, z in (sec[3], sec[10]):
                rod(s, "titanium", (x, 0, z), (x, y * 1.019, z), 0.014 if fore else 0.019, 7)


def mk_flap(parent, d, fore):
    s = skin()
    a = d * pi / 2
    side = "left" if d < 0 else "right"
    if fore:
        points = [(38.176, 4.662), (42.483, 4.241), (46.543, 2.747)]
    else:
        points = [(0.36, 4.952), (7.78, 4.952), (13.941, 4.951)]
        joint_cover(s, a, 0.132, 15.19, 1.286, 0.469)
        # Tapered pennant above the large aft hinge.
        rows = []
        for z, w in ((13.715, 0.834), (14.31, 0.711), (17.519, 0.288), (20.02, 0.054)):
            rows.append(
                [
                    radial(a, 4.338 + w * u, z, t * max(w, 0.491))
                    for u, t in ((0, -0.387), (1, -0.182), (1, 0.182), (0, 0.387))
                ]
            )
        loft(s, "mill-steel", rows, caps=True)
    for (z0, r0), (z1, r1) in zip(points, points[1:]):
        p = Vector(radial(a, r0, z0))
        q = Vector(radial(a, r1, z1))
        rod(s, "engine-alloy", p, q, 0.117 if fore else 0.149, 32)
        for j in range(9 if fore else 13):
            n = 9 if fore else 13
            rod(
                s,
                "steel",
                p.lerp(q, j / n + 0.007),
                p.lerp(q, (j + 1) / n - 0.007),
                0.128 if fore else 0.168,
                24,
            )
    for j, (z, r) in enumerate(points):
        x = mk_radius(z) if fore else 4.5
        brace(s, "titanium", radial(a, x - 0.167, z), radial(a, r + 0.18, z), 0.416, 0.185, a)
        axle(s, a, r, z, 0.535, 0.148 if fore else 0.191)
        for t in (-0.225, 0.225):
            brace(
                s,
                "mill-steel",
                radial(a, x - 0.273, z - 0.418 if j else z + 0.418, t),
                radial(a, r, z, t),
                0.069,
                0.136,
                a,
            )
    mk_blade(s, d, fore)
    finish(s, ("canard-" if fore else "aft-") + side, parent, articulation="flap")


def mark_one(parent):
    s = skin()
    shell_sections(s, 0.009, 23.992, 18, 1, 4.5, 0.0045)
    shell_sections(s, 23.992, 36.126, 7, 9, 4.5, 0.011, True)
    for z in (24.01, 24.267, 26.041):
        ring(s, "weld", 4.504, z, 0.025, 160)
    mk_nose(s)
    finish(s, "mk1-steel", parent)
    s = skin()
    for i in range(6):
        joint_cover(s, tau * i / 6 - 0.272, 0.067, 4.399, 1.056, 0.598)
    for d in (-1, 1):
        joint_cover(s, d * pi / 2, 13.488, 38.701, 0.593, 0.221)
        for z in circle(15.27, 37.81, 24):
            plate(s, "weld", d * pi / 2, 4.585, z, 0.608, 0.042, 0.295, 0.009)
        pipe(s, "engine-alloy", [radial(d * pi / 2, 4.59, z, -0.379) for z in (13.527, 38.371)], 0.043, 14)
        for z in circle(15, 37.81, 14):
            plate(s, "mill-steel", d * pi / 2, 4.539, z, 0.842, 0.064, 0.235, 0.012)
    for a in (2.44, 3.791):
        joint_cover(s, a, 0.22, 29.953, 0.725, 0.285)
        for z in (9.54, 14.35, 16.904):
            plate(s, "steel", a, 4.763, z, 0.354, 0.423, 0.169, 0.022)
    finish(s, "external-fairings", parent)
    s = skin()
    twin_port(s, 0.279, 32.321, scale=1.023)
    finish(s, "two-port-cover", parent)
    for d in (-1, 1):
        mk_flap(parent, d, True)
        mk_flap(parent, d, False)
    test_bay(parent, [(tau * i / 3, 0.942) for i in range(3)])
