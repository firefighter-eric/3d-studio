"""Grumman F-14D Tomcat • VF-213, BuNo 164602, 2005

Museum exterior in blue and gold. Public views of the parked aircraft inform
this reconstruction. All mechanisms are visual approximations for display.
Stations run from the nose at Y=0 to the tail at LENGTH. Port is positive X.
"""

from math import sin, cos, tan, asin, acos, atan2, sqrt, hypot, pi, tau, radians, degrees, exp, ceil
from mathutils import Vector, Matrix, Quaternion

LENGTH = 19.1008
SPAN = 19.5326
HEIGHT = 4.8768
DATUM = (0, LENGTH/2, 0)
X = (1, 0, 0)
Y = (0, 1, 0)
Z = (0, 0, 1)
SIDES = (-1, 1)

# Landmarks shared by independently drawn skins, frames and detail layers.
FWD = 3.137
BOW = 4.187
AFT = 7.936
BAY0 = 3.488
BAY1 = 5.841
NOSE = 5.065
MAIN = 12.231
TRACK = 2.506
PIVOT = (2.942,11.203,2.327)
SPREAD = SPAN/2
NOZZLE = 1.429
TILT = radians(5.57)

# Half breadth, equator, lower shell, upper shoulder, and cross-section power.
# Local stations are estimated from the three views and the parked photos.
SECTIONS = (
    (.266,.026,1.878,1.851,1.904,1.),(.347,.071,1.883,1.813,1.953,1.),
    (.596,.195,1.903,1.717,2.085,1.),(.964,.343,1.934,1.608,2.257,1.),
    (1.382,.446,1.983,1.529,2.428,1.),(1.776,.538,2.018,1.481,2.546,1.),
    (2.201,.615,2.065,1.446,2.664,.995),(2.397,.657,2.094,1.436,2.706,.991),
    (2.996,.716,2.167,1.431,2.799,.957),(FWD,.725,2.174,1.434,2.839,.946),
    (3.787,.774,2.221,1.443,2.834,.901),(BOW,.781,2.245,1.45,2.846,.873),
    (4.876,.794,2.258,1.466,2.898,.851),(5.931,.799,2.277,1.484,2.978,.835),
    (6.693,.809,2.292,1.502,2.998,.842),(7.616,.833,2.303,1.525,2.989,.884),
    (AFT,.846,2.307,1.541,2.972,.907),(8.451,.871,2.308,1.569,2.93,.906),
    (8.981,.907,2.263,1.581,2.873,.823),(9.823,.942,2.16,1.589,2.779,.81),
    (10.788,1.015,2.088,1.59,2.643,.826),(11.825,1.112,1.971,1.578,2.535,.707),
    (12.465,1.193,1.932,1.589,2.461,.653),(13.514,1.288,1.899,1.609,2.391,.539),
    (14.428,1.342,1.881,1.618,2.311,.517),(15.2,1.268,1.859,1.63,2.273,.485),
    (15.853,1.097,1.84,1.619,2.221,.453),(16.415,.93,1.826,1.614,2.169,.441),
    (16.73,.909,1.824,1.619,2.143,.433),(17.112,.857,1.824,1.612,2.106,.431),
    (17.63,.826,1.813,1.635,2.068,.449),(18.077,.799,1.815,1.685,1.991,.438),
    (18.247,.718,1.823,1.727,1.91,.496),(18.312,.692,1.827,1.819,1.842,.658))

HOOD = (
    (FWD,0.,2.839),(3.172,.096,2.853),(3.312,.224,2.919),
    (3.654,.331,3.087),(4.02,.392,3.271),(BOW,.419,3.348),
    (4.609,.44,3.471),(5.367,.453,3.586),(5.784,.454,3.608),
    (6.131,.454,3.604),(6.802,.449,3.552),(7.375,.434,3.472),
    (AFT,.409,3.367),(8.615,.371,3.231),(9.6,.329,3.027),
    (10.682,.281,2.77),(11.417,.217,2.587),(12.584,0.,2.454))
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
        parent = root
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

def named(k):
    return 'Port' if k>0 else 'Starboard'

def signpow(x,e):
    if abs(x)<1.e-10:
        return 0.
    return abs(x)**e if x>0. else -abs(x)**e

def slice_at(q):
    return tuple(loft(q,SECTIONS,k) for k in (1,2,3,4,5))

def topcut(q):
    return loft(q,HOOD) if FWD<q<12.584 else .0

def boundary(q):
    return loft(q,SECTIONS,4)

def roof(q):
    return loft(q,HOOD,2) if FWD<q<12.584 else boundary(q)

def width(q):
    return loft(q,SECTIONS,1)

def floor_cut(q):
    return width(q)*loft(q,((.266,.423),(2.984,.502),(BAY0,.545),(4.02,.55),
                (5.5,.547),(BAY1,.533),(6.327,.515),(9.,.464),(18.312,.42)))

def belt(q):
    return fade(q,3.221,4.098)*fade(q,8.811,7.946)

def seat_x(q):
    return topcut(q)+.124*belt(q)

def seat_z(q):
    return boundary(q)-.141*belt(q)

def shoulder(q):
    w,c,l,r,e = slice_at(q)
    a = asin(min(.989,(seat_x(q)/w)**(1./e)))
    h = (seat_z(q)-c)/cos(a)**e
    return w,c,l,h,e,a

def flank(k,q,z,dh=0.):
    w,c,l,h,e,a = shoulder(q)
    t = min(1.,abs((z-c)/(h if z>=c else c-l)))
    x = w*(1.-t**(2./e))**(.5*e)
    return (k*(x+dh),q,z)

def shell(k,q,t,dh=.0):
    w,c,l,h,e,a = shoulder(q)
    x = w*signpow(sin(t),e)
    z = c+(h if t<=pi*.5 else c-l)*signpow(cos(t),e)
    return (k*(x+dh*sin(t)),q,z+dh*cos(t))

def deck(q,x,dh=.0):
    w,c,l,h,e,a = shoulder(q)
    u = min(.999999,abs(x/w))
    return (x,q,c+h*(1.-u**(2./e))**(.5*e)+dh)

def floor(q,x,dh=.0):
    w,c,l,h,e = slice_at(q)
    u = min(.999999,abs(x/w))
    return (x,q,c-(c-l)*(1.-u**(2./e))**(.5*e)-dh)

def roof_arc(q,a,dh=.0):
    # The front rises from the pointed antiglare field and rounds into
    # a high bubble. The rear streamlining eases back into the spine.
    x = topcut(q)
    z = boundary(q)
    h = roof(q)-z
    swell = fade(q,FWD,3.805)*fade(q,8.00,10.70)
    bend = .118*swell
    b = a*(1.+bend)
    curve = .813-.28*fade(q,3.491,4.293)+.24*fade(q,8.06,10.111)
    v = cos(a)
    y = mix(v,1.-sin(a)**2,curve*(1.-swell))+.167*swell*(1.-v)*v
    px = sin(b)/sin(.5*pi*(1.+bend))*x
    # The bubble has a fuller shoulder and a slight return above the sill.
    hood = fade(q,4.13,4.954)*fade(q,8.004,6.698)
    px += .064*hood*signpow(sin(2.*a),1.79)
    px += .026*(1.-hood)*swell*fade(abs(a),.51,.909)*sin(2.*a)
    return (px+dh*sin(a),q,z+h*y+dh*v)

def contour(s,key,k,path,w=.007,depth=.003,loop=False):
    # Trace nominal (longitudinal, height) pairs directly on a cheek.
    rails = strip_rows(path,w,.034,loop)
    surface(s,key,[[flank(k,q,z,depth) for q,z in pair] for pair in rails],flip=k<0)

def rivet_line(s,key,rail,r=.0037,n=7):
    tube(s,key,rail,r,n)

def edging(s,key,rail,w,direction,flip=False):
    rows = [[Vector(p),Vector(p)+w*Vector(direction)] for p in rail]
    surface(s,key,rows,flip=flip)

def follow(pts,step=.043,loop=False):
    result = []
    n = len(pts)
    for i in range(n if loop else n-1):
        a = pts[i]
        b = pts[(i+1)%n]
        segs = max(1,ceil(hypot(a[0]-b[0],a[1]-b[1])/step))
        result.extend([tuple(mix(x,y,t/segs) for x,y in zip(a,b)) for t in range(segs)])
    if not loop:
        result.append(pts[-1])
    return result

def hood_rail(k,q,t,dh=.0):
    v = belt(q)
    x = topcut(q)+v*(.124*t-.016*sin(pi*t))
    z = boundary(q)-v*(.141*t-.013*sin(pi*t))
    return (k*(x+.756*dh),q,z+.647*dh)

def canopy_start(a):
    # The windscreen bow leans forward at the crown.
    return 4.111+.165*(1.-cos(a))

def canopy_tail(a):
    return AFT-.094*cos(a)

def join_surface(s):
    # Weld only vertices sampled from the same continuous belt.
    v,f,m,h = s
    verts,keys,ix = [],{},[]
    for pt in v:
        key = tuple(round(c,7) for c in pt)
        if key not in keys:
            keys[key] = len(verts)
            verts.append(pt)
        ix.append(keys[key])
    out,cols,norm = [],[],[]
    for face,c,n in zip(f,m,h):
        ring = []
        for i in face:
            k = ix[i]
            if k not in ring:
                ring.append(k)
        if len(ring)>2:
            out.append(ring)
            cols.append(c)
            norm.append(n)
    return verts,out,cols,norm

def wing_plane(x,q):
    return PIVOT[2]-.019*(abs(x)-PIVOT[0])-.017*(q-PIVOT[1])

def swing_nose(x):
    lead = 10.831+.3685*(x-3.445)
    if x<3.445:
        lead = loft(x,((2.48,10.862),(2.677,10.699),(2.921,10.595),
                       (3.127,10.652),(3.445,10.831)))
    elif x>9.03:
        lead = loft(x,((9.03,12.889),(9.153,12.955),(9.273,13.079),
                (9.358,13.234),(9.451,13.486),(9.703,14.206),(SPREAD,14.385)))
    return lead

def swing_tail(x):
    return loft(x,((2.48,11.429),(2.861,12.181),(3.183,12.933),
             (3.493,13.573),(3.747,13.898),(4.123,14.081),(4.634,14.314),(7.094,14.361),(SPREAD,14.41)))

def sweep_point(k,x,q,up,dh=.0):
    # Rounded leading cap running out to a very thin trailing lip.
    phi = 10.831+.3685*(x-3.445) if x>=3.445 else swing_nose(x)
    t = clamp((q-phi)/(14.373-phi))
    arc = loft(sqrt(t),((0.,.055),(.051,.206),(.129,.452),(.224,.692),
               (.324,.856),(.493,.996),(.573,1.),(.746,.813),(.884,.498),
               (.97,.189),(1.,.078)))
    d = loft(x,((2.48,.109),(3.211,.133),(4.479,.121),(6.74,.089),
               (8.873,.063),(9.287,.055),(SPREAD,.041)))
    weight = 1.-.47*fade(x,9.144,SPREAD)
    z = wing_plane(x,q)+.019*sin(t*pi)
    z += (arc*d*weight+dh)*(1. if up else -1.)
    return (k*x,q,z)

def sweep_line(s,key,k,pts,up=True,w=.009,h=.0025,loop=False):
    rows = [[sweep_point(k,x,q,up,h) for x,q in pair] for pair in strip_rows(pts,w,.044,loop)]
    surface(s,key,rows,flip=(k>0)!=up)

def glove_width(q):
    return loft(q,((6.374,1.653),(6.647,1.721),(7.987,2.23),(9.61,2.864),
                 (10.646,3.233),(11.011,3.294),(11.542,3.219),(11.804,3.045),
                 (12.451,2.634),(12.876,2.298),(13.709,1.059)))

def glove_start(q):
    return loft(q,((6.374,.948),(6.748,.929),(7.021,.655),(10.637,.431),
                (12.453,.311),(13.709,1.024)))

def slot_height(q):
    return loft(q,((10.566,.027),(10.625,.054),(10.715,.091),(10.813,.109),
              (11.017,.133),(11.367,.149),(11.688,.159),(13.709,.163)))

def glove(x,q,up,dh=.0):
    x = abs(x)
    rim = glove_width(q)
    r = min(1.,x/rim)
    # Thin, rolled leading bead, opening out into the sweep slot.
    leading = .316*fade(q,6.434,6.801)*fade(q,10.649,10.31)
    a = clamp((rim-x)/max(.0001,leading))
    t = sqrt(max(.0,1.-(1.-a)**2)) if leading>.0001 else 1.
    on = fade(q,6.374,7.271)
    t = mix(1.,t,on*fade(q,10.71,10.288))
    base = loft(q,((6.374,2.502),(7.301,2.607),(8.859,2.677),(9.832,2.714),
                (11.322,2.701),(12.436,2.633),(13.709,2.52)))
    edge = loft(q,((6.374,2.523),(8.495,2.426),(10.674,2.355),(13.709,2.316)))
    top = base-.147*on*r**4+.043*on*sin(r*pi)
    top -= .128*fade(x,1.739,.9)*fade(q,7.658,6.374)
    roll = on*fade(q,10.389,8.826)*fade(r,.647,.95)
    top += .091*roll
    bottom = loft(q,((6.374,2.361),(7.285,2.164),(8.957,1.978),
                  (10.417,1.916),(11.681,1.944),(12.593,2.022),(13.709,2.09)))
    bottom += .098*r*r-.113*on*fade(x,1.872,1.185)+.067*roll
    # Clear the hollow forward intake. Its white roof is outside
    # the gasket, leaving the dark inner ramps visible head on.
    if q<9.731:
        u = clamp((q-6.394)/2.739)
        edge_x = mix(1.703,1.943,u)
        rail = mix(.954,.908,u)
        rz = mix(2.355+.141*clamp((x-rail)/(edge_x-rail)),2.431,u)
        # Hold the clearance over the throat crown at station 9.438.
        # Taper the relief within its .469 m half-width, keeping the
        # inboard seam and the start of the truck well unchanged.
        relief = .089*fade(abs(x-1.425),.469,.227)
        wt = fade(x,edge_x+.098,edge_x-.042)*fade(q,9.731,9.169+relief)
        bottom = mix(bottom,max(bottom,rz+.017),wt)
        # Taper only the lower return of the inboard lip where it rides
        # over the tilted roof. Keep the crown and the rolled edge intact.
        lip = fade(abs(x-1.143),.235,0.)*fade(q,6.512,6.374)
        bottom = min(top-mix(.013,.0076,lip),bottom)
    bottom = mix(bottom,max(bottom,wing_plane(x,q)-.192),
                 fade(x,1.906,2.688)*fade(q,6.866,8.671))
    if q>10.258:
        wt = fade(q,10.258,10.578)
        cap = wing_plane(x,q)
        clearance = slot_height(q)
        top = mix(top,max(top,cap+.18),wt)
        bottom = min(bottom,cap-.181)
        # A round end near the wing knuckle, with enough room for the
        # first few degrees of the wing's travel under the two lips.
        blend = fade(q,10.327,10.512)*fade(x,2.919,3.303)
        top = mix(top,cap+clearance+.028,blend)
        bottom = mix(bottom,cap-clearance-.033,blend)
    if q>8.711 and x<1.756:
        # Blend the glove into the shrinking dorsal spine while retaining
        # clearance above the inboard corner of the folded wing.
        base_z = deck(q,min(x,.859*width(q)))[2]-.014
        rise = fade(x,glove_start(q),1.753)
        joins = mix(base_z,top,rise)
        if q>10.458:
            low = wing_plane(x,q)+.178-.364*fade(x,1.164,.913)
            joins = max(joins,low)
        top = mix(top,joins,fade(q,8.711,10.38))
    if up:
        return mix(edge,top,t)+dh
    return mix(edge,bottom,t)-dh

def glove_pt(k,x,q,up=True,h=.0):
    return (k*x,q,glove(x,q,up,h))

def glove_trace(s,key,k,pts,up=True,w=.008,h=.004,loop=False):
    rows = [[glove_pt(k,x,q,up,h) for x,q in pair] for pair in strip_rows(pts,w,.036,loop)]
    surface(s,key,rows,flip=(k>0)!=up)

def truck_opening():
    return [(1.985,10.092),(2.452,10.13),(2.702,10.337),(2.906,10.637),
            (2.898,11.424),(2.744,11.608),(2.574,11.752),(2.443,12.343),
            (2.024,12.342),(1.903,11.626),(1.896,10.494)]

def oval_pair(theta,power):
    # Normalized rounded quadrant, denser where the corners roll over.
    c,d = cos(theta),sin(theta)
    t = (abs(c)**power+abs(d)**power)**(1./power)
    return (.5+.5*c/t,.5+.5*d/t)

def mouth(k,u,v):
    x = .954+.75*u+.154*(1.-v)
    q = mix(8.94-.023*u,6.287+.122*u,v)
    z = 1.282+1.072*v+.122*u+.019*u*v
    return (x*k,q,z)

def pod_size(q):
    # Corner radius and depth widen behind the intake, then settle into
    # a circular fairing immediately ahead of each heat-darkened collar.
    table = ((9.133,1.432,.523,1.188,2.431,7.8),
          (9.401,1.448,.556,1.137,2.398,5.6),
          (10.224,1.449,.626,1.068,2.441,3.51),
          (11.254,1.432,.664,.984,2.493,2.789),
          (12.416,1.417,.731,.912,2.516,2.508),
          (13.987,1.421,.752,.867,2.417,2.266),
          (14.774,1.469,.761,.873,2.389,2.115),
          (15.727,1.482,.743,.896,2.319,2.051),
          (16.393,1.459,.701,.924,2.3,2.024),
          (16.912,NOZZLE,.666,.947,2.279,2.),
          (17.059,NOZZLE,.653,.958,2.264,2.))
    return tuple(loft(q,table,i) for i in (1,2,3,4,5))

def cap_z(x,q,z):
    # Leave a physical gallery between the body and rotating heel.
    start = loft(q,((10.32,2.373),(11.4,1.923),(12.68,1.206),
                 (14.203,1.246),(14.654,1.616),(15.446,2.417)))
    f = fade(q,10.008,10.437)*fade(q,15.664,15.278)*fade(x,start-.34,start)
    wall = wing_plane(x,q)-.221
    dz = z-wall
    return mix(z,.5*(wall+z-sqrt(dz*dz+.0086)),f)

def pod_at(k,q,a,dh=0.):
    c,r,b,t,p = pod_size(q)
    u,v = oval_pair(a,p)
    x = c+(u-.5)*2*r
    z = cap_z(x,q,mix(b,t,v))
    return (k*(x+dh*cos(a)),q,z+dh*sin(a))

def pod_point(k,q,z,dh=.0):
    c,r,b,t,p = pod_size(q)
    s = clamp(abs(2.*(z-b)/(t-b)-1.))
    x = c+r*(1.-s**p)**(1./p)
    return (k*(x+dh),q,z)

def vent_pt(k,u,v,f,offset=.0):
    a = mouth(1,u,v)
    x = 1.432+1.046*(u-.5)
    q = 9.133
    z = 1.188+1.243*v
    return (k*(mix(a[0],x,f)+offset),mix(a[1],q,f),mix(a[2],z,f))

def pod_line(s,key,k,pts,w=.008,h=.003,closed=False):
    pairs = strip_rows(pts,w,.039,closed)
    surface(s,key,[[pod_point(k,q,z,h) for q,z in p] for p in pairs],flip=k<0)

def collar(q):
    return loft(q,((17.053,.654),(17.162,.646),(17.36,.631),(17.557,.618),
              (17.746,.611),(17.928,.602),(18.329,.569)))

def exhaust_stations(stations):
    # Sample both lips of the sleeve, the four circumferential bands and
    # the transition to the lapped petals in each of the mating parts.
    steps = [16.912,17.044,17.051,17.063,17.089,17.107,17.368,17.474,
             17.513,17.536,17.549,17.564,17.583,17.604,18.299,18.309]
    for y in (17.081,17.269,17.421,17.526):
        steps.extend(y+d for d in (-.021,-.011,-.006,.0,.006,.011,.021))
    for y in (17.107,17.474):
        steps.extend(y+d for d in (-.029,-.013,.013,.029))
    return sorted(set(stations+[v for v in steps if stations[0]<v<stations[-1]
                                and all(abs(v-q)>.0003 for q in stations)]))

def exhaust_seat(q,d):
    # In a plane normal to the pipe axis, d measures lateral offset from
    # the top of the nozzle (or height above its axis on the side cheeks).
    # The retained cover follows the collar, then the crowns of the petals.
    c = collar(q)
    arc = pi/6.
    a = asin(abs(d)/c)
    sector = abs((a+.5*arc)%arc-.5*arc)
    u = .5-sector/arc
    sleeve = piece(q,[(y,collar(y)+h) for y,h in (
              (17.051,.001),(17.063,.003),(17.089,.002),
              (17.368,.0),(17.513,.003),(17.536,.0))])
    # Allow for the axial seams, screw heads and the ring crowns. The
    # offset at either edge of each ring eases the return into the skin.
    sleeve = max(sleeve,c+.005*fade(abs(sector-.063),.075,.022))
    for y,r in ((17.081,.0039),(17.269,.0054),(17.421,.0031),(17.526,.0043)):
        sleeve = max(sleeve,c+(.003+r)*fade(abs(q-y),.021,.006))
    for y in (17.107,17.474):
        boss = fade(abs(q-y),.029,.013)*fade(abs(sector-.11),.06,.026)
        sleeve = max(sleeve,c+.005*boss)
    t = (q-17.509)/.798
    blade = c-.011*(2*u)**2+.004*fade(t,.024,.953)*cos(tau*u)
    blade += .0031*fade(t,.18,.26)*fade(abs(u),.337,.417)
    radius = .0023+mix(sleeve,blade,fade(q,17.536,17.604))
    return sqrt(radius*radius-d*d)

def can(k,q,a,r):
    return (NOZZLE*k+r*cos(a),q,1.611+r*sin(a))

def fin_fore(z):
    if z<2.59:
        return loft(z,((2.128,15.031),(2.361,15.071),(2.536,15.283),(2.59,15.364)))
    if z<4.781:
        return 15.364+1.143*(z-2.59)
    return loft(z,((4.781,17.868313),(4.813,17.913),(4.842,17.965),
                  (4.867,18.063),(HEIGHT,18.157)))

def fin_ridge(z):
    # Moving seam and its raked hinge are parallel in elevation.
    return 17.414+.522*(z-2.305)

def fin_trail(z):
    if z<4.655:
        return 18.281+.308*(z-2.302)
    return piece(z,((4.655,19.005724),(4.674,19.008),(4.691,19.051),
             (4.724,19.077),(4.811,19.073),(4.846,19.057),(4.868,19.02),(HEIGHT,18.972)))

def fin_x(z):
    return 1.419+tan(TILT)*(z-2.313)

def fin_pt(k,q,z,side=1,dh=0.):
    a,b = fin_fore(z),fin_trail(z)
    t = clamp((q-a)/(b-a))
    thick = loft(sqrt(t),((.0,.092),(.043,.212),(.11,.452),(.21,.696),
            (.32,.861),(.483,.99),(.61,.987),(.741,.834),(.858,.601),(.972,.259),(1.,.124)))
    radius = loft(z,((2.128,.157),(2.36,.125),(2.577,.096),(3.21,.079),
            (4.28,.052),(4.538,.047),(4.648,.054),(4.706,.063),
            (4.794,.063),(4.865,.0465),(HEIGHT,.032)))
    width = thick*radius
    width = mix(width,radius*(.868+.132*sin(pi*t)),fade(z,4.532,4.761)*fade(t,.0,.179))
    return (k*(fin_x(z)+side*(width+dh)),q,z)

def fin_edge(s,key,k,side,points,w=.006,h=.003,loop=False):
    rows = [[fin_pt(k,q,z,side,h) for q,z in pair] for pair in strip_rows(points,w,.04,loop)]
    surface(s,key,rows,flip=k!=side)

def tail_lead(x):
    if x<=4.598:
        return 14.932+1.269*(x-2.322)
    return loft(x,((4.598,17.820244),(4.747,18.002),(4.839,18.135),
            (4.9,18.278),(4.917,18.371),(4.919,18.428)))

def tail_end(x):
    return piece(x,((2.322,18.639),(3.691,18.944),(4.292,19.082),(4.376,19.095),
                  (4.419,19.085),(4.454,19.061),(4.865,18.613),
                  (4.902,18.553),(4.919,18.482)))

def tail_pt(k,x,q,up,dh=.0):
    a = 14.932+1.269*(x-2.322)
    b = 18.639+.22*(x-2.322)
    t = clamp((q-a)/(b-a))
    thick = loft(sqrt(t),((.0,.073),(.039,.171),(.093,.324),(.238,.722),
            (.345,.884),(.512,1.),(.677,.932),(.817,.683),(.913,.403),(1.,.077)))
    depth = loft(x,((2.322,.118),(2.972,.095),(4.417,.048),(4.919,.029)))
    z = 1.734-.049*(x-2.32)-.016*(q-16.441)
    z += (thick*depth+dh)*(1. if up else -1.)
    return (k*x,q,z)

def star_xy(x,y,r):
    return [(x+r*sin(i*pi/5)*(.389 if i%2 else 1.),
             y+r*cos(i*pi/5)*(.389 if i%2 else 1.)) for i in range(10)]

def hoop_xy(x,y,w,h,segments=24):
    return [(x+w*cos(a),y+h*sin(a)) for a in seq(0.,tau,segments)[:-1]]

def polygon_cells(points,step):
    # Resolve a filled silhouette into short convex strips before mapping
    # onto curved skin. Quantities in the original drawing plane.
    return [pts for key,pts in paint_bands([(True,points)],step)]

def crest_map(k,x,y,h):
    return fin_pt(k,17.892-.00612*x,3.946-.00611*y,1,h)

def plaque(x,y,w,h):
    return [(x+u*w*.5,y+v*h*.5) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]

def enamel(figures,unit=.036):
    # Resolve overlaps once in 2D. Further subdivide the strips across
    # their short dimension so the edges follow compound curvature.
    mm = [(key,[(x*1000,y*1000) for x,y in path]) for key,path in figures]
    cells = []
    for key,p in paint_bands(mm,unit*1000):
        if len(p)==3:
            if p[0][1]==p[1][1]:
                p.append(p[-1])
            else:
                p.insert(0,p[0])
        a,b,c,d = p
        n = max(1,ceil((c[1]-a[1])/(1000*unit)))
        left = [(mix(a[0],d[0],f)*.001,mix(a[1],d[1],f)*.001) for f in seq(0.,1.,n)]
        right = [(mix(b[0],c[0],f)*.001,mix(b[1],c[1],f)*.001) for f in seq(0.,1.,n)]
        for j in range(n):
            strip = [left[j]]
            if right[j]!=left[j]:
                strip.append(right[j])
            strip.append(right[j+1])
            if left[j+1]!=right[j+1]:
                strip.append(left[j+1])
            if len(strip)>=3:
                cells.append((key,strip))
    return cells

def stars_bars(r,step):
    return enamel([('navy',plaque(.0,.029*r,3.75*r,.711*r)),
        ('white',plaque(.0,.029*r,3.575*r,.521*r)),
        ('stripe',plaque(.0,.029*r,3.575*r,.169*r)),
        ('navy',hoop_xy(.0,.0,r,r,88)),
        ('white',star_xy(.0,.0,.903*r))],step)

