"""The 36-course Super Heavy manufacturing article during the March 18 lift."""

finishes.update(
    {
        "bn-bright": ("c5c6c9", 0.887, 0.211),
        "bn-satin": ("b9bdc0", 0.846, 0.256),
        "bn-pale": ("d5d8d8", 0.817, 0.316),
        "bn-burnished": ("adb0b1", 0.86, 0.242),
        "bn-weld": ("847c70", 0.812, 0.358),
        "bn-inner": ("27272b", 0.184, 0.702),
        "bn-rib": ("868a8e", 0.699, 0.361),
        "bn-metal": ("74737a", 0.78, 0.312),
    }
)

BN_PITCH = 1.829
BN_SPAN = 18 * BN_PITCH


def bn1_skin(root, high):
    # Keep both parts in their own local frame so the weld line stays level when lifted.
    s = skin()
    for j in range(18):
        if j == 4 and not high:
            finish(s, "bn1-skirt-stock", root)
            s = skin()
        lo = j * BN_PITCH
        hi = lo + BN_PITCH
        if not high and j == 3:
            bn1_hole(root)
            continue
        dark = not high and j < 4
        key = ("bn-bright", "bn-burnished", "bn-bright", "bn-satin", "bn-bright")[(2 * j + int(high)) % 5]
        if dark:
            key = "bn-satin"
        offset = (j % 3) * 0.739 + 0.09

        def row(a, t):
            bulge = (
                0.0025 * sin(19 * a + t * 4.94 + lo)
                + 0.0021 * sin(14 * a + j + 0.44 * cos(t * 6))
                + 0.002 * cos(8 * a + t * 3.18)
            )
            delta = bulge * sin(t * pi) - 0.0043 * cos(t * pi) ** 48
            return radial(a, 4.5 + delta, lo + t * BN_PITCH)

        loft(
            s,
            key,
            [
                [row(a, t) for a in circle(0, tau, 176)[:-1]]
                for t in (0, 0.011, 0.04, 0.152, 0.356, 0.582, 0.774, 0.924, 0.983, 1)
            ],
        )
        tube(s, "bn-weld", [row(offset, t) for t in circle(0, 1, 8)], 0.0071, 6)
        if (high and j >= 16) or (not high and j <= 1):
            lining = "bn-rib"
        else:
            lining = "bn-inner"
        turn(s, lining, [(4.466, hi), (4.466, lo)], 144)
        if j and (high or j != 4):
            turn(
                s,
                "bn-weld",
                [(4.486, lo - 0.019), (4.5, lo - 0.008), (4.504, lo + 0.006), (4.492, lo + 0.019)],
                176,
            )
            band(s, "bn-burnished", 4.501, lo + 0.018, 0.007, 176)
            band(s, lining, 4.45, lo, 0.025, 144)
        if j % 3 == 0:
            for a in (-1.48, 0.183, 2.347):
                for dx in (-0.047, 0.047):
                    plate(s, "bn-pale", a, 4.504, lo + 0.123, 0.023, 0.111, 0.017, 0.004, dx)
                plate(s, "bn-metal", a, 4.507, lo + 0.08, 0.167, 0.028, 0.015, 0.005)
    for z in (0, BN_SPAN):
        turn(
            s,
            "steel",
            [
                (4.431, z - 0.008),
                (4.498, z - 0.008),
                (4.505, z + 0.008),
                (4.431, z + 0.008),
                (4.431, z - 0.008),
            ],
            192,
        )
    finish(s, "bn1-upper-skin" if high else "bn1-aft-skin", root)


