"""Apply shipped surfaces to a copy of an editable Blender MCP master.

Run in an isolated Blender background process only. Arguments after -- are one
or more groups of master.blend, unpacked.glb, recipe.json and destination.blend.
"""
from pathlib import Path
import json
import re
import sys

import bpy
import numpy as np

if not bpy.app.background:
    raise RuntimeError("Use Blender in background mode")

UV = "Surface metres"


def key(name):
    return re.sub(r"\.\d+$", "", re.sub(r"^(Arc|Space)\.", "", name))


def chart(mesh, obj, repeats):
    """Keep the original quads, sharp edges, UV layers and modifiers editable."""
    if not any(mat in repeats for mat in mesh.materials):
        return
    layer = mesh.uv_layers.new(name=UV, do_init=False)
    if layer.name != UV:
        raise ValueError("Surface layer already present")
    points = np.empty(len(mesh.vertices)*3, np.float32)
    mesh.vertices.foreach_get("co", points)
    xyz = points.reshape((-1, 3)) * np.abs(np.array(obj.matrix_world.to_scale()))
    corners = np.empty(len(mesh.loops), np.int32)
    mesh.loops.foreach_get("vertex_index", corners)
    n = len(mesh.polygons)
    normal = np.empty(n*3, np.float32)
    slot = np.empty(n, np.int32)
    counts = np.empty(n, np.int32)
    mesh.polygons.foreach_get("normal", normal)
    mesh.polygons.foreach_get("material_index", slot)
    mesh.polygons.foreach_get("loop_total", counts)
    # Polygons on the master may become independent triangles at export.
    # Map each original polygon on its dominant plane, in Blender's Z-up frame.
    axis = np.repeat(np.abs(normal.reshape((-1,3))).argmax(axis=1), counts)
    pitch = np.repeat(np.array([repeats.get(m,1) for m in mesh.materials])[slot], counts)
    u = xyz[corners, np.where(axis == 0, 1, 0)]/pitch
    v = xyz[corners, np.where(axis == 2, 1, 2)]/pitch
    # The frozen barrel uses arc length. Mirror at the two meridians as in
    # the glTF chart and account for Blender's Z-up axes and lower V origin.
    radius = np.repeat(np.array([m.get("surfaceRadius",0) if m else 0 for m in mesh.materials])[slot], counts)
    if radius.any():
        x,y,z = xyz[corners].T
        band = (radius>0) & (np.abs(np.hypot(x,y)-radius) <= radius*.022)
        u[band] = (radius*np.arctan2(np.abs(y),x)/pitch)[band]
        v[band] = ((z+.13*y)/pitch)[band]
    layer.data.foreach_set("uv", np.stack([u,v],axis=1).astype(np.float32).ravel())
    mesh.update()


def shell_prints(meshes, cylinders, profiles):
    """Match the GLB barrel and shoulder normals in Blender's Z-up frame."""
    names = set(cylinders) | set(profiles)
    ink = None
    seen = set()
    for mesh in meshes:
        name = key(mesh.name)
        if name not in names:
            continue
        seen.add(name)
        for slot, mat in enumerate(mesh.materials):
            if key(mat.name) == "carbon":
                if ink is None:
                    ink = mat.copy()
                    ink.name = "Space.carbon-ink"
                mesh.materials[slot] = ink
        for face in mesh.polygons:
            face.use_smooth = True
        normals = [v.co.xy.normalized().to_3d() for v in mesh.vertices]
        if name in profiles:
            profile = profiles[name]
            for normal, vertex in zip(normals, mesh.vertices):
                for (r0, h0), (r1, h1) in zip(profile, profile[1:]):
                    if h0 <= vertex.co.z <= h1:
                        normal.z = (r0 - r1) / (h1 - h0)
                        normal.normalize()
                        break
                else:
                    raise ValueError("Print outside shell profile")
        mesh.normals_split_custom_set_from_vertices(normals)
        mesh.update()
    if seen != names or (cylinders and ink is None):
        raise ValueError("Incomplete shell print selection")


