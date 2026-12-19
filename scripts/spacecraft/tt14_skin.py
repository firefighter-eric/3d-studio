"""Double skins for the September 2023 TT14. Only the exterior and exposed assembly faces are depicted."""

finishes.update(
    {
        "tt14-bright": ("c9c8c6", 0.839, 0.253),
        "tt14-cold": ("bbbdbf", 0.848, 0.288),
        "tt14-finish": ("c8c6c1", 0.838, 0.238),
        "tt14-inner": ("878781", 0.726, 0.421),
        "tt14-abraded": ("dbd9d1", 0.676, 0.487),
        "tt14-witness": ("766e60", 0.704, 0.372),
        "tt14-hem": ("d4d1c4", 0.776, 0.382),
    }
)


def tt14_course(s, key, lo, hi, ports=()):
    # Each opening is an island in the unrolled blank. Stop both skins at
    # the same edge and bridge the return. Arcs between islands stay smooth.
    def skin_range(first, sign):
        s.setdefault("cylinder", []).append((first, len(s["v"]), sign))

    def shell(a, b):
        first = len(s["v"])
        n = max(4, round((b - a) * 55))
        turn(
            s,
            key,
            [
                (4.493, lo),
                (4.499, lo + 0.015),
                (4.5, lo + 0.043),
                (4.5, hi - 0.048),
                (4.498, hi - 0.013),
                (4.494, hi),
            ],
            n,
            arc=(a, b),
        )
        skin_range(first, 1)
        first = len(s["v"])
        turn(s, "tt14-inner", [(4.476, hi), (4.476, lo)], n, arc=(a, b))
        skin_range(first, -1)

    if not ports:
        shell(0, tau)
        return
    half = 0.625 / 4.5
    for i, (a, z, w, h, trapezoid) in enumerate(ports):
        following = ports[i + 1][0] if i + 1 < len(ports) else ports[0][0] + tau
        shell(a + half, following - half)
        angles = circle(-pi / 4, 7 * pi / 4, 96)[:-1]

        def outline(r, style, margin=0):
            path = []
            for t in angles:
                co, si = cos(t), sin(t)
                k = max(abs(co), abs(si))
                if style == "edge":
                    x = 0.625 * co / k
                    y = (lo + hi) / 2 + (hi - lo) * 0.5 * si / k
                    rr = r
                    if r > 4.49 and (abs(y - hi) < 0.001 or abs(y - lo) < 0.001):
                        rr = 4.494 if y > z else 4.493
                elif style == "grind":
                    x = 0.29 * co / k
                    y = z + 0.168 * si / k
                    rr = r
                else:
                    # The forward openings have narrow, truncated upper tips.
                    if trapezoid:
                        u = 0.061 * k + 0.939 * (1 - 0.075 * cos(4 * t))
                        m = 0.886 * k + 0.114 * u
                        x = (w + margin) * co / m * (0.749 - 0.251 * si / m)
                        y = z + (h + margin) * si / m
                    else:
                        x = (w + margin) * co
                        y = z + (h + margin) * si
                    rr = r
                path.append(radial(a + x / 4.5, rr, y))
            return path

        # Subdivide the annular transition on the cylinder. Long triangle
        # chords would flatten the steel at the corners of a narrow opening.
        def bridge(start, end, r):
            rows = [start]
            for k in range(1, 7):
                row = []
                for p, q in zip(start, end):
                    x, y, z = Vector(p).lerp(Vector(q), k / 7)
                    scale = r / sqrt(x * x + y * y)
                    row.append((x * scale, y * scale, z))
                rows.append(row)
            return rows + [end]

        first = len(s["v"])
        border = outline(4.5, "edge")
        if not trapezoid and w < 0.1:
            loft(s, key, bridge(border, outline(4.501, "grind"), 4.5))
            border = outline(4.501, "grind")
            loft(s, "tt14-abraded", bridge(border, outline(4.503, "rim", 0.014), 4.502))
        else:
            # The transition follows the cylinder at the same radius, leaving
            # a thin, lightly burnished edge around the actual aperture.
            loft(s, key, bridge(border, outline(4.5, "rim", 0.081), 4.5) + [outline(4.503, "rim", 0.014)])
        skin_range(first, 1)
        loft(
            s,
            "tt14-hem",
            [
                outline(4.503, "rim", 0.014),
                outline(4.506, "rim", 0.006),
                outline(4.503, "rim", 0.001),
                outline(4.499, "rim"),
            ],
        )
        loft(s, "tt14-witness", [outline(4.499, "rim"), outline(4.479, "rim"), outline(4.476, "rim", 0.003)])
        first = len(s["v"])
        loft(s, "tt14-inner", bridge(outline(4.476, "rim", 0.003), outline(4.476, "edge"), 4.476))
        skin_range(first, -1)


