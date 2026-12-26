"""S43 thermal blanket, stepped returns, and individually hinged control surfaces."""

finishes.update(
    {
        "s43-tile-a": ("252833", 0.09, 0.68),
        "s43-tile-b": ("282a32", 0.102, 0.65),
        "s43-tile-c": ("292d32", 0.085, 0.665),
        "s43-tile-d": ("23262e", 0.09, 0.684),
        "s43-tile-warm": ("272a30", 0.12, 0.68),
        "s43-tile-fleck": ("2b2c31", 0.14, 0.64),
        "s43-tile-silver": ("2b2e35", 0.16, 0.62),
        "s43-smoked": ("373738", 0.36, 0.511),
        "s43-seal": ("17191f", 0.06, 0.843),
        "s43-seam": ("514d4c", 0.427, 0.598),
        "s43-black": ("171922", 0.17, 0.455),
        "s43-white": ("e2e1d8", 0.125, 0.578),
    }
)


def ship43_tile_key(i, j, burnt=False):
    k = (i * 1777 + j * 17 + i * j * 919 + i * i * 151 + j * j * 11) % 173
    if burnt:
        density = min(1, (j - 188) / 38)
        streak = (
            sin(i * 0.376 + j * 0.418) + 0.44 * sin(i * 1.14 - j * 0.743) + cos(j * 0.973 + i * 0.124)
        ) * 0.192
        value = k / 173 + density * (0.471 + streak)
        if value > 1.578:
            return "s43-tile-silver"
        if value > 1.336:
            return "s43-tile-fleck"
        if value > 1.027:
            return "s43-tile-warm"
    return ("s43-tile-a", "s43-tile-b", "s43-tile-c", "s43-tile-d")[k % 4]


def ship43_return(z):
    # Side-on rollout photo: a short step at the top of the aft flap, then
    # a broader strip below the forward hinge and a dark cap at the nose.
    cuts = (
        (0, 1.57),
        (6.5, 1.57),
        (7.2, 1.726),
        (12.51, 1.726),
        (15.28, 1.974),
        (34.91, 1.974),
        (36.86, 2.128),
        (38.41, 2.128),
        (39, 1.95),
        (42.26, 1.95),
        (43, 2.08),
        (46.8, 2.08),
        (48.31, 2.479),
        (48.7, pi),
    )
    for (a, u), (b, v) in zip(cuts, cuts[1:]):
        if z <= b:
            return u + max(0, (z - a) / (b - a)) * (v - u)
    return pi


def ship43_course(s, j):
    z = 0.16 + j * 0.2055
    r = ship_radius(z, 52.1)
    p = (
        120
        if r > 4.2
        else 108
        if r > 3.62
        else 90
        if r > 2.98
        else 72
        if r > 2.14
        else 48
        if r > 1.35
        else 30
    )
    step = tau / p
    w = ship43_return(z)
    lo, hi = -int(w / step), int(w / step)
    if hi == p // 2:
        hi -= 1
    for i in range(lo, hi + 1):
        a = (i + (0.25 if j % 2 else -0.25)) * step
        rows = []
        for shrink, dr in ((0.998, 0.017), (0.964, 0.056 + 0.0011 * ((13 * i + 19 * j) % 4))):
            row = []
            for k in range(6):
                t = (k + 0.5) * tau / 6
                h = z + shrink * 0.137 * sin(t)
                row.append(radial(a + shrink * step * cos(t) / sqrt(3), ship_radius(h, 52.1) + dr, h))
            rows.append(row)
        loft(s, "s43-seal", rows)
        face(s, ship43_tile_key(i, j, z > 38.8), list(range(len(s["v"]) - 6, len(s["v"]))))
    return hi - lo + 1


