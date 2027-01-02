"""Northrop Grumman B-2A Spirit

Exterior display study drawn from public photographs and three views.
Stations in metres from the nose. Positive X is port, positive Z is up.
"""

from math import sin, cos, tan, asin, acos, atan2, sqrt, hypot, pi, tau, radians, degrees, exp, floor, ceil
from mathutils import Vector, Matrix, Quaternion

LENGTH = 21.0312
SPAN = 52.4256
HEIGHT = 5.1816
DATUM = (0, LENGTH/2, 0)
X = (1, 0, 0)
Y = (0, 1, 0)
Z = (0, 0, 1)
SIDES = (-1, 1)

# Exterior landmarks. Leading and trailing edges form two families of
# parallel seams, so the moving and fixed parts share the same boundary.
HALF = SPAN/2
EDGE = tan(radians(35.))
TIP = 2*HALF-LENGTH/EDGE
KINK = 13.496
OUTER = 6.888
SLOT = 3.924
REAR = LENGTH + EDGE*(KINK-TIP+KINK-OUTER+2*SLOT-OUTER)
BREAKS = ((0.,REAR),(SLOT,REAR-SLOT*EDGE),
          (OUTER,REAR+EDGE*(OUTER-2*SLOT)),(KINK,LENGTH+EDGE*(KINK-TIP)),
          (TIP,LENGTH),(HALF,EDGE*HALF))
AFT = ((7.05,10.62,13.356,-1,1.137),(13.609,17.182,21.335,1,1.137))
NOSE = 1.42
MAIN = 10.975
TRACK = 6.2
ENTRY = (.523,5.159,1.788)
RUN = 1.196
WAY = .366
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
        'd':'0,2.24 0,8.11 2.24,10.35 7.47,10.35 7.47,14 10,14 10,0 2.24,0|2.53,3.15 2.53,7.19 3.36,8.02 7.47,8.02 7.47,2.32 3.36,2.32',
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

def rear_edge(x):
    return piece(abs(x),BREAKS)

def line_chain(points,step=.05,loop=True):
    p = list(points)
    if loop:
        p.append(p[0])
    out = []
    for (x,y),(u,v) in zip(p,p[1:]):
        n = max(1,ceil(hypot(u-x,v-y)/step))
        for k in range(n):
            out.append((mix(x,u,k/n),mix(y,v,k/n)))
    if not loop:
        out.append(p[-1])
    return out

def tray(x,y):
    # Median contour behind the fine leading-edge lip.
    ax = abs(x)
    p = loft(ax,((0.,3.18),(.5,3.174),(3.3,3.085),(8.,3.024),
                 (14.,2.985),(23.,2.951),(HALF,2.944)))
    q = loft(ax,((0.,2.992),(3.68,2.932),(6.888,2.913),
                 (13.49,2.973),(18.,2.946),(HALF,2.944)))
    return mix(p,q,fade(y-ax*EDGE,.08,5.31+max(0.,9.-ax)))-.247*fade(y,9.58,18.87)*fade(ax,14.78,6.69)

def shoulders(x,y):
    # Smooth thickness variation towards the trailing tips. The visible
    # outermost trailing wedges are thinner than the main wing sections.
    ax = abs(x)
    aft = rear_edge(ax)-y
    d = max(0.,y-ax*EDGE)
    th = loft(ax,((0.,.425),(4.,.511),(6.4,.472),(9.9,.395),
                  (12.6,.342),(14.2,.317),(20.,.235),(23.,.189),(HALF,.158)))
    a = d/(1.+.344*fade(ax,1.8,10.))
    lead = loft(a,((0.,0.),(.057,.117),(.196,.347),(.364,.615),(.574,.821),
                   (.866,.941),(1.247,.992),(1.615,1.)))
    crown = th*lead
    tail = (1.-exp(-max(0.,aft)/(1.91+1.97*fade(ax,12.96,5.))))**1.13
    return .0082+crown*tail

def dorsal(x,y):
    # Broad centre ridge, rounded over the side-by-side glazing, opening
    # gradually towards the tail. Width is a station scale, not a hard rim.
    ax = abs(x)
    ridges = (
      (0.,0.,.236),(.36,.0,.386),(.69,.02,.598),(.98,.088,.727),
      (1.28,.209,.815),(1.60,.345,.898),(2.,.543,1.018),
      (2.36,.747,1.12),(2.85,.99,1.216),(3.35,1.213,1.32),
      (3.95,1.399,1.411),(4.42,1.501,1.483),(5.18,1.621,1.582),
      (5.86,1.639,1.666),(6.9,1.606,1.804),(8.75,1.566,1.952),
      (10.55,1.487,2.027),(12.21,1.292,2.095),(13.4,1.094,2.184),
      (14.79,.832,2.287),(16.4,.536,2.394),(17.7,.31,2.528),
      (18.96,.114,2.615),(20.105,.0,2.654))
    radius = loft(y,ridges,2)
    if ax>radius*1.59:
        return 0.
    k = loft(ax/radius,((0.,1.),(.265,.981),(.499,.915),(.645,.816),(.78,.671),
                        (.93,.476),(1.025,.329),(1.139,.168),(1.276,.065),
                        (1.43,.012),(1.59,0.)))
    return loft(y,ridges)*k*fade(y-ax*EDGE,.0,.645)

def back(x,y):
    ax = abs(x)
    return tray(ax,y)+shoulders(ax,y)+dorsal(ax,y)+pod_seat(ax,y)

def pod_seat(x,y):
    # The blended platform visible under the intake and the exposed
    # apron aft of the lip. No machinery is reconstructed inside it.
    if x<1.25 or x>8.33 or y<3.21 or y>18.51:
        return 0.
    fore = loft(x,((1.25,0.),(2.16,.49),(2.78,.91),(3.56,1.),
                   (4.85,.995),(5.45,.876),(6.37,.481),(7.54,.09),(8.33,.0)))
    height = loft(y,((3.21,0.),(4.44,.081),(5.91,.206),(6.61,.219),(7.6,.22),
                     (10.9,.191),(12.61,.077),(14.5,-.091),(15.56,-.143),
                     (16.8,-.127),(17.7,-.061),(18.51,.0)))
    fillet = .177*exp(-((x-2.293)/.437)**2)*fade(y,6.241,7.824)*fade(y,13.06,10.968)
    return fillet+fore*height*fade(y-x*EDGE,.0,1.073)*fade(rear_edge(x)-y,0.,1.97)

def belly(x,y):
    ax = abs(x)
    d = y-ax*EDGE
    bottom = tray(ax,y)-shoulders(ax,y)*(.718+.094*fade(ax,2.,10.))
    if ax>15.1 or y>19.43:
        return bottom
    profile = ((0.,0.,1.25),(.62,.034,1.58),(1.2,.108,2.),(1.7,.242,2.54),
               (2.41,.498,3.33),(3.4,.869,4.57),(4.48,1.016,5.61),
               (5.6,1.069,6.55),(7.,1.066,7.88),(8.54,1.010,9.4),
               (10.08,.928,10.16),(11.86,.792,10.13),(12.98,.641,9.35),
               (14.31,.502,7.66),(15.73,.319,5.5),(17.37,.127,3.81),
               (18.89,.021,2.44),(19.43,.0,2.03))
    radius = loft(y,profile,2)
    r = ax/radius
    lateral = loft(r,((0.,1.),(.16,.955),(.258,.888),(.426,.721),(.567,.483),
                      (.724,.279),(.876,.126),(1.,.119),(1.173,.025),(1.296,.0)))
    return bottom-loft(y,profile)*lateral*fade(d,.34,2.287)*fade(rear_edge(ax)-y,.0,1.31)

def sheet(x,y,up):
    if up:
        return back(x,y)
    return belly(x,y)

def point(x,y,up=True,dz=.0):
    return Vector((x,y,sheet(x,y,up)+dz))

def normal(x,y,up=True):
    h = .0016
    v = Vector((sheet(x-h,y,up)-sheet(x+h,y,up),sheet(x,y-h,up)-sheet(x,y+h,up),2*h))
    return v.normalized() if up else -v.normalized()

def clad(x,y,dh=.005,up=True):
    return point(x,y,up)+dh*normal(x,y,up)

def aft_point(x,d,sign):
    a = d/sqrt(1.+EDGE*EDGE)
    return (x+sign*EDGE*a,rear_edge(x)-a)

def aft_path():
    # Trace the nonconvex edge and all four recessed control pockets.
    out = [(0.,17.532),(1.335,17.532),(2.503,rear_edge(2.503))]+list(BREAKS[1:3])
    for j,(a,b,c,k,d) in enumerate(AFT):
        out.extend([aft_point(a,0.,k),aft_point(a,d,k),aft_point(c,d,k),aft_point(c,0.,k)])
        out.append(BREAKS[j+3])
    out.append(BREAKS[-1])
    return out

def nose_cut():
    return [(.0,.918),(.243,.708),(.564,.922),(.564,2.28),
            (.388,2.449),(.0,2.709)]

def main_cut():
    return [(4.831,8.461),(5.721,7.839),(6.933,7.839),(7.234,8.096),
            (7.234,11.957),(6.27,12.63),(5.72,12.25),(5.51,12.388),(4.831,11.912)]

def window(u,v,side):
    # A fan-shaped windshield and a recessed trapezoidal side light.
    if side:
        return (1.326+.192*u-.339*v+.114*u*v,
                3.134+1.269*u+.156*v-.202*u*v)
    a = mix(.084,1.273,u)
    b = mix(.082,.851,u)
    return (mix(a,b,v)+.055*4.*v*(1.-v)*u,
            mix(1.523+1.442*u**2.878,2.692+.387*u*u,v))

def glazing(side):
    # Order and vertex counts are shared by the shell, fairings and panes.
    a = 33 if side else 44
    b = 22 if side else 36
    out = []
    for p,q,n in (((0.,0.),(1.,0.),a),((1.,0.),(1.,1.),b),
                  ((1.,1.),(0.,1.),a),((0.,1.),(0.,0.),b)):
        out.extend([window(mix(p[0],q[0],t),mix(p[1],q[1],t),side) for t in seq(0.,1.,n)[:-1]])
    return out

def hatch_line(border=.0):
    x,y,z = ENTRY
    xx = RUN*.5
    return [(u+x+xx,v+y) for u,v in fillet(xx-border,WAY-border,.043,4)]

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

def inlet_le(x):
    # Broken-V hood rim. Two separate peaks follow the photograph.
    return piece(x,((1.892,6.946),(2.48,6.654),(2.695,6.514),(3.385,6.166),
                    (3.899,6.475),(4.013,6.055),(4.684,6.799),(5.35,6.619),(5.707,6.874),(6.336,7.1)))

def outlet_te(x):
    return piece(x,((1.892,13.814),(2.508,14.53),(2.62,14.611),
                    (3.96,14.732),(5.364,14.608),(5.576,14.412),(6.336,13.812)))

def hood(x,y):
    ax = abs(x)
    under = back(ax,y)
    front = fade(y,8.61,6.22)
    end = fade(y,11.996,14.599)
    cx = 4.023-.062*end
    r = abs(ax-cx)
    width = 1.+.217*fade(y,6.24,8.84)
    arch = loft(r/width,((0.,1.),(.266,.996),(.531,.957),(.832,.864),
               (1.04,.688),(1.19,.43),(1.317,.125),(1.412,.026),(1.56,.0)))
    peak = loft(y,((6.11,4.37),(6.48,4.404),(7.68,4.442),(8.46,4.426),
               (9.736,4.389),(11.146,4.226),(12.124,4.012),(13.516,3.629),(14.739,3.338)))
    aft = loft(r,((0.,1.),(.484,.995),(1.052,.976),(1.321,.949),
              (1.424,.902),(1.499,.715),(1.633,.348),(1.819,.069),(2.119,0.)))
    weight = mix(arch,aft,end)
    foot = fade(ax,1.976,2.35)*fade(ax,6.189,5.797)
    latent = .016*fade(r,1.95,1.391)
    skirt = fade(r,1.334,1.644)
    weight *= 1.-skirt*fade(y,7.744,6.502)
    weight *= 1.-skirt*fade(y,13.451,14.692)
    cut = .088*fade(ax,4.077,3.908)*fade(y,6.818,6.113)
    land = mix(under,peak-cut,weight)
    crown = mix(under-.004,land-.023*front*fade(r,.89,1.411),foot)+latent
    # Run the low skirts back into the main shell next to both openings.
    inset = fade(y-inlet_le(ax),.0,.324)
    inset += (1.-inset)*fade(ax,2.568,2.75)*fade(ax,5.479,5.301)
    edge = fade(outlet_te(ax)-y,.0,.492)
    edge += (1.-edge)*fade(ax,2.338,2.595)*fade(ax,5.582,5.326)
    return mix(under-.006,crown,min(inset,edge))

def aux_outline(which,margin=0.):
    # Two chamfered butterfly doors on each crown.
    s = which
    inner = 4.006+s*(.158+margin)
    outer = 4.006+s*(1.049-margin)
    return [(inner,8.354+margin),(inner+s*(.361-margin),8.087+margin),
            (outer-s*.018,8.214+margin),(outer,8.466+margin),
            (outer,8.928-margin),(inner+s*(.421-margin),9.267-margin),(inner,8.979-margin)]

def hood_path(s,key,side,pts,width=.009,gap=.002,loop=False):
    rows = []
    for a,b in strip_rows(pts,width,.032,loop):
        rows.append([(side*x,y,hood(x,y)+gap) for x,y in (a,b)])
    surface(s,key,rows,flip=(side<0.)!=(gap<0.))

def hood_apron(s,key,side,xs,y0,y1,z0,z1):
    # A narrow return reveals the lip thickness against the black opening.
    rows = []
    for z,y in ((z0,y0),(z1,y1)):
        rows.append([(side*x,inlet_le(x)+y,hood(x,inlet_le(x))+z) for x in xs])
    surface(s,key,rows,flip=side<0.)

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

def stripe(s,key,trace,width=.01,h=.004,up=True,loop=False,step=.049):
    # A mitered marking fitted directly to the visible shell.
    strips = strip_rows(trace,width,step,loop)
    z = h if up else -h
    surface(s,key,[[point(x,y,up,z) for x,y in row] for row in strips],flip=not up)

def paint_panel(s,key,boundary,h=.004,up=True,step=.046):
    # No textures: draw on a curved field with controlled local spacing.
    xmin = min(x for x,y in boundary)
    ymin = min(y for x,y in boundary)
    xmax = max(x for x,y in boundary)
    ymax = max(y for x,y in boundary)
    dx,dy = xmax-xmin,ymax-ymin
    grid = [(xmin+step*(i+.49),ymin+step*(j+.493)) for i in range(ceil(dx/step))
             for j in range(ceil(dy/step))]
    coords,tris = constrained(line_chain(boundary,step),[],grid)
    layer(s,key,[point(x,y,up,h if up else -h) for x,y in coords],tris,not up)

def white_dashes(s,key,boundary,width,spacing,h=.006,up=True):
    for i,(x,y) in enumerate(boundary):
        u,v = boundary[i-1]
        n = max(1,round(hypot(x-u,y-v)/spacing))
        for j in range(n):
            edge = [(mix(u,x,t),mix(v,y,t)) for t in ((j+.16)/n,(j+.77)/n)]
            stripe(s,key,edge,width,h,up,step=.033)

def flat_type(s,key,word,x,y,width,height,rot=.0,h=.007,up=True):
    c,d = cos(rot),sin(rot)
    for pts in stencil(word,width,height,False,subdivide=.039):
        if up:
            poly(s,key,[point(x+c*u-d*v,y+c*v+d*u,True,h) for u,v in pts])
        else:
            poly(s,key,[point(x-c*u+d*v,y+c*v+d*u,False,-h) for u,v in pts])

def circlet(s,key,x,y,r,th,h=.005,up=True,n=36):
    rows = []
    for radius in (r+th/2,r-th/2):
        rows.append([point(x+radius*cos(a),y+radius*sin(a),up,h if up else -h)
                    for a in seq(0.,tau,n)[:-1]])
    surface(s,key,rows,True,not up)

def shoulders_uv(k,x,y,u,v):
    return (k*(x+.106*k*u-.682*v),y+k*u)

def shoulder_type(s,key,k,x,y,word,u0,v0,w,h,z):
    for face in stencil(word,w,h,False):
        poly(s,key,[point(*shoulders_uv(k,x,y,u+u0,v+v0),True,z) for u,v in face])

