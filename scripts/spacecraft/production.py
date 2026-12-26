"""Flight 16 production-site skyline. Dimensions in metres.

Keep the three high halls, Starfactory and the parking structure separate.
Local +X follows the road towards the launch site, +Y into the site. The
two long openings are clear through the facade, with folding curtains.
"""

from math import acos

finishes.update(
    {
        "ps-gunmetal": ("383841", 0.301, 0.492),
        "ps-teal": ("343a42", 0.278, 0.492),
        "ps-coal": ("20232b", 0.33, 0.436),
        "ps-lip": ("57565e", 0.316, 0.537),
        "ps-vinyl": ("494951", 0.112, 0.626),
        "ps-glass": ("344852", 0.663, 0.162),
        "ps-sky": ("586971", 0.626, 0.212),
        "ps-trim": ("80878a", 0.634, 0.367),
        "ps-tpo": ("cbcbc7", 0.063, 0.776),
        "ps-dust": ("b9b7b1", 0.073, 0.791),
        "ps-snow": ("e0e0da", 0.079, 0.734),
        "ps-raw": ("88827d", 0.038, 0.717),
        "ps-apron": ("aaa49b", 0.014, 0.798),
        "ps-grey": ("76756e", 0.003, 0.848),
        "ps-stroke": ("ede8dc", 0.013, 0.648),
        "ps-black": ("17191e", 0.179, 0.615),
        "ps-chrome": ("9f9990", 0.852, 0.268),
        "ps-fan": ("586066", 0.694, 0.359),
        "ps-blue": ("274362", 0.434, 0.421),
        "ps-steel": ("64656c", 0.684, 0.339),
        "ps-girder": ("bebdb6", 0.43, 0.409),
        "ps-motor": ("435468", 0.432, 0.415),
        "ps-rust": ("99583d", 0.295, 0.542),
        "ps-signal": ("bd6945", 0.204, 0.442),
        "ps-tyre": ("232326", 0.026, 0.752),
        "ps-ivory": ("c9c8c1", 0.226, 0.563),
        "ps-window": ("293e49", 0.65, 0.203),
        "ps-hazard": ("d19934", 0.266, 0.411),
        "ps-linen": ("d3c7b3", 0.007, 0.856),
    }
)

PS_HEIGHT = 116
PS_FLOOR = 0.16
PS_GIGA = (-146, -96, PS_FLOOR)
PS_GATE = 17.72


def ps_repeat(s, root, label, poses):
    # These masters have no descendants. Give every repeat a meaningful
    # editable object name without scanning Blender's full child list.
    first = None
    for i, (pt, az) in enumerate(poses):
        name = f"{label}-{i + 1:03d}"
        if first is None:
            first = finish(s, name, root, pt, az)
        else:
            node(name, root, pt, az, data=first.data)
    return first


def ps_span(s, mat, x0, x1, y0, y1, z0, z1):
    box(s, mat, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), (x1 - x0, y1 - y0, z1 - z0))


def ps_window(s, x, y, z, length, height, angle=0, spacing=1.495):
    # Low-E units have individual gaskets and a projecting sill.
    count = max(2, round(length / spacing))
    pitch = length / count

    def piece(u, v, w, a, b, c, key):
        box(
            s,
            key,
            (x + cos(angle) * u - sin(angle) * v, y + sin(angle) * u + cos(angle) * v, z + w),
            (a, b, c),
            angle,
        )

    piece(0, 0, 0, length, 0.156, height, "ps-glass")
    for i in range(count + 1):
        u = i * pitch - length / 2
        piece(u, -0.081, 0, 0.062, 0.084, height + 0.038, "ps-steel")
        if i < count and (i * 17 + 3) % 11 < 4:
            piece(u + pitch / 2, -0.079, 0, pitch - 0.091, 0.022, height - 0.116, "ps-sky")
    for d in (-1, 1):
        piece(0, -0.097, height * 0.5 * d, length + 0.212, 0.346, 0.139, "ps-lip")


def ps_wall(s, left, right, y, top, bottom=0, angle=0, key="ps-gunmetal", pitch=2.54):
    """A local -Y elevation with recessed vertical seams."""
    span = right - left
    count = max(1, round(span / pitch))
    step = span / count

    def panel(c, d, z, w, t, h, mat):
        box(s, mat, (c * cos(angle) - d * sin(angle), c * sin(angle) + d * cos(angle), z), (w, t, h), angle)

    center = (left + right) / 2
    h = (top + bottom) * 0.5
    panel(center, y + 0.194, h, span, 0.373, top - bottom, key)
    for i in range(1, count):
        u = left + i * step
        panel(u, y + 0.003, h, 0.035, 0.036, top - bottom, "ps-coal")
        if i % 4 == 1:
            panel(u + 0.052, y - 0.016, h, 0.061, 0.068, top - bottom, "ps-lip")
    for i in range(1, int(top / 14.1) + 1):
        level = i * 14.1
        if bottom + 0.249 < level < top - 0.101:
            panel(center, y - 0.026, level, span, 0.079, 0.07, "ps-lip")


def ps_curtain(root, tag, x, y, width, lo, hi, count):
    # An even number of fabric leaves. A bottom lift brings adjacent
    # hinges together. Offsets in the GLB are Y-up, in parent space.
    pitch = (hi - lo) / count
    folded = 0.326
    depth = sqrt(pitch * pitch - folded * folded)
    gate = node(tag, root, (x, y, lo), leaves=count, opening=width, travel=(pitch - folded) * count)
    angle = acos(folded / pitch)
    s = skin()
    # A little convexity in the membrane catches light across the span.
    rows = []
    for i in range(9):
        z = pitch * i / 8
        dy = -0.043 * sin(pi * i / 8)
        rows.append([(-width / 2, dy, z), (width / 2, dy, z)])
    loft(s, "ps-vinyl", rows, closed=False)
    box(s, "ps-lip", (0, -0.047, 0.054), (width - 0.02, 0.118, 0.115), bevel=0.02)
    box(s, "ps-steel", (0, -0.091, 0.096), (width - 0.063, 0.047, 0.036))
    for d in (-1, 1):
        box(s, "ps-coal", ((width * 0.5 - 0.087) * d, 0.033, pitch / 2), (0.153, 0.124, pitch - 0.024))
        rod(
            s,
            "ps-steel",
            ((width / 2 - 0.281) * d, 0.014, 0.049),
            ((width / 2 + 0.052) * d, 0.014, 0.049),
            0.065,
            10,
        )
    for j in range(count):
        name = tag + f"-leaf-{j + 1:02d}"
        pos = (0, 0, j * pitch)
        if j == 0:
            first = part = finish(s, name, gate, pos)
        else:
            part = node(name, gate, pos, data=first.data)
        part["inspectionTurn"] = [angle if j % 2 else -angle, 0, 0]
        part["inspectionOffset"] = [0, (count - j) * (pitch - folded), -depth if j % 2 else 0]
    shoe = skin()
    box(shoe, "ps-coal", (0, -0.069, 0.115), (width, 0.273, 0.23))
    box(shoe, "ps-hazard", (0, -0.151, 0.206), (width - 0.19, 0.247, 0.072))
    finish(shoe, tag + "-shoe", gate, inspectionOffset=[0, count * (pitch - folded), 0])


def ps_gate_posts(root):
    s = skin()
    # Recessed trussed jambs, slider rail, stiffened end posts and headbox.
    for t in (-1, 1):
        x = t * (PS_GATE / 2 + 0.071)
        box(s, "ps-black", (x, -65.952, 46.1), (0.155, 2.047, 92.2))
        box(s, "ps-trim", (x - t * 0.084, -66.274, 46.1), (0.065, 0.252, 92.2))
        for r in (-66.783, -63.255):
            sb_line(s, "ps-girder", (x + t * 0.469, r, 0.12), (x + t * 0.469, r, 95.76), 0.561, 0.468, True)
        for i in range(12):
            a = x + t * 0.375
            z = 0.452 + 7.74 * i
            sb_line(s, "ps-fan", (a, -66.717, z), (a, -63.233, z), 0.256, 0.249)
            sb_line(s, "ps-steel", (a, -66.719, z), (a, -63.233, z + 7.74), 0.268, 0.226)
            box(s, "ps-raw", (a, -65.008, z), (0.154, 0.157, 0.677))
        for i in range(16):
            z = 1.257 + 5.511 * i
            box(s, "ps-trim", (x, -66.853, z), (0.285, 0.25, 0.581), bevel=0.018)
            for dh in (-0.162, 0.162):
                rod(s, "ps-coal", (x, -67.013, z + dh), (x, -66.868, z + dh), 0.041, 6)
    box(s, "ps-steel", (0, -65.137, 92.44), (PS_GATE + 0.294, 3.611, 1.22))
    ps_repeat(s, root, "ps-giga-jamb", [((t * 25.795, 0, 0), 0) for t in (-1, 1)])
    for i, t in enumerate((-1, 1)):
        ps_curtain(root, f"ps-giga-door-{i + 1}", t * 25.795, -66.149, PS_GATE, 0.082, 92.05, 40)


