"""Panel outlines estimated from the SpaceX sun visor illustration."""


def shade_pair(root):
    finishes.update(
        {
            "visor-fabric": ("17191b", 0.061, 0.442),
            "visor-edge": ("333640", 0.162, 0.409),
            "visor-seal": ("282b34", 0.164, 0.372),
        }
    )
    # X and vertical coordinates of the two different blanks in the deployed position.
    notched = [
        (0.543, 0),
        (0.161, 0),
        (0.009, -0.145),
        (0.009, -0.407),
        (0.647, -0.407),
        (0.657, -0.458),
        (0.837, -0.458),
        (0.866, -0.407),
        (1.146, -0.407),
        (1.146, -0.255),
        (0.884, -0.255),
    ]
    extended = [
        (-0.296, 0),
        (-1.12, 0),
        (-1.302, -0.182),
        (-1.531, -0.182),
        (-1.531, -0.458),
        (-0.366, -0.458),
    ]
    axle_y = -0.602
    z = 0.464
    frame = skin()
    for label, poly, hinges in (
        ("notched", notched, (0.187, 0.519)),
        ("extended", extended, (-1.087, -0.332)),
    ):
        pivot = node(label + "-shade", root, (0, axle_y, z))
        sheet = skin()
        clip_plate(sheet, "visor-fabric", poly, -0.0021, 0.0042, 0.00052)
        for i, (x, y) in enumerate(poly):
            u, v = poly[i - 1]
            length = sqrt((x - u) ** 2 + (y - v) ** 2)
            nx, ny = (v - y) / length, (x - u) / length
            rod(sheet, "visor-edge", (u, v, 0), (x, y, 0), 0.00281, 10)
            for d in (-1, 1):
                a = (u + 0.005 * nx + 0.017 * (x - u), v + 0.005 * ny + 0.017 * (y - v), d * 0.002)
                b = (x + 0.005 * nx + 0.017 * (u - x), y + 0.005 * ny + 0.017 * (v - y), d * 0.002)
                rod(sheet, "visor-seal", a, b, 0.00082, 8)
        panel = finish(sheet, label + "-blank", pivot)
        panel.rotation_euler.x = pi / 2
        moving = skin()
        for x in hinges:
            # The centre of each barrel is the rotation line shared by both inspection poses.
            rod(moving, "titanium", (x - 0.015, 0, 0), (x + 0.015, 0, 0), 0.009, 24)
            for d in (-1, 1):
                box(moving, "magnesium", (x, d * 0.004, -0.02), (0.027, 0.003, 0.04), bevel=0.0012)
                for h in (-0.017, -0.03):
                    rod(
                        moving,
                        "engine-alloy",
                        (x + 0.006 * d, -0.006, h),
                        (x + 0.006 * d, 0.006, h),
                        0.0026,
                        12,
                    )
                xx = x + 0.023 * d
                rod(frame, "steel", (xx - 0.006, axle_y, z), (xx + 0.006, axle_y, z), 0.01, 28)
                rod(frame, "brass", (xx - 0.009, axle_y, z), (xx + 0.009, axle_y, z), 0.005, 12)
                box(frame, "aluminium-face", (xx, axle_y, z + 0.03), (0.012, 0.012, 0.055), bevel=0.002)
                box(frame, "steel", (xx, axle_y + 0.054, z + 0.06), (0.016, 0.12, 0.014), bevel=0.0017)
                pipe(
                    frame,
                    "titanium",
                    [
                        (xx, axle_y, z + 0.012),
                        (xx, axle_y + 0.038, z + 0.054),
                        (xx, axle_y + 0.068, z + 0.058),
                    ],
                    0.0032,
                )
                for t in (0.031, 0.093):
                    drum(frame, "seal", 0.004, z + 0.049, z + 0.068, 6, (xx, axle_y + t, 0))
            rod(frame, "steel", (x - 0.033, axle_y, z), (x + 0.033, axle_y, z), 0.0029, 16)
        finish(moving, label + "-clamps", pivot)
    finish(frame, "shade-hinges", root)
