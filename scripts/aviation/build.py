"""Create only our own scene. The MCP session retains it for editing."""
scene = bpy.data.scenes.new("Aviation | " + MODEL)
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = 1
workshop["scene"] = scene
root = bpy.data.objects.new(MODEL, None)
scene.collection.objects.link(root)
root["part"] = MODEL
root["units"] = "metres"
root["authoring"] = "Blender MCP"
root["reference"] = "Public exterior study"
build(root)
scene.view_layers[0].update()
if bpy.app.background:
    bpy.context.window.scene = scene
    bpy.ops.wm.save_as_mainfile(filepath=TARGET + ".blend", compress=True, copy=True)
else:
    window = bpy.context.window
    original = window.scene
    original_layer = window.view_layer
    try:
        window.scene = scene
        status = bpy.ops.export_scene.gltf(
            filepath=TARGET + ".glb", use_active_scene=True, export_extras=True,
            export_animations=False, export_yup=True, export_normals=True,
            export_vertex_color="MATERIAL",
        )
    finally:
        window.scene = original
        window.view_layer = original_layer
    print("AVIATION EXPORT", MODEL, len(scene.objects), status)
