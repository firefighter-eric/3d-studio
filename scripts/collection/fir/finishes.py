"""Double-sided pressed metal star. The upper point is exactly five metres up."""


def fir_topper(root):
    at = fir_axis(1)
    pivot = node("crown-star", root, (at.x, at.y, 4.75), az=0.107)
    s = skin()
    # An open spiral can be slipped over the emerging leader. A collar
    # connects it to the lower ray instead of leaving the star floating.
    tube(
        s,
        "Brass",
        [
            (
                sin(a) * (0.036 - 0.018 * a / (14 * pi)),
                cos(a) * (0.036 - 0.018 * a / (14 * pi)),
                -0.293 + 0.171 * a / (14 * pi),
            )
            for a in circle(0, 14 * pi, 251)
        ],
        0.00355,
        8,
    )
    turn(
        s,
        "Aged",
        [
            (0.0109, -0.178),
            (0.0183, -0.178),
            (0.021, -0.171),
            (0.018, -0.118),
            (0.029, -0.096),
            (0.023, -0.067),
            (0.011, -0.067),
            (0.0109, -0.178),
        ],
        36,
    )
    for h in (-0.169, -0.158, -0.134, -0.124):
        ring(s, "Gilt", 0.0184, h, 0.00255, 40, 8)
    finish(s, "spiral-adapter", pivot)

    def pt(i, k, y):
        r = (0.25 if i % 2 == 0 else 0.1124) * k
        return Vector((sin(i * pi / 5) * r, y, cos(i * pi / 5) * r))

    # An embossed double shell. Each face and narrow edge is real geometry.
    s = skin()
    for d in (-1, 1):
        band = [(1, 0.004), (0.946, 0.009), (0.902, 0.008), (0.835, 0.005), (0.796, 0.019), (0.361, 0.061)]
        for i in range(10):

            def ridge(k, y):
                u = 0.0 if i % 2 == 0 else 1.0
                return [
                    tuple(pt(i, k, d * (y - u * 0.022 * max(0, 1 - k)))),
                    tuple(pt(i + 1, k, d * (y - (1 - u) * 0.022 * max(0, 1 - k)))),
                ]

            rings = [ridge(k, y) for k, y in band]
            for j in range(5):
                tint = ("Gilt", "Brass", "Honey", "Champagne", "Gilt" if (i + d) % 2 == 0 else "Brass")[j]
                loft(
                    s,
                    tint,
                    rings[j : j + 2] if d > 0 else rings[j : j + 2][::-1],
                    closed=False,
                    smooth=False,
                )
            tri = [tuple(p) for p in rings[-1]] + [(0, 0.089 * d, 0)]
            f = len(s["v"])
            s["v"].extend(tri)
            face(s, "Champagne" if i % 2 else "Gilt", [f, f + 1, f + 2][::d])
            for j in range(1, 6):
                pos = pt(i, 0.927, d * 0.009).lerp(pt(i + 1, 0.927, d * 0.009), j / 6)
                bead(s, "Incandescent" if j % 2 else "Champagne", pos, 0.00317, 11, 6)
            if i % 2 == 0:
                rod(s, "Champagne", pt(i, 0.307, d * 0.066), pt(i, 0.782, d * 0.021), 0.002111, 9)
                bead(s, "Frosted", pt(i, 0.537, d * 0.044), 0.00543, 16, 10)
        bead(s, "Honey", (0, d * 0.082, 0), 0.0174, 24, 16)
        bead(s, "Frosted", (0, d * 0.094, 0), 0.01032, 21, 12)
    for i in range(10):
        loft(
            s,
            "Aged",
            [[tuple(pt(i, 1, y)), tuple(pt(i + 1, 1, y))] for y in (0.004, -0.004)],
            closed=False,
            smooth=False,
        )
    finish(s, "ten-fold-gilt", pivot)


