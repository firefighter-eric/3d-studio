"""Flight 16 ground equipment. Lay out the visible tank banks in site metres,
not the earlier tall Starship-style tanks. The arrangement is photographic.
"""


def tf_long(root):
    field = node("tf-horizontal", root)
    main = node("tf-main-bank", field)
    side = node("tf-east-bank", field)
    out = node("tf-end-pair", field)
    shared = yard_horizontal(main)
    shared["part"] = "tf-jacket-01"
    shared.location = (-77.69, -19.729, 0.23)
    for j in range(1, 12):
        x = -77.69 + j * 7.516 + (2.783 if j >= 3 else 0)
        sb_link(shared, main, "tf-jacket", j + 1, (x, -19.729, 0.23))
    for j, x in enumerate([15.739, 22.044, 28.358, 34.688, 41.021, 47.34, 62.768, 72.297]):
        unit = sb_link(shared, side, "tf-jacket", 13 + j, (x, -18.636 + 0.64 * (j // 6), 0.23))
        unit.scale = (0.859 if j < 6 else 0.916, 0.926 if j < 6 else 1.042, 0.896)
    for j, x in enumerate((138.822, 148.189)):
        unit = sb_link(shared, out, "tf-jacket", 21 + j, (x, -8.394, 0.23))
        unit.scale = (1.194, 0.675, 1.147)
    # The strip between the banks is intentionally left open. It is not
    # possible to count the smaller pieces through the vent clouds.
    s = skin()
    for j in range(12):
        x = -77.69 + j * 7.516 + (2.783 if j >= 3 else 0)
        for i in range(2):
            y = 8.237 + i * 1.374
            px = x + (0.934 if i else -0.934)
            pipe(
                s,
                "yard-lid" if i else "sb-rail",
                [
                    (x, 6.214, 5.187),
                    (x, 7.351, 5.187),
                    (px, y, 3.594),
                    (px, 11.364, 3.578),
                    (px, 11.364, 2.599),
                ],
                0.246 if i else 0.145,
                10,
            )
            box(s, "sb-concrete", (px, y + 0.866, 0.736), (0.852, 0.925, 1.002))
            sb_line(s, "sb-rail", (px, y + 0.866, 1.176), (px, y + 0.866, 3.496), 0.206, 0.279, True)
        for k in (-1, 1):
            rod(s, "yard-band", (x + k * 2.782, 4.055, 0.724), (x + k * 2.782, 4.055, 7.298), 0.079, 8)
    finish(s, "tf-inboard-bends", root)


def tf_sheds(root):
    # Low open equipment skids in front of the west end, arranged in two
    # banks. Cooling fans and guard rings repeat along the top access walk.
    frames = node("tf-coolers", root)
    s = skin()
    for d in (-1, 1):
        for k in (-1, 1):
            x, y = d * 1.825, k * 5.21
            box(s, "sb-concrete", (x, y, 0.322), (0.934, 1.075, 0.641))
            sb_line(s, "sb-flange", (x, y, 0.589), (x, y, 6.772), 0.249, 0.317, True)
            sb_line(s, "sb-flange", (0, 0, 2.458), (x, y, 5.634), 0.141, 0.199)
            sb_line(s, "sb-primer", (x, y, 0.793), (x, 0, 5.611), 0.162, 0.187)
        for z in (1.118, 5.891, 6.678):
            sb_line(s, "sb-primer", (1.825 * d, -5.362, z), (1.825 * d, 5.362, z), 0.185, 0.213, True)
            sb_line(s, "sb-primer", (-2.002, 5.213 * d, z), (2.002, 5.213 * d, z), 0.187, 0.226)
        drum(s, "yard-black", 1.751, 6.09, 6.634, 32, (0, d * 2.641, 0))
        ring(s, "yard-iron", 1.747, 6.635, 0.053, 36, 7, (0, d * 2.641, 0))
        for j in range(8):
            a = j * pi / 4 + 0.081 * d
            x, y, _ = radial(a, 0.846, 0)
            box(s, "yard-grey", (x, y + d * 2.641, 6.761), (0.279, 1.407, 0.087), a + 0.139, 0.022, 0.182)
        for r in (0.65, 1.071, 1.514):
            ring(s, "sb-shoe", r, 6.912, 0.022, 32, 6, (0, d * 2.641, 0))
        drum(s, "yard-blush", 0.447, 6.768, 6.974, 18, (0, d * 2.641, 0))
        for j in range(11):
            x = d * 1.952
            sb_line(
                s, "yard-grey", (x, -4.857, 1.477 + j * 0.369), (x, 4.857, 1.477 + j * 0.369), 0.124, 0.192
            )
        for dz in (1.661, 3.16, 4.611):
            pipe(
                s,
                "sb-rail",
                [
                    (0.758 * d, -5.131, dz),
                    (0.758 * d, -6.252, dz),
                    (1.426 * d, -6.887, dz - 0.562),
                    (1.426 * d, -6.887, 0.239),
                ],
                0.146,
                9,
            )
    sb_guard(s, (-2.071, 5.427, 6.703), (2.071, 5.427, 6.703))
    sb_guard(s, (-2.071, -5.427, 6.703), (2.071, -5.427, 6.703))
    seq = 0
    for x, y, n in ((-150.618, 2.865, 10), (-154.235, -22.314, 9)):
        for i in range(n):
            at = (x + i * 4.411, y, 0.23)
            seq += 1
            if seq == 1:
                src = finish(s, "tf-exchanger-01", frames, at)
            else:
                sb_link(src, frames, "tf-exchanger", seq, at)
        line = skin()
        sb_walk(line, x + (n - 1) * 2.206, y + 6.545, 6.94, n * 4.41, 1.915, "rbl", False)
        sb_ladder(line, x - 1.328, y + 5.653, 0.245, 6.758, 0.581)
        for k in range(3):
            rod(
                line,
                "sb-rail" if k % 2 else "sb-shoe",
                (x - 1.897, y - 8.008, 1.911 + k * 0.942),
                (x + (n - 1) * 4.411 + 6.106, y - 8.008, 1.911 + k * 0.942),
                0.377,
                14,
            )
        finish(line, "tf-service-" + str(n), root)


def tf_cylinders(root):
    upright = node("tf-uprights", root)
    points = [
        (-91.07, 27.114, 0.23, 1),
        (-83.72, 27.114, 0.23, 0.852),
        (-72.52, 27.114, 0.23, 0.966),
        (-38.169, 26.916, 0.23, 0.733),
        (46.944, 29.21, 0.23, 0.847),
        (54.816, 29.21, 0.23, 0.654),
        (-102.801, -41.1, 0.23, 0.437),
        (-108.808, -41.1, 0.23, 0.437),
    ]
    for i, (x, y, z, h) in enumerate(points):
        if not i:
            src = yard_upright(upright)
            obj = src
            obj.location = (x, y, z)
        else:
            obj = sb_link(src, upright, "tf-tall", i + 1, (x, y, z), pi if y > 0 else 0)
        k = 1 if h > 0.9 else (0.796 if h > 0.56 else 0.622)
        obj.scale = (k, k, h)


def tf_rack(root):
    bays = node("tf-pipe-rack", root)
    gallery = yard_header(bays)
    for j in range(31):
        at = (-150 + j * 10, 14.771, 0.231)
        if j == 0:
            gallery.location = at
        else:
            sb_link(gallery, bays, "tf-rack", j + 1, at)
    # Returns, marking bands, open rack at right angles to the long gallery.
    for i in range(5):
        sb_link(gallery, bays, "tf-feed", i + 1, (-87.193, 7.144 - i * 10, 0.23), pi / 2)
    line = skin()
    for z, r, key in ((2.488, 0.394, "yard-band"), (5.016, 0.316, "yard-wrap"), (7.986, 0.261, "sb-rail")):
        for j in range(4):
            x = -88.824 + 1.092 * j
            pipe(line, key, [(x, 11.886, z), (x, 14.706, z), (x + 3.764, 14.706, z)], r, 14)
        for i in (7, 14, 26):
            x = i * 10 - 150
            for sign in (-1, 1):
                y = 14.771 + 1.639 * sign
                for k in range(3):
                    rod(
                        line,
                        "yard-sign" if k != 1 else "sb-red",
                        (x + k * 0.247, y, z),
                        (x + 0.12 + k * 0.247, y, z),
                        r + 0.039,
                        12,
                    )
    for d in (-1, 1):
        box(line, "sb-concrete", (155, d * 2.374 + 14.771, 0.646), (1.357, 1.489, 0.831))
        sb_line(
            line,
            "sb-flange",
            (155, d * 2.374 + 14.771, 1.1),
            (155, d * 2.374 + 14.771, 8.34),
            0.338,
            0.392,
            True,
        )
    for i in range(31):
        x = -145 + 10 * i
        box(line, "sb-flange", (x, 17.344, 8.409), (0.232, 1.535, 0.321), bevel=0.019)
    sb_walk(line, 0, 17.567, 8.753, 309.8, 1.018, "rbl", False)
    for x in (-153.121, -92.438, 38.711, 151.36):
        sb_ladder(line, x, 18.826, 0.297, 8.581)
    finish(line, "tf-overhead", root)


def tf_screen(parent):
    # Repeated shield panels and diffused, slightly worn concrete seams.
    s = skin()
    box(s, "sb-concrete", (0, 0, 0.617), (4.999, 1.77, 1.234), bevel=0.051)
    for x in (-1.248, 1.248):
        for j in range(4):
            box(
                s,
                "yard-mask" if j % 2 else "yard-black",
                (x, 0, 2.593 + j * 2.927),
                (2.463, 0.664, 2.912),
                bevel=0.028,
            )
        for k in range(8):
            for side in (-1, 1):
                for d in (-1, 1):
                    bolt(
                        s,
                        "yard-grey",
                        0 if side == 1 else pi,
                        0.313,
                        1.406 + k * 1.471,
                        0.044,
                        0.055,
                        x * side + d * 0.964,
                        7,
                    )
    for x in (-2.428, 0):
        box(s, "sb-shadow", (x, 0, 6.996), (0.153, 0.844, 11.954))
        for j in range(6):
            box(s, "yard-grey", (x, 0, 1.481 + 2.234 * j), (0.273, 0.858, 0.108))
    box(s, "sb-flange", (0, 0, 12.906), (5, 0.831, 0.133), bevel=0.024)
    return finish(s, "tf-panel", parent)


def tf_yard(root):
    s = skin()
    # Three platforms follow the staggered bank ends. Mark the access lane
    # on the road side, with interrupted paint where the pickups enter.
    for x, y, w, d in (
        (-36.25, -3.113, 249.418, 94.118),
        (98.744, 9.801, 20.46, 65.246),
        (135.648, 3.725, 53.286, 82.102),
    ):
        box(s, "yard-grit", (x, y, 0.093), (w, d, 0.186), bevel=0.036)
        for j in range(round(d / 6)):
            width = w - 0.263
            depth = d / round(d / 6)
            box(
                s,
                "yard-path" if j % 7 == 0 else "yard-tan",
                (x, y - d * 0.5 + (j + 0.5) * depth, 0.207),
                (width, depth - 0.048, 0.045),
            )
    for j in range(70):
        if j in (7, 14, 15, 16, 29, 33, 52, 55, 56):
            continue
        box(s, "yard-white", (-156.14 + j * 4.481, 39.541, 0.236), (2.193, 0.185, 0.014))
    box(s, "yard-path", (98.718, -30.206, 0.11), (20.712, 14.011, 0.22), bevel=0.063)
    for j in range(8):
        box(s, "sb-yellow", (91.519 + j * 1.447, -30.911, 0.235), (0.292, 8.31, 0.017), 0.269)
    finish(s, "tf-yard", root)
    walls = node("tf-walls", root, hideOnInspection=True)
    src = tf_screen(walls)
    n = 0
    for x, y, a, count in (
        (-157.768, -48.994, 0, 49),
        (-139.388, 42.328, 0, 45),
        (88.231, -46.499, pi / 2, 8),
        (90.779, -8.856, 0, 9),
        (154.454, -5.879, pi / 2, 3),
        (-159.388, -46.492, pi / 2, 11),
    ):
        for j in range(count):
            at = (x + 5 * j * cos(a), y + 5 * j * sin(a), 0.236)
            n += 1
            if n == 1:
                src.location = at
            else:
                sb_link(src, walls, "tf-panel", n, at, a)


def tf_auxiliaries(root):
    # Densely grouped equipment at the ends of the long banks. Different
    # placements share a single open frame with two radiused returns.
    group = node("tf-skids", root)
    s = skin()
    box(s, "sb-concrete", (0, 0, 0.206), (3.638, 7.893, 0.412), bevel=0.047)
    for d in (-1, 1):
        x = 1.396 * d
        for v in (-3.427, 0, 3.427):
            sb_line(s, "sb-flange", (x, v, 0.387), (x, v, 4.706), 0.159, 0.196, True)
            box(s, "sb-shoe", (x, v, 0.502), (0.577, 0.429, 0.194))
            sb_line(s, "sb-flange", (-1.491, v, 4.593), (1.491, v, 4.593), 0.151, 0.205, True)
        for z in (0.597, 2.467, 4.611):
            sb_line(s, "sb-flange", (x, -3.481, z), (x, 3.481, z), 0.129, 0.167)
        for k in (-1, 1):
            sb_line(s, "sb-primer", (x, k * 3.4, 0.739), (x, 0.026, 2.396), 0.079, 0.112)
        for i in range(2):
            z = 1.151 + i * 1.833
            x = d * 0.61
            pipe(
                s,
                "yard-lid" if i else "yard-grey",
                [
                    (x, -3.521, z + 0.822),
                    (x, -3.126, z),
                    (x, 1.177, z),
                    (x, 2.297, z + 0.266),
                    (x, 2.297, z + 0.877),
                ],
                0.196,
                12,
            )
            for q in (-2.453, -1.109, 0.343):
                rod(s, "sb-flange", (x, q, z), (x, q + 0.103, z), 0.286, 16)
            drum(s, "sb-shoe", 0.28, z - 0.124, z + 0.38, 16, (x, -1.776, 0))
            drum(s, "yard-sign" if i else "yard-blush", 0.093, z + 0.38, z + 0.57, 14, (x, -1.776, 0))
            ring(s, "yard-blush", 0.21, z + 0.558, 0.028, 16, 6, (x, -1.776, 0))
            for j in range(3):
                a = j * tau / 3
                rod(
                    s,
                    "yard-blush",
                    (x, -1.776, z + 0.558),
                    (x + 0.201 * cos(a), -1.776 + 0.201 * sin(a), z + 0.558),
                    0.021,
                    6,
                )
    for j in range(4):
        x = (j - 1.5) * 0.652
        rod(s, "yard-seam", (x, -3.483, 4.846), (x, 3.483, 4.846), 0.146, 12)
        for y in (-3.329, 3.329):
            rod(s, "yard-band", (x, y - 0.047, 4.846), (x, y + 0.047, 4.846), 0.202, 12)
    idx = 0
    for x, y, n, az in (
        (-106.115, 0.347, 4, 0),
        (-106.115, -11.894, 4, 0),
        (-106.115, -25.83, 4, 0),
        (18.189, 26.153, 6, 0),
        (-64.252, 27.175, 4, 0),
        (91.2, 24.45, 5, 0),
        (-142.424, 29.766, 5, 0),
    ):
        for j in range(n):
            at = (x + 4.37 * j, y, 0.231)
            idx += 1
            if idx == 1:
                src = finish(s, "tf-skid-01", group, at)
            else:
                sb_link(src, group, "tf-skid", idx, at, az)
    annex = node("tf-annex", root)
    s = skin()
    box(s, "yard-grey", (0, 0, 1.544), (3.024, 10.655, 3.088), bevel=0.058)
    box(s, "yard-wrap", (0, 0, 3.122), (3.163, 10.887, 0.137), bevel=0.025)
    for d in (-1, 1):
        for j in range(30):
            box(s, "yard-seam", (d * 1.529, (j - 14.5) * 0.348, 1.63), (0.058, 0.146, 2.726))
        for j in range(12):
            box(s, "yard-shell", (0, d * (j + 0.5) * 0.422, 3.209), (2.97, 0.061, 0.044))
        box(s, "yard-lid", (d * 0.72, -5.341, 1.486), (1.329, 0.093, 2.884), bevel=0.016)
        for k in (0.356, 1.14):
            rod(s, "sb-flange", (d * k, -5.426, 0.226), (d * k, -5.426, 2.826), 0.033, 7)
    for i, (x, y, a) in enumerate(
        (
            (114, -2, pi / 2),
            (114, 3, pi / 2),
            (131, -32, 0),
            (135, -32, 0),
            (143.501, -32, 0),
            (71, 29, 0),
            (76, 29, 0),
            (-151, 31, 0),
        )
    ):
        if i == 0:
            src = finish(s, "tf-case-01", annex, (x, y, 0.238), a)
        else:
            sb_link(src, annex, "tf-case", i + 1, (x, y, 0.238), a)
    s = skin()
    for x in (52.453, 57.21, 90.423, 95.408, 100.27, 104.644, 122.103):
        for y in (-41.12, -1.033) if x < 60 else (1.54, 6.186):
            box(s, "sb-base", (x, y, 0.625), (2.957, 1.221, 0.799), bevel=0.055)
            sb_bolts(s, (x - 1.163, y, 1.022), (x + 1.163, y, 1.022), 5, 0.045, 0.065)
    for x in (-77.33, -58.57, -19.222, 64.21, 82.21, 130.491):
        for y in (-44.761, 36.171):
            if y < 0 and x < 68:
                continue
            if y < 0 and x > 89:
                continue
            drum(s, "sb-concrete", 0.471, 0.239, 0.974, 12, (x, y, 0))
            rod(s, "sb-rail", (x, y, 0.916), (x, y, 12.943), (0.126, 0.071), 10)
            for d in (-1, 1):
                sb_line(s, "sb-rail", (x, y, 12.604), (x + d * 1.111, y, 12.761), 0.064, 0.064)
                box(s, "sb-shoe", (x + d * 0.973, y, 12.744), (0.62, 0.497, 0.193), bevel=0.039)
                box(s, "yard-white", (x + d * 0.973, y, 12.639), (0.591, 0.471, 0.031))
    finish(s, "tf-service-yard", root)


def tank_farm(root):
    tf_long(root)
    tf_sheds(root)
    tf_cylinders(root)
    tf_rack(root)
    tf_yard(root)
    tf_auxiliaries(root)
