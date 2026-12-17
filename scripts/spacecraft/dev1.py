"""F9R Dev1, June 2014. Exterior shapes taken from the wide and onboard views."""

finishes.update(
    {
        "graphite": ("252834", 0.46, 0.337),
        "fin-edge": ("3d4248", 0.551, 0.307),
        "heat-shield": ("393639", 0.327, 0.448),
        "porcelain": ("ededea", 0.201, 0.327),
    }
)


def dev_fin(stage, i, a):
    h = 42.574
    # The June film shows the head of the panel at the hinge, with the frame
    # folding down the hull. Build and retain the grid as open strips.
    s = skin()
    plate(s, "ivory", a, 1.854, h, 0.596, 0.683, 0.191, 0.067)
    plate(s, "titanium", a, 1.955, h, 0.474, 0.461, 0.134, 0.043)
    for d in (-1, 1):
        plate(s, "fin-edge", a, 2.005, h, 0.106, 0.208, 0.308, 0.029, d * 0.202)
        for z in (h + 0.21, h - 0.21):
            bolt(s, "steel", a, 1.954, z, 0.019, 0.019, d * 0.196)
    finish(s, "fin-saddle", stage)
    hinge = node("grid-fin-" + str(i), stage, radial(a, 2.107, h), a, articulation="grid-fin", azimuth=a)
    s = skin()
    axle(s, 0, 0, 0, 0.541, 0.085)
    for d in (-1, 1):
        brace(s, "graphite", (d * 0.085, 0, 0), (d * 0.231, 0, -0.313), 0.089, 0.119, 0, 0.012)
    contour = [
        (-0.658, -0.557),
        (-0.372, -0.262),
        (0.372, -0.262),
        (0.658, -0.557),
        (0.658, -1.441),
        (0.348, -1.701),
        (-0.348, -1.701),
        (-0.658, -1.441),
    ]
    edges = list(zip(contour, contour[1:] + contour[:1]))
    for (x1, z1), (x2, z2) in edges:
        brace(s, "graphite", (x1, 0, z1), (x2, 0, z2), 0.206, 0.067, pi / 2, 0.012)
        for f in (-1, 1):
            rod(s, "fin-edge", (x1, f * 0.103, z1), (x2, f * 0.103, z2), 0.011, 8)
    for m in (-1, 1):
        for j in range(-9, 10):
            k = j * 0.166 - 0.983
            points = []
            for (x1, z1), (x2, z2) in edges:
                t0 = z1 - m * x1 - k
                t1 = z2 - m * x2 - k
                if (t0 < 0) != (t1 < 0):
                    u = t0 / (t0 - t1)
                    points.append((x1 + (x2 - x1) * u, 0, z1 + (z2 - z1) * u))
            if len(points) == 2:
                brace(s, "fin-edge", *points, 0.183, 0.021, pi / 2, 0.003)
    finish(s, "prototype-lattice", hinge)


