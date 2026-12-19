"""External weld map, support channels and uncovered fittings of the Block 1 test skirts."""

finishes.update(
    {
        "skirt-pickle": ("beafa2", 0.748, 0.363),
        "skirt-heat": ("92867a", 0.794, 0.448),
        "skirt-spot": ("77706b", 0.716, 0.412),
        "skirt-stamp": ("afafad", 0.803, 0.319),
        "skirt-latch": ("404047", 0.706, 0.385),
        "skirt-tube": ("b6b4b0", 0.829, 0.315),
        "skirt-recess": ("222124", 0.285, 0.547),
        "skirt-coat": ("d8d8dc", 0.163, 0.403),
    }
)


def skirt_row(s, angle, z, rise, line=0):
    # Stitch welds on either side of a channel, slightly darker than the roll.
    for d in (-1, 1):
        for i in range(round(rise / 0.073)):
            h = z + 0.044 + i * 0.073
            rr = 4.491 + 0.0009 * sin(1.23 * i + line + d)
            bolt(s, "skirt-spot" if i % 3 else "skirt-heat", angle, rr, h, 0.012, 0.015, d * 0.092, 6)


def skirt_internal(parent, height, n, start=0, foot=False):
    group = node("skirt-stringers", parent, at=(0, 0, start))
    s = skin()
    # Folded channel with turned edges inside the barrel.
    path = [
        (-0.114, 4.477),
        (-0.086, 4.459),
        (-0.064, 4.387),
        (-0.046, 4.361),
        (0.046, 4.361),
        (0.064, 4.387),
        (0.086, 4.459),
        (0.114, 4.477),
    ]
    for d in (-1, 1):
        rows = []
        for h in (0.045, 0.263, height * 0.5, height - 0.252, height - 0.049):
            row = []
            for x, r in path:
                dz = 0
                if h < 0.17:
                    dz = (4.477 - r) * 1.314
                if h > height - 0.19:
                    dz = -(4.477 - r) * 0.651
                row.append((x, -r + 0.004 * d, h + dz))
            rows.append(row)
        loft(s, "test-grey" if d > 0 else "tt14-inner", rows[::-d], closed=False)
        if d < 0:
            outer = rows
        else:
            for end in (0, -1):
                loft(s, "skirt-stamp", [rows[end], outer[end]][:: 1 + 2 * end], closed=False)
    for z in (0.285, height - 0.302):
        plate(s, "skirt-pickle", 0, 4.362, z, 0.083, 0.188, 0.012, 0.003)
        for t in (-0.058, 0.058):
            bolt(s, "skirt-latch", 0, 4.342, z + t, 0.019, 0.023, n=8)
    part = finish(s, "skirt-rib-1", group, az=pi / n)
    for i in range(1, n):
        linked(part, group, "skirt-rib-" + str(i + 1)).rotation_euler.z = (i + 0.5) * tau / n
    s = skin()
    for z, r, key in ((0.049, 4.449, "test-weld"), (height - 0.044, 4.448, "test-alloy")):
        ring(s, key, r, z, 0.022, 216)
    if foot:
        turn(
            s,
            "tt14-inner",
            [(4.477, 0.149), (4.284, 0.069), (4.259, 0.03), (4.261, 0), (4.491, 0), (4.506, 0.022)],
            224,
            smooth=False,
        )
        ring(s, "test-rolled", 4.503, 0.024, 0.014, 224)
        for i in range(96):
            a = i * tau / 96
            drum(s, "skirt-stamp", 0.022, 0.004, 0.131, 7, radial(a, 4.386, 0))
    finish(s, "skirt-rims", parent, (0, 0, start))
    return group


