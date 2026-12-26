"""Tower 2 carriage, with two pairs of bogies on each fixed guide.

Use the tower footprint for XY and the lowest edge of the traveller for Z.
The interface above the top shelf takes the yokes from tower_two.py.
"""

CS_Z = 18.6
CS_X = 7.94
CS_Y = -11.05
CS_SHIFT = 22.45
CS_AXIS = 34.5
CS_ANGLE = 0.561


def cs_roller(parent):
    s = skin()
    # Work in the wheel's plane, then rotate the whole wheel onto the pin.
    turn(
        s,
        "sb-shadow",
        [
            (0.095, -0.285),
            (0.323, -0.285),
            (0.376, -0.267),
            (0.409, -0.216),
            (0.413, -0.178),
            (0.413, 0.178),
            (0.409, 0.216),
            (0.376, 0.267),
            (0.323, 0.285),
            (0.095, 0.285),
            (0.095, -0.285),
        ],
        64,
    )
    for d in (-1, 1):
        for r, w in ((0.335, 0.028), (0.387, 0.014), (0.231, 0.043), (0.137, 0.03)):
            ring(s, "sb-rail", r, d * 0.277, w, 64, 10)
        for i in range(10):
            a = i * tau / 10
            x, y, h = radial(a, 0.287, 0.29 * d)
            drum(s, "sb-cap", 0.019, h - 0.027, h + 0.027, 6, (x, y, 0))
    drum(s, "sb-shoe", 0.154, -0.586, 0.586, 48, bevel=0.022)
    for d in (-1, 1):
        h = 0.584 * d
        drum(s, "sb-cap", 0.121, h - 0.065, h + 0.065, 12, bevel=0.013)
        drum(s, "sb-rust", 0.043, h - 0.081, h + 0.081, 16)
    wheel = finish(s, "cs-guide-roller", parent)
    return wheel


def cs_bogie(root):
    master = node("cs-bogie-01", root, at=(5.5521, -7.333, 2.087))
    s = skin()
    for d in (-1, 1):
        x = d * 0.474
        sb_line(s, "sb-flange", (x, -0.467, -1.716), (x, -0.467, 1.716), 0.216, 0.81)
        for z in (-1.147, 0, 1.147):
            box(s, "sb-primer", (x, -0.239, z), (0.199, 1.033, 0.864), bevel=0.095)
            for h in (z - 0.323, z + 0.323):
                for v in (-0.147, 0.094):
                    rod(s, "sb-zinc", (d * 0.546, v, h), (d * 0.611, v, h), 0.046, 6)
        for z in (-1.747, 1.747):
            sb_box_joint(s, x, -0.473, z, 0.366, 0.97, 0.114)
    for z in (-1.392, 1.392):
        box(s, "sb-shoe", (0, -0.641, z), (1.163, 0.291, 0.326), bevel=0.024)
    finish(s, "cs-roller-clevis", master)
    roll = cs_roller(master)
    roll.rotation_euler.y = pi * 0.5
    for d in (-1, 1):
        copy = linked(roll, master, "cs-positive" if d == 1 else "cs-negative")
        copy.location.z = 1.147 * d
    for i, (x, z) in enumerate(((-5.5521, 2.087), (5.5521, 16.184), (-5.5521, 16.184)), 2):
        sb_link(master, root, "cs-bogie", i, (x, -7.333, z))


def cs_hinge(parent):
    s = skin()
    drum(s, "sb-flange", 0.462, 0.278, 18.187, 64)
    for h in (0.94, 4.292, 13.525, 17.043):
        for d in (-1, 1):
            z = h + d * 0.367
            box(s, "sb-primer", (0, 1.083, z), (1.466, 2.133, 0.32), bevel=0.061)
            drum(s, "sb-flange", 0.837, z - 0.161, z + 0.161, 64, bevel=0.03)
            ring(s, "sb-shoe", 0.718, z + d * 0.146, 0.062, 56, 8)
            ring(s, "sb-cap", 0.506, z + d * 0.164, 0.03, 56, 8)
            for j in range(16):
                a = j * tau / 16
                x, y, _ = radial(a, 0.612, 0)
                drum(s, "sb-zinc", 0.048, z - 0.221, z + 0.221, 6, (x, y, 0))
        drum(s, "sb-black", 0.67, h - 0.202, h + 0.202, 64, bevel=0.026)
        drum(s, "sb-warm", 0.71, h - 0.146, h + 0.146, 64, bevel=0.028)
    for z in (0.176, 18.261):
        drum(s, "sb-rail", 0.546, z - 0.133, z + 0.133, 64, bevel=0.018)
        for j in range(20):
            a = j * tau / 20
            drum(s, "sb-shadow", 0.048, z - 0.176, z + 0.176, 8, radial(a, 0.453, 0))
    finish(s, "cs-pintle", parent)


