"""Starbase Pad 2 short chopsticks. Local frame at each vertical hinge.
Closed position defines the common seat for B23's two grid-fin roots and S43.
"""


def cs_web(arm):
    s = skin()
    # Kinked inner and outer chords. The underside of the tip carries a slim
    # return brace outside the main truss plane, visible against the sky.
    for d in (-1, 1):
        a = (d * 0.494, -0.42, 0.963)
        b = (d * 0.823, -2.95, 15.431)
        c = (d * 1.383, -7.173, 11.588)
        e = (d * 1.61, -10.643, 10.417)
        f = (d * 1.628, -17.621, 10.417)
        g = (d * 1.599, -24.362, 10.413)
        i = (d * 0.71, -1.062, 16.742)
        j = (d * 1.722, -5.201, 17.419)
        k = (d * 1.802, -10.643, 17.419)
        m = (d * 1.865, -17.621, 17.419)
        n = (d * 1.934, -24.762, 17.419)
        t = (d * 1.897, -26.368, 17.356)
        for p, q, w in (
            (a, b, 0.729),
            (a, c, 0.642),
            (b, c, 0.659),
            (b, j, 0.644),
            (i, b, 0.554),
            (i, j, 0.651),
            (c, j, 0.643),
            (c, e, 0.539),
            (e, k, 0.507),
            (e, j, 0.477),
            (e, f, 0.436),
            (f, g, 0.393),
            (f, k, 0.441),
            (f, m, 0.452),
            (g, m, 0.43),
            (g, n, 0.395),
            (g, t, 0.289),
            (j, k, 0.623),
            (k, m, 0.616),
            (m, n, 0.584),
            (n, t, 0.481),
        ):
            sb_line(s, "sb-primer", p, q, w, w * 1.123)
        sb_line(s, "sb-flange", (d * 0.462, -1.043, 4.292), b, 0.409, 0.529)
        sb_line(s, "sb-primer", (d * 0.45, -1.06, 13.525), b, 0.458, 0.521)
        for p, w in (
            (a, 0.78),
            (c, 0.68),
            (e, 0.679),
            (f, 0.627),
            (g, 0.61),
            (k, 0.542),
            (m, 0.538),
            (n, 0.53),
        ):
            x, y, z = p
            box(s, "sb-flange", (x, y, z), (w + 0.031, w * 1.341, w * 1.178), bevel=0.042)
            for v in (-1, 1):
                for u in (-1, 0, 1):
                    rod(
                        s,
                        "sb-shoe",
                        (x + d * w * 0.46, y + u * w * 0.44, z + v * w * 0.388),
                        (x + d * (w * 0.5 + 0.057), y + u * w * 0.44, z + v * w * 0.388),
                        0.047,
                        6,
                    )
        for h in (0.94, 4.292, 13.525, 17.043):
            box(s, "sb-primer", (0, -0.904, h), (1.419, 1.178, 0.367), bevel=0.041)
    # Lower chord narrows to the offset point and returns to the arm root.
    points = [
        (-0.985, 0.94, 0.641),
        (-7.173, 11.588, 1.38),
        (-10.643, 10.417, 1.61),
        (-17.621, 10.417, 1.628),
        (-24.362, 10.413, 1.599),
    ]
    for j, (y, z, w) in enumerate(points):
        sb_line(s, "sb-shoe", (-w, y, z), (w, y, z), 0.396, 0.433)
        if j > 0:
            py, pz, pw = points[j - 1]
            t = -1 if j % 2 else 1
            sb_line(s, "sb-primer", (-w * t, y, z), (pw * t, py, pz), 0.327, 0.366)
        if j > 1:
            for d in (-1, 1):
                sb_line(s, "sb-flange", (d * w, y, z), (-d * 1.773, y, 17.409), 0.203, 0.212)
    tip = (0.49, -25.112, 7.925)
    for p in (
        (-1.612, -24.362, 10.413),
        (1.612, -24.362, 10.413),
        (-1.612, -10.643, 10.417),
        (1.612, -10.643, 10.417),
    ):
        sb_line(s, "sb-primer", p, tip, 0.159, 0.174)
    box(s, "sb-shoe", tip, (0.491, 0.438, 0.432), bevel=0.046)
    # Four metre wide upper chord and transverse bearers.
    for x in (-2.296, -0.704, 1.914):
        sb_line(s, "sb-primer", (x, -4.648, 17.507), (x, -26.797, 17.507), 0.271, 0.543, True)
    for j in range(11):
        y = -4.819 - 2.002 * j
        sb_line(s, "sb-shadow", (-2.434, y, 17.617), (-0.754, y - 1.976, 17.617), 0.142, 0.181, True)
        sb_line(s, "sb-shoe", (2.51, y, 17.694), (1.917, y - 1.976, 17.694), 0.126, 0.174, True)
    for j in range(22):
        y = -4.899 - 1.031 * j
        sb_line(s, "sb-flange", (-2.614, y, 17.318), (2.466, y, 17.318), 0.281, 0.492, True)
        for d in (-1, 1):
            sb_line(s, "sb-shoe", (d * 1.813, y, 16.985), (d * 2.562, y, 17.617), 0.151, 0.216)
    for d in (-1, 1):
        sb_line(s, "sb-primer", (d * 0.715, -0.663, 17.194), (d * 2.316, -4.696, 17.548), 0.786, 1.013)
        sb_line(s, "sb-flange", (d * 2.366, -4.628, 17.642), (d * 2.366, -26.687, 17.642), 0.291, 0.431)
    for y in (-1.628, -3.19, -4.653):
        w = 0.41 + y * -0.418
        sb_line(s, "sb-primer", (-w, y, 17.268), (w, y, 17.268), 0.541, 0.726)
    finish(s, "cs-short-truss", arm)


