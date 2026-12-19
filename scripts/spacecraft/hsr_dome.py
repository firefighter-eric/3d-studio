"""Reinforced Super Heavy forward section used for qualification of the vented ring."""


def hsr_fin_loads(parent):
    group = node("hsr-bearings", parent)
    s = skin()
    z0 = 4.425

    # A diamond-shaped surrogate spans each original fin aperture. The
    # bearing and four angled members leave daylight through the cut shell.
    def perimeter(r, w):
        return [radial(w * cos(t) / 4.5, r, z0 + w * sin(t)) for t in circle(0, tau, 88)[:-1]]

    loft(
        s,
        "hsr-mount",
        [
            perimeter(4.502, 0.628),
            perimeter(4.541, 0.619),
            perimeter(4.549, 0.567),
            perimeter(4.54, 0.559),
            perimeter(4.36, 0.559),
            perimeter(4.35, 0.571),
            perimeter(4.35, 0.625),
            perimeter(4.477, 0.626),
        ],
    )
    for j in range(24):
        t = tau * j / 24
        bolt(s, "titanium", 0.594 * cos(t) / 4.5, 4.539, z0 + 0.594 * sin(t), 0.016, 0.029, n=6)
    for d in (-1, 1):
        for side in (-1, 1):
            brace(
                s,
                "hsr-web",
                (side * 0.149, -4.519, z0),
                (side * 0.052, -4.517, z0 + d * 0.52),
                0.077,
                0.132,
                b=0.009,
            )
        plate(s, "hsr-web", 0, 4.536, z0 + d * 0.555, 0.234, 0.116, 0.167, 0.015)
        plate(s, "hsr-rim", 0, 4.519, z0 + d * 0.667, 0.262, 0.097, 0.144, 0.013)
        axle(s, 0, 4.591, z0 + d * 0.57, 0.277, 0.041, "hsr-mount")
        for x in (-0.076, 0.076):
            bolt(s, "engine-alloy", 0, 4.574, z0 + d * 0.665, 0.021, 0.038, x)
        for j in range(3):
            plate(s, "hsr-mount", 0, 4.551, z0 + d * (0.23 + 0.096 * j), 0.055, 0.05, 0.082, 0.007)
    for mat, r, radius, w in (
        ("test-grey", 4.324, 0.175, 0.256),
        ("hsr-grind", 4.574, 0.143, 0.044),
        ("engine-alloy", 4.607, 0.112, 0.031),
        ("steel", 4.625, 0.071, 0.044),
        ("titanium", 4.657, 0.049, 0.014),
    ):
        bolt(s, mat, 0, r, z0, radius, w, n=56)
    for j in range(10):
        t = tau * j / 10
        bolt(s, "hsr-line", 0, 4.579, z0 + 0.149 * sin(t), 0.012, 0.02, 0.149 * cos(t), n=6)
    first = finish(s, "hsr-mock-fin-1", group, az=pi / 6)
    for i, a in enumerate((90, 210, 270)):
        linked(first, group, "hsr-mock-fin-" + str(i + 2)).rotation_euler.z = pi * a / 180