def ship43_tiles(ship):
    shield = node("heat-shield", ship)
    stripe = skin()
    # Keep a continuous dark bedding sheet. On the straight barrel only
    # changes in the boundary angle require a new contour.
    contours = []
    for h in [0.04, 6.5, 7.2, 12.51, 15.28, 34.91, 36.86, 38.41, *circle(38.52, 51.22, 76)]:
        a = ship43_return(h)
        contours.append([radial(t, ship_radius(h, 52.1) + 0.021, h) for t in circle(-a, a, 120)])
    loft(stripe, "s43-seal", contours, closed=False)
    finish(stripe, "s43-tile-backing", shield)
    total = 0
    # Use linked six-course panels on parallel portions; remesh every
    # single row on the changing radius and at stepped boundaries.
    for first, count, num in (
        (0, 6, 5),
        (30, 6, 1),
        (36, 6, 4),
        (60, 16, 1),
        (76, 6, 15),
        (166, 20, 1),
        (186, 20, 1),
        (206, 15, 1),
        (221, 15, 1),
        (236, 13, 1),
    ):
        s = skin()
        cells = 0
        for j in range(first, first + count):
            cells += ship43_course(s, j)
        total += num * cells
        patch = finish(s, f"s43-row-{first:03d}", shield, tileCount=cells, firstRow=first)
        for j in range(1, num):
            tile = linked(patch, shield, f"s43-row-{first + j * count:03d}")
            tile.location.z = 0.2055 * count * j
            tile["firstRow"] = first + j * count
    shield["tiles"] = total
    # Light flecks are visible only on the returning nose. Record linear RGB
    # on those materials, so the cold vehicle and the shared source stay clean.
    for suffix, tone in (
        ("warm", [0.089, 0.079, 0.071]),
        ("fleck", [0.249, 0.231, 0.205]),
        ("silver", [0.539, 0.526, 0.471]),
    ):
        material("s43-tile-" + suffix)["returnTone"] = tone
    # Dense ceramic nose cap folds over the upper edges of the terminal row.
    s = skin()
    turn(
        s,
        "s43-smoked",
        [(ship_radius(z, 52.1) + 0.069, z) for z in circle(51.084, 51.659, 9)]
        + [(0.599, 51.773), (0.443, 51.921), (0.286, 52.04), (0.154, 52.086), (0, 52.10)],
        84,
    )
    for z in (51.201, 51.604):
        ring(s, "s43-black", ship_radius(z, 52.1) + 0.067, z, 0.012, 88, 6)
    finish(s, "s43-nose-cap", shield)


