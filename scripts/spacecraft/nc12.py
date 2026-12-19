"""Blunt NC12 nose after the April 2021 test, in the return transport fixture."""

# The studio environment lights the inside as well. Bake a lower
# effective albedo into the enclosed wall to keep the aperture readable.
finishes.update({"nc12-inside": ("202326", 0.514, 0.557)})
NC12_PORT = -0.551
NC12_TOP = 28.171
NC12_BAYS = (11.17, 18.207, 26.633)


def nc12_radius(h):
    return 4.5 - 3.29 * max(0, (h - 11.65) / 16.521) ** 2.06


def nc12_sheet(a, h):
    # Broad pressed gores, shallow circumferential waviness. The return
    # footage shows a scalloped belt immediately below the black ring.
    root = nc12_radius(h)
    fade = min(1, max(0, (h - 11.518) * 0.30)) * min(1, (28.147 - h) * 2)
    scallop = 0.061 + 0.068 * sin(8 * a + 0.16) + 0.023 * cos(17 * a + 0.72 * h) + 0.017 * cos(28 * a)
    ridge = 25.039 + 0.111 * sin(8 * a) + 0.186 * cos(5 * a + 0.21 * h)
    d = h - ridge
    depression = 0.62 + 0.38 * cos(9 * a + 0.571)
    sag = depression * (0.211 / (1 + (d / 0.389) ** 2) - 0.064 / (1 + ((d - 0.442) / 0.253) ** 2))
    ripple = 0.008 * cos(12 * a) * cos((h - 12) * 3.31) + 0.004 * sin(8 * a + 0.421 * h)
    return root + fade * (ripple + scallop / (1 + ((d + 0.614) / 0.591) ** 2) - sag)


