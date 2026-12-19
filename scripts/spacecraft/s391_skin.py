"""Visible covers, lifting links, sensor leads and removable insulation on the ship aft tank."""

finishes.update(
    {
        "s391-ice": ("e7ebef", 0.019, 0.761),
        "s391-rime": ("d4d9e1", 0.042, 0.656),
        "s391-wrap": ("dfe2d9", 0.104, 0.607),
        "s391-clamp": ("313840", 0.652, 0.485),
        "s391-red": ("ad362b", 0.272, 0.459),
        "s391-blue": ("22568b", 0.382, 0.421),
        "s391-joint": ("214173", 0.493, 0.395),
        "s391-spar": ("272d37", 0.633, 0.394),
        "s391-walk": ("68696c", 0.754, 0.477),
    }
)


def s39_top(parent):
    s = skin()
    for z, r, k in (
        (17.962, 4.469, "b18-iris"),
        (16.819, 4.478, "test-alloy"),
        (15.213, 4.475, "b18-milled"),
    ):
        ring(s, k, r, z, 0.018, 228)
    for u in range(144):
        drum(s, "skirt-latch", 0.022, 18.296, 18.333, 6, radial(u * tau / 144, 4.444, 0))
    finish(s, "s391-cap-hem", parent)
    s = skin()
    # Low lifting tabs on six saddles at the upper perimeter.
    for d in (-1, 1):
        q = d * 0.526
        plate(s, "test-weld", 0, 4.436, 18.317, 0.309, 0.053, 0.343, 0.008, q)
        for t in (-1, 1):
            plate(s, "b18-milled", 0, 4.438 + t * 0.093, 18.393, 0.173, 0.154, 0.056, 0.008, q)
        bolt(s, "b18-iris", 0, 4.236, 18.45, 0.048, 0.418, q, 24)
        bolt(s, "b18-hot", 0, 4.647, 18.45, 0.033, 0.032, q, 6)
        brace(s, "b18-side", radial(0, 4.439, 18.41, q), radial(0, 4.427, 18.598, d * 0.192), 0.084, 0.154)
        for t in (-1, 1):
            drum(s, "skirt-latch", 0.025, 18.332, 18.388, 6, (q + t * 0.12, -4.44, 0))
    plate(s, "b18-stamp", 0, 4.427, 18.587, 0.446, 0.083, 0.158, 0.009)
    plate(s, "b18-iris", 0, 4.427, 18.62, 0.129, 0.056, 0.172, 0.008)
    b18_repeat(s, parent, "s391-links", 6, -0.172)
    s = skin()
    # A small vertical head stands proud of the open centre in the transfer photos.
    for k, r, lo, hi in (
        ("b18-stamp", 0.15, 16.719, 16.879),
        ("steel", 0.075, 16.851, 18.713),
        ("b18-pad", 0.118, 18.388, 18.89),
        ("skirt-tube", 0.144, 18.708, 18.806),
        ("b18-side", 0.073, 18.865, 19.015),
        ("tt14-hem", 0.134, 19.011, 19.046),
    ):
        drum(s, k, r, lo, hi, 32, bevel=0.006)
    for j in range(3):
        a = tau * j / 3
        rod(s, "titanium", radial(a, 0.061, 17.868), radial(a, 0.61, 16.755), 0.028)
        pipe(
            s,
            "skirt-tube",
            [
                radial(a, 0.095, 18.489),
                radial(a, 0.19, 18.489),
                radial(a, 0.246, 17.675),
                radial(a, 0.49, 16.73),
            ],
            0.013,
        )
    plate(s, "b18-pad", 0, 0.158, 18.687, 0.151, 0.252, 0.154, 0.01)
    bolt(s, "titanium", 0, 0.228, 18.71, 0.062, 0.077, n=22)
    # The dark head projects to the right of the mast in the transfer shot.
    rod(s, "b18-side", (0, 0, 18.82), (0.303, 0, 18.82), 0.053, 27)
    rod(s, "skirt-tube", (0, 0, 18.592), (0.296, 0, 18.823), 0.031, 14)
    for key, r, z, high in (
        ("titanium", 0.058, 18.76, 19.203),
        ("b18-pad", 0.122, 19.076, 19.423),
        ("s391-clamp", 0.148, 19.396, 19.468),
        ("steel", 0.043, 19.466, 19.536),
    ):
        drum(s, key, r, z, high, 32, (0.307, 0, 0), 0.006)
    plate(s, "b18-side", 0, 0.012, 19.183, 0.198, 0.183, 0.142, 0.008, 0.428)
    bolt(s, "tt14-hem", 0, 0.07, 19.21, 0.052, 0.112, 0.451, 18)
    pipe(
        s,
        "test-black",
        [(0.485, 0, 19.201), (0.567, 0, 19.201), (0.492, 0, 18.573), (0.127, 0, 18.401), (0.067, 0, 18.423)],
        0.018,
        10,
    )
    finish(s, "s391-mast", parent)


