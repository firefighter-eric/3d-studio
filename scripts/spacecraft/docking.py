"""Dragon 2 cap and forward bay. The lid and fixed deck have separate origins."""

D2_SEAM = 6.935
LID = [
    (1.119, 0),
    (1.116, 0.013),
    (1.085, 0.085),
    (1.039, 0.175),
    (0.999, 0.265),
    (0.954, 0.355),
    (0.904, 0.445),
    (0.846, 0.535),
    (0.787, 0.625),
    (0.72, 0.715),
    (0.643, 0.805),
    (0.553, 0.895),
    (0.45, 0.985),
    (0.391, 1.03),
    (0.32, 1.075),
    (0.22, 1.12),
    (0.139, 1.147),
    (0.099, 1.156),
    (0.051, 1.163),
    (0, 1.165),
]


def nose_cover(root):
    pivot = node("nose-pivot", root, (0, 1.135, D2_SEAM))
    shell = node("nose-shell", pivot, (0, -1.135, 0))
    s = skin()
    turn(s, "ceramic-white", LID, 208)
    turn(s, "ivory", [(max(0, r - 0.033), max(0.007, h - 0.032)) for r, h in LID][::-1] + [(1.119, 0)], 192)
    ring(s, "titanium", 1.095, 0.005, 0.012, 156)
    for r, z in [(0.768, 0.552), (0.747, 0.581), (0.638, 0.715), (0.617, 0.733)]:
        ring(s, "brushed-aluminium", r, z, 0.016, 124)
    turn(s, "ivory", [(0.539, 0.624), (0.743, 0.604), (0.763, 0.55), (0.803, 0.538)], 152)
    drum(s, "seal", 0.543, 0.623, 0.653, 144)
    finish(s, "hinged-nose", shell)
    s = skin()
    for i in range(32):
        a = tau * i / 32
        drum(s, "steel", 0.009, 0.004, 0.009, 8, radial(a, 1.081, 0))
        drum(s, "titanium", 0.012, 0.598, 0.627, 8, radial(a, 0.707, 0))
    for d in (-1, 1):
        box(s, "brass", (d * 0.801, 0.056, 0.305), (0.136, 0.219, 0.281), bevel=0.028)
        box(s, "titanium", (d * 0.801, 0.056, 0.181), (0.146, 0.231, 0.041), bevel=0.017)
        for v in (0.081, 0.135):
            tube(
                s,
                "engine-alloy",
                [
                    (v * d, 1.135, 0),
                    (v * d, 1.002, 0.056),
                    (v * d, 0.886, 0.232),
                    (v * d, 0.756, 0.378),
                    (v * d, 0.583, 0.533),
                ],
                0.027,
                10,
            )
        for y, z in ((0.963, 0.118), (0.867, 0.207), (0.764, 0.342)):
            box(s, "titanium", (d * 0.108, y, z), (0.095, 0.066, 0.028), bevel=0.009, tilt=-0.728)
    for key, dr, depth in (
        ("ivory", 0.037, 0.007),
        ("steel", 0.021, 0.012),
        ("seal", 0.009, 0.016),
        ("carbon", 0, 0.019),
    ):
        wrap_patch(s, key, LID, 0, 0.154, 0.171 + dr, 0.055 + dr, 0.024, depth)
    ring(s, "ivory", radius_at(LID, 0.241), 0.241, 0.003, 176, 6)
    for k in range(48):
        bolt(s, "ivory", tau * k / 48, radius_at(LID, 0.099) - 0.005, 0.099, 0.009, 0.011, n=10)
    finish(s, "cap-keepers", shell)


def docking_deck(parent):
    from mathutils.geometry import tessellate_polygon

    s = skin()
    z = 6.907

    # Cut four through apertures in the annular deck, then loft their throats.
    def contour(at, r, count):
        return [Vector((at[0] + r * cos(t), at[1] + r * sin(t), z)) for t in circle(0, tau, count)[:-1]]

    loops = [contour(origin, 1.118, 176), contour(origin, 0.578, 132)[::-1]]
    for x in (-0.721, 0.721):
        for y in (-0.414, 0.414):
            at = (x, y, 0)
            loops.append(contour(at, 0.131, 56)[::-1])
            ring(s, "latch-alloy", 0.128, z, 0.007, 56, 8, at)
            turn(
                s,
                "charred-rim",
                [(0.131, z), (0.121, z - 0.013), (0.111, z - 0.058), (0.092, z - 0.163)],
                56,
                at,
            )
            turn(s, "carbon-satin", [(0.092, z - 0.163), (0.066, z - 0.252), (0.041, z - 0.273)], 56, at)
            turn(s, "shadow", [(0.041, z - 0.273), (0, z - 0.29)], 56, at)
    sheet = skin()
    sheet["v"] = [tuple(v) for loop in loops for v in loop]
    for tri in tessellate_polygon(loops):
        face(sheet, "ceramic-white", list(tri))
    finish(sheet, "docking-deck", parent, draco=4)
    turn(s, "brushed-aluminium", [(1.117, z - 0.043), (1.12, z), (1.093, z + 0.003)], 184)
    ring(s, "rust-seal", 1.095, z + 0.01, 0.012, 176)
    ring(s, "oxide", 1.077, z + 0.009, 0.009, 164)
    ring(s, "latch-alloy", 0.589, z, 0.016, 128)
    for d in (-1, 1):
        for w, k, h in (
            (0.152, "titanium", 0.046),
            (0.127, "brass", 0.051),
            (0.104, "carbon", 0.061),
            (0.074, "oxide" if d < 0 else "navy", 0.073),
        ):
            box(s, k, (0.759 * d, 0, z + 0.011), (w, 0.025 + w * 0.687, h), bevel=0.009)
        for n in range(2):
            drum(s, "rim", 0.024, z, z + 0.029, 20, (-0.465 + d * 0.057, 0.691 + n * 0.051, 0))
            drum(s, "seal", 0.016, z + 0.025, z + 0.037, 20, (-0.465 + d * 0.057, 0.691 + n * 0.051, 0))
    for a in circle(2.183, 2.47, 16):
        drum(s, "seal", 0.051, z, z + 0.012, 24, radial(-a, 0.999, 0))
    drum(s, "carbon", 0.051, z, z + 0.027, 28, (-0.332, 0.714, 0), 0.011)
    for d in (-1, 1):
        x = d * 0.106
        box(s, "titanium", (x, 0.921, 6.941), (0.14, 0.366, 0.06), bevel=0.017)
        box(s, "carbon-satin", (x, 1.024, 6.975), (0.095, 0.301, 0.114), bevel=0.021, tilt=-0.297)
        rod(s, "steel", (x - 0.066, 1.135, D2_SEAM), (x + 0.066, 1.135, D2_SEAM), 0.052, 32)
        rod(s, "seal", (x - 0.071, 1.135, D2_SEAM), (x + 0.071, 1.135, D2_SEAM), 0.028, 24)
        for y in (0.81, 0.897):
            drum(s, "engine-alloy", 0.022, 6.943, 6.987, 8, (x, y, 0))
    finish(s, "hinge-and-forward-jets", parent)


