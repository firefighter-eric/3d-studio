# Studio construction tools. Each part uses an indexed mesh and a local palette.
# Distances in metres. Longitudinal dimensions below are stations aft of the nose.
from math import sin, cos, tan, acos, asin, atan2, floor, radians, pi, sqrt, exp
from mathutils import Vector, Quaternion

ZERO = (0., 0., 0.)
AX = (1., 0., 0.)
AY = (0., 1., 0.)
AZ = (0., 0., 1.)
OFFSET = 42.0


# Assembly helpers

def lerp(a, b, t):
    return a + (b - a)*t


def clamp(t):
    return max(0., min(1., t))


def ease(t):
    u = clamp(t)
    return u*u*(3. - 2.*u)


def blend(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def fracs(n):
    return [k / n for k in range(n + 1)]


def interval(a, b, n):
    return [lerp(a, b, v) for v in fracs(n)]


def interval_cos(a, b, n):
    return [lerp(a, b, .5 - .5*cos(pi*v)) for v in fracs(n)]


def schedule(knots):
    out = []
    for j in range(len(knots) - 1):
        out.extend(interval(knots[j][0], knots[j+1][0], knots[j][1])[:-1])
    return out + [knots[-1][0]]


def circle(n):
    return [j*2.*pi/n for j in range(n)]


def spline(table, t, linear=False):
    # Monotone piecewise cubics keep shoulders, chines and inflections under control.
    n = len(table) - 1
    j = 0
    while j < n - 1 and t > table[j+1][0]:
        j += 1
    a, b = table[j], table[j+1]
    dx = b[0] - a[0]
    u = clamp((t - a[0]) / dx)
    vals = []
    for k in range(1, len(a)):
        v, w = a[k], b[k]
        m = (w-v)/dx
        m0, m1 = m, m
        if not linear and j > 0:
            last = table[j-1]
            slope = (v-last[k])/(a[0]-last[0])
            m0 = 2*m*slope/(m+slope) if m*slope>0 else 0.
        if not linear and j < n - 1:
            nxt = table[j+2]
            slope = (nxt[k]-w)/(nxt[0]-b[0])
            m1 = 2*m*slope/(m+slope) if m*slope>0 else 0.
        vals.append(lerp(v, w, u) + dx*u*(1-u)*((1-u)*(m0-m)-u*(m1-m)))
    return vals


def fair_profile(stations, subdivisions=3):
    rows = []
    for j in range(len(stations)-1):
        for u in interval(j,j+1,subdivisions)[:-1]:
            rows.append(spline([(k,)+tuple(row) for k,row in enumerate(stations)],u))
    return rows + [stations[-1]]


def norm(v):
    return Vector(v).normalized()


def triad(axis, pole=AZ):
    v = norm(axis)
    u = v.cross(Vector(pole))
    if u.length < .0001:
        u = v.cross(Vector(AX))
    u.normalize()
    return u, v, u.cross(v)


def vec(p, a, b):
    return tuple(p[j] + a[j]*b for j in range(3))


def chart(key):
    return next(o for o in scene.objects if o.get("part") == key)


def attach(parent, name, data=None, pos=ZERO):
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.parent = parent
    obj["part"] = name
    obj.location = (pos[0], pos[1] - (OFFSET if parent == root else 0.), pos[2])
    return obj


def animate(obj, motion, axis, angle, stroke=None):
    obj["motion"] = motion
    obj["axis"] = list(norm(axis))
    obj["degrees"] = float(angle)
    if stroke is not None:
        obj["travel"] = list(Vector(stroke))
    return obj


def duplicate(parent, src, pos, name=""):
    return attach(parent, name or src["part"], src.data, pos)


def register(key, label, rgb, metal=0., gloss=.35, coat=0., emission=0.):
    c = tuple((x/255 / 12.92 if x<10.31 else ((x/255+.055)/1.055)**2.4) for x in rgb) + (1.,)
    m = bpy.data.materials.new(label)
    m.use_nodes = True
    m.diffuse_color = c
    m.metallic = metal
    m.roughness = gloss
    m.use_backface_culling = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    for k,value in [("Base Color",c), ("Metallic",metal), ("Roughness",gloss),
                    ("Coat Weight",coat), ("Coat Roughness",max(.12,.74*gloss))]:
        bs.inputs[k].default_value = value
    if emission:
        bs.inputs["Emission Color"].default_value = c
        bs.inputs["Emission Strength"].default_value = emission
    materials[key] = m


def sheet():
    return [], [], [], []


def finish(parent, name, block, pos=ZERO, pivot=ZERO):
    verts, faces, ids, smooth = block
    m = bpy.data.meshes.new(name)
    slots = list(dict.fromkeys(ids))
    indices = {c:i for i,c in enumerate(slots)}
    for c in slots:
        m.materials.append(materials[c])
    px,py,pz = pivot
    if px or py or pz:
        verts = [(x-px,y-py,z-pz) for x,y,z in verts]
    m.from_pydata(verts, [], faces)
    m.polygons.foreach_set("material_index",[indices[c] for c in ids])
    m.polygons.foreach_set("use_smooth",smooth)
    m.update()
    return attach(parent, name, m, pos)


def patch(g, col, pts, rev=False, smooth=False):
    i = len(g[0])
    g[0].extend(pts)
    n = len(pts)
    g[1].append(tuple(range(i+n-1,i-1,-1) if rev else range(i,i+n)))
    g[2].append(col)
    g[3].append(smooth)


def skin(g, col, rows, loop=False, rev=False, caps=False, smooth=True):
    # Increasing column crossed into increasing row is the outward normal.
    start = len(g[0])
    n = len(rows[0])
    q = n if loop else n-1
    for row in rows:
        g[0].extend(row)
    for j in range(len(rows)-1):
        offset = start + n*j
        for i in range(q):
            a = offset + i
            b = offset + ((i+1)%n)
            g[1].append((a,a+n,b+n,b) if rev else (a,b,b+n,a+n))
        g[2].extend([col]*q)
        g[3].extend([smooth]*q)
    if caps:
        end = start + (len(rows)-1)*n
        g[1].append(tuple(range(start,start+n)) if rev else tuple(range(start+n-1,start-1,-1)))
        g[1].append(tuple(range(end+n-1,end-1,-1)) if rev else tuple(range(end,end+n)))
        g[2].extend([col,col])
        g[3].extend([False,False])


def quadgrid(g, col, a, b, d, e, rev=False):
    patch(g, col, [a,b,e,d], rev)


def lathe(g, col, origin, axis, profile, n=48, caps=False, flip=False):
    u,v,w = triad(axis)
    o = Vector(origin)
    radial = [u*sin(t)+w*cos(t) for t in circle(n)]
    rows = []
    for y,r in profile:
        p = o + v*y
        rows.append([p+b*r for b in radial])
    skin(g,col,rows,True,flip,caps)


def cylinder(g, col, start, stop, radius, n=16, end=None, chamfer=0.):
    d = Vector(stop)-Vector(start)
    r = radius if end is None else end
    b = min(chamfer, radius*.85, r*.85, d.length*.45)
    if b>0:
        profile = [(0,radius-b),(.3*b,radius-.28*b),(b,radius),(d.length-b,r),
                   (d.length-.3*b,r-.28*b),(d.length,r-b)]
    else:
        profile = [(0,radius),(d.length,r)]
    lathe(g,col,start,d,profile,n,True)


def ring(g, col, origin, axis, r, lip, n=48, m=8):
    profile = [(lip*sin(t),r+lip*cos(t)) for t in circle(m)+[0.]]
    lathe(g,col,origin,axis,profile,n)


def tube(g, col, pts, r, n=8, closed=False):
    path = [Vector(p) for p in pts]
    rows = []
    axis = path[1]-path[0]
    u, v, w = triad(axis)
    az = [(sin(t),cos(t)) for t in circle(n)]
    for i,p in enumerate(path):
        first = path[i-1] if i or closed else p
        last = path[(i+1)%len(path)] if i<len(path)-1 or closed else p
        d = norm(last-first)
        v = d.cross(w)
        if v.length < .0001:
            v = u
        u = v.normalized()
        w = u.cross(d)
        rows.append([p + u*(r*a) + w*(r*b) for a,b in az])
    if closed:
        rows.append(rows[0])
    skin(g,col,rows,True,False,not closed)


def bead(g, col, center, radii, n=24, steps=12):
    x,y,z = center
    a,b,c = radii
    angles = [(sin(t),cos(t)) for t in circle(n)]
    rows = []
    for t in interval(-pi/2+.008,pi/2-.008,steps):
        h = cos(t)
        rows.append([(x+a*i*h,y+b*sin(t),z+c*k*h) for i,k in angles])
    skin(g,col,rows,True,False,True)


def roundrect(w,h,r,arcs=4):
    # Counterclockwise, local coordinates, centred about the origin.
    a,b = w*.5,h*.5
    r = min(r,.999*a,.999*b)
    pts = []
    for j,(x,y) in enumerate([(a-r,b-r),(-a+r,b-r),(-a+r,r-b),(a-r,r-b)]):
        for t in interval(pi*.5*j,pi*.5*(j+1),arcs):
            pts.append((x+r*cos(t),y+r*sin(t)))
    return pts


def moulding(g,col,start,stop,width,height,bevel,up=AZ):
    # Rounded rectangular extrusion. Broad faces have constant normals.
    a = Vector(start)
    d = Vector(stop)-a
    u,v,w = triad(d,up)
    pts = roundrect(width,height,bevel)
    rp = [u*x+w*y for x,y in reversed(pts)]
    skin(g,col,[[a+b for b in rp],[a+d+b for b in rp]],True,False,True)


def xy_outline(cx,cy,w,h,r,arcs=4):
    return [(cx+x,cy+y) for x,y in roundrect(w,h,r,arcs)]


def rounded_loop(pts,r,steps=4):
    path = []
    for j,q in enumerate(pts):
        p = Vector(q)
        a = Vector(pts[j-1])-p
        b = Vector(pts[(j+1)%len(pts)])-p
        l = min(a.length*.4,b.length*.4,r)
        c = a.normalized()*l
        d = b.normalized()*l
        path.extend([p+c*(1.-t)**2+d*t*t for t in fracs(steps)])
    return path


def rounded_polygon(g,col,pts,r,steps=4):
    patch(g,col,rounded_loop(pts,r,steps))


def pierced_web(g,col,start,stop,up,depth,height,opening,n=16):
    # One bay in a lightened I-section, including the bore of the hole.
    a,b = Vector(start),Vector(stop)
    center = (a+b)*.5
    u,v,w = triad(b-a,up)
    inner = []
    outer = []
    for t in circle(n):
        c,s = cos(t),sin(t)
        r = .5/max(abs(c),abs(s))
        inner.append(center+opening*(c*v+s*w))
        outer.append(center+r*((b-a).length*c*v+height*s*w))
    rows = []
    for basis,side in ((inner,-.5),(outer,-.5),(outer,.5),(inner,.5),(inner,-.5)):
        rows.append([p+u*(depth*side) for p in basis])
    skin(g,col,rows,True,False,False,False)


def hull(s):
    # Station | half-breadth | maximum beam height | roof | keel |
    # upper shoulder fall-off | bottom fullness. A double-radius upper deck
    # blends into the main cargo shell and a flatter, almost rectangular belly.
    table = (
        (0.,.006,4.361,4.368,4.354,.00,.00),
        (.002,.053,4.36,4.427,4.294,.00,.00),
        (.011,.128,4.36,4.513,4.207,.00,.00),
        (.035,.225,4.351,4.629,4.072,.01,.03),
        (.090,.355,4.338,4.781,3.924,.03,.07),
        (.195,.536,4.303,4.968,3.726,.05,.11),
        (.425,.827,4.29,5.271,3.415,.09,.18),
        (.75,1.091,4.28,5.58,3.029,.105,.22),
        (1.25,1.416,4.28,5.94,2.648,.12,.32),
        (2.10,1.834,4.31,6.38,2.427,.165,.42),
        (3.,2.189,4.35,6.768,2.38,.19,.55),
        (4.34,2.614,4.43,7.219,2.213,.23,.64),
        (4.96,2.791,4.48,7.43,2.078,.245,.713),
        (5.395,2.902,4.53,7.572,1.976,.255,.76),
        (5.97,3.029,4.58,7.774,1.869,.28,.83),
        (6.335,3.099,4.61,8.12,1.808,.308,.87),
        (7.10,3.22,4.66,8.835,1.702,.336,.92),
        (7.66,3.292,4.69,9.115,1.635,.32,.94),
        (8.48,3.394,4.728,9.268,1.552,.30,.975),
        (9.34,3.478,4.76,9.332,1.478,.269,1.00),
        (10.7,3.566,4.79,9.354,1.376,.22,1.035),
        (12.6,3.633,4.81,9.357,1.276,.178,1.06),
        (16.,3.672,4.82,9.36,1.218,.152,1.077),
        (20.,3.68,4.82,9.36,1.20,.14,1.08),
        (24.,3.68,4.82,9.36,1.20,.13,1.08),
        (34.,3.68,4.82,9.36,1.20,.127,1.08),
        (42.,3.68,4.82,9.36,1.20,.13,1.08),
        (46.,3.68,4.82,9.36,1.20,.136,1.08),
        (49.,3.674,4.83,9.36,1.29,.139,1.062),
        (52.,3.642,4.914,9.36,1.586,.142,1.00),
        (55.,3.54,5.08,9.36,2.04,.143,.91),
        (58.,3.34,5.36,9.36,2.61,.14,.76),
        (61.,3.04,5.74,9.36,3.345,.125,.60),
        (64.,2.656,6.18,9.35,4.169,.093,.42),
        (67.,2.207,6.637,9.30,5.039,.063,.34),
        (70.,1.684,7.13,9.232,5.99,.044,.23),
        (73.,1.083,7.644,9.051,6.938,.024,.13),
        (75.3,.619,8.047,8.843,7.701,.012,.07),
        (76.83,.306,8.338,8.65,8.176,0.,.05),
        (77.30,.198,8.404,8.546,8.323,0.,0.),
        (77.47,.087,8.428,8.479,8.389,0.,0.),
        (77.50,.024,8.431,8.448,8.415,0.,0.),
    )
    return spline(table,s) + [s]


def wave(s):
    # The primary blue ribbon is continuous, the gold motif splits over the
    # wheel sponsons and narrows to a second pennant below the aft ribbon.
    # Station | blue top | blue width | white keyline | yellow width |
    # lower keyline | second gold | cool grey height above the keel.
    return spline((
        (0.,3.112,1.022,.218,1.113,.129,0.,0.),
        (.75,3.24,1.023,.208,1.056,.117,0.,0.),
        (1.45,3.364,.984,.193,.981,.115,0.,.042),
        (2.95,3.517,.813,.163,.918,.121,0.,.386),
        (5.3,3.74,.655,.137,.824,.111,0.,.723),
        (7.9,3.902,.586,.127,.753,.105,0.,.954),
        (10.72,3.949,.561,.123,.709,.102,0.,1.051),
        (14.2,3.914,.548,.116,.66,.097,0.,1.133),
        (17.9,3.805,.526,.103,.61,.09,0.,1.156),
        (23.15,3.553,.508,.087,.528,.087,0.,1.112),
        (28.1,3.189,.492,.074,.47,.081,0.,1.054),
        (33.3,2.964,.477,.059,.421,.075,0.,.988),
        (37.72,2.903,.468,.058,.388,.069,0.,.965),
        (41.27,2.957,.466,.062,.296,.066,0.,.972),
        (44.20,3.06,.470,.068,.132,.062,0.,1.003),
        (46.86,3.223,.49,.073,0.,.061,0.,1.067),
        (50.65,3.563,.488,0.,0.,.063,.027,1.142),
        (55.2,4.051,.466,0.,0.,.066,.139,1.071),
        (60.3,4.823,.432,0.,0.,.069,.164,.923),
        (64.8,5.743,.35,0.,0.,.067,.105,.624),
        (68.82,6.613,.251,0.,0.,.064,.00,.304),
        (72.1,7.336,.163,0.,0.,.054,0.,.151),
        (74.88,7.969,.077,0.,0.,.045,0.,.049),
        (76.45,8.323,.00,0.,0.,.01,0.,0.),
        (77.5,8.42,.00,0.,0.,0.,0.,0.),
    ), s)


def sponson(s, z):
    if s <= 26.13 or s >= 53.96 or z >= 4.537 or z <= 1.21:
        return 0.
    factor = spline((
        (26.13,0.),(28.,.093),(30.,.325),(31.4,.652),(32.61,.94),
        (33.5,1.),(45.56,1.),(46.8,.958),(49.,.688),(51.7,.228),(53.96,0.)
    ), s)[0]
    h = spline((
        (1.21,0.),(1.335,.291),(1.60,.763),(2.,1.197),
        (2.313,1.381),(2.578,1.456),(2.886,1.427),(3.208,1.286),
        (3.60,.964),(4.03,.443),(4.37,.075),(4.537,0.)
    ),z)[0]
    if s > 46.:
        keel = hull(s)[3]
        factor *= sqrt(clamp((z-keel)/max(.01,z-1.2)))
    return h*factor


def breadth(st, z):
    a,c,t,b,f,k,s = st
    v = clamp((z-c)/(t-c) if z>=c else (c-z)/(c-b))
    h = v*v
    if z >= c:
        cheek = ease((s-5.)/1.94)*ease((12.-s)/3.38) if s<12. else 0.
        return a*sqrt(1.-h)*(1.-f*h)*(1.-.189*cheek*exp(-((z-7.967)/.55)**2))
    return a*sqrt((1.-h)*(1.+k*h*(.822+.533*h)))


def sidept(sign, s, z, h=0.):
    st = hull(s)
    return (sign*(breadth(st,z)+sponson(s,z)+h), s, z)


def bodypt(sign, s, angle, h=0.):
    st = hull(s)
    a,c,t,b,f,k,s = st
    z = c + (t-c if angle < .5*pi else c-b)*cos(angle)
    x = breadth(st,z)+sponson(s,z)
    x,y,z = keel_surface((x,s,z))
    return (sign*(x+h*sin(angle)),y,z+h*cos(angle))


def azimuth(st, z):
    c,t,b = st[1:4]
    return acos(min(1.,max(-1.,(z-c)/(t-c if z>c else c-b))))


def side_strip(g, col, sign, points, step=.008):
    # Draped pinstriping and decals, rising station and rising height.
    skin(g,col,[[sidept(sign,y,z,step) for y,z in row] for row in points],False,sign<0)


def fus_panel(g, col, sign, centre, span, radius, gap=.008, size=.009):
    path = xy_outline(centre[0],centre[1],span[0],span[1],radius)
    pts = []
    for j,p in enumerate(path):
        q = path[(j+1)%len(path)]
        steps = 1+int(max(abs(p[0]-q[0]),abs(p[1]-q[1]))/.145)
        for u in fracs(steps)[:-1]:
            pts.append(sidept(sign,lerp(p[0],q[0],u),lerp(p[1],q[1],u),gap))
    tube(g,col,pts,size,6,True)


def body_revolve(g,col,sign,s,theta0,theta1,width,offset,n=60):
    angles = interval(theta0,theta1,n)
    rows = [[bodypt(sign,s+d,a,offset) for a in angles] for d in (-width*.5,width*.5)]
    skin(g,col,rows,False,sign<0)

def roof_at(x,s):
    st = hull(s)
    low = st[1]
    high = st[2]
    for k in range(16):
        z = .5*(low+high)
        if breadth(st,z)>abs(x):
            low = z
        else:
            high = z
    return .5*(high+low)

def underside(x,s,offset=0.):
    # Inverse buttock line on the forward keel.
    d = hull(s)
    lo,hi = d[3],d[1]
    for j in range(19):
        m = .5*(hi+lo)
        if breadth(d,m)<abs(x):
            lo = m
        else:
            hi = m
    return (x,s,.5*(lo+hi)-offset)

def bay_lip(s):
    blue,width = wave(s)[:2]
    return blue-width-.02


def bay_width(s):
    z = bay_lip(s)
    return breadth(hull(s),z)+sponson(s,z)

def visor_warp(p):
    # The cargo-door cut is neither a vertical frame nor a straight line.
    # It rises forward behind the 225 legend, steps aft below the blue band,
    # and doubles back around the two outer nose-gear clevises.
    x,s,z = p
    if s<=6.67 or s>=10.81 or z>8.09:
        return p
    weight = ease((s-6.67)/2.182)*ease((10.81-s)/1.958)
    weight *= ease((8.09-z)/.66)
    delta = spline(((1.42,.62),(2.01,.62),(2.702,.62),(2.864,.499),
                    (3.215,-.324),(3.695,-.433),(4.683,-.566),
                    (5.39,-.758),(6.477,-.971),(7.43,-1.063)),z)[0]
    if z<2.28:
        width = abs(x)
        notch = ease((1.327-width)/.078)*.199+.383*ease((.232-abs(width-.86))/.087)
        delta -= notch
    y = s+weight*delta
    st = hull(y)
    if z<3.319:
        old = hull(s)
        z += (st[3]-old[3])*ease((3.319-z)/1.521)
    elif z<6.03:
        z += (wave(y)[0]-wave(s)[0])*ease((z-3.319)/.472)*ease((6.03-z)/1.05)
    beam = breadth(st,z)
    return (beam if x>=0. else -beam,y,z)


def visor_arch(sign,y,theta,scale,loss):
    # Transition the scalloped opening back to a constant pressure frame.
    base = bodypt(sign,8.852,theta)
    x,s,z = visor_warp(base)
    t = clamp((y-8.852)/.774)
    slide = lerp(s,9.626,t)
    dz = lerp(z,base[2],t)
    return (lerp(x,base[0],t)*scale,slide,dz-loss*cos(theta))


def brow_corner(p,k):
    # Stepped sub-floor around the cut-out in the upper contour.
    x,y,z = p
    scale,dh = spline(((.0,1.,.0),(.11,.977,.034),(.243,.924,.094),
                       (.436,.908,.174),(.746,.884,.343),(1.,.86,.534)),k)
    aft = .326*ease((7.641-y)/2.76)*k
    return (x*scale,y+aft,z-dh)


def belly_profile(x):
    # In the region between the two seven-axle bogies, the keel has a
    # raised access panel flanked by two lower, corrugated shoulders.
    return spline(((.0,1.334),(.254,1.329),(.566,1.297),(1.048,1.231),
                   (1.225,1.192),(1.684,1.149),(1.967,1.144),(2.236,1.186),
                   (2.467,1.252),(2.752,1.384),(2.907,1.532),(3.073,1.712),
                   (3.159,1.918),(3.201,2.168),(3.206,2.414)),x)[0]


def keel_surface(p):
    x,y,z = p
    if 30.02<y<48.43 and z<1.798 and abs(x)<3.142:
        f = ease((y-30.02)/3.45)*ease((48.43-y)/2.85)
        f *= ease((3.142-abs(x))/.235)*ease((1.798-z)/.243)
        return x,y,lerp(z,belly_profile(abs(x)),f)
    return p


def aerofoil(u):
    # Normalized symmetric thickness with a rounded entry and sharp aft closure.
    return 5.*(.2969*sqrt(max(0.,u))-.126*u-.3516*u*u+.2843*u**3-.1036*u**4)


def wing_plan(x):
    # Leading and trailing planform. Integrating the two panels including
    # the portion carried through the fuselage gives approximately 905 m².
    le = 24.03 + .642*max(0.,x-4.32)
    te = 42.09 + .30531*max(0.,x-11.31)
    if x>=43.34:
        le = spline(((43.34,49.08084),(43.68,49.343),(43.93,49.919),
                     (44.093,50.44),(44.185,50.908),(44.2,51.09)),x)[0]
    return le,te


def wing_section(x):
    le,te = wing_plan(x)
    z = 8.625 - .0465*max(0.,x-4.32) - .0515*max(0.,x-11.31) - .0169*max(0.,x-34.51)
    pitch,camber,thick = spline((
        (0.,1.255,.156,.127),(4.32,1.22,.148,.127),
        (11.31,.805,.151,.128),(19.91,.50,.141,.128),
        (27.36,.279,.114,.126),(34.54,.161,.087,.119),
        (42.21,.048,.036,.107),(43.34,.027,.022,.103),
        (44.06,.014,.013,.087),(44.2,.002,.001,.028)
    ),x)
    return le,te,z,pitch,camber,thick


def wing_level(section,y,face):
    le,te,z,pitch,camber,thick = section
    u = clamp((y-le)/(te-le))
    h = (te-le)*thick*aerofoil(u)+.0115*u
    return z-pitch*u+camber*(4.*u*(1.-u))+face*h


def wing_at(sign,x,y,face=1.,depth=0.):
    return Vector((sign*x,y,wing_level(wing_section(x),y,face)+face*depth))


def wchord(sign,x,u,face=1.,depth=0.):
    le,te = wing_plan(x)
    return wing_at(sign,x,lerp(le,te,u),face,depth)


def hinge_data(region):
    # Inboard Fowler flaps, three outboard leaves and the aileron.
    return ((0.,0.,0.,0.),(3.86,11.31,38.041,38.164),
            (11.31,34.51,38.782,47.221),
            (34.51,42.33,47.917,50.642))[region]


def hinge_at(region,x):
    a,b,y,z = hinge_data(region)
    return lerp(y,z,(x-a)/(b-a)) if region else wing_plan(x)[1]


def hinge_pt(sign,region,x):
    return wing_at(sign,x,hinge_at(region,x),0.)


def stripe_grid(g, rows, colours, rev=False, startcap=True, endcap=True):
    k = len(g[2])
    skin(g,colours[0],rows,True,rev,False)
    g[2][k:] = colours*(len(rows)-1)
    if startcap:
        patch(g,"I",rows[0],not rev)
    if endcap:
        patch(g,"I",rows[-1],rev)


def tailboat(g, col, sign, x, span, knots, n=16):
    # Elliptical-section fairing with spline centreline and thickness.
    ys = []
    for i in range(len(knots)-1):
        ys.extend(interval(knots[i][0],knots[i+1][0],span)[:-1])
    rows = []
    for y in ys+[knots[-1][0]]:
        z,w,h = spline(knots,y)
        rows.append([(sign*x+w*sin(t),y,z+h*cos(t)) for t in circle(n)])
    skin(g,col,rows,True,False,True)


def wing_fairing(g,col,sign,x,table,n=24):
    rows = []
    for y,w,z0,z1 in fair_profile(table,4):
        row = []
        for t in circle(n):
            row.append((sign*x+w*sin(t),y,lerp(z0,z1,.5+.5*cos(t))))
        rows.append(row)
    skin(g,col,rows,True,False,True)


def spoiler_edges(region,x):
    # A straight hinge line, regardless of local taper.
    a,b,ta,tb = hinge_data(region)
    front = lerp((ta-.112)-min(1.626,.113*(wing_plan(a)[1]-wing_plan(a)[0])),
                 (tb-.112)-min(1.626,.113*(wing_plan(b)[1]-wing_plan(b)[0])),
                 (x-a)/(b-a))
    return front,hinge_at(region,x)-.112


def slat_nose(section,q,inside=False):
    le,te = section[:2]
    chord = te-le
    y = le+.13*chord-(.012 if inside else .0)
    d = chord*(.054 if inside else .034)
    s = sin(pi*q)
    y -= d*s
    c = wing_level(section,y,.0)
    h = wing_level(section,y,1.)-c
    return y,c+h*cos(pi*q)*((1.-.09*s) if inside else (.922-.078*s))


def fin_axis(z):
    return 15.523 - .0875*(z-10.40)


def fin_outline(z):
    return spline((
        (6.536,76.704,76.749),(6.541,76.426,77.022),
        (6.577,76.18,77.846),(6.663,75.834,79.321),
        (6.768,75.596,80.50),(6.875,75.421,80.542),
        (7.19,75.125,80.623),(8.521,73.787,80.866),
        (10.186,72.078,81.118),(10.338,71.934,81.147),
        (10.417,71.912,81.163),(10.552,71.962,81.183),
        (10.707,72.088,81.209),(11.633,73.009,81.363),
        (13.292,74.64,81.629),(15.64,76.966,82.021),
        (17.356,78.716,82.323),(17.619,79.017,82.366),
        (17.79,79.344,82.398),(17.939,79.866,82.426),
        (18.109,80.839,82.46),(18.193,82.064,82.473),
        (18.2,82.424,82.474),
    ),z)


def fin_station(sign,y,z,face=1.,height=0.):
    a,b = fin_outline(z)
    u = clamp((y-a)/(b-a))
    t = aerofoil(u)*.093*(b-a)+.012*u
    return Vector((sign*(fin_axis(z)+face*(t+height)),y,z))


def fin_domain(r):
    # Lower and upper split rudders follow the canted tail posts independently.
    return ((0.,0.,0.,0.),(7.156,9.531,78.882,78.322),
            (11.628,17.472,78.637,81.234))[r]


def fin_hinge(r,z):
    a,b,c,d = fin_domain(r)
    return lerp(c,d,(z-a)/(b-a)) if r else fin_outline(z)[1]


def fin_spine(sign,r,z):
    return Vector((sign*fin_axis(z),fin_hinge(r,z),z))


def stab_plan(x):
    a = max(0.,x-1.998)
    return 64.692+.7296*a,73.88+.5496*a


def stab_profile(x):
    a,b = stab_plan(x)
    h = 9.43+.0617*max(0.,x-1.998)
    return a,b,h,-.072,.018,.118-.016*x/15.52


def stab_point(sign,x,y,face=1.,height=0.):
    return Vector((sign*x,y,wing_level(stab_profile(x),y,face)+face*height))


def stab_hinge(x):
    return 71.47+.5876*(x-1.998)


def d18_engines():
    return ((9.786,23.512,4.873),(17.426,28.082,4.493),(25.062,32.555,4.011))


def d18_radius(y):
    # Excludes the rounded part of the polished intake.
    return spline(((.109,1.368),(.245,1.393),(.454,1.413),(.974,1.447),
                   (1.536,1.466),(2.221,1.47),(2.916,1.464),(3.432,1.445),
                   (4.026,1.416),(4.478,1.386),(4.84,1.334),(5.01,1.291)),y)[0]


def nacelle_point(side,y,z,depth=.0):
    r = d18_radius(y)+depth
    return Vector((side*sqrt(max(.0,r*r-z*z)),y,z))


def nacelle_curve(g,code,side,coords,offset,r,loop=False):
    points = []
    n = len(coords)
    for i in range(n if loop else n-1):
        a,b = Vector(coords[i]),Vector(coords[(i+1)%n])
        k = 1+int((b-a).length/.096)
        for t in fracs(k)[:-1]:
            s,z = a.lerp(b,t)
            points.append(nacelle_point(side,s,z,offset))
    if not loop:
        points.append(nacelle_point(side,coords[-1][0],coords[-1][1],offset))
    tube(g,code,points,r,5,loop)


def nacelle_art(g,code,side,xs,zs,offset):
    rows = []
    for u in interval(0.,1.,7):
        rows.append([nacelle_point(side,y,lerp(a,b,u),offset) for y,a,b in zs])
    skin(g,code,rows,False,side<0)


def radial_surface(g,knots,n=96,k=2,reverse=False):
    # Turn a connected profile, keeping continuous normals at finish changes.
    rows = []
    codes = []
    path = fair_profile([(y,r) for y,r,c in knots],k)
    angles = [(sin(t),cos(t)) for t in circle(n)]
    for y,r in path:
        rows.append([(r*a,y,r*b) for a,b in angles])
    start = len(g[2])
    skin(g,knots[0][2],rows,True,reverse)
    for y,r,c in knots[:-1]:
        codes.extend([c]*(n*k))
    g[2][start:] = codes


def engine_instances(root,components):
    first = {}
    for j,(x,y,z) in enumerate(d18_engines()):
        for sign in (-1,1):
            loc = (sign*x,y,z)
            for part,block in components:
                if part not in first:
                    obj = finish(root,part,block,loc)
                    first[part] = obj
                else:
                    obj = duplicate(root,first[part],loc)
                if part=="fan":
                    animate(obj,"fan",AY,143.)
                obj["station"] = ("port " if sign>0 else "starboard ")+str(j+1)


def rubber_tyre(g,r,w):
    # Axial and radial coordinates as fractions of the half-width and radius.
    # The very bottom is flattened for a loaded wheel on the apron.
    profile = [
        (-.68,.500,"R"),(-.745,.545,"R"),(-.817,.599,"R"),(-.932,.683,"R"),
        (-.988,.753,"R"),(-1.,.812,"R"),(-.967,.883,"R"),(-.854,.945,"Q"),
        (-.697,.977,"Q"),(-.535,.987,"Q"),(-.464,.988,"K"),(-.452,.972,"K"),
        (-.425,.972,"K"),(-.414,.991,"Q"),(-.197,.996,"Q"),(-.169,.997,"K"),
        (-.157,.978,"K"),(-.125,.978,"K"),(-.115,.999,"Q"),(0.,1.,"Q"),
        (.115,.999,"K"),(.125,.978,"K"),(.157,.978,"K"),(.169,.997,"Q"),
        (.197,.996,"Q"),(.414,.991,"K"),(.425,.972,"K"),(.452,.972,"K"),
        (.464,.988,"Q"),(.535,.987,"Q"),(.697,.977,"Q"),(.854,.945,"R"),
        (.967,.883,"R"),(1.,.812,"R"),(.988,.753,"R"),(.974,.716,"Q"),
        (.968,.713,"Q"),(.95,.707,"R"),(.932,.683,"R"),(.817,.599,"R"),
        (.766,.545,"R"),(.731,.509,"R"),(-.68,.500,"R")
    ]
    rows = []
    angles = circle(68)
    for x,z,code in profile:
        row = []
        for a in angles:
            u = z*r*cos(a)
            v = max(-.961*r,u)
            bulge = 1.+.038*ease((-u/r-.782)/.129)
            row.append((.5*w*x*bulge,-z*r*sin(a),v))
        rows.append(row)
    start = len(g[2])
    skin(g,"R",rows,True)
    g[2][start:] = [c for x,z,c in profile[:-1] for i in angles]
    # A narrow bead around the shoulder and two moulding rings on the sidewall.
    ring(g,"R",(w*.485,0.,0.),AX,.89*r,r*.0047,68,4)
    ring(g,"Q",(w*.492,0.,0.),AX,.766*r,r*.004,58,5)
    ring(g,"R",(w*.474,0.,0.),AX,.857*r,r*.005,58,5)


def wheel_hub(g,r,w,small):
    # Vented dished wheel. The rim passes inside the tyre bead and returns
    # onto the brake barrel on the opposite face.
    profile = [
        (-.824,.055,"T"),(-.821,.242,"G"),(-.773,.271,"T"),(-.77,.379,"G"),
        (-.743,.425,"T"),(-.725,.483,"L"),(-.697,.530,"L"),(-.59,.537,"D"),
        (.704,.537,"L"),(.762,.549,"M"),(.806,.55,"M"),(.839,.534,"L"),
        (.816,.51,"G"),(.741,.488,"T"),(.611,.459,"T"),(.499,.428,"G"),
        (.399,.382,"T"),(.389,.314,"T"),(.441,.281,"L"),(.467,.273,"M"),
        (.626,.267,"L"),(.769,.237,"M"),(.843,.19,"L"),(.852,.168,"L"),
        (.852,.103,"L"),(.851,.032,"T"),(.849,.008,"T")
    ]
    rows = []
    angles = circle(42)
    for x,z,code in profile:
        rows.append([(.5*w*x,-r*z*sin(a),r*z*cos(a)) for a in angles])
    k = len(g[2])
    skin(g,"T",rows,True,False,True)
    g[2][k:-2] = [c for x,z,c in profile[:-1] for i in angles]
    for rad,dep,m,rr in [(.531,.405,"M",.009),(.486,.383,"G",.006),(.267,.282,"M",.008),
                            (.164,.423,"D",.006),(.08,.426,"T",.004)]:
        ring(g,m,(dep*w,0.,0.),AX,rad*r,rr*r,40,5)
    for count,rad,bore in ([(10,.118,.022)] if small else [(20,.14,.017),(13,.091,.018)]):
        for v in circle(count):
            ringpts = []
            y,z = -rad*r*sin(v),rad*r*cos(v)
            for a in circle(7):
                ringpts.append((.429*w,y-bore*r*sin(a),z+bore*r*cos(a)))
            patch(g,"K",ringpts)
    cylinder(g,"T",(.418*w,0.,0.),(.456*w,0.,0.),.055*r,10,.046*r,.002)
    for i,a in enumerate(circle(10 if small else 14)):
        p = (.395*w,-.487*r*sin(a),.487*r*cos(a))
        cylinder(g,"L",vec(p,AX,-.014),vec(p,AX,.007),.014*r,6)
        if i%5==0:
            u = (0.,-sin(a),cos(a))
            cylinder(g,"J",p,vec(p,u,.055*r),.006,5)
    ring(g,"G",(-.375*w,0.,0.),AX,.391*r,.014*r,32,5)


def tires_and_rim(r,w,small=False):
    assembly = sheet()
    rubber_tyre(assembly,r,w)
    wheel_hub(assembly,r,w,small)
    return assembly


def on_axle(parent,name,g,source,pos,facing):
    if source is None:
        obj = finish(parent,name,g,pos)
    else:
        obj = duplicate(parent,source,pos)
    if facing<0:
        obj.rotation_euler.z = pi
    return obj


def bezier2(a,b,c,d,n=8):
    pts = []
    for t in fracs(n):
        u = 1.-t
        pts.append(tuple(u**3*a[k]+3.*t*u*u*b[k]+3.*t*t*u*c[k]+t**3*d[k] for k in range(2)))
    return pts


def arc2(x,z,w,h,a=0.,b=360.,n=38):
    return [(x+w*cos(radians(t)),z+h*sin(radians(t))) for t in interval(a,b,n)]


def letterform(ch):
    # Cut-film capitals and lining figures. Contours are local pen coordinates,
    # wound in either direction. They are cut into the surface before export.
    if ch==" ":
        return .301,[]
    if ch=="A":
        return .982,[
            [(0.,0.),(.362,1.),(.619,1.),(.982,0.),(.753,0.),(.69,.205),(.283,.205),(.218,0.)],
            [(.337,.382),(.632,.382),(.483,.826)]
        ]
    if ch in "DOQ0":
        if ch=="D":
            a = [(.0,0.),(.0,1.)]+arc2(.394,.5,.483,.5,90.,-90.,20)
            b = [(.214,.185),(.214,.815)]+arc2(.384,.5,.271,.315,90.,-90.,20)
            return .877,[a,b]
        rad = .371 if ch=="0" else .477
        out = arc2(rad,.5,rad,.515,n=40)[:-1]
        inside = arc2(rad,.5,rad-.205,.329,n=40)[:-1]
        if ch=="Q":
            return 1.,[out,inside,[(.552,.255),(.69,.349),(1.,.028),(.899,-.061)]]
        return 2.*rad,[out,inside]
    if ch in "CG":
        a = arc2(.459,.5,.461,.514,21.,339.,36)
        b = arc2(.459,.5,.247,.326,339.,21.,36)
        if ch=="G":
            a = arc2(.459,.5,.461,.514,21.,329.,36)
            b = arc2(.459,.5,.247,.326,319.,21.,36)
            a.extend([(.858,.071),(.919,.071),(.919,.532),(.483,.532),(.483,.369),(.706,.369)])
        return .92,[a+b]
    if ch=="B":
        a = [(.0,0.),(.0,1.)]+arc2(.488,.765,.302,.235,90.,-61.,13)
        a.extend(arc2(.49,.278,.337,.278,71.,-90.,14))
        b = [(.207,.835),(.207,.604)]+arc2(.476,.7195,.112,.1155,-90.,90.,12)
        c = [(.207,.428),(.207,.172)]+arc2(.48,.30,.135,.128,-90.,90.,12)
        return .827,[a,b,c]
    if ch=="E":
        return .764,[[(0.,0.),(.764,0.),(.764,.182),(.209,.182),(.209,.43),
                      (.691,.43),(.691,.602),(.209,.602),(.209,.817),(.746,.817),(.746,1.),(0.,1.)]]
    if ch=="F":
        return .744,[[(0.,0.),(.211,0.),(.211,.393),(.655,.393),(.655,.574),
                      (.211,.574),(.211,.817),(.744,.817),(.744,1.),(0.,1.)]]
    if ch=="H":
        return .873,[[(.0,.0),(.21,.0),(.21,.419),(.663,.419),(.663,.0),(.873,.0),
                      (.873,1.),(.663,1.),(.663,.606),(.21,.606),(.21,1.),(0.,1.)]]
    if ch=="I":
        return .217,[[(.0,.0),(.217,.0),(.217,1.),(0.,1.)]]
    if ch=="L":
        return .685,[[(0.,0.),(.685,0.),(.685,.193),(.217,.193),(.217,1.),(0.,1.)]]
    if ch=="M":
        return 1.064,[[(0.,0.),(.19,.0),(.19,.746),(.434,.0),(.624,.0),(.873,.746),
                       (.873,.0),(1.064,.0),(1.064,1.),(.753,1.),(.534,.307),(.309,1.),(0.,1.)]]
    if ch=="N":
        return .882,[[(0.,0.),(.201,0.),(.201,.66),(.646,.0),(.882,.0),(.882,1.),
                      (.679,1.),(.679,.346),(.249,1.),(0.,1.)]]
    if ch in "PR":
        a = [(0.,0.),(.208,.0),(.208,.37)]
        if ch=="R":
            a.extend([(.394,.37),(.626,.0),(.864,.0),(.589,.394)])
            a.extend(arc2(.467,.685,.354,.315,-63.,90.,19))
        else:
            a.extend(arc2(.467,.685,.354,.315,-90.,90.,19))
        a.append((0.,1.))
        b = [(.208,.549),(.208,.822)]+arc2(.461,.6855,.152,.1365,90.,-90.,15)
        return .865 if ch=="R" else .821,[a,b]
    if ch=="S":
        a = bezier2((.821,.72),(.802,.939),(.608,1.014),(.402,1.014))
        a.extend(bezier2(a[-1],(.135,1.014),(.028,.875),(.028,.716))[1:])
        a.extend(bezier2(a[-1],(.028,.488),(.221,.459),(.446,.396))[1:])
        a.extend(bezier2(a[-1],(.539,.372),(.639,.355),(.639,.27))[1:])
        a.extend(bezier2(a[-1],(.639,.129),(.239,.094),(.208,.309))[1:])
        a.extend(bezier2((0.,.299),(.01,.084),(.202,-.015),(.424,-.015)))
        a.extend(bezier2(a[-1],(.704,-.015),(.858,.081),(.858,.287))[1:])
        a.extend(bezier2(a[-1],(.858,.499),(.724,.539),(.445,.61))[1:])
        a.extend(bezier2(a[-1],(.301,.647),(.234,.664),(.234,.736))[1:])
        a.extend(bezier2(a[-1],(.234,.867),(.564,.894),(.61,.714))[1:])
        return .858,[a]
    if ch=="T":
        return .832,[[(.306,.0),(.526,.0),(.526,.81),(.832,.81),(.832,1.),
                      (0.,1.),(0.,.81),(.306,.81)]]
    if ch=="U":
        a = [(0.,1.)]+arc2(.438,.399,.438,.413,180.,360.,20)
        a.extend([(.876,1.),(.66,1.)])
        a.extend(arc2(.438,.399,.222,.222,0.,-180.,18))
        return .876,[a+[(.215,1.)]]
    if ch=="V":
        return .964,[[(0.,1.),(.234,1.),(.483,.258),(.741,1.),(.964,1.),(.609,0.),(.361,0.)]]
    if ch=="X":
        return .944,[[(0.,0.),(.254,.0),(.472,.365),(.685,.0),(.944,.0),(.608,.531),
                      (.914,1.),(.668,1.),(.474,.689),(.282,1.),(.029,1.),(.328,.519)]]
    if ch=="-":
        return .429,[[(0.,.349),(.429,.349),(.429,.506),(0.,.506)]]
    if ch=="2":
        a = bezier2((.012,.688),(.016,.904),(.147,1.014),(.372,1.014))
        a.extend(bezier2(a[-1],(.596,1.014),(.725,.891),(.725,.706))[1:])
        a.extend(bezier2(a[-1],(.725,.458),(.437,.347),(.275,.18))[1:])
        a.extend([(.738,.18),(.738,0.),(0.,0.),(0.,.128)])
        a.extend(bezier2(a[-1],(.204,.453),(.52,.537),(.52,.71))[1:])
        a.extend(bezier2(a[-1],(.52,.861),(.236,.89),(.221,.681))[1:])
        return .738,[a]
    if ch=="5":
        a = [(.703,1.),(.103,1.),(.042,.476),(.208,.449)]
        a.extend(bezier2(a[-1],(.297,.551),(.528,.566),(.528,.328))[1:])
        a.extend(bezier2(a[-1],(.528,.143),(.253,.056),(.212,.271))[1:])
        a.extend(bezier2((0.,.26),(.025,.069),(.137,-.015),(.359,-.015)))
        a.extend(bezier2(a[-1],(.597,-.015),(.742,.137),(.742,.346))[1:])
        a.extend(bezier2(a[-1],(.742,.603),(.547,.771),(.256,.653))[1:])
        a.extend([(.279,.819),(.703,.819)])
        return .742,[a]
    return .645,[]

def cut_contours(contours,step=.086):
    # Even/odd trapezoids preserve counters and serifs. Limit length in both
    # directions to conform to the changing curvature of the supporting skin.
    edges = []
    levels = []
    for path in contours:
        for j,(x,y) in enumerate(path):
            a,b = path[j-1]
            if abs(b-y)<.000001:
                continue
            edges.append((min(y,b),max(y,b),x,y,(a-x)/(b-y)))
            levels.append(y)
            levels.append(b)
    inset = []
    for z in sorted(set(levels)):
        if not inset:
            inset.append(z)
        elif z-inset[-1]>.000009:
            span = int((z-inset[-1])/step) + 1
            inset.extend(interval(inset[-1],z,span)[1:])
    faces = []
    for j,a in enumerate(inset[:-1]):
        b = inset[j+1]
        h = .5*(a+b)
        row = sorted([(x+(h-y)*s,x+(a-y)*s,x+(b-y)*s)
                      for low,high,x,y,s in edges if low<h and high>h])
        for k in range(0,len(row)-1,2):
            left,p,q = row[k]
            right,u,v = row[k+1]
            if right-left<.000009:
                continue
            n = int(max(u-p,v-q)/step)+1
            for i in range(n):
                x0,x1 = lerp(p,u,i/n),lerp(p,u,(i+1)/n)
                y0,y1 = lerp(q,v,i/n),lerp(q,v,(i+1)/n)
                face = [(x0,a)]
                if x1-x0>.000009:
                    face.append((x1,a))
                face.append((y1,b))
                if y1-y0>.000009:
                    face.append((y0,b))
                if len(face)>2:
                    faces.append(face)
    return faces


def inscription(word,width,height,slant=0.,space=.124,step=.067):
    glyphs = [letterform(ch) for ch in word]
    total = sum(w+space for w,contours in glyphs)-space
    pen = -.5*total
    out = []
    for w,contours in glyphs:
        shapes = [[((u+pen)*width/total+slant*(v-.5)*height,(v-.5)*height)
                   for u,v in poly] for poly in contours]
        out.extend(cut_contours(shapes,step))
        pen += w+space
    return out
def print_mesh(parent,name,block,pivot=ZERO):
    # Reuse film-edge vertices within a colour and retain smooth reflection
    # across cuts on the same glyph.
    pts,polygons,ids,smooth = block
    g = sheet()
    corners = {}
    for poly,col in zip(polygons,ids):
        face = []
        for j in poly:
            key = tuple(round(c,6) for c in pts[j])+(col,)
            if key not in corners:
                corners[key] = len(g[0])
                g[0].append(pts[j])
            key_id = corners[key]
            if key_id not in face:
                face.append(key_id)
        if len(face)>2:
            g[1].append(tuple(face))
            g[2].append(col)
            g[3].append(True)
    return finish(parent,name,g,pivot=pivot)

def small_type(width,units):
    # Type colour and rhythm only. The former service contacts are not
    # reproduced. These tiny broken strokes keep the printed line weight.
    shapes = []
    advance = width/units
    for j in range(units):
        if (j+2)%13==0 or j%21==16:
            continue
        start = -.5*width+advance*(j+.047)
        w = advance*(.724 if j%4 else .619)
        h = advance*(1.05 if j%5 else 1.251)
        thickness = advance*.175
        levels = [0.,.481*h,h-thickness]
        for i,v in enumerate(levels):
            if (3*j+i)%7==0:
                continue
            t = thickness*(.78 if i==1 else 1.)
            u = start+(.15*w if j%4==3 else .0)
            shapes.append([(u,v),(u+w,v),(u+w,v+t),(u,v+t)])
        for k in (0,1):
            u = start+(w-thickness)*k
            lo = .0 if (k+j)%3 else .43*h
            hi = h if (k*3+j)%5 else .63*h
            shapes.append([(u,lo),(u+thickness,lo),(u+thickness,hi),(u,hi)])
    return shapes


# Assembly: enamel

def enamel(root):
    # Name, neutral daylight swatch in sRGB, metalness, roughness and clearcoat.
    rows = [
        ("W", "Porcelain aircraft white", (243,244,243), .06,.32,.27),
        ("F", "Fairing • porcelain", (233,235,235), .07,.34,.25),
        ("A", "Lower hull • pearl grey", (195,204,219), .10,.35,.22),
        ("P", "Access panel • light ash", (213,220,226), .16,.32,.21),
        ("I", "Panel seal • cool white", (178,188,199), .12,.43,.10),
        ("B", "Mriya • ultramarine", (15,74,153), .14,.28,.34),
        ("Y", "Mriya • sunflower", (255,205,3), .06,.29,.31),
        ("o", "Antonov crest • sea", (54,150,194), .07,.36,.21),
        ("p", "Antonov crest • meridian", (36,116,169), .08,.33,.12),
        ("c", "Antonov crest • coast", (188,220,234), .05,.34,.09),
        ("j", "Antonov crest • land", (31,60,118), .04,.32,.11),
        ("N", "Indigo ink", (20,50,99), .06,.37,.12),
        ("U", "Flag • azure", (5,143,213), .14,.31,.17),
        ("V", "Window • laminated bronze glass", (21,36,49), .47,.13,.64),
        ("C", "Window • oblique reflection", (33,50,62), .53,.17,.52),
        ("n", "Intake • brushed aluminium", (202,205,208), .47,.39,.19),
        ("l", "Throat • satin white", (222,224,222), .22,.38,.15),
        ("t", "Fan • concave titanium", (177,168,158), .41,.41,.09),
        ("M", "Polished nickel alloy", (216,220,226), .82,.25,.14),
        ("L", "Satin aluminium", (182,187,194), .72,.36,.12),
        ("H", "Axle chrome", (215,221,226), .95,.18,.28),
        ("s", "Spinner • smoked steel", (95,89,87), .45,.49,.05),
        ("i", "Blade • edge", (179,175,168), .69,.38,.12),
        ("u", "De-icer • leading edge", (177,183,190), .52,.34,.19),
        ("T", "Fan • forged titanium", (108,113,121), .74,.36,.13),
        ("G", "Graphite", (60,65,74), .49,.38,.08),
        ("D", "Recess • slate", (81,92,107), .17,.53,.05),
        ("K", "Deep shadow", (18,22,29), .09,.59,0.),
        ("Q", "Vulcanised tread", (47,48,51), .01,.75,0.),
        ("R", "Sidewall rubber", (42,42,46), .02,.61,.05),
        ("E", "Heat-tinted shield", (139,132,123), .69,.43,.06),
        ("q", "Jetpipe • aged nickel", (186,184,184), .66,.36,.12),
        ("e", "Discharge shield • titanium", (176,171,155), .43,.46,.08),
        ("S", "Annealed steel", (86,81,77), .73,.47,.08),
        ("O", "Locking hardware • orange", (215,76,20), .26,.36,.17),
        ("J", "Hydraulic fittings • red", (170,32,30), .14,.33,.21),
        ("h", "Hatch beams • green primer", (68,97,72), .29,.51,.05),
        ("X", "Interior stringers • olive", (120,130,87), .27,.50,.04),
        ("Z", "Frame • zinc chromate", (176,174,116), .27,.46,.03),
        ("b", "Cargo deck • deep blue", (34,65,95), .42,.38,.13),
        ("k", "Strut anti-corrosion paint", (169,176,176), .40,.39,.13),
        ("r", "Port navigation ruby", (247,36,20), .16,.19,.67, .45),
        ("g", "Starboard navigation jade", (0,187,122), .17,.21,.68,.54),
        ("w", "Quartz landing lamp", (255,244,202), .22,.16,.67,.63),
        ("a", "Amber lens", (255,133,31), .17,.23,.39,.28),
    ]
    for values in rows:
        register(*values)


# Assembly: pressure_shell

def an225_stations():
    return schedule([
        (0.,4),(.011,5),(.035,5),(.090,5),(.195,6),(.425,8),(.75,14),
        (1.45,15),(2.95,6),(3.083,5),(3.126,2),(3.144,11),(3.671,4),(3.712,2),(3.736,15),(4.96,7),(5.395,16),(6.335,16),(7.66,18),(8.852,0)
    ])


def an225_skin_row(sign,s,toplim=36.,lowlim=-1.):
    st = hull(s)
    a,c,t,b,f,k,s = st
    up,w,edge,gold,lip,pennant,shade = wave(s)
    lo = up - w
    if s<6.26:
        lower,key = spline(((0.,-.824,-.92),(1.4,-.42,-.74),(2.814,-.142,-.351),
                            (3.083,-.025,-.259),(3.126,.0,-.23),(3.671,.286,-.028),
                            (3.712,.305,.0),(4.378,.579,.362),(5.48,.91,.687),
                            (6.26,1.313,.846)),s)
        blend_tint = ease((6.26-s)/1.64)
        lo = lerp(lo,b+lower,blend_tint)
        shade = lerp(shade,key,blend_tint)
    levels = [
        (t,0,"W"),(up+edge+gold,56,"W"),(up+edge,11,"Y"),
        (up,3,"W"),(lo,10,"B"),(lo-lip,2,"W"),(lo-lip-pennant,3,"Y"),
        (min(lo-lip-pennant,b+shade),12,"W"),(b,94,"A")
    ]
    row = []
    colours = []
    previous = azimuth(st,toplim)
    angles = [previous]
    for h,n,code in levels[1:]:
        last = azimuth(st,max(lowlim,min(toplim,h)))
        angles.extend(interval(previous,last,n)[1:])
        colours.extend([code]*n)
        previous = last
    for angle in angles:
        z = c+(t-c if angle<pi*.5 else c-b)*cos(angle)
        p = visor_warp((sign*(breadth(st,z)+sponson(s,z)),s,z))
        if toplim<8.:
            # Fine clearance behind the moving edges of the cargo visor.
            x,y,h = p
            top = ease((h-7.14)/.29)
            seam = ease((s-8.291)/.561)
            y -= top*(.014+.012*ease((5.318-s)/.358))
            y -= seam*(.012+.021*ease((6.351-h)/4.))
            y -= seam*.018*ease((2.06-h)/.29)*ease((.14-abs(abs(x)-1.101))/.056)
            p = (x,y,h-.014*top)
        row.append(keel_surface(p))
    return row, colours


def an225_shell(g,sign,stations,upper,lower,inside=False):
    # Some stripes reduce to a point at the nose. Weld their common edges,
    # sharing normals across paint boundaries and triangular terminations.
    previous = []
    for s in stations:
        pts,ids = an225_skin_row(sign,s,upper,bay_lip(s) if lower>2. else lower)
        row = []
        for p in pts:
            if inside:
                x,y,z = p
                c = hull(y)[1]
                f = max(.009,ease((7.416-z)/.64))*(1.-.878*ease((y-7.184)/.527))
                p = (x*(1.-.027*f),y+.094*clamp(1.-y/8.852)*f,lerp(c,z,1.-.036*f))
            if row and (abs(g[0][row[-1]][0]-p[0])+abs(g[0][row[-1]][2]-p[2]))<.000002:
                row.append(row[-1])
            else:
                row.append(len(g[0]))
                g[0].append(p)
        if previous:
            for i,col in enumerate(ids):
                face = tuple(dict.fromkeys((previous[i],previous[i+1],row[i+1],row[i])))
                if len(face) > 2:
                    g[1].append(face[::-1] if (sign<0)!=inside else face)
                    g[2].append("Z" if inside else col)
                    g[3].append(True)
        previous = row


def an225_upper(g,sign):
    # Stationary pressure cabin sits above the moving radome/cargo visor.
    stations = schedule([(4.961,10),(5.60,8),(5.97,7),(6.335,14),(7.1,14),(7.66,16),(8.852,0)])
    rows = []
    for s in stations:
        d = hull(s)
        hi = azimuth(d,7.43)
        rows.append([visor_warp(bodypt(sign,s,a)) for a in interval(0.,hi,36)])
    skin(g,"W",rows,False,sign<0)
    lip = [r[-1] for r in rows]
    band = [[brow_corner(p,k) for p in lip] for k in interval(.0,1.,10)]
    skin(g,"Z",band,False,sign>0)
    tube(g,"I",[(x*.977,y,z+.014) for x,y,z in lip],.005,7)
    skin(g,"F",[[p,(0.,p[1],p[2])] for p in band[-1]],False,sign<0)


def an225_movable(root):
    pivot = (0.,8.015,7.522)
    door = attach(root,"lift_nose",None,pivot)
    animate(door,"nose",AX,-104.4)
    outer = sheet()
    inner = sheet()
    edge = sheet()
    stations = an225_stations()
    for sign in (-1,1):
        an225_shell(outer,sign,stations,7.43,-1.)
        an225_shell(inner,sign,stations,7.43,-1.,True)
        pts = [an225_skin_row(sign,s,7.43)[0][0] for s in stations if s>=4.96]
        last = list(dict.fromkeys(an225_skin_row(sign,8.852,7.43)[0]))
        path = pts + last[1:]
        band = []
        for p in path:
            x,y,z = p
            st = hull(y)
            f = max(.009,ease((7.416-z)/.64))*(1.-.878*ease((y-7.184)/.527))
            q = (x*(1.-.027*f),y+.094*clamp(1.-y/8.852)*f,lerp(st[1],z,1.-.036*f))
            band.append([p,q])
        skin(edge,"Z",band,False,sign>0,False,False)
        tube(edge,"D",[(x+sign*.004,y-.002,z-.003) for x,y,z in path],.003,7)
        tube(edge,"X",[(x,y-.008,z-.008) for x,y,z in last[11:]],.006,7)
    # Close the small trimmed tip.
    d = hull(0.)
    loop = [bodypt(1 if th<=pi else -1,0.,min(th,2*pi-th)) for th in circle(42)]
    patch(outer,"Y",loop,True)
    finish(door,"visor_shell",outer,pivot=pivot)
    finish(door,"visor_lining",inner,pivot=pivot)
    finish(door,"visor_hem",edge,pivot=pivot)


def pressure_shell(root):
    an225_movable(root)
    upper = sheet()
    shell = sheet()
    port = sheet()
    for sign in (-1,1):
        an225_upper(upper,sign)
        an225_shell(shell,sign,schedule([
            (8.852,15),(10.7,18),(12.6,24),(16.,22),(20.,24),(26.13,25),
            (30.,15),(31.4,18),(33.47,0)
        ]),36.,-1.)
        an225_shell(shell,sign,interval(33.47,45.58,50),36.,2.386)
        an225_shell(shell,sign,schedule([
            (45.58,12),(46.8,16),(49.,18),(51.7,27),(55.2,27),(60.3,34),
            (64.8,32),(68.82,24),(72.1,22),(74.88,14),(76.45,13),(77.3,8),
            (77.47,4),(77.50,0)
        ]),36.,-1.)
        # Keep the belly below the hold continuous through the two wheel bays.
        rows = []
        xs = [3.206,3.201,3.177,3.147,3.103,3.061,3.014,2.956]+interval(2.907,.0,48)
        for y in interval(33.47,45.58,48):
            rows.append([(sign*x,y,belly_profile(x)) for x in xs])
        skin(shell,"A",rows,False,sign<0)
        # End plate of each outboard wheel enclosure and rolled lower seam.
        for y,outside in [(33.47,1),(45.58,-1)]:
            st = hull(y)
            arc = [bodypt(sign,y,t) for t in interval(azimuth(st,bay_lip(y)),pi,96)]
            pts = [p for p in arc if abs(p[0])>2.907]
            outline = [(x,y,z) for x,yy,z in rows[0]]
            patch(port,"D",pts+outline[8::-1],(outside*sign)<0)
            tube(port,"I",outline[7:],.008,6)
        # The annular cargo portal clears the nose under its pivot.
        ringrows = []
        for y,k,loss in [(8.852,1.,0.),(8.871,.996,.015),(8.904,.965,.096),
                         (8.922,.941,.156),(9.034,.932,.198),(9.14,.925,.205),
                         (9.626,.925,.205)]:
            points = []
            for th in interval(0.,pi,256):
                points.append(visor_arch(sign,y,th,k,loss))
            ringrows.append(points)
        skin(port,"Z",ringrows,False,sign>0)
    d = hull(77.5)
    patch(shell,"M",[bodypt(1 if a<=pi else -1,77.5,min(a,2.*pi-a)) for a in circle(40)])
    finish(root,"flight_deck",upper)
    finish(root,"fuselage",shell)
    finish(root,"portal",port)


# Assembly: cockpit

def pane_point(sign, i, a, z, depth):
    if i==0:
        # Solve the curved visor where a constant buttock intersects a waterline.
        lo = 5.84
        hi = 8.47
        for j in range(19):
            m = .5*(lo+hi)
            if breadth(hull(m),z)>a:
                hi = m
            else:
                lo = m
        x = a
        y = .5*(lo+hi)
    else:
        y = a
        x = breadth(hull(y),z)
    return Vector((sign*(x+depth*min(x,.82)),y-depth*max(.08,1.-.61*x),z+.44*depth))


def pane_border(sign, i, points, delta, depth):
    coords = []
    for j,(a,z) in enumerate(points):
        da = delta if j in (1,2) else -delta
        dz = delta if j>=2 else -delta
        coords.append((a+da,z+dz))
    outline = rounded_loop(coords,.063+delta,7)
    rim = []
    for k,q in enumerate(outline):
        r = outline[(k+1)%len(outline)]
        count = max(1,int((r-q).length/.031))
        for v in fracs(count)[:-1]:
            x,y = q.lerp(r,v)
            rim.append(pane_point(sign,i,x,y,depth))
    return rim


def cockpit(root):
    g = sheet()
    gear = sheet()
    panes = [
        ((.077,8.198),(.944,8.151),(.751,8.637),(.077,8.645)),
        ((6.986,8.144),(7.497,8.103),(7.531,8.604),(7.276,8.612)),
        ((7.714,8.073),(8.161,8.076),(8.166,8.59),(7.785,8.593))
    ]
    for sign in (-1,1):
        for i,pts in enumerate(panes):
            # The laminated glass is gently recessed inside a painted bezel
            # with exposed metal retainer and a continuous rubber gasket.
            outer = pane_border(sign,i,pts,.021,.028)
            inner = pane_border(sign,i,pts,-.004,.043)
            tube(g,"I",outer,.019,8,True)
            tube(g,"M",pane_border(sign,i,pts,.015,.043),.011,7,True)
            tube(g,"R",inner,.0185,9,True)
            p,q,r,s = pts
            mid = ((p[0]+r[0])*.5,(p[1]+r[1])*.5)
            path = rounded_loop(pts,.064,8)
            rings = []
            for v in interval(1.,.034,12):
                row = []
                for j,b in enumerate(path):
                    a = path[(j+1)%len(path)]
                    steps = 1+int((a-b).length/.032)
                    for w in fracs(steps)[:-1]:
                        x,z = blend(mid,b.lerp(a,w),v)
                        row.append(pane_point(sign,i,x,z,.034+.004*(1.-v*v)))
                rings.append(row)
            skin(g,"V" if i<2 else "C",rings,True,sign<0)
            patch(g,"V" if i<2 else "C",rings[-1],sign<0)
            for pt in outer[::14]:
                bead(gear,"L",pt,(.009,.009,.009),8,4)
        # Forward wiper links rest just below the wide pilot panes.
        pin = pane_point(sign,0,.208,8.102,.077)
        p = pane_point(sign,0,.421,8.205,.085)
        q = pane_point(sign,0,.783,8.204,.077)
        cylinder(gear,"G",pin,p,.012,10)
        cylinder(gear,"G",p,q,.008,10)
        bead(gear,"D",pin,(.046,.032,.037),14,7)
        path = [pane_point(sign,0,t,8.208-.05*t,.091) for t in interval(.26,.898,20)]
        tube(gear,"K",path,.012,7)
        for t in (.32,.712):
            bead(gear,"G",pane_point(sign,0,t,8.208-.05*t,.074),(.018,.014,.014),8,5)
        # Below the main windows the crew deck retains the visor's seal.
        path = [pane_point(sign,0,x,7.971-.119*x,.009) for x in interval(0.,1.14,40)]
        tube(gear,"I",path,.005,6)
    finish(root,"windscreen",g)
    finish(root,"wipers",gear)


# Assembly: skin_details

def an225_aerial(g,x,y,z,height,rake,width=.19):
    # Swept blade aerial with tapered fillets.
    layers = []
    for v,k in [(0.,1.),(.07,.98),(.13,.94),(.89,.63),(.97,.58),(1.,.45)]:
        row = [(x+.025*k*cos(t),y+v*rake+.5*width*k*sin(t),z+height*v) for t in circle(16)]
        layers.append(row)
    skin(g,"W",layers,True,height<0,True)
    bead(g,"I",(x,y,z),(.067,.171,.028),22,7)


def an225_route(g,col,sgn,stations,z,wide=.006):
    path = [sidept(sgn,y,z,.004) for y in stations]
    tube(g,col,path,wide,5)


def skin_details(root):
    crew = sheet()
    panels = sheet()
    sensitive = sheet()
    for sign in (-1,1):
        # Transport crew emergency and access openings are kept flush with the skins.
        if sign>0:
            fus_panel(crew,"D",sign,(12.041,3.465),(1.111,1.963),.168,.011,.018)
            fus_panel(crew,"I",sign,(12.041,3.465),(1.169,2.019),.19,.009,.009)
            for z in (2.74,3.055,4.056):
                p = sidept(sign,11.494,z,.021)
                cylinder(crew,"L",p,vec(p,AZ,.115),.022,10)
            for z in (2.525,4.395):
                p = sidept(sign,12.301,z,.020)
                cylinder(crew,"M",p,vec(p,AY,.153),.015,8)
        else:
            fus_panel(crew,"I",sign,(12.423,5.375),(.493,.511),.061,.003,.006)
            for y,z in ((12.41,5.55),(12.51,5.231)):
                bead(crew,"L",sidept(sign,y,z,.013),(.026,.031,.023),12,5)
        fus_panel(crew,"I",sign,(16.411,7.227),(3.17,1.063),.081,.003,.007)
        fus_panel(crew,"I",sign,(19.929,6.671),(.847,.391),.055,.003,.007)
        fus_panel(crew,"I",sign,(24.432,5.820),(.754,.572),.065,.003,.007)
        an225_route(panels,"I",sign,interval(9.414,23.,98),6.074,.006)
        for s in (9.74,15.72,21.447,26.14,30.66,50.92,56.47,62.841,69.15,72.95):
            body_revolve(panels,"I",sign,s,.04,1.21,.011,.006)
            body_revolve(panels,"I",sign,s,2.657,pi-.045,.011,.005)
        for z0,w,code in ((8.11,.057,"K"),(8.092,.032,"G")):
            x,y,z = sidept(sign,11.971,z0,.014)
            bead(sensitive,code,(x,y,z),(.027,w,w*.94),16,9)
        for y,z,h,k in [(17.304,6.61,.387,.213),(24.518,7.39,.12,.379),
                        (15.999,4.88,.116,.218),(13.07,5.43,.053,.025)]:
            x = sidept(sign,y,z,.014)
            p = sidept(sign,y+h,z,.014)
            q = sidept(sign,y+h,z+k,.014)
            r = sidept(sign,y,z+k,.014)
            rounded_polygon(crew,"K" if h>.09 else "L",[x,p,q,r][::sign],.027)
        for y,z in ((10.5,2.04),(20.816,1.414),(28.95,2.233),(48.804,2.243),
                    (53.89,3.59),(58.441,3.881),(66.79,6.44)):
            fus_panel(panels,"I",sign,(y,z),(.472,.327),.062,.006,.006)
        # Two rams and a security latch below the national flag.
        for y in [15.141,15.281]:
            x,p,z = sidept(sign,y,4.82,.071)
            cylinder(crew,"L",(x,p,z),(x,p,z+.139),.022,8)
        seg = [sidept(sign,a,z,.047) for a,z in [(14.65,5.136),(15.19,5.136),(15.31,5.046)]]
        tube(crew,"L",seg,.018,8)
        bead(crew,"G",seg[0],(.047,.078,.037),12,6)
        # Belly bleeds, pressure transducers and navigation aerials.
        for y in (28.894,30.453,31.37):
            p = sidept(sign,y,2.288,.012)
            x,v,z = p
            bead(sensitive,"D",p,(.054,.164,.073),16,6)
            bead(sensitive,"K",(x+sign*.013,v-.014,z),(.061,.102,.057),16,6)
        if sign<0:
            for delta in (0.,.139):
                pts = [sidept(sign,y+delta,z,.033) for y,z in ((15.199,4.849),(14.994,4.783),(14.066,3.972))]
                tube(crew,"T",pts,.021,7)
        for q in (1.17,3.46):
            p = sidept(sign,9.59+q,1.695,.011)
            bead(sensitive,"I",p,(.061,.135,.055),12,6)
    for y,z,h,dy in ((10.155,9.342,.388,.201),(17.837,9.337,.396,.203),
                     (21.598,1.243,-.399,.163),(49.344,9.331,.428,.073),
                     (58.825,9.348,.338,.221)):
        an225_aerial(sensitive,0.,y,z,h,dy)
    for y,z in ((12.898,9.344),(15.721,9.345),(18.657,9.343),(22.401,9.347),
                (55.098,9.337),(58.806,9.354)):
        bead(sensitive,"F",(0.,y,z),(.112,.182,.064),24,10)
    for y,z in [(17.23,9.345),(46.11,1.20),(59.51,9.35)]:
        down = -1 if z<2 else 1
        bead(sensitive,"L",(0.,y,z),(.137,.148,.05),22,8)
        bead(sensitive,"r",(0.,y,z+.026*down),(.091,.093,.079),18,8)
    finish(root,"crew_access",crew)
    finish(root,"inspection_panels",panels)
    finish(root,"radios",sensitive)


# Assembly: cargo_bay

def hold_wall(sign, y):
    # Clear 4.4 m centre height, 6.4 m beam. Taper through the portal and
    # again just before the aft pressure bulkhead.
    x = 3.2-.454*ease((14.3-y)/4.67)-.51*ease((y-49.8)/3.18)
    shoulder = min(x+.431,3.2)
    low = min(x+.016,3.2)
    points = [(0.,6.74),(1.92,6.74),(2.42,6.726),(x-.36,6.687),(x-.20,6.582),
              (low,6.349),(min(x+.244,shoulder),6.116),(shoulder,5.851),
              (shoulder,5.396),(shoulder,5.058),(shoulder,4.752),
              (shoulder,4.066),(shoulder,3.71),(shoulder,3.039),
              (low,2.59),(x,2.34),(.0,2.34)]
    return [(sign*u,y,z) for u,z in points]


def entry_arch(sign,y,h,w):
    pts = []
    for angle in interval(0.,pi,108):
        pts.append(visor_arch(sign,y,angle,w,h))
    return pts


def cargo_bay(root):
    g = sheet()
    liner = sheet()
    frames = sheet()
    deck = sheet()
    aft = sheet()
    top = 6.74
    floor_z = 2.34
    start,end = 9.626,52.946
    for sign in (-1,1):
        # Tapered annulus joins the pressure shell to the smaller cargo hold.
        outside = entry_arch(sign,start,.205,.925)
        inside = hold_wall(sign,start)
        along = [0.,13.,16.,20.,23.,28.,33.,37.,43.,48.,53.,61.,68.,75.,80.,84.,108.]
        interp = []
        for k in range(108):
            j = 0
            while k>along[j+1]:
                j += 1
            a,b = along[j:j+2]
            interp.append(blend(inside[j],inside[j+1],(k-a)/(b-a)))
        interp.append(inside[-1])
        skin(g,"X",[outside,interp],False,sign>0)
        tube(g,"Z",inside,.051,8)
        tube(g,"X",entry_arch(sign,8.994,.157,.94),.036,8)
        tube(g,"M",entry_arch(sign,8.924,.132,.95),.016,8)
        for theta in interval(.04,pi-.04,44):
            p = visor_arch(sign,8.883,theta,.972,.098)
            cylinder(g,"T",vec(p,AY,-.008),vec(p,AY,.036),.029,8)
        stations = schedule([(start,9),(14.37,30),(49.80,8),(end,0)])
        # Pressed aluminium inner walls and inset fluorescent strip-light recesses.
        cross = [hold_wall(sign,y) for y in stations]
        for j in range(len(cross[0])-1):
            code = "k" if j in (3,5,9,14) else ("G" if j==15 else "P")
            skin(liner,code,[row[j:j+2] for row in cross],False,sign>0)
        for y in interval(9.94,52.79,35):
            section = hold_wall(sign,y)
            trim = [(x-sign*.031,y,z-.024*ease((z-6.04)/.4)) for x,y,z in section[:-1]]
            tube(frames,"k",trim,.042,6)
            if 10.<y<36.:
                for z in (3.1,4.27,5.43):
                    p = (trim[10][0]-sign*.035,y,z)
                    cylinder(frames,"D",p,vec(p,AZ,.316),.025,6)
            if y<37.:
                x = sign*(2.82 if y>13 else 2.583)
                moulding(frames,"G",(x,y-.263,6.532),(x,y+.263,6.532),.155,.064,.021)
                moulding(frames,"w",(x,y-.220,6.491),(x,y+.220,6.491),.131,.034,.012)
        for j in (7,9,12,13):
            path = [(r[j][0]-sign*.024,r[j][1],r[j][2]) for r in cross]
            tube(frames,"b" if j in (9,13) else "D",path,.033,8)
        # Ceiling cranes and their recessed rails.
        for dx in (1.375,2.03):
            moulding(frames,"G",(sign*dx,9.712,6.677),(sign*dx,52.90,6.677),.142,.085,.018)
            moulding(frames,"L",(sign*dx,9.712,6.604),(sign*dx,52.90,6.604),.103,.056,.014)
        for s in [13.8,40.9]:
            if sign==1:
                moulding(frames,"O",(-2.121,s,6.45),(2.121,s,6.45),.18,.23,.044)
            cylinder(frames,"K",(sign*1.534,s,6.45),(sign*1.534,s,6.086),.039,8)
            ring(frames,"O",(sign*1.534,s,6.019),AY,.096,.027,16,5)
        for dx in (.27,.86,1.45,2.04,2.63):
            x = dx*sign
            moulding(deck,"k",(x,9.657,2.347),(x,52.894,2.347),.519,.013,.003)
            for side in (-1,1):
                e = x+.23*side
                moulding(deck,"L",(e,9.706,2.356),(e,52.894,2.356),.016,.018,.003)
            if dx in (.86,2.04):
                for y in interval(10.12,36.9,29):
                    cylinder(deck,"L",(x-.152,y,2.364),(x+.152,y,2.364),.04,9)
                    for side in (-1,1):
                        bead(deck,"D",(x+side*.171,y,2.366),(.047,.046,.04),8,4)
        for x in (2.681,2.652):
            moulding(deck,"Y",(sign*x,9.709,2.363),(sign*x,52.829,2.363),.02,.009,.002)
    back = hold_wall(1,end)[:-1]+hold_wall(-1,end)[-2:0:-1]
    patch(aft,"D",back,True)
    for x in interval(-2.46,2.46,12):
        moulding(aft,"k",(x,end-.031,2.375),(x,end-.031,6.539),.086,.081,.018)
    moulding(deck,"b",(-2.771,9.674,2.249),(2.771,9.674,2.249),.27,.221,.029)
    for x in interval(-2.65,2.65,30):
        cylinder(deck,"L",(x,9.52,2.223),(x,9.59,2.223),.022,8)
    # Rolled-edge entrance lip, crosshead and insulated cockpit subfloor.
    moulding(g,"Z",(-2.62,9.457,6.826),(2.62,9.457,6.826),.216,.162,.036)
    moulding(g,"X",(-2.38,9.341,6.863),(2.38,9.341,6.863),.172,.154,.047)
    for x in interval(-2.246,2.246,26):
        cylinder(g,"G",(x,9.246,6.871),(x,9.261,6.871),.044,10)
    finish(root,"sill",g)
    finish(root,"cargo_hold",liner)
    finish(root,"cargo_frames",frames)
    finish(root,"freight_rails",deck)
    finish(root,"aft_bulkhead",aft)


# Assembly: visor_fittings

def visor_rib(sign,y,a,taper=.047):
    x,b,z = visor_warp(bodypt(sign,y,a))
    c = hull(b)[1]
    return Vector((x*(.973-.288*taper),b+.094*clamp(1.-b/8.852),lerp(c,z,.964-.3*taper)))


def visor_fittings(root):
    nose = chart("lift_nose")
    pivot = (0.,8.015,7.522)
    ribbing = sheet()
    frames = sheet()
    sensors = sheet()
    for sign in (-1,1):
        for i,s in enumerate(interval(.77,8.559,17)):
            th = azimuth(hull(s),6.787)
            angles = interval(th,pi,40)
            t = .125 if i in (0,5,9,13,17) else .05
            arch = [visor_rib(sign,s,a,t) for a in angles]
            tube(ribbing,"X",arch,t*.53,6)
            for p in arch[1:-1:4]:
                bead(ribbing,"D",p,(.024,.026,.022),7,4)
        for i,ang in enumerate(interval(.14,pi-.05,18)):
            points = []
            for y in interval(.356,8.617,34):
                st = hull(y)
                if azimuth(st,6.787) < ang:
                    points.append(visor_rib(sign,y,ang,.016))
            if len(points)>2:
                tube(ribbing,"X",points,.022,6)
        # Inner latches and weather seals along the cockpit cutout.
        seam = [visor_rib(sign,y,azimuth(hull(y),6.813),.061) for y in interval(5.125,8.731,26)]
        tube(frames,"Z",seam,.057,7)
        for p in seam[2::3]:
            cylinder(frames,"D",p,vec(p,AZ,.046),.031,9)
        for angle in (1.071,1.465,1.937,2.419,2.819):
            p = visor_rib(sign,8.754,angle,.107)
            q = visor_rib(sign,8.528,angle,.107)
            cylinder(frames,"J",q,p,.073,12,.082,.009)
            cylinder(frames,"L",p,vec(p,AY,.075),.044,10)
        x = sign*2.35
        pin = (x,7.636,6.82)
        cylinder(frames,"T",vec(pin,AX,-.156),vec(pin,AX,.156),.11,18)
        cylinder(frames,"O",(x,7.635,6.861),(x,7.288,6.799),.084,14)
        for t in (.953,1.242):
            az = pi-t
            p = bodypt(sign,5.72,az,.016)
            bead(sensors,"M",p,(.085,.089,.068),14,7)
        # Two lights in the forward chine and radial static discharge strips.
        x,y,z = bodypt(sign,5.03,2.568,.012)
        d = norm((sign*.427,-.488,-.762))
        pt = (x,y,z)
        cylinder(sensors,"L",vec(pt,d,-.052),vec(pt,d,.042),.109,22)
        cylinder(sensors,"K",vec(pt,d,.044),vec(pt,d,.054),.084,22)
        cylinder(sensors,"w",vec(pt,d,.053),vec(pt,d,.067),.063,22)
        ring(sensors,"M",vec(pt,d,.056),d,.077,.009,24,6)
        for th in (.13,.54,1.029,1.799,2.08,2.321,2.622,2.853,3.031):
            path = [bodypt(sign,s,th,.007) for s in interval(.287,3.26,27)]
            tube(sensors,"I",path,.008,6)
        for s in (2.54,4.09):
            body_revolve(sensors,"I",sign,s,.0,1.392,.016,.008)
        for th in (1.375,1.691):
            p = bodypt(sign,4.544,th,.016)
            bead(sensors,"M",p,(.044,.056,.036),12,6)
        an225_spreader = [(sign*x,y,z) for x,y,z in [(2.26,6.714,6.623),(2.368,7.241,6.697),(2.39,7.714,6.839)]]
        tube(frames,"X",an225_spreader,.039,10)
    hinges = sheet()
    for sign in (-1,1):
        x = 2.397*sign
        axis = (sign,0.,0.)
        a = (x,pivot[1],pivot[2])
        b = (x-sign*.062,7.636,7.195)
        cylinder(frames,"F",a,b,.042,18,.063,.007)
        cylinder(frames,"W",vec(a,axis,-.052),vec(a,axis,.064),.082,20,.075,.011)
        cylinder(frames,"M",vec(a,axis,.06),vec(a,axis,.076),.043,16,.041,.004)
        cylinder(hinges,"F",(sign*1.744,a[1],a[2]),vec(a,axis,-.076),.126,22,.102,.011)
        cylinder(hinges,"T",vec(a,axis,-.078),vec(a,axis,-.054),.058,12)
    lattice = sheet()
    for sign in (-1,1):
        visor_lattice(lattice,sign)
    finish(nose,"visor_spacers",lattice,pivot=pivot)
    finish(root,"nose_trunnions",hinges)
    finish(nose,"visor_ribs",ribbing,pivot=pivot)
    finish(nose,"visor_locks",frames,pivot=pivot)
    finish(nose,"radome_static",sensors,pivot=pivot)


def visor_lattice(g,sign):
    # Curved, perforated frames at the pressure cabin and an internal
    # stiffener along each side of the lifting nose.
    for j,(s,a,b,n) in enumerate([(6.636,7.288,1.489,12),(7.778,6.84,2.756,28),
                                  (4.877,7.11,2.943,38)]):
        pts = []
        end = azimuth(hull(s),a)
        for th in interval(end,b,n):
            p = visor_rib(sign,s,th,.022)
            radial = norm((-p[0],.0,hull(s)[1]-p[2]))
            pts.append((p+radial*.087,radial))
        for k,(p,d) in enumerate(pts[:-1]):
            q,up = pts[k+1]
            pierced_web(g,"Z" if j<2 else "X",p,q,up,.021,.159,.046,12)
        for offset in (-.083,.083):
            tube(g,"X",[p+d*offset for p,d in pts],.017,6)
    stations = [4.12,4.49,4.902,5.268,5.604,6.158,6.612,7.141,7.617,8.141,8.56]
    path = []
    for s in stations:
        altitude = spline(((4.12,6.26),(5.268,6.226),(6.158,6.363),
                           (7.141,6.367),(8.56,6.219)),s)[0]
        a = azimuth(hull(s),altitude)
        p = visor_rib(sign,s,a,.153)
        path.append(p)
    tube(g,"h",path,.071,8)
    for k,p in enumerate(path[1:-1]):
        q = vec(p,AX,-sign*.07)
        cylinder(g,"k",q,vec(q,AX,-sign*.022),.019,8)
    for j,s in enumerate((5.126,6.166,7.329)):
        pts = []
        for y,h in ((s-.409,6.264),(s,6.644),(s+.406,6.292)):
            a = azimuth(hull(y),h)
            pts.append(visor_rib(sign,y,a,.213))
        for u in (0,1):
            moulding(g,"h",pts[u],pts[u+1],.078,.085,.01)
            cylinder(g,"M",vec(pts[u],AX,-.063),vec(pts[u],AX,.063),.025,11)


# Assembly: lifting_surfaces

def an225_main_section(sign,x,region):
    st = wing_section(x)
    le,te = st[:2]
    aft = hinge_at(region,x) - (.021 if region else 0.)
    d = te-le
    # The exposed fixed wing behind the slat has its own rounded nose.
    links = []
    if region in (2,3):
        toe = le+d*.13
        links = [(sign*x,)+slat_nose(st,t) for t in fracs(19)[1:-1]]
        leading = [toe]
    else:
        leading = interval_cos(le,le+.069*d,21)
    if region in (1,2):
        h1,h2 = spoiler_edges(region,x)
        u = leading[:-1]+schedule([(leading[-1],31),(h1-.034,2),(h1,2),
                                    (h1+.012,10),(h2-.012,2),(h2,2),(h2+.018,4),(aft,0)])
    else:
        u = leading[:-1]+interval(leading[-1],aft,44)
    bottom = [(sign*x,y,wing_level(st,y,-1.)) for y in u]
    top = []
    upper = []
    for y in u[(0 if links else 1):][::-1]:
        code = "W"
        z = wing_level(st,y,1.)
        if region in (1,2):
            q = ease((y-h1+.008)/.023)*ease((h2+.008-y)/.023)
            z -= .053*q
            if h1<y<=h2:
                code = "k"
        top.append((sign*x,y,z))
        upper.append(code)
    col = ["F" if y<le+.065*d else "W" for y in u[:-1]]
    codes = col + ["D" if region else "F"] + (upper[:-1] if links else upper)
    if links:
        codes.extend(["P"]*(len(links)+1))
    if x>=43.657:
        codes = ["J"]*len(codes)
    return bottom+top+links, codes


def an225_core(g, sign, xs, region):
    rows = []
    for x in xs:
        row, codes = an225_main_section(sign,x,region)
        rows.append(row)
    if xs[-1] > 43.657:
        k = len(g[2])
        skin(g,"W",rows,True,sign<0)
        colours = []
        for x in xs[:-1]:
            colours.extend(an225_main_section(sign,x,region)[1])
        g[2][k:] = colours
        patch(g,"I",rows[0],sign>0)
        patch(g,"J",rows[-1],sign<0)
    else:
        stripe_grid(g,rows,codes,sign<0,region!=0 or xs[0]>0.,True)


def an225_slats(g, sign):
    # Continuous upper and lower seals just behind the slat cavities.
    for face in (1.,-1.):
        for a,b in ((11.375,19.856),(19.868,28.28),(28.299,34.474),(34.531,42.282)):
            path = [wchord(sign,x,.138,face,.006) for x in interval(a,b,27)]
            tube(g,"I",path,.007,6)
    for a,b in [(4.285,11.247),(11.355,19.837),(19.947,27.295),(27.39,34.468),(34.58,42.224)]:
        for signz in (1.,-1.):
            for v in (.315,.464,.513):
                path = [wchord(sign,x,v,signz,.0045) for x in interval(a,b,18)]
                tube(g,"I",path,.005,5)
            path = [wchord(sign,b,v,signz,.006) for v in interval(.145,.513,18)]
            tube(g,"I",path,.006,5)
    for x in [5.41,8.12,13.281,16.408,21.813,24.91,29.194,33.096,37.11,40.1]:
        le,te = wing_plan(x)
        y = lerp(le,te,.384)
        r = .107 if x>32 else .148
        loop = [wing_at(sign,x+r*cos(t),y+r*sin(t),1.,.006) for t in circle(20)]
        tube(g,"I",loop,.009,5,True)
        for t in (0.,pi):
            bead(g,"L",wing_at(sign,x+.11*r*cos(t),y+.62*r*cos(t),1.,.007),(.012,.012,.006),7,4)


def an225_root(g,items,sign):
    # Main wing carry-through saddle. Tangency to the crown is moderated by
    # two swept, stepped cargo rigging fairings left from exterior loads.
    rows = []
    for s,v,w,z in fair_profile([
        (20.762,0.,.44,9.359),(21.43,.024,.94,9.38),
        (22.914,.051,1.796,9.484),(23.821,.084,2.074,9.537),
        (24.03,.092,2.144,9.553),(24.48,.13,2.992,9.599),
        (26.342,.24,3.672,9.695),(30.24,.281,3.957,9.731),
        (35.176,.212,3.509,9.644),(39.21,.125,2.523,9.572),
        (42.123,.079,2.134,9.517),(44.86,.051,1.435,9.429),
        (47.78,.006,.55,9.36)
    ],6):
        row = []
        for t in fracs(24):
            x = t*w
            base = roof_at(x,s)
            level = wing_level(wing_section(x),s,1.) if 24.03<=s<=42.09 else 0.
            height = max(base,level)
            tip = z-(v+.038)*t*t
            low = lerp(tip,height-.049,ease((t-.44)/.56))
            row.append((sign*x,s,low))
        rows.append(row)
    skin(g,"W",rows,False,sign<0)
    # Cable cover and actuator blisters above the wing roots.
    wing_fairing(g,"F",sign,2.654,[
        (28.991,.047,9.361,9.45),(29.373,.231,9.23,10.116),
        (29.885,.371,9.198,10.659),(30.606,.434,9.15,10.854),
        (32.366,.458,9.132,10.817),(34.24,.461,9.12,10.728),
        (35.19,.398,9.12,10.356),(36.419,.164,9.04,9.421),
        (36.873,.044,9.09,9.219)
    ],32)
    for x,s in ((2.011,25.551),(2.09,48.563),(1.918,62.665)):
        rows = []
        for y in interval(s-1.04,s+1.22,19):
            row = []
            for dx in interval(-.467,.467,13):
                a = x+dx
                z = roof_at(a,y)
                if s<30.:
                    z = max(z,wing_level(wing_section(a),y,1.),9.50-.017*(a-2.))
                bump = .313*max(0.,1.-(dx/.467)**2)*max(0.,1.-((y-s-.09)/1.13)**2)
                row.append((sign*a,y,z-.071+bump))
            rows.append(row)
        skin(g,"F",rows,False,sign<0)
    for y in (25.47,28.127,29.344,36.996,43.761,47.91):
        x = 1.08
        p = (sign*x,y,roof_at(x,y)-.022)
        bead(items,"P",p,(.064,.104,.038),12,6)
    p = (4.403*sign,24.058,8.598)
    bead(items,"G",p,(.157,.108,.086),18,9)
    bead(items,"V",vec(p,AY,-.061),(.133,.067,.068),18,9)


def an225_wing_lights(g,sign):
    # Separate wingtip light and the mid-span twin lamps.
    le,te = wing_plan(42.872)
    p = wing_at(sign,42.872,le+.381,1.,.041)
    bead(g,"M",p,(.156,.26,.114),24,10)
    bead(g,"w",vec(p,AY,-.049),(.123,.247,.116),24,10)
    p = wing_at(sign,43.555,51.445,1.,.055)
    bead(g,"r" if sign>0 else "g",p,(.117,.314,.095),22,10)
    for x in (21.188,21.486):
        y,z = wing_plan(x)
        p = wing_at(sign,x,y+.403,-1.,.079)
        d = norm((0.,-1.,-.34))
        bead(g,"F",p,(.145,.264,.11),18,9)
        cylinder(g,"G",vec(p,d,.075),vec(p,d,.226),.106,16)
        cylinder(g,"w",vec(p,d,.228),vec(p,d,.237),.084,15)
        ring(g,"L",vec(p,d,.231),d,.098,.012,16,6)
    for x in (42.624,43.227):
        y = wing_plan(x)[1]
        p = wing_at(sign,x,y-.057,.00)
        cylinder(g,"D",p,vec(p,AY,.351),.012,6,.006)


def lifting_surfaces(root):
    fillet = sheet()
    lamps = sheet()
    seals = sheet()
    for sign in (-1,1):
        wing = sheet()
        an225_core(wing,sign,interval(0.,3.86,16),0)
        an225_core(wing,sign,schedule([(3.86,4),(4.32,29),(11.31,0)]),1)
        an225_core(wing,sign,schedule([(11.31,34),(19.91,30),(27.36,33),(34.51,0)]),2)
        an225_core(wing,sign,interval(34.51,42.33,37),3)
        an225_core(wing,sign,schedule([(42.33,6),(43.34,3),(43.454,4),(43.657,3),
                                        (43.93,7),(44.093,6),(44.185,3),(44.2,0)]),0)
        an225_root(fillet,lamps,sign)
        an225_slats(seals,sign)
        an225_wing_lights(lamps,sign)
        finish(root,"port_wing" if sign==1 else "starboard_wing",wing)
    for y,h in [(25.57,9.447),(49.826,9.136),(59.782,9.168),(65.207,9.13)]:
        bead(fillet,"W",(0.,y,h),(.366,.923,.432),30,15)
    finish(root,"wing_fairings",fillet)
    finish(root,"wing_lights",lamps)
    finish(root,"upper_seals",seals)


# Assembly: high_lift

def an225_track(g,sign,x,r,move):
    # Split the canoe about the hinge. Both halves keep their own contour
    # and a narrow air gap rather than passing through a moving flap.
    hinge = hinge_at(r,x)
    end = wing_plan(x)[1]
    span = end-hinge
    d = min(.243,.074*span+.057)
    lo = hinge - min(1.972,.87*span)
    top = wing_at(sign,x,hinge,-1.).z
    if move:
        t = end + (.533 if r==2 else .718)
        k = [
            (hinge+.106,.997,top-.067,.28),
            (hinge+.239,1.,top-.124,.28),
            (lerp(hinge,end,.417),.95,top-.145,.245),
            (lerp(hinge,end,.716),.804,top-.131,.191),
            (end,.559,top-.11,.131),
            (lerp(end,t,.63),.277,top-.091,.067),(t,.078,top-.087,.017)
        ]
    else:
        q = wing_at(sign,x,lo,-1.).z
        k = [
            (lo,.079,q+.073,.029),
            (lerp(lo,hinge,.181),.531,q-.011,.097),
            (lerp(lo,hinge,.469),.91,lerp(q,top,.5)-.013,.19),
            (lerp(lo,hinge,.835),.995,top-.061,.248),
            (hinge-.166,1.,top-.069,.287),
        ]
    rows = []
    for y,w,z,h in fair_profile(k,3):
        row = []
        for a in circle(16):
            row.append((sign*x + d*w*sin(a),y,z+h*cos(a)))
        rows.append(row)
    skin(g,"F",rows,True,False,True)
    if move:
        p = (sign*x,hinge+.184,top-.13)
        cylinder(g,"T",vec(p,AY,-.228),p,.038,9)
        cylinder(g,"L",vec(p,AX,-d-.013),vec(p,AX,d+.013),.047,10)
    else:
        p = (sign*x,hinge-.129,top-.13)
        cylinder(g,"G",vec(p,AX,-d*.65),vec(p,AX,d*.65),.052,10)
        for k in (-.112,.112):
            centre = vec(p,AX,k)
            moulding(g,"k",vec(centre,AY,-.18),vec(centre,AY,.181),.041,.12,.013)


def an225_leaf(g,sign,a,b,r):
    rows = []
    for x in interval(a,b,max(17,int((b-a)*4.15))):
        section = wing_section(x)
        y = hinge_at(r,x)
        aft = section[1]
        begin = y+.164
        z = wing_level(section,begin,0.)
        h = wing_level(section,begin,1.)-z
        ts = interval_cos(begin,aft,22)
        row = [(sign*x,m,wing_level(section,m,-1.)) for m in ts]
        row.extend([(sign*x,m,wing_level(section,m,1.)) for m in reversed(ts)])
        for t in interval(.0,pi,9)[1:-1]:
            row.append((sign*x,begin-.141*sin(t),z+h*cos(t)))
        rows.append(row)
    colours = ["F"]*(len(ts)-1)+["I"]+["W"]*(len(ts)-1)+["I"]*9
    stripe_grid(g,rows,colours,sign<0)
    # Split vane seam and actuator covers on the trailing surface.
    for face in (-1.,1.):
        for t in ((.323,.812) if r<3 else (.846,)):
            path = []
            for x in interval(a+.023,b-.023,24):
                y = lerp(hinge_at(r,x),wing_plan(x)[1],t)
                path.append(wing_at(sign,x,y,face,.006))
            tube(g,"I",path,.008,5)
        for t in (.304,.54,.768):
            x = lerp(a,b,t)
            u = hinge_at(r,x)
            v = wing_plan(x)[1]
            path = [wing_at(sign,x,y,face,.006) for y in interval(u+.184,v-.036,12)]
            tube(g,"I",path,.005,5)
    for t in (.137,.862):
        x = lerp(a,b,t)
        d = hinge_at(r,x)+.246
        p = wing_at(sign,x,d,-1.,.009)
        cylinder(g,"L",vec(p,AX,-.091),vec(p,AX,.091),.027,9)


def high_lift(root):
    tracks = sheet()
    for sign in (-1,1):
        side = "port_" if sign>0 else "starboard_"
        for r in (1,2,3):
            a,b,x0,x1 = hinge_data(r)
            L = hinge_pt(sign,r,a)
            R = hinge_pt(sign,r,b)
            g = sheet()
            if r==1:
                an225_leaf(g,sign,3.953,11.246,1)
                positions = (4.981,9.663)
                name = "inner_flap"
            elif r==2:
                for j,k in ((11.411,19.778),(19.903,27.297),(27.412,34.386)):
                    an225_leaf(g,sign,j,k,2)
                positions = (12.881,17.235,21.741,25.658,29.225,33.006)
                name = "outer_flaps"
            else:
                an225_leaf(g,sign,34.621,42.213,3)
                positions = ()
                name = "aileron"
                for x in (39.73,40.72,41.694):
                    y = wing_plan(x)[1]
                    p = wing_at(sign,x,y-.057,.00)
                    cylinder(g,"D",p,vec(p,AY,.351),.012,6,.006)
            for x in positions:
                an225_track(g,sign,x,r,True)
                an225_track(tracks,sign,x,r,False)
            group = finish(root,side+name,g,L,L)
            if r==3:
                animate(group,"aileron",R-L,-12.)
            else:
                animate(group,"flap",R-L,(-19. if r==1 else -15.)*sign,(0.,.284,-.129))
    finish(root,"flap_tracks",tracks)


# Assembly: horizontal_tail

def an225_h_tail(core,sign,xs,moving):
    rows = []
    for x in xs:
        a,b = stab_plan(x)
        q = stab_hinge(x)-.026 if moving else b
        y = interval_cos(a,lerp(a,b,.104),16)[:-1]+interval(lerp(a,b,.104),q,37)
        row = [stab_point(sign,x,s,-1.) for s in y]
        row.extend([stab_point(sign,x,s,1.) for s in y[:0:-1]])
        codes = ["M"]*16+["F"]*37+["D" if moving else "F"]+["W"]*37+["M"]*16
        rows.append(row)
    stripe_grid(core,rows,codes,sign<0,xs[0]>0.,True)


def an225_elevator(g,sign,a,b):
    rows = []
    for x in interval(a,b,21):
        y = stab_hinge(x)
        s = stab_plan(x)[1]
        begin = y+.138
        z = stab_point(sign,x,begin,.0).z
        h = stab_point(sign,x,begin,1.).z-z
        seq = interval_cos(begin,s,16)
        row = [stab_point(sign,x,t,-1.) for t in seq]
        row.extend([stab_point(sign,x,t,1.) for t in seq[::-1]])
        for t in interval(0.,pi,10)[1:-1]:
            row.append((x*sign,begin-.101*sin(t),z+h*cos(t)))
        rows.append(row)
    skin(g,"W",rows,True,sign<0,True)
    for side in (-1.,1.):
        for t in (.247,.812):
            line = []
            for x in interval(a+.044,b-.044,20):
                y = lerp(stab_hinge(x),stab_plan(x)[1],t)
                line.append(stab_point(sign,x,y,side,.006))
            tube(g,"I",line,.007,6)
        for t in (.283,.556,.811):
            x = lerp(a,b,t)
            line = [stab_point(sign,x,y,side,.006) for y in interval(stab_hinge(x)+.18,stab_plan(x)[1]-.051,9)]
            tube(g,"I",line,.005,5)


def horizontal_tail(root):
    core = sheet()
    join = sheet()
    for sign in (-1,1):
        # Centre saddle and full-span torsion box.
        an225_h_tail(core,sign,interval(0.,1.933,9),False)
        an225_h_tail(core,sign,schedule([(1.933,2),(1.998,36),(8.1,40),(14.91,0)]),True)
        an225_h_tail(core,sign,interval(14.91,15.539,7),False)
        for x in (2.221,5.179,8.118,11.549,14.918):
            lead,trail = stab_plan(x)
            for side in (-1.,1.):
                path = [stab_point(sign,x,y,side,.005) for y in interval(lead+.271,stab_hinge(x)-.074,23)]
                tube(join,"I",path,.007,6)
        for fraction in (.104,.429,.684):
            for side in (-1.,1.):
                line = []
                for x in interval(1.974,15.28,65):
                    lead,trail = stab_plan(x)
                    line.append(stab_point(sign,x,lerp(lead,trail,fraction),side,.006))
                tube(join,"I",line,.011 if fraction==.104 else .006,6)
        for x in (2.255,6.134,10.723,14.403):
            y = stab_hinge(x)-.123
            p = stab_point(sign,x,y,-1.,.013)
            bead(join,"F",p,(.102,.081,.079),16,7)
        elevators = sheet()
        for a,b in ((2.118,6.462),(6.499,10.783),(10.82,14.676)):
            an225_elevator(elevators,sign,a,b)
        p = stab_point(sign,2.118,stab_hinge(2.118),0.)
        q = stab_point(sign,14.676,stab_hinge(14.676),0.)
        elevator = finish(root,"port_elevator" if sign>0 else "starboard_elevator",elevators,p,p)
        animate(elevator,"elevator",q-p,-19.5*sign)
    # Rounded, feathered centre body fairing at the base of the tailplane.
    rows = []
    for s,w,b,t in fair_profile([
        (61.084,.19,9.246,9.291),(62.101,.571,9.056,9.422),
        (63.711,1.13,8.793,9.571),(64.526,1.61,8.559,9.688),
        (65.667,2.116,8.463,9.923),(67.021,2.044,8.26,9.981),
        (69.347,1.687,8.203,9.923),(71.357,1.516,8.235,9.792),
        (73.124,1.161,8.241,9.626),(74.59,.792,8.26,9.231),
        (76.329,.298,8.259,8.701),(76.937,.079,8.351,8.512)
    ],5):
        rows.append([(w*sin(t0),s,lerp(b,t,.5+.5*cos(t0))) for t0 in circle(56)])
    skin(core,"W",rows,True,False,True)
    finish(root,"tailplane",core)
    finish(root,"stabilizer_seals",join)


# Assembly: twin_tail

def an225_fin_part(g,sign,r,heights,moving=False):
    rows = []
    for z in heights:
        a,b = fin_outline(z)
        split = fin_hinge(r,z)
        if moving:
            begin = split+.09
            ts = interval_cos(begin,b,18)
            outer = [fin_station(sign,y,z) for y in ts]
            inner = [fin_station(sign,y,z,-1.) for y in ts[::-1]]
            axis = fin_axis(z)
            t = abs(outer[0].x)-axis
            loop = [(sign*(axis-t*cos(u)),begin-.065*sin(u),z) for u in interval(0.,pi,11)[1:-1]]
            row = outer+inner+loop
            colors = ["W"]*18+["F"]+["W"]*18+["P"]*11
        else:
            end = split-.019 if r else b
            f = min(.083*(b-a),.536)
            y = interval_cos(a,a+f,11)[:-1]+interval(a+f,end,39)
            row = [fin_station(sign,p,z) for p in y]
            row.extend([fin_station(sign,p,z,-1.) for p in y[:0:-1]])
            foot = "L" if (7.08<z<10.23 or 10.683<z<17.545) else "F"
            colors = [foot]*11+["W"]*39+["I" if not r else "D"]+["W"]*39+[foot]*11
        rows.append(row)
    stripe_grid(g,rows,colors,sign<0,True,True)


def an225_fin_chevrons(g,sign,r,lo,hi,moving=False):
    # Pinstripe cut at the rudder joint. The two fragments remain attached
    # to their respective panels as the upper blade turns.
    for col in ("B","Y"):
        z0 = max(lo,8.537)
        z1 = min(hi,13.774 if col=="B" else 11.684)
        if z0 >= z1:
            continue
        rows = []
        for z in interval(z0,z1,2+int((z1-z0)*21)):
            q,t = fin_outline(z)
            if moving:
                q = fin_hinge(r,z)+.049
            elif r:
                t = fin_hinge(r,z)-.019
            if col=="B":
                left = spline(((8.537,74.553),(10.117,76.753),(11.684,79.007),
                               (12.863,80.65),(13.774,81.824)),z)[0]
                right = 74.553+(z-8.537)*2.147
            else:
                left = 74.569+(z-8.537)*2.215
                right = 74.569+(z-8.537)*2.923
            a = max(q,left)
            b = min(t,right)
            if b > a+.003:
                row = [fin_station(sign,y,z,1.,.0057) for y in interval(a,b,16)]
                rows.append(row)
        if len(rows)>1:
            skin(g,col,rows,False,sign<0)


def an225_fin_panels(g,sign,side):
    for z in (7.125,9.547,11.583,17.519):
        a,b = fin_outline(z)
        if 11.<z<17.:
            stop = 78.614
        elif z<10.:
            stop = 78.34
        else:
            stop = 81.309
        path = [fin_station(sign,u,z,side,.006) for u in interval(a+.54,stop,16)]
        tube(g,"I",path,.007,5)
    for t in (.085,.308,.52):
        path = []
        for z in interval(10.727,17.298,44):
            a,b = fin_outline(z)
            y = lerp(a,b,t)
            if t<.10:
                y = a+min((b-a)*.082,.53)
            path.append(fin_station(sign,y,z,side,.003))
        run = []
        for p in path:
            if side>0 and (p.y-77.385)**2+(p.z-13.039)**2<1.42**2:
                if len(run)>1:
                    tube(g,"I",run,.008,6)
                run = []
            else:
                run.append(p)
        if len(run)>1:
            tube(g,"I",run,.008,6)
    for y,z,r,h in ((79.611,15.986,.352,.624),(78.69,14.73,.419,.748),
                    (76.355,8.377,.682,.874),(76.21,10.31,.748,.87)):
        path = [fin_station(sign,y+u+.45*v,z+v,side,.004) for u,v in roundrect(r,h,.021)]
        tube(g,"I",path,.006,5,True)
    for u in (.462,.537):
        path = []
        for z in interval(7.229,9.312,14):
            a,b = fin_outline(z)
            path.append(fin_station(sign,lerp(a,b,u),z,side,.004))
        tube(g,"I",path,.006,5)


def an225_rudder(root,sign,idx):
    g = sheet()
    a,b,c,d = fin_domain(idx)
    # Each post is a straight axis in XYZ even though the fin is canted.
    start = a+.041
    finish_height = b-.041
    an225_fin_part(g,sign,idx,interval(start,finish_height,24 if idx==1 else 48),True)
    an225_fin_chevrons(g,sign,idx,start,finish_height,True)
    for face in (-1.,1.):
        for f in (.441,.786):
            path = []
            for z in interval(start+.047,finish_height-.047,21):
                y = lerp(fin_hinge(idx,z),fin_outline(z)[1],f)
                path.append(fin_station(sign,y,z,face,.004))
            tube(g,"I",path,.009,6)
        for f in (.145,.623):
            z = lerp(start,finish_height,f)
            path = [fin_station(sign,y,z,face,.006) for y in interval(fin_hinge(idx,z)+.155,fin_outline(z)[1]-.031,13)]
            tube(g,"I",path,.008,6)
    key = ("port_" if sign>0 else "starboard_")+("lower_rudder" if idx==1 else "upper_rudder")
    p,q = fin_spine(sign,idx,a),fin_spine(sign,idx,b)
    obj = finish(root,key,g,p,p)
    animate(obj,"rudder",q-p,13.8)


def twin_tail(root):
    hardware = sheet()
    markings = sheet()
    for sign in (-1,1):
        fin = sheet()
        for r,points in [
            (0,[(6.536,4),(6.577,4),(6.768,6),(7.156,0)]),
            (1,[(7.156,31),(9.531,0)]),
            (0,[(9.531,11),(10.186,6),(10.338,5),(10.552,6),(10.707,12),(11.628,0)]),
            (2,[(11.628,68),(17.472,0)]),
            (0,[(17.472,6),(17.619,5),(17.939,5),(18.109,5),(18.193,4),(18.2,0)])
        ]:
            hs = schedule(points)
            an225_fin_part(fin,sign,r,hs)
            an225_fin_chevrons(markings,sign,r,hs[0],hs[-1])
        for side in (-1.,1.):
            an225_fin_panels(hardware,sign,side)
        for j in (1,2):
            an225_rudder(root,sign,j)
        # Aerodynamic bullet at the horizontal stabilizer/fin junction.
        tailboat(fin,"W",sign,15.551,5,[
            (77.891,10.431,.081,.091),(78.236,10.407,.318,.282),
            (78.89,10.393,.504,.461),(79.742,10.376,.546,.542),
            (80.679,10.373,.524,.488),(81.541,10.361,.461,.413),
            (82.533,10.343,.307,.273),(83.638,10.326,.104,.087),
            (84.,10.328,.021,.019)
        ],44)
        p = fin_station(sign,80.418,17.814,1.,.015)
        bead(hardware,"r",p,(.041,.047,.039),14,6)
        p = (15.551*sign,83.916,10.327)
        cylinder(hardware,"P",p,vec(p,AY,.084),.038,14,.018)
        finish(root,"port_fin" if sign>0 else "starboard_fin",fin)
    finish(root,"fin_trim",hardware)
    finish(root,"tail_colours",markings)


# Assembly: fan_modules

def d18_fan(g):
    # 33 individually profiled swept titanium blades. The damper shrouds
    # form a narrow secondary ring at roughly three quarters radius.
    for j in range(33):
        a = j*2.*pi/33.+.021
        rows = []
        for v in interval_cos(0.,1.,12):
            r = lerp(.341,1.162,v)
            le = 1.126-.109*v+.046*sin(pi*v)
            alpha = a+.015*v-.007*sin(2*pi*v)
            ax = .303-.047*v+.018*sin(pi*v)
            twist = .121+.117*v+.016*sin(pi*v)
            row = []
            us = interval_cos(0.,1.,11)
            for face,params in [(1.,us),(-1.,us[-2:0:-1])]:
                for u in params:
                    c = u*twist-.067*sin(pi*u)*(.73+.18*v)
                    b = alpha+(c+face*(.0158-.0039*v)*aerofoil(u))/r
                    row.append((r*sin(b),le+u*ax,r*cos(b)))
            rows.append(row)
        # Pair a convex suction face with a flatter pressure face.
        stripe_grid(g,rows,["i"]+["t"]*20+["i"])
    ring(g,"T",(0.,1.180,0.),AY,.864,.0038,99,6)
    # Rounded central spinner with an annular seam and countersunk screws.
    radial_surface(g,[(.716,.008,"s"),(.717,.077,"s"),(.719,.116,"s"),(.720,.126,"s"),
                      (.721,.143,"s"),(.736,.208,"s"),(.753,.247,"G"),(.755,.257,"s"),
                      (.761,.266,"s"),(.814,.316,"s"),(.914,.348,"s"),(1.034,.358,"G"),
                      (1.126,.36,"G"),(1.359,.369,"K"),(1.453,.372,"K")],64,2)
    cylinder(g,"s",(0.,.711,0.),(0.,.726,0.),.093,42)
    ring(g,"E",(0.,.716,0.),AY,.111,.004,40,5)
    ring(g,"T",(0.,.715,0.),AY,.097,.002,40,5)
    for a in circle(12):
        p = (.241*sin(a+.193),.745,.241*cos(a+.193))
        cylinder(g,"K",vec(p,AY,-.003),vec(p,AY,.011),.0051,8)
    # A small perforated cap and the eccentric witness line are visible
    # through the fan aperture, with a ring of countersunk screw heads.
    for j in range(1,7):
        r = .0125*j
        for a in circle(j*6):
            theta = a+.043*j
            x,z = r*cos(theta),r*sin(theta)
            pts = [(x+.0026*cos(t),.709,z+.0026*sin(t)) for t in circle(7)]
            patch(g,"K",pts)
    path = [(.661*r,y,-.7504*r) for r,y in ((.067,.71),(.104,.711),(.132,.718),(.204,.735),(.23,.74))]
    tube(g,"E",path,.0035,5)


def d18_stator(g):
    # Outlet guide vanes in the shadow of the rotating stage.
    for a in circle(56):
        rows = []
        for v in fracs(4):
            r = lerp(.352,1.173,v)
            y = 1.548+.039*v
            row = []
            for u,f in [(0.,0.),(.17,1.),(.50,1.),(1.,0.),(.50,-1.),(.17,-1.)]:
                t = a+(.121-.047*v)*u+.039*sin(pi*u)+f*.008
                row.append((r*sin(t),y+.261*u,r*cos(t)))
            rows.append(row)
        skin(g,"G",rows,True,False,True)
    # The dark annular backplane stops light spilling through the compressor.
    lathe(g,"K",ZERO,AY,[(1.946,1.188),(1.952,.031)],64,False,True)
    cylinder(g,"G",(0.,1.471,0.),(0.,2.023,0.),.371,44,.607)


def fan_modules(root):
    rotor = sheet()
    guide = sheet()
    d18_fan(rotor)
    d18_stator(guide)
    engine_instances(root,[("fan",rotor),("guide_vanes",guide)])


# Assembly: nacelles

def d18_duct(g):
    # Intake throat, rolled de-icing lip, reverser casing, fan bypass exit.
    lip = [
        (2.147,1.171,"G"),(1.526,1.17,"T"),(1.027,1.17,"l"),(.812,1.175,"l"),
        (.491,1.178,"l"),(.277,1.186,"n"),(.157,1.2,"n"),(.082,1.226,"n"),
        (.031,1.257,"n"),(.008,1.284,"n"),(.0,1.311,"n"),
        (.013,1.337,"n"),(.038,1.35,"n"),(.109,1.368,"n"),
        (.245,1.393,"l"),(.263,1.395,"W"),(.454,1.413,"W"),(.974,1.447,"W"),
        (1.536,1.466,"W"),(2.221,1.47,"W"),(2.916,1.464,"W"),(3.432,1.445,"W"),
        (4.026,1.416,"W"),(4.478,1.386,"W"),(4.84,1.334,"W"),(4.984,1.307,"l"),
        (5.01,1.291,"T"),(5.001,1.268,"S"),(4.973,1.256,"G"),(4.57,1.239,"G"),
        (4.265,1.183,"K"),(3.962,1.114,"K"),(3.327,1.087,"K")
    ]
    radial_surface(g,lip,104,2)
    for y in (.266,.531,1.37,2.971,3.022,4.011,4.776):
        ring(g,"I" if y in (.266,1.37,3.022,4.011) else "P",(0.,y,0.),AY,d18_radius(y)+.003,.0056,80,5)
    ring(g,"M",(0.,.296,0.),AY,1.187,.012,92,6)
    # Drain and two rows of fasteners on the intake flange.
    for j in range(72):
        a = 2.*pi*j/72.
        p = (1.398*sin(a),.308,1.398*cos(a))
        d = (sin(a),0.,cos(a))
        cylinder(g,"L",vec(p,d,-.004),vec(p,d,.007),.0083,6)
    # Total-pressure pickup is tucked just ahead of the fan plane.
    p = (.022,.917,1.172)
    cylinder(g,"i",p,vec(p,AZ,-.096),.0033,8,.0047)
    bead(g,"i",vec(p,AZ,-.086),(.008,.019,.006),10,6)
    for y,r in ((.059,1.239),(.148,1.204),(.209,1.194)):
        for j in range(96):
            a = 2.*pi*j/96.
            radius = r-.0038
            pts = []
            for t in circle(6):
                b = a+.0034*cos(t)
                pts.append((radius*sin(b),y+.005*sin(t),radius*cos(b)))
            patch(g,"T",pts,True)
    for a in circle(12):
        path = [(r*sin(a),y,r*cos(a)) for y,r in (
            (.224,1.188),(.149,1.199),(.083,1.223),(.03,1.253),(.006,1.283),
            (-.002,1.311),(.016,1.338),(.042,1.354),(.108,1.37),(.248,1.397)
        )]
        tube(g,"L",path,.003,5)


def d18_exhaust(g):
    # Recessed core and flared bypass exit. The two outlets are distinct ducts.
    radial_surface(g,[
        (3.271,.824,"K"),(3.987,.842,"G"),(4.632,.827,"T"),(4.952,.804,"q"),
        (5.212,.759,"q"),(5.888,.589,"q"),(6.102,.549,"q"),(6.214,.533,"E"),
        (6.247,.509,"G"),(6.231,.487,"K"),(6.016,.49,"K"),(5.497,.531,"K"),
        (5.131,.581,"G"),(5.036,.503,"G"),(4.99,.478,"G")
    ],72,2)
    lathe(g,"K",ZERO,AY,[(3.91,.75),(3.916,1.156)],56,False,True)
    cylinder(g,"K",(0.,4.72,0.),(0.,5.014,0.),.603,36)
    radial_surface(g,[(4.948,.269,"G"),(5.263,.186,"S"),(5.465,.072,"T"),(5.518,.018,"T")],32,3)
    for t in circle(24):
        rows = []
        for v in fracs(3):
            r = .187+.383*v
            row = []
            for u,q in [(0.,-.011),(.12,.0),(.184,.023),(.12,.034),(.0,.012)]:
                a = t+.33*u+q+.127*v
                row.append((r*sin(a),5.13+u,r*cos(a)))
            rows.append(row)
        skin(g,"S",rows,True,False,True)
    # Torqued bypass vanes, nozzle seams and the lower duct divider.
    for t in circle(18):
        ra = Vector((sin(t),0.,cos(t)))
        phase = Vector((cos(t),0.,-sin(t)))
        a = ra*.792+Vector((0.,4.13,0.))
        b = ra*1.202+Vector((0.,4.19,0.))+phase*.045
        moulding(g,"G",a,b,.076,.024,.005,phase)
    moulding(g,"G",(0.,4.215,-1.101),(0.,4.905,-1.046),.078,.483,.014)
    for side in (-1,1):
        for t in (.618,1.217,1.793,2.45):
            p = []
            for y,r in [(4.946,.804),(5.212,.759),(5.888,.589),(6.102,.549)]:
                p.append((side*r*sin(t),y,r*cos(t)))
            tube(g,"E",p,.0026,5)
    for y,r in [(4.963,.807),(6.194,.536)]:
        ring(g,"E",(0.,y,0.),AY,r,.004,62,5)
    # Streamlined tailpipe fillet beneath the pylon. The lip rides over
    # the inner duct immediately behind the bypass nozzle.
    rows = []
    for y,w,base,top in fair_profile([(4.817,.16,.727,1.251),
                                     (4.984,.228,.711,1.244),
                                     (5.071,.296,.672,1.181),
                                     (5.263,.31,.658,1.034),
                                     (5.477,.281,.609,.923),
                                     (5.801,.249,.556,.861),
                                     (6.057,.201,.518,.813),
                                     (6.186,.128,.521,.734)],5):
        mid = .5*(base+top)
        ringpoints = [(x,y,mid+z) for x,z in reversed(roundrect(2.*w,top-base,.04))]
        rows.append(ringpoints)
    skin(g,"E",rows,True,False,True)
    for sign in (-1,1):
        for y,z in [(4.987,.918),(5.128,.814),(5.209,.776)]:
            bead(g,"T",(sign*.291,y,z),(.007,.009,.009),8,4)


def nacelles(root):
    g = sheet()
    hot = sheet()
    d18_duct(g)
    d18_exhaust(hot)
    engine_instances(root,[("engine_cowl",g),("core_nozzle",hot)])


# Assembly: pylons

def d18_pylon_shape(no):
    x,y,z = d18_engines()[no]
    base = wing_plan(x)[0]-y
    lead = wing_section(x)[2]
    top = lead-z
    back = (11.089,10.918,10.711)[no]
    target = wing_at(1.,x,y+back,-1.).z-z
    inc = top-2.58
    # Stations in this table are relative to the polished intake lip.
    return [
        (.572,.026,1.397,1.405),(.792,.166,1.361,1.527),
        (1.242,.221,1.339,1.731+.111*inc),
        (1.691,.25,1.329,1.877+.22*inc),
        (2.225,.261,1.308,1.969+.301*inc),
        (base-.898,.288,1.267,2.039+.473*inc),
        (base-.492,.302,1.236,2.088+.58*inc),
        (base-.194,.331,1.214,2.127+.666*inc),
        (base+.026,.367,1.186,2.188+.726*inc),
        (base+.194,.389,1.144,2.276+.796*inc),
        (5.037,.397,1.084,min(top+.01,2.308+.781*inc+.589*(4.843-base))),
        (5.132,.401,.827,top-.156),(5.602,.418,.671,top+.016),
        (6.197,.421,.531,top+.001),(6.35,.419,.582,top-.006),
        (7.548,.397,.582+(target-.582)*.279,top-.037),
        (8.76,.295,.582+(target-.582)*.632,top-.119),
        (back-.26,.109,target-.054,top-.23),(back,.047,target+.026,top-.255)
    ]


def d18_mount(g,detail,sgn,no):
    x0,y0,z0 = d18_engines()[no]
    x0 *= sgn
    table = d18_pylon_shape(no)
    base_station = wing_plan(abs(x0))[0]-y0
    rows = []
    values = []
    for i in range(len(table)-1):
        ys = interval(table[i][0],table[i+1][0],6)
        values.extend(ys[:-1])
    values.append(table[-1][0])
    for s in values:
        w,b,t = spline(table,s)
        row = []
        for a in reversed(roundrect(2*w,t-b,min(.127,.52*w),5)):
            x,z = a
            zz = z+.5*(b+t)
            q = x*(1.-.209*clamp((zz-b)/(t-b)))
            # Blend the upper corners along the wing sweep, not a square post.
            sweep = q*sgn*.581*ease((s-base_station+1.14)/1.03)
            sweep *= ease((zz-b)/(t-b))*ease((6.44-s)/1.44)
            row.append((x0+q,y0+s+sweep,z0+zz))
        rows.append(row)
    skin(g,"W",rows,True,False,True)
    # The hot shield wraps the aft heel up to the service panels. Its front
    # edge follows the abrupt kink immediately behind the thrust reverser.
    lower = []
    for s in schedule(((4.89,6),(5.037,7),(5.132,7),(5.602,9),
                       (6.197,3),(6.35,14),(7.548,8),(8.06,0))):
        w,b,t = spline(table,s)
        row = []
        arc = [(0.,-.004)]
        arc.extend([(w-.127+.132*sin(a),.127-.132*cos(a)) for a in interval(.0,pi*.5,7)])
        lip = .15+.295*ease((s-5.057)/.51)
        arc.extend([(w+.005,h) for h in interval(.127,lip,5)[1:]])
        for x,h in [(a,bh) for a,bh in arc[::-1]]+[(-a,bh) for a,bh in arc[1:]]:
            row.append((x0+x*(1.-.209*clamp(h/(t-b))),y0+s,z0+b+h))
        lower.append(row)
    skin(detail,"E",lower)
    for side in (-1.,1.):
        for s in interval(6.283,8.042,14):
            w,b,t = spline(table,s)
            pts = []
            for h in interval(.126,.44,6):
                x = w*(1.-.209*clamp(h/(t-b)))+.01
                pts.append((x0+side*x,y0+s,z0+b+h))
            tube(detail,"T",pts,.006,5)
        for s in (1.82,2.483,4.016,5.987,7.61,8.082):
            w,b,t = spline(table,s)
            pts = []
            for h in interval(b+.133,t-.137,8):
                x = w*(1.-.209*clamp((h-b)/(t-b)))+.006
                swing = side*x*sgn*.581*ease((s-base_station+1.14)/1.03)
                swing *= ease((h-b)/(t-b))*ease((6.44-s)/1.44)
                pts.append((x0+side*x,y0+s+swing,z0+h))
            tube(detail,"I",pts,.005,5)
            for j in interval(.0,1.,max(3,int((t-b)*13))):
                h = lerp(b+.176,t-.149,j)
                x = w*(1.-.209*clamp((h-b)/(t-b)))+.008
                swing = side*x*sgn*.581*ease((s-base_station+1.14)/1.03)
                swing *= ease((h-b)/(t-b))*ease((6.44-s)/1.44)
                pt = (x0+side*x,y0+s+.031+swing,z0+h)
                cylinder(detail,"T",vec(pt,AX,-.004),vec(pt,AX,.003),.007,6)
        for s in interval(6.194,6.435,8):
            w,b,t = spline(table,s)
            path = []
            for h in (b+.611,b+.847):
                x = w*(1.-.209*clamp((h-b)/(t-b)))+.006
                path.append((x0+side*x,y0+s,z0+h))
            cylinder(detail,"G",path[0],path[1],.009,6)
        for s,offset,dy,dz in ((6.317,.717,.37,.341),(2.835,.469,.239,.084),
                               (3.709,.513,.184,.238),(1.861,.356,.226,.076)):
            path = []
            for a,h in xy_outline(s,offset,dy,dz,.025):
                w,b,t = spline(table,a)
                x = w*(1.-.209*clamp(h/(t-b)))+.006
                path.append((x0+side*x,y0+a,z0+b+h))
            tube(detail,"I",path,.005,5,True)
        for s in (2.392,3.422,6.916,7.557):
            w,b,t = spline(table,s)
            p = Vector((x0+side*(.909*w+.003),y0+s,z0+.5*(b+t)))
            for u in (-1,1):
                d = Vector((-.004*side,.041,.051*u))
                cylinder(detail,"O",p-d,p+d,.006,5)
    # Flush root transitions on the wing undersurface.
    for s in (2.181,):
        w,b,t = spline(table,s)
        p = (x0,y0+s,z0+1.385)
        bead(detail,"F",p,(.361,.696,.096),20,7)


def pylons(root):
    body = sheet()
    details = sheet()
    for sign in (-1,1):
        for j in range(3):
            d18_mount(body,details,sign,j)
    finish(root,"pylons",body)
    finish(root,"pylon_trim",details)


# Assembly: service_markings

def d18_badge(g,side,outer,cen,col):
    # Small Motor Sich roundel, with blue inner disc and red outer keyline.
    s,z = cen
    for r,k in ((outer,col),(outer*.873,"W"),(outer*.796,"B")):
        h = .017+(outer-r)*.26
        pts = [nacelle_point(side,s+1.398*r*cos(t),z+r*sin(t),h) for t in circle(27)]
        patch(g,k,pts,side<0)
    line = []
    for t in interval(0.,2.*pi,31):
        y = .58*outer*sin(t)
        k = .712*outer*cos(t)
        line.append((s+y+.367*k,z+k))
    nacelle_curve(g,"W",side,line,.031,.008)
    for v in (-.21,.0,.21):
        path = [(s+outer*(-.383+v),z-outer*.25),(s+outer*(.38+v),z+outer*.256)]
        nacelle_curve(g,"J",side,path,.031,.011)


def service_markings(root):
    paint = sheet()
    detail = sheet()
    for sign in (-1.,1.):
        # Four-point spear insignia, draped around either face of the barrel.
        bands = []
        for y in interval(.556,4.882,42):
            a = lerp(.684,-.047,(y-.556)/4.326)
            b = spline(((.556,.683),(1.94,.006),(4.882,-.048)),y,True)[0]
            bands.append((y,b,a))
        nacelle_art(paint,"B",sign,0.,bands,.009)
        bands = []
        for y in interval(.662,4.776,37):
            a = lerp(.692,.201,(y-.662)/4.114)
            b = spline(((.662,.691),(3.103,.268),(4.776,.20)),y,True)[0]
            bands.append((y,b,a))
        nacelle_art(paint,"Y",sign,0.,bands,.01)
        d18_badge(paint,sign,.115,(.892,-.296),"J")
        # Manufacturing insignia immediately aft of the roundel.
        for j in range(4):
            path = [(1.137+j*.024,-.267+j*.016),(1.247,-.217+j*.007)]
            nacelle_curve(paint,"B",sign,path,.021,.009)
        for j in range(3):
            path = [(1.121+j*.032,-.273),(1.233,-.345+j*.016)]
            nacelle_curve(paint,"B",sign,path,.021,.011)
        for y,z,w,h in [(.502,.127,.215,.471),(.595,.923,.244,.386),
                        (.577,-.852,.247,.499),(2.91,-.531,.226,.172),
                        (2.391,-.916,.171,.085),(3.216,-1.001,.271,.112)]:
            nacelle_curve(detail,"I",sign,xy_outline(y,z,w,h,.031),.008,.006,True)
        for v in interval(2.822,2.984,6):
            nacelle_curve(detail,"G",sign,[(v,-.602),(v+.016,-.47)],.013,.008)
        for y,z in [(.532,-1.024),(2.171,-.46),(2.292,-1.262),(4.043,-.843)]:
            nacelle_curve(detail,"D",sign,[(y-.039,z),(y+.039,z)],.012,.013)
        for z in (-1.095,-.607,.961):
            nacelle_curve(detail,"I",sign,[(.269,z),(1.376,z)],.006,.004)
        for y in (.363,.414,1.299,4.724):
            for t in interval(.293,pi-.33,19):
                z = d18_radius(y)*cos(t)
                a = nacelle_point(sign,y,z,.006)
                bead(detail,"L",a,(.006,.006,.006),6,3)
    engine_instances(root,[("nacelle_livery",paint),("engine_service",detail)])


# Assembly: rolling_gear

def an225_main_leg(g,side):
    # Bogie origin is the axle. The steerable castings share the same
    # exterior trunnion and brake housing.
    cylinder(g,"G",(-.627,0.,0.),(.627,0.,0.),.111,18)
    for sign in (-1.,1.):
        x = sign*.255
        cylinder(g,"S",(x,0.,0.),(x+.109*sign,0.,0.),.245,18,.216,.011)
        ring(g,"T",(x,0.,0.),AX,.225,.014,18,5)
        cylinder(g,"K",(x-.037*sign,0.,0.),(x+.036*sign,0.,0.),.125,16)
    offset = .148*side
    # Cast wheel carrier and the polished telescoping oleo.
    cylinder(g,"k",(.0,.0,-.114),(0.,-.069,.355),.175,18,.163,.022)
    cylinder(g,"k",(-.181,0.,0.),(.181,0.,0.),.167,16,.167,.017)
    cylinder(g,"M",(0.,-.061,.307),(0.,-.093,.379),.165,18)
    cylinder(g,"H",(0.,-.077,.314),(0.,-.141,.799),.109,18)
    cylinder(g,"k",(0.,-.123,.688),(0.,-.256,1.788),.167,20,.192,.019)
    for z,r,code in ((.693,.184,"T"),(.746,.195,"P"),(.916,.177,"T"),
                     (1.183,.189,"k"),(1.557,.215,"L")):
        p = (0.,-.038-.122*z,z)
        ring(g,code,p,(0.,-.13,1.),r,.016,16,5)
    # Shrouded slider. A loaded bogie shows only a narrow band of chrome.
    cylinder(g,"k",(0.,-.091,.461),(0.,-.139,.771),.153,18,.17,.012)
    ring(g,"G",(0.,-.103,.487),(0.,-.128,1.),.154,.017,18,6)
    for dx in (-.124,.124):
        a = (dx,-.096,.002)
        b = (dx,-.225,.092)
        c = (dx,-.268,.299)
        d = (dx,-.247,.429)
        tube(g,"k",[a,b,c,d],.046,9)
        for zh in (.142,.332):
            bolt = (dx,-.239,zh)
            cylinder(g,"T",vec(bolt,AX,-.036),vec(bolt,AX,.036),.038,8)
    moulding(g,"k",(0.,-.153,-.067),(0.,-.319,.122),.236,.162,.028)
    cylinder(g,"k",(-.161,-.299,.146),(.161,-.299,.146),.089,14,.092,.013)
    cylinder(g,"T",(-.175,-.299,.146),(.175,-.299,.146),.047,11,.048,.008)
    p = (0.,-.307,.181)
    cylinder(g,"k",p,(0.,-.335,.347),.081,13,.087,.012)
    moulding(g,"k",(0.,-.252,.302),(0.,-.204,.415),.248,.137,.02)
    for dx in (-.088,.088):
        moulding(g,"k",(dx,-.24,.033),(dx,-.355,.133),.064,.133,.014)
        cylinder(g,"k",(dx,-.33,.481),(dx,-.217,.624),.069,11,.046)
    # Two-part scissor with fork, pins and clevis.
    for d in (-1,1):
        x = d*.081
        q = (x,-.349,.493)
        cylinder(g,"P",(x,-.156,.195),q,.048,9,.055)
        cylinder(g,"P",q,(x,-.237,.781),.054,9,.047)
    for y,z in [(-.159,.194),(-.349,.493),(-.244,.777)]:
        cylinder(g,"T",(-.151,y,z),(.151,y,z),.041,11)
        cylinder(g,"L",(-.161,y,z),(.161,y,z),.03,8)
    # Lateral and longitudinal drag links reach into the wheel well.
    for direction in (-1,1):
        x = direction*.145
        cylinder(g,"k",(x,-.181,.757),(x,.012,.755),.052,11,.067,.007)
        cylinder(g,"L",(x,.012,.755),(.208*direction,.012,.755),.061,12,.053)
        cylinder(g,"k",(x,-.193,.789),(x,-.31,1.039),.042,9,.059)
    p = (0.,-.238,1.487)
    b = (-side*.934,-.54,1.643)
    cylinder(g,"k",p,b,.127,12,.117,.007)
    cylinder(g,"P",(0.,-.154,.767),b,.086,12,.11,.016)
    cylinder(g,"X",(0.,-.117,.979),(-side*.989,.048,1.381),.067,10,.079,.011)
    strip = (0.,-.281,.873)
    dart = (-side*.979,-.44,1.267)
    moulding(g,"k",strip,dart,.157,.102,.017,AY)
    for t in interval(.144,.864,5):
        mid = blend(strip,dart,t)
        cylinder(g,"G",vec(mid,AY,-.055),vec(mid,AY,.055),.039,10)
        cylinder(g,"R",vec(mid,AY,-.059),vec(mid,AY,.059),.03,9)
    for t in interval(.16,.83,5):
        mid = blend((0.,-.117,.979),(-side*.989,.048,1.381),t)
        cylinder(g,"G",vec(mid,AY,-.074),vec(mid,AY,.074),.033,8)
    cylinder(g,"k",(.0,-.151,1.109),(0.,.627,1.798),.077,10,.102,.008)
    cylinder(g,"k",vec(p,AX,-.204),vec(p,AX,.204),.131,12,.132,.011)
    for sign in (-1,1):
        path = [
            (sign*.203,-.068,.025),(sign*.204,-.158,.081),(sign*.198,-.229,.187),
            (sign*.185,-.361,.299),(sign*.179,-.418,.38),(sign*.18,-.425,.543),
            (sign*.167,-.403,.666),(sign*.169,-.343,.781),(sign*.17,-.214,.899),
            (sign*.191,-.266,1.263),(sign*.209,-.271,1.518)
        ]
        tube(g,"R",path,.016,7)
        for k in (2,8):
            bead(g,"L",path[k],(.019,.037,.024),8,5)
    tube(g,"T",[(offset,-.015,.023),(offset,.097,.193),(offset,.135,.268),
                  (offset,.118,.459),(offset,.046,.71),(offset,.028,.91)],.018,7)
    # An upper brace enters from beneath the sponson cheek.
    cylinder(g,"k",vec(p,AX,.134*side),(side*.551,-.335,1.808),.106,12,.081,.01)


def an225_nose_leg(g):
    cylinder(g,"T",(-.424,0.,0.),(.424,0.,0.),.117,18,.117,.015)
    for sign in (-1.,1.):
        x = .175*sign
        cylinder(g,"G",(x,0.,0.),(.273*sign,0.,0.),.156,18,.164,.013)
    cylinder(g,"T",(0.,0.,-.16),(0.,-.061,.251),.111,16,.119,.012)
    cylinder(g,"H",(0.,-.056,.223),(0.,-.166,.772),.098,18)
    cylinder(g,"k",(0.,-.139,.559),(0.,-.221,1.015),.164,18,.191,.014)
    for y,z,r in ((-.142,.602,.169),(-.177,.731,.201),(-.202,.868,.225)):
        ring(g,"L",(0.,y,z),(0.,-.183,1.),r,.024,20,6)
    for side in (-1,1):
        a = (side*.074,-.112,.198)
        b = (side*.086,-.351,.364)
        c = (side*.099,-.238,.632)
        cylinder(g,"P",a,b,.031,8,.044)
        cylinder(g,"P",b,c,.047,8,.039)
        tube(g,"G",[(side*.157,-.041,.02),a,b,c,(side*.16,-.169,.742)],.011,6)
        cylinder(g,"P",(0.,-.166,.632),(side*.443,-.244,.837),.051,9,.061)
    cylinder(g,"L",(-.121,-.351,.364),(.121,-.351,.364),.044,10)
    cylinder(g,"k",(-.517,-.186,.738),(.517,-.186,.738),.074,12,.072,.009)
    cylinder(g,"k",(0.,-.217,.613),(0.,.422,.935),.049,10,.067)
    cylinder(g,"G",(0.,-.141,.413),(0.,-.534,.901),.039,10,.057)


def rolling_gear(root):
    main = tires_and_rim(.635,.51)
    front = tires_and_rim(.56,.45,True)
    first_main = None
    first_nose = None
    frontstrut = None
    legs = sheet()
    an225_nose_leg(legs)
    for side in (-1,1):
        leg = sheet()
        an225_main_leg(leg,side)
        first_leg = None
        for i in range(7):
            x,y,z = side*4.063,34.429+1.674*i,.635*.961
            if i==0:
                first_leg = finish(root,"main_strut",leg,(x,y,z))
            else:
                duplicate(root,first_leg,(x,y,z))
            for direction in (-1,1):
                p = (x+direction*.515,y,z)
                wheel = on_axle(root,"main_wheel",main,first_main,p,direction)
                if first_main is None:
                    first_main = wheel
        x,y,z = side*.923,10.255,.56*.961
        if frontstrut is None:
            frontstrut = finish(root,"nose_strut",legs,(x,y,z))
        else:
            duplicate(root,frontstrut,(x,y,z))
        for direction in (-1,1):
            p = (x+direction*.401,y,z)
            wheel = on_axle(root,"nose_wheel",front,first_nose,p,direction)
            if first_nose is None:
                first_nose = wheel


# Assembly: wheel_enclosures

def an225_cover(g,side,y1,y2,low):
    # Each door has a shallow cylindrical cross-section, a folded hem,
    # three hinge tongues and the exposed ribs on the back of the panel.
    rows = []
    for t in fracs(11):
        row = []
        for y in interval(y1,y2,6):
            x = lerp(4.345,bay_width(y)-.011,t) + .014*sin(t*pi)
            z = lerp(low,bay_lip(y)-.037,t)
            row.append((side*x,y,z))
        rows.append(row)
    skin(g,"A",rows,False,side<0)
    back = [[(x-.032*side,y,z+.017) for x,y,z in row] for row in rows]
    skin(g,"G",back,False,side>0)
    for i in (0,-1):
        skin(g,"T",[[r[i] for r in rows],[r[i] for r in back]],False,(i==0)!=(side<0))
        skin(g,"T",[rows[i],back[i]],False,(i==0)==(side<0))
    for y in (y1+.063,(y1+y2)*.5,y2-.063):
        upper = bay_lip(y)-.037
        span = bay_width(y)-.011
        a = (side*4.308,y,low+.019)
        b = (side*(span-.037),y,upper+.025)
        moulding(g,"D",a,b,.032,.061,.007,AY)
        p = ((span-.006)*side,y,upper+.020)
        cylinder(g,"T",vec(p,AY,-.075),vec(p,AY,.075),.033,11)
        cylinder(g,"k",vec(p,AY,-.08),vec(p,AY,.08),.018,9)
        a = (side*(span-.049),y,upper-.097)
        b = (side*(span+.008),y,upper-.014)
        moulding(g,"I",a,b,.015,.071,.004,AY)
        for z in (upper-.081,upper-.031):
            x = lerp(4.345,span,(z-low)/(upper-low))+.016
            bead(g,"L",(side*x,y,z),(.011,.012,.011),8,4)
    for y in (y1+.125,y2-.145):
        cylinder(g,"T",(side*4.402,y,low+.163),(side*4.033,y,2.185),.022,9,.019)
        bead(g,"G",(side*4.111,y,2.231),(.134,.111,.083),10,5)


def an225_well(g,cover,side):
    # Side keel and shadowed crown of each well.
    rows = []
    for y in interval(33.47,45.58,50):
        cap = bay_lip(y)
        reach = bay_width(y)
        rows.append([(side*x,y,z) for x,z in [
            (2.255,1.451),(2.433,1.416),(2.792,1.476),(3.197,1.779),
            (3.279,2.152),(3.341,2.326),(3.437,2.392),(reach-.094,cap),
            (reach,cap)
        ]])
    skin(g,"K",rows,False,side>0)
    for end in (0,-1):
        extra = rows[end]
        edge = [(side*3.206,extra[0][1],2.414),(side*3.105,extra[0][1],1.976),
                (side*2.904,extra[0][1],1.772),(side*2.661,extra[0][1],1.578)]
        patch(g,"K",extra+edge,(end==0)==(side>0))
    for x,z,r,mat in ((3.357,2.297,.071,"T"),(3.824,2.347,.088,"G"),
                      (4.063,2.341,.097,"D"),(4.64,2.369,.071,"T")):
        cylinder(g,mat,(side*x,33.465,z),(side*x,45.585,z),r,12)
    for z in (1.946,2.036,2.092,2.214):
        cylinder(g,"T" if z<2.1 else "J",(side*3.263,33.46,z),(side*3.263,45.59,z),.021,8)
    edges = (33.479,34.941,36.615,38.289,39.963,41.637,43.311,45.569)
    for j in range(7):
        y = 34.429+j*1.674
        y1 = edges[j]+.008
        y2 = edges[j+1]-.008
        an225_cover(cover,side,y1,y2,1.595+.014*(j-3))
        beam = (side*3.261,y-.267,2.239)
        end = (side*4.671,y-.267,2.339)
        moulding(g,"k",beam,end,.164,.157,.028)
        moulding(g,"G",(side*3.751,y+.624,2.324),(side*4.236,y+.624,2.324),.181,.132,.023)
        pin = (side*4.052,y-.25,2.292)
        cylinder(g,"T",vec(pin,AX,-.246),vec(pin,AX,.246),.119,16,.12,.018)
        for x in [3.89,4.23]:
            ring(g,"k",(side*x,y-.25,2.292),AX,.12,.016,16,5)
        cylinder(g,"k",(side*4.08,y-.247,2.155),(side*4.335,y-.271,2.327),.157,15,.163,.012)
        for yy in [y-.46,y+.17]:
            p = (side*4.,yy,2.167)
            cylinder(g,"G",(side*3.246,yy,1.863),p,.056,11,.085)
            cylinder(g,"L",p,(side*4.584,yy,2.276),.037,10,.053)


def an225_nose_housing(g,side):
    # Split fairings around each steering leg.
    a = side*.923
    xvals = interval(a-.609,a+.609,18)
    yvals = interval(9.518,10.872,18)
    skin(g,"K",[[underside(x,y,.012) for x in xvals] for y in yvals],False,True)
    trim = xy_outline(a,10.195,1.277,1.411,.131,6)
    route = []
    for i,(x,y) in enumerate(trim):
        p = trim[(i+1)%len(trim)]
        for t in fracs(12)[:-1]:
            route.append(underside(lerp(x,p[0],t),lerp(y,p[1],t),.017))
    tube(g,"D",route,.017,6,True)
    for by in (9.574,10.823):
        path = [underside(x,by,.039) for x in xvals]
        tube(g,"T",path,.049,7)
        tube(g,"P",[vec(p,AZ,-.022) for p in path],.034,8)
    for step in (-1,1):
        cx = a+step*.566
        plate = []
        for x,drop in ((-.041,.061),(-.061,.107),(.055,.114),(.063,.084),
                       (.048,.043),(.003,.014),(-.031,.031),(-.041,.061)):
            plate.append([underside(cx+step*x,y,drop) for y in yvals])
        skin(g,"I",plate,False,step<0)
        for end in (0,-1):
            patch(g,"D",[row[end] for row in plate[:-1]],(step<0)==(end==0))
        for y in (9.76,10.575):
            p = underside(cx,y,.057)
            cylinder(g,"P",p,(a,y-.049,1.327),.033,11,.046)
            cylinder(g,"T",vec(p,AY,-.067),vec(p,AY,.067),.062,12)
        path = [underside(a+step*.536,y,.006) for y in interval(10.921,13.587,20)]
        tube(g,"I",path,.008,6)
    tube(g,"I",[underside(x,13.587,.007) for x in xvals],.007,6)
    path = [underside(a,y,.006) for y in interval(10.92,13.587,20)]
    tube(g,"I",path,.008,6)


def wheel_enclosures(root):
    housings = sheet()
    covers = sheet()
    front = sheet()
    for side in (-1,1):
        an225_well(housings,covers,side)
        an225_nose_housing(front,side)
    finish(root,"sponson_wells",housings)
    finish(root,"main_gear_doors",covers)
    finish(root,"nose_gear_doors",front)


# Assembly: ventral_fairings

def belly_vent(side,x,y,gap):
    # Inverse station line on the upswept afterbody.
    st = hull(y)
    lo,hi = st[3],2.86
    for j in range(17):
        z = (lo+hi)*.5
        if breadth(st,z)+sponson(y,z)<x:
            lo = z
        else:
            hi = z
    p = keel_surface((side*x,y,(lo+hi)*.5))
    return vec(p,AZ,-gap)


def ventral_fairings(root):
    lower = sheet()
    valves = sheet()
    for side in (-1,1):
        panel = []
        for y in interval(48.437,52.003,24):
            near = 2.306+.125*ease((y-50.047)/.078)
            far = 3.682-.247*ease((y-50.173)/1.75)
            panel.append([belly_vent(side,x,y,.013) for x in interval(near,far,13)])
        skin(lower,"e",panel,False,side>0)
        outline = panel[0]+[r[-1] for r in panel[1:]]+panel[-1][-2::-1]+[r[0] for r in panel[-2:0:-1]]
        tube(lower,"T",outline,.008,6,True)
        tube(lower,"S",[belly_vent(side,2.618,y,.019) for y in interval(48.443,52.0,18)],.007,6)
        for j,p in enumerate(outline):
            if j%2==0:
                bead(lower,"L",vec(p,AZ,-.006),(.009,.009,.007),7,4)
        # Recessed port behind a rolled, heat-tinted escutcheon.
        rings = []
        for r,gap in ((1.343,.014),(1.238,.022),(1.181,.028),(1.016,.032),
                      (.978,.039),(.936,.036),(.883,.032),(.78,.026),
                      (.571,.023),(.242,.022),(.012,.022)):
            rings.append([belly_vent(side,3.072+r*(.159*cos(a)+.023*sin(a)),
                                     50.169+.631*r*sin(a),gap) for a in circle(42)])
        for j,code in enumerate(("E","S","E","L","T","S","G","K","K","K")):
            skin(valves,code,rings[j:j+2],True,side>0)
        patch(valves,"K",rings[-1],side>0)
        for a in circle(12):
            p = belly_vent(side,3.072+1.13*(.159*cos(a)+.023*sin(a)),50.169+.715*sin(a),.034)
            bead(valves,"T",p,(.007,.012,.007),7,4)
        for y in (46.5,48.449,51.997,53.107,55.924):
            pts = [bodypt(side,y,t,.006) for t in interval(2.421,pi,27)]
            tube(lower,"I",pts,.007,6)
        for x in (.119,1.378,2.304):
            pts = [belly_vent(side,x,y,.009) for y in interval(45.833,53.378,52)]
            tube(lower,"I",pts,.007,6)
        # Belly reinforcement and drainage covers between the wheel tracks.
        for j in range(8):
            y = 33.592+j*1.687
            line = [(side*x,y,belly_profile(x)-.008) for x in interval(1.193,3.192,29)]
            tube(lower,"I",line,.011,8)
            if j<7:
                for n in (1,2,3):
                    points = [(side*x,y+.42175*n,belly_profile(x)-.004) for x in interval(1.207,3.16,23)]
                    tube(lower,"P",points,.007,6)
                for t in (1.225,2.269,2.78):
                    p = (side*t,y+.039,belly_profile(t)-.007)
                    bead(lower,"L",p,(.014,.014,.008),8,4)
        for y in interval(34.473,44.576,16):
            pts = [(side*x,y,belly_profile(x)-.003) for x in interval(.0,1.155,17)]
            tube(lower,"P",pts,.006,6)
        for xx in (1.146,1.186,1.247):
            zz = belly_profile(xx)-.008
            cylinder(lower,"I",(side*xx,33.487,zz),(side*xx,45.567,zz),.009,9)
    moulding(lower,"L",(-.361,34.825,1.291),(.361,34.825,1.291),.564,.046,.014)
    moulding(lower,"D",(-.261,34.827,1.267),(.261,34.827,1.267),.473,.025,.011)
    for sign in (-1.,1.):
        for s in (34.66,34.983):
            p = (sign*.31,s,1.27)
            bead(lower,"T",p,(.011,.013,.007),9,5)
    finish(root,"keel_plates",lower)
    finish(root,"belly_vents",valves)


# Assembly: forwarding_titles

def an225_stencil(g,sign,word,s,z,w,h,col="N",slant=.0,space=.116):
    faces = inscription(word,w,h,slant,space)
    for face in faces:
        points = [sidept(sign,s+sign*u,z+v,.013) for u,v in face]
        patch(g,col,points)


def an225_mriya(g):
    # The port legend is deliberately asymmetric. The broad inclined М and
    # short return on Я are drawn separately from the regular capitals.
    outlines = [
        [[(0.,0.),(.153,0.),(.491,.597),(.431,0.),(.555,0.),(.94,.60),
          (.835,0.),(1.065,0.),(1.213,1.),(1.041,1.),(.665,.397),(.714,1.),(.532,1.)]],
        [[(1.191,.0),(1.411,.0),(1.477,.389),(1.856,.389),(1.944,.466),
          (2.015,.925),(1.951,1.),(1.344,1.)],
         [(1.503,.521),(1.556,.872),(1.797,.872),(1.739,.521)]],
        [[(2.017,.0),(2.224,.0),(2.382,1.),(2.176,1.)]],
        [[(2.326,.0),(2.546,.0),(2.853,.362),(2.926,.362),(2.873,.0),(3.083,.0),
          (3.242,1.),(2.57,1.),(2.477,.928),(2.398,.442),(2.473,.362),(2.637,.362)],
         [(2.606,.50),(2.669,.865),(3.011,.865),(2.95,.50)]]
    ]
    for stroke in outlines:
        for face in cut_contours(stroke,.081):
            patch(g,"N",[sidept(1,10.888+.767*u,5.194+.534*v,.014) for u,v in face])
    for z,col in ((5.20,"Y"),(5.455,"U")):
        rows = [[(y,v) for y in interval(13.891,14.855,12)] for v in interval(z,z+.255,4)]
        side_strip(g,col,1,rows,.012)


def an225_notice(g,sign):
    s,z = (18.438,6.566) if sign>0 else (18.039,7.21)
    t = 0. if sign>0 else -.331
    for step,code,delta in ((.016,"N",.0),(.018,"Y",.014)):
        rows = []
        for v in interval(-.217+delta,.217-delta,6):
            rows.append([sidept(sign,s+sign*u,z+v+t*u,step) for u in interval(-.363+delta,.363-delta,7)])
        skin(g,code,rows)
    for i,v in enumerate((-.131,-.026,.082)):
        for f in small_type(.461 if i!=2 else .607,14):
            patch(g,"K",[sidept(sign,s+sign*u,z+v+t*u+w,.023) for u,w in f])


def forwarding_titles(root):
    nose = chart("lift_nose")
    g = sheet()
    cheek = sheet()
    alert = sheet()
    for sign in (-1,1):
        s = 5.869
        an225_stencil(cheek,sign,"ANTONOV",s-sign*.699,5.147,2.437,.228,"N",0.,.171)
        an225_stencil(cheek,sign,"225",s+sign*1.349,5.184,1.122,.304,"N",.011,.156)
        an225_stencil(g,sign,"INTERNATIONAL CARGO",11.712,7.414,5.526,.267)
        an225_stencil(g,sign,"TRANSPORTER",11.604,6.918,3.53,.265)
        for z,width,count in ((6.373,5.099,62),(6.161,2.827,36)):
            for face in small_type(width,count):
                patch(g,"D",[sidept(sign,11.799+sign*u,z+v,.013) for u,v in face])
        an225_notice(alert,sign)
    an225_mriya(g)
    print_mesh(nose,"visor_brand",cheek,(0.,8.015,7.522))
    print_mesh(root,"cargo_titles",g)
    print_mesh(root,"rescue_placards",alert)

# Assembly: visor_inscription

def visor_inscription(root):
    # The lifting nose carries a second set of legends across its lower skin.
    nose = chart("lift_nose")
    g = sheet()
    panels = sheet()
    for word,s,w,h in [
        ("ANTONOV",4.638,3.139,.318),("DESIGN BUREAU",5.019,2.485,.186),
        ("INTERNATIONAL CARGO",5.413,3.408,.205),("TRANSPORTER",5.767,2.12,.201)
    ]:
        for face in inscription(word,w,h,step=.059):
            patch(g,"N",[underside(x,s-v,.013) for x,v in face])
    for s,w,label,lw,n in ((6.169,2.476,"PHONE",.567,18),
                           (6.428,2.283,"FAX",.383,18),
                           (6.696,2.71,"E-MAIL",.644,21)):
        for face in inscription(label,lw,.116):
            patch(g,"N",[underside(x-.5*(w-lw),s-.058-v,.014) for x,v in face])
        for v in (.03,.084):
            for face in cut_contours([xy_outline(-.5*w+lw+.034,v,.022,.023,.003)],.032):
                patch(g,"N",[underside(x,s-z,.014) for x,z in face])
        for face in small_type(w-lw-.093,n):
            patch(g,"N",[underside(x+.5*(lw+.093),s-v,.014) for x,v in face])
    for sign in (-1,1):
        for x in (.12, .865, 1.297):
            path = [underside(sign*x,y,.007) for y in interval(7.032,9.189-.371*ease((.212-abs(x-.861))/.089),20)]
            tube(panels,"I",path,.007,6)
        path = [underside(x*sign,7.032,.007) for x in interval(.12,1.297,25)]
        tube(panels,"I",path,.007,6)
        for x in (.287,.718,1.194):
            a = underside(x*sign,8.763,.011)
            cylinder(panels,"G",a,vec(a,AY,.086),.034,11)
        for x in (.754,1.005):
            p = underside(x*sign,6.99,.009)
            bead(panels,"M",p,(.011,.011,.008),8,4)
    pivot = (0.,8.015,7.522)
    print_mesh(nose,"visor_titles",g,pivot)
    finish(nose,"visor_hatches",panels,pivot=pivot)


# Assembly: airline_crests

def an225_badge_point(slot,x,z,d):
    if slot==0:
        return sidept(1,15.804+.245*x,5.458+.264*z,.012+.411*d)
    return fin_station(slot,77.385+slot*x,13.039+z,1.,.017+d)


def an225_badge_shapes(g,slot,col,shapes,d):
    for face in cut_contours(shapes,.061):
        patch(g,col,[an225_badge_point(slot,u,v,d) for u,v in face])


def an225_world(g,slot):
    # Small cartographic emblem hand-built from oceans, graticule, coasts
    # and the monogram. No raster atlas or third-party font.
    an225_badge_shapes(g,slot,"j",[arc2(0.,0.,.979,.979,n=86)[:-1]],0.)
    an225_badge_shapes(g,slot,"o",[arc2(0.,0.,.954,.954,n=82)[:-1]],.0026)
    for i in (-3,-2,-1,0,1,2,3):
        line = []
        for side in (-1.,1.):
            for t in interval(-.933*side,.933*side,38):
                u = sin(i*.403)*sqrt(.954**2-t*t)
                line.append((u+.004*side,t))
        an225_badge_shapes(g,slot,"p",[line],.0046)
        line = []
        angle = i*.375
        for side in (-1.,1.):
            h = .948*cos(angle)
            z = .948*sin(angle)
            for t in interval(-h*side,h*side,22):
                line.append((t,z*(1.-.048*(1.-(t/h)**2))+.004*side))
        an225_badge_shapes(g,slot,"p",[line],.0049)
    continents = [
        [(-.505,.0),(-.453,.127),(-.298,.221),(-.221,.311),(.016,.314),(.093,.336),
         (.257,.284),(.321,.26),(.406,.066),(.469,-.041),(.548,-.055),(.47,-.212),
         (.36,-.258),(.367,-.389),(.298,-.517),(.188,-.599),(.104,-.704),(-.016,-.707),
         (-.056,-.587),(-.134,-.441),(-.116,-.171),(-.23,-.112),(-.386,-.153)],
        [(-.261,.353),(-.232,.461),(-.121,.463),(.022,.557),(.123,.55),(.062,.609),
         (.132,.717),(.179,.707),(.208,.753),(.149,.784),(.242,.878),(.187,.921),
         (.305,.895),(.438,.831),(.566,.755),(.686,.651),(.77,.557),(.844,.44),
         (.882,.35),(.824,.376),(.821,.182),(.73,.314),(.606,.32),(.569,.246),
         (.526,.286),(.389,.33),(.493,.167),(.452,.03),(.329,.259),(.265,.383),
         (.198,.363),(.192,.321),(.107,.37),(.123,.439),(.037,.42),(.072,.33),
         (-.061,.425),(-.108,.369)],
        [(-.953,.142),(-.884,-.064),(-.804,-.174),(-.736,-.238),(-.753,-.347),
         (-.704,-.401),(-.786,-.5),(-.881,-.354),(-.926,-.217)],
        [(-.698,.582),(-.551,.74),(-.41,.845),(-.298,.899),(-.26,.858),
         (-.359,.744),(-.472,.724),(-.625,.617)],
        [(-.048,.711),(.004,.817),(.081,.8),(.073,.732),(.006,.686)],
        [(-.16,.562),(-.137,.625),(-.112,.602),(-.088,.534),(-.144,.525)],
        [(.42,-.369),(.453,-.296),(.482,-.337),(.443,-.488)]
    ]
    for outline in continents:
        x = sum(u for u,v in outline)/len(outline)
        z = sum(v for u,v in outline)/len(outline)
        an225_badge_shapes(g,slot,"c",[outline],.0071)
        inside = [[(lerp(x,u,.956),lerp(z,v,.956)) for u,v in outline]]
        an225_badge_shapes(g,slot,"j",inside,.0096)


def an225_monogram(g,slot):
    beam = [(-.68,.106),(-.331,.106),(-.179,.754),(-.052,.803),(-.052,.106),
            (.089,.106),(.089,.256),(.189,.256),(.189,.106),
            (.315,.106),(.315,.256),(.431,.256),(.431,.106),(.677,.106)]
    beam.extend(bezier2(beam[-1],(.635,-.851),(.323,-.818),(.315,-.118),16)[1:])
    beam.extend([(.189,-.118),(.189,-.325),(.089,-.325),(.089,-.118),(-.052,-.118),
                 (-.052,-.325),(-.156,-.325),(-.156,-.118),(-.272,-.118)])
    beam.extend(bezier2(beam[-1],(-.366,-.806),(-.603,-.856),(-.68,.106),16)[1:-1])
    holes = [
        [(-.237,.106),(-.149,.481),(-.151,.106)],
        bezier2((-.55,-.118),(-.544,-.417),(-.446,-.424),(-.386,-.118),13),
        bezier2((.415,-.118),(.429,-.397),(.519,-.405),(.551,-.118),13)
    ]
    if slot==0:
        an225_badge_shapes(g,slot,"N",[arc2(0.,0.,1.,1.,n=54)[:-1]],.0)
        an225_badge_shapes(g,slot,"W",[arc2(0.,0.,.861,.861,n=52)[:-1]],.0046)
        an225_badge_shapes(g,slot,"B",[[(u*1.548,v*1.217) for u,v in curve] for curve in [beam]+holes],.0126)
    else:
        keyline = [[(u*1.055,v*1.04-.015) for u,v in beam]]
        an225_badge_shapes(g,slot,"N",keyline,.0115)
        an225_badge_shapes(g,slot,"W",[beam]+holes,.0147)


def an225_letter_ring(g,slot):
    for word,top in (("ANTONOV",1.),("AIRLINES",-1.)):
        grades = interval(-1.354,1.354,len(word))
        for j,ch in enumerate(word):
            alpha = .5*(grades[j]+grades[j+1])
            radius = 1.222 if top>0 else 1.224
            width = .291*letterform(ch)[0]
            for face in inscription(ch,width,.294):
                pts = []
                for x,h in face:
                    y = (radius+top*h)*sin(alpha)+x*cos(alpha)
                    z = (top*radius+h)*cos(alpha)-top*x*sin(alpha)
                    pts.append(an225_badge_point(slot,y,z,.002))
                patch(g,"N",pts)
    # The two dots at the equator are in fact little aircraft silhouettes.
    aircraft = [(.178,.0),(.146,.015),(.081,.021),(.002,.161),(-.021,.166),
                (.016,.021),(-.105,.014),(-.147,.056),(-.164,.056),(-.152,.0)]
    outline = aircraft+[(x,-z) for x,z in aircraft[-2:0:-1]]
    for side in (-1,1):
        path = [(side*(1.231+x),z) for x,z in outline]
        an225_badge_shapes(g,slot,"N",[path],.002)


def airline_crests(root):
    maps = sheet()
    lettering = sheet()
    for side in (-1,1):
        an225_world(maps,side)
        an225_monogram(maps,side)
        an225_letter_ring(lettering,side)
    an225_monogram(maps,0)
    print_mesh(root,"roundels",maps)
    print_mesh(root,"airline_name",lettering)


# Assembly: airworthiness_marks

def stencil_box(left,bottom,right,top,r):
    return xy_outline((left+right)*.5,(top+bottom)*.5,right-left,top-bottom,r)


def an225_code(ch):
    # Narrow square-sided registration stencil distinct from the cargo titles.
    if ch=="U":
        return [[(0.,1.),(0.,.126),(.017,.066),(.066,.017),(.129,.0),(.651,.0),
                 (.715,.017),(.762,.066),(.78,.127),(.78,1.),(.641,1.),
                 (.641,.159),(.612,.128),(.166,.128),(.139,.156),(.139,1.)]]
    if ch=="R":
        return [[(.0,.0),(.139,.0),(.139,.403),(.389,.403),(.617,.0),(.784,.0),
                 (.542,.403),(.639,.403),(.716,.434),(.762,.499),(.762,.877),
                 (.739,.949),(.677,.992),(.622,1.),(.0,1.)],
                stencil_box(.139,.534,.625,.869,.031)]
    if ch=="-":
        return [stencil_box(.013,.514,.77,.646,.012)]
    if ch=="2":
        return [[(.0,.683),(.138,.683),(.138,.84),(.167,.87),(.599,.87),(.628,.84),
                 (.628,.618),(.59,.574),(.113,.476),(.043,.446),(.012,.401),(.0,.32),
                 (.0,.0),(.777,.0),(.777,.13),(.137,.13),(.137,.296),(.151,.338),
                 (.644,.441),(.728,.489),(.766,.57),(.766,.871),(.728,.959),
                 (.652,1.),(.125,1.),(.055,.973),(.0,.908)]]
    if ch=="0":
        return [stencil_box(.0,.0,.768,1.,.131),stencil_box(.14,.13,.628,.87,.035)]
    if ch=="6":
        return [[(.769,.32),(.769,.437),(.745,.516),(.656,.567),(.137,.567),(.137,.831),
                 (.166,.872),(.593,.872),(.626,.836),(.626,.731),(.762,.731),(.762,.873),
                 (.739,.947),(.672,.99),(.611,1.),(.134,1.),(.06,.981),(.012,.913),
                 (.0,.854),(.0,.136),(.017,.061),(.071,.011),(.144,.0),(.625,.0),
                 (.707,.024),(.753,.077),(.769,.133)],stencil_box(.137,.126,.634,.437,.031)]
    return [stencil_box(.0,.0,.769,1.,.134),stencil_box(.139,.126,.63,.435,.038),
            stencil_box(.139,.56,.63,.872,.038)]


def an225_secondary_stripe(g,sign):
    rows = []
    for s in interval(41.968,50.526,58):
        lo,hi = spline(((41.968,3.402,3.405),(44.44,3.33,3.431),
                        (45.614,3.302,3.45),(47.21,3.396,3.494),
                        (48.98,3.512,3.554),(50.526,3.633,3.635)),s)
        rows.append([sidept(sign,s,z,.008) for z in interval(lo,hi,4)])
    skin(g,"B",rows,False,sign>0)


def airworthiness_marks(root):
    flight = sheet()
    wing = sheet()
    stripe = sheet()
    for j,ch in enumerate("UR-82060"):
        for poly in cut_contours(an225_code(ch),.107):
            plane = [(j*.988+u-3.843,v-.5) for u,v in poly]
            for sign in (-1,1):
                points = [sidept(sign,55.516+sign*x*.486,6.083+z*.526,.014) for x,z in plane]
                patch(flight,"K",points)
            # The larger mark on the lower port wing follows the swept ribs.
            points = []
            for x,z in plane:
                span = 30.29+x*.919
                lo,hi = wing_plan(span)
                station = lerp(lo,hi,.355)-z*1.214
                points.append(wing_at(1,span,station,-1.,.011))
            patch(wing,"D",points)
    for sign in (-1,1):
        an225_secondary_stripe(stripe,sign)
    print_mesh(root,"registration",flight)
    print_mesh(root,"underwing_registration",wing)
    finish(root,"secondary_stripe",stripe)


# Assembly: headlining

def visor_collar(sign,u):
    # The longitudinal shoulder line lies forward of the nominal frame plane.
    p = bodypt(sign,u,azimuth(hull(u),7.43))
    return visor_warp(p)


def brow_hardware(g,sign):
    pts = [visor_collar(sign,u) for u in interval(4.961,8.852,87)]
    # A rubber seal, a split flange and a separate conduit turn the corner
    # together underneath each cockpit cheek.
    for step,r,col in [(.068,.008,"D"),(.308,.011,"M"),(.751,.011,"H"),(1.,.013,"L")]:
        tube(g,col,[brow_corner(pt,step) for pt in pts],r,7)
    for j in range(2,len(pts)-1,2):
        bead(g,"e",brow_corner(pts[j],.477),(.008,.009,.007),7,3)
        if j%8==0:
            bead(g,"T",brow_corner(pts[j],.758),(.016,.012,.021),9,5)
    for j in range(41,len(pts),4):
        bead(g,"T",brow_corner(pts[j],.135),(.023,.026,.014),8,4)
    # A raised fairing encloses part of the pipe run.
    path = [brow_corner(p,.48) for p in pts[29:73]]
    tube(g,"Z",path,.034,8)
    for p in path[1::10]:
        bead(g,"e",p,(.047,.051,.051),11,7)


def headlining(root):
    g = sheet()
    liner = sheet()
    # Fill the front join without collapsing the entire winding to one point.
    p = visor_collar(1.,4.961)
    pts = [brow_corner(p,k) for k in interval(.0,1.,10)]
    for k in (.068,.308,.751,1.):
        a = brow_corner(p,k)
        b = (-a[0],a[1],a[2])
        cylinder(g,"D" if k<.1 else "L",a,b,.012,7)
    skin(g,"Z",[[a,(-a[0],a[1],a[2])] for a in pts])
    for sign in (-1.,1.):
        brow_hardware(g,sign)
    # The insulated liner spans the shoulder underneath the raised flight deck,
    # then continues aft to the pressure bulkhead.
    edges = [brow_corner(visor_collar(1.,u),1.) for u in interval(4.961,8.852,83)]
    profile = [(y,x) for x,y,z in edges]
    profile.extend([(8.041,1.908),(8.445,1.942),(9.467,1.991)])
    rows = []
    for y in interval(7.789,9.467,13):
        w = spline(profile,y)[0]
        rows.append([(-w,y,7.367),(-w,y,6.938),(-w+.03,y,6.896),
                     (w-.03,y,6.896),(w,y,6.938),(w,y,7.367)])
    skin(g,"X",rows,False,True)
    # Parallel diamond stitching with shallow inflated facets between seams.
    panels = []
    for y in schedule([(5.298,14),(5.647,83),(8.033,0)]):
        row = []
        span = max(.005,spline(profile,y)[0]-.024)
        for v in interval(-1.,1.,84):
            x = span*v
            a = (x+y-.46)/.718
            b = (x-y+.46)/.718
            loft = (abs(sin(a*pi)*sin(b*pi)))**.51
            edge = min(ease((span-abs(x))/.154),ease((8.033-y)/.126))
            z = 6.891-edge*(.011+.026*loft+.0032*cos(y*39.+sin(x*26.)))
            row.append((x,y,z))
        panels.append(row)
    skin(liner,"F",panels,False,True)
    for sign in (-1,1):
        tube(g,"e",[row[0 if sign<0 else -1] for row in panels],.013,7)
    for j in range(8):
        y = 5.459+j*.359
        span = spline(profile,y)[0]
        for k in range(-5,6):
            x = k*.359
            if abs(x)>span-.133 or (j+k)%2==1:
                continue
            tab = (x,y,6.864)
            d = (.056,.022,.0)
            moulding(g,"Z",vec(tab,d,-1.),vec(tab,d,1.),.052,.022,.009)
            cylinder(g,"e",(x,y,6.842),(x,y,6.869),.018,9)
    a = (.0,5.813,6.866)
    cylinder(g,"D",vec(a,AZ,-.016),vec(a,AZ,.036),.096,22,.109)
    ring(g,"M",vec(a,AZ,-.013),AZ,.099,.005,24,6)
    # Orange crossbeam, the parallel rods and staggered lightening apertures
    # behind the cockpit overhang.
    for y in (8.137,8.321):
        moulding(g,"O",(-2.131,y,6.806),(2.131,y,6.806),.077,.178,.024)
        for x in interval(-1.997,1.997,28):
            cylinder(g,"S",(x,y-.043,6.806),(x,y-.035,6.806),.046,13)
    for sign in (-1,1):
        for z in (6.723,6.863):
            cylinder(g,"T",(sign*.92,8.045,z),(sign*2.297,8.045,z),.029,12)
            cylinder(g,"O",(sign*1.038,8.045,z),(sign*1.887,8.045,z),.041,14,.041,.007)
        for x in (.926,1.207,2.023):
            moulding(g,"O",(sign*x,7.988,6.821),(sign*x,8.372,6.821),.067,.169,.023)
        for y in (8.624,8.956):
            x = 1.349*sign
            cylinder(g,"G",(x,y,6.753),(x,y,7.084),.103,18)
            cylinder(g,"w",(x,y,6.744),(x,y,6.763),.074,18)
        for y in (8.531,8.749,9.023):
            moulding(g,"X",(0.,y,6.849),(sign*1.873,y,6.849),.054,.153,.019)
        for i in range(4):
            points = [(sign*(1.254+.115*i+.04*cos(6.*s)),s,6.792+.028*sin(10.*s)) for s in interval(8.353,9.295,20)]
            tube(g,"T" if i%2 else "L",points,.013,6)
    finish(root,"cockpit_underframe",g)
    finish(root,"insulation",liner)


# Assembly: wing_slots

def slat_station(sign,x):
    section = wing_section(x)
    le,te = section[:2]
    end = le+(te-le)*.13-.012
    ys = interval_cos(le,end,24)
    lower = [(sign*x,y,wing_level(section,y,-1.)) for y in ys]
    recess = [(sign*x,)+slat_nose(section,u,True) for u in fracs(19)[-2:0:-1]]
    top = [(sign*x,y,wing_level(section,y,1.)) for y in ys[1:][::-1]]
    return lower+recess+top


def slat_segment(g,sign,a,b,move):
    rows = [slat_station(sign,x) for x in interval(a,b,max(4,int((b-a)*5.1)))]
    lower = (["u"]*14+["P"]*10) if move else (["n"]*14+["F"]*10)
    codes = lower+["I"]*19+lower[::-1]
    stripe_grid(g,rows,codes,sign<0)
    # Lap joints, dark end plates and the anti-ice lip.
    if b-a>.379:
        for x in (a+.024,b-.024):
            row = slat_station(sign,x)
            tube(g,"I",row,.008,6,True)
        for face in (1.,-1.):
            path = [wchord(sign,x,.103,face,.0045) for x in interval(a+.006,b-.006,17)]
            tube(g,"I",path,.005,5)


def slat_links(g,sign,x):
    # Stationary guides exposed when the leading edge travels forward.
    st = wing_section(x)
    y,z = slat_nose(st,.5)
    for side in (-1,1):
        d = side*.098
        f = min(1.,(st[1]-st[0])*.11)
        pos = (sign*(x+d),y-.004+.598*d,z-.096*d)
        moulding(g,"D",pos,vec(pos,AY,.106),.063,.226*f,.013)
        cylinder(g,"M",vec(pos,AX,-.068*f),vec(pos,AX,.068*f),.043*f,10)
        for h in (-.077*f,.077*f):
            p = vec(pos,AZ,h)
            cylinder(g,"L",vec(p,AY,-.022),vec(p,AY,.023),.012,8)
    start = (sign*(x-.152),y-.116,z+.0138)
    end = (sign*(x+.152),y+.077,z-.0138)
    cylinder(g,"T",start,end,.019*f,10)


def wing_slots(root):
    stationary = sheet()
    for sign in (-1,1):
        # Static saddles over two engine attachments and the landing lights.
        for a,b in ((11.31,11.37),(16.937,17.922),(20.945,21.714),
                    (24.545,25.561),(42.283,42.33)):
            slat_segment(stationary,sign,a,b,False)
        panels = sheet()
        for a,b in ((11.454,14.654),(14.679,16.836),(18.032,19.782),
                    (19.807,20.849),(21.806,24.449),(25.653,29.508),
                    (29.533,34.497),(34.523,38.797),(38.822,42.207)):
            slat_segment(panels,sign,a,b,True)
            if b-a>1.4:
                for u in (.137,.861):
                    slat_links(stationary,sign,lerp(a,b,u))
        pivot = wchord(sign,11.31,.13,0.)
        axis = wchord(sign,42.33,.13,0.)-pivot
        name = "port_slats" if sign>0 else "starboard_slats"
        group = finish(root,name,panels,pivot,pivot)
        animate(group,"flap",axis,sign*10.6,(0.,-.347,-.141))
    finish(root,"leading_shoes",stationary)


# Assembly: speed_brakes

def brake_panel(g,track,sign,r,a,b):
    rows = []
    for x in interval(a,b,27):
        front,rear = spoiler_edges(r,x)
        section = wing_section(x)
        ys = interval(front+.026,rear-.028,14)
        row = [(x*sign,y,wing_level(section,y,1.)-.032) for y in ys]
        row.extend([(x*sign,y,wing_level(section,y,1.)+.004) for y in reversed(ys)])
        rows.append(row)
    stripe_grid(g,rows,["P"]*14+["I"]+["W"]*14+["I"],sign<0)
    for x in (a+.023,b-.023):
        h,t = spoiler_edges(r,x)
        path = [wing_at(sign,x,y,1.,.009) for y in interval(h+.039,t-.043,15)]
        tube(g,"I",path,.007,5)
    for move in (False,True):
        path = []
        for x in interval(a+.051,b-.052,24):
            h,t = spoiler_edges(r,x)
            y = h+.041 if move else t-.046
            path.append(wing_at(sign,x,y,1.,.006))
        tube(g,"I",path,.009,6)
    # Inset ribs, hinge bearings and the fixed actuator bay.
    for t in (.089,.302,.493,.708,.907):
        x = lerp(a,b,t)
        h,bottom = spoiler_edges(r,x)
        p = wing_at(sign,x,h+.123,1.,-.036)
        q = wing_at(sign,x,bottom-.084,1.,-.036)
        moulding(g,"I",p,q,.048,.013,.003)
        p = wing_at(sign,x-.082,spoiler_edges(r,x-.082)[0]-.002,1.,-.012)
        q = wing_at(sign,x+.082,spoiler_edges(r,x+.082)[0]-.002,1.,-.012)
        cylinder(track,"T",p,q,.013,12)
        if t in (.302,.708):
            v = wing_at(sign,x,h+.156,1.,-.055)
            s = wing_at(sign,x,bottom-.103,1.,-.055)
            path = [v.lerp(s,u) for u in interval(.0,1.,7)]
            tube(track,"T",path,.006,7)


def speed_brakes(root):
    fixed = sheet()
    for sign in (-1,1):
        side = "port_" if sign>0 else "starboard_"
        for r in (1,2):
            panel = sheet()
            spans = [(4.14,11.253)] if r==1 else [(11.432,15.38),(15.47,19.747),
                (19.965,23.416),(23.493,27.316),(27.424,30.834),(30.915,34.421)]
            for a,b in spans:
                brake_panel(panel,fixed,sign,r,a,b)
            a,b = spans[0][0],spans[-1][1]
            pivot = wing_at(sign,a,spoiler_edges(r,a)[0],1.)
            end = wing_at(sign,b,spoiler_edges(r,b)[0],1.)
            name = side+("root_brake" if r==1 else "brakes")
            control = finish(root,name,panel,pivot,pivot)
            animate(control,"brake",end-pivot,sign*35.,(0.,.022,.048))
    finish(root,"spoiler_hinges",fixed)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Keep the yellow and blue stripes clean over a slightly cooler pearl belly.
    # Differentiate the six titanium fan discs and the warm weathered centrebodies.
    apply_finishes(root, [
        layer("W", "paint", .059, .337, .32, coat=(.508,.155), pitch=3.83),
        layer("Y B U", "paint", .086, .312, .28, coat=(.547,.134), pitch=3.83),
        layer("A", "paint", .113, .394, .31, coat=(.364,.172), pitch=3.57),
        layer("F P", "paint", .086, .391, .318, coat=(.411,.158)),
        layer("I D K", "trim", .077, .635),
        layer("Z X h", "paint", .102, .647, .345, coat=(.153,.327)),
        layer("b", "satin", .119, .809, .427, pitch=1.274),
        layer("k O", "paint", .189, .493, .336, coat=(.224,.231)),
        layer("V", "glass", .412, .096, coat=(.66,.056)),
        layer("C", "glass", .473, .125, coat=(.599,.074)),
        layer("w", "glass", .235, .099, coat=(.661,.054)),
        layer("M n", "alloy", .922, .328, .433, pitch=.919),
        layer("L u", "alloy", .842, .437, .452, pitch=1.144),
        layer("G", "satin", .27, .7, .315),
        layer("T t", "alloy", .804, .481, .427, pitch=.607),
        layer("i", "alloy", .927, .342, .342, pitch=.459),
        layer("s", "alloy", .682, .428, .371),
        layer("l", "satin", .084, .557, .274),
        layer("E q", "temper", .764, .58, .653, pitch=.931),
        layer("S e", "temper", .812, .511, .587, pitch=1.116),
        layer("R", "rubber", .018, .855, .688, colour="292b2e"),
        layer("Q", "rubber", .012, .893, .835, colour="373736"),
        layer("H", "chrome", .971, .137),
    ])
