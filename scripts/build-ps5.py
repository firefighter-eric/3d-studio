"""Build the PS5 Slim Disc or Pro Digital in Blender. Coordinates in mm, front towards -Y.
Run via npm run models:consoles -- sony-ps5-pro in a factory-startup process.
"""
import sys
from pathlib import Path
from math import cos, sin, pi, radians, sqrt

import bpy
import bmesh
from mathutils import Vector

out = Path(sys.argv[sys.argv.index('--') + 1]).resolve()
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
model_id = sys.argv[sys.argv.index('--') + 2]
slim = model_id == 'sony-ps5-slim'
height = 358 if slim else 388
shorter = 388-height
scene.name = 'PS5 Slim · Disc' if slim else 'PS5 Pro · Digital'
scene.unit_settings.system = 'METRIC'
scene.unit_settings.length_unit = 'MILLIMETERS'
scene.world = bpy.data.worlds.new('Studio')
scene.world.color = (.11, .13, .16)


def finish(name, rgb, rough, metal=0, glow=0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    rgba = (*rgb, 1.)
    mat.diffuse_color = shader.inputs['Base Color'].default_value = rgba
    shader.inputs['Metallic'].default_value = metal
    shader.inputs['Roughness'].default_value = rough
    if glow:
        shader.inputs['Emission Color'].default_value = rgba
        shader.inputs['Emission Strength'].default_value = glow
    return mat


white = finish('Porcelain white ABS', (.885, .90, .935), .35)
piano = finish('Piano black fascia', (.005, .006, .011), .145)
satin = finish('Graphite · satin', (.024, .027, .036), .38)
fins = finish('Graphite · blades', (.038, .042, .052), .29)
dark = finish('Intake shadow', (.003, .004, .006), .76)
silver = finish('Satin nickel', (.48, .50, .53), .26, .8)
chrome = finish('Brushed steel', (.68, .70, .73), .2, .88)
gold = finish('Contact gold', (.79, .50, .14), .32, .78)
blue = finish('Power light · sapphire', (.004, .087, 1.), .25, glow=3.6)
ink = finish('Laser markings', (.34, .35, .37), .5)
objects = {}


# All parts are closed sections. Keep design surfaces and non-destructive edge
# bevels in the .blend, evaluating modifiers only on the delivery mesh.
class Part:
    def __init__(self):
        self.verts = []
        self.faces = []

    def loft(self, rings, loop=False):
        start = len(self.verts)
        n = len(rings[0])
        for row in rings:
            assert len(row) == n
            self.verts.extend(row)
        for j in range(len(rings) if loop else len(rings) - 1):
            a, b = start + j*n, start + ((j+1) % len(rings))*n
            for i in range(n):
                k = (i+1) % n
                self.faces.append((a+i, a+k, b+k, b+i))
        if not loop:
            end = start + (len(rings)-1)*n
            self.faces.extend([list(range(start, start+n))[::-1], list(range(end, end+n))])
        return self

    def box(self, x, y, z, w, d, h):
        return self.loft([[(x+i*w/2, y+j*d/2, z+k*h/2)
                           for i, j in [(-1,-1), (1,-1), (1,1), (-1,1)]] for k in (-1,1)])

    def face(self, x, y, z, path, depth):
        return self.loft([[(x+u, b, z+v) for u,v in path] for b in (y, y+depth)])

    def build(self, name, mat, bevel=0, segments=3):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata([(x/1000, y/1000, z/1000) for x,y,z in self.verts], [], self.faces)
        mesh.update()
        bm = bmesh.new()
        bm.from_mesh(mesh)
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
        assert all(e.is_manifold for e in bm.edges), name
        for f in bm.faces:
            f.smooth = True
        for e in bm.edges:
            e.smooth = e.calc_face_angle() < radians(32)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(name, mesh)
        scene.collection.objects.link(obj)
        objects[name] = obj
        if mat:
            mesh.materials.append(mat)
        if bevel:
            mod = obj.modifiers.new('Moulded radius', 'BEVEL')
            mod.width = bevel / 1000
            mod.segments = segments
            mod.angle_limit = radians(32)
            mod.harden_normals = True
            mod.use_clamp_overlap = False
        return obj


def cut(obj, tool, bevel_edges=True):
    cutter = tool.build('Cut · ' + obj.name, None)
    cutter.hide_render = True
    cutter.hide_set(True)
    cutter.display_type = 'WIRE'
    mod = obj.modifiers.new('Machined apertures', 'BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.solver = 'EXACT'
    mod.object = cutter
    if bevel_edges:
        obj.modifiers.move(len(obj.modifiers)-1, 0)
    else:
        # Dark walls of the cut-out remain legible at oblique angles.
        cutter.data.materials.append(dark)
        obj.data.materials.append(dark)
        mod.material_mode = 'TRANSFER'


def rounded(w, h, r, steps=6):
    return [(i*(w/2-r)+r*cos(a), j*(h/2-r)+r*sin(a))
            for k,(i,j) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)])
            for s in range(steps+1) for a in [(k+s/steps)*pi/2]]


