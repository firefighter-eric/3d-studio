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


def emblem(x,y,z,scale,vertical=False):
    # Relief on the polished grip or the rack bezel.
    eye = Part()
    # Split positive and negative halves of the eye across the rectangular field.
    def transform(path):
        return [(v,-u) if vertical else (u*scale,v*scale) for u,v in path]
    outer = [(-3.91,.16),(-3.34,.85),(-2.52,1.48),(-1.31,2.03),(-.38,2.19),
             (.55,2.13),(1.85,1.76),(3.26,.89),(3.56,.58),(1.91,-.84),(1.1,-.31),
             (2.18,.58),(1.43,1.04),(.27,1.36),(-.58,1.42),(-1.34,1.24),(-2.27,.84),
             (-2.98,.17),(-2.27,-.59),(-1.43,-1.06),(-.36,-1.32),(.68,-1.27),
             (1.83,-.96),(2.82,-.33),(3.62,-.72),(2.35,-1.61),(1.14,-2.02),
             (-.33,-2.16),(-1.46,-1.9),(-2.51,-1.38),(-3.27,-.64)]
    inner = [(-2.17,.12),(-1.55,.64),(-.52,1.01),(.41,.82),(1.1,.36),(.45,-.19),
             (-.19,.32),(-.85,.35),(-1.29,.09),(-.71,-.32),(-.02,-.58),(-.28,-.96),(-1.38,-.62)]
    for path in [outer,inner]:
        eye.face(x,y,z,transform(path),.126)
    eye.build('green-emblem' if vertical else 'brand-emblem',green if vertical else gold)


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
    emblem(-50.15,-75.065,37.35,1,True)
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


def honeycomb(part,x,y,z,cols,rows,pitch,sign=1):
    # A folded hexagonal lip around a genuine opening.
    for j in range(rows):
        for i in range(cols-j%2):
            cx = x+pitch*(i-(cols-1-j%2)/2)
            cz = z+pitch*.866*(j-(rows-1)/2)
            part.loft([[(cx+r*pitch*cos(a),y-d*sign,cz+r*pitch*sin(a))
                        for a in (pi/6+k*pi/3 for k in range(6))]
                       for r,d in [(.5774,.12),(.511,0),(.473,.29),(.473,1.8)]],loop=True)


def screw(x,y,z,r=2.8):
    shields.face(x,y,z,circle(r,20),-.93)
    voids.face(x,y+.09,z,circle(r*.55,6),-.18)


def iec(x,y,z):
    path = [(-14,-10),(14,-10),(14,5),(9,10),(-9,10),(-14,5)]
    inserts.loft([[(x+a*t,d,z+b*t) for a,b in path]
                  for t,d in [(1.27,y-4),(1.27,y),(1,y),(1,y-4)]],loop=True)
    voids.box(x,y-4,z,36,.46,25)
    for j in (-1,0,1):
        shields.box(x+j*8,y-2,z+(4 if not j else -3),1.4,3.73,5.6)


