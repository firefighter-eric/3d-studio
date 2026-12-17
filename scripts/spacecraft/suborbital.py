"""High-altitude test vehicles. Coordinates local to the lower skirt lip, in metres."""

finishes.update(
    {
        "white-weld": ("dddedc", 0.56, 0.374),
        "crown-steel": ("a7abae", 0.83, 0.351),
        "panel-steel": ("c4c3be", 0.79, 0.31),
        "scarf-steel": ("777b80", 0.83, 0.42),
        "thermal-pad": ("e0ded7", 0.09, 0.66),
        "test-ceramic": ("373737", 0.11, 0.69),
        "test-carbon": ("222222", 0.14, 0.648),
    }
)


def rocket_curve(z, height):
    t = max(0, min(1, 1 - (height - z) / 14.574))
    return 4.5 * (1 - t * t) ** 0.813


def prototype_nose(s, height):
    # The pre-orbital cones show both longitudinal seams and the wider welds
    # where the large rolled sections meet.
    for i in range(8):
        a = tau * i / 8
        for k, (low, high) in enumerate(
            zip(
                (14.574, 12.5, 9.096, 6.478, 4.655, 3.378, 1.57, 0.63),
                (12.5, 9.096, 6.478, 4.655, 3.378, 1.57, 0.63, 0.168),
            )
        ):
            rows = []
            for z in circle(height - low, height - high, 9):
                r = rocket_curve(z, height)
                rows.append(
                    [
                        radial(a + u * tau / 8, r + 0.005 * sin(15 * u + k + 4 * z) * sin(pi * u), z)
                        for u in circle(0, 1, 22)
                    ]
                )
            loft(
                s, ("crown-steel", "steel", "crown-steel", "mill-steel")[(2 * i + k) % 4], rows, closed=False
            )
            tube(s, "weld", [row[0] for row in rows], 0.011, 7)
            tube(s, "weld", rows[0], 0.013, 7)
    tip = rocket_curve(height - 0.168, height)
    turn(
        s,
        "titanium",
        [(tip, height - 0.168), (tip * 0.778, height - 0.081), (0.043, height - 0.006), (0, height)],
        80,
    )
    for i in range(5):
        a = (i + 0.364) * tau / 5
        z = height - 1.706
        bolt(s, "titanium", a, rocket_curve(z, height) - 0.146, z, 0.115, 0.214, n=24)
        bolt(s, "shadow", a, rocket_curve(z, height) + 0.054, z, 0.057, 0.023, n=20)


