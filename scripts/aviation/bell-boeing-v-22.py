"""Bell Boeing MV-22B Osprey

Exterior study. Metric stations measured aft from the nose datum.
The tilt/translation is a display sequence. All features are editable
geometry. No flight model, rotor dynamics or internal mechanisms.
"""

from math import sin, cos, tan, asin, acos, atan2, sqrt, hypot, pi, tau, radians, degrees, exp, floor, ceil
from mathutils import Vector, Matrix, Quaternion

LENGTH = 17.47
SPAN = 25.8
HEIGHT = 6.7
DATUM = (0, LENGTH/2, 0)
X = (1, 0, 0)
Y = (0, 1, 0)
Z = (0, 0, 1)
SIDES = (-1, 1)


RADIUS = 5.8
CENTER = SPAN*.5-RADIUS
LIFT = 2.73
LIFT_PATH = [0.,0.,.103,0.,.326,1.,1.,1.]
TILT_PATH = [0.,0.,.362,0.,.951,1.,1.,1.]
HATCH_PATH = [0.,0.,.082,1.,.159,1.,.319,0.,1.,0.]

# Exterior photogrammetry stations rounded to centimetres. The lower
# fuselage flattens across the cabin, with compound curves fore and aft.
NECK = 3.08
BROW = 2.915
KEEL = .503
HINGE = 10.378
SILL = .78
GATE = 13.238
CLEAR_X = .924
PORTLIGHTS = ((-1,3.921,2.132),(1,5.085,2.128),(-1,8.746,2.172),(1,8.746,2.172))
MAIN = (2.018,8.92,.318)
NOSE = (0.,1.208,.203)
PIVOT = (CENTER,6.439,3.659)
MAST = (CENTER,6.762,6.203)
TAIL_X = 2.691

BAY_FRONT = 8.309
BAY_BACK = 9.571
BAY_LIP = .861

# Display angles. Root-to-tip hinge slope puts both split flaperons
# on the same straight line while retaining wing dihedral and sweep.
HINGE_DELTA = (-.118,.0546)
FLAP_ANGLE = 73.5
FLAP_STATIONS = ((1.361,3.823),(3.874,6.179))

# Cosmetic retraction stages inferred from stowed and parked views.
# Their order and travel are chosen to fit this model's visual cutouts.
MAIN_SHIFT = .333
MAIN_RISE = .724
NOSE_PIN = (.0,1.229,.782)
NOSE_SWING = 94.
NOSE_GATE_ANGLE = 89.
OUTER_GATE_ANGLE = 121.
INNER_GATE_ANGLE = 114.
# Assembly helpers

def mix(a, b, t):
    return a + (b-a)*t

def clamp(t):
    return max(0., min(1., t))

def ease(t):
    t = clamp(t)
    return t*t*(3-2*t)

def fade(x, a, b):
    return ease((x-a)/(b-a))

def seq(a, b, n):
    return [a+(b-a)*j/n for j in range(n+1)]

def steps(a, b, n=8):
    return [a+(b-a)*(.5-.5*cos(pi*j/n)) for j in range(n+1)]

def span(a, segments):
    points = [a]
    for b, n in segments:
        points.extend(seq(a, b, n)[1:])
        a = b
    return points

def interval(x, knots):
    left, right = 0, len(knots)-1
    while right > left+1:
        k = (left+right)//2
        if x < knots[k][0]:
            right = k
        else:
            left = k
    a, b = knots[left], knots[right]
    return left, clamp((x-a[0])/(b[0]-a[0]))

def piece(x, knots, col=1):
    j, t = interval(x, knots)
    return mix(knots[j][col], knots[j+1][col], t)

def tangent(v1, v2):
    return 0. if v1*v2 <= 0 else 2*v1*v2/(v1+v2)

def loft(x, knots, col=1):
    # Monotone Hermite interpolation, preserving maxima at design stations.
    j, t = interval(x, knots)
    a, b = knots[j], knots[j+1]
    h, d = b[0]-a[0], b[col]-a[col]
    if d == 0:
        return a[col]
    ma, mb = d, d
    if j:
        p = knots[j-1]
        ma = h*tangent((a[col]-p[col])/(a[0]-p[0]), d/h)
    if j+2 < len(knots):
        p = knots[j+2]
        mb = h*tangent((p[col]-b[col])/(p[0]-b[0]), d/h)
    return a[col] + t*ma + t*t*(3*d-2*ma-mb+t*(ma+mb-2*d))

def paint(key, name, color, metal, rough, alpha=1., light=0.):
    rgb = []
    for j in (0, 2, 4):
        c = int(color[j:j+2],16)/255.
        rgb.append(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = [*rgb, alpha]
    mat.metallic, mat.roughness = metal, rough
    params = mat.node_tree.nodes.get('Principled BSDF').inputs
    params['Base Color'].default_value = [*rgb, 1.]
    params['Metallic'].default_value = metal
    params['Roughness'].default_value = rough
    if alpha < 1.:
        params['Alpha'].default_value = alpha
        mat.surface_render_method = 'BLENDED'
    if light > 0.:
        params['Emission Color'].default_value = [*rgb, 1.]
        params['Emission Strength'].default_value = light
    materials[key] = mat

def batch():
    return ([], [], [], [])

def element(part, name, mesh, at=None, parent=None):
    o = bpy.data.objects.new(name, mesh)
    o['part'] = part
    scene.collection.objects.link(o)
    if parent is None:
        parent = component('pose')
    o.parent = parent
    if at is not None:
        delta = Vector(at)-Vector(DATUM)
        ancestor = parent
        while ancestor != root:
            delta -= ancestor.location
            ancestor = ancestor.parent
        o.location = delta
    return o

def group(part, name, at, parent=None):
    return element(part, name, None, at, parent)

def linked(master, at, parent=None):
    return element(master['part'], master.name, master.data, at, parent)

def joint(o, kind, direction, angle, travel=None):
    o['motion'] = kind
    o['axis'] = list(Vector(direction).normalized())
    o['degrees'] = float(angle)
    if kind=='rise':
        o['sequence'] = list(LIFT_PATH)
    if kind=='tilt':
        o['sequence'] = list(TILT_PATH)
    if kind=='hatch':
        o['sequence'] = list(HATCH_PATH)
    if travel is not None:
        o['travel'] = list(travel)
    return o

def component(part):
    return next(obj for obj in scene.objects if obj.get('part') == part)

def assemble(s, part, name, at=None, parent=None):
    verts, faces, keys, normals = s
    if not faces:
        raise ValueError('Empty component ' + part)
    mesh = bpy.data.meshes.new(name)
    o = element(part, name, mesh, at, parent)
    origin = Vector(DATUM)
    ancestor = o
    while ancestor != root:
        origin += ancestor.location
        ancestor = ancestor.parent
    if origin.length_squared > 1.e-12:
        ox, oy, oz = origin
        verts = [(x-ox, y-oy, z-oz) for x, y, z in verts]
    mesh.from_pydata(verts, [], faces)
    slots = {}
    for k in keys:
        if k not in slots:
            slots[k] = len(slots)
            mesh.materials.append(materials[k])
    if len(slots) > 1:
        mesh.polygons.foreach_set('material_index', [slots[k] for k in keys])
    mesh.polygons.foreach_set('use_smooth', normals)
    mesh.update()
    return o

def poly(s, key, pts, flip=False, smooth=False):
    v, f, m, n = s
    k = len(v)
    v.extend(pts)
    face = list(range(k, len(v)))
    f.append(face[::-1] if flip else face)
    m.append(key)
    n.append(smooth)

def surface(s, key, rows, wrap=False, flip=False, smooth=True):
    # Rows run along u. The default winding faces du cross dv.
    v, f, m, n = s
    cols = len(rows[0])
    stride = cols if wrap else cols-1
    a = len(v)
    v.extend(rows[0])
    for row in rows[1:]:
        if len(row) != cols:
            raise RuntimeError('Inconsistent rail divisions')
        b = len(v)
        v.extend(row)
        if flip:
            f.extend((a+i, b+i, b+i+1, a+i+1) for i in range(cols-1))
            if wrap:
                f.append((b-1, b+cols-1, b, a))
        else:
            f.extend((a+i, a+i+1, b+i+1, b+i) for i in range(cols-1))
            if wrap:
                f.append((b-1, a, b, b+cols-1))
        a = b
    count = (len(rows)-1)*stride
    m.extend([key]*count)
    n.extend([smooth]*count)

def basis(axis):
    w = Vector(axis).normalized()
    u = Vector(X if abs(w.x)<.9 else Y)
    v = w.cross(u).normalized()
    return v.cross(w), v, w

def revolve(s, key, at, axis, profile, n=48, caps=False, smooth=True, phase=0.):
    # Profile points are (axial offset, radius) in winding order.
    u, v, w = basis(axis)
    p = Vector(at)
    ring = [cos(a+phase)*u+sin(a+phase)*v for a in seq(0,tau,n)[:-1]]
    rows = []
    for z, r in profile:
        c = p+w*z
        rows.append([c+d*r for d in ring])
    surface(s, key, rows, True, smooth=smooth)
    if caps:
        poly(s, key, rows[0], True)
        poly(s, key, rows[-1])

def rod(s, key, a, b, r, n=24, edge=0., r2=None, smooth=True):
    d = Vector(b)-Vector(a)
    l = d.length
    if l < .000001:
        return
    if r2 is None:
        r2 = r
    h = min(edge, l*.45, r*.72, r2*.72)
    prof = [(0.,r),(l,r2)]
    if h > 0.:
        prof = [(0.,r-h),(.29*h,r-.29*h),(h,r),(l-h,r2),(l-.29*h,r2-.29*h),(l,r2-h)]
    revolve(s,key,a,d,prof,n,True,smooth)

def pin(s, key, at, axis, r, depth, n=16, edge=0.):
    d = Vector(axis).normalized()*(depth*.5)
    c = Vector(at)
    rod(s,key,c-d,c+d,r,n,edge,smooth=n>8)

def torus(s, key, at, axis, r, thickness, n=48, m=10):
    revolve(s, key, at, axis, [(thickness*sin(a), r+thickness*cos(a)) for a in seq(0,tau,m)], n)

def bead(s, key, at, size, n=24, m=14):
    p = Vector(at)
    ax, ay, az = size
    dirs = [(ax*cos(a),ay*sin(a)) for a in seq(0,tau,n)[:-1]]
    rows = []
    for theta in seq(-1.567,1.567,m):
        h, c = az*sin(theta), cos(theta)
        rows.append([p+Vector((x*c,y*c,h)) for x, y in dirs])
    surface(s,key,rows,True)
    poly(s,key,rows[0],True)
    poly(s,key,rows[-1])

def tube(s, key, path, r, n=10, loop=False, caps=True):
    # Parallel-transported profile keeps visible tubing smooth around bends.
    pts = [Vector(p) for p in path]
    if loop and (pts[0]-pts[-1]).length < .000001:
        pts.pop()
    if len(pts) < 2:
        return
    circle = [(cos(a)*r,sin(a)*r) for a in seq(0,tau,n)[:-1]]
    rows = []
    last = len(pts)-1
    for j, p in enumerate(pts):
        a = pts[j-1] if j or loop else p
        b = pts[j+1] if j < last else (pts[0] if loop else p)
        d = (b-a).normalized()
        if j == 0:
            u, v, w = basis(d)
        else:
            v = d.cross(u).normalized()
            u = v.cross(d)
        rows.append([p+u*x+v*y for x,y in circle])
    if loop:
        rows.append(rows[0])
    surface(s,key,rows,True)
    if not loop and caps:
        poly(s,key,rows[0],True)
        poly(s,key,rows[-1])

def bezier(a,b,c,d,n=18):
    p,q,r,t = Vector(a),Vector(b),Vector(c),Vector(d)
    out = []
    for f in seq(0.,1.,n):
        h = 1-f
        out.append(h*h*h*p+3*h*h*f*q+3*h*f*f*r+f*f*f*t)
    return out

def fillet(a, b, r, n=4):
    corners = []
    r = min(r,a*.999,b*.999)
    if r <= 0.:
        return [(-a,-b),(a,-b),(a,b),(-a,b)]
    for i,(x,y) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        for phase in seq(i*pi/2,(i+1)*pi/2,n):
            corners.append((x*(a-r)+r*cos(phase), y*(b-r)+r*sin(phase)))
    return corners

def block(s, key, at, size, r=0., edge=0., orient=None, n=4):
    # Machined plate with radius in the local XY plane and rolled ends.
    ax, ay, az = [d*.5 for d in size]
    p = Vector(at)
    e = min(edge,ax*.85,ay*.85,az*.99)
    if orient is None:
        u,v,w = Vector(X),Vector(Y),Vector(Z)
    else:
        u,v,w = [Vector(d).normalized() for d in orient]
    lev = [(-az,0.),(az,0.)]
    if e > 0.:
        lev = [(-az,e),(-az+.29*e,.29*e),(-az+e,0.),(az-e,0.),(az-.29*e,.29*e),(az,e)]
    rows = []
    for z, bevel in lev:
        c = p + w*z
        arc = max(r-bevel,r*.075)
        rows.append([c+u*x+v*y for x,y in fillet(ax-bevel,ay-bevel,arc,n)])
    rev = u.cross(v).dot(w) < 0.
    surface(s,key,rows,True,rev,r>0.)
    poly(s,key,rows[0],not rev)
    poly(s,key,rows[-1],rev)

def extrude(s,key,pts,vector):
    d = Vector(vector)
    upper = [Vector(p)+d for p in pts]
    rev = mathutils.geometry.normal(pts).dot(d)<0.
    surface(s,key,[pts,upper],True,rev,False)
    poly(s,key,pts,not rev)
    poly(s,key,upper,rev)

def ladder(s,key,edges,flip=False):
    surface(s,key,edges,flip=flip,smooth=False)

def path_xy(commands):
    # Compact, editable control polygons. Each pair is in the drawing plane.
    path = []
    for part in commands.split('/'):
        pairs = part.split()
        curve = pairs[0] in ('Q','C')
        if curve:
            pairs = pairs[1:]
        pts = [tuple(float(v) for v in pair.split(',')) for pair in pairs]
        if not curve:
            path.extend(pts)
            continue
        a = path[-1]
        b,c = pts[:2]
        d = pts[-1]
        length = hypot(a[0]-b[0],a[1]-b[1])+hypot(b[0]-c[0],b[1]-c[1])+hypot(c[0]-d[0],c[1]-d[1])
        count = max(4,min(18,ceil(length/9)))
        for t in seq(0.,1.,count)[1:]:
            s = 1.-t
            if len(pts)==2:
                p = [a[j]*s*s+2*b[j]*s*t+c[j]*t*t for j in range(2)]
            else:
                p = [a[j]*s**3+3*b[j]*s*s*t+3*c[j]*s*t*t+d[j]*t**3 for j in range(2)]
            path.append(p)
    return path

def paint_bands(drawings, spacing):
    # Resolve intersections in 2D first. Each visible cell becomes one
    # piece of vector enamel, even where several contours overlap.
    edges,levels,output = [],set(),[]
    for i,(key,pts) in enumerate(drawings):
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]+pts[:1]):
            if y0>y1:
                x0,y0,x1,y1 = x1,y1,x0,y0
            if y1-y0 < 1.e-6:
                continue
            levels.add(y0)
            levels.add(y1)
            k = (x1-x0)/(y1-y0)
            edges.append((y0,y1,k,x0-y0*k,i))
    edges.sort()
    active = []
    for low,high,k,b,index in edges:
        active = [e for e in active if e[0] > low]
        for end,m,d in active:
            if abs(k-m)>1.e-7:
                y = (d-b)/(k-m)
                if low<y<min(end,high):
                    levels.add(y)
        active.append((high,k,b))
    marks = sorted(levels)
    j = 0
    active = []
    for a,b in zip(marks,marks[1:]):
        if b-a<.00033:
            continue
        h = (a+b)*.5
        while j<len(edges) and edges[j][0]<=h:
            active.append(edges[j])
            j += 1
        active = [e for e in active if e[1]>h]
        hits = sorted((k*h+d,i,k*a+d,k*b+d) for start,end,k,d,i in active)
        filled = set()
        top = -1
        xa,xb = 0.,0.
        for xx,i,ya,yb in hits:
            if i in filled:
                filled.remove(i)
            else:
                filled.add(i)
            front = max(filled) if filled else -1
            if front==top:
                continue
            if top>=0 and ya+yb-xa-xb>.003:
                n = max(1,ceil(max(ya-xa,yb-xb)/spacing))
                for f in range(n):
                    x0,x1 = mix(xa,ya,f/n),mix(xa,ya,(f+1)/n)
                    x2,x3 = mix(xb,yb,(f+1)/n),mix(xb,yb,f/n)
                    if x1-x0<.001:
                        points = [(x0,a),(x2,b),(x3,b)]
                    elif x2-x3<.001:
                        points = [(x0,a),(x1,a),(x2,b)]
                    else:
                        points = [(x0,a),(x1,a),(x2,b),(x3,b)]
                    output.append((drawings[top][0],points))
            top,xa,xb = front,ya,yb
    return output

def stencil_paths():
    # Original squared-off airframe alphabet drawn on a 10 by 14 grid.
    # Positive contours precede counterforms. Units increase upwards.
    return {
        'A':'0,0 3.5,14 6.5,14 10,0 7.35,0 6.55,3.48 3.45,3.48 2.65,0|3.93,5.77 5,10.73 6.07,5.77',
        'B':'0,0 0,14 7.8,14 10,11.8 10,8.35 8.56,7 10,5.65 10,2.25 7.75,0|2.55,8.19 6.59,8.19 7.48,9.08 7.48,10.79 6.59,11.68 2.55,11.68|2.55,2.32 6.59,2.32 7.48,3.21 7.48,4.91 6.59,5.81 2.55,5.81',
        'C':'0,2.28 0,11.72 2.28,14 7.72,14 10,11.72 10,9.62 7.49,9.62 7.49,10.7 6.58,11.62 3.42,11.62 2.51,10.7 2.51,3.3 3.42,2.38 6.58,2.38 7.49,3.3 7.49,4.38 10,4.38 10,2.28 7.72,0 2.28,0',
        'D':'0,0 0,14 7.38,14 10,11.38 10,2.62 7.38,0|2.57,2.4 6.3,2.4 7.45,3.56 7.45,10.44 6.3,11.6 2.57,11.6',
        'E':'0,0 0,14 9.66,14 9.66,11.59 2.58,11.59 2.58,8.21 8.63,8.21 8.63,5.8 2.58,5.8 2.58,2.41 9.66,2.41 9.66,0',
        'F':'0,0 0,14 9.66,14 9.66,11.59 2.58,11.59 2.58,8.21 8.63,8.21 8.63,5.8 2.58,5.8 2.58,0',
        'G':'0,2.28 0,11.72 2.28,14 7.72,14 10,11.72 10,9.66 7.48,9.66 7.48,10.7 6.58,11.62 3.42,11.62 2.52,10.7 2.52,3.3 3.42,2.38 6.58,2.38 7.48,3.3 7.48,5.43 4.9,5.43 4.9,7.8 10,7.8 10,2.28 7.72,0 2.28,0',
        'H':'0,0 0,14 2.54,14 2.54,8.2 7.46,8.2 7.46,14 10,14 10,0 7.46,0 7.46,5.8 2.54,5.8 2.54,0',
        'I':'1.51,0 1.51,2.22 3.66,2.22 3.66,11.78 1.51,11.78 1.51,14 8.49,14 8.49,11.78 6.34,11.78 6.34,2.22 8.49,2.22 8.49,0',
        'J':'0,2.28 0,4.86 2.52,4.86 2.52,3.3 3.42,2.38 6.32,2.38 7.22,3.3 7.22,14 9.74,14 9.74,2.28 7.46,0 2.28,0',
        'K':'0,0 0,14 2.53,14 2.53,7.89 7.06,14 10.04,14 5.55,7.93 10.25,0 7.18,0 3.91,5.83 2.53,4.05 2.53,0',
        'L':'0,0 0,14 2.59,14 2.59,2.44 9.83,2.44 9.83,0',
        'M':'0,0 0,14 2.37,14 5,7.69 7.63,14 10,14 10,0 7.53,0 7.53,8.44 5.55,3.8 4.45,3.8 2.47,8.44 2.47,0',
        'N':'0,0 0,14 2.29,14 7.5,5.09 7.5,14 10,14 10,0 7.71,0 2.5,8.91 2.5,0',
        'O':'0,2.28 0,11.72 2.28,14 7.72,14 10,11.72 10,2.28 7.72,0 2.28,0|2.52,3.3 2.52,10.7 3.42,11.62 6.58,11.62 7.48,10.7 7.48,3.3 6.58,2.38 3.42,2.38',
        'P':'0,0 0,14 7.71,14 10,11.71 10,7.67 7.71,5.38 2.57,5.38 2.57,0|2.57,7.75 6.61,7.75 7.49,8.66 7.49,10.71 6.61,11.62 2.57,11.62',
        'Q':'0,2.28 0,11.72 2.28,14 7.72,14 10,11.72 10,2.87 9.3,2.16 10.5,.8 8.98,-.57 7.72,.55 7.17,0 2.28,0|2.52,3.3 2.52,10.7 3.42,11.62 6.58,11.62 7.48,10.7 7.48,4.26 6.19,5.56 4.72,4.13 6.4,2.38 3.42,2.38',
        'R':'0,0 0,14 7.71,14 10,11.71 10,7.67 7.71,5.38 7.12,5.38 10.14,0 7.23,0 4.3,5.38 2.57,5.38 2.57,0|2.57,7.75 6.61,7.75 7.49,8.66 7.49,10.71 6.61,11.62 2.57,11.62',
        'S':'0,2.28 0,4.64 2.51,4.64 2.51,3.3 3.42,2.38 6.58,2.38 7.49,3.3 7.49,4.97 6.58,5.85 2.25,5.85 0,8.1 0,11.72 2.28,14 7.72,14 10,11.72 10,9.36 7.49,9.36 7.49,10.7 6.58,11.62 3.42,11.62 2.51,10.7 2.51,9.03 3.42,8.15 7.75,8.15 10,5.9 10,2.28 7.72,0 2.28,0',
        'T':'0,11.58 0,14 10,14 10,11.58 6.31,11.58 6.31,0 3.69,0 3.69,11.58',
        'U':'0,14 2.55,14 2.55,3.34 3.48,2.4 6.52,2.4 7.45,3.34 7.45,14 10,14 10,2.25 7.75,0 2.25,0 0,2.25',
        'V':'0,14 2.67,14 5,3.7 7.33,14 10,14 6.52,0 3.48,0',
        'W':'0,14 2.28,14 3,5 4.24,10.5 5.76,10.5 7,5 7.72,14 10,14 8.64,0 6.23,0 5,5.42 3.77,0 1.36,0',
        'X':'0,0 3.6,7 0,14 2.88,14 5,9.6 7.12,14 10,14 6.4,7 10,0 7.12,0 5,4.4 2.88,0',
        'Y':'0,14 2.84,14 5,8.3 7.16,14 10,14 6.28,5.72 6.28,0 3.72,0 3.72,5.72',
        'Z':'0,0 0,2.28 6.9,11.63 .31,11.63 .31,14 10,14 10,11.72 3.1,2.37 9.69,2.37 9.69,0',
        '1':'1.95,10.54 4.45,14 6.32,14 6.32,0 3.73,0 3.73,10.54',
        '2':'0,0 0,2.69 7.49,9.42 7.49,10.7 6.58,11.62 3.42,11.62 2.51,10.7 2.51,9.2 0,9.2 0,11.72 2.28,14 7.72,14 10,11.72 10,8.41 3.34,2.4 10,2.4 10,0',
        '3':'0,2.28 0,4.64 2.51,4.64 2.51,3.3 3.42,2.38 6.58,2.38 7.49,3.3 7.49,4.97 6.58,5.85 3.71,5.85 3.71,8.15 6.58,8.15 7.49,9.03 7.49,10.7 6.58,11.62 3.42,11.62 2.51,10.7 2.51,9.36 0,9.36 0,11.72 2.28,14 7.72,14 10,11.72 10,8.2 8.68,7 10,5.8 10,2.28 7.72,0 2.28,0',
        '4':'0,6.5 5.26,14 8.63,14 8.63,5.9 10,5.9 10,3.48 8.63,3.48 8.63,0 6.09,0 6.09,3.48 0,3.48|2.55,5.9 6.09,10.99 6.09,5.9',
        '5':'0,2.28 0,4.64 2.51,4.64 2.51,3.3 3.42,2.38 6.58,2.38 7.49,3.3 7.49,5.48 6.58,6.38 0,6.38 0,14 9.8,14 9.8,11.62 2.51,11.62 2.51,8.68 7.75,8.68 10,6.45 10,2.28 7.72,0 2.28,0',
        '6':'0,2.28 0,11.72 2.28,14 7.72,14 10,11.72 10,9.86 7.49,9.86 7.49,10.7 6.58,11.62 3.42,11.62 2.51,10.7 2.51,8.41 7.75,8.41 10,6.16 10,2.28 7.72,0 2.28,0|2.51,6.1 6.58,6.1 7.49,5.19 7.49,3.3 6.58,2.38 3.42,2.38 2.51,3.3',
        '7':'0,11.59 0,14 10,14 10,11.72 3.68,0 .76,0 7.21,11.59',
        '8':'0,2.28 0,5.79 1.24,7 0,8.21 0,11.72 2.28,14 7.72,14 10,11.72 10,8.21 8.76,7 10,5.79 10,2.28 7.72,0 2.28,0|2.51,3.3 2.51,4.97 3.42,5.89 6.58,5.89 7.49,4.97 7.49,3.3 6.58,2.38 3.42,2.38|2.51,9.03 2.51,10.7 3.42,11.62 6.58,11.62 7.49,10.7 7.49,9.03 6.58,8.11 3.42,8.11',
        '9':'0,2.28 0,4.14 2.51,4.14 2.51,3.3 3.42,2.38 6.58,2.38 7.49,3.3 7.49,5.59 2.25,5.59 0,7.84 0,11.72 2.28,14 7.72,14 10,11.72 10,2.28 7.72,0 2.28,0|2.51,8.81 2.51,10.7 3.42,11.62 6.58,11.62 7.49,10.7 7.49,7.9 3.42,7.9',
        '-':'1,6 1,8.17 9,8.17 9,6',
        '.':'3.55,0 3.55,2.9 6.45,2.9 6.45,0',
        '/':'0,0 7.71,14 10,14 2.29,0',
        '+':'4,2 4,6 0,6 0,8 4,8 4,12 6,12 6,8 10,8 10,6 6,6 6,2',
    }

def stencil(text,width,height,gaps=True,slant=0.,subdivide=0.):
    alphabet = stencil_paths()
    alphabet['0'] = alphabet['O']
    cache = {}
    output = []
    u = width/(len(text)*13.-3.)
    v = height/14.
    for j,glyph in enumerate(text):
        if glyph == ' ':
            continue
        if glyph not in cache:
            outline = alphabet[glyph].split('|')
            code = [(i==0,path_xy(d)) for i,d in enumerate(outline)]
            if gaps and glyph in 'ABDOPQRS04689':
                a = 4.64
                b = 5.36
                code.append((False,[(a,-1.),(b,-1.),(b,15.),(a,15.)]))
            cache[glyph] = [p for visible,p in paint_bands(code,10.) if visible]
        offset = 13*j*u-.5*width
        for points in cache[glyph]:
            face = [(offset+x*u+(y-7)*v*slant,(y-7)*v) for x,y in points]
            if subdivide and max(p[1] for p in face)-min(p[1] for p in face)>subdivide:
                n = ceil((face[2][1]-face[0][1])/subdivide)
                if n > 1 and len(face)==4:
                    p,r,t,w = face
                    for a in range(n):
                        output.append([tuple(mix(k,l,f/n) for k,l in zip(x,y)) for x,y,f in
                                       ((p,w,a),(r,t,a),(r,t,a+1),(p,w,a+1))])
                    continue
            output.append(face)
    return output

def legend(s,key,text,p,xdir,ydir,width,height,gaps=True):
    c,u,v = Vector(p),Vector(xdir),Vector(ydir)
    for points in stencil(text,width,height,gaps):
        poly(s,key,[c+x*u+y*v for x,y in points])

def strip_rows(points,width,step=.1,closed=False):
    # Offset rail pairs along planar paths, with mitered corners.
    count = len(points)
    rails = []
    a = width*.5
    for j,p in enumerate(points):
        pt = Vector(p)
        before = Vector(points[j-1]) if j or closed else pt
        after = Vector(points[(j+1)%count]) if j+1<count or closed else pt
        v1 = (pt-before).normalized()
        v2 = (after-pt).normalized()
        t = (v1+v2).normalized()
        factor = a/max(.46,t.dot(v1),t.dot(v2))
        d = Vector((t.y,-t.x))*factor
        rails.append((pt-d,pt+d))
    if closed:
        rails.append(rails[0])
    out = [rails[0]]
    for (a,b),(c,d) in zip(rails,rails[1:]):
        steps_n = max(1,ceil(max((c-a).length,(d-b).length)/step))
        for k in range(1,steps_n+1):
            f = k/steps_n
            out.append((mix(a,c,f),mix(b,d,f)))
    return out

def countersink(s,key,p,normal,r,slot=False):
    # A shallow dark seat, with the head flush to the surrounding plate.
    u,v,w = basis(normal)
    c = Vector(p)
    n = 10 if slot else 7
    ring = [r*(u*cos(t)+v*sin(t)) for t in seq(0,tau,n)[:-1]]
    outside = [c+t for t in ring]
    inset = [c+.738*t+w*(.125*r) for t in ring]
    surface(s,'joint',[outside,inset],True)
    poly(s,key,inset)
    if slot:
        d = c+w*(.158*r)
        poly(s,'joint',[d+r*(x*u+y*v) for x,y in ((-.49,-.087),(.49,-.087),(.49,.087),(-.49,.087))])

def nail(s,key,p,normal,r,n=7):
    u,v,w = basis(normal)
    c = Vector(p)
    poly(s,key,[c+r*(u*cos(t)+v*sin(t)) for t in seq(0,tau,n)[:-1]])

def slab(s,key,p,across,up,outer,holes,depth):
    # A thin plate with actual openings. Local coordinates are in metres.
    q = Vector(p)
    u,v = Vector(across).normalized(),Vector(up).normalized()
    half = u.cross(v).normalized()*(depth*.5)
    pts,tris = constrained(outer,holes,[])
    base = [q+u*x+v*y for x,y in pts]
    layer(s,key,[pt+half for pt in base],tris,False,False)
    layer(s,key,[pt-half for pt in base],tris,True,False)
    for j,ring in enumerate([outer]+list(holes)):
        rev = sum((x-ring[i-1][0])*(y+ring[i-1][1]) for i,(x,y) in enumerate(ring))>0.
        rim = [q+u*x+v*y for x,y in ring]
        surface(s,key,[[pt-half for pt in rim],[pt+half for pt in rim]],True,rev!=(j>0),False)

def hinge_bolt(s,p,axis,r,length,key='strut',cap='steel'):
    # Bushed through-pin with washers, head and far nut.
    c,w = Vector(p),Vector(axis).normalized()
    pin(s,key,c,w,r,length,22,r*.081)
    for sign in SIDES:
        t = c+sign*w*(.5*length+.018*r)
        pin(s,'wheel',t,w,.715*r,.124*r,18)
        pin(s,cap,t+.142*r*sign*w,w,.51*r,.186*r,6)
        pin(s,'plug',t+.239*r*sign*w,w,.254*r,.058*r,10)

def linkage(s,key,a,b,r,detail=True):
    # Paired visible sleeves and a telescoping chrome section.
    u,v = Vector(a),Vector(b)
    w = (v-u).normalized()
    if detail:
        rod(s,'shock',mix(u,v,.427),mix(u,v,.929),r*.635,24,.001)
        rod(s,key,u,mix(u,v,.536),r,24,.003)
        for f in (.052,.494,.529,.912):
            pin(s,'wheel' if f==.494 else key,mix(u,v,f),w,r*1.097,r*.42,22,.0016)
        rod(s,key,mix(u,v,.918),v,r*.935,20,.002)
    else:
        rod(s,key,u,v,r,20,.003)
    for p in (u,v):
        pin(s,key,p,X,r*1.36,r*2.602,18,.002)
        pin(s,'steel',p,X,r*.817,r*2.863,12)

def lever(s,a,b,w,t,key='strut',signed=1):
    # Deep, lightened torque-link cheek seen edge-on and in profile.
    u = Vector(a)
    d = Vector(b)-u
    distance = d.length
    up = Vector(X).cross(d).normalized()*signed
    rim = [(x+distance*.5,y) for x,y in fillet(distance*.5+w,.971*w,.902*w)]
    slot = [(x+distance*.5,y) for x,y in fillet(.5*distance-1.122*w,.589*w,.411*w)]
    slab(s,key,u,d,up,rim,[slot],t)

def flexible(s,points,r,key='hose',dress=True,n=18):
    # Routed line with strain relief and visible metal ferrules.
    rail = bezier(*points,n)
    tube(s,key,rail,r)
    if dress:
        for chain in (rail,rail[::-1]):
            p = chain[0]
            w = (chain[1]-p).normalized()
            pin(s,'steel',p+1.81*r*w,w,1.34*r,3.79*r,12)
            pin(s,'brass',p+.945*r*w,w,r*1.642,2.15*r,6)

def landing_lamp(s,c,r,dir_):
    # Rolled bezel, reflective facets, filament, lens face and rim clips.
    p = Vector(c)
    u,v,w = basis(dir_)
    revolve(s,'strut',p,w,[(-.917*r,.334*r),(-.855*r,.487*r),
        (-.623*r,.73*r),(-.34*r,.929*r),(-.258*r,.985*r),
        (-.088*r,.994*r),(.0,r),(.07*r,.961*r),(.07*r,.894*r)],40)
    torus(s,'alloy',p,w,r*.965,.046*r,40,7)
    torus(s,'boot',p+w*.019*r,w,.864*r,.044*r,40,7)
    angles = seq(0.,tau,24)[:-1]
    rows = []
    for rad in (.069,.19,.352,.51,.665,.794,.873):
        center = p+r*w*(.594*rad*rad-.464)
        rows.append([center+r*rad*(u*cos(a)+v*sin(a)) for a in angles])
    surface(s,'lamp',rows,True,True,False)
    poly(s,'steel',rows[0])
    pin(s,'alloy',p-.284*r*w,w,r*.218,.33*r,18)
    pin(s,'lamp',p-.117*r*w,w,r*.18,.103*r,21,.023*r)
    rows = []
    for rad in (.04,.294,.54,.707,.882):
        center = p+r*w*(.151-.143*rad*rad)
        rows.append([center+r*rad*(u*cos(a)+v*sin(a)) for a in angles])
    surface(s,'lens',rows,True,True)
    poly(s,'lens',rows[0])
    for j in range(3):
        a = j*tau/3.+.23
        pt = p+r*(u*cos(a)+v*sin(a))*.925+r*w*.077
        countersink(s,'steel',pt,w,.044*r,True)

def constrained(outer,holes,domain,seams=()):
    # Blender's constrained triangulation. Only triangles belonging to
    # the outer field, and not to any of the openings, are retained.
    pts,edges,loops = [],[],[]
    for ring in [outer]+list(holes):
        begin = len(pts)
        area = sum((xy[0]-ring[j-1][0])*(xy[1]+ring[j-1][1]) for j,xy in enumerate(ring))
        ccw = ring[::-1] if area>0 else ring
        pts.extend([Vector(q) for q in ccw])
        loops.append(list(range(begin,len(pts))))
    for chain in seams:
        a = len(pts)
        pts.extend([Vector(q) for q in chain])
        edges.extend([(j,j+1) for j in range(a,len(pts)-1)])
    pts.extend([Vector(q) for q in domain])
    vertices,unused,faces,ids,ids_e,member = mathutils.geometry.delaunay_2d_cdt(
        pts,edges,loops,1,.000006,True)
    remap = {}
    coords,tris = [],[]
    for face,tags in zip(faces,member):
        if len(tags)!=1 or tags[0]!=0:
            continue
        for i in face:
            if i not in remap:
                remap[i] = len(coords)
                coords.append(vertices[i])
        tris.append(tuple(remap[i] for i in face))
    return coords,tris

