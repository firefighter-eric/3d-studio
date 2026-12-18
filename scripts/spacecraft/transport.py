"""SpaceX ITS, September 2016. Exterior reconstruction from IAC figures 9-13."""

finishes.update(
    {
        "composite": ("efefed", 0.161, 0.313),
        "white-gel": ("dedfdd", 0.169, 0.408),
        "white-edge": ("c8cccd", 0.28, 0.295),
        "pica": ("222328", 0.148, 0.536),
        "pica-lip": ("393b3d", 0.216, 0.491),
        "ship-glass": ("334451", 0.562, 0.113),
        "sky-glass": ("5a707c", 0.642, 0.142),
        "pane": ("2a3441", 0.505, 0.137),
        "tile-gasket": ("17191b", 0.143, 0.442),
    }
)


def transport_engines(parent, label, layout, r, h):
    # Reuse the editable Raptor body for views mostly occluded above the bell.
    vacuum = label == "rvac-ship"
    master = raptor(parent, vacuum)
    side = r / (1.18 if vacuum else 0.548)
    master.scale = (side, side, h / 2.9)
    out = []
    for count, radius, phase, z in layout:
        for i in range(count):
            a = tau * (i + phase) / count
            out.append((radial(a, radius, z), a))
    motors(parent, label, out, master)


def return_fin(parent, r, z, az):
    s = skin()
    # Draw in the tangent plane, clipping the two families of crossing
    # spars at the outline. The rim is a continuous bevelled strip.
    contour = [
        (-0.81, -6.388),
        (0.81, -6.388),
        (1.448, -6.23),
        (1.783, -5.818),
        (1.904, -5.381),
        (2.051, -2.39),
        (0.524, 0.078),
        (0.33, 0.221),
        (-0.33, 0.221),
        (-0.524, 0.078),
        (-2.051, -2.39),
        (-1.904, -5.381),
        (-1.783, -5.818),
        (-1.448, -6.23),
    ]
    rows = []
    for ratio, y in (
        (0.942, 0.231),
        (0.948, 0.262),
        (0.992, 0.262),
        (1, 0.227),
        (1, -0.228),
        (0.992, -0.266),
        (0.948, -0.266),
        (0.942, -0.231),
        (0.942, 0.231),
    ):
        rows.append([(x * ratio, y, (h + 3) * ratio - 3) for x, h in contour])
    loft(s, "carbon-satin", rows, smooth=False)
    for side in (-1, 1):
        for i in range(-5, 6):
            c = i * 0.885 - 3
            clipped = []
            for j, (x0, y0) in enumerate(contour):
                x1, y1 = contour[(j + 1) % len(contour)]
                d0 = y0 - (c + side * x0)
                d1 = y1 - (c + side * x1)
                if (d0 < 0) != (d1 < 0):
                    t = d0 / (d0 - d1)
                    clipped.append((x0 + (x1 - x0) * t, 0, y0 + (y1 - y0) * t))
            if len(clipped) == 2:
                brace(s, "engine-alloy", clipped[0], clipped[1], 0.423, 0.073, pi / 2, b=0.012)
    for d in (-1, 1):
        box(s, "titanium", (d * 0.34, 0.062, -0.086), (0.257, 0.391, 0.613), bevel=0.041)
        for z0 in (-0.222, 0.046):
            bolt(s, "rim", 0, 0.141, z0, 0.049, 0.028, 0.34 * d)
    axle(s, 0, 0, 0.176, 1.154, 0.213, "engine-alloy")
    s["v"] = [(x, y, h - 0.176) for x, y, h in s["v"]]
    fin = finish(s, "return-fin-1", parent, radial(az, r, z + 0.176), az, articulation="diamond-grid")
    return fin


