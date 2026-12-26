"""Flight 16 globe. +Z is north, longitude zero faces -Y.
1 m in the model represents 1,000 km. Default shell and inset route display
share a centre so any exterior camera can switch between them.
"""

EQ = 6.378137
POLE = EQ * (1 - 1 / 298.257223563)
CENTRE = POLE + 0.1

finishes.update(
    {
        "geo-earth": ("ffffff", 0, 0.831),
        "geo-weather": ("ffffff", 0, 0.94),
        "geo-sky": ("4789cc", 0, 0.894),
        "geo-orbit": ("ffffff", 0, 0.86),
        "geo-line": ("849daf", 0.08, 0.641),
        "geo-beacon": ("fffdfa", 0.021, 0.372),
        "geo-shadow": ("0d223c", 0.12, 0.334),
    }
)


def earth_materials():
    for name, lamps in [
        ("geo-earth", 1.365),
        ("geo-weather", 0),
        ("geo-orbit", 0),
        ("geo-line", 0.515),
        ("geo-beacon", 1.702),
        ("geo-sky", 0.827),
    ]:
        mat = material(name)
        mat.use_backface_culling = True
        tree = mat.node_tree
        shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
        shader.inputs["Specular IOR Level"].default_value = 0.067
        if lamps:
            shader.inputs["Emission Color"].default_value = mat.diffuse_color
            shader.inputs["Emission Strength"].default_value = lamps
        if name == "geo-sky":
            mat.surface_render_method = "DITHERED"
            mat.diffuse_color = (*mat.diffuse_color[:3], 0.263)
            shader.inputs["Alpha"].default_value = 0.263
        for i, field in enumerate(
            {"geo-earth": ["day", "city"], "geo-orbit": ["track"], "geo-weather": ["cloud"]}.get(name, [])
        ):
            tex = tree.nodes.new(type="ShaderNodeTexImage")
            tex.image = bpy.data.images.load(EARTH[field], check_existing=False)
            tex.image.pack()
            tex.location = (-740, 390 - 348 * i)
            target = "Emission Color" if field == "city" else "Base Color"
            tree.links.new(tex.outputs["Color"], shader.inputs[target])
            if field == "cloud":
                mat.surface_render_method = "DITHERED"
                tree.links.new(tex.outputs["Alpha"], shader.inputs["Alpha"])


def earth_point(longitude, latitude, elevation):
    # Geodetic latitude. Ellipsoid radii are scaled uniformly, height runs
    # along the geodetic normal rather than out from the centre.
    c, t = cos(latitude), sin(latitude)
    q = (POLE / EQ) ** 2
    N = EQ / sqrt(c * c + q * t * t)
    return radial(longitude, (N + elevation) * c, (N * q + elevation) * t)


def earth_grid(parent, tag, k, cols, h, inside=False, **props):
    # Duplicate the longitude seam only in the UV map and use a single
    # vertex fan at each pole. There are no coincident cap triangles.
    rows = cols // 2
    s = skin()
    relief = k == "geo-earth"
    if relief:
        surface = bpy.data.images.load(EARTH["relief"], check_existing=False)
        surface.colorspace_settings.name = "Non-Color"
        field = [0.0] * ((cols + 1) * (rows + 1) * 4)
        surface.pixels.foreach_get(field)
    uv = []
    last = []
    for j in range(rows + 1):
        v = j / rows
        pole = j in (0, rows)
        current = []
        for i in range(1 if pole else cols):
            elevation = h
            if relief:
                elevation += field[4 * (j * (cols + 1) + i)] * 0.00875
            current.append(len(s["v"]))
            s["v"].append(earth_point(tau * (i / cols - 0.5), pi * (v - 0.5), elevation))
        if last:
            for i in range(cols):
                a, b = i / cols, (i + 1) / cols
                n = (i + 1) % cols
                z = (j - 1) / rows
                if j == 1:
                    corners = [last[0], current[n], current[i]]
                    flat = [(a + b) * 0.5, z, b, v, a, v]
                elif pole:
                    corners = [last[i], last[n], current[0]]
                    flat = [a, z, b, z, (a + b) * 0.5, v]
                else:
                    corners = [last[i], last[n], current[n], current[i]]
                    flat = [a, z, b, z, b, v, a, v]
                face(s, k, corners[::-1] if inside else corners, True)
                if not inside:
                    uv.extend(flat)
        last = current
    obj = finish(s, tag, parent, **props)
    if not inside:
        obj.data.uv_layers.new(name="Geographic").data.foreach_set("uv", uv)
    return obj


