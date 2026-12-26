"""A parked lattice-boom crawler under the Flight 16 skyline.

Vehicle arrangement estimated from the stacking photos and LR 11000
reference dimensions. Not an identification of the particular machine.
Local X runs from the grounded main boom toward the suspended tray.
"""

from math import atan2, acos

finishes.update(
    {
        "cc-yellow": ("d6962f", 0.313, 0.379),
        "cc-light": ("ecb54d", 0.286, 0.381),
        "cc-honey": ("af6b1c", 0.381, 0.481),
        "cc-dirt": ("615549", 0.449, 0.61),
        "cc-red": ("a23426", 0.284, 0.42),
        "cc-dark": ("302e2d", 0.578, 0.461),
        "cc-iron": ("48494b", 0.633, 0.44),
        "cc-stripe": ("e3dfd3", 0.138, 0.387),
        "cc-edge": ("827767", 0.574, 0.442),
        "cc-pivot": ("6c7074", 0.78, 0.334),
        "cc-window": ("172a33", 0.428, 0.166),
        "cc-rubber": ("272624", 0.043, 0.78),
        "cc-wire": ("454447", 0.719, 0.381),
        "cc-net": ("27282a", 0.577, 0.426),
        "cc-marker": ("e26025", 0.311, 0.341),
    }
)
CC_AZ = -0.454
CC_MAST = (26.68, 0, 36.635)
CC_MAIN = (-97.948, 0, 2.741)


def cc_envelope():
    # Constant pitch follows the common external tangents of the low
    # front idler, high drive sprocket and the last return roller.
    circles = [(-5.492, 0.738, 0.616), (5.027, 1.235, 1.113), (-2.481, 1.915, 0.433)]
    normals = []
    for i, (x, z, r) in enumerate(circles):
        u, v, h = circles[(i + 1) % 3]
        n = atan2(v - z, u - x) - acos((r - h) / sqrt((u - x) ** 2 + (v - z) ** 2))
        while normals and n < normals[-1]:
            n += tau
        normals.append(n)
    spans = []
    for i, (x, z, r) in enumerate(circles):
        u, v, h = circles[(i + 1) % 3]
        a = normals[i]
        b = normals[(i + 1) % 3] + (tau if i == 2 else 0)
        run = sqrt((x - u) ** 2 + (z - v) ** 2 - (r - h) ** 2)
        spans.append((run, x + r * cos(a), z + r * sin(a), a, 0))
        spans.append(((b - a) * h, u, v, a, h))
    placements = []
    count = 70
    step = sum(item[0] for item in spans) / count
    for i in range(count):
        t = (i + 0.5) * step
        for length, x, z, a, r in spans:
            if t > length:
                t -= length
                continue
            if r > 0:
                a += t / r
                x += r * cos(a)
                z += r * sin(a)
            else:
                x -= t * sin(a)
                z += t * cos(a)
            placements.append((x, z, -a - pi / 2, step))
            break
    return placements


def cc_cleats(parent):
    belt = node("cc-links", parent, links=70, hideOnInspection=True)
    for j, (x, z, angle, step) in enumerate(cc_envelope()):
        if j == 0:
            s = skin()
            box(s, "cc-dirt", (0, 0, -0.004), (step * 0.879, 1.981, 0.139), bevel=0.014)
            box(s, "cc-edge", (-0.068, 0, -0.088), (step * 0.268, 1.993, 0.068), bevel=0.009)
            for d in (-1, 1):
                box(s, "cc-iron", (0.106, d * 0.562, -0.086), (0.064, 0.746, 0.037), bevel=0.008)
                box(s, "cc-iron", (0, d * 0.526, 0.113), (0.233, 0.174, 0.145), bevel=0.023)
                box(s, "cc-dark", (0, d * 0.919, 0.011), (step * 0.959, 0.126, 0.132), bevel=0.013)
                for h in (-1, 1):
                    drum(s, "cc-pivot", 0.031, -0.092, 0.078, 6, (0.056, d * 0.552 + h * 0.084, 0))
                for u in (-1, 1):
                    rod(s, "cc-pivot", (u * 0.19, 0.713 * d, 0.041), (u * 0.19, 0.982 * d, 0.041), 0.049, 14)
                    rod(s, "cc-iron", (u * 0.19, 0.971 * d, 0.041), (u * 0.19, 0.999 * d, 0.041), 0.033, 8)
                rod(s, "cc-dark", (-0.19, d * 0.076, 0.042), (-0.19, 0.649 * d, 0.042), 0.068, 14)
                for k in range(2):
                    box(
                        s,
                        "cc-edge",
                        (-0.156, d * (0.359 + 0.201 * k), 0.059),
                        (0.132, 0.119, 0.124),
                        bevel=0.017,
                    )
            first = finish(s, "cc-track-01", belt, (x, 0, z))
            unit = first
        else:
            unit = sb_link(first, belt, "cc-track", j + 1, (x, 0, z))
        unit.rotation_euler.y = angle


