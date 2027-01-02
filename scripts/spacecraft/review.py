"""Inspect the shipped GLB in Cycles, with optional matched orthographic crops in metres."""

import json
import math
import sys
from pathlib import Path
import bpy
from mathutils import Vector, Matrix
import numpy as np

key, *extra = sys.argv[sys.argv.index("--") + 1 :]
out = Path("output/spacecraft") / key
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str((Path("public/models") / (key + ".glb")).resolve()))
scene = bpy.context.scene
if key == "flight16-earth":
    from runpy import run_path

    atmosphere_rim = run_path(str(Path(__file__).with_name("atmosphere.py")))["atmosphere_rim"]
    atmosphere_rim(bpy.data.materials["geo-sky"])
scene.render.engine = "CYCLES"
scene.cycles.max_bounces = 4
scene.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = d.type == "METAL"
    if any(d.use for d in prefs.devices):
        scene.cycles.device = "GPU"
except (TypeError, RuntimeError, KeyError):
    pass
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.view_settings.exposure = 0.46
scene.render.resolution_percentage = 100
scene.render.film_transparent = True
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.world = bpy.data.worlds.new("Fill")
scene.world.color = (0.4, 0.435, 0.49)
camera = bpy.data.objects.new("Inspection", bpy.data.cameras.new("Review"))
scene.collection.objects.link(camera)
scene.camera = camera
camera.data.type = "ORTHO"
camera.data.clip_end = 1200
camera.data.clip_start = 0.001
clay = bpy.data.materials.new("Slip")
clay.diffuse_color = (0.32, 0.345, 0.375, 1)
clay.roughness = 0.4
cloud = []
for obj in scene.objects:
    if obj.type == "MESH":
        v = np.empty(len(obj.data.vertices) * 3, dtype=np.float32)
        obj.data.vertices.foreach_get("co", v)
        m = np.array(obj.matrix_world)
        cloud.append(v.reshape((-1, 3)) @ m[:3, :3].T + m[:3, 3])
cloud = np.vstack(cloud)
size = np.ptp(cloud, axis=0)
span = float(size.max())
lights = []
# A low strip on the camera side lights the broad nadir face in grazing views.
nadir_fill = [(2.4, 1.9, 19, 0.18, -1.54, 0.84)] if key in ("starlink-v2-mini", "starlink-direct", "starlink-v3", "starlink-mobile-2", "starlink-v2") else []
for w, h, p, x, y, z in [
    (1.5, 0.75, 19, 1, 1.7, 1.5),
    (0.22, 2, 8, -1.4, 0.9, 0.2),
    (2, 0.5, 33, 0, 1.45, -1.2),
    (2.8, 0.22, 5, -0.3, 0.4, 1.8),
    *nadir_fill,
]:
    lamp = bpy.data.lights.new("Strip", "AREA")
    lamp.shape = "RECTANGLE"
    obj = bpy.data.objects.new("Panel", lamp)
    scene.collection.objects.link(obj)
    lights.append((obj, w, h, p, x, y, z))


# Interior photographs and neutral clay inspections need fill inside the opaque shell.
cabin_fill = {
    "super-heavy-b7-1": ((-2.1, -4.1, 2.21, 36), (2.88, -3.75, 1.74, 39), (1.37, -2.09, 3.74, 28)),
    "super-heavy-b2-1": ((-2.2, -4, 2.18, 38), (2.912, -3.66, 1.68, 33), (-.29, -1.63, 1.175, 42)),
    "super-heavy-bn2-1": ((-2.4, -2.25, 6.19, 47), (2.1, -2.65, 5.76, 41), (0.3, 1.73, 6.321, 17)),
    "dragon-v2": ((0, -0.827, 2.542, 21), (0.437, 0.273, 2.837, 9), (-0.43, 0.194, 1.414, 4.6)),
    "dragon-polaris": (
        (-0.17, 0.443, 5.925, 5.6),
        (-0.329, -0.713, 5.394, 2.97),
        (-0.273, 0.137, 0.286, 8.3),
    ),
}
for x, y, z, p in cabin_fill.get(key, ()):
    lamp = bpy.data.lights.new("Cabin fill", "POINT")
    lamp.shadow_soft_size = 0.292
    lamp.energy = p
    ob = bpy.data.objects.new("Cabin fill", lamp)
    scene.collection.objects.link(ob)
    ob.location = (x, y, z)


