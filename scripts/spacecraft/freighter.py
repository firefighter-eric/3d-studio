"""COTS 2+ approaching the ISS on May 25, 2012, without launch covers."""

D1_PROFILE = [
    (1.806, 0.243),
    (1.825, 0.267),
    (1.83, 0.329),
    (1.83, 0.432),
    (1.562, 1.408),
    (1.559, 1.467),
    (1.532, 1.537),
    (1.171, 2.722),
    (1.117, 2.896),
    (1.069, 2.966),
    (1.013, 2.997),
]
BAY_HALF = 0.267


def d1_port(s, a, half, z, oval, sgn):
    # Build the surrounding ceramic patch down to the lip. There is no
    # cylinder behind the openings, so the rim silhouettes survive grazing views.
    angles = [tau * i / 48 for i in range(48)]

    def edge(t):
        c, b = cos(t), sin(t)
        d = max(abs(c), abs(b))
        return half * c / d, 0.92 + 0.488 * b / d

    def rim(t, size, lateral=0):
        w = 0.087 if oval else 0.098
        h = 0.165 if oval else 0.105
        return (w * size * cos(t) + lateral) / radius_at(D1_PROFILE, z), z + size * h * sin(t)

    rows = []
    outer = 1.278 if oval else 1.104
    for f in circle(0, 1, 6):
        row = []
        for t in angles:
            x0, z0 = edge(t)
            x1, z1 = rim(t, outer)
            h = z0 + (z1 - z0) * f
            row.append(radial(a + x0 + (x1 - x0) * f, radius_at(D1_PROFILE, h), h))
        rows.append(row)
    loft(s, "capsule-ceramic", rows)
    profile = [
        (outer, 0, 0),
        (outer - 0.03, 0.002, 0),
        (1.011, 0.008, 0),
        (0.973, 0.003, 0),
        (0.928, -0.009, 0),
        (0.821, -0.058, 0.011),
        (0.655, -0.154, 0.041),
        (0.517, -0.211, 0.05),
        (0.419, -0.223, 0.05),
        (0.312, -0.298, 0.055),
    ]
    coats = [
        "insulation-tape",
        "rust-seal" if oval else "capsule-silk",
        "latch-alloy",
        "charred-rim" if oval else "insulation-tape",
        "steel" if oval else "latch-alloy",
        "charred-rim" if oval else "latch-alloy",
        "engine-alloy",
        "titanium",
        "seal",
    ]
    last = rows[-1]
    for k, (size, depth, dx) in enumerate(profile[1:]):
        ringrow = []
        for t in angles:
            x, h = rim(t, size, dx * sgn)
            ringrow.append(radial(a + x, radius_at(D1_PROFILE, h) + depth, h))
        loft(s, coats[k], [last, ringrow])
        last = ringrow
    loft(s, "shadow", [last, [radial(a, radius_at(D1_PROFILE, z) - 0.318, z)]])


