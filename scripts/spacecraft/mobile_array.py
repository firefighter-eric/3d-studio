"""Sun-facing blankets on diamond yokes. Lengths projected from the 2025
illustration with a 2.7 m wide reference body. Internal layouts are illustrative.
"""


def mobile_tile(parent):
    s = skin()
    a, b = 10.9 / 15, 3.25 / 4
    box(s, "pv-base", (0, 0, 0), (a - 0.003, b - 0.003, 0.005), bevel=0.0012)
    box(s, "pv-reverse", (0, 0, -0.0024), (a - 0.005, b - 0.007, 0.002))
    for i in range(5):
        x = (i - 2) * (a - 0.011) / 5
        for j in range(6):
            y = (j - 2.5) * (b - 0.011) / 6
            # Carrier outline, blue silicon and three individual bus traces.
            tone = ("cell-glass", "cell-cobalt", "pv-mid", "cell-indigo")[(2 * i + j + j * i) % 4]
            u, v = (a - 0.011) / 10 - 0.0011, (b - 0.011) / 12 - 0.0011
            outline = [
                (-u + 0.008, -v),
                (u - 0.008, -v),
                (u, -v + 0.008),
                (u, v - 0.008),
                (u - 0.008, v),
                (-u + 0.008, v),
                (-u, v - 0.008),
                (-u, -v + 0.008),
            ]
            loft(
                s,
                tone,
                [[(x + p, y + q, z) for p, q in outline] for z in (0.00247, 0.00318)],
                smooth=False,
                caps=True,
            )
            for d in (-1, 0, 1):
                xx = x + 0.046 * d
                box(s, "contact", (xx, y, 0.0033), (0.00068, 2 * v, 0.00026))
                for k in (-1, 1):
                    box(s, "steel", (xx, y + k * (v - 0.004), 0.00352), (0.0015, 0.007, 0.00025))
                if j:
                    box(s, "titanium", (xx, y - v - 0.001, 0.00345), (0.00086, 0.004, 0.00034))
    for d in (-1, 1):
        x = d * (a / 2 - 0.004)
        y = d * (b / 2 - 0.004)
        box(s, "pv-base", (0, y, 0), (a - 0.001, 0.008, 0.009), bevel=0.0013)
        box(s, "edge-braid", (x, 0, 0), (0.008, b - 0.012, 0.0081), bevel=0.0012)
        box(s, "edge-braid", (d * (a / 2 - 0.0011), 0, 0), (0.003, b - 0.01, 0.005))
        for i in range(7):
            xx = (i - 3) * 0.105
            box(s, "panel-brace", (xx, y, 0.004), (0.027, 0.007, 0.0017))
            for p in (-1, 1):
                drum(s, "black-metal", 0.00151, 0.0047, 0.0051, 12, (xx + p * 0.01, y, 0))
        for j in range(2):
            box(s, "pv-base", (0, d * (j + 0.5) * 0.198, -0.0035), (a - 0.005, 0.0023, 0.00083))
    return finish(s, "mobile-tile", parent, cells=30)


def gimbal_bores(bus, d):
    s = skin()
    for a, b, r, key in (
        (1.292, 1.376, 0.093, "black-metal"),
        (1.36, 1.385, 0.099, "edge-braid"),
        (1.377, 1.42, 0.066, "panel-brace"),
        (1.41, 1.439, 0.051, "steel"),
    ):
        rod(s, key, (a, 0, 0.026), (b, 0, 0.026), r, 52)
    for i in range(12):
        p = tau * i / 12
        y, z = 0.082 * sin(p), 0.026 + 0.082 * cos(p)
        rod(s, "steel", (1.38, y, z), (1.392, y, z), 0.0072, 16)
        rod(s, "carbon", (1.391, y, z), (1.393, y, z), 0.004, 6)
    box(s, "black-metal", (1.302, 0, -0.044), (0.101, 0.25, 0.177), bevel=0.012)
    finish(s, "roll-stator", bus, (0, 0, 0), pi if d < 0 else 0)