def dev_leg(first, i, a):
    foot = node("test-leg-" + str(i), first, az=a, articulation="fixed-leg")
    s = skin()
    # Two slim black longerons frame a pale curved inlay. Unlike a
    # stacked Falcon the feet are already down in both display states.
    x, y, _ = radial(0, 9.739, 0.104)
    box(s, "carbon", (x, y, 0.083), (0.523, 0.626, 0.166), 0, 0.047)
    box(s, "heat-shield", (x, y, 0.155), (0.466, 0.478, 0.144), 0, 0.049)
    axle(s, 0, 9.604, 0.231, 0.46, 0.082)
    rows = []
    for r, z, w, t in [
        (1.695, 3.785, 1.083, 0.279),
        (2.015, 3.639, 1.094, 0.291),
        (2.716, 3.309, 1.03, 0.302),
        (4.15, 2.633, 0.846, 0.273),
        (5.992, 1.811, 0.641, 0.224),
        (7.592, 1.097, 0.438, 0.19),
        (9.22, 0.349, 0.248, 0.126),
        (9.688, 0.191, 0.177, 0.088),
    ]:
        row = [(v * w, -r, z + t * (1 - 0.33 * v * v)) for v in circle(-1, 1, 28)]
        row += [(v * w, -r, z - t * 0.52 * (1 - 0.32 * v * v)) for v in circle(1, -1, 20)]
        rows.append(row)
    loft(s, "porcelain", rows[::-1], caps=True)
    for d in (-1, 1):
        path = [row[0 if d == -1 else 28] for row in rows]
        tube(s, "graphite", path, [0.118, 0.119, 0.117, 0.099, 0.089, 0.065, 0.058, 0.041], 20)
        root = radial(0, 1.704, 3.828, d * 0.866)
        plate(s, "graphite", 0, 1.678, 3.847, 0.325, 0.679, 0.367, 0.065, d * 0.844)
        axle(s, 0, 1.874, 3.798, 0.296, 0.149, "titanium", d * 0.893)
        brace(s, "carbon", root, radial(0, 2.956, 3.526, d * 0.798), 0.137, 0.118, 0)
    # Interpolate the attachment curve before positioning the two rows
    # of fasteners. Constant radial offsets would leave them in mid-air.
    profile = [
        (3.699, 0.978, 2.034),
        (4.694, 0.963, 2.076),
        (6.38, 0.709, 2.117),
        (8.351, 0.315, 2.032),
        (8.788, 0.197, 2.029),
    ]
    cowl = []
    for z, w, r in profile:
        cowl.append(
            [
                radial(v * w / r, r if outside else 1.803, z)
                for outside in [True, False]
                for v in (circle(-1, 1, 32) if outside else circle(1, -1, 32))
            ]
        )
    loft(s, "carbon", cowl, caps=True)
    tube(s, "carbon-satin", [(0, -r, z) for z, w, r in profile], 0.058)
    for d in (-1, 1):
        for (z, w, r), (zz, ww, rr) in zip(profile, profile[1:]):
            for t in (0.221, 0.738):
                radius = r + (rr - r) * t
                width = w + (ww - w) * t
                bolt(s, "steel", d * 0.787 * width / radius, radius - 0.008, z + (zz - z) * t, 0.017, 0.023)
        tube(s, "carbon-satin", [radial(d * 0.929 * w / r, r, z) for z, w, r in profile], 0.019, 8)
    strut = radial(0, 2.135, 8.707)
    lower = radial(0, 9.597, 0.266)
    sleeved(
        s,
        strut,
        lower,
        0.174,
        [
            ("carbon-satin", 0, 0.293, 1.123),
            ("graphite", 0.277, 0.519, 1.016),
            ("carbon", 0.49, 0.733, 0.924),
            ("carbon-satin", 0.71, 0.96, 0.797),
            ("titanium", 0.953, 1, 0.667),
        ],
    )
    for u, k in ((0.033, 1.166), (0.284, 1.158), (0.508, 1.078), (0.724, 0.985), (0.942, 0.853)):
        sleeved(
            s,
            strut,
            lower,
            0.174,
            [("engine-alloy", u, u + 0.016, k), ("titanium", u + 0.01, u + 0.014, k + 0.01)],
        )
    plate(s, "heat-shield", 0, 1.98, 8.678, 0.491, 0.287, 0.407, 0.058)
    axle(s, 0, 2.135, 8.707, 0.466, 0.145, "carbon")
    for d in (-1, 1):
        rod(s, "titanium", radial(0, 1.943, 8.793, d * 0.209), radial(0, 1.817, 8.994, d * 0.174), 0.044, 16)
    path = [
        (0, -r, z) for r, z in ((1.74, 4.023), (2.41, 3.837), (3.982, 3.076), (5.713, 2.15), (6.666, 1.699))
    ]
    tube(s, "graphite", path, [0.335, 0.375, 0.277, 0.158, 0.033], 24)
    finish(s, "two-tone-deployed-leg", foot)


