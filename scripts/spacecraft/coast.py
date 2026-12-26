"""Boca Chica service road and tidal flats. Editable terrain between sites.

World origin is the Pad 2 vehicle. Model origin is the centre of the survey
window, 12 m below grade. One consistent scale along the entire coast.
A generated elevation raster and original albedo share the same map domain.
"""

finishes.update(
    {
        "bc-flats": ("ffffff", 0.016, 0.824),
        "bc-dirt": ("847566", 0.015, 0.904),
        "bc-shoulder": ("b2a58e", 0.019, 0.86),
        "bc-stripe": ("c39a3e", 0.011, 0.738),
        "bc-chalk": ("d6d0b4", 0.036, 0.73),
        "bc-asphalt": ("696b68", 0.025, 0.837),
        "bc-concrete": ("aea89d", 0.035, 0.76),
        "bc-seal": ("5a5953", 0.033, 0.821),
        "bc-fence": ("545b5a", 0.479, 0.513),
        "bc-cabinet": ("c2c3bc", 0.29, 0.42),
        "bc-rail": ("9b9a90", 0.647, 0.432),
        "bc-gate": ("3d4445", 0.531, 0.382),
        "bc-flag": ("be682f", 0.143, 0.474),
        "bc-salt": ("ae9d74", 0.001, 0.827),
        "bc-field": ("747246", 0.011, 0.862),
        "bc-oak": ("525931", 0.019, 0.871),
        "bc-rush": ("8d8656", 0.004, 0.9),
        "bc-break": ("b0c1bb", 0.068, 0.375),
        "bc-foam": ("d7d9ce", 0.002, 0.61),
        "bc-wake": ("537982", 0.104, 0.328),
        "bc-bay": ("415f6c", 0.116, 0.341),
        "bc-glare": ("78989e", 0.147, 0.313),
        "bc-reflector": ("e5dcc6", 0.216, 0.336),
        "bc-stanchion": ("464642", 0.056, 0.795),
        "bc-blue": ("344450", 0.548, 0.283),
    }
)

BC_CO = cos(COAST["yaw"])
BC_SI = sin(COAST["yaw"])
BC_U = -1120
BC_V = -60
BC_GRADE = 12
BC_TIDE = 9.84


def bc_window(u, v, h):
    # Return a point in the model frame, in metres.
    return ((u - BC_U) * BC_CO - (v - BC_V) * BC_SI, (u - BC_U) * BC_SI + (v - BC_V) * BC_CO, h)


def bc_local(x, y, h):
    return (x - BC_U * BC_CO + BC_V * BC_SI, y - BC_U * BC_SI - BC_V * BC_CO, h)


def bc_fract(a):
    t = sin(a * 45.918 + 7.41) * 22414.9764
    return t - int(t) + (1 if t < 0 else 0)


def bc_cut(quad, cx, cy, theta, xlen, ylen):
    # Remove only the *inside* of a rotated rectangle from each convex
    # face, so neither sunken flame trench is bridged by the ground.
    keep = []
    a, b = cos(theta), sin(theta)
    piece = quad
    for u, v, w in [(a, b, xlen), (-a, -b, xlen), (-b, a, ylen), (b, -a, ylen)]:
        if not piece:
            break
        prev = piece[-1]
        last = u * (prev[0] - cx) + v * (prev[1] - cy) - w
        outer, inner = [], []
        for pt in piece:
            dist = u * (pt[0] - cx) + v * (pt[1] - cy) - w
            if (dist > 0) != (last > 0):
                t = last / (last - dist)
                cut = (prev[0] + t * (pt[0] - prev[0]), prev[1] + t * (pt[1] - prev[1]), 11.96)
                inner.append(cut)
                outer.append(cut)
            if dist > 0:
                outer.append(pt)
            else:
                inner.append(pt)
            prev, last = pt, dist
        if len(outer) >= 3:
            keep.append(outer)
        piece = inner
    return keep


