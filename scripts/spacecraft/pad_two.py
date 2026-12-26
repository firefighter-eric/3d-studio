"""Starbase Pad 2. Exterior architecture and a removable near wall.
The trench is a sink below grade. Place at Z -4 m to meet the mount.
"""

finishes.update(
    {
        "p2-weather": ("ffffff", 0.034, 0.77),
        "p2-sand": ("b1a297", 0.025, 0.793),
        "p2-cast": ("a89f97", 0.018, 0.852),
        "p2-salt": ("bfb6ab", 0.032, 0.784),
        "p2-grey": ("938d85", 0.013, 0.866),
        "p2-putty": ("948577", 0.042, 0.822),
        "p2-patch": ("9b9187", 0.06, 0.791),
        "p2-joint": ("726960", 0.087, 0.854),
        "p2-dowel": ("82756b", 0.314, 0.682),
        "p2-steel": ("858188", 0.61, 0.466),
        "p2-burn": ("5a5450", 0.527, 0.615),
        "p2-brown": ("776862", 0.407, 0.596),
        "p2-spray": ("a9acaf", 0.621, 0.327),
        "p2-guard": ("bcbcb7", 0.423, 0.473),
        "p2-vent": ("d2d4d2", 0.389, 0.408),
        "p2-scuff": ("7b7471", 0.29, 0.623),
        "p2-seal": ("3f4043", 0.242, 0.558),
        "p2-char": ("353232", 0.21, 0.754),
    }
)


def p2_lining(root):
    # A through-channel, with seams between floor sheets. Outer retaining
    # shells end at grade. Inner walls belong to the two independent sides.
    floor = node("p2-trough", root, grade=4.0)
    s = skin()
    box(s, "p2-grey", (0, 0, 0.34), (66, 13.18, 0.68), bevel=0.073)
    for d in (-1, 1):
        for j in range(14):
            x = d * (1.17 + j * 2.34)
            for k in range(5):
                box(
                    s,
                    "p2-steel" if (j * 5 + k) % 4 else "p2-brown",
                    (x, (k - 2) * 2.23, 0.735),
                    (2.321, 2.214, 0.123),
                    bevel=0.013,
                )
            for z in (0.813, 0.857):
                for y in (-5.228, 5.228):
                    rod(
                        s,
                        "p2-seal" if z < 0.84 else "p2-brown",
                        (x - 1.161, y, z),
                        (x + 1.161, y, z),
                        0.041,
                        8,
                    )
            for k in (-1, 1):
                # A shallow return at the far end, visible when viewed
                # from underneath the bridge.
                if j == 13:
                    box(s, "p2-burn", (d * 32.92, 2.79 * k, 0.755), (0.158, 5.58, 0.148), bevel=0.028)
    finish(s, "p2-floor", floor)
    # Modular joints in two rows, rather than one stretched texture.
    s = skin()
    for d in (-1, 1):
        box(s, "p2-char", (0, d * 5.438, 0.813), (1.964, 0.286, 0.042), bevel=0.016)
        for i in range(28):
            x = (i - 13.5) * 0.068
            box(s, "p2-brown", (x, d * 5.437, 0.846), (0.032, 0.26, 0.035), bevel=0.005)
    src = None
    for j in range(33):
        at = ((j - 16) * 1.99, 0, 0)
        if not src:
            src = finish(s, "p2-drain-01", floor, at)
        else:
            sb_link(src, floor, "p2-drain", j + 1, at)


