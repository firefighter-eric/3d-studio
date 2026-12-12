"""Xbox exterior reconstructions in mm, front along -Y. Run via export-consoles.ts."""
import sys
from pathlib import Path
from math import sin, cos, pi, hypot

import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from console_geometry import Part, circle, cut, export, finish, rounded

out = Path(sys.argv[sys.argv.index('--') + 1]).resolve()
model_id = sys.argv[sys.argv.index('--') + 2]
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = 'Xbox Series X · Carbon Black'
scene.unit_settings.system = 'METRIC'
scene.unit_settings.length_unit = 'MILLIMETERS'

carbon = finish('Carbon black · textured ABS', (.025, .026, .029), .51)
rubber = finish('Soft rubber', (.009, .01, .012), .78)
dark = finish('Internal baffling', (.0015, .0018, .002), .85)
lens = finish('IR window', (.006, .006, .007), .17)
green = finish('Velocity green', (.087, .55, .003), .43, glow=.26)
steel = finish('Brushed nickel', (.44, .46, .49), .28, .82)
gold = finish('Connector fingers', (.74, .43, .13), .28, .78)
ink = finish('Etched symbols', (.42, .42, .44), .45)
light = finish('Backlit pearl', (.88, .9, .96), .29, glow=.6)


def slab(part, x, y, z, path, thickness):
    return part.loft([[(x+a,y+b,k) for a,b in path] for k in (z,z+thickness)])


def top():
    # Match the height on both sides of every shared edge. The green starts
    # deeper at the perimeter, so it recedes as the viewer moves overhead.
    def height(x,y):
        return 301 - 5.7*max(0, 1-(x*x+y*y)/72**2)**2

    cover = Part()
    lining = []
    unit = circle(1,32)
    for i in range(-5,6):
        for j in range(-5,6):
            x,y = 13.2*i,13.2*j
            def rim(radius, drop=0):
                return [(x+radius*a,y+radius*b,height(x+radius*a,y+radius*b)-drop) for a,b in unit]

            edge = [(x+t*a,y+t*b,height(x+t*a,y+t*b))
                    for a,b in unit for t in [6.6/max(abs(a),abs(b))]]
            inset = 1.2 + 6.2*min(1,(hypot(x,y)/76)**2)
            start = len(cover.faces)
            cover.loft([edge,rim(5.99),rim(5.77,.09),rim(5.62,.32),rim(5.58,inset),
                        rim(5.5,8.3),[(a,b,h-8.3) for a,b,h in edge]],loop=True)
            if hypot(x,y) < 74:
                lining.extend(range(start+4*len(unit),start+5*len(unit)))
    mesh = cover.build('concave-green-top-vent', carbon).data
    mesh.materials.append(green)
    for i in lining:
        mesh.polygons[i].material_index = 1

    # Curved rotor vanes beneath the dish.
    rotor = slab(Part(),0,0,272,circle(23,80),12)
    for i in range(7):
        vane = []
        for j in range(15):
            t = j/14
            angle = 2*pi*i/7 + .68*t*t
            vane.append([((21+48*t)*cos(angle+a),(21+48*t)*sin(angle+a),z)
                         for a,z in [(0,282),(.53,276),(.53,275),(0,281)]])
        rotor.loft(vane)
    rotor.build('seven-blade-exhaust', rubber, .3, 2)
    Part().box(0,0,267,145,145,2).build('exhaust-shroud',dark)


def tower():
    walls = Part().loft([[(x,y,z) for x,y in rounded(w,w,r,10)]
                         for w,r,z in [(151,2.3,5),(151,2.3,301),
                                       (145.18,.5,301),(145.18,.5,5)]],loop=True)
    body = walls.build('series-x-tower',carbon,.2)
    cut(body,Part().face(0,69,152.9,rounded(143.2,290,1.35),12))
    base = slab(Part(),0,0,.9,circle(64,128),4)
    slab(base,0,0,4.4,rounded(149,149,2.5),3).build('integrated-stand',carbon,.4)
    slab(Part(),0,0,0,circle(61.5,128),1.25).build('stand-rubber-pad',rubber,.3)
    pads = Part()
    for y in (-54,54):
        for z in (26,278):
            pads.loft([[(x,y+a,z+b) for a,b in circle(4)] for x in (75.3,76.19)])
    pads.build('horizontal-feet',rubber,.23)
    top()
    return body