def flank_code(s,key,k,text,q,z,w,h,slant=.0,d=.006):
    for p in stencil(text,w,h,False,slant,.027):
        poly(s,key,[flank(k,q+k*x,z+y+.019*k*x,d) for x,y in p])

def flank_patch(s,key,k,p,d=.004):
    for color,path in enamel([(key,p)],.03):
        poly(s,color,[flank(k,x,y,d) for x,y in path],k<0)

def flank_stud(s,key,k,q,z,r,notch=False):
    p = Vector(flank(k,q,z,.0021))
    u = Vector(flank(k,q+.01,z,.0021))-p
    v = Vector(flank(k,q,z+.01,.0021))-p
    countersink(s,key,p,k*u.cross(v),r,notch)

def dorsal_skin(k,x,q,d=.0):
    z = deck(q,x)[2]
    if 6.374<=q<=13.709 and glove_start(q)<=x<=glove_width(q):
        z = max(glove(x,q,True),z)
    return (k*x,q,z+d)

def upper_line(s,k,key,path,w=.0067,d=.003,loop=False):
    rows = [[dorsal_skin(k,x,q,d) for x,q in pair] for pair in strip_rows(path,w,.029,loop)]
    surface(s,key,rows,flip=k<0)

# Assembly: coatings
def coatings(root):
    # VF-213's light retro finish, with a narrow gold pinstripe. Colour
    # boundaries are geometry so there are no projection seams or decals.
    palette = [
        ('paint','Light gull grey · satin finish','BEBFB9',.101,.388),
        ('light','Lower shell · off white','C9CAC4',.121,.464),
        ('fresh','Fresher paint','C9C9C5',.122,.485),
        ('patch','Weathered panels','ADAEA9',.102,.52),
        ('edge','Leading cap · aged polyurethane','B7B9B5',.215,.371),
        ('cone','Radome · warm light enamel','C7C4B8',.068,.385),
        ('bag','Wing seals · flexible grey','898A87',.082,.619),
        ('drain','Subdued lines','858989',.212,.561),
        ('caulk','Insulated panel seams','A09F9C',.165,.573),
        ('blue','VF-213 · blue','115BAE',.083,.391),
        ('navy','National insignia · dark blue','101D38',.128,.352),
        ('golden','Chrome yellow outline','EDAF4A',.182,.312),
        ('white','Insignia white','F3F2EB',.079,.416),
        ('stripe','Insignia red','AD222B',.131,.379),
        ('ink','Codes and squadron graphic','161B20',.083,.429),
        ('sapphire','Blue optical coating','1D596A',.465,.155),
        ('mirror','Smoke sphere · polished','14191D',.703,.09),
        ('walk','Non-slip strips','4F5557',.091,.748),
        ('phosphor','Slime light strips','DCD595',.204,.378),
        ('band','Titanium leading strips','9F9F99',.417,.388),
        ('seal','Smoke · caulked joints','373C40',.102,.638),
        ('joint','Black seam','171B1D',.173,.598),
        ('void','Aperture lining','06090D',.025,.82),
        ('boot','Recesses · neoprene','292C32',.075,.634),
        ('petal','Satin nickel · petals','9C9990',.858,.286),
        ('petal-warm','Annealed nickel · petals','968D84',.801,.332),
        ('liner','Dull ceramic','75716A',.367,.631),
        ('tile','Oil-browned interior','69625F',.417,.597),
        ('tint','Overlaps · slate','686568',.621,.427),
        ('dark-ring','Nozzle collar · graphite','3B383C',.557,.394),
        ('stage','Sealant · gunmetal','43484F',.188,.528),
        ('graphite','Graphite fillet · brake','393D42',.176,.431),
        ('mesh','Acoustic liner','2B3037',.469,.583),
        ('tip','Tip light inserts','24262A',.47,.3),
        ('steel','Stainless fasteners','9A9896',.8,.41),
        ('alloy','Polished aluminium','C4C8CB',.827,.241),
        ('spun','Gunmetal collars','747D86',.827,.288),
        ('char','Carbonised edge','343437',.368,.639),
        ('oxide','Muted nickel · heat stain','71665E',.582,.493),
        ('gold','Straw tint','99816A',.598,.501),
        ('iron','Violet tint','5A5657',.608,.483),
        ('pipe','Near black · exhaust recess','161615',.274,.673),
        ('cream','Stencil edges','9A9EA2',.07,.589),
        ('chalk','Stencil · pale grey','BCC0BC',.064,.576),
        ('ivory','Ground stencils','DEE1D9',.073,.461),
        ('red','Rescue arrows','A7383A',.08,.51),
        ('yellow','Safety bands','DFAC4C',.133,.533),
        ('amber','Heated plates','A97F5E',.65,.426),
        ('window','Frame · tinted seal','69717B',.233,.392),
        ('frit','Darkened laminated perimeter','20252D',.295,.31),
        ('metalrim','Retainer rings','8B8B83',.618,.326),
        ('rubber','Carbon tyre','151719',.01,.689),
        ('sidewall','Sidewall lettering','292C2C',.023,.62),
        ('grooves','Tread valleys','0F0F10',.019,.75),
        ('hub','Satin white · cast hubs','D5D5D0',.21,.441),
        ('plug','Castings · grime','716E67',.448,.522),
        ('wheel','Rim barrel','989995',.471,.437),
        ('strut','Pearl enamel · gear castings','E1E1DC',.16,.435),
        ('hatch','Gear doors · off-white','D3D0C8',.174,.5),
        ('lining','Wheel wells · putty','AEADA6',.21,.556),
        ('lightmetal','Brushed alloy','C0BEB6',.45,.456),
        ('shock','Polished oleo','DEE1E1',.95,.121),
        ('brass','Compression fittings','AB9366',.672,.363),
        ('hose','Jacketed hydraulic lines','222427',.12,.49),
        ('wire','Cable loom · aged ivory','BAB6A3',.179,.54),
        ('black','Fastener oxide','212222',.586,.445),
        ('cabin','Trim · instrument grey','3A4048',.13,.547),
        ('mat','Glareshield','25282D',.123,.667),
        ('screen','Recessed instrument glass','101D21',.262,.21),
        ('canvas','Seat canvas','61614F',.01,.843),
        ('webbing','Grey-green webbing','919182',.104,.726),
        ('harness','Ochre stitching','A48D5E',.111,.668),
        ('cushion','Headrest cushion','42473D',.035,.755)]
    for key,title,color,metal,rough in palette:
        paint(key,title,color,metal,rough)
    paint('glass','Bubble · smoked acrylic','45667D',.314,.109,.284)
    paint('glass2','Central windshield · green filter','366376',.267,.125,.432)
    paint('lens','Clear optical lens','ABB6BF',.224,.105,.384)
    paint('lamp','Reflector facets','F7F2E8',.526,.177,1.,.447)
    paint('green','Starboard wingtip','188661',.084,.178,1.,.35)
    paint('ruby','Port wingtip','AD1D17',.097,.193,1.,.36)
    paint('beacon','Tail marker','E7DDD0',.176,.134,1.,.225)

# Assembly: central_shell
def central_shell(root):
    # Sectional shell, leaving open holes for the wheel bay and crew deck.
    body = batch()
    parts = batch()
    segments = ((.347,8),(.836,17),(1.49,23),(2.176,27),(FWD,27),
              (3.172,6),(3.296,9),(BAY0,10),(4.043,16),(4.572,14),
              (BAY1,39),(6.725,24),(AFT,32),(8.529,16),(9.096,16),
              (10.684,42),(11.625,22),(12.584,27),(14.702,44),
              (16.73,42),(17.11,12),(17.63,17),(18.077,16),
              (18.247,9),(18.312,7))
    for k in SIDES:
        a = .266
        for b,n in segments:
            band,under = [],[]
            for q in seq(a,b,n):
                w,c,l,h,e,t0 = shoulder(q)
                lateral = floor_cut(q)
                t1 = pi-asin((lateral/w)**(1./e))
                row = []
                for t in seq(t0,t1,69):
                    v = signpow(sin(t),e)
                    z = c+(h if t<=pi*.5 else c-l)*signpow(cos(t),e)
                    row.append((k*w*v,q,z))
                band.append(row)
                if a<BAY0 or a>=BAY1:
                    under.append([(k*x,q,c-(c-l)*(1.-abs(x/w)**(2./e))**(.5*e))
                                   for x in seq(lateral,.0,22)])
            coat = 'cone' if a<2.176 else 'paint'
            surface(body,coat,band,flip=k<0)
            if under:
                surface(body,coat,under,flip=k<0)
            a = b
    assemble(join_surface(body),'fuselage','Gull grey centre shell · open crew deck and nose bay')
    # Fine probe with separate bare and anodized sleeves, and the fine
    # sealing torus behind the cone. The tip defines the nose station.
    revolve(parts,'steel',(0.,0.,1.878),Y,[(0.,.004),(.009,.0045),(.086,.0075),
            (.18,.0127),(.208,.0156),(.223,.017),(.228,.017)],40,True)
    revolve(parts,'spun',(0.,0.,1.878),Y,[(.222,.014),(.224,.02),(.244,.026),
            (.268,.029),(.294,.039),(.333,.055)],48,True)
    torus(parts,'steel',(0.,.279,1.878),Y,.034,.0031,44)
    for q,key,r in ((2.175,'caulk',.0033),(2.183,'drain',.0021)):
        pts = [shell(1,q,t,.001) for t in seq(0.,pi,92)]
        pts.extend([shell(-1,q,t,.001) for t in seq(pi,.0,92)[1:-1]])
        tube(parts,key,pts,r,7,True)
    poly(parts,'pipe',[(x,18.309,z) for x,z in
         ((-.69,1.818),(-.69,1.844),(.69,1.844),(.69,1.818))])
    assemble(parts,'radome-trim','Nose probe · ogive base and fine joint')

# Assembly: spine
def spine(root):
    # Fixed streamlining behind the hinged hood. The narrow arched channel
    # continues aft between the upper engine fairings.
    s = batch()
    rows = []
    for t in span(0.,((.22,23),(.68,35),(.96,23),(1.,8))):
        row = []
        for a in seq(-pi*.5,pi*.5,60):
            q = mix(canopy_tail(a)+.004,12.584,t)
            row.append(roof_arc(q,a))
        rows.append(row)
    surface(s,'paint',rows)
    for k in SIDES:
        base = [hood_rail(k,AFT+.004,t) for t in seq(0.,1.,8)]
        rows = []
        for q in seq(AFT+.004,8.811,24):
            rows.append([hood_rail(k,q,t) for t in seq(0.,1.,8)])
        surface(s,'paint',rows,flip=k<0)
    # Blue teardrop, narrowing behind the canopy.
    for k in SIDES:
        rows = []
        for f in seq(.0,1.,44):
            row = []
            for a in seq(.0,pi*.5,33):
                q = mix(canopy_tail(a)+.005,9.139-.721*sin(a)**2,f)
                row.append(roof_arc(q,k*a,.0034))
            rows.append(row)
        surface(s,'blue',rows,flip=k<0)
        strip = []
        for f in seq(.0,1.,19):
            strip.append([hood_rail(k,mix(AFT+.005,8.418-.117*t,f),t,.0034)
                          for t in seq(.0,1.,9)])
        surface(s,'blue',strip,flip=k<0)
        tube(s,'golden',[r[-1] for r in strip],.0044,7)
    # Offset trim lining the inner edge of the rear bulkhead.
    ring = [hood_rail(-1,AFT+.005,t,-.003) for t in seq(1.,.0,8)]
    ring.extend([roof_arc(canopy_tail(a)+.005,a) for a in seq(-pi*.5,pi*.5,60)])
    ring.extend([hood_rail(1,AFT+.005,t,-.003) for t in seq(.0,1.,8)])
    tube(s,'joint',ring,.008,9)
    center = (0.,AFT+.014,2.804)
    for a,b in zip(ring,ring[1:]):
        poly(s,'mat',[a,b,center],True)
    for q,h in ((8.139,.199),(10.742,.114),(11.282,.225)):
        z = roof(q)
        curve = [(-.074,.0),(-.011,h),(.072,h),(.077,.016),(.087,-.017)]
        pts = [(-.014,q+r,z+t) for r,t in curve]
        extrude(s,'paint',pts,(.028,.0,.0))
        pin(s,'patch',(0.,q,z-.009),Z,.067,.021,24,.005)
    assemble(join_surface(s),'spine','Arched rear spine and blade fairings')

# Assembly: windshield
def windshield(root):
    s = batch()
    g = batch()
    # Framed centre windshield with two separate rounded triangular quarter lights.
    for k in SIDES:
        for a0,a1,start,key in ((.0,.418,3.268,'glass2'),(.608,pi*.5,3.322,'glass')):
            glass,head,base = [],[],[]
            for t in seq(.0,1.,32):
                panes,spandrel,bow = [],[],[]
                for a in seq(a0,a1,18 if a0==.0 else 28):
                    w = (a-a0)/(a1-a0)
                    q = start+.058*w**4
                    b = canopy_start(a)-.033-.197*w**2.06
                    if a0>.0:
                        q = start+.072*(1.-w)+.233*(1.-w)**2.18
                        b = canopy_start(a)-.046
                    panes.append(roof_arc(mix(q,b,t),k*a))
                    spandrel.append(roof_arc(mix(FWD,q,t),k*a,.002*t))
                    bow.append(roof_arc(mix(b,canopy_start(a)-.004,t),k*a,.005))
                glass.append(panes)
                head.append(spandrel)
                base.append(bow)
            surface(g,key,glass,flip=k<0)
            surface(s,'blue',head,flip=k<0)
            surface(s,'blue',base,flip=k<0)
            rail = [Vector(p) for p in glass[0]]
            tube(s,'frit',rail,.011,9)
            tube(s,'frit',[row[-1] for row in glass],.0076,9)
            if a0>.0:
                tube(s,'frit',[row[0] for row in glass],.0078,9)
            rail = [Vector(p) for p in glass[-1]]
            tube(s,'frit',rail,.013,9)
        # Canted windshield mullion and the dark trim inside the bow.
        path = []
        for f in seq(.0,1.,39):
            path.append([roof_arc(mix(FWD,canopy_start(a)-.004,f),k*a,.0023*f)
                             for a in seq(.418,.608,9)])
        surface(s,'blue',path,flip=k<0)
        rail = [roof_arc(q,k*.517,-.022) for q in seq(3.339,canopy_start(.455)-.028,30)]
        tube(s,'mat',rail,.018)
        pts = [roof_arc(canopy_start(a)-.026,k*a,-.008) for a in seq(.0,pi*.5,47)]
        tube(s,'mat',pts,.024,12)
        pts = [roof_arc(canopy_start(a)-.015,k*a,.004) for a in seq(.0,pi*.5,47)]
        tube(s,'blue',pts,.011,12)
        frame = []
        for f in seq(.0,1.,45):
            frame.append([hood_rail(k,mix(3.221,4.272+.038*t,f),t,.001*f) for t in seq(.0,1.,9)])
        surface(s,'blue',frame,flip=k<0)
        tube(s,'golden',[row[-1] for row in frame if row[-1][1]>4.117],.007,8)
        tube(s,'frit',frame[-1],.006,10)
    assemble(join_surface(s),'windshield-frame','Fixed windshield · bowed pillars and blue sides')
    assemble(join_surface(g),'windscreen','Laminated centre pane and quarter lights')

# Assembly: bubble_hood
def mirror(s,q,a):
    # Three small polished mirrors on each bow face the corresponding seat.
    p = Vector(roof_arc(q,a,-.053))
    u = Vector((cos(a),.0,-sin(a)))
    v = Vector((-sin(a),.161,-cos(a)))
    w = u.cross(v)
    block(s,'black',p,(.115,.053,.021),.011,.003,(u,v,w))
    block(s,'alloy',p+.011*w,(.104,.045,.004),.008,.001,(u,v,w))

def bubble_hood(root):
    g,s = batch(),batch()
    # Continuous smoke-tinted hood, including edge thicknesses and the
    # internal arch separating the pilot and rear crew member.
    arcs = seq(-pi*.5,pi*.5,78)
    for band in (0,1):
        rows = []
        for t in seq(.0,1.,54):
            row = []
            for a in arcs:
                q0 = canopy_start(a)+.062 if not band else 5.853
                q1 = 5.795 if not band else canopy_tail(a)-.045
                row.append(roof_arc(mix(q0,q1,t),a))
            rows.append(row)
        surface(g,'glass',rows)
        for ring in (rows[0],rows[-1]):
            tube(s,'frit',ring,.0095,10)
        for i in (0,-1):
            ring = [row[i] for row in rows]
            tube(s,'frit',ring,.011,10)
    for ring in range(3):
        rows = []
        for t in seq(.0,1.,7):
            rail = []
            for a in arcs:
                q = canopy_start(a)+.012+.05*t
                if ring==1:
                    q = 5.795+.058*t
                if ring==2:
                    q = canopy_tail(a)-.045+.033*t
                rail.append(roof_arc(q,a,.004))
            rows.append(rail)
        surface(s,'blue',rows)
        for index in (0,-1):
            pts = [Vector(p) for p in rows[index]]
            tube(s,'blue',pts,.0056,10)
        if ring!=2:
            ribbon = [[roof_arc((canopy_start(a)+.039 if not ring else 5.824)+j,a,-.025)
                 for a in arcs] for j in (-.031,.031)]
            bow = [mix(Vector(a),Vector(b),.5) for a,b in zip(*ribbon)]
            tube(s,'mat',bow,.029,14)
            # An angled shoe carries the arch into each narrow upper rail.
            for k,j in ((-1,0),(1,-1)):
                p = bow[j]
                inward = Vector((-k,.0,.0))
                a = p+Vector((k*.013,.009,-.022))
                block(s,'mat',a,(.058,.064,.072),.012,.008)
                pin(s,'graphite',a+inward*.028,X,.021,.018,17,.002)
                pin(s,'spun',a+inward*.038,X,.009,.009,6,.0011)
                countersink(s,'steel',a+inward*.0428,inward,.0061,True)
                nail(s,'metalrim',a+Vector((.0,.0324,.004)),Y,.0054)
            for a in (-.674,.0,.674):
                q = canopy_start(a)+.083 if not ring else 5.852
                mirror(s,q,a)
    for k in SIDES:
        sill = []
        for t in seq(.0,1.,104):
            sill.append([hood_rail(k,mix(4.297+.041*v,AFT-.022,t),v*.924) for v in seq(.0,1.,11)])
        surface(s,'blue',sill,flip=k<0)
        tube(s,'golden',[row[-1] for row in sill],.0062)
        inner = [[(x-k*.044,q,z+.005) for x,q,z in row] for row in sill]
        surface(s,'cabin',inner,flip=k>0)
        for j in (0,-1):
            surface(s,'mat',[sill[j],inner[j]],flip=(j==0)==(k>0))
            surface(s,'mat',[[a[j],b[j]] for a,b in zip(sill,inner)],flip=(j==0)==(k<0))
        # Fasteners, internal hooks and lower gaskets.
        for i in range(41):
            q = 4.386+i*.0872
            p = Vector(hood_rail(k,q,.866,.0018))
            nail(s,'navy',p,(k,.0,.71),.0045,8)
            if i%4==0:
                center = Vector(hood_rail(k,q,.746))
                pin(s,'mat',center-Vector((k*.053,.0,.0)),X,.011,.017,12)
                pin(s,'steel',center-Vector((k*.066,.0,.0)),X,.0079,.005,6)
        tube(s,'frit',[hood_rail(k,q,.873,-.02) for q in seq(4.368,AFT-.043,58)],.014,10)
        # Hinged hooks, grab handles and lines beneath the two rails.
        for q0,q1 in ((4.367,4.912),(5.151,5.637),(5.984,6.329),(6.525,7.086)):
            arm = []
            for t in seq(0.,1.,24):
                q = mix(q0,q1,t)
                r = fade(t,0.,.138)*fade(t,1.,.862)
                x = topcut(q)-.011-.062*r
                z = boundary(q)-.027+.015*r
                arm.append((k*x,q,z))
            tube(s,'graphite',arm,.012,9)
            for p in (arm[0],arm[-1]):
                pin(s,'mat',p,X,.023,.052,18,.006)
                pin(s,'metalrim',p,X,.012,.061,6)
        for j in range(9):
            q = 4.512+j*.388
            x = seat_x(q)-.088
            z = seat_z(q)+.048
            edge = [(q-.024,z+.025),(q+.018,z+.025),(q+.034,z-.016),
                    (q+.019,z-.025),(q-.024,z-.017)]
            extrude(s,'mat',[(k*x,y,b) for y,b in edge],(k*.024,.0,.0))
            pin(s,'spun',(k*x,q,z),X,.01,.034,14)
        rail = [Vector(hood_rail(k,q,.441,-.056)) for q in seq(4.35,7.796,67)]
        tube(s,'graphite',rail,.008,8)
    for a,b in ((4.272,5.703),(5.964,7.346)):
        seam = [roof_arc(q,.0,.0018) for q in seq(a,b,49)]
        tube(s,'graphite',seam,.0024,6)
    axis = (0.,AFT,3.391)
    lid = assemble(s,'hood-frame','Hinged tandem hood · rails, frames, mirror set',axis)
    joint(lid,'canopy',X,-23.65)
    assemble(g,'bubble','Smoke acrylic · continuous compound curvature',axis,lid)

# Assembly: antiflare
def antiflare(root):
    s = batch()
    for k in SIDES:
        face,path = [],[]
        for q in span(.276,((.453,9),(1.22,27),(2.418,41),(FWD,29),(3.22,7),(3.913,33),(4.122,12))):
            a = shoulder(q)[5]
            b = loft(q,((.276,.32),(.444,.451),(.85,.56),(1.35,.65),(1.813,.711),
                         (2.41,.742),(3.061,.766),(3.67,.764),(4.122,.717)))
            b = max(a+.002,b)
            row = [shell(k,q,t,.0046) for t in seq(a,b,22)]
            face.append(row)
            path.append(row[-1])
        surface(s,'blue',face,flip=k<0)
        tube(s,'golden',path,.0064,8)
        # A slightly dulled seal interrupts the bright blue at the radome.
        rail = [shell(k,2.176,t,.0052) for t in seq(0.,.742,28)]
        tube(s,'navy',rail,.0021,8)
    assemble(join_surface(s),'flash','Blue antiglare field · fine yellow keyline')

# Assembly: glove_shells
def glove_surface(s,k):
    qs = span(6.374,((6.584,16),(6.782,9),(7.31,18),(9.891,61),
                      (10.566,27),(11.347,23),(12.585,41),(13.709,35)))
    tops = []
    bottom = []
    for q in qs:
        edge = glove_width(q)
        inside = glove_start(q)
        mid = mix(inside,edge,.891)
        axis = span(inside,((mid,56),(mix(inside,edge,.978),12),(edge,9)))
        tops.append([glove_pt(k,x,q,True) for x in axis])
        bottom.extend([(x,q) for x in axis[1:-1]])
    surface(s,'paint',tops,flip=k<0)
    ring = [(glove_start(q),q) for q in qs]
    ring.extend([(x,qs[-1]) for x in seq(glove_start(qs[-1]),glove_width(qs[-1]),6)[1:-1]])
    ring.extend([(glove_width(q),q) for q in qs[::-1]])
    # Match every point of the leading return to its underside.
    front = [(k*x,q) for x,q,z in tops[0]]
    ring.extend(front[-2:0:-1])
    hole = follow(truck_opening(),.029,True)
    uv,tris = constrained(ring,[hole],[(x,q) for x,q in bottom if qs[0]<q<qs[-1]])
    # Restore the original stations after triangulation rounds the UVs.
    stations = {tuple(Vector(p)):p for p in front}
    uv = [stations.get(tuple(p),p) for p in uv]
    layer(s,'paint',[glove_pt(k,x,q,False) for x,q in uv],tris,k>0)
    inner = [[glove_pt(k,glove_start(q),q,up) for q in qs] for up in (True,False)]
    # The inner return faces the fuselage, opposite the outboard rim.
    surface(s,'paint',inner,flip=k<0)
    high = []
    for j in (0,-1):
        row = tops[j]
        lower = [glove_pt(k,x*k,q,False) for x,q,z in row]
        # The flat forward face looks out towards the nose, along -Y.
        surface(s,'edge',[row,lower],flip=k>0,smooth=j!=0)
    rim = []
    for q in qs:
        if q>10.566:
            break
        x = glove_width(q)
        rim.append([glove_pt(k,x,q,up) for up in (True,False)])
    surface(s,'edge',rim,flip=k<0)
    # The raised plates stop short of the rotating wing. The dark well
    # behind the lips is modelled separately to preserve the thin opening.
    gap = [q for q in qs if q>=10.566]
    for up in (True,False):
        sign = 1 if up else -1
        rows = []
        for q in gap:
            x = glove_width(q)
            top = glove_pt(k,x,q,up)
            z = wing_plane(x,q)+sign*slot_height(q)
            if up:
                z = min(z,top[2]-.019)
            rows.append([top,(k*(x-.015),q,mix(top[2],z,.321)),(k*(x-.027),q,z)])
        surface(s,'patch',rows,flip=(k>0)==up)
        strip = []
        for row,q in zip(rows,gap):
            edge = abs(row[-1][0])
            line = [row[-1]]
            for x in seq(edge,max(.913,edge-1.482),24)[1:]:
                z = wing_plane(x,q)+sign*(slot_height(q)+.002)
                if up:
                    z = min(z,glove(x,q,True)-.019)
                line.append((k*x,q,z))
            strip.append(line)
        surface(s,'bag' if up else 'patch',strip,flip=(k<0)==up)
        tube(s,'drain',[row[2] for row in rows],.006,9)
        tube(s,'edge',[row[0] for row in rows],.0075,10)
    # Overlapping grey shims project over the flexible gasket. The lower
    # edge follows the progressively thinner root of the moving wing.
    bars = []
    for q in seq(11.351,13.652,67):
        edge = glove_width(q)
        top = glove(edge,q,True)
        run = .098+.091*fade(q,11.82,12.98)
        h = loft(q,((11.351,.159),(11.941,.166),(12.399,.161),
                     (12.877,.145),(13.218,.121),(13.498,.09),(13.652,.068)))
        row = []
        for t in (.0,.16,.78,.929,1.):
            x = edge+(.734-.26*fade(q,12.545,13.653))*run*t
            y = q+run*t*.651
            bottom = wing_plane(x,y)+h
            z = mix(top+.003,bottom,t)+.022*sin(pi*t)
            row.append((k*x,y,z))
        bars.append(row)
    surface(s,'edge',bars,flip=k<0)
    tube(s,'caulk',[r[-1] for r in bars],.0056,8)
    for row in bars[1::4]:
        tube(s,'drain',row,.0029,7)
        nail(s,'steel',Vector(row[1])+Vector(Z)*.002,Z,.007)
    wall = []
    for q in gap:
        x = min(1.066,glove_width(q)-.091)
        z = wing_plane(x,q)
        wall.append([(k*x,q,z-.163),(k*x,q,min(z+.163,glove(x,q,True)-.019))])
    surface(s,'mesh',wall,flip=k>0)
    # Upper and lower seals align at the leading lip.
    board = [[glove_pt(k,x,10.554,up,-.014) for x in seq(1.032,3.188,54)]
              for up in (False,True)]
    surface(s,'graphite',board,flip=k>0)

def glove_shells(root):
    for k in SIDES:
        s = batch()
        glove_surface(s,k)
        assemble(join_surface(s),'glove',named(k)+' glove · sweep slots and undercarriage aperture')

