"""Early Dragon V2 studies. Z-up exterior, dimensions in metres."""

finishes.update(
    {
        "baked-ceramic": ("e6e0d9", 0.129, 0.51),
        "ruddy-edge": ("766057", 0.39, 0.47),
        "ablative": ("29272a", 0.177, 0.648),
        "tungsten": ("484349", 0.66, 0.345),
        "martian-ink": ("393059", 0.219, 0.325),
        "gold-glass": ("493221", 0.51, 0.172),
        "dark-window": ("171923", 0.474, 0.136),
        "cowl-lip": ("423a39", 0.296, 0.429),
        "warm-seam": ("948981", 0.343, 0.44),
    }
)

# Separate lower shell, continuously narrowing wall and rounded cap.
# Heights and exposed shapes use the 2015 surface view as the datum.
RED_PROFILE = [
    (1.843, 0.642),
    (1.85, 0.707),
    (1.85, 0.799),
    (1.844, 1.174),
    (1.837, 1.346),
    (1.819, 1.546),
    (1.784, 1.745),
    (1.722, 1.932),
    (1.635, 2.158),
    (1.561, 2.355),
    (1.461, 2.605),
    (1.314, 2.942),
    (1.171, 3.261),
    (1.069, 3.494),
    (0.969, 3.706),
    (0.842, 3.932),
    (0.742, 4.102),
    (0.666, 4.215),
    (0.592, 4.311),
    (0.489, 4.414),
    (0.382, 4.491),
    (0.298, 4.536),
    (0.193, 4.582),
    (0.104, 4.609),
    (0.047, 4.617),
    (0, 4.62),
]


def ease(t):
    u = min(1, max(0, t))
    return u * u * (3 - 2 * u)


# The wall is almost elliptical near the base of the windows. Each of
# the four shoulder creases runs into the upper corner of a landing bay.
BAY_AZ = 0.939
ROUND_COWL = False


def early_radius(a, z):
    r = radius_at(RED_PROFILE, z)
    c = abs(abs((a + pi / 2) % pi - pi / 2) - BAY_AZ)
    rise = ease((z - 0.803) / 1.421) * ease((3.706 - z) / 1.206)
    ledge = ease((0.397 - c) / 0.182)
    return r + (0.052 if ROUND_COWL else 0.094) * rise * ledge


def shoulder(a, z, t=0):
    return radial(a, early_radius(a, z) + t, z)


def enamel_skin(s, name, parent, worn):
    mesh = finish(s, name, parent)
    if not worn:
        return mesh
    shades = []
    for x, y, z in s["v"]:
        sand = ease((1.46 - z) / 0.834)
        streak = 0.083 * sin(72 * x - 27 * y + 0.7 * sin(4 * z)) + 0.051 * cos(138 * y + 102 * x + 3 * z)
        grain = sin(x * 47 + y * 67 + 8 * z) * cos(x * 82 - y * 55 - 9 * z)
        deposit = (0.237 + streak + 0.103 * sin(x * 19 - y * 24)) * sand
        tone = min(0.993, max(0.251, 0.839 + streak * 0.236 + grain * 0.041 - deposit))
        shades.extend((tone, tone * (0.972 - 0.201 * sand), tone * (0.905 - 0.309 * sand), 1))
    attr = mesh.data.color_attributes.new(name="Dust tint", type="BYTE_COLOR", domain="POINT")
    attr.data.foreach_set("color", shades)
    nodes = material("baked-ceramic").node_tree
    if not nodes.nodes.get("Martian dust"):
        paint = nodes.nodes.new(type="ShaderNodeVertexColor")
        paint.name = "Martian dust"
        paint.layer_name = "Dust tint"
        shader = next(n for n in nodes.nodes if n.type == "BSDF_PRINCIPLED")
        nodes.links.new(paint.outputs["Color"], shader.inputs["Base Color"])
    return mesh


