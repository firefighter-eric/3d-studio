"""November 2024 lunar Starship. External proportions taken from NASA mission art."""

finishes.update(
    {
        "moon-white": ("eeefef", 0.095, 0.32),
        "ablative-foot": ("383c41", 0.46, 0.52),
        "powder": ("dbdedd", 0.23, 0.405),
        "brushed-frame": ("d0d0cb", 0.46, 0.305),
        "window-light": ("ffecd2", 0.039, 0.19),
        "window-glass": ("e6ddcd", 0.08, 0.202),
        "pilot-blue": ("5dbcef", 0.125, 0.182),
        "agency-red": ("be1e22", 0.095, 0.31),
    }
)


def moon_profile(z):
    # Fit 25 silhouette widths at half metre intervals in the NASA surface
    # illustration. Interpolate squared diameter to round the tip and match
    # both slope and curvature at the cylindrical barrel.
    t = max(0, min(1, (52 - z) / 12.795))
    q = [0, 5.6729, 13.5603, 37.0997, 36.4628, 77.279, 81, 81, 81]
    while len(q) > 1:
        q = [a + t * (b - a) for a, b in zip(q, q[1:])]
    return sqrt(q[0]) * 0.5


def soft_outline(w, h, r, steps=7):
    path = []
    for i in range(4):
        for t in circle(i * pi / 2, (i + 1) * pi / 2, steps):
            path.append(
                (
                    (1 if i in (0, 3) else -1) * (w / 2 - r) + r * cos(t),
                    (1 if i in (0, 1) else -1) * (h / 2 - r) + r * sin(t),
                )
            )
    return path


def flush_panel(s, key, az, z, w, h, r, offset):
    # Each row follows the hull to keep the rounded corners bonded to the ogive.
    rows = []
    for high in (False, True):
        for t in circle(0, pi / 2, 8):
            u = t if high else t - pi / 2
            half = w / 2 - r + r * cos(u)
            j = z + (h / 2 - r) * (1 if high else -1) + r * sin(u)
            rows.append(
                [
                    radial(az + x / 4.5, moon_profile(j) + offset, j)
                    for x in circle(-half, half, max(4, int(w / 0.117)))
                ]
            )
    loft(s, key, rows, closed=False)


