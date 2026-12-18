"""Next-generation mobile satellite as illustrated in Starlink's 2025 report.
XY runs across the body and +Z faces the observer in the solar-side view.
The 2.7 × 4.1 m bus is a scale reference only, not a published dimension.
"""

finishes.update(
    {
        "panel-brace": ("787e8c", 0.714, 0.316),
        "edge-braid": ("aeb3bf", 0.761, 0.253),
        "black-metal": ("232631", 0.533, 0.328),
        "blank-radiator": ("6c707d", 0.521, 0.383),
        "backed-cooler": ("676c79", 0.506, 0.402),
        "thermal-edge": ("d2d3d9", 0.735, 0.216),
        "panel-foil": ("c4c6cc", 0.741, 0.191),
        "wave-skin": ("babfc8", 0.678, 0.214),
        "tile-core": ("656779", 0.717, 0.282),
        "contact-rim": ("d7d8d9", 0.69, 0.201),
        "pv-base": ("222635", 0.267, 0.345),
        "pv-mid": ("1b3159", 0.38, 0.213),
        "pv-reverse": ("9096a4", 0.34, 0.32),
        "quartz": ("343d54", 0.473, 0.125),
    }
)


def mobile_core(bus):
    s = skin()
    clipped_pad(s, "black-metal", 0, 0, -0.214, 2.7, 4.1, 0.192, 0.029)
    clipped_pad(s, "panel-brace", 0, 0, -0.077, 2.699, 4.099, 0.021, 0.026)
    clipped_pad(s, "carbon", 0, 0, -0.034, 2.681, 4.087, 0.023, 0.023)
    finish(s, "mobile-hull", bus)
    # A metallic spine extends down the middle between paired panels.
    s = skin()
    box(s, "black-metal", (0, 0, -0.005), (0.205, 4.077, 0.074), bevel=0.011)
    box(s, "panel-brace", (0, 0.148, 0.029), (0.16, 4.522, 0.05), bevel=0.007)
    box(s, "edge-braid", (0, 0.146, 0.055), (0.117, 4.497, 0.011), bevel=0.003)
    for d in (-1, 1):
        x = 1.322 * d
        box(s, "panel-brace", (x, 0, -0.045), (0.05, 4.064, 0.125), bevel=0.007)
        box(s, "black-metal", (x, 0, 0.009), (0.028, 4.058, 0.026), bevel=0.003)
        box(s, "panel-brace", (0, 2.007 * d, -0.011), (2.674, 0.088, 0.079), bevel=0.008)
        for j in range(37):
            y = (j - 18) * 0.11
            drum(s, "edge-braid", 0.007, 0.021, 0.023, 20, (x, y, 0))
            drum(s, "carbon", 0.0032, 0.0227, 0.0236, 6, (x, y, 0))
            drum(s, "steel", 0.007, 0.059, 0.0621, 16, (d * 0.044, y, 0))
            drum(s, "carbon", 0.0036, 0.062, 0.0626, 6, (d * 0.044, y, 0))
        for i in range(14):
            y = (i - 6.5) * 0.28
            rod(s, "edge-braid", (d * 1.348, y, -0.121), (d * 1.355, y, -0.121), 0.015, 22)
            rod(s, "black-metal", (d * 1.354, y, -0.121), (d * 1.3556, y, -0.121), 0.008, 6)
    finish(s, "longitudinal-rail", bus)
    # The bright central joints and dark lateral seams are modelled into the skins.
    for d in (-1, 1):
        s = skin()
        for k in range(3):
            x = d * (0.303 + 0.391 * k)
            for j in range(10):
                y = (j - 4.5) * 0.39
                key = "blank-radiator" if (k + 2 * j) % 4 else "backed-cooler"
                box(s, key, (x, y, -0.006), (0.387, 0.386, 0.012), bevel=0.0023)
                if j < 9:
                    box(
                        s,
                        "thermal-edge" if j % 3 else "edge-braid",
                        (x, y + 0.195, 0.001),
                        (0.385, 0.013, 0.007),
                        bevel=0.001,
                    )
                    for dx in (-0.162, 0.162):
                        drum(s, "aluminium-face", 0.0063, 0.0037, 0.0056, 12, (x + dx, y + 0.195, 0))
                        drum(s, "carbon", 0.0032, 0.0054, 0.006, 6, (x + dx, y + 0.195, 0))
                if k != 2:
                    box(s, "black-metal", (x + 0.195 * d, y, -0.002), (0.009, 0.371, 0.006), bevel=0.001)
                if k == 2:
                    for a in (-1, 1):
                        drum(s, "black-metal", 0.0046, -0.002, 0.001, 12, (x + 0.181 * d, y + 0.156 * a, 0))
        finish(s, "heat-rejection-" + str(d), bus, fields=30)
    # On the concealed side we keep the equipment flush and split the covers
    # into independently editable pairs. There is no implied functional wiring.
    s = skin()
    clipped_pad(s, "magnesium", 0, 0, -0.232, 1.22, 1.285, 0.021, 0.029)
    clipped_pad(s, "wave-skin", 0, 0, -0.241, 1.203, 1.265, 0.012, 0.025)
    for d in (-1, 1):
        box(s, "black-metal", (d * 0.597, 0, -0.236), (0.011, 1.158, 0.017), bevel=0.003)
        for n in range(11):
            y = (n - 5) * 0.108
            drum(s, "edge-braid", 0.0057, -0.247, -0.241, 20, (d * 0.597, y, 0))
            drum(s, "carbon", 0.003, -0.2474, -0.247, 6, (d * 0.597, y, 0))
    template = finish(s, "covered-bay", bus)
    for j in range(6):
        part = linked(template, bus, "covered-bay-" + str(j + 1)) if j else template
        part.location = (0.645 * (1 if j % 2 else -1), (j // 2 - 1) * 1.337, 0)
    s = skin()
    for x in (-1.303, 0, 1.303):
        box(s, "black-metal", (x, 0, -0.229), (0.057, 4.075, 0.037), bevel=0.006)
        for k in range(17):
            y = (k - 8) * 0.241
            drum(s, "panel-brace", 0.011, -0.251, -0.247, 22, (x, y, 0))
            drum(s, "black-metal", 0.005, -0.2514, -0.251, 6, (x, y, 0))
    finish(s, "trim-channels", bus)


def end_hardware(bus):
    # Equipment silhouettes along both ends, without assigning a purpose to
    # indistinct pods or repeating the V3 instrument count from another bus.
    group = node("equipment-banks", bus)
    for side in (-1, 1):
        g = node(
            "array-end" if side < 0 else "service-end", group, (0, side * 2.046, 0), 0 if side > 0 else pi
        )
        for d in (-1, 1):
            s = skin()
            clipped_pad(s, "black-metal", d * 0.82, 0.108, -0.151, 0.882, 0.345, 0.097, 0.06)
            clipped_pad(s, "panel-brace", d * 0.785, 0.131, -0.062, 0.834, 0.285, 0.025, 0.048)
            for j in range(4):
                x = d * (0.482 + j * 0.208)
                drum(s, "edge-braid", 0.021, -0.04, -0.033, 28, (x, 0.245, 0))
                drum(s, "black-metal", 0.011, -0.034, -0.032, 6, (x, 0.245, 0))
            # An oblong covered unit and an outward-facing terminal occupy
            # the near corner in the annual report, unlike the opposite end.
            if d == 1 and side == 1:
                q = skin()
                clipped_pad(q, "edge-braid", 0, 0, -0.065, 0.327, 0.286, 0.135, 0.032)
                clipped_pad(q, "thermal-edge", 0, 0, 0.066, 0.312, 0.276, 0.032, 0.021)
                for j in range(9):
                    x = (j - 4) * 0.031
                    box(q, "panel-brace", (x, 0.009, 0.098), (0.011, 0.23, 0.009), bevel=0.002)
                for k in (-1, 1):
                    box(q, "black-metal", (0.157 * k, 0, 0.024), (0.013, 0.193, 0.105), bevel=0.003)
                    for j in range(5):
                        rod(
                            q,
                            "steel",
                            (0.156 * k, (j - 2) * 0.033, 0.064),
                            (0.167 * k, (j - 2) * 0.033, 0.064),
                            0.005,
                            16,
                        )
                unit = finish(q, "ribbed-box", g, (0.731, 0.298, 0.034), -0.066)
                unit.rotation_euler.x = -0.432
                for k in (-1, 1):
                    pipe(
                        s,
                        "carbon",
                        [
                            (0.68 + k * 0.041, 0.065, -0.045),
                            (0.6 + k * 0.03, 0.105, 0.021),
                            (0.534 + k * 0.029, 0.185, 0.024),
                            (0.611 + k * 0.022, 0.207, 0.021),
                        ],
                        0.013,
                    )
            # Angled socket heads, shaped boots and paired tie straps.
            for i, k in enumerate((0.65, 1.091)):
                if i == 0 and d == 1 and side == 1:
                    continue
                x = d * k
                a = (x, 0.032, -0.117)
                b = (x - 0.061 * d, 0.255, 0.017)
                c = (x + 0.074 * d, 0.251, 0.02)
                for u, v in ((a, b), (a, c), (b, c)):
                    rod(s, "panel-brace", u, v, 0.021, 16)
                for p in (b, c):
                    rod(
                        s,
                        "black-metal",
                        Vector(p) + Vector((-0.024, 0, 0)),
                        Vector(p) + Vector((0.024, 0, 0)),
                        0.051,
                        32,
                    )
                pipe(
                    s,
                    "black-metal",
                    [(x - 0.04, 0.022, -0.028), (x + 0.027, 0.124, 0.008), (x + 0.05, 0.157, 0.02), b],
                    0.012,
                )
                head = skin()
                drum(head, "black-metal", 0.124, -0.085, 0.039, 48, origin, 0.008)
                turn(
                    head,
                    "panel-brace",
                    [
                        (0.122, 0.022),
                        (0.13, 0.031),
                        (0.13, 0.051),
                        (0.116, 0.063),
                        (0.11, 0.097),
                        (0.108, 0.102),
                        (0.089, 0.102),
                        (0.089, 0.057),
                    ],
                    64,
                )
                ring(head, "steel", 0.101, 0.099, 0.005, 64)
                drum(head, "carbon", 0.09, 0.051, 0.088, 56)
                drum(head, "quartz", 0.078, 0.082, 0.091, 56, origin, 0.004)
                for j in range(8):
                    pos = radial(j * pi / 4, 0.119, 0)
                    drum(head, "steel", 0.0051, 0.056, 0.065, 16, pos)
                    drum(head, "black-metal", 0.003, 0.064, 0.0654, 6, pos)
                for j in range(16):
                    t = tau * j / 16
                    rod(head, "edge-braid", radial(t, 0.124, -0.056), radial(t, 0.124, 0.013), 0.004, 8)
                ring(head, "titanium", 0.122, -0.021, 0.005, 56)
                if side == 1 and d < 0 and i == 0:
                    # Silver oval shroud at the end of the central rail.
                    turn(
                        head,
                        "aluminium-face",
                        [
                            (0.121, 0.035),
                            (0.136, 0.044),
                            (0.145, 0.085),
                            (0.145, 0.112),
                            (0.131, 0.138),
                            (0.112, 0.161),
                            (0.097, 0.161),
                            (0.091, 0.119),
                        ],
                        72,
                    )
                    ring(head, "thermal-edge", 0.14, 0.107, 0.006, 64)
                    drum(head, "quartz", 0.095, 0.079, 0.14, 64, origin, 0.009)
                pod = finish(head, "round-unit", g, (x, 0.344, 0.023), d * (0.21 + 0.12 * i))
                pod.rotation_euler.x = -0.52 - 0.572 * i - 0.174 * d
                if side < 0 and d < 0 and i == 1:
                    pod.rotation_euler.x = -1.387
                    pod.rotation_euler.z = 0.591
                    pod.scale = (0.81, 0.81, 1.37)
            finish(s, "end-tray", g)
        if side > 0:
            s = skin()
            clipped_pad(s, "black-metal", 0, 0.106, -0.141, 0.61, 0.326, 0.151, 0.041)
            box(s, "panel-brace", (0, 0.383, -0.057), (0.488, 0.37, 0.161), bevel=0.022)
            for i in range(8):
                box(s, "black-metal", ((i - 3.5) * 0.061, 0.364, 0.025), (0.043, 0.345, 0.015), bevel=0.004)
            for j in range(3):
                x = (j - 1) * 0.144
                rod(s, "edge-braid", (x, 0.543, -0.057), (x, 0.644, -0.057), 0.067, 36)
                rod(s, "black-metal", (x, 0.642, -0.057), (x, 0.651, -0.057), 0.053, 36)
                rod(s, "steel", (x, 0.647, -0.057), (x, 0.652, -0.057), 0.026, 28)
            finish(s, "end-caps", g)


def relay_bowl(bus):
    # The 2025 render shows one shallow bowl resting on a projecting shelf.
    g = node("single-reflector", bus, (-2.286, -2.128, -0.028))
    s = skin()
    outline = [
        (-0.422, -0.211),
        (-0.286, -0.394),
        (0.338, -0.394),
        (0.431, -0.19),
        (0.861, -0.19),
        (1.062, 0.111),
        (1.062, 1.135),
        (0.367, 1.135),
        (0.367, 0.389),
        (-0.267, 0.389),
        (-0.422, 0.202),
    ]
    clip_plate(s, "panel-brace", outline, -0.132, 0.049, 0.008)
    clipped_pad(s, "panel-foil", 0.704, 0.611, -0.09, 0.663, 1.02, 0.093, 0.019)
    for j in range(2):
        y = 0.441 + j * 0.405
        clipped_pad(s, "thermal-edge", 0.713, y, -0.002, 0.612, 0.393, 0.009, 0.008)
        for d in (-1, 1):
            box(s, "panel-brace", (0.414, y + 0.153 * d, 0.005), (0.017, 0.062, 0.012), bevel=0.002)
    for j in range(3):
        y = (j - 1) * 0.218 + 0.083
        box(s, "black-metal", (0.404, y, -0.142), (0.978, 0.031, 0.047), bevel=0.004)
    for i in range(6):
        x = 0.451 + 0.091 * i
        box(s, "black-metal", (x, 0.565, -0.138), (0.024, 0.961, 0.02), bevel=0.002)
        for e in (-1, 1):
            drum(s, "edge-braid", 0.007, -0.154, -0.146, 16, (x, 0.589 + e * 0.429, 0))
    for i in (-1, 1):
        v = 0.315 * i
        pipe(
            s,
            "black-metal",
            [
                (0.042, v, -0.067),
                (0.197, v, -0.038),
                (0.35, v * 0.78, -0.021),
                (0.402, v * 0.619, -0.033),
                (0.534, v * 0.54, -0.09),
            ],
            0.011,
        )
    finish(s, "service-tab", g)
    s = skin()
    drum(s, "black-metal", 0.213, -0.085, -0.038, 72, origin, 0.005)
    drum(s, "edge-braid", 0.138, -0.039, -0.012, 72, origin, 0.003)
    drum(s, "panel-brace", 0.097, -0.021, 0.035, 64)
    for i in range(14):
        p = radial(tau * i / 14, 0.172, 0)
        drum(s, "steel", 0.011, -0.04, -0.03, 24, p)
        drum(s, "black-metal", 0.0057, -0.031, -0.029, 6, p)
    # Separate front and back surfaces give a genuine annulus and rim at grazing incidence.
    turn(
        s,
        "black-metal",
        [
            (0, 0.014),
            (0.086, 0.014),
            (0.136, 0.016),
            (0.253, 0.036),
            (0.329, 0.067),
            (0.382, 0.091),
            (0.388, 0.111),
            (0.387, 0.135),
            (0.381, 0.141),
            (0.367, 0.141),
            (0.358, 0.087),
        ],
        112,
    )
    dish = [(r, 0.027 + 0.107 * (r / 0.383) ** 2) for r in circle(0.383, 0.068, 29)]
    turn(s, "contact-rim", dish, 128)
    drum(s, "panel-brace", 0.072, 0.018, 0.041, 72, origin, 0.004)
    drum(s, "black-metal", 0.047, 0.035, 0.046, 48)
    turn(
        s,
        "contact-rim",
        [
            (0.015, 0.045),
            (0.046, 0.044),
            (0.062, 0.067),
            (0.077, 0.092),
            (0.063, 0.101),
            (0.034, 0.105),
            (0.025, 0.105),
            (0.025, 0.093),
        ],
        80,
    )
    drum(s, "black-metal", 0.026, 0.077, 0.098, 48)
    drum(s, "steel", 0.011, 0.093, 0.104, 32, origin, 0.002)
    for i in range(6):
        d = tau * i / 6
        drum(s, "black-metal", 0.0046, 0.101, 0.105, 12, radial(d, 0.056, 0))
    ring(s, "steel", 0.384, 0.139, 0.005, 120)
    for i in range(16):
        a = i * tau / 16
        rod(s, "panel-brace", radial(a, 0.139, 0.01), radial(a, 0.353, 0.073), 0.005, 10)
    for d in (-1, 1):
        rod(s, "steel", (0.001, 0.351 * d, 0.058), (0.001, 0.411 * d, 0.058), 0.039, 36)
        box(s, "black-metal", (0, 0.403 * d, -0.014), (0.08, 0.029, 0.172), bevel=0.009)
        box(s, "panel-brace", (0, 0.379 * d, -0.087), (0.085, 0.074, 0.021), bevel=0.004)
    finish(s, "shallow-bowl", g)