def panel_joint(s, a, z, w, h, b, weight=0.004, key="warm-seam"):
    outline = round_loop(w, h, b, 11)
    path = []
    for i, (x, y) in enumerate(outline):
        q, v = outline[(i + 1) % len(outline)]
        for t in circle(0, 1, int(1 + (abs(x - q) + abs(v - y)) / 0.03))[:-1]:
            u = (x + (q - x) * t) / radius_at(RED_PROFILE, z)
            path.append(shoulder(a + u, z + y + (v - y) * t, 0.0025))
    tube(s, key, path + path[:1], weight, 7)


def aperture_cell(s, glass, a0, a1, z0, z1, a, z, rx, ry, twist=0, window=True, surface=shoulder):
    # Walk all four edges of the cut-out in order to bridge the hull to
    # the elliptical seat without introducing an extra layer across the glass.
    def radius(a, z):
        x, y, _ = surface(a, z)
        return sqrt(x * x + y * y)

    grid = []
    n = 22
    for k in range(4):
        for j in range(n):
            f = j / n
            u, v = ((1, f), (1 - f, 1), (0, 1 - f), (f, 0))[k]
            t = (k + f - 0.5) * pi / 2
            x, h = rx * cos(t), ry * sin(t)
            da = (x * cos(twist) - h * sin(twist)) / radius(a, z)
            grid.append((a0 + u * (a1 - a0), z0 + v * (z1 - z0), da, x * sin(twist) + h * cos(twist)))

    def row(amount, scale=1, dr=0):
        return [
            surface(b + amount * (a + scale * x - b), w + amount * (z + scale * y - w), dr)
            for b, w, x, y in grid
        ]

    loft(s, "baked-ceramic", [row(t) for t in circle(0, 1, 10)])
    last = row(1)
    for key, scale, r in [
        ("ivory", 0.978, 0.004),
        ("latch-alloy", 0.956, 0.004),
        ("tungsten", 0.924, -0.002),
        ("cowl-lip", 0.89, -0.012),
    ]:
        curr = row(1, scale, r)
        loft(glass, key, [last, curr])
        last = curr
    if window:
        loft(
            glass,
            "gold-glass",
            [
                last,
                row(1, 0.728, -0.009),
                row(1, 0.512, -0.006),
                row(1, 0.284, -0.004),
                [surface(a, z, -0.003)],
            ],
        )
        for i in range(22):
            t = tau * i / 22
            angle = a + rx * 1.155 * cos(t) / radius(a, z)
            v = z + 1.108 * ry * sin(t)
            bolt(glass, "warm-seam", angle, radius(angle, v) - 0.003, v, 0.005, 0.006, n=10)
        return
    for key, t, dr in [
        ("engine-alloy", 0.786, -0.043),
        ("cowl-lip", 0.579, -0.101),
        ("ceramic-black", 0.427, -0.154),
    ]:
        curr = row(1, t, dr)
        loft(glass, key, [last, curr])
        last = curr
    loft(glass, "shadow", [last, [surface(a, z, -0.166)]])


def bay_angle(z):
    v = max(0, min(1, (z - 0.642) / 1.309))
    if ROUND_COWL:
        return 0.323 - 0.121 * v + 0.038 * (1 - v) ** 18 - 0.098 * v**19
    return 0.187 + 0.159 * (1 - v**1.454)


