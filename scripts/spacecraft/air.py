"""2011–12 Stratolaunch concept art. Historical reconstruction in the common Z-up frame."""

finishes.update(
    {
        "wine": ("902632", 0.12, 0.352),
        "wing-edge": ("d1d6db", 0.38, 0.332),
        "gloss-white": ("fcfbfa", 0.09, 0.241),
        "leading": ("bfc6cd", 0.43, 0.301),
    }
)


def strata_ink(parent, az, radius, station, scale):
    """Develop the two-line period lettering and the swoops onto each separate panel."""
    s = skin()
    d = 1 if az > 0 else -1

    def fill(points, ink="wine", layer=0):
        decal(
            s,
            ink,
            az,
            radius + 0.006 + layer * 0.0017,
            station,
            [(d * y * scale, -d * x * scale) for x, y in points],
        )

    def sweep(p, q, r, w, ink, layer=0):
        def bezier(t, shift):
            return tuple(
                p[i] * (1 - t) ** 2 + 2 * q[i] * t * (1 - t) + r[i] * t * t + (shift * w if i == 1 else 0)
                for i in range(2)
            )

        path = circle(0, 1, 24)
        fill([bezier(t, 0.5) for t in path] + [bezier(t, -0.5) for t in path[::-1]], ink, layer)

    sweep((-2.201, -0.537), (-1.04, 0.226), (0.684, -0.489), 0.034, "navy")
    sweep((-2.17, -0.588), (-0.128, 0.017), (-0.918, 0.066), 0.046, "wine", 1)
    fill(
        [
            (-0.887, 0.091),
            (-1.582, 0.111),
            (-0.828, 0.337),
            (-0.872, 0.358),
            (-1.677, 0.129),
            (-1.669, 0.075),
            (-0.901, 0.045),
        ]
    )
    fill(
        [
            (-0.918, 0.304),
            (-0.826, 0.341),
            (-0.858, 0.447),
            (-0.833, 0.42),
            (-0.854, 0.561),
            (-0.85, 0.618),
            (-0.799, 0.648),
            (-0.756, 0.482),
            (-0.693, 0.36),
            (-0.583, 0.282),
            (-0.699, 0.311),
            (-0.777, 0.323),
            (-0.832, 0.282),
        ]
    )
    letters = {
        "T": [[(0, 1), (1, 1)], [(0.5, 1), (0.5, 0)]],
        "R": [
            [(0, 0), (0, 1), (0.77, 1), (1, 0.86), (1, 0.66), (0.83, 0.54), (0, 0.54)],
            [(0.63, 0.54), (0.994, 0.34), (0.994, 0)],
        ],
        "A": [[(0, 0), (0.371, 1), (0.664, 1), (1, 0), (0.128, 0)]],
        "O": [
            [
                (0.726, 1),
                (0.269, 1),
                (0.029, 0.765),
                (0.029, 0.237),
                (0.269, 0),
                (0.726, 0),
                (0.963, 0.237),
                (0.963, 0.765),
                (0.726, 1),
            ]
        ],
        "L": [[(0, 1), (0, 0.235), (0.197, 0), (1, 0)]],
        "U": [[(0, 1), (0, 0.27), (0.224, 0), (0.778, 0), (1, 0.27), (1, 1)]],
        "N": [[(0, 0), (0, 1), (0.239, 1), (0.769, 0), (1, 0), (1, 1)]],
        "C": [[(1, 1), (0.233, 1), (0, 0.729), (0, 0.267), (0.244, 0), (1, 0)]],
        "H": [[(0, 0), (0, 1)], [(0, 0.485), (1, 0.485)], [(1, 0), (1, 1)]],
        "S": [
            [
                (1, 1),
                (0.133, 1),
                (0, 0.83),
                (0, 0.585),
                (0.875, 0.493),
                (1, 0.349),
                (1, 0.147),
                (0.867, 0),
                (0, 0),
            ]
        ],
        "Y": [[(0, 1), (0.48, 0.46), (0.48, 0)], [(1, 1), (0.48, 0.46)]],
        "E": [[(1, 1), (0, 1), (0, 0), (1, 0)], [(0, 0.488), (0.914, 0.488)]],
        "M": [[(0, 0), (0, 1), (0.497, 0.202), (1, 1), (1, 0)]],
    }
    for value, x0, y0, pitch in [("TRATOLAUNCH", -0.694, -0.048, 0.262), ("SYSTEMS", 0.644, -0.381, 0.212)]:
        for i, ch in enumerate(value):
            for line in letters[ch]:
                for (x, y), (u, v) in zip(line, line[1:]):
                    t = 1 / sqrt((x - u) ** 2 + (y - v) ** 2)
                    dx, dy = (u - x) * t, (v - y) * t
                    shape = []
                    for px, py, lateral, along in (
                        (x, y, -1, -1),
                        (u, v, -1, 1),
                        (u, v, 1, 1),
                        (x, y, 1, -1),
                    ):
                        sx = px + 0.078 * dx * along - 0.123 * dy * lateral
                        sy = py + 0.078 * dy * along + 0.123 * dx * lateral
                        shape.append((x0 + (i + 0.665 * sx) * pitch, y0 + sy * 0.72 * pitch))
                    fill(shape)
    fill([(-0.708, 0.092), (2.15, 0.092), (2.15, 0.108), (-0.708, 0.108)], "gloss-white", 1)
    finish(s, "stratolaunch-lettering", parent)


