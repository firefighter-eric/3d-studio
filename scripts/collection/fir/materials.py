"""A five metre Nordmann fir study. Distances in metres, Z up.

The same branches, hooks, wiring and trim are used for the full model
and its web edition. Linked sprays keep both versions editable. Seeded
jitter describes growth within a whorl, rather than a single repeated disc.
"""

from mathutils import Matrix, Quaternion

UP = Vector((0, 0, 1))
ZERO = Vector()
tree_state = {"seed": 652, "nodes": 0, "tips": [], "lights": [], "sprays": [], "needles": 0}


def reset_seed(value):
    tree_state["seed"] = value


def jitter(a=0, b=1):
    n = (tree_state["seed"] * 16807) % 2147483647
    tree_state["seed"] = n
    return a + (b - a) * (n / 2147483647)


def fir_materials():
    finishes.update(
        {
            "Bark": ("664329", 0.01, 0.858),
            "Cork": ("956342", 0.025, 0.791),
            "Bud": ("975437", 0.017, 0.714),
            "Needle": ("ffffff", 0.012, 0.451),
            "Stems": ("ffffff", 0.012, 0.736),
            "Trunk": ("ffffff", 0.013, 0.815),
            "Brass": ("dba44e", 0.857, 0.247),
            "Champagne": ("f4d395", 0.616, 0.239),
            "Gilt": ("ffcd71", 0.882, 0.133),
            "Aged": ("93632e", 0.818, 0.388),
            "Pewter": ("a79c81", 0.844, 0.336),
            "Cord": ("183026", 0.055, 0.679),
            "Socket": ("284535", 0.205, 0.373),
            "Frosted": ("fff3cb", 0.037, 0.183),
            "Incandescent": ("ffedb6", 0.052, 0.215),
            "Honey": ("e2a93e", 0.319, 0.315),
            "Garnet": ("a10918", 0.482, 0.128),
            "Lacquer": ("d1141d", 0.395, 0.179),
            "Satin": ("ca2030", 0.267, 0.356),
            "Noel": ("6f0516", 0.575, 0.171),
            "SpruceGlass": ("0b5147", 0.514, 0.143),
            "Opal": ("f3e5cc", 0.198, 0.262),
            "MatteGold": ("e1a449", 0.663, 0.339),
            "Plum": ("79071c", 0.052, 0.747),
            "Velvet": ("ac0d22", 0.053, 0.583),
            "Braid": ("ddac62", 0.474, 0.456),
            "Boxwood": ("6d3823", 0.02, 0.473),
            "Walnut": ("824b2f", 0.015, 0.496),
            "Grain": ("a25c34", 0.023, 0.461),
            "Pine": ("70462c", 0.018, 0.68),
            "Cone": ("986745", 0.041, 0.722),
            "Berry": ("cc1415", 0.193, 0.269),
            "Shadowline": ("322022", 0.026, 0.681),
        }
    )
    for key in (
        "Needle",
        "Stems",
        "Trunk",
        "Frosted",
        "Incandescent",
        "Honey",
        "Garnet",
        "Lacquer",
        "Satin",
        "Noel",
        "SpruceGlass",
        "Opal",
        "Velvet",
        "Plum",
        "Braid",
    ):
        m = material(key)
        sh = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        if key in ("Needle", "Stems", "Trunk"):
            # Linear point colour, including pale undersides and new needles.
            tint = m.node_tree.nodes.new(type="ShaderNodeVertexColor")
            tint.layer_name = "Tint"
            m.node_tree.links.new(tint.outputs["Color"], sh.inputs["Base Color"])
        if key in ("Frosted", "Incandescent", "Honey"):
            sh.inputs["Emission Color"].default_value = (1, 0.51 if key == "Frosted" else 0.356, 0.092, 1)
            sh.inputs["Emission Strength"].default_value = (
                11.3 if key == "Frosted" else (23.8 if key == "Incandescent" else 1.64)
            )
        if key in ("Garnet", "Lacquer", "Noel", "Opal", "SpruceGlass", "Satin"):
            sh.inputs["Coat Weight"].default_value = 0.528
            sh.inputs["Coat Roughness"].default_value = 0.117 if key != "Satin" else 0.24
        if key in ("Velvet", "Plum", "Braid"):
            sh.inputs["Sheen Weight"].default_value = 0.346
            sh.inputs["Sheen Tint"].default_value = (
                (0.384, 0.101, 0.049, 1) if key != "Braid" else (0.717, 0.185, 0.096, 1)
            )
    for key, value in list(materials.items()):
        if not key in ("Needle", "Velvet", "Plum", "Cone", "Pine"):
            value.use_backface_culling = True