def p2_watershed(root):
    # Continuous rolled ridge, shallow skirts and two symmetric sweeps
    # down to the floor. The inspection view opens the shell, not the ridge.
    ridge = node("p2-diverter", root, crest=10.358)
    control = [
        (0, 10.323),
        (0.24, 10.319),
        (0.444, 10.292),
        (0.665, 10.223),
        (0.9, 10.085),
        (1.333, 9.751),
        (1.801, 9.209),
        (2.416, 8.329),
        (3.174, 7.165),
        (4.112, 5.859),
        (5.181, 4.789),
        (6.387, 3.818),
        (7.868, 2.912),
        (9.508, 2.183),
        (11.446, 1.564),
        (13.306, 1.148),
        (15.667, 0.878),
        (17.386, 0.831),
    ]
    run = [(-x, z) for x, z in reversed(control[1:])] + control
    s = skin()
    for a, b in zip(run, run[1:]):
        rows = [
            [(tx, -5.41, 0.754), (tx, 5.41, 0.754), (tx, 5.41, th - 0.081), (tx, -5.41, th - 0.081)]
            for tx, th in (a, b)
        ]
        loft(s, "p2-char", rows, caps=True, smooth=False)
    finish(s, "p2-cored-ridge", ridge)

    # Heat-discoloured parallel wear strips following the actual surface.
    for index in range(3):
        s = skin()
        rows = [
            [
                (x, -0.266, z - 0.096),
                (x, 0.266, z - 0.096),
                (x, 0.266, z - 0.014),
                (x, 0.258, z + 0.011),
                (x, -0.258, z + 0.011),
                (x, -0.266, z - 0.014),
            ]
            for x, z in run
        ]
        for i in range(len(rows) - 1):
            x = abs((run[i][0] + run[i + 1][0]) * 0.5)
            k = ("p2-burn", "p2-brown", "p2-burn") if x < 2 else ("p2-steel", "p2-brown", "p2-scuff")
            loft(s, k[index] if i % 5 else k[(index + 1) % 3], rows[i : i + 2], caps=True, smooth=False)
        for d in (-1, 1):
            tube(s, "p2-brown", [(x, 0.254 * d, z + 0.013) for x, z in run], 0.011, 7)
        # Separate recessed spray insets and their surrounding ferrules.
        for i, ((x, z), (u, h)) in enumerate(zip(run, run[1:])):
            normal = Vector((z - h, 0, u - x)).normalized()
            for j in range(max(1, round((u - x) / 0.274))):
                t = (j + 0.5) / max(1, round((u - x) / 0.274))
                for d in (-1, 1):
                    p = Vector((x + (u - x) * t, 0.127 * d, z + (h - z) * t + 0.011))
                    rod(s, "p2-spray", p - 0.012 * normal, p + 0.012 * normal, 0.029, 10)
                    rod(s, "p2-seal", p + 0.011 * normal, p + 0.014 * normal, 0.018, 10)
            if i % 2 == 0:
                for d in (-1, 1):
                    p = Vector((x, 0.209 * d, z + 0.011))
                    rod(s, "p2-steel", p - 0.015 * normal, p + 0.019 * normal, 0.023, 6)
        src = None
        for j in range(index, 20, 3):
            at = (0, (j - 9.5) * 0.541, 0)
            if src is None:
                src = finish(s, f"p2-spillway-{j + 1:02d}", ridge, at)
            else:
                sb_link(src, ridge, "p2-spillway", j + 1, at)
    s = skin()
    for d in (-1, 1):
        for key, dy, dz, r in (("p2-scuff", 5.44, -0.02, 0.082), ("p2-guard", 5.513, 0.058, 0.046)):
            tube(s, key, [(x, dy * d, z + dz) for x, z in run], r, 14)
    finish(s, "p2-end-caps", ridge)


def p2_extent(z):
    u = (z - 4) / 16.876
    return (22.512 - 11.007 * u, 20.872 - 6.687 * u)


