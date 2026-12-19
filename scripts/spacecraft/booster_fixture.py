"""Detachable fixture as photographed during the June 3, 2021 transfer."""

finishes.update(
    {
        "gusset-steel": ("ffffff", 0.432, 0.512),
        "fixture-post": ("302f34", 0.501, 0.448),
        "fixture-weld": ("54433c", 0.621, 0.397),
        "fixture-rust": ("7f4a30", 0.45, 0.526),
        "fixture-edge": ("895c43", 0.638, 0.493),
        "fixture-stroke": ("252630", 0.53, 0.298),
        "fixture-plating": ("3c414b", 0.611, 0.411),
        "harness": ("80d52f", 0.105, 0.432),
        "ladder": ("d8b339", 0.291, 0.442),
        "pad-yellow": ("ce8f41", 0.259, 0.528),
    }
)


def fixture_disk(s, key, r0, r1, z, h):
    b = min(0.015, h * 0.24)
    turn(
        s,
        key,
        [
            (r0, z - h / 2 + b),
            (r0 + b, z - h / 2),
            (r1 - b, z - h / 2),
            (r1, z - h / 2 + b),
            (r1, z + h / 2 - b),
            (r1 - b, z + h / 2),
            (r0 + b, z + h / 2),
            (r0, z + h / 2 - b),
            (r0, z - h / 2 + b),
        ],
        160,
    )


