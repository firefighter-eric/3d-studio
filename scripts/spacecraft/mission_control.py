"""Hawthorne mission control and its public gallery. Facing +Y from the floor.
The workstation grid reuses linked meshes. Dimensions estimated from photographs.
"""

finishes.update(
    {
        "mc-wall": ("eeede8", 0.028, 0.715),
        "mc-slab": ("a9a8a7", 0.094, 0.351),
        "mc-floor": ("717477", 0.044, 0.506),
        "mc-mat": ("3b4146", 0.113, 0.667),
        "mc-linen": ("d8d7cf", 0.074, 0.512),
        "mc-profile": ("555c62", 0.726, 0.325),
        "mc-screen": ("ffffff", 0.011, 0.391),
        "mc-monitor": ("161c22", 0.132, 0.373),
        "mc-light": ("fff4da", 0.08, 0.2),
        "mc-sea": ("5bbabd", 0.131, 0.214),
        "mc-glass": ("456879", 0.141, 0.144),
        "mc-blind": ("313d43", 0.346, 0.544),
        "mc-twill": ("262b31", 0.012, 0.796),
        "mc-mesh": ("373e44", 0.038, 0.653),
        "mc-blue": ("163552", 0.015, 0.45),
        "mc-signal": ("a8d7f7", 0.122, 0.212),
    }
)