def bn1_hole(parent):
    # The rollout photographs show a round opening on the fourth course.
    s = skin()
    a = 0.062
    z = 3.5 * BN_PITCH
    span = BN_PITCH / 2
    cut = (a + span / 4.5, a + tau - span / 4.5)
    turn(s, "bn-bright", [(4.5, z - span), (4.5, z + span)], 192, arc=cut)
    turn(s, "bn-inner", [(4.466, z + span), (4.466, z - span)], 160, arc=cut)

    def path(r, d, square=False):
        out = []
        for t in circle(0, tau, 128)[:-1]:
            q = r / max(abs(sin(t)), abs(cos(t))) if square else r
            out.append(radial(a + q * cos(t) / 4.5, 4.5 + d, z + q * sin(t)))
        return out

    loft(s, "bn-bright", [path(span, 0, True), path(0.781, 0), path(0.665, 0.001), path(0.613, 0.003)])
    loft(s, "bn-weld", [path(0.613, 0.003), path(0.596, 0.014), path(0.584, 0.011)])
    loft(s, "bn-satin", [path(0.584, 0.011), path(0.538, 0.041), path(0.498, 0.054), path(0.461, 0.057)])
    loft(
        s,
        "rim",
        [path(0.461, 0.057), path(0.452, 0.088), path(0.444, 0.097), path(0.411, 0.097), path(0.4, 0.088)],
    )
    loft(
        s,
        "bn-metal",
        [path(0.4, 0.088), path(0.394, 0.072), path(0.394, -0.06), path(0.406, -0.075), path(0.456, -0.075)],
    )
    loft(
        s,
        "bn-inner",
        [path(0.456, -0.075), path(0.537, -0.04), path(0.555, -0.034), path(span, -0.034, True)],
    )
    for j in range(32):
        t = tau * j / 32
        phi = a + 0.5 * cos(t) / 4.5
        h = z + 0.5 * sin(t)
        bolt(s, "titanium", phi, 4.541, h, 0.021, 0.024, n=14)
        bolt(s, "engine-alloy", phi, 4.564, h, 0.013, 0.007, n=8)
    for key, h in (("bn-weld", -span), ("bn-metal", span)):
        ring(s, key, 4.493, z + h, 0.014, 160, 7)
    finish(s, "bn1-hatch", parent)


def bn1_strakes(parent):
    """Repeated witness marks and internal ribs in twenty-four editable sectors."""
    group = node("bn1-strakes", parent)
    upper_marks = skin()
    s = skin()
    for i in range(8):
        a = (i + 0.5) * tau / 192
        for j in range(4):
            for k in range(16):
                h = (j + (k + 0.5) / 16) * BN_PITCH
                if 1.975 * BN_PITCH < h < 2.359 * BN_PITCH:
                    continue
                dots = upper_marks if abs(3.5 * BN_PITCH - h) < 0.641 else s
                # Tiny pressed marks. Keep the contact surface just proud of the steel.
                size = 0.014 + 0.0016 * cos(i * 7 + h * 31)
                loft(
                    dots,
                    "bn-weld",
                    [
                        [radial(a, r, h + s0 * sin(t), s0 * cos(t)) for t in circle(0, tau, 7)[:-1]]
                        for s0, r in [(size * 1.48, 4.489), (size, 4.508), (size * 0.54, 4.506)]
                    ],
                )
                bolt(dots, "bn-metal", a, 4.501, h, size * 0.56, 0.005, n=7)
        if i % 2 == 0:
            plate(s, "bn-rib", a, 4.427, 1.553, 0.069, 3.078, 0.114, 0.006)
            plate(s, "steel", a, 4.362, 1.551, 0.105, 3.056, 0.021, 0.003)
            for k in range(5):
                plate(s, "bn-metal", a, 4.361, 0.171 + 0.674 * k, 0.125, 0.058, 0.026, 0.006)
    master = finish(s, "bn1-sector", group)
    for j in range(1, 24):
        copy = linked(master, group, "bn1-sector-" + str(j + 1))
        copy.rotation_euler.z = tau * j / 24
    # Leave a local interruption at the opening, not an empty stripe around the barrel.
    clear = node("bn1-mark-panels", parent)
    start = 0.062 - pi / 24
    block = finish(upper_marks, "bn1-side-marks", clear, az=start + tau / 24)
    for j in range(2, 24):
        copy = linked(block, clear, "bn1-side-marks-" + str(j))
        copy.rotation_euler.z = start + tau * j / 24
    s = skin()
    band(s, "bn-burnished", 4.511, 2.169 * BN_PITCH, 0.676, 224)
    for z in (1.984, 2.354):
        band(s, "bn-weld", 4.514, z * BN_PITCH, 0.024, 192)
    for i in range(48):
        a = i * tau / 48
        plate(s, "bn-metal", a, 4.511, 0.13, 0.081, 0.211, 0.05, 0.006)
        bolt(s, "steel", a, 4.524, 0.162, 0.025, 0.026, n=8)
        if i % 6 == 0:
            plate(s, "bn-burnished", a, 4.521, 0.276, 0.217, 0.393, 0.083, 0.014)
            for x in (-0.077, 0.077):
                plate(s, "engine-alloy", a, 4.607, 0.248, 0.041, 0.335, 0.161, 0.012, x)
            axle(s, a, 4.627, 0.302, 0.224, 0.043)
    finish(s, "bn1-hem", parent)