def d1_thermal_shell(capsule):
    s = skin()
    turn(
        s,
        "carbon",
        [(0, 0), (0.616, 0.019), (1.255, 0.074), (1.643, 0.136), (1.78, 0.199), (1.802, 0.26)],
        192,
    )
    turn(
        s,
        "latch-alloy",
        [
            (1.672, 0.163),
            (1.739, 0.084),
            (1.788, 0.066),
            (1.812, 0.073),
            (1.813, 0.164),
            (1.805, 0.184),
            (1.804, 0.25),
        ],
        192,
    )
    for i in range(48):
        a = i * pi / 24
        band(s, "brushed-aluminium", 1.814, 0.127, 0.093, 6, (a - 0.002, a + 0.002))
        bolt(s, "titanium", a, 1.812, 0.111, 0.009, 0.006)
    ring(s, "rust-seal", 1.811, 0.185, 0.008, 184)
    turn(s, "capsule-ceramic", D1_PROFILE[:4], 192)
    turn(s, "capsule-ceramic", D1_PROFILE[4:] + [(0.929, 2.997)], 192)
    for z, key, r in [
        (0.32, "capsule-silk", 0.009),
        (1.424, "insulation-tape", 0.014),
        (1.453, "capsule-silk", 0.016),
        (2.826, "insulation-tape", 0.009),
    ]:
        ring(s, key, radius_at(D1_PROFILE, z), z, r, 184)
    for j in range(12):
        a = tau * (j + 0.5) / 12
        tube(s, "insulation-tape", [radial(a, r - 0.004, z) for r, z in D1_PROFILE[4:]], 0.009, 7)
        for z in (1.571, 2.766):
            bolt(s, "capsule-silk", a, radius_at(D1_PROFILE, z) - 0.004, z, 0.014, 0.012, 0, 10)
    for i in range(4):
        a = i * pi / 2
        end = BAY_HALF if i == 0 else 0.374
        if i:
            turn(s, "capsule-ceramic", D1_PROFILE[3:5], 48, arc=(a - end, a + end))
        for x, y in ((a + end, a + 0.416), (a - 0.416, a - end)):
            turn(s, "capsule-ceramic", D1_PROFILE[3:5], 12, arc=(x, y))
    for d in (-1, 1):
        a = d * pi / 2
        capsule_lid(s, D1_PROFILE, a, 2.102, 1.187, 1.172, 0.138, "insulation-tape")
        capsule_lid(s, D1_PROFILE, a, 0.91, 1.16, 0.773, 0.112, "insulation-tape", "capsule-ceramic")
        for t in (-1, 1):
            capsule_lid(s, D1_PROFILE, a + t * 0.622, 2.284, 0.392, 0.674, 0.095, "insulation-tape")
    capsule_lid(s, D1_PROFILE, pi, 1.651, 1.061, 1.782, 0.143, "latch-alloy")
    capsule_lid(s, D1_PROFILE, 0, 1.888, 0.837, 0.826, 0.096, "rust-seal")
    for j in range(12):
        a = j * pi / 6
        wrap_patch(s, "capsule-silk", D1_PROFILE, a, 2.647, 0.384, 0.128, 0.031, 0.013, 0.009)
    finish(s, "thermal-shell-and-heat-shield", capsule)
    s = skin()
    for k in range(4):
        n = 5 if k in (0, 3) else 4
        half = (pi / 2 - 0.832) / (2 * n)
        for j in range(n):
            i = j if k in (0, 2) else n - j - 1
            a = k * pi / 2 + 0.416 + (2 * j + 1) * half
            d1_port(s, a, half, (0.836, 1.069, 0.841, 0.897, 1.146)[i], i in (1, 2, 4), -1 if j < 2 else 1)
    finish(s, "draco-recesses", capsule, nozzles=18)