def s39_collar(parent, a, h, index):
    s = skin()
    plate(s, "s391-clamp", 0, 4.499, h, 0.741, 0.872, 0.061, 0.027)
    # Stand-off, dark cylindrical cap, rim and a ring of captive fasteners.
    for key, r, d, w in (
        ("b18-stamp", 0.384, 4.522, 0.061),
        ("skirt-latch", 0.339, 4.569, 0.297),
        ("skirt-tube", 0.348, 4.841, 0.039),
        ("s391-clamp", 0.312, 4.874, 0.026),
        ("b18-pad", 0.222, 4.895, 0.009),
    ):
        bolt(s, key, 0, d, h, r, w, n=68)
    for j in range(20):
        t = j * tau / 20
        bolt(s, "b18-side", 0, 4.876, h + 0.328 * sin(t), 0.013, 0.027, 0.328 * cos(t))
    for side in (-1, 1):
        for j in range(6):
            bolt(s, "skirt-stamp", 0, 4.529, h + 0.363 - 0.145 * j, 0.013, 0.015, side * 0.349, 6)
    finish(s, "s391-cover-" + str(index), parent, az=a)


def s39_accessories(parent):
    s39_collar(parent, 0, 3.564, 1)
    s39_collar(parent, pi, 3.564, 2)
    s = skin()
    for a in (0.345, 2.816, 3.487, -0.323):
        for d in (-1, 1):
            z = 4.243 + 0.082 * d
            for key, r, o, L in (
                ("b18-iris", 0.207, 4.479, 0.098),
                ("b18-hot", 0.18, 4.543, 0.082),
                ("s391-red", 0.145, 4.62, 0.053),
            ):
                bolt(s, key, a, o, z, r, L, d * 0.242, 32)
            for j in range(12):
                t = j * tau / 12
                bolt(s, "skirt-stamp", a, 4.61, z + 0.165 * sin(t), 0.011, 0.026, d * 0.242 + 0.165 * cos(t))
    for a, h in (
        (0.813, 11.91),
        (0.816, 10.196),
        (-1.252, 12.165),
        (-1.247, 7.314),
        (1.557, 8.178),
        (2.788, 11.113),
    ):
        plate(s, "b18-weld", a, 4.51, h, 0.179, 0.133, 0.039, 0.007)
        for d in (-1, 1):
            bolt(s, "titanium", a, 4.522, h, 0.024, 0.347, d * 0.048, 12)
        plate(s, "skirt-stamp", a, 4.854, h, 0.178, 0.066, 0.033, 0.004)
    for a in (1.526, -1.602):
        for d in (-1, 1):
            brace(
                s,
                "skirt-tube",
                radial(a, 4.503, 3.868 + d * 0.159, -0.232),
                radial(a, 4.788, 3.868 + d * 0.127, 0.127),
                0.029,
                0.029,
                a,
            )
            brace(
                s,
                "skirt-tube",
                radial(a, 4.503, 3.868 + d * 0.159, 0.22),
                radial(a, 4.788, 3.868 + d * 0.127, 0.127),
                0.029,
                0.029,
                a,
            )
    for k, r, rr, L in (
        ("b18-weld", 0.254, 4.476, 0.093),
        ("test-grey", 0.225, 4.544, 0.068),
        ("b18-pad", 0.208, 4.602, 0.139),
    ):
        bolt(s, k, 2.752, rr, 8.124, r, L, n=48)
    for d in (-1, 1):
        bolt(s, "skirt-stamp", 2.752, 4.712, 8.124 + d * 0.123, 0.027, 0.053)
    finish(s, "s391-flanges", parent)
    for i, a in enumerate((0.323, -1.525, 2.795)):
        s = skin()
        for side in (-1, 1):
            pipe(
                s,
                "b18-iris" if side < 0 else "test-alloy",
                [
                    radial(a, 4.539, z, side * 0.024 + x)
                    for x, z in (
                        (0.15, 6.129),
                        (0, 6.123),
                        (0.001, 7.127),
                        (0.139, 7.331),
                        (0.129, 8.37),
                        (0.014, 8.669),
                        (0.088, 10.641),
                        (0.071, 13.52),
                        (-0.141, 13.713),
                    )
                ],
                0.013,
            )
        for z, dx in (
            (6.46, 0),
            (7.755, 0.129),
            (9.084, 0.029),
            (10.61, 0.09),
            (12.028, 0.078),
            (13.271, 0.071),
        ):
            plate(s, "b18-milled", a, 4.531, z, 0.21, 0.054, 0.073, 0.004, dx)
            for d in (-1, 1):
                bolt(s, "b18-stamp", a, 4.557, z, 0.019, 0.031, dx + d * 0.081)
        finish(s, "s391-lead-" + str(i + 1), parent)
    s = skin()
    for j in range(32):
        a = tau * j / 32
        k = S39_HATCH + 0.346 * cos(a) / 4.5
        bolt(s, "b18-stamp", k, 4.497, 8.268 + 0.337 * sin(a), 0.014, 0.023, n=8)
    finish(s, "s391-hatch-bolts", parent)