def p2_weather(coat, rim, normal):
    # Formwork lines, concrete mottling, run-off at the seams and soot at
    # the mouths of the channel. Baked to mesh colour in linear light.
    rows = []
    n = max(6, min(18, round((rim[1] - rim[0]).length * 6.6)))
    for j in range(9):
        t = j / 8
        a = rim[0].lerp(rim[3], t)
        b = rim[1].lerp(rim[2], t)
        strip = []
        for k in range(n + 1):
            u = k / n
            pt = a.lerp(b, u)
            x, y, z = pt
            grain = sin(35.3 * x + 11.5 * y + 19.4 * z + sin(23.3 * z) * 7.03)
            v = x + 0.61 * y
            wash = (0.5 + 0.5 * cos(9.8 * v + sin(v * 3.01) + 0.24 * sin(z * 3.31))) ** 8
            joint = min(1, 1.8 * (min(j, 8 - j, k, n - k)))
            low = max(0, 1 - (z - 4) / 4)
            soot = max(0, 1 - (abs(y) - 5.68) / 3)
            tie = max(0, 1 - abs(min(u, 1 - u) - 0.093) * 18)
            grime = 0.984 + 0.036 * grain + 0.057 * sin(v * 2.14 + z * 0.7 + sin(v + z * 0.18))
            grime -= (
                0.084 * wash
                + 0.118 * (1 - joint)
                + 0.075 * tie * (0.5 + t * 0.5)
                + 0.143 * low
                + 0.275 * soot
            )
            hue = 0.014 * sin(x * 0.83 + y * 0.641 + z * 0.83)
            coat["shades"].extend(((0.392 + hue) * grime, 0.343 * grime, (0.293 - hue) * grime, 1))
            strip.append(tuple(pt - normal * (0.0036 + 0.0016 * grain)))
        rows.append(strip)
    loft(coat, "p2-weather", rows, closed=False, smooth=True)


def p2_stain(coat, root):
    part = finish(coat, "p2-formwork", root)
    colour = part.data.color_attributes.new(name="Finish", type="BYTE_COLOR", domain="POINT")
    colour.data.foreach_set("color", coat["shades"])
    tree = material("p2-weather").node_tree
    tint = tree.nodes.new(type="ShaderNodeVertexColor")
    tint.layer_name = "Finish"
    shader = next(v for v in tree.nodes if v.type == "BSDF_PRINCIPLED")
    tree.links.new(tint.outputs["Color"], shader.inputs["Base Color"])


def p2_foundation(root):
    # A continuous below-grade plinth ties the walls into the retained trench.
    s = skin()
    box(s, "p2-grey", (0, -14.974, 0.423), (46.332, 15.744, 0.83), bevel=0.058)
    box(s, "p2-grey", (0, -14.573, 2.356), (45.465, 14.98, 3.137), bevel=0.078)
    for k in range(16):
        x = (k - 7.5) * 2.84
        box(s, "p2-patch" if k % 4 else "p2-grey", (x, -22.076, 2.297), (2.815, 0.118, 2.912), bevel=0.015)
        box(s, "p2-salt", (x, -21.502, 3.917), (2.82, 1.371, 0.153), bevel=0.018)
        for d in (-1, 1):
            for j in range(3):
                bolt(s, "p2-dowel", 0, 22.11, 1.256 + j * 1.022, 0.037, 0.036, x + d * 1.066, 9)
    for d in (-1, 1):
        box(s, "p2-salt", (22.554 * d, -14.24, 3.953), (0.576, 13.264, 0.117), bevel=0.014)
        for k in range(7):
            box(s, "p2-grey", (d * 22.723, -8.22 - 2.115 * k, 2.346), (0.101, 2.094, 2.946), bevel=0.042)
    finish(s, "p2-foundation", root)


