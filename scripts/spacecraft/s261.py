"""Ship 26.1, shown before the bottom section was removed for the vented ring test."""

TT13_CUT = 2.865


def tt13_head(body, top):
    # Faceted shoulders and a shallow crown used on contemporary sections.
    # The centre plates and their small fittings are a visual approximation.
    name = "tt13-forward" if top else "tt13-aft"
    anchor = 10.995 if top else 7.242
    part = node(name, body, (0, 0, anchor))
    if not top:
        part.rotation_euler.x = pi
    s = skin()
    p = [
        (4.476, 0),
        (4.456, 0.222),
        (4.352, 0.564),
        (4.196, 0.846),
        (3.914, 1.172),
        (3.562, 1.435),
        (3.033, 1.771),
        (2.598, 2.009),
        (2.057, 2.254),
        (1.711, 2.359),
        (1.084, 2.452),
        (0.704, 2.487),
    ]
    if not top:
        p = [(r, h * 0.843) for r, h in p[:9]] + [(1.953, 1.916)]
    for j in (0, 4, 8):
        turn(s, "test-alloy" if j != 4 else "tt14-cold", p[j : j + 5], 208)
        r, h = p[j]
        ring(s, "skirt-heat", r - 0.006, h, 0.022, 208, 7)
        ring(s, "skirt-stamp", r - 0.007, h + 0.015, 0.013, 208, 6)
    for r, h in (p[5], p[-1]):
        ring(s, "tt13-witness", r, h, 0.024, 192, 7)
    finish(s, name + "-bell", part)
    s = skin()
    for first, last, count in ((0, 5, 24), (5, 8, 12), (8, len(p) - 1, 12)):
        for i in range(count // 12):
            angle = (i + 0.5 if first != 5 else 0) * tau / count
            tube(
                s,
                "test-weld",
                [radial(angle, r + 0.003, h + 0.004) for r, h in p[first : last + 1]],
                0.011,
                8,
            )
    seam = finish(s, name + "-seams-1", part)
    for j in range(1, 12):
        linked(seam, part, name + "-seams-" + str(j + 1)).rotation_euler.z = tau * j / 12
    s = skin()
    r, h = p[-1]
    turn(
        s,
        "skirt-heat",
        [(r + 0.014, h - 0.017), (r, h + 0.055), (r - 0.143, h + 0.072), (r - 0.194, h + 0.048)],
        160,
    )
    drum(s, "skirt-tube", r - 0.123, h - 0.027, h + 0.071, 164, bevel=0.017)
    for i in range(36 if top else 72):
        a = tau * i / (36 if top else 72)
        drum(s, "titanium", 0.023, h + 0.048, h + 0.095, 7, radial(a, r - 0.081, 0))
    if top:
        turn(
            s,
            "skirt-stamp",
            [(0.484, h + 0.058), (0.351, h + 0.102), (0.185, h + 0.178), (0.158, h + 0.384)],
            80,
        )
        drum(s, "skirt-tube", 0.224, h + 0.36, h + 0.443, 72, bevel=0.009)
        drum(s, "tt13-gasket", 0.133, h + 0.431, h + 0.45, 60, bevel=0.006)
        for i in range(12):
            drum(s, "titanium", 0.017, h + 0.393, h + 0.47, 6, radial(i * pi / 6, 0.186, 0))
    else:
        # Recessed blank seats in the approximate underside plate.
        drum(s, "skirt-latch", 1.224, h + 0.056, h + 0.107, 144, bevel=0.016)
        drum(s, "test-grey", 1.166, h + 0.089, h + 0.121, 136, bevel=0.008)
        for j in range(3):
            a = j * tau / 3
            pt = radial(a, 0.603, h + 0.108)
            ring(s, "steel", 0.395, 0, 0.025, 64, 9, pt)
            drum(s, "skirt-latch", 0.352, 0.005, 0.035, 64, pt, 0.006)
            drum(s, "tt14-inner", 0.28, 0.032, 0.066, 64, pt, 0.01)
            for k in range(24):
                x, y = radial(tau * k / 24, 0.392, 0)[:2]
                drum(s, "titanium", 0.016, 0.015, 0.053, 7, (pt[0] + x, pt[1] + y, pt[2]))
        for k in range(36):
            a = tau * k / 36
            plate(s, "test-weld", a, 1.496, h + 0.076, 0.088, 0.052, 0.481, 0.011)
            for r0 in (1.372, 1.674):
                drum(s, "skirt-latch", 0.033, h + 0.086, h + 0.119, 7, radial(a, r0, 0))
    finish(s, name + "-blank", part)


def tt13_marks(parent, lower):
    s = skin()
    if lower:
        skirt_row(s, 0, 0.035, TT13_CUT - 0.067)
    else:
        skirt_row(s, 0, TT13_CUT + 0.03, 4.389)
    for level in (1.829,) if lower else (3.658, 5.487, 6.872, 7.3):
        for dz in (-0.054, 0.049):
            for k in range(6):
                x = (k - 2.5) * 0.046
                bolt(s, "skirt-heat", 0, 4.493, level + dz, 0.014, 0.018, x, 7)
                plate(s, "tt13-witness", 0, 4.506, level + dz * 0.683, 0.026, 0.032, 0.011, 0.003, x)
    if not lower:
        for j in range(9):
            for d in (-1, 1):
                bolt(s, "test-tack", 0, 4.493, 6.304 + 0.061 * j, 0.018, 0.017, d * 0.063, n=8)
    for j in range(3 if lower else 5):
        level = (0.71 if lower else 3.064) + j * 0.852
        for x in (-0.045, 0, 0.045):
            bolt(s, "test-weld", 0, 4.493, level + abs(x) * 0.641, 0.016, 0.017, x, 7)
    n = 96
    group = node("tt13-low-spots" if lower else "tt13-high-spots", parent)
    sample = finish(s, "tt13-spot-row-1", group, az=pi / n if lower else 3 * pi / n)
    for i in range(1, n):
        # Leave the rectangular polished patches around the three holes clear.
        if not lower and i in (1, 18, 19, 90, 91, 95):
            continue
        linked(sample, group, "tt13-spot-row-" + str(i + 1)).rotation_euler.z = tau * (i + 0.5) / n


def tt13_stock(parent, lower):
    s = skin()
    seam = TT13_CUT + 0.004
    if lower:
        stations = [0, 1.829, TT13_CUT]
        edges = [(0, -1), (TT13_CUT, 1)]
        welds = (0.055, 1.832)
    else:
        stations = [seam, 3.658, 5.487, 7.316, 9.145, 10.974, 12.803, 14.632]
        edges = [(seam, -1), (14.632, 1)]
        welds = (6.291, 6.867, 7.29, 7.336, 10.991)
    for i, hi in enumerate(stations[1:]):
        lo = stations[i]
        ports = []
        if hi == 5.487:
            ports = [
                (deg * pi / 180, h, 0.071, 0.079, False)
                for deg, h in ((-18.75, 5.061), (0, 5.279), (71.25, 4.742))
            ]
        pierced_course(
            s, ("tt14-cold", "tt14-finish", "tt14-bright")[i % 3], lo, hi, ports, polished_patches=False
        )
        if i:
            ring(s, "test-weld", 4.493, lo, 0.015, 232)
            ring(s, "test-alloy", 4.496, lo - 0.018, 0.009, 232)
        a = (-0.766, -0.246, 2.517)[i % 3]
        band(s, "test-weld", 4.503, (lo + hi) / 2, hi - lo, 2, (a - 0.0017, a + 0.0017))
        for j in range(int((hi - lo) * 13)):
            for sign in (-1, 1):
                plate(
                    s,
                    "skirt-heat",
                    a,
                    4.505,
                    lo + 0.037 + 0.075 * j,
                    0.061,
                    0.033,
                    0.016,
                    0.004,
                    0.054 * sign,
                )
    for h, d in edges:
        turn(s, "test-alloy", [(4.494, h), (4.476, h)][::d], 320, smooth=False)
    for h in welds:
        band(s, "test-grey", 4.504, h, 0.034, 256)
        ring(s, "skirt-heat", 4.496, h, 0.016, 256)
    panel = finish(s, "tt13-skirt-sheet" if lower else "tt13-barrel", parent)
    smooth_course(panel, s)
    tt13_marks(parent, lower)
    if lower:
        skirt_internal(parent, TT13_CUT, 96, foot=True)
    else:
        ribs = skirt_internal(parent, 4.244, 96, start=seam)
        # Adjacent channels must clear both edges of the 3 openings, even
        # when looking straight through the apertures from the outside.
        for rib in ribs.children:
            if rib["part"] in (
                "skirt-rib-1",
                "skirt-rib-96",
                "skirt-rib-19",
                "skirt-rib-20",
                "skirt-rib-91",
                "skirt-rib-92",
            ):
                rib.scale.x = 0.52
        edome_ribs(parent, "tt13-upper", 11.119, 3.464, 96, pi / 96)
        s = skin()
        turn(
            s,
            "tt13-oxide",
            [
                (4.513, 14.535),
                (4.602, 14.571),
                (4.601, 14.62),
                (4.588, 14.632),
                (4.41, 14.632),
                (4.41, 14.589),
                (4.472, 14.566),
            ],
            240,
        )
        for j in range(48):
            a = tau * j / 48
            plate(s, "skirt-stamp", a, 4.525, 14.536, 0.108, 0.047, 0.08, 0.009)
            bolt(s, "skirt-latch", a, 4.555, 14.547, 0.021, 0.04, n=8)
        for h in (10.596, 12.617):
            plate(s, "test-tack", 0.043, 4.594 if h > 11 else 4.505, h, 0.513, 0.049, 0.016, 0.008)
        finish(s, "tt13-rim", parent)


def test_tank_13(root):
    body = node("tt13-tank", root)
    skirt = node("tt13-skirt", root)
    tt13_stock(skirt, True)
    tt13_stock(body, False)
    tt13_head(body, True)
    tt13_head(body, False)
    tt13_ports(body, skirt)
    tt13_elbow(body)
