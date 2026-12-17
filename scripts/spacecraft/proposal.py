"""Early launch family, September 2005 artwork. Reconstructed display colours and envelopes."""

finishes.update(
    {
        "cobalt": ("3655c6", 0.33, 0.319),
        "blue-collar": ("273f97", 0.38, 0.361),
        "blue-rim": ("5976d9", 0.35, 0.33),
        "blue-panel": ("3d5ac3", 0.32, 0.357),
        "aluminium": ("d6d9df", 0.65, 0.275),
        "spun-copper": ("bd7b4d", 0.63, 0.355),
    }
)


def merlin_b(first, narrow_mount=False):
    engine = node("merlin-1b-prototype", first)
    pivot = bell(engine, 0.442, 1.009, lining="oxide-brown")
    s = skin()
    # Warm-coloured bell ends as depicted on the launch-family illustration.
    turn(
        s,
        "spun-copper",
        [(0.444 * (1 - 0.33 * t - 0.87 * t * t + 0.46 * t**4), 1.009 * (t - 1)) for t in circle(0, 0.61, 22)],
        80,
    )
    ring(s, "tarnished-silver", 0.44, -0.983, 0.014, 72)
    turn(
        s,
        "engine-alloy",
        [
            (0.143, -0.159),
            (0.156, -0.093),
            (0.178, 0.085),
            (0.202, 0.132),
            (0.198, 0.395),
            (0.149, 0.446),
            (0.146, 0.641),
            (0.193, 0.719),
            (0.124, 0.82),
            (0.131, 1.05),
        ],
        56,
    )
    for j, z in enumerate((0.115, 0.147, 0.311, 0.362, 0.411, 0.613, 0.667, 0.735, 0.784)):
        ring(s, "titanium" if j % 2 else "rim", 0.207 if z < 0.5 else 0.165, z, 0.022, 40)
    for a in (1.82, 4.93):
        at = radial(a, 0.29, 0.55)
        turn(
            s,
            "titanium",
            [
                (0.011, -0.296),
                (0.092, -0.212),
                (0.109, -0.105),
                (0.156, -0.063),
                (0.149, 0.109),
                (0.109, 0.151),
                (0.097, 0.247),
                (0.065, 0.276),
            ],
            32,
            at,
        )
        for z, r in ((-0.123, 0.11), (-0.022, 0.155), (0.127, 0.139), (0.227, 0.098)):
            ring(s, "rim", r, z, 0.01, 32, 6, at)
        pipe(
            s,
            "steel",
            [radial(a, 0.287, 0.792), radial(a, 0.29, 1.151), radial(a, 0.22, 1.29), radial(a, 0.175, 1.62)],
            0.072,
            14,
        )
        pipe(
            s,
            "bell-steel",
            [
                radial(a, 0.292, 0.398),
                radial(a, 0.331, 0.208),
                radial(a, 0.306, 0.112),
                radial(a, 0.149, -0.083),
            ],
            0.061,
            14,
        )
        for i in range(4):
            u = a - 0.242 - i * 0.06
            pipe(
                s,
                "copper" if i == 0 else "steel",
                [
                    radial(a, 0.338, 0.51),
                    radial(u, 0.406, 0.486),
                    radial(u, 0.367, 0.254),
                    radial(u, 0.143, -0.09),
                ],
                0.008,
                8,
            )
    pipe(
        s,
        "titanium",
        [
            (0.289, 0.064, 0.613),
            (0.297, 0.245, 0.495),
            (0.039, 0.324, 0.452),
            (0, 0.341, 0.24),
            (0, 0.346, -0.492),
        ],
        0.061,
        18,
    )
    turn(
        s,
        "bell-steel",
        [(0.055, -0.458), (0.055, -0.547), (0.069, -0.547), (0.069, -0.47)],
        28,
        (0, 0.346, 0),
    )
    for d in (-1, 1):
        rod(s, "engine-alloy", (d * 0.141, -0.135, 0.09), (d * 0.282, -0.267, 0.726), 0.031, 18)
        pin = (d * 0.166, -0.166, 1.039) if narrow_mount else (d * 0.328, -0.316, 1.039)
        rod(s, "steel", (d * 0.282, -0.267, 0.726), pin, 0.021, 14)
        if narrow_mount:
            rod(s, "titanium", (d * 0.137, -0.137, 1.039), (d * 0.195, -0.195, 1.039), 0.042, 16)
            rod(s, "brass", (d * 0.195, -0.195, 1.039), (d * 0.201, -0.201, 1.039), 0.023, 8)
    finish(s, "merlin-b-feed", pivot)
    truss = skin()
    for i in range(4):
        a = pi / 4 + i * tau / 4
        rod(truss, "engine-alloy", radial(a, 0.171, 1.786), radial(a, 0.556, 2.778), 0.044, 16)
        rod(truss, "steel", radial(a, 0.427, 2.429), radial(a + pi / 2, 0.556, 2.78), 0.021, 12)
        plate(truss, "titanium", a, 0.546, 2.781, 0.213, 0.171, 0.152, 0.036)
    ring(truss, "engine-alloy", 0.155, 1.776, 0.041)
    drum(truss, "carbon", 0.536, 2.638, 2.78, 72, bevel=0.036)
    if narrow_mount:
        # The corner cradles of the nine-engine square must fit inside
        # the same 12 ft skirt. Taper the upper rails into smaller sockets.
        truss["v"] = [
            (x * k, y * k, z)
            for x, y, z in truss["v"]
            for k in [1 - 0.497 * min(1, max(0, (z - 1.81) / 0.81))]
        ]
    finish(truss, "engine-cradle", engine)
    return engine