def air_wing(first, d):
    """Swept surfaces, rounded tips and stitched root saddle as drawn in the release artwork."""
    wing = node("port-wing" if d < 0 else "starboard-wing", first, side=d)
    s = skin()
    stations = [
        (0.61, 1.284, 4.398, 15.806, 0.433),
        (1.027, 1.313, 4.398, 15.762, 0.415),
        (1.34, 1.314, 4.411, 15.663, 0.39),
        (1.70, 1.324, 4.493, 15.317, 0.36),
        (2.09, 1.315, 4.614, 14.704, 0.311),
        (3.136, 1.265, 4.942, 12.894, 0.259),
        (4.182, 1.197, 5.269, 11.084, 0.204),
        (5.228, 1.141, 5.597, 9.273, 0.155),
        (6.211, 1.088, 5.905, 7.582, 0.101),
        (6.358, 1.082, 5.948, 7.324, 0.092),
        (6.406, 1.081, 6.015, 7.209, 0.076),
        (6.438, 1.081, 6.111, 7.12, 0.027),
    ]

    def vertex(section, a, dy=0):
        x, y, z0, z1, h = section
        w = 0.5 - 0.5 * cos(a)
        return (d * x, y + h * sin(a) * (0.71 + 0.46 * w) + dy, z0 + (z1 - z0) * w)

    rows = [[vertex(sec, a) for a in circle(0, tau, 84)[:-1]] for sec in stations]
    loft(s, "gloss-white", rows[::d], caps=True)
    # Narrow reflective boot, flush panel joints and spanwise joint strips
    for a, mat in ((0.803, "seam"), (2.741, "leading"), (tau - 0.803, "seam"), (tau - 2.741, "leading")):
        tube(s, mat, [vertex(sec, a) for sec in stations[2:]], 0.009, 8)
    tube(s, "wing-edge", [vertex(sec, pi) for sec in stations[2:]], 0.021, 12)
    for sec in [stations[i] for i in (3, 5, 7, 9)]:
        tube(s, "wing-edge", [vertex(sec, a) for a in circle(0, tau, 80)], 0.009, 8, False)
    for sec in stations[4:9]:
        x, y, z = vertex(sec, 5.56)
        box(s, "wing-edge", (x, y - 0.025, z), (0.122, 0.11, 0.641), 0, 0.048, -0.082)
        box(s, "seam", (x, y - 0.045, z + 0.058), (0.128, 0.097, 0.036), 0, 0.014, -0.082)
    finish(s, "swept-panel", wing)


def air_saddle(first, s):
    # The removable cradle belongs to the aircraft. Only its contact pads
    # and covered attachment points stay on the rocket here.
    sections = [
        (3.92, 0.11, 1.756),
        (4.26, 1.202, 1.85),
        (4.596, 1.456, 1.997),
        (5.34, 1.748, 2.084),
        (9.831, 1.772, 2.121),
        (14.064, 1.612, 2.1),
        (15.366, 1.316, 2.011),
        (16.059, 1.142, 1.907),
        (16.671, 0.676, 1.864),
        (16.981, 0.22, 1.8),
    ]
    loft(
        s,
        "ceramic-white",
        [
            [(w * cos(a), 1.277 + (y - 1.277) * sin(a), z) for a in circle(0, tau, 72)[:-1]]
            for z, w, y in sections
        ],
        caps=True,
    )
    for z in (6.202, 13.607):
        plate(s, "ivory", pi, 2.042, z, 1.327, 0.939, 0.207, 0.089)
        plate(s, "seal", pi, 2.154, z, 1.026, 0.604, 0.026, 0.013)
        plate(s, "titanium", pi, 2.18, z, 0.973, 0.569, 0.061, 0.041)
        for d in (-1, 1):
            x = d * 0.336
            plate(s, "engine-alloy", pi, 2.229, z, 0.193, 0.441, 0.086, 0.033, x)
            rod(s, "rim", (x, 2.262, z - 0.135), (x, 2.262, z + 0.135), 0.064, 28)
            for dz in (-0.315, 0.315):
                bolt(s, "steel", pi, 2.149, z + dz, 0.025, 0.018, d * 0.582)
        bolt(s, "shadow", pi, 2.207, z, 0.167, 0.007, n=48)
        bolt(s, "brass", pi, 2.212, z, 0.115, 0.013, n=24)
    finish(s, "carrier-casing-and-contact-pads", first)
    for d in (-1, 1):
        air_wing(first, d)


