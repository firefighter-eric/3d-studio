"""The original tower during its refit, visible behind the active pad.

The registration datum is at grade on the shaft centreline. The axis here
is the same as the pad scene, not the local axes of the diagonal plinth.
"""

T1_TURN = 0.735
T1_ARM = 20.568
T1_SCALE = 0.824
T1_SILL = 8.696
T1_TOP = T1_SILL + 18 * T2_PITCH

finishes.update(
    {
        "t1-paint": ("666b72", 0.449, 0.484),
        "t1-recess": ("32373c", 0.424, 0.561),
        "t1-cement": ("a8a49e", 0.013, 0.76),
        "t1-dust": ("928d83", 0.09, 0.824),
        "t1-cuts": ("a59479", 0.616, 0.483),
        "t1-letter": ("d0cbbf", 0.211, 0.514),
    }
)


def t1_pedestal(root):
    # The exposed lower gallery on the old tower is lower and wider
    # than the enclosed pedestal at the second pad.
    s = skin()
    turn(s, "t1-dust", [(0, 0), (13.887, 0), (13.887, 0.836), (13.62, 1.06), (0, 1.06)], 8, smooth=False)
    box(s, "t1-cement", (0, 0, 2.215), (18.348, 18.348, 2.463), bevel=0.077)
    box(s, "sb-clay", (0, 0, 3.718), (18.936, 18.936, 0.565), bevel=0.078)
    box(s, "t1-dust", (0, 0, 4.031), (19.062, 19.062, 0.11))
    for h in (1.266, 2.704, 3.417):
        for k in range(4):
            plate(s, "sb-base", k * pi / 2, 9.176, h, 18.301, 0.026, 0.039)
    for k in range(4):
        a = k * pi / 2
        for u in (-8.73, -5.914, -2.933, 0, 2.933, 5.914, 8.73):
            plate(s, "sb-primer", a, 8.743, 5.774, 0.475, 3.45, 0.528, 0.024, u)
            plate(s, "sb-shoe", a, 8.761, 4.114, 0.643, 0.192, 0.664, 0.012, u)
            if k in (0, 1) and abs(u) < 8:
                plate(s, "t1-recess", a, 8.676, 5.794, 2.61, 3.418, 0.081, 0, u + 1.341)
                for j in range(12):
                    plate(s, "t1-paint", a, 8.771, 4.272 + j * 0.276, 2.512, 0.162, 0.124, 0.017, u + 1.399)
        for u in (-6.821, -3.331, 0, 3.331, 6.821):
            plate(s, "sb-shoe", a, 9.251, 2.272, 0.114, 2.316, 0.132, 0, u)
            plate(s, "sb-warm", a, 9.166, 1.762, 0.436, 0.591, 0.156, 0.034, u)
        plate(s, "t1-paint", a, 8.72, 7.486, 18.396, 0.421, 0.642, 0.035)
        sb_guard(s, radial(a, 9.377, 4.083, -9.361), radial(a, 9.377, 4.083, 9.361))
    for x in (-T2_LEG, T2_LEG):
        for y in (-T2_LEG, T2_LEG):
            box(s, "t1-cement", (x, y, 6.156), (1.996, 1.996, 4.197), bevel=0.039)
            sb_box_joint(s, x, y, 8.398, 2.713, 2.715, 0.59)
    box(s, "t1-recess", (0, 0, 5.819), (5.767, 8.119, 3.46), bevel=0.04)
    sb_steps(s, (-7.44, 7.926, 4.075), (-0.073, 7.926, 8.72), 1.259, 23)
    sb_walk(s, -10.022, 0.987, 4.096, 1.411, 1.498, "lb")
    sb_steps(s, (-10.143, -4.65, 1.074), (-10.143, 0.258, 4.099), 1.176, 18)
    finish(s, "t1-foundation", root)
    # Sloped upper lip with seams following the roof fall.
    s = skin()
    for k in range(4):
        a = k * pi / 2
        for j in range(7):
            u = -1 + 2 * j / 7
            v = -1 + 2 * (j + 0.994) / 7
            verts = [
                radial(a, r, z, f * r)
                for r, z, f in ((9.381, 7.615, u), (9.381, 7.615, v), (7.117, 8.696, v), (7.117, 8.696, u))
            ]
            loft(
                s,
                "t1-paint" if j % 3 else "sb-warm",
                [[tuple(Vector(pt) - Vector((0, 0, 0.159))) for pt in verts], verts],
                smooth=False,
                caps=True,
            )
        plate(s, "sb-zinc", a, 9.384, 7.593, 18.858, 0.093, 0.059)
        plate(s, "sb-primer", a, 6.578, T1_SILL - 0.251, 14.197, 0.494, 0.919)
    finish(s, "t1-rim", root, hideOnInspection=True)


