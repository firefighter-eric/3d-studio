"""SN7 in June 2020. Keep the ground rig and irregular frost as separate exterior layers."""

finishes.update(
    {
        "webbing": ("2764ad", 0.06, 0.57),
        "web-edge": ("507cba", 0.13, 0.54),
        "web-back": ("233a5a", 0.17, 0.476),
        "soft-ice": ("eeefed", 0.035, 0.81),
        "packed-ice": ("e3e5e5", 0.056, 0.709),
        "cryo-lip": ("cfd3d6", 0.228, 0.603),
        "dark-stock": ("8c939c", 0.836, 0.272),
        "sn7-steel": ("ccc8c3", 0.812, 0.259),
        "frosted-steel": ("b9b9b8", 0.512, 0.472),
        "stand-steel": ("303033", 0.593, 0.477),
    }
)


def joggle(s, a, z, key="test-weld"):
    for d in (-1, 1):
        bolt(s, key, a, 4.48, z + d * 0.12, 0.034, 0.068, n=14)
        bolt(s, "steel", a, 4.54, z + d * 0.12, 0.024, 0.022)
    band(s, "test-grey", 4.519, z, 0.392, 2, (a - 0.004, a + 0.004))


def seven_tank(root, lid, bowl):
    tank = node("sn7-tank", root)
    proof_wall(tank, "sn7", [4.08, 5.492, 5.961, 7.877, 8.647, 9.46], [-1.06, 0.414, 1.677, -0.04, -0.752])
    s = skin()
    for j in range(18):
        a = pi / 9 * j + 0.201
        if j % 3 == 1:
            for z in (7.596, 8.948):
                joggle(s, a, z)
        for k in range(6):
            bolt(s, "test-tack", a, 4.484, 6.009 + 0.301 * k, 0.016, 0.043, n=7)
    for h in (5.492, 7.877, 8.647):
        band(s, "test-weld", 4.512, h, 0.057, 192)
        ring(s, "test-alloy", 4.509, h + 0.018, 0.012, 192, 8)
    finish(s, "sn7-welds", tank)
    s = skin()
    turn(s, "test-rolled", [(4.493, 9.454), (4.475, 9.466), (4.31, 9.433), (4.27, 9.403)], 192)
    for n, part in ((24, lid[:5]), (8, lid[4:7]), (12, lid[6:])):
        for j in range(n):
            a = tau * j / n + 0.08
            key = "dark-stock" if n == 8 else "test-grey"
            turn(s, "test-alloy" if not j % 7 else key, part, 192 // n, arc=(a, a + tau / n))
            tube(s, "test-weld", [radial(a, r + 0.006, z + 0.004) for r, z in part if r > 0.01], 0.012, 7)
            if n == 8:
                for k in range(16):
                    u = 0.048 + 0.058 * k
                    r = part[0][0] * (1 - u) + part[1][0] * u
                    z = part[0][1] * (1 - u) + part[1][1] * u
                    for d in (-1, 1):
                        bolt(s, "test-weld", a, r - 0.02, z, 0.013, 0.039, 0.051 * d, n=6)
            if n == 24 and j % 3 == 0:
                for d in (-1, 1):
                    plate(s, "test-shade", a, 3.238, 10.579, 0.036, 0.142, 0.162, 0.006, d * 0.063)
                axle(s, a, 3.292, 10.623, 0.196, 0.029)
    for r, z in (lid[4], lid[6]):
        ring(s, "test-weld", r, z, 0.017, 192)
    drum(s, "test-weld", 0.107, 12.147, 12.354, 42, bevel=0.007)
    for z in (12.202, 12.341):
        drum(s, "sn7-steel", 0.149, z - 0.022, z + 0.025, 36, bevel=0.006)
        for j in range(10):
            drum(s, "test-weld", 0.013, z + 0.011, z + 0.043, 6, radial(tau * j / 10, 0.127, 0))
    finish(s, "sn7-upper-dome", tank)
    s = skin()
    for j in range(16):
        a = j * pi / 8
        turn(s, "frosted-steel" if j % 4 else "test-grey", bowl, 12, arc=(a, a + pi / 8))
        tube(s, "test-weld", [radial(a, r + 0.005, z - 0.007) for r, z in bowl[1:]], 0.012, 7)
        for k in range(16):
            t = a + 0.0244 * k
            bolt(s, "test-tack", t, 3.806, 3.894, 0.018, 0.086, n=8)
    turn(s, "test-rolled", [(4.466, 4.398), (4.468, 4.126), (4.481, 4.081), (4.499, 4.077)], 192)
    for j in (3, 5, 7):
        ring(s, "test-weld", bowl[j][0], bowl[j][1], 0.019, 192)
    drum(s, "test-grey", 0.235, 1.678, 1.789, 44, bevel=0.012)
    finish(s, "sn7-underbelly", tank)
    ribs = node("skirt-fins", tank)
    s = skin()
    plate(s, "test-rolled", 0, 4.49, 4.634, 0.136, 1.105, 0.053, 0.008)
    plate(s, "sn7-steel", 0, 4.542, 4.634, 0.037, 1.11, 0.148, 0.012)
    plate(s, "test-alloy", 0, 4.613, 4.632, 0.061, 1.108, 0.038, 0.005)
    for d in (-1, 1):
        for j in range(14):
            bolt(s, "test-tack", 0, 4.509, 4.148 + 0.073 * j, 0.012, 0.017, 0.048 * d)
    rib = finish(s, "skirt-channel-1", ribs)
    for j in range(1, 60):
        linked(rib, ribs, "skirt-channel-" + str(j + 1)).rotation_euler.z = j * tau / 60


def hoarfrost(root, lid, bowl):
    s = skin()
    # Rim variation is part of the exported geometry. Keep the circumferential
    # welds underneath the white layer, even where the ice feathers at the edge.
    angles = circle(0, tau, 640)[:-1]

    def noise(a):
        return (
            0.43 * sin(21 * a)
            + 0.328 * cos(65 * a + 0.25)
            + 0.207 * sin(187 * a + 0.43)
            + 0.118 * cos(243 * a)
        )

    def frost(t, a):
        low = 5.236 + 0.048 * noise(a) + 0.034 * cos(a * 7)
        high = 8.771 + 0.061 * noise(a + 0.711) + 0.026 * sin(a * 11)
        z = low + (high - low) * t
        r = 4.548 + 0.005 * noise(a + t * 0.137) + 0.005 * sin(14 * a + 2 * t)
        return radial(a, r, z)

    for lo, hi, n, key in (
        (0, 0.012, 2, "packed-ice"),
        (0.012, 0.98, 20, "soft-ice"),
        (0.98, 1, 3, "packed-ice"),
    ):
        loft(s, key, [[frost(t, a) for a in angles] for t in circle(lo, hi, n)])
    for t in (0, 1):
        k = 0.049 if not t else -0.042
        rows = [
            [frost(t, a) for a in angles],
            [radial(a, 4.537, frost(t, a)[2] - k * 0.5) for a in angles],
            [radial(a, 4.483, frost(t, a)[2] - k) for a in angles],
        ]
        loft(s, "cryo-lip", rows if t else rows[::-1])
    rows = []
    for j, (r, z) in enumerate(lid[1:5]):
        rows.append([radial(a, r + 0.023, z + 0.014 + 0.006 * noise(a)) for a in angles])
    for v in (0, 0.235, 0.682, 1):
        row = []
        for a in angles:
            t = v * (0.118 + 0.082 * (0.036 + noise(a)))
            r, z = lid[4]
            dr, h = lid[5]
            row.append(radial(a, r + (dr - r) * t + 0.02, z + (h - z) * t + 0.025))
        if v:
            rows.append(row)
    loft(s, "soft-ice", rows)
    loft(s, "cryo-lip", [rows[-1], [(x * 0.995, y * 0.995, z - 0.047) for x, y, z in rows[-1]]])
    turn(s, "packed-ice", [(r + 0.018 if r else 0, z - 0.026) for r, z in bowl[:9]], 192)
    finish(s, "sn7-ice", root)


def instrument_head(rig):
    s = skin()
    for i, (a, r, h) in enumerate(((-1.41, 0.807, 13.302), (1.29, 0.147, 12.997))):
        at = radial(a, r, 0)
        for level in (12.523, h):
            pipe(
                s,
                "test-alloy",
                [
                    (0, 0, level - 0.189),
                    radial(a, r * 0.73, level - 0.189),
                    radial(a, r, level - 0.167),
                    radial(a, r, level + 0.216 if level == h else h - 0.051),
                ],
                0.032,
            )
        for z in (h - 0.092, h + 0.134):
            drum(s, "bell-alloy", 0.104, z - 0.013, z + 0.018, 32, at, 0.004)
            for j in range(8):
                drum(
                    s,
                    "titanium",
                    0.014,
                    z - 0.027,
                    z + 0.029,
                    6,
                    (at[0] + 0.082 * sin(j * pi / 4), at[1] - 0.082 * cos(j * pi / 4), 0),
                )
        drum(s, "test-grey", 0.064, h + 0.145, h + 0.258, 28, at, 0.009)
        drum(s, "test-weld", 0.084, h - 0.128, h + 0.144, 30, at, 0.011)
        for key, dx, n in (("test-blue", -0.088, 0.16), ("navy", -0.18, 0.11), ("stand-edge", -0.24, 0.071)):
            bolt(
                s,
                "test-orange" if i and key == "test-blue" else key,
                a,
                r - dx,
                h,
                0.139 if key == "test-blue" else 0.096,
                n,
                n=36,
            )
        for d in (-1, 1):
            tube(
                s,
                "seal",
                [
                    radial(a, r + 0.209, h - 0.02, d * 0.053),
                    radial(a, r + 0.114, 12.66, d * 0.079),
                    radial(a, r + 0.054, 12.283, d * 0.151),
                    radial(a, 0.136, 12.139, d * 0.02),
                ],
                0.009,
                7,
            )
        tube(
            s,
            "titanium",
            [radial(a, r, h + 0.196), radial(a, r * 0.54, 12.569), (0.028, -0.056, 12.351)],
            0.019,
        )
    drum(s, "test-grey", 0.088, 12.322, 13.184, 36, bevel=0.016)
    for z in (12.401, 12.715, 13.09):
        ring(s, "test-weld", 0.102, z, 0.022, 32)
    for j in range(3):
        a = tau * j / 3
        tube(s, "test-weld", [(0, 0, 12.671), radial(a, 0.497, 12.31), radial(a, 0.632, 12.111)], 0.014)
    pipe(s, "packed-ice", [(0.032, 0, 0.018), (0, 0, 0.711), (0.013, 0, 1.264), (0, 0, 1.738)], 0.092, 24)
    for z in (0.22, 1.331, 1.611):
        drum(s, "packed-ice", 0.145, z - 0.061, z + 0.054, 36, bevel=0.016)
    finish(s, "sn7-instruments", rig)


def tie_web(rig):
    straps = node("sn7-ties", rig)
    # The paired ends pass through buckles on alternating blue straps.
    for i, a in enumerate((-1.433, -0.829, -0.341, 0.197, 0.812, 1.522, 2.138, 2.749, 3.376, 4.058)):
        s = skin()
        path = [
            (4.82, 0.201),
            (4.777, 3.814),
            (4.748, 4.279),
            (4.623, 6.159),
            (4.569, 8.563),
            (4.563, 9.441),
            (4.486, 9.514),
            (4.021, 9.973),
            (3.672, 10.331),
            (3.353, 10.582),
            (1.913, 11.567),
            (1.709, 11.712),
            (1.303, 11.961),
            (0.888, 12.098),
            (0.439, 12.186),
            (0.072, 12.247),
        ]
        # Rectangular web, including the narrow woven selvedge on each side.
        for x, key in ((0, "webbing"), (0.039, "web-edge"), (-0.039, "web-edge")):
            w = 0.007 if x else 0.036
            loft(
                s,
                key,
                [
                    [
                        radial(a, r + dy, z, x + dx)
                        for dx, dy in ((-w, 0.012), (w, 0.012), (w, -0.012), (-w, -0.012))
                    ]
                    for r, z in path
                ],
                smooth=False,
                caps=True,
            )
        if i == 2:
            # Darker line under the blue band on the front of the June test article.
            pipe(s, "seal", [radial(a - 0.021, r, z) for r, z in path], 0.043, 12)
        if i % 2 and i != 5:
            level = 6.316 + 0.132 * cos(i)
            for d in (-1, 1):
                plate(s, "test-black", a, 4.635, level, 0.037, 0.751, 0.139, 0.019, 0.078 * d)
                brace(
                    s,
                    "test-black",
                    radial(a, 4.639, level + 0.192, d * 0.077),
                    radial(a, 4.847, level - 0.078, d * 0.076),
                    0.046,
                    0.056,
                    a,
                    0.012,
                )
                for z in (-0.314, 0.106, 0.284):
                    bolt(s, "titanium", a, 4.694, level + z, 0.019, 0.027, 0.081 * d)
            for z in (-0.298, 0.092, 0.328):
                axle(s, a, 4.651, level + z, 0.193, 0.037, "test-black")
            axle(s, a, 4.847, level - 0.078, 0.237, 0.043, "web-back")
            tube(
                s,
                "webbing",
                [
                    radial(a, 4.622, level - 0.08),
                    radial(a, 4.841, level - 0.229, -0.018),
                    radial(a, 4.923, level - 0.191, -0.076),
                    radial(a, 4.859, level - 0.062, -0.095),
                ],
                0.031,
            )
        for j in (-1, 1):
            brace(
                s,
                "webbing",
                radial(a, 4.892, 0.215, 0.181 * j),
                radial(a, 4.79, 0.648),
                0.053,
                0.046,
                a,
                0.009,
            )
        rod(s, "stand-edge", radial(a, 4.506, 0.222), radial(a, 4.883, 0.198), 0.054, 20)
        axle(s, a, 4.862, 0.183, 0.499, 0.045, "test-blue")
        finish(s, "hold-down-" + str(i + 1), straps)


def seventh_tank(root):
    frame = proof_frame(root, 0.074, False)
    frame.scale.z = 4.08 / 4.38
    lid = [
        (4.487, 9.424),
        (4.311, 9.563),
        (3.986, 9.935),
        (3.638, 10.296),
        (3.316, 10.543),
        (1.872, 11.536),
        (1.683, 11.679),
        (1.273, 11.928),
        (0.856, 12.061),
        (0.454, 12.151),
        (0, 12.19),
    ]
    bowl = [
        (0, 1.722),
        (0.516, 1.756),
        (1.01, 1.861),
        (1.653, 2.114),
        (2.289, 2.556),
        (2.994, 3.1),
        (3.427, 3.465),
        (3.927, 3.978),
        (4.039, 4.142),
        (4.502, 4.398),
    ]
    seven_tank(root, lid, bowl)
    hoarfrost(root, lid, bowl)
    rig = node("proof-equipment", root)
    tie_web(rig)
    instrument_head(rig)
