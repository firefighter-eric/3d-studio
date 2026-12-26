"""Reusable webcast furniture. The on-air camera looks along +Y.
The desktop and presenter laptop are visible in the broadcast. The chassis,
tripod, lamp stands and equipment hidden by the presenter are set dressing.
"""

finishes.update(
    {
        "air-top": ("21252a", 0.51, 0.224),
        "air-night": ("10151a", 0.148, 0.335),
        "air-key": ("272c31", 0.213, 0.583),
        "air-trim": ("9fa4a8", 0.806, 0.252),
        "air-lens": ("293447", 0.569, 0.082),
        "air-hood": ("070812", 0.041, 0.684),
        "air-anodised": ("454749", 0.72, 0.312),
        "air-white": ("e5ebef", 0.194, 0.375),
        "air-tally": ("ff3f2b", 0.108, 0.217),
        "air-diffuser": ("f4f9ff", 0.013, 0.427),
    }
)


def air_materials():
    mc_light()
    finishes["air-print"] = ("ffffff", 0.161, 0.54)
    tree = material("air-print").node_tree
    tex = tree.nodes.new(type="ShaderNodeTexImage")
    tex.image = bpy.data.images.load(KEYCAPS, check_existing=False)
    tex.image.pack()
    tex.location = (-704, 325)
    tree.links.new(tex.outputs["Color"], mc_shader("air-print").inputs["Base Color"])
    for key, power in (("air-diffuser", 1.62), ("air-tally", 1.16)):
        shader = mc_shader(key)
        shader.inputs["Emission Color"].default_value = material(key).diffuse_color
        shader.inputs["Emission Strength"].default_value = power


def air_brand(s, y, z, width):
    from mathutils.geometry import tessellate_polygon

    for path in sweep:
        loop = [Vector(((x - 0.836) * width / 1.81, y, z + (h - 0.72) * width * 0.207)) for x, h in path]
        start = len(s["v"])
        s["v"].extend(loop)
        for tri in tessellate_polygon([loop]):
            a, b, c = [loop[i] for i in tri]
            if (b - a).cross(c - a).y > 0:
                tri = tri[::-1]
            face(s, "air-white", [start + i for i in tri])


def air_laptop(parent, x, angle=0):
    computer = node("air-laptop", parent, (x, -0.064, 1.083), angle, widthMetres=0.354)
    s = skin()
    # Two stepped aluminium shells. A pair of barrels carry a hinged lid.
    box(s, "air-night", (0, 0.111, 0.0087), (0.353, 0.233, 0.0148), bevel=0.0056)
    box(s, "air-anodised", (0, 0.111, 0.0161), (0.352, 0.232, 0.0049), bevel=0.0023)
    box(s, "air-hood", (0, 0.083, 0.0184), (0.301, 0.101, 0.0017), bevel=0.0005)
    for d in (-1, 1):
        for y in (0.014, 0.204):
            drum(s, "seal", 0.006, 0, 0.0021, 20, (d * 0.132, y, 0), 0.0006)
        for j in range(6):
            y = 0.023 + 0.023 * j
            w = [0.014, 0.014, 0.005, 0.019, 0.011, 0.015][j]
            box(s, "air-hood", (d * 0.1764, y, 0.01), (0.0007, w, 0.0053), bevel=0.0002)
            box(s, "air-trim", (d * 0.17678, y, 0.009), (0.0003, w * 0.71, 0.00085))
        for j in range(47):
            box(s, "air-hood", (d * 0.16, 0.037 + 0.002 * j, 0.01872), (0.011, 0.00085, 0.00037))
        rod(s, "carbon", (d * 0.111, 0.001, 0.021), (d * 0.161, 0.001, 0.021), 0.0067, 28)
        for j in range(14):
            box(s, "air-hood", (d * (0.016 + j * 0.0067), -0.0058, 0.0093), (0.0039, 0.0007, 0.0051))
    caps, uv = skin(), []
    # Row lengths use key units, with a wider return and space bar.
    for j, row in enumerate(
        (
            [1] * 16,
            [1] * 13 + [3],
            [1.5] + [1] * 12 + [2.5],
            [2] + [1] * 11 + [3],
            [2.4] + [1] * 10 + [3.6],
            [1, 1, 1, 1.5, 7, 1.5, 1, 1, 1],
        )
    ):
        assert sum(row) == 16
        u = 0.146
        for k, q in enumerate(row):
            w = q * 0.01825
            box(
                s,
                "air-key",
                (u - w / 2, 0.0425 + 0.0161 * j, 0.0205),
                (w - 0.0019, 0.0146, 0.0038),
                bevel=0.0013,
            )
            if (j, k) in [(3, 4), (3, 7)]:
                box(s, "air-trim", (u - w / 2, 0.048 + 0.0161 * j, 0.02254), (0.0032, 0.0006, 0.0003))
            # +Y faces the operator. The tops remain planar, above the key shell.
            left, front = u - w / 2 + 0.0053, 0.0478 + 0.0161 * j
            start = len(caps["v"])
            for a, b in [(0, 0), (1, 0), (1, 1), (0, 1)]:
                caps["v"].append((left - 0.0106 * a, front - 0.0106 * b, 0.022464))
                uv.extend([(k + a) / 16, 1 - (j + 1 - b) / 6])
            face(caps, "air-print", list(range(start, start + 4)))
            u -= w
    legend = finish(caps, "air-keycaps", computer, keys=len(caps["f"]))
    legend.data.uv_layers.new(name="Legends").data.foreach_set("uv", uv)
    box(s, "air-trim", (0, 0.18, 0.01868), (0.138, 0.075, 0.00069))
    box(s, "air-anodised", (0, 0.18, 0.019), (0.1367, 0.0732, 0.00054))
    finish(s, "air-computer", computer, rows=6)
    lid = node("air-hinge", computer, (0, 0.0007, 0.022))
    lid.rotation_euler.x = 0.183
    s = skin()
    box(s, "air-night", (0, 0, 0.1074), (0.354, 0.0088, 0.2181), bevel=0.0036)
    box(s, "air-hood", (0, 0.00447, 0.1074), (0.352, 0.0006, 0.2165))
    air_brand(s, -0.00462, 0.107, 0.121)
    for k in (-1, 0, 1):
        rod(
            s,
            "air-lens",
            (0.009 * k, 0.0043, 0.211),
            (0.009 * k, 0.005, 0.211),
            0.00167 if not k else 0.00092,
            16,
        )
    finish(s, "air-emblem", lid)
    s = skin()
    mc_plane(s, "mc-screen", 0, 0.00485, 0.106, 0.34, 0.192, pi)
    mc_uv(finish(s, "air-feed", lid), [1])
    return computer