def t1_shaft(root):
    # Shared structural profiles. Keep a separate hierarchy so cues for
    # Tower 2's hoist, pipe rack and external wall don't affect this tower.
    shaft = node("t1-open-frame", root, (0, 0, T1_SILL), levels=18, levelHeight=T2_PITCH)
    bay = node("t1-floor-01", shaft)
    skins = node("t1-bracing", bay)
    t2_column(bay)
    t2_lattice(skins)
    t2_stairs(bay)
    # Tag only the two foreground panels for inspection. The remaining
    # chevrons and the rails stay visible behind the stairs.
    for ob in bay.children_recursive:
        if ob["part"].startswith("t2-"):
            ob["part"] = "t1-" + ob["part"][3:]
        if ob.parent == skins and (cos(ob.rotation_euler.z) > 0.5 or sin(ob.rotation_euler.z) < -0.5):
            ob["hideOnInspection"] = True
    s = skin()
    for d in (-1, 1):
        x = d * 5.971
        for side in (-1, 1):
            tx = x + side * 0.394
            box(s, "t1-recess", (tx, 6.868, T2_PITCH * 0.5), (0.284, 0.332, T2_PITCH))
            box(s, "sb-zinc", (tx, 7.058, T2_PITCH * 0.5), (0.168, 0.067, T2_PITCH))
        for j in range(6):
            z = 0.528 + j * 1.14
            box(s, "sb-primer", (x, 6.765, z), (1.589, 0.3, 0.169), bevel=0.017)
            for side in (-1, 1):
                bolt(s, "sb-cap", pi, 6.9, z, 0.036, 0.076, x + side * 0.641)
    for j in range(3):
        x = -4.313 + j * 0.343
        drum(s, "sb-cable", 0.093, 0, T2_PITCH, 10, (x, 5.251, 0))
        drum(s, "sb-shoe", 0.128, 3.191, 3.569, 14, (x, 5.251, 0))
    finish(s, "t1-slide-rails", bay)
    for i in range(1, 18):
        sb_link(bay, shaft, "t1-floor", i + 1, (0, 0, i * T2_PITCH))


def t1_head(root):
    # An open crown, with end girders in view. No hoist enclosure or
    # lightning mast as in the earlier pictures of this pad.
    top = node("t1-roof", root, (0, 0, T1_TOP))
    s = skin()
    for k in range(4):
        a = k * pi / 2
        for z in (0.187, 1.739):
            sb_line(s, "sb-primer", radial(a, 5.98, z, -6.212), radial(a, 5.98, z, 6.212), 0.832, 0.532, True)
        for dx in (-5.972, -3.102, 0, 3.102):
            plate(s, "t1-paint", a, 5.98, 1.089, 0.512, 2.011, 0.661, 0.032, dx)
            plate(s, "sb-zinc", a, 6.343, 1.038, 0.61, 0.786, 0.121, 0.019, dx)
            for j in (-1, 1):
                for d in (-1, 1):
                    bolt(s, "sb-flange", a, 6.39, 1.032 + d * 0.21, 0.057, 0.062, dx + j * 0.189)
        for j in range(4):
            sb_line(
                s,
                "sb-rail",
                radial(a, 6.01, 0.451 if j % 2 else 1.576, -5.977 + j * 2.984),
                radial(a, 6.01, 1.576 if j % 2 else 0.451, -2.993 + j * 2.984),
                0.154,
                0.181,
            )
        for j in range(7):
            x = (j - 3) * 1.65
            box(s, "t1-paint", radial(a, 6.098, 2.194, x), (1.631, 1.163, 0.111), a)
        sb_guard(s, radial(a, 6.552, 2.241, -6.547), radial(a, 6.552, 2.241, 6.547), 1.51, 1.061)
        sb_line(s, "sb-rail", radial(a, 6.156, 1.78, 6.156), radial(a, 6.156, 3.988, 6.156), 0.072, 0.078)
        drum(s, "sb-red", 0.083, 3.852, 4.081, 12, radial(a, 6.156, 0, 6.156))
        plate(s, "sb-shoe", a, 6.17, 2.101, 13.104, 0.146, 1.261)
    for x in (-4.793, -1.609, 1.621, 4.806):
        sb_line(s, "sb-flange", (x, -5.879, 0.633), (x, 5.879, 0.633), 0.406, 0.579, True)
    for i in range(2):
        y = (1 - 2 * i) * 4.636
        sb_walk(s, 0, y, 1.043, 10.764, 1.951, "f" if not i else "b")
    sb_walk(s, -3.737, 0, 1.043, 2.318, 7.336, "r")
    sb_ladder(s, -6.669, -4.317, -1.551, 3.843, 0.61, False)
    for x in (-4.837, 4.837):
        for y in (-4.321, 4.321):
            box(s, "sb-primer", (x, y, 1.388), (1.047, 1.138, 0.711), bevel=0.06)
            for i in (-1, 1):
                box(s, "sb-rail", (x + 0.376 * i, y, 1.962), (0.194, 0.771, 0.552), bevel=0.043)
            rod(s, "t1-cuts", (x - 0.528, y, 2.083), (x + 0.527, y, 2.083), 0.125, 22)
    finish(s, "t1-open-crown", top)