def ps_gigabay(root):
    fac = node("ps-gigabay", root, width=111.6, depth=133.8, roof=PS_HEIGHT, portals=2)
    s = skin()
    w, d = 55.8, 66.9
    ps_span(s, "ps-raw", -w, w, -d, d, 0, 0.075)
    for a, b in ((-w, -34.73), (-16.86, 16.86), (34.73, w)):
        ps_wall(s, a, b, -d, 92.392)
        box(s, "ps-coal", ((a + b) / 2, -66.745, 0.565), (b - a, 0.459, 1.129))
    ps_wall(s, -w, w, -d, 99.72, 92.392)
    ps_wall(s, -w, w, -d, 115.55, 101.13)
    ps_wall(s, -w, w, -d, 115.56, 0, pi)
    ps_wall(s, -d, d, -w, 115.56, 0, -pi / 2)
    # Clerestory and elevated cable race at the Starfactory end.
    ps_wall(s, -d, d, -w, 99.72, 15.31, pi / 2)
    ps_wall(s, -d, d, -w, 107.63, 101.13, pi / 2)
    ps_wall(s, -d, d, -w, 115.55, 110.83, pi / 2)
    ps_wall(s, -d, d, -w, 15.31, 0, pi / 2, "ps-teal")
    for x, y, span, ang in [(0, -66.785, 111.51, 0), (55.675, 0, 133.763, pi / 2)]:
        ps_window(s, x, y, 100.425, span, 1.4, ang, 3.67)
    ps_window(s, 55.683, 0, 109.248, 133.65, 3.24, pi / 2, 3.38)
    for t in (-1, 1):
        for k in (-1, 1):
            box(s, "ps-coal", (55.71 * t, 66.846 * k, 57.87), (0.46, 0.394, 115.74))
        box(s, "ps-gunmetal", (55.673 * t, 0, 115.652), (0.313, 133.81, 0.63))
        box(s, "ps-trim", (55.666 * t, 0, 115.974), (0.391, 133.863, 0.052))
        box(s, "ps-gunmetal", (0, 66.755 * t, 115.659), (111.517, 0.31, 0.622))
        box(s, "ps-trim", (0, 66.762 * t, 115.971), (111.666, 0.371, 0.058))
    for t in (-1, 1):
        for k in range(10):
            x = t * 25.795 + (-4.5 + k) * 1.423
            box(s, "ps-lip", (x, -66.911, 92.245), (0.11, 0.16, 0.36))
    finish(s, "ps-giga-shell", fac)
    ps_gate_posts(fac)
    ps_roof(fac)
    ps_giga_frame(fac)


def ps_fan_unit():
    s = skin()
    box(s, "ps-fan", (0, 0, 0.278), (2.838, 2.964, 0.556), bevel=0.075)
    box(s, "ps-trim", (0, 0, 0.596), (2.954, 2.985, 0.143), bevel=0.051)
    drum(s, "ps-black", 1.29, 0.658, 0.71, 24)
    ring(s, "ps-steel", 1.281, 0.75, 0.088, 32, 6)
    for i in range(7):
        a = i * tau / 7
        pts = []
        for f in (0, 0.5, 1):
            b = a + 0.52 * f
            pts.append([radial(b + g, 0.212 + 0.943 * f, 0.799 + 0.11 * g) for g in (-0.228, 0.23)])
        loft(s, "ps-fan", pts, closed=False)
    drum(s, "sb-cap", 0.276, 0.691, 0.884, 16, bevel=0.025)
    for t in (-1, 0, 1):
        box(s, "ps-steel", (t * 0.584, 0, 0.928), (0.054, 2.596, 0.06))
    for i in range(8):
        y = (i - 3.5) * 0.324
        width = 2 * sqrt(1.24**2 - y**2)
        box(s, "ps-girder", (0, y, 0.969), (width, 0.045, 0.046))
    return s


def ps_roof(fac):
    roof = node("ps-giga-roof", fac, hideOnInspection=True)
    s = skin()
    h = 115.322
    # Two recessed plant yards on the flat membrane. Close the floor
    # below the plant but leave the cooling banks exposed.
    for i, (a, b, c, d) in enumerate(
        [
            (-55.64, -23.635, -66.782, 66.782),
            (23.635, 55.64, -66.782, 66.782),
            (-23.635, 23.635, -66.782, -19.749),
            (-23.635, 23.635, -3.288, 0.41),
            (-23.635, 23.635, 17.501, 66.782),
        ]
    ):
        ps_span(s, "ps-tpo" if i != 3 else "ps-dust", a, b, c, d, h - 0.49, h)
        count = max(1, round((b - a) / 3.27))
        for j in range(1, count):
            box(s, "ps-dust", (a + (b - a) * j / count, (c + d) * 0.5, h + 0.034), (0.064, d - c, 0.068))
    for x, y in ((-37.56, -39.4), (-37.56, 18.824), (38.52, -29.86)):
        box(s, "ps-dust", (x, y, h + 0.031), (22.86, 14.072, 0.052))
        for i in range(9):
            box(s, "ps-ivory", (x + (i - 4) * 2.526, y, h + 0.095), (0.079, 13.951, 0.071))
    poses = []
    for cy in (-11.519, 8.957):
        box(s, "ps-raw", (0, cy, h - 2.772), (47.33, 17.45, 0.286))
        for t in (-1, 1):
            box(s, "ps-ivory", (23.612 * t, cy, h - 1.126), (0.287, 17.491, 3.131))
            box(s, "ps-ivory", (0, cy + 8.536 * t, h - 1.126), (47.349, 0.25, 3.165))
        for t in range(4):
            x = (t - 1.5) * 8.575
            for i in range(5):
                poses.append(((x, cy + (i - 2) * 3.111, h - 2.63), 0))
            for v in (-1, 1):
                box(s, "ps-blue", (x + 1.52 * v, cy, h - 1.962), (0.14, 15.75, 1.447))
                pipe(
                    s,
                    "ps-steel",
                    [
                        (x + 1.841 * v, cy - 8.33, h - 2.234),
                        (x + 1.841 * v, cy - 8.19, h - 1.38),
                        (x + 1.841 * v, cy + 6.963, h - 1.38),
                        (x + 1.841 * v, cy + 7.112, h - 2.564),
                    ],
                    0.12,
                    10,
                )
        for k in (-1, 1):
            sb_guard(s, (-23.47, cy + 8.17 * k, h - 2.59), (23.46, cy + 8.17 * k, h - 2.59), 2.5)
            sb_guard(s, (22.629 * k, cy - 8.25, h - 2.59), (22.629 * k, cy + 8.25, h - 2.59), 2.43)
    for j in range(6):
        x = -47 + j * 18.68
        for d in (-1, 1):
            box(s, "ps-raw", (x, 61.53 * d, h + 0.167), (7.62, 5.988, 0.331))
            box(s, "ps-steel", (x, 61.53 * d, h + 0.432), (7.66, 6.063, 0.19))
            for k in range(6):
                box(s, "ps-lip", (x + (k - 2.5) * 1.164, 61.53 * d, h + 0.54), (0.998, 5.94, 0.037))
    finish(s, "ps-giga-membrane", roof)
    ps_repeat(ps_fan_unit(), roof, "ps-condenser", poses)


def ps_giga_frame(root):
    s = skin()
    # Repeating side frames, each with eight paired gallery decks.
    for x in (-12.98, 12.98):
        sb_line(s, "ps-girder", (x, 0, 0.129), (x, 0, 111), 0.992, 1.26, True)
        box(s, "ps-steel", (x, 0, 0.514), (1.636, 1.851, 0.946))
        for z in (9.11, 20.32, 31.53, 42.74, 53.95, 65.16, 76.37, 87.58):
            d = -1 if x > 0 else 1
            sb_line(s, "ps-steel", (x, 0, z - 4.65), (x - 5.75 * d, 0, z), 0.363, 0.487, True)
            sb_line(s, "ps-girder", (x, 0, z), (x - 6.17 * d, 0, z), 0.378, 0.612, True)
            sb_line(s, "ps-steel", (x - 5.42 * d, -7.402, z), (x - 5.42 * d, 7.402, z), 0.236, 0.389)
            box(s, "ps-ivory", (x - 3.042 * d, 0, z + 0.418), (5.981, 14.815, 0.286))
            sb_guard(
                s,
                (x - 0.99 * d, -7.344, z + 0.53),
                (x - 0.99 * d, 7.344, z + 0.53),
                1.867,
                1.058,
                "ps-hazard",
            )
    for z in (105.575, 111.304):
        sb_line(s, "ps-girder", (-13.275, 0, z), (13.275, 0, z), 0.571, 0.778, True)
    for j in range(6):
        x = (j - 3) * 4.326
        sb_line(s, "ps-girder", (x, 0, 105.61), (x + 4.326, 0, 111.18), 0.382, 0.36)
    ps_repeat(
        s,
        root,
        "ps-bay-frame",
        [
            ((x, y, 0), 0)
            for x in (-25.795, 25.795)
            for y in [-50, -35.18, -20.36, -5.54, 9.28, 24.1, 38.92, 53.74]
        ],
    )
    s = skin()
    for t in (-1, 1):
        for v in (-1, 1):
            box(s, "ps-steel", (t * 25.795 + 13.01 * v, 0, 93.069), (1.391, 129.385, 2.391))
            box(s, "sb-rail", (t * 25.795 + 13.01 * v, 0, 94.414), (0.224, 129.35, 0.302))
        for x in (-3.68, -2.216, 2.216, 3.68):
            box(s, "ps-stroke", (25.795 * t + x, 0, 0.088), (0.135, 132.147, 0.019))
        for i in range(17):
            box(s, "ps-hazard", (25.795 * t, -62.701 + i * 7.612, 0.088), (0.217, 3.14, 0.019))
    finish(s, "ps-giga-runways", root)
    s = skin()
    for d in (-1, 1):
        box(s, "ps-rust", (0, 1.739 * d, 1.874), (28.99, 1.469, 3.441), bevel=0.075)
        box(s, "ps-hazard", (0, 2.483 * d, 2.984), (28.971, 0.054, 0.354))
        box(s, "ps-lip", (0, 1.73 * d, 3.645), (29.172, 1.569, 0.245))
        sb_guard(s, (-14.213, 2.399 * d, 3.722), (14.213, 2.399 * d, 3.722), 2.134, 1.011, "ps-hazard")
        box(s, "ps-girder", (13.036 * d, 0, 0.573), (1.836, 9.112, 0.95))
        for p in (-1, 1):
            rod(
                s,
                "ps-black",
                (13.036 * d - 0.281, p * 3.298, 0.322),
                (13.036 * d + 0.281, p * 3.298, 0.322),
                0.314,
                16,
            )
            box(s, "ps-blue", (p * 2.639, 1.31 * d, 4.636), (1.71, 1.78, 1.784), bevel=0.042)
            rod(s, "ps-steel", (-1.893, 1.31 * d, 4.709), (1.893, 1.31 * d, 4.709), 0.799, 24)
        for t in (-1, 1):
            for k in (-1, 0, 1):
                x = t * 1.339 + 0.237 * k
                rod(s, "ps-chrome", (x, d * 0.741, 4.51), (x, d * 0.741, -12.156), 0.046, 8)
    box(s, "ps-hazard", (0, 0, -12.332), (4.864, 2.297, 1.134), bevel=0.145)
    for t in (-1, 1):
        hook = [
            (t * 1.278, 0, -12.37),
            (t * 1.278, 0, -13.767),
            (t * 0.951, 0, -14.194),
            (t * 0.518, 0, -14.022),
            (t * 0.498, 0, -13.517),
        ]
        pipe(s, "ps-steel", hook, 0.16)
    ps_repeat(s, root, "ps-bridge-crane", [((-25.795, -28.178, 94.563), 0), ((25.795, 5.255, 94.563), 0)])


