"""C205 with the four-fin trunk still attached and B1046 on its final launch."""


def fourth_flight(first):
    # Launch photo KSC-20200119-PH-GEB01 0011, zero at the nozzle exit.
    # Surface layer only. Flown hardware was removed, leaving the leg outlines.
    finishes["flight-residue"] = ("ffffff", 0.116, 0.553)
    s = skin()
    shades = []
    rows = []
    for h in (
        circle(3.78, 12.2, 76)[:-1]
        + circle(12.2, 17.16, 13)[:-1]
        + circle(17.16, 18.12, 10)[:-1]
        + circle(18.12, 40.68, 34)
    ):
        row = []
        for i in range(268):
            a = i * tau / 268
            row.append(radial(a, 1.85, h))
            # Develop the four shoe masks across the cylindrical skin. The
            # upper end has a rounded edge with a second thin pale line.
            u = 1.85 * min(abs(sin(a - pi / 4)), abs(cos(a - pi / 4)))
            edge = sqrt(u * u + max(h - 10.98, 0) ** 2) - 0.381 - 0.08 * max(10.98 - h, 0)
            pale = min(1, max(0, -edge * 12 + 0.44)) + 0.55 * max(0, 1 - abs(edge - 0.126) * 16)
            streaks = (
                0.52 * sin(41 * a + 0.32 * cos(h * 0.95))
                + 0.3 * sin(149 * a - 0.03 * h)
                + 0.33 * cos(a * 63 + 0.3 * h)
            )
            grain = sin(29 * a + 8.41 * h) * sin(75 * a - 2.729 * h)
            mark = 0.49 * max(0, 1 - abs(h - 6.58) * 4) * max(0, 1 - u * 2.37)
            residue = (
                0.094
                + 0.036 * streaks
                + 0.034 * grain
                + pale * (0.558 + 0.091 * grain + 0.12 * streaks - mark)
            )
            spine = 1.85 * min(abs(sin(a)), abs(cos(a)))
            residue += 0.28 * max(0, 1 - spine * 7)
            frost = min(1, max(0, (h - 17.617 + 0.018 * grain + 0.021 * streaks) * 8 + 0.491))
            white = 0.667 + 0.051 * grain + 0.035 * streaks + 0.046 * cos(4 * a + h / 3)
            value = max(0.019, (1 - frost) * residue + frost * white)
            shades.extend((value * (1.08 - 0.08 * frost), value, value * (0.884 + 0.131 * frost), 1))
        rows.append(row)
    loft(s, "flight-residue", rows)
    surface = finish(s, "soot-and-frost", first, flightNumber=4)
    colors = surface.data.color_attributes.new(name="B1046 soot", type="BYTE_COLOR", domain="POINT")
    colors.data.foreach_set("color", shades)
    tree = material("flight-residue").node_tree
    paint = tree.nodes.new(type="ShaderNodeVertexColor")
    paint.layer_name = "B1046 soot"
    shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    tree.links.new(paint.outputs["Color"], shader.inputs["Base Color"])


