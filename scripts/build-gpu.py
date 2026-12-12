"""Build one editable GPU from the catalogue. X along the board, -Y toward the fans, Z up."""
import sys
from pathlib import Path
from math import cos, sin, pi, radians, sqrt

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from console_geometry import Part, circle, cut, finish, rounded

folder, model_id, *dims = sys.argv[sys.argv.index('--')+1:]
out = Path(folder).resolve()
length, width, depth = map(float, dims)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = model_id
scene.unit_settings.system = 'METRIC'
scene.unit_settings.length_unit = 'MILLIMETERS'
half = depth/2
pascal = model_id == 'nvidia-gtx-1080-ti'
height = width-14.2
mid = height/2

al = finish('Satin aluminium', (.59,.62,.65), .315, .79)
edge = finish('Diamond cut edges', (.82,.84,.86), .2, .9)
nickel = finish('Nickel plate', (.36,.38,.41), .33, .83)
graphite = finish('Graphite anodizing', (.046,.049,.055), .375, .72)
black = finish('Moulded polymer', (.012,.013,.016), .45)
rubber = finish('Dark recess', (.0016,.0017,.002), .82)
board = finish('Solder mask', (.014,.017,.016), .42, .18)
gold = finish('Hard gold', (.91,.55,.144), .255, .82)
fin = finish('Blackened fins', (.084,.091,.097), .335, .8)
rotor = finish('Fan composite', (.023,.024,.027), .33, .17)
green = finish('GeForce green', (.32,.88,.025), .34, glow=.65)

# Keep thin repeated details batched, with separate parts for signature shapes.
hardware, sockets, brass, shadows, fasteners, heads = (Part() for _ in range(6))


def ring(part,x,y,z,profile,steps=96):
    return part.loft([[(x+a,d,z+b) for a,b in circle(r,steps)] for r,d in profile],loop=True)


def fastener(x,y,z,r=1.83,sign=-1):
    ring(fasteners,x,y,z,[(r*1.23,y),(r*1.23,y-sign*.72),(r*.5,y-sign*.72),
                          (r*.5,y+sign*.33),(r*.82,y+sign*.5),(r,y+sign*.29),(r,y)],24)
    heads.face(x,y+sign*.35,z,circle(r*.54,6),-sign*1.12)


def side(part,x,y,z,path,span):
    return part.loft([[(u,y+a,z+b) for a,b in path] for u in (x,x+span)])


def flat(part,x,y,z,path,span):
    return part.loft([[(x+a,y+b,w) for a,b in path] for w in (z,z+span)])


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


def badge(x,y,z,w=36):
    mat = finish('Board identification',(.09,.09,.09),.48)
    tree = mat.node_tree
    tex = tree.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(str(out/f'{model_id}.png'))
    tex.image.pack()
    shader = next(n for n in tree.nodes if n.type == 'BSDF_PRINCIPLED')
    tree.links.new(tex.outputs['Color'],shader.inputs['Base Color'])
    h = w*112/768
    obj = Part().box(x,y,z,w,.08,h).build('product-identification',mat)
    uv = obj.data.uv_layers.new()
    for loop in obj.data.loops:
        v = obj.data.vertices[loop.vertex_index].co
        uv.data[loop.index].uv = (.5-(v.x*1000-x)/w,.5+(v.z*1000-z)/h)


def pcb(end,level,bridge=True):
    blade = Part().box(end/2,level,mid,end,1.6,height-2)
    for start,count in [(35,11),(47.7,71)]:
        blade.box(start+count/2,level,-4,count+.65,1.6,11)
        for j in range(count):
            for face in (-1,1):
                brass.box(start+j+.5,level+face*.816,-5.4,.71,.05,6.85 if j!=count-2 else 5.6)
    blade.face(119,level-.8,0,[(0,1),(0,-6),(8,-6),(11,-3),(11,1)],1.6)
    if bridge:
        for x in (27,42):
            blade.box(x,level,height,12,1.6,5)
            for i in range(11):
                brass.box(x-5+i,level-.82,height+.64,.72,.08,3.4)
    blade.build('pcb-and-pcie-contacts',board,.125,2)
    # Ceramic bypass parts along the exposed board lip.
    for i in range(34):
        x = 23+i*3.36
        sockets.box(x,level-1.27,1.6,1.97,.91,1.04)
        for dx in (-.88,.88):
            hardware.box(x+dx,level-1.28,1.6,.37,.98,1.07)