# Fluted walnut tub, brass hardware and a draped velvet tree skirt.
def fir_base(root):
    stand = node("planter", root)
    s = skin()
    turn(
        s,
        "Shadowline",
        [(0, 0), (0.484, 0), (0.489, 0.023), (0.477, 0.034), (0.461, 0.061), (0.472, 0.073), (0, 0.073)],
        92,
    )
    turn(
        s,
        "Aged",
        [
            (0.449, 0.067),
            (0.464, 0.054),
            (0.489, 0.064),
            (0.514, 0.128),
            (0.545, 0.321),
            (0.554, 0.355),
            (0.543, 0.368),
            (0.513, 0.37),
            (0.493, 0.341),
            (0.473, 0.093),
            (0.449, 0.067),
        ],
        112,
    )
    # Turned inner basin, double brass lip and bands.
    turn(
        s,
        "Shadowline",
        [(0, 0.065), (0.467, 0.065), (0.501, 0.336), (0.131, 0.337), (0.127, 0.149), (0, 0.149)],
        96,
    )
    for r, h, w in (
        (0.503, 0.079, 0.031),
        (0.52, 0.128, 0.016),
        (0.547, 0.282, 0.023),
        (0.558, 0.351, 0.036),
    ):
        turn(
            s,
            "Brass",
            [
                (r - 0.02, h - w / 2),
                (r - 0.002, h - w / 2),
                (r + 0.003, h - 0.007),
                (r + 0.003, h + 0.007),
                (r - 0.003, h + w / 2),
                (r - 0.021, h + w / 2),
            ],
            122,
        )
        for d in (-1, 1):
            ring(s, "Gilt", r, h + d * w / 2, 0.0038, 116, 7)
    # Tension ring and four visible radial clamp screws around the trunk.
    turn(
        s,
        "Aged",
        [(0.22, 0.314), (0.255, 0.314), (0.255, 0.369), (0.241, 0.378), (0.219, 0.377), (0.22, 0.314)],
        61,
    )
    for j in range(4):
        a = j * pi / 2 + 0.256
        box(s, "Gilt", radial(a, 0.239, 0.374), (0.054, 0.074, 0.053), a, 0.006)
        rod(s, "Pewter", radial(a, 0.097, 0.373), radial(a, 0.434, 0.373), 0.012, 16)
        for k in range(13):
            rod(
                s,
                "Brass",
                radial(a, 0.283 + k * 0.009, 0.373),
                radial(a, 0.286 + k * 0.009, 0.373),
                0.01347,
                11,
            )
        rod(s, "Aged", radial(a, 0.423, 0.373, -0.052), radial(a, 0.423, 0.373, 0.052), 0.0084, 14)
        box(s, "Boxwood", radial(a, 0.129, 0.37), (0.086, 0.039, 0.049), a, 0.007)
    finish(s, "brass-rims", stand)
    s = skin()
    for i in range(56):
        a = tau * i / 56
        w = pi / 56 * 0.974
        rows = []
        for h in (0.076, 0.098, 0.209, 0.349):
            r = 0.505 + (h - 0.076) * 0.195
            rows.append(
                [
                    radial(a + w * q, r + v, h)
                    for q, v in (
                        (-1, -0.025),
                        (-1, -0.003),
                        (-0.904, 0),
                        (-0.686, 0.002),
                        (0, 0.004),
                        (0.688, 0.002),
                        (0.89, 0),
                        (1, -0.003),
                        (1, -0.025),
                    )
                ]
            )
        loft(
            s,
            ("Walnut", "Boxwood", "Walnut", "Grain", "Boxwood", "Walnut", "Boxwood")[i % 7],
            rows,
            caps=True,
        )
        for k in (-0.516, -0.17, 0.264, 0.59):
            tube(
                s,
                "Boxwood" if i % 3 else "Walnut",
                [
                    radial(a + w * (k + 0.038 * sin(h * 42 + i * 19 + k)), 0.509 + (h - 0.076) * 0.195, h)
                    for h in circle(0.094, 0.341, 8)
                ],
                0.000981,
                5,
            )
        if i % 2 == 0:
            for r, h in ((0.522, 0.128), (0.549, 0.282)):
                bead(s, "Gilt", radial(a, r, h), 0.0073, 12, 6)
    finish(s, "walnut-staves", stand)
    fir_skirt(stand)


def fir_skirt(root):
    s = skin()

    def cloth(t, a):
        r = 0.463 + 0.742 * t + (0.017 * sin(13 * a) + 0.01 * cos(4 * a) + 0.013 * cos(23 * a)) * t
        q = 0.884 - 0.696 * t
        ripple = (
            0.0145 * sin(31 * a + 0.682 * sin(8 * a) + t)
            + 0.009 * cos(18 * a + 2 * t)
            + 0.009 * cos(17 * a + 2.41 * t)
        )
        z = 0.011 + 0.043 * (1 - t) ** 4 + q * (ripple + 0.036) + 0.012 * cos(10 * a + t * 4) ** 4
        return Vector(radial(a, r, z))

    count = 518 if MASTER else 304
    rows = [
        [tuple(cloth(t, a)) for a in circle(0, tau, count)[:-1]] for t in circle(0, 1, 26 if MASTER else 16)
    ]
    loft(s, "Plum", rows[::-1], closed=True, smooth=True)
    for k in (0.787, 0.841, 0.972, 1.0):
        tube(
            s,
            "Braid",
            [cloth(k, a) + UP * 0.0024 for a in circle(0, tau, count)],
            0.0062 if k == 1 else 0.00271,
            7,
        )
    # Repeating arabesques stitched along the folded outer edge.
    for d in (-1, 1):
        tube(
            s,
            "Brass",
            [cloth(0.91 + d * 0.053 * sin(42 * a), a) + UP * 0.003 for a in circle(0, tau, 684)],
            0.00228,
            6,
        )
    for j in range(42):
        a = tau * (j + 0.254) / 42
        bead(s, "Braid", cloth(0.908, a), 0.00911, 9, 5)
        if j % 2:
            continue
        stitch = []
        for k in range(11):
            u = k * pi / 5
            rho = 0.087 if k % 2 == 0 else 0.039
            stitch.append(cloth(0.621 + rho * cos(u), a + rho * 0.828 * sin(u)) + UP * 0.0041)
        tube(s, "Braid", stitch, 0.00274, 7)
    finish(s, "embroidered-skirt", root)