def intakes():
    grille = Part()
    for side in (-1,1):
        for i in range(6):
            for j in range(11):
                x,z = side*(24.5+i*8),24+j*8
                unit = circle(1,16)
                outer = [(x+t*a,z+t*b) for a,b in unit for t in [4/max(abs(a),abs(b))]]
                grille.loft([[(a,75,b) for a,b in outer],
                             [(x+3.77*a,75,z+3.77*b) for a,b in unit],
                             [(x+3.55*a,74.74,z+3.55*b) for a,b in unit],
                             [(x+3.51*a,69,z+3.51*b) for a,b in unit],
                             [(a,69,b) for a,b in outer]],loop=True)
    grille.build('rear-intake-banks',carbon)
    Part().box(0,65,64,142,2,102).build('intake-liner',dark)


def emblem(x,z):
    # A separate textured button cap, with the edges rolled behind the bezel.
    obj = Part().face(x,-75.89,z,circle(7.85,72),1.4).build('xbox-power-button',light,.27)
    tree = light.node_tree
    tex = tree.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(str(out/f'{model_id}-io.png'))
    tex.image.pack()
    shader = next(n for n in tree.nodes if n.type == 'BSDF_PRINCIPLED')
    for channel in ('Base Color','Emission Color'):
        tree.links.new(tex.outputs['Color'],shader.inputs[channel])
    uv = obj.data.uv_layers.new()
    for loop in obj.data.loops:
        v = obj.data.vertices[loop.vertex_index].co
        uv.data[loop.index].uv = (.5+(v.x*1000-x)/16,.5+(v.z*1000-z)/16)


sleeves, insulators, pins, markers = Part(), Part(), Part(), Part()


def connector(holes, kind, x, z, y=75, direction=1):
    # y is the surface, positive direction faces the back of the console.
    paths = {
        'usb': rounded(5.8,13.5,.54),
        'lan': [(-6,-7),(4,-7),(4,-4),(6,-4),(6,4),(4,4),(4,7),(-6,7)],
        'hdmi': [(-3.1,-5),(-1,-7.2),(3.1,-7.2),(3.1,7.2),(-1,7.2),(-3.1,5)],
        'storage': rounded(4.65,28.2,.47),
        'ac': [(4.35*cos(a), s*4.1+4.35*sin(a)) for s in (1,-1)
               for i in range(25) for a in [-.49+i*(pi+.98)/24+(pi if s<0 else 0)]],
    }
    path = paths[kind]
    def ring(t, depth):
        return [(x+a*t,y-direction*depth,z+b*t) for a,b in path]
    def plate(t, depth, length, part):
        part.loft([ring(t,depth),ring(t,depth+length)])
    plate(1.23,-1,9,holes)
    plate(1.25,5.9,1.3,insulators)
    wall = insulators if kind == 'ac' else sleeves
    wall.loft([ring(1.18,.39),ring(1,.39),ring(1,6.1),ring(1.18,6.1)],loop=True)
    if kind == 'ac':
        for t in (-4.1,4.1):
            sleeves.face(x,y-6,z+t,circle(1.18),5)
    else:
        if kind != 'lan':
            insulators.box(x-1.22*(kind=='usb'),y-direction*3.52,z,1.3,5,
                           {'usb':11,'storage':24,'hdmi':10.4}[kind])
        count = {'usb':4,'lan':8,'storage':24,'hdmi':10}[kind]
        for i in range(count):
            offset = {'usb':-.52,'lan':-5,'storage':.7,'hdmi':.7}[kind]
            pins.box(x+offset,y-direction*3.69,z+(i-(count-1)/2)*(2.48 if count==4 else 1),
                     .24,3.92,.94 if count==4 else .4)