def grapple_bay(capsule):
    s = skin()
    # Bridge the rectangular opening to the corner radii of the dark recess.
    # Parameterise every rim with the same winding to avoid folded corners.
    angles = [tau * j / 128 for j in range(128)]
    layers = []
    for inset, roundness, depth in [
        (0, 0, 0),
        (0.004, 0.141, 0.003),
        (0.022, 0.192, 0.016),
        (0.041, 0.221, 0.025),
        (0.054, 0.243, 0.009),
        (0.065, 0.252, -0.016),
        (0.076, 0.266, -0.073),
        (0.082, 0.277, -0.127),
    ]:
        edge = []
        for t in angles:
            p, q = cos(t), sin(t)
            d = max(abs(p), abs(q))
            w = (1 - roundness) / d + roundness
            z = 0.92 + q * w * (0.488 - inset)
            a = p * w * (BAY_HALF - inset / 1.752)
            edge.append(radial(a, radius_at(D1_PROFILE, z) + depth, z))
        layers.append(edge)
    for i, key in enumerate(
        ("capsule-ceramic", "capsule-silk", "rust-seal", "latch-alloy", "seal", "engine-alloy", "carbon")
    ):
        loft(s, key, layers[i : i + 2])
    aft = [(x, -1.307, z) for x, y, z in layers[-1]]
    loft(s, "seal", [layers[-1], aft])
    loft(s, "shadow", [aft, [(0, -1.307, 0.92)]])
    for d in (-1, 1):
        x = 0.294 * d
        box(s, "engine-alloy", (x, -1.34, 0.882), (0.084, 0.066, 0.62), bevel=0.015)
        for z in (0.719, 1.203):
            bolt(s, "titanium", 0, 1.369, z, 0.052, 0.105, x, 26)
            bolt(s, "seal", 0, 1.473, z, 0.045, 0.012, x, 24)
            bolt(s, "optical-port", 0, 1.485, z, 0.03, 0.003, x, 24)
        for t in (-1, 1):
            x1 = x + t * 0.043
            pipe(
                s,
                "steel",
                [
                    (x1, -1.36, 0.641),
                    (x1, -1.473, 0.679),
                    (x1, -1.487, 0.935),
                    (x1 * 0.6, -1.49, 1.238),
                    (x1 * 0.3, -1.431, 1.274),
                ],
                0.013,
                8,
            )
        for z in (0.724, 1.18):
            rod(s, "brushed-aluminium", (x, -1.354, z), (0, -1.646, 0.973), 0.029, 16)
    finish(s, "open-instrument-bay", capsule)
    s = skin()
    foil_sheet(s, "foil-silver", 0.67, 0.678, 0.065, origin, 42, 0.0061)
    insulation = finish(s, "bay-insulation", capsule, (0, -1.418, 0.956))
    insulation.rotation_euler.x = pi / 2
    s = skin()
    # Three guide horns stand off the circular grapple plate.
    for key, r, y0, y1 in (
        ("steel", 0.129, 1.321, 1.591),
        ("titanium", 0.189, 1.569, 1.636),
        ("seal", 0.246, 1.631, 1.667),
        ("latch-alloy", 0.254, 1.662, 1.687),
        ("engine-alloy", 0.075, 1.684, 1.733),
        ("brass", 0.025, 1.728, 1.914),
        ("latch-alloy", 0.039, 1.902, 1.931),
    ):
        bolt(s, key, 0, y0, 0.99, r, y1 - y0, 0, 72)
    for k in range(3):
        a = k * tau / 3 + 0.077
        start = (0.042 * sin(a), -1.722, 0.99 + 0.042 * cos(a))
        finish_pt = (0.142 * sin(a), -1.698, 0.99 + 0.142 * cos(a))
        rod(s, "brass", start, finish_pt, 0.021, 16)
        bolt(s, "steel", 0, 1.681, finish_pt[2], 0.028, 0.023, finish_pt[0], 12)
    for k in range(12):
        a = tau * k / 12
        bolt(s, "engine-alloy", 0, 1.686, 0.99 + 0.22 * cos(a), 0.008, 0.004, 0.22 * sin(a))
    finish(s, "grapple-fixture", capsule)


