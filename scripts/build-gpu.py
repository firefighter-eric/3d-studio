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
dual_flow = model_id == 'nvidia-rtx-5090'
height = width if model_id == 'nvidia-b300-sxm' else width-14.2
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
    return obj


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
    blade = (Part().box(end/2,level,2.5,end,1.6,5) if dual_flow else
             Part().box(end/2,level,mid,end,1.6,height-2))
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
    ada_card = model_id == 'nvidia-rtx-4090'
    h = (height-12 if ada_card else height+8) if slot_count==3 else 107
    z0 = -9 if ada_card or dual_flow else height-h-1
    flange = Part().box(-1,0,z0+h/2,1.3,w,h)
    tabs = Part()
    for j in range(slot_count):
        y = w/2-9.6-20*j
        side(tabs,-1.65,y,z0,[(-5,1),(-5,-6),(-3,-9),(4,-9),(5,-7),(5,1)],1.3)
    top = z0+h
    tabs.box(-5.4,0,top-.65,9,w,1.3)
    flange_tabs = tabs.build('retention-tabs',graphite if dual_flow else nickel,.13)
    obj = flange.build('io-bracket-and-display-ports',graphite if dual_flow else nickel,.115,2)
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
    if slot_count==3:
        if ada_card:
            for j in range(4):
                side(holes,-3,-5.4,z0+16+21*j,rounded(w-17,19.6,1.75),5)
        else:
            side(holes,-3,-5.4,z0+53,rounded(w-17,85,2.3),5)
        for y in (-21,10):
            for z in (z0+6,z0+100):
                side(hardware,-1.91,y,z,circle(2,24),1)
                side(heads,-1.97,y,z,circle(.93,6),.18)
    elif dual_flow:
        for y in (-13,12):
            for z in (z0+5,z0+101):
                side(hardware,-1.96,y,z,circle(2.15,24),1.3)
                side(heads,-2.02,y,z,circle(1.06,6),.19)
    else:
        for i in range(4):
            for j in range(25):
                y = -w/2+4+i*6.15
                z = z0+4+3.93*j
                flip = 1 if (i+j)%2 else -1
                side(holes,-3,y,z,[(flip*u,v) for u,v in [(-2.58,-3.01),(-2.58,3.01),(2.58,0)]],5)
    cut(obj,holes)
    holes = Part()
    for j in range(slot_count):
        flat(holes,-8.6,w/2-9.6-20*j,top-3,circle(2.2,20),6)
    cut(flange_tabs,holes)
    shadows.box(14 if slot_count==3 else 4,-6,z0+h*.5,1,w-13,h-2)


def power(start,level,groups,modern=False,sense=False):
    housings = Part()
    first_pin = len(brass.verts)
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
    if dual_flow:
        angle = radians(18)
        for part,first in [(housings,0),(brass,first_pin)]:
            for i in range(first,len(part.verts)):
                x,y,z = part.verts[i]
                a,b = x-center,z-height
                part.verts[i] = (center+a*cos(angle)+b*sin(angle),y,height-4-a*sin(angle)+b*cos(angle))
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


