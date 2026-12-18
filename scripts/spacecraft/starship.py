"""124 m reference stack. Coordinate stations are local to each reusable section."""

finishes.update(
    {
        "steel-A": ("b6babe", 0.86, 0.285),
        "steel-B": ("bfc1c4", 0.88, 0.264),
        "steel-C": ("b7bbbe", 0.87, 0.308),
        "weld": ("898a86", 0.74, 0.48),
        "insulation": ("deded8", 0.04, 0.82),
        "tile-0": ("3c3e42", 0.05, 0.80),
        "tile-1": ("343539", 0.07, 0.86),
        "tile-2": ("3b3d40", 0.05, 0.85),
        "tile-3": ("414145", 0.06, 0.82),
        "tile-underlay": ("242529", 0.03, 0.94),
    }
)


def ship_radius(z, height):
    # Tangent shoulder blending into the ogive, tip capped by a separate dark heat shield.
    length = workshop.get("forebody", 15.65)
    t = max(0, min(1, (z - height + length) / length))
    return 4.5 * max(0, 1 - t * t) ** 0.744


def rolled_bands(s, z0, z1, num, arc=None):
    for i in range(num):
        a = z0 + (z1 - z0) * i / num
        b = a + (z1 - z0) / num
        key = ("steel-A", "steel-B", "steel-A", "steel-C", "steel-B")[i % 5]
        turn(
            s,
            key,
            [(4.494, a), (4.501, a + 0.029), (4.504, a + 0.19), (4.496, b - 0.048), (4.494, b)],
            112,
            arc=arc,
        )
        band(s, "weld", 4.504, a + 0.009, 0.018, 112, arc)
        for j in range(3):
            az = j * tau / 3 + (i % 3) * 0.41
            if arc is None or arc[0] < az < arc[1]:
                rod(s, "weld", radial(az, 4.501, a + 0.016), radial(az, 4.501, b - 0.011), 0.009, 6)


def raceway(s, a, z0, z1, width, depth, radius=4.49, key="steel"):
    sections = [
        (z0, 0.08, 0.34),
        (z0 + 0.36, 0.61, 0.58),
        (z0 + 0.88, 1, 1),
        (z1 - 0.89, 1, 1),
        (z1 - 0.31, 0.55, 0.7),
        (z1, 0.08, 0.33),
    ]
    rows = []
    for z, k, w in sections:
        rows.append(
            [
                radial(a, radius + k * depth * v, z, w * width * u)
                for u, v in (
                    (-0.5, -0.2),
                    (-0.5, 0.56),
                    (-0.462, 0.85),
                    (-0.34, 1),
                    (0.34, 1),
                    (0.462, 0.85),
                    (0.5, 0.56),
                    (0.5, -0.2),
                )
            ]
        )
    loft(s, key, rows, caps=True)
    for i in range(1, int((z1 - z0) / 1.82)):
        z = z0 + i * 1.82
        plate(s, "weld", a, radius + depth * 0.55, z, width * 1.011, 0.035, depth * 0.99, 0.006)


def service_cover(s, a, z, w=0.65, h=0.79, rad=4.505):
    for key, r, k in (("engine-alloy", 0.01, 1), ("steel-B", 0.031, 0.936)):
        plate(s, key, a, rad + r, z, w * k, h * k, 0.036, 0.015)
    for dx in (-0.4, 0.4):
        for dz in (-0.40, 0, 0.40):
            bolt(s, "titanium", a, rad + 0.046, z + h * dz, 0.02, 0.016, w * dx)
    plate(s, "weld", a, rad + 0.052, z, w * 0.35, 0.052, 0.024, 0.008)


