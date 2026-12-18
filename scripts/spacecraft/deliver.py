def start_scene(key, reference, height, diameter=None):
    scene = bpy.data.scenes.new("Flight | " + key)
    workshop["scene"] = scene
    root = node(
        key,
        None,
        reference=reference,
        units="metres",
        heightMetres=height,
        author="3D Studio",
        provenance="public-reference exterior",
    )
    if diameter is not None:
        root["diameterMetres"] = diameter
    return root


def deliver(key, target):
    scene = workshop["scene"]
    scene.view_layers[0].update()
    print(key, len(scene.objects), "editable objects")
    if bpy.app.background:
        bpy.context.window.scene = scene
        bpy.ops.wm.save_as_mainfile(filepath=target + ".blend", compress=True, copy=True)
        if ARCHIVE_ONLY:
            return
    with bpy.context.temp_override(scene=scene, view_layer=scene.view_layers[0]):
        result = bpy.ops.export_scene.gltf(
            filepath=target + ".glb",
            use_active_scene=True,
            export_extras=True,
            export_animations=False,
            export_yup=True,
            export_normals=True,
        )
        print(key, result)