def dev_deck(first):
    deck = node("development-engine-bay", first)
    s = skin()
    turn(
        s,
        "heat-shield",
        [(1.549, 3.651), (1.588, 3.143), (1.817, 3.127), (1.844, 3.175), (1.844, 3.826), (1.803, 3.891)],
        160,
    )
    drum(s, "carbon", 1.692, 3.457, 3.751, 168, bevel=0.062)
    for j in range(40):
        a = tau * j / 40
        plate(s, "carbon", a, 1.821, 3.47, 0.193, 0.536, 0.067, 0.016)
        for z in (3.198, 3.689):
            bolt(s, "steel", a, 1.844, z, 0.017, 0.015)
        plate(s, "engine-alloy", a, 1.58, 3.356, 0.058, 0.364, 0.053, 0.012)
    for a in (0, pi):
        for dx in (-0.876, -0.255, 0.255, 0.876):
            brace(
                s,
                "graphite",
                radial(a, 0.598, 3.398, dx),
                radial(a, 1.326, 3.381, dx * 0.927),
                0.103,
                0.092,
                a,
            )
    for x in (-1.162, 0, 1.162):
        ring(s, "titanium", 0.473, 3.399, 0.036, 56, 8, (x, 0, 0))
        drum(s, "engine-alloy", 0.462, 3.33, 3.483, 64, (x, 0, 0), 0.027)
        drum(s, "titanium", 0.196, 3.122, 3.46, 48, (x, 0, 0), 0.023)
        for j in range(8):
            a = tau * j / 8
            rod(
                s,
                "steel",
                (x + 0.163 * cos(a), 0.163 * sin(a), 3.104),
                (x + 0.423 * cos(a), 0.423 * sin(a), 3.383),
                0.026,
                12,
            )
        for j in range(20):
            a = tau * j / 20
            drum(s, "brass", 0.018, 3.305, 3.342, 6, (x + 0.365 * cos(a), 0.365 * sin(a), 0))
    finish(s, "three-bell-deck", deck)
    motors(deck, "merlin-1d", [((x, 0, 1.609), pi if x > 0 else 0) for x in (-1.162, 0, 1.162)])


def dev_one(root):
    first = node("test-article", root)
    dev_deck(first)
    s = skin()
    drum(s, "porcelain", 1.83, 3.717, 40.238, 224, bevel=0.048)
    turn(
        s,
        "ceramic-white",
        [
            (1.773, 40.132),
            (1.83, 40.203),
            (1.83, 46.942),
            (1.816, 47.037),
            (1.773, 47.102),
            (1.517, 47.358),
            (0.564, 48.419),
            (0.427, 48.546),
            (0.278, 48.646),
            (0.09, 48.701),
            (0, 48.703),
        ],
        208,
    )
    band(s, "carbon-satin", 1.836, 40.204, 0.086, 192)
    band(s, "steel", 1.834, 47.015, 0.047, 192)
    for z in (
        3.964,
        6.141,
        8.72,
        11.71,
        14.333,
        16.99,
        19.623,
        22.301,
        24.938,
        27.67,
        30.305,
        33.027,
        35.695,
        38.338,
        41.82,
        46.494,
    ):
        band(s, "ivory", 1.833, z, 0.028, 192)
        ring(s, "enamel", 1.83, z + 0.022, 0.006, 160, 6)
    drum(s, "steel", 0.063, 48.662, 48.8, 32, bevel=0.019)
    for j in range(48):
        a = tau * j / 48
        for z in (4.277, 40.104, 40.306, 46.843):
            bolt(s, "titanium", a, 1.83, z, 0.013, 0.014)
        if j % 12 == 4:
            hatch(s, a, 5.423, 0.397, 0.497, 1.831, "porcelain")
            hatch(s, a, 45.517, 0.259, 0.372, 1.831, "ceramic-white")
    for a in (pi / 2, pi * 1.5):
        plate(s, "ivory", a, 1.818, 22.069, 0.207, 35.714, 0.156, 0.051)
        for j in range(22):
            plate(s, "ceramic-white", a, 1.882, 4.42 + j * 1.675, 0.237, 0.038, 0.062, 0.013)
        for z in (9.219, 18.521, 38.513):
            plate(s, "ivory", a, 1.941, z, 0.437, 0.844, 0.436, 0.082)
            bolt(s, "steel", a, 2.129, z + 0.103, 0.122, 0.046, n=36)
            bolt(s, "shadow", a, 2.173, z + 0.103, 0.079, 0.017, n=36)
        hatch(s, a - 0.42, 18.431, 0.648, 0.483, 1.83, "enamel")
    finish(s, "dev-tank-and-pointed-cap", first)
    s = skin()
    spacex(s, 0, 1.841, 13.207, 1.149, True)
    finish(s, "test-flight-paint", first)
    for i in range(4):
        a = i * pi / 2 + pi / 4
        dev_leg(first, i + 1, a)
        dev_fin(first, i + 1, a)
