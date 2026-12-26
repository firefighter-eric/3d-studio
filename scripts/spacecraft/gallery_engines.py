"""Three exterior studies for the Starbase lobby, in metres, +Z up.

The common bell diameter is a picture scale. Individual silhouettes, projecting
elbows, sheet-metal jackets and loose cable runs were traced from the front
and oblique views. No internal components or engineering plans are represented.
"""

finishes.update(
    {
        "eg-ceramic": ("31353e", 0.437, 0.366),
        "eg-soft": ("20232a", 0.386, 0.49),
        "eg-trim": ("918a8a", 0.775, 0.313),
        "eg-foil": ("c2c3c9", 0.684, 0.336),
        "eg-stain": ("604c40", 0.71, 0.521),
        "eg-oil": ("473834", 0.732, 0.52),
        "eg-copper": ("895946", 0.698, 0.453),
        "eg-enamel": ("c42a20", 0.213, 0.337),
        "eg-cord": ("202733", 0.148, 0.576),
        "eg-orange": ("f05a2a", 0.14, 0.412),
        "eg-tape": ("caab66", 0.452, 0.464),
        "eg-cap": ("205a82", 0.384, 0.411),
        "eg-iris": ("89b0bf", 0.579, 0.446),
        "eg-box": ("878773", 0.385, 0.461),
        "eg-bell": ("ffffff", 0.372, 0.461),
        "eg-bright": ("d7d8dc", 0.821, 0.249),
    }
)


def eg_coating():
    shader = mc_shader("eg-bell")
    tree = material("eg-bell").node_tree
    tex = tree.nodes.new(type="ShaderNodeTexImage")
    tex.image = bpy.data.images.load(GALLERY_MAP, check_existing=False)
    tex.image.pack()
    tex.location = (-699, 338)
    tree.links.new(tex.outputs["Color"], shader.inputs["Base Color"])


def eg_bell(parent, g):
    s = skin()
    # Keep the subtly flared exit, short rolled edge and reverse skin.
    h = [1.033, 1.043, 1.066][g - 1]
    profile = []
    for t in circle(0, 1, 28):
        r = 0.594 - (0.061 * t + 0.275 * t * t - 0.083 * t * t * t)
        profile.append((r, h * t))
    count = 108
    turn(s, "eg-bell", profile, count)
    obj = finish(s, "eg-bell-" + str(g), parent, rimDiameter=1.188)
    uv = []
    for j in range(len(profile) - 1):
        for i in range(count):
            u, v = i / count, 1 - (g - (4 + 632 * j / (len(profile) - 1)) / 640) / 3
            u1, v1 = (i + 1) / count, v + 632 / (640 * 3 * (len(profile) - 1))
            uv.extend([u, v, u1, v, u1, v1, u, v1])
    obj.data.uv_layers.new(name="Burnish").data.foreach_set("uv", uv)
    s = skin()
    key = ["eg-oil", "eg-stain", "eg-ceramic"][g - 1]
    turn(
        s,
        "heat",
        [(0.103, 1.267), (0.187, 1.181), (0.29, 1.057)] + [(r - 0.013, z) for r, z in profile[::-2]],
        80,
    )
    turn(s, key, [(0.58, 0.012), (0.58, 0.001), (0.593, 0), (0.595, 0.002), (0.595, 0.014)], count)
    drum(s, "shadow", 0.106, 1.244, 1.268, 32)
    for z, r, w in [(h - 0.073, 0.377, 0.006), (h - 0.052, 0.364, 0.005), (h - 0.012, 0.347, 0.006)]:
        ring(s, key, r, z, w, 80, 6)
    turn(s, key, [(0.342, h - 0.009), (0.338, h + 0.014), (0.349, 1.091), (0.224, 1.237)], 72)
    ring(s, key, 0.338, 1.086, 0.033 if g == 3 else 0.026, 76, 10)
    finish(s, "eg-lip-" + str(g), parent)


def eg_flange(s, at, r, z, qty, depth=0.033, key="eg-trim"):
    drum(s, key, r, z - depth, z, 36, at, 0.006)
    ring(s, "eg-oil", r - 0.003, z - depth * 0.56, 0.0041, 32, 5, at)
    for i in range(qty):
        a = i * tau / qty
        x, y, _ = radial(a, r - 0.019, 0)
        drum(s, "eg-bright", 0.011, z - 0.001, z + 0.012, 6, (at[0] + x, at[1] + y, at[2]))


def eg_studs(s, p, v, r, n=12):
    q = Vector(v).normalized()
    t = q.cross(Vector((0, 0, 1))).normalized()
    u = q.cross(t)
    p = Vector(p)
    rod(s, "eg-trim", p - q * 0.028, p, r, 24)
    for i in range(n):
        a = tau * i / n
        b = p + (r - 0.012) * (t * cos(a) + u * sin(a))
        rod(s, "eg-bright", b, b + q * 0.014, 0.0078, 6)


