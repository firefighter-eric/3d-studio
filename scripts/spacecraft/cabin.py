"""Hawthorne seven-seat cabin based on photographs looking through the side hatch."""

finishes.update(
    {
        "honey": ("c9904f", 0.09, 0.499),
        "honey-rim": ("ebc284", 0.16, 0.391),
        "seat-shell": ("14161a", 0.431, 0.247),
        "cabin-liner": ("adb2bb", 0.736, 0.396),
        "webbing": ("191924", 0.12, 0.638),
        "control-bg": ("173452", 0.273, 0.318),
        "night-lamp": ("779ed7", 0.161, 0.273),
        "overhead-strip": ("e7f9ff", 0.083, 0.373),
        "floor-light": ("775bc9", 0.321, 0.387),
    }
)


def show_lamps():
    for key, power in (("night-lamp", 1.03), ("overhead-strip", 2.1), ("floor-light", 0.9)):
        mat = material(key)
        sh = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        sh.inputs["Emission Color"].default_value = mat.diffuse_color
        sh.inputs["Emission Strength"].default_value = power


def seat_shell(group):
    s = skin()
    # Profiles along the recliner: fore-aft, height, half-width and depth.
    course = [
        (-0.511, -0.084, 0.196, 0.031),
        (-0.473, -0.055, 0.204, 0.04),
        (-0.370, -0.027, 0.209, 0.045),
        (-0.236, 0.016, 0.211, 0.053),
        (-0.161, 0.055, 0.218, 0.065),
        (-0.119, 0.043, 0.211, 0.061),
        (0.051, -0.009, 0.185, 0.059),
        (0.171, -0.012, 0.186, 0.059),
        (0.219, 0.036, 0.183, 0.059),
        (0.298, 0.169, 0.22, 0.068),
        (0.409, 0.281, 0.243, 0.063),
        (0.506, 0.356, 0.228, 0.059),
        (0.555, 0.401, 0.165, 0.06),
        (0.636, 0.47, 0.132, 0.07),
        (0.697, 0.49, 0.129, 0.067),
        (0.721, 0.488, 0.114, 0.062),
    ]

    def edge(depth, narrow, side):
        return [(side * (w - narrow), y, z + depth) for y, z, w, h in course]

    # Cross sections follow the seat pan, flare out at the shoulders and close under the headrest.
    rows = []
    for y, z, w, d in course:
        rows.append(
            [
                (w * x, y, z + h * d)
                for x, h in (
                    (1, 0),
                    (0.934, -0.79),
                    (0.782, -1),
                    (-0.782, -1),
                    (-0.934, -0.79),
                    (-1, 0),
                    (-0.974, 0.56),
                    (-0.842, 0.81),
                    (-0.734, 0.276),
                    (0, 0.08),
                    (0.734, 0.276),
                    (0.842, 0.81),
                    (0.974, 0.56),
                )
            ]
        )
    loft(s, "seat-shell", rows[4:], True, True, True)
    # Open calf supports keep the lower headrests visible from the entrance.
    for d in (-1, 1):
        tube(s, "seat-shell", [(d * (w - 0.026), y, z) for y, z, w, _ in course[:6]], 0.024, 14)
        pipe(
            s,
            "seat-shell",
            [
                (d * 0.146, -0.396, -0.018),
                (d * 0.146, -0.479, -0.041),
                (d * 0.146, -0.511, -0.068),
                (d * 0.071, -0.511, -0.068),
            ],
            0.016,
            14,
        )
        box(s, "webbing", (d * 0.09, -0.457, -0.057), (0.137, 0.068, 0.021), bevel=0.007, tilt=0.25)
    for start, end in ((5, 8), (8, 13), (13, 16)):
        loft(
            s,
            "honey",
            [
                [
                    (w * x, y, z + h * d)
                    for x, h in (
                        (0.811, 0.79),
                        (0.794, 0.166),
                        (-0.794, 0.166),
                        (-0.811, 0.79),
                        (-0.709, 1.09),
                        (0, 1.31),
                        (0.709, 1.09),
                    )
                ]
                for y, z, w, d in course[start:end]
            ],
            True,
            True,
            True,
        )
    for d in (-1, 1):
        tube(s, "titanium", edge(0.026, 0.014, d), 0.006, 8)
        tube(s, "honey-rim", edge(0.054, 0.037, d)[5:], 0.0046, 8)
        # Shoulder harness and lap restraint stand clear of the fabric.
        points = [
            (x * d, y, z)
            for x, y, z in (
                (0.12, 0.573, 0.473),
                (0.121, 0.496, 0.446),
                (0.1, 0.387, 0.373),
                (0.081, 0.301, 0.286),
                (0.075, 0.259, 0.235),
                (0.066, 0.218, 0.144),
                (0.037, 0.093, 0.111),
                (0.014, 0.036, 0.112),
            )
        ]
        loft(
            s,
            "webbing",
            [
                [(x + 0.028 * q, y, z + h) for q, h in ((1, 0), (1, -0.009), (-1, -0.009), (-1, 0))]
                for x, y, z in points
            ],
            True,
            False,
            True,
        )
        pipe(
            s,
            "webbing",
            [(d * 0.213, -0.148, 0.076), (d * 0.176, -0.051, 0.128), (0, 0.028, 0.108)],
            0.017,
            12,
        )
        pipe(
            s,
            "seat-shell",
            [(d * 0.195, 0.193, 0.013), (d * 0.226, -0.067, 0.136), (d * 0.241, -0.281, 0.185)],
            0.022,
            16,
        )
        rod(s, "carbon-satin", (d * 0.24, -0.274, 0.184), (d * 0.24, -0.308, 0.219), 0.026, 18)
        box(s, "titanium", (d * 0.061, 0.115, 0.14), (0.074, 0.054, 0.031), bevel=0.008, tilt=0.43)
        for j in (-0.124, 0.211):
            rod(s, "steel", (d * 0.192, j, -0.123), (d * 0.192, j, -0.003), 0.011, 10)
    box(s, "carbon-satin", (0, 0.018, 0.113), (0.091, 0.065, 0.03), bevel=0.013)
    drum(s, "brushed-aluminium", 0.031, 0.125, 0.143, 32, (0, 0.018, 0), 0.003)
    drum(s, "oxide", 0.016, 0.141, 0.149, 32, (0, 0.018, 0))
    box(s, "carbon", (0, 0.076, -0.14), (0.373, 0.601, 0.063), bevel=0.017)
    return finish(s, "seat-u1", group)


