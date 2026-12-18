"""Visible end fittings. The straps, wheels and covered heads follow the
Starbase photographs. Their internal construction and use are not inferred.
"""

finishes.update(
    {
        "oxidised-metal": ("5b5e63", 0.767, 0.311),
        "sleeve": ("9e3830", 0.22, 0.542),
        "tether": ("275696", 0.3, 0.425),
        "bright-metal": ("d2d3ce", 0.851, 0.184),
    }
)


def wide_spine(frame):
    s = skin()
    rod(s, "wide-carbon", (0, -3.331, 0.001), (0, 3.331, 0.001), 0.098, 84)
    for d in (-1, 1):
        for k in (0.452, 1.43, 2.512, 3.115):
            y = d * k
            rod(s, "black-grip", (0, y - 0.039, 0.001), (0, y + 0.039, 0.001), 0.102, 64)
            for e in (-1, 1):
                rod(
                    s,
                    "rail-centre",
                    (0, y + 0.035 * e - 0.004, 0.001),
                    (0, y + 0.035 * e + 0.004, 0.001),
                    0.106,
                    64,
                )
                x = e * 0.112
                box(s, "rail-centre", (x, y, -0.035), (0.054, 0.084, 0.135), bevel=0.005)
                rod(s, "magnesium", (x, y, 0.029), (x, y, 0.042), 0.015, 23)
                drum(s, "black-grip", 0.007, 0.041, 0.044, 6, (x, y, 0))
        for j in (-1, 1):
            for i in range(4):
                y = (i + 0.5) * 0.768 * d
                pipe(
                    s,
                    "black-grip",
                    [
                        (j * 0.086, y - 0.351, -0.028),
                        (j * 0.162, y - 0.233, -0.025),
                        (j * 0.173, y + 0.215, -0.021),
                        (j * 0.123, y + 0.288, -0.071),
                    ],
                    0.014,
                )
                loc = (j * 0.174, y, -0.021)
                box(s, "titanium", loc, (0.035, 0.04, 0.034), bevel=0.003)
    finish(s, "full-length-spine", frame)
    s = skin()
    for side in (-1, 1):
        x = side * 0.178
        box(s, "wide-edge", (x, -1.497, 0.013), (0.113, 0.35, 0.169), bevel=0.011)
        box(s, "black-grip", (x, -1.499, 0.097), (0.103, 0.305, 0.013), bevel=0.004)
        for k in range(9):
            box(s, "titanium", (x, -1.492 + (k - 4) * 0.03, 0.106), (0.092, 0.009, 0.009), bevel=0.001)
    drum(s, "rail-centre", 0.139, 0.064, 0.128, 64, (0, 1.773, 0), 0.009)
    drum(s, "wide-edge", 0.169, 0.118, 0.144, 88, (0, 1.773, 0), 0.005)
    ring(s, "bright-metal", 0.155, 0.144, 0.003, 84, 8, (0, 1.773, 0))
    drum(s, "deck-panel", 0.021, 0.143, 0.152, 28, (0, 1.773, 0))
    for i in range(10):
        p = Vector((0, 1.773, 0)) + Vector(radial(tau * i / 10, 0.141, 0))
        drum(s, "oxidised-metal", 0.007, 0.143, 0.148, 6, p)
    finish(s, "axial-instruments", frame)