def eg_cap(s, dx, z, key, colour, r=0.107):
    at = (dx, 0, 0)
    drum(s, key, r + 0.043, z - 0.171, z - 0.141, 38, at, 0.009)
    drum(s, key, r + 0.014, z - 0.166, z - 0.083, 44, at, 0.005)
    drum(s, "eg-foil", r, z - 0.097, z - 0.012, 52, at, 0.004)
    drum(s, colour, r * 0.918, z - 0.015, z + 0.012, 44, at, 0.005)
    ring(s, "eg-trim", r - 0.002, z - 0.085, 0.004, 40, 7, at)
    for j in range(16):
        x, y, _ = radial(tau * j / 16, r + 0.024, 0)
        drum(s, "eg-bright", 0.0067, z - 0.142, z - 0.09, 8, (dx + x, y, 0))
        drum(s, "eg-trim", 0.013, z - 0.133, z - 0.123, 6, (dx + x, y, 0))


def eg_robes(s, path, r, key="eg-foil", steps=18):
    # Uneven metallic quilted wrap seen on the earlier examples.
    a, b = map(Vector, path)
    points = [a.lerp(b, i / steps) for i in range(steps + 1)]
    radii = [r * (1 + 0.059 * sin(10.886 * j) + 0.025 * cos(8.31 * j)) for j in range(steps + 1)]
    tube(s, key, points, radii, 12)
    for t in (0.06, 0.12, 0.769, 0.932):
        rod(s, "eg-trim", a.lerp(b, t), a.lerp(b, t + 0.022), r * 1.061, 16)