def fixture_bay(root):
    group = node("fixture-bays", root)
    s = skin()
    # One bay between adjacent radial rails. Chamfered flanges sandwich each web.
    lo = 0.244
    for z in (lo, 4.043):
        a = pi / 6 + pi / 2
        brace(s, "fixture-post", radial(0, 5.193, z), radial(pi / 3, 5.193, z), 0.292, 0.413, a)
        for k in (-1, 1):
            brace(
                s,
                "fixture-edge" if z == lo else "fixture-post",
                radial(0, 5.193, z + k * 0.202),
                radial(pi / 3, 5.193, z + k * 0.202),
                0.416,
                0.057,
                a,
                0.008,
            )
        plate(s, "fixture-post", 0, 5.284, z, 0.394, 0.486, 1.774, 0.018)
        plate(s, "fixture-post", 0, 5.36, z + 0.17, 0.682, 0.114, 1.794, 0.012)
        plate(s, "fixture-plating", 0, 5.36, z - 0.162, 0.587, 0.106, 1.784, 0.014)
    for d in (-1, 1):
        x = 0.188 * d
        brace(
            s, "fixture-post", radial(0, 5.42, 0.481, x), radial(0, 5.42, 3.928, x + d * 1.631), 0.366, 0.484
        )
        for side in (-1, 1):
            brace(
                s,
                "fixture-weld",
                radial(0, 5.42, 0.417, x + side * 0.174),
                radial(0, 5.42, 3.931, x + d * 1.631 + side * 0.174),
                0.039,
                0.564,
                0,
                0.007,
            )
        plate(s, "pad-yellow", 0, 5.42, 4.203, 0.347, 0.049, 0.652, 0.008, d * 1.822)
        brace(s, "fixture-post", radial(0, 2.641, 0.448, x), radial(0, 3.986, 4.044, x), 0.297, 0.402)
        brace(
            s,
            "fixture-plating",
            radial(0, 5.297, 0.492, x * 0.21),
            radial(0, 5.297, 3.946, x * 0.21),
            0.147,
            0.463,
        )
    plate(s, "fixture-rust", 0, 5.591, 0.511, 0.538, 0.83, 0.174, 0.013)
    plate(s, "fixture-post", 0, 5.697, 0.514, 0.427, 0.79, 0.085, 0.009)
    for d in (-1, 1):
        for j in range(4):
            bolt(s, "fixture-edge", 0, 5.722, 0.287 + j * 0.14, 0.038, 0.041, d * 0.128, 8)
    # Gusset plates on the upper support and the narrow connecting shoe.
    for d in (-1, 1):
        brace(
            s,
            "fixture-plating",
            radial(0, 4.473, 4.821, d * 0.223),
            radial(0, 4.473, 7.339, d * 1.268),
            0.314,
            0.402,
        )
        brace(
            s,
            "fixture-weld",
            radial(0, 4.473, 4.323, d * 0.491),
            radial(0, 4.473, 4.914, d * 0.352),
            0.16,
            0.499,
        )
    loft(
        s,
        "stand-edge",
        [
            [radial(0, 4.453 + y, z, x * w) for x, y in [(1, 0.061), (1, -0.061), (-1, -0.061), (-1, 0.061)]]
            for z, w in [(4.815, 0.218), (7.313, 1.264)]
        ],
        caps=True,
        smooth=False,
    )
    plate(s, "fixture-weld", 0, 4.54, 6.481, 1.875, 0.063, 0.119, 0.011)
    for z in (4.248, 4.523, 4.829):
        plate(s, "fixture-edge", 0, 4.448, z, 1.018, 0.049, 0.72, 0.008)
    plate(s, "fixture-post", 0, 4.462, 4.563, 0.93, 0.632, 0.241, 0.012)
    for j in range(5):
        plate(s, "fixture-plating", 0, 4.446, 4.563, 0.052, 0.635, 0.654, 0.008, (j - 2) * 0.223)
    for x in (-0.404, 0.404):
        drum(s, "steel", 0.041, 4.263, 4.314, 7, radial(0, 4.693, 0, x))
    for i in range(6):
        a = (i - 0.5) * tau / 36
        plate(s, "fixture-edge", a, 4.819, 7.661, 0.07, 0.56, 0.728, 0.008)
    for d in (-1, 1):
        for k in range(2):
            plate(s, "fixture-rust", 0, 4.996, 7.469 + k * 0.317, 0.04, 0.164, 0.131, 0.009, d * 0.427)
    part = finish(s, "fixture-frame", group)
    # Worn front of the triangular gusset. The angle iron on either
    # side shields the corners, while the welds discolour the plate.
    patch = skin()
    shades = []
    rows = []
    for j in range(65):
        f = j / 64
        z = 4.84 + 2.465 * f
        row = []
        for i in range(49):
            u = i / 24 - 1
            x = (0.213 + 1.042 * f) * u
            grain = (
                0.24 * sin(181 * x + 46 * z)
                + 0.22 * sin(71 * x - 25 * z)
                + 0.18 * cos(149 * z - x)
                + 0.17 * cos(6 * z - 18 * x)
            )
            wide = 0.543 + 0.31 * sin(x * 7 + sin(5.1 * z)) + 0.118 * cos(z * 9.4 + x) + 0.26 * grain
            heat = max(0, min(1, (1.33 - abs(z - 6.48) * 15))) + max(
                0, min(1, (abs(u) - 0.76 + grain * 0.12) * 6)
            )
            streak = max(0, min(1, (0.039 - abs(x + 0.342) + grain * 0.02) * 26)) if z > 6.44 else 0
            rust = min(1, (0.25 + wide * 0.371 + grain * 0.356) * heat + streak * 0.82)
            v = 0.063 + 0.049 * wide + 0.022 * grain
            shades.extend([v + 0.064 * rust, v * 1.05 - 0.012 * rust, v * 1.251 - 0.061 * rust, 1])
            row.append((x, -4.516 - 0.0012 * grain, z))
        rows.append(row)
    loft(patch, "gusset-steel", rows, closed=False)
    insert = finish(patch, "fixture-gusset", part)
    colors = insert.data.color_attributes.new(name="Mill scale", type="BYTE_COLOR", domain="POINT")
    colors.data.foreach_set("color", shades)
    tree = material("gusset-steel").node_tree
    color = tree.nodes.new(type="ShaderNodeVertexColor")
    color.layer_name = "Mill scale"
    shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    tree.links.new(color.outputs["Color"], shader.inputs["Base Color"])
    for i in range(1, 6):
        linked(part, group, "fixture-frame-" + str(i + 1)).rotation_euler.z = i * pi / 3


