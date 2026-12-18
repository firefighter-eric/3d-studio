"""September 2020, the tall stainless SN7.1 pressure article on the transfer frame."""

finishes.update(
    {
        "worked-steel": ("c3c1ba", 0.766, 0.319),
        "lap-edge": ("88827c", 0.777, 0.361),
        "tack-heat": ("67574a", 0.631, 0.483),
        "mask": ("f25371", 0.031, 0.495),
        "sn71-alloy": ("b8b7b3", 0.639, 0.413),
        "armoured": ("292725", 0.334, 0.48),
    }
)


def stitched_plate(s, a, z, w, h, n, dx=0):
    plate(s, "worked-steel", a, 4.501, z, w, h, 0.076, 0.013, dx)
    for d in (-1, 1):
        x = dx + d * w * 0.485
        for i in range(n):
            v = z - h * 0.452 + h * 0.904 * i / (n - 1)
            for key, r, b in (("tack-heat", 4.535, 0.017), ("test-weld", 4.547, 0.011)):
                rod(s, key, radial(a, r, v, x - 0.034), radial(a, r, v + 0.006 * cos(i), x + 0.03), b, 9)
        for i in (-1, 1):
            bolt(s, "test-shade", a, 4.523, z + h * 0.468 * i, 0.015, 0.034, x * 0.82)


def sn71_service(body):
    s = skin()
    # The close view shows a small downturned fitting, index plate and bolted cover.
    a = 0.382
    z = 14.601
    stitched_plate(s, a, z, 0.481, 0.473, 9)
    for key, r, h, b in (
        ("lap-edge", 4.514, 0.108, 0.191),
        ("armoured", 4.611, 0.082, 0.169),
        ("test-weld", 4.687, 0.019, 0.192),
        ("titanium", 4.7, 0.035, 0.181),
    ):
        bolt(s, key, a, r, z, b, h, n=72)
    for j in range(8):
        t = tau * j / 8
        x = 0.149 * cos(t)
        y = z + 0.149 * sin(t)
        bolt(s, "seal", a, 4.73, y, 0.018, 0.014, x, n=14)
        bolt(s, "steel", a, 4.741, y, 0.012, 0.016, x)
    plate(s, "ivory", a, 4.738, z - 0.039, 0.074, 0.046, 0.007, 0.002)
    for j in range(3):
        plate(s, "titanium", a, 4.742, z - 0.05 + 0.012 * j, 0.051 - 0.006 * j, 0.004, 0.002)
    a = 0.138
    stitched_plate(s, a, 14.716, 0.297, 0.357, 6)
    pipe(
        s,
        "sn71-alloy",
        [radial(a, 4.522, 14.82), radial(a, 4.673, 14.82), radial(a, 4.762, 14.784), radial(a, 4.762, 14.33)],
        0.039,
        24,
    )
    for key, r, lo, hi in (
        ("steel", 0.067, 14.533, 14.817),
        ("titanium", 0.046, 14.407, 14.549),
        ("tack-heat", 0.054, 14.341, 14.512),
        ("test-alloy", 0.061, 14.329, 14.389),
    ):
        drum(s, key, r, lo, hi, 26, radial(a, 4.762, 0), 0.005)
    for h in (14.371, 14.539, 14.771):
        ring(s, "test-weld", 0.062, h, 0.009, 24, 8, radial(a, 4.762, 0))
    bolt(s, "seal", a, 4.806, 14.718, 0.027, 0.072, n=16)
    bolt(s, "red", a, 4.863, 14.718, 0.025, 0.028, n=18)
    plate(s, "red", a, 4.884, 14.717, 0.085, 0.017, 0.012, 0.003, -0.032)
    for j in range(4):
        dx = 0.056 - 0.012 * j
        bolt(s, "tack-heat", 0.265, 4.495, 14.596 + 0.061 * j, 0.024, 0.038, dx, n=18)
        bolt(s, "test-shade", 0.265, 4.523, 14.596 + 0.061 * j, 0.014, 0.045, dx, n=10)
    plate(s, "titanium", 0.265, 4.527, 14.549, 0.311, 0.071, 0.077, 0.008)
    plate(s, "enamel", 0.265, 4.566, 14.549, 0.28, 0.046, 0.005)
    for j in range(9):
        plate(s, "titanium", 0.265, 4.57, 14.549, 0.012, 0.019, 0.004, 0, 0.028 * (j - 4))
    for h in (13.722, 13.929, 14.06):
        plate(s, "tack-heat", a, 4.506, h, 0.034, 0.073, 0.029, 0.012)
    brace(s, "mask", radial(a, 4.531, 13.89, -0.044), radial(a, 4.532, 13.775, 0.067), 0.043, 0.006, a, 0.002)
    for i in range(27):
        b = -0.273 + i * 0.03
        for j in range(3):
            if (i * 7 + j * 3) % 5:
                bolt(
                    s,
                    "test-tack",
                    b,
                    4.484,
                    14.143 - 0.105 * j + 0.013 * cos(i),
                    0.011,
                    0.039,
                    0.029 * cos(i * j),
                )
        plate(s, "test-tack", b, 4.504, 14.994, 0.005, 0.042 if i % 5 else 0.086, 0.023)
    for d in (-1, 1):
        for j in range(15):
            v = 14.139 - 0.072 * j
            x = 0.059 * d
            rod(s, "tack-heat", radial(-0.11, 4.508, v, x - 0.029), radial(-0.11, 4.508, v, x + 0.034), 0.017)
            rod(s, "test-weld", radial(-0.11, 4.521, v, x - 0.022), radial(-0.11, 4.521, v, x + 0.028), 0.012)
    finish(s, "sample-panel", body)


