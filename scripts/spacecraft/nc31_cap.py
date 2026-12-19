"""NC31's fitted dark test cap, including the opening and its clipped corner patch."""

finishes.update(
    {
        "nc31-graphite": ("363538", 0.419, 0.541),
        "nc31-doubler": ("39383e", 0.488, 0.479),
        "nc31-lip": ("4d4a4b", 0.609, 0.462),
        "nc31-ring": ("493531", 0.621, 0.531),
        "nc31-grey": ("676a6d", 0.699, 0.441),
        "nc31-weld": ("937e6d", 0.761, 0.473),
        "nc31-inside": ("141519", 0.472, 0.879),
        "nc31-eye": ("373431", 0.591, 0.482),
    }
)

NC31_EDGE = 13.788
NC31_SLOT = 14.581
NC31_AZ = pi / 2


def nc31_tip(z):
    return 1.384 - 0.584 * (z - NC31_EDGE)


def nc31_cap(hull):
    s = skin()
    a = NC31_AZ
    z = NC31_SLOT
    low, high = 13.812, 15.133
    half = 0.823
    n = 128

    # A circular punch on the unrolled cone. Measuring the width at each
    # height rather than in degrees makes the aperture follow the stock.
    def shape(radius, d=0, style="round"):
        points = []
        for t in circle(-pi / 4, 7 * pi / 4, n)[:-1]:
            co = cos(t)
            si = sin(t)
            k = max(abs(co), abs(si))
            if style == "square":
                h = (high + low) * 0.5 + si / k * (high - low) * 0.5
                theta = half * co / k
            elif style == "plate":
                v = si / k
                u = co / k
                u *= min(1, (1.836 - abs(v) * 0.947) / max(0.1, abs(u)))
                h = 14.588 + 0.516 * v
                theta = (0.542 + 0.061 * v) * u
            else:
                h = z + 0.868 * radius * si
                theta = radius * co / nc31_tip(h)
            points.append(radial(a + theta, nc31_tip(h) + d, h))
        return points

    for sign, d, key in ((1, 0, "nc31-graphite"), (-1, -0.041, "nc31-inside")):
        start = len(s["v"])
        turn(
            s,
            key,
            [(nc31_tip(h) + d, h) for h in circle(low, high, 20)[::sign]],
            179,
            arc=(a + half, a + tau - half),
        )
        root = shape(0.276, d)
        paths = []
        for j in range(18):
            path = []
            for p, q in zip(shape(0, d, "square"), root):
                x, y, h = Vector(p).lerp(Vector(q), j / 18)
                k = (nc31_tip(h) + d) / sqrt(x * x + y * y)
                path.append((x * k, y * k, h))
            paths.append(path)
        loft(s, key, (paths + [root])[::sign])
        s.setdefault("cap", []).append((start, len(s["v"]), sign))
    # The small rim is blackened on the inboard side.
    loft(
        s,
        "nc31-eye",
        [
            shape(0.283, 0.016),
            shape(0.271, 0.01),
            shape(0.268, -0.013),
            shape(0.269, -0.04),
            shape(0.274, -0.089),
            shape(0.291, -0.102),
        ],
    )
    loft(s, "nc31-lip", [shape(0.291, -0.102), shape(0.302, -0.099), shape(0.291, -0.041)])
    # Thin doubler laid on the same sloping surface, with its own return.
    start = len(s["v"])
    paths = [shape(0, -0.003, "plate")]
    outer = shape(0, 0.013, "plate")
    rim = shape(0.279, 0.014)
    for j in range(11):
        path = []
        for p, q in zip(outer, rim):
            x, y, h = Vector(p).lerp(Vector(q), j / 11)
            k = (nc31_tip(h) + 0.014) / sqrt(x * x + y * y)
            path.append((x * k, y * k, h))
        paths.append(path)
    loft(s, "nc31-doubler", paths + [rim])
    s["cap"].append((start, len(s["v"]), 1))
    obj = finish(s, "nc31-cap", hull)
    normals = [(0, 0, 0)] * len(s["v"])
    for start, end, sign in s["cap"]:
        for i in range(start, end):
            x, y, h = s["v"][i]
            norm = sign / sqrt(1 + 0.584**2)
            r = sqrt(x * x + y * y)
            normals[i] = (x * norm / r, y * norm / r, 0.584 * norm)
    obj.data.normals_split_custom_set_from_vertices(normals)


