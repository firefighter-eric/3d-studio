"""Starlink V3, proportions from the official rotating broadband illustration.
XY is the aperture plane. +Z looks outward from the three antenna surfaces.
Finishes are tuned for the studio environment, not baked-in highlights.
"""

finishes.update(
    {
        "v3-albedo": ("c5c7cc", 0.755, 0.184),
        "v3-foil": ("d6d7d9", 0.72, 0.141),
        "v3-foil-cool": ("cacdd5", 0.742, 0.158),
        "v3-rail": ("7d828f", 0.724, 0.292),
        "v3-billet": ("b4b8c1", 0.772, 0.294),
        "v3-fabric": ("404146", 0.288, 0.506),
        "v3-carbon": ("292932", 0.433, 0.392),
        "v3-coating": ("17191d", 0.408, 0.254),
        "v3-trim": ("565961", 0.628, 0.248),
        "laser-sapphire": ("3f488d", 0.551, 0.05),
        "laser-band": ("703d7e", 0.442, 0.078),
    }
)


def flight_box(bus):
    s = skin()
    clipped_pad(s, "v3-carbon", 0, 0, -0.297, 2.6, 5, 0.217, 0.036)
    clipped_pad(s, "v3-trim", 0, 0, -0.182, 2.597, 4.998, 0.015, 0.036)
    clipped_pad(s, "v3-coating", 0, 0, -0.091, 2.599, 4.996, 0.054, 0.033)
    finish(s, "terabit-hull", bus)

    # The reverse is not fully visible in the technical views. Restrained
    # radiative panels are inset in the frame instead of extrapolating markings.
    s = skin()
    clipped_pad(s, "v3-trim", 0, 0, -0.024, 1.074, 0.764, 0.027, 0.025)
    clipped_pad(s, "v3-fabric", 0, 0, -0.027, 1.043, 0.732, 0.01, 0.016)
    for j in range(8):
        x = (j - 3.5) * 0.129
        clipped_pad(s, "v3-carbon", x, 0, -0.028, 0.126, 0.717, 0.004, 0.008)
        for d in (-1, 1):
            drum(s, "magnesium", 0.0051, -0.03, -0.023, 16, (x, d * 0.37, 0))
    for k in (-1, 1):
        box(s, "v3-trim", (k * 0.418, -0.322, -0.03), (0.126, 0.043, 0.015), bevel=0.004)
        box(s, "v3-coating", (k * 0.418, -0.321, -0.037), (0.085, 0.029, 0.005), bevel=0.002)
        for j in range(6):
            drum(s, "brass", 0.004, -0.043, -0.038, 12, (k * 0.418 + (j - 2.5) * 0.012, -0.322, 0))
    template = finish(s, "aft-shield-1", bus)
    for k in range(12):
        bay = linked(template, bus, "aft-shield-" + str(k + 1)) if k else template
        bay.location = (0.627 * (1 if k % 2 else -1), 0.811 * (k // 2 - 2.5), -0.296)
    s = skin()
    for x in (-1.226, 0, 1.226):
        box(s, "v3-coating", (x, 0, -0.315), (0.076, 4.972, 0.059), bevel=0.012)
        for j in range(17):
            y = (j - 8) * 0.3
            drum(s, "v3-rail", 0.012, -0.35, -0.342, 20, (x, y, 0), 0.002)
            drum(s, "v3-carbon", 0.006, -0.351, -0.349, 6, (x, y, 0))
    for side in (-1, 1):
        x = 1.273 * side
        for k in range(24):
            y = (k - 11.5) * 0.202
            rod(s, "v3-trim", (side * 1.298, y, -0.161), (side * 1.307, y, -0.161), 0.012, 24)
            rod(s, "carbon", (side * 1.305, y, -0.161), (side * 1.309, y, -0.161), 0.006, 6)
        for k in range(6):
            box(s, "v3-carbon", (x, 0.811 * (k - 2.5), -0.303), (0.044, 0.7, 0.045), bevel=0.004)
    finish(s, "aft-support", bus)


def terabit_apertures(bus):
    group = node("three-apertures", bus)
    for j in range(3):
        y = (1 - j) * 1.639
        s = skin()
        clipped_pad(s, "v3-rail", 0, 0, -0.045, 2.573, 1.577, 0.029, 0.024)
        for d in (-1, 1):
            x = d * 0.662
            clipped_pad(s, "v3-albedo", x, 0, -0.024, 1.247, 1.572, 0.021, 0.017)
            key = "v3-foil" if (j + d) % 3 else "v3-foil-cool"
            clipped_pad(s, key, x, 0, -0.009, 1.235, 1.553, 0.009, 0.015)
            # Long ground straps are segmented at the two transverse seams.
            for k in range(11):
                h = (k - 5) * 0.142
                drum(s, "v3-billet", 0.008, -0.006, 0.004, 16, (0.059 * d, h, 0), 0.001)
                drum(s, "v3-trim", 0.004, 0.003, 0.005, 6, (0.059 * d, h, 0))
            for t in (-1, 1):
                box(s, "v3-billet", (d * 1.259, t * 0.718, 0.005), (0.071, 0.088, 0.021), bevel=0.006)
                drum(s, "v3-carbon", 0.012, 0.015, 0.022, 18, (d * 1.261, t * 0.722, 0))
                drum(s, "v3-albedo", 0.007, 0.02, 0.024, 6, (d * 1.261, t * 0.722, 0))
        finish(s, "broadside-" + str(j + 1), group, (0, y, 0))

    # Central spine over the seams and the transverse bridles. Model the
    # actual negative spaces of the side webs with paired rods and flat struts.
    s = skin()
    for d in (-1, 1):
        y = 0.8195 * d
        box(s, "v3-carbon", (0, y, -0.023), (2.548, 0.045, 0.063), bevel=0.007)
        for k in (-1, 1):
            rod(s, "v3-rail", (k * 0.041, y, 0.128), (k * 0.898, y, 0), 0.014, 12)
            rod(s, "v3-billet", (k * 0.448, y, 0.067), (k * 0.448, y, 0.009), 0.012, 12)
            box(s, "v3-trim", (k * 0.911, y, 0.01), (0.168, 0.047, 0.029), bevel=0.006)
    # Exposed Warren truss underneath the narrow top cap.
    box(s, "v3-coating", (0, 0, -0.012), (0.071, 4.96, 0.063), bevel=0.007)
    for side in (-1, 1):
        x = side * 0.027
        for i in range(42):
            y = -2.46 + i * 4.92 / 42
            z = 0.018 if i % 2 else 0.121
            rod(s, "v3-trim", (x, y, z), (x, y + 4.92 / 42, 0.139 - z), 0.009, 10)
            if i % 2:
                rod(s, "v3-rail", (x, y, 0.013), (x, y, 0.125), 0.006, 8)
        for y in (-2.437, 2.437):
            box(s, "v3-billet", (x, y, 0.079), (0.024, 0.047, 0.132), bevel=0.004)

    box(s, "v3-foil", (0, 0, 0.142), (0.098, 6.176, 0.041), bevel=0.012)
    for j in range(35):
        for d in (-1, 1):
            y = (j - 17) * 0.174
            drum(s, "v3-rail", 0.006, 0.162, 0.168, 12, (d * 0.038, y, 0))
    for d in (-1, 1):
        for end in (-1, 1):
            x0 = 1.296 * d
            x1 = 0.948 * d
            box(s, "v3-rail", (x0, 1.646 * end, 0.031), (0.024, 1.527, 0.127), bevel=0.005)
            box(s, "v3-billet", (x1, 1.646 * end, 0.009), (0.019, 1.47, 0.021), bevel=0.004)
            rod(s, "polished-face", (x0, end * 0.897, 0.094), (x0, end * 2.402, 0.094), 0.013, 12)
            for j in range(6):
                u = (0.917 + j * 0.244) * end
                v = u + end * 0.244
                rod(s, "v3-billet", (x0, u, 0.081), (x1, v, 0.018), 0.009, 10)
                rod(s, "v3-rail", (x1, u, 0.018), (x0, v, 0.049), 0.008, 10)
                rod(s, "v3-rail", (x1, u, 0.016), (x0, u, 0.066), 0.009, 12)
                for x, z in ((x0, 0.091), (x1, 0.018)):
                    drum(s, "v3-billet", 0.018, z - 0.012, z + 0.011, 18, (x, u, 0), 0.003)
                    drum(s, "v3-trim", 0.009, z + 0.009, z + 0.015, 6, (x, u, 0))
        x = 1.089 * d if d < 0 else 1.172 * d
        w = 0.39 if d < 0 else 0.217
        clipped_pad(s, "v3-albedo", x, 0, 0, w, 1.527, 0.018, 0.019)
        for i in (-1, 1):
            y = 0.821 * i
            box(s, "v3-coating", (0.44 * d, y, 0.015), (0.856, 0.048, 0.017), bevel=0.004)
            for j in range(8):
                x = d * (0.1 + j * 0.094)
                box(s, "v3-rail", (x, y, 0.023), (0.009, 0.059, 0.009))
        if d < 0:
            box(s, "v3-trim", (-0.908, 0, 0.026), (0.018, 1.384, 0.032), bevel=0.004)
            for i in range(9):
                box(s, "v3-coating", (-0.941, (i - 4) * 0.16, 0.024), (0.076, 0.043, 0.016), bevel=0.004)
                drum(s, "v3-billet", 0.012, 0.029, 0.035, 16, (-0.969, (i - 4) * 0.16, 0))
        for k in range(4):
            t = (k - 1.5) * 1.55
            box(s, "v3-trim", (d * 1.304, t, -0.065), (0.056, 0.081, 0.119), bevel=0.006)
            drum(s, "v3-billet", 0.021, -0.009, 0.056, 40, (d * 1.306, t, 0), 0.004)
            turn(
                s,
                "v3-carbon",
                [(0.022, 0.051), (0.022, 0.058), (0.013, 0.058), (0.013, 0.051), (0.022, 0.051)],
                32,
                (d * 1.306, t, 0),
            )

        for k in range(12):
            y = (k - 5.5) * 0.126
            drum(s, "v3-billet", 0.011, 0.017, 0.023, 16, (1.094 * d, y, 0))
            if k % 4 == 0:
                box(s, "v3-trim", (d * 1.273, y, 0.021), (0.064, 0.123, 0.037), bevel=0.008)
    finish(s, "ladder-frame", bus)