def air_motor_plate(first, five, casing):
    s = casing
    drum(s, "carbon", 1.78, 1.881, 2.255, 144, bevel=0.083)
    ring(s, "steel", 1.721, 1.857, 0.034, 144)
    turn(s, "ivory", [(1.721, 2.055), (1.743, 1.234), (1.764, 1.166), (1.81, 1.173), (1.823, 1.236)], 176)
    turn(s, "gloss-white", [(1.8, 1.178), (1.83, 1.249), (1.83, 2.406), (1.82, 2.477)], 176)
    for j in range(36):
        a = tau * j / 36
        plate(s, "ivory", a, 1.746, 1.564, 0.073, 0.591, 0.074, 0.018)
        for z in (1.267, 2.373):
            bolt(s, "steel", a, 1.83, z, 0.019, 0.018)
        if j % 9 == 0:
            plate(s, "seam", a, 1.818, 1.956, 0.42, 0.273, 0.084, 0.028)
            plate(s, "ivory", a, 1.872, 1.956, 0.347, 0.223, 0.049, 0.018)
            bolt(s, "steel", a, 1.892, 1.956, 0.066, 0.011, n=24)
    # The follow-up January interview specifies four. The publicity video
    # showed five. Bell spacing and visible supports are illustrative.
    layout = ([(origin, 0)] if five else []) + [
        (radial(a, 1.06 if five else 0.932, 0), a + pi) for a in [pi / 4 + i * pi / 2 for i in range(4)]
    ]
    master = node("merlin-1d", first)
    merlin(master)
    s = skin()
    drum(s, "engine-alloy", 0.419, 1.775, 1.916, 56, bevel=0.05)
    ring(s, "rim", 0.418, 1.779, 0.019, 64, 6)
    drum(s, "titanium", 0.204, 1.642, 1.805, 56, bevel=0.028)
    ring(s, "heat", 0.203, 1.679, 0.019, 64, 8)
    ring(s, "seal", 0.31, 1.774, 0.008, 64)
    for j in range(4):
        a = tau * j / 4 + pi / 4
        rod(
            s,
            "titanium",
            (0.412 * cos(a), 0.412 * sin(a), 1.843),
            (0.154 * cos(a), 0.154 * sin(a), 1.491),
            0.032,
            14,
        )
    for j in range(16):
        a = tau * j / 16
        at = (0.356 * cos(a), 0.356 * sin(a), 0)
        drum(s, "steel", 0.022, 1.759, 1.789, 12, at)
        drum(s, "brass", 0.015, 1.748, 1.764, 6, at)
    finish(s, "fixed-gimbal-socket", master)
    motors(first, "merlin-1d", layout, master)
    s = casing
    if not five:
        drum(s, "bell-alloy", 0.275, 1.784, 1.913, 56, bevel=0.036)
        drum(s, "carbon-satin", 0.22, 1.776, 1.815, 56, bevel=0.019)
        for i in range(8):
            a = tau * i / 8
            drum(s, "steel", 0.018, 1.768, 1.78, 6, radial(a, 0.169, 0))
    for j in range(4):
        a = tau * j / 4
        for d in (-1, 1):
            rod(
                s,
                "bell-alloy",
                radial(a, 0.362 if five else 0.121, 1.851, d * 0.121),
                radial(a, 1.659, 1.837, d * 0.202),
                0.041,
            )


def air_spine(s, lo, hi):
    for a in (pi / 2, -pi / 2):
        # Black, separated longitudinal covers in the carrier artwork.
        rows = []
        for z, v in [
            (lo, 0.12),
            (lo + 0.039, 0.55),
            (lo + 0.184, 1),
            (hi - 0.214, 1),
            (hi - 0.061, 0.559),
            (hi, 0.17),
        ]:
            rows.append(
                [
                    radial(a, 1.814 + 0.129 * v * sin(t), z, 0.138 * v * cos(t))
                    for t in circle(0, tau, 28)[:-1]
                ]
            )
        loft(s, "carbon-satin", rows[::-1], caps=True)
        for i in range(1, round((hi - lo) / 1.57)):
            z = lo + i * 1.57
            tube(
                s,
                "seal",
                [radial(a, 1.814 + 0.129 * sin(t), z, 0.138 * cos(t)) for t in circle(0.11, pi - 0.11, 16)],
                0.007,
                6,
            )
            for d in (-1, 1):
                bolt(s, "steel", a, 1.826, z, 0.013, 0.016, d * 0.145)


