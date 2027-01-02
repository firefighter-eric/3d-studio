"""North American P-51D Mustang · Old Crow

Parked exterior based on Old Crow, N451MG, at Lakeland in April 2014.
Reconstructed for visual display. Positions are laid out in metres along
the fuselage reference line, then pitched up once into the tail-down pose.
"""

from math import sin, cos, tan, asin, acos, atan2, sqrt, hypot, pi, tau, radians, degrees, exp, floor, ceil
from mathutils import Vector, Matrix, Quaternion

LENGTH = 9.8298
SPAN = 11.2776
HEIGHT = 4.0767
X = (1, 0, 0)
Y = (0, 1, 0)
Z = (0, 0, 1)
SIDES = (-1, 1)


PITCH = radians(12.8)
CANT = radians(1.75)
S = sin(PITCH)
C = cos(PITCH)
SPINDLE = (.0,.501,.002)
RADIUS = 1.7018
UP = (0.,-S,C)
FLOOR = (0.,C,S)
SHAFT = (0.,cos(CANT),sin(CANT))
ZERO = HEIGHT-RADIUS*cos(PITCH-CANT)+S*SPINDLE[1]-C*SPINDLE[2]-.000801
SHIFT = 4.8423965
DATUM = (0., SHIFT, -ZERO)
HALF = .5*SPAN
STRUT_W = 1.8034
MAIN_Q = 2.84
REAR_Q = 7.772
MAIN_Z = .329
REAR_Z = .147
MAIN_H = (MAIN_Z-ZERO+S*MAIN_Q)/C
REAR_H = (REAR_Z-ZERO+S*REAR_Q)/C

# Fuselage loft, in horizontal presentation coordinates. Each station gives
# the breadth, crown and keel heights, belt height and two shape exponents.
BODY = (
    (.702,.333,.343,-.323,.01,1.,1.),
    (.768,.339,.357,-.351,.012,.921,.969),
    (.909,.351,.411,-.481,.012,.789,.9),
    (1.104,.36,.448,-.593,.016,.698,.841),
    (1.49,.371,.496,-.669,.022,.683,.778),
    (1.973,.383,.527,-.716,.018,.681,.762),
    (2.404,.394,.553,-.747,-.008,.722,.759),
    (2.826,.405,.566,-.765,-.044,.771,.741),
    (3.203,.412,.576,-.769,-.06,.809,.749),
    (3.726,.421,.581,-.758,-.077,.849,.789),
    (4.139,.423,.59,-.735,-.087,.827,.841),
    (4.542,.42,.601,-.704,-.076,.826,.867),
    (4.996,.416,.608,-.681,-.067,.851,.892),
    (5.394,.408,.601,-.655,-.051,.886,.926),
    (5.812,.397,.577,-.623,-.049,.91,.954),
    (6.274,.378,.552,-.591,-.047,.927,.969),
    (6.862,.348,.536,-.538,-.029,.942,.963),
    (7.225,.322,.533,-.502,-.011,.951,.961),
    (7.692,.289,.547,-.458,.019,.946,.958),
    (8.143,.251,.569,-.411,.052,.954,.967),
    (8.561,.218,.594,-.344,.089,.982,.962),
    (8.894,.19,.552,-.266,.115,.984,.967),
    (9.116,.156,.476,-.207,.129,.995,.988),
    (9.198,.134,.412,-.159,.137,1.,1.))
RAIL = ((3.196,.0),(3.224,.106),(3.298,.267),(3.403,.385),
        (3.666,.51),(3.831,.56),(3.926,.555),(4.49,.507),
        (4.987,.452),(5.24,.403),(5.502,.299),(5.68,.167),(5.768,.0))
BOW = 3.889
CROWN_TIP = 5.768
CABIN_OPEN = 3.196
REAR = 9.198
F_ONLY = .702

# Silhouette stations for the dorsal fillet, fin cap and red fabric rudder.
FIN = ((.295,7.03,.058,.126),(.457,6.91,.068,.102),
       (.524,6.841,.072,.093),(.561,7.133,.078,.087),
       (.601,7.51,.086,.081),(.67,8.141,.101,.076),
       (.719,8.315,.105,.072),(.792,8.396,.104,.069),
       (.926,8.471,.096,.062),(1.339,8.612,.077,.046),
       (1.551,8.693,.063,.037),(1.646,8.755,.057,.034),
       (1.71,8.837,.048,.029),(1.734,8.897,.036,.022),
       (1.749,8.968,.012,.009),(1.751,9.058,.003,.002))
RUDDER = ((-.141,9.277,.006),(-.132,9.369,.021),
          (-.105,9.508,.044),(-.038,9.671,.069),
          (.038,9.757,.092),(.119,9.793,.114),(.255,9.807,.121),
          (.373,9.795,.105),(.555,9.763,.081),(.876,9.704,.065),
          (1.185,9.648,.05),(1.551,9.579,.036),(1.648,9.562,.032),
          (1.7,9.54,.026),(1.732,9.471,.018),(1.748,9.282,.006),
          (1.749,9.266,.003))

# Tip return and two tabs on the horizontal tail. The second and third
# columns are the leading and blunted trailing limits in the plan drawing.
STAB_HALF = 2.0081875
STAB = ((.136,7.729,9.114,.069),(.399,7.806,9.087,.068),
        (1.678,8.067,8.951,.0475),(1.826,8.096,8.931,.044),
        (1.887,8.112,8.906,.043),(1.914,8.124,8.866,.042),
        (1.947,8.146,8.785,.039),(1.982,8.187,8.597,.031),
        (2.001,8.245,8.469,.019),(STAB_HALF,8.327,8.343,.0038))
TAIL_H = .312
ELEV_AXIS = 8.609

# The wing has a very full nose radius, a nearly straight run aft of the
# thickest part, and a compact, almost square outer panel with a turned lip.
WING = ((.0,2.489,5.486,.182),(.297,2.562,5.449,.181),
        (.477,2.617,5.426,.177),(.631,2.694,5.371,.173),
        (1.24,2.812,5.242,.165),(1.966,2.911,5.096,.149),
        (2.412,2.956,5.002,.139),(3.416,3.055,4.795,.111),
        (4.945,3.196,4.489,.074),(5.332,3.231,4.421,.063),
        (5.406,3.238,4.406,.061),(5.469,3.251,4.36,.058),
        (5.521,3.277,4.221,.055),(5.579,3.333,4.012,.043),
        (5.612,3.402,3.849,.028),(5.633,3.491,3.689,.016),
        (HALF,3.566,3.582,.0029))
FOIL = ((.0,.0),(.046,.129),(.093,.243),(.173,.396),(.276,.595),
        (.427,.855),(.536,.961),(.633,1.),(.716,.956),(.815,.784),
        (.886,.567),(.939,.335),(.976,.146),(1.,.0))
FSTART = .602
FEND = 3.376
ASTART = 3.424
AEND = 5.402
INBOARD = (.594,1.0512,1.5084,1.9656,2.4228,2.88)
WELL = ((.174,3.285,3.398),(.181,3.199,3.467),(.223,3.078,3.557),
        (.304,3.005,3.634),(.436,2.954,3.675),(.602,2.956,3.698),
        (.796,2.987,3.696),(.951,3.024,3.671),(1.034,3.051,3.612),
        (1.124,3.064,3.511),(1.229,3.071,3.456),(1.872,3.101,3.461),
        (1.952,3.116,3.433),(1.991,3.146,3.375),(1.999,3.191,3.337))

# The chin carburettor intake and the larger ventral scoop are both open
# pieces. The latter flares sideways into the skin aft of the wing root.
SCOOP = ((4.071,.358,-.799,-.928,-1.041),(4.099,.369,-.793,-.93,-1.057),
         (4.262,.385,-.766,-.943,-1.099),(4.449,.395,-.676,-.931,-1.121),
         (4.665,.409,-.564,-.873,-1.129),(4.881,.418,-.458,-.77,-1.12),
         (5.184,.417,-.369,-.716,-1.096),(5.489,.406,-.361,-.667,-1.044),
         (5.885,.384,-.361,-.604,-.946),(6.266,.351,-.361,-.562,-.821),
         (6.647,.318,-.361,-.495,-.68),(6.897,.284,-.361,-.442,-.573),
         (7.028,.234,-.361,-.409,-.477))
PAINT_BANDS = (5.885,6.266,6.647,7.028)
GATE = .722

# Both main legs stay fully down. Separate inner doors and the single
# visible landing lamp have their own illustrative, coupled movement.
DOOR_AXIS = (.156,3.335,-.772)
DOOR_SWING = 101.73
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

def pitched(point):
    x,q,h = point
    return Vector((x,C*q+S*h,C*h-S*q))

def element(part, name, mesh, at=None, parent=None):
    o = bpy.data.objects.new(name, mesh)
    o['part'] = part
    scene.collection.objects.link(o)
    if parent is None:
        parent = root
    o.parent = parent
    if at is not None:
        delta = pitched(at)-Vector(DATUM)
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
    o['axis'] = list(pitched(direction).normalized())
    o['degrees'] = float(angle)
    if travel is not None:
        o['travel'] = list(pitched(travel))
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
    ox, oy, oz = origin
    verts = [(x-ox, C*q+S*h-oy, C*h-S*q-oz) for x,q,h in verts]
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

def enamel(drawings,width,height):
    # Subdivide the long sides of each trapezoid as well, so paint
    # follows curved sheet and fabric rather than cutting across it.
    output = []
    for name,quad in paint_bands(drawings,width):
        if len(quad)!=4 or quad[-1][1]-quad[0][1]<=height:
            output.append((name,quad))
            continue
        a,b,d,c = quad
        n = ceil((c[1]-a[1])/height)
        for j in range(n):
            pts = []
            for r,t,p in ((a,c,j),(b,d,j),(b,d,j+1),(a,c,j+1)):
                pts.append((mix(r[0],t[0],p/n),mix(r[1],t[1],p/n)))
            output.append((name,pts))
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
    surface(s,'shadow',[outside,inset],True)
    poly(s,key,inset)
    if slot:
        d = c+w*(.158*r)
        poly(s,'shadow',[d+r*(x*u+y*v) for x,y in ((-.49,-.087),(.49,-.087),(.49,.087),(-.49,.087))])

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
    surface(s,'clear',rows,True,True)
    poly(s,'clear',rows[0])
    for j in range(3):
        a = j*tau/3.+.23
        pt = p+r*(u*cos(a)+v*sin(a))*.925+r*w*.077
        countersink(s,'steel',pt,w,.044*r,True)

def signpow(a,p):
    return -(-a)**p if a<0. else a**p

def named(k):
    return 'Port' if k>0 else 'Starboard'

def skin_data(q):
    return tuple(loft(q,BODY,i) for i in range(1,7))

def hood_cut(q):
    return (1.-loft(q,RAIL))*pi*.5

def skin_angle(q,h):
    w,top,bottom,mid,above,below = skin_data(q)
    z = (h-mid)/(top-mid) if h>=mid else (mid-h)/(mid-bottom)
    angle = asin(clamp(z)**(1./(above if h>=mid else below)))
    return angle if h>=mid else -angle

def wall(q,a,d=.0,data=None):
    # Half cross-section. Zero angle is the horizontal belt. The negative
    # half is slightly flatter below the forward engine covers.
    if data is None:
        data = skin_data(q)
    w,top,bottom,mid,above,below = data
    height = top-mid if a>=0. else mid-bottom
    n = above if a>=0. else below
    x = w*max(0.,cos(a))**n
    h = mid+height*signpow(sin(a),n)
    t = q-(h-.01)*tan(CANT)*fade(q,1.574,.702)
    return (x+d*cos(a),t,h+d*sin(a))

def side(k,q,h,d=.0):
    # Exterior sheet along constant body heights, used for projected
    # graphics in the long, gently curved region around the cabin.
    w,top,bottom,mid,above,below = skin_data(q)
    r = (h-mid)/(top-mid) if h>=mid else (mid-h)/(mid-bottom)
    p = above if h>=mid else below
    x = w*max(.0,1.-clamp(r)**(2./p))**(.5*p)
    t = q-(h-.01)*tan(CANT)*fade(q,1.574,.702)
    return (k*(x+d),t,h)

def dorsal(q,x,d=.0):
    w,top,bottom,mid,a,b = skin_data(q)
    h = mid+(top-mid)*max(.0,1.-clamp(abs(x)/w)**(2./a))**(.5*a)
    return (x,q,h+d)

def ventral(q,x,d=.0):
    w,top,bottom,mid,a,b = skin_data(q)
    h = mid+(bottom-mid)*max(.0,1.-clamp(abs(x)/w)**(2./b))**(.5*b)
    return (x,q,h-d)

def rim(q,k=1,d=.0):
    x,t,h = wall(q,hood_cut(q),d)
    return (k*x,t,h)

def arch(q):
    return rim(q)[2]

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

def on_skin(k,q,a,d=.0):
    x,t,z = wall(q,a,d)
    return (k*x,t,z)

def body_seam(s,k,key,pts,width=.0038,offset=.0012):
    rows = []
    for a,b in strip_rows(pts,width,.029):
        rows.append([side(k,q,h,offset) for q,h in (a,b)])
    surface(s,key,rows,flip=k<0)

def circular(s,k,key,q,a,b,width=.0034,offset=.0012):
    rows = [[on_skin(k,q+u*width,t,offset) for u in (-.5,.5)]
            for t in seq(a,b,max(2,ceil(abs(b-a)*25)))]
    surface(s,key,rows,flip=k<0)

def cabin_line(q):
    return .373+.074*(q-3.866)

def glare_edge(q):
    return .238-.013*fade(q,1.873,1.009)+.047*fade(q,.951,3.411)+.014*exp(-((q-2.763)/.547)**2)

def shell_normal(k,q,h):
    a = Vector(side(k,q+.0004,h))-Vector(side(k,q-.0004,h))
    b = Vector(side(k,q,h+.0004))-Vector(side(k,q,h-.0004))
    return a.cross(b).normalized()*k

def quarter_turn(s,k,q,h,r=.0104):
    if not skin_data(q)[2]+r<h<skin_data(q)[1]-r:
        return
    axis = shell_normal(k,q,h)
    p = Vector(side(k,q,h))+.00156*axis
    nail(s,'bright',p,axis,r*1.213,13)
    countersink(s,'plug',p+.00066*axis,axis,r,True)

def tangent_plane(k,q,h,d=.0):
    normal = shell_normal(k,q,h)
    u = Vector(Z).cross(normal).normalized()
    v = normal.cross(u)
    p = Vector(side(k,q,h))+d*normal
    return p,u,v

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

def skirt(k,q,v,d=.0):
    # The broad lower metal strip tapers into one polished return at
    # the pointed rear of the canopy. Its front edge runs on the sill.
    x,y,h = rim(q)
    f = fade(q,5.727,5.292)
    h0 = (.104+.009*fade(q,3.974,4.53))*f+.022
    a = hood_cut(q)
    x += cos(a)*(.018-.039*v+.004*sin(v*pi)+d)
    z = h+.009+v*h0+sin(a)*(.005+d)
    return Vector((k*x,q,z))

def bow_half(k,t,d=.0):
    # Nearly flat top edge of the armoured centre pane; the side panes
    # steepen at their shoulders and curve back down to the cockpit rim.
    outline = ((.0,.0,.889),(.21,.107,.887),(.321,.158,.882),
             (.41,.199,.864),(.474,.224,.842),(.603,.261,.784),
             (.735,.287,.706),(.861,.306,.611),(1.,.318,.516))
    x = loft(t,outline)
    z = loft(t,outline,2)
    y = BOW-.052*(1.-t*t)
    b = t*pi*.5
    return Vector((k*(x+d*sin(b)),y,z+d*cos(b)))

def bow(k,t,d=.0):
    p = bow_half(k,t,d)
    a = bow_half(k,1.,d)
    dest = skirt(k,BOW,1.,d)
    return p+(dest-a)*fade(t,.6,1.)

def front_edge(k,t,d=.0):
    q = CABIN_OPEN+.641*t**1.964
    x,y,h = rim(q)
    z = h+.003+.125*t**3
    v = t*pi*.5
    return Vector((k*(x-.015*t**4+d*sin(v)),q,z+d*cos(v)))

def wind_face(k,t,f,d=.0):
    a = front_edge(k,t,d)
    b = bow(k,t,d)
    p = mix(a,b,f)
    rise = .014*sin(pi*f)*fade(t,.263,.58)
    return p+Vector((k*rise,.0,.363*rise))

def hood(k,q,t,d=.0):
    crown = ((3.895,.891),(3.97,.932),(4.073,.958),(4.236,.969),
             (4.413,.959),(4.64,.919),(4.917,.843),(5.251,.757),
             (5.523,.691),(5.708,.64),(5.768,.616))
    v = t*.5*pi
    s = skirt(1,q,1.)
    x = s.x*signpow(sin(v),.908)
    x += .045*sin(pi*t)*fade(q,3.876,4.311)*fade(q,5.696,4.776)
    z = mix(s.z,loft(q,crown),max(.0,cos(v))**.895)
    w = fade(q,3.899,4.136)
    a = bow(k,t)
    p = Vector((k*x,q,z))
    p = p*w+Vector((a.x,q+(a.y-BOW),a.z))*(1.-w)
    return p+Vector((k*d*sin(v),.0,d*cos(v)))

def fine(h):
    return 9.198+.009*h

def rudder_front(h):
    return fine(h)+.01+.019*fade(h,1.2,.242)

def plumage(h):
    return loft(h,RUDDER)

def fin_half(k,q,h,d=.0):
    a = loft(h,FIN)
    x = (q-a)/max(.004,fine(h)-a)
    u = clamp(x/.601)
    radius = loft(h,FIN,2)
    tip = loft(h,FIN,3)
    z = 1.-(1.-u)**1.48
    width = mix(radius,tip,fade(x,.584,1.))
    # Narrow crest ahead of the fin, flaring at the junction with the tail.
    f = fade(a,8.524,7.694)*fade(q,8.974,8.234)
    width *= mix(1.,.231+.391*fade(q,7.404,8.345),f)
    width *= sqrt(z)
    width += .028*fade(h,.51,.311)*fade(q,9.217,8.921)
    return (k*(width+d),q,h)

def rudder_half(k,q,h,d=.0):
    u = clamp((q-rudder_front(h))/(plumage(h)-rudder_front(h)))
    a = loft(h,RUDDER,2)
    w = mix(a,min(a,.0034),u**1.282)
    w *= .912+.088*sqrt(1.-clamp((.033-u)/.033)**2)
    # Gently dished cloth between the horizontal reinforcing tapes.
    groove = sin((h-.366)*pi/.194)**2
    w -= .0018*groove*fade(u,.009,.142)*fade(u,.954,.789)*fade(h,1.701,1.58)
    return (k*(w+d),q,h)

def tail_marks(s,k,key,path,w,fixed,d=.0013):
    rows = [[(fin_half(k,q,h,d) if fixed else rudder_half(k,q,h,d)) for q,h in row] for row in strip_rows(path,w,.013)]
    surface(s,key,rows,flip=k<0)

def tail_number(s,k,static):
    q0 = 9.219
    key = 'letters' if static else 'gold'
    digits = '414450'
    for i,digit in enumerate(digits):
        if (k*(i-2.5)<0)!=static:
            continue
        q = q0+.167*k*(i-2.5)
        h = .738
        forms = {
            '4':'0,5.071 5.6,14 8.179,14 8.179,5.084 9.713,5.084 9.713,3.493 8.179,3.493 8.179,0 6.26,0 6.26,3.493 0,3.493|1.82,5.084 6.26,12.193 6.26,5.084',
            '1':'4.075,0 4.075,13.43 4.693,14 5.902,14 5.902,0',
            '5':'0,2.121 0,3.952 1.975,3.952 1.975,2.776 3.057,1.581 6.258,1.581 7.356,2.785 7.356,5.883 6.251,6.857 0,6.857 0,14 9.11,14 9.11,12.374 1.951,12.374 1.951,8.513 7.502,8.513 9.328,6.673 9.328,2.088 7.365,0 2.172,0',
            '0':'0,2.244 0,11.83 2.21,14 7.383,14 9.507,11.837 9.507,2.211 7.391,0 2.224,0|1.996,2.769 1.996,11.202 3.114,12.414 6.441,12.414 7.581,11.216 7.581,2.783 6.456,1.599 3.117,1.599'
        }
        commands = forms[digit].split('|')
        paintcells = [(j==0,path_xy(cmd)) for j,cmd in enumerate(commands)]
        for visible,cell in enamel(paintcells,1.657,.843):
            if not visible:
                continue
            letter = [((x-4.88)*.00958,(y-7)*.014264) for x,y in cell]
            poly(s,key,[(fin_half(k,q+k*a,h+b,.0026) if static else rudder_half(k,q+k*a,h+b,.0026)) for a,b in letter])

def elev_start(x):
    lip = fade(x,1.521,1.54)*fade(x,1.748,1.73)
    return ELEV_AXIS-.079*lip

def stabilizer(k,x,q,f,d=.0):
    a = loft(x,STAB)
    b = loft(x,STAB,2)
    t = clamp((q-a)/(b-a))
    w = loft(x,STAB,3)
    z = 1.-clamp((.345-t)/.345)**1.694
    thick = w*sqrt(z)*(1.-clamp((t-.345)/.655)**1.315)
    thick += min(.0036,w)*t**5
    return (k*x,q,TAIL_H+f*(thick+d))

def elev_rows(a,b,n):
    return span(a,((.994,round(.571*n)),(1.345,round(.284*n)),(1.52,round(.145*n)),(1.54,7),(1.731,7),(1.75,7),(1.826,5),(1.884,6),(b,9)))

def stab_strip(s,k,f,key,path,width=.0024,d=.0013):
    surface(s,key,[[stabilizer(k,x,q,f,d) for x,q in row]
                   for row in strip_rows(path,width,.025)],flip=k!=f)

def stab_fasteners(s,k,f,path,count,r=.0023,detail=False):
    for x,q in [tuple(mix(u,v,t) for u,v in zip(*path)) for t in seq(.0,1.,count)]:
        p = stabilizer(k,x,q,f,.0015)
        if detail:
            countersink(s,'steel',p,(.0,.0,f),r,True)
        else:
            nail(s,'patch',p,(.0,.0,f),r)

def wrap_band(s,k,key,rows,reverse):
    # Carry the stripe across both faces of the leading edge and
    # onto the elevator. Bake the boundary into the sheet itself.
    for a,b in zip(rows,rows[1:]):
        x = .5*k*(a[0][0]+b[0][0])
        surface(s,'strip' if .994<x<1.345 else key,[a,b],flip=reverse)

def edge_nose(x):
    return loft(x,WING)

def edge_rear(x):
    return loft(x,WING,2)

def wing_section(x):
    return edge_nose(x),edge_rear(x),loft(x,WING,3)

def wing_center(x,t):
    # The dihedral carries through all three panels. Flatten the twist
    # at the cap so the rolled tip does not become a thin vertical wall.
    turn = fade(x,5.358,5.639)
    p = mix(t,.369,turn)
    return -.572+.0901*x-(.105-.0131*x)*p+.0267*(1.-.115*x)*sin(pi*p)

def wing(k,x,q,f,d=.0,section=None):
    if section is None:
        section = wing_section(x)
    a,b,r = section
    t = clamp((q-a)/(b-a))
    w = r*loft(sqrt(t),FOIL)+min(.0038,r)*t**4
    h = wing_center(x,t)+f*w
    # The lower centre sheet closes against the gullied keel immediately
    # ahead and aft of the main bay. There is no closed lower wing behind it.
    if f<0 and x<.367 and q>2.527 and q<4.241:
        strength = fade(x,.367,.17)*fade(q,2.527,2.712)*fade(q,4.241,3.702)
        h = mix(h,ventral(q,x,.004)[2],strength*fade(t,.0,.054))
    return (k*x,q,h+f*d)

def pivot_q(x):
    return 4.756-.12*(x-FSTART) if x<3.4 else 4.42-.133*(x-3.4)

def inside_well(x):
    return (loft(x,WELL),loft(x,WELL,2))

def wing_tone(x,k,f):
    if f>0:
        if k!='edge' and (.571<x<.818 or .964<x<1.314):
            return 'strip'
    elif INBOARD[0]<x<INBOARD[-1]:
        return 'white' if x<INBOARD[1] or INBOARD[2]<x<INBOARD[3] or x>INBOARD[-2] else 'black'
    return k

def chord_samples():
    return span(.0,((.174,6),(.181,4),(.223,6),(.304,6),(.436,6),(.571,6),
                     (.594,2),(.796,7),(.818,2),(.964,5),(1.034,4),(1.0512,2),
                     (1.124,4),(1.229,4),(1.314,3),(1.5084,5),(1.872,11),(1.952,5),
                     (1.9656,2),(1.991,4),(1.999,4)))

def wing_line(s,k,f,key,path,w=.0027,d=.0016):
    rows = []
    for row in strip_rows(path,w,.027):
        rows.append([wing(k,x,q,f,d) for x,q in row])
    surface(s,key,rows,flip=k!=f)

def wing_nails(s,k,f,a,b,n,r=.0022,slot=False,d=.0016):
    for u in seq(.0,1.,n):
        x,q = mix(a[0],b[0],u),mix(a[1],b[1],u)
        p = wing(k,x,q,f,d)
        if slot:
            countersink(s,'spun',p,(.0,.0,f),r,True)
        else:
            nail(s,'patch',p,(.0,.0,f),r)

def flap_mount(k,x,flap):
    q = pivot_q(x)
    lo,hi = wing(1,x,q,-1)[2],wing(1,x,q,1)[2]
    return Vector((k*x,q+.018,mix(lo,hi,.029 if flap else .5)))

def flap_wing(k,x,q,f,flap):
    # Rolled nose at the hinge, flattening onto the aft sheet.
    u = q-pivot_q(x)
    p = wing(k,x,q,f)
    gap = .0051 if flap else .0094
    width = .04 if flap else .025
    s = clamp((u-gap)/width)
    if s>=1.:
        return p
    middle = .5*(p[2]+wing(k,x,q,-f)[2])
    return (k*x,q,mix(middle,p[2],sqrt(1.-(1.-s)**2)))

