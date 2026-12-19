"""TT16 in the July 2024 lift, with the suspension beam removable as one unit."""

# Reflected skylight reaches the exposed skirt and upper rim. A small side
# port admits much less light to the enclosed volume in the real-time viewer.
finishes["tt16-enclosed"] = ("0f1014", 0.285, 0.88)


def tt16_rolled(parent, first, last):
    s = skin()
    for i in range(first, last):
        z = round(i * 1.829, 3)
        high = round((i + 1) * 1.829, 3)
        ports = [(0, 8.277, 0.389, 0.304, False)] if i == 4 else ()
        closed = i in (4, 5, 6)
        pierced_course(
            s,
            ("tt14-cold", "test-alloy", "tt14-finish", "tt14-bright")[i % 4],
            z,
            high,
            ports,
            inner="tt16-enclosed" if closed else "tt14-inner",
        )
        if i:
            ring(s, "test-weld", 4.496, z, 0.015, 248)
            ring(s, "test-grey", 4.493, z - 0.016, 0.012, 244)
            ring(s, "tt16-enclosed" if closed else "tt16-spot", 4.482, z, 0.014, 192, 7)
        a = (0.241, 1.72, -0.901, 0.347, -0.532, 1.487, 0.622, -0.877, 0.273)[i]
        band(s, "test-weld", 4.503, z + 0.914, 1.825, 2, (a - 0.0019, a + 0.0019))
        for j in range(21):
            h = z + 0.046 + 0.086 * j
            for side in (-1, 1):
                bolt(s, "test-tack", a, 4.496, h, 0.013, 0.0095, side * 0.036, n=8)
    if first:
        turn(
            s,
            "tt16-load",
            [
                (4.496, 16.396),
                (4.591, 16.416),
                (4.613, 16.436),
                (4.604, 16.452),
                (4.583, 16.461),
                (4.325, 16.461),
                (4.307, 16.449),
                (4.307, 16.41),
                (4.476, 16.365),
            ],
            256,
        )
        ring(s, "tt16-spot", 4.592, 16.429, 0.016, 256)
        for k in range(96):
            a = tau * k / 96
            drum(s, "tt16-dull", 0.016, 16.458, 16.478, 8, radial(a, 4.351, 0))
    else:
        for z in (5.392, 6.145, 6.987, 7.214, 10.543, 12.635, 12.773):
            band(s, "test-grey", 4.502, z, 0.031, 256)
            ring(s, "test-weld", 4.492, z, 0.015, 249)
    wall = finish(s, "tt16-high-stock" if first else "tt16-barrel", parent)
    smooth_course(wall, s)


def tt16_folded(parent, high):
    # Two distinct courses of folded hat channels. Keep the drain at the toe open.
    group = node("tt16-upper-ribs" if high else "tt16-lower-ribs", parent)
    n = 96 if high else 240
    base, top = (12.674, 16.424) if high else (6.131, 6.993)
    w, r = (0.109, 0.104) if high else (0.052, 0.049)
    profile = [
        (-1, 0),
        (-0.751, 0),
        (-0.677, 0.048),
        (-0.619, 0.141),
        (-0.526, 0.796),
        (-0.464, 0.938),
        (-0.362, 0.986),
        (-0.274, 1),
    ]
    profile = profile + [(-x, y) for x, y in profile[::-1]]
    s = skin()
    for side in (1, -1):
        rows = []
        for h in (base, base + 0.151, base + 0.295, top - 0.099, top):
            row = []
            for x, u in profile:
                z = h + (u * (0.112 if high else 0.051) if h == base else 0)
                row.append(((w + side * 0.0017) * x, -4.503 - r * u - side * 0.0027, z))
            rows.append(row)
        loft(s, "test-rolled" if side == 1 else "test-weld", rows[::side], closed=False)
        if side == 1:
            lips = rows
        else:
            for edge in (0, -1):
                loft(s, "tt16-lip", [rows[edge], lips[edge]][:: 1 + 2 * edge], closed=False)
    for d in (-1, 1):
        for j in range(46 if high else 10):
            h = base + 0.031 + j * 0.081
            bolt(s, "test-weld", 0, 4.501, h, 0.011 if high else 0.007, 0.01, w * 0.856 * d, n=6)
    if high:
        plate(s, "tt16-spot", 0, 4.504, base - 0.008, 0.052, 0.181, 0.012, 0.004)
        plate(s, "tt16-lip", 0, 4.517, base + 0.016, 0.039, 0.164, 0.023, 0.006)
        for h in (base - 0.033, base + 0.075):
            bolt(s, "tt16-dull", 0, 4.523, h, 0.015, 0.019, n=8)
    ref = finish(s, "tt16-hat-1", group, az=pi / n)
    for j in range(1, n):
        a = tau * (j + 0.5) / n
        part = linked(ref, group, "tt16-hat-" + str(j + 1))
        part.rotation_euler.z = a
        if not high:
            # Trim the short local sections flush with the six flange seats.
            deg = (a * 180 / pi + 180) % 360 - 180
            lo, hi = base, top
            if any(abs(deg - v) < 2.49 for v in (-48, -38, 55.685, 61.77)):
                hi = 6.648
            if any(abs(deg - v) < 2.49 for v in (-46, -40)):
                lo = 6.337
            part.scale.z = (hi - lo) / (top - base)
            part.location.z = lo - base * part.scale.z