def orbital_trace(map_root):
    # Recreate the short dotted path visible over the South Pacific in the
    # webcast. This is a graphic traced in a local great-circle basis.
    s = skin()
    a, b = 166 * pi / 180, -13 * pi / 180
    center = Vector(earth_point(a, b, -0.114))
    n = Vector(radial(a, cos(b), sin(b)))
    east = Vector((cos(a), sin(a), 0))
    north = n.cross(east)
    course = (east * 0.913 - north * 0.408).normalized()

    def path(t):
        return center + n * (0.022 + 6.254 * (cos(t) - 1)) + course * (6.254 * sin(t))

    for i in range(51):
        u = 0.055 + i * 0.0251
        rod(s, "geo-line", path(u), path(u + 0.012), 0.009, 7)

    def mark(x, z, depth):
        return center + east * x + north * z + n * depth

    tube(s, "geo-line", [mark(0.329 * cos(t), 0.329 * sin(t), 0.024) for t in circle(0, tau, 96)], 0.008, 8)
    rod(s, "geo-shadow", mark(0, 0, -0.012), mark(0, 0, 0.017), 0.274, 64)
    # A tiny white planform, not a full-size spacecraft flying in the atmosphere.
    body = [
        (0, 0.228),
        (0.034, 0.17),
        (0.037, 0.136),
        (0.067, 0.071),
        (0.067, 0.049),
        (0.04, 0.061),
        (0.04, -0.089),
        (0.082, -0.168),
        (0.082, -0.213),
        (0.037, -0.188),
        (0.037, -0.21),
    ]
    outline = body + [(-x, y) for x, y in body[:0:-1]]
    loop = [Vector((x, y, 0)) for x, y in outline]
    from mathutils.geometry import tessellate_polygon

    for tri in tessellate_polygon([loop]):
        # The symbol must face the sky in a single-sided real-time renderer.
        a0, b0, c0 = (loop[index] for index in tri)
        if (b0 - a0).cross(c0 - a0).z < 0:
            tri = tri[::-1]
        start = len(s["v"])
        s["v"].extend(mark(*outline[i], 0.026) for i in tri)
        face(s, "geo-beacon", [start, start + 1, start + 2])
    finish(s, "earth-position-marker", map_root, elapsedSeconds=47481, schematic=True, segments=51)


def flight_earth(root):
    earth_materials()
    parent = node("earth-centre", root, (0, 0, CENTRE), scaleDenominator=1000000, ellipsoid="WGS 84")
    skin_set = node("earth-realistic", parent, hideOnInspection=True)
    earth_grid(skin_set, "earth-surface", "geo-earth", 320, 0)
    earth_grid(skin_set, "earth-clouds", "geo-weather", 240, 0.011, cloudHeightKm=11)
    halo = earth_grid(skin_set, "earth-atmosphere", "geo-sky", 176, 0.1, True)
    for i, h in enumerate((0.034, 0.062)):
        layer = linked(halo, skin_set, "earth-haze-" + str(i + 1))
        layer.scale = ((EQ + h) / (EQ + 0.1), (EQ + h) / (EQ + 0.1), (POLE + h) / (POLE + 0.1))
    # The darker graphic sits entirely inside the natural-colour skin. It
    # stays occluded even when viewing the raw GLB in a standalone player.
    layer = node("earth-graphic", parent)
    earth_grid(layer, "earth-tracking-map", "geo-orbit", 192, -0.114)
    orbital_trace(layer)
    if ARCHIVE_ONLY:
        atmosphere_rim(material("geo-sky"))