def ps_braces():
    # Linked exterior triangular trusses on both sides of each Mega Bay.
    s = skin()
    for x in (0, 2.69):
        sb_line(s, "ps-lip", (x, 0, 0.295), (x, 0, 78.824), 0.325, 0.516, True)
    for i in range(10):
        z = 0.508 + 7.708 * i
        sb_line(s, "ps-lip", (0, 0, z), (2.69, 0, z), 0.327, 0.376)
        sb_line(s, "ps-steel", (0.046, 0, z), (2.69, 0, z + 7.708), 0.207, 0.233)
        for x in (0.128, 2.546):
            box(s, "ps-lip", (x, 0, z + 0.174), (0.872, 0.147, 0.816))
            for k in (-1, 1):
                rod(
                    s,
                    "ps-trim",
                    (x + k * 0.28, -0.119, z + 0.183),
                    (x + k * 0.28, 0.148, z + 0.183),
                    0.041,
                    6,
                )
    return s


def ps_mega(root, prefix, at, angle):
    # 56 m clear front with a central curtain and a glazed attic storey.
    hall = node(prefix, root, at, angle, opening=13.6)
    s = skin()
    ps_span(s, "ps-raw", -27.7, 27.7, -20.052, 20.052, 0, 0.085)
    ps_wall(s, -27.7, 27.7, -20.21, 80.97, 0, pi, "ps-vinyl")
    for d in (-1, 1):
        ps_wall(s, -20.21, 20.21, -27.748, 80.97, 0, d * pi / 2, "ps-vinyl")
        a, b = (-27.7, -6.883) if d < 0 else (6.883, 27.7)
        ps_wall(s, a, b, -20.24, 78.098, 0, 0, "ps-vinyl")
        for y in (-20.243, 20.243):
            box(s, "ps-coal", (27.683 * d, y, 40.41), (0.479, 0.477, 80.82))
        for x in (6.946, 25.928):
            sb_line(s, "ps-lip", (x * d, -20.497, 0.086), (x * d, -20.497, 78.2), 0.456, 0.642, True)
    ps_wall(s, -27.7, 27.7, -20.25, 80.97, 78.098, 0, "ps-vinyl")
    for i in range(4):
        angle = i * pi / 2
        span = 55.6 if i % 2 == 0 else 40.53
        radius = 20.21 if i % 2 == 0 else 27.71
        x, y, z = radial(angle, radius - 0.234, 83.002)
        ps_window(s, x, y, z, span, 4.149, angle, 1.817)
        ps_wall(s, -span / 2, span / 2, -radius, 89.38, 85.086, angle, "ps-vinyl")
    box(s, "ps-dust", (0, 0, 89.431), (55.702, 40.528, 0.434))
    for d in (-1, 1):
        box(s, "ps-trim", (d * 9.319, 0, 89.693), (0.176, 40.589, 0.098))
        box(s, "ps-lip", (d * 27.756, 0, 89.677), (0.17, 40.482, 0.327))
        box(s, "ps-lip", (0, d * 20.213, 89.673), (55.673, 0.157, 0.311))
        for i in range(14):
            box(s, "ps-raw", (d * (i + 0.5) * 1.92, 0, 89.671), (0.069, 40.416, 0.071))
        if prefix == "ps-megabay-2":
            box(s, "ps-trim", (d * 24.562, -17.976, 90.062), (3.126, 2.58, 0.875), bevel=0.084)
            for j in range(4):
                box(s, "ps-coal", (d * 24.562, -19.265, 89.864 + 0.129 * j), (2.566, 0.041, 0.056))
    finish(s, prefix + "-envelope", hall)
    ps_repeat(
        ps_braces(),
        hall,
        prefix + "-spine",
        [
            ((27.787 * d, y, 0), (pi if d < 0 else 0))
            for d in (-1, 1)
            for y in (-20.075, -10.029, 0, 10.029, 20.075)
        ],
    )
    s = skin()
    span = 20.693
    box(s, "ps-steel", (0, -2.16, 0), (span, 0.278, 0.414))
    for j in range(5):
        x = -span * 0.5 + span * j / 4
        sb_line(s, "ps-lip", (x, -0.11, 0), (x, -2.16, 0), 0.157, 0.163)
        if j == 4:
            continue
        for d in (-1, 1):
            sb_line(
                s,
                "ps-lip",
                (x + span / 8, -2.16, 0),
                (x + span / 8 + d * span / 8, -0.13, 1.092),
                0.139,
                0.183,
            )
        box(s, "ps-trim", (x, -2.168, 0.083), (0.384, 0.32, 0.456))
    ps_repeat(
        s,
        hall,
        prefix + "-outrigger",
        [((d * 17.427, -20.21, 5.053 + j * 7.668), 0) for d in (-1, 1) for j in range(10)],
    )
    # The other elevations carry full-width truss chords.
    s = skin()
    for i in range(5):
        yy = (i - 2) * 10.06
        for d in (-1, 1):
            x = d * 30.47
            box(s, "ps-steel", (x, yy, 0), (0.274, 0.244, 0.611))
            if i == 4:
                continue
            box(s, "ps-steel", (x, yy + 5.03, 0), (0.337, 10.06, 0.35))
            for k in range(4):
                sb_line(
                    s,
                    "ps-trim",
                    (x, yy + k * 2.515, 0),
                    (d * 27.925, yy + (k + 0.5) * 2.515, 1.813),
                    0.149,
                    0.167,
                )
    box(s, "ps-lip", (0, 22.3, 0), (55.498, 0.427, 0.496))
    for j in range(10):
        for k in (-1, 1):
            sb_line(
                s,
                "ps-steel",
                ((j - 4.5) * 5.54, 22.32, 0),
                ((j - 4.5) * 5.54 + k * 2.766, 20.193, 1.613),
                0.139,
                0.157,
            )
    ps_repeat(s, hall, prefix + "-truss", [((0, 0, 3.652 + 7.707 * i), 0) for i in range(10)])
    s = skin()
    for d in (-1, 1):
        for t in (-1, 1):
            x = d * 9.372
            sb_line(s, "ps-girder", (x, 13.918 * t, 0.22), (x, 13.918 * t, 80.2), 0.84, 0.769, True)
            for z in range(7, 76, 10):
                box(s, "ps-raw", (15.487 * d, 13.963 * t, z), (13.158, 8.442, 0.711))
                box(s, "sb-yellow", (8.964 * d, 13.963 * t, z + 0.809), (0.087, 8.532, 0.109))
    for d in (-1, 1):
        box(s, "ps-hazard", (0, 2.613 * d, 76.019), (52.771, 1.17, 2.817))
    finish(s, prefix + "-platforms", hall)
    ps_curtain(hall, prefix + "-door", 0, -19.488, 13.596, 0.099, 77.988, 34)