def cc_wheel(parent, label, x, z, r, drive=False):
    s = skin()

    def spool(key, a, b, rad, n=34):
        rod(s, key, (0, a, 0), (0, b, 0), rad, n)

    spool("cc-dark", -0.619, 0.619, r * 0.886)
    for d in (-1, 1):
        spool("cc-iron", d * 0.271, d * 0.497, r)
        spool("cc-pivot", d * 0.473, d * 0.529, r * 0.958)
        spool("cc-edge", d * 0.522, d * 0.627, r * 0.905)
        spool("cc-dark", d * 0.628, d * 0.661, r * 0.767)
        spool("cc-iron", d * 0.654, d * 0.691, r * 0.702)
        spool("cc-pivot", d * 0.68, d * 0.737, r * 0.401)
        spool("cc-dark", d * 0.723, d * 0.763, r * 0.273)
        spool("cc-iron", d * 0.76, d * 0.801, r * 0.211, 18)
        for j in range(14 if drive else 9):
            a = tau * j / (14 if drive else 9)
            t = 0.533 * r * sin(a)
            u = 0.533 * r * cos(a)
            rod(s, "cc-edge", (t, d * 0.687, u), (t, d * 0.738, u), 0.055 * r, 6)
    if drive:
        for k in range(23):
            a = tau * k / 23
            for d in (-1, 1):
                box(s, "cc-dirt", (r * sin(a), d * 0.326, r * cos(a)), (0.161, 0.098, 0.153), pi / 2, tilt=a)
    return finish(s, label, parent, (x, 0, z))


