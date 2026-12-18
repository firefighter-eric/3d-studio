"""Outboard square array. Only its silhouette, trusses and back grid can
be read from the orbital artwork. The face is a visual approximation.
"""


def phone_section(panel):
    s = skin()
    # Five panel divisions along the edge. The internal textures are modelled
    # as separate metallic surfaces and geometry shared by all 25 bays.
    clipped_pad(s, "panel-brace", 0, 0, -0.053, 0.548, 0.525, 0.046, 0.012)
    clipped_pad(s, "wave-skin", 0, 0, -0.012, 0.543, 0.522, 0.012, 0.008)
    for i in range(9):
        v = (i - 4) * 0.0646
        box(s, "tile-core", (0, v, 0.00032), (0.539, 0.0012, 0.0008))
        u = (i - 4) * 0.067
        box(s, "tile-core", (u, 0, 0.00024), (0.0012, 0.519, 0.0008))
    for i in range(8):
        x = (i - 3.5) * 0.067
        for j in range(8):
            y = (j - 3.5) * 0.0646
            origin_xy = (x, y, 0)
            # Soft bosses in the reflective side opposite the array.
            drum(s, "thermal-edge", 0.014, -0.0008, 0.0014, 16, origin_xy)
            drum(s, "panel-foil", 0.012, 0.0013, 0.0023, 16, origin_xy)
            # Narrow annular border around each exposed face.
            turn(
                s,
                "tile-core",
                [
                    (0.023, -0.0581),
                    (0.026, -0.0581),
                    (0.028, -0.055),
                    (0.028, -0.052),
                    (0.024, -0.052),
                    (0.023, -0.0581),
                ],
                24,
                origin_xy,
            )
            turn(
                s,
                "contact-rim",
                [
                    (0, -0.059),
                    (0.006, -0.059),
                    (0.0068, -0.0591),
                    (0.0075, -0.06),
                    (0.009, -0.0602),
                    (0.021, -0.0602),
                    (0.022, -0.06),
                    (0.0242, -0.0584),
                    (0.0247, -0.057),
                    (0.024, -0.055),
                ],
                32,
                origin_xy,
            )
            drum(s, "tile-core", 0.0039, -0.0593, -0.058, 20, origin_xy)
    for d in (-1, 1):
        for p in (-1, 1):
            loc = (d * 0.266, p * 0.257, 0)
            drum(s, "steel", 0.0064, 0.0006, 0.003, 20, loc)
            drum(s, "black-metal", 0.003, 0.0029, 0.0037, 6, loc)
    sub = finish(s, "cellular-section", panel, patches=64)
    for j in range(25):
        current = linked(sub, panel, "cellular-section-" + str(j + 1)) if j else sub
        current.location = ((j % 5 - 2) * 0.551, (j // 5 - 2) * 0.529, 0)


def phone_array(bus):
    g = node("outboard-frame", bus, (0, -4.735, -0.05))
    phone_section(node("phone-subpanels", g))
    s = skin()
    # Thin corner radii and five edge clips on either side of the aperture.
    for d in (-1, 1):
        x, y = d * 1.39, d * 1.337
        box(s, "black-metal", (x, 0, -0.026), (0.03, 2.693, 0.074), bevel=0.004)
        box(s, "edge-braid", (0, y, -0.027), (2.789, 0.026, 0.077), bevel=0.004)
        box(s, "thermal-edge", (x, 0, 0.011), (0.018, 2.686, 0.009), bevel=0.002)
        for i in range(5):
            u = (i - 2) * 0.529
            box(s, "edge-braid", (d * 1.362, u, 0.009), (0.115, 0.178, 0.024), bevel=0.005)
            box(s, "panel-brace", (d * 1.402, u, -0.019), (0.024, 0.149, 0.061), bevel=0.005)
            for k in (-1, 1):
                loc = (1.338 * d, u + k * 0.061, 0)
                drum(s, "tile-core", 0.009, 0.017, 0.023, 18, loc)
                drum(s, "black-metal", 0.004, 0.022, 0.0234, 6, loc)
        for j in range(16):
            u = (j - 7.5) * 0.173
            drum(s, "panel-brace", 0.006, 0.011, 0.014, 12, (u, y, 0))
    for i in range(4):
        a = (i - 1.5) * 0.551
        b = (i - 1.5) * 0.529
        box(s, "edge-braid", (a, 0, -0.037), (0.012, 2.657, 0.037), bevel=0.002)
        box(s, "edge-braid", (0, b, -0.034), (2.777, 0.012, 0.039), bevel=0.002)
    finish(s, "rim-fasteners", g)
    # Parallel rails with a restrained web, rising from the spine.
    # Their saddles sit on the rear of the overhanging array.
    parent = node("mast-pair", bus)
    for d in (-1, 1):
        x = 0.175 * d
        s = skin()
        for z in (0.026, 0.099):
            box(s, "black-metal", (x, -4.014, z), (0.029, 4.014, 0.019), bevel=0.003)
            box(s, "thermal-edge", (x, -4.014, z + 0.008), (0.026, 3.988, 0.004), bevel=0.0012)
        for i in range(75):
            t = -2.009 - i * 0.0535
            z = 0.0625 + 0.034 * (-1) ** i
            rod(s, "panel-brace", (x, t, z), (x, t - 0.0535, 0.125 - z), 0.009, 10)
            if i % 10 == 0:
                offset = Vector((0.018, 0, 0))
                a = Vector((x, t, 0.067))
                rod(s, "edge-braid", a - offset, a + offset, 0.014, 20)
                rod(s, "carbon", a - offset * 1.2, a + offset * 1.2, 0.007, 6)
            if i % 5 == 0:
                rod(s, "steel", (x - 0.017, t, z), (x + 0.017, t, z), 0.0067, 14)
        for j in range(6):
            y = -3.412 - j * 0.528
            box(s, "panel-brace", (x, y, -0.015), (0.054, 0.049, 0.076), bevel=0.006)
            rod(s, "titanium", (x - 0.041, y, 0.025), (x + 0.041, y, 0.025), 0.029, 32)
            for k in (-1, 1):
                rod(s, "steel", (x + k * 0.041, y, 0.025), (x + k * 0.05, y, 0.025), 0.017, 22)
                rod(s, "black-metal", (x + k * 0.049, y, 0.025), (x + k * 0.051, y, 0.025), 0.009, 6)
        for y in (-2.065, -3.413):
            box(s, "black-metal", (x, y, 0.041), (0.09, 0.076, 0.115), bevel=0.008)
            rod(s, "edge-braid", (0, y, 0.039), (x, y, 0.039), 0.023, 26)
            rod(s, "steel", (x - 0.041, y, 0.041), (x + 0.041, y, 0.041), 0.035, 40)
            rod(s, "black-metal", (x - 0.053, y, 0.041), (x + 0.053, y, 0.041), 0.019, 6)
        pipe(
            s,
            "black-metal",
            [
                (x - 0.087 * d, -2.006, 0.051),
                (x - 0.049 * d, -2.178, 0.049),
                (x - 0.047 * d, -3.3, 0.036),
                (x - 0.061 * d, -3.506, 0.018),
                (x - 0.066 * d, -3.551, -0.051),
            ],
            0.008,
        )
        for j in range(4):
            y = -2.185 - 0.345 * j
            box(s, "titanium", (x - 0.035 * d, y, 0.052), (0.064, 0.017, 0.049), bevel=0.004)
            box(s, "black-metal", (x - 0.052 * d, y, 0.052), (0.025, 0.028, 0.024), bevel=0.007)
        finish(s, "cell-mast", parent)
