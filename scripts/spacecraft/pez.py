"""Serviceable Starship satellite dispenser, reconstructed for Flight 16.

Early Starbase long-lens photographs show the castings, posts and drives.
The white erection stand, X frames and access ladders stay on the ground.
Infer clearances from the S43 and Group 31-3 exterior models in this project.
Z = 1.86 m is the shoe contact plane. Ejection is along +Y.
"""

finishes.update(
    {
        "pez-cast": ("aaa08c", 0.625, 0.325),
        "pez-edge": ("c4b89f", 0.66, 0.289),
        "pez-pocket": ("7b7467", 0.617, 0.431),
        "pez-clear": ("cbd1d5", 0.72, 0.25),
        "pez-nut": ("a9a9a7", 0.837, 0.224),
        "pez-grease": ("574a34", 0.558, 0.273),
        "pez-blue": ("365473", 0.523, 0.327),
        "pez-drive": ("26282b", 0.506, 0.233),
        "pez-graphite": ("13171c", 0.35, 0.381),
        "pez-chain": ("5d6164", 0.822, 0.231),
        "pez-lead": ("262427", 0.177, 0.574),
        "pez-pin": ("b8b5a8", 0.787, 0.223),
        "pez-sock": ("a64137", 0.23, 0.513),
        "pez-cord": ("777771", 0.694, 0.298),
        "pez-mark": ("cb8939", 0.512, 0.284),
    }
)

PZ_TOP = 11.16
PZ_CONTACT = 1.86 + 12 * 0.434
PZ_GUIDE = 2.512


def pz_axle(s, x, y, z, r, w, key="pez-clear", n=32):
    rod(s, key, (x - w / 2, y, z), (x + w / 2, y, z), r, n)


def pz_face(s, x, y, z, r, count=10, size=0.012, side=1):
    for k in range(count):
        a = k * tau / count
        yy, zz = y + r * cos(a), z + r * sin(a)
        pz_axle(s, x, yy, zz, size * 1.29, 0.014, "pez-drive", 12)
        pz_axle(s, x + side * 0.007, yy, zz, size, 0.02, "pez-nut", 6)


def pz_joint(s, x, y, z, r, w):
    pz_axle(s, x, y, z, r, w, "pez-cast", 48)
    for d in (-1, 1):
        xx = x + d * w / 2
        pz_axle(s, xx, y, z, r * 0.941, 0.025, "pez-edge", 48)
        pz_axle(s, xx + d * 0.012, y, z, r * 0.667, 0.025, "pez-pocket", 48)
        pz_axle(s, xx + d * 0.026, y, z, r * 0.541, 0.041, "pez-clear", 48)
        pz_axle(s, xx + d * 0.047, y, z, r * 0.279, 0.018, "pez-chain", 16)
        pz_face(s, xx + d * 0.016, y, z, r * 0.805, 10, 0.009, d)