def bn1_bulkheads(lower, upper):
    # The common dome rises inside the upper section. Its perimeter must clear the sleeve.
    s = skin()
    base = BN_SPAN - 2.199
    profile = [(4.441 * cos(t), base + 2.122 * sin(t)) for t in circle(0.0, 0.739, 18)]
    profile += [
        (1.628, base + 2.689),
        (1.496, base + 2.785),
        (1.021, base + 3.072),
        (0.938, base + 3.111),
        (0.805, base + 3.124),
    ]
    turn(s, "bn-burnished", profile, 192)
    for r, h in [profile[16], profile[19], profile[-3]]:
        ring(s, "bn-weld", r, h, 0.019, 144, 9)
    for i in range(24):
        a = tau * (i + 0.12) / 24
        tube(s, "bn-weld", [radial(a, r + 0.004, h + 0.004) for r, h in profile[:-1]], 0.012, 7)
        if i % 4 == 0:
            plate(s, "bn-rib", a, 1.622, base + 2.723, 0.213, 0.113, 0.266, 0.023)
            rod(s, "titanium", radial(a, 1.622, base + 2.718), radial(a, 1.795, base + 2.859), 0.049, 20)
    drum(s, "bn-metal", 0.876, base + 3.064, base + 3.194, 112, bevel=0.032)
    ring(s, "steel", 0.803, base + 3.171, 0.04, 96, 9)
    for i in range(36):
        a = tau * i / 36
        drum(s, "titanium", 0.022, base + 3.193, base + 3.221, 6, radial(a, 0.671, 0))
    finish(s, "bn1-common", lower)

    s = skin()
    # A bright, shallow collar and a line of weld tabs appear at the split during stacking.
    for z in (0.036, 0.2, 1.111):
        ring(s, "steel", 4.518, z, 0.023, 168, 8)
    turn(s, "bn-pale", [(4.511, 0.002), (4.524, 0.029), (4.524, 1.085), (4.511, 1.124)], 192)
    for j in range(32):
        a = tau * j / 32
        plate(s, "bn-burnished", a, 4.526, 0.563, 0.023, 1.045, 0.012, 0.003)
        for z in (0.106, 0.996):
            bolt(s, "bn-metal", a, 4.52, z, 0.019, 0.024, n=8)
        if j % 4 == 1:
            plate(s, "bn-burnished", a, 4.533, 0.217, 0.179, 0.387, 0.071, 0.014)
            for dx in (-0.054, 0.054):
                plate(s, "titanium", a, 4.589, 0.166, 0.039, 0.246, 0.084, 0.007, dx)
            axle(s, a, 4.607, 0.117, 0.16, 0.028)
    finish(s, "bn1-collar", upper)
    s = skin()
    # Small rectangular marker seen on the top course of the lower half.
    a = -1.347
    for key, r, w, h in (("bn-metal", 4.5, 0.279, 0.334), ("bn-pale", 4.514, 0.19, 0.236)):
        plate(s, key, a, r, BN_SPAN - 0.61, w, h, 0.017, 0.002)
    for k in (-2, -1, 1, 2):
        for j in range(3):
            bolt(s, "bn-weld", -1.527 + 0.048 * k, 4.485, BN_SPAN - 4.881 + j * 0.177, 0.022, 0.026, n=10)
    for i in range(56):
        a = tau * (i + 0.5) / 56
        plate(s, "bn-burnished", a, 4.468, BN_SPAN - 0.117, 0.11, 0.19, 0.057, 0.011)
    for j in range(20):
        a = tau * j / 20
        for z in (BN_SPAN - 1.746, BN_SPAN - 5.593, BN_SPAN - 7.241):
            plate(s, "bn-rib", a, 4.506, z, 0.276, 0.043, 0.033, 0.005)
            for dx in (-0.105, 0.105):
                bolt(s, "bn-weld", a, 4.506, z + 0.021, 0.022, 0.018, dx, 7)
    finish(s, "bn1-lower-tabs", lower)
    s = skin()
    h = BN_SPAN - 3.009
    form = [(4.451 * cos(a), h + 1.865 * sin(a)) for a in circle(0, pi / 2, 28)]
    turn(s, "bn-satin", form, 152)
    for i in range(20):
        a = tau * i / 20
        tube(s, "bn-weld", [radial(a, r, z + 0.004) for r, z in form[:-2]], 0.014, 6)
    for z in (BN_SPAN - 2.805, BN_SPAN - 1.687, BN_SPAN - 0.294):
        ring(s, "bn-rib", 4.421, z, 0.051, 144, 8)
    for i in range(40):
        a = tau * i / 40
        plate(s, "bn-rib", a, 4.377, BN_SPAN - 1.615, 0.067, 2.975, 0.151, 0.008)
        if i % 5 == 0:
            plate(s, "steel", a, 4.418, BN_SPAN - 0.286, 0.281, 0.552, 0.093, 0.02)
            for dx in (-0.079, 0.079):
                bolt(s, "titanium", a, 4.474, BN_SPAN - 0.249, 0.035, 0.051, dx, 10)
    ring(s, "steel", 0.658, BN_SPAN - 1.166, 0.044, 80, 9)
    drum(s, "bn-metal", 0.654, BN_SPAN - 1.21, BN_SPAN - 1.075, 96, bevel=0.021)
    finish(s, "bn1-top", upper)