def expendable(parent):
    first = node("first-stage", parent)
    fourth_flight(first)
    octaweb(first)
    s = skin()
    turn(
        s,
        "carbon",
        [
            (1.721, 1.86),
            (1.721, 1.356),
            (1.78, 1.31),
            (1.827, 1.35),
            (1.827, 3.499),
            (1.856, 3.762),
            (1.856, 3.795),
            (1.842, 3.8),
        ],
        176,
    )
    drum(s, "carbon", 1.85, 40.66, 47.403, 192, bevel=0.036)
    for h in (1.401, 1.744, 2.33, 3.22, 3.74, 40.755, 41.013, 47.316):
        band(s, "carbon-satin", 1.831 if h < 3.5 else 1.858, h, 0.041, 176)
    for i in range(24):
        a = i * tau / 24
        for h in (1.534, 3.659, 47.201):
            bolt(s, "titanium", a, 1.821 if h < 2 else 1.842, h, 0.021, 0.027)
        if i % 3 == 0:
            plate(s, "carbon-satin", a, 1.839, 1.626, 0.248, 0.349, 0.065, 0.029)
            for d in (-1, 1):
                bolt(s, "engine-alloy", a, 1.86, 1.562, 0.029, 0.033, d * 0.061, 12)
    for h in (17.34, 18.142, 24.051, 31.201, 38.4, 40.482):
        band(s, "ivory", 1.854, h, 0.017, 192)
    # Black raceways and short collars survived conversion to the test stack.
    for a in (0, pi):
        rows = []
        for h, d, w in (
            (3.521, 0.032, 0.106),
            (3.914, 0.147, 0.128),
            (16.289, 0.156, 0.128),
            (16.771, 0.316, 0.273),
            (17.094, 0.316, 0.273),
            (17.564, 0.158, 0.128),
            (37.214, 0.156, 0.134),
            (37.591, 0.203, 0.162),
            (39.198, 0.202, 0.174),
            (39.552, 0.397, 0.231),
            (39.902, 0.395, 0.231),
            (40.491, 0.184, 0.136),
            (46.941, 0.166, 0.113),
            (47.321, 0.079, 0.081),
        ):
            rows.append(
                [
                    radial(a, 1.823 + (d + 0.026) * v, h, w * u)
                    for u, v in (
                        (-1, 0),
                        (-0.95, 0.61),
                        (-0.66, 0.94),
                        (-0.429, 1),
                        (0.429, 1),
                        (0.66, 0.94),
                        (0.95, 0.61),
                        (1, 0),
                    )
                ]
            )
        loft(s, "carbon", rows, caps=True)
        for z in circle(4.25, 39.08, 20):
            plate(s, "carbon-satin", a, 1.944, z, 0.299, 0.043, 0.172, 0.009)
        for z in (16.961, 39.702):
            bolt(s, "seal", a, 2.151 if z < 20 else 2.229, z, 0.086, 0.044, n=36)
        for t in (a + 0.771, a - 0.771):
            plate(s, "titanium", t, 1.84, 3.621, 0.169, 0.204, 0.052, 0.019)
            bolt(s, "steel", t, 1.862, 3.62, 0.049, 0.025, n=20)
            bolt(s, "carbon-satin", t, 1.844, 41.442, 0.174, 0.024, n=32)
            bolt(s, "ceramic-black", t, 1.854, 41.442, 0.144, 0.022, n=32)
    finish(s, "expendable-skirt-and-interstage", first)


def dummy_stage(parent):
    # The live vacuum engine was absent. Only the external surfaces of
    # this stage and the adapter are visible in the two inspection states.
    stage = node("inert-upper", parent)
    s = skin()
    drum(s, "ceramic-white", 1.85, 47.409, 56.82, 224, bevel=0.024)
    for z in (47.514, 48.369, 52.071, 55.863, 56.674):
        band(s, "ivory", 1.855, z, 0.022, 192)
    for a in (0, pi):
        plate(s, "ivory", a, 1.898, 52.041, 0.263, 9.238, 0.152, 0.044)
        for h in circle(47.823, 56.388, 8):
            plate(s, "seam", a, 1.907, h, 0.289, 0.037, 0.175, 0.009)
        for t in (a + 0.361, a + 1.932):
            plate(s, "ivory", t, 1.832, 47.586, 0.161, 0.345, 0.107, 0.038)
    finish(s, "upper-shell", stage)
    s = skin()
    turn(
        s,
        "ivory",
        [
            (1.846, 56.799),
            (1.85, 56.847),
            (1.826, 57.34),
            (1.809, 57.387),
            (1.698, 57.387),
            (1.625, 57.262),
            (1.604, 56.812),
        ],
        192,
    )
    for r, z in ((1.849, 56.831), (1.801, 57.36), (1.711, 57.372), (1.605, 56.887)):
        ring(s, "latch-alloy", r, z, 0.021, 168)
    turn(s, "trunk-blanket", [(1.64, 56.835), (1.402, 56.947), (0.754, 57.036), (0, 57.049)], 160)
    for i in range(48):
        a = pi * i / 24
        drum(s, "titanium", 0.029, 57.382, 57.397, 8, radial(a, 1.756, 0))
        if i % 6 == 0:
            plate(s, "seal", a, 1.831, 57.239, 0.264, 0.266, 0.058, 0.022)
            plate(s, "steel", a, 1.868, 57.26, 0.136, 0.221, 0.03, 0.014)
            rod(s, "engine-alloy", radial(a, 1.176, 57.008), radial(a, 1.663, 57.211), 0.034)
            drum(s, "brass", 0.092, 56.974, 57.086, 24, radial(a, 1.173, 0), 0.013)
    finish(s, "trunk-adapter", stage)


def inflight_abort(root):
    expendable(root)
    dummy_stage(root)
    craft = node("escape-vehicle", root, (0, 0, 57.4))
    trunk = d2_trunk(craft)
    # Face the dark blanket, flag and right-hand window as photographed at LC-39A.
    trunk.rotation_euler.z = pi
    trunk.scale.z = 3.599 / 3.608
    capsule = node("dragon-capsule", craft, az=pi, abortTest=True)
    d2_hull(capsule, True)
    d2_doors(capsule)
    d2_markings(capsule, abort=True)
    nose_cover(capsule)
