"""Repeating Tower 2 columns, chevrons, hoist rails and interior access galleries."""

T2_PITCH = 6.84
T2_SILL = 11.4
T2_ROOF = T2_SILL + 18 * T2_PITCH
T2_LEG = 5.97


def t2_column(bay):
    p = T2_PITCH
    # The outside skin is lighter than the cross-bracing. Recessed channels
    # and splice plates break the continuous highlight at each storey.
    s = skin()
    box(s, "sb-rail", (0, 0, p / 2), (1.506, 1.506, p), bevel=0.061)
    for j in range(4):
        a = j * pi / 2
        for d in (-1, 1):
            x = 0.675 * d
            plate(s, "sb-zinc", a, 0.753, p / 2, 0.071, p - 0.021, 0.048, 0.011, x)
            plate(s, "sb-flange", a, 0.763, 0.499, 0.238, 0.763, 0.054, 0.018, 0.418 * d)
            for h in (0.234, 0.416, 0.606, 0.782):
                bolt(s, "sb-zinc", a, 0.789, h, 0.035, 0.037, 0.418 * d)
        plate(s, "sb-shoe", a, 0.761, p / 2, 0.024, p - 0.018, 0.024, 0.004)
    sb_box_joint(s, 0, 0, 0.089, 1.907, 1.895, 0.166)
    for h in (0.03, 0.155):
        box(s, "sb-rail", (0, 0, h), (1.911, 1.91, 0.036), bevel=0.013)
    column = finish(s, "t2-leg-a", bay, (T2_LEG, -T2_LEG, 0))
    for i, (x, y) in enumerate(((1, 1), (-1, 1), (-1, -1)), 2):
        sb_link(column, bay, "t2-leg", i, (x * T2_LEG, y * T2_LEG, 0), pi / 2 * (i - 1))


def t2_lattice(bay):
    p = T2_PITCH
    # V braces land on paired gussets. Inner flanges are visible through
    # the uncovered sides, especially just below the hoist house.
    s = skin()
    y = -T2_LEG
    sb_line(s, "sb-primer", (-5.844, y, 0.319), (5.844, y, 0.319), 0.742, 0.609, True)
    for d in (-1, 1):
        sb_line(s, "sb-shoe", (0.124 * d, y, 0.546), (5.626 * d, y, p - 0.225), 0.591, 0.648)
        sb_line(
            s, "sb-primer", (0.387 * d, y + 0.296, 0.941), (5.384 * d, y + 0.296, p - 0.535), 0.079, 0.556
        )
        for x, z, t in ((0.491, 0.484, 1), (5.031, p - 0.109, -1)):
            for u in (-1, 1):
                points = [
                    (x * d, y + u * 0.334, z),
                    (d * (x - 0.814 * t), y + u * 0.334, z),
                    (d * (x - 0.339 * t), y + u * 0.334, z + 0.878 * t),
                    (d * (x + 0.462 * t), y + u * 0.334, z + 0.927 * t),
                ]
                shift = Vector((0, u * 0.042, 0))
                loft(
                    s,
                    "sb-flange",
                    [points, [tuple(Vector(pt) + shift) for pt in points]],
                    caps=True,
                    smooth=False,
                )
                for j in range(3):
                    for k in range(3):
                        dx = d * (x + (0.142 * (j - 1) + 0.113 * (k - 1)) * t)
                        zz = z + (0.337 + 0.171 * k) * t
                        rod(s, "sb-rail", (dx, y + u * 0.366, zz), (dx, y + u * 0.402, zz), 0.036, 6)
        # Small horizontal outriggers and alternating stair supports.
        sb_line(
            s, "sb-primer", (d * 5.21, y, p - 0.104), (d * 4.04, y + 1.776, p - 0.104), 0.163, 0.274, True
        )
        box(s, "sb-warm", (d * 4.2, y + 0.804, p - 0.234), (0.323, 1.718, 0.331), bevel=0.026)
    panel = finish(s, "t2-vee-01", bay)
    for i in range(1, 4):
        sb_link(panel, bay, "t2-vee", i, origin, i * pi / 2)