def mc_shader(k):
    return next(n for n in material(k).node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def mc_light():
    for k, gain in [("mc-light", 3.25), ("mc-sea", 0.88), ("mc-signal", 0.59)]:
        m = mc_shader(k)
        m.inputs["Emission Color"].default_value = material(k).diffuse_color
        m.inputs["Emission Strength"].default_value = gain
    for k, alpha in [("mc-glass", 0.134), ("mc-blind", 0.593)]:
        m = material(k)
        m.diffuse_color = (*m.diffuse_color[:3], alpha)
        m.surface_render_method = "DITHERED"
        mc_shader(k).inputs["Alpha"].default_value = alpha
    tree = material("mc-screen").node_tree
    m = mc_shader("mc-screen")
    tex = tree.nodes.new(type="ShaderNodeTexImage")
    tex.image = bpy.data.images.load(MCC_SCREEN, check_existing=False)
    tex.image.pack()
    tex.location = (-697, 295)
    tree.links.new(tex.outputs["Color"], m.inputs["Base Color"])


def mc_plane(s, k, x, y, z, w, h, a=0):
    i = len(s["v"])
    for u, v in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
        s["v"].append((x + u * w * 0.5 * cos(a), y + u * w * 0.5 * sin(a), z + v * h * 0.5))
    face(s, k, list(range(i, i + 4)))


def mc_uv(obj, tiles):
    uv = []
    for item in tiles:
        x, y, w = (0, 0, 1) if item < 0 else ((item % 3) / 3, (2 - item // 3) / 3, 1 / 3)
        uv.extend([x, y, x + w, y, x + w, y + w, x, y + w])
    obj.data.uv_layers.new(name="Simulation").data.foreach_set("uv", uv)


def mc_console(parent):
    s = skin()
    # Two slanted silver display backs and a centred panel share one rail.
    box(s, "mc-linen", (0, 0, 0.759), (1.876, 0.924, 0.047), bevel=0.012)
    box(s, "mc-mat", (0, 0.379, 0.689), (1.68, 0.123, 0.129), bevel=0.011)
    for side in (-1, 1):
        x = side * 0.812
        for y in (-0.248, 0.248):
            drum(s, "sb-zinc", 0.037, 0.018, 0.749, 16, (x, y, 0), 0.005)
            drum(s, "seal", 0.048, 0, 0.033, 16, (x, y, 0), 0.006)
        box(s, "mc-profile", (x, 0, 0.086), (0.038, 0.52, 0.026))
    for i in (-1, 0, 1):
        a = -i * 0.291
        x, y = 0.588 * i, 0.256 - 0.087 * abs(i)

        def mount(k, dy, dz, w, l, h, b=0, dx=0):
            box(
                s,
                k,
                (x - dy * sin(a) + dx * cos(a), y + dy * cos(a) + dx * sin(a), 1.135 + dz),
                (w, l, h),
                a,
                b,
            )

        mount("mc-monitor", 0, 0, 0.591, 0.032, 0.348, 0.009)
        mount("mc-linen", 0.015, 0, 0.589, 0.022, 0.343, 0.008)
        mount("mc-profile", 0.037, -0.019, 0.232, 0.027, 0.142, 0.012)
        mount("sb-zinc", 0.057, -0.137, 0.043, 0.03, 0.327, 0.006)
        mount("mc-mat", 0.036, -0.342, 0.256, 0.204, 0.02, 0.008)
        mount("mc-sea", -0.017, -0.169, 0.02, 0.002, 0.004, 0, 0.242)
        for k in range(32):
            mount("mc-profile", 0.027, 0.069, 0.006, 0.002, 0.046, 0, (k - 15.5) * 0.011)
        pipe(
            s,
            "carbon",
            [
                (x, y + 0.05, 1.046),
                (x + 0.026, y + 0.115, 0.927),
                (x + 0.053, y + 0.085, 0.824),
                (x + 0.154, 0.416, 0.795),
            ],
            0.005,
            7,
        )
    # Keyboard, shortened final row, keypad, mouse wheel, tilted station phone.
    box(s, "mc-monitor", (0, -0.243, 0.793), (0.454, 0.154, 0.019), bevel=0.008)
    for j in range(6):
        for k in range(22):
            if j == 0 and 3 < k < 11:
                continue
            box(
                s,
                "mc-mat",
                ((k - 10.5) * 0.0201, -0.297 + j * 0.021, 0.809),
                (0.018, 0.018, 0.016),
                bevel=0.002,
            )
    box(s, "mc-profile", (-0.059, -0.297, 0.808), (0.142, 0.018, 0.016), bevel=0.003)
    box(s, "mc-mat", (0.413, -0.212, 0.784), (0.299, 0.241, 0.003))
    mouse = (0.39, -0.213, 0)
    turn(
        s,
        "mc-monitor",
        [(0.032, 0.787), (0.034, 0.794), (0.03, 0.811), (0.017, 0.823), (0, 0.825)],
        24,
        mouse,
    )
    s["v"][-97:] = [(x, mouse[1] + (y - mouse[1]) * 1.68, z) for x, y, z in s["v"][-97:]]
    rod(s, "mc-profile", (0.385, -0.19, 0.82), (0.395, -0.19, 0.82), 0.009, 14)
    box(s, "mc-monitor", (-0.513, -0.137, 0.824), (0.246, 0.197, 0.071), 0.13, 0.01, 0.289)
    box(s, "mc-signal", (-0.506, -0.122, 0.871), (0.101, 0.066, 0.009), 0.13, 0.003, 0.289)
    box(s, "mc-profile", (-0.599, -0.145, 0.86), (0.04, 0.227, 0.035), 0.13, 0.016, 0.242)
    for y in (-0.24, -0.052):
        box(s, "mc-mat", (-0.618 - 0.124 * y, y, 0.911 + 0.24 * y), (0.059, 0.058, 0.048), 0.13, 0.015, 0.241)
    for j in range(4):
        for k in range(3):
            box(
                s,
                "sb-zinc",
                (-0.518 + 0.018 * k, -0.221 + 0.013 * j, 0.84 + 0.004 * j),
                (0.013, 0.01, 0.009),
                0.13,
                0.002,
                0.28,
            )
    coil = [
        (
            -0.616 - i * 0.0011,
            -0.238 + 0.062 * sin(pi * i / 156) + 0.006 * cos(tau * i / 7),
            0.799 + 0.006 * sin(tau * i / 7),
        )
        for i in range(157)
    ]
    tube(
        s,
        "carbon",
        [(-0.588, -0.236, 0.841), *coil, (-0.792, -0.019, 0.79), (-0.625, -0.04, 0.824)],
        0.002,
        6,
    )
    box(s, "mc-monitor", (0.673, 0.019, 0.476), (0.163, 0.43, 0.401), bevel=0.013)
    for i in range(25):
        box(s, "seal", (0.671, -0.198, 0.307 + i * 0.009), (0.124, 0.005, 0.004))
    for i in range(3):
        pipe(
            s,
            "carbon",
            [
                (0.591 + i * 0.048, 0.337, 0.746),
                (0.604 + i * 0.041, 0.385, 0.429),
                (0.651 + i * 0.029, 0.242, 0.36),
            ],
            0.0065,
            7,
        )
    return finish(s, "mc-workstation-01", parent, monitors=3)


def mc_displays(parent, j):
    s = skin()
    for i in (-1, 0, 1):
        a = -i * 0.291
        mc_plane(
            s,
            "mc-screen",
            i * 0.588 + 0.017 * sin(a),
            0.256 - 0.087 * abs(i) - 0.017 * cos(a),
            1.135,
            0.575,
            0.324,
            a,
        )
    obj = finish(s, "mc-lcd-" + str(j), parent)
    mc_uv(obj, [(j + 3 * i) % 9 for i in range(3)])
    return obj


def mc_chair(parent):
    s = skin()
    # Five swept lower legs with two wheels apiece. The thin outer tubular
    # rails arc past the cushion into a gently concave mesh back.
    for j in range(5):
        a = j * tau / 5
        p = radial(a, 0.322, 0.069)
        pipe(
            s,
            "mc-profile",
            [radial(a, 0.029, 0.168), radial(a, 0.13, 0.151), radial(a, 0.279, 0.124), p],
            0.023,
            10,
        )
        for d in (-1, 1):
            b = a + 0.64
            pts = [(p[0] + cos(b) * d * x, p[1] + sin(b) * d * x, 0.037) for x in [0.005, 0.029, 0.031]]
            rod(s, "mc-monitor", pts[0], pts[1], 0.037, 16)
            rod(s, "mc-profile", pts[1], pts[2], 0.016, 12)
    for r, z, l, m in [
        (0.042, 0.12, 0.305, "mc-monitor"),
        (0.029, 0.298, 0.397, "steel"),
        (0.104, 0.385, 0.427, "seal"),
    ]:
        drum(s, m, r, z, l, 24, bevel=0.007)
    box(s, "mc-monitor", (0, -0.009, 0.424), (0.473, 0.468, 0.033), bevel=0.015)
    box(s, "mc-twill", (0, 0.008, 0.468), (0.514, 0.509, 0.074), bevel=0.033)

    def back(u, v):
        return (
            0.258 * u * (1 - 0.133 * v * v),
            -0.226 + 0.051 * u * u - 0.112 * v + 0.041 * sin(4.2 * v),
            0.472 + 0.584 * v - 0.019 * u**4,
        )

    for i in range(27):
        v = i / 27
        loft(
            s,
            "mc-twill" if i % 2 else "mc-mesh",
            [[back(u, t) for u in circle(-1, 1, 12)] for t in [v, v + 0.0371]],
            False,
        )
    for d in (-1, 1):
        x = d * 0.281
        pipe(
            s,
            "latch-alloy",
            [(d * 0.195, 0.018, 0.418), (x, 0, 0.472), (x, -0.079, 0.634), (x, -0.229, 0.681), back(d, 0.48)],
            0.016,
            10,
        )
        tube(s, "mc-monitor", [back(d, v) for v in circle(0, 1, 15)], 0.014, 10)
        box(s, "mc-monitor", (x, -0.041, 0.684), (0.059, 0.246, 0.038), bevel=0.014)
    tube(s, "latch-alloy", [back(u, 0.452) for u in circle(-1, 1, 21)], 0.024, 12)
    tube(s, "mc-monitor", [back(u, 1) for u in circle(-1, 1, 24)], 0.012, 10)
    return finish(s, "mc-seat-01", parent)


def mc_stations(room):
    desks = node("mc-floor-grid", room, (0, 0, 0.162), rows=4, seats=24)
    console = mc_console(desks)
    chair = mc_chair(desks)
    maps = [mc_displays(desks, j) for j in range(6)]
    for j in range(24):
        x = (j % 6 - 2.5) * 1.928
        y = -1.209 + 2.208 * (j // 6) + x * x * 0.026
        a = 0.052 * x
        desk = (
            console
            if j == 0
            else node("mc-workstation-" + str(j + 1).zfill(2), desks, data=console.data, monitors=3)
        )
        seat = chair if j == 0 else node("mc-seat-" + str(j + 1).zfill(2), desks, data=chair.data)
        glass = maps[(j + 5 * (j // 6)) % 6]
        display = glass if j < 6 else node("mc-lcd-" + str(j), desks, data=glass.data)
        for part in (desk, display):
            part.location = (x, y, 0)
            part.rotation_euler.z = a
        dist = 0.839 + 0.133 * sin(j * 4.1)
        seat.location = (x + sin(a) * dist + 0.06 * cos(j), y - cos(a) * dist, 0)
        seat.rotation_euler.z = a + 0.274 * cos(j * 4.1)


def mc_gallery(root):
    shell = skin()
    lobby = skin()
    box(lobby, "mc-slab", (0, -11.044, 0.075), (19.34, 14.158, 0.15), bevel=0.019)
    box(shell, "mc-slab", (0, 2.423, 0.075), (19.34, 12.776, 0.15), bevel=0.019)
    box(shell, "mc-floor", (0, 2.25, 0.156), (14.534, 12.447, 0.012))
    box(shell, "mc-wall", (0, 8.539, 4.666), (14.84, 0.27, 9.04), bevel=0.03)
    box(shell, "mc-mat", (0, 8.384, 0.235), (14.77, 0.053, 0.142))
    for i in range(13):
        for d in (-1, 1):
            box(shell, "sb-base", (8.426 * d, -3.827 + i, 0.151), (2.296, 0.008, 0.002))
    for i in range(16):
        box(lobby, "sb-base", (-9.071 + i * 1.212, -11.012, 0.15), (0.009, 14.133, 0.003))
    for j in range(12):
        y = -4.546 - 1.177 * j
        box(lobby, "sb-base", (0, y, 0.15), (19.32, 0.009, 0.003))
    finish(lobby, "mc-apron", root, hideOnInspection=True)
    for d in (-1, 1):
        x = d * 6.503
        box(shell, "mc-profile", (x, 8.371, 1.385), (1.296, 0.111, 2.493), bevel=0.026)
        box(shell, "sb-ivory", (x, 8.305, 1.354), (1.182, 0.033, 2.4), bevel=0.013)
        box(shell, "mc-glass", (x, 8.28, 1.744), (0.623, 0.014, 0.723))
        box(shell, "mc-sea", (x, 8.279, 2.818), (0.496, 0.177, 0.161), bevel=0.022)
        box(shell, "engine-alloy", (x + d * 0.521, 8.244, 1.202), (0.123, 0.121, 0.047), bevel=0.014)
        box(shell, "mc-monitor", (x - d * 0.793, 8.314, 3.172), (0.198, 0.188, 0.416), bevel=0.031)
    # The wall projection is a single panorama of nine invented data pages.
    box(shell, "mc-profile", (0, 8.328, 4.639), (10.946, 0.112, 6.211), bevel=0.032)
    finish(shell, "mc-foundation", root)
    screens = skin()
    mc_plane(screens, "mc-screen", 0, 8.254, 4.639, 10.861, 6.109)
    mc_uv(finish(screens, "mc-projection", root, demo=True), [-1])

    frame = skin()
    screen = skin()
    blind = skin()

    def wall(p, q, n):
        dx, dy = q[0] - p[0], q[1] - p[1]
        a = atan2(dy, dx)
        span = sqrt(dx * dx + dy * dy)
        x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        mc_plane(screen, "mc-glass", x, y, 4.591, span, 8.794, a)
        for i in range(n + 1):
            u, v = p[0] + dx * i / n, p[1] + dy * i / n
            box(frame, "mc-profile", (u, v, 4.627), (0.067, 0.124, 8.942), a, 0.009)
            box(frame, "sb-zinc", (u + 0.064 * sin(a), v - 0.064 * cos(a), 4.627), (0.042, 0.009, 8.942), a)
        for z, h in [(0.241, 0.131), (3.661, 0.053), (8.91, 0.159)]:
            box(frame, "mc-profile", (x, y, z), (span, 0.118, h), a, 0.006)
        box(frame, "mc-wall", (x, y, 9.106), (span + 0.109, 0.41, 0.439), a, 0.016)

    wall((-5.341, -3.912), (5.341, -3.912), 5)
    for d in (-1, 1):
        wall((5.341 * d, -3.912), (7.348 * d, -2.45), 2)
        wall((7.348 * d, -2.45), (7.348 * d, 8.396), 7)
        box(frame, "mc-wall", (8.818 * d, -4.096, 4.766), (0.49, 0.708, 9.233), bevel=0.032)
        box(frame, "mc-profile", (8.818 * d, -4.096, 0.301), (0.538, 0.745, 0.289), bevel=0.017)
    mc_plane(blind, "mc-blind", 0, -3.815, 7.037, 10.608, 3.495)
    box(frame, "sb-zinc", (0, -3.803, 5.296), (10.603, 0.062, 0.056))
    finish(frame, "mc-mullions", root, hideOnInspection=True)
    finish(screen, "mc-glazing", root, hideOnInspection=True, bays=23)
    finish(blind, "mc-shade", root, hideOnInspection=True)


def mc_services(root):
    s = skin()
    # The suspended roof grid leaves the atrium open along its cut edges.
    for y in (-3.86, 0.183, 4.189, 8.239):
        for z in (8.531, 9.187):
            sb_line(s, "sb-ivory", (-7.36, y, z), (7.36, y, z), 0.14, 0.211, True)
        for i in range(17):
            x = (i - 8.5) * 0.863
            h = 9.15 if i % 2 else 8.551
            sb_line(s, "sb-ivory", (x, y, h), (x + 0.863, y, 17.701 - h), 0.071, 0.083)
        for x in (-5.297, -2.714, 0, 2.714, 5.297):
            box(s, "mc-profile", (x, y, 8.352), (1.614, 0.323, 0.114), bevel=0.028)
            box(s, "mc-light", (x, y, 8.29), (1.57, 0.266, 0.029), bevel=0.014)
    for i in range(9):
        x = (i - 4) * 1.776
        sb_line(s, "sb-zinc", (x, -3.93, 9.341), (x, 8.394, 9.341), 0.134, 0.168, True)
    for x in (-6.039, 5.961):
        rod(s, "titanium", (x, -3.768, 8.105), (x, 8.321, 8.105), 0.258, 32)
        for i in range(14):
            y = -3.511 + i * 0.87
            rod(s, "sb-zinc", (x, y, 8.105), (x, y + 0.029, 8.105), 0.269, 28)
            box(s, "mc-profile", (x, y, 7.831), (0.309, 0.314, 0.102), bevel=0.017)
            for j in range(8):
                box(s, "sb-zinc", (x, y - 0.118 + 0.034 * j, 7.771), (0.282, 0.011, 0.038), tilt=0.38)
        for i in range(5):
            rod(
                s,
                "sb-cable",
                (x - 0.531 + i * 0.052, -3.768, 8.194),
                (x - 0.531 + i * 0.052, 8.244, 8.194),
                0.018,
                8,
            )
    for y in (-14.877, -13.541, -8.256, -5.566):
        sb_line(s, "sb-ivory", (-9.276, y, 9.169), (9.276, y, 9.169), 0.18, 0.268, True)
    for x in (-8.818, 8.818):
        box(s, "mc-wall", (x, -14.877, 4.773), (0.437, 0.562, 9.247), bevel=0.021)
        sb_line(s, "mc-wall", (x, -15.033, 9.402), (x, 8.53, 9.402), 0.438, 0.489)
    for x in (-8.818, 8.818):
        for y in (-14.877, -4.096):
            box(s, "mc-profile", (x, y, 0.279), (0.66, 0.819, 0.268), bevel=0.012)
            for d in (-1, 1):
                for j in range(4):
                    drum(s, "steel", 0.021, 0.412, 0.453, 6, (x + 0.286 * d, y + 0.186 * (j - 1.5), 0))
            box(s, "sb-zinc", (x, y, 8.966), (0.745, 0.911, 0.126), bevel=0.026)
            for d in (-1, 1):
                sb_line(s, "mc-profile", (x, y, 8.185), (x - d * 0.154, y + 0.99 * d, 9.313), 0.064, 0.114)
    for x in (-6.833, -4.891, -2.991, -0.991, 0.991, 4.891, 6.833):
        sb_line(s, "sb-zinc", (x, -14.877, 9.357), (x, -3.86, 9.357), 0.077, 0.118, True)
        for y in (-11.213, -7.107):
            for d in (-1, 1):
                rod(s, "mc-profile", (x, y + d * 0.714, 9.319), (x, y + d * 0.714, 8.749), 0.009, 8)
            box(s, "mc-profile", (x, y, 8.73), (0.14, 1.872, 0.093), bevel=0.018)
            box(s, "mc-light", (x, y, 8.672), (0.124, 1.768, 0.032), bevel=0.011)
    finish(s, "mc-trusses", root, hideOnInspection=True)


def mc_atrium(root):
    # At the near cut the low service counter faces the control room.
    s = skin()
    box(s, "mc-wall", (0, -17.91, 2.503), (19.32, 0.231, 4.694))
    for side in (-1, 1):
        x = side * 4.355
        box(s, "mc-profile", (x, -17.771, 2.129), (7.38, 0.082, 3.885))
        box(s, "mc-mat", (x, -17.704, 3.228), (6.62, 0.111, 1.142), bevel=0.04)
        box(s, "sb-ivory", (x, -17.1, 0.686), (7.153, 1.314, 1.045), bevel=0.038)
        box(s, "mc-monitor", (x, -17.106, 1.242), (7.263, 1.421, 0.081), bevel=0.027)
        for j in range(4):
            u = x + (j - 1.5) * 1.62
            box(s, "mc-monitor", (u, -17.598, 3.221), (1.553, 0.091, 0.967), bevel=0.019)
            for k in range(7):
                v = 3.562 - k * 0.11
                box(
                    s,
                    "mc-signal" if k == 0 else "sb-zinc",
                    (u - 0.121, -17.535, v),
                    (0.841 + 0.343 * sin(j + 3 * k), 0.026, 0.029),
                )
                box(s, "mc-sea", (u + 0.555, -17.535, v), (0.144, 0.022, 0.033))
            box(s, "mc-profile", (u, -17.131, 1.476), (0.234, 0.312, 0.468), bevel=0.03)
            box(s, "mc-monitor", (u, -16.921, 1.73), (0.542, 0.083, 0.308), bevel=0.022, tilt=-0.223)
            for k in range(3):
                drum(
                    s,
                    "mc-linen",
                    0.061,
                    1.282,
                    1.453 + k * 0.052,
                    16,
                    (u + 0.302 + 0.147 * k, -16.669, 0),
                    0.006,
                )
    for x in (-8.818, 0, 8.818):
        box(s, "mc-wall", (x, -16.877, 2.396), (0.701, 1.366, 4.477), bevel=0.053)
        box(s, "mc-profile", (x, -16.871, 0.249), (0.712, 1.369, 0.181))
    box(s, "mc-wall", (0, -17.013, 4.353), (19.252, 2.003, 0.841), bevel=0.066)
    box(s, "mc-light", (0, -16.148, 3.897), (17.19, 0.142, 0.084), bevel=0.019)
    # The upper gallery edge and the service side are a cut section. The
    # backs of the shutter panels and their access paths are estimates.
    box(s, "mc-mat", (0, -18.067, 0.266), (19.261, 0.088, 0.241))
    for x in (-9.342, -6.243, -3.112, 0, 3.112, 6.243, 9.342):
        box(s, "mc-profile", (x, -18.049, 2.491), (0.057, 0.083, 4.562))
        box(s, "mc-profile", (x, -16.282, 5.229), (0.062, 0.065, 1.04))
    for z in (4.841, 5.708):
        rod(s, "steel", (-9.444, -16.282, z), (9.444, -16.282, z), 0.036, 12)
    mc_plane(s, "mc-glass", 0, -16.282, 5.271, 18.683, 0.862)
    for d in (-1, 1):
        for a in (1.561, 7.8):
            x = d * a
            box(s, "mc-profile", (x, -18.048, 1.457), (1.572, 0.044, 2.607))
            for side in (-1, 1):
                u = x + side * 0.37
                box(s, "mc-slab", (u, -18.074, 1.439), (0.715, 0.039, 2.56), bevel=0.019)
                box(s, "mc-profile", (u, -18.101, 1.832), (0.465, 0.013, 0.688), bevel=0.009)
                box(s, "sb-glass", (u, -18.113, 1.832), (0.418, 0.012, 0.64), bevel=0.006)
                box(s, "mc-profile", (u, -18.118, 1.237), (0.62, 0.028, 0.064), bevel=0.008)
            box(s, "mc-light", (x, -18.072, 3.042), (0.726, 0.088, 0.094))
        for x in (3.94, 5.391):
            box(s, "mc-mat", (x * d, -18.045, 3.353), (1.287, 0.048, 0.732), bevel=0.021)
            for j in range(14):
                box(s, "mc-profile", (x * d, -18.076, 3.053 + j * 0.045), (1.251, 0.057, 0.028), tilt=0.313)
    finish(s, "mc-counter", root, hideOnInspection=True)


def mc_capsule(root):
    from mathutils import Matrix

    pod = node("mc-c101", root, sourceModel="dragon-c101", hideOnInspection=True)
    R = Matrix.Rotation(-0.013, 4, "Y") @ Matrix.Rotation(0.696, 4, "X") @ Matrix.Rotation(-0.055, 4, "Z")
    pod.matrix_basis = Matrix.Translation((2.288, -13.153, 6.463)) @ R @ Matrix.Translation((0, 0, -1.534))
    c101(pod, True)
    s = skin()
    for i, a in enumerate((-0.473, 2.317, 4.632)):
        x, y, z = pod.matrix_basis @ Vector(radial(a, 1.185, 2.857))
        b = -13.541 if y > -14.21 else -14.877
        rod(s, "mc-profile", (x, y, z), (x, b, 9.114), 0.012, 8)
        box(s, "mc-profile", (x, b, 9.147), (0.157, 0.206, 0.31), bevel=0.015)
    finish(s, "mc-hangers", root, hideOnInspection=True)


def hawthorne_control(root):
    mc_light()
    mc_gallery(root)
    mc_services(root)
    mc_stations(root)
    mc_capsule(root)
    mc_atrium(root)