def t1_stations(root):
    # Thin side platforms interrupt the shaft at the old QD level.
    # Above them the diagonal bracing remains exposed.
    gang = node("t1-balconies", root)
    for idx, z in enumerate((12.271, 31.555, 72.574, 85.228)):
        s = skin()
        sides = ((0, 1, 2, 3), (0, 1, 2, 3), (0, 1, 2, 3), (0, 3))[idx]
        for j in sides:
            a = pi * j / 2
            radius = 7.603 if idx == 2 else 7.349
            for x in (-6.159, -3.336, 0, 3.336, 6.159):
                sb_line(
                    s,
                    "sb-primer",
                    radial(a, 6.35, -1.903, x),
                    radial(a, radius + 0.692, -0.276, x),
                    0.148,
                    0.186,
                    True,
                )
                sb_line(
                    s,
                    "sb-flange",
                    radial(a, 6.282, -0.232, x),
                    radial(a, radius + 0.723, -0.232, x),
                    0.183,
                    0.236,
                    True,
                )
            plate(s, "sb-flange", a, radius + 0.639, -0.233, 15.04, 0.294, 0.195, 0.0)
            sb_guard(s, radial(a, radius + 0.669, 0, -7.53), radial(a, radius + 0.669, 0, 7.53))
            for t in range(24):
                plate(
                    s,
                    "sb-shoe" if t % 3 else "t1-paint",
                    a,
                    radius,
                    -0.087,
                    0.603,
                    0.167,
                    1.398,
                    0.012,
                    -7.161 + 0.624 * t,
                )
        if idx == 2:
            for j in range(4):
                a = j * pi * 0.5
                plate(s, "sb-primer", a, 7.517, -0.168, 3.467, 0.349, 2.136, 0.036)
                plate(s, "sb-cap", a, 8.61, 0.127, 1.34, 0.32, 0.256, 0.022)
                for k in (-1, 1):
                    plate(s, "t1-recess", a, 8.734, 0.247, 0.431, 0.387, 0.215, 0.015, 0.578 * k)
                    plate(s, "sb-ivory", a, 8.846, 0.232, 0.373, 0.263, 0.068, 0.015, 0.578 * k)
                for k in (-2.794, 2.794):
                    plate(s, "t1-recess", a, 7.369, 1.021, 1.373, 2.059, 1.279, 0.051, k)
                    for v in range(6):
                        plate(s, "sb-shoe", a, 8.012, 1.093 + v * 0.127, 1.063, 0.051, 0.103, 0.0, k)
        finish(s, "t1-gallery-" + str(idx + 1), gang, (0, 0, z))
    s = skin()
    sb_ladder(s, -5.741, -7.154, 72.586, 12.647)
    for h in (74.113, 78.32, 82.717, 85.011):
        box(s, "sb-primer", (-5.739, -6.781, h), (0.836, 0.887, 0.137))
    finish(s, "t1-side-access", gang)