def layer(s,key,points,faces,reverse=False,smooth=True):
    v,f,m,n = s
    count = len(v)
    v.extend(points)
    if reverse:
        f.extend((count+a,count+c,count+b) for a,b,c in faces)
    else:
        f.extend((count+a,count+b,count+c) for a,b,c in faces)
    m.extend([key]*len(faces))
    n.extend([smooth]*len(faces))
def signpow(a,p):
    return -(-a)**p if a<0. else a**p

def named(k):
    return 'Port' if k>0 else 'Starboard'

def weld(s):
    # Join the crown and keel normals without welding separate components.
    v,f,m,n = s
    a,b,table,index = [],[],{},[]
    for p in v:
        name = tuple(round(x,7) for x in p)
        if name not in table:
            table[name] = len(a)
            a.append(p)
        index.append(table[name])
    mats,smooth = [],[]
    for face,key,shade in zip(f,m,n):
        new = []
        for j in face:
            i = index[j]
            if not new or new[-1]!=i:
                new.append(i)
        if len(new)>2 and new[0]==new[-1]:
            new.pop()
        if len(new)>2:
            b.append(tuple(new))
            mats.append(key)
            smooth.append(shade)
    return (a,b,mats,smooth)
def ellipse(c,a,b,n=56):
    return [(c[0]+a*cos(t),c[1]+b*sin(t)) for t in seq(0.,tau,n)[:-1]]

def rounded(c,w,h,r,n=6):
    return [(c[0]+a,c[1]+b) for a,b in fillet(w*.5,h*.5,r,n)]

def fine_arc(points,step=.065,loop=False):
    rail = []
    for a,b in zip(points,points[1:]+([points[0]] if loop else [])):
        u,v = Vector(a),Vector(b)
        count = max(1,ceil((v-u).length/step))
        rail.extend([tuple(mix(u,v,j/count)) for j in range(count)])
    if not loop:
        rail.append(points[-1])
    return rail

def edge_loop(points,r=.012,n=4):
    # Tangent, locally clamped corner roundovers in the drawing plane.
    path = []
    for j,p in enumerate(points):
        a,b,c = Vector(points[j-1]),Vector(p),Vector(points[(j+1)%len(points)])
        start = mix(b,a,min(.44,r/(a-b).length))
        end = mix(b,c,min(.44,r/(b-c).length))
        path.extend([tuple(start*(1.-t)**2+2*t*(1.-t)*b+end*t*t) for t in seq(.0,1.,n)])
    return path

def inset(ring,frac,c=None):
    if c is None:
        c = sum((Vector(p) for p in ring),Vector((0.,0.)))/len(ring)
    return [tuple(mix(Vector(p),Vector(c),frac)) for p in ring]

def shell_data(q):
    # Width, crown, keel, chine, top and bottom form exponents.
    outline = [
        (NECK,1.201,BROW,KEEL,1.43,.451,.548),
        (4.054,1.211,2.921,.5,1.43,.451,.527),
        (5.873,1.227,2.943,.497,1.445,.45,.469),
        (9.025,1.23,2.949,.492,1.446,.451,.442),
        (9.848,1.224,2.94,.494,1.462,.455,.441),
        (10.368,1.221,2.932,.529,1.518,.456,.444),
        (10.893,1.217,2.925,.645,1.608,.46,.451),
        (11.47,1.205,2.921,.892,1.703,.462,.456),
        (12.516,1.171,2.906,1.512,2.095,.467,.481),
        (13.29,1.129,2.903,1.977,2.307,.479,.493),
        (14.16,1.041,2.953,2.341,2.671,.505,.479),
        (14.962,.95,3.139,2.641,2.858,.564,.642),
        (15.604,.875,3.205,2.82,2.965,.602,.703),
        (16.282,.596,3.12,2.916,3.011,.687,.757),
        (16.447,.318,3.066,2.957,3.017,.738,.805)]
    return tuple(loft(q,outline,i) for i in range(1,7))

def width_at(profile,h):
    w,top,low,mid,a,b = profile
    r = (h-mid)/(top-mid) if h>=mid else (mid-h)/(mid-low)
    p = a if h>=mid else b
    return w*max(.0,1.-clamp(r)**(2./p))**(.5*p)

def side(k,q,h,d=.0):
    return (k*(width_at(shell_data(q),h)+d),q,h)

def deck(q,x,d=.0):
    w,top,low,mid,a,b = shell_data(q)
    h = mid+(top-mid)*max(.0,1.-clamp(abs(x)/w)**(2./a))**(.5*a)
    return (x,q,h+d)

def under(q,x,d=.0):
    w,top,low,mid,a,b = shell_data(q)
    h = mid+(low-mid)*max(.0,1.-clamp(abs(x)/w)**(2./b))**(.5*b)
    return (x,q,h-d)

def brow_profile(h):
    # Horizontal nose sections. Axial distances at six drawing angles
    # independently set windshield slope, chin and lower glazing.
    station = [
        (KEEL,1.61,1.738,1.96,2.269,2.612),
        (.522,1.326,1.449,1.699,2.017,2.419),
        (.587,1.028,1.145,1.409,1.824,2.291),
        (.668,.728,.832,1.127,1.571,2.115),
        (.76,.315,.536,1.094,1.54,2.007),
        (.873,.225,.384,1.033,1.496,1.97),
        (.983,.185,.331,.973,1.443,1.929),
        (1.11,.158,.327,.951,1.408,1.892),
        (1.212,.187,.355,.953,1.434,1.907),
        (1.334,.26,.42,.976,1.485,1.946),
        (1.494,.476,.602,1.015,1.532,1.98),
        (1.64,.724,.83,1.106,1.627,2.047),
        (1.749,.886,.975,1.245,1.699,2.103),
        (1.894,1.056,1.184,1.433,1.779,2.144),
        (2.135,1.294,1.397,1.597,1.877,2.192),
        (2.405,1.655,1.696,1.816,2.016,2.284),
        (2.562,1.841,1.872,1.923,2.074,2.317),
        (2.673,1.912,1.952,2.006,2.119,2.348),
        (2.782,1.984,2.031,2.086,2.189,2.399),
        (2.864,2.116,2.158,2.218,2.298,2.493),
        (2.905,2.27,2.305,2.353,2.415,2.604),
        (BROW,2.409,2.446,2.485,2.532,2.679)]
    return tuple(loft(h,station,i) for i in range(1,6))

def fore(k,u,h,d=.0):
    # Ease the centreline normal; the last station is tangent to the
    # straight cabin side. Positive offset follows the local nose azimuth.
    a,b,c,e,f = brow_profile(h)
    curve = ((-.26,b),(.0,a),(.26,b),(.48,c),(.68,e),(.82,f),(1.,NECK))
    q = loft(u,curve)
    az = pi*.5*u
    x = .0 if h<=KEEL+.000001 or h>=BROW-.000001 else width_at(shell_data(NECK),h)
    return (k*(x+d)*sin(az),q-d*cos(az),h)

def deck_inside(k,u,h):
    # The shade surrounds land at a 47 mm rebate. Above them the lining
    # rolls towards the centreline instead of extending through the roof.
    h = min(BROW,max(.918,h))
    d = .047+.026*fade(h,1.276,1.014)
    x,q,z = fore(k,u,h,-d)
    if h>2.89:
        x = fore(k,u,h)[0]*(1.-d/width_at(shell_data(NECK),2.89))
        z -= .013*fade(h,2.89,BROW)
    # Forward of the pedals the lining turns up into the toe boxes,
    # leaving space for the nose equipment and the two cheek blisters.
    if h<1.285:
        line = ((.0,.0,1.284),(.28,.367,1.297),(.55,.714,1.338),
                (.64,.791,1.454),(.71,.834,1.616),(.762,.915,1.753),
                (.821,1.026,1.862),(.9,1.068,2.261),(1.,width_at(shell_data(NECK),h)-d,NECK))
        f = fade(h,1.285,1.134)
        x = mix(x,k*loft(u,line,1),f)
        q = mix(q,loft(u,line,2),f)
        z += (deck_height(x,q)-.918)*fade(h,1.285,.918)
    # A raised centre channel clears the dorsal appliance above the
    # windscreen while keeping the skylight frames at the glass rebates.
    if h>2.577:
        channel = fade(abs(x),.187,.073)*fade(q,2.832,2.631)
        profile = ((2.577,.0),(2.607,.088),(2.645,.101),(2.742,.119),
                   (2.823,.137),(2.878,.116),(2.903,.082),(BROW,.0))
        q += channel*loft(h,profile)
        z -= channel*.055*fade(h,2.688,2.89)
    return (x,q,z)

def deck_height(x,q):
    # The nosewheel bay and seat runners set the stepped floor height.
    rise = fade(abs(x),.364,.346)*fade(q,2.643,2.412)
    return .918+.177*rise

def fore_windows():
    screen = [( .023,1.923),(.144,1.918),(.283,1.891),(.406,1.842),(.529,1.789),
              (.682,1.737),(.671,1.991),(.661,2.227),(.632,2.389),(.606,2.481),
              (.572,2.536),(.542,2.55),(.023,2.55)]
    flank = [(.757,1.716),(.94,1.706),(.969,2.554),(.715,2.554),(.704,2.507)]
    shade = [(.322,2.637),(.969,2.637),(.961,2.856),(.886,2.871),
             (.608,2.88),(.409,2.875),(.36,2.853)]
    cheek = [(.617,1.554),(.754,1.48),(.748,1.362),(.601,1.301)]
    return [fine_arc(edge_loop(path,r,6),.021,True)
            for path,r in ((screen,.016),(flank,.022),(shade,.013),(cheek[::-1],.027))]

def fore_ring(s,key,k,p1,d1,p2,d2):
    rows = [[fore(k,u,h,d) for u,h in ring] for ring,d in ((p1,d1),(p2,d2))]
    surface(s,key,rows,True,k<0)

def framed_window(sheet,light,k,j,perimeter):
    sunlight = ('glass','glass','visor','screen')[j]
    center = sum((Vector(p) for p in perimeter),Vector((0.,0.)))/len(perimeter)
    # Radial offsets avoid intersecting channel edges at the corners.
    scales = [.0,.015,.033,.049,.068,.089]
    if j==2:
        scales = [.0,.012,.016,.025,.044,.063]
    if j==3:
        scales = [.0,.032,.071,.096,.128,.155]
    ring = [inset(perimeter,t,center) for t in scales]
    for p,depth,color in ((0,.003,'patch'),(1,.007,'bright'),(2,.0062,'frit'),(3,.004,'frit'),(4,-.003,'boot')):
        heights = [.0,.003,.007,.0062,.004,-.003]
        fore_ring(sheet,color,k,ring[p],heights[p],ring[p+1],depth)
    fore_ring(sheet,'frit',k,ring[-1],-.003,ring[-1],-.041)
    fore_ring(sheet,'panel',k,ring[-1],-.041,inset(perimeter,-.057,center),-.047)
    # The lens itself has no opaque surface behind it.
    inside = ring[-1]
    u0,u1 = min(x for x,y in inside),max(x for x,y in inside)
    y0,y1 = min(y for x,y in inside),max(y for x,y in inside)
    domain = [(x,y) for x in seq(u0,u1,31)[1:-1] for y in seq(y0,y1,24)[1:-1]]
    pts,tri = constrained(inside,[],domain)
    layer(light,sunlight,[fore(k,u,h,-.006) for u,h in pts],tri,k<0)
def fore_curvenormal(k,u,v,rev=False):
    e = .00025
    a = Vector(fore(k,u+e,v))-Vector(fore(k,u-e,v))
    b = Vector(fore(k,u,v+e))-Vector(fore(k,u,v-e))
    d = a.cross(b).normalized()
    return -d if rev else d


def skin_curvenormal(k,u,v,rev=False):
    e = .00025
    a = Vector(side(k,u+e,v))-Vector(side(k,u-e,v))
    b = Vector(side(k,u,v+e))-Vector(side(k,u,v-e))
    d = a.cross(b).normalized()
    return -d if rev else d


def skin_ribbon(s,key,k,points,width,d=.002,step=.06,loop=False,rev=False):
    pairs = strip_rows(points,width,step,loop)
    rails = [[side(k,u,v,d) for u,v in pair] for pair in pairs]
    surface(s,key,rails,flip=rev)


def skin_laminate(s,key,k,perimeter,d=.002,rev=False,steps_n=3):
    ring = fine_arc(perimeter,.041,True)
    c = sum((Vector(p) for p in perimeter),Vector((0.,0.)))/len(perimeter)
    rows = [[side(k,x,y,d) for x,y in inset(ring,t,c)] for t in seq(.0,.958,steps_n)]
    surface(s,key,rows,True,rev)
    poly(s,key,rows[-1],rev)


def skin_stamp(s,key,text,k,c,w,h,d=.003,rev=False,gaps=True):
    along = -1 if rev else 1
    for line in stencil(text,w,h,gaps,subdivide=.042):
        poly(s,key,[side(k,c[0]+along*x,c[1]+y,d) for x,y in line])

def nose_floor(q,x):
    l,r = KEEL,.848
    for j in range(24):
        h = (l+r)*.5
        w = width_at(shell_data(NECK),h)
        u = 2*asin(clamp(abs(x)/max(.00001,w)))/pi
        if fore(1,u,h)[1]>q:
            l = h
        else:
            r = h
    if h<KEEL+.000002:
        l,r = .0,1.
        for j in range(21):
            u = (l+r)*.5
            if fore(1,u,KEEL)[1]>q:
                r = u
            else:
                l = u
        h = KEEL
    return (u,h)

def nose_opening():
    left = [nose_floor(.903,x) for x in seq(.0,.337,10)]
    long = [nose_floor(q,.337) for q in seq(.903,2.38,44)[1:]]
    back = [nose_floor(2.38,x) for x in seq(.337,.0,5)[1:]]
    return left+long+back

def cabin_range(q,h):
    w,top,low,mid,a,b = shell_data(q)
    return KEEL+(h-low)*(BROW-KEEL)/(top-low)

def cabin_side(k,q,v,d=.0):
    w,top,low,mid,a,b = shell_data(q)
    h = mix(low,top,clamp((v-KEEL)/(BROW-KEEL)))
    x = .0 if v<=KEEL+.000001 or v>=BROW-.000001 else width_at((w,top,low,mid,a,b),h)
    return (k*(x+d),q,h)

def portholes(k):
    rings = []
    for face,q,h in PORTLIGHTS:
        if face!=k:
            continue
        if k<0 and q<4.:
            contour = rounded((q,h),.38,.447,.084,12)
        else:
            contour = ellipse((q,h),.181,.181,68)
        rings.append(contour)
    return rings

def hoop(s,key,k,perimeter,d0,d1,f0,f1):
    inner = [inset(perimeter,f) for f in (f0,f1)]
    rails = [[side(k,q,h,d) for q,h in ring] for d,ring in zip((d0,d1),inner)]
    surface(s,key,rails,True,k<0)

def partition(s,key,q,depth):
    contour = [(k*(width_at(shell_data(NECK),h)-.054),h)for k in SIDES
               for h in seq(.774,2.801,22)[::k]]
    extrude(s,key,[(x,q-depth*.5,h)for x,h in contour],(0.,depth,0.))

def chine_data(q):
    # Outer tangent, roof, keel and roundover. The aft fairing sweeps
    # upward independently of the inner load-ramp structure.
    stations = [
        (4.706,1.158,1.552,.731,.529),
        (4.722,1.223,1.567,.711,.517),
        (4.779,1.355,1.586,.688,.509),
        (4.892,1.491,1.627,.653,.488),
        (5.146,1.768,1.671,.608,.473),
        (5.689,2.038,1.69,.539,.477),
        (6.621,2.104,1.699,.52,.441),
        (8.249,2.134,1.715,.516,.463),
        (8.974,2.132,1.737,.517,.498),
        (9.624,2.118,1.821,.526,.528),
        (10.378,2.031,2.03,.596,.548),
        (11.168,1.879,2.118,.806,.568),
        (11.813,1.67,2.111,1.144,.604),
        (12.186,1.497,2.089,1.34,.671),
        (12.38,1.374,2.021,1.439,.723),
        (12.592,1.201,1.865,1.58,.817),
        (12.728,1.098,1.799,1.641,.781)]
    outer,roof,low,p = (loft(q,stations,i) for i in range(1,5))
    low += .013+.027*fade(q,9.36,10.36)+.069*fade(q,11.643,12.714)
    return (outer,roof,low,p)

def chine(k,q,t,d=.0,data=None):
    outer,roof,low,p = data if data else chine_data(q)
    a = pi*t
    u = max(.0,sin(a))**p
    center = mix(.667+.281*fade(q,9.36,10.373),1.089,t)
    x = mix(center,outer,u)-.058*fade(q,12.593,12.728)*fade(t,.029,.413)
    z = (roof+low)*.5-(roof-low)*.5*signpow(cos(a),p)
    # Round the forehead in both directions. The broad shank remains
    # straight through the wheel cutout and the curved door jambs.
    q += .083*fade(q,5.908,4.706)*cos(a)**2
    # Near the shell, turn each tapered end gradually into the cabin
    # surface instead of intersecting it at a sharp angle.
    if q<5.733 or q>11.703:
        width = width_at(shell_data(q),z)
        clearance = x-width
        if clearance>.0:
            blend = .817*max(fade(q,5.733,4.986),fade(q,11.703,12.54))
            x -= clearance*blend*fade(clearance,.196,.0)
    return (k*(x+d*sin(a)),q,z-d*cos(a))

def chine_t(q,h):
    outer,roof,low,p = chine_data(q)
    c = (roof+low-2*h)/(roof-low)
    return acos(signpow(max(-1.,min(1.,c)),1./p))/pi

def chine_side(k,q,h,d=.0):
    return chine(k,q,chine_t(q,h),d)
def chine_curvenormal(k,u,v,rev=False):
    e = .00025
    a = Vector(chine_side(k,u+e,v))-Vector(chine_side(k,u-e,v))
    b = Vector(chine_side(k,u,v+e))-Vector(chine_side(k,u,v-e))
    d = a.cross(b).normalized()
    return -d if rev else d


def chine_ribbon(s,key,k,points,width,d=.002,step=.06,loop=False,rev=False):
    pairs = strip_rows(points,width,step,loop)
    rails = [[chine_side(k,u,v,d) for u,v in pair] for pair in pairs]
    surface(s,key,rails,flip=rev)


def chine_laminate(s,key,k,perimeter,d=.002,rev=False,steps_n=3):
    ring = fine_arc(perimeter,.041,True)
    c = sum((Vector(p) for p in perimeter),Vector((0.,0.)))/len(perimeter)
    rows = [[chine_side(k,x,y,d) for x,y in inset(ring,t,c)] for t in seq(.0,.958,steps_n)]
    surface(s,key,rows,True,rev)
    poly(s,key,rows[-1],rev)


def chine_stamp(s,key,text,k,c,w,h,d=.003,rev=False,gaps=True):
    along = -1 if rev else 1
    for line in stencil(text,w,h,gaps,subdivide=.042):
        poly(s,key,[chine_side(k,c[0]+along*x,c[1]+y,d) for x,y in line])

def wheel_casting(s,r,half,hub,dome):
    # The same wheel is used on both ends of a cross-axle. Face to +X.
    p = Vector((.0,.0,.0))
    edge = [(-.86*half,.91*hub),(-.845*half,.991*hub),(-.826*half,1.014*hub),
            (-.77*half,1.015*hub),(-.735*half,.973*hub),(-.66*half,.947*hub),
            (.664*half,.947*hub),(.776*half,.984*hub),(.789*half,1.026*hub),
            (.814*half,1.039*hub),(.845*half,1.04*hub),(.863*half,1.029*hub),
            (.871*half,.967*hub),(.842*half,.911*hub),(.716*half,.87*hub),
            (.674*half,.81*hub),(.629*half,.763*hub),(.591*half,.62*hub),
            (.551*half,.564*hub)]
    revolve(s,'rim',p,X,edge,64)
    revolve(s,'wheel',p,X,[(-half*.723,hub*.946),(-.24*half,hub*.941),(.374*half,.929*hub),(.438*half,.758*hub)],56,True)
    n = 10 if r>.3 else 8
    path = ellipse((0.,0.),.781*hub,.781*hub,64)
    holes = []
    for a in seq(.0,tau,n)[:-1]:
        holes.append(ellipse((.627*hub*cos(a),.627*hub*sin(a)),hub*.086,hub*.086,14))
    slab(s,'wheel',(half*.596,0.,0.),Y,Z,path,holes,.094*half)
    for j,a in enumerate(seq(.0,tau,n)[:-1]):
        place = Vector((.651*half,.626*hub*cos(a),.626*hub*sin(a)))
        torus(s,'spun',place,X,.084*hub,.0084*hub,14,5)
        pin(s,'plug',(.502*half,place.y,place.z),X,.078*hub,.031*half,12)
        angle = a+.5*tau/n
        pos = Vector((.658*half,.481*hub*cos(angle),.481*hub*sin(angle)))
        pin(s,'steel',pos,X,.047*hub,.025*half,10)
        pin(s,'plug',pos+Vector((.04*half,.0,.0)),X,.03*hub,.084*half,6)
    revolve(s,'rim',p,X,[(.454*half,.441*hub),(.592*half,.436*hub),
        (.729*half,.405*hub),(.764*half,.322*hub),(.852*half,.291*hub)],48,True)
    torus(s,'spun',(.821*half,.0,.0),X,.294*hub,.019*hub,42,7)
    pin(s,'steel',(.916*half,.0,.0),X,.22*hub,.208*half,12,.027*half)
    pin(s,'wheel' if dome else 'plug',(1.035*half,.0,.0),X,.155*hub,.116*half,21,.037*half)
    # Brake pack visible from the less exposed side.
    pin(s,'gunmetal',(-.795*half,.0,.0),X,.817*hub,.211*half,54,.025*half)
    for rad in (.327,.751):
        torus(s,'steel',(-.901*half,.0,.0),X,rad*hub,.042*hub,46,6)
    for a in seq(.0,tau,n)[:-1]:
        radial = Vector((.0,cos(a),sin(a)))
        block(s,'plug',radial*(hub*.559)-Vector(X)*(.933*half),
              (.263*hub,.137*hub,.12*half),.026*hub,.013*hub,
              (radial,Vector(X).cross(radial),X),2)
    pin(s,'strut',(-.975*half,.0,.0),X,.334*hub,.235*half,24,.021*hub)

def tire_form(s,r,b,hub):
    # Rounded shoulders, expanding sidewall and circumferential grooves.
    shoulder = [(.514*b,.967*r),(.62*b,.953*r),(.758*b,.927*r),
        (.874*b,.879*r),(.949*b,.823*r),(.989*b,.764*r),
        (b,.713*r),(.991*b,.646*r),(.954*b,.594*r),(.917*b,.562*r),
        (.868*b,.548*r),(.825*b,.985*hub),(.752*b,.947*hub)]
    left = [(-x,y) for x,y in shoulder[::-1]]
    revolve(s,'sidewall',(.0,.0,.0),X,left,96)
    revolve(s,'sidewall',(.0,.0,.0),X,shoulder,96)
    row = [(-.514*b,.967*r),(-.429*b,.982*r),(-.379*b,.987*r)]
    for x in (-.296,.0,.296):
        h = r*(1.-.086*x*x)
        row.extend([(b*(x+f),h+g*r) for f,g in
            ((-.063,-.001),(-.045,-.003),(-.034,-.007),(-.023,-.021),
             (.023,-.021),(.034,-.007),(.045,-.003),(.063,-.001))])
    row.extend([(.379*b,.987*r),(.429*b,.982*r),(.514*b,.967*r)])
    revolve(s,'rubber',(.0,.0,.0),X,row,96)
    for side in SIDES:
        for x,h in ((.992,.645),(.995,.758),(.927,.841)):
            torus(s,'badge',(side*b*x,.0,.0),X,h*r,.004*r,84,5)
        for a in seq(.0,tau,32)[:-1]:
            if sin(3*a)<-.43:
                continue
            pts = [(b*1.001*side,h*r*cos(t),h*r*sin(t))for h,t in
                   ((.695,a),(.725,a),(.725,a+.087),(.695,a+.087))]
            poly(s,'badge',pts,side<0)
    nail(s,'cream',(b*1.003,r*.693,.0),X,r*.012)
    nail(s,'salmon',(b*1.004,-r*.693,.0),X,r*.018)

def double_wheel(label,at,r,b,hub,parent):
    s = batch()
    tire_form(s,r,b,hub)
    wheel_casting(s,r,b,hub,r>.312)
    # Flatten only the contact patch of the parked tyres.
    out = []
    for x,q,z in s[0]:
        if z<-at[2]+.006:
            x *= 1.+.048*clamp((-z-at[2]+.006)/.014)
            z = max(-at[2],z)
        out.append((x+at[0],q+at[1],z+at[2]))
    s[0].clear()
    s[0].extend(out)
    return assemble(s,label+'-wheel',label.title()+' wheel • tread, rim and brake side',at,parent)

def brow_side(k,q,h,d=.0):
    if q>=NECK:
        return side(k,q,h,d)
    a,b,c,e,f = brow_profile(h)
    curve = ((-.26,b),(.0,a),(.26,b),(.48,c),(.68,e),(.82,f),(1.,NECK))
    left,right = (.0,1.)
    for i in range(16):
        m = .5*(left+right)
        if loft(m,curve)>q:
            right = m
        else:
            left = m
    return fore(k,m,h,d)
def nose_ribbon(s,key,k,points,width,d=.002,step=.06,loop=False,rev=False):
    pairs = strip_rows(points,width,step,loop)
    rails = [[brow_side(k,u,v,d) for u,v in pair] for pair in pairs]
    surface(s,key,rails,flip=rev)


def nose_laminate(s,key,k,perimeter,d=.002,rev=False,steps_n=3):
    ring = fine_arc(perimeter,.041,True)
    c = sum((Vector(p) for p in perimeter),Vector((0.,0.)))/len(perimeter)
    rows = [[brow_side(k,x,y,d) for x,y in inset(ring,t,c)] for t in seq(.0,.958,steps_n)]
    surface(s,key,rows,True,rev)
    poly(s,key,rows[-1],rev)


def nose_stamp(s,key,text,k,c,w,h,d=.003,rev=False,gaps=True):
    along = -1 if rev else 1
    for line in stencil(text,w,h,gaps,subdivide=.042):
        poly(s,key,[brow_side(k,c[0]+along*x,c[1]+y,d) for x,y in line])

def arch_ribbon(s,key,k,points,width,d=.002,step=.06,loop=False,rev=False):
    pairs = strip_rows(points,width,step,loop)
    rails = [[fore(k,u,v,d) for u,v in pair] for pair in pairs]
    surface(s,key,rails,flip=rev)


def arch_laminate(s,key,k,perimeter,d=.002,rev=False,steps_n=3):
    ring = fine_arc(perimeter,.041,True)
    c = sum((Vector(p) for p in perimeter),Vector((0.,0.)))/len(perimeter)
    rows = [[fore(k,x,y,d) for x,y in inset(ring,t,c)] for t in seq(.0,.958,steps_n)]
    surface(s,key,rows,True,rev)
    poly(s,key,rows[-1],rev)

def outboard_axis(k):
    return (k,HINGE_DELTA[0],HINGE_DELTA[1])

def hinge_station(k,x):
    return (k*x,7.657+(x-1.31)*HINGE_DELTA[0],3.495+(x-1.31)*HINGE_DELTA[1])

def wing_section(k,x,t,surface_side,d=.0):
    xx,q,z = hinge_station(k,x)
    shape = ((.0,.0,.0),(.005,.046,-.039),(.022,.089,-.074),
        (.059,.134,-.114),(.126,.178,-.154),(.237,.214,-.189),
        (.429,.239,-.203),(.644,.237,-.195),(.832,.205,-.168),
        (.96,.167,-.131),(1.,.145,-.111))
    dy = (1.-t)*(-1.84+.027*fade(x,.807,5.996))
    # The last section rounds into the recessed wingtip collar behind
    # the vertical fence; the broad airfoil face is not exposed there.
    fairing = fade(x,6.015,6.348)
    dy += .947*fairing*(1.-t)
    z -= .077*fairing
    dz = loft(t,shape,1 if surface_side>0 else 2)*(1.-.376*fairing)
    return (xx,q-.138+dy,z+dz*(1.-.037*fade(x,1.55,5.753))+surface_side*d)

def flap_section(k,x,t,face,d=.0):
    c = Vector(hinge_station(k,x))
    outline = ((-.117,0.,0.),(-.114,.024,-.023),(-.101,.054,-.051),(-.072,.082,-.079),
        (-.033,.112,-.093),(.0,.123,-.094),(.173,.127,-.094),(.52,.078,-.086),
        (.86,.011,-.069),(.983,-.041,-.058),(1.,-.049,-.052))
    z = loft(t,outline,1 if face>0 else 2)
    q = t*(.714-.018*fade(x,1.456,6.18))
    shift = Vector((0.,q,z+face*d))
    return c+Quaternion(Vector(outboard_axis(k)),-k*radians(FLAP_ANGLE))@shift

def panel_cap(s,mat,shape,xpositive):
    rev = mathutils.geometry.normal(shape).x<0
    center = sum((Vector(p) for p in shape),Vector((.0,.0,.0)))/len(shape)
    for j,p in enumerate(shape):
        if (Vector(p)-Vector(shape[j-1])).length>.000001:
            poly(s,mat,[shape[j-1],p,center],rev==xpositive)

def shroud_data(q):
    arch = [
        (3.387,.571,2.893,2.804,.718),
        (3.728,.801,2.933,2.881,.631),
        (4.309,.971,3.027,2.808,.609),
        (4.839,1.169,3.206,2.783,.543),
        (5.341,1.238,3.511,2.779,.542),
        (5.79,1.25,3.727,2.765,.553),
        (6.512,1.26,3.816,2.749,.558),
        (7.714,1.257,3.799,2.745,.579),
        (8.156,1.231,3.702,2.749,.623),
        (8.677,1.195,3.435,2.776,.652),
        (9.525,1.167,3.201,2.784,.691),
        (10.507,1.091,3.074,2.799,.728),
        (11.744,1.014,2.988,2.822,.736),
        (12.799,.771,2.919,2.858,.737),
        (13.114,.574,2.895,2.837,.742)]
    return tuple(loft(q,arch,j) for j in range(1,5))

def shroud(k,q,t,d=.0,profile=None):
    w,h,base,p = profile if profile else shroud_data(q)
    x = w*max(.0,sin(t))**p
    z = base+(h-base)*max(.0,cos(t))**p
    return (k*(x+d*sin(t)),q,z+d*cos(t))

def roof_point(x,q,d=.0):
    w,h,base,p = shroud_data(q)
    z = base+(h-base)*max(.0,1.-clamp(abs(x)/w)**(2./p))**(.5*p)
    return (x,q,z+d)

def fin_height(h):
    # The tip and the broad socket below the tailplane are quite distinct.
    data = ((2.095,15.851,16.742,.031),(2.107,15.703,16.886,.072),
        (2.134,15.621,17.147,.089),(2.19,15.565,17.407,.103),
        (2.332,15.494,17.415,.114),(2.839,15.228,17.418,.119),
        (2.924,15.191,17.42,.121),(3.027,15.213,17.421,.119),
        (3.88,15.552,17.428,.107),(4.747,15.902,17.436,.084),
        (5.335,16.144,17.416,.068),(5.404,16.179,17.405,.064),
        (5.434,16.216,17.401,.052),(5.447,16.306,17.4,.043),
        (5.457,16.431,17.393,.028))
    return tuple(loft(h,data,i) for i in (1,2,3))

def rudder_axis(h):
    return 17.006+.046*(h-3.764)

def fin_point(k,q,h,d=.0,face=1):
    front,end,t = fin_height(h)
    u = clamp((q-front)/(end-front))
    curve = ((.0,.0),(.001,.117),(.009,.26),(.027,.431),(.077,.666),
              (.23,.953),(.327,1.),(.56,.923),(.79,.69),(.992,.144),(1.,.102))
    x = t*loft(u,curve)
    return (k*(TAIL_X+face*(x+d)),q,h)

def stabilizer(x,t,face,d=.0):
    z = 3.058-.085*abs(x)/TAIL_X
    lead = 14.933+.267*abs(x)/TAIL_X
    chord = 16.543-lead
    data = ((.0,.0,.0),(.003,.031,-.029),(.021,.064,-.062),
            (.079,.095,-.102),(.22,.12,-.136),(.419,.134,-.141),
            (.613,.131,-.121),(.813,.101,-.106),(1.,.077,-.079))
    return (x,lead+t*chord,z+loft(t,data,1 if face>0 else 2)+face*d)

def elevator_leaf(x,t,j,d=.0):
    z = 3.058-.085*abs(x)/TAIL_X
    data = ((-.079,.0),(-.076,.021),(-.051,.059),(-.012,.076),
        (.084,.077),(.51,.042),(.896,.019),(1.,.005))
    q = 16.646+t*.778 if t>0 else 16.646+t
    return (x,q,z+j*(loft(t,data)+d))
def tail_ribbon(s,key,k,points,width,d=.002,step=.06,loop=False,rev=False):
    pairs = strip_rows(points,width,step,loop)
    rails = [[fin_point(k,u,v,d) for u,v in pair] for pair in pairs]
    surface(s,key,rails,flip=rev)


def tail_laminate(s,key,k,perimeter,d=.002,rev=False,steps_n=3):
    ring = fine_arc(perimeter,.041,True)
    c = sum((Vector(p) for p in perimeter),Vector((0.,0.)))/len(perimeter)
    rows = [[fin_point(k,x,y,d) for x,y in inset(ring,t,c)] for t in seq(.0,.958,steps_n)]
    surface(s,key,rows,True,rev)
    for j,p in enumerate(rows[-1]):
        poly(s,key,[rows[-1][j-1],p,fin_point(k,c[0],c[1],d)],rev)


def tail_stamp(s,key,text,k,c,w,h,d=.003,rev=False,gaps=True):
    along = -1 if rev else 1
    for line in stencil(text,w,h,gaps,subdivide=.042):
        poly(s,key,[fin_point(k,c[0]+along*x,c[1]+y,d) for x,y in line])

def pod_profile(region,z):
    # Three adjoining shells leave true apertures at the flared intake
    # and the inset lower outlet. Height and depth remain independent.
    if region=='post':
        bands = (
            (1.319,.239,5.947,6.784,.412),
            (1.904,.303,5.998,6.929,.451),
            (2.306,.354,5.977,6.991,.515),
            (2.721,.416,6.003,7.063,.593),
            (3.319,.48,6.058,7.138,.771),
            (3.87,.509,6.07,7.193,.859),
            (4.349,.523,6.12,7.236,.914),
            (4.867,.519,6.174,7.256,.955),
            (5.265,.494,6.216,7.263,.977),
            (5.464,.489,6.270,7.254,.996),
            (5.563,.481,6.282,7.243,1.),
            (5.642,.479,6.283,7.241,1.),
            (5.693,.476,6.286,7.238,1.))
    elif region=='bow':
        bands = (
            (1.955,.175,5.658,6.145,.426),
            (1.998,.219,5.539,6.209,.432),
            (2.112,.245,5.497,6.362,.511),
            (2.256,.273,5.479,6.417,.595),
            (2.413,.341,5.478,6.497,.588),
            (2.596,.383,5.481,6.558,.683),
            (3.193,.419,5.455,6.61,.771),
            (3.621,.448,5.437,6.633,.783),
            (4.13,.493,5.404,6.649,.801),
            (4.648,.514,5.405,6.638,.809),
            (4.958,.523,5.427,6.595,.791),
            (5.17,.507,5.466,6.508,.819),
            (5.243,.49,5.494,6.415,.843),
            (5.279,.469,5.523,6.345,.874),
            (5.293,.449,5.558,6.302,.891))
    else:
        bands = (
            (1.216,.288,5.681,6.819,.237),
            (1.237,.305,5.657,6.832,.248),
            (1.614,.334,5.588,6.907,.258),
            (2.071,.383,5.507,6.908,.274),
            (2.273,.394,5.48,6.836,.284),
            (2.314,.383,5.501,6.813,.289),
            (2.354,.349,5.564,6.752,.301),
            (2.369,.316,5.658,6.675,.348))
    return tuple(loft(z,bands,i) for i in range(1,5))

