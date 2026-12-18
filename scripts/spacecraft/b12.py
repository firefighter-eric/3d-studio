"""B12 standing alone after Flight 5. Surface wear is an artist's interpretation."""


def exposed_skin(parent):
    # Build the streaks into a continuous editable vertex-colour layer.
    # Gradual colour differences follow the vertical welds and the lower skirt.
    s = skin()
    finishes["recovered-steel"] = ("bdbfc1", 0.815, 0.369)
    z0 = 2.382
    z1 = 65.368
    cuts = 35
    samples = 192
    shades = []
    for i in range(cuts):
        lo = z0 + (z1 - z0) * i / cuts
        hi = z0 + (z1 - z0) * (i + 1) / cuts
        rows = []
        for j, h in enumerate(circle(lo, hi, 9)):
            row = []
            for k in range(samples):
                a = tau * k / samples
                r = (
                    4.5
                    + (0.003 * sin(a * 7 + h * 0.323) + 0.0019 * sin(a * 21 - h * 0.32)) * sin(j * pi / 9)
                    - (0.009 if j in (0, 9) else 0)
                )
                row.append(radial(a, r, h))
                streak = (
                    0.039 * sin(59 * a + cos(h * 0.514))
                    + 0.057 * sin(21 * a + 0.8 * sin(h * 0.318))
                    + 0.028 * cos(313 * a + h * 0.03)
                )
                grain = 0.059 * sin(a * 52 + 3 * h) * cos(a * 39 - h * 4.37)
                hot = max(0, 1 - h / 14) ** 1.6
                frost = max(0, 1 - abs(h - 51.75 - 0.37 * sin(a * 14)) / 2.07)
                smoke = hot * (0.524 + 0.171 * sin(5 * a) + 0.13 * cos(21 * a + h)) + 0.165 * max(
                    0, (h - 62) / 3
                )
                tone = max(0.095, 0.531 + streak + grain + 0.065 * cos(i * 5.4) - smoke + frost * 0.192)
                shades.extend(
                    (tone * (1 + 0.226 * hot), tone * (1.042 - 0.19 * hot), tone * (1.083 - 0.414 * hot), 1)
                )
            rows.append(row)
        loft(s, "recovered-steel", rows)
    body = finish(s, "streaked-steel-rings", parent, ringCount=cuts)
    attribute = body.data.color_attributes.new(name="Heat tint", type="BYTE_COLOR", domain="POINT")
    attribute.data.foreach_set("color", shades)
    mat = material("recovered-steel")
    tree = mat.node_tree
    paint = tree.nodes.new(type="ShaderNodeVertexColor")
    paint.layer_name = "Heat tint"
    shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    tree.links.new(paint.outputs["Color"], shader.inputs["Base Color"])
    s = skin()
    for i in range(cuts):
        h = z0 + (z1 - z0) * i / cuts
        band(s, "weld", 4.505, h, 0.024, 188)
        for j in range(3):
            a = tau * j / 3 + 0.45 * (i % 3)
            rod(s, "weld", radial(a, 4.503, h), radial(a, 4.503, h + (z1 - z0) / cuts), 0.011, 6)
    finish(s, "flight-welds", parent)


