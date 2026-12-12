"""NVIDIA system exteriors. Dimensions in mm, front faces -Y, Z up."""
import sys
from math import cos, sin, pi, sqrt, radians
from pathlib import Path
from random import Random

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from console_geometry import Part, circle, cut, finish, rounded

folder, model_id, *dims = sys.argv[sys.argv.index('--')+1:]
out = Path(folder).resolve()
W,H,D = map(float,dims)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = model_id
scene.unit_settings.system = 'METRIC'
scene.unit_settings.length_unit = 'MILLIMETERS'

gold = finish('Champagne anodized aluminium',(.666,.46,.238),.365,.76)
mirror = finish('Polished gold',(.84,.633,.36),.132,.95)
black = finish('Carbon polymer',(.012,.014,.017),.47,.13)
dark = finish('Recesses',(.002,.0023,.003),.78)
metal = finish('Brushed steel',(.405,.431,.455),.34,.83)
graphite = finish('Anodized graphite',(.054,.058,.065),.34,.77)
light = finish('Pearl',(.78,.79,.76),.34,.32)
green = finish('Status light',(.347,.79,.013),.38,glow=.72)
inserts,shields,pins,voids,lights = (Part() for _ in range(5))


def flat(part,x,y,z,path,span):
    return part.loft([[(x+a,y+b,t) for a,b in path] for t in (z,z+span)])


def bezel(part,x,z,sections):
    return part.loft([[(x+a,y,z+b) for a,b in rounded(w,h,r,10)]
                      for w,h,r,y in sections],loop=True)


def label(name,text,center,w,h,mat,orientation='front',bold=.025):
    # Bake editable text outlines into shallow relief to avoid decal aliasing.
    font = bpy.data.curves.new(name,'FONT')
    font.body = text
    font.align_x = font.align_y = 'CENTER'
    font.resolution_u = 6
    font.space_character = 1.07
    font.offset = bold
    font.extrude = .012
    obj = bpy.data.objects.new(name,font)
    scene.collection.objects.link(obj)
    bpy.context.view_layer.update()
    mesh = bpy.data.meshes.new_from_object(obj)
    bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.curves.remove(font)
    obj = bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(obj)
    mesh.materials.append(mat)
    for v in mesh.vertices:
        u,t,d = v.co
        v.co = {'front':(u,-d,t),'vertical':(-t,-d,u),'back':(-u,d,t),
                'top':(u,t,d),'reverse':(-u,-t,d),'bottom':(u,-t,-d)}[orientation]
    mesh.update()
    bpy.context.view_layer.update()
    obj.location = Vector(center)/1000
    obj.dimensions = Vector({'front':(w,.17,h),'vertical':(h,.17,w),'back':(w,.17,h),
                             'top':(w,h,.17),'reverse':(w,h,.17),'bottom':(w,h,.17)}[orientation])/1000
    return obj


def plate(x,y,z,w,reverse=True):
    mat = finish('ID print',(.13,.13,.13),.52)
    nodes = mat.node_tree.nodes
    tex = nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(str(out/f'{model_id}.png'))
    tex.image.pack()
    shader = next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
    mat.node_tree.links.new(tex.outputs['Color'],shader.inputs['Base Color'])
    h = w*112/768
    mesh = Part().box(x,y,z,w,.1,h).build('manufacturer-plate',mat).data
    uv = mesh.uv_layers.new()
    for loop in mesh.loops:
        v = mesh.vertices[loop.vertex_index].co*1000
        uv.data[loop.index].uv = (.5+(-1 if reverse else 1)*(v.x-x)/w,.5+(v.z-z)/h)


