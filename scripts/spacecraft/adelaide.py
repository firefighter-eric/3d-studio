"""48 m BFR passenger ship. Adelaide IAC September 2017, before the forward fins."""


def delta_section(a, z):
    x, y, h = cabin_point(a, z, 0, 48)
    if abs(a) <= pi / 2 or z >= 16.91:
        return x, y, h
    k = 2 * abs(a) / pi - 1
    if k < 0.448:
        # Blend the round section into a rounded leading edge at both tips.
        u = k / 0.448
        v = 1 - u
        xx = 4.5 * v**3 + 3 * 4.482 * u * v * v + 3 * 6.769 * u * u * v + 6.942 * u**3
        yy = 3 * 2.994 * u * v * v + 3 * 3.386 * u * u * v + 4.179 * u**3
    elif k < 0.502:
        u = (k - 0.448) / 0.054
        xx = 6.942 + 0.051 * sin(u * pi) - 0.252 * u * u
        yy = 4.179 + 0.319 * (2 * u - u * u)
    else:
        u = (k - 0.502) / 0.498
        xx = 6.69 * (1 - u)
        yy = 4.498 + 0.019 * sin(u * pi / 2)
    t = max(0, 1 - z / 16.91)
    q = t**1.578 * min(1, z / 0.162)
    return x * (1 - q) + (-1 if a < 0 else 1) * xx * q, y * (1 - q) + yy * q, h


def delta_hull(ship):
    s = skin()
    # A continuous loft includes both delta tips and the lower return skin.
    angles = [i * pi / 144 for i in range(-144, 144)]
    heights = (
        [0, 0.039, 0.092, 0.146]
        + circle(0.162, 16.91, 63)[:-1]
        + circle(16.91, 29.73, 12)[:-1]
        + [48 - 18.27 * t * t for t in circle(1, 0, 99)]
    )
    # Carry a ring along the rising trim boundary on both flanks.
    # The offset fades back to zero before reaching the airlock fittings.
    z_trim = heights[9]  # 1.49 m, before the flare returns to the cylinder

    def point(a, z):
        u = min(1, max(0, (abs(a) / pi - 0.286) / 0.422))
        rise = 0.789 * u * u * (3 - 2 * u)
        weight = max(0, min((z - 0.162) / (z_trim - 0.162), (4.81 - z) / (4.81 - z_trim)))
        return delta_section(a, z + weight * rise)

    prev = []
    for z in heights:
        start = len(s["v"])
        if z == 48:
            s["v"].append(delta_section(0, z))
            row = [start] * 288
        else:
            row = list(range(start, start + 288))
            s["v"].extend(point(a, z) for a in angles)
        if prev:
            for i, a in enumerate(angles):
                edge = abs(a + pi / 288)
                key = "bfr-belly" if edge > 0.75 * pi else "bfr-white"
                if edge < 0.75 * pi and z <= z_trim:
                    key = "bfr-edge"
                j = (i + 1) % 288
                face(
                    s, key, [prev[i], prev[j], start] if z == 48 else [prev[i], prev[j], row[j], row[i]], True
                )
        prev = row
    # Two trailing control surfaces share the underside tangent of the delta.
    for d in (-1, 1):
        for fraction in (0.774, 0.983):
            path = [delta_section(d * fraction * pi, z) for z in circle(0.144, 1.302, 18)]
            tube(s, "seal", path, 0.023, 9)
        path = [delta_section(d * pi * t, 1.298) for t in circle(0.774, 0.983, 31)]
        tube(s, "seal", path, 0.026, 8)
        for t in (0.815, 0.896, 0.958):
            path = [delta_section(d * pi * u, 1.298) for u in circle(t - 0.011, t + 0.011, 7)]
            tube(s, "steel", path, 0.045, 10)
    for a in (-0.75 * pi, 0.75 * pi):
        path = [point(a, z) for z in heights]
        tube(s, "bfr-edge", path, 0.019, 8)
    finish(s, "continuous-delta-wing", ship)


