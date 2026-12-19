"""External valve tree on TT20 in the 14 August service footage."""


def tt20_joint(s, p, q, width, thick, n=8):
    # Opposed flange faces with a narrow seam and visible studs. Basis
    # follows the pipe so one mesh helper works on both riser and elbows.
    p = Vector(p)
    v = Vector(q).normalized()
    u = v.orthogonal().normalized()
    w = v.cross(u)
    for d in (-1, 1):
        y = p + d * v * thick
        rod(s, "tt20-clean", p + d * v * 0.003, y, width, 44)
        rod(s, "tt20-steel", y, y + d * v * 0.008, width * 0.84, 36)
    rod(s, "tt20-seal", p - 0.003 * v, p + 0.003 * v, width * 0.968, 44)
    for i in range(n):
        t = tau * i / n
        x = p + (u * cos(t) + w * sin(t)) * (width * 0.859)
        for d in (-1, 1):
            y = x + d * v * thick
            rod(s, "tt20-dull", y, y + d * v * 0.015, width * 0.098, 6)
        rod(s, "tt20-iron", x + v * (thick + 0.014), x + v * (thick + 0.027), width * 0.057, 10)


def tt20_hub(top):
    s = skin()
    turn(
        s,
        "tt20-clean",
        [
            (0.418, 0.019),
            (0.424, 0.037),
            (0.418, 0.061),
            (0.202, 0.359),
            (0.179, 0.383),
            (0.166, 0.394),
            (0.166, 0.471),
            (0.124, 0.489),
            (0.121, 0.717),
            (0.132, 0.791),
            (0.177, 0.845),
            (0.187, 0.881),
            (0.187, 1.593),
            (0.168, 1.652),
            (0.141, 1.679),
            (0.102, 1.689),
            (0, 1.689),
        ],
        128,
    )
    for h, r, d in (
        (0.049, 0.417, 0.011),
        (0.358, 0.201, 0.007),
        (0.4, 0.169, 0.012),
        (0.704, 0.134, 0.009),
        (0.924, 0.186, 0.013),
        (1.202, 0.187, 0.017),
        (1.609, 0.182, 0.009),
    ):
        ring(s, "tt20-dull", r, h, d, 92)
    for h, w in ((0.457, 0.183), (0.663, 0.161)):
        tt20_joint(s, (0, 0, h), (0, 0, 1), w, 0.028, 12)
    for x in (-0.154, 0.154):
        drum(s, "tt20-iron", 0.014, 0.423, 0.695, 16, (x, 0, 0))
    for a in (1.41, 4.542):
        plate(s, "tt20-clean", a, 0.156, 1.02, 0.179, 0.044, 0.257, 0.006)
        bolt(s, "tt20-dull", a, 0.221, 1.018, 0.041, 0.144, n=28)
        bolt(s, "tt20-iron", a, 0.313, 1.018, 0.046, 0.017, n=24)
        for d in (-1, 1):
            bolt(s, "tt20-steel", a, 0.288, 1.018, 0.013, 0.05, 0.052 * d)
    for i in range(14):
        a = tau * i / 14
        p = radial(a, 0.396, 0)
        drum(s, "tt20-steel", 0.019, 0.015, 0.05, 6, p)
        drum(s, "tt20-clean", 0.011, 0.049, 0.063, 8, p)
    # Fine cable on the spun skirt and two lifting tags.
    pipe(
        s,
        "tt20-line",
        [
            (-0.165, -0.08, 0.018),
            (-0.223, -0.288, 0.121),
            (-0.19, -0.284, 0.151),
            (-0.149, -0.374, 0.059),
            (-0.231, -0.564, 0.028),
            (-0.414, -1.472, 0.035),
            (-0.392, -1.55, -0.324),
        ],
        0.004,
        8,
    )
    finish(s, "tt20-hub", top)


