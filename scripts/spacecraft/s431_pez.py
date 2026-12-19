"""Open payload slot and an illustrative lower handling frame on S43.1."""


def s43_slot(parent):
    # Both edges are measured on the rolled wall. Cut a true slot with a
    # radiused return, including a second, slightly smaller inside shell.
    s = skin()
    z = 9.414
    half = 4.031
    end = 5.072

    def rail(r, h, square=False):
        row = []
        for side in (1, -1):
            for x in circle(-half, half, 96)[:-1]:
                row.append(radial(side * x / 4.5, r, z - side * h))
            for t in circle(-pi / 2, pi / 2, 40)[:-1]:
                c = cos(t)
                y = sin(t)
                if square:
                    scale = max(c, abs(y))
                    c /= scale
                    y /= scale
                x = half + c * ((end - half) if square else h)
                row.append(radial(side * x / 4.5, r, z + side * h * y))
        return row

    for sign, r, key in ((1, 4.5, "tt14-cold"), (-1, 4.476, "tt14-inner")):
        start = len(s["v"])
        turn(s, key, [(r, 8.816), (r, 10.012)][::sign], 221, arc=(end / 4.5, tau - end / 4.5))
        loft(s, key, [rail(r, 0.598, True), rail(r, 0.525), rail(r, 0.417)][::sign])
        s.setdefault("cylinder", []).append((start, len(s["v"]), sign))
    loft(s, "s431-rim", [rail(4.497, 0.563), rail(4.515, 0.553), rail(4.523, 0.453), rail(4.519, 0.423)])
    loft(s, "s431-root", [rail(4.516, 0.451), rail(4.53, 0.445), rail(4.531, 0.419)])
    loft(
        s,
        "b18-side",
        [rail(4.532, 0.419), rail(4.518, 0.412), rail(4.473, 0.412), rail(4.388, 0.427), rail(4.372, 0.473)],
    )
    loft(s, "tt14-inner", [rail(4.373, 0.462), rail(4.386, 0.485), rail(4.478, 0.475)])
    for d in (-1, 1):
        for i in range(26):
            t = pi * (i + 0.5) / 26 - pi / 2
            bolt(
                s,
                "s431-root",
                d * (half + 0.491 * cos(t)) / 4.5,
                4.52,
                z + d * 0.491 * sin(t),
                0.017,
                0.015,
                n=10,
            )
    obj = finish(s, "s431-slot", parent)
    smooth_course(obj, s)
    s = skin()
    for j in range(10):
        a = (j + 0.5) * 0.01119
        for t in (-1, 1):
            for dy in (0.485, 0.542):
                bolt(s, "b18-weld", a, 4.517, z + t * dy, 0.0115, 0.015, n=7)
    group = node("s431-slot-welds", parent)
    piece = finish(s, "s431-slot-row-1", group, az=-0.8952)
    for j in range(1, 16):
        linked(piece, group, "s431-slot-row-" + str(j + 1)).rotation_euler.z = (j - 8) * 0.1119


def s43_roller(parent):
    s = skin()
    axle(s, 0, 0, 0, 0.554, 0.038)
    for radius, w, key in (
        (0.067, 0.238, "titanium"),
        (0.074, 0.214, "s431-plate"),
        (0.079, 0.121, "carbon-satin"),
    ):
        rod(s, key, (-w, 0, 0), (w, 0, 0), radius, 36)
    for d in (-1, 1):
        for r, x1, x2, k in (
            (0.083, 0.219, 0.237, "tt14-hem"),
            (0.092, 0.232, 0.244, "engine-alloy"),
            (0.056, 0.25, 0.274, "b18-weld"),
        ):
            rod(s, k, (x1 * d, 0, 0), (x2 * d, 0, 0), r, 34)
        box(s, "s431-plate", (d * 0.288, 0, -0.069), (0.036, 0.119, 0.214), bevel=0.011)
        bolt(s, "steel", 0, 0.057, -0.111, 0.017, 0.016, d * 0.288)
    linked_set = node("s431-rollers", parent)
    first = finish(s, "s431-roller-1", linked_set)
    for i in range(28):
        roller = first if not i else linked(first, linked_set, "s431-roller-" + str(i + 1))
        roller.location = (2.384 * (1 if i < 14 else -1), ((i % 14) - 6.5) * 0.22, 9.041)