def us_star():
    # Two-colour stars and bars cut in one drawing plane, before
    # projection. Enamel is divided at the circular boundary.
    cells = []
    cells.append(('insignia',[(-194.,-26.),(194.,-26.),(194.,43.),(-194.,43.)]))
    cells.append(('white',[(-182.,-14.),(182.,-14.),(182.,31.),(-182.,31.)]))
    cells.append(('insignia',[(100*cos(t),100*sin(t)) for t in seq(.0,tau,112)[:-1]]))
    cells.append(('white',[(90.44*cos(a),90.44*sin(a)) if i%2==0 else
        (34.55*cos(a),34.55*sin(a)) for i,a in enumerate(seq(.5*pi,2.5*pi,10)[:-1])]))
    return enamel(cells,9.1,5.6)

def vent_data(q):
    w,h,m,b = [loft(q,SCOOP,j) for j in range(1,5)]
    return w,h,m,b,side(1,q,h,-.0034)[0],fade(q,4.36,4.909)

def scoop(k,q,t,d=.0,data=None):
    w,h,m,b,rootx,join = data if data is not None else vent_data(q)
    a = t*pi
    x = w*max(.0,sin(a))**.665
    z = m+signpow(cos(a),.728)*(h-m if t<.5 else m-b)
    if t<.5:
        # Tuck the shoulders just under the skin while narrowing the
        # upper rim to the gap between the scoop and the wing centre.
        v = 2*t
        x = mix(x,mix(rootx,w,1.-(1.-v)**1.982),join)
        z = mix(z,mix(h,m,v),join)
    side_out = mix(sin(a),1.,join*fade(t,.5,.0))
    return Vector((k*(x+side_out*d),q,z+d*cos(a)))

def gate_end(k,q,t,d=.0):
    # Ground attitude, with a fixed, slightly open lower shutter.
    x,y,z = scoop(k,q,t)
    t0 = clamp((q-6.266)/.693)
    u = clamp((t-GATE)/(1.-GATE))
    w = abs(scoop(k,6.266,GATE).x)
    xt = w*(1.-.079*t0)*cos(u*pi*.5)**.74
    zt = -.819+.042*t0+.047*(1.-u)**2
    return (mix(x,k*xt,t0),q,mix(z,zt,t0)-d)

def duct_band(q):
    if q<PAINT_BANDS[0]:
        return 'alloy' if q<4.516 else 'skin'
    return 'white' if PAINT_BANDS[1]<=q<PAINT_BANDS[2] else 'black'

def axle(k=1,small=False):
    return Vector((.0,REAR_Q,REAR_H) if small else (k*STRUT_W,MAIN_Q,MAIN_H))

def wheelpoint(hub,x,y,z):
    return hub+Vector(X)*x+Vector(FLOOR)*y+Vector(UP)*z

def main_repeat(s,part,name):
    obj = assemble(weld(s),part,name,axle())
    twin = linked(obj,axle(-1),root)
    twin.rotation_euler.z = pi

def rounded_hole(u):
    # A subtly flared kidney-shaped rim aperture, wider at its outer end.
    # The local offset is varied to form the lips of the casting.
    pts = []
    for r,v,r1,r2,a0 in ((.139,.015,.016,.014,.0),(.099,.006,.012,.012,1.),
                          (.099,-.006,.012,.012,2.),(.139,-.015,.016,.014,3.)):
        for t in seq(a0*pi*.5,(a0+1.)*pi*.5,6):
            pts.append((r+(r1+u)*cos(t),v+(r2+u)*sin(t)))
    return pts

def wheel_hole(i,d):
    a = (i+.5)*tau/10.
    return [(r*cos(a)-b*sin(a),r*sin(a)+b*cos(a)) for r,b in rounded_hole(d)]

def casting_x(r):
    return loft(r,((.049,.094),(.064,.083),(.113,.076),(.137,.075),(.166,.083)))

def wheel_surface(s,hub,outer,inner):
    # Perforations pass through the face into a second, recessed inner bowl.
    rings = []
    holes = [inner]
    for j in range(10):
        holes.append(wheel_hole(j,.0018))
        rows = []
        for u,dx in ((.0018,.0),(.00056,-.00058),(.0,-.0021),
                     (.0,-.011),(.0017,-.017),(.004,-.029)):
            row = []
            for y,z in wheel_hole(j,u):
                p = wheelpoint(hub,casting_x(hypot(y,z))+dx,y,z)
                row.append(p)
            rows.append(row)
        surface(s,'rim',rows[:3],True)
        surface(s,'wheel',rows[2:],True)
    for radius,count in ((.055,57),(.068,58),(.081,67),(.163,81)):
        rings.extend([(radius*cos(t),radius*sin(t)) for t in seq(.0,tau,count)[:-1]])
    for i in range(10):
        t = i*pi*.2
        for r in seq(.084,.153,7):
            rings.append((r*cos(t),r*sin(t)))
    points,triangles = constrained(outer,holes,rings)
    layer(s,'wheel',[wheelpoint(hub,casting_x(hypot(y,z)),y,z)
                     for y,z in points],triangles)

def strut_ends(k):
    return Vector((k*1.761,2.927,-1.169)),Vector((k*1.808,3.247,-.401))

def gear_surface(k,u,t,d=.0):
    # Surface stations of the white door, front to aft and top to hem.
    rows = ((.0,1.896,3.117,3.277,-.451,-.469),(.12,1.906,3.038,3.211,-.576,-.608),
            (.263,1.925,2.98,3.193,-.719,-.776),(.641,1.973,2.824,3.17,-1.105,-1.205),
            (.868,1.989,2.754,3.175,-1.34,-1.465),(.947,1.997,2.734,3.184,-1.421,-1.546),
            (1.,2.002,2.688,3.193,-1.479,-1.609))
    x,a,b,z,w = [loft(t,rows,i) for i in range(1,6)]
    s = .009*sin(u*pi)+.0053*u
    return Vector((k*(x+s+d),mix(a,b,u),mix(z,w,u)))

def bay_skin(k,x,q,v):
    # The hard edge is aligned to the actual slot in the lower wing.
    low = wing(k,x,q,-1)[2]
    high = wing(k,x,q,1)[2]-.023
    return (k*x,q,mix(low,high,v))

def door_axis(k):
    x,q,z = DOOR_AXIS
    return Vector((k*x,q,z))

def bay_frame(k,t,v,d=.0):
    # Make a skin edge to fit the actual well first, then hang the panel
    # away from it. Every rib and fastener uses the same inverse rotation.
    x = .186+.804*t+.027*sin(pi*v)*fade(t,.835,1.)
    a,b = inside_well(x)
    forward = .0079+.084*fade(t,.897,1.)+.022*fade(t,.081,.0)
    aft = .0079+.079*fade(t,.895,1.)+.012*fade(t,.081,.0)
    q = mix(a+forward,b-aft,v)
    z = wing(1,x,q,-1)[2]+.0135+d
    return open_door(k,x,q,z)

def open_door(k,x,q,z):
    ax,q0,h = DOOR_AXIS
    g = radians(DOOR_SWING)
    dx = (x-ax)*cos(g)+(z-h)*sin(g)
    dz = (z-h)*cos(g)-(x-ax)*sin(g)
    return Vector((k*(ax+dx),q,h+dz))

def door_knuckle(k):
    return bay_frame(k,.128,.762,.058)

def rocker_axis(k):
    return Vector((k*.462,door_knuckle(k).y-.043,-.591))

def cabin_wall(k,q,z,d=.0):
    # Olive-drab lining turns into the black sill. The offset gradually
    # disappears at the pointed ends of the opening.
    x = side(1,q,z)[0]
    top = arch(q)
    turn = fade(z,top-.152,top)*fade(top,.577,.500)
    return Vector((k*(x-min(.72*x,.015+.024*turn+d)),q,z))

def panel_top(x):
    return loft(abs(x),((.0,.626),(.078,.621),(.141,.596),(.198,.536),(.253,.449),(.309,.367),(.344,.303)))

def cowl_edge(x):
    return Vector((x,3.794,panel_top(x)))

def decal(s,c,u,v,w,h,count=2,key='cream'):
    # Small plates read as typeset lines from normal viewing distance.
    # Individual words too small to verify are intentionally left out.
    a,b = Vector(u).normalized(),Vector(v).normalized()
    n = a.cross(b)
    p = Vector(c)
    block(s,'panel',c,(w+.0035,h+.003,.0021),.0028,.0007,(a,b,n),2)
    for i in range(count):
        ht = h/count
        d = p+n*.00119+b*(h*.5-ht*(i+.45))
        f = .91 if i==0 else (.61 if i==count-1 else .751+.111*cos(i*7.41))
        j = steps(-w*.42,w*(f-.49),11-i%4)
        for m,(left,right) in enumerate(zip(j,j[1:])):
            if m==5 and i>0:
                continue
            r = ht*(.169+.027*((i+m)%3))
            poly(s,key,[d+a*x+b*y for x,y in ((left,-r),(mix(left,right,.87),-r),(mix(left,right,.87),r),(left,r))])

def seat_height(z):
    return 4.610+.188*(z+.09)
# Assembly: airframe_finish
def airframe_finish(root):
    # Aluminium sheet changes polish from panel to panel. The wings on this
    # display ship read as a slightly cooler, satin aluminium lacquer.
    table = [
        ('alloy','Polished aluminium','D7D5CD',.866,.269),
        ('clad','Light Alclad','D4D4CF',.844,.239),
        ('sheet','Satin aluminium','C4C5C2',.817,.326),
        ('cool','Cool polished panel','C0C4C7',.784,.262),
        ('patch','Oxidised sheet','AEAFAC',.695,.367),
        ('skin','Aft fuselage sheet','C6C5C1',.838,.304),
        ('silver','Lacquered wing skin','C8C9C6',.578,.364),
        ('edge','Leading cap','D2D1CA',.669,.329),
        ('bright','Rolled aluminium','E0E0D6',.876,.203),
        ('fabric','Rudder and lift surfaces','B4B5B0',.276,.523),
        ('red','Old Crow · vermilion','B20F27',.113,.237),
        ('darkred','Old Crow · dark crimson','9B0C22',.114,.281),
        ('tip','Spinner cap · enamel','BE1220',.093,.188),
        ('tail','Rudder · red dope','A81624',.057,.463),
        ('gold','Old Crow · chrome yellow','F8C02B',.083,.281),
        ('ochre','Aged yellow squares','E9AF2F',.119,.304),
        ('white','Ivory white markings','F2F0E6',.057,.32),
        ('black','Black band','14171B',.027,.456),
        ('insignia','Deep blue enamel','101D39',.087,.354),
        ('letters','Charcoal codes','151B21',.107,.431),
        ('mat','Anti-glare finish','24282A',.093,.586),
        ('blade','Black propeller lacquer','181C24',.173,.394),
        ('boot','Propeller blade rear face','13161B',.097,.522),
        ('runner','Worn propeller edge','77746C',.761,.386),
        ('cream','Stencils · cream','D5D2C8',.094,.469),
        ('shadow','Joint shadow','272A2D',.082,.664),
        ('pencil','Scribed line','525755',.359,.471),
        ('seam','Fine panel joints','6C7070',.436,.476),
        ('ink','Data plates','353A40',.136,.548),
        ('strip','Grey anti-slip strip','434749',.081,.762),
        ('frit','Glazing channels','222727',.226,.537),
        ('rubber','Tyre tread','17191B',.012,.688),
        ('sidewall','Tyre sidewalls','202328',.026,.61),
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
        ('inner','Deep olive primer','35412A',.173,.612),
        ('green','Wheel bays · chromate green','4E6034',.175,.476),
        ('rib','Bay stiffeners','627240',.203,.453),
        ('cup','Bay backing plates','30432D',.198,.513),
        ('gunmetal','Exhaust recess','4A4641',.691,.39),
        ('patina','Heat-aged alloy','857268',.813,.384),
        ('oxide','Oiled exhaust','63554B',.712,.416),
        ('rust','Copper stain','865342',.619,.432),
        ('char','Soot','1B1918',.167,.762),
        ('panel','Instrument grey','353733',.092,.606),
        ('bakelite','Panel knobs','202322',.103,.482),
        ('dial','Black instrument faces','101415',.121,.32),
        ('mirror','Mirror back','616C79',.918,.114),
        ('olive','Pilot station · olive','495032',.102,.493),
        ('seat','Seat green','555F3C',.118,.526),
        ('hide','Worn saddle leather','684937',.061,.637),
        ('leather','Headrest · oiled hide','553B2B',.05,.526),
        ('canvas','Backrest canvas','696960',.021,.824),
        ('web','Canvas webbing','A8A18C',.011,.771),
        ('stitch','Heavy thread','D0C4A7',.021,.843),
        ('ochrestore','Cabin fittings','BC8A2E',.117,.371),
        ('lamp','Landing lamp reflector','EFECE5',.841,.251)
    ]
    for key,title,rgb,m,r in table:
        paint(key,title,rgb,m,r)
    paint('glass','Acrylic hood','8296A8',.326,.112,.235)
    paint('screen','Armoured panel · neutral tint','789A9B',.297,.131,.319)
    paint('clear','Clear lens','C5CCD2',.184,.154,.291)
    paint('port','Port · red','BF1826',.081,.175,1.,.36)
    paint('starboard','Starboard · green','197361',.143,.181,1.,.37)
    paint('warm','Amber lens','F0AC34',.084,.172,1.,.26)
    paint('frosted','Frosted glass','EBE9E1',.233,.14,1.,.193)

# Assembly: central_skin
def panel_tone(q):
    if q<2.263:
        return 'alloy'
    if q<3.258:
        return 'clad'
    if q<5.179:
        return 'alloy'
    if q<6.946:
        return 'clad'
    return 'skin'

def central_skin(root):
    s = batch()
    # Two rings of the hand-painted checker stripe. Matching angular samples
    # let the light continue smoothly through each change of material.
    qs = seq(F_ONLY,.858,10)+seq(.858,1.016,10)[1:]
    for k in SIDES:
        for j in range(10):
            rows = []
            for q in qs:
                data = skin_data(q)
                row = []
                for a in seq((j-5)*pi/10,(j-4)*pi/10,15):
                    x,t,h = wall(q,a,.0,data)
                    row.append((k*x,t,h))
                rows.append(row)
            for n in range(2):
                factor = 1 if k>0 else 0
                warm = (j+n+factor)%2
                color = 'gold' if warm else 'red'
                if j<2:
                    if n==0:
                        surface(s,color,rows[:3],flip=k>0)
                else:
                    surface(s,color,rows[10*n:10*n+11],flip=k>0)
    # The exposed belly is open at both wheel wells. The canopy opening
    # is cut all the way through to the cabin tub and its separate inner sill.
    bands = [(1.016,2.263,36,0.),(2.263,2.706,12,0.),(2.706,3.196,16,.863),
             (3.196,3.258,6,.863),(3.258,3.732,23,.863),(3.732,3.947,13,.0),
             (3.947,5.179,43,.0),(5.179,5.768,32,.0),(5.768,6.946,38,.0),
             (6.946,7.304,12,.0),(7.304,8.115,28,.618),(8.115,9.198,40,.0)]
    for k in SIDES:
        for start,stop,n,cut in bands:
            below,above = [],[]
            for q in seq(start,stop,n):
                data = skin_data(q)
                limit = hood_cut(q)
                split = skin_angle(q,glare_edge(q))
                row = []
                lower = -pi*.5+cut
                if cut and q<4.:
                    lower = skin_angle(q,wing(1,.384,q,1.)[2]-.0145)
                for a in seq(lower,split,92):
                    x,t,h = wall(q,a,.0,data)
                    row.append((k*x,t,h))
                below.append(row)
                row = []
                for a in seq(split,limit,57):
                    x,t,h = wall(q,a,.0,data)
                    row.append((k*x,t,h))
                above.append(row)
            key = panel_tone(.5*(start+stop))
            surface(s,key,below,flip=k>0)
            surface(s,'mat' if stop<=3.947 else key,above,flip=k>0)
    for q in (F_ONLY,REAR):
        ring = []
        for k in SIDES:
            for a in seq(k*pi*.5,-k*pi*.5,120)[:-1]:
                ring.append(on_skin(k,q,a))
        poly(s,'shadow' if q==F_ONLY else 'silver',ring,q==F_ONLY)
    assemble(weld(s),'fuselage','Alclad shell · gullied keel, two open bays and anti-glare crown')

# Assembly: hamilton
def dome(d,a,relief=.0):
    # Rounded two-colour cap and fuller red band at each blade root.
    u = clamp(d/.687)
    r = .3296*sqrt(max(.0,1.-(1.-u)**1.558))*(.932+.068*ease(u))+relief
    return Vector(SPINDLE)+(d-.501)*Vector(SHAFT)+r*Vector((sin(a),-sin(CANT)*cos(a),cos(CANT)*cos(a)))

def spinner(s):
    for phase in range(4):
        center = phase*.5*pi
        base = center-.25*pi
        def point(q,v,r=.0):
            return dome(q,center+v*pi*.25,r)
        for key,a,b,n in (('tip',.0,.196,30),('gold',.196,.376,19),
                        ('red',.376,.389,3),('red',.643,.684,6)):
            stations = steps(a,b,n) if a==.0 else seq(a,b,n)
            rows = [[point(q,v) for v in seq(-1.,1.,48)] for q in stations]
            surface(s,key,rows)
        # Quarter-panel topology follows the edge of an actual oval cutout.
        perimeter = []
        for x0,y0,x1,y1,n in ((-1.,-1.,1.,-1.,48),(1.,-1.,1.,1.,16),
                        (1.,1.,-1.,1.,48),(-1.,1.,-1.,-1.,16)):
            perimeter.extend([(mix(x0,x1,f),mix(y0,y1,f)) for f in seq(.0,1.,n)[:-1]])
        opening = []
        for u,v in perimeter:
            a = atan2(v,u)
            opening.append((.501+.101*sin(a),.391*cos(a)))
        rows = []
        for f in seq(.0,1.,14):
            row = []
            for (u,v),(b,c) in zip(perimeter,opening):
                row.append(point(mix(.516+.127*v,b,f),mix(u,c,f)))
            rows.append(row)
        surface(s,'red',rows,True)
        edges = [[point(b,c,r) for b,c in opening] for r in (.0,-.004,-.009,-.021)]
        surface(s,'darkred',edges,True)
        tube(s,'darkred',edges[1],.0034,7,True)
        poly(s,'void',edges[-1],True)
        for angle in (-.72,.72):
            pos = point(.593,angle,.0008)
            axis = pos-Vector(SPINDLE)-Vector(SHAFT)*.079
            countersink(s,'red',pos,axis,.0077,True)
        for f in seq(.077,.92,5):
            a = base+f*.5*pi
            p = dome(.669,a,.0007)
            countersink(s,'darkred',p,p-Vector(SPINDLE)-Vector(SHAFT)*.163,.004,True)
    for q,shade,w in ((.194,'darkred',.0014),(.376,'darkred',.0016),(.658,'shadow',.0019)):
        tube(s,shade,[dome(q,a) for a in seq(0,tau,174)[:-1]],w,6,True)
    p = Vector(SPINDLE)
    shift = Vector(SHAFT)
    rod(s,'darkred',p+.165*shift,p+.187*shift,.3285,148,.004)
    rod(s,'shadow',p+.187*shift,p+.192*shift,.321,146,.002)

def paddle(r,t,k=1,d=.0):
    # A changing outline and curved faces make the propeller read as
    # a twisted solid even when it is seen edge-on in the parked pose.
    stations = (
        (.213,.149,.146,.0,36.),(.289,.165,.128,.0,38.),
        (.371,.176,.087,-.005,38.),(.464,.193,.062,-.012,36.),
        (.609,.235,.048,-.019,32.),(.778,.271,.04,-.025,28.),
        (1.009,.268,.036,-.024,23.),(1.216,.246,.03,-.017,20.),
        (1.497,.216,.023,-.009,16.1),(1.596,.208,.019,-.005,14.8),
        (1.66,.185,.016,-.004,14.3),(1.688,.129,.009,-.003,14.),
        (1.699,.054,.006,.0,13.8),(RADIUS,.022,.0038,.0,13.8))
    chord,thickness,sweep,pitch = [loft(r,stations,j) for j in (1,2,3,4)]
    pitch = radians(pitch)
    u = chord*t*.5
    g = max(.0,1.-t*t)
    start = fade(r,.251,.528)
    profile = .5*thickness*sqrt(g)*(1.-.333*start*t)
    camber = .061*start*chord*g
    v = k*(profile+d)+camber
    x = sweep+u*cos(pitch)+v*sin(pitch)
    y = u*sin(pitch)-v*cos(pitch)
    return Vector(SPINDLE)+Vector((x,y*cos(CANT)-r*sin(CANT),y*sin(CANT)+r*cos(CANT)))

def blade_badge(s):
    # A small oval maker's badge and asymmetric ochre maintenance tags.
    for key,a,b,d in (('runner',.229,.079,.00068),('gold',.213,.073,.00081),
                      ('black',.186,.069,.001),('red',.123,.062,.00125)):
        rows = []
        # Thin adjacent bands avoid chords cutting through the curved face.
        for t in seq(-1.565,1.565,17):
            rows.append([paddle(1.026+b*sin(t),a*v*cos(t)-.02,1,d) for v in seq(-1.,1.,9)])
        surface(s,key,rows)
    for j in range(7):
        a = 1.026+.0123*(j-3)
        poly(s,'cream',[paddle(a+w,v-.02,1,.00157)
                   for w,v in ((-.004,-.039),(-.004,.039),(.004,.039),(.004,-.039))])
    for k in SIDES:
        for j in range(5):
            start = .476-.018*j+.051*(k<0)
            for m in range(9):
                if (3*j+5*m)%11==1 or m>8-j//2:
                    continue
                a = start+.0161*m+.026
                v = -.378+.152*j
                key = 'gold' if (m+j)%3 else 'ochre'
                poly(s,key,[paddle(a+dr,v+dx,k,.00093) for dx,dr in
                    ((-.048,-.005),(.048,-.005),(.048,.005),(-.048,.005))],k<0)

def blades(g):
    s = batch()
    rs = span(.213,((.331,11),(.549,14),(1.012,19),(1.596,28),(1.66,9),(1.688,6),(1.699,6),(RADIUS,3)))
    v = steps(-1.,1.,27)
    for k in SIDES:
        rows = [[paddle(r,t,k) for t in v] for r in rs]
        j = rs.index(1.596)
        surface(s,'blade' if k>0 else 'boot',rows[:j+1],flip=k<0)
        surface(s,'gold',rows[j:],flip=k<0)
        for i in (0,-1):
            if k>0:
                ring = rows[i]+[paddle(rs[i],t,-1) for t in v[-2:0:-1]]
                poly(s,'blade' if i==0 else 'gold',ring,i==0)
        # Distinct wear down the leading and trailing edges.
        for j in (-1,1):
            row = [[paddle(r,t*j,k,.00054) for t in (.986,.999)]
                   for r in rs if .389<=r<=1.684]
            surface(s,'runner' if j<0 else 'ink',row,flip=(j!=k))
    blade_badge(s)
    master = assemble(weld(s),'prop-blade','Paddle 1 · curved faces and yellow tip',SPINDLE,g)
    for j in range(1,4):
        copy = linked(master,SPINDLE,g)
        copy.name = 'Paddle '+str(j+1)+' · curved faces and yellow tip'
        copy.rotation_mode = 'QUATERNION'
        copy.rotation_quaternion = Quaternion(pitched(SHAFT),j*pi*.5)

def hamilton(root):
    g = joint(group('propeller','Four-blade assembly',SPINDLE),'propeller',SHAFT,-148.)
    s = batch()
    spinner(s)
    assemble(weld(s),'spinner','Red and yellow cap · four scalloped apertures',SPINDLE,g)
    blades(g)

# Assembly: windshield
def windshield(root):
    s,g,c = batch(),batch(),batch()
    grid = seq(.0,.335,23)+seq(.335,1.,49)[1:]
    for k in SIDES:
        # Central panel and two side panes meet against individual rails.
        rows = []
        for f in seq(.0,1.,29):
            rows.append([wind_face(k,t,f) for t in grid])
        surface(c,'screen',[row[:24] for row in rows],flip=k<0)
        surface(g,'glass',[row[23:] for row in rows],flip=k<0)
        for k0 in (.327,.343):
            tube(s,'mat',[wind_face(k,k0,f,-.002) for f in seq(.0,1.,31)],.006,9)
        tube(s,'frit',[wind_face(k,.335,f,-.009) for f in seq(.0,1.,31)],.013,11)
        rows = []
        for t in grid[1:]:
            outer = front_edge(k,t)
            inner = Vector(rim(outer.y,k,-.003))
            rows.append([inner,outer])
        surface(s,'mat',rows,flip=k>0)
        rail = [front_edge(k,t) for t in grid]
        tube(s,'mat',rail,.012,10)
        tube(s,'frit',[Vector(rim(p.y,k,.0012)) for p in rail],.0048,9)
        tube(s,'shadow',[p+Vector((.0,.011,-.002)) for p in rail],.0061,8)
        for i in (21,34,45,55,61,66,70):
            p = rail[i]
            a = pi*.5*grid[i]
            v = Vector((k*sin(a),-.316,cos(a))).normalized()
            countersink(s,'spun',p+v*.0122,v,.0036,True)
        # Back of the fixed bow and the side shoe under the glass.
        tube(s,'mat',[bow(k,t) for t in grid],.013,11)
        tube(s,'panel',[bow(k,t,-.021) for t in grid],.015,11)
        lower = []
        for f in seq(.0,1.,16):
            p = wind_face(k,1.,f)
            q = p.y
            lower.append([Vector(rim(q,k,-.002)),p])
        surface(s,'mat',lower,flip=k>0)
        # Lap the shoe inside the curved sill so a view from the cabin
        # cannot see through the narrow joint between the frame and skin.
        surface(s,'panel',[[rim(p.y,k,-.024),p-Vector((k*.002,0.,.0))] for a,p in lower],flip=k<0)
        p = lower[0][1]
        tube(s,'frit',[lower[0][0],p],.0068,10)
        tube(s,'mat',lower[-1],.011,9)
        tube(s,'shadow',[r[-1] for r in lower],.008,8)
        tube(s,'bright',[bow(k,t,.0087)+Vector((.0,.008,.0)) for t in grid],.0041,8)
        for i in (7,19,36,54,66):
            p = bow(k,grid[i],-.019)+Vector((.0,.015,.0))
            countersink(s,'steel',p,Y,.004,True)
    assemble(weld(c),'windshield','Armoured central windshield')
    assemble(weld(g),'side-glass','Triangular windscreen side panes')
    assemble(s,'windshield-rim','Windscreen · matte frame, gaskets and shoe')