def bc_terrain(root):
    cols, rows = COAST["cols"], COAST["rows"]
    relief = bpy.data.images.load(COAST["relief"], check_existing=False)
    relief.colorspace_settings.name = "Non-Color"
    samples = [0.0] * (len(cols) * len(rows) * 4)
    relief.pixels.foreach_get(samples)
    s = skin()
    grass = []
    uv = []
    n = len(cols)
    for j, v in enumerate(rows):
        for i, u in enumerate(cols):
            k = j * n + i
            z = 9.68 + 0.02 * round(255 * samples[4 * k])
            s["v"].append((u * BC_CO - v * BC_SI, v * BC_CO + u * BC_SI, z))
            uv.extend(((u + 3840) / 5440, (v + 1404) / 2688))
            if 0.46 < samples[4 * k + 2] < 0.78:
                grass.append((k, u, v, z))
    # 11.96 m leaves four centimetres under adjacent facility slabs.
    cuts = [(0, 0, 0, 33.02, 6.813), (352.149, 29.786, 0.735, 33.32, 9.32)]
    for j in range(len(rows) - 1):
        for i in range(n - 1):
            k = j * n + i
            corners = [k, k + 1, k + n + 1, k + n]
            x, y, z = s["v"][k]
            hole = None
            if -49 < x < 49 and -27 < y < 27:
                hole = cuts[0]
            if 303 < x < 400 and -19 < y < 78:
                hole = cuts[1]
            if hole:
                polys = bc_cut([s["v"][h] for h in corners], *hole)
                for poly in polys:
                    start = len(s["v"])
                    for px, py, h in poly:
                        s["v"].append((px, py, h))
                        uv.extend(
                            ((px * BC_CO + py * BC_SI + 3840) / 5440, (py * BC_CO - px * BC_SI + 1404) / 2688)
                        )
                    face(s, "bc-flats", list(range(start, start + len(poly))), True)
            else:
                face(s, "bc-flats", corners, True)
    rootPoint = bc_local(0, 0, 0)
    terrain = finish(s, "bc-estuary", root, rootPoint, level=BC_TIDE, datum=BC_GRADE, channels=2)
    mesh = terrain.data
    layer = mesh.uv_layers.new(name="Survey").data
    texcoords = []
    for loop in mesh.loops:
        i = 2 * loop.vertex_index
        texcoords.extend((uv[i], uv[i + 1]))
    layer.foreach_set("uv", texcoords)
    tree = material("bc-flats").node_tree
    shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    for source in ("plate", "orm"):
        image = bpy.data.images.load(COAST[source], check_existing=False)
        image.pack()
        texture = tree.nodes.new(type="ShaderNodeTexImage")
        texture.image = image
        if source == "plate":
            texture.location = (-725, 350)
            tree.links.new(texture.outputs["Color"], shader.inputs["Base Color"])
        else:
            texture.location = (-925, -75)
            image.colorspace_settings.name = "Non-Color"
            split = tree.nodes.new(type="ShaderNodeSeparateColor")
            split.location = (-592, -75)
            tree.links.new(texture.outputs["Color"], split.inputs["Color"])
            tree.links.new(split.outputs["Green"], shader.inputs["Roughness"])
            tree.links.new(split.outputs["Blue"], shader.inputs["Metallic"])
    # Close sides of the map block and both apertures below grade.
    base = skin()
    border = (
        list(range(n - 1))
        + [i * n + n - 1 for i in range(len(rows) - 1)]
        + list(range(len(rows) * n - 1, (len(rows) - 1) * n, -1))
        + [i * n for i in range(len(rows) - 1, 0, -1)]
    )
    rim = [s["v"][k] for k in border]
    loft(base, "bc-dirt", [[(x, y, 0) for x, y, z in rim], rim], smooth=False)
    box(base, "bc-dirt", (-862.516, -716.985, 0.16), (5440, 2688, 0.32), COAST["yaw"])
    for cx, cy, t, w, d in cuts:
        box(base, "bc-seal", (cx, cy, 7.82), (2 * w, 2 * d, 0.28), t)
        for k in (-1, 1):
            box(
                base,
                "bc-concrete",
                (cx - (d + 0.05) * k * sin(t), cy + (d + 0.05) * k * cos(t), 9.94),
                (w * 2, 0.1, 4.013),
                t,
            )
            box(
                base,
                "bc-concrete",
                (cx + (w + 0.05) * k * cos(t), cy + (w + 0.05) * k * sin(t), 9.94),
                (0.1, d * 2, 4.013),
                t,
            )
    finish(base, "bc-cut-banks", root, rootPoint)
    return grass