def early_sidewall(body, worn, open_front=False):
    s = skin()
    glass = skin()

    def wall(start, end, lo, hi, columns=22, n=22):
        loft(
            s,
            "baked-ceramic",
            [[shoulder(a, z) for a in circle(start, end, columns)] for z in circle(lo, hi, n)],
            False,
        )

    # Each quadrant is bounded by two dark cheeks. Side clusters are
    # pairs of tilted and upright oblongs in a triangle on each face.
    for q in range(4):
        c = q * pi / 2
        span = BAY_AZ if not q % 2 else pi / 2 - BAY_AZ
        inner, outer = (0.226, 0.512) if not q % 2 else (0.137, 0.265)
        edge = span - bay_angle(1.951)
        for sign in (-1, 1):
            for lo, hi in ((0.642, 1.047), (1.047, 1.306), (1.306, 1.569), (1.569, 1.951)):
                rows = []
                for z in circle(lo, hi, 22):
                    rows.append(
                        [shoulder(c + sign * a, z) for a in circle(outer, span - bay_angle(z), 16)][::sign]
                    )
                loft(s, "baked-ceramic", rows, False)
            if q % 2 == 0:
                for lo, hi, v, h, w, b, t in [
                    (1.047, 1.306, 0.411, 1.181, 0.048, 0.117, -0.445),
                    (1.306, 1.569, 0.346, 1.432, 0.115, 0.045, -0.745),
                ]:
                    aperture_cell(
                        s,
                        glass,
                        c + min(inner * sign, outer * sign),
                        c + max(inner * sign, outer * sign),
                        lo,
                        hi,
                        c + sign * v,
                        h,
                        w,
                        b,
                        t * sign,
                        False,
                    )
                for lo, hi in ((0.642, 1.047), (1.569, 1.951)):
                    wall(c + min(inner * sign, outer * sign), c + max(inner * sign, outer * sign), lo, hi)
            else:
                aperture_cell(
                    s,
                    glass,
                    c + min(inner * sign, outer * sign),
                    c + max(inner * sign, outer * sign),
                    1.288,
                    1.636,
                    c + 0.216 * sign,
                    1.455,
                    0.054,
                    0.117,
                    -0.123 * sign,
                    False,
                )
                for lo, hi in ((0.642, 1.288), (1.636, 1.951)):
                    wall(c + min(inner * sign, outer * sign), c + max(inner * sign, outer * sign), lo, hi)
        wall(c - inner, c + inner, 0.642, 1.951, 32, 76)
        for a0, a1 in ((-span, -edge), (edge, span)):
            wall(c + a0, c + a1, 1.951, 2.851)
        if q == 0 and open_front:
            # The exhibition model supplies its own hatch and the two adjacent windows.
            wall(c - span, c + span, 2.851, 3.706, 78, 44)
            continue
        if q == 0:
            for left, right, da, rx, ry in (
                (-edge, -0.228, -0.445, 0.171, 0.27),
                (-0.228, 0.228, 0, 0.154, 0.254),
                (0.228, edge, 0.445, 0.171, 0.27),
            ):
                aperture_cell(s, glass, c + left, c + right, 1.951, 2.851, c + da, 2.366, rx, ry)
        elif q % 2:
            aperture_cell(s, glass, c - edge, c + edge, 1.951, 2.851, c, 2.366, 0.158, 0.256)
        else:
            wall(c - edge, c + edge, 1.951, 2.851, 64, 48)
        wall(c - span, c + span, 2.851, 3.706, 78, 44)
    turn(s, "baked-ceramic", RED_PROFILE[14:], 256)
    prefix = "show" if open_front else "mars"
    enamel_skin(s, prefix + "-shell", body, worn)
    finish(glass, prefix + "-glazing", body, front=0 if open_front else 3, flank=2, sideJets=12)


