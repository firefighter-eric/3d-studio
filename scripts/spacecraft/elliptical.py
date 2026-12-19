"""Exposed stainless heads and open hat-section stringers on the short EDOME articles."""

finishes.update(
    {
        "stretch-pearl": ("d2d0c8", 0.714, 0.409),
        "stretch-silver": ("c6c5be", 0.747, 0.383),
        "stretch-bead": ("958c80", 0.777, 0.386),
        "stretch-join": ("9d8878", 0.688, 0.42),
        "rib-front": ("d6d4d1", 0.773, 0.284),
        "rib-side": ("a2a1a1", 0.817, 0.323),
    }
)


def elliptical_head(parent, name, z, depth, upper, stub, tabs=False):
    # The crown disk, port and the meridional seams are visible from below.
    # Use the same tooling upside down, keeping the exposed surface normals.
    head = node(name, parent, (0, 0, z))
    if not upper:
        head.rotation_euler.x = pi
    panels = node(name + "-panels", head)
    count = 16
    radius = 4.486
    end = 1.386
    angles = circle(0, end, 46)
    pitch = tau / count
    s = skin()

    def panel(t, a):
        # Slight oil canning in the formed sheets, small draw-in at the rolled edges.
        u = a / pitch
        side = (2 * u - 1) ** 10
        draw = 0.006 * sin(2.43 * t) * (cos(4 * pi * u + 2 * t) - side)
        r = radius * cos(t) + draw * cos(t)
        z = depth * sin(t) + draw * sin(t)
        return radial(a, r, z)

    for i in range(2):
        s = skin()
        grid = [
            pitch * u
            for u in (
                0,
                0.011,
                0.026,
                0.055,
                0.111,
                0.17,
                0.238,
                0.31,
                0.404,
                0.5,
                0.596,
                0.69,
                0.762,
                0.83,
                0.889,
                0.945,
                0.974,
                0.989,
                1,
            )
        ]
        loft(
            s,
            "stretch-pearl" if i == 0 else "stretch-silver",
            [[panel(t, a) for a in grid] for t in angles],
            closed=False,
        )
        # A discoloured strip and narrow rounded bead follow the actual profile.
        loft(
            s,
            "stretch-bead",
            [
                [
                    radial(
                        a / max(0.2, cos(t)),
                        radius * cos(t) + 0.004 * cos(t),
                        depth * sin(t) + 0.004 * sin(t),
                    )
                    for a in (-0.0036, 0, 0.0036)
                ]
                for t in angles
            ],
            closed=False,
        )
        tube(s, "test-grey", [radial(0, radius * cos(t), depth * sin(t)) for t in angles], 0.008, 7)
        if tabs:
            for j, t in enumerate((0.54, 0.943)):
                a = 0.52 * pitch
                pt = radial(a, radius * cos(t), depth * sin(t))
                # Local tilt approximates the observed slant of the lifting points.
                tilt = -0.86 - j * 0.32
                box(s, "test-weld", pt, (0.148, 0.052, 0.135), a, 0.011, tilt)
                x, y, h = pt
                box(
                    s,
                    "engine-alloy",
                    (x + 0.009, y - 0.033, h + 0.043),
                    (0.038, 0.105, 0.122),
                    a,
                    0.007,
                    tilt,
                )
                rod(
                    s,
                    "test-weld",
                    (x - 0.016, y - 0.062, h + 0.065),
                    (x + 0.035, y - 0.062, h + 0.065),
                    0.034,
                    20,
                )
        part = finish(s, name + "-panel-" + str(i + 1), panels, az=i * pitch)
        for j in range(i + 2, count, 2):
            linked(part, panels, name + "-panel-" + str(j + 1)).rotation_euler.z = j * pitch

    s = skin()
    edge = radius * cos(end)
    h = depth * sin(end)
    ring(s, "test-grey", 4.479, 0, 0.017, 192)
    ring(s, "stretch-join", edge, h, 0.024, 128)
    ring(s, "test-grey", edge - 0.035, h + 0.009, 0.011, 128)
    turn(
        s,
        "test-rolled",
        [
            (edge, h),
            (0.791, h + 0.013),
            (0.72, h + 0.022),
            (0.613, h + 0.031),
            (0.452, h + 0.037),
            (0.233, h + 0.043),
            (0.126, h + 0.045),
            (0.083, h + 0.043),
        ],
        128,
    )
    finish(s, name + "-crown", head)
    s = skin()
    # Open face with a recessed throat and a dark return, no inferred internals.
    turn(
        s,
        "test-grey",
        [
            (0.142, -0.023),
            (0.146, 0.018),
            (0.138, 0.042),
            (0.107, 0.052),
            (0.095, 0.063),
            (0.095, stub - 0.053),
        ],
        80,
    )
    turn(
        s,
        "test-alloy",
        [
            (0.094, stub - 0.07),
            (0.143, stub - 0.05),
            (0.145, stub - 0.044),
            (0.145, stub - 0.006),
            (0.139, stub),
            (0.079, stub),
            (0.076, stub - 0.009),
        ],
        80,
    )
    turn(s, "engine-alloy", [(0.076, stub - 0.009), (0.076, 0.025)], 80)
    drum(s, "shadow", 0.077, 0.008, 0.027, 72)
    ring(s, "stretch-bead", 0.097, stub * 0.62, 0.009, 64)
    ring(s, "test-grey", 0.153, 0.017, 0.01, 80)
    for j in range(10):
        a = tau * j / 10
        drum(s, "engine-alloy", 0.011, stub - 0.058, stub + 0.001, 12, radial(a, 0.119, 0))
        drum(s, "titanium", 0.014, stub + 0.001, stub + 0.008, 6, radial(a, 0.119, 0), 0.002)
    # Small adjacent blanking plug on the disk.
    pt = radial(0.936, 0.514, 0)
    drum(s, "test-alloy", 0.089, -0.034, 0.038, 40, pt, 0.012)
    drum(s, "titanium", 0.054, 0.037, 0.058, 8, pt, 0.006)
    drum(s, "test-tack", 0.031, 0.057, 0.073, 20, pt, 0.004)
    finish(s, name + "-pipe", head, (0, 0, h + 0.042))
    return head