def radial_tint(meshes, mat, shader, stops):
    """Match the web lens profile on the Z-up master without changing its topology."""
    mesh, = [m for m in meshes if mat in list(m.materials)]
    points = np.array([v.co.xz[:] for v in mesh.vertices])
    lo, hi = points.min(axis=0), points.max(axis=0)
    r = np.linalg.norm(points-(hi+lo)/2, axis=1) / ((hi[0]-lo[0])/2)
    radii, *channels = np.array(stops).T
    rgb = [np.interp(r, radii, channel) for channel in channels]
    layer = mesh.color_attributes.new(name="Optical tint", type="FLOAT_COLOR", domain="POINT")
    layer.data.foreach_set("color", np.column_stack([*rgb, np.ones(len(r))]).astype(np.float32).ravel())
    nt = mat.node_tree
    attr = nt.nodes.new("ShaderNodeVertexColor")
    attr.layer_name = layer.name
    attr.location = (shader.location.x-572, shader.location.y)
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.location = (shader.location.x-298, shader.location.y)
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = 1
    mix.inputs[1].default_value = tuple(shader.inputs["Base Color"].default_value)
    nt.links.new(attr.outputs["Color"], mix.inputs[2])
    nt.links.new(mix.outputs[0], shader.inputs["Base Color"])


def arm_print(meshes, mat, frame):
    """Project the occluded letter strokes on the corresponding arm only."""
    frame = np.array(frame).reshape(4, 4).T
    found = 0
    for mesh, obj in meshes.items():
        if mat not in list(mesh.materials):
            continue
        # Map the Blender master to the pre-centring glTF coordinates in mm.
        points = np.array([(obj.matrix_world @ v.co)[:] for v in mesh.vertices])
        gltf = points[:, [0, 2, 1]] * [1000, 1000, -1000]
        x, y, z = (gltf @ frame[:3, :3].T + frame[:3, 3]).T
        if np.any((x >= -35) & (x <= 0) & (np.abs(y) < 4) & (np.abs(z) < 1.5)):
            found += 1
            u = np.where(np.abs(z)>4, .025, np.clip(.5+(x+20)/32, .02, .98))
            v = np.where(np.abs(z)>1.5, np.where(y<0, .975, .025), np.clip(.5-y/16, .02, .98))
        else:
            u = v = np.full(len(x), .025)
        layer = mesh.uv_layers.new(name="Arm print", do_init=False)
        corners = np.empty(len(mesh.loops), np.int32)
        mesh.loops.foreach_get("vertex_index", corners)
        layer.data.foreach_set("uv", np.column_stack((u, 1-v))[corners].astype(np.float32).ravel())
        mesh.update()
    if found != 1:
        raise ValueError(f"Expected one registered arm, found {found}")


