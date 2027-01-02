"""Lockheed SR-71A Blackbird 61-7976, as displayed in Dayton.

Exterior museum study. Exposed aeroforms, panel relief, serials, visible
cockpit fittings and landing gear were drawn for this model. Longitudinal
stations in metres start at the probe tip. All geometry is editable mesh.
"""

from math import sin, cos, tan, asin, acos, atan2, sqrt, hypot, pi, tau, radians, degrees, exp, floor, ceil
from mathutils import Vector, Matrix, Quaternion

LENGTH = 32.7406
SPAN = 16.9418
HEIGHT = 5.6388
DATUM = (0, LENGTH/2, 0)
X = (1, 0, 0)
Y = (0, 1, 0)
Z = (0, 0, 1)
SIDES = (-1, 1)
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

def skin_stations():
    # Nose-to-tail envelope. Columns are station, visible chine/beam,
    # keel, chine, crown, shoulder scale. Separate rakes for the two hoods.
    return [
        (1.018,.043,1.859,1.903,1.955,.028),
        (1.105,.078,1.839,1.910,1.973,.052),
        (1.31,.171,1.806,1.917,2.006,.096),
        (1.60,.293,1.768,1.926,2.055,.146),
        (1.85,.348,1.729,1.930,2.099,.193),
        (1.96,.374,1.714,1.931,2.118,.208),
        (2.055,.468,1.697,1.933,2.136,.226),
        (2.22,.597,1.669,1.934,2.166,.255),
        (2.54,.731,1.628,1.936,2.227,.313),
        (3.0,.884,1.576,1.937,2.310,.398),
        (3.5,1.024,1.540,1.939,2.404,.482),
        (4.10,1.168,1.514,1.941,2.507,.563),
        (4.55,1.269,1.503,1.942,2.566,.616),
        (4.91,1.342,1.500,1.943,2.619,.651),
        (5.42,1.430,1.499,1.945,2.699,.718),
        (6.35,1.581,1.500,1.947,2.883,.786),
        (6.85,1.647,1.502,1.949,3.067,.811),
        (7.25,1.695,1.505,1.950,3.114,.821),
        (7.97,1.767,1.504,1.953,3.111,.835),
        (8.44,1.799,1.498,1.955,3.103,.839),
        (9.23,1.842,1.486,1.958,3.038,.851),
        (10.55,1.874,1.478,1.963,3.034,.861),
        (12.3,1.887,1.465,1.968,3.043,.862),
        (16.46,1.89,1.450,1.984,3.047,.864),
        (19.6,1.89,1.444,2.011,3.042,.862),
        (23.4,1.89,1.456,2.051,3.037,.862),
        (25.5,1.89,1.483,2.081,3.032,.866),
        (27.1,1.89,1.522,2.104,2.983,.862),
        (28.9,1.89,1.626,2.133,2.902,.812),
        (29.8,1.89,1.751,2.153,2.806,.758),
        (30.65,1.89,1.912,2.172,2.739,.688),
        (31.38,1.89,2.071,2.203,2.671,.567),
        (31.92,1.89,2.157,2.272,2.604,.424),
        (32.37,1.89,2.242,2.355,2.538,.275),
        (32.67,1.89,2.321,2.389,2.469,.159),
        (LENGTH,1.89,2.336,2.394,2.453,.138),
    ]

def profile(q):
    table = skin_stations()
    return (q, *[loft(q,table,j) for j in range(1,6)])

def edge_width(q):
    if q < 16.46:
        return loft(q,skin_stations())
    return .87

def tail_width(q):
    return loft(q,[(30.4,.87),(31.26,.87),(31.38,.847),(31.58,.72),
                   (32.08,.472),(32.46,.295),(32.66,.147),(LENGTH,.114)])

def blend_height(p, x, face, half):
    q,w,keel,edge,crown,spine = p
    x = abs(x)
    if x > w:
        return edge+face*half
    t = x/w
    if face > 0:
        # Elliptical ridge fading tangentially into the broad concave chine.
        power = 1.98-.26*fade(q,1.65,4.3)+.19*fade(q,6.6,8.9)
        k = 1.065-.10*fade(q,7.8,12)
        end = exp(-k*(w/spine)**power)
        f = (exp(-k*(x/spine)**power)-end)/(1.-end)
        peak = crown
    else:
        # Flat keel gives way to an upswept tail and underwing fairing.
        f = 1.-t**(1.26+.95*fade(q,5.9,10.2))
        aft = exp(-.9*(x/spine)**2)
        taper = fade(q,14.,20.5)
        f = mix(f,aft*(1-fade(t,.75,1.)),taper)
        peak = keel
    if q >= 24.:
        f *= 1.-fade(x,.37,.87)*fade(q,24.,29.)
    if q > 31.26:
        # The lobe beyond the elevons closes at the small squared-off tip.
        alt = max(0.,1.-(x/tail_width(q))**1.81)**.68
        f = mix(f,alt,fade(q,31.26,31.97))
    z = mix(edge+face*half,peak,f)
    if face>0 and 3.6<q<7.66:
        # Distinct level shelf under the windscreen and forward hood.
        swell = fade(q,3.6,5.23)*fade(q,7.66,5.25)
        z += .107*swell*fade(x,.058,.493)*fade(x,1.314,.561)
    return z

def inner_aft(x):
    return piece(x,[(.87,31.34),(2.725,30.91),(3.311,30.49),(3.53,30.38)])

def inner_lead(x):
    return 16.46 + max(0.,x-1.89)*1.919

def inner_hinge(x):
    return 29.296-(x-.87)*.232

def center_height(p, x, face):
    q, w = p[0],p[1]
    half = .012
    if q <= 16.46:
        half = .006+.008*fade(q,1.015,2.12)
    else:
        lead = q-inner_lead(abs(x))
        rear = inner_aft(abs(x))-q
        t = .13-.00062*(q-22.7)**2
        t *= fade(lead,-.016,1.418)**.841*fade(rear,-.062,3.74)**.52
        half = .0139+t
        if q > 31.26:
            half += .041*fade(q,31.4,32.70)
    return blend_height(p,x,face,half)

def fuselage(x,q,face=1,lift=0.):
    return (x,q,center_height(profile(q),abs(x),face)+lift*face)

def which(side):
    return 'Port' if side > 0 else 'Starboard'

def corrugation(x, q, face):
    # Shallow span-wise waves separated at sheet rails and gear openings.
    # Peaks run fore-and-aft and disappear into flat landings at panel joints.
    a = fade(x,1.47,1.66)*fade(x,3.39,3.24)
    if a <= .0:
        return 0.
    rise = 0.
    for lo, hi in ((19.71,22.37),(22.46,24.82),(24.92,26.87),(26.965,28.7)):
        if lo < q < hi:
            rise = fade(q,lo,lo+.147)*fade(q,hi,hi-.143)
            break
    if not rise:
        return 0.
    if face < 0:
        a *= 1.-fade(q,21.22,21.34)*fade(q,24.44,24.32)*fade(x,2.03,2.118)*fade(x,3.06,2.98)
    wave = .5+.5*cos((x-1.498)*tau/.082)
    return .0074*a*rise*wave**1.22

def wing_round(x):
    return [
        (4.78,18.69,29.871),(4.965,18.788,29.936),
        (5.114,18.963,30.044),(5.26,19.268,30.104),
        (5.56,20.11,30.194),(5.849,21.482,30.24),
        (6.02,22.948,30.179),(6.071,23.775,30.149),
        (6.08,24.094,30.147),(6.16,24.39,30.127),
        (6.26,24.631,30.108),(7.88,27.65,29.667),
        (8.11,28.071,29.572),(8.254,28.343,29.449),
        (8.37,28.553,29.286),(8.447,28.697,29.125),
        (8.467,28.812,29.038),(SPAN/2,28.897,28.922)
    ]

def outer_lead(x):
    return loft(x,wing_round(x))

def outer_aft(x):
    return loft(x,wing_round(x),2)

def outer_hinge(x):
    return 29.168-.225*(x-5.128)

def wing_z(x,q,face=1):
    x = abs(x)
    if x < 4.24:
        p = profile(q)
        z = center_height(p,x,face)
        z += face*corrugation(x,q,face)
        z += face*.061*fade(x,3.0,3.5)*fade(q,19.2,20.8)*fade(q,30.,28.3)
        return z
    z = 1.975+.0135*(q-19.0)-.026*(x-4.8)-.035*fade(x,7.36,8.44)
    h = .026+.092*fade(x,8.7,4.89)
    h *= fade(q-outer_lead(x),-.024,1.15)**.53
    h *= fade(outer_aft(x)-q,-.063,1.73)**.59
    h += .127*fade(x,5.519,4.825)*fade(q,18.74,19.61)*fade(q,30.0,28.22)
    if 5.30<x<6.56 and 24.86<q<29.17:
        v = .0057*fade(x,5.30,5.45)*fade(x,6.56,6.36)
        v *= fade(q-outer_lead(x),.55,1.05)*fade(outer_hinge(x)-q,.09,.23)
        v *= fade(q,24.86,25.12)*fade(abs(q-26.946),.06,.21)
        h += v*(.5+.5*cos((x-5.31)*tau/.082))**1.25
    return z+face*(.011+h+.009*fade(x,7.82,8.42))

def wing(x,q,face=1,lift=0.):
    z = wing_z(x,q,face)
    if 4.77<abs(x)<5.186:
        # Fit the root against the outer skin. The inner nozzle remains
        # open right through the trailing lip, including from underneath.
        cx,cz,r = pod_center(q)
        seam = cx+sqrt(max(.0,(r-.017)**2-(z-cz)**2))
        x = (1 if x>0. else -1)*mix(seam,5.186,(abs(x)-4.78)/.406)
    return (x,q,z+face*lift)

def pod_center(q):
    # The spike starts slightly below and inboard of the rolled annulus.
    stations = [
        (16.48,4.139,1.825,.720),
        (18.64,4.228,2.041,.751),
        (18.94,4.239,2.055,.787),
        (19.49,4.253,2.079,.828),
        (20.52,4.265,2.128,.857),
        (21.91,4.269,2.192,.893),
        (23.82,4.271,2.258,.910),
        (25.17,4.276,2.305,.907),
        (26.36,4.28,2.343,.896),
        (27.90,4.28,2.377,.868),
        (28.65,4.288,2.389,.848),
        (28.99,4.292,2.397,.838),
        (30.096,4.302,2.412,.766),
    ]
    return [loft(q,stations,k) for k in (1,2,3)]

def nac_point(side,q,theta,bias=0.):
    cx,cz,r = pod_center(q)
    return (side*(cx+(r+bias)*sin(theta)),q,cz+(r+bias)*cos(theta))

def nac_circle(side,q,angles,bias=0.,size=0.):
    cx,cz,r = pod_center(q)
    r = size if size>0. else r+bias
    return [(side*(cx+r*sin(a)),q,cz+r*cos(a)) for a in angles]

def nac_ring(s,key,side,rail,div=112,reverse=False,absolute=False):
    angles = seq(0.,tau,div)[:-1]
    rows = []
    for q,d in rail:
        rows.append(nac_circle(side,q,angles,0. if absolute else d,d if absolute else 0.))
    surface(s,key,rows,True,(side<0)!=reverse)

def fin_limits(h):
    rows = [
        (2.994,25.255,29.503,.034),(3.116,25.423,30.475,.113),
        (3.226,25.546,30.777,.132),(3.383,25.695,31.021,.130),
        (3.496,25.813,31.053,.124),(3.748,26.085,30.975,.119),
        (4.75,27.113,30.681,.097),(5.44,27.874,30.461,.081),
        (5.623,28.070,30.398,.073),
    ]
    return [loft(h,rows,j) for j in (1,2,3)]

def fin_offset(h,t):
    depth = fin_limits(h)[2]
    thick = (sin(pi*clamp(t)))**.643
    thick *= 1.+.29*(.5-clamp(t))
    return .009+depth*thick

def fin_base(side, q, h, depth):
    a = radians(14.6)
    x = 4.25-(h-3.11)*tan(a)
    return (side*(x+depth*cos(a)),q,h+depth*sin(a))

def fin_xyz(side,q,h,face=1,lift=0.):
    a,b,_ = fin_limits(h)
    x = fin_offset(h,(q-a)/(b-a))
    return fin_base(side,q,h,face*(x+lift))

def fin_tip(t):
    return 5.61799-.171*(t-.434)**2

def nose_bead(x):
    u = clamp(x/.305)
    return 4.771+.459*u**.95 + .022*fade(x,.305,.545)

def wind_back(x):
    return 5.291+.016*clamp(x/.30)

def screen_z(x, t):
    u = clamp(x/.306)
    lower = 2.641-.032*u*u
    upper = 2.987-.368*u
    a,b = nose_bead(x),wind_back(x)
    if x>=.306:
        lower = mix(lower,center_height(profile(a),x,1),fade(x,.306,.545))
        upper = mix(upper,center_height(profile(b),x,1),fade(x,.306,.545))
    return mix(lower,upper,t)

def brow_point(side,x,q,offset=0.):
    t = clamp((q-nose_bead(x))/(wind_back(x)-nose_bead(x)))
    return (side*x,q,screen_z(x,t)+offset)

def nav_hood_rear(x):
    # The aft lid overhangs a shorter lower rail above the headrest.
    return 8.335-.368*fade(x,.153,.543)

def hood_profile(seat, t, v):
    # Two rows follow the pane corners. The fore hood changes from a
    # faceted windscreen section to the radiused centre spine behind it.
    if seat:
        x1,x2 = .172+.008*t,.354+.012*t
    else:
        x1 = loft(t,[(0.,.048),(.07,.072),(.354,.175),(.54,.209),(.8,.251),(1.,.261)])
        x2 = loft(t,[(0.,.3),(.07,.313),(.54,.410),(.8,.434),(1.,.431)])
    x = piece(v,[(0.,0.),(.24,x1),(.75,x2),(1.,.545)])
    if seat:
        q = mix(6.973,7.887,t)+(nav_hood_rear(x)-7.887)*fade(t,.670,1.)
        z = center_height(profile(q),x,1)
        return (x,q,z)
    q = mix(wind_back(x)+.012,6.696-.112*fade(x,.315,.545),t)
    q -= .391*fade(x,.235,.545)*piece(t,[(0.,0.),(.549,.18),(.81,.623),(1.,1.)])
    p = profile(q)
    z1 = loft(t,[(0.,2.923),(.06,2.942),(.51,3.005),(.85,3.057),(1.,3.063)])
    z2 = loft(t,[(0.,2.625),(.06,2.652),(.51,2.747),(.86,2.802),(1.,2.855)])
    z0 = loft(t,[(0.,2.993),(.148,3.043),(.375,3.119),(.525,3.127),(.81,3.13),(1.,3.126)])
    sill = center_height(p,.545,1)
    knots = [(-x1,z1),(0.,z0),(x1,z1),(x2,z2),(.545,sill)]
    z = loft(x,knots)
    if t<.058:
        z = mix(screen_z(x,1.)+.007,z,fade(t,0.,.058))
    return (x,q,z)

def cap(side,seat,t,v,lift=0.):
    x,q,z = hood_profile(seat,t,v)
    # Offset both up and out at the steep window sills.
    bias = .71*fade(v,.02,.725)
    return (side*(x+lift*bias),q,z+lift*sqrt(1.-bias*bias))

def cab_open(seat):
    return (7.037,7.907) if seat else (5.365,6.134)

def canopy_key(seat):
    return 'nav-pivot' if seat else 'pilot-pivot'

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

def painted_surface(side,x,q,face,lift):
    if q <= 16.46 or x<=.87:
        return fuselage(side*x,q,face,lift)
    return wing(side*x,q,face,lift)

def on_skin(s,side,key,points,width,face=1,step=.041,lift=.00255,loop=False):
    rows = []
    for r in strip_rows(points,width,step,loop):
        rows.append([painted_surface(side,x,q,face,lift) for x,q in r])
    surface(s,key,rows,flip=side*face<0)

def skin_text(s,side,key,x,q,text,w,h,face=1,angle=0.,lift=.00265,gaps=True):
    c,b = cos(angle),sin(angle)
    for pts in stencil(text,w,h,gaps,subdivide=.012):
        mapped = []
        for u,v in pts:
            a = x+(b*u-c*v)*face
            y = q+side*(c*u+b*v)
            mapped.append(painted_surface(side,a,y,face,lift))
        poly(s,key,mapped)

def plate_direction(x,q,face):
    section = profile(q)
    v = center_height(section,x-.012,face)-center_height(section,x+.012,face)
    t = center_height(profile(q-.012),x,face)-center_height(profile(q+.012),x,face)
    return (face*v,face*t,face*.024)

def plate_screw(s,side,x,q,face,r=.006,slot=False,lift=.002):
    normal = plate_direction(side*x,q,face)
    p = painted_surface(side,x,q,face,lift)
    countersink(s,'screw',p,normal,r,slot)

def bolt_row(s,side,x1,x2,q,face,count,r=.0058,lift=.0024):
    p = profile(q)
    for x in seq(x1,x2,count):
        dx = center_height(p,x-.012,face)-center_height(p,x+.012,face)
        c = painted_surface(side,x,q,face,lift)
        nail(s,'screw',c,(face*dx*side,0.,face*.024),r)

def access_cap(s,side,x,q,rx,rq,r,face,key='panel',offset=0.):
    rim = fillet(rx,rq,r,5)
    xs = seq(-rx+r,rx-r,9)
    path = []
    # Fill by strips to keep larger covers flush to the skin.
    xs = steps(-rx,-rx+r,9)[:-1]+xs+steps(rx-r,rx,9)[1:]
    rows = []
    for u in xs:
        v = rq-r+sqrt(max(.0,r*r-max(0.,abs(u)-rx+r)**2))
        rows.append([painted_surface(side,x+u,q+d,face,.00215+offset) for d in seq(-v,v,11)])
    surface(s,key,rows,flip=side*face>0)
    path = [(x+u,q+v) for u,v in rim]
    on_skin(s,side,'joint',path,.0045,face,.015,.0029+offset,True)
    for a in SIDES:
        for b in SIDES:
            plate_screw(s,side,x+a*(rx-.021),q+b*(rq-.021),face,.0064,True,.0035+offset)

# Assembly: monocoque

