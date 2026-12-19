"""TT20 as seen at Massey's. All dimensions are exterior photo estimates."""

finishes.update(
    {
        "tt20-weave": ("31373b", 0.461, 0.522),
        "tt20-felt": ("252b2d", 0.341, 0.638),
        "tt20-lap": ("23282b", 0.362, 0.446),
        "tt20-cuff": ("3d4246", 0.592, 0.488),
        "tt20-foil": ("e2ded8", 0.867, 0.241),
        "tt20-tape": ("eaeae7", 0.281, 0.424),
        "tt20-dull": ("aaa498", 0.653, 0.358),
        "tt20-clean": ("c2bfb9", 0.853, 0.287),
        "tt20-rust": ("755444", 0.572, 0.626),
        "tt20-line": ("472521", 0.377, 0.536),
        "tt20-ruby": ("942624", 0.393, 0.425),
        "tt20-signal": ("bc8431", 0.249, 0.503),
        "tt20-black": ("13181c", 0.296, 0.656),
        "tt20-seal": ("484444", 0.459, 0.518),
        "tt20-steel": ("979692", 0.817, 0.291),
        "tt20-iron": ("373739", 0.73, 0.402),
        "tt20-primer": ("62707a", 0.477, 0.492),
    }
)
TT20_R = 1.164
TT20_END = 8.342
TT20_BASE = 5.18
TT20_TABLE = TT20_BASE + TT20_END - 2.014


def tt20_rad(a, h):
    # The black wrap isn't smooth steel. Soft longitudinal ridges, small
    # diagonal wrinkles and transverse laps catch different light.
    k = 0.0044 * sin(a * 34 + sin(h * 2.5)) + 0.0035 * sin(19 * a + 2.1 * h)
    m = 0.0031 * sin(73 * a - h * 2 + cos(a * 9 + h * 5)) + 0.0024 * sin(71 * h + 6 * a)
    return TT20_R + k + m + 0.0029 * sin(5 * h + 5 * a) * cos(37 * h - 17 * a)


def tt20_wrap(tank):
    s = skin()
    for i, (lo, hi) in enumerate(
        ((0.318, 1.821), (1.821, 3.111), (3.111, 4.372), (4.372, 5.694), (5.694, 6.769), (6.769, 7.467))
    ):
        rows = []
        for h in circle(lo, hi, round((hi - lo) * 24)):
            u = (h - lo) / (hi - lo)
            inset = 0.017 * max(0, 1 - 17 * min(u, 1 - u)) ** 2
            rows.append([radial(a, tt20_rad(a, h) - inset, h) for a in circle(0, tau, 182)[:-1]])
        loft(s, "tt20-weave" if i in (0, 1, 4, 5) else "tt20-felt", rows)
        if i:
            turn(
                s,
                "tt20-lap",
                [
                    (1.145, lo - 0.037),
                    (1.174, lo - 0.022),
                    (1.176, lo + 0.007),
                    (1.167, lo + 0.026),
                    (1.15, lo + 0.03),
                ],
                168,
            )
            ring(s, "tt20-cuff", 1.172, lo + 0.011, 0.006, 168, 7)
    finish(s, "tt20-insulated-barrel", tank)
    s = skin()
    for a in (0, pi / 2, pi, pi * 1.5):
        rows = []
        for h in circle(0.34, 7.449, 107):
            rows.append(
                [
                    radial(a + t, tt20_rad(a + t, h) + d, h)
                    for t, d in ((-0.021, -0.014), (-0.018, 0.01), (0.012, 0.016), (0.015, -0.017))
                ]
            )
        loft(s, "tt20-lap", rows)
    # Pale rectangular repairs and reinforced pads are asymmetric in the
    # disassembly photograph. Leave the obscured reverse mostly black.
    for j, (a, w, b, t) in enumerate(
        (
            (0.486, 0.903, 2.719, 4.289),
            (1.332, 0.416, 6.183, 6.77),
            (-0.844, 0.329, 3.327, 3.589),
            (-0.117, 0.843, 3.001, 3.548),
            (-0.106, 0.872, 4.777, 5.377),
            (0.917, 0.684, 0.34, 1.762),
            (-0.699, 0.265, 0.346, 1.77),
            (3.375, 0.495, 5.912, 6.381),
        )
    ):
        rows = []
        for z in circle(b, t, 18):
            rows.append(
                [
                    radial(x, tt20_rad(x, z) + (0.034 if j == 3 else 0.018) + 0.002 * sin(x * 44 + 15 * z), z)
                    for x in circle(a - w / 2, a + w / 2, 33)
                ]
            )
        loft(s, "tt20-tape", rows, closed=False)
        for x in (a - w / 2, a + w / 2):
            tube(
                s,
                "tt20-dull",
                [radial(x, tt20_rad(x, z) + (0.024 if j == 3 else 0.01), z) for z in circle(b, t, 18)],
                0.014,
                6,
            )
    # Two inset instrument plates on the camera-facing side.
    for a, z in ((-0.136, 3.302), (-0.145, 5.071)):
        plate(s, "tt20-lap", a, 1.179, z, 0.298, 0.124, 0.082, 0.019)
        for dx in (-0.091, 0.091):
            bolt(s, "tt20-steel", a, 1.214, z, 0.023, 0.018, dx)
        for d in (-1, 1):
            pipe(
                s,
                "nc-strap",
                [
                    radial(a, 1.216, z),
                    radial(a, 1.241, z - 0.017, d * 0.192),
                    radial(a, 1.169, z - 0.055, d * 0.303),
                    radial(a, 1.073, z - 0.154, d * 0.432),
                ],
                0.019,
            )
    finish(s, "tt20-jacket-laps", tank)


