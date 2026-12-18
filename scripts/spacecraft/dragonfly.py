"""McGregor hover article and exterior common to the 2015 pad abort study.

The rings are measured along the vertical axis of the *standalone* test body.
The two top closures and the lower interfaces differ between photographs.
"""

from math import atan2

finishes.update(
    {
        "baked-ceramic": ("f6f6f5", 0.077, 0.433),
        "gold-glass": ("ffcb72", 0.252, 0.192),
        "flight-tape": ("dadcd9", 0.127, 0.482),
        "test-belly": ("37343a", 0.173, 0.423),
        "flight-lip": ("343236", 0.271, 0.395),
        "throat": ("15141a", 0.226, 0.526),
        "cool-nickel": ("a2a1a2", 0.728, 0.285),
        "tether-cover": ("edeef2", 0.294, 0.391),
        "jet-bronze": ("d8af75", 0.753, 0.354),
        "test-ink": ("24284a", 0.245, 0.365),
    }
)

BELT = 0.304
BROW = 1.446
AZ_POD = 0.98
FLIGHT_PROFILE = [
    (1.85, BELT),
    (1.846, 0.385),
    (1.835, 0.526),
    (1.808, 0.702),
    (1.767, 0.892),
    (1.716, 1.095),
    (1.661, 1.289),
    (1.61, BROW),
    (1.521, 1.686),
    (1.443, 1.901),
    (1.356, 2.135),
    (1.253, 2.409),
    (1.144, 2.685),
    (1.033, 2.95),
    (0.955, 3.111),
    (0.873, 3.267),
    (0.781, 3.434),
    (0.691, 3.588),
    (0.617, 3.684),
    (0.552, 3.753),
]


def test_skin(a, z, t=0):
    # The top edge of each bay continues into a subtly faceted shoulder.
    r = radius_at(FLIGHT_PROFILE, z)
    delta = abs(abs((a + pi / 2) % pi - pi / 2) - AZ_POD)
    rib = ease((0.379 - delta) / 0.171)
    lift = ease((z - BELT) / 1.137) * ease((3.111 - z) / 1.143)
    return radial(a, r + t + 0.127 * lift * rib, z)


def bay_width(z):
    v = (z - BELT) / (BROW - BELT)
    return 0.367 - 0.174 * v + 0.007 * (1 - v) ** 25 - 0.076 * v**12 - 0.04 * v**56