def cs_pad(parent):
    # Replaceable shoes arrayed under the straight section of the rail.
    s = skin()
    box(s, "sb-flange", (0.116, 0, -1.003), (1.36, 0.846, 0.216), bevel=0.035)
    for d in (-1, 1):
        for z, r, h, key in (
            (-1.133, 0.193, 0.361, "sb-shadow"),
            (-0.761, 0.186, 0.306, "sb-shoe"),
            (-0.586, 0.212, 0.081, "sb-rail"),
            (-0.481, 0.145, 0.177, "sb-cap"),
        ):
            drum(s, key, r, z - h * 0.5, z + h * 0.5, 48, (0.054 + d * 0.372, 0, 0), 0.016)
        for i in range(3):
            ring(s, "sb-black", 0.192, -0.863 + i * 0.076, 0.023, 36, 8, (0.054 + d * 0.372, 0, 0))
        for u in (-1, 1):
            sb_bolts(
                s, (0.116 + d * 0.606, u * 0.314, -0.897), (d * 0.232, u * 0.314, -0.897), 4, 0.041, 0.061
            )
        pipe(
            s,
            "sb-cable",
            [
                (0.054 + d * 0.409, 0.115, -0.764),
                (0.137 + d * 0.631, 0.217, -0.751),
                (0.137 + d * 0.614, 0.44, -0.845),
                (0.137 + d * 0.369, 0.676, -1.004),
                (0.137 + d * 0.219, 0.575, -1.004),
                (0.137 + d * 0.219, 0.458, -1.004),
            ],
            0.036,
            12,
        )
        box(s, "sb-flange", (0.054 + d * 0.367, 0, -0.394), (0.538, 0.483, 0.124), bevel=0.032)
        a = 0.137 + d * 0.219
        for y, yy, r, n, key in (
            (0.385, 0.47, 0.081, 6, "sb-rail"),
            (0.468, 0.492, 0.062, 12, "sb-shadow"),
            (0.487, 0.552, 0.057, 20, "sb-shoe"),
        ):
            rod(s, key, (a, y, -1.004), (a, yy, -1.004), r, n)
        a = 0.054 + d * 0.372
        drum(s, "sb-flange", 0.239, -1.36, -1.256, 36, (a, 0, 0), 0.014)
    return finish(s, "cs-damper-00", parent)