def apply(master, glb, plan, output):
    if output.resolve() == master.resolve() or output.exists():
        raise ValueError("Use a new path for the surface edition")
    bpy.ops.wm.open_mainfile(filepath=str(master.resolve()), load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    data = glb.read_bytes()
    end = 20+int.from_bytes(data[12:16],"little")
    doc = json.loads(data[20:end])
    if len(doc["buffers"]) != 1:
        raise ValueError("Provide the restored intermediate")
    authored = {key(m["name"]):m for m in doc["materials"]}
    recipe = json.loads(plan.read_text())
    palette = json.loads((Path(__file__).parent/"finishes.json").read_text())
    repeats = {}
    found = set()
    images = {}
    meshes = {obj.data:obj for obj in scene.objects if obj.type=="MESH"}
    if recipe.get("cylindricalPrints") or recipe.get("printProfiles"):
        shell_prints(meshes, recipe.get("cylindricalPrints", []), recipe.get("printProfiles", {}))
    # Lettering often stays editable as text or curves until glTF export.
    for mat in {slot.material for obj in scene.objects for slot in obj.material_slots if slot.material}:
        name = key(mat.name)
        record = authored.get(name)
        if not record:
            continue
        found.add(name)
        finish = record["extras"]["studioFinish"]
        params = {**palette[finish],**recipe.get("tune",{}).get(name,{})}
        mat["studioFinish"] = finish
        if "radius" in params:
            mat["surfaceRadius"] = params["radius"]
        nt = mat.node_tree
        p = next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
        bs = p.inputs
        coat = record.get("extensions",{}).get("KHR_materials_clearcoat",{})
        props = record["pbrMetallicRoughness"]
        bs["Coat Weight"].default_value = coat.get("clearcoatFactor",0)
        bs["Coat Roughness"].default_value = coat.get("clearcoatRoughnessFactor",0)
        film = record.get("extensions",{}).get("KHR_materials_iridescence")
        if film:
            bs["Thin Film IOR"].default_value = film["iridescenceIor"]
            bs["Thin Film Thickness"].default_value = film["iridescenceThicknessMaximum"]
        bs["Metallic"].default_value = props.get("metallicFactor",1)
        bs["Roughness"].default_value = props.get("roughnessFactor",1)
        if "baseColorFactor" in props:
            bs["Base Color"].default_value = tuple(props["baseColorFactor"])
        if "radialTint" in params:
            radial_tint(meshes, mat, p, params["radialTint"])
        # GN/label geometry and all original image nodes remain in place.
        links = {"normal":record.get("normalTexture"), "mr":props.get("metallicRoughnessTexture"),
                 "tint":props.get("baseColorTexture")}
        details = {}
        for channel, ref in links.items():
            if not ref:
                continue
            tex = doc["textures"][ref["index"]]
            if "source" not in tex:
                continue
            im = doc["images"][tex["source"]]
            if not im.get("name","").startswith("finish-"):
                continue
            label = im["name"]
            if label not in images:
                view = doc["bufferViews"][im["bufferView"]]
                start = end+8+view.get("byteOffset",0)
                path = output.parent/"maps"/(label+".png")
                path.parent.mkdir(exist_ok=True,parents=True)
                png = data[start:start+view["byteLength"]]
                if path.exists() and path.read_bytes()!=png:
                    raise ValueError("Conflicting texture: "+label)
                if not path.exists():
                    path.write_bytes(png)
                img = bpy.data.images.load(str(path.resolve()),check_existing=False)
                if channel != "tint":
                    img.colorspace_settings.name = "Non-Color"
                img.pack()
                images[label] = img
            details[channel] = images[label]
        uv = None
        if "normal" in details or record["extras"].get("studioProjected"):
            repeats[mat] = params["pitch"]*recipe.get("scale",1)
            uv = nt.nodes.new("ShaderNodeUVMap")
            uv.uv_map = UV
            uv.location = (p.location.x-1040,p.location.y-750)
        elif links["normal"]:
            for node in nt.nodes:
                if node.type=="NORMAL_MAP":
                    node.inputs["Strength"].default_value = links["normal"].get("scale",1)
        for channel, image in details.items():
            y = p.location.y-{"tint":620,"mr":970,"normal":1320}[channel]
            tex = nt.nodes.new("ShaderNodeTexImage")
            tex.image = image
            tex.location = (p.location.x-836,y)
            if channel == "tint" and links[channel].get("texCoord") == 1:
                source = doc["textures"][links[channel]["index"]]["source"]
                arm_print(meshes, mat, doc["images"][source]["extras"]["armPrint"])
                print_uv = nt.nodes.new("ShaderNodeUVMap")
                print_uv.uv_map = "Arm print"
                print_uv.location = (p.location.x-1040, y+160)
                nt.links.new(print_uv.outputs[0], tex.inputs["Vector"])
            elif uv:
                nt.links.new(uv.outputs[0],tex.inputs["Vector"])
            color = tex.outputs["Color"]
            if channel=="normal":
                n = nt.nodes.new("ShaderNodeNormalMap")
                n.uv_map = UV
                n.location = (p.location.x-320,y)
                n.inputs["Strength"].default_value = links[channel]["scale"]
                nt.links.new(color,n.inputs["Color"])
                nt.links.new(n.outputs[0],bs["Normal"])
            elif channel=="mr":
                split = nt.nodes.new("ShaderNodeSeparateColor")
                split.location = (p.location.x-522,y)
                nt.links.new(color,split.inputs[0])
                mul = nt.nodes.new("ShaderNodeMath")
                mul.operation = "MULTIPLY"
                mul.location = (p.location.x-313,y)
                mul.inputs[1].default_value = props["roughnessFactor"]
                nt.links.new(split.outputs[1],mul.inputs[0])
                nt.links.new(mul.outputs[0],bs["Roughness"])
            else:
                mul = nt.nodes.new("ShaderNodeMixRGB")
                mul.blend_type = "MULTIPLY"
                mul.location = (p.location.x-313,y)
                mul.inputs[0].default_value = 1
                mul.inputs[1].default_value = tuple(bs["Base Color"].default_value)
                nt.links.new(color,mul.inputs[2])
                nt.links.new(mul.outputs[0],bs["Base Color"])
    if set(authored)-found:
        raise ValueError("Missing master materials: "+str(set(authored)-found))
    for mesh,obj in meshes.items():
        chart(mesh,obj,repeats)
    scene["surfaceStudy"] = recipe["study"]
    output.parent.mkdir(exist_ok=True,parents=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output.resolve()),compress=True,copy=True)
    print("Finished",glb.stem,len(found),len(images),len(meshes),flush=True)


args = sys.argv[sys.argv.index("--")+1:]
if not args or len(args)%4:
    raise ValueError("Expected master.blend, unpacked.glb, recipe.json, copy.blend")
for i in range(0,len(args),4):
    apply(*(Path(s) for s in args[i:i+4]))