def axial(x,r,blades,side_name,reverse=False,band=False,turing=False):
    """Swept, pitched airfoils. Sections retain thickness at both edges."""
    sign = 1 if reverse else -1
    hub = r*(.355 if turing else .268 if dual_flow else .29)
    blade = Part()
    pitch = 2*pi/blades
    for i in range(blades):
        rows = []
        for j in range(17):
            t = j/16
            row = []
            for layer in (1,-1):
                for k in (range(10) if layer==1 else reversed(range(10))):
                    u = k/9
                    a = pitch*(i + (.19 if turing else .51 if dual_flow else .59)*t*t - .14*t +
                               (u-.5)*(1.12-.12*t-.055*t**8))
                    a *= -sign
                    rr = hub-.75+(r-hub+.75)*t-(1.6 if turing else 2.9)*t**10*(2*u-1)**4
                    chord = (7.4 if turing else 10.6)*(1-.24*t)
                    lift = -u*chord + 1.09*sin(pi*u) - 1.5*t*t + layer*(.24+.23*sin(pi*u))
                    row.append((rr*cos(a),sign*lift,rr*sin(a)))
            rows.append(row)
        blade.loft(rows)
    obj = blade.build('axial-'+side_name,rotor)
    obj.location = Vector((x,sign*(half-1.56),mid))/1000
    obj['kind'],obj['face'],obj['blades'] = 'axial-fan','rear' if reverse else 'front',blades
    def profile(part,data):
        ring(part,x,0,mid,[(a,sign*(half-b)) for a,b in data],144)
    wheel,trim = Part(),Part()
    profile(wheel,[(hub,2.6),(hub-.46,1.7),(hub-1,1.35),(hub-2,1.35),(hub-2,11),(hub,11)])
    if band:
        profile(wheel,[(r+.88,2),(r+.58,1.5),(r-.46,1.6),(r-.46,12.6),(r+.88,12.6)])
    wheel.build('rotor-rim-'+side_name,rotor)
    cap = Part()
    cap.loft([[(x+a,sign*(half-b),mid+c) for a,c in circle(rr,144)]
              for rr,b in [(hub-1.42,12.5),(hub-1.42,1.54),(hub-1.77,.86),
                           (hub-2.26,.71),(hub-2.82,1),(hub-3.6,.78),(1,.49)]])
    cap.build('motor-cap-'+side_name,al if turing else graphite)
    if turing:
        profile(trim,[(hub-.8,1.25),(hub-1,.79),(hub-1.53,.6),(hub-1.85,1.45)])
    rim = r+(1.9 if band else 1.0)
    profile(trim,[(rim+1.95,.9),(rim+1.55,.17),(rim+.55,.22),(rim,.86),(rim,12),(rim+1.95,12)])
    trim.build('machined-throat-'+side_name,edge if turing else nickel)


def turing_cooler():
    pcb(length-2,15,False)
    bracket(2,True)
    power(length-41,9,[4,4])
    # The protective bridge cap takes the place of the two exposed SLI fingers.
    Part().face(46,12.7,height, [(-31,-4),(-31,.2),(-26,3.7),(26,3.7),(31,.2),(31,-4)],5).build('nvlink-cap',black,.48)
    centers = (61,length-61)
    banks = Part()
    for i in range(166):
        banks.box(5+i*1.55,3.7,mid,.32,19.2,height-4)
    banks.build('turing-aluminium-fins',nickel,.075,2)
    shadows.box(length/2,13.75,mid,length-5,1,height-4)

    # Solid cast ends curve from the front onto the short sides.
    cheeks,cutters = Part(),Part()
    for i,x in enumerate(centers):
        cx = 40 if i==0 else length-40
        path = rounded(79.95,32,5.6,12)
        flat(cheeks,cx,-3.9,.86,path,height-1.72)
        cutters.face(x,-27,mid,circle(46.45,160),24)
        axial(x,44,13,'left' if i==0 else 'right',turing=True)
        for z in (mid-37.1,mid+37.1):
            px = 23.6 if i==0 else length-23.6
            ring(shadows,px,0,z,[(4.1,-19.96),(3,-19.96),(3,-19.66),(4.1,-19.66)],48)
            fastener(px,-19.98,z,3.02)
    cut(cheeks.build('turing-rounded-end-castings',al,.46),cutters)
    bridge = Part().face(length/2,-19.98,mid,rounded(length-158,height-6,2),14)
    holes = Part()
    for x in centers:
        holes.face(x,-26,mid,circle(46.5,160),25)
    cut(bridge.build('turing-black-waist',graphite,.37),holes)
    label('turing-model','RTX 2080 Ti',(length/2,-20.035,mid),61,7.35,nickel,'vertical',.012)
    Part().box(length/2,-4.36,height-1.63,110,23.3,3.24).build('turing-spine',black,.65)
    label('led-legend','GEFORCE RTX',(length/2,-4,height+.02),89,9.7,green,'top')
    # Fine stepped traces turn away from the lettering on the aluminium back.
    Part().face(length/2,16.6,mid,rounded(length-1.4,height-1.7,2.1),3.2).build('turing-backplate',al,.63)
    channels = Part()
    for s in (-1,1):
        for i in range(8):
            points = [(15,3.5+3.84*i),(72-i*3.8,3.5+3.84*i),
                      (94-i*3.8,14.3+3.84*i),(192+i*3.2,14.3+3.84*i),
                      (214+i*3.2,3.5+3.84*i),(264,3.5+3.84*i)]
            channels.loft([[(x,y,mid+s*z+h) for y,h in [(19.7,-.27),(19.94,-.21),(19.94,.21),(19.7,.27)]]
                           for x,z in points])
    channels.build('turing-backplate-lines',nickel)
    label('backplate-type','RTX 2080 Ti',(136,19.86,mid),64,8.3,graphite,'back',.012)
    for x in (63,132):
        for z in (15, height-15):
            fastener(x,19.93,z,2.68,1)
    for x in (6,21,78,124,220,260):
        for z in (6,height-6):
            fastener(x,19.94,z,1.21,1)
    badge(44,20,mid)