def common_berthing_ring(capsule):
    # Passive Common Berthing Mechanism viewed by the Expedition 31 crew.
    s = skin()
    turn(
        s,
        "insulation-tape",
        [(0, 2.753), (0.754, 2.753), (0.907, 2.862), (0.928, 2.956), (0.928, 2.986), (0.947, 3.024)],
        176,
    )
    turn(
        s,
        "latch-alloy",
        [
            (0.948, 2.893),
            (0.981, 2.934),
            (0.997, 3.009),
            (0.995, 3.08),
            (0.979, 3.11),
            (0.904, 3.111),
            (0.899, 3.102),
            (0.899, 2.894),
        ],
        176,
    )
    drum(s, "insulation-tape", 0.918, 2.707, 2.765, 160)
    ring(s, "rust-seal", 0.91, 2.981, 0.012, 156)
    for r in (0.913, 0.939, 0.966):
        ring(s, "brushed-aluminium", r, 3.111, 0.009, 160, 8)
    for j in range(16):
        a = (j + 0.5) * pi / 8
        plate(s, "brushed-aluminium", a, 0.996, 3.023, 0.133, 0.123, 0.049, 0.008)
        for h in (3.001, 3.037, 3.073):
            plate(s, "latch-alloy", a, 1.023, h, 0.102, 0.012, 0.014, 0.003)
        at = radial(a, 0.942, 0)
        drum(s, "latch-alloy", 0.049, 3.096, 3.124, 24, at, 0.006)
        drum(s, "shadow", 0.025, 3.119, 3.126, 28, at)
        drum(s, "titanium", 0.015, 3.121, 3.128, 8, at)
        for sign in (-1, 1):
            drum(s, "brass", 0.009, 3.108, 3.122, 9, radial(a + sign * 0.076, 0.946, 0))
        if j % 4 == 0:
            for dz, w, r in ((0, 0.134, 0.872), (0.072, 0.071, 0.853)):
                plate(s, "titanium", a, r, 3.046 + dz, w, 0.102, 0.137, 0.013)
            plate(s, "brushed-aluminium", a, 0.798, 3.123, 0.049, 0.112, 0.062, 0.013)
    for j in range(32):
        a = (j + 0.5) * tau / 32
        at = radial(a, 0.847, 0)
        drum(s, "titanium", 0.006, 2.762, 2.769, 8, at)
    for side in (-1, 1):
        a = side * 0.448
        wrap_patch(s, "engine-alloy", D1_PROFILE, a, 2.881, 0.173, 0.124, 0.012, 0.019)
        wrap_patch(s, "shadow", D1_PROFILE, a, 2.881, 0.15, 0.104, 0.009, 0.022)
        for d in (-1, 1):
            bolt(s, "latch-alloy", a, 1.141, 2.88, 0.013, 0.025, d * 0.044, 12)
    finish(s, "cbm-ring", capsule, keepers=16)
    s = skin()
    w, h = 1.318, 1.318
    # A low square opening with rounded corners under the circular flange.
    for side in (-1, 1):
        box(s, "latch-alloy", (side * 0.663, 0, 2.856), (0.065, 1.021, 0.163), bevel=0.023)
        box(s, "steel", (0, side * 0.663, 2.856), (1.014, 0.065, 0.163), bevel=0.023)
    foil_sheet(s, "foil-gold", w, h, 0.178, (0, 0, 2.797), 80, 0.0052)
    # Dark crossing tape, paired stitches and the two silver tabs below the window.
    for k in (-3, -2, -1, 1, 2, 3):
        t = k * w / 8
        length = 0.565 if abs(k) == 3 else 0.626
        for d in (0, 1):

            def seam_pt(q, r):
                c = t + r + 0.0014 * sin(44 * q + k)
                return (q, c, 2.798) if d else (c, q, 2.798)

            for side in (-1, 1):
                tube(s, "copper", [seam_pt(q, side * 0.0035) for q in circle(-length, length, 54)], 0.0035, 7)
            for i in range(32):
                off = -length + (2 * i + 1) * length / 32
                rod(s, "brass", seam_pt(off, -0.0057), seam_pt(off, 0.0057), 0.0016, 5)
    for k in range(2):
        box(s, "foil-silver", (0.004, -0.394 - k * 0.084, 2.807), (0.16, 0.072, 0.009), bevel=0.003)
    edge = round_loop(w - 0.033, h - 0.033, 0.179, 12)
    tube(s, "copper", [(x, y, 2.8) for x, y in edge + [edge[0]]], 0.011, 8)
    for r, z0, z1, key in (
        (0.152, 2.779, 2.843, "titanium"),
        (0.134, 2.837, 2.849, "seal"),
        (0.118, 2.847, 2.856, "optical-port"),
    ):
        drum(s, key, r, z0, z1, 72, bevel=0.004)
    for j in range(12):
        drum(s, "brushed-aluminium", 0.006, 2.843, 2.846, 8, radial(j * tau / 12, 0.141, 0))
    for x, y, a in ((-0.49, 0, 0), (0.49, 0, pi), (0, -0.261, pi / 2)):
        box(s, "latch-alloy", (x, y, 2.828), (0.073, 0.338, 0.042), a, 0.009)
        plate(s, "carbon", a, 0, 2.843, 0.038, 0.052, 0.285, 0.01, x if a == 0 else -x if a == pi else -0.261)
        for m in (-1, 1):
            drum(s, "titanium", 0.015, 2.827, 2.869, 9, (x - sin(a) * m * 0.139, y + cos(a) * m * 0.139, 0))
    finish(s, "berthing-hatch-foil", capsule, az=-0.072)


