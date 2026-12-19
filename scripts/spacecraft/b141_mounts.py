"""B14.1 lifting pins, simulated fin bearings and the special mount interface."""

finishes.update(
    {
        "b14-rub": ("dbdad4", 0.793, 0.34),
        "b14-pin": ("858484", 0.847, 0.315),
        "b14-wall": ("c2c3c1", 0.846, 0.268),
        "b14-strip": ("aaa298", 0.817, 0.304),
        "b14-nickel": ("c4beb2", 0.832, 0.217),
        "b14-plug": ("847c74", 0.742, 0.398),
        "b14-grind": ("e3dfd6", 0.671, 0.477),
        "b14-buckle": ("645245", 0.783, 0.44),
    }
)


def b14_lifting(parent):
    group = node("b141-catch-pins", parent)
    s = skin()
    # The B14.1 load points are much shorter than the couplings used by
    # the catch animation. Keep the cylindrical lower contact and its fittings.
    h = 18.115
    for mat, r, w, height, d in (
        ("test-weld", 4.505, 0.402, 0.773, 0.088),
        ("b14-nickel", 4.571, 0.335, 0.691, 0.108),
        ("b14-pin", 4.623, 0.281, 0.523, 0.051),
    ):
        plate(s, mat, 0, r, h + 0.065, w, height, d, 0.023)
    for sign in (-1, 1):
        x = sign * 0.114
        for i in range(6):
            z = h - 0.207 + i * 0.114
            bolt(s, "titanium", 0, 4.624, z, 0.026, 0.039, x, n=16)
            bolt(s, "b14-rub", 0, 4.654, z, 0.017, 0.022, x)
        brace(s, "b14-pin", (x, -4.621, h + 0.275), (sign * 0.071, -4.975, h + 0.065), 0.067, 0.097, b=0.01)
        box(s, "b14-strip", (sign * 0.089, -4.781, h + 0.067), (0.045, 0.328, 0.093), bevel=0.008)
    for r, l, width, key in (
        (4.571, 0.117, 0.167, "test-grey"),
        (4.651, 0.102, 0.144, "engine-alloy"),
        (4.707, 0.356, 0.112, "b14-nickel"),
        (5.03, 0.053, 0.123, "test-weld"),
        (5.067, 0.033, 0.106, "tt14-hem"),
        (5.092, 0.016, 0.065, "titanium"),
    ):
        bolt(s, key, 0, r, h, width, l, n=52)
    for i in range(10):
        t = tau * i / 10
        bolt(s, "engine-alloy", 0, 5.092, h + 0.083 * sin(t), 0.009, 0.017, 0.083 * cos(t))
    box(s, "steel", (0, -4.85, h + 0.192), (0.196, 0.223, 0.192), bevel=0.019)
    plate(s, "b14-rub", 0, 4.971, h + 0.192, 0.135, 0.137, 0.016, 0.007)
    rod(s, "b14-pin", (-0.136, -4.852, h + 0.174), (0.134, -4.852, h + 0.174), 0.029, 20)
    pipe(
        s,
        "engine-alloy",
        [(0.036, -4.532, h + 0.379), (0.012, -4.718, h + 0.434), (-0.075, -4.784, h + 0.247)],
        0.017,
    )
    bolt(s, "oxide", 0, 4.564, h - 0.078, 0.052, 0.116, -0.192, n=28)
    part = finish(s, "b141-pin-1", group)
    linked(part, group, "b141-pin-2").rotation_euler.z = pi