def p2_panel(s, key, p, q, b, c, inside):
    # Four ordered outside corners, plus the backing and a bevel. The
    # centroid calculation copes with trapezoidal panels on both hips.
    v = [Vector(x) for x in (p, q, b, c)]
    n = Vector(inside)
    mid = sum(v, Vector()) / 4
    rim = [a.lerp(mid, 0.017) for a in v]
    loft(
        s,
        key,
        [[tuple(p + t * n) for p in ring] for t, ring in ((0.103, v), (0.018, v), (0, rim))],
        caps=True,
        smooth=False,
    )
    if "coat" in s:
        p2_weather(s["coat"], rim, n)
    for u in (0.093, 0.907):
        for h in (0.21, 0.79):
            a = v[0].lerp(v[1], u).lerp(v[3].lerp(v[2], u), h)
            rod(s, "p2-dowel", a + 0.009 * n, a - 0.004 * n, 0.032, 8)
            rod(s, "p2-joint", a - 0.003 * n, a - 0.007 * n, 0.017, 6)


def p2_blocks(root):
    s = skin()

    # Bridge ledges, fascia and stepped shoulders. The very top of the
    # steel mount itself is not part of this file.
    def frame(z, front, r):
        w, d = p2_extent(z)
        return [(-w + r, -d + r, z), (w - r, -d + r, z), (w - r, -front, z), (-w + r, -front, z)]

    for a, b, y in ((4, 12.638, 5.71), (12.638, 20.823, 11.201)):
        loft(s, "p2-joint", [frame(z, y, 0.041) for z in (a, b)], caps=True, smooth=False)
    for d in (-1, 1):
        box(s, "p2-burn", (d * 10.19, -8.252, 12.667), (2.342, 5.367, 0.064), bevel=0.008)
        # Concrete spur returning along each cheek of the opening.
        rows = []
        for z in (12.556, 20.853):
            w, t = p2_extent(z)
            rows.append(
                [
                    (11.16 * d, -11.342, z),
                    (d * (w - 0.042), -11.342, z),
                    (d * (w - 0.042), -5.692, z),
                    (11.16 * d, -5.692, z),
                ][::d]
            )
        loft(s, "p2-cast", rows, caps=True, smooth=False)
    finish(s, "p2-footing", root)

    s = skin()
    s["coat"] = skin()
    s["coat"]["shades"] = []
    palette = ["p2-cast", "p2-sand", "p2-cast", "p2-patch", "p2-sand", "p2-salt", "p2-cast"]
    # Narrow cold joints, chamfered panels and cast form-tie recesses.
    for j in range(13):
        z0 = 4.018 + j * 1.297
        z1 = z0 + 1.267
        A, B = p2_extent(z0), p2_extent(z1)

        def offsets(w):
            expanded = [10.38 + (w - 10.38) * i / 3 for i in range(1, 4)]
            keys = [2.213, 6.212, 8.961, 10.38] + expanded
            return [-u for u in reversed(keys)] + keys

        low, high = offsets(A[0]), offsets(B[0])
        for k in range(len(low) - 1):
            x1, x2 = low[k] + 0.012, low[k + 1] - 0.012
            x3, x4 = high[k] + 0.012, high[k + 1] - 0.012
            key = palette[(j * 13 + k * 5 + j * k * 3) % 7]
            p2_panel(s, key, (x1, -A[1], z0), (x2, -A[1], z0), (x4, -B[1], z1), (x3, -B[1], z1), (0, 1, 0))
        for d in (-1, 1):
            for i in range(5):
                a, b = i / 5, (i + 1) / 5
                v = [
                    (d * A[0], -A[1] + (A[1] - 5.679) * a + 0.014, z0),
                    (d * A[0], -A[1] + (A[1] - 5.679) * b - 0.014, z0),
                    (d * B[0], -B[1] + (B[1] - 5.679) * b - 0.014, z1),
                    (d * B[0], -B[1] + (B[1] - 5.679) * a + 0.014, z1),
                ]
                p2_panel(s, palette[(i * 5 + j * 3 + 4) % 7], *v[::d], (-d, 0, 0))
        if j in (1, 4, 7, 10, 12):
            for d in (-1, 1):
                for u in (2.202, 6.223, 8.971, 10.38):
                    sb_line(
                        s, "p2-putty", (u * d, -A[1] - 0.012, z0), (u * d, -B[1] - 0.012, z1), 0.066, 0.048
                    )
    finish(s, "p2-sloped-panels", root)
    p2_stain(s["coat"], root)

    s = skin()
    for d in (-1, 1):
        # Curved fillet at the foot of the concrete wall.
        sb_line(s, "p2-salt", (d * 22.588, -20.943, 3.995), (d * 11.462, -14.152, 20.891), 0.168, 0.178)
        sb_line(s, "p2-grey", (d * 22.556, -5.575, 3.992), (d * 11.458, -5.575, 20.847), 0.286, 0.29)
        sb_line(s, "p2-salt", (d * 11.467, -14.22, 20.845), (d * 11.467, -5.611, 20.845), 0.155, 0.172)
        for y in (-11.272, -13.955):
            sb_line(
                s, "p2-salt", ((0 if y < -13 else 5.7 * d), y, 20.841), (d * 11.49, y, 20.841), 0.271, 0.167
            )
        box(s, "p2-grey", (d * 8.491, -12.712, 20.817), (5.423, 2.738, 0.066))
        box(s, "p2-cast", (d * 2.893, -13.595, 20.817), (5.778, 1.051, 0.066))
    finish(s, "p2-bunker-cap", root)