def air_counter(parent, pair=False):
    assembly = node("air-anchor", parent, laptops=2 if pair else 1, worktop=1.083)
    s = skin()
    # Radiused nose, aluminium edge band and inset returns share one arc.
    radius = 3.24 if pair else 2.63
    half = 0.389 if pair else 0.339

    def strip(key, points, half_angle=half):
        steps = 92
        offset = len(s["v"])
        rows = [
            [radial(a, r, z) for a in circle(-half_angle, half_angle, steps)] for r, z in [*points, points[0]]
        ]
        loft(s, key, [[(x, y + radius, z) for x, y, z in row] for row in rows], False)
        edges = [offset + i * (steps + 1) for i in range(len(points))]
        face(s, key, edges)
        face(s, key, [k + steps for k in edges[::-1]])

    for material_key, inner, outer, b, t, delta in [
        ("air-key", -0.152, 0.143, 0.008, 0.082, 0.044),
        ("air-night", -0.096, 0.114, 0.081, 1.008, 0.064),
        ("air-trim", 0.111, 0.118, 0.138, 0.162, 0.065),
        ("air-top", 0.114, 0.126, 0.193, 0.941, 0.065),
        ("mc-signal", 0.11, 0.122, 0.96, 0.979, 0.064),
        ("air-key", -0.227, 0.257, 0.992, 1.037, 0.016),
        ("air-trim", -0.305, 0.306, 1.033, 1.052, 0.001),
        ("air-top", -0.309, 0.311, 1.052, 1.083, 0),
    ]:
        r, q = radius + inner, radius + outer
        v = min(0.007, (q - r) * 0.14, (t - b) * 0.24)
        strip(
            material_key,
            [(r + v, b), (q - v, b), (q, b + v), (q, t - v), (q - v, t), (r + v, t), (r, t - v), (r, b + v)],
            half - delta,
        )
    for j in range(-19, 20):
        a = j * (half - 0.073) / 19
        x, y, z = radial(a, radius - 0.098, 0.501)
        box(s, "seal", (x, y + radius, z), (0.003, 0.008, 0.815), a)
    # A silver X on each laptop faces the webcast. Cables disappear into
    # recessed ports in the worktop, behind the visible face of the lid.
    for x in [-0.392, 0.392] if pair else [0.078]:
        a = x / radius * 0.52
        air_laptop(assembly, x, a)
        d = 1 if x > 0 else -1
        u = x + d * 0.248
        drum(s, "air-hood", 0.024, 1.082, 1.085, 32, (u, 0.127, 0))
        ring(s, "air-trim", 0.024, 1.085, 0.0017, 32, 8, (u, 0.127, 0))
        pipe(
            s,
            "seal",
            [
                (x + 0.174 * d, -0.038 + 0.176 * d * a, 1.093),
                (x + 0.242 * d, -0.037, 1.097),
                (u + 0.028 * d, 0.035, 1.087),
                (u, 0.119, 1.103),
                (u, 0.127, 1.077),
            ],
            0.0029,
            10,
        )
    # Partially visible confidence return below the working surface.
    box(s, "air-night", (0, 0.119, 0.668), (0.558, 0.035, 0.333), bevel=0.012)
    p = skin()
    mc_plane(p, "mc-screen", 0, 0.1374, 0.67, 0.526, 0.295, pi)
    mc_uv(finish(p, "air-return", assembly), [4])
    for d in (-1, 1):
        box(s, "air-anodised", (d * 0.261, 0.116, 0.667), (0.036, 0.039, 0.196), bevel=0.006)
        for j in range(6):
            box(s, "air-hood", (d * (0.321 + 0.009 * j), 0.079, 0.84), (0.003, 0.014, 0.077))
    finish(s, "air-desk", assembly)
    return assembly


