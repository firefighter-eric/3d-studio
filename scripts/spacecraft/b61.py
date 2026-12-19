"""Seven-course Booster 6 proof article during the December 2021 assembly lift."""


def b61_stock(parent, upper):
    s = skin()
    if upper:
        pitch = [7.316, 9.143, 10.972, 12.8]
        edges = [(7.316, -1), (12.8, 1)]
        holes = [(a, 11.782, 0.52, 0.52, False) for a in (-pi / 3, 0, 2 * pi / 3, pi)]
        pierced_course(s, "tt14-finish", pitch[0], pitch[1])
        pierced_course(s, "tt14-bright", pitch[1], pitch[2])
        pierced_course(s, "tt14-cold", pitch[2], pitch[3], holes)
        rings = (8.557, 8.633, 12.681)
        welds = (-0.36, 1.932, 1.702)
    else:
        pitch = [0, 1.829, 3.658, 5.487, 7.312]
        edges = [(0, -1), (7.312, 1)]
        aperture = 12.8 * pi / 180
        for i in range(3):
            pierced_course(s, ("tt14-cold", "tt14-bright", "tt14-finish")[i], pitch[i], pitch[i + 1])
        pierced_course(s, "tt14-bright", pitch[3], pitch[4], [(aperture, 6.377, 0.341, 0.341, False)])
        rings = (0.052, 2.611, 2.836, 5.067, 5.162, 7.274)
        welds = (-1.25, 0.314, -1.929, 1.579)
    for h, d in edges:
        turn(s, "test-alloy", [(4.492, h), (4.476, h)][::d], 288, smooth=False)
    for h in rings:
        band(s, "b6-tack", 4.504, h, 0.034, 224)
        ring(s, "test-grey", 4.502, h, 0.014, 224)
    for i, h in enumerate(pitch[1:]):
        a = welds[i]
        lo = pitch[i]
        band(s, "test-weld", 4.503, (h + lo) / 2, h - lo, 2, (a - 0.0022, a + 0.0022))
        for j in range(19):
            for d in (-1, 1):
                plate(s, "test-tack", a, 4.504, lo + 0.081 + 0.092 * j, 0.066, 0.024, 0.016, 0.004, d * 0.045)
        if i < len(pitch) - 2:
            ring(s, "test-weld", 4.498, h, 0.014, 240)
            ring(s, "test-grey", 4.504, h - 0.029, 0.011, 240)
    stock = finish(s, "b61-forward-shell" if upper else "b61-common-shell", parent)
    smooth_course(stock, s)
    b61_ribs(parent, upper)
    s = skin()
    if upper:
        group = node("b61-port-rings", parent)
        b61_liner(s, 0, 11.782, 0.52, True)
        ring1 = finish(s, "b61-port-1", group)
        for i, a in enumerate((-pi / 3, 2 * pi / 3, pi)):
            linked(ring1, group, "b61-port-" + str(i + 2)).rotation_euler.z = a
    else:
        b61_liner(s, aperture, 6.377, 0.341, False)
        finish(s, "b61-access", parent)


def b61_guides(common):
    # Locating fingers seen above the common section before the lift.
    s = skin()
    for j in range(5):
        a = tau * j / 90
        plate(s, "test-grey", a, 4.439, 7.174, 0.089, 0.266, 0.054, 0.006)
        brace(s, "steel", radial(a, 4.445, 7.249), radial(a, 4.364, 7.538), 0.052, 0.026, a, 0.006)
        for h in (7.13, 7.195):
            bolt(s, "b6-shadow", a, 4.414, h, 0.012, 0.076, n=7)
        if j % 2:
            continue
        for h in (7.094, 7.178, 7.209):
            for d in (-1, 1):
                bolt(s, "test-tack", a, 4.488, h, 0.013, 0.023, d * 0.056, 7)
    group = node("b61-guides", common)
    part = finish(s, "b61-guide-1", group)
    for i in range(1, 18):
        linked(part, group, "b61-guide-" + str(i + 1)).rotation_euler.z = tau * i / 18
    s = skin()
    for j in range(24):
        a = tau * (j + 0.5) / 24
        for d in (-1, 1):
            for h in (5.718, 5.794, 5.873):
                bolt(s, "b6-tack", a, 4.49, h, 0.018, 0.025, d * 0.079, 8)
    for a, h in ((-0.992, 6.671), (1.061, 6.538)):
        plate(s, "test-blue", a, 4.508, h, 0.334, 0.282, 0.026, 0.006)
        plate(s, "ivory", a, 4.525, h, 0.238, 0.204, 0.009, 0.001)
        for j in range(6):
            plate(
                s,
                "test-tack",
                a,
                4.531,
                h - 0.072 + j * 0.028,
                0.169 if j % 3 else 0.122,
                0.008,
                0.004,
                0.001,
            )
    finish(s, "b61-tags", common)