def blackbird_paint():
    # Values are sRGB chips with separate metallic response and roughness.
    # Vary material by surface treatment, not by arbitrary triangle noise.
    coats = [
        ('skin','Iron black · rolled titanium','2b2d32',.41,.475),
        ('chine','Oxide charcoal · leading edge','292b2e',.30,.49),
        ('cover','Dark slate · removable covers','303136',.39,.47),
        ('panel','Aged carbon paint','26272b',.28,.505),
        ('ridge','Graphite satin · spine','2d2f33',.42,.466),
        ('hood','Charcoal · canopy fairing','303236',.37,.415),
        ('band','Heat-cycled skin','353437',.41,.488),
        ('rub','Polished panel edges','424449',.61,.424),
        ('iron','Baked ferrous paint','24262b',.45,.435),
        ('screw','Countersunk screw heads','555454',.62,.463),
        ('joint','Panel breaks','111216',.15,.56),
        ('seal','Rubber seal','1a191c',.04,.71),
        ('black','Deep recesses','08090c',.04,.82),
        ('bay','Dark primer','2f3030',.27,.55),
        ('liner','Interior blue gray','505a65',.35,.485),
        ('alu','Satin machined aluminium','a6a6a5',.73,.33),
        ('nickel','Burnished ribs','898783',.77,.32),
        ('steel','Blued steel','63676c',.74,.36),
        ('graphite','Warm gunmetal','454342',.62,.39),
        ('bronze','Heat tint · bronze','655349',.68,.43),
        ('chrome','Polished piston rod','d4d5d3',.9,.18),
        ('brass','Passivated fasteners','958061',.66,.343),
        ('lead','Slate anti-glare coating','434143',.38,.445),
        ('nose','Fine metallic probe','bcb7af',.81,.22),
        ('spike','Intake cone oxide','38393e',.50,.355),
        ('tread','Nose tyre rubber','212123',.05,.71),
        ('silver','Aluminized main tyres','87837b',.32,.595),
        ('flat','Dressed blackwall','17181a',.06,.67),
        ('red','Walk boundary red','b33d38',.19,.52),
        ('faded','Rescue stencil red','b25848',.12,.58),
        ('yellow','Inspection yellow','d7a435',.13,.48),
        ('ivory','Off-white enamel','dad5c7',.13,.455),
        ('mark','Small stencils','a6a292',.27,.492),
        ('film','Aged window gasket','9b623b',.26,.411),
        ('glass','Smoky blue-green silica','7d969c',.24,.099,.35),
        ('lamp','Sealed lens','dae3e3',.3,.125,.62),
        ('reflect','Pale instrument glass','86a4a4',.5,.113,.26),
        ('dull','Instrument bezel enamel','383938',.24,.444),
        ('seat','Khaki cushion cloth','76705a',.03,.845),
        ('web','Woven olive harness','565540',.03,.807),
        ('tan','Aged tan straps','a49773',.07,.681),
        ('carmine','Headrest red','9d332b',.07,.535),
        ('amber','Spare pull handles','c88c30',.16,.455),
        ('jade','Instrument luminous digits','b6c6a5',.22,.326),
        ('sky','Instrument face · horizon','4a7891',.04,.49),
        ('earth','Instrument face · earth','764e35',.04,.49),
        ('dial','Instrument face','1c1e23',.16,.56),
        ('stripe','Fin art · pale','e4e3dd',.11,.49),
        ('tiger','Fin art · amber','d38c2b',.095,.51),
        ('ochre','Fin art · shadow','a56e29',.095,.53),
        ('ink','Fin art · ink','18171b',.13,.53),
        ('tongue','Fin art · rose','b55761',.08,.48),
        ('eye','Fin art · eye','d9cb6e',.1,.46),
        ('green','Navigation light · green','199877',.32,.2,1.,.22),
        ('ruby','Navigation light · red','bc2922',.32,.2,1.,.22),
    ]
    for values in coats:
        paint(*values)

def belly_cutout(q):
    return 8.315 <= q <= 10.995

def monocoque(root):
    blackbird_paint()
    bow, pod, boom = batch(), batch(), batch()
    # Carry the cockpit and wheel apertures through the actual shell.
    # The transitions in column sampling stay the same at shared boundaries.
    rails = [
        (1.018,1.31,12),(1.31,1.96,16),(1.96,2.22,12),(2.22,3.5,20),
        (3.5,4.55,16),(4.55,5.42,14),(5.42,6.35,14),(6.35,6.85,10),
        (6.85,7.97,14),(7.97,8.315,5),(8.315,8.44,3),(8.44,9.23,9),
        (9.23,10.995,14),(10.995,11.064,2),(11.064,12.202,12),(12.202,12.30,2),(12.3,16.46,24),
        (16.46,19.6,24),(19.6,21.46,10),(21.46,22.86,10),(22.86,23.4,4),(23.4,25.5,13),
        (25.5,27.1,13),(27.1,28.9,16),(28.9,30.65,18),
        (30.65,31.26,9),(31.26,31.38,4),
        (31.38,31.58,7),(31.58,32.08,13),(32.08,32.46,8),
        (32.46,32.67,8),(32.67,LENGTH,5),
    ]
    for qa, qb, divisions in rails:
        mid = .5*(qa+qb)
        fore = mid<16.46
        s = bow if fore else (pod if mid <= 28.9 else boom)
        profiles = [profile(q) for q in seq(qa,qb,divisions)]
        for sign in SIDES:
            for face in SIDES:
                skip = .545 if face>0 and 4.55<mid<8.44 else (.335 if face<0 and belly_cutout(mid) else 0.)
                if face>0 and 11.064<mid<12.202:
                    skip = .256
                key = 'ridge' if face>0 else 'skin'
                if mid < 3.5:
                    key = 'skin'
                if face>0 and (1.96<mid<2.22 or 8.44<mid<9.23 or 11.064<mid<12.202 or 30.65<mid<31.38):
                    key = 'skin'
                if 31.58<mid<32.08:
                    key = 'cover'
                rows = []
                lip = []
                for p in profiles:
                    q = p[0]
                    w = (p[1] if fore else tail_width(q))
                    if fore and mid > 4.55:
                        xs = span(0.,[(.256,13),(.335,4),(.545,9),(.87,12),(w,24)])
                        xs = [x for x in xs if x>=skip-.000001]
                    elif fore:
                        xs = [x*w/1.269 for x in span(0.,[(.335,17),(.545,9),(.87,12),(1.269,24)])]
                    else:
                        xs = [x*w/.87 for x in span(0.,[(.095,5),(.335,12),(.545,9),(.87,12)])]
                        if face<0 and 21.46<mid<22.86:
                            xs = xs[:6]
                    row = [(sign*x,q,center_height(p,x,face)) for x in xs]
                    rows.append(row)
                    if fore or mid>31.38:
                        edge = row[-1]
                        z = edge[2]
                        lip.append([edge,(sign*(w+.003),q,mix(z,p[3],.35)),(sign*(w+.004),q,p[3])])
                surface(s,key,rows,False,face*sign<0)
                if lip:
                    surface(s,'chine',lip,False,face*sign<0)
    # Seat the pitot cone and close the small tail cap.
    for q,s,rev in ((1.018,bow,False),(LENGTH,boom,True)):
        p = profile(q)
        w = p[1] if q<2 else tail_width(q)
        points = [(x,q,center_height(p,x,face)) for face in SIDES for x in seq(face*w,-face*w,52)]
        poly(s,'iron',points,rev)
    assemble(bow,'chine','Compound forebody · apertures in upper and lower skins')
    assemble(pod,'spine','Central titanium spine')
    assemble(boom,'tail-cone','Swept beaver tail')

    probe = batch()
    direction = Vector((0,1,.047)).normalized()
    apex = Vector((0,0,1.858))
    # The lip of the slender tube defines station zero.
    apex.y = .000251
    revolve(probe,'nose',apex,direction,
        [(.0002,.0056),(.0002,.0096),(.012,.0098),(.31,.0104),(.32,.0120),(.655,.013),(.699,.017),(.77,.0172)],32)
    rod(probe,'black',apex+direction*.002,apex+direction*.030,.006,20)
    revolve(probe,'steel',apex,direction,[(.648,.0129),(.67,.016),(.697,.0174),(.887,.022),(.938,.024)],44)
    revolve(probe,'iron',apex,direction,[(.878,.022),(.904,.024),(.988,.034), (1.024,.043),(1.077,.049)],56)
    for q in (.33,.637,.70,.766,.839,.875):
        radius = .0125 if q<.655 else .0175+(q-.70)*.028
        torus(probe,'nickel',apex+direction*q,direction,radius,.00122,32,6)
    angle_path = bezier((0,.492,1.882),(.050,.492,1.882),(.086,.482,1.882),(.086,.445,1.879),9)
    tube(probe,'nose',angle_path,.0068,16)
    rod(probe,'steel',(.086,.448,1.879),(.086,.379,1.875),.0069,16)
    assemble(probe,'probe','Nose probe · rolled silver lip')

# Assembly: delta_panels

def inner_column(x, zone, moving=False):
    a = inner_hinge(x)
    if moving:
        return span(a+.024,[(a+.064,2),(a+.623,8),(inner_aft(x)-.067,11),(inner_aft(x),3)])
    if zone == 0:
        lead = inner_lead(x)
        return span(lead,[(lead+.07,3),(19.71,15),(19.86,3),(21.46,8)])
    if zone == 1:
        return span(21.46,[(22.23,5),(22.37,3),(22.46,1),(22.61,3),(22.86,2)])
    return span(22.86,[(24.67,9),(24.82,3),(24.92,1),(25.07,3),
                       (26.72,7),(26.87,3),(26.965,1),(27.125,3),(a-.013,9)])

def panel_edges(s, sign, xs, qs, face):
    rows = []
    for x,q in zip(xs,qs):
        b = wing(x*sign,q,-1)
        t = wing(x*sign,q, 1)
        mid = .5*(b[2]+t[2])
        r = min(.011,.5*(t[2]-b[2]))
        rows.append([b,(mix(b[0],t[0],.13),q+.76*face*r,b[2]+.27*r),
                     (mix(b[0],t[0],.5),q+face*r,mid),
                     (mix(b[0],t[0],.87),q+.76*face*r,t[2]-.27*r),t])
    surface(s,'chine',rows,flip=sign*face < 0)

def panel_caps(s, sign, x, qs, face):
    # End plates remain visible when the trailing surfaces are displaced.
    rows = [[wing(sign*x,q,-1),wing(sign*x,q)] for q in qs]
    surface(s,'iron',rows,flip=sign*face>0)

def inner_panel(s, sign, moving):
    for face in SIDES:
        for zone in ([0] if moving else [0,1,2]):
            segments = [( .870,1.510,21),(1.510,1.89,46),(1.89,2.118,28),
                        (2.118,2.98,105),(2.98,3.325,42),(3.325,3.492,19)]
            if moving:
                segments = [(.882,1.89,24),(1.89,2.73,21),(2.73,3.325,17)]
            for left,right,n in segments:
                if not moving and face<0 and zone==1 and left<2.98:
                    continue
                xs = seq(left,right,n)
                grid = []
                edge_a,edge_b = [],[]
                for x in xs:
                    qs = inner_column(x,zone,moving)
                    edge_a.append(qs[0])
                    edge_b.append(qs[-1])
                    grid.append([wing(sign*x,q,face) for q in qs])
                mat = 'skin' if face<0 else 'ridge'
                if moving:
                    mat = 'skin'
                surface(s,mat,grid,flip=sign*face>0)
                if face>0:
                    if moving or (zone==0 and left>=1.89):
                        panel_edges(s,sign,xs,edge_a,-1)
                    if moving or zone==2:
                        panel_edges(s,sign,xs,edge_b,1)
                    if moving and left==.882:
                        panel_caps(s,sign,left,inner_column(left,zone,True),-1)
                    if moving and right==3.325:
                        panel_caps(s,sign,right,inner_column(right,zone,True),1)

def outer_column(x, moving):
    fore,aft = outer_lead(x),outer_aft(x)
    hinge = outer_hinge(x)
    if moving:
        return span(hinge+.024,[(hinge+.081,3),(aft-.081,12),(aft,3)])
    tail = hinge-.013 if 5.186<x<8.09 else aft
    return steps(fore,tail,52)

def outer_panel(s,sign,moving):
    spans = [(4.78,5.186,28),(5.186,6.08,106),(6.08,6.56,65),(6.56,8.09,48),(8.09,SPAN/2,42)]
    if moving:
        spans = [(5.198,6.08,38),(6.08,8.078,39)]
    for left,right,n in spans:
        fixed = not moving and left>=5.186 and right<=8.09
        xs = steps(left,right,n) if left>=8.09 else seq(left,right,n)
        top,btm = [],[]
        start,end = [],[]
        for x in xs:
            qs = outer_column(x,moving)
            if fixed:
                qs = steps(outer_lead(x),outer_hinge(x)-.013,76)
            start.append(qs[0])
            end.append(qs[-1])
            top.append([wing(sign*x,q) for q in qs])
            btm.append([wing(sign*x,q,-1) for q in qs])
        surface(s,'skin' if moving else 'ridge',top,flip=sign>0)
        surface(s,'skin',btm,flip=sign<0)
        panel_edges(s,sign,xs,start,-1)
        panel_edges(s,sign,xs,end,1)
        if moving and left==5.198:
            panel_caps(s,sign,left,outer_column(left,True),-1)
        if moving and right==8.078:
            panel_caps(s,sign,right,outer_column(right,True),1)
        if not moving and left==8.09:
            panel_caps(s,sign,left,steps(outer_hinge(left)-.013,outer_aft(left),18),-1)
            panel_caps(s,sign,right,outer_column(right,False),1)
        if not moving and right==5.186:
            panel_caps(s,sign,right,steps(outer_hinge(right)-.013,outer_aft(right),18),1)

def trailing_filet(s,sign):
    # Sliver between the inner elevon tip and tapering outlet.
    qs = span(28.718,[(29.81,14),(30.12,8),(30.404,10),(30.461,4)])
    start,final = [],[]
    for face in SIDES:
        grid = []
        for q in qs:
            cx,cz,r = pod_center(q)
            z = wing_z(3.342,q,face)
            end = cx-sqrt(max(0.,(r-.015)**2-(z-cz)**2))
            if q>30.111:
                end = mix(end,3.35,(q-30.111)/.35)
            row = [(sign*x,q,z) for x in seq(3.342,end,9)]
            start.append(row[0])
            final.append(row[-1])
            grid.append(row)
        surface(s,'skin',grid,flip=face*sign<0)
    n = len(qs)
    surface(s,'rub',[start[:n],start[n:]],flip=sign>0)
    surface(s,'iron',[final[:n],final[n:]],flip=sign<0)

def delta_panels(root):
    for sign in SIDES:
        fixed,movable = batch(),batch()
        inner_panel(fixed,sign,False)
        trailing_filet(fixed,sign)
        inner_panel(movable,sign,True)
        assemble(fixed,'inner-wing',which(sign)+' · corrugated inboard delta')
        a,b = .882,3.325
        pivot = Vector((sign*a,inner_hinge(a),2.151))
        axis = Vector((sign*b,inner_hinge(b),2.133))-pivot
        o = assemble(movable,'inner-elevon',which(sign)+' · inboard elevon',pivot)
        joint(o,'elevator',axis,-9*sign)
        fixed,movable = batch(),batch()
        outer_panel(fixed,sign,False)
        outer_panel(movable,sign,True)
        assemble(fixed,'outer-wing',which(sign)+' · cranked outboard delta')
        a,b = 5.198,8.078
        pivot = Vector((sign*a,outer_hinge(a),2.100))
        axis = Vector((sign*b,outer_hinge(b),2.003))-pivot
        o = assemble(movable,'outer-elevon',which(sign)+' · outboard elevon',pivot)
        joint(o,'aileron',axis,8.25)

# Assembly: inlet_fairings

def inlet_grilles(s,side,q0,q1,key):
    # Louver groups cut into the nacelle. Both slat returns and the
    # dark inset lip remain visible at grazing angles.
    fore = q0 < 20.
    slots = [(-23,-7),(7,23)] if fore else [(-24,-14),(-5,5),(14,24)]
    lo,hi,n = (19.984,20.315,7) if fore else (20.833,21.833,20)
    div = 144
    nac_ring(s,key,side,[(q0,-.0008),(q0+.004,.0004)]+[(q,0.) for q in seq(q0+.014,lo,9)],div)
    nac_ring(s,key,side,[(q,0.) for q in seq(hi,q1-.014,5)]+[(q1-.004,.0004),(q1,-.0008)],div)
    limits = [-72]
    for a,b in slots:
        limits.extend([a,b])
    limits.append(72)
    for j,(a,b) in enumerate(zip(limits,limits[1:])):
        steps_a = seq(a*tau/div,b*tau/div,b-a)
        if j%2==0:
            rows = [nac_circle(side,q,steps_a) for q in seq(lo,hi,9)]
            surface(s,key,rows,flip=side<0)
        else:
            for theta in (steps_a[0],steps_a[-1]):
                rows = [[nac_point(side,q,theta,d) for d in (-.046,.001)] for q in seq(lo,hi,9)]
                surface(s,'graphite',rows,flip=(side>0)==(theta<steps_a[-1]))
                tube(s,'rub',[nac_point(side,q,theta,.0008) for q in seq(lo,hi,9)],.004,7)
            for q in (lo,hi):
                rows = [nac_circle(side,q,steps_a,d) for d in (-.046,0.)]
                surface(s,'iron',rows,flip=(q==hi)==(side>0))
            rows = [nac_circle(side,q,steps_a,-.044) for q in seq(lo,hi,7)]
            surface(s,'black',rows,flip=side<0)
            for q in seq(lo+.017,hi-.017,n-1):
                rows = [nac_circle(side,q+t,steps_a,d) for t,d in
                        ((-.013,-.036),(-.006,-.001),(.001,.001),(.006,-.001),(.019,-.036))]
                surface(s,'panel',rows,flip=side<0)
                rows = [nac_circle(side,q+t,steps_a,d) for t,d in ((-.005,-.0003),(.001,.0012))]
                surface(s,'rub',rows,flip=side<0)

def radial_skin(s,side):
    zones = [
        ('iron',18.721,18.955,7), ('panel',18.955,19.485,8),
        ('skin',19.485,20.64,13), ('ridge',20.64,21.975,15),
        ('skin',21.975,22.386,6), ('ridge',22.386,23.061,10),
        ('skin',23.061,25.111,16), ('ridge',25.111,26.631,12),
        ('panel',26.631,27.206,9), ('skin',27.206,27.788,9),
        ('band',27.788,28.113,6), ('iron',28.113,28.984,10)
    ]
    for key,q0,q1,n in zones:
        if q0 in (19.485,20.64):
            inlet_grilles(s,side,q0,q1,key)
            continue
        # Small rolled shoulders beside the axial expansion joints.
        rail = [(q0,-.0008),(q0+.004,.0004)]
        rail += [(q,0.) for q in seq(q0+.012,q1-.012,n)]
        rail += [(q1-.004,.0004),(q1,-.0008)]
        nac_ring(s,key,side,rail,144)

def radial_slots(s,side):
    for near in SIDES:
        for theta in seq(.228,2.88,12):
            center = near*theta
            a,b = center-.0903,center+.0903
            q0,q1 = 27.216,27.769
            angles = seq(a,b,8)
            rows = [nac_circle(side,q,angles,d) for q,d in (
                (q0,.004),(q0+.013,.017),(q1-.014,.020),(q1,.004))]
            surface(s,'rub',rows,flip=side<0)
            angles = seq(a+.011,b-.011,9)
            rows = [nac_circle(side,q,angles,d) for q,d in (
                (q0+.025,.020),(q1-.052,.024),(q1-.016,.025))]
            surface(s,'iron',rows,flip=side<0)
            rows = [nac_circle(side,q,angles,d) for q,d in (
                (q1-.057,.025),(q1-.032,.032),(q1-.019,.026))]
            surface(s,'steel',rows,flip=side<0)
            for a in (center-.062,center+.062):
                pin(s,'screw',nac_point(side,q0+.046,a,.023),(side*sin(a),0,cos(a)),.0065,.008,8)

