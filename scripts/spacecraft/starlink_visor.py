"""2020 VisorSat reference plate. Coordinates are relative to the lower chassis before deploying the shades."""


def shield_base(bus):
    finishes.update(
        {
            "ice-foil": ("a7bfbe", 0.514, 0.389),
            "edge-wrap": ("899599", 0.73, 0.268),
            "polymer": ("515862", 0.116, 0.477),
            "aerial-film": ("bdc3c5", 0.227, 0.211),
            "tape-silver": ("b4bbbe", 0.715, 0.439),
            "tape-dark": ("292e34", 0.281, 0.434),
            "dark-backing": ("762e23", 0.115, 0.541),
        }
    )
    s = skin()
    outline = [
        (-1.4, -0.397),
        (-1.165, -0.478),
        (-1.115, -0.589),
        (1.118, -0.589),
        (1.202, -0.459),
        (1.4, -0.333),
        (1.4, 0.624),
        (0.166, 0.624),
        (0.132, 0.469),
        (-0.064, 0.469),
        (-0.142, 0.624),
        (-1.4, 0.624),
    ]
    for key, z, h in (
        ("polished-face", 0.031, 0.019),
        ("engine-alloy", 0.05, 0.009),
        ("magnesium", 0.059, 0.044),
        ("aluminium-face", 0.103, 0.009),
    ):
        clip_plate(s, key, outline, z, h, 0.0018)
    for cx, cy, w, h in (
        (0.001, 0.093, 0.429, 0.611),
        (0.021, -0.384, 0.49, 0.331),
        (1.141, -0.091, 0.422, 0.554),
        (0.777, -0.407, 0.418, 0.266),
        (1.195, 0.393, 0.326, 0.401),
        (-1.255, -0.158, 0.218, 0.391),
    ):
        clipped_pad(s, "edge-wrap", cx, cy, 0.024, w, h, 0.009, 0.012)
        clipped_pad(s, "ice-foil", cx, cy, 0.022, w - 0.006, h - 0.006, 0.004, 0.012)
        for side in (-1, 1):
            for k in range(4):
                drum(
                    s,
                    "aluminium-face",
                    0.0054,
                    0.021,
                    0.024,
                    10,
                    (cx + side * (w / 2 - 0.017), cy + (k - 1.5) * h * 0.275, 0),
                )
    for x, y, w, h in (
        (-0.047, -0.394, 0.317, 0.205),
        (1.122, -0.064, 0.327, 0.283),
        (-1.223, -0.221, 0.172, 0.221),
        (0.531, -0.158, 0.389, 0.21),
        (1.144, 0.401, 0.256, 0.296),
    ):
        clipped_pad(s, "brushed-aluminium", x, y, 0.016, w, h, 0.016, 0.016)
        for j in range(3):
            xc = x + (j - 1) * w * 0.28
            box(s, "tape-silver", (xc, y, 0.014), (w * 0.257, h * 0.879, 0.005), bevel=0.0021)
            for d in (-1, 1):
                drum(s, "steel", 0.005, 0.009, 0.015, 16, (xc, y + d * h * 0.349, 0))
    for i in range(6):
        x = 0.124 + i * 0.158
        for j in range(3):
            y = -0.457 + 0.175 * j
            if x < 0.31 or y > -0.27 or x > 0.762:
                continue
            box(s, "seal", (x, y, 0.026), (0.146, 0.161, 0.011), bevel=0.0036)
            for k in (-1, 1):
                rod(
                    s,
                    "tape-silver",
                    (x - 0.068, y + k * 0.072, 0.018),
                    (x + 0.068, y - k * 0.072, 0.018),
                    0.0016,
                    8,
                )
    for d in (-1, 1):
        for k in range(14):
            box(s, "magnesium", (d * (0.181 + k * 0.081), 0.611, 0.072), (0.064, 0.039, 0.082), bevel=0.0031)
        for i in range(4):
            x = (0.348 + 0.216 * i) * d
            box(s, "engine-alloy", (x, -0.588, 0.076), (0.036, 0.008, 0.028), bevel=0.0018)
            rod(s, "rim", (x, -0.592, 0.074), (x, -0.598, 0.074), 0.007, 8)
    finish(s, "visor-deck", bus)
    stack_fittings(bus, [(1.286, -0.588, 0.328), (-1.259, -0.588, -0.333), (0.03, 0.585, pi)], 0.185)