# Assembly: variable_geometry
def wing_shell(s,k):
    xs = span(2.48,((2.921,11),(3.445,12),(3.747,11),(4.123,14),(4.634,12),(8.873,84),
               (9.03,6),(9.153,8),(9.273,7),(9.358,6),(9.451,6),(9.703,10),(SPREAD,5)))
    levels = {}
    for up in (True,False):
        rows = []
        for x in xs:
            a = swing_nose(x)
            b = swing_tail(x)
            p = [sweep_point(k,x,q,up) for q in steps(a,b,81)]
            rows.append(p)
        surface(s,'paint' if up else 'light',rows,flip=(k>0)==up)
        levels[up] = rows
    for j in (0,-1):
        a,b = (levels[up][j] for up in (True,False))
        surface(s,'edge',[a,b],flip=(k<0)==(j==0))
        rail = [[levels[up][n][j] for up in (True,False)] for n in range(len(xs))]
        surface(s,'edge',rail,flip=(k<0)==(j==0))

def variable_geometry(root):
    for k in SIDES:
        s = batch()
        wing_shell(s,k)
        c = (k*PIVOT[0],PIVOT[1],PIVOT[2])
        name = named(k)
        part = 'swing-port' if k>0 else 'swing-starboard'
        o = assemble(s,part,name+' swing wing · rounded leading cap',c)
        joint(o,'sweep',(.019*k,.017,1.),55.*k)

# Assembly: inflatable_seals
def bag_width(q):
    return loft(q,((11.291,3.093),(11.753,3.346),(12.555,3.683),(13.373,3.931),
          (14.024,4.024),(14.264,3.88),(14.652,3.17),(15.301,2.181),(15.436,1.954)))

def bag_inner(q):
    return loft(q,((11.291,2.982),(11.758,2.695),(12.39,2.507),
        (12.795,1.914),(13.885,1.432),(15.02,1.776),(15.436,1.864)))

def airbag(k,q,t):
    # A shallow arc marks the exposed flexible cushion at the heel.
    x = mix(bag_inner(q),bag_width(q),t)
    # The inboard end rises under the thinning heel, but clears the
    # moving lower skin throughout the full sweep.
    cushion = .064*fade(x,3.014,1.568)*fade(q,12.354,13.623)
    cushion += .019*fade(q,13.766,15.21)
    z = wing_plane(x,q)-.134-.014*(1.-sin(t*pi))-.006*fade(t,.847,1.)+cushion
    z -= fade(t,.0,.113)*fade(t,1.,.871)*.014*(.5+.5*cos(25.2*(q-.074*x)))
    return (k*x,q,z)

def inflatable_seals(root):
    s = batch()
    for k in SIDES:
        rows = []
        for q in span(11.291,((12.555,31),(14.024,52),(14.264,12),(15.436,37))):
            row = []
            for t in seq(.0,1.,41):
                p = airbag(k,q,t)
                row.append(p)
            x,y,z = row[-1]
            row.extend([(x-.012*k,y,z-.034),(x-.042*k,y,z-.052)])
            for t in seq(.981,.0,22):
                x = mix(bag_inner(q),bag_width(q),t)
                z = wing_plane(x,q)-.221-.168*(1.-t)**2
                row.append((x*k,q,z))
            rows.append(row)
        surface(s,'bag',rows,True,k<0)
        poly(s,'bag',rows[0],k>0)
        poly(s,'bag',rows[-1],k<0)
        for v in (.754,.928):
            path = [airbag(k,q,v) for q in seq(11.432,15.317,91)]
            tube(s,'drain',path,.009,8)
        seam = [airbag(k,13.512+.189*t,t) for t in seq(.317,.973,31)]
        tube(s,'drain',seam,.005,7)
    assemble(s,'wing-seals','Pleated grey heel gasket · both shoulders')

# Assembly: intakes
def throat(s,k):
    angles = seq(.0,tau,112)[:-1]
    lip = []
    dock = []
    wall = []
    for a in angles:
        u,v = oval_pair(a,16.2 if sin(a)<0 else 25.2)
        x,q,z = mouth(k,u,v)
        lip.append(Vector((x,q,z)))
        end = Vector(pod_at(k,9.133,a))
        dock.append(end)
        wall.append(Vector((1.425*k+.469*k*cos(a),9.438,1.742+.482*sin(a))))
    rows = []
    for f in steps(0.,1.,25):
        rows.append([mix(a,b,f) for a,b in zip(lip,dock)])
    surface(s,'paint',rows,True,k>0)
    # Rolled mouth built on the canted local section, with dark return.
    frame = []
    for delta,offset in ((0.,.0),(.011,-.001),(.021,.0),(.027,.005),(.031,.021)):
        rail = []
        for a in angles:
            u,v = oval_pair(a,16.2 if sin(a)<0. else 25.2)
            x,y,z = mouth(k,mix(u,.5,2.34*delta),mix(v,.5,1.62*delta))
            rail.append(Vector((x,y+offset,z)))
        frame.append(rail)
    surface(s,'metalrim',frame[:3],True,k<0)
    surface(s,'edge',frame[2:],True,k<0)
    throat_rows = [frame[-1]]
    for f in (.047,.181,.335,.483,.819,1.):
        throat_rows.append([mix(x,y,f) for x,y in zip(frame[-1],wall)])
    surface(s,'mesh',throat_rows[:3],True,k<0)
    surface(s,'void',throat_rows[2:],True,k<0)
    poly(s,'void',wall,k<0)
    for u in (.176,.496,.824):
        a = Vector(mouth(k,u,.961))
        b = Vector((k*(1.106+u*.675),7.63,2.127+.051*u))
        tube(s,'graphite',[a+Vector((.0,.042,.0)),b],.01,8)
    # Shadowed panel and support ribs near the mouth, no internal engine.
    for f in (.139,.263):
        line = []
        for u in seq(.094,.924,25):
            x,q,z = mouth(k,u,.955)
            a = Vector((x,q+.071,z-.017))
            b = Vector((k*(1.033+.75*u),9.21,1.997+.087*u))
            c = mix(a,b,f)
            line.append([c,c-Vector((0.,-.061,.026))])
        surface(s,'graphite',line,flip=k>0)
    for i in (0,1):
        upr = []
        for j in range(31):
            v = .04+.91*j/30
            u = .006+.989*i
            x,q,z = mouth(k,u,v)
            p = Vector((x,q,z))
            r = Vector(vent_pt(k,u,v,.043))
            upr.append([p,r])
        surface(s,'edge',upr,flip=(k>0)!=(i==1))

def intakes(root):
    s = batch()
    for k in SIDES:
        throat(s,k)
    assemble(s,'intakes','Twin inclined apertures · rolled lips and dark ramps')

# Assembly: engine_fairings
def ventral_fin(s,k):
    shape = [(13.835,.938),(14.244,.484),(14.321,.461),
             (16.654,.886),(16.727,.941),(16.742,1.053),(14.006,1.053)]
    def side(y,z,h):
        return Vector((k*(1.442+h+.067*(.889-z)),y,z))
    rows = []
    for h,w in ((-.041,.985),(-.033,1.),(.033,1.),(.041,.985)):
        rows.append([side(15.303+w*(q-15.303),.821+w*(z-.821),h) for q,z in shape])
    surface(s,'paint',rows,True,k<0,False)
    poly(s,'paint',rows[0],k>0)
    poly(s,'paint',rows[-1],k<0)
    for i in (1,2):
        tube(s,'edge',[side(y,z,.04) for y,z in shape[i:i+2]],.008,8)
    p = side(14.757,.739,.044)
    legend(s,'ink','VF-213',p,(-.006298,k,.094*k),(-.067*k,-.094,1.),.663,.146,False)
    q = side(16.346,.941,.044)
    pin(s,'drain',q,X,.034,.007,16)
    pin(s,'seal',q,X,.017,.009,14)

def engine_fairings(root):
    for k in SIDES:
        s = batch()
        angles = seq(.0,tau,112)[:-1]
        rows = []
        for q in span(9.133,((9.401,12),(10.281,21),(11.254,26),(12.41,26),
                (14.22,37),(15.542,38),(16.649,31),(17.059,15))):
            c,r,b,t,p = pod_size(q)
            pair = [oval_pair(a,p) for a in angles]
            row = []
            for u,v in pair:
                x = c+(u-.5)*2*r
                row.append((x*k,q,cap_z(x,q,mix(b,t,v))))
            rows.append(row)
        surface(s,'paint',rows,True,k>0)
        ventral_fin(s,k)
        assemble(s,'nacelle',named(k)+' aft body · underfin and exhaust fairing')

# Assembly: exhausts
def lamella(s,k,j,count):
    # Each petal is crowned, notched at one corner and hemmed around
    # the exposed edge. A narrow corrugated strip sits in the gap.
    angle = tau/count
    zero = j*angle+pi/12.
    def blade(u,t,d=.0):
        aft = 18.307-.072*fade(u,.167,.222)
        q = mix(17.509,aft,t)
        weight = fade(t,.024,.953)
        r = collar(q)-.011*(2.*u)**2+.004*weight*cos(2.*pi*u)
        return can(k,q,zero+angle*u,r+d)
    def backup(u,q,h=.0):
        return can(k,q,zero+angle*u,collar(q)-.026+h)
    stages = span(-.505,((-.46,2),(-.12,5),(.075,4),(.174,4),(.218,6),(.373,4),(.495,3)))
    top = [[blade(u,t) for u in stages] for t in seq(.0,1.,17)]
    key = 'petal' if j%3 else 'petal-warm'
    surface(s,key,top,flip=True)
    inner = [[blade(u,t,-.012) for u in stages] for t in (.046,.606,.946,1.)]
    surface(s,'oxide',inner)
    surface(s,'steel',[top[-1],inner[-1]],flip=True)
    for i in (0,-1):
        rail = [[blade(stages[i],t,h) for h in (.0,-.014)] for t in seq(.0,1.,16)]
        surface(s,'steel',rail,flip=i==-1)
    for u in (-.452,.436):
        tube(s,'tint',[blade(u,t,.0008) for t in seq(.267,.952,18)],.0019,6)
    strip = seq(.142,.567,10)
    surface(s,'iron',[[backup(u,q) for u in strip] for q in seq(18.179,18.299,14)],flip=True)
    for i in range(5):
        q = 18.223+.017*i
        tube(s,'metalrim',[backup(u,q,.003) for u in strip],.0052,7)
    lip = [[can(k,18.289+d,zero+u*angle,r) for u in seq(-.497,.495,16)]
           for d,r in ((-.481,.472),(-.277,.484),(-.109,.517),(.005,.525),(.008,.54))]
    surface(s,'tile' if j%2 else 'liner',lip)
    for j2 in (0,8,16):
        tube(s,'char',[row[j2] for row in lip],.004,6)

def exhausts(root):
    for k in SIDES:
        s = batch()
        center = (k*NOZZLE,0.,1.611)
        prof = [(q,collar(q)+dz) for q,dz in ((17.051,.001),(17.063,.003),
             (17.089,.002),(17.368,.0),(17.513,.003),(17.536,.0),(17.549,-.014))]
        revolve(s,'dark-ring',center,Y,prof,128)
        for q,key,r in ((17.081,'steel',.0039),(17.269,'joint',.0054),(17.421,'boot',.0031),(17.526,'steel',.0043)):
            torus(s,key,(k*NOZZLE,q,1.611),Y,collar(q)+.003,r,96,6)
        for j in range(12):
            lamella(s,k,j,12)
            a = (j+.121)*tau/12
            line = [can(k,q,a,collar(q)+.002) for q in seq(17.072,17.511,11)]
            tube(s,'seal',line,.003,6)
            for q in (17.107,17.474):
                nail(s,'metalrim',can(k,q,a+.047,collar(q)+.004),(cos(a),.0,sin(a)),.008)
        inner = [(18.298,.541),(18.29,.544),(18.1,.547),(17.538,.563),
             (17.498,.491),(17.151,.466),(16.267,.473)]
        revolve(s,'pipe',center,Y,inner,96)
        for i in range(9):
            q = 17.761-.104*i
            torus(s,'oxide' if i<3 else 'char',(k*NOZZLE,q,1.611),Y,.464,.012,72,6)
        pin(s,'void',(k*NOZZLE,16.432,1.611),Y,.554,.059,72)
        assemble(s,'nozzle',named(k)+' exhaust · lapped petals, liners and retaining ring')

# Assembly: stabilators
def shoulder_plate(s,k):
    # Stationary cheeks isolated from the moving horizontal planes.
    outline = []
    qs = span(14.529,((15.015,14),(15.613,16),(16.717,22),(17.258,11),(18.193,17),(18.665,15)))
    stations = ((14.529,2.188,.049),(14.944,2.308,.097),(15.818,2.308,.12),
         (16.778,2.298,.143),(17.412,2.29,.106),(18.126,2.286,.077),
         (18.642,2.288,.022),(18.665,2.286,.009))
    qs = exhaust_stations(qs)
    # A rolled inside edge carries a curved return over the outside
    # of the casing. The hinge pads stay on the original outer rail.
    profile = [(1.,0.),(.991,.789),(.944,.972),(.816,1.),(.471,.982),
               (.065,.905),(.012,.875)]
    profile.extend((.0,h) for h in seq(.831,-.831,22))
    profile.extend([(.012,-.875),(.065,-.905),(.478,-.977),(.827,-1.),(.964,-.924),(.994,-.729)])
    for q in qs:
        x = loft(q,stations)
        d = loft(q,stations,2)
        z = 1.738-.014*(q-16.441)
        inside = loft(q,((14.529,2.023),(16.551,1.987),(17.714,1.962),
                        (18.237,1.961),(18.665,2.225)))
        nest = fade(q,16.66,17.044)*fade(q,18.627,18.309)
        row = []
        for u,h in profile:
            level = z+d*h
            offset = level-1.611
            seat = NOZZLE+exhaust_seat(q,offset)
            # Carry the clearances on the inside return. The aerodynamic
            # cheek above it has a fair loft across the ring positions.
            skin = NOZZLE+sqrt((collar(q)+.011-.004*fade(q,17.537,17.68))**2-offset*offset)
            inner = mix(inside,mix(seat,skin,fade(abs(h),.613,.879)),nest)
            row.append((k*mix(inner,x,u),q,level))
        outline.append(row)
    surface(s,'paint',outline,True,k>0)
    for i in (0,-1):
        poly(s,'edge',outline[i],(k>0)==(i==-1))
    pin(s,'mesh',(2.305*k,17.025,1.739),X,.091,.025,32,.004)
    pin(s,'metalrim',(2.303*k,17.025,1.739),X,.068,.034,32,.004)
    for q in (15.793,16.851,17.593):
        error,j = min((abs(y-q),i) for i,y in enumerate(qs))
        tube(s,'drain',outline[j][1:6],.0037,7)

def plane_skin(s,k):
    xs = span(2.322,((2.712,16),(4.292,49),(4.376,8),(4.419,6),
             (4.454,4),(4.598,9),(4.747,12),(4.865,10),(4.902,6),(4.919,8)))
    levels = {}
    for up in (True,False):
        rows = []
        for x in xs:
            a,b = tail_lead(x),tail_end(x)
            rows.append([tail_pt(k,x,q,up) for q in steps(a,b,64)])
        surface(s,'paint' if up else 'light',rows,flip=(k>0)==up)
        levels[up] = rows
    for j in (0,-1):
        a,b = (levels[up][j] for up in (True,False))
        surface(s,'edge' if j else 'drain',[a,b],flip=(k<0)==(j==0))
        rail = [[levels[up][n][j] for up in (True,False)] for n in range(len(xs))]
        surface(s,'edge',rail,flip=(k<0)==(j==0))

def detail_planes(s,k):
    for up in (True,False):
        def seam(points,w=.007,key='caulk',loop=False):
            rows = [[tail_pt(k,x,q,up,.0028) for x,q in pair] for pair in strip_rows(points,w,.04,loop)]
            surface(s,key,rows,flip=(k>0)!=up)
        seam([(2.343,15.173),(4.504,17.915)])
        seam([(2.331,17.882),(4.681,18.743)],.007)
        seam([(2.327,18.585),(3.589,18.863),(4.426,19.028)],.011)
        seam([(3.619,16.804),(3.602,16.837),(3.762,17.012),(3.821,16.978)],.008,'drain',True)
        seam([(2.756,17.11),(3.689,18.375)],.005)
        seam([(4.12,17.311),(4.525,17.907),(4.638,18.199)],.007,'drain')
        # A pale abrasion strip follows the continuously rounding nose.
        rows = [[tail_pt(k,x,tail_lead(x)+d,up,.0014) for d in (.0,.003,.011,.022,.037,.051)]
                for x in seq(2.325,4.891,129)]
        surface(s,'edge',rows,flip=up==(k>0))
        for q in (18.219,18.276):
            p = tail_pt(k,4.691,q,up,.002)
            nail(s,'metalrim',p,Z if up else (0,0,-1),.017,12)
        for i in range(18):
            x = 2.446+.101*i
            p = tail_pt(k,x,17.96+.363*(x-2.446),up,.0034)
            nail(s,'patch',p,Z if up else (0,0,-1),.0055)

def stabilators(root):
    sh = batch()
    for k in SIDES:
        shoulder_plate(sh,k)
        wing = batch()
        plane_skin(wing,k)
        detail_planes(wing,k)
        o = assemble(wing,'elevator',named(k)+' all-moving stabilator',(k*2.322,17.025,1.739))
        joint(o,'elevator',X,7.5)
    assemble(sh,'fairings','Stabilator root cheeks · visible hinges')

# Assembly: twin_fins
def fin_rail(k,z,moving,cap):
    if moving:
        a = fin_ridge(z)+.012
        b = fin_trail(z)
        return steps(a,b,34)
    start = fin_fore(z)
    end = fin_ridge(z)-.013
    rail = steps(start,end,63)
    if cap:
        rail.extend(steps(end,fin_trail(z),23)[1:])
    return rail

def foil(k,heights,kind,cap=False):
    s = batch()
    moving = kind=='blue' and not cap
    skins = {}
    for side in SIDES:
        rows = []
        for z in heights:
            rail = fin_rail(k,z,moving,cap)
            row = []
            for q in rail:
                x,y,h = fin_pt(k,q,z,side)
                if not moving and not cap and z<2.344:
                    # Shorten only the buried foot. It remains inside the
                    # dorsal socket, above the pipe and its retaining rings.
                    lift = loft(q,((15.77,.0),(16.256,.094),(16.68,.127),
                                   (17.051,.167),(17.361,.147)))
                    h += lift*clamp((2.344-z)/.207)
                row.append((x,y,h))
            rows.append(row)
        surface(s,kind,rows,flip=k!=side)
        skins[side] = rows
    for ix in (0,-1):
        edge = [[skins[side][i][ix] for side in SIDES] for i in range(len(heights))]
        outside = (ix==0)==(k>0)
        if moving and not ix:
            # Blunt rounded nose of the movable rudder.
            rows = []
            for (l,r),z in zip(edge,heights):
                x0,q,z = l
                r = .5*abs(r[0]-x0)
                rows.append([(x0+r*k*(1.+sin(a)),q-.009*cos(a),z)
                                for a in seq(-pi/2,pi/2,9)])
            surface(s,'blue',rows,flip=not outside)
        else:
            surface(s,'drain' if ix==-1 and not moving and not cap else kind,edge,flip=not outside)
    for j in (0,-1):
        lo,hi = (skins[side][j] for side in SIDES)
        surface(s,kind,[lo,hi],flip=(j==-1)==(k>0))
    return s

def root_blister(s,k):
    # Long tapered shoulder below the fin and a narrow blue tail tab.
    rows = []
    qs = span(14.712,((15.378,17),(16.997,34),(17.42,12)))
    breaks = [qs[38],qs[56]]
    qs = exhaust_stations(qs)
    angles = seq(.0,tau,51)[:-1]
    angles = sorted(angles+[(j+.5)*tau/51 for j in range(25,51)])
    data = ((14.712,2.276,.019),(15.104,2.501,.109),(15.42,2.549,.171),
            (16.083,2.521,.17),(16.71,2.495,.165),(17.42,2.468,.147))
    for q in qs:
        a = 1.419+.006*(q-15.54)
        h = loft(q,data)
        r = loft(q,data,2)
        relief = .078*fade(q,15.763,16.311)
        nest = fade(q,16.66,17.044)
        row = []
        for u in angles:
            dx = r*signpow(cos(u),.773)
            z = h-.199+.199*signpow(sin(u),.796)
            x = a+dx+.034*(z-2.379)
            z += relief*fade(z,2.259,2.092)
            if sin(u)<0. and nest>0.:
                # Round the exposed shoulder under the fin and form the
                # socket over the graphite sleeve. Retain the roof line.
                x = mix(x,a+dx+.034*(h-.199-2.379),nest)
                d = x-NOZZLE
                seat = 1.611+exhaust_seat(q,d)
                lip = 1.611+sqrt((collar(q)+.011)**2-d*d)
                bottom = mix(lip,seat,fade(-sin(u),.413,.649))
                blend = clamp(-sin(u)/.491)
                z = mix(z,mix(h-.199,bottom,blend*(2.-blend)),nest)
            row.append((k*x,q,z))
        rows.append(row)
    surface(s,'paint',rows,True,k>0)
    poly(s,'edge',rows[0],k<0)
    # Seat the enamelled tail tab in a matching aperture at the rear
    # bulkhead. The two pieces share a single perimeter at that station.
    tab = []
    for q in exhaust_stations(seq(17.42,18.267,42)):
        f = (q-17.261)/1.006
        dz = .073-.017*f
        z0 = 2.228+.042*f
        # Ease over the fixed sleeve, then taper away from the petal
        # joint at the top of the pipe. Keep the crown and tip intact.
        seat = 1.611+collar(q)+.011-.016*fade(q,17.536,17.707)
        seat += .005*fade(q,17.544,17.42)
        difference = seat-(z0-dz)
        low = max(seat,z0-dz)+max(.0,.012-abs(difference))**2/.048
        row = []
        for a in seq(.0,tau,44)[:-1]:
            d = .097*signpow(cos(a),.679)*(1.-.824*f)
            rise = signpow(sin(a),.763)
            z = mix(low,z0+dz,.5+.5*rise)
            row.append((k*(NOZZLE+d),q,z))
        tab.append(row)
    surface(s,'blue',tab,True,k>0)
    poly(s,'blue',tab[-1],k>0)
    outside,inside = [[(x,z) for x,y,z in loop] for loop in (rows[-1],tab[0])]
    points,tris = constrained(outside,[inside],[])
    layer(s,'edge',[(x,17.42,z) for x,z in points],tris,True,False)
    for side in SIDES:
        for q in breaks:
            row = rows[qs.index(q)]
            strip = [p for p in row if side*(k*p[0]-1.422)>.029 and p[2]>2.337]
            tube(s,'caulk',strip,.0032,6)
    # Exposed hinge knuckles live in the shadowline, clear of the moving skin.
    for z in (2.581,3.763,4.361):
        axis = (k*tan(TILT),.522,1.)
        pin(s,'mesh',(k*fin_x(z),fin_ridge(z)-.018,z),axis,.014,.097,18,.003)
        pin(s,'steel',(k*fin_x(z),fin_ridge(z)-.016,z+.011),axis,.013,.013,18)

def twin_fins(root):
    base = batch()
    for k in SIDES:
        core = foil(k,span(2.137,((2.535,15),(2.59,5),(4.403,52),(4.545,11))),'paint')
        assemble(core,'fin',named(k)+' fin · canted, swept and tapered')
        tip = foil(k,span(4.545,((4.655,9),(4.674,4),(4.724,7),(4.781,7),
                  (4.812,5),(4.842,4),(4.867,6),(HEIGHT,3))),'blue',True)
        assemble(tip,'crest',named(k)+' fin cap · squadron blue')
        root_blister(base,k)
        f = foil(k,span(2.344,((2.519,11),(4.32,53),(4.526,12))),'blue')
        z = 3.46
        part = 'rudder-port' if k>0 else 'rudder-starboard'
        r = assemble(f,part,named(k)+' rudder · gold stars on blue',(k*fin_x(z),fin_ridge(z)+.01,z))
        joint(r,'rudder',(k*tan(TILT),.522,1.),12.)
    assemble(base,'fin-roots','Dorsal roots · blue tips and exposed hinges')

# Assembly: lion_emblems
def lion_outlines():
    # Double tuft, ruff, open jaws and four paws drawn on a local grid.
    # The artist's curves stay independent of the fin taper.
    return (
        '8,91 / C 10,82 28,76 25,63 / '
        'Q 23,56 12,45 / 5,39 9,39 2,32 6,32 2,21 / '
        'Q 16,28 17,41 / C 26,52 38,62 30,74 / '
        'C 54,62 27,49 30,33 / 27,30 30,29 27,21 29,21 31,12 / '
        'Q 41,23 39,37 / C 39,48 53,56 44,71 / '
        'C 37,81 14,85 15,94 / Q 21,95 36,87 / C 49,74 56,70 71,60 / C 85,53 83,34 91,18 / Q 95,7 116,5 / '
        'Q 126,4 134,6 / 133,18 130,17 128,22 125,18 120,19 121,25 125,25 128,24 129,29 132,24 / '
        'Q 138,35 120,32 / C 129,35 140,40 136,52 / 133,69 / '
        'C 140,64 147,66 154,70 / 166,76 / C 172,78 169,88 163,87 / '
        'C 155,85 154,78 141,77 / C 130,77 127,87 117,91 / '
        '103,90 100,95 94,91 91,94 87,91 / C 76,93 72,99 79,106 / '
        'Q 85,115 93,114 / C 101,112 102,122 94,123 / '
        'Q 66,124 57,101 / C 41,106 30,118 35,123 / '
        'Q 37,126 43,126 / Q 50,128 46,133 / '
        'C 39,138 22,135 22,119 / Q 22,108 27,99 / C 17,103 5,101 8,91',
        '122,90 / Q 133,78 143,80 / C 151,81 155,95 165,95 / '
        'C 169,95 172,91 173,95 / Q 177,103 165,104 / '
        'C 153,105 151,95 141,93 / 130,93')

def stripe_lion(s,k):
    for outline in lion_outlines():
        pts = path_xy(outline)
        if pts[-1]==pts[0]:
            pts.pop()
        edging = strip_rows(pts,3.8,4.1,True)
        surface(s,'golden',[[crest_map(k,x,y,.0045) for x,y in pair] for pair in edging],flip=k<0)
        # Map to the curved skin before tessellation of the last boards.
        for pts2 in polygon_cells(pts,7.7):
            poly(s,'ink',[crest_map(k,x,y,.0061) for x,y in pts2],k<0)
    crest = [(77,54),(86,54),(95,55),(105,57),(116,59),(125,60),(134,62)]
    tube(s,'golden',[crest_map(k,x,y,.0077) for x,y in crest],.0058,6)
    for j in range(6):
        x = 87.4+j*8.5
        y = 54+.77*j+.089*j*j
        a = crest_map(k,x-5.,y,.0072)
        b = crest_map(k,x+2.,y-2.,.0072)
        c = crest_map(k,x-1.,y-10.,.0072)
        d = crest_map(k,x+.5,y-14.-j*.51,.0072)
        tube(s,'golden',bezier(a,b,c,d,9),.0058,6)
    for x,y,r,h,col in ((95,18,4.,4.,'golden'),(96,18,2.,2.,'ink'),
                   (113,11,2.8,1.95,'white'),(125,11,2.7,1.35,'golden')):
        p = [crest_map(k,u,v,.0076+.0016*(col=='ink')) for u,v in hoop_xy(x,y,r,h,15)]
        poly(s,col,p,k<0)