def nacelle_fasteners(s,side):
    # Joint lines on the rolled skin, split around the exposed grilles.
    for station in (19.482,20.64,21.976,22.382,23.06,25.11,26.632,27.207,27.794,28.118,28.926):
        nac_ring(s,'joint',side,[(station-.0024,.00162),(station+.0024,.00162)],144)
        count = 62 if station<25 else 89
        for a in seq(0,tau,count)[:-1]:
            p = nac_point(side,station+.022 if station<27 else station-.022,a,.0024)
            nail(s,'screw',p,(side*sin(a),0,cos(a)),.0048)
    for near in SIDES:
        for t in (.22,.827,1.315,1.98,2.74):
            theta = t*near
            for qa,qb in ((18.762,19.962),(21.869,27.197),(27.807,28.916)):
                rows = []
                for y in seq(qa,qb,round((qb-qa)/.143)):
                    rows.append(nac_circle(side,y,[theta-.0023,theta+.0023],.00182))
                surface(s,'joint',rows,flip=side<0)
                for y in seq(qa+.041,qb-.041,round((qb-qa)/.134)):
                    angle = theta+.017
                    p = nac_point(side,y,angle,.0026)
                    nail(s,'screw',p,(side*sin(angle),0,cos(angle)),.00427)
        for q0,theta in ((21.524,1.268),(22.9,.535),(23.604,1.056),(25.679,.591),(26.682,1.045)):
            theta *= near
            path = [(theta+x,q0+q) for x,q in fillet(.099,.147,.033,4)]
            for width,key,lift in ((.009,'rub',.0015),(.0047,'joint',.0022)):
                rows = []
                for f in strip_rows(path,width,.022,True):
                    rows.append([nac_point(side,y,t,lift) for t,y in f])
                surface(s,key,rows,flip=side<0)
            for dy in (-.12,.0,.12):
                for dt in (-.075,.075):
                    a = theta+dt
                    p = nac_point(side,q0+dy,a,.00241)
                    countersink(s,'screw',p,(side*sin(a),0,cos(a)),.0051,True)
        for j,q in enumerate(seq(23.128,27.04,14)):
            # Piano hinge and alternating pairs of rectangular latch wells.
            theta = near*.828
            a = Vector((side*cos(theta),0.,-sin(theta)))
            b = Vector((side*sin(theta),0.,cos(theta)))
            c = Vector(nac_point(side,q,theta,.0013))
            orient = (a,Y,b)
            if j%4==1 or j==13:
                block(s,'joint',c,(.107,.094,.006),.013,.0014,orient,n=3)
                block(s,'graphite',c+b*.005,(.084,.077,.006),.009,.0011,orient,n=3)
                for du in SIDES:
                    for dv in SIDES:
                        pin(s,'nickel',c+du*a*.026+dv*Vector(Y)*.021+b*.009,b,.009,.006,11)
            else:
                block(s,'iron',c,(.052,.046,.006),.006,.0013,orient,n=2)
                rod(s,'graphite',c+b*.006-Vector(Y)*.023,c+b*.006+Vector(Y)*.023,.007,10,.001)
                for du in SIDES:
                    nail(s,'screw',c+du*a*.019+b*.006,b,.0047)
        for q in (22.628,23.548,25.68,27.038):
            theta = near*1.045
            p = Vector(nac_point(side,q,theta,.0025))
            v = Vector((-near*cos(theta),0.,side*near*sin(theta)))
            legend(s,'red','LIFT',p,Vector(Y)*near,v,.064,.015,False)

def inlet_fairings(root):
    for side in SIDES:
        shell,lip,cone,details = batch(),batch(),batch(),batch()
        radial_skin(shell,side)
        radial_slots(details,side)
        nacelle_fasteners(details,side)
        # Roll the lip through 180 degrees into a dark annular throat.
        nac_ring(lip,'panel',side,[
            (19.18,.677),(18.86,.671),(18.724,.669),(18.633,.671),
            (18.592,.677),(18.568,.686),(18.56,.696),
            (18.562,.709),(18.572,.720),(18.59,.731),
            (18.615,.742),(18.645,.751),(18.681,.757),(18.722,.763)
        ],144,absolute=True)
        nac_ring(lip,'black',side,[(20.53,.648),(19.78,.668),(19.18,.677)],144,absolute=True)
        nac_ring(lip,'black',side,[(19.76,.25),(19.76,.673)],128,absolute=True)
        for q in (18.611,18.672,18.71):
            r = .740 if q<18.62 else (.756 if q<18.7 else .761)
            a,b = q-.0021,q+.0021
            nac_ring(lip,'iron',side,[(a,r+.0024),(b,r+.0024)],144,absolute=True)
        # Treat the tip as its own dissimilar-metal cap.
        nac_ring(cone,'nose',side,[(16.48,.002),(16.491,.005),(16.529,.0148)],80,absolute=True)
        rail = [(16.529,.0148),(16.637,.0418),(16.844,.097),(17.06,.154)]
        rail += [(17.06+z,.154+z*.269-z*z*.0013) for z in seq(.1,1.515,15)]
        rail += [(18.67,.586),(18.752,.601),(18.84,.613),(19.06,.626),(19.34,.631)]
        nac_ring(cone,'spike',side,rail,144,absolute=True)
        nac_ring(cone,'black',side,[(19.34,.631),(19.61,.602),(19.82,.466)],120,absolute=True)
        for q in (18.346,18.559):
            z = q-17.06
            r = .154+z*.269-z*z*.0013
            nac_ring(cone,'rub',side,[(q-.002,r+.001),(q+.002,r+.002)],144,absolute=True)
        for j in range(28):
            theta = j*tau/28
            d = (side*sin(theta),0,cos(theta))
            p = nac_circle(side,18.62,[theta],size=.566)[0]
            pin(cone,'steel',p,d,.006,.0035,8)
        assemble(shell,'nacelle',which(side)+' · lofted annular nacelle')
        assemble(lip,'intake',which(side)+' · rolled inlet lip and throat')
        assemble(cone,'spike',which(side)+' · exposed inlet cone')
        assemble(details,'vent',which(side)+' · louvres and aft door array')

# Assembly: exhaust_petals

