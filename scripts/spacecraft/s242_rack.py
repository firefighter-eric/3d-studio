"""Original narrow satellite rack for the 2023 payload-bay article.
Guides, drive covers and all hidden bearing sizes are illustrative.
"""


def s242_carriage(parent):
    # Delivery is toward -Y. The T-shaped columns enclose the narrow ends of
    # the payload stack and leave a clear path between them, above the rollers.
    rack = node("s242-rack", parent)
    s = skin()
    for y in (-1.264, 1.264):
        for z in (3.733, 4.192):
            box(s, "s242-rail", (0, y, z), (6.746, 0.081, 0.078), bevel=0.009)
        for k in range(14):
            x = (k - 6.5) * 0.47
            for d in (-1, 1):
                brace(
                    s,
                    "titanium",
                    (x - 0.228 * d, y + 0.021 * d, 3.761),
                    (x + 0.228 * d, y + 0.021 * d, 4.161),
                    0.044,
                    0.043,
                    b=0.005,
                )
            box(s, "test-weld", (x, y - 0.057, 3.96), (0.055, 0.029, 0.049), bevel=0.004)
        for k in range(15):
            x = (k - 7) * 0.47
            box(s, "s242-grey", (x, y, 3.964), (0.046, 0.064, 0.46), bevel=0.004)
            for z in (3.761, 4.169):
                plate(s, "s242-rail", 0, -y + 0.038, z, 0.076, 0.094, 0.018, 0.003, x)
                bolt(s, "engine-alloy", 0, -y + 0.044, z, 0.017, 0.031, x)
        box(s, "test-rolled", (0, y, 10.254), (6.646, 0.069, 0.074), bevel=0.006)
        for x in (-3.287, 3.287):
            box(s, "s242-rail", (x, y, 7.316), (0.087, 0.106, 6.024), bevel=0.007)
            box(s, "engine-alloy", (x * 0.984, y, 7.311), (0.026, 0.055, 5.983), bevel=0.006)
            for z in (4.235, 5.926, 7.772, 9.628, 10.231):
                box(s, "steel", (x, y, z), (0.153, 0.12, 0.094), bevel=0.011)
                bolt(s, "s242-oxide", 0, -y + 0.061, z, 0.019, 0.012, x)
    finish(s, "s242-transverse", rack)
    s = skin()
    for z in (3.741, 4.228):
        box(s, "titanium", (3.328, 0, z), (0.089, 3.23, 0.096), bevel=0.007)
    for j in range(8):
        for d in (-1, 1):
            y = (j - 3.5) * 0.389
            brace(
                s,
                "s242-rail",
                (3.312 + d * 0.029, y - d * 0.196, 3.766),
                (3.312 + d * 0.029, y + d * 0.196, 4.184),
                0.047,
                0.053,
                b=0.006,
            )
    for h in (5.926, 7.772, 9.628, 10.221):
        box(s, "test-grey", (3.287, 0, h), (0.083, 2.839, 0.078), bevel=0.006)
        brace(s, "s242-grey", (3.287, 0, h), (4.371, 0, h), 0.064, 0.065, b=0.005)
        box(s, "titanium", (4.348, 0, h), (0.078, 0.182, 0.196), bevel=0.015)
        for side in (-1, 1):
            brace(s, "steel", (3.287, side * 1.264, h), (4.138, side * 1.328, h), 0.049, 0.052, b=0.005)
            brace(
                s,
                "s242-rail",
                (3.287, side * 1.276, h),
                (3.55, side * 1.291, h + 0.173),
                0.033,
                0.033,
                b=0.005,
            )
            box(s, "titanium", (4.126, 1.328 * side, h), (0.107, 0.174, 0.16), bevel=0.009)
    for y in (-1.3, 1.3):
        for z in (3.791, 4.169):
            box(s, "s242-grey", (3.734, y, z), (0.868, 0.105, 0.079), bevel=0.006)
        brace(s, "s242-rail", (3.362, y, 4.151), (4.123, y, 3.756), 0.086, 0.08, b=0.008)
        box(s, "titanium", (4.11, y, 3.927), (0.12, 0.182, 0.751), bevel=0.012)
        box(s, "test-alloy", (3.359, y, 4.316), (0.213, 0.193, 0.115), bevel=0.015)
    side = finish(s, "s242-rack-right", rack)
    linked(side, rack, "s242-rack-left").rotation_euler.z = pi
    rollers = node("s242-rollers", rack)
    s = skin()
    axle(s, 0, 0, 0, 0.652, 0.037)
    for p, q, key, r in (
        (-0.302, 0.302, "s242-rail", 0.068),
        (-0.27, 0.27, "carbon-satin", 0.074),
        (-0.173, 0.173, "engine-alloy", 0.075),
    ):
        rod(s, key, (p, 0, 0), (q, 0, 0), r, 36)
    for d in (-1, 1):
        box(s, "test-weld", (d * 0.313, 0, -0.046), (0.047, 0.114, 0.203), bevel=0.006)
        for a, b, r, key in ((0.27, 0.284, 0.083, "steel"), (0.295, 0.302, 0.054, "test-rolled")):
            rod(s, key, (a * d, 0, 0), (b * d, 0, 0), r, 36)
    roller = finish(s, "s242-roller-1", rollers)
    s = skin()
    for d in (-1, 1):
        x = d * 2.361
        for dx in (-0.308, 0.308):
            box(s, "s242-rail", (x + dx, 0, 4.223), (0.076, 3.163, 0.093), bevel=0.007)
        for j in range(12):
            number = j + (1 if d < 0 else 13)
            part = roller if number == 1 else linked(roller, rollers, "s242-roller-" + str(number))
            part.location = (x, (j - 5.5) * 0.252, 4.323)
        box(s, "test-weld", (x, 1.597, 4.272), (0.817, 0.08, 0.26), bevel=0.019)
        for i in (-1, 1):
            bolt(s, "engine-alloy", pi, 1.62, 4.278, 0.088, 0.111, x + i * 0.272, n=36)
            bolt(s, "steel", pi, 1.699, 4.278, 0.061, 0.04, x + i * 0.272, n=24)
        pipe(
            s,
            "engine-alloy",
            [
                (x + 0.36 * d, 1.61, 4.265),
                (x + 0.59 * d, 1.721, 4.018),
                (3.359 * d, 1.535, 4.011),
                (3.991 * d, 1.4, 3.933),
            ],
            0.029,
        )
    finish(s, "s242-drive-covers", rack)