def lion_emblems(root):
    s = batch()
    for k in SIDES:
        stripe_lion(s,k)
        # Smaller, staggered carrier letters on the inboard face.
        for letter,centre in (('A',(17.583+.164*k,3.794)),('J',(17.509-.094*k,3.559))):
            for face in stencil(letter,.214,.371,False,0.,.039):
                poly(s,'ink',[fin_pt(k,centre[0]-k*x+.342*y,centre[1]+y,-1,.0047) for x,y in face])
    assemble(s,'lion','Black Lions · double tuft, ruff and AJ tail code')

# Assembly: crests
def fin_lights(s,k):
    def tile(key,q0,q1,z0,z1,t):
        rows = [[fin_pt(k,q,z,1,t) for q in seq(q0,q1,25)] for z in seq(z0,z1,12)]
        surface(s,key,rows,flip=k<0)
    # Side formation strips and a tiny slanted squadron number.
    tile('navy',18.242,19.016,4.696,4.824,.0027)
    for q in (18.279,18.498):
        tile('phosphor',q,q+.19,4.739,4.792,.0041)
        for z in (4.717,4.803):
            nail(s,'metalrim',fin_pt(k,q-.012,z,1,.0046),(k,0,0),.006)
    for face in stencil('213',.232,.106,False,.054,.019):
        poly(s,'golden',[fin_pt(k,18.858+k*x,4.761+y,1,.0054) for x,y in face])
    z = 4.77
    x = k*fin_x(z)
    # Two lenses on the starboard cap. The port cap has a lower
    # marker with a distinct short, dark housing.
    if k<0:
        pin(s,'joint',(x,19.074,z),Y,.049,.018,28,.004)
        bead(s,'ruby',(x,19.081,z),(.042,.0198,.042),24,10)
        pin(s,'joint',(x,19.051,z-.083),Y,.038,.041,28,.005)
        bead(s,'lamp',(x,19.064,z-.083),(.028,.019,.028),24,10)
    else:
        c = (k*fin_x(4.58),19.022,4.586)
        rod(s,'tip',(c[0],18.911,c[2]),c,.032,25,.004)
        bead(s,'beacon',c,(.026,.024,.026),20,9)
    # Leading window within the local curve, forward of the number.
    for side in SIDES:
        a = []
        for z in seq(4.737,4.834,15):
            q = fin_fore(z)
            a.append([fin_pt(k,u,z,side,.0029) for u in seq(q+.003,18.014,13)])
        surface(s,'ruby' if k<0 else 'tip',a,flip=k!=side)

def fin_panels(s,k):
    for side in SIDES:
        rail = [(fin_fore(z)+.187,z) for z in seq(2.581,4.536,52)]
        fin_edge(s,'caulk',k,side,rail,.006)
        for i in range(20):
            z = 2.618+.098*i
            p = fin_pt(k,fin_fore(z)+.208,z,side,.0027)
            nail(s,'drain',p,(k*side,.0,-.122*side),.0049,8)
        fin_edge(s,'caulk',k,side,[(17.085,2.536),(17.714,3.593),(18.231,4.539)])
        fin_edge(s,'drain',k,side,[(15.482,2.576),(17.428,2.522)],.008)
        fin_edge(s,'drain',k,side,[(17.615,4.54),(18.553,4.54)],.009)
        fin_edge(s,'caulk',k,side,[(17.914,4.449),(18.347,4.449),(18.276,4.256),
              (18.368,4.241),(18.486,4.516)],.006)
        for j in range(2):
            q = 16.091+j*.311
            aperture = [(q,2.573),(q+.05,2.686),(q+.126,2.698),
                (q+.192,2.671),(q+.194,2.557)]
            fin_edge(s,'caulk',k,side,aperture,.007)
            for y,z in aperture[1:-1]:
                nail(s,'drain',fin_pt(k,y,z,side,.0034),(k*side,.0,.0),.005)
        for j in range(2):
            for i in range(5):
                y = 16.734+j*.053+.019*i
                p = fin_pt(k,y,2.574+i*.039,side,.0033)
                nail(s,'patch',p,(k*side,.0,.0),.01,11)
        for y in (17.785,18.121,18.31):
            rail = [(y+.055*a,4.556+.019*b) for a,b in ((-1.,1.),(-1.,-1.),(1.,-1.),(1.,1.))]
            fin_edge(s,'metalrim',k,side,rail,.005,.0032,True)
    fin_lights(s,k)

def star_field(k):
    s = batch()
    for q,z in ((18.797,4.331),(18.511,4.164),(18.639,3.837),
                (18.248,3.694),(18.486,3.288),(17.963,3.13),(18.279,2.698)):
        for key,r,h in (('golden',.073,.0032),('phosphor',.043,.0042)):
            points = star_xy(q,z,r)
            for face in polygon_cells(points,.029):
                poly(s,key,[fin_pt(k,a,b,1,h) for a,b in face],k<0)
    for side in SIDES:
        fin_edge(s,'navy',k,side,[(17.499,2.389),(18.269,2.389)],.01,.0039)
        fin_edge(s,'navy',k,side,[(18.615,4.49),(18.93,4.49)],.007,.0034)
        fin_edge(s,'navy',k,side,[(17.731,2.893),(18.328,2.893)],.004,.0029)
        for i in range(18):
            z = 2.426+.119*i
            q = fin_ridge(z)+.041
            nail(s,'navy',fin_pt(k,q,z,side,.0038),(k*side,.0,.0),.006,8)
    rudder = component('rudder-port' if k>0 else 'rudder-starboard')
    assemble(s,'rudder-paint',named(k)+' · seven stars',None,rudder)

def crests(root):
    s = batch()
    for k in SIDES:
        star_field(k)
        fin_panels(s,k)
    assemble(s,'tail-markers','Cap lights, formation bars and inspection covers')

# Assembly: beavertail
def sting_pt(q,a,h=.0):
    data = ((17.743,.269,1.691,2.039),(18.235,.302,1.674,1.964),
          (18.382,.288,1.654,1.943),(18.808,.262,1.648,1.926),
          (18.947,.259,1.722,1.924),(18.981,.242,1.786,1.908))
    half = loft(q,data)
    lo,hi = (loft(q,data,i) for i in (2,3))
    u,v = oval_pair(a,6.24)
    return ((u*2.-1.)*half+h*cos(a),q,mix(lo,hi,v)+h*sin(a))

def stinger(s):
    turn = seq(0.,tau,76)[:-1]
    sweep = span(17.743,((18.235,17),(18.766,17),(18.947,14),(18.981,7)))
    rings = [[sting_pt(q,a) for a in turn] for q in sweep]
    surface(s,'patch',rings,True,True)
    poly(s,'patch',rings[-1],True)
    for q in (17.991,18.252,18.423):
        tube(s,'caulk',[sting_pt(q,a,.0016) for a in turn],.0046,7,True)
    for k in SIDES:
        a = pi*.5-k*.227
        tube(s,'caulk',[sting_pt(q,a,.0013) for q in seq(18.141,18.957,31)],.0032,6)
        for q in (18.071,18.122):
            c = sting_pt(q,pi*.5+k*.525,.004)
            block(s,'drain',c,(.135,.036,.012),.017,.004)
    # Rear position lens offset from the adjacent socket.
    rod(s,'graphite',(.083,18.868,1.86),(.083,18.998,1.864),.083,36,.008)
    rod(s,'ruby',(.083,18.981,1.864),(.083,19.026,1.864),.071,36,.009)
    bead(s,'ruby',(.083,19.013,1.864),(.071,.037,.071),28,15)
    rod(s,'metalrim',(-.091,18.822,1.843),(-.091,18.997,1.848),.058,31,.007)
    pin(s,'joint',(-.091,18.997,1.848),Y,.045,.007,30)
    torus(s,'iron',(-.091,18.999,1.848),Y,.048,.0065,32,7)

def hook(s):
    # Band-wrapped shank nestled below the fairing in its stowed pose.
    a = Vector((0.,16.307,1.544))
    b = Vector((0.,18.926,1.669))
    d = (b-a).normalized()
    block(s,'graphite',(0.,16.471,1.616),(.319,.593,.159),.096,.028)
    pin(s,'steel',(0.,16.326,1.564),X,.082,.327,32,.012)
    for k in SIDES:
        pin(s,'oxide',(k*.17,16.326,1.564),X,.053,.022,12,.0036)
        block(s,'paint',(k*.15,17.509,1.624),(.113,.84,.091),.022,.014)
    for i in range(9):
        u,v = i/9,(i+1)/9
        rod(s,'ink' if i%2 else 'ivory',mix(a,b,u),mix(a,b,v),.057,34,.0018,.051)
    plate = [(18.799,1.649),(18.884,1.583),(18.812,1.549),
             (18.847,1.528),(18.969,1.539),(19.016,1.579),
             (19.029,1.648),(18.976,1.692),(18.841,1.714)]
    extrude(s,'metalrim',[(-.071,q,z) for q,z in plate],(.142,0.,0.))
    pin(s,'steel',(0.,18.941,1.632),X,.056,.165,36,.009)
    pin(s,'graphite',(0.,18.941,1.632),X,.041,.181,32,.004)
    rod(s,'oxide',(-.076,18.844,1.536),(.076,18.844,1.536),.019,22,.004)
    for j in range(2):
        q = 16.822+.251*j
        arch = [[floor(q+y,-.072,.006) for y in (-.013,.013)]]
        for a in seq(pi,2.*pi,28):
            arch.append([(.072*cos(a),q+y,1.563+.082*sin(a)) for y in (-.013,.013)])
        arch.append([floor(q+y,.072,.006) for y in (-.013,.013)])
        surface(s,'steel',arch)

def rear_hatches(s):
    def inset(k,key,points,up,w=.007):
        for pt in points:
            if pt[0]>=width(pt[1]):
                raise ValueError('Deck hatch outside tail')
        r = []
        for pair in strip_rows(points,w,.033):
            if up:
                r.append([deck(q,x*k,.0031) for x,q in pair])
            else:
                r.append([floor(q,x*k,.0031) for x,q in pair])
        surface(s,key,r,flip=(k>0)!=up)
    inset(1,'drain',[(-.89,15.69),(.89,15.69)],True,.009)
    for k in SIDES:
        inset(k,'caulk',[(0.,16.27),(.758,16.27),(.774,16.982),
                 (.764,17.863),(.71,18.037),(.558,18.061),(.261,17.768)],True)
        inset(k,'drain',[(.39,16.281),(.412,16.945),(.706,17.011)],True)
        inset(k,'drain',[(0.,17.425),(.271,17.425),(.306,17.398),(.548,16.987),
               (.601,16.954),(.599,16.465)],True)
        inset(k,'caulk',[(0.,16.747),(.573,16.747)],True)
        inset(k,'drain',[(.0,16.162),(.689,16.162),(.695,17.355),(.653,17.862),
                    (.533,17.956),(.318,17.86),(.123,17.034)],False)
        inset(k,'caulk',[(.0,15.264),(.684,15.264),(.704,16.068)],False)
        for q in (16.374,16.756):
            for x in (.384,.561):
                p = deck(q,k*x,.0021)
                countersink(s,'caulk',p,Z,.009)
        for i in range(17):
            q = 16.981+.052*i
            p = deck(q,k*.723,.0039)
            nail(s,'drain',p,(k*.144,0.,1.),.0058)
        p = deck(17.062,k*.616)
        bead(s,'edge',p,(.062,.236,.047),23,12)
        block(s,'drain',deck(16.749,k*.418,.0023),(.065,.143,.016),.017,.004)

def beavertail(root):
    s = batch()
    stinger(s)
    hook(s)
    rear_hatches(s)
    assemble(s,'tail-cone','Beavertail · speed-brake seams, lens and parked tailhook')

# Assembly: crew_compartment
def cockpit_walls(s):
    # The trim return reaches the inside of the real opening, with no
    # opaque surface over either seat or across the open canopy.
    qs = span(3.151,((3.687,25),(4.311,30),(5.707,31),(6.007,10),(7.928,37)))
    for k in SIDES:
        rows = []
        for q in qs:
            x = seat_x(q)
            z = seat_z(q)
            hold = fade(q,3.151,3.741)
            w = .421+.08*hold
            footing = 1.956+.027*fade(q,5.45,5.71)
            row = [(.0,footing),(w,footing),(w,z-.29),
                  (w-.006,z-.114),(max(.031,x-.121),z-.057),
                  (max(.031,x-.096),z-.023),(x-.013,z-.013),(x,z-.004)]
            rows.append([(k*x0,q,z0) for x0,z0 in row])
        surface(s,'mat',rows,flip=k<0,smooth=False)
        for j in (0,-1):
            poly(s,'mat',rows[j],(k>0)==(j==0))
        path = [(k*(seat_x(q)-.036),q,seat_z(q)-.014) for q in seq(4.264,7.877,81)]
        tube(s,'frit',path,.0091,8)
        for q in seq(4.357,7.675,14):
            w = seat_x(q)
            p = (k*(w-.061),q,seat_z(q)-.016)
            block(s,'spun',p,(.031,.066,.011),.007,.002)
            block(s,'mat',(p[0],q,p[2]+.005),(.018,.043,.009),.003,.0015)
        # Slightly stepped side console with banks of dark switch panels.
        for j in range(2):
            q = 4.032+1.603*j
            z = 2.514+.057*j
            block(s,'cabin',(k*.403,q+.657,z-.228),(.21,1.287,.43),.022,.012)
            block(s,'black',(k*.405,q+.657,z-.005),(.209,1.279,.037),.021,.006)
            for i in range(5):
                y = q+.181+i*.23
                block(s,'mat' if i%2 else 'boot',(k*.396,y,z+.024),(.167,.222,.019),.008,.003)
                for m in range(3):
                    for n in range(3):
                        u = k*(.347+.047*m)
                        v = y-.058+.053*n
                        # Irregular pale marks and tags on the narrow return.
                        if (i+j+m+n)%4:
                            for a in (-.009,.008):
                                poly(s,'cream' if m%2 else 'chalk',
                                     [(u+a+d,v-.021+b,z+.0337)
                                      for d,b in ((-.006,-.002),(.006,-.002),(.006,.002),(-.006,.002))])
                        if (i+j+n*3+m)%5==0:
                            pin(s,'graphite',(u,v,z+.044),Z,.019,.034,11)
                            nail(s,'chalk',(u,v,z+.0615),Z,.004)
                        else:
                            pin(s,'steel',(u,v,z+.036),Z,.011,.008,8)
                            direction = .011 if (i+m+j)%3 else -.01
                            tip = (u,v+direction,z+.057)
                            rod(s,'spun',(u,v,z+.038),tip,.0043,7)
                            if (j+3*i+5*n+m)%7==0:
                                pin(s,'red' if i%2 else 'yellow',tip,Z,.0071,.009,8)
                            else:
                                nail(s,'cream',(u,v+direction,z+.058),Z,.0033)
                for p in (-.062,.062):
                    nail(s,'cream',(k*.396+p,y+.095,z+.034),Z,.004)
            p = (k*.347,q+1.151,z+.066)
            pin(s,'rubber',p,X,.047,.061,22,.003)
            pin(s,'graphite',(p[0],p[1]-.061,p[2]+.036),X,.033,.087,18,.006)
            block(s,'mat',(k*.396,q+.489,z-.018),(.214,.112,.091),.022,.009)
        # Dark cover and folded cable runs between the rear seat and hinge.
        for y in (7.356,7.639):
            p = (k*.247,y,2.941)
            block(s,'boot',p,(.162,.246,.063),.018,.007)
            for u in (-.059,.0,.059):
                pin(s,'steel',(p[0]+u,y,2.974),Z,.008,.006,7)
            tube(s,'hose',bezier((k*.298,y,2.916),(k*.303,y-.054,2.664),
                   (k*.401,y-.816,2.711),(k*.37,y-.889,2.578),20),.014,7)
    # Forward and rear bulkheads stop well below the crown.
    block(s,'mat',(0.,3.427,2.399),(.559,.085,.763),.034,.006)
    block(s,'cabin',(0.,7.808,2.461),(.662,.215,.985),.033,.014)
    block(s,'cabin',(0.,7.543,2.784),(.672,.602,.279),.051,.027)
    for k in SIDES:
        rod(s,'spun',(k*.099,7.473,2.883),(k*.126,7.798,3.118),.032,20,.004)
        rod(s,'steel',(k*.126,7.797,3.117),(k*.16,7.855,3.185),.023,20,.003)
        pin(s,'mat',(k*.16,7.85,3.188),X,.044,.086,20,.007)
        pin(s,'wheel',(k*.16,7.85,3.188),X,.029,.095,16,.004)
    for i in range(6):
        p = (-.113+.046*i,7.491,2.93)
        block(s,'graphite',p,(.024,.319,.017),.008,.004)

def crew_compartment(root):
    s = batch()
    cockpit_walls(s)
    assemble(s,'cabin','Tub · canopy latches, side consoles and aft bulkhead')

# Assembly: tandem_seats
def seat_frame(s,q,z):
    rake = (X,(0.,1.,-.192),(0.,.192,1.))
    across = ((0.,1.,-.192),(0.,.192,1.),X)
    block(s,'boot',(0.,q-.186,z-.213),(.42,.482,.301),.045,.019)
    block(s,'cabin',(0.,q-.215,z-.07),(.517,.561,.102),.037,.016)
    block(s,'mat',(0.,q+.187,z+.467),(.456,.114,.819),.035,.021,rake)
    # Tapered black head box, rounded forward pad and metal guide rails.
    bars = ((.676,.216,.129,.17),(.717,.217,.16,.171),(.885,.201,.191,.17),
             (.977,.193,.21,.153),(1.032,.169,.225,.133),(1.055,.134,.238,.098))
    rings = []
    for y,w,v,t in bars:
        rings.append([(x,q+v+b,z+y) for x,b in fillet(w,t,.034,5)])
    surface(s,'mat',rings,True)
    poly(s,'mat',rings[0],True)
    poly(s,'boot',rings[-1])
    block(s,'cushion',(0.,q+.063,z+.863),(.321,.138,.258),.052,.033,rake,n=6)
    block(s,'mat',(0.,q+.131,z+1.005),(.305,.126,.033),.014,.008,rake)
    for j in range(4):
        p = (-.113+.074*j,q+.127,z+1.025)
        block(s,'graphite',p,(.043,.124,.019),.008,.006,rake)
    for k in SIDES:
        x = .222*k
        guide = [(x,q+.09+.191*d,z+d) for d in (-.119,.329,.846)]
        tube(s,'spun',guide,.021,12)
        rod(s,'mat',(x,q+.109,z-.051),(x,q+.149,z+.205),.034,16,.003)
        block(s,'cabin',(x,q+.116,z+.302),(.071,.191,.646),.021,.011,rake)
        block(s,'boot',(x,q+.129,z+.704),(.048,.133,.22),.026,.009,rake)
        block(s,'black',(k*.208,q+.167,z+.866),(.259,.254,.031),.046,.009,across)
        pin(s,'graphite',(k*.198,q+.165,z+.946),X,.039,.082,22,.004)
        pin(s,'steel',(k*.239,q+.165,z+.946),X,.019,.011,6)
        # Paired black support tabs either side of the shoulder roll.
        path = [(q+a,z+b) for a,b in ((-.508,-.056),(-.524,.098),(-.477,.169),
                (-.301,.196),(-.079,.426),(.087,.509),(.133,.119),(.027,-.072))]
        extrude(s,'boot',[(k*.232,a,b) for a,b in path],(.029*k,.0,.0))
        tube(s,'black',[(k*.247,a,b) for a,b in path[1:6]],.013,9)
        block(s,'mat',(k*.235,q-.319,z+.209),(.069,.329,.059),.023,.011)
        rod(s,'spun',(k*.226,q-.366,z+.213),(k*.24,q-.167,z+.264),.014,12)
        for d in (.031,.161,.292,.427,.561,.708):
            pin(s,'alloy',(k*.251,q+.084+.192*d,z+d),X,.009,.021,8)
        p = [(k*.217,q+.184,z+.816),(k*.29,q+.156,z+.762),
             (k*.278,q-.03,z+.668),(k*.285,q-.013,z+.379)]
        tube(s,'hose',bezier(*p,n=19),.0134,8)
        for t in (.0,.38,.81):
            i = round(t*19)
            pin(s,'spun',bezier(*p,n=19)[i],Z,.016,.026,12)
        # Upper lugs are recognisable in profile through the closed hood.
        par = [(k*.131,q+.047,z+.779),(k*.158,q+.089,z+.96),
               (k*.173,q+.27,z+1.05),(k*.169,q+.319,z+.951)]
        hoop = bezier(*par,n=18)
        tube(s,'boot',hoop,.013,9)
        for a,b in zip(hoop[10:13],hoop[11:14]):
            rod(s,'metalrim',a,b,.0136,9)
        # Small manufacture patches, no legible controls or serials.
        p = (k*.224,q+.141,z+.81)
        block(s,'chalk',p,(.117,.046,.005),.002,.001,across)
        for d in (-.009,.004):
            block(s,'cabin',(k*.228,q+.136,z+.809+d),(.084,.004,.003),.0,.0,across)

def comfort(s,q,z):
    # Sculpted seat and back rolls. Each pad follows the rake and slightly
    # dips along the centre; piping is modelled around the stitched edges.
    tilt = (X,(0.,1.,-.192),(0.,.192,1.))
    block(s,'canvas',(0.,q-.222,z+.034),(.478,.564,.139),.069,.047)
    block(s,'cushion',(0.,q+.046,z+.393),(.431,.149,.612),.061,.036,tilt)
    for j in range(5):
        rows = []
        h0 = .091+.113*j
        for f in steps(.0,1.,12):
            d = h0+f*.12
            row = []
            for t in steps(-1.,1.,28):
                x = .213*t
                sag = .021*(1.-t*t)
                bulge = .046*sqrt(max(0.,sin(pi*f)))*(.83+.166*cos(4.31*t))
                fold = .008*sin(8.967*(t+.438*j))*(1.-abs(t))
                y = q-.072+.192*d+sag-bulge+fold
                row.append((x,y,z+d))
            rows.append(row)
        surface(s,'canvas',rows)
        for j2 in (0,-1):
            edge = rows[j2]
            tube(s,'cushion',edge,.0038,6)
        for side in SIDES:
            j2 = 0 if side<0 else -1
            edge = [row[j2] for row in rows]
            surface(s,'cushion',[edge,[(x,q+.081,y) for x,b,y in edge]],flip=side>0)
    for k in SIDES:
        block(s,'canvas',(k*.19,q-.046,z+.511),(.068,.135,.352),.032,.017,tilt)
        for y in (-.431,-.338,-.221,-.128):
            a = (k*.186,q+y,z+.105)
            b = (k*.115,q+y+.019,z+.097)
            tube(s,'cushion',[a,b],.0022,6)
        for n in range(2):
            rod(s,'cushion',(k*(.156+n*.021),q-.454,z+.104),
                    (k*(.156+n*.021),q-.145,z+.104),.0017,6)

def web(s,q,z):
    # Two laid harnesses, stainless adjusters and a small lap loop.
    for k in SIDES:
        rail = bezier((k*.123,q+.144,z+.754),(k*.092,q-.115,z+.717),
                 (k*.126,q+.041,z+.632),(k*.103,q-.053,z+.503),18)
        rail += bezier(rail[-1],(k*.075,q-.084,z+.39),(k*.077,q-.097,z+.22),
                 (k*.111,q-.143,z+.148),13)[1:]
        rail += bezier(rail[-1],(k*.116,q-.18,z+.119),(k*.079,q-.252,z+.117),
                 (k*.08,q-.32,z+.124),9)[1:]
        strap = []
        for i,p in enumerate(rail):
            w = .0325+.0024*cos(.367*i)
            skew = k*.0038*sin(i*.342)
            strap.append([p+Vector((w*f,-.003*sin(pi*(f+1)*.5)+skew*f,.0029*f)) for f in (-1.,-.72,.0,.72,1.)])
        surface(s,'webbing',strap,flip=True)
        for ix in (0,-1):
            tube(s,'harness',[r[ix] for r in strap],.0022,6)
        p = rail[16]
        across = (X,Z,Y)
        block(s,'wheel',p,(.078,.066,.023),.009,.004,across)
        block(s,'webbing',p-Vector((0.,.014,0.)),(.059,.04,.008),.004,.002,across)
        tube(s,'metalrim',[p+Vector((.035*i,-.018,.0)) for i in (-1,1)],.0046,9)
        block(s,'spun',rail[-1],(.081,.069,.021),.013,.005)
        block(s,'steel',rail[-1]+Vector((.0,-.053,.0)),(.039,.052,.013),.011,.004)
        pin(s,'joint',rail[-1]+Vector((.0,-.06,.008)),Z,.007,.004,10)
    loop = [(.057*cos(t),q-.443+.018*sin(t),z+.172+.051*sin(t)) for t in seq(.0,tau,32)]
    for j,(a,b) in enumerate(zip(loop,loop[1:])):
        rod(s,'yellow' if j%4<2 else 'joint',a,b,.009,9)
    pin(s,'mat',(.0,q-.444,z+.107),Z,.046,.045,24,.004)

def tandem_seats(root):
    s = batch()
    q,z = 4.927,2.293
    seat_frame(s,q,z)
    comfort(s,q,z)
    web(s,q,z)
    chair = assemble(s,'seat','Crew seat · upholstered shell, guide rails and harness',(0.,q,z))
    linked(chair,(0.,q+1.623,z+.049))

# Assembly: cockpit_panels
def monitor(s,p,w,h,n):
    # Small inset screen, ferrous rim and rows of blank keys.
    # Displays have no simulated or reproduced instrumentation.
    x,q,z = p
    frame = (X,Z,Y)
    a,b = w*.5,h*.5
    block(s,'black',(x,q-.017,z),(w+.041,h+.041,.059),.031,.009,frame)
    block(s,'stage',(x,q+.011,z),(w+.028,h+.028,.011),.023,.003,frame)
    block(s,'mat',(x,q+.017,z),(w+.009,h+.009,.009),.018,.002,frame)
    block(s,'screen',(x,q+.021,z),(w,h,.006),.017,.002,frame)
    for k in SIDES:
        for j in range(n):
            t = 2.*(j+.5)/n-1.
            for u,v in ((k*(a+.011),.85*b*t),(.84*a*t,k*(b+.011))):
                p0 = (x+u,q+.022,z+v)
                block(s,'graphite',p0,(.011,.011,.013),.002,.001,frame,n=1)
                # Small unlettered rectangular tags, each with a dark rim.
                tint = 'cream' if (k+j)%3 else 'chalk'
                poly(s,tint,[(p0[0]+d,q+.0287,p0[2]+e)
                         for d,e in ((-.0026,.0018),(.0026,.0018),(.0026,-.0018),(-.0026,-.0018))])
        for j in SIDES:
            pos = (x+k*(a+.004),q+.0171,z+j*(b+.005))
            pin(s,'boot',pos,Y,.006,.006,9)
            countersink(s,'steel',(pos[0],q+.0203,pos[2]),Y,.0057,True)