def cc_undercarriage(root):
    truck = node("cc-chassis", root)
    runner = node("cc-crawler-a", truck, (0, -4.6, 0))
    cc_cleats(runner)
    cc_wheel(runner, "cc-idler", -5.492, 0.738, 0.516)
    cc_wheel(runner, "cc-drive", 5.027, 1.235, 1.024, True)
    for j in range(11):
        at = (-4.465 + j * 0.819, 0, 0.595)
        if j == 0:
            roller = cc_wheel(runner, "cc-bearing-01", at[0], at[2], 0.394)
        else:
            sb_link(roller, runner, "cc-bearing", j + 1, at)
    top = cc_wheel(runner, "cc-guide-01", -2.481, 1.915, 0.349)
    for k in range(3):
        sb_link(top, runner, "cc-guide", k + 2, (-0.926 + 1.761 * k, 0, 1.915))
    s = skin()
    path = [
        (-5.388, 0.564),
        (-4.974, 0.539),
        (3.679, 0.552),
        (4.963, 0.961),
        (5.114, 1.598),
        (4.122, 1.956),
        (-2.403, 2.006),
        (-4.332, 1.263),
        (-5.388, 0.941),
    ]
    loft(s, "cc-iron", [[(x, y, z) for x, z in path] for y in (0.388, -0.388)], caps=True, smooth=False)
    for d in (-1, 1):
        box(s, "cc-dark", (-0.021, 0.672 * d, 1.337), (8.301, 0.169, 0.771), bevel=0.048)
        for h in (1.038, 1.704):
            box(s, "cc-edge", (-0.029, 0.763 * d, h), (8.169, 0.066, 0.061), bevel=0.014)
        for i in range(11):
            x = -4.014 + i * 0.798
            box(s, "cc-iron", (x, 0.756 * d, 1.367), (0.143, 0.186, 0.693), bevel=0.021)
            for h in (1.156, 1.558):
                rod(s, "cc-pivot", (x, 0.839 * d, h), (x, 0.869 * d, h), 0.046, 6)
        for x in (-2.588, 2.526):
            box(s, "cc-dark", (x, 0.784 * d, 1.401), (0.752, 0.237, 0.527), bevel=0.039)
            rod(s, "cc-pivot", (x, 0.879 * d, 1.4), (x, 0.944 * d, 1.4), 0.213, 18)
    finish(s, "cc-rail", runner)
    sb_link(runner, truck, "cc-crawler", 2, (0, 4.6, 0))

    s = skin()
    for d in (-1, 1):
        box(s, "cc-yellow", (d * 1.459, 0, 1.624), (1.443, 8.114, 1.471), bevel=0.132)
        for y in (-2.871, 2.871):
            for h in (0.941, 2.356):
                box(s, "cc-honey", (d * 1.459, y, h), (1.571, 1.166, 0.147), bevel=0.031)
                for dx in (-1, 1):
                    for dy in (-1, 1):
                        drum(
                            s, "cc-pivot", 0.079, h, h + 0.139, 6, (d * 1.459 + 0.467 * dx, y + 0.317 * dy, 0)
                        )
        for j in range(4):
            box(s, "cc-iron", (3.624 * d, 0, 1.214 + 0.347 * j), (2.825, 6.413, 0.333), bevel=0.036)
            for y in (-2.798, 2.798):
                box(s, "cc-edge", (d * 4.997, y, 1.214 + 0.347 * j), (0.151, 0.383, 0.249), bevel=0.018)
        sb_walk(s, 4.864 * d, 0, 2.539, 0.852, 6.546, "r" if d > 0 else "l", False)
    box(s, "cc-iron", (0, 0, 1.789), (5.161, 6.66, 1.225), bevel=0.061)
    for z, r, h, key in (
        (2.39, 2.589, 0.182, "cc-yellow"),
        (2.569, 2.661, 0.188, "cc-iron"),
        (2.754, 2.562, 0.232, "cc-pivot"),
        (2.979, 2.71, 0.269, "cc-dark"),
        (3.216, 2.913, 0.508, "cc-yellow"),
    ):
        drum(s, key, r, z, z + h, 84, bevel=0.018)
    for j in range(74):
        a = tau * j / 74
        drum(s, "cc-pivot", 0.043, 2.974, 3.293, 6, radial(a, 2.631, 0))
        plate(s, "cc-dark", a, 2.55, 2.854, 0.128, 0.16, 0.11, 0.011)
    finish(s, "cc-turntable", truck)


def cc_weights(owner):
    s = skin()
    box(s, "cc-yellow", (0, 0, 0), (2.612, 2.167, 0.462), bevel=0.068)
    for d in (-1, 1):
        # Stacking eyes, recesses and white diagonal visibility marks.
        box(s, "cc-iron", (0, 0.801 * d, -0.219), (1.897, 0.268, 0.045), bevel=0.016)
        box(s, "cc-honey", (0, 1.092 * d, -0.006), (0.346, 0.046, 0.289), bevel=0.037)
        rod(s, "cc-dark", (0, 1.115 * d, 0.083), (0, 1.161 * d, 0.083), 0.116, 16)
        for x in (-1.089, 1.089):
            box(s, "cc-red", (x, d * 1.073, 0), (0.42, 0.079, 0.461), bevel=0.017)
            plate(s, "cc-red", pi / 2, 1.292 * d, 0, 0.421, 0.461, 0.069, 0.016, 0.886 if x > 0 else -0.886)
            pts = [
                (x - 0.201, d * 1.117, -0.213),
                (x + 0.194, d * 1.117, 0.217),
                (x + 0.196, d * 1.117, -0.207),
            ]
            loft(s, "cc-stripe", [pts, [(a, b + 0.012 * d, c) for a, b, c in pts]], caps=True, smooth=False)
    return finish(s, "cc-slab-01", owner)