def bc_sheet(s, key, p0, p1, t0, t1, lo, hi, z1, z2):
    def point(p, t, w, h):
        return (p[0] - t[1] * w, p[1] + t[0] * w, h)

    i = len(s["v"])
    s["v"].extend(
        (point(p0, t0, lo, z1), point(p1, t1, lo, z2), point(p1, t1, hi, z2), point(p0, t0, hi, z1))
    )
    face(s, key, [i, i + 1, i + 2, i + 3])


def bc_highway(root):
    # Cross-fall and two shoulders follow the smoothed centreline. Use
    # shared tangent normals at bends to keep the asphalt seams closed.
    course = COAST["road"][:-4]
    normals = []
    for i, p in enumerate(course):
        a = course[max(0, i - 1)]
        b = course[min(len(course) - 1, i + 1)]
        normals.append(Vector((b[0] - a[0], b[1] - a[1])).normalized())
    s = skin()
    high = 12.048
    for i, pt in enumerate(course[:-1]):
        nt = course[i + 1]
        norm, nn = normals[i], normals[i + 1]
        bc_sheet(s, "bc-asphalt", pt, nt, norm, nn, -5.27, 5.27, high, high)
        for d in (-1, 1):
            w = 4.023 * d
            bc_sheet(s, "bc-chalk", pt, nt, norm, nn, w - 0.074, w + 0.074, high + 0.039, high + 0.039)
            # Painted centre pair. Taper to a dashed line by the gate.
            if pt[0] < -30 or pt[0] > 587 or not i % 3:
                bc_sheet(
                    s,
                    "bc-stripe",
                    pt,
                    nt,
                    norm,
                    nn,
                    0.139 * d - 0.065,
                    0.139 * d + 0.065,
                    high + 0.043,
                    high + 0.043,
                )
            outer = []
            for p, n in ((pt, norm), (nt, nn)):
                outer.append(
                    [
                        (p[0] - n.y * r * d, p[1] + n.x * r * d, z)
                        for r, z in (
                            (5.27, 12.048),
                            (5.27, 12.037),
                            (8.122, 12.037),
                            (10.81, 11.42),
                            (14.61, 9.509),
                        )
                    ]
                )
            loft(s, "bc-shoulder", outer[::d], closed=False, smooth=False)
    finish(s, "bc-highway-4", root, lanes=2, roadWidth=10.54)
    s = skin()
    drum(s, "bc-chalk", 0.094, 0, 0.939, 12, bevel=0.016)
    drum(s, "bc-gate", 0.095, 0.605, 0.903, 12)
    drum(s, "bc-reflector", 0.097, 0.672, 0.815, 12)
    marker = finish(s, "bc-marker-1", root)
    for i, p in enumerate(course[3:-1:6]):
        n = normals[3 + 6 * i]
        for d in (-1, 1):
            pos = (p[0] - n.y * 6.376 * d, p[1] + n.x * 6.376 * d, 12.035)
            k = 2 * i + (d + 1) // 2
            part = marker if not k else node(f"bc-marker-copy-{k:03d}", root, data=marker.data)
            part.location = pos


def bc_barrier(s, x, y, z, length, width):
    pts = [(0.48, 0), (0.48, 0.218), (0.266, 0.433), (0.152, 0.93), (0.136, 1.043)]
    rows = [
        [(a, y + t * width * d, z + h) for d in (1, -1) for t, h in pts[::d]]
        for a in (x - length / 2, x + length / 2)
    ]
    loft(s, "bc-concrete", rows, smooth=False, caps=True)