def eg_three(motor):
    s = skin()
    # Side can projects above the right edge of the black diaphragm.
    turn(
        s,
        "eg-ceramic",
        [
            (0.342, 1.068),
            (0.303, 1.142),
            (0.244, 1.231),
            (0.204, 1.281),
            (0.197, 1.32),
            (0.136, 1.393),
            (0.129, 1.446),
            (0.16, 1.51),
            (0.198, 1.536),
            (0.203, 1.677),
            (0.266, 1.71),
            (0.269, 1.739),
            (0.215, 1.753),
            (0.198, 1.817),
            (0.285, 1.866),
            (0.257, 1.914),
            (0.16, 2.084),
            (0.144, 2.186),
            (0.17, 2.213),
            (0.16, 2.356),
            (0.179, 2.404),
            (0.149, 2.454),
        ],
        48,
    )
    turn(s, "eg-soft", [(0.17, 1.48), (0.197, 1.511), (0.19, 1.538), (0.183, 1.555)], 46)
    side = (0.383, 0.041, 0)
    turn(
        s,
        "eg-ceramic",
        [
            (0.038, 1.201),
            (0.089, 1.234),
            (0.118, 1.3),
            (0.109, 1.455),
            (0.125, 1.526),
            (0.111, 1.592),
            (0.12, 1.664),
            (0.119, 1.723),
            (0.181, 1.801),
            (0.182, 1.878),
            (0.13, 1.963),
            (0.122, 2.049),
            (0.082, 2.08),
        ],
        38,
        side,
    )
    for r, z in [(0.215, 1.279), (0.188, 1.544), (0.236, 1.715), (0.176, 1.995), (0.173, 2.379)]:
        ring(s, "eg-ceramic", r, z, 0.025, 46, 8)
    drum(s, "eg-ceramic", 0.276, 1.768, 1.867, 66, bevel=0.012)
    drum(s, "eg-ceramic", 0.18, 1.769, 1.867, 44, side, 0.008)
    box(s, "eg-ceramic", (0.191, 0.018, 1.815), (0.36, 0.313, 0.089), bevel=0.028)
    for z in (1.777, 1.826, 1.865):
        ring(s, "eg-soft", 0.275, z, 0.005, 68, 6)
        ring(s, "eg-soft", 0.18, z, 0.005, 36, 6, side)
    eg_flange(s, origin, 0.244, 1.906, 24)
    eg_flange(s, origin, 0.193, 2.426, 16, key="eg-ceramic")
    eg_cap(s, 0, 2.642, "eg-ceramic", "eg-soft", 0.109)
    for j in range(7):
        a = tau * j / 7 - 0.294
        bolt(s, "eg-soft", a, 0.15, 2.287, 0.056, 0.054, n=16)
        bolt(s, "eg-trim", a, 0.201, 2.287, 0.043, 0.009, n=16)
        bolt(s, "air-hood", a, 0.208, 2.287, 0.037, 0.019, n=12)
        bolt(s, "eg-trim", a, 0.225, 2.287, 0.022, 0.004, n=8)
    for z in (1.367, 1.427, 1.952):
        ring(s, "titanium", 0.152, z, 0.006, 36, 6)
    for k in range(4):
        bolt(s, "eg-trim", -0.96 + 0.48 * k, 0.185, 1.981, 0.029, 0.048, n=14)
        bolt(s, "eg-soft", -0.96 + 0.48 * k, 0.231, 1.981, 0.016, 0.004, n=14)
    finish(s, "eg-cast-jackets", motor)
    s = skin()
    pipe(
        s,
        "eg-ceramic",
        [(0.378, 0.027, 1.275), (0.381, -0.01, 1.241), (0.278, -0.076, 1.249), (0.121, 0.002, 1.269)],
        0.077,
        18,
    )
    pipe(
        s,
        "eg-ceramic",
        [
            (0, -0.191, 1.32),
            (0.155, -0.197, 1.32),
            (0.219, -0.202, 1.378),
            (0.331, -0.201, 1.685),
            (0.479, -0.168, 2.038),
            (0.509, -0.113, 2.082),
            (0.489, 0.005, 2.088),
            (0.392, 0.046, 2.013),
        ],
        0.054,
        20,
    )
    eg_studs(s, (0.497, -0.12, 2.069), (0.032, -1, 0.12), 0.09)
    ring(s, "eg-ceramic", 0.401, 1.321, 0.045, 60, 8, (-0.199, 0.144, 0), arc=(0.47, 0.84))
    pipe(
        s,
        "eg-soft",
        [
            (0.125, -0.109, 1.546),
            (0.276, -0.17, 1.41),
            (0.353, -0.127, 1.31),
            (0.353, -0.116, 1.139),
            (0.276, -0.077, 1.096),
        ],
        0.015,
        10,
    )
    pipe(
        s,
        "eg-ceramic",
        [(-0.31, 0.05, 1.11), (-0.295, 0.105, 1.292), (-0.116, 0.107, 1.452), (-0.104, 0.093, 1.706)],
        0.024,
        10,
    )
    pipe(s, "eg-ceramic", [(0.158, 0.059, 1.454), (0.39, 0.132, 1.513), (0.387, 0.122, 1.769)], 0.03, 12)
    box(s, "eg-trim", (0.266, -0.117, 2.036), (0.164, 0.156, 0.19), bevel=0.009)
    for i in range(4):
        for k in range(3):
            box(
                s,
                "eg-bright" if i % 2 else "eg-foil",
                (0.213 + 0.034 * i, -0.2, 1.972 + 0.054 * k),
                (0.03, 0.018, 0.044),
                bevel=0.003,
            )
    pipe(
        s,
        "eg-bright",
        [(0.151, -0.041, 2.297), (0.336, -0.061, 2.293), (0.351, -0.095, 2.211), (0.351, -0.142, 2.022)],
        0.013,
        12,
    )
    eg_studs(s, (0.348, -0.217, 2.006), (0, -1, 0), 0.066, 10)
    drum(s, "eg-trim", 0.081, 2.027, 2.163, 24, (0.386, 0.037, 0), 0.007)
    drum(s, "eg-cap", 0.074, 2.148, 2.188, 24, (0.386, 0.037, 0), 0.007)
    ring(s, "eg-soft", 0.079, 2.17, 0.006, 30, 6, (0.386, 0.037, 0))
    finish(s, "eg-swept-elbow", motor)


