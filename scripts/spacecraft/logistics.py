"""Dragon XL in the 2020 Gateway illustrations. Metres estimated from image ratios."""

finishes.update(
    {
        "xl-matte": ("eeefed", 0.122, 0.604),
        "xl-lip": ("262b33", 0.462, 0.46),
        "xl-mirror": ("caceda", 0.876, 0.207),
        "xl-blanket": ("d5d6dc", 0.805, 0.303),
        "xl-tape": ("cfd0cc", 0.337, 0.474),
        "xl-cell": ("203a6b", 0.416, 0.301),
        "xl-glass": ("275490", 0.348, 0.315),
        "xl-indigo": ("1b2f63", 0.343, 0.271),
        "xl-bus": ("b6c4de", 0.631, 0.339),
        "xl-graphite": ("1c212a", 0.551, 0.309),
        "xl-dark": ("16181d", 0.389, 0.611),
    }
)
XL_R = 1.825
XL_AXIS = 2.218


def wrinkle(s, profile):
    # Creases travel across the curved blanket. Flatten the foil at each radial tape.
    rows = []
    for i, (r, z) in enumerate(profile):
        u = i / (len(profile) - 1)
        low = profile[max(0, i - 1)]
        high = profile[min(len(profile) - 1, i + 1)]
        dr, dz = high[0] - low[0], high[1] - low[1]
        length = sqrt(dr * dr + dz * dz)
        row = []
        for j in range(288):
            a = tau * j / 288
            y = z * 1.8 + 2 * r
            fold = (
                sin(a * 28 + 19 * y + sin(51 * y)) * 0.45
                + sin(77 * a - 11 * y + 1.287 * cos(19 * a + 3 * y)) * 0.609
            )
            fold += 0.217 * sin(101 * a - 55 * y) + 0.329 * cos(
                37 * a + 21 * y + 1.237 * sin(17 * a + 11 * y)
            )
            crest = abs(cos(20 * a - 9 * y + sin(11 * a + 14 * y))) ** 0.383 - 0.686
            fold += 1.371 * crest + 0.201 * sin(127.93 * i + 45 * j)
            offset = fold * 0.012 * min(1, abs(sin(a * 8)) * 3.82) * min(1, 10 * u, 10 * (1 - u))
            row.append(radial(a, r + offset * dz / length, z - offset * dr / length))
        rows.append(row)
    # Patch-size triangular facets interrupt the highlights of the crumpled foil.
    for row, points in enumerate(rows):
        base = len(s["v"])
        s["v"].extend(points)
        n = len(points)
        if row:
            for k in range(n):
                v = base + k
                w = base + (k + 1) % n
                smooth = sin(row * 132.5 + k * 1.118) < 0.422
                if sin(k * 31.47 + row * 58) > 0:
                    face(s, "xl-mirror", [v - n, w - n, v], smooth)
                    face(s, "xl-mirror", [w - n, w, v], smooth)
                else:
                    face(s, "xl-mirror", [v - n, w - n, w], smooth)
                    face(s, "xl-mirror", [v - n, w, v], smooth)
    for j in range(16):
        a = tau * j / 16
        strip = []
        for r, z in profile:
            strip.append([radial(a + t, r + 0.003, z - 0.0024) for t in (-0.004, 0.004)])
        loft(s, "xl-blanket", strip, False)