def bc_campus(root):
    # Work surfaces outside the tower foundations. Leave the tank decks
    # and launch structures to the other full-scale Flight 16 assets.
    s = skin()
    for x, y, w, h in (
        (81, 46, 89, 18),
        (139, 105, 17, 149),
        (236, 78, 171, 16),
        (451, 126, 139, 33),
        (34, 206, 34, 49),
        (562, 207, 13, 48),
        (294, 43, 44, 48),
    ):
        box(s, "bc-concrete", (x, y, 11.949), (w, h, 0.073))
    for x, y, dx, dy in [
        (-101, 149, 175, 172),
        (-76, 59, -95, 148),
        (467, 165, 541, 168),
        (245, 68, 120, 69),
        (401, 7, 473, 89),
        (480, 82, 564, 179),
        (566, 188, 594, 236),
    ]:
        sb_line(s, "bc-asphalt", (x, y, 11.972), (dx, dy, 11.972), 7.3, 0.077)
        for t in (-1, 1):
            path = Vector((dx - x, dy - y, 0)).normalized()
            pos = Vector((-path.y, path.x, 0)) * 3.265 * t
            sb_line(s, "bc-chalk", pos + Vector((x, y, 12.032)), pos + Vector((dx, dy, 12.032)), 0.148, 0.034)
    for x, y, n in ((458, 123, 17), (52, 49, 20), (486, 232, 9)):
        for j in range(n):
            box(s, "bc-chalk", (x + j * 3.14, y, 12.025), (0.121, 6.37, 0.042))
    # Splayed junctions. Mark the edge and the halt line on the
    # private side of the access roads and keep the public lanes clear.
    for x, y, end in ((95.5, 173, 142), (562.5, 176, 150)):
        box(s, "bc-concrete", (x, y - 3, 11.998), (34.46, 23.4, 0.052))
        box(s, "bc-asphalt", (x, (y + end) * 0.5, 11.984), (25, y - end, 0.065))
        box(s, "bc-chalk", (x + 5.14, y - 10.5, 12.053), (6.9, 0.411, 0.037))
        for t in (-1, 1):
            for i in range(14):
                box(
                    s, "bc-stripe", (x + 11.18 * t, y - 12 + i * 1.38, 12.052), (2.14, 0.188, 0.037), t * 0.63
                )
            box(s, "bc-asphalt", (x + 18.65 * t, y, 11.976), (6.8, 14.99, 0.058))
            for i in range(4):
                box(s, "bc-chalk", (x + 18.65 * t, y - 5.33 + i * 3.46, 12.043), (5.95, 0.17, 0.039))
    finish(s, "bc-paved-lots", root)

    s = skin()
    # Cast sections along the main access points.
    for j in range(25):
        bc_barrier(s, -1.381 + 3.185 * j, 174.821, 11.955, 3.071, 0.7)
    for j in range(8):
        bc_barrier(s, 115 + 3.18 * j, 178.47, 11.958, 3.056, 0.641)
    for x, y, h in ((81, 173, 4.08), (110, 173, 4.08), (548, 176, 3.97), (577, 176, 3.97)):
        box(s, "bc-gate", (x, y, 11.997 + h / 2), (0.483, 0.524, h), bevel=0.037)
        box(s, "bc-rail", (x, y, 11.977 + h), (0.551, 0.589, 0.143), bevel=0.023)
        for d in (-1, 1):
            sb_line(s, "bc-rail", (x, y - 0.08, 15.844), (x + 1.926 * d, y, 13.889), 0.127, 0.067)
            box(s, "bc-gate", (x + 1.213 * d, y, 14.609), (2.24, 0.115, 0.102))
        drum(s, "bc-flag", 0.16, 12.033, 12.963, 24, (x + 0.48, y + 0.422, 0))
    for x in (86, 105, 553, 572):
        y = 173 if x < 200 else 176
        box(s, "bc-cabinet", (x, y, 13.533), (2.894, 3.716, 3.083), bevel=0.046)
        box(s, "bc-gate", (x, y, 15.126), (3.46, 4.167, 0.292), bevel=0.033)
        for d in (-1, 1):
            box(s, "bc-blue", (x + d * 1.442, y, 13.761), (0.062, 3.236, 1.062))
            box(s, "bc-blue", (x, y + d * 1.858, 13.761), (2.39, 0.042, 1.062))
        for t in (-1, 1):
            box(s, "bc-rail", (x + t * 0.413, y + 1.91, 13.749), (0.037, 0.081, 1.167))
            box(s, "bc-stripe", (x + t * 2.874, y - 0.55, 12.067), (0.217, 13.75, 0.036))
    finish(s, "bc-entrances", root, posts=4)
    s = skin()
    box(s, "bc-fence", (0, 0, 1.649), (0.101, 0.123, 3.298))
    for h in (0.469, 2.841, 3.25):
        rod(s, "bc-fence", (0, 0, h), (4.125, 0, h), 0.037, 6)
    for i in range(19):
        u = 0.121 + 0.215 * i
        rod(s, "bc-fence", (u, 0, 0.056), (u, 0, 3.08), 0.026, 6)
    section = finish(s, "bc-perimeter-1", root)
    n = 0
    for x, y, x1, y1, count in (
        (-35, 168, 81, 172, 28),
        (111, 178, 545, 178, 105),
        (601, 176, 667, 176, 16),
        (-103, 148, -30, -58, 53),
        (32, -28, 124, 31, 27),
    ):
        direction = Vector((x1 - x, y1 - y))
        for i in range(count):
            n += 1
            piece = section if n == 1 else node(f"bc-perimeter-{n}", root, data=section.data)
            piece.location = (x + (x1 - x) * i / count, y + (y1 - y) * i / count, 11.936)
            piece.rotation_euler.z = Vector((1, 0)).angle_signed(direction) * -1
            piece.scale.x = direction.length / (4.125 * count)
    bc_floods(root)


