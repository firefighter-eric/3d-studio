"""Exterior shells for the third-generation engines. Visual profiles only."""


def raptor_three(parent, vacuum=False):
    motor = node("raptor-three", parent, generation=3)
    height = 1.864 if vacuum else 1.237
    radius = 1.16 if vacuum else 0.588
    segments = 88 if vacuum else 76
    pivot = node("engine-gimbal", motor, (0, 0, height), articulation="gimbal")
    s = skin()

    # The sea-level bell has a broad, almost uninterrupted graphite face in
    # the rollout images, with a narrow rolled lip and bands near its neck.
    def shape(t):
        return 0.142 + (radius - 0.142) * (1 - t) * (0.856 * t + 1)

    profile = [(shape(t), height * (t - 1)) for t in circle(0, 1, 29)]
    turn(s, "engine-alloy", profile, segments)
    turn(s, "heat", [(r - 0.013, z) for r, z in profile[::-1]], segments)
    drum(s, "shadow", 0.134, -0.014, 0.012, 52)
    turn(
        s,
        "bell-alloy",
        [
            (radius - 0.017, -height + 0.047),
            (radius - 0.017, -height),
            (radius + 0.003, -height),
            (radius + 0.006, -height + 0.022),
            (radius - 0.003, -height + 0.037),
        ],
        segments,
    )
    ring(s, "rim", radius - 0.008, -height + 0.006, 0.006, segments, 8)
    for t in (0.061, 0.368, 0.518, 0.736, 0.788, 0.86) if vacuum else (0.795, 0.863, 0.919):
        ring(s, "titanium", shape(t), height * (t - 1), 0.012, segments, 7)
    for t in (0.822, 0.86, 0.898, 0.936):
        ring(s, "bell-alloy", shape(t) - 0.013, height * (t - 1), 0.005, 60, 5)
    finish(s, "vacuum-nozzle" if vacuum else "raptor-three-nozzle", pivot)
    s = skin()
    # Group the upper surfaces into smooth cast housings and separate collars.
    turn(
        s,
        "titanium",
        [
            (0.134, -0.031),
            (0.171, 0.041),
            (0.236, 0.089),
            (0.239, 0.148),
            (0.21, 0.205),
            (0.21, 0.702),
            (0.264, 0.768),
            (0.259, 0.845),
            (0.179, 0.875),
            (0.154, 1.393),
        ],
        52,
    )
    for z, r in (
        (0.062, 0.22),
        (0.151, 0.236),
        (0.345, 0.223),
        (0.608, 0.222),
        (0.823, 0.252),
        (1.179, 0.178),
    ):
        ring(s, "bell-alloy", r, z, 0.019, 48, 8)
    drum(s, "carbon-satin", 0.308, 1.401, 1.476, 48, bevel=0.023)
    for d in (-1, 1):
        x = 0.271 * d
        h = 0.249 if d > 0 else 0.521
        turn(
            s,
            "engine-alloy",
            [
                (0.043, 0),
                (0.101, 0.032),
                (0.144, 0.134),
                (0.156, 0.206),
                (0.149, 0.262),
                (0.119, 0.302),
                (0.122, 0.509),
                (0.091, 0.569),
                (0.044, 0.591),
            ],
            36,
            (x, 0, h),
        )
        for t, r in ((0.214, 0.153), (0.341, 0.121), (0.502, 0.124)):
            ring(s, "titanium", r, h + t, 0.014, 40, 7, (x, 0, 0))
        pipe(
            s,
            "engine-alloy",
            [
                (x, 0, h + 0.443),
                (x * 1.357, -0.191, h + 0.345),
                (x * 1.238, -0.191, 0.126),
                (x * 0.503, -0.173, 0.112),
            ],
            0.052,
            14,
        )
        pipe(
            s,
            "titanium",
            [(x, 0, h + 0.475), (x, -0.125, h + 0.607), (x * 0.77, -0.114, 1.281), (x * 0.39, -0.056, 1.421)],
            0.048,
            14,
        )
        for k in range(3):
            pipe(
                s,
                "engine-alloy",
                [
                    (x, 0.074, 0.183),
                    (x * 1.313, 0.145, h + 0.142),
                    (0.159 * d, 0.231, 0.734),
                    (0.102 * d, 0.163, 1.15 + k * 0.032),
                ],
                0.014 + k * 0.004,
                8,
            )
        rod(s, "titanium", (x * 0.68, -0.117, 0.098), (x * 1.1, 0.105, 0.527), 0.029, 12)
        box(s, "carbon-satin", (x * 0.843, 0.085, 1.238), (0.19, 0.192, 0.274), bevel=0.036)
    for z, r in ((0.432, 0.253), (0.577, 0.291), (0.928, 0.205), (1.112, 0.221)):
        drum(s, "carbon-satin", r, z - 0.029, z + 0.057, 44, bevel=0.013)
        ring(s, "bell-alloy", r, z - 0.015, 0.01, 40, 6)
    for a in circle(0, tau * 11 / 12, 11):
        bolt(s, "rim", a, 0.187, 1.311, 0.046, 0.078, n=8)
        bolt(s, "titanium", a, 0.259, 1.311, 0.033, 0.016, n=6)
    for a in circle(0, tau * 15 / 16, 15):
        rod(s, "rim", radial(a, 0.257, 1.381), radial(a, 0.257, 1.425), 0.022, 6)
    cap = finish(s, "raptor-three-housing", pivot)
    cap.scale.z = (2.81 - height) / 1.432
    return motor


def third_generation_cluster(parent):
    layout = []
    for count, r, h, phase in ((20, 4.369, 0.247, 0.5), (10, 2.541, 0.068, 0), (3, 0.926, 0, 0)):
        for i in range(count):
            a = tau * (i + phase) / count
            layout.append((radial(a, r, h), a))
    group = motors(parent, "raptor-booster", layout, raptor_three(parent))
    for motor in group.children:
        motor["outerFixed"] = int(motor["part"][-2:]) <= 20
    # Dark collars continue under the outer lip, around the visible top
    # of each engine. Keep the inset bolt field independent of the engine rig.
    s = skin()
    for i in range(20):
        a = (i + 0.5) * tau / 20
        r = 4.369
        drum(s, "carbon-satin", 0.379, 2.831, 3.113, 36, radial(a, r, 0), bevel=0.026)
        ring(s, "steel-C", 0.375, 2.869, 0.019, 40, 6, radial(a, r, 0))
        for t in circle(0, tau * 11 / 12, 11):
            p = radial(a, r, 2.843)
            rod(
                s,
                "bell-alloy",
                (p[0] + 0.334 * sin(t), p[1] - 0.334 * cos(t), 2.817),
                (p[0] + 0.334 * sin(t), p[1] - 0.334 * cos(t), 2.85),
                0.021,
                6,
            )
    finish(s, "block-three-engine-sockets", parent)


def ship_three_cluster(ship):
    for name, r, p in (("raptor-ship", 1.089, 0), ("rvac-ship", 2.983, 0.5)):
        points = []
        for j in range(3):
            a = (j + p) * tau / 3
            points.append((radial(a, r, 0.026 if p else 0.072), a))
        motors(ship, name, points, raptor_three(ship, p > 0.1))