def b14_side_rings(parent):
    group = node("b141-grid-bearings", parent)
    s = skin()
    h = 19.058

    def rim(r, w):
        return [radial(w * cos(t) / 4.5, r, h + w * sin(t)) for t in circle(0, tau, 96)[:-1]]

    loft(
        s,
        "test-grey",
        [
            rim(4.493, 0.618),
            rim(4.532, 0.612),
            rim(4.537, 0.579),
            rim(4.529, 0.562),
            rim(4.376, 0.562),
            rim(4.366, 0.57),
            rim(4.366, 0.611),
            rim(4.472, 0.621),
        ],
    )
    for i in range(28):
        t = tau * i / 28
        bolt(s, "b14-plug", 0.594 * cos(t) / 4.5, 4.533, h + 0.594 * sin(t), 0.015, 0.024, n=10)
    for d in (-1, 1):
        for side in (-1, 1):
            brace(
                s,
                "b14-rub",
                (0.124 * side, -4.536, h + 0.057 * d),
                (0.053 * side, -4.538, h + d * 0.53),
                0.062,
                0.114,
                b=0.01,
            )
        box(s, "test-grey", (0, -4.559, h + 0.524 * d), (0.209, 0.14, 0.104), bevel=0.012)
        axle(s, 0, 4.599, h + 0.551 * d, 0.252, 0.046)
        box(s, "b14-strip", (0, -4.509, h + 0.638 * d), (0.257, 0.109, 0.096), bevel=0.013)
        for k in (-1, 1):
            bolt(s, "engine-alloy", 0, 4.554, h + 0.632 * d, 0.018, 0.038, k * 0.078)
        box(s, "b14-nickel", (0, -4.526, h + 0.204 * d), (0.189, 0.112, 0.049), bevel=0.009)

    def bearing(r, w):
        return [radial(0, r, h + w * sin(t), w * cos(t)) for t in circle(0, tau, 64)[:-1]]

    loft(
        s,
        "b14-wall",
        [
            bearing(r, w)
            for r, w in (
                (4.41, 0.079),
                (4.402, 0.094),
                (4.406, 0.156),
                (4.43, 0.166),
                (4.622, 0.166),
                (4.631, 0.156),
                (4.631, 0.091),
                (4.617, 0.079),
                (4.41, 0.079),
            )
        ],
    )
    loft(s, "b14-plug", [bearing(4.453, 0.077), bearing(4.585, 0.077)])
    for i in range(12):
        t = tau * i / 12
        bolt(s, "b14-strip", 0, 4.622, h + 0.128 * sin(t), 0.012, 0.027, 0.128 * cos(t))
    part = finish(s, "b141-simulator-1", group, az=pi / 6)
    for i, a in enumerate((150, 210, 330)):
        linked(part, group, "b141-simulator-" + str(i + 2)).rotation_euler.z = pi * a / 180


def b14_shoes(parent):
    # The clamp contact ring is part of this tank. There is no engine skirt.
    s = skin()
    turn(
        s,
        "b14-pin",
        [
            (4.211, 0),
            (4.542, 0),
            (4.556, 0.015),
            (4.556, 0.066),
            (4.52, 0.084),
            (4.262, 0.085),
            (4.213, 0.058),
            (4.211, 0),
        ],
        260,
        smooth=False,
    )
    for h in (0.095, 0.487):
        ring(s, "b14-strip", 4.493, h, 0.019, 216)
    finish(s, "b141-pad-flange", parent)
    s = skin()
    group = node("b141-shoes", parent)
    for d in (-1, 1):
        x = 0.195 * d
        plate(s, "titanium", 0, 4.497, 0.303, 0.064, 0.461, 0.111, 0.007, x)
        brace(s, "b14-grind", (x, -4.523, 0.508), (x, -4.608, 0.054), 0.053, 0.056, b=0.005)
        for k in range(4):
            bolt(s, "b14-pin", 0, 4.534, 0.11 + 0.095 * k, 0.016, 0.051, x)
    plate(s, "b14-nickel", 0, 4.491, 0.325, 0.349, 0.403, 0.062, 0.011)
    plate(s, "tt14-abraded", 0, 4.546, 0.054, 0.478, 0.062, 0.202, 0.01)
    for k in range(5):
        x = (k - 2) * 0.081
        drum(s, "b14-strip", 0.017, 0.017, 0.109, 6, (x, -4.594, 0))
    part = finish(s, "b141-shoe-1", group)
    for k in range(1, 20):
        linked(part, group, "b141-shoe-" + str(k + 1)).rotation_euler.z = k * tau / 20
