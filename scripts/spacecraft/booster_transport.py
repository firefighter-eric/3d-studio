"""B23 road cradle seen during the overnight return after Flight 16.

The camera looks along the rails at azimuth 0. A free bore through the
upper ring provides the aft bay's clearance cylinder. Contact shoes use
the same locating radii as our existing twenty-station Pad 2 model.
"""

BTR_ANGLE = tau / 20
BTR_TRACK = 4.025
BTR_TABLE = 5.836
BTR_SHOE = BTR_TABLE + 0.318
BTR_LOADED = BTR_SHOE - 2.838
BTR_OUT = 7.206
BTR_MEMBERS = 5.736

finishes.update(
    {
        "btr-paint": ("2b2b33", 0.418, 0.402),
        "btr-pan": ("3d3c45", 0.401, 0.355),
        "btr-band": ("56565f", 0.642, 0.377),
        "btr-weld": ("868385", 0.72, 0.361),
        "btr-deck": ("9d9c99", 0.701, 0.433),
        "btr-guard": ("d8d6cc", 0.518, 0.35),
        "btr-web": ("41404a", 0.321, 0.477),
        "btr-kick": ("b8b8b1", 0.511, 0.414),
        "btr-flake": ("868078", 0.578, 0.553),
        "btr-load": ("acaaa5", 0.112, 0.793),
        "btr-rock": ("958e87", 0.172, 0.683),
        "btr-text": ("e1e1dd", 0.331, 0.425),
        "btr-bronze": ("8c7255", 0.621, 0.417),
    }
)


def btr_shell(s, key, rin, rout, lo, hi, n=160):
    turn(s, key, [(rin, lo), (rout, lo), (rout, hi), (rin, hi), (rin, lo)], n, smooth=False)


def btr_core(parent):
    s = skin()
    z = BTR_TABLE
    # Built-up box girder with stepped lips, underside radial beams and
    # an open catwalk. No solid plate across the engine bells.
    for r, w, h, t, key in (
        (5.194, 0.081, 1.21, 0, "btr-paint"),
        (6.198, 0.054, 1.217, 0, "btr-pan"),
        (5.176, 1.122, 0.11, -1.136, "btr-paint"),
        (5.153, 1.178, 0.13, 0, "btr-band"),
        (6.306, 0.103, 0.192, -0.065, "btr-paint"),
        (7.153, 0.085, 0.153, -0.051, "btr-kick"),
    ):
        btr_shell(s, key, r, r + w, z + t - h, z + t)
    for r, rise in ((5.185, -0.141), (5.206, -1.164), (6.251, -1.134), (6.252, -0.204)):
        ring(s, "btr-weld", r, z + rise, 0.016, 160, 7)
    for j in range(20):
        a = j * BTR_ANGLE
        plate(s, "btr-paint", a, 5.742, z - 0.647, 1.164, 1.042, 0.987, 0.031)
        for k in (-1, 1):
            plate(s, "btr-web", a, 5.747, z - 0.615, 0.072, 1.098, 1.135, 0.009, 0.701 * k)
            plate(s, "btr-weld", a, 6.269, z - 0.698, 0.04, 0.895, 0.053, 0.006, 0.707 * k)
        for i in range(5):
            u = a + (i - 2) * BTR_ANGLE / 5
            sb_line(
                s, "btr-paint", radial(u, 6.286, z - 0.164), radial(u, 7.187, z - 0.164), 0.069, 0.146, True
            )
        sb_line(s, "btr-web", radial(a, 6.222, z - 0.743), radial(a, 7.113, z - 0.224), 0.112, 0.103)
    # Each individual bar follows the radius so glancing views through
    # the rail see the ballast and crossheads underneath.
    for i in range(16):
        r = 6.407 + 0.0471 * i
        btr_shell(s, "btr-deck", r, r + 0.026, z - 0.089, z - 0.045)
    for j in range(180):
        plate(s, "btr-kick", tau * j / 180, 6.781, z - 0.047, 0.022, 0.027, 0.749)
    btr_shell(s, "btr-kick", 7.182, 7.221, z - 0.041, z + 0.092)
    finish(s, "btr-crown", parent)