def air_tripod(s, h, r, stages=3):
    # Twin legs mounted to a fluid head, spiked feet and a mid-level spreader.
    for i in range(3):
        a = i * tau / 3
        for k in range(stages):
            z0 = h * k / stages + 0.033
            z1 = h * (k + 1) / stages + 0.028
            x0 = r - (r - 0.044) * k / stages
            x1 = r - (r - 0.044) * (k + 1) / stages
            for d in (-1, 1):
                rod(
                    s,
                    "air-key",
                    radial(a, x0, z0, 0.021 * d),
                    radial(a, x1, z1, 0.021 * d),
                    0.007 + k * 0.0015,
                    16,
                )
            box(s, "air-anodised", radial(a, x0, z0), (0.069, 0.035, 0.048), a, 0.006)
            bolt(s, "air-night", a, x0 + 0.015, z0, 0.011, 0.023, n=18)
            bolt(s, "air-trim", a, x0 + 0.038, z0, 0.006, 0.001, n=6)
        rod(s, "air-key", radial(a, r - (r - 0.044) * 0.32, 0.324 * h), (0, 0, 0.241 * h), 0.012, 16)
        drum(s, "seal", 0.032, 0, 0.023, 22, radial(a, r, 0), 0.004)
    drum(s, "air-anodised", 0.039, 0.216 * h, 0.271 * h, 24, bevel=0.005)
    drum(s, "air-key", 0.091, h, h + 0.127, 48, bevel=0.008)
    for i in range(3):
        ring(s, "air-trim" if i == 0 else "seal", 0.091, h + 0.022 + i * 0.017, 0.003, 48, 8)