def t1_carriage(root):
    # Both columns on the launch side still carry the heavy box around
    # the former lift. Leave the square through-openings under the deck.
    base = node("t1-low-carriage", root, (0, 0, T1_ARM))
    s = skin()
    for d in (-1, 1):
        x = 5.964 * d
        for z in (-0.228, 3.571, 7.164):
            sb_line(s, "sb-flange", (x, 6.891, z), (x, 9.979, z), 1.164, 0.573, True)
        for dx in (-1.322, 1.322):
            u = x + dx
            sb_line(s, "t1-recess", (u, 7.644, -1.108), (u, 7.644, 8.586), 0.645, 0.776, True)
            sb_line(s, "sb-flange", (u, 8.983, -0.718), (u, 8.983, 7.722), 0.582, 0.614, True)
            sb_line(s, "t1-paint", (u, 6.881, -6.298), (u, 12.774, 0.159), 0.394, 0.449, True)
            for j in range(3):
                z = -0.316 + j * 3.819
                sb_line(s, "sb-primer", (u, 6.527, z), (u, 9.626, z), 0.346, 0.636)
                for k in (-1, 1):
                    box(s, "sb-shoe", (u + k * 0.199, 7.383, z), (0.084, 1.368, 1.51), bevel=0.027)
                rod(s, "sb-rail", (u - 0.283, 6.962, z), (u + 0.283, 6.962, z), 0.516, 36)
                rod(s, "t1-recess", (u - 0.36, 6.962, z), (u + 0.36, 6.962, z), 0.337, 28)
                rod(s, "sb-zinc", (u - 0.429, 6.962, z), (u + 0.429, 6.962, z), 0.142, 20)
        for z in (-0.629, 6.187):
            box(s, "sb-flange", (x, 9.293, z + 0.387), (3.806, 3.751, 0.752), bevel=0.073)
            for k in (-1, 1):
                box(s, "t1-paint", (x, 9.818, z + 0.512 + k * 0.561), (3.138, 2.636, 0.164), bevel=0.081)
            drum(s, "sb-shoe", 1.317, z - 0.158, z + 1.272, 44, (x, 9.733, 0), bevel=0.035)
            for h in (z - 0.188, z + 1.252):
                drum(s, "sb-rail", 1.392, h - 0.091, h + 0.102, 42, (x, 9.733, 0))
                drum(s, "t1-recess", 0.807, h - 0.151, h + 0.171, 30, (x, 9.733, 0))
                for j in range(20):
                    a = tau * j / 20
                    drum(
                        s,
                        "sb-shadow",
                        0.066,
                        h - 0.171,
                        h + 0.142,
                        6,
                        (x + 1.189 * cos(a), 9.733 + 1.189 * sin(a), 0),
                    )
    for z in (-0.194, 7.214):
        for y in (7.477, 8.954):
            sb_line(s, "sb-primer", (-6.522, y, z), (6.522, y, z), 0.579, 0.748, True)
    for i in range(4):
        x = (i - 2) * 2.858
        sb_line(
            s,
            "t1-paint",
            (x, 7.961, 0.017 if i % 2 else 7.023),
            (x + 2.858, 7.961, 7.023 if i % 2 else 0.017),
            0.383,
            0.421,
        )
    sb_walk(s, 0, 8.209, 7.665, 8.517, 2.543, "b")
    finish(s, "t1-rollers", base)