def hot_ring(parent, base=69, depth=3):
    ring_root = node("hotstage", parent, ventCount=36)
    s = skin()
    for z0, z1 in ((0, 0.47), (depth - 0.34, depth)):
        turn(
            s,
            "steel-A",
            [(4.32, base + z0), (4.498, base + z0), (4.50, base + z1), (4.32, base + z1), (4.32, base + z0)],
            160,
        )
        for z in (z0 + 0.044, z1 - 0.051):
            ring(s, "weld", 4.5, base + z, 0.018, 144, 6)
    finish(s, "hotstage-rims", ring_root)
    # Each upright has radiused fillets to both sides of a clear through-opening.
    upright = skin()
    rows = []
    for z, w in (
        (0.452, 0.388),
        (0.48, 0.323),
        (0.52, 0.266),
        (0.59, 0.192),
        (0.69, 0.149),
        (0.86, 0.126),
        (depth - 0.72, 0.126),
        (depth - 0.565, 0.158),
        (depth - 0.46, 0.204),
        (depth - 0.38, 0.298),
        (depth - 0.32, 0.381),
    ):
        rows.append(
            [
                (x * w, -r, base + z)
                for x, r in ((-1, 4.31), (-1, 4.475), (-0.96, 4.492), (0.96, 4.492), (1, 4.475), (1, 4.31))
            ]
        )
    loft(upright, "steel-C", rows, caps=True)
    rod(upright, "titanium", (0, -4.326, base + 0.15), (0, -4.326, base + depth - 0.09), 0.087, 12)
    for z in (0.115, 0.281, depth - 0.198):
        for x in (-0.096, 0.096):
            bolt(upright, "titanium", 0, 4.501, base + z, 0.031, 0.016, x)
    rib = finish(upright, "vent-pier-01", ring_root)
    for i in range(1, 36):
        item = linked(rib, ring_root, "vent-pier-" + str(i + 1).zfill(2))
        item.rotation_euler.z = i * tau / 36
    return ring_root


def grid_super(parent, index, a, z, scale=1.0, custom=False):
    # Rotation about local +Z in the viewer is the radial steering axis.
    pivot = node("grid-fin-hinge-" + str(index), parent, radial(a, 4.54, z), a)
    s = skin()
    for d in (-1, 1):
        box(s, "titanium", (d * 0.506, 0.029, -0.34), (0.16, 0.70, 1.06), bevel=0.042)
        pipe(
            s,
            "engine-alloy",
            [
                (d * 0.48, 0, -0.47),
                (d * 0.65, -0.248, -0.91),
                (d * 0.66, -0.174, -1.7),
                (d * 0.251, 0.18, -1.86),
            ],
            0.065,
            10,
        )
    box(s, "steel-C", (0, -0.106, -0.33), (1.18, 0.518, 1.2), bevel=0.135)
    rod(s, "engine-alloy", (0, 0.21, 0), (0, -0.61, 0), 0.314, 36)
    rod(s, "steel", (0, -0.515, 0), (0, -0.639, 0), 0.248, 32)
    finish(s, "fin-actuator", pivot)
    fin = node("booster-grid-fin-" + str(index), pivot, articulation="grid-fin")
    fin.scale = (scale, scale, 1)
    if custom:
        return fin
    lattice = skin()
    # Outline has clipped corners, looped leading lip and diagonal internal ribs.
    path = [
        (-0.47, 0.52),
        (0.47, 0.52),
        (1.58, 0.93),
        (1.84, 1.43),
        (1.84, 3.61),
        (1.58, 4),
        (0.91, 4.21),
        (-0.91, 4.21),
        (-1.58, 4),
        (-1.84, 3.61),
        (-1.84, 1.43),
        (-1.58, 0.93),
    ]
    rows = [
        [(x * k, -(2.34 + k * (y - 2.34)), z) for x, y in path[::-1]]
        for z, k in ((-0.172, 0.97), (-0.146, 1), (0.146, 1), (0.172, 0.97))
    ]
    loft(
        lattice,
        "engine-alloy",
        rows
        + [[(x * 0.942, -(2.34 + 0.942 * (y - 2.34)), z) for x, y in path[::-1]] for z in (0.172, -0.172)]
        + [rows[0]],
        smooth=False,
    )
    # Intersect each diagonal with the convex polygon in the horizontal plane.
    for d in (-1, 1):
        for k in range(-11, 12):
            b = 2.34 + 0.296 * k
            ends = []
            for (u, v), (x, y) in zip(path, path[1:] + path[:1]):
                p = v - u * d - b
                q = y - x * d - b
                if (p < 0) != (q < 0):
                    t = p / (p - q)
                    ends.append((u + t * (x - u), v + t * (y - v)))
            if len(ends) == 2:
                (x, y), (u, v) = sorted(ends)
                rows = []
                for z, bw in ((-0.14, 0.008), (-0.102, 0.014), (0.098, 0.014), (0.14, 0.008)):
                    rows.append([(x, -y + bw, z), (u, -v + bw, z), (u, -v - bw, z), (x, -y - bw, z)][::-1])
                loft(lattice, "titanium", rows, smooth=False, caps=True)
    for d in (-1, 1):
        tube(
            lattice,
            "steel",
            [(d * 0.234, -0.39, 0), (d * 0.39, -0.62, 0), (d * 1.123, -0.833, 0)],
            [0.17, 0.13, 0.061],
            12,
        )
    finish(lattice, "cast-fin", fin)