def circle(r, steps=32):
    return [(r*cos(2*pi*i/steps), r*sin(2*pi*i/steps)) for i in range(steps)]


def lerp(a, b, t):
    return a + (b-a)*t


# The front wings flare towards the top. At the *back* the foot is widest.
# u runs front to back; v runs from the bottom to the top, excluding the ring.
def width(u, v):
    front = (13.2 + 5*v + 21*v*v) if slim else 16.6 + 5.5*v + 22.4*v*v
    back = (37.7 - 22*v + 4.6*v*v) if slim else 42.4 - 26*v + 4.9*v*v
    return lerp(front, back, u) + (8.6-1.6*v)*sin(pi*u)


def panel(u, v):
    bottom = 7 + 3.5*u + 2*sin(pi*u)
    top = height + 7 - 32*u + 4.7*sin(pi*u)
    y = lerp(-108 + 9.2*sin(pi*v), 108 - 3.3*v, u)
    return width(u, v), y, lerp(bottom, top, v)


def smooth(t):
    t = min(1, max(0, t))
    return t*t*(3-2*t)


def drive_width(u, v):
    # The right cheek remains broad along the slot and sweeps in above it.
    shoulder = 1-smooth((v-.435)/.149)
    depth = 1-smooth((u-.56)/.41)
    return lerp(width(u,v), 55.7 + 1.4*sin(pi*u), shoulder*depth)


def skin(side, low, high, rows):
    # Rounded corners in the plane of the sheet as well as across its thickness.
    part = Part()
    # Concentrate rows near the perimeter before rounding each corner.
    def spacing(i, n):
        t = i/n
        return t - .68*sin(2*pi*t)/(2*pi)

    cols = 34
    for j in range(rows+1):
        v = lerp(low, high, spacing(j, rows))
        strip = []
        for i in range(cols+1):
            u = spacing(i, cols)
            radius = 6.8 if v < .05 or v > .95 else 2.6
            du = max(0, radius-min(u,1-u)*216)
            dv = max(0, radius-min(v-low,high-v)*370)
            if du and dv:
                f = 1-max(du,dv)/sqrt(du*du+dv*dv)
                u += (1 if i < cols/2 else -1)*du*f/216
                vv = v + (1 if j < rows/2 else -1)*dv*f/370
            else:
                vv = v
            x,y,z = panel(u,vv)
            if slim and side > 0 and low == 0:
                x = drive_width(u,vv)
            strip.append((side*x, y, z))
        for offset in (0, 2.6):
            part.verts.extend((x-side*offset,y,z) for x,y,z in strip)
    stride = cols+1
    for j in range(rows):
        for i in range(cols):
            a = j*2*stride+i
            for b in (a, a+stride):
                part.faces.append((b,b+1,b+2*stride+1,b+2*stride))
        for i in (0,cols):
            a = j*2*stride+i
            part.faces.append((a,a+stride,a+3*stride,a+2*stride))
    for j in (0, rows):
        for i in range(cols):
            a = j*2*stride+i
            part.faces.append((a,a+1,a+stride+1,a+stride))
    return part