def edome_ribs(parent, prefix, base, high, total, phase):
    group = node(prefix + "-stringers", parent, (0, 0, base))
    s = skin()
    # Folded hat profile. Both ends are open. The angled lead-in exposes the
    # shadow beneath the web, even when looking straight along the cylinder.
    profile = [
        (-0.106, 0),
        (-0.088, 0.001),
        (-0.078, 0.005),
        (-0.071, 0.011),
        (-0.067, 0.02),
        (-0.055, 0.073),
        (-0.052, 0.081),
        (-0.047, 0.085),
        (-0.04, 0.087),
        (0.04, 0.087),
        (0.047, 0.085),
        (0.052, 0.081),
        (0.055, 0.073),
        (0.067, 0.02),
        (0.071, 0.011),
        (0.078, 0.005),
        (0.088, 0.001),
        (0.106, 0),
    ]
    for side in (0, 1):
        strips = []
        for i, (x, y) in enumerate(profile):
            t = min(1, y / 0.087)
            x *= 1 - 0.071 * side
            r = 4.506 + y - 0.005 * side
            strips.append(
                [
                    (x, -r, z)
                    for z in (0.015 + 0.055 * t, 0.109, 0.174, high - 0.158, high - 0.095, high - 0.046 * t)
                ]
            )
        for j, (a, b) in enumerate(zip(strips, strips[1:])):
            key = "rib-front" if 7 <= j <= 9 and not side else "rib-side"
            loft(s, key, [list(row) for row in zip(a, b)][:: 1 - 2 * side], closed=False)
        if not side:
            outside = strips
        else:
            for i in (0, -1):
                loft(s, "test-grey", [strips[i], outside[i]][:: 1 + 2 * i], closed=False)
                loft(
                    s,
                    "test-grey",
                    [[line[i] for line in f] for f in (strips, outside)][:: 1 + 2 * i],
                    closed=False,
                )
    for j in range(round(high / 0.095)):
        h = 0.077 + j * 0.095
        for side in (-1, 1):
            bolt(s, "test-tack", 0, 4.493, h, 0.012, 0.016, side * 0.09, 8)
    for z in (0.038, high - 0.03):
        for side in (-1, 1):
            plate(s, "test-grey", 0, 4.51, z, 0.038, 0.044, 0.023, 0.006, side * 0.088)
    rib = finish(s, prefix + "-rib-1", group, az=phase)
    for i in range(1, total):
        linked(rib, group, prefix + "-rib-" + str(i + 1)).rotation_euler.z = phase + tau * i / total
