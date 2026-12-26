"""Pressed stainless nose. The six hexagonal recesses are cut into a curved panel."""

S26_CLUSTER = 0.288


def s26_radius(z):
    return 4.5 - 4.046 * max(0, (z - SHIP26_BELT) / (50 - SHIP26_BELT)) ** 2.223


def s26_panel(s, name, parent, az=0):
    # The cells have unequal corner spacing around each hexagon. A normal
    # averaged over those triangles would pinch the reflected stripe. Use
    # the derivative of the parent ogive up to the start of each rolled lip.
    obj = finish(s, name, parent, az=az)
    normals = []
    for x, y, z in s["v"]:
        r = sqrt(x * x + y * y)
        if abs(r - s26_radius(z)) < 1e-6:
            slope = 2.223 * 4.046 / (50 - SHIP26_BELT) * ((z - SHIP26_BELT) / (50 - SHIP26_BELT)) ** 1.223
            scale = 1 / sqrt(1 + slope * slope)
            normals.append((scale * x / r, scale * y / r, scale * slope))
        else:
            normals.append((0, 0, 0))
    obj.data.normals_split_custom_set_from_vertices(normals)


def s26_horn_group(parent):
    # Three by two, centre pair dropped. Parameterise the whole patch on
    # the ogive so the perimeter of every cutout follows the polished face.
    group = node("s26-forward-ports", parent, az=S26_CLUSTER)
    pitch = 0.084

    def pt(a, z, depth=0):
        return radial(a, s26_radius(z) + depth, z)

    for j in range(3):
        a = (j - 1) * pitch
        h = 38.567 if j == 1 else 38.756
        for i in range(2):
            centre = h + (0.222 if i else -0.222)
            s = skin()

            # Include all four cell corners as well as the six hex vertices.
            # Their projected positions need not land on the same sample.
            def circuit(r, depth=0):
                return [pt(a + r * x / 4.417, centre + r * y, depth) for x, y in rays]

            # Regular hex with points up. Join the lip to its surrounding
            # face by projecting its edge rays to the boundary of this cell.
            pts = [(sin(b), cos(b)) for b in circle(0, -tau, 6)]
            rays = []
            box_path = []
            for (x, y), (u, v) in zip(pts, pts[1:]):
                ts = circle(0, 1, 8)[:-1]
                for sign in (-1, 1):
                    g = sign * 0.222 / (0.5 * pitch * 4.417)
                    t = (x * g - y) / (v - y - g * (u - x))
                    if 0 < t < 1:
                        ts.append(t)
                for t in sorted(ts):
                    dx = x + (u - x) * t
                    dz = y + (v - y) * t
                    rays.append((dx, dz))
                    d = max(abs(dx) / (0.5 * pitch * 4.417), abs(dz) / 0.222)
                    box_path.append(pt(a + dx / (4.417 * d), centre + dz / d))
            loft(s, "s26-haze", [box_path, circuit(0.18), circuit(0.168)])
            loft(
                s,
                "s26-rollmark",
                [circuit(0.168), circuit(0.162, 0.003), circuit(0.155, -0.009)],
                smooth=False,
            )
            loft(
                s,
                "s26-seat",
                [circuit(0.155, -0.009), circuit(0.144, -0.081), circuit(0.106, -0.166)],
                smooth=False,
            )
            loft(s, "shadow", [circuit(0.106, -0.166), [pt(a, centre, -0.179)]])
            for k in range(3):
                b = k * tau / 3
                z = centre + 0.182 * cos(b)
                bolt(s, "s26-heat", a + 0.039 * sin(b), s26_radius(z) - 0.015, z, 0.008, 0.023)
            s26_panel(s, "s26-hex-" + str(2 * j + i + 1), group)
        s = skin()
        for lo, hi in ((37.43, h - 0.444), (h + 0.444, 39.666)):
            loft(
                s,
                "s26-haze",
                [[pt(t, z) for t in circle(a - pitch * 0.5, a + pitch * 0.5, 14)] for z in circle(lo, hi, 6)],
                closed=False,
            )
        s26_panel(s, "s26-forehead-" + str(j + 1), parent, az=S26_CLUSTER)