def sn71_mounts(body):
    s = skin()
    for i in range(6):
        a = -0.406 + tau * i / 6
        for key, r, w, h in (
            ("worked-steel", 4.479, 0.683, 0.414),
            ("titanium", 4.525, 0.61, 0.367),
            ("heat", 4.569, 0.493, 0.293),
        ):
            rows = []
            for u in (1, 0.98, 0.926):
                rows.append(
                    [
                        radial(a, r + (1 - u) * 0.716, 15.789 - v * h * u, x * w * u)
                        for x, v in [
                            (-0.5, 0.071),
                            (-0.444, 0),
                            (0.444, 0),
                            (0.5, 0.071),
                            (0.081, 0.987),
                            (0, 1),
                            (-0.081, 0.987),
                        ]
                    ]
                )
            loft(s, key, rows, caps=True)
        for d in (-1, 1):
            bolt(s, "tack-heat", a, 4.611, 15.74, 0.029, 0.051, 0.174 * d)
        if not i:
            pipe(
                s,
                "oxide",
                [
                    radial(a, 4.622, 15.761),
                    radial(a, 4.713, 15.509),
                    radial(a, 4.562, 14.421),
                    radial(a, 4.563, 13.726, -0.071),
                ],
                0.017,
            )
    finish(s, "triangular-pads", body)
    shoes = node("sn71-shoes", body)
    s = skin()
    plate(s, "sn71-alloy", 0, 4.417, 4.918, 0.843, 0.225, 0.663, 0.028)
    plate(s, "test-shade", 0, 4.306, 4.796, 1.012, 0.114, 0.721, 0.022)
    plate(s, "test-grey", 0, 4.596, 4.721, 0.529, 0.303, 0.363, 0.019)
    for j in (-2, -1, 0, 1, 2):
        dx = 0.146 * j
        h = 6.104 - 0.128 * abs(j)
        brace(s, "test-weld", radial(0, 4.524, 4.966, dx), radial(0, 4.478, h, dx), 0.04, 0.095, 0, 0.006)
        brace(
            s, "test-alloy", radial(0, 4.668, 4.998, dx), radial(0, 4.535, 5.443, dx), 0.043, 0.072, 0, 0.009
        )
        for i in range(5):
            bolt(s, "titanium", 0, 4.502, 5.329 + 0.061 * i, 0.015, 0.047, dx)
    for k in range(3):
        for j in range(4):
            x = (j - 1.5) * 0.11
            bolt(s, "test-shade", 0, 4.757, 4.638 + 0.084 * k, 0.031, 0.047, x, n=14)
            bolt(s, "steel", 0, 4.796, 4.638 + 0.084 * k, 0.022, 0.039, x, n=6)
    shoe = finish(s, "sn71-saddle-1", shoes, az=-0.412)
    for i in range(1, 6):
        linked(shoe, shoes, "sn71-saddle-" + str(i + 1)).rotation_euler.z = -0.412 + i * tau / 6