# Two-wire warm white garland laid from the base to the crown.
def lamp_capsule():
    s = skin()
    steps = 22 if MASTER else 9
    turn(
        s,
        "Socket",
        [
            (0, 0),
            (0.0032, 0),
            (0.0052, 0.003),
            (0.0053, 0.014),
            (0.0061, 0.0155),
            (0.0061, 0.018),
            (0.0046, 0.0188),
        ],
        steps,
    )
    if MASTER:
        for i in range(10):
            rod(
                s,
                "Socket",
                radial(i * tau / 10, 0.00517, 0.0048),
                radial(i * tau / 10, 0.00527, 0.014),
                0.00063,
                6,
            )
        ring(s, "Brass", 0.00542, 0.0157, 0.000719, 20, 6)
    turn(
        s,
        "Incandescent",
        [
            (0.00437, 0.0183),
            (0.00516, 0.0215),
            (0.00521, 0.031),
            (0.00457, 0.0343),
            (0.00383, 0.0357),
            (0.00223, 0.0366),
            (0.0, 0.03711),
        ],
        steps,
    )
    return fir_prototype(s, "warm-bulb")


def trim_clearance(p):
    # The wire is tucked against the branch, behind the closest ornaments.
    delta = 0.0
    for center, r, index in tree_state["near"]:
        if abs(p.z - center.z) > 0.211:
            continue
        d = (p - center).length
        rr = r + 0.053
        if d < rr:
            delta = max(delta, rr - d)
    return p - Vector((p.x, p.y, 0)).normalized() * delta


def fir_lighting(root):
    reset_seed(24122)
    lights = node("warm-lights", root)
    lamp = lamp_capsule()
    cable = skin()
    # Variable pitch and slack. Each lamp sits on the cable with a real
    # dark moulded cap. Anchor points are shared with the wire geometry.
    path = []
    height = 0.638
    angle = 0.41
    for _ in range(3500):
        if height >= 4.421:
            break
        dist = fir_radius(height)
        a = angle
        z = height + min(1, dist / 0.591) * (
            0.0433 * sin(4.155 * a)
            + 0.0314 * sin(9 * a + 2)
            + 0.044 * cos(0.734 * a + 0.64)
            + jitter(-0.017, 0.017)
        )
        r = max(0.157, fir_radius(z)) * (
            0.922 + 0.042 * sin(3.46 * a) + 0.026 * cos(7.284 * a + 1.7) + jitter(-0.032, 0.038)
        )
        p = trim_clearance(heading(a) * r + UP * z)
        path.append(p)
        vec = heading(a) + UP * jitter(-0.946, 1.14) + heading(a + pi / 2) * jitter(-0.828, 0.713)
        orientation = Vector((0, 0, 1)).rotation_difference(vec.normalized())
        scale = jitter(0.846, 1.142)
        place(lamp, lights, p, orientation, (scale, scale, scale))
        tree_state["lights"].append(p + vec.normalized() * 0.0292 * scale)
        step = jitter(0.061, 0.092) / max(dist, 0.201)
        height += step / tau * (0.143 + 0.0146 * sin(angle / 3.526))
        angle += step
    for d in (-1, 1):
        twist = [
            p + 0.001487 * d * (UP * cos(i * 1.633) + heading(i * 0.09) * sin(i * 1.633))
            for i, p in enumerate(path)
        ]
        tube(cable, "Cord", twist, 0.00141, 8 if MASTER else 5)
    # Return from the last bulb to the star, and the lead down to the clamp.
    tube(cable, "Cord", [path[-1], fir_axis(0.966), fir_axis(0.99), fir_axis(1)], 0.00223, 7)
    tube(
        cable,
        "Cord",
        [
            path[0],
            path[0] * 0.721 + 0.166 * UP,
            (0.22, 0.138, 0.639),
            (0.122, 0.043, 0.588),
            (0.126, 0.011, 0.344),
        ],
        0.00237,
        7,
    )
    finish(cable, "twisted-flex", lights)
    lights["count"] = len(path)
    print("LIGHTS", len(path))