# Assembly: sliding_hood
def sliding_hood(root):
    start = BOW+.031
    mount = joint(group('hood','Sliding canopy · rail datum',(.0,start,.417)),
                  'canopy',X,-1.52,(.0,.639,.079))
    g,s = batch(),batch()
    grid = seq(.0,1.,56)
    stations = span(start,((4.207,22),(4.905,22),(5.52,25),(5.72,19),(CROWN_TIP,9)))
    for k in SIDES:
        rows = [[hood(k,q,t) for t in grid] for q in stations]
        surface(g,'glass',rows,flip=k<0)
        tube(s,'frit',rows[0],.011,10)
        tube(s,'bright',[hood(k,start+.006,t,.006) for t in grid],.0072,10)
        tube(s,'frit',[hood(k,start+.002,t,-.015) for t in grid],.012,10)
        tube(s,'alloy',rows[-1],.0038,8)
        tube(s,'frit',[row[-1] for row in rows],.0067,9)
        rail = [[skirt(k,q,v) for v in seq(.0,1.,13)] for q in stations]
        surface(s,'clad',rail,flip=k>0)
        back = [[skirt(k,q,v,-.006) for v in seq(.0,1.,13)] for q in stations]
        surface(s,'sheet',back,flip=k<0)
        for j in (0,-1):
            surface(s,'bright',[rail[j],back[j]],flip=(j==0)==(k<0))
            surface(s,'clad',[[a[j],b[j]] for a,b in zip(rail,back)],flip=(j==0)==(k>0))
        # Rolled lower edge and the internal reinforced track.
        tube(s,'bright',[row[0] for row in rail],.0035,7)
        tube(s,'frit',[skirt(k,q,.081,-.007) for q in stations],.0034,8)
        tube(s,'cool',[skirt(k,q,.824,-.008) for q in stations[:-5]],.0042,8)
        for v in (.15,.871):
            for q in seq(3.941,5.606,30):
                a = hood_cut(q)
                p = skirt(k,q,v,.0012)
                countersink(s,'alloy',p,(k*cos(a),.0,sin(a)),.0026)
        for q in seq(3.948,5.473,17):
            a = hood_cut(q)
            p = skirt(k,q,.714,-.007)
            countersink(s,'spun',p,(-k*cos(a),.0,-sin(a)),.0037,True)
        tube(s,'shadow',[skirt(k,q,.559,.0014) for q in seq(4.041,4.18,8)],.0041,7)
        tube(s,'bright',[skirt(k,q,.564,.004) for q in seq(4.042,4.136,8)],.0031,7)
        tube(s,'red',[skirt(k,q,.56,.0028) for q in seq(4.142,4.176,6)],.0033,7)
    assemble(weld(g),'bubble','Blown acrylic · one continuous bubble',(.0,start,.417),mount)
    assemble(s,'hood-frame','Sliding hood, polished trim and guides',(.0,start,.417),mount)
# Assembly: sill
def sill(root):
    s = batch()
    for k in SIDES:
        # Two flanges turn into the sidewall instead of ending at the cut.
        # The black face of the guide keeps the polished hood clear of the rim.
        rimrow = span(3.2,((3.605,30),(3.849,19),(4.613,28),(5.48,32),(5.768,26)))
        rows = []
        for q in rimrow:
            x,y,z = rim(q)
            ht = fade(q,3.288,3.919)*fade(q,5.747,5.357)
            width = (.011+.032*ht)*min(1.,x/.032)
            rows.append([(k*x,q,z-.002),(k*(x-.002),q,z+.003),
                         (k*(x-width),q,z+.002),(k*(x-width),q,z-.033)])
        surface(s,'inner',rows,flip=k>0)
        a = seq(3.833,5.46,61)
        tube(s,'frit',[Vector(rim(q,k))+Vector((k*.001,.0,.0011)) for q in a],.0058,11)
        tube(s,'spun',[Vector(rim(q,k))+Vector((-k*.012,.0,.003)) for q in a],.004,8)
        tube(s,'rubber',[Vector(rim(q,k))+Vector((-k*.025,.0,.0012)) for q in a[:-8]],.0046,8)
        for q in seq(3.945,5.259,17):
            p = Vector(rim(q,k))+Vector((-k*.034,.0,.0039))
            countersink(s,'steel',p,Z,.0039,True)
        # Rear guide recessed in the crown skin.
        qs = seq(5.768,6.453,33)
        surface(s,'shadow',[[dorsal(q,k*x,.0016) for x in (.0,.012)] for q in qs],flip=k<0)
        tube(s,'alloy',[dorsal(q,k*.0125,.001) for q in qs],.0035,8)
        for q,key,r in ((5.569,'red',.059),(5.759,'insignia',.042)):
            z = .473
            ring = seq(.0,tau,30)[:-1]
            for tint,rr,d in (('spun',r+.0045,.0024),(key,r,.004)):
                n = [side(k,q+rr*cos(t),z+rr*sin(t),d) for t in ring]
                inn = [side(k,q+rr*.483*cos(t),z+rr*.483*sin(t),d) for t in ring]
                surface(s,tint,[n,inn],True,flip=k<0)
                poly(s,tint,inn,k<0)
    assemble(weld(s),'hood-rails','Cockpit sill · paired tracks and rear guide')
# Assembly: fin
def fin(root):
    s,t = batch(),batch()
    levels = span(.295,((.46,6),(.524,9),(.67,26),(.789,15),(1.551,38),
                        (1.648,11),(1.71,9),(1.734,7),(1.749,6),(1.751,4)))
    grid = steps(.0,1.,55)
    for k in SIDES:
        rows = [[fin_half(k,mix(loft(h,FIN),fine(h),u),h) for u in grid]
                for h in levels]
        surface(s,'silver',rows[:-14],flip=k<0)
        surface(s,'edge',rows[-15:],flip=k<0)
        for j in (0,-1):
            surface(t,'silver',[[p,(.0,p[1],p[2])] for p in rows[j]],flip=(j==0)==(k>0))
        surface(t,'shadow',[[row[-1],(.0,row[-1][1],row[-1][2])] for row in rows],flip=k<0)
        tail_number(t,k,True)
        for h in (.647,1.155,1.604):
            leading = loft(h,FIN)+.004
            tail_marks(t,k,'seam',[(leading,h),(fine(h),h)],.0021,True)
            for q in seq(leading+.023,fine(h)-.013,max(4,round((fine(h)-leading)/.043))):
                nail(t,'patch',fin_half(k,q,h+.01,.0016),(k,.0,.0),.0022)
        for q in (8.816,9.051):
            top = 1.663 if q>8.9 else 1.605
            tail_marks(t,k,'seam',[(q,.862),(q,top)],.0022,True)
            for h in seq(.886,top-.024,23):
                nail(t,'patch',fin_half(k,q-.012,h,.0015),(k,.0,.0),.002)
        for q in (8.43,8.67):
            for h in seq(.537,.608,4):
                nail(t,'seam',fin_half(k,q,h,.0013),(k,.0,.0),.0028)
        # Dark rectangular access recess, rolled top edge and its cover.
        for q,key,e in ((9.106,'shadow',.007),(9.119,'sheet',.0)):
            surface(t,key,[[fin_half(k,u,h,.0016+(.001 if not e else .0))
                            for u in seq(q,fine(h)-.004,9)] for h in seq(1.46-e,1.588+e,11)],flip=k<0)
        for h in (1.473,1.576):
            for q in (9.129,9.191):
                countersink(t,'spun',fin_half(k,q,h,.004),(k,.0,.0),.0046,True)
        panel = [(8.797+.051*cos(a),.949+.041*sin(a)) for a in seq(.0,tau,30)]
        tail_marks(t,k,'pencil',panel,.0021,True)
        for q in (8.775,8.819):
            countersink(t,'steel',fin_half(k,q,.949,.002),(k,.0,.0),.0035,True)
        for q,h,b in ((8.752,1.131,.073),(8.833,1.131,.051),(8.829,1.111,.052)):
            for y in seq(q-.5*b,q+.5*b,7):
                tail_marks(t,k,'ink',[(y,h-.004),(y,h+.004)],.0037,True)
    for h in (.076,.523,1.12,1.525):
        rr = .015*fade(h,1.322,.194)+.0068
        pin(t,'steel',(.0,fine(h)-.0013,h),Z,rr,.062,32,.0013)
        for u in (-1,1):
            pin(t,'plug',(.0,fine(h)-.0013,h+.024*u),Z,rr+.0018,.01,25,.0011)
    for k in SIDES:
        hidden = []
        for h in seq(-.132,1.706,71):
            w = .014+.022*fade(h,1.187,.272)
            q = fine(h) if h>.459 else 9.198
            hidden.append([(k*w,q-.001,h),(k*w,rudder_front(h)-.0099,h)])
        surface(t,'shadow',hidden,flip=k<0)
    assemble(weld(s),'fin','Fin · rounded cap and dorsal fillet')
    assemble(weld(t),'fin-trim','Fin · cover, hinges and forward portion of serial')
# Assembly: red_rudder
def red_rudder(root):
    s,t = batch(),batch()
    levels = span(-.141,((-.132,4),(-.105,5),(-.038,7),(.038,7),(.119,7),(.366,15),
                         (1.53,72),(1.648,9),(1.7,7),(1.732,7),(1.748,5),(1.749,3)))
    for k in SIDES:
        rows = [[rudder_half(k,mix(rudder_front(h),plumage(h),u),h)
                 for u in steps(.0,1.,44)] for h in levels]
        surface(s,'tail',rows,flip=k<0)
        for j in (0,-1):
            surface(t,'tail',[[p,(.0,p[1],p[2])] for p in rows[j]],flip=(j==0)==(k>0))
            surface(t,'tail',[[row[j],(.0,row[j][1],row[j][2])] for row in rows],flip=(j==0)==(k<0))
        for h in [.172+i*.194 for i in range(8)]:
            start = rudder_front(h)+.009
            stop = plumage(h)-(.109 if .825<h<1.486 else .002)
            tail_marks(t,k,'darkred',[(start,h),(stop,h)],.0093,False)
            for q in seq(start+.014,stop-.015,12):
                nail(t,'darkred',rudder_half(k,q,h,.002),(k,.0,.0),.0029)
        tail_marks(t,k,'darkred',[(rudder_front(h)+.023,h)
                                   for h in seq(-.107,1.734,31)],.012,False)
        trim = [(plumage(.874),.874),(plumage(.874)-.093,.874),
                (plumage(1.452)-.093,1.452),(plumage(1.452),1.452)]
        tail_marks(t,k,'shadow',trim,.004,False,.0027)
        for h in (.926,1.194,1.401):
            a = plumage(h)-.097
            tube(t,'patina',[rudder_half(k,plumage(v)-.094,v,.0041) for v in seq(h-.031,h+.031,8)],.004,9)
            for q in (a-.012,a+.018):
                countersink(t,'darkred',rudder_half(k,q,h,.0029),(k,.0,.0),.0034,True)
        tail_number(t,k,False)
        for h in (.387,1.199,1.479):
            q = plumage(h)-.073
            tail_marks(t,k,'ochre',[(q,h),(q+.051,h)],.0042,False,.0027)
            for i in range(6):
                tail_marks(t,k,'ochre',[(q+.009*i,h-.01),(q+.009*i+.004,h-.01)],.0033,False,.0026)
    at = (.0,plumage(.203)-.022,.203)
    pin(t,'darkred',at,Y,.023,.061,31,.011)
    pin(t,'bright',(.0,9.813,.203),Y,.016,.013,32,.0026)
    bead(t,'frosted',(.0,9.818,.203),(.013,.0118,.013),34,14)
    pivot = (.0,9.242,.0)
    mover = joint(assemble(weld(s),'rudder','Red fabric rudder · hinge',pivot),'rudder',(.0,.009,1.),11.8)
    assemble(t,'rudder-trim','Rib tapes, trim outline, rear lamp and aft serial',pivot,mover)
# Assembly: stabilizer_surfaces
def stabilizer_surfaces(root):
    s,t = batch(),batch()
    for k in SIDES:
        xs = elev_rows(.144,1.956,44)
        xs += span(1.956,((1.982,6),(2.001,7),(STAB_HALF,9)))[1:]
        for f in SIDES:
            rows = []
            for x in xs:
                a = loft(x,STAB)
                b = min(loft(x,STAB,2),elev_start(x)-.006)
                rows.append([stabilizer(k,x,mix(a,b,u),f) for u in steps(.0,1.,44)])
            wrap_band(s,k,'edge',[r[:11] for r in rows],k==f)
            wrap_band(s,k,'silver',[r[10:] for r in rows],k==f)
            surface(t,'spun',[[r[-1],(r[-1][0],r[-1][1],TAIL_H)] for r in rows],flip=k!=f)
            surface(t,'edge',[[p,(p[0],p[1],TAIL_H)] for p in rows[-1]],flip=k==f)
            for q in (8.211,8.477):
                stab_strip(t,k,f,'seam',[(.317,q),(1.936,q)])
                stab_fasteners(t,k,f,((.337,q+.011),(1.897,q+.011)),37)
            for x in (.411,.953,1.452,1.841):
                start,stop = loft(x,STAB)+.011,elev_start(x)-.012
                stab_strip(t,k,f,'seam',[(x,start),(x,stop)])
                stab_fasteners(t,k,f,((x+.011,start+.042),(x+.011,stop-.011)),16)
            for x in (.621,1.38):
                panel = [(x+.047*cos(a),8.329+.047*sin(a)) for a in seq(.0,tau,28)]
                stab_strip(t,k,f,'pencil',panel)
                for p in panel[::7][:-1]:
                    countersink(t,'spun',stabilizer(k,p[0],p[1],f,.0019),(.0,.0,f),.0032,True)
        # Root fairings derived from the actual intersection of the tail
        # skin and the body. Rolled sheet follows both upper and lower sides.
        for f in SIDES:
            rows = []
            for q in span(7.629,((7.761,22),(7.854,16),(8.537,32),(8.588,6))):
                step = fade(q,7.629,7.832)
                x0 = side(1,q,TAIL_H)[0]
                x1 = x0+.163*step*fade(q,8.596,8.306)
                # The outer return just touches the skin. Ease the front
                # edge out of the fuselage to avoid a lip in grazing light.
                z1 = stabilizer(k,x1,q,f)[2]
                radius = (.04+.028*fade(q,8.343,7.771))*step*fade(q,8.592,8.378)
                s0 = side(k,q,z1+f*radius,-.0028)
                start = Vector(s0)
                x2 = min(side(1,q,z1)[0],x1-.028)
                end = Vector((k*x1,q,z1-f*.0028))
                c1 = mix(start,Vector((k*x2,q,z1)),.711)+Vector((k*.002,.0,.0))
                c2 = Vector((k*mix(x2,x1,.523),q,z1+f*.001))
                rows.append(bezier(start,c1,c2,end,13))
            surface(s,'skin',rows,flip=k!=f)
            tube(t,'seam',[r[0]+Vector((k*.0032,.0,.0)) for r in rows[4:-5]],.0018,7)
            for r in rows[3:-3:3]:
                p = r[2]+Vector((k*.002,.0,.0))
                countersink(t,'steel',p,(k,.0,f*.418),.0035,True)
    assemble(weld(s),'tailplane','Horizontal tail · fillets and formed tips')
    assemble(weld(t),'tailplane-trim','Horizontal tail · panels, joints and fasteners')
# Assembly: elevators
def elevators(root):
    for k in SIDES:
        s = batch()
        for f in SIDES:
            rows = []
            xs = elev_rows(.222,1.956,43)
            for x in xs:
                a,b = elev_start(x)+.005,loft(x,STAB,2)
                row = []
                for u in steps(.0,1.,24):
                    q = mix(a,b,u)
                    z = x-.04*u*fade(x,.619,.22)
                    g = .006*fade(u,.068,.0)
                    row.append(stabilizer(k,z,q,f,-g))
                rows.append(row)
            wrap_band(s,k,'silver',rows,k==f)
            for j in (0,-1):
                surface(s,'cool',[[r[j],(r[j][0],r[j][1],TAIL_H)] for r in rows],flip=(j==0)==(k==f))
                surface(s,'cool',[[p,(p[0],p[1],TAIL_H)] for p in rows[j]],flip=(j==0)==(k!=f))
            for x in (.277,.474,.678,.889,1.088,1.297,1.487,1.57,1.712,1.816):
                a = elev_start(x)+.024
                b = loft(x,STAB,2)-(.091 if .37<x<1.21 else .009)
                stab_strip(s,k,f,'cool' if x<.994 or x>1.345 else 'pencil',[(x,a),(x,b)],.0058)
                stab_fasteners(s,k,f,((x,a+.013),(x,b-.009)),7)
            tab = [(.409,9.081),(.409,8.998),(1.202,8.915),(1.202,8.99)]
            stab_strip(s,k,f,'pencil',tab,.004)
            for x in (.466,.797,1.151):
                q = loft(x,STAB,2)-.087
                rod(s,'steel',stabilizer(k,x-.026,q+.002,f,.0013),
                    stabilizer(k,x+.026,q-.003,f,.0013),.0039,12,.0008)
                for dx in (-.016,.016):
                    countersink(s,'spun',stabilizer(k,x+dx,q+.011,f,.0022),(.0,.0,f),.0035,True)
        for x in (.444,1.299,1.816):
            pin(s,'steel',(k*x,ELEV_AXIS+.013,TAIL_H),X,.0104,.073,21,.002)
            pin(s,'spun',(k*x,ELEV_AXIS+.013,TAIL_H),X,.0125,.041,21,.002)
        at = (k*.222,ELEV_AXIS,TAIL_H)
        joint(assemble(weld(s),'elevator',named(k)+' elevator · trim and balance return',at),
              'elevator',X,11.9)
# Assembly: flying_surfaces
def lacquer(s,k,f,key,rows,mask=0):
    # All stripe boundaries are actual mesh edges. The painted areas
    # share normals with their neighbours on the same piece of sheet.
    for left,right in zip(rows,rows[1:]):
        x = k*.5*(left[0][0]+right[0][0])
        if mask and (x>WELL[0][0] and x<WELL[-1][0]):
            continue
        tone = wing_tone(x,key,f)
        surface(s,tone,[left,right],flip=k==f)

def flying_surfaces(root):
    for k in SIDES:
        s,t = batch(),batch()
        xs = chord_samples()+span(1.999,((2.4228,16),(2.88,15),(3.4,16),
            (4.89,39),(5.334,14),(5.423,6),(5.469,4),(5.521,6),(5.579,8),
            (5.612,7),(5.633,8),(HALF,8)))[1:]
        for f in SIDES:
            fore,center,aft = [],[],[]
            for x in xs:
                sec = wing_section(x)
                a,b,t0 = sec
                # Beyond the roll control, close the cap against its
                # aft end along a short independent chordwise seam.
                stop = min(b,pivot_q(x)-.006)
                if x>=5.423:
                    stop = b-.244*fade(x,5.613,5.423)-.00071
                    stop = max(mix(a,b,.792),stop)
                    stop = min(stop,b-.0001)
                if f>0:
                    p = mix(3.274,mix(a,stop,.211),fade(x,1.369,2.016))
                    u = mix(a,stop,.743)
                elif x<=WELL[-1][0]:
                    p,u = inside_well(x)
                else:
                    # Continue the sampling rails outboard across unbroken
                    # skin, preserving the same normals at the gear-bay rim.
                    e = fade(x,1.999,2.498)
                    p = mix(3.191,mix(a,stop,.182),e)
                    u = mix(3.337,mix(a,stop,.732),e)
                head = [wing(k,x,mix(a,p,j*j),f,.0,sec) for j in seq(.0,1.,27)]
                middle = [wing(k,x,q,f,.0,sec) for q in seq(p,u,21)]
                back = [wing(k,x,q,f,.0,sec) for q in seq(u,stop,24)]
                fore.append(head)
                center.append(middle)
                aft.append(back)
            if f>0:
                for a,b in zip(fore,fore[1:]):
                    x = .5*k*(a[0][0]+b[0][0])
                    surface(s,wing_tone(x,'edge',-1),[a[:7],b[:7]],flip=k>0)
                lacquer(s,k,f,'edge',[r[6:] for r in fore])
            else:
                lacquer(s,k,f,'edge',fore)
            lacquer(s,k,f,'silver',center,f<0)
            lacquer(s,k,f,'silver',aft)
            for side_end in (.0,5.423):
                endrows = []
                if side_end==.0:
                    domain = [v for v in xs if v<=.594]
                else:
                    domain = [v for v in xs if v>=5.423]
                for x in domain:
                    n = xs.index(x)
                    sec = wing_section(x)
                    start = aft[n][-1][1]
                    endrows.append([wing(k,x,q,f,.0,sec) for q in seq(start,sec[1],13)])
                lacquer(s,k,f,'silver' if not side_end else 'edge',endrows)
                if f>0:
                    surface(t,'cool',[[r[-1],wing(k,x,r[-1][1],-f)]
                                      for x,r in zip(domain,endrows)],flip=k>0)
                r = endrows[-1] if not side_end else endrows[0]
                b = [[p,wing(k,abs(p[0]),p[1],-f)] for p in r]
                if f>0:
                    surface(t,'sheet',b,flip=bool(side_end)==(k>0))
            if f>0:
                rail = [r[-1] for x,r in zip(xs,aft) if .594<=x<=5.423]
                surface(t,'patch',[[p,wing(k,abs(p[0]),p[1],-f)] for p in rail],flip=k>0)
                cap = fore[-1]+center[-1][1:]+aft[-1][1:]+endrows[-1][1:]
                surface(t,'bright',[[p,wing(k,HALF,p[1],-f)] for p in cap],flip=k<0)
        assemble(weld(s),'wing',named(k)+' wing · continuous leading roll and open wheel bay')
        assemble(weld(t),'wing-edge',named(k)+' wing · rolled tip, rear spar and end plates')
# Assembly: controls
def trim_part(s,k,f,flap):
    interval0,interval1 = (FSTART,FEND) if flap else (ASTART,AEND)
    # Tapered corners at the outer edge leave a small independent gap.
    stations = span(FSTART,((.83,8),(.964,6),(1.0512,4),(1.314,9),
                     (1.5084,6),(1.9656,14),(2.4228,14),(2.88,14),(FEND,15))) if flap else seq(ASTART,AEND,63)
    rows = []
    for x in stations:
        q = pivot_q(x)
        end = edge_rear(x)
        a = q+(.0051 if flap else .0094)
        b = a+(.04 if flap else .025)
        row = [flap_wing(k,x,mix(a,b,u*u),f,flap) for u in seq(.0,1.,14)]
        row += [wing(k,x,t,f) for t in seq(b,end,21)[1:]]
        rows.append(row)
    for a,b in zip(rows,rows[1:]):
        x = .5*k*(a[0][0]+b[0][0])
        tone = wing_tone(x,'silver',f)
        if f>0:
            tone = 'strip' if .964<x<1.314 else 'silver'
            if x<.83:
                tone = 'clad'
        if f<0 and 2.88<x<3.4:
            tone = 'patch'
        surface(s,tone,[a[14:],b[14:]],flip=k==f)
        surface(s,'bright' if f>0 else tone,[a[:15],b[:15]],flip=k==f)
    if f>0:
        for j in (0,-1):
            x = interval0 if not j else interval1
            sidewall = [[p,flap_wing(k,x,p[1],-1,flap)] for p in rows[j]]
            surface(s,'green' if flap else 'patch',sidewall,flip=(k>0)==(j==0))
            for q in seq(pivot_q(x)+.086,edge_rear(x)-.056,7):
                z = .5*(wing(k,x,q,1)[2]+wing(k,x,q,-1)[2])
                axis = (-k if j==0 else k,.0,.0)
                pt = Vector((x*k,q,z))+Vector(axis)*.0014
                countersink(s,'steel',pt,axis,.0041,True)
        surface(s,'edge',[[r[-1],wing(k,x,r[-1][1],-f)] for x,r in zip(stations,rows)],flip=k>0)
    # Flush rows of fasteners and a fine folded seam at the trailing edge.
    for x in seq(interval0+.04,interval1-.035,57):
        q = edge_rear(x)-.014
        key = 'pencil' if wing_tone(x,'silver',f) in ('black','strip') else 'patch'
        nail(s,key,wing(k,x,q,f,.0015),(.0,.0,f),.0023)
    for dist in (.073,.108):
        path = [(x,edge_rear(x)-dist) for x in stations]
        wing_line(s,k,f,'seam' if dist>.1 else 'patch',path,.0019,.0013)
    for x in seq(interval0+.027,interval1-.023,11 if flap else 9):
        b = edge_rear(x)-.117
        a = pivot_q(x)+.06
        wing_nails(s,k,f,(x,a),(x,b),max(4,round((b-a)/.047)),.0027)
        if flap:
            wing_line(s,k,f,'patch',[(x,a),(x,b)],.0018,.00142)
    if flap:
        if f>0:
            # A small red L extends just inboard of the step.
            for a,b,u,v in ((.807,.861,.168,.841),(.617,.861,.841,.997)):
                surface(s,'red',[[wing(k,x,mix(pivot_q(x),edge_rear(x),t),1,.0026)
                                  for x in seq(a,b,9)] for t in seq(u,v,15)],flip=k<0)
        if f<0:
            return
        for x in (.832,1.618,2.381,2.911,3.25):
            p = flap_mount(k,x,True)
            d = Vector((k,-.12,.111)).normalized()
            pin(s,'steel',p,d,.0115,.064,18,.0018)
            for j in (-1,1):
                pin(s,'plug',p+j*.021*d,d,.0124,.012,17,.0008)
    else:
        # Narrow trim-tab outline and small hinge covers.
        a,b = 3.558,4.476
        path = [(a,edge_rear(a)-.004),(a,edge_rear(a)-.084),
                (b,edge_rear(b)-.084),(b,edge_rear(b)-.004)]
        wing_line(s,k,f,'shadow',path,.0039,.0023)
        for x in (3.646,4.022,4.413):
            q = edge_rear(x)-.084
            rod(s,'cool',wing(k,x-.029,q+.006,f,.002),wing(k,x+.029,q-.006,f,.002),.0036,13)
        for x in (3.506,4.201,5.286):
            q = pivot_q(x)
            wing_line(s,k,f,'pencil',[(x-.039,q+.054),(x+.035,q+.044)],.0051)
            for a in (-1,1):
                countersink(s,'steel',wing(k,x+a*.021,q+.067,f,.0016),(.0,.0,f),.0036,True)