def ps_duct(root):
    # Elevated transfer bridge from the Gigabay to Starfactory.
    s = skin()
    for z in (9.838, 12.083):
        for y in (-1.34, 1.34):
            sb_line(s, "ps-girder", (55.724, y, z), (69.594, y, z), 0.204, 0.315, True)
        box(s, "ps-ivory", (62.576, 0, z), (13.972, 2.877, 0.143))
    for y in (-1.34, 1.34):
        for j in range(6):
            x = 55.941 + 2.228 * j
            sb_line(s, "ps-girder", (x, y, 9.931), (x + 2.228, y, 12.07), 0.185, 0.216)
            sb_line(s, "ps-girder", (x, y, 12.07), (x + 2.228, y, 9.931), 0.191, 0.222)
    for d in (-1, 1):
        box(s, "ps-girder", (62.61, 0.997 * d, 10.311), (13.97, 0.289, 0.353))
    ps_repeat(s, root, "ps-link", [((0, y, 0), 0) for y in (17.993, 42.824)])


def ps_offices(fac):
    # Eastern face visible behind S43 during its last night move.
    # This shallow visible zone belongs to the low Starfactory block.
    finishes.update(
        {
            "ps-led": ("b9d6ff", 0.055, 0.341),
            "ps-warm": ("eddcba", 0.007, 0.458),
            "ps-glazing": ("284454", 0.327, 0.197),
            "ps-reveal": ("343b45", 0.282, 0.703),
            "ps-leaf": ("58623d", 0.009, 0.841),
            "ps-bright": ("818053", 0.011, 0.786),
            "ps-timber": ("7f6950", 0.001, 0.761),
        }
    )
    for name, power in (("ps-led", 3.21), ("ps-warm", 0.499)):
        mat = material(name)
        sh = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        sh.inputs["Emission Color"].default_value = mat.diffuse_color
        sh.inputs["Emission Strength"].default_value = power
    m = material("ps-glazing")
    m.diffuse_color = (*m.diffuse_color[:3], 0.575)
    m.surface_render_method = "DITHERED"
    next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Alpha"].default_value = 0.575
    front = node("ps-office", fac, (323.976, 0, 0), pi / 2, floors=5)
    s = skin()
    # Five slab edges behind the glass, an open lobby at the base.
    height = 24.125
    w = 84.576
    box(s, "ps-reveal", (w * 0.5, 6.702, height * 0.5), (w, 0.329, height))
    for i in range(6):
        z = i * 4.773 + 0.178
        box(s, "ps-raw", (w * 0.5, 3.403, z), (w, 6.768, 0.337))
        box(s, "ps-coal", (w * 0.5, 0.361, z), (w, 0.788, 0.519))
        box(s, "ps-teal", (w * 0.5, 0.322, z + 0.369), (w, 0.776, 0.277))
        if i > 0:
            for j in range(19):
                if ((3 * j + 13 * i) % 11) != 0:
                    box(s, "ps-warm", (2.449 + j * 4.341, 3.228, z - 0.277), (3.231, 0.236, 0.128))
    for i in range(11):
        x = 0.507 + i * 8.377
        box(s, "ps-lip", (x, 0.847, 12.091), (0.363, 0.548, 24.182))
        box(s, "ps-fan", (x, 5.478, 12.091), (0.42, 0.42, 24.182))
        for j in range(1, 6):
            box(s, "ps-steel", (x, 3.393, 4.775 * j - 0.239), (0.264, 6.655, 0.525))
    for i in range(46):
        x = w * i / 45
        box(s, "ps-coal", (x, -0.076, 12.041), (0.147, 0.262, 24.054))
        for j in range(1, 5):
            box(s, "ps-lip", (x, -0.062, 4.768 * j), (0.185, 0.497, 0.416))
    for x in (0, w):
        box(s, "ps-gunmetal", (x, 3.546, 12.007), (0.299, 7.286, 24.013))
    for j in range(5):
        box(s, "ps-coal", (w / 2, -0.121, 3.47 + j * 4.764), (w, 0.172, 0.096))
    box(s, "ps-gunmetal", (w * 0.5, -0.136, 24.469), (w + 0.151, 0.438, 0.917))
    finish(s, "ps-office-frame", front)
    curtain = skin()
    # One surface per glazing run avoids double reflections and sorting.
    curtain["v"].extend(((0, -0.032, 0.187), (w, -0.032, 0.187), (w, -0.032, 23.947), (0, -0.032, 23.947)))
    face(curtain, "ps-glazing", [0, 1, 2, 3])
    finish(curtain, "ps-office-curtain", front)
    s = skin()
    for k in (-1, 1):
        box(s, "ps-steel", (k * 1.28, 0, 0.432), (0.118, 1.094, 0.864))
        box(s, "ps-coal", (k * 0.694, 0.335, 1.367), (1.131, 0.192, 0.732), bevel=0.037)
        box(s, "ps-glass", (k * 0.694, 0.232, 1.368), (1.051, 0.022, 0.646))
        box(s, "ps-steel", (k * 0.694, 0.383, 1.087), (0.074, 0.135, 0.422))
    box(s, "ps-ivory", (0, 0, 0.838), (2.799, 1.113, 0.123))
    box(s, "ps-teal", (0, -0.816, 0.517), (0.617, 0.627, 0.157), bevel=0.047)
    box(s, "ps-teal", (0, -1.103, 0.937), (0.654, 0.128, 0.914), bevel=0.044)
    rod(s, "ps-fan", (0, -0.825, 0.058), (0, -0.825, 0.464), 0.097, 10)
    ps_repeat(
        s,
        front,
        "ps-station",
        [
            ((2.397 + 3.312 * j, 3.574, 4.773 * i + 0.365), 0)
            for i in (1, 2, 3)
            for j in range(25)
            if (j + i) % 9
        ],
    )
    s = skin()
    for path in sweep:
        pts = [(63.272 + 9.519 * (x - 0.77), -0.512, 14.735 + 5.281 * (z - 0.63)) for x, z in path]
        loft(s, "ps-trim", [[(x, y + 0.268, z) for x, y, z in pts], pts], smooth=False, caps=True)
        for a, b in zip(pts, pts[1:] + pts[:1]):
            rod(s, "ps-led", a, b, 0.112, 10)
    finish(s, "ps-office-sweep", front)
    s = skin()
    for j in range(7):
        x = 5.996 + 11.851 * j
        box(s, "ps-raw", (x, -2.053, 0.127), (4.101, 3.864, 0.239))
        for d in (-1, 1):
            box(s, "ps-steel", (x + d * 1.172, -1.102, 0.489), (0.332, 0.397, 0.588))
            box(s, "ps-warm", (x + d * 1.172, -1.132, 0.794), (0.319, 0.377, 0.033))
    # Main entrance canopy and the gap between the roof and its return.
    box(s, "ps-trim", (78.739, -2.922, 4.914), (9.243, 5.796, 0.352))
    for d in (-1, 1):
        box(s, "ps-trim", (78.738 + 4.311 * d, -5.114, 2.471), (0.183, 0.194, 4.881))
    for p in ((73.947, -5.887, 4.91), (83.528, -5.887, 4.91)):
        sb_line(s, "ps-led", (p[0], 0.03, p[2]), p, 0.108, 0.149)
    box(s, "ps-led", (78.737, -5.887, 4.91), (9.755, 0.115, 0.153))
    finish(s, "ps-foyer", front)
    palm = skin()
    drum(palm, "ps-raw", 0.984, 0.04, 0.277, 18, bevel=0.05)
    turn(palm, "ps-timber", [(0.318, 0.263), (0.174, 1.729), (0.188, 4.815), (0.267, 5.187)], 12)
    for i in range(26):
        ring(palm, "ps-timber", 0.241 if i < 5 else 0.188, 0.464 + i * 0.174, 0.029, 10, 5)
    for i in range(27):
        a = 2.399 * i
        drop = 0.814 + 1.792 * (i % 7) / 6
        length = 1.643 + 0.554 * sin(i * 5.477)

        def along(f, side=0):
            return radial(
                a, length * f, 5.098 + 3.831 * f - drop * f * f - 0.928 * f - abs(side) * 0.459, side
            )

        for j in range(9):
            rod(palm, "ps-leaf", along(j / 9), along((j + 1) / 9), 0.026, 5)
        for j in range(16):
            f = 0.129 + j * 0.052
            b = 0.443 * sqrt(1 - f * f)
            inds = len(palm["v"])
            palm["v"].extend([along(f), along(f + 0.049), along(f + 0.102, b), along(f + 0.102, -b)])
            for idx in ((0, 1, 2), (1, 0, 3)):
                face(palm, "ps-leaf" if i % 4 else "ps-bright", [inds + k for k in idx], True)
    ps_repeat(
        palm,
        front,
        "ps-palm",
        [((x, y, 0), x % 3) for x in (55.345, 60.55, 65.75, 70.892, 77.442, 82.5) for y in (-7.8, -13.19)],
    )