def dial(s,p,r):
    c = Vector(p)
    f = Vector(Y)
    rod(s,'graphite',c-f*.017,c+f*.016,r,29,.0045)
    pin(s,'screen',c+f*.017,Y,r*.819,.0053,31)
    torus(s,'spun',c+f*.018,Y,r*.877,r*.043,31,6)
    torus(s,'steel',c+f*.019,Y,r*.81,r*.016,31,5)
    for i,a in enumerate(seq(-2.34,2.34,32)):
        mark = c+f*.0201
        u = Vector((sin(a),0.,cos(a)))*r
        v = Vector((cos(a),0.,-sin(a)))*r
        w,h = (.026,.17) if i%4==0 else (.012,.093)
        tint = 'ivory' if i%4==0 else 'cream'
        poly(s,tint,[mark+u*(.759-d)+v*e for e,d in ((-w,.0),(w,.0),(w,h),(-w,h))])
        if i%4==0:
            nail(s,'chalk',mark+u*.507,Y,r*.039,5)
    a = 2.198*sin(84.231*c.z+25.311*c.x)
    tip = c+f*.0205
    u = Vector((sin(a),0.,cos(a)))*r
    v = Vector((cos(a),0.,-sin(a)))*r
    poly(s,'ivory',[tip+u*d+v*e for d,e in ((.68,0.),(-.21,.053),(-.21,-.053))])
    pin(s,'metalrim',c+f*.021,Y,r*.119,.003,11)
    nail(s,'cream',c+f*.0226,Y,r*.074,8)
    for k in SIDES:
        for j in SIDES:
            pos = c+f*.017+Vector((k,0.,j))*(.819*r)
            pin(s,'mat',pos-f*.006,Y,.0043,.013,8)
            countersink(s,'spun',pos+f*.0007,Y,.0035,True)

def plate_strip(s,p,w,n,k):
    # Non-legible placards made of separated ink fields, not active controls.
    x,q,z = p
    for i in range(n):
        u = x+w*((i+.5)/n-.5)
        a = .406*w/n
        b = .0021
        for j in range(2):
            c = u+.5*a*(j-.5)
            hue = 'yellow' if (i+k)%7==0 else ('cream' if j else 'chalk')
            poly(s,hue,[(c+d,q,z+v-.0057*j)
                            for d,v in ((-a,b),(a,b),(a,-b),(-a,-b))])

def deflector(s,q,z,a,b,h):
    # The rounded coaming rolls down at each outer edge. A subtle uneven
    # lip on the cover catches the light through the curved transparencies.
    rows = []
    for y,dh in ((-.416,-.109),(-.211,-.024),(-.07,.0),(.036,.015),
                 (.063,.011),(.077,.005),(.081,-.008),(.074,-.021),
                 (.001,-.028),(-.15,-.061)):
        row = []
        for f in seq(-1.,1.,37):
            w = a+(b-a)*clamp((y+.416)/.493)
            x = w*f
            sag = h*f**4
            wrinkle = .003*cos(36.63*f-.079*x)
            row.append((x,q+y-.043*f*f,z-sag+dh+wrinkle))
        rows.append(row)
    surface(s,'mat',rows)
    tube(s,'cabin',rows[5],.005,8)
    for j in (0,-1):
        edge = [r[j] for r in rows]
        poly(s,'mat',edge,j==0)

def reflected_glass(s):
    # A suspended tinted panel is visible through the centre windscreen.
    block(s,'cabin',(0.,3.969,2.945),(.236,.268,.081),.018,.009)
    block(s,'screen',(0.,3.982,2.989),(.146,.114,.014),.017,.003)
    outer = [(-.081,.0),(-.107,.126),(-.107,.146),(-.092,.168),
             (.092,.168),(.107,.146),(.107,.126),(.081,.0)]
    visor = [(u,4.014-.185*v,2.984+v) for u,v in outer]
    poly(s,'glass2',visor)
    tube(s,'window',visor,.0041,7,True)
    for k in SIDES:
        x = .128*k
        p = (x,3.878,2.942)
        a = (x,4.013,2.964)
        b = (k*.1,3.984,3.122)
        rod(s,'black',p,b,.009,11)
        rod(s,'mat',a,b,.013,12)
        block(s,'mat',(x,3.99,3.014),(.026,.064,.129),.007,.004)
        pin(s,'spun',b,X,.013,.027,14)
        block(s,'black',(k*.176,3.941,2.943),(.053,.207,.071),.012,.005)

def crew_scope(s,station):
    q = 4.071+1.621*station
    z = 2.667+.062*station
    orientation = (X,Z,Y)
    # A darker second brow over the higher display at the rear station.
    block(s,'cabin',(0.,q-.154,z),(.695,.478,.315),.041,.013,orientation)
    block(s,'stage',(0.,q+.005,z),(.633,.421,.026),.021,.005,orientation)
    center = z+.112
    if station:
        block(s,'mat',(0.,q-.103,z+.318),(.46,.291,.317),.043,.017,orientation)
        block(s,'cabin',(0.,q+.048,z+.328),(.437,.243,.034),.029,.009,orientation)
        deflector(s,q+.055,z+.491,.219,.253,.139)
        monitor(s,(0.,q+.072,z+.327),.169,.154,6)
        monitor(s,(.0,q+.026,z+.052),.19,.178,6)
        # Scalloped panel beneath the upper monitor and two small knobs.
        block(s,'graphite',(0.,q+.054,z+.184),(.339,.047,.038),.014,.004,orientation)
        block(s,'black',(0.,q+.074,z+.184),(.279,.035,.008),.009,.002,orientation)
        for i,d in enumerate((-.151,-.091,-.045,.045,.091,.151)):
            pin(s,'spun',(d,q+.084,z+.182),Y,.013,.014,11,.001)
            pin(s,'mat',(d,q+.096,z+.182),Y,.009,.022,8,.002)
            nail(s,'chalk',(d,q+.1072,z+.182),Y,.003)
        plate_strip(s,(0.,q+.079,z+.19),.042,3,1)
        block(s,'mat',(0.,q-.022,z+.524),(.186,.091,.069),.013,.004)
        for i in range(3):
            p = (-.051+.051*i,q+.03,z+.518)
            block(s,'screen',p,(.039,.014,.043),.003,.001,orientation)
            pin(s,'cream',(p[0],p[1]+.023,p[2]),Y,.003,.005,8)
        for k in SIDES:
            for j in range(3):
                for n in range(6):
                    x = k*(.134+.024*j)
                    pos = (x,q+.072,z+.252+n*.023)
                    block(s,'boot',pos,(.016,.016,.012),.002,.001,orientation,n=1)
                    v = z+.252+n*.023
                    poly(s,'chalk' if (n+j)%4 else 'cream',
                         [(x+u,q+.0782,v+d) for u,d in ((-.004,.002),(.004,.002),(.004,-.002),(-.004,-.002))])
                upper = k*(.134+.024*j)
                v = z+.404
                pin(s,'steel',(upper,q+.072,v),Y,.01,.015,9,.001)
                pin(s,'graphite',(upper,q+.083,v),Y,.0073,.017,8,.002)
                nail(s,'cream',(upper,q+.0916,v),Y,.0027)
            plate_strip(s,(k*.159,q+.0654,z+.386),.072,3,k)
            for up in (.232,.421):
                countersink(s,'steel',(k*.199,q+.0657,z+up),Y,.0057,True)
            ps = [(k*.216,q-.026,z+.328),(k*.28,q+.082,z+.246),
                 (k*.311,q+.093,z+.157),(k*.351,q+.067,z+.07)]
            tube(s,'hose',bezier(*ps,n=19),.016,9)
            p = Vector(ps[-1])
            rod(s,'cabin',p,p-Vector((.0,.084,.0)),.024,13,.004)
            pin(s,'graphite',p,Y,.026,.017,16,.004)
            countersink(s,'steel',p+Vector((.0,.009,.0)),Y,.0077,True)
            arc = bezier(*ps,n=24)
            for h in (.175,.231,.801):
                j = round(24*h)
                pin(s,'stage',arc[j],arc[j+1]-arc[j-1],.018,.012,13)
            rod(s,'yellow',(k*.261,q+.071,z+.241),(k*.231,q+.034,z+.279),.009,9)
        deflector(s,q-.045,z+.204,.338,.363,.104)
    else:
        deflector(s,q,z+.258,.229,.357,.149)
        monitor(s,(.0,q+.018,center),.163,.147,5)
        for i in range(3):
            dial(s,(-.077+i*.077,q+.021,z-.016),.0353)
        plate_strip(s,(0.,q+.019,z-.064),.182,7,1)
        for k in SIDES:
            block(s,'boot',(k*.17,q+.017,z+.164),(.109,.044,.011),.008,.002,orientation)
            for j in range(4):
                u = k*(.131+.026*j)
                pin(s,'spun',(u,q+.026,z+.157),Y,.0089,.011,8)
                pin(s,'graphite',(u,q+.036,z+.157),Y,.0054,.014,8)
                nail(s,'chalk',(u,q+.0431,z+.157),Y,.0025)
            plate_strip(s,(k*.17,q+.0226,z+.178),.106,4,k)
            plate_strip(s,(k*.17,q+.019,z+.195),.079,3,k)
    for k in SIDES:
        x = k*.209
        monitor(s,(x,q+.018,z+.037),.133,.138,5)
        for i in range(3):
            p = (k*(.137+i*.072),q+.023,z-.096)
            dial(s,p,.03+.004*(i%2))
        plate_strip(s,(x,q+.0184,z-.14),.191,7,k)
        for j in range(5):
            u = k*(.123+.038*j)
            pin(s,'spun',(u,q+.023,z-.164),Y,.014,.016,9)
            pin(s,'mat',(u,q+.036,z-.164),Y,.009,.016,9)
            nail(s,'cream',(u+.004*sin(j),q+.0443,z-.162),Y,.002)
        for i in range(3):
            nail(s,'metalrim',(k*.304,q+.019,z-.158+.081*i),Y,.0053)
    block(s,'mat',(0.,q+.004,z-.274),(.203,.245,.206),.013,.007,orientation)
    for j in range(3):
        block(s,'cabin',(0.,q+.115,z-.245-.052*j),(.167,.038,.022),.005,.003,orientation)
        for i in range(4):
            pin(s,'spun',(-.064+i*.043,q+.133,z-.245-.052*j),Y,.008,.019,8)
    if not station:
        base = (0.,q+.297,z-.527)
        block(s,'boot',base,(.156,.204,.211),.019,.012)
        handle = bezier(base,(.0,q+.286,z-.23),(.0,q+.267,z-.227),(.0,q+.287,z-.086),21)
        tube(s,'cabin',handle,.018,13)
        for j in range(6):
            pin(s,'graphite',handle[-j-1],Z,.027,.024,17,.007)
        bead(s,'boot',handle[-1],(.046,.039,.047),19,9)
        pin(s,'red',(.026,q+.316,z-.084),Y,.012,.018,16,.003)

def cockpit_panels(root):
    s = batch()
    reflected_glass(s)
    for i in (0,1):
        crew_scope(s,i)
    assemble(s,'instruments','Unlit screens · hooded panels and suspended green glass')

# Assembly: wheel_sets

def contact_band(s, key, radius, half, ground, section, n):
    # Full circular sidewalls relax into a short flat at the static contact.
    angles = seq(0.,tau,n)[:-1]
    circle = [(cos(a),sin(a)) for a in angles]
    rings = []
    for u,r in section:
        row = []
        for c,d in circle:
            y,z = radius*r*c,radius*r*d
            k = fade(z,-.78*radius,-ground)
            bulge = (1.+.033*k*abs(u))
            row.append((half*u*bulge,y,max(-ground,z)))
        rings.append(row)
    surface(s,key,rings,True)


def tomcat_tyre(s,nose):
    # Nominal tyre sizes based on the earlier Tomcat listings. The slight
    # bulge at zero is an estimate of parked compression from photographs.
    radius = .2794 if nose else .4699
    half = .08382 if nose else .14605
    ground = .261 if nose else .434
    hub = .151 if nose else .243
    edge = hub/radius
    side = [(.21,edge-.021),(.661,edge-.021),(.771,edge-.018),
            (.838,edge-.009),(.882,edge+.008),(.932,edge+.042),
            (.974,.681),(1.,.751),(.999,.814),(.982,.87),
            (.948,.913),(.927,.93),(.875,.954),(.79,.972),(.74,.978)]
    count = 92 if nose else 108
    for k in SIDES:
        p = [(k*u,r) for u,r in side]
        contact_band(s,'rubber',radius,half,ground,p if k<0 else p[::-1],count)
    # Circumferential channels cut down to the dark rubber in the valleys.
    tread = [(-.74,.978),(-.669,.984)]
    tracks = (-.394,.0,.394) if nose else (-.485,-.16,.16,.485)
    for x in tracks:
        y = 1.-.034*x*x
        tread.extend([(x-.042,y-.001),(x-.031,y-.002),(x-.026,y-.008)])
        contact_band(s,'rubber',radius,half,ground,tread,count)
        slot = [tread[-1],(x-.021,y-.016),(x+.021,y-.016),(x+.026,y-.008)]
        contact_band(s,'grooves',radius,half,ground,slot,count)
        tread = [slot[-1],(x+.031,y-.002),(x+.042,y-.001)]
    tread.extend([(.669,.984),(.74,.978)])
    contact_band(s,'rubber',radius,half,ground,tread,count)
    for r,a in ((.685,.974),(.696,.981),(.856,.988)):
        torus(s,'rubber',(half*a,0.,0.),X,r*radius,.00144,count,6)
    label = '22X6.6-10' if nose else '37X11.5-16'
    for words,arc,phase in ((label,.86,1.031),('NYLON',.489,2.532)):
        for loop in stencil(words,radius*arc,radius*.073,False,.14):
            ring = []
            for u,v in loop:
                r = radius*.776+v
                a = phase-u/r
                ring.append((half*1.006,r*cos(a),r*sin(a)))
            poly(s,'sidewall',ring)
    return ground

def large_hub(s):
    # Dished main wheel with a full ring of open circular windows.
    origin = (.0,.0,.0)
    outer = hoop_xy(.0,.0,.202,.202,98)
    bores = []
    for j in range(14):
        a = j*tau/14.+.177
        c,d = .15*cos(a),.15*sin(a)
        wall = []
        for rr,x in ((.026,.041),(.026,.084),(.027,.089),(.03,.093)):
            arc = hoop_xy(c,d,rr,rr,16)
            wall.append([(x,y,z) for y,z in arc])
        bores.append(arc)
        surface(s,'wheel',wall,True,True)
    points,faces = constrained(outer,bores,[])
    layer(s,'hub',[(.093,y,z) for y,z in points],faces,smooth=False)
    revolve(s,'hub',origin,X,[(-.126,.186),(-.13,.227),(-.124,.247),
                (.126,.247),(.129,.246),(.132,.241),(.131,.236),(.127,.228),
                (.118,.223),(.098,.213),(.094,.209),(.093,.202)],98)
    revolve(s,'hub',origin,X,[(.092,.118),(.098,.109),(.108,.102),
                (.153,.091),(.161,.086),(.162,.078),(.168,.073),(.168,.033)],72,True)
    for x,r,key,d in ((.13,.237,'hub',.003),(.118,.226,'wheel',.002),
           (.093,.199,'wheel',.002),(.154,.092,'wheel',.0041),(.165,.076,'plug',.0033),
           (.169,.055,'wheel',.0027),(.169,.024,'steel',.0028)):
        torus(s,key,(x,0.,0.),X,r,d,77 if r>.12 else 42,6)
    pin(s,'plug',(.169,0.,0.),X,.018,.004,19)
    pin(s,'joint',(.172,0.,0.),X,.015,.004,16)
    for j in range(14):
        a = (j+.5)*tau/14.+.177
        p = Vector((.097,.166*cos(a),.166*sin(a)))
        pin(s,'plug',p,X,.0112,.008,12)
        pin(s,'steel',p+Vector((.009,0.,0.)),X,.0085,.012,6,.0013)
        pin(s,'black',p+Vector((.015,0.,0.)),X,.0048,.005,7)
        if j%2==0:
            p = Vector((.116,.104*cos(a),.104*sin(a)))
            pin(s,'spun',p,X,.009,.016,8)
            pin(s,'hub',p+Vector((.009,0.,0.)),X,.006,.009,6)
    # Inboard brake pack and dark backing plate.
    pin(s,'boot',(-.011,0.,0.),X,.216,.078,66)
    for i in range(5):
        pin(s,'iron' if i%2 else 'plug',(-.049-.021*i,0.,0.),X,.21,.021,54,.003)
    pin(s,'spun',(-.149,.0,.0),X,.121,.053,42,.009)
    pin(s,'plug',(-.171,.0,.0),X,.074,.034,35,.003)
    for j in range(7):
        a = j*tau/7.
        p = (-.171,.103*cos(a),.103*sin(a))
        pin(s,'steel',p,X,.013,.018,8)
        block(s,'wheel',(-.141,.173*cos(a),.173*sin(a)),(.064,.054,.044),.006,
              orient=((0.,-sin(a),cos(a)),(0.,cos(a),sin(a)),X))

def small_hub(s):
    p = (0.,0.,0.)
    revolve(s,'hub',p,X,[(-.052,.093),(-.064,.111),(-.073,.132),(-.073,.147),
                (-.065,.154),(.062,.154),(.07,.152),(.072,.147),(.072,.142),
                (.069,.139),(.061,.137),(.048,.129),(.031,.117),(.019,.101),
                (.013,.086),(.013,.061),(.017,.053),(.019,.041)],78,True)
    for x,r,d in ((.07,.149,.003),(.069,.138,.0026),(.04,.122,.0021)):
        torus(s,'hub',(.0+x,0.,0.),X,r,d,66,6)
    pin(s,'plug',(.021,.0,.0),X,.055,.017,42,.002)
    pin(s,'joint',(.034,.0,.0),X,.049,.013,32,.002)
    pin(s,'hub',(.049,.0,.0),X,.043,.022,6,.001)
    pin(s,'yellow',(.063,.0,.0),X,.029,.009,26,.001)
    pin(s,'boot',(.067,.0,.0),X,.017,.004,22)
    torus(s,'plug',(.066,.0,.0),X,.019,.0026,28,6)
    for j in range(8):
        a = j*pi/4.+.204
        p = Vector((.021,.095*cos(a),.095*sin(a)))
        pin(s,'plug',p,X,.012,.012,16,.001)
        pin(s,'graphite',p+Vector((.01,0.,0.)),X,.009,.011,8)
    pin(s,'brass',(.046,-.06,-.073),X,.006,.039,13)
    pin(s,'plug',(.067,-.06,-.073),X,.007,.009,11)
    for d,r,x,key in ((.037,.129,-.062,'hub'),(.025,.077,-.076,'wheel'),(.024,.041,-.082,'steel')):
        pin(s,key,(x,.0,.0),X,r,d,45,.004)

def wheel_sets(root):
    for nose in (True,False):
        tire = batch()
        height = tomcat_tyre(tire,nose)
        if nose:
            small_hub(tire)
        else:
            large_hub(tire)
        span_,station = (.223,NOSE) if nose else (TRACK,MAIN)
        part = 'nose-wheel' if nose else 'main-wheel'
        name = 'Steering tyre · pearl dish' if nose else 'Main wheel · pierced casting'
        wheel = assemble(tire,part,name,(.0,.0,.0))
        wheel.location = Vector((span_,station,height))-Vector(DATUM)
        other = linked(wheel,(-span_,station,height))
        other.rotation_euler.z = pi

# Assembly: forward_strut
def nose_post(s):
    # White crown, silver lower piston and stepped packing rings.
    def center(z):
        return (0.,NOSE+.069*(z-.261),z)
    axle = center(.261)
    pole = (0.,.069,1.)
    rod(s,'strut',(-.166,NOSE,.261),(.166,NOSE,.261),.054,30,.008)
    for k in SIDES:
        pin(s,'wheel',(.134*k,NOSE,.261),X,.062,.029,28,.007)
        pin(s,'strut',(.087*k,NOSE,.261),X,.058,.04,28,.005)
        tube(s,'steel',[(.073*k,NOSE-.038,.318),(.106*k,NOSE-.026,.303),
                     (.131*k,NOSE-.021,.29)],.0047,7)
    rod(s,'strut',center(.218),center(.332),.072,32,.011,.084)
    rod(s,'shock',center(.304),center(.871),.062,36,.001)
    rod(s,'strut',center(.841),center(1.543),.083,34,.006,.097)
    rod(s,'strut',center(1.428),center(1.804),.113,31,.011,.097)
    for z,r,d,key in ((.324,.078,.019,'hub'),(.824,.076,.022,'wheel'),(.856,.091,.048,'strut'),
                (.883,.098,.024,'plug'),(.93,.112,.084,'strut'),(.984,.108,.032,'hub'),
                (1.061,.105,.038,'strut'),(1.086,.114,.016,'steel'),(1.113,.121,.043,'strut'),
                (1.146,.117,.024,'plug'),(1.205,.128,.108,'strut'),(1.273,.126,.04,'hub'),
                (1.405,.102,.034,'strut'),(1.538,.125,.04,'strut')):
        pin(s,key,center(z),pole,r,d,30,.0033)
    # A raised circular boss and a pair of pierced white cheeks.
    block(s,'strut',(0.,5.036,.914),(.151,.229,.087),.036,.011)
    rim = [(4.893,.901),(4.89,.933),(4.926,.968),(5.045,1.003),
           (5.188,.993),(5.255,.937),(5.279,.898),(5.258,.876),
           (4.919,.872)]
    aperture = [(4.947,.927),(5.049,.971),(5.133,.967),(5.175,.944),
                (5.168,.917),(5.131,.904),(5.011,.901)]
    for k in SIDES:
        slab(s,'strut',(k*.082,0.,0.),Y,Z,rim,[aperture],.022)
    for p in ((0.,4.916,.914),(0.,5.244,.903)):
        hinge_bolt(s,p,X,.038,.202)
    # Aft tubular brace terminating at the belly.
    yoke = [(5.084,1.124),(5.254,1.163),(5.376,1.172),(5.422,1.218),
               (5.394,1.272),(5.273,1.302),(5.224,1.354),(5.114,1.39)]
    hole = [(5.209+.041*cos(a),1.261+.023*sin(a)) for a in seq(0.,tau,18)[:-1]]
    slab(s,'strut',(.0,.0,.0),Y,Z,yoke,[hole],.102)
    a,b = (0.,5.367,1.227),(.0,6.17,1.629)
    rod(s,'strut',a,b,.084,26,.008,.057)
    hinge_bolt(s,a,X,.057,.14)
    hinge_bolt(s,b,X,.046,.22)
    linkage(s,'strut',(.0,5.386,1.187),(.0,5.974,1.463),.031,False)
    for t in (.224,.28,.569,.827):
        pin(s,'strut',mix(Vector(a),Vector(b),t),Vector(b)-Vector(a),.086-t*.017,.026,20,.003)
    hinge_bolt(s,(0.,5.152,1.697),X,.078,.561)

def tow_lugs(s):
    # Polished drag link and the raised triangular nose bar.
    a,b,c = (.0,5.09,.328),(.0,5.361,.625),(.0,5.244,.903)
    for k in SIDES:
        for p,q,w in ((a,b,.031),(b,c,.026)):
            lever(s,Vector(p)+Vector((k*.061,0.,0.)),
                  Vector(q)+Vector((k*.061,0.,0.)),w,.018)
        linkage(s,'strut',(k*.093,5.334,.726),(k*.093,4.889,.849),.021,True)
    hinge_bolt(s,b,X,.037,.179)
    hinge_bolt(s,a,X,.022,.148)
    link = [(5.306,.657),(5.396,.626),(5.452,.471),(5.39,.468)]
    extrude(s,'iron',[(-.022,y,z) for y,z in link],(.044,.0,.0))
    rod(s,'spun',(.0,5.462,.484),(.0,5.393,.687),.026,17,.002)
    # Exposed silver and black sections on the narrow inclined launch bar.
    start = Vector((0.,4.916,.914))
    top = Vector((.0,3.982,1.066))
    edge = Vector((.0,4.623,1.027))
    for k in SIDES:
        lip = Vector((k*.072,0.,.0))
        slab(s,'strut',(.052*k,.0,.0),Y,Z,
          [(4.247,.996),(4.244,1.046),(4.866,.958),(4.923,.929),
             (4.889,.89),(4.78,.899)],[],.018)
        rod(s,'strut',start+lip,top+lip*.21,.018,16,.002)
        rod(s,'strut',edge+lip*.18,start+lip,.023,14,.003)
        rod(s,'steel',(.059*k,5.001,1.131),edge+lip*.18,.012,12)
        linkage(s,'strut',(.064*k,4.889,.863),(.095*k,5.338,.72),.014,False)
    rod(s,'strut',start,top,.036,22,.004,.023)
    rod(s,'graphite',mix(start,top,.646),top,.03,19,.003,.027)
    rod(s,'strut',top,top+Vector((.0,-.022,.044)),.029,16,.004)
    hinge_bolt(s,top+Vector((.0,-.022,.052)),X,.022,.084,'wheel')
    pin(s,'plug',edge,X,.032,.089,20,.004)

def nose_signals(s):
    # Forward reflector and three small indicator lenses on a separate box.
    block(s,'strut',(.032,4.948,1.229),(.184,.126,.168),.021,.006)
    for i,col in enumerate(('green','yellow','ruby')):
        p = (.047,4.882,1.278-.049*i)
        pin(s,'plug',p,Y,.019,.009,16)
        bead(s,col,(p[0],p[1]-.006,p[2]),(.014,.006,.014),16,9)
    for k in SIDES:
        rod(s,'strut',(k*.064,4.964,1.324),(k*.065,5.072,1.423),.022,15)
        rod(s,'steel',(k*.07,4.956,1.39),(k*.131,5.082,1.47),.008,11)
        linkage(s,'strut',(k*.146,5.09,1.192),(k*.141,5.217,1.569),.027)
    lamp = (-.049,4.934,1.39)
    landing_lamp(s,lamp,.081,(0.,-1.,-.106))
    for k in SIDES:
        flexible(s,[(k*.061,4.972,1.443),(k*.147,4.914,1.412),
                 (k*.177,5.019,1.274),(k*.125,5.123,1.267)],.0074,'hose',True,15)
        flexible(s,[(k*.131,5.117,1.267),(k*.159,5.126,1.147),
                 (k*.117,5.054,1.081),(k*.11,5.04,.999)],.0055,'wire',True,14)

def forward_strut(root):
    s = batch()
    nose_post(s)
    tow_lugs(s)
    nose_signals(s)
    assemble(s,'nose-gear','Twin-wheel fork · scissor, tow lugs and triple signal light')