def archive_lower(parent):
    s = skin()
    drum(s, "carbon", 1.828, 2.792, 4.751, 160, bevel=0.061)
    turn(
        s, "carbon-satin", [(1.724, 3.08), (1.713, 2.741), (1.755, 2.689), (1.821, 2.708), (1.83, 2.844)], 144
    )
    for i in range(16):
        a = i * tau / 16
        plate(s, "carbon-satin", a, 1.82, 3.683, 0.114, 1.846, 0.059, 0.019)
        rod(s, "titanium", radial(a, 1.75, 2.769), radial(a, 0.589, 2.753), 0.059)
        for z in (2.797, 4.636):
            bolt(s, "titanium", a, 1.85, z, 0.026, 0.012)
    turn(
        s,
        "cobalt",
        [
            (1.789, 4.702),
            (1.831, 4.813),
            (1.831, 27.98),
            (1.606, 28.121),
            (0.916, 28.354),
            (0.482, 28.469),
            (0, 28.509),
        ],
        176,
    )
    for z in (4.884, 6.37, 9.216, 11.77, 14.274, 16.83, 19.262, 21.974, 24.648, 27.797):
        band(s, "blue-collar", 1.834, z, 0.023, 176)
        band(s, "blue-rim", 1.835, z + 0.02, 0.01, 176)
    for a in (pi / 2 + 0.17, pi * 1.5 + 0.17):
        plate(s, "blue-panel", a, 1.84, 16.317, 0.168, 22.951, 0.125, 0.049)
        for j in range(15):
            z = 5.041 + j * 1.581
            plate(s, "blue-collar", a, 1.887, z, 0.206, 0.044, 0.076, 0.011)
        for z in (5.651, 14.97, 27.321):
            hatch(s, a + 0.256, z, 0.382, 0.415, 1.831, "blue-panel")
    finish(s, "cobalt-tank-and-skirt", parent)


def proposal_upper(root, wide=False):
    upper = node("second-stage", root)
    s = skin()
    turn(s, "aluminium", [(0.26, 33.631), (0.968, 33.692), (1.514, 33.999), (1.734, 34.137)], 128)
    turn(
        s,
        "cobalt",
        [
            (1.765, 34.233),
            (1.765, 33.605),
            (1.784, 33.581),
            (1.819, 33.581),
            (1.831, 33.602),
            (1.831, 33.634),
            (1.831, 36.032),
            (1.799, 36.091),
            (1.668, 36.142),
            (0.843, 36.434),
            (0, 36.514),
        ],
        176,
    )
    for z in (33.633, 34.17, 35.78, 35.989):
        band(s, "blue-collar", 1.834, z, 0.03, 176)
    for i in range(16):
        a = i * tau / 16
        rod(s, "titanium", radial(a, 0.461, 33.68), radial(a, 1.761, 34.166), 0.032)
        if i % 4 == 0:
            hatch(s, a - 0.251, 35.431, 0.339, 0.406, 1.831, "blue-panel")
        bolt(s, "steel", a, 1.832, 33.697, 0.019, 0.013)
    turn(s, "carbon-satin", [(1.421, 36.23), (0.739, 36.899), (0.657, 36.899), (1.312, 36.227)], 112)
    ring(s, "brass", 0.705, 36.899, 0.037, 96)
    finish(s, "blue-upper-stage", upper)
    merlin(node("merlin-1b-vacuum", upper, (0, 0, 30.063)), vacuum=True)
    if wide:
        wide_transition(upper)
        wide_silver_shell(root)
        return
    # Silver 3.6 m fairing, with the tangent shoulder at the 43 m station.
    profile = [(1.799, 36.086), (1.811, 36.131), (1.807, 36.191), (1.8, 36.232), (1.8, 42.804)]
    for a in circle(0, pi / 2, 54)[1:]:
        profile.append((1.8 * cos(a) * (1 - 0.268 * sin(a) ** 2), 42.804 + 4.196 * sin(a)))
    payload_shell(root, profile, 0.046, paint="aluminium")


