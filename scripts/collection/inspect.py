"""Inspect the delivery, including the Draco round trip. Run with factory settings."""
import bpy
import json
import sys
import math
import numpy as np
from mathutils import Matrix, Vector
from pathlib import Path

key, shots = sys.argv[sys.argv.index('--')+1:]
out=Path('output/collection')/key
out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(Path('public/models/collection',key+'.glb').resolve()))
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=10
scene.cycles.max_bounces=4
scene.cycles.use_denoising=True
try:
    prefs=bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type='METAL'
    prefs.get_devices()
    for device in prefs.devices:
        device.use=device.type=='METAL'
    if any(device.use for device in prefs.devices):
        scene.cycles.device='GPU'
except (KeyError,TypeError,RuntimeError):
    pass
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=.55
scene.world=bpy.data.worlds.new('Fill')
scene.world.color=(.44,.47,.55)
scene.render.resolution_percentage=100
scene.render.film_transparent=True
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGBA'
cam=bpy.data.cameras.new('Review')
cam.clip_start=.0001
cam.clip_end=500
camera=bpy.data.objects.new('Review',cam)
scene.collection.objects.link(camera)
scene.camera=camera
clay=bpy.data.materials.new('Clay')
clay.diffuse_color=(.42,.42,.42,1)
clay.roughness=.38
lights=[]
for i, data in enumerate([(1.4,.8,22,1,1.7,1.5),(.27,2,8,-1.4,.9,.2),
                          (2.1,.51,36,0,1.45,-1.2),(2.8,.2,5,-.3,.4,1.8)]):
    light=bpy.data.lights.new('Strip','AREA')
    light.shape='RECTANGLE'
    obj=bpy.data.objects.new('Strip '+str(i),light)
    scene.collection.objects.link(obj)
    lights.append((obj,*data))

cloud=[]
for obj in scene.objects:
    if obj.type=='MESH':
        coords=np.empty(len(obj.data.vertices)*3,dtype=np.float32)
        obj.data.vertices.foreach_get('co',coords)
        mat=np.array(obj.matrix_world)
        cloud.append(coords.reshape((-1,3))@mat[:3,:3].T+mat[:3,3])
cloud=np.vstack(cloud)
span=float(np.ptp(cloud,axis=0).max())
print('Imported span in mm',np.ptp(cloud,axis=0)*1000)


def shot(label,az,el,crop=None,flat=False,distance=None,width=1050,roll=0,height=None):
    az,el=math.radians(az),math.radians(el)
    toward=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))
    right=Vector((math.cos(az),math.sin(az),0))
    up=toward.cross(right)
    if roll:
        c,s=math.cos(math.radians(roll)),math.sin(math.radians(roll))
        right,up=c*right+s*up,c*up-s*right
    axes=np.array([right,up,toward])
    coords=cloud@axes.T
    size=np.ptp(coords,axis=0)
    centre=Vector((coords.min(axis=0)+.5*size)@axes)
    frame=max(size[0],size[1]*1.25)*1.105
    if crop:
        centre,frame=Vector(crop[:3])*.001,crop[3]*.001
    dist=distance*.001 if distance else span*3
    camera.location=centre+toward*dist
    camera.rotation_euler=Matrix((right,up,toward)).transposed().to_euler()
    cam.type='PERSP' if distance else 'ORTHO'
    cam.lens=cam.sensor_width*dist/frame
    cam.ortho_scale=frame
    for lamp,w,h,p,x,y,z in lights:
        lamp.location=centre+span*(right*x+up*y+toward*z)
        lamp.rotation_euler=(centre-lamp.location).to_track_quat('-Z','Y').to_euler()
        lamp.data.size,lamp.data.size_y=w*span,h*span
        lamp.data.energy=p*span**2
    scene.render.resolution_x=width
    scene.render.resolution_y=height if height is not None else round(width*.8)
    scene.view_layers[0].material_override=clay if flat else None
    scene.render.filepath=str((out/(label+'.png')).resolve())
    bpy.ops.render.render(write_still=True)


for args in json.loads(shots):
    shot(*args)