def station():
    # The front curves follow the black X-face in NVIDIA's presentation.
    # The rear tray is illustrative since the OEM workstations differ.
    body = finish('Station · midnight aluminium',(.037,.042,.054),.382,.68)
    wing = finish('Station · titanium',(.192,.191,.206),.319,.82)
    z0 = H/2+4
    voids.face(0,-206,z0,rounded(W-3,H-11,26,18),406)
    Part().box(0,-2,4.55,143,D-30,9.1).build('rubber-base',black,3.1,4)
    bezel(Part(),0,z0,[(W,H-8,27,-186),(W,H-8,27,211),
                       (W-5,H-13,24.5,211),(W-5,H-13,24.5,-186)]).build('station-shell',body,.64)
    bezel(Part(),0,z0,[(W-.46,H-8.46,26.77,-215),(W-.46,H-8.46,26.77,-186.8),
                       (W-10,H-18,22,-186.8),(W-10,H-18,22,-215)]).build('sculpted-front-rim',graphite,.96,4)
    slats,wings,steps = Part(),Part(),Part()
    for s in (-1,1):
        path = [(s*x,z0+t*z) for t in (1,-1) for x,z in
                [(77,88),(75,83),(9,14),(6,10),(4.7,6),(4,0)][::t] if x!=4 or t==1]
        wings.face(0,-214.35,0,path,7.62)
        # Each rolled shoulder meets a narrow central neck.
        steps.loft([[(s*(x+dx),y,z0+z) for dx,y in [(-3.7,-214.9),(.2,-214.9),(.2,-206),(-3.7,-206)]]
                    for x,z in [(76,99),(75,94),(72,88),(8,19),(4,14),(2,10),(1.7,4),
                                (1.7,-4),(2,-10),(4,-14),(8,-19),(72,-88),(75,-94),(76,-99)]])
        for i in range(47):
            u = 18+i*4.19
            half_width = min(73,4+(u-18)*.93)
            if u>190:
                half_width = 50+sqrt(max(0,23**2-(u-190)**2))
            slats.loft([[(a,y,z0+s*(u+b)) for y,b in [(-213.6,.4),(-212.7,1.52),(-206,1.52),
                                                       (-206,-1.47),(-212.98,-1.47),(-213.6,-.83)]]
                        for a in (-half_width,half_width)])
    slats.build('louvred-intakes',graphite,.28,3)
    steps.build('continuous-x-reveal',black,.68,3)
    wings.build('titanium-cheeks',wing,1.29,5)
    text = label('diagonal-legend','DGX STATION',(-49.8,-214.38,z0+40),44,4.25,light,'front',.016)
    text.rotation_euler[1] = radians(46)
    word = label('station-wordmark','NVIDIA',(-80.05,-199,82),41,6.35,gold,'vertical')
    word.rotation_euler[2] = -pi/2
    # Rolled seams and finger lift on the removable side panels.
    seams = Part()
    for s in (-1,1):
        for pos in (-179,200):
            seams.box(s*79.95,pos,z0,.32,1.19,387)
        for pos in (37,421):
            seams.box(s*79.96,10,pos,.31,380,1.06)
        seams.box(s*79.97,192,243,.42,8.2,68)
    seams.build('door-seals',black,.098)
    # The I/O shield and expansion blanks seat on a common return panel.
    backing = Part().face(0,199.7,z0,rounded(155.5,437.5,24.7,12),4.58)
    backing.box(-18.5,206.64,353,106.5,5.39,111)
    backing.box(0,206.61,53,144,5.25,70.1)
    backing.box(-17,207.13,265,85,5.7,14.1)
    backing.box(1,204.68,165,140,1.26,142)
    backing.build('rear-subframe',black,.41)
    vent,slotted,carriers = Part(),Part(),Part()
    honeycomb(vent,-18.5,211,353,16,19,6.35)
    honeycomb(vent,-24,211,54,13,10,6.05)
    for x in (-65,28):
        for z in (306,401):
            screw(x,212.1,z)
    for i in range(7):
        z = 106+i*19.86
        carriers.box(1,207,z,138,4,18.89)
        screw(62,210.3,z,2.45)
        if i in (4,5):
            for x in (-31,1,33):
                port(None,x,214.7,z,'qsfp' if i==4 else 'hdmi')
        else:
            for j in range(17):
                slotted.face(-50+j*6,209.13,z,rounded(3.58,11.88,1.75),-.42)
    vent.build('psu-and-fan-grilles',graphite)
    carriers.build('expansion-covers',graphite,.74)
    slotted.build('slot-recesses',dark)
    connections = Part().box(55,206,347,35.7,4,153).build('rear-io-shield',metal,.53)
    cutouts = Part()
    for j,kind in enumerate(['ethernet','ethernet','usb','usb','hdmi','type-c','type-c']):
        port(cutouts,55,208,288+j*19,kind)
    cut(connections,cutouts)
    iec(47,214.9,53)
    plate(-17,210,265,81)