def controls(root):
    for k in SIDES:
        for flap in (True,False):
            a,b = (FSTART,FEND) if flap else (ASTART,AEND)
            point = flap_mount(k,a,flap)
            axis = (flap_mount(k,b,flap)-point).normalized()*k
            s = batch()
            for f in SIDES:
                trim_part(s,k,f,flap)
            key = 'flap' if flap else 'aileron'
            title = ' inboard flap · striped lower skin' if flap else ' aileron · trim tab'
            joint(assemble(weld(s),key,named(k)+title,point),key,axis,-46.8 if flap else 10.36*k)
# Assembly: shoulders
def shoulder_section(k,q):
    # Profile along the polished junction strip, including the cove
    # behind the wing. Match both the body side and the upper wing.
    controls = ((2.541,.234,-.545),(2.581,.338,-.424),(2.646,.454,-.36),
                (2.744,.504,-.32),(2.976,.538,-.272),(3.366,.547,-.221),
                (3.904,.549,-.202),(4.278,.563,-.224),(4.735,.567,-.291),
                (5.148,.566,-.382),(5.338,.563,-.41),(5.385,.556,-.424),
                (5.418,.527,-.431),(5.451,.44,-.442),(5.503,.371,-.453),
                (5.57,.291,-.47),(5.626,.227,-.492),(5.677,.194,-.504))
    x = loft(q,controls)
    h = loft(q,controls,2)
    a = Vector(side(k,q,h,-.0016))
    start = fade(q,2.541,2.684)
    b = Vector(side(k,q,h-.071*start,.012*start))
    toe = Vector(wing(k,x,q,1,-.0021))
    aft = fade(q,5.382,5.677)
    tail = ((5.363,-.616),(5.395,-.616),(5.45,-.605),(5.533,-.573),
            (5.604,-.521),(5.677,-.501))
    toe.z = mix(toe.z,loft(q,tail),fade(q,5.354,5.386))
    off = (.091+.033*fade(q,4.768,5.47))*start*(1.-aft)
    c = toe-Vector((k*off,.0,.104*off))
    c.z += .003
    return bezier(a,b,c,toe,19)

def shoulders(root):
    s,t = batch(),batch()
    stations = span(2.541,((2.646,14),(2.976,17),(4.735,59),(5.338,22),
                           (5.385,5),(5.451,8),(5.626,13),(5.677,6)))
    for k in SIDES:
        rows = [shoulder_section(k,q) for q in stations]
        surface(s,'clad',rows,flip=k<0)
        # Tuck the curved trailing return below the top edge.
        lower = []
        for row in rows:
            point = row[-1]
            x,q,z = point
            if q<5.385:
                continue
            z0 = -.624+.046*fade(q,5.403,5.664)
            a = Vector(side(k,q,z0,-.0021))
            b = Vector((mix(a.x,x,.443),q,a.z-.008))
            c = point+Vector((-k*.018,.0,-.016))
            lower.append(bezier(a,b,c,point,14))
        surface(s,'silver',lower,flip=k>0)
        # The little front cuff flows underneath the leading edge.
        lip = []
        for row in rows[:26]:
            x,q,z = row[-1]
            base = Vector(side(k,q,-.553-.113*fade(q,2.541,2.931),-.003))
            dest = Vector(wing(k,k*x,q,-1,-.003))
            b = base+Vector((k*.034*fade(q,2.569,2.722),.0,-.002))
            c = dest-Vector((k*.023,.0,.004))
            lip.append(bezier(base,b,c,dest,9))
        surface(s,'skin',lip,flip=k>0)
        rail = [r[1] for r in rows]
        tube(t,'seam',[p+Vector((k*.0022,.0,.0)) for p in rail[7:-7]],.0017,7)
        tube(t,'patch',[r[-2]+Vector((.0,.0,.0014)) for r in rows[11:-17]],.0015,7)
        for r in rows[6:-11:2]:
            p = r[3]+Vector((k*.0011,.0,.0016))
            countersink(t,'steel',p,(k,.0,.356),.0038,True)
        for q in (2.828,3.414,4.116,4.749,5.134,5.398):
            a,b = shoulder_section(k,q-.0014),shoulder_section(k,q+.0014)
            surface(t,'seam',[[u+Vector((k*.0012,.0,.0011)),v+Vector((k*.0012,.0,.0011))]
                              for u,v in zip(a,b)],flip=k>0)
            row = shoulder_section(k,q+.014)
            for idx in (3,9,16):
                p = row[idx]+Vector((k*.0012,.0,.0013))
                countersink(t,'steel',p,(k*(17-idx),.0,idx),.0035,True)
    assemble(weld(s),'wing-fairing','Wing roots · sculpted return fillets')
    assemble(t,'fillet-trim','Wing fillet · lapped joints and flush screws')
# Assembly: insignia
def side_badges(s,k):
    # USAAF fuselage lettering set out on the silver skin. The break at
    # the centres of B and 6 retains the stencil bridges on the display ship.
    letters = {
        'B': ('0,0 0,100 69,100 98,85 98,59 87,53 98,47 98,15 69,0',
              '26,57 26,87 55,87 71,79 71,65 56,57',
              '26,14 26,44 56,44 71,36 71,22 55,14','46,-3 53,-3 53,103 46,103'),
        '6': ('96,75 69,75/C 69,92 29,92 29,75/29,48/C 46,54 98,50 98,25/C 98,-9 1,-9 1,25/1,72/C 1,111 96,109 96,75',
              '30,25/C 30,39 70,39 70,25/C 70,9 30,9 30,25',
              '46,-2 53,-2 53,52 46,52'),
        'S': ('98,74 72,74/C 72,91 30,91 30,75/C 30,68 41,65 54,60/81,45/C 111,26 101,0 49,0/C 17,0 1,10 1,26/27,26/C 27,9 70,9 70,25/C 70,32 59,36 47,41/18,58/C -11,76 2,100 49,100/C 80,100 98,90 98,74',)}
    for glyph,q,h,w in (('B',4.727 if k>0 else 5.196,.067,.307),
                        ('6',5.198 if k>0 else 4.727,.061,.306),
                        ('S',7.535,.04,.304)):
        cells = [(j==0,path_xy(code)) for j,code in enumerate(letters[glyph])]
        for ink,patch in enamel(cells,11.2,2.9):
            if ink:
                poly(s,'letters',[side(k,q+k*(x-50)*w*.01,h+(y-50)*.00577,.0026)
                                  for x,y in patch])

def insignia(root):
    s,t = batch(),batch()
    marks = us_star()
    for k in SIDES:
        for tone,grid in marks:
            poly(s,tone,[side(k,6.279+k*x*.00409,.044+y*.004047,.0027) for x,y in grid])
            # One mark above the port panel and one under the starboard wing.
            # Its top point is directed toward the leading edge.
            poly(t,tone,[wing(k,4.085+x*.00573,3.754-y*.00552,k,.0027)
                         for x,y in grid],flip=k>0)
        side_badges(s,k)
    assemble(weld(s),'identity','Old Crow · B6-S and fuselage insignia')
    assemble(weld(t),'wing-insignia','Wing insignia · upper port and lower starboard')
# Assembly: wing_details
def marker(k,x,dz,offset):
    # Project a painted roundel onto the sharply curved nose of a panel.
    # The little dark circles are flush, with no internal equipment.
    section = wing_section(x)
    a,b,r = section
    aim = wing_center(x,.0)+dz
    low,high = a,a+.086
    f = 1 if dz>0 else -1
    for j in range(13):
        q = (low+high)*.5
        if (wing(k,x,q,f,.0,section)[2]-aim)*f<0.:
            low = q
        else:
            high = q
    return (k*x,.5*(low+high)-offset,aim)

def flush_cap(s,k,f,x,q,r,tone,detail=True):
    segments = 36 if detail else 24
    patches = []
    for a in (.0,.323,.68,.88,.942,1.):
        row = []
        for t in seq(.0,tau,segments)[:-1]:
            row.append(wing(k,x+a*r*cos(t),q+a*r*sin(t),f,.0017+.0014*fade(a,1.,.871)))
        patches.append(row)
    surface(s,tone,patches[:4],True,flip=k==f)
    surface(s,'pencil',patches[3:5],True,flip=k==f)
    surface(s,'bright',patches[4:],True,flip=k==f)
    if detail:
        for a in seq(.0,tau,6)[:-1]:
            p = wing(k,x+.746*r*cos(a),q+.746*r*sin(a),f,.0036)
            countersink(s,'spun',p,(.0,.0,f),r*.057,True)

def wing_details(root):
    s,t = batch(),batch()
    for k in SIDES:
        for x in (1.996,2.206,2.416):
            rows = []
            for r,d in ((.047,.0015),(.044,.0041),(.036,.006),(.033,.0052),(.028,.0032),
                        (.023,.0032),(.012,.0027),(.0,.0023)):
                rows.append([marker(k,x+r*cos(a),r*sin(a),d) for a in seq(.0,tau,36)[:-1]])
            surface(s,'bright',rows[:3],True,flip=k<0)
            surface(s,'spun',rows[2:4],True,flip=k<0)
            surface(s,'shadow',rows[3:5],True,flip=k<0)
            surface(s,'void',rows[4:],True,flip=k<0)
        # Thin oval crest on the leading edge at the wing root.
        surface(s,'ink',[[marker(k,x,v,.0024) for x in seq(.5,.543,5)]
                         for v in seq(-.019,.016,10)],flip=k<0)
        # Tip position lamps are separate polished cups and coloured glass.
        key = 'port' if k>0 else 'starboard'
        c = Vector(wing(k,5.592,3.491,1,.0))
        bead(t,'bright',c,(.035,.071,.021),32,16)
        bead(t,'shadow',c+Vector((k*.009,-.009,.005)),(.032,.067,.018),28,14)
        bead(t,key,c+Vector((k*.011,-.011,.011)),(.031,.059,.018),36,19)
        bead(t,'clear',c+Vector((k*.012,-.012,.012)),(.032,.061,.019),38,19)
        for f in SIDES:
            # Narrow breaks in the otherwise flush leading edge.
            for x in (1.911,2.516,4.892):
                rows = []
                for d in seq(.0,1.,18):
                    row = []
                    for u in (x-.00127,x+.00127):
                        a = edge_nose(u)
                        q = mix(a,3.627,d*d)
                        p = Vector(wing(k,u,q,f,.00144*d))
                        p.y -= .00136*(1.-d)
                        row.append(p)
                    rows.append(row)
                surface(t,'seam',rows,flip=k!=f)
            stop = .413 if f>0 else 2.017
            wing_line(t,k,f,'seam',[(stop,3.632),(4.884,3.632)])
            wing_line(t,k,f,'seam',[(4.895,3.627),(4.895,4.203)])
            for x in (1.862,3.381,4.897):
                wing_line(t,k,f,'seam',[(x,3.742 if f<0 else 3.634),(x,pivot_q(x)-.016)])
            for start,stop in ((.587,1.854),(1.877,3.367)):
                wing_line(t,k,f,'seam',[(start,4.106),(stop,4.106)])
                wing_nails(t,k,f,(start,4.119),(stop,4.119),27)
            # Restrained rows of flush heads at the rear spar.
            for start,stop in ((.605,3.375),(3.435,5.31)):
                wing_nails(t,k,f,(start,pivot_q(start)-.034),(stop,pivot_q(stop)-.034),64)
            for x in (1.876,3.397):
                wing_nails(t,k,f,(x,3.739),(x,pivot_q(x)-.067),17)
            for x,q,r in ((1.574,3.866,.044),(2.704,4.23,.043),(5.176,3.603,.051)):
                if f<0 or x>1.734:
                    flush_cap(t,k,f,x,q,r,'silver',False)
        flush_cap(t,k,1,1.456,4.024,.061,'red')
        for m in (-1,1):
            p = wing(k,1.456+.011*m,4.023,1,.006)
            countersink(t,'steel',p,(.0,.0,1.),.0041,True)
        blade = [wing(k,x,4.022,1,.0051) for x in seq(1.433,1.484,6)]
        tube(t,'darkred',blade,.0032,8)
        # A small rounded fairing below the outboard panel.
        rows = []
        for q in seq(3.327,4.154,26):
            width = .058*sqrt(.001+max(.0,1.-((q-3.7405)/.4135)**2))
            bottom = wing(k,2.281,q,-1)[2]
            h = .145*fade(q,3.327,3.386)*fade(q,4.154,4.057)
            rows.append([(k*(2.281+width*signpow(cos(a),.422)),q,
                          bottom+.005-h*signpow(sin(a),.434)) for a in seq(.0,pi,22)])
        surface(t,'sheet',rows,flip=k<0)
        for q in (3.531,3.989):
            h = wing(k,2.281,q,-1)[2]-.104
            p = Vector((k*2.281,q,h))
            for end in SIDES:
                toe = p+Vector((k*.108*end,.0,-.059))
                rod(t,'steel',p,toe,.009,10,.002)
                pin(t,'spun',toe,Z,.014,.026,12,.002)
                pin(t,'plug',toe-Vector((.0,.0,.015)),Z,.01,.009,7,.001)
        for q in (3.415,3.767,4.028):
            z = wing(k,2.281,q,-1)[2]-.067
            pin(t,'plug',(k*2.281,q,z),X,.014,.115,16,.003)
            pin(t,'steel',(k*2.281,q,z),X,.008,.123,12,.002)
    for q,key in ((3.542,'port'),(3.784,'starboard'),(4.019,'warm')):
        flush_cap(t,-1,-1,5.038,q,.047,'plug',False)
        c = Vector(wing(-1,5.038,q,-1,.0032))
        bead(t,key,c,(.035,.035,.0096),26,14)
        bead(t,'clear',c-Vector((.0,.0,.0014)),(.0361,.0361,.0121),28,16)
    # Single, slender ventral probe.
    base = Vector(wing(-1,3.615,4.151,-1,.0))
    z = base.z-.281
    bead(t,'sheet',base,(.043,.114,.029),22,12)
    block(t,'sheet',(-3.615,4.151,z+.144),(.035,.094,.279),.016,.008)
    pin(t,'spun',(-3.615,4.081,z),Y,.018,.219,20,.006)
    rod(t,'chrome',(-3.615,3.866,z),(-3.615,3.982,z),.0072,17,.002,.011)
    assemble(weld(s),'leading-marks','Leading panels · inset circular markings')
    assemble(weld(t),'wing-details','Panel hatches, probe, position lights and underwing fairings')
# Assembly: radiator
def radiator(root):
    s,t = batch(),batch()
    for k in SIDES:
        grid = span(.0,((.5,34),(GATE,17),(1.,21)))
        front = span(4.071,((4.099,8),(4.255,9),(4.483,9),(4.946,15),
                            (5.485,17),(5.885,14),(6.266,14)))
        rear = span(6.266,((6.647,16),(6.959,16),(7.028,7)))
        for qs,limit in ((front,1.),(rear,GATE)):
            domain = [v for v in grid if v<=limit]
            rows = []
            for q in qs:
                values = vent_data(q)
                rows.append([scoop(k,q,v,.0,values) for v in domain])
            for j,q in enumerate(qs[1:]):
                tone = duct_band(.5*(q+qs[j]))
                surface(s,tone,rows[j:j+2],flip=k<0)
            if qs==rear:
                # Closing face behind the side panels; leave the opening dark.
                surface(t,'inner',[[p,(.0,p.y,p.z)] for p in rows[-1]],flip=k>0)
        for q0,q1 in zip(PAINT_BANDS,PAINT_BANDS[1:]):
            rows = []
            for q in seq(q0,q1,21):
                angle = skin_angle(q,-.361)
                rows.append([on_skin(k,q,a,.0023) for a in seq(angle,-.5*pi,37)])
            surface(t,duct_band(.5*(q0+q1)),rows,flip=k<0)
        # Softly turned metal lip. The inner surface recedes several
        # decimetres behind it and closes at the dark radiator matrix.
        ring = [scoop(k,4.071,v) for v in grid]
        rows = [ring]
        for dx,u,v in ((-.011,.995,.965),(-.015,.983,.891),(-.009,.959,.843),
                       (.0,.942,.828),(.027,.931,.819),(.114,.937,.836),
                       (.318,.944,.874),(.526,.941,.862)):
            rows.append([Vector((x*u,q+dx,-.928+(z+.928)*v)) for x,q,z in ring])
        surface(s,'bright',rows[:5],flip=k>0)
        surface(s,'gunmetal',rows[4:7],flip=k>0)
        surface(s,'void',rows[6:],flip=k>0)
        poly(t,'void',rows[-1],k>0)
        for q in (4.271,4.581,5.394,5.829,5.864,6.313):
            at = GATE if q>6.266 else 1.
            line = [[scoop(k,q+j,u,.00154) for j in (-.0012,.0012)] for u in seq(.0,at,68)]
            surface(t,'seam',line,flip=k>0)
            for a in seq(.035,at-.019,24):
                p = scoop(k,q+.012,a,.0019)
                n = (k*sin(a*pi),.0,cos(a*pi))
                nail(t,'steel',p,n,.0023)
        for q in (6.032,6.099):
            for a in (.145,.335,.559,.673):
                p = scoop(k,q,a,.0017)
                countersink(t,'steel',p,(k,.0,cos(a*pi)),.0054,True)
        # Silver drain boss and fine vent slots under the fuselage codes.
        p = scoop(k,5.445,.679,.0024)
        bead(t,'alloy',p,(.027,.046,.029),20,12)
        pin(t,'spun',p+Vector((k*.022,.0,-.012)),(k,.0,-.449),.012,.021,16,.003)
        for q,h,len0 in ((5.656,-.324,.136),(5.701,-.324,.136),(5.831,-.413,.198)):
            if q<5.8:
                body_seam(t,k,'pencil',[(q,h-.053),(q,h+.063)],.0062,.0021)
            else:
                panel = [[scoop(k,q+dx,a,.0018) for dx in (-.0035,.0035)]
                         for a in seq(.024,.354,16)]
                surface(t,'pencil',panel,flip=k>0)
    # A recessed grille rather than a featureless black cap.
    for x in seq(-.318,.318,83):
        dz = .098*(1.-(abs(x)/.337)**3.13)**.419
        block(t,'grille',(x,4.582,-.928),(.0019,.012,2*dz))
    for h in seq(-1.001,-.855,8):
        dx = .32*(1.-(abs(h+.928)/.104)**3.41)**.37
        block(t,'ink',(.0,4.571,h),(2*dx,.004,.0027))
    block(t,'spun',(.0,4.528,-.928),(.009,.096,.193),.004,.002)
    assemble(weld(s),'radiator','Ventral scoop · rolled lip, stand-off and tapered shoulders')
    assemble(weld(t),'scoop-detail','Belly · recessed core, drain, invasion bands and joints')
# Assembly: cooling_exit
def cooling_exit(root):
    s,t = batch(),batch()
    for k in SIDES:
        qs = span(6.266,((6.647,22),(6.959,16)))
        ts = seq(GATE,1.,26)
        outer,inner = [],[]
        for q in qs:
            outer.append([gate_end(k,q,u) for u in ts])
            inner.append([gate_end(k,q,u,-.0071) for u in ts])
        for j,q in enumerate(qs[:-1]):
            surface(s,duct_band(.5*(q+qs[j+1])),outer[j:j+2],flip=k<0)
            surface(s,'inner',inner[j:j+2],flip=k>0)
        surface(s,'spun',[outer[-1],inner[-1]],flip=k<0)
        # Two flanges flank the lower exit and darken the recessed lining.
        rows = []
        for q in qs:
            p = Vector(gate_end(k,q,GATE))
            x = scoop(k,q,GATE)
            rows.append([mix(x,p,j) for j in seq(.0,1.,7)])
        for j,q in enumerate(qs[:-1]):
            surface(s,duct_band(q),rows[j:j+2],flip=k<0)
        tube(s,'seam',[u[0] for u in rows],.0033,9)
        # Seat each fastener on a generator of the curved outlet. Both
        # halves share the two centre-line holes, so fit them once.
        for q in (6.336,6.872):
            i,u = interval(q,[(y,) for y in qs])
            def point_at(j):
                return mix(Vector(outer[i][j]),Vector(outer[i+1][j]),u)
            columns = list(range(1,len(ts)-1,2))
            if k>0:
                columns.append(len(ts)-1)
            for j in columns:
                along = Vector(outer[i+1][j])-Vector(outer[i][j])
                across = point_at(j+1)-point_at(j-1) if j<len(ts)-1 else Vector((-k,0.,0.))
                normal = (k*across.cross(along)).normalized()
                countersink(t,'steel',point_at(j)+normal*.00018,normal,.0025)
        start = Vector(gate_end(k,6.78,.857,-.039))
        stop = Vector((k*.163,6.535,-.533))
        rod(t,'steel',start,stop,.016,16,.003)
        rod(t,'shock',mix(start,stop,.58),stop,.021,15,.002)
        # Secondary panel ahead of the outlet and its little recessed slot.
        rows = []
        for q in seq(5.55,5.848,22):
            rows.append([scoop(k,q,a,.002+.024*fade(q,5.562,5.848)) for a in seq(.833,1.,14)])
        surface(t,'sheet',rows,flip=k<0)
        surface(t,'shadow',[rows[-1],[scoop(k,5.848,a) for a in seq(.833,1.,14)]],flip=k<0)
        surface(t,'seam',[[row[0],scoop(k,row[0].y,.833)] for row in rows],flip=k>0)
    block(t,'void',(.0,6.591,-.688),(.389,.016,.137),.044,.007)
    for i in range(-22,23):
        block(t,'grille',(.009*i,6.609,-.688),(.0021,.019,.119))
    bead(t,'cream',(.0,5.036,-1.111),(.067,.135,.034),30,15)
    assemble(weld(s),'exit-flap','Radiator outlet · fixed ramp and side cheeks')
    assemble(weld(t),'exit-detail','Radiator outlet · inner rods, ribs and lower scoop fittings')
# Assembly: old_crow
def old_crow_shapes():
    # Hand-drawn lettering. The spurs and curled counters follow the
    # signwriting on the two engine covers at Lakeland.
    return {
        'O':('0,67/Q 8,63 16,65/C 19,90 39,100 63,100/C 89,100 99,93 99,70/99,48/C 99,16 78,0 55,0/C 27,0 15,17 15,48/Q 5,50 0,67',
             '35,58/C 35,76 47,85 65,85/Q 80,85 79,71/Q 73,72 62,75/Q 64,60 79,54/79,48/C 79,27 68,17 55,17/C 39,17 35,30 35,45'),
        'L':('2,61/Q 9,57 21,58/21,86 17,86/C 8,86 8,100 21,100/45,100/C 58,100 57,86 44,86/41,86 41,17 82,17/C 86,31 101,27 100,16/97,0 18,0/C 7,0 7,16 17,16/21,16 21,43/Q 6,45 2,61',),
        'D':('0,65/Q 7,62 19,63/19,85 15,85/C 5,85 6,100 19,100/65,100/C 92,100 99,90 99,65/99,48/C 99,16 79,0 56,0/17,0/C 8,0 7,16 17,16/19,16 19,46/Q 3,49 0,65',
             '39,17 39,85 64,85/Q 80,85 80,69/Q 72,69 64,73/Q 66,60 80,52/80,47/C 80,26 67,17 53,17'),
        'C':('0,67/Q 9,64 16,65/C 19,90 41,100 65,100/Q 75,100 84,95/Q 87,101 100,97/91,76/C 88,66 78,65 75,75/C 73,91 37,87 36,62/36,40/C 36,10 76,6 79,42/C 81,54 98,54 98,41/C 94,11 74,0 54,0/C 31,0 15,13 15,48/Q 4,51 0,67',),
        'R':('0,65/Q 7,62 17,63/17,86 12,86/C 2,86 3,100 15,100/79,100/C 104,100 106,66 73,50/82,25/Q 85,19 91,19/C 103,19 103,0 91,0/79,0/Q 70,0 66,11/52,45 35,45 35,17 42,17/C 50,17 50,0 41,0/15,0/C 3,0 5,17 14,17/17,17 17,45/Q 4,48 0,65',
             '35,61 35,86 75,86/C 84,86 80,65 62,63'),
        'W':('0,62/Q 9,58 19,60/14,86 8,86/C -1,86 -1,100 8,100/34,100/C 43,100 43,86 34,86/31,86 39,49 45,89/C 46,103 60,103 63,90/74,46 76,86 73,86/C 64,86 64,100 73,100/94,100/C 102,100 103,86 95,86/92,86 88,0 71,0 55,59 47,0 29,0 22,43/Q 6,46 0,62',)}

def old_crow(root):
    s = batch()
    alphabet = old_crow_shapes()
    for k in SIDES:
        counts = ((1.056,1.319),(1.307,1.549),(1.553,1.795),(1.871,2.117),
                  (2.117,2.398),(2.389,2.665),(2.671,2.978))
        for glyph,(a,b) in zip('OLDCROW',counts):
            contours = [(i==0,path_xy(curve)) for i,curve in enumerate(alphabet[glyph])]
            strokes = enamel(contours,8.73,3.21)
            for tone,d,scale in (('letters',.0018,1.024),('white',.0029,1.)):
                for visible,patch in strokes:
                    if not visible:
                        continue
                    points = []
                    for x,y in patch:
                        q = mix(a,b,.5+(x-50)*.009762*scale)
                        if k<0:
                            q = 4.034-q
                        edge = glare_edge(q)
                        top = skin_data(q)[1]
                        z = mix(edge,top,.453+(y-50)*.00856*scale)
                        points.append(on_skin(k,q,skin_angle(q,z),d))
                    poly(s,tone,points)
    assemble(weld(s),'old-crow','Hand lettered cowl · Old Crow')