def bn1_tail(root):
    # Simplified, unoccupied early annular interface. No later centre engine or flight skirt.
    s = skin()
    dome = [
        (0.652, 0.771),
        (1.757, 0.773),
        (1.989, 0.904),
        (2.72, 1.392),
        (3.391, 1.833),
        (3.765, 2.021),
        (4.035, 2.263),
        (4.206, 2.506),
        (4.334, 2.82),
        (4.415, 3.181),
        (4.46, 3.537),
    ]
    turn(s, "bn-burnished", dome, 208)
    for j in range(24):
        a = tau * (j + 0.5) / 24
        tube(s, "bn-weld", [radial(a, r, h - 0.012) for r, h in dome[1:]], 0.016, 8)
        brace(s, "bn-rib", radial(a, 3.192, 1.738), radial(a, 4.352, 0.493), 0.122, 0.186, a)
        plate(s, "bn-metal", a, 4.331, 0.483, 0.182, 0.436, 0.153, 0.019)
        plate(s, "steel", a, 4.216, 0.463, 0.253, 0.137, 0.099, 0.018)
    for j in (2, 4, 7, 9):
        r, h = dome[j]
        ring(s, "bn-weld", r, h, 0.024, 160, 7)
    for z in (0.182, 0.94, 2.116, 3.057):
        ring(s, "bn-metal", 4.374, z, 0.084, 156, 10)
    turn(
        s,
        "bn-metal",
        [
            (0.846, 0.819),
            (0.793, 0.759),
            (0.793, 0.357),
            (0.812, 0.312),
            (1.881, 0.312),
            (1.928, 0.357),
            (1.928, 0.776),
            (1.885, 0.819),
            (0.846, 0.819),
        ],
        176,
    )
    drum(s, "bn-inner", 0.863, 0.991, 1.126, 96)
    for r in (0.864, 0.943, 1.752, 1.889):
        ring(s, "steel", r, 0.318, 0.026, 160, 10)
    for i in range(8):
        a = tau * i / 8
        plate(s, "steel", a, 1.36, 0.304, 0.691, 0.108, 0.553, 0.043)
        q = radial(a, 1.36, 0)
        turn(
            s,
            "bn-rib",
            [(0.19, 0.28), (0.188, 0.198), (0.199, 0.172), (0.238, 0.169), (0.244, 0.207), (0.244, 0.283)],
            52,
            q,
        )
        drum(s, "engine-alloy", 0.194, 0.231, 0.298, 48, q, 0.013)
        for d in (-1, 1):
            for e in (-1, 1):
                at = radial(a, 1.36 + 0.196 * d, 0, e * 0.267)
                drum(s, "titanium", 0.038, 0.199, 0.26, 8, at, 0.007)
                drum(s, "steel", 0.019, 0.185, 0.21, 12, at, 0.004)
        for d in (-1, 1):
            t = a + 0.392 + d * 0.06
            brace(s, "bn-metal", radial(t, 1.871, 0.523), radial(t, 2.885, 1.505), 0.117, 0.164, t)
        for r in (0.913, 1.813):
            for j in range(9):
                at = radial(a + j * tau / 72, r, 0)
                drum(s, "engine-alloy", 0.021, 0.291, 0.334, 6, at)
    finish(s, "bn1-thrust-ring", root)


def pathfinder(root):
    lower = node("bn1-aft", root, courses=18)
    upper = node("bn1-forward", root, (0, 0, BN_SPAN), courses=18)
    bn1_skin(lower, False)
    bn1_skin(upper, True)
    bn1_strakes(lower)
    bn1_bulkheads(lower, upper)
    bn1_tail(lower)
