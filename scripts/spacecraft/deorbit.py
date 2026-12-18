"""USDV as illustrated in July 2024, in the docked configuration without the ISS."""

finishes.update(
    {
        "dv-blanket": ("e5e6e9", 0.137, 0.451),
        "dv-arm": ("dddeda", 0.489, 0.294),
        "dv-ridges": ("adaeb2", 0.45, 0.443),
        "dv-solar": ("313344", 0.397, 0.275),
        "dv-cell": ("1d304e", 0.391, 0.219),
        "dv-grid": ("c59891", 0.28, 0.361),
        "dv-trace": ("8998a9", 0.685, 0.29),
        "dv-flex": ("817883", 0.167, 0.501),
        "dv-nozzle": ("585969", 0.664, 0.261),
        "dv-rim": ("d4d7dc", 0.673, 0.29),
    }
)

DV_HEIGHT = 7.416
DV_AXIS = 4.69


def deorbit_draco(parent):
    # Silhouette from the 2024 illustration. Mouth, rolled lip and dark recess.
    s = skin()
    turn(
        s,
        "dv-nozzle",
        [
            (0.029, 0.176),
            (0.034, 0.121),
            (0.051, 0.043),
            (0.061, 0.003),
            (0.066, 0),
            (0.071, 0.006),
            (0.07, 0.014),
            (0.06, 0.055),
            (0.053, 0.11),
            (0.051, 0.153),
            (0.049, 0.184),
            (0.069, 0.191),
            (0.068, 0.235),
        ],
        68,
    )
    turn(s, "shadow", [(0, 0.207), (0.02, 0.184), (0.029, 0.176)], 68)
    ring(s, "dv-rim", 0.065, 0.004, 0.0036, 68, 8)
    for h, r in ((0.149, 0.052), (0.19, 0.069), (0.207, 0.074)):
        ring(s, "steel", r, h, 0.0032, 48)
    drum(s, "titanium", 0.104, 0.215, 0.279, 50, bevel=0.005)
    for j in range(8):
        pos = radial(j * tau / 8, 0.087, 0)
        drum(s, "rim", 0.008, 0.209, 0.217, 6, pos)
    return finish(s, "dv-draco-01", parent, radial(0, 1.51, 0))


def propulsion_end(bus):
    s = skin()
    drum(s, "engine-alloy", 1.795, 0.249, 0.351, 188, bevel=0.025)
    drum(s, "dv-ridges", 1.307, 0.239, 0.26, 176, bevel=0.009)
    turn(
        s,
        "brushed-aluminium",
        [(0, 0.16), (0.16, 0.162), (0.412, 0.17), (0.629, 0.215), (0.74, 0.225), (0.768, 0.249)],
        116,
    )
    ring(s, "dv-rim", 1.808, 0.224, 0.011, 182)
    ring(s, "titanium", 1.684, 0.248, 0.019, 164)
    ring(s, "dv-rim", 1.334, 0.249, 0.023, 164)
    ring(s, "seal", 0.794, 0.238, 0.011, 152)
    for i in range(30):
        a = (i + 0.5) * tau / 30
        rod(s, "dv-rim", radial(a, 1.315, 0.249), radial(a, 1.716, 0.248), 0.015)
        for r in (1.374, 1.65, 1.761):
            drum(s, "steel", 0.012, 0.224, 0.248, 8, radial(a, r, 0))
        if i % 2:
            continue
        arc = (a - 0.202, a + 0.202)
        turn(
            s,
            "dv-blanket",
            [(0.806, 0.24), (0.831, 0.225), (0.993, 0.221), (1.27, 0.229), (1.296, 0.243)],
            14,
            arc=arc,
        )
        for d in (-1, 1):
            tube(
                s,
                "dv-rim",
                [radial(a + d * 0.199, r, h) for r, h in ((0.824, 0.226), (0.993, 0.22), (1.27, 0.229))],
                0.009,
                8,
            )
        drum(s, "titanium", 0.023, 0.217, 0.233, 10, radial(a, 1.215, 0))
    finish(s, "dv-aft-panel", bus)
    # The near edge shows an even pitch. Rear details and the hidden side are inferred.
    group = node("deorbit-array", bus, engineCount=30)
    jet = deorbit_draco(group)
    for i in range(1, 30):
        a = i * tau / 30
        copy = linked(jet, group, "dv-draco-" + ("0" if i < 9 else "") + str(i + 1))
        copy.location = radial(a, 1.51, 0)
        copy.rotation_euler.z = a