def air_frame(root, five=False):
    first = node("first-stage", root)
    # Batch the fixed skin and attachment hardware by material, keeping
    # the four sockets as linked engine children and each wing editable.
    s = skin()
    air_motor_plate(first, five, s)
    turn(
        s,
        "ceramic-white",
        [
            (1.816, 2.381),
            (1.83, 2.476),
            (1.83, 14.461),
            (1.788, 14.518),
            (1.455, 14.721),
            (0.799, 14.899),
            (0.378, 14.956),
            (0, 14.969),
        ],
        192,
    )
    for z in (2.517, 4.7, 6.756, 8.888, 11.126, 13.656, 14.412):
        band(s, "ivory", 1.833, z, 0.024, 192)
        ring(s, "enamel", 1.831, z + 0.021, 0.007, 160, 6)
    for a in (0.64, -0.64):
        for z in (3.021, 7.445, 12.383):
            hatch(s, a, z, 0.433, 0.367, 1.831, "ceramic-white")
    air_spine(s, 2.634, 19.505)
    air_saddle(first, s)
    vintage_interstage(first, 1.83, 14.446, 19.711, True)
    upper = node("second-stage", root)
    s = skin()
    turn(s, "steel", [(0, 19.783), (0.66, 19.802), (1.183, 19.936), (1.649, 20.151), (1.78, 20.294)], 144)
    for i in range(16):
        a = i * tau / 16
        rod(s, "titanium", radial(a, 0.537, 19.823), radial(a, 1.766, 20.213), 0.028, 12)
        plate(s, "steel", a, 1.628, 20.201, 0.142, 0.09, 0.371, 0.012)
    turn(
        s,
        "ceramic-white",
        [
            (1.765, 20.411),
            (1.765, 19.745),
            (1.779, 19.723),
            (1.804, 19.723),
            (1.83, 19.746),
            (1.83, 24.634),
            (1.805, 24.694),
            (1.389, 24.995),
            (0.569, 25.142),
            (0, 25.166),
        ],
        176,
    )
    air_spine(s, 19.908, 24.706)
    band(s, "ivory", 1.834, 21.731, 0.022, 176)
    for a in (0.492, pi - 0.492):
        hatch(s, a, 23.971, 0.512, 0.439, 1.83, "enamel")
    for j in range(36):
        a = tau * j / 36
        bolt(s, "steel", a, 1.833, 19.806, 0.017, 0.008)
    finish(s, "air-upper-stage", upper)
    merlin(node("air-vacuum", upper, (0, 0, 16.112)), vacuum=True)
    return upper


def air_cargo(root):
    upper = air_frame(root)
    s = skin()
    turn(
        s,
        "carbon",
        [
            (1.692, 24.567),
            (1.832, 24.567),
            (1.852, 24.596),
            (1.852, 24.771),
            (1.746, 24.781),
            (1.708, 24.706),
        ],
        176,
    )
    ring(s, "carbon-satin", 1.849, 24.69, 0.013, 160)
    turn(s, "ivory", [(1.507, 24.918), (0.822, 25.735), (0.697, 25.735), (1.345, 24.946)], 96)
    ring(s, "steel", 0.769, 25.732, 0.053, 80, 8)
    finish(s, "dark-payload-band", upper)
    profile = [
        (1.836, 24.781),
        (1.878, 24.869),
        (2.162, 25.832),
        (2.217, 26.069),
        (2.22, 26.178),
        (2.22, 31.861),
    ]
    for t in circle(0, pi / 2, 62)[1:]:
        profile.append((2.22 * cos(t) * (1 - 0.354 * sin(t) ** 2), 31.861 + 4.739 * sin(t)))
    payload_shell(root, profile, 0.052, 0, "gloss-white", 16)
    for name, a in (("fairing-left", pi / 2), ("fairing-right", -pi / 2)):
        parent = next(n for n in root.children if n["part"] == name)
        strata_ink(parent, a, 2.22, 29.057, 1.148)
        s = skin()
        for z in (26.317, 31.776):
            band(s, "ivory", 2.222, z, 0.013, 112, (a - pi / 2 + 0.003, a + pi / 2 - 0.003))
        for d in (-1, 1):
            hatch(s, a + d * 1.123, 26.759, 0.221, 0.317, 2.221, "gloss-white")
        finish(s, "air-shell-trim", parent)