def end_stud(parent):
    s = skin()
    drum(s, "wide-carbon", 0.106, -0.147, 0.106, 72, origin, 0.009)
    drum(s, "black-grip", 0.113, -0.115, 0.063, 64)
    drum(s, "rail-centre", 0.086, -0.16, -0.127, 64, origin, 0.004)
    ring(s, "oxidised-metal", 0.084, -0.15, 0.005, 64)
    drum(s, "wide-carbon", 0.122, 0.065, 0.119, 84, origin, 0.007)
    drum(s, "rail-centre", 0.137, 0.108, 0.126, 84, origin, 0.003)
    drum(s, "black-grip", 0.098, 0.124, 0.138, 72)
    drum(s, "oxidised-metal", 0.054, 0.134, 0.141, 48)
    for i in range(6):
        p = radial(tau * i / 6, 0.113, 0)
        drum(s, "bright-metal", 0.009, 0.125, 0.13, 18, p)
        drum(s, "rail-centre", 0.005, 0.129, 0.131, 6, p)
    for d in (-1, 1):
        x = 0.121 * d
        clipped_pad(s, "rail-centre", x, -0.006, 0.092, 0.119, 0.083, 0.019, 0.008)
        for y in (-0.023, 0.013):
            drum(s, "magnesium", 0.008, 0.11, 0.116, 20, (x + d * 0.038, y, 0))
        box(s, "wide-carbon", (d * 0.111, -0.117, -0.008), (0.076, 0.145, 0.067), bevel=0.006)
    # Projecting faceplate with a forked roller. The wheel is recessed between cheeks.
    box(s, "wide-edge", (0, 0.11, -0.008), (0.149, 0.037, 0.112), bevel=0.008)
    for d in (-1, 1):
        box(s, "oxidised-metal", (d * 0.044, 0.147, -0.021), (0.011, 0.072, 0.056), bevel=0.005)
        for y in (-0.038, 0.032):
            rod(s, "steel", (d * 0.06, 0.127, y), (d * 0.06, 0.139, y), 0.008, 14)
    rod(s, "black-grip", (-0.036, 0.164, -0.024), (0.036, 0.164, -0.024), 0.039, 48)
    for d in (-1, 1):
        rod(s, "steel", (d * 0.036, 0.164, -0.024), (d * 0.038, 0.164, -0.024), 0.031, 40)
        rod(s, "titanium", (d * 0.037, 0.164, -0.024), (d * 0.059, 0.164, -0.024), 0.014, 22)
        rod(s, "black-grip", (d * 0.058, 0.164, -0.024), (d * 0.061, 0.164, -0.024), 0.01, 6)
    finish(s, "stacking-foot", parent, (0, 3.355, 0))


def segmented_disc(parent):
    s = skin()
    drum(s, "wide-carbon", 0.162, -0.039, 0.012, 80, origin, 0.006)
    ring(s, "oxidised-metal", 0.157, 0.009, 0.006, 88)
    # A recessed six-sector face with two narrow ribs and four dark bands.
    for j in range(6):
        a = tau * j / 6 - 0.139
        turn(
            s,
            "silvery-disc",
            [
                (0.011, 0.014),
                (0.151, 0.014),
                (0.154, 0.016),
                (0.154, 0.019),
                (0.148, 0.021),
                (0.021, 0.021),
                (0.011, 0.014),
            ],
            28,
            origin,
            (a + 0.016, a + tau / 6 - 0.016),
        )
        rod(
            s,
            "wide-carbon" if j % 3 else "titanium",
            radial(a, 0.011, 0.021),
            radial(a, 0.159, 0.023),
            0.0053 if j % 3 else 0.002,
            10,
        )
    for j in range(12):
        p = radial(tau * j / 12, 0.142, 0)
        drum(s, "wide-edge", 0.0036, 0.02, 0.0228, 14, p)
    for radius in (0.038, 0.047, 0.059, 0.069, 0.081, 0.094, 0.106, 0.119, 0.132):
        ring(s, "silver-fibre", radius, 0.021, 0.00068, 80, 6)
    drum(s, "steel", 0.021, 0.018, 0.027, 38)
    drum(s, "rail-centre", 0.014, 0.026, 0.029, 24)
    drum(s, "silver-fibre", 0.007, 0.028, 0.034, 6)
    return finish(s, "partitioned-disc", parent, sectors=6)


