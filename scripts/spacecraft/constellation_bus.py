"""Starlink V2 Mini frame. Model the local orbital plane in XY, with nadir toward -Z.
Only the outer cradle is turned upright for Studio. Names follow the reference view.
"""

finishes.update(
    {
        "low-glint": ("2e3033", 0.386, 0.463),
        "graphite": ("393c41", 0.528, 0.375),
        "black-rail": ("212328", 0.428, 0.317),
        "black-screw": ("565960", 0.601, 0.29),
        "shield-edge": ("5d6066", 0.617, 0.363),
        "flat-mirror": ("e5e9ed", 0.411, 0.157),
        "wide-mirror": ("eef0f2", 0.37, 0.128),
        "mirror-hemming": ("939ba2", 0.678, 0.332),
        "painted-silver": ("a6afb6", 0.544, 0.324),
        "nadir-damper": ("676972", 0.48, 0.395),
        "track-eye": ("161520", 0.312, 0.091),
        "purple-glass": ("594488", 0.654, 0.085),
        "intercell-dark": ("3b201d", 0.121, 0.596),
    }
)


def mini_panels(bus):
    # Five large panels surround a smaller infill beside a stepped service bay.
    main = node("apertures", bus)
    for i, (x0, x1, y0, y1) in enumerate(
        (
            (-1.34, 0, -2.04, -0.758),
            (0, 1.34, -2.04, -0.758),
            (-1.34, 0, -0.758, 0.549),
            (0, 1.34, -0.758, 0.549),
            (-1.34, 0, 0.549, 2.04),
            (0.568, 1.34, 0.549, 2.04),
        )
    ):
        w = x1 - x0
        h = y1 - y0
        s = skin()
        clipped_pad(s, "black-rail", 0, 0, 0.015, w - 0.003, h - 0.005, 0.035, 0.018)
        clipped_pad(s, "shield-edge", 0, 0, 0.009, w - 0.017, h - 0.038, 0.013, 0.014)
        clipped_pad(s, "flat-mirror" if i % 3 else "wide-mirror", 0, 0, 0, w - 0.024, h - 0.055, 0.014, 0.009)
        for d in (-1, 1):
            for j in range(9):
                x = (w / 2 - 0.009) * d
                y = (j - 4) * (h - 0.06) / 8
                drum(s, "black-screw", 0.0034, 0.007, 0.01, 10, (x, y, 0))
        finish(
            s, "infill" if i == 5 else "ku-face-" + str(i + 1), main, ((x0 + x1) * 0.5, (y0 + y1) * 0.5, 0)
        )
    s = skin()
    for x in (0.126, 0.561):
        for y, h in ((0.722, 0.365), (1.967, 0.138)):
            box(s, "shield-edge", (x, y, 0.025), (0.023, h, 0.063), bevel=0.005)
        for y in (0.572, 0.653, 0.737, 0.815):
            rod(s, "black-screw", (x - 0.01, y, -0.008), (x + 0.01, y, -0.008), 0.008, 12)
        for y in (1.014, 1.753):
            box(s, "low-glint", (x, y, -0.021), (0.043, 0.151, 0.091), bevel=0.005)
    clipped_pad(s, "black-rail", 0.35, 1.316, -0.055, 0.416, 1.249, 0.078, 0.021)
    clipped_pad(s, "nadir-damper", 0.35, 1.316, -0.063, 0.41, 1.236, 0.016, 0.013)
    for k in range(3):
        y = 0.568 + 0.047 * k
        box(s, "polished-face", (0.344, y, -0.012), (0.399, 0.041, 0.029), bevel=0.002)
    for k in range(6):
        x = 0.018 + k * 0.016
        box(s, "black-screw", (x, 1.291, 0.024), (0.009, 1.43, 0.027), bevel=0.002)
    finish(s, "offset-service-cover", bus)


def mini_frame(bus):
    s = skin()
    for key, z, h in (
        ("black-rail", 0.045, 0.034),
        ("low-glint", 0.079, 0.097),
        ("black-rail", 0.176, 0.014),
        ("graphite", 0.19, 0.071),
    ):
        clipped_pad(s, key, 0, 0, z, 2.7, 4.1, h, 0.031)
    for d in (-1, 1):
        box(s, "graphite", (d * 1.343, 0, 0.052), (0.014, 4.046, 0.099), bevel=0.004)
        box(s, "low-glint", (0, d * 2.043, 0.054), (2.644, 0.014, 0.105), bevel=0.004)
        for j in range(15):
            y = (j - 7) * 0.279
            rod(s, "black-screw", (d * 1.339, y, 0.057), (d * 1.354, y, 0.057), 0.0071, 12)
            rod(s, "black-rail", (d * 1.354, y, 0.057), (d * 1.355, y, 0.057), 0.0039, 6)
        for j in range(14):
            x = (j - 6.5) * 0.193
            rod(s, "black-screw", (x, d * 2.04, 0.067), (x, d * 2.055, 0.067), 0.0081, 12)
        # Twin power rails and restrained modules behind the facing sheet.
        for x in (0.176, 0.753, 1.276):
            box(s, "shield-edge", (x * d, 0, 0.27), (0.039, 4.031, 0.072), bevel=0.005)
            for j in range(8):
                drum(s, "steel", 0.007, 0.303, 0.312, 8, (x * d, (j - 3.5) * 0.558, 0))
        for i in range(5):
            x = d * 0.709
            y = (i - 2) * 0.789
            clipped_pad(s, "low-glint", x, y, 0.26, 1.074, 0.748, 0.04, 0.032)
            for k in (-1, 1):
                xc = x + k * 0.255
                clipped_pad(s, "painted-silver", xc, y, 0.299, 0.488, 0.692, 0.014, 0.012)
                for a in (-1, 1):
                    for b in (-1, 1):
                        drum(s, "titanium", 0.006, 0.311, 0.316, 12, (xc + 0.222 * a, y + 0.322 * b, 0))
                for j in range(2):
                    box(s, "mirror-hemming", (xc, y + (j - 0.5) * 0.344, 0.314), (0.478, 0.006, 0.003))
        for i in range(7):
            y = (i - 3) * 0.53
            box(s, "graphite", (d * 0.078, y, 0.286), (0.134, 0.503, 0.058), bevel=0.006)
            for t in range(3):
                xx = d * (0.036 + t * 0.043)
                pipe(
                    s,
                    "black-rail",
                    [
                        (xx, y - 0.247, 0.295),
                        (xx, y - 0.174, 0.324),
                        (xx, y + 0.171, 0.324),
                        (xx, y + 0.251, 0.302),
                    ],
                    0.008,
                    12,
                )
            for t in (-1, 1):
                box(s, "titanium", (d * 0.071, y + t * 0.134, 0.327), (0.132, 0.017, 0.012), bevel=0.003)
    finish(s, "central-body", bus)
    mini_panels(bus)
