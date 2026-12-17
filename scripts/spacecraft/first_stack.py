"""The August 6, 2021 fit check. No vented hot-stage adapter or catch lugs."""


def serrated_grid(parent):
    # The first fit check shows a square outer frame with scalloped lower
    # edges, visible even looking straight across from the other grid fin.
    s = skin()
    mid = 2.336
    half = 1.795
    pitch = half / 3
    corners = [(-half, half), (half, half), (half, -half), (-half, -half)]
    for p, q in zip(corners, corners[1:] + corners[:1]):
        rows = []
        for j in range(49):
            t = j / 48
            x, y = (p[0] * (1 - t) + q[0] * t, p[1] * (1 - t) + q[1] * t)
            bottom = -0.591 + 0.193 * sqrt(max(0, 1 - ((j % 8) / 4 - 1) ** 2))
            rows.append(
                [
                    (x * m, y * m - mid, z)
                    for m, z in (
                        (1, bottom + 0.014),
                        (1, 0.078),
                        (0.996, 0.092),
                        (0.976, 0.092),
                        (0.974, 0.071),
                        (0.974, bottom + 0.014),
                        (0.986, bottom),
                    )
                ]
            )
        loft(s, "carbon-satin", rows, smooth=False)
    for d in (-1, 1):
        for k in range(-5, 6):
            offset = pitch * k
            x1, x2 = max(-half, -half - offset), min(half, half - offset)
            rows = []
            for z, r in ((-0.391, 0.009), (-0.292, 0.017), (0.079, 0.017), (0.09, 0.008)):
                rows.append(
                    [
                        (x, d * (x + offset) - mid + b * r, z)
                        for x, b in ((x1, -1), (x2, -1), (x2, 1), (x1, 1))
                    ]
                )
            loft(s, "engine-alloy", rows, caps=True, smooth=False)
    for d in (-1, 1):
        rod(s, "titanium", (d * 0.172, -0.393, 0), (d * 0.987, -0.741, -0.092), 0.119, 12)
    finish(s, "scalloped-b4-grid", parent, edgeBays=6)