def render(label, az, el, crop=None, flat=False, roll=0, width=860, height=720, distance=None, orbit_light=False):
    az, el, roll = map(math.radians, (az, el, roll))
    eye = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    right = Vector((math.cos(az), math.sin(az), 0))
    up = eye.cross(right)
    c, s = math.cos(roll), math.sin(roll)
    right, up = c * right + s * up, c * up - s * right
    basis = (right, up, eye)
    camera.rotation_euler = Matrix(basis).transposed().to_euler()
    projected = cloud @ np.array(basis).T
    mid = Vector(((projected.min(0) + projected.max(0)) / 2) @ np.array(basis))
    ext = np.ptp(projected, axis=0)
    frame = max(ext[0] / width, ext[1] / height) * max(width, height)
    frame *= 1.11 if label == "card" else 1.05
    object_center = mid.copy()
    if crop:
        mid, frame = Vector(crop[:3]), crop[3]
    # A perspective crop gives its frame span at the subject centre, in metres.
    camera.data.type = "PERSP" if distance else "ORTHO"
    camera.data.clip_end = max(1200, (distance or span * 2.15) + span)
    if distance:
        camera.data.lens = distance * camera.data.sensor_width / frame
    camera.location = mid + eye * (distance or span * 2.15)
    camera.data.ortho_scale = frame
    # A harder key and a narrow reflected strip help check panel seams.
    # These lights belong to the inspection scene only.
    setup = lights
    scene.world.color = (0.165, 0.186, 0.233) if orbit_light else (0.4, 0.435, 0.49)
    if key in ("starship-mk2", "super-heavy-bn2-1", "super-heavy-b2-1", "super-heavy-b7-1", "starship-edome", "starship-edome-2", "super-heavy-b6-1", "starship-s24-1", "starship-s26-1", "starship-s24-2", "starship-hot-stage-test", "super-heavy-b14-1", "starship-tt16", "super-heavy-b18-1", "super-heavy-b18-3", "starship-s39-1", "starship-s43-1", "starship-nc12", "starship-nc31", "super-heavy-landing-tank", "starship-s26", "super-heavy-b23", "starship-s43", "starbase-tower-2", "starbase-chopsticks", "starbase-ship-qd", "starbase-viewpoint", "starbase-mount-2", "starbase-pad-2", "starbase-tank-farm", "starbase-deluge-yard", "starbase-pad-1", "starbase-crawler-crane", "starbase-trench-1", "starlink-group-31-3", "starship-pez-dispenser", "starbase-coast", "starbase-build-site", "starbase-booster-transport", "starbase-ship-transport", "dragon-c101", "hawthorne-mission-control", "flight16-earth", "flight16-webcast-studio", "starbase-raptor-gallery") and not flat:
        # Polished steel needs tall reflected flags to expose ripples and panel joins.
        scene.world.color = (0.75, 0.823, 0.986)
        setup = [
            (lights[0][0], 1.23, 2.16, 22, -0.9, 0.14, 1.02),
            (lights[1][0], 0.43, 2.19, 8.6, 1.22, 0.28, 0.87),
            (lights[2][0], 2.04, 0.61, 34.0, -0.22, 1.32, -0.78),
            (lights[3][0], 1.2, 1.76, 6.4, 0.2, -0.81, -1.54),
        ]
    if orbit_light:
        setup = [
            (lights[0][0], 0.27, 0.22, 25, -1.22, 1.62, 0.85),
            (lights[1][0], 0.25, 1.33, 3.2, 0.93, 0.55, -0.5),
            (lights[2][0], 0.52, 0.19, 0.81, -0.136, 1.45, -0.601),
            (lights[3][0], 1.54, 0.72, 4.1, 0.2, -1, 0.88),
        ]
    for light, *_ in lights:
        light.data.energy = 0
    # An aerial plate can put a small assembly far off the optical axis.
    # Keep the studio lighting on the subject in those wide comparisons.
    focus = object_center if frame > 2 * span else mid
    for light, w, h, p, x, y, z in setup:
        light.location = focus + span * (right * x + up * y + eye * z)
        light.rotation_euler = (focus - light.location).to_track_quat("-Z", "Y").to_euler()
        light.data.size, light.data.size_y = w * span, h * span
        light.data.energy = p * span**2
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.cycles.samples = 16 if label == "card" else 8
    scene.view_layers[0].material_override = clay if flat else None
    scene.render.filepath = str((out / (label + ".png")).resolve())
    bpy.ops.render.render(write_still=True)