def cs_seat(arm):
    # The amber strip is outboard of the dark contact rail in the tower view.
    # Put the rail origin at the actual contact station. There is more
    # travelling room on the tower side than at the forward end of the rail.
    contact = (-2.686, -CS_AXIS - CS_Y, CS_Z)
    rail = node("cs-landing-rail", arm, contact, seatWidth=0.756, freeTravel=0.144)
    bias = 7.05
    s = skin()
    box(s, "sb-primer", (0, bias, -0.311), (0.947, 20.283, 0.484), bevel=0.071)
    box(s, "sb-shoe", (0, bias, -0.093), (0.826, 20.376, 0.152), bevel=0.036)
    for j in range(23):
        y = bias + (j - 11) * 0.883
        box(s, "sb-shadow" if j % 5 == 2 else "sb-flange", (0, y, -0.037), (0.756, 0.881, 0.074), bevel=0.013)
        for d in (-1, 1):
            for v in (-1, 1):
                rod(
                    s,
                    "sb-rail",
                    (d * 0.416, y + v * 0.239, -0.186),
                    (d * 0.51, y + v * 0.239, -0.186),
                    0.037,
                    6,
                )
    for d in (-1, 1):
        box(s, "sb-shoe", (0, bias + d * 10.164, -0.259), (0.854, 0.147, 0.422), bevel=0.042)
        sb_bolts(s, (-0.304, bias + d * 10.161, -0.048), (0.304, bias + d * 10.161, -0.048), 5, 0.036, 0.035)
    finish(s, "cs-strike-surface", rail)
    bed = skin()
    for dx in (-0.279, 0.521):
        sb_line(bed, "sb-flange", (dx, bias + 10.084, -1.512), (dx, bias - 10.084, -1.512), 0.49, 0.341, True)
    for i in range(17):
        y = (i - 2) * 1.174
        sb_line(bed, "sb-primer", (-0.533, y, -1.667), (1.389, y, -1.667), 0.365, 0.252, True)
        sb_line(bed, "sb-shadow", (0.95, y, -1.66), (1.226, y, -1.009), 0.241, 0.227)
    finish(bed, "cs-fixed-bed", arm, contact)
    shoe = cs_pad(rail)
    for j in range(17):
        if j == 2:
            continue
        sb_link(shoe, rail, "cs-damper", j + 1, (0, (j - 2) * 1.174, 0))


def cs_mast(arm):
    s = skin()
    sb_box_joint(s, 0, 0, 0.065, 0.432, 0.372, 0.13)
    drum(s, "sb-rail", 0.078, 0.08, 2.361, 24)
    for z in (0.303, 1.252, 1.956):
        drum(s, "sb-primer", 0.103, z - 0.036, z + 0.036, 24)
    rod(s, "sb-rail", (0, -0.327, 2.264), (0, 0.327, 2.264), 0.052, 10)
    for h in (2.03, 2.376):
        for v in (-1, 1):
            y = 0.223 * v
            box(s, "sb-warm", (0, y, h), (0.244, 0.311, 0.234), bevel=0.037)
            box(s, "sb-shadow", (-0.132, y, h), (0.032, 0.275, 0.205), bevel=0.01)
            box(s, "sb-ivory", (-0.151, y, h), (0.014, 0.244, 0.174), bevel=0.006)
            rod(s, "sb-rail", (0, y, 2.27), (0, y, h), 0.024)
    return finish(s, "cs-light-01", arm, (2.35, -24.933, 17.953))