def early_pod(s, a):
    # Concave, trapezoidal mouth. A dark return wraps over the paired
    # openings so that the lip occludes the interior in the side elevation.
    def surface(u, z, lip=0):
        dr = 0.345 * ease((1 - abs(u)) / 0.497) * ease((z - 0.642) / 0.876) * ease((1.951 - z) / 0.218)
        return shoulder(a + bay_angle(z) * u, z, lip - dr)

    for key, left, right in (
        ("tungsten", -1, -0.94),
        ("cowl-lip", -0.94, -0.782),
        ("ablative", -0.782, 0.782),
        ("cowl-lip", 0.782, 0.94),
        ("tungsten", 0.94, 1),
    ):
        cols = 42 if key == "ablative" else 8
        loft(
            s,
            key,
            [[surface(u, z) for u in circle(left, right, cols)] for z in circle(0.642, 1.951, 72)],
            False,
        )
    for u in (-0.972, 0.972):
        tube(s, "tungsten", [surface(u, z, 0.002) for z in circle(0.676, 1.923, 42)], 0.008, 8)
    for h in (1.927, 1.951):
        tube(s, "cowl-lip", [surface(u, h, 0.004) for u in circle(-1, 1, 40)], 0.012, 8)
    for d in (-1, 1):
        # Both mouths terminate below the overhang on an oblique plane.
        def lip(r, q):
            return [
                radial(
                    a,
                    1.711 + 0.583 * q + 0.812 * sin(t) * r,
                    1.645 - 0.812 * q + 0.583 * sin(t) * r,
                    0.135 * d + cos(t) * r,
                )
                for t in circle(0, tau, 56)[:-1]
            ]

        for k, profile in [
            (
                "tungsten",
                [
                    (0.082, -0.178),
                    (0.086, -0.149),
                    (0.107, -0.101),
                    (0.121, -0.04),
                    (0.127, -0.016),
                    (0.127, 0),
                ],
            ),
            ("latch-alloy", [(0.127, 0), (0.124, 0.004), (0.12, 0.006), (0.114, 0.003)]),
            ("charred-rim", [(0.114, 0.003), (0.111, -0.014), (0.095, -0.049)]),
            ("carbon", [(0.095, -0.049), (0.079, -0.089), (0.062, -0.119)]),
        ]:
            loft(s, k, [lip(*p) for p in profile])
        loft(s, "shadow", [lip(0.062, -0.119), [radial(a, 1.635, 1.751, 0.135 * d)]])
        for i in range(6):
            z = 1.19 + 0.095 * i
            x, y, _ = surface(d * 0.904, z, 0.002)
            bolt(
                s, "titanium", a + d * bay_angle(z) * 0.904, sqrt(x * x + y * y) - 0.004, z, 0.007, 0.01, n=9
            )


def pod_set(capsule):
    group = node("powered-landing-bays", capsule)
    s = skin()
    early_pod(s, BAY_AZ)
    master = finish(s, "paired-bay-1", group, nozzles=2)
    for j in range(1, 4):
        p = linked(master, group, "paired-bay-" + str(j + 1))
        p.rotation_euler.z = (pi - 2 * BAY_AZ, pi, -2 * BAY_AZ)[j - 1]