def porous_panel(obj):
    """Tileable, seeded cellular height field for the 400 mm wide filter."""
    import numpy as np
    n,count = 512,44
    rng = np.random.default_rng(12)
    centers = rng.random((count,count,2))*.91+.045
    z,x = np.indices((n,n))*count/n
    nearest = np.full_like(z,5.)
    second = nearest.copy()
    for dz in (-1,0,1):
        for dx in (-1,0,1):
            i,j = x.astype(int)+dx,z.astype(int)+dz
            jitter = centers[j%count,i%count]
            d = np.hypot(x-i-jitter[:,:,0],z-j-jitter[:,:,1])
            second = np.minimum(second,np.maximum(d,nearest))
            nearest = np.minimum(d,nearest)
    field = np.exp(-((second-nearest)/.29)**2)
    field = .81*field + .19*rng.random(x.shape)
    height = np.sqrt(field)
    def slope(axis):
        return 1.83*(np.roll(height,1,axis)-np.roll(height,-1,axis))
    normal = np.stack([slope(1),slope(0),np.ones_like(z)],axis=-1)
    normal = .5+normal*.5/np.linalg.norm(normal,axis=-1,keepdims=True)
    color = np.sqrt(.014+.96*field[:,:,None])*np.array([.978,.875,.713])
    mesh = obj.data
    uv = mesh.uv_layers.new()
    for loop in mesh.loops:
        v = mesh.vertices[loop.vertex_index].co
        uv.data[loop.index].uv = (v.x*10,v.z*10)
    tree = mesh.materials[0].node_tree
    shader = next(node for node in tree.nodes if node.type=='BSDF_PRINCIPLED')
    for name,data in [('Base Color',color),('Normal',normal)]:
        image = bpy.data.images.new('Cellular '+name,n,n,alpha=False)
        if name=='Normal':
            image.colorspace_settings.name = 'Non-Color'
        image.pixels.foreach_set(np.dstack((data,np.ones_like(z))).astype('float32').ravel())
        image.pack()
        node = tree.nodes.new('ShaderNodeTexImage')
        node.image = image
        if name=='Normal':
            unpack = tree.nodes.new('ShaderNodeNormalMap')
            tree.links.new(node.outputs[0],unpack.inputs['Color'])
            node = unpack
        tree.links.new(node.outputs[0],shader.inputs[name])


