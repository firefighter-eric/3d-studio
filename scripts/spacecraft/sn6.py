"""September low hop. SN6 side equipment, ballast and blue witness marks."""

finishes.update({"blue-tape": ("3655a1", 0.06, 0.54), "pale-block": ("dbdbd3", 0.078, 0.74)})


def sn6_skirt(parent):
    s = skin()
    for a in (1.14, -1.695):
        # Short upper and longer lower bottles, and the exposed square channel.
        for z, h, w in ((2.524, 3.24, 0.306), (5.26, 1.483, 0.249)):
            pods(s, a, z, h, w)
            for d in (-1, 1):
                plate(s, "rim", a, 4.619, z, 0.057, h + 0.166, 0.251, 0.014, d * (w + 0.072))
                plate(s, "steel", a, 4.623, z + d * h * 0.481, 0.865, 0.072, 0.251, 0.015)
                for zz in (z + h * 0.4, z - h * 0.4):
                    bolt(s, "bell-alloy", a, 4.726, zz, 0.031, 0.049, d * (w + 0.072))
            turn(s, "ivory", [(w + 0.013, z - 0.0645), (w + 0.013, z + 0.0645)], 48, radial(a, 4.508 + w, 0))
        pipe(
            s,
            "steel",
            [
                radial(a, 4.437, 0.225, 0.528),
                radial(a, 4.56, 0.981, 0.528),
                radial(a, 4.562, 5.622, 0.528),
                radial(a, 4.517, 6.317, 0.491),
                radial(a, 4.452, 6.72, 0.148),
            ],
            0.045,
            12,
        )
    for a in (2.506, -1.914):
        joint_cover(s, a, 0.53, 26.357, 0.238, 0.074)
        for d in (-1, 1):
            pipe(
                s,
                "bell-alloy" if d < 0 else "steel",
                [
                    radial(a, r, z, d * 0.20)
                    for r, z in ((4.32, 0.076), (4.521, 0.595), (4.533, 26.381), (4.126, 26.687))
                ],
                0.038,
                14,
            )
        for z in circle(0.85, 26.264, 22):
            plate(s, "brushed-steel", a, 4.527, z, 0.543, 0.079, 0.156, 0.017)
    for z in (1.847, 6.038, 10.763, 25.169):
        for k in range(56):
            bolt(s, "titanium", tau * k / 56, 4.486, z, 0.021, 0.048, n=10)
    finish(s, "sn6-external-racks", parent)


def six_crown(parent):
    hop_dome(parent, "sn6-dome")
    s = skin()
    # Reinforced square plinth and a slab with a visible split line.
    for d in (-1, 1):
        for e in (-1, 1):
            brace(
                s,
                "brushed-steel",
                (d * 0.777, e * 0.764, 28.188),
                (d * 1.184, e * 1.02, 28.623),
                0.116,
                0.131,
                pi / 4,
            )
    finish(s, "sn6-plinth", parent)
    s = skin()
    box(s, "weld", (0, 0, 28.619), (2.405, 2.063, 0.108), 0, 0.012)
    box(s, "pale-block", (0, 0, 29.32), (2.573, 2.246, 1.36), 0, 0.017)
    for a in (0, pi):
        plate(s, "titanium", a, 1.124, 29.319, 0.013, 1.342, 0.002, 0, -0.73)
        for z in (28.792, 29.792):
            for d in (-1, 1):
                bolt(s, "titanium", a, 1.113, z, 0.014, 0.022, d * 1.121, n=8)
    finish(s, "mass-simulator", parent)
    s = skin()
    for a in (0.54, 2.23, 4.012, 5.319):
        plate(s, "steel", a, 4.276, 27.238, 0.762, 0.134, 0.348, 0.027)
        for d in (-1, 1):
            plate(s, "titanium", a, 4.232, 27.383, 0.049, 0.306, 0.346, 0.013, d * 0.317)
        plate(s, "bell-alloy", a, 4.239, 27.556, 0.661, 0.051, 0.362, 0.017)
        bolt(s, "seal", a, 4.213, 27.459, 0.091, 0.29, n=36)
        bolt(s, "navy", a, 4.495, 27.459, 0.062, 0.016, n=24)
    finish(s, "sn6-shoulder-equipment", parent)


def sn_six(parent):
    body = node("sn6-barrel", parent, (0, 0, 0.68))
    s = skin()
    shell_sections(s, 0, 26.499, 15, 1, 4.5, 0.0031, True)
    for z in (6.214, 8.936, 9.617, 18.627, 23.718):
        band(s, "weld", 4.51, z, 0.055, 176)
        for a in circle(0.04, tau - 0.04, 108):
            bolt(s, "weld-gold", a, 4.494, z + 0.112, 0.016, 0.028, n=8)
    for a, z in ((0.19, 8.411), (-0.932, 19.734), (2.734, 11.757), (2.715, 21.595)):
        for key, rad, w, h in (
            ("titanium", 4.481, 1.041, 1.171),
            ("mill-steel", 4.509, 0.925, 1.058),
            ("weld", 4.539, 0.79, 0.871),
            ("brushed-steel", 4.562, 0.76, 0.84),
        ):
            plate(s, key, a, rad, z, w, h, 0.064, 0.024)
        for d in (-1, 1):
            for j in range(7):
                bolt(s, "bell-alloy", a, 4.523, z - 0.481 + j * 0.161, 0.018, 0.032, d * 0.441, n=8)
    finish(s, "sn6-cylinder", body)
    s = skin()
    for a in (0.171, 3.829):
        for d in (-1, 1):
            band(s, "blue-tape", 4.514, 22.823, 0.086, 16, (a + 0.144 * d - 0.047, a + 0.144 * d + 0.047))
            band(s, "blue-tape", 4.515, 23.049, 0.537, 4, (a + 0.181 * d - 0.01, a + 0.181 * d + 0.01))
    finish(s, "blue-corner-marks", body)
    sn6_skirt(body)
    six_crown(parent)
    test_bay(body, [(pi / 2, 0.946)], "sn6-raptor")
    short_legs(parent)