def p2_inner(root):
    s = skin()
    box(s, "p2-grey", (0, -6.418, 2.301), (66, 1.637, 3.392), bevel=0.032)
    box(s, "p2-patch", (0, -6.582, 3.875), (66, 2.248, 0.255), bevel=0.022)
    for d in (-1, 1):
        for i in range(6):
            x = d * (23.275 + 1.701 * i)
            box(s, "p2-salt", (x, -6.62, 4.117), (1.688, 2.141, 0.272), bevel=0.026)
        # Wear plates on the two triangular ends of the trench, each seam
        # following the pitch of the adjacent concrete cheek.
        for k in range(9):
            z = 4.018 + k * 1.876
            u = z + 1.859
            a, b = p2_extent(z)[0], p2_extent(u)[0]
            w = 11.166
            pts = [
                (d * w, -5.698, z),
                (d * (a - 0.093), -5.698, z),
                (d * (b - 0.095), -5.698, u),
                (d * w, -5.698, u),
            ]
            p2_panel(s, "p2-burn" if k % 3 else "p2-brown", *pts[::-d], (0, -1, 0))
            # Bright joins along the inner edges, darkened near the floor.
            for px in (w + 0.117, max(w + 0.193, b - 0.279)):
                bolt(s, "sb-shoe", 0, 5.588, z + 0.154, 0.043, 0.128, px * d)
    for j in range(6):
        z = 3.311 + j * 1.524
        for k in range(12):
            x = (k - 5.5) * 1.862
            box(
                s,
                "p2-burn" if (j + 2 * k) % 4 else "p2-char",
                (x, -5.632, z),
                (1.847, 0.177, 1.504),
                bevel=0.016,
            )
            for d in (-1, 1):
                for u in (-1, 1):
                    bolt(s, "p2-steel", 0, 5.521, z + 0.589 * d, 0.036, 0.061, x + u * 0.804, 8)
    # Battered strips around the two mouths and gutter wear plates.
    for i in range(32):
        x = (i - 15.5) * 2.055
        box(s, "p2-steel" if i % 3 else "p2-brown", (x, -5.566, 1.703), (2.039, 0.083, 1.889), bevel=0.021)
        if abs(x) > 22:
            box(s, "p2-steel", (x, -5.552, 3.251), (2.034, 0.106, 1.287), bevel=0.021)
        elif abs(x) > 11.58:
            box(s, "p2-burn", (x, -5.564, 3.262), (2.039, 0.109, 1.427), bevel=0.019)
    finish(s, "p2-steel-liner", root)
    # Model the visible faces of the deluge headers as linked assemblies.
    bank = node("p2-deluge-bank", root)
    s = skin()
    for j in range(2):
        z = 11.78 + j * 0.479
        rod(s, "sb-shadow", (-0.551, -5.412, z), (0.551, -5.412, z), 0.165, 20)
        for d in (-1, 1):
            rod(s, "p2-steel", (0.508 * d, -5.412, z), (0.55 * d, -5.412, z), 0.193, 20)
            for dx in (0.091, 0.274, 0.459):
                for r, size, h, key in (
                    (5.141, 0.077, 0.226, "sb-shoe"),
                    (5.12, 0.087, 0.061, "p2-spray"),
                    (5.108, 0.055, 0.022, "p2-seal"),
                ):
                    bolt(s, key, 0, r, z, size, h, dx * d, 14)
        box(s, "p2-char", (0, -5.548, z), (0.108, 0.39, 0.386), bevel=0.026)
    for k in range(4):
        x = (k - 1.5) * 0.27
        box(s, "p2-burn", (x, -5.41, 12.466), (0.258, 0.734, 0.069), bevel=0.019, tilt=-0.17)
    src = None
    for i in range(20):
        at = ((i - 9.5) * 1.101, 0, 0)
        if not src:
            src = finish(s, "p2-feed-01", bank, at)
        else:
            sb_link(src, bank, "p2-feed", i + 1, at)