def t2_stairs(bay):
    p = T2_PITCH
    s = skin()
    # Paired switchbacks around a central service opening.
    for side in (-1, 1):
        x = -1.207 + side * 0.814
        y = 2.981 * side
        start = 0 if side == 1 else p * 0.5
        sb_steps(s, (x, -y, start), (x, y, start + 0.5 * p), 1.437, 19)
        sb_walk(s, -1.207, y + side * 0.689, start + 0.5 * p, 3.144, 1.367, "rbl" if side == 1 else "frl")
        sb_line(s, "sb-flange", (-1.2, side * 4.17, 0.099), (-1.2, side * 4.17, p + 0.09), 0.201, 0.197)
        sb_line(
            s, "sb-primer", (-2.79, side * 3.72, 0.122), (-2.79, side * 3.72, p + 0.094), 0.241, 0.183, True
        )
    sb_walk(s, -4.062, -0.041, p, 1.838, 10.58, "rl")
    sb_walk(s, 0.83, -4.697, p, 8.17, 1.172, "fr")
    sb_walk(s, 3.742, 2.761, p, 2.58, 4.109, "bl")
    for d in (-1, 1):
        sb_line(
            s, "sb-flange", (-5.763, d * 3.19, p - 0.291), (5.763, d * 3.19, p - 0.291), 0.271, 0.305, True
        )
        sb_line(s, "sb-shoe", (d * 3.67, -5.812, p - 0.171), (d * 3.67, 5.812, p - 0.171), 0.297, 0.356, True)
    finish(s, "t2-switchback", bay)
    s = skin()
    for x in (1.116, 3.814):
        for y in (-2.874, 0.22):
            sb_line(s, "sb-shoe", (x, y, 0), (x, y, p), 0.14, 0.15, True)
        sb_line(s, "sb-primer", (x, -2.83, 0.176), (x, 0.176, p - 0.442), 0.127, 0.125)
        sb_line(s, "sb-primer", (x, -2.83, p - 0.442), (x, 0.176, 0.176), 0.123, 0.113)
        sb_line(s, "sb-shadow", (x, -2.84, 0.176), (x, 0.185, 0.176), 0.153, 0.17)
        box(s, "sb-rail", (x, -1.411, p / 2), (0.081, 0.144, p))
    for y in (-2.858, 0.238):
        for z in (0.268, p * 0.47, p - 0.537):
            box(s, "sb-rail", (2.461, y, z), (2.813, 0.121, 0.115))
        for i in range(13):
            box(s, "sb-shoe", (1.269 + i * 0.197, y, p / 2), (0.028, 0.025, p))
    finish(s, "t2-lift-shaft", bay)


def t2_tracks(bay):
    s = skin()
    for d in (-1, 1):
        x = d * T2_LEG
        for y, w, b, key in (
            (-6.82, 1.153, 0.212, "sb-rail"),
            (-7.082, 0.234, 0.379, "sb-shadow"),
            (-7.324, 0.665, 0.192, "sb-cap"),
            (-7.422, 0.247, 0.036, "sb-flange"),
        ):
            box(s, key, (x, y, T2_PITCH / 2), (w, b, T2_PITCH), bevel=0.014)
        for i in range(8):
            h = 0.404 + i * 0.853
            for u in (-1, 1):
                a, b = x + 0.183 * u, x + 0.421 * u
                box(s, "sb-flange", ((a + b) / 2, -7.031, h), (0.243, 0.309, 0.138), bevel=0.027)
                bolt(s, "sb-zinc", 0, 7.19, h, 0.043, 0.067, b)
            box(s, "sb-shoe", (x + d * 0.868, -6.031, h), (0.382, 0.433, 0.193), bevel=0.022)
        for u in (-1, 1):
            x1 = d * 6.942
            box(s, "sb-flange", (x1, -6.031 + 0.16 * u, T2_PITCH / 2), (0.17, 0.154, T2_PITCH))
            box(s, "sb-rail", (d * 7.054, -6.031 + 0.16 * u, T2_PITCH / 2), (0.09, 0.211, T2_PITCH))
    finish(s, "t2-tracks", bay)


def t2_pipes(bay):
    s = skin()
    for i, (x, r) in enumerate(
        (
            (-4.71, 0.423),
            (-3.77, 0.37),
            (-2.879, 0.332),
            (1.129, 0.159),
            (1.614, 0.197),
            (2.106, 0.224),
            (2.766, 0.315),
            (3.55, 0.336),
            (4.474, 0.435),
        )
    ):
        y = 5.526
        drum(s, "sb-rail" if i % 3 else "sb-cap", r, 0.003, T2_PITCH, 24, (x, y, 0))
        for z in (0.402, 2.74, 5.612):
            ring(s, "sb-shoe", r, z, 0.019, 24, 6, (x, y, 0))
        for z in (1.087, 4.632):
            drum(s, "sb-primer", r + 0.045, z - 0.083, z + 0.083, 24, (x, y, 0), bevel=0.016)
            box(s, "sb-flange", (x, 5.874, z), (r, 1.028, 0.129))
    sb_ladder(s, -0.873, 5.92, 0, T2_PITCH)
    for h in (1.087, 4.632):
        sb_line(s, "sb-flange", (-5.245, 6.411, h), (5.245, 6.411, h), 0.213, 0.224, True)
    finish(s, "t2-riser-rack", bay)


def t2_body(root):
    cage = node("t2-stack", root, (0, 0, T2_SILL), levels=18, levelHeight=T2_PITCH)
    bay = node("t2-bay-01", cage)
    t2_column(bay)
    t2_lattice(bay)
    t2_stairs(bay)
    t2_tracks(bay)
    t2_pipes(bay)
    for i in range(1, 18):
        sb_link(bay, cage, "t2-bay", i + 1, (0, 0, T2_PITCH * i))
