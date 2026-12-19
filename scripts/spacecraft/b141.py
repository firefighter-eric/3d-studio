"""Eleven-ring Super Heavy B14.1 test article, without tower hardware."""


def b14_bosses(parent, top):
    s = skin()
    if top:
        for j in range(4):
            a = pi / 4 + j * tau / 4
            plate(s, "b14-grind", a, 4.501, 15.647, 0.591, 0.493, 0.032, 0.012)
            for k in range(8):
                t = tau * k / 8
                bolt(s, "b14-strip", a, 4.51, 15.647 + 0.199 * sin(t), 0.016, 0.017, 0.201 * cos(t), n=8)
            bolt(s, "test-weld", a, 4.503, 15.647, 0.158, 0.051, n=40)
            bolt(s, "b14-rub", a, 4.545, 15.647, 0.118, 0.025, n=48)
        turn(
            s,
            "b14-strip",
            [(4.324, 20.045), (4.563, 20.091), (4.554, 20.119), (4.325, 20.119), (4.324, 20.045)],
            240,
            smooth=False,
        )
        for i in range(3):
            a = i * tau / 3
            for d in (-1, 1):
                plate(s, "b14-buckle", a, 4.411, 20.131, 0.981, 0.056, 0.112, 0.009, d * 0.683)
                for x in (0.244, 1.132):
                    plate(s, "engine-alloy", a, 4.411, 20.161, 0.054, 0.1, 0.058, 0.006, d * x)
                plate(s, "test-grey", a, 4.332, 20.059, 0.079, 0.106, 0.147, 0.011, d * 0.542)
        finish(s, "b141-capped-ports", parent)
        return
    for i in range(5):
        a = (11 + i * 18) * pi / 180
        bolt(s, "b14-rub", a, 4.479, 3.036, 0.174, 0.068, n=44)
        bolt(s, "b14-plug", a, 4.537, 3.036, 0.137, 0.04, n=44)
        for j in range(8):
            t = tau * j / 8
            bolt(s, "test-weld", a, 4.543, 3.036 + 0.151 * sin(t), 0.014, 0.019, 0.151 * cos(t))
    a = -pi / 2
    bolt(s, "b14-strip", a, 4.472, 2.937, 0.183, 0.081, n=44)
    pipe(
        s,
        "tt14-hem",
        [
            radial(a, r, z)
            for r, z in ((4.5, 2.937), (4.905, 2.937), (5.014, 2.899), (5.08, 2.791), (5.079, 2.514))
        ],
        0.118,
        32,
    )
    p = radial(a, 5.079, 0)
    drum(s, "titanium", 0.164, 2.503, 2.565, 44, p, 0.008)
    drum(s, "engine-alloy", 0.103, 2.492, 2.51, 40, p)
    ring(s, "steel", 0.121, 2.496, 0.012, 44, 8, p)
    for z in (7.108, 7.245):
        ring(s, "b14-grind", 4.51, z, 0.029, 240)
    for i in range(16):
        a = pi / 16 + i * tau / 16
        plate(s, "b14-nickel", a, 4.523, 5.431, 0.117, 0.186, 0.064, 0.009)
        bolt(s, "b14-buckle", a, 4.55, 5.431, 0.029, 0.026)
    for a in (-111 * pi / 180, 69 * pi / 180):
        for r, w, key, d in (
            (4.469, 0.596, "test-weld", 0.102),
            (4.543, 0.548, "tt14-abraded", 0.069),
            (4.607, 0.442, "b14-plug", 0.017),
            (4.619, 0.407, "b14-rub", 0.021),
        ):
            bolt(s, key, a, r, 6.424, w, d, n=96)
        for j in range(24):
            t = tau * j / 24
            bolt(s, "titanium", a, 4.597, 6.424 + 0.496 * sin(t), 0.019, 0.034, 0.496 * cos(t), n=8)
    finish(s, "b141-drain-and-covers", parent)


def b14_pickups(parent, lo, hi, prefix):
    s = skin()
    for a in (-0.804, 1.06):
        for x in (-0.038, 0.038):
            tube(s, "b14-nickel", [radial(a, 4.541, z, x) for z in (lo, hi)], 0.019, 12)
        for k in range(int((hi - lo) / 0.773)):
            h = lo + 0.061 + 0.773 * k
            plate(s, "b14-plug", a, 4.535, h, 0.151, 0.034, 0.093, 0.005)
            bolt(s, "tt14-abraded", a, 4.572, h, 0.014, 0.023)
    if lo > 12:
        # Tie each lead into its gland. Keep the central bearing bore clear.
        for t, z in ((-0.804, 18.382), (-0.804, 18.466)):
            bolt(s, "b14-strip", t, 4.536, z, 0.043, 0.141, n=28)
        plate(s, "titanium", -0.804, 4.592, 18.415, 0.126, 0.281, 0.144, 0.016)
        plate(s, "b14-rub", -0.804, 4.678, 18.381, 0.098, 0.158, 0.041, 0.009)
        bolt(s, "test-grey", -0.535, 4.604, 19.139, 0.046, 0.096, n=24)
        bolt(s, "b14-strip", -0.543, 4.53, 19.24, 0.044, 0.157, n=24)
        pipe(
            s,
            "titanium",
            [
                radial(a, 4.687, z)
                for a, z in ((-0.804, 18.323), (-0.804, 18.689), (-0.675, 19.116), (-0.535, 19.124))
            ],
            0.026,
        )
        pipe(
            s,
            "test-weld",
            [
                radial(a, 4.674, z)
                for a, z in ((-0.804, 18.444), (-0.776, 18.924), (-0.639, 19.245), (-0.543, 19.225))
            ],
            0.016,
        )
    finish(s, prefix + "-instrument-lines", parent)


def catch_trial(root):
    base = node("b141-lower", root)
    body = node("b141-barrel", root, spreadX=0.0, spreadZ=3.01)
    cap = node("b141-head", root, spreadX=0.0, spreadZ=6.02)
    for parent, prefix, lo, hi in (
        (base, "b141-lower", 0, 4),
        (body, "b141", 4, 8),
        (cap, "b141-head", 8, 11),
    ):
        b14_sheets(parent, lo, hi, prefix)
        b14_pickups(parent, 0.04 + 1.829 * lo, 18.518 if hi == 11 else 1.829 * hi - 0.012, prefix)
    b14_internal(base, "b141-pad", 0.107, 2.433, 96)
    b14_internal(base, "b141-tank", 2.632, 7.275, 74)
    b14_internal(body, "b141", 7.338, 14.608, 74)
    b14_internal(cap, "b141-top", 14.663, 16.023, 74)
    for parent in (base, cap):
        b14_stiffening(parent, parent == cap)
        b14_head(parent, parent == cap)
        b14_bosses(parent, parent == cap)
    b14_shoes(base)
    b14_side_rings(cap)
    b14_lifting(cap)