def btr_clamp(parent):
    # Twenty fixed travel locks. Do not scale the pins with the ring.
    z = BTR_TABLE
    s = skin()
    box(s, "mt-metal", (0, -4.81, z + 0.092), (0.285, 1.396, 0.157), bevel=0.026)
    for key, depth, width, h, t in (
        ("btr-band", 0.235, 0.148, 0.084, 0.205),
        ("btr-bronze", 0.174, 0.141, 0.052, 0.265),
        ("mt-lip", 0.151, 0.13, 0.034, 0.301),
    ):
        box(s, key, (0, -4.2, z + t), (width, depth, h), bevel=0.008)
    rod(s, "btr-paint", (-0.385, -5.452, z + 0.16), (0.385, -5.452, z + 0.16), 0.136, 28)
    for k in (-1, 1):
        box(s, "btr-band", (k * 0.054, -4.883, z + 0.199), (0.044, 0.941, 0.057), bevel=0.009)
        box(s, "mt-joint", (k * 0.218, -5.654, z + 0.113), (0.128, 0.961, 0.217), bevel=0.035)
        rod(s, "mt-rim", (0.376 * k, -5.452, z + 0.16), (0.393 * k, -5.452, z + 0.16), 0.092, 28)
        rod(s, "mt-flat", (0.393 * k, -5.452, z + 0.16), (0.413 * k, -5.452, z + 0.16), 0.057, 6)
        for j in range(5):
            drum(s, "btr-weld", 0.019, z + 0.199, z + 0.241, 6, (k * 0.218, -5.671 - 0.095 * j, 0))
    box(s, "btr-pan", (0, -5.963, z + 0.154), (0.329, 0.731, 0.275), bevel=0.053)
    for j in range(5):
        box(s, "mt-metal", (0, -5.823 - 0.094 * j, z + 0.296), (0.284, 0.024, 0.02))
    for k in (-1, 1):
        pipe(
            s,
            "mt-hose",
            [
                (k * 0.12, -6.219, z + 0.16),
                (k * 0.413, -6.211, z + 0.097),
                (k * 0.513, -5.819, z + 0.081),
                (k * 0.49, -5.784, z - 0.15),
            ],
            0.021,
        )
    # External hanger and manual pin release below the catwalk.
    box(s, "btr-deck", (0, -6.278, z - 0.608), (0.631, 0.104, 0.646), bevel=0.013)
    box(s, "btr-paint", (0, -6.348, z - 0.69), (0.417, 0.111, 0.391), bevel=0.012)
    rod(s, "mt-metal", (0, -6.319, z - 0.704), (0, -6.478, z - 0.704), 0.126, 28)
    rod(s, "btr-weld", (0, -6.467, z - 0.704), (0, -6.501, z - 0.704), 0.085, 6)
    rod(s, "mt-alloy", (0, -6.482, z - 0.704), (0, -6.496, z - 1.081), 0.037, 12)
    for k in (-1, 1):
        for j in (-1, 1):
            bolt(s, "mt-metal", 0, 6.321, z - 0.608 + j * 0.243, 0.025, 0.033, k * 0.251)
    return finish(s, "btr-lock-01", parent, padTop=BTR_SHOE)


def btr_rails(parent):
    z = BTR_TABLE
    s = skin()
    # Independent guard panels with return ends at each ladder.
    for section in range(8):
        a0 = section * pi / 4 + 0.001
        a1 = (section + 1) * pi / 4 - 0.001
        if not section % 2:
            a0 += 0.055
        else:
            a1 -= 0.055
        for j in range(5):
            a = a0 + j * (a1 - a0) / 4
            plate(s, "btr-guard", a, BTR_OUT, z + 0.501, 0.066, 1.106, 0.052)
            if j in (1, 3):
                plate(s, "btr-guard", a, BTR_OUT, z + 0.5, 0.042, 1.061, 0.042, 0, -0.116)
                for z1 in (0.121, 0.961):
                    plate(s, "btr-deck", a, BTR_OUT, z + z1, 0.174, 0.049, 0.044, 0, -0.058)
            plate(s, "btr-kick", a, BTR_OUT + 0.04, z + 0.097, 0.103, 0.256, 0.051, 0.009)
            for t in (0.049, 0.139):
                bolt(s, "mt-alloy", a, BTR_OUT + 0.061, z + t, 0.021, 0.025)
        for h in (0.48, 1.055):
            tube(s, "btr-guard", [radial(a, BTR_OUT, z + h) for a in circle(a0, a1, 14)], 0.034, 12)
    for j in range(8):
        a = tau * (j + 0.5) / 8
        p = radial(a, 7.121, 0)
        drum(s, "btr-band", 0.056, z - 0.116, z + 1.474, 10, p)
        drum(s, "mt-metal", 0.097, z + 1.377, z + 1.45, 16, p)
        drum(s, "mt-amber", 0.073, z + 1.444, z + 1.619, 16, p, bevel=0.017)
        plate(s, "btr-paint", a, 7.111, z + 1.237, 0.291, 0.215, 0.176, 0.03)
        plate(s, "mt-day", a, 7.21, z + 1.239, 0.226, 0.138, 0.029, 0.012)
        plate(s, "btr-band", a, 7.237, z + 1.329, 0.321, 0.029, 0.25, 0.009)
        pipe(
            s,
            "mt-hose",
            [
                radial(a, 7, z + 1.191),
                radial(a, 6.934, z + 1.088, 0.041),
                radial(a, 7.033, z + 0.161, 0.048),
                radial(a, 6.922, z - 0.075, 0.023),
            ],
            0.013,
        )
    finish(s, "btr-safety-rail", parent)