def movable_flap(parent, d, fore, height):
    s, foot = skin(), skin()
    if fore:
        anchor = height - 12.294
        slope = -0.194
        length = 7.974
        root = 4.836
        # These outlines are expressed in the tilted hinge frame. The tip
        # has a wider trailing edge than the 2019 presentation vehicle.
        stations = ((0, 3.413, -0.542), (3.541, 4.062, 3.214), (7.974, 0.154, 7.916))
        thick = 0.198
    else:
        anchor = 0.193
        slope = 0
        length = 14.699
        root = 4.914
        stations = ((0, 4.195, 0.103), (6.508, 4.144, 6.516), (length, 0.17, length - 0.075))
        thick = 0.257
    rot = slope * d

    def mount(z, y=0):
        return (d * root + z * sin(rot), y, anchor + z * cos(rot))

    for z in (0, 0.505 * length, length):
        x, y, h = mount(z)
        r = rocket_curve(h, height)
        brace(foot, "engine-alloy", (d * (r - 0.176), y, h), (x, y, h), 0.278, 0.329, pi / 2)
        for j in (-1, 1):
            y = 0.182 * j
            brace(
                foot,
                "panel-steel",
                (d * (r - 0.258), y, h + (0.325 if z == 0 else -0.325)),
                (x, y, h),
                0.073,
                0.188,
                pi / 2,
            )
        axle(foot, d * pi / 2, abs(x), h, 0.577, 0.136, "titanium")
    # Fill the shallow crescent between the sloped pivot and the curved shoulder.
    if fore:
        for k in (-1, 1):
            y = k * 0.228
            pipe(
                foot,
                "copper" if k < 0 else "steel",
                [
                    (4.275 * d, y, anchor - 0.582),
                    (4.659 * d, y, anchor - 0.343),
                    (4.741 * d, y, anchor - 0.118),
                    (4.792 * d, y, anchor),
                ],
                0.034,
                10,
            )
        shapes = []
        for z in circle(0.116, length - 0.078, 36):
            x, y, h = mount(z)
            r = rocket_curve(h, height)
            shapes.append(
                [
                    (d * xx, yy, h)
                    for xx, yy in [
                        (r - 0.153, -0.153),
                        (abs(x) - 0.122, -0.109),
                        (abs(x) - 0.122, 0.124),
                        (r - 0.153, 0.179),
                    ][::d]
                ]
            )
        loft(foot, "titanium", shapes, caps=True)
    else:
        joint_cover(foot, d * pi / 2, 0.041, 18.458, 0.957, 0.341)
    rod(foot, "engine-alloy", mount(0), mount(length), 0.118, 36)
    for j in range(14):
        rod(s, "bell-alloy", (0, 0, length * j / 14 + 0.027), (0, 0, length * (j + 1) / 14 - 0.027), 0.15, 32)

    # Curved perimeter, stepped skin panels, rounded leading edge and thin seam reveals.
    def point(t, a, b):
        return a + (b - a) * t

    def row(t, low, high, k=1):
        z, w, e = [point(t, p, q) for p, q in zip(low, high)]
        outline = [
            (0.0, -0.59),
            (0.01, -0.872),
            (0.023, -0.974),
            (0.048, -1),
            (0.375, -0.998),
            (0.701, -0.915),
            (0.901, -0.681),
            (0.961, -0.519),
            (0.99, -0.32),
            (1, 0),
            (0.99, 0.32),
            (0.961, 0.519),
            (0.901, 0.681),
            (0.701, 0.915),
            (0.375, 0.998),
            (0.048, 1),
            (0.023, 0.974),
            (0.01, 0.872),
            (0.0, 0.59),
        ]
        return [(d * (0.079 + w * x), y * k * thick, z + (e - z) * x) for x, y in outline[::d]]

    for j, (lo, hi) in enumerate(zip(stations, stations[1:])):
        n = 4 if fore else (5 if not j else 7)
        for i in range(n):
            t = i / n
            nxt = (i + 1) / n
            loft(
                s,
                ("panel-steel", "steel", "mill-steel", "panel-steel")[i % 4],
                [
                    row(t, lo, hi, 0.984),
                    row(t + 0.0016, lo, hi),
                    row(t + 0.0036, lo, hi),
                    row(nxt - 0.0048, lo, hi),
                    row(nxt - 0.003, lo, hi),
                    row(nxt, lo, hi, 0.984),
                ],
            )
            loft(s, "weld", [row(t, lo, hi, 1.001), row(t + 0.002, lo, hi, 1.004)])
            for q in (0.112, 0.365, 0.59, 0.839):
                sample = row(t + q / n, lo, hi)
                for u in (4, 14):
                    x, y, z = sample[u]
                    rod(s, "bell-alloy", (x, 0, z), (x, y * 1.028, z), 0.014, 7)
        edge = 0 if j == 0 else 1
        loft(s, "weld", [row(t, lo, hi, 0.99) for t in ((0, 0.002) if edge == 0 else (0.997, 1))], caps=True)
        for u in (6, 12):
            tube(s, "weld", [row(t, lo, hi, 1.002)[u] for t in circle(0, 1, 16)], 0.012, 7)
    part = ("forward" if fore else "rear") + "-flap-" + ("right" if d > 0 else "left")
    finish(foot, part + "-mount", parent)
    flap = finish(s, part, parent, mount(0), articulation="flap")
    flap.rotation_euler.y = rot
    return flap


