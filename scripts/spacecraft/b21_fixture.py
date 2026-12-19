"""Movable December 2021 B2.1 support. Sizes are visual fits to the rollout and lifting footage."""

finishes.update(
    {
        "b21-enamel": ("cfcec6", 0.294, 0.418),
        "b21-deck": ("acaeaf", 0.414, 0.396),
        "b21-primer": ("868a90", 0.546, 0.411),
        "b21-strut": ("2a2c39", 0.521, 0.389),
        "b21-fluid": ("4f4d5a", 0.555, 0.306),
        "b21-hose": ("924544", 0.201, 0.484),
        "b21-lanyard": ("314977", 0.24, 0.466),
        "b21-stripe": ("593b2c", 0.479, 0.433),
        "b21-rust": ("985c3c", 0.421, 0.378),
        "b21-decal": ("35363c", 0.425, 0.435),
        "b21-ochre": ("d49230", 0.196, 0.452),
    }
)
B21_FOOT = 5.196
B21_CROWN = B21_FOOT + 10.957


def b21_series(s, parent, name, count, offset=0):
    group = node(name + "s", parent)
    obj = finish(s, name + "-1", group, az=offset)
    for i in range(1, count):
        linked(obj, group, name + "-" + str(i + 1)).rotation_euler.z = offset + tau * i / count
    return group