def ps_starfactory(root):
    # The low, white roof is stepped down behind the dark front passage.
    fac = node("ps-starfactory", root, (69.42, -63.78, 0))
    s = skin()
    ps_offices(fac)
    ps_span(s, "ps-ivory", 0.075, 317.16, 0.13, 296.87, 0, 23.6)
    ps_span(s, "ps-ivory", 317.16, 323.925, 84.678, 296.87, 0, 23.6)
    ps_span(s, "ps-gunmetal", 0.009, 317.16, -0.01, 38.136, 0, 24.17)
    box(s, "ps-tpo", (162, 18.977, 24.27), (324.117, 38.349, 0.198))
    for d in (-1, 1):
        box(s, "ps-lip", (162 + d * 161.85, 18.948, 24.652), (0.318, 38.881, 0.916))
    box(s, "ps-lip", (162, -0.093, 24.696), (324.273, 0.282, 1.02))
    # Ground-level office glazing and a narrow band below the fascia.
    ps_window(s, 162, -0.202, 3.499, 322.827, 6.542, 0, 1.78)
    box(s, "ps-coal", (162, -0.22, 6.965), (324.266, 0.639, 0.492))
    box(s, "ps-snow", (162, 38.552, 24.91), (324.013, 0.446, 2.947))
    for i in range(56):
        x = 2.74 + i * 5.795
        sb_line(s, "ps-trim", (x, 38.84, 26.111), (x, 41.397, 23.667), 0.113, 0.136)
        box(s, "ps-lip", (x, -0.111, 15.815), (0.057, 0.15, 17.252))
        for d in (-1, 1):
            box(s, "ps-raw", (x + 1.889 * d, 18.854, 24.389), (0.039, 37.779, 0.053))
    finish(s, "ps-office-front", fac)
    s = skin()
    for j in range(9):
        start = j * 36
        # Narrow expansion joints run the entire depth of the roof.
        y = 38.854
        for i, span in enumerate((51.64, 51.64, 51.64, 51.64, 51.64)):
            key = "ps-dust" if i == 4 or i == 3 and j > 4 else "ps-snow" if j == 4 else "ps-tpo"
            box(s, key, (start + 18, y + span / 2, 23.73), (35.89, span - 0.121, 0.251))
            y += span
        for i in range(18):
            box(s, "ps-ivory", (start + 2 * i + 0.85, 167.579, 23.881), (0.075, 257.753, 0.058))
        box(s, "ps-raw", (start + 0.125, 167.865, 23.953), (0.227, 258.636, 0.264))
    for d in (-1, 1):
        x = 162 + d * 161.931
        box(s, "ps-ivory", (x, 167.884, 24.189), (0.164, 258.871, 0.753))
        box(s, "ps-lip", (x, 167.884, 24.556), (0.341, 259.093, 0.091))
        for k in range(24):
            y = 43.965 + k * 10.766
            if d == 1 and y < 86:
                continue
            box(s, "ps-trim", (x + d * 0.054, y, 12.348), (0.236, 0.177, 24.313))
            box(s, "ps-steel", (x + d * 0.24, y, 16.165), (0.41, 0.797, 0.156), tilt=0.16)
    box(s, "ps-ivory", (162, 296.963, 24.169), (324.212, 0.276, 0.718))
    finish(s, "ps-starfactory-roof", fac)
    # White rooftop units. Bank corners are linked masters.
    s = skin()
    box(s, "ps-trim", (0, 0, 0.174), (4.74, 2.684, 0.349))
    box(s, "ps-ivory", (0, 0, 1.034), (4.498, 2.453, 1.42), bevel=0.078)
    box(s, "ps-snow", (0, 0, 1.788), (4.574, 2.511, 0.106))
    for d in (-1, 1):
        drum(s, "ps-steel", 0.84, 1.84, 1.891, 16, (1.122 * d, 0, 0))
        drum(s, "ps-black", 0.72, 1.891, 1.913, 16, (1.122 * d, 0, 0))
        for j in range(7):
            y = (j - 3) * 0.181
            box(s, "ps-trim", (d * 1.122, y, 1.936), (2 * sqrt(0.744**2 - y * y), 0.043, 0.045))
        for j in range(9):
            box(s, "ps-steel", (0, d * 1.226, 0.604 + j * 0.099), (3.819, 0.083, 0.042))
        box(s, "ps-tpo", (d * 2.513, 0, 0.698), (0.672, 1.293, 1.094))
    spots = [
        ((x, y, z), 0)
        for x in [9.32 + 19.057 * k for k in range(17)]
        for y, z in ((9.111, 24.37), (30.78, 24.37))
    ]
    for i in range(9):
        for j in range(9):
            if i > 6 and j % 2 == 1:
                continue
            spots.append(((7.08 + j * 36, 52.56 + 28.894 * i, 23.854), pi / 2))
    ps_repeat(s, fac, "ps-package", spots)
    # Wide segmented delivery doors, louvers and loading canopies.
    s = skin()
    box(s, "ps-raw", (0, -0.123, 5.794), (12.355, 0.253, 11.589))
    for i in range(13):
        box(s, "ps-ivory", (0, -0.31, 0.477 + 0.873 * i), (12.196, 0.134, 0.838))
    for d in (-1, 1):
        box(s, "ps-lip", (6.225 * d, -0.223, 5.885), (0.269, 0.379, 11.77))
        drum(s, "sb-yellow", 0.173, 0.04, 1.286, 12, (d * 6.391, -0.978, 0), bevel=0.022)
        drum(s, "ps-black", 0.179, 0.782, 0.952, 12, (d * 6.391, -0.978, 0))
    box(s, "ps-trim", (0, -1.144, 11.986), (13.116, 2.283, 0.276))
    box(s, "ps-window", (0, -0.398, 4.452), (10.369, 0.135, 0.713))
    for i in range(9):
        box(s, "ps-trim", ((i - 4) * 1.197, -0.454, 4.462), (0.124, 0.17, 0.794))
    box(s, "ps-raw", (0, -3.695, 0.038), (13.211, 7.409, 0.076))
    ps_repeat(
        s,
        fac,
        "ps-shipping",
        [((x, 297.129, 0), pi) for x in [11.93 + k * 17.626 for k in range(18)]]
        + [((324.039, y, 0), pi / 2) for y in [56.457 + k * 22.647 for k in range(2, 11)]],
    )
    # Covered passenger entrance and bollards.
    s = skin()
    box(s, "ps-snow", (115, -4.413, 7.73), (41.531, 8.869, 0.591), bevel=0.085)
    for j in range(7):
        x = 96.885 + 6.034 * j
        box(s, "ps-trim", (x, -7.633, 3.826), (0.413, 0.398, 7.552))
        for t in (-1, 0, 1):
            drum(s, "ps-trim", 0.137, 0, 1.224, 10, (x + 1.987 * t, -9.752, 0))
    finish(s, "ps-arrivals", fac)


def ps_parking(root):
    garage = node("ps-parking", root, (-90.021, -3.88, 0))
    s = skin()
    for j in range(6):
        z = 0.225 + j * 3.175
        box(s, "ps-dust", (0, 0, z), (40.657, 124.641, 0.422))
        if j < 5:
            for d in (-1, 1):
                for k in range(3):
                    box(s, "ps-lip", (20.284 * d, 0, z + 0.49 + k * 0.431), (0.193, 124.473, 0.422))
                for k in range(15):
                    box(s, "ps-raw", (19.828 * d, 8.742 * (k - 7), z + 1.756), (0.994, 0.758, 3.05))
                box(s, "ps-gunmetal", (0, 62.218 * d, z + 0.925), (40.645, 0.418, 1.648))
        for k in range(44):
            for d in (-1, 1):
                box(s, "ps-stroke", (d * 14.876, (k - 21.5) * 2.781, z + 0.231), (6.44, 0.109, 0.049))
    box(s, "ps-ivory", (16.251, -57.726, 9.064), (8.457, 9.652, 18.128))
    box(s, "ps-tpo", (-16.021, 57.616, 9.064), (8.795, 10.241, 18.128))
    finish(s, "ps-parking-decks", garage)
    # Roof parking. Low-poly body, separate wheel meshes inside the
    # master and a rounded greenhouse, varied on four finishes.
    for q, key in enumerate(("ps-gunmetal", "ps-snow", "ps-steel", "ps-coal")):
        s = skin()
        for x in (-1.39, 1.39):
            for d in (-1, 1):
                rod(s, "ps-tyre", (x, 0.717 * d, 0.322), (x, 0.956 * d, 0.322), 0.324, 12)
                rod(s, "ps-trim", (x, 0.944 * d, 0.322), (x, 0.977 * d, 0.322), 0.176, 10)
        box(s, key, (0, 0, 0.745), (4.549, 1.82, 0.818), bevel=0.164)
        box(s, "ps-window", (0.163, 0, 1.161), (2.707, 1.732, 0.709), bevel=0.317)
        box(s, key, (0.159, 0, 1.481), (2.08, 1.239, 0.137), bevel=0.055)
        for d in (-1, 1):
            box(s, "ps-stroke", (-2.282, 0.641 * d, 0.817), (0.047, 0.396, 0.206))
            box(s, "ps-signal", (2.282, 0.636 * d, 0.829), (0.041, 0.413, 0.196))
        poses = []
        for d in (-1, 1):
            for j in range(37):
                if (j * 7 + 11 * d) % 4 == q and (j * 17 + 3 * d) % 13 < 9:
                    poses.append(((d * 14.881, (j - 18) * 2.781, 16.311), pi if j % 3 else 0))
        ps_repeat(s, garage, "ps-auto-" + str(q), poses)


