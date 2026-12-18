"""May 2019 launch. The stepped deck and dished aerials follow the deployment illustration."""


def first_deck(bus):
    s = skin()
    # Two corner spools and a central aft boss sit in reliefs in the plate.
    outline = [
        (-1.40, -0.442),
        (-1.207, -0.442),
        (-1.132, -0.606),
        (-0.397, -0.606),
        (-0.317, -0.564),
        (-0.113, -0.564),
        (-0.076, -0.613),
        (0.102, -0.613),
        (0.136, -0.563),
        (1.111, -0.563),
        (1.197, -0.443),
        (1.4, -0.443),
        (1.4, 0.397),
        (1.293, 0.462),
        (0.994, 0.462),
        (0.955, 0.502),
        (0.955, 0.616),
        (0.242, 0.616),
        (0.193, 0.49),
        (-0.024, 0.49),
        (-0.091, 0.616),
        (-1.269, 0.616),
        (-1.4, 0.492),
    ]
    for mat, z, h in (
        ("aluminium-face", 0.032, 0.012),
        ("engine-alloy", 0.0435, 0.009),
        ("magnesium", 0.052, 0.052),
        ("seal", 0.104, 0.004),
        ("polished-face", 0.107, 0.007),
    ):
        clip_plate(s, mat, outline, z, h, 0.0014)
    for x, y, w, d in (
        (-0.959, -0.302, 0.621, 0.271),
        (-0.526, 0.104, 0.219, 0.923),
        (-0.897, 0.224, 0.475, 0.431),
        (0.354, -0.094, 1.421, 0.678),
        (0.921, 0.343, 0.372, 0.142),
        (1.221, -0.167, 0.296, 0.461),
    ):
        clipped_pad(s, "aluminium-face", x, y, 0.113, w, d, 0.003, 0.014)
    for i in range(4):
        x = 1.003 + i * 0.079
        box(s, "steel", (x, 0.091, 0.116), (0.014, 0.38, 0.008), bevel=0.0022)
    for x, d in ((-1.389, -1), (1.389, 1)):
        for k in range(9):
            y = (k - 4) * 0.084
            box(s, "titanium", (x + d * 0.009, y, 0.078), (0.006, 0.055, 0.028), bevel=0.002)
            for j in (-1, 1):
                rod(s, "steel", (x, y + 0.018 * j, 0.078), (x + d * 0.013, y + 0.018 * j, 0.078), 0.0041, 8)
    for i in range(16):
        x = (i - 7.5) * 0.152
        for y in (-0.398, 0.393):
            drum(s, "seam", 0.0052, 0.113, 0.1168, 12, (x, y, 0))
            drum(s, "steel", 0.0031, 0.1163, 0.1173, 6, (x, y, 0))
    finish(s, "stepped-deck", bus)
    stack_fittings(bus, [(-1.302, -0.542, -0.36), (1.294, -0.542, 0.33), (0.085, 0.58, pi)])
    group = node("earth-antennas", bus)
    for i, (x, y) in enumerate(((-1.123, -0.135), (-0.593, -0.135), (-0.593, 0.368), (1.104, -0.132))):
        flat_aperture(group, "ku-array-" + str(i + 1), (x, y, 0.012), 0.495, 0.463, "radome")
    s = skin()
    for x, y, w, h in (
        (-0.058, -0.203, 0.504, 0.477),
        (-1.018, 0.332, 0.299, 0.437),
        (0.491, 0.108, 0.377, 0.592),
        (1.223, 0.321, 0.196, 0.102),
    ):
        clipped_pad(s, "seam", x, y, 0.026, w, h, 0.0067, 0.012)
        clipped_pad(s, "brushed-aluminium", x, y, 0.024, w - 0.009, h - 0.009, 0.005, 0.012)
        for d in (-1, 1):
            for i in range(3):
                yy = y + (i - 1) * (h / 2 - 0.031)
                xx = x + d * (w / 2 - 0.028)
                drum(s, "engine-alloy", 0.0067, 0.021, 0.025, 14, (xx, yy, 0))
                drum(s, "rim", 0.0047, 0.0197, 0.024, 8, (xx, yy, 0))
                box(s, "titanium", (xx - d * 0.024, yy, 0.02), (0.021, 0.048, 0.01), bevel=0.0021)
    for col in range(3):
        for j in range(4):
            x = 0.29 * col - 0.281
            y = 0.119 + j * 0.109
            drum(s, "seam", 0.009, 0.026, 0.033, 20, (x, y, 0))
            drum(s, "rim", 0.0064, 0.024, 0.028, 8, (x, y, 0))
    finish(s, "backplane-service-panels", bus)