def stencil_card(s,x,y,k,w,h,rows=4):
    # Short successive stencil lines instead of inventing fine print.
    box = [shoulders_uv(k,x,y,u*w,v*h) for u,v in
           ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
    stripe(s,'cream',box,.005,.008,True,True,.025)
    for j in range(rows):
        v = ((j+.5)/rows-.5)*h*.89
        for col in range(7):
            u = -.445*w+col*.126*w
            trace = [shoulders_uv(k,x,y,t,v) for t in (u,u+.096*w+.016*w*sin(19*j+21*col))]
            stripe(s,'cream',trace,.005,.008,step=.021)

# Assembly: coatings
def coatings(root):
    # Pigments in daylight. The last assembly supplies measured variation
    # in value and exposed panel edge wear as editable vertex colours.
    palette = [
        ('paint','Gunship grey · upper shell','565B61',.105,.519),
        ('dark','Cool charcoal · shaded lower shell','50545A',.112,.553),
        ('edge','Burnished grey · perimeter','5C6167',.12,.432),
        ('band','Deep grey · leading panels','4F555B',.154,.524),
        ('patch','Fresh seal compound','656971',.115,.522),
        ('seal','Smoke · caulked joints','373C40',.102,.638),
        ('joint','Black seam','171B1D',.173,.598),
        ('void','Aperture lining','06090D',.025,.82),
        ('boot','Recesses · neoprene','292C32',.075,.634),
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
        ('cream','Pale walk lines','9A9EA2',.07,.589),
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
        ('lightmetal','Retracting stairs','C0BEB6',.45,.456),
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
    paint('glass','Conductive glazing · smoke blue','1B2E3D',.286,.104,.529)
    paint('glass2','Side glazing · indigo','1C293C',.321,.136,.606)
    paint('lens','Clear optical lens','ABB6BF',.224,.105,.384)
    paint('lamp','Reflector facets','F7F2E8',.526,.177,1.,.447)
    paint('green','Starboard wingtip','188661',.084,.178,1.,.35)
    paint('ruby','Port wingtip','AD1D17',.097,.193,1.,.36)
    paint('beacon','Upper recognition light','E7DDD0',.176,.134,1.,.225)

# Assembly: flying_wing
def field_grid(up):
    points = []
    for i in range(1,481):
        x = i*HALF/481
        q = EDGE*x
        for d in (.006,.016,.034,.061,.1,.15,.211,.284,.374,.48):
            if q+d<rear_edge(x)-.006:
                points.append((x,q+d))
    stations = ((2.69,.033 if up else .051),(6.64,.056 if up else .071),
                (9.96,.069 if up else .082),(14.13,.092),(HALF,.113))
    x = .012
    for limit,pitch in stations:
        while x<limit:
            q = EDGE*x+.513+.41*pitch*sin(27.29*x)
            while q<rear_edge(x)-.012:
                step = pitch*(1.+.434*fade(q,7.32,14.62))
                points.append((x,q))
                q += step
            x += pitch
    return points

def skins(s,up):
    front = line_chain([(0.,0.),(HALF,HALF*EDGE)],.043,False)
    aft = line_chain(aft_path(),.047,False)
    center = [(0.,17.532),(0.,0.)]
    if not up:
        center = [(0.,17.532)]+nose_cut()[::-1]+[(0.,0.)]
    contour = front+aft[-2::-1]+line_chain(center,.026,False)[1:-1]
    openings = [glazing(False),glazing(True)] if up else [line_chain(main_cut(),.043)]
    grid = field_grid(up)
    plus = [] if up else [line_chain(hatch_line(),.025)]
    q,tris = constrained(contour,openings+plus,grid)
    # Join the centre seam before smoothing. Glazing and wheel wells
    # are real holes in this continuous surface.
    pts = [(x,y,sheet(x,y,up)) for x,y in q]
    centers = {round(y,6):k for k,(x,y,z) in enumerate(pts) if x<.00001}
    if up:
        q2,tris2 = q,tris
    else:
        q2,tris2 = constrained(contour,openings,grid)
    other = []
    for k,(x,y) in enumerate(q2):
        if x<.00001:
            other.append(centers[round(y,6)])
        else:
            other.append(len(pts))
            pts.append((-x,y,pts[k][2] if up else belly(x,y)))
    both = tris+[(other[a],other[c],other[b]) for a,b,c in tris2]
    layer(s,'paint' if up else 'dark',pts,both,not up)

def flying_wing(root):
    for up in (True,False):
        s = batch()
        skins(s,up)
        if up:
            assemble(s,'dorsum','One-piece flying wing · crown and shoulders')
        else:
            assemble(s,'ventrum','Blended belly · recessed wheel well openings')
    lips = batch()
    lead = line_chain([(0.,0.),(HALF,HALF*EDGE)],.043,False)
    aft = line_chain(aft_path(),.047,False)
    for side in SIDES:
        edge = [point(side*x,y,False) for x,y in lead]
        edge2 = [point(side*x,y,True) for x,y in lead]
        sweep = []
        for t in seq(.0,pi,8):
            rail = []
            for i,(p,q) in enumerate(zip(edge,edge2)):
                reach = .0072*sin(t)*fade(i,0.,8.)*fade(len(lead)-i,1.,10.)
                rail.append(mix(p,q,.5-.5*cos(t))+Vector((0.,-reach,0.)))
            sweep.append(rail)
        surface(lips,'edge',sweep,flip=side<0.)
        top = [point(side*x,y) for x,y in aft]
        under = [point(side*x,y,False) for x,y in aft]
        surface(lips,'seal',[top,under],flip=side<0.,smooth=False)
    assemble(lips,'perimeter','Fine swept edge · wrapped lip and control pockets')

# Assembly: elevons
def petal_point(side,p,direction,depth,offset,up,split):
    x,y = aft_point(p,offset,direction)
    a,b = belly(x,y),back(x,y)
    center = (a+b)*.5
    r = (b-a)*.5
    if split==1:
        center += .51*r+.001
        r = max(.0015,.485*r-.001)
    elif split==-1:
        center -= .51*r+.001
        r = max(.0015,.485*r-.001)
    # Radiused leading face, fine aft land.
    f = clamp((depth-offset)/(.063 if split else .072))
    k = sqrt(1.-(1.-f)**2)
    return Vector((side*x,y,center+r*k*(1. if up else -1.)))

def petal_mid(side,p,direction,depth,split):
    t = depth-.016 if split else depth-.051
    a = petal_point(side,p,direction,depth,t,True,split)
    b = petal_point(side,p,direction,depth,t,False,split)
    return .5*(a+b)

def flaperon(side,a,b,k,d,split,title,role,action,angle):
    s = batch()
    a += .009
    b -= .009
    d -= .026 if split else .0185
    x0,x1 = petal_mid(side,a,k,d,split),petal_mid(side,b,k,d,split)
    orientation = (x1-x0)*side
    across = seq(a,b,ceil((b-a)/.051))
    reach = [d-j for j in (.0,.0004,.0016,.0035,.006,.01,.016,.023,.031,.042,.057,.072)]
    reach.extend(seq(d-.087,.0,28))
    upper = [[petal_point(side,p,k,d,v,True,split) for p in across] for v in reach]
    lower = [[petal_point(side,p,k,d,v,False,split) for p in across] for v in reach]
    surface(s,'graphite' if split<0 else 'paint',upper,flip=side<0)
    surface(s,'graphite' if split>0 else 'dark',lower,flip=side>0)
    surface(s,'seal',[upper[-1],lower[-1]],flip=side<0,smooth=False)
    for end in (0,-1):
        cap = [[u[end],v[end]] for u,v in zip(upper[1:],lower[1:])]
        rev = (end==0)==(side>0)
        surface(s,'seal',cap,flip=rev,smooth=False)
        poly(s,'seal',[upper[0][end],upper[1][end],lower[1][end]],not rev)
    # Split surfaces reveal a lined, ribbed recess when raised. Neither
    # side includes hidden actuators or operational internal geometry.
    if split:
        rev = (side>0)==(split>0)
        h = -.00069*split
        for i in range(16):
            p = mix(a+.057,b-.057,i/15)
            row = [[petal_point(side,t,k,d,o,split<0,split)+Vector((0.,0.,h))
                    for t in (p-.012,p+.012)] for o in seq(.917,.129,13)]
            surface(s,'boot',row,flip=rev)
        for j,(u,v) in enumerate(((.13,.158),(.89,.925),(.933,.941))):
            rail = [[petal_point(side,p,k,d,o,split<0,split)+Vector((0.,0.,h*1.4))
                     for p in across] for o in (v,u)]
            surface(s,'seal' if j else 'stage',rail,flip=rev)
    for u,vis in ((True,split>=0),(False,split<=0)):
        if not vis:
            continue
        h = .0017 if u else -.0017
        reach = [[petal_point(side,p,k,d,o,u,split)+Vector((0.,0.,h)) for p in across]
                 for o in (.115,.108)]
        surface(s,'stage',reach,flip=(side>0)!=u)
        for p in seq(a+.074,b-.074,21):
            loc = petal_point(side,p,k,d,.143,u,split)
            nail(s,'patch',loc+Vector((0.,0.,h)),Z if u else (0.,0.,-1.),.0048,8)
    # The rolled, segmented hinge is attached to the moving skin.
    # Its ends sit inside the corresponding pocket, with enough clearance
    # for opposing brake travel at the thinnest outboard stations.
    w = (x1-x0).normalized()
    r = .0398 if split else .0668
    lead = .061 if a>8. or split else .256
    rod(s,'seal',x0+w*lead,x1-w*.069,r,44,.002)
    for f in (.119,.281,.478,.656,.83,.94):
        p = mix(x0,x1,f)
        pin(s,'graphite' if split else 'stage',p,w,r+.0011,.122,42)
        for t in SIDES:
            pin(s,'boot',p+t*w*.058,w,r+.00152,.009,36)
    if split:
        # Dull strips and witness tabs at the break of the outer leaves.
        for i in range(5):
            u = a+.298+i*(b-a-.596)/4
            key = 'stage' if i%2 else 'band'
            for xradius,start,end in ((.073,.97,.817),(.049,.814,.792)):
                row = [[petal_point(side,p,k,d,o,split>0,split)+Vector((0.,0.,.002*split))
                        for p in (u-xradius,u+xradius)] for o in seq(start,end,4)]
                surface(s,key,row,flip=(side>0)!=(split>0))
    obj = assemble(s,role,('Port' if side>0 else 'Starboard')+' · '+title,x0)
    joint(obj,action,orientation,angle)

def elevons(root):
    for side in SIDES:
        a,b,c,k,d = AFT[0]
        flaperon(side,a,b,k,d,0,'Inner elevon','elevon-in','elevator',-14.8)
        flaperon(side,b,c,k,d,0,'Middle elevon','elevon-mid','elevator',-11.7)
        a,b,c,k,d = AFT[1]
        flaperon(side,a,b,k,d,0,'Outer elevon','elevon-out','aileron',side*7.35)
        flaperon(side,b,c,k,d,1,'Split brake · upper leaf','upper-brake','brake',23.)
        flaperon(side,b,c,k,d,-1,'Split brake · lower leaf','lower-brake','brake',-22.)

# Assembly: shoulders_and_intakes
def upper_shroud(s,side):
    fore = [(x,inlet_le(x)) for x in (1.892,2.48,2.695,3.385,3.899,4.013,4.684,5.35,5.707,6.336)]
    aft = [(x,outlet_te(x)) for x in (6.336,5.576,5.364,3.96,2.62,2.508,1.892)]
    domain = line_chain(fore+aft,.035)
    hatches = [line_chain(aux_outline(k),.026) for k in SIDES]
    inner = []
    for j,x in enumerate(seq(1.917,6.312,101)):
        q = inlet_le(x)
        aft_q = outlet_te(x)
        inner.extend([(x,q+d) for d in (.008,.023,.044,.067)])
        inner.extend([(x,aft_q-d) for d in (.011,.029,.052)])
        q += .094+.013*cos(5.*j)
        while q < aft_q-.07:
            inner.append((x,q))
            q += .035+.023*fade(q,7.01,9.24)
    uv,f = constrained(domain,hatches,inner)
    layer(s,'paint',[(side*x,y,hood(x,y)) for x,y in uv],f,side<0)
    for i in (-1,1):
        p = line_chain(aux_outline(i),.026)
        l = [[(side*x,y,hood(x,y)+h) for x,y in p] for h in (.0,-.011,-.024)]
        surface(s,'seal',l,True,(i>0)!=(side>0))
    # Rows of accessible seals and repair bands; restrained contrast.
    hood_path(s,'patch',side,[(x,y+.098) for x,y in fore[2:-2]],.026)
    hood_path(s,'seal',side,[(x,y+.12) for x,y in fore[2:-2]],.011)
    for q in (7.43,9.732,11.437,13.45):
        trail = [(2.56,q+.189),(2.961,q-.08),(3.27,q+.124),
                 (3.67,q-.114),(4.011,q+.12),(4.357,q-.114),
                 (4.747,q+.124),(5.033,q-.08),(5.478,q+.189)]
        hood_path(s,'band',side,trail,.025,.0025)
        hood_path(s,'patch',side,[(x,y+.024) for x,y in trail],.008,.0028)
    for k in (-1,1):
        x = 4.023+k*1.311
        hood_path(s,'band',side,[(x,6.866),(x+.093*k,7.109),(x+.093*k,9.888),
                  (x,10.022),(x,11.831),(x-k*.163,12.017),(x-k*.163,13.142)],.018)
        hood_path(s,'stage',side,[(x-k*.088,11.522),(x-k*.062,11.548),(x-k*.062,11.703),
                  (x-k*.09,11.711),(x-k*.116,11.691),(x-k*.116,11.558)],.007,.003,True)
        for y in (11.588,11.636):
            cx = x-.089*k
            nail(s,'steel',(side*cx,y,hood(cx,y)+.0065),Z,.005,10)

def lip_arch(s,side):
    xs = span(2.65,((2.695,3),(3.385,32),(3.899,25),(4.013,16),(4.684,29),(5.35,34),(5.409,3)))
    hood_apron(s,'metalrim',side,xs,0.,.00074,.0,-.006)
    hood_apron(s,'band',side,xs,.00074,.009,-.006,-.013)
    hood_apron(s,'seal',side,xs,.009,.036,-.013,-.019)
    inside = []
    for d,z in ((.036,-.019),(.17,-.035),(.437,-.082),(.984,-.122),(1.239,-.166)):
        row = []
        for x in xs:
            q = inlet_le(x)
            u = fade(d,.0,1.239)
            y = mix(q+d,7.746,u)
            a = hood(x,q)+z
            row.append((side*x,y,a))
        inside.append(row)
    surface(s,'void',inside,flip=side>0.)
    btm = [(side*x,7.746,back(x,7.746)-.018) for x in xs]
    surface(s,'void',[inside[-1],btm],flip=side>0.)
    for j in (0,-1):
        rail = [row[j] for row in inside]
        backing = [(a,b,back(a,b)-.017) for a,b,c in rail]
        surface(s,'mesh',[rail,backing],flip=(j==0)==(side>0))
    # The thin raised lower lip has a serrated leading edge. It shades
    # the continuous dark recess below the upper hood.
    path = ((2.47,6.236),(2.819,6.015),(3.136,6.126),(3.521,5.957),(3.947,6.134),
            (4.417,5.94),(4.836,6.131),(5.163,5.984),(5.566,6.274))
    pts = line_chain(path,.032,False)
    def ramp(f,h):
        out = []
        for x,q in pts:
            y = mix(q,7.717,f)
            k = fade(x,2.479,2.897)*fade(x,5.551,5.128)
            z = back(x,y)+(h+.007*fade(f,.1,.32))*(.35+.65*k)-.004
            out.append((side*x,y,z))
        return out
    rows = [ramp(k,.075) for k in seq(.0,.26,13)]
    surface(s,'stage',rows,flip=side<0)
    surface(s,'mesh',[ramp(k,.075) for k in seq(.26,.58,17)],flip=side<0)
    surface(s,'void',[ramp(k,.075) for k in seq(.58,1.,18)],flip=side<0)
    surface(s,'metalrim',[ramp(.0,.068),rows[0]],flip=side<0)
    surface(s,'joint',[ramp(.0,.058),ramp(.0,.068)],flip=side<0)
    surface(s,'boot',[ramp(.0,.058),ramp(.06,.026),ramp(.134,.0)],flip=side>0)
    for j in (0,-1):
        rail = [r[j] for r in rows]
        base = [(x,y,back(x,y)-.008) for x,y,z in rail]
        surface(s,'joint',[base,rail],flip=(j==0)==(side>0))
    # A visible centre splitter, fading to the dim interior.
    cx = 4.013*side
    for j in SIDES:
        spans = []
        for d in seq(0.,1.193,31):
            t = min(1.,d/.081)
            w = .008+.015*ease(t)
            x = cx+side*j*w
            y = 6.078+d
            spans.append([(x,y+.118,3.782),(x,y,4.341-.135*(d/1.193))])
        surface(s,'mesh',spans,flip=side==j)
    tube(s,'graphite',[(cx,6.193-.118*t,3.797+.544*t) for t in seq(0.,1.,12)],.01,10)
    # A small louvred strip alongside the lower lip.
    for k in range(19):
        x=5.62+.02*k
        q=6.363+.0127*k
        row = [[(side*u,y,back(u,y)+.004) for u in (x,x+.011)]
                for y in seq(q,q+.161,5)]
        surface(s,'seal',row,flip=side<0.)

def shoulders_and_intakes(root):
    top,mouth = batch(),batch()
    for side in SIDES:
        upper_shroud(top,side)
        lip_arch(mouth,side)
    assemble(top,'fairings','Paired shoulder blisters · butterfly door surrounds')
    assemble(mouth,'inlets','Scalloped hoods · splitters and raised lower lips')

# Assembly: butterfly_doors
def wing_door(s,side,k):
    p = batch()
    outline = line_chain(aux_outline(k,.014),.026)
    margin = line_chain(aux_outline(k),.026)
    inner = []
    cx = 4.006
    for x in seq(.17,1.031,24):
        inner.extend([(cx+k*x,y) for y in seq(8.10,9.25,24)])
    uv,f = constrained(outline,[],inner)
    for lift,key in ((0.,'paint'),(-.033,'graphite')):
        layer(p,key,[(side*x,y,hood(x,y)+lift) for x,y in uv],f,(lift<0)==(side>0))
    edge = [[(side*x,y,hood(x,y)+z) for x,y in outline] for z in (0.,-.003,-.03,-.033)]
    surface(p,'stage',edge,True,(side>0)==(k>0))
    hood_path(p,'edge',side,aux_outline(k,.041),.018,.0015,True)
    for j in range(5):
        x = cx+k*(.286+j*.139)
        path = [(x,8.365),(x,8.997)]
        hood_path(p,'seal',side,path,.029,-.037)
        for q in (8.466,8.877):
            nail(p,'spun',(side*x,q,hood(x,q)-.038),(0.,0.,-1.),.011,10)
    # Dark perforations in the stiffening panel. Narrow silver ears
    # and the transverse bearings below the lid move with the door.
    for j in range(4):
        x = cx+k*(.355+j*.139)
        for y in (8.413,8.572,8.732,8.891):
            nail(p,'void',(side*x,y,hood(x,y)-.037),(0.,0.,-1.),.026,14)
    for y in (8.403,8.941):
        for sign in SIDES:
            a = Vector((side*(cx+k*.241),y+sign*.041,0.))
            for j in (.261,.489):
                b = Vector((side*(cx+k*j),y+sign*.041,0.))
                b.z = hood(b.x,b.y)-.04
                a.z = hood(a.x,a.y)-.098
                rod(p,'steel',a,b,.009,12,.001)
            b = a.copy()
            b.x += side*k*.267
            b.z += .019
            rod(p,'hub',a,b,.01,12,.001)
            rod(p,'steel',b,(b.x,b.y,hood(b.x,b.y)-.034),.01,12,.001)
        axle = Vector((side*(cx+k*.241),y,hood(cx+k*.241,y)-.098))
        pin(p,'lining',axle,Y,.019,.104,20,.002)
        pin(p,'hub',axle,Y,.012,.124,10,.001)
        pin(p,'joint',axle,Y,.006,.129,16)
    x = cx+.189*k
    def hinge(q):
        return Vector((x*side,q,hood(x,q)-.018))
    for y in (8.49,8.84):
        rod(p,'seal',hinge(y-.066),hinge(y+.066),.021,18,.002)
    title = ('Port' if side>0 else 'Starboard')+' · '+('outboard' if k>0 else 'inboard')
    o = assemble(p,'inlet-door',title+' butterfly door',hinge(8.41))
    joint(o,'hatch',hinge(8.933)-hinge(8.41),-side*k*35.5)
    # Reveals are inset far enough to leave moving leaves unconstrained.
    rim = [[(side*x,y,hood(x,y)+z) for x,y in margin] for z in (-.023,-.063,-.232)]
    surface(s,'mesh',rim,True,(k>0)!=(side>0))
    layer(s,'void',[(side*x,y,hood(x,y)-.231) for x,y in uv],f,side<0)
    for j in range(9):
        x = cx+k*(.26+j*.083)
        hood_path(s,'mesh',side,[(x,8.382),(x,8.929)],.019,-.212)
    for q in (8.521,8.796):
        x = cx+.30*k
        a = Vector((side*x,q,hood(x,q)-.048))
        b = a-Vector((-.04*side*k,0.,.173))
        rod(s,'boot',a,b,.021,18,.002)
        rod(s,'spun',a,a-Vector((-.013*side*k,0.,.05)),.016,16)

def butterfly_doors(root):
    s = batch()
    for side in SIDES:
        for k in SIDES:
            wing_door(s,side,k)
    assemble(s,'inlet-reveals','Recessed crown apertures · shutters and hinge feet')

# Assembly: outlet_aprons
def aft_sill(x):
    y = outlet_te(x)
    return y,hood(x,y)

def aft_ramp(side,u,t,rise=0.):
    x = mix(2.579,5.359,u)
    y = outlet_te(x)-.416
    left,right = mix(2.579,2.221,t),mix(5.359,5.913,t)
    a = mix(left,right,u)
    edge = rear_edge(a)
    q = mix(y,edge-.016,t)
    return Vector((side*a,q,back(a,q)+rise+.004))

def aft_detail(s,side):
    xs = span(2.496,((2.62,8),(3.96,42),(5.364,42),(5.456,6)))
    lip = []
    for key,dy,dz in (('paint',0.,.0),('metalrim',.001,-.008),
                     ('gold',-.007,-.016),('iron',-.031,-.024),('pipe',-.22,-.047),('pipe',-.424,-.091)):
        rail = []
        for x in xs:
            q,z = aft_sill(x)
            rail.append(Vector((side*x,q+dy,z+dz)))
        if lip:
            surface(s,key,[lip[-1],rail],flip=side<0.)
        lip.append(rail)
    outer = lip[-1]
    shadow = [Vector((p.x,p.y,back(p.x,p.y)-.004)) for p in outer]
    surface(s,'void',[outer,shadow],flip=side<0.)
    for e,j in ((-1,0),(1,-1)):
        # Small turned-down lateral guards, tangent to the painted fairing.
        rails = []
        x = 2.612 if j==0 else 5.352
        for t in seq(.0,1.,18):
            pts = []
            for p in seq(.0,1.,17):
                a = x+e*(p*.319+.113*t)
                y,z = aft_sill(a)
                u = y+t*(1.24-.49*p)
                q = back(a,u)
                h = mix(q+.004,z-.007,(1.-p**1.71)*(1.-t)**1.48)
                pts.append((side*a,u,h))
            rails.append(pts)
        surface(s,'iron',rails,flip=side!=e)
        flank = [Vector(row[0]) for row in rails]
        deck = [Vector((p.x,p.y,back(p.x,p.y)+.001)) for p in flank]
        surface(s,'oxide',[flank,deck],flip=side!=e)
        rim = [row[j] for row in lip]
        low = [Vector((p.x,p.y,back(p.x,p.y)+.001)) for p in rim]
        surface(s,'char',[rim,low],flip=side==e)
    # Warm metal tones cool to oxide and grey behind the lip.
    tt = span(.0,((.105,8),(.177,9),(.259,14),(.484,18),(.871,22),(1.,17)))
    ribs = seq(0.,1.,124)
    rows = [[aft_ramp(side,u,t) for u in ribs] for t in tt]
    surface(s,'oxide',rows,flip=side<0.)
    for j in range(11):
        u = .009+.982*j/10
        rails = [[aft_ramp(side,p,t,.0022) for p in (u-.00084,u+.00084)]
                 for t in seq(.161,.987,69)]
        surface(s,'iron',rails,flip=side<0.)
    for t in (.251,.416,.783,.982):
        rails = [[aft_ramp(side,u,q,.0026) for u in ribs] for q in (t-.001,t+.001)]
        surface(s,'char',rails,flip=side<0.)
    # Fine fasteners and dark return under the outlet flange.
    for j in range(34):
        a = mix(2.61,5.332,j/33)
        y = outlet_te(a)-.062
        z = hood(a,y)
        nail(s,'oxide',(side*a,y,z+.004),Z,.0063,10)
    for edge in (2.468,5.502):
        hood_path(s,'stage',side,[(edge,13.814),(edge,outlet_te(edge)-.035)],.041,.004)
    hood_path(s,'iron',side,[(x,outlet_te(x)-.096) for x in xs],.017,.004)
    hood_path(s,'oxide',side,[(x,outlet_te(x)-.02) for x in xs],.033,.003)

def outlet_aprons(root):
    s = batch()
    for side in SIDES:
        aft_detail(s,side)
    assemble(s,'outlet','Broad upper outlets · heat-tinted returns and aprons')

# Assembly: tail_panel
def tail_panel(root):
    # A separate aft centre panel makes the change in the rear
    # silhouette visible as well as the outer split brakes.
    panel = batch()
    borders = [(-1.324,17.555),(1.324,17.555),(2.469,rear_edge(2.469)),
               (0.,REAR),(-2.469,rear_edge(2.469))]
    rim = line_chain(borders,.022)
    samples = []
    for i,x in enumerate(seq(-2.451,2.451,127)):
        y = 17.568+.006*sin(4.026*i)
        while y<rear_edge(x)-.005:
            samples.append((x,y))
            y += .032
    coords,f = constrained(rim,[],samples)
    for up in (True,False):
        layer(panel,'paint' if up else 'dark',[point(x,y,up) for x,y in coords],f,not up)
    outer = [[point(x,y,up) for x,y in rim] for up in (False,True)]
    surface(panel,'boot',outer,True,smooth=False)
    for side in SIDES:
        pts = [(side*x,y) for x,y in ((.068,17.618),(1.284,17.618),(2.347,18.378),(.067,19.995))]
        rail = [[point(x,y,True,.003) for x,y in row] for row in strip_rows(pts,.012,.038)]
        surface(panel,'band',rail)
    hinge = (0.,17.604,2.546)
    obj = assemble(panel,'tail-panel','Aft centre panel · triangular trailing tip',hinge)
    joint(obj,'elevator',X,-11.92)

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


def flight_tyre(s,nose):
    # Nominal tyre dimensions, local flat and a smooth sidewall bulge.
    radius = .4318 if nose else .5461
    half = .1778 if nose else .2032
    ground = .397 if nose else .478
    hub = .177 if nose else .276
    edge = hub/radius
    side = [(.33,edge-.01),(.734,edge-.01),(.801,edge),
            (.848,edge+.024),(.921,edge+.092),(.969,.65),
            (.991,.714),(1.,.782),(.999,.833),(.991,.871),
            (.972,.901),(.945,.922),(.906,.943),(.833,.962),(.75,.976)]
    count = 88 if nose else 96
    for k in SIDES:
        line = [(k*u,r) for u,r in side]
        contact_band(s,'rubber',radius,half,ground,line if k<0 else line[::-1],count)
    line = [(-.75,.976),(-.668,.984)]
    tracks = (-.43,-.139,.139,.43) if nose else (-.536,-.268,0.,.268,.536)
    for u in tracks:
        y = 1.-.034*u*u
        line.extend([(u-.043,y-.001),(u-.032,y-.003),(u-.029,y-.012)])
        contact_band(s,'rubber',radius,half,ground,line,count)
        gap = [line[-1],(u-.023,y-.017),(u+.023,y-.017),(u+.029,y-.012)]
        contact_band(s,'grooves',radius,half,ground,gap,count)
        line = [gap[-1],(u+.032,y-.003),(u+.043,y-.001)]
    line.extend([(.668,.984),(.75,.976)])
    contact_band(s,'rubber',radius,half,ground,line,count)
    # Raised, individually curved sidewall mould lettering. No texture.
    for r in (.696,.868):
        torus(s,'rubber',(half*.989,0.,0.),X,r*radius,.00196,count,5)
    for words,span_,phase in (
       ('34X14.0-12' if nose else '43X16.0-20',.403,.79),
       ('FLIGHT',.267,2.352)):
        for row in stencil(words,span_,radius*.083,False,.18):
            ring = []
            for u,v in row:
                r = radius*.785+v
                a = phase-u/r
                ring.append((half*1.005,r*cos(a),r*sin(a)))
            poly(s,'sidewall',ring)
    return ground

def big_hub(s):
    # Deep dished main wheel, nine elliptical windows through the casting.
    at = (0.,0.,0.)
    bore = .216
    angles = seq(0.,tau,90)[:-1]
    outer = [(bore*cos(q),bore*sin(q)) for q in angles]
    holes = []
    for j in range(9):
        a = j*tau/9.+.113
        c,d = cos(a),sin(a)
        wall = []
        for radius,u,h in ((.023,.068,.154),(.023,.101,.154),
                           (.024,.105,.154),(.026,.108,.154)):
            rim = []
            for q in seq(0.,tau,18)[:-1]:
                r,l = h+(radius+.012)*cos(q),radius*sin(q)
                rim.append((u,r*c-l*d,r*d+l*c))
            wall.append(rim)
        holes.append([(y,z) for x,y,z in rim])
        surface(s,'plug',wall,True,True)
    coords,faces = constrained(outer,holes,[])
    layer(s,'hub',[(.108,y,z) for y,z in coords],faces,False,False)
    revolve(s,'wheel',at,X,[(-.143,.224),(-.165,.241),(-.177,.267),
                  (-.173,.278),(.163,.278),(.169,.276),(.171,.273),
                  (.171,.268),(.164,.264),(.132,.26),(.116,.253),
                  (.112,.246),(.108,.238),(.108,.2157)],90)
    revolve(s,'hub',at,X,[(.108,.094),(.108,.088),(.112,.083),
                (.134,.077),(.146,.074),(.151,.071),(.156,.062),(.156,.023)],64,True)
    for x,r,key,th in ((.169,.271,'hub',.004),(.152,.269,'steel',.004),
                       (.123,.252,'steel',.003),(.11,.219,'plug',.003),
                       (.149,.077,'wheel',.0035),(.157,.038,'plug',.0038)):
        torus(s,key,(x,0.,0.),X,r,th,72 if r>.2 else 36,6)
    pin(s,'wheel',(.156,0.,0.),X,.034,.016,36,.004)
    pin(s,'hub',(.166,0.,0.),X,.029,.011,26,.004)
    for i in range(18):
        a = i*pi/9.+.113
        p = Vector((.114,.216*cos(a),.216*sin(a)))
        pin(s,'plug',p,X,.017,.009,12)
        pin(s,'steel',p+Vector((.009,0.,0.)),X,.0121,.012,6,.0013)
        pin(s,'black',p+Vector((.0172,0.,0.)),X,.0067,.005,8)
        if i%6==0:
            p = Vector((.119,.077*cos(a),.077*sin(a)))
            pin(s,'plug',p,X,.009,.011,8)
            pin(s,'steel',p+Vector((.007,0.,0.)),X,.006,.009,6)
    # Shadow plane behind the apertures and simple inboard grilles.
    pin(s,'boot',(-.01,0.,0.),X,.238,.117,64)
    for i in range(5):
        x = -.066-.024*i
        pin(s,'iron' if i%2 else 'plug',(x,0.,0.),X,.214,.023,52,.003)
    pin(s,'wheel',(-.161,0.,0.),X,.116,.045,48,.008)
    pin(s,'plug',(-.174,0.,0.),X,.071,.044,36,.003)
    for j in range(9):
        a = j*tau/9.
        p = Vector((-.178,.108*cos(a),.108*sin(a)))
        pin(s,'steel',p,X,.015,.023,8)
        block(s,'wheel',(-.168,.189*cos(a),.189*sin(a)),(.071,.048,.059),.009,
              orient=((0.,-sin(a),cos(a)),(0.,cos(a),sin(a)),X))

def small_hub(s):
    at = (0.,0.,0.)
    revolve(s,'strut',at,X,[
        (-.149,.138),(-.153,.143),(-.164,.166),(-.161,.177),
        (.151,.177),(.156,.173),(.158,.163),(.157,.15),
        (.149,.14),(.067,.124),(.051,.114),(.047,.104),
        (.047,.081),(.058,.078),(.063,.072),(.063,.032)],76,True)
    torus(s,'hub',(.153,0.,0.),X,.165,.005,72,6)
    torus(s,'strut',(.149,0.,0.),X,.14,.004,72,6)
    pin(s,'plug',(.074,0.,0.),X,.071,.03,52,.002)
    pin(s,'hub',(.087,0.,0.),X,.063,.025,8,.004)
    pin(s,'strut',(.104,0.,0.),X,.044,.014,42,.003)
    pin(s,'wheel',(.112,0.,0.),X,.035,.007,36,.002)
    torus(s,'hub',(.111,0.,0.),X,.041,.003,48,6)
    for j in range(3):
        a = j*tau/3.+.928
        p = (0.,cos(a),sin(a))
        pin(s,'plug',(.091,.125*p[1],.125*p[2]),p,.009,.016,8)
        pin(s,'black',(.099,.051*p[1],.051*p[2]),X,.004,.009,8)
    for a,b in ((.435,.587),(.64,1.)):
        cc = [[(.1595,r*cos(q),r*sin(q)) for q in seq(b,a,7)] for r in (.148,.155)]
        surface(s,'red',cc)
    for r,x,key in ((.131,-.147,'wheel'),(.092,-.153,'hub'),(.076,-.156,'steel')):
        pin(s,key,(x,0.,0.),X,r,.037,48,.003)

def wheel_sets(root):
    for nose in (False,True):
        s = batch()
        height = flight_tyre(s,nose)
        if nose:
            small_hub(s)
        else:
            big_hub(s)
        part = 'nose-wheel' if nose else 'main-wheel'
        title = 'White dish · steering wheel' if nose else 'Main wheel · nine-window casting'
        master = assemble(s,part,title,(0.,0.,0.))
        centers = []
        for side in SIDES:
            if nose:
                centers.append((.34*side,NOSE,height,side))
            else:
                for wheel in SIDES:
                    for axle in SIDES:
                        centers.append((side*TRACK+wheel*.474,MAIN+axle*.612,height,wheel))
        for j,(x,y,z,k) in enumerate(centers):
            ob = linked(master,(x,y,z)) if j else master
            ob.location = Vector((x,y,z))-Vector(DATUM)
            if k<0:
                ob.rotation_euler.z = pi

# Assembly: steering_strut

def nose_base(s):
    p = (0.,NOSE,0.)
    revolve(s,'strut',p,Z,[(.283,.084),(.304,.102),(.328,.104),(.466,.102),
            (.498,.097),(.531,.092),(.608,.092),(.62,.086)],36,True)
    pin(s,'strut',(0.,NOSE,.397),X,.089,.393,36,.009)
    hinge_bolt(s,(.0,NOSE-.124,.386),X,.032,.171)
    for k in SIDES:
        pin(s,'steel',(k*.132,NOSE,.397),X,.091,.029,28,.004)
        for xx in (.04,.071):
            block(s,'strut',(k*xx,NOSE-.081,.386),(.025,.126,.071),.012,.003)
    pin(s,'shock',(0.,NOSE,.681),Z,.071,.201,44,.003)
    revolve(s,'strut',p,Z,[(.712,.089),(.717,.095),(.785,.096),(.795,.109),
            (.811,.118),(.83,.118),(.837,.112),(.849,.112),(.854,.12),
            (.881,.12),(.898,.115),(.925,.115),(.927,.137),(.94,.137),
            (.948,.121),(1.273,.121),(1.323,.131),(1.386,.134)],36,True)
    torus(s,'wheel',(0.,NOSE,.714),Z,.083,.004,36,6)
    pin(s,'plug',(0.,NOSE,.847),Z,.115,.011,36)
    pin(s,'yellow',(0.,NOSE,.858),Z,.121,.012,36)
    for a in seq(0.,tau,12)[:-1]:
        pin(s,'steel',(.11*cos(a),NOSE+.11*sin(a),.793),Z,.009,.022,6)
        pin(s,'wheel',(.127*cos(a),NOSE+.127*sin(a),.946),Z,.007,.018,6)
    # Aft-facing scissor arms and steering linkage.
    a,b,c = (0.,NOSE+.079,.476),(0.,NOSE+.307,.717),(0.,NOSE+.139,.925)
    for p in (a,b,c):
        hinge_bolt(s,p,X,.035,.213)
    for k in SIDES:
        d = Vector((.057*k,0.,0.))
        e = Vector((.081*k,0.,0.))
        lever(s,Vector(a)+d,Vector(b)+d,.034,.021)
        lever(s,Vector(b)+e,Vector(c)+e,.039,.026)
        flexible(s,[(.08*k,NOSE+.163,.908),(.033*k,NOSE+.41,.896),
                    (.063*k,NOSE+.422,.671),(.06*k,NOSE+.241,.632)],.005)
    pin(s,'strut',(0.,NOSE-.104,1.112),Z,.129,.273,34,.016)
    for z in (.986,1.218):
        pin(s,'strut',(0.,NOSE-.104,z),Z,.142,.026,34,.006)
        for a in seq(.0,tau,10)[:-1]:
            pin(s,'wheel',(.131*cos(a),NOSE-.104+.131*sin(a),z+.014),Z,.0074,.019,6)
    block(s,'hub',(-.097,NOSE-.134,1.091),(.126,.147,.124),.032,.007)
    pin(s,'wheel',(-.166,NOSE-.13,1.093),X,.05,.03,16,.004)
    rod(s,'strut',(.0,NOSE-.117,1.257),(.0,NOSE-.087,1.615),.07,26,.004)
    block(s,'strut',(0.,NOSE,1.319),(.301,.308,.117),.052,.015)

def nose_mast(s):
    p = (0.,NOSE,0.)
    revolve(s,'strut',p,Z,[(1.344,.114),(1.38,.114),(1.392,.096),
                (1.833,.095),(1.864,.112),(1.912,.112),(1.93,.104),
                (2.78,.098),(2.808,.114),(2.922,.114),(3.,.127)],32,True)
    hinge_bolt(s,(0.,NOSE,2.982),X,.115,.824)
    for side in SIDES:
        x = side*.144
        a = (x,NOSE+.023,1.322)
        b = (x,NOSE+.277,2.892)
        rod(s,'strut',a,b,.077,30,.003,.094)
        for d in (.018,.93,.973):
            pin(s,'strut',mix(Vector(a),Vector(b),d),Vector(b)-Vector(a),
                .087+.014*d,.044,24,.003)
        hinge_bolt(s,b,X,.099,.265)
        rod(s,'strut',b,(x,NOSE,2.973),.083,24,.005)
        rod(s,'strut',(x,NOSE+.136,2.077),(.056*side,NOSE,2.15),.035,18)
        p = (side*.106,NOSE-.021,1.661)
        q = (side*.276,NOSE-.349,2.224)
        rod(s,'strut',p,q,.018,14,.003)
        hinge_bolt(s,p,X,.037,.084)
        for xx in (.094,.126):
            # Service loops and bright clips down the forward edges.
            xx *= side
            flexible(s,[(xx,NOSE-.162,2.979),(xx*1.11,NOSE-.188,2.3),
               (xx*1.02,NOSE-.082,1.744),(xx,NOSE-.126,1.315)],.011)
            for f in (.0,.43,.7):
                y = NOSE-.162+.041*f
                pin(s,'wheel',(xx,y,2.82-f*1.667),Z,.014,.024,12)
            flexible(s,[(xx,NOSE-.122,1.331),(.21*side,NOSE-.028,1.35),
                (.158*side,NOSE+.188,1.207),(.063*side,NOSE+.067,1.125)],.01,'hose',False)
    p = (0.,NOSE+.121,1.572)
    q = (0.,NOSE+.714,2.659)
    linkage(s,'strut',q,p,.059,False)
    hinge_bolt(s,p,X,.059,.231)
    hinge_bolt(s,q,X,.083,.414)
    for sign in SIDES:
        for j in range(3):
            xo = sign*(.012+.022*j)
            flexible(s,[(xo,NOSE+.208,1.671),(xo,NOSE+.467,2.027),
                        (xo,NOSE+.591,2.557),(xo,NOSE+.76,2.73)],.007,'wire',False)

def steering_strut(root):
    s = batch()
    nose_base(s)
    nose_mast(s)
    # Stacked lights on the port bracket. The two main trucks carry pairs.
    block(s,'strut',(.259,NOSE-.095,1.202),(.137,.055,.381),.02,.004)
    for z in (1.093,1.284):
        landing_lamp(s,(.281,NOSE-.186,z),.086,(.012,-1.,-.047))
        rod(s,'strut',(.235,NOSE-.151,z),(.033,NOSE-.256,1.192),.01,12)
        flexible(s,[(.255,NOSE-.065,z),(.273,NOSE+.083,z+.11),
            (.192,NOSE+.088,z+.113),(.156,NOSE+.061,z+.198)],.006)
    assemble(s,'nose-gear','Oleo · torque links · steering and taxi lamps')

# Assembly: main_trucks

def truck_beam(s,x):
    # One beam joining each pair of cross axles. Centre ribs, tie rods,
    # fittings and brake loom are visible between the tyres.
    z = .478
    q = (x,MAIN,z)
    pin(s,'strut',q,Y,.148,1.37,36,.018)
    hinge_bolt(s,(x,MAIN,.619),X,.137,.441)
    for side in SIDES:
        y = MAIN+side*.612
        p = (x,y,z)
        pin(s,'strut',p,X,.116,.71,40,.008)
        pin(s,'hub',(x,y-side*.16,z),Y,.161,.061,32,.007)
        pin(s,'hub',(x,y+side*.045,z),Y,.159,.129,32,.008)
        pin(s,'wheel',(x,y+side*.098,z),Y,.133,.043,34,.007)
        block(s,'strut',(x,y+side*.123,z+.014),(.174,.041,.088),.016,.006)
        for k in SIDES:
            pin(s,'steel',(x+k*.061,y+side*.143,z+.014),Y,.017,.018,6)
            pin(s,'wheel',(x+k*.261,y,z),X,.125,.088,28,.006)
            a = (x+.183*k,y,z+.065)
            b = (x+.168*k,MAIN+.08*side,z+.086)
            rod(s,'strut',a,b,.027,16,.002)
            for p in (a,b):
                pin(s,'steel',p,X,.033,.088,12,.003)
            for j in range(2):
                start = (.253*k+x,y+.122*side,.502+j*.059)
                stop = (.116*k+x,MAIN+side*.145,.723-j*.046)
                flexible(s,[start,(x+.19*k,y+side*.133,.792+j*.033),
                    (x+.182*k,y-side*.227,.735+j*.068),stop],.009)
    rod(s,'strut',q,(x,MAIN,.983),.143,34,.007,.133)
    for k in SIDES:
        rod(s,'hub',(x,MAIN+.328*k,.534),(x,MAIN+.04*k,.874),.098,31,.009,.127)
        a = (x-.075,MAIN+.228*k,.529)
        b = (x-.075,MAIN+.069*k,.891)
        lever(s,a,b,.061,.051)
        a = (x+.075,MAIN+.228*k,.529)
        b = (x+.075,MAIN+.069*k,.891)
        lever(s,a,b,.061,.051)
    pin(s,'shock',(x,MAIN,1.113),Z,.126,.341,44,.004)

def truck_mast(s,x,side):
    p = (x,MAIN,0.)
    revolve(s,'strut',p,Z,[(1.074,.146),(1.08,.156),(1.1,.156),
        (1.112,.148),(1.27,.145),(1.29,.159),(1.324,.158),
        (1.337,.15),(1.912,.15),(1.929,.17),(1.996,.17),
        (2.016,.149),(2.395,.151),(2.403,.177),(2.523,.177)],36,True)
    pin(s,'steel',(x,MAIN,1.095),Z,.157,.018,32)
    for a in seq(0.,tau,12)[:-1]:
        for z in (1.281,1.932):
            pin(s,'wheel',(x+.156*cos(a),MAIN+.156*sin(a),z),Z,.011,.033,6)
    hinge_bolt(s,(x,MAIN,2.502),Y,.177,.744)
    # The front frame has an actual cut-through, visible between the lamps.
    for k in SIDES:
        y = MAIN-k*.157
        a = (x,y,1.287)
        b = (x,y-.237*k,2.103)
        c = (x,y,2.355)
        hinge_bolt(s,a,X,.048,.418)
        hinge_bolt(s,b,X,.071,.432)
        hinge_bolt(s,c,X,.054,.327)
        for j in SIDES:
            d = Vector((j*.134,0.,0.))
            lever(s,Vector(a)+d,Vector(b)+d,.052,.052)
            d = Vector((j*.084,0.,0.))
            lever(s,Vector(b)+d,Vector(c)+d,.046,.041)
        d = Vector(b)-Vector(a)
        r = .5*d.length
        slots = []
        for f in (-.248,-.056,.144):
            slots.append([(u,v+f) for u,v in fillet(.088,.069,.028,3)])
        slab(s,'strut',mix(Vector(a),Vector(b),.5),X,d,
             fillet(.129,r-.024,.036),slots,.051)
    p = (x-.142*side,MAIN,1.523)
    q = (x-.963*side,MAIN+.31,2.527)
    linkage(s,'strut',q,p,.067)
    for j in SIDES:
        p = (x,MAIN+j*.196,1.664)
        q = (x,MAIN+j*1.115,2.558)
        linkage(s,'strut',q,p,.055,False)
        pin(s,'hub',(x,MAIN+j*.132,1.644),Y,.098,.21,25,.005)
        a = (x+side*.167,MAIN+.183*j,.667)
        b = (x+side*.191,MAIN+.122*j,1.358)
        flexible(s,[a,(x+side*.213,MAIN+.315*j,.822),
                (x+.147*side,MAIN+.376*j,1.095),b],.015)
        for y in (.0,.047,.094):
            y = MAIN+y*j
            a = (x+side*.154,y,1.272)
            b = (x+side*.329,y,2.581)
            flexible(s,[a,(x+.326*side,y,1.63),
                        (x+.126*side,y+.156*j,2.342),b],.012,'hose',False)
    # Paired forward landing lamps with V brackets.
    pin(s,'strut',(x,MAIN-.264,1.879),X,.024,.638,16,.003)
    for k in SIDES:
        x1 = x+.234*k
        p = (x1,MAIN-.376,1.883)
        landing_lamp(s,p,.107,(.052*k,-1.,-.054))
        rod(s,'strut',(x1,MAIN-.264,1.88),(x+.11*k,MAIN-.142,1.708),.018,14)
        flexible(s,[(x1,MAIN-.286,1.903),(x1,MAIN-.173,2.243),
                (x+.184*k,MAIN+.034,1.98),(x+.157*k,MAIN+.121,2.134)],.009)

def main_trucks(root):
    s = batch()
    for side in SIDES:
        x = side*TRACK
        truck_beam(s,x)
        truck_mast(s,x,side)
    assemble(s,'main-gear','Twin trucks · castings, lamp pairs and service lines')

# Assembly: nose_shield

def visor_point(x,z,offset=.0):
    # Slight crown and forward rake; the teeth are part of the moulding.
    y = .905+.079*(z-1.394)+.059*(x/.551)**2
    return Vector((x,y-offset,z))

def visor_inner(s):
    # Aft liner, light ribs and the two angled supports from the strut.
    for side in SIDES:
        for x in (.131,.295):
            a = visor_point(x*side,1.674,-.072)
            b = visor_point(x*side,2.653,-.072)
            block(s,'hatch',mix(a,b,.5),(.024,.065,.986),.007,.002,
                (X,(0.,1.,-.079),(0.,.079,1.)))
            for z in seq(1.74,2.59,6):
                nail(s,'steel',visor_point(x*side,z,-.108),Y,.0057)
        rod(s,'hatch',visor_point(.072*side,1.651,-.082),
            visor_point(.412*side,2.194,-.071),.022,16)
        hinge_bolt(s,visor_point(.271*side,2.224,-.086),X,.043,.091)
        rod(s,'strut',(.276*side,NOSE-.349,2.224),
            visor_point(.271*side,2.224,-.086),.024,18,.001)
        hinge_bolt(s,visor_point(.342*side,2.736,-.079),X,.057,.106)
        rod(s,'strut',visor_point(.342*side,2.736,-.069),
            (.356*side,1.252,3.013),.052,20)
        rod(s,'strut',(.356*side,1.252,3.013),
            (.35*side,NOSE,2.984),.064,20)
        block(s,'hatch',visor_point(.438*side,2.356,-.061),(.079,.043,.445),.009,.003,
            (X,(0.,1.,-.079),(0.,.079,1.)))

def nose_shield(root):
    s = batch()
    side = [(.0,1.565),(.225,1.394),(.445,1.567),(.456,1.937),
            (.536,2.033),(.549,2.707),(.254,2.921),(.0,2.698)]
    outer = side+[(-x,z) for x,z in side[-2:0:-1]]
    curve = line_chain(outer,.029)
    grid = [(i*.028,j*.043+1.442) for i in range(-19,20) for j in range(35)]
    q,faces = constrained(curve,[],grid)
    layer(s,'paint',[visor_point(x,z) for x,z in q],faces)
    layer(s,'hatch',[visor_point(x,z,-.059) for x,z in q],faces,True)
    rails = []
    for scale,d in ((1.,0.),(1.006,-.008),(1.006,-.045),(1.,-.059)):
        rails.append([visor_point(x*scale,2.14+(z-2.14)*scale,d) for x,z in curve])
    surface(s,'edge',rails,True,True,False)
    for k in SIDES:
        # White-metal trim is most visible on the lower V.
        trace = [(k*x,z) for x,z in side[:3]]
        rim = strip_rows(trace,.019,.026)
        surf = [[visor_point(x,z+.009,.004) for x,z in row] for row in rim]
        surface(s,'alloy',surf,flip=k<0)
        for x,z in ((.407,1.664),(.421,1.873),(.515,2.199),(.453,2.672)):
            countersink(s,'stage',visor_point(k*x,z,.002),(0.,-1.,.079),.006)
        for x,z in ((.424,1.701),(.481,2.174)):
            for poly_ in stencil('NO STEP',.126,.019,False):
                poly(s,'cream',[visor_point(k*x-v,z+u,.004) for u,v in poly_])
    # Role headings are visible on the aircraft. Personal names are omitted.
    for word,x,z,width,height in (
        ('21070',0.,1.781,.481,.145),('MISSION',-.295,2.696,.172,.044),
        ('COMMANDER',-.295,2.627,.257,.042),('PILOT',.282,2.692,.146,.045),
        ('DCC',0.,2.267,.095,.043),('ADCC',0.,2.137,.131,.041)):
        for face in stencil(word,width,height,False):
            poly(s,'chalk',[visor_point(x+u,z+v,.003) for u,v in face])
    visor_inner(s)
    assemble(s,'nose-shield','21070 · twin-chevron nose door')

# Assembly: main_shields

def door_pt(k,y,z,dh=.0):
    return Vector((k*(7.469-.128*(z-.547)+dh),y,z))

def inner_fittings(s,k):
    # Rear face of each cover. Visible from the opposite side when parked.
    normal = Vector((-k,0.,-.128))
    for y in (8.188,9.321,10.49,11.663):
        c = door_pt(k,y,.637,-.073)
        outer = [(-.078,-.087),(-.078,.008),(-.006,.133),(.073,.002),(.073,-.087)]
        for f in (-.027,.027):
            p = c+f*normal
            extrude(s,'strut',[p+Vector((0.,u,v)) for u,v in outer],-.015*normal)
        hinge_bolt(s,c+normal*.067,X,.027,.131,'hub')
        plate = [(y-.102,.558),(y+.119,.558),(y+.078,.801),(y-.065,.778)]
        extrude(s,'hatch',[door_pt(k,t,z,-.068) for t,z in plate],.043*normal)
    for y in (8.442,9.003,9.714,10.417,11.104,11.655):
        p = door_pt(k,y,2.173,-.077)
        q = (k*7.027,y,2.398)
        # Rolled hinge ears have open windows near the joint.
        inner = [(6.99,2.466),(7.098,2.474),(7.217,2.307),(7.235,1.829),
                 (7.178,1.862),(7.139,2.13),(6.985,2.311)]
        ring = [(k*x,z) for x,z in inner]
        hole = [(k*(7.075+.031*cos(a)),2.366+.031*sin(a)) for a in seq(0.,tau,14)[:-1]]
        slab(s,'hatch',(0.,y,0.),X,Z,ring,[hole],.031)
        hinge_bolt(s,q,Y,.055,.123,'lining')
        block(s,'hatch',p,(.112,.089,.563),.014,.004,
            ((k,0.,.128),Y,(-.128*k,0.,1.)))
    for y,k2 in ((8.407,1.),(11.58,-1.)):
        p = door_pt(k,y,1.784,-.194)
        q = (k*6.414,y+.32*k2,2.609)
        linkage(s,'wheel',q,p,.034)
        hinge_bolt(s,p,Y,.053,.129)
        for step in (-.042,.042):
            pts=[door_pt(k,y+step,z,d) for z,d in
                ((1.599,-.083),(1.649,-.161),(1.796,-.23),(1.929,-.101),(1.923,-.067))]
            extrude(s,'hatch',pts,(0.,.019,0.))
    # Inspection card, beveled fittings and high-contrast crossing bands.
    plate = [(9.265,1.413),(9.575,1.413),(9.575,1.853),(9.265,1.853)]
    poly(s,'wheel',[door_pt(k,y,z,-.072) for y,z in plate],flip=k>0)
    for i in range(10):
        y = 9.32+.006*(i%3)
        z = 1.803-i*.038
        poly(s,'plug',[door_pt(k,u,v,-.073) for u,v in
            [(y,z),(9.526,z),(9.526,z+.009),(y,z+.009)]],flip=k>0)
    for a in (7.76,8.615,9.937,11.052,12.055):
        y0 = a-.115
        for i in range(11):
            y = y0+i*.022
            pts = [(y,.613),(y+.022,.613),(y+.056,.657),(y+.034,.657)]
            poly(s,'black' if i%2 else 'yellow',
                [door_pt(k,u,v,-.0735) for u,v in pts],flip=k>0)
    for y,z,dy,dz in ((7.402,.814,.482,.806),(12.473,.837,-.493,.838)):
        for i in range(29):
            p = y+dy*i/29
            q = z+dz*i/29
            nail(s,'plug',door_pt(k,p,q,-.071),normal,.008)

def tiger(s,k,y):
    # Broken low-contrast stripes on either side of 393d TIGERS.
    for i in range(17):
        pos = y+(i-8)*.051
        t = .909*sin(i*2.442)
        trace = [(pos+.011*t,.723),(pos-.012,.738+.052*(i%2)),
            (pos-.013+.01*t,.794),(pos-.014-.013*t,.832),
            (pos-.02,.888),(pos-.014*t,.92-.032*(i%3)),
            (pos+.015,.901),(pos+.012-.009*t,.861),
            (pos+.019,.837),(pos+.01+.013*t,.803),(pos+.01,.76)]
        poly(s,'cream',[door_pt(k,u,v,.004) for u,v in trace],k>0)

def ohio(s,k):
    # Squadron legend faces the observer on both covers. Forward is
    # left in the port profile, right in the starboard profile.
    for text,y,z,width,height,slant in (
        ('SPIRIT',9.091,1.91,.795,.184,.443),
        ('OF',9.091,1.718,.224,.134,.376),
        ('OHIO',9.091,1.528,.621,.187,.376),
        ('WM',10.944,1.714,.857,.419,.38),
        ('393',9.951-k*.377,.82,.351,.164,.185),
        ('d',9.951-k*.128,.82,.102,.164,.185),
        ('TIGERS',9.951+k*.362,.82,.691,.164,.185)):
        shift = .242*(z-1.718) if text in ('SPIRIT','OHIO') else 0.
        for points in stencil(text,width,height,False,slant):
            poly(s,'cream',[door_pt(k,y+k*(shift+u),z+v,.004) for u,v in points])
    for y in (8.349,11.562):
        tiger(s,k,y)
    for z in (.68,.963):
        poly(s,'cream',[door_pt(k,y,t,.004) for y,t in
             ((7.564,z),(12.338,z),(12.338,z+.023),(7.564,z+.023))],k<0)
    chevron = [(7.484,.837),(7.564,.68),(7.605,.718),(7.58,.755),
               (7.597,.785),(7.58,.819),(7.595,.846),(7.577,.874),
               (7.597,.904),(7.577,.938),(7.599,.966),(7.565,.986)]
    poly(s,'cream',[door_pt(k,y,t,.004) for y,t in chevron],k<0)
    for points in stencil('NO STEP',.149,.021,False):
        poly(s,'cream',[door_pt(k,7.951+.531*u-.84*v,1.429+.84*u+.531*v,.004)
                         for u,v in points],k<0)

def main_shields(root):
    s = batch()
    outline = [(7.31,.769),(7.462,.547),(12.403,.547),(12.563,.775),
               (11.859,2.306),(8.161,2.334)]
    for k in SIDES:
        rim = []
        for scale,dh in ((1.,0.),(1.002,-.011),(1.002,-.057),(1.,-.069)):
            rim.append([door_pt(k,9.94+scale*(y-9.94),1.39+scale*(z-1.39),dh)
                        for y,z in outline])
        poly(s,'dark',rim[0],k<0)
        poly(s,'hatch',rim[-1],k>0)
        surface(s,'stage',rim,True,k>0,False)
        for y,z in line_chain(outline,.142):
            y = 9.94+.977*(y-9.94)
            z = 1.39+.966*(z-1.39)
            nail(s,'lining',door_pt(k,y,z,-.072),(-k,0.,-.128),.006)
        for y in (8.693,11.242):
            for q in (y-.03,y+.03):
                poly(s,'stage',[door_pt(k,b,c,.001) for b,c in
                     ((q,.547),(q+.006,.547),(q+.006,.636),(q,.636))],k<0)
        inner_fittings(s,k)
        ohio(s,k)
    assemble(s,'main-shields','Spirit of Ohio · WM and 393d Tigers')

# Assembly: wheel_wells

def bay_liner(s,poly_,z):
    outline = line_chain(poly_,.032)
    bottom = [point(x,y,False) for x,y in outline]
    top = [(x,y,z) for x,y in outline]
    surface(s,'lining',[bottom,top],True,True,False)
    poly(s,'stage',[(x,y,z) for x,y in poly_],True)
    # Seal, painted reveal, and the small fasteners inside the boundary.
    tube(s,'stage',bottom,.009,7,True)
    tube(s,'wheel',[(x,y,belly(x,y)+.033) for x,y in outline],.009,6,True)
    for j in range(len(poly_)):
        u,v = Vector(poly_[j-1]),Vector(poly_[j])
        w = (v-u).normalized()
        d = Vector((-w.y,w.x,0.))
        for k in seq(.056,.944,max(1,round((v-u).length/.127))):
            x,y = mix(u,v,k)
            nail(s,'plug',point(x,y,False,.076)+.002*d,d,.007)

def bay_floor(s,k):
    x = k*TRACK
    z = 2.925
    for f in (-.694,-.23,.244,.683):
        block(s,'lining',(x+f*k,MAIN-.616,z-.045),(.053,4.109,.107),.023,.004,n=2)
    for f in (-2.617,-2.16,-1.325,-.607,.134,.81,1.106):
        block(s,'hatch',(x,MAIN+f,z-.053),(1.947,.045,.129),.016,.004,n=2)
    for f in (-1.,1.):
        block(s,'lining',(x+.33*k,MAIN+f*.842,z-.05),(.823,.452,.085),.042,.009,n=2)
        block(s,'hatch',(x,MAIN+.31*f,z-.163),(.157,.18,.483),.036,.007)
        for i in range(3):
            xx = x+(.835+i*.054)*k*f
            pin(s,'wire' if i%2 else 'hose',(xx,MAIN-.52,z-.149-.037*i),Y,
                .018 if i<2 else .025,4.143,12)
            for d in (-2.2,-.684,.406,1.135):
                pin(s,'wheel',(xx,MAIN+d,z-.149-.037*i),Y,.031,.031,12)
        for i in range(4):
            yy = MAIN-.273+f*(.616+.47*i)
            xx = x+f*k*.744
            block(s,'hatch',(xx,yy,z-.094),(.172,.055,.263),.019,.007,n=2)
            flexible(s,[(xx,yy,z-.133),(xx-.201,yy,z-.594),
                (x+.054*k,yy+.094,z-.574),(x+.075*k,yy+.207,z-.182)],.011,'wire',False)
    for i in range(4):
        xx = x+k*(.98-.058*i)
        flexible(s,[(xx,MAIN-.462,2.742),(xx,MAIN-.85,2.415),
            (x+k*.237,MAIN-.303,2.241),(x+k*.312,MAIN,2.578)],.012,'hose')

def wheel_wells(root):
    s = batch()
    rim = nose_cut()+[(-x,y) for x,y in nose_cut()[-2:0:-1]]
    bay_liner(s,rim,3.255)
    for k in SIDES:
        block(s,'hatch',(.34*k,NOSE,3.102),(.082,.23,.323),.039,.009)
        block(s,'hatch',(.167*k,NOSE+.714,2.919),(.056,.136,.623),.026,.006)
        block(s,'lining',(.214*k,1.71,3.202),(.05,1.805,.108),.019,.004)
        for j in range(3):
            x = k*(.28-.037*j)
            pin(s,'wire' if j!=1 else 'hose',(x,1.795,3.128),Y,.014,1.722,12)
            for y in (1.194,1.842,2.147,2.386):
                pin(s,'hub',(x,y,3.128),Y,.021,.033,12)
        for y in (1.21,1.885,2.442):
            if k>0:
                block(s,'hatch',(0.,y,3.197),(.766,.041,.123),.014,.005,n=2)
            if y>2.35:
                h = belly(.387,y)
                block(s,'hatch',(.354*k,y,(h+3.21)*.5),(.06,.056,3.21-h),.008,.003,n=2)
        for i in range(3):
            y = 2.042+i*.19
            t = 2.977-i*.074
            flexible(s,[(.332*k,y,3.149),(.213*k,y,2.736),
                    (.266*k,y,t),(.357*k,y+.099,t-.164)],.011)
        ring = [(x*k,y) for x,y in main_cut()]
        bay_liner(s,ring if k>0 else ring[::-1],2.925)
        bay_floor(s,k)
    assemble(s,'wheel-wells','Recessed bays · liners, ribs and looms')

# Assembly: boarding_stairs

def stairwell(s):
    # Shallow lining for the open crew hatch. The sliding section fits
    # inside the visible lip even at intermediate display positions.
    x,y,z = ENTRY
    outline = line_chain(hatch_line(),.025)
    base = [point(u,v,False) for u,v in outline]
    canopy = [(u,v,2.67) for u,v in outline]
    surface(s,'lining',[base,canopy],True,True,False)
    poly(s,'mat',[(u,v,2.67) for u,v in hatch_line()],True)
    for k in SIDES:
        q = y+k*.321
        block(s,'lining',(x+.614,q,2.543),(1.117,.047,.176),.014,.004)
        for f in (.149,.459,.762,1.052):
            block(s,'lightmetal',(x+f,q,2.475),(.037,.047,.349),.013,.004)
            nail(s,'steel',(x+f,q,2.299),(.0,.0,-1.),.009)
        rod(s,'lightmetal',(x+.058,q,2.348),(x+1.074,q,2.341),.019,18,.004)
        flexible(s,[(x+.054,q,2.193),(x+.214,q,2.499),
                (x+.877,q,2.347),(x+1.197,q,2.227)],.012,'hose')
        pin(s,'steel',(x+.044,y+k*.388,z-.041),Y,.019,.059,22)
        block(s,'wheel',(x+.044,y+k*.385,z-.018),(.059,.03,.097),.009,.003)
    for t in (.016,.047):
        tube(s,'boot' if t<.04 else 'lining',[p+Vector((0.,0.,t)) for p in base],.006,7,True)

def stair_door(s):
    x,y,z = ENTRY
    loop = line_chain(hatch_line(.016),.029)
    grid = [(x+f,y+r) for f in seq(.043,RUN-.048,24) for r in seq(.04-WAY,WAY-.04,18)]
    a,tris = constrained(loop,[],grid)
    layer(s,'dark',[point(u,v,False) for u,v in a],tris,True)
    layer(s,'hatch',[(u,v,z+.082) for u,v in a],tris)
    surface(s,'stage',[[point(u,v,False) for u,v in loop],
                        [(u,v,z+.082) for u,v in loop]],True)
    for d in (-.001,.009):
        tube(s,'stage' if d<.0 else 'edge',
             [point(u,v,False,d) for u,v in loop],.0041,6,True)
    pin(s,'hatch',(x+.044,y,z-.041),Y,.017,.714,18)
    for side in SIDES:
        q = y+side*.245
        block(s,'lightmetal',(x+.044,y+.25*side,z-.011),(.046,.064,.079),.009,.003)
        # Close clearance between the rails, with the travel shoes visible
        # on either side of the final upper rung.
        block(s,'wheel',(x+.957,y+.224*side,z+.243),(.242,.038,.103),.008,.003)
        block(s,'strut',(x+.946,y+.192*side,z+.164),(.261,.086,.018),.006,.003)
        base = [(x+.083,z+.078),(x+1.083,z+.078),(x+1.083,z+.176),
                (x+.931,z+.238),(x+.12,z+.237),(x+.089,z+.172)]
        holes = []
        for d in (.29,.584,.875):
            holes.append([(x+d+u,z+.166+v) for u,v in fillet(.091,.043,.021)])
        slab(s,'hatch',(0.,q,0.),X,Z,base,holes,.032)
        beam = [(x+.42,z+.129),(x+.782,z+.258),(x+1.058,z+.283),
                (x+1.078,z+.23),(x+1.017,z+.174),(x+.7,z+.121)]
        slab(s,'strut',(0.,q+.035*side,0.),X,Z,beam,[],.015)
        for u,v in ((.086,.112),(.194,.174),(.443,.165),(.754,.159),(1.025,.213)):
            hinge_bolt(s,(x+u,q,z+v),Y,.019,.051,'wheel')
        # Side stays lie beside the sliding rails.
        linkage(s,'strut',(x+.074,y+.312*side,z+.327),
                (x+.946,y+.287*side,z+.261),.015)
        flexible(s,[(x+.188,q,z+.091),(x+.617,q+.037*side,z+.127),
                (x+.92,q+.083*side,z+.086),(x+1.049,q,z+.168)],.008)
    for i,r in enumerate((.163,.451,.744,1.046)):
        block(s,'lightmetal',(x+r,y,z+.123),(.03,.482,.099),.007,.002,n=3)
        for dy in (-.083,.0,.083):
            block(s,'wheel',(x+r-.017,y+dy,z+.133),(.011,.058,.059),.005,.002,n=2)
    for side in SIDES:
        q = y+.292*side
        block(s,'hatch',(x+.437,q,z+.088),(.779,.041,.055),.016,.004)
        for f in seq(.097,.761,8):
            nail(s,'plug',(x+f,q,z+.116),Z,.006)
    block(s,'hatch',(x+.24,y,z+.483),(.072,.648,.045),.015,.004)
    for side in SIDES:
        rod(s,'strut',(x+.134,y+.307*side,z+.086),(x+.24,y+.307*side,z+.485),.015,14)

def lower_steps(s):
    x,y,z = ENTRY
    for side in SIDES:
        q = y+.177*side
        rail = [(.056,.207),(.117,.183),(.764,.183),(.798,.189),(.803,.374),
                (.106,.374),(.071,.333)]
        holes = []
        for w,r in ((.168,.055),(.394,.094),(.656,.094)):
            holes.append([(w+u,.278+v) for u,v in fillet(r,.073,.022)])
        slab(s,'strut',(x,q,z),X,Z,rail,holes,.019)
        for d in (.099,.253,.517,.774):
            hinge_bolt(s,(x+d,q,z+.243),Y,.012,.027,'lightmetal')
        block(s,'lightmetal',(x+.458,q,z+.19),(.65,.032,.016),.005,.002)
    for d in (.267,.525,.779):
        block(s,'strut',(x+d,y,z+.281),(.028,.375,.183),.008,.002)
        for i in range(6):
            block(s,'wheel',(x+d-.015,y,z+.216+.025*i),(.004,.319,.01),.001)
        for k in SIDES:
            pin(s,'alloy',(x+d,y+k*.177,z+.307),Y,.019,.034,14,.002)
            pin(s,'steel',(x+d,y+k*.197,z+.307),Y,.011,.011,6)
    block(s,'red',(x+.797,y,z+.25),(.008,.105,.045),.003)
    legend(s,'ivory','STEP',(x+.802,y,z+.251),Y,Z,.078,.025,False)

def boarding_stairs(root):
    well = batch()
    stairwell(well)
    assemble(well,'entry-liner','Crew entrance · shallow lined recess')
    s = batch()
    stair_door(s)
    upper = assemble(s,'entry-hatch','Crew ladder · folding upper section',(ENTRY[0]+.044,ENTRY[1],ENTRY[2]-.041))
    joint(upper,'lift',Y,68.8)
    s = batch()
    lower_steps(s)
    lower = assemble(s,'entry-stairs','Crew ladder · sliding lower section',ENTRY,upper)
    joint(lower,'lift',Y,0.,(.833,0.,0.))

# Assembly: windscreens

def surround(side):
    # Local, tangent-plane offsets on a compound surface. Corner mitres
    # are computed in three dimensions to keep a constant frame width.
    outline = glazing(side)
    points = [point(x,y) for x,y in outline]
    out = []
    for j,p in enumerate(points):
        before = (p-points[j-1]).normalized()
        after = (points[(j+1)%len(points)]-p).normalized()
        tangent = (before+after).normalized()
        inward = normal(p.x,p.y).cross(tangent).normalized()
        inward /= max(.51,tangent.dot(before),tangent.dot(after))
        out.append((p.x,p.y,inward.x,inward.y))
    return out

def gasket(shape,k,d,h):
    return [clad(k*(x+u*d),y+v*d,h) for x,y,u,v in shape]

def reveal(s,shape,k,side):
    bands = [
      ('seal',((-.076,.003),(-.07,.004))),
      ('window',((-.07,.004),(-.064,.009),(-.056,.011),(-.034,.011),(-.021,.009))),
      ('metalrim',((-.021,.009),(-.016,.009))),
      ('frit',((-.016,.009),(-.012,.01),(-.006,.01),(.0,.005),(.006,.001),
               (.011,-.006),(.016,-.007))),
      ('mat',((.016,-.007),(.016,-.026),(.02,-.058),(.018,-.084))),
      ('cabin',((.018,-.084),(.006,-.092),(-.034,-.106),(-.061,-.099)))]
    for key,limits in bands:
        rails = [gasket(shape,k,d,h) for d,h in limits]
        surface(s,key,rails,True,k<0)
    for i in range(2,len(shape),6):
        x,y,u,v = shape[i]
        q,r = k*(x-.046*u),y-.046*v
        countersink(s,'window',clad(q,r,.0118),normal(q,r),.0057)
    # Fine line just inside the dark edge on the side panes.
    if side:
        rim = [gasket(shape,k,d,-.0058) for d in (.037,.041)]
        surface(s,'tip',rim,True,k<0)

def windshield(s,shape,k,side):
    outline = [(x+.016*u,y+.016*v) for x,y,u,v in shape]
    inputs = []
    count = 42 if side else 63
    for a in range(2,count):
        for b in range(2,44):
            inputs.append(window(a/count,b/44,side))
    coords,indices = constrained(outline,[],inputs)
    layer(s,'glass2' if side else 'glass',
        [clad(k*x,y,-.007) for x,y in coords],indices,k<0)

def windscreens(root):
    s = batch()
    panes = batch()
    for side in (False,True):
        shape = surround(side)
        for sign in SIDES:
            reveal(s,shape,sign,side)
            windshield(panes,shape,sign,side)
    assemble(s,'window-frames','Four laminated frames · frit and recessed seals')
    assemble(panes,'windscreens','Curved smoke glazing · inset')

# Assembly: flight_deck

def harness(s,x):
    # Webbing rides over the pads. Hand drawn ribbons with edge binding.
    for k in SIDES:
        pts = bezier((x+k*.162,3.987,4.173),(x+k*.153,3.747,4.155),
                     (x+k*.119,3.797,3.845),(x+k*.09,3.644,3.625),16)
        pts += bezier(pts[-1],(x+k*.084,3.609,3.554),(x+k*.058,3.463,3.589),
                      (x+k*.067,3.353,3.578),10)[1:]
        rings = [[pt+Vector((a,0.,0.)) for a in (-.031,.031)] for pt in pts]
        surface(s,'webbing',rings,flip=True)
        for sign in SIDES:
            tube(s,'harness',[pt+Vector((.027*sign,0.,0.)) for pt in pts],.0016,5)
        p = pts[10]
        block(s,'wheel',p,(.084,.023,.062),.005,.003)
        block(s,'webbing',p-Vector((0.,.013,0.)),(.054,.008,.03),.003,.001)
        block(s,'steel',pts[-1],(.065,.061,.025),.009,.002)
    pin(s,'plug',(x,3.408,3.605),Z,.042,.027,24,.003)
    pin(s,'red',(x,3.408,3.618),Z,.031,.013,24,.003)

def seating(s,x):
    # Two unoccupied seats. Only parts visible through the glazing
    # are represented. The internal arrangements are illustrative.
    p = (x,3.914,3.849)
    orient = (X,(0.,1.,-.158),(0.,.158,1.))
    block(s,'cabin',(x,3.69,3.239),(.477,.51,.325),.037,.023)
    block(s,'boot',(x,3.615,3.413),(.537,.655,.102),.058,.027)
    block(s,'canvas',(x,3.613,3.513),(.501,.622,.12),.081,.038)
    block(s,'mat',(x,3.981,3.849),(.524,.108,.922),.032,.023,orient)
    block(s,'canvas',p,(.47,.153,.612),.066,.036,orient,n=6)
    for j in range(6):
        block(s,'canvas',(x,3.812+.0153*j,3.61+.092*j),(.433,.092,.104),.034,.022,orient)
    block(s,'boot',(x,4.067,4.322),(.38,.192,.352),.044,.027,orient)
    block(s,'cushion',(x,3.952,4.331),(.35,.18,.238),.053,.038,orient,n=6)
    for side in SIDES:
        u = x+side*.238
        block(s,'cabin',(u,3.81,3.737),(.057,.193,.417),.029,.009,orient)
        block(s,'canvas',(x+.211*side,3.827,3.916),(.095,.144,.494),.038,.024,orient)
        pin(s,'wheel',(x+.197*side,4.046,4.206),X,.044,.047,22,.007)
        pin(s,'black',(x+.225*side,4.046,4.206),X,.018,.013,6)
        rod(s,'steel',(u,4.063,3.369),(u,4.186,4.298),.022,16)
        tube(s,'hose',bezier((u,4.072,4.163),(u+.062*side,4.172,4.073),
                             (u+.146*side,4.06,3.834),(u+.044*side,3.839,3.61)),.012,9)
        block(s,'black',(x+side*.102,4.102,4.476),(.138,.169,.047),.013,.007)
        block(s,'joint',(x+side*.182,3.981,4.291),(.046,.104,.214),.019,.007,orient)
        pin(s,'metalrim',(x+.208*side,3.972,4.291),X,.022,.005,12)
        arm = x+.292*side
        block(s,'cabin',(arm,3.675,3.502),(.076,.331,.276),.019,.009)
        block(s,'mat',(arm,3.607,3.668),(.082,.381,.061),.017,.011)
        flexible(s,[(x+.218*side,3.894,4.136),(x+.239*side,3.91,4.427),
                    (x+.23*side,4.104,4.487),(x+.19*side,4.102,4.383)],.014,'black',False)
    harness(s,x)

def dashboard(s):
    # Continuous glareshield with recessed instrument faces behind it.
    # A closed forward hood hides the nose-gear recess even in a
    # steep view through the two windshields.
    arch = []
    for t in seq(.0,1.,6):
        rail = []
        for x in seq(-1.102,1.102,48):
            start = 1.611+1.398*(abs(x)/1.273)**2.878
            y = mix(start,2.824+.164*x*x,t)
            h = 3.692+.052*t-.038*x*x
            rail.append((x,y,h))
        arch.append(rail)
    surface(s,'mat',arch)
    rows = []
    for d,z in ((-.511,3.779),(-.322,3.863),(-.111,3.899),(-.024,3.903),
                (.0,3.898),(.011,3.881),(.009,3.848),(-.01,3.836),(-.437,3.781)):
        row = []
        for x in seq(-1.112,1.112,58):
            y = 2.894+.122*x*x
            h = z+.025*cos(8.416*x)-.096*x**6
            row.append((x,y+d,h))
        rows.append(row)
    surface(s,'mat',rows)
    tube(s,'boot',rows[4],.006,8)
    block(s,'cabin',(0.,2.718,3.554),(1.987,.278,.557),.053,.018)
    for k in SIDES:
        for i in range(3):
            x = k*(.198+.276*i)
            block(s,'black',(x,2.878,3.648),(.237,.058,.249),.016,.005)
            block(s,'screen',(x,2.907,3.656),(.195,.012,.181),.006,.002)
            for f in seq(-1.,1.,4):
                block(s,'wheel',(x+f*.081,2.913,3.546),(.021,.016,.009))
        for j in range(3):
            pin(s,'boot',(k*.099,2.876,3.316+.053*j),Y,.016,.031,12)
    block(s,'cabin',(0.,3.696,3.308),(.312,1.56,.426),.022,.012)
    block(s,'joint',(0.,3.337,3.525),(.271,.396,.019),.016,.004)
    for j in range(5):
        for side in SIDES:
            block(s,'mat',(.082*side,3.205+j*.053,3.546),(.097,.028,.029),.007,.003)
    for k in SIDES:
        x = k*.554
        rod(s,'black',(x,3.164,3.08),(x,3.234,3.588),.024,22,.003)
        grip = bezier((x,3.234,3.555),(x,3.2,3.686),
               (x,3.264,3.665),(x,3.257,3.757),14)
        tube(s,'mat',grip,.028,14)
        bead(s,'boot',(x,3.249,3.757),(.052,.042,.04),18,9)
        pin(s,'red',(x+.028*k,3.28,3.772),Y,.012,.012,16,.003)

def deck_shell(s):
    # Dark inside lining is set back from the four glazed apertures.
    block(s,'cabin',(0.,3.621,3.022),(2.813,2.424,.101),.093,.013)
    wall = [(x,4.683,back(x,4.683)-.011) for x in seq(-1.496,1.496,76)]
    wall += [(1.496,4.683,3.041),(-1.496,4.683,3.041)]
    poly(s,'mat',wall,True)
    for yy,zz in ((4.61,4.481),(4.621,4.057)):
        block(s,'cabin',(0.,yy,zz),(2.443,.074,.084),.017,.004)
    block(s,'cabin',(0.,4.629,4.195),(.083,.044,1.586),.009,.004)
    for k in SIDES:
        # Side and forward coamings follow the actual glass boundary.
        lower = []
        for side in (False,True):
            for u in seq(0.,1.,41):
                x,y = window(u,0.,side)
                lower.append(point(k*x,y,True,-.04))
        inner = [p+Vector((-.101*k,.087,-.116)) for p in lower]
        base = [Vector((pt.x,pt.y,3.234)) for pt in inner]
        surface(s,'cabin',[lower,inner,base],flip=k>0)
        tube(s,'mat',inner,.021,9)
        if k>0:
            rod(s,'cabin',(0.,1.697,3.871),(0.,2.799,4.459),.064,22)
        for j in range(3):
            y = 4.087+.199*j
            rod(s,'cabin',(k*.307,y,4.721),(k*.266,4.66,4.586),.026,15)
        rail = [point(k*x,y,True,-.079) for x,y in
              (window(u,1.,True) for u in seq(.0,1.,17))]
        tube(s,'mat',rail,.016,9)
        block(s,'boot',(k*.675,4.595,4.311),(.42,.158,.379),.044,.019)
        seating(s,k*.554)

def flight_deck(root):
    s = batch()
    deck_shell(s)
    dashboard(s)
    assemble(s,'flight-deck','Side-by-side seats · coaming and recessed displays')

# Assembly: front_panels

def nose_triangles(s):
    # The three metallic panels on the forehead have narrow dark surrounds
    # and pale rings. Their finish varies with the illumination.
    center = [(-.554,1.113),(-.239,.925),(.0,.76),(.239,.925),(.554,1.113)]
    center.extend([(.312,1.136),(.0,1.147),(-.312,1.136)])
    paint_panel(s,'oxide',center,.006,step=.017)
    stripe(s,'seal',center,.016,.009,True,True,.024)
    stripe(s,'iron',[(0.,.77),(.0,1.145)],.008,.009)
    for x in (-.276,-.092,.092,.276):
        circlet(s,'chalk',x,1.055,.054,.007,.009)
        circlet(s,'amber',x,1.055,.041,.012,.009,n=28)
    for side in SIDES:
        box = [(side*x,y) for x,y in
               ((.711,1.358),(.864,1.254),(1.482,1.679),(1.326,1.812))]
        paint_panel(s,'oxide',box,.005,step=.019)
        stripe(s,'seal',box,.015,.009,True,True,.017)
        a = (.791,1.32)
        b = (1.406,1.746)
        for f in (.182,.397,.608,.818):
            x = side*mix(a[0],b[0],f)
            y = mix(a[1],b[1],f)
            circlet(s,'cream',x,y,.061,.007,.009)
            circlet(s,'iron',x,y,.045,.012,.008,n=24)
        for x,y in line_chain(box,.071):
            nail(s,'metalrim',clad(x,y,.011),normal(x,y),.004)
        arch = []
        for t in seq(0.,1.,32):
            x,y = window(t,0.,False)
            arch.append((side*x,y-.145))
        stripe(s,'stage',arch,.012,.004,True,False,.029)
        stripe(s,'patch',[(side*x,y) for x,y in
            ((.084,1.36),(.335,1.175),(.788,1.209),(.985,1.339),(1.198,1.331))],.029,.005)
        stripe(s,'stage',[(side*x,y) for x,y in
            ((.0,.217),(.935,.866),(1.563,1.294),(2.442,1.927))],.007,.004)
        line = [(side*x,y) for x,y in
                ((.87,.894),(1.185,1.11),(1.057,1.206),(.728,.984))]
        stripe(s,'stage',line,.009,.006,True,True)
        for j in range(3):
            x,y = side*(.933+.059*j),.994+.033*j
            nail(s,'cream',clad(x,y,.006),normal(x,y),.007)
    for x,y in line_chain(center,.081):
        nail(s,'brass',clad(x,y,.011),normal(x,y),.0043)

def cheek_lines(s,k):
    # Short witness bars flank the canopy gasket.
    for i in range(4):
        x,y = 1.563+i*.036,4.553+i*.006
        stripe(s,'chalk' if i<2 else 'seal',[(k*x,y),(k*x,y+.084)],.014,.008)
    corners = [(1.76,4.22),(1.84,4.299),(1.816,4.448),(1.722,4.394)]
    stripe(s,'cream',[(k*x,y) for x,y in corners],.009,.009,True,True)
    for x,y in ((1.961,4.216),(2.067,4.146),(2.465,4.386),(2.134,6.193)):
        for t in SIDES:
            stripe(s,'patch',[(k*x,y),(k*(x+t*.048),y+t*.004)],.01,.006)
    # Small recessed oval and access seals on either shoulder.
    x,y = 2.476,3.781
    for r,t,d,color in ((.13,.007,.005,'patch'),(.116,.016,.006,'stage'),(.101,.024,.007,'boot')):
        circlet(s,color,k*x,y,r,t,d)
    paint_panel(s,'joint',[(k*(x+.091*cos(t)),y+.091*sin(t))
                  for t in seq(.0,tau,36)[:-1]],.006,step=.024)
    stripe(s,'seal',[(k*(x+u),y+v) for u,v in
           ((-.25,-.186),(-.12,-.263),(.235,-.014),(.197,.267),(-.222,.267))],
           .006,.004,True,True)
    for dx in (-.194,.166):
        for dy in (.0,.171):
            countersink(s,'stage',clad(k*(x+dx),y+dy,.005),normal(k*(x+dx),y+dy),.005)
    stripe(s,'stage',[(k*u,v) for u,v in
        ((1.567,4.46),(1.561,4.593),(1.446,4.799),(1.253,4.772),
         (1.184,4.971),(.967,4.829),(.877,4.991),(.656,4.853),
         (.489,4.994),(.311,4.854),(.139,4.991),(.0,4.898))],.01,.006)

def roof_panels(s,k):
    # Interlocking seals on the crown. Two pale dashed rectangles are
    # separate from the darker stepped outlines around them.
    p = [(.0,3.383),(.157,3.256),(.331,3.381),(.512,3.247),(.694,3.367),
         (.782,3.316),(.913,3.528),(1.037,3.565),(1.143,3.771)]
    stripe(s,'stage',[(k*x,y) for x,y in p],.012,.007)
    lip = [(.0,3.142),(.157,3.021),(.331,3.146),(.512,3.014),
            (.621,3.09),(.677,3.055),(.732,2.935)]
    stripe(s,'patch',[(k*x,y) for x,y in lip],.027,.006)
    field = [(.0,5.32),(.22,5.151),(.401,5.308),(.57,5.156),(.755,5.294),
             (.941,5.146),(1.087,5.26),(1.174,5.152),(1.247,5.125)]
    chain = [(k*x,y) for x,y in field]
    stripe(s,'patch',chain,.119,.006,True,False,.024)
    stripe(s,'stage',[(k*x,y-.097) for x,y in field],.007,.008)
    stripe(s,'stage',[(k*x,y+.094) for x,y in field],.007,.008)
    dash = [(k*x,y) for x,y in ((.141,3.675),(.811,3.725),(.805,4.43),(.141,4.404))]
    white_dashes(s,'chalk',dash,.018,.123)
    flat_type(s,'cream','CUT HERE',.477*k,4.072,.243,.036,pi)
    # Red rescue warning triangle. Each symbol follows the body taper.
    marks = [(k*x,y) for x,y in ((.924,4.228),(1.129,4.394),(1.097,4.068))]
    paint_panel(s,'red',marks,.009,step=.016)
    stripe(s,'chalk',marks,.007,.011,True,True,.013)
    pin(s,'ivory',clad(1.036*k,4.224,.01),normal(1.036*k,4.224),.029,.009,16)
    stripe(s,'cream',[(k*1.063,4.248),(k*1.102,4.299)],.008,.016)
    p = clad(k*1.197,4.552,.006)
    n = normal(k*1.197,4.552)
    countersink(s,'metalrim',p,n,.021)
    nail(s,'void',p+.004*n,n,.014)

def front_panels(root):
    s = batch()
    nose_triangles(s)
    for k in SIDES:
        roof_panels(s,k)
        cheek_lines(s,k)
    stripe(s,'stage',[(0.,2.817),(0.,3.236)],.008,.007)
    for y in (3.558,4.602,5.067):
        countersink(s,'steel',clad(0.,y,.006),normal(0.,y),.013,True)
    assemble(s,'crown-panels','Scalloped seals, brow panels and crew markings')

# Assembly: squadron_details

def shield_line(s,k,x,y,path,width=.009,ink='cream'):
    points = [shoulders_uv(k,x,y,.005*u,.005*v) for u,v in path_xy(path)]
    stripe(s,ink,points,width,.013,step=.019)

def shield_fill(s,k,x,y,path,ink='cream',h=.009):
    outline = [shoulders_uv(k,x,y,.005*u,.005*v) for u,v in path_xy(path)]
    paint_panel(s,ink,outline,h,step=.019)

def badge(s,k,second):
    # Hand-drawn shield, scroll, feathers and lightning flash. The visible
    # short marks on the scroll are not a transcription of its fine type.
    x,y = (1.517,6.624) if second else (1.443,5.843)
    shield_line(s,k,x,y,'-38,41 -32,48 32,48 38,41 / Q 31,32 35,14 / C 42,-14 29,-17 14,-21 / Q 4,-24 0,-29 / Q -4,-24 -14,-21 / C -29,-17 -42,-14 -35,14 / Q -31,32 -38,41',.012)
    shield_line(s,k,x,y,'-35,14 / C -43,18 -50,12 -48,6 / Q -50,-3 -47,-10 / -44,-11 / C -50,-25 -24,-31 -18,-34 / Q -5,-39 0,-45 / Q 5,-39 18,-34 / C 24,-31 50,-25 44,-11 / 47,-10 / Q 50,-3 48,6 / C 50,12 43,18 35,14',.008)
    for sign in SIDES:
        for j in range(10):
            u = (4+4.*j)*sign
            v = -34+2.*j+.082*j*j
            a = shoulders_uv(k,x,y,.005*(u-.85),.005*v)
            b = shoulders_uv(k,x,y,.005*(u-1.8*sign),.005*(v+5.4))
            stripe(s,'cream',[a,b],.005,.01)
        a = shoulders_uv(k,x,y,.219*sign,.036)
        b = shoulders_uv(k,x,y,.217*sign,-.059)
        stripe(s,'cream',[a,b],.007,.014)
    if second:
        shield_fill(s,k,x,y,'-30,-12 10,44 31,44')
        shield_fill(s,k,x,y,'-28,-14 22,31 15,13 23,18')
        shield_line(s,k,x,y,'-23,-8 20,38',.004,'paint')
    else:
        for sign in SIDES:
            shape = [(3,0),(9,5),(13,18),(25,36),(29,40),(30,34),(24,22),
                     (29,28),(29,21),(25,14),(28,16),(25,6),(22,4),(25,5),
                     (21,-2),(16,-4),(17,-7),(9,-10),(4,-9)]
            contour = [shoulders_uv(k,x,y,.005*sign*u,.005*v) for u,v in shape]
            paint_panel(s,'cream',contour,.009,step=.018)
            a = shoulders_uv(k,x,y,.028*sign,-.031)
            for j in range(4):
                b = shoulders_uv(k,x,y,sign*(.109+.005*j),.017+.041*j)
                stripe(s,'window',[a,b],.003,.013,step=.023)
        shield_line(s,k,x,y,'0,-14 0,32',.009)
        shield_line(s,k,x,y,'-9,-10 9,-10',.009)
        shield_line(s,k,x,y,'-16,31 -4,34 4,39 14,33 20,34',.008)
        for t in range(4):
            u,v = shoulders_uv(k,x,y,.051*cos(t*pi*.5),.109+.04*sin(t*pi*.5))
            nail(s,'cream',clad(u,v,.012),normal(u,v),.009,5)

def rescue(s,k):
    x,y = 1.812,5.315
    arrow = [(-.273,0.),(-.123,.096),(-.123,.055),(.269,.055),
             (.269,-.055),(-.123,-.055),(-.123,-.097)]
    shape = [shoulders_uv(k,x,y,k*u,v) for u,v in arrow]
    paint_panel(s,'red',shape,.009,step=.016)
    stripe(s,'chalk',shape,.007,.012,True,True,.02)
    shoulder_type(s,'ivory',k,x,y,'RESCUE',.067*k,0.,.322,.076,.014)
    stencil_card(s,1.438,5.118,k,.454,.187,5)
    stencil_card(s,1.971,5.35,k,.267,.106,3)
    for a,b in ((1.625,5.003),(1.754,5.708),(1.849,5.769),(1.327,6.235)):
        countersink(s,'window',clad(k*a,b,.005),normal(k*a,b),.007,True)

def squadron_details(root):
    s = batch()
    for side in SIDES:
        for alternate in (False,True):
            badge(s,side,alternate)
        rescue(s,side)
    assemble(s,'crew-markings','Shoulder shields · rescue markings and warning cards')

# Assembly: upper_walkways

def rail_map(s,k):
    # The pairs of white guard lines form long, narrow closed walks.
    fore = [(3.068,5.037),(4.176,4.26),(7.822,6.808),(7.537,7.208),
            (5.665,5.896),(5.443,6.042),(5.18,5.894),(4.789,5.982),
            (4.179,5.593),(3.596,5.91),(3.068,5.979)]
    side = [(8.204,7.083),(8.618,7.373),(7.931,8.633),(7.931,11.95),
            (7.625,12.194),(7.318,11.98),(7.418,8.654)]
    aft = [(7.241,12.164),(7.653,12.446),(6.095,13.532),
           (6.097,16.391),(12.816,11.69),(13.18,11.945),
           (5.851,17.081),(5.71,16.998),(5.711,13.241)]
    outer = [(13.278,12.004),(13.691,11.717),(14.548,12.313),(22.163,17.646),
             (22.789,16.742),(23.186,17.026),(22.292,18.318)]
    for lane in (fore,side,aft,outer):
        stripe(s,'cream',[(k*x,y) for x,y in lane],.024,.007,True,True,.049)
    # Thin stripes over the nacelle follow the upper shroud, staying
    # clear of the openable panels.
    for band in (
       [(2.734,10.149),(5.235,10.149),(5.235,10.491),(2.734,10.491)],
       [(5.408,10.149),(5.9,10.149),(5.9,10.49),(5.408,10.49)]):
        hood_path(s,'cream',k,band,.017,.006,True)
    stripe(s,'cream',[(k*x,y) for x,y in
        ((5.944,10.149),(7.395,10.149),(7.395,10.492),(5.944,10.492))],.019,.007,True,True)
    # A small warning reads down the cheek of the shoulder intake.
    for shape in stencil('NO STEP',.134,.055,False):
        face = []
        for u,v in shape:
            x,y = 5.204+u,6.835-.212*u+k*v
            face.append((k*x,y,hood(x,y)+.008))
        poly(s,'cream',face)
    fine = [(5.084,7.633),(5.312,7.723),(5.411,7.857),(5.493,8.211),
            (5.508,8.575),(5.241,8.423),(5.088,8.278)]
    hood_path(s,'patch',k,fine,.015,.005,True)
    for j in range(4):
        a = 7.735+j*.126
        hood_path(s,'cream',k,[(5.322,a),(5.326,a+.066)],.017,.009)
    for y in (7.912,8.192):
        hood_path(s,'cream',k,[(5.38,y),(5.399,y+.019)],.02,.009)
    # Delicate stencils centered on the walks.
    for x,y,a in ((5.62,5.55,.61),(7.644,9.607,pi*.5),(5.905,14.688,pi*.5),
                  (9.3,14.465,-.611),(15.562,13.311,.611),(20.68,16.91,.611)):
        flat_type(s,'cream','WALK WAY',x*k,y,.382,.049,a*k,.008)
    for x in (15.123,17.779,20.728,22.42):
        y = EDGE*x+.864
        flat_type(s,'cream','NO STEP',x*k,y,.327,.051,.611*k,.006)
    for x,y,rot in ((2.845,3.63,.61),(3.58,3.52,.61),(6.564,9.211,.0),
                    (8.591,9.2,pi*.5),(10.773,10.586,.611),(23.776,18.088,-.611)):
        flat_type(s,'cream','NO STEP',x*k,y,.269,.044,k*rot,.006)

def air_mark(s,k):
    # Monochrome US marking on the upper port and lower starboard wing.
    up = k>0
    x = 18.263*k
    y = 14.163
    h = .011
    r = .286
    field = [(x+r*cos(a),y+r*sin(a)) for a in seq(.0,tau,52)[:-1]]
    for sign in SIDES:
        for radius,dz,key,rise in ((.578,.119,'cream',.0),(.567,.033,'stage',.001)):
            pts = [(x+sign*u,y+v) for u,v in ((.247,-dz),(radius,-dz),(radius,dz),(.247,dz))]
            paint_panel(s,key,pts,h+rise,up,step=.043)
    paint_panel(s,'cream',field,h+.003,up,step=.039)
    star = []
    for i in range(10):
        u = r*(.859 if i%2==0 else .337)
        a = -pi*.5+tau*i/10.
        star.append((x+u*cos(a),y+u*sin(a)))
    paint_panel(s,'band',star,h+.005,up,step=.031)

def spine(s):
    for y in (5.814,9.151,10.64,13.877,14.798,15.773):
        shape = [(0.,y-.154),(.216,y),(.0,y+.154),(-.216,y)]
        stripe(s,'stage',shape,.008,.005,True,True)
    hatch = [(-.347,7.915),(.0,7.67),(.347,7.915),(.347,8.795),(-.347,8.795)]
    paint_panel(s,'band',hatch,.004,step=.038)
    stripe(s,'seal',hatch,.017,.006,True,True)
    field = [(x*.78,8.319+(y-8.319)*.81) for x,y in hatch]
    paint_panel(s,'edge',field,.007,step=.026)
    stripe(s,'stage',field,.011,.009,True,True)
    for sign in SIDES:
        x = sign*.194
        stripe(s,'stage',[(x,7.996),(x,8.662)],.019,.011)
        for y in (7.966,8.274,8.409,8.721):
            countersink(s,'stage',clad(.296*sign,y,.007),normal(.296*sign,y),.009)
        anchors = [(sign*x,y) for x,y in
             ((.554,8.059),(.856,8.059),(.856,9.103),(.554,9.103))]
        stripe(s,'patch',anchors,.013,.006,True,True)
        flat_type(s,'cream','NO STEP',sign*.702,8.587,.249,.042,sign*pi*.5)
        p = [(.79*sign,.0),(.967*sign,0.),(.967*sign,-.619),(.84*sign,-.716),
             (.626*sign,-.58),(.621*sign,-.119)]
        stripe(s,'band',[(x,12.821+y) for x,y in p],.01,.004,True,True)
    for i in range(3):
        q = 9.611+i*.368
        stripe(s,'stage',[(-.286,q),(-.104,q+.122),(.104,q+.122),(.286,q)],.009,.005)
    stripe(s,'stage',[(-.44,7.62),(-.44,6.499),(0.,6.191),(.44,6.499),(.44,7.62)],.011,.004)
    white_dashes(s,'patch',[(-.36,6.467),(.36,6.467),(.36,7.315),(-.36,7.315)],.017,.115)
    flat_type(s,'cream','SERVICE',.0,6.858,.324,.054)
    # Two pale serials on the graded shoulders of the spine.
    for k in SIDES:
        turn = k*pi*.5
        flat_type(s,'chalk','1070',k*1.309,11.668,1.413,.352,turn,.011)
        flat_type(s,'chalk','AF',k*1.225,11.668-k*.936,.283,.148,turn,.011)
        flat_type(s,'chalk','82',k*1.408,11.668-k*.936,.276,.138,turn,.011)
        for y in (13.827,15.106):
            stripe(s,'cream',[(k*.011,y),(k*.114,y)],.033,.006)
        for x,y in ((.54,12.527),(.899,15.353)):
            stripe(s,'cream',[(k*x,y),(k*x,y+.139)],.039,.007)
            stripe(s,'band',[(k*(x-.062),y),(k*(x-.062),y+.139)],.021,.007)
        stripe(s,'stage',[(k*.648,15.308),(k*.798,15.308)],.098,.005)
    aft = [(0.,16.154),(.109,16.241),(.109,16.612),(.0,16.694),(-.109,16.612),(-.109,16.241)]
    paint_panel(s,'tip',aft,.005)
    stripe(s,'stage',aft,.019,.006,True,True)

def upper_walkways(root):
    s = batch()
    spine(s)
    for k in SIDES:
        rail_map(s,k)
        air_mark(s,k)
    assemble(s,'walkways','Guard lines, national markings and crown serial')

# Assembly: lower_panels

def cheek_lower(s,k):
    # Pentagonal access fields and four inset circles on the flanks.
    points = [(2.58,2.162),(4.468,3.478),(2.731,4.611),(1.528,3.506),(1.451,2.877)]
    shape = [(k*x,y) for x,y in points]
    paint_panel(s,'band',shape,.0034,False,.034)
    stripe(s,'stage',shape,.164,.006,False,True,.018)
    stripe(s,'edge',shape,.14,.0078,False,True,.017)
    inside = [(k*(2.594+.91*(x-2.594)),3.314+.91*(y-3.314)) for x,y in points]
    stripe(s,'seal',inside,.014,.01,False,True,.018)
    for a,b in ((2.061,2.768),(3.67,3.88)):
        p = clad(k*a,b,.011,False)
        n = normal(k*a,b,False)
        countersink(s,'edge',p,n,.012,True)
    for x,y in ((1.538,3.09),(3.013,3.903)):
        stripe(s,'cream',[(k*x,y),(k*(x+.061),y+.055)],.017,.012,False)
    for x,y in ((3.44,4.66),(3.699,4.723),(3.955,4.781),(4.214,4.842)):
        x *= k
        # Stepped metal rim, inner bevel and dark centre.
        for r,width,h,key in ((.121,.018,.004,'stage'),(.104,.013,.005,'metalrim'),
                               (.093,.012,.006,'lining'),(.074,.024,.007,'black')):
            circlet(s,key,x,y,r,width,h,False)
        disk = [(x+.064*cos(a),y+.064*sin(a)) for a in seq(.0,tau,26)[:-1]]
        paint_panel(s,'joint',disk,.0068,False,.02)
        for dy in (-.024,.016):
            stripe(s,'boot',[(x-.048,y+dy),(x+.044,y+dy)],.009,.008,False)
    for x,y in ((3.992,4.252),(4.113,4.289),(4.9,4.16)):
        stripe(s,'cream',[(k*x,y),(k*(x+.066),y+.046)],.009,.006,False)
    outline = [(.647,2.434),(.851,2.291),(1.056,2.434),(1.048,2.675),
               (.854,2.802),(.65,2.656)]
    stripe(s,'seal',[(k*u,v) for u,v in outline],.017,.005,False,True)
    stripe(s,'stage',[(k*u,v) for u,v in
          ((.875,2.793),(1.037,3.395),(1.247,3.851),(1.793,4.251),
           (2.171,4.717),(3.545,5.678),(4.985,6.692))],.015,.005,False)
    stripe(s,'stage',[(k*u,v) for u,v in
          ((2.74,4.681),(3.154,5.066),(3.382,4.904))],.011,.005,False)
    stripe(s,'stage',[(k*u,v) for u,v in ((1.377,2.887),(1.138,2.692),(1.215,2.395))],
           .008,.005,False)
    for u,v in ((1.856,4.121),(2.642,5.186),(3.074,5.55),(3.53,6.006)):
        countersink(s,'stage',clad(k*u,v,.007,False),normal(k*u,v,False),.014,True)

def bay_edges(s,k):
    # Closed belly access covers. They terminate at the visible wells and
    # the central trailing panel. The interior is outside this study.
    group = [
        [(1.224,5.987),(1.464,5.802),(1.798,6.031),(2.052,5.826),
         (2.518,6.137),(2.791,5.977),(3.134,6.218),(3.388,6.094),
         (3.714,6.33),(3.994,6.182),(4.276,6.38),(4.769,6.899)],
        [(1.217,12.913),(1.47,12.757),(1.78,12.959),(2.06,12.77),
         (2.427,13.027),(2.794,12.868),(3.251,13.176),(3.519,12.993),
         (3.91,13.254),(4.342,13.083),(4.731,12.762)],
        [(4.747,6.885),(5.281,7.257),(5.337,7.799)],
        [(4.747,12.771),(5.21,12.44),(5.373,12.536)],
        [(7.37,7.984),(7.843,8.306),(7.843,11.285),(7.375,11.617)]]
    for pts in group:
        stripe(s,'stage',[(k*u,v) for u,v in pts],.018,.006,False)
    for x,y0,y1 in ((1.234,5.978,12.919),(2.414,6.07,13.042),
                    (3.821,6.243,13.212),(4.742,6.87,12.748),
                    (7.315,8.213,11.644)):
        stripe(s,'seal',[(k*x,y0),(k*x,y1)],.014,.004,False)
        stripe(s,'edge',[(k*(x+.036),y0+.034),(k*(x+.036),y1-.033)],.029,.0034,False)
    for y in (8.108,11.967):
        path = []
        for x in seq(2.455,4.693,20):
            path.append((k*x,y-.041*cos((x-2.455)*13.6)))
        stripe(s,'stage',path,.012,.005,False)
    for y in (8.532,10.986):
        for x in (3.179,4.289):
            p = x*k
            circlet(s,'stage',p,y,.093,.019,.006,False)
            circlet(s,'band',p,y,.068,.026,.007,False)
            surface_pos = clad(p,y,.008,False)
            countersink(s,'joint',surface_pos,normal(p,y,False),.061)
        for q in (y-.134,y+.047):
            stripe(s,'patch',[(2.198*k,q),(2.413*k,q+.021)],.032,.007,False)
    for x,y in ((3.315,7.036),(2.862,12.265)):
        circlet(s,'seal',x*k,y,.181,.015,.006,False)
        circlet(s,'stage',x*k,y,.139,.024,.006,False)
        for phase in seq(0.,tau,12)[:-1]:
            u,v = k*(x+.155*cos(phase)),y+.155*sin(phase)
            nail(s,'plug',clad(u,v,.007,False),normal(u,v,False),.011)
    for y in (9.075,9.664,10.208):
        for x in (2.174,3.511,4.506):
            path = [(k*(x+u),y+v) for u,v in fillet(.059,.099,.024,2)]
            stripe(s,'stage',path,.009,.005,False,True,.026)
            for v in (y-.061,y+.061):
                countersink(s,'edge',clad(k*x,v,.009,False),normal(k*x,v,False),.012)
    for p in (
         [(7.438,11.738),(10.095,13.61)],[(7.827,8.263),(8.702,7.024)],
         [(5.076,6.764),(6.569,5.718)],[(2.877,13.766),(3.933,14.498),(5.112,13.678)],
         [(1.134,17.168),(2.889,15.961),(4.074,16.787)]):
        stripe(s,'band',[(x*k,y) for x,y in p],.016,.0046,False)
    for i in range(4):
        y = 8.103+i*.93
        w = [(k*u,v) for u,v in ((7.543,y),(7.779,y+.163),(7.752,y+.239),(7.552,y+.217))]
        stripe(s,'stage',w,.011,.004,False,True)
    for x,y,r in ((4.257,8.902,.0),(3.503,7.036,pi*.5),
                  (3.561,8.929,pi*.5),(2.037,8.27,-pi*.5)):
        flat_type(s,'patch','ACCESS',x*k,y,.211,.044,k*r,.007,False)

def lower_panels(root):
    s = batch()
    for k in SIDES:
        cheek_lower(s,k)
        bay_edges(s,k)
        p = [(k*u,v) for u,v in
            ((.0,2.72),(.454,2.761),(.45,3.812),(.197,3.991),(.0,3.861))]
        stripe(s,'stage',p,.019,.005,False)
        stripe(s,'seal',[(.375*k,6.15),(.375*k,12.867)],.014,.005,False)
        stripe(s,'stage',[(.0,6.082),(.179*k,6.192),(.439*k,6.037),(.782*k,6.229),
                          (1.016*k,6.056),(1.218*k,6.184)],.012,.006,False)
    stripe(s,'stage',[(0.,6.085),(.0,12.991)],.011,.006,False)
    for y in (4.22,6.633,7.28,13.474,15.307,16.258):
        p = point(.0,y,False,-.006)
        countersink(s,'edge',p,normal(.0,y,False),.022,True)
    assemble(s,'ventral-panels','Pentagonal cheek panels · sealed belly access and witness marks')

# Assembly: outer_bands

def leading_band(s,k,up):
    # Broad colour break parallel to the leading edge, broken into
    # discrete access spans near the tips.
    below = -1. if not up else 1.
    xs = seq(.004,25.916,676)
    sections = []
    for t in seq(.0,1.,8):
        row = []
        for x in xs:
            q = EDGE*x
            w = (.219+.279*fade(x,4.53,9.016))*fade(x,26.114,24.688)
            d = mix(.018*fade(x,0.,.162),w,t)
            row.append(point(k*x,q+d,up,below*.0025))
        sections.append(row)
    surface(s,'band',sections,flip=(k>0)!=up)
    end = [(k*x,EDGE*x+(.219+.279*fade(x,4.53,9.016))*fade(x,26.114,24.688))
           for x in seq(2.442 if up else .005,25.919,168)]
    stripe(s,'stage',end,.008,.0046,up,step=.041)
    for i,x in enumerate((2.454,4.528,6.738,8.437,10.663,12.887,
                14.447,16.604,19.186,21.217,23.623,24.786)):
        delta = .219+.279*fade(x,4.53,9.016)
        stripe(s,'stage',[(k*x,EDGE*x+.027),
               (k*(x-.464*delta),EDGE*x+.667*delta)],.009,.0047,up,step=.017)
        for j in range(3):
            u = x-.043-j*.027
            y = EDGE*x+.067+j*.054
            pos = clad(k*u,y,.006,up)
            nail(s,'patch',pos,normal(k*u,y,up),.005)
    for anchor in (5.71,10.22,15.8,20.936,23.295):
        p = []
        for x in seq(anchor,anchor+.811,6):
            p.append((k*x,EDGE*x+.588))
        stripe(s,'edge',p,.039,.0038,up,step=.033)

def surface_fields(s,k):
    # Slight value changes on the visible dielectric patches and
    # worn-through seals. Tonal variation is added in the last pass.
    shape = [(2.226,2.061),(4.546,3.705),(4.256,4.097),(1.958,2.478)]
    strip = [(8.459,6.592),(12.103,9.143),(11.828,9.521),(8.215,6.978)]
    for pts,color in ((shape,'stage'),(strip,'band')):
        boundary = [(k*x,y) for x,y in pts]
        paint_panel(s,color,boundary,.0038,step=.027)
        stripe(s,'stage',boundary,.012,.0055,True,True,.034)
    for j in range(3):
        x = 2.317+.711*j
        y = .704*x+.539
        panel = [(k*u,v) for u,v in ((x,y),(x+.584,y+.411),
            (x+.395,y+.67),(x-.191,y+.263))]
        paint_panel(s,'band' if j%2==0 else 'dark',panel,.006,step=.028)
    small = [(10.601,8.647),(10.982,8.102),(11.319,8.336),(10.938,8.882)]
    path = [(k*x,y) for x,y in small]
    stripe(s,'stage',path,.027,.006,True,True,.031)
    for x,y in ((10.934,8.498),(8.965,6.978)):
        stripe(s,'patch',[(k*x,y),(k*(x+.105),y+.072)],.024,.007)
    stripe(s,'stage',[(k*4.477,3.698),(k*4.01,4.365)],.029,.007)
    # Fine tip outline, clipped before the hinge line.
    chase = [(23.449,16.987),(23.161,17.387),(23.217,17.48),
             (23.035,17.74),(23.088,17.838),(22.922,18.073),
             (22.975,18.159),(22.803,18.39),(22.846,18.482),
             (22.689,18.689),(22.72,18.78),(22.354,19.299)]
    seal = [(21.411,18.421),(22.202,18.968),(22.296,19.282),
            (22.113,19.559),(22.533,19.844),(24.863,18.206),
            (24.698,17.983),(24.096,17.551)]
    for up in (False,True):
        stripe(s,'stage',[(k*x,y) for x,y in chase],.014,.005,up)
        stripe(s,'band',[(k*x,y) for x,y in seal],.029,.005,up)
        for a,b,c,t,d in AFT:
            outline = [aft_point(p,d+.117,t) for p in (a+.057,b-.048,b+.047,c-.146)]
            stripe(s,'stage',[(k*x,y) for x,y in outline],.009,.004,up)
            for p in seq(a+.162,c-.156,17):
                x,y = aft_point(p,d+.148,t)
                nail(s,'edge',clad(k*x,y,.005,up),normal(k*x,y,up),.007)
        for x in (14.281,15.718,17.196,18.548,20.067,21.442):
            y = EDGE*x+3.414
            if y<rear_edge(x)-1.745:
                p = [(k*u,v) for u,v in
                    ((x-.216,y),(x-.028,y+.125),(x+.092,y-.042),(x-.084,y-.166))]
                stripe(s,'stage',p,.009,.004,up,True)
                nail(s,'edge',clad(k*x,y,.006,up),normal(k*x,y,up),.012)
    flat_type(s,'patch','NO STEP',k*22.895,19.12,.299,.048,-.611*k)

def outer_bands(root):
    s = batch()
    for k in SIDES:
        surface_fields(s,k)
        for up in (True,False):
            leading_band(s,k,up)
    assemble(s,'leading-bands','Leading edge changes · seal lines and access fields')

# Assembly: tip_lenses

def tip_fairing(s,k,up):
    x,y = 24.274*k,18.218
    p = point(x,y,up)
    w = normal(x,y,up)
    u = (Vector(X)-w*w.x).normalized()
    v = w.cross(u).normalized()
    direction = 'ruby' if k>0 else 'green'
    rim = [(x+a,y+b) for a,b in fillet(.154,.187,.032)]
    paint_panel(s,'stage',rim,.0036,up,step=.023)
    stripe(s,'seal',rim,.009,.005,up,True)
    for a in SIDES:
        for b in SIDES:
            pt = clad(x+.122*a,y+.143*b,.006,up)
            countersink(s,'wheel',pt,w,.008,True)
    # A low housing, twin lights and individual optical covers. The
    # coloured outboard lamp is oriented towards the closest tip.
    block(s,'tip',p+.018*w,(.183,.179,.039),.039,.007,(u,v,w),5)
    block(s,'graphite',p+.036*w,(.166,.149,.015),.036,.003,(u,v,w),4)
    for side in SIDES:
        d = (w+.519*k*side*u).normalized()
        c = p+.039*k*side*u+.046*w
        key = direction if side>0 else 'beacon'
        pin(s,'alloy',c,d,.039,.027,28,.004)
        torus(s,'tip',c+.011*d,d,.033,.004,30,7)
        pin(s,key,c+.014*d,d,.027,.015,28,.003)
        revolve(s,'lens',c,d,[(.01,.032),(.017,.032),(.024,.031),
              (.03,.025),(.033,.016),(.034,.002)],34)
        nail(s,'lens',c+.034*d,d,.0022)
    edge = [p+.041*w+a*u+b*v for a,b in fillet(.093,.084,.031)]
    tube(s,'steel',edge,.003,7,True)

def tip_lenses(root):
    s = batch()
    for k in SIDES:
        for up in (True,False):
            tip_fairing(s,k,up)
    assemble(s,'navigation-lights','Four outboard light pods · red, green and white')

# Assembly: surface_finish

def weather_tint(part,x,q,z):
    # Painted panel colour, varying at scales supported by the local
    # tessellation. The curves modulate the material in linear light.
    xx = abs(x)
    width = (1.-.5*fade(xx,6.,16.35))
    if part=='outlet':
        # Muted blue-black at the mouth, bronze and straw towards the
        # centre of the apron, grey oxide and streaks near the aft lip.
        t = clamp((q-14.15)/(rear_edge(xx)-14.15))
        local = (xx-mix(2.579,2.221,t))/mix(2.78,3.692,t)
        plume = .76+.24*cos(tau*local*2.04+.162)*sin(pi*t)
        shade = .153+.894*fade(t,.114,.327)-.429*fade(t,.512,.822)
        shade += .204*fade(t,.88,.993)
        shift = sin(4.316*x+.623*q)
        bands = sin(19.11*local+shift)*sin(11.206*q+.87*local)
        bleed = cos(76.23*local+.42*shift)+.49*sin(158.32*local+.121*t)
        wave = sin(38.31*t+2.*shift)*sin(2.34*xx+1.25*q)
        stain = (1.+.123*bands+.087*wave+.074*bleed)*(.86+.14*plume)
        hot = fade(t,.18,.296)*fade(t,.689,.334)*(.56+.44*plume)
        cold = fade(t,.485,.881)
        return (shade*stain*(.846+.43*hot-.144*cold),
                shade*stain*(.921+.158*hot),shade*stain*(1.081-.213*hot+.111*cold))
    longitudinal = .163*sin(1.312*x-.678*q+1.066*z)
    broad = .052*sin(1.522*x+longitudinal+q*.678)*cos(1.741*q+z)
    broad += .031*cos(4.134*z-.844*xx+.863*q)
    grain = .044*cos(2.364*q-1.58*x+sin(2.211*z))*sin(4.827*xx+z)
    grain += width*(.043*sin(8.32*xx+2.107*q+.832*z)*cos(5.47*q-2.33*z))
    grain += width*(.029*cos(24.832*xx+sin(q*6.996)+z*.846)*sin(14.312*q+1.28*x))
    path = q-EDGE*xx+.009*sin(4.864*x)
    exposed = .091*fade(path,.87,.093)
    exposed -= .063*fade(path,1.213,.671)*fade(path,.111,.498)
    rub = .028*cos(1.639*q+16.453*x+.313*sin(2.911*q))*width
    tone = max(.791,1.+broad+grain+exposed+rub)
    warm = .011*sin(q*.687-1.745*x)+.0039*cos(z*1.145)
    if part=='fairings':
        tone *= 1.-.123*fade(q,11.89,14.615)
        tone += .037*sin(24.19*xx+.97*q)*fade(q,8.243,6.117)
    if part=='ventrum':
        tone *= .974+.05*sin(q*.398+xx*.275)
        tone += .033*cos(1.88*q+11.625*xx)
    return tone*(1.+warm),tone*(1.+warm*.243),tone*(1.-warm)

def surface_finish(root):
    painted = ('dorsum','ventrum','fairings','perimeter','elevon-in','elevon-mid',
               'elevon-out','upper-brake','lower-brake','tail-panel','inlet-door',
               'leading-bands','outlet','ventral-panels','entry-hatch','nose-shield')
    keys = ('paint','dark','edge','band')
    cache = {}
    for o in scene.objects:
        part = o.get('part')
        if part not in painted or o.type!='MESH':
            continue
        me = o.data
        slots = {}
        available = ('oxide',) if part=='outlet' else keys
        for i,mat in enumerate(me.materials):
            key = next((name for name in available if mat==materials[name]),None)
            if key is None:
                continue
            slots[i] = mat.diffuse_color[:3]
            if key not in cache:
                derived = 'worn-'+key
                paint(derived,mat.name+' · exposed','ffffff',mat.metallic,mat.roughness)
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
        codes = [None]*len(me.vertices)
        for poly_face in me.polygons:
            idx = poly_face.material_index
            if idx in slots:
                hue = slots[idx]
                for k in poly_face.vertices:
                    codes[k] = hue
        shades = []
        for vert,base in zip(me.vertices,codes):
            if base is None:
                shades.extend((1.,1.,1.,1.))
                continue
            v = vert.co+origin
            r,g,b = weather_tint(part,v.x,v.y,v.z)
            shades.extend((base[0]*r,base[1]*g,base[2]*b,1.))
        values = me.color_attributes.new(name='Patina',type='BYTE_COLOR',domain='POINT')
        values.data.foreach_set('color',shades)
        me.update()


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Retain the mottled upper and lower wing. Keep the perimeter more burnished.
    # Only the duct mesh gets a perforated lining, leaving seals and seams smooth.
    apply_finishes(root, [
        layer("worn-paint paint", "satin", .149, .682, .356, pitch=3.31),
        layer("worn-dark dark", "satin", .128, .735, .325, pitch=3.31),
        layer("worn-edge edge", "satin", .203, .559, .262, pitch=2.13),
        layer("worn-band band", "satin", .172, .658, .344, pitch=2.38),
        layer("graphite stage patch", "satin", .157, .592, .303, pitch=1.35),
        layer("seal boot joint hose", "trim", .037, .746),
        layer("steel spun metalrim", "alloy", .851, .43, .446),
        layer("mesh", "liner", .443, .726, .627, pitch=.191),
        layer("void", "trim", .016, .889),
        layer("hub strut", "paint", .153, .484, .286, coat=(.294,.224)),
        layer("lining hatch", "paint", .092, .629, .352, coat=(.127,.287)),
        layer("worn-oxide oxide", "temper", .668, .603, .567, pitch=1.39),
        layer("amber gold iron", "temper", .737, .569, .563, pitch=.936),
        layer("pipe char", "temper", .352, .836, .679),
        layer("rubber", "rubber", .012, .837, .695, colour="2a2b2b"),
        layer("grooves", "rubber", .009, .938, .766),
        layer("sidewall", "trim", .017, .57),
        layer("plug black wheel lightmetal", "alloy", .563, .616, .513),
        layer("shock", "chrome", .976, .128),
        layer("brass alloy", "alloy", .874, .356, .45),
        layer("lamp", "chrome", .84, .15),
        layer("lens tip", "glass", .233, .1, coat=(.637,.077)),
        layer("mat cabin wire", "trim", .072, .665),
        layer("window frit", "trim", .189, .407),
        layer("glass", "glass", .388, .091, coat=(.657,.047)),
        layer("glass2", "glass", .416, .119, coat=(.641,.068)),
        layer("screen", "glass", .279, .184, coat=(.389,.148)),
        layer("canvas cushion", "weave", .018, .936, .654),
        layer("webbing harness", "weave", .053, .82, .568, pitch=.052),
    ])