# Curved ribbon emblem on the rear corner of the left cover. Cut through the
# actual panel so the edge and dark inner skin remain visible at grazing angles.
def emblem(shell):
    tool = Part()
    backing = Part()
    paths = [
        [(-3.4,11), (2.8,9.1), (5.2,8), (6.5,6.6), (7,4.8), (7,1.7),
         (6.5,.35), (5.5,-.4), (4.2,-.45), (3.1,0), (3.1,5.6),
         (2.8,6.5), (2.1,6.8), (1.6,6.3), (1.6,-9.4), (-3.4,-7.8)],
        [(-4.3,1.6),(-12,-1.2),(-13.8,-2.3),(-14,-3.1),(-13.2,-4),
         (-10.8,-4.9),(-8,-5.5),(-4.3,-5.1),(-4.3,-3.1),(-7.5,-4),
         (-9.3,-3.9),(-9.8,-3.5),(-9.3,-3),(-4.3,-1.25)],
        [(2.5,-2.4),(6.1,-1.5),(9,-1.5),(12.4,-2.2),(14,-3.1),(14.2,-4),
         (13.4,-4.8),(11.5,-5.7),(2.5,-8.9),(2.5,-6.1),(9.3,-3.95),
         (9.7,-3.5),(9.1,-3.15),(7.5,-3.1),(5.6,-3.65),(2.5,-4.7)],
    ]
    for path in paths:
        tool.loft([[(x, 78-u, 339-shorter+v) for u,v in path] for x in (-40,-15)])
    cut(shell, tool, bevel_edges=False)
    backing.box(-20, 78, 339-shorter, 1, 31, 24).build('emblem-liner', dark)


if slim:
    gloss = finish('Gloss white · upper panels', (.94,.95,.97), .145)

for side, label in [(-1, 'left'), (1, 'right')]:
    skin(side, 0, .632 if slim else .568, 42 if slim else 32).build(label+'-lower-white-cover', white, .88, 4)
    upper_finish = gloss if slim else white
    upper = skin(side, .646 if slim else .652, 1, 23).build(label+'-upper-white-cover', upper_finish, .74, 4)
    if side < 0:
        emblem(upper)
    if slim:
        rings = []
        for k in range(35):
            x,y,z = panel(k/34, .639)
            rings.append([(side*(x-dx),y,z+dz) for dx,dz in
                          [(1.8,-3.2),(1.8,3.2),(9,3.2),(9,-3.2)]])
        Part().loft(rings).build(label+'-slim-seam',piano,.45)
        continue
    for i in range(3):
        # Individual tapered fins with open gaps and a deep common plenum.
        rings = []
        for k in range(33):
            u = k/32
            x,y,z = panel(u, .581 + i*.028)
            y += 3.3 - 5*u
            reach = 9 + 4*sin(pi*u)
            rings.append([(side*(x-dx), y, z+dz) for dx,dz in
                          [(0,.1),(.45,1.25),(3,1.55),(reach,1.6),(reach,-2.9),(3,-1.6),(.5,-1.05)]])
        Part().loft(rings).build(f'{label}-airflow-slit-{i+1}', fins, .26, 2)

def nose(v):
    return -106.6 + 9.2*sin(pi*v)


def half(v):
    return (9.1 + 2*v + 15.5*v*v) if slim else 10.35 + 1.8*v + 17.4*v*v


# Black centre: recessed structural tub with a separate U-shaped top, running
# under the overhanging front edge. Neither rear nor front is a cylinder.
def roof(u, t):
    return 380 - shorter - 31*u + 5*sin(pi*u) - 7.4*(1-t*t)


tub = []
hood = []
for i in range(37):
    u = i/36
    top_w = lerp(28.1, 12.4, u) + 7*sin(pi*u)
    top_y = lerp(nose(.96)+4.2, 98, u)
    cap = [(top_w*t, top_y, roof(u,t)) for j in range(21) for t in [j/10-1]]
    hood.append(cap + [(x,y,z-5.2) for x,y,z in reversed(cap)])
    section = []
    for j in range(23):
        t = j/22
        v = .002 + .919*t
        x = width(u,v) - 7.1
        y = lerp(nose(v)+7.2, 95.5-3.3*v, u)
        z = lerp(8.2+1.85*u, roof(u,0)-3.2, t)
        section.append((x,y,z))
    tub.append(section + [(-x,y,z) for x,y,z in reversed(section)])
