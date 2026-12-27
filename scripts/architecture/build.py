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
    with bpy.context.temp_override(scene=scene,view_layer=scene.view_layers[0]):
        status=bpy.ops.export_scene.gltf(
            filepath=TARGET+".glb",use_active_scene=True,export_extras=True,
            export_animations=False,export_yup=True,export_normals=True,
        )
    print("METRIC EXPORT",MODEL,len(scene.objects),status)
    # Drop only the temporary staging scene and its own unshared data. The
    # editable file is saved separately in an isolated background process.
    if MODEL!="scale-figure" and "FINISHED" in status:
        ours=list(scene.objects)
        meshes={ob.data for ob in ours if ob.type=="MESH"}
        bpy.data.batch_remove(ids=[scene]+ours+list(meshes)+list(materials.values()))