def sn71_cap(body):
    s = skin()
    profile = [
        (4.493, 15.858),
        (4.271, 15.903),
        (3.709, 16.532),
        (3.412, 16.742),
        (3.08, 16.851),
        (1.793, 17.953),
        (1.547, 18.079),
        (1.039, 18.272),
        (0.47, 18.389),
        (0, 18.428),
    ]
    for i, (count, row) in enumerate(((24, profile[:5]), (8, profile[4:7]), (12, profile[6:]))):
        for j in range(count):
            a = (j + 0.5) * tau / count + 0.038
            turn(
                s,
                "lap-edge" if i == 2 else "sn71-alloy" if j % 4 else "test-alloy",
                row,
                192 // count,
                arc=(a, a + tau / count),
            )
            tube(s, "test-weld", [radial(a, r + 0.008, z + 0.008) for r, z in row if r > 0.1], 0.012)
    for r, z in profile[4:7]:
        ring(s, "test-weld", r, z, 0.022, 192)
    turn(s, "tack-heat", [(1.797, 17.963), (1.573, 18.078), (1.499, 18.11)], 192)
    # Paired rows of canted support plates beside the black lead.
    for d in (-1, 1):
        for j in range(6):
            r = 2.949 - 0.205 * j
            z = 16.965 + 0.175 * j
            a = d * 0.197
            brace(
                s,
                "steel",
                radial(a, r, z - 0.014),
                radial(a, r + 0.204, z + 0.285, d * 0.192),
                0.095,
                0.037,
                a,
                0.005,
            )
            bolt(s, "titanium", a, r - 0.009, z, 0.036, 0.093, n=12)
    for i, offset in enumerate((-0.052, 0, 0.067)):
        x = offset - 0.136
        tube(
            s,
            ["armoured", "seal", "test-alloy"][i],
            [
                (x * 0.3, -0.046, 18.559),
                (x, -0.149, 18.594),
                (x, -0.906, 18.36),
                (x, -1.599, 18.142),
                (x, -2.983, 16.994),
                (x, -3.486, 16.769),
                (x, -3.836, 16.501),
                (x, -4.353, 15.971),
                (x, -4.57, 15.804),
                (x, -4.579, 6.233),
                (x, -4.546, 5.998),
                (x, -4.471, 5.958),
            ],
            0.027 if i == 1 else 0.019,
        )
    for j in range(12):
        plate(s, "test-shade", 0, 4.533, 6.027 + 0.864 * j, 0.221, 0.03, 0.163, 0.009, -0.136)
    pipe(
        s,
        "armoured",
        [
            (-0.188, -1.941, 17.858),
            (-0.241, -2.303, 17.637),
            (-0.349, -2.871, 17.178),
            (-0.424, -3.085, 16.995),
            (-0.692, -3.304, 16.917),
            (-0.839, -3.448, 16.85),
            (-0.757, -3.624, 16.711),
            (-0.46, -3.661, 16.713),
            (-0.191, -3.382, 16.921),
            (-0.182, -2.933, 17.146),
            (-0.137, -2.678, 17.247),
        ],
        0.013,
    )
    for h in (17.192, 17.773):
        y = -3.08 + (h - 16.851) * 1.17
        plate(s, "test-weld", 0, -y + 0.05, h, 0.211, 0.036, 0.178, 0.006, -0.126)
    finish(s, "sn71-dome", body)