def pz_foot(parent):
    # Ribbed forgings. Open triangular pockets carry all the way through.
    # Broad pinch and trunnion at either end; two tubular crossmembers.
    s = skin()
    x = PZ_GUIDE
    for d in (-1, 1):
        shoe = (x, d * 3.324, 0.673)
        for p, q, w, h in [
            ((x, 0, 0.149), (x, 1.636 * d, 0.149), 0.221, 0.244),
            ((x, 1.611 * d, 0.146), shoe, 0.22, 0.231),
            ((x, 0, 1.047), (x, d * 2.474, 1.047), 0.236, 0.227),
            ((x, d * 2.417, 1.043), shoe, 0.231, 0.217),
            ((x, 1.603 * d, 0.141), (x, 2.386 * d, 1.051), 0.192, 0.138),
            ((x, 0.817 * d, 1.033), (x, 1.604 * d, 0.14), 0.133, 0.145),
            ((x, 0, 0.141), (x, d * 0.812, 1.036), 0.112, 0.123),
        ]:
            sb_line(s, "pez-cast", p, q, w, h, True)
            # Polished rims are continuous across each angled load path.
            for k in (-1, 1):
                for t in (-1, 1):
                    rod(
                        s,
                        "pez-edge",
                        (x + k * w * 0.467, p[1], p[2] + t * h * 0.453),
                        (x + k * w * 0.467, q[1], q[2] + t * h * 0.453),
                        0.009,
                        8,
                    )
        for i in range(6):
            y = d * (0.132 + i * 0.245)
            for z in (0.147, 1.047):
                pz_axle(s, x, y, z, 0.016, 0.1, "pez-pocket", 10)
                pz_axle(s, x, y, z, 0.01, 0.121, "pez-pin", 6)
        pz_joint(s, x, d * 3.324, 0.673, 0.183, 0.328)
        pz_joint(s, x, d * 1.607, 0.169, 0.156, 0.398)
        pz_joint(s, x, d * 2.446, 1.045, 0.129, 0.295)
        box(s, "pez-cast", (x, 1.596 * d, 0.038), (0.385, 0.342, 0.076), bevel=0.02)
        sb_bolts(
            s, (x + 0.143, 1.596 * d - 0.117, 0.074), (x + 0.143, 1.596 * d + 0.117, 0.074), 3, 0.015, 0.022
        )
        for a in (-1, 1):
            sb_line(
                s,
                "pez-pocket",
                (x + a * 0.093, 2.59 * d, 0.532),
                (x + a * 0.093, 2.91 * d, 0.887),
                0.03,
                0.055,
            )
            box(s, "pez-edge", (x + a * 0.087, d * 2.497, 1.202), (0.055, 0.415, 0.159), bevel=0.015)
        # A shallow, machined cradle under the roller channels in the ship.
        for k in range(8):
            y = (0.16 + k * 0.283) * d
            box(s, "pez-clear", (x + 0.234, y, 1.075), (0.249, 0.172, 0.153), bevel=0.011)
            sb_bolts(s, (x + 0.207, y, 1.151), (x + 0.302, y, 1.151), 2, 0.011, 0.017)
    finish(s, "pez-forging-a", parent, trunnions=2)
    s = skin()
    for d in (-1, 1):
        y, z = 1.607 * d, 0.169
        pz_axle(s, 0, y, z, 0.139, 4.879, "pez-clear", 72)
        for side in (-1, 1):
            pz_axle(s, side * 2.294, y, z, 0.161, 0.142, "sb-rail", 52)
            pz_axle(s, side * 2.203, y, z, 0.147, 0.033, "sb-flange", 48)
            for k in range(14):
                a = k * tau / 14
                p = (side * 2.292, y + 0.147 * cos(a), z + 0.147 * sin(a))
                rod(s, "pez-nut", p, (p[0], y + 0.169 * cos(a), z + 0.169 * sin(a)), 0.011, 6)
    finish(s, "pez-cross-tubes", parent, tubes=2)