def flight_skin(body, hover):
    # Real openings: a ring of quads around each light, a second one
    # around each small dark recess, and a separate cut for each large twin bay.
    shell, ports = skin(), skin()

    def wall(a, b, lo, h, u=20, v=14):
        loft(
            shell,
            "baked-ceramic",
            [[test_skin(t, z) for t in circle(a, b, u)] for z in circle(lo, h, v)],
            False,
        )

    def cut(a, b, lo, h, c, z, rx, ry, tilt=0, window=False):
        aperture_cell(shell, ports, a, b, lo, h, c, z, rx, ry, tilt, window, test_skin)

    for i in range(4):
        a = i * pi / 2
        flank = i % 2 == 1
        reach = pi / 2 - AZ_POD if flank else AZ_POD
        limit = reach - bay_width(BROW)
        inner, outer = (0.089, 0.212) if flank else (0.249, 0.572)
        for d in (-1, 1):
            lower, upper = sorted((a + inner * d, a + outer * d))
            cuts = (
                [(BELT, 0.701), (0.701, 1.149), (1.149, BROW)]
                if flank
                else [(BELT, 0.622), (0.622, 0.887), (0.887, 1.135), (1.135, BROW)]
            )
            for lo, h in cuts:
                rows = []
                for z in circle(lo, h, 18):
                    row = [test_skin(a + d * x, z) for x in circle(outer, reach - bay_width(z), 17)]
                    rows.append(row[::d])
                loft(shell, "baked-ceramic", rows, False)
            if flank:
                cut(lower, upper, 0.701, 1.149, a + 0.159 * d, 0.966, 0.052, 0.116, -0.115 * d)
            else:
                cut(lower, upper, 0.622, 0.887, a + 0.478 * d, 0.751, 0.049, 0.113, -0.453 * d)
                cut(lower, upper, 0.887, 1.135, a + 0.449 * d, 0.994, 0.106, 0.049, -0.763 * d)
            for lo, h in [cuts[0], cuts[-1]]:
                wall(lower, upper, lo, h)
        wall(a - inner, a + inner, BELT, BROW, 32, 48)
        for lo, h in ((-reach, -limit), (limit, reach)):
            wall(a + lo, a + h, BROW, 2.458, 12, 26)
        if i == 0:
            for left, right, da in [(-limit, -0.219, -0.444), (-0.219, 0.219, 0), (0.219, limit, 0.444)]:
                cut(a + left, a + right, BROW, 2.458, a + da, 1.932, 0.18, 0.26, window=True)
        elif flank:
            cut(a - limit, a + limit, BROW, 2.458, a, 1.932, 0.169, 0.254, window=True)
        else:
            wall(a - limit, a + limit, BROW, 2.458, 48, 33)
        wall(a - reach, a + reach, 2.458, 3.111, 66, 26)
    turn(shell, "baked-ceramic", FLIGHT_PROFILE[14:], 264)
    finish(shell, "test-sidewall", body)
    if hover:
        # The forward centre insert in the low-angle photograph reflects
        # unevenly, unlike the four uniform amber ellipses alongside it.
        wrap = skin()
        foil_sheet(wrap, "foil-gold", 0.313, 0.449, 0.156, origin, 52, 0.01)
        for x, y, dr in wrap["v"]:
            z = 1.932 + y
            ports["v"].append(test_skin(x / radius_at(FLIGHT_PROFILE, z), z, 0.023 + dr))
        offset = len(ports["v"]) - len(wrap["v"])
        for poly in wrap["f"]:
            face(ports, "foil-gold", [offset + i for i in poly])
        for z, dx in ((1.793, -0.038), (1.836, 0.052), (2.063, -0.028)):
            bolt(ports, "tungsten", 0, radius_at(FLIGHT_PROFILE, z) + 0.007, z, 0.02, 0.038, dx=dx, n=16)
    finish(ports, "flight-ports", body, windows=5, recesses=12)