def cc_banks(root):
    group = node("cc-onboard-weights", root)
    first = cc_weights(group)
    s = skin()
    n = 0
    for d in (-1, 1):
        for j in range(10):
            pos = (8.512, d * 2.338, 3.42 + 0.479 * j)
            n += 1
            if n == 1:
                first.location = pos
            else:
                sb_link(first, group, "cc-slab", n, pos)
        box(s, "cc-honey", (8.392, d * 2.353, 2.954), (3.177, 2.591, 0.503), bevel=0.047)
        for i in range(2):
            x = 7.846 + 1.309 * i
            rod(s, "cc-iron", (x, d * 2.046, 3.124), (x, d * 2.046, 8.239), 0.077, 14)
            drum(s, "cc-dark", 0.141, 8.023, 8.311, 18, (x, d * 2.046, 0), bevel=0.016)
        sb_line(s, "cc-yellow", (6.169, d * 1.976, 4.37), (7.492, d * 2.222, 2.93), 0.529, 0.526, True)
    finish(s, "cc-ballast-shoes", root)
    tray = node("cc-rear-tray", root)
    s = skin()
    box(s, "cc-iron", (26.932, 0, 0.447), (4.617, 9.717, 0.628), bevel=0.115)
    for y in (-3.653, 0, 3.653):
        box(s, "cc-dirt", (26.86, y, 0.128), (4.89, 1.176, 0.256), bevel=0.033)
    for d in (-1, 1):
        for i in range(2):
            for j in range(4):
                sb_link(
                    first,
                    tray,
                    "cc-hung-slab",
                    1 + (d + 1) * 4 + 4 * i + j,
                    (26.736, d * (1.205 + i * 2.243), 1.018 + j * 0.483),
                )
        box(s, "cc-honey", (26.817, 2.644 * d, 2.961), (3.127, 4.186, 0.32), bevel=0.062)
        for k in (-1, 1):
            x = 26.744 + k * 1.178
            sb_line(s, "cc-iron", (x, d * 3.594, 3.121), (26.694, d * 1.547, 5.842), 0.221, 0.239)
            sb_line(s, "cc-yellow", (x, d * 1.469, 3.121), (26.694, d * 1.547, 5.842), 0.239, 0.216)
        rod(s, "cc-pivot", (26.69, d * 1.19, 5.798), (26.69, d * 1.897, 5.798), 0.193, 22)
    sb_line(s, "cc-iron", (26.69, -1.802, 5.598), (26.69, 1.802, 5.598), 0.293, 0.591, True)
    finish(s, "cc-ballast-yoke", root)


def cc_works(root):
    s = skin()
    box(s, "cc-yellow", (1.888, 0, 4.354), (10.112, 5.263, 1.974), bevel=0.126)
    box(s, "cc-honey", (2.083, 0, 3.512), (10.134, 5.455, 0.327), bevel=0.067)
    box(s, "cc-yellow", (-4.086, 0, 4.871), (2.249, 5.247, 0.663), bevel=0.091)
    for d in (-1, 1):
        y = d * 2.628
        box(s, "cc-honey", (1.866, y, 4.613), (9.503, 0.047, 1.36), bevel=0.022)
        for j in range(7):
            x = -2.246 + 1.36 * j
            box(s, "cc-yellow", (x, y + 0.076 * d, 4.615), (1.319, 0.127, 1.283), bevel=0.033)
            box(s, "cc-pivot", (x - 0.406, y + 0.138 * d, 4.987), (0.268, 0.051, 0.085), bevel=0.017)
            for h in (4.221, 4.93):
                box(s, "cc-edge", (x + 0.623, y + 0.159 * d, h), (0.098, 0.063, 0.135), bevel=0.008)
            if j in (4, 5, 6):
                box(s, "cc-net", (x, y + d * 0.142, 4.531), (1.05, 0.066, 0.745), bevel=0.026)
                for k in range(9):
                    box(s, "cc-honey", (x, y + 0.184 * d, 4.194 + k * 0.081), (1.015, 0.023, 0.024))
        sb_walk(s, 0.971, 3.037 * d, 5.399, 11.236, 1.006, "f" if d < 0 else "b")
        for j in range(7):
            x = j * 1.591 - 4.078
            sb_line(s, "cc-honey", (x, 2.449 * d, 4.474), (x, 3.378 * d, 5.277), 0.154, 0.126)
        for z in (3.716, 5.144):
            box(s, "cc-light", (0.199, y + 0.102 * d, z), (10.124, 0.073, 0.064))
    sb_steps(s, (-8.048, -2.946, 0.193), (-6.442, -2.946, 2.577), 0.729, 11)
    sb_walk(s, -5.333, -2.946, 2.573, 2.223, 0.752, "bf")
    for x in (-5.977, -5.365):
        sb_line(s, "cc-iron", (x, -2.947, 2.489), (-4.676, -2.614, 4.789), 0.129, 0.116)
    sb_steps(s, (-4.222, -2.957, 2.582), (-2.243, -2.957, 5.388), 0.756, 13)
    for x, y in ((-2, 1.43), (-2, -1.43), (-1.151, 0.99), (-1.151, -0.99)):
        z = 5.917 if x < -1.9 else 5.167
        for d in (-1, 1):
            box(s, "cc-honey", (x, y + 0.313 * d, z - 0.352), (1.32, 0.206, 1.239), bevel=0.087)
        rod(s, "cc-honey", (x, y - 0.416, z), (x, y + 0.416, z), 0.366, 26)
        rod(s, "cc-pivot", (x, y - 0.508, z), (x, y + 0.508, z), 0.274, 26)
    for x in (1.427, 4.238):
        for y in (-0.83, 0.83):
            rod(s, "cc-iron", (x, y - 0.756, 6.283), (x, y + 0.756, 6.283), 0.649, 35)
            for d in (-1, 1):
                rod(s, "cc-honey", (x, y + 0.718 * d, 6.283), (x, y + 0.808 * d, 6.283), 0.778, 32)
                box(s, "cc-yellow", (x, y + d * 0.764, 5.789), (1.449, 0.098, 1.234), bevel=0.033)
            for j in range(19):
                a = y - 0.687 + 0.073 * j
                rod(s, "cc-wire" if j % 2 else "cc-pivot", (x, a, 6.283), (x, a + 0.071, 6.283), 0.702, 24)
    box(s, "cc-edge", (-8.056, -2.946, 0.082), (0.732, 1.078, 0.164), bevel=0.026)
    for d in (-1, 1):
        for x in (-3.057, 0.086, 3.772, 6.141):
            y = 3.571 * d
            box(s, "cc-dark", (x, y, 5.566), (0.201, 0.249, 0.211), bevel=0.019)
            box(s, "sb-ivory", (x, y + 0.127 * d, 5.566), (0.187, 0.041, 0.146), bevel=0.013)
        pipe(
            s,
            "cc-dark",
            [
                (4.893, 2.189 * d, 5.131),
                (4.883, 2.175 * d, 6.772),
                (5.911, 2.205 * d, 6.825),
                (6.811, 2.094 * d, 5.457),
            ],
            0.083,
            14,
        )
    finish(s, "cc-power-pack", root)