def base_fairing(parent):
    # Three tapered covers around the engine ring. Each splits into
    # two teardrop lobes with a recessed metallic strip at the tip.
    s = skin()
    for d in (-1, 1):
        rows = []
        for z, q in (
            (0.064, 0.956),
            (0.115, 0.985),
            (0.181, 1),
            (0.342, 1),
            (1.265, 0.986),
            (2.931, 0.86),
            (4.328, 0.715),
            (5.405, 0.545),
            (6.677, 0.36),
            (8.291, 0.115),
            (9.736, 0.026),
            (10.813, 0),
        ):
            # Sample the *inner* edge on a cylinder. A straight chord would
            # mask part of the outer engine mouths when viewed from below.
            pts = []
            width = 3.7 * (0.19 + 0.81 * q)
            for u, v in (
                (0.003, 0.039),
                (0.021, 0.104),
                (0.03, 0.94),
                (0.044, 0.978),
                (0.07, 1),
                (0.207, 0.976),
                (0.25, 0.931),
                (0.584, 0.455),
                (0.774, 0.222),
                (0.938, 0.078),
                (1, 0.024),
            ):
                x = u * width
                base = sqrt(6**2 - x * x)
                pts.append((d * x, -(base - 0.045 + 1.905 * q * v), z))
            for x in circle(width, 0.003 * width, 21):
                pts.append((d * x, -sqrt(5.888**2 - x * x), z))
            rows.append(pts[::-1] if d < 0 else pts)
        loft(s, "composite", rows, caps=True)
        for t in (0.38, 1.262, 2.045):
            bolt(s, "titanium", 0, 7.832 - 0.163 * t, t, 0.046, 0.059, d * 0.198)
    brace(s, "titanium", (0, -7.285, 0.262), (0, -5.875, 6.154), 0.233, 0.163)
    box(s, "engine-alloy", (0, -6.984, 0.304), (0.43, 1.705, 0.227), bevel=0.028)
    box(s, "brushed-aluminium", (0, -7.067, 0.096), (0.338, 1.484, 0.105), bevel=0.021)
    for y in (-7.684, -6.481):
        drum(s, "titanium", 0.106, 0.035, 0.061, 12, (0, y, 0))
    cover = finish(s, "base-fairing-1", parent, az=pi)
    for k in (1, 2):
        linked(cover, parent, "base-fairing-" + str(k + 1)).rotation_euler.z = pi + k * tau / 3