# Keep the gallery composition stable when running a detail-only inspection.
flight16_cards = {
    "starbase-raptor-gallery": (-16, 22, 0),
    "flight16-webcast-studio": (-25, 31, 0),
    "flight16-earth": (112, 7, 0),
    "hawthorne-mission-control": (-53, 21, 0),
    "dragon-c101": (23, -13, 0),
    "starbase-ship-transport": (53, 23, 0),
    "starbase-booster-transport": (-53, 23, 0),
    "starbase-build-site": (96, 29, 0),
    "starbase-coast": (20, 45, 0),
    "starship-pez-dispenser": (-33, 12, 0),
    "starlink-group-31-3": (130, 32, 0),
    "starbase-trench-1": (2, 39, 0),
    "starbase-crawler-crane": (-34, 12, -20),
    "starbase-pad-1": (-83, -7, 54),
    "starbase-deluge-yard": (-26, 33, 5),
    "starbase-tank-farm": (33, 33, 17),
    "starbase-pad-2": (-49, 24, 0),
    "starbase-mount-2": (139, 33, 0),
    "super-heavy-b23": (159, -15, 54),
    "starship-s43": (132, -9, 54),
    "starbase-tower-2": (-49, -8, 51),
    "starbase-chopsticks": (-34, 18, 0),
    "starbase-ship-qd": (-56, 21, 0),
    "starbase-viewpoint": (56, 27, 0),
}
shots = json.loads(extra[0]) if extra else []
if not any(s[0] == "card" for s in shots):
    azimuth, elevation, roll = flight16_cards.get(key, (20, -12, 54))
    card = ["card", azimuth, elevation, None, False, roll, 1200, 900]
    if key == "starship-s43":
        card.append({"portOpen": True})
    shots.insert(0, card)
# The transport stand carries the vehicle's local origin in metres.
# Load the independent GLB only for fitted shots, preserving the
# contact pose and the separate catalog thumbnail.
carried = []
if any(len(s) == 9 and isinstance(s[8], dict) and s[8].get("loaded") for s in shots):
    stand = next(o for o in scene.objects if "loadedBase" in o)
    vehicle = stand["vehicle"]
    if vehicle not in {"super-heavy-b23", "starship-s43"}:
        raise ValueError("Unknown vehicle for fitted shot")
    prior = set(scene.objects)
    bpy.ops.import_scene.gltf(filepath=str((Path("public/models") / (vehicle + ".glb")).resolve()))
    body = scene.objects[vehicle]
    # Imported GLB roots can be in quaternion mode, in which assigning
    # rotation_euler leaves the orientation unchanged.
    mount = Matrix.Translation((0, 0, stand["loadedBase"])) @ Matrix.Rotation(stand.get("vehicleYaw", 0), 4, "Z")
    body.matrix_basis = mount @ body.matrix_basis
    if vehicle == "starship-s43":
        for end in ("aft", "forward"):
            for side, sign in (("left", -1), ("right", 1)):
                hinge = scene.objects[end + "-flap-" + side]
                angle = sign * stand[end + "Fold"]
                hinge.matrix_basis = hinge.matrix_basis @ Matrix.Rotation(angle, 4, "Z")
    scene.view_layers[0].update()
    carried = [o for o in scene.objects if o not in prior]
    for o in carried:
        if o.get("hideOnInspection") or o.name == "b23-residual-frost":
            o.hide_render = True
            for part in o.children_recursive:
                part.hide_render = True
    carried = [o for o in carried if not o.hide_render]