def s43_handling(parent):
    # Only the exposed base and outlines are visible in the assembly footage.
    # The four uprights and bearing tracks are informed by the earlier PEZ rig.
    guide = node("s431-pez", parent)
    s = skin()
    for y in (-1.465, 1.465):
        for z in (4.763, 5.215, 8.348, 8.906, 12.856):
            box(s, "s431-plate", (0, y, z), (6.791, 0.134, 0.126), bevel=0.011)
        for z, h in ((4.763, 0.452), (8.348, 0.558)):
            for i in range(14):
                j = (i - 6.5) * 0.474
                brace(
                    s,
                    "engine-alloy",
                    (j - 0.241, y, z + (0.032 if i % 2 else h - 0.032)),
                    (j + 0.241, y, z + (h - 0.032 if i % 2 else 0.032)),
                    0.059,
                    0.056,
                    b=0.004,
                )
                if i % 2:
                    for d in (-1, 1):
                        plate(
                            s,
                            "b18-stamp",
                            0,
                            -y + 0.078,
                            z + (0.033 if d < 0 else h - 0.033),
                            0.151,
                            0.108,
                            0.022,
                            0.007,
                            j + 0.224 * d,
                        )
        for x in (-3.34, 3.34):
            box(s, "s431-shade", (x, y, 8.84), (0.147, 0.178, 8.146), bevel=0.009)
            box(s, "tt14-hem", (0.978 * x, y, 9.114), (0.039, 0.07, 7.454), bevel=0.006)
            for z in (5.285, 7.041, 8.237, 9.663, 11.713, 12.761):
                box(s, "s431-rim", (x, y, z), (0.185, 0.204, 0.127), bevel=0.016)
                for t in (-1, 1):
                    bolt(s, "b18-side", 0, -y + 0.097, z, 0.019, 0.031, x + t * 0.048)
    finish(s, "s431-spreader", guide)
    s = skin()
    for z in (4.767, 5.219, 8.346, 8.906, 11.77, 12.854):
        box(s, "s431-plate", (3.355, 0, z), (0.128, 3.065, 0.135), bevel=0.013)
    for i in range(4):
        z = 5.253 + 1.858 * i
        for j in (-1, 1):
            brace(
                s,
                "engine-alloy",
                (3.358 + j * 0.031, -1.452 * j, z),
                (3.358 + j * 0.031, 1.452 * j, z + 1.818),
                0.067,
                0.058,
            )
            box(s, "s431-plate", (3.356, j * 1.438, z + 0.857), (0.181, 0.262, 0.235), bevel=0.012)
    for y in (-1.468, 1.468):
        box(s, "s431-shade", (3.711, y, 4.931), (1.041, 0.239, 0.294), bevel=0.017)
        box(s, "s431-plate", (4.114, y, 4.917), (0.211, 0.395, 0.512), bevel=0.013)
        brace(s, "engine-alloy", (3.318, y, 5.774), (4.116, y, 4.919), 0.082, 0.104)
    for dx in (-0.281, 0.281):
        box(s, "s431-plate", (2.384 + dx, 0, 8.887), (0.063, 3.094, 0.139), bevel=0.008)
    box(s, "s431-rim", (2.384, 1.512, 8.879), (0.803, 0.263, 0.178), bevel=0.019)
    for dx in (-0.275, 0.275):
        bolt(s, "s431-plate", pi, 1.587, 8.886, 0.082, 0.171, -2.384 + dx, n=32)
    part = finish(s, "s431-outer-rail-1", guide)
    linked(part, guide, "s431-outer-rail-2").rotation_euler.z = pi
    s43_roller(guide)