def pz_guides(parent):
    columns = node("pez-guide-set", parent, guideCount=4)
    index = 0
    for d in (-1, 1):
        for e in (-1, 1):
            index += 1
            x = PZ_GUIDE * d
            col = node(f"pez-post-{index}", columns, (x, 0, 0), side=d, end=e)
            s = skin()

            # C section leaves 162 mm for the 137 mm indexing tabs.
            # The relief below 2.32 m is the full-width exit window.
            def extrusion(key, u, v, w, g, h=2.329):
                loop = [
                    (u - w / 2, v - g / 2),
                    (u + w / 2, v - g / 2),
                    (u + w / 2, v + g / 2),
                    (u - w / 2, v + g / 2),
                ][::e]
                loft(
                    s,
                    key,
                    [
                        [(a, e * b, h) for a, b in loop],
                        [(a, e * b, PZ_TOP - 0.578 * (b - 2.711)) for a, b in loop],
                    ],
                    smooth=False,
                    caps=True,
                )

            extrusion("pez-clear", 0, 2.93, 0.235, 0.029)
            extrusion("pez-chain", 0, 2.819, 0.096, 0.021)
            extrusion("sb-zinc", 0, 2.876, 0.216, 0.078)
            for t in (-1, 1):
                extrusion("pez-clear", 0.111 * t, 2.814, 0.02, 0.205)
                extrusion("pez-cast", 0.093 * t, 2.723, 0.024, 0.024)
                extrusion("pez-edge", 0.122 * t, 2.91, 0.015, 0.047)
                extrusion("pez-nut", 0.071 * t, 2.832, 0.04, 0.029)
                # Paired rows of countersunk fixings at the splice strips.
                for i in range(25):
                    h = 2.407 + i * 0.347
                    off = 0.117 * t
                    pz_axle(s, off, e * 2.768, h, 0.011, 0.022, "pez-chain", 10)
                    pz_axle(s, off + t * 0.014, e * 2.768, h, 0.006, 0.012, "pez-pin", 6)
                for h in (3.729, 6.641, 9.704):
                    box(s, "pez-clear", (0.119 * t, 2.835 * e, h), (0.034, 0.226, 0.159), bevel=0.007)
                    for j in (-1, 1):
                        pz_axle(s, 0.135 * t, 2.865 * e, h + j * 0.043, 0.015, 0.023, "pez-chain", 6)
            # Small contrasting transport marks below the chamfer.
            box(s, "pez-sock", (0.119 * d, e * 2.841, 10.929), (0.018, 0.109, 0.057), bevel=0.004)
            box(s, "pez-clear", (0.129 * d, e * 2.841, 10.928), (0.004, 0.086, 0.009))
            finish(s, "pez-keyway", col, indexWidth=0.162)
            # Each post has four independent radial brackets. No brace across
            # the middle of the opening travels with the ship.
            s = skin()
            for j, z in enumerate((1.314, 4.223, 6.771, 9.594)):
                r = 0.54 if j == 0 else 0.667 if j < 3 else 0.505
                w = 0.51 * r
                y = e * (2.97 + 0.316 * r)
                rootY = 2.98 if not j else 2.958
                box(s, "pez-clear", (0, e * rootY, z), (0.285, 0.068, 0.281), bevel=0.01)
                for v in (-1, 1):
                    p = (d * 0.056, rootY * e, z + v * 0.104)
                    q = (d * w, y, z + v * 0.047)
                    sb_line(s, "pez-clear", p, q, 0.064, 0.033)
                    rod(s, "pez-cast", (d * -0.075, rootY * e, z + v * 0.11), q, 0.019, 10)
                    rod(
                        s,
                        "pez-nut",
                        (d * 0.061, (rootY + 0.017) * e, z + v * 0.104),
                        (d * 0.061, (rootY + 0.057) * e, z + v * 0.104),
                        0.026,
                        6,
                    )
                pz_axle(s, w * d, y, z, 0.112, 0.115, "pez-pocket", 36)
                pz_axle(s, (w + 0.059) * d, y, z, 0.081, 0.046, "pez-clear", 32)
                pz_axle(s, (w + 0.081) * d, y, z, 0.038, 0.021, "pez-chain", 16)
                pz_face(s, d * (w + 0.064), y, z, 0.091, 6, 0.009, d)
            finish(s, "pez-sockets", col, sideLugs=4)
            pz_lift(col, d, e)