def twin_mouths(body):
    group = node("escape-pods", body)
    s = skin()

    # Coved back wall. A return of dark metal sits inside the white lip;
    # the separate toroidal mouth rims remain visible from below.
    def bay(x, z, t=0):
        cut = ease((1 - abs(x)) / 0.449) * ease((z - BELT) / 0.739) * ease((BROW - z) / 0.223)
        return test_skin(AZ_POD + bay_width(z) * x, z, t - 0.366 * cut)

    for lo, r, key in [
        (-1, -0.984, "ivory"),
        (-0.984, -0.964, "titanium"),
        (-0.964, -0.884, "flight-lip"),
        (-0.884, -0.831, "test-belly"),
        (-0.831, 0.831, "throat"),
        (0.831, 0.884, "test-belly"),
        (0.884, 0.964, "flight-lip"),
        (0.964, 0.984, "titanium"),
        (0.984, 1, "ivory"),
    ]:
        loft(
            s,
            key,
            [
                [bay(x, z) for x in circle(lo, r, 49 if key == "throat" else 6)]
                for z in circle(BELT, BROW, 72)
            ],
            False,
        )
    for h, k in ((BROW - 0.021, "flight-lip"), (BROW - 0.006, "titanium")):
        tube(s, k, [bay(x, h, 0.002) for x in circle(-1, 1, 28)], 0.011, 9)
    for side in (-1, 1):
        tube(
            s, "engine-alloy", [bay(side * 0.923, z, 0.001) for z in circle(BELT, BROW - 0.024, 54)], 0.005, 9
        )
        for i in range(8):
            h = 0.36 + i * 0.139
            for x in (0.888, 0.716) if i < 3 else (0.888,):
                p = bay(side * x, h)
                a = atan2(p[0], -p[1])
                bolt(s, "latch-alloy", a, sqrt(p[0] ** 2 + p[1] ** 2) - 0.003, h, 0.0075, 0.014, n=9)

        def jet(t, r, d):
            return radial(
                AZ_POD,
                1.57 + 0.457 * d + 0.889 * r * sin(t),
                1.159 - 0.889 * d + 0.457 * r * sin(t),
                side * 0.144 + r * cos(t),
            )

        def loop(r, d):
            return [jet(t, r, d) for t in circle(0, tau, 72)[:-1]]

        for key, section in [
            (
                "flight-lip",
                [(0.069, -0.228), (0.103, -0.154), (0.124, -0.083), (0.135, -0.03), (0.136, -0.016)],
            ),
            (
                "jet-bronze",
                [(0.136, -0.016), (0.138, -0.01), (0.137, -0.002), (0.134, 0.001), (0.128, 0.002)],
            ),
            ("cool-nickel", [(0.128, 0.002), (0.121, 0.002), (0.118, 0), (0.116, -0.005)]),
            ("charred-rim", [(0.116, -0.005), (0.11, -0.024), (0.101, -0.047)]),
            ("carbon", [(0.101, -0.047), (0.082, -0.076), (0.066, -0.114), (0.049, -0.151)]),
        ]:
            loft(s, key, [loop(r, d) for r, d in section])
        loft(s, "shadow", [loop(0.049, -0.151), [jet(0, 0, -0.198)]])
        for j in range(15):
            t = (j + 0.5) * tau / 15
            rod(s, "titanium", jet(t, 0.129, 0.001), jet(t, 0.129, 0.003), 0.0035, 6)
    model = finish(s, "test-pair-1", group, nozzles=2)
    for i, angle in enumerate((pi - 2 * AZ_POD, pi, -2 * AZ_POD)):
        linked(model, group, "test-pair-" + str(i + 2)).rotation_euler.z = angle


def test_underside(body, hover):
    # The dark underside appears shallow and unmarked from a distance.
    s = skin()
    bottom = [
        (0, 0),
        (0.381, 0.009),
        (0.632, 0.023),
        (0.93, 0.051),
        (1.189, 0.081),
        (1.432, 0.122),
        (1.588, 0.155),
        (1.714, 0.191),
        (1.804, 0.231),
        (1.841, 0.263),
        (1.85, 0.287),
        (1.85, BELT),
    ]
    turn(s, "test-belly", bottom, 236)
    ring(s, "seal", 1.846, BELT - 0.004, 0.006, 224)
    ring(s, "flight-lip", 1.688, 0.181, 0.003, 188)
    ring(s, "flight-lip", 0.926, 0.049, 0.002, 152)
    for i in range(16):
        a = tau * i / 16
        tube(s, "flight-lip", [radial(a - 0.015 * r, r, z - 0.0012) for r, z in bottom[2:10]], 0.0018, 6)
    finish(s, "test-shield", body)
    if not hover:
        return
    pads = node("lower-fittings", body)
    for i, a in enumerate((0.595, pi - 0.595, pi + 0.595, -0.595)):
        if i:
            linked(master, pads, "lower-boss-" + str(i + 1)).rotation_euler.z = a
            continue
        s = skin()
        at = (0, -1.465, 0.039)
        drum(s, "carbon", 0.126, 0.031, 0.142, 56, at, 0.014)
        drum(s, "jet-bronze", 0.086, 0.022, 0.1, 48, at, 0.008)
        drum(s, "brass", 0.047, -0.003, 0.044, 52, at, 0.007)
        drum(s, "titanium", 0.033, -0.009, 0.009, 8, at)
        drum(s, "engine-alloy", 0.014, -0.012, 0.005, 18, at)
        for j in range(10):
            x, y, z = radial(tau * j / 10, 0.105, 0)
            drum(s, "brass", 0.006, 0.064, 0.082, 8, (x, at[1] + y, 0))
        master = finish(s, "lower-boss-1", pads, az=a)
    s = skin()
    for a in (-pi / 2, pi / 2):
        for d in (-1, 1):
            for j in range(5):
                z = 0.087 + 0.021 * j
                at = radial(a + d * 0.064, 1.283 + j * 0.092, 0)
                drum(s, "steel", 0.014, z, z + 0.063, 10, at, 0.003)
        plate(s, "ivory", a, 1.818, 0.288, 0.234, 0.062, 0.061, 0.007)
        for off in (-0.081, 0.081):
            bolt(s, "seam", a, 1.846, 0.29, 0.01, 0.008, dx=off, n=8)
    finish(s, "edge-catches", body)