def docking_collar(parent):
    s = skin()
    drum(s, "titanium", 0.585, 6.523, 6.603, 144)
    drum(s, "ivory", 0.443, 6.6, 6.647, 128, bevel=0.011)
    ring(s, "seal", 0.396, 6.652, 0.013, 128)
    drum(s, "seal", 0.127, 6.644, 6.682, 64, bevel=0.012)
    drum(s, "optical-port", 0.091, 6.679, 6.693, 64, bevel=0.006)
    rod(s, "titanium", (-0.102, 0, 6.697), (0.092, 0, 6.697), 0.011)
    box(s, "seal", (-0.09, -0.262, 6.672), (0.178, 0.039, 0.04), 0.59, 0.01)
    turn(
        s, "engine-alloy", [(0.48, 7.049), (0.48, 6.934), (0.541, 6.809), (0.541, 6.704), (0.452, 6.623)], 144
    )
    turn(
        s,
        "titanium",
        [(0.606, 6.87), (0.606, 7.085), (0.585, 7.105), (0.544, 7.106), (0.544, 7.051), (0.48, 7.049)],
        176,
    )
    for r, z, w, k in (
        (0.59, 6.915, 0.025, "carbon"),
        (0.583, 7.097, 0.013, "oxide"),
        (0.619, 7.072, 0.013, "rim"),
        (0.491, 7.06, 0.014, "steel"),
        (0.45, 6.638, 0.02, "rim"),
    ):
        ring(s, k, r, z, w, 128)
    for i in range(12):
        a = i * tau / 12
        plate(s, "engine-alloy", a, 0.635, 6.987, 0.114, 0.153, 0.099, 0.013)
        for dx in (-0.038, 0.038):
            drum(s, "rim", 0.01, 7.063, 7.078, 10, radial(a, 0.626, 0, dx))
            bolt(s, "steel", a, 0.679, 7.02, 0.011, 0.011, dx, 10)
        for k in range(4):
            drum(s, "titanium", 0.009, 7.105, 7.111, 8, radial(a + 0.129 * k, 0.563, 0))
        plate(s, "bell-alloy", a, 0.512, 6.799, 0.061, 0.14, 0.057, 0.008)
        pipe(
            s,
            "brass",
            [radial(a, 0.507, 6.844), radial(a - 0.066, 0.454, 6.737), radial(a - 0.147, 0.464, 6.708)],
            0.013,
        )
    for i in range(3):
        a = pi / 6 + i * tau / 3
        for width in (0.007, -0.007):
            rows = []
            for t in circle(0, 1, 8):
                half = 0.574 - 0.412 * t
                rows.append(
                    [
                        radial(a + u * half, 0.485 + 0.11 * t + width, 7.041 + 0.233 * t)
                        for u in circle(-1, 1, 22)
                    ]
                )
            loft(s, "bell-alloy", rows[:: (1 if width > 0 else -1)], False)
            for d in (-1, 1):
                tube(s, "steel", [row[0 if d < 0 else -1] for row in rows], 0.006)
                for u in circle(0.061, 0.931, 6):
                    bolt(
                        s,
                        "rim",
                        a + d * (0.52 - 0.424 * u),
                        0.471 + 0.11 * u,
                        7.041 + 0.233 * u,
                        0.009,
                        0.034,
                        n=8,
                    )
        plate(s, "carbon", a, 0.527, 7.166, 0.073, 0.112, 0.022, 0.007)
        ring(s, "steel", 0.595, 7.274, 0.008, 20, 8, arc=(a - 0.16, a + 0.16))
    finish(s, "soft-capture-ring", parent, petals=3)


def d2_docking(capsule):
    nose_cover(capsule)
    fixed = node("docking-system", capsule)
    docking_deck(fixed)
    docking_collar(fixed)