def header_and_ports(parent, height):
    s = skin()
    for a in (0, pi):
        # Small paired vent housings visible at the roll ends.
        for d in (-1, 1):
            t = a + d * 0.692
            for z in (height - 15.578, 2.557):
                plate(s, "weld", t, 4.474, z, 0.53, 0.451, 0.118, 0.022)
                plate(s, "titanium", t, 4.526, z, 0.482, 0.398, 0.079, 0.035)
                for k in (-1, 1):
                    bolt(s, "steel", t, 4.56, z, 0.092, 0.067, k * 0.114, 28)
                    bolt(s, "shadow", t, 4.624, z, 0.067, 0.011, k * 0.114, 28)
        h = height - 19.225
        for dz in (0, 0.218):
            bolt(s, "titanium", a, 4.422, h + dz, 0.141, 0.126, n=32)
            bolt(s, "mill-steel", a, 4.543, h + dz, 0.092, 0.048, n=32)
    finish(s, "attitude-port-groups", parent)


def flapped_vehicle(parent, height, later=False):
    s = skin()
    seam = height - 14.574
    shell_sections(s, 0.015, seam, 20, 1, 4.5, 0.0048, True)
    prototype_nose(s, height)
    for z in (1.138, 4.791, 17.91, seam - 0.092, seam + 0.013):
        ring(s, "weld", 4.497, z, 0.023, 160)
    for i in range(32):
        a = i * tau / 32
        for z in (0.369, 1.045, 1.312, 4.395):
            bolt(s, "titanium", a, 4.465, z, 0.032, 0.054, n=10)
    finish(s, "flight-shell", parent)
    s = skin()
    for d in (-1, 1):
        a = d * pi / 2
        joint_cover(s, a, 13.96, height - 11.991, 0.738, 0.161)
        for j in (-1, 1):
            r = 4.532
            x = j * 0.396
            pipe(
                s,
                "steel",
                [
                    radial(a, 4.37, 12.93, x),
                    radial(a, r, 14.385, x),
                    radial(a, r, height - 12.387, x),
                    radial(a, 4.185, height - 11.883, x),
                ],
                0.049,
                12,
            )
            for z in circle(16.25, height - 12.52, 17):
                plate(s, "engine-alloy", a, 4.54, z, 0.216, 0.052, 0.16, 0.009, x)
        for z in (3.913, 13.791, height - 12.858):
            plate(s, "mill-steel", a, 4.623, z, 0.853, 0.478, 0.161, 0.069)
    # The long seam and service chase run on the leeward side.
    a = pi
    joint_cover(s, a, 0.133, height - 24.735, 0.682 if later else 0.454, 0.247)
    for i in range(4):
        dx = (i - 1.5) * 0.173
        pipe(
            s,
            "steel",
            [
                radial(a, 4.321, 0.147, dx),
                radial(a, 4.704, 0.883, dx),
                radial(a, 4.704, 12.384, dx),
                radial(a, 4.663, 14.674, dx),
                radial(a, 4.373, 14.987, dx),
            ],
            0.069,
            12,
        )
    for z in (4.392, 8.074, 10.27, 12.136, 14.415):
        plate(s, "titanium", a, 4.693, z, 0.898, 0.119, 0.184, 0.019)
    for z in (6.37, 6.711, 6.91, 10.184, 14.91):
        plate(s, "steel", a, 4.627, z, 0.629, 0.213, 0.437, 0.033)
        for d in (-1, 1):
            bolt(s, "engine-alloy", a, 4.836, z, 0.086, 0.057, d * 0.138, 24)
            bolt(s, "shadow", a, 4.886, z, 0.057, 0.019, d * 0.138, 16)
    finish(s, "longitudinal-rails", parent)
    header_and_ports(parent, height)
    for d in (-1, 1):
        for fore in (True, False):
            movable_flap(parent, d, fore, height)
    test_bay(parent, [(i * tau / 3, 0.964) for i in range(3)])
