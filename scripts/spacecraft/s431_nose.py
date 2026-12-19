"""S43.1. Matched curved steel envelope with an open service port on the header section."""

S43_CROWN = 23.828
S43_PORT = 18.086

finishes.update(
    {
        "s431-shade": ("181b20", 0.274, 0.806),
        "s431-rim": ("a4a39c", 0.803, 0.314),
        "s431-root": ("8f7664", 0.712, 0.426),
        "s431-blue": ("22509a", 0.165, 0.49),
        "s431-tile": ("232931", 0.065, 0.632),
        "s431-pale": ("363b43", 0.047, 0.587),
        "s431-bright": ("cdd0d2", 0.824, 0.276),
        "s431-cover": ("c0242a", 0.174, 0.43),
        "s431-plate": ("434447", 0.627, 0.393),
    }
)


def s43_r(z):
    # Fit of the exposed flanks in the wide and telephoto views. End in
    # the small loading pad visible between the attachment lugs.
    return 4.5 - 4.053 * max(0, (z - 9.666) / 14.162) ** 2.04


def s43_bore(s):
    center = S43_PORT

    def spun(r, offset=0, depth=None):
        row = []
        for t in circle(-pi / 4, 7 * pi / 4, 96)[:-1]:
            x = r * cos(t)
            z = center + r * sin(t)
            reach = depth if depth is not None else sqrt((s43_r(z) + offset) ** 2 - x * x)
            row.append((x, -reach, z))
        return row

    # The main bore follows the side of a tapered sheet on both faces.
    for sign, off, key in ((1, 0, "tt14-cold"), (-1, -0.024, "s431-shade")):
        border = []
        rim = spun(0.247, off)
        for t in circle(-pi / 4, 7 * pi / 4, 96)[:-1]:
            u = cos(t) / max(abs(cos(t)), abs(sin(t)))
            v = sin(t) / max(abs(cos(t)), abs(sin(t)))
            z = center + v * 0.855
            border.append(radial(u * 0.238, s43_r(z) + off, z))
        paths = [border]
        for j in range(1, 9):
            ringrow = []
            for p, q in zip(border, rim):
                x, y, z = Vector(p).lerp(Vector(q), j / 9)
                ringrow.append((x, -sqrt((s43_r(z) + off) ** 2 - x * x), z))
            paths.append(ringrow)
        s.setdefault("sheet", []).append((len(s["v"]), sign))
        loft(s, key, (paths + [rim])[::sign])
        s["sheet"].append((len(s["v"]), 0))
    loft(
        s,
        "s431-rim",
        [
            spun(0.377, -0.008),
            spun(0.359, 0.012),
            spun(0.316, 0.015),
            spun(0.278, 0.034),
            spun(0.265, depth=3.504),
        ],
    )
    loft(
        s,
        "test-weld",
        [spun(0.247, -0.023), spun(0.239, depth=2.837), spun(0.221, depth=2.819), spun(0.218, depth=3.56)][
            ::-1
        ],
    )
    flange = [
        (0.26, 3.467),
        (0.331, 3.479),
        (0.347, 3.488),
        (0.348, 3.539),
        (0.342, 3.548),
        (0.226, 3.548),
        (0.218, 3.541),
    ]
    loft(s, "s431-bright", [spun(r, depth=d) for r, d in flange])
    for i in range(20):
        a = tau * (i + 0.5) / 20
        bolt(s, "s431-root", 0, 3.544, center + 0.307 * sin(a), 0.019, 0.009, 0.307 * cos(a), 12)
        bolt(s, "s431-shade", 0, 3.551, center + 0.307 * sin(a), 0.014, 0.005, 0.307 * cos(a), 10)

    for d in (-1, 1):
        for level in range(3):
            x = 0.205 * d
            z = 17.475 - 0.322 * level
            edge = 3.527 + 0.107 * level
            for k, r, start, length, n in (
                ("s431-root", 0.098, s43_r(z) - 0.091, 0.124, 38),
                ("test-alloy", 0.065, s43_r(z) - 0.054, edge - s43_r(z) + 0.096, 37),
                ("s431-rim", 0.112, edge, 0.041, 42),
                ("s431-bright", 0.096, edge + 0.038, 0.01, 46),
            ):
                bolt(s, k, 0, start, z, r, length, x, n)
            plate(s, "s431-blue", 0, edge + 0.049, z, 0.103, 0.132, 0.012, 0.006, x)
            for i in range(8):
                t = tau * i / 8
                bolt(s, "s431-plate", 0, edge + 0.046, z + 0.086 * sin(t), 0.009, 0.013, x + 0.086 * cos(t))
        for j in range(11):
            h = 16.713 + 0.146 * j
            a = d * 0.151
            plate(s, "tt14-witness", a, s43_r(h) + 0.006, h, 0.108, 0.023, 0.018, 0.004)
            for t in (-1, 1):
                bolt(s, "test-weld", a, s43_r(h) + 0.004, h, 0.013, 0.012, t * 0.073, 8)