def ps_service(root):
    # Narrow transfer aisle. The corner joints sit on short cast-in
    # pedestals. The gate and high-bay glazing use different mullions.
    s = skin()
    for x in (56.798, 68.218):
        for y in (16.354, 19.625, 41.185, 44.471):
            box(s, "ps-raw", (x, y, 0.447), (0.973, 0.847, 0.894), bevel=0.049)
            sb_line(s, "ps-ivory", (x, y, 0.879), (x, y, 11.851), 0.385, 0.398, True)
            box(s, "ps-ivory", (x, y, 9.672), (0.854, 0.872, 0.257))
            for z in (3.974, 7.858):
                box(s, "ps-steel", (x, y, z), (0.419, 0.432, 0.127))
        for y in (18.016, 42.836):
            sb_line(s, "ps-girder", (x, y - 1.676, 9.936), (x, y + 1.676, 9.936), 0.281, 0.487, True)
    for x in (55.948, 69.251):
        for y in range(-61, 67, 6):
            box(s, "ps-trim", (x, y, 9.008), (0.226, 0.177, 17.881))
            box(s, "ps-steel", (x, y, 14.818), (0.576, 0.416, 0.32), tilt=0.072)
        for y in (-17.006, 28.81, 58.91):
            box(s, "ps-glass", (x, y, 3.419), (0.142, 12.28, 6.809))
            for i in range(6):
                box(s, "ps-lip", (x, y - 5.631 + i * 2.259, 3.4), (0.223, 0.098, 6.8))
            box(s, "ps-gunmetal", (x, y, 6.819), (0.653, 12.417, 0.231))
    for y in (17.993, 42.824):
        for d in (-1, 1):
            sb_guard(s, (56.42, y + 1.232 * d, 12.188), (68.44, y + 1.232 * d, 12.188), 1.921)
            pipe(
                s,
                "ps-trim",
                [
                    (56.103, y + 1.601 * d, 1.804),
                    (56.133, y + 1.601 * d, 9.354),
                    (69.11, y + 1.601 * d, 9.354),
                    (69.16, y + 1.601 * d, 1.46),
                ],
                0.117,
                14,
            )
            for i in range(6):
                box(s, "ps-raw", (57.472 + i * 1.998, y + d * 1.601, 9.329), (0.131, 0.258, 0.411))
    for x, d in ((57.832, -1), (67.215, 1)):
        box(s, "ps-stroke", (x, 5, 0.041), (0.138, 133, 0.056))
        for i in range(18):
            box(s, "ps-hazard", (x + 1.737 * d, -63.671 + i * 7.44, 0.043), (1.246, 0.831, 0.061))
    finish(s, "ps-transfer-passage", root)
    s = skin()
    # An exposed roof-service ladder with a hoop cage at the upper end.
    for d in (-1, 1):
        box(s, "ps-girder", (0, d * 0.326, 12.86), (0.082, 0.086, 25.663))
        for h in range(1, 25, 3):
            box(s, "ps-steel", (0.257, d * 0.326, h), (0.571, 0.087, 0.085))
    for j in range(79):
        rod(s, "ps-girder", (0, -0.324, 0.344 + j * 0.307), (0, 0.324, 0.344 + j * 0.307), 0.027, 8)
    for i in range(17):
        ring(s, "ps-girder", 0.522, 4.855 + 1.21 * i, 0.026, 20, 6, (-0.281, 0, 0), (-pi, -0.044))
    for i in range(5):
        a = -pi + i * 0.775
        x, y, z = radial(a, 0.522, 4.855)
        rod(s, "ps-girder", (x - 0.281, y, z), (x - 0.281, y, 24.168), 0.021, 6)
    ps_repeat(s, root, "ps-passage-ladder", [((68.696, y, 0), 0) for y in (-44.764, -6.782, 36.731, 66.087)])
    # Ribbed storage containers stacked behind the intake.
    s = skin()
    box(s, "ps-blue", (0, 0, 1.306), (2.445, 6.029, 2.581), bevel=0.067)
    for d in (-1, 1):
        box(s, "ps-lip", (1.239 * d, 0, 1.264), (0.055, 6.064, 2.441))
        for j in range(28):
            box(s, "ps-motor", (1.283 * d, -2.815 + 0.209 * j, 1.307), (0.058, 0.137, 2.364))
        for h in (0.088, 2.502):
            box(s, "ps-blue", (1.241 * d, 0, h), (0.142, 6.147, 0.154))
        for i in (-1, 1):
            box(s, "ps-steel", (0.592 * i, 3.039 * d, 1.319), (1.076, 0.068, 2.356))
            rod(s, "ps-ivory", (0.46 * i, 3.123 * d, 0.219), (0.46 * i, 3.123 * d, 2.537), 0.048, 8)
    ps_repeat(
        s,
        root,
        "ps-container",
        [
            ((-54.998 + i * 2.711, 104 + j * 6.922, k * 2.616), 0)
            for i in range(5)
            for j in range(4)
            for k in range(1 + (i * 3 + j) % 2)
        ]
        + [((-89.22 + i * 3.026, 224, 0), 0) for i in range(6)],
    )


def ps_strip(root):
    s = skin()
    # Concrete split panels with some dark infill and scuff marks in
    # the two trailer turning fans. Do not obstruct the gate tracks.
    for y in (-72.125, -87.551):
        for i in range(51):
            x = -112.94 + i * 10.039
            box(s, "ps-grey", (x, y, 0.021), (0.033, 6.416, 0.044))
    for x, y in ((38.4, 151.513), (12.614, 186.15), (-41.432, 181.128)):
        for i in range(19):
            r = 5.42 + (0.75 + sin(i * 0.43)) ** 2 * 3.521
            a = -pi + 0.229 * i
            arc = circle(a, a + 1.092 + cos(i * 0.5) * 0.671, 18)
            loft(
                s,
                "ps-raw",
                [
                    [(x + b * sin(k), y - b * cos(k), 0.045) for k in arc]
                    for b in (r, r + 0.048 + (i % 4) * 0.061)
                ],
                closed=False,
            )
    for x, y in ((15.63, 104), (17.5, 150), (-17, 193.6), (-71.488, 129.82), (-101, 211)):
        loft(
            s,
            "ps-stroke",
            [
                [(x + r * cos(k), y + r * sin(k), 0.056) for k in circle(0, tau, 44)[:-1]]
                for r in (6.227, 6.341)
            ],
        )
    for x in (-54, -31.147, 0, 31.147, 54.065):
        box(s, "ps-raw", (x, -68.265, 0.276), (1.732, 1.655, 0.55), bevel=0.044)
        drum(s, "ps-hazard", 0.193, 0.501, 2.172, 16, (x, -68.355, 0), bevel=0.043)
        drum(s, "ps-coal", 0.195, 1.625, 1.897, 16, (x, -68.355, 0))
    for x in (-39.929, -12.328, 12.328, 39.929):
        box(s, "ps-trim", (x, -67.182, 3.908), (2.961, 1.451, 0.211))
        box(s, "ps-coal", (x, -66.983, 1.936), (2.594, 0.166, 3.781))
        for t in (-1, 1):
            box(s, "ps-lip", (x + t * 0.641, -67.075, 1.861), (1.238, 0.143, 3.605))
            box(s, "ps-glass", (x + t * 0.631, -67.161, 2.355), (1.056, 0.019, 2.131))
            box(s, "sb-zinc", (x + t * 0.157, -67.182, 1.191), (0.041, 0.106, 0.589))
        box(s, "ps-girder", (x, -66.995, 6.104), (2.153, 0.419, 0.25))
    finish(s, "ps-sidewalk", root)
    s = skin()
    for d in (-1, 1):
        box(s, "ps-raw", (d * 1.133, 0, 0.143), (0.623, 0.783, 0.288), bevel=0.021)
    for z in (0.594, 1.108):
        box(s, "ps-hazard", (0, 0, z), (3.115, 0.306, 0.253))
        for i in range(4):
            box(s, "ps-stroke", (-1.192 + i * 0.78, 0.142, z), (0.448, 0.081, 0.213))
            box(s, "ps-stroke", (-1.192 + i * 0.78, -0.142, z), (0.448, 0.081, 0.213))
    for x in (-1.124, 1.124):
        box(s, "ps-raw", (x, 0, 0.684), (0.184, 0.193, 1.323))
    ps_repeat(
        s,
        root,
        "ps-barricade",
        [((v + (i - 2.5) * 3.25, -70.819, 0), 0) for v in (-44.115, 0, 44.115) for i in range(6)]
        + [((-113.67, 38.766 + 3.233 * j, 0), pi / 2) for j in range(9)],
    )


