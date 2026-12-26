"""Ship quick-disconnect head and flexible service runs.

Geometry is for film and inspection only. The inner ends have the same
centres as ship43's exterior stubs. The drop hoses are illustrative.
"""


def sqd_socket(parent):
    s = skin()
    # Local -Y faces the vehicle. The dark end is inset inside the metal lip.
    for y1, y2, r, k in (
        (0, 0.029, 0.137, "sb-warm"),
        (0.029, 0.082, 0.149, "sb-rail"),
        (0.08, 0.318, 0.122, "sb-primer"),
        (0.272, 0.377, 0.18, "sb-rail"),
        (0.365, 0.514, 0.146, "sb-flange"),
        (0.495, 0.592, 0.132, "sb-shadow"),
        (0.577, 0.709, 0.159, "sb-zinc"),
    ):
        rod(s, k, (0, y1, 0), (0, y2, 0), r, 48)
    for j in range(7):
        y = 0.103 + 0.024 * j
        rod(s, "sb-shoe", (0, y, 0), (0, y + 0.011, 0), 0.13, 36)
    for k, w, lo, hi in (
        ("sb-shadow", 0.11, -0.002, 0.006),
        ("sb-rail", 0.095, -0.003, 0.004),
        ("sb-black", 0.081, -0.004, 0.002),
    ):
        rod(s, k, (0, lo, 0), (0, hi, 0), w, 36)
    for j in range(12):
        a = j * tau / 12
        x, z = 0.147 * cos(a), 0.147 * sin(a)
        rod(s, "sb-shadow", (x, 0.252, z), (x, 0.389, z), 0.0241, 8)
        rod(s, "sb-cap", (x, 0.241, z), (x, 0.274, z), 0.016, 6)
        x, z = 0.122 * cos(a), 0.122 * sin(a)
        rod(s, "sb-shoe", (x, -0.003, z), (x, 0.013, z), 0.0081, 6)
    return finish(s, "sqd-plug-01", parent)


