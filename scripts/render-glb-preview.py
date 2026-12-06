"""Studio-grade Cycles/EEVEE preview renderer for shipped GLB assets.
Reads an actual exported GLB, frames it cleanly in a studio lighting rig with
transparent background, and renders an anti-aliased RGBA PNG for WebP output.
"""
import argparse
import math
import os
import sys
import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
parser = argparse.ArgumentParser()
parser.add_argument("--input", required=True)
parser.add_argument("--output", required=True)
parser.add_argument("--width", type=int, default=900)
parser.add_argument("--height", type=int, default=600)
parser.add_argument("--azimuth", type=float, default=32.0, help="Camera azimuth in degrees from +Z toward +X")
parser.add_argument("--elevation", type=float, default=16.0, help="Camera elevation in degrees")
parser.add_argument("--fov", type=float, default=32.0)
parser.add_argument("--fill", type=float, default=0.78, help="Target vertical/horizontal frame fill ratio")
parser.add_argument("--samples", type=int, default=48)
parser.add_argument("--exposure", type=float, default=0.15)
args = parser.parse_args(argv)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# Configure Cycles (Metal GPU on macOS, CPU fallback) with denoising and AgX/Standard view transform
scene.render.engine = "CYCLES"
scene.cycles.samples = args.samples
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.015
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 8
scene.cycles.diffuse_bounces = 4
scene.cycles.glossy_bounces = 4
scene.cycles.transmission_bounces = 6
scene.cycles.transparent_max_bounces = 8

try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    metal_enabled = False
    for dev in prefs.devices:
        if dev.type == "METAL":
            dev.use = True
            metal_enabled = True
        else:
            dev.use = False
    scene.cycles.device = "GPU" if metal_enabled else "CPU"
except Exception:
    scene.cycles.device = "CPU"

scene.render.resolution_x = args.width
scene.render.resolution_y = args.height
scene.render.resolution_percentage = 100
scene.render.film_transparent = True
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.image_settings.color_depth = "8"

scene.view_settings.view_transform = "AgX"
try:
    scene.view_settings.look = "AgX - Punchy"
except Exception:
    scene.view_settings.look = "None"
scene.view_settings.exposure = args.exposure

# Import shipped GLB
bpy.ops.import_scene.gltf(filepath=os.path.abspath(args.input))

meshes = [obj for obj in scene.objects if obj.type == "MESH"]
if not meshes:
    raise RuntimeError(f"No meshes found in {args.input}")

# Compute exact world-space bounding box
depsgraph = bpy.context.evaluated_depsgraph_get()
min_v = Vector((float("inf"), float("inf"), float("inf")))
max_v = Vector((float("-inf"), float("-inf"), float("-inf")))
corners_world = []
for obj in meshes:
    eval_obj = obj.evaluated_get(depsgraph)
    for corner in eval_obj.bound_box:
        world_pt = eval_obj.matrix_world @ Vector(corner)
        corners_world.append(world_pt)
        min_v.x = min(min_v.x, world_pt.x)
        min_v.y = min(min_v.y, world_pt.y)
        min_v.z = min(min_v.z, world_pt.z)
        max_v.x = max(max_v.x, world_pt.x)
        max_v.y = max(max_v.y, world_pt.y)
        max_v.z = max(max_v.z, world_pt.z)

center = (min_v + max_v) * 0.5
extents = max_v - min_v
radius = max(extents.length * 0.5, 1e-4)

# World ambient lighting (soft dark-neutral studio gradient for metallic & glossy reflections)
world = bpy.data.worlds.new("StudioWorld")
scene.world = world
world.use_nodes = True
wnodes = world.node_tree.nodes
wlinks = world.node_tree.links
wnodes.clear()
out_node = wnodes.new("ShaderNodeOutputWorld")
bg_node = wnodes.new("ShaderNodeBackground")
bg_node.inputs["Color"].default_value = (0.18, 0.21, 0.25, 1.0)
bg_node.inputs["Strength"].default_value = 0.55
wlinks.new(bg_node.outputs["Background"], out_node.inputs["Surface"])