def mars_booster(parent):
    booster = node("booster", parent)
    s = skin()
    turn(
        s,
        "composite",
        [(5.967, 0.348), (5.996, 0.384), (6, 0.572), (6, 77.432), (5.98, 77.49), (5.956, 77.5)],
        192,
    )
    turn(s, "white-edge", [(5.96, 77.5), (5.841, 77.5), (5.814, 77.471), (5.809, 77.382)], 192)
    turn(s, "engine-alloy", [(5.809, 77.397), (5.809, 71.502)], 192)
    turn(
        s,
        "titanium",
        [
            (5.814, 71.508),
            (5.265, 71.516),
            (4.924, 71.583),
            (3.969, 71.812),
            (2.837, 72.036),
            (1.389, 72.203),
            (0, 72.258),
        ],
        148,
    )
    ring(s, "steel", 5.769, 72.107, 0.086, 152)
    for i in range(48):
        a = i * tau / 48
        plate(s, "titanium", a, 5.777, 74.581, 0.081, 5.633, 0.096, 0.009)
        if i % 4 == 0:
            plate(s, "white-edge", a, 5.954, 77.038, 0.422, 0.709, 0.175, 0.057)
            for y in (76.852, 77.213):
                bolt(s, "engine-alloy", a, 6.037, y, 0.047, 0.018)
    for z in (0.564, 4.37, 14.708, 34.531, 53.672, 63.776, 72.134, 76.99):
        band(s, "white-edge", 6.005, z, 0.018, 192)
    for side in (-1, 1):
        a = side * pi / 2
        plate(s, "white-edge", a, 6.023, 35.164, 0.514, 65.175, 0.225, 0.092)
        plate(s, "composite", a, 6.119, 35.265, 0.312, 64.763, 0.13, 0.055)
        for i in range(13):
            plate(s, "seam", a, 6.095, 3.672 + i * 5.235, 0.571, 0.055, 0.218, 0.019)
        for j, h in enumerate((9.148, 16.847, 37.977, 59.391, 73.983)):
            for b in (a - 0.118, a + 0.118):
                plate(s, "white-edge", b, 6.023, h, 0.883, 0.914, 0.112, 0.053)
                plate(s, "composite", b, 6.078, h, 0.828, 0.84, 0.048, 0.023)
                for dx in (-0.319, 0.319):
                    for dz in (-0.273, 0.273):
                        bolt(s, "titanium", b, 6.101, h + dz, 0.028, 0.011, dx)
                if j in (1, 3):
                    bolt(s, "engine-alloy", b, 6.114, h, 0.197, 0.064, 0, 32)
                    bolt(s, "shadow", b, 6.173, h, 0.152, 0.019, 0, 32)
    # Leave the visible nozzles clear while supporting each upper assembly.
    turn(s, "engine-alloy", [(5.796, 4.34), (5.81, 0.49), (5.856, 0.182), (5.998, 0.182), (6, 0.366)], 192)
    drum(s, "carbon", 5.866, 4.264, 4.492, 160)
    for k in range(84):
        a = tau * k / 84
        plate(s, "titanium", a, 5.772, 2.401, 0.061, 3.651, 0.087, 0.009)
        drum(s, "steel", 0.04, 0.142, 0.193, 8, radial(a, 5.948, 0))
    for r in (2.624, 4.212, 5.728):
        ring(s, "engine-alloy", r, 4.087, 0.113, 128)
    finish(s, "carbon-composite-booster", booster)
    s = skin()
    for a in (0, pi):
        for i, ch in enumerate("SPACEX"):
            for j, path in enumerate(glyphs[ch]):
                color = "composite" if ch == "P" and j else "seam" if ch == "X" and j == 2 else "navy"
                decal(
                    s,
                    color,
                    a,
                    6.012 + 0.004 * j,
                    53.846 - 5.627 * i,
                    [((x - 0.5) * 3.179, (y - 0.5) * 1.847) for x, y in path],
                )
        flag(s, a, 6.017, 17.082, 3.804)
    for i in range(4):
        a = i * pi / 2
        plate(s, "white-edge", a, 6.018, 67.051, 1.01, 1.551, 0.42, 0.082)
        plate(s, "composite", a, 6.269, 66.813, 0.69, 1.784, 0.261, 0.064)
        for d in (-1, 1):
            brace(
                s,
                "titanium",
                radial(a, 6, 64.517, d * 0.152),
                radial(a, 6.403, 66.715, d * 0.347),
                0.121,
                0.139,
                a,
            )
            brace(
                s,
                "steel",
                radial(a, 6.274, 66.705, d * 0.258),
                radial(a, 5.966, 67.373, d * 0.216),
                0.126,
                0.173,
                a,
            )
    finish(s, "transport-markings", booster)
    grid = return_fin(booster, 6.403, 66.539, 0)
    for k in (1, 2, 3):
        part = linked(grid, booster, "return-fin-" + str(k + 1))
        part.rotation_euler.z = k * pi / 2
        part.location = radial(k * pi / 2, 6.403, grid.location.z)
    base_fairing(booster)
    transport_engines(
        booster,
        "raptor-booster",
        [(21, 5.112, 0.5, 0.014), (14, 3.537, 0, 0.014), (6, 1.523, 0, 0.014), (1, 0, 0, 0.014)],
        0.686,
        4.437,
    )


def transport_radius(z):
    # The rounded crown leans towards the heat shield. At the tail the
    # white flare transitions into two hard chines on the flattened flanks.
    t = max(0, min(1, (z - 26.1) / 23.4))
    return 6 * sqrt(max(0, 1 - t * t))


def transport_point(a, z, clearance=0):
    r = transport_radius(z) + clearance
    u = max(0, min(1, (z - 5) / 6.05))
    v = max(0, min(1, (z - 11.05) / 23.286))
    w = max(0, min(1, (z - 27.938) / 21.562))
    flare = (1 - (1 - u) ** 1.31) * (1 - v**1.15)
    f = sin(a)
    x = r * f + 2.5 * flare * f**9
    y = -r * cos(a) + flare * (1.732 * f**8 - 0.501 * f**4) + 2.94 * w**2.1
    return x, y, z