def xl_hull(root):
    s = skin()
    # Rounded hem on both white outer jackets, silver joints inset a few mm.
    for lo, hi in ((2.717, 5.923), (6.635, 7.873)):
        r = XL_R
        turn(
            s,
            "xl-matte",
            [
                (r - 0.051, lo - 0.009),
                (r - 0.011, lo - 0.003),
                (r - 0.002, lo + 0.004),
                (r, lo + 0.023),
                (r, hi - 0.024),
                (r - 0.002, hi - 0.009),
                (r - 0.009, hi),
                (r - 0.061, hi + 0.009),
            ],
            256,
        )
        for z in (lo + 0.012, hi - 0.014):
            ring(s, "xl-tape", r - 0.002, z, 0.0045, 256, 6)
        for i in range(12):
            a = (i + 0.5) * tau / 12
            band(s, "xl-tape", r + 0.0008, (hi + lo) / 2, hi - lo - 0.033, 2, (a - 0.0011, a + 0.0011))
        for z in (lo - 0.022, hi + 0.022):
            if z > 7.87:
                continue
            band(s, "engine-alloy", r - 0.069, z, 0.056, 248)
    turn(s, "xl-matte", [(1.815, 7.869), (1.799, 7.882), (1.373, 7.882), (1.291, 7.871)], 240)
    turn(
        s,
        "xl-lip",
        [(1.326, 7.84), (1.339, 7.892), (1.329, 8.015), (1.312, 8.058), (1.273, 8.077), (1.235, 8.067)],
        224,
    )
    for i in range(7):
        ring(s, "carbon-satin", 1.333, 7.912 + i * 0.016, 0.006, 192, 6)
    finish(s, "xl-pressure-shell", root)
    s = skin()
    wrinkle(s, [(1.779 + 0.022 * sin(t * pi), 5.911 + 0.74 * t) for t in circle(0, 1, 25)])
    arc = []
    for t in circle(0, 1, 46):
        theta = t * pi / 2
        arc.append((0.538 + 1.241 * sin(theta), 1.715 + 0.894 * (1 - cos(theta))))
    arc.extend([(1.779, z) for z in circle(2.626, 2.74, 7)])
    wrinkle(s, arc)
    for z in (2.615, 2.686, 5.884, 6.642):
        ring(s, "xl-blanket", 1.795, z, 0.022, 224)
    drum(s, "titanium", 0.585, 1.694, 1.741, 144, bevel=0.011)
    drum(s, "xl-dark", 0.531, 1.68, 1.702, 128, bevel=0.012)
    ring(s, "rim", 0.539, 1.684, 0.018, 136)
    finish(s, "xl-silver-insulation", root)


def xl_dock(root):
    from mathutils.geometry import tessellate_polygon

    docking = node("xl-forward", root, az=0.263)
    s = skin()
    z = 8.067

    def cut(x, y, r, n):
        return [Vector((x + r * cos(t), y + r * sin(t), z)) for t in circle(0, tau, n)[:-1]]

    outlines = [cut(0, 0, 1.246, 208), cut(0, 0, 0.604, 144)[::-1]]
    for x in (-0.921, 0.921):
        for y in (-0.279, 0.279):
            outlines.append(cut(x, y, 0.132, 56)[::-1])
            at = (x, y, 0)
            ring(s, "xl-lip", 0.131, z, 0.007, 56, 7, at)
            turn(
                s,
                "xl-graphite",
                [(0.132, z), (0.125, z - 0.011), (0.106, z - 0.088), (0.057, z - 0.184)],
                56,
                at,
            )
            turn(s, "shadow", [(0.057, z - 0.184), (0.031, z - 0.215), (0, z - 0.23)], 56, at)
    faceplate = skin()
    faceplate["v"] = [tuple(v) for loop in outlines for v in loop]
    for tri in tessellate_polygon(outlines):
        face(faceplate, "ivory", list(tri))
    finish(faceplate, "xl-annular-plate", docking, recesses=4)
    # Surrounding hardware and rangefinder windows are flush to the end face.
    ring(s, "engine-alloy", 0.697, 8.089, 0.012, 160)
    ring(s, "steel", 0.699, 8.068, 0.012, 160)
    turn(s, "xl-graphite", [(0.713, 8.034), (0.712, 8.084), (0.677, 8.092), (0.588, 8.08)], 192)
    for i in range(24):
        a = i * tau / 24
        drum(s, "rim", 0.011, z + 0.016, z + 0.037, 8, radial(a, 0.681, 0))
    for d in (-1, 1):
        a = 1.026 if d == 1 else 1.026 + pi
        plate(s, "xl-graphite", a, 0.741, z + 0.019, 0.109, 0.051, 0.109, 0.013)
    for x, r in ((-0.112, 0.047), (0, 0.046), (0.105, 0.022)):
        at = (x, 0.826, 0)
        drum(s, "titanium", r + 0.008, z - 0.008, z + 0.019, 32, at, 0.006)
        drum(s, "optical-port", r, z + 0.018, z + 0.022, 32, at)
    finish(s, "xl-face-details", docking)
    # Reuse only the three-petal capture assembly. No opening nose or Dragon 2 shoulder.
    docking_collar(node("xl-hatch", docking, (0, 0, 1.118)))


