"""Blender MCP export. Prepend model sources and paths with prepare.mjs."""
scene=bpy.data.scenes.new("Metres | "+MODEL)
scene.unit_settings.system="METRIC"
scene.unit_settings.scale_length=1
workshop["scene"]=scene
root=node(MODEL,None,units="metres",authoring="Blender MCP")
build(root)
if MODEL!="scale-figure":
    for obj in scene.objects:
        obj.name="Arc."+obj["part"]
    for key,mat in materials.items():
        mat.name="Arc."+key
scene.view_layers[0].update()
if bpy.app.background:
    bpy.context.window.scene=scene
    bpy.ops.wm.save_as_mainfile(filepath=TARGET+".blend",compress=True,copy=True)
else:
    # A context-only override may let the exporter change the window's
    # actual scene. Restore both the editor and its active view layer.
    window=bpy.context.window
    original=window.scene
    original_layer=window.view_layer
    try:
        window.scene=scene
        status=bpy.ops.export_scene.gltf(
            filepath=TARGET+".glb",use_active_scene=True,export_extras=True,
            export_animations=False,export_yup=True,export_normals=True,
        )
    finally:
        window.scene=original
        window.view_layer=original_layer
    print("METRIC EXPORT",MODEL,len(scene.objects),status)
    # Keep this editable scene and any packed maps in the open session.
    # The separate archive step only ever writes the isolated study.