def suspension(body):
    cover = skin()
    # Loose foil wraps a short cap. The hem is irregular where it overlays
    # the composite shoulder. Keep the steel shackle on an independent object.
    rows = []
    for j in range(39):
        t = j / 38
        row = []
        for a in circle(0, tau, 248)[:-1]:
            ripple = 0.59 * sin(a * 12 + 4 * t) + 0.237 * cos(a * 28 - 11 * t) + 0.18 * sin(a * 114 + 30 * t)
            pleat = max(0, sin(a * 19 - 2 * t + 1.8 * sin(7 * a))) ** 6
            r = 0.695 - 0.602 * t + (ripple * 0.023 + 0.026 * pleat) * (1 - t)
            h = 3.664 + 0.24 * (1 - (1 - t) ** 2.546) + 0.043 * ripple * (1 - t) + 0.012 * pleat
            row.append(radial(a, r, h))
        rows.append(row)
    loft(cover, "tether-cover", rows)
    tube(cover, "flight-tape", rows[0] + [rows[0][0]], 0.007, 8)
    loft(cover, "tether-cover", [[radial(tau * i / 248, 0.542, 3.687) for i in range(248)], rows[0]])
    drum(cover, "flight-tape", 0.126, 3.863, 3.907, 64, bevel=0.009)
    finish(cover, "foil-bonnet", body)
    eye = skin()
    drum(eye, "titanium", 0.084, 3.896, 3.921, 48, bevel=0.006)
    for i in range(8):
        drum(eye, "steel", 0.007, 3.912, 3.926, 6, radial(i * tau / 8, 0.069, 0))
    for d in (-1, 1):
        plate(eye, "cool-nickel", 0, 0.025 * d, 3.95, 0.068, 0.071, 0.016, 0.006)
    bolt(eye, "engine-alloy", 0, -0.052, 3.956, 0.018, 0.104, n=32)
    bolt(eye, "steel", 0, -0.053, 3.956, 0.015, 0.111, n=8)
    tube(
        eye,
        "steel",
        [(0.049 * cos(t), 0, 3.956 + 0.049 * sin(t)) for t in circle(0, tau, 48)],
        0.015,
        14,
        False,
    )
    finish(eye, "tether-eye", body)