def transport_shell(ship):
    s = skin()
    angles = [i * pi / 96 for i in range(-96, 96)]
    heights = (
        circle(5, 11.05, 26)[:-1]
        + circle(11.05, 26.1, 34)[:-1]
        + [49.5 - 23.4 * t * t for t in circle(1, 0, 96)]
    )
    prev = []
    for z in heights:
        start = len(s["v"])
        if z == 49.5:
            row = [start] * 192
            s["v"].append(transport_point(0, z))
        else:
            row = list(range(start, start + 192))
            s["v"].extend(transport_point(a, z) for a in angles)
        if prev:
            for i, a in enumerate(angles):
                j = (i + 1) % 192
                key = "composite" if abs(a + pi / 192) < 56 * pi / 96 else "pica"
                face(
                    s,
                    key,
                    [prev[i], prev[j], start] if z == 49.5 else [prev[i], prev[j], row[j], row[i]],
                    True,
                )
        prev = row
    for d in (-1, 1):
        path = [transport_point(d * 56 * pi / 96, z, 0.007) for z in heights]
        tube(s, "pica-lip", path, 0.021, 8)
    # Dark recesses below the chines are visible in the separation sequence.
    for i in (-1, 1):
        rows = []
        for t in circle(0, 1, 32):
            z = 5.012 + 5.673 * t
            a = i * (pi / 2 + 0.268 * t)
            half = 0.547 * sqrt(1 - t**1.479)
            rows.append(
                [transport_point(p, z, 0.022) for p in circle(a - half, a + half, 42)]
                if t < 1
                else [transport_point(a, z, 0.022)]
            )
        loft(s, "pica", rows, closed=False)
    for i in range(2):
        a = i * pi
        turn(
            s,
            "pica" if i else "white-gel",
            [(5.665, 5.085), (5.669, 5.0), (5.972, 5.0), (6, 5.003)],
            96,
            arc=(a - pi / 2, a + pi / 2),
        )
    drum(s, "tile-gasket", 5.815, 5.002, 5.377, 152)
    ring(s, "engine-alloy", 5.731, 4.996, 0.06, 192)
    for i in range(72):
        a = tau * i / 72
        drum(s, "titanium", 0.052, 4.967, 5.009, 8, radial(a, 5.681, 0))
    finish(s, "winged-composite-shell", ship, span=17)


