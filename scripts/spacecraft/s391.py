"""S39.1, the Block 3 ship aft article. All local heights start at the steel skirt lip."""

# Allow room for the removable shoe below the rim.
S39_BASE = 0.216
S39_HATCH = 0.933


def s39_barrel(parent):
    s = skin()
    for i in range(10):
        lo = round(1.829 * i, 3)
        hi = round(lo + 1.829, 3)
        fittings = [(S39_HATCH, 8.268, 0.302, 0.294, False)] if i == 4 else ()
        key = ("tt14-finish", "test-alloy", "tt14-cold", "tt14-bright")[i % 4]
        pierced_course(s, key, lo, hi, fittings, inner="b18-shadow" if 3 <= i <= 7 else "tt14-inner")
        if i != 9:
            b18_joints(s, hi, i)
    for z in (1.984, 3.811, 4.118, 5.044, 5.824, 14.382, 16.023):
        band(s, "b18-weld", 4.502, z, 0.024, 228)
    turn(
        s,
        "tt14-hem",
        [
            (4.494, 18.221),
            (4.617, 18.236),
            (4.625, 18.283),
            (4.618, 18.305),
            (4.343, 18.305),
            (4.333, 18.286),
            (4.347, 18.234),
            (4.479, 18.179),
        ],
        240,
        smooth=False,
    )
    wall = finish(s, "s391-sheets", parent)
    smooth_course(wall, s)
    b18_hats(parent, "s391-long-hats", 96, 14.38, 18.245)
    s = skin()
    # Long hats tail off into small dark tabs below the upper jacket.
    plate(s, "skirt-heat", 0, 4.503, 14.328, 0.085, 0.178, 0.014, 0.004)
    plate(s, "b18-side", 0, 4.515, 14.36, 0.042, 0.164, 0.022, 0.005)
    bolt(s, "test-grey", 0, 4.52, 14.286, 0.019, 0.019, n=12)
    b18_repeat(s, parent, "s391-feet", 96, pi / 96)
    s = skin()
    # The two textures in the spotlight on the transport shot resolve to
    # narrow channels above and staggered slot-shaped pads below the belt.
    for side in (1, -1):
        rows = []
        for z in (4.996, 5.109, 5.661, 5.873):
            row = []
            for x, r in (
                (-0.055, 0),
                (-0.041, 0.006),
                (-0.031, 0.048),
                (-0.021, 0.062),
                (0.021, 0.062),
                (0.031, 0.048),
                (0.041, 0.006),
                (0.055, 0),
            ):
                row.append(
                    (
                        x,
                        -4.502 - r - 0.0023 * side,
                        z + (0.74 * r if z < 5.02 else -0.66 * r if z > 5.75 else 0),
                    )
                )
            rows.append(row)
        loft(s, "test-rolled" if side > 0 else "skirt-heat", rows[::side], closed=False)
        if side > 0:
            outside = rows
        else:
            for end in (0, -1):
                loft(s, "b18-stamp", [rows[end], outside[end]][:: 1 + 2 * end], closed=False)
    for sign in (-1, 1):
        for j in range(10):
            bolt(s, "skirt-spot", 0, 4.49, 5.036 + j * 0.088, 0.008, 0.018, sign * 0.049)
    for z in (2.017, 3.909):
        plate(s, "b18-hot", 0, 4.501, z, 0.051, 0.175, 0.014, 0.006)
        plate(s, "b18-stamp", 0, 4.508, z, 0.021, 0.139, 0.01, 0.004)
    b18_repeat(s, parent, "s391-short-hats", 216, pi / 216)
    s = skin()
    plate(s, "b18-weld", 0, 4.501, 4.472, 0.076, 0.582, 0.016, 0.006)
    plate(s, "b18-stamp", 0, 4.511, 4.472, 0.027, 0.514, 0.011, 0.003)
    for j in range(5):
        for dx in (-0.041, 0.041):
            bolt(s, "test-tack", 0, 4.501, 4.223 + 0.126 * j, 0.009, 0.013, dx)
    b18_repeat(s, parent, "s391-pads", 108, pi / 108)
    s = skin()
    for lo, hi in ((0.643, 3.727), (5.955, 7.716), (8.841, 14.227)):
        b18_witness(s, 0, lo, hi)
    b18_repeat(s, parent, "s391-spots", 96, pi / 96)
    skin_hole = skin()
    b18_reinforce(skin_hole, S39_HATCH, 8.268, 0.366, 3)
    finish(skin_hole, "s391-coaming", parent)


def s39_foot(parent):
    s = skin()
    turn(
        s,
        "skirt-stamp",
        [
            (4.48, 0.303),
            (4.581, 0.146),
            (4.721, 0.062),
            (4.756, 0),
            (4.793, 0),
            (4.806, 0.052),
            (4.732, 0.088),
            (4.621, 0.146),
            (4.534, 0.293),
            (4.49, 0.447),
        ],
        288,
    )
    ring(s, "test-weld", 4.51, 0.533, 0.019, 266)
    ring(s, "b18-hot", 4.779, 0.06, 0.021, 244)
    finish(s, "s391-sill", parent)
    # Tapered returns observed in the January low-angle view of the skirt.
    s = skin()
    rows = []
    for z, r, w in (
        (0.043, 4.793, 0.055),
        (0.135, 4.713, 0.052),
        (0.303, 4.598, 0.033),
        (0.528, 4.515, 0.019),
        (0.603, 4.505, 0.018),
    ):
        rows.append(
            [
                (-w, -4.483, z),
                (-w * 0.65, -r + 0.009, z),
                (-w * 0.48, -r, z),
                (w * 0.48, -r, z),
                (w * 0.65, -r + 0.009, z),
                (w, -4.483, z),
            ]
        )
    loft(s, "tt14-hem", rows, caps=True, smooth=False)
    plate(s, "b18-doubler", 0, 4.503, 0.584, 0.073, 0.066, 0.013, 0.006)
    bolt(s, "skirt-spot", 0, 4.501, 0.591, 0.015, 0.021)
    drum(s, "test-weld", 0.032, 0.047, 0.086, 10, (0.073, -4.711, 0))
    b18_repeat(s, parent, "s391-sill-webs", 160, pi / 160)
    skirt_internal(parent, 5.548, 96, foot=True)
    b18_dome(parent, "s391-lower-head", 5.766, 1.846, False, 1.796)
    b18_dome(parent, "s391-forehead", 14.415, 2.26, True, 0.51)
    s = skin()
    # Blank circular discs on the visible underside in place of engines.
    for key, r, z, d in (
        ("b18-iris", 0.481, 3.839, 0.141),
        ("tt14-inner", 0.454, 3.803, 0.086),
        ("b18-side", 0.334, 3.795, 0.064),
    ):
        drum(s, key, r, z, z + d, 68, (0, -1.071, 0), 0.008)
    ring(s, "b18-milled", 0.308, 3.79, 0.022, 76, 8, (0, -1.071, 0))
    for j in range(24):
        x, y, z = radial(j * tau / 24, 0.398, 0)
        drum(s, "test-weld", 0.014, 3.781, 3.824, 6, (x, y - 1.071, z))
    b18_repeat(s, parent, "s391-covers", 3)


def v3_ship_aft(root):
    tank = node("s391-tank", root, (0, 0, S39_BASE))
    rig = node("test-stand", root, (0, 0, S39_BASE))
    equipment = node("proof-equipment", root, (0, 0, S39_BASE))
    s39_barrel(tank)
    s39_foot(tank)
    s39_top(tank)
    s39_accessories(tank)
    s39_ice(root, equipment)
    s39_platform(rig)
    s39_rods(rig)