for shot in shots:
    if carried:
        loaded = len(shot) == 9 and isinstance(shot[8], dict) and shot[8].get("loaded")
        for o in carried:
            o.hide_render = not loaded
    if len(shot) == 9 and isinstance(shot[8], dict):
        pose = shot[8]
        if pose.get("lidLift"):
            dome = scene.objects[pose.get("lidPart", "sn72-upper")]
            base_z = dome.location.z
            dome.location.z += pose["lidLift"]
        if pose.get("releasePlate"):
            gate = scene.objects["sliding-payload-door"]
            plate = scene.objects["flight-article-1"]
            door_start, cargo_start = gate.location.copy(), plate.location.copy()
            gate.location.z += 1.153
            gate.location.y -= .36
            plate.location.y += 4.973
        if pose.get("land2011") or pose.get("exclude") or pose.get("inspection") or pose.get("portOpen"):
            recovery = [(obj, obj.matrix_basis.copy(), obj.hide_render) for obj in scene.objects]
            for obj, _, _ in recovery:
                if pose.get("portOpen") and "stowedOffset" in obj:
                    x, y, z = obj["stowedOffset"]
                    obj.location += Vector((x, -z, y))
                if pose.get("inspection"):
                    if "inspectionOffset" in obj:
                        x, y, z = obj["inspectionOffset"]
                        obj.location += Vector((x, -z, y))
                    if "inspectionTurn" in obj:
                        x, y, z = obj["inspectionTurn"]
                        for axis, angle in (("X", x), ("Z", y), ("Y", -z)):
                            if angle:
                                obj.matrix_basis = obj.matrix_basis @ Matrix.Rotation(angle, 4, axis)
                if ((pose.get("land2011") and obj.get("jettison")) or obj.name in pose.get("exclude", [])
                        or (pose.get("portOpen") and obj.get("hideWhenStowed"))
                        or (pose.get("inspection") and obj.get("hideOnInspection"))):
                    obj.hide_render = True
                    for child in obj.children_recursive:
                        child.hide_render = True
                if not pose.get("land2011"):
                    continue
                if "landQuat" in obj:
                    x, y, z, w = obj["landQuat"]
                    obj.rotation_mode = "QUATERNION"
                    obj.rotation_quaternion = (w, x, -z, y)
                if "landPos" in obj:
                    x, y, z = obj["landPos"]
                    obj.location = (x, -z, y)
                if "travel" in obj:
                    obj.location.z += obj["travel"]
        if pose.get("turnRF"):
            axes = [ob for ob in scene.objects if "rfPitch" in ob]
            normal = [axis.matrix_basis.copy() for axis in axes]
            for axis, rest in zip(axes, normal):
                axis.matrix_basis = rest @ Matrix.Rotation(axis["rfPitch"], 4, "X")
        if pose.get("stowPanel"):
            antenna = scene.objects["cellular-face"]
            extended_y = antenna.location.y
            antenna.location.y = antenna["stowedY"]
            links = list(scene.objects["mobile-bridge"].children_recursive)
            for part in links:
                part.hide_render = True
        if pose.get("spread"):
            hinged = [(ob, ob.matrix_basis.copy()) for ob in scene.objects
                      if "spreadYaw" in ob or "spreadX" in ob]
            for ob, _ in hinged:
                if "spreadX" in ob:
                    ob.location.x = ob["spreadX"]
                if "spreadZ" in ob:
                    ob.location.z = ob["spreadZ"]
                if "spreadYaw" in ob:
                    ob.rotation_mode = "XYZ"
                    ob.rotation_euler = (0, 0, ob["spreadYaw"])
        if pose.get("liftPanel"):
            panel = scene.objects["cellular-face"]
            installed = panel.location.copy()
            panel.location.z -= panel["inspectionLift"]
        if pose.get("turnSolar"):
            roots = [ob for ob in scene.objects if "solarTurn" in ob]
            aligned = [arm.matrix_basis.copy() for arm in roots]
            for arm, rest in zip(roots, aligned):
                arm.matrix_basis = rest @ Matrix.Rotation(arm["solarTurn"], 4, "X")
        if pose.get("aimLaser"):
            heads = [ob for ob in scene.objects if "tiltAngle" in ob or "scanAngle" in ob]
            stowed = [head.matrix_basis.copy() for head in heads]
            for head, rest in zip(heads, stowed):
                axis, angle = ("Y", -head["tiltAngle"]) if "tiltAngle" in head else ("Z", head["scanAngle"])
                head.matrix_basis = rest @ Matrix.Rotation(angle, 4, axis)
        if pose.get("shadedFold"):
            shades = [scene.objects[label + "-shade"] for label in ("notched", "extended")]
            vertical_blades = [shade.matrix_basis.copy() for shade in shades]
            for shade, rest in zip(shades, vertical_blades):
                shade.matrix_basis = rest @ Matrix.Rotation(math.pi / 2, 4, "X")
        if pose.get("whiteControl"):
            coatings = [ob for ob in scene.objects if ob.get("darkTrial")]
            for ob in coatings:
                ob.hide_render = True
        if pose.get("flatWing"):
            bearing = scene.objects["array-bearing"]
            vertical = bearing.matrix_basis.copy()
            bearing.matrix_basis = vertical @ Matrix.Rotation(-math.pi / 2, 4, "X")
        if pose.get("fold"):
            leaves = [(ob, ob.matrix_basis.copy()) for ob in scene.objects if "halfRoll" in ob]
            for ob, original in leaves:
                ob.location.y = ob["halfY"]
                ob.location.z = ob["halfZ"]
                ob.rotation_mode = "XYZ"
                ob.rotation_euler = (ob["halfRoll"], 0, 0)
        if pose.get("extend"):
            folded = [(ob, ob.matrix_basis.copy()) for ob in scene.objects if "extendedY" in ob]
            for ob, original in folded:
                ob.location.y = ob["extendedY"]
                ob.rotation_mode = "XYZ"
                ob.rotation_euler = (ob.get("extendedRoll", 0), 0, 0)
        if pose.get("wings"):
            panels = [scene.objects["solar-pivot-" + side] for side in ("port", "starboard")]
            flat = [part.matrix_basis.copy() for part in panels]
            for part, rest in zip(panels, flat):
                part.matrix_basis = rest @ Matrix.Rotation(math.radians(-pose["wings"]), 4, "X")
        if pose.get("eva"):
            pose["nose"] = 118
            leaf = scene.objects["eva-hatch-pivot"]
            latched = leaf.matrix_basis.copy()
            leaf.matrix_basis = latched @ Matrix.Rotation(math.radians(-107), 4, "Y")
        if pose.get("hatch"):
            lift, door = scene.objects["show-lift"], scene.objects["show-hatch"]
            arms, skin = lift.matrix_basis.copy(), door.matrix_basis.copy()
            lift.matrix_basis = arms @ Matrix.Rotation(math.radians(-125), 4, "X")
            door.matrix_basis = skin @ Matrix.Rotation(math.radians(125), 4, "X")
        if pose.get("pad"):
            capsule = scene.objects["test-capsule"]
            capsule.location.z += 6.35
        if pose.get("nose"):
            pivot = scene.objects["nose-pivot"]
            closed = pivot.matrix_basis.copy()
            pivot.matrix_basis = closed @ Matrix.Rotation(math.radians(-pose["nose"]), 4, "X")
        tones = []
        if pose.get("inspection"):
            for mat in bpy.data.materials:
                if "returnTone" in mat and mat.node_tree:
                    shader = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
                    socket = shader.inputs["Base Color"]
                    # glTF may multiply a texture by the material's base color.
                    # Tint only its factor so wear still follows the tile texture.
                    if socket.is_linked:
                        mix = socket.links[0].from_node
                        if mix.type not in {"MIX", "MIX_RGB"} or mix.blend_type != "MULTIPLY":
                            raise ValueError(f"Unexpected return tone shader in {mat.name}")
                        socket, = (v for v in mix.inputs if v.enabled and v.type == "RGBA" and not v.is_linked)
                    tones.append((socket, tuple(socket.default_value)))
                    socket.default_value = (*mat["returnTone"], 1)
        render(*shot[:8], distance=pose.get("distance"), orbit_light=pose.get("orbitLight"))
        for socket, color in tones:
            socket.default_value = color
        if pose.get("releasePlate"):
            gate.location, plate.location = door_start,cargo_start
        if pose.get("land2011") or pose.get("exclude") or pose.get("inspection") or pose.get("portOpen"):
            for obj, matrix, hidden in recovery:
                obj.matrix_basis = matrix
                obj.hide_render = hidden
        if pose.get("lidLift"):
            dome.location.z = base_z
        if pose.get("stowPanel"):
            antenna.location.y = extended_y
            for part in links:
                part.hide_render = False
        if pose.get("turnRF"):
            for axis, rest in zip(axes, normal):
                axis.matrix_basis = rest
        if pose.get("spread"):
            for ob, basis in hinged:
                ob.matrix_basis = basis
        if pose.get("liftPanel"):
            panel.location = installed
        if pose.get("turnSolar"):
            for arm, rest in zip(roots, aligned):
                arm.matrix_basis = rest
        if pose.get("aimLaser"):
            for head, rest in zip(heads, stowed):
                head.matrix_basis = rest
        if pose.get("shadedFold"):
            for shade, rest in zip(shades, vertical_blades):
                shade.matrix_basis = rest
        if pose.get("whiteControl"):
            for ob in coatings:
                ob.hide_render = False
        if pose.get("flatWing"):
            bearing.matrix_basis = vertical
        if pose.get("fold"):
            for ob, original in leaves:
                ob.matrix_basis = original
        if pose.get("extend"):
            for ob, original in folded:
                ob.matrix_basis = original
        if pose.get("wings"):
            for part, rest in zip(panels, flat):
                part.matrix_basis = rest
        if pose.get("eva"):
            leaf.matrix_basis = latched
        if pose.get("nose"):
            pivot.matrix_basis = closed
        if pose.get("pad"):
            capsule.location.z -= 6.35
        if pose.get("hatch"):
            lift.matrix_basis, door.matrix_basis = arms, skin
    elif len(shot) == 9 and shot[8] == "stowed":
        feet = scene.objects["landing-feet"]
        deployed = feet.matrix_basis.copy()
        feet.matrix_basis = deployed @ Matrix.Translation((0, 0, 0.344))
        render(*shot[:8])
        feet.matrix_basis = deployed
    elif len(shot) == 9:
        # Matched Dragon rendezvous crops use the same hinge as the viewer.
        pivot = scene.objects["nose-pivot"]
        closed = pivot.matrix_basis.copy()
        pivot.matrix_basis = closed @ Matrix.Rotation(math.radians(-shot[8]), 4, "X")
        render(*shot[:8])
        pivot.matrix_basis = closed
    else:
        render(*shot)
print(key, "delivered size", size, "views", len(shots))