def crew_glazing(ship):
    s = skin()
    # The aft rows have eleven small lights each. Two larger rows step
    # in towards the triangular forward canopy.
    count = 0
    for h, n, step, w in (
        (32.655, 11, 0.236, 0.367),
        (35.601, 11, 0.236, 0.379),
        (38.668, 9, 0.26, 0.572),
        (41.563, 9, 0.26, 0.628),
    ):
        for k in range(n):
            a = (k - (n - 1) * 0.5) * step
            count += 1
            rings = []
            for q, depth in ((1, 0.009), (0.972, 0.036), (0.876, 0.053), (0.839, 0.038), (0.804, 0.028)):
                path = []
                for i in range(4):
                    for b in circle(i * pi / 2, (i + 1) * pi / 2, 6):
                        x = (0.238 if i in (0, 3) else -0.238) + 0.262 * cos(b)
                        y = (0.186 if i < 2 else -0.186) + 0.264 * sin(b)
                        d = h + y * q * w
                        path.append(transport_point(a + x * w * q / transport_radius(d), d, depth))
                rings.append(path)
            loft(s, "titanium", rings[:2])
            loft(s, "tile-gasket", rings[1:4])
            loft(s, "white-edge", rings[3:])
            loft(s, "sky-glass" if k % 4 else "ship-glass", [rings[-1], [transport_point(a, h, 0.036)]])
    finish(s, "passenger-windows", ship, rows=4, windowCount=count)
    s = skin()

    def canopy(x, y, offset):
        z = 43.475 + 4.244 * y
        return transport_point(x * 3.47 / transport_radius(z), z, offset)

    # Follow the ogive at every strut instead of bridging the glazing with
    # straight segments through the body. Split the panes on a triangular grid.
    rows = []
    for j in range(49):
        y = j / 48
        half = (1 - y) * (0.942 + 0.212 * y)
        rows.append(
            [canopy(x, y, 0.039) for x in circle(-half, half, 48)] if j < 48 else [canopy(0, 1, 0.039)]
        )
    loft(s, "ship-glass", rows, closed=False)
    for side in (-1, 1):
        path = [canopy(side * (1 - t) * (0.942 + 0.212 * t), t, 0.061) for t in circle(0, 1, 48)]
        tube(s, "tile-gasket", path, 0.096, 12)
    tube(s, "tile-gasket", [canopy(t, 0, 0.061) for t in circle(-0.942, 0.942, 48)], 0.103, 12)
    for i in range(1, 7):
        t = i / 7
        half = (1 - t) * (0.942 + 0.212 * t)
        tube(s, "carbon-satin", [canopy(x, t, 0.063) for x in circle(-half, half, 32)], 0.032, 10)
        for side in (-1, 1):
            path = [
                canopy(side * (1 - 2 * t - y) * (0.942 + 0.212 * y), y, 0.059) for y in circle(0, 1 - t, 28)
            ]
            tube(s, "carbon", path, 0.037, 9)
    for i in range(7):
        y = i / 7
        for j in range(8 - i):
            x = (1 - 2 * j / 7 - y) * (0.942 + 0.212 * y)
            p = canopy(x, y, 0.076)
            rod(s, "rim", p, canopy(x, y, 0.121), 0.049, 10)
    finish(s, "triangular-observation-deck", ship)


def transport_hatch(ship):
    s = skin()
    for i in range(3):
        path = []
        for k in range(4):
            for t in circle(k * pi / 2, (k + 1) * pi / 2, 11):
                x = (1.157 if k in (0, 3) else -1.157) + 0.312 * cos(t)
                z = (1.416 if k < 2 else -1.416) + 0.312 * sin(t)
                path.append(transport_point(x * (1 - 0.039 * i) / 6, 24.337 + z * (1 - 0.039 * i), 0.023))
        tube(s, "seam" if i == 0 else "white-edge", path + [path[0]], 0.017 if i == 0 else 0.012, 8)
    for a in (-0.232, 0.232):
        for z in (23.367, 25.327):
            plate(s, "white-edge", a, 6.02, z, 0.232, 0.251, 0.121, 0.031)
            bolt(s, "seam", a, 6.075, z, 0.047, 0.026)
    for d in (-1, 1):
        for angle, z, n in (
            (0.549, 8.131, 4),
            (0.823, 22.951, 3),
            (0.933, 26.879, 3),
            (0.921, 27.243, 2),
            (0.477, 29.784, 2),
        ):
            for j in range(n):
                u = z + 0.414 * j
                a = d * angle
                rings = []
                for r, depth in ((0.145, 0.01), (0.128, 0.047), (0.106, 0.018)):
                    rings.append(
                        [
                            transport_point(a + r * cos(t) / 6, u + r * sin(t), depth)
                            for t in circle(0, tau, 24)[:-1]
                        ]
                    )
                loft(s, "seam", rings)
                loft(s, "carbon", [rings[-1], [transport_point(a, u, 0.016)]])
    finish(s, "crew-door-and-thruster-ports", ship)


def transport_ship(parent, z):
    ship = node("ship", parent, (0, 0, z))
    transport_shell(ship)
    crew_glazing(ship)
    transport_hatch(ship)
    transport_engines(ship, "rvac-ship", [(6, 3.864, 0, 0)], 1.799, 5.183)
    transport_engines(ship, "raptor-ship", [(3, 1.115, 0.5, 0.207)], 0.751, 4.941)
    return ship


def interplanetary(root):
    mars_booster(root)
    transport_ship(root, 72.5)