def shade_apertures(bus):
    parts = node("nadir-radomes", bus)
    for i, (x, y, w, h) in enumerate(
        (
            (0.626, 0.327, 0.471, 0.516),
            (-0.602, -0.266, 0.546, 0.568),
            (-0.541, 0.324, 0.496, 0.55),
            (-1.087, 0.306, 0.487, 0.501),
        )
    ):
        base = node("antenna-" + str(i + 1), parts, (x, y, 0))
        flat_aperture(base, "main-face", (0, 0, 0.011), w, h, "aerial-film")
        s = skin()
        if i:
            box(s, "seam", (0, 0, 0.0103), (0.003, h - 0.024, 0.0018))
        for a in (-1, 1):
            for k in range(5):
                xx = a * w * 0.301
                yy = (k - 2) * h * 0.175
                drum(s, "ivory", 0.0031, 0.0098, 0.0117, 12, (xx, yy, 0))
            for j in (-1, 1):
                box(
                    s,
                    "steel",
                    (a * (w / 2 - 0.071), j * (h / 2 - 0.01), 0.009),
                    (0.041, 0.013, 0.007),
                    bevel=0.0013,
                )
        finish(s, "radome-fasteners", base)


def visor_trays(bus):
    s = skin()
    # End brackets jog around the clamp spools. Two backing plates with layered end ribs.
    for d in (-1, 1):
        w = 0.432 if d > 0 else 0.239
        cx = d * (1.367 + w / 2)
        clipped_pad(s, "polished-face", cx, 0.059, 0.071, w, 0.61, 0.027, 0.054)
        clipped_pad(s, "magnesium", cx, 0.06, 0.022, w - 0.05, 0.45, 0.063, 0.021)
        clipped_pad(s, "tape-silver", cx, 0.06, 0.014, w - 0.058, 0.441, 0.012, 0.022)
        for k in range(6):
            y = 0.068 + (k - 2.5) * 0.061
            box(s, "aluminium-face", (cx, y, 0.012), (w - 0.084, 0.058, 0.007), bevel=0.0014)
            for a in (-1, 1):
                drum(s, "steel", 0.0045, 0.006, 0.011, 12, (cx + a * (w / 2 - 0.065), y, 0))
        for side in (-1, 1):
            yy = 0.06 + side * 0.248
            rod(s, "magnesium", (d * 1.348, yy, 0.088), (d * (1.38 + w), yy, 0.098), 0.013, 18)
            rod(s, "steel", (d * 1.369, yy, 0.041), (d * (1.369 + w), yy, 0.098), 0.007, 14)
            box(s, "titanium", (cx, yy, 0.094), (w * 0.945, 0.056, 0.024), bevel=0.003)
            for j in range(5):
                xx = cx + (j - 2) * (w - 0.04) * 0.2
                for z in (0.077, 0.107):
                    drum(s, "steel", 0.0054, z, z + 0.006, 14, (xx, yy, 0))
            drum(s, "seal", 0.027, 0.093, 0.157, 32, (cx, yy, 0), 0.004)
            drum(s, "steel", 0.024, 0.155, 0.166, 32, (cx, yy, 0), 0.002)
            pipe(
                s,
                "tape-dark",
                [
                    (d * (1.4 + w * 0.49), yy, 0.127),
                    (cx - 0.09 * d, yy + side * 0.056, 0.155),
                    (d * 1.348, yy + 0.008, 0.117),
                ],
                0.0066,
            )
        for j in range(3):
            x = d * (1.456 + j * 0.046)
            box(s, "brass", (x, -0.236, 0.07), (0.023, 0.064, 0.033), bevel=0.0042)
            rod(s, "engine-alloy", (x, -0.253, 0.071), (x, -0.286, 0.071), 0.0086, 16)
            pipe(
                s,
                "tape-dark",
                [
                    (x, -0.267, 0.071),
                    (x, -0.313, 0.072),
                    (d * 1.401, -0.325, 0.073),
                    (d * 1.336, -0.317, 0.074),
                ],
                0.004,
            )
    box(s, "carbon-satin", (1.671, 0.123, 0.139), (0.173, 0.171, 0.097), bevel=0.006)
    for z in (0.102, 0.133, 0.151):
        rod(s, "titanium", (1.68, 0.128, z), (1.789, 0.128, z), 0.021, 24)
    for i in (-1, 1):
        y = 0.129 + i * 0.085
        box(s, "magnesium", (1.743, y, 0.127), (0.133, 0.023, 0.087), bevel=0.0022)
        rod(s, "brushed-aluminium", (1.765, y, 0.137), (1.794, 0.129 + i * 0.021, 0.161), 0.008, 12)
        # Short outer shields flank the reflector.
        box(s, "tape-dark", (1.818, 0.129 + i * 0.181, 0.155), (0.139, 0.0048, 0.18), bevel=0.002)
        rod(s, "titanium", (1.781, y, 0.119), (1.792, 0.129 + i * 0.181, 0.141), 0.005, 10)
    finish(s, "outrigger-trays", bus)
    dish = reflector(bus, "starboard-dish", (1.833, 0.128, 0.164), 1.686, "aerial-film")
    dish.scale = (1.666,) * 3
    star_tracker(bus, "slanted-optic", (1.426, 0.539, 0.157), 2.47)
    box1 = skin()
    box(box1, "engine-alloy", (1.377, 0.547, 0.109), (0.148, 0.134, 0.051), bevel=0.005)
    finish(box1, "optic-plate", bus)
    hall_head(bus, (-0.487, -0.636, 0.127), scale=0.902)