def tt16_witness(parent):
    lines = node("tt16-witness-lines", parent)
    s = skin()
    for d in (-1, 1):
        for lo, count in ((0.124, 71), (7.086, 67)):
            for j in range(count):
                h = lo + 0.084 * j
                key = "test-weld" if j % 4 else "test-grey"
                bolt(s, key, 0, 4.492, h, 0.012, 0.013, d * 0.091, 6)
        for h in (0.286, 2.091, 3.946, 4.875, 5.986, 7.516, 7.768, 9.842, 10.771, 11.565, 12.493):
            bolt(s, "tt16-spot", 0, 4.491, h, 0.021, 0.015, d * 0.096, 8)
    ref = finish(s, "tt16-line-4", lines, az=tau * 3.5 / 96)
    for i in range(4, 93):
        linked(ref, lines, "tt16-line-" + str(i + 1)).rotation_euler.z = tau * (i + 0.5) / 96
    s = skin()
    for z, high in ((0.095, 6.13), (7.096, 7.685), (8.923, 12.596)):
        for j in (-3, -2, -1, 0, 1, 2):
            skirt_row(s, tau * (j + 0.5) / 96, z, high - z, j)
    finish(s, "tt16-line-ends", lines)


def tt16_cap(parent, front):
    # Approximate recessed closures. The camera only sees the first few
    # centimetres beneath the open skirt, so keep obscured pipework out.
    head = node("tt16-head" if front else "tt16-aft", parent, (0, 0, 12.784 if front else 7.347))
    if not front:
        head.rotation_euler.x = pi
    s = skin()
    p = [
        (4.48, 0),
        (4.437, 0.314),
        (4.286, 0.694),
        (4.017, 1.054),
        (3.642, 1.393),
        (3.145, 1.681),
        (2.577, 1.958),
        (1.867, 2.163),
        (1.226, 2.281),
        (0.771, 2.319),
    ]
    if not front:
        p = [(r, h * 0.876) for r, h in p[:8]]
    # Offset in both radius and height to cover the rolled joint on the
    # nearly vertical shoulder, including the small beads along its edge.
    lining = [(0, p[-1][1] - 0.043)] + [(r - 0.038, h - 0.047) for r, h in p[::-1]] + [(4.478, -0.049)]
    turn(s, "tt16-enclosed", lining, 216)
    for i in range(len(p) - 1):
        turn(s, ("test-alloy", "tt14-cold", "tt14-bright")[i % 3], p[i : i + 2], 216)
    for i in (0, 3, 6, len(p) - 1):
        r, h = p[i]
        ring(s, "tt16-lip", r, h, 0.025, 232, 8)
        ring(s, "tt16-flash", r - 0.018, h + 0.016, 0.012, 224, 6)
    finish(s, "tt16-rolled-head", head)
    s = skin()
    for k in (-1, 1):
        tube(s, "test-weld", [radial(0.052 * k, r + 0.004, h + 0.004) for r, h in p[:4]], 0.012, 10)
    tube(s, "tt16-spot", [radial(0, r + 0.003, h + 0.005) for r, h in p[3:]], 0.008, 10)
    ref = finish(s, "tt16-gore-1", head)
    for j in range(1, 18):
        linked(ref, head, "tt16-gore-" + str(j + 1)).rotation_euler.z = tau * j / 18
    s = skin()
    r, h = p[-1]
    turn(
        s,
        "tt16-shackle",
        [
            (r + 0.084, h - 0.034),
            (r + 0.026, h + 0.013),
            (r, h + 0.034),
            (r - 0.033, h + 0.082),
            (r - 0.137, h + 0.088),
            (r - 0.181, h + 0.064),
        ],
        192,
    )
    drum(s, "tt16-lip", r - 0.123, h + 0.018, h + 0.07, 184, bevel=0.014)
    n = 36 if front else 72
    for j in range(n):
        drum(s, "titanium", 0.023, h + 0.072, h + 0.121, 6, radial(tau * j / n, r - 0.094, 0))
    if front:
        turn(
            s,
            "tt16-shackle",
            [
                (0.463, h + 0.067),
                (0.443, h + 0.089),
                (0.302, h + 0.172),
                (0.166, h + 0.226),
                (0.16, h + 0.32),
            ],
            96,
        )
        drum(s, "tt16-spot", 0.246, h + 0.292, h + 0.334, 80, bevel=0.009)
        drum(s, "test-rolled", 0.229, h + 0.326, h + 0.361, 80, bevel=0.009)
        for i in range(12):
            drum(s, "tt16-dull", 0.021, h + 0.351, h + 0.383, 6, radial(tau * i / 12, 0.186, 0))
    else:
        # Blank test plate with three closed pads. There are no engine bells.
        for i in range(3):
            a = i * tau / 3
            offset = radial(a, 0.871, h)
            drum(s, "tt16-spot", 0.54, 0.063, 0.105, 88, offset, 0.014)
            drum(s, "tt14-inner", 0.496, 0.102, 0.143, 88, offset, 0.013)
            ring(s, "tt16-load", 0.419, 0.143, 0.017, 76, 9, offset)
            for j in range(24):
                x, y, _ = radial(tau * j / 24, 0.465, 0)
                drum(s, "tt16-dull", 0.018, h + 0.131, h + 0.166, 7, (offset[0] + x, offset[1] + y, 0))
            for d in (-1, 1):
                plate(s, "tt16-load", a, 1.051, h + 0.102, 0.045, 0.084, 1.187, 0.008, d * 0.568)
    finish(s, "tt16-blank", head)


def ship_tank_sixteen(root):
    tank = node("tt16-tank", root)
    rig = node("test-stand", root)
    forward = node("tt16-forward", tank)
    tt16_rolled(tank, 0, 7)
    tt16_rolled(forward, 7, 9)
    tt16_witness(tank)
    tt16_folded(tank, False)
    tt16_folded(forward, True)
    skirt_internal(tank, 6.663, 96, foot=True)
    tt16_cap(forward, True)
    tt16_cap(tank, False)
    tt16_spreader(tank, rig)
    tt16_face(tank)
    tt16_valves(tank)