def p2_vent(s, x, z, w, h, l, count):
    # Folded rain / blast shields interrupt the chamfered facade at two
    # scales. Model the louvres behind the lip instead of a solid dark panel.
    y = -p2_extent(z)[1] - 0.025
    back = -p2_extent(z + h)[1] + 0.069
    for d in (-1, 1):
        u = x + w * d / 2
        path = [(u, y - l, z), (u, back, z), (u, back, z + h)]
        loft(
            s,
            "p2-guard",
            [path[::d], [(a + d * 0.047, b, c) for a, b, c in path[::d]]],
            caps=True,
            smooth=False,
        )
    a = Vector((x, y - l, z))
    b = Vector((x, back, z + h))
    sb_line(s, "p2-vent", a, b, w + 0.079, 0.096)
    box(s, "p2-guard", (x, y - l, z - 0.129), (w + 0.107, 0.094, 0.331), bevel=0.021)
    box(s, "p2-char", (x, y - l - 0.058, z - 0.131), (w - 0.023, 0.029, 0.263), bevel=0.013)
    for j in range(count + 1):
        x1 = x + w * (j / count - 0.5)
        box(s, "p2-guard", (x1, y - l - 0.086, z - 0.137), (0.039, 0.084, 0.32), bevel=0.009)
    for j in range(3):
        box(s, "p2-brown", (x, y - l - 0.071, z - 0.203 + 0.073 * j), (w, 0.058, 0.025), tilt=0.433)
    for j in range(2):
        box(s, "p2-guard", (x, y - l - 0.112, z - 0.272 + 0.278 * j), (w + 0.053, 0.074, 0.043), bevel=0.008)