def wide_brackets(frame):
    for direction in (-1, 1):
        end = node(
            "large-head" if direction > 0 else "large-tail", frame, (0, 0, 0), pi if direction < 0 else 0
        )
        end_stud(end)
        for d in (-1, 1):
            x = d * 0.68
            if d == -1 and direction == -1:
                part = segmented_disc(end)
                template = part
            else:
                part = linked(template, end, "partitioned-disc")
            part.location = (x, 3.323, 0.007)
            part.rotation_euler = (-0.627, 0.075 * d, -0.235 * d)
            part.scale = (0.93, 0.93, 0.93)
            s = skin()
            # Oblique back, axle and bearing tabs at the deck.
            box(s, "rail-centre", (d * 0.687, 3.233, -0.057), (1.103, 0.09, 0.09), bevel=0.011)
            rod(s, "titanium", (x - 0.148, 3.216, -0.051), (x + 0.152, 3.216, -0.051), 0.024, 28)
            for k in (-1, 1):
                rod(
                    s, "wide-carbon", (x + 0.109 * k, 3.214, -0.038), (x + 0.036 * k, 3.295, 0.021), 0.026, 20
                )
                box(s, "rail-centre", (x + 0.11 * k, 3.224, -0.039), (0.066, 0.06, 0.133), bevel=0.016)
                drum(s, "magnesium", 0.011, 0.023, 0.031, 19, (x + 0.11 * k, 3.224, 0))
            for j in range(7):
                u = d * (0.204 + 0.147 * j)
                drum(s, "magnesium", 0.009, -0.013, -0.006, 16, (u, 3.238, 0))
                drum(s, "black-grip", 0.004, -0.006, -0.005, 6, (u, 3.238, 0))
            # Tubular end housings and a short service loop at each corner.
            u = d * 1.008
            rod(s, "wide-edge", (u, 3.186, 0.012), (u, 3.363, 0.012), 0.068, 48)
            rod(s, "rail-centre", (u, 3.305, 0.012), (u, 3.424, 0.012), 0.079, 48)
            rod(s, "oxidised-metal", (u, 3.398, 0.012), (u, 3.425, 0.012), 0.061, 46)
            for i in range(3):
                y = 3.352 + 0.018 * i
                rod(s, "black-grip", (u, y, 0.012), (u, y + 0.009, 0.012), 0.081, 44)
            rod(s, "bright-metal", (u, 3.415, 0.012), (u + 0.034 * d, 3.444, 0.023), 0.039, 44)
            tone = "boot" if direction == 1 else "black-grip"
            rod(s, tone, (u + 0.018 * d, 3.433, 0.018), (u + 0.047 * d, 3.46, 0.028), 0.042, 48)
            rod(
                s,
                "sleeve" if direction == 1 else "rail-centre",
                (u + 0.041 * d, 3.455, 0.026),
                (u + 0.05 * d, 3.463, 0.029),
                0.043,
                48,
            )
            for k in (-1, 1):
                p = d * (0.843 + k * 0.029)
                pipe(
                    s,
                    "tether" if k == 1 else "wide-carbon",
                    [
                        (p, 3.228, -0.017),
                        (p, 3.282, 0.073),
                        (d * (0.895 + k * 0.052), 3.333, 0.093),
                        (d * 0.973, 3.315, 0.051),
                        (d * 1.086, 3.28, 0.062),
                    ],
                    0.006,
                )
            box(s, "wide-edge", (d * 0.864, 3.245, 0.044), (0.106, 0.107, 0.061), bevel=0.008)
            # Two bent cheeks and a small inclined end roller.
            for i in (-1, 1):
                a = (d * (0.118 + i * 0.021), 3.352, 0.06)
                b = (d * (0.358 + i * 0.021), 3.36, -0.094)
                rod(s, "rail-centre", a, b, 0.014, 12)
                rod(s, "rail-centre", b, (d * 0.473, 3.27, -0.049), 0.015, 14)
            a = (d * 0.344, 3.318, -0.063)
            b = (d * 0.416, 3.416, 0.004)
            rod(s, "bright-metal", a, b, 0.014, 18)
            rod(s, "titanium", b, (d * 0.494, 3.439, 0.029), 0.042, 48)
            rod(s, "bright-metal", (d * 0.461, 3.429, 0.018), (d * 0.5, 3.443, 0.033), 0.049, 46)
            pipe(
                s,
                "tether",
                [
                    (d * 0.228, 3.263, -0.012),
                    (d * 0.272, 3.326, 0.06),
                    (d * 0.345, 3.312, 0.053),
                    (d * 0.387, 3.293, -0.035),
                ],
                0.006,
            )
            finish(s, "edge-frame", end)
