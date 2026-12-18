"""Integrated photovoltaic and radiator blankets on the Dragon 2 trunk."""

finishes.update(
    {
        "pv-glass": ("21365a", 0.41, 0.224),
        "pv-cobalt": ("273959", 0.454, 0.249),
        "pv-interconnect": ("6d7280", 0.59, 0.292),
        "pv-bed": ("080e1c", 0.27, 0.43),
        "radiator": ("e7e7e3", 0.24, 0.36),
        "trunk-frame": ("353840", 0.61, 0.46),
        "trunk-blanket": ("6a6257", 0.719, 0.419),
    }
)

# Edge stations from the front elevation, in metres. The six-sided blade
# section tapers outboard. Keep a roll at the tip and a thicker root fillet.
BLADE = [
    (2.299, 0.198),
    (2.436, 0.223),
    (2.464, 0.238),
    (2.47, 0.267),
    (2.47, 1.485),
    (2.454, 1.589),
    (2.425, 1.692),
    (2.362, 1.845),
    (2.264, 2.07),
    (2.192, 2.25),
    (2.047, 2.61),
    (1.948, 2.88),
    (1.867, 3.06),
    (1.834, 3.183),
    (1.827, 3.24),
]


def d2_blade(parent, i, a):
    s = skin()
    rows = []
    for r, z in BLADE:
        w = min(1, max(0.04, (r - 1.8) / 0.36))
        t = 0.014 + 0.008 * w
        rows.append(
            [
                radial(a, 1.795 + u * (r - 1.795), z, x)
                for u, x in (
                    (0, -0.054),
                    (0.19, -0.039),
                    (0.96, -t),
                    (1, -t * 0.62),
                    (1, t * 0.62),
                    (0.96, t),
                    (0.19, 0.039),
                    (0, 0.054),
                )
            ]
        )
    loft(s, "ivory", rows, caps=True)
    for side in (-1, 1):
        # Solar glass faces +Y, including the rear faces of the lateral blades.
        key = "pv-glass" if side * sin(a) - cos(a) > 0 else "radiator"
        for zs in [
            [0.243, 0.272] + circle(0.332, 1.167, 14),
            [1.189] + [z for r, z in BLADE if 1.189 < z < 2.926] + [2.926],
        ]:
            skin_rows = []
            for z in zs:
                r = radius_at(BLADE, z)
                t = 0.014 + 0.008 * min(1, max(0.04, (r - 1.8) / 0.36))
                section = []
                for u in circle(0.20, 0.945, 10):
                    x = 0.044 + (t - 0.039) * (u - 0.19) / 0.77
                    section.append(radial(a, 1.795 + u * (r - 1.795), z, side * x))
                skin_rows.append(section[::(-side)])
            loft(s, key, skin_rows, False)
        for j in range(2 if key == "radiator" else 15):
            z = 0.415 + j * (0.765 if key == "radiator" else 0.166)
            r = radius_at(BLADE, z)
            rod(
                s,
                "ivory" if key == "radiator" else "pv-bed",
                radial(a, 1.795 + 0.216 * (r - 1.795), z, side * 0.044),
                radial(a, 1.795 + 0.939 * (r - 1.795), z, side * 0.026),
                0.004 if key == "radiator" else 0.0018,
                6,
            )
    for d in (-1, 1):
        q = a + 0.058 * d
        plate(s, "trunk-frame", q, 1.832, 1.506, 0.025, 2.954, 0.028, 0.009)
        plate(s, "steel", q, 1.837, 1.51, 0.009, 2.901, 0.019)
        for k in range(16):
            bolt(s, "titanium", q, 1.845, 0.13 + k * 0.179, 0.007, 0.004)
        tube(
            s,
            "trunk-frame",
            [
                radial(q, 1.83, 2.924),
                radial(q, 1.838, 3.067),
                radial(a + 0.031 * d, 1.836, 3.137),
                radial(a, 1.833, 3.155),
            ],
            0.012,
        )
    finish(s, "trunk-fin-" + str(i + 1), parent)