def falcon_five(root):
    first = node("first-stage", root)
    archive_lower(first)
    early_interstage(first, 1.831, 27.966, 33.568)
    layout = [(origin, 0)] + [(radial(a, 1.292, 0), a + pi) for a in [pi / 4 + i * pi / 2 for i in range(4)]]
    motors(first, "merlin-1b", layout, merlin_b(first))
    proposal_upper(root)


def archive_nine(first):
    # The elevation shows three bells abreast. A 3x3 layout fills the other
    # four positions around the old five-engine pattern without widening it.
    layout = [((x * 1.051, y * 1.051, 0), 0 if y <= 0 else pi) for y in (-1, 0, 1) for x in (-1, 0, 1)]
    motors(first, "merlin-1b", layout, merlin_b(first, narrow_mount=True))
    s = skin()
    # Open rails visible between the skirt and the nine linked thrust frames.
    for a in (0, pi / 2, pi, 3 * pi / 2):
        for d in (-1, 1):
            p = radial(a, 1.041, 2.681, d * 1.051)
            q = radial(a, 1.051, 2.642, 0)
            rod(s, "titanium", p, q, 0.045, 12)
            rod(s, "steel", p, radial(a, 1.636, 2.821, d * 0.537), 0.042, 16)
            plate(s, "engine-alloy", a, 1.096, 2.688, 0.318, 0.109, 0.374, 0.021, d * 1.051)
            for dx in (-0.115, 0.115):
                x, y, z = radial(a, 1.201, 2.589, d * 1.051 + dx)
                drum(s, "brass", 0.022, 0, 0.094, 6, (x, y, z))
    finish(s, "nine-engine-rail", first)


def nine_narrow(root):
    first = node("first-stage", root)
    archive_lower(first)
    early_interstage(first, 1.831, 27.966, 33.568)
    archive_nine(first)
    proposal_upper(root)


def wide_transition(upper):
    s = skin()
    turn(
        s,
        "carbon",
        [
            (1.762, 36.062),
            (1.826, 36.062),
            (1.863, 36.142),
            (1.863, 36.746),
            (1.827, 36.816),
            (1.724, 36.816),
            (1.709, 36.116),
            (1.762, 36.062),
        ],
        176,
    )
    for z in (36.185, 36.327, 36.695):
        band(s, "carbon-satin", 1.867, z, 0.035, 160)
    for j in range(32):
        a = j * tau / 32
        plate(s, "carbon-satin", a, 1.723, 36.433, 0.086, 0.631, 0.052)
        bolt(s, "titanium", a, 1.863, 36.606, 0.014, 0.011)
        if j % 4 == 0:
            plate(s, "engine-alloy", a, 1.877, 36.391, 0.111, 0.386, 0.071, 0.023)
            for z in (36.29, 36.49):
                bolt(s, "steel", a, 1.914, z, 0.021, 0.016)
            rod(s, "titanium", radial(a, 1.691, 36.763), radial(a, 0.894, 36.374), 0.032, 16)
    finish(s, "black-payload-collar", upper)


def wide_silver_shell(root):
    profile = [
        (1.824, 36.806),
        (1.884, 36.89),
        (2.547, 38.066),
        (2.583, 38.153),
        (2.6, 38.259),
        (2.6, 47.383),
    ]
    for a in circle(0, pi / 2, 61)[1:]:
        profile.append((2.6 * cos(a) * (1 - 0.212 * sin(a) ** 2), 47.383 + 5.617 * sin(a)))
    payload_shell(root, profile, 0.056, paint="aluminium")
    for part in root.children:
        if not part["part"].startswith("fairing-"):
            continue
        s = skin()
        a = 0 if part["part"] == "fairing-left" else pi
        for z in (38.4, 46.182, 47.375):
            band(s, "rim", 2.604, z, 0.021, 96, (a + 0.003, a + pi - 0.003))
        for t in (a + 0.468, a + pi - 0.468):
            hatch(s, t, 38.949, 0.234, 0.243, 2.6, "aluminium")
        finish(s, "early-shell-trim", part)


def nine_wide(root):
    first = node("first-stage", root)
    archive_lower(first)
    early_interstage(first, 1.831, 27.966, 33.568)
    archive_nine(first)
    proposal_upper(root, wide=True)
    return first