def eg_early(motor, g):
    s = skin()
    key = "eg-oil" if g == 1 else "eg-stain"
    shell = "eg-soft" if g == 1 else "sb-shoe"
    cap = "eg-foil" if g == 1 else "eg-trim"
    turn(
        s,
        shell,
        [
            (0.337, 1.068),
            (0.315, 1.117),
            (0.203, 1.265),
            (0.201, 1.323),
            (0.164, 1.366),
            (0.169, 1.477),
            (0.197, 1.514),
            (0.204, 1.676),
            (0.241, 1.726),
            (0.16, 1.788),
            (0.151, 1.934),
            (0.25, 2.042),
            (0.22, 2.283),
            (0.183, 2.404),
            (0.111 if g == 2 else 0.183, 2.554),
            (0.087 if g == 2 else 0.118, 2.716),
        ],
        40,
    )
    for r, z, w in [
        (0.19, 1.332, 0.047),
        (0.204, 1.546, 0.036),
        (0.236, 1.601, 0.04),
        (0.212, 1.753, 0.032),
        (0.218, 1.814, 0.058),
        (0.211, 2.221, 0.036),
        (0.21, 2.392, 0.025),
        (0.108 if g == 2 else 0.162, 2.493, 0.014),
    ]:
        ring(s, key, r, z, w, 48, 8)
    eg_flange(s, origin, 0.274, 1.867, 18, key=key)
    eg_flange(s, origin, 0.236, 2.086, 12, key=cap)
    at = (0.397, 0.018, 0)
    turn(
        s,
        key,
        [
            (0.031, 1.253),
            (0.106, 1.303),
            (0.12, 1.421),
            (0.135, 1.544),
            (0.108, 1.659),
            (0.137, 1.705),
            (0.139, 1.834),
            (0.126, 1.906),
            (0.103, 2.079),
        ],
        38,
        at,
    )
    for i, (r, z) in enumerate(
        [(0.136, 1.42), (0.151, 1.656), (0.158, 1.764), (0.147, 1.859), (0.146, 2.022)]
    ):
        eg_flange(s, at, r, z, 12, 0.029, cap if i % 2 == 0 else key)
    ring(s, key, 0.158, 1.781, 0.041, 38, 8, at)
    rod(s, cap, (0.322, -0.063, 1.822), (0.207, -0.12, 1.847), 0.098, 16)
    pipe(
        s,
        key,
        [(0.391, 0.039, 1.403), (0.402, 0.018, 1.244), (0.29, 0.003, 1.273), (0.083, -0.007, 1.364)],
        0.073,
        16,
    )
    for k in range(11):
        a = tau * k / 11
        p = radial(a, 0.119, 1.435)
        rod(s, "eg-trim", (0.397 + p[0], 0.018 + p[1], p[2]), (0.397 + p[0], 0.018 + p[1], 1.622), 0.011, 8)
    # Larger sleeve slants across the pump side of both early assemblies.
    elbow1 = (0.047, -0.321, 1.328)
    elbow2 = (0.409, -0.314, 1.882)
    pipe(
        s,
        key,
        [
            (-0.04, -0.096, 1.31),
            (-0.01, -0.319, 1.303),
            elbow1,
            elbow2,
            (0.475, -0.206, 1.98),
            (0.416, 0.012, 1.965),
        ],
        0.069,
        16,
    )
    a, b = map(Vector, (elbow1, elbow2))
    if g == 1:
        eg_robes(s, [a.lerp(b, 0.16), a.lerp(b, 0.84)], 0.087)
    else:
        rod(s, "eg-foil", a.lerp(b, 0.201), a.lerp(b, 0.834), 0.08, 20)
        eg_robes(s, [a.lerp(b, 0.82), b], 0.072, steps=10)
        sb_line(
            s,
            "eg-tape",
            a.lerp(b, 0.681) + Vector((0, -0.082, 0)),
            a.lerp(b, 0.8) + Vector((0, -0.082, 0)),
            0.017,
            0.002,
        )
    for t, r in [(0.04, 0.089), (0.212, 0.094), (0.796, 0.094), (0.98, 0.081)]:
        rod(s, "eg-trim", a.lerp(b, t - 0.021), a.lerp(b, t + 0.018), r, 22)
    eg_studs(s, (0.032, -0.292, 1.314), (-0.58, -0.091, -0.86), 0.094)
    eg_studs(s, (0.438, -0.18, 1.938), (0.183, -1, 0.07), 0.086)
    finish(s, "eg-accessories-" + str(g), motor)
    s = skin()
    # Side-by-side castings and insulation, with small repeating clamp blocks.
    for d in (-1, 1):
        x = 0.214 * d
        drum(s, cap, 0.103, 1.934, 2.376, 24, (x, 0.048, 0), 0.018)
        for k in range(4):
            ring(s, "eg-oil", 0.107, 2.02 + k * 0.092, 0.009, 26, 6, (x, 0.048, 0))
        pipe(
            s,
            key,
            [
                (0.071 * d, 0.136, 1.305),
                (x, 0.266, 1.437),
                (0.33 * d, 0.17, 1.779),
                (0.31 * d, 0.089, 2.171),
                (x, 0.04, 2.396),
                (0.012, 0.077, 2.494),
            ],
            0.053,
            12,
        )
        box(s, "eg-trim", (d * 0.213, 0.235, 2.047), (0.162, 0.091, 0.197), bevel=0.011)
        for i in range(4):
            rod(
                s,
                "eg-bright",
                (0.086 * d, 0.282, 1.991 + 0.033 * i),
                (0.236 * d, 0.282, 1.991 + 0.033 * i),
                0.008,
                8,
            )
    eg_cap(s, 0, 2.621 if g == 2 else 2.825, "eg-ceramic", "eg-enamel" if g == 2 else "eg-oil")
    if g == 2:
        drum(s, "eg-cap", 0.116, 2.743, 2.782, 30)
        drum(s, "eg-enamel", 0.124, 2.774, 2.806, 32, bevel=0.011)
        drum(s, "eg-enamel", 0.102, 2.187, 2.241, 30, (0.443, -0.003, 0), 0.024)
        drum(s, "eg-soft", 0.092, 2.058, 2.196, 32, (0.443, -0.003, 0))
        box(s, "eg-box", (0.022, -0.32, 2.193), (0.192, 0.132, 0.222), bevel=0.014)
        for k in (-1, 1):
            for j in (-1, 1):
                sb_line(
                    s, "sb-cap", (0.022, -0.386, 2.193), (0.022 + k * 0.091, -0.386, 2.193 + j * 0.091), 0.007
                )
        for j in range(3):
            rod(s, "seal", (0.022, -0.384, 2.151 + j * 0.042), (0.022, -0.4, 2.151 + j * 0.042), 0.013, 14)
        box(s, "eg-trim", (-0.325, -0.178, 1.576), (0.163, 0.106, 0.162), bevel=0.015)
        pipe(
            s,
            "steel",
            [
                (-0.324, -0.176, 1.603),
                (-0.358, -0.183, 1.819),
                (-0.354, -0.189, 2.261),
                (-0.31, -0.196, 2.466),
                (0.116, -0.191, 2.511),
                (0.282, -0.021, 2.39),
            ],
            0.029,
            14,
        )
    else:
        # Asymmetric plate and conspicuous broad jacket on the right.
        box(s, "eg-foil", (0, -0.023, 2.813), (0.539, 0.371, 0.047), az=0.216, bevel=0.013, tilt=0.021)
        turn(s, "eg-oil", [(0.066, 2.794), (0.074, 2.856), (0.029, 2.898), (0, 2.898)], 24)
        for d in (-1, 1):
            pipe(
                s,
                "eg-trim",
                [(0.299 * d, -0.043, 1.373), (0.489 * d, -0.083, 1.252), (0.354 * d, -0.163, 1.118)],
                0.013,
                10,
            )
            for k in range(3):
                box(s, "eg-trim", (0.4 * d, -0.064, 1.175 + k * 0.042), (0.119, 0.157, 0.009), az=d * 0.44)
        eg_robes(s, [(0.463, 0.027, 1.96), (0.407, 0.029, 2.566)], 0.094)
        pipe(
            s,
            "eg-foil",
            [(0.462, 0, 2.067), (0.441, -0.014, 2.667), (0.27, -0.063, 2.706), (0.218, -0.161, 2.734)],
            0.057,
            16,
        )
        for i in range(3):
            pipe(
                s,
                "eg-trim",
                [
                    (0.173, 0.066, 2.697),
                    (0.483, 0.075 + i * 0.029, 2.723),
                    (0.601, 0.051 + i * 0.029, 2.809),
                    (0.61, 0.052 + i * 0.029, 2.942),
                ],
                0.008,
                9,
            )
            rod(
                s,
                "eg-copper",
                (0.609, 0.053 + i * 0.029, 2.902),
                (0.612, 0.053 + i * 0.029, 2.984),
                0.016,
                10,
            )
        for d in (-1, 1):
            pipe(
                s,
                "eg-foil",
                [
                    (-0.446, 0.043, 1.836 + d * 0.032),
                    (-0.489, -0.197, 1.871 + d * 0.032),
                    (-0.261, -0.322, 1.918 + d * 0.032),
                    (-0.076, -0.351, 2.037 + d * 0.032),
                    (0.231, -0.349, 2.037 + d * 0.032),
                    (0.409, -0.157, 2.066 + d * 0.032),
                ],
                0.022,
                14,
            )
        box(s, "eg-foil", (-0.243, -0.191, 1.39), (0.247, 0.136, 0.177), bevel=0.023)
        box(s, "eg-trim", (-0.087, -0.182, 2.654), (0.516, 0.187, 0.071), bevel=0.019)
        for i in range(2):
            pipe(
                s,
                "eg-bright",
                [
                    (-0.32, -0.105, 2.58),
                    (-0.516, -0.063, 2.63),
                    (-0.387, -0.087, 2.732 + 0.047 * i),
                    (0.317, -0.087, 2.721 + 0.047 * i),
                    (0.446, 0.014, 2.505),
                ],
                0.016,
                12,
            )
    finish(s, "eg-crown-" + str(g), motor)
    eg_harness(motor, g)