# Assembly: forward_well
def nose_lining(s):
    qvals = seq(BAY0,BAY1,66)
    roof = 1.911
    for k in SIDES:
        walls = []
        for q in qvals:
            x = k*floor_cut(q)
            p = floor(q,x)
            walls.append([p,(x,q,p[2]+.041),(x*.954,q,roof)])
        surface(s,'hatch',walls,flip=k<0)
        tube(s,'lining',[row[0] for row in walls],.011,8)
        for f in (.257,.851):
            run = [mix(Vector(row[0]),Vector(row[-1]),f) for row in walls]
            tube(s,'lining',run,.0076,7)
        for q in seq(3.554,5.786,7):
            x = k*floor_cut(q)
            p = floor(q,x)
            w = roof-p[2]-.022
            block(s,'strut',(x*.96,q,roof-w*.5),(.026,.037,w),.006,.004)
            for z in (1.661,1.841):
                pin(s,'wheel',(x*.92,q,z),X,.007,.014,6)
    for q in (BAY0,BAY1):
        w = floor_cut(q)
        edge = [floor(q,x) for x in seq(-w,w,50)]
        surface(s,'lining',[edge,[(x*.951,q,roof) for x,y,z in edge]],flip=q==BAY0)
        tube(s,'hatch',edge,.008,7)
    block(s,'lining',(.0,4.685,roof),(.859,BAY1-BAY0,.035),.02,.004)
    for i in range(6):
        block(s,'hatch',(.0,3.639+.406*i,roof-.041),(.805,.032,.051),.003,.003)
    for k in SIDES:
        x = k*.272
        block(s,'strut',(x,4.633,1.886),(.066,2.207,.047),.009,.005)
        # White torque tubes, two cylindrical reservoirs and clamped bundles.
        origin = (k*.193,3.936,1.754)
        profile = [(-.223,.029),(-.221,.053),(-.196,.084),(-.169,.099),
                (-.132,.109),(.142,.109),(.169,.103),(.204,.083),(.217,.061),(.221,.03)]
        revolve(s,'hatch',origin,Y,profile,27,True)
        for y in (3.833,4.058):
            torus(s,'lining',(k*.193,y,1.754),Y,.109,.005,27,6)
        linkage(s,'strut',(k*.193,4.111,1.754),(k*.124,5.086,1.55),.028)
        rod(s,'steel',(k*.312,3.568,1.765),(k*.314,5.773,1.765),.018,15)
        for i in range(4):
            u = k*(.056+.053*i)
            start = (u,3.581,1.871-.014*i)
            mid = (k*(.185+.039*i),4.791,1.807)
            rail = bezier(start,(u,4.179,1.871-.012*i),
                    (k*(.264+.039*i),4.208,1.803-.017*i),mid,23)
            rail += bezier(mid,(u,5.056,1.791),(k*.348,5.38,1.812),
                    (k*(.167+.053*i),5.687,1.841),16)[1:]
            tube(s,'wire' if i%3 else 'hose',rail,.0092,7)
            for n in (3,19,24,34):
                pin(s,'brass',rail[n],rail[n+1]-rail[n-1],.0121,.021,6)
        for q in (3.857,4.711,5.473):
            block(s,'strut',(k*.312,q,1.824),(.056,.045,.143),.008,.004)
            pin(s,'wheel',(k*.318,q,1.752),Z,.017,.016,7)
        pin(s,'strut',(k*.213,5.209,1.71),Z,.051,.227,22,.003)
        block(s,'cabin',(k*.171,5.571,1.843),(.152,.197,.071),.016,.006)

def door_frame(s,k):
    # Port door has a glazed inspection port. Opposite plate carries
    # the larger modex. The red return is on the inside face only.
    origin = Vector((.438*k,.0,1.552))
    u = Vector(Y)
    v = Vector((k*.24,.0,.971)).normalized()
    w = u.cross(v)*k
    def point(q,h,d=.0):
        return origin+q*u+h*v+d*w
    end = 4.842 if k>0 else 5.183
    outline = [(3.391,-.012),(3.331,-.321),(3.348,-.371),
             (end-.209,-.365),(end-.116,-.202),(end-.024,-.271),
             (end+.021,-.261),(end+.021,.035),(3.49,.018)]
    holes = []
    def port(rx,rz):
        return [(4.407+a-.089*b,-.182+b) for a,b in fillet(rx,rz,.079,6)]
    if k>0:
        holes = [port(.144,.093)]
    slab(s,'hatch',origin,u,v,outline,holes,.026)
    stripe = []
    for a,b in zip(outline[:6],outline[1:7]):
        rail = [[point(q,h,-.014),point(q,h+.018,-.014)] for q,h in (a,b)]
        surface(s,'stripe',rail,flip=k>0)
    if k>0:
        for f in (-.014,.014):
            outer = [point(q,h,f) for q,h in port(.173,.118)]
            inner = [point(q,h,f) for q,h in port(.142,.09)]
            surface(s,'lining' if f>0 else 'strut',[outer,inner],True,flip=f<0.)
            tube(s,'graphite',inner,.0049,8,True)
        poly(s,'lens',[point(q,h) for q,h in holes[0]])
        for a,b in port(.161,.106)[::3]:
            nail(s,'plug',point(a,b,.015),w,.0042)
        for h in (-.277,-.207,-.139,-.078):
            tube(s,'hatch',[point(q,h,-.021) for q in (4.271,4.544)],.004,7)
    else:
        legend(s,'ink','213',point(3.584,-.154,.014),-u,v,.291,.158,False)
        for text,y,wd in (('F-14D',-.077,.208),('BLACK LIONS',-.159,.44),('VF-213',-.231,.273)):
            legend(s,'stage',text,point(4.037,y,.014),-u,v,wd,.049,False)
        for h in (-.079,-.22):
            for i in range(14):
                nail(s,'caulk',point(4.405+i*.029,h,.014),w,.0046)
    for h in (-.056,-.304):
        tube(s,'lining',[point(q,h,-.026) for q in (3.482,end-.191)],.0087,7)
    for q in (3.593,3.997,end-.184):
        block(s,'strut',point(q,-.174,-.034),(.039,.282,.045),.012,.004,(u,v,w))
        pin(s,'hatch',point(q,-.03,-.045),Y,.032,.124,20,.003)
        pin(s,'wheel',point(q,-.03,-.045),Y,.018,.136,18,.002)
        a = point(q,-.17,-.055)
        b = Vector((k*.247,q+.057,1.646))
        linkage(s,'strut',a,b,.013,False)
    # The small rear leaves tuck under the sill on both sides.
    back = [(end+.039,.031),(5.777,.042),(5.806,-.043),
            (5.415,-.162),(end+.102,-.192)]
    slab(s,'hatch',origin,u,v,back,[],.027)
    tube(s,'stripe',[point(a,b,-.013) for a,b in back[2:]],.0073,7)

def forward_well(root):
    s = batch()
    nose_lining(s)
    for k in SIDES:
        door_frame(s,k)
    assemble(s,'nose-bay','Front bay · clipped runs, lined doors and port window')

# Assembly: aft_struts
def main_knuckle(s,k):
    c = Vector((k*2.212,MAIN,.434))
    axis = Vector((k*.041,-.011,1.)).normalized()
    axle = Vector(X)*k
    def p(z):
        return c+axis*(z-.434)
    rod(s,'strut',c-.06*axle,c+.241*axle,.074,32,.009,.061)
    for x,r,w in ((.024,.085,.038),(.11,.094,.047),(.141,.127,.034)):
        pin(s,'strut',c+axle*x,X,r,w,30,.008)
    bead(s,'strut',c,(.089,.101,.072),22,14)
    rod(s,'strut',p(.411),p(.587),.092,30,.012,.101)
    rod(s,'shock',p(.562),p(.834),.073,34,.002)
    rod(s,'strut',p(.761),p(1.887),.098,32,.005,.108)
    for z,r,w,key in ((.544,.105,.026,'strut'),(.591,.083,.019,'wheel'),
            (.769,.099,.037,'hatch'),(.793,.114,.033,'strut'),(.829,.104,.012,'plug'),
            (.918,.109,.076,'strut'),(1.064,.114,.039,'strut'),(1.154,.108,.014,'wheel'),
            (1.248,.111,.044,'strut'),(1.422,.114,.014,'wheel'),
            (1.561,.109,.03,'hatch'),(1.648,.114,.044,'strut'),
            (1.788,.117,.05,'strut'),(1.887,.121,.034,'hatch')):
        pin(s,key,p(z),axis,r,w,28,.003)
    rod(s,'strut',p(1.77),p(2.058),.111,33,.011,.119)
    hinge_bolt(s,p(2.028),X,.071,.241)
    # Twin leading torque links and a bolted fork attach to the axle.
    a = (k*2.216,12.127,.46)
    b = (k*2.168,11.772,.554)
    d = (k*2.219,12.116,.777)
    hinge_bolt(s,b,X,.049,.153)
    hinge_bolt(s,a,X,.052,.161)
    hinge_bolt(s,d,X,.035,.166)
    for sign in SIDES:
        offset = Vector((.047*sign,0.,0.))
        lever(s,Vector(a)+offset,Vector(b)+offset,.032,.021)
        lever(s,Vector(b)+offset,Vector(d)+offset,.028,.02)
    block(s,'strut',p(.779)+Vector((.0,-.081,-.02)),(.141,.132,.109),.031,.016)
    for z in (.889,1.043,1.549,1.804):
        x = p(z)+Vector((.089*k,.0,.0))
        pin(s,'strut',x,X,.045,.052,20,.003)
        pin(s,'plug',x+axle*.029,X,.025,.014,16)
        pin(s,'steel',x+axle*.037,X,.017,.019,6)
    # Extra slim casing behind the column and a banded label.
    origin = p(1.429)
    rod(s,'strut',origin+Vector((0.,.112,-.137)),origin+Vector((0.,.127,.314)),.038,19,.003)
    rod(s,'steel',origin+Vector((0.,.108,-.302)),origin+Vector((0.,.112,-.131)),.021,15,.002)
    for z in (1.274,1.282,1.331):
        line = [p(z)+Vector((.107*cos(a)*k,-.107*sin(a),0.)) for a in seq(.27,1.114,16)]
        tube(s,'plug',line,.0028,5)

def main_diagonal(s,k):
    lower = Vector((k*2.24,12.161,.907))
    upper = Vector((k*2.499,10.247,2.013))
    mid = mix(lower,upper,.411)
    d = (upper-lower).normalized()
    up = Vector(X).cross(d).normalized()
    side = d.cross(up).normalized()
    # The forward brace is a deep channel with rolled flanges. A small
    # change of section at the central pin keeps each half distinct.
    for a,b,t in ((lower,mid,1.),(mid,upper,.846)):
        axis = (side,up,d)
        # Flanges run down the two long edges of the white web.
        depth = (a-b).length
        origin = mix(a,b,.5)
        block(s,'lining',origin,(.133*t,.028*t,depth-.022),.011,.003,axis)
        for j in SIDES:
            p = origin+side*(j*.071*t)
            block(s,'strut',p,(.026*t,.097*t,depth),.011,.006,axis)
            for f in (.129,.249,.783,.868):
                q = mix(a,b,f)+side*j*(.086*t)
                pin(s,'wheel',q,side,.0085,.006,7)
        for f in (.127,.723):
            block(s,'strut',mix(a,b,f),(.154*t,.089*t,.042),.019,.012,axis)
    for p,r,l in ((lower,.049,.172),(mid,.057,.187),(upper,.054,.197)):
        hinge_bolt(s,p,side,r,l)
    linkage(s,'strut',mid+Vector((0.,.045,.049)),(k*2.33,11.954,1.979),.041)
    hinge_bolt(s,(k*2.319,11.944,1.961),X,.039,.178)
    for r in (-.021,.021):
        p = mid+up*.053+side*r
        d = upper+up*.058+side*r
        flexible(s,[p,mix(p,d,.439)+up*.026,mix(p,d,.859)-up*.049,d],.0078,'wire')
    for i in range(7):
        m = mix(lower,mid,.173+.087*i)+up*.047
        nail(s,'caulk',m,up,.0052)

def main_lines(s,k):
    # The brake lines leave a gentle loop before the torque link.
    for i in range(2):
        a = k*(2.196+.039*i)
        path = bezier((a,12.087,1.93),(a,12.036,1.723),
                      (a,12.136,1.19),(a,12.071,.932),24)
        path += bezier(path[-1],(a,11.991,.824),(a,11.719,.724),
                       (a,11.776,.557),19)[1:]
        path += bezier(path[-1],(a,11.976,.578),(a,12.195,.67),
                       (k*2.349,12.216,.54+i*.043),16)[1:]
        tube(s,'wire' if i else 'hose',path,.0092 if i else .0121,8)
        for j in (2,8,14,20,26,43,49,56):
            p = path[j]
            pin(s,'steel',p,path[j+1]-path[j-1],.015,.018,12)
    point = Vector((2.335*k,12.231,.441))
    for j in range(4):
        a = j*pi/2.+.491
        v = point+Vector((.0,.112*cos(a),.112*sin(a)))
        rod(s,'spun',v,v+Vector((k*.037,.0,.0)),.007,11)
        pin(s,'plug',v,X,.011,.011,6)
    for z in (1.27,1.398,1.642,1.804):
        p = (k*(2.215+.041*(z-.434)),12.115,z)
        block(s,'strut',p,(.169,.033,.024),.007,.003)

def aft_struts(root):
    s = batch()
    for k in SIDES:
        main_knuckle(s,k)
        main_diagonal(s,k)
        main_lines(s,k)
    assemble(s,'main-gear','Main trucks · channel braces, scissor links and pipework')

# Assembly: main_wells
def bay_ceiling(k,x,q,z=.0):
    return (k*x,q,wing_plane(x,q)-.188-z)

def truck_bay(s,k):
    rim = follow(truck_opening(),.052,True)
    upper = [bay_ceiling(k,x,q) for x,q in rim]
    lower = [glove_pt(k,x,q,False) for x,q in rim]
    surface(s,'hatch',[lower,upper],True,flip=k>0,smooth=False)
    ps,tris = constrained(rim,[],[])
    layer(s,'lining',[bay_ceiling(k,x,q) for x,q in ps],tris,k>0,False)
    tube(s,'strut',lower,.012,8,True)
    tube(s,'hatch',upper,.0084,7,True)
    for x,q in rim[::2]:
        nail(s,'plug',glove_pt(k,x,q,False,.013),(0.,.0,-1.),.0048)
    # Small clipped harness bundle across the crown of the well.
    for j in range(5):
        h = .049+.006*j
        dx = .037*j
        p = [bay_ceiling(k,2.196+dx,10.207,h),
             bay_ceiling(k,2.215+dx,10.737,h),
             bay_ceiling(k,2.647+dx*.65,10.554,h),
             bay_ceiling(k,2.576+dx,11.178,h)]
        path = bezier(*p,24)
        path += bezier(path[-1],bay_ceiling(k,2.564+dx,11.449,h),
             bay_ceiling(k,2.418+dx*.5,11.537,h),bay_ceiling(k,2.315+dx*.414,11.856,h),19)[1:]
        tube(s,'wire' if j%3 else 'hose',path,.0082,7)
        for i in (3,9,22,31,38):
            pin(s,'steel',path[i],path[i+1]-path[i-1],.0113,.017,8)
    for q in (10.427,10.831,11.185,11.507,11.75,11.91):
        end = 2.899 if q<11.418 else 2.472
        x0 = 2.098
        p = bay_ceiling(k,(x0+end)*.5,q,.022)
        block(s,'hatch',p,(end-x0,.027,.052),.004,.003)
        for x in seq(x0+.052,end-.051,6):
            nail(s,'wheel',bay_ceiling(k,x,q,.052),(0.,.0,-1.),.008)
    for x in (2.476,2.607,2.743):
        p = bay_ceiling(k,x,11.019,.037)
        block(s,'strut',p,(.037,.727,.041),.009,.006)
    for i in range(4):
        q = 10.749+.189*i
        x = k*2.885
        p = (x,q,2.069)
        block(s,'strut',p,(.029,.036,.126),.006,.002)
        hinge_bolt(s,p,Y,.022,.064)

def wheel_leaf(k,q,h,d=.0):
    # A red lip rolls over the lower inside edge of the open leaf.
    x = loft(q,((10.161,2.619),(10.466,2.804),(10.698,2.869),
              (11.4,2.862),(11.624,2.71),(11.841,2.593)))
    return (k*(x-.491*h-.037*h*h+d),q,2.007-.859*h)

def main_door(s,k):
    table = ((10.217,.108),(10.324,.299),(10.443,.401),(10.664,.419),
             (11.457,.413),(11.624,.392),(11.788,.251))
    qvals = span(10.217,((10.324,6),(10.443,8),(10.664,9),(11.457,24),(11.624,6),(11.788,7)))
    sides = {}
    for inside in (True,False):
        rows = []
        for q in qvals:
            d = -.031 if inside else .0
            rows.append([wheel_leaf(k,q,h,d) for h in seq(.0,loft(q,table),13)])
        surface(s,'hatch' if inside else 'paint',rows,flip=(k<0)!=inside)
        sides[inside] = rows
    for j in (0,-1):
        rows = [sides[inside][j] for inside in (False,True)]
        surface(s,'edge',rows,flip=(k>0)==(j==0))
        rail = [[sides[inside][i][j] for inside in (False,True)] for i in range(len(qvals))]
        surface(s,'stripe' if j else 'lining',rail,flip=(k>0)==(j==-1))
    line = [[wheel_leaf(k,q,loft(q,table)-h,-.032) for h in (.0,.031)] for q in qvals]
    surface(s,'stripe',line,flip=k<0)
    for q in (10.472,10.798,11.102,11.338,11.543):
        p = wheel_leaf(k,q,.071,-.049)
        pin(s,'strut',p,Y,.039,.113,17,.003)
        pin(s,'wheel',p,Y,.028,.134,15,.003)
        linkage(s,'hatch',p,bay_ceiling(k,2.47,q,.049),.017,False)
        a = wheel_leaf(k,q,.106,-.049)
        b = wheel_leaf(k,q,.34,-.049)
        rod(s,'strut',a,b,.017,14)
    for i in range(16):
        q = 10.484+i*.065
        p = wheel_leaf(k,q,.385,.0019)
        nail(s,'patch',p,(k*.85,0.,-.49),.0044)
    # A short second door reaches back to the outboard corner.
    line = [(11.596,2.725,1.995),(11.828,2.634,2.027),
            (12.353,2.493,2.077),(12.61,2.433,1.901),
            (12.551,2.417,1.791),(11.944,2.536,1.798)]
    edge = [(k*x,q,z) for q,x,z in line]
    extrude(s,'hatch',edge,(k*.027,.0,.0))
    tube(s,'stripe',edge[3:],.009,8)
    for q in (11.941,12.201):
        pin(s,'hatch',(.0+k*(2.529-.21*(q-11.941)),q,2.014),Y,.024,.176,14,.003)

def main_wells(root):
    s = batch()
    for k in SIDES:
        truck_bay(s,k)
        main_door(s,k)
    assemble(s,'main-wells','Enamel wells · folded door lips and overhead looms')

# Assembly: undernose
def chin_sections(q):
    data = ((1.985,.284,1.266,.134),(2.194,.29,1.27,.147),
        (2.461,.303,1.284,.162),(2.784,.29,1.31,.164),
        (3.077,.224,1.377,.117),(3.261,.153,1.443,.049))
    return tuple(loft(q,data,k) for k in (1,2,3))

def chin_arc(q,a,h=.0):
    w,c,r = chin_sections(q)
    u,v = oval_pair(a,2.93)
    return ((u*2.-1.)*w+h*cos(a),q,c+(v*2.-1.)*r+h*sin(a))

def dual_windows(s):
    angles = seq(.0,tau,72)[:-1]
    rings = [[chin_arc(q,a) for a in angles] for q in seq(1.985,3.261,59)]
    surface(s,'light',rings,True,True)
    poly(s,'paint',rings[0])
    poly(s,'paint',rings[-1],True)
    # The long upper shoe follows the warm-grey underside.
    shoe = []
    for q in seq(2.103,3.274,33):
        w = loft(q,((2.103,.117),(2.451,.209),(3.118,.218),(3.274,.146)))
        c = floor(q,.0)[2]-.027
        shoe.append([(w*signpow(cos(a),.695),q,c+.083*signpow(sin(a),.731))
                for a in seq(0.,tau,29)[:-1]])
    surface(s,'paint',shoe,True,True)
    poly(s,'paint',shoe[0])
    poly(s,'paint',shoe[-1],True)
    # Large smooth glazed dome and the separate recessed, blue-coated pane.
    for k in SIDES:
        x = k*.144
        center = (x,0.,1.273)
        profile = [(1.911,.112),(1.919,.121),(1.931,.129),(1.984,.135),
                (2.208,.141),(2.318,.144),(2.408,.139)]
        revolve(s,'edge',center,Y,profile,56,True)
        for q,r in ((1.934,.129),(2.239,.143)):
            torus(s,'metalrim',(x,q,1.273),Y,r,.0039,56,6)
        if k>0:
            cap = [(1.918-.117*cos(a),.122*sin(a)) for a in seq(.012,pi/2,26)]
            revolve(s,'mirror',center,Y,cap,64,True)
            torus(s,'tip',(x,1.912,1.273),Y,.122,.0062,54,8)
        else:
            pin(s,'metalrim',(x,1.912,1.273),Y,.109,.016,43,.004)
            pin(s,'joint',(x,1.902,1.273),Y,.101,.008,44)
            cap = [(1.902-.024*cos(a),.092*sin(a)) for a in seq(.021,pi/2,14)]
            revolve(s,'sapphire',center,Y,cap,52,True)
            torus(s,'graphite',(x,1.897,1.273),Y,.093,.0053,48,6)
            cap2 = [(1.893-.028*cos(a),.098*sin(a)) for a in seq(.018,pi/2,13)]
            revolve(s,'lens',center,Y,cap2,56)
    for q in (2.323,2.381,2.986):
        tube(s,'caulk',[chin_arc(q,a,.0017) for a in angles],.0036,6,True)
    for k in SIDES:
        a = pi*.5-k*1.219
        rail = [chin_arc(q,a,.0012) for q in seq(2.401,3.107,28)]
        tube(s,'caulk',rail,.004,7)
        for i in range(15):
            q = 2.431+.043*i
            nail(s,'drain',chin_arc(q,a+.078*k,.0021),(k,0.,.161),.0032,7)

def chin_tab(s):
    # Lower tapered fairing and a tiny dark-red window.
    sections = ((2.173,.061,1.086),(2.221,.111,1.034),
             (2.274,.126,1.012),(2.471,.117,1.015),
             (2.58,.103,1.041),(2.862,.052,1.134),(3.08,.014,1.289))
    rows = []
    for q in seq(2.173,3.08,36):
        r = loft(q,sections)
        z = loft(q,sections,2)
        high = chin_sections(q)[1]-.018
        row = []
        for a in seq(.0,tau,35)[:-1]:
            u,v = oval_pair(a,3.954)
            row.append((r*(u*2.-1.),q,mix(z,high,v)))
        rows.append(row)
    surface(s,'paint',rows,True,True)
    poly(s,'edge',rows[0])
    poly(s,'paint',rows[-1],True)
    pin(s,'tip',(0.,2.167,1.106),Y,.032,.035,18,.004)
    bead(s,'ruby',(.0,2.151,1.106),(.024,.013,.024),16,7)
    torus(s,'caulk',(.0,2.196,1.12),Y,.042,.0044,24,7)

def undernose(root):
    s = batch()
    dual_windows(s)
    chin_tab(s)
    assemble(s,'chin','Chin fairing · round smoke lens and recessed teal port')

# Assembly: roundels
def diagonal(k,x,y,h):
    # The blue sash spills off the hood rail and rolls under the belly.
    # Its centreline is traced by the stars. Avoid straight projections
    # on the underside where the curvature turns through more than 90°.
    t = y/.805
    q = loft(t,((.741,4.426),(.923,4.527),(1.266,4.785),
        (1.613,5.224),(1.852,5.535),(2.05,5.797),(2.293,6.049),
        (2.59,6.339),(2.861,6.534),(pi,6.722)))
    q += x
    arc = mix(shoulder(q)[-1]+.006,pi,(t-.741)/(pi-.741))
    return shell(k,q,arc,h)

def roundels(root):
    s = batch()
    for k in SIDES:
        for color,a,b in (('golden',-.147,-.13),('blue',-.13,.13),('golden',.13,.147)):
            rows = []
            for y in seq(.805*.741,.805*pi,119):
                rows.append([diagonal(k,x,y,.0031) for x in seq(a,b,9)])
            surface(s,color,rows,flip=k>0)
        for t in (.919,1.248,1.877,2.089,2.325,2.558,2.799):
            slope = .55 if t<1.5 else .74
            for color,strip in enamel([('golden',star_xy(0.,0.,.064))],.023):
                path = []
                for u,v in strip:
                    x = u+v*slope*1.25
                    path.append(diagonal(k,x,t*.805-v,.0046))
                poly(s,color,path,k<0)
        for key,strip in stars_bars(.335,.022):
            pts = [flank(k,5.216+x,2.223+.017*x+y,.0073) for x,y in strip]
            poly(s,key,pts,k<0,True)
        flank_code(s,'ink',k,'213',2.478,2.221,.51,.258,.177*k)
    assemble(join_surface(s),'roundel','National insignia · VF-213 sash, gold piping and modex')

# Assembly: access_markings
def rescue_legend(s,k):
    # Shallow painted warning panels, including the angled rescue arrow.
    for q,z,w,h in ((3.723,1.856,.329,.145),(4.018,1.848,.119,.149),
                    (6.978,1.901,.429,.221)):
        flank_patch(s,'yellow',k,plaque(q,z,w,h))
        if w>.161:
            line = ['CAUTION','CANOPY','JETTISON','KEEP CLEAR']
            for i,text in enumerate(line):
                flank_code(s,'ink',k,text,q,z+(.313-.208*i)*h,
                           (.067*len(text)+.117)*w,.137*h,.0,.0053)
        else:
            flank_code(s,'ink',k,'PULL',q,z,.078,.027)
    p = [(3.541,2.373),(3.619,2.42),(3.939,2.022),
         (3.964,2.044),(3.981,1.939),(3.865,1.955),(3.901,1.984)]
    flank_patch(s,'yellow',k,p)
    for strip in stencil('RESCUE',.314,.04,False,.0,.016):
        coords = []
        for x,y in strip:
            q = 3.727+.606*k*x+.796*y
            z = 2.208-.796*k*x+.606*y
            coords.append(flank(k,q,z,.006))
        poly(s,'ink',coords)
    # Ejection seat warning triangles, with the small white centre legend.
    centers = (5.661,6.853) if k>0 else (5.661,)
    for q in centers:
        z = seat_z(q)-.095
        flank_patch(s,'stripe',k,[(q-.102,z+.048),(q+.102,z+.048),(q,z-.124)])
        flank_code(s,'white',k,'DANGER',q,z+.019,.142,.02)
        flank_code(s,'white',k,'SEAT',q,z-.01,.073,.015)
    for q in (2.841,3.321):
        z = 2.013+.012*(q-2.82)
        flank_patch(s,'fresh',k,plaque(q,z,.458,.113))
        for v in (-1,1):
            r = q+v*.099
            flank_patch(s,'seal',k,plaque(r,z,.182,.056),.0061)
            flank_patch(s,'phosphor',k,plaque(r,z,.169,.043),.0076)
    # Small sample colour chip and maintenance codes near the radome.
    flank_patch(s,'fresh',k,plaque(1.811,2.076,.199,.081),.0023)
    if k>0:
        for j,t in enumerate(('F-14D','BUNO 164602','VF-213')):
            flank_code(s,'stage',k,t,2.972,2.295-.044*j,.023*len(t),.025)

def access_markings(root):
    s,g = batch(),batch()
    for k in SIDES:
        rescue_legend(s,k)
        # Generic crew positions stand in for personal names on the sills.
        for q,label in ((4.584,'PILOT'),(6.429,'RIO')):
            for name,t in ((label,.29),('BLACK LIONS',.54)):
                for strip in stencil(name,.027*len(name),.033,False,.136):
                    poly(g,'golden',[hood_rail(k,q+k*x,t-y/.182,.0036) for x,y in strip])
    assemble(s,'placards','Rescue triangles · access signs and paired formation strips')
    assemble(g,'crew-cards','Crew stations · gold on blue',None,component('hood-frame'))