def intake_brow(x,q,z,inside=False):
    # The middle of the rounded lip is scalloped, leaving the crown
    # of the central blister visible from the front at eye level.
    drop = .1371*fade(q,6.058,5.618)*max(.0,1.-(x/.469)**2)**.78
    return z-drop*fade(z,5.039 if inside else 4.689,5.282)

def pod_ring(k,region,z,t,d=.0,data=None,inside=False):
    w,front,rear,p = data if data else pod_profile(region,z)
    x = CENTER+(w+d)*signpow(cos(t),p)
    q = (front+rear)*.5+((rear-front)*.5+d)*signpow(sin(t),p)
    if region=='bow' and front<5.85 and z>4.689:
        z = intake_brow(x-CENTER,q,z,inside)
    return (k*x,q,z)

def pod_side(k,region,q,z,d=.0):
    w,front,rear,p = pod_profile(region,z)
    v = clamp(abs(2*q-front-rear)/(rear-front))
    x = w*max(.0,1.-v**(2./p))**(.5*p)
    if region=='bow':
        z = intake_brow(x,q,z)
    return (k*(CENTER+x+d),q,z)

def bow_face(k,x,z,d=.0):
    w,front,rear,p = pod_profile('bow',z)
    q = (front+rear)*.5-(rear-front)*.5*max(.0,1.-clamp(abs(x)/w)**(2./p))**(.5*p)
    return (k*(x+CENTER),q-d,intake_brow(x,q,z))

def outboard_id(k):
    return 'port' if k>0 else 'starboard'

def nacelle(k):
    return component('tilt-'+outboard_id(k))

def proprotor(k):
    return component('rotor-'+outboard_id(k))

def post_at(k,xyz):
    x,q,h = xyz
    return (k*x,q,h)

def join_pod(s,key,k,z,profile,steps_n=84):
    w,front,rear,p = profile
    return [pod_ring(k,'bow',z,t,data=profile,inside=key=='lip') for t in seq(.0,tau,steps_n)[:-1]]

def cap_ring(s,key,pts,normal_positive):
    c = sum((Vector(p)for p in pts),Vector((.0,.0,.0)))/len(pts)
    for j,p in enumerate(pts):
        poly(s,key,[pts[j-1],p,c],not normal_positive)
def pod_curvenormal(k,region,u,v,rev=False):
    e = .00025
    a = Vector(pod_side(k,region,u+e,v))-Vector(pod_side(k,region,u-e,v))
    b = Vector(pod_side(k,region,u,v+e))-Vector(pod_side(k,region,u,v-e))
    d = a.cross(b).normalized()
    return -d if rev else d


def pod_ribbon(s,key,k,region,points,width,d=.002,step=.06,loop=False,rev=False):
    pairs = strip_rows(points,width,step,loop)
    rails = [[pod_side(k,region,u,v,d) for u,v in pair] for pair in pairs]
    surface(s,key,rails,flip=rev)


def pod_laminate(s,key,k,region,perimeter,d=.002,rev=False,steps_n=3):
    ring = fine_arc(perimeter,.041,True)
    c = sum((Vector(p) for p in perimeter),Vector((0.,0.)))/len(perimeter)
    rows = [[pod_side(k,region,x,y,d) for x,y in inset(ring,t,c)] for t in seq(.0,.958,steps_n)]
    surface(s,key,rows,True,rev)
    center = sum((Vector(p) for p in rows[-1]),Vector((.0,.0,.0)))/len(ring)
    for i,pt in enumerate(rows[-1]):
        poly(s,key,[rows[-1][i-1],pt,center],rev)


def pod_stamp(s,key,text,k,region,c,w,h,d=.003,rev=False,gaps=True):
    along = -1 if rev else 1
    for line in stencil(text,w,h,gaps,subdivide=.042):
        poly(s,key,[pod_side(k,region,c[0]+along*x,c[1]+y,d) for x,y in line])

def cowl_curvenormal(k,u,v,rev=False):
    e = .00025
    a = Vector(bow_face(k,u+e,v))-Vector(bow_face(k,u-e,v))
    b = Vector(bow_face(k,u,v+e))-Vector(bow_face(k,u,v-e))
    d = a.cross(b).normalized()
    return -d if rev else d


def cowl_ribbon(s,key,k,points,width,d=.002,step=.06,loop=False,rev=False):
    pairs = strip_rows(points,width,step,loop)
    rails = [[bow_face(k,u,v,d) for u,v in pair] for pair in pairs]
    surface(s,key,rails,flip=rev)


def cowl_laminate(s,key,k,perimeter,d=.002,rev=False,steps_n=3):
    ring = fine_arc(perimeter,.041,True)
    c = sum((Vector(p) for p in perimeter),Vector((0.,0.)))/len(perimeter)
    rows = [[bow_face(k,x,y,d) for x,y in inset(ring,t,c)] for t in seq(.0,.958,steps_n)]
    surface(s,key,rows,True,rev)
    center = sum((Vector(p) for p in rows[-1]),Vector((.0,.0,.0)))/len(ring)
    for i,pt in enumerate(rows[-1]):
        poly(s,key,[rows[-1][i-1],pt,center],rev)

def axle_name(k):
    return 'main-fork-'+outboard_id(k) if k else 'nose-fork'

def undercarriage(part,name,p,axis,degrees,start,stop,travel=None,parent=None):
    o = joint(group(part,name,p,parent),'gear',axis,degrees,travel)
    o['sequence'] = [0.,0.,float(start),0.,float(stop),1.,1.,1.]
    return o

def settling_leg(tag,title,p,base,shift):
    # A small visual extension after the tyres leave the ground gives
    # the unloaded silhouette seen in the airborne views. All vertical
    # offsets are estimates and are independent of the retraction stroke.
    spring = joint(group(tag,title,p,base),'gear',Z,0.,shift)
    spring['sequence'] = [0.,0.,.127,0.,.208,1.,.316,1.,.428,0.,1.,0.]
    return spring

def nested_sleeve(s,key,c,z1,z2,r,inner):
    # Return the rim and interior wall to give the next sliding section
    # a real opening. No solid rods occupy the same volume.
    a,b,crown = r-.002,inner+.001,.003
    p = c[0],c[1],.0
    profile = [(z1,a),(z1+crown,r),(z2-crown,r),(z2,a),
           (z2,b),(z2-.002,inner),(z1+.002,inner),(z1,b),(z1,a)]
    revolve(s,key,p,Z,profile,31)

def main_seat(k,inner):
    return (k*1.297,MAIN[1],.524) if inner else (k*2.124,MAIN[1],BAY_LIP-.003)

def open_leaf(s,k,inner):
    # Build on the curvature of the belly cutout and transform the
    # complete leaf with fittings to the deployed (parked) position.
    seat = Vector(main_seat(k,inner))
    angle = k*(INNER_GATE_ANGLE if inner else -OUTER_GATE_ANGLE)
    rotation = Quaternion(Vector(Y),radians(angle))
    v = s[0]
    v[:] = [seat+rotation@(Vector(p)-seat) for p in v]
    part = ('inner-door-' if inner else 'outer-door-')+outboard_id(k)
    name = named(k)+(' inner' if inner else ' outer')+' wheel door'
    pivot = undercarriage(part,name+' • hinge',seat,Y,-angle,
                         .673 if inner else .658,.756 if inner else .74)
    assemble(s,'inner-door' if inner else 'main-door',name+' • formed panel and stiffeners',parent=pivot)

def forward_seat(k,q):
    return (k*.321,q,.564 if q<1.224 else .489)

def front_leaf(s,k,start):
    offset = Vector((k*.222,.0,-.048))
    parent = component('nose-slide-'+outboard_id(k))
    seat = Vector(forward_seat(k,start))+offset
    v = s[0]
    v[:] = [Vector(p)+offset for p in v]
    label = 'front' if start<1.224 else 'aft'
    part = 'nose-'+label+'-door-'+outboard_id(k)
    name = named(k)+' nose door • '+label
    pivot = joint(group(part,name+' hinge',seat,parent),'gear',Y,-k*NOSE_GATE_ANGLE)
    a,b = (.217,.334)if label=='front'else (.209,.328)
    c,d = (.633,.744)if label=='front'else (.641,.751)
    pivot['sequence'] = [0.,0.,a,0.,b,1.,c,1.,d,0.,1.,0.]
    assemble(s,'nose-door',name+' leaf',parent=pivot)
# Assembly: airframe_finish
def airframe_finish(root):
    # The display airframe first rises as a rigid unit so the long rotating
    # blades clear the floor before the two nacelles start to pivot.
    joint(group('pose','Airframe display lift',DATUM,root),'rise',Z,0.,(0.,0.,LIFT))
    table = [
        ('skin','Marine green lacquer','46472A',.138,.146),
        ('patch','Green panel variation','414128',.182,.178),
        ('field','Green access panel','4C4B32',.159,.197),
        ('chine','Fairing green','46472A',.145,.142),
        ('cowling','Nacelle enamel','484729',.141,.155),
        ('lip','Leading edge green','33381D',.19,.254),
        ('belly','Belly and rear ramp','383821',.119,.243),
        ('flat','Matte olive','393D28',.114,.522),
        ('mat','Anti-glare screen','191F20',.106,.474),
        ('line','Fine skin joints','20221A',.169,.407),
        ('joint','Shadow in joints','101315',.123,.599),
        ('stud','Painted fasteners','515338',.217,.331),
        ('salmon','Faded service stencil','A39A7D',.098,.454),
        ('white','Livery and lettering','F5F1E7',.088,.251),
        ('cream','Warning stencil','E9E3CF',.061,.369),
        ('tan','Warm grey stencil','C6BA9F',.081,.434),
        ('red','Flag · old red','BA2234',.063,.306),
        ('blue','Flag · national blue','17233C',.066,.314),
        ('strip','Anti-slip paint','323436',.069,.716),
        ('edge','Sealed leading edge','43443D',.378,.391),
        ('alloy','Brushed aluminium','B5BABD',.79,.316),
        ('bright','Rolled encapsulation','E2E3DE',.852,.249),
        ('clad','Aluminium facing','B2B4B5',.628,.433),
        ('blade','Proprotor · graphite upper','202832',.208,.304),
        ('carbon','Proprotor · dark underside','141A22',.169,.347),
        ('cap','Spinner enamel','131925',.185,.197),
        ('sleeve','Blade cuffs','222834',.216,.377),
        ('tape','Leading edge tape','4E5453',.472,.334),
        ('boot','Rubber boots','13171A',.046,.568),
        ('frit','Glazing channel','141717',.138,.446),
        ('black','Soft black','171C21',.064,.431),
        ('rubber','Tyre tread','131518',.017,.685),
        ('sidewall','Tyre sidewalls','1A1D20',.024,.639),
        ('badge','Tyre embossed markings','2C3032',.019,.589),
        ('chrome','Polished chrome','D9DBDB',.963,.17),
        ('shock','Sliding strut','BDC7C5',.927,.205),
        ('wheel','Cast wheel','C6C5BE',.69,.39),
        ('rim','Machined seats','DBDCD8',.811,.307),
        ('strut','Struts · painted silver','A8AEAA',.607,.331),
        ('spun','Brushed steel','878889',.857,.351),
        ('steel','Bolt steel','A9A7A2',.804,.368),
        ('plug','Steel fasteners','615F59',.623,.394),
        ('brass','Brass fittings','997C47',.721,.325),
        ('wire','Cable wraps','49463B',.084,.553),
        ('hose','Pipe insulation','1C2123',.128,.595),
        ('void','Deep openings','080B0C',.021,.841),
        ('grille','Radiator core','353934',.691,.506),
        ('inner','Bay lining','4A5145',.274,.49),
        ('rib','Bay stiffeners','6B7166',.383,.451),
        ('cam','Sensor pearl','BBBBB9',.259,.286),
        ('gunmetal','Warm dark metal','474643',.688,.382),
        ('patina','Heat-aged alloy','70675F',.812,.421),
        ('char','Soot','181717',.102,.742),
        ('panel','Instrument grey','252928',.116,.568),
        ('dial','Black instruments','0F1214',.139,.328),
        ('display','Cockpit display glass','0A1116',.412,.267),
        ('card','Slate instrument cards','3E5960',.085,.472),
        ('bakelite','Panel knobs','313438',.157,.485),
        ('mirror','Mirror back','556071',.899,.103),
        ('olive','Seat fabric','555841',.048,.727),
        ('hide','Headrest · black vinyl','1C2123',.042,.527),
        ('canvas','Interior padding','555950',.028,.759),
        ('web','Webbing','958E76',.012,.754),
        ('stitch','Heavy thread','C9C0A7',.014,.831),
        ('liner','Cabin acoustic lining','5B605D',.081,.649),
        ('floor','Scuffed ramp','444849',.411,.488),
        ('gold','Safety yellow','E6AC34',.095,.293),
        ('lamp','Lamp reflector','EFECE5',.841,.251)
    ]
    for key,title,rgb,m,r in table:
        paint(key,title,rgb,m,r)
    paint('glass','Windshield · neutral blue','455566',.426,.081,.267)
    paint('screen','Port light · deep tint','2B3541',.351,.112,.67)
    paint('visor','Skylight filter','1B273A',.379,.087,.722)
    paint('lens','Lamp lens','C5D1DA',.213,.149,.311)
    paint('clear','Optical window','444766',.338,.117,.591)
    paint('port','Port red','BF1826',.081,.175,1.,.54)
    paint('starboard','Starboard green','1D8667',.143,.181,1.,.56)
    paint('warm','Amber indicator','EEA934',.087,.161,1.,.35)
    paint('frosted','Clear marker','DBE2DE',.184,.137,1.,.22)
# Assembly: flight_deck_shell
def flight_deck_shell(root):
    skin,rings,trans = batch(),batch(),batch()
    # The windshield, cheek panels and overhead glazing cut true openings
    # in the nose loft. Crown and keel rows meet at the centre.
    apertures = fore_windows()
    notch = nose_opening()
    for k in SIDES:
        us = seq(.0,1.,108)
        hs = sorted([round(h,7) for h in steps(KEEL,BROW,112)])
        rim = notch+[(u,hs[0])for u in us if u>notch[-1][0]]+[(us[-1],h) for h in hs[1:]]
        rim += [(u,hs[-1])for u in us[-2::-1]]+[(us[0],h)for h in hs[-2:0:-1] if h>notch[0][1]]
        field = [(u,h)for u in us[1:-1] for h in hs[1:-1]]
        pts,tri = constrained(rim,apertures,field)
        v = [fore(k,u,min(BROW,max(KEEL,h))) for u,h in pts]
        layer(skin,'skin',v,tri,k<0)
        for j,curve in enumerate(apertures):
            framed_window(rings,trans,k,j,curve)
    assemble(weld(skin),'forebody','Cockpit shell • compound-curved nose')
    assemble(rings,'windscreen-frame','Window sections • fillets and neoprene seals')
    assemble(trans,'windscreen','Windshields, upper and cheek glazing')
# Assembly: cabin_shell
def cabin_shell(root):
    body,light,seals = batch(),batch(),batch()
    for k in SIDES:
        qs = seq(NECK,HINGE,111)
        hs = [round(h,7) for h in steps(KEEL,BROW,112)]
        ring = [(q,hs[0]) for q in qs]+[(qs[-1],h) for h in hs[1:]]
        ring += [(q,hs[-1]) for q in qs[-2::-1]]+[(qs[0],h) for h in hs[-2:0:-1]]
        windows = portholes(k)
        cuts = [[(q,cabin_range(q,h)) for q,h in path] for path in windows]
        pts,tri = constrained(ring,cuts,[(q,h)for q in qs[1:-1]for h in hs[1:-1]])
        layer(body,'skin',[cabin_side(k,q,h) for q,h in pts],tri,k<0)
        for perimeter in windows:
            gasket = [
                ('patch',.0,.0),('field',.0035,.026),('skin',.004,.065),('frit',.002,.116),
                ('boot',-.003,.139),('frit',-.028,.152),('panel',-.056,.1),('panel',-.062,-.025)]
            for j,(key,d,f) in enumerate(gasket[1:]):
                prev,d0,f0 = gasket[j]
                hoop(seals,key,k,perimeter,d0,d,f0,f)
            poly(light,'screen',[side(k,q,h,-.009) for q,h in inset(perimeter,.132)],k<0)
            for q,h in inset(perimeter,.047)[::5]:
                nail(seals,'stud',side(k,q,h,.0044),(k,0,0),.0039)
    assemble(weld(body),'fuselage','Marine green • straight-sided cabin')
    assemble(light,'porthole','Port and starboard cabin lights')
    assemble(seals,'porthole-ring','Rebated rubber and aluminium window reveals')
# Assembly: tail_cone
def tail_cone(root):
    skin,finish = batch(),batch()
    hinges = seq(HINGE,GATE,67)
    top_rail = seq(GATE,16.447,65)
    for k in SIDES:
        for arch,stations in ((True,hinges),(False,top_rail)):
            rows = []
            for q in stations:
                profile = shell_data(q)
                level = under(q,CLEAR_X)[2] if arch else profile[2]
                heights = steps(level,profile[1],90 if arch else 112)
                row = [(k*width_at(profile,h),q,h) for h in heights]
                if arch:
                    row[0] = under(q,k*CLEAR_X)
                rows.append(row)
            surface(skin,'skin',rows,flip=k>0)
        # Jambs along the cutout make the rise of the cargo sill visible.
        outside = [under(q,k*CLEAR_X) for q in hinges]
        inside = [(k*CLEAR_X,q,h+.086) for x,q,h in outside]
        surface(finish,'belly',[outside,inside],flip=k>0)
        surface(finish,'inner',[inside,[(k*1.065,q,h+.054)for x,q,h in inside]],flip=k>0)
        tube(finish,'boot',[(x,q,h+.04)for x,q,h in outside],.0067,8)
        underlip = [[under(q,k*x) for x in seq(.0,CLEAR_X,28)]for q in seq(HINGE,10.439,5)]
        surface(finish,'belly',underlip,flip=k>0)
        surface(finish,'joint',[underlip[-1],[(x,q,.769) for x,q,h in underlip[-1]]],flip=k>0)
        roof = [under(GATE,k*x) for x in seq(.0,CLEAR_X,28)]
        overlap = [(x,13.161,h+.202) for x,q,h in roof]
        surface(finish,'belly',[roof,overlap],flip=k<0)
        surface(finish,'inner',[overlap,[(x,13.055,2.569)for x,q,h in overlap]],flip=k>0)
    p = shell_data(16.447)
    cap = [(k*width_at(p,h),16.447,h)for k in SIDES
           for h in steps(p[2],p[1],52)[::k][:-1]]
    poly(skin,'belly',cap)
    assemble(weld(skin),'tailcone','Tapered aft cabin and tail-bridge shell')
    assemble(finish,'ramp-surround','Ramp jambs and sill overlaps')
# Assembly: loading_ramp
def ramp_point(x,q,d=.0):
    return (x,q,SILL+.523*(q-10.532)+d)

def loading_ramp(root):
    floor,edgework,tread = batch(),batch(),batch()
    w = CLEAR_X-.013
    start,end = 10.55,13.097
    rail = seq(-w,w,56)
    underside = [[under(q,x) for x in rail]for q in seq(10.589,13.139,66)]
    walking = [[ramp_point(x,q) for x in rail]for q in seq(start,end,66)]
    surface(floor,'belly',underside,flip=True)
    surface(floor,'floor',walking)
    for idx in (0,-1):
        surface(floor,'belly',[[row[idx]for row in grid]for grid in (underside,walking)],flip=idx==0)
    surface(floor,'belly',[underside[-1],walking[-1]],flip=True)
    surface(floor,'inner',[underside[0],walking[0]])
    d = Vector((0.,1.,.523)).normalized()
    n = Vector(X).cross(d)
    for k in SIDES:
        for x,r,key in ((.868,.053,'alloy'),(.756,.062,'clad'),(.419,.051,'alloy'),(.057,.033,'clad')):
            block(edgework,key,Vector(ramp_point(k*x,11.791))+.006*n,(r,2.868,.016),.009,.002,(X,d,n))
            if x>.2:
                for q in seq(10.636,12.966,17):
                    nail(edgework,'plug',Vector(ramp_point(k*x,q))+.0148*n,n,.0071)
        for a,b in ((.109,.37),(.496,.692)):
            for j,q in enumerate(seq(10.633,12.971,17)):
                c = ramp_point(k*(a+b)*.5,q,.0017)
                block(tread,'strip',c,(b-a,.138,.004),.007,.001,(X,d,n),2)
        for q in seq(10.811,12.973,6):
            center = Vector(ramp_point(k*.822,q))
            pin(edgework,'joint',center,n,.031,.011,28,.0025)
            torus(edgework,'spun',center+.007*n,n,.0224,.0045,26,7)
            pin(edgework,'steel',center+.009*n,d,.005,.049,10)
        for q in seq(10.829,12.848,5):
            x = k*.729
            p = under(q,x,.004)
            pin(tread,'belly',p,n,.061,.013,39,.004)
            torus(tread,'line',Vector(p)-.006*n,n,.038,.0042,34,7)
            pin(tread,'joint',Vector(p)-.005*n,n,.023,.007,27)
        for q in (10.971,12.783):
            for j in range(7):
                x = (.11+.087*j)*k
                nail(tread,'stud',under(q,x,.004),-n,.0067)
        surface(tread,'line',[[under(q,k*x,.0034)for x in (.778,.785)] for q in seq(10.614,13.119,42)],flip=k>0)
    for q in (10.794,11.936,12.836):
        surface(tread,'line',[[under(v,x,.0034)for v in (q,q+.0064)] for x in rail])
    for x in seq(-.71,.71,7):
        h = under(13.14,x)[2]
        block(edgework,'boot',(x,13.139,h+.056),(.082,.027,.072),.012,.004)
        nail(edgework,'steel',(x,13.154,h+.055),Y,.0092)
    # Continuous transverse hinge with alternate fixed knuckles.
    fixed = batch()
    for j,x in enumerate(seq(-.808,.808,15)):
        v = floor if j%2 else fixed
        p = (x,10.502,.651)
        pin(v,'spun',p,X,.048,.097,22,.003)
        pin(v,'gunmetal',p,X,.026,.105,16,.001)
        if j%2:
            block(v,'spun',(x,10.561,.659),(.086,.092,.041),.005,.003)
        else:
            block(v,'inner',(x,10.435,.651),(.087,.098,.036),.005,.003)
    assemble(fixed,'ramp-hinge','Fixed knuckles')
    motion = joint(group('door-aft','Lower loading ramp',(0.,10.502,.651)),'hatch',X,-36.78)
    assemble(floor,'ramp','Rising lower ramp • curved fairing',parent=motion)
    assemble(edgework,'ramp-rails','Roller tracks and recessed tiedowns',parent=motion)
    assemble(tread,'ramp-tread','Nonskid panels and underside covers',parent=motion)
# Assembly: cabin_lining
def cabin_lining(root):
    # An abbreviated non-operational interior, seen through the cabin lights
    # and rear opening. Seat rails and trim are illustrative.
    liner,stow,rails = batch(),batch(),batch()
    for k in SIDES:
        rings = portholes(k)
        outside = [(3.097,.777),(10.42,.777),(10.42,2.615),(3.097,2.615)]
        slab(liner,'liner',(k*1.032,0.,0.),Y,Z,outside,rings,.028)
        for ring in rings:
            m = [(k*1.018,q,h) for q,h in ring]
            s = [side(k,q,h,-.062) for q,h in ring]
            surface(liner,'liner',[m,s],True,k>0)
            tube(liner,'panel',m,.012,8,True)
        # Aft surround follows the ramp's compound taper.
        curve = [(q,under(q,.997)[2]+.026)for q in seq(10.414,13.119,30)]
        curve.extend([(13.119,2.622),(10.414,2.622)])
        slab(liner,'inner',(k*.968,0.,0.),Y,Z,curve,[],.049)
        for j,q in enumerate([3.264,3.69,4.203,4.769,5.348,5.976,6.601,7.211,7.83,8.4,9.071,9.65,10.19,10.584,11.14,11.86,12.458]):
            low = max(.819,under(q,.956)[2]+.109)
            x = k*(.989 if q<10.36 else .955)
            block(liner,'rib',(x,q,(low+2.572)/2),(.059,.063,2.572-low),.018,.007,n=2)
            corner = [(x,q,2.496),(.881*k,q,2.597),(.683*k,q,2.616)]
            tube(liner,'rib',corner,.031,9)
            for h in seq(low+.071,2.504,4):
                nail(liner,'plug',(x-.031*k,q,h),(-k,0,0),.0091)
            if k>0:
                block(liner,'rib',(0.,q,2.612),(1.641,.043,.057),.012,.007)
        for dx in (.0,.042,.084):
            tube(rails,'hose' if dx else 'steel',[(k*(.836+dx),q,2.487) for q in (3.251,7.611,12.914)],.014,9)
        for q in (3.736,5.042,6.331,7.638,9.183,10.735,12.245):
            block(rails,'spun',(k*.439,q,2.58),(.128,.468,.043),.024,.007)
            block(rails,'frosted',(k*.439,q,2.55),(.089,.421,.026),.016,.005)
        for x in (.058,.421,.762,.874):
            block(rails,'clad',(k*x,6.732,.779),(.041,7.379,.016),.011,.003)
        for q in seq(3.396,10.201,18):
            for x in (.231,.58):
                block(rails,'strip',(k*x,q,.778),(.252,.338,.009),.012,n=2)
            pin(rails,'joint',(k*.942,q,.784),Z,.032,.009,18)
            torus(rails,'spun',(k*.942,q,.791),Z,.023,.005,16,5)
        # Deep canvas benches face the central aisle.
        for j,q in enumerate(seq(4.664,9.807,9)):
            x = k*.828
            block(stow,'olive',(x,q,1.148),(.363,.528,.089),.044,.024,n=3)
            block(stow,'canvas',(k*.977,q,1.505),(.518,.597,.078),.035,.017,(Y,Z,X),3)
            for y in (q-.195,q+.195):
                rod(stow,'steel',(k*.954,y,.797),(k*.706,y,1.112),.015,10)
                rod(stow,'spun',(k*.69,y,1.109),(k*.976,y,1.109),.023,12)
                rod(stow,'inner',(k*.948,y,1.12),(k*.977,y,1.864),.013,11)
                block(stow,'web',(k*.929,y,1.521),(.037,.572,.012),.005,.002,(Y,Z,X),2)
                block(stow,'spun',(k*.917,y,1.387),(.046,.056,.023),.004,.004,(Y,Z,X),2)
            rotate = .197*(-1)**j*k
            block(stow,'web',(k*.824,q,1.203),(.059,.47,.017),.006,.003,
                ((cos(rotate),sin(rotate),0.),(-sin(rotate),cos(rotate),0.),Z),2)
        rod(stow,'inner',(k*.695,4.439,1.11),(k*.695,10.092,1.11),.021,14)
    block(liner,'floor',(0.,6.766,.739),(2.052,7.302,.076),.035,.009)
    block(liner,'liner',(0.,8.121,2.66),(1.986,10.031,.106),.053,.021)
    partition(liner,'panel',3.14,.079)
    block(liner,'inner',(0.,3.19,1.75),(1.174,.053,1.755),.013,.003)
    block(liner,'strip',(0.,3.225,1.743),(.023,.02,1.688),.005,.001)
    assemble(liner,'cabin-liner','Partial cabin • padded side liners and tapered ramp jambs')
    assemble(rails,'cabin-floor','Longitudinal tracks, overhead lamps and cable runs')
    assemble(stow,'cabin-benches','Facing fabric seats and webbing')
# Assembly: flight_instruments
def mfd(s,p,u,v,w,h):
    # Inactive displays, with raised bezels and inset rows of soft keys.
    c = Vector(p)
    i,j = Vector(u).normalized(),Vector(v).normalized()
    n = i.cross(j).normalized()
    frame = (i,j,n)
    block(s,'black',c,(w,h,.034),.018,.004,frame)
    block(s,'panel',c+.019*n,(w*.976,h*.971,.012),.009,.002,frame)
    block(s,'display',c+.026*n,(w*.762,h*.768,.005),.005,.001,frame)
    # Recess and inner gasket return around the dark, unlit glass.
    framepath = [c+i*x+j*y+n*.0282 for x,y in fillet(w*.39,h*.391,.012,3)]
    tube(s,'boot',framepath,.0043,7,True)
    if w>.221:
        cover = [c+i*x+j*y+n*.026 for x,y in fillet(w*.491,h*.49,.016,3)]
        tube(s,'gunmetal',cover,.0019,6,True)
    for k in SIDES:
        for y in seq(-.298,.298,6):
            pos = c+.026*n+.435*k*w*i+y*h*j
            block(s,'bakelite',pos,(.017,.013,.008),.003,.001,frame,2)
            poly(s,'cream',[pos+n*.0044+i*a+j*b for a,b in
                            ((-.003,-.0006),(.003,-.0006),(.003,.0007),(-.003,.0007))])
        for x in seq(-.293,.293,5):
            pos = c+.026*n+.432*k*h*j+x*w*i
            block(s,'bakelite',pos,(.019,.011,.006),.002,.001,frame,2)
            for sign in SIDES:
                poly(s,'tan',[pos+n*.0032+i*a+j*(.0018*sign+b)for a,b in
                            ((-.0046,-.0004),(.0046,-.0004),(.0046,.0004),(-.0046,.0004))])
        for jh in SIDES:
            pos = c+.029*n+.431*k*w*i+.43*jh*h*j
            pin(s,'boot',pos,n,.0116,.018,16,.001)
            pin(s,'plug',pos+.0097*n,n,.0088,.003,13)

def flight_instruments(root):
    deck,devices,overhead,returns = batch(),batch(),batch(),batch()
    # Twin canted instrument bays and the low centre stack.
    u,v,n = Vector((-1.,0.,0.)),Vector((0.,-.16,1.)).normalized(),Vector((.0,1.,.16)).normalized()
    frame = (u,v,n)
    p = Vector((0.,1.716,1.731))
    block(deck,'panel',p,(1.719,.327,.193),.043,.021,frame)
    block(deck,'dial',(0.,1.592,1.477),(1.667,.351,.41),.045,.021)
    for k in SIDES:
        for x in (.389,.689):
            mfd(devices,p+n*.11+u*k*x,u,v,.282,.281)
        # Cockpit hoods slope forward towards the windshield centre post.
        vtx = []
        for x in seq(.189,.864,25):
            vtx.append([(k*x,1.399+.309*x*x,1.856-.067*x*x),
                        (k*x,1.491+.207*x*x,1.972-.085*x*x),
                        (k*x,1.727,2.017-.131*x*x),
                        (k*x,1.822,1.977-.103*x*x),
                        (k*x,1.825,1.887-.076*x*x)])
        surface(deck,'mat',vtx,flip=k>0)
        # Independent lower face preserves the rolled upper normals.
        bottom,lip = [],[]
        for front,a,b,c,back in vtx:
            f = (1.679-front[1])/(back[1]-front[1])
            middle = mix(Vector(front),Vector(back),f)
            bottom.append([middle,front])
            if abs(front[0])>.836:
                lip.append([back,middle])
        surface(returns,'mat',bottom,flip=k>0,smooth=False)
        surface(returns,'mat',lip,flip=k>0,smooth=False)
        tube(deck,'boot',[row[-2]for row in vtx],.013,10)
        surface(deck,'panel',[[r[0],r[1],r[2],r[3],r[4],r[0]] for r in
                [vtx[0],[Vector(t)+Vector((k*.01,.0,-.009))for t in vtx[0]]]],flip=k>0)
        for j in (0,-1):
            poly(deck,'mat',vtx[j],(j==0)!=(k>0))
        for x in (.39,.694):
            c = Vector((k*x,1.608,1.991-.105*x*x))
            axis = Vector((0.,-.209,.977))
            u0 = Vector((1.,0.,.0))
            v0 = axis.cross(u0).normalized()
            block(devices,'dial',c,(.19,.092,.012),.038,.003,(u0,v0,axis))
            for d in seq(-.064,.064,6):
                block(devices,'bakelite',c+u0*d+axis*.0071,(.009,.077,.007),.004,.002,(u0,v0,axis))
        for j,x in enumerate((.326,.498,.672,.789)):
            block(devices,'bakelite',(k*x,1.825,1.909-.082*x*x),(.072,.035,.027),.005,.003)
        for h in (1.574,1.61):
            pin(devices,'panel',p+n*.122+u*k*.847+v*(h-1.711),n,.015,.042,14,.002)
    block(deck,'panel',(0.,1.691,1.899),(.652,.263,.135),.037,.012)
    block(deck,'dial',(0.,1.828,1.917),(.582,.017,.081),.007,.003)
    for j,x in enumerate(seq(-.251,.251,13)):
        c = Vector((x,1.846,1.919))
        if j in (0,1,11,12,13):
            block(devices,'bakelite',c,(.031,.017,.026),.005,.003,n=2)
        else:
            pin(devices,'boot',c,Y,.014,.023,12,.003)
            nail(devices,'tan',c+Vector((0.,.012,.008)),Y,.002)
        block(devices,'white',(x,1.838,1.892),(.016,.003,.0014),.0003)
    mfd(devices,p-u*.106+n*.109+v*.034,u,v,.179,.149)
    for j,(x,h,r) in enumerate(((.187,1.807,.041),(.187,1.719,.041),(.089,1.763,.047),(.191,1.604,.053))):
        c = p+u*x+n*.126+v*(h-1.731)
        pin(devices,'dial',c,n,r,.036,32,.003)
        torus(devices,'plug',c+.018*n,n,r*.86,.0033,32,6)
        if j==2:
            # Two-tone horizon card behind a small metal bezel.
            for side,key in ((-1,'gunmetal'),(1,'card')):
                dial = [c+.0188*n+.769*r*(u*cos(a)+v*sin(a)*side) for a in seq(.0,pi,23)]
                poly(devices,key,dial,side<0)
                for row in (1,2,3):
                    h0 = row*.0073*side
                    rod(devices,'cream',c+.0194*n-.011*u+h0*v,
                        c+.0194*n+.011*u+h0*v,.00074,6)
        if j==3:
            pin(devices,'card',c+.0185*n,n,.04,.0015,38)
            torus(devices,'panel',c+.0194*n,n,.027,.0008,36,6)
            torus(devices,'panel',c+.0194*n,n,.011,.0008,23,6)
        for index,a in enumerate(seq(0.,tau,36)[:-1]):
            w = u*cos(a)+v*sin(a)
            scale = .594 if index%3==0 else .691
            rod(devices,'cream',c+scale*r*w+.0198*n,c+.771*r*w+.0198*n,.00082,6)
        needle = c+.0207*n
        direction = sin((1+j)*1.14)*u+cos((1+j)*1.14)*v
        rod(devices,'cream',needle-.113*r*direction,needle+.628*r*direction,.00156,7)
        pin(devices,'steel',needle,n,.0032,.0024,11)
        for i in SIDES:
            for row in SIDES:
                pin(devices,'gunmetal',c+n*.01+r*(u*i+v*row)*.79,n,.0031,.003,9)
    # Sloped lower panel, keypad wells and low centre console.
    low = Vector((0.,-.62,.78)).normalized()
    z = u.cross(low)
    center = Vector((.073,2.047,1.441))
    block(deck,'panel',center-z*.054,(.384,.477,.156),.027,.017,(u,low,z))
    mfd(devices,center+z*.037,u,low,.303,.311)
    block(deck,'dial',(0.,2.368,1.193),(.474,.784,.186),.037,.023)
    block(deck,'panel',(0.,2.404,1.289),(.46,.671,.041),.016,.005)
    for k in SIDES:
        for q in (2.287,2.494):
            block(devices,'joint',(k*.11,q,1.31),(.197,.179,.014),.007,.002)
            for i in range(7):
                for j in range(5):
                    x = k*(.027+.0276*i)
                    y = q+(j-2)*.031
                    block(devices,'bakelite',(x,y,1.321),(.021,.023,.011),.002,n=1)
                    nail(devices,'tan',(x,y,1.327),Z,.0028,5)
        for x in (.061,.151):
            pin(devices,'spun',(k*x,2.667,1.319),Z,.024,.026,12)
            pin(devices,'boot',(k*x,2.667,1.347),Z,.018,.041,15,.003)
    block(overhead,'panel',(0.,2.646,2.756),(.671,.713,.115),.081,.024)
    for j,q in enumerate((2.387,2.565,2.744,2.921)):
        block(overhead,'black',(0.,q,2.695),(.608,.164,.03),.013,.006)
        for x in seq(-.238,.238,9):
            for z0 in (-.045,.032):
                p = Vector((x,q+z0,2.671))
                pin(overhead,'plug',p,Z,.011,.021,8)
                rod(overhead,'steel',p,(x,p.y+.01,2.641),.004,7)
            block(overhead,'cream',(x,q+.073,2.68),(.022,.003,.001),.001,n=1)
    assemble(deck,'instrument-shroud','Coaming and cockpit pedestals')
    assemble(devices,'instruments','Four primary displays, central instruments and keypads')
    assemble(overhead,'cockpit-ceiling','Overhead panels • switches and trims')
    assemble(returns,'glareshield-return','Cockpit • returns beneath the two anti-glare hoods')