def eg_harness(motor, g):
    s = skin()
    # Bundles follow the changing silhouette rather than a constant radius.
    exposed = [
        (0.163, 1.237),
        (0.292, 1.471),
        (0.245, 1.755),
        (0.295, 1.967),
        (0.338, 2.304),
        (0.242, 2.572),
        (0.083, 2.472 if g == 2 else 2.714),
    ]
    for j in range(21 if g == 1 else 10):
        angle = tau * j / (21 if g == 1 else 10)
        branch = []
        for k, (r, z) in enumerate(exposed):
            branch.append(
                radial(
                    angle + 0.253 * cos(0.74 * j + 2 * k),
                    r + 0.052 * sin(5.13 * j + k) + 0.047,
                    z + 0.048 * sin(5 * j + k),
                )
            )
        for m in range(2 if g == 1 and j % 3 != 0 else 1):
            offset = 0.017 * m
            points = [(x + offset, y + offset, z) for x, y, z in branch]
            pipe(s, ["eg-foil", "eg-cord", "steel", "eg-bright"][j % 4], points, 0.006 + 0.002 * (j % 3), 7)
        for k in [1, 3, 5]:
            a, b = map(Vector, branch[k : k + 2])
            rod(s, "eg-trim", a.lerp(b, 0.33), a.lerp(b, 0.451), 0.016, 9)
            rod(s, "eg-tape" if j % 5 == 0 else "eg-bright", a.lerp(b, 0.411), a.lerp(b, 0.439), 0.018, 8)
    # Red wrapped looms and white tags distinguish the centre exhibit.
    if g == 2:
        for path in [
            [
                (-0.051, -0.191, 1.454),
                (-0.441, -0.137, 1.489),
                (-0.415, -0.159, 1.617),
                (-0.326, -0.204, 1.924),
                (-0.424, -0.139, 2.309),
                (-0.351, -0.173, 2.392),
                (-0.024, -0.224, 2.472),
                (0.162, -0.159, 2.447),
                (0.147, -0.111, 2.283),
            ],
            [
                (0.292, -0.131, 1.409),
                (0.282, -0.259, 1.724),
                (0.18, -0.244, 2.053),
                (0.471, -0.155, 2.102),
                (0.505, 0.058, 1.989),
            ],
            [
                (0.115, -0.243, 2.403),
                (-0.087, -0.353, 2.409),
                (-0.138, -0.337, 2.188),
                (-0.375, -0.122, 2.211),
            ],
        ]:
            pipe(s, "eg-enamel", path, 0.017, 10)
            for a, b in zip(path, path[1:]):
                a, b = Vector(a), Vector(b)
                rod(s, "mc-wall", a.lerp(b, 0.417), a.lerp(b, 0.537), 0.019, 9)
                rod(s, "eg-orange", a.lerp(b, 0.54), a.lerp(b, 0.672), 0.018, 9)
    else:
        for j in range(6):
            z = 1.466 + 0.192 * j
            d = (-1) ** j
            pipe(
                s,
                "eg-trim",
                [
                    (-0.28, -0.046, z - 0.174),
                    (-0.479, -0.082, z),
                    (-0.332, -0.183, z + 0.2),
                    (0.119 * d, -0.296, z + 0.183),
                    (0.241, -0.146, z + 0.078),
                ],
                0.012,
                8,
            )
            for k in range(4):
                x = -0.374 + 0.028 * k
                rod(s, "eg-foil", (x, -0.223, z), (x, -0.283, z), 0.0134, 8)
                rod(s, "eg-oil", (x, -0.283, z), (x, -0.29, z), 0.0082, 8)
    finish(s, "eg-loom-" + str(g), motor)