def first_drive(bus):
    s = skin()
    for d in (-1, 1):
        x = d * 0.727
        box(s, "seal", (x, 0.489, 0.116), (0.911, 0.165, 0.008), bevel=0.0017)
        box(s, "ivory", (x, 0.489, 0.152), (0.93, 0.172, 0.069), bevel=0.006)
        box(s, "brushed-aluminium", (x, 0.489, 0.191), (0.929, 0.158, 0.014), bevel=0.002)
        for k in range(8):
            xx = x + (k - 3.5) * 0.122
            box(s, "seam", (xx, 0.402, 0.156), (0.004, 0.004, 0.05))
            for y in (0.43, 0.544):
                drum(s, "titanium", 0.0038, 0.197, 0.199, 8, (xx, y, 0))
    rod(s, "steel", (-1.197, 0.56, 0.345), (1.197, 0.56, 0.345), 0.012, 24)
    for x in (-1.11, 0.084, 0.878):
        # Crimped cable glands and saddles connect both sides of the axle to the deck.
        foot = 0.115 if x == 0.084 else 0.199
        cx = x + 0.101
        box(s, "steel", (x, 0.428, foot + 0.002), (0.069, 0.053, 0.014), bevel=0.003)
        box(s, "titanium", (cx, 0.437, foot + 0.004), (0.043, 0.055, 0.016), bevel=0.003)
        drum(s, "steel", 0.013, foot + 0.012, foot + 0.021, 8, (cx, 0.437, 0))
        drum(s, "seal", 0.0091, foot + 0.02, foot + 0.035, 18, (cx, 0.437, 0))
        for d in (-1, 1):
            drum(s, "engine-alloy", 0.0041, foot + 0.006, foot + 0.014, 6, (x + 0.026 * d, 0.428, 0))
            rod(s, "magnesium", (x, 0.428, foot), (x + 0.037 * d, 0.56, 0.345), 0.012, 14)
            box(s, "steel", (x + d * 0.066, 0.56, 0.356), (0.019, 0.023, 0.046), bevel=0.003)
            rod(s, "titanium", (x + d * 0.051, 0.56, 0.345), (x + d * 0.081, 0.56, 0.345), 0.019, 24)
        rod(s, "carbon-satin", (x - 0.049, 0.56, 0.345), (x + 0.049, 0.56, 0.345), 0.029, 32)
        pipe(
            s,
            "seal",
            [
                (cx, 0.437, foot + 0.029),
                (cx, 0.437, foot + 0.069),
                (x + 0.089, 0.504, 0.295),
                (x + 0.025, 0.528, 0.344),
                (x, 0.561, 0.344),
            ],
            0.006,
        )
    box(s, "engine-alloy", (0, 0.56, 0.377), (2.796, 0.012, 0.017), bevel=0.003)
    finish(s, "wing-root-shaft", bus)
    accordion(bus, "sun-blanket", (0, 0.56, 0.38), 2.8, 8.1, 12, 16, 4)