def tt20_vane(s, a, r, z, high, length):
    # Side motor housings on upright valve stems. The near housing
    # points out of the image plane and obscures the rear regulator.
    def pt(t, h, x=0):
        return radial(a, r + t, h, x)

    h = z + high
    drum(s, "tt20-steel", 0.037, z + 0.057, h, 28, pt(0, 0), 0.006)
    for u in (z + 0.118, h - 0.109):
        drum(s, "tt20-dull", 0.061, u - 0.017, u + 0.017, 25, pt(0, 0), 0.006)
        for t in (0.046, -0.046):
            for x in (-0.035, 0.035):
                drum(s, "tt20-iron", 0.009, u + 0.01, u + 0.031, 6, pt(t, 0, x))
    plate(s, "tt20-iron", a, r, h - 0.087, 0.186, 0.041, 0.186, 0.008)
    plate(s, "tt20-primer", a, r, h, 0.178, 0.167, length, 0.031)
    for d in (-1, 1):
        y = d * length / 2
        rod(s, "tt20-iron", pt(y - 0.026 * d, h), pt(y + 0.038 * d, h), 0.093, 36)
        rod(s, "nc-strap", pt(y + 0.036 * d, h), pt(y + 0.054 * d, h), 0.077, 30)
        rod(s, "tt20-iron", pt(y + 0.053 * d, h), pt(y + 0.058 * d, h), 0.046, 24)
        for j in range(4):
            t = (j + 0.5) * pi / 2
            rod(
                s,
                "tt20-clean",
                pt(y + 0.041 * d, h + 0.064 * sin(t), 0.064 * cos(t)),
                pt(y + 0.058 * d, h + 0.064 * sin(t), 0.064 * cos(t)),
                0.008,
                6,
            )
    for d in (-1, 1):
        plate(s, "tt20-dull", a, r, h + 0.006, 0.003, 0.044, length * 0.478, 0.001, d * 0.089)
        plate(s, "tt20-iron", a, r, h + 0.011, 0.002, 0.008, length * 0.38, 0.001, d * 0.091)
        for i in range(4):
            plate(s, "tt20-cuff", a, r, h + (i - 1.5) * 0.023, 0.011, 0.009, length * 0.617, 0.002, d * 0.088)
    drum(s, "tt20-iron", 0.047, h + 0.066, h + 0.124, 24, pt(0, 0))
    plate(s, "nc-strap", a, r, h + 0.134, 0.077, 0.045, 0.081, 0.01)
    plate(s, "tt20-signal", a, r, h + 0.158, 0.047, 0.004, 0.03, 0.001)