def flow_outline(inset,right=False,bend=14):
    # Rounded pentagons share a tangent at the waist. Offset their diagonal
    # edges along the normal so the two metallic loops keep a constant width.
    m = length/2
    tip = m+.95-inset*sqrt(2)
    h = mid-inset
    corners = [(inset,-h,bend),(tip-h,-h,bend*.58),(tip,0,6),
               (tip-h,h,bend*.58),(inset,h,bend)]
    path = []
    for i,(x,z,r) in enumerate(corners):
        def step(j):
            a,b,_ = corners[j%5]
            d = sqrt((a-x)**2+(b-z)**2)
            return (a-x)*r/d,(b-z)*r/d
        ax,az = step(i-1)
        bx,bz = step(i+1)
        for k in range(13):
            t = k/12
            u = x+ax*(1-t)**2+bx*t*t
            v = z+az*(1-t)**2+bz*t*t
            path.append((length-u if right else u,mid+v))
    return path


def loops(material,rail,bend):
    # Milled faces on both sides of the die-cast perimeter.
    frame = Part()
    for side in (False,True):
        def path(inset,y):
            return [(x,y,z) for x,z in flow_outline(inset,side,bend-inset*.34)]
        for sign in (-1,1):
            frame.loft([path(a,sign*(half-d)) for a,d in
                        [(0,2),(.3,1.16),(1,.35),(1.6,0),(rail-.77,0),
                         (rail,.7),(rail,4.1),(rail-.5,4.5),(.5,4.5),(0,4)]],loop=True)
    for sign in (-1,1):
        frame.face(length/2,sign*(half-.21),mid,[(-6.3,0),(0,5.4),(6.3,0),(0,-5.4)],-sign*5)
    frame.build('crossed-perimeter-rails',material)
    # Cap the long edges while leaving both ends of the centre bank exposed.
    walls = Part()
    for side in (False,True):
        for s in (-1,1):
            for i in range(19):
                t = i*pi/36
                a = bend+1-(bend-1.4)*sin(t)
                b = mid-bend+(bend-1.4)*cos(t)
                if i==0:
                    section = []
                    for u in (length/2-mid-3,bend+1):
                        section.append([(length-u if side else u,y,mid+s*(mid-d))
                                        for d,y in [(1.4,-half+3),(1.4,half-3),(4,half-3),(4,-half+3)]])
                    continue
                section.append([(length-a-d*sin(t) if side else a+d*sin(t),y,mid+s*(b-d*cos(t)))
                                for d,y in [(0,-half+3),(0,half-3),(2.6,half-3),(2.6,-half+3)]])
            # Leave the bracket exhaust clear through the rolled short end.
            if not side and model_id == 'nvidia-rtx-4090':
                section = section[:6]
            walls.loft(section)
    walls.box(length-2.4,0,mid,2.18,depth-6,height-2*bend+1)
    walls.build('curved-end-bands',material,.33,2)


def chevrons(part,right,low,high,pitch,thickness):
    # Clip a field of folded diagonal fins to the inner rail contour.
    # On each half, z = x - intercept measured from the outer short edge.
    for k in range(int(length/pitch)):
        b = k*pitch-mid
        lo = max(5,b)
        hi = min(b+mid-5,(length/2-5+b)*.5)
        if hi-lo < 1.3:
            continue
        for s in (-1,1):
            part.loft([[(length-u if right else u,y,mid+s*(u-b+d))
                       for d,y in [(-thickness,low),(thickness,low),(thickness,high),(-thickness,high)]]
                       for u in (lo,hi)])