# Assembly: pilot_stations
def pilot_stations(root):
    units,lining,straps = batch(),batch(),batch()
    partition(lining,'panel',3.015,.103)
    block(lining,'liner',(0.,2.941,1.763),(.778,.04,1.861),.019,.009)
    block(lining,'strip',(0.,2.916,1.727),(.021,.022,1.739),.005,.001)
    # Raised central tunnel over the closed nose wheel bay.
    block(lining,'panel',(0.,2.69,.89),(1.85,.487,.122),.079,.021)
    for k in SIDES:
        block(lining,'panel',(k*.645,1.939,.89),(.56,1.035,.122),.064,.021)
    for k in SIDES:
        block(lining,'dial',(k*.605,1.475,1.325),(.48,.083,.562),.041,.014)
        block(lining,'black',(k*.926,2.339,1.341),(.187,1.038,.194),.045,.023)
        for q in seq(1.954,2.797,8):
            pin(lining,'plug',(k*.926,q,1.444),Z,.012,.021,10)
            pin(lining,'boot',(k*.926,q,1.463),Z,.008,.037,8)
        for x in (.42,.673):
            rod(lining,'plug',(k*x,1.469,1.084),(k*x,1.794,1.236),.021,11)
            block(lining,'bakelite',(k*x,1.81,1.229),(.143,.053,.145),.018,.011)
        cx = k*.558
        for x in (-.156,.156):
            block(units,'spun',(cx+x,2.491,.994),(.054,.722,.068),.014,.008)
            block(units,'panel',(cx+x,2.497,1.139),(.046,.363,.274),.012,.009)
            rod(units,'plug',(cx+x,2.711,1.07),(cx+x,2.946,2.16),.026,16)
        block(units,'bakelite',(cx,2.487,1.235),(.484,.552,.092),.049,.026)
        block(units,'olive',(cx,2.446,1.309),(.442,.477,.095),.052,.033)
        # A reclined frame with piped cushions, shoulder webbing and belt.
        rising = Vector((0.,.198,1.)).normalized()
        normal = Vector(X).cross(rising)
        stand = Vector((cx,2.762,1.699))
        block(units,'black',stand,(.462,.839,.128),.076,.023,(X,rising,normal))
        block(units,'olive',stand+normal*.096,(.424,.696,.118),.079,.034,(X,rising,normal))
        block(units,'hide',(cx,2.785,2.157),(.326,.213,.242),.064,.048)
        for x in (-.158,.158):
            block(units,'panel',(cx+x,2.821,2.148),(.021,.243,.211),.009,.005)
            pin(units,'plug',(cx+1.063*x,2.843,2.165),X,.039,.021,19,.003)
            tube(units,'web',[(cx+x,2.256,1.35),(cx+x,2.436,1.356),(cx+x,2.605,1.344)],.003,7)
        for side in SIDES:
            path = bezier((cx+.106*side,2.798,2.056),(cx+.13*side,2.527,1.949),
                          (cx+.101*side,2.556,1.612),(cx+.085*side,2.445,1.38),18)
            web = [[p+Vector((h,.0,.0)) for h in (-.027,.027)]for p in path]
            surface(units,'web',web,flip=True)
            # Fold the ribbon behind the stitched edges. Its underside is
            # visible beside the camera when the pilot seat is unoccupied.
            back = []
            for j,pt in enumerate(path):
                tangent = path[min(j+1,len(path)-1)]-path[max(0,j-1)]
                n = Vector(X).cross(tangent).normalized()
                ridge = ((-.027,.0),(-.0268,.0008),(-.026,.0014),(-.023,.00155),
                         (.0,.0016),(.023,.00155),(.026,.0014),(.0268,.0008),(.027,.0))
                back.append([pt+Vector((x,.0,.0))+n*d for x,d in ridge])
            surface(straps,'web',back)
            poly(straps,'web',back[0],True)
            poly(straps,'web',back[-1])
            for row in (0,1):
                tube(units,'stitch',[r[row]for r in web],.0015,5)
            block(units,'spun',(cx+.085*side,2.443,1.387),(.066,.037,.061),.009,.005)
            block(units,'hide',(cx+.254*side,2.531,1.609),(.068,.318,.075),.022,.012)
            rod(units,'bakelite',(cx+.24*side,2.661,1.319),(cx+.24*side,2.615,1.588),.021,12)
            t = Vector((cx+.085*side,2.431,1.389))
            block(units,'gunmetal',t,(.051,.021,.042),.006,.002)
            block(units,'plug',t+Vector((0.,-.01,.0)),(.032,.012,.032),.004,.002)
            pin(units,'red',t+Vector((0.,-.017,.0)),Y,.009,.003,15,.001)
            rod(units,'alloy',t+Vector((-.027,.0,.031)),t+Vector((.027,.0,.031)),.004,9)
            q = Vector((cx+side*.113,2.584,1.825))
            block(units,'web',q,(.072,.036,.071),.008,.005)
            block(units,'plug',q-Vector((.0,.023,.0)),(.067,.014,.055),.011,.003)
            for v in (-.011,.011):
                block(units,'canvas',q+Vector((.0,-.031,v)),(.045,.014,.011),.003)
            for x in (.143,.182):
                rail = [(cx+x*side,y,1.357) for y in seq(2.283,2.535,14)]
                tube(units,'stitch',rail,.0016,6)
        # Stick boots, curved handgrips and thumb caps.
        at = Vector((cx,2.065,1.064))
        revolve(units,'boot',at,Z,[(.005,.081),(.023,.086),(.04,.069),(.054,.073),
            (.069,.058),(.085,.063),(.101,.044),(.118,.047),(.127,.024)],26,True)
        rod(units,'plug',at,(cx,2.137,1.409),.017,16)
        tube(units,'black',bezier((cx,2.129,1.382),(cx,2.147,1.468),
            (cx,2.09,1.492),(cx,2.12,1.557),14),.025,12)
        block(units,'bakelite',(cx,2.131,1.578),(.091,.067,.058),.025,.021)
        for x,key in ((-.021,'plug'),(.026,'cream')):
            pin(units,key,(cx+x,2.17,1.585),Y,.011,.014,18,.003)
    assemble(lining,'cockpit-walls','Pilot side consoles, pedals and rear bulkhead')
    assemble(units,'pilot-seat','Both pilot positions • seat frames, cushions and controls')
    assemble(straps,'strap-lining','Cockpit • shoulder webbing returns')
# Assembly: side_fairings
def side_fairings(root):
    outside,bays = batch(),batch()
    for k in SIDES:
        qs = [span(4.706,[(4.774,10),(4.957,9),(5.69,19),(BAY_FRONT,41)]),
              seq(BAY_FRONT,BAY_BACK,21),
              span(BAY_BACK,[(11.535,34),(12.18,13),(12.38,6),(12.728,12)])]
        for j,stations in enumerate(qs):
            rows = []
            lower = []
            for q in stations:
                data = chine_data(q)
                t = max(.085,chine_t(q,BAY_LIP)) if j!=1 else chine_t(q,BAY_LIP)
                a = steps(.0,.057,17)
                b = seq(.057,t,22)
                c = steps(t,1.,61)
                if j==1:
                    lower.append([chine(k,q,v,data=data)for v in a])
                    vals = c
                else:
                    vals = a[:-1]+b[:-1]+c
                rows.append([chine(k,q,v,data=data)for v in vals])
            surface(outside,'chine',rows,flip=k>0)
            if lower:
                surface(outside,'chine',lower,flip=k>0)
            if j==0:
                poly(outside,'chine',rows[0],k<0)
            if j==2:
                poly(outside,'chine',rows[-1],k>0)
        inside = [chine(k,q,.057) for q in qs[1]]
        lips = [chine_side(k,q,BAY_LIP) for q in qs[1]]
        ribs = [inside,[(1.273*k,q,h+.018)for x,q,h in inside],
                [(1.274*k,q,1.377) for q in qs[1]],[(1.335*k,q,1.475)for q in qs[1]],
                [(2.087*k,q,1.475)for q in qs[1]],[(2.106*k,q,1.396)for q in qs[1]],
                [(2.106*k,q,1.04)for q in qs[1]],lips]
        surface(bays,'inner',ribs,flip=k<0,smooth=False)
        for q,n in ((BAY_FRONT,0),(BAY_BACK,-1)):
            endcap = [rail[n] for rail in ribs]
            endcap += [chine(k,q,t) for t in seq(chine_t(q,BAY_LIP),.057,22)[1:-1]]
            # Both transverse bulkheads face into the wheel pocket.
            poly(bays,'rib',endcap,(n==0)!=(k>0))
        for t in (.096,.264,.751,.904):
            q = mix(BAY_FRONT,BAY_BACK,t)
            x,y,z = chine(k,q,.057)
            rail = [(x,q,z+.014),(1.293*k,q,.67),(1.294*k,q,1.37),(1.356*k,q,1.451),
                    (2.061*k,q,1.449),(2.084*k,q,1.371),(2.081*k,q,.905)]
            tube(bays,'rib',rail,.014,8)
        for q in (8.632,8.762,9.086,9.234):
            block(bays,'rib',(k*1.69,q,1.428),(.805,.026,.104),.009,.004)
            block(bays,'spun',(k*1.712,q,1.363),(.758,.022,.028),.005,.003)
        for x in (1.374,2.09):
            rod(bays,'plug',(x*k,BAY_FRONT,1.451),(x*k,BAY_BACK,1.451),.008,11)
        # A triangular fixed sill forms the forward notch in the outer door.
        rows = []
        for u in seq(.0,1.,32):
            top = mix(8.527,8.359,fade(u,.0,.823))
            row = []
            for q in seq(BAY_FRONT,top,9):
                t = mix(.129,chine_t(q,BAY_LIP),u)
                row.append(chine(k,q,t))
            rows.append(row)
        surface(outside,'chine',rows,flip=k<0)
        a = [row[-1]for row in rows]
        surface(bays,'rib',[a,[(x-.009*k,q,z+.01)for x,q,z in a]],flip=k<0)
        rows = [[chine(k,q,t) for q in seq(BAY_FRONT,8.527,11)] for t in seq(.057,.129,11)]
        surface(outside,'chine',rows,flip=k<0)
        # Small fixed hinge sockets.
        for q in (8.704,9.339):
            pin(bays,'gunmetal',(k*2.102,q,.884),Y,.011,.044,16)
            pin(bays,'gunmetal',(k*1.281,q,.54),Y,.011,.044,16)
    assemble(weld(outside),'sponson','Integral sponsons • aft sweep and wheel cutouts')
    assemble(bays,'main-bay','Open main wheel bays • guide tracks and transverse stiffeners')

# Assembly: landing_wheels
def landing_wheels(root):
    # The landing gear retracts only once the vehicle has lifted clear.
    # Public photos constrain the two end poses. The hidden travel paths
    # are for display, not a reconstruction of the actual mechanism.
    for k in SIDES:
        c = (MAIN[0]*k,MAIN[1],MAIN[2])
        track = undercarriage('main-track-'+outboard_id(k),named(k)+' wheel carrier',c,
            X,.0,.331,.422,(-k*MAIN_SHIFT,.0,.0))
        code = outboard_id(k)
        title = named(k)
        a = undercarriage('retract-first-'+code,title+' lower sliding sleeve',c,
            Z,.0,.443,.642,(.0,.0,MAIN_RISE*2./3.),track)
        b = undercarriage('retract-second-'+code,title+' upper sliding sleeve',c,
            Z,.0,.443,.642,(.0,.0,MAIN_RISE/3.),track)
        d = undercarriage('retract-axle-'+code,title+' main fork and brake axle',c,
            Z,.0,.443,.642,(.0,.0,MAIN_RISE),track)
        settling_leg('main-top-'+code,title+' carriage extension',c,track,(.0,.0,-.114))
        settling_leg('main-middle-'+code,title+' lower slider extension',c,a,(.0,.0,-.238))
        settling_leg('main-outer-'+code,title+' upper slider extension',c,b,(.0,.0,-.174))
        settling_leg(axle_name(k),title+' fork extension',c,d,(.0,.0,-.306))
    hinge = undercarriage('nose-pivot','Retractable forward fork',NOSE_PIN,X,NOSE_SWING,.356,.613)
    shaft = (Vector(NOSE_PIN)-Vector((.0,1.178,.342))).normalized()
    settling_leg(axle_name(0),'Forward fork extension',NOSE_PIN,hinge,-.198*shaft)
    for label,station,r,half,hub,space in (('main',MAIN,.328,.102,.169,.217),('nose',NOSE,.212,.069,.115,.149)):
        x,q,z = station
        mount = component(axle_name(1 if x else 0))
        outer = double_wheel(label,(x+space,q,z),r,half,hub,mount)
        if x:
            linked(outer,(-x+space,q,z),component(axle_name(-1)))
        for k in SIDES if x else (0,):
            wheel = linked(outer,(k*x-space,q,z),component(axle_name(k)))
            wheel.rotation_euler.z = pi

# Assembly: gear_legs
def gear_legs(root):
    for k in SIDES:
        legs,sleeves,second,carriage = batch(),batch(),batch(),batch()
        x,q,z = MAIN
        x *= k
        foot = Vector((x,q,z))
        mount = component(axle_name(k))
        # Visible castings, telescoping tubes and brake hoses. End stops
        # occupy space inside the sponson. No aircraft systems are modeled.
        pin(legs,'strut',foot,X,.041,.382,31,.004)
        pin(legs,'gunmetal',foot,X,.046,.191,26,.005)
        rod(legs,'shock',foot,(x,q,.718),.029,29,.002)
        pin(legs,'plug',(x,q,.348),Z,.042,.028,24,.003)
        for sign in SIDES:
            p = x+sign*.089
            c = Vector((p,q,z))
            pin(legs,'steel',c,X,.05,.034,27,.003)
            pin(legs,'gunmetal',c+sign*.009*Vector(X),X,.041,.025,22,.002)
            a = (p,9.083,.389)
            b = (p,9.014,.543)
            d = (p,9.036,.34)
            lever(legs,d,b,.023,.018,'gunmetal')
            lever(legs,c,a,.026,.016,'strut',-1)
            lever(legs,a,b,.022,.016,'gunmetal')
            for v in (a,b,d):
                hinge_bolt(legs,v,X,.025,.024,'strut','steel')
            # The upper run stays alongside the sleeve, outside its sweep.
            start = (x+sign*.102,9.028,.352)
            mid = (x+sign*.089,9.271,.44)
            end = (x+sign*.09,9.031,.53)
            flexible(legs,(start,(x+sign*.096,9.447,.053),mid,end),.011)
            flexible(legs,(end,(x+sign*.08,9.04,.542),(x+sign*.065,9.076,.555),
                        (x+sign*.067,9.103,.589)),.009,'hose')
        pin(legs,'steel',(x,9.103,.589),X,.012,.162,15,.002)
        for side in SIDES:
            a = (x+side*.027,9.106,.59)
            b = (x+side*.027,9.134,.376)
            link = (x+side*.034,9.026,.323)
            rod(legs,'gunmetal',a,b,.009,11)
            rod(legs,'gunmetal',b,link,.009,11)
            rod(legs,'steel',link,(x+side*.034,q,z),.012,12)
        # The concentric sleeves have true open bores.
        nested_sleeve(sleeves,'spun',foot,.618,.964,.043,.034)
        nested_sleeve(second,'strut',foot,.879,1.219,.056,.047)
        perch = batch()
        nested_sleeve(perch,'strut',foot,1.143,1.429,.071,.06)
        nested_sleeve(carriage,'inner',foot,1.274,1.404,.0825,.0755)
        for s,h,r in ((sleeves,.624,.043),(second,.886,.056),(perch,1.151,.071),(perch,1.383,.071),(carriage,1.281,.0825)):
            torus(s,'plug',(x,q,h),Z,r,.002,26,6)
        # Front and rear guide shoes leave the central spindle open.
        for sign in SIDES:
            pos = Vector((x,q+sign*.111,1.426))
            block(carriage,'inner',pos,(.111,.059,.053),.013,.004)
            pin(carriage,'spun',pos,Y,.024,.063,18,.002)
            block(carriage,'inner',(x,q+sign*.098,1.398),(.051,.041,.047),.008,.004)
            for i in SIDES:
                countersink(carriage,'steel',pos+Vector((.029*i,.0,-.027)),(.0,.0,-1.),.007)
        assemble(legs,'main-strut',named(k)+' fork • axle, couplings and brake hoses',parent=mount)
        assemble(sleeves,'main-sleeve',named(k)+' lower sleeve',parent=component('main-middle-'+outboard_id(k)))
        assemble(second,'main-sleeve',named(k)+' intermediate sleeve',parent=component('main-outer-'+outboard_id(k)))
        assemble(perch,'main-sleeve',named(k)+' upper slider',parent=component('main-top-'+outboard_id(k)))
        assemble(carriage,'main-carriage',named(k)+' fixed sleeve and guides',parent=component('main-track-'+outboard_id(k)))
# Assembly: nose_fittings
def nose_fittings(root):
    case,fittings = batch(),batch()
    # Paired recessed lens blisters. Their asymmetrical rounded-triangle
    # section is swept back into the compound curvature of the cheeks.
    corners = edge_loop([(-.15,-.13),(.18,-.13),(.199,-.092),(.092,.105),(.008,.196),
                         (-.059,.17),(-.123,.049)],.042,6)
    for k in SIDES:
        sections = [(.703,.838,.909,.725),(.729,.846,.912,.814),(.781,.85,.922,.889),
                    (.857,.854,.932,.972),(1.077,.893,.932,1.069),
                    (1.267,.942,.911,1.037),(1.414,.991,.875,.91),
                    (1.517,1.005,.851,.829),(1.599,1.001,.849,.663),
                    (1.617,.979,.849,.536)]
        rows = []
        for t in span(.703,[(.781,7),(1.237,13),(1.558,12),(1.617,7)]):
            x,z,r = (loft(t,sections,j)for j in (1,2,3))
            rows.append([(k*(x+r*a),t+.113*a,z+r*b) for a,b in corners])
        surface(case,'chine',rows,True,k>0)
        poly(case,'skin',rows[0],k<0)
        poly(case,'belly',rows[-1],k>0)
        for j,(x,h,r) in enumerate(((.839,.889,.041),(.841,1.012,.024))):
            c = Vector((x*k,.692,h))
            axis = Vector((.112*k,-1.,.029)).normalized()
            pin(fittings,'frit',c,axis,r*1.19,.036,33,.003)
            torus(fittings,'spun',c+axis*.017,axis,r,.118*r,34,8)
            pin(fittings,'mirror',c+axis*.019,axis,r*.861,.007,23)
            pin(fittings,'clear',c+axis*.023,axis,r*.808,.007,31,.002)
            if not j:
                pin(fittings,'frosted',c+axis*.027,axis,r*.419,.004,17)
        for j in (0,1):
            a = Vector(fore(k,.736-.006*j,1.21-.141*j))
            b = a+Vector((k*.104,-.23,-.031))
            tip = b+Vector((k*.01,-.132,-.009))
            rod(fittings,'gunmetal',a,b,.0228,14,.004,.011)
            rod(fittings,'spun',b,tip,.011,15,.001,.007)
            pin(fittings,'steel',tip,b-tip,.0038,.027,11)
            hinge_bolt(fittings,a,(k,0,0),.039,.067,'chine')
            flange = a+Vector((k*.012,-.017,-.006))
            inset = flange+Vector((.003*k,.088,-.134))
            rod(fittings,'gunmetal',flange,inset,.016,13,.003)
            pin(fittings,'spun',inset,(k,.0,.0),.023,.042,15,.002)
        c = Vector(fore(k,.788,1.471))
        pin(fittings,'patch',c,(k,0.,0.),.051,.018,28,.003)
        torus(fittings,'line',c+Vector((k*.009,.0,.0)),X,.04,.002,28,6)
        rod(fittings,'steel',c,c+Vector((.064*k,.019,-.026)),.0086,12)
        rod(fittings,'spun',c+Vector((.064*k,.019,-.026)),c+Vector((.095*k,.097,-.158)),.005,11)
        # Twin belly lights under the side window and circular access stop.
        c = Vector(brow_side(k,1.821,.926,.008))
        n = Vector((k,-.151,-.176)).normalized()
        pin(fittings,'chine',c,n,.067,.026,28,.003)
        pin(fittings,'joint',c+.014*n,n,.037,.014,18)
        pin(fittings,'spun',c+.022*n,n,.023,.009,16)
        rod(fittings,'plug',c+.027*n,c+Vector((k*.026,.018,-.112)),.0063,10)
        c = Vector((k*.745,2.481,.525))
        ray = Vector((k*.214,-.543,-.812)).normalized()
        pin(case,'belly',c,Z,.073,.144,28,.011)
        landing_lamp(fittings,c+ray*.042,.064,ray)
    # Short capped nose extension on the starboard side. Aft end enters
    # the nose shell. The cap on its leading end is the length datum.
    p = Vector((-.54,.0,.873))
    revolve(case,'chine',p,Y,[(.241,.082),(.309,.091),(.407,.104),(.546,.128),
            (.653,.143),(.789,.168),(.999,.206)],46,True)
    revolve(fittings,'cap',p,Y,[(.111,.034),(.118,.05),(.153,.087),(.187,.104),
            (.216,.105),(.231,.094),(.254,.085),(.277,.083)],46,True)
    revolve(fittings,'steel',p,Y,[(.0,.011),(.008,.016),(.024,.019),(.043,.018),(.05,.027),
            (.065,.027),(.073,.021),(.097,.021),(.105,.039),(.133,.039)],36,True)
    torus(fittings,'plug',p+Vector((.0,.319,.0)),Y,.084,.004,43,6)
    # Small chin ball with separate pearl swivel, bezels and lens insets.
    q = Vector((.0,.65,.519))
    revolve(case,'belly',q,Z,[(.022,.137),(.049,.148),(.123,.147),(.15,.159),
            (.169,.166),(.229,.173),(.296,.141)],48,True)
    bead(fittings,'cam',q,(.146,.146,.141),50,29)
    torus(fittings,'gunmetal',q+Vector((0.,0.,.028)),Z,.143,.006,48,7)
    for j,(x,h,r) in enumerate(((.0,.0,.029),(.058,-.047,.018),(-.059,.051,.013))):
        n = Vector((x,-.143,h-.023)).normalized()
        p = q+n*.14
        pin(fittings,'spun',p,n,r,.016,24,.002)
        pin(fittings,'dial',p+.009*n,n,r*.67,.005,19)
        if j==0:
            pin(fittings,'clear',p+.013*n,n,r*.59,.005,19)
    assemble(case,'nose-fairings','Cheek blisters and capped nose fairing')
    assemble(fittings,'nose-optics','Chin ball, lamp bezels, probes and bright terminal')
# Assembly: canopy_trim
def canopy_trim(root):
    trim,detail = batch(),batch()
    for k in SIDES:
        # Armour edging on the lower glazing, and the small break-out pane.
        arch_ribbon(trim,'field',k,[(.707,2.109),(.95,2.109)],.044,.001,.013,False,k<0)
        esc = rounded((.808,1.995),.125,.192,.006,4)
        cut = rounded((.808,1.995),.103,.148,.005,4)
        fore_ring(trim,'field',k,esc,.006,cut,.006)
        fore_ring(trim,'frit',k,cut,.006,cut,-.005)
        fore_ring(trim,'field',k,esc,-.005,esc,.006)
        arch_ribbon(trim,'field',k,[(.872,1.741),(.872,2.093)],.0093,.0064,.024,False,k<0)
        for h in (1.766,1.875,2.089):
            nail(trim,'steel',fore(k,.872,h,.0094),(k,0.,.0),.0054)
        for along in (.752,.864):
            for h in (1.913,2.072):
                nail(trim,'spun',fore(k,along,h,.005),(k,0.,0.),.004)
        # Dark edge seals around the overhead light, then flush fasteners.
        for j,path in enumerate(fore_windows()):
            for l,(u,z) in enumerate(path[::6 if j==0 else 5]):
                n = fore_curvenormal(k,u,z,k<0)
                nail(trim,'stud',fore(k,u,z,.009),n,.0044,7)
        # The nose coaming projects out from the lower edge of the windshield.
        upper = [(u,loft(u,((0.,1.902),(.16,1.892),(.29,1.858),(.42,1.809),
                  (.54,1.762),(.647,1.722),(.689,1.701)))) for u in seq(.0,.689,66)]
        rows = []
        for y in seq(.0,1.,10):
            rail = []
            for u,h in upper:
                v = h-.197*(1.-y)*fade(u,.701,.511)
                d = .003+.082*(.58+.572*u)*y*y*fade(u,.695,.516)
                rail.append(fore(k,u,v,d))
            rows.append(rail)
        surface(trim,'field',rows,flip=k<0)
        tube(detail,'skin',[fore(k,u,h,.002+.082*(.58+.572*u)*fade(u,.695,.516))
                            for u,h in upper],.0063,7)
        surface(trim,'frit',[rows[-1],[fore(k,u,h+.006,.002) for u,h in upper]],flip=k<0)
        # Slim wiper knuckles and parked articulated blades.
        pivot = Vector(fore(k,.072,1.943,.012))
        n = fore_curvenormal(k,.072,1.94,k<0)
        pin(detail,'frit',pivot,n,.024,.035,18,.002)
        pin(detail,'spun',pivot+n*.018,n,.013,.013,13)
        rod(detail,'gunmetal',pivot+n*.019,fore(k,.303,1.93,.039),.0083,12)
        blade = [fore(k,u,loft(u,((.183,1.933),(.274,1.915),(.381,1.891),(.501,1.846),(.57,1.81))),.014)
                 for u in seq(.183,.57,24)]
        tube(detail,'frit',blade,.008,8)
        tube(detail,'spun',[Vector(p)+Vector((0.,-.004,.008)) for p in blade[2:-2]],.003,6)
        seam = [(.022,1.669),(.174,1.651),(.331,1.634),(.452,1.617),(.509,1.58),
                (.519,1.443),(.511,1.179),(.496,.981),(.464,.847),(.301,.731),(.0,.715)]
        tube(trim,'line',[fore(k,u,h,.0014)for u,h in fine_arc(seam,.019)],.0023,6)
        for u,h in fine_arc(seam,.072):
            nail(trim,'stud',fore(k,u,h,.0034),fore_curvenormal(k,u,h,k<0),.0043)
        for u in (.143,.414):
            chain = [(u+.103*(h-1.2),h) for h in seq(.779,1.641,40)]
            tube(trim,'patch',[fore(k,v,h,.0017)for v,h in chain],.0018,6)
        # Fast release arrow and door legends below the side panel.
        nose_ribbon(trim,'line',k,[(1.785,1.302),(1.956,1.125),(2.423,1.141),
                    (2.668,1.081),(2.872,.811),(3.08,.789)],.0042,.0028,.031,False,k<0)
        for j,z in enumerate((1.685,1.615,.901)):
            nose_ribbon(trim,'line',k,[(2.074,z),(2.993,z+.007)],.0027,.0026,.027,False,k<0)
            for q in seq(2.091,2.978,11):
                nail(trim,'stud',brow_side(k,q,z+.01,.004),(k,0.,0.),.0042)
        # The reference aircraft has different markings at the right
        # and left windows. The right-arrow tip points aft.
        if k<0:
            q,h = 2.192,1.511
            shape = [(q+.578*u,h+.09*v) for u,v in
                     ((-.441,-.49),(-.441,.49),(.264,.49),(.264,1.08),
                      (.552,.0),(.264,-1.08),(.264,-.49))]
            nose_laminate(detail,'tan',k,shape,.0051,k<0,8)
            nose_stamp(detail,'line','RESCUE',k,(2.138,1.511),.337,.054,.0076,True,False)
            c = Vector(brow_side(k,2.571,1.505,.0054))
            pin(detail,'rim',c,(k,0.,0.),.026,.009,18,.002)
            c = Vector(brow_side(k,2.932,2.079,.0086))
            block(detail,'boot',c,(.086,.086,.026),.018,.002,(Y,Z,X))
            pin(detail,'plug',c+Vector((-.017,.0,.0)),X,.027,.013,17,.002)
        q = 2.374 if k>0 else 2.494
        for j,text in enumerate(('CAUTION','SERVICE','ACCESS')):
            nose_stamp(detail,'tan',text,k,(q,1.535-j*.037 if k>0 else 1.357-j*.037),.0223*len(text),.025,.0061,k<0,False)
        for j,text in enumerate(('INSPECTION','PANEL')):
            nose_stamp(detail,'tan',text,k,(2.346 if k>0 else 2.181,1.344-j*.037),.0198*len(text),.024,.0053,k<0,False)
        handle = rounded((2.714,1.144),.173,.134,.028,6)
        nose_laminate(detail,'joint',k,handle,.0043,k<0)
        nose_ribbon(detail,'steel',k,[(2.656,1.159),(2.776,1.159)],.021,.009,.024,False,k<0)
        countersink(detail,'steel',brow_side(k,2.713,1.121,.006),(k,0.,0.),.017,True)
    roof = [(0.,1.958,2.622),(0.,2.023,2.743),(0.,2.155,2.857),(0.,2.278,2.906),
            (0.,2.516,2.932),(0.,2.688,2.924)]
    tube(trim,'field',roof,.034,17)
    rows = []
    for q,z,w in ((1.926,2.719,.049),(1.955,2.774,.053),(2.087,2.889,.057),
                  (2.187,2.914,.059),(2.326,2.929,.061),(2.51,2.93,.061)):
        rows.append([(x*w,q+t,z+h)for x,t,h in ((-1.,.047,-.026),(-.831,.011,-.004),
                    (-.724,.0,.0),(.724,.0,.0),(.831,.011,-.004),(1.,.047,-.026))])
    surface(trim,'skin',rows,True)
    poly(trim,'field',rows[0])
    poly(trim,'skin',rows[-1],True)
    for q in (2.248,2.461):
        for k in SIDES:
            nail(trim,'stud',(k*.038,q,2.932),Z,.0061)
    assemble(trim,'cockpit-trim','Break-out panels, coamings and flush fasteners')
    assemble(detail,'cockpit-stencils','Parked wipers, locks and rescue legends')

# Assembly: registration
def roman_ink():
    # Original high-contrast lettering constructed specifically for the
    # long cabinside inscription. Each counter remains an actual opening.
    return {
        'A':(98,'1,0 1,4 9,6 14,13 48,102 53,102 88,10 92,5 98,4 98,0 59,0 59,4 70,6 61,33 27,33 18,9 22,5 31,4 31,0|29,39 59,39 44,79'),
        'C':(96,'88,69 84,69/C 78,91 65,97 49,97/C 16,97 12,54 24,22/C 28,10 39,4 52,4/C 71,4 80,14 88,29/93,25/C 83,4 71,-2 49,-2/C 17,-2 3,21 3,49/C 3,82 23,102 50,102/C 66,102 73,96 78,96/84,100 87,100'),
        'D':(104,'2,0 2,4 12,5 14,10 14,90 12,95 2,96 2,100 45,100/C 77,100 100,88 100,49/C 100,19 80,0 48,0|31,92 31,9 35,6 45,6/C 75,6 81,29 81,51/C 81,84 67,94 45,94'),
        'E':(89,'2,0 2,4 13,6 15,9 15,91 13,94 2,96 2,100 81,100 82,78 78,78 73,90 66,94 32,94 32,55 55,55 61,58 64,69 68,69 68,34 64,34 61,46 55,49 32,49 32,10 35,6 65,6 75,12 83,25 87,24 80,0'),
        'I':(49,'2,0 2,4 13,6 16,9 16,91 13,94 2,96 2,100 47,100 47,96 36,94 33,91 33,9 36,6 47,4 47,0'),
        'M':(121,'1,0 1,4 11,6 14,12 14,90 11,94 1,96 1,100 33,100 62,25 91,100 119,100 119,96 108,94 106,90 106,9 108,5 119,4 119,0 77,0 77,4 87,6 90,10 90,83 57,0 54,0 21,83 21,13 24,6 35,4 35,0'),
        'N':(104,'1,0 1,4 12,6 15,13 15,89 9,95 1,96 1,100 26,100 82,28 82,87 79,94 69,96 69,100 102,100 102,96 92,94 89,87 89,-2 85,-2 22,80 22,13 25,6 35,4 35,0'),
        'O':(103,'3,49/C 3,80 21,102 51,102/C 81,102 100,80 100,49/C 100,19 81,-2 51,-2/C 21,-2 3,19 3,49|22,49/C 22,20 31,4 51,4/C 73,4 81,22 81,49/C 81,80 72,96 51,96/C 31,96 22,80 22,49'),
        'P':(82,'1,0 1,4 12,6 14,10 14,90 12,94 1,96 1,100 43,100/C 67,100 80,90 80,72/C 80,52 65,41 40,41/31,41 31,10 34,6 46,4 46,0|31,93 31,47 41,47/C 55,47 62,54 62,72/C 62,91 51,95 40,95'),
        'R':(98,'1,0 1,4 11,6 14,10 14,90 11,94 1,96 1,100 44,100/C 70,100 81,89 81,74/C 81,60 72,51 54,48/83,10 90,5 97,4 97,0 71,0 37,45 31,45 31,9 34,6 45,4 45,0|31,93 31,51 40,51/C 57,51 63,60 63,74/C 63,91 51,95 40,95'),
        'S':(77,'7,33 11,33/C 14,16 25,4 41,4/C 55,4 61,14 58,24/C 55,34 43,39 32,46/C 16,55 5,61 5,77/C 5,93 17,102 33,102/C 43,102 55,96 58,96/62,101 66,101 69,69 65,69/C 60,90 48,96 36,96/C 16,96 12,76 29,66/C 51,53 73,47 73,27/C 73,7 57,-2 40,-2/C 27,-2 20,4 14,4/10,-1 7,-1'),
        'T':(92,'1,74 3,100 89,100 91,74 87,74 81,88 74,94 54,94 54,10 56,6 69,4 69,0 22,0 22,4 34,6 37,10 37,94 17,94 11,88 5,74'),
        'U':(104,'1,96 1,100 43,100 43,96 33,94 30,90 30,36/C 30,14 38,6 56,6/C 76,6 82,15 82,37/82,87 78,94 68,96 68,100 102,100 102,96 92,94 89,87 89,35/C 89,8 77,-2 52,-2/C 28,-2 13,6 13,33/13,90 10,94'),
        ' ':(43,'')
    }

