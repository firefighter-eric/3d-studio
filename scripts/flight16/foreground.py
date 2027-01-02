"""Light the actual camera-bank GLB for the bottom of the portrait gate.
The original reference is not an input to any image, texture or sound pass.
"""

import math
from pathlib import Path
import sys
import bpy
from mathutils import Vector, Matrix

dest = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(
    filepath=str(Path("public/models/starbase-viewpoint.glb").resolve())
)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 96
scene.cycles.max_bounces = 5
scene.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for dev in prefs.devices:
        dev.use = dev.type == "METAL"
    if any(dev.use for dev in prefs.devices):
        scene.cycles.device = "GPU"
except (TypeError, RuntimeError, KeyError):
    pass

scene.world = bpy.data.worlds.new("Sea haze")
scene.world.color = (0.123, 0.159, 0.249)
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.view_settings.exposure = -0.14
scene.render.film_transparent = True
scene.render.resolution_percentage = 100
scene.render.resolution_x = 2160
scene.render.resolution_y = 320
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.filepath = str(dest)
lamp = bpy.data.lights.new("Low sun", "SUN")
lamp.angle = math.radians(1.7)
lamp.energy = 6.35
lamp.color = (1, 0.795, 0.57)
sun = bpy.data.objects.new("Sun", lamp)
scene.collection.objects.link(sun)
sun.rotation_euler = Vector((0.53, -0.58, -0.38)).to_track_quat("-Z", "Y").to_euler()
bank = scene.objects["bank-fence"]
camera = bpy.data.objects.new("Full gate crop", bpy.data.cameras.new("Camera"))
scene.collection.objects.link(camera)
scene.camera = camera
camera.location = (0, bank["cameraY"], bank["cameraZ"])
roll = math.radians(-2.119)
camera.rotation_euler = (
    Matrix.Rotation(math.pi / 2, 3, "X") @ Matrix.Rotation(roll, 3, "Z")
).to_euler()
camera.data.lens = 465 * camera.data.sensor_width / 540
camera.data.clip_start = 0.03

# Fine-grained shadowing below the vertex colour grid.
for mat in bpy.data.materials:
    if not mat.name.startswith("coast-") or not mat.node_tree:
        continue
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    shader = next((n for n in nodes if n.type == "BSDF_PRINCIPLED"), None)
    if not shader:
        continue
    coords = nodes.new("ShaderNodeTexCoord")
    scale = nodes.new("ShaderNodeVectorMath")
    scale.operation = "MULTIPLY"
    scale.inputs[1].default_value = (
        (1, 1, 0.084)
        if mat.name in ("coast-timber", "coast-bark", "coast-grain")
        else (1, 1, 1)
    )
    links.new(coords.outputs["Object"], scale.inputs[0])
    grain = nodes.new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = 103
    grain.inputs["Roughness"].default_value = 0.75
    grain.inputs["Detail"].default_value = 3
    links.new(scale.outputs[0], grain.inputs["Vector"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.0082
    bump.inputs["Strength"].default_value = 0.75
    links.new(grain.outputs["Fac"], bump.inputs["Height"])
    # Keep the authored tangent-space finish under the finer shore grain.
    normal = shader.inputs["Normal"]
    if normal.is_linked:
        links.new(normal.links[0].from_socket, bump.inputs["Normal"])
    links.new(bump.outputs["Normal"], normal)
bpy.ops.render.render(write_still=True)