def landing_gear(root, body):
    feet = node("landing-feet", root)
    s = skin()
    coating = skin()
    finishes["reentry-carbon"] = ("514241", 0.117, 0.679)
    stations = [
        (0, 0.183),
        (0.353, 0.192),
        (0.834, 0.249),
        (1.186, 0.32),
        (1.422, 0.389),
        (1.697, 0.463),
        (1.803, 0.521),
        (1.837, 0.576),
        (1.843, 0.648),
    ]
    profile = []
    for (r0, z0), (r1, z1) in zip(stations, stations[1:]):
        for t in circle(0, 1, max(4, int((r1 - r0) * 53)))[:-1]:
            profile.append((r0 + t * (r1 - r0), z0 + t * (z1 - z0)))
    turn(coating, "reentry-carbon", profile + stations[-1:], 244)
    c = finish(coating, "scorched-underside", body)
    colors = []
    from math import atan2

    for x, y, z in coating["v"]:
        a = atan2(x, -y)
        r = sqrt(x * x + y * y)
        ripple = 0.15 * sin(29 * a + 3.6 * r) + 0.067 * cos(62 * a - r * 4.1) + 0.09 * sin(104 * a + z * 1.73)
        grain = sin(64 * x - 17 * y) * sin(y * 83 + 61 * x) * 0.0033
        hot = ease((r - 0.41) / 1.346)
        v = 0.038 + hot * (0.061 + 0.086 * ripple) + grain
        colors.extend((v * 1.22, v * (0.936 - 0.198 * hot), v * (0.914 - 0.277 * hot), 1))
    attr = c.data.color_attributes.new(name="Ablation wash", type="BYTE_COLOR", domain="POINT")
    attr.data.foreach_set("color", colors)
    tree = material("reentry-carbon").node_tree
    node_color = tree.nodes.new(type="ShaderNodeVertexColor")
    node_color.layer_name = "Ablation wash"
    shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    tree.links.new(node_color.outputs["Color"], shader.inputs["Base Color"])
    turn(s, "ruddy-edge", [(1.813, 0.536), (1.841, 0.592), (1.846, 0.634), (1.843, 0.65)], 222)
    for i in range(16):
        a = tau * i / 16 + 0.172
        for lo, hi in ((0.37, 0.836), (0.848, 1.186), (1.201, 1.704)):
            seam = []
            for r in circle(lo, hi, 27):
                z = radius_at([(z, r) for r, z in stations], r)
                seam.append(radial(a + 0.018 * r, r, z - 0.0006))
            tube(s, "carbon-satin", seam, 0.0018, 6)
    for i in range(32):
        a = i * tau / 32
        tube(
            s,
            "carbon-satin",
            [radial(a, r, z) for r, z in ((1.813, 0.539), (1.843, 0.592), (1.849, 0.639))],
            0.0029,
            6,
        )
        bolt(s, "tungsten", a, 1.841, 0.607, 0.006, 0.008)
    for rad, z in ((0.367, 0.189), (0.843, 0.248), (1.193, 0.318), (1.707, 0.463)):
        ring(s, "carbon-satin", rad, z, 0.004, 188)
    shield = finish(s, "heat-shield", body)
    for j in range(4):
        az = 0.572 + j * pi / 2
        p = radial(az, 1.439, 0)
        if j:
            socket = linked(first_socket, shield, "pad-recess-" + str(j + 1))
            leg = linked(first_leg, feet, "telescoping-foot-" + str(j + 1))
            socket.location = p
            leg.location = p
            continue
        m = skin()
        turn(
            m,
            "carbon",
            [
                (0.19, 0.462),
                (0.19, 0.36),
                (0.181, 0.349),
                (0.162, 0.347),
                (0.144, 0.362),
                (0.129, 0.372),
                (0.08, 0.37),
                (0.076, 0.352),
            ],
            92,
        )
        ring(m, "titanium", 0.161, 0.355, 0.009, 76)
        for i in range(12):
            a = i * tau / 12
            drum(m, "tungsten", 0.009, 0.342, 0.368, 8, radial(a, 0.169, 0))
        first_socket = finish(m, "pad-recess-1", shield, p)
        leg = skin()
        drum(leg, "ablative", 0.146, 0, 0.037, 80, bevel=0.006)
        drum(leg, "titanium", 0.149, 0.016, 0.044, 80, bevel=0.008)
        turn(leg, "latch-alloy", [(0.145, 0.039), (0.122, 0.046), (0.063, 0.053), (0.045, 0.069)], 84)
        drum(leg, "steel", 0.042, 0.042, 0.487, 56, bevel=0.006)
        drum(leg, "tungsten", 0.058, 0.176, 0.523, 64, bevel=0.006)
        for z in (0.165, 0.197, 0.288, 0.351):
            ring(leg, "titanium", 0.055, z, 0.006, 56)
        for k in range(10):
            drum(leg, "steel", 0.006, 0.04, 0.055, 8, radial(k * tau / 10, 0.115, 0))
        first_leg = finish(leg, "telescoping-foot-1", feet, p)