def show_seats(parent):
    frame = skin()
    for layer, count, z in (("upper", 4, 1.758), ("lower", 3, 0.901)):
        row = node("crew-" + layer, parent)
        for i in range(count):
            x = (i - (count - 1) / 2) * 0.539
            if not i and count == 4:
                master = seat_shell(row)
                seat = master
            else:
                seat = linked(master, row, "seat-" + layer[0] + str(i + 1))
            seat.location = (x, 0.192 if count == 4 else -0.085, z)
            for y in (0.009, 0.453):
                if count == 4:
                    # The upper row is carried at its outside edges to free the floor.
                    rod(frame, "steel", (x - 0.224, y, z - 0.167), (x + 0.224, y, z - 0.167), 0.026, 16)
                else:
                    y -= 0.269
                    rod(frame, "carbon", (x, y, 0.446), (x, y, z - 0.139), 0.037, 20)
                    drum(frame, "latch-alloy", 0.09, 0.443, 0.483, 26, (x, y, 0))
        if count == 4:
            for y in (0.007, 0.451):
                rod(frame, "carbon-satin", (-1.25, y, z - 0.201), (1.25, y, z - 0.201), 0.046, 20)
                for d in (-1, 1):
                    rod(
                        frame,
                        "engine-alloy",
                        (1.218 * d, y, z - 0.19),
                        (0.899 * d, y - 0.145, 0.452),
                        0.029,
                        16,
                    )
                    rod(frame, "steel", (1.227 * d, y, z - 0.21), (1.411 * d, y, 1.645), 0.027, 16)
    finish(frame, "display-seat-frames", parent)