def front(body):
    holes = Part().face(-58,-77,278,circle(8.26,72),9)
    emblem(-58,278)
    insulators.face(-58,-75.25,278,circle(8.35,64),3)
    holes.face(-58,-78,82,rounded(4,133,1.92),10)
    Part().face(-58,-74.3,82,rounded(5.3,135,2.4),5).build('optical-drive-felt',dark)
    for x,z in [(-58,159),(57,48)]:
        holes.face(x,-77,z,circle(4.45),7)
        insulators.face(x,-75.25,z,circle(4.66),3.2)
    Part().face(-58,-75.73,159,circle(4),2).build('eject-key',carbon,.2)
    markers.face(-58,-75.74,159,[(-1.6,-.35),(1.6,-.35),(0,1.4)],.04)
    markers.box(-58,-75.745,158,3.18,.04,.3)
    Part().face(57,-75.78,48,circle(4),2).build('pairing-ir-window',lens,.23)
    connector(holes,'usb',57,26,-75.5,-1)
    cut(body,holes)


def legends(labels):
    # Convert Blender's bundled typeface into a single mesh of fine panel ink.
    letters = Part()
    font = bpy.data.curves.new('Transfer lettering','FONT')
    font.align_x = 'CENTER'
    font.align_y = 'CENTER'
    font.resolution_u = 4
    obj = bpy.data.objects.new('Typesetting',font)
    scene.collection.objects.link(obj)
    for text,x,z,size in labels:
        font.body, font.size = text, size
        bpy.context.view_layer.update()
        mesh = obj.to_mesh()
        base = len(letters.verts)
        letters.verts.extend((x-v.co.y,75.045,z-v.co.x) for v in mesh.vertices)
        letters.faces.extend(tuple(base+i for i in f.vertices) for f in mesh.polygons)
        obj.to_mesh_clear()
    bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.curves.remove(font)
    mesh = bpy.data.meshes.new('Legends')
    mesh.from_pydata([(x/1000,y/1000,z/1000) for x,y,z in letters.verts],[],letters.faces)
    mesh.materials.append(ink)
    scene.collection.objects.link(bpy.data.objects.new('port-legends',mesh))


def rear():
    frame = Part().face(0,71,152.9,rounded(142.3,289,1.2),4)
    back = frame.build('rear-ports-and-exhaust',carbon,.22,2)
    holes = Part().face(0,68,277,rounded(39,6,2.75),11)
    insulators.face(0,69,277,rounded(40,7,3),1)
    insulators.face(0,66.8,153,rounded(147,292,1.5),1)
    for x in (-44.5,44.5):
        holes.box(x,72.5,64,48.02,12,88.02)
    intakes()
    legends([('STORAGE EXPANSION',14.8,66,2.68),('HDMI OUT',15.3,30,2.65),
             ('LAN',.35,59,2.55),('USB',-2.1,101,2.2),('USB',-2.1,81,2.2)])
    for i,(kind,x,z) in enumerate([('usb',-9,101),('usb',-9,81),('lan',-9,59),
                                   ('ac',-9,32),('hdmi',9,30),('storage',9,66)]):
        connector(holes,kind,x,z)
        # Tactile ID dots adjacent to the rear connections.
        if kind in ('usb','lan'):
            for j in range(3-i):
                markers.face(-15.2,74.95,z+2*j-2+i,circle(.54,12),.45)
    holes.face(-23,68,128,rounded(7.1,3.54,1.48),11)
    cut(back,holes)
    Part().box(0,75.02,139,137,.12,.43).build('service-panel-seam',rubber)


front(tower())
rear()
sleeves.build('nickel-socket-liners',steel,.065,2)
insulators.build('socket-insulators',dark)
pins.build('connector-pins',gold)
markers.build('control-markings',ink)
export(out, model_id)