def stripe_height(q):
    return 2.406+.0121*(q-5.1)

def registration(root):
    insignia = batch()
    text = 'UNITED STATES MARINE CORPS'
    glyphs = roman_ink()
    spacing = 3.4
    total = sum(glyphs[ch][0]+spacing for ch in text)
    contours = {}
    for glyph in set(text):
        if glyph==' ':
            continue
        outlines = glyphs[glyph][1].split('|')
        strokes = [(i==0,path_xy(d))for i,d in enumerate(outlines)]
        contours[glyph] = [pts for flag,pts in paint_bands(strokes,15.)if flag]
    for k in SIDES:
        # Two strokes kink very slightly with the moving rear clearance line.
        # The lower one is interrupted by the four actual window openings.
        for band,ends in ((.181,[(2.929,14.844)]),(-.187,[(2.974,3.738),(4.111,8.586),(8.907,13.926)]
                 if k<0 else [(2.974,4.95),(5.219,8.586),(8.907,13.926)])):
            for a,b in ends:
                for j in range(ceil((b-a)/.558)):
                    q0,q1 = a+.558*j,min(b,a+.558*(j+1))
                    samples = seq(q0,q1,24)
                    rows = []
                    for y in seq(-.033,.033,4):
                        row = []
                        for q in samples:
                            h = stripe_height(q)+band+y
                            if q<NECK:
                                row.append(brow_side(k,q,h,.0046))
                            else:
                                row.append(side(k,q,h,.0046+.0061*fade(q,13.54,13.89)))
                        rows.append(row)
                    surface(insignia,'white',rows,flip=k<0)
        pen = 0.
        for glyph in text:
            for points in contours.get(glyph,[]):
                strips = [points]
                if len(points)==4 and points[2][1]-points[0][1]>10.:
                    strips = []
                    a,b,c,d = points
                    levels = ceil((c[1]-a[1])/9.)
                    for j in range(levels):
                        strips.append([tuple(mix(u,v,t/levels)for u,v in zip(m,p)) for m,p,t in
                                      ((a,d,j),(b,c,j),(b,c,j+1),(a,d,j+1))])
                for polygon in strips:
                    xy = []
                    for u,v in polygon:
                        q = 11.891+k*((u+pen)/total-.5)*4.128
                        h = stripe_height(q)+(v-50)*.001957
                        xy.append(side(k,q,h,.0047+.003*fade(q,13.4,13.978)))
                    poly(insignia,'white',xy)
            pen += glyphs[glyph][0]+spacing
        skin_stamp(insignia,'white','168339',k,(14.562,2.851),.406,.091,.0089,k<0,False)
    assemble(insignia,'registration','HMX-1 • drawn serif titles and white cabin stripes')
# Assembly: cabin_access
def service_arrow(s,k,q,h,w,angle,drift):
    # Slanted service legends follow the paint surface; mirrored text is
    # avoided by drawing both orientations separately.
    a = radians(angle)
    c,d = cos(a),sin(a)
    path = [(-.54,-.37),(.187,-.37),(.187,-.846),(.584,.0),(.187,.846),(.187,.37),(-.54,.37)]
    border = [(q+drift*(w*x*c-.142*y*d),h+w*x*d+.142*y*c)for x,y in path]
    for color,polygon in paint_bands([(1,[(1000*x,1000*y) for x,y in border])],.018*1000):
        poly(s,'tan',[brow_side(k,q0*.001,h0*.001,.0071)for q0,h0 in polygon],k<0)
    for points in stencil('RESCUE',w*.658,.059,False):
        glyph = []
        for x,y in points:
            v = k*drift*x-.164*w
            glyph.append(brow_side(k,q+drift*(v*c-y*d),h+v*d+y*c,.0085))
        poly(s,'line',glyph)

def vents(s,k,q,h,w,y,n):
    x = side(k,q,h)[0]
    skin_laminate(s,'panel',k,rounded((q,h),w,y,.011),.009,k<0,8)
    for j,u in enumerate(seq(q-w*.446,q+w*.446,n-1)):
        c = Vector(side(k,u,h,.017))
        normal = skin_curvenormal(k,u,h,k<0)
        up = Vector((.0,.0,1.))
        axis = up.cross(normal).normalized()
        b = normal.cross(axis)
        p = axis*.788+normal*.616
        block(s,'flat',c,(w/(n-.6),.98*y,.012),.005,.002,(p,b,p.cross(b)),2)
        for a in (-.386,.386):
            pin(s,'steel',c+a*y*b,p.cross(b),.006,.014,10)

def cabin_access(root):
    lines,graphics,iron = batch(),batch(),batch()
    # Outline of the split starboard door. It remains latched on this study.
    k = -1
    door = rounded((3.929,1.764),.998,1.783,.114,9)
    skin_ribbon(lines,'joint',k,door,.011,.0084,.043,True,True)
    skin_ribbon(lines,'stud',k,inset(door,.013),.007,.0083,.043,True,True)
    skin_ribbon(lines,'line',k,[(3.429,1.612),(4.428,1.612)],.009,.0084,.051,False,True)
    for path in (door,inset(door,-.059)):
        if path!=door:
            skin_ribbon(lines,'line',k,path,.0037,.0036,.045,True,True)
        for q,h in fine_arc(path,.086,True):
            nail(iron,'stud',side(k,q,h,.0091),(-1.,.0,.0),.0046)
    for q in (3.473,4.379):
        for h in (.93,1.628,2.339):
            p = Vector(side(k,q,h,.011))
            block(iron,'field',p,(.063,.174,.019),.009,.003,(Y,Z,X))
            pin(iron,'steel',p+Vector((-.012,.0,.0)),Z,.018,.148,15,.003)
            for z in (-.042,.042):
                pin(iron,'chine',p+Vector((-.013,.0,z)),Z,.024,.046,14,.002)
    p = Vector(side(k,3.926,.947,.0))
    rod(iron,'spun',p+Vector((-.027,-.417,.0)),p+Vector((-.027,.417,.0)),.014,14)
    for j in (-1,1):
        u = side(k,3.922+j*.252,.602)
        block(iron,'alloy',(-1.137,u[1],.454),(.197,.154,.032),.014,.004)
        block(iron,'strip',(-1.151,u[1],.473),(.163,.141,.011),.011,.002)
        up = Vector((.411,.326,.852)).normalized()
        orth = up.cross(Vector((.0,1.,.0))).normalized()
        block(iron,'alloy',(-1.134,u[1]+.059,.596),(.104,.314,.038),.011,.006,
              (orth.cross(up),up,orth))
        pin(iron,'steel',(-1.056,u[1]+.113,.711),Y,.034,.156,16,.004)
    for k in SIDES:
        if k>0:
            service_arrow(graphics,k,4.132,1.945,.553,.0,1)
            service_arrow(graphics,k,2.955,1.578,.531,-18.3,-1)
            vents(iron,k,3.94,2.207,.212,.216,4)
        else:
            service_arrow(graphics,k,3.861,1.689,.527,21.4,1)
            rod(iron,'spun',(-1.235,4.246,1.951),(-1.235,4.246,2.129),.015,12)
        vents(iron,k,4.583,1.508,.271,.325,5)
        service_arrow(graphics,k,9.707,1.984,.514,.0,-1)
        for q in ([9.331,4.431] if k>0 else [9.331]):
            h = 1.974 if q>8. else 1.937
            p = side(k,q,h,.009)
            pin(iron,'wheel',p,X,.032,.013,19,.002)
            for j,line in enumerate(('CAUTION','RELEASE','SWITCH')):
                skin_stamp(graphics,'tan',line,k,(q,h-.068-.032*j),.022*len(line),.021,.007,k<0,False)
        # Window exit covers, perimeter seal and the small lower latch.
        for face,q,h in PORTLIGHTS:
            if face!=k or (k<0 and q<4.):
                continue
            rim = rounded((q,h+.034),.735,.734,.121,8)
            skin_ribbon(lines,'line',k,rim,.0047,.0047,.061,True,k<0)
            outer = ellipse((q,h),.204,.204)
            skin_ribbon(lines,'patch',k,outer,.012,.0049,.041,True,k<0)
            for u,v in fine_arc(rim,.099,True)[::2]:
                nail(iron,'stud',side(k,u,v,.006),(k,0.,0.),.0049)
        for q in (3.159,4.519,6.127,7.563,8.197,9.134,10.522,11.658,12.389,13.027,13.627,14.542):
            span0 = shell_data(q)
            h0 = max(span0[2]+.206,1.706 if 4.4<q<11.5 else .792)
            h1 = span0[1]-.107
            if h0>h1:
                continue
            skin_ribbon(lines,'line',k,[(q,h0),(q,h1)],.0034,.0021,.018,False,k<0)
            for h in seq(h0,h1,ceil((h1-h0)/.067)):
                nail(iron,'stud',side(k,q+.021,h,.0041),(k,0.,0.),.0042)
        for q,h,a,b in ((3.214,2.162,.094,.124),(6.243,2.084,.198,.147),
                         (7.639,2.456,.221,.116),(7.298,2.103,.205,.144),(9.312,2.875,.174,.142),
                         (10.528,2.145,.235,.106),(12.209,2.768,.177,.103)):
            outline = rounded((q,h),a,b,.017,3)
            skin_ribbon(lines,'line',k,outline,.0057,.0049,.023,True,k<0)
            for t,z in inset(outline,.163)[::4]:
                nail(iron,'stud',side(k,t,z,.0071),(k,0.,0.),.0051)
    assemble(lines,'cabin-joints','Latches, emergency exits and skin seams')
    assemble(graphics,'safety-stencil','Cabin legends and rescue arrows')
    assemble(iron,'cabin-hardware','Hinges, grab rail, fold-down steps and side vents')

# Assembly: fairing_details
def fairing_details(root):
    trim,lights = batch(),batch()
    for k in SIDES:
        # Small, wedge-shaped flow fences ahead of each door and the
        # curved reinforcement that ties into the front jamb.
        edge = [(.0,8.017,8.728),(.236,8.047,8.747),(.647,8.167,8.752),(.955,8.343,8.723),(1.,8.394,8.682)]
        faces = []
        for delta in (-.011,.011):
            rows = []
            for a in seq(.0,1.,21):
                q0,q1 = loft(a,edge,1),loft(a,edge,2)
                row = [(k*(2.091+.249*a),q,1.134+.331*(q-8.017)-.076*a+delta)for q in seq(q0,q1,14)]
                rows.append(row)
            surface(trim,'patch' if delta>0. else 'black',rows,flip=(k>0)==(delta>0.))
            faces.append(rows)
        for j in (0,-1):
            surface(trim,'mat',[[r[j] for r in rows]for rows in faces],flip=(k>0)!=(j==0))
        surface(trim,'mat',[faces[0][-1],faces[1][-1]],flip=k<0)
        profile = [(7.436,1.896,.64,.079),(7.613,2.071,.746,.092),
                   (7.897,2.155,.908,.107),(8.039,2.162,1.019,.057),(8.083,2.092,1.042,.044)]
        corners = []
        for u in seq(7.436,8.083,24):
            x,h,r = (loft(u,profile,i)for i in range(1,4))
            corners.append([(k*(x+r*cos(t)),u,h+r*sin(t))for t in seq(.0,tau,26)[:-1]])
        surface(trim,'chine',corners,True,k>0)
        # End the reinforcement on its original two section rings.
        cap_ring(trim,'chine',corners[0],k>0)
        cap_ring(trim,'chine',corners[-1],k<0)
        # Twin rear lens clusters in rounded, raised plates.
        c = Vector((k*1.437,12.219,1.685))
        axis = Vector((k*.867,.503,-.081)).normalized()
        lateral = Vector(Z).cross(axis).normalized()
        top = axis.cross(lateral)
        block(lights,'skin',c,(.242,.366,.165),.092,.045,(lateral,top,axis),7)
        block(lights,'patch',c+.089*axis,(.159,.263,.032),.078,.009,(lateral,top,axis),7)
        for j,t in enumerate((.065,-.062)):
            p = c+.104*axis+top*t
            pin(lights,'frit',p,axis,.059,.018,28,.003)
            pin(lights,'mirror',p+.012*axis,axis,.044,.019,28,.003)
            torus(lights,'spun',p+.02*axis,axis,.047,.0041,27,7)
            pin(lights,'clear',p+.023*axis,axis,.04,.011,29,.004)
            if j:
                pin(lights,'frosted',p+.029*axis,axis,.027,.006,16,.002)
        for q in (5.557,6.733,7.154,8.238,9.585,9.874,10.748,11.182,11.83,12.332):
            out,roof,low,p = chine_data(q)
            first = .029 if q<10.36 else .136
            rim = [chine(k,q,t,.002)for t in seq(first,.971,65)]
            tube(trim,'line',rim,.0023,6)
            for t in seq(first,.954,28):
                h = chine(k,q,t)[2]
                n = (k*sin(t*pi),.0,-cos(t*pi))
                nail(trim,'stud',chine(k,q-.022,t,.0034),n,.0042)
        for t in (.213,.455,.873):
            for a,b in ((4.751,8.295),(9.593,12.257)) if t<.27 else ((4.751,12.123),):
                tube(trim,'line',[chine(k,q,t,.0018)for q in seq(a,b,117)],.0023,6)
                for q in seq(a,b,ceil((b-a)/.073)):
                    nail(trim,'stud',chine(k,q,t+.008,.0031),(k*sin(pi*t),.0,-cos(pi*t)),.0043)
        for q,h,w,a in ((11.129,1.443,.708,.328),(10.94,1.545,.416,.387),
                         (7.66,1.454,.308,.211),(8.244,1.449,.258,.221),(9.213,1.416,.431,.153)):
            path = rounded((q,h),w,a,.031,5)
            chine_ribbon(trim,'line',k,path,.0056,.0034,.035,True,k<0)
            for f,v in fine_arc(inset(path,.094),.086,True)[::2]:
                n = chine_curvenormal(k,f,v,k<0)
                nail(trim,'stud',chine_side(k,f,v,.0043),n,.0051)
        for q,h in ((7.329,1.509),(10.773,1.721)):
            n = chine_curvenormal(k,q,h,k<0)
            c = Vector(chine_side(k,q,h))+n*.003
            axis = Vector(Z).cross(n).normalized()
            v = n.cross(axis)
            block(trim,'joint',c,(.12,.123,.016),.022,.005,(axis,v,n))
            block(trim,'alloy',c+.013*n+.019*v,(.08,.024,.014),.003,.002,(axis,v,n))
            countersink(trim,'steel',c+.0117*n-.019*v,n,.016,True)
    assemble(trim,'sponson-trim','Intake fences, fairing access covers and flush fasteners')
    assemble(lights,'sponson-lamps','Aft sponson lamp clusters')
# Assembly: fixed_wing
def fixed_wing(root):
    structure,linework = batch(),batch()
    for k in SIDES:
        spanwise = span(.803,[(5.939,81),(6.047,4),(6.371,24)])
        boot = [x for x in spanwise if x<=6.048]
        divisions = span(.0,[(.004,4),(.025,7),(.074,6),(.14,6),(.39,13),(.712,17),(.943,10),(1.,6)])
        ring_a,ring_b = [],[]
        for j in SIDES:
            rows = [[wing_section(k,x,t,j) for t in divisions] for x in spanwise]
            surface(structure,'skin',rows,flip=k==j)
            ring_a.extend(rows[0][::j][:-1] if j<0 else rows[0])
            ring_b.extend(rows[-1][::j][:-1] if j<0 else rows[-1])
            # The very dark leading boot is applied over both roundovers.
            strip = steps(.0,.138,25)
            rows = [[wing_section(k,x,t,j,.0029) for t in strip] for x in boot]
            surface(linework,'boot',rows,flip=k==j)
            for offset in (.144,.288,.791,.945):
                rows = [[wing_section(k,x,t,j,.0024) for t in (offset,offset+.0032)]for x in spanwise]
                surface(linework,'line',rows,flip=k==j)
            for x in (1.487,2.307,3.283,3.755,4.675,5.673,6.172):
                rows = [[wing_section(k,x+v,t,j,.004) for t in divisions] for v in (-.0027,.0027)]
                surface(linework,'line',rows,flip=k==j)
                for t in seq(.021,.961,21):
                    nail(linework,'stud',wing_section(k,x+.019,t,j,.005),(.0,.0,j),.0043)
            for t in (.156,.803,.936):
                for x in seq(1.369,6.218,68):
                    nail(linework,'stud',wing_section(k,x,t,j,.004),(.0,.0,j),.0042)
        surface(linework,'boot',[[wing_section(k,x,.0,j,.0029)for x in boot]for j in SIDES],flip=k<0)
        # Sharp-faced rear spar is recessed from the rounded flap leading edge.
        surface(structure,'flat',[[wing_section(k,x,1.,j)for x in spanwise]for j in SIDES],
                flip=k>0,smooth=False)
        panel_cap(structure,'flat',ring_a,k<0)
        panel_cap(structure,'flat',ring_b,k>0)
        for x in (1.323,3.84,6.215):
            place = Vector(hinge_station(k,x))
            pin(linework,'gunmetal',place,outboard_axis(k),.042,.01,21,.002)
            rod(linework,'gunmetal',place,place+Vector((.0,-.196,.027)),.0054,9)
    assemble(weld(structure),'wing','High wing • continuous dark leading boots and recessed rear spar')
    assemble(weld(linework),'wing-trim','Leading edge protection and skin fasteners')
# Assembly: flaperons
def flaperons(root):
    for k in SIDES:
        for i,(start,end) in enumerate(FLAP_STATIONS):
            leaf = batch()
            divisions = span(-.117,[(-.111,6),(-.042,12),(.097,8),(.579,18),(.879,9),(.984,7),(1.,4)])
            xs = seq(start,end,42)
            rings = [[],[]]
            for face in SIDES:
                rows = [[flap_section(k,x,t,face) for t in divisions] for x in xs]
                surface(leaf,'skin',rows,flip=k==face)
                for ring,row in zip(rings,(rows[0],rows[-1])):
                    ring.extend(row[::face])
                for t in (.138,.386,.795,.97):
                    surface(leaf,'line',[[flap_section(k,x,t+u,face,.0027)for u in (.0,.0038)]
                                         for x in xs],flip=k==face)
                for q in (start+.034,end-.034):
                    surface(leaf,'line',[[flap_section(k,x,t,face,.0029)for t in divisions]
                                        for x in (q-.0022,q+.0022)],flip=k==face)
                for q in seq(start+.073,end-.073,27):
                    for t in (.15,.952):
                        c = flap_section(k,q,t,face,.0042)
                        n = Quaternion(Vector(outboard_axis(k)),-k*radians(FLAP_ANGLE))@Vector((0.,0.,face))
                        nail(leaf,'stud',c,n,.0044)
            surface(leaf,'flat',[[flap_section(k,x,1.,j)for x in xs]for j in SIDES],
                    flip=k>0,smooth=False)
            panel_cap(leaf,'flat',rings[0],k<0)
            panel_cap(leaf,'flat',rings[-1],k>0)
            # A radial hinge cap and narrow lip just below the pivot.
            surface(leaf,'bright',[[flap_section(k,x,t,1,.0037) for t in (.07,.081)] for x in xs],flip=k>0)
            # The visible hinge ends remain attached to the rotating leaves.
            for j,x in ((-1,start),(1,end)):
                p = Vector(hinge_station(k,x))
                pin(leaf,'gunmetal',p,outboard_axis(k),.053,.014,24,.002)
                pin(leaf,'stud',p,outboard_axis(k),.023,.018,8,.001)
                for t in (.231,.74):
                    p = flap_section(k,x-.01*j,t,1,.001)
                    rod(leaf,'stud',p,p+Vector((k*j*.012,.0,.0)),.009,12)
            axis = outboard_axis(k)
            around = hinge_station(k,start)
            title = named(k)+(' inner' if not i else ' outer')+' flaperon'
            move = joint(group('flap-axis',title+' • pivot',around),'flap',axis,k*FLAP_ANGLE)
            assemble(weld(leaf),'flap',title,parent=move)

# Assembly: wing_saddle
def wing_saddle(root):
    shell,strips,fixture = batch(),batch(),batch()
    for k in SIDES:
        rows = []
        for q in seq(3.387,13.114,136):
            profile = shroud_data(q)
            arc = [shroud(k,q,t,profile=profile)for t in steps(.0,pi*.5,48)]
            x,y,z = arc[-1]
            arc.extend([(x*k0,q,z-h) for k0,h in ((.994,.031),(.978,.056),(.947,.077),(.85,.129),(.566,.186),(.0,.219))])
            rows.append(arc)
        surface(shell,'skin',rows,flip=k<0)
        for q in (4.313,4.997,5.612,7.989,8.531,9.782,10.562,11.44):
            tube(strips,'line',[shroud(k,q,t,.0016) for t in steps(.0,pi*.5,50)],.0026,7)
            for t in seq(.024,1.548,24):
                n = (k*sin(t),.0,cos(t))
                nail(strips,'stud',shroud(k,q+.021,t,.0038),n,.0045)
        lower = [shroud(k,q,pi*.5)for q in seq(3.886,11.421,99)]
        tube(strips,'line',lower,.0036,6)
        # Light deflector at the shoulder ahead of each wing root.
        loftpath = [(3.392,.977,2.917,.009),(3.63,1.145,2.897,.042),
                    (4.487,1.222,2.861,.061),(5.197,1.307,2.844,.071),(5.492,1.322,2.827,.083)]
        rows = []
        for q in seq(3.392,5.492,43):
            x,h,r = (loft(q,loftpath,j)for j in range(1,4))
            rows.append([(k*d,q,z)for d,z in ((.741,h-.089),(x-.044,h-r),(x-.006,h-.041),
                            (x,h-.008),(x-.018,h),(.839,h+.007))])
        surface(fixture,'mat',rows,True,k>0)
        # Close the short forward section of the tapered shoulder strake.
        poly(fixture,'mat',rows[0],k<0)
        poly(fixture,'line',rows[-1],k>0)
        tube(fixture,'skin',[row[-2]for row in rows],.0093,9)
        tube(fixture,'edge',[shroud(k,q,1.352,.0042)for q in seq(4.882,5.563,22)],.0041,7)
        for j in range(6):
            block(fixture,'joint',(k*1.175,4.732+.104*j,2.795),(.084,.079,.097),.009,.002)
        # Lapped aft covers on either side of the high wing turntable.
        for q in (8.413,8.62):
            c = Vector(roof_point(k*.819,q))
            n = Vector((.286*k,.425,.839)).normalized()
            pin(fixture,'field',c,n,.058,.022,25,.005)
            pin(fixture,'joint',c+.013*n,n,.042,.009,21)
            pin(fixture,'stud',c+.019*n,n,.032,.007,16)
    # Arched lap seams and parallel rivet rows at the brow above the
    # cockpit. These are flush panels, not a separate intake grille.
    for x in (-.601,.0,.601):
        tube(strips,'line',[roof_point(x,q,.002) for q in seq(4.32,5.64,37)],.0031,7)
        for j in SIDES:
            for q in seq(4.356,5.573,23):
                p = roof_point(x+.017*j,q,.0037)
                nail(strips,'stud',p,(.321*x,-.39,.82),.0049)
    for q in (4.947,5.085):
        for x in seq(-.608,.608,27):
            nail(strips,'stud',roof_point(x,q,.0043),(.31*x,-.39,.82),.0054)
    for a in (.719,.784,.821):
        path = [roof_point(a*sin(t),6.832+1.211*cos(t),.0015)for t in seq(.0,tau,96)[:-1]]
        tube(strips,'line' if a<.82 else 'patch',path,.0041,7,True)
    for t in seq(.0,tau,52)[:-1]:
        nail(strips,'stud',roof_point(.752*sin(t),6.832+1.211*cos(t),.0036),Z,.0063)
    for x in seq(-.596,.596,9):
        c = Vector(roof_point(x,7.622,.013))
        block(fixture,'field',c,(.062,.082,.042),.017,.006)
    assemble(weld(shell),'wing-saddle','Dorsal fairing • high wing transition')
    assemble(strips,'saddle-trim','Flush service seams around the wing pivot surround')
    assemble(fixture,'shoulder','Wing-root strakes and dorsal inspection covers')

# Assembly: twin_tails
def twin_tails(root):
    tail,wire = batch(),batch()
    for k in SIDES:
        # Staggered trailing notch receives the rudder and its top balance.
        bands = ((span(2.095,[(2.19,10),(2.884,16),(3.045,6),(3.766,15)]),0),
            (seq(3.766,5.327,41),1),(span(5.327,[(5.396,6),(5.447,7),(5.457,5)]),2))
        for stations,notch in bands:
            rings = [[],[]]
            for face in SIDES:
                rows = []
                for h in stations:
                    q0,q1,t = fin_height(h)
                    if notch==1:
                        q1 = rudder_axis(h)-.053
                    if notch==2:
                        q1 = 16.674
                    qs = steps(q0,q1,62)
                    row = [fin_point(k,q,h,face=face) for q in qs]
                    rows.append(row)
                surface(tail,'skin',rows,flip=k!=face)
                if face<0:
                    inside = rows
                else:
                    surface(tail,'patch',[[a[-1]for a in v]for v in (inside,rows)],flip=k<0)
                    for idx in (0,-1):
                        if (idx==0 and notch!=0)or(idx<0 and notch!=2):
                            continue
                        surface(tail,'skin',[inside[idx],rows[idx]],flip=(k>0)!=(idx==0))
            if notch==1:
                for h,near,far,sgn in ((3.766,rudder_axis(3.766)-.053,fin_height(3.766)[1],1),
                        (5.327,16.674,rudder_axis(5.327)-.053,1)):
                    surface(tail,'patch',[[fin_point(k,q,h,face=j)for q in seq(near,far,18)]
                                          for j in SIDES],flip=k>0)
        # Fixed section access covers and rows of bonded fasteners.
        for face in SIDES:
            for t0 in (.143,.181,.337,.701):
                track = []
                for h in seq(2.193,5.423 if t0<.46 else 5.239,69):
                    q0,q1,t = fin_height(h)
                    q = mix(q0,q1,t0)
                    if h>3.764 and q>rudder_axis(h)-.056:
                        break
                    track.append(fin_point(k,q,h,.0011,face))
                tube(wire,'line',track,.0024,5)
                for j,(x,q,h) in enumerate(track[::2]):
                    if face>0 and 4.167<h<4.749 and q>16.063:
                        continue
                    nail(wire,'stud',fin_point(k,q+.017,h,.0029,face),(face*k,0,0),.0046)
            for h in (2.134,2.79,2.933,3.207,5.401):
                q0,q1,t = fin_height(h)
                if h>5.327:
                    q1 = 16.661
                rail = [fin_point(k,q,h,.0014,face)for q in seq(q0+.018,q1,36)]
                tube(wire,'line',rail,.0021,5)
                for x,q,z in rail:
                    nail(wire,'stud',fin_point(k,q,z+.017,.003,face),(k*face,0,0),.0044)
        label = rounded((16.415,4.997),.093,.343,.013,3)
        tail_laminate(wire,'edge',k,label,.0042,k<0,5)
        tail_ribbon(wire,'line',k,label,.0081,.0047,.034,True,k<0)
        outline = rounded((16.938,3.094),.854,.327,.034)
        tail_ribbon(wire,'line',k,outline,.0038,.003,.047,True,k<0)
        c = Vector(fin_point(k,16.835,3.993,.004,-1))
        block(wire,'field',c,(.166,.384,.027),.04,.01,(Y,Z,X))
        for h in (2.388,2.777,3.367):
            pin(wire,'stud',(k*TAIL_X,17.406,h),Y,.007,.076,10)
    bead(wire,'port',(TAIL_X,16.452,5.457),(.046,.066,.043),26,14)
    pin(wire,'chrome',(TAIL_X,16.452,5.446),Z,.059,.018,24,.004)
    # A small fairing sits below the port rudder.
    bead(wire,'field',(TAIL_X,17.364,3.661),(.061,.082,.041),23,12)
    pin(wire,'frosted',(TAIL_X,17.449,3.661),Y,.023,.011,19)
    assemble(weld(tail),'fin','Twin fins • narrow blade tops and lower keels')
    assemble(wire,'fin-trim','Static wicks, service covers and port beacon')

# Assembly: tail_markings
def tail_markings(root):
    ink = batch()
    for k in SIDES:
        # Forward-facing star field on both sides, drawn on the individual
        # curved fin panels. Thirteen bars and alternating rows of 6/5.
        q0,h0 = 16.047,4.205
        width,high = .874,.468
        for i in range(13):
            near = q0+width*.403 if i>=6 else q0
            rows = []
            for h in seq(h0+i*high/13,h0+(i+1)*high/13,3):
                rows.append([fin_point(k,q,h,.0041)for q in seq(near,q0+width,33)])
            surface(ink,'red' if i%2==0 else 'white',rows,flip=k<0)
        field = [[fin_point(k,q,h,.0041)for q in seq(q0,q0+width*.403,17)]
                  for h in seq(h0+high*6/13,h0+high,16)]
        surface(ink,'blue',field,flip=k<0)
        for row in range(9):
            h = h0+high*(6.+.7*(row+1))/13
            for col in range(6-row%2):
                q = q0+width*.403*(2*col+1+row%2)/12.
                star = []
                for j in range(10):
                    a = j*pi*.2
                    r = .0142 if j%2==0 else .00621
                    star.append(fin_point(k,q-r*sin(a),h+r*cos(a),.0053))
                poly(ink,'white',star,k<0)
        tail_stamp(ink,'white','12',k,(17.215,2.378),.201,.205,.0049,k<0,False)
    assemble(ink,'tail-flag','HMX-1 • tail number 12 and two fifty-star flags')
# Assembly: vertical_controls
def rudder_point(k,h,t,j):
    u = rudder_axis(h)
    q0 = u-.028 if h<5.343 else 16.702
    q1 = 17.417 if h<=5.366 else 17.417-.031*fade(h,5.366,5.454)
    q = mix(q0,q1,t)
    x,y,z = fin_point(k,q,h,.0,j)
    w = (x*k-TAIL_X)*piece(t,((.0,.0),(.008,.576),(.026,.879),(.073,1.),(1.,1.)))
    return (k*(TAIL_X+w),q,h)

def vertical_controls(root):
    for k in SIDES:
        shell = batch()
        hs = span(3.79,[(3.868,6),(5.199,29),(5.327,8),(5.343,1),(5.388,5),(5.454,7)])
        for j in SIDES:
            rows = [[rudder_point(k,h,t,j)for t in steps(.0,1.,33)]for h in hs]
            surface(shell,'skin',rows,flip=k!=j)
            if j<0:
                inward = rows
            else:
                surface(shell,'patch',[[a[-1]for a in v]for v in (inward,rows)],flip=k<0)
                for idx in (0,-1):
                    surface(shell,'skin',[inward[idx],rows[idx]],flip=(k>0)!=(idx==0))
            for t in (.39,.937):
                line = []
                for h in seq(3.819,5.308,32):
                    x,q,z = rudder_point(k,h,t,j)
                    line.append((x+j*k*.001,q,z))
                tube(shell,'line',line,.0023,5)
                for x,q,h in line:
                    nail(shell,'stud',(x+j*k*.002,q+.014,h),(k*j,0,0),.0039)
        for h in (3.939,4.673,5.203):
            p = (TAIL_X*k,rudder_axis(h)+.043,h)
            pin(shell,'gunmetal',p,X,.033,.121,21,.003)
            for j in SIDES:
                pin(shell,'stud',(p[0]+.062*j,p[1],p[2]),X,.023,.009,9,.001)
        for h in (3.951,4.63,5.34):
            rod(shell,'gunmetal',(k*TAIL_X,17.411,h),(k*TAIL_X,LENGTH,h),.0045,10,.0,.0021)
            pin(shell,'stud',(k*TAIL_X,17.424,h),Y,.0081,.03,12,.001)
        location = (k*TAIL_X,rudder_axis(3.79),3.79)
        pivot = joint(group('rudder-axis',named(k)+' rudder post',location),'rudder',(.0,.046,1.),-15.7)
        assemble(weld(shell),'rudder',named(k)+' rudder and upper balance',parent=pivot)
# Assembly: empennage
def empennage(root):
    fixed = batch()
    xs = seq(-TAIL_X,TAIL_X,100)
    edges = [[],[]]
    ts = steps(.0,1.,65)
    for j in SIDES:
        rows = [[stabilizer(x,t,j)for t in ts]for x in xs]
        surface(fixed,'skin',rows,flip=j>0)
        for x in (-2.426,-1.529,-.887,.0,.887,1.529,2.426):
            tube(fixed,'line',[stabilizer(x,t,j,.0018)for t in ts],.0023,6)
            for t in seq(.07,.916,16):
                nail(fixed,'stud',stabilizer(x+.02,t,j,.003),(.0,.0,j),.0044)
        for t in (.069,.522,.953):
            tube(fixed,'line',[stabilizer(x,t,j,.0014)for x in xs],.0025,6)
        for idx in (0,-1):
            edges[idx].extend(rows[idx][::j])
    surface(fixed,'flat',[[stabilizer(x,1.,j)for x in xs]for j in SIDES],flip=True)
    # The tailplane enters each fin; cap just inside the shoulder.
    panel_cap(fixed,'patch',edges[0],False)
    panel_cap(fixed,'patch',edges[1],True)
    for k in SIDES:
        elevator = batch()
        span_ = seq(.021,2.557,48)
        outline = span(-.079,[(-.072,7),(-.008,11),(.811,25),(1.,8)])
        boundaries = [[],[]]
        for face in SIDES:
            rows = [[elevator_leaf(k*x,t,face)for t in outline]for x in span_]
            surface(elevator,'skin',rows,flip=face==k)
            for j in (0,-1):
                boundaries[j].extend(rows[j][::face])
            for t in (.211,.938):
                tube(elevator,'line',[elevator_leaf(k*x,t,face,.0017)for x in span_],.0026,7)
                for x in seq(.056,2.473,34):
                    nail(elevator,'stud',elevator_leaf(k*x,t+.017,face,.0027),(.0,.0,face),.0047)
            for x in (.078,1.479,2.509):
                tube(elevator,'line',[elevator_leaf(k*x,t,face,.0017) for t in outline],.0024,7)
        surface(elevator,'flat',[[elevator_leaf(k*x,1.,j)for x in span_]for j in SIDES],flip=k>0)
        panel_cap(elevator,'flat',boundaries[0],k<0)
        panel_cap(elevator,'flat',boundaries[1],k>0)
        for x in (.021,2.557):
            h = 3.058-.085*x/TAIL_X
            pin(elevator,'gunmetal',(k*x,16.646,h),X,.043,.019,20,.002)
        p = (0.,16.646,3.058)
        axis = (1.,.0,-.085*k/TAIL_X)
        pivot = joint(group('elevator-axis',named(k)+' elevator pivot',p),'elevator',axis,-16.)
        assemble(weld(elevator),'elevator',named(k)+' elevator',parent=pivot)
    assemble(weld(fixed),'stabilizer','Horizontal stabilizer • panelled bridge between the fins')