def btr_post(parent):
    # Four square drop columns with recessed elongated slots, one
    # inspection grille each and a broad head distributing into the crown.
    s = skin()
    a = BTR_MEMBERS
    box(s, "btr-paint", (0, -a, 3.186), (1.869, 1.431, 2.974), bevel=0.058)
    box(s, "btr-band", (0, -a, 1.705), (1.987, 1.528, 0.091), bevel=0.014)
    box(s, "mt-flat", (0, -a, 1.608), (1.883, 1.443, 0.177), bevel=0.018)
    box(s, "btr-paint", (0, -a, 4.581), (2.173, 1.571, 0.211), bevel=0.033)
    for j in (-1, 1):
        x = 0.842 * j
        box(s, "btr-pan", (x, -a, 3.161), (0.093, 1.505, 2.87), bevel=0.013)
        box(s, "btr-web", (0.483 * j, -a - 0.713, 3.213), (0.807, 0.046, 2.681), bevel=0.026)
        rod(s, "btr-band", (0.992 * j, -a + 0.27, 1.694), (0.992 * j, -a + 0.27, 4.494), 0.071, 16)
        for z in (1.826, 2.061, 4.171, 4.389):
            rod(
                s, "mt-metal", (0.992 * j, -a + 0.27, z - 0.033), (0.992 * j, -a + 0.27, z + 0.033), 0.103, 16
            )
        for r in (a + 0.671, a - 0.67):
            for x0 in (0.161, 0.383, 0.605, 0.827):
                drum(s, "btr-weld", 0.034, 1.741, 1.791, 6, (j * x0, -r, 0))
    for x in (-0.45, 0.45):
        box(s, "btr-band", (x, -a - 0.746, 3.196), (0.643, 0.047, 2.471), bevel=0.019)
        box(s, "mt-ink", (x, -a - 0.778, 3.195), (0.555, 0.031, 2.303))
        if x > 0:
            for k in range(21):
                box(s, "btr-pan", (x, -a - 0.809, 2.131 + 0.106 * k), (0.527, 0.053, 0.073), tilt=-0.39)
        else:
            for k in range(2):
                plate(s, "btr-band", 0, a + 0.823, 3.196, 0.039, 2.131, 0.061, 0.008, x + (k - 0.5) * 0.392)
    for j in (-1, 1):
        for k in range(7):
            z = 1.975 + 0.38 * k
            bolt(s, "mt-alloy", 0, a + 0.748, z, 0.021, 0.023, 0.88 * j)
        plate(s, "btr-flake", 0, a + 0.777, 4.448, 0.122, 0.127, 0.034, 0.004, j * 0.51)
    return finish(s, "btr-pier-01", parent)


