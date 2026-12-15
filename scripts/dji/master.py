def build(name, url, key, output, target):
    # Only the new scene may be exported. Never save the interactive .blend.
    scene = bpy.data.scenes.new(name + ' | ' + key)
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.length_unit = 'MILLIMETERS'
    scene['source'] = url
    init(scene, output)
    palette()
    model(key)
    assert not bench['groups']
    fit_text()
    if bpy.app.background:
        # Factory-startup only. Keep all editable curves and booleans.
        bpy.context.window.scene = scene
        bpy.ops.wm.save_as_mainfile(filepath=target+'.blend', compress=True, copy=True)
    else:
        with bpy.context.temp_override(scene=scene, view_layer=scene.view_layers[0]):
            result = bpy.ops.export_scene.gltf(filepath=target+'.glb', use_active_scene=True,
                use_renderable=True, export_animations=False, export_apply=True, export_tangents=False)
            assert 'FINISHED' in result
    print(name, key, len(scene.objects), 'parts', len(bench['textures']), 'packed maps')