def visor_power(bus):
    s = skin()
    # Solar blanket root and two bundles of folded blanket restraints.
    for i in range(6):
        x = (i - 2.5) * 0.411
        clipped_pad(
            s, "brushed-aluminium" if i % 2 else "tape-silver", x, 0.031, 0.111, 0.394, 0.648, 0.008, 0.018
        )
        for j in (-1, 1):
            xx = x + j * 0.178
            for k in range(5):
                drum(s, "steel", 0.004, 0.118, 0.122, 12, (xx, 0.02 + (k - 2) * 0.137, 0))
            box(
                s,
                "thermal-tape" if i == 4 else "titanium",
                (x + j * 0.108, 0.031, 0.12),
                (0.014, 0.632, 0.003),
            )
    for d in (-1, 1):
        box(s, "brushed-aluminium", (d * 0.696, 0.454, 0.139), (1.034, 0.166, 0.051), bevel=0.006)
        box(s, "tape-dark", (d * 0.696, 0.451, 0.166), (0.997, 0.114, 0.007), bevel=0.0023)
        for i in range(8):
            x = d * (0.221 + i * 0.137)
            box(s, "edge-wrap", (x, 0.45, 0.173), (0.024, 0.139, 0.01), bevel=0.0023)
            for y in (0.406, 0.496):
                drum(s, "rim", 0.004, 0.177, 0.181, 10, (x, y, 0))
    for i in range(5):
        x = 0.092 + i * 0.206
        box(s, "tape-dark", (x, -0.443, 0.149), (0.196, 0.269, 0.082), bevel=0.004)
        box(s, "magnesium", (x, -0.443, 0.191), (0.179, 0.243, 0.011), bevel=0.002)
        for j in range(7):
            box(s, "titanium", (x - 0.067 + 0.022 * j, -0.443, 0.199), (0.007, 0.214, 0.007), bevel=0.001)
        for j in (-1, 1):
            pipe(
                s,
                "seal",
                [
                    (x + 0.042 * j, -0.321, 0.152),
                    (x + 0.037 * j, -0.276, 0.156),
                    (x + 0.036 * j, -0.233, 0.117),
                ],
                0.005,
            )
    box(s, "magnesium", (-0.597, -0.412, 0.135), (0.918, 0.236, 0.057), bevel=0.005)
    for i in range(4):
        x = -0.945 + i * 0.232
        box(s, "ice-foil", (x, -0.411, 0.171), (0.225, 0.232, 0.028), bevel=0.0032)
        for d in (-1, 1):
            box(s, "magnesium", (x + d * 0.073, -0.422, 0.185), (0.013, 0.191, 0.006))
    rod(s, "engine-alloy", (-1.367, 0.606, 0.165), (1.367, 0.606, 0.165), 0.011, 24)
    for i in (-1.199, -0.738, -0.251, 0.28, 0.761, 1.154):
        box(s, "tape-dark", (i, 0.587, 0.137), (0.077, 0.067, 0.063), bevel=0.0027)
        rod(s, "titanium", (i - 0.042, 0.606, 0.165), (i + 0.042, 0.606, 0.165), 0.0195, 32)
        for d in (-1, 1):
            x = i + d * 0.027
            box(s, "steel", (x, 0.606, 0.177), (0.018, 0.02, 0.04), bevel=0.0023)
        for k in (-1, 1):
            pipe(
                s,
                "seal",
                [(i + 0.013 * k, 0.485, 0.161), (i + 0.014 * k, 0.554, 0.172), (i + 0.012 * k, 0.586, 0.164)],
                0.004,
            )
    box(s, "engine-alloy", (0, 0.606, 0.19), (2.798, 0.012, 0.009), bevel=0.0012)
    finish(s, "solar-drive-and-packs", bus)
    sail = node("visor-blanket", bus, (0, 0.606, 0.19))
    section = segment_strip(2.8, 0.675, 18, 4, "dark-backing")
    for i in range(12):
        label = "visor-strip-" + str(i + 1)
        panel = linked(first, sail, label) if i else finish(section, label, sail, cells=72)
        if not i:
            first = panel
        panel.location = (0, 0, (i + 0.5) * 0.675)


def visor_trial(root):
    bus = node("visor-platform", root, (0, 0, 0.487))
    shield_base(bus)
    shade_apertures(bus)
    visor_trays(bus)
    visor_power(bus)
    shade_pair(root)