def centre_fins(part,offset):
    # Clip sloped blades to the waist, clearing the power socket at the top.
    for s in (-1,1):
        z1 = mid-.96
        for i in range(66):
            end = (i-32.5)*1.76
            slope = .68*s
            intercept = end-slope*z1
            z0 = max((intercept+4)/(1-slope),(4-intercept)/(1+slope))
            if z1-z0 < .62:
                continue
            back = half-4
            if s>0 and abs(length/2+end-offset)<17:
                back = half-18
            part.loft([[(length/2+intercept+slope*z+dx,y,mid+s*z) for dx,y in
                        [(-.23,-half+1),(.23,-half+1),(.23,back),(-.23,back)]] for z in (z0,z1)])


def ampere():
    pcb(182,24,False)
    bracket(3)
    power(155,19,[6],True)
    Part().face(62,20.8,height,[(-43,-5),(-43,2.5),(42,2.5),(42,-5)],5).build('nvlink-bridge',black,.5)
    for i in range(56):
        brass.box(31+i*1.12,20.68,height+.49,.77,.31,3.4)

    champagne = finish('Ampere · champagne alloy',(.58,.51,.445),.265,.89)
    loops(champagne,4.95,15)
    axial(64,55,9,'intake')
    axial(length-64,55,9,'exhaust',True)
    fins = Part()
    for i in range(66):
        z = 5+i*1.75
        end = length/2-abs(z-mid)-6.5
        fins.box(end/2+1,-.7,z,end-2,30.5,.39)
    fins.build('horizontal-blower-fins',fin,.08,2)
    # The top layer of the left fin bank is interrupted by a circular fan well.
    webs = Part()
    for i in range(62):
        z = 5+i*1.85
        ext = sqrt(max(0,57.66**2-(z-mid)**2))
        for lo,hi in [(5,64-ext),(64+ext,length/2-abs(z-mid)-5.1)]:
            if hi-lo>.7:
                webs.box((lo+hi)/2,-21.7,z,hi-lo,14,.41)
    webs.build('ampere-inlet-surround',graphite,.065,2)
    cooling = Part()
    chevrons(cooling,True,-half+1,half-15,2.37,.27)
    cooling.build('ampere-herringbone-exhaust',fin,.07,2)
    banks = Part()
    centre_fins(banks,165)
    banks.build('central-fin-banks',graphite,.09,2)
    # Seam at the leading edge of the short PCB, with one continuous reverse plate.
    cover = Part().face(0,half-4.8,0,flow_outline(4.85),4.14)
    for s in (-1,1):
        cover.face(length/2,half-4.8,mid,[(0,s*5),(-54,s*(mid-.9)),(54,s*(mid-.9))],3.35)
    plate = cover.build('ampere-reverse-shield',graphite,.24,2)
    cut(plate,Part().box(165,25,height,25,16,19))
    model = label('reverse-model','RTX 3090',(68,half-.6,mid),64,10,nickel,'back',.018)
    model.rotation_euler[1] = pi
    badge(58,half-.51,mid-36,31)
    label('edge-legend','GEFORCE RTX',(262,.6,height-1.35),74,9.8,edge,'top',.016)