def hsr_lower_ribs(parent):
    ribs = node("hsr-lower-ribs", parent)
    templates = {}
    for i in range(84):
        a = tau * i / 84
        distance = min(abs(i - j) for j in (7, 21, 49, 63))
        key = min(distance, 2)
        tag = "hsr-stiffener-" + str(i + 1)
        if key in templates:
            linked(templates[key], ribs, tag).rotation_euler.z = a
            continue
        s = skin()
        for j in (0, 1):
            lo = 0.017 if j == 0 else 2.366
            hi = 2.348 if j == 0 else (3.69 if not key else 3.811 if key == 1 else 5.43)
            h = (lo + hi) / 2
            for r, w, d, mat in (
                (4.514, 0.079, 0.036, "hsr-mount"),
                (4.568, 0.024, 0.087, "hsr-web"),
                (4.61, 0.059, 0.021, "hsr-polish"),
            ):
                plate(s, mat, 0, r, h, w, hi - lo, d, 0.004)
            for k in range(int((hi - lo - 0.03) / 0.084)):
                z = lo + 0.046 + 0.084 * k
                bolt(s, "hsr-spot", 0, 4.499, z, 0.011, 0.016, 0.059)
                bolt(s, "test-tack", 0, 4.499, z, 0.009, 0.016, -0.059)
            for z in (lo + 0.065, hi - 0.065):
                plate(s, "titanium", 0, 4.574, z, 0.062, 0.111, 0.111, 0.006)
                bolt(s, "hsr-line", 0, 4.617, z, 0.016, 0.021)
        for k in range(4):
            for dx in (-0.032, 0.032):
                bolt(s, "test-weld", 0, 4.493, 0.107 + 0.09 * k, 0.023, 0.034, 0.167 + dx)
        templates[key] = finish(s, tag, ribs, az=a)


def hsr_closed_top(parent):
    s = skin()
    arc = [(3.713 * cos(t), 2.278 + 1.622 * sin(t)) for t in circle(0.021, pi / 2, 40)]
    for i, key in enumerate(("tt14-inner", "hsr-web", "test-rolled")):
        turn(s, key, arc[(0, 11, 26)[i] : (12, 27, 41)[i]], 176)
    turn(s, "test-weld", [(x, z - 0.043) for x, z in arc[::-1]], 168)
    for i in (11, 26):
        x, z = arc[i]
        ring(s, "hsr-mount", x, z, 0.017, 176)
        ring(s, "hsr-grind", x, z + 0.016, 0.008, 176)
    turn(
        s,
        "hsr-mount",
        [(4.479, 2.257), (4.476, 2.352), (3.661, 2.352), (3.631, 2.275), (3.721, 2.242), (4.479, 2.257)],
        192,
        smooth=False,
    )
    ring(s, "engine-alloy", 4.329, 2.356, 0.049, 208)
    ring(s, "test-tack", 3.783, 2.361, 0.025, 208)
    for j in range(18):
        a = j * tau / 18
        tube(s, "test-weld", [radial(a, x, h) for x, h in arc[:27]], 0.014, 8)
        tube(s, "hsr-spot", [radial(a, x, h - 0.047) for x, h in arc[:28]], 0.012, 8)
    for x, y, r in (
        (1.218, -0.425, 0.128),
        (-1.379, 0.312, 0.109),
        (0.311, 0.308, 0.052),
        (0.21, -0.377, 0.049),
        (-0.591, 0.377, 0.048),
    ):
        z = 2.278 + 1.622 * sqrt(1 - (x * x + y * y) / 3.713**2)
        drum(s, "hsr-web", r + 0.03, z - 0.046, z + 0.065, 40, (x, y, 0), 0.009)
        drum(s, "engine-alloy", r, z + 0.06, z + 0.077, 40, (x, y, 0), 0.004)
        ring(s, "hsr-polish", r - 0.012, z + 0.076, 0.007, 48, 8, (x, y, 0))
    finish(s, "hsr-bulkhead", parent)
    s = skin()
    for j in range(6):
        a = tau * j / 108
        brace(s, "hsr-mount", radial(a, 4.456, 2.731), radial(a, 3.881, 2.344), 0.034, 0.062, b=0.006)
        plate(s, "hsr-web", a, 4.437, 1.135, 0.021, 2.252, 0.094, 0.003)
        plate(s, "hsr-spot", a, 4.385, 1.135, 0.066, 2.252, 0.023, 0.004)
        drum(s, "test-tack", 0.022, 2.343, 2.375, 6, radial(a, 4.113, 0))
    part = finish(s, "hsr-inner-sector-1", parent)
    for j in range(1, 18):
        linked(part, parent, "hsr-inner-sector-" + str(j + 1)).rotation_euler.z = j * tau / 18