# Assembly: stacks
def exhaust_base(s,k):
    # Rolled cover over the six short stacks. The stack tips emerge
    # below the lip, clear of the outer edge of the fairing.
    q0,q1 = 1.103,1.977
    ring = []
    for q,angle in ((q1,-.5*pi),(q0,.5*pi)):
        for t in seq(angle,angle+pi,27):
            ring.append((q,cos(t),sin(t)))
        p = q0 if q==q1 else q1
        for u in seq(q,p,32)[1:-1]:
            ring.append((u,.0,1. if q==q1 else -1.))
    profiles = ((.094,.0015),(.089,.0044),(.087,.0058),(.077,.007),
                (.072,.006),(.07,.005),(.064,.011))
    rows = [[side(k,q+a*r,.14+b*r,d) for q,a,b in ring] for r,d in profiles]
    surface(s,'sheet',rows[:4],True,flip=k<0)
    surface(s,'ink',rows[3:6],True,flip=k<0)
    surface(s,'chrome',rows[5:],True,flip=k<0)
    for q in seq(1.097,2.011,11):
        p = side(k,q,.059,.007)
        countersink(s,'steel',p,(k,.0,.0),.0044,True)
    dome,inner = [],[]
    # The six apertures rise over the crowns of the aft-canted stacks.
    # Offsets along the engine datum and the end angle of the rolled skin.
    cuts = ((-.072,2.132),(-.052,1.884),(-.039,1.710),(-.024,1.648),
            (-.008,1.638),(.012,1.664),(.036,1.737),(.061,1.864),
            (.085,2.058),(.095,2.132))
    stations = seq(1.14,1.919,5)
    for q in span(1.036,((1.111,25),(1.965,280),(2.042,26))):
        end = max(.0,(1.105-q)/.0693,(q-1.973)/.0693)
        r = sqrt(max(.0,1.-end*end))
        u = fade(q,1.044,1.234)
        z = .141
        row = []
        # The cowl tapers inboard ahead of the first pipe.
        limit = min(loft(q-center,cuts) for center in stations)-.030*(1.-u)
        for a in seq(.0,limit,30):
            x = .012+(.061+.008*u)*r*sin(a)
            h = z+.064*r*cos(a)
            row.append(side(k,q,h,x))
        dome.append(row)
        # The sooted back lies on the compound curvature behind the bores.
        inner.append([side(k,q,z+h*r,.0014) for h in seq(.06,-.065,8)])
    surface(s,'bright',dome,flip=k<0)
    surface(s,'char',inner,flip=k<0)
    line = [p[-1] for p in dome]
    tube(s,'spun',line,.0029,9)

def exhaust_pipe(s,k,q):
    rows = []
    ref = Vector(side(k,q,.106,.0))
    for w,r in ((.0,.846),(.151,.928),(.368,1.),(.65,.998),
                (.92,.969),(.985,.977),(1.,.95),(1.,.819),
                (.989,.801),(.874,.8),(.61,.84),(.406,.846)):
        center = ref+Vector((k*(-.018+.155*w-.055*w*w),-.051+.095*w+.025*w*w,
                             .016-.026*w-.017*w*w))
        u = Vector((-k*(.095+.05*w),.155-.11*w,.0)).normalized()
        tangent = Vector((k*(.155-.11*w),.095+.05*w,-.026-.034*w)).normalized()
        v = tangent.cross(u)
        row = []
        for a in seq(.0,tau,33)[:-1]:
            off = r*(.052*u*signpow(cos(a),.875)+.0321*v*signpow(sin(a),.853))
            row.append(center+off)
        rows.append(row)
    surface(s,'oxide',rows[:3],True)
    surface(s,'patina',rows[2:5],True)
    surface(s,'gunmetal',rows[4:6],True)
    surface(s,'spun',rows[5:8],True)
    surface(s,'char',rows[7:10],True)
    surface(s,'void',rows[9:],True)
    poly(s,'void',rows[-1])

def stacks(root):
    for k in SIDES:
        s,t = batch(),batch()
        exhaust_base(s,k)
        for q in seq(1.14,1.919,5):
            exhaust_pipe(t,k,q)
        assemble(weld(s),'stack-cover',named(k)+' stainless exhaust cover')
        assemble(weld(t),'stacks',named(k)+' exhaust · six oval stack mouths')
# Assembly: vent_grilles
def vent_grilles(root):
    s = batch()
    for k in SIDES:
        deflection = -.070
        ports = [(1.314+i*.0353,-.437-j*.0282) for j in range(4) for i in range(8)]
        outline = []
        border = [(1.254,-.383),(1.628,-.383),(1.63,-.567),(1.254,-.567)]
        for a,b in zip(border,border[1:]+[border[0]]):
            n = ceil(hypot(b[0]-a[0],b[1]-a[1])/.018)
            for u in seq(.0,1.,n)[:-1]:
                outline.append((mix(a[0],b[0],u),mix(a[1],b[1],u)))
        holes = [[(q+.01197*cos(v),z+.00996*sin(v)) for v in seq(.0,tau,19)[:-1]]
                 for q,z in ports]
        domain = [(x,y) for x in seq(1.263,1.621,19) for y in (-.397,-.416,-.544,-.558)]
        pts,faces = constrained(outline,holes,domain)
        plate = []
        for q,h in pts:
            z = h+deflection*(q-1.398)
            plate.append(side(k,q,z,.005))
        layer(s,'sheet',plate,faces,k<0)
        for a,b in ((.005,.0039),(.0039,.0007)):
            surface(s,'patch',[[side(k,q,h+deflection*(q-1.398),d) for q,h in outline]
                               for d in (a,b)],True,flip=k<0)
        for (q,z),hole in zip(ports,holes):
            rows = []
            for u,d in ((1.,.005),(.922,.0043),(.909,.0021),(.0,.0015)):
                row = []
                for x,h in hole:
                    a = mix(q,x,u)
                    v = mix(z,h,u)+deflection*(a-1.398)
                    row.append(side(k,a,v,d))
                rows.append(row)
            surface(s,'spun',rows[:2],True,flip=k<0)
            surface(s,'void',rows[1:],True,flip=k<0)
        for q in (1.271,1.442,1.613):
            for h in (-.398,-.551):
                p = side(k,q,h+deflection*(q-1.398),.0057)
                countersink(s,'spun',p,(k,.0,-.51),.0055,True)
        for q in (1.273,1.615):
            p = side(k,q,-.478+deflection*(q-1.398),.0059)
            countersink(s,'steel',p,(k,.0,-.41),.0054,True)
    assemble(weld(s),'cowl-vents','Paired cheek panels · recessed ventilation perforations')
# Assembly: carburettor
def chin(k,q,v):
    # The lower checkered band makes a second pass under the inlet,
    # rejoining the original contour at its aft edge.
    angle = -.5*pi+.2*pi*v
    base = Vector(on_skin(k,q,angle))
    edge = wall(q,-.3*pi)
    bot = ((.7332,-.467),(.7488,-.479),(.788,-.488),(.858,-.507),(.938,-.537),(1.016,-.553))
    h = mix(loft(q,bot),edge[2],1.-cos(v*pi*.5))
    x = edge[0]*sin(v*pi*.5)
    y = q-(h-.01)*tan(CANT)*fade(q,1.574,.702)
    return mix(Vector((k*x,y,h)),base,fade(q,.864,1.016))

def carburettor(root):
    s,t = batch(),batch()
    for k in SIDES:
        c = 1 if k>0 else 0
        for j in (0,1):
            levels = seq(.5*j,.5*(j+1),15)
            qs = seq(.7332,.858,8)+seq(.858,1.016,10)[1:]
            outer = [[chin(k,q,v) for v in levels] for q in qs]
            surface(s,'gold' if (j+c)%2 else 'red',outer[:9],flip=k>0)
            surface(s,'red' if (j+c)%2 else 'gold',outer[8:],flip=k>0)
        top = [Vector(on_skin(k,.7332,-pi*.5+pi*.2*u)) for u in seq(.0,1.,30)]
        bottom = [chin(k,.7332,v) for v in seq(1.,.0,30)]
        ring = top+bottom[1:]
        throat = []
        for a in seq(.0,pi,60):
            r = sin(a)
            throat.append(Vector((k*.178*r,.7427,-.401+.093*r*r+.048*cos(a))))
        mid = [mix(p,q,.428)+Vector((.0,-.0097,.0)) for p,q in zip(ring,throat)]
        near = [mix(p,q,.816)+Vector((.0,-.0064,.0)) for p,q in zip(ring,throat)]
        for n in range(4):
            color = 'gold' if ((n if n<2 else 3-n)+c)%2 else 'red'
            surface(s,color,[row[n*15:n*15+16] for row in (ring,mid,near,throat)],flip=k>0)
        rows = []
        for j,v in enumerate((.0,.025,.076,.188,.373,.637,1.)):
            shift = .05*v
            level = [Vector((x*(1.-.137*v),q+.193*v,z-shift-.011*v)) for x,q,z in throat]
            rows.append(level)
        surface(t,'gunmetal',rows[:3],flip=k>0)
        surface(t,'void',rows[2:],flip=k>0)
        poly(t,'void',rows[-1],flip=k>0)
    for x in seq(-.147,.147,34):
        r = x/.154
        h = -.456+.093*r*r
        block(t,'grille',(x,.923,h),(.0018,.006,.081*sqrt(1.-r*r)))
    pin(t,'spun',(.0,.774,-.413),Z,.0036,.107,14,.001)
    assemble(weld(s),'chin','Lower chin · checkerboard return into the intake lip')
    assemble(weld(t),'chin-duct','Carburettor intake · dark internal screen')
# Assembly: bonnet
def bonnet(root):
    t = batch()
    for k in SIDES:
        # Long removable cowl sheets and the quarter-turn catches lining them.
        for h,start,stop in ((-.211,1.016,2.974),(.126,2.071,2.979)):
            body_seam(t,k,'pencil',[(start,h),(stop,h)],.0038,.0014)
            for direction in SIDES:
                q0 = start+.014
                q1 = stop-.018
                for q in seq(q0,q1,11 if start<1.7 else 5):
                    if abs(q-2.011)<.06:
                        continue
                    quarter_turn(t,k,q,h+direction*.022,.0097)
        body_seam(t,k,'seam',[(1.693,-.574),(1.921,-.213)],.0032)
        body_seam(t,k,'pencil',[(2.092,-.211),(2.093,-.629)],.0032)
        body_seam(t,k,'seam',[(2.976,.279),(2.977,-.37)],.0041)
        body_seam(t,k,'seam',[(1.772,-.636),(2.371,-.652),(2.95,-.584)],.0037)
        for h in (.156,.053,-.083,-.241,-.342):
            quarter_turn(t,k,2.956,h,.0099)
        for q in (2.072,2.119):
            for h in (-.429,-.604):
                quarter_turn(t,k,q,h,.0087)
        for q in seq(1.76,2.586,6):
            quarter_turn(t,k,q,-.612+.021*(q-1.76),.0095)
        for z in seq(-.248,-.504,4):
            quarter_turn(t,k,1.921+.623*(z+.213)+.018,z,.0084)
        p,a,b = tangent_plane(k,2.012,-.211,.002)
        axis = a.cross(b)
        pin(t,'seam',p,axis,.024,.004,25,.001)
        pin(t,'sheet',p+.002*axis,axis,.019,.005,24,.0013)
        quarter_turn(t,k,2.009,-.211,.0064)
        # Aft edge of the anti-glare sheet, flush hardware and small
        # data-stencil lines still visible on the restored display aircraft.
        circular(t,k,'ink',2.976,skin_angle(2.976,.295),.5*pi,.0032)
        for j in range(7):
            q = 2.98
            a = .519+.135*j
            p = on_skin(k,q-.013,a,.0018)
            normal = (k*cos(a),.0,sin(a))
            countersink(t,'spun',p,normal,.0064,True)
            nail(t,'steel',on_skin(k,q+.016,a,.0018),normal,.0043)
        for q in seq(3.031,3.54,7):
            z = glare_edge(q)+.038
            quarter_turn(t,k,q,z,.0044)
        for q,h,tag in ((1.492,-.273,'LIFT'),(1.969,-.283,'LOCK'),
                        (2.483,-.161,'LIFT'),(2.442,.162,'LIFT')):
            p,u,v = tangent_plane(k,q,h,.0023)
            legend(t,'ink',tag,p,u,v,.047,.011,False)
        # Alternating checker fasteners follow the curved shroud, including
        # the sharp crown. First two lower checks continue into the chin.
        for q in (.727,.989):
            for a in seq(-.839,1.436,12):
                p = on_skin(k,q,a,.0019)
                direction = (k*cos(a),.0,sin(a))
                countersink(t,'spun',p,direction,.0071,True)
        for q in (.859,1.016):
            circular(t,k,'darkred' if q<1. else 'seam',q,-.897,pi*.5,.0019)
    assemble(weld(t),'bonnet','Cowling · sheet joins, catches and service stencils')
# Assembly: small_markings
def small_markings(root):
    s,t = batch(),batch()
    # Starboard and port access plates beside the sliding hood.
    for k in SIDES:
        for q,h,r,key in ((4.186,.174,.024,'insignia'),(7.089,-.181,.016,'letters')):
            a,b,c = tangent_plane(k,q,h,.0018)
            n = b.cross(c)
            pin(t,'bright',a,n,r*1.25,.0028,35,.0008)
            pin(t,key,a+n*.0018,n,r,.0032,32,.001)
            countersink(t,'plug',a+n*.004,n,r*.287,True)
        # Small service panel below the rear of the wing walk.
        outer = [(5.264,-.374),(5.264,-.258),(5.434,-.258),(5.43,-.369),(5.264,-.374)]
        body_seam(t,k,'seam',outer,.0023,.0021)
        for q in (5.284,5.412):
            for z in (-.281,-.352):
                quarter_turn(t,k,q,z,.0047)
        p,u,v = tangent_plane(k,5.348,-.312,.0037)
        legend(t,'ink','P-51D',p,u,v,.069,.013,False)
        for q,h in ((4.923,.314),(6.458,-.391)):
            p,u,v = tangent_plane(k,q,h,.0038)
            legend(t,'seam' if h>.0 else 'ink','N451MG',p,u,v,.096,.016,False)
    # Registration block and small visual tally. Symbols are simplified
    # to two-colour lozenges, omitting the historical flag detail.
    for row in range(5):
        for j in range(4 if row<4 else 2):
            q = 3.741+j*.077
            h = .29-.063*row
            p,u,v = tangent_plane(1,q,h,.0023)
            w = .016 if row==4 and j==1 else .0311
            poly(s,'darkred',[p+a*u+b*v for a,b in ((-w,-.0239),(w,-.0239),(w,.0239),(-w,.0239))])
            p += .00063*u.cross(v)
            poly(s,'cream',[p+w*.802*cos(t)*u+.021*sin(t)*v for t in seq(.0,tau,21)[:-1]])
            p += .00061*u.cross(v)
            poly(s,'letters',[p+a*u+b*v for a,b in ((.0,-.013),(.0091,.0),(.0,.013),(-.0091,.0))])
    labels = (('P-51D-30-NA',3.335,.061,.378,.028),('NORTH AMERICAN',3.337,.015,.39,.024),
              ('MUSTANG',3.27,-.023,.25,.022),('N451MG',3.261,-.071,.219,.015))
    for text,q,h,w,d in labels:
        for patch in stencil(text,w,d,False,.0,.013):
            poly(s,'ink',[side(1,q+a,h+b,.0023) for a,b in patch])
    for row,n in enumerate((8,11,6)):
        for j in range(n):
            q = 3.153+j*.027
            h = -.099-.015*row
            body_seam(s,1,'ink',[(q,h),(q+.017,h)],.0043,.0022)
    for row in range(2):
        q0,q1,h0,h1 = 3.344,3.704,.259+.042*row,.301+.042*row
        surface(t,'ink',[[side(1,q,h,.0027) for q in seq(q0,q1,17)]
                         for h in seq(h0,h1,4)])
    for text,q,h,w,d in (('OLD CROW',3.525,.317,.271,.026),('N451MG',3.504,.276,.194,.021)):
        for patch in stencil(text,w,d,False):
            poly(t,'white',[side(1,q+a,h+b,.0043) for a,b in patch])
    assemble(weld(s),'data-block','Port data stencil and abbreviated two-colour tally')
    assemble(weld(t),'small-codes','Registration labels, access panels and wing-root fittings')
# Assembly: hull_joins
def hull_joins(root):
    s,t = batch(),batch()
    for k in SIDES:
        # Vertical frame laps and hoops. Keep the large graphics clear.
        seams = ((3.06,-.35,.267),(3.687,-.205,.26),(4.37,-.282,.337),
                 (5.173,-.231,-.375),(5.4,.415,.278),(5.522,-.173,-.385),
                 (6.702,.298,.562),(7.168,-.443,.472),(7.853,-.456,.471),
                 (8.178,-.36,.164),(8.501,-.313,.18),(8.759,-.281,.19),
                 (9.046,-.203,.181))
        for q,h0,h1 in seams:
            a = skin_angle(q,h0)
            if 7.304<q<8.115:
                a = max(a,-pi*.5+.629)
            b = min(skin_angle(q,h1),hood_cut(q)-.024)
            circular(s,k,'seam',q,a,b,.0019,.0014)
            n = max(5,ceil(abs(h1-h0)/.0356))
            for t0 in seq(a,b,n):
                p = on_skin(k,q+.011,t0,.0015)
                nail(s,'patch',p,(k*cos(t0),.0,sin(t0)),.0021)
        for q0,q1,z in ((2.954,4.535,-.174),(4.614,5.304,-.268),
                        (6.028,6.797,.47),(6.834,7.464,.41),(7.789,8.408,-.134),
                        (8.522,9.12,-.094),(7.19,7.874,-.344)):
            body_seam(s,k,'seam',[(q0,z),(q1,z)],.0021,.0017)
            for q in seq(q0+.019,q1-.019,max(5,ceil((q1-q0)/.046))):
                p = side(k,q,z+.012,.0019)
                nail(s,'patch',p,shell_normal(k,q,z),.0021)
        # Aft lifts and flush rectangular inspection covers.
        for q,h,w,d in ((8.342,-.015,.164,.186),(8.731,.026,.156,.158),
                        (7.976,.054,.107,.159),(3.056,-.064,.059,.042)):
            border = [(q+a,h+b) for a,b in fillet(w*.5,d*.5,.014,5)]
            body_seam(t,k,'pencil',border+border[:1],.0027,.0017)
            for i in SIDES:
                for j in SIDES:
                    quarter_turn(t,k,q+i*(w*.5-.012),h+j*(d*.5-.012),.0046)
        for x,z in ((8.598,-.031),(8.611,.101),(8.815,-.019),(3.109,-.15)):
            p,u,v = tangent_plane(k,x,z,.0025)
            n = u.cross(v)
            nail(t,'pencil',p,n,.0148,23)
            nail(t,'steel',p+.0007*n,n,.0133,23)
            countersink(t,'spun',p+.0014*n,n,.0064,True)
        for q in (6.13,6.427,6.992,7.403,7.83):
            a,b = .5*pi-.395,.5*pi-.016
            if q>7.:
                b = 1.385
            circular(s,k,'seam',q,a,b,.002)
            for w in seq(a,b,6):
                p = on_skin(k,q+.011,w,.0016)
                nail(s,'spun',p,(k*cos(w),.0,sin(w)),.0024)
        # Slim tail datum plate.
        p,u,v = tangent_plane(k,8.782,.155,.003)
        legend(t,'ink','414450',p,u,v,.077,.013,False)
    assemble(weld(s),'skin-laps','Sheet laps · frames, longerons and rivets')
    assemble(t,'access-covers','Aft access covers and screws')
# Assembly: antenna
def antenna(root):
    s = batch()
    z0 = dorsal(6.827,.0)[2]
    bead(s,'alloy',(.0,6.842,z0),(.043,.093,.022),28,14)
    rows = []
    for z in span(.0,((.018,4),(.498,12),(.576,8),(.601,8))):
        f = z/.601
        q = 6.838+.015*f
        w = .021-.012*f
        r = .048-.026*f
        b = 1.-.885*fade(z,.572,.601)
        rows.append([(w*sin(a)*(.86+.139*cos(a))*b,q-r*cos(a)*b,z0+z)
                     for a in seq(.0,tau,25)[:-1]])
    surface(s,'sheet',rows[:-4],True)
    surface(s,'cool',rows[-5:],True)
    poly(s,'bright',rows[-1])
    for k in SIDES:
        for q in (6.812,6.862):
            p = (.026*k,q,z0+.016)
            countersink(s,'spun',p,(k*.461,.0,1.),.0043,True)
        p = (.025*k,6.838,z0+.04)
        nail(s,'pencil',p,(k,.0,.0),.0047,13)
    assemble(s,'mast','Radio mast · tapered section and oval shoe')
# Assembly: tyres
def tyre_section(s,key,hub,small,profile):
    # Static bulge and an elliptical contact flat. The tread lands bear
    # weight, while the circumferential grooves remain open at the bottom.
    r0 = .154 if small else .3429
    half = .0618 if small else .1126
    ground = REAR_Z if small else MAIN_Z
    theta = seq(.0,tau,102 if small else 144)[:-1]
    rows = []
    for x,r,depth in profile:
        row = []
        for a in theta:
            y,z = r*r0*cos(a),r*r0*sin(a)
            f = fade(z,-.782*r0,-ground)
            delta = (1.+f*.038*abs(x))*half*x
            h = max(-ground+depth,z)
            row.append(wheelpoint(hub,delta,y,h))
        rows.append(row)
    surface(s,key,rows,True)

def tyres(root):
    for small in (False,True):
        hub = axle(1,small)
        s = batch()
        edge = .455 if small else .534
        side = [(.569,edge-.033),(.718,edge-.021),(.838,edge-.011),(.875,edge+.005),
             (.901,edge+.019),(.923,.593),(.949,.638),(.974,.689),(.994,.735),
             (1.,.781),(.999,.805),(.991,.856),(.966,.887),(.934,.912),
             (.883,.938),(.816,.96),(.749,.973),(.697,.981)]
        for k in SIDES:
            p = [(x*k,r,.0) for x,r in side]
            tyre_section(s,'sidewall',hub,small,p[::-1] if k>0 else p)
        tread = [(-.697,.981,.0),(-.608,.988,.0)]
        tracks = (-.381,.0,.381) if not small else (-.22,.22)
        for x in tracks:
            r = 1.-.034*x*x
            depth = .0034 if small else .0052
            tread.extend([(x-.046,r-.001,.0),(x-.034,r-.0016,.0003),
                          (x-.029,r-.0038,.0007),(x-.023,r-.009,.0015)])
            tyre_section(s,'rubber',hub,small,tread)
            groove = [tread[-1],(x-.019,r-.019,depth),(x+.019,r-.019,depth),
                      (x+.023,r-.009,.0015)]
            tyre_section(s,'void',hub,small,groove)
            tread = [groove[-1],(x+.029,r-.0038,.0007),(x+.034,r-.0016,.0003),
                     (x+.046,r-.001,.0)]
        tread.extend([(.608,.988,.0),(.697,.981,.0)])
        tyre_section(s,'rubber',hub,small,tread)
        for k in SIDES:
            a = .0618 if small else .1126
            d = .154 if small else .3429
            for u,r in ((.925,.597),(.966,.676),(.983,.694),(.989,.854),(.97,.876)):
                p = hub+Vector((k*a*u,.0,.0))
                torus(s,'badge',p,X,d*r,.00083 if small else .0014,80 if small else 120,6)
            if small:
                continue
            # Narrow raised moulding marks, balance spot and sidewall type.
            for i in range(76):
                t = i*tau/76
                r = .235
                p = wheelpoint(hub,k*.11,r*cos(t),r*sin(t))
                nail(s,'rubber',p,(k,.0,.0),.0017,6)
            for q,word in ((1.32,'NYLON'),(.174,'TYPE III')):
                for shape in stencil(word,.139,.015,False,.069):
                    face = []
                    for a,b in shape:
                        r = .269+b
                        t = q-k*a/.269
                        face.append(wheelpoint(hub,k*.1138,r*cos(t),r*sin(t)))
                    poly(s,'badge',face)
            for r,u in ((.207,.105),(.217,.1066)):
                nail(s,'cream',wheelpoint(hub,k*u,.0,-r),(k,.0,.0),.0035,11)
        if small:
            assemble(weld(s),'tail-tyre','Tailwheel · narrow tyre and contact patch',hub)
        else:
            main_repeat(s,'tyre','Main tyre · circumferential tread, beading and loaded contact')