def catch_fixture(parent, sign):
    # Gallery metres are scaled to the animation's 68 m standalone booster in RecoveryScene.
    z = 62 * 69 / 68
    s = skin()
    box(s, "titanium", (0, -4.441, z - 0.37), (1.59, 0.371, 2.58), bevel=0.11)
    box(s, "engine-alloy", (0, -5.11, z + 0.47), (2.08, 2.03, 0.93), bevel=0.174)
    box(s, "steel-A", (0, -5.10, z + 0.076), (2.31, 2.14, 0.152), bevel=0.045)
    for x in (-0.713, 0.713):
        rod(s, "steel", (x, -4.518, z - 1.41), (x, -5.715, z + 0.126), 0.149, 20)
        for h in (-1.22, -0.78, -0.42, 0.58):
            bolt(s, "weld", 0, 4.627, z + h, 0.057, 0.046, x * 0.89)
    finish(s, "catch-pin-port" if sign < 0 else "catch-pin-starboard", parent, az=pi if sign < 0 else 0)


def super_heavy(parent):
    booster = node("booster", parent)
    s = skin()
    rolled_bands(s, 3.18, 69, 36)
    turn(s, "steel-C", [(4.31, 3.2), (4.34, 1.52), (4.427, 1.48), (4.503, 1.54), (4.503, 3.22)], 144)
    drum(s, "ceramic-black", 4.39, 2.862, 3.27, 128)
    for k in range(20):
        a = (k + 0.5) * tau / 20
        rod(s, "titanium", radial(a, 2.82, 2.85), radial(a, 4.382, 2.85), 0.065)
        rod(s, "steel", radial(a, 3.82, 2.83), radial(a, 4.372, 1.63), 0.061)
        for j in range(4):
            aa = a + tau * j / 80
            plate(s, "steel-B", aa, 4.519, 7.67, 0.087, 12.28, 0.079, 0.014)
    for z in (1.6, 3.24, 13.81, 61.34, 66.51, 68.91):
        ring(s, "weld", 4.51, z, 0.036, 128, 6)
    for a in (0.424, pi + 0.424):
        raceway(s, a, 3.21, 63.14, 0.382, 0.304)
    for i in range(4):
        a = (i + 0.5) * tau / 4
        raceway(s, a, 2.28, 26.71, 1.214, 0.879, key="steel-A")
        service_cover(s, a, 59.2, 0.81, 1.018)
        for z in (26.81, 28.7, 30.43):
            bolt(s, "shadow", a, 4.51, z, 0.074, 0.036, 0, 20)
        grid_super(booster, i + 1, a, 65.1)
    for a in (1.462, 4.62):
        for z in (5.4, 14.66, 41.77, 57.27, 67.81):
            service_cover(s, a, z)
    turn(s, "titanium", [(4.489 * cos(a), 67.14 + 1.678 * sin(a)) for a in circle(0, pi / 2, 26)], 112)
    turn(s, "steel-C", [(4.5, 69), (4.41, 69), (4.41, 67.21)], 128)
    finish(s, "super-heavy-tanks", booster)
    for sign in (-1, 1):
        catch_fixture(booster, sign)
    super_heavy_engines(booster)
    return booster