def trunk_surface(bus):
    s = skin()
    turn(
        s,
        "dv-blanket",
        [
            (1.76, 0.253),
            (1.772, 0.222),
            (1.799, 0.216),
            (1.818, 0.232),
            (1.824, 0.249),
            (1.825, 0.296),
            (1.825, 7.378),
            (1.818, 7.412),
            (1.795, 7.437),
        ],
        226,
    )
    for z in (0.244, 7.361, 7.403):
        ring(s, "dv-ridges", 1.825, z, 0.005, 214)
    # Two rows of paired openings around the tail, dark inspection fittings,
    # and paired white connections along the two sides of the wing root.
    for j in range(10):
        a = j * tau / 10 - 0.036
        for z in (0.433, 0.62):
            bolt(s, "dv-ridges", a, 1.827, z, 0.063, 0.006, n=32)
            bolt(s, "brushed-aluminium", a, 1.83, z, 0.055, 0.007, n=32)
            bolt(s, "titanium", a, 1.833, z, 0.042, 0.008, n=32)
        if not j % 2:
            plate(s, "dv-ridges", a + 0.392, 1.834, 0.343, 0.424, 0.225, 0.022, 0.018)
            for sign in (-1, 1):
                for k in range(4):
                    bolt(
                        s,
                        "titanium",
                        a + 0.392,
                        1.848,
                        0.343 + sign * 0.058,
                        0.015,
                        0.011,
                        (k - 1.5) * 0.085,
                        n=10,
                    )
    for d in (-1, 1):
        a = d * pi / 2
        for z in (3.104, 6.214):
            plate(s, "dv-arm", a - 0.097 * d, 1.854, z, 0.181, 0.168, 0.068, 0.028)
            bolt(s, "ceramic-white", a - 0.097 * d, 1.881, z, 0.063, 0.068, n=26)
            bolt(s, "steel", a - 0.097 * d, 1.94, z, 0.031, 0.013, n=24)
        for j in range(10):
            q = a - pi / 2 + (j + 0.5) * pi / 10
            band(s, "enamel", 1.826, 3.872, 6.941, 1, (q - 0.0014, q + 0.0014))
    finish(s, "extended-service-module", bus)
    # Curved dark cells in the strip running behind the roots in the rendering.
    for j in range(20):
        step = pi / 20
        a = pi / 2 + (j + 0.5) * step
        if j:
            linked(master, bus, "dv-strip-" + str(j + 1)).rotation_euler.z = a
            continue
        s = skin()
        band(s, "seal", 1.829, 4.165, 6.312, 9, (-0.0785, 0.0785))
        for row in range(76):
            z = 1.066 + row * 0.0824
            for k in range(4):
                q = (k - 1.5) * 0.0388
                band(
                    s,
                    "dv-solar" if (k + row) % 7 else "dv-cell",
                    1.834,
                    z,
                    0.079,
                    3,
                    (q - 0.01845, q + 0.01845),
                )
        for z in (1.024, 2.59, 4.156, 5.722, 7.29):
            band(s, "dv-ridges", 1.836, z, 0.019, 12, (-0.0785, 0.0785))
        master = finish(s, "dv-strip-1", bus, az=a)


DV_PITCH = 0.55
DV_STRIP = 0.8675