def cs_access(arm):
    s = skin()
    # Leave the service well between two walkways open. Anti-slip strip
    # runs across the outboard path, and turns inward at the free end.
    sb_walk(s, -1.419, -15.494, 17.991, 1.361, 22.478)
    sb_walk(s, 2.187, -15.75, 17.956, 0.73, 22.03)
    sb_walk(s, 0.433, -26.298, 17.969, 2.744, 0.851)
    sb_walk(s, 0.46, -5.2, 17.95, 2.66, 0.845)
    for h in (0.184, 0.379, 0.617):
        sb_line(s, "sb-shoe", (2.604, -4.86, 17.95 + h), (2.604, -26.4, 17.95 + h), 0.031, 0.042)
    for i in range(53):
        y = -4.947 - 0.411 * i
        box(s, "sb-flange", (2.566, y, 18.27), (0.036, 0.045, 0.671))
        sb_line(s, "sb-shadow", (2.529, y, 18.007), (2.824, y, 18.452), 0.031, 0.041)
        sb_line(s, "sb-shoe", (2.566, y, 18.577), (2.824, y, 18.452), 0.033, 0.043)
    for x in circle(-0.913, 2.385, 14):
        sb_line(s, "sb-rail", (x, -26.739, 17.996), (x, -26.933, 18.381), 0.028, 0.038)
    sb_line(s, "sb-rail", (-0.937, -26.933, 18.381), (2.52, -26.933, 18.381), 0.036, 0.056)
    for i in range(162):
        y = -4.507 - i * 0.131
        box(s, "sb-yellow" if i % 4 else "sb-warm", (-0.935, y, 18.017), (0.353, 0.106, 0.049))
    for x in circle(-1.013, 2.463, 26):
        box(s, "sb-yellow", (x, -25.906, 18.016), (0.104, 0.39, 0.041))
    for j in range(8):
        y = -5.401 - 2.647 * j
        sb_line(s, "sb-flange", (-0.702, y, 17.834), (1.874, y, 17.834), 0.238, 0.287, True)
        sb_line(s, "sb-shoe", (-0.656, y, 17.829), (1.861, y - 2.622, 17.829), 0.165, 0.218)
    for x in (0.389, 0.844):
        rod(s, "sb-shadow", (x, -26.089, 17.741), (x, -4.617, 17.741), 0.094, 18)
        for y in circle(-25.543, -5, 26):
            rod(s, "sb-flange", (x, y - 0.046, 17.741), (x, y + 0.046, 17.741), 0.117, 18)
    for d in (-1, 1):
        sb_guard(s, (d * 1.67, -3.506, 17.877), (d * 0.669, -1.329, 17.491), 0.97, 0.924)
    sb_walk(s, 0, -3.43, 17.902, 3.037, 1.67)
    sb_walk(s, 0.153, -1.964, 17.625, 1.266, 1.307)
    for j in range(5):
        x = -1.267 + 0.479 * j
        pipe(
            s,
            "sb-cable",
            [(x * 0.37, -1.328, 17.126), (x, -2.789, 16.447), (x, -4.123, 16.385), (x, -6.187, 17.308)],
            0.088,
            14,
        )
        for k in range(7):
            y = -2.877 - 0.163 * k
            rod(s, "sb-shoe", (x, y, 16.416), (x, y + 0.058, 16.416), 0.114, 18)
    finish(s, "cs-deck", arm)
    light = cs_mast(arm)
    for j, y in enumerate((-5.919, -15.361), 2):
        sb_link(light, arm, "cs-light", j, (2.35, y, 17.953))


def flight16_arms(root):
    slide = node(
        "cs-carriage",
        root,
        (0, CS_SHIFT, 0),
        seatZ=CS_Z,
        vehicleAxisY=CS_SHIFT - CS_AXIS,
        guideX=5.5521,
        hoistZ=CS_Z + 1.282,
    )
    cs_shelf(slide)
    east = node("cs-starboard", slide, (CS_X, CS_Y, 0), inspectionTurn=[0, CS_ANGLE, 0], armSide=1)
    boom = node("cs-boom", east)
    cs_web(boom)
    cs_seat(boom)
    cs_access(boom)
    west = node("cs-port", slide, (-CS_X, CS_Y, 0), inspectionTurn=[0, -CS_ANGLE, 0], armSide=-1)
    mirror = linked(boom, west, "cs-port-boom")
    mirror.scale.x = -1