def nc12_cone(tank):
    s = skin()
    levels = (10.974, 12.803, 14.632, 17.39, 20.146, 22.821, 25.482, 26.773, 28.01)
    for i in range(len(levels) - 1):
        low, high = levels[i : i + 2]
        n = 44 if high > 22.84 else 16
        for sign, key in ((1, ("tt14-bright", "tt14-finish", "tt14-cold")[i % 3]), (-1, "nc12-inside")):
            rows = []
            for z in circle(low, high, n if sign > 0 else max(6, n // 2)):
                inset = 0.003 / (1 + ((z - low) / 0.041) ** 2) + 0.003 / (1 + ((z - high) / 0.041) ** 2)
                rows.append(
                    [
                        radial(a, nc12_sheet(a, z) - inset - (0.026 if sign < 0 else 0), z)
                        for a in circle(0, tau, 228 if sign > 0 else 132)[:-1]
                    ]
                )
            loft(s, key, rows[::sign])
        # The weld at each joint tracks the small deviations of the steel.
        row = [radial(a, nc12_sheet(a, high), high) for a in circle(0, tau, 226)]
        tube(s, "nc-tack", row, 0.013, 7, caps=False)
    finish(s, "nc12-gore-shell", tank)
    s = skin()
    for j in range(12):
        a = tau * j / 12 + 0.139
        path = []
        for z in circle(12.816, 27.977, 147):
            path.append(radial(a, nc12_sheet(a, z) - 0.004, z))
        tube(s, "tt14-witness" if j % 3 else "tt14-hem", path, 0.012, 7)
    finish(s, "nc12-long-seams", tank)
    s = skin()
    # Blunt end with a shallow raised lid. Omit unknown internal plumbing.
    turn(
        s,
        "tt14-finish",
        [
            (1.284, 27.982),
            (1.25, 28.028),
            (1.196, 28.045),
            (0.873, 28.074),
            (0.584, 28.075),
            (0.564, 28.03),
            (0, 28.029),
        ],
        144,
    )
    drum(s, "nc-strap", 0.6, 28.052, 28.129, 123, bevel=0.012)
    drum(s, "nc-edge", 0.473, 28.111, NC12_TOP, 122, bevel=0.024)
    for i in range(32):
        a = i * tau / 32
        drum(s, "tt14-inner", 0.019, 28.114, 28.146, 6, radial(a, 0.534, 0))
    turn(s, "tt14-inner", [(0, 27.974), (1.202, 27.975), (1.259, 27.959)], 132)
    finish(s, "nc12-blunt-lid", tank)
    s = skin()
    for h in (14.644, 20.159, 22.824, 26.774):
        ring(s, "nc-tack", nc12_radius(h) - 0.049, h, 0.041, 162)
    finish(s, "nc12-liner-hoops", tank)
    s = skin()
    for j in range(5):
        h = levels[j + 1]
        r = nc12_radius(h)
        for i in range(11):
            a = i * tau / (24 * 11)
            for d in (-1, 1):
                dz = h + d * 0.039
                bolt(s, "nc-tack", a, nc12_radius(dz) - 0.011, dz, 0.013, 0.021, n=7)
            for dz in (-0.27, 0.27):
                bolt(s, "tt14-witness", a, nc12_radius(h + dz) - 0.008, h + dz, 0.008, 0.014)
        if j < 4:
            for i in range(21):
                z = h + (i + 1) * (levels[j + 2] - h) / 22
                bolt(s, "nc-tack", 0.128, nc12_radius(z) - 0.008, z, 0.009, 0.014)
    nc_set(s, tank, "nc12-gore-stamps", 24)


def nc12_skins(tank):
    s = skin()
    for i in range(6):
        lo = i * 1.829
        hi = (i + 1) * 1.829
        holes = [(NC12_PORT, 5.991, 0.401, 0.461, False)] if i == 3 else ()
        if i == 3:
            lo = 5.427
        if i == 2:
            hi = 5.427
        pierced_course(
            s, ("tt14-cold", "tt14-bright", "tt14-finish")[i % 3], lo, hi, holes, inner="nc12-inside"
        )
        ring(s, "nc-tack", 4.494, hi, 0.012, 196)
        if i in (0, 3, 5):
            ring(s, "tt14-inner", 4.415, hi, 0.067, 206)
    turn(
        s,
        "tt14-hem",
        [
            (4.467, 0.161),
            (4.403, 0.128),
            (4.336, 0.082),
            (4.334, 0.009),
            (4.572, 0),
            (4.589, 0.021),
            (4.59, 0.063),
            (4.504, 0.11),
            (4.491, 0.152),
        ],
        232,
        smooth=False,
    )
    drum(s, "nc12-inside", 4.483, 0.059, 0.093, 188)
    obj = finish(s, "nc12-barrel", tank)
    smooth_course(obj, s)
    s = skin()
    # A narrow row of welded strips below the port, visible in the close pass.
    for x in (-0.064, 0.064):
        plate(s, "tt14-abraded", 0, 4.499, 3.385, 0.084, 0.813, 0.013, 0.005, x)
        for i in range(9):
            h = 3.018 + 0.09 * i
            bolt(s, "nc-tack", 0, 4.501, h, 0.0125, 0.012, x, n=7)
    for z in (1.829, 2.965, 3.792, 5.427, 7.316, 9.145, 10.974):
        plate(s, "tt14-witness", 0, 4.499, z, 0.053, 0.032, 0.016, 0.005)
        for x in (-0.084, 0.084):
            bolt(s, "nc-tack", 0, 4.491, z - 0.039, 0.012, 0.019, x, n=7)
    for x in (-0.036, 0.036):
        for i in range(7):
            bolt(s, "tt14-witness", 0, 4.494, 6.997 + i * 0.089, 0.011, 0.013, x, n=7)
    plate(s, "tt14-hem", 0, 4.497, 0.207, 0.092, 0.084, 0.023, 0.006)
    drum(s, "nc-worn", 0.024, 0.009, 0.082, 6, (0, -4.546, 0))
    nc_set(s, tank, "nc12-lower-stamps", 108, pi / 108)
    s = skin()
    # Continuous hairline seams of the lower barrel, with broken stitch
    # pairs flanking the joins on alternating courses.
    for j in range(6):
        low, high = j * 1.829, (j + 1) * 1.829
        a = 0.115 if j % 2 else -0.079
        if j == 3:
            a = 0.156
        tube(s, "nc-tack", [radial(a, 4.499, t) for t in (low + 0.025, high - 0.019)], 0.006, 7)
        for i in range(14):
            z = low + 0.075 + 0.127 * i
            for dx in (-0.042, 0.042):
                bolt(s, "tt14-witness", a, 4.49, z, 0.009, 0.014, dx)
    nc_set(s, tank, "nc12-shell-stitches", 8, 0.21)
    s = skin()
    for i in range(57):
        t = tau * i / 57
        a = NC12_PORT + 0.096 * cos(t)
        h = 5.991 + 0.492 * sin(t)
        bolt(s, "nc-tack", a, 4.493, h, 0.014, 0.017, n=6)
    for d in (-1, 1):
        for i in range(7):
            for j in (0, 1):
                a = NC12_PORT + d * (0.138 + 0.019 * j)
                z = 5.513 + 0.173 * i
                plate(s, "tt14-witness", a, 4.503, z, 0.021, 0.047, 0.014, 0.006)
    for z in (5.533, 6.615):
        for x in (-0.579, 0.572):
            a = NC12_PORT + x / 4.5
            bolt(s, "tt14-inner", a, 4.49, z, 0.074, 0.049, n=28)
            bolt(s, "nc-tack", a, 4.537, z, 0.051, 0.02, n=20)
            bolt(s, "nc-strap", a, 4.548, z, 0.024, 0.016, n=10)
    finish(s, "nc12-port", tank)


def nc12_instruments(tank):
    s = skin()
    # Lower rectangular cover and the round boss above it, seen during lifting.
    for a in (-1.817, 1.641):
        plate(s, "tt14-abraded", a, 4.523, 1.232, 1.483, 0.652, 0.146, 0.019)
        plate(s, "tt14-hem", a, 4.593, 1.232, 1.423, 0.596, 0.023, 0.007)
        for x in (-0.646, -0.353, 0.086, 0.621):
            plate(s, "tt14-inner", a, 4.558, 1.602, 0.129, 0.191, 0.087, 0.016, x)
            bolt(s, "tt14-witness", a, 4.594, 1.603, 0.029, 0.032, x)
        bolt(s, "tt14-inner", a, 4.494, 2.437, 0.134, 0.034, 0.514, 34)
        bolt(s, "tt14-hem", a, 4.528, 2.437, 0.109, 0.054, 0.514, 38)
        for i in range(16):
            t = tau * i / 16
            bolt(s, "nc-worn", a, 4.58, 2.437 + 0.087 * sin(t), 0.011, 0.018, 0.514 + 0.087 * cos(t))
        for side in (-1, 1):
            u = a + side * 0.225
            for k in range(11):
                z = 0.752 + 0.406 * k
                plate(s, "tt14-inner", u, 4.497, z, 0.195, 0.128, 0.034, 0.01)
                axle(s, u, 4.544, z, 0.242, 0.021)
        for i in range(3):
            a0 = a - 0.353 + i * 0.048
            pipe(
                s,
                "tt14-hem",
                [
                    radial(a0, 4.501, 1.44),
                    radial(a0, 4.659, 1.689),
                    radial(a0, 4.659, 2.761),
                    radial(a0 - 0.026, 4.601, 3.486),
                    radial(a0 - 0.026, 4.534, 5.738),
                    radial(a0 - 0.066, 4.521, 6.543),
                    radial(a0 - 0.066, 4.481, 9.14),
                ],
                0.019,
                10,
            )
    finish(s, "nc12-lower-instruments", tank)
    s = skin()
    for a in (0, pi):
        for i in range(4):
            z = 14.347 + i * 1.378
            r = nc12_radius(z)
            plate(s, "tt14-abraded", a, r, z, 0.996, 0.583, 0.197, 0.02)
            plate(s, "tt14-inner", a, r + 0.114, z, 0.817, 0.418, 0.064, 0.017)
            for dx in (-0.282, 0.282):
                bolt(s, "nc-tack", a, r + 0.141, z, 0.101, 0.079, dx, 28)
                bolt(s, "nc-edge", a, r + 0.217, z, 0.063, 0.016, dx, 16)
                for dz in (-0.126, 0.126):
                    bolt(s, "tt14-hem", a, r + 0.133, z + dz, 0.031, 0.034, dx)
            ring(s, "nc-tack", r + 0.007, z - 0.359, 0.018, 32, arc=(a - 0.144, a + 0.144))
        for d in (-1, 1):
            u = a + 0.274 * d
            for h in (18.821, 21.363, 23.821):
                r = nc12_radius(h)
                plate(s, "tt14-witness", u, r, h, 0.195, 0.088, 0.116, 0.006)
                for dx in (-0.063, 0.063):
                    bolt(s, "tt14-finish", u, r + 0.048, h, 0.032, 0.029, dx, n=8)
    finish(s, "nc12-hardpoints", tank)


def nc12_equipment(rig):
    s = skin()
    # Pale upright and the narrow backing bar below the near mid-level chord.
    for dx in (-0.326, -0.087):
        brace(s, "nc-zinc", (dx, -4.89, 14.657), (dx, -4.351, 20.366), 0.147, 0.186)
        for j in range(4):
            h = 14.687 + j * 1.381
            r = 4.88 - 0.128 * j
            brace(s, "nc-zinc", (dx, -r, h), (dx, -nc12_radius(h), h - 0.195), 0.093, 0.122)
    p = (0.061, -5.306, 15.139)
    q = (0.061, -4.279, 20.617)
    for key, low, high, r in (
        ("nc-white", 0, 0.376, 0.182),
        ("nc-piston", 0.372, 0.703, 0.138),
        ("nc-white", 0.613, 1, 0.182),
        ("nc-zinc", 0.899, 0.927, 0.201),
        ("nc-zinc", 0.961, 0.994, 0.204),
    ):
        rod(s, key, Vector(p).lerp(Vector(q), low), Vector(p).lerp(Vector(q), high), r, 54)
    for i in range(6):
        h = 0.06 + i * 0.166
        rod(s, "nc-tack", Vector(p).lerp(Vector(q), h), Vector(p).lerp(Vector(q), h + 0.006), 0.187, 46)
    for sign in (-1, 1):
        brace(s, "nc-white", (sign * 0.077, -4.276, 20.614), (sign * 0.077, -3.666, 20.411), 0.059, 0.108)
        brace(s, "nc-edge", (sign * 0.109, -5.303, 15.113), (sign * 0.109, -6.136, 14.735), 0.082, 0.113)
    pipe(
        s,
        "nc-cable",
        [
            (0.097, -5.322, 15.362),
            (-0.226, -5.542, 14.974),
            (-0.231, -6.141, 14.684),
            (-0.152, -5.379, 13.727),
            (-0.599, -5.309, 12.745),
            (-0.703, -5.267, 11.178),
        ],
        0.024,
        11,
    )
    for h, r in ((15.283, 5.279), (17.229, 4.91), (18.541, 4.671), (20.274, 4.351)):
        plate(s, "nc-zinc", 0, r, h, 0.521, 0.122, 0.429, 0.013, 0.061)
        for x in (-0.145, 0.263):
            for t in (-0.031, 0.031):
                bolt(s, "nc-worn", 0, r + 0.207, h + t, 0.016, 0.024, x)
        x = 0.069
        for lo, hi, rad, k in (
            (-0.084, -0.055, 0.196, "nc-tack"),
            (0.056, 0.079, 0.2, "nc-piston"),
            (0.078, 0.091, 0.193, "nc-edge"),
        ):
            rod(s, k, (x, -r + 0.187 * lo, h + lo), (x, -r + 0.187 * hi, h + hi), rad, 44)
    for dx in (-0.293, 0.381):
        pipe(
            s,
            "nc-cable",
            [
                (dx, -5.287, 15.272),
                (dx, -5.541, 15.412),
                (dx, -5.29, 16.713),
                (dx, -4.914, 18.611),
                (dx, -4.614, 20.098),
                (dx, -4.539, 20.329),
                (dx, -4.296, 20.281),
            ],
            0.013,
            9,
        )
        for i in range(5):
            z = 15.452 + 1.186 * i
            r = 5.267 - i * 0.221
            brace(s, "nc-white", (dx * 0.56, -r, z), (dx, -r - 0.255, z), 0.041, 0.019, b=0.006)
    # Small ferrules at the outer pivot, paired retainers and a return hose.
    for dx in (-0.263, 0.263):
        for h, r in ((14.682, 6.164), (18.207, 7.113)):
            for t in (-1, 1):
                bolt(s, "nc-worn", 0, r + 0.186, h + 0.039 * t, 0.023, 0.028, dx, 10)
            plate(s, "nc-zinc", 0, r + 0.174, h, 0.089, 0.175, 0.026, 0.009, dx)
    finish(s, "nc12-ram", rig)
    s = skin()
    for d in (-1, 1):
        a = -pi / 6
        path = []
        for u, h in (
            (0.158, 11.28),
            (0.258, 11.59),
            (0.608, 11.599),
            (0.701, 11.264),
            (0.665, 11.058),
            (0.338, 11.011),
            (0.288, 9.296),
            (0.307, 5.473),
            (0.357, 0.517),
            (0.496, -0.509),
            (0.614, -0.977),
            (0.119, -1.788),
            (-0.115, -2.248),
        ):
            path.append(radial(a, NC_R + u, h, 0.169 * d))
        pipe(s, "nc-cable", path, 0.022, 9)
        for h in (0.723, 2.584, 4.863, 6.738, 8.149, 10.891):
            plate(s, "nc-edge", a, NC_R + 0.217, h, 0.069, 0.04, 0.227, 0.007, d * 0.148)
    for a in (-pi / 6, 7 * pi / 6):
        for i in range(2):
            pipe(
                s,
                "nc-cable",
                [
                    radial(a, 5.931, 26.59),
                    radial(a, 6.429, 26.717, -0.063),
                    radial(a, 6.774, 26.486, -0.142),
                    radial(a, 6.711, 25.939 + i * 0.143, -0.137),
                    radial(a, 6.43, 25.779 + i * 0.175),
                    radial(a, 5.901, 25.789 + i * 0.217),
                ],
                0.019,
                9,
            )
        plate(s, "nc-edge", a, 6.078, 26.709, 0.152, 0.398, 0.196, 0.026)
        brace(s, "nc-edge", radial(a, 5.82, 26.604), radial(a, 6.07, 26.66), 0.1, 0.11)
    finish(s, "nc12-looped-lines", rig)


def first_nose_proof(root):
    tank = node("nc12-hull", root, at=(0, 0, NC12_DECK))
    rig = node("test-stand", root, at=(0, 0, NC12_DECK))
    nc12_skins(tank)
    nc12_cone(tank)
    nc12_instruments(tank)
    nc12_base(rig)
    nc_cage(rig, NC12_BAYS, 1.866)
    nc12_equipment(rig)