def btr_hoist(parent):
    # Lightening apertures cut through both skirts. Round-ended opening
    # walls carry their own return edge and a dark inset behind the ladder.
    s = skin()
    r = 6.122
    low = 1.857
    high = 5.638
    for k in (-1, 1):
        x = 0.608 * k
        box(s, "btr-paint", (x, -r, (high + low) / 2), (0.491, 1.227, high - low), bevel=0.023)
        box(
            s, "btr-deck" if k < 0 else "btr-band", (x, -r - 0.617, 3.715), (0.472, 0.061, 3.599), bevel=0.016
        )
        box(s, "btr-band", (k * 0.853, -r - 0.021, 3.722), (0.061, 1.273, 3.698), bevel=0.013)
        for i in range(9):
            bolt(s, "btr-weld", 0, r + 0.658, 2.123 + 0.397 * i, 0.017, 0.024, x)
    box(s, "btr-paint", (0, -r, 2.01), (1.724, 1.207, 0.309), bevel=0.019)
    box(s, "btr-pan", (0, -r, 5.313), (1.704, 1.249, 0.668), bevel=0.018)
    for side, zh in ((-1, 2.598), (1, 4.596)):
        for k in (-1, 1):
            for i in range(10):
                a0 = pi * i / 20
                a1 = pi * (i + 1) / 20
                pts = [
                    (k * 0.368, zh + side * 0.444),
                    (k * 0.368 * cos(a1), zh + side * 0.435 * sin(a1)),
                    (k * 0.368 * cos(a0), zh + side * 0.435 * sin(a0)),
                ]
                if k * side < 0:
                    pts.reverse()
                loft(
                    s,
                    "btr-paint",
                    [[(x, y, z) for x, z in pts] for y in (-r + 0.584, -r - 0.611)],
                    caps=True,
                    smooth=False,
                )
        tube(
            s,
            "btr-band",
            [(0.368 * cos(t), -r - 0.617, zh + side * 0.435 * sin(t)) for t in circle(0, pi, 18)],
            0.027,
            10,
        )
    # Retracted foot and captive levelling pads.
    box(s, "btr-band", (0, -r, 1.811), (1.822, 1.319, 0.113), bevel=0.031)
    for x in (-0.487, 0.487):
        drum(s, "mt-metal", 0.245, 1.709, 1.767, 36, (x, -r, 0))
        drum(s, "btr-paint", 0.321, 1.662, 1.722, 36, (x, -r, 0), bevel=0.012)
    # The lamp-side cover wraps around one cheek. The opposite face is
    # vented. A separate shackle stands proud of the upper inspection panel.
    box(s, "btr-deck", (-0.869, -r, 3.689), (0.043, 1.201, 3.644), bevel=0.013)
    for i in range(26):
        box(s, "btr-paint", (0.607, -r - 0.653, 2.323 + i * 0.118), (0.385, 0.039, 0.074), tilt=0.447)
    for k in (-1, 1):
        plate(s, "btr-guard", 0, r + 0.665, 5.085, 0.411, 0.631, 0.051, 0.013, k * 0.605)
        plate(s, "btr-band", 0, r + 0.709, 4.997, 0.256, 0.436, 0.058, 0.012, k * 0.605)
        bolt(s, "mt-alloy", 0, r + 0.737, 5.047, 0.083, 0.094, k * 0.605, 16)
        rod(s, "btr-weld", (k * 0.605, -r - 0.827, 5.047), (k * 0.605, -r - 0.794, 4.617), 0.027, 10)
    return finish(s, "btr-hoist-01", parent)


def btr_ladder(parent):
    s = skin()
    for q in (-1, 1):
        x = 0.274 * q
        box(s, "btr-guard", (x, -6.985, 3.735), (0.061, 0.094, 4.195), bevel=0.014)
        pipe(
            s,
            "btr-guard",
            [(x, -6.985, 5.687), (x, -6.985, 6.071), (0.401 * q, -7.146, 6.551), (0.416 * q, -7.163, 6.883)],
            0.026,
        )
        for z in (1.991, 3.48, 4.997, 5.627):
            box(s, "btr-pan", (x, -6.849, z), (0.111, 0.337, 0.081), bevel=0.01)
    for j in range(15):
        z = 1.782 + j * 0.273
        rod(s, "btr-deck", (-0.254, -6.985, z), (0.254, -6.985, z), 0.023, 12)
    return finish(s, "btr-ladder-01", parent)


def btr_ballast():
    # Cast plates stacked over the two lines of axles. Leave the narrow
    # separation and lift eyes visible in the straps' side profiles.
    s = skin()
    box(s, "btr-paint", (0, 0, 0.088), (2.346, 1.941, 0.174), bevel=0.024)
    for k in (-1, 1):
        for t in (-1, 1):
            box(s, "btr-web", (k * 0.994, t * 0.894, 0.566), (0.103, 0.09, 1.077))
    for i in range(6):
        z = 0.351 + i * 0.346
        box(s, "btr-rock" if i % 4 == 1 else "btr-load", (0, 0, z), (2.132, 1.617, 0.335), bevel=0.038)
        for a in (0, pi):
            for side in (-1, 1):
                x = 0.783 * side
                plate(s, "btr-flake", a, 0.794, z, 0.141, 0.127, 0.041, 0.007, x)
                bolt(s, "mt-joint", a, 0.811, z, 0.046, 0.017, x, 12)
                plate(s, "mt-flat", a, 0.802, z - 0.123, 0.193, 0.032, 0.02, 0, side * 0.453)
        for k in (-1, 1):
            plate(s, "mt-metal", k * pi / 2, 1.08, z, 0.801, 0.089, 0.039, 0.012)
            for j in range(3):
                bolt(s, "mt-joint", k * pi / 2, 1.1, z, 0.028, 0.012, 0.281 * (j - 1), 10)
    for side in (-1, 1):
        x = side * 0.601
        for k in (-1, 1):
            box(s, "mt-ink", (x, k * 0.866, 1.212), (0.084, 0.034, 2.177))
            box(s, "mt-metal", (x, k * 0.877, 1.623), (0.136, 0.056, 0.24), bevel=0.019)
            pipe(
                s,
                "btr-weld",
                [
                    (x * 0.74, k * 0.468, 2.199),
                    (x * 0.74, k * 0.468, 2.351),
                    (x * 0.44, k * 0.468, 2.351),
                    (x * 0.44, k * 0.468, 2.199),
                ],
                0.028,
            )
        box(s, "mt-ink", (x, 0, 2.295), (0.084, 1.749, 0.027))
    return s


