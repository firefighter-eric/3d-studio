"""Recessed circular fin socket and smaller side fixtures observed on B18.3."""


def b183_cavity(parent):
    s = skin()
    z = 14.778

    def contour(r, w):
        return [radial(w * cos(t) / 4.5, r, z + w * sin(t)) for t in circle(0, tau, 128)[:-1]]

    # The sheet opening is continuous across the rolled joint. The ring
    # follows the curvature of the sheet before transitioning to a round cup.
    loft(
        s,
        "b18-milled",
        [
            contour(r, w)
            for r, w in (
                (4.492, 0.673),
                (4.524, 0.667),
                (4.539, 0.644),
                (4.541, 0.573),
                (4.558, 0.563),
                (4.559, 0.532),
                (4.546, 0.522),
                (4.486, 0.513),
            )
        ],
    )
    loft(
        s,
        "b18-iris",
        [contour(4.488, 0.516), contour(4.447, 0.506), contour(4.398, 0.481), contour(4.087, 0.469)],
    )
    loft(
        s,
        "b18-pad",
        [contour(r, w) for r, w in ((4.447, 0.507), (4.431, 0.487), (4.423, 0.487), (4.407, 0.508))],
    )
    for j in range(48):
        t = tau * j / 48
        a = 0.612 * cos(t) / 4.5
        h = z + 0.612 * sin(t)
        bolt(s, "b18-hot", a, 4.529, h, 0.026, 0.029, n=16)
        bolt(s, "b18-iris", a, 4.553, h, 0.018, 0.023, n=6)
        if j % 3 == 0:
            bolt(s, "b18-doubler", a, 4.566, h, 0.01, 0.014, n=8)
    bolt(s, "b18-oxide", 0, 4.048, z, 0.504, 0.061, n=96)
    bolt(s, "b18-side", 0, 4.102, z, 0.432, 0.044, n=92)
    for d in (-1, 1):
        plate(s, "b18-iris", 0, 4.166, z + d * 0.409, 0.154, 0.139, 0.103, 0.016)
        bolt(s, "b18-milled", 0, 4.203, z + d * 0.401, 0.056, 0.045, n=26)
        bolt(s, "b18-oxide", 0, 4.232, z + d * 0.401, 0.023, 0.021, n=8)
    for x, h in ((0.196, -0.032), (0.043, 0.104), (-0.206, 0.035)):
        bolt(s, "b18-pad", 0, 4.14, z + h, 0.044, 0.053, x, n=20)
        bolt(s, "titanium", 0, 4.182, z + h, 0.027, 0.022, x)
    finish(s, "b183-fin-well", parent)
    s = skin()
    # The weld witness marks rise in discrete columns either side of the hub.
    for d in (-1, 1):
        for i, n in enumerate((19, 19, 17, 14)):
            a = d * (0.713 + i * 0.258) / 4.5
            for j in range(n):
                h = z + 0.089 * (j - (n - 1) / 2)
                plate(s, "b18-hot" if j % 4 else "b18-weld", a, 4.504, h, 0.105, 0.038, 0.014, 0.008)
        for j in range(19):
            plate(s, "b18-stamp", 0.024 * (j - 9), 4.504, z + d * 0.847, 0.038, 0.068, 0.014, 0.006)
    finish(s, "b183-ring-marks", parent)


def b183_outer(parent):
    s = skin()
    a = -pi / 2
    # Side-view evidence only shows the cleats and a smaller upper cap.
    for h in (14.346, 15.083):
        for key, r, d, w, l in (
            ("b18-stamp", 4.519, 0.087, 0.434, 0.683),
            ("b18-side", 4.61, 0.15, 0.357, 0.629),
            ("b18-iris", 4.708, 0.108, 0.337, 0.58),
        ):
            plate(s, key, a, r, h, w, l, d, 0.019)
        for sign in (-1, 1):
            for j in range(5):
                bolt(s, "titanium", a, 4.759, h + (j - 2) * 0.111, 0.021, 0.023, 0.122 * sign)
    for r, w, l, key in (
        (4.489, 0.279, 0.044, "b18-milled"),
        (4.528, 0.22, 0.054, "b18-pad"),
        (4.568, 0.174, 0.037, "b18-iris"),
    ):
        bolt(s, key, a, r, 16.742, w, l, n=44)
    for j in range(16):
        t = tau * j / 16
        bolt(s, "b18-side", a, 4.527, 16.742 + 0.247 * sin(t), 0.018, 0.032, 0.247 * cos(t))
    for deg, h in (
        (-80.55, 14.276),
        (-35.762, 14.973),
        (-36.62, 10.213),
        (-2.52, 10.204),
        (2.524, 10.204),
        (23.199, 9.858),
        (115.505, 10.537),
    ):
        a = deg * pi / 180
        for r, w, l, key in (
            (4.493, 0.124, 0.027, "b18-weld"),
            (4.515, 0.114, 0.029, "b18-milled"),
            (4.54, 0.089, 0.026, "b18-side"),
        ):
            bolt(s, key, a, r, h, w, l, n=32)
        if deg < -30 or deg > 20:
            bolt(s, "b18-safety", a, 4.555, h, 0.071, 0.093, n=22)
        for i in range(6):
            t = tau * i / 6
            bolt(s, "titanium", a, 4.539, h + 0.098 * sin(t), 0.01, 0.017, 0.097 * cos(t))
    for a in (-1.343, -0.591, 0.841):
        for h in (9.43, 10.997, 11.661, 12.993, 14.748):
            plate(s, "b18-weld", a, 4.502, h, 0.103, 0.118, 0.036, 0.014)
            bolt(s, "b18-iris", a, 4.519, h, 0.029, 0.049, n=8)
        key = "b18-safety" if a == -0.591 else "b18-oxide"
        tube(
            s,
            key,
            [
                radial(a + 0.004 * sin(13 * t), 4.531 + 0.018 * sin(24 * t), 9.384 + 5.396 * t)
                for t in circle(0, 1, 139)
            ],
            0.011,
            10,
        )
    for deg, z in ((-75.8, 14.47), (-35.63, 14.97), (-36.55, 10.23)):
        a = deg * pi / 180
        pipe(
            s,
            "b18-iris",
            [
                radial(a, 4.517, z),
                radial(a, 4.632, z - 0.087),
                radial(a + 0.014, 4.608, z - 0.152),
                radial(a + 0.017, 4.531, z - 0.054),
            ],
            0.017,
            9,
        )
    finish(s, "b183-service", parent)