# Assembly: aerials
def aerials(root):
    detail,lower = batch(),batch()
    # The three stepped blade and cap silhouettes distinguish this
    # aircraft's upper deck in the five reference views of 168339.
    for key,x,q,dq,w,h,lean in (
        ('black',-.133,10.631,.188,.049,.318,.022),
        ('cam',.124,11.205,.16,.046,.207,.139),
        ('field',.0,12.378,.271,.064,.189,-.036)):
        z = roof_point(x,q)[2]
        block(detail,'patch',(x,q,z+.002),(w*1.561,dq+.093,.044),.02,.006)
        rows = []
        for j in (.0,.09,.874,.979,1.):
            r = (1.-.222*j)*(.862 if j==1. else 1.)
            rows.append([(x+a,q+b+lean*j,z+h*j)for a,b in fillet(w*.5*r,dq*.5*r,.019,3)])
        surface(detail,key,rows,True)
        poly(detail,key,rows[-1])
        if q>12.:
            block(detail,'mat',(x,q+lean,z+h+.011),(.249,.41,.037),.087,.009)
            block(detail,'skin',(x,q+lean,z+h+.031),(.248,.409,.013),.087,.005)
    # The upper body fasteners run right through the aft centre panels.
    for k in SIDES:
        for q in (9.831,10.246,11.681):
            x = .451*k
            p = roof_point(x,q)
            pin(detail,'field',p,Z,.077,.032,29,.006)
            torus(detail,'line',(x,q,p[2]+.015),Z,.049,.0038,27,6)
            pin(detail,'steel',(x,q,p[2]+.016),Z,.026,.004,17)
        c = Vector(side(k,9.767,2.794))
        n = skin_curvenormal(k,9.767,2.794,k<0)
        pin(detail,'flat',c,n,.053,.019,26,.004)
        pin(detail,'joint',c+.016*n,n,.033,.006,22)
    # Inspection panels step across the belly. Vary the longitudinal
    # spacing so seams follow the landing gear and ramp boundaries.
    for q in (3.156,3.722,4.613,5.987,7.135,8.688,9.242,10.194):
        port = .74 if q<4.9 else .95
        tube(lower,'line',[under(q,x,.0014)for x in seq(-port,port,39)],.003,6)
        for x in seq(-port+.036,port-.036,26):
            nail(lower,'stud',under(q-.017,x,.003),(.0,.0,-1.),.0044)
    for x in (-.718,-.641,-.338,.338,.641,.718):
        path = [under(q,x,.0016)for q in seq(3.106,10.252,107)]
        tube(lower,'line',path,.0029,6)
        for q in seq(3.19,10.197,82):
            nail(lower,'stud',under(q,x+.023,.0034),(.0,.0,-1.),.0044)
    for x,q,h,w,key in ((.0,6.055,.148,.211,'cam'),(.0,7.513,.239,.193,'mat'),
                        (.0,8.873,.144,.11,'field'),(-.15,9.249,.113,.096,'cam')):
        c = Vector(under(q,x,.0044))
        block(lower,'field',c,(w+.066,h+.075,.023),.034,.003)
        block(lower,key,c-Vector((.0,.0,.011)),(w,h,.017),.027,.002)
    for x,q,h in ((.0,7.52,.192),(.37,9.786,.101),(-.37,9.786,.101)):
        c = Vector(under(q,x,h*.45))
        block(lower,'black',c,(.053,.197,h),.019,.012)
    for x,q,w in ((-.511,5.272,.077),(.562,3.354,.071),(-.562,3.354,.071),
                  (.0,9.686,.123),(.744,9.711,.065),(-.744,9.711,.065)):
        c = Vector(under(q,x,.016))
        pin(lower,'belly',c,Z,w*1.137,.057,24,.004)
        if q==5.272:
            torus(lower,'spun',c-Vector((.0,.0,.027)),Z,w*.815,.007,28,7)
            bead(lower,'port',c-Vector((.0,.0,.032)),(w*.695,w*.695,w*.617),22,11)
        elif q==3.354:
            landing_lamp(lower,c-Vector((.0,.0,.057)),w,(.0,-.16,-1.))
        else:
            pin(lower,'tan',c-Vector((.0,.0,.029)),Z,w*.761,.009,23,.002)
            pin(lower,'joint',c-Vector((.0,.0,.035)),Z,w*.118,.007,12)
    for k in SIDES:
        for q in (5.913,6.724,8.193,8.609,9.933):
            c = Vector(under(q,k*.484,.006))
            pin(lower,'flat',c,Z,.054,.026,24,.003)
            countersink(lower,'plug',c-Vector((0.,0.,.014)),(.0,.0,-1.),.027,True)
    assemble(detail,'aerials','Dorsal blade silhouettes, cap and frame apertures')
    assemble(lower,'belly','Service belly • lights, blades and access fittings')
# Assembly: tilt_stations
def tilt_stations(root):
    fixed = batch()
    for k in SIDES:
        c = Vector(post_at(k,PIVOT))
        g = joint(group('tilt-'+outboard_id(k),named(k)+' nacelle pivot',c),'tilt',X,90.)
        joint(group('rotor-'+outboard_id(k),named(k)+' three-bladed proprotor',post_at(k,MAST),g),
              'rotor',Z,-135.*k)
        # A fixed circular shoulder meets a concentric moving ring. The
        # centre is recessed behind the wingtip fairing.
        p = Vector((6.33*k,PIVOT[1],PIVOT[2]))
        v = Vector((k,0.,0.))
        revolve(fixed,'chine',p,v,[(-.177,.236),(-.156,.348),(-.112,.429),(-.067,.462),
                (.0,.474),(.043,.468),(.059,.453),(.066,.428),(.066,.404)],62,True)
        pin(fixed,'gunmetal',p+.066*v,v,.395,.022,59,.006)
        torus(fixed,'joint',p+.067*v,v,.397,.009,61,6)
        # A curved static guard ahead of each trunnion.
        arc = [(-.518,-.17),(-.534,-.067),(-.514,.109),(-.476,.274),
               (-.423,.404),(-.346,.469),(-.261,.503),(-.123,.511),(-.034,.51),
               (.028,.44),(.098,.26),(.138,.126),(.036,.063),(-.043,-.046)]
        slab(fixed,'patch',(6.024*k,5.682,3.691),Y,Z,edge_loop(arc,.022),[],.019)
        # Curved guard on the outside of the wing, ahead of the sleeve.
        guide = (
            (3.143,6.237,5.973,.041,.102),
            (3.161,6.227,5.947,.079,.176),
            (3.207,6.191,5.899,.127,.289),
            (3.296,6.148,5.846,.156,.378),
            (3.402,6.134,5.804,.164,.418),
            (3.566,6.123,5.759,.163,.461),
            (3.731,6.112,5.729,.149,.515),
            (3.899,6.092,5.723,.124,.478),
            (3.982,6.063,5.789,.089,.359),
            (4.034,6.052,5.926,.046,.211),
            (4.049,6.047,6.017,.007,.078))
        shroud = []
        for z in span(3.143,[(3.207,5),(3.406,5),(3.863,9),(4.049,9)]):
            cx,cq,ex,eq = (loft(z,guide,i) for i in range(1,5))
            shroud.append([(k*(cx+ex*cos(a)),cq+eq*sin(a),z+.037*eq*sin(a))
                           for a in seq(.0,tau,54)[:-1]])
        surface(fixed,'chine',shroud,True,k<0)
        for end in (0,-1):
            cap_ring(fixed,'patch',shroud[end],k<0 if end==0 else k>0)
        tube(fixed,'line',shroud[6],.0028,6,True)
        # Recessed oval in the outboard side of the cover, trim bead and
        # local castings visible through the gap under the tip bearing.
        outlines = []
        for r in (1.,.959,.921,.848,.733,.642,.538,.432,.317,.205,.102):
            ring = []
            for h in seq(.0,tau,54)[:-1]:
                a,z = -.247+r*signpow(cos(h),.742)*1.082,3.663+r*.362*sin(h)
                cx,cq,ex,eq = (loft(z,guide,i) for i in range(1,5))
                ring.append((k*(cx+ex*cos(a)+.009),cq+eq*sin(a),z+.037*eq*sin(a)))
            outlines.append(ring)
        surface(fixed,'joint',outlines,True,k>0)
        cap_ring(fixed,'joint',outlines[-1],k>0)
        tube(fixed,'plug',outlines[0],.009,7,True)
        for x0,q0,z0,x1,q1,z1 in ((6.281,5.521,3.491,6.318,5.842,3.769),
                (6.282,5.61,3.413,6.311,5.949,3.639),
                (6.292,5.547,3.722,6.264,5.818,3.907)):
            begin,end = Vector((k*x0,q0,z0)),Vector((k*x1,q1,z1))
            linkage(fixed,'gunmetal',begin,end,.021)
            for p in (begin,end):
                anchorage = Vector((k*6.152,p.y,p.z))
                rod(fixed,'gunmetal',anchorage,p,.028,19,.003)
                pin(fixed,'plug',p-k*.041*Vector(X),X,.036,.027,17,.003)
                hinge_bolt(fixed,p,X,.025,.101,'plug','spun')
        for j in range(3):
            flexible(fixed,[(k*6.216,5.441,3.581+j*.048),(k*6.336,5.587,3.478+j*.044),
                    (k*6.274,5.852,3.791+j*.009),(k*6.311,6.01,3.727+j*.034)],.0078,'spun' if j==0 else 'hose')
        for j in range(5):
            q,z = 5.863+j*.023,3.662+j*.059
            start = Vector((k*6.165,q,z))
            end = Vector((k*(6.328-.01*j),q,z))
            rod(fixed,'plug',start,end,.017,12)
            hinge_bolt(fixed,end,X,.021,.035,'steel' if j==3 else 'gunmetal','spun')
        for j in range(4):
            h = .102*j
            path = [(k*6.303,5.746,3.572+h),(k*6.332,5.849,3.628+h),
                    (k*6.354,5.996,3.464+h),(k*6.316,6.144,3.604+h)]
            flexible(fixed,path,.0067,'gunmetal' if j else 'steel',True,15)
        for dx in (-.026,.026):
            nail(fixed,'stud',(k*(6.205+dx),5.661,3.232),(0.,-1.,0.),.0055)
        pin(fixed,'field',(6.041*k,5.831,3.819),X,.076,.034,27,.003)
        for a in seq(.0,tau,21)[:-1]:
            x,r = 6.398,.431
            nail(fixed,'stud',(k*x,PIVOT[1]+r*cos(a),PIVOT[2]+r*sin(a)),v,.0071)
        pivot = batch()
        p = Vector((6.417*k,PIVOT[1],PIVOT[2]))
        revolve(pivot,'patch',p,v,[(.0,.38),(.005,.421),(.024,.445),(.062,.451),
              (.143,.438),(.199,.397),(.214,.355),(.267,.336)],59,True)
        torus(pivot,'joint',p+.094*v,v,.45,.0083,55,7)
        revolve(pivot,'inner',p,v,[(.233,.289),(.276,.341),(.324,.371),(.427,.362)],42,True)
        for a in seq(.0,tau,12)[:-1]:
            q,z = PIVOT[1]+.327*cos(a),PIVOT[2]+.327*sin(a)
            pin(pivot,'plug',(k*6.605,q,z),v,.032,.091,9,.003)
        assemble(pivot,'tilt-ring',named(k)+' rotating trunnion casing',parent=g)
    assemble(fixed,'wingtip-cuff','Fixed wingtip shoulders and crescent fairings')
# Assembly: nacelle_shells
def nacelle_shells(root):
    for k in SIDES:
        case = batch()
        post_z = span(1.319,[(2.306,10),(3.621,16),(4.867,19),(5.265,8),(5.642,15),(5.693,3)])
        bow_z = span(1.955,[(2.112,9),(2.593,16),(3.63,12),(4.758,18),(5.17,12),(5.293,12)])
        box_z = span(1.216,[(1.241,4),(2.118,19),(2.273,8),(2.369,9)])
        for region,heights in (('post',post_z),('bow',bow_z),('box',box_z)):
            rows = []
            for z in heights:
                profile = pod_profile(region,z)
                rows.append(join_pod(case,'cowling',k,z,profile))
            surface(case,'cowling',rows,True,k<0)
            if region!='box':
                cap_ring(case,'belly',rows[0],k<0)
            if region!='bow':
                cap_ring(case,'cowling',rows[-1],k>0)
        assemble(case,'nacelle',named(k)+' nacelle • tapered post, cheek and outlet fairing',parent=nacelle(k))

# Assembly: cowling_apertures
def cowling_apertures(root):
    for k in SIDES:
        s = batch()
        # Double-curved inlet lip turns back into a screened recess.
        lip = [
            (5.293,.449,5.558,6.302,.891),
            (5.298,.437,5.572,6.281,.91),
            (5.302,.419,5.591,6.265,.92),
            (5.303,.405,5.608,6.251,.931),
            (5.298,.391,5.626,6.238,.945),
            (5.281,.373,5.644,6.219,.972),
            (5.257,.357,5.661,6.21,.995),
            (5.229,.345,5.676,6.2,1.),
            (5.2,.336,5.686,6.192,1.),
            (5.164,.329,5.695,6.187,1.),
            (5.129,.326,5.702,6.184,1.),
            (5.092,.323,5.706,6.18,1.),
            (5.049,.32,5.709,6.177,1.),
            (5.023,.319,5.71,6.176,1.)]
        rims = [join_pod(s,'lip',k,z,shape) for z,*shape in lip]
        surface(s,'cowling',rims[:7],True,k<0)
        surface(s,'lip',rims[6:10],True,k<0)
        surface(s,'char',rims[9:],True,k<0)
        cap_ring(s,'void',rims[-1],k>0)
        p = (k*CENTER,5.943,5.026)
        for i in range(43):
            a = tau*i/43.
            direction = Vector((.306*cos(a),.226*sin(a),.0))
            rod(s,'grille',Vector(p)+.35*direction,Vector(p)+direction,.003,5)
        for f in (.627,.758,.926):
            tube(s,'grille',[(p[0]+f*.308*cos(a),p[1]+f*.226*sin(a),5.029) for a in seq(.0,tau,64)],.0027,5,True)
        centerline = (k*CENTER,5.963,5.016)
        revolve(s,'patch',centerline,Z,[(.0,.177),(.079,.167),(.153,.152),(.199,.141),
               (.241,.13),(.278,.114),(.301,.097),(.322,.074),(.333,.056),
               (.342,.032),(.347,.009)],53,True)
        torus(s,'line',centerline,Z,.171,.0033,43,6)
        torus(s,'line',(k*CENTER,5.963,5.165),Z,.154,.0025,43,6)

        # Exhaust fairing lower return and recessed louvers.
        outlet = [
            (1.216,.288,5.681,6.819,.237),
            (1.207,.279,5.691,6.803,.216),
            (1.203,.266,5.704,6.791,.212),
            (1.201,.236,5.736,6.759,.21),
            (1.207,.225,5.746,6.749,.211),
            (1.219,.22,5.749,6.745,.225),
            (1.262,.219,5.753,6.739,.229),
            (1.308,.216,5.755,6.736,.233)]
        rims = [join_pod(s,'lip',k,z,shape) for z,*shape in outlet]
        surface(s,'belly',rims[:5],True,k>0)
        surface(s,'gunmetal',rims[4:7],True,k>0)
        surface(s,'char',rims[6:],True,k>0)
        cap_ring(s,'void',rims[-1],k<0)
        for q in seq(5.834,6.654,12):
            block(s,'char',(k*CENTER,q,1.28),(.421,.024,.043),.006,.003,(X,(0.,1.,.322),(0.,-.322,1.)))
        for d in SIDES:
            block(s,'patina',(k*(CENTER+d*.204),6.25,1.243),(.012,.884,.043),.004,.002)
        # Thin vertical ribs and the small fore cutout on the end fairing.
        face = [(-.229,2.138),(-.188,1.807),(-.161,1.59),(-.125,1.549),
                (.125,1.549),(.161,1.59),(.188,1.807),(.229,2.138)]
        profile = edge_loop(face,.023)
        deflect = []
        for t in (.0,.33,.7,1.):
            rail = []
            for x,z in inset(profile,t*.23):
                d = .054+.193*(1.-t)
                q = min(pod_profile('box',z)[1],pod_profile('bow',max(1.955,z))[1])
                rail.append((k*(CENTER+x),q-d*(1.-.485*fade(z,1.46,1.85)),z))
            deflect.append(rail)
        rear = [(x,5.65,z) for x,q,z in deflect[0]]
        surface(s,'patch',[rear,deflect[0]],True,k<0)
        tube(s,'patch',deflect[0],.015,9,True)
        surface(s,'gunmetal',deflect[:2],True,k<0)
        surface(s,'char',deflect[1:],True,k<0)
        cap_ring(s,'void',deflect[-1],k>0)
        for x in SIDES:
            spine = [(k*(CENTER+x*dx),q,z) for dx,q,z in ((.238,5.451,2.216),(.227,5.408,2.079),(.223,5.389,1.971),
                        (.215,5.391,1.853),(.202,5.401,1.711),(.179,5.406,1.596),
                        (.144,5.426,1.52),(.115,5.47,1.473))]
            tube(s,'patch',spine,.024,12)
            tube(s,'line',[(x,y-.023,z) for x,y,z in spine],.0023,6)
            beads = [(u,y+.071,h) for u,y,h in spine]
            # The small rib has a folded metal web behind its rolled edge.
            # Keep the inner surface and close a 2.2 mm return on all sides.
            outward = k*x
            reverse = outward>0
            surface(s,'patch',[spine,beads],False,reverse)
            outside = [(u+.0022*outward,y,h) for u,y,h in spine]
            rim = [(u+.0022*outward,y,h) for u,y,h in beads]
            surface(s,'patch',[outside,rim],False,not reverse)
            surface(s,'patch',[beads,rim],False,reverse)
            surface(s,'patch',[spine,outside],False,not reverse)
            for j in (0,-1):
                poly(s,'patch',[spine[j],beads[j],rim[j],outside[j]],(j==0)==reverse)
            a = Vector((k*(CENTER+x*.179),5.439,1.899))
            block(s,'spun',a,(.046,.031,.121),.008,.002)
            nail(s,'steel',a+Vector((.0,-.016,.025)),(.0,-1.,.0),.0073)
            p = a+Vector((-k*x*.028,-.001,-.047))
            rod(s,'spun',p,p+Vector((-k*x*.012,.029,-.185)),.0091,10)
            rod(s,'plug',p,p+Vector((-k*x*.011,.012,-.115)),.014,14)
        for z in (1.631,1.683,1.735):
            rod(s,'char',(k*CENTER-.109,5.509,z),(k*CENTER+.109,5.509,z),.005,9)
        # Small rounded busk bridging the top of the recessed opening.
        nose = []
        for z,w,q,r in ((1.786,.069,5.468,.044),(1.792,.118,5.459,.071),(1.812,.136,5.449,.089),
                        (1.869,.141,5.421,.103),(1.942,.148,5.409,.123),(1.973,.153,5.416,.128),
                        (1.987,.17,5.428,.137),(1.998,.195,5.441,.145),(2.031,.209,5.457,.157),
                        (2.12,.227,5.472,.164),(2.261,.232,5.49,.147),
                        (2.347,.222,5.51,.128),(2.411,.216,5.579,.127),
                        (2.459,.211,5.613,.126),(2.512,.206,5.658,.118)):
            nose.append([(k*(CENTER+w*signpow(cos(t),.642)),q+r*signpow(sin(t),.642),z)
                         for t in seq(.0,tau,48)[:-1]])
        surface(s,'cowling',nose,True,k<0)
        cap_ring(s,'patch',nose[0],k<0)
        cap_ring(s,'patch',nose[-1],k>0)
        pin(s,'line',(k*CENTER,5.297,1.972),Y,.083,.028,32,.005)
        pin(s,'field',(k*CENTER,5.281,1.972),Y,.075,.011,32,.004)
        assemble(s,'cowling-ducts',named(k)+' inlet lip, domed centre and outlet returns',parent=nacelle(k))

# Assembly: nacelle_scoops
def nacelle_scoops(root):
    # The small curved vent on the back of each outer side is different
    # from the long rectangular cheek outlet below the intake shoulder.
    for k in SIDES:
        s = batch()
        cuts = (
            (2.415,.241,6.793,.044,.069),
            (2.463,.284,6.798,.071,.116),
            (2.517,.318,6.809,.092,.134),
            (2.738,.414,6.838,.144,.198),
            (2.982,.501,6.871,.174,.238),
            (3.153,.535,6.89,.189,.267),
            (3.207,.544,6.892,.192,.269),
            (3.231,.548,6.894,.184,.258),
            (3.248,.554,6.896,.167,.245),
            (3.249,.561,6.897,.154,.231),
            (3.241,.564,6.898,.143,.219),
            (3.219,.567,6.901,.132,.206),
            (3.146,.565,6.901,.117,.191),
            (3.078,.561,6.905,.103,.172))
        rows = []
        for z,xc,qc,r,b in cuts:
            ring = []
            for a in seq(.0,tau,57)[:-1]:
                dx,dq = .868*r*cos(a),b*sin(a)
                h = z+(.288*dq-.279*dx)*fade(z,2.43,2.997)
                ring.append((k*(CENTER+xc-.086*fade(z,2.432,2.965)+dx),qc+dq+.028*fade(z,2.432,2.965),h))
            rows.append(ring)
        surface(s,'cowling',rows[:11],True,k<0)
        surface(s,'line',rows[10:12],True,k<0)
        surface(s,'char',rows[11:],True,k<0)
        tube(s,'line',rows[4],.0024,6,True)
        cap_ring(s,'void',rows[-1],k>0)
        for q in seq(6.819,7.055,5):
            h = 3.099+.288*(q-6.933)
            rod(s,'grille',(k*(CENTER+.409),q,h+.013),(k*(CENTER+.505),q,h-.013),.0048,6)
        # The lower fairing has a dark transverse slot, an outboard
        # chamfered vent and a pair of long access covers.
        rows = []
        for z,front,rear,dx,res in (
                (2.273,5.637,6.627,.368,.002),(2.312,5.668,6.595,.388,.004),
                (2.353,5.684,6.58,.397,.004),(2.398,5.7,6.568,.408,.004),
                (2.462,5.722,6.532,.388,.006),(2.479,5.749,6.504,.353,.006)):
            rail = []
            for t in seq(.0,1.,26):
                q = mix(front,rear,t)
                x = dx-.051*(t-.5)**4-.019*(1.-fade(t,.0,.051))-.015*fade(t,.939,1.)
                rail.append((k*(CENTER+x+res),q,z))
            rows.append(rail)
        surface(s,'void',rows,False,k<0)
        for row in (rows[0],rows[-1]):
            tube(s,'gunmetal',row,.0084,7)
        for i in (0,-1):
            tube(s,'patch',[row[i]for row in rows],.022,9)
        # Return flanges connect the open visual recess to the lacquer.
        outline = rows[0][:-1]+[r[-1]for r in rows[:-1]]+rows[-1][::-1][:-1]+[r[0]for r in rows[::-1][:-1]]
        inner = [(k*(CENTER+.21),q,z) for x,q,z in outline]
        surface(s,'patch',[inner,outline],True,k<0)
        for ix in range(7):
            q = 5.78+ix*.111
            rod(s,'char',(k*(CENTER+.395),q,2.317),(k*(CENTER+.388),q-.033,2.431),.0071,6)
        # Soft rolled lower edge and raised end clips.
        bead(s,'patch',(k*(CENTER+.359),6.136,2.294),(.079,.479,.056),52,16)
        tube(s,'field',[(k*(CENTER+.391),5.658,2.327),(k*(CENTER+.423),5.721,2.333),
              (k*(CENTER+.437),5.969,2.331),(k*(CENTER+.437),6.369,2.331),
              (k*(CENTER+.417),6.559,2.329),(k*(CENTER+.393),6.627,2.316)],.021,11)
        # Vented shroud on the inner face is visible behind the wingtip
        # mechanism. These rails follow the nacelle on conversion.
        inner_c = Vector((k*(CENTER-.381),6.562,4.395))
        for x,mat in ((.024,'joint'),(-.01,'flat')):
            p = inner_c+Vector((k*x,.0,.0))
            arc = []
            for t,r in ((.0,.23),(.139,.76),(.179,.944),(.191,.988),(.206,1.)):
                center = p+Vector((k*(t-.21),.0,.0))
                arc.append([center+Vector((.0,.557*r*cos(a),.795*r*sin(a)))
                            for a in seq(.0,tau,61)[:-1]])
            surface(s,mat,arc,True,k<0)
            cap_ring(s,mat,arc[0],k<0)
            tube(s,'joint',arc[3],.0091,7,True)
        assemble(s,'nacelle-scoops',named(k)+' curved scoop and vented cheek fairings',parent=nacelle(k))

# Assembly: visible_pivot_fittings
def visible_pivot_fittings(root):
    for k in SIDES:
        s = batch()
        # Only the visible surfaces protruding above the circular mount,
        # reconstructed from photographs. The mechanism is not simulated.
        edge = [(5.976,4.071),(6.025,4.371),(6.145,4.633),(6.267,4.734),
               (6.547,4.746),(6.646,4.628),(6.658,4.274),(6.396,3.946),(6.291,3.816)]
        slab(s,'gunmetal',(k*6.57,.0,.0),Y,Z,edge_loop(edge,.061),
             [ellipse((6.409,4.581),.081,.069,23),ellipse((6.208,4.34),.088,.111,29)],.039)
        for i in (0,1):
            u = (k*(6.498+.104*i),5.926+.592*i,3.935+.021*i)
            v = (k*(6.505+.11*i),6.144+.322*i,4.57+.053*i)
            linkage(s,'black',u,v,.032)
            for p in (u,v):
                hinge_bolt(s,p,X,.047,.091,'gunmetal','steel')
        for q,z in ((6.481,4.453),(6.334,4.682),(6.106,4.21),(6.263,4.087)):
            p = (k*6.492,q,z)
            pin(s,'black',p,X,.044,.143,15,.003)
            pin(s,'plug',(k*6.429,q,z),X,.031,.018,8,.003)
        for j in range(4):
            shift = j*.032
            route = [(k*(6.491+shift),6.35+shift,4.014),(k*(6.397+shift),6.835,4.182),
                     (k*(6.449+shift),6.877+shift,4.911),(k*(6.547+shift),6.434,4.71)]
            flexible(s,route,.013,'hose' if j!=2 else 'gunmetal')
        for i in (0,1):
            q = 6.255+.041*i
            flexible(s,[(k*6.553,q,4.246),(k*6.434,q,4.479),(k*6.464,q,4.632),
                        (k*6.519,q,4.693)],.009,'steel')
        block(s,'black',(k*6.533,6.332,4.717),(.214,.115,.077),.009,.006,(Y,Z,X))
        for x in (6.508,6.548):
            pin(s,'plug',(k*x,6.332,4.75),Y,.014,.243,9)
        # A raised crescent cover on the nacelle itself follows the plate.
        rib = [(k*6.533,5.929,4.207),(k*6.569,6.009,4.467),(k*6.624,6.139,4.738),
               (k*6.685,6.29,4.929),(k*6.726,6.476,5.031),(k*6.791,6.684,5.081)]
        tube(s,'patch',rib,.041,13)
        tube(s,'line',[(x-k*.04,q,z) for x,q,z in rib],.0036,6)
        # A small exposed cover on the trailing face.
        c = (k*(CENTER-.304),6.971,4.294)
        block(s,'flat',c,(.238,.781,.166),.057,.022,(Y,Z,X))
        for z in (4.092,4.137,4.182,4.227,4.272,4.317):
            block(s,'joint',(k*(CENTER-.36),7.079,z),(.107,.022,.041),.008,.002,(X,Z,Y),3)
        assemble(s,'tilt-fittings',named(k)+' visible pivot covers, hinges and lines',parent=nacelle(k))

# Assembly: nacelle_markings
def chevrons(s,k):
    rev = k<0
    # The three cream stripes are laid over the curved shoulder.
    # The lettering is drawn along each stripe, with the port and
    # starboard inscriptions individually oriented to remain legible.
    for i,(title,delta,q,z,length,offset) in enumerate((
            ('JET',.228,5.854,4.217,1.028,.692),
            ('DANGER',-.006,5.851,4.698,.482,.247),
            ('INTAKE',-.244,5.854,4.217,1.028,.711))):
        w = .068 if i!=1 else .078
        end = (q+delta*length,z+length)
        d = .0042+i*.0011
        pod_ribbon(s,'cream',k,'bow',[(q,z),end],w,d,.016,False,rev)
        u = Vector((-k*delta,-k)).normalized()
        v = Vector((1.,-delta)).normalized()
        c = Vector((q+offset*delta,z+offset))
        for contour in stencil(title,.147 if i==0 else .321,.043,False):
            pts = [c+u*x+v*y for x,y in contour]
            poly(s,'line',[pod_side(k,'bow',a,b,.0096) for a,b in pts])
    corner = [(5.817,4.22),(5.853,4.086),(5.89,4.22)]
    pod_laminate(s,'cream',k,'bow',corner,.005,rev)

def nacelle_markings(root):
    for k in SIDES:
        s = batch()
        rev = k<0
        chevrons(s,k)
        inboard = batch()
        chevrons(inboard,-k)
        offset = len(s[0])
        s[0].extend((x+2*k*CENTER,q,z)for x,q,z in inboard[0])
        s[1].extend(tuple(j+offset for j in face) for face in inboard[1])
        s[2].extend(inboard[2])
        s[3].extend(inboard[3])
        for text,w,z in (('BEWARE',.306,1.637),('OF BLAST',.346,1.548)):
            pod_stamp(s,'cream',text,k,'box',(6.253,z),w,.062,.006,rev,False)
        for line,z in (('VENT',3.221),('ACCESS',3.18)):
            pod_stamp(s,'tan',line,k,'bow',(6.186,z),.106,.016,.006,rev,False)
        # Marker lamps at the upper outboard seam.
        q,z = 6.731,4.731
        base = Vector(pod_side(k,'post',q,z))
        axis = pod_curvenormal(k,'post',q,z,rev)
        bead(s,'line',base,(.028,.042,.065),21,16)
        pin(s,'steel',base+.023*axis,axis,.03,.019,23,.004)
        pin(s,outboard_id(k),base+.036*axis,axis,.024,.016,24,.006)
        p = base+.043*axis
        bead(s,outboard_id(k),p,(.014,.022,.019),19,10)
        assemble(s,'nacelle-labels',named(k)+' warning chevrons, blast lettering and lamp',parent=nacelle(k))

# Assembly: nacelle_front_details
def nacelle_front_details(root):
    for k in SIDES:
        s = batch()
        rev = k<0
        top = (0.,4.414)
        for w,h,d,mat in ((.273,.158,.003,'line'),(.258,.147,.004,'field'),(.202,.102,.006,'void')):
            cowl_laminate(s,mat,k,rounded(top,w,h,.023),d,rev)
        for x in seq(-.084,.084,8):
            a,b = [bow_face(k,x,z,.009) for z in (4.382,4.448)]
            rod(s,'grille',a,b,.0031,6)
        for sign in SIDES:
            p = (.346*sign,4.141)
            for w,h,d,key in ((.194,.204,.003,'line'),(.179,.186,.005,'plug'),(.168,.176,.007,'void')):
                rim = ellipse(p,w*.5,h*.5,29)
                cowl_laminate(s,key,k,rim,d,rev)
            for a in seq(.0,tau,11)[:-1]:
                u,v = p[0]+.095*cos(a),p[1]+.102*sin(a)
                nail(s,'steel',bow_face(k,u,v,.004),cowl_curvenormal(k,u,v,rev),.0041)
            hinge = .374*sign
            rod(s,'gunmetal',bow_face(k,hinge,4.051,.012),bow_face(k,hinge,4.225,.012),.009,8)
            crown = [(p[0]+sign*.059*cos(a),p[1]+.079*sin(a)) for a in seq(-1.44,1.44,12)]
            cowl_laminate(s,'patch',k,crown,.023,rev!=(sign<0))
            core = Vector(bow_face(k,.359*sign,4.127,.018))
            normal = cowl_curvenormal(k,.359*sign,4.127,rev)
            rod(s,'plug',core,core+.017*normal,.018,13,.002)
            pin(s,'spun',core+.018*normal,normal,.011,.008,14)
            for z in (4.074,4.188):
                pin(s,'steel',bow_face(k,hinge,z,.015),Z,.011,.025,13,.002)
            bead(s,'red',bow_face(k,.349*sign,4.066,.013),(.021,.011,.009),13,7)
        # Rectangular base under the inlet with contrasting fastener runs.
        for u in (.213,-.213):
            cowl_ribbon(s,'line',k,[(u,4.281),(u,4.579)],.005,.003,.039,False,rev)
            for z in seq(4.311,4.557,5):
                v = u*1.082
                countersink(s,'stud',bow_face(k,v,z,.004),cowl_curvenormal(k,v,z,rev),.0054)
        # Centerline inspection plates, individually cut to follow the nose.
        for x,z,w,h,r in ((.046,3.452,.214,.197,.04),(-.071,3.031,.313,.221,.031),
                         (.216,3.032,.178,.221,.029),(-.063,2.688,.273,.21,.022),
                         (-.204,3.452,.212,.196,.032)):
            cowl_ribbon(s,'line',k,rounded((x,z),w,h,r),.004,.003,.025,True,rev)
            for sx in SIDES:
                for sz in SIDES:
                    u,v = x+sx*(w*.5-.023),z+sz*(h*.5-.02)
                    nail(s,'stud',bow_face(k,u,v,.004),cowl_curvenormal(k,u,v,rev),.0047)
        # Short dark slotted vent in the side of the cheek.
        p = (6.151,4.417)
        for w,h,d,mat in ((.206,.086,.002,'line'),(.193,.072,.004,'field'),(.167,.048,.006,'void')):
            pod_laminate(s,mat,k,'bow',rounded(p,w,h,.022),d,rev)
        for sign in SIDES:
            rail = [pod_side(k,'bow',q,p[1]+sign*.026,.011)for q in seq(6.076,6.226,6)]
            tube(s,'patch',rail,.006,6)
        assemble(s,'nacelle-ports',named(k)+' front grilles and covers on compound cowling',parent=nacelle(k))

