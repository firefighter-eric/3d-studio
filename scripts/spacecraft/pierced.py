"""Rolled 9 m barrel courses with individual apertures and continuous reflections."""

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


def pierced_course(s, key, lo, hi, ports=(), polished_patches=True, inner="tt14-inner"):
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
        turn(s, inner, [(4.476, hi), (4.476, lo)], n, arc=(a, b))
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
        if polished_patches and not trapezoid and w < 0.1:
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
        loft(s, inner, bridge(outline(4.476, "rim", 0.003), outline(4.476, "edge"), 4.476))
        skin_range(first, -1)


def smooth_course(stock, s):
    # The separate skins must reflect as one rolled sheet across the patches.
    # Preserve the auto normals on the turned reveals, welds and rim bevels.
    normals = [(0, 0, 0)] * len(s["v"])
    for start, end, direction in s["cylinder"]:
        for i in range(start, end):
            x, y, _ = s["v"][i]
            length = sqrt(x * x + y * y)
            normals[i] = (direction * x / length, direction * y / length, 0)
    stock.data.normals_split_custom_set_from_vertices(normals)