def pz_lift(parent, d, e):
    # Outboard motor, enclosed leadscrew and carriage. The bridge is at
    # +/− 3 m in Y, behind the tab. It never spans the mouth at Z=1.86.
    s = skin()
    y = 2.328 * e
    u = 0.785 * d
    # Two cheeks attached to the adjacent casting carry the slide frame.
    for k in (-1, 1):
        x = u + 0.074 * k
        sb_line(s, "pez-cast", (d * 0.081, 2.113 * e, 1.055), (x, y, 1.333), 0.048, 0.091)
        sb_line(s, "pez-cast", (d * 0.081, 2.483 * e, 0.414), (x, y, 1.333), 0.049, 0.097)
        sb_line(s, "pez-edge", (d * 0.131, 2.943 * e, 0.743), (x, y, 0.846), 0.074, 0.063)
        rod(s, "pez-clear", (x, y, 1.316), (x, y, 2.853), 0.022, 16)
        for z in (1.36, 1.841, 2.322, 2.833):
            drum(s, "pez-cast", 0.033, z - 0.037, z + 0.037, 20, (x, y, 0), 0.005)
    # Rigid portion above the first layer connects the channel to the slide.
    for z in (2.751, 2.827):
        sb_line(s, "pez-clear", (d * 0.076, 2.912 * e, z), (u, e * 2.701, z), 0.056, 0.042)
        sb_line(s, "pez-clear", (u, e * 2.707, z), (u, y, z), 0.065, 0.044)
    sb_line(s, "pez-cast", (d * 0.115, 2.926 * e, 2.84), (u, e * 2.692, 2.752), 0.047, 0.043)
    for r, z1, z2, key in (
        (0.094, 0.719, 1.132, "pez-drive"),
        (0.102, 1.123, 1.214, "pez-cast"),
        (0.049, 1.209, 1.397, "pez-nut"),
        (0.047, 1.398, 2.776, "pez-chain"),
    ):
        drum(s, key, r, z1, z2, 32, (u, y, 0), 0.006)
    for j in range(11):
        ring(s, "pez-graphite", 0.093, 0.758 + 0.028 * j, 0.007, 28, 6, (u, y, 0))
    drum(s, "pez-pin", 0.072, 1.349, 1.418, 32, (u, y, 0), 0.006)
    drum(s, "pez-clear", 0.066, 2.763, 2.864, 32, (u, y, 0), 0.004)
    for j in range(32):
        ring(s, "pez-nut", 0.048, 1.431 + 0.041 * j, 0.006, 18, 5, (u, y, 0))
    pipe(
        s,
        "pez-lead",
        [(u, y, 0.868), (d * 0.231, y, 0.713), (d * 0.232, e * 2.833, 0.471), (d * 0.099, e * 2.562, 0.46)],
        0.019,
        10,
    )
    finish(s, "pez-electric-slide", parent)
    s = skin()
    box(s, "pez-cast", (u, y, 2.585), (0.226, 0.187, 0.231), bevel=0.017)
    box(s, "pez-clear", (0, e * 3.04, 2.585), (0.445, 0.074, 0.213), bevel=0.018)
    box(s, "pez-clear", (0.016 * d, e * 3.011, 2.585), (0.171, 0.095, 0.159), bevel=0.009)
    for h in (-1, 1):
        z = 2.585 + h * 0.062
        sb_line(s, "pez-clear", (d * 0.205, e * 2.756, z), (u, e * 2.735, z), 0.061, 0.052)
        sb_line(s, "pez-clear", (u, e * 2.739, z), (u, y, z), 0.093, 0.052)
    # Return into the two edges of the opening for a pair of L jaws.
    for k in (-1, 1):
        v = 0.205 * k
        box(s, "pez-cast", (v, 2.86 * e, 2.585), (0.051, 0.345, 0.165), bevel=0.011)
        pz_axle(s, v, e * 2.785, 2.585, 0.054, 0.085, "pez-chain")
        pz_axle(s, v, e * 2.785, 2.585, 0.031, 0.101, "pez-nut", 24)
        for h in (-1, 1):
            box(s, "pez-clear", (v, 2.789 * e, 2.585 + h * 0.068), (0.045, 0.2, 0.043), bevel=0.006)
            box(s, "pez-cast", (0.128 * k, 2.697 * e, 2.585 + h * 0.068), (0.173, 0.021, 0.039), bevel=0.006)
            box(s, "pez-drive", (0.052 * k, 2.705 * e, 2.585 + h * 0.052), (0.044, 0.023, 0.016), bevel=0.002)
        rod(s, "pez-chain", (v, e * 3.003, 2.585), (d * 0.195, e * 3.012, 2.585), 0.016, 12)
    pz_face(s, u + 0.113 * d, y, 2.585, 0.077, 8, 0.009, d)
    finish(s, "pez-gripper", parent, jaws=2, inspectionOffset=[0, -0.434, 0])