def eg_compare_serial(motor, g):
    # Only emerge in the comparison pose. The SN on the reference photograph
    # does not establish the identity of the engines exhibited in December.
    s = skin()

    def ink(digit, x, y):
        if digit == "1":
            return abs(x) < 0.128 or (y < 0.119 and abs(x) < 0.354) or (x < 0 and x > -0.32 and y > 0.845)
        if digit == "5":
            arc = ((x + 0.03) / 0.479) ** 2 + ((y - 0.32) / 0.324) ** 2
            return (
                (0.917 > y > 0.547 and -0.425 < x < -0.206)
                or (y > 0.853 and -0.425 < x < 0.429)
                or (0.32 < arc < 1 and (x > -0.19 or y < 0.267))
            )
        if digit == "9":
            x, y = -x, 1 - y
        o = ((x - 0.014) / 0.447) ** 2 + ((y - 0.334) / 0.336) ** 2
        b = (x / 0.439) ** 2 + ((y - 0.536) / 0.464) ** 2
        return (0.26 < o < 1 or (0.339 < b < 1 and (x < -0.208 or y > 0.755))) and abs(x) > 0.017

    serial = "569" if g == 2 else "1"
    for j, digit in enumerate(serial):
        for v in range(41):
            for u in range(37):
                if not ink(digit, (u - 18) / 37, (v + 0.5) / 41):
                    continue
                x = ((j - (len(serial) - 1) / 2) * 0.293) + (u - 18) * 0.00773 + (0.423 if g == 3 else 0)
                z = 0.814 + (v - 20) * 0.00367
                rows = []
                for level in [z - 0.001835, z + 0.001835]:
                    t = level / (1.043 if g == 2 else 1.066)
                    r = 0.5951 - (0.061 * t + 0.275 * t * t - 0.083 * t * t * t)
                    rows.append([radial(x + sign * 0.003865, r, level) for sign in (-1, 1)])
                loft(s, "enamel", rows, False)
    finish(
        s,
        "eg-reference-number-" + str(g),
        motor,
        (0, 0.009, 0),
        inspectionOffset=[0, 0, 0.009],
        referenceNumber=serial,
    )