def rig_ram(center):
    s = skin()
    for r, lo, hi, key in (
        (0.382, 4.186, 4.453, "fixture-stroke"),
        (0.239, 4.446, 6.491, "fixture-stroke"),
        (0.254, 4.481, 4.873, "fixture-post"),
        (0.282, 4.877, 4.977, "fixture-stroke"),
        (0.267, 6.389, 6.552, "fixture-stroke"),
        (0.119, 6.55, 7.166, "rim"),
        (0.109, 7.122, 7.448, "test-shade"),
        (0.225, 7.106, 7.238, "test-rolled"),
        (0.181, 7.216, 7.781, "fixture-stroke"),
        (0.242, 7.749, 7.864, "fixture-post"),
        (0.213, 7.863, 7.932, "fixture-edge"),
    ):
        drum(s, key, r, lo, hi, 48, bevel=0.012)
    for z, r in ((4.453, 0.324), (4.976, 0.244), (6.55, 0.227), (7.235, 0.182), (7.852, 0.211)):
        for j in range(10):
            a = tau * j / 10
            drum(s, "titanium", 0.019, z - 0.01, z + 0.071, 6, radial(a, r, 0), 0.003)
    for d in (-1, 1):
        for j in range(2):
            a = d * (0.684 + j * 1.175)
            rod(s, "fixture-post", radial(a, 0.248, 4.977), radial(a, 0.248, 6.436), 0.019, 10)
    if not center:
        # Gauge stem and needle, hose tails, and the loop visible through the frame.
        for key, r, z, bore, span in (
            ("fixture-post", 0.293, 4.96, 0.056, 0.161),
            ("steel", 0.385, 4.96, 0.074, 0.069),
            ("ivory", 0.423, 4.96, 0.062, 0.014),
        ):
            bolt(s, key, 0, r, z, bore, span, 0, 24)
        rod(s, "fixture-weld", (-0.029, -0.434, 4.985), (0.017, -0.434, 4.948), 0.004, 7)
        pipe(
            s,
            "carbon",
            [
                (-0.174, -0.151, 6.231),
                (-0.357, -0.234, 6.229),
                (-0.459, -0.291, 6.093),
                (-0.508, -0.314, 5.82),
                (-0.427, -0.324, 5.537),
                (-0.299, -0.331, 5.417),
                (-0.105, -0.311, 5.237),
                (-0.106, -0.145, 4.877),
            ],
            0.013,
            8,
        )
        for d in (-1, 1):
            bolt(s, "fixture-weld", d * 0.761, 0.268, 6.226, 0.046, 0.106, 0, 6)
        band(s, "harness", 0.276, 5.642, 0.097, 48)
        for d in (-1, 1):
            plate(s, "harness", 0, 0.081, 5.642, 0.042, 0.098, 0.337, 0.007, d * 0.261)
        plate(s, "rim", 0, 0.288, 5.643, 0.129, 0.102, 0.064, 0.01)
        for d in (-1, 1):
            plate(s, "fixture-stroke", 0, 0.32, 5.645, 0.054, 0.061, 0.029, 0.006, d * 0.038)
        pipe(
            s,
            "carbon",
            [
                (0.206, 0.02, 6.147),
                (0.388, 0.02, 6.126),
                (0.474, 0.112, 5.893),
                (0.449, 0.228, 5.397),
                (0.327, 0.162, 5.156),
                (0.218, 0.149, 4.388),
            ],
            0.018,
            9,
        )
    return s


