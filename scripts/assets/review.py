"""Inspect the exported mesh. Camera and target use the Blender metre frame."""
from pathlib import Path
import json
from math import atan, radians
import bpy
from mathutils import Vector
import numpy as np

def review(category, source, key, requests, render_dir=None):
    base=Path("output")/category/key
    spec=json.loads((Path("scripts")/category/(key+".json")).read_text())
    extra={}
    if (base/"views.json").exists():
        extra=json.loads((base/"views.json").read_text())["shots"]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(source))
    scene=bpy.context.scene
    scene.render.engine="CYCLES"
    scene.cycles.max_bounces=4
    scene.cycles.transparent_max_bounces=12
    scene.cycles.use_denoising=True
    scene.cycles.use_adaptive_sampling=True
    try:
        prefs=bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type="METAL"
        prefs.get_devices()
        for d in prefs.devices: d.use=d.type=="METAL"
        if any(d.use for d in prefs.devices): scene.cycles.device="GPU"
    except (TypeError,RuntimeError,KeyError):
        pass
    scene.view_settings.view_transform="AgX"
    scene.view_settings.look="AgX - Medium High Contrast"
    scene.view_settings.exposure=.1
    scene.render.resolution_percentage=100
    scene.render.film_transparent=True
    scene.render.image_settings.file_format="PNG"
    scene.render.image_settings.color_mode="RGBA"
    scene.render.use_persistent_data=True
    scene.world=bpy.data.worlds.new("Coastal light")
    scene.world.use_nodes=True
    nt=scene.world.node_tree
    # An original studio skyline for vertical reflections. No photographic textures.
    H,W=(512,1024) if spec.get('city') else (384,768)
    v,u=np.mgrid[-1:1:complex(H),0:np.pi*2:complex(W)]
    def colour(rgb):
        return np.array(rgb)[None,None,:]
    sky=np.clip(v*1.79,0,1)[:,:,None]
    env=colour((1.62,1.83,2.1))*(1-sky)+colour((.31,.54,1.03))*sky
    fog=np.clip(np.sin(21*u+v*41)*np.cos(v*48-u*9)+.18,0,1)*np.exp(-12*(v-.27)**2)
    env+=fog[:,:,None]*.27
    hill=.021*np.sin(21*u)+.038*np.cos(8*u)+.009*np.cos(103*u)
    env[v<hill]=(.105,.129,.111)
    env[v<-.08]=(.21,.21,.20)
    env[(v<-.03)&(v>-.042)]=(.49,.42,.32)
    if spec.get("city"):
        x=u*31/(2*np.pi)
        n=np.floor(x)
        f=x-n
        tower=(v>-.09)&(f<.88)&(v<.08+.32*np.sin(n*1.526+.17)**4)
        window=(np.cos(v*560)>-.32)&(np.sin(f*42)<.8)
        k=(.29+.17*np.cos(n*7.643))*np.where(f<.46,.64,1)*np.where(window,.52,1.26)
        env[tower]=colour((1,1.12,1.29))[0,0]*k[tower,None]
    rgba=np.concatenate((env,np.ones((H,W,1))),axis=-1)
    img=bpy.data.images.new("Procedural skyline",width=W,height=H,float_buffer=True)
    img.pixels.foreach_set(rgba.astype(np.float32).ravel())
    tex=nt.nodes.new("ShaderNodeTexEnvironment")
    tex.image=img
    bg=next(n for n in nt.nodes if n.type=="BACKGROUND")
    nt.links.new(tex.outputs[0],bg.inputs[0])
    bg.inputs["Strength"].default_value=.68
    sun=bpy.data.objects.new("Sun",bpy.data.lights.new("Sun","SUN"))
    scene.collection.objects.link(sun)
    sun.data.energy=spec.get("sunEnergy",5.8)
    sun.data.angle=radians(2)
    sun.data.color=(1,.879,.734)
    sun.rotation_euler=(-Vector(spec.get("sun",[-.73,-.61,.94]))).to_track_quat("-Z","Y").to_euler()
    # A dark, enclosed hall needs indirect light to judge carving depth. These
    # optional softboxes are review aids, never embedded in the exported GLB.
    for eye,at,radius,energy,rgb in spec.get("reviewLights",[]):
        fill=bpy.data.objects.new("Bounce",bpy.data.lights.new("Bounce","AREA"))
        scene.collection.objects.link(fill)
        fill.location=Vector(eye)
        fill.rotation_euler=(Vector(at)-fill.location).to_track_quat("-Z","Y").to_euler()
        fill.data.shape="DISK"
        fill.data.size=2*radius
        fill.data.energy=energy
        fill.data.color=rgb
    cam=bpy.data.objects.new("Review",bpy.data.cameras.new("Angle check"))
    scene.collection.objects.link(cam)
    cam.data.clip_start=.02
    cam.data.clip_end=30000
    cam.data.sensor_width=36
    cam.data.sensor_fit="HORIZONTAL"
    scene.camera=cam
    clay=bpy.data.materials.new("Porcelain")
    clay.diffuse_color=(.48,.49,.5,1)
    clay.roughness=.42
    # Match the viewer on nested layers. Mesh visibility must be restored for
    # the following view, even when two presets share the same linked meshes.
    layers={}
    for item in scene.objects:
        if item.type!="MESH":continue
        p=item
        tags=set()
        while p is not None:
            tag=p.get("display_layer")
            if tag:tags.add(tag)
            p=p.parent
        if tags:layers[item]=tags

    for token in requests or ["hero","hero-clay",*list(spec["shots"])[1:]]:
        name=token.removesuffix("-clay")
        view=spec["shots"][name] if name in spec["shots"] else extra[name]
        hidden=set(view.get("hide",[]))
        for item,tags in layers.items():
            item.hide_render=not tags.isdisjoint(hidden)
        scene.view_layers[0].material_override=clay if name!=token else None
        cam.location=Vector(view["eye"])
        axis=Vector(view["at"])-cam.location
        cam.rotation_euler=axis.to_track_quat("-Z","Y").to_euler()
        cam.rotation_euler.rotate_axis("Z",radians(view.get("roll",0)))
        cam.data.lens=view["lens"]
        w,h=view.get("frame",[1000,700])
        scene.render.resolution_x=w
        scene.render.resolution_y=h
        scene.cycles.samples=spec.get("heroSamples",18) if token=="hero" else 5 if name!=token else spec.get("samples",10)
        scene.render.filepath=str(((render_dir or base)/(token+".png")).resolve())
        bpy.ops.render.render(write_still=True)
        print("reviewed",token,w,h)
