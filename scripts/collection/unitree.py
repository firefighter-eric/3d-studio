"""Blender assembly and surface preparation for the licensed display meshes."""


def unitree_visuals():
    scene=bench['scene']
    assert not scene.objects
    with bpy.context.temp_override(scene=scene,view_layer=scene.view_layers[0]):
        result=bpy.ops.import_scene.gltf(filepath=bench['output']+'/visuals.glb',
                                         import_shading='SMOOTH',import_pack_images=False)
        assert 'FINISHED' in result and len(scene.objects)>0
    scene['mesh_source']=MESH_ORIGIN
    scene['mesh_license']='BSD-3-Clause'
    scene['modifications']='Static display pose, shading, materials and additional visible details.'
    scene['mesh_copyright']=UNITREE_NOTICE
    result={}
    for obj in list(scene.objects):
        # The glTF reader may append a serial number in an active session.
        link,material=obj.name.split('__')
        key=(link,material.split('.')[0])
        assert key not in result and obj.type=='MESH'
        result[key]=obj
        obj['source_link']=link
        obj.data.materials.clear()
    return result


def micro_finish(obj,angle=38):
    data=obj.data
    data.polygons.foreach_set('use_smooth',[True]*len(data.polygons))
    data.set_sharp_from_angle(angle=radians(angle))
    # Localised, physical-scale microtexture. Do not stretch the original
    # geometry or resize any link to the rounded marketing dimensions.
    if any(mat in bench['grain'] for mat in data.materials):
        uv=data.uv_layers.new().data
        values=[]
        for face in data.polygons:
            x,y,z=map(abs,face.normal)
            i,j=(1,2) if x>max(y,z) else (0,2) if y>z else (0,1)
            for k in face.vertices:
                p=data.vertices[k].co
                values.extend((p[i]/.027,p[j]/.027))
        uv.foreach_set('uv',values)


def islands(data):
    # Connected sets give the original covers, hubs, seals and port inserts
    # separate finishes without changing any vertex on either side of a seam.
    adj=[[] for _ in data.vertices]
    for e in data.edges:
        i,j=e.vertices
        adj[i].append(j)
        adj[j].append(i)
    tags=[-1]*len(adj)
    groups=[]
    for i in range(len(adj)):
        if tags[i]!=-1:
            continue
        index=len(groups)
        tags[i]=index
        todo=[i]
        for j in todo:
            for k in adj[j]:
                if tags[k]<0:
                    tags[k]=index
                    todo.append(k)
        groups.append(todo)
    return groups,tags