def d2_bay(trunk):
    bay = skin()
    turn(bay, "trunk-blanket", [(1.755, 3.554), (1.757, 0.025)], 176)
    for j in range(16):
        a = j * tau / 16
        plate(bay, "trunk-frame", a, 1.729, 1.77, 0.069, 3.521, 0.082, 0.008)
        plate(bay, "latch-alloy", a, 1.69, 1.77, 0.036, 3.521, 0.023)
        for z in (0.191, 1.013, 2.147, 3.104):
            plate(bay, "titanium", a, 1.691, z, 0.144, 0.182, 0.028, 0.014)
            for x in (-0.041, 0.041):
                bolt(bay, "rim", a, 1.66, z, 0.016, 0.029, x)
        if not j % 2:
            for d in (-1, 1):
                pipe(
                    bay,
                    "latch-alloy",
                    [
                        radial(a, 1.673, 0.111),
                        radial(a + 0.184 * d, 1.684, 0.521),
                        radial(a + 0.391 * d, 1.674, 0.893),
                    ],
                    0.023,
                )
            plate(bay, "brushed-aluminium", a, 1.623, 2.372, 0.277, 0.353, 0.166, 0.019)
            for n in range(6):
                plate(bay, "steel", a, 1.535, 2.28 + n * 0.038, 0.241, 0.009, 0.025)
    for z in (0.058, 0.913, 2.026, 3.398):
        ring(bay, "steel", 1.733, z, 0.029, 164)
    # Shallow domed underside of the capsule above the open payload volume.
    turn(bay, "carbon-satin", [(0, 3.108), (0.468, 3.136), (1.042, 3.228), (1.481, 3.39), (1.77, 3.59)], 144)
    for r, z in [(0.499, 3.124), (1.068, 3.22), (1.449, 3.348), (1.615, 3.445)]:
        ring(bay, "titanium", r, z, 0.017, 128)
    finish(bay, "payload-volume", trunk)


def d2_trunk(root, crew=True):
    trunk = node("unpressurized-trunk", root)
    s = skin()
    turn(
        s,
        "trunk-frame",
        [(1.758, 0), (1.809, 0), (1.818, 0.008), (1.818, 3.576), (1.837, 3.608), (1.758, 3.608)],
        240,
    )
    for z in (0.031, 3.554):
        band(s, "latch-alloy", 1.823, z, 0.042, 216)
        ring(s, "brushed-aluminium", 1.815, z, 0.017, 186)
    for i in range(96):
        a = tau * i / 96
        bolt(s, "steel", a, 1.822, 0.03, 0.009, 0.005)
        if i % 24 == 12:
            for z in (0.188, 3.416):
                plate(s, "trunk-frame", a, 1.822, z, 0.245, 0.336, 0.054, 0.016)
                plate(s, "steel", a, 1.851, z, 0.18, 0.224, 0.031, 0.016)
                for dx in (-0.058, 0.058):
                    for h in (-0.081, 0, 0.081):
                        bolt(s, "seal", a, 1.866, z + h, 0.018, 0.011, dx, 12)
                        bolt(s, "steel", a, 1.873, z + h, 0.011, 0.006, dx, 8)
    finish(s, "trunk-shell", trunk)
    d2_bay(trunk)
    blades = node("trunk-fins", trunk)
    for i, a in enumerate([pi / 2, -pi / 2] + ([0, pi] if crew else [])):
        d2_blade(blades, i, a)
    # Keep a narrow gap at the structural spars. Sections have independent
    # bus bars and individual curved cells, sharing the strip mesh in Blender.
    sun = node("solar-half", trunk)
    s = skin()
    step = pi / 20
    for j in range(20):
        a = -pi / 2 + step * (j + 0.5)
        arc = (a - step * 0.493, a + step * 0.493)
        band(s, "radiator", 1.829, 1.79, 3.461, 9, arc)
        for d in (-1, 1):
            band(
                s,
                "ivory",
                1.831,
                1.79,
                3.461,
                2,
                (a + 0.48 * step * d - 0.0015, a + 0.48 * step * d + 0.0015),
            )
        for z in (0.073, 3.506):
            bolt(s, "ivory", a, 1.827, z, 0.009, 0.009)
    finish(s, "radiator-half", trunk)
    for j in range(20):
        a = pi / 2 + step * (j + 0.5)
        if j:
            p = linked(master, sun, "pv-strip-" + str(j + 1))
            p.rotation_euler.z = a
            continue
        s = skin()
        band(s, "pv-bed", 1.824, 1.791, 3.462, 10, (-0.499 * step, 0.499 * step))
        for n in range(2):
            for i in range(26):
                z = 0.072 + 1.731 * n + (i + 0.5) * 0.06544
                for c in range(4):
                    t = (c - 1.5) * step * 0.2435
                    band(
                        s,
                        "pv-cobalt" if (c + 3 * i) % 11 == 0 else "pv-glass",
                        1.829,
                        z,
                        0.0637,
                        3,
                        (t - 0.01866, t + 0.01866),
                    )
            for c in range(4):
                a0 = (c - 1.5) * step * 0.2435
                for d in (-1, 1):
                    t = a0 + d * 0.0078
                    band(
                        s, "pv-interconnect", 1.8295, 0.923 + 1.731 * n, 1.699, 1, (t - 0.00025, t + 0.00025)
                    )
        master = finish(s, "pv-strip-1", sun, az=a, cellCount=208)
    return trunk
