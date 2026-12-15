"""Review the shipped mesh from orthographic, clay and reflection angles."""
import bpy
import math
import sys
from mathutils import Vector
from pathlib import Path

args = sys.argv[sys.argv.index('--')+1:]
slug, variant = args[:2]
out = Path('output/dji') / (slug+'-'+variant)
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(Path('public/models/dji',out.name+'.glb').resolve()))
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 7
scene.cycles.max_bounces = 3
scene.cycles.use_denoising = True
scene.render.film_transparent = True
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGBA'
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.view_settings.exposure = .6
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'
    prefs.get_devices()
    for dev in prefs.devices:
        dev.use = dev.type == 'METAL'
    if any(dev.use for dev in prefs.devices):
        scene.cycles.device = 'GPU'
except (TypeError, KeyError, RuntimeError):
    pass

scene.world = bpy.data.worlds.new('Soft grey sweep')
scene.world.color = (.36,.41,.48)
cam = bpy.data.cameras.new('Inspection')
cam.type = 'ORTHO'
cam.clip_start = .0003
scene.camera = bpy.data.objects.new('Inspection', cam)
scene.collection.objects.link(scene.camera)
clay = bpy.data.materials.new('Unpainted')
clay.diffuse_color = (.43,.43,.43,1)
clay.roughness = .35
lights = []
for i,(w,h,power,x,y,z) in enumerate([(1.4,1.7,29,-1.5,1.7,1.6),(.65,2,14,1.9,.8,.6),
                                     (2,.6,31,0,1.4,-1.25),(.6,1.1,3,-.38,.57,2)]):
    light = bpy.data.lights.new('Softbox', 'AREA')
    light.shape = 'RECTANGLE'
    obj = bpy.data.objects.new('Key '+str(i),light)
    scene.collection.objects.link(obj)
    lights.append((obj,w,h,power,x,y,z))

# Project vertices (not the union of axis-aligned boxes) for an exact crop.
import numpy as np
cloud = []
for obj in scene.objects:
    if obj.type != 'MESH':
        continue
    verts = np.empty(len(obj.data.vertices)*3, dtype=np.float32)
    obj.data.vertices.foreach_get('co', verts)
    mat = np.array(obj.matrix_world)
    cloud.append(verts.reshape((-1,3)) @ mat[:3,:3].T + mat[:3,3])
cloud = np.vstack(cloud)
span = np.ptp(cloud,axis=0).max()


def proof(label, az, el, flat=False, focus=None, size=700):
    a, e = math.radians(az), math.radians(el)
    toward = Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
    right = Vector((math.cos(a), math.sin(a),0))
    up = toward.cross(right)
    bases = np.array([right, up, toward])
    projected = cloud @ bases.T
    ext = np.ptp(projected,axis=0)
    center = Vector((projected.min(axis=0) + .5*ext) @ bases)
    width = max(ext[0], ext[1]*1.25)*1.10
    if focus:
        center, width = Vector(focus[:3])*.001, focus[3]*.001
    scene.camera.location = center + toward * span * 3
    scene.camera.rotation_euler = (-toward).to_track_quat('-Z','Y').to_euler()
    cam.ortho_scale = width
    scene.render.resolution_x = size
    scene.render.resolution_y = round(size*.8)
    for obj,w,h,power,x,y,z in lights:
        obj.location = center + (right*x + up*y + toward*z)*span
        obj.rotation_euler = (center-obj.location).to_track_quat('-Z','Y').to_euler()
        obj.data.size, obj.data.size_y = w*span, h*span
        obj.data.energy = power * span**2
    scene.view_layers[0].material_override = clay if flat else None
    scene.render.filepath = str((out / (label+'.png')).resolve())
    bpy.ops.render.render(write_still=True)


proof('front', 0, 0, size=900)
proof('rear', 151, -22)
proof('clay', -37, 21, True)
proof('studio', 24, 15, size=960)
if len(args) > 2:
    az, el, *crop = map(float, args[2:])
    proof('detail', az, el, focus=crop, size=840)