# Assembly: nacelle_panel_lines
def nacelle_panel_lines(root):
    for k in SIDES:
        s = batch()
        rev = k<0
        # Horizontal seams wrap each of the three differently shaped cases
        # separately so that they fade into the steps at their junctions.
        for section,levels in (
                ('bow',(2.631,2.892,3.373,3.563,4.291,4.579,4.856)),
                ('post',(2.23,2.633,3.563,4.579,4.856,5.482,5.642)),
                ('box',(1.273,2.221))):
            for z in levels:
                rail = [pod_ring(k,section,z,a,.0016) for a in seq(.0,tau,84)[:-1]]
                tube(s,'line',rail,.0028,5,True)
                if z in (2.631,2.633,3.563,4.291,5.482,1.273):
                    for a in seq(.0,tau,68)[:-1]:
                        u = Vector(pod_ring(k,section,z+.014,a,.003))
                        v = Vector(pod_ring(k,section,z+.014,a+.001,.003))
                        w = (v-u).cross(Vector(Z)).normalized()*k
                        nail(s,'stud',u,w,.0045,6)
        # Fairing perimeter joints, vertical doors and latch fasteners.
        for section,path in (
                ('post',[(6.722,3.271),(6.722,4.578)]),
                ('post',[(6.491,3.563),(6.491,4.848)]),
                ('post',[(6.428,4.878),(6.428,5.645)]),
                ('post',[(6.607,5.481),(6.607,5.643)]),
                ('post',[(6.92,5.48),(6.92,5.641)]),
                ('post',[(6.753,2.243),(6.753,2.561)]),
                ('bow',[(5.637,2.63),(5.637,4.29)]),
                ('bow',[(5.686,2.893),(5.686,4.25),(5.739,4.291),(6.301,4.291),
                        (6.322,4.245),(6.322,2.932),(6.281,2.893),(5.685,2.893)]),
                ('bow',[(5.85,4.579),(5.85,5.245)]),
                ('bow',[(6.27,4.593),(6.27,5.19)]),
                ('box',[(5.749,1.277),(5.749,2.204),(5.784,2.224),(6.57,2.224),(6.612,2.177),(6.612,1.276)]),
                ('box',[(6.665,1.279),(6.664,2.164)])):
            pod_ribbon(s,'line',k,section,path,.0054,.0031,.022,False,rev)
            for q,z in fine_arc(path,.065):
                nail(s,'stud',pod_side(k,section,q+.013,z,.004),pod_curvenormal(k,section,q,z,rev),.0036,6)
        for z in (1.47,2.005):
            p = rounded((5.926,z),.267,.253,.053)
            pod_ribbon(s,'line',k,'box',p,.0051,.0032,.019,True,rev)
            for u in SIDES:
                for v in SIDES:
                    x,y = 5.926+.107*u,z+.1*v
                    countersink(s,'stud',pod_side(k,'box',x,y,.004),
                                pod_curvenormal(k,'box',x,y,rev),.0066)
        for region,spots in (
                ('bow',[(6.178,3.011),(6.171,3.371),(6.011,3.303),(6.239,3.786),(6.06,4.226),(6.218,4.304)]),
                ('post',[(6.771,3.474),(6.758,3.991),(6.745,4.334),(6.589,5.426),(6.749,5.352)])):
            for j,(q,z) in enumerate(spots):
                w,h = (.131,.087) if j%3!=2 else (.067,.125)
                pod_laminate(s,'field',k,region,rounded((q,z),w,h,.012),.003,rev)
                pod_ribbon(s,'line',k,region,rounded((q,z),w*.9,h*.86,.009),.004,.0041,.021,True,rev)
                for offset in SIDES:
                    x,y = q+offset*w*.317,z
                    countersink(s,'stud',pod_side(k,region,x,y,.005),
                                pod_curvenormal(k,region,x,y,rev),.0072,True)
                pod_ribbon(s,'stud',k,region,[(q-.021,z),(q+.021,z)],.009,.0058,.017,False,rev)
        # The last ring remains with the pod when the cap rotates.
        c = Vector((k*CENTER,MAST[1],5.684))
        revolve(s,'joint',c,Z,[(.0,.44),(.007,.476),(.018,.474),(.027,.446),(.045,.431),(.05,.383)],65,True)
        torus(s,'gunmetal',c+.021*Vector(Z),Z,.469,.0056,61,7)
        for a in seq(.0,tau,45)[:-1]:
            p = c+Vector((.476*cos(a),.476*sin(a),.01))
            nail(s,'plug',p,(cos(a),sin(a),.0),.0051)
        assemble(s,'nacelle-trim',named(k)+' segmented nacelle lacquer, access doors and fasteners',parent=nacelle(k))

# Assembly: proprotor_hubs
def spinner_skin(k,a,z,offset=.0):
    profile = ((5.746,.476),(5.972,.474),(6.027,.472),(6.185,.464),(6.225,.461),(6.261,.4592),(6.29,.459))
    r = loft(z,profile)+offset
    if z>6.29:
        r = .459*sqrt(max(.0,1.-((z-6.29)/.41)**2))+offset
    return Vector((k*(CENTER+r*cos(a)),MAST[1]+r*sin(a),z))

def hub_ear(s,k,angle):
    # Three shallow fin-shaped attachments on the cap. Their lugs are
    # separate from the large oval openings carrying the blade handles.
    p = Vector(post_at(k,MAST))
    outward = Vector((k*cos(angle),sin(angle),.0))
    along = Vector((-k*sin(angle),cos(angle),.0))
    up = Vector(Z)
    c = p+outward*.442+up*.147
    block(s,'sleeve',c,(.118,.297,.103),.043,.007,(along,Z,outward))
    pin(s,'gunmetal',c+.05*outward,outward,.051,.117,28,.003)
    torus(s,'spun',c+.096*outward,outward,.044,.0045,32,7)
    outline = [(0.,-.186),(-.022,-.15),(-.051,-.041),(-.056,.036),
              (-.032,.145),(-.013,.171),(.009,.175),(.036,.131),
              (.049,.018),(.046,-.045),(.014,-.162)]
    shell = edge_loop(outline,.017)
    rows = []
    for dx,f in ((.059,.225),(.067,.063),(.076,.0),(.089,.0),(.096,.058),(.101,.139)):
        rows.append([c+dx*outward+u*along+v*up for u,v in inset(shell,f)])
    surface(s,'cap',rows,True,k>0)
    cap_ring(s,'cap',rows[0],k>0)
    cap_ring(s,'cap',rows[-1],k<0)
    for q in SIDES:
        pin(s,'plug',c+.022*outward+.122*q*up,outward,.014,.087,11,.002)
    pin(s,'steel',c+.1*outward,outward,.021,.024,20,.002)
    pin(s,'brass',c+.113*outward,outward,.012,.009,6,.002)

def proprotor_hubs(root):
    for k in SIDES:
        s = batch()
        mast = Vector(post_at(k,MAST))
        # Unwrap each third of the dome around its actual oval root cutout,
        # then connect it to the continuous crown. This avoids a painted
        # hole or a flat black disc over the top of the ferrule.
        qmax = pi/3.
        bottom,top = 5.746,6.443
        for i in range(3):
            a = i*tau/3.
            boundary = []
            for u0,v0,u1,v1,n in ((-1.,-1.,1.,-1.,48),(1.,-1.,1.,1.,32),
                                 (1.,1.,-1.,1.,48),(-1.,1.,-1.,-1.,32)):
                boundary.extend([(mix(u0,u1,t),mix(v0,v1,t)) for t in seq(.0,1.,n)[:-1]])
            edges = []
            for u,v in boundary:
                h = atan2(v,u)
                lip = (.632*signpow(cos(h),.84),6.189+.215*signpow(sin(h),.888))
                edges.append(((qmax*u,mix(bottom,top,.5+.5*v)),lip))
            rows = []
            for f in steps(.0,1.,16):
                rows.append([spinner_skin(k,a+mix(u,r,f),mix(v,t,f)) for (u,v),(r,t)in edges])
            surface(s,'cap',rows,True,k<0)
            rim = [[spinner_skin(k,a+r,t,g) for outside,(r,t) in edges]
                    for g in (.0,-.007,-.015,-.042,-.072)]
            surface(s,'carbon',rim,True,k<0)
            tube(s,'sleeve',rim[0],.0037,6,True)
            tube(s,'joint',rim[2],.0072,7,True)
            # A shadowed inner sleeve lies behind the ivory handle.
            socket = [[spinner_skin(k,a+r,t,d) for outside,(r,t) in edges] for d in (-.058,-.136,-.199)]
            surface(s,'boot',socket,True,k<0)
            cap_ring(s,'void',socket[-1],k>0)
            o = Vector((k*cos(a),sin(a),.0))
            revolve(s,'boot',mast,o,[(.145,.13),(.286,.173),(.351,.189),(.375,.192),
                    (.389,.19),(.396,.18)],52,True)
            revolve(s,'cam',mast,o,[(.368,.143),(.382,.159),(.406,.164),
                    (.435,.163),(.469,.157),(.496,.153),(.542,.152),(.592,.151)],51,True)
            torus(s,'spun',mast+.399*o,o,.162,.0039,49,6)
            torus(s,'plug',mast+.52*o,o,.154,.0036,49,6)
            hub_ear(s,k,a+qmax)
            for v in (-.841,.834):
                end = a+v
                for z in (5.823,6.306,6.382):
                    p = spinner_skin(k,end,z,.001)
                    countersink(s,'steel',p,(k*cos(end),sin(end),.0),.0058)
            for j in range(5):
                ang = a+.781+.047*j
                nail(s,'cam',spinner_skin(k,ang,5.839,.0015),(k*cos(ang),sin(ang),.0),.005)
            # Turned skirt with shallow engraving and a row of countersunk
            # screw heads along each of the three cap joints.
            for j in range(8):
                ang = a-.87+.1008*j
                nail(s,'spun',spinner_skin(k,ang,5.808,.0015),(k*cos(ang),sin(ang),.0),.0041)
            for sign in SIDES:
                for j in range(5):
                    ang = a+sign*(.584+.079*j)
                    nail(s,'steel',spinner_skin(k,ang,6.362,.001),(k*cos(ang),sin(ang),.059),.0052)
        crown = []
        for theta in seq(asin(.153/.41),pi*.5-.0081,36):
            r = .459*cos(theta)
            z = 6.29+.41*sin(theta)
            crown.append([(mast.x+k*r*cos(a),mast.y+r*sin(a),z) for a in seq(.0,tau,144)[:-1]])
        surface(s,'cap',crown,True,k<0)
        for j,p in enumerate(crown[-1]):
            poly(s,'cap',[crown[-1][j-1],p,(mast.x,mast.y,HEIGHT)],k<0,True)
        ring = [spinner_skin(k,a,bottom) for a in seq(.0,tau,144)[:-1]]
        cap_ring(s,'carbon',ring,k<0)
        pin(s,'joint',(mast.x,mast.y,5.745),Z,.369,.017,64,.002)
        for z,r in ((5.758,.0038),(6.318,.0048),(6.351,.0034)):
            u = abs((z-6.189)/.215)
            if u>=1.:
                tube(s,'joint',[spinner_skin(k,a,z,.001) for a in seq(.0,tau,131)],r,6,True)
            else:
                cut = .632*(1.-u**(2./.888))**(.84*.5)
                for i in range(3):
                    edge = [spinner_skin(k,i*tau/3.+a,z,.001) for a in seq(cut,tau/3.-cut,25)]
                    tube(s,'joint',edge,r,6)
        assemble(weld(s),'rotor-hub',named(k)+' spinner • three real sockets and folded lugs',mast,proprotor(k))

# Assembly: paired_proprotors
def blade_station(r):
    # The photographed outline narrows beyond a swollen hinge cover.
    # Width, depth, kink, section roll and drop are all visual estimates.
    table = (
        (.502,.386,.313,.0,31.,.0),
        (.528,.426,.322,.0,30.,.0),
        (.555,.588,.313,-.035,29.,.0),
        (.595,.659,.313,-.069,28.,.0),
        (.647,.687,.306,-.076,27.,.0),
        (.739,.691,.299,-.071,26.,.0),
        (.872,.698,.303,-.065,25.,.0),
        (1.017,.701,.323,-.058,24.,.0),
        (1.116,.7,.29,-.056,23.,.0),
        (1.183,.691,.226,-.051,22.,.0),
        (1.258,.676,.167,-.047,21.3,.0),
        (1.355,.664,.149,-.044,20.6,-.002),
        (1.676,.638,.131,-.033,19.1,-.002),
        (2.38,.594,.109,-.019,15.6,-.004),
        (3.096,.542,.09,-.008,12.9,-.005),
        (3.747,.52,.077,-.005,10.8,-.008),
        (4.561,.501,.068,-.003,8.9,-.014),
        (5.206,.492,.061,-.001,7.75,-.024),
        (5.654,.487,.056,.0,7.15,-.04),
        (5.75,.481,.055,.0,7.,-.045),
        (5.787,.463,.048,.0,7.,-.048),
        (5.798,.451,.041,.0,7.,-.05),
        (RADIUS,.445,.036,.0,7.,-.051))
    return [loft(r,table,i) for i in range(1,6)]

def proprotor_point(k,r,t,face,d=.0,record=None):
    width,depth,kink,angle,droop = record if record else blade_station(r)
    # Stronger twist through the root and a shallow angle at the tip
    # reproduce the two contrasting edge profiles in oblique views.
    roll = -radians(angle+2.4+4.1*fade(r,.689,1.268)-1.7*fade(r,3.443,5.79))
    u = width*t*.5
    g = max(.0,1.-t*t)
    f = fade(r,.502,1.24)
    camber = .039*width*f*g
    # Broad stepped root, rolled front edge and a thin trailing edge.
    section = .5*depth*sqrt(g)*(1.-(.172+.251*f)*t)
    swell = .0134*exp(-((r-1.012)/.115)**2)*exp(-((t+.336)/.34)**2)
    v = face*(section+d)+camber+swell
    y = -kink+u*cos(roll)-v*sin(roll)
    h = droop+u*sin(roll)+v*cos(roll)
    # The rounded tip lies inside the same horizontal circle for every
    # blade. The midpoint touches RADIUS, with no square-corner overhang.
    x = r-fade(r,5.554,RADIUS)*(RADIUS-sqrt(RADIUS*RADIUS-y*y))
    return (k*(CENTER+x),MAST[1]+y,MAST[2]+h)

def blade_trim(s,k,face):
    # Metal erosion cap, two fine ID stripes and a root cover.
    radii = span(1.505,[(1.604,7),(2.542,22),(4.617,27),(5.699,27),(5.776,7)])
    rows = []
    for r in radii:
        c = blade_station(r)
        low = 1.-(.216+.046*fade(r,3.81,4.124))*fade(r,1.484,1.678)
        rows.append([proprotor_point(k,r,t,face,.0012*(1.+t),c) for t in steps(-1.,-low,8)])
    surface(s,'tape',rows,flip=k==face)
    for r in (2.746,2.855):
        rows = []
        for v in (r-.008,r+.008):
            rows.append([proprotor_point(k,v,u,face,.00186) for u in steps(-.797,.996,26)])
        surface(s,'cream',rows,flip=k==face)
    for r in (.593,1.171,1.288,1.446):
        rows = [[proprotor_point(k,v,u,face,.0021) for u in steps(-.997,.997,26)] for v in (r-.0026,r+.0026)]
        surface(s,'joint',rows,flip=k==face)
    # Hinge access panels and their small flush tags.
    panels = [
        [(.549,.156),(.812,.156),(.857,.208),(.941,.241),(1.094,.241),(1.174,.157),(1.231,.157),
          (1.231,-.17),(1.169,-.183),(1.092,-.232),(.903,-.232),(.849,-.192),(.548,-.192)],
        [(.855,.431),(1.076,.431),(1.121,.507),(1.098,.592),(.872,.59)]]
    for panel in panels:
        segments = []
        for a,b in strip_rows(panel,.008,.031,True):
            segments.append([proprotor_point(k,r,t,face,.0032) for r,t in (a,b)])
        surface(s,'joint',segments,flip=k!=face)
    for r,t in ((.686,.127),(.791,.126),(.951,.161),(1.02,.162),(1.137,.119),(1.192,.098),(.706,-.124),
                (.827,-.123),(.922,-.161),(1.121,-.126),(1.188,-.113),(.968,.515)):
        c = proprotor_point(k,r,t,face,.0038)
        p = Vector(proprotor_point(k,r+.002,t,face,.0038))-Vector(c)
        q = Vector(proprotor_point(k,r,t+.01,face,.0038))-Vector(c)
        normal = p.cross(q).normalized()*(k*face)
        countersink(s,'steel',c,normal,.0074)
    for f,mat in ((1.17,'cam'),(1.19,'cam'),(1.295,'brass')):
        a,b = (.241,.462) if mat=='cam' else (.292,.447)
        surface(s,mat,[[proprotor_point(k,r,t,face,.0052) for t in seq(a,b,6)]
                       for r in (f-.005,f+.005)],flip=k==face)
    # Only the large lettering visible in photographs is interpreted.
    for points in stencil('TO FOLD',.162,.022,False):
        poly(s,'cream',[proprotor_point(k,1.113-k*face*x,-.524-y/.341,face,.0039) for x,y in points])
    for j in range(3):
        for i in range(4):
            a,b = .932+.06*i,-.694-.046*j
            if j==0 and i==1:
                continue
            w = .034+.004*((j*3+i)%4)
            poly(s,'cam',[proprotor_point(k,r,t,face,.0036) for r,t in (
                (a,b),(a+w,b),(a+w,b+.017),(a,b+.017))],k!=face)
    # Edge seam around the small replaceable tip cover.
    for r in (4.136,5.69):
        rows = [[proprotor_point(k,t,u,face,.0019) for u in steps(-.996,.994,21)]
                for t in (r,r+.0037)]
        surface(s,'sleeve',rows,flip=k==face)
    for i in range(8):
        for j in range(3):
            r = 5.581+i*.02+.002*j
            u = .29+.116*j-.021*i
            a = proprotor_point(k,r,u,face,.0018)
            nail(s,'tape',a,(.0,.131*face,face),.0042,6)