def ps_piping(root):
    # Roof-top cable trays, service clusters and small vent stacks.
    cap = next(o for o in root.children if o.get("part") == "ps-gigabay")
    roof = roof_parent(cap)
    s = skin()
    for d in (-1, 1):
        for x in (-26.27, -25.42, 25.38, 26.315):
            pipe(
                s,
                "ps-trim",
                [
                    (d * x, d * 3.583, 115.364),
                    (d * x, d * 3.583, 115.716),
                    (d * x, d * 40.639, 115.716),
                    (d * (x + 8.37), d * 40.639, 115.716),
                    (d * (x + 8.37), d * 54.895, 115.716),
                    (d * (x + 8.37), d * 54.895, 115.327),
                ],
                0.089,
                10,
            )
        for j in range(9):
            x = -5.141 + 2.457 * j
            box(s, "ps-trim", (x, d * 45.825, 115.531), (1.539, 5.819, 0.359))
            for k in range(4):
                box(s, "ps-fan", (x, d * 45.828 + k * 0.279, 115.744), (1.321, 0.144, 0.081))
    for t in (-1, 1):
        for j in range(12):
            y = -55.32 + j * 10.11
            box(s, "ps-ivory", (50.18 * t, y, 115.478), (2.81, 5.151, 0.304))
            for d in (-1, 1):
                drum(s, "ps-girder", 0.818, 115.655, 115.818, 16, (50.18 * t, y + 1.216 * d, 0))
                drum(s, "ps-steel", 0.683, 115.809, 115.845, 16, (50.18 * t, y + 1.216 * d, 0))
                for k in range(4):
                    box(
                        s,
                        "ps-tpo",
                        (t * 50.18 + (k - 1.5) * 0.298, y + 1.216 * d, 115.887),
                        (0.193, 1.236, 0.052),
                    )
    finish(s, "ps-roof-circuits", roof)
    s = skin()
    for d in (-1, 1):
        for j in range(7):
            x = -2.247 + 0.745 * j
            box(s, "ps-fan", (x, d * 0.957, 0.095), (0.657, 1.791, 0.19))
            box(s, "ps-raw", (x, d * 0.957, 0.245), (0.511, 1.69, 0.119))
            for i in range(4):
                box(s, "ps-ivory", (x, d * 0.957 + (i - 1.5) * 0.377, 0.333), (0.477, 0.177, 0.07))
        box(s, "ps-raw", (0, d * 2.115, 0.203), (5.699, 0.341, 0.23))
    ps_repeat(
        s,
        roof,
        "ps-roof-rack",
        [((x, y, 115.338), 0) for x in (-41.12, 39.345) for y in (-52.436, 7.181, 31.124, 42.3, 48.11)],
    )

    s = skin()
    # Ring-yard safety lights and rising pipes on the back walls.
    drum(s, "ps-raw", 0.334, 0, 0.692, 16, bevel=0.056)
    drum(s, "ps-steel", 0.159, 0.646, 7.331, 16)
    for i in range(2):
        d = i * 2 - 1
        rod(s, "ps-girder", (0, 0, 7.33), (0, 0.733 * d, 8.183), 0.107, 12)
        box(s, "ps-fan", (0, 0.967 * d, 8.2), (0.372, 1.068, 0.308), bevel=0.076, tilt=d * 0.126)
        box(s, "ps-snow", (0, 0.976 * d, 8.042), (0.339, 0.919, 0.039), tilt=d * 0.126)
    posts = [
        (-109.347, -70.87),
        (-67.386, -70.87),
        (-66.626, 61.725),
        (-107.894, 66.419),
        (-47.439, 93.927),
        (-47.326, 157.34),
        (56.812, 174.113),
        (50.053, 80.55),
        (-90.712, 200.156),
    ]
    posts.extend([(71.214 + e * 29.217, -78.02) for e in range(11)])
    ps_repeat(s, root, "ps-lamp", [((x, y, 0.018), pi / 2) for x, y in posts])


def ps_carriers(root):
    # Idle lowbeds, pipe reels and site trailers give the high doors scale.
    s = skin()
    box(s, "ps-lip", (0, 0, 1.034), (2.488, 10.96, 0.341), bevel=0.05)
    for d in (-1, 1):
        box(s, "ps-ivory", (d * 1.27, 0, 1.026), (0.053, 11.361, 0.338))
        for i in range(12):
            box(s, "ps-signal", (d * 1.31, i * 0.917 - 5.217, 1.097), (0.037, 0.432, 0.103))
        for i in range(4):
            y = -4.709 + i * 0.979
            rod(s, "ps-tyre", (d * 0.676, y, 0.487), (d * 1.191, y, 0.487), 0.485, 20)
            rod(s, "sb-zinc", (d * 1.171, y, 0.487), (d * 1.226, y, 0.487), 0.297, 16)
            rod(s, "ps-steel", (d * 1.21, y, 0.487), (d * 1.26, y, 0.487), 0.121, 12)
        box(s, "ps-steel", (d * 0.962, 4.221, 0.472), (0.144, 0.159, 0.979))
        box(s, "ps-coal", (d * 0.962, 4.221, 0.054), (0.462, 0.4, 0.081))
    for j in range(5):
        box(s, "sb-warm", ((j - 2) * 0.455, 0, 1.253), (0.431, 10.785, 0.124))
    ps_repeat(
        s,
        root,
        "ps-lowbed",
        [
            ((x, y, 0.022), a)
            for x, y, a in (
                (-84.161, -74.75, pi / 2),
                (-21.78, 88.632, pi / 2),
                (-18.32, 167.391, 1.32),
                (26.172, 99.439, -0.288),
                (-50.331, 152.35, -0.179),
                (-65.262, 228.435, 0.106),
                (47.242, -76.823, pi / 2),
            )
        ],
    )
    s = skin()
    for t in (-1, 1):
        rod(s, "ps-chrome", (0, -0.73, t * 0.965 + 1.301), (0, 0.73, t * 0.965 + 1.301), 0.083, 10)
        rod(s, "ps-rust", (0, 0.754 * t, 1.29), (0, 0.852 * t, 1.29), 1.182, 26)
        rod(s, "ps-raw", (0, 0.852 * t, 1.29), (0, 0.879 * t, 1.29), 0.298, 18)
        for j in range(8):
            a = j * pi * 0.25
            sb_line(
                s,
                "ps-rust",
                (0, t * 0.901, 1.29),
                (1.064 * sin(a), t * 0.901, 1.29 - 1.064 * cos(a)),
                0.117,
                0.12,
            )
    rod(s, "ps-coal", (0, -0.738, 1.29), (0, 0.738, 1.29), 0.977, 24)
    for j in range(17):
        k = -0.754 + j * 0.093
        rod(s, "ps-black", (0, k, 1.29), (0, k + 0.062, 1.29), 0.993, 22)
    box(s, "ps-raw", (0, 0, 0.102), (1.822, 2.011, 0.207))
    spots = [
        (-61.64, 111.72),
        (-40.41, 140.45),
        (-32.715, 167.285),
        (28.193, 147.71),
        (23.812, 117.007),
        (-49.962, -72.96),
    ]
    ps_repeat(s, root, "ps-drum", [((x + 2.415 * k, y, 0.036), 0.227) for x, y in spots for k in (0, 1)])


def ps_safety(root):
    # Work platforms between the two travelling bridges. On an open
    # roof the grating, ventilation riser and edge protection are exposed.
    fac = next(o for o in root.children if o.get("part") == "ps-gigabay")
    s = skin()
    for d in (-1, 1):
        sb_line(s, "ps-steel", (2.418 * d, 0, -0.682), (2.418 * d, 0, 10.784), 0.432, 0.574, True)
        sb_line(s, "ps-girder", (2.418 * d, -7.293, 0), (2.418 * d, 7.293, 0), 0.285, 0.482, True)
        sb_line(s, "ps-raw", (2.418 * d, -7.32, 0.189), (2.418 * d, 0, 10.198), 0.173, 0.208)
        sb_line(s, "ps-raw", (2.418 * d, 0, 10.198), (2.418 * d, 7.32, 0.189), 0.173, 0.208)
        sb_guard(s, (2.323 * d, -7.278, 0.463), (2.323 * d, 7.278, 0.463), 1.531, 1.166, "ps-hazard")
        box(s, "ps-hazard", (2.3 * d, 0, 0.607), (0.079, 14.565, 0.217))
    for j in range(68):
        box(s, "ps-trim", (0, -7.181 + j * 0.214, 0.396), (4.797, 0.141, 0.114))
    for i in range(6):
        x = (i - 2.5) * 0.754
        box(s, "ps-steel", (x, 0, 0.21), (0.103, 14.606, 0.294))
    for x in (-1.366, -0.637):
        rod(s, "ps-girder", (x, 0.934, 0.456), (x, 0.934, 11.567), 0.059, 8)
    for j in range(36):
        rod(s, "ps-girder", (-1.356, 0.949, 0.693 + j * 0.294), (-0.663, 0.949, 0.693 + j * 0.294), 0.035, 8)
    for j in range(6):
        ring(s, "ps-hazard", 0.529, 3.63 + j * 1.41, 0.029, 18, 5, (-1, 1.196, 0), (0.733, tau - 0.733))
    for a in (0.856, 1.984, pi, 4.297, 5.427):
        p = radial(a, 0.529, 0)
        rod(s, "ps-hazard", (p[0] - 1, p[1] + 1.196, 3.611), (p[0] - 1, p[1] + 1.196, 10.719), 0.024, 6)
    ps_repeat(
        s,
        fac,
        "ps-cross-gallery",
        [
            ((0, y, 9.848 + 11.21 * j), 0)
            for y in (-50, -35.38, -20.76, -6.14, 8.48, 23.10, 37.72, 52.34)
            for j in range(8)
        ],
    )
    # Fixed air-handling trunks in the side aisles. Bends turn to the
    # outboard wall, leaving both tall clearance envelopes open.
    s = skin()
    for j in range(10):
        z = 8.61 * j + 0.11
        drum(s, "ps-trim", 0.624, z, z + 8.612, 20)
        drum(s, "ps-girder", 0.678, z + 0.142, z + 0.244, 20)
        for k in range(8):
            x, y, _ = radial(k * pi / 4, 0.652, 0)
            drum(s, "ps-fan", 0.033, z + 0.244, z + 0.289, 6, (x, y, 0))
        box(s, "ps-gunmetal", (0.833, 0, z + 3.21), (1.2, 0.996, 0.95))
        box(s, "ps-steel", (1.322, 0, z + 3.21), (0.222, 1.339, 1.35))
    pipe(s, "ps-trim", [(0, 0, 86.2), (0, 0, 89.535), (3.567, 0, 89.535)], 0.611, 18)
    ps_repeat(
        s,
        fac,
        "ps-riser",
        [
            ((51.677 * t, y, 0.1), 0 if t > 0 else pi)
            for y in (-48.42, -22.01, 6.017, 29.581, 52.639)
            for t in (-1, 1)
        ],
    )
    s = skin()
    # Dentil-like clips secure insulated panels to the two jambs.
    for t in (-1, 1):
        for j in range(4):
            box(s, "ps-fan", (t * 1.385, 0, 0.07 + j * 0.207), (0.27, 0.28, 0.125), bevel=0.017)
            rod(
                s,
                "ps-girder",
                (t * 1.38, -0.17, 0.07 + j * 0.207),
                (t * 1.38, 0.18, 0.07 + j * 0.207),
                0.045,
                6,
            )
        sb_line(s, "ps-lip", (1.414 * t, 0, 0.341), (1.68 * t, -1.073, 1.226), 0.098, 0.111)
    box(s, "ps-ivory", (0, -0.586, 1.249), (3.58, 1.731, 0.125))
    box(s, "sb-glass", (0, -0.39, 0.993), (1.211, 0.331, 0.221))
    ps_repeat(s, fac, "ps-exterior-hood", [((x, -67.11, 7.438), 0) for x in (-49.15, -12.38, 12.38, 49.15)])
    s = skin()
    for k in range(4):
        y = -1.797 + 1.193 * k
        rod(s, "ps-girder", (-2.739, y, 0.265), (2.739, y, 0.265), 0.171, 14)
        for p in (-1, 1):
            rod(s, "ps-steel", (2.734 * p, y, 0.265), (2.84 * p, y, 0.265), 0.211, 14)
            box(s, "ps-fan", (2.672 * p, y, 0.215), (0.411, 0.475, 0.443))
    for t in (-1, 1):
        box(s, "ps-dust", (0, 2.22 * t, 0.111), (5.674, 0.483, 0.217))
        box(s, "ps-ivory", (0, t * 2.22, 0.344), (5.274, 0.184, 0.286))
    ps_repeat(
        s,
        roof_parent(fac),
        "ps-drain",
        [((x, y, 115.33), 0) for x in (-15.314, 2.381, 18.522) for y in (30.03, -29.221)],
    )