# Assembly: main_rims
def main_rims(root):
    s,t = batch(),batch()
    hub = axle()
    circle = seq(.0,tau,104)[:-1]
    outer = [(.166*cos(a),.166*sin(a)) for a in circle]
    inner = [(.049*cos(a),.049*sin(a)) for a in circle]
    wheel_surface(s,hub,outer,inner)
    # Turned retaining lip, tyre seat, drop centre and dish.
    revolve(s,'rim',hub,X,[(-.085,.165),(-.096,.17),(-.098,.181),(-.096,.187),
          (-.092,.19),(-.088,.19),(-.084,.184),(-.077,.176),(.065,.176),
          (.082,.183),(.091,.188),(.095,.188),(.099,.186),(.1,.18),(.098,.176),
          (.091,.17),(.085,.167),(.083,.166)],104)
    revolve(s,'wheel',hub,X,[(.081,.05),(.093,.049),(.1,.047),(.106,.044),
          (.109,.039),(.112,.029),(.113,.011)],62,True)
    for dx,r,d,key in ((.098,.176,.0016,'bright'),(.1,.183,.0017,'rim'),
            (.09,.17,.0014,'wheel'),(.104,.044,.0013,'spun'),
            (.113,.035,.0014,'steel'),(.116,.022,.0018,'plug')):
        torus(s,key,hub+Vector((dx,.0,.0)),X,r,d,71 if r>.1 else 49,7)
    for dx,r,l,key in ((.112,.036,.006,'spun'),(.116,.029,.006,'wheel'),
                     (.121,.021,.009,'bright'),(.125,.018,.004,'wheel')):
        pin(s,key,hub+Vector((dx,.0,.0)),X,r,l,49,.0018)
    # Recessed backing, with a visible rim behind the ten hand holes.
    revolve(t,'plug',hub,X,[(-.079,.134),(-.071,.153),(-.046,.158),(.026,.158),
              (.035,.149),(.038,.126),(.039,.099),(.046,.082)],68,True)
    torus(t,'oxide',hub+Vector((.036,.0,.0)),X,.141,.0031,68,7)
    torus(t,'steel',hub+Vector((.039,.0,.0)),X,.086,.004,64,7)
    for i in range(10):
        a = tau*i/10
        p = wheelpoint(hub,.085,.08*cos(a),.08*sin(a))
        pin(t,'spun',p,X,.0053,.004,15,.001)
        pin(t,'steel',p+Vector((.003,.0,.0)),X,.0038,.004,6)
    # Balance valve with a rounded rubber stem.
    a = 2.578
    direction = Vector((.741,.529,-.411)).normalized()
    p = wheelpoint(hub,.074,.164*cos(a),.164*sin(a))
    pin(t,'rubber',p,direction,.0061,.027,17,.002)
    pin(t,'brass',p+.017*direction,direction,.0041,.014,10)
    pin(t,'boot',p+.023*direction,direction,.0051,.01,12,.0012)
    main_repeat(s,'wheel','Main wheel · open ten-window casting, dish and rolled rim')
    main_repeat(t,'wheel-inner','Wheel recess · brake bowl, valve and hub fittings')
# Assembly: brake_drums
def brake_drums(root):
    s = batch()
    hub = axle()
    for n in range(4):
        x = -.072-.0074*n
        pin(s,'steel' if n%2 else 'plug',hub+Vector((x,.0,.0)),X,.148,.007,70,.001)
    for j in range(9):
        a = tau*j/9
        p = wheelpoint(hub,-.097,.149*cos(a),.149*sin(a))
        pin(s,'wheel',p,X,.027,.017,17,.003)
        pin(s,'plug',p+Vector((-.009,.0,.0)),X,.008,.005,10)
        pin(s,'steel',p+Vector((-.012,.0,.0)),X,.005,.004,6)
    revolve(s,'strut',hub,X,[(-.128,.05),(-.125,.065),(-.119,.091),
        (-.115,.103),(-.104,.108),(-.091,.111),(-.083,.111)],64,True)
    for d,r,key in ((-.098,.116,'spun'),(-.114,.1,'steel'),(-.124,.06,'wheel')):
        torus(s,key,hub+Vector((d,.0,.0)),X,r,.0026,61,8)
    for j in range(8):
        a = tau*j/8.
        p = wheelpoint(hub,-.121,.078*cos(a),.078*sin(a))
        pin(s,'plug',p,X,.0083,.011,15)
        pin(s,'steel',p+Vector((-.005,.0,.0)),X,.0057,.009,6)
    pin(s,'plug',hub+Vector((-.133,.0,.0)),X,.047,.025,48,.002)
    pin(s,'wheel',hub+Vector((-.149,.0,.0)),X,.037,.021,42,.002)
    main_repeat(s,'wheel-drum','Inboard wheel · ribbed cast brake drum and axle bearing')
# Assembly: main_legs
def lower_leg(s,k):
    # A single curved fork curls inboard over each tyre and straightens
    # before the axle. The section relaxes from round to a flattened oval.
    low,high = strut_ends(k)
    profiles = ((.0,1.762,2.943,-1.136,.045,.044),(.112,1.76,2.925,-1.176,.046,.046),
        (.209,1.724,2.903,-1.191,.044,.043),(.292,1.682,2.889,-1.208,.041,.038),
        (.408,1.654,2.877,-1.257,.039,.033),(.597,1.644,2.86,-1.343,.038,.029),
        (.844,1.645,2.847,-1.503,.036,.027),(1.,1.642,MAIN_Q,MAIN_H,.039,.031))
    heights = seq(.0,1.,34)
    path = [Vector((k*loft(t,profiles),loft(t,profiles,2),loft(t,profiles,3))) for t in heights]
    rows = []
    for i,(p,t) in enumerate(zip(path,heights)):
        tangent = (path[min(34,i+1)]-path[max(0,i-1)]).normalized()
        v = tangent.cross(Vector(Y)).normalized()
        u = v.cross(tangent)
        r,w = loft(t,profiles,4),loft(t,profiles,5)
        exp0 = .858-.145*fade(t,.304,.557)
        rows.append([p+r*u*signpow(cos(a),exp0)+w*v*signpow(sin(a),exp0)
                     for a in seq(.0,tau,30)[:-1]])
    surface(s,'strut',rows,True)
    poly(s,'strut',rows[0],True)
    poly(s,'strut',rows[-1])
    bottom = axle(k)-Vector((k*.161,.0,.0))
    hinge_bolt(s,bottom,X,.044,.084,'strut','spun')
    pin(s,'brass',bottom-Vector((k*.046,.0,.0)),X,.023,.01,9,.001)
    pin(s,'spun',bottom-Vector((k*.053,.0,.0)),X,.014,.009,21,.001)
    hinge_bolt(s,low+Vector((.0,.017,.012)),X,.027,.123)
    bead(s,'strut',low+Vector((-.034*k,.0,.0)),(.046,.048,.042),19,12)

def main_legs(root):
    s = batch()
    for k in SIDES:
        a,b = strut_ends(k)
        w = (b-a).normalized()
        lower_leg(s,k)
        groups = ((-.014,.078,.045,'wheel'),(.018,.062,.048,'strut'),
                  (.072,.245,.033,'shock'),(.083,.096,.036,'chrome'),
                  (.22,.23,.039,'plug'),(.228,.263,.052,'wheel'),
                  (.258,.677,.048,'strut'),(.676,.739,.052,'wheel'),
                  (.738,.787,.048,'strut'),(.764,.79,.059,'spun'),
                  (.788,.835,.062,'green'))
        for u,v,r,key in groups:
            rod(s,key,a+w*u,a+w*v,r,34,.002)
        for h,r in ((.013,.046),(.07,.045),(.229,.053),(.253,.053),
                    (.658,.048),(.675,.052),(.74,.051),(.778,.059)):
            torus(s,'spun',a+w*h,w,r,.0021,34,7)
        hinge_bolt(s,b,X,.057,.216,'green','strut')
        # Lightened scissor links behind the polished cylinder.
        fore = a+.249*w+Vector((.0,.058,-.023))
        aft = a+.036*w+Vector((.0,.048,-.016))
        vertex = mix(fore,aft,.56)+Vector((.0,.134,-.036))
        for i in SIDES:
            dx = Vector((i*.019,.0,.0))
            lever(s,fore+dx,vertex+dx,.018,.009)
            lever(s,vertex+dx,aft+dx,.017,.009,'spun')
        for point in (fore,aft,vertex):
            hinge_bolt(s,point,X,.0148,.066,'spun')
        for f,point in ((.249,fore),(.036,aft)):
            rod(s,'strut',a+f*w,point,.021,17,.002)
        # The brake hose is clipped to the inside of the fork before
        # turning into the wheel bay. Leave a shadow gap to the sidewall.
        hub = axle(k)
        foot = hub+Vector((-k*.177,.078,.045))
        bend = a+Vector((-k*.084,.029,.012))
        top = a+.29*w+Vector((-k*.066,.022,.0))
        flexible(s,(foot,foot+Vector((-k*.028,.066,.0)),
                 bend+Vector((-k*.096,.145,-.161)),bend),.0058)
        flexible(s,(bend,bend+Vector((-k*.081,.042,.059)),
                 top+Vector((-k*.051,.01,-.034)),top),.0063)
        flexible(s,(top,top+.24*w,b+Vector((-k*.082,.026,-.109)),
                 b+Vector((-k*.146,.022,.0))),.0062)
        for h in (.282,.559,.761):
            p = a+w*h
            pin(s,'spun',p,w,.0506,.012,29)
            rod(s,'steel',p,p+Vector((-k*.073,.022,.0)),.0094,12,.001)
            pin(s,'plug',p+Vector((-k*.066,.022,.0)),w,.01,.012,11)
        for h in (.39,.483):
            p = a+w*h+Vector((-k*.047,-.021,.0))
            pin(s,'brass',p,X,.0056,.012,9)
    assemble(s,'main-struts','Main legs · curved forks, oleos, links and brake lines')
# Assembly: outer_guards
def outer_guards(root):
    s = batch()
    for k in SIDES:
        lines = span(.0,((.199,9),(.641,18),(.932,12),(.983,4),(1.,3)))
        grid = seq(.0,1.,15)
        outer = [[gear_surface(k,u,v) for u in grid] for v in lines]
        inside = [[gear_surface(k,u,v,-.011) for u in grid] for v in lines]
        surface(s,'green',inside,flip=k<0)
        for i,v in enumerate(lines[:-1]):
            tone = 'black' if .199<=v<.641 else 'white'
            if v>=.983:
                tone = 'silver'
            surface(s,tone,outer[i:i+2],flip=k>0)
        for j in (0,-1):
            surface(s,'bright',[outer[j],inside[j]],flip=(k>0)==(j==0))
            surface(s,'edge',[[a[j],b[j]] for a,b in zip(outer,inside)],flip=(k>0)==(j==0))
            u = .008 if j==0 else .992
            tube(s,'rim',[gear_surface(k,u,v,-.0012) for v in lines],.0025,7)
            u = .044 if j==0 else .956
            tube(s,'rib',[gear_surface(k,u,v,-.013) for v in lines],.0077,8)
        for v in (.066,.38,.617,.729,.875):
            tube(s,'rib',[gear_surface(k,u,v,-.0141) for u in grid],.0099,9)
            for u in (.109,.896):
                p = gear_surface(k,u,v,-.025)
                countersink(s,'steel',p,(-k,.0,.0),.0046,True)
        # Aluminium hem, paint stencil and locating screws at the toe.
        for u in seq(.017,.985,21):
            p = gear_surface(k,u,.985,.0013)
            countersink(s,'spun',p,(k,.0,.0),.0037)
        for patch in stencil('MAIN WHEEL  P-51D',.206,.0118,False):
            pts = [gear_surface(k,.481+k*a/.501,.954-z/.967,.0017) for a,z in patch]
            poly(s,'ink',pts)
        a,b = strut_ends(k)
        for v,f in ((.191,.652),(.516,.267),(.62,.136)):
            tip = gear_surface(k,.442,v,-.012)
            seat = mix(a,b,f)+Vector((k*.026,.0,.0))
            rod(s,'strut',seat,tip,.0133,14,.0017)
            hinge_bolt(s,tip-Vector((k*.017,.0,.0)),Y,.0121,.064)
            hinge_bolt(s,seat,Y,.013,.057)
            for sign in SIDES:
                edge = gear_surface(k,.442+.115*sign,v,-.014)
                rod(s,'spun',mix(seat,tip,.487),edge,.0089,11)
        for v in (.428,.602):
            p = gear_surface(k,.0,v,-.005)
            q = p+Vector((.0,-.03+.004*v,.0))
            rod(s,'strut',p,q,.011,12,.002)
            torus(s,'steel',q,X,.0099,.0039,18,7)
    assemble(s,'outer-doors','White guards · black bands, chrome hems and brackets')
# Assembly: main_bays
def well_box(s,k):
    xs = [v for v in chord_samples() if v>=WELL[0][0]]
    floor,rail = [],[]
    for x in xs:
        a,b = inside_well(x)
        floor.append([bay_skin(k,x,q,1.) for q in seq(a,b,16)])
        rail.append((x,a))
    for x in xs[::-1]:
        rail.append((x,inside_well(x)[1]))
    surface(s,'inner',floor,flip=k<0)
    rim = [[bay_skin(k,x,q,t) for x,q in rail] for t in (.0,.041,.291,.786,1.)]
    surface(s,'sheet',rim[:2],True,flip=k>0)
    surface(s,'green',rim[1:],True,flip=k>0)
    tube(s,'rib',rim[1],.0033,8,True)
    tube(s,'cup',rim[-1],.011,8,True)
    # Recessed channel at the rear of the pocket and its spot fasteners.
    for i in range(6,len(rail)-3,3):
        x,q = rail[i]
        a = 1 if i<len(xs) else -1
        p = Vector(bay_skin(k,x,q,.231))+Vector((.0,.002*a,.0))
        nail(s,'spun',p,(.0,a,.0),.0046,9)
    for x in (.328,.501,.732,.939,1.13,1.346,1.55,1.678,1.933):
        a,b = inside_well(x)
        for u,r,tone in ((.866,.014,'green'),(.913,.018,'rib')):
            tube(s,tone,[bay_skin(k,x,q,u) for q in seq(a+.003,b-.003,10)],r,8)
        for q,d in ((a,1),(b,-1)):
            base = Vector(bay_skin(k,x,q,.269))
            top = Vector(bay_skin(k,x,q,.897))
            leg = Vector((.0,d*.011,.0))
            rod(s,'rib',base+leg,top+leg,.0099,10)
            rod(s,'green',mix(base,top,.61)+leg,top+leg*3.5,.0131,11)
    for j in (.416,.635):
        path = []
        for x in seq(.219,1.64,27):
            a,b = inside_well(x)
            path.append(bay_skin(k,x,mix(a,b,j),.921))
        tube(s,'rib',path,.012,9)
    # Two small pivot cups at the closed top of the slot.
    point = strut_ends(k)[1]
    for u in SIDES:
        p = point+Vector((k*u*.094,.0,.009))
        q = Vector(bay_skin(k,abs(p.x),p.y,1.))
        block(s,'green',mix(p,q,.5),(.032,.134,q.z-p.z+.027),.009,.003)
        pin(s,'rib',p,X,.066,.031,29,.004)

def bay_routes(s,k):
    for i,h in enumerate((.58,.699,.793)):
        a = []
        for x in seq(.336,1.846,47):
            q = inside_well(x)[1]-.034
            a.append(Vector(bay_skin(k,x,q,h)))
        tube(s,'brass' if i==1 else 'wire',a,.0059,9)
        for j in (3,12,19,28,35,43):
            pin(s,'steel',a[j],a[j+1]-a[j-1],.0087,.016,13)
    # Keel journals, hinge pins, and a suspended bearing in the wheel bay.
    p = door_axis(k)
    for d in (-.041,.041):
        c = p+Vector((.0,d,.0))
        block(s,'olive',c+Vector((-k*.035,.0,-.006)),(.048,.018,.023),.004,.003)
        pin(s,'rib',c,Y,.015,.021,17,.002)
        pin(s,'wheel',c,Y,.008,.075,18,.001)
    c = rocker_axis(k)
    g = Vector((.0,-.049,.0))
    z = Vector(bay_skin(k,.462,c.y-.049,.958))
    block(s,'green',mix(z,c+g,.5),(.041,.043,z.z-c.z+.03),.008,.003)
    pin(s,'rib',c+g,Y,.021,.04,21,.002)
    pin(s,'steel',c+g*.471,Y,.008,.096,17,.001)
    point = strut_ends(k)[1]
    a = point-Vector((k*.036,.0,.066))
    b = Vector(bay_skin(k,1.098,3.296,.807))
    c = mix(a,b,.473)-Vector((.0,-.043,.047))
    rod(s,'spun',a,c,.02,17,.002)
    rod(s,'strut',b,c,.029,17,.003)
    hinge_bolt(s,c,Y,.025,.067)
    pin(s,'steel',mix(a,c,.556),c-a,.024,.029,17)
    flexible(s,(a,a+Vector((-k*.054,.092,-.041)),b+Vector((k*.113,.094,-.093)),b),.0093)
    for i in range(4):
        start = Vector(bay_skin(k,.699+.036*i,3.003,.517))
        stop = Vector(bay_skin(k,.786+.029*i,3.417,.904))
        flexible(s,(start,start+Vector((.0,.134,.0)),
                 stop+Vector((k*.039,.0,-.06)),stop),.0044,'hose' if i else 'wire')
    p = Vector(bay_skin(k,.505,3.148,.85))
    block(s,'rib',p,(.101,.093,.038),.011,.003)
    for u in SIDES:
        pin(s,'brass',p+Vector((k*u*.024,.0,-.019)),Z,.013,.028,6)

def main_bays(root):
    s,t = batch(),batch()
    for k in SIDES:
        well_box(s,k)
        bay_routes(s,k)
    # Single landing lamp at the edge of the port wheel pocket.
    center = Vector((.918,3.563,-.694))
    mount = Vector((.918,3.571,-.511))
    for u in SIDES:
        foot = mount+Vector((u*.079,0.,0.))
        ear = center+Vector((.071*u,.017,.009))
        rod(t,'strut',foot,ear,.007,12)
        pin(t,'spun',ear,X,.011,.019,12)
        pin(t,'gunmetal',foot,X,.014,.016,16,.001)
        peg = foot+Vector((u*.021,.0,.0))
        pin(s,'green',peg,X,.018,.016,16,.002)
        rod(s,'rib',peg,Vector(bay_skin(1,peg.x,peg.y,.967)),.009,12)
    landing_lamp(t,center,.068,(.064,-.913,-.404))
    assemble(weld(s),'main-bays','Recessed main bays · primer, ribs, braces and visible lines')
    obj = assemble(t,'landing-light','Port landing lamp · lens, reflector and brackets',mount)
    joint(obj,'hatch',X,-81.7)
# Assembly: inner_doors
def inner_doors(root):
    for k in SIDES:
        s = batch()
        steps_a = span(.0,((.269,9),(.817,16),(.948,7),(1.,7)))
        steps_b = seq(.0,1.,23)
        back = [[bay_frame(k,t,v,-.011) for v in steps_b] for t in steps_a]
        front = [[bay_frame(k,t,v,.0) for v in steps_b] for t in steps_a]
        surface(s,'green',front,flip=k>0)
        surface(s,'sheet',back,flip=k<0)
        for j in (0,-1):
            surface(s,'rim',[front[j],back[j]],flip=(k>0)==(j==0))
            surface(s,'alloy',[[a[j],b[j]] for a,b in zip(front,back)],flip=(k>0)==(j==0))
        for v in (.063,.937):
            tube(s,'rib',[bay_frame(k,t,v,.003) for t in steps_a if t>.047],.009,9)
            for t in seq(.059,.933,18):
                p = bay_frame(k,t,v+.024*(.5-v),.0093)
                nail(s,'spun',p,(k,.0,.0),.0037,8)
        for t in (.061,.932):
            tube(s,'green',[bay_frame(k,t,v,.011) for v in steps_b[1:-1]],.0137,11)
            for v in seq(.052,.948,14):
                p = bay_frame(k,t,v,.024)
                countersink(s,'steel',p,(k,.0,.0),.0039)
        # Deep pressed reinforcement with a wide exposed aluminium pan.
        for v0,v1,key,rise in ((.159,.571,'bright',.039),(.674,.794,'rib',.027)):
            rows = []
            for t in seq(.122,.887,33):
                g = fade(t,.123,.207)*fade(t,.886,.817)
                row = []
                for j in seq(.0,1.,17):
                    h = .0016+rise*g*fade(j,.0,.21)*fade(j,1.,.78)
                    v = mix(v0,v1,j)+(.076 if v1<.6 else .018)*(1.-g)*(.5-j)
                    row.append(bay_frame(k,t,v,h))
                rows.append(row)
            surface(s,key,rows,flip=k>0)
            for j in (0,-1):
                tube(s,'spun' if v1<.6 else 'green',[row[j] for row in rows],.0027,7)
        for v in (.181,.569):
            for t in seq(.203,.792,8):
                p = bay_frame(k,t,v,.0073)
                countersink(s,'steel',p,(k,.0,.0),.0042,True)
        for t in (.113,.271,.817):
            p = bay_frame(k,t,.854,.024)
            bead(s,'rib',p,(.027,.023,.021),17,11)
            pin(s,'spun',p+Vector((k*.027,.0,.0)),X,.009,.017,12)
        # Two bearings slide over the fixed centreline pins.
        axis = door_axis(k)
        for d in (-.013,.013):
            p = axis+Vector((.0,d,.0))
            revolve(s,'olive',p,Y,[(-.009,.009),(-.009,.015),(.009,.015),
                                   (.009,.009),(-.009,.009)],20)
            c = bay_frame(k,.052,.49,.008)
            c.y = p.y
            elbow = open_door(k,.205,p.y,-.761)
            rod(s,'green',mix(p,elbow,.216),elbow,.0065,14,.001,.009)
            rod(s,'green',elbow,c,.009,14,.001,.008)
            pin(s,'green',elbow,Y,.0096,.016,13,.002)
        # Crank journals sit above the outboard face of the raised cover.
        mount = door_knuckle(k)
        for d in (-.03,.03):
            p = mount+Vector((.0,d,.0))
            pin(s,'rib',p,Y,.019,.013,21,.001)
            c = bay_frame(k,.128,.762,.006)
            c.y = p.y
            rod(s,'green',p,c,.0112,12,.001,.0128)
        pin(s,'steel',mount,Y,.0078,.081,17)
        for u in (.134,.846):
            tube(s,'seam',[bay_frame(k,t,u,-.0122) for t in steps_a],.0015,7)
        door = assemble(weld(s),'inner-doors',named(k)+' inner cover · alloy pan, pressings and hinges',axis)
        joint(door,'hatch',Y,-k*DOOR_SWING)
# Assembly: trailing_gear
def trailing_gear(root):
    hub = axle(1,True)
    s,t = batch(),batch()
    for k in SIDES:
        axis = Vector((k,.0,.0))
        revolve(s,'wheel',hub,axis,[(.0,.064),(.036,.065),(.043,.072),(.047,.073),
                 (.05,.068),(.049,.059),(.041,.053),(.038,.049),(.038,.024),
                 (.042,.022),(.045,.014)],54,True)
        torus(s,'rim',hub+axis*.049,axis,.064,.0031,52,7)
        torus(s,'spun',hub+axis*.039,axis,.037,.0015,46,7)
        pin(s,'plug',hub+axis*.045,axis,.025,.012,23,.002)
        for a in seq(.0,tau,6)[:-1]:
            p = wheelpoint(hub,k*.041,.047*cos(a),.047*sin(a))
            pin(s,'steel',p,axis,.0041,.005,9,.0006)
    pivot = Vector((.0,7.582,-.405))
    center = hub+Vector((.086,.0,.0))
    heel = Vector((.085,7.631,-.491))
    post = Vector((.0,7.532,-.182))
    hinge_bolt(t,hub,X,.021,.194)
    hinge_bolt(t,center,X,.028,.039)
    # Single-sided curved caster and a dark dust boot.
    outside = bezier(pivot,pivot+Vector((.063,.0,-.005)),
                     heel+Vector((-.007,-.019,.041)),heel,13)
    tube(t,'strut',outside,.023,18)
    rod(t,'wheel',heel,center,.0181,22,.003,.0156)
    rod(t,'strut',pivot,post,.031,24,.003)
    for i in range(10):
        p = mix(pivot,post,(i+1)*.067)
        torus(t,'rubber',p,post-pivot,.034+.004*sin(i*.431),.0058,22,8)
    pin(t,'steel',mix(pivot,post,.658),post-pivot,.042,.023,22,.0018)
    p = pivot+Vector((.0,.014,.014))
    pin(t,'strut',p,X,.031,.142,18,.003)
    hinge_bolt(t,post,X,.041,.248,'green','steel')
    leg = Vector((.0,7.914,-.155))
    linkage(t,'strut',leg,mix(pivot,post,.423),.0145)
    hinge_bolt(t,leg,X,.023,.196,'rib')
    assemble(s,'tail-wheel','Tail hub · rolled rims, cap and axle')
    assemble(t,'tail-fork','Tailwheel yoke · curved caster, gaiter and braces')
# Assembly: tail_bay
def tail_bay(root):
    s,t = batch(),batch()
    qs = seq(7.304,8.115,28)
    for k in SIDES:
        rows,roof = [],[]
        rim = [Vector(on_skin(k,q,-.5*pi+.618)) for q in qs]
        for p in rim:
            top = Vector((p.x*.858,p.y,-.121))
            rows.append([p,top])
            # Match both end caps to the shallow ridge on the centreline.
            # Reuse all 22 points on each half of the transverse seam.
            roof.append([top.lerp(Vector((.0,p.y,-.117)),t)
                         for t in seq(.0,1.,21)])
        surface(s,'green',rows,flip=k<0)
        surface(s,'inner',roof,flip=k<0)
        for j in (0,-1):
            q = qs[j]
            edge = []
            for i,a in enumerate(seq(.0,.618,21)):
                p = Vector(on_skin(k,q,a-.5*pi))
                edge.append([p,roof[j][-1-i]])
            # Face into the well at both ends, looking aft then forward.
            surface(s,'inner',edge,flip=(k>0)!=(j==0))
        tube(s,'spun',rim,.004,9)
        for q in (7.392,7.621,7.872,8.048):
            x,y,h = on_skin(k,q,-.5*pi+.618)
            rod(s,'rib',(x*.852,q,-.128),(x*.968,q,h+.011),.01,9)
            rod(s,'rib',(x*.857,q,-.126),(.0,q,-.122),.009,9)
        # Outer door returns down alongside the partly visible boot.
        skin,inner = [],[]
        for q in seq(7.335,8.038,24):
            x,y,z = on_skin(k,q,-.5*pi+.618)
            depth = .099+.011*fade(q,7.835,7.354)
            line = []
            for u in seq(.0,1.,11):
                line.append(Vector((x+k*(.012*sin(pi*u)+.026*u),q-.024*u,z-depth*u)))
            skin.append(line)
            inner.append([p-Vector((k*.007,.0,.0)) for p in line])
        surface(s,'skin',skin,flip=k<0)
        surface(s,'green',inner,flip=k>0)
        for j in (0,-1):
            surface(s,'edge',[skin[j],inner[j]],flip=(k<0)==(j==0))
            surface(s,'rim',[[a[j],b[j]] for a,b in zip(skin,inner)],flip=(k<0)==(j==0))
            tube(t,'bright',[r[j] for r in skin],.003,7)
        for row in skin[2:-2:2]:
            p = row[-2]+Vector((k*.0012,.0,.0))
            nail(t,'steel',p,(k,.0,.0),.0021)
        for j in (4,18):
            p = inner[j][1]
            pin(t,'steel',p,Y,.0091,.041,12,.001)
            rod(t,'spun',p,Vector((p.x*.427,p.y,-.278)),.0068,12)
        # Short tapered fairing just behind the pocket.
        outline = [(k*.009,8.196,-.39),(k*.012,8.279,-.556),
                   (k*.006,8.297,-.549),(k*.012,8.269,-.39)]
        poly(t,'sheet',outline,k<0)
        tube(t,'alloy',outline,.0034,9)
    bead(t,'skin',(.0,8.231,-.398),(.028,.084,.017),20,13)
    assemble(weld(s),'tail-well','Tailwheel pocket · liner, hanging doors and folded edges')
    assemble(t,'tail-trim','Tailwell · fittings and short rear vent')