def early_panels(capsule):
    s = skin()
    for z in (3.712, 3.743):
        ring(s, "ivory", radius_at(RED_PROFILE, z), z, 0.004, 214, 6)
    for c in (0, pi):
        for z, w, h, b in (
            (3.343, 1.398, 0.442, 0.158),
            (2.382, 0.801, 1.071, 0.177),
            (1.252, 0.844, 0.907, 0.136),
        ):
            panel_joint(s, c, z, w, h, b)
            panel_joint(s, c, z, w + 0.047, h + 0.044, b + 0.024, 0.003, "ivory")
        for d in (-1, 1):
            panel_joint(s, c + d * 0.467, 2.519, 0.442, 1.047, 0.127, 0.003)
            panel_joint(s, c + d * 0.787, 3.333, 0.202, 0.279, 0.064, 0.003, "ivory")
            for t in range(7):
                z = 1.918 + t * 0.164
                a = c + d * 0.292
                bolt(s, "ivory", a, early_radius(a, z) - 0.005, z, 0.009, 0.011, n=9)
    for a in (pi / 2, -pi / 2):
        for d in (-1, 1):
            t = a + 0.317 * d
            panel_joint(s, t, 2.979, 0.293, 0.246, 0.049, 0.004)
            panel_joint(s, t, 3.416, 0.161, 0.206, 0.036, 0.003)
            for z in (1.713, 1.744):
                bolt(s, "warm-seam", t, early_radius(t, z) - 0.003, z, 0.006, 0.007, n=10)
        for key, r, dr in (
            ("latch-alloy", 0.063, 0.009),
            ("seal", 0.051, 0.015),
            ("dark-window", 0.042, 0.019),
        ):
            wrap_patch(s, key, RED_PROFILE, a, 3.353, r * 1.72, r * 2, r * 0.818, dr)
    for a, z, w, h in [(0, 2.007, 0.133, 0.049), (0.166, 2.366, 0.047, 0.13)]:
        for k, r, f in [("ivory", 0.009, 0.036), ("titanium", 0.013, 0.014), ("seal", 0.016, 0)]:
            wrap_patch(s, k, RED_PROFILE, a, z, w + f, h + f, min(w, h) * 0.45, r)
    finish(s, "early-panel-edges", capsule)


def figurehead(ink, z, color):
    path = [
        (-0.255, 0.101),
        (-0.11, 0.057),
        (-0.062, 0.058),
        (0.134, -0.031),
        (0.192, -0.034),
        (0.251, -0.069),
        (0.27, -0.134),
        (0.186, -0.092),
        (0.099, -0.092),
        (0.012, -0.114),
        (-0.017, -0.092),
        (-0.163, -0.081),
        (-0.146, -0.049),
        (-0.148, -0.018),
        (-0.194, 0.019),
        (-0.108, -0.002),
    ]
    decal(ink, color, 0, 1.512, z, path)
    for line in [
        [(-0.16, 0.046), (0.099, -0.064), (0.018, -0.044)],
        [(-0.103, 0.022), (-0.162, 0.035), (-0.035, -0.041)],
    ]:
        decal(ink, "ivory", 0, 1.515, z, line)
    capsule_stencil(ink, 1.512, 0, z - 0.19, "DRAGON", 0.065, 0.064, 0.105, color)


def early_markings(capsule):
    ink = skin()
    for a in (0, pi):
        spacex(ink, a, 1.511, 3.349, 0.169, False, "navy", "ceramic-white", "titanium")
    for a in (pi / 2, -pi / 2):
        flag(ink, a + 0.305, 1.511, 2.618, 0.351)
    figurehead(ink, 1.529, "martian-ink")
    from math import atan2

    for i, (x, y, z) in enumerate(ink["v"]):
        f = 1 + (early_radius(atan2(x, -y), z) - 1.5) / sqrt(x * x + y * y)
        ink["v"][i] = (x * f, y * f, z)
    finish(ink, "early-dragon-insignia", capsule)