def bc_floods(root):
    s = skin()
    drum(s, "bc-concrete", 0.608, 0, 0.579, 32, bevel=0.038)
    drum(s, "bc-gate", 0.412, 0.565, 0.61, 32)
    for k in range(12):
        x, y, z = radial(k * tau / 12, 0.364, 0)
        drum(s, "bc-rail", 0.037, 0.603, 0.667, 6, (x, y, z))
    turn(s, "bc-rail", [(0.229, 0.588), (0.18, 6.529), (0.186, 6.578), (0.145, 12.792), (0.149, 13.86)], 16)
    box(s, "bc-gate", (0, 0, 13.85), (3.517, 0.244, 0.168), bevel=0.024)
    for k in range(6):
        x = (k - 2.5) * 0.573
        box(s, "bc-rail", (x, 0, 14.159), (0.071, 0.12, 0.66))
        box(s, "bc-fence", (x, -0.164, 14.328), (0.539, 0.27, 0.627), bevel=0.032, tilt=0.234)
        box(s, "bc-reflector", (x, -0.301, 14.294), (0.471, 0.026, 0.537), bevel=0.009, tilt=0.234)
        for j in (-1, 0, 1):
            box(s, "bc-cabinet", (x + j * 0.147, -0.314, 14.29), (0.115, 0.032, 0.478), tilt=0.234)
    drum(s, "bc-flag", 0.098, 14.446, 14.743, 24, bevel=0.018)
    box(s, "bc-gate", (0, 0, 14.191), (0.072, 0.075, 0.587))
    light = finish(s, "bc-mast-1", root)
    for i, (x, y, a) in enumerate(
        (
            (79, 173, 0.12),
            (111, 174, -0.39),
            (145, 75, 1.35),
            (288, 75, -1.741),
            (491, 87, 0.14),
            (514, 167, -0.7),
            (541, 177, 0.11),
            (577, 172, 1.04),
            (304, 181, 0),
            (43, 221, 0.73),
        )
    ):
        part = light if i == 0 else node(f"bc-mast-{i + 1}", root, data=light.data)
        part.location = (x, y, 11.957)
        part.rotation_euler.z = a