def ada():
    pcb(178,23.8,False)
    bracket(3)
    power(143,18,[6],True,True)
    alloy = finish('Ada · satin titanium',(.435,.389,.354),.305,.88)
    loops(alloy,6.27,19.8)
    # Ada's reinforced blade tips turn together as one ring. The two rotors
    # are on opposite faces with a deeper shroud around the delivery side.
    for reverse in (False,True):
        x = length-62 if reverse else 62
        axial(x,55.95,7,'exhaust' if reverse else 'intake',reverse,True)
    ducts, webs = Part(), Part()
    for i in range(68):
        z = 4.9+i*1.68
        end = length/2-abs(z-mid)-6.7
        ducts.box(end/2+1,-.43,z,end-2,30.7,.46)
        ext = sqrt(max(0,59.2**2-(z-mid)**2))
        for lo,hi in [(5.4,62-ext),(62+ext,end-.5)]:
            if hi-lo>1:
                webs.box((lo+hi)/2,-21.64,z,hi-lo,13.92,.43)
    ducts.build('ada-horizontal-fins',fin,.085,2)
    webs.build('ada-intake-vanes',graphite,.084,2)
    cooling = Part()
    chevrons(cooling,True,-half+1.54,half-15,2.08,.29)
    cooling.build('ada-flow-through-fins',graphite,.085,2)
    banks = Part()
    centre_fins(banks,153)
    banks.build('ada-interleaved-waist',fin,.086,2)

    plate = Part().face(0,half-4.56,0,flow_outline(6.19,False,17.7),3.77)
    for s in (-1,1):
        plate.face(length/2,half-4.32,mid,[(0,s*7),(-52,s*(mid-1.4)),(52,s*(mid-1.4))],2.82)
    cover = plate.build('ada-vapour-chamber-shield',graphite,.43,3)
    cut(cover,Part().box(153,25,height,25,20,21))
    # The rim meets a raised pad at the intersection, with two contrasting strips.
    trim = Part()
    for s in (-1,1):
        for sign in (-1,1):
            strip = [(length/2+s*t,mid+sign*(t+d)) for t,d in
                     [(7,7),(35,7),(35,7.74),(7,7.74)]]
            trim.face(0,-half+.21,0,strip,1.4)
    trim.build('ada-polished-inlays',edge)
    model = label('reverse-model','RTX 4090',(62,half-.74,mid),62,10.25,al,'back',.012)
    model.rotation_euler[1] = pi
    badge(49,half-.66,mid-38,31)
    led = finish('Frosted light guide',(.87,.91,.96),.39,glow=1.75)
    label('ada-side-light','GEFORCE RTX',(255,.42,height-1.35),73,9.25,led,'top',.018)
    # Fine folded lip and open vent above the four-section exhaust grille.
    cuff = Part().box(1.3,-2,height-11.2,3.2,depth-10,15.6).build('upper-exhaust-cuff',alloy,.46)
    cut(cuff,Part().box(1.5,-4,height-11.2,9,37.5,11.8))


def blackwell():
    m = length/2
    alloy = finish('Blackwell · bead-blasted titanium',(.246,.234,.225),.317,.86)
    shield = finish('Vapour chamber · gunmetal',(.073,.077,.081),.388,.77)
    bracket(2)
    pcb(134,12.8,False)
    # Three separate boards. Neither of the two fin banks sits behind a full PCB.
    core = Part().box(9,12.8,51,17,1.6,88)
    core.face(m,6,mid,[(s*x,z) for s in (-1,1)
                        for x,z in ((41,-56),(11,-16),(11,16),(41,56))[::-s]],1.65)
    core.build('split-logic-and-io-boards',board,.23)
    loops(alloy,3.24,17)
    fascia,bores = Part(),Part()
    for right in (False,True):
        x = length-62.3 if right else 62.3
        axial(x,55.27,7,'right' if right else 'left',False,True)
        fascia.face(0,-half+.83,0,flow_outline(3.1,right,15.9),12.67)
        bores.face(x,-half-2,mid,circle(57.55,160),18)
    cut(fascia.build('twin-inlet-shroud',graphite,.32),bores)

    # Bow the outlet edges of the lamellae. The air path is open between
    # adjacent fins, right up to the fan throat on the opposite face.
    for right in (False,True):
        bank = Part()
        for j in range(101):
            u = 4.8+1.405*j
            h = min(mid-3.47,m-5.1-u)
            if u < 15:
                h -= .081*(15-u)**2
            rows = []
            for k in range(13):
                t = k/6-1
                z = mid+t*h
                a = u+1.54*sin(pi*t)*(1-t*t)*min(1,j/10)
                outlet = half-1.12-2.2*(1-t*t)*sin(pi*u/m)**2
                rows.append([(length-a-d if right else a+d,y,z) for d,y in
                             [(-.31,-6.45),(.31,-6.45),(.31,outlet-.5),(.19,outlet),(-.31,outlet)]])
            bank.loft(rows)
        bank.build('through-fins-'+('right' if right else 'left'),fin)

    # Separate shells on either side of the compact mid-board, split along the X.
    caps = Part()
    for sign in (-1,1):
        for s in (-1,1):
            caps.face(m,sign*(half-.81),mid,
                      [(x,s*z) for x,z in [(-60,mid-.31),(-3.5,4.4),(0,3.5),(3.5,4.4),(60,mid-.31)]],
                      -sign*3.8)
    caps.build('blackwell-centre-panels',shield,.37)
    # A single non-intersecting hourglass keeps the connector subtraction exact.
    profile = [(-61,mid-4.6),(-7.7,5),(-7.7,-5),(-61,-mid+4.6)]
    bridge = Part().face(m,-15.9,mid,profile+[(-x,z) for x,z in reversed(profile)],31.8)
    chamber = bridge.build('central-spreader',graphite,.42)
    pocket = Part().box(m+18,1,height-4,29,16,19)
    cut(chamber,pocket)
    top = Part().box(m,0,height-2.12,130,32,4.12).build('slotted-spine',alloy,.59)
    cut(top,pocket)
    slots = Part()
    for y in (-11.7,11.7):
        flat(slots,m,y,height-6,rounded(116,2.05,1),9)
        shadows.box(m,y,height-4.26,117,2.7,.3)
    cut(top,slots)
    power(m+7.7,1.2,[6],True,True)
    badge(m,half-.77,13,36)
    model = label('blackwell-engraving','RTX 5090',(m+23,half-.77,mid+38),41,7.3,nickel,'back',.012)
    model.rotation_euler[1] = -pi/4
    label('blackwell-side-legend','GEFORCE RTX',(256,0,height-1.35),72,9.27,edge,'top',.015)
    Part().box(2,0,mid,3,depth-6,height-26).build('closed-end-wall',alloy,.55)


