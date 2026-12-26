"""Factory-only Cycles studio for the fir. The camera, floor, panelling and
lights live in separate collections and never enter the exported model.
Run through prepare.mjs archive, or directly for GLB review.
"""

from pathlib import Path
from math import sin, cos, radians
import sys
import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1 :]
action, target = args[:2]
source = Path(target).resolve()
archive = action == "archive"
card = action == "thumbnail"
review = action == "review"
if not bpy.app.background:
    raise RuntimeError("The fir studio is a background render step")
if review or card:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(Path(args[2]).resolve()))
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.render.film_transparent = card or review
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.view_settings.exposure = 0.1 if review or card else -0.974
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA" if scene.render.film_transparent else "RGB"
scene.render.resolution_percentage = 100
scene.render.resolution_x, scene.render.resolution_y = (1590, 1060) if card else (1536, 2048)
scene.cycles.samples = 26 if card else 64
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.014
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 6
scene.cycles.diffuse_bounces = 3
scene.cycles.glossy_bounces = 4
scene.cycles.sample_clamp_indirect = 5.75
if "cycles" in bpy.context.preferences.addons:
    try:
        devices = bpy.context.preferences.addons["cycles"].preferences
        devices.compute_device_type = "METAL"
        devices.get_devices()
        for device in devices.devices:
            device.use = device.type == "METAL"
        if any(d.use for d in devices.devices):
            scene.cycles.device = "GPU"
    except (ValueError, TypeError, RuntimeError):
        scene.cycles.device = "CPU"
scene.render.use_persistent_data = not archive and not card
scene.world = bpy.data.worlds.new("Forest studio") if archive or card or review else scene.world
scene.world.use_nodes = True
bg = scene.world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.381, 0.42, 0.535, 1)
bg.inputs[1].default_value = 0.617 if card or review else 0.132
set_dec = bpy.data.collections.new("02   /   Winter room")
studio = bpy.data.collections.new("03   /   Studio lights")
scene.collection.children.link(set_dec)
scene.collection.children.link(studio)


def material(name, base, rough=0.51, metal=0.0, grain=None):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = (*base, 1)
    nodes = mat.node_tree.nodes
    link = mat.node_tree.links.new
    shader = nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*base, 1)
    shader.inputs["Roughness"].default_value = rough
    shader.inputs["Metallic"].default_value = metal
    if grain:
        uv = nodes.new("ShaderNodeTexCoord")
        scale = nodes.new("ShaderNodeVectorMath")
        scale.operation = "MULTIPLY"
        scale.inputs[1].default_value = grain
        link(uv.outputs["Generated"], scale.inputs[0])
        noise = nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 2.731
        noise.inputs["Detail"].default_value = 6.35
        noise.inputs["Roughness"].default_value = 0.711
        noise.inputs["Distortion"].default_value = 0.461
        link(scale.outputs[0], noise.inputs["Vector"])
        ramp = nodes.new("ShaderNodeValToRGB")
        for el, k, q in zip(ramp.color_ramp.elements, (0.315, 1.48), (0.22, 0.724)):
            el.position = q
            el.color = (*(v * k for v in base), 1)
        link(noise.outputs["Fac"], ramp.inputs[0])
        link(ramp.outputs[0], shader.inputs["Base Color"])
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.287
        bump.inputs["Distance"].default_value = 0.001156
        link(noise.outputs["Fac"], bump.inputs["Height"])
        link(bump.outputs[0], shader.inputs["Normal"])
    return mat