def tt20_foot(tank):
    s = skin()
    turn(
        s,
        "tt20-iron",
        [
            (0, 0),
            (0.707, 0),
            (0.736, 0.018),
            (0.986, 0.058),
            (1.033, 0.092),
            (1.033, 0.189),
            (1.106, 0.218),
            (1.162, 0.256),
            (1.174, 0.337),
            (1.139, 0.388),
            (1.106, 0.426),
            (0, 0.426),
        ],
        156,
        smooth=False,
    )
    drum(s, "tt20-black", 0.467, -0.004, 0.039, 112, bevel=0.014)
    drum(s, "tt20-iron", 0.232, -0.017, 0.022, 64, bevel=0.012)
    for z, r, w in (
        (0.003, 0.691, 0.015),
        (0.094, 1.031, 0.019),
        (0.277, 1.17, 0.013),
        (0.331, 1.169, 0.009),
    ):
        ring(s, "tt20-steel", r, z, w, 141, 10)
    for a in circle(0, tau, 48)[:-1]:
        for r, z in ((0.594, -0.012), (0.96, 0.031)):
            drum(s, "tt20-clean", 0.021, z, z + 0.051, 6, radial(a, r, 0))
    finish(s, "tt20-foot-dish", tank)
    s = skin()
    for z in (0.208, 1.748):
        for dz, key in ((0, "tt20-iron"), (-0.053, "tt20-clean"), (0.053, "tt20-clean")):
            ring(s, key, 1.187, z + dz, 0.052 if dz == 0 else 0.019, 160, 9)
    finish(s, "tt20-stays", tank)
    s = skin()
    for z in (0.212, 1.75):
        plate(s, "tt20-iron", 0, 1.206, z, 0.346, 0.182, 0.151, 0.013)
        for side in (-1, 1):
            plate(s, "tt20-dull", 0, 1.272, z, 0.052, 0.161, 0.22, 0.009, side * 0.079)
            bolt(s, "nc-beam", 0, 1.287, z, 0.027, 0.058, side * 0.134)
        axle(s, 0, 1.353, z, 0.316, 0.049, "tt20-steel")
    for d in (-1, 1):
        pipe(
            s,
            "tt20-clean",
            [
                (d * 0.051, -1.313, 0.22),
                (d * 0.051, -1.311, 0.425),
                (d * 0.079, -1.254, 1.202),
                (d * 0.077, -1.266, 1.65),
                (d * 0.064, -1.354, 1.755),
            ],
            0.032,
            24,
        )
        for j in range(5):
            z = 0.381 + 0.266 * j
            y = -1.309 + 0.052 * min(1, j * 0.31)
            box(s, "tt20-steel", (d * (0.054 + j * 0.004), y, z), (0.087, 0.104, 0.033), bevel=0.008)
            bolt(s, "nc-edge", 0, -y + 0.046, z, 0.014, 0.025, d * (0.054 + j * 0.004))
    plate(s, "tt20-iron", 0, 1.227, 0.871, 0.072, 1.313, 0.163, 0.009)
    nc_set(s, tank, "tt20-bottom-clamps", 4, -0.574)