def xl_grapple(parent):
    s = skin()
    z = 7.254
    for r, h, key, depth in (
        (0.226, 1.801, "xl-lip", 0.061),
        (0.212, 1.854, "titanium", 0.022),
        (0.171, 1.87, "steel", 0.031),
        (0.119, 1.899, "engine-alloy", 0.034),
        (0.055, 1.929, "brass", 0.041),
        (0.022, 1.966, "rim", 0.213),
        (0.037, 2.17, "titanium", 0.032),
    ):
        bolt(s, key, 0, h, z, r, depth, n=56)
    for i in range(12):
        t = i * tau / 12
        bolt(s, "rim", 0, 1.872, z + 0.193 * cos(t), 0.009, 0.015, 0.193 * sin(t))
        if i % 4 == 0:
            p = Vector((sin(t), 0, cos(t)))
            base = Vector((0, -1.915, z))
            rod(s, "brushed-aluminium", base + p * 0.073, base + p * 0.176, 0.021, 18)
            bolt(s, "engine-alloy", 0, 1.857, z + 0.141 * cos(t), 0.021, 0.056, 0.141 * sin(t), 18)
    for d in (-1, 1):
        a = d * 0.29
        plate(s, "seal", a, 1.829, z, 0.114, 0.131, 0.018, 0.008)
        bolt(s, "optical-port", a, 1.836, z, 0.046, 0.006, n=24)
    finish(s, "xl-grapple-fixture", parent)


def xl_nozzle(s, start, direction, scale, paint):
    # Trumpet with a returned lip. The nearly black inner cone is open at the mouth.
    at = Vector(start)
    axis = Vector(direction).normalized() * scale

    def section(key, profile, n=40, caps=False):
        tube(s, key, [at + t * axis for t, r in profile], [r * scale for t, r in profile], n, caps)

    section("engine-alloy", [(0, 0.054), (0.083, 0.054), (0.089, 0.04), (0.15, 0.04)], 28, True)
    section("steel", [(0.062, 0.056), (0.073, 0.058), (0.078, 0.058)], 24, True)
    section(
        paint,
        [(0.099, 0.042), (0.127, 0.043), (0.179, 0.059), (0.242, 0.084), (0.306, 0.101), (0.347, 0.108)],
    )
    section("latch-alloy", [(0.341, 0.108), (0.345, 0.111), (0.351, 0.111), (0.353, 0.104)])
    section(
        "shadow",
        [(0.353, 0.104), (0.348, 0.102), (0.283, 0.088), (0.203, 0.065), (0.124, 0.035), (0.12, 0.001)],
    )


def xl_pods(parent):
    pods = node("xl-side-pods", parent)
    for i in range(4):
        a = pi / 4 + 0.193 + i * pi / 2
        if i:
            linked(master, pods, "side-triplet-" + str(i + 1)).rotation_euler.z = a
            continue
        z = 7.257
        s = skin()
        plate(s, "xl-tape", 0, 1.822, z, 0.384, 0.307, 0.039, 0.009)
        plate(s, "ivory", 0, 1.905, z, 0.312, 0.253, 0.166, 0.025)
        plate(s, "xl-blanket", 0, 1.992, z, 0.304, 0.229, 0.021, 0.009)
        for x in (-0.114, 0.114):
            for h in (-0.083, 0.083):
                bolt(s, "engine-alloy", 0, 2.002, z + h, 0.013, 0.014, x, 8)
        for j in (-1, 1):
            xl_nozzle(s, (j * 0.136, -1.948, z - 0.027), (j * 0.855, -0.263, -0.454), 1, "xl-matte")
        xl_nozzle(s, (0, -1.91, z + 0.088), (0, -0.285, 0.961), 1, "xl-matte")
        master = finish(s, "side-triplet-1", pods, az=a, bells=3)


def xl_aft(parent):
    jets = node("xl-aft-clusters", parent)
    for label, n, pitch, base, r, z, scale in (
        ("outboard", 6, 0.399, 1.741, 1.392, 1.896, 0.843),
        ("inboard", 3, 0.837, 1.494, 0.551, 1.667, 0.621),
    ):
        for j in range(n):
            a = pitch * (j - (n - 1) / 2)
            if j:
                linked(first, jets, "xl-" + label + "-" + str(j + 1)).rotation_euler.z = a
                continue
            s = skin()
            l = 0.267 * scale
            box(s, "titanium", (0, -r, (z + base) / 2 + 0.117), (l, l, z - base + 0.234), bevel=0.012)
            box(s, "xl-blanket", (0, -r, base + 0.007), (l + 0.035, l + 0.035, 0.093), bevel=0.013)
            for d in (-1, 1):
                for k in (-1, 1):
                    drum(
                        s,
                        "xl-graphite",
                        0.012,
                        base - 0.051,
                        base - 0.027,
                        8,
                        (d * l * 0.43, -r + k * l * 0.43, 0),
                    )
            xl_nozzle(s, (0, -r, base - 0.031), (0, -0.067, -1), scale, "xl-graphite")
            first = finish(s, "xl-" + label + "-1", jets, az=a)