def s43_ogive(parent):
    s = skin()
    levels = (10.012, 10.975, 12.803, 14.632, 16.237, 17.231, 18.941, 19.634, 20.377, 20.531, 21.852, 23.565)
    for i in range(len(levels) - 1):
        low = levels[i]
        high = levels[i + 1]
        hole = i == 5
        arc = (0.238, tau - 0.238) if hole else None
        n = 24 if hole else max(4, round((high - low) * 5))
        path = [(s43_r(z), z) for z in circle(low, high, n)]
        key = "tt14-finish" if i in (0, 1, 3, 7) else "tt14-cold"
        s.setdefault("sheet", []).append((len(s["v"]), 1))
        turn(s, key, path, 171, arc=arc)
        s["sheet"].append((len(s["v"]), -1))
        turn(s, "s431-shade", [(r - 0.024, z) for r, z in path[::-1]], 144, arc=arc)
        s["sheet"].append((len(s["v"]), 0))
        if i != 4 and i != 5:
            ring(s, "b18-weld", s43_r(high) - 0.004, high, 0.013, 186, 6)
    s43_finish(s, "s431-ogive", parent)
    s = skin()
    s43_bore(s)
    s43_finish(s, "s431-header-flange", parent)


def s43_finish(s, label, parent):
    # Match both sides of the rectangular transition to the tangent of the
    # spun cone. Leave the turned lip and the fittings on their own normals.
    part = finish(s, label, parent)
    normals = [(0, 0, 0)] * len(s["v"])
    for j, (index, sign) in enumerate(s["sheet"][:-1]):
        if not sign:
            continue
        for i in range(index, s["sheet"][j + 1][0]):
            x, y, z = s["v"][i]
            dz = (s43_r(z - 0.001) - s43_r(z + 0.001)) * 500
            u = sqrt(x * x + y * y)
            k = sign / sqrt(1 + dz * dz)
            normals[i] = (k * x / u, k * y / u, k * dz)
    part.data.normals_split_custom_set_from_vertices(normals)


def s43_welds(parent):
    for near in (False, True):
        s = skin()
        for j in range(135):
            z = 10.139 + j * 0.0976
            if near and 16.473 < z < 18.652:
                continue
            p = s43_r(z)
            for dx in (-0.034, 0.034):
                bolt(s, "b18-weld" if j % 4 else "b18-hot", 0, p - 0.009, z, 0.01, 0.016, dx, 6)
        start, count = (39, 2) if near else (1, 38)
        group = node("s431-port-stitches" if near else "s431-gore-stitches", parent)
        first = finish(s, "s431-stitch-" + str(start), group, az=(start + 0.5) * tau / 40)
        for i in range(start + 1, start + count):
            linked(first, group, "s431-stitch-" + str(i)).rotation_euler.z = (i + 0.5) * tau / 40
    s = skin()
    for z in (12.784, 14.658, 16.252, 19.657, 20.357, 20.537):
        r = s43_r(z)
        for j in range(10):
            a = j * tau / 200
            for d in (-1, 1):
                bolt(s, "s431-root", a, s43_r(z + d * 0.028) - 0.009, z + d * 0.028, 0.01, 0.017, n=6)
        plate(s, "s431-rim", 0, r, z, 0.081, 0.102, 0.015, 0.006)
    for dx in (-1, 1):
        brace(
            s,
            "b18-weld",
            radial(0, s43_r(20.34), 20.34, dx * 0.122),
            radial(0, s43_r(20.558), 20.558, dx * 0.122),
            0.016,
            0.018,
            b=0.003,
        )
    b18_repeat(s, parent, "s431-lap-stitches", 20, pi / 40)
    s = skin()
    path = [radial(0, s43_r(h) + 0.001, h) for h in circle(10.013, 23.541, 99)]
    tube(s, "tt14-hem", path, 0.009, 8)
    b18_repeat(s, parent, "s431-gore-joins", 20, pi / 20)
    s = skin()
    for a in (-1.172, 1.635):
        for h in (15.214, 18.669):
            r = s43_r(h)
            plate(s, "b18-milled", a, r, h, 0.202, 0.168, 0.042, 0.008)
            for dx in (-0.051, 0.051):
                brace(
                    s,
                    "b18-iris",
                    radial(a, r, h - 0.087, dx),
                    radial(a, r + 0.273, h + 0.026, dx),
                    0.024,
                    0.039,
                    a,
                    0.004,
                )
                rod(s, "steel", radial(a, r, h + 0.061, dx), radial(a, r + 0.265, h + 0.04, dx), 0.014)
            axle(s, a, r + 0.256, h + 0.036, 0.16, 0.022)
    finish(s, "s431-side-tabs", parent)