def tt20_shoulder(tank):
    s = skin()
    h = TT20_END
    # A small course of reflective tape is visible under the broad
    # polygonal cap. Vary the ends of individual pieces, not their radii.
    turn(
        s,
        "tt20-dull",
        [
            (1.127, h - 0.947),
            (1.16, h - 0.894),
            (1.16, h - 0.415),
            (1.287, h - 0.384),
            (1.302, h - 0.196),
            (1.283, h - 0.087),
            (0, h - 0.063),
        ],
        161,
    )
    for j in range(46):
        a = tau * j / 46
        rows = []
        for k in range(13):
            row = []
            for t in circle(a + 0.003, a + tau / 46 - 0.003, 9):
                z = h - 0.892 + 0.028 * cos(j * 5.97 + 3 * t) + 0.47 * k / 12
                r = 1.171 + 0.004 * sin(112 * t + 11 * z) + 0.008 * sin(17 * z - 19 * t) * cos(52 * t)
                row.append(radial(t, r, z))
            rows.append(row)
        loft(s, "tt20-foil" if j % 5 else "tt20-clean", rows, closed=False)
    ring(s, "tt20-iron", 1.168, h - 0.875, 0.011, 171, 8)
    turn(
        s,
        "nc-beam",
        [
            (1.202, h - 0.638),
            (1.261, h - 0.633),
            (1.315, h - 0.602),
            (1.329, h - 0.066),
            (1.309, h - 0.025),
            (1.187, h - 0.027),
            (1.202, h - 0.638),
        ],
        156,
        smooth=False,
    )
    # Keep a flat polygonal edge with the slim return below the lip.
    turn(
        s,
        "tt20-iron",
        [(0, h - 0.047), (1.616, h - 0.047), (1.637, h - 0.034), (1.637, h - 0.008), (1.62, h), (0, h)],
        12,
        smooth=False,
    )
    drum(s, "tt20-cuff", 1.313, h - 0.009, h + 0.013, 146, bevel=0.007)
    turn(s, "tt20-lap", [(0.203, h + 0.012), (0.753, h + 0.012), (0.734, h + 0.024), (0.225, h + 0.026)], 108)
    finish(s, "tt20-top-plate", tank)
    s = skin()
    # Webs between the annulus and the twelve corners of the plate.
    for d in (-1, 1):
        x = d * 0.021
        brace(s, "tt20-iron", (x, -1.25, -0.727), (x, -1.589, -0.043), 0.025, 0.068, b=0.004)
        plate(s, "nc-edge", 0, 1.337, -0.347, 0.021, 0.596, 0.058, 0.005, x)
        for z in (-0.17, -0.275, -0.419):
            bolt(s, "tt20-steel", 0, 1.357, z, 0.015, 0.032, x)
    loft(
        s,
        "tt20-iron",
        [
            [
                (x, -r, z)
                for r, z in (
                    (1.25, -0.044),
                    (1.261, -0.709),
                    (1.33, -0.679),
                    (1.587, -0.111),
                    (1.624, -0.041),
                )
            ]
            for x in (-0.016, 0.016)
        ],
        smooth=False,
        caps=True,
    )
    for i in range(5):
        a = tau * i / 60
        p = radial(a, 1.269, 0)
        drum(s, "tt20-iron", 0.031, 0.012, 0.019, 15, p)
        drum(s, "tt20-clean", 0.021, 0.018, 0.039, 6, p, 0.004)
        drum(s, "tt20-steel", 0.013, 0.037, 0.047, 16, p)
    collar = nc_set(s, tank, "tt20-collar-webs", 12)
    collar.location.z = h
    s = skin()
    loft(
        s,
        "tt20-steel",
        [
            [(r * cos(t), y, r * sin(t) + 0.046) for t in circle(0, tau, 33)[:-1]]
            for r, y in (
                (0.041, -1.446),
                (0.081, -1.446),
                (0.086, -1.454),
                (0.086, -1.489),
                (0.08, -1.494),
                (0.04, -1.494),
                (0.036, -1.486),
                (0.036, -1.451),
                (0.041, -1.446),
            )
        ],
    )
    plate(s, "tt20-iron", 0, 1.47, 0.008, 0.2, 0.046, 0.111, 0.008)
    lugs = nc_set(s, tank, "tt20-lifting-tabs", 6, pi / 12)
    lugs.location.z = h