def cc_cab(root):
    s = skin()
    # Polygonal windshield, sun visor, side door and a narrow return at
    # the operator's feet. The window color is opaque for gallery views.
    path = [(-1.439, 0), (1.411, 0), (1.411, 2.113), (-1.018, 2.113), (-1.467, 0.846)]
    loft(s, "cc-yellow", [[(x, y, z) for x, z in path] for y in (0.892, -0.892)], caps=True, smooth=False)
    for d in (-1, 1):
        for l, r, u, v in (
            (-1.287, -0.288, -0.948, -0.288),
            (-0.219, 0.791, -0.219, 0.791),
            (0.872, 1.223, 0.872, 1.223),
        ):
            outline = [(l, 0.815), (r, 0.815), (v, 1.994), (u, 1.994)]
            loft(
                s,
                "cc-window",
                [[(x, d * y, z) for x, z in outline] for y in (0.891, 0.924)],
                caps=True,
                smooth=False,
            )
        box(s, "cc-iron", (0.681, 0.949 * d, 0.751), (0.226, 0.053, 0.068), bevel=0.011)
        for z in (0.317, 1.827):
            box(s, "cc-dark", (1.338, 0.916 * d, z), (0.089, 0.058, 0.139), bevel=0.013)
        pipe(
            s,
            "cc-dark",
            [(-0.885, 0.833 * d, 1.959), (-0.977, 1.293 * d, 2.173), (-1.343, 1.377 * d, 1.617)],
            0.026,
            8,
        )
        box(s, "cc-pivot", (-1.356, 1.374 * d, 1.627), (0.086, 0.211, 0.419), bevel=0.036)
        sb_guard(s, (-1.884, 1.347 * d, -0.033), (-0.072, 1.347 * d, -0.033), 0.876, 0.824)
        sb_line(s, "cc-honey", (-1.491, 0.913 * d, -0.285), (0.941, 1.071 * d, -0.176), 0.151, 0.209, True)
    box(s, "cc-dark", (0, 0, 2.161), (2.538, 1.877, 0.104), bevel=0.021)
    box(s, "cc-yellow", (-0.004, 0, 2.241), (2.463, 1.888, 0.087), bevel=0.021)
    # The windshield follows the rake of the cab and sits on its black seal.
    for key, dx, w, h, t in (
        ("cc-rubber", 0.011, 1.724, 1.296, 0.034),
        ("cc-window", 0.036, 1.642, 1.234, 0.033),
    ):
        box(s, key, (-1.263 - dx, 0, 1.417), (w, h, t), -pi / 2, 0.014, 1.23)
    box(s, "cc-light", (0, 0.045, 2.314), (1.836, 1.484, 0.088), bevel=0.032)
    for y in (-0.79, 0.79):
        box(s, "cc-iron", (-1.193, y, 2.189), (0.31, 0.243, 0.183), bevel=0.053)
        rod(s, "sb-ivory", (-1.344, y, 2.179), (-1.373, y, 2.179), 0.071, 18)
        rod(s, "cc-dark", (-1.117, y, 1.969), (-1.511, y, 0.847), 0.019, 9)
        box(s, "cc-honey", (-0.084, y, 2.387), (0.838, 0.044, 0.143), bevel=0.017)
    for i in range(7):
        box(s, "cc-iron", (0.528, 0.132 * (i - 3), 2.369), (0.546, 0.053, 0.034), bevel=0.01)
    rod(s, "cc-dark", (0.941, 0.591, 2.247), (0.941, 0.591, 2.896), 0.019, 9)
    drum(s, "cc-iron", 0.09, 2.181, 2.316, 17, (-0.637, -0.494, 0))
    drum(s, "cc-marker", 0.073, 2.314, 2.427, 18, (-0.637, -0.494, 0), bevel=0.018)
    for y in (-0.392, 0.392):
        box(s, "cc-window", (-1.458, y, 0.55), (0.055, 0.716, 0.434), bevel=0.026)
        sb_line(s, "cc-rubber", (-1.539, y, 0.846), (-1.218, y + 0.292, 1.742), 0.023, 0.025)
    sb_walk(s, -0.178, 0, -0.026, 3.811, 2.779, "l")
    for y in (-0.706, 0.706):
        box(s, "cc-honey", (0.948, y, -0.339), (1.733, 0.284, 0.529), bevel=0.033)
        rod(s, "cc-pivot", (1.221, y, -0.465), (2.19, y, -1.199), 0.083, 16)
    finish(s, "cc-cab", root, (-4.181, -3.161, 5.414))