# Five-engine animation mock-up with the early Dragon option, December 2011.


def winged_dragon(root):
    upper = air_frame(root, five=True)
    # Continue the smooth upper cylinder to the base of the mock-up.
    s = skin()
    turn(
        s,
        "ceramic-white",
        [
            (1.676, 24.55),
            (1.804, 24.551),
            (1.83, 24.639),
            (1.83, 28.774),
            (1.814, 28.803),
            (1.576, 28.803),
            (1.071, 28.609),
            (0.613, 28.554),
            (0, 28.554),
        ],
        176,
    )
    for z in (24.63, 27.995, 28.754):
        band(s, "ivory", 1.833, z, 0.029, 176)
    ring(s, "steel", 1.611, 28.779, 0.028, 112)
    for i in range(32):
        a = tau * i / 32
        plate(s, "titanium", a, 1.503, 28.753, 0.083, 0.109, 0.186, 0.021)
        if i % 4 == 1:
            hatch(s, a, 28.116, 0.348, 0.294, 1.832, "ceramic-white")
    finish(s, "dragon-adapter", upper)
    vehicle = node("dragon", root, (0, 0, 28.805))
    trunk = node("unpressurized-trunk", vehicle)
    s = skin()
    turn(
        s,
        "gloss-white",
        [(1.711, 0.01), (1.807, 0.01), (1.831, 0.029), (1.831, 3.356), (1.81, 3.438), (1.726, 3.483)],
        184,
    )
    turn(s, "insulation", [(1.726, 3.483), (1.751, 3.407), (1.751, 0.056), (1.716, 0.01)], 152)
    for z in (0.057, 1.471, 2.95, 3.369):
        ring(s, "brushed-aluminium", 1.75, z, 0.022, 144)
    for i in range(32):
        a = tau * i / 32
        plate(s, "titanium", a, 1.744, 1.721, 0.04, 3.309, 0.037, 0.011)
        for z in (0.09, 3.337):
            bolt(s, "ivory", a, 1.827, z, 0.016, 0.015)
        if i % 4 == 0:
            plate(s, "gasket", a, 1.713, 3.417, 0.144, 0.077, 0.142, 0.018)
            rod(s, "brushed-aluminium", radial(a, 1.712, 0.074), radial(a + 0.196, 1.723, 0.628), 0.018, 12)
    for a in (pi, 0):
        hatch(s, a, 0.694, 0.529, 0.393, 1.83, "gloss-white")
        hatch(s, a, 2.919, 0.622, 0.498, 1.83, "gloss-white")
        for d in (-1, 1):
            plate(s, "ivory", a + d * 0.331, 1.829, 1.872, 0.038, 2.803, 0.028, 0.009)
    finish(s, "smooth-demonstrator-trunk", trunk)
    for a in (pi / 2, -pi / 2):
        strata_ink(trunk, a, 1.831, 1.747, 0.663)
    capsule = cots_capsule(vehicle, 3.395, show_jets=False)
    cots_nose(vehicle, 6.405, logo=False)
    # Dark ovals stand out in the publicity stills. Scale the visual
    # recesses to the larger, more widely spaced marks of the mock-up.
    s = skin()
    for i in range(4):
        a = pi / 4 + i * pi / 2
        ovals = [
            (-0.263, 0.578, 0.082, 0.117),
            (-0.125, 0.643, 0.077, 0.157),
            (0.125, 0.613, 0.079, 0.149),
            (0.264, 0.583, 0.082, 0.116),
            (0, 0.94, 0.105, 0.198),
        ]
        for da, z, w, h in ovals[: 4 + i % 2]:
            az = a + da
            pts = [(w * cos(t), h * sin(t)) for t in circle(0, tau, 40)[:-1]]
            wall = [
                [radial(az + u * f / 1.5, r, z + v * f) for u, v in pts]
                for f, r in [(1.09, 1.497), (1.025, 1.512), (0.932, 1.517), (0.83, 1.51)]
            ]
            loft(s, "titanium", wall)
            decal(s, "draco", az, 1.509, z, pts, True)
            decal(s, "ceramic-black", az, 1.515, z, [(u * 0.774, v * 0.774) for u, v in pts], True)
    conform(s, [(1.83, 0.44), (1.815, 0.547), (1.765, 0.758), (1.598, 1.316)])
    finish(s, "concept-port-surrounds", capsule)