def booster_four(parent):
    booster = node("booster", parent)
    body = skin()
    rolled_bands(body, 2.82, 65.391, 34)
    turn(body, "steel-C", [(4.347, 3.49), (4.362, 2.71), (4.489, 2.71), (4.5, 2.844)], 148)
    drum(body, "titanium", 4.377, 2.845, 3.13, 144, bevel=0.032)
    for a in (0.411, pi + 0.411):
        raceway(body, a, 3.02, 64.745, 0.241, 0.107)
        for d in (-1, 1):
            pipe(
                body,
                "steel-B",
                [
                    radial(a, r, z, d * 0.166)
                    for r, z in ((4.363, 2.703), (4.538, 3.235), (4.539, 64.13), (4.321, 64.556))
                ],
                0.029,
                10,
            )
        for z in circle(3.86, 63.75, 34):
            plate(body, "titanium", a, 4.526, z, 0.487, 0.063, 0.185, 0.012)
    for z in (2.817, 3.143, 9.654, 26.828, 45.789, 62.015, 65.337):
        ring(body, "weld", 4.502, z, 0.021, 152, 7)
    for i in range(4):
        a = tau * (i + 0.5) / 4
        service_cover(body, a, 62.584, 0.419, 0.608)
        for z in (7.881, 26.805, 37.44, 51.31):
            plate(body, "steel-B", a, 4.494, z, 0.492, 0.506, 0.044, 0.017)
        serrated_grid(grid_super(booster, i + 1, a, 67.92, 0.913, custom=True))
    finish(body, "b4-stainless-tanks", booster)
    s = skin()
    # The dark steel dome is visible through the open, ribbed upper collar.
    turn(
        s,
        "steel-C",
        [(4.5, 65.36), (4.5, 68.945), (4.476, 69), (4.412, 69), (4.371, 68.941), (4.367, 65.382)],
        156,
    )
    turn(s, "titanium", [(4.421 * cos(t), 65.79 + 1.184 * sin(t)) for t in circle(0, pi / 2, 32)], 128)
    for i in range(88):
        a = i * tau / 88
        plate(s, "steel-A", a, 4.515, 67.132, 0.091, 3.426, 0.152, 0.019)
        for z in (65.476, 68.816):
            bolt(s, "bell-alloy", a, 4.568, z, 0.023, 0.035, n=7)
    for i in range(8):
        a = tau * i / 8
        plate(s, "titanium", a, 4.376, 68.576, 0.45, 0.801, 0.166, 0.034)
        plate(s, "engine-alloy", a, 4.368, 68.917, 0.552, 0.117, 0.239, 0.021)
    finish(s, "b4-fluted-collar", booster, stiffeners=88)
    # Bare bells and braces are distinct from the later shrouded booster.
    s = skin()
    for r in (1.112, 2.921):
        ring(s, "steel-B", r, 2.672, 0.091, 100, 7)
    for i in range(20):
        a = i * tau / 20
        rod(s, "steel-C", radial(a, 2.538, 2.811), radial(a, 4.218, 2.648), 0.081, 8)
        rod(s, "engine-alloy", radial(a, 2.906, 2.693), radial(a, 3.687, 2.234), 0.054, 8)
    layout = []
    for count, r, phase in ((20, 3.84, 0.5), (8, 1.91, 0.5), (1, 0, 0)):
        for i in range(count):
            a = tau * (i + phase) / count
            layout.append((radial(a, r, 0), a))
            if count == 1:
                continue
            for sign in (-1, 1):
                rod(
                    s,
                    "titanium",
                    radial(a, r - 0.262, 2.239, sign * 0.181),
                    radial(a, r - 0.343, 2.898, sign * 0.386),
                    0.042,
                    10,
                )
                if count == 20:
                    pipe(
                        s,
                        "steel-B",
                        [
                            radial(a, rr, h, dx * sign)
                            for rr, h, dx in (
                                (3.81, 1.647, 0.286),
                                (4.122, 1.775, 0.37),
                                (4.281, 2.146, 0.322),
                                (4.291, 2.686, 0.2),
                                (4.184, 2.909, 0.196),
                            )
                        ],
                        0.043,
                        10,
                    )
            if count == 20:
                plate(s, "steel-C", a, 4.452, 2.696, 0.238, 0.382, 0.213, 0.029)
    finish(s, "b4-bare-service-frame", booster)
    motors(booster, "raptor-booster", layout, raptor(booster))


def ship_twenty(parent):
    ship = node("ship", parent, (0, 0, 69))
    starship_hull(ship, 50, door=False)
    shield(ship, 50, fit_check=True)
    ship_engines(ship)
    s = skin()
    for d in (-1, 1):
        ship_flap(ship, True, d, 50, True, 0.898)
        ship_flap(ship, False, d, 50, True, 0.812)
        # Uncovered scalloped blanket at the edge of the thermal protection.
        for i in range(66):
            z = 0.16 + i * 0.2055
            a = d * (pi / 2 - (0.099 if i % 2 else 0.122))
            for j in range(2 if i > 58 or i in (11, 12, 30) else 1):
                start = len(s["v"])
                for k in range(6):
                    t = (k + 0.5) * tau / 6
                    s["v"].append(radial(a - d * j * 0.051 + 0.0302 * cos(t), 4.55, z + 0.136 * sin(t)))
                face(s, "insulation", list(range(start, start + 6)))
        x = d * 4.748
        tube(
            s,
            "insulation",
            [(x, -0.337, 0.491), (x, -0.337, 12.293), (d * 4.469, -0.331, 14.027)],
            0.097,
            9,
        )
        for z in (1.574, 6.283, 11.824):
            box(s, "insulation", (d * 4.455, -0.352, z), (0.656, 0.038, 0.127), 0, 0.009)
        for h in (31.661, 34.72):
            service_cover(s, pi + d * 0.456, h, 0.361, 0.523)
    for a in (pi - 0.095, pi + 0.094):
        raceway(s, a, 5.243, 33.783, 0.156, 0.082)
    band(s, "insulation", 4.55, 0.282, 0.274, 16, (-0.226, 0.226))
    for i in range(12):
        bolt(s, "titanium", pi + i * tau / 24, 4.473, 0.127, 0.035, 0.049, n=9)
    finish(s, "s20-exposed-hinge-edges", ship)


def first_stack(parent):
    booster_four(parent)
    ship_twenty(parent)