def port(holes,x,y,z,kind,sign=1):
    # Pierced sheet metal, return lip, insulated tongue and plated contacts.
    w,h,r = {'type-c':(3.24,8.65,1.53),'usb':(13.2,5.25,.52),
             'hdmi':(14.4,5.15,.51),'ethernet':(12.9,10.4,.55),
             'qsfp':(18.38,9.12,.62),'sfp':(14,8,.6)}[kind]
    path = rounded(w,h,r)
    if kind=='hdmi':
        path = [(-7.2,2.52),(7.2,2.52),(7.2,-.8),(5.54,-2.57),(-5.54,-2.57),(-7.2,-.8)]
    if kind=='ethernet':
        path = [(-6.42,-5.2),(6.42,-5.2),(6.42,2.24),(3,2.24),(3,5.2),(-3,5.2),(-3,2.24),(-6.42,2.24)]
    def offset(amount):
        return [(a*(1+amount/w),b*(1+amount/h)) for a,b in path]
    if holes is not None:
        holes.face(x,y-6*sign,z,offset(.88),9*sign)
    shields.loft([[(x+a,y-sign*d,z+b) for a,b in offset(e)] for e,d in
                  [(.76,5.86),(.76,.09),(.54,-.04),(0,.17),(0,5.86)]],loop=True)
    voids.face(x,y-5.94*sign,z,offset(.85),sign*.23)
    vertical = kind=='type-c'
    n = 10 if vertical else 8 if kind=='ethernet' else 16
    dz = -4.48 if kind=='ethernet' else 0
    inserts.box(x,y-3.77*sign,z+dz,.75 if vertical else w*.8,4.12,h*.74 if vertical else .79)
    for i in range(n):
        u = (i-(n-1)*.5)/n
        pins.box(x+(.39 if vertical else u*w*.77),y-3.69*sign,z+dz+(u*h*.71 if vertical else .4),
                 .085 if vertical else .24,3.77,.22 if vertical else .085)


def foam(sign,windows):
    # Adjacent cells share perturbed edge positions. Each aperture has its own
    # throat width, lip height and taper into the dark backing.
    rng = Random(7281+sign)
    cells,vertices = Part(),{}
    def vertex(x,z):
        key = round(x,3),round(z,3)
        if key not in vertices:
            vertices[key] = x+rng.uniform(-.37,.37),z+rng.uniform(-.36,.36),rng.uniform(.18,.53)
        return vertices[key]
    def inside(x,z,window):
        cx,cz,w,h,r = window
        a,b = max(0,abs(x-cx)-w/2+r),max(0,abs(z-cz)-h/2+r)
        return a*a+b*b < (r+.37)**2
    pitch = 1.895
    rad = pitch/sqrt(3)
    for j in range(-13,14):
        for i in range(-39,40):
            x,z = pitch*(i+.5*(j%2)),27.20+j*1.5*rad
            if abs(x)>71.95 or any(inside(x,z,w) for w in windows):
                continue
            corners = [vertex(x+rad*cos(pi/6+k*pi/3),z+rad*sin(pi/6+k*pi/3)) for k in range(6)]
            t = rng.uniform(.45,.82)
            cells.loft([[(x+(a-x)*s,sign*(74.97-d-off),z+(b-z)*s) for a,b,d in corners]
                        for s,off in [(1,0),(t,-.148),(t*.78,1.08),(1,1.28)]],loop=True)
    cells.build('foam-'+('rear' if sign>0 else 'front'),gold)