Part().loft(tub).build('black-center-chassis',dark,.6)
Part().loft(hood).build('concave-crown',piano,.44)

front = []
rails = Part()
guides = Part()
for i in range(65):
    t = i/64
    v = t*.96
    y = nose(v)
    w = half(v)
    z = lerp(8,380-shorter,t)
    row = [(w*s,y+.48*s*s,z-7.4*(1-s*s)*t**10) for k in range(21) for s in [k/10-1]]
    front.append(row + [(x,y0+8.4,z0-1.55*t) for x,y0,z0 in reversed(row)])
Part().loft(front).build('front-piano-black', piano, .52, 4)

for side in (-1,1):
    rail = []
    light = []
    for i in range(65):
        t = i/64
        v = t*.96
        w = half(v)
        y = nose(v)
        z = 8+(372-shorter)*t
        rail.append([(side*(w+a),y+b,z) for a,b in [(-.1,.5),(1.8,.72),(1.8,12),(-.1,12)]])
        # A tapered diffuser, fading into its bezel below the collar.
        strength = min(1,t*18,(1-t)*5)
        if strength > 0:
            light.append([(side*(w+.68+a*strength),y+.5+b,z)
                          for a,b in [(-.52,0),(.52,0),(.52,.84),(-.52,.84)]])
    rails.loft(rail)
    guides.loft(light)
rails.build('fascia-reveal',satin,.24,2)
guides.build('twin-light-guides',blue,.06,2)

blades = Part()
for side in (-1,1):
    for j in range(37):
        v = .051+j*.0245
        if (not slim and .56 < v < .656) or (slim and side == 1 and v < .63):
            continue
        rings = []
        for u in (.019,.069,.135):
            x,y,z = panel(u,v)
            a = half(v)+.55
            b = x-2.37
            z += u*34
            rings.append([(side*r,y,z+dz) for r,dz in [(a,0),(b,0),(b,1.5),(a,1.5)]])
        blades.loft(rings)
    for i in range(22):
        u = .048+i*.043
        top_w = lerp(27.5,12.4,u)+7*sin(pi*u)
        y = lerp(nose(.95)+4.3,98,u)
        z = roof(u,1)-2
        # Follow the flare down the full depth of each vane. A rectangular
        # fin here pierces the thin outer wall just below the collar.
        levels = []
        for h in [z-26, z-13, z]:
            v = (h-panel(u,0)[2])/(panel(u,1)[2]-panel(u,0)[2])
            x = width(u,v)-2.15
            levels.append([(side*r, y+b, h) for r,b in
                           [(top_w-1,-.78),(x,-.78),(x,.78),(top_w-1,.78)]])
        blades.loft(levels)
blades.build('wraparound-intake-vanes',satin,.29,2)

# Connector inserts face toward -Y at the front and +Y at the rear. Each socket
# has a continuous liner, recessed tongue and contacts behind the lip.
sleeves, plugs, contacts, legends = Part(), Part(), Part(), Part()
openings = Part()


def socket(x,y,z,outline,wall,sign):
    sleeve = []
    for scale,d in [(1,0),(1,4.6),(wall,4.6),(wall,0)]:
        sleeve.append([(x+dx*scale,y-sign*d,z+dz*scale) for dx,dz in outline])
    sleeves.loft(sleeve,loop=True)
    plugs.face(x,y-sign*4.5,z,outline,-sign*.9)


if slim:
    # Bridge the drive cover to the centre reveal. The slot is a through-cut,
    # with a second recessed baffle and a separate inset eject key.
    drive = []
    for i in range(57):
        v = .004+.624*i/56
        x,y,z = panel(0,v)
        inner = half(v)+1.95
        outer = drive_width(0,v)-1.4
        drive.append([(a,y+b,z) for a,b in
                      [(inner,.95),(outer,.95),(outer,5.8),(inner,5.8)]])
    fascia = Part().loft(drive).build('slim-drive-fascia',white,.52)
    cut(fascia,Part().face(32,-112,92,rounded(6.4,137,2.8,12),28))
    slot = Part().face(32,-100.6,92,rounded(6.34,137,2.78),12)
    for i,(x,y,z) in enumerate(slot.verts):
        slot.verts[i] = (x,y+9.2*sin(pi*(z-7)/height),z)
    slot.box(30,-37,88,24,101,142)
    slot.build('slim-optical-drive-opening',dark,.28)
    Part().face(32,-106.2,29.7,rounded(5.1,9.8,1.35),8).build('disc-eject',silver,.28)
    Part().face(32,-106.24,30,[(-1.55,-.7),(1.55,-.7),(0,1.5)],.1).box(
        32,-106.21,28.65,3.1,.1,.32).build('disc-eject-symbol',satin)