def prop(name, mat, p, d, bevel=0):
    w, h, k = [v * 0.5 for v in d]
    verts = [(x, y, z) for z in (-k, k) for x, y in ((-w, -h), (w, -h), (w, h), (-w, h))]
    faces = [(3, 2, 1, 0), (4, 5, 6, 7)] + [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.materials.append(mat)
    ob = bpy.data.objects.new(name, mesh)
    set_dec.objects.link(ob)
    ob.location = p
    if bevel:
        mod = ob.modifiers.new("Rolled edge", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        mod.harden_normals = True
    return ob


def light(name, p, target, energy, color, size, shape="DISK"):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.color = color
    data.shape = shape
    if shape == "RECTANGLE":
        data.size, data.size_y = size
    else:
        data.size = size
    obj = bpy.data.objects.new(name, data)
    studio.objects.link(obj)
    obj.location = p
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()
    return obj


def camera(az, el, aim, distance, height, dof=0):
    a, e = radians(az), radians(el)
    eye.location = Vector(aim) + Vector((sin(a) * cos(e), -cos(a) * cos(e), sin(e))) * distance
    eye.rotation_euler = (Vector(aim) - eye.location).to_track_quat("-Z", "Y").to_euler()
    lens.sensor_fit = "VERTICAL"
    lens.sensor_height = 24
    lens.lens = distance * 24 / height
    lens.dof.use_dof = dof > 0
    lens.dof.focus_distance = distance
    lens.dof.aperture_fstop = max(0.5, dof)
    lens.dof.aperture_blades = 9


lens = bpy.data.cameras.new("Portrait")
lens.clip_start = 0.002
lens.clip_end = 180
eye = bpy.data.objects.new("Portrait / 24 mm gate", lens)
studio.objects.link(eye)
scene.camera = eye


def room():
    walnut = [
        material(
            "Quarter sawn %02d" % j,
            (0.124 + 0.012 * j, 0.062 + j * 0.006, 0.03 + 0.004 * j),
            0.349,
            0.047,
            (2.3 + 0.27 * j, 22, 3),
        )
        for j in range(7)
    ]
    wall = material("Deep evergreen", (0.011, 0.034, 0.031), 0.617, 0.02, (111, 12, 71))
    mould = material("Lacquered wood", (0.012, 0.04, 0.036), 0.389, 0.037)
    inlay = material("Aged brass", (0.471, 0.24, 0.067), 0.341, 0.753)
    joint = material("Oak shadow", (0.038, 0.019, 0.009), 0.719)
    prop("Underlay", joint, (0, -2.32, -0.067), (22, 15, 0.071))
    for j in range(47):
        y = 3.223 - 0.224 * j
        for i in (-1, 0, 1):
            x = i * 4.44 + 0.928 * sin(11 * j + 1.97)
            prop("Floor", walnut[(j * 19 + i * 13) % 7], (x, y, -0.01843), (4.439, 0.223, 0.036), 0.00131)
    prop("Painted wall", wall, (0, 3.432, 3.85), (17, 0.22, 8.04), 0.012)
    for z, h, d, mat in (
        (0.107, 0.214, 0.102, mould),
        (0.037, 0.074, 0.156, mould),
        (0.191, 0.015, 0.125, inlay),
        (0.241, 0.053, 0.123, mould),
        (0.289, 0.043, 0.086, mould),
        (1.024, 0.128, 0.088, mould),
        (1.085, 0.019, 0.11, inlay),
        (1.135, 0.092, 0.127, mould),
        (1.196, 0.035, 0.092, mould),
    ):
        prop("Skirting", mat, (0, 3.335 - d / 2, z), (17, d, h), 0.005)
    for j in range(-4, 5):
        x = 1.576 * j
        for lo, hi in ((0.387, 0.874), (1.427, 6.777)):
            for dx, d, mat in ((0.679, 0.063, mould), (0.639, 0.022, mould), (0.611, 0.013, mould)):
                h = hi - lo - 2 * (0.679 - dx)
                for sign in (-1, 1):
                    pos = (x + sign * dx, 3.323 - d * 0.392, (lo + hi) / 2)
                    prop("Raised moulding", mat, pos, (d, d, h + d), 0.176 * d)
                    prop("Rail", mat, (x, pos[1], pos[2] + sign * h / 2), (2 * dx - d, d, d), 0.176 * d)


def halation():
    group = bpy.data.node_groups.new("Warm filaments", "CompositorNodeTree")
    group.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    scene.compositing_node_group = group
    layers = group.nodes.new("CompositorNodeRLayers")
    layers.location = (-360, 0)
    source = layers.outputs["Image"]
    for j, (size, gain, threshold) in enumerate(((0.297, 0.582, 2.791), (0.698, 0.384, 3.587))):
        glare = group.nodes.new("CompositorNodeGlare")
        glare.inputs["Type"].default_value = "Fog Glow"
        glare.inputs["Quality"].default_value = "High"
        glare.inputs["Size"].default_value = size
        glare.inputs["Threshold"].default_value = threshold
        glare.inputs["Strength"].default_value = gain
        glare.location = (j * 281, 0)
        group.links.new(source, glare.inputs["Image"])
        source = glare.outputs["Image"]
    outlet = group.nodes.new("NodeGroupOutput")
    outlet.location = (641, 0)
    group.links.new(source, outlet.inputs["Image"])


def setup():
    camera(-2, 2.1, (0, 0, 2.43), 12.685, 5.82, 2.5)
    if not (review or card):
        room()
        halation()
        light("Wash", (-2.7, 1, 5.43), (0, 3.2, 3.67), 63, (0.423, 0.805, 1), 3.61)
        light("Wood bounce", (3.61, 1.29, 1.94), (0.2, 3.3, 0.871), 68, (1.0, 0.42, 0.133), 2.14)
    strength = 0.971 if review or card else 0.715
    light(
        "Key",
        (-3.842, -3.77, 5.734),
        (0, 0, 2.413),
        724 * strength,
        (1, 0.823, 0.657),
        (2.13, 3.92),
        "RECTANGLE",
    )
    light(
        "Silver",
        (3.45, -3.14, 5.828),
        (0, 0, 2.73),
        536 * strength,
        (0.667, 0.793, 1),
        (1.37, 3.741),
        "RECTANGLE",
    )
    light(
        "Rim",
        (-2.443, 1.764, 4.595),
        (0, 0, 2.529),
        681 * strength,
        (1.0, 0.601, 0.346),
        (0.872, 3.96),
        "RECTANGLE",
    )
    light(
        "Edge",
        (2.3, 1.951, 4.633),
        (0, 0, 2.413),
        567 * strength,
        (0.588, 0.807, 1),
        (0.73, 3.213),
        "RECTANGLE",
    )
    light("Gold", (0.123, -0.74, 7.82), (0, 0, 4.76), 145, (1, 0.744, 0.556), 2.418)
    light(
        "Reflected key",
        (-1.977, -3.144, 0.776),
        (0, 0, 0.094),
        78 * strength,
        (1, 0.551, 0.301),
        (1.006, 0.694),
        "RECTANGLE",
    )
    light(
        "Window",
        (0, -5.412, 2.263),
        (0, 0, 2.255),
        146 * strength,
        (1, 0.973, 0.924),
        (1.966, 2.87),
        "RECTANGLE",
    )
    if card:
        camera(7, 4.1, (0, 0, 2.407), 15.346, 5.57)
    if review:
        camera(7, 2, (0, 0, 2.45), 15.346, 5.43)


if archive or card or review:
    setup()


def capture(path):
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


if archive:
    # Keep F12 ready, but hide the backdrop and lamp wireframes in the
    # modelling viewport. The model hierarchy remains accessible on its own.
    set_dec.hide_viewport = True
    studio.hide_viewport = True
    for ob in scene.objects:
        if ob.get("part"):
            ob.name = "Fir." + ob["part"]
    for mat in bpy.data.materials:
        if mat.name.startswith("Space."):
            mat.name = "Fir." + mat.name[6:]
        if mat.name.endswith("Needle"):
            mat.diffuse_color = (0.021, 0.119, 0.053, 1)
        elif mat.name.endswith("Trunk"):
            mat.diffuse_color = (0.124, 0.06, 0.026, 1)
    for area in bpy.context.screen.areas:
        if area.type == "VIEW_3D":
            space = area.spaces.active
            space.shading.color_type = "MATERIAL"
            space.overlay.show_overlays = False
            space.region_3d.view_rotation = eye.rotation_euler.to_quaternion()
            space.region_3d.view_location = Vector((0, 0, 2.483))
            space.region_3d.view_distance = 8.33
    # Use CPU by default on other workstations. The render command will
    # select Metal when a usable Cycles device is present.
    scene.cycles.device = "CPU"
    bpy.ops.wm.save_as_mainfile(filepath=str(source) + ".blend", compress=True, copy=True)
elif card:
    capture(str(source) + ".png")
else:
    import json

    plan = json.loads(args[3] if review else args[2])
    for name, az, el, aim, dist, span, w, h, fstop, samples in plan:
        scene.render.resolution_x, scene.render.resolution_y = w, h
        scene.cycles.samples = samples
        scene.view_layers[0].material_override = (
            material("Porcelain", (0.321, 0.331, 0.35)) if name.startswith("clay") else None
        )
        camera(az, el, aim, dist, span, fstop)
        capture(str(source.parent / (name + ".png")))