def sqd_head(boom):
    carriage = node(
        "sqd-disconnect", boom, SQD_PORT, inspectionOffset=[0, 0, -1.536], portZ=1.329, travel=1.536
    )
    s = skin()
    plug = sqd_socket(carriage)
    i = 0
    for d in (-1, 1):
        ang = pi + d * 0.208
        plate(s, "sb-flange", ang, 5.209, 0, 1.319, 1.247, 0.158, 0.067)
        for x in (-0.27, 0.27):
            for z in (-0.338, 0.318):
                i += 1
                # +pi relative to ship fitting. Both mating planes are at 4.797 m.
                p = radial(ang, 4.8009, z, x)
                piece = plug if i == 1 else linked(plug, carriage, f"sqd-plug-{i:02d}")
                piece.location = p
                piece.rotation_euler.z = d * 0.208
                for j in range(11):
                    bolt(
                        s,
                        "sb-rail" if j % 2 else "sb-shoe",
                        ang,
                        5.486 + 0.037 * j,
                        z,
                        0.151 if j % 2 else 0.139,
                        0.036,
                        x,
                        32,
                    )
                bolt(s, "sb-primer", ang, 5.857, z, 0.151, 0.435, x, 32)
                for j in range(6):
                    a = j * tau / 6
                    bolt(s, "sb-cap", ang, 5.092, z + 0.247 * sin(a), 0.024, 0.062, x + 0.247 * cos(a), 6)
        for side in (-1, 1):
            for high in (-1, 1):
                plate(s, "sb-rail", ang, 5.271, high * 0.526, 0.146, 0.142, 0.311, 0.02, side * 0.561)
                bolt(s, "sb-orange", ang, 5.063, high * 0.526, 0.039, 0.086, side * 0.561, 6)
                p = radial(ang, 5.359, high * 0.477, side * 0.533)
                sb_line(s, "sb-flange", p, (p[0] * 0.961, 6.015, high * 0.411), 0.119, 0.143)
        for z in (-0.564, 0.576):
            plate(s, "sb-shoe", ang, 5.354, z, 1.135, 0.123, 0.224, 0.031)
    box(s, "sb-flange", (0, 5.976, 0), (3.756, 0.246, 1.263), bevel=0.081)
    for d in (-1, 1):
        for z in (-0.482, 0.492):
            x = d * 1.686
            rod(s, "sb-zinc", (x, 5.496, z), (x, 7.209, z), 0.083, 32)
            rod(s, "sb-warm", (x, 5.376, z), (x, 5.559, z), 0.132, 32)
            for y in (5.524, 5.735):
                rod(s, "sb-primer", (x, y, z), (x, y + 0.031, z), 0.149, 32)
    for i in range(10):
        h = -0.429 + i * 0.1
        box(s, "sb-warm", (0, 5.339, h), (0.212, 1.263, 0.064), bevel=0.021)
        box(s, "sb-black", (0, 4.724, h), (0.223, 0.072, 0.044), bevel=0.012)
    finish(s, "sqd-platen", carriage)

    # The head can travel toward the stationary sleeves before the shoulder slews.
    g = node("sqd-travel-guides", boom, SQD_PORT)
    s = skin()
    for d in (-1, 1):
        x = d * 1.686
        for h in (-0.482, 0.492):
            rod(s, "sb-primer", (x, 6.967, h), (x, 9.078, h), 0.168, 40)
            for i in range(16):
                y = 7.162 + i * 0.102
                rod(s, "sb-shadow", (x, y, h), (x, y + 0.026, h), 0.182, 32)
            for y in (6.94, 8.86):
                rod(s, "sb-rail", (x, y, h), (x, y + 0.148, h), 0.216, 40)
                for a in circle(0, tau, 10)[:-1]:
                    u = x + 0.184 * sin(a)
                    t = h + 0.184 * cos(a)
                    rod(s, "sb-cap", (u, y - 0.028, t), (u, y + 0.154, t), 0.018, 6)
        for y in (7.095, 8.922):
            sb_line(s, "sb-primer", (x, y, -1.271), (x, y, 0.467), 0.249, 0.216)
            sb_line(s, "sb-shoe", (x, y, 0.344), (x * 0.647, y, -1.197), 0.191, 0.181, True)
            sb_box_joint(s, x, y, -1.148, 0.47, 0.58, 0.203)
    for z in (-0.702, 0.733):
        sb_line(s, "sb-flange", (-1.979, 7.063, z), (1.979, 7.063, z), 0.324, 0.296, True)
    finish(s, "sqd-sleeves", g)