# Camera setup: Note Blender imports glTF +Z front as -Y, +Y up as +Z, +X right as +X.
# Azimuth 0 looks from glTF +Z (Blender -Y) toward origin; positive azimuth moves toward +X.
az = math.radians(args.azimuth)
el = math.radians(args.elevation)
cam_dir = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))).normalized()

cam_data = bpy.data.cameras.new("StudioCam")
cam_data.sensor_fit = "VERTICAL"
cam_data.lens_unit = "FOV"
cam_data.angle = math.radians(args.fov)
cam_data.clip_start = radius * 0.01
cam_data.clip_end = radius * 100.0
cam_obj = bpy.data.objects.new("StudioCam", cam_data)
scene.collection.objects.link(cam_obj)
scene.camera = cam_obj

# Fit all 8 bounding corners tightly inside the frame with target fill ratio
aspect = args.width / args.height
tan_half_y = math.tan(math.radians(args.fov) * 0.5)
tan_half_x = tan_half_y * aspect

world_up = Vector((0.0, 0.0, 1.0))
right = world_up.cross(cam_dir).normalized()
up = cam_dir.cross(right).normalized()

req_dist = 0.0
for pt in corners_world:
    rel = pt - center
    x_proj = abs(rel.dot(right))
    y_proj = abs(rel.dot(up))
    z_proj = rel.dot(cam_dir)
    d_x = z_proj + x_proj / (tan_half_x * args.fill)
    d_y = z_proj + y_proj / (tan_half_y * args.fill)
    req_dist = max(req_dist, d_x, d_y)

cam_obj.location = center + cam_dir * req_dist
look_rot = (center - cam_obj.location).to_track_quat("-Z", "Y")
cam_obj.rotation_euler = look_rot.to_euler()

# Three-point studio softbox lighting relative to camera frame
def add_softbox(name, offset_vec, size_x, size_y, energy, color):
    ldata = bpy.data.lights.new(name, type="AREA")
    ldata.shape = "RECTANGLE"
    ldata.size = size_x
    ldata.size_y = size_y
    ldata.energy = energy
    ldata.color = color
    lobj = bpy.data.objects.new(name, ldata)
    scene.collection.objects.link(lobj)
    lobj.location = center + offset_vec
    lobj.rotation_euler = (center - lobj.location).to_track_quat("-Z", "Y").to_euler()
    return lobj

scale_e = (radius * 2.5) ** 2
# Key light (warm softbox front-left-top)
add_softbox("Key", (-right * 1.6 + cam_dir * 1.4 + up * 1.8) * radius * 2.1, radius * 2.4, radius * 3.0, 48.0 * scale_e, (1.0, 0.98, 0.95))
# Fill light (cool softbox front-right)
add_softbox("Fill", (right * 2.0 + cam_dir * 1.1 + up * 0.5) * radius * 2.2, radius * 2.6, radius * 2.8, 22.0 * scale_e, (0.86, 0.92, 1.0))
# Rim light (crisp top-back highlight to carve out dark silhouettes like Series X / PS5 core)
add_softbox("Rim", (-cam_dir * 1.7 + right * 0.8 + up * 1.9) * radius * 2.0, radius * 3.2, radius * 1.6, 55.0 * scale_e, (0.94, 0.97, 1.0))
# Top bounce for concave vents and horizontal decks
add_softbox("Top", (up * 2.6 + cam_dir * 0.3) * radius * 1.6, radius * 2.8, radius * 2.8, 18.0 * scale_e, (0.98, 0.99, 1.0))

os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
scene.render.filepath = os.path.abspath(args.output)
bpy.ops.render.render(write_still=True)
print(f"Rendered {args.output} ({args.width}x{args.height}, device={scene.cycles.device})")