def b21_ram(parent):
    s = skin()
    # Visible rail pivots and paired cheek plates sit outside the circular base.
    for d in (-1, 1):
        x = d * 0.309
        brace(s, "b21-enamel", (x, -4.856, 0.065), (x, -5.171, 0.867), 0.076, 0.328)
        brace(s, "b21-deck", (x, -5.022, 0.041), (x, -5.271, 0.81), 0.036, 0.102)
        plate(s, "b21-primer", 0, 4.698, 0.0315, 0.171, 0.063, 0.864, 0.011, x)
        bolt(s, "b21-fluid", 0, 5.218, 0.868, 0.119, 0.076, x, 32)
    bolt(s, "b21-strut", 0, 5.128, 0.851, 0.184, 0.343, 0, 40)
    bolt(s, "b21-primer", 0, 5.429, 0.851, 0.102, 0.064, 0, 36)
    bolt(s, "b21-fluid", 0, 5.49, 0.851, 0.058, 0.009, 0, 8)
    for k in range(8):
        a = k * tau / 8
        bolt(s, "titanium", 0, 5.464, 0.851 + 0.138 * sin(a), 0.013, 0.022, 0.138 * cos(a), 6)

    # Retain the washer and both ears on the pivot shaft.
    rod(s, "b21-fluid", (-0.347, -5.258, 0.856), (0.347, -5.258, 0.856), 0.081, 24)
    for d in (-1, 1):
        plate(s, "b21-enamel", 0, 5.151, 0.867, 0.068, 0.287, 0.267, 0.022, d * 0.309)
        plate(s, "b21-strut", 0, 5.251, 0.914, 0.071, 0.193, 0.208, 0.018, d * 0.271)
        bolt(s, "titanium", 0, 5.267, 0.868, 0.058, 0.031, d * 0.309, 8)
    plate(s, "b21-deck", 0, 4.492, 2.067, 0.736, 1.967, 0.127, 0.014)
    # An additional bank behind each one leaves a gap for the cross bracing.
    plate(s, "b21-strut", 0, 3.599, 2.036, 0.564, 1.889, 0.434, 0.018)
    for d in (-1, 1):
        plate(s, "b21-fluid", 0, 3.871, 2.036, 0.103, 1.842, 0.15, 0.011, 0.242 * d)
    plate(s, "b21-primer", 0, 3.811, 2.551, 0.57, 0.145, 0.211, 0.012)

    # Cylinder collar, polished rod and the light trapezoidal shoe above the deck.
    def cylinder(key, r, lo, hi, d=5.165):
        drum(s, key, r, lo, hi, 44, (0, -d, 0), 0.008)

    for key, r, lo, hi in (
        ("b21-strut", 0.135, 0.863, 1.189),
        ("b21-fluid", 0.242, 1.093, 1.28),
        ("b21-strut", 0.286, 1.171, 3.129),
        ("b21-fluid", 0.299, 2.777, 2.849),
        ("b21-primer", 0.328, 2.876, 3.264),
        ("b21-fluid", 0.228, 3.219, 3.738),
        ("b21-strut", 0.275, 3.682, 3.761),
        ("steel", 0.113, 3.737, 4.623),
        ("b21-enamel", 0.202, 4.481, 4.701),
    ):
        cylinder(key, r, lo, hi)
    for z, r in [(1.211, 0.267), (2.822, 0.285), (3.733, 0.226)]:
        for i in range(12):
            a = tau * i / 12
            drum(s, "titanium", 0.019, z - 0.042, z + 0.057, 6, (r * sin(a), -5.165 - r * cos(a), 0))
    for x in (-0.22, 0.22):
        rod(s, "b21-strut", (x, -5.325, 1.187), (x, -5.325, 3.055), 0.019)
    # Each pedestal leans back to the foot of the skirt.
    brace(s, "b21-deck", (0, -4.65, 3.268), (0, -4.487, 4.789), 0.481, 0.348)
    brace(s, "b21-primer", (0, -5.229, 3.263), (0, -4.493, 4.663), 0.169, 0.222)
    for d in (-1, 1):
        brace(s, "b21-primer", (d * 0.209, -4.508, 3.199), (d * 0.604, -4.451, 2.365), 0.091, 0.127)
        plate(s, "b21-enamel", 0, 4.618, 4.555, 0.047, 1.096, 0.346, 0.013, d * 0.181)
    loft(
        s,
        "b21-enamel",
        [
            [(x * w, -4.604 + y * h, z) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            for w, h, z in ((0.158, 0.395, 4.607), (0.212, 0.435, 4.688), (0.484, 0.488, 5.001))
        ],
        caps=True,
        smooth=False,
    )
    plate(s, "b21-fluid", 0, 4.559, 5.026, 0.946, 0.079, 1.097, 0.012)
    plate(s, "b21-strut", 0, 4.534, 5.101, 0.926, 0.129, 1.048, 0.013)
    plate(s, "titanium", 0, 4.461, 5.177, 0.884, 0.038, 0.788, 0.007)
    for d in (-1, 1):
        for j in range(4):
            x = d * (0.047 + 0.109 * j)
            drum(s, "b21-fluid", 0.028, 5.127, 5.272, 9, (x, -4.932, 0))
            drum(s, "titanium", 0.042, 5.156, 5.22, 6, (x, -4.932, 0), 0.005)
    # Supply line and return loop in front of each ram.
    for d in (-1, 1):
        x = 0.239 * d
        pipe(
            s,
            "b21-hose" if d > 0 else "carbon",
            [
                (x, -5.32, 0.96),
                (x * 1.26, -5.384, 1.018),
                (x * 1.29, -5.439, 1.26),
                (x, -5.431, 1.56),
                (x, -5.446, 2.817),
                (x, -5.694, 3.139),
            ],
            0.013,
            8,
        )
        bolt(s, "b21-rust", 0, 5.31, 1.242, 0.045, 0.133, x, 6)
    b21_series(s, parent, "b21-cylinder", 20)


def b21_fence(root):
    # Ten equipment racks in alternating railed bays.
    s = skin()
    a = pi / 10
    for m in (-1, 0, 1):
        j = m * a / 2
        plate(s, "b21-enamel", j, 6.619, 3.928, 0.059, 1.429, 0.073, 0.01)
        plate(s, "b21-primer", j, 6.62, 3.304, 0.184, 0.107, 0.137, 0.007)
        for d in (-1, 1):
            bolt(s, "steel", j, 6.655, 3.315, 0.018, 0.057, d * 0.057, 6)
    for j in (0, a):
        for z in (3.37, 3.905, 4.613):
            ring(
                s,
                "b21-enamel" if z != 3.905 else "b21-primer",
                6.618,
                z,
                0.022,
                12,
                8,
                arc=(j - a * 0.5, j + a * 0.5),
            )
        plate(s, "b21-enamel", j, 6.492, 3.235, 2.084, 0.152, 0.159, 0.011)
        for d in (-1, 1):
            plate(s, "b21-deck", j, 5.944, 3.123, 0.054, 0.159, 1.434, 0.006, d * 0.748)
    brace(s, "b21-enamel", radial(a / 2, 6.609, 3.344), radial(a * 1.5, 6.609, 4.622), 0.078, 0.054, a, 0.007)
    plate(s, "b21-enamel", a, 6.573, 3.981, 0.062, 1.247, 0.057, 0.009)
    plate(s, "b21-enamel", a, 6.567, 4.844, 0.068, 1.032, 0.078, 0.006)
    plate(s, "b21-strut", a, 6.559, 5.342, 0.075, 0.118, 0.078, 0.003)
    # Framed pump box and relief bottle. Thin retainers stand proud of the panel.
    plate(s, "b21-primer", 0, 5.899, 3.834, 1.136, 1.091, 0.797, 0.032)
    plate(s, "b21-fluid", 0, 6.312, 3.89, 1.091, 0.936, 0.079, 0.021)
    for z in (3.586, 4.349):
        plate(s, "b21-deck", 0, 6.396, z, 1.132, 0.065, 0.043, 0.012)
    for d in (-1, 1):
        for j in range(2):
            x = d * (0.312 + 0.064 * j)
            rod(s, "b21-deck", (x, -6.402, 3.341), (x, -6.402, 4.451), 0.014)
        bolt(s, "b21-hose", 0, 6.312, 4.427, 0.127, 0.116, d * 0.362, 24)
        bolt(s, "steel", 0, 6.394, 4.427, 0.078, 0.076, d * 0.362, 14)
    pt = (0.816, -6.021, 0)
    turn(
        s,
        "b21-deck",
        [
            (0, 3.314),
            (0.196, 3.314),
            (0.221, 3.39),
            (0.221, 4.138),
            (0.201, 4.219),
            (0.146, 4.284),
            (0.051, 4.297),
            (0.042, 4.433),
            (0, 4.433),
        ],
        36,
        pt,
    )
    for z in (3.401, 3.864, 4.193):
        ring(s, "steel", 0.219, z, 0.02, 32, 7, pt)
    plate(s, "b21-primer", 0, 6.027, 4.469, 0.24, 0.063, 0.113, 0.012, 0.833)
    for k in range(5):
        z = 3.392 + 0.205 * k
        rod(s, "b21-deck", (0.52, -6.429, z), (1.059, -6.429, z), 0.014, 8)
    for x in (0.535, 1.042):
        rod(s, "b21-deck", (x, -6.436, 3.258), (x, -6.436, 4.326), 0.018, 8)
    pipe(
        s,
        "b21-hose",
        [
            (0.374, -6.433, 4.423),
            (0.477, -6.594, 4.57),
            (0.446, -6.863, 4.557),
            (0.522, -6.882, 3.861),
            (0.407, -6.901, 3.185),
            (0.261, -6.724, 3.056),
            (0.357, -6.168, 3.134),
        ],
        0.023,
        9,
    )
    pipe(
        s,
        "b21-hose",
        [
            (-0.357, -6.435, 4.425),
            (-0.479, -6.481, 4.691),
            (-0.672, -6.367, 4.689),
            (-0.746, -6.396, 4.503),
            (-0.706, -6.423, 4.131),
            (-0.459, -6.416, 3.951),
        ],
        0.021,
        8,
    )
    b21_series(s, root, "b21-rack", 10, pi / 20)


def b21_base(parent):
    root = node("test-stand", parent)
    s = skin()
    # Hollow centre clears the protruding lower dome of the lifted tank.
    for z0, z1, r1, r2, key in (
        (0.006, 1.11, 4.233, 4.832, "b21-enamel"),
        (0.001, 0.077, 4.179, 4.938, "b21-deck"),
        (1.101, 1.152, 4.226, 4.934, "b21-primer"),
        (2.923, 3.075, 3.223, 6.572, "b21-primer"),
        (3.088, 3.253, 3.217, 6.649, "b21-enamel"),
        (3.24, 3.281, 3.254, 6.59, "b21-deck"),
        (3.024, 3.133, 3.228, 6.438, "b21-deck"),
    ):
        p = [
            (r1, z0 + 0.012),
            (r1 + 0.009, z0),
            (r2 - 0.017, z0),
            (r2, z0 + 0.014),
            (r2, z1 - 0.009),
            (r2 - 0.011, z1),
            (r1 + 0.011, z1),
            (r1, z1 - 0.009),
            (r1, z0 + 0.012),
        ]
        turn(s, key, p, 180)
    for i in range(20):
        a = tau * (i + 0.5) / 20
        plate(s, "b21-deck", a, 4.483, 2.013, 0.177, 1.941, 0.36, 0.021)
        plate(s, "b21-primer", a, 4.477, 1.167, 0.577, 0.103, 0.648, 0.011)
        # Wires hang in loose pairs below the white platform.
        if i in (1, 3, 4, 7, 11, 13, 15, 16, 19):
            pipe(
                s,
                "carbon",
                [
                    radial(a, 6.544, 3.079, -0.263),
                    radial(a, 6.688, 2.681, -0.24),
                    radial(a, 6.826, 1.791, -0.469),
                    radial(a, 6.793, 1.593, -0.122),
                    radial(a, 6.744, 1.551, 0.303),
                    radial(a, 6.701, 1.779, 0.443),
                    radial(a, 6.55, 2.488, 0.182),
                    radial(a, 6.479, 3.113, 0.333),
                ],
                0.018,
                8,
            )
        for d in (-1, 1):
            brace(
                s, "b21-primer", radial(a, 4.412, 1.196), radial(a, 4.362, 2.928, 0.643 * d), 0.082, 0.126, a
            )
    # Paired dark shoes at the front, coiled slack and the transfer straps.
    # Terminate loose leads at the deck. The transporter is outside the model.
    for j in (0, 5, 10, 15):
        a = tau * (j + 0.5) / 20
        for d in (-1, 1):
            u = a + d * 0.094
            plate(s, "b21-strut", u, 4.949, 0.532, 0.274, 1.011, 0.318, 0.018)
            plate(s, "b21-fluid", u, 4.976, 1.064, 0.429, 0.112, 0.453, 0.014)
            plate(s, "b21-strut", u, 4.962, 0.048, 0.673, 0.089, 0.531, 0.011)
            for k in (-1, 1):
                brace(
                    s,
                    "b21-strut",
                    radial(u, 4.943, 0.081, k * 0.282),
                    radial(u, 4.943, 0.311, k * 0.103),
                    0.094,
                    0.306,
                    u,
                )
                drum(s, "test-tack", 0.047, 1.103, 1.195, 6, radial(u, 4.976, 0, k * 0.122))
            u = a + d * 0.296
            bolt(s, "b21-stripe", u, 4.705, 1.087, 0.093, 0.334, 0, 22)
            start = radial(u, 5.037, 1.068)
            end = radial(u, 5.399, 0.041, d * 0.332)
            for m in range(12):
                f = (m + 0.5) / 12
                p = Vector(start).lerp(Vector(end), f)
                axis = (Vector(end) - Vector(start)).normalized()
                normal = axis.cross(Vector((1, 0, 0))).normalized()
                if m % 2:
                    normal = normal.cross(axis).normalized()
                path = [
                    tuple(p + axis * (0.075 * cos(t)) + normal * (0.042 * sin(t))) for t in circle(0, tau, 18)
                ]
                tube(s, "b21-stripe", path, 0.012, 7, False)
        # Long loops tied to the rail.
        for k in range(4):
            b = a + 0.774 + 0.039 * k
            h = 0.197 * sin(7 * k + 3 * j)
            pipe(
                s,
                "b21-hose" if k < 2 else "b21-stripe",
                [
                    radial(b, 5.289, 2.904),
                    radial(b, 5.511, 2.252, -0.051),
                    radial(b, 5.529, 0.929 + h, -0.26),
                    radial(b, 5.568, 0.566 + h, -0.187),
                    radial(b, 5.627, 0.481 + h, 0.161),
                    radial(b, 5.669, 0.733 + h, 0.301),
                    radial(b, 5.571, 1.281 + h, 0.112),
                    radial(b, 5.481, 1.455 + h, 0.029),
                    radial(b, 5.221, 1.237, -0.048),
                ],
                0.017,
                8,
            )
            bolt(s, "b21-rust", b, 5.157, 1.23, 0.041, 0.167, -0.049, 6)
    for i in (1, 7, 12, 16):
        a = tau * (i + 0.38) / 20
        pipe(
            s,
            "b21-hose",
            [
                radial(a, 6.36, 3.089),
                radial(a, 6.543, 2.773, -0.176),
                radial(a, 6.563, 2.259, -0.228),
                radial(a, 6.531, 1.794, -0.041),
                radial(a, 6.579, 1.742, 0.331),
                radial(a, 6.612, 1.905, 0.404),
                radial(a, 6.605, 2.379, 0.197),
                radial(a, 6.344, 2.987, 0.029),
            ],
            0.018,
            8,
        )
        rod(s, "b21-ochre", radial(a - 0.198, 5.776, 3.079), radial(a - 0.212, 5.86, 2.147), 0.022, 8)
    finish(s, "b21-foundation", root)
    b21_ram(root)
    b21_fence(root)
    return root
