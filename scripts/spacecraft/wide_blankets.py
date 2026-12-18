"""Illustrative twin folded blankets for the large 2022 Gen2 study.
The filing specifies 20.2 x 6.36 m per wing. The forty creases and linkage
are a gallery reconstruction and do not prescribe a deployment sequence.
"""


def wide_leaf(parent):
    s = skin()
    # All leaves reference one mesh, including the individual blue plates.
    box(s, "wing-web", (0, 0, 0), (0.5034, 6.36, 0.00118), bevel=0.00022)
    box(s, "large-back", (0, 0, -0.00053), (0.5011, 6.355, 0.00048))
    for i in range(4):
        x = (i - 1.5) * 0.1225
        for j in range(40):
            y = (j - 19.5) * 0.1585
            tone = ("cell-glass", "cell-indigo", "wide-crystal", "cell-cobalt")[(i + j * 5 + i * j) % 4]
            a, b = 0.0601, 0.0783
            corners = [
                (-a + 0.008, -b),
                (a - 0.008, -b),
                (a, -b + 0.008),
                (a, b - 0.008),
                (a - 0.008, b),
                (-a + 0.008, b),
                (-a, b - 0.008),
                (-a, -b + 0.008),
            ]
            loft(
                s,
                tone,
                [[(x + u, y + v, z) for u, v in corners] for z in (0.00055, 0.00091)],
                smooth=False,
                caps=True,
            )
            for d in (-1, 0, 1):
                xx = x + d * 0.038
                box(s, "contact", (xx, y, 0.00097), (0.00072, 0.155, 0.00015))
                for k in (-1, 1):
                    box(s, "silver-fibre", (xx, y + k * 0.0756, 0.00106), (0.0014, 0.004, 0.00011))
                if j:
                    box(s, "wide-edge", (xx, y - 0.079, 0.00105), (0.0011, 0.0056, 0.00013))
    for d in (-1, 1):
        box(s, "wide-edge", (d * 0.248, 0, 0), (0.0068, 6.355, 0.00185))
        box(s, "silver-fibre", (d * 0.25, 0, 0.00091), (0.002, 6.352, 0.00026))
        box(s, "silver-fibre", (0, d * 3.175, 0.00064), (0.503, 0.005, 0.00028))
        for i in range(20):
            y = (i - 9.5) * 0.317
            box(s, "contact", (d * 0.251, y, -0.00024), (0.00298, 0.151, 0.00145))
            for k in (-1, 1):
                box(s, "thermal-tape", (d * 0.247, y + k * 0.056, 0.00093), (0.004, 0.021, 0.00019))
    for i in range(9):
        y = (i - 4) * 0.634
        box(s, "wide-edge", (0, y, -0.00079), (0.496, 0.0027, 0.00031))
    return finish(s, "wide-leaf", parent, cells=160, spreadYaw=0, spreadZ=-0.007)


def leaf_bracket(base, d):
    # Both spars are one metre between bearings. Pivot offsets and deployed
    # angles are for the two illustrated states, in local wing coordinates.
    a, b = 1.4505064444, 0.219
    inner = node("inner-arm", base, (1.017, d * 0.039, -0.007), d * a, spreadYaw=d * b)
    outer = node("outer-arm", inner, (1, 0, 0), -2 * d * a, spreadYaw=-2 * d * b)
    for j, p in enumerate((inner, outer)):
        s = skin()
        z = 0.017 if j else -0.017
        box(s, "rail-centre", (0.5, 0, z), (0.971, 0.017, 0.015), bevel=0.003)
        for side in (-1, 1):
            box(s, "wide-edge", (0.5, 0, z + side * 0.006), (0.967, 0.027, 0.0039), bevel=0.001)
            for k in range(22):
                x = 0.057 + k * 0.042
                rod(
                    s,
                    "brushed-aluminium",
                    (x, -0.011, z + side * 0.006),
                    (x, 0.011, z + side * 0.006),
                    0.002,
                    8,
                )
        for x in (0, 1):
            drum(s, "wide-carbon", 0.028, z - 0.011, z + 0.011, 44, (x, 0, 0), 0.002)
            drum(s, "silver-fibre", 0.019, z - 0.012, z + 0.012, 32, (x, 0, 0), 0.002)
            drum(s, "black-grip", 0.011, z - 0.014, z + 0.014, 6, (x, 0, 0))
        drum(s, "titanium", 0.009, -0.027, 0.027, 22, (1 - j, 0, 0))
        for k in range(12):
            box(s, "wide-carbon", (0.047 + k * 0.082, 0, z), (0.011, 0.03, 0.019), bevel=0.0013)
        finish(s, "webbed-arm", p)


def wide_arrays(frame):
    for d in (-1, 1):
        side = node("large-port" if d < 0 else "large-starboard", frame, (0, 0, 0), pi if d < 0 else 0)
        sheet = node("north-blanket" if d < 0 else "south-blanket", side)
        reach = 1.017 + 2 * cos(0.219)
        for i in range(40):
            if d < 0 and not i:
                part = wide_leaf(sheet)
                master = part
            else:
                part = linked(master, sheet, "wide-leaf-" + str(i + 1))
            part.location = (0.7075, 0, -0.078 + 0.00308 * i)
            part.rotation_euler.y = pi if (i % 2 == 0) else 0
            part["spreadX"] = reach + 0.02902 + 0.505 * (i + 0.5)
        for v in (-1, 1):
            leaf_bracket(side, v)
        s = skin()
        box(s, "rail-centre", (0, 0, -0.007), (0.03, 6.36, 0.037), bevel=0.004)
        box(s, "contact", (0.0219, 0, -0.007), (0.0142, 6.359, 0.006), bevel=0.001)
        for j in range(21):
            y = (j - 10) * 0.315
            box(s, "titanium", (0, y, -0.007), (0.032, 0.081, 0.041), bevel=0.003)
            for k in (-1, 1):
                drum(s, "black-grip", 0.0058, 0.012, 0.017, 18, (0, y + 0.029 * k, 0))
        for k in (-1, 1):
            drum(s, "wide-carbon", 0.029, -0.04, 0.024, 36, (0, k * 0.039, 0), 0.003)
            drum(s, "steel", 0.015, -0.043, 0.028, 28, (0, k * 0.039, 0))
            drum(s, "black-grip", 0.009, 0.027, 0.029, 6, (0, k * 0.039, 0))
        finish(s, "array-beam", side, (1.257, 0, 0), spreadX=reach)


def full_gen_two(root):
    frame = node("large-gen-two", root, (0, 0, 3.56))
    frame.rotation_euler.x = pi / 2
    wide_tray(frame)
    carrier_covers(frame)
    wide_spine(frame)
    wide_brackets(frame)
    wide_arrays(frame)