def roof_parent(fac):
    return next(o for o in fac.children if o.get("part") == "ps-giga-roof")


def ps_jigs(root):
    # Low ring fixtures on the slab by the Mega Bay doors.
    s = skin()
    turn(s, "ps-steel", [(4.37, 0.319), (4.71, 0.319), (4.71, 0.768), (4.37, 0.768), (4.37, 0.319)], 48)
    ring(s, "ps-ivory", 4.678, 0.765, 0.075, 48, 6)
    ring(s, "ps-chrome", 4.388, 0.777, 0.084, 48, 6)
    for j in range(14):
        a = j * tau / 14
        box(s, "ps-girder", radial(a, 4.734, 0.215), (0.676, 1.794, 0.431), a)
        box(s, "ps-steel", radial(a, 4.991, 0.886), (0.479, 0.542, 0.974), a)
        for d in (-1, 1):
            rod(s, "ps-trim", radial(a, 5.338, 0.36, d * 0.151), radial(a, 5.338, 0.471, d * 0.151), 0.057, 6)
            box(s, "ps-raw", radial(a, 4.835, 1.047, d * 0.297), (0.187, 0.572, 0.308), a)
    fixtures = [
        (17.5, 110.5),
        (17.5, 149.5),
        (-15.5, 195.3),
        (-14.45, 237.33),
        (-72.5, 129.72),
        (-100.52, 211.32),
    ]
    ps_repeat(s, root, "ps-yard-fixture", [((x, y, 0.042), 0) for x, y in fixtures])
    # Horizontal material racks, truss cradles, utility containers.
    s = skin()
    for d in (-1, 1):
        for j in range(4):
            y = (j - 1.5) * 2.61
            box(s, "ps-rust", (d * 1.41, y, 1.382), (0.334, 0.326, 2.737))
            sb_line(s, "ps-lip", (d * 1.41, y, 0.832), (d * 1.94, y, 0.112), 0.15, 0.177)
            box(s, "ps-steel", (0, y, 0.179), (3.348, 0.364, 0.302))
        box(s, "ps-steel", (d * 1.451, 0, 0.66), (0.124, 8.591, 0.286))
    for j in range(5):
        for k in range(5 - j):
            x = (k - 2 + 0.5 * j) * 0.48
            h = 0.61 + j * 0.425
            rod(s, "ps-trim", (x, -4.823, h), (x, 4.821, h), 0.226, 14)
            for d in (-1, 1):
                rod(s, "ps-black", (x, 4.821 * d, h), (x, 4.84 * d, h), 0.181, 14)
    poses = []
    for i in range(3):
        for j in range(6):
            poses.append(((-105 + 6.312 * j, 80.1 + 13.16 * i, 0), 0))
    ps_repeat(s, root, "ps-stock", poses)


def ps_ground(root):
    s = skin()
    ps_span(s, "ps-apron", -125, 411, -90, 251, -0.16, 0)
    for y in (-84.05, 72.981, 178.7):
        end = 47 if y > 0 else 403
        ps_span(s, "ps-raw", -123, end, y - 4.68, y + 4.68, 0.005, 0.024)
        for d in (-1, 1):
            box(s, "ps-stroke", ((end - 123) / 2, y + d * 4.337, 0.036), (end + 123, 0.18, 0.025))
        for j in range(round((end + 115) / 8.851)):
            box(s, "ps-stroke", (-117 + 8.851 * j, y, 0.042), (3.815, 0.153, 0.03))
    for x, y, length in ((-117.58, 77, 324), (-62.75, 74, 319), (43.526, 123, 96), (405.13, 130, 213)):
        for d in (-1, 1):
            box(s, "ps-stroke", (x + 4.712 * d, y, 0.019), (0.133, length, 0.036))
        for j in range(int(length / 7.565)):
            box(s, "ps-stroke", (x, y + length / 2 - 3.84 - 7.565 * j, 0.03), (0.141, 2.511, 0.045))
    for x in (-25.795, 25.795):
        for d in (-1, 1):
            for i in range(7):
                box(
                    s,
                    "ps-hazard",
                    (x + 10.426 * d, -77.433 + i * 1.53, 0.035),
                    (3.622, 0.341, 0.054),
                    0.77 * d,
                )
        for i in range(9):
            box(s, "ps-stroke", (x + 2.032 * (i - 4), -70.882, 0.032), (0.77, 3.571, 0.052))
    for i in range(88):
        for d in (-1, 1):
            box(s, "ps-stroke", (97.655 + 3.152 * i, -73.611 + 1.904 * d, 0.034), (0.129, 3.61, 0.043))
    # Apron expansion joints stop at the facades.
    for j in range(40):
        box(s, "ps-raw", (-112.78 + j * 12.969, -73.008, 0.01), (0.058, 11.744, 0.021))
    for j in range(23):
        box(s, "ps-raw", (2.28, 87.62 + j * 6.616, 0.01), (113.631, 0.066, 0.018))
    finish(s, "ps-plaza", root)
    s = skin()
    for d in (-1, 1):
        drum(s, "ps-raw", 0.46, 0, 0.317, 10, (d * 8.758, 0, 0))
        box(s, "ps-chrome", (d * 8.758, 0, 4.57), (0.328, 0.368, 8.943))
        for t in (-1, 1):
            sb_line(s, "ps-girder", (d * 8.751, 0, 6.213), (d * 8.771, 4.18 * t, 8.401), 0.171, 0.247)
    box(s, "ps-ivory", (0, 0, 8.428), (21.976, 9.318, 0.233), bevel=0.064)
    for i in range(11):
        box(s, "ps-tpo", (1.917 * (i - 5), 0, 8.587), (0.136, 9.257, 0.113))
    ps_repeat(s, root, "ps-canopy", [((-95, 151 + 9.704 * j, 0), 0) for j in range(5)])
    ps_jigs(root)


def starbase_build_site(root):
    # Match the plate on the Boca Chica model. Offset the central line of
    # the high doors, rather than centering any building on the whole lot.
    workshop_block = node("ps-campus", root, PS_GIGA, 1.126, highHalls=3)
    workshop_block.location.rotate(workshop_block.rotation_euler)
    ps_ground(workshop_block)
    ps_gigabay(workshop_block)
    ps_mega(workshop_block, "ps-megabay-1", (-14.71, 127.32, 0), pi / 2)
    ps_mega(workshop_block, "ps-megabay-2", (35.389, 218.93, 0), 0)
    ps_starfactory(workshop_block)
    ps_duct(workshop_block)
    ps_parking(workshop_block)
    ps_service(workshop_block)
    ps_strip(workshop_block)
    ps_piping(workshop_block)
    ps_carriers(workshop_block)
    ps_safety(workshop_block)
