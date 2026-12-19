"""Ship-side skirt proof assembly, late September 2022, before loading."""

S241_BASE = B21_FOOT + 0.579


def s241_stamps(parent):
    s = skin()
    # Group spot welds by bay so the editable mesh can be shared.
    skirt_row(s, 0, 0.066, 7.208)
    for i in range(9):
        z = 4.263 + 0.105 * i
        for j in (-1, 0, 1):
            bolt(s, "skirt-spot", 0, 4.491, z, 0.014, 0.016, j * 0.042, n=6)
            plate(s, "skirt-stamp", 0, 4.504, z - 0.019, 0.021, 0.032, 0.008, 0.002, j * 0.042)
    for i in range(7):
        for dx in (-0.052, 0, 0.052):
            bolt(s, "test-weld", 0, 4.488, 0.862 + 0.802 * i + 0.027 * abs(dx) / 0.052, 0.014, 0.023, dx, 6)
    # A line of short rib tips is visible just under the dark press collar.
    for d in (-1, 1):
        plate(s, "skirt-tube", 0, 4.537, 6.486, 0.024, 1.237, 0.128, 0.006, d * 0.067)
        for j in range(2):
            plate(s, "test-weld", 0, 4.514, 5.884 + j * 0.092, 0.033, 0.044, 0.057, 0.004, d * 0.069)
    plate(s, "skirt-stamp", 0, 4.602, 6.509, 0.151, 1.227, 0.018, 0.003)
    for h in (6.015, 6.863):
        plate(s, "skirt-latch", 0, 4.612, h, 0.056, 0.129, 0.014, 0.004)
        bolt(s, "titanium", 0, 4.618, h, 0.021, 0.023, n=7)
    b21_series(s, parent, "s241-weld", 96, pi / 96)


def s241_sheets(body):
    s = skin()
    for i, key in enumerate(("tt14-cold", "tt14-finish", "tt14-bright", "tt14-cold")):
        lo = i * 1.829
        hi = lo + 1.829
        pierced_course(s, key, lo, hi)
        if i:
            ring(s, "skirt-pickle", 4.494, lo, 0.015, 256)
            band(s, "test-alloy", 4.505, lo + 0.016, 0.023, 256)
            ring(s, "test-weld", 4.497, lo - 0.018, 0.01, 256)
        angle = (-0.032, 0.518, -0.871, 1.603)[i]
        band(s, "test-weld", 4.502, (hi + lo) / 2, 1.825, 2, (angle - 0.0017, angle + 0.0017))
        for j in range(24):
            bolt(s, "test-grey", angle, 4.49, lo + 0.041 + 0.075 * j, 0.016, 0.018, 0.043, 7)
    turn(s, "steel", [(4.494, 7.316), (4.476, 7.316)], 288, smooth=False)
    ring(s, "test-weld", 4.488, 7.302, 0.014, 224)
    for a in (-0.498, 1.336, 2.472):
        bolt(s, "test-weld", a, 4.495, 4.842, 0.069, 0.013, n=28)
        bolt(s, "skirt-recess", a, 4.501, 4.842, 0.05, 0.009, n=28)
    side = finish(s, "s241-courses", body)
    smooth_course(side, s)
    s241_stamps(body)
    skirt_internal(body, 7.316, 96, foot=True)
    skirt_disconnect(body, pi / 4, 4.483)
    skirt_hinges(body)


def s241_load_arm(parent):
    s = skin()
    # The projecting white simulated flap arm stays with the ground fixture.
    for h in (0.757, 4.142):
        plate(s, "skirt-coat", 0, 5.351, h, 0.198, 0.086, 0.978, 0.014)
        turn(
            s,
            "skirt-coat",
            [
                (0.067, -0.043),
                (0.108, -0.043),
                (0.115, -0.034),
                (0.115, 0.034),
                (0.108, 0.043),
                (0.067, 0.043),
                (0.063, 0.038),
                (0.063, -0.038),
                (0.067, -0.043),
            ],
            48,
            (0, -4.784, h),
        )
        drum(s, "skirt-coat", 0.231, h - 0.044, h + 0.028, 32, (0, -5.758, 0), 0.012)
        for d in (-1, 1):
            plate(s, "skirt-tube", 0, 5.347, h + d * 0.055, 0.228, 0.018, 0.967, 0.005)
            for j in range(5):
                drum(s, "steel", 0.012, h + 0.063, h + 0.087, 6, (0.069 * d, -4.98 - 0.122 * j, 0))
    drum(s, "skirt-coat", 0.186, 0.757, 5.647, 56, (0, -5.758, 0), 0.013)
    for h in (0.799, 2.147, 4.131, 5.328, 5.673):
        drum(s, "skirt-coat", 0.218, h - 0.018, h + 0.019, 44, (0, -5.758, 0), 0.007)
        ring(s, "test-alloy", 0.191, h + 0.02, 0.009, 44, 6, at=(0, -5.758, 0))
    for h in (2.137, 4.125, 5.333):
        plate(s, "skirt-coat", 0, 6.107, h, 0.257, 0.061, 0.894, 0.011)
        for d in (-1, 1):
            plate(s, "skirt-rail", 0, 6.177, h + 0.023, 0.026, 0.066, 0.735, 0.006, d * 0.112)
    for end in (3.171, 5.089):
        brace(s, "skirt-coat", (0, -6.481, 4.151), (0, -5.818, end), 0.159, 0.182, b=0.013)
    plate(s, "skirt-coat", 0, 6.493, 3.736, 0.032, 3.197, 0.251, 0.006)
    for d in (-1, 1):
        plate(s, "skirt-coat", 0, 6.495 + 0.123 * d, 3.736, 0.307, 3.192, 0.039, 0.006)
        for h in (2.13, 4.13, 5.33):
            bolt(s, "steel", 0, 6.501, h, 0.03, 0.051, 0.082 * d, n=6)
    finish(s, "s241-load-arm", parent, (0, 0, S241_BASE), -pi / 4)


def ship_skirt_test(root):
    stand = b21_base(root)
    skirt_adapter(stand)
    rig = skirt_cap(stand, S241_BASE)
    skirt_suspension(rig)
    s241_load_arm(stand)
    body = node("s241-skirt", root, (0, 0, S241_BASE))
    s241_sheets(body)