def pz_chain_link(parent):
    # A duplex loop with matched pitch on both runs and sixteen-tooth hubs.
    s = skin()
    for t in (-1, 1):
        for k in (-1, 1):
            x = (0.029 + 0.022 * k) * t
            box(s, "pez-nut", (x, 0.03125, 0), (0.008, 0.064, 0.028), bevel=0.003)
            for y in (0, 0.0625):
                pz_axle(s, x, y, 0, 0.022, 0.007, "pez-chain", 12)
        x = 0.029 * t
        pz_axle(s, x, 0, 0, 0.018, 0.036, "pez-chain", 16)
        pz_axle(s, x, 0, 0, 0.014, 0.042, "pez-grease", 14)
        pz_axle(s, x, 0, 0, 0.009, 0.051, "pez-clear", 12)
    pz_axle(s, 0, 0, 0, 0.008, 0.122, "pez-nut", 12)
    for d in (-1, 1):
        pz_axle(s, d * 0.061, 0, 0, 0.009, 0.006, "pez-pin", 6)
    return finish(s, "pez-link-001", parent)


def pz_drive(parent):
    # Gap under the folds is 64 mm, leaving the returning links below the
    # satellite. The ship model owns the two inner rows of smooth rollers.
    drive = node("pez-drive-a", parent, (2.834, 0, 1.665))
    s = skin()
    half = 2.625
    r = 0.03125 / sin(pi / 16)
    for d in (-1, 1):
        y = half * d
        for t in (-1, 1):
            x = t * 0.029
            pz_axle(s, x, y, 0, 0.139, 0.031, "pez-chain", 56)
            # Perimeter teeth stop short of the master pins.
            for j in range(16):
                a = (j + 0.5) * pi / 8
                rod(
                    s,
                    "pez-pin",
                    (x, y + 0.129 * sin(a), 0.129 * cos(a)),
                    (x, y + 0.161 * sin(a), 0.161 * cos(a)),
                    0.0125,
                    12,
                )
            pz_axle(s, t * 0.061, y, 0, 0.101, 0.031, "pez-clear", 40)
            pz_axle(s, t * 0.076, y, 0, 0.067, 0.018, "pez-cast", 36)
            pz_axle(s, t * 0.086, y, 0, 0.034, 0.019, "pez-chain", 18)
            pz_face(s, t * 0.079, y, 0, 0.084, 10, 0.008, t)
        if d < 0:
            # In-line motor at the rear sprocket instead of a third idler.
            for x, r1, w, key in [
                (0.151, 0.134, 0.123, "pez-nut"),
                (0.256, 0.157, 0.113, "pez-blue"),
                (0.373, 0.125, 0.124, "pez-drive"),
                (0.451, 0.102, 0.052, "pez-graphite"),
            ]:
                pz_axle(s, x, y, 0, r1, w, key, 48)
            for j in range(24):
                a = j * tau / 24
                rod(
                    s,
                    "pez-chain",
                    (0.314, y + 0.127 * sin(a), 0.127 * cos(a)),
                    (0.432, y + 0.127 * sin(a), 0.127 * cos(a)),
                    0.007,
                    8,
                )
            pz_face(s, 0.433, y, 0, 0.114, 10, 0.008)
            pz_axle(s, 0.478, y, 0, 0.073, 0.009, "pez-chain")
            pz_axle(s, 0.484, y, 0, 0.03, 0.014, "pez-nut", 8)
        box(s, "pez-cast", (0.124, y, -0.227), (0.061, 0.203, 0.479), bevel=0.014)
        sb_line(s, "pez-cast", (0.124, y, -0.109), (0.116, 2.156 * d, -0.516), 0.051, 0.094)
    for t in (-1, 1):
        box(s, "pez-cast", (t * 0.086, 0, -0.007), (0.036, 5.213, 0.226), bevel=0.014)
        for z in (-0.109, 0.093):
            box(s, "pez-edge", (t * 0.09, 0, z), (0.046, 5.211, 0.028), bevel=0.004)
        for i in range(42):
            pz_axle(s, t * 0.105, (i - 20.5) * 0.124, 0, 0.015, 0.02, "pez-chain", 6)
    for k in range(15):
        y = (k - 7) * 0.31
        box(s, "pez-pocket", (0.115, y, -0.186), (0.056, 0.096, 0.402), bevel=0.007)
        box(s, "pez-clear", (0.066, y, -0.38), (0.17, 0.096, 0.068), bevel=0.008)
        pz_axle(s, 0.153, y, -0.014, 0.023, 0.028, "pez-nut", 8)
    finish(s, "pez-gearset", drive, sprockets=2)
    carrier = node("pez-duplex", drive)
    path = [(-half + 0.0625 * i, r, 0) for i in range(84)]
    for j in range(8):
        a = j * pi / 8
        path.append((half + r * sin(a), r * cos(a), -a - pi / 16))
    path.extend([(half - 0.0625 * i, -r, -pi) for i in range(84)])
    for j in range(8):
        a = pi + j * pi / 8
        path.append((-half + r * sin(a), r * cos(a), -a - pi / 16))
    master = pz_chain_link(carrier)
    for j, (y, z, ang) in enumerate(path):
        copy = master if not j else linked(master, carrier, f"pez-link-{j + 1:03d}")
        copy.location = (0, y, z)
        copy.rotation_euler.x = ang
    return drive