def sxm_package():
    # The open package is an explanatory view. Die artwork is an illustrative
    # lithographic pattern and does not reproduce a production mask.
    substrate = finish('Organic substrate',(.021,.024,.029),.42,.31)
    frame = finish('Plated stiffener',(.67,.48,.245),.29,.84)
    flat(Part(),0,0,7.05,rounded(87.6,90,1.15),2.23).build('blackwell-ultra-package',substrate,.24)
    rim = Part()
    for w,d,z,h in [(87,89,9.28,.58),(86,88,9.86,1.38)]:
        rim.loft([[(x,y,t) for x,y in rounded(a,b,r)] for a,b,r,t in
                  [(w,d,1,z),(w,d,1,z+h),(78,80,.8,z+h),(78,80,.8,z)]],loop=True)
    rim.build('package-stiffener',frame,.15)
    flat(Part(),0,0,9.26,rounded(71.1,53,.67),1.39).build('interposer',graphite,.16)
    # Two rectangles separated by the inter-die bond line.
    silicon = finish('Passivated silicon',(.145,.106,.157),.215,.76)
    tile = finish('Metal layers',(.304,.21,.247),.233,.79)
    traces = finish('Lithography',(.501,.371,.252),.262,.83)
    masks,lines,edges = Part(),Part(),Part()
    stacks,laminate = Part(),Part()
    memory = finish('HBM top metal',(.54,.416,.216),.29,.73)
    for s in (-1,1):
        x = s*10.89
        Part().box(x,0,11.84,21.51,49.78,2.46).build('compute-die-'+('a' if s<0 else 'b'),silicon,.135)
        for i in range(4):
            y = (i-1.5)*12.55
            stacks.box(s*28.07,y,11.74,11.8,11.91,2.26)
            for k in range(12):
                laminate.box(s*28.07,y,10.78+k*.157,11.91,12,.071)
            for j in (-1,1):
                lines.box(s*28.07+j*5.55,y,12.879,.063,11.38,.032)
            for j in range(5):
                lines.box(s*28.07,y-5.62+j*.206,12.879,10.91,.086,.036)
        # Fine asymmetric lanes and two mirrored arrays per die.
        for j in range(8):
            y = (j-3.5)*5.94
            for k in range(2):
                a = s*(5.7+k*9.01)
                for t in range(5):
                    b = a+(t-2)*1.47
                    masks.box(b,y,13.081,1.31,5.34,.038)
                    for u in range(4):
                        lines.box(b,y+(u-1.5)*1.32,13.109,1.06,.17,.034)
                lines.box(a,y-2.84,13.087,8.83,.092,.05)
        for i in range(5):
            lines.box(s*(9.52+.184*i),0,13.086,.089,47.8,.055)
        for i in range(30):
            masks.box(s*20.38,(i-14.5)*1.58,13.088,1.08,1.32,.046)
        edges.box(x,0,10.74,21.75,50.24,.19)
    edges.build('bond-lines',nickel)
    masks.build('die-metal-fields',tile)
    lines.build('die-routing-detail',traces)
    stacks.build('eight-hbm3e-stacks',memory,.13)
    laminate.build('hbm-layer-edges',nickel)
    banks,ends = Part(),Part()
    for s in (-1,1):
        for i in range(38):
            x = (i-18.5)*1.79
            for j in (28.16,31.26):
                if abs(x)<6 and j>30:
                    continue
                banks.box(x,s*j,9.69,1.02,2.36,.8)
                for d in (-.96,.96):
                    ends.box(x,s*j+d,9.714,1.065,.46,.86)
        for j in range(23):
            y = (j-11)*2.86
            ends.box(s*37.2,y,9.36,.91,1.43,.19)
    banks.build('substrate-capacitors',graphite,.096,2)
    ends.build('substrate-terminations',frame)
    label('package-silkscreen','BLACKWELL  ULTRA',(0,36.05,9.34),29,2.18,al,'top',.015)
    flat(brass,-36,-36,9.27,[(-1,-1),(-1,1),(1,-1)],.14)