def b61_trim(upper):
    s = skin()
    for j in range(36):
        a = pi * j / 18 + 0.035
        for h in (7.465, 8.292, 8.417):
            for d in (-1, 1):
                bolt(s, "test-tack", a, 4.491, h, 0.013, 0.019, 0.051 * d, n=8)
    # Two domed caps in the narrow smooth strip below the forward ribs.
    for a in (-0.27, -1.278, pi - 0.27, pi - 1.278):
        h = 8.227
        for j in range(26):
            t = tau * j / 26
            plate(s, "b6-tack", a + 0.106 * cos(t), 4.507, h + 0.337 * sin(t), 0.081, 0.02, 0.014, 0.004)
        bolt(s, "test-grey", a, 4.489, h, 0.158, 0.031, n=48)
        bolt(s, "b6-tack", a, 4.516, h, 0.14, 0.02, n=48)
        cap = skin()
        turn(
            cap,
            "tt14-finish",
            [(0.137, 0), (0.132, 0.014), (0.116, 0.04), (0.078, 0.063), (0.023, 0.077), (0, 0.078)],
            48,
        )
        tip = finish(cap, "b61-plug-" + str(round((a + tau) * 10)), upper, radial(a, 4.536, h), a)
        tip.rotation_euler.x = pi / 2
    for j in range(6):
        a = -pi / 6 + j * pi / 3
        h = 11.052
        plate(s, "test-grey", a, 4.56, h, 0.262, 0.479, 0.159, 0.012)
        plate(s, "b6-shadow", a, 4.646, h, 0.208, 0.281, 0.022, 0.005)
        plate(s, "test-black", a, 4.659, h + 0.066, 0.201, 0.134, 0.014, 0.004)
        for d in (-1, 1):
            plate(s, "test-weld", a, 4.65, h + 0.006, 0.023, 0.313, 0.074, 0.006, d * 0.117)
            plate(s, "test-alloy", a, 4.65, h + 0.153 * d, 0.264, 0.021, 0.071, 0.004)
    finish(s, "b61-skin-hardware", upper)


def b61_head(parent, upper):
    # A stepped crown and two bands of gores, as on contemporary pre-EDOME
    # sections. Both sides are exposed when the sections separate.
    head = node("b61-upper-head" if upper else "b61-lower-head", parent)
    d = 1 if upper else -1
    rim = 8.604 if upper else 5.112
    p = [
        (4.476, 0),
        (4.466, 0.107),
        (4.431, 0.301),
        (4.361, 0.494),
        (4.214, 0.752),
        (4.071, 0.945),
        (3.902, 1.112),
        (3.647, 1.312),
        (3.367, 1.503),
        (3.189, 1.617),
        (2.733, 1.882),
        (2.245, 2.118),
        (1.804, 2.282),
        (1.622, 2.325),
        (1.199, 2.394),
        (0.687, 2.429),
        (0.396, 2.431),
        (0, 2.431),
    ]
    s = skin()
    for side in (1, -1):
        profile = [(r, rim + d * (z + side * 0.012)) for r, z in p]
        turn(s, "test-alloy" if side == 1 else "tt14-inner", profile[:: d * side], 192)
    for j in (0, 6, 9, 13, 16):
        r, z = p[j]
        ring(s, "b6-tack", r - 0.009, rim + d * z, 0.027 if j == 0 else 0.021, 192, 8)
        ring(s, "test-grey", r - 0.009, rim + d * (z + 0.012), 0.016, 192, 7)
    finish(s, "b61-formed-sheets", head)
    s = skin()
    for index, stop in ((0, 9), (9, 13), (13, 16)):
        count = 24 if not index else 12
        for i in range(count // 12):
            a = tau * (i + 0.5) / count if index != 13 else 0
            for side in (1, -1):
                tube(
                    s,
                    "test-weld",
                    [radial(a, r, rim + d * (z + side * 0.013)) for r, z in p[index : stop + 1]],
                    0.008,
                    7,
                )
    seam = finish(s, "b61-gore-1", head)
    for j in range(1, 12):
        linked(seam, head, "b61-gore-" + str(j + 1)).rotation_euler.z = tau * j / 12
    s = skin()
    h = rim + d * 2.431
    for r, h0, h1, key in (
        (0.406, -0.042, 0.034, "test-shade"),
        (0.365, 0.028, 0.075, "test-alloy"),
        (0.288, 0.072, 0.089, "b6-tack"),
        (0.264, 0.087, 0.101, "tt14-bright"),
    ):
        base, tip = sorted((h + d * h0, h + d * h1))
        drum(s, key, r, base, tip, 96, bevel=0.007)
    for i in range(20):
        base, tip = sorted((h + d * 0.074, h + d * 0.103))
        drum(s, "titanium", 0.017, base, tip, 6, radial(tau * i / 20, 0.328, 0))
    finish(s, "b61-center-cap", head)
    if upper:
        return
    # Inside of the open foot visible above the yard during the move.
    s = skin()
    for a in (0, tau / 72):
        for offset in (-0.034, 0.034):
            plate(s, "b6-shadow", a, 4.459, 2.551, 0.018, 4.965, 0.054, 0.004, offset)
        plate(s, "test-grey", a, 4.432, 2.548, 0.084, 4.968, 0.012, 0.003)
        for j in range(22):
            bolt(s, "tt14-witness", a, 4.417, 0.162 + 0.223 * j, 0.013, 0.024, n=7)
    inner = finish(s, "b61-inside-channel-1", parent)
    for j in range(1, 36):
        linked(inner, parent, "b61-inside-channel-" + str(j + 1)).rotation_euler.z = tau * j / 36


def booster_six(root):
    common = node("b61-common", root)
    upper = node("b61-forward", root)
    b61_stock(common, False)
    b61_stock(upper, True)
    b61_guides(common)
    b61_trim(upper)
    b61_head(common, False)
    b61_head(upper, True)