for z in (101,121):
    y = nose((z-8)/height)
    openings.face(0,y-2,z,rounded(4.4,10.1,2.12),13)
    socket(0,y+.68,z,rounded(3.38,9.05,1.67,10),.86,-1)
    plugs.box(0,y+3.25,z,.65,4.2,6.45)
    for j in range(12):
        for side in (-1,1):
            contacts.box(.34*side,y+2.55,z-2.75+j*.5,.065,1.85,.22)
y = nose(33/height)
openings.face(0,y-2,41,rounded(2.9,14,1.4),13)
cut(objects['front-piano-black'], openings)
plugs.face(0,y+.72,41,rounded(2.83,13.85,1.36),8)
Part().face(0,y-.24,41,rounded(2.14,13,1.05),2).build('power-switch',fins,.14)
# Power symbol and small USB trident on the fascia.
def stroke(points, thick=.14):
    rings = []
    for i,(x,z) in enumerate(points):
        a,b = points[max(0,i-1)],points[min(len(points)-1,i+1)]
        dx,dz = b[0]-a[0],b[1]-a[1]
        length = sqrt(dx*dx+dz*dz)
        y = nose((z-8)/height)-.09
        rings.append([(x+dz*k/length,y+d,z-dx*k/length)
                      for k,d in [(-thick,0),(thick,0),(thick,.13),(-thick,.13)]])
    legends.loft(rings)


stroke([(1.43*sin(a),29.2+1.43*cos(a)) for a in [.55+i*(2*pi-1.1)/30 for i in range(31)]],.105)
stroke([(0,29.3),(0,31.2)],.115)
stroke([(0,88),(0,94)],.095)
stroke([(-.64,93),(0,94),(.64,93)],.13)
stroke([(0,89.5),(-1.14,90.5),(-1.14,91.9)],.09)
stroke([(0,90.25),(1.13,91.24),(1.13,92.4)],.09)
legends.build('front-symbols',ink)

# Rear exhaust is a bank of individual swept slats flanking the offset I/O rail.
vent = Part()
for i in range(30 if slim else 33):
    z = 24+i*9.5
    v = (z-8)/(352-shorter)
    span = width(1,v)-3.55
    for side in (-1,1):
        gap = 12 if z<46 else 1
        start = (-5.8+side*10) if 76<z<193 else side*gap
        end = side*span
        rings = []
        for t in (0,.25,.5,.75,1):
            x = lerp(start,end,t)
            k = (x/span)**2
            y = 106-3.3*v-1.9*k
            h = z-2.6*k
            rings.append([(x,b,c) for b,c in [(y,h),(y,h+1.65),(y-16,h+4),(y-16,h+1.2)]])
        vent.loft(rings)
vent.build('rear-ports-and-exhaust',fins,.38,2)

back = Part().box(-5.8,100.4,136,20.6,13.2,114)
back.box(0,100.45,29,24.6,13.9,36)
back.box(0,100.2,340.5-shorter,29,11,18)
plugs.box(0,94,341-shorter,12,2,7)
back.box(0,97.2,63,2.6,13.8,33)
back.box(0,97.2,263.5-shorter/2,2.6,11,141-shorter)
# The plate artwork is embedded in both outputs. Planar projection is mirrored
# in X because the markings are read from behind the console.
panel_mat = satin.copy()
panel_mat.name = 'Rear I/O · screen print'
tree = panel_mat.node_tree
image = tree.nodes.new('ShaderNodeTexImage')
image.image = bpy.data.images.load(str(out/f'{model_id}-io.png'))
image.image.pack()
image.location = (-600, 260)
shader = next(n for n in tree.nodes if n.type == 'BSDF_PRINCIPLED')
tree.links.new(image.outputs['Color'],shader.inputs['Base Color'])
plate = back.build('connector-fascia', panel_mat, .42)
uvs = plate.data.uv_layers.new()
for loop in plate.data.loops:
    x,y,z = plate.data.vertices[loop.vertex_index].co
    uvs.data[loop.index].uv = ((4.5-1000*x)/20.6,(1000*z-79)/114) if .078 < z < .194 and y > .106 else (.02,.02)