def cargo_trunk(root):
    trunk = node("unpressurized-trunk", root)
    s = skin()
    profile = [
        (1.758, 0),
        (1.813, 0),
        (1.829, 0.019),
        (1.83, 0.058),
        (1.83, 2.738),
        (1.813, 2.79),
        (1.684, 2.86),
    ]
    turn(s, "capsule-silk", profile, 192)
    turn(s, "foil-silver", [(1.682, 2.86), (1.765, 2.743), (1.766, 0.035), (1.755, 0)], 192)
    for h in (0.044, 2.739):
        band(s, "insulation-tape", 1.831, h, 0.063, 192)
    finish(s, "trunk-shell", trunk)
    s = skin()
    for h in (0.027, 0.196, 1.832, 2.737):
        ring(s, "latch-alloy", 1.758, h, 0.022, 164)
    for j in range(32):
        a = tau * j / 32
        plate(s, "latch-alloy", a, 1.742, 1.39, 0.031, 2.679, 0.049, 0.005)
        if not j % 2:
            rod(s, "titanium", radial(a, 1.725, 0.068), radial(a + 0.373, 1.714, 0.339), 0.019, 9)
        for z in (0.091, 2.68):
            bolt(s, "latch-alloy", a, 1.827, z, 0.009, 0.006)
            drum(s, "titanium", 0.011, 0.001, 0.012, 10, radial(a, 1.788, 0))
        if j % 4 == 2:
            plate(s, "brushed-aluminium", a, 1.695, 2.806, 0.231, 0.102, 0.172, 0.019)
    finish(s, "open-cargo-bay", trunk)
    s = skin()
    for k in range(4):
        a = k * pi / 2
        for sign in (-1, 1):
            b = a + sign * 0.456
            for z in (0.219, 2.266):
                plate(s, "insulation-tape", b, 1.84, z, 0.264, 0.322, 0.034, 0.014)
                plate(s, "capsule-silk", b, 1.855, z, 0.233, 0.285, 0.033, 0.016)
                for x in (-0.079, 0.079):
                    bolt(s, "latch-alloy", b, 1.87, z + 0.087, 0.014, 0.008, x)
            plate(s, "insulation-tape", b, 1.84, 1.177, 0.034, 1.563, 0.027, 0.012)
        for i in range(4):
            b = a + (i - 1.5) * 0.183
            for h in (1.91, 2.144, 2.409):
                wrap_patch(s, "insulation-tape", profile, b, h, 0.044, 0.048, 0.003, 0.007, n=3)
        if not k % 2:
            boxsize = 0.229
            plate(s, "capsule-ceramic", a, 1.898, 1.393, boxsize, 0.312, 0.149, 0.031)
            plate(s, "insulation-tape", a, 1.978, 1.406, 0.201, 0.187, 0.029, 0.01)
            bolt(s, "seal", a, 1.987, 1.393, 0.052, 0.012, 0, 40)
            bolt(s, "optical-port", a, 1.997, 1.393, 0.038, 0.007, 0, 36)
            wrap_patch(s, "insulation-tape", profile, a, 0.368, 0.541, 0.206, 0.012, 0.003)
            for d in (-1, 1):
                plate(s, "insulation-tape", a + 0.46 * d, 1.829, 2.796, 0.247, 0.273, 0.109, 0.031)
                plate(s, "capsule-silk", a + 0.46 * d, 1.833, 2.834, 0.224, 0.357, 0.103, 0.025)
        else:
            for b in (a - 0.421, a + 0.421):
                plate(s, "latch-alloy", b, 1.834, 1.419, 0.039, 2.031, 0.042, 0.009)
            wrap_patch(s, "insulation-tape", profile, a, 1.401, 1.291, 1.832, 0.161, 0.013)
            wrap_patch(s, "capsule-silk", profile, a, 1.401, 1.236, 1.78, 0.161, 0.023)
            for sign in (-1, 1):
                h = WING_AXIS + sign * 0.349
                plate(s, "capsule-silk", a, 1.868, h, 0.388, 0.438, 0.09, 0.023)
                bolt(s, "titanium", a, 1.89, h, 0.058, 0.035, 0, 24)
                for dx in (-0.122, 0.122):
                    bolt(s, "engine-alloy", a, 1.908, h + sign * 0.102, 0.022, 0.019, dx)
            bolt(s, "brushed-aluminium", a, 1.777, WING_AXIS, 0.148, 0.115, 0, 48)
            bolt(s, "seal", a, 1.885, WING_AXIS, 0.131, 0.026, 0, 48)
    finish(s, "trunk-access-and-trunnions", trunk)
    dragon_wings(trunk)


def cots_orbit(root):
    cargo_trunk(root)
    capsule = node("dragon-capsule", root, (0, 0, 2.80))
    d1_thermal_shell(capsule)
    grapple_bay(capsule)
    common_berthing_ring(capsule)
