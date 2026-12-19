"""TT14 in the build yard. No transfer stand, trailing hoses or completed flight hardware."""

finishes.update(
    {
        "stretch-pearl": ("dfdfdb", 0.472, 0.432),
        "stretch-silver": ("d9dada", 0.498, 0.413),
        "tt14-bronze": ("c2a984", 0.688, 0.391),
        "tt14-tape": ("e88236", 0.051, 0.563),
        "tt14-strap": ("9b9081", 0.728, 0.38),
    }
)


def tt14_plumbing(upper):
    # The photographs show a pair of cantilevered supports bracketing a stub.
    # Model the capped condition seen in the high resolution detail shot.
    s = skin()
    a = -pi / 4
    h = 6.4
    for key, rr, depth, w in (
        ("tt14-witness", 4.474, 0.054, 0.166),
        ("tt14-bright", 4.513, 0.073, 0.141),
        ("tt14-bronze", 4.556, 0.155, 0.089),
        ("test-alloy", 4.635, 0.064, 0.111),
    ):
        bolt(s, key, a, rr, h, w, depth, n=48)
    # Rounded closed end with a small retaining lip.
    plug = skin()
    turn(
        plug,
        "tt14-hem",
        [
            (0.096, 0),
            (0.112, 0.024),
            (0.113, 0.123),
            (0.11, 0.157),
            (0.103, 0.166),
            (0.08, 0.176),
            (0.049, 0.181),
            (0, 0.183),
        ],
        64,
    )
    ring(plug, "test-weld", 0.112, 0.131, 0.009, 64)
    cap = finish(plug, "tt14-inlet-cover", upper, radial(a, 4.678, h), a)
    cap.rotation_euler.x = pi / 2

    for d in (-1, 1):
        z = h + 0.188 * d
        plate(s, "tt14-strap", a, 4.497, z, 1.136, 0.042, 0.094, 0.006)
        plate(s, "test-alloy", a, 4.642, z, 1.178, 0.035, 0.094, 0.007)
        for t in (-1, 1):
            plate(s, "tt14-bronze", a, 4.573, z, 0.041, 0.033, 0.268, 0.006, t * 0.551)
            plate(s, "tt14-hem", a, 4.568, z, 0.056, 0.033, 0.281, 0.007, t * 0.305)
            plate(s, "tt14-witness", a, 4.711, z, 0.033, 0.021, 0.009, 0.002, t * 0.548)
            for i in range(3):
                loc = radial(a, 4.65, z, t * (0.331 + i * 0.083))
                drum(s, "tt14-hem", 0.016, -0.052, 0.052, 16, loc, 0.002)
                drum(s, "test-weld", 0.024, 0.021, 0.042, 6, loc, 0.002)
        plate(s, "test-grey", a, 4.568, z, 0.21, 0.044, 0.231, 0.011)
        for t in (-1, 1):
            plate(s, "tt14-bright", a, 4.586, h + 0.129 * d, 0.045, 0.102, 0.154, 0.007, t * 0.061)
    for d in (-1, 1):
        plate(s, "tt14-hem", a + 0.169 * d, 4.511, h, 0.37, 0.074, 0.059, 0.007)
        plate(s, "engine-alloy", a + 0.169 * d, 4.549, h, 0.046, 0.067, 0.026, 0.003, -0.15 * d)
        for j in range(5):
            bolt(s, "test-weld", a + 0.169 * d, 4.536, h, 0.009, 0.023, (j * 0.064 - 0.099) * d)
    finish(s, "tt14-inlet", upper)
    s = skin()
    # Short forward vent seen covered with orange tape above the open oval.
    bolt(s, "test-weld", 0, 4.482, h, 0.181, 0.074, n=56)
    bolt(s, "tt14-bright", 0, 4.555, h, 0.148, 0.043, n=56)
    bolt(s, "tt14-tape", 0, 4.587, h, 0.133, 0.046, n=56)
    for i in range(11):
        dx = (i - 5) * 0.022
        span = 2 * sqrt(0.133**2 - dx**2)
        plate(s, "tt14-tape", 0, 4.634 + 0.002 * (i % 3), h, 0.023, span, 0.013, 0.004, dx)
    for i in range(16):
        t = tau * i / 16
        bolt(s, "tt14-strap", 0, 4.546, h + 0.162 * sin(t), 0.012, 0.022, 0.162 * cos(t), 6)
    for d in (-1, 1):
        plate(s, "tt14-strap", 0, 4.546, h + d * 0.151, 0.116, 0.038, 0.123, 0.003)
    finish(s, "tt14-covered-vent", upper)


def tt14_top_trim(upper):
    s = skin()
    for i in range(6):
        a = i * tau / 6 - 0.211
        for z in (8.582, 8.836):
            plate(s, "stretch-join", a, 4.507, z, 0.063, 0.111, 0.029, 0.006)
            bolt(s, "test-weld", a, 4.518, z, 0.023, 0.031, n=14)
        pipe(
            s,
            "tt14-strap",
            [
                radial(a, 4.524, 8.572),
                radial(a, 4.597, 8.636),
                radial(a, 4.597, 8.772),
                radial(a, 4.524, 8.846),
            ],
            0.022,
            12,
        )
        for h in (8.556, 8.791):
            bolt(s, "stretch-join", a + 0.437, 4.483, h, 0.024, 0.025, n=12)
    for i in range(12):
        a = tau * i / 12 + 0.165
        for j in range(2):
            bolt(s, "test-weld", a, 4.489, 8.952 + 0.064 * j, 0.012, 0.021, n=9)
    finish(s, "tt14-handles", upper)


def test_tank_14(root):
    aft = node("tt14-aft", root)
    upper = node("tt14-forward", root)
    tt14_stock(aft, False)
    tt14_stock(upper, True)
    edome_ribs(aft, "tt14", 0, 2.713, 100, 0.017)
    elliptical_head(aft, "tt14-bottom", 3.024, 2.542, False, 0.319)
    elliptical_head(upper, "tt14-top", 7.586, 2.585, True, 0.322)
    tt14_inside(aft, 3.024, 2.542, False)
    tt14_inside(upper, 7.586, 2.585, True)
    tt14_top_trim(upper)
    tt14_plumbing(upper)