def fir_skin():
    s = skin()
    s["color"] = []
    return s


def pigment(s, c, amount=1):
    s["color"].extend((min(1, c[0] * amount), min(1, c[1] * amount), min(1, c[2] * amount), 1))


def fir_prototype(s, name):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(s["v"], [], s["f"])
    for key in s["keys"]:
        mesh.materials.append(material(key))
    mesh.polygons.foreach_set("material_index", s["slots"])
    mesh.polygons.foreach_set("use_smooth", s["smooth"])
    mesh.update()
    return mesh


def fir_finish(s, part, parent):
    mesh = fir_prototype(s, part)
    assert len(s["v"]) * 4 == len(s["color"])
    color = mesh.color_attributes.new(name="Tint", type="BYTE_COLOR", domain="POINT")
    color.data.foreach_set("color", s["color"])
    if parent is not None:
        return node(part, parent, data=mesh)
    return mesh


def place(prototype, parent, at, rotation=None, sc=(1, 1, 1)):
    tree_state["nodes"] += 1
    ob = node(prototype.name + "-" + str(tree_state["nodes"]), parent, at, data=prototype)
    if rotation is not None:
        ob.rotation_mode = "QUATERNION"
        ob.rotation_quaternion = rotation
    ob.scale = sc
    return ob


def align(vec, twist=0):
    x = Vector(vec).normalized()
    y = UP.cross(x)
    y = y.normalized() if y.length > 0.002 else Vector((0, 1, 0))
    z = x.cross(y)
    return Matrix((x, y, z)).transposed().to_quaternion() @ Quaternion((1, 0, 0), twist)


def heading(a):
    return Vector((cos(a), sin(a), 0))


def fir_axis(u):
    return Vector(
        (
            0.016 * sin(4.7 * u) + 0.011 * sin(16.33 * u) * u,
            0.018 * sin(3 * u) - 0.013 * sin(13.29 * u),
            4.613 * u,
        )
    )


def tree_trunk(root):
    # Irregular growth bands and tapering bark with fine vertical fissures.
    s = fir_skin()
    rows = []
    n, m = (124, 148) if MASTER else (64, 76)
    for i in range(m + 1):
        u = 0.014 + 0.986 * i / m
        centre = fir_axis(u)
        radius = 0.008 + 0.099 * (1 - u) ** 0.94 + 0.022 * max(0, 1 - u * 6.98) ** 3
        row = []
        for j in range(n):
            a = j * tau / n
            b = a + 0.009 * sin(37 * u + 4 * a) + 0.024 * sin(21 * u + 2 * a)
            ridges = (
                0.017 * cos(24 * b + 8 * u) + 0.012 * sin(39 * b - 77 * u) + 0.009 * sin(65 * b + 177 * u)
            )
            r = radius * (
                1 + 0.052 * sin(6 * a + u * 9) + 0.044 * cos(3 * a - 6 * u) + ridges + jitter(-0.021, 0.022)
            )
            row.append(tuple(centre + r * heading(a)))
            pigment(s, (0.135, 0.082, 0.047), jitter(0.6, 1.253) * (1 + 11.4 * ridges))
        rows.append(row)
    loft(s, "Trunk", rows, caps=True)
    fir_finish(s, "living-trunk", root)