def mobile_frame(rotor):
    s = skin()
    for a, b, r, key in (
        (-0.00599, 0.029, 0.053, "black-metal"),
        (0.012, 0.044, 0.059, "titanium"),
        (0.04, 0.11, 0.039, "panel-brace"),
    ):
        rod(s, key, (a, 0, 0), (b, 0, 0), r, 48)
    for d in (-1, 1):
        # Long edges of the inner rhombus are straight in the official illustration.
        a = (0.089, d * 0.019, 0)
        b = (1.128, d * 0.365, 0)
        c = (2.213, d * 0.021, 0)
        for p, q in ((a, b), (b, c)):
            for k in (-1, 1):
                t = Vector((0, 0, k * 0.009))
                rod(s, "edge-braid", Vector(p) + t, Vector(q) + t, 0.007, 14)
            for i in range(28):
                u = Vector((0, 0, (-1) ** i * 0.009))
                rod(
                    s,
                    "titanium",
                    Vector(p).lerp(Vector(q), i / 28) + u,
                    Vector(p).lerp(Vector(q), (i + 1) / 28) - u,
                    0.0029,
                    8,
                )
            rod(s, "black-metal", Vector(p).lerp(Vector(q), 0.47), Vector(p).lerp(Vector(q), 0.53), 0.016, 18)
        for v in (a, b, c):
            drum(s, "panel-brace", 0.029, -0.022, 0.022, 40, v, 0.002)
            for side in (-1, 1):
                drum(s, "steel", 0.018, 0.022 * side - 0.003, 0.022 * side + 0.003, 36, v, 0.001)
                drum(s, "carbon", 0.009, 0.025 * side - 0.001, 0.025 * side + 0.001, 6, v)
        path = [
            (0.044, d * 0.023, -0.034),
            (0.127, d * 0.04, -0.028),
            (1.1, d * 0.362, -0.026),
            (1.134, d * 0.366, -0.028),
            (1.23, d * 0.341, -0.019),
            (2.149, d * 0.042, -0.023),
            (2.268, d * 0.052, -0.027),
        ]
        pipe(s, "carbon", path, 0.0048)
        box(s, "black-metal", (2.244, d * 0.052, -0.016), (0.097, 0.065, 0.053), bevel=0.005)
        rod(s, "steel", (2.23, d * 0.052, -0.045), (2.23, d * 0.052, 0.019), 0.008, 22)
    box(s, "panel-brace", (2.267, 0, -0.018), (0.031, 3.276, 0.032), bevel=0.005)
    box(s, "black-metal", (13.145, 0, -0.012), (0.019, 3.254, 0.02), bevel=0.004)
    for j in range(5):
        y = (j - 2) * 0.8125
        box(s, "edge-braid" if j % 2 == 0 else "panel-brace", (7.705, y, -0.001), (10.9, 0.007, 0.006))
        for x in (2.27, 13.144):
            box(s, "titanium", (x, y, -0.006), (0.024, 0.044, 0.017), bevel=0.003)
            drum(s, "carbon", 0.005, 0.001, 0.005, 16, (x, y, 0))
    finish(s, "diamond-yoke", rotor)


def mobile_blankets(bus):
    for d in (-1, 1):
        gimbal_bores(bus, d)
        rotor = node(
            "west-array" if d < 0 else "east-array",
            bus,
            (1.445 * d, 0, 0.026),
            pi if d < 0 else 0,
            solarTurn=d * 0.799,
        )
        mobile_frame(rotor)
        grid = node("pv-course", rotor, (2.255, 0, 0), rows=15, columns=4)
        for j in range(4):
            for i in range(15):
                if d < 0 and i == 0 and j == 0:
                    part = mobile_tile(grid)
                    tile = part
                else:
                    part = linked(tile, grid, "mobile-tile-" + str(i + 15 * j + 1))
                part.location = ((i + 0.5) * 10.9 / 15, (j - 1.5) * 0.8125, 0)


def mobile_satellite(root):
    bus = node("mobile-chassis", root, (0, 0, 6.088))
    bus.rotation_euler.x = pi / 2
    mobile_core(bus)
    end_hardware(bus)
    relay_bowl(bus)
    phone_array(bus)
    mobile_blankets(bus)