# Assembly: nacelle_codes
def intake_skin(k,q,z,d):
    if q>=9.133:
        return pod_point(k,q,z,d)
    # Interpolate the actual two rails of the transition. These converge
    # non-linearly at the canted lip, so a planar sticker would float.
    lo,hi = -.794,.809
    for _ in range(14):
        a = (lo+hi)*.5
        u,v = oval_pair(a,16.2 if a<.0 else 25.2)
        a0,y,h = mouth(1,u,v)
        a1,b,g = pod_at(1,9.133,a)
        t = (q-y)/(b-y)
        if mix(h,g,t)>z:
            hi = a
        else:
            lo = a
    return (k*(mix(a0,a1,t)+d),q,z)

def intake_flash(s,k):
    def line(x,z):
        return 8.917-2.508*(z-1.404)/1.091+x
    # Two tapered arms meet on the aft body. Type follows each arm.
    code = [(line(.052,2.105),2.105),(9.538,1.634),
         (line(.044,1.458),1.458),(line(.046,1.514),1.514),
         (9.122,1.632),(line(.051,2.03),2.03)]
    for key,cell in enamel([('stripe',code)],.026):
        poly(s,key,[intake_skin(k,q,z,.0059) for q,z in cell],k<0)
    for name,q,z,angle,w,key in (('JET',8.826,1.735,-.206,.15,'white'),
             ('INTAKE',8.971,1.516,.237,.235,'white'),
             ('DANGER',8.711,1.64,-.038,.291,'stripe')):
        for p in stencil(name,w,.039,False):
            pts = []
            for x,y in p:
                u = k*x*cos(angle)-y*sin(angle)
                v = k*x*sin(angle)+y*cos(angle)
                pts.append(intake_skin(k,q+u,z+v,.0074))
            poly(s,key,pts)

def nacelle_codes(root):
    s = batch()
    for k in SIDES:
        intake_flash(s,k)
        # Red service band running over the cylindrical flank.
        rows = []
        for t in seq(-1.503,1.384,93):
            rows.append([pod_at(k,q,t,.0038) for q in (14.623,14.684)])
        surface(s,'stripe',rows,flip=k<0)
        for text,q,z,w,h in (('NAVY',14.557,1.324,.976,.293),
                      ('F-14D',16.139,1.349,.222,.054),
                      ('164602',16.139,1.27,.411,.071),
                      ('VF-213',16.171,1.202,.225,.034),
                      ('BLACK LIONS',16.153,1.154,.313,.032)):
            for p in stencil(text,w,h,False,-.051*k,.024):
                path = [pod_point(k,q+k*x,z+y-.012*k*x,.0068) for x,y in p]
                poly(s,'ink' if h>.035 else 'stripe',path)
        # Paired formation strips are slightly forward of the band.
        for q in (14.269,14.503):
            for key,w,h,d in (('drain',.219,.079,.0041),('phosphor',.204,.064,.0054)):
                rows = []
                for t in seq(.232-h*.683,.232+h*.683,6):
                    rows.append([pod_at(k,y,t,d) for y in (q-.5*w,q+.5*w)])
                surface(s,key,rows,flip=k<0)
    assemble(join_surface(s),'pod-codes','Squared NAVY codes · serials, formation panels and intake chevrons')

# Assembly: underbody
def route_size(q):
    # Paired long cheek fairings aft of the nose bay. The upper lip rolls
    # under the fuselage. The lower fairing has a fuller triangular chin.
    points = ((5.232,.508,.028,1.536,1.549,.018),(5.347,.514,.052,1.469,1.573,.021),
       (5.889,.524,.071,1.241,1.593,.065),(6.467,.534,.079,1.145,1.605,.117),
       (6.912,.536,.088,1.151,1.616,.129),(7.46,.54,.091,1.281,1.63,.132),
       (8.027,.559,.103,1.324,1.677,.163),(8.636,.56,.114,1.328,1.683,.153),
       (9.152,.56,.102,1.421,1.692,.07),(9.483,.565,.071,1.607,1.675,.011))
    return [loft(q,points,i) for i in range(1,6)]

def route_pt(k,q,t,d=.0):
    x,r,z,peak,w = route_size(q)
    u = signpow(cos(t),.44)
    v = signpow(sin(t),.44)
    shoulder_z = peak-w
    upper = fade(v,.714,.964)
    offset = u*(r+upper*.031)+.022*v
    h = mix(z,shoulder_z,.5+.5*v)+w*upper
    return (k*(x+offset+d*cos(t)),q,h+d*sin(t))

def bridge(s,k):
    # The narrow splitter forms a dark V between the inlet and fuselage.
    # A shallow web closes the view through the root from astern.
    loops = []
    for t in seq(.229,1.,37):
        x,q,z = mouth(1,.0,t)
        inner = flank(1,q,max(1.599,z))[0]-.019
        inside = max(.537,min(.886,inner))
        d = .071-.041*t
        p = [(k*inside,q+d,z),(k*(x-.012),q+d,z),
             (k*(x+.011),q+.183,z),(k*(x-.005),q+.274,z),
             (k*(inside-.03),q+.427,z+.004)]
        loops.append(p)
    surface(s,'mesh',loops,True,k<0,False)
    poly(s,'stage',loops[0],k>0)
    for t in (.224,.556,.878):
        a,b = loops[round(36*t)][:2]
        tube(s,'steel',[Vector(p)-Vector((0.,.007,.0)) for p in (a,b)],.0055,8)
    # Rounded amber-brown cuff under the short leading lip.
    rows = []
    for t in seq(.0,1.,32):
        x = 1.68+.109*t
        q = 6.366+.341*t
        z = 2.486-.008*t
        r = .057*loft(t,((.0,.071),(.123,.619),(.336,.933),(.61,1.),(1.,.074)))
        rows.append([(k*(x+r*cos(a)),q,z+.611*r*sin(a)) for a in seq(.0,tau,32)[:-1]])
    surface(s,'gold',rows,True,k>0)
    for i in range(2):
        s0 = []
        for t in seq(.09,.879,21):
            a = Vector(mouth(k,t,.9999))
            b = Vector((k*1.733,9.133,2.429))
            b.x = k*(.905+1.054*t)
            s0.append([mix(a,b,h) for h in (.019+i*.049,.033+i*.049)])
        surface(s,'seal',s0,flip=k>0)

def underbody(root):
    s = batch()
    for k in SIDES:
        qs = span(5.232,((5.539,11),(5.889,15),(6.517,19),(7.431,27),(8.636,28),(9.483,24)))
        theta = seq(.0,tau,56)[:-1]
        rows = [[route_pt(k,q,t) for t in theta] for q in qs]
        surface(s,'light',rows,True,k>0)
        for i in (0,-1):
            poly(s,'patch',rows[i],(k>0)!=(i==0))
        for q in (5.782,6.961,7.24,8.69):
            rows = [[route_pt(k,a,t,.0018) for t in theta] for a in (q-.003,q+.003)]
            surface(s,'caulk',rows,True,k>0)
        for q in seq(5.584,8.816,38):
            nail(s,'steel',route_pt(k,q,.591,.0035),(k,.0,.141),.0042)
        # Upper fillet joins the fuselage inboard of both intake mouths.
        top = []
        for q in qs[11:]:
            x,r,z,peak,w = route_size(q)
            top.append([route_pt(k,q,.698),route_pt(k,q,1.134),
                 (k*(x+.071),q,peak+.035),(k*(x-.03),q,peak+.044)])
        surface(s,'paint',top,flip=k>0)
        bridge(s,k)
    assemble(s,'underbody','Lower edge fairings · folded lips and inlet splitter webs')

# Assembly: forebody
def probe_disk(s,k,q,z,r):
    p = Vector(flank(k,q,z))
    u = Vector((k*.955,.032,-.282))
    pin(s,'steel',p+u*.002,u,r+.006,.012,32,.004)
    pin(s,'stage',p+u*.009,u,r,.009,32,.003)
    pin(s,'plug',p+u*.013,u,r*.489,.007,24,.002)
    a,b,c = basis(u)
    for t in seq(.0,tau,10)[:-1]:
        nail(s,'steel',p+u*.014+(cos(t)*a+sin(t)*b)*r*.785,u,.0038)
    out = p+u*.092
    rod(s,'black',p,out,.0128,16,.001,.0089)
    rod(s,'spun',out,out-Vector((.0,.155,.0)),.0084,16,.001,.0061)
    rod(s,'alloy',out-Vector((.0,.148,.0)),out-Vector((.0,.221,.0)),.0064,13,.001,.003)

def vane(s,k,q,z,kind):
    # Short stand-offs and metal tabs on the cheek at three different levels.
    p = Vector(flank(k,q,z))
    tilt = .063 if not kind else .639
    u = Vector((k*cos(tilt),-.021,sin(tilt)))
    out = p+u*(.109 if not kind else .085)
    pin(s,'patch',p+u*.002,u,.048 if not kind else .026,.012,24,.002)
    rod(s,'stage',p+u*.004,out,.0135,21,.003,.0091)
    if not kind:
        rod(s,'steel',out+Vector((.0,.088,.0)),out-Vector((.0,.147,.0)),.0117,19,.002,.0052)
        screw = [(-.041,-.006),(.009,-.016),(.111,-.013),(.092,.008),(.014,.012)]
        pts = [out+Vector((.0,y,h)) for y,h in screw]
        extrude(s,'spun',pts,(.0051*k,.0,.0))
    else:
        pin(s,'ink',out,X,.0161,.065,16,.002)
        rod(s,'ink',out,out+Vector((.0,.083,.014)),.0094,18,.002,.0151)
        torus(s,'steel',out+Vector((.0,.053,.009)),Y,.012,.0022,16,7)

def blister(s,q,z,length,r):
    # Closed port-side fairing. The shallow inset is dark enamel.
    base = Vector(flank(1,q,z))
    def at(f,a):
        h = loft(f,((-.033,-.03),(.0,.012),(.069,.021),(.235,.027),(.45,.009),
                   (.723,-.003),(1.,-.029)))
        b = loft(f,((-.033,.818),(.0,.993),(.081,1.),(.43,.868),(.881,.421),(1.,.063)))
        j = q+f*length
        w = z-.097*f
        x = flank(1,j,w)[0]
        return Vector((x+h+r*b*cos(a),j,w+r*b*sin(a)))
    rows = [[at(f,a) for a in seq(.0,tau,45)[:-1]] for f in span(-.033,((.0,4),(.097,5),(.847,28),(1.,11)))]
    surface(s,'light',rows[4:],True,True)
    surface(s,'spun',rows[:5],True,True)
    poly(s,'pipe',rows[0])
    tube(s,'spun',rows[0],.0068,8,True)
    ring = [at(.047,a) for a in seq(-1.275,1.551,27)]
    tube(s,'caulk',ring,.003,7)
    p = base+Vector((.016,-length*.033-.003,.0))
    pin(s,'void',p,Y,r*.739,.007,38,.0014)

def port_trim(s):
    p = [(2.316,1.762),(2.587,1.725),(2.665,1.919),(2.317,1.947)]
    flank_patch(s,'liner',1,p,.0029)
    contour(s,'seal',1,p,.0057,.0042,True)
    blister(s,2.562,1.815,1.141,.098)
    blister(s,4.124,1.712,.57,.077)
    # Dark stencilled cut-outs along the lower forward shell.
    for p in [[(3.304,1.836),(3.476,1.891),(3.454,1.793)],
              [(3.379,1.631),(3.541,1.673),(3.438,1.588)],
              [(4.584,1.726),(4.814,1.722),(4.672,1.619),(4.475,1.617)]]:
        flank_patch(s,'stage',1,p,.0033)
        contour(s,'patch',1,p,.012,.0047,True)
    for q in (2.713,2.945):
        cols = []
        for t in seq(2.594,2.724,12):
            cols.append([shell(1,q+h,t,.0036) for h in (-.068,.068)])
        surface(s,'boot',cols,flip=True)
        for j in range(5):
            rail = [shell(1,q-.052+.026*j,t,.0051) for t in seq(2.605,2.716,9)]
            tube(s,'stage',rail,.0051,7)
    for i in range(6):
        q = 2.919+.033*i
        contour(s,'mesh',1,[(q,2.389),(q+.025,2.494)],.019,.003)
        contour(s,'band',1,[(q+.011,2.389),(q+.036,2.494)],.007,.004)

def forebody(root):
    s = batch()
    port_trim(s)
    for k in SIDES:
        probe_disk(s,k,4.593,1.976,.042)
        vane(s,k,4.032,2.179,0)
        if k<0:
            vane(s,k,5.213,2.574,1)
    assemble(s,'cheeks','Cheek fairings · circular covers, vents and indicator vanes')

# Assembly: forward_panels
def side_panel(s,k,points,rivets=False,latch=False,dark=False):
    contour(s,'drain' if dark else 'caulk',k,points,.0054 if dark else .0039,.0016,True)
    if rivets:
        # Offset the fasteners towards the panel centre. Keep them out of
        # the ink, which is a separate, slightly higher conforming surface.
        q = sum(a for a,b in points)/len(points)
        z = sum(b for a,b in points)/len(points)
        for i,(x,y) in enumerate(follow(points,.092,True)):
            a,b = mix(x,q,.078),mix(y,z,.076)
            flank_stud(s,'steel' if i%5 else 'caulk',k,a,b,.0048,i%6==1)
    if latch:
        for i in (-1,1):
            q = sum(a for a,b in points)/len(points)
            z = min(b for a,b in points)
            x = q+i*.094
            p = plaque(x,z+.048,.047,.026)
            contour(s,'drain',k,p,.004,.0022,True)
            flank_stud(s,'steel',k,x,z+.046,.0078,True)

def forward_panels(root):
    s = batch()
    for k in SIDES:
        ring = [(2.302,2.39),(2.427,2.516),(3.741,2.611),(3.784,2.493),
                (3.664,2.487),(3.619,2.426)]
        if k<0:
            side_panel(s,k,ring,True,False,True)
        for i,(a,b,t,h,l) in enumerate(((2.251,2.839,2.366,2.082,.056),
                    (2.862,3.121,2.406,2.116,.073),(3.126,3.58,2.43,2.069,.038),
                    (3.682,4.283,2.415,2.067,.031),(4.32,4.958,2.57,2.059,.022),
                    (4.972,5.562,2.609,2.107,.053),(5.618,6.103,2.484,2.11,.053),
                    (6.116,6.559,2.481,2.214,.028),(6.562,7.486,2.469,1.747,.023))):
            p = [(a,h),(b,h+.017),(b-l,t+.013),(a-l,t)]
            side_panel(s,k,p,True,i in (3,6),i in (4,8))
        for a,b,z,h in ((2.612,3.613,2.118,1.908),(3.722,4.088,2.062,1.92),
                        (4.132,4.738,2.037,1.719),(4.749,5.423,2.048,1.681),
                        (5.771,6.457,2.103,1.716),(6.02,6.498,2.686,2.515)):
            side_panel(s,k,[(a,z),(b,z+.009),(b,h),(a+.043,h-.007)],True)
        side_panel(s,k,[(3.878,2.068),(4.136,2.081),(4.165,2.277),
                          (3.896,2.273)],False,False,True)
        side_panel(s,k,[(2.295,1.983),(2.362,1.795),(2.498,1.751),
                          (2.577,1.926),(2.571,1.993)])
        for q in (2.316,2.677,3.582,4.098,4.779,5.668,6.567,7.316):
            t = asin((floor_cut(q)/width(q))**(1./slice_at(q)[-1]))
            a = shoulder(q)[-1]+.038
            b = pi-t if BAY0<q<BAY1 else pi
            for left,right in ((a,1.273),(1.826,b)):
                rows = [[shell(k,y,t,.0013) for y in (q-.0022,q+.0022)] for t in seq(left,right,36)]
                surface(s,'caulk',rows,flip=k>0)
            for theta in seq(a+.018,1.231,6)+seq(1.854,b-.068,10):
                x,y,z = shell(k,q-.019,theta,.0023)
                nail(s,'steel',(x,y,z),(k*sin(theta),.0,cos(theta)),.0046)
        # Paired shallow fastener lines immediately under the cockpit lip.
        for dy in (.028,.098):
            for i,q in enumerate(seq(4.296,7.793,66)):
                flank_stud(s,'steel',k,q,seat_z(q)-dy,.0044,i%7==3)
    assemble(s,'cheek-panels','Forward inspection panels · catches and flush fasteners')

# Assembly: glove_knuckles
def glove_blister(k,x,a,d=.0):
    profile = ((3.019,10.404,.156,.161),(3.081,10.416,.169,.159),
               (3.168,10.459,.161,.139),(3.234,10.502,.143,.121),
               (3.276,10.541,.125,.111),(3.357,10.612,.101,.088),
               (3.443,10.671,.076,.054),(3.489,10.697,.046,.032),
               (3.511,10.708,.018,.013),(3.515,10.709,.004,.003))
    q,r,h = (loft(x,profile,j) for j in (1,2,3))
    return (k*x,q+(r+d)*cos(a),wing_plane(x,q)+.018+(h+d)*sin(a))

def glove_cap(s,k):
    # Rounded fairing immediately in front of the wing pivot. The trailing
    # fillet stops short of the moving cap even at intermediate sweeps.
    a = 3.019
    ts = seq(.0,tau,49)[:-1]
    for b,n,key in ((3.142,11,'paint'),(3.201,6,'edge'),(3.212,3,'drain'),
             (3.379,14,'fresh'),(3.491,13,'light'),(3.515,9,'light')):
        rows = [[glove_blister(k,x,t) for t in ts] for x in seq(a,b,n)]
        surface(s,key,rows,True,k<0)
        a = b
    poly(s,'light',rows[-1],k<0)
    for t in (.0,pi):
        tube(s,'caulk',[glove_blister(k,x,t,.003) for x in seq(3.167,3.508,29)],.0036,7)
    for t in seq(.34,2.94,8):
        p = glove_blister(k,3.174,t,.0034)
        nail(s,'steel',p,(k*.416,cos(t),sin(t)),.0036)

def rim_point(k,q,t,d=.0):
    # Signed arc distance around the nose bead; the forwardmost station
    # is denser so a close view does not show a hard centre seam.
    r = t*t*.291
    x = glove_width(q)-r
    z = glove(x,q,t>=.0)
    scale = max(.18,cos(t*1.562))
    return (k*(x+d*scale),q-.395*scale*d,z+d*sin(t*1.562))

def lens_pair(s,k):
    for j in (-1,1):
        # Small, rounded triangular navigation lenses on either side of
        # the perforated rolled edge. The inner glass sits in a dark seal.
        t = .465*j
        for label,height,w in (('seal',.0039,1.),('ruby' if k>0 else 'green',.0067,.78)):
            rows = []
            for u in seq(.0,1.,14):
                row = []
                for v in seq(.0,1.,12):
                    q = 8.247+w*(u-.5)*.206
                    b = t+w*(v-.5)*(1.-.665*u)*.235
                    bulge = .0063*sin(pi*u)*sin(pi*v) if height>.004 else .0
                    row.append(rim_point(k,q,b,height+bulge))
                rows.append(row)
            surface(s,label,rows,flip=k>0)
    # Individually inset perforations rather than a grain texture.
    for v in range(4):
        t = -.127+.08*v
        for n in range(27):
            q = 7.654+.028*n+.014*(v%2)
            p = Vector(rim_point(k,q,t,.0027))
            du = Vector(rim_point(k,q,t+.012,.0027))-p
            dv = Vector(rim_point(k,q+.013,t,.0027))-p
            normal = -k*du.cross(dv)
            nail(s,'stage',p,normal,.0071,9)
    for q in (7.594,8.479,9.271,9.714,10.124):
        seam = [rim_point(k,q,t,.0015) for t in seq(-.814,.827,32)]
        tube(s,'caulk',seam,.0027,6)

def glove_knuckles(root):
    s = batch()
    for k in SIDES:
        glove_cap(s,k)
        lens_pair(s,k)
    assemble(join_surface(s),'knuckle-caps','Fixed knuckles · perforated rolled edges and lens pairs')

# Assembly: floating_seals
def folded_apron(k,q,v,h=.0):
    # A closed, pleated visual surrogate for the compressible root seal.
    # The strip tapers over the side of the fixed gasket. On the model it
    # slides under the upper lip as the sweep increases.
    x = glove_width(q)-.086
    width = .023+.082*fade(q,12.165,12.551)*fade(q,13.537,13.163)
    z0 = wing_plane(x,q)
    along = (q-12.171)/(13.507-12.171)
    pleat = .5-.5*cos(2.*pi*along*23.)
    a = (.004+.012*pleat)*sin(v*pi)
    u = width*(.115*v+.885*sin(v*pi*.664))+h-a
    top = .143-.037*fade(q,13.163,13.514)
    bottom = -.094+.048*fade(q,13.046,13.476)
    z = z0+mix(top,bottom,v)+.016*sin(v*pi)
    return (k*(x+u),q+.473*u,z)

def floating_seals(root):
    for k in SIDES:
        s = batch()
        qs = seq(12.171,13.507,23*8)
        contours = []
        for q in qs:
            row = [folded_apron(k,q,v) for v in seq(.0,1.,14)]
            row.extend([folded_apron(k,q,v,-.017) for v in seq(1.,.0,8)])
            contours.append(row)
        surface(s,'patch',contours,True,k<0)
        for i in (0,-1):
            poly(s,'drain',contours[i],(k<0)==(i==0))
        for v in (.095,.897):
            rail = [folded_apron(k,q,v,.0024) for q in qs]
            tube(s,'caulk',rail,.0048,8)
        at = (k*(glove_width(12.195)-.086),12.195,wing_plane(2.712,12.195))
        o = assemble(s,'root-bellows',named(k)+' compliant sweep seal · sliding pleat approximation',at)
        joint(o,'sweep',Z,-26.174*k,(-.782*k,-1.129,.008))

# Assembly: dorsal_details
def scoop(s,k):
    # Wing-root dorsal exit, with a chamfered, raised cowling. The closed
    # dark recess is sculpted from the top surface of the glove.
    def point(u,v,h):
        q = mix(9.819,10.489,v)+.028*u
        x = .917+.549*u-.007*v
        curve = (.095+.019*u+.022*sin(pi*u))*v**1.75
        r = .002+curve+h
        return dorsal_skin(k,x,q,r)
    for h,col in ((.004,'paint'),(-.006,'graphite')):
        rows = [[point(u,t,h) for u in seq(.0,1.,23)] for t in seq(.0,1.,31)]
        surface(s,col,rows,flip=(k<0)==(h>.0))
    for u in (.0,1.):
        rows = []
        for f in seq(.0,1.,21):
            q = point(u,f,.004)
            rows.append([q,dorsal_skin(k,abs(q[0]),q[1],-.008)])
        surface(s,'patch',rows,flip=(k>0)!=(u>.5))
    tube(s,'metalrim',[point(u,1.,.0) for u in seq(.0,1.,35)],.0068,8)
    rows = []
    for u in seq(.0,1.,32):
        p = point(u,.943,-.003)
        rows.append([dorsal_skin(k,abs(p[0]),p[1],-.009),p])
    surface(s,'void',rows,flip=k<0)
    for h in (.032,.056):
        rail = [point(t,.954,-h) for t in seq(.009,.991,19)]
        tube(s,'mesh',rail,.0042,7)
    rows = []
    for v in seq(.0,1.,25):
        row = []
        for u in seq(.0,1.,9):
            x = .737+u*.153
            q = 9.267+.461*v+.034*u
            row.append(dorsal_skin(k,x,q,.0063))
        rows.append(row)
    surface(s,'void',rows,flip=k<0)
    for row in rows[2::4]:
        tube(s,'mesh',row,.0033,6)
    upper_line(s,k,'drain',[(.717,9.23),(.906,9.279),(.906,9.768),(.717,9.744)],.007,.004,True)

def stiffener(s,k,x,a,b,h):
    # Shallow swept section with a fine tapered foot and cap.
    qs = steps(a,b,58)
    rows = []
    for q in qs:
        f = (q-a)/(b-a)
        r = .12+.88*sqrt(min(1.,(1.-abs(2.*f-1.)**7)))
        z = h*loft(f,((.0,.032),(.13,.479),(.411,.845),(.859,1.),(1.,.762)))
        row = []
        for t,y in ((-1.,-.022),(-.88,.074),(-.421,.231),
                    (-.121,.899),(-.073,.99),(.0,1.),(.073,.99),
                    (.121,.899),(.421,.231),(.88,.074),(1.,-.022)):
            row.append(dorsal_skin(k,x+.077*t*r,q,.002+z*y))
        rows.append(row)
    surface(s,'paint',rows,flip=k<0)
    poly(s,'patch',rows[-1],k<0)
    rail = [row[5] for row in rows]
    tube(s,'edge',rail,.0032,7)
    for j in (-1,1):
        verts = [row[1 if j<0 else -2] for row in rows]
        tube(s,'drain',verts,.0032,7)
        for pt in verts[9:-8:4]:
            nail(s,'steel',Vector(pt)+Vector(Z)*.0019,Z,.0054,8)

def tread(s,k):
    # Soft charcoal deck strips with a fine broken border.
    rows = []
    for q in seq(6.727,8.736,65):
        rows.append([glove_pt(k,x,q,True,.0036) for x in seq(1.026,1.412,21)])
    surface(s,'walk',rows,flip=k<0)
    for row in rows[2::5]:
        tube(s,'stage',row,.002,6)
    upper_line(s,k,'seal',plaque(1.219,7.731,.399,2.028),.0063,.0041,True)
    for q in (7.282,8.415):
        for p in stencil('NO STEP',.308,.047,False):
            pts = [glove_pt(k,1.618+k*x,q+.26+k*y,True,.0057) for x,y in p]
            poly(s,'stage',pts)

def dorsal_details(root):
    s = batch()
    for k in SIDES:
        scoop(s,k)
        stiffener(s,k,1.074,11.514,13.595,.127)
        stiffener(s,k,2.081,10.558,12.717,.126)
        tread(s,k)
    assemble(join_surface(s),'dorsal-lips','Dorsal louvres · raised lips, long fillets, non-slip treads')

# Assembly: wing_surfaces
def slat_line(x):
    return swing_nose(x)+mix(.403,.206,clamp((x-3.422)/(9.103-3.422)))

def trailing_line(x):
    return loft(x,((3.754,13.194),(4.278,13.417),(4.694,13.514),
                  (6.986,13.738),(9.033,13.948)))