def bc_reeds(root, grass):
    # Linked, irregular saltbush and cordgrass patches. Vary the footprint
    # independently of height, in particular along wet channels.
    shapes = []
    for k in range(5):
        s = skin()
        for j in range(17):
            a = bc_fract(j * 7 + k) * tau
            r = bc_fract(k + 11 * j + 0.163) * 5.21
            x, y = r * cos(a), r * sin(a)
            size = 0.38 + bc_fract(0.273 + j * 0.61 + 1.217 * k) * 1.116
            tone = ("bc-field", "bc-salt", "bc-oak", "bc-field", "bc-rush")[(j + 2 * k) % 5]
            for t in range(5):
                b = t * tau / 5 + a
                h = size * (0.53 + 0.49 * bc_fract(b * t + 1.276 * k))
                w = max(0.227, h * 0.499)
                loft(
                    s,
                    tone,
                    [
                        [(x + w * sin(i + b), y - w * cos(i + b), -0.776) for i in circle(0, tau, 5)[:-1]],
                        [
                            (
                                x + w * 0.768 * sin(i + b) + cos(b) * w,
                                y - w * 0.768 * cos(i + b) + sin(b) * w,
                                h * 0.474,
                            )
                            for i in circle(0, tau, 5)[:-1]
                        ],
                        [(x + w * cos(b) * 1.965, y + w * sin(b) * 1.965, h)],
                    ],
                    smooth=True,
                )
        shapes.append(finish(s, f"bc-cordgrass-{k + 1}", root))
    n = 0
    for j, u, v, h in grass:
        if bc_fract(j + 0.216) > 0.113 or u < -2300 or u > 946 or abs(v) > 1300 or n > 2099:
            continue
        k = n % 5
        obj = shapes[k] if n < 5 else node(f"bc-bush-{n}", root, data=shapes[k].data)
        obj.location = (u, v, h - 0.078)
        obj.rotation_euler.z = tau * bc_fract(j + 0.563)
        obj.scale = (
            0.61 + bc_fract(j + 0.763) * 0.87,
            0.55 + bc_fract(j + 0.732) * 0.702,
            0.442 + 0.474 * bc_fract(1.31 * j),
        )
        n += 1
    root["vegetationPatches"] = n


def bc_breakers(root):
    # Wind streaks run obliquely to the beach. The five crests break and
    # re-form along their length, leaving streaks over the darker troughs.
    s = skin()
    for j in range(5):
        for i in range(142):
            if bc_fract(j * 78 + i + 0.62) < 0.183 + 0.061 * j:
                continue
            rows = []
            for n in range(6):
                v = -1403 + (i + n / 5) * 18.91
                u = 748 + 0.276 * v + 15 * sin(v * 0.0049) + 8 * sin(v * 0.0121) - 0.000035 * v * v
                u += (
                    9.2
                    + j * 19.02
                    + 1.83 * sin(v * 0.118 + j * 1.41)
                    + 2.09 * sin(v * 0.017)
                    + 0.98 * bc_fract(i * 0.365 + n * 0.21)
                )
                w = 0.06 + sin(n * pi / 5) * (1.12 + bc_fract(i * 0.985 + j + 0.491) * 2.03)
                ht = 0.059 + 0.29 * sin(n * pi / 5)
                rows.append(
                    [
                        (u + shift * w, v, BC_TIDE + h * ht)
                        for shift, h in ((-0.6, 0.15), (0, 1), (0.82, 0.02))
                    ]
                )
            loft(s, "bc-foam" if j < 2 and i % 3 else "bc-break", rows[::-1], closed=False)
    finish(s, "bc-breakers", root, waveLines=5)
    patches = []
    for index in range(3):
        s = skin()
        for i in range(71):
            x = -22 + bc_fract(i * 0.112 + index) * 44
            y = -40 + bc_fract(i * 0.253 + index) * 80
            span = bc_fract(i * 0.721 + index + 0.42) * 5 + 0.65
            w = 0.076 + bc_fract(i * 0.653 + index) * 0.16
            k = len(s["v"])
            s["v"].extend(((x - w, y, 0.13), (x, y - span, 0.069), (x + w, y, 0.086), (x, y + span, 0.079)))
            face(s, ("bc-glare", "bc-wake", "bc-break")[i % 3], [k, k + 1, k + 2, k + 3])
        patches.append(finish(s, f"bc-cap-{index}", root))
    count = 0
    for j in range(9):
        for i in range(32):
            v = -1360 + i * 83.6 + bc_fract(i * 11 + j) * 16
            u = 748 + 0.276 * v + 15 * sin(v * 0.0049) + 8 * sin(v * 0.0121) - 0.000035 * v * v + 88 + j * 59
            if u > 1568:
                continue
            a = patches[count % 3]
            obj = a if count < 3 else node(f"bc-ripple-{count}", root, data=a.data)
            obj.location = (u, v, BC_TIDE)
            obj.rotation_euler.z = -0.377 + bc_fract(i + 0.161 * j) * 0.241
            count += 1


