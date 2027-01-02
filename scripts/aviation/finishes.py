"""Bind the model's material keys after all geometry and vertex paint are final.
The maps and their UVs live in the mesh, including on articulated and linked parts.
"""


def layer(keys, kind, metal, rough, relief=0., *, coat=(0., .03), colour=None, pitch=None):
    # Roughness is the upper end of the range, multiplied by the green channel.
    return keys.split(), kind, metal, rough, relief, coat, colour, pitch


def surface_uv(obj, pitches):
    from array import array
    mesh = obj.data
    slots = [pitches.get(mat) for mat in mesh.materials]
    if not any(slots):
        return
    if mesh.uv_layers:
        raise ValueError("Expected an unmapped study mesh: " + mesh.name)

    # Project along the dominant polygon normal. One chart for all the corners
    # of a face avoids texture pinches at a cylinder's top and bottom. Use the
    # first placement of a linked mesh as its bind frame (metres, Z up).
    matrix = obj.matrix_world
    normal = matrix.to_3x3().inverted().transposed()
    points = [matrix @ vertex.co for vertex in mesh.vertices]
    uv = array("f", [0.]) * (2 * len(mesh.loops))
    indices = array("i", [0]) * len(mesh.loops)
    mesh.loops.foreach_get("vertex_index", indices)
    for face in mesh.polygons:
        pitch = slots[face.material_index]
        if not pitch:
            continue
        x,y,z = map(abs, normal @ face.normal)
        a,b = (1,0) if z >= max(x,y) else (1,2) if x >= y else (0,2)
        for i in face.loop_indices:
            p = points[indices[i]]
            uv[2*i] = p[a] / pitch
            uv[2*i+1] = p[b] / pitch
    chart = mesh.uv_layers.new(name="Surface", do_init=False)
    chart.uv.foreach_set("vector", uv)
    mesh.update()


def apply_finishes(root, stack):
    periods = {"paint": 2.36, "satin": 1.63, "alloy": .69, "temper": .88,
               "rubber": .24, "liner": .148, "weave": .064}
    images, pitches, used = {}, {}, set()

    def image_node(tree, kind, channel, x, y):
        name = kind + "-" + channel
        if name not in images:
            img = bpy.data.images.load(TARGET + "-" + name + ".png", check_existing=False)
            if channel != "tint":
                img.colorspace_settings.name = "Non-Color"
            img.pack()
            images[name] = img
        tex = tree.nodes.new("ShaderNodeTexImage")
        tex.image = images[name]
        tex.location = (x, y)
        return tex.outputs["Color"]

    for keys, kind, metal, rough, relief, coat, colour, pitch in stack:
        for key in keys:
            mat = materials[key]
            if mat in used:
                raise ValueError("Repeated finish: " + key)
            used.add(mat)
            tree = mat.node_tree
            bs = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
            base = bs.inputs["Base Color"]
            mat["aircraftFinish"] = kind
            mat.metallic = metal
            mat.roughness = rough
            bs.inputs["Metallic"].default_value = metal
            bs.inputs["Roughness"].default_value = rough
            bs.inputs["Coat Weight"].default_value = coat[0]
            bs.inputs["Coat Roughness"].default_value = coat[1]
            if colour:
                if base.is_linked:
                    raise ValueError("Do not replace the painted attribute on " + key)
                rgb = [int(colour[i:i+2], 16)/255 for i in (0,2,4)]
                linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb]
                mat.diffuse_color = (*linear, mat.diffuse_color[3])
                base.default_value = (*linear, 1.)
            if kind not in periods:
                if kind not in ("glass", "trim", "chrome"):
                    raise ValueError("Unknown finish: " + kind)
                continue

            pitches[mat] = pitch or periods[kind]
            split = tree.nodes.new("ShaderNodeSeparateColor")
            split.location = (-650, -170)
            tree.links.new(image_node(tree, kind, "mr", -1010, -170), split.inputs[0])
            factor = tree.nodes.new("ShaderNodeMath")
            factor.operation = "MULTIPLY"
            factor.location = (-425, -170)
            factor.inputs[1].default_value = rough
            tree.links.new(split.outputs[1], factor.inputs[0])
            tree.links.new(factor.outputs[0], bs.inputs["Roughness"])

            bump = tree.nodes.new("ShaderNodeNormalMap")
            bump.location = (-425, -530)
            bump.uv_map = "Surface"
            bump.inputs["Strength"].default_value = relief
            tree.links.new(image_node(tree, kind, "normal", -1010, -530), bump.inputs["Color"])
            tree.links.new(bump.outputs["Normal"], bs.inputs["Normal"])
            if coat[0]:
                tree.links.new(bump.outputs["Normal"], bs.inputs["Coat Normal"])
            # Never disconnect the aircraft's original vertex paint or transparency.
            if kind in ("temper", "rubber", "liner", "weave") and not base.is_linked:
                # glTF recognises the RGBA Mix node (not legacy MixRGB) as
                # baseColorFactor times baseColorTexture.
                dye = tree.nodes.new("ShaderNodeMix")
                dye.data_type = "RGBA"
                dye.location = (-425, 245)
                dye.blend_type = "MULTIPLY"
                dye.inputs[0].default_value = 1.
                a, b = [p for p in dye.inputs if p.type == "RGBA"]
                a.default_value = base.default_value
                tree.links.new(image_node(tree, kind, "tint", -1010, 245), b)
                tree.links.new(next(p for p in dye.outputs if p.type == "RGBA"), base)

    scene.view_layers[0].update()
    seen = set()
    for obj in scene.objects:
        if obj.type == "MESH" and obj.data not in seen:
            seen.add(obj.data)
            surface_uv(obj, pitches)
    root["surfaceMaterials"] = len(used)