def ship43_flap(ship, fore, d):
    label = ("forward" if fore else "aft") + "-flap-" + ("left" if d < 0 else "right")
    # Coordinates are local to the tilted hinge, with the root on the Z axis.
    at = (d * 3.988, 1.112, 42.052) if fore else (d * 4.461, 0.124, 0.354)
    slope = -0.292 * d if fore else 0
    frame = node("s43-axis-" + label, ship, at)
    frame.rotation_euler.y = slope
    pivot = node(
        label,
        frame,
        az=(0.231 if fore else 0.068) * d,
        articulation="flap",
        inspectionTurn=[0, d * (1.197 if fore else 0.758), 0],
    )
    stations = (
        [
            (0, 0.219),
            (0.165, 0.742),
            (0.41, 1.777),
            (0.618, 3.586),
            (0.732, 3.804),
            (0.838, 3.863),
            (2.242, 3.939),
            (2.373, 3.882),
            (3.54, 2.993),
            (4.98, 1.645),
            (6.427, 0.323),
            (6.56, 0.063),
        ]
        if fore
        else [
            (0, 0.173),
            (0.159, 3.243),
            (0.211, 3.52),
            (0.294, 3.645),
            (0.432, 3.707),
            (7.242, 3.737),
            (7.405, 3.702),
            (7.584, 3.61),
            (13.414, 0.676),
            (13.956, 0.323),
            (14.096, 0.091),
        ]
    )

    def size(z):
        for (a, w), (b, v) in zip(stations, stations[1:]):
            if z <= b:
                return w + (z - a) / (b - a) * (v - w)
        return 0.01

    def thick(u):
        return (0.279 if fore else 0.341) * (0.936 + 0.148 * cos(2.197 * u) - 0.406 * u**3)

    def point(u, t, z):
        return (d * (0.074 + u * size(z)), t * thick(u), z)

    s = skin()
    profile = [
        (-0.014, 0),
        (-0.011, -0.62),
        (0.022, -0.913),
        (0.075, -0.993),
        (0.174, -1),
        (0.32, -1),
        (0.53, -1),
        (0.75, -1),
        (0.91, -1),
        (0.971, -0.958),
        (0.996, -0.725),
        (1.007, -0.393),
        (1.013, 0),
        (1.007, 0.393),
        (0.996, 0.725),
        (0.971, 0.958),
        (0.91, 1),
        (0.75, 1),
        (0.53, 1),
        (0.32, 1),
        (0.174, 1),
        (0.075, 0.993),
        (0.022, 0.913),
        (-0.011, 0.62),
    ]
    loft(s, "s43-seal", [[point(u, v, t) for u, v in profile[::d]] for t, w in stations], caps=True)

    def panel(cols, key):
        loft(s, key, [[point(u, v, t) for u, v in cols[::d]] for t, w in stations], closed=False)

    panel(
        [
            (0.94, -0.996),
            (0.984, -0.942),
            (1.011, -0.676),
            (1.024, -0.22),
            (1.024, 0.22),
            (1.011, 0.676),
            (0.984, 0.942),
            (0.94, 0.996),
        ],
        "s43-smoked",
    )
    panel([(0.944, 1.016), (0.78, 1.028), (0.53, 1.042), (0.26, 1.035), (0.05, 1.011)], "s43-black")
    for u in (0.06, 0.316, 0.718, 0.919):
        tube(s, "s43-seam", [point(u, 1.044, z) for z, w in stations[1:-1]], 0.014, 8)
    for i in range(1, int(stations[-1][0] / 0.509)):
        z = 0.509 * i
        tube(s, "s43-smoked", [point(u, 1.039, z) for u in circle(0.065, 0.931, 6)], 0.009, 6)
    for j in range(2, int(stations[-1][0] / 0.19)):
        z = j * 0.19
        for u in (0.092, 0.87):
            x, y, z = point(u, 1.028, z)
            rod(s, "s43-seam", (x, y, z), (x, y + 0.018, z), 0.012, 6)
    finish(s, label + "-blade", pivot)
    # Hexagonal cells and a silver return around the inner curved leading edge.
    s = skin()
    count = 0
    for j in range(1, int((stations[-1][0] - 0.139) / 0.206)):
        z = 0.206 * j
        for k in range(16):
            x = 0.268 + (k + (j % 2) * 0.5) * 0.23785
            if x + 0.12 > min(size(z - 0.137), size(z + 0.137)) * 0.977:
                continue
            count += 1
            rim = []
            for i in range(6):
                t = (i * d + 0.5) * pi / 3
                h = z + 0.1335 * sin(t)
                loc = x + 0.1335 * cos(t)
                rim.append((d * (loc + 0.074), -thick(loc / size(h)) - 0.022, h))
            first = len(s["v"])
            s["v"].extend(rim)
            face(s, ship43_tile_key(k, j), list(range(first, first + 6)))
    finish(s, label + "-ceramics", pivot, tiles=count)
    s = skin()
    end = stations[-1][0] - 0.057
    for z in (0.182, end - 0.14):
        drum(s, "s43-smoked", 0.303, z - 0.105, z + 0.104, 32, bevel=0.028)
    drum(s, "f16-graphite", 0.258, 0.036, end, 42)
    n = 13 if fore else 27
    collars = []
    for i in range(n):
        start = 0.083 + (end - 0.16) * i / n
        name = label + f"-bearing-{i + 1:02d}"
        if i < 2:
            collar = skin()
            drum(
                collar, "s43-seal" if i else "s43-smoked", 0.282, 0, (end - 0.16) / n - 0.012, 30, bevel=0.021
            )
            ring(collar, "s43-seam", 0.281, 0, 0.011, 32, 5)
            item = finish(collar, name, frame)
            collars.append(item)
        else:
            item = linked(collars[i % 2], frame, name)
        item.location.z = start
        if i % 4 == 1:
            box(s, "s43-smoked", (-d * 0.183, 0.084, start + 0.21), (0.482, 0.432, 0.357), bevel=0.044)
            rod(
                s, "s43-seam", (-0.261 * d, 0.238, start + 0.21), (-0.261 * d, 0.333, start + 0.21), 0.116, 22
            )
    finish(s, label + "-knuckles", frame)
    # The fixed boot bridges the changing radius from hull to hinge.
    s = skin()
    rows = []
    for z in circle(0.012, end, 36):
        h = at[2] + z * cos(slope)
        r = ship_radius(h, 52.1)
        dx = (sqrt(max(0.08, r * r - at[1] ** 2)) - abs(at[0]) - z * sin(slope) * d) / cos(slope)
        j = min(-0.182, dx - 0.197)
        rows.append(
            [
                (d * x, y, z)
                for x, y in [
                    (j, -0.423),
                    (-0.078, -0.321),
                    (0.038, -0.204),
                    (0.028, 0.194),
                    (-0.084, 0.352),
                    (j, 0.482),
                ][::d]
            ]
        )
    loft(s, "s43-seal", rows, caps=True)
    finish(s, label + "-boot", frame)