def sn71_head(body):
    s = skin()
    drum(s, "sn71-alloy", 0.105, 18.342, 19.092, 38, bevel=0.013)
    for z in (18.465, 18.735, 18.987):
        drum(s, "test-weld", 0.171, z - 0.029, z + 0.026, 32, bevel=0.006)
        for j in range(10):
            drum(s, "steel", 0.017, z + 0.017, z + 0.042, 6, radial(j * tau / 10, 0.139, 0))
    for d in (-1, 1):
        at = (0.338 * d, 0.058 * d, 0)
        pipe(
            s,
            "sn71-alloy",
            [
                (0, 0, 18.954),
                (0.287 * d, 0.053 * d, 18.954),
                (0.338 * d, 0.058 * d, 19.082),
                (0.338 * d, 0.058 * d, 19.811),
            ],
            0.039,
            22,
        )
        for key, r, z, w in (
            ("lap-edge", 0.101, 19.447, 0.249),
            ("test-shade", 0.079, 19.712, 0.128),
            ("test-grey", 0.106, 19.808, 0.032),
        ):
            drum(s, key, r, z, z + w, 36, at, 0.009)
        for key, y, r, h in (
            ("navy", 0.031, 0.13, 0.131),
            ("test-blue", 0.118, 0.157, 0.118),
            ("armoured", 0.227, 0.143, 0.022),
            ("test-blue", 0.244, 0.089, 0.101),
        ):
            bolt(s, key, 0, y - 0.058 * d, 19.56, r, h, 0.338 * d, n=38)
        for j in range(8):
            a = tau * j / 8
            bolt(
                s,
                "test-alloy",
                0,
                0.228 - 0.058 * d,
                19.56 + 0.117 * sin(a),
                0.013,
                0.036,
                0.338 * d + 0.117 * cos(a),
            )
        for j in (-1, 1):
            rod(
                s,
                "test-weld",
                (0.338 * d, 0.058 * d, 19.766),
                radial(d * pi / 2, 3.198, 16.747, 0.803 * j),
                0.009,
                8,
            )
        rod(s, "test-shade", (0.338 * d, 0.058 * d, 19.578), (0.029 * d, 0.011, 18.549), 0.018)
        rod(s, "test-grey", (0.063 * d, 0, 18.881), (0.61 * d, 0, 18.881), 0.058, 20)
        rod(s, "titanium", (0.448 * d, 0, 18.881), (0.517 * d, 0, 18.881), 0.092, 24)
    a = 2.956
    at = radial(a, 3.579, 0)
    drum(s, "sn71-alloy", 0.118, 16.357, 17.732, 36, at, 0.017)
    for z in (16.514, 17.611):
        drum(s, "test-weld", 0.146, z - 0.033, z + 0.038, 32, at, 0.008)
    bolt(s, "titanium", a, 3.534, 17.798, 0.103, 0.151, n=32)
    pipe(s, "armoured", [(0.338, 0.056, 19.529), radial(a, 1.643, 18.289), radial(a, 3.579, 17.788)], 0.014)
    finish(s, "twin-valves", body, actuators=2)


def sn71_floor(tank):
    s = skin()
    # A conservative view beneath the skirt. No engines or test pad hardware.
    turn(
        s,
        "sn71-alloy",
        [
            (0, 7.426),
            (1.969, 7.674),
            (3.237, 8.13),
            (4.432, 8.814),
            (4.434, 4.906),
            (4.463, 4.882),
            (4.498, 4.86),
        ],
        192,
    )
    ring(s, "steel", 4.474, 4.874, 0.032, 192)
    for r in (1.374, 2.017):
        ring(s, "titanium", r, 7.398 + 0.241 * (r - 1.374), 0.061, 128)
    drum(s, "lap-edge", 1.524, 7.28, 7.839, 114, bevel=0.039)
    drum(s, "sn71-alloy", 1.248, 7.24, 7.281, 96, bevel=0.008)
    for i in range(48):
        a = tau * i / 48
        plate(s, "test-weld", a, 4.349, 6.696, 0.053, 3.623, 0.194, 0.007)
        plate(s, "titanium", a, 4.25, 6.664, 0.142, 3.584, 0.034, 0.007)
        if i % 2 == 0:
            brace(s, "sn71-alloy", radial(a, 1.446, 7.37), radial(a, 4.286, 8.611), 0.053, 0.083, a, 0.009)
        drum(s, "titanium", 0.039, 7.247, 7.296, 6, radial(a, 1.398, 0))
    for z in (5.043, 6.942, 8.348):
        ring(s, "steel", 4.309, z, 0.089, 156)
    finish(s, "sn71-base", tank)


def seven_one(root):
    stand = proof_frame(root, 0.039, False)
    s = skin()
    turn(
        s,
        "test-black",
        [(4.22, 4.334), (4.342, 4.38), (4.342, 4.768), (4.032, 4.768), (4.032, 4.356), (4.22, 4.334)],
        162,
    )
    for i in range(36):
        a = tau * i / 36
        plate(s, "stand-edge", a, 4.424, 4.534, 0.071, 0.32, 0.22, 0.011)
        bolt(s, "titanium", a, 4.503, 4.576, 0.037, 0.046)
    finish(s, "sn71-spacer-ring", stand)
    body = node("sn71-tank", root)
    proof_wall(
        body,
        "sn71",
        [4.86, 6.685, 8.51, 10.335, 11.631, 12.169, 14.228, 15.079, 15.86],
        [-1.678, 2.411, 0.921, -0.326, -0.727, -0.141, 2.848, 1.31],
        77,
    )
    sn71_service(body)
    sn71_mounts(body)
    sn71_cap(body)
    sn71_head(body)
    sn71_floor(body)