def bracket(slot_count,usb=False):
    # Sketch of the stamped metal flange in the YZ plane, including locating toes.
    w = 20*slot_count-1.6
    h = 107
    z0 = height-h-1
    flange = Part().box(-1,0,z0+h/2,1.3,w,h)
    tabs = Part()
    for j in range(slot_count):
        y = w/2-9.6-20*j
        side(tabs,-1.65,y,z0,[(-5,1),(-5,-6),(-3,-9),(4,-9),(5,-7),(5,1)],1.3)
    tabs.box(-5.4,0,height-1.65,9,w,1.3)
    flange_tabs = tabs.build('retention-tabs',nickel,.13)
    obj = flange.build('io-bracket-and-display-ports',nickel,.115,2)
    holes = Part()
    port_y = w/2-6.2
    types = ['dp','hdmi','dp','dp'] + (['usb'] if usb else [])
    for i,kind in enumerate(types):
        z = z0+15.5+i*20
        path = {'dp':[(-2.65,-7.8),(2.65,-7.8),(2.65,7.8),(-1,7.8),(-2.65,6.1)],
                'hdmi':[(-2.75,-5),(-1,-7),(2.75,-7),(2.75,7),(-1,7),(-2.75,5)],
                'usb':rounded(3.26,8.68,1.59)}[kind]
        side(holes,-3,port_y,z,[(u*1.26,v*1.12) for u,v in path],5)
        hardware.loft([[(x,port_y+a*k,z+b*t) for a,b in path]
                       for x,k,t in [(-1.71,1.18,1.06),(-1.71,1,1),(7,1,1),(7,1.18,1.06)]],loop=True)
        sockets.box(4,port_y,z,8,.94,6.4 if kind=='usb' else 11.4)
        shadows.box(7,port_y,z,1,7.5,18)
        for j in range(10):
            brass.box(2.8,port_y+.49,z+(j-4.5)*(.55 if kind=='usb' else 1.1),4,.09,.32)
    for i in range(4 if slot_count==2 else 7):
        for j in range(25):
            y = -w/2+4+i*6.15
            z = z0+4+3.93*j
            flip = 1 if (i+j)%2 else -1
            side(holes,-3,y,z,[(flip*u,v) for u,v in [(-2.58,-3.01),(-2.58,3.01),(2.58,0)]],5)
    cut(obj,holes)
    holes = Part()
    for j in range(slot_count):
        flat(holes,-8.6,w/2-9.6-20*j,height-4,circle(2.2,20),6)
    cut(flange_tabs,holes)
    shadows.box(4,-6,z0+h*.5,1,w-13,h-2)


def power(start,level,groups,modern=False,sense=False):
    housings = Part()
    pitch = 3 if modern else 4.2
    for cols in groups:
        span = cols*pitch+1.8
        center = start+span/2
        housings.box(center,level,height-6,span,2*pitch+1.7,5.5)
        for i in range(cols+1):
            housings.box(start+.9+i*pitch,level,height-1.44,.69,2*pitch+.8,5.1)
        for j in (-1,0,1):
            housings.box(center,level+j*pitch,height-1.44,span,.69,5.1)
        for i in range(cols):
            for j in (-.5,.5):
                x,y = start+.9+(i+.5)*pitch,level+j*pitch
                brass.box(x,y,height-1.9,.82,.82,2.95)
        if sense:
            housings.box(center,level-4.7,height-2,10,2.2,5.7)
            for i in range(4):
                brass.box(center+1.9*(i-1.5),level-4.7,height+.98,.62,.62,.5)
        start += span+1.4
    housings.build('power-connectors',black,.095,2)