def used_skirt(parent):
    # One shoulder per outer bell. Raised, bellied covers are visible in the
    # close-up from underneath the tower, behind a narrow row of latch blocks.
    s = skin()
    for z in (1.437, 1.521, 1.738, 1.953, 2.161, 2.417, 2.693, 2.982, 3.27, 3.396, 5.963):
        ring(s, "weld", 4.504, z, 0.017, 164, 6)
    for i in range(128):
        a = i * tau / 128
        plate(s, "steel-C", a, 4.549, 4.661, 0.041, 2.398, 0.117, 0.008)
        plate(s, "titanium", a, 4.607, 4.688, 0.061, 2.359, 0.022, 0.004)
        for k in range(6):
            bolt(s, "steel-B", a, 4.604, 3.622 + k * 0.413, 0.017, 0.021, n=6)
    finish(s, "ribbed-aft-skirt", parent)
    s = skin()
    sections = []
    for z, w, r in (
        (1.606, 0.111, 0.04),
        (1.729, 0.212, 0.192),
        (2.149, 0.356, 0.318),
        (2.649, 0.434, 0.39),
        (2.793, 0.417, 0.328),
        (3.011, 0.223, 0.126),
        (3.23, 0.138, 0.049),
    ):
        sections.append([radial(0, 4.474 + r * sin(t), z, -w * cos(t)) for t in circle(0, pi, 24)])
    loft(s, "bell-alloy", sections, closed=False)
    for edge in (2, -3):
        tube(s, "weld", [row[edge] for row in sections], 0.018, 8)
    for j in (1, 4):
        tube(s, "titanium", sections[j], 0.012, 7)
    for d in (-1, 1):
        for j in (5, 6, 7):
            p = sections[3][j if d > 0 else -j - 1]
            bolt(s, "engine-alloy", 0, -p[1], 2.667, 0.019, 0.014, p[0], 6)
    plate(s, "steel-A", 0, 4.56, 3.224, 0.407, 0.382, 0.276, 0.035)
    plate(s, "titanium", 0, 4.704, 3.292, 0.217, 0.168, 0.039, 0.016)
    for d in (-1, 1):
        bolt(s, "bell-alloy", 0, 4.684, 3.119, 0.032, 0.036, 0.114 * d)
    cover = finish(s, "skirt-fairing-01", parent)
    for i in range(1, 20):
        linked(cover, parent, "skirt-fairing-" + str(i + 1).zfill(2)).rotation_euler.z = i * pi / 10


def weathered_chine(parent, index, a):
    s = skin()
    # On the damaged side terminate the skin at two uneven cut edges so
    # the inside of the gap can actually be seen through the ribs.
    damaged = index == 2
    profile = [
        (-0.654, -0.151),
        (-0.64, 0.081),
        (-0.182, 1.069),
        (-0.13, 1.116),
        (0.13, 1.116),
        (0.182, 1.069),
        (0.64, 0.081),
        (0.654, -0.151),
    ]

    def section(z, depth=1, slope=0, torn=0):
        return [
            radial(a, 4.489 + v * depth, z - slope * max(0, v) + torn * sin(15 * u + 21 * v), u)
            for u, v in profile
        ]

    lo = section(3.268, 0.197)
    shoulder = section(4.657)
    end = section(26.874, 1, 1.62)
    if damaged:
        loft(s, "bell-alloy", [lo, shoulder, section(5.386, 1, 0, 0.191)], closed=False, smooth=False)
        loft(s, "steel-C", [section(8.814, 1, 0, 0.163), section(25.01), end], closed=False, smooth=False)
        for z in circle(5.474, 8.78, 9):
            loft(
                s,
                "engine-alloy",
                [section(z - 0.036, 0.946), section(z + 0.036, 0.946)],
                closed=False,
                smooth=False,
            )
            rod(s, "weld", radial(a, 4.921, z, -0.437), radial(a, 4.921, z, 0.437), 0.042, 8)
        for dx in (-0.208, 0, 0.208):
            rod(s, "heat", radial(a, 4.697, 5.068, dx), radial(a, 4.697, 9.083, dx), 0.089, 12)
    else:
        loft(s, "steel-C", [lo, shoulder, section(25.01), end], closed=False, smooth=False)
    for z in circle(5.084, 24.947, 14):
        if not damaged or not 5.3 < z < 8.9:
            loft(
                s, "weld", [section(z - 0.009, 1.005), section(z + 0.009, 1.005)], closed=False, smooth=False
            )
    for d in (-1, 1):
        rod(s, "titanium", radial(a, 4.543, 3.387, d * 0.644), radial(a, 4.543, 26.773, d * 0.644), 0.034, 9)
        for z in circle(4.736, 25.116, 19):
            bolt(s, "weld", a, 4.554, z, 0.023, 0.036, d * 0.634)
    for r, z, size, key in ((4.829, 26.334, 0.207, "titanium"), (4.879, 26.366, 0.196, "engine-alloy")):
        rod(s, key, radial(a, r - 0.061, z - 0.132), radial(a, r, z), size, 32)
    finish(s, "recovery-chine-" + str(index), parent, openedSkin=damaged)