# Assembly: cockpit_bay
def cockpit_bay(root):
    s = batch()
    q0,q1 = 3.104,5.859
    # Pressed frames, lining panels and two runs of riveted angle.
    stations = span(q0,((3.194,5),(3.309,8),(3.871,18),(4.561,13),(5.451,17),
                        (5.668,8),(5.736,7),(5.768,12),(q1,6)))
    for k in SIDES:
        wallrows = []
        for q in stations:
            z = arch(q)-.004
            row = [cabin_wall(k,q,h) for h in steps(-.343,z,28)]
            row.append(Vector(rim(q,k,-.002)))
            wallrows.append(row)
        surface(s,'inner',wallrows,flip=k<0)
        for i,q in enumerate((3.222,3.509,3.705,3.973,4.260,4.527,4.798,5.106,5.429,5.652)):
            z = arch(q)-.031
            sections = [(-.027,-.001),(-.025,.003),(-.017,.003),(-.012,.018),(-.009,.021),
                        (.009,.021),(.012,.018),(.017,.003),(.025,.003),(.027,-.001)]
            rails = [[cabin_wall(k,q+d,h,r) for d,r in sections] for h in seq(-.329,z,23)]
            surface(s,'olive',rails,flip=k>0)
            for h in seq(-.236,z-.016,7):
                p = cabin_wall(k,q,h,.0216)
                normal = -shell_normal(k,q,h)
                countersink(s,'rib',p,normal,.0043)
        for j,z in enumerate((-.179,.051,.254)):
            rows = []
            for q in stations:
                offsets = ((-.021,-.001),(-.018,.018),(-.012,.023),(.009,.024),(.011,.028),
                           (.018,.028),(.018,.023),(.016,.018),(.021,-.001))
                rows.append([cabin_wall(k,q,z+h,d) for h,d in offsets])
            surface(s,'green',rows,flip=k<0)
            for q in seq(3.387,5.641,47):
                countersink(s,'rib',cabin_wall(k,q,z,.0248),-shell_normal(k,q,z),.0036,True)
        # Elbow pads at the top edge with small radius ends.
        for a,b in ((3.887,4.218),(4.238,4.791),(4.814,5.053)):
            r = []
            for q in steps(a,b,16):
                f = .63+.37*fade(q,a,a+.026)*fade(q,b,b-.026)
                r.append([cabin_wall(k,q,arch(q)-.049+f*z,.019+f*d)
                          for z,d in fillet(.024,.016,.008,2)])
            surface(s,'leather',r,True,flip=k>0)
            poly(s,'leather',r[0],k<0)
            poly(s,'leather',r[-1],k>0)
    for q in (q0,q1):
        rows = []
        for h in steps(-.343,arch(q)-.0009,37):
            a,b = [side(k,q,h,-.006) for k in SIDES]
            rows.append([a,b])
        surface(s,'inner',rows,flip=q==q0)
    # Exposed plywood under the pedal bars and ribbed anti-slip mats.
    rows = [[side(k,q,-.321,-.008) for k in SIDES] for q in stations]
    surface(s,'olive',rows)
    for k in SIDES:
        block(s,'hide',(k*.162,4.031,-.319),(.321,1.648,.018),.007,.001)
        block(s,'runner',(k*.17,3.851,-.309),(.238,.624,.007),.017,.001)
        for i in range(15):
            x = k*(.067+.0148*i)
            rod(s,'mat',(x,3.577,-.306),(x,4.129,-.306),.0025,6)
        for q in (3.43,3.633,4.031,4.318):
            for x in (.019,.311):
                countersink(s,'brass',(k*x,q,-.3089),Z,.0056,True)
        rod(s,'gunmetal',(k*.301,3.398,-.261),(k*.301,4.924,-.261),.018)
        rod(s,'spun',(k*.282,3.398,-.247),(k*.282,4.924,-.247),.0056)
        for q in seq(3.591,4.533,5):
            pin(s,'olive',(k*.301,q,-.261),Y,.024,.038,14,.002)
            block(s,'olive',(k*.307,q,-.285),(.047,.035,.057),.006,.002)
    # Pedal cages ahead of the panel.
    rod(s,'steel',(-.303,3.452,-.197),(.303,3.452,-.197),.019)
    for k in SIDES:
        x = k*.136
        for u in (-.046,.046):
            a,b = (x+u,3.452,-.197),(x+u,3.564,-.099)
            rod(s,'rib',a,b,.012,10,.002,.009)
            hinge_bolt(s,a,X,.025,.027,'olive')
        c = Vector((x,3.564,-.099))
        up = Vector((0.,-.273,.962))
        rod(s,'spun',c-.076*Vector(X),c+.076*Vector(X),.013)
        slab(s,'seat',c+up*.021,X,up,fillet(.069,.059,.009),
             [[(t+u,v) for u,v in fillet(.011,.041,.006,2)] for t in (-.041,.0,.041)],.007)
        for h in (-.031,.078):
            rod(s,'mat',c+up*h-.067*Vector(X),c+up*h+.067*Vector(X),.009,12,.002)
    assemble(weld(s),'cockpit','Forward well, pedal cages, structural frames and floor')

# Assembly: flight_panel
def flight_panel(root):
    s = batch()
    rim_x = seq(-.308,.308,84)
    roof = []
    end = []
    for x in rim_x:
        a,b = 3.201,3.775
        for j in range(16):
            mid = .5*(a+b)
            if rim(mid)[0]<abs(x)+.017:
                a = mid
            else:
                b = mid
        start = Vector((x,b,arch(b)-.009))
        p = cowl_edge(x)
        end.append(p)
        row = [mix(start,p,t)+Vector((0.,.0,.021*sin(pi*t)*fade(abs(x),.271,.082))) for t in seq(.0,1.,23)]
        roof.append(row)
    surface(s,'panel',roof,flip=True)
    tube(s,'rubber',end,.0164,14)
    tube(s,'stitch',[p+Vector((0.,.006,.0152)) for p in end],.0012,7)
    for k in SIDES:
        tube(s,'mat',[p+Vector((k*.004,.0,-.014)) for p in roof[-1 if k>0 else 0]],.014,12)
        # Short reading lamp on its curved arm.
        c = Vector((k*.227,3.803,.467))
        d = Vector((-k*.429,.247,-.639)).normalized()
        tube(s,'panel',bezier((k*.264,3.758,.416),(k*.266,3.795,.439),
                              (k*.257,3.794,.514),c),.007)
        revolve(s,'bakelite',c,d,[(-.024,.009),(-.021,.017),(-.016,.021),
                                   (.001,.023),(.011,.025),(.016,.029),(.023,.029)],24,True)
        pin(s,'brass',c+d*.024,d,.022,.003)
        pin(s,'cream',c+d*.026,d,.018,.002)
    panel = [(v.x,v.z) for v in end]+[(.326,.271),(.326,.062),(.306,.019),
        (.128,.019),(.105,-.072),(-.105,-.072),(-.128,.019),(-.306,.019),
        (-.326,.062),(-.326,.271)]
    slab(s,'panel',(.0,3.768,.0),X,Z,panel,[],.042)
    mid = [(-.137,.417),(-.137,.266),(-.108,.216),(-.108,.109),(.108,.109),
           (.108,.216),(.137,.266),(.137,.417)]
    slab(s,'bakelite',(.0,3.797,.0),X,Z,mid,[],.014)
    tube(s,'spun',[(x,3.805,z) for x,z in mid],.0018,8,True)
    for k in SIDES:
        for x,z in ((.125,.402),(.123,.281),(.096,.135),(.259,.36),(.305,.253),(.289,.042)):
            p = (x*k,3.8054 if x<.14 else 3.7896,z)
            countersink(s,'plug',p,Y,.0056,True)
        for i,z in enumerate((.352,.226,.098)):
            p = Vector((k*.265,3.791,z))
            pin(s,'gunmetal',p,Y,.015,.006,18,.002)
            key = ('darkred' if i==2 else 'ochrestore' if i==0 else 'bakelite')
            pin(s,key,p+Vector((0.,.012,0.)),Y,.009,.021,22,.002)
            torus(s,'chrome',p+Vector((.0,.004,.0)),Y,.012,.0013,19,6)
        decal(s,(k*.191,3.7903,.149),(-1.,0.,0.),Z,.063,.016,2)
    block(s,'bakelite',(.0,3.798,.012),(.191,.149,.019),.016,.005,(X,Z,Y))
    for i in range(6):
        x = -.074+.0296*i
        pin(s,'steel',(x,3.812,.043),Y,.0096,.013,10,.0015)
        rod(s,'chrome',(x,3.813,.043),(x,3.836,.031+.012*(i%2)),.0023,8)
        bead(s,'bakelite',(x,3.836,.031+.012*(i%2)),(.004,.004,.005),10,6)
        decal(s,(x,3.809,.068),(-1.,0.,0.),Z,.018,.005,1)
    for k in SIDES:
        for i in range(2):
            p = Vector((k*(.021+.042*i),3.808,-.013))
            pin(s,'wheel',p,Y,.017,.009,15,.001)
            pin(s,'bakelite',p+Vector((0.,.021,0.)),Y,.014,.033,24,.003)
            tube(s,'cream',[(p.x-.003,3.847,-.016),(p.x+.009,3.847,-.009)],.0011,6)
    decal(s,(.0,3.809,-.042),(-1.,0.,0.),Z,.123,.017,2)
    decal(s,(.0,3.7902,.575),(-1.,0.,0.),Z,.128,.024,3)
    block(s,'void',(.0,3.792,.530),(.181,.042,.008),.005,.002,(X,Z,Y))
    legend(s,'cream','N451MG',(.0,3.7968,.531),(-1.,.0,.0),Z,.119,.021,False)
    for x in (-.08,.08):
        countersink(s,'brass',(x,3.7968,.531),Y,.0043,True)
    assemble(s,'instrument-panel','Shaped coaming, lamps, data plate and switch row')