def cabin_envelope(parent):
    s = skin()
    lo = [(0.75, 0.426), (1.031, 0.498), (1.345, 0.786), (1.443, 1.021), (1.398, 1.44), (1.389, 1.798)]
    turn(s, "capsule-silk", lo[::-1], 164)
    drum(s, "show-carbon", 0.91, 0.348, 0.448, 144, bevel=0.035)
    ring(s, "floor-light", 0.87, 0.449, 0.015, 148)

    # Two stitched helical families on the visible section of the silver liner.
    def wall(a, z, d=0):
        return radial(a, 1.389 - 0.189 * (z - 1.798) + d, z)

    for a0, a1, l, h in (
        (0.29, tau - 0.29, 1.798, 2.978),
        (-0.29, 0.29, 1.798, 1.969),
        (-0.29, 0.29, 2.839, 2.978),
    ):
        rows = []
        for z in circle(l, h, 40):
            row = []
            for a in circle(a0, a1, 167 if a0 > 0 else 20):
                t = 0.009 * sin(48 * a + 3 * z) * cos(z * 47 - 6 * a) + 0.004 * cos(97 * a + 21 * z)
                row.append(wall(a, z, t))
            rows.append(row)
        loft(s, "cabin-liner", rows[::-1], closed=False)
    for j in range(42):
        for d in (-1, 1):
            pts = []
            for t in circle(0, 1, 37):
                a = j * tau / 42 + d * t * 0.868
                if 0.29 < a < tau - 0.29:
                    pts.append(wall(a, 1.802 + 1.174 * t, -0.012))
            if len(pts) > 1:
                tube(s, "brushed-aluminium", pts, 0.006, 6)
    for d in (-1, 1):
        a = d * pi / 2
        for key, radius, r, depth in (
            ("carbon", 0.326, 1.182, 0.063),
            ("night-lamp", 0.305, 1.164, 0.044),
            ("steel", 0.284, 1.124, 0.049),
            ("seal", 0.256, 1.113, 0.022),
            ("gold-glass", 0.233, 1.106, 0.022),
        ):
            bolt(s, key, a, r, 2.386, radius, depth, n=80)
        for i in range(24):
            t = i * tau / 24
            bolt(s, "carbon", a, 1.114, 2.386 + 0.268 * sin(t), 0.007, 0.019, 0.268 * cos(t))
        tube(s, "seat-shell", [wall(0.283 * d, z, -0.041) for z in circle(1.838, 2.957, 22)], 0.041)
        tube(s, "overhead-strip", [wall(pi + 0.113 * d, z, -0.016) for z in circle(1.802, 2.973, 20)], 0.041)
    # An overhead circular port and trim carry the instrument binnacle.
    turn(s, "ivory", [(0, 3.093), (0.546, 3.093), (0.982, 3.05), (1.163, 2.97), (1.184, 2.934)], 144)
    drum(s, "engine-alloy", 0.406, 3.041, 3.103, 92, bevel=0.019)
    drum(s, "titanium", 0.354, 3.027, 3.06, 96, bevel=0.011)
    for j in range(12):
        t = j * tau / 12
        rod(s, "rim", radial(t, 0.109, 3.023), radial(t, 0.349, 3.023), 0.006)
    drum(s, "gold-glass", 0.112, 3.008, 3.034, 72, bevel=0.006)
    ring(s, "overhead-strip", 1.147, 2.95, 0.015, 166)
    finish(s, "quilted-cabin", parent)


def crew_panel(parent):
    s = skin()
    # Four blue panes flank a dark central strip. Readouts are geometric marks.
    box(s, "carbon-satin", origin, (1.084, 0.077, 0.334), bevel=0.027)
    for i in range(-2, 3):
        x = 0.209 * i
        if i:
            box(s, "control-bg", (x, -0.039, 0), (0.196, 0.016, 0.296), bevel=0.008)
            for j in range(11):
                for k in range(2):
                    box(
                        s,
                        "night-lamp",
                        (x - 0.042 + 0.084 * k, -0.048, 0.021 * (5 - j)),
                        (0.026 + (0.019 * ((i * j + k) % 3)), 0.001, 0.003),
                    )
            box(s, "night-lamp", (x, -0.047, 0.133), (0.174, 0.002, 0.014))
            for dx in (-0.086, 0, 0.086):
                box(s, "night-lamp", (x + dx, -0.047, 0), (0.001, 0.002, 0.238))
        else:
            bolt(s, "rim", 0, 0.037, 0.101, 0.047, 0.016, n=36)
            bolt(s, "control-bg", 0, 0.046, 0.101, 0.036, 0.01, n=32)
            for j in range(3):
                for k in range(6):
                    box(
                        s,
                        "overhead-strip",
                        ((k - 2.5) * 0.025, -0.043, 0.016 - j * 0.039),
                        (0.014, 0.006, 0.021),
                    )
            for j in range(4):
                box(s, "honey-rim", ((j - 1.5) * 0.044, -0.046, -0.111), (0.036, 0.011, 0.015), bevel=0.004)
    display = finish(s, "show-displays", parent, (0, 0.118, 2.497), screens=5)
    display.rotation_euler.x = 0.536
    arm = skin()
    box(arm, "seal", (0, 0.229, 2.754), (0.202, 0.118, 0.583), bevel=0.021)
    for d in (-1, 1):
        box(arm, "steel", (d * 0.079, 0.166, 2.833), (0.02, 0.017, 0.321), bevel=0.006)
        pipe(
            arm,
            "titanium",
            [
                (0.518, 0.096, 2.58),
                (0.687, 0.049, 2.711),
                (0.831, 0.04, 2.724),
                (0.887, 0.172 * d, 2.834),
                (0.887, 0.212 * d, 3.062),
            ],
            0.019,
            12,
        )
    finish(arm, "display-boom", parent)


def show_cabin(parent):
    cabin = node("show-cabin", parent)
    show_lamps()
    cabin_envelope(cabin)
    show_seats(cabin)
    crew_panel(cabin)