def test_markings(body, hover):
    ink = skin()
    spacex(ink, 0, 1.508, 2.831, 0.164, False, "navy", "baked-ceramic", "titanium")
    figurehead(ink, 0.938, "test-ink")
    for i, (x, y, z) in enumerate(ink["v"]):
        a = atan2(x, -y)
        px, py, h = test_skin(a, z, sqrt(x * x + y * y) - 1.5)
        ink["v"][i] = (px, py, h)
    finish(ink, "test-insignia", body)
    s = skin()
    ring(s, "flight-tape", 0.956, 3.111, 0.006, 196)
    ring(s, "ivory", 0.941, 3.139, 0.003, 184)
    for i in range(4):
        c = i * pi / 2
        angles = (0.279,) if i % 2 else (0.622, 0.247)
        for d in (-1, 1):
            for da in angles:
                a = c + d * da
                lower = 1.468 if da > 0.26 else 0.366
                tube(s, "flight-tape", [test_skin(a, z, 0.001) for z in circle(lower, 3.1, 51)], 0.0025, 7)
                for z in (1.603, 1.91, 2.274, 2.553, 2.981):
                    x, y, _ = test_skin(a, z)
                    bolt(s, "ivory", a, sqrt(x * x + y * y) - 0.004, z, 0.006, 0.01, n=9)
        for z in (1.478, 2.439):
            limit = 0.274 if i % 2 else 0.622
            tube(
                s,
                "flight-tape",
                [test_skin(t, z, 0.001) for t in circle(c - limit, c + limit, 37)],
                0.0024,
                6,
            )
        if not i % 2:
            for d in (-1, 1):
                a = c + d * 0.566
                wrap_patch(s, "ivory", FLIGHT_PROFILE, a, 0.984, 0.092, 0.213, 0.043, 0.011, n=9)
                wrap_patch(s, "engine-alloy", FLIGHT_PROFILE, a, 0.984, 0.069, 0.184, 0.034, 0.015, n=9)
                wrap_patch(s, "test-belly", FLIGHT_PROFILE, a, 0.984, 0.054, 0.168, 0.027, 0.018, n=9)
                for h in (0.548, 1.125):
                    a = c + d * 0.506
                    r = radius_at(FLIGHT_PROFILE, h)
                    plate(s, "flight-tape", a, r + 0.011, h, 0.106, 0.064, 0.067, 0.015)
                    bolt(s, "cool-nickel", a, r + 0.041, h, 0.013, 0.01, n=9)
        for a, z in ((c, 2.741), (c + 0.512, 3.31)):
            if (i == 0 and a == 0) or (i == 1 and a > c):
                continue
            for k, w, depth in [
                ("ivory", 0.07, 0.009),
                ("latch-alloy", 0.054, 0.014),
                ("tungsten", 0.046, 0.017),
                ("throat", 0.039, 0.018),
            ]:
                wrap_patch(s, k, FLIGHT_PROFILE, a, z, w * 1.71, w * 2, w * 0.808, depth, n=8)
            a -= 0.114
            r = radius_at(FLIGHT_PROFILE, z + 0.108)
            bolt(s, "flight-tape", a, r - 0.036, z + 0.108, 0.046, 0.076, n=22)
            bolt(s, "ivory", a, r + 0.038, z + 0.108, 0.032, 0.024, n=24)
            bolt(s, "engine-alloy", a, r + 0.06, z + 0.108, 0.019, 0.005, n=20)
    for a in (-pi / 2, pi / 2):
        capsule_lid(s, FLIGHT_PROFILE, a, 0.528, 0.292, 0.267, 0.035, "flight-tape", "baked-ceramic")
        capsule_lid(s, FLIGHT_PROFILE, a - 0.308, 2.636, 0.226, 0.186, 0.035, "flight-tape", "baked-ceramic")
    # Covers and metrology fittings on the face visible from the crane side.
    for a in (-0.324, 0.324) if hover else ():
        capsule_lid(s, FLIGHT_PROFILE, a, 0.482, 0.211, 0.248, 0.041, "flight-tape", "baked-ceramic")
        for i in range(2):
            for j in range(3):
                h = 0.408 + j * 0.066
                phi = a + 0.036 * (2 * i - 1)
                bolt(s, "latch-alloy", phi, radius_at(FLIGHT_PROFILE, h) + 0.003, h, 0.018, 0.027, n=17)
    if hover:
        for d in (-1, 1):
            z = 1.934 + 0.401 * d
            bolt(s, "jet-bronze", 0, radius_at(FLIGHT_PROFILE, z) - 0.011, z, 0.06, 0.043, n=25)
            bolt(s, "seal", 0, radius_at(FLIGHT_PROFILE, z) + 0.029, z, 0.034, 0.007, n=22)
    finish(s, "film-and-sensors", body)


def test_article(root, lift, hover):
    body = node("test-capsule", root, (0, 0, lift))
    # Match the height from the shield edge to the shoulder in the two hover views.
    body.scale.z = 1.08 if hover else 1.0
    flight_skin(body, hover)
    test_markings(body, hover)
    twin_mouths(body)
    test_underside(body, hover)
    return body


def hover_test(root):
    body = test_article(root, 0, True)
    suspension(body)
