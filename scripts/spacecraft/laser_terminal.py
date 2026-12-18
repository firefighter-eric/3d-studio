"""Early Starlink optical links. The two diagonal covers are distinct from
the output aperture. Exterior proportions only, with an illustrative pivot.
"""

finishes.update(
    {
        "link-alloy": ("aeb0b5", 0.846, 0.231),
        "lens-AR": ("4d8dba", 0.755, 0.076),
        "lens-edge": ("172450", 0.521, 0.094),
        "filter-glass": ("2e3043", 0.635, 0.109),
        "link-back": ("646a79", 0.707, 0.239),
    }
)


def elbow(parent, name, reversed_arm=False):
    bend = node(name, parent)
    if reversed_arm:
        bend.rotation_euler.x = pi
    s = skin()
    # The outside of each elbow is trimmed by the diagonal cover plane.
    section = [(0.032 * sin(a), 0.032 * cos(a)) for a in circle(0, tau, 80)[:-1]]
    loft(
        s,
        "link-alloy",
        [
            [(x, 0.052, z) for x, z in section[::-1]],
            [(x, max(z, -0.021 - z), z) for x, z in section[::-1]],
        ],
    )
    loft(
        s,
        "link-alloy",
        [
            [(x, y, max(y, -0.021 - y)) for x, y in section[::-1]],
            [(x, y, 0.052) for x, y in section[::-1]],
        ],
    )
    drum(s, "titanium", 0.033, 0.046, 0.053, 64, bevel=0.0014)
    for d in (-1, 1):
        rod(s, "steel", (d * 0.027, 0.018, 0.024), (d * 0.037, 0.018, 0.024), 0.0049, 24)
        rod(s, "seal", (d * 0.037, 0.018, 0.024), (d * 0.0377, 0.018, 0.024), 0.0026, 6)
    finish(s, "folded-tube", bend)
    s = skin()
    drum(s, "titanium", 0.038, -0.004, 0.004, 80, bevel=0.0011)
    turn(
        s,
        "link-alloy",
        [
            (0.037, 0.001),
            (0.039, 0.002),
            (0.039, 0.005),
            (0.038, 0.006),
            (0.0348, 0.006),
            (0.034, 0.004),
            (0.034, 0.001),
            (0.037, 0.001),
        ],
        80,
    )
    drum(s, "link-back" if reversed_arm else "filter-glass", 0.0338, 0.003, 0.0051, 80, bevel=0.0006)
    ring(s, "seal", 0.0339, 0.005, 0.0006, 80)
    for i in range(8):
        a = tau * i / 8
        drum(s, "steel", 0.0014, 0.005, 0.0068, 16, radial(a, 0.036, 0))
        drum(s, "carbon", 0.0009, 0.0067, 0.00685, 6, radial(a, 0.036, 0))
    if reversed_arm:
        for i in range(3):
            a = tau * i / 3
            rod(s, "titanium", radial(a, 0.004, 0.005), radial(a, 0.029, 0.005), 0.00098, 10)
            rod(s, "link-alloy", radial(a, 0.004, 0.005), radial(a + tau / 3, 0.004, 0.005), 0.00087, 10)
            drum(s, "steel", 0.002, 0.004, 0.0069, 16, radial(a, 0.004, 0))
    cover = finish(s, "diagonal-cover", bend, (0, -0.011, -0.011))
    cover.rotation_euler.x = 0.75 * pi


def laser_unit(bus, label, at, az, twist):
    root = node(label + "-terminal", bus, at, az)
    s = skin()
    box(s, "carbon-satin", (0, 0.018, 0.006), (0.172, 0.09, 0.15), bevel=0.012)
    for d in (-1, 1):
        box(s, "titanium", (d * 0.078, 0.004, 0.004), (0.034, 0.113, 0.163), bevel=0.0047)
        for k in (-1, 1):
            bolt(s, "steel", 0, 0.051, 0.063 * k, 0.006, 0.006, d * 0.081, 8)
    for key, r, start, end in (
        ("engine-alloy", 0.065, 0.026, 0.081),
        ("carbon", 0.067, 0.058, 0.079),
        ("titanium", 0.055, 0.078, 0.089),
        ("seal", 0.053, 0.088, 0.095),
        ("link-alloy", 0.042, 0.092, 0.12),
    ):
        bolt(s, key, 0, start, 0, r, end - start, 0, 80)
    for i in range(10):
        a = tau * i / 10
        bolt(s, "steel", 0, 0.077, 0.059 * sin(a), 0.003, 0.006, 0.059 * cos(a), 8)
    for d in (-1, 1):
        pipe(
            s,
            "seal",
            [
                (d * 0.042, 0.014, -0.028),
                (d * 0.064, -0.043, -0.058),
                (d * 0.051, -0.089, -0.043),
                (d * 0.032, -0.113, -0.01),
            ],
            0.0024,
        )
    finish(s, "inboard-drive", root)
    arm = node(label + "-elbow", root, (0, -0.167, 0), tiltAngle=0.336 if label == "side" else -0.29)
    elbow(arm, "first-bend")
    s = skin()
    drum(s, "seal", 0.034, 0.049, 0.057, 80)
    ring(s, "steel", 0.033, 0.053, 0.0018, 64)
    armature = [
        (-0.046, -0.029),
        (0.029, -0.029),
        (0.05, -0.015),
        (0.051, 0.021),
        (0.038, 0.031),
        (-0.041, 0.031),
        (-0.054, 0.01),
    ]
    clip_plate(s, "link-alloy", armature, 0.048, 0.009, 0.0009)
    for k in range(2):
        x = -0.04 if not k else 0.042
        drum(s, "link-alloy", 0.01 if not k else 0.015, 0.016, 0.058, 48, (x, 0.006, 0), 0.0012)
        drum(s, "titanium", 0.007, 0.055, 0.06, 32, (x, 0.006, 0), 0.001)
        drum(s, "steel", 0.004, 0.058, 0.061, 8, (x, 0.006, 0))
    finish(s, "swing-drive", arm)
    turret = node(label + "-turret", arm, (0, 0, 0.108), twist, scanAngle=1.15 if twist < 0 else -0.942)
    elbow(turret, "second-bend", True)
    s = skin()
    turn(
        s,
        "link-alloy",
        [
            (0.032, 0.045),
            (0.033, 0.047),
            (0.033, 0.067),
            (0.032, 0.069),
            (0.029, 0.069),
            (0.028, 0.067),
            (0.028, 0.045),
            (0.032, 0.045),
        ],
        96,
    )
    turn(
        s,
        "carbon-satin",
        [(0.028, 0.042), (0.028, 0.067), (0.027, 0.068), (0.024, 0.068), (0.024, 0.046)],
        96,
    )
    for k in range(4):
        ring(s, "titanium", 0.0329, 0.048 + k * 0.0046, 0.00068, 96, 6)
    turn(s, "lens-edge", [(0.026, 0.054), (0.026, 0.063), (0.021, 0.063), (0.021, 0.054), (0.026, 0.054)], 96)
    turn(s, "lens-AR", [(0.0216 * t, 0.063 - 0.0029 * t * t) for t in circle(1, 0, 14)], 96)
    head = finish(s, label + "-objective", turret)
    head.rotation_euler.x = pi / 2
