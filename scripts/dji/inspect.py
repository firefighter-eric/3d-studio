"""Review the shipped mesh from orthographic, clay and reflection angles."""
import bpy
import math
import sys
from mathutils import Vector
from pathlib import Path

args = sys.argv[sys.argv.index('--')+1:]
slug, variant = args[:2]
collection = variant == 'collection'
out = Path('output/collection',slug,'review') if collection else Path('output/dji',slug+'-'+variant)
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
asset = Path('public/models/collection',slug+'.glb') if collection else Path('public/models/dji',out.name+'.glb')
bpy.ops.import_scene.gltf(filepath=str(asset.resolve()))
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
pocket = slug in ('osmo-pocket-4p', 'osmo-pocket-4')
scene.view_settings.exposure = .88 if pocket else .6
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
boxes = [(1.4,1.7,29,-1.5,1.7,1.6),(.65,2,14,1.9,.8,.6),
         (2,.6,31,0,1.4,-1.25),(.6,1.1,3,-.38,.57,2)]
if pocket:
    # Broad fill on the key deck, two thin highlights along the motor caps.
    boxes = [(1.68,1.25,32,-1.3,1.62,1.35),(.48,2.36,16,1.77,.29,.81),
             (2,.59,19,0,1.46,-1.35),(.99,1.67,7,-.969,.21,1.72),
             (1.53,.5,6,.34,-1.19,1.95)]
for i,(w,h,power,x,y,z) in enumerate(boxes):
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

if slug == 'osmo-360':
    proof('front-clay', 0, 0, True, size=900)
    proof('back', 180, 0, size=900)
    proof('side', 90, 0, size=900)
    proof('battery', -115, 18, size=800)
    proof('top', 0, 89.99, size=880)
    proof('mount', 10, -71, focus=(0, 0, 1, 72), size=960)
    proof('keys', 60, -7, focus=(26, -2, 20, 52), size=860)
    proof('studio-clay', 24, 15, True, size=960)

if slug in ('neo','neo-2','goggles-3','romo-p','meta-ray-ban-wayfarer-gen-2'):
    proof('studio-clay', 24, 15, True, size=960)
    proof('front-clay', 0, 0, True, size=900)
    proof('top', 180, 89.99, size=880)
    proof('belly', 11, -73, size=840)
    if len(args) > 2:
        proof('detail-clay', az, el, True, focus=crop, size=840)

if pocket:
    proof('front-clay', 0, 0, True, size=900)
    proof('studio-clay', 24, 15, True, size=960)
    dual = slug.endswith('4p')
    z = 135.76 if dual else 130.95
    # Centres include the change of origin in import-dji.ts.
    dy = -6.66 if dual else -2.30
    proof('optics', 19, 6, focus=(0, dy-12, z, 71 if dual else 54), size=960)
    proof('optics-clay', 19, 6, True, focus=(0, dy-12, z, 71 if dual else 54), size=960)
    proof('controls', -18, 9, focus=(0, dy-12, 32, 69), size=820)
    proof('grip', -164, 9, focus=(0, dy+12, 48, 121), size=820)
    proof('side', 113, 9, focus=(0, dy, 48, 121), size=820)
    proof('profile', 90, 0, focus=(0, 0, z-11, 98 if dual else 83), size=840)
    proof('port', 4, -72, focus=(0, dy, 1, 32), size=720)