def bc_services(root):
    # Two banks of photovoltaic strings on the landward approach.
    plant = node("bc-solar-farm", root, (-2496, 225, 11.751), 0.636)
    s = skin()
    box(s, "bc-concrete", (0, 0, -0.084), (339, 77, 0.51))
    finish(s, "bc-field-bed", plant)
    s = skin()
    for k in range(12):
        box(s, "bc-blue", (0, k * 4.482, 0.974), (4.014, 4.384, 0.088), tilt=0.204)
        for t in (-1, 1):
            box(s, "bc-rail", (0, k * 4.482 + t * 2.193, 0.974 + t * 0.452), (4.047, 0.056, 0.122))
            box(s, "bc-rail", (t * 2.01, k * 4.482, 0.974), (0.058, 4.385, 0.112), tilt=0.204)
            box(s, "bc-fence", (t * 1.34, k * 4.482, 0.388), (0.135, 0.178, 1.074))
        box(s, "bc-rail", (0, k * 4.482, 1.021), (0.052, 4.363, 0.037), tilt=0.204)
    row = finish(s, "bc-panel-row-1", plant)
    for j in range(52):
        piece = row if not j else node(f"bc-panel-row-{j + 1}", plant, data=row.data)
        piece.location = (6.064 * (j - 25.5), -25, 0)
    # Approach and delivery lanes, kept clear of the assembly halls.
    yard = node("bc-build-apron", root, (-3025, 2, 0), 0.486)
    s = skin()
    for v in (-198, 193):
        box(s, "bc-asphalt", (0, v, 11.981), (904, 13, 0.052))
        for t in (-1, 1):
            box(s, "bc-chalk", (0, v + t * 5.7, 12.019), (902, 0.185, 0.041))
        for i in range(82):
            box(s, "bc-stripe", ((i - 40.5) * 10.84, v, 12.006), (4.18, 0.21, 0.063))
    for k in (-1, 1):
        box(s, "bc-concrete", (437 * k, 0, 11.98), (12.44, 381, 0.07))
    for i in range(5):
        x = -353 + i * 165
        for d in (-1, 1):
            box(s, "bc-chalk", (x + d * 4.647, -212.5, 11.999), (0.167, 16, 0.038))
        box(s, "bc-asphalt", (x, -211.93, 11.969), (11.2, 15.3, 0.049))
    finish(s, "bc-campus-lanes", yard)
    s = skin()
    for t in (-1, 1):
        for i in range(17):
            box(s, "bc-chalk", (i * 3.11, t * 4.131, 12.039), (0.131, 8.004, 0.041))
            box(s, "bc-fence", (i * 3.11 + 1.521, t * 0.879, 12.051), (1.765, 0.194, 0.12))
    section = finish(s, "bc-service-bays", yard)
    for i in range(12):
        p = section if not i else node(f"bc-strip-{i}", yard, data=section.data)
        p.location = (i * 59.133 - 402, 169, 0)


def starbase_coast(root):
    root["extent"] = [5440, 2688]
    grass = bc_terrain(root)
    aligned = node("bc-highway-corridor", root, bc_local(0, 0, 0), COAST["yaw"])
    bc_highway(aligned)
    bc_services(aligned)
    bc_reeds(aligned, grass)
    bc_breakers(aligned)
    site = node("bc-pad-apron", root, bc_local(0, 0, 0))
    bc_campus(site)