def pz_capstan(parent):
    # A cable runs to a pair of fairleads before turning up beside the
    # indexed shoes. The lower return is behind the actuator shield.
    x = 2.978
    s = skin()
    for d in (-1, 1):
        sb_line(s, "pez-edge", (2.512, 1.524 * d, 0.153), (x, 0.111 * d, 0.529), 0.13, 0.127, True)
        sb_line(s, "pez-cast", (2.512, d * 0.61, 1.047), (x, 0.232 * d, 0.654), 0.125, 0.115, True)
        pz_joint(s, 2.647, d * 1.238, 0.225, 0.097, 0.172)
    z = 0.592
    for u, r, w, key in [
        (2.69, 0.294, 0.081, "pez-drive"),
        (2.843, 0.247, 0.266, "pez-chain"),
        (2.971, 0.319, 0.036, "pez-blue"),
        (3.016, 0.366, 0.068, "pez-graphite"),
        (3.079, 0.312, 0.058, "pez-drive"),
        (3.12, 0.221, 0.037, "pez-graphite"),
        (3.139, 0.161, 0.042, "pez-drive"),
    ]:
        pz_axle(s, u, 0, z, r, w, key, 72)
    pz_face(s, 3.107, 0, z, 0.277, 18, 0.012)
    pz_face(s, 3.16, 0, z, 0.13, 10, 0.009)
    pz_axle(s, 3.168, 0, z, 0.062, 0.022, "pez-chain", 40)
    pz_axle(s, 3.184, 0, z, 0.037, 0.016, "pez-nut", 10)
    for i in range(44):
        a = tau * i / 44
        rod(
            s,
            "pez-chain",
            (3.018, 0.301 * sin(a), z + 0.301 * cos(a)),
            (3.028, 0.365 * sin(a), z + 0.365 * cos(a)),
            0.009,
            8,
        )
    # Visible winding with continuous pitch and distinct entry and exit.
    tube(
        s,
        "pez-cord",
        [
            (2.732 + 0.224 * t / 252, 0.259 * sin(t * tau / 28), z + 0.259 * cos(t * tau / 28))
            for t in range(253)
        ],
        0.011,
        6,
    )
    for e in (-1, 1):
        for y, h in [(1.793, 0.313), (2.62, 0.407), (2.771, 0.641)]:
            pz_axle(s, 2.744, y * e, h, 0.106, 0.046, "pez-grease")
            for t in (-1, 1):
                pz_axle(s, 2.744 + t * 0.026, y * e, h, 0.125, 0.019, "pez-clear", 32)
                pz_axle(s, 2.744 + t * 0.035, y * e, h, 0.041, 0.023, "pez-pocket", 28)
                pz_axle(s, 2.744 + t * 0.055, y * e, h, 0.021, 0.041, "pez-nut", 6)
            sb_line(s, "pez-cast", (2.528, y * e, max(0.201, h - 0.131)), (2.716, y * e, h), 0.051, 0.074)
        pipe(
            s,
            "pez-cord",
            [
                (2.811, 0.114 * e, z - 0.23),
                (2.744, 1.744 * e, 0.195),
                (2.744, 2.693 * e, 0.292),
                (2.744, 2.891 * e, 0.587),
                (2.744, 2.876 * e, 1.011),
                (3.206, 2.884 * e, 1.349),
                (3.206, 2.884 * e, 2.442),
                (2.726, 3.231 * e, 2.444),
                (2.698, 3.231 * e, 2.917),
                (2.685, 2.811 * e, 2.912),
                (2.685, 2.811 * e, 3.043),
            ],
            0.012,
            10,
        )
        # Route the lead clear of the optical terminals as they cross the
        # front uprights. Paired sheaves turn it up and then inboard.
        for h in (1.381, 2.381):
            for t in (-1, 1):
                rod(
                    s,
                    "pez-clear",
                    (3.149, e * (2.895 + 0.017 * t), h),
                    (3.149, e * (2.895 + 0.024 * t), h),
                    0.064,
                    28,
                )
            rod(s, "pez-chain", (3.149, e * 2.863, h), (3.149, e * 2.922, h), 0.046, 28)
            rod(s, "pez-nut", (3.149, e * 2.857, h), (3.149, e * 2.933, h), 0.017, 10)
            if h < 2:
                sb_line(s, "pez-edge", (3.144, e * 2.864, h), (3.296, e * 2.328, h), 0.044, 0.067)
            else:
                sb_line(s, "pez-edge", (3.142, e * 2.876, h), (3.125, e * 2.881, 2.827), 0.028, 0.038)
                sb_line(s, "pez-edge", (3.125, e * 2.881, 2.827), (3.166, e * 2.705, 2.827), 0.031, 0.038)
                for t in (2.524, 2.841):
                    pz_axle(s, 2.722, e * 3.159, t, 0.071, 0.038, "pez-chain", 28)
                    pz_axle(s, 2.722, e * 3.159, t, 0.024, 0.061, "pez-nut", 16)
                sb_line(s, "pez-clear", (2.722, e * 3.159, 2.524), (2.722, e * 3.159, 2.841), 0.028, 0.041)
                sb_line(s, "pez-cast", (2.722, e * 3.159, 2.841), (2.589, e * 2.914, 2.829), 0.038, 0.044)
        # Lower fairlead shields wrap the wire at the transfer station.
        guide = (2.685, 2.811 * e, 0)
        turn(
            s,
            "pez-lead",
            [(0.017, 2.921), (0.024, 2.921), (0.024, 3.644), (0.017, 3.644), (0.017, 2.921)],
            32,
            guide,
        )
        for h in (2.948, 3.599):
            turn(
                s,
                "pez-cast",
                [
                    (0.023, h - 0.02),
                    (0.031, h - 0.017),
                    (0.031, h + 0.017),
                    (0.023, h + 0.02),
                    (0.023, h - 0.02),
                ],
                28,
                guide,
            )
    finish(s, "pez-winder-a", parent)