def p2_shelter(root):
    s = skin()
    for d in (-1, 1):
        # Recessed pair of grey doors and their shoulder surrounds.
        x = d * 4.212
        z = 8.928
        box(s, "p2-joint", (x, -20.161, 6.443), (3.944, 1.611, 4.89), bevel=0.041)
        box(s, "p2-seal", (x, -20.952, 6.426), (3.788, 0.16, 4.829), bevel=0.032)
        box(s, "p2-grey", (x, -21.141, 4.046), (3.972, 1.72, 0.093), bevel=0.024)
        box(s, "p2-steel", (x, -21.038, 6.487), (3.523, 0.113, 4.539), bevel=0.051)
        for u in (-1, 1):
            px = x + 1.799 * u
            box(s, "sb-shadow", (px, -21.063, 6.423), (0.073, 0.146, 4.743), bevel=0.014)
            for k in range(3):
                z1 = 4.633 + k * 1.847
                box(s, "p2-scuff", (px, -21.151, z1), (0.189, 0.083, 0.386), bevel=0.014)
                drum(s, "p2-steel", 0.038, z1 - 0.114, z1 + 0.114, 14, (px, -21.204, 0))
                for v in (-1, 1):
                    bolt(s, "p2-guard", 0, 21.19, z1 + v * 0.148, 0.014, 0.026, px)
            sb_line(s, "p2-putty", (x + 1.936 * u, -20.994, z), (x + 1.936 * u, -19.017, z), 0.128, 0.189)
        # Projecting lintel and a shadowed observation lens.
        box(s, "p2-cast", (x, -20.029, 9.073), (3.931, 2.043, 0.398), bevel=0.03)
        box(s, "p2-grey", (x, -20.991, 8.89), (3.932, 0.197, 0.112), bevel=0.012)
        bolt(s, "p2-joint", 0, 21.02, 9.01, 0.134, 0.097, x, 22)
        bolt(s, "sb-black", 0, 21.097, 9.01, 0.089, 0.052, x, 24)
        bolt(s, "sb-glass", 0, 21.131, 9.01, 0.057, 0.028, x, 24)
        sb_line(s, "p2-sand", (x, -21.027, 9.257), (x, -18.253, 10.869), 3.919, 0.123)
        p2_vent(s, d * 7.578, 9.264, 2.641, 2.047, 1.45, 5)
        p2_vent(s, d * 3.361, 18.832, 1.253, 1.943, 1.024, 3)
        p2_vent(s, d * 10.318, 17.866, 1.662, 1.716, 1.05, 4)
    # The central silver return runs down between the relief hoods.
    sections = [
        (13.416, 1.879, -17.018, -17.334),
        (19.475, 1.937, -14.479, -17.371),
        (19.74, 1.926, -14.346, -17.394),
        (20.717, 1.504, -14.127, -16.499),
        (20.968, 1.354, -14.115, -15.982),
    ]

    def row(z, w, b, f):
        return [
            (-w + 0.072, f, z),
            (w - 0.072, f, z),
            (w, f + 0.072, z),
            (w, b - 0.075, z),
            (w - 0.073, b, z),
            (0.074 - w, b, z),
            (-w, b - 0.075, z),
            (-w, f + 0.072, z),
        ]

    for a, b in zip(sections, sections[1:]):
        loft(s, "p2-guard" if b[0] < 20 else "p2-vent", [row(*a), row(*b)], caps=True, smooth=False)
        z, w, back, front = a
        box(s, "p2-steel", (0, front - 0.017, z + 0.008), (2 * w - 0.108, 0.032, 0.033))
        for x in (-w + 0.144, 0, w - 0.144):
            bolt(s, "sb-shoe", 0, -front + 0.009, z + 0.044, 0.017, 0.051, x, 8)
    for d in (-1, 1):
        sb_line(s, "sb-shoe", (d * 1.899, -17.332, 13.497), (d * 1.906, -17.377, 19.468), 0.048, 0.042)
        for j in range(16):
            bolt(s, "p2-steel", 0, 17.391, 13.58 + j * 0.37, 0.02, 0.011, d * 1.835, 8)
    finish(s, "p2-front-bunker", root)


def pad_two(root):
    p2_lining(root)
    p2_watershed(root)
    near = node("p2-seaward", root, hideOnInspection=True)
    p2_foundation(near)
    p2_blocks(near)
    p2_inner(near)
    p2_shelter(near)
    far = node("p2-towerward", root, az=pi)
    for child in near.children:
        if child["part"] != "p2-front-bunker":
            linked(child, far, child["part"] + "-back")
    s = skin()
    for sign in (-1, 1):
        p2_vent(s, sign * 6.187, 8.17, 1.768, 1.943, 1.183, 5)
        p2_vent(s, sign * 2.631, 16.27, 1.558, 2.453, 1.211, 4)
    finish(s, "p2-tower-vents", far)