def deliver():
    for p,name,mat,r in [(hardware,'shielded-connectors',edge,.05),(sockets,'socket-inserts',black,.06),
                         (brass,'plated-contacts',gold,0),(shadows,'baffles',rubber,0),
                         (fasteners,'turned-captive-screws',nickel,0),(heads,'hexagonal-recesses',rubber,0)]:
        if p.faces:
            p.build(name,mat,r,2)
    bpy.context.view_layer.update()
    points = [o.matrix_world @ Vector(v) for o in scene.objects if not o.hide_render for v in o.bound_box]
    offsets = [(min(v[i] for v in points)+max(v[i] for v in points))/2 for i in (0,1)]
    delta = Vector((*offsets,min(v.z for v in points)))
    for obj in scene.objects:
        if obj.parent is None:
            obj.location -= delta
    for area in bpy.context.screen.areas:
        if area.type == 'VIEW_3D':
            view = area.spaces.active
            view.region_3d.view_distance = length*.00175
            view.region_3d.view_location = (0,0,height/2000)
            view.region_3d.view_rotation = Vector((.46,1,-.32)).to_track_quat('-Z','Y')
            view.shading.color_type = 'MATERIAL'
            view.overlay.show_overlays = False
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/f'{model_id}.blend'))
    bpy.ops.export_scene.gltf(filepath=str(out/f'{model_id}.glb'),export_format='GLB',
                              use_renderable=True,export_apply=True,export_yup=True,export_extras=True)