def eg_junctions(motor, g):
    s = skin()
    for i in range(9 if g == 1 else 5):
        a = tau * i / (9 if g == 1 else 5) + 0.13
        z = 1.551 + 0.828 * (0.5 + 0.5 * sin(i * 2.435))
        r = 0.321 if g == 1 else 0.264
        plate(s, "eg-trim", a, r, z, 0.112, 0.226, 0.082, 0.012)
        for j in (-1, 1):
            plate(s, "eg-bright", a, r + 0.045, z + 0.079 * j, 0.137, 0.013, 0.018, 0.004)
            for k in (-1, 1):
                bolt(s, "eg-oil", a, r + 0.053, z + 0.079 * j, 0.006, 0.009, 0.047 * k)
            bolt(s, "eg-trim", a, r + 0.031, z + 0.033 * j, 0.024, 0.043, 0.013 * j, n=12)
            bolt(s, "eg-cord", a, r + 0.068, z + 0.033 * j, 0.013, 0.02, 0.013 * j, n=10)
            angles = [a, a + j * 0.112, a + j * 0.528, a + j * 0.611, a + j * 0.681]
            heights = [z + 0.033 * j, z + 0.084 * j, z + 0.106 * j, z + 0.229 * j, z + 0.291 * j]
            rg = [r + 0.082, r + 0.119, r + 0.1, r + 0.028, r - 0.078]
            pipe(
                s,
                ["eg-cord", "eg-foil", "titanium"][(i + j) % 3],
                [radial(b, t, l) for b, t, l in zip(angles, rg, heights)],
                0.007,
                7,
            )
    if g == 1:
        # Crimped silver jackets, small plugs, tied bundles and a short ladder.
        for i, (x, z, w) in enumerate(
            [(-0.131, 2.009, 0.159), (0.069, 2.046, 0.173), (-0.012, 2.261, 0.077), (-0.209, 1.639, 0.099)]
        ):
            box(s, "eg-foil", (x, -0.316, z), (w, 0.138, 0.177), 0.037 * i, 0.026)
            for j in range(4):
                box(s, "eg-bright", (x, -0.386, z + 0.042 * j - 0.064), (w * 0.85, 0.004, 0.007), tilt=0.263)
            for j in (-1, 1):
                rod(
                    s,
                    "eg-oil",
                    (x + 0.031 * j, -0.345, z - 0.074),
                    (x + 0.031 * j, -0.345, z - 0.129),
                    0.019,
                    8,
                )
        for i in range(12):
            x = (i - 6) * 0.037
            pipe(
                s,
                "eg-foil" if i % 3 else "eg-cord",
                [
                    (x - 0.092, -0.125, 1.342),
                    (x - 0.13, -0.233, 1.45 + 0.058 * sin(4 * i)),
                    (x - 0.012, -0.361, 1.59),
                    (x + 0.051, -0.347, 1.76 + 0.073 * sin(i)),
                    (x + 0.10, -0.304, 1.845),
                    (x, -0.182, 2.179),
                ],
                0.004 + 0.001 * (i % 4),
                6,
            )
        for i in range(2):
            x = (i * 2 - 1) * 0.224
            sb_line(s, "eg-trim", (x, -0.175, 2.406), (x, -0.212, 2.712), 0.023)
            sb_line(s, "eg-trim", (x, -0.213, 2.696), (0.435 * (i * 2 - 1), -0.097, 2.428), 0.021)
            sb_line(s, "eg-trim", (x, -0.227, 2.448), (-x, -0.232, 2.486), 0.026)
            for j in range(9):
                rod(
                    s,
                    "eg-soft",
                    (x * (1 - j * 0.214), -0.249, 2.452 + 0.004 * j),
                    (x * (1 - j * 0.214), -0.256, 2.452 + 0.004 * j),
                    0.0063,
                    8,
                )
        for j in range(3):
            z = 2.407 + 0.045 * j
            pipe(
                s,
                "steel",
                [
                    (-0.436, -0.042, z - 0.169),
                    (-0.261, -0.286, z),
                    (0.19, -0.242, z - 0.016),
                    (0.421, -0.14, z - 0.164),
                ],
                0.012,
                9,
            )
    elif g == 2:
        for j in range(6):
            x = -0.261 + 0.069 * j
            pipe(
                s,
                "eg-bright",
                [
                    (x, -0.177, 1.766),
                    (x - 0.018, -0.259, 1.914),
                    (x - 0.038, -0.308, 1.981),
                    (-0.06, -0.282, 2.128),
                ],
                0.006,
                7,
            )
            rod(s, "eg-foil", (x, -0.251, 1.867), (x, -0.266, 1.913), 0.012, 12)
    finish(s, "eg-connectors-" + str(g), motor)