def cc_panel(group, name, start, length, width, height, radius, scale0=1, scale1=1, pieces=4):
    # A replaceable lattice insert. Pairs of tubular chords meet at
    # cast clevises. Diagonals alternate across the four faces.
    s = skin()

    def pt(j, k, d):
        u = j / pieces
        scale = scale0 + (scale1 - scale0) * u
        return (u * length, k * width * scale, d * height * scale)

    for k in (-1, 1):
        for d in (-1, 1):
            a, b = pt(0, k, d), pt(pieces, k, d)
            rod(s, "cc-yellow", a, b, radius, 22)
            for i, (x, y, z) in enumerate([a, b]):
                sign = -1 if i else 1
                rod(s, "cc-honey", (x, y, z), (x + 0.359 * sign, y, z), radius + 0.038, 18)
                rod(s, "cc-light", (x + 0.316 * sign, y, z), (x + 0.413 * sign, y, z), radius + 0.057, 18)
                rod(
                    s,
                    "cc-pivot",
                    (x + 0.157 * sign, y - 0.239, z),
                    (x + 0.157 * sign, y + 0.239, z),
                    radius * 0.69,
                    16,
                )
                for v in (-1, 1):
                    rod(
                        s,
                        "cc-dark",
                        (x + 0.157 * sign, y + v * 0.212, z),
                        (x + 0.157 * sign, y + v * 0.253, z),
                        radius * 0.828,
                        10,
                    )
            for j in range(pieces):
                n = d * k * (-1) ** j
                p = pt(j, k, d)
                q = pt(j + 1, k, -d) if n == 1 else pt(j + 1, -k, d)
                rod(s, "cc-yellow" if k > 0 else "cc-honey", p, q, radius * 0.572, 14)
                for u, v in [(p, q), (q, p)]:
                    rod(s, "cc-light", u, Vector(u).lerp(Vector(v), 0.096), radius * 0.702, 12)
    for j in (0, pieces):
        for n in (-1, 1):
            rod(s, "cc-honey", pt(j, -1, n), pt(j, 1, n), radius * 0.716, 14)
            rod(s, "cc-yellow", pt(j, n, -1), pt(j, n, 1), radius * 0.716, 14)
        if j == 0:
            rod(s, "cc-yellow", pt(j, 1, 1), pt(j, -1, -1), radius * 0.521, 12)
    if scale0 == scale1:
        # Centre access strip, latch covers and narrow walking rails.
        for k in (-1, 1):
            sb_line(s, "cc-light", (0, k * 0.321, 0), (length, k * 0.321, 0), 0.068, 0.092)
            sb_line(s, "cc-dark", (0, k * 0.477, 0.291), (length, k * 0.477, 0.291), 0.033, 0.036)
        for j in range(pieces):
            x = (j + 0.5) * length / pieces
            box(s, "cc-honey", (x, 0, 0), (length / pieces - 0.046, 0.689, 0.042), bevel=0.012)
            for k in (-1, 1):
                sb_line(s, "cc-light", (x, k * 0.312, -0.03), pt(j, k, -1), 0.044, 0.071)
                rod(s, "cc-dark", (x, k * 0.316, -0.03), (x, k * 0.477, 0.293), 0.021, 8)
            for i in range(13):
                box(s, "cc-edge", (x + (i - 6) * length / (14 * pieces), 0, 0.031), (0.054, 0.623, 0.019))
    return finish(s, name, group, (start, 0, 0))