def sqd_bundle(boom):
    s = skin()
    # Parallel lines follow the knee, with the outer pair stepping upwards
    # where the supply harness turns across the smaller ship interface plate.
    for i in range(6):
        x = (i - 2.5) * 0.416
        z = 5.913 if i % 2 == 0 else 5.551
        r = 0.202 if i in (1, 4) else 0.151
        k = "sb-rail" if i % 3 else "sb-cap"
        path = [
            (x * 0.571, -0.592, 7.393),
            (x, -1.815, 6.431),
            (x, -4.466, 6.208),
            (x + 0.047, -8.263, 6.012),
            (x + 0.143, -11.876, 5.923),
            (x + 0.316, -16.435, z),
            (x * 0.827 + 1.494, -20.184 + x * 0.36, z),
            (3.877 + x * 0.391, -23.23 + x * 0.73, z),
            (6.638, -24.372 + x, z),
            (8.557, -24.418 + x, z),
            (8.588 + 0.447 * i, -24.418 + x, 6.495),
            (8.63 + 0.454 * i, -23.885, 7.523),
            (8.63 + 0.454 * i, -24.014, 7.972),
            (8.63 + 0.454 * i, -24.601, 7.972),
        ]
        pipe(s, k, path, r, 28)
        for j in range(1, 9):
            p, q = Vector(path[j]), Vector(path[j + 1])
            axis = (q - p).normalized()
            for a in (0.373, 0.601):
                t = p.lerp(q, a)
                rod(s, "sb-flange", t - 0.074 * axis, t + 0.074 * axis, r + 0.037, 30)
                rod(s, "sb-zinc", t - 0.026 * axis, t + 0.026 * axis, r + 0.044, 28)
        for j in (1, 2, 3, 4, 6, 8):
            p, q = Vector(path[j]), Vector(path[j + 1])
            a = (q - p).normalized()
            b = a.orthogonal().normalized()
            c = a.cross(b)
            pos = p.lerp(q, 0.461)
            for d in (-1, 1):
                rod(s, "sb-shoe", pos + d * 0.011 * a, pos + d * 0.089 * a, r + 0.093, 32)
            for n in range(12):
                t = pos + (r + 0.057) * (b * cos(tau * n / 12) + c * sin(tau * n / 12))
                rod(s, "sb-rail", t - a * 0.131, t + a * 0.131, 0.024, 6)
        for t in range(8):
            h = 17.122 + t * 0.11
            u = 8.63 + 0.454 * i
            rod(s, "sb-shadow", (u, -h - 6.626, 7.972), (u, -h - 6.686, 7.972), r + 0.013, 32)
    for d in (-1, 1):
        for j in range(4):
            x = d * 1.186
            h = 4.253 + j * 0.21
            pipe(
                s,
                "sb-shoe" if j == 0 else "sb-cable",
                [
                    (x * 0.523, -0.52, h - 0.88),
                    (x, -3.66, h - 0.627),
                    (x + 0.269, -16.388, h),
                    (1.51 + x * 0.808, -20.006 + 0.439 * x, h + 0.493),
                    (3.996 + x * 0.346, -23.052 + 0.849 * x, h + 0.831),
                    (7.75, -24.476 + x, h + 0.815),
                    (9.71, -24.477 + x, 5.709),
                ],
                0.067,
                12,
            )
        for j in range(4):
            y = -2.185 - j * 4.371
            x = (0 if j < 2 else 0.154 * (j - 1) ** 2) + d * 1.316
            z = 6.912 - j * 0.249
            box(s, "sb-shoe", (x, y, z), (0.389, 0.819, 0.482), bevel=0.036)
            for a in range(7):
                box(
                    s,
                    "sb-shadow",
                    (x + d * 0.2, y - 0.324 + a * 0.107, z),
                    (0.017, 0.064, 0.327),
                    bevel=0.004,
                )
            sb_line(s, "sb-flange", (x, y, z + 0.204), (x, y, z + 0.615), 0.126, 0.164)
    finish(s, "sqd-insulated-lines", boom)


def sqd_liner(boom):
    s = skin()
    # Light, corrugated skins set behind the top braces. The lower diagonal
    # web is left open all the way down to the shoulder.
    for d in (-1, 1):
        for j in range(72):
            f = (j + 0.5) / 72
            x = (1.306 + 0.289 * f) * d + 0.418 * f * f
            y = -1.48 - 14.892 * f
            h = 7.953 - 0.756 * f
            box(
                s,
                "sb-warm" if j % 3 == 0 else "sb-rail",
                (x, y, h - 0.846),
                (0.036, 0.202, 1.607),
                bevel=0.009,
            )
            box(s, "sb-shoe", (x + d * 0.039, y + 0.095, h - 0.846), (0.058, 0.021, 1.614))
        for j in range(10):
            f = (j + 0.5) / 10
            x = (1.439 + 0.184 * f) * d + 0.392 * f
            y = -1.857 - 14.215 * f
            for h in (-1.572, -0.183):
                rod(
                    s,
                    "sb-cap",
                    (x - 0.06, y, 7.916 - 0.708 * f + h),
                    (x + 0.06, y, 7.916 - 0.708 * f + h),
                    0.033,
                    6,
                )
    for j in range(7):
        p = (0.058 + j * 0.03, -1.912 - 2.298 * j, 8.227 - j * 0.143)
        sb_line(s, "sb-shadow", (p[0] - 1.197, p[1], p[2]), (p[0] + 1.197, p[1], p[2]), 0.043, 0.033)
    finish(s, "sqd-baffles", boom)


def flight16_ship_arm(root):
    frame = node("sqd-shoulder", root, SQD_PIN, vehicleX=5.356, vehicleY=-18.615, baseZ=80.146)
    sqd_shoulder(frame)
    boom = node("sqd-swing", frame, inspectionTurn=[0, SQD_SLEW, 0], articulation="swing")
    sqd_truss(boom)
    sqd_bundle(boom)
    sqd_liner(boom)
    sqd_head(boom)