def adelaide_door(ship):
    s = skin()
    for a in (0.223, -0.637):
        for key, w, h, r in (
            ("bfr-edge", 1.381, 2.471, 4.509),
            ("gelcoat", 1.351, 2.436, 4.515),
            ("bfr-white", 1.29, 2.383, 4.524),
        ):
            rows = []
            for z in circle(-1, 1, 34):
                half = (w / 2 - 0.179 * (z**16)) / 4.5
                rows.append([radial(t, r, 27.467 + z * h / 2) for t in circle(a - half, a + half, 14)])
            loft(s, key, rows, closed=False)
        plate(s, "gelcoat", a, 4.532, 27.557, 0.183, 0.091, 0.029, 0.013, 0.482)
        for z in (26.589, 28.367):
            plate(s, "gelcoat", a, 4.515, z, 0.093, 0.283, 0.033, 0.013, -0.608)
            bolt(s, "bfr-edge", a, 4.531, z, 0.026, 0.009, -0.608)
    for d in (-1, 1):
        a = d * pi * 0.518
        for h in (3.577, 25.665):
            for j in (-1, 0, 1):
                angle = a + j * 0.066
                bolt(s, "gelcoat", angle, 4.467, h, 0.11, 0.059, 0, 30)
                bolt(s, "seam", angle, 4.52, h, 0.079, 0.027, 0, 24)
                bolt(s, "seal", angle, 4.545, h, 0.056, 0.004, 0, 20)
    finish(s, "adelaide-airlock-doors", ship)


def adelaide_nozzles(ship):
    # The IAC rear diagram shows two smaller central bells in the vertical
    # plane, surrounded by four vacuum extensions at the corners.
    s = skin()
    turn(s, "engine-alloy", [(4.262, 5.747), (4.339, 0.165), (4.359, 0.012), (4.5, 0)], 176)
    ring(s, "steel", 4.412, 0.022, 0.034, 176)
    drum(s, "engine-alloy", 4.318, 5.332, 5.659, 144)
    for i in range(48):
        a = tau * i / 48
        plate(s, "titanium", a, 4.278, 3.576, 0.048, 3.727, 0.081, 0.012)
        drum(s, "brushed-aluminium", 0.032, 0.002, 0.059, 8, radial(a, 4.412, 0))
    layout = []
    for d in (-1, 1):
        for f in (-1, 1):
            x, y = 1.888 * d, 1.913 * f
            layout.append(((x, y, 0.374), d * f * pi / 4))
            drum(s, "brushed-aluminium", 0.522, 4.659, 5.483, 40, (x, y, 0), 0.073)
            ring(s, "titanium", 0.506, 4.739, 0.059, 46, 8, (x, y, 0))
            # Four diagonal struts are visible on either side of the central pair.
            start = (0.148 * d, 0.439 * f, 2.468)
            end = (4.176 * d, 1.023 * f, 0.63)
            sleeved(s, start, end, 0.077, [("brushed-aluminium", 0, 0.95, 1), ("titanium", 0.937, 1, 1.69)])
            pipe(
                s,
                "steel",
                [
                    (2.197 * d, 1.934 * f, 3.597),
                    (3.15 * d, 1.847 * f, 3.741),
                    (3.123 * d, 1.024 * f, 4.468),
                    (3.381 * d, 0.943 * f, 5.368),
                ],
                0.073,
                10,
            )
    drum(s, "titanium", 1.239, 4.713, 5.36, 60, bevel=0.078)
    for f in (-1, 1):
        rod(s, "engine-alloy", (0, 0.709 * f, 3.172), (0, 0.709 * f, 4.877), 0.287, 44)
        for z in (3.62, 4.356):
            ring(s, "steel", 0.305, z, 0.055, 44, 8, (0, 0.709 * f, 0))
    finish(s, "bfs-engine-well", ship)
    concept_motors(ship, "rvac-ship", layout, 1.214, 4.627)
    concept_motors(ship, "raptor-ship", [(radial(a, 0.709, 1.147), a) for a in (0, pi)], 0.599, 2.721)


def adelaide_stack(root):
    big_booster(root, 58)
    ship = node("ship", root, (0, 0, 58))
    delta_hull(ship)
    adelaide_door(ship)
    adelaide_nozzles(ship)
    glass_decks(
        ship,
        48,
        [
            (30.188, 0.447, 1.119, 19, 1),
            (32.574, 0.454, 1.105, 19, 1),
            (34.911, 0.465, 1.087, 19, 1),
            (38.736, 1.327, 1.057, 17, 3),
            (41.485, 1.231, 0.98, 15, 3),
        ],
    )