def cc_lattice(root, name, origin, target, count, r, w, h, ends):
    span = Vector(target) - Vector(origin)
    group = node(name, root, origin, sectionCount=count + 2, span=span.length)
    group.rotation_euler.y = -atan2(span.z, span.x)
    foot, tip = ends
    step = (span.length - foot - tip) / count
    cc_panel(group, name + "-foot", 0, foot, w, h, r, 0.285, 1, 3)
    panel = cc_panel(group, name + "-insert-01", foot, step, w, h, r)
    for i in range(1, count):
        sb_link(panel, group, name + "-insert", i + 1, (foot + i * step, 0, 0))
    cc_panel(group, name + "-tip", span.length - tip, tip, w, h, r, 1, 0.348, 3)
    s = skin()
    rod(s, "cc-pivot", (0, -1.617, 0), (0, 1.617, 0), 0.281, 24)
    for k in (-1, 1):
        rod(s, "cc-yellow", (0, k * (1.445 if count > 4 else 0.914), 0), (foot, k * w, -h), r * 1.167, 24)
        rod(s, "cc-yellow", (0, k * (1.445 if count > 4 else 0.914), 0), (foot, k * w, h), r * 1.167, 24)
        box(s, "cc-honey", (span.length - 0.331, 0.582 * k, 0), (1.533, 0.185, 1.211), bevel=0.071)
        for j in (-1, 1):
            rod(
                s,
                "cc-light",
                (span.length - 1.218, 0.617 * k, 0.57 * j),
                (span.length, 0.696 * k, 0),
                r * 0.783,
                14,
            )
    rod(s, "cc-pivot", (span.length, -1.074, 0), (span.length, 1.074, 0), 0.209, 26)
    for i in range(6):
        q = -0.393 + i * 0.157
        for r0, a, b, key in (
            (0.481, -0.061, 0.061, "cc-iron"),
            (0.537, -0.073, -0.049, "cc-honey"),
            (0.537, 0.049, 0.073, "cc-honey"),
        ):
            rod(s, key, (span.length, q + a, 0), (span.length, q + b, 0), r0, 36)
    finish(s, name + "-head", group)