def s39_ice(root, adjunct):
    s = skin()

    # A continuous frosted region with slightly ragged freeze fronts.
    def shell(t, a):
        z = 5.81 + 8.586 * t
        dz = 0.023 * cos(39 * a) + 0.011 * sin(123 * a) + 0.009 * cos(19 * a + 4 * t)
        q = 0.011 * sin(19 * a + t * 7.18) + 0.006 * cos(47 * a - 8.411 * t) + 0.0021 * sin(171 * a + 12 * t)
        return radial(a, 4.55 + q - 0.085 * (abs(2 * t - 1) ** 64), z + dz)

    rings = [
        0,
        0.002,
        0.007,
        0.013,
        0.042,
        0.111,
        0.197,
        0.239,
        0.37,
        0.469,
        0.522,
        0.583,
        0.731,
        0.825,
        0.927,
        0.957,
        0.984,
        0.994,
        0.998,
        1,
    ]
    for i in range(len(rings) - 1):
        loft(
            s,
            "s391-rime" if i in (0, 18) else "s391-ice",
            [[shell(t, a) for a in circle(0, tau, 352)[:-1]] for t in rings[i : i + 2]],
        )
    finish(s, "s391-frost", root, (0, 0, S39_BASE))
    s = skin()
    a = S39_HATCH
    # The temporary pale duct in the daylight view is detached with the loading fixture.
    for key, r, o, l in (
        ("s391-rime", 0.371, 4.406, 0.219),
        ("s391-wrap", 0.309, 4.622, 0.137),
        ("titanium", 0.317, 4.735, 0.047),
    ):
        bolt(s, key, a, o, 8.268, r, l, n=48)
    path = [
        radial(a, r, z)
        for r, z in (
            (4.692, 8.268),
            (4.953, 8.268),
            (5.127, 8.136),
            (5.167, 7.881),
            (5.148, 5.73),
            (5.184, 4.314),
            (5.259, 2.077),
            (5.304, 0.493),
        )
    ]
    pipe(s, "s391-wrap", path, 0.262, 40)
    for j in range(64):
        z = 0.561 + 0.114 * j
        r = 5.146 + 0.03 * max(0, 5.73 - z) + 0.009 * max(0, z - 5.73)
        ring(s, "s391-rime", 0.26, 0, 0.009, 39, 6, radial(a, r, z))
    for z, r in ((0.502, 5.302), (1.549, 5.27), (4.302, 5.186), (6.31, 5.15), (7.738, 5.163)):
        drum(s, "b18-milled", 0.283, -0.034, 0.034, 44, radial(a, r, z), 0.005)
        plate(s, "b18-stamp", a, r + 0.279, z, 0.061, 0.091, 0.053, 0.008)
    finish(s, "s391-duct", adjunct)