def bare_crown(parent):
    s = skin()
    # Missing hot-stage ring exposes the top dome, rails and bracket faces.
    for a in (0.183, 0.443, 0.728, 1.079):
        ring(s, "weld", 4.382 * cos(a), 65.817 + 1.788 * sin(a), 0.017, 128, 7)
    drum(s, "titanium", 0.434, 67.535, 67.657, 48, bevel=0.03)
    ring(s, "bell-alloy", 0.369, 67.65, 0.027, 52, 9)
    for i in range(24):
        a = tau * i / 24
        tube(
            s,
            "weld",
            [radial(a, 4.392 * cos(t), 65.819 + 1.794 * sin(t)) for t in circle(0, 1.386, 17)],
            0.014,
            8,
        )
        rod(s, "steel-A", radial(a, 4.371, 66.173), radial(a, 4.287, 69.091), 0.036, 8)
        if i % 2:
            plate(s, "engine-alloy", a, 4.351, 68.265, 0.316, 1.54, 0.117, 0.022)
            bolt(s, "weld", a, 4.276, 68.586, 0.093, 0.079, 0, 18)
            for d in (-1, 1):
                rod(
                    s,
                    "titanium",
                    radial(a, 4.234, 68.558, d * 0.12),
                    radial(a, 4.334, 67.256, d * 0.44),
                    0.033,
                    9,
                )
    finish(s, "exposed-upper-dome", parent)


def skirt_mark(parent, motor, nozzle, code):
    # Only two stencils are readable in the close-up. Match the ink to the
    # curved bell instead of suspending a flat label in front of its wall.
    s = skin()
    strokes = {"0": "abcdef", "1": "bc", "2": "abdeg", "3": "abcdg", "4": "bcfg"}
    for i, letter in enumerate(code):
        for edge, x, y in (
            ("a", 0, 1),
            ("b", 1, 0.5),
            ("c", 1, -0.5),
            ("d", 0, -1),
            ("e", -1, -0.5),
            ("f", -1, 0.5),
            ("g", 0, 0),
        ):
            if edge not in strokes[letter]:
                continue
            base = len(s["v"])
            for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                h = 0.888 + y * 0.068 + v * (0.033 if x else 0.009)
                t = h / 1.29
                r = 0.165 + 0.39 * (1 - t) * (0.94 * t + 1)
                s["v"].append(radial(((i - 1) * 0.123 + x * 0.044 + u * (0.009 if x else 0.045)) / r, r, h))
            face(s, "insulation", list(range(base, base + 4)))
    mark = finish(
        s, "skirt-stencil-" + code, parent, motor.location, motor.rotation_euler.z + nozzle.rotation_euler.z
    )
    mark.scale = nozzle.scale


def postflight_bells(parent):
    finishes["aged-graphite"] = ("515956", 0.605, 0.527)
    cluster = next(p for p in parent.children if p.get("part") == "raptor-booster")
    for motor in cluster.children:
        index = int(motor["part"][-2:])
        gimbal = motor.children[0]
        nozzle = next(c for c in gimbal.children if c.get("part") == "sea-level-nozzle")
        if index == 1:
            for j, m in enumerate(nozzle.data.materials):
                if m == material("engine-alloy"):
                    nozzle.data.materials[j] = material("aged-graphite")
        if index in (9, 11, 12):
            # Preserve the linked mesh and deform only these three occurrences.
            nozzle.scale = (1.044, 0.893, 1)
            nozzle.rotation_euler.z = (index - 10) * 0.325
            nozzle["ovalLip"] = True
        if index in (12, 13):
            skirt_mark(parent, motor, nozzle, "340" if index == 12 else "321")


def returned_booster(root):
    booster = orbital_booster(root, 69.2, recovered=True)
    b12_supports(booster)
    exposed_skin(booster)
    used_skirt(booster)
    for i in range(4):
        weathered_chine(booster, i + 1, tau * (i + 0.5) / 4)
    bare_crown(booster)
    postflight_bells(booster)