def cs_shelf(root):
    s = skin()
    for d in (-1, 1):
        for x, w, y in ((d * 5.552, 0.979, -8.484), (d * 7.94, 0.899, -9.361)):
            box(s, "sb-primer", (x, y, 9.306), (w, 1.012, 18.467), bevel=0.072)
            for z in (0.164, 4.446, 9.233, 13.974, 18.473):
                sb_box_joint(s, x, y, z, w + 0.238, 1.253, 0.165)
        for h in (0.94, 4.292, 9.233, 13.525, 17.043):
            sb_line(s, "sb-shoe", (d * 5.552, -8.484, h), (d * 7.94, -9.361, h), 0.767, 0.711)
        for k in range(4):
            a, b = (5.552, 7.94) if k % 2 else (7.94, 5.552)
            sb_line(
                s,
                "sb-primer",
                (a * d, -8.933, 0.87 + 4.083 * k),
                (b * d, -8.933, 0.87 + (k + 1) * 4.083),
                0.379,
                0.496,
            )
        # Hanger between the lowered hoist yoke and the top crossmember.
        x = d * 4.605
        box(s, "sb-primer", (x, -8.476, 18.645), (3.771, 1.847, 0.413), bevel=0.03)
        for v in (-1, 1):
            sb_bolts(
                s,
                (x - 1.67, -8.476 + v * 0.811, 18.856),
                (x + 1.67, -8.476 + v * 0.811, 18.856),
                14,
                0.044,
                0.066,
            )
        for j in range(7):
            u = x + (j - 3) * 0.3776
            box(s, "sb-shadow", (u, -8.476, 18.227), (0.114, 1.714, 0.532), bevel=0.017)
    for y in (-9.376, -7.685):
        for h in (0.445, 8.95, 17.943):
            sb_line(s, "sb-primer", (-5.619, y, h), (5.619, y, h), 0.583, 0.866)
        for d in (-1, 1):
            for j in range(2):
                h = 0.445 + 8.71 * j
                sb_line(s, "sb-shoe", (5.552 * d, y, h), (0, y, h + 4.52), 0.449, 0.557)
                sb_line(s, "sb-primer", (5.552 * d, y, h + 8.705), (0, y, h + 4.52), 0.449, 0.557)
                sb_line(s, "sb-shadow", (5.552 * d, y, h + 4.52), (0, y, h + 4.52), 0.25, 0.34, True)
                for i in range(2):
                    a = h + 4.52
                    box(
                        s,
                        "sb-flange",
                        (0, y + (-0.312 if i == 0 else 0.312), a),
                        (1.29, 0.081, 1.74),
                        bevel=0.017,
                    )
                    for v in range(6):
                        u = y + (-0.353 if i == 0 else 0.353)
                        rod(
                            s,
                            "sb-rail",
                            (d * 0.459, u, a - 0.682 + 0.267 * v),
                            (d * 0.459, u + (-0.044 if i == 0 else 0.044), a - 0.682 + 0.267 * v),
                            0.053,
                            6,
                        )
    sb_walk(s, 0, -8.513, 1.011, 9.98, 1.506)
    sb_walk(s, 0, -8.513, 9.961, 9.98, 1.526)
    sb_walk(s, 0, -8.513, 18.466, 5.425, 1.523, "fb")
    sb_ladder(s, 0.027, -8.136, 1.041, 16.952, 0.661, False)
    for x in (-3.773, 3.773):
        for j in range(4):
            u = x + (j - 1.5) * 0.174
            pipe(
                s,
                "sb-cable",
                [(u, -8.373, 1.067), (u, -8.736, 1.853), (u, -8.736, 16.47), (u, -8.151, 17.243)],
                0.063,
                14,
            )
        for h in circle(1.943, 16.22, 12):
            box(s, "sb-rail", (x, -8.747, h), (0.793, 0.171, 0.077), bevel=0.013)
    finish(s, "cs-crosshead", root)
    hinge = node("cs-hinge-01", root, (CS_X, CS_Y, 0))
    cs_hinge(hinge)
    sb_link(hinge, root, "cs-hinge", 2, (-CS_X, CS_Y, 0))
    cs_bogie(root)