def btr_equipment(root):
    s = skin()
    # Junction boxes and supply reels on the free end of each deck.
    box(s, "btr-band", (0, 0, 0.106), (2.356, 1.283, 0.203), bevel=0.016)
    box(s, "mt-bound", (0, -0.237, 0.728), (2.104, 0.687, 1.063), bevel=0.034)
    for j in (-1, 1):
        x = 0.506 * j
        box(s, "mt-smoke", (x, 0.096, 0.742), (0.993, 0.055, 0.971), bevel=0.013)
        box(s, "mt-flat", (x, 0.123, 0.742), (0.952, 0.051, 0.941), bevel=0.008)
        box(s, "mt-recess", (x * 0.23, 0.154, 0.747), (0.079, 0.034, 0.217))
        for k in range(8):
            box(s, "mt-joint", (x * 1.108, 0.157, 0.431 + 0.071 * k), (0.531, 0.038, 0.034), tilt=0.379)
        box(s, "btr-paint", (x, 0.121, 1.346), (0.657, 0.384, 0.185), bevel=0.027)
        box(s, "mt-day", (x, 0.308, 1.347), (0.551, 0.026, 0.123), bevel=0.012)
    for i in range(4):
        x = -0.453 + 0.302 * i
        pipe(
            s,
            "mt-hose",
            [
                (x, -0.087, 1.127),
                (x, -0.109, 1.552),
                (x, -0.551, 1.599),
                (x, -0.787, 1.731),
                (x, -0.797, 0.79),
            ],
            0.029,
            8,
        )
    for k in range(3):
        x = (k - 1) * 0.618
        for j in (-1, 1):
            rod(s, "mt-alloy", (x + 0.167 * j, 0.423, 0.427), (x + 0.197 * j, 0.423, 0.427), 0.223, 24)
        for i in range(9):
            u = x - 0.163 + i * 0.036
            rod(s, "mt-hose", (u, 0.423, 0.427), (u + 0.034, 0.423, 0.427), 0.189, 24)
    first = finish(s, "btr-services-01", root, (-BTR_TRACK, 7.582, MT_DECK))
    node("btr-services-02", root, (BTR_TRACK, 7.582, MT_DECK), data=first.data)


def booster_transport(root):
    mt_carrier(root, BTR_TRACK)
    transport = node(
        "btr-stand",
        root,
        vehicle="super-heavy-b23",
        vehicleYaw=-3 * BTR_ANGLE,
        loadedBase=BTR_LOADED,
        stations=20,
    )
    btr_core(transport)
    btr_rails(transport)
    shoe = btr_clamp(transport)
    for j in range(1, 20):
        node(f"btr-lock-{j + 1:02d}", transport, az=j * BTR_ANGLE, data=shoe.data, padTop=BTR_SHOE)
    first = btr_post(transport)
    first.rotation_euler.z = pi / 4
    for j in range(1, 4):
        node(f"btr-pier-{j + 1:02d}", transport, az=pi / 4 + j * pi / 2, data=first.data)
    hoist = btr_hoist(transport)
    for j in range(1, 4):
        node(f"btr-hoist-{j + 1:02d}", transport, az=j * pi / 2, data=hoist.data)
    ladder = btr_ladder(transport)
    for j in range(1, 4):
        node(f"btr-ladder-{j + 1:02d}", transport, az=j * pi / 2, data=ladder.data)
    first = finish(btr_ballast(), "btr-counterweight-01", root, (-BTR_TRACK, -7.168, MT_DECK))
    node("btr-counterweight-02", root, (BTR_TRACK, -7.168, MT_DECK), data=first.data)
    btr_equipment(root)