def solar_band():
    # One 4-panel row. Keep chamfered wafer corners separate from the rear blanket.
    s = skin()
    box(s, "dv-grid", (0, 0, 0), (0.55, 0.027, 3.48), bevel=0.006)
    for p in range(4):
        base = (p - 1.5) * DV_STRIP
        box(s, "dv-flex", (0, -0.016, base), (0.508, 0.012, 0.823), bevel=0.005)
        box(s, "seal", (0, 0.014, base), (0.513, 0.007, 0.836))
        for j in range(5):
            x = (j - 2) * 0.1008
            for i in range(8):
                z = base + (i - 3.5) * 0.102
                material = "dv-solar" if (2 * i + 3 * j + p) % 7 else "dv-cell"
                start = len(s["v"])
                s["v"].extend(
                    [
                        (x + u, 0.018, z + v)
                        for u, v in [
                            (-0.049, -0.044),
                            (-0.043, -0.05),
                            (0.043, -0.05),
                            (0.049, -0.044),
                            (0.049, 0.044),
                            (0.043, 0.05),
                            (-0.043, 0.05),
                            (-0.049, 0.044),
                        ]
                    ]
                )
                face(s, material, list(range(start, start + 8))[::-1])
            for d in (-1, 1):
                xx = x + d * 0.0251
                start = len(s["v"])
                s["v"].extend(
                    [
                        (xx + u, 0.01822, base + v)
                        for u, v in [
                            (-0.00062, -0.411),
                            (-0.00062, 0.411),
                            (0.00062, 0.411),
                            (0.00062, -0.411),
                        ]
                    ]
                )
                face(s, "dv-trace", list(range(start, start + 4)))
        for d in (-1, 1):
            rod(s, "brass", (-0.239, 0.018, base + d * 0.412), (0.239, 0.018, base + d * 0.412), 0.0018, 7)
            box(s, "dv-arm", (0.248 * d, -0.022, base + 0.425), (0.032, 0.016, 0.027), bevel=0.003)
    return s


def solar_wings(bus):
    for d, side in [(-1, "port"), (1, "starboard")]:
        a = d * pi / 2
        s = skin()
        plate(s, "dv-arm", a, 1.856, DV_AXIS, 0.441, 0.521, 0.108, 0.045)
        for r, w, l, k in (
            (1.91, 0.168, 0.118, "steel"),
            (1.96, 0.122, 0.103, "titanium"),
            (2, 0.084, 0.065, "brass"),
        ):
            bolt(s, k, a, r, DV_AXIS, w, l, n=64)
        for j in range(10):
            b = j * tau / 10
            bolt(s, "titanium", a, 1.905, DV_AXIS + 0.209 * sin(b), 0.016, 0.019, 0.168 * cos(b), 10)
        finish(s, "dv-fairlead-" + side, bus)
        pivot = node("solar-pivot-" + side, bus, (d * 2, 0, DV_AXIS), panels=64)
        s = skin()
        rod(s, "brushed-aluminium", (d * 0.012, 0, 0), (d * 0.356, 0, 0), 0.082, 46)
        for r in (0.058, 0.087, 0.182, 0.204):
            rod(s, "titanium", (r * d, 0, 0), ((r + 0.012) * d, 0, 0), 0.093, 50)
        for k in (-1, 1):
            rod(s, "brass", (0.288 * d, 0, 0), (0.353 * d, -0.061, 0.257 * k), 0.035, 24)
            rod(s, "dv-arm", (0.323 * d, 0, 0.141 * k), (0.361 * d, 0, 1.032 * k), 0.018, 16)
            rod(s, "dv-arm", (0.34 * d, -0.136, k * 0.089), (0.358 * d, 0.02, k * 0.089), 0.032, 18)
        box(s, "dv-arm", (0.325 * d, 0, 0), (0.066, 0.075, 3.484), bevel=0.017)
        box(s, "dv-arm", (9.153 * d, 0, 0), (0.094, 0.061, 3.48), bevel=0.016)
        for k in (-1, 1):
            for y in (-0.014, 0.014):
                rod(s, "dv-ridges", (0.326 * d, y, 1.738 * k), (9.152 * d, y, 1.738 * k), 0.011, 10)
        # The back of each wing in the original artwork has a narrow unfolding truss.
        for j in range(4):
            x0 = 0.353 + j * 2.188
            for k in (-1, 1):
                y = -0.153 + 0.013 * k
                rod(s, "dv-arm", (x0 * d, y, 0), ((x0 + 1.094) * d, y, 0.336 * k), 0.0185, 16)
                rod(s, "dv-arm", ((x0 + 1.094) * d, y, 0.336 * k), ((x0 + 2.188) * d, y, 0), 0.0185, 16)
                x = (x0 + 1.094) * d
                rod(s, "titanium", (x, y - 0.021, 0.336 * k), (x, y + 0.021, 0.336 * k), 0.029, 24)
                rod(s, "dv-arm", (x, -0.14, 0.336 * k), (x, -0.016, 0.315 * k), 0.012)
            h = x0 * d
            box(s, "engine-alloy", (h, -0.097, 0), (0.066, 0.153, 0.072), bevel=0.01)
            rod(s, "dv-arm", (h, -0.194, 0), (h, -0.131, 0), 0.029, 24)
            rod(s, "brass", (h, -0.203, 0), (h, -0.188, 0), 0.018, 20)
            rod(s, "carbon-satin", (h, -0.055, 0), ((x0 + 2.188) * d, -0.055, 0), 0.009)
        finish(s, "dv-array-spine-" + side, pivot)
        for j in range(16):
            name = side + "-row-" + str(j + 1)
            at = (d * (0.352 + (j + 0.5) * DV_PITCH), 0, 0)
            if d < 0 and j == 0:
                panel = finish(solar_band(), name, pivot, at, cells=160)
            else:
                linked(panel, pivot, name).location = at