def s26_panel_marks(parent):
    # Pairs of witness marks flank the two dark slots by the six ports.
    # Leave the centre of the curved patch clear.
    s = skin()
    for side in (-1, 1):
        for offset in (0.161, 0.178, 0.282):
            a = S26_CLUSTER + side * offset
            for k in range(13):
                z = 37.676 + 0.132 * k
                if abs(z - 39.381) < 0.15 and offset > 0.25:
                    continue
                bolt(s, "s26-tack", a, s26_radius(z) - 0.013, z, 0.012, 0.024, n=7)
        for k in range(11):
            a = S26_CLUSTER + side * (0.009 + 0.018 * k)
            for z in (37.657, 39.498):
                bolt(s, "s26-heat", a, s26_radius(z) - 0.01, z, 0.012, 0.021)
    finish(s, "s26-port-surround", parent)


def s26_nose(parent):
    s = skin()
    a = S26_CLUSTER
    for lo, hi, key in (
        (SHIP26_BELT, 37.43, "s26-haze"),
        (37.43, 39.666, "s26-haze"),
        (39.666, 41.14, "s26-warm"),
        (41.14, 46.025, "s26-haze"),
        (46.025, 49.662, "s26-warm"),
    ):
        profile = [(s26_radius(z), z) for z in circle(lo, hi, round((hi - lo) * 7))]
        arc = (a + 0.126, a + tau - 0.126) if lo == 37.43 else None
        turn(s, key, profile, 216, arc=arc)
    # Rounded tip with a gently flattened top, not a point.
    turn(
        s,
        "s26-warm",
        [
            (s26_radius(49.662), 49.662),
            (0.58, 49.781),
            (0.501, 49.875),
            (0.396, 49.941),
            (0.284, 49.976),
            (0.133, 49.994),
            (0, 50),
        ],
        216,
    )
    s26_panel(s, "s26-ogive", parent)
    s26_horn_group(parent)
    s26_panel_marks(parent)
    s = skin()
    for h in (36.278, 37.43, 39.666, 41.14, 43.692, 46.025, 48.112, 49.68):
        ring(s, "s26-weld", s26_radius(h) - 0.005, h, 0.016, 246, 7)
        if h < 42:
            band(s, "s26-rollmark", s26_radius(h + 0.029) + 0.003, h + 0.029, 0.021, 246)
            for j in range(242):
                b = (j + 0.177) * tau / 242
                bolt(
                    s,
                    "s26-heat" if j % 3 == 1 else "s26-clean",
                    b,
                    s26_radius(h) - 0.017,
                    h - 0.059,
                    0.012,
                    0.041,
                )
    finish(s, "s26-nose-belts", parent)
    s = skin()
    tube(
        s, "s26-rollmark", [radial(0, s26_radius(t) - 0.004, t) for t in circle(36.256, 49.72, 93)], 0.014, 8
    )
    for i in range(74):
        t = 36.391 + i * 0.177
        bolt(s, "s26-weld", 0, s26_radius(t) - 0.011, t, 0.014, 0.023, 0.032 * (-1) ** i)
    s26_repeat(parent, "s26-gores", s, 16, 0.088)
    s = skin()
    for angle in (-1.214, 0.034, 0.547):
        levels = (38.828, 39.032, 39.19) if angle < 0 else (39.381,)
        for z in levels:
            r = s26_radius(z)
            plate(s, "s26-seat", angle, r - 0.015, z, 0.238, 0.083, 0.091, 0.011)
            plate(s, "shadow", angle, r + 0.021, z, 0.172, 0.054, 0.032, 0.008)
            for side in (-1, 1):
                bolt(s, "s26-clean", angle, r + 0.027, z, 0.016, 0.027, 0.102 * side)
    finish(s, "s26-probes", parent)
    s = skin()
    z = 46.75
    r = s26_radius(z)
    box(s, "s26-weld", (0, -r, z), (0.271, 0.069, 0.896), bevel=0.019, tilt=-0.426)
    for i in range(5):
        h = z + (i - 2) * 0.163
        for d in (-1, 1):
            bolt(s, "s26-heat", 0, s26_radius(h) + 0.007, h, 0.033, 0.057, d * 0.092, 11)
    for d in (-1, 1):
        h = z + 0.08 * d
        bolt(s, "s26-seat", 0, s26_radius(h) - 0.023, h, 0.087, 0.11, n=28)
        bolt(s, "s26-bronze", 0, s26_radius(h) + 0.039, h, 0.053, 0.056, n=18)
    s26_repeat(parent, "s26-lifting-seats", s, 6, -0.187)