def tt20_heads(top):
    parts = node("tt20-actuators", top)
    for i, (a, r, z, b, h, length) in enumerate(
        (
            (-0.684, 0.436, 1.506, 0.685, 0.736, 0.364),
            (1.482, 0.489, 1.473, 1.493, 0.629, 0.315),
            (3.983, 0.464, 1.487, 5.061, 0.558, 0.291),
        )
    ):
        s = skin()
        p = radial(a, 1, 0)
        for u, v, k, w in (
            (0.129, r + 0.118, "tt20-clean", 0.077),
            (0.184, 0.29, "tt20-dull", 0.101),
            (r - 0.08, r + 0.086, "tt20-iron", 0.104),
            (r - 0.063, r + 0.061, "tt20-steel", 0.117),
        ):
            rod(s, k, radial(a, u, z), radial(a, v, z), w, 41)
        for t in (0.299, r + 0.125):
            tt20_joint(s, radial(a, t, z), p, 0.118, 0.023)
        tt20_vane(s, a, r, z, h, length)
        if i == 1:
            # Dark red side handle and black braided return to the deck.
            plate(s, "tt20-ruby", a, 0.281, z + 0.099, 0.214, 0.074, 0.103, 0.018)
            drum(s, "tt20-iron", 0.079, z + 0.116, z + 0.267, 36, (0.281, 0, 0), 0.016)
            drum(s, "nc-strap", 0.094, z + 0.263, z + 0.314, 36, (0.281, 0, 0), 0.01)
            pipe(
                s,
                "tt20-steel",
                [(0.593, -0.052, z), (0.738, -0.061, z), (0.816, -0.061, z - 0.059), (0.817, -0.064, 1.186)],
                0.042,
                32,
            )
            tt20_joint(s, (0.817, -0.064, 1.191), (0, 0, 1), 0.078, 0.022)
            pipe(
                s,
                "tt20-seal",
                [
                    (0.817, -0.064, 1.179),
                    (0.834, -0.064, 1.09),
                    (1.156, -0.113, 0.809),
                    (1.223, -0.238, 0.545),
                    (1.22, -0.27, 0.257),
                    (1.157, -0.38, 0.072),
                    (1.073, -0.514, 0.016),
                ],
                0.028,
                21,
            )
        if i == 2:
            # Flat unconnected service flange on the left, visible
            # immediately beside the lift basket in the service shot.
            pipe(
                s,
                "tt20-clean",
                [radial(a, 0.574, z), radial(a, 0.688, z), (-0.698, 0.477, 1.519), (-0.732, 0.477, 1.521)],
                0.062,
                32,
            )
            tt20_joint(s, (-0.729, 0.477, 1.521), (-1, 0, 0), 0.124, 0.017)
            rod(s, "shadow", (-0.755, 0.477, 1.521), (-0.758, 0.477, 1.521), 0.054, 24)
        finish(s, "tt20-actuator-" + str(i + 1), parts)
    s = skin()
    # Service hoses and the line passing in front of the central stem.
    pipe(
        s,
        "tt20-dull",
        [
            (-0.339, -0.436, 1.505),
            (-0.396, -0.551, 1.51),
            (-0.4, -0.547, 1.296),
            (-0.098, -0.347, 1.12),
            (0.182, -0.36, 1.032),
            (0.182, -0.36, 1.957),
            (0.138, -0.329, 2.103),
            (0.052, -0.197, 2.086),
            (0.045, -0.102, 1.676),
        ],
        0.029,
        22,
    )
    tt20_joint(s, (0.182, -0.36, 1.021), (0, 0, 1), 0.087, 0.024)
    pipe(
        s,
        "tt20-steel",
        [
            (0.139, -0.113, 0.916),
            (0.338, -0.297, 0.896),
            (0.908, -0.148, 0.762),
            (0.911, -0.122, 0.646),
            (0.892, -0.244, 0.238),
            (0.915, -0.256, 0.072),
        ],
        0.022,
        22,
    )
    for a, x, h in ((-0.12, 0.914, 0.128), (0.021, 0.743, 0.056), (-0.43, 1.16, 0.069)):
        y = sin(a) * x
        drum(s, "tt20-iron", 0.061, 0.006, h + 0.04, 24, (x, y, 0))
    drum(s, "tt20-steel", 0.049, 0.018, 0.213, 27, (0.915, -0.256, 0))
    tt20_joint(s, (0.915, -0.256, 0.163), (0, 0, 1), 0.077, 0.014)
    pipe(
        s,
        "nc-strap",
        [
            (-0.159, -0.084, 1.004),
            (-0.286, -0.155, 0.773),
            (-0.426, -0.166, 0.692),
            (-0.714, -0.091, 0.726),
            (-1.126, -0.114, 0.821),
            (-1.394, -0.269, 0.823),
            (-1.778, -0.3, 0.794),
            (-1.82, -0.302, 0.731),
        ],
        0.039,
        17,
    )
    tt20_joint(s, (-1.82, -0.302, 0.747), (0, 0, 1), 0.078, 0.012, 6)
    pipe(s, "tt20-steel", [(-1.82, -0.302, 0.743), (-1.82, -0.296, 0.681), (-1.578, 0.175, 0.619)], 0.035, 18)
    for d in (-1, 1):
        pipe(
            s,
            "tt20-line",
            [
                (0.169, d * 0.048, 1.387),
                (0.378, d * 0.156, 1.299),
                (0.57, d * 0.157, 1.247),
                (0.544, d * 0.202, 0.457),
                (0.582, d * 0.224, 0.064),
                (0.795, d * 0.241, 0.039),
                (1.053, d * 0.264, 0.035),
                (1.143, d * 0.235, 0.004),
            ],
            0.009,
        )
    for j in range(3):
        u = j * 0.014
        pipe(
            s,
            "nc-cable",
            [
                (-0.276, -0.32 + u, 2.391),
                (-0.132, -0.29 + u, 2.36),
                (0.347, -0.08 + u, 2.254),
                (0.417, 0.044 + u, 1.833),
                (0.351, 0.076 + u, 1.512),
                (0.248, 0.246, 1.148 + u),
                (0.164, 0.03, 1.102 + u),
            ],
            0.0031 + u * 0.037,
            8,
        )
    finish(s, "tt20-auxiliary", top)