def air_camera(parent, location=(0, -4.412, 0)):
    s = skin()
    air_tripod(s, 1.354, 0.476)
    box(s, "air-key", (0, -0.031, 1.516), (0.16, 0.336, 0.086), bevel=0.012)
    for d in (-1, 1):
        rod(s, "air-anodised", (0.073 * d, -0.034, 1.502), (0.098 * d, -0.034, 1.502), 0.047, 28)
        pipe(
            s,
            "air-night",
            [(0.096 * d, -0.034, 1.502), (0.176 * d, -0.076, 1.484), (0.243 * d, -0.409, 1.311)],
            0.011,
            14,
        )
        rod(s, "seal", (0.236 * d, -0.367, 1.333), (0.271 * d, -0.542, 1.242), 0.021, 18)
    finish(s, "air-support", parent, location)
    body = node("air-camera", parent, (location[0], location[1], location[2] + 1.681), inferred=True)
    body.rotation_euler.x = -0.033
    s = skin()
    box(s, "air-key", (0, -0.064, 0), (0.226, 0.428, 0.255), bevel=0.024)
    for d in (-1, 1):
        box(s, "air-night", (d * 0.114, -0.07, 0.001), (0.018, 0.325, 0.172), bevel=0.008)
        for j in range(28):
            box(s, "air-anodised", (d * 0.124, -0.19 + j * 0.009, 0.052), (0.004, 0.003, 0.047))
        for j in range(6):
            rod(
                s,
                "seal",
                (d * 0.12, -0.202 + j * 0.019, -0.048),
                (d * 0.13, -0.202 + j * 0.019, -0.048),
                0.007,
                18,
            )
            rod(
                s,
                "mc-sea",
                (d * 0.125, -0.202 + j * 0.019, -0.021),
                (d * 0.126, -0.202 + j * 0.019, -0.021),
                0.0024,
                12,
            )
        for i in range(2):
            box(s, "air-anodised", (d * 0.069, 0.027 - 0.215 * i, 0.153), (0.023, 0.032, 0.078), bevel=0.009)
        rod(s, "seal", (d * 0.069, 0.041, 0.191), (d * 0.069, -0.202, 0.191), 0.016, 18)
    for j in range(5):
        x = 0.036 * (j - 2)
        rod(s, "air-trim", (x, -0.263, -0.058), (x, -0.298, -0.058), 0.012, 20)
        rod(s, "air-hood", (x, -0.291, -0.058), (x, -0.3, -0.058), 0.007, 16)
    # Rear monitor and tally, eyecup, side grip and umbilical.
    box(s, "air-night", (0, -0.257, 0.089), (0.307, 0.059, 0.21), bevel=0.01)
    box(s, "air-tally", (0, 0.111, 0.132), (0.069, 0.041, 0.02), bevel=0.005)
    box(s, "air-lens", (0, -0.288, 0.091), (0.283, 0.005, 0.17), bevel=0.002)
    for k in range(8):
        box(s, "air-trim", (-0.051 + 0.015 * k, -0.288, -0.005), (0.01, 0.006, 0.006))
    for j in range(2):
        pipe(
            s,
            "seal",
            [
                (j * 0.036, -0.3, -0.058),
                (0.043, -0.465, -0.206 + j * 0.033),
                (0.032 + 0.038 * j, -0.051, -0.362),
                (0.008, 0.013, -0.628),
                (0.025, -0.213, -1.286),
                (0.012, -0.43, -1.633),
            ],
            0.006 + j * 0.002,
            10,
        )
    finish(s, "air-head", body)
    s = skin()
    # Optical axis points straight up while modelling the turned elements.
    turn(
        s,
        "air-night",
        [
            (0.092, 0.124),
            (0.118, 0.147),
            (0.118, 0.226),
            (0.105, 0.241),
            (0.105, 0.299),
            (0.123, 0.319),
            (0.123, 0.361),
            (0.11, 0.369),
            (0.1, 0.354),
            (0.1, 0.33),
        ],
        80,
    )
    for j, (z, r) in enumerate(
        [(0.151, 0.118), (0.216, 0.118), (0.255, 0.106), (0.29, 0.106), (0.325, 0.123), (0.353, 0.123)]
    ):
        ring(s, "air-trim" if j == 3 else "seal", r, z, 0.003, 80, 8)
        if j % 2 == 0:
            for k in range(84):
                a = tau * k / 84
                box(s, "seal", radial(a, r, z + 0.013), (0.003, 0.004, 0.018), a, 0.0005)
    turn(
        s,
        "air-lens",
        [(0.102, 0.33), (0.09, 0.339), (0.075, 0.344), (0.048, 0.349), (0.02, 0.351), (0, 0.352)],
        104,
    )
    glass = finish(s, "air-lens-stack", body)
    glass.rotation_euler.x = -pi / 2


def air_lamps(parent, width, depth):
    s = skin()
    air_tripod(s, 1.682, 0.382)
    rod(s, "seal", (0, 0, 1.74), (0, 0, 2.106), 0.025, 26)
    for d in (-1, 1):
        sb_line(s, "air-anodised", (0, 0, 2.08), (0.366 * d, 0, 2.08), 0.032)
        sb_line(s, "air-anodised", (0.362 * d, 0, 2.073), (0.362 * d, 0, 2.441), 0.032)
        rod(s, "air-night", (0.326 * d, 0, 2.414), (0.399 * d, 0, 2.414), 0.028, 24)
    lamp = finish(s, "air-lamp-1", parent, (-width, depth, 0), -0.695)
    s = skin()
    box(s, "air-night", (0, 0, 0), (0.688, 0.087, 0.42), bevel=0.019)
    box(s, "air-diffuser", (0, 0.045, 0), (0.638, 0.016, 0.379), bevel=0.006)
    for j in range(46):
        box(s, "air-anodised", ((j - 22.5) * 0.014, -0.055, 0), (0.006, 0.032, 0.334), bevel=0.002)
    for d in (-1, 1):
        box(s, "air-anodised", (0, 0.13, 0.242 * d), (0.665, 0.176, 0.011), tilt=0.356 * d)
        box(s, "air-night", (0.373 * d, 0.126, 0), (0.014, 0.185, 0.403), az=-0.44 * d)
    box(s, "air-night", (0, -0.093, 0), (0.275, 0.064, 0.18), bevel=0.012)
    box(s, "mc-signal", (0.035, -0.126, 0), (0.124, 0.005, 0.075))
    for k in range(2):
        rod(s, "air-trim", (-0.07, -0.112, 0.03 - 0.06 * k), (-0.07, -0.143, 0.03 - 0.06 * k), 0.019, 20)
    finish(s, "air-softbox", lamp, (0, 0, 2.414)).rotation_euler.x = -0.307
    sb_link(lamp, parent, "air-lamp", 2, (width, depth, 0), 0.695)