def cc_suspension(root):
    s = skin()
    for k in (-1, 1):
        y = k * 1.187
        for j in (-1, 1):
            x, y0, z = CC_MAST
            start = Vector((x + 0.117 * j, k * 0.792, z + 0.238))
            end = Vector((-97.948, k * 1.341, 3.389 + 0.312 * j))
            line = []
            for i in range(37):
                t = i / 36
                bend = 4 * t * (1 - t)
                line.append(start.lerp(end, t) - Vector((0, 0, 1.182 * bend)))
            tube(s, "cc-wire", line, 0.056, 10)
            for i in (4, 9, 14, 22, 29, 35):
                a = line[i - 1]
                b = line[i]
                rod(s, "cc-pivot", a, a.lerp(b, 0.153), 0.078, 11)
            # Two hanging straps at the rear tray.
            a = (26.697 + 0.223 * j, k * 1.516, 5.823)
            b = (26.73 + 0.223 * j, k * 0.705, 36.465)
            rod(s, "cc-wire", a, b, 0.041, 10)
            rod(s, "cc-pivot", a, Vector(a).lerp(Vector(b), 0.045), 0.08, 10)
        sb_line(s, "cc-yellow", (-0.981, y, 5.226), (11.151, y, 9.504), 0.477, 0.519, True)
        rod(s, "cc-edge", (6.913, y, 4.723), (11.151, y, 9.504), 0.139, 19)
        rod(s, "cc-iron", (6.913, y, 4.723), (9.354, y, 7.49), 0.211, 19)
        rod(s, "cc-light", (10.852, y - 0.294, 9.413), (10.852, y + 0.295, 9.413), 0.369, 24)
        for j in range(9):
            a = y + (j - 4) * 0.099
            rod(s, "cc-wire", (6.124, a, 5.487), (10.891, a, 9.547), 0.027, 9)
        for j in (-1, 1):
            a = y + 0.071 * j
            rod(s, "cc-edge", (11.148, a, 9.493), (26.185, a * 0.479, 36.312), 0.052, 10)
        rod(s, "cc-yellow", (-1.718, k * 1.982, 5.133), (2.109, k * 1.562, 8.849), 0.154, 20)
        rod(s, "cc-pivot", (2.109, k * 1.562, 8.849), (6.336, k * 1.451, 13.657), 0.114, 18)
        rod(s, "cc-wire", (-5.149, k * 1.319, 6.931), (-95.717, k * 0.801, 4.376), 0.034, 10)
    for x, z, w in ((10.959, 9.439, 1.644), (26.692, 36.632, 0.84)):
        rod(s, "cc-pivot", (x, -w, z), (x, w, z), 0.125, 26)
    finish(s, "cc-backstays", root)


def cc_trestles(root):
    # Lowered main boom on open steel trestles at section nodes.
    group = node("cc-stands", root)
    for i in (1, 3, 5, 6):
        # The chords are normal to the inclined boom and have a finite
        # radius. Use their lower tangent rather than the centreline.
        span = Vector(CC_MAIN) - Vector((-2, 0, 5.917))
        a = span.normalized()
        t = 10 + i * (span.length - 20) / 6
        x = -2 + t * a.x
        z = 5.917 + t * a.z - 1.608 - 0.186
        s = skin()
        for k in (-1, 1):
            for j in range(4):
                box(
                    s,
                    "cc-dirt",
                    (x + 0.802 * (j - 1.5), k * 1.673, 0.112),
                    (0.793, 1.567, 0.224),
                    bevel=0.026,
                )
            sb_line(
                s, "cc-edge", (x - 1.54, k * 1.647, 0.301), (x + 1.54, k * 1.647, 0.301), 0.456, 0.184, True
            )
            for j in (-1, 1):
                sb_line(
                    s,
                    "cc-red",
                    (x + j * 1.257, k * 1.647, 0.344),
                    (x + j * 0.24, k * 1.647, z - 0.112),
                    0.232,
                    0.271,
                    True,
                )
        sb_line(s, "cc-iron", (x, -2.177, z - 0.126), (x, 2.177, z - 0.126), 0.706, 0.252, True)
        for k in (-1, 1):
            box(s, "cc-dirt", (x, 1.58 * k, z - 0.031), (0.787, 0.689, 0.162), bevel=0.024)
        finish(s, "cc-prop-" + str(i), group)


def crawler_crane(root):
    chassis = node("cc-frame", root, az=CC_AZ)
    cc_undercarriage(chassis)
    cc_banks(chassis)
    cc_works(chassis)
    cc_cab(chassis)
    cc_lattice(chassis, "cc-boom", (-2, 0, 5.917), CC_MAIN, 6, 0.131, 1.58, 1.608, (10, 10))
    cc_lattice(chassis, "cc-derrick", (-1.15, 0, 5.167), CC_MAST, 3, 0.118, 1.296, 1.111, (8, 7))
    cc_suspension(chassis)
    cc_trestles(chassis)