holes = Part()
usb_levels = (154,175) if slim else (96,117)
lan_z, hdmi_z = (129,96) if slim else (140,173)
for z in usb_levels:
    holes.face(-5.8,91,z,rounded(7.7,15.5,.9),20)
    socket(-5.8,106.5,z,rounded(6.3,14,.48),.91,1)
    plugs.box(-7.1,104.3,z,1.54,4.4,11.8)
    for i in range(4):
        contacts.box(-6.25,103.9,z-3.75+i*2.5,.16,2.5,1.1)
lan = [(-6,-6.9),(4,-6.9),(4,-3.6),(6,-3.6),(6,3.6),(4,3.6),(4,6.9),(-6,6.9)]
hdmi = [(-3.1,-5.1),(-1.2,-7.3),(3.1,-7.3),(3.1,7.3),(-1.2,7.3),(-3.1,5.1)]
for z, path in [(lan_z,lan),(hdmi_z,hdmi)]:
    path = [(-x, h) for x,h in path]  # viewed from +Y
    holes.face(-5.8,91,z,[(x*1.12,h*1.12) for x,h in path],20)
    socket(-5.8,106.5,z,path,.91,1)
plugs.box(-5.8,104.4,hdmi_z,1.02,3.8,10.5)
for i in range(8):
    contacts.box(-1.2,103.6,lan_z-3.5+i,.65,3.8,.46)
for i in range(10):
    contacts.box(-6.4,104,hdmi_z-4.5+i,.2,2.8,.28)
# Two connected lobes form the figure-eight AC socket.
ac_path = [(4.35*cos(a), sign*4 + 4.35*sin(a)) for sign in (1,-1)
           for i in range(25) for a in [-.58 + i*(pi+1.16)/24 + (pi if sign < 0 else 0)]]
holes.face(0,90,29,ac_path,21)
plugs.face(0,101,29,rounded(11.4,19.1,2),1.4)
for z in (24.9,33.1):
    sleeves.face(0,101.4,z,circle(1.18),5.12)
holes.face(0,91,341-shorter,rounded(7.4,3.7,1.6),20)
cut(objects['connector-fascia'],holes)
sleeves.build('nickel-socket-liners',silver,.07,2)
plugs.build('socket-insulators',dark,.075,2)
contacts.build('connector-pins',gold)

# Open circular steel stand and a narrow recessed supporting saddle.
ring = Part()
ring.loft([[(r*cos(a),r*sin(a),z) for a in [2*pi*i/144 for i in range(144)]]
           for r,z in [(87,0),(87,3.4),(80.5,3.4),(80.5,0)]],loop=True)
ring.build('display-stand',chrome,.68,4)
foot = Part()
foot.loft([[(x,y,z) for x,y in rounded(w,d,13,12)] for w,d,z in [(49,169,0),(49,169,3),(43,155,8.6)]])
foot.build('stand-saddle',satin,.59)

# Preserve native, editable quad surfaces and hidden cutting tools for revision.
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        space = area.spaces.active
        space.region_3d.view_distance = .69
        space.region_3d.view_location = (0,0,.2)
        space.region_3d.view_rotation = Vector((.54,1,-.22)).to_track_quat('-Z','Y')
        space.shading.color_type = 'MATERIAL'
        space.overlay.show_overlays = False
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out/f'{model_id}.blend'))
bpy.ops.export_scene.gltf(filepath=str(out/f'{model_id}.glb'),export_format='GLB',
                          use_renderable=True, export_apply=True, export_yup=True)