def nozzle_sheet(s,side):
    # Nested shingle flaps over a corrugated inner liner.
    nac_ring(s,'joint',side,[(28.95,-.002),(29.011,-.008),(29.346,-.017),(30.095,-.015)],144)
    for j in range(12):
        a,b = (j-.5)*tau/12,(j+.5)*tau/12
        widths = seq(a+.0032,b-.0032,17)
        rows = []
        for q,r in [(28.977,0.),(29.013,.008),(29.07,.011),(29.325,.008),
                    (29.695,.001),(29.992,-.004),(30.081,-.003),(30.104,-.007)]:
            rows.append(nac_circle(side,q,widths,r))
        surface(s,'steel' if j%3==1 else 'graphite',rows,flip=side<0)
        for angle in (a+.012,b-.012):
            band = seq(angle-.0046,angle+.0046,2)
            rows = [nac_circle(side,q,band,r) for q,r in (
                (29.013,.010),(29.293,.015),(29.858,.006),(30.079,.003))]
            surface(s,'nickel',rows,flip=side<0)
        # Anisotropic repeat is geometry: individual crests on the inside,
        # polished return and a dark expansion joint at each panel edge.
        angles = seq(a+.0025,b-.0025,48)
        base = [(28.957,.627),(29.005,.648),(29.203,.669),(29.528,.689),
                (29.837,.717),(30.056,.737),(30.106,.745)]
        for m in range(3):
            sub = []
            for q,r in base[m*2:m*2+3]:
                cx,cz,_ = pod_center(q)
                row = []
                for i,t in enumerate(angles):
                    radius = r-.0076*(.5-.5*cos(i*tau/6))
                    row.append((side*(cx+radius*sin(t)),q,cz+radius*cos(t)))
                sub.append(row)
            surface(s,('graphite','steel','bronze')[(m+j//2)%3],sub,flip=side>0)
        for q,r in base[2:-1:2]:
            rows = [nac_circle(side,q+d,widths,size=r+t) for d,t in (
                (-.018,-.003),(-.007,-.013),(.004,-.014),(.015,-.002))]
            surface(s,'bronze',rows,flip=side>0)
        for t in (a+.041,(a+b)*.5,b-.041):
            for q in (29.044,30.045):
                r = .013 if q<30. else -.001
                pin(s,'alu',nac_point(side,q,t,r),(side*sin(t),0,cos(t)),.009,.008,10)
        nac_ring_part(s,side,a,b,base)
    nac_ring(s,'nickel',side,[(30.104,.759),(30.111,.757),(30.113,.752),
             (30.108,.745),(30.101,.742)],192,absolute=True)
    nac_ring(s,'steel',side,[(28.956,-.003),(28.97,.005),(28.99,.008),(29.007,.006)],144)

def folded_liner_seam(s,side,a,rail,gap):
    # Turn both edges of neighbouring sheets into a shallow channel
    # under the raised joint strip. Match the section endpoints exactly
    # so no sightline can escape between the strap and either sheet.
    profile = [(-1.,.0),(-.806,.159),(-.68,.82),(-.465,1.),
               (.465,1.),(.68,.82),(.806,.159),(1.,.0)]
    rows = []
    for q,r in rail:
        cx,cz,_ = pod_center(q)
        depth = .0037*fade(q,30.106,29.985)
        row = []
        for t,v in profile:
            angle = a+gap*t
            rad = r+depth*v
            row.append((side*(cx+rad*sin(angle)),q,cz+rad*cos(angle)))
        rows.append(row)
    surface(s,'graphite',rows,flip=side>0)

def nac_ring_part(s,side,a,b,liner):
    angles = seq(a+.012,b-.012,18)
    throat = [(28.285,.543),(28.449,.570),(28.865,.612),(28.971,.629)]
    surface(s,'black',[nac_circle(side,q,angles,size=r) for q,r in throat],flip=side>0)
    folded_liner_seam(s,side,a,throat,.012)
    folded_liner_seam(s,side,a,liner,.0025)
    angles = seq(a-.016,a+.016,3)
    surface(s,'rub',[nac_circle(side,q,angles,size=r) for q,r in (
        (28.44,.56),(28.985,.614),(29.198,.651),(29.918,.718),(30.112,.735))],flip=side>0)

def nozzle_recess(s,side):
    nac_ring(s,'graphite',side,[(27.13,.491),(27.54,.498),(27.892,.524),
             (28.114,.533),(28.232,.551),(28.37,.590)],128,True,True)
    for i in range(17):
        q = 27.426+i*.047
        r = .488+.049*(q-27.4)
        nac_ring(s,'bronze' if i%4==0 else 'steel',side,[
             (q-.003,r+.011),(q+.006,r),(q+.024,r+.003),(q+.046,r+.012)],112,True,True)
    for q,r in ((28.947,.623),(28.378,.571),(28.312,.548),(27.385,.494)):
        cx,cz,_ = pod_center(q)
        torus(s,'alu',(side*cx,q,cz),Y,r,.011,128,7)
    cx,cz,_ = pod_center(27.154)
    hub = Vector((side*cx,27.171,cz))
    rod(s,'black',hub-Vector(Y)*.08,hub,.499,112)
    for j in range(28):
        theta = tau*j/28
        ray = Vector((sin(theta),0.,cos(theta)))
        rod(s,'graphite',hub+ray*.18,hub+.481*ray+Vector(Y)*.083,.0094,9)
    for j,r in enumerate((.22,.287,.351,.451)):
        p = hub+Vector(Y)*(.075+.015*j)
        torus(s,'alu',p,Y,r,.013-.001*j,104,10)
        torus(s,'bronze',p+Vector(Y)*.004,Y,r-.017,.006,104,7)
    revolve(s,'iron',hub,Y,[(0.,.205),(.064,.198),(.104,.171),(.136,.135),(.153,.070),(.158,.012)],80,True)

def exhaust_petals(root):
    for side in SIDES:
        petals,cavity = batch(),batch()
        nozzle_sheet(petals,side)
        nozzle_recess(cavity,side)
        assemble(petals,'nozzle',which(side)+' · twelve trailing flaps and corrugated returns')
        assemble(cavity,'exhaust',which(side)+' · recessed concentric rings')

# Assembly: inclined_fins

def fin_saddle(t,u):
    # Fit the fixed fillet around the circular shroud where it crosses
    # the aft lip. Keep the forward seat buried in the fixed nacelle.
    # The aft underside curves away over the individual metal petals.
    if t<=.28:
        return 2.994
    lo,hi = 2.994,3.314
    for j in range(19):
        h = mix(lo,hi,.5)
        a,b,_ = fin_limits(h)
        q = mix(a,b,t)
        if t==.0 or t==1.:
            q += (t-.5)*.008*(1.-u*u)
        x,station,z = fin_base(1,q,h,u*fin_offset(h,t))
        cx,cz,r = pod_center(station)
        # Ease into the trailing radius without a sharp corner at t = 1.
        sweep = clamp((t-.866)/.134)
        stand = -.005+.028*fade(q,28.651,28.957)
        stand += .022*fade(q,29.467,30.185)+.078*sweep*(1.-sqrt(1.-sweep))
        seat = cz+sqrt((r+stand)**2-(x-cx)**2)
        if h < mix(2.994,seat-(z-h),fade(t,.28,.5)):
            lo = h
        else:
            hi = h
    return hi

def fin_mesh(s,side,moving):
    vs = span(0.,[(.025,3),(.16,6),(.84,21),(.971,6),(1.,4)])
    chords = steps(0.,1.,92)
    widths = seq(-1.,1.,6)
    sill = {}
    if not moving:
        # Extra stations at the curved break over the shingle band.
        chords = sorted(chords+[mix(a,b,.5) for a,b in zip(chords,chords[1:]) if a>.53])
        for t in chords:
            for u in widths:
                sill[(t,u)] = fin_saddle(t,u)
    def height(t,u,v):
        if moving:
            return mix(3.756,fin_tip(t),v)
        # All points above the fairing stay on the original loft.
        return mix(2.994,3.74,v)+(sill[(t,u)]-2.994)*max(.0,1.-v/.447)
    for face in SIDES:
        rows = []
        for v in vs:
            row = []
            for t in chords:
                h = height(t,face,v)
                a,b,_ = fin_limits(h)
                row.append(fin_base(side,mix(a,b,t),h,face*fin_offset(h,t)))
            rows.append(row)
        surface(s,'skin' if moving else 'ridge',rows,flip=side*face<0)
    for t in (0.,1.):
        rows = []
        for v in vs:
            row = []
            for u in widths:
                h = height(t,u,v)
                a,b,_ = fin_limits(h)
                edge = mix(a,b,t)
                row.append(fin_base(side,edge+(t-.5)*.008*(1-u*u),h,.009*u))
            rows.append(row)
        surface(s,'iron',rows,flip=(t>.5)==(side>0))
    for j in (0,1):
        rows = []
        if not moving and not j:
            # Six strips follow the curved underside, including the rolled
            # edges. Wind their normals down and away from the fin.
            for t in chords:
                row = []
                for u in widths:
                    h = sill[(t,u)]
                    a,b,_ = fin_limits(h)
                    q = mix(a,b,t)
                    if t==.0 or t==1.:
                        q += (t-.5)*.008*(1.-u*u)
                    row.append(fin_base(side,q,h,u*fin_offset(h,t)))
                rows.append(row)
            surface(s,'iron',rows,flip=side>0)
            continue
        for t in chords:
            h = (fin_tip(t) if j else 3.756) if moving else 3.74
            a,b,_ = fin_limits(h)
            d = fin_offset(h,t)
            rows.append([fin_base(side,mix(a,b,t),h,-d),fin_base(side,mix(a,b,t),h,d)])
        surface(s,'iron',rows,flip=side*(j-.5)>0)

def fin_line(s,side,face,path,width,closed=False,lift=.001):
    rows = [[fin_xyz(side,y,z,face,lift) for y,z in row] for row in strip_rows(path,width,.027,closed)]
    surface(s,'joint',rows,flip=side*face<0)

def fin_seams(s,side,face,moving):
    # Lines stop short of the nose wrap and the serial/tiger artwork.
    h0,h1 = (3.775,5.536) if moving else (3.348,3.711)
    direction = Vector((side*.968,0.,.251))*face
    for t in (.084,.927):
        line = []
        for j,z in enumerate(seq(h0,h1,round((h1-h0)/.049))):
            a,b,_ = fin_limits(z)
            q = mix(a,b,t)
            line.append((q,z))
            nail(s,'screw',fin_xyz(side,q+.015,z,face,.0016),direction,.0041)
        fin_line(s,side,face,line,.0044)
    for h in (h0+.029,h1-.014):
        a,b,_ = fin_limits(h)
        fin_line(s,side,face,[(a+.053,h),(b-.036,h)],.0032)
        for q in seq(a+.072,b-.045,round((b-a)/.068)):
            nail(s,'screw',fin_xyz(side,q,h+.013,face,.0015),direction,.004)
    if moving:
        hatch_y = (27.682,28.671)
        hatch_z = 3.946
        paths = [[(28.074,3.77),(28.294,4.964),(28.664,5.493)],
                 [(30.37,3.79),(30.097,5.486)],[(27.684,5.116),(30.501,5.116)]]
    else:
        hatch_y = (26.722,27.574,28.86,29.66,30.235)
        hatch_z = 3.548
        paths = [[(27.934,3.387),(27.934,3.728)],[(29.114,3.387),(29.114,3.728)]]
    for path in paths:
        fin_line(s,side,face,path,.0038)
    for q in hatch_y:
        h = hatch_z
        line = [(q+x,h+v) for x,v in fillet(.092,.058,.014,4)]
        fin_line(s,side,face,line,.0043,True)
        for x in seq(-.073,.073,4):
            for a in SIDES:
                nail(s,'screw',fin_xyz(side,q+x,h+a*.045,face,.0016),direction,.0048)
        for d in SIDES:
            u = q+d*.021
            z = h+.079
            line = [(u-.014,z),(u+.014,z)]
            rows = [[fin_xyz(side,y,v,face,.0018) for y,v in path] for path in strip_rows(line,.009)]
            surface(s,'faded',rows,flip=side*face<0)
    if moving:
        for q in (28.171,28.68,29.154):
            for h in (5.157,5.199):
                for n in range(4):
                    start = q+.017*n
                    p = [(start,h),(start+.011,h),(start+.011,h+.009),(start,h+.009)]
                    poly(s,'red',[fin_xyz(side,y,z,face,.0019) for y,z in p],side*face<0)
    else:
        # Access lip along the fin foot.
        path = [(q,3.28) for q in seq(25.789,27.04,15)]
        fin_line(s,side,face,path,.0058)
        for q in (25.882,26.932,28.876,29.941,30.688):
            for h in (3.312,3.351):
                countersink(s,'screw',fin_xyz(side,q,h,face,.002),direction,.0072,True)

def inclined_fins(root):
    for side in SIDES:
        base,blade = batch(),batch()
        fin_mesh(base,side,False)
        fin_mesh(blade,side,True)
        for face in SIDES:
            fin_seams(base,side,face,False)
            fin_seams(blade,side,face,True)
        label = which(side)
        pivot = Vector(fin_base(side,28.35,3.748,0.))
        axis = Vector(fin_base(side,28.35,4.748,0.))-pivot
        pin(base,'steel',pivot,axis,.061,.073,36)
        assemble(base,'fin-root',label+' · vertical stabilizer fillet')
        parent = group('port-rudder' if side>0 else 'starboard-rudder',label+' · canted pivot',pivot)
        joint(parent,'rudder',axis,-5.25)
        assemble(blade,'rudder',label+' · all-moving fin',parent=parent)

# Assembly: windscreens

def upper_fore(s,side):
    rows = []
    for t in seq(0.,1.,11):
        row = []
        for x in seq(0.,.545,48):
            q = mix(4.55,nose_bead(x),t)
            offset = screen_z(x,0.)-center_height(profile(nose_bead(x)),x,1)
            row.append(fuselage(side*x,q,1,offset*ease(t)))
        rows.append(row)
    surface(s,'skin',rows,flip=side<0)

def wind_panels(s,light,side):
    # Pair of raked, triangular windows set into the raised centre mullion.
    for a,b,n in ((0.,.026,3),(.273,.306,4),(.306,.545,15)):
        grid = []
        for t in seq(0.,1.,7):
            row = []
            for x in seq(a,b,n):
                q = mix(nose_bead(x),wind_back(x),t)
                row.append(brow_point(side,x,q))
            grid.append(row)
        surface(s,'hood',grid,flip=side<0)
    front,rear,glass,rim0,rim1 = [],[],[],[],[]
    for x in seq(.026,.273,26):
        near = .049+.005*fade(x,.08,.27)
        aft = .024-.012*fade(x,.13,.272)
        q0,q1 = nose_bead(x)+near,wind_back(x)-aft
        front.append([brow_point(side,x,q) for q in seq(nose_bead(x),q0,3)])
        rear.append([brow_point(side,x,q) for q in seq(q1,wind_back(x),3)])
        glass.append([brow_point(side,x,q,-.009) for q in seq(q0,q1,11)])
        rim0.append(brow_point(side,x,q0))
        rim1.append(brow_point(side,x,q1))
    surface(s,'hood',front,flip=side>0)
    surface(s,'hood',rear,flip=side>0)
    surface(light,'glass',glass,flip=side>0)
    rim = rim0+rim1[::-1]
    tube(s,'film',rim,.0065,10,True)
    tube(s,'steel',[(x,q-.002,z+.004) for x,q,z in rim],.0034,8,True)
    surface(s,'seal',[[p,(p[0],p[1],p[2]-.028)] for p in rim+[rim[0]]])
    tube(s,'seal',[brow_point(side,x,wind_back(x),-.002) for x in seq(0,.545,38)],.012,9)
    for x in seq(.038,.252,10):
        q = nose_bead(x)+.024
        p = brow_point(side,x,q,.002)
        pin(s,'screw',p,(side*.5,-.6,.63),.0037,.003,8)

def crew_bridge(s,side):
    rows = []
    for t in seq(0.,1.,19):
        row = []
        for v in seq(0.,1.,32):
            x,start,z0 = hood_profile(0,1.,v)
            q = mix(start+.011,6.962,t)
            z = center_height(profile(q),x,1)
            offset = z0-center_height(profile(start),x,1)
            row.append((side*x,q,z+offset*(1.-ease(t))))
        rows.append(row)
    surface(s,'skin',rows,flip=side<0)
    for k in (0,-1):
        path = rows[k]
        tube(s,'seal',path,.012,9)
        surface(s,'liner',[[p,(p[0],p[1],max(2.184,p[2]-.16))] for p in path],flip=(k==0)==(side>0))
    back = [[fuselage(side*x,mix(nav_hood_rear(x)+.011,8.44,t))
             for x in seq(0.,.545,34)] for t in seq(0.,1.,10)]
    surface(s,'ridge',back,flip=side<0)
    tube(s,'seal',back[0],.012,9)
    surface(s,'liner',[[p,(p[0],p[1],p[2]-.18)] for p in back[0]],flip=side<0)
    # Split fixed knuckles and hinge carriers clear the swept latch rails.
    for seat in (0,1):
        _,q,z = hood_profile(seat,1.,0.)
        c = Vector((side*.076,q,z-.012))
        rod(s,'steel',c-Vector(X)*.019,c+Vector(X)*.019,.023,23,.003)
        pin(s,'screw',c+Vector(X)*(.019*side),X,.014,.007,11,.001)
        path = [(c.x-.016,q+y,z+h) for y,h in
                 ((-.014,-.014),(.009,.004),(.097,-.088),(.097,-.194),(.023,-.196),(.007,-.069))]
        extrude(s,'liner',path,(.032,0.,0.))
        for y,h in ((.048,-.092),(.066,-.136)):
            pin(s,'nickel',(c.x+side*.016,q+y,z+h),X,.008,.006,8)
        # Visible inner supports at the ends of the cockpit pressure frame.
        y0 = 7.924 if seat else 6.492
        t = Vector((side*.197,y0,2.823))
        end = c+Vector((side*.027,.034,-.071))
        rod(s,'steel',t,end,.019,18,.003)
        rod(s,'brass',t-Vector(Z)*.206,t,.025,17,.003)
        pin(s,'nickel',t,X,.036,.073,21,.004)
        for d in (-.077,-.022,.031):
            pin(s,'rub',t+Vector(Z)*d,Z,.026,.009,15)
        block(s,'liner',t+Vector((0,.039,-.051)),(.091,.051,.194),.013,.004)
        for dz in (-.117,-.067):
            pin(s,'screw',t+Vector((side*.041,.035,dz)),X,.008,.013,11)
    # End returns on the lower rails and raised hinges.
    for seat in (0,1):
        qa,qb = cab_open(seat)
        qs = seq(qa-.065,qb+.05,35)
        sill = [fuselage(side*.544,q) for q in qs]
        tube(s,'seal',sill,.009,10)
        inner = [(side*.473,q,z-.015) for x,q,z in sill]
        surface(s,'rub',[inner,sill],flip=side>0)
        floor = [(side*.41,q,1.883) for x,q,z in sill]
        surface(s,'liner',[floor,inner],flip=side<0)
        for x,q,z in inner[2:-1:2]:
            pin(s,'screw',(x+side*.033,q,z+.01),Z,.006,.005,9)
        for x,q,z in inner[5:-1:9]:
            block(s,'nickel',(x+side*.009,q,z-.015),(.047,.064,.039),.008,.003,n=2)

def windscreens(root):
    shell, panes = batch(),batch()
    for side in SIDES:
        upper_fore(shell,side)
        wind_panels(shell,panes,side)
        crew_bridge(shell,side)
    rod(shell,'hood',(0,4.774,2.645),(0,5.311,2.990),.017,20,.004,.023)
    for q in (4.849,4.998,5.132,5.262):
        z = 2.647+(q-4.774)*.642
        pin(shell,'nickel',(0,q-.011,z+.017),(0,-.65,1),.004,.003,10)
    assemble(shell,'sills','Fixed windshield frames · septum and twin sill rails')
    assemble(panes,'windscreen','Two inclined forward lites')

# Assembly: crew_hoods

def hood_mesh(s,panes,side,seat):
    a,b = (.223,.681) if seat else (.054,.549)
    # A continuous inner metal return follows the unequal window reveals.
    for t0,t1 in ((.0,a),(a,b),(b,1.)):
        for v0,v1 in ((0.,.24),(.24,.75),(.75,1.)):
            glass = v0==.24 and t0==a
            nt = max(5,round((t1-t0)*39))
            nv = max(9,round((v1-v0)*44))
            ts = seq(t0,t1,nt)
            vs = seq(v0,v1,nv)
            if glass:
                surface(panes,'glass',[[cap(side,seat,t,v,-.006) for v in vs] for t in ts],flip=side<0)
                continue
            surface(s,'hood',[[cap(side,seat,t,v) for v in vs] for t in ts],flip=side<0)
            surface(s,'bay',[[cap(side,seat,t,v,-.036) for v in vs] for t in ts],flip=side>0)
    shape = [(a,v) for v in seq(.24,.75,18)[:-1]]
    shape += [(t,.75) for t in seq(a,b,18)[:-1]]
    shape += [(b,v) for v in seq(.75,.24,18)[:-1]]
    shape += [(t,.24) for t in seq(b,a,18)[:-1]]
    for lift,r,key in ((-.025,.012,'joint'),(-.002,.0068,'film'),(.003,.003,'rub')):
        tube(s,key,[cap(side,seat,t,v,lift) for t,v in shape],r,10,True)
    surface(s,'seal',[[cap(side,seat,t,v,d) for d in (0.,-.036)] for t,v in shape+[shape[0]]],flip=side>0)
    for v in (.22,.77):
        for t in seq(a+.012,b-.012,8):
            p = cap(side,seat,t,v,.0016)
            pin(s,'screw',p,(side*.7,0.,.71),.0032,.0027,8)
    # Cabin-facing return, black rubber land and latch fingers.
    edge = [(0.,v) for v in seq(0.,1.,27)[:-1]]
    edge += [(t,1.) for t in seq(0.,1.,33)[:-1]]
    edge += [(1.,v) for v in seq(1.,0.,27)]
    surface(s,'liner',[[cap(side,seat,t,v,d) for d in (0.,-.036)] for t,v in edge],flip=side<0)
    tube(s,'seal',[cap(side,seat,t,v,-.036) for t,v in edge],.009,10)
    tube(s,'liner',[cap(side,seat,t,v,-.055) for t,v in edge],.022,12)
    for t in (.137,.412,.747):
        x,q,z = cap(side,seat,t,.96,-.054)
        block(s,'steel',(x,q,z-.022),(.043,.089,.034),.009,.004,n=3)
        rod(s,'nickel',(x,q-.015,z-.032),(x,q+.015,z-.032),.009,10)
    # Flush manual grip on the inside and pair of red keeper fingers.
    x,q,z = cap(side,seat,.765,.886,-.061)
    pin(s,'steel',(x,q,z),Y,.009,.155,14)
    for d in (-.072,.072):
        rod(s,'steel',(x,q+d,z),(x+side*.035,q+d,z+.032),.0085,12)
        pin(s,'carmine',(x,q+d,z),X,.007,.029,10)
    # The bearing cheek and spring link travel with the lid.
    _,q,z = hood_profile(seat,1.,0.)
    shoulder = Vector(cap(side,seat,.764,.49,-.079))
    toe = Vector((side*.104,q-.019,z-.046))
    rod(s,'steel',toe,shoulder,.015,14,.003)
    rod(s,'liner',toe,Vector((side*.23,shoulder.y-.079,shoulder.z-.022)),.013,12,.002)
    pin(s,'nickel',shoulder,X,.029,.069,18,.0027)
    pin(s,'brass',shoulder+Vector((side*.032,0.,0.)),X,.013,.014,8)
    for t in seq(.149,.89,11):
        x,y,h = cap(side,seat,t,.935,.0027)
        nail(s,'screw',(x,y,h),(.676*side,0,.738),.0046)
    for v in seq(.031,.918,13):
        x,y,h = cap(side,seat,.025,v,.0031)
        nail(s,'screw',(x,y,h),(.418*side,0,.909),.0045)
    # Concealed tongue plugged into the centre trunnion of each hood.
    _,q,z = hood_profile(seat,1.,0.)
    ear = [(side*.023,q+y,z+h) for y,h in
           ((-.116,-.036),(-.083,-.029),(-.009,.002),(.002,-.028),(-.032,-.092),(-.134,-.075))]
    extrude(s,'steel',ear,(side*.026,0.,0.))
    x,q,z = cap(side,seat,.975,.65,-.066)
    block(s,'graphite',(x,q,z),(.076,.057,.088),.012,.005,n=3)
    pin(s,'brass',(x,q-.029,z),Y,.014,.012,10)

def crew_hoods(root):
    for seat in (0,1):
        label = 'Navigator' if seat else 'Pilot'
        s,panes = batch(),batch()
        for side in SIDES:
            hood_mesh(s,panes,side,seat)
        x,q,z = hood_profile(seat,1.,0.)
        pivot = (0.,q,z-.012)
        pin(s,'nickel',pivot,X,.014,.214,24,.002)
        o = group(canopy_key(seat),label+' · transverse hood hinge',pivot)
        joint(o,'canopy',X,-57.7 if seat else -40.0)
        assemble(s,'canopy',label+' · latch rails and hood',parent=o)
        assemble(panes,'side-glass',label+' · recessed glazing',parent=o)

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

def blackbird_tyre(s,nose):
    radius = .3175 if nose else .34925
    half = .085725 if nose else .09525
    ground = .955*radius if nose else .941*radius
    hub = .568 if nose else .601
    side = 'flat' if nose else 'silver'
    shoulder = [(0.,hub),(.73,hub),(.805,hub+.005),(.89,hub+.03),
                (.956,.703),(.988,.764),(1.,.809),(.995,.85),(.976,.881),
                (.944,.917),(.907,.941),(.86,.959),(.811,.973),(.755,.983),(.70,.989)]
    for sign in SIDES:
        line = [(sign*u,r) for u,r in shoulder]
        contact_band(s,side,radius,half,ground,line if sign<0 else line[::-1],80)
    if nose:
        section = [(-.7,.989),(-.616,.993),(-.47,.998),(-.391,.998),(-.385,.982),
                   (-.344,.982),(-.333,.998),(-.044,1.),(-.033,.985),(.033,.985),
                   (.044,1.),(.333,.998),(.344,.982),(.385,.982),(.391,.998),
                   (.47,.998),(.616,.993),(.70,.989)]
        contact_band(s,'tread',radius,half,ground,section,80)
    else:
        section = [(-.70,.989),(-.596,.994),(-.433,.998),(-.227,.9995),
                   (0.,1.),(.227,.9995),(.433,.998),(.596,.994),(.70,.989)]
        contact_band(s,'heat-tread',radius,half,ground,section,80)
    return radius,half,ground

def wheel_hub(s,r,h,nose):
    # Recessed cast hub, bolt circle, rolled rim and three-pronged cover.
    scale = r*(.569 if nose else .6035)
    face = 'iron' if nose else 'graphite'
    pin(s,'joint',(0,0,0),X,scale,h*1.08,64)
    for sign in SIDES:
        axis = (sign,0,0)
        revolve(s,face,(0.,0.,0.),axis,[
            (h*.48,scale*1.02),(h*.745,scale*1.015),(h*.807,scale*.997),
            (h*.835,scale*.978),(h*.83,scale*.944),(h*.759,scale*.926),
            (h*.679,scale*.909),(h*.66,scale*.864),(h*.604,scale*.84),
            (h*.604,scale*.31),(h*.65,scale*.255),(h*.74,scale*.221),
            (h*.799,scale*.218),(h*.83,scale*.16),(h*.832,scale*.025)],64,True)
        for i,ratio in enumerate((.939,.839,.748)):
            p = Vector((sign*h*(.785-i*.094),0.,0.))
            torus(s,'steel' if i else 'nickel',p,X,scale*ratio,.00345,56,6)
        p = Vector((sign*h*.842,0.,0.))
        pin(s,'steel',p,X,scale*.155,.022,20,.003)
        pin(s,'nickel',p+Vector(axis)*.012,X,scale*.083,.009,6)
        for j in range(12):
            a = j*pi/6
            y,z = scale*cos(a),scale*sin(a)
            d = Vector((0.,y,z))
            pin(s,'nickel',d*.784+Vector(axis)*h*.633,X,.0076,.009,6)
        if not nose:
            for j in range(3):
                a = pi/2-tau*j/3
                d = Vector((0,cos(a),sin(a)))
                v = Vector((0,-sin(a),cos(a)))
                c = Vector(axis)*h*.848
                pts = [c+.116*scale*d-.021*v,c+.857*scale*d-.008*v,
                       c+.89*scale*d,c+.857*scale*d+.008*v,c+.116*scale*d+.021*v]
                extrude(s,'steel',pts,Vector(axis)*.009)
                block(s,'bay',c+Vector(axis)*.009+d*.071,(.055,.015,.002),.007,0.,(d,v,axis),3)
        else:
            for j in range(8):
                a = j*pi/4
                y,z = scale*cos(a),scale*sin(a)
                pin(s,'joint',(sign*h*.622,y*.54,z*.54),X,.022,.004,14)
                pin(s,'rub',(sign*h*.63,y*.55,z*.55),X,.014,.004,12)

def wheel_sets(root):
    paint('heat-tread','Aluminized rubber · worn contact surface','534f4b',.24,.639)
    main = None
    for nose in (False,True):
        rubber = batch()
        r,h,height = blackbird_tyre(rubber,nose)
        wheel_hub(rubber,r,h,nose)
        part = 'nose-wheel' if nose else 'main-wheel'
        title = 'Paired nose tyre' if nose else 'Heat-silver main wheel'
        master = assemble(rubber,part,title,(0.,0.,0.))
        centers = []
        for sign in SIDES:
            if nose:
                centers.append((sign*.181,10.56,height))
            else:
                for i in (-1,0,1):
                    centers.append((sign*(2.545+.286*i),22.11192,height))
        master.location = Vector(centers[0])-Vector(DATUM)
        for xyz in centers[1:]:
            linked(master,xyz)

# Assembly: wheel_wells

def well_point(side, x, q, high):
    z = wing_z(x,q,-1)
    if high:
        z = min(2.477,wing_z(x,q,1)-.042)
    return Vector((side*x,q,z))

def transverse_well(s, side):
    # Bay spans across the lower centre section from the paired keel doors
    # to the curved outer doors. The visible return is continuous.
    a,b = 21.46,22.86
    xs = seq(.095,2.98,42)
    qs = seq(a,b,13)
    rows = [[well_point(side,x,q,True) for x in xs] for q in qs]
    surface(s,'bay',rows,flip=side>0)
    for q in (a,b):
        rows = [[well_point(side,x,q,i) for i in (0,1)] for x in xs]
        surface(s,'steel',rows,flip=(q==b)==(side>0))
        line = [well_point(side,x,q,False) for x in xs]
        tube(s,'rub',line,.012,8)
        for j,x in enumerate(xs[2:-1:2]):
            p = well_point(side,x,q,False)
            d = Vector((0.,.011 if q==a else -.011,0.))
            block(s,'nickel',p+d+Vector(Z)*.068,(.033,.032,.122),.006,.002,n=2)
            pin(s,'brass',p+2.5*d+Vector(Z)*.077,Y,.009,.009,6)
    for x in (.095,2.98):
        rows = [[well_point(side,x,q,i) for i in (0,1)] for q in qs]
        surface(s,'liner',rows,flip=(x<1)==(side>0))
    for x in (.19,.47,.78,1.15,1.51,1.85,2.14,2.79):
        p = well_point(side,x,22.16,True)
        block(s,'liner',p-Vector(Z)*.019,(.064,1.38,.042),.009,.006,n=2)
        block(s,'rub',p-Vector(Z)*.042,(.022,1.341,.012),.003,.002,n=2)
    for i in range(4):
        q = 21.66+.069*i
        line = [well_point(side,x,q,True)-Vector(Z)*.074 for x in xs[1:33]]
        tube(s,'nickel' if i%2 else 'brass',line,.011,8)
    for i in range(10):
        x = .221+.17*i
        p = well_point(side,x,22.65,True)-Vector(Z)*.045
        pin(s,'steel',p,Z,.059,.024,12)
        pin(s,'bay',p-Vector(Z)*.013,Z,.041,.011,12)

def keel_door(s, sign):
    hinge = Vector((sign*.109,22.16,1.476))
    free = Vector((sign*.528,22.16,.277))
    t = (free-hinge).normalized()
    w = (free-hinge).length
    p = .5*(hinge+free)
    normal = t.cross(Vector(Y))*sign
    ori = (Y,t,normal)
    block(s,'skin',p,(1.366,w,.038),.025,.007,ori)
    # Titanium interior skin, nested rectangular stiffener beads.
    block(s,'nickel',p+.02*normal,(1.325,w-.047,.014),.018,.003,ori)
    for d,h in ((-.457,.317),(-.205,.145),(.069,.351),(.376,.188),(.545,.086)):
        c = p+d*t+normal*.033
        if d<-.35:
            for j in (-1,0,1):
                block(s,'alu',c+Vector(Y)*j*.377,(.341,h,.016),.019,.004,ori,n=3)
        else:
            block(s,'alu',c,(1.168,h,.013),.026,.005,ori,n=3)
    for d in (-.59,-.257,-.115,.258,.503,.6):
        block(s,'steel',p+t*d+normal*.037,(1.25,.023,.018),.005,.003,ori,n=2)
        for q in seq(-.584,.584,14):
            pin(s,'joint',p+t*d+normal*.048+Vector(Y)*q,normal,.0045,.0045,7)
    for j in SIDES:
        c = p+Vector(Y)*(.647*j)+normal*.03
        block(s,'rub',c,(.049,w-.064,.037),.012,.006,ori,n=2)
        block(s,'liner',c+t*.006-normal*.056,(.039,w-.072,.014),.008,.003,ori,n=2)
        for d in seq(-.56,.56,19):
            pin(s,'screw',c+t*d+normal*.019,normal,.0058,.004,8)
        wedge = [c+t*d+normal*offset for d,offset in ((-.574,.016),(-.434,.186),(-.27,.018))]
        extrude(s,'steel',wedge,(0.,j*.025,0.))
        e = c+t*(-.434)+normal*.165
        pin(s,'nickel',e,Y,.023,.064,16,.003)
        pin(s,'brass',e,Y,.013,.069,8)
        toe = [c+t*d+normal*offset for d,offset in ((.495,.02),(.599,.02),(.57,.133))]
        extrude(s,'rub',toe,(0.,j*.014,0.))
    for q in (21.68,22.61):
        rod(s,'steel',(0.,q,1.442),(sign*.198,q,1.441),.049,16,.004)
        pin(s,'nickel',(sign*.12,q,1.454),Y,.061,.135,20,.004)

def curtain_point(sign, t, u, off=0.):
    return Vector((sign*(2.997+.145*t**3+.018*t+off),
                   22.16+u*(.684-.042*t)+.027*t,
                   1.932-1.512*t))

def outer_door(s, sign):
    for off,k in ((.014,'skin'),(-.014,'nickel')):
        grid = [[curtain_point(sign,t,u,off) for u in seq(-1.,1.,13)] for t in seq(0.,1.,21)]
        surface(s,k,grid,flip=sign*off>0)
    for end in SIDES:
        rows = [[curtain_point(sign,t,end,o) for o in (-.014,.014)] for t in seq(0.,1.,21)]
        surface(s,'iron',rows,flip=sign*end<0)
        tube(s,'rub',[curtain_point(sign,t,end,.011) for t in seq(0.,1.,21)],.009,9)
        tube(s,'steel',[curtain_point(sign,t,end*.933,-.022) for t in seq(.045,.952,17)],.014,10)
        for t in seq(.073,.927,21):
            pin(s,'joint',curtain_point(sign,t,end*.945,.014),X,.0058,.0028,8)
    for d in (.021,.21,.48,.669,.963):
        tube(s,'steel',[curtain_point(sign,d,u,-.018) for u in seq(-.925,.925,12)],.014,8)
        for u in seq(-.85,.85,19):
            pin(s,'screw',curtain_point(sign,d,u,-.031),X,.0048,.003,7)
    for t in (0.,1.):
        rows = [[curtain_point(sign,t,u,o) for o in (-.014,.014)] for u in seq(-1.,1.,15)]
        surface(s,'rub',rows,flip=(t==0.)==(sign>0))
    tube(s,'joint',[curtain_point(sign,.438,u,.014) for u in seq(-1.,1.,13)],.004,7)
    for q in (21.61,22.71):
        block(s,'steel',(sign*2.945,q,1.881),(.107,.12,.235),.019,.005,n=3)
        pin(s,'nickel',(sign*2.956,q,1.925),Y,.036,.16,16)
        rod(s,'steel',(sign*2.978,q,1.59),(sign*2.62,22.155,1.462),.017,12)

def nose_well(s,doors):
    a,b = 8.315,10.995
    qs = seq(a,b,30)
    xs = seq(-.335,.335,16)
    surface(s,'liner',[[(x,q,1.971) for x in xs] for q in qs],flip=True)
    for q in (a,b):
        surface(s,'steel',[[fuselage(x,q,-1),(x,q,1.971)] for x in xs],flip=q==b)
    for q in seq(a+.045,b-.045,10):
        block(s,'nickel',(0,q,1.95),(.668,.02,.044),.006,.003,n=2)
    for j in range(5):
        x = -.269+.040*j
        rod(s,'brass' if j==2 else 'rub',(x,a,1.89),(x,9.815,1.89),.012,10)
    for side in SIDES:
        x = side*.335
        rows = [[fuselage(x,q,-1),(x,q,1.971)] for q in qs]
        surface(s,'liner',rows,flip=side<0)
        tube(s,'rub',[fuselage(x,q,-1) for q in qs],.011,9)
        for q in qs[1:-1:2]:
            pin(s,'bay',(x,q,1.72),X,.059,.019,14)
            pin(s,'nickel',(x-side*.012,q,1.72),X,.030,.012,12)
        for q in (8.57,9.44,10.02):
            block(s,'steel',(x,q,1.585),(.046,.12,.078),.008,.005,n=2)
            pin(s,'brass',(x,q,1.541),Y,.027,.152,14,.003)
        # Short paired clamshells, black outer lacquer and unpainted returns.
        normal = Vector((-side,0.,-.079)).normalized()
        spanwise = Vector((-side*.079,0,1.)).normalized()
        center = Vector((side*.354,9.248,1.349))
        ori = (Y,spanwise,normal)
        block(doors,'skin',center,(1.836,.363,.031),.018,.007,ori)
        block(doors,'nickel',center+normal*.017,(1.77,.332,.014),.018,.004,ori)
        for q in seq(-.81,.81,8):
            block(doors,'rub',center+normal*.026+Vector(Y)*q,(.029,.306,.012),.006,.003,ori,n=2)
            for t in (-.11,-.023,.056,.107):
                pin(doors,'iron',center+normal*.033+Vector(Y)*q+spanwise*t,normal,.005,.003,7)
        for q in (-.814,.414):
            p = center+normal*.047+Vector(Y)*q+spanwise*.069
            pin(doors,'nickel',p,Y,.024,.047,14)
            rod(doors,'steel',p,(side*.238,9.134+q,1.793),.009,10)
    # Rear fairing behind the nose strut.
    for side in SIDES:
        rod(doors,'rub',(side*.21,10.976,1.483),(side*.136,10.73,.924),.013,12)
    block(doors,'panel',(0.,10.88,1.219),(.32,.023,.526),.01,.004)

def wheel_wells(root):
    bays,doors = batch(),batch()
    for side in SIDES:
        transverse_well(bays,side)
        keel_door(doors,side)
        outer_door(doors,side)
    nose_well(bays,doors)
    assemble(bays,'wheel-wells','Nose bay and transverse main bays · ribbed returns')
    assemble(doors,'doors','Keel pair · curved wheel shields and nose shutters')

# Assembly: gear_trunnions

def main_truck(s, side):
    x = side*2.545
    q = 22.11192
    z = .34925*.941
    # Bridge over the centre tyre, with each fork dropping into a wheel gap.
    rod(s,'steel',(x-.354,q,z),(x+.354,q,z),.046,32,.007)
    for sign in SIDES:
        xx = x+sign*.143
        section = [(xx-.022,q+dy,z+dz) for dy,dz in
            ((-.043,-.033),(.059,-.034),(.094,.121),(.126,.352),(.087,.443),
             (-.081,.443),(-.092,.352),(-.071,.121))]
        extrude(s,'steel',section,(.044,0.,0.))
        rod(s,'rub',(xx,q-.04,z+.022),(xx,q-.077,.709),.013,12)
        pin(s,'nickel',(xx,q,z),X,.059,.051,24,.003)
        pin(s,'graphite',(xx,q+.021,.691),X,.056,.055,16)
    p = Vector((x,q+.042,.749))
    block(s,'graphite',p,(.341,.217,.106),.037,.012,n=4)
    rod(s,'steel',(x-.157,q+.02,.75),(x+.157,q+.02,.75),.058,24,.004)
    for offset in (-.12,.12):
        pin(s,'brass',(x+offset,q-.079,.741),Y,.019,.038,8)
    # Stepped oleo, concentric collars and retaining rings.
    c = Vector((x,q+.059,0.))
    intervals = [
        ('iron',.763,.811,.112),('bronze',.785,.968,.100),
        ('steel',.926,.959,.127),('graphite',.946,1.082,.133),
        ('nickel',1.043,1.080,.138),('graphite',1.085,1.388,.118),
        ('alu',1.341,1.375,.125),('steel',1.371,1.439,.128),
        ('iron',1.429,1.764,.136),('rub',1.702,1.881,.154),
        ('steel',1.842,2.071,.138),
    ]
    for key,a,b,r in intervals:
        rod(s,key,c+Vector(Z)*a,c+Vector(Z)*b,r,32,.004)
    for h,r in ((.811,.101),(.934,.13),(1.084,.124),(1.373,.123),(1.429,.13),(1.803,.153)):
        torus(s,'brass' if h<1. else 'rub',c+Vector(Z)*h,Z,r,.005,32,7)
    # Forked torque link and hinge pin ends. Keep the knee in front of the axle.
    hinges = ((-.052,.746),(-.427,.875),(-.063,1.021))
    for sign in SIDES:
        xx = x+sign*.059
        for j in range(2):
            y1,z1 = hinges[j]
            y2,z2 = hinges[j+1]
            a = Vector((xx,q+y1,z1))
            b = Vector((xx,q+y2,z2))
            v = (b-a).normalized()
            d = v.cross(Vector(X))
            block(s,'steel',.5*(a+b),(.031,(a-b).length,.047),.009,.003,(X,v,d),3)
            block(s,'rub',.5*(a+b)+Vector(X)*.016*sign,(.003,(a-b).length*.658,.018),.001,0.,(X,v,d),2)
    for y0,z0 in hinges:
        pin(s,'nickel',(x,q+y0,z0),X,.033,.177,18,.003)
        pin(s,'rub',(x,q+y0,z0),X,.022,.189,10)
        pin(s,'brass',(x,q+y0,z0),X,.014,.203,6)
    for offset in (-.089,.089):
        a = Vector((x+offset,q-.039,1.17))
        b = Vector((x+offset,q-.041,1.938))
        rod(s,'nickel',a,b,.019,12)
        pin(s,'brass',a,Z,.025,.031,8)
        pin(s,'rub',b,Z,.025,.043,8)
    # Flexible tails curve clear of the rotating rubber.
    for i in (0,1):
        xx = x+side*(.093+.037*i)
        path = bezier((xx,q-.11,1.501),(xx,q-.091,1.299),
                      (xx,q-.126,1.236),(xx,q-.219,1.191),12)
        path += bezier(path[-1],(xx,q-.407,1.097),(xx,q-.618,.728),(xx,q-.45,.68),21)[1:]
        path += bezier(path[-1],(xx,q-.358,.659),(xx,q-.342,.768),(xx,q-.106,.745),13)[1:]
        tube(s,'rub' if i==0 else 'steel',path,.0094,10)
        for j in (8,16,22,32,42):
            elbow = path[j+1]-path[j-1]
            pin(s,'brass',path[j],elbow,.0135,.022,8)
    # Oblique tie and its split seat, visible through the wheel-well opening.
    near = Vector((side*2.511,q+.163,1.498))
    far = Vector((side*1.31,q+.405,2.054))
    knee = near.lerp(far,.567)
    rod(s,'graphite',near,knee,.047,20,.006)
    rod(s,'chrome',knee,far,.031,20,.003)
    pin(s,'steel',knee,Y,.059,.135,18,.005)
    for sign in SIDES:
        a = near+Vector(Y)*sign*.087
        b = far+Vector(Y)*sign*.198
        rod(s,'nickel',a,b,.019,12)
    pin(s,'rub',far,Y,.07,.317,19,.007)
    pin(s,'brass',far,Y,.042,.332,8)

def landing_spot(s, x, q, z, r):
    c = Vector((x,q,z))
    w = Vector((0.,-.997,-.081)).normalized()
    revolve(s,'nickel',c,w,[
        (-r*1.09,r*.213),(-r*.94,r*.471),(-r*.713,r*.759),(-r*.492,r*.925),
        (-r*.205,r*.993),(-r*.047,r),(.023*r,r*.986),(.027*r,r*.883),
        (-.163*r,r*.83),(-.413*r,r*.712),(-.61*r,r*.515),(-.73*r,r*.26)],32)
    torus(s,'alu',c,w,.944*r,r*.047,36,8)
    pin(s,'ivory',c-.561*r*w,w,r*.254,r*.329,16,.004)
    revolve(s,'lamp',c,w,[(.008*r,.899*r),(.035*r,.701*r),(.06*r,.576*r),(.075*r,.252*r),(.078*r,.015*r)],36)

def nose_truck(s):
    q = 10.56
    z = .3175*.955
    c = Vector((0.,q,0.))
    rod(s,'steel',(-.238,q,z),(.238,q,z),.043,28,.003)
    pin(s,'iron',(0,q,z),X,.068,.139,24,.005)
    for key,a,b,r in (
        ('steel',z,.465,.061),('bronze',.442,.62,.068),
        ('rub',.612,.668,.078),('nickel',.650,.751,.074),('alu',.736,.786,.088),
        ('iron',.783,.873,.096),('graphite',.875,1.03,.106),('nickel',1.016,1.061,.106),
        ('iron',1.054,1.252,.127),('rub',1.236,1.338,.138),('steel',1.311,1.768,.111)):
        rod(s,key,c+Vector(Z)*a,c+Vector(Z)*b,r,28,.004)
    for h,r in ((.632,.082),(.743,.091),(.794,.099),(.87,.095),(1.049,.111),(1.295,.139)):
        torus(s,'steel',c+Vector(Z)*h,Z,r,.0045,32,7)
    # Rear-facing links, steering collar and pins.
    for sign in SIDES:
        a = Vector((sign*.057,q+.057,.395))
        b = Vector((sign*.031,q+.213,.605))
        d = Vector((sign*.082,q+.096,.824))
        rod(s,'graphite',a,b,.017,16,.002)
        rod(s,'steel',b,d,.023,16,.003)
        e = Vector((sign*.068,q+.062,.896))
        f = Vector((sign*.221,q+.137,.805))
        rod(s,'steel',e,f,.024,14,.002)
        pin(s,'nickel',f,Z,.027,.049,16)
        g = Vector((sign*.066,10.82,1.491))
        rod(s,'rub',g,f,.018,12)
        pin(s,'steel',g,X,.032,.102,14)
        rod(s,'steel',(sign*.134,9.837,1.733),(sign*.059,q-.029,1.253),.024,13)
        line = bezier((sign*.101,q-.081,1.677),(sign*.173,q-.151,1.391),
                      (sign*.174,q-.115,1.17),(sign*.113,q-.12,1.05))
        tube(s,'rub',line,.009,9)
        for j in (5,14):
            pin(s,'alu',line[j],line[j+1]-line[j-1],.011,.023,8)
    pin(s,'steel',(0.,q+.213,.605),X,.028,.088,16)
    pin(s,'brass',(0.,q+.213,.605),X,.017,.11,8)
    # Perforated appearance of the triangular steering yoke.
    a = [(x,q+.105,z0) for x,z0 in ((-.096,.836),(.096,.836),(.027,.605),(-.027,.605))]
    extrude(s,'nickel',a,(0.,.027,0.))
    for h,r in ((.771,.036),(.697,.022)):
        pin(s,'iron',(0.,q+.134,h),Y,r,.009,20)
        torus(s,'steel',(0.,q+.138,h),Y,r,.0025,24,7)
    block(s,'steel',(-.056,q-.137,.968),(.274,.087,.062),.015,.005)
    landing_spot(s,-.138,q-.239,.931,.101)
    landing_spot(s,.006,q-.223,1.019,.078)
    for x,h in ((-.138,.931),(.006,1.019)):
        pin(s,'steel',(x,q-.164,h),X,.018,.175,12)

def gear_trunnions(root):
    main,nose = batch(),batch()
    for side in SIDES:
        main_truck(main,side)
    nose_truck(nose)
    assemble(main,'main-gear','Twin oleos · torque links, flexible lines and silver retaining bands')
    assemble(nose,'nose-gear','Nose trunnion · steering yoke and offset taxi lights')

# Assembly: furnishings

def upholstery(s,key,p,orientation,size,wrinkles):
    # Cushions are rounded superellipse lofts with shallow fabric creasing.
    u,v,w = [Vector(a).normalized() for a in orientation]
    c = Vector(p)
    ax,ay,az = [r*.5 for r in size]
    angles = seq(0.,tau,72)[:-1]
    loops = []
    for rad,depth in ((.10,-.97),(.79,-.97),(.92,-.81),(.984,-.52),(1.,-.13),
                      (1.,.24),(.988,.61),(.957,.818),(.891,.937),(.783,.991),
                      (.675,.991),(.547,.952),(.41,.929),(.256,.919),(.13,.923),(.025,.925)):
        row = []
        for a in angles:
            x = (1 if cos(a)>0 else -1)*abs(cos(a))**.408*rad
            y = (1 if sin(a)>0 else -1)*abs(sin(a))**.408*rad
            k = wrinkles*rad*rad
            dx = .011*k*sin(12*a+4*rad)
            dy = .013*k*cos(7*a-8*rad)
            dz = .087*k*(sin(19*a+5*rad)+.52*sin(9*a-7*rad))
            row.append(c+u*ax*(x+dx)+v*ay*(y+dy)+w*az*(depth+dz))
        loops.append(row)
    surface(s,key,loops,True)
    poly(s,key,loops[0],True)
    poly(s,key,loops[-1])
    tube(s,'web' if wrinkles>.3 else 'rub',loops[6],.0028,7,True)

def cockpit_chair(s, seat):
    shift = seat*1.538-.086
    p = Vector((0.,6.044+shift,2.01))
    back = Vector((0.,6.279+shift,2.266))
    up = Vector((0.,.167,.986)).normalized()
    normal = Vector(X).cross(up)
    ori = (X,up,normal)
    # Canted shell, raised red head restraint and the two side rails.
    block(s,'iron',p-Vector(Z)*.074,(.470,.483,.135),.037,.016)
    block(s,'steel',back-normal*.087+up*.086,(.469,.758,.086),.047,.012,ori)
    upholstery(s,'seat',p,(X,Y,Z),(.406,.433,.091),.42)
    upholstery(s,'seat',back,ori,(.417,.403,.135),1.)
    head = back+up*.397
    block(s,'dull',head-normal*.044,(.402,.291,.157),.049,.016,ori,n=5)
    upholstery(s,'carmine',head+.052*normal,ori,(.349,.246,.103),.04)
    for side in SIDES:
        x = .205*side
        rail = back+Vector(X)*x-up*.018
        rod(s,'brass',rail-up*.275,rail+up*.497,.022,18,.003)
        for d in (.185,.418):
            pin(s,'nickel',rail+up*d,up,.027,.036,14,.003)
        pin(s,'steel',rail+up*.125+normal*.023,X,.048,.076,18,.004)
        for dz in (-.068,.068):
            pin(s,'rub',head+Vector(X)*(.137*side)+dz*up+normal*.102,normal,.0057,.006,8)
        # Lap belts and the loose ends descending beside the cushion.
        strap = bezier(p+Vector((side*.221,.075,-.044)),p+Vector((side*.205,.157,.108)),
                       p+Vector((side*.142,.131,.041)),p+Vector((side*.046,.131,.046)),16)
        surface(s,'web',[[v+Vector((0,-.022,0.)),v+Vector((0,.022,0.))] for v in strap],flip=side<0)
        block(s,'alu',strap[-1],(.049,.056,.011),.006,.002,n=3)
        block(s,'joint',strap[-1]+Vector(Z)*.006,(.016,.045,.003),.003,0.,n=3)
        extinguisher = p+Vector((side*.22,-.071,.083))
        block(s,'carmine',extinguisher,(.035,.206,.034),.009,.006)
        for j in range(6):
            block(s,'mark',extinguisher+Vector((0.,-.048+.018*j,.018)),(.015,.007,.003),.001,0.,n=2)
        # Exposed metal carrier behind the high shoulder rest.
        mount = head-normal*.123+Vector(X)*(.177*side)
        block(s,'liner',mount,(.078,.31,.067),.026,.009,ori)
        pin(s,'nickel',mount+up*.118,X,.022,.108,15,.003)
        for y1 in (-.094,.028):
            pin(s,'screw',mount+up*y1+normal*.034,normal,.009,.01,9)
        rod(s,'graphite',mount+up*.115,mount+up*.191+normal*.088,.012,13)
    # Small folded red leg guard at the forward edge of the pan.
    block(s,'carmine',p+Vector((0,-.236,.016)),(.28,.036,.103),.011,.006)
    pin(s,'carmine',p+Vector((0.,-.245,.064)),X,.022,.297,22,.003)
    for j in range(3):
        block(s,'mark',p+Vector((0.,-.255,.035-.013*j)),(.108+.035*j,.001,.0027))

def cockpit_shell(s):
    # Closed floor, bulkheads and the raised centre between the tandem seats.
    block(s,'bay',(0.,6.534,1.807),(.935,3.027,.058),.068,.009)
    for q in (5.079,6.782,7.973):
        points = [(x,q,z) for x,z in ((-.431,1.79),(.431,1.79),(.438,2.339),
                  (.315,2.576),(.217,2.742),(.0,2.803),(-.217,2.742),(-.315,2.576),(-.438,2.339))]
        if q<5.1:
            points = [(x,q,min(2.309,z)) for x,b,z in points[:3]+[points[-1]]]
        extrude(s,'bay',points,(0.,.042,0.))
    for q in (6.914,8.356):
        points = []
        for x in seq(-.532,.532,47):
            target = nav_hood_rear(abs(x))+.021 if q>8. else q
            z = center_height(profile(target),abs(x),1)
            points.append((x,target,z-.011))
        surface(s,'liner',[[(x,y,2.16) for x,y,z in points],points],flip=True)
        tube(s,'seal',[(x,y+.008,z-.003) for x,y,z in points],.013,9)
        tube(s,'steel',[(x,y+.016,z-.058) for x,y,z in points],.009,9)
    for side in SIDES:
        x = side*.422
        block(s,'liner',(x,6.51,2.076),(.069,2.951,.503),.014,.009)
        for q in seq(5.32,7.78,9):
            block(s,'steel',(x*.93,q,2.273),(.038,.039,.142),.006,.003,n=2)
            pin(s,'nickel',(x*.87,q,2.316),X,.009,.019,9)
        for q in (6.632,7.899):
            block(s,'rub',(side*.185,q,2.565),(.168,.063,.185),.019,.008)
            for z in (2.517,2.614):
                pin(s,'nickel',(side*.185,q-.031,z),Y,.012,.017,10)
            rod(s,'brass',(side*.207,q-.035,2.515),(side*.179,q+.005,2.792),.014,12)

def side_console(s,seat,side):
    start = 5.338+1.521*seat
    length = 1.129-.196*seat
    p = Vector((side*.319,start+length*.5,2.107))
    block(s,'liner',p,(.173,length,.233),.032,.009)
    block(s,'iron',p+Vector((0.,0.,.118)),(.151,length-.026,.015),.014,.002,n=3)
    for i in range(10):
        q = start+length*(.05+i*.1)
        c = Vector((side*.319,q,2.235))
        block(s,'dull',c,(.135,length*.091,.009),.005,.002,n=2)
        for sign in SIDES:
            x = side*.319+.057*sign
            pin(s,'screw',(x,q-.024,2.241),Z,.0048,.003,7)
        for j in range(3):
            x = side*.319+.037*(j-1)
            n = (2*i+j+seat)%7
            if n==2:
                pin(s,'steel',(x,q,2.244),Z,.015,.007,14)
                pin(s,'joint',(x,q,2.252),Z,.012,.01,12)
                block(s,'mark',(x,q,2.257),(.002,.014,.002))
            elif n==5:
                block(s,'iron',(x,q,2.245),(.024,.043,.011),.004,.002,n=2)
                for k in range(3):
                    block(s,'faded' if k==2 else 'jade',(x,q-.012+k*.012,2.251),(.017,.006,.002))
            else:
                pin(s,'rub',(x,q,2.245),Z,.008,.011,8)
                rod(s,'alu',(x,q,2.248),(x+.002,q-.007,2.272),.0036,7)
            block(s,'mark',(x,q+.029,2.241),(.017+.003*j,.002,.002))
    if not seat and side>0:
        for i in range(2):
            x = .296+i*.042
            pin(s,'steel',(x,5.711,2.25),X,.096,.034,28,.003)
            rod(s,'steel',(x,5.671,2.32),(x,5.641,2.387),.012,12)
            pin(s,'dull',(x,5.633,2.39),X,.029,.039,17,.003)

def furnishings(root):
    interior,seats = batch(),batch()
    cockpit_shell(interior)
    for seat in (0,1):
        cockpit_chair(seats,seat)
        for side in SIDES:
            side_console(interior,seat,side)
    assemble(interior,'cockpit','Cockpit sidewalls · console runs and levers')
    assemble(seats,'seats','Tandem seats · creased cushions, lap belts, head restraints')

# Assembly: instruments

def panel_frame():
    return (Vector((-1,0,0)),Vector((0,-.155,.988)).normalized(),Vector((0,.988,.155)).normalized())

def panel_pos(seat,u,v,depth=0.):
    across,up,front = panel_frame()
    origin = Vector((0.,6.934 if seat else 5.329,2.536))
    return origin+across*((u-406)*.001122)+up*((205-v)*.001122)+front*depth

def clock_face(s,seat,u,v,size,j):
    across,up,front = panel_frame()
    c = panel_pos(seat,u,v,.005)
    r = .001122*size
    if size>=30:
        block(s,'dull',c,(r*2.22,r*2.18,.014),r*.13,.0014,panel_frame(),3)
        for a in SIDES:
            for b in SIDES:
                pin(s,'screw',c+.009*front+across*(r*.956*a)+up*(r*.936*b),front,.0028,.005,8)
    facets = 40 if size>=30 else 24
    revolve(s,'steel' if j%4==1 else 'rub',c,front,[
        (0.,r),(.009,r),(.013,r*.973),(.0135,r*.922),(.011,r*.889),(.009,r*.88)],facets)
    center = c+.0094*front
    pin(s,'dial',center,front,r*.888,.0015,facets)
    if not seat and j in (0,3):
        for sign in SIDES:
            edge = [center+.0012*front]
            for a in seq(0.,pi,18):
                edge.append(center+.0012*front+.71*r*(cos(a)*across+sin(a)*sign*up))
            poly(s,('sky' if j else 'mark') if sign>0 else ('earth' if j else 'iron'),edge,sign<0)
        for i in range(-3,4):
            p = center+up*i*r*.141+front*.0014
            block(s,'ivory',p,(r*(1.47 if i==0 else (.47-.074*abs(i))),.0014,.0005),orient=panel_frame())
    else:
        theta = -.803+.91*j
        d = cos(theta)*up+sin(theta)*across
        vdir = -sin(theta)*up+cos(theta)*across
        p = center+.0025*front
        poly(s,'amber' if j%5==0 else 'ivory',
            [p-.199*r*d-.06*r*vdir,p+.732*r*d,p-.199*r*d+.06*r*vdir],True)
        pin(s,'nickel',center+.0027*front,front,.081*r,.0019,12)
    count = 36 if size>=22 else 21
    for i in range(count):
        angle = -.846*pi+1.695*pi*i/(count-1)
        n = cos(angle)*up+sin(angle)*across
        tangent = -sin(angle)*up+cos(angle)*across
        a = center+r*(.668 if i%3==0 else .764)*n+.0016*front
        b = center+r*.845*n+.0016*front
        d = r*(.030 if i%3==0 else .015)*tangent
        poly(s,'jade' if i<count-3 else ('faded' if j%2 else 'ivory'),[a+d,a-d,b-d,b+d],True)
    if size>=16:
        if seat or j not in (0,3):
            for k in range(8):
                a = pi*(-.786+k*.224)
                pos = center+front*.0018+.524*r*(up*cos(a)+across*sin(a))
                legend(s,'ivory',str(k),pos,across,up,r*.101,r*.14,False)
        else:
            pin(s,'carmine',center+front*.003+up*r*.815,front,.066*r,.0012,8)
            for sign in SIDES:
                p = center+front*.002+across*r*.512*sign
                block(s,'amber',p,(r*.297,r*.039,.0006),orient=panel_frame())
    if size>=22 and (seat or j not in (0,3)):
        # Individual caption strips under the primary gauges.
        p = center+front*.00199-up*r*.443
        label = ('RPM','ALT','TIME','TEMP','VERT','PRESS')[j%6]
        legend(s,'jade',label,p,across,up,r*.548,r*.099,False)
    for sign in SIDES:
        p = center+front*.0045+sign*across*r*.845-up*r*.826
        pin(s,'screw',p,front,.071*r,.004,8)
    # Single unlit glass surface with the rings visible beneath.
    points = [center+.00412*front+r*.877*(cos(a)*across+sin(a)*up) for a in seq(0.,tau,facets)[:-1]]
    poly(s,'reflect',points)

def panel_box(s,seat,key,u1,v1,u2,v2,thick=.006,r=.002,offset=.0):
    p = panel_pos(seat,.5*(u1+u2),.5*(v1+v2),offset+.5*thick)
    block(s,key,p,((u2-u1)*.001122,(v2-v1)*.001122,thick),r,min(.0015,thick*.23),panel_frame(),2)

def board_rack(s,seat):
    if seat:
        outline = [(48,394),(51,319),(137,251),(229,153),(325,-32),(478,-32),(567,108),(683,261),
                   (755,331),(746,391),(627,435),(617,525),(193,525),(181,427)]
    else:
        outline = [(56,431),(87,307),(204,243),(297,176),(358,62),(459,62),(523,166),
                   (675,247),(749,398),(737,439),(601,439),(580,388),(239,388),(208,438)]
    up = panel_frame()[2]
    extrude(s,'liner' if seat else 'dull',[panel_pos(seat,u,v) for u,v in outline],-.075*up)
    for (x1,z1),(x2,z2) in zip(outline,outline[1:]+outline[:1]):
        rod(s,'rub',panel_pos(seat,x1,z1),panel_pos(seat,x2,z2),.005,8)
    if not seat:
        panel_box(s,0,'joint',353,27,445,136,.009,.009)
        panel_box(s,0,'graphite',362,137,447,229)
        for j in range(6):
            u = 470+j*27
            panel_box(s,0,'rub',u,250,u+18,262,.008,.003)
            panel_box(s,0,'carmine' if j%3 else 'amber',u+3,253,u+15,259,.003,.001,.008)
        for u in (110,160,211,444,682,704):
            for j in range(3):
                v = 325+j*19 if u<216 or u>642 else 246+j*38
                center = panel_pos(0,u,v,.01)
                pin(s,'rub',center,up,.007,.015,12)
                pin(s,'nickel',center+.007*up,up,.004,.011,8)
        for u,v in ((178,289),(339,257),(458,404),(640,251)):
            panel_box(s,0,'rub',u,v,u+34,v+55,.012,.004)
            for j in range(5):
                panel_box(s,0,'mark',u+3,v+6+j*9,u+21+(j%3)*4,v+8+j*9,.001,.0003,.013)
        panel_box(s,0,'rub',636,303,654,393,.016,.004)
        panel_box(s,0,'mark',642,308,648,381,.003,.0007,.016)
        for j in range(9):
            panel_box(s,0,'ivory',637,310+9*j,645,312+9*j,.001,.0002,.019)
        panel_box(s,0,'carmine',643,340,649,353,.004,.001,.017)
    else:
        panel_box(s,1,'iron',276,0,511,147,.034,.008)
        panel_box(s,1,'joint',316,6,461,135,.011,.019,.034)
        panel_box(s,1,'reflect',322,10,455,129,.004,.015,.046)
        panel_box(s,1,'nickel',265,151,529,382,.074,.014)
        panel_box(s,1,'alu',277,161,516,372,.012,.016,.074)
        for j in range(3):
            panel_box(s,1,'bay',292,324+j*12,500,327+j*12,.002,.0009,.087)
        panel_box(s,1,'steel',294,397,500,429,.089,.008)
        panel_box(s,1,'joint',303,402,491,423,.007,.006,.089)
        for j in range(10):
            x = 317+j*14
            panel_box(s,1,'jade' if j==4 else 'steel',x,135,x+11,148,.008,.001,.033)
        for j in range(5):
            p = panel_pos(1,294,20+j*25,.04)
            pin(s,'graphite',p,up,.011,.023,16)
            pin(s,'alu',p+.011*up,up,.008,.003,12)
        for j in range(3):
            panel_box(s,1,'carmine',134+j*35,351,167+j*35,367,.006,.002)
        for j in range(8):
            panel_box(s,1,'joint',202,257+j*11,242,262+j*11,.01,.002)
    for side in SIDES:
        q = 7.04 if seat else 5.41
        block(s,'bay',(side*.128,q,1.927),(.142,.111,.111),.012,.004,n=3)
        block(s,'steel',(side*.128,q+.051,2.003),(.135,.054,.084),.011,.004,n=3)
        for k in SIDES:
            pin(s,'joint',(side*.128+k*.033,q+.08,2.008),Y,.019,.005,14)

def pilot_column(s):
    p = Vector((0.,5.666,1.868))
    revolve(s,'joint',p,Z,[(0.,.058),(.091,.052),(.131,.067),(.178,.06),(.219,.033),
                          (.319,.029),(.329,.033),(.337,.031),(.385,.025)],24,True)
    for j in range(5):
        torus(s,'rub',p+Vector(Z)*(.028+j*.017),Z,.048-j*.002,.010,22,6)
    grip = bezier((0.,5.666,2.224),(.0,5.683,2.341),(.021,5.66,2.372),(.017,5.631,2.419))
    tube(s,'dull',grip,.024,16)
    bead(s,'joint',(.011,5.63,2.415),(.044,.032,.035),20,12)
    for x in (-.005,.021):
        pin(s,'ivory',(x,5.654,2.436),(0.,1.,1.),.009,.009,12,.002)
    pin(s,'carmine',(-.026,5.63,2.411),X,.009,.024,10)
    for k in range(3):
        block(s,'carmine',(-.088,5.39,2.011+k*.061),(.016,.032,.052),.004,.002,n=2)

def instrument_facings(s,seat):
    across,up,front = panel_frame()
    if seat:
        # Blank display behind a projecting frame and the C2 bay cover.
        panel_box(s,1,'iron',322,11,455,128,.0018,.0003,.0498)
        for k in range(7):
            x = 327+k*18
            panel_box(s,1,'jade',x,2,x+12,7,.002,.0004,.045)
        for j in range(6):
            x = 469
            v = 12+j*19
            panel_box(s,1,'steel',x,v,x+17,v+16,.003,.0007,.034)
            panel_box(s,1,'ivory',x+2,v+2,x+15,v+14,.003,.0005,.037)
        for x in (245,403,561):
            panel_box(s,1,'steel',x-68,443,x+68,518,.008,.003)
            panel_box(s,1,'liner',x-62,448,x+62,513,.004,.002,.008)
            for u in SIDES:
                for y in (454,507):
                    nail(s,'nickel',panel_pos(1,x+55*u,y,.0126),front,.0035)
        legend(s,'ink','C2',panel_pos(1,403,481,.0128),across,up,.098,.052)
        panel_box(s,1,'liner',117,372,252,411,.018,.005)
        legend(s,'joint','C2',panel_pos(1,184,392,.019),across,up,.048,.022)
        for u in (269,526):
            rod(s,'alu',panel_pos(1,u,377,.078),panel_pos(1,u,422,.116),.0044,11)
            pin(s,'nickel',panel_pos(1,u,377,.078),across,.006,.022,11)
        rod(s,'nickel',panel_pos(1,269,422,.116),panel_pos(1,526,422,.116),.005,14)
        for u,v in ((224,106),(144,267),(128,343),(589,149),(600,329),(613,382),(668,366)):
            p = panel_pos(seat,u,v,.012)
            pin(s,'rub',p,front,.011,.018,13,.0017)
            rod(s,'nickel',p+front*.011,p+front*.023+up*.005,.0029,9)
            for k in SIDES:
                block(s,'mark',p+.014*k*up,(.014,.002,.0017),orient=panel_frame())
    for i in SIDES:
        c = Vector((i*.343,6.955 if seat else 5.474,2.278))
        path = bezier(c,c+Vector((0.,.112,.041)),c+Vector((0.,.136,.064)),c+Vector((0.,.153,.019)),11)
        tube(s,'nickel',path,.0094,13)
        pin(s,'joint',path[-1],Y,.025,.04,17,.002)
        pin(s,'red',path[-1]+Vector((0.,.024,0.)),Y,.018,.013,19,.003)
    if not seat:
        for u,v,w,h in ((87,362,57,63),(132,295,32,18),(219,321,23,56),(339,263,34,40),(551,371,61,21),(584,333,35,15)):
            p = panel_pos(0,u,v,.0031)
            block(s,'bay',p,(w*.00103,h*.00103,.005),.003,.001,panel_frame(),2)
            for a in SIDES:
                for b in SIDES:
                    nail(s,'screw',p+across*a*w*.000413+up*b*h*.000395+front*.003,front,.0024)
            if w>=54:
                pin(s,'joint',p,front,.01,.009,17)
                pin(s,'steel',p+.007*front,front,.005,.01,10)
            else:
                legend(s,'jade',('L' if u<406 else 'R'),p+front*.003,across,up,.007,.009,False)
        for v in (288,314,348,397):
            for u in (116,136,183,210,543,657,684):
                p = panel_pos(seat,u,v,.0078)
                nail(s,'screw',p,front,.00241)
                if u>600 and v>360:
                    block(s,'mark',p+.004*up,(.009,.0017,.001),orient=panel_frame())
        for u in (487,539,568):
            for v in (292,325,356):
                p = panel_pos(0,u,v,.0087)
                pin(s,'rub',p,front,.004,.008,10)
                pin(s,'red' if v==292 else 'nickel',p+.005*front,front,.0035,.0025,9)
        for k in range(5):
            panel_box(s,0,'ivory',211+9*k,237,217+9*k,242,.003,.001,.008)

def instruments(root):
    s = batch()
    forward = [(401,91,28),(354,118,16),(472,151,17),(402,187,36),
        (478,201,24),(520,211,14),(554,211,14),(335,204,22),(287,215,16),
        (247,264,17),(292,278,16),(403,271,31),(477,261,23),(523,275,13),
        (557,275,12),(610,269,25),(518,307,14),(553,307,14),(603,315,15),
        (485,337,14),(519,337,14),(553,337,14),(603,349,15),(486,367,13),
        (519,368,13),(552,368,13),(261,312,12),(292,311,12),(322,315,12),
        (260,349,13),(291,349,13),(322,351,13),(351,349,13),(290,378,10),
        (320,378,10),(350,378,10),(163,383,14),(165,418,13),(635,420,14),(669,389,11)]
    aft = [(232,134,22),(190,208,21),(236,205,22),(235,246,16),(155,305,17),
           (177,264,15),(554,130,23),(575,207,26),(634,261,21),(634,320,22),
           (693,346,14),(553,292,22)]
    for seat,layout in enumerate((forward,aft)):
        board_rack(s,seat)
        instrument_facings(s,seat)
        for j,data in enumerate(layout):
            clock_face(s,seat,*data,j)
    pilot_column(s)
    assemble(s,'gauges','Analog gauges · raised bezels, navigator scope and control column')

# Assembly: tiger_markings

def cat_outlines():
    # Hand-drawn fin graphic. The amber/ivory tiger faces the nose.
    return [
        ('ink','96,235/Q 107,218 149,206/Q 156,192 181,189/C 271,101 375,137 407,162/Q 427,190 602,215/646,566/C 601,554 559,492 495,453/Q 351,361 318,371/Q 302,374 260,394/Q 190,415 179,361/Q 174,334 224,325/Q 282,311 246,291/Q 222,280 176,285/174,319 150,284/Q 115,280 113,249/Q 98,248 96,235'),
        ('stripe','97,231/Q 126,198 178,205/C 240,213 281,214 319,243/Q 345,277 405,265/585,333 632,375 646,567/Q 504,431 352,370/Q 328,361 273,382/C 236,398 196,410 180,369/Q 180,344 228,327/Q 284,304 249,289/Q 222,280 166,283/Q 165,300 174,315/Q 157,308 152,282/Q 119,281 115,252/Q 95,250 97,231'),
        ('stripe','332,184/Q 400,199 564,241/624,321 643,468 631,471 637,510 627,500 633,513 639,541 614,529 577,484 493,395 344,337 303,251'),
        ('tiger','99,231/Q 112,219 150,208/Q 164,190 182,189/C 220,151 249,133 324,137/C 352,137 382,139 401,159/C 419,183 455,194 602,215/613,271 604,268 614,276 622,321 612,315 624,330 630,369 621,366 626,377 610,366 602,372 530,330 513,333 478,284 451,280 433,285 406,272 382,280 373,272 364,281 354,271 339,280/Q 300,255 268,257/239,244 222,241/Q 207,225 176,227/Q 161,230 116,242'),
        ('ochre','185,189/Q 240,144 259,146/Q 227,160 210,188/234,192 215,201'),
        ('ink','151,207/Q 167,215 186,216/Q 169,217 149,209'),
        ('ink','178,189/Q 212,188 238,195/Q 217,193 173,192'),
        ('ink','199,223/Q 225,247 257,247/Q 289,240 276,224/Q 269,217 246,219/272,204 313,198/Q 318,217 329,222/Q 313,250 336,266/C 351,287 326,287 361,308/Q 373,317 378,357/Q 388,385 400,332/Q 410,355 395,370/396,385 379,375/Q 372,359 366,336/Q 340,282 310,289/321,321/Q 295,260 268,269/Q 239,255 202,236'),
        ('ink','194,221/Q 204,222 217,238/Q 229,249 241,251/231,250 254,258/Q 280,273 295,303/Q 277,279 260,301/Q 268,280 237,253/Q 209,249 205,235'),
        ('ochre','238,228/Q 267,232 280,214/Q 291,220 292,250/Q 280,237 272,236/251,235'),
        ('stripe','189,205/Q 226,205 247,174/Q 262,140 303,157/Q 306,160 309,174/Q 319,212 430,210/502,211/Q 485,223 410,235/Q 389,234 374,246/Q 334,260 314,201/Q 307,211 291,203/Q 267,229 220,211'),
        ('ink','249,174/Q 266,152 289,155/277,159 261,174'),
        ('ink','244,191/249,180 264,176 272,180 270,184 276,191 266,196 254,195'),
        ('ink','196,205/Q 216,206 228,195/Q 232,203 255,200/274,199/Q 244,225 227,213/217,207'),
        ('stripe','202,206/219,204 228,201/Q 224,210 250,216/Q 227,215 223,209'),
        ('eye','233,201/Q 248,206 263,201/Q 251,213 235,212'),
        ('stripe','228,197/Q 231,194 234,201/Q 233,211 229,211/Q 224,205 228,197'),
        ('ink','229,198/Q 235,202 230,209/Q 226,205 229,198'),
        ('ink','304,151/Q 327,144 319,166/C 312,179 331,185 327,197/Q 303,188 309,170/Q 316,159 304,151'),
        ('ink','328,145/Q 342,141 361,166/377,176/Q 343,168 328,145'),
        ('ink','367,146/Q 390,149 394,174/Q 410,199 468,204/Q 415,203 390,185/Q 379,158 367,146'),
        ('ink','344,166/Q 365,173 349,174/Q 340,181 345,198/Q 313,173 344,166'),
        ('ink','349,176/Q 357,179 357,190/Q 363,202 372,199/Q 351,207 349,176'),
        ('ink','379,177/Q 397,190 395,213/382,212/Q 387,195 379,177'),
        ('ink','499,201/Q 555,208 610,251/615,278/Q 577,261 562,246/Q 541,212 499,201'),
        ('ink','480,238/Q 533,246 552,268/Q 584,316 623,321/627,344/Q 571,314 551,284/Q 547,264 480,238'),
        ('ink','433,240/Q 479,258 497,297/Q 515,328 527,336/505,323/Q 513,348 556,380/Q 503,352 492,315/Q 486,289 433,240'),
        ('ink','373,261/Q 393,265 429,284/408,252/Q 431,258 460,324/Q 435,284 411,287/Q 382,281 373,261'),
        ('ink','526,306/Q 542,323 550,328/570,345/Q 583,365 565,311/Q 588,365 598,364/Q 603,390 633,412/635,431 582,368/Q 544,340 526,306'),
        ('ink','564,313/Q 566,320 580,325/Q 576,315 564,313'),
        ('ink','583,358/Q 625,401 605,448/601,430/C 595,472 638,491 636,540/Q 577,502 577,457/Q 575,407 586,389/Q 590,375 583,358'),
        ('ink','609,398/Q 624,413 633,414/640,458 629,440 618,425 624,437'),
        ('ink','482,343/C 505,380 554,387 552,404/Q 550,418 545,421/Q 544,455 574,492/Q 528,456 528,430/537,442/Q 527,392 511,381/Q 482,359 482,343'),
        ('ink','438,326/Q 446,343 455,342/459,357/Q 433,354 465,385/C 481,401 512,397 516,419/Q 512,433 491,431/Q 471,423 431,407/Q 438,398 455,407/Q 495,431 481,413/Q 414,394 438,326'),
        ('ink','365,296/Q 348,266 364,274/387,276 371,277 377,289 362,282 370,304 358,302 352,289'),
        ('ink','333,306/Q 331,321 356,326/360,338/Q 337,324 335,330/Q 334,352 348,365/333,368/Q 319,358 326,343/Q 334,335 333,306'),
        ('ink','565,480/Q 594,494 599,514/Q 614,538 643,541/646,558/Q 607,545 587,515/Q 582,497 565,480'),
        ('ink','153,277/Q 197,259 212,263/Q 249,268 267,295/Q 248,279 225,279/184,279'),
        ('ink','181,344/Q 230,364 273,310/Q 277,332 253,344/Q 220,364 181,354'),
        ('tongue','187,346/Q 199,325 224,327/Q 242,325 247,312/Q 262,284 272,312/Q 253,348 187,346'),
        ('tongue','177,355/Q 173,345 183,347/188,352 182,358'),
        ('stripe','177,325/Q 196,370 255,329/Q 213,366 177,337'),
        ('stripe','245,325/249,329 253,320 256,324 261,316 264,319 266,312 269,319 247,336'),
        ('stripe','208,230/Q 218,232 223,244/Q 217,243 208,230'),
        ('stripe','243,249/Q 265,242 277,252/Q 280,267 271,259/Q 261,256 250,255'),
    ]

def serial_outlines():
    numerals = {
        '1':['0,0 16,0 16,100 0,100'],
        '7':['0,0 68,0 68,16 17,100 0,100 50,16 0,16'],
        '9':['0,16 16,0 52,0 68,16 68,84 52,100 16,100 0,84 0,71 16,71 16,77 22,84 46,84 52,77 52,58 16,58 0,42',
             '16,23 23,16 45,16 52,23 52,42 23,42 16,35'],
        '6':['68,16 52,0 16,0 0,16 0,84 16,100 52,100 68,84 68,58 52,42 16,42 16,23 23,16 45,16 52,23 52,31 68,31',
             '16,58 45,58 52,64 52,77 45,84 23,84 16,77'],
    }
    shapes = []
    for tag,x0 in zip('17976',(0,43,137,231,325)):
        for i,contour in enumerate(numerals[tag]):
            shapes.append(('red' if i==0 else 'skin',[(x0+x,y) for x,y in path_xy(contour)]))
    return shapes

def tiger_markings(root):
    cat = paint_bands([(key,path_xy(path)) for key,path in cat_outlines()],57.)
    serial = paint_bands(serial_outlines(),50.)
    for side in SIDES:
        s = batch()
        for key,pts in cat:
            mapped = [fin_xyz(side,28.281+.002184*(x-96),4.706-.002073*(y-136),1,.00165) for x,y in pts]
            poly(s,key,mapped,side>0)
        for key,pts in serial:
            if key=='skin':
                continue
            mapped = [fin_xyz(side,29.021+side*(x-196.5)*.001534,4.973-y*.00153,1,.00155) for x,y in pts]
            poly(s,key,mapped,True)
        parent = component('port-rudder' if side>0 else 'starboard-rudder')
        assemble(s,'fin-art',which(side)+' · 17976 and roaring tiger',parent=parent)

# Assembly: dorsal_fittings

def filler_aperture(s):
    # The black rectangular recess behind the crew stations sits below
    # the spine, with the reveal following its compound curvature.
    qa,qb = 11.064,12.202
    rim = []
    for side in SIDES:
        q = qa if side<0 else qb
        rim.extend([(x,q) for x in seq(side*.256,-side*.256,26)[:-1]])
        rim.extend([(-side*.256,y) for y in seq(q,qb if side<0 else qa,12)[:-1]])
    rows = []
    for factor,lift in ((1.069,.0018),(1.038,.006),(1.,.004),(.982,-.009),(.979,-.021)):
        row = []
        for x,q in rim:
            row.append(fuselage(x*factor,11.633+factor*(q-11.633),1,lift))
        rows.append(row)
    surface(s,'steel',rows,True)
    p = .968
    shape = [(x*p,11.633+p*(q-11.633),2.797) for x,q in rim]
    surface(s,'joint',[rows[-1],shape],True)
    poly(s,'black',shape)
    for side in SIDES:
        for dx,key in ((.323,'faded'),(.295,'mark')):
            on_skin(s,side,key,[(dx,qa-.053),(dx,qb+.054)],.014)
        for q in seq(qa+.039,qb-.039,8):
            plate_screw(s,side,.271,q,1,.0042,False,.0074)
        for x in (.05,.181):
            plate_screw(s,side,x,qa-.021,1,.006,True,.0077)
        rod(s,'nickel',(side*.225,11.142,2.86),(side*.225,12.047,2.86),.011,12)
        rod(s,'lead',(side*.177,11.516,2.814),(side*.12,11.992,2.953),.019,15)
    p = Vector((0,11.877,2.869))
    axis = Vector((0.,-.205,.979)).normalized()
    pin(s,'panel',p,axis,.174,.091,52,.011)
    torus(s,'nickel',p+axis*.037,axis,.155,.013,53)
    pin(s,'black',p+axis*.044,axis,.129,.009,54)
    torus(s,'steel',p+axis*.048,axis,.095,.012,47)
    pin(s,'iron',p+axis*.047,axis,.08,.009,39)
    for a in seq(0,tau,10)[:-1]:
        pin(s,'screw',p+axis*.049+Vector((cos(a),.979*sin(a),.205*sin(a)))*.127,axis,.007,.01,8)
    # Slight asymmetric metal cover downstream of the opening.
    c = Vector(fuselage(.0,13.93,1,-.008))
    bead(s,'alu',c,(.047,.139,.023),26,13)
    for q in (13.702,14.158):
        plate_screw(s,1,.0,q,1,.0072,True)

def aft_hatch(s):
    # Curved aft corners and shallow surface break on the dorsal cover.
    xs = steps(-.32,.32,37)
    stops = [25.433+sqrt(max(.0,1.-(x/.32)**2))*.165 for x in xs]
    rows = [[fuselage(x,q,1,.0021) for q in seq(24.565,end,14)] for x,end in zip(xs,stops)]
    surface(s,'cover',rows,flip=True)
    outline = [(-.32,24.565),(.32,24.565)]+list(zip(xs[::-1],stops[::-1]))
    on_skin(s,1,'joint',outline,.007,1,.019,.0032,True)
    for side in SIDES:
        for q in seq(24.599,25.424,9):
            plate_screw(s,side,.295,q,1,.0059,False,.0037)
        for x in seq(.017,.265,4):
            plate_screw(s,side,x,24.591,1,.0059,False,.0037)
        for q in (24.826,25.325):
            skin_text(s,side,'red',.432,q,'NO STEP',.245,.035)
        on_skin(s,side,'rub',[(.202,24.60),(.202,25.48)],.0032,1,.061,.0033)
        for q in (25.12,25.209):
            on_skin(s,side,'iron',[(.245,q),(.285,q)],.011,1,.015,.0034)

def dorsal_fittings(root):
    s = batch()
    filler_aperture(s)
    aft_hatch(s)
    assemble(s,'dorsal','Spine · recessed receptacle and curved aft service hatch')

# Assembly: forebody_detail

def forebody_bays(s,side,face):
    for q in (1.622,1.965,2.22,4.221,4.632,5.343,6.397,7.987,8.442,10.962,12.311,14.165,16.311):
        if 4.549<q<8.442 and face>0:
            minimum = .561
        elif face<0 and 8.315<q<10.995:
            minimum = .352
        else:
            minimum = 0.
        w = profile(q)[1]
        width = .0048 if q in (2.22,4.221,6.397,7.987,10.962,16.311) else .00325
        on_skin(s,side,'joint',[(minimum,q),(w-.015,q)],width,face,.021,.00161)
        if q in (4.221,6.397,7.987,10.962,12.311):
            for d in (-.014,.014):
                bolt_row(s,side,minimum+.024,w-.027,q+d,face,ceil((w-minimum)/.056),.0042)
        else:
            bolt_row(s,side,minimum+.024,w-.027,q+.021,face,ceil((w-minimum)/.092),.0049)
    path = []
    for j,q in enumerate(seq(2.38,16.46,258)):
        w = profile(q)[1]
        path.append((w-.074,q))
        if j%2==0:
            plate_screw(s,side,w-.047,q,face,.0052,False,.0022)
    on_skin(s,side,'joint',path,.00335,face,.051,.0018)
    for x,a,b in ((.858,5.33,16.456),(.664,5.33,9.89)):
        on_skin(s,side,'joint',[(x,a),(x,b)],.00335,face,.037,.00184)
        for j,q in enumerate(seq(a+.07,b-.07,round((b-a)/.104))):
            plate_screw(s,side,x+.018,q,face,.0057,j%6==0,.0023)
    path = [(profile(q)[1]-.352,q) for q in seq(3.993,5.33,53)]
    path += [(.858,5.33)]
    on_skin(s,side,'joint',path,.0039,face,.024,.002)
    for j,(a,b) in enumerate(((4.749,5.093),(5.402,6.291),(6.551,7.83),(8.631,9.861),
                             (10.125,10.752),(11.233,12.115),(12.621,13.826),(14.565,15.925))):
        w = profile(.5*(a+b))[1]
        outer = w-.146
        x = outer-(.074 if j<2 else .137)
        for q in seq(a,b,round((b-a)/.152)):
            for dx in (0.,-.024):
                plate_screw(s,side,x+dx,q,face,.0062,j<4,.0026)
        if face<0 or j in (3,5):
            access_cap(s,side,(outer+.893)*.5,.5*(a+b),(outer-.893)*.5,(b-a)*.5,.026,face,'panel' if j%3 else 'cover')
    for x,q,w,h in ((.533,9.325,.178,.37),(.514,13.139,.215,.245),(.231,15.122,.164,.33)):
        if face>0 or q>11.:
            access_cap(s,side,x,q,w,h,.048,face)
    if face<0:
        # Dark flush sighting windows and belly service panels.
        access_cap(s,side,.296,3.811,.167,.208,.039,face,'iron')
        access_cap(s,side,.296,3.811,.126,.165,.028,face,'dial',.00124)
        access_cap(s,side,.322,7.261,.171,.332,.066,face,'iron')
        access_cap(s,side,.322,7.261,.139,.293,.057,face,'dial',.00124)

def belly_plaques(s):
    for q in (2.862,4.03,12.902,14.177):
        for side in SIDES:
            on_skin(s,side,'faded',[(.04,q-.163),(.04,q+.163)],.004,1,.022,.00235)
        on_skin(s,1,'faded',[(-.04,q+.163),(.04,q+.163)],.004,1,.024,.00235)
        on_skin(s,1,'faded',[(-.04,q-.163),(.04,q-.163)],.004,1,.024,.00235)
    for q in (3.57,5.395,6.48,12.792,15.809):
        on_skin(s,1,'joint',[(-.336,q),(.336,q)],.0056,-1)
    for side in SIDES:
        for face in SIDES:
            for a,b in ((16.481,21.42),(22.91,26.138),(26.22,29.833),(29.967,31.31)):
                x = .252 if a>26 else .443
                on_skin(s,side,'joint',[(x,a),(x,b)],.0037,face,.046,.002)
            for q in (18.498,19.698,21.421,22.892,24.438,25.953,27.414,28.918,30.488,31.691,32.357,32.647):
                stop = (.85 if q<=31.26 else tail_width(q)-.024)
                on_skin(s,side,'joint',[(0.,q),(stop,q)],.00425,face,.019,.002)
                bolt_row(s,side,.031,stop-.024,q+.022,face,max(2,round(stop/.087)),.0056)
            if face<0:
                for q in (17.72,20.15,23.73,26.27,27.95):
                    access_cap(s,side,.528,q,.195,.283,.047,-1,'panel')
    for a,b in ((12.243,24.54),(25.616,32.69)):
        on_skin(s,1,'joint',[(0.,a),(0.,b)],.007,1,.024)
    # Thin witness mark at the very top of the forward body.
    for q,text in ((2.862,'CAUTION'),(4.088,'LIFT HERE')):
        skin_text(s,1,'faded',.107,q,text,.231,.029)
        skin_text(s,1,'faded',.147,q,'NO STEP',.195,.021)

def forebody_detail(root):
    panel,strips = batch(),batch()
    for side in SIDES:
        for face in SIDES:
            forebody_bays(panel,side,face)
    belly_plaques(strips)
    assemble(panel,'nose-panels','Forebody · inspection covers, fasteners, expansion lines')
    assemble(strips,'hull-panels','Body · belly panels and spine markings')

# Assembly: cockpit_markings

def canopy_lock(s,side,q):
    x = .639
    p = Vector(fuselage(side*x,q,1,.0013))
    w = Vector(plate_direction(side*x,q,1)).normalized()
    u = w.cross(Vector((side,0.,0.))).normalized()
    v = w.cross(u)
    pin(s,'graphite',p,w,.023,.008,24,.003)
    torus(s,'nickel',p+w*.003,w,.019,.002,23,7)
    block(s,'joint',p+w*.006,(.026,.005,.0018),.001,orient=(u,v,w),n=1)
    for a in SIDES:
        z = x+a*.023
        on_skin(s,side,'faded',[(z,q-.048),(z-.006*a,q-.021),(z-.006*a,q+.033)],.0036)
        pts = [(z-.005*a,q+.029),(z-.005*a,q+.061),(z-.013*a,q+.027)]
        poly(s,'faded',[fuselage(side*x0,y,1,.0027) for x0,y in pts],side*a<0)
    skin_text(s,side,'faded',x-.049,q,'CANOPY LOCK',.189,.014)
    skin_text(s,side,'faded',x+.047,q,'CANOPY UNLOCK',.221,.014)

def warning_triangle(side,x,q,lift):
    v = piece(x,[(0.,0.),(.261,.24),(.431,.75),(.545,1.)])
    x1,a,z0 = hood_profile(0,1.,v)
    offset = z0-center_height(profile(a),x1,1)
    dz = offset*(1.-fade(q,a+.011,6.962))
    return fuselage(side*x,q,1,dz+lift)

def warning_enamel(s,side):
    for x1,x2,w in ((.316,.508,.148),(.333,.482,.122)):
        path = [(x1,6.797-w),(x1,6.797+w),(x2,6.797)]
        rails = strip_rows(path,.0041,.011,True)
        rows = [[warning_triangle(side,x,q,.0029) for x,q in row] for row in rails]
        surface(s,'faded',rows,flip=side<0)
    for x,txt,size in ((.355,'DANGER',.126),(.379,'EJECTION',.115),(.403,'SEAT',.057)):
        for pts in stencil(txt,size,.013,False):
            poly(s,'faded',[warning_triangle(side,x-v,6.797+u*side,.003) for u,v in pts])

def rescue_panel(s,side):
    # Large upper-chine rescue box and the yellow circular access cover.
    q = 5.928
    face = 1
    for x,txt,size,h in ((.948,'RESCUE',.383,.067),(.999,'CANOPY JETTISON',.393,.023)):
        skin_text(s,side,'faded',x,q,txt,size,h)
    for x in (.897,1.029):
        on_skin(s,side,'faded',[(x,q-.29),(x,q+.29)],.0063)
    for d in SIDES:
        on_skin(s,side,'faded',[(.896,q+.29*d),(1.029,q+.29*d)],.0063)
    # Finer text is represented by short dashes where the reference is worn.
    for j in range(2):
        x = 1.066+.032*j
        skin_text(s,side,'red',x,q-.27*side,str(j+1),.017,.019,1,0.,.00246)
        for k in range(4):
            start = q+(-.234+.126*k)*side
            for n in range(5):
                a = start+n*.019*side
                on_skin(s,side,'faded',[(x,a),(x,a+.015*side)],.012 if n%3 else .008)
    q += .214
    x = 1.217
    p = Vector(fuselage(side*x,q,1,.0016))
    normal = Vector(plate_direction(side*x,q,1)).normalized()
    u = normal.cross(Vector((side,0.,0.))).normalized()
    v = normal.cross(u)
    pin(s,'joint',p,normal,.0645,.008,48,.002)
    pin(s,'yellow',p+normal*.003,normal,.061,.0075,48,.002)
    block(s,'joint',p+normal*.008+u*.017,(.047,.007,.0025),.0018,orient=(u,v,normal),n=2)
    for t in seq(0.,tau,10)[:-1]:
        plate_screw(s,side,x+.071*sin(t),q+.071*cos(t),1,.0065,True,.0025)
    for q in (5.561,7.343):
        for i,(text,w) in enumerate((('WARNING',.093),('THIS AIRCRAFT',.189),('CONTAINS EJECTION SEATS',.276))):
            skin_text(s,side,'faded',.71+.016*i,q,text,w,.0115,1,0.,.0026)
    for q in (6.353,7.767):
        canopy_lock(s,side,q)
    warning_enamel(s,side)
    # Offset boarding limits are deliberately asymmetric on this airframe.
    q = 8.501 if side>0 else 6.449
    xmax = 1.152 if side>0 else 1.264
    on_skin(s,side,'faded',[(.553,q),(xmax,q)],.019,1,.014,.00295)
    for x in (.583,xmax-.034):
        plate_screw(s,side,x,q+.041,1,.0075,True)
    for q in (5.447,5.712,6.031,6.337,7.112,7.431,7.781):
        plate_screw(s,side,.562,q,1,.0063,True)

def cockpit_markings(root):
    s = batch()
    for side in SIDES:
        rescue_panel(s,side)
    assemble(s,'rescue','Enamel · canopy arrows, seat warning and rescue hatches')

# Assembly: span_markings

def walk_boundaries(s,side):
    # Upper red walk border turns inboard past the corrugated panels.
    border = [(1.632,18.558),(1.436,20.96),(1.333,22.73),(1.178,26.976),(1.07,28.646)]
    path = [(.79,18.558)]+border+[(3.177,28.646),(3.177,26.692)]
    on_skin(s,side,'red',path,.049,1,.013,.0031)
    for q in (19.624,21.601,23.885,26.09,27.786):
        x = piece(q,[(y,x) for x,y in border])
        skin_text(s,side,'red',x-.11,q,'NO STEP',.421,.052,1,-.036*side,.0029)
    skin_text(s,side,'red',1.329,18.463,'NO STEP',.317,.046,1,pi/2,.0029)
    # Additional short return just outside the shingled jet pipe.
    path = [(5.109,27.205),(5.37,27.205),(5.37,28.978)]
    on_skin(s,side,'red',path,.046,1,.012,.0034)
    skin_text(s,side,'red',5.28,27.917,'NO STEP',.473,.056,1,0.,.0038)
    for q in (27.655,28.435):
        nail(s,'nickel',wing(side*5.296,q,1,.006),Z,.011)
    for x in (1.879,2.539,3.055):
        skin_text(s,side,'faded',x,28.735,'NO STEP',.22,.027,1,side*pi/2,.0031)
    # The corrugated sheets terminate at flush narrow fixing rails.
    for q in (19.69,22.418,24.867,26.916,28.701):
        right = min(3.292,.87+(29.26-q)/.232)
        if q==19.69:
            right = 3.227
        on_skin(s,side,'joint',[(.887,q),(right,q)],.0054,1,.021,.0021)
        for d in (-.018,.018):
            for x in seq(1.503,right,25):
                nail(s,'screw',wing(side*x,q+d,1,.0035),Z,.0049)
        if q!=22.418:
            on_skin(s,side,'joint',[(.887,q),(right,q)],.0044,-1,.037,.0021)
        if 24.8<q<27.:
            for face in SIDES:
                on_skin(s,side,'joint',[(5.162,q),(6.13,q)],.005,face,.019,.0024)
    for face in SIDES:
        for x in (1.09,1.408,3.31):
            for qa,qb in ((18.644,21.37),(22.911,28.553)):
                start = max(inner_lead(x)+.082,qa)
                if start<qb:
                    on_skin(s,side,'joint',[(x,start),(x,qb)],.0038,face,.065,.0023)
                    for q in seq(start,qb,round((qb-start)/.118)):
                        nail(s,'screw',wing(x*side,q,face,.003), (0.,0.,face),.0048)
        for x in (5.267,6.62,7.42):
            for q in seq(outer_lead(x)+.082,outer_hinge(x)-.136,13):
                nail(s,'screw',wing(x*side,q,face,.004), (0.,0.,face),.0051)
            on_skin(s,side,'joint',[(x,outer_lead(x)+.056),(x,outer_hinge(x)-.054)],.0046,face,.023,.0023)
    for q in (21.044,23.584,25.451,27.649):
        access_cap(s,side,.959,q,.072,.174,.023,1,'skin')

def saw_joints(s,side):
    # Interleaved triangular close-outs on the straight leading edges.
    for face in SIDES:
        for outer in (False,True):
            start,end,n = (6.23,8.285,11) if outer else (1.943,3.381,7)
            thrust = .439 if outer else .444
            path = []
            lead = []
            trail = []
            for j,x in enumerate(seq(start,end,n*2)):
                y = outer_lead(x) if outer else inner_lead(x)
                delta = thrust*fade(x,8.41,7.525) if outer else thrust
                q0,q1 = y+.053,y+delta+.053
                lead.append((x,q0))
                trail.append((x,q1))
                path.append((x,q1 if j%2 else q0))
                if j and j<n*2:
                    nail(s,'screw',wing((x-.008)*side,q0+.018,face,.0032),(0.,0.,face),.0046)
            for row in (lead,trail,path):
                on_skin(s,side,'joint',row,.005,face,.016,.0026)
        rail = [(x,outer_lead(x)+.059) for x in seq(5.032,6.181,73)]
        on_skin(s,side,'joint',rail,.0048,face,.017,.0026)
        # Wingtip lens with a small flange and a recessed coloured eye.
        x,q = 8.369,28.861
        p = Vector(wing(x*side,q,face,.0015))
        bead(s,'iron',p,(.071,.119,.016),25,10)
        bead(s,'ruby' if side>0 else 'green',p+Vector((0.,-.014,face*.009)),(.050,.078,.013),27,10)
        for h in SIDES:
            nail(s,'nickel',p+Vector((side*h*.037,.067,face*.012)),(0.,0.,face),.0064)

def elevon_joints(s,side,outer):
    for face in SIDES:
        start,end,n = (5.216,8.032,14) if outer else (.914,3.289,11)
        forward,back,zig = [],[],[]
        for j,x in enumerate(seq(start,end,2*n)):
            a = outer_hinge(x) if outer else inner_hinge(x)
            b = outer_aft(x) if outer else inner_aft(x)
            q = b-.346 if outer else b-.431
            forward.append((x,q))
            back.append((x,b-.043))
            zig.append((x,q if j%2 else b-.043))
            nail(s,'screw',wing(side*x,q-.013,face,.0028),(0.,0.,face),.0048)
            for d in (.083,.124):
                nail(s,'screw',wing(side*x,a+d,face,.0032),(0.,0.,face),.0056)
        for path in (forward,back,zig):
            on_skin(s,side,'joint',path,.0042,face,.022,.0022)
        line = []
        for x in seq(start,end,31):
            q = outer_hinge(x) if outer else inner_hinge(x)
            line.append((x,q+.148))
        on_skin(s,side,'joint',line,.0048,face,.047,.0023)
        for x in seq(start+.167,end-.167,4):
            q = outer_hinge(x) if outer else inner_hinge(x)
            b = outer_aft(x) if outer else inner_aft(x)
            on_skin(s,side,'joint',[(x,q+.156),(x,b-.501)],.0044,face,.019,.0026)

def span_markings(root):
    s = batch()
    for side in SIDES:
        walk_boundaries(s,side)
        saw_joints(s,side)
        for outer in (False,True):
            part = 'outer-elevon' if outer else 'inner-elevon'
            o = next(obj for obj in scene.objects if obj.get('part')==part and obj.location.x*side>0.)
            details = batch()
            elevon_joints(details,side,outer)
            assemble(details,'elevon-seams',o.name+' · rear edge and fasteners',parent=o)
    assemble(s,'walkways','Walk boundaries · access panels and delta close-outs')

# Assembly: surface_finish

def weather_tint(part,x,q,z):
    # Low-frequency fading, longitudinal rub marks and heat tint at the
    # jet pipes. All colours travel with the control surface or hood.
    local = abs(x)
    nacelle = part in ('nacelle','spike','intake','nozzle')
    if nacelle:
        local = atan2(abs(x)-4.258,z-2.006-.037*(q-18.63))*.83
    elif part in ('rudder','fin-root'):
        local = z-.041*q
    d = .042*sin(2.417*q+cos(3.306*x))+.033*sin(7.662*q-4.121*z)
    thread = local+.051*sin(q*.933+3.243*x)+d
    thin = .045*sin(61.63*thread+2.854*sin(z*5.92))
    thin += .031*sin(131.73*local+1.816*sin(q*.42+z*.744))
    wear = .105*sin(7.696*local+1.253*q)*cos(5.09*z+3.027*x)
    wear += .082*cos(16.423*local+.922*q+.473*cos(x*6.512))
    wear += .057*sin(q*6.922-4.111*z)*sin(local*31.05)
    wear += .049*sin(28.773*q+7.697*x+5.96*z)
    wear += .053*cos(1.51*q+1.68*local+3.066*z)
    heat = 0.
    if nacelle:
        wash = fade(q,24.45,29.9)
        heat = wash*(.61+.217*sin(6.24*local)+.26*cos(13.897*q-2.094*local))
        wear += .117*wash*(.3+sin(17.723*local-.799*q))
        if part=='spike':
            wear *= .54
            thin *= .36
            heat = -.14+.06*sin(q*2.2+local)
        if part=='nozzle':
            burn = fade(q,29.76,30.045)
            heat += .26*burn
            wear -= burn*.165
            wear += .091*cos(local*37.3)
    elif 4.7<q<8.55 and z>2.12:
        # Slightly more polished metal along the access sills.
        wear += .103*fade(abs(local-.776),.38,.041)*fade(q,4.7,5.36)*fade(q,8.55,8.05)
    elif local>1.39 and 19.68<q<28.91 and local<3.431:
        wear += .046*cos((local-1.498)*tau/.082)
    pigment = max(.689,1.+wear+thin)
    return (pigment*(1.+.155*heat),pigment*(1.+.038*heat),pigment*(1.-.144*heat))

def surface_finish(root):
    painted = ('chine','spine','tail-cone','inner-wing','outer-wing','inner-elevon',
               'outer-elevon','nacelle','spike','intake','fin-root','rudder','canopy','sills','nozzle')
    keys = ('skin','ridge','hood','chine','iron','panel','cover','band','spike')
    cache = {}
    for o in scene.objects:
        part = o.get('part')
        if part not in painted or o.type!='MESH':
            continue
        me = o.data
        slots = {}
        available = keys+('steel','graphite','bronze','nickel') if part=='nozzle' else keys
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
    # Preserve the exposed-skin vertex weathering and the original metallic tyre pigment.
    # The rear rings have a coarser oxide than the intake spike.
    apply_finishes(root, [
        layer("worn-skin skin", "satin", .397, .617, .419, pitch=2.31),
        layer("worn-chine", "satin", .299, .722, .347, pitch=2.31),
        layer("worn-ridge worn-hood", "satin", .455, .529, .366, pitch=1.93),
        layer("worn-iron iron", "satin", .466, .584, .376),
        layer("worn-panel panel", "satin", .271, .704, .436),
        layer("worn-cover cover", "satin", .379, .657, .343),
        layer("worn-band", "temper", .468, .609, .411, pitch=1.187),
        layer("worn-spike", "satin", .51, .443, .298, pitch=1.326),
        layer("nose nickel alu", "alloy", .895, .366, .387),
        layer("steel graphite screw rub", "alloy", .797, .449, .411),
        layer("worn-graphite worn-steel", "temper", .767, .55, .57, pitch=1.096),
        layer("worn-nickel", "alloy", .862, .419, .484),
        layer("worn-bronze bronze", "temper", .762, .592, .677),
        layer("black joint seal", "trim", .033, .762),
        layer("lead bay liner", "satin", .264, .73, .349),
        layer("film", "trim", .157, .551),
        layer("brass", "alloy", .762, .438, .418),
        layer("glass", "glass", .349, .092, coat=(.726,.055)),
        layer("lamp reflect", "glass", .411, .107, coat=(.669,.073)),
        layer("silver", "rubber", .371, .701, .725, pitch=.271),
        layer("heat-tread", "rubber", .23, .785, .85, pitch=.271),
        layer("flat", "rubber", .017, .826, .636),
        layer("tread", "rubber", .026, .77, .786, colour="323234"),
        layer("chrome", "chrome", .961, .143),
        layer("ivory", "paint", .124, .469, .291, coat=(.293,.217)),
        layer("seat carmine", "weave", .026, .947, .684),
        layer("web", "weave", .042, .871, .607, pitch=.045),
        layer("dull dial", "trim", .115, .583),
        layer("red faded", "satin", .097, .74, .29),
    ])