def server():
    zinc = finish('Zinc coated steel',(.55,.558,.57),.441,.61)
    iron = finish('Cast fan carrier',(.029,.032,.035),.444,.45)
    skin = finish('Sintered bronze',(.47,.38,.26),.47,.51)
    Part().box(0,0,221,438,856,442).build('ten-unit-chassis',zinc,2.1,4)
    rails,folds,locks = Part(),Part(),Part()
    for s in (-1,1):
        x = s*230.15
        rails.box(x,-423,221,22.3,28,442)
        rails.box(s*223.8,427,221,14,14,438)
        folds.box(x,-437.3,221,11,1.3,428)
        for z in (37,155,287,405):
            locks.face(x,-439,z,circle(6.41,28),4)
            voids.face(x,-439.14,z,circle(3.74,6),2)
        # Stamped side ribs and captive screw heads.
        for j in range(4):
            cy = (j-1.5)*197
            folds.loft([[(s*d,cy+a,201+b) for a,b in rounded(w,h,r)] for d,w,h,r in
                        [(218.5,166,216,10),(221,160,210,9),(221,155,205,8),(218.5,149,199,6)]],loop=True)
        for z in (19,69,321,427):
            for j in range(11):
                y = -393+j*78.6
                locks.loft([[(s*t,y+a,z+b) for a,b in circle(2.78,14)] for t in (218.8,220.2)])
        folds.box(219.65*s,0,316,1.6,845,1.4)
        for j in range(15):
            flat(locks,s*197,-390+j*55.7,441.5,circle(2.61,12),.64)
    for j in range(4):
        folds.box(0,(j-1.5)*190,441.97,372,2,.29)
    rails.build('rack-ears',black,1.45)
    folds.build('pressed-side-ribs',metal)
    locks.build('rack-fasteners',graphite)
    # Removable upper bezel. A cellular normal map preserves the rolled edge
    # and the porous surface without tessellating the full filter at pore scale.
    surround = Part().box(0,-439,270,422,23,344).build('removable-bezel',gold,1.65,5)
    cut(surround,Part().face(0,-456,270,rounded(407,332,24,15),11))
    screen = Part().face(0,-450.11,270,rounded(406.75,331.71,23.8,15),6).build('porous-filter',skin,.92,4)
    porous_panel(screen)
    label('filter-wordmark','NVIDIA',(-96,-450.31,147),79,15.8,gold,'front',.045)
    emblem(-154,-450.44,147,4.14)
    # GPU tray with two banks of four OSFP ports above the drive and DPU tray.
    trays,grid,drives = Part(),Part(),Part()
    for z,h in [(85,23.84),(49,43.83),(13,24.3)]:
        trays.box(0,-433,z,417,12.6,h)
        for s in (-1,1):
            trays.box(s*201,-444,z,13.2,16.2,h-2)
    for s in (-1,1):
        for j in range(4):
            port(None,s*(81+j*31),-445,85,'qsfp',-1)
        port(None,s*163,-445,57,'ethernet',-1)
        for j in range(2):
            port(None,s*(102+j*24),-445,57,'sfp',-1)
        lights.box(s*147,-440,57,3,2,3)
    for i in range(8):
        x = (i-3.5)*15.37
        drives.box(x,-442,49,13.96,5.95,37.83)
        inserts.box(x,-446,49,6.7,3.3,30)
        shields.box(x,-447.8,57,7.81,.96,3.2)
        lights.box(x,-447.88,37,2.3,.74,2.6)
    for x in (105,177):
        port(None,x,-445,13,'ethernet',-1)
    port(None,132,-445,13,'usb',-1)
    port(None,152,-445,13,'hdmi',-1)
    for j in range(3):
        lights.face(73+j*8,-441,13,circle(1.94,14),2.4)
    for x,z,w,h in [(0,85,126,19),(0,13,125,22),(-131,13,112,22),(-130,36,109,15),(130,36,109,15)]:
        for i in range(1,int(w/4)):
            grid.box(x-w/2+i*4,-440,z,.84,1.94,h)
        for i in range(1,int(h/4)):
            grid.box(x,-440.4,z-h/2+i*4,w,1.91,.76)
    trays.build('front-service-trays',black,.63)
    grid.build('tray-vents',graphite)
    drives.build('eight-e1s-drives',graphite,.76)
    # AC variant, twelve inlets above four rows of five quick-change fan modules.
    carriers,handles,rotors,units = Part(),Part(),Part(),Part()
    for i in range(12):
        x,z = (i%6-2.5)*71.3,377+i//6*42.24
        units.box(x,436.7,z,70,18.1,40.91)
        iec(x,449.55,z)
        for s in (-1,1):
            for j in range(5):
                voids.box(x+s*26.8,446,z+6.3*j-12.6,10,1,2.91)
    units.build('twelve-ac-supplies',iron,1.47)
    for i in range(20):
        x,z = (i%5-2)*85.2,45+i//5*87.94
        bezel(carriers,x,z,[(83.5,86.54,4,427),(83.5,86.54,4,446),
                            (73,75,8,446),(73,75,8,427)])
        voids.box(x,429,z,76,2.7,79)
        rotors.face(x,439,z,circle(11.72,36),-9)
        for k in range(9):
            rotors.loft([[(x+r*cos(a+u),y,z+r*sin(a+u)) for u,y in
                          [(0,431),(.064,431),(.63,437.34),(.55,437.34)]]
                         for r,a in [(r,k*2*pi/9+t) for r,t in [(10,0),(21,.042),(29,.15),(36,.34)]]])
        for j in range(17):
            grid_x = x+(j-8)*4.11
            inserts.box(grid_x,441.9,z,1.13,1.32,77)
            inserts.box(x,442.5,z+(j-8)*4.13,74,1.26,1.24)
        handles.box(x,447.1,z,11.6,10,78.8)
        handles.box(x,446,z+31,15,9.78,14.2)
        lights.box(x+9.36,446.23,z+39.83,3,.76,1.81)
    carriers.build('fan-cassettes',iron,.73,2)
    handles.build('fan-pulls',graphite,1.73)
    rotors.build('twenty-impellers',black)
    plate(0,0,0,86)
    nameplate = bpy.data.objects['manufacturer-plate']
    nameplate.location = Vector((0,.366,.4421))
    nameplate.rotation_euler = (pi/2,0,pi)