def tt14_rails(parent, name, lo, hi):
    group = node(name, parent)
    s = skin()
    # Constant angular phase on the two halves keeps the visible records
    # of the internal longitudinal members aligned when the tank is lifted.
    length = hi - lo
    mid = (lo + hi) / 2
    plate(s, "tt14-inner", 0, 4.469, mid, 0.205, length, 0.024, 0.006)
    for d in (-1, 1):
        plate(s, "test-grey", 0, 4.418, mid, 0.017, length - 0.007, 0.093, 0.004, d * 0.056)
    plate(s, "test-alloy", 0, 4.368, mid, 0.138, length - 0.01, 0.018, 0.003)
    for j in range(round((length - 0.09) / 0.116) + 1):
        level = lo + 0.048 + j * (length - 0.096) / round((length - 0.09) / 0.116)
        for d in (-1, 1):
            bolt(s, "tt14-witness", 0, 4.493, level, 0.012, 0.016, d * 0.081, 9)
            bolt(s, "test-tack", 0, 4.443, level, 0.012, 0.019, d * 0.08, 7)
    for i in range(24):
        a = tau * (i + 0.5) / 24
        if not i:
            src = finish(s, name + "-1", group, az=a)
        else:
            linked(src, group, name + "-" + str(i + 1)).rotation_euler.z = a


def tt14_inside(parent, z, depth, upper):
    # The inside of the formed head is visible in the assembly view.
    # Offset from the outside by a small display thickness.
    s = skin()
    profile = [(0, depth - 0.04), (0.77, depth - 0.043)]
    for t in circle(1.393, 0, 32):
        profile.append((4.454 * cos(t), (depth - 0.026) * sin(t)))
    profile.append((4.479, 0.001))
    turn(s, "tt14-inner", profile, 192)
    ring(s, "test-weld", 0.793, depth - 0.065, 0.014, 108)
    ring(s, "test-grey", 4.448, 0.013, 0.016, 192)
    for i in range(16):
        a = tau * i / 16
        tube(
            s,
            "test-weld",
            [radial(a, 4.454 * cos(t), (depth - 0.027) * sin(t)) for t in circle(0, 1.39, 32)],
            0.008,
            6,
        )
    part = finish(s, "tt14-vault" if upper else "tt14-basin", parent, (0, 0, z))
    if not upper:
        part.rotation_euler.x = pi


def tt14_stock(parent, upper):
    s = skin()
    if upper:
        tt14_course(s, "tt14-bright", 5.487, 7.316, [(-pi / 2, 6.4, 0.082, 0.046, False)])
        slots = [(pi / 4 + i * pi / 2, 8.535, 0.067, 0.094, True) for i in range(4)]
        tt14_course(s, "tt14-finish", 7.316, 9.135, slots)
        edges = [(5.487, -1), (9.135, 1)]
        joints = [7.316]
        seams = [(pi / 2, 7.601, 9.128), (0.043, 5.507, 7.268)]
        rings = [7.557, 7.64]
        tt14_rails(parent, "tt14-high-rails", 5.493, 7.503)
    else:
        tt14_course(s, "tt14-bright", 0, 1.829)
        tt14_course(s, "tt14-cold", 1.829, 3.658)
        tt14_course(s, "tt14-finish", 3.658, 5.481, [(0, 4.57, 0.416, 0.344, False)])
        edges = [(0, -1), (5.481, 1)]
        joints = [1.829, 3.658, 5.481]
        seams = [(-2.109, 0.015, 1.819), (0.976, 1.847, 3.639), (3.434, 3.686, 5.454)]
        rings = [2.701, 2.777, 3.025]
        tt14_rails(parent, "tt14-low-rails", 3.079, 5.454)
    for h, d in edges:
        turn(s, "tt14-hem", [(4.494, h), (4.476, h)][::d], 288, smooth=False)
    for h in joints:
        band(s, "test-grey", 4.502, h - 0.022, 0.033, 288)
        ring(s, "test-alloy", 4.494, h, 0.015, 224)
        ring(s, "stretch-join", 4.5, h - 0.023, 0.006, 224)
    for h in rings:
        band(s, "stretch-join", 4.504, h, 0.041, 288)
        ring(s, "tt14-witness", 4.505, h, 0.009, 224)
        ring(s, "tt14-hem", 4.501, h + 0.021, 0.006, 224)
    for a, low, high in seams:
        band(s, "test-grey", 4.503, (low + high) / 2, high - low, 4, (a - 0.002, a + 0.002))
        n = round((high - low) / 0.067)
        for j in range(n):
            h = low + (high - low) * (j + 0.5) / n
            for d in (-1, 1):
                plate(s, "test-weld", a, 4.504, h, 0.101, 0.021, 0.012, 0.003, d * 0.083)
                plate(s, "test-grey", a, 4.511, h, 0.082, 0.012, 0.007, 0.002, d * 0.076)
    stock = finish(s, "tt14-upper-stock" if upper else "tt14-low-stock", parent)
    # The separate skins must reflect as one rolled sheet across the patches.
    # Preserve the auto normals on the turned reveals, welds and rim bevels.
    normals = [(0, 0, 0)] * len(s["v"])
    for start, end, direction in s["cylinder"]:
        for i in range(start, end):
            x, y, _ = s["v"][i]
            length = sqrt(x * x + y * y)
            normals[i] = (direction * x / length, direction * y / length, 0)
    stock.data.normals_split_custom_set_from_vertices(normals)