def ceramic_row(s, index, z, height):
    # Constant physical pitch until curvature requires a shorter circumferential row.
    half_angle = pi / 2 + min(0.442, max(0, (z - height + 16) * 0.057))
    if z > height - 4:
        half_angle = pi
    # Keep an absolute seam across neighbouring rows. A moving half-row
    # origin would leave diamond gaps whenever the panel gained one column.
    r = ship_radius(z, height)
    count = 120 if r >= 3.60 else 96 if r >= 2.85 else 72 if r >= 1.9 else 48 if r >= 1.12 else 24
    cells = min(count, 2 * int(half_angle * count / tau) + 1)
    pitch = tau / count
    for i in range(cells):
        a = (i - cells // 2 + (0.25 if index % 2 else -0.25)) * pitch
        k = (i * 281 + index * 123 + i * index * 113 + i * i * 79 + index * index * 43) % 13
        key = ("tile-1", "tile-3", "tile-0", "tile-2", "tile-2", "tile-0", "tile-2")[min(k, 6)]
        rows = []
        for inset, offset in ((0.997, 0.003), (0.967, 0.042 + 0.0011 * (k % 3))):
            row = []
            for j in range(6):
                theta = (j + 0.5) * tau / 6
                h = z + 0.137 * inset * sin(theta)
                az = a + pitch * inset * cos(theta) / sqrt(3)
                row.append(radial(az, ship_radius(h, height) + offset, h))
            rows.append(row)
        loft(s, "tile-underlay", rows)
        face(s, key, list(range(len(s["v"]) - 6, len(s["v"]))))
    return cells


def shield(ship, height=52, fit_check=False):
    # A linked course on the straight barrel keeps individual tile edges at web resolution.
    shield_root = node("heat-shield", ship)
    s = skin()
    step = 0.2055
    start = 0.16
    group_size = 12
    for i in range(group_size):
        count = ceramic_row(s, i, start + i * step, height)
    panel = finish(s, "ceramic-course", shield_root)
    repeats = int((height - 15.7) / (step * group_size))
    # In August 2021 the last straight course was interrupted by a
    # light band. Stop using complete repeated courses before the gap.
    if fit_check:
        repeats = 12
    total = 0
    for i in range(repeats):
        section = panel if i == 0 else linked(panel, shield_root, "ceramic-course-" + str(i + 1))
        section.location.z = i * step * group_size
        total += group_size * count
    s = skin()
    row = repeats * group_size
    while start + row * step < height - 0.41:
        z = start + row * step
        if not fit_check or not (29.62 < z < 30.20 or 37.09 < z < 37.68):
            total += ceramic_row(s, row, z, height)
        row += 1
    finish(s, "variable-pitch-nose-tiles", shield_root)
    shield_root["tileCount"] = total
    base = skin()
    if fit_check:
        for mid in (29.957, 37.356):
            strip = []
            for z in circle(mid - 0.352, mid + 0.352, 9):
                half = pi / 2 + max(0, (z - height + 16) * 0.057)
                strip.append([radial(a, ship_radius(z, height) + 0.022, z) for a in circle(-half, half, 132)])
            loft(base, "insulation", strip, closed=False)
    # The backing runs behind the actual gaps without obscuring the metal on the lee side.
    rows = []
    for i in range(114):
        z = 0.001 + i * (height - 3.96) / 113
        angle = pi / 2 + min(0.442, max(0, (z - height + 16) * 0.057)) + 0.011
        rows.append([radial(a, ship_radius(z, height) + 0.014, z) for a in circle(-angle, angle, 124)])
    loft(base, "tile-underlay", rows, closed=False)
    turn(
        base,
        "tile-underlay",
        [(ship_radius(z, height) + 0.017, z) for z in circle(height - 4, height - 0.21, 60)],
        112,
    )
    profile = [(ship_radius(z, height) + 0.054, z) for z in circle(height - 0.52, height - 0.05, 10)]
    turn(base, "tile-1", profile + [(0.071, height - 0.018), (0, height)], 88)
    finish(base, "thermal-blanket-and-tip", shield_root)


def ship_flap(parent, fore, side, height=52, first_gen=False, fold=0):
    # On this generation the smaller forward roots follow the nose on the lee side.
    label = ("forward" if fore else "aft") + "-flap-" + ("left" if side < 0 else "right")
    delta = height - 52
    az = 20 * pi / 180 if fore and not first_gen else 0
    sections = (
        [
            (40.58, 0.308),
            (40.712, 1.464),
            (41.21, 3.724),
            (41.34, 3.954),
            (41.46, 3.986),
            (43.06, 4.17),
            (43.23, 4.12),
            (44.42, 3.26),
            (46.59, 1.89),
            (48.66, 0.196),
        ]
        if fore
        else [
            (0.33, 0.237),
            (0.51, 3.372),
            (0.58, 3.652),
            (0.719, 3.755),
            (7.803, 3.755),
            (8.038, 3.722),
            (13.657, 0.712),
            (14.035, 0.321),
            (14.11, 0.158),
        ]
    )
    if first_gen and fore:
        # The early forward flaps sat further out on the sides of the nose.
        sections = [
            (40.08, 0.32),
            (40.17, 3.57),
            (40.25, 3.87),
            (42.886, 4.317),
            (43.04, 4.21),
            (44.48, 3.36),
            (46.95, 1.49),
            (47.913, 0.303),
        ]
    stations = []
    for z, w in sections:
        z += delta if fore else 0
        r = ship_radius(z, height)
        stations.append((z, r * cos(az) - 0.036, r * sin(az), w))
    z0, x0, y0, _ = stations[0]
    pivot = node(label, parent, (side * x0, y0, z0), articulation="flap")
    s = skin()
    rows = []
    for z, x, y, w in stations:
        row = [
            (side * (x - x0 + w * t), y - y0 + d * (1 - 0.32 * t), z - z0)
            for t, d in (
                (0.0, -0.304),
                (0.115, -0.32),
                (0.85, -0.32),
                (0.963, -0.248),
                (1, -0.112),
                (1, 0.044),
                (0.965, 0.147),
                (0.856, 0.231),
                (0.15, 0.257),
                (0, 0.292),
            )
        ]
        rows.append(row if side > 0 else row[::-1])
    # The tapered pressure side is dark beneath the tile field, including
    # the triangular leading-edge sections between the last complete rows.
    loft(s, "tile-underlay", rows, caps=True)
    lee = [row[5:] if side > 0 else row[:5] for row in rows]
    loft(s, "steel-A", [[(x, y + 0.004, z) for x, y, z in row] for row in lee], closed=False)

    def edge_at(h):
        for (a, x, y, w), (b, x1, y1, w1) in zip(stations, stations[1:]):
            if a <= h <= b:
                f = (h - a) / (b - a)
                return (x + (x1 - x) * f, y + (y1 - y) * f, w + (w1 - w) * f)
        return stations[-1][1:]

    # Windward panel field. Individual seam lines follow the varying flap chord.
    k = 0
    while z0 + k * 0.194 < stations[-1][0] - 0.046:
        h1 = z0 + 0.011 + k * 0.194
        h2 = min(h1 + 0.188, stations[-1][0] - 0.009)
        if h2 <= h1:
            break
        x, y, w = edge_at((h1 + h2) / 2)
        n = max(1, round(w / 0.23))
        for j in range(n):
            face_points = []
            for z, u in ((h1, j + 0.016), (h1, j + 0.984), (h2, j + 0.984), (h2, j + 0.016)):
                px, py, pw = edge_at(z)
                t = 0.953 * u / n
                face_points.append((side * (px - x0 + pw * t), py - y0 - 0.338 * (1 - 0.32 * t), z - z0))
            begin = len(s["v"])
            s["v"].extend(face_points)
            indices = list(range(begin, begin + 4))
            face(
                s,
                "tile-" + str((j * 3037 + k * 1889 + j * k * 673 + k * k * 89) % 19 % 4),
                indices if side > 0 else indices[::-1],
            )
        k += 1
    tube(
        s,
        "tile-1",
        [(side * (x - x0 + w * 0.984), y - y0 - 0.057, z - z0) for z, x, y, w in stations],
        0.136,
        12,
    )
    for t in (0.15, 0.827):
        tube(
            s,
            "weld",
            [(side * (x - x0 + w * t), y - y0 + 0.26 * (1 - 0.32 * t), z - z0) for z, x, y, w in stations],
            0.017,
            8,
        )
    if fold:
        # Stowed skin follows the hinge line station by station. The line
        # curves with the cone, so a rotation around the root alone leaves a gap.
        points = []
        for x, y, z in s["v"]:
            px, py, _ = edge_at(min(stations[-1][0], max(z0, z0 + z)))
            dx, dy = side * (px - x0), py - y0
            c, sn = cos(fold), side * sin(fold)
            points.append((dx + (x - dx) * c - (y - dy) * sn, dy + (x - dx) * sn + (y - dy) * c, z))
        s["v"] = points
    finish(s, "flap-skin", pivot)
    # The fairing and hinge bosses stay on the fuselage when the flap swings.
    pivot_path = []
    for j in range(25):
        z = z0 + (stations[-1][0] - z0) * j / 24
        px, py, _ = edge_at(z)
        pivot_path.append((px * side, py, z))
    fixed = skin()
    tube(fixed, "tile-1", pivot_path, [0.157 if j in (0, 24) else 0.342 for j in range(25)], 20)
    for j in (2, 8, 15, 21):
        rod(fixed, "engine-alloy", pivot_path[j], pivot_path[j + 1], 0.356, 24)
        px, py, z = pivot_path[j]
        box(fixed, "steel-B", (px - side * 0.157, py + 0.214, z), (0.32, 0.32, 0.352), bevel=0.083)
    tube(fixed, "steel-A", [(x - side * 0.208, y + 0.29, z) for x, y, z in pivot_path], 0.134, 16)
    finish(fixed, label + "-hinge", parent)


def starship_hull(parent, height=52, door=True, conduit_top=None):
    s = skin()
    shoulder = height - workshop.get("forebody", 15.65)
    rolled_bands(s, 0.012, shoulder, round(shoulder / 1.833), arc=(pi * 0.491, pi * 1.509))
    turn(s, "steel-A", [(ship_radius(z, height), z) for z in circle(shoulder, height, 68)], 152)
    for z in circle(shoulder, height - 3.7, 7):
        ring(s, "weld", ship_radius(z, height), z, 0.014, 96, 6)
    for i in range(9):
        a = pi * 0.542 + i * pi * 0.916 / 8
        tube(
            s,
            "weld",
            [radial(a, ship_radius(z, height), z) for z in circle(shoulder, height - 3.8, 25)],
            0.01,
            6,
        )
    turn(s, "engine-alloy", [(4.365, 3.22), (4.37, 0.068), (4.425, 0), (4.496, 0), (4.5, 0.021)], 144)
    drum(s, "ceramic-black", 4.42, 2.943, 3.4, 128)
    for j in range(24):
        a = tau * j / 24
        plate(s, "titanium", a, 4.353, 1.52, 0.098, 2.98, 0.148, 0.029)
        rod(s, "titanium", radial(a, 4.362, 2.38), radial(a, 2.17, 3.08), 0.063)
        bolt(s, "steel", a, 4.494, 0.171, 0.033, 0.026)
    for a in (pi - 0.263, pi + 0.263):
        raceway(s, a, 3.744, conduit_top or height - 17.84, 0.322, 0.139)
        service_cover(s, a, 2.57, 0.508, 0.70)
    for a in (pi - 0.85, pi + 0.85):
        for z in (2.65, height - 15.113):
            service_cover(s, a, z, 0.618, 0.53, ship_radius(z, height))
    if not door:
        finish(s, "stainless-ship", parent)
        return
    # Shallow rectangular payload door frame on the leeward skin.
    for material_name, r, half, h in (("weld", 4.513, 0.496, 1.02), ("steel-B", 4.523, 0.486, 0.941)):
        band(s, material_name, r, height - 18.24, h, 56, (pi - half, pi + half))
    for i in range(8):
        plate(s, "titanium", pi - 0.42 + i * 0.12, 4.531, height - 18.73, 0.196, 0.072, 0.06, 0.015)
    finish(s, "stainless-ship", parent)


def orbital_ship(root, base=72):
    ship = node("ship", root, (0, 0, base))
    starship_hull(ship)
    shield(ship)
    for side in (-1, 1):
        ship_flap(ship, False, side)
        ship_flap(ship, True, side)
    ship_engines(ship)
    return ship


def starship(root):
    super_heavy(root)
    hot_ring(root)
    orbital_ship(root)
