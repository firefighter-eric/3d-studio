"""Shared furniture and original simulation graphics for Flight 16 interiors."""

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


def mc_chair(parent, alloy="latch-alloy"):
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
            alloy,
            [(d * 0.195, 0.018, 0.418), (x, 0, 0.472), (x, -0.079, 0.634), (x, -0.229, 0.681), back(d, 0.48)],
            0.016,
            10,
        )
        tube(s, "mc-monitor", [back(d, v) for v in circle(0, 1, 15)], 0.014, 10)
        box(s, "mc-monitor", (x, -0.041, 0.684), (0.059, 0.246, 0.038), bevel=0.014)
    tube(s, alloy, [back(u, 0.452) for u in circle(-1, 1, 21)], 0.024, 12)
    tube(s, "mc-monitor", [back(u, 1) for u in circle(-1, 1, 24)], 0.012, 10)
    return finish(s, "mc-seat-01", parent)