def cap_strip(s,k,up):
    # Tapered leading slat, with its own aluminium wrapped nose.
    xs = seq(3.451,9.073,136)
    c = 1 if up else -1
    for key,a,b,d in (('band',.0,.061,.0025),('edge',.061,1.,.0025)):
        rows = []
        for x in xs:
            front = swing_nose(x)
            rear = slat_line(x)
            line = []
            for f in steps(a,b,13):
                q = mix(front,rear,f)
                line.append(sweep_point(k,x,q,up,d+.0019*sin(pi*f)))
            rows.append(line)
        surface(s,key,rows,flip=(k>0)==up)
    sweep_line(s,'seal',k,[(x,slat_line(x)) for x in xs],up,.012,.0041)
    sweep_line(s,'caulk',k,[(x,slat_line(x)+.032) for x in xs],up,.005,.0023)
    for x in (3.467,6.427,9.034):
        pts = [(x,swing_nose(x)+.013),(x-.018,slat_line(x)+.021)]
        sweep_line(s,'drain',k,pts,up,.006,.005)
    for x in (3.997,4.713,5.617,6.376,7.135,8.011,8.848):
        pts = [(x+u,swing_nose(x+u)+v) for u,v in
              ((-.074,.027),(-.074,.129),(.074,.129),(.074,.027))]
        sweep_line(s,'drain',k,pts,up,.006,.0056,True)
        for j in (-1,1):
            a = x+j*.049
            p = sweep_point(k,a,swing_nose(a)+.093,up,.0056)
            nail(s,'steel',p,(.0,.0,c),.0047)
    for x in seq(3.58,9.033,101):
        p = sweep_point(k,x,slat_line(x)-.023,up,.0054)
        nail(s,'steel',p,(.0,.0,c),.0049)

def movable_panels(s,k,up):
    # The narrow chevrons ahead of the trailing lip and the overlapping
    # rectangular inspection panels change chord toward the tip.
    c = 1 if up else -1
    cols = [3.811,4.109,4.804,5.639,6.48,7.312,8.169,9.018]
    for i,(a,b) in enumerate(zip(cols,cols[1:])):
        rows = []
        for x in seq(a,b,13):
            nose = trailing_line(x)
            tail = swing_tail(x)
            rows.append([sweep_point(k,x,q,up,.0022) for q in seq(nose,tail-.011,12)])
        surface(s,'fresh' if i in (1,3,4,6) else 'edge',rows,flip=(k>0)==up)
        sweep_line(s,'drain',k,[(a,trailing_line(a)),(a,swing_tail(a)-.017)],up,.007,.0037)
        for direction in (-1,1):
            x = a+.064 if direction<0 else b-.064
            q = trailing_line(x)
            p = [(x-.052,q-.016),(x-.033,q-.079),
                 (x+.029,q-.081),(x+.046,q-.018)]
            sweep_line(s,'stage',k,p,up,.006,.0031,True)
            for y in (-.04,.032):
                nail(s,'steel',sweep_point(k,x,q+y,up,.0041),(.0,.0,c),.0059)
        if i<2:
            continue
        gate = []
        for u,v in ((.0,-.026),(.0,-.316),(.103,-.363),(.316,-.361),
                    (.363,-.412),(.758,-.416),(.824,-.348),(.934,-.348),
                    (1.,-.282),(1.,-.026)):
            x = mix(a,b,u)
            gate.append((x,trailing_line(x)+v))
        sweep_line(s,'drain' if up else 'caulk',k,gate,up,.0084,.003,True)
        for j in range(1,9):
            x = mix(a,b,j/9.)
            nail(s,'steel',sweep_point(k,x,trailing_line(x)-.113,up,.0024),(.0,.0,c),.0042)
    for dy,w,key in ((.0,.019,'seal'),(.029,.009,'drain'),(.069,.005,'caulk')):
        rail = [(x,trailing_line(x)+dy) for x in seq(3.811,9.023,61)]
        sweep_line(s,key,k,rail,up,w,.0043)
    for x in (4.499,4.978,5.984,6.889,7.956,8.799):
        seam = [(x,slat_line(x)+.04),(x-.006,trailing_line(x)-.48)]
        sweep_line(s,'caulk',k,seam,up,.0041,.0021)
    p = [(9.038,12.921),(9.031,13.193),(9.074,13.312),
         (9.021,13.603),(9.026,14.309),(9.669,14.337)]
    sweep_line(s,'drain',k,p,up,.009,.0031)
    for x in (6.182,7.639,8.914):
        t = trailing_line(x)-.443
        sweep_line(s,'drain',k,hoop_xy(x,t,.08,.047,24),up,.005,.0025,True)
        for h in (-1,1):
            nail(s,'steel',sweep_point(k,x+.045*h,t,up,.0031),(.0,.0,c),.0052)

def wing_bulbs(s,k):
    # The tip carries a small coloured lens and a pair of flush lights.
    for up in (True,False):
        for key,a,b,t,h in (('edge',9.082,9.29,.079,.0047),
                       ('ruby' if k>0 else 'green',9.117,9.251,.059,.0067),
                       ('seal',9.297,9.551,.061,.0034),
                       ('phosphor',9.305,9.408,.053,.0049),
                       ('phosphor',9.433,9.534,.053,.0049)):
            rows = []
            for u in seq(.0,1.,26):
                x = mix(a,b,u)
                line = []
                for v in seq(.0,1.,11):
                    q = swing_nose(x)+.012+t*v
                    d = h+.0048*sin(pi*u)*sin(pi*v)
                    line.append(sweep_point(k,x,q,up,d))
                rows.append(line)
            surface(s,key,rows,flip=(k>0)==up)
        for x in seq(9.344,9.641,14):
            p = sweep_point(k,x,swing_nose(x)+.107,up,.0025)
            nail(s,'steel',p,(.0,.0,1. if up else -1.),.0049)

def wing_surfaces(root):
    for k in SIDES:
        s = batch()
        for up in (True,False):
            cap_strip(s,k,up)
            movable_panels(s,k,up)
        wing_bulbs(s,k)
        for key,strip in stars_bars(.235,.047):
            p = [sweep_point(k,6.573-x,12.799-y,k>0,.0056) for x,y in strip]
            poly(s,key,p)
        for strip in stencil('213',.65,.284,False,.0,.033):
            pts = [sweep_point(k,5.394-k*x,13.966-y,True,.0048) for x,y in strip]
            poly(s,'ink',pts)
        o = component('swing-port' if k>0 else 'swing-starboard')
        assemble(join_surface(s),'wing-detail',named(k)+' slat, chord panels, tip lights and insignia',None,o)

# Assembly: dorsal_panels
def inspection_rim(s,k,pts,key='caulk',w=.0058):
    upper_line(s,k,key,pts,w,.0021)
    for x,q in follow(pts,.083)[1:-1]:
        p = dorsal_skin(k,x+.017,q-.016,.0029)
        nail(s,'steel',p,Z,.0044)

def deck_lids(s,k):
    def cover(pts,key,d,closed=False):
        rows = [[dorsal_skin(k,x,y,.0031) for x,y in ab] for ab in strip_rows(pts,d,.029,closed)]
        surface(s,key,rows,flip=k<0)
    for q in (13.693,14.176,14.788,15.282):
        cover([(.0,q),(.329,q),(.41,q-.043),(.77,q-.043)],'caulk',.0062)
    cover([(.294,12.615),(.296,13.231),(.32,13.725),(.315,15.686)],'drain',.007)
    cover([(.746,13.676),(.771,14.426),(.739,15.326),(.722,15.69)],'drain',.006)
    for q,x,w,r in ((13.056,.469,.132,.206),(14.614,.434,.084,.083),(15.026,.551,.194,.161)):
        shape = [(x+w*signpow(cos(t),.761),q+r*signpow(sin(t),.761)) for t in seq(.0,tau,39)[:-1]]
        cover(shape,'drain',.0074,True)
        for a in seq(.0,tau,12)[:-1]:
            u = k*(x+(w-.023)*signpow(cos(a),.761))
            v = q+(r-.023)*signpow(sin(a),.761)
            countersink(s,'steel',dorsal_skin(k,abs(u),v,.0028),Z,.0053)
    for q in seq(13.723,15.621,29):
        for w in (.279,.721):
            nail(s,'steel',deck(q,k*w,.0024),Z,.0042)
    for q in (13.361,14.437):
        p = dorsal_skin(k,.626,q,.0025)
        block(s,'drain',p,(.049,.091,.006),.009,.002)
        pin(s,'steel',Vector(p)+Vector(Z)*.004,Z,.014,.004,16,.001)

def roof_lids(s):
    for q in (8.39,8.867,9.063,10.211,11.617):
        rows = [[roof_arc(x,t,.0022) for t in seq(-pi*.5,pi*.5,44)] for x in (q-.0031,q+.0031)]
        surface(s,'navy' if q<8.42 else 'caulk',rows)
        for a in seq(-1.371,1.375,14):
            nail(s,'steel',roof_arc(q+.017,a,.0032),(sin(a),.0,cos(a)),.0047)
    for k in SIDES:
        path = [roof_arc(q,.493*k,.0021) for q in seq(9.019,11.542,58)]
        tube(s,'caulk',path,.0027,6)
        p = [roof_arc(q,.873*k,.0021) for q in seq(8.462,9.037,15)]
        tube(s,'steel',p,.0026,6)
        for q in (8.711,10.574,10.923):
            rows = []
            for v in seq(-1.,1.,7):
                row = [roof_arc(q+.096*v,k*(.529+.189*u),.0033) for u in seq(-1.,1.,7)]
                rows.append(row)
            surface(s,'patch',rows,flip=k<0)
            tube(s,'drain',rows[0],.0031,6)
            tube(s,'caulk',rows[-1],.0022,6)
            rivet_line(s,'steel',[row[0] for row in rows],.0021)
    for q in (8.139,10.742,11.282):
        p = Vector((.0,q,roof(q)))
        for a in seq(.0,tau,8)[:-1]:
            nail(s,'steel',p+Vector((.055*cos(a),.055*sin(a),.0035)),Z,.0043)

def dorsal_panels(root):
    s = batch()
    roof_lids(s)
    for k in SIDES:
        deck_lids(s,k)
        for q in (6.746,7.061,8.168,8.872,9.713,10.722,11.637,12.487):
            x = .883-.224*fade(q,8.834,10.254)
            m = 1.266 if q<7.578 else 1.54
            outer = glove_width(q)-.022
            inspection_rim(s,k,[(x,q),(m,q),(outer,q-.049)])
        for path in [
             [(1.696,6.971),(1.692,10.736),(1.743,11.126),(1.791,11.682)],
             [(1.426,6.741),(1.426,8.624),(.972,8.624)],
             [(.882,7.282),(.918,9.428),(.839,9.816),(.827,10.907),(.829,11.645)],
             [(1.684,8.183),(1.851,8.086),(2.363,9.704),(2.354,10.742)],
             [(2.377,9.702),(2.744,9.716),(2.766,10.227),(2.381,10.755)],
             [(1.751,11.634),(1.923,11.745),(2.646,11.739),(2.811,11.642)],
             [(2.378,10.843),(2.855,10.856),(2.855,11.706)],
             [(1.31,11.467),(1.901,11.467),(1.893,10.837)],
             [(.838,10.677),(1.607,10.708)],
             [(1.287,12.611),(1.956,12.616),(2.122,12.819)]]:
            inspection_rim(s,k,path)
        for q in (7.637,8.416):
            rail = [(glove_width(q+t)-.183,q+t) for t in seq(-.35,.35,17)]
            upper_line(s,k,'drain',rail,.006,.0032)
        for x,q,w,h in ((1.904,11.83,.184,.071),(2.376,11.81,.196,.078),
                        (.781,11.237,.187,.159),(1.291,12.414,.094,.207)):
            upper_line(s,k,'drain',plaque(x,q,w,h),.0065,.0041,True)
            for j in (-1,1):
                p = dorsal_skin(k,x+j*.271*w,q,.0037)
                countersink(s,'steel',p,Z,.0064,True)
    assemble(s,'dorsal-panels','Crown access lids · glove bays and upper deck fasteners')

# Assembly: engine_panels
def collar_detail(s,k):
    # Panel breaks, access doors and the brown-black apron immediately
    # ahead of each exhaust. Angles follow the rounded forebody.
    for q in (9.367,10.387,11.568,12.64,13.041,13.721,15.646,16.703,16.964):
        theta = seq(-2.614,1.329,76)
        rows = [[pod_at(k,y,t,.0027) for y in (q-.0031,q+.0031)] for t in theta]
        surface(s,'drain' if q>15.4 or q<9.77 else 'caulk',rows,flip=k<0)
        for t in theta[2:-3:2]:
            nail(s,'steel',pod_at(k,q+.023,t,.0031),(k*cos(t),.0,sin(t)),.0049)
    for t in (-2.18,-1.464,-.943,.151,.298):
        stop = 15.613 if t==.151 else 17.038
        rows = [[pod_at(k,q,a,.0027) for a in (t-.0046,t+.0046)] for q in seq(10.344,stop,167)]
        surface(s,'caulk',rows,flip=k>0)
    for t in (.0,.86,1.756,2.09,2.301):
        rows = []
        for q in seq(15.697,17.042,36):
            rows.append([pod_at(k,q,a,.0029)for a in(t-.0058,t+.0058)])
        surface(s,'drain',rows,flip=k>0)
    # Heat panel with separate stencilled corners and end louvres.
    rows = []
    for q in seq(16.624,17.054,22):
        rows.append([pod_at(k,q,a,.0033) for a in seq(-.963,-.032,32)])
    surface(s,'dark-ring',rows,flip=k>0)
    for a in (-.283,-.431,-.579,-.711):
        pts = [pod_at(k,q,a,.0047) for q in (16.406,16.695)]
        tube(s,'drain',pts,.0041,7)
    for j in range(4):
        q = 16.237+.033*j
        rows = [[pod_at(k,y,a,.0034) for a in seq(-1.192,-.974,12)] for y in (q-.015,q+.015)]
        surface(s,'seal' if j%2 else 'dark-ring',rows,flip=k>0)
    # Small dark lozenge alongside each vertical tail.
    for pts in polygon_cells(hoop_xy(16.179,.922,.093,.043,28),.021):
        p = [pod_at(k,q,t,.0057) for q,t in pts]
        poly(s,'seal',p,k<0)

def pod_access(s,k):
    # Horizontally hinged doors just above the letters. The knuckles
    # grow and shrink smoothly as the nacelle changes section.
    lip = []
    for q in seq(12.442,16.474,89):
        lip.append([pod_at(k,q,t,.0042) for t in (.031,.068)])
    surface(s,'edge',lip,flip=k>0)
    for j in range(66):
        q = 12.468+j*.06
        p = pod_at(k,q,.053,.0061)
        pin(s,'steel',p,Y,.0074,.041,9,.0012)
    for q in (12.548,13.359,14.019,15.692):
        z = pod_at(k,q,-.114)[2]
        pts = [(q-.048,z+.052),(q+.047,z+.052),(q+.049,z-.022),
               (q+.029,z-.054),(q-.036,z-.055),(q-.048,z-.038)]
        pod_line(s,'drain',k,pts,.0047,.0031,True)
        countersink(s,'steel',pod_point(k,q,z,.004),(.986*k,.0,-.113),.011,True)
    # Small square service mark behind the wheel, its centre stencilled.
    art = [('stripe',plaque(.0,.0,.215,.212)),('white',plaque(.0,.0,.181,.178)),
           ('stripe',hoop_xy(.0,.0,.064,.067,36))]
    for key,strip in enamel(art,.031):
        pts = [pod_point(k,12.798+x,1.476+y,.0046) for x,y in strip]
        poly(s,key,pts,k<0)
    for q in (12.419,12.843,13.245):
        p = [(q-.082,1.107),(q-.056,1.139),(q+.085,1.137),(q+.067,1.109)]
        for key,strip in enamel([('seal',p)],.023):
            poly(s,key,[pod_point(k,a,b,.0038) for a,b in strip],k<0)
    # Inspection apertures on the underside and lower guide rail.
    for q in (10.445,11.683,12.11,14.081,15.34,16.731):
        t = -1.63 if q<13.1 else -1.824
        p = []
        for a in seq(.0,tau,27)[:-1]:
            b = q+.068*cos(a)
            theta = t+.076*sin(a)
            p.append(pod_at(k,b,theta,.0034))
        tube(s,'drain',p,.0042,7,True)
    for q in (13.141,13.405,13.892,14.37,14.795,15.343):
        p = [pod_at(k,q,t,.0046) for t in seq(-1.398,-1.222,14)]
        tube(s,'patch',p,.014,9)
        for pt in (p[1],p[-2]):
            nail(s,'steel',Vector(pt)+Vector((k*.003,.0,-.013)),(.256*k,.0,-.966),.009,9)

def engine_panels(root):
    s = batch()
    for k in SIDES:
        collar_detail(s,k)
        pod_access(s,k)
    assemble(s,'engine-lids','Nacelle doors · hinge barrels, heat panels and lower catches')

# Assembly: lower_hatches
def belly_edge(s,k,pts,w=.0072,shade='caulk',loop=False):
    rows = [[floor(q,k*x,.0033)for x,q in line] for line in strip_rows(pts,w,.046,loop)]
    surface(s,shade,rows,flip=k>0)

def center_strip(s):
    # Long shallow rib with a pair of inset inspection covers.
    qs = span(6.062,((7.214,21),(8.732,21),(10.561,25),
          (12.515,24),(13.871,22),(15.201,18),(15.698,8)))
    def point(x,q,d=.0):
        r = min(1.,abs(x/.124))
        wave = fade(q,6.041,6.321)*fade(q,15.734,15.451)
        arc = .034*wave*sqrt(max(.0,1.-r**6))
        return floor(q,x,d+arc)
    rows = [[point(x,q,.0017) for x in seq(-.124,.124,21)] for q in qs]
    surface(s,'light',rows,flip=True)
    for a in (0,-1):
        tube(s,'caulk',[row[a]for row in rows],.0044,6)
    for q in (7.229,8.774,9.477,10.528,12.472,13.736,15.216):
        rows = [[point(x,r,.0034)for x in seq(-.124,.124,21)] for r in (q-.003,q+.003)]
        surface(s,'drain',rows,flip=True)
    for q,w,h in ((8.344,.094,.463),(11.245,.106,.592),(13.977,.112,.422)):
        rim = [(w*.51*signpow(cos(a),.509),q+h*.51*signpow(sin(a),.509))
               for a in seq(.0,tau,52)[:-1]]
        tube(s,'drain',[point(x,y,.0047)for x,y in rim],.0047,7,True)
        for t in (-1,1):
            countersink(s,'steel',point(.0,q+.394*t*h,.004),(.0,.0,-1.),.008,True)
    for q in seq(6.352,15.331,72):
        for x in (-.093,.093):
            nail(s,'steel',point(x,q,.005),(.0,.0,-1.),.0043)

def lower_hatches(root):
    s = batch()
    center_strip(s)
    for k in SIDES:
        for q in (6.214,7.031,7.284,8.166,8.696,9.249,10.409,
                  11.377,12.466,12.714,13.795,14.792,15.642):
            x = .718 if q>9.553 else .633 if q>8.704 else .443
            belly_edge(s,k,[(.129,q),(x,q)],.0067)
            for u in seq(.152,x-.029,9):
                p = floor(q+.017,u*k,.0043)
                nail(s,'steel',p,(k*.18,.0,-1.),.0046)
        for x,q,r in ((.234,6.458,.046),(.416,9.956,.074),(.339,10.211,.033),
                (.391,12.854,.075),(.452,14.253,.086),(.394,15.091,.039)):
            belly_edge(s,k,hoop_xy(x,q,r,r,32),.0067,'drain',True)
            for a in seq(.0,tau,6)[:-1]:
                p = floor(q+.748*r*cos(a),k*(x+.748*r*sin(a)),.004)
                nail(s,'steel',p,(k*.013,.0,-1.),.0047)
        for x,a,b in ((.274,9.136,12.484),(.714,9.381,15.544),
                         (.495,11.414,12.521),(.573,12.735,13.797)):
            belly_edge(s,k,[(x,a),(x,b)],.0054)
        for y in (9.578,10.227,12.583,14.64):
            for x in (.199,.605):
                p = plaque(x,y,.074,.107)
                belly_edge(s,k,p,.005,'drain',True)
                nail(s,'steel',floor(y,k*x,.0047),(k*.128,.0,-1.),.011,12)
        # Paired rows of short, recessed vent panels near the lugs.
        for q in (8.124,11.984,14.911):
            x = .352
            belly_edge(s,k,plaque(x,q,.198,.246),.0051,'drain',True)
            for i in range(5):
                y = q-.071+.032*i
                pts = [(x-.059,y),(x+.059,y)]
                belly_edge(s,k,pts,.016,'seal')
                belly_edge(s,k,[(u,v+.011)for u,v in pts],.006,'patch')
    assemble(s,'belly-panels','Centreline rib · access lids, latches and ventilation slots')

# Assembly: weathered_skin
def enamel_tone(part,x,q,z):
    # Smooth analytic fields, sampled at the original skin vertices. Slight
    # warm discolouration at panel edges and streaks down the line of flow.
    r = abs(x)
    phase = sin(2.247*x-1.538*z+.261*q)
    second = .48*sin(q*5.921+1.389*x)+.52*cos(8.512*z-.67*q)
    waving = .013*sin(x*4.321+q*1.841-3.57*z)
    cloud = .047*sin(2.411*x+.927*z+phase)*cos(q*2.113+second)
    cloud += .033*cos(4.779*x+2.11*z)*sin(6.35*q-.52*x+phase)
    cloud += .022*sin(11.7*r+2.407*q+second)*cos(14.649*z+q*9.272)
    stain = .029*sin(36.4*r+2.56*z+phase)*cos(5.21*q+second)
    stain += .027*sin(43.2*z+.972*q-3.179*x+second)*cos(18.774*x-7.449*z+.83*q)
    tone = 1.005+waving+cloud+stain
    warm = .0134+.0154*phase-.009*second
    if part=='fuselage':
        tone -= .039*fade(z,2.223,1.481)
        tone -= .051*fade(abs(q-2.176),.144,.023)
        tone -= .027*fade(abs(q-4.782),.716,.054)*fade(z,2.312,1.874)
        if q<2.172:
            tone = .761*tone+.239
            warm += .009
    elif part in ('swing-port','swing-starboard','wing-detail','elevator'):
        p = q-(10.831+.3685*(r-3.445))
        t = clamp((q-12.17)/2.536)
        tone += .045*sin(29.8*r+1.99*q+.277*second)*t
        tone -= .107*fade(p,.286,.0)
        tone -= .094*fade(r,5.195,3.236)
        if part!='elevator':
            tone -= .059*fade(abs(q-(13.735+.084*(r-6.876))),.164,.01)
        warm += .019*t
    elif part=='nacelle':
        dark = fade(q,11.77,16.78)
        lower = fade(z,1.189,.931)
        soot = .271*fade(q,15.779,17.086)
        tone -= soot*(.439+.561*lower)
        tone -= .037*dark+.071*lower
        tone -= .056*fade(abs(z-1.706),.126,.02)*fade(q,12.437,12.821)
        tone += .029*sin(33.674*z+.487*q+phase)*dark
        warm += .031*dark+.037*lower
    elif part in ('wing-seals','root-bellows'):
        tone += .093*cos(r*21.4+.327*q+z*3.77)
        warm -= .023
    elif part=='glove':
        edge = (q-6.42)*.365+1.707-r
        tone -= .063*fade(edge,.284,.0)
        tone -= .093*fade(q,10.391,13.129)*fade(r,.816,1.957)
        tone += .048*cos(r*21.32+3.14*q+second)
    elif part in ('fin','fin-roots','tail-cone','fairings'):
        tone -= .113*fade(q,16.345,17.982)*fade(z,3.125,2.101)
        warm += .027*fade(q,14.557,17.13)
    elif part=='intakes':
        tone -= .076*fade(q,8.889,6.498)+.041*fade(z,1.877,1.166)
        warm += .015*fade(q,7.111,9.021)
    tone = max(.61,min(tone,1.155))
    return (tone*(1.+warm),tone*(1.+.203*warm),tone*(1.-warm))

def weathered_skin(root):
    # Corner-domain colours keep neighbouring colour boundaries distinct.
    # The material set remains small, and all shading survives GLB export.
    painted = ('fuselage','spine','glove','swing-port','swing-starboard','wing-seals',
               'intakes','nacelle','elevator','fairings','fin','fin-roots','tail-cone',
               'chin','underbody','cheeks','knuckle-caps','root-bellows',
               'dorsal-lips','wing-detail')
    available = ('paint','cone','light','edge','bag','fresh','patch','band')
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
                derived = 'worn-'+key
                paint(derived,mat.name+' · patina','ffffff',mat.metallic,mat.roughness)
                new = materials[derived]
                nt = new.node_tree
                layer = nt.nodes.new(type='ShaderNodeVertexColor')
                layer.layer_name = 'Patina'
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
        tint = [enamel_tone(part,*(v.co+origin)) for v in me.vertices]
        shades = []
        for face in me.polygons:
            if face.material_index not in slots:
                shades.extend([1.,1.,1.,1.]*len(face.vertices))
                continue
            r,g,b = slots[face.material_index]
            for idx in face.vertices:
                x,y,z = tint[idx]
                shades.extend((r*x,g*y,b*z,1.))
        values = me.color_attributes.new(name='Patina',type='BYTE_COLOR',domain='CORNER')
        values.data.foreach_set('color',shades)
        me.update()


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # The VF-213 stripes are glossier than the weathered grey panels.
    # Moving wing gloves carry their own soft finish. Leave the panel patina intact.
    apply_finishes(root, [
        layer("worn-paint paint", "satin", .144, .593, .369, pitch=1.773),
        layer("worn-patch patch", "satin", .126, .682, .362, pitch=1.773),
        layer("worn-cone", "paint", .08, .485, .264, coat=(.187,.22)),
        layer("worn-fresh fresh", "paint", .117, .467, .296, coat=(.205,.246)),
        layer("worn-edge edge", "paint", .154, .532, .299, coat=(.167,.287)),
        layer("worn-light light", "paint", .107, .577, .336, coat=(.171,.226)),
        layer("worn-band", "alloy", .712, .485, .354),
        layer("worn-bag", "rubber", .044, .91, .547, pitch=.32),
        layer("blue golden", "paint", .083, .331, .257, coat=(.512,.159)),
        layer("navy ink white stripe", "paint", .064, .423, .221, coat=(.312,.181)),
        layer("steel spun metalrim alloy brass", "alloy", .867, .413, .414),
        layer("black graphite stage", "alloy", .479, .601, .415),
        layer("glass", "glass", .328, .075, coat=(.694,.049)),
        layer("glass2", "glass", .355, .103, coat=(.628,.064)),
        layer("lens tip screen sapphire", "glass", .398, .117, coat=(.556,.08)),
        layer("lamp mirror", "chrome", .873, .135),
        layer("frit window", "trim", .125, .378),
        layer("mat cabin wire", "trim", .071, .694),
        layer("drain seal hose boot joint caulk", "trim", .047, .737),
        layer("walk", "satin", .06, .916, .604, pitch=.394),
        layer("mesh", "liner", .44, .694, .632),
        layer("void", "trim", .024, .862),
        layer("dark-ring", "alloy", .76, .511, .433),
        layer("petal petal-warm", "temper", .816, .481, .572, pitch=.768),
        layer("oxide tint iron gold", "temper", .761, .573, .62, pitch=.768),
        layer("pipe char tile", "temper", .414, .81, .632),
        layer("liner", "temper", .162, .879, .571),
        layer("rubber", "rubber", .012, .827, .714, colour="26282b"),
        layer("grooves", "rubber", .014, .9, .785),
        layer("sidewall", "trim", .019, .584),
        layer("plug wheel", "alloy", .614, .583, .498),
        layer("strut hub hatch", "paint", .115, .471, .355, coat=(.277,.208)),
        layer("lining", "paint", .104, .618, .347, coat=(.134,.267)),
        layer("shock", "chrome", .967, .117),
        layer("cushion canvas", "weave", .039, .946, .68),
        layer("harness webbing", "weave", .054, .844, .593, pitch=.052),
    ])