def eg_looms_close(motor, g):
    # Small independently clocked clamp boxes and slack leads, visible at the
    # top of the two older engines. Leave a clear band above the 2nd crown.
    s = skin()
    for k in range(7 if g == 2 else 10):
        a = -1.49 + k * 0.423
        z = (2.372 if g == 2 else 2.593) + 0.042 * sin(4.18 * k)
        r = 0.258 if g == 2 else 0.277
        plate(s, "eg-trim", a, r, z, 0.104, 0.092, 0.087, 0.007)
        for j in (-1, 1):
            bolt(s, "eg-foil", a, r + 0.034, z, 0.019, 0.059, 0.025 * j, n=10)
            bolt(s, "eg-oil", a, r + 0.087, z, 0.014, 0.01, 0.025 * j, n=10)
            pipe(
                s,
                "eg-bright" if j > 0 else "eg-cord",
                [
                    radial(a, r + 0.092, z, 0.025 * j),
                    radial(a, r + 0.138, z + 0.065, 0.03 * j),
                    radial(a + 0.34 * j, r + 0.092, z + 0.047, 0.015 * j),
                    radial(a + 0.672 * j, r + 0.08, z - 0.03),
                    radial(a + 0.422 * j, r - 0.005, z - 0.173),
                ],
                0.007,
                7,
            )
    if g == 2:
        bottom = 2.48
        drum(s, "eg-soft", 0.116, bottom, bottom + 0.222, 36)
        eg_flange(s, origin, 0.132, 2.529, 10, key="eg-ceramic")
        eg_robes(s, [(0, 0, 2.54), (0, 0, 2.75)], 0.125, steps=18)
        for k in range(3):
            ring(s, "eg-iris", 0.125, 2.599 + 0.053 * k, 0.002, 40, 5)
        for j in range(3):
            a = 0.24 * j - 0.6
            box(s, "mc-linen", radial(a, 0.13, 2.63), (0.027, 0.008, 0.038), a)
        for k in range(6):
            x = -0.261 + 0.023 * k
            pipe(
                s,
                "steel",
                [
                    (x, -0.165, 1.703),
                    (x - 0.031, -0.261, 1.953),
                    (-0.171, -0.287, 2.031),
                    (x - 0.143, -0.111, 2.133),
                ],
                0.009,
                7,
            )
        for j in range(3):
            z = 1.653 + 0.116 * j
            pipe(
                s,
                "eg-foil",
                [
                    (-0.038, -0.313, z),
                    (-0.306, -0.296, z + 0.027),
                    (-0.31, -0.111, z - 0.07),
                    (-0.217, 0.016, z - 0.094),
                ],
                0.013,
                10,
            )
            for k in (1, 2, 3):
                rod(s, "eg-trim", (-0.064 * k, -0.299, z - 0.022), (-0.064 * k, -0.301, z + 0.033), 0.013, 8)
    else:
        for j in range(3):
            z = 2.07 + j * 0.093
            x = -0.319 + 0.173 * j
            pipe(
                s,
                "eg-foil",
                [
                    (x - 0.03, -0.23, z - 0.084),
                    (x - 0.004, -0.309, z),
                    (x + 0.023, -0.336, z + 0.071),
                    (x + 0.079, -0.311, z + 0.143),
                    (x + 0.153, -0.282, z + 0.161),
                ],
                0.021,
                10,
            )
            eg_robes(s, [(x, -0.316, z - 0.023), (x + 0.038, -0.338, z + 0.089)], 0.028, steps=7)
            for k in range(2):
                rod(
                    s,
                    "eg-trim",
                    (x + 0.055 + k * 0.029, -0.285, z - 0.046),
                    (x + 0.038 + k * 0.029, -0.306, z + 0.044),
                    0.023,
                    10,
                )
        for x in (-0.511, 0.509):
            sb_line(s, "eg-trim", (x, -0.089, 2.598), (0.61 * x, -0.167, 2.427), 0.019)
            sb_line(s, "eg-trim", (x, -0.089, 2.598), (0.71 * x, -0.137, 2.529), 0.022)
            rod(s, "eg-oil", (x, -0.107, 2.598), (x, -0.072, 2.598), 0.015, 10)
        for j in range(13):
            x = (j - 5) * 0.034
            pipe(
                s,
                "eg-trim",
                [
                    (x, -0.168, 1.603),
                    (x - 0.083, -0.276, 1.587),
                    (x - 0.097, -0.287, 1.467),
                    (x + 0.12, -0.233, 1.427),
                ],
                0.006,
                6,
            )
    finish(s, "eg-ties-" + str(g), motor)