def observation_windows(ship):
    for key, tint, strength in (
        ("window-light", (1, 0.824, 0.591, 1), 0.33),
        ("window-glass", (1, 0.861, 0.681, 1), 0.214),
        ("pilot-blue", (0.158, 0.695, 1, 1), 0.45),
    ):
        shader = next(n for n in material(key).node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        shader.inputs["Emission Color"].default_value = tint
        shader.inputs["Emission Strength"].default_value = strength
    s = skin()
    for i in range(10):
        a = (i - 4.5) * 0.1437
        h = 41.155
        flush_panel(s, "titanium", a, h, 0.591, 1.115, 0.126, 0.012)
        flush_panel(s, "ceramic-black", a, h, 0.569, 1.094, 0.114, 0.025)
        for d in (-1, 1):
            flush_panel(
                s, "window-light" if d > 0 else "window-glass", a, h + d * 0.262, 0.488, 0.491, 0.077, 0.037
            )
        path = [
            radial(a + x / 4.5, moon_profile(h + z) + 0.031, h + z)
            for x, z in soft_outline(0.562, 1.081, 0.11, 5)
        ]
        tube(s, "seal", path + [path[0]], 0.014, 7)
        for d in (-1, 1):
            bolt(s, "titanium", a, moon_profile(h) + 0.034, h, 0.014, 0.01, 0.249 * d)
    finish(s, "split-crew-windows", ship, windows=10)


def mission_door(ship):
    s = skin()
    for a in (-0.848, 0.848):
        for key, offset, w, h in (("seam", 0.01, 3.075, 1.299), ("moon-white", 0.017, 3.035, 1.264)):
            flush_panel(s, key, a, 38.28, w, h, 0.115, offset)
    for key, offset, w, h in (("seal", 0.012, 3.127, 2.461), ("moon-white", 0.023, 3.087, 2.424)):
        flush_panel(s, key, 0, 36.457, w, h, 0.117, offset)
    flag(s, 0, 4.536, 37.064, 0.934)
    # Continuous tubular strokes trace the red logotype above the elevator.
    strokes = [
        [
            (0, 0),
            (0, 0.836),
            (0.043, 0.929),
            (0.137, 0.962),
            (0.212, 0.933),
            (0.258, 0.875),
            (0.673, 0.077),
            (0.776, 0.03),
            (0.87, 0.067),
            (0.906, 0.166),
            (0.906, 1),
        ],
        [(0, 0), (0.341, 0.884), (0.382, 0.95), (0.451, 0.98), (0.52, 0.95), (0.561, 0.884), (0.91, 0)],
        [
            (0.898, 0.93),
            (0.23, 0.93),
            (0.116, 0.906),
            (0.051, 0.817),
            (0.047, 0.708),
            (0.091, 0.613),
            (0.226, 0.549),
            (0.704, 0.455),
            (0.812, 0.414),
            (0.885, 0.31),
            (0.885, 0.191),
            (0.82, 0.097),
            (0.713, 0.059),
            (0, 0.059),
        ],
    ]
    for i, k in enumerate((0, 1, 2, 1)):
        path = [
            radial(((i - 1.5) * 0.55 + (u - 0.448) * 0.479) / 4.5, 4.546, 36.009 + 0.553 * v)
            for u, v in strokes[k]
        ]
        tube(s, "agency-red", path, 0.045, 12)
    for d in (-1, 1):
        tube(s, "brushed-frame", [radial(0, 4.503, lo, d * 0.55) for lo in (2.148, 35.174)], 0.022, 9)
        for z in (2.438, 31.411, 33.929, 35.023):
            plate(s, "seam", 0, 4.516, z, 0.071, 0.121, 0.047, 0.013, d * 0.556)
    for k, outline in enumerate(glyphs["X"]):
        decal(s, "carbon", 0, 4.55 + k * 0.002, 4.231, [((x - 0.528) * 0.935, y * 0.544) for x, y in outline])
    for z in (9.286, 38.035):
        plate(s, "brushed-frame", 0, 4.546, z, 0.963, 0.211, 0.168, 0.027)
        plate(s, "window-light", 0, 4.634, z, 0.868, 0.146, 0.024, 0.009)
    finish(s, "airlock-hatch-and-identification", ship)


def lunar_ports(ship):
    # The side ports are open through the white shell. Tile each angular
    # interval around an ellipse and continue the rim into a tapered recess.
    band_root = node("lunar-side-ports", ship)
    s = skin()
    z = 32.485
    half = 0.917
    radius = 4.5
    step = pi / 3
    pitch = 0.911
    for i in (-1, 0, 1):
        a = i * pitch / radius
        rim = []
        border = []
        for j in range(64):
            u = cos(tau * j / 64)
            v = sin(tau * j / 64)
            edge = max(abs(u), abs(v))
            border.append(radial(a + 0.5 * pitch * u / (edge * radius), radius, z + half * v / edge))
            rim.append(radial(a + 0.316 * u / radius, radius, z + 0.739 * v))
        loft(s, "carbon-satin", [border, rim])
        rows = [rim]
        for t, r, dz in (
            (0.99, 4.452, 0.01),
            (0.899, 4.331, 0.1),
            (0.781, 4.187, 0.144),
            (0.708, 4.109, 0.188),
        ):
            rows.append(
                [
                    radial(a + t * 0.316 * cos(tau * j / 64) / 4.5, r, z + dz + t * 0.739 * sin(tau * j / 64))
                    for j in range(64)
                ]
            )
        loft(s, "engine-alloy", rows[:2])
        loft(s, "ceramic-black", rows[1:])
        face(s, "shadow", list(range(len(s["v"]) - 64, len(s["v"]))))
        tube(s, "seal", rim + [rim[0]], 0.017, 9)
    for d in (-1, 1):
        arc = sorted([d * 1.5 * pitch / 4.5, d * step / 2])
        band(s, "carbon-satin", radius, z, 2 * half, 18, arc)
    group = finish(s, "side-cluster-1", band_root, az=step * 0.5, ports=3)
    for k in range(1, 6):
        linked(group, band_root, "side-cluster-" + str(k + 1)).rotation_euler.z = (k + 0.5) * step
    s = skin()
    for i in range(6):
        if i in (0, 3):
            band(s, "moon-white", 4.51, z, 2 * half + 0.018, 42, (i * step - 0.126, i * step + 0.126))
        else:
            plate(s, "pilot-blue" if i < 3 else "red", i * step, 4.517, z, 0.077, 0.439, 0.044, 0.018)
    finish(s, "approach-lights", band_root)


def lunar_legs(ship):
    s = skin()
    # The dark tapered fairing has radiused upper and lower transitions.
    rows = []
    for z, w in [
        (3.393, 1.965),
        (3.46, 1.803),
        (3.52, 1.715),
        (3.631, 1.623),
        (3.741, 1.579),
        (3.917, 1.548),
        (9.166, 0.955),
        (9.272, 0.924),
        (9.357, 0.862),
        (9.425, 0.771),
        (9.449, 0.666),
    ]:
        rows.append([radial(t / 4.5, 4.514, z) for t in circle(-w, w, 36)])
    loft(s, "ceramic-black", rows, closed=False)
    p = radial(0, 4.766, 8.513)
    q = radial(0, 8.719, 0.411)
    foot = (0, -8.719, 0)
    for d in (-1, 1):
        brace(
            s, "carbon", radial(0, 4.388, 8.945, 0.257 * d), radial(0, 4.79, 8.465, 0.257 * d), 0.113, 0.442
        )
        plate(s, "ablative-foot", 0, 4.54, 8.339, 0.105, 0.734, 0.223, 0.038, 0.259 * d)
        for z in (8.081, 8.229):
            bolt(s, "steel", 0, 4.652, z, 0.037, 0.016, 0.259 * d)
    axle(s, 0, 4.766, 8.513, 0.737, 0.17, "carbon")
    sleeved(
        s,
        p,
        q,
        0.197,
        [
            ("carbon-satin", 0, 0.087, 0.806),
            ("engine-alloy", 0.037, 0.067, 1.052),
            ("carbon", 0.063, 0.679, 1.017),
            ("ablative-foot", 0.663, 0.688, 1.063),
            ("carbon-satin", 0.68, 0.89, 0.981),
            ("carbon", 0.857, 0.885, 1.105),
            ("titanium", 0.879, 0.891, 1.08),
            ("ablative-foot", 0.89, 0.982, 0.814),
            ("carbon", 0.963, 1, 0.864),
        ],
    )
    for t in (0.13, 0.558, 0.806):
        sleeved(s, p, q, 0.208, [("seal", t, t + 0.006, 1.009)])
    axle(s, 0, 8.719, 0.411, 0.437, 0.124, "engine-alloy")
    for d in (-1, 1):
        a = d * 0.264
        p0 = radial(a, 4.542, 2.16)
        p1 = radial(0, 8.23, 1.407, 0.135 * d)
        plate(s, "carbon-satin", a, 4.546, 2.169, 0.344, 0.431, 0.181, 0.031)
        axle(s, a, 4.65, 2.16, 0.301, 0.094)
        sleeved(
            s,
            p0,
            p1,
            0.087,
            [
                ("carbon", 0, 1, 0.849),
                ("engine-alloy", 0.014, 0.072, 1.126),
                ("carbon-satin", 0.071, 0.738, 1.029),
                ("titanium", 0.729, 0.753, 1.049),
                ("carbon", 0.918, 0.985, 1.081),
            ],
        )
    axle(s, 0, 8.23, 1.407, 0.533, 0.095, "carbon-satin")
    turn(
        s,
        "ablative-foot",
        [
            (0, 0.012),
            (0.565, 0.012),
            (0.721, 0.116),
            (0.879, 0.157),
            (0.868, 0.18),
            (0.683, 0.126),
            (0.425, 0.083),
            (0.346, 0.099),
            (0.173, 0.305),
            (0.173, 0.442),
            (0, 0.442),
        ],
        84,
        foot,
    )
    ring(s, "steel", 0.867, 0.162, 0.023, 96, 9, foot)
    ring(s, "carbon", 0.553, 0.013, 0.013, 84, 8, foot)
    ring(s, "titanium", 0.339, 0.102, 0.017, 68, 8, foot)
    for i in range(12):
        a = tau * i / 12
        at = (0.386 * sin(a), -8.719 - 0.386 * cos(a), 0)
        drum(s, "engine-alloy", 0.025, 0.091, 0.113, 6, at)
    part = finish(s, "lunar-leg-1", ship, az=pi / 4, articulation="lunar-leg")
    for i in range(1, 4):
        linked(part, ship, "lunar-leg-" + str(i + 1)).rotation_euler.z = pi / 4 + i * pi / 2


def elevator(ship):
    # A removable cage follows the tested open truss prototype. The lifting
    # lines all share an origin at the head beam so both poses stay connected.
    frame = "powder"
    s = skin()
    for d in (-1, 1):
        x = d * 1.107
        for z in (0.05, 2.239):
            box(s, frame, (0, x, z), (2.268, 0.077, 0.099), bevel=0.011)
            box(s, frame, (x, 0, z), (0.077, 2.168, 0.099), bevel=0.011)
        for y in (-1.087, 1.087):
            box(s, frame, (x, y, 1.139), (0.079, 0.079, 2.236), bevel=0.014)
            for z in (0.163, 1.287, 2.17):
                plate(s, "brushed-frame", 0, -y + 0.044, z, 0.073, 0.141, 0.013, 0.005, x)
                for dz in (-0.039, 0.039):
                    bolt(s, "engine-alloy", 0, -y + 0.05, z + dz, 0.012, 0.008, x)
        for z in (0.17, 1.159):
            box(s, frame, (x, 0, z), (0.039, 2.19, 0.07), bevel=0.01)
            box(s, frame, (0, x, z), (2.19, 0.039, 0.07), bevel=0.01)
        for v in (-1, 1):
            brace(
                s,
                frame,
                (x + 0.012 * v, -1.072, 0.652 - 0.49 * v),
                (x + 0.012 * v, 1.072, 0.652 + 0.49 * v),
                0.021,
                0.052,
                b=0.004,
            )
        rod(s, "seal", (x, -1.081, 1.221), (x, 1.081, 1.221), 0.021, 14)
        # A rail hinge, hand latch and cable guide on each gate.
        for z in (0.248, 1.082):
            drum(s, "titanium", 0.029, z - 0.061, z + 0.061, 24, (1.052, x, 0), 0.004)
        plate(s, "engine-alloy", 0, x, 1.178, 0.179, 0.044, 0.056, 0.005, -0.963)
        for v in (-1, 1):
            rod(s, "steel", (0.375 * d, 0.353 * v, 2.235), (0.375 * d, 0.353 * v, 2.321), 0.026, 14)
            drum(s, "titanium", 0.053, 2.287, 2.316, 20, (0.375 * d, 0.353 * v, 0), 0.007)
        box(s, frame, (0.375 * d, 0, 2.239), (0.075, 2.208, 0.099), bevel=0.01)
    # Expanded metal gates and floor are open meshes, including from below.
    for x in circle(-1.044, 1.044, 38):
        for y in (-1.112, 1.112):
            rod(s, "brushed-frame", (x, y, 0.189), (x, y, 1.145), 0.004, 6)
    for z in circle(0.204, 1.121, 17):
        for y in (-1.106, 1.106):
            rod(s, "brushed-frame", (-1.08, y, z), (1.08, y, z), 0.004, 6)
    for u in circle(-1.063, 1.063, 62):
        box(s, "brushed-frame", (u, 0, 0.094), (0.007, 2.168, 0.026))
        box(s, "brushed-frame", (0, u, 0.104), (2.168, 0.007, 0.012))
    for u in (-0.544, 0, 0.544):
        box(s, frame, (u, 0, 0.043), (0.064, 2.178, 0.082), bevel=0.007)
    box(s, frame, (0, 0, 0.044), (2.165, 0.059, 0.084), bevel=0.007)
    box(s, "seam", (0.943, -1.091, 1.388), (0.284, 0.129, 0.365), bevel=0.018)
    plate(s, "carbon-satin", 0, 1.16, 1.41, 0.251, 0.239, 0.015, 0.005, 0.943)
    for i, c in enumerate(("red", "pilot-blue", "window-light")):
        bolt(s, c, 0, 1.171, 1.393, 0.024, 0.026, 0.871 + 0.07 * i, 24)
    for x in (0.879, 0.992):
        plate(s, "ivory", 0, 1.169, 1.481, 0.09, 0.012, 0.008, 0.003, x)
    finish(s, "lift-car", ship, (0, -5.89, 0.18))
    s = skin()
    for d in (-1, 1):
        for v in (-1, 1):
            rod(s, "steel", (0.375 * d, 0.353 * v, 0), (0.375 * d, 0.353 * v, -35.81), 0.015, 14)
    finish(s, "hoist-lines", ship, (0, -5.89, 38.28))
    s = skin()
    for d in (-1, 1):
        box(s, frame, (0.375 * d, -5.343, 38.329), (0.146, 2.07, 0.143), bevel=0.023)
        brace(s, "brushed-frame", (0.375 * d, -4.437, 38.788), (0.375 * d, -6.153, 38.383), 0.08, 0.103)
        for v in (-1, 1):
            axle(s, 0, 5.89 + v * 0.353, 38.31, 0.206, 0.069, "titanium", 0.375 * d)
    box(s, frame, (0, -6.249, 38.347), (0.724, 0.133, 0.115), bevel=0.013)
    box(s, "engine-alloy", (0, -4.637, 38.403), (0.571, 0.37, 0.306), bevel=0.041)
    finish(s, "davit", ship)


def lunar_lander(root):
    ship = node("lander", root)
    s = skin()
    turn(s, "moon-white", [(4.497, 3.406), (4.5, 3.444), (4.5, 31.568)], 192)
    turn(
        s,
        "moon-white",
        [(4.5, 33.402)] + [(moon_profile(z), z) for z in [52 - 12.795 * t * t for t in circle(1, 0, 164)]],
        192,
    )
    for z in (3.408, 31.568, 33.401, 39.205):
        ring(s, "powder", 4.496, z, 0.012, 192)
    for i in range(1, 16):
        band(s, "powder", 4.503, 3.433 + i * 1.798, 0.007, 192)
    for i in range(8):
        a = (i + 0.5) * pi / 4
        for z in (10.51, 17.663, 24.849, 30.243, 39.542):
            flush_panel(s, "powder", a, z, 0.213, 0.111, 0.042, 0.009)
            bolt(s, "seam", a, moon_profile(z) + 0.01, z, 0.022, 0.007, 0, 18)
    turn(
        s,
        "carbon-satin",
        [(4.367, 1.946), (4.459, 1.946), (4.49, 1.973), (4.498, 1.997), (4.498, 3.426)],
        192,
    )
    turn(s, "ablative-foot", [(4.359, 4.99), (4.372, 2.025), (4.397, 1.953)], 192)
    ring(s, "titanium", 4.44, 1.957, 0.021, 192)
    ring(s, "engine-alloy", 4.361, 2.251, 0.036, 192)
    drum(s, "carbon", 4.382, 4.905, 5.037, 156)
    for k in range(48):
        a = k * tau / 48
        plate(s, "engine-alloy", a, 4.33, 3.459, 0.047, 2.879, 0.075, 0.008)
        for t in (1.992, 2.291):
            bolt(s, "titanium", a, 4.497, t, 0.035, 0.023)
    for r, phase in ((1.09, 0), (2.98, 0.5)):
        for k in range(3):
            a = tau * (k + phase) / 3
            drum(s, "titanium", 0.481, 4.623, 4.968, 46, radial(a, r, 0), 0.055)
            ring(s, "steel", 0.462, 4.691, 0.023, 50, 8, radial(a, r, 0))
    finish(s, "lunar-shell", ship)
    ship_engines(node("engine-bay", ship, (0, 0, 1.87)))
    observation_windows(ship)
    mission_door(ship)
    lunar_ports(ship)
    lunar_legs(ship)
    elevator(ship)