def pascal_cooler():
    pcb(length-2,15)
    bracket(2)
    power(length-37,9,[3,4])
    x = 193.5
    # The blower wheel is offset to the right, behind a bright stepped inlet lip.
    blades = Part()
    for i in range(65):
        angle = i*2*pi/65
        blades.loft([[(r*cos(a+angle),d,r*sin(a+angle)) for a,d in
                      [(s,-.4),(s+.012,-.4),(s+.012,16),(s,16)]]
                     for r,s in [(19,0),(23,.026),(28,.075),(32,.15)]])
    wheel = blades.build('centrifugal-impeller',rotor,.085,2)
    wheel.location = Vector((x,-15,mid))/1000
    wheel['kind'],wheel['face'],wheel['blades'] = 'radial-blower','front',65
    ring(Part(),x,0,mid,[(35.8,-15.7),(35,-17.22),(33.7,-17.28),
                        (32.3,-16.6),(32.1,-15),(32.1,-11),(35.8,-11)],144).build('bright-inlet',edge)
    ring(Part(),x,0,mid,[(33,-14),(31.8,-14),(31.8,2),(17,2),(17,5),(33,5)],128).build('impeller-drum',black)
    cap = Part()
    cap.loft([[(x+a,d,mid+b) for a,b in circle(r,120)]
              for r,d in [(18.7,3),(18.7,-13),(17.6,-16.2),(16,-16.9),(13,-17.3),(2,-17.67)]])
    for r in (11,13.35,15.9):
        ring(cap,x,0,mid,[(r,-17.5),(r+.27,-17.5),(r+.27,-16.9),(r,-16.9)])
    cap.build('spun-aluminium-hub',al)
    for i in range(4):
        a = (i+.5)*pi/2
        shadows.loft([[(x+r*cos(t),d,mid+r*sin(t)) for r,d in
                       [(13.6,-17.57),(15.1,-17.57),(15.1,-16),(13.6,-16)]]
                      for t in [a+j*.069 for j in range(-7,8)]])

    # An unbroken duct behind the faceted shroud. The window looks into horizontal fins.
    core = Part().box(134,9,mid,263,8,height-4).box(16,-3,mid,28,25,height-14)
    core.build('pascal-air-duct',black,.48)
    # The front plate rises into a thinner lip at each end of the name strip.
    nameplate = [(0,41),(26,30),(22,0),(26,-30),(0,-41)]
    Part().face(0,-19.56,mid,nameplate,7).build('inset-model-plate',al,.38)
    for k in (1,-1):
        shadows.face(0,-19.71,mid,[(22,0),(26,k*30),(27,k*30),(23,0)],.48)
    fins = Part()
    for j in range(48):
        z = 4+1.89*j
        fins.box(82,-.5,z,111,25,.37)
        fins.box(253,-2,z,25,24,.43)
    fins.build('vapour-chamber-fin-stack',fin,.088,2)
    shadows.box(79,12,mid,105,1,86)
    for z in (2, height-2):
        shadows.box(82,0,z,113,28,3)
    # Each band is an independent solid. Alternating ridge heights catch the softbox.
    def facets(part,points,faces):
        for ids in faces:
            tri = [points[i] for i in ids]
            part.loft([[(a,-b,c) for a,b,c in tri],[(a,1,c) for a,b,c in tri]])

    frame, surround = Part(),Part()
    for s in (1,-1):
        def mirror(points):
            return [(a,b,mid+s*c) for a,b,c in points]
        facets(frame,mirror([(0,16,0),(0,16,41),(27,19,30),(24,19,0),
                             (0,11,48),(52,15,42),(44,17,31),(28,18,29),(66,8,48)]),
               [(0,1,2),(0,2,3),(1,4,5),(1,5,6),(1,6,7),(4,5,8)])
        facets(frame,mirror([(45,18,29),(52,16,42),(70,8,48),(94,20,26),
                             (142,18,24),(159,17,43),(145,9,48),(122,20,36)]),
               [(0,1,3),(1,2,7),(2,6,7),(1,7,3),(3,7,4),(4,7,5),(5,6,7)])
        facets(frame,mirror([(230,17,43),(245,17,25),(266,14,21),(266,14,45),
                             (247,20,0),(266,19,0),(236,9,48),(264,7,48)]),
               [(0,1,3),(1,2,3),(1,2,4),(4,2,5),(0,3,6),(3,6,7)])
        # The graphite surround transitions from the angular window to a round bore.
        pts = mirror([(135,18,0),(141,18,24),(159,17,43),(145,9,48),(230,17,43),
                      (236,9,48),(245,17,25),(250,17,0),(193.5,19,40)])
        surround.loft([[(a,-b,c) for a,b,c in pts[:8]],[(a,2,c) for a,b,c in pts[:8]]])
        for a,b,c in [(60,19.47,33),(126,20.25,31),(156,18.2,32),(232,17.7,32)]:
            fastener(a,-b,mid+s*c,1.95)
        for j in range(4):
            shadows.box(45+j*.8,-18.3,mid+s*(32+j*2.23),6.9,1,.9)
    frame.build('pascal-faceted-aluminium',al,.16,2)
    apron = surround.build('octagonal-blower-housing',graphite,.23,2)
    cut(apron,Part().face(x,-24,mid,circle(35.55,144),32))
    rim = [(26,0),(30,30),(143,24),(138,0),(143,-24),(30,-30)]
    trim = Part()
    for k in (1,.96):
        trim.loft([[(83+(a-83)*scale,d,mid+c*scale) for a,c in rim]
                   for scale,d in [(k,-18.7),(k-.016,-18.7),(k-.016,-14),(k,-14)]],loop=True)
    trim.build('window-frame',nickel,.06,2)
    glass = finish('Smoked inspection window',(.065,.081,.1),.155,.15)
    glass.surface_render_method = 'BLENDED'
    shader = next(n for n in glass.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    shader.inputs['Alpha'].default_value = .21
    Part().face(0,-17.4,mid,rim,1).build('inspection-window',glass)
    # Split backplate, relieved stripes and a separate socket access area.
    plates, grooves = Part(), Part()
    for left,right in [(2,155),(155.65,266)]:
        plates.face((left+right)/2,17,mid,rounded(right-left,height-1,3.6),2.85)
        for i in range(34):
            z = i*2.65+4.5
            grooves.box((left+right)/2,19.87,z,right-left-7,.12,.49)
    plates.build('split-backplate',graphite,.48)
    grooves.build('milled-backplate-lines',black)
    for a,z in [(9,7),(9,90),(51,22),(51,74),(118,22),(118,74),(150,5),(150,90),(260,7),(260,89)]:
        fastener(a,20,z,1.89,1)
    badge(210,20.03,mid)
    label('pascal-model','GTX 1080 Ti',(10.5,-19.62,mid),62,8.4,black,'vertical',.014)
    Part().box(127,.45,height-2.7,119,17,4.5).build('illuminated-spine',black,.88)
    label('green-side-legend','GEFORCE GTX',(127,.2,height-.38),93,9.3,green,'top')


if pascal:
    pascal_cooler()
else:
    raise ValueError(model_id)
deliver()
