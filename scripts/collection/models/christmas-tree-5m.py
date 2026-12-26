"""Build in an isolated scene. Only the offline factory replay saves a project."""


def build_fir(name, source, key, target):
    title = name + " | " + key
    if bpy.app.background:
        scene = bpy.context.scene
        assert not len(scene.objects)
        scene.name = title
    else:
        scene = bpy.data.scenes.new(title)
    workshop["scene"] = scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.length_unit = "METERS"
    fir_materials()
    root = node(
        "nordmann", None, botanicalReference=source, design="3D Studio", units="metres", heightMetres=5.0
    )
    tree_trunk(root)
    fir_crown(root)
    fir_topper(root)
    fir_decor(root)
    fir_base(root)
    fir_lighting(root)
    scene.view_layers[0].update()
    meshes = [ob for ob in scene.objects if ob.type == "MESH"]
    print("FIR", len(meshes), "objects", sum([len(ob.data.loop_triangles) for ob in meshes]), "triangles")
    if not bpy.app.background:
        with bpy.context.temp_override(scene=scene, view_layer=scene.view_layers[0]):
            file = target + ("-detail.glb" if MASTER else ".glb")
            result = bpy.ops.export_scene.gltf(
                filepath=file,
                use_active_scene=True,
                export_extras=True,
                export_animations=False,
                export_yup=True,
                export_normals=True,
            )
            print(key, result)