def pz_bar(parent):
    # Lower the two retaining beams one model pitch for inspection.
    # The free cable length winds into the shroud at the transfer station.
    bar = node("pez-pressure-a", parent, (2.512, 0, PZ_CONTACT + 0.001), inspectionOffset=[0, -0.434, 0])
    s = skin()
    for t in (-1, 1):
        box(s, "pez-clear", (0, 0, 0.143 + t * 0.09), (0.161, 5.28, 0.026), bevel=0.006)
        box(s, "sb-zinc", (0.062 * t, 0, 0.147), (0.026, 5.18, 0.184), bevel=0.004)
        for j in range(20):
            u = (j - 9.5) * 0.267
            pz_axle(s, t * 0.076, u, 0.116, 0.011, 0.019, "pez-chain", 8)
            pz_axle(s, t * 0.076, u, 0.182, 0.008, 0.018, "pez-nut", 6)
    for e in (-1, 1):
        for y in (0.217, 2.555):
            drum(s, "pez-graphite", 0.052, 0, 0.021, 32, (0, y * e, 0), 0.004)
            drum(s, "pez-edge", 0.063, 0.018, 0.057, 32, (0, y * e, 0), 0.005)
        box(s, "pez-edge", (0, e * 2.521, 0.254), (0.182, 0.249, 0.128), bevel=0.018)
        sb_line(s, "pez-clear", (0, e * 2.204, 0.226), (0, e * 2.535, 0.397), 0.087, 0.051)
        sb_line(s, "pez-clear", (0.007, e * 2.606, 0.256), (0.161, e * 2.634, 0.381), 0.098, 0.092)
        pz_axle(s, 0.15, e * 2.689, 0.316, 0.126, 0.023, "pez-clear", 40)
        pz_axle(s, 0.168, e * 2.689, 0.316, 0.113, 0.037, "pez-chain", 36)
        pz_axle(s, 0.197, e * 2.689, 0.316, 0.133, 0.024, "pez-nut", 40)
        pz_axle(s, 0.214, e * 2.689, 0.316, 0.081, 0.025, "pez-pocket", 32)
        pz_face(s, 0.215, e * 2.689, 0.316, 0.099, 10, 0.008)
        pz_axle(s, 0.228, e * 2.689, 0.316, 0.041, 0.048, "pez-clear", 12)
        curve = [(0.173, e * 2.811, -3.535)]
        curve.extend(
            [(0.173, e * (2.689 + 0.122 * cos(a)), 0.316 + 0.122 * sin(a)) for a in circle(0, pi / 2, 18)]
        )
        curve.extend(
            [
                (0.173, e * 2.389, 0.438),
                (0.116, e * 2.02, 0.294),
                (0.037, e * 1.864, 0.259),
                (0.037, 0, 0.259),
            ]
        )
        pipe(s, "pez-cord", curve, 0.011, 8)
        for j in range(6):
            v = e * (0.128 + j * 0.316)
            box(s, "pez-cast", (0.037, v, 0.257), (0.049, 0.042, 0.041), bevel=0.005)
    finish(s, "pez-retainer", bar, contactPads=4)


def s43_dispenser(root):
    root["transferHeight"] = 1.86
    root["cableTravel"] = 0.434
    pz_foot(root)
    pz_guides(root)
    pz_capstan(root)
    pz_bar(root)
    drive = pz_drive(root)
    second = linked(drive, root, "pez-drive-b")
    second.location = (-2.834, 0, 1.665)
    second.rotation_euler.z = pi
    for part in list(root.children):
        if part["part"] in ("pez-forging-a", "pez-winder-a", "pez-pressure-a"):
            other = linked(part, root, part["part"][:-1] + "b")
            other.location = (-part.location.x, 0, part.location.z)
            other.rotation_euler.z = pi