def nc31_crown(hull):
    s = skin()
    turn(
        s,
        "nc31-ring",
        [
            (1.339, 13.744),
            (1.47, 13.745),
            (1.488, 13.758),
            (1.488, 13.831),
            (1.476, 13.847),
            (1.331, 13.847),
            (1.328, 13.799),
            (1.339, 13.744),
        ],
        207,
        smooth=False,
    )
    ring(s, "nc31-eye", 1.419, 13.741, 0.018, 184)
    ring(s, "nc31-grey", 1.35, 13.849, 0.014, 184)
    turn(
        s,
        "nc31-lip",
        [
            (0.553, 15.087),
            (0.627, 15.096),
            (0.644, 15.108),
            (0.644, 15.201),
            (0.635, 15.211),
            (0.589, 15.211),
            (0.582, 15.188),
            (0.566, 15.131),
        ],
        152,
    )
    drum(s, "nc31-eye", 0.61, 15.132, 15.219, 144, bevel=0.016)
    drum(s, "nc31-lip", 0.114, 15.198, 15.238, 56, bevel=0.014)
    drum(s, "nc31-eye", 0.032, 15.224, 15.31, 12, bevel=0.004)
    for j in range(6):
        a = NC31_AZ + (j + 0.5) * pi / 3
        # Leave the instrument panel clear between the two nearest seams.
        if j in (0, 5):
            continue
        pipe(s, "nc31-lip", [radial(a, nc31_tip(h), h) for h in (13.848, 14.044, 15.106)], 0.007, 7)
    finish(s, "nc31-lid", hull)
    s = skin()
    for h, r, side in ((13.744, 1.421, -1), (13.848, 1.419, 1)):
        drum(s, "nc31-lip", 0.022, h - 0.009, h + 0.009, 18, (0, -r, 0))
        drum(s, "nc31-eye", 0.017, h - 0.011, h + 0.017, 6, (0, -r, side * 0.011))
    nc_set(s, hull, "nc31-ring-clamps", 48)
    s = skin()
    for j in range(20):
        t = tau * j / 20
        h = NC31_SLOT + 0.281 * sin(t)
        a = NC31_AZ + 0.324 * cos(t) / nc31_tip(h)
        bolt(s, "nc31-eye", a, nc31_tip(h) + 0.009, h, 0.012, 0.014, n=9)
    for a, z in ((1.977, 14.991), (1.31, 14.169)):
        for j in (-1, 1):
            h = z + j * 0.014
            plate(s, "nc-zinc", a, nc31_tip(h) + 0.019, h, 0.038, 0.017, 0.018, 0.002, 0.011 * j)
    # The latch projects beyond the otherwise circular flange.
    a = NC31_AZ
    for i in (-1, 1):
        plate(s, "nc31-eye", a, 1.572, 13.851 + i * 0.031, 0.194, 0.036, 0.461, 0.012)
        plate(s, "nc31-lip", a, 1.673, 13.782, 0.06, 0.157, 0.119, 0.01, i * 0.071)
    axle(s, a, 1.683, 13.733, 0.253, 0.038, "nc31-graphite")
    for dx in (-0.06, 0.06):
        pipe(
            s,
            "nc31-eye",
            [
                radial(a, 1.71, 13.731, dx),
                radial(a, 1.724, 13.638, dx),
                radial(a, 1.698, 13.603),
                radial(a, 1.67, 13.745),
            ],
            0.012,
        )
    line = [radial(a, 1.694, 13.609), radial(a, 1.79, 13.472)]
    for h in circle(13.387, 1.989, 128):
        drift = 0.088 * (13.387 - h) / 11.398
        line.append(radial(a - drift, nc31_radius(h) + 0.043 + 0.087 * ((h - 2) / 11.42) ** 2, h))
    line.append(radial(a - 0.088, 4.487, 1.921))
    tube(s, "nc-cable", line, 0.009, 10)
    for h in (12.441, 9.837, 6.846, 3.613, 2.191):
        u = a - 0.088 * (13.387 - h) / 11.398
        r = nc31_radius(h)
        bolt(s, "nc31-eye", u, r - 0.01, h, 0.027, 0.08 + 0.087 * ((h - 2) / 11.42) ** 2, n=11)
        plate(s, "nc31-weld", u, r, h, 0.066, 0.073, 0.036, 0.005)
    finish(s, "nc31-cap-latch", hull)