def paired_proprotors(root):
    radii = span(.502,[(.555,6),(.647,6),(.872,9),(1.116,11),(1.258,8),(1.446,7),
                       (2.38,19),(3.747,21),(5.206,30),(5.654,10),(5.75,6),(5.787,5),(RADIUS,5)])
    profiles = [blade_station(r) for r in radii]
    widths = steps(-1.,1.,38)
    widths[len(widths)//2] = .0
    for k in SIDES:
        s = batch()
        for face in SIDES:
            rows = [[proprotor_point(k,r,t,face,record=profile) for t in widths] for r,profile in zip(radii,profiles)]
            split = radii.index(1.258)
            surface(s,'sleeve',rows[:split+1],flip=k==face)
            surface(s,'blade' if face>0 else 'carbon',rows[split:],flip=k==face)
            if face>0:
                for i in (0,-1):
                    edge = rows[i]+[proprotor_point(k,radii[i],u,-1) for u in widths[-2:0:-1]]
                    panel_cap(s,'sleeve',edge,(i==0)==(k<0))
            blade_trim(s,k,face)
        mast = post_at(k,MAST)
        parent = proprotor(k)
        blade = assemble(weld(s),'rotor-blade',named(k)+' blade 1 • root cuff, contoured skin and tip',mast,parent)
        for j in (1,2):
            copy = linked(blade,mast,parent)
            copy.name = named(k)+' blade '+str(j+1)+' • root cuff, contoured skin and tip'
            copy.rotation_mode = 'QUATERNION'
            copy.rotation_quaternion = Quaternion(Vector(Z),tau*j/3.)

# Assembly: main_leaves
def sponson_leaf(k,inside,u,v,relief=.0):
    q0 = 8.536 if inside else mix(8.536,8.368,fade(u,.0,.823))
    q = mix(q0,9.556,v)
    t = mix(.065,.127,u) if inside else mix(.131,chine_t(q,BAY_LIP)-.0049,u)
    return chine(k,q,t,relief)

def main_leaves(root):
    for k in SIDES:
        for inner in (False,True):
            s = batch()
            rails = []
            for depth in (.0,-.015):
                rows = [[sponson_leaf(k,inner,u,v,depth) for v in seq(.0,1.,28)] for u in seq(.0,1.,32)]
                surface(s,'chine' if depth==.0 else 'inner',rows,flip=(k<0)==(depth==.0))
                rails.append(rows)
            for j in (0,-1):
                surface(s,'belly',[[row[j]for row in rows]for rows in rails],flip=(k>0)!=(j==0))
                surface(s,'belly',[rails[0][j],rails[1][j]],flip=(k>0)==(j==0))
            for u in (.073,.925):
                tube(s,'line',[sponson_leaf(k,inner,u,v,.001)for v in seq(.018,.982,31)],.0023,6)
                for v in seq(.06,.94,14):
                    p = sponson_leaf(k,inner,u,v,.002)
                    nail(s,'stud',p,(k*.317,0.,-.793),.0044)
            # Interior face includes two pressed stiffeners and bushings.
            for v in (.094,.876):
                rib = [sponson_leaf(k,inner,u,v,-.017)for u in seq(.052,.962,24)]
                tube(s,'rib',rib,.0081,9)
                for u in (.114,.89):
                    c = sponson_leaf(k,inner,u,v,-.018)
                    pin(s,'steel',c,Y,.01,.041,12,.001)
            if not inner:
                p = Vector(sponson_leaf(k,False,.206,.621,.0))
                axis = Vector((k*.534,.0,-.872)).normalized()
                pin(s,'patch',p,axis,.029,.012,24,.002)
                countersink(s,'steel',p+.0065*axis,axis,.0131,True)
            open_leaf(s,k,inner)

# Assembly: nose_bay
def nose_bay(root):
    covers,front,top = batch(),batch(),batch()
    for k in SIDES:
        lip = [fore(k,u,h) for u,h in nose_opening()]
        upper = [(x,y,1.054)for x,y,h in lip]
        surface(covers,'inner',[lip,upper],flip=k>0)
        tube(covers,'boot',lip,.0046,7)
        for h in (.698,.91,.997):
            rod(covers,'rib',(k*.319,.953,h),(k*.319,2.329,h),.011,11)
        for q in (1.006,1.533,1.904,2.229):
            rod(covers,'rib',(k*.319,q,.651 if q<1.109 else .616),(k*.319,q,1.047),.009,12)
        pin(covers,'rib',(k*.321,NOSE_PIN[1],NOSE_PIN[2]),X,.059,.041,29,.005)
        for q in (1.076,1.437,1.994,2.291):
            h = fore(k,*nose_floor(q,.337))[2]
            pin(covers,'gunmetal',(k*.349,q,h),Y,.01,.069,16)
            # Small covered seat at each end of the transverse track.
            rail = []
            for x in seq(.356,.552,13):
                rail.append((k*x,q,nose_floor(q,x)[1]-.005))
            tube(covers,'patch',rail,.0084,8)
            c = Vector(rail[-1])
            pin(covers,'gunmetal',c,Y,.013,.057,15,.002)
            for side in SIDES:
                pin(covers,'steel',(k*.349,q+side*.039,h),Y,.009,.006,12)
    block(covers,'inner',(0.,1.631,1.069),(.686,1.501,.031),.014,.004)
    for q in (1.018,1.747,2.212):
        block(covers,'rib',(0.,q,1.047),(.669,.036,.016),.006,.003)
    pin(front,'steel',NOSE,X,.038,.217,23,.003)
    hinge_bolt(front,NOSE,X,.051,.139,'gunmetal')
    # Two concentric open jackets and paired external guides stay
    # engaged as the visible length changes. They turn with the fork.
    a,c = Vector((.0,1.178,.342)),Vector(NOSE_PIN)
    up = (c-a).normalized()
    aft = up.cross(Vector(X))
    rod(front,'strut',NOSE,a,.039,24,.003,.046)
    rod(front,'shock',a,a+.371*up,.029,28,.003)
    pin(front,'plug',a,up,.052,.029,21,.002)
    hinge_bolt(top,c,X,.058,.55)
    shell = [(.15,.046),(.153,.05),(.165,.05),(.169,.046),(.297,.048),
             (.311,.052),(.394,.052),(.399,.049),(.399,.035),(.395,.033),
             (.154,.033),(.15,.035),(.15,.046)]
    revolve(top,'strut',a,up,shell,27)
    for u,r in ((.154,.051),(.179,.047),(.358,.052)):
        torus(top,'plug',a+u*up,up,r,.004,29,7)
    link = Vector((.0,1.354,.417))
    lever(front,link,a+.093*up,.025,.039,'gunmetal')
    lever(front,a,link,.024,.031,'strut')
    hinge_bolt(front,link,X,.028,.083,'wheel')
    pin(front,'gunmetal',a+.093*up,X,.038,.147,18,.002)
    for k in SIDES:
        rail = a+Vector((k*.076,.0,.0))+.063*aft
        rod(front,'gunmetal',a+.055*up,rail+.071*up,.019,16,.002)
        hinge_bolt(front,rail+.071*up,X,.019,.037,'gunmetal','steel')
        rod(front,'shock',rail+.074*up,rail+.355*up,.009,16,.001)
        profile = [(.141,.016),(.149,.019),(.372,.019),(.377,.015),
                   (.377,.012),(.141,.012),(.141,.016)]
        revolve(top,'plug',rail,up,profile,18)
        rod(top,'strut',rail+.369*up,c+Vector((k*.086,.0,.0)),.019,16,.002)
        for u in (.158,.181,.339):
            torus(top,'steel',rail+u*up,up,.018,.0023,18,5)
        flexible(front,((k*.045,1.257,.247),(k*.067,1.42,.31),
                        (k*.061,1.351,.414),rail+.071*up),.0073)
        flexible(top,(rail+.271*up+.018*aft,(k*.079,1.343,.601),
                      (k*.096,1.349,.731),(k*.114,1.229,.782)),.0067)
    assemble(top,'nose-sleeve','Forward telescoping sleeve and guide pair',parent=component('nose-pivot'))
    assemble(covers,'nose-bay','Deep forward well • gaskets and hinge sockets')
    assemble(front,'nose-strut','Forward fork and steering links',parent=component(axle_name(0)))

# Assembly: nose_leaves
def nose_leaf_point(k,x,q,offset=.0):
    x += .012*fade(q,1.088,.916)*fade(x,.049,.004)
    x += .009*fade(q,1.489,1.238)*fade(q,1.231,1.238)*fade(x,.053,.004)
    h = nose_floor(q,x)[1]
    return (k*x,q,h+offset)

def nose_leaves(root):
    # The two pairs of narrow doors have different axes to match the
    # compound curvature of the rising chin.
    for k in SIDES:
        # The paired doors sit shallow under the chin when parked. They
        # clear the wheel before the strut rotates, then close together.
        undercarriage('nose-slide-'+outboard_id(k),named(k)+' nose door guides',
                      (k*.543,1.5,.489),X,.0,.389,.588,(-k*.222,.0,.048))
        for q0,q1 in ((.916,1.231),(1.238,2.365)):
            s = batch()
            sheets = []
            xs = seq(.004,.321,9)
            qs = seq(q0,q1,9 if q0<1. else 25)
            points = [[nose_leaf_point(k,x,q) for x in xs] for q in qs]
            for d in (.0,.013):
                rows = [[(x,q,h+d)for x,q,h in row] for row in points]
                surface(s,'belly' if d==.0 else 'inner',rows,flip=(k>0)==(d==.0))
                sheets.append(rows)
            for j in (0,-1):
                surface(s,'patch',[[row[j]for row in rows]for rows in sheets],flip=(k>0)==(j==0))
                surface(s,'patch',[sheets[0][j],sheets[1][j]],flip=(k>0)!=(j==0))
            for x in (.026,.296):
                for q in seq(q0+.032,q1-.032,4 if q0<1. else 13):
                    p = nose_leaf_point(k,x,q,-.0016)
                    nail(s,'stud',p,(.0,-.11,-1.),.0049)
            for f in (.192,.761):
                q = mix(q0,q1,f)
                rail = [nose_leaf_point(k,x,q,.015) for x in seq(.046,.284,14)]
                tube(s,'rib',rail,.0067,8)
            for q in ((1.076,) if q0<1. else (1.437,1.994,2.291)):
                p = nose_leaf_point(k,.311,q,.009)
                pin(s,'spun',p,Y,.008,.061,13,.002)
                # Low return tab beneath each exposed guide rail.
                z = nose_floor(q,.533)[1]-.027+.048
                block(s,'inner',(k*.308,q,(p[2]+z)*.5),(.018,.033,z-p[2]),.004,.002)
                pin(s,'plug',(k*.308,q,z),Y,.007,.039,13,.001)
                for sign in SIDES:
                    pin(s,'spun',(k*.308,q+.022*sign,z),Y,.004,.005,10)
            front_leaf(s,k,q0)

# Assembly: cockpit_fittings
def cockpit_fittings(root):
    # Nonfunctional shapes and index marks only. The stations and switches
    # represent the appearance through the windscreen in public photos.
    edges,pieces = batch(),batch()
    u = Vector((-1.,.0,.0))
    v = Vector((.0,-.16,1.)).normalized()
    n = u.cross(v)
    frame = (u,v,n)
    p = Vector((.0,1.716,1.731))
    for k in SIDES:
        # The plugs and small gauge clusters recessed below the panel.
        for x in (.292,.521,.726):
            pos = p+u*x*k+n*.105-v*.183
            block(edges,'black',pos,(.174,.052,.084),.012,.006,frame)
            for sign in SIDES:
                plug = pos+.042*u*sign+.048*n
                pin(pieces,'plug',plug,n,.016,.013,12,.001)
                pin(pieces,'dial',plug+n*.01,n,.011,.012,9,.001)
                a = plug+n*.013
                b = Vector((k*(-x+.052*sign),1.836,1.413))
                c = Vector((k*(-x-.037*sign),1.576,1.304))
                d = Vector((k*(-x-.014*sign),1.492,1.251))
                tube(pieces,'hose',bezier(a,b,c,d,16),.0068,7)
        framelet = tuple(Vector(t) for t in ((-1.,.0,.0),Z,Y))
        for x in (.421,.687):
            c = Vector((k*x,1.818,1.936-.081*x*x))
            block(edges,'panel',c,(.252,.059,.057),.009,.004,framelet)
            block(pieces,'display',c+Vector((-.022*k,.029,.001)),(.144,.023,.006),.003,.002,framelet)
            for z in (.073,.103):
                pin(pieces,'bakelite',c+Vector((z*k,.032,.001)),Y,.011,.014,11,.002)
        for x in seq(.281,.825,14):
            a = p+u*x*k+n*.093
            for dz in (-.147,.146):
                nail(edges,'plug',a+v*dz,n,.0031)
        # Grips, small trigger bars, rounded thumb pads and lead loops.
        c = Vector((k*.558,2.145,1.552))
        for x in (-.015,.015):
            pin(pieces,'plug',c+Vector((x,.01,-.006)),X,.013,.027,17,.001)
        lever_path = [(k*.556,2.12,1.579),(k*.558,2.086,1.552),
                      (k*.557,2.094,1.509),(k*.549,2.104,1.502)]
        tube(pieces,'plug',lever_path,.0069,8)
        for z in (1.444,1.456,1.469):
            torus(pieces,'boot',(k*.558,2.125,z),(.0,-.28,1.),.025,.0018,23,6)
        torus(pieces,'red',(k*.486,1.866,1.506),Y,.022,.0036,24,7)
        # Canted sections under the windows and the dark internal trim.
        lip = [fore(k,a,h,-.042) for a,h in ((.059,1.902),(.249,1.88),(.402,1.831),
                (.542,1.769),(.689,1.698),(.764,1.663),(.939,1.663))]
        tube(edges,'frit',lip,.018,9)
        for a,b in (((.713,1.754),(.676,2.484)),((.025,1.914),(.025,2.566))):
            rail = [fore(k,mix(a[0],b[0],t),mix(a[1],b[1],t),-.037) for t in seq(.0,1.,31)]
            tube(edges,'panel',rail,.011,9)
        # Framed overhead duct with adjustable outlet faces.
        cross = Vector((k*.529,2.263,2.592))
        block(edges,'black',cross,(.629,.092,.081),.032,.015)
        for dx in (-.172,.084,.231):
            c = cross+Vector((dx*k,.039,-.03))
            a = Vector((k*.037,.854,-.514)).normalized()
            revolve(pieces,'panel',c,a,[(-.021,.047),(.011,.049),(.023,.043),
                    (.025,.037),(.013,.033)],26,True)
            pin(pieces,'dial',c+a*.023,a,.033,.004,19)
            t = a.cross(Vector(X)).normalized()
            for j in range(-2,3):
                b = c+a*.026+t*(j*.011)
                wide = .025 if abs(j)==2 else .032
                rod(pieces,'gunmetal',b-wide*Vector(X),b+wide*Vector(X),.0018,6)
    # A centre-post housing and the narrow control strip over the displays.
    rows = []
    for z in seq(1.956,2.529,24):
        x,y,h = fore(1,.0,z)
        ring = [(a,y+.038+b,h) for a,b in fillet(.038,.026,.012,3)]
        rows.append(ring)
    surface(edges,'panel',rows,True)
    for j in (0,-1):
        poly(edges,'panel',rows[j],j==0)
    block(edges,'panel',(.0,2.283,2.593),(.547,.177,.124),.042,.011)
    block(pieces,'dial',(.0,2.377,2.588),(.287,.023,.084),.012,.006)
    for j,x in enumerate(seq(-.113,.113,7)):
        pin(pieces,'plug',(x,2.392,2.579),Y,.011,.012,12,.001)
        key = 'gold' if j in (2,5) else 'cream'
        block(pieces,key,(x,2.39,2.609),(.014,.003,.002),.001,n=1)
    # Label carriers below the centre cluster and a row of plug covers.
    for x in (-.103,.019):
        center = p+n*.098+u*x-v*.084
        block(edges,'dial',center,(.109,.056,.024),.008,.004,(u,v,n))
        block(pieces,'plug',center+n*.0127,(.089,.033,.006),.003,.002,(u,v,n))
        for i,dx in enumerate((-.026,-.009,.008,.025)):
            base = center+n*.016+u*dx
            pin(pieces,'bakelite',base,n,.006,.007,12)
            pin(pieces,'tan',base+v*.008+n*.001,n,.0026,.003,9)
    for i,h in enumerate((.109,.117,.125)):
        c = p+n*.1+u*.055-v*h
        block(pieces,'tan',c,(.061-.013*i,.002,.006),.0009,.0004,(u,v,n))
    for k in SIDES:
        c = Vector((.207*k-.015,2.208,1.357))
        block(edges,'panel',c,(.101,.143,.072),.014,.006)
        for x in (-.016,.016):
            pin(pieces,'plug',c+Vector((x,.0,.044)),Z,.012,.023,12,.001)
            pin(pieces,'dial',c+Vector((x,.0,.059)),Z,.01,.012,11)
        for y in (-.057,.057):
            block(pieces,'dial',c+Vector((.0,y,.036)),(.067,.009,.009),.002,.001)
            block(pieces,'cream',c+Vector((.0,y,.041)),(.019,.002,.001),.001,n=1)
        for x in (.121,.15,.191,.227):
            c = Vector((k*x,1.841,1.882))
            block(pieces,'tan',c,(.019,.003,.002),.001,n=1)
    assemble(edges,'cockpit-liner','Window surrounds, vents, centre spine and panel covers')
    assemble(pieces,'cockpit-fittings','Display rims, wire loops, grip details and overhead plugs')

# Assembly: flight_deck_interior
def flight_deck_interior(root):
    lining,pan = batch(),batch()
    # The inside opening follows the existing last row of each channel.
    # The cheek lights and overhead panes keep their true sight lines.
    apertures = [inset(path,-.057) for path in fore_windows()]
    uvals = span(.0,[(.251,28),(.284,16),(1.,84)])
    hs = span(.918,[(1.311,41),(2.431,51),(2.577,11),(2.621,11),(2.781,19),(2.89,16)])
    hs += steps(2.89,BROW,14)[1:]
    rim = [(u,hs[0]) for u in uvals]+[(1.,h)for h in hs[1:]]
    rim += [(u,BROW)for u in uvals[-2::-1]]+[(.0,h)for h in hs[-2:0:-1]]
    grid = [(u,h) for u in uvals[1:-1] for h in hs[1:-1]]
    coords,faces = constrained(rim,apertures,grid)
    for k in SIDES:
        pts = [deck_inside(k,u,h) for u,h in coords]
        layer(lining,'panel',pts,faces,k>0)
    # Carry the same sill round the toe boxes. A raised, radiused centre
    # tunnel blanks off the top of the nose bay under the forward pedestal.
    edge = [deck_inside(1,u,.918)[:2] for u in uvals]
    width = edge[-1][0]
    xs = span(.0,[(.346,16),(.364,9),(width,31)])
    qs = span(edge[0][1],[(1.699,23),(2.412,25),(2.643,16),(NECK,14)])
    outer = edge+[(x,NECK)for x in xs[-2::-1]]+[(.0,q)for q in qs[-2:0:-1]]
    coords,faces = constrained(outer,[],[(x,q) for x in xs[1:-1] for q in qs[1:-1]])
    for k in SIDES:
        layer(pan,'strip',[(k*x,q,deck_height(x,q))for x,q in coords],faces,k<0)
    # Aft pressure return tucked behind the existing partition.
    hoop = [deck_inside(k,1.,h) for k in (1,-1) for h in (hs if k>0 else hs[-2::-1])]
    hoop.extend([(x,NECK,.918) for x in [-u for u in xs[-2:0:-1]]+xs[:-1]])
    coords,faces = constrained([(x,h)for x,q,h in hoop],[],[])
    layer(lining,'panel',[(x,NECK,h) for x,h in coords],faces,False,False)
    assemble(weld(lining),'deck-lining','Cockpit • curved bulkhead, window webs and headliner')
    assemble(weld(pan),'cockpit-pan','Cockpit • contoured floor and nose bay cover')

# Assembly: interior_reveals
def interior_reveals(root):
    frame,bolts = batch(),batch()
    for k in SIDES:
        for j,path in enumerate(fore_windows()):
            # The inside step of the retainer follows the original pane
            # opening. Inward-facing rubber, shallow shoulder and screw seat.
            deep = (.043,.046,.052,.054,.054,.053,.05,.0469)
            turn = (.052,.047,.041,.034,-.017,-.034,-.046,-.053)
            if j==2:
                turn = (.044,.037,.029,.022,-.016,-.032,-.046,-.053)
            if j==3:
                turn = (.113,.102,.089,.074,-.013,-.034,-.046,-.053)
            sections = [inset(path,f) for f in turn]
            contours = [[fore(k,u,z,-d) for u,z in line] for d,line in zip(deep,sections)]
            surface(frame,'frit',contours[:4],True,k<0)
            surface(frame,'bakelite',contours[3:6],True,k<0)
            surface(frame,'joint',contours[5:],True,k<0)
            total = .0
            for l,(u,z) in enumerate(inset(path,.003)):
                p = Vector(fore(k,u,z,-.05435))
                if l:
                    total += (p-last).length
                last = p
                if total < (.112 if j<2 else .144):
                    continue
                total = .0
                normal = fore_curvenormal(k,u,z,k>0)
                countersink(bolts,'plug',p,normal,.0035 if j<2 else .0023,True)
        # The inside glazing bars stop at the side seals. An inset frame
        # retains the small rectangular light without blocking the glass.
        cross = []
        for h,d in ((2.09,.01),(2.091,.021),(2.094,.025),(2.098,.027),
                    (2.12,.027),(2.124,.025),(2.127,.021),(2.128,.01)):
            cross.append([fore(k,a,h,-d) for a in seq(.724,.953,43)])
        surface(frame,'black',cross,flip=k>0)
        for z in (2.097,2.121):
            tube(frame,'frit',[fore(k,u,z,-.0273) for u in seq(.724,.953,43)],.0017,7)
        for u in seq(.732,.948,10):
            countersink(bolts,'plug',fore(k,u,2.109,-.0274),fore_curvenormal(k,u,2.109,k>0),.0034,True)
        rows = []
        for width,height,rise in ((.101,.147,.009),(.102,.148,.022),
                                 (.105,.155,.025),(.116,.175,.025),(.123,.19,.019),(.124,.191,.009)):
            arc = rounded((.808,1.995),width,height,.006,5)
            # Sample the long edges too. The reveal curves into the corner.
            traced = [mix(Vector(a),Vector(b),t)for a,b in zip(arc,arc[1:]+arc[:1])
                      for t in seq(.0,1.,12 if (Vector(a)-Vector(b)).length>.04 else 1)[:-1]]
            rows.append([fore(k,u,h,-rise) for u,h in traced])
        surface(frame,'boot',rows[:3],True,k<0)
        surface(frame,'bakelite',rows[2:],True,k<0)
        for u in (.768,.848):
            for h in (1.913,2.077):
                countersink(bolts,'plug',fore(k,u,h,-.0255),fore_curvenormal(k,u,h,k>0),.0034,True)
        sections = []
        for h in seq(1.722,2.101,27):
            sections.append([fore(k,u,h,-d) for u,d in ((.869,.008),(.87,.019),(.871,.024),
                                  (.875,.024),(.876,.019),(.877,.008))])
        surface(frame,'frit',sections,flip=k>0)
        for h in (1.785,1.876,2.068):
            countersink(bolts,'plug',fore(k,.873,h,-.0244),fore_curvenormal(k,.873,h,k>0),.0035,True)
    assemble(frame,'window-retainers','Cockpit • pane reveals, glazing bars and inboard retainers')
    assemble(bolts,'deck-hardware','Cockpit • recessed glazing screws')

# Assembly: flight_deck_floor
def flight_deck_floor(root):
    boots,tread = batch(),batch()
    for k in SIDES:
        # Flared feet take the existing control boots down to their trays.
        # The rounded base is tucked under the metal fastening strip.
        cx = k*.558
        profiles = ((.949,.126,.108,.026),(.954,.128,.111,.027),
                    (.959,.128,.111,.027),(.964,.124,.107,.026),
                    (.966,.118,.101,.043),(.977,.111,.093,.055),
                    (1.013,.102,.091,.066),(1.049,.095,.088,.079),
                    (1.064,.092,.087,.085),(1.071,.086,.086,.085))
        sections = [[(cx+x,2.065+y,h) for x,y in fillet(a,b,r,8)] for h,a,b,r in profiles]
        surface(boots,'gunmetal',sections[:4],True)
        surface(boots,'black',sections[3:],True)
        poly(boots,'boot',sections[-1])
        poly(boots,'black',sections[0],True)
        torus(boots,'boot',(cx,2.065,1.069),Z,.084,.004,42,7)
        for i in SIDES:
            for j in SIDES:
                p = (cx+i*.112,2.065+j*.086,.964)
                pin(tread,'plug',p,Z,.0063,.0067,9,.001)
                countersink(tread,'plug',(p[0],p[1],.9674),Z,.0042,True)
        # The front panels step up around the central tunnel.
        rails = []
        for x in seq(.373,.787,28):
            foot = 1.46+.153*fade(x,.667,.807)
            rails.append([(k*x,foot+.023,.947),(k*x,foot+.016,.963),
                          (k*x,foot-.021,1.05),(k*x,foot-.038,1.066)])
        surface(boots,'panel',rails,flip=k<0)
        tube(boots,'black',[row[1]for row in rails],.007,9)
        for x in (.42,.673):
            # Black rubber bed below a perforated, rounded pedal cap.
            pos = Vector((k*x,1.8373,1.229))
            block(tread,'void',pos,(.129,.134,.0045),.014,.0015,(X,Z,Y))
            holes = [ellipse((i*.029,z),.0077,.0085,14)
                     for i in (-1,0,1)for z in (-.039,-.013,.013,.039)]
            slab(tread,'gunmetal',pos+Vector((.0,.0046,.0)),X,Z,
                 fillet(.063,.064,.013,6),holes,.0061)
            tube(tread,'boot',[(pos.x+u,1.845,pos.z+h)for u,h in
                    fillet(.062,.063,.012,6)],.0029,8,True)
            for i in SIDES:
                for z in (-.034,.034):
                    countersink(tread,'plug',pos+Vector((i*.051,.0078,z)),Y,.003,True)
            # Transverse ribs between the rows and the heel wear plate.
            for z in (-.052,-.026,.0,.026,.052):
                rod(tread,'bakelite',(k*x-.04,1.845,1.229+z),
                    (k*x+.04,1.845,1.229+z),.002,7)
            pad = k*(.437 if x<.55 else .673)
            block(tread,'floor',(pad,1.794,.954),(.127,.273,.008),.018,.0027)
            block(tread,'strip',(pad,1.794,.958),(.112,.252,.004),.014,.0013)
            for q in seq(1.709,1.875,11):
                block(tread,'bakelite',(pad,q,.961),(.101,.006,.0036),.002,.0009,n=2)
            for i in SIDES:
                for u in SIDES:
                    countersink(tread,'plug',(pad+.046*i,1.794+u*.108,.9604),Z,.0036,True)
        # Overlapping step strips along the forward console.
        rail = [(k*.366,q,.964) for q in seq(1.466,2.417,18)]
        tube(tread,'black',rail,.0052,8)
        for q in (1.554,1.932,2.387):
            block(boots,'panel',(k*.357,q,1.021),(.026,.051,.134),.006,.004)
            countersink(tread,'plug',(k*.3703,q,1.018),(k,.0,.0),.0064,True)
    assemble(boots,'pedestal','Cockpit • stick collars, tunnel pads and toe boards')
    assemble(tread,'heel-plates','Cockpit • heel plates, rubber treads and perforated pedal caps')

# Assembly: pedestal_skirt
def pedestal_skirt(root):
    skirt = batch()
    # The display is canted and offset to port. Its plinth broadens into
    # the centred keypad housing and jogs over the step in the floor.
    rows = []
    for q in span(1.724,[(1.832,8),(1.984,11),(2.087,13),(2.409,9),(2.643,19),(2.74,8)]):
        base_z = max(.947,deck_height(.0,q)-.005)
        broad = fade(q,1.947,2.073)
        h = loft(q,((1.724,1.474),(1.827,1.518),(1.977,1.326),
                    (2.032,1.224),(2.083,1.132),(2.74,1.132)))
        # Clip the inclined top at the pressure shelf without passing
        # through the hood or the instruments above it.
        if q<1.977:
            h = min(h,1.368-1.256*(q-1.944))
        left = -.103-.105*broad
        right = .239-.031*broad
        x = .194+.016*broad
        profile = ((-x+.012,base_z),(x-.012,base_z),(x-.003,base_z+.003),
                   (x,base_z+.01),(right,h-.014),(right-.003,h-.005),
                   (right-.011,h), (left+.011,h),(left+.003,h-.005),
                   (left,h-.014),(-x,base_z+.01),(-x+.003,base_z+.003))
        rows.append([(u,q,z) for u,z in profile])
    surface(skirt,'black',rows,True,True)
    poly(skirt,'black',rows[0])
    poly(skirt,'black',rows[-1],True)
    for j in (2,11):
        tube(skirt,'frit',[r[j]for r in rows],.004,9)
    # A louvred end plate is set between the two seat rails.
    p = Vector((.0,2.742,1.023))
    block(skirt,'panel',p,(.34,.107,.008),.008,.0014,(X,Z,Y))
    for x in (-.118,.118):
        for dz in (-.024,-.008,.008,.024):
            block(skirt,'joint',p+Vector((x,.0044,dz)),
                  (.067,.009,.003),.0026,.0004,(X,Z,Y),n=3)
            rod(skirt,'boot',p+Vector((x-.03,.006,dz+.003)),
                p+Vector((x+.03,.006,dz+.003)),.002,8)
    for x in (-.16,-.071,.071,.16):
        for dz in (-.041,.041):
            countersink(skirt,'plug',p+Vector((x,.0041,dz)),Y,.0046,True)
    assemble(skirt,'console-base','Cockpit • centre console base and rear vent plate')

# Assembly: knee_valances
def knee_valances(root):
    tray,loom = batch(),batch()
    for k in SIDES:
        # A rolled lower edge beneath each instrument group. The curved
        # relief above each knee leaves the existing wire loops visible.
        bays = []
        for x in span(.262,[(.326,8),(.721,22),(.831,11)]):
            arch = .037*fade(x,.266,.377)*fade(x,.828,.703)
            h = 1.389+arch
            bays.append([(k*x,q,z) for q,z in ((1.751,1.525),(1.779,1.525),
                       (1.786,1.523),(1.791,1.517),(1.792,1.508),
                       (1.792,h+.018),(1.788,h+.008),(1.781,h+.002),
                       (1.77,h),(1.751,h))])
        surface(tray,'panel',bays,True,k>0)
        poly(tray,'black',bays[0],k<0)
        poly(tray,'black',bays[-1],k>0)
        tube(tray,'boot',[line[7] for line in bays],.0057,10)
        # Dark seat and louvres on the recessed trim below the screens.
        for x in (.414,.622):
            c = Vector((k*x,1.793,1.474))
            orient = (X,Z,Y)
            block(tray,'black',c,(.108,.047,.008),.012,.002,orient)
            block(tray,'void',c+Vector((.0,.004,.0)),(.098,.037,.003),.008,.001,orient)
            for dz in (-.011,-.004,.003,.01):
                rod(tray,'gunmetal',c+Vector((-.045,.006,dz)),
                    c+Vector((.045,.006,dz)),.0015,8)
        for x in (.285,.338,.487,.543,.704,.765,.811):
            countersink(tray,'plug',(k*x,1.7924,1.473),Y,.0048,True)
        # Oval collars sit over the lower entries of the existing leads.
        for x in (.292,.521,.726):
            ring = []
            for q,w,h in ((1.778,.016,.018),(1.792,.016,.018),
                          (1.795,.014,.016),(1.796,.011,.014),
                          (1.795,.0088,.011),(1.782,.0088,.011)):
                z = 1.4354+.8*(q-1.792)
                ring.append([(k*x+u,q,z+v)for u,v in ellipse((.0,.0),w,h,22)])
            surface(tray,'boot',ring,True,True)
        # The side cheek tapers into the end of the dashboard. This is
        # an interior closeout, behind the pair of exposed end fasteners.
        returns = []
        for z,x,q,radius in ((1.399,.818,1.754,.013),(1.417,.83,1.759,.017),
                (1.487,.841,1.768,.021),(1.565,.854,1.74,.018),
                (1.79,.858,1.736,.016),(1.846,.858,1.715,.011)):
            returns.append([(k*(x+u),q+v,z) for u,v in fillet(radius,.064,.009,4)])
        surface(tray,'black',returns,True,k<0)
        poly(tray,'black',returns[0],k>0)
        poly(tray,'black',returns[-1],k<0)
        # Bundled flex and small clips follow the shadow below each visor.
        # The bands are isolated visual accents rather than printed text.
        for line in range(3):
            dz = line*.013
            q = 1.811+.004*line
            path = bezier((k*.316,1.752,1.347+dz),(k*.357,q+.046,1.328+dz),
                          (k*.628,q,1.42+dz),(k*.755,1.751,1.344+dz),31)
            tube(loom,'hose' if line!=1 else 'boot',path,.0058,9)
            for i in (6,15,23):
                v = (path[i+1]-path[i-1]).normalized()
                pin(loom,'wire',path[i],v,.0064,.011,10,.0008)
                if i==6 and line==1:
                    pin(loom,'gold',path[i]+v*.011,v,.0062,.008,9,.0007)
        # Rubber entrances and bent saddle clips around the three lines.
        for x,z,w in ((.326,1.358,.03),(.716,1.374,.055)):
            block(loom,'boot',(k*x,1.768,z),(w,.052,.006),.0035,.0014,(X,Z,Y))
        for x,q,z in ((.348,1.809,1.358),(.674,1.797,1.383)):
            shape = [(1.765,-.026),(q-.007,-.026),(q-.003,-.025),
                     (q,-.02),(q,.02),(q-.003,.025),(q-.007,.026),
                     (1.765,.026),(1.765,.022),(q-.007,.022),
                     (q-.004,.019),(q-.004,-.019),(q-.007,-.022),(1.765,-.022)]
            slab(loom,'wire',(k*x,.0,z),Y,Z,shape,[],.013)
            countersink(loom,'plug',(k*x,q+.0001,z+.01),Y,.0043,True)
    assemble(tray,'underpanel','Cockpit • lower instrument edge, knee trim and recessed louvres')
    assemble(loom,'deck-bindings','Cockpit • short cable looms, retaining lugs and bands')

# Assembly: flight_deck_sills
def flight_deck_sills(root):
    rail,trim = batch(),batch()
    for k in SIDES:
        # Pressed side shelves carry the existing narrow switch consoles.
        # The inboard face flares inwards at the knee. The opposite flange
        # follows the narrowing cheek and terminates below the window.
        web = []
        for q in span(1.849,[(1.929,11),(2.694,19),(2.851,10)]):
            root_x = 1.022-.056*fade(q,1.998,1.849)+.037*fade(q,1.939,2.269)
            toe_x = .873+.021*fade(q,1.979,1.849)-.009*fade(q,2.279,2.661)
            ring = ((toe_x,.931),(toe_x+.018,.92),(root_x-.014,.92),
                    (root_x,.931),(root_x,1.174),(root_x-.012,1.226),
                    (.962,1.274),(.897,1.274),(.867,1.253),(.855,1.232),
                    (toe_x-.002,1.091),(toe_x-.008,.955))
            web.append([(k*x,q,h)for x,h in ring])
        surface(rail,'black',web,True,k>0)
        poly(rail,'panel',web[0],k<0)
        poly(rail,'panel',web[-1],k>0)
        tube(rail,'boot',[row[8]for row in web],.006,8)
        # Interior window ledge with a shallow overhang and a folded
        # return into the lower trim next to each armrest.
        bars = ((1.281,.046),(1.293,.055),(1.325,.062),
                (1.529,.067),(1.554,.071),(1.594,.087),
                (1.618,.099),(1.635,.101),(1.646,.097),
                (1.651,.085),(1.654,.068),(1.655,.046))
        runners = []
        for z,d in bars:
            row = []
            for u in seq(.761,.984,53):
                v = fade(u,.761,.81)*fade(u,.984,.948)
                row.append(fore(k,u,z,-mix(.046,d,v)))
            runners.append(row)
        surface(rail,'panel',runners[:7],flip=k>0)
        surface(rail,'black',runners[6:],flip=k>0)
        for j,r in ((4,.0019),(7,.0036)):
            tube(rail,'frit',runners[j],r,8)
        # Small access plates and a slotted trim panel follow the local
        # curvature. Only visual fasteners are represented.
        for a,b in ((.787,.847),(.861,.919),(.933,.973)):
            railrows = []
            for z in seq(1.329,1.536,17):
                l = .003*fade(abs(z-1.432),.087,.102)
                row = []
                for u in seq(a+l,b-l,19):
                    f = fade(u,.761,.81)*fade(u,.984,.948)
                    d = mix(.046,.062+.005*(z-1.325)/.204,f)
                    row.append(fore(k,u,z,-d-.0026))
                railrows.append(row)
            surface(trim,'bakelite',railrows,flip=k>0)
            edge = railrows[0][:-1]+[r[-1]for r in railrows[:-1]]
            edge += railrows[-1][::-1][:-1]+[r[0]for r in railrows[::-1][:-1]]
            wall = [(x+k*.004,q-.001,z)for x,q,z in edge]
            surface(trim,'frit',[edge,wall],True,k<0)
            tube(trim,'frit',edge,.0018,7,True)
            for i in (1,-2):
                for j in (1,-2):
                    p = Vector(railrows[i][j])
                    normal = fore_curvenormal(k,mix(a,b,.5),p.z,k>0)
                    countersink(trim,'plug',p+normal*.0006,normal,.0037,True)
            if a<.8:
                for j in (4,6,8,10,12):
                    path = []
                    for pt in railrows[j][3:-3]:
                        path.append(Vector(pt)+Vector((-k*.002,.0004,.0)))
                    tube(trim,'joint',path,.0038,8)
        for u in (.799,.844,.892,.939):
            d = mix(.046,.088,fade(u,.761,.81)*fade(u,.984,.948))
            p = Vector(fore(k,u,1.594,-d))
            normal = fore_curvenormal(k,u,1.594,k>0)
            countersink(trim,'plug',p+.001*normal,normal,.0043,True)
    assemble(rail,'cockpit-sills','Cockpit • side pedestals and rolled window ledges')
    assemble(trim,'side-returns','Cockpit • lower access panels and trim')

# Assembly: rear_fittings
def rear_fittings(root):
    trim,seats = batch(),batch()
    # Restrained cabin furnishing for what is visible from the aft ramp.
    # Upholstery, trim and overhead runs are conjectural on this aircraft.
    for k in SIDES:
        for x in (.534,.631,.949):
            block(trim,'inner',(k*x,3.26,1.677),(.049,.114,1.657),.012,.004)
        for x in (.069,.459):
            block(trim,'rib',(k*x,3.227,1.706),(.019,.021,1.622),.004,.002)
        frame = (X,Z,Y)
        block(trim,'liner',(k*.267,3.231,1.978),(.342,.605,.029),.053,.009,frame,5)
        block(trim,'panel',(k*.267,3.248,1.968),(.276,.474,.021),.025,.007,frame)
        block(trim,'canvas',(k*.267,3.263,1.964),(.24,.431,.015),.027,.004,frame)
        for h in (1.047,1.156,1.265):
            block(trim,'strip',(k*.237,3.242,h),(.347,.016,.052),.004,.002)
            for j in range(3):
                block(trim,'gunmetal',(k*.237,3.251,h-.016+j*.015),(.323,.005,.005),.002)
        block(trim,'flat',(k*.109,3.252,1.462),(.117,.036,.141),.007,.003)
        pin(trim,'plug',(k*.098,3.271,1.458),Y,.034,.021,16,.003)
        rod(trim,'steel',(k*.093,3.289,1.457),(k*.18,3.289,1.507),.009,9)
        # Narrow rails and a wire bundle over the upper edge of the backs.
        for x,z,key in ((.879,2.366,'inner'),(.949,2.413,'panel'),(.827,2.527,'rib')):
            rod(trim,key,(k*x,3.397,z),(k*x,12.919,z),.016,11)
        for y in (3.467,4.595,5.947,7.067,8.113,9.25,10.486,11.829,12.756):
            block(trim,'rib',(k*.907,y,2.462),(.193,.051,.188),.022,.009,n=2)
            pin(trim,'plug',(k*.814,y,2.464),X,.018,.037,13)
            for h in (2.382,2.489):
                nail(trim,'steel',(k*.807,y,h),(-k,.0,.0),.0078)
        for j,q in enumerate(seq(4.664,9.807,9)):
            # Sagged canvas, perimeter piping, twin straps and a buckle.
            cushion = []
            for t in seq(-1.,1.,10):
                row = []
                for r in seq(-1.,1.,15):
                    z = 1.197-.0027*(r*r+t*t)
                    z += .0032*cos(10.81*r+.281*j)*(.924-t*t)
                    row.append((k*(.827+.168*t),q+.248*r,z))
                cushion.append(row)
            surface(seats,'olive',cushion,flip=k>0)
            tube(seats,'canvas',cushion[0],.0031,7)
            for dx in (-.171,.171):
                tube(seats,'stitch',[(k*.937,q+dx,z)for z in (1.253,1.491,1.764)],.0018,5)
            fabric = []
            for h in seq(1.24,1.78,13):
                row = []
                for f in seq(-.23,.23,14):
                    x = .936-.0081*(1.-(f/.24)**2)
                    x -= .0027*sin(39.07*f+2.978*h+1.735*j)
                    row.append((k*x,q+f,h))
                fabric.append(row)
            surface(seats,'canvas',fabric,flip=k>0)
            tube(seats,'web',fabric[-1],.006,8)
            t = .037*sin(1.705*j+1.533*k)
            trail = bezier((k*.928,q+.188,1.295),(k*.846,q+.158,1.207),
                           (k*.821,q+.153,1.206),(k*(.791+t),q+.031,1.211),9)
            ribbon = [[p+Vector((d,.0,.0))for d in (-.024,.024)]for p in trail]
            surface(seats,'web',ribbon,flip=k>0)
            block(seats,'gunmetal',trail[-1],(.062,.047,.019),.009,.005,n=2)
            block(seats,'spun',trail[-1]+Vector((.0,.0,.011)),(.047,.028,.012),.005,.002,n=2)
            block(seats,'plug',trail[-1]+Vector((.0,.001,.018)),(.037,.016,.005),.003,n=2)
            # Small clips over the under-seat rail.
            pin(seats,'gunmetal',(k*.682,q-.196,1.121),X,.032,.054,12,.004)
            pin(seats,'spun',(k*.651,q-.196,1.121),X,.017,.012,8,.002)
        # Raised runners and rounded frames at the rear loading opening.
        rail = [(k*.941,q,under(q,.956)[2]+.129)for q in seq(10.604,12.898,28)]
        tube(trim,'gunmetal',rail,.009,9)
        for q in (10.834,11.343,11.891,12.437,12.807):
            zh = max(1.041,under(q,.962)[2]+.191)
            at = Vector((k*.957,q,zh))
            block(trim,'rib',at,(.038,.127,.164),.009,.003,n=3)
            pin(trim,'spun',at-Vector((k*.024,.0,.0)),X,.033,.009,18)
            nail(trim,'plug',at-Vector((k*.032,.0,.0)),(-k,.0,.0),.014)
        for q in (10.691,11.492,12.165):
            h = under(q,.979)[2]+.54
            if h<2.21:
                a = Vector((k*.93,q,h))
                block(trim,'black',a,(.11,.167,.029),.016,.007,(Y,Z,X))
                block(trim,'inner',a-Vector((k*.014,.0,.0)),(.07,.117,.019),.013,.004,(Y,Z,X))
    for q in (3.923,5.395,6.875,8.264,9.614,11.032,12.511):
        block(trim,'rib',(.0,q,2.577),(.386,.216,.066),.021,.009)
        block(trim,'panel',(.0,q,2.539),(.277,.123,.016),.011,.004)
        for d in seq(-.105,.105,8):
            block(trim,'inner',(d,q,2.528),(.011,.101,.011),.003,n=1)
    assemble(trim,'cabin-trim','Rear jambs, ceiling panels and cabin trim')
    assemble(seats,'cabin-textiles','Canvas relief, loose belts and buckles')
# Assembly: ramp_fittings
def ramp_fittings(root):
    # Approximate the two visible supports. Equal offsets from the main
    # hinge keep the moving tubes aligned at every displayed ramp angle.
    # This geometry is conjectural, as the mounts are hidden in the photos.
    ramp = component('door-aft')
    c = Vector((.0,10.502,.651))
    b = Vector((.0,11.89,1.574))
    a = c+(b-c).length*Vector((.0,cos(radians(74.)),sin(radians(74.))))
    v = (b-a).normalized()
    stop = (b-a).length-.081
    upper = joint(group('ramp-upper','Ramp stays • upper pins',a),'hatch',X,ramp['degrees']*.5)
    lower = joint(group('ramp-lower','Ramp stays • lower pins',b,ramp),'hatch',X,-ramp['degrees']*.5)
    chassis,plates,barrels,stays = batch(),batch(),batch(),batch()
    e = Vector(X)
    d = Vector((.0,1.,.523)).normalized()
    n = e.cross(d)
    for k in SIDES:
        high,low = a+.829*k*e,b+.829*k*e
        # Two bushed eyes fit over separate through-pins. The paired
        # cheeks on either side remain with the ramp or cabin bulkhead.
        for p,bracket,eye,axis in ((high,chassis,barrels,v),(low,plates,stays,-v)):
            hinge_bolt(bracket,p,X,.0116,.111,'plug','spun')
            profile = [(-.024,.026),(-.021,.029),(.021,.029),(.024,.026),
                       (.024,.015),(.02,.014),(-.02,.014),(-.024,.015),(-.024,.026)]
            revolve(eye,'gunmetal',p,X,profile,25)
            rod(eye,'gunmetal',p+.021*axis,p+.057*axis,.0147,18,.002)
            for side in SIDES:
                pin(bracket,'spun',p+e*(.038*side),X,.023,.012,21,.002)
                pin(bracket,'inner',p+e*(.044*side),X,.031,.013,25,.003)
        for side in SIDES:
            q = high+e*(.044*side)
            block(chassis,'inner',q-Vector((.0,.024,.0)),(.013,.072,.056),.005,.003)
            q = low+e*(.044*side)
            block(plates,'gunmetal',q-.033*n,(.014,.056,.082),.005,.002,(X,d,n))
            for y in SIDES:
                nail(plates,'steel',low+e*(.051*side)+d*(.057*y)-.053*n,n,.0053)
        block(plates,'inner',low-.066*n,(.136,.156,.024),.011,.003,(X,d,n))
        block(chassis,'rib',high-Vector((-k*.076,.068,.0)),(.316,.025,.12),.009,.004)
        for dz in (-.036,.036):
            nail(chassis,'steel',high+Vector((-k*.065,-.053,dz)),Y,.0063)
        shell = [(.043,.023),(.052,.029),(.081,.029),(.094,.026),
                 (stop-.043,.026),(stop-.039,.031),(stop-.011,.031),(stop,.028),
                 (stop,.019),(stop-.006,.018),(.05,.018),(.043,.019),(.043,.023)]
        revolve(barrels,'gunmetal',high,v,shell,27)
        for f in (.06,.074,stop-.032,stop-.02):
            torus(barrels,'spun',high+f*v,v,.029 if f<.09 else .031,.0018,24,7)
        torus(barrels,'joint',high+(stop-.004)*v,v,.0187,.0014,24,8)
        rod(stays,'shock',low-v*.054,low-stop*v,.0146,23,.002)
        pin(stays,'spun',low-v*.054,v,.019,.022,21,.002)
    assemble(chassis,'ramp-hangers','Inboard brackets and retaining pins')
    assemble(plates,'ramp-castings','Foot plates and retained pins',parent=ramp)
    assemble(barrels,'ramp-barrels','Ramp stays • paired hollow sleeves',parent=upper)
    assemble(stays,'ramp-stays','Ramp stays • polished sliding ends',parent=lower)

# Assembly: enamel_shading
def lacquer_tone(part,x,q,z):
    # Subtle shifts in lacquer hue and value on neighbouring access
    # panels. Shading is independent of light and camera direction.
    r = abs(x)
    a = sin(2.891*x+1.46*q-1.222*z)
    b = sin(1.57*q+3.218*z-.47*x)
    c = sin(8.04*q+1.962*x+1.115*z+.54*a)
    grain = .017*sin(23.56*x+1.93*q+.597*b)*cos(16.71*z-.472*q+.311*a)
    grain += .018*cos(13.58*x-21.37*z+1.881*q)*sin(.688*a+9.12*q)
    shade = 1.017+.028*a+.021*b+.016*c+grain
    green = .0091+.0054*a+.0061*b
    warm = .0064+.0142*sin(1.697*q-2.261*z)+.0068*c
    if part=='nacelle':
        # Darken the protected area at the outlet lip and the seams
        # around the spinner. Keep the intake cowl clean.
        aft = fade(z,2.788,1.216)
        interval = fade(abs(z-2.285),.241,.009)
        shade -= .133*aft*fade(q,6.592,7.268)
        shade -= .035*interval+.043*fade(z,5.367,5.805)
        shade += .026*aft*sin(28.443*q+.477*x+z*.936)
        warm += .018*aft
    elif part in ('forebody','fuselage','tailcone'):
        shade -= .049*fade(z,1.073,.681)
        shade -= .013*fade(abs(q-3.427),.131,.01)
        shade += .019*sin(7.611*z+2.467*q+.437*a)*fade(z,2.87,1.487)
        shade -= .032*fade(q,13.673,16.179)*fade(z,2.974,2.2)
        green += .0089*fade(z,2.83,1.931)
    elif part in ('wing','flap','stabilizer','elevator'):
        shade -= .077*fade(q,7.058-.118*r,7.984-.118*r)*fade(q,11.,7.119)
        shade += .027*sin(r*21.873+.761*q+a)*fade(z,2.76,3.272)
        warm += .007*a
    elif part in ('sponson','ramp','main-door','inner-door'):
        shade -= .067*fade(z,1.291,.528)
        shade -= .045*fade(abs(q-9.58),.229,.029)*fade(z,1.192,.841)
        shade += .023*cos(q*7.63-.703*x)*fade(z,1.825,.912)
        warm += .013*fade(z,1.899,.609)
    elif part=='wing-saddle':
        shade -= .051*fade(r,.751,1.263)*fade(z,3.191,2.761)
        shade += .022*cos(21.169*r)*fade(q,6.924,4.822)
    elif part in ('fin','rudder'):
        shade += .023*cos(3.931*q-2.413*z+a)
        shade -= .028*fade(z,3.026,2.114)
    shade = max(.78,min(shade,1.114))
    return (shade*(1.+warm),shade*(1.+green),shade*(1.-.817*warm))

def enamel_shading(root):
    # Corner-domain tints are applied only to enamel slots. Glass,
    # fittings, lettering and the shared blades retain their own finishes.
    painted = ('forebody','fuselage','tailcone','sponson','ramp','main-door','inner-door',
               'nacelle','wing-saddle','fin','stabilizer','elevator','rudder','wing','flap')
    available = ('skin','patch','field','cowling','chine','lip','belly')
    cache = {}
    for o in scene.objects:
        part = o.get('part')
        if part not in painted or o.type!='MESH':
            continue
        me = o.data
        slots = {}
        for i,mat in enumerate(me.materials):
            key = next((name for name in available if mat==materials[name]),None)
            if key is None:
                continue
            slots[i] = mat.diffuse_color[:3]
            if key not in cache:
                derived = 'rich-'+key
                paint(derived,mat.name+' · toned','ffffff',mat.metallic,mat.roughness)
                new = materials[derived]
                nt = new.node_tree
                layer = nt.nodes.new(type='ShaderNodeVertexColor')
                layer.layer_name = 'Lacquer'
                shader = nt.nodes.get('Principled BSDF')
                nt.links.new(layer.outputs['Color'],shader.inputs['Base Color'])
                cache[key] = new
            me.materials[i] = cache[key]
        if not slots:
            continue
        origin = Vector(DATUM)
        ancestor = o
        while ancestor!=root:
            origin += ancestor.location
            ancestor = ancestor.parent
        tint = [lacquer_tone(part,*(v.co+origin)) for v in me.vertices]
        shades = []
        for face in me.polygons:
            if face.material_index not in slots:
                shades.extend([1.,1.,1.,1.]*len(face.vertices))
                continue
            r,g,b = slots[face.material_index]
            for idx in face.vertices:
                x,y,z = tint[idx]
                shades.extend((r*x,g*y,b*z,1.))
        values = me.color_attributes.new(name='Lacquer',type='BYTE_COLOR',domain='CORNER')
        values.data.foreach_set('color',shades)
        me.update()


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Keep the glossy olive HMX-1 finish and the two white stripes intact.
    # Use a finer-scale composite weave on the articulated proprotors.
    apply_finishes(root, [
        layer("rich-skin skin", "paint", .115, .264, .282, coat=(.688,.119), pitch=1.667),
        layer("rich-patch patch field stud", "paint", .097, .318, .265, coat=(.56,.138), pitch=1.667),
        layer("rich-cowling cowling lip", "paint", .143, .279, .312, coat=(.656,.116), pitch=1.31),
        layer("rich-chine chine", "paint", .111, .301, .274, coat=(.553,.144)),
        layer("rich-belly belly", "paint", .104, .354, .33, coat=(.478,.159)),
        layer("cap cam edge", "paint", .166, .323, .297, coat=(.55,.137)),
        layer("red white blue", "paint", .049, .329, .235, coat=(.524,.149)),
        layer("carbon", "weave", .173, .507, .231, pitch=.073),
        layer("blade", "weave", .21, .434, .189, pitch=.073),
        layer("sleeve", "satin", .312, .543, .359),
        layer("tape", "alloy", .557, .449, .393, pitch=.341),
        layer("glass", "glass", .461, .074, coat=(.709,.056)),
        layer("visor screen", "glass", .382, .103, coat=(.622,.072)),
        layer("clear lens display", "glass", .395, .115, coat=(.49,.067)),
        layer("frit joint line boot hose", "trim", .034, .72),
        layer("bright clad alloy steel plug spun rim", "alloy", .857, .405, .473),
        layer("gunmetal patina", "temper", .716, .541, .593, pitch=.71),
        layer("char", "temper", .354, .813, .667),
        layer("grille", "liner", .509, .76, .675),
        layer("inner rib", "paint", .107, .624, .281, coat=(.204,.294)),
        layer("floor strip", "satin", .192, .893, .59, pitch=.551),
        layer("liner olive canvas", "weave", .028, .948, .564, pitch=.081),
        layer("web stitch", "weave", .034, .859, .512, pitch=.048),
        layer("hide", "satin", .045, .578, .422, coat=(.203,.356), pitch=.16),
        layer("mat black flat dial panel", "trim", .089, .691),
        layer("sidewall", "rubber", .017, .817, .633, colour="272a2d"),
        layer("rubber", "rubber", .013, .771, .822, colour="333437"),
        layer("wheel brass", "alloy", .768, .528, .467),
        layer("strut", "paint", .394, .476, .292, coat=(.26,.188)),
        layer("chrome shock mirror lamp", "chrome", .961, .131),
    ])