def spark():
    # A continuous metal sleeve with two open ends and a low, inset pedestal.
    bezel(Part(),0,27.2,[(150,46.6,.84,-75),(150,46.6,.84,75),
                         (144.72,45.28,.46,75),(144.72,45.28,.46,-75)]).build('spark-sleeve',gold,.18)
    flat(Part(),0,0,0,rounded(107,112,12),4.04).build('inset-pedestal',gold,1.58,5)
    flat(Part(),0,0,3.72,rounded(142,134,3),.24).build('service-panel',gold,.09)
    flat(voids,0,-61,3.59,rounded(133,3.87,1.9),.15)
    voids.box(0,-3.5,27.2,145,138.8,45.6)
    foam(-1,[(s*55.55,27.2,24.96,36.7,5.2) for s in (-1,1)])
    foam(1,[(0,16.64,130.38,15.32,3.68)])
    recess,trim = Part(),Part()
    for s in (-1,1):
        x = s*55.55
        trim.face(x,-74.95,27.2,rounded(25.55,37.4,5.36,12),2.56)
        a = s*62.1
        recess.face(a,-74.13,27.2,rounded(9.84,34.62,4.83,14),6.1)
        bezel(Part(),a,27.2,[(10.59,35.34,5.13,-74.97),(9.96,34.7,4.82,-74.95),
                              (8.78,33.8,4.34,-72.1),(10.59,35.34,5.13,-72.1)]).build(
                                  'grip-lip-'+str(s),gold)
    polished = trim.build('polished-insets',mirror,.153)
    openings = Part()
    for s in (-1,1):
        openings.face(s*62.1,-77,27.2,rounded(9.85,34.61,4.81,14),11)
    cut(polished,openings)
    recess.build('satin-grips',gold,.78,5)
    logo = label('spark-wordmark','NVIDIA',(-50.15,-74.969,24.71),17,3.88,light,'vertical',.033)
    logo.rotation_euler[1] = pi
    # Green eye in relief above the vertical lettering.
    eye = Part()
    # Split positive and negative halves of the eye across the rectangular field.
    def emblem(path):
        return [(v,-u) for u,v in path]
    outer = [(-3.91,.16),(-3.34,.85),(-2.52,1.48),(-1.31,2.03),(-.38,2.19),
             (.55,2.13),(1.85,1.76),(3.26,.89),(3.56,.58),(1.91,-.84),(1.1,-.31),
             (2.18,.58),(1.43,1.04),(.27,1.36),(-.58,1.42),(-1.34,1.24),(-2.27,.84),
             (-2.98,.17),(-2.27,-.59),(-1.43,-1.06),(-.36,-1.32),(.68,-1.27),
             (1.83,-.96),(2.82,-.33),(3.62,-.72),(2.35,-1.61),(1.14,-2.02),
             (-.33,-2.16),(-1.46,-1.9),(-2.51,-1.38),(-3.27,-.64)]
    inner = [(-2.17,.12),(-1.55,.64),(-.52,1.01),(.41,.82),(1.1,.36),(.45,-.19),
             (-.19,.32),(-.85,.35),(-1.29,.09),(-.71,-.32),(-.02,-.58),(-.28,-.96),(-1.38,-.62)]
    for path in [outer,inner]:
        eye.face(-50.15,-75.065,37.35,emblem(path),.126)
    eye.build('green-emblem',green)
    panel = Part().face(0,74.78,16.64,rounded(131.27,16.14,4.11,12),-2.21).build('spark-io',gold,.145)
    holes = Part()
    for i in range(4):
        port(holes,51.1-i*7.56,74.78,16.6,'type-c')
    port(holes,12.18,74.78,15.17,'hdmi')
    port(holes,-8.76,74.78,16.47,'ethernet')
    for x in (-32.18,-51.86):
        port(holes,x,74.78,16.84,'qsfp')
    cut(panel,holes)
    Part().face(58,74.82,16.61,rounded(3.5,8.7,1.73),-.41).build('power-switch',mirror,.14)
    plate(0,0,0,32)
    tag = bpy.data.objects['manufacturer-plate']
    tag.rotation_euler = (-pi/2,0,0)
    tag.location = Vector((0,.061,.00361))


def deliver():
    for part,name,mat in [(inserts,'insulators',black),(shields,'socket-shields',metal),
                          (pins,'contact-fingers',mirror),(voids,'interior',dark),(lights,'activity',green)]:
        if part.faces:
            part.build(name,mat)
    bpy.context.view_layer.update()
    points = [o.matrix_world @ Vector(v) for o in scene.objects if not o.hide_render for v in o.bound_box]
    delta = Vector(((min(v.x for v in points)+max(v.x for v in points))/2,
                    (min(v.y for v in points)+max(v.y for v in points))/2,min(v.z for v in points)))
    for obj in scene.objects:
        if obj.parent is None:
            obj.location -= delta
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            space = area.spaces.active
            space.region_3d.view_distance = max(W,D,H)*.00183
            space.region_3d.view_location = (0,0,H/2000)
            space.region_3d.view_rotation = Vector((.41,1,-.29)).to_track_quat('-Z','Y')
            space.shading.color_type = 'MATERIAL'
            space.overlay.show_overlays = False
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/f'{model_id}.blend'))
    bpy.ops.export_scene.gltf(filepath=str(out/f'{model_id}.glb'),export_format='GLB',
                              use_renderable=True,export_apply=True,export_yup=True,export_extras=True)


if model_id == 'nvidia-dgx-spark':
    spark()
else:
    raise ValueError(model_id)
deliver()
