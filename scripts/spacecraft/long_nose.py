"""The January 2019 assembly in the SpaceX photograph with the three visible bells."""


# Measured stations from the photograph (left-hand vehicle in the January comparison).
# Cubic interpolation retains the short shoulder at the top of the cylindrical section.
def early_shell(parent):
    s, w = skin(), skin()
    stations = [
        (15.551, 4.5, 0),
        (21.45, 4.5, 0),
        (26.34, 4.452, -0.029),
        (29.19, 4.10, -0.175),
        (33.14, 3.253, -0.283),
        (35.69, 2.353, -0.407),
        (37.28, 1.664, -0.497),
        (38.429, 0.992, -0.771),
        (38.865, 0.531, -1.83),
        (38.979, 0.215, -4.254),
    ]

    def radius(z):
        for (lo, x, dx), (hi, y, dy) in zip(stations, stations[1:]):
            if z <= hi + 0.00001:
                h = hi - lo
                t = (z - lo) / h
                return x + (3 - 2 * t) * t * t * (y - x) + h * t * (1 - t) * ((1 - t) * dx - t * dy)
        return 0

    seams = [
        15.551,
        16.84,
        18.611,
        20.72,
        23.193,
        25.764,
        28.245,
        30.56,
        32.86,
        34.663,
        36.345,
        37.766,
        38.429,
        38.865,
        38.979,
    ]
    for j, (lo, hi) in enumerate(zip(seams, seams[1:])):
        for k in range(16):
            phase = (k + 0.13) * tau / 16

            def sample(u, v):
                a = phase + u * tau / 16
                z = lo + (hi - lo) * v
                ripple = (
                    sin(7 * u + 3.17 * k + 4 * j + 4 * v)
                    + 0.57 * sin(9 * v + 5 * u - j)
                    - 0.45 * cos(7 * v - 12 * u + k)
                )
                dent = 0.0015 if j == 3 or j > 11 else 0.0076
                return radial(a, radius(z) + dent * ripple * sin(u * pi) * sin(v * pi), z)

            sheet = ("rolled-steel", "hopper-steel", "rolled-steel")[(j + k // 5) % 3]
            loft(s, sheet, [[sample(u, v) for u in circle(0, 1, 11)] for v in circle(0, 1, 11)], closed=False)
            if j < 12:
                tube(w, "silver-weld", [sample(0, v) for v in circle(0, 1, 13)], 0.007, 6)
        ring(w, "silver-weld", radius(lo), lo, 0.016 if j == 0 else 0.01, 176, 6)
    turn(s, "rolled-steel", [(0.215, 38.979), (0.123, 38.994), (0, 39)], 192)
    finish(s, "tall-rolled-nose", parent)
    finish(w, "nose-panel-seams", parent)
    s = skin()
    flag(s, -0.059, 4.518, 21.932, 3.568)
    finish(s, "hopper-us-flag", parent)


def skirted_leg(parent, i):
    s = skin()

    def post(z):
        return 10.813 - 0.411 * z

    def section(z, r):
        return [
            radial(0, post(z) + 0.504 * r * cos(a), z, 0.457 * r * sin(a)) for a in circle(0, tau, 64)[:-1]
        ]

    loft(
        s,
        "rolled-steel",
        [section(0, 0.98), section(0.028, 1), section(16.925, 1), section(17.482, 0.74)],
        caps=True,
    )
    for z in (0.075, 3.57, 7.03, 10.413, 13.611):
        loft(s, "silver-weld", [section(z, 1.003), section(z + 0.013, 1.025), section(z + 0.034, 1.006)])

    # The early photograph shows a continuous swept trailing edge right down to the feet.
    def edge(v):
        return (post(0.197 + 16.102 * v), 0.197 + 16.102 * v), (4.366, 4.831 + 11.468 * v)

    def between(t, v, d):
        (r, z), (r1, z1) = edge(v)
        dent = 0.014 * cos(6 * v + 1.43) * sin(t * pi) * sin(v * pi) * sin(7 * t + 37 * v + 2 * i)
        return radial(0, r + (r1 - r) * t, z + (z1 - z) * t, d * (0.267 + 0.11 * t + dent))

    for d in (-1, 1):
        for j in range(9):
            tlist = circle(0, 1, 10)[::d]
            loft(
                s,
                "bare-steel" if j % 3 else "hopper-steel",
                [[between(t, v, d) for t in tlist] for v in circle(j / 9, (j + 1) / 9, 7)],
                closed=False,
            )
            tube(s, "silver-weld", [between(t, j / 9, d) for t in tlist], 0.018, 6)
        for t in (0.252, 0.791):
            tube(s, "silver-weld", [between(t, v, d) for v in circle(0, 1, 57)], 0.011, 6)
    loft(s, "steel", [[between(t, 0, d) for d in (-1, 1)] for t in circle(0, 1, 9)], closed=False)
    rod(s, "film-steel", between(0.025, 0, 0), between(1, 0, 0), 0.16, 24)
    finish(s, "wrapped-leg-" + str(i + 1), parent, origin, pi / 3 + tau * i / 3, articulation="fixed-leg")


def january_hopper(parent):
    base = node("hopper-ground-skirt", parent, (0, 0, 0.524))
    jacket(base)
    hopper_skirt(base, flight=False)
    layout = [(radial(i * tau / 3, 2.017, 3.346), i * tau / 3) for i in range(3)]
    motors(parent, "ground-raptors", layout, raptor(parent))
    s = skin()
    drum(s, "titanium", 1.188, 6.882, 7.121, 88, bevel=0.033)
    drum(s, "engine-alloy", 0.639, 6.849, 7.039, 80, bevel=0.029)
    for j in range(24):
        drum(s, "steel", 0.038, 6.859, 6.903, 8, radial(j * tau / 24, 0.913, 0))
    for p, a in layout:
        at = (p[0], p[1], 0)
        drum(s, "soot", 0.59, 6.213, 7.692, 40, at, 0.08)
        ring(s, "engine-alloy", 0.566, 6.277, 0.074, 44, 8, at)
        for d in (-1, 1):
            rod(
                s,
                "bell-alloy",
                radial(a, 2.048, 6.48, d * 0.487),
                radial(a + d * 0.517, 1.048, 6.929),
                0.115,
                24,
            )
            pipe(
                s,
                "steel",
                [
                    radial(a, 4.38, 6.081, d * 0.37),
                    radial(a, 3.368, 6.132, d * 0.296),
                    radial(a, 2.904, 5.475, d * 0.323),
                    radial(a, 2.08, 5.413, d * 0.226),
                ],
                0.066,
                18,
            )
            rod(
                s,
                "titanium",
                radial(a, 2.067, 6.348, d * 0.448),
                radial(a, 4.125, 6.85, d * 1.194),
                0.096,
                16,
            )
    finish(s, "engine-supports", parent)
    early_shell(parent)
    for i in range(3):
        skirted_leg(parent, i)