def t1_stubs(root):
    stubs = node("t1-cut-arms", root, (0, 0, T1_ARM))
    for d in (-1, 1):
        s = skin()
        c = 5.97 * d

        # Tapered trusses terminate abruptly. The thin exposed edges of
        # the channel sections are visible in a low three-quarter view.
        def corner(j, u, k):
            f = j / 5
            return (
                c + d * 1.617 * f + u * (1.846 - f * 0.526),
                10.126 + 3.643 * j,
                6.915 if k == 1 else 0.051 + f * 1.059,
            )

        for j in range(6):
            for u in (-1, 1):
                p, q = corner(j, u, -1), corner(j, u, 1)
                sb_line(s, "sb-flange", p, q, 0.322, 0.393, True)
                for a in (p, q):
                    box(s, "sb-primer", a, (0.443, 0.896, 0.757), bevel=0.043)
                    for t in (-1, 1):
                        for v in (-1, 1):
                            x = a[0] + u * 0.216
                            rod(
                                s,
                                "sb-cap",
                                (x, a[1] + t * 0.27, a[2] + v * 0.221),
                                (x + u * 0.05, a[1] + t * 0.27, a[2] + v * 0.221),
                                0.041,
                                6,
                            )
                if j == 5:
                    continue
                p = corner(j, u, (-1) ** j)
                q = corner(j + 1, u, (-1) ** (j + 1))
                sb_line(s, "sb-primer", p, q, 0.318, 0.439, True)
                for h in (-1, 1):
                    sb_line(s, "t1-recess", corner(j, u, h), corner(j + 1, u, h), 0.521, 0.676, True)
            for h in (-1, 1):
                sb_line(s, "sb-flange", corner(j, -1, h), corner(j, 1, h), 0.296, 0.383, True)
                if j < 5:
                    sb_line(
                        s,
                        "t1-paint",
                        corner(j, (-1) ** j, h),
                        corner(j + 1, (-1) ** (j + 1), h),
                        0.194,
                        0.211,
                    )
            if j < 5:
                a = corner(j, 1, 1)
                b = corner(j, -1, 1)
                x = (a[0] + b[0]) / 2 + d * 0.135
                for k in (-1, 1):
                    box(
                        s,
                        "sb-rail",
                        (x + k * 0.683, a[1] + 1.817, 7.412),
                        (0.734, 3.642, 0.145),
                        d * (-0.089),
                    )
                    for m in range(3):
                        box(
                            s,
                            "sb-primer",
                            (x + k * 1.274, a[1] + 0.438 + 1.153 * m, 7.667),
                            (0.291, 0.369, 0.387),
                            bevel=0.023,
                        )
        for u in (-1, 1):
            for h in (-1, 1):
                x, y, z = corner(5, u, h)
                for k in (-1, 1):
                    box(s, "t1-cuts", (x, y + 0.459, z + k * 0.298), (0.554, 0.047, 0.097), bevel=0.009)
                box(s, "t1-cuts", (x, y + 0.459, z), (0.091, 0.051, 0.584))
            pipe(
                s,
                "sb-rail",
                [
                    (c + 1.554 * u, 9.46, 0.276),
                    (c + 1.711 * u, 10.207, 1.089),
                    (c + 1.498 * u + 0.539 * d, 15.96, 1.534),
                    (c + 1.372 * u + 1.441 * d, 27.98, 1.952),
                ],
                0.081,
                10,
            )
        for z in (1.623, 6.144):
            sb_line(s, "sb-primer", (c, 9.733, z), (c + 1.45 * d, 28.172, z), 0.136, 0.169, True)
        finish(s, "t1-arm-remnant-" + ("left" if d < 0 else "right"), stubs)