def sxm():
    mask = finish('SXM · forest solder mask',(.009,.047,.031),.378,.28)
    silk = finish('Silkscreen',(.65,.658,.556),.52)
    ceramic = finish('Ceramic',(.295,.227,.143),.52,.16)
    copper = finish('Masked copper',(.029,.102,.068),.35,.49)
    pcb_obj = flat(Part(),0,0,4.2,rounded(length,depth,2.65),2.9).build('sxm-carrier',mask,.175)
    apertures,pads,paths,vias = Part(),Part(),Part(),Part()
    for s in (-1,1):
        for x,y in [(65.4,-70.65),(65.4,70.65),(66.1,0),(48,-48),(48,48)]:
            flat(apertures,s*x,y,3,circle(1.57,36),6)
            pads.loft([[(s*x+a,y+b,z) for a,b in circle(r,36)]
                       for r,z in [(2.91,4.11),(2.91,7.19),(1.49,7.19),(1.49,4.11)]],loop=True)
        for i in range(9):
            # Bundled 45-degree fan-out on both faces of the carrier.
            for top in (4.16,7.13):
                for sign in (-1,1):
                    a = s*(i*.54+5)
                    paths.loft([[(x+u,y,z) for u,z in [(-.099,top-.035),(.099,top-.035),
                                                       (.099,top+.035),(-.099,top+.035)]]
                                for x,y in [(a,sign*43),(a,sign*(49+i*.23)),(a+s*11,sign*(60+i*.23)),
                                            (a+s*11,sign*69)]])
        for t in (-1,1):
            # Short differential runs from the backplane socket to the package.
            for j in range(22):
                a,b = 2.8+j*1.71,32.7-j*.07
                for offset in (-.19,.19):
                    paths.loft([[(s*(x+u+offset),t*y,z) for u,z in
                                 [(-.09,4.13),(.09,4.13),(.09,4.205),(-.09,4.205)]]
                                for x,y in [(a,b),(a,b+5),(a+4,b+9),(a+4,52)]])
            for i in range(28):
                flat(vias,s*68.32,t*(5+2.23*i),7.08,circle(.31,10),.09)
                flat(vias,s*(2+i*2.16),t*63.74,7.08,circle(.31,10),.09)
    cut(pcb_obj,apertures)
    pads.build('plated-through-holes',gold,.06,2)
    paths.build('fan-out-traces',copper)
    vias.build('test-pads',gold)
    sxm_package()

    ferrite,mouldings,mlcc,caps,tin,ic,legend = (Part() for _ in range(7))
    def capacitor(x,y,w=2.25,d=1.02,bottom=False):
        z = 3.78 if bottom else 7.53
        mlcc.box(x,y,z,w,d,.76)
        for t in (-1,1):
            tin.box(x+t*w*.419,y,z,w*.2,d+.04,.87)
    for s in (-1,1):
        # Power stages, moulded chokes, metal end caps and bypass parts.
        for j in range(7):
            y = (j-3)*12.1
            x = 52.68*s
            mouldings.box(x,y,8.35,14.15,11.76,2.53)
            ferrite.box(x,y,11.8,13.7,10.96,6.4)
            legend.box(x+4.78*s,y,15,1.16,8,.075)
            for k in (-1,1):
                tin.box(x+k*6.73,y,8.74,1.02,7.7,2.91)
                if j!=3:
                    ic.box(s*63.23,y+k*2.87,8.1,4.16,4.56,1.86)
            for k in range(5):
                if j!=3 or abs(k-2)==2:
                    capacitor(66.86*s,y+(k-2)*1.87)
                tin.box(s*60.76,y+(k-2)*2.24,7.45,.82,.52,.54)
        for t in (-1,1):
            for j in range(8):
                x = (5.25+j*5.26)*s
                caps.box(x,49.1*t,8.07,4.28,6.38,1.89)
                for k in (-1,1):
                    tin.box(x,49.1*t+k*2.97,8.135,4.39,.69,2.04)
                for k in range(3):
                    capacitor(x, t*(54.38+k*1.74),3.58)
            for i in range(4):
                x = (43+i*6.21)*s
                ic.box(x,57.84*t,8.18,4.18,6.25,2.12)
                for j in range(6):
                    tin.box(x+s*2.41,57.84*t+j-2.5,7.44,1,.49,.61)
                if i!=1:
                    for k in range(3):
                        capacitor(x,t*(51.8-k*1.86))
            for i in range(16):
                capacitor(s*(7.36+i*2.87),t*61.46)
        for j in range(16):
            for i in range(8):
                capacitor(s*(2.55+4.19*i),(j-7.5)*3.95,3.05,1.63,True)
    ferrite.build('power-inductors',rotor,.62,4)
    mouldings.build('choke-bases',graphite,.29)
    legend.build('polarity-stripes',nickel)
    caps.build('polymer-capacitors',silk,.15,2)
    ic.build('power-stages',black,.14,2)
    mlcc.build('chip-capacitors',ceramic)
    tin.build('tin-terminations',al)
    # Keyed sockets on the underside with separate contact combs and ribs.
    connectors = Part()
    for sign in (-1,1):
        for a in (-1,1):
            x,y = sign*50,a*23
            connectors.box(x,y,3.71,15.6,41.9,1.05)
            for dx in (-7,0,7):
                connectors.box(x+dx,y,1.91,1.41,41.7,3.82)
            for k in (-1,1):
                connectors.box(x,y+20.45*k,1.94,15.13,1.24,3.86)
                for i in range(42):
                    brass.box(x+k*3.54,y+(i-20.5)*.92,1.41,3.82,.48,1.92)
            x,y = sign*24,56.8*a
            connectors.box(x,y,3.42,43.52,11.6,1.59)
            for k in (-1,1):
                connectors.box(x,y+k*5.31,1.36,43.47,1.09,2.71)
                for i in range(40):
                    brass.box(x+i-19.5,y+k*2.42,1.6,.48,3.24,2.26)
        for x in (-48,-24,0,24,48):
            y = sign*69.8
            connectors.box(x,y,8.23,21.8,7.79,2.26)
            for dx in (-10,10):
                connectors.box(x+dx,y,10.04,1.78,7.85,3.62)
            connectors.box(x,y-3*sign,10.02,19,1.65,3.69)
            for j in range(24):
                brass.box(x+(j-11.5)*.746,y+sign,9.62,.38,5.56,.62)
    connectors.build('sxm-connectors',black,.16,2)
    # Place the embedded ID flat on the bottom of the board.
    badge(0,0,0,43)
    tag = bpy.data.objects['product-identification']
    tag.rotation_euler = (-pi/2,0,0)
    tag.location = Vector((0,-.039,.00415))


if pascal:
    pascal_cooler()
elif model_id == 'nvidia-rtx-2080-ti':
    turing_cooler()
elif model_id == 'nvidia-rtx-3090':
    ampere()
elif model_id == 'nvidia-rtx-4090':
    ada()
elif model_id == 'nvidia-rtx-5090':
    blackwell()
elif model_id == 'nvidia-b300-sxm':
    sxm()
else:
    raise ValueError(model_id)
deliver()