def batch_zero(root):
    bus = node("flat-platform", root)
    first_deck(bus)
    s = skin()
    box(s, "brushed-aluminium", (-0.963, -0.533, 0.126), (0.454, 0.223, 0.169), bevel=0.009)
    box(s, "magnesium", (-0.963, -0.539, 0.215), (0.436, 0.197, 0.009), bevel=0.003)
    for j in range(14):
        box(s, "steel", (-1.161 + 0.03 * j, -0.537, 0.22), (0.007, 0.183, 0.0031), bevel=0.001)
    box(s, "engine-alloy", (-0.545, -0.443, 0.118), (0.221, 0.178, 0.17), bevel=0.009)
    for d in (-1, 1):
        x = -0.546 + d * 0.113
        box(s, "brass", (x, -0.437, 0.13), (0.012, 0.161, 0.122), bevel=0.0038)
        drum(s, "titanium", 0.0145, 0.113, 0.128, 8, (x + 0.048 * d, -0.28, 0))
        rod(s, "brass", (x, -0.564, 0.122), (x, -0.537, 0.122), 0.012, 8)
        rod(s, "steel", (x, -0.551, 0.122), (x - 0.03 * d, -0.565, 0.124), 0.008, 14)
        pipe(
            s,
            "steel",
            [
                (x, -0.559, 0.121),
                (x, -0.373, 0.134),
                (x + 0.041 * d, -0.334, 0.134),
                (x + 0.048 * d, -0.28, 0.123),
            ],
            0.0068,
        )
    for j in range(3):
        x = 0.495 + (j - 1) * 0.231
        clipped_pad(s, "titanium", x, -0.414, 0.112, 0.131, 0.154, 0.024, 0.015)
        drum(s, "steel", 0.053, 0.131, 0.152, 40, (x, -0.434, 0), 0.004)
        drum(s, "ceramic-white", 0.043, 0.152, 0.176, 36, (x, -0.434, 0), 0.004)
        box(s, "steel", (x, -0.442, 0.202), (0.04, 0.056, 0.082), bevel=0.005)
        rod(s, "brushed-aluminium", (x, -0.435, 0.217), (x, -0.536, 0.215), 0.022, 22)
        pipe(
            s,
            "seal",
            [
                (x, -0.47, 0.22),
                (x + 0.039, -0.453, 0.171),
                (x + 0.085, -0.362, 0.121),
                (x + 0.035, -0.341, 0.115),
            ],
            0.004,
        )
    drum(s, "aluminium-face", 0.071, 0.153, 0.227, 56, (0.495, -0.445, 0), 0.008)
    clipped_pad(s, "ivory", 0.495, -0.45, 0.225, 0.137, 0.131, 0.021, 0.016)
    for i in range(3):
        x = 0.495 + (i - 1) * 0.231
        for a in (-1, 1):
            for d in (-1, 1):
                drum(s, "brushed-aluminium", 0.0057, 0.135, 0.139, 12, (x + a * 0.052, -0.419 + 0.059 * d, 0))
                drum(s, "seal", 0.0025, 0.138, 0.14, 6, (x + a * 0.052, -0.419 + 0.059 * d, 0))
        for j in range(2):
            u = x + 0.032 + j * 0.022
            pipe(
                s,
                "seal" if j else "thermal-tape",
                [(u, -0.327, 0.116), (u, -0.318, 0.129), (u + 0.04, -0.281, 0.129), (u + 0.04, -0.245, 0.12)],
                0.00258,
                10,
            )
            drum(s, "magnesium", 0.007, 0.114, 0.124, 8, (u + 0.04, -0.245, 0))
    box(s, "magnesium", (1.317, -0.233, 0.119), (0.13, 0.177, 0.017), bevel=0.003)
    finish(s, "service-deck", bus)
    hall_head(bus, (-0.545, -0.646, 0.118))
    receivers = node("edge-dishes", bus)
    for side in (-1, 1):
        reflector(receivers, "bowl-" + str(side), (0.495 + side * 0.231, -0.522, 0.215), side * 0.61)
    star_tracker(bus, "horizon-camera", (1.357, -0.236, 0.182), pi / 2)
    first_drive(root)