def t1_scaffold(root):
    # The work platforms and their short returns are separate from the
    # cut trusses. They can be removed for a view of the exposed ends.
    access = node("t1-scaffolding", root, (0, 0, T1_ARM), hideOnInspection=True)
    s = skin()
    for x in (-0.547, 0.547):
        for y in (-1.441, 1.441):
            rod(s, "sb-rail", (x, y, -0.187), (x, y, 7.889), 0.037, 9)
            for j in range(5):
                z = j * 1.788
                drum(s, "sb-warm", 0.092, z - 0.039, z + 0.034, 14, (x, y, 0))
                drum(s, "sb-shoe", 0.053, z - 0.126, z + 0.065, 11, (x, y, 0))
            box(s, "sb-flange", (x, y, -0.172), (0.258, 0.294, 0.068))
        for z in (0, 1.788, 3.576, 5.364, 7.152, 7.83):
            rod(s, "sb-rail", (x, -1.471, z), (x, 1.471, z), 0.034, 8)
        for j in range(2):
            k = 1 if j else -1
            rod(s, "sb-zinc", (x, 1.44 * k, 3.576 * j), (x, -1.44 * k, 3.576 * (j + 1)), 0.029, 9)
    for y in (-1.442, 1.442):
        for z in (0, 1.788, 3.576, 5.364, 7.152):
            rod(s, "sb-rail", (-0.581, y, z), (0.581, y, z), 0.033, 8)
    for z in (0, 3.576, 7.152):
        for j in (-1, 0, 1):
            box(
                s,
                "sb-shoe" if j == 0 else "t1-paint",
                (j * 0.321, 0, z + 0.083),
                (0.303, 2.917, 0.093),
                bevel=0.012,
            )
        box(s, "sb-primer", (0.499, 0, z + 0.187), (0.04, 2.866, 0.146))
    template = finish(s, "t1-scaffold-01", access)
    n = 0
    for d in (-1, 1):
        for u in (-1, 1):
            for i in range(6):
                y = 11.389 + 3.074 * i
                f = (y - 10.126) / 18.153
                x = d * (5.97 + 1.617 * f) + u * (2.826 - 0.526 * f)
                ang = -0.089 * d + 0.029 * u
                n += 1
                if n == 1:
                    template.location = (x, y, 0.618)
                    template.rotation_euler.z = ang
                else:
                    sb_link(template, access, "t1-scaffold", n, (x, y, 0.618), ang)
    s = skin()
    for d in (-1, 1):
        for i in range(6):
            y = 11.389 + 3.074 * i
            x = d * (5.97 + 1.617 * (y - 10.126) / 18.153)
            for z in (1.49, 4.229, 7.586):
                sb_line(s, "sb-primer", (x - 3.38, y, z), (x + 3.38, y, z), 0.091, 0.118, True)
    finish(s, "t1-rakers", access)


def t1_wheels(root):
    # Exposed blocks with empty grooves. Only the visible pulleys and
    # axle journals are represented, with no inferred running rope.
    group = node("t1-upper-blocks", root, (0, 0, T1_TOP))
    s = skin()
    turn(
        s,
        "sb-shoe",
        [
            (0.248, -0.132),
            (0.309, -0.137),
            (0.821, -0.067),
            (0.857, -0.147),
            (0.948, -0.144),
            (0.951, -0.084),
            (0.873, -0.063),
            (0.849, 0),
            (0.873, 0.063),
            (0.951, 0.084),
            (0.948, 0.144),
            (0.857, 0.147),
            (0.821, 0.067),
            (0.309, 0.137),
            (0.248, 0.132),
        ],
        48,
    )
    for i in range(10):
        a = tau * i / 10
        for d in (-1, 1):
            plate(s, "t1-paint", a, 0.544, d * 0.116, 0.123, 0.061, 0.566, 0.019)
            drum(s, "sb-cap", 0.031, d * 0.135 - 0.026, d * 0.135 + 0.026, 6, radial(a, 0.341, 0))
    drum(s, "sb-rail", 0.273, -0.176, 0.176, 32, bevel=0.026)
    wheel = finish(s, "t1-sheave-01", group, (0, 0, 0))
    wheel.rotation_euler.x = pi / 2
    wheel.rotation_euler.z = pi / 2
    n = 0
    supports = skin()
    for x in (-3.118, 3.118):
        for j in range(5):
            pos = (x + (j - 2) * 0.39, 2.304, 1.452)
            n += 1
            if n == 1:
                wheel.location = pos
            else:
                sb_link(wheel, group, "t1-sheave", n, pos, pi / 2)
        rod(supports, "sb-cap", (x - 1.419, 2.304, 1.452), (x + 1.419, 2.304, 1.452), 0.169, 32)
        for d in (-1, 1):
            box(supports, "sb-shoe", (x + 1.186 * d, 2.304, 1.022), (0.339, 1.359, 1.341), bevel=0.054)
            box(supports, "sb-primer", (x + 1.186 * d, 2.304, 0.417), (0.678, 1.326, 0.18), bevel=0.027)
            sb_bolts(supports, (x + 1.458 * d, 1.789, 0.513), (x + 1.458 * d, 2.854, 0.513), 5)
    finish(supports, "t1-bearing-pairs", group)


def tower_one(root):
    frame = node("t1-octagon", root, az=T1_TURN)
    frame.scale = (T1_SCALE, T1_SCALE, 1)
    t1_pedestal(frame)
    t1_shaft(frame)
    t1_stations(frame)
    t1_head(frame)
    t1_carriage(frame)
    t1_stubs(frame)
    t1_scaffold(frame)
    t1_wheels(frame)