# Assembly: gauges
def gauges(root):
    s = batch()
    clear = batch()
    instruments = [
        (.066,.347,.0426,'course'),(-.065,.347,.0521,'level'),
        (.061,.222,.0494,'speed'),(-.060,.222,.0494,'altitude'),
        (.124,.461,.0376,'turn'),(-.133,.458,.0298,'coolant'),
        (.191,.347,.0446,'pressure'),(.190,.226,.0443,'rpm'),
        (.175,.085,.0384,'oil'),(-.184,.367,.0376,'clock'),
        (-.1915,.268,.0437,'vacuum'),(-.181,.085,.036,'volts'),
        (-.213,.188,.0218,'hours'),(.049,.456,.0263,'fuel'),
        (-.063,.456,.0283,'temp'),(-.005,.456,.0193,'fuel')]
    u,v,w = -Vector(X),Vector(Z),Vector(Y)
    for j,(x,z,r,kind) in enumerate(instruments):
        c = Vector((x,3.805 if j<4 else 3.790,z))
        # The four corner screws sit outside the rounded bezel.
        block(s,'bakelite',c+w*.003,(2.226*r,2.226*r,.009),.32*r,.002,(u,v,w),3)
        for k in SIDES:
            for b in SIDES:
                countersink(s,'steel',c+u*k*r*.902+v*b*r*.902+w*.0082,w,r*.084,True)
        ring = [(.004,1.026),(.008,1.032),(.012,1.01),(.017,.986),(.019,.925),
                 (.019,.885),(.017,.848),(.011,.84)]
        revolve(s,'panel' if j%2 else 'gunmetal',c,Y,[(a,b*r) for a,b in ring],52)
        torus(s,'steel',c+w*.018,Y,.914*r,.019*r,44,6)
        pin(s,'dial',c+w*.009,Y,.854*r,.005,46)
        p = c+w*.01188
        lens = [[c+w*(.0173+.0017*(1.-rr*rr))+(u*cos(t)+v*sin(t))*r*.839*rr
                 for t in seq(.0,tau,42)[:-1]] for rr in (1.,.76,.46,.157)]
        surface(clear,'clear',lens,True)
        poly(clear,'clear',lens[-1])
        if kind=='level':
            for k,tint in ((0,'mirror'),(1,'hide')):
                poly(s,tint,[p+(u*cos(t)+v*sin(t))*r*.734 for t in seq(pi*k,pi*(k+1),24)])
            tube(s,'cream',[p+w*.0006+t*r*u for t in (-.727,.727)],.0008,7)
            tube(s,'cream',[p+w*.0019+r*(u*x0+v*z0) for x0,z0 in
                            ((-.51,.047),(-.15,.047),(0.,-.104),(.15,.047),(.51,.047))],.0018,9)
            tube(s,'spun',[p+w*.002+(u*cos(t)+v*sin(t))*r*.632 for t in seq(3.61,5.77,20)],.0033,10)
            for t in seq(.736,2.405,8):
                tube(s,'cream',[p+w*.001+(u*cos(t)+v*sin(t))*r*rr for rr in (.673,.806)],.0009,6)
            continue
        if kind=='turn':
            for k in SIDES:
                tube(s,'cream',[p+w*.0011+k*r*.076*u+t*r*v for t in (-.52,.605)],.0014,7)
            tube(s,'cream',[p+w*.0014+(u*cos(t)+v*sin(t))*r*.628 for t in seq(4.03,5.398,18)],.0023)
            bead(s,'darkred',p+w*.0014-v*.61*r,(.0037,.0021,.0037),14,9)
        interval_count = 10 if kind not in ('clock','course') else 12
        a,b = (-2.43,2.43) if interval_count==10 else (.0,tau)
        n = interval_count*5
        for i,t in enumerate(seq(a,b,n)):
            if interval_count==12 and i==n:
                continue
            ax = u*sin(t)+v*cos(t)
            bx = u*cos(t)-v*sin(t)
            width = (.024 if i%5==0 else .009)*r
            bot = r*(.647 if i%5==0 else .723)
            color = 'red' if i>=n-3 and interval_count==10 else 'cream'
            poly(s,color,[p+ax*height+bx*side0 for side0,height in
                         ((-width,bot),(width,bot),(width,r*.809),(-width,r*.809))])
            if i%5==0 and r>.034 and kind!='turn':
                txt = str(i//5)
                if kind=='course':
                    txt = ('N','3','6','E','12','15','S','21','24','W','30','33')[i//5]
                legend(s,'cream',txt,p+ax*(r*.534),u,v,len(txt)*r*.104,r*.137,False)
        if kind!='turn':
            legend(s,'cream',kind.upper(),p-r*.274*v,u,v,.48*r,.095*r,False)
            # Nonfunctional pointers. The hub and needle both have depth.
            angle = -2.169+.39*(j%6)
            if kind=='clock':
                angle = .796
            ax = u*sin(angle)+v*cos(angle)
            bx = u*cos(angle)-v*sin(angle)
            poly(s,'cream',[p+w*.00136+r*(bx*t+ax*zeta) for t,zeta in
                            ((-.052,-.169),(.052,-.169),(.024,.632),(.0,.749),(-.024,.632))])
            if kind in ('clock','altitude','pressure'):
                t = angle-1.211
                tube(s,'stitch',[p+w*.00198+r*i*(u*sin(t)+v*cos(t)) for i in (-.15,.496)],r*.026,7)
        pin(s,'steel',p+w*.00185,Y,.112*r,.0038,18,.0006)
        pin(s,'bakelite',p+w*.00369,Y,.061*r,.0013,12)
    assemble(s,'instruments','Individual dial plates · numerals, indices, pointers and bezels')
    assemble(clear,'instrument-lenses','Convex gauge lenses')

# Assembly: bucket_seat
def bucket_seat(root):
    s = batch()
    # Telescoping seat rack and the two folded edge channels.
    for k in SIDES:
        rod(s,'green',(k*.166,4.166,-.267),(k*.166,4.789,-.267),.024,18,.003)
        for q in (4.227,4.527,4.737):
            block(s,'cup',(k*.166,q,-.286),(.061,.048,.051),.008,.003)
            pin(s,'wheel',(k*.166,q,-.228),Z,.018,.078,18,.003)
            hinge_bolt(s,(k*.166,q,-.203),X,.017,.051,'seat')
        rod(s,'olive',(k*.155,4.709,-.235),(k*.155,4.841,.475),.017,22,.002)
        rod(s,'steel',(k*.155,4.718,-.189),(k*.155,4.861,.512),.009,20)
        for h in (-.13,.168,.405):
            q = seat_height(h)
            rod(s,'olive',(k*.155,q+.012,h),(k*.155,q+.121,h),.023,16,.004)
            hinge_bolt(s,(k*.155,q+.108,h),X,.018,.048,'olive')
    # A continuous flared shell wraps both thighs up to the shoulder.
    stations = [(-.186,.184,.352,.061),(-.172,.207,.401,.085),(-.139,.215,.425,.122),
                (-.08,.222,.401,.119),(.013,.223,.319,.105),(.084,.224,.217,.072),
                (.163,.223,.134,.044),(.348,.211,.085,.038),(.423,.191,.066,.032),
                (.474,.164,.043,.024),(.487,.137,.036,.021)]
    levels = span(-.186,((-.136,9),(-.04,7),(.16,14),(.36,10),(.463,7),(.487,6)))
    outer,inner = [],[]
    for z in levels:
        w,depth,curve = [loft(z,stations,j) for j in (1,2,3)]
        q = seat_height(z)
        row = []
        for k in SIDES:
            a = [(k*x,q-curve*(x/w)**2,z) for x in seq(.0,w-.028,8)]
            a += [(k*(w-.028+.028*sin(t)),q-curve*((w-.028)/w)**2-.024*(1.-cos(t)),z)
                  for t in seq(.0,pi*.5,7)[1:]]
            a += [(k*(w+.007*sin(f*pi)),mix(a[-1][1],q-depth,f),z)
                  for f in seq(.0,1.,6)[1:]]
            row += a[1:] if k>0 else a[::-1]
        outer.append(row)
        inner.append([(x*(1.-.006/w),y-.006,z) for x,y,h in row])
    surface(s,'seat',outer,flip=True)
    surface(s,'green',inner)
    for j in (0,-1):
        tube(s,'olive',[row[j] for row in outer],.0082,10)
        surface(s,'rib',[[a[j],b[j]] for a,b in zip(outer,inner)],flip=j==0)
        surface(s,'rib',[outer[j],inner[j]],flip=j<0)
    poly(s,'olive',outer[0])
    tube(s,'olive',outer[-1],.007,10)
    frame = [(x,4.388+y,-.179) for x,y in fillet(.193,.206,.061,7)]
    extrude(s,'cup',frame,(.0,.0,.023))
    for k in SIDES:
        for q in (4.244,4.365,4.487):
            countersink(s,'steel',(k*.189,q,-.188),(.0,.0,-1.),.006)
    # Cushion profiles carry a less regular crease along the lower seam.
    rows = []
    for z,w,l,r in ((-.163,.169,.152,.037),(-.151,.185,.172,.045),(-.136,.191,.182,.049),
                    (-.124,.195,.185,.051),(-.117,.194,.184,.052),(-.098,.186,.179,.051),
                    (-.087,.168,.167,.053),(-.081,.147,.144,.047),(-.084,.091,.077,.035),(-.088,.036,.03,.015)):
        rows.append([(x,4.374+q,z+.006*sin(x*19.+q*7.)) for x,q in fillet(w,l,r,9)])
    surface(s,'canvas',rows,True)
    poly(s,'canvas',rows[0],True)
    poly(s,'canvas',rows[-1])
    tube(s,'hide',rows[3],.0032,8,True)
    back = []
    for z,w,r in ((-.107,.14,.044),(-.074,.175,.048),(.074,.181,.052),
                  (.22,.181,.047),(.343,.171,.041),(.394,.152,.037),(.421,.111,.031)):
        back.append([(x,seat_height(z)-.071+d-.021*(x/w)**2,z)
                     for x,d in fillet(w,r,min(.025,r*.66),8)])
    surface(s,'canvas',back,True)
    poly(s,'canvas',back[0],True)
    poly(s,'canvas',back[-1])
    for k in SIDES:
        tube(s,'hide',[(k*(w-.004),seat_height(z)-.101,z)
                       for z,w in ((-.088,.155),(-.067,.172),(.07,.182),(.222,.18),
                                   (.339,.172),(.398,.149),(.421,.111))],.0035,9)
        for h,w in ((.016,.085),(.153,.083),(.293,.078)):
            p = Vector((k*w,seat_height(h)-(.128 if h<.22 else .122),h))
            pin(s,'hide',p,Y,.013,.012,20,.002)
            countersink(s,'leather',p-Vector((0.,.0067,0.)),(.0,-1.,.0),.009,True)
    assemble(s,'pilot-seat','Formed pilot bucket, twin guide tubes and canvas cushions')

# Assembly: head_cushion
def head_cushion(root):
    s = batch()
    n = Vector((.0,-1.,.188)).normalized()
    up = Vector((.0,.188,1.)).normalized()
    origin = Vector((.0,seat_height(.499)+.057,.499))
    ring = [(-.19,-.184),(.19,-.184),(.19,.017),(.128,.164),(.092,.198),(.062,.206),
            (-.062,.206),(-.092,.198),(-.128,.164),(-.19,.017)]
    holes = [[(u+k*.14,v+.005) for u,v in fillet(.027,.014,.009,5)] for k in SIDES]
    slab(s,'inner',origin,X,up,ring,holes,.014)
    for k in SIDES:
        for h,x in ((.017,.108),(.09,.135),(-.056,.168)):
            a = origin+Vector((k*x,0.,0.))+up*h
            hinge_bolt(s,a,n,.0087,.024,'steel')
    # Rolled bead between the headrest pad and the darker rear shell.
    c = origin+.116*up
    block(s,'bakelite',c+n*.019,(.218,.165,.044),.055,.009,(X,up,n),7)
    rows = []
    for depth,x,y,r in ((.037,.097,.069,.034),(.044,.104,.073,.039),
                        (.062,.104,.072,.039),(.078,.096,.067,.038),(.091,.081,.058,.035),
                        (.097,.066,.046,.028),(.099,.039,.022,.015)):
        rows.append([c+Vector((u,0.,0.))+up*v+n*depth for u,v in fillet(x,y,r,10)])
    surface(s,'leather',rows,True)
    poly(s,'leather',rows[0],True)
    poly(s,'leather',rows[-1])
    tube(s,'hide',rows[2],.0026,9,True)
    tube(s,'stitch',rows[3],.0007,7,True)
    block(s,'cup',c-n*.016,(.166,.106,.021),.021,.004,(X,up,n))
    for k in SIDES:
        for j in SIDES:
            p = c+Vector((k*.069,.0,.0))+up*.039*j-n*.0277
            countersink(s,'steel',p,-n,.0044,True)
    decal(s,c-n*.028,-Vector(X),up,.095,.033,4)
    assemble(s,'headrest','Low shoulder shield, rolled leather pad and hardware')

# Assembly: harness
def harness(root):
    # Interpolated longitudinal seams let each strap follow a different
    # route down the empty seat. Shallow camber keeps webbing off the pad.
    s = batch()
    for k in SIDES:
        d = .019*k
        rails = [(0.,.139,4.869,.467),(.085,.139,4.778,.503),(.156,.14,4.684,.512),
                 (.213,.147,4.609,.489),(.28,.147,4.562,.406),(.374,.144+d*.35,4.535,.261),
                 (.488,.138+d*.21,4.508,.121),(.567,.121+d*.31,4.494,.024),
                 (.629,.102+d*.47,4.470,-.039),(.707,.082+d*.32,4.418,-.067),
                 (.846,.067+d*.7,4.340,-.066),(1.,.083+d*.63,4.295+d,-.059)]
        chain = [Vector((k*loft(f,rails),loft(f,rails,2),loft(f,rails,3)))
                 for f in seq(.0,1.,96)]
        frames = []
        rows = []
        for j,p in enumerate(chain):
            tangent0 = (chain[min(j+1,96)]-chain[max(0,j-1)]).normalized()
            n = tangent0.cross(Vector(X)).normalized()
            u = n.cross(tangent0).normalized()
            v = tangent0
            frames.append((p,u,v,n))
            width = .0235+.001*sin(.137*j+k)
            row = [p+u*x+n*(.00246-.00121*(x/width)**2) for x in seq(-width,width,8)]
            rows.append(row+[a-n*.0031 for a in row[::-1]])
        surface(s,'web',rows,True,flip=True)
        poly(s,'web',rows[0])
        poly(s,'web',rows[-1],True)
        for j in (1,7):
            tube(s,'stitch',[row[j] for row in rows],.00061,6)
        # Double slot length adjuster at the chest, with a folded return.
        p,u,v,n = frames[36+(2 if k>0 else -2)]
        slots = [[(x,y+b) for x,y in fillet(.025,.006,.002,3)] for b in (-.01,.01)]
        slab(s,'steel',p+n*.0043,u,v,fillet(.031,.021,.005,4),slots,.003)
        rod(s,'wheel',p-u*.029+n*.005,p+u*.029+n*.005,.0047,14,.001)
        flap = []
        for f,t in enumerate(seq(.0,1.,19)):
            p,u,v,n = frames[36+(2 if k>0 else -2)-f]
            center = p+n*(.011-.006*fade(t,.0,.19)+.0015*t*t)
            flap.append([center+u*x for x in seq(-.022,.022,5)])
        surface(s,'web',flap)
        for f in (15,17):
            tube(s,'stitch',flap[f],.00072,6)
        for a,b in ((0,-1),(-1,0)):
            tube(s,'stitch',[mix(flap[11][a],flap[15][b],t)
                            for t in seq(.0,1.,8)],.00066,6)
        p,u,v,n = frames[-1]
        gate = [(x,y+.015) for x,y in fillet(.022,.009,.005)]
        slab(s,'wheel',p+v*.014,u,v,fillet(.031,.035,.009),
             [gate,fillet(.024,.004,.002)],.004)
        rod(s,'steel',p-u*.027,p+u*.027,.0045,11,.0005)
        pin(s,'brass',chain[0],Y,.016,.028,16,.002)
        rod(s,'seat',chain[0],(k*.153,4.819,.354),.011,14)
        # Outer lap belt and its captive latch plate.
        path = bezier((k*.231,4.391,-.159),(k*.226,4.419,.091),
                      (k*.186,4.331,.04),(k*.152,4.269,-.063),28)
        tang = Vector((.0,1.,.0))
        rr = []
        for j,p in enumerate(path):
            v = (path[min(j+1,28)]-path[max(0,j-1)]).normalized()
            n = v.cross(tang).normalized()
            u = n.cross(v).normalized()
            rr.append([p+u*t+n*h for t,h in fillet(.024,.0017,.001,2)])
        surface(s,'web',rr,True,flip=True)
        poly(s,'web',rr[0])
        poly(s,'web',rr[-1],True)
        plate = path[-1]+Vector((-k*.02,0.,0.))
        block(s,'steel',plate,(.044,.058,.009),.006,.002)
        slot = [[(x+k*.003,y) for x,y in fillet(.012,.014,.005)]]
        slab(s,'brass',plate+Vector((-k*.032,.0,.0)),X,Y,fillet(.024,.019,.006),slot,.006)
        hinge_bolt(s,path[0],X,.015,.048,'steel')
    assemble(s,'harness','Webbing, rolled ends, adjusters and latch plates')

# Assembly: aft_cockpit
def aft_cockpit(root):
    s = batch()
    # The restoration has a low, dark rear shelf visible through the hood.
    # Tray ribs, case shape and cable runs hidden below the rim are inferred.
    q0,q1 = 4.906,5.854
    z = .331
    rows = [[side(k,q,z,-.014) for k in SIDES] for q in seq(q0,q1,36)]
    surface(s,'olive',rows)
    rows = [[side(k,q0,h,-.012) for k in SIDES] for h in seq(-.321,z,32)]
    surface(s,'seat',rows)
    rod(s,'rib',rows[-1][0],rows[-1][1],.012,14)
    for h in (-.042,.177):
        rod(s,'olive',(-.318,q0,h),(.318,q0,h),.019,12)
    for k in SIDES:
        rod(s,'gunmetal',(k*.133,q0,.279),(k*.021,4.75,.283),.013,16)
        line = [(k*.21,4.867,.358),(k*.304,5.042,.422),(k*.278,5.459,.468),(k*.224,5.784,.349)]
        flexible(s,line,.012)
        rail = [(k*.286,5.042,.336),(k*.276,5.186,.392),(k*.261,5.514,.484),(k*.209,5.803,.451)]
        flexible(s,rail,.008,'gunmetal')
        for q in (4.947,5.027,5.233,5.466,5.631):
            pin(s,'steel',(k*.227,q,.345),Z,.012,.041,15,.001)
            pin(s,'cup',(k*.227,q,.365),Z,.017,.011,7)
            countersink(s,'plug',(k*.227,q,.372),Z,.0057,True)
    block(s,'cup',(.0,5.334,.346),(.488,.731,.023),.016,.004)
    block(s,'panel',(.0,5.299,.386),(.404,.582,.083),.027,.008)
    block(s,'bakelite',(.0,5.289,.431),(.409,.587,.022),.024,.005)
    for i in range(11):
        x = -.172+.0344*i
        block(s,'panel',(x,5.29,.443),(.018,.518,.009),.008,.003,n=3)
        for q in (5.026,5.555):
            countersink(s,'gunmetal',(x,q,.4426),Z,.0035,True)
    for q in (5.101,5.482):
        path = [(x,q,z0) for x,z0 in ((-.216,.349),(-.216,.429),(-.212,.445),(-.2,.45),
             (-.192,.451),(.192,.451),(.2,.45),(.212,.445),(.216,.429),(.216,.349))]
        surface(s,'olive',[[p+Vector((0.,a,0.)) for a in (-.014,.014)] for p in map(Vector,path)],flip=True)
        block(s,'steel',(.136,q,.454),(.049,.039,.007),.004,.002)
        block(s,'inner',(.136,q,.459),(.034,.023,.004),.003,.001)
        pin(s,'brass',(.14,q,.462),Y,.002,.031,9,.0009)
    block(s,'gunmetal',(.0,5.652,.38),(.33,.081,.051),.015,.006)
    for k in SIDES:
        for x in (.036,.13):
            pin(s,'steel',(k*x,5.652,.412),Z,.019,.018,16,.002)
            pin(s,'bakelite',(k*x,5.652,.422),Z,.014,.017,10)
        flexible(s,[(k*.133,5.651,.429),(k*.084,5.638,.511),
                    (k*.016,5.64,.481),(k*.032,5.654,.429)],.006)
    assemble(s,'rear-shelf','Recessed rear shelf, ribbed storage case and tiedowns')

# Assembly: side_consoles
def side_consoles(root):
    s = batch()
    # Paired retaining rails, elbow shelves and folded sheet boxes.
    for k in SIDES:
        r = Vector((-k,0.,0.))
        a = Vector((0.,-k,0.))
        for q in (3.857,4.191,4.593):
            slab(s,'olive',(k*.343,q,-.053),X,Z,[(-.068*k,.092),(.019*k,.092),
                (.019*k,-.139),(.006*k,-.131),(-.068*k,.059)],[],.017)
        block(s,'green',(k*.328,4.272,-.042),(.116,.906,.154),.012,.008)
        block(s,'rib',(k*.329,4.272,.028),(.128,.914,.024),.016,.004)
        for i in range(15):
            q = 3.859+.058*i
            countersink(s,'spun',(k*.275,q,.0408),Z,.0048,True)
        for j,q in enumerate((4.393,4.553)):
            block(s,'panel',(k*.327,q,.046),(.074,.141,.016),.009,.003)
            for n in range(3):
                base = Vector((k*.329,q+(n-1)*.045,.056))
                tint = ('steel','darkred','bakelite')[(j+n)%3]
                pin(s,'gunmetal',base,Z,.011,.009,12,.002)
                pin(s,tint,base+Vector((0.,.0,.008)),Z,.007,.018,14,.001)
                for sign in SIDES:
                    nail(s,'cream',base+Vector((sign*.021,.0,-.0011)),Z,.0025,8)
        # Clearance under the sill is broken up by the latch bar and stiffeners.
        tube(s,'green',[cabin_wall(k,q,arch(q)-.091,.029) for q in seq(3.851,4.786,37)],.008,12)
        for q in (3.892,4.26,4.56):
            c = cabin_wall(k,q,arch(q)-.091,.03)
            hinge_bolt(s,c,r,.014,.037,'olive')
        c = cabin_wall(k,4.435,.256,.046)
        decal(s,c,a,Z,.199,.041,4)
        # Knob stops and id plates in the lower front compartment.
        block(s,'cup',(k*.316,3.934,.125),(.133,.151,.189),.013,.004,(Y,X,Z))
        for i in range(4):
            q = 3.897+.027*i
            c = Vector((k*.242,q,.131))
            pin(s,'gunmetal',c,r,.009,.015,12,.001)
            pin(s,'bakelite',c+r*.014,r,.006,.019,14,.001)
        decal(s,(k*.239,3.939,.087),a,Z,.102,.023,3)
    # Starboard console, switch plates, cable clamps and external handle.
    c = Vector((-.313,4.135,.148))
    block(s,'panel',c,(.297,.189,.065),.019,.006,(Y,Z,X))
    c.x = -.277
    for j in range(4):
        for i in range(3):
            p = c+Vector((0.,-.106+.069*j,-.063+.051*i))
            pin(s,'spun',p,X,.008,.012,7,.001)
            r = p+Vector((.019,.0,.012 if (i+j)%2 else -.012))
            rod(s,'chrome',p,r,.0026,11)
            bead(s,'frosted' if i!=2 else 'darkred',r,(.004,.004,.005),10,7)
            decal(s,p+Vector((-.002,.0,.02)),Y,Z,.037,.01,1)
    for q in (4.012,4.239):
        pin(s,'steel',(-.291,q,.216),X,.018,.032,22,.001)
        pin(s,'dial',(-.272,q,.216),X,.016,.013,27,.001)
        for t in seq(.45,5.37,16):
            tube(s,'cream',[(-.264,q+r*cos(t),.216+r*sin(t)) for r in (.011,.014)],.0006,5)
        tube(s,'stitch',[(-.263,q+dx,.216+dy) for dx,dy in ((-.004,-.001),(.012,.005))],.00089,6)
    # Hand crank attached to the rail, angled forward like the restoration.
    p = Vector((-.278,4.172,.277))
    rod(s,'steel',(-.332,4.172,.277),p,.049,30,.004)
    torus(s,'chrome',p,X,.032,.002,27,8)
    slab(s,'rib',p,Y,Z,[(-.021,-.021),(.009,-.027),(.026,-.014),(.028,.003),(.013,.021),
         (-.041,.086),(-.055,.091),(-.067,.084),(-.063,.065)],[],.019)
    hinge_bolt(s,p,X,.014,.035,'seat')
    p = p+Vector((.0,-.052,.077))
    pin(s,'green',p,X,.021,.032,18,.004)
    revolve(s,'bakelite',p,X,[(.008,.011),(.026,.016),(.039,.013),(.062,.013),
                              (.072,.018),(.078,.017),(.083,.006)],22,True)
    torus(s,'spun',p+Vector((.017,0.,0.)),X,.015,.002,24,8)
    # Ribbed rubber hose under the crank, clipped down to the floor.
    line = bezier((-.232,3.872,.189),(-.227,3.933,.138),
                  (-.234,3.933,-.012),(-.239,4.014,-.127),37)
    line += bezier(line[-1],(-.24,4.099,-.249),(-.269,4.273,-.239),
                   (-.269,4.336,-.094),33)[1:]
    tube(s,'olive',line,.012,13)
    for i,p in enumerate(line):
        d = line[min(i+1,len(line)-1)]-line[max(i-1,0)]
        if i%16:
            pin(s,'rib',p,d,.014,.004,12)
        else:
            pin(s,'steel',p,d,.015,.009,15)
    for p in (line[0],line[-1]):
        pin(s,'gunmetal',p,X,.024,.057,15,.002)
    assemble(s,'sidewalls','Side consoles, canopy handle and corrugated hose')

# Assembly: flight_controls
def flight_controls(root):
    s = batch()
    # The lower control column emerges through a soft folded boot.
    block(s,'cup',(.0,4.07,-.272),(.149,.171,.081),.025,.007)
    c = Vector((.0,4.07,-.237))
    profile = []
    for i in range(8):
        z = i*.0097
        r = .066-z*.553
        profile += [(z,r-.003),(z+.003,r+.002),(z+.006,r+.001),(z+.009,r-.005)]
    revolve(s,'leather',c,Z,profile,38,True)
    torus(s,'steel',c+Vector((.0,.0,.076)),Z,.025,.0034,24,6)
    rail = bezier((.0,4.07,-.179),(.0,4.061,-.01),(.0,4.044,.057),(.0,4.049,.167),31)
    tube(s,'olive',rail,.0176,18)
    pin(s,'gunmetal',rail[-2],Z,.021,.064,23,.002)
    hinge_bolt(s,rail[-1],X,.011,.051,'seat')
    c = rail[-1]+Vector((.0,.0,.017))
    d = Vector((.0,.201,1.)).normalized()
    profile = [(-.01,.018),(.003,.027),(.012,.029),(.019,.023),(.024,.017)]
    for i in range(17):
        z = .025+i*.0036
        r = .017+.002*sin(pi*i/17.)
        profile.extend([(z,r),(z+.0017,r+.0007)])
    profile += [(.089,.018),(.1,.022),(.103,.026),(.114,.026),(.12,.024),(.122,.019)]
    revolve(s,'bakelite',c,d,profile,36,True)
    pin(s,'steel',c+d*.122,d,.011,.008,16,.001)
    pin(s,'darkred',c+d*.127,d,.008,.008,18,.002)
    pin(s,'brass',c+d*.108,X,.007,.061,12,.001)
    flexible(s,[(.009,4.04,.181),(.026,4.001,.006),(.014,4.,-.118),(.022,4.022,-.238)],.0049)
    # The quadrant arcs around the left hand, with staggered lever heights.
    n = Vector((-1.,0.,0.))
    center = Vector((.301,4.113,.139))
    tgrid = seq(-1.018,1.046,46)
    face = [(-.116,-.084),(.117,-.084),(.117,.009)]
    face += [(.129*sin(t),.129*cos(t)) for t in tgrid[::-1]]
    face.append((-.116,.039))
    slab(s,'panel',center,Y,Z,face,[],.081)
    for i,(t,key) in enumerate(((.29,'bakelite'),(-.22,'darkred'),(.11,'ochrestore'))):
        p = center+n*(.024-.024*i)
        ring = [[p+n*t0+.131*Vector((.0,sin(a),cos(a))) for a in tgrid]
                for t0 in (-.008,.008)]
        surface(s,'gunmetal',ring)
        tube(s,'void',[p+.132*Vector((.0,sin(t0),cos(t0))) for t0 in tgrid],.0046,8)
        d = Vector((.0,sin(t),cos(t)))
        reach = .221-.022*i
        point = p+d*reach
        rod(s,'steel',p+.126*d,point,.008,14,.002,.006)
        pin(s,'spun',point,n,.012,.023,15,.002)
        if not i:
            revolve(s,key,point,n,[(-.014,.014),(-.011,.023),(.0,.026),(.014,.023),
                                   (.028,.018),(.065,.019),(.076,.023),(.08,.019),(.081,.014)],22,True)
            torus(s,'chrome',point+.013*n,n,.021,.0024,20,7)
        else:
            bead(s,key,point+d*.009,(.015,.024,.024),20,13)
            torus(s,'steel',point+d*.009,n,.023,.0017,23,6)
    p = center+n*.042
    pin(s,'wheel',p,n,.031,.007,26,.002)
    pin(s,'gunmetal',p+n*.007,n,.022,.012,9)
    pin(s,'spun',p+n*.014,n,.011,.007,12)
    torus(s,'steel',p+n*.001,n,.066,.002,32,7)
    for t in seq(-1.186,1.186,26):
        tube(s,'cream',[p+Vector((.0,sin(t),cos(t)))*r for r in (.091,.111)],.001,6)
    decal(s,p-Vector((.0,0.,.056)),(.0,-1.,.0),Z,.108,.023,2)
    # Small trim wheel and lightened spokes between the quadrant and seat.
    c = Vector((.288,4.393,.134))
    pin(s,'olive',c,n,.026,.084,18,.003)
    c += n*.043
    torus(s,'bakelite',c,n,.076,.010,40,10)
    for a in seq(.0,tau,5)[:-1]:
        rod(s,'gunmetal',c,c+Vector((.0,cos(a),sin(a)))*.074,.008,11,.0014,.005)
    rod(s,'chrome',c+n*.01,c+n*.019,.013,17,.002)
    z = c+Vector((0.,.065,.033))
    pin(s,'bakelite',z+n*.016,n,.009,.041,14,.002)
    assemble(s,'pilot-controls','Column and boot, left quadrant and hand wheel')

# Assembly: door_linkage
def door_linkage(root):
    # Illustrative parallelogram. The short crank sweeps about its fixed
    # bearing as the cover turns. The long link is a child of the cover,
    # counter-rotating at its own pin to keep both ends registered.
    for k in SIDES:
        door = next(o for o in scene.objects if o.get('part')=='inner-doors' and o.location.x*k>.0)
        a = door_axis(k)
        p = door_knuckle(k)
        b = rocker_axis(k)
        f = b+p-a
        f.y = b.y
        g = Vector((f.x,p.y,f.z))
        s = batch()
        for z in (b,f):
            revolve(s,'steel',z,Y,[(-.012,.009),(-.012,.018),(-.008,.021),
                     (.009,.021),(.012,.018),(.012,.009),(-.012,.009)],22)
        rod(s,'olive',mix(b,f,.098),mix(b,f,.902),.011,16,.002)
        pin(s,'rib',f-Vector((.0,.019,.0)),Y,.012,.008,12)
        pin(s,'spun',f+Vector((.0,.019,.0)),Y,.0075,.081,17)
        base = assemble(s,'door-crank',named(k)+' inner-door rocker',b)
        joint(base,'hatch',Y,-k*DOOR_SWING)
        s = batch()
        for point in (p,g):
            revolve(s,'strut',point,Y,[(-.012,.009),(-.012,.015),(-.009,.017),
                                       (.009,.017),(.012,.015),(.012,.009),(-.012,.009)],22)
        rod(s,'shock',mix(p,g,.036),mix(p,g,.684),.0078,18)
        rod(s,'strut',mix(p,g,.557),mix(p,g,.966),.0129,18,.002)
        for t in (.052,.598,.925):
            pin(s,'wheel',mix(p,g,t),g-p,.015,.014,15,.0012)
        arm = assemble(s,'door-link',named(k)+' inner-door link and collars',p,door)
        joint(arm,'hatch',Y,k*DOOR_SWING)

# Assembly: canopy_guide
def canopy_guide(root):
    # Front carriages ride inside the cockpit lip. Their rollers follow the
    # rise of the hood at the front bow, without adding an exterior track.
    base = batch()
    carriage = batch()
    hoodroot = component('hood')
    x0,q0,h0 = .259,3.994,.401
    for k in SIDES:
        p = Vector((k*x0,q0,h0))
        g = Vector((.0,1.,.121))
        z = Vector((.0,.0,1.))
        rail = p-z*.0162
        a = rail-g*.046
        b = rail+g*.698
        rod(base,'steel',a,b,.0057,16,.0011)
        for t in (-.036,.145,.315,.518,.688):
            q = q0+t
            c = rail+t*g
            w = Vector(rim(q,k))+Vector((-k*.035,0.,-.014))
            d = c-z*.016
            rod(base,'seat',w,d,.0076,12,.001)
            rod(base,'olive',d,c,.0057,12,.001)
            pin(base,'seat',w,X,.011,.013,16,.002)
            countersink(base,'spun',w-Vector((k*.007,0.,0.)),(-k,0.,0.),.005,True)
        for n in (a,b):
            pin(base,'green',n,g,.009,.012,15,.002)
        pin(carriage,'gunmetal',p,X,.0094,.012,26,.001)
        torus(carriage,'wheel',p+Vector((k*.005,.0,.0)),X,.0082,.0015,22,7)
        for sign in SIDES:
            c = p+Vector((k*sign*.008,.0,.0))
            rod(carriage,'spun',c,c+z*.026,.0041,12,.001)
            pin(carriage,'steel',c,X,.005,.009,16,.001)
        pin(carriage,'brass',p,X,.004,.029,16,.001)
        a = p+z*.026
        b = skirt(k,q0,.298,-.006)
        block(carriage,'panel',mix(a,b,.5),(abs(b.x-a.x)+.019,.028,.012),.005,.002)
        for d in (-.009,.035,.066):
            pin(carriage,'spun',a+Vector((k*d,0.,.006)),Z,.004,.004,12,.001)
        pin(carriage,'bakelite',b,Y,.012,.061,19,.002)
    assemble(base,'canopy-guide','Interior runners · rod, end stops and mounting tabs')
    assemble(carriage,'hood-shoes','Twin shoes and metal rollers',(.0,BOW+.031,.417),hoodroot)

# Assembly: polished_skin
def polish(part,x,y,h):
    # Evaluate the patina in body coordinates so it continues through seams
    # in the lacquer and the wing fillets. No photography is baked into it.
    q,z = C*y-S*h,S*y+C*h
    r = abs(x)
    phase = .827*sin(6.432*x+.917*q-2.986*z)+.442*cos(9.45*z+1.885*q)
    bands = .0159*sin(5.733*x+2.557*z+1.902*q)*cos(9.628*q-4.18*z+phase)
    bands += .0177*sin(11.318*x-3.267*z+phase)*cos(4.514*q+3.437*x)
    bands += .0093*cos(21.778*z+7.11*q+phase)*sin(19.867*x+.424*q)
    streaks = .0186*sin(19.26*z+24.36*x+phase)*cos(3.742*q-.432*x)
    streaks += .0121*sin(37.72*x+8.44*z+1.284*phase)*cos(49.34*z+5.77*q)
    age = .982+bands+streaks
    warm = -.0134+.0124*phase
    if part=='fuselage':
        # Very faint exhaust discolouration on a regularly polished ship.
        soot = fade(q,1.573,2.049)*fade(q,3.291,2.021)
        soot *= fade(abs(z-.101-.052*(q-2.)),.168,.015)
        age -= .139*soot
        warm += .051*soot
        age -= .074*fade(z,-.341,-.744)
        age -= .036*fade(abs(q-3.058),.09,.013)
        age -= .024*fade(abs(q-2.264),.06,.009)
    elif part in ('wing','flap','aileron'):
        # The smooth filled leading surface contrasts with the rear panels.
        aft = fade(q,3.47,3.748)
        age += (.026+.006*sin(4.552*q))*cos(22.751*x+phase)*aft
        age -= .042*fade(abs(q-3.632),.048,.0)
        age -= .051*fade(r,1.247,.488)*fade(q,3.85,4.621)
        age += .016*cos(35.718*x+2.782*z-.992*phase)
        warm += .021*aft
    elif part in ('tailplane','elevator','rudder','fin'):
        age += .036*cos(32.422*z-5.584)*fade(q,8.837,9.267)
        age -= .028*fade(abs(z-.763),.161,.022)
        warm += .016*fade(z,.091,1.689)
    elif part=='wing-fairing':
        age -= .083*fade(r,.564,.387)
    elif part in ('radiator','chin'):
        age -= .063*fade(q,4.377,6.02)
        age -= .046*fade(z,-.899,-1.026)
        warm += .023
    elif part in ('pilot-seat','headrest','harness'):
        age = age+.0298*sin(89.74*x+2.71*z)*cos(42.617*q+17.47*z+phase)
        age -= .126*fade(z,.307,-.062)
        warm += .042
    age = max(.627,min(1.123,age))
    return (age*(1.+warm),age*(1.+.162*warm),age*(1.-warm))

def polished_skin(root):
    # Bake colour variation directly into corner attributes. Saturated
    # insignia and painted text retain their own clean material boundaries.
    painted = ('fuselage','wing','flap','aileron','wing-fairing','tailplane',
               'elevator','fin','rudder','radiator','chin','pilot-seat','headrest','harness')
    available = ('alloy','clad','skin','silver','edge','fabric','tail','canvas','web','leather')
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
                derived = 'rubbed-'+key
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
        tint = [polish(part,*(v.co+origin)) for v in me.vertices]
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
    # Preserve the Old Crow checkerboard, panel-specific patina and stencils.
    # Lacquer on the wing is intentionally softer than bare polished fuselage sheet.
    apply_finishes(root, [
        layer("rubbed-alloy alloy", "alloy", .928, .283, .29, pitch=.798),
        layer("rubbed-clad clad", "alloy", .94, .32, .291, pitch=.913),
        layer("rubbed-skin skin", "alloy", .906, .398, .372, pitch=.856),
        layer("sheet cool", "alloy", .894, .424, .416),
        layer("rubbed-silver silver", "paint", .541, .446, .316, coat=(.302,.176), pitch=1.696),
        layer("rubbed-edge edge", "alloy", .758, .402, .344),
        layer("bright runner spun rim", "alloy", .926, .313, .425, pitch=.429),
        layer("patch steel plug", "alloy", .822, .531, .467),
        layer("mat boot strip", "satin", .083, .787, .374, pitch=.712),
        layer("red gold tip darkred ochre", "paint", .054, .334, .267, coat=(.524,.14), pitch=.819),
        layer("blade", "paint", .106, .397, .302, coat=(.425,.197), pitch=.724),
        layer("rubbed-tail tail", "paint", .066, .448, .306, coat=(.271,.248), pitch=.967),
        layer("black insignia letters white", "paint", .079, .41, .252, coat=(.328,.195)),
        layer("glass", "glass", .248, .079, coat=(.729,.054)),
        layer("screen", "glass", .291, .102, coat=(.636,.06)),
        layer("clear", "glass", .212, .078, coat=(.677,.051)),
        layer("frosted", "glass", .138, .27, coat=(.246,.193)),
        layer("frit seam shadow hose", "trim", .045, .719),
        layer("inner green rib cup", "paint", .109, .634, .379, coat=(.147,.257)),
        layer("rubber", "rubber", .008, .81, .794, colour="39393a"),
        layer("sidewall", "rubber", .015, .796, .599, colour="24262a"),
        layer("badge", "trim", .011, .58),
        layer("chrome shock", "chrome", .978, .11),
        layer("patina oxide", "temper", .771, .541, .599, pitch=.487),
        layer("gunmetal char", "temper", .467, .781, .651, pitch=.362),
        layer("grille", "liner", .612, .675, .651, pitch=.154),
        layer("wheel brass", "alloy", .792, .487, .45),
        layer("strut", "paint", .436, .528, .372, coat=(.146,.266)),
        layer("rubbed-canvas", "weave", .015, .917, .71, pitch=.081),
        layer("rubbed-web stitch", "weave", .037, .797, .59, pitch=.047),
        layer("rubbed-leather leather hide", "satin", .019, .642, .472, coat=(.157,.33), pitch=.195),
        layer("seat olive panel", "paint", .104, .592, .296, coat=(.185,.257)),
        layer("bakelite", "trim", .045, .27, coat=(.327,.136)),
        layer("lamp mirror", "chrome", .883, .149),
    ])