def pipe(part,points,r,steps=9):
    # Parallel-transport the section so small service loops do not twist.
    axis = Vector((1,0,0))
    rows = []
    for i,p in enumerate(points):
        tangent = (Vector(points[min(len(points)-1,i+1)])-Vector(points[max(0,i-1)])).normalized()
        if abs(axis.dot(tangent))>.998:
            axis = tangent.orthogonal()
        axis = (axis-tangent*axis.dot(tangent)).normalized()
        normal = tangent.cross(axis)
        rows.append([tuple(Vector(p)+axis*a+normal*b) for a,b in circle(r,steps)])
    return part.loft(rows)


def rack_socket(rims,x,z,w=22,h=11,y=-511):
    # Shared folded-metal returns. Leave a visible cavity around the tongue.
    rims.loft([[(x+a*u,d,z+b*v) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
               for u,v,d in [(w/2,h/2,y+7),(w/2,h/2,y),(w/2-1.12,h/2-1.12,y),
                              (w/2-1.12,h/2-1.12,y+7)]],loop=True)
    voids.box(x,y+5.64,z,w,1,h)
    pins.box(x,y+4.84,z-1.6,w-4,2.5,1.14)


def rack_frame(ultra):
    shell = finish('Rack · powder coat',(.023,.026,.031),.49,.37)
    posts,panels,fillers = Part(),Part(),Part()
    for s in (-1,1):
        for y in (-511,511):
            posts.box(s*277,y,H/2,46,77,H)
            posts.box(s*247,y,H/2,14,39,H-90)
        for j in range(2):
            panels.box(s*294,(j-.5)*470,H/2,11.8,465.5,H-151)
            for y in [-206,206]:
                for z in (112,722,1500,2128):
                    x = s*298
                    shields.loft([[(x+s*d,(j-.5)*470+y+a,z+b) for a,b in circle(5,12)] for d in (0,2)])
        posts.box(s*285,0,H/2,18,943,H-54)
        panels.box(0,0,H/2+s*(H/2-35),599,1098,70)
        # Leave space below the rear power bay for the twin GB300 couplers.
        for z,count in [(127,2 if ultra and s>0 else 4),(2098,1)]:
            for j in range(count):
                fillers.box(0,s*498,z+j*45,505,32,43.6)
                for u in (-165,0,165):
                    voids.box(u,s*514,z+j*45,114,2,4.77)
        for z in (91,2149):
            posts.box(0,s*522,z,511,35,39)
    posts.build('seismic-frame',graphite,2.12,2)
    panels.build('removable-side-skins',shell,2.2)
    fillers.build('blanking-plates',black,1.85)
    plate(0,-549.32,2204,248,False)


def rack_power():
    supplies,fan_rings,guards = Part(),Part(),Part()
    for bank in (290,1762):
        for row in range(4):
            z = bank+22.2+row*44.45
            for col in range(6):
                x = (col-2.5)*79.8
                supplies.box(x,-3,z,78.14,977,43.12)
                for side in (-1,1):
                    a = x+side*17.2
                    fan_rings.loft([[(a+u,y,z+v) for u,v in circle(r,16)]
                                   for r,y in [(16.72,-491),(16.72,-498),(14.87,-499),(14.87,-491)]],loop=True)
                    voids.face(a,-493,z,circle(15.21,16),2.5)
                    for i in range(-2,3):
                        guards.box(a,-497,z+i*5.1,2*sqrt(224-(i*5.1)**2),1.55,1.51)
                shields.box(x,-495,z-19,59.8,7,2.54)
                lights.box(x+36,-492,z+13,2.21,2,5.14)
                inserts.box(x,489,z,35,9,26)
                voids.box(x,494,z,25,2,17)
    supplies.build('eight-power-shelves',graphite,1.11,2)
    fan_rings.build('psu-rolled-rims',metal)
    guards.build('psu-fan-guards',graphite)


def rack_back(ultra):
    cartridge,brackets,hoses = Part(),Part(),Part()
    fittings,clamps = Part(),Part()
    braid = finish('Braided lines',(.046,.048,.056),.368,.24)
    if ultra:
        ferrules,collars = Part(),Part()
        bay = Part().box(0,452,241,499,9,92).build('supply-access-panel',graphite,1.73)
        holes = Part()
        for x in (-205,205):
            holes.face(x,442,254,circle(29.81,36),22)
        cut(bay,holes)
        for j in range(3):
            inserts.box(0,457.31,212+j*26,276,3.8,8.18)
    for s in (-1,1):
        x = s*205
        tube = Part()
        flat(tube,x,431,256,circle(18.6,32),1696)
        tube.build('return' if s>0 else 'supply',graphite,.76)
        for j in range(27):
            z = 520+44.45*(j+.5)
            flat(shields,x,431,z-7,circle(20.1,12),14)
            cartridge.box(s*91,405,z,171,75,42.91)
            for k in range(6):
                inserts.box(s*(20+k*27),447,z,22.7,13.2,30)
            for cx in (x,s*157):
                fittings.face(cx,463,z,circle(9.54,8),-14)
                inserts.face(cx,464,z,circle(8.57,12),-2)
            pipe(hoses,[(x,432,z),(x,466,z),(s*197,483,z),(s*181,491,z),
                        (s*166,483,z),(s*157,469,z),(s*157,448,z)],6.47)
        if ultra:
            # The GB300 diagram terminates each manifold at an FD83 coupling.
            # Use stepped turned sections for the exposed, uncabled end.
            x0,z0 = x,254
            ferrules.loft([[(x0+a,y,z0+b) for a,b in circle(r,48)]
                            for r,y in [(19,421),(25.6,454),(25.6,477),(23.4,480),
                                        (25,484),(25,498),(22,504),(22,526),
                                        (24,530),(24,537),(21.5,540),(16.8,540),
                                        (16.8,515),(14,513)]])
            voids.face(x0,516,z0,circle(16.8,36),-4)
            collars.face(x0,491,z0,circle(29.8,12),-18)
            for j in range(5):
                inserts.face(x0,507+j*4.6,z0,circle(22.32,36),-1.2)
            brackets.box(x0,492,z0-32,68,78,6)
        else:
            for j in range(3):
                z = 307+j*52
                shields.face(x,461,z,circle(18,12),-35)
                fittings.face(x,501,z,circle(18.8,12),-21)
                inserts.face(x,497,z,circle(19,12),-4.73)
                fittings.face(s*118,507,z,circle(16.46,12),-15)
                pipe(hoses,[(x,460,z),(x,485,z),(s*200,508,z),(s*181,524,z),
                            (s*151,529,z),(s*130,523,z),(s*118,495,z),(s*118,478,z)],13.6,14)
        brackets.box(s*236,490,1120,17,47,1802)
        for z in (202 if ultra else 237,725,1218,1693,1998):
            brackets.box(s*226,471,z,34,104,15)
        for j in range(9):
            cartridge.box(s*100,461,574+j*133.35,199,8,7.1)
        for z in (592,923,1305,1653):
            clamps.box(s*69,487,z,129,6,15)
            clamps.box(s*131,472,z,6,34,15)
            screw(s*124,491,z,3.65)
        for i in range(7):
            x = s*(14+18*i)
            pipe(hoses,[(x,438,511),(x,472,555),(x+s*7,477,620),
                        (x+s*7,477,1620),(x,470,1688),(x,433,1720)],6.53)
    if ultra:
        ferrules.build('fd83-couplings',metal)
        collars.build('coupling-locks',gold,.92,2)
    cartridge.build('nvlink-cable-cartridges',graphite,.93,2)
    hoses.build('coolant-branches-and-looms',braid)
    fittings.build('quick-couplings',metal)
    clamps.build('cable-restraints',graphite,1.44,2)
    brackets.build('manifold-braces',graphite,1.97)


def rack(ultra=False):
    rack_frame(ultra)
    rack_power()
    rack_back(ultra)
    fascia = finish('Rack · satin champagne',(.464,.365,.236),.421,.79)
    pale = finish('Management ports',(.559,.535,.478),.38,.48)
    cages,tor,drives,grids,rails = Part(),Part(),Part(),Part(),Part()
    compute,switches,latches = Part(),Part(),Part()
    for z,h in [(520+27*44.45/2,1257.4),(2014,134)]:
        bezel(rails,0,z,[(509,h,31,-466),(509,h,31,-523),(505,h-4,29,-527),
                         (498,h-11,26,-529),(487,h-22,20,-526),(483,h-26,19,-466)])
    rails.build('rolled-bezel-rails',fascia)
    for j in range(2):
        z = 1991+j*44.45
        tor.box(0,-3,z,481,978,43.4)
        for i in range(24):
            for row in (-1,1):
                x = -201+(i+i//8*.41)*15.65
                rack_socket(tor,x,z+row*8,14.27,13.57,-498)
        for x in (191,214):
            rack_socket(cages,x,z,18,13,-498)
    tor.build('dual-management-switches',pale)
    # From the bottom up, eight compute sleds, nine switches, ten compute sleds.
    if ultra:
        shields_ultra,vent_tabs = Part(),Part()
    for j in range(27):
        z = 520+44.45*(j+.5)
        is_switch = 8<=j<17
        tray = switches if is_switch else compute
        tray.box(0,-64,z,482,866,43.53)
        for s in (-1,1):
            latches.box(s*229,-505,z,18,19,40.93)
            latches.box(s*215.4,-511,z,5,17,39.9)
            lights.box(s*207,-499,z+13,2.98,4,3.18)
        if is_switch:
            if ultra:
                # The nine switch covers are smooth on the right. Their service
                # cluster is offset to the left of the extraction seam.
                shields_ultra.box(60,-502,z,286,11,41.2)
                for k in range(4):
                    rack_socket(cages,-189+k*25,z,18.11,12.84)
                rack_socket(cages,-93,z,11.78,8.33)
                for dx in (-74,194):
                    vent_tabs.box(dx,-507.5,z,2.68,1.93,28.3)
                continue
            for i in range(6):
                rack_socket(cages,-190+i*20,z,16.44,12.5)
            for i in range(22):
                grids.box(-67+i*12.55,-499,z,10.7,4.1,31)
            for d in (-13,-6.5,0,6.5,13):
                voids.box(64,-501.13,z+d,271,.71,3.28)
            continue
        # E1.S cache carriers, blanks and BMC service column.
        for k in range(8):
            x = -69+k*14.91
            voids.box(x,-498,z,14,3.83,38)
            drives.box(x,-503,z,11.29,9.6,36.25)
            inserts.box(x+3.22,-508,z,2.17,1.08,26.95)
            if k%2==0:
                lights.box(x-2,-508,z+11,2,1.05,3)
        rack_socket(cages,58,z-7,14.78,11.85)
        rack_socket(cages,58,z+9,14,7.5)
        pins.box(73,-505,z,7,17,30)
        for s in (-1,1):
            x = s*144
            voids.box(x,-498,z,122,4,38)
            for i in range(18):
                grids.box(x+(i-8.5)*6.84,-502,z,1.36,5,37)
            for i in range(6):
                grids.box(x,-502.44,z+(i-2.5)*6.35,120,4.96,1.13)
            for pos in (112,157):
                rack_socket(cages,s*pos,z-9.6,27 if ultra else 25.4,12.24)
            if ultra and s<0:
                # GB300 leaves this area open for airflow above the two OSFP
                # sockets. GB200 has an additional bank of management ports.
                for k in range(3):
                    vent_tabs.box(x,-505,z+3+k*6.3,118,1.67,1.58)
                continue
            for pos in (113,138,181):
                rack_socket(cages,s*pos,z+9,20,11.95)
        rack_socket(cages,-191,z-9,14,11)
    if ultra:
        shields_ultra.build('smooth-switch-faces',fascia,1.28,3)
        vent_tabs.build('ultra-vent-returns',gold)
    compute.build('eighteen-compute-trays',fascia,.64,2)
    switches.build('nine-nvlink-switches',fascia,.6,2)
    drives.build('cache-carriers',gold,.62,2)
    grids.build('compute-and-switch-vents',fascia)
    latches.build('tray-ejectors',gold,1.36,2)
    cages.build('network-port-cages',metal)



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
elif model_id == 'nvidia-dgx-station':
    station()
elif model_id == 'nvidia-dgx-b300':
    server()
elif model_id == 'nvidia-gb200-nvl72':
    rack()
elif model_id == 'nvidia-gb300-nvl72':
    rack(ultra=True)
else:
    raise ValueError(model_id)
deliver()
