"""Full-size 2022 Gen2 exterior study. X is the 2.7 m side of the bus.
Y follows the long backbone and +Z is the exposed side in the factory images.
Equipment outlines on the obscured deck are deliberately approximate.
"""

finishes.update(
    {
        "rail-centre": ("33373c", 0.561, 0.34),
        "wide-carbon": ("25262c", 0.471, 0.309),
        "black-grip": ("16181a", 0.252, 0.492),
        "silver-fibre": ("dddddf", 0.754, 0.214),
        "wide-edge": ("8e939e", 0.744, 0.265),
        "large-back": ("a5adba", 0.539, 0.268),
        "wide-crystal": ("1e335a", 0.323, 0.225),
        "deck-panel": ("717785", 0.542, 0.246),
        "utility-cover": ("868c95", 0.622, 0.287),
        "thermal-skin": ("e4e1d9", 0.55, 0.221),
        "silvery-disc": ("d4d6de", 0.742, 0.236),
        "boot": ("702827", 0.289, 0.397),
    }
)


def wide_tray(frame):
    s = skin()
    # A continuous strap supports each recess. The stored blankets fit down
    # inside the channels, with a shadow gap below the external covers.
    clipped_pad(s, "rail-centre", 0, 0, -0.13, 2.7, 6.4, 0.032, 0.022)
    clipped_pad(s, "wide-edge", 0, 0, -0.134, 2.692, 6.396, 0.012, 0.02)
    for d in (-1, 1):
        for x, w in ((0.309, 0.225), (0.989, 0.028), (1.32, 0.054)):
            box(s, "wide-carbon", (x * d, 0, -0.087), (w, 6.389, 0.026), bevel=0.005)
        # Two real openings for the articulated arms. Keep a low web
        # under the cutouts and a separate narrow bridge above.
        for k in (-1, 1):
            box(s, "black-grip", (1.317 * d, 1.696 * k, -0.012), (0.041, 3, 0.173), bevel=0.008)
            box(s, "rail-centre", (1.317 * d, 0.098 * k, -0.076), (0.04, 0.204, 0.041), bevel=0.006)
            box(s, "rail-centre", (1.317 * d, 0.098 * k, 0.06), (0.04, 0.204, 0.027), bevel=0.005)
            for v in (-1, 1):
                drum(s, "titanium", 0.008, 0.072, 0.08, 20, (1.311 * d, 0.197 * k + v * 0.011, 0))
        box(s, "black-grip", (1.317 * d, 0, -0.007), (0.04, 0.047, 0.151), bevel=0.004)
        box(s, "rail-centre", (1.33 * d, 0, 0.066), (0.04, 6.353, 0.026), bevel=0.004)
        box(s, "wide-edge", (0.439 * d, 0, -0.031), (0.019, 6.38, 0.143), bevel=0.004)
        box(s, "rail-centre", (1.109 * d, 0, -0.074), (0.256, 6.35, 0.024), bevel=0.003)
        for y in (-2.431, 0, 2.431):
            box(s, "black-grip", (1.319 * d, y, 0.073), (0.062, 1.341, 0.06), bevel=0.008)
            for i in range(7):
                u = y + (i - 3) * 0.199
                drum(s, "titanium", 0.009, 0.102, 0.106, 18, (1.317 * d, u, 0))
                drum(s, "black-grip", 0.005, 0.105, 0.1065, 6, (1.317 * d, u, 0))
        for k in range(22):
            y = (k - 10.5) * 0.283
            x = d * 1.348
            rod(s, "wide-edge", (x - 0.002 * d, y, -0.06), (x + 0.002 * d, y, -0.06), 0.01, 20)
            rod(s, "black-grip", (x + 0.001 * d, y, -0.06), (x + 0.002 * d, y, -0.06), 0.005, 6)
        # Stationary hinge bearings. The opposed arm disks start above them.
        for k in (-1, 1):
            p = (d * 1.017, k * 0.039, 0)
            drum(s, "wide-edge", 0.031, -0.068, -0.0381, 32, p, 0.002)
            drum(s, "wide-carbon", 0.026, -0.043, -0.03801, 32, p)
        for y in (-2.991, -1.57, 1.57, 2.991):
            box(s, "wide-edge", (0.295 * d, y, -0.019), (0.121, 0.061, 0.13), bevel=0.006)
            for k in (-1, 1):
                drum(s, "titanium", 0.012, 0.043, 0.052, 20, (d * (0.297 + k * 0.04), y, 0))
    finish(s, "gen-two-tray", frame)
    # Paired radiative covers and a central rib on the unphotographed face.
    s = skin()
    clipped_pad(s, "black-grip", 0, 0, -0.147, 1.252, 1.512, 0.015, 0.016)
    clipped_pad(s, "aluminium-face", 0, 0, -0.151, 1.232, 1.496, 0.009, 0.014)
    clipped_pad(s, "thermal-skin", 0, 0, -0.154, 1.221, 1.485, 0.005, 0.013)
    for d in (-1, 1):
        for j in range(10):
            y = (j - 4.5) * 0.153
            drum(s, "wide-edge", 0.006, -0.155, -0.15, 18, (d * 0.608, y, 0))
            drum(s, "titanium", 0.0036, -0.1556, -0.155, 6, (d * 0.608, y, 0))
    for k in range(3):
        box(s, "silver-fibre", (0, (k - 1) * 0.379, -0.154), (1.185, 0.003, 0.001))
    master = finish(s, "underside-cover", frame)
    for i in range(8):
        module = linked(master, frame, "underside-cover-" + str(i + 1)) if i else master
        module.location = ((1 if i % 2 else -1) * 0.651, (i // 2 - 1.5) * 1.548, 0)
    s = skin()
    for x in (-1.306, 0, 1.306):
        box(s, "rail-centre", (x, 0, -0.143), (0.044, 6.342, 0.038), bevel=0.004)
        for k in range(25):
            drum(s, "magnesium", 0.007, -0.164, -0.161, 22, (x, (k - 12) * 0.25, 0))
    finish(s, "underside-stiffeners", frame)


def shield_shell(parent, title, x, y, width, length, z, tone):
    s = skin()
    clipped_pad(s, "black-grip", 0, 0, -0.03, width - 0.012, length - 0.012, 0.027, 0.019)
    clipped_pad(s, tone, 0, 0, -0.009, width, length, 0.014, 0.013)
    for d in (-1, 1):
        xx = d * (width / 2 - 0.019)
        for j in range(5):
            yy = (length - 0.048) * (j - 2) * 0.25
            drum(s, "silver-fibre", 0.005, 0.004, 0.007, 18, (xx, yy, 0))
            drum(s, "black-grip", 0.0026, 0.0067, 0.0074, 6, (xx, yy, 0))
        box(s, "wide-edge", (xx, 0, -0.017), (0.007, length - 0.04, 0.028), bevel=0.002)
    return finish(s, title, parent, (x, y, z))


def carrier_covers(frame):
    panels = node("equipment-covers", frame)
    for side in (-1, 1):
        for j, y in enumerate((-2.489, -1.214, 1.247, 2.563)):
            x = side * (0.713 if j != 1 else 0.685)
            w = 0.922 if j in (0, 3) else 0.861
            h = 1.043 if j in (0, 3) else 0.859
            z = 0.121 if j in (0, 3) else 0.106
            tone = "thermal-skin" if j == 0 or (j == 3 and side < 0) else "utility-cover"
            shield_shell(panels, "off-axis-shield", x, y, w, h, z, tone)
            s = skin()
            for d in (-1, 1):
                at = (side * 0.367, y + d * (h / 2 - 0.06), 0)
                drum(s, "rail-centre", 0.018, -0.081, z - 0.022, 24, at)
                drum(s, "titanium", 0.025, z - 0.048, z - 0.024, 24, at, 0.003)
                a = (side * 1.309, y + 0.33 * d, 0.021)
                b = (side * 1.135, y + 0.33 * d, 0.089)
                rod(s, "wide-edge", a, b, 0.012, 12)
                rod(s, "black-grip", (a[0], a[1], 0.068), (b[0], b[1], 0.076), 0.012, 10)
            finish(s, "off-axis-ties", panels)
    # Closely spaced centre plates flank a genuinely open cable slot.
    shield_shell(panels, "spine-cover", 0, -0.366, 1.468, 0.421, 0.153, "deck-panel")
    shield_shell(panels, "spine-tray", 0, 0.376, 1.47, 0.829, 0.153, "deck-panel")
    for d in (-1, 1):
        box_skin = skin()
        box(box_skin, "rail-centre", (0, 0, 0), (0.656, 0.135, 0.032), bevel=0.012)
        for j in range(4):
            drum(box_skin, "silver-fibre", 0.006, 0.015, 0.019, 19, ((j - 1.5) * 0.169, 0, 0))
        finish(box_skin, "slot-edge", panels, (0.402 * d, -0.095, 0.142))
    s = skin()
    for side in (-1, 1):
        for k in range(3):
            p = (side * 0.35, (k - 1) * 0.488, 0)
            drum(s, "wide-edge", 0.016, -0.082, 0.131, 18, p)
            drum(s, "rail-centre", 0.022, 0.101, 0.126, 24, p)
        box(s, "black-grip", (0.627 * side, 0.343, 0.162), (0.012, 0.644, 0.011), bevel=0.002)
        for j in range(3):
            x = side * (j + 1) * 0.175
            drum(s, "wide-edge", 0.009, 0.157, 0.163, 21, (x, 0.694, 0))
            drum(s, "black-grip", 0.005, 0.162, 0.164, 6, (x, 0.694, 0))
        clipped_pad(s, "utility-cover", 0.31 * side, 0.371, 0.157, 0.54, 0.622, 0.006, 0.023)
    finish(s, "spine-straps", panels)