def booster_fixture(root):
    stand = node("test-stand", root)
    fixture_bay(stand)
    s = skin()
    # Two levels of radial supports. Keep open sightlines through the lower trusses.
    fixture_disk(s, "fixture-post", 1.839, 2.916, 0.28, 0.423)
    fixture_disk(s, "fixture-post", 0.441, 4.823, 4.091, 0.286)
    fixture_disk(s, "fixture-stroke", 2.873, 4.607, 3.876, 0.176)
    fixture_disk(s, "fixture-weld", 4.388, 4.821, 7.641, 0.565)
    for z in (7.377, 7.942):
        fixture_disk(s, "fixture-edge", 4.135, 5.173, z, 0.055)
    # Side rails on the upper deck, interrupting the ring in front of each web.
    for i in range(6):
        a = tau * i / 6
        arc = (a + 0.184, a + pi / 3 - 0.184)
        for z in (4.539, 4.808, 5.119):
            ring(s, "fixture-plating", 4.83, z, 0.024, 20, 8, arc=arc)
        for b in circle(*arc, 3):
            rod(s, "fixture-plating", radial(b, 4.829, 4.196), radial(b, 4.829, 5.122), 0.031, 10)
        # The upper ring sits over an external support in each bay.
        for z in (7.333, 7.915):
            plate(s, "fixture-post", a, 4.819, z, 0.759, 0.082, 1.242, 0.012)
        plate(s, "fixture-weld", a, 5.103, 7.636, 0.621, 0.517, 0.426, 0.016)
    # Stencilled index on the front bay, as seen in the close view of the lifting frame.
    for x in (-0.175, -0.075):
        rod(s, "ivory", radial(0, 5.326, 7.501, x - 0.021), radial(0, 5.326, 7.768, x + 0.024), 0.009, 8)
    for z in (7.588, 7.682):
        rod(s, "ivory", radial(0, 5.328, z, -0.243), radial(0, 5.328, z + 0.009, -0.019), 0.0083, 8)
    for x0, h0, x1, h1 in (
        (0.021, 7.713, 0.115, 7.784),
        (0.115, 7.784, 0.129, 7.517),
        (0.049, 7.51, 0.221, 7.516),
    ):
        rod(s, "ivory", radial(0, 5.327, h0, x0), radial(0, 5.327, h1, x1), 0.011, 8)
    for i in range(12):
        a = tau * i / 12
        for z in (0.053, 0.468):
            plate(s, "fixture-post", a, 3.353, z, 0.512, 0.086, 3.719, 0.009)
        plate(s, "fixture-weld", a, 3.353, 0.268, 0.121, 0.348, 3.569, 0.017)
        plate(s, "fixture-post", a, 3.343, 3.664, 0.236, 0.374, 2.881, 0.015)
    finish(s, "fixture-rings", stand)

    # The centre ram and eight perimeter cylinders are separate from the steelwork.
    cylinders = node("fixture-jacks", stand)
    finish(rig_ram(True), "central-jack", cylinders)
    master = finish(rig_ram(False), "outboard-jack", cylinders)
    for i in range(8):
        a = i * tau / 8
        obj = linked(master, cylinders, "outboard-jack-" + str(i + 1)) if i else master
        obj.location = radial(a, 1.65, 0)
        obj.rotation_euler.z = a
    s = skin()
    for j in range(8):
        a = tau * (j + 0.5) / 8
        for r in (1.865, 1.426):
            d = r * 0.4142 - 0.147
            plate(s, "harness", a, 0.924 * r, 5.644, 2 * d, 0.093, 0.027, 0.004)
    for i in range(4):
        a = tau * (i + 0.371) / 4
        for d in (-1, 1):
            rod(s, "oxide", radial(a, 2.243, 6.644, d * 0.257), radial(a, 2.243, 6.717, d * 0.257), 0.023, 8)
            rod(s, "ladder", radial(a, 2.243, 4.238, d * 0.257), radial(a, 2.243, 6.657, d * 0.257), 0.022, 8)
            pipe(
                s,
                "ladder",
                [
                    radial(a, 2.243, 4.897, d * 0.257),
                    radial(a, 2.364, 4.868, d * 0.257),
                    radial(a, 2.364, 6.387, d * 0.257),
                    radial(a, 2.243, 6.398, d * 0.257),
                ],
                0.012,
                7,
            )
        for j in range(7):
            h = 4.451 + j * 0.338
            rod(s, "ladder", radial(a, 2.243, h, -0.267), radial(a, 2.243, h, 0.267), 0.017, 9)
        # Loosely bent service hoses, drawn only as far as the deck.
        path = [
            radial(a + 0.089, 2.197 + h * 0.166, 4.284 + 2.102 * h, 0.135 * cos(6 * h))
            for h in circle(0, 1, 10)
        ]
        pipe(s, "carbon", path, 0.016, 8)
    # The dark shroud and short down-turned pipe are on opposite sides of the fixture.
    a = -1.107
    loft(
        s,
        "fixture-stroke",
        [
            [
                radial(a, r + 0.611 * cos(t) + 0.076 * sin(5 * t + z), z, 0.493 * sin(t))
                for t in circle(0, tau, 30)[:-1]
            ]
            for z, r in [
                (4.256, 3.771),
                (4.507, 3.524),
                (4.923, 3.401),
                (5.771, 3.141),
                (6.139, 3.096),
                (6.837, 3.328),
                (7.372, 3.311),
            ]
        ],
        caps=True,
    )
    pipe(
        s,
        "test-tack",
        [
            radial(1.201, 4.307, 7.271),
            radial(1.201, 5.422, 7.271),
            radial(1.201, 5.646, 7.109),
            radial(1.201, 5.646, 6.778),
        ],
        0.085,
        20,
    )
    ring(s, "titanium", 0.097, 6.777, 0.021, 30, 8, radial(1.201, 5.646, 0))
    finish(s, "fixture-ladders", stand)
    return stand
