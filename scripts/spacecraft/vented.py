"""Exterior of the vented adapter first flown on IFT-2. Local Z starts at the lower rim."""


def vented_adapter(root, base=69.2, detachable=False):
    # Aperture count is a visual estimate from foreshortened photos.
    groups = 5
    slots = 13
    total = groups * 16
    step = tau / total
    root = node("hotstage", root, (0, 0, base), rows=2, ventsPerRow=groups * slots, detachable=detachable)
    frame = skin()
    for lo, hi in ((0, 0.063), (0.859, 0.931), (1.744, 1.8)):
        turn(
            frame,
            "steel-B",
            [
                (4.357, lo),
                (4.492, lo),
                (4.5, lo + 0.009),
                (4.5, hi - 0.009),
                (4.491, hi),
                (4.357, hi),
                (4.357, lo),
            ],
            144,
        )
        ring(frame, "weld", 4.5, lo + 0.019, 0.01, 136, 6)
    finish(frame, "rolled-interstage-bands", root)

    # Each half-post terminates in a pair of smooth radiused corners.
    # The opening between two adjacent posts remains hollow all the way through.
    pitch = 4.50 * step
    panel = skin()
    for i in range(slots + 1):
        a = (i - slots * 0.5) * step
        for lo, hi in ((0.058, 0.864), (0.926, 1.748)):
            rows = []
            for z, w in (
                (lo, 0.501),
                (lo + 0.008, 0.407),
                (lo + 0.021, 0.289),
                (lo + 0.05, 0.183),
                (lo + 0.083, 0.142),
                (lo + 0.131, 0.133),
                (hi - 0.126, 0.133),
                (hi - 0.079, 0.145),
                (hi - 0.039, 0.216),
                (hi - 0.017, 0.331),
                (hi - 0.006, 0.418),
                (hi, 0.501),
            ):
                rows.append(
                    [
                        radial(a, r, z, t * w * pitch)
                        for r, t in (
                            (4.369, -1),
                            (4.485, -1),
                            (4.501, -0.882),
                            (4.501, 0.882),
                            (4.485, 1),
                            (4.369, 1),
                        )
                    ]
                )
            loft(panel, "steel-A", rows, caps=True)
        rod(panel, "bell-alloy", radial(a, 4.359, 0.046), radial(a, 4.359, 1.756), 0.034, 8)
        for z in (0.109, 0.729, 1.029, 1.693):
            bolt(panel, "titanium", a, 4.499, z, 0.012, 0.012, n=6)
    a = pi / groups
    turn(
        panel,
        "steel-C",
        [(4.374, 0.038), (4.489, 0.038), (4.489, 1.752), (4.374, 1.752), (4.374, 0.038)],
        10,
        arc=(a - step * 1.466, a + step * 1.466),
    )
    for d in (-1, 0, 1):
        plate(panel, "titanium", a, 4.518, 0.897, 0.086, 1.724, 0.082, 0.013, d * 0.289)
        for k in range(7):
            bolt(panel, "bell-alloy", a, 4.544, 0.158 + k * 0.238, 0.022, 0.034, d * 0.289)
    section = finish(panel, "double-vent-bay-1", root, columns=slots)
    for i in range(1, groups):
        linked(section, root, "double-vent-bay-" + str(i + 1)).rotation_euler.z = tau * i / groups

    # Shallow cap and annular braces visible from the two sides in the lift photos.
    s = skin()
    turn(
        s,
        "bell-alloy",
        [
            (2.084, 1.601),
            (2.142, 1.596),
            (2.221, 1.557),
            (4.16, 0.158),
            (4.269, 0.104),
            (4.352, 0.099),
            (4.354, 0.053),
            (4.226, 0.052),
            (4.108, 0.122),
            (2.183, 1.503),
            (2.068, 1.536),
        ],
        144,
    )
    drum(s, "titanium", 2.114, 1.531, 1.605, 144, bevel=0.018)
    for r, z in ((2.187, 1.555), (4.303, 0.075), (1.134, 1.495), (0.565, 1.47)):
        ring(s, "steel-C", r, z, 0.036, 120, 8)
    for i in range(24):
        a = tau * i / 24
        rod(s, "weld", radial(a, 4.201, 0.137), radial(a, 2.193, 1.581), 0.013, 6)
        rod(s, "steel-C", radial(a, 2.169, 1.466), radial(a, 4.298, 0.057), 0.046, 8)
        rod(s, "titanium", radial(a, 4.296, 0.083), radial(a, 4.403, 0.164), 0.038, 8)
        if i % 2 == 0:
            rod(s, "steel-B", radial(a, 0.372, 1.479), radial(a, 2.17, 1.477), 0.033, 8)
    finish(s, "interstage-deflector", root)
    return root