def s43_attachment(parent):
    s = skin()
    turn(
        s,
        "s431-rim",
        [
            (s43_r(23.564), 23.564),
            (0.594, 23.591),
            (0.472, 23.639),
            (0.363, 23.661),
            (0.282, 23.7),
            (0.226, 23.757),
            (0.118, 23.813),
            (0, 23.828),
        ],
        124,
    )
    for h in (21.881, 23.495):
        r = s43_r(h)
        turn(
            s,
            "b18-doubler",
            [
                (r - 0.078, h - 0.058),
                (r + 0.079, h - 0.058),
                (r + 0.083, h - 0.034),
                (r + 0.083, h + 0.051),
                (r + 0.069, h + 0.064),
                (r - 0.087, h + 0.064),
            ],
            184,
            smooth=False,
        )
        ring(s, "s431-root", r + 0.078, h - 0.016, 0.018, 162)
        for i in range(60):
            a = i * tau / 60
            drum(s, "b18-side", 0.014, h + 0.061, h + 0.093, 6, radial(a, r + 0.039, 0))
    finish(s, "s431-crown", parent)
    s = skin()
    for d in (-1, 1):
        strip = []
        for z in circle(21.861, 23.644, 22):
            r = s43_r(z) + 0.097
            if z > 23.495:
                r = max(0.661, r)
            strip.append(
                [
                    (0.136 * d, -r + 0.014, z),
                    (0.139 * d, -r - 0.078, z),
                    (0.093 * d, -r - 0.074, z),
                    (0.087 * d, -r + 0.023, z),
                ][::-d]
            )
        loft(s, "s431-plate", strip, smooth=False, caps=True)
        plate(s, "b18-iris", 0, 0.636, 23.681, 0.071, 0.182, 0.193, 0.021, d * 0.088)
    brace(s, "s431-root", (0, -1.627, 21.818), (0, -0.684, 23.676), 0.239, 0.11)
    axle(s, 0, 0.632, 23.726, 0.198, 0.048, "test-grey")
    for z, r in ((21.911, 1.597), (22.045, 1.528), (23.467, 0.744)):
        for x in (-0.081, 0.081):
            bolt(s, "s431-rim", 0, r, z, 0.022, 0.112, x, n=10)
    # Eye below the lower strap, bored along the tangent.
    plate(s, "b18-iris", 0, 1.675, 21.802, 0.23, 0.128, 0.213, 0.018)
    for d in (-1, 1):
        brace(s, "s431-rim", (0.06 * d, -1.669, 21.862), (0.057 * d, -1.846, 21.609), 0.045, 0.078)
    path = [
        (0.108, -0.071),
        (0.123, -0.066),
        (0.129, -0.041),
        (0.129, 0.041),
        (0.123, 0.066),
        (0.108, 0.071),
        (0.056, 0.071),
        (0.048, 0.064),
        (0.048, -0.064),
        (0.056, -0.071),
        (0.108, -0.071),
    ]
    rows = [[(x, -1.846 + r * cos(a), 21.61 + r * sin(a)) for a in circle(0, tau, 44)[:-1]] for r, x in path]
    loft(s, "s431-bright", rows)
    b18_repeat(s, parent, "s431-nose-straps", 3, -0.084)