def skirt_disconnect(parent, angle, level):
    s = skin()
    for key, r, w, h, d in (
        ("skirt-heat", 4.473, 1.116, 0.842, 0.163),
        ("test-alloy", 4.545, 1.078, 0.785, 0.109),
        ("skirt-latch", 4.604, 0.932, 0.692, 0.047),
        ("steel", 4.639, 0.902, 0.659, 0.052),
    ):
        plate(s, key, 0, r, 0, w, h, d, 0.026)
    for j in range(9):
        x = (j - 4) * 0.096
        for d in (-1, 1):
            bolt(s, "skirt-latch", 0, 4.655, d * 0.294, 0.018, 0.021, x, 8)
            bolt(s, "titanium", 0, 4.667, d * 0.294, 0.012, 0.018, x, 6)
            plate(s, "skirt-pickle", 0, 4.495, d * 0.431, 0.049, 0.041, 0.019, 0.004, x)
    for j in range(8):
        for d in (-1, 1):
            bolt(s, "test-tack", 0, 4.618, (j - 3.5) * 0.073, 0.019, 0.065, 0.436 * d, 8)
    for d in (-1, 1):
        plate(s, "test-grey", 0, 4.524, -0.539, 0.072, 0.433, 0.148, 0.015, d * 0.308)
        bolt(s, "skirt-stamp", 0, 4.576, -0.492, 0.066, 0.085, d * 0.309, 28)
        bolt(s, "skirt-latch", 0, 4.655, -0.492, 0.051, 0.039, d * 0.309, 8)
    # Place the origin on the skirt underneath the socket.
    s["v"] = [(x, y + 4.5, z) for x, y, z in s["v"]]
    port = finish(s, "skirt-disconnect", parent, radial(angle, 4.5, level), angle)
    for i, (x, h, r) in enumerate(
        (
            (-0.218, 0.046, 0.145),
            (0.175, 0.052, 0.118),
            (0.006, -0.134, 0.062),
            (0.01, 0.17, 0.038),
            (0.32, -0.126, 0.055),
            (-0.226, -0.172, 0.042),
        )
    ):
        s = skin()
        turn(
            s,
            "skirt-stamp",
            [(r * 1.23, 0), (r * 1.21, 0.021), (r * 1.093, 0.047), (r * 1.051, 0.055), (r, 0.054)],
            40,
        )
        turn(s, "skirt-latch", [(r, 0.054), (r * 0.985, 0.039), (r * 0.952, 0.009)], 40)
        turn(s, "skirt-recess", [(r * 0.958, 0.009), (0, 0.009)], 40)
        ring(s, "steel", 1.061 * r, 0.053, min(0.009, 0.046 * r), 40, 6)
        for j in range(8 if r > 0.1 else 0):
            drum(s, "skirt-latch", 0.008, 0.026, 0.044, 6, radial(j * pi / 4, 1.144 * r, 0))
        part = finish(s, "skirt-socket-" + str(i + 1), port, (x, -0.164, h))
        part.rotation_euler.x = pi / 2


def skirt_hinges(parent):
    group = node("skirt-hinges", parent)
    s = skin()
    for level in (0.757, 4.142):
        plate(s, "test-weld", 0, 4.49, level, 0.697, 0.487, 0.082, 0.023)
        for d in (-1, 1):
            h = level + d * 0.108
            plate(s, "skirt-stamp", 0, 4.622, h, 0.553, 0.044, 0.263, 0.008)
            plate(s, "skirt-tube", 0, 4.722, h, 0.366, 0.052, 0.354, 0.011)
            drum(s, "skirt-latch", 0.139, h - 0.041, h + 0.041, 36, (0, -4.784, 0), 0.006)
            for j in range(5):
                bolt(s, "skirt-latch", 0, 4.508, level + d * 0.174, 0.025, 0.06, (j - 2) * 0.115, 8)
        drum(s, "titanium", 0.056, level - 0.219, level + 0.22, 40, (0, -4.784, 0), 0.008)
        for z in (level - 0.224, level + 0.187):
            drum(s, "test-alloy", 0.079, z, z + 0.036, 8, (0, -4.784, 0), 0.007)
    for d in (-1, 1):
        brace(s, "skirt-latch", (d * 0.219, -4.5, 5.035), (d * 0.121, -4.808, 4.263), 0.059, 0.058, b=0.006)
        plate(s, "skirt-stamp", 0, 4.521, 5.053, 0.158, 0.196, 0.076, 0.013, 0.214 * d)
        bolt(s, "skirt-latch", 0, 4.56, 5.029, 0.02, 0.034, d * 0.202, n=8)
    hinge = finish(s, "skirt-clevis-1", group, az=-pi / 4)
    linked(hinge, group, "skirt-clevis-2").rotation_euler.z = pi * 0.75