def dv_decorate(capsule):
    ink = skin()
    spacex(ink, 0, 1.509, 6.658, 0.194, False, "navy", "ceramic-white")
    dragon_badge(ink, 0)
    for a in (0, pi):
        flag(ink, a - 1.058, 1.508, 5.754, 0.451)
        # Rounded red strokes on the raised cheeks in the mission illustration.
        for dx, stroke in [
            (
                -0.179,
                [(0, -0.042), (0, 0.047), (0.018, 0.047), (0.061, -0.039), (0.077, -0.039), (0.077, 0.044)],
            ),
            (-0.084, [(0, -0.043), (0.033, 0.043), (0.048, 0.043), (0.08, -0.043)]),
            (
                0.010,
                [
                    (0, -0.042),
                    (0.061, -0.042),
                    (0.072, -0.032),
                    (0.072, -0.012),
                    (0.061, 0),
                    (0.015, 0),
                    (0, 0.011),
                    (0, 0.031),
                    (0.011, 0.042),
                    (0.074, 0.042),
                ],
            ),
            (0.099, [(0, -0.043), (0.032, 0.043), (0.049, 0.043), (0.081, -0.043)]),
        ]:
            pipe(
                ink,
                "red",
                [radial(a + 1.058 + (dx + x) / 1.56, 1.513, 5.754 + y) for x, y in stroke],
                0.0093,
                10,
            )
    ink["v"] = [
        (x * f, y * f, z)
        for x, y, z in ink["v"]
        for f in [1 + (radius_at(D2_PROFILE, z) - 1.5) / sqrt(x * x + y * y)]
    ]
    finish_capsule(ink, "dv-flight-markings", capsule)
    s = skin()
    for a in (pi / 2, -pi / 2):
        for d in (-1, 1):
            arc = a + d * 0.735
            capsule_lid(s, D2_PROFILE, arc, 5.788, 0.26, 0.44, 0.123, "ivory", "ceramic-white")
            for i in range(16):
                z = 4.01 + i * 0.099
                bolt(s, "ivory", a + d * 0.036, radius_at(D2_PROFILE, z) - 0.001, z, 0.01, 0.012, n=8)
            panel_line(s, "ivory", a, [(d * 0.021, 4.04), (d * 0.013, 5.65), (0, 6.1)], 0.004, 0.004)
        for z in (4.217, 5.264):
            capsule_lid(s, D2_PROFILE, a, z, 0.164, 0.153, 0.035, "ivory", "ceramic-white")
    # Fairing on the interface of the modified service section and the capsule.
    a = 0.369
    plate(s, "ivory", a, 1.916, 3.601, 0.51, 0.526, 0.275, 0.069)
    plate(s, "dv-ridges", a, 2.025, 3.614, 0.451, 0.545, 0.102, 0.044)
    plate(s, "ceramic-white", a, 1.995, 3.734, 0.436, 0.748, 0.223, 0.064)
    plate(s, "dv-ridges", a, 2.103, 3.744, 0.357, 0.021, 0.011)
    for d in (-1, 1):
        bolt(s, "titanium", a, 2.104, 3.546, 0.024, 0.012, d * 0.083, 22)
        bolt(s, "ivory", a, 2.108, 3.546, 0.017, 0.009, d * 0.083, 16)
    finish_capsule(s, "dv-cargo-cheeks", capsule)


def us_deorbit(root):
    bus = node("propulsion-section", root)
    trunk_surface(bus)
    propulsion_end(bus)
    solar_wings(bus)
    capsule = node("dragon-capsule", root, (0, 0, DV_HEIGHT - 3.6), resupply=True)
    d2_hull(capsule, False)
    d2_doors(capsule, False)
    dv_decorate(capsule)
    deck = node("docking-system", capsule)
    docking_deck(deck)
    docking_collar(deck)
