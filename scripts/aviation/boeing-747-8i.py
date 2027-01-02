# Studio construction tools. Each part uses an indexed mesh and a local palette.
# Distances in metres. Longitudinal dimensions below are stations aft of the nose.
from math import sin, cos, tan, acos, asin, atan2, floor, radians, pi, sqrt, exp
from mathutils import Vector, Quaternion

ZERO = (0., 0., 0.)
AX = (1., 0., 0.)
AY = (0., 1., 0.)
AZ = (0., 0., 1.)
OFFSET = 38.125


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


def crown(g,col,start,n,center,rev=False):
    # Share the entire border of the last curved strip. A single n-gon would
    # force a planar tessellation of the long, nearly collinear glass edges.
    hub = len(g[0])
    g[0].append(center)
    for k in range(n):
        a,b = start+k,start+(k+1)%n
        g[1].append((b,a,hub) if rev else (a,b,hub))
    g[2].extend([col]*n)
    g[3].extend([True]*n)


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


def rubber_tyre(g,r,w,small):
    # A rounded radial carcass under static load. Grooves remain hollow at
    # the contact patch, rather than coinciding with the outer tread there.
    base = .47 if small else .443
    half = []
    for slot in ([.115,.364] if small else [.093,.316,.526]):
        z = 1.-.052*slot*slot
        half.extend([(slot-.031,z+.001,"Q"),(slot-.019,z,"K"),
                     (slot-.014,z-.018,"K"),(slot+.014,z-.018,"K"),(slot+.019,z-.001,"Q")])
    half += [(.567,.982,"Q"),(.622,.979,"Q"),(.738,.963,"Q"),(.814,.935,"Q"),
             (.886,.886,"Q"),(.909,.854,"Q"),(.944,.79,"R"),
             (.96,.74,"R"),(.968,.704,"R"),(.974,.679,"R"),(.98,.668,"Q"),
             (.98,.661,"R"),(.978,.659,"R"),(.985,.636,"R"),(.989,.595,"R"),
             (.98,.561,"R"),(.925,.511,"R"),(.872,base,"R")]
    profile = [(-x,k,c) for x,k,c in reversed(half)]+[(0.,1.,"Q")]+half
    rows = []
    angles = circle(64)
    for x,rad,mat in profile:
        row = []
        for a in angles:
            t = cos(a)
            z = max(-.961,rad*t-min(.0,t+.961)*ease((rad-.892)/.084))
            b = .989+.026*ease((-t-.822)/.174)
            row.append((w*.5*x*b,-r*rad*sin(a),z*r))
        rows.append(row)
    rows.append(rows[0])
    start = len(g[2])
    skin(g,"R",rows,True)
    for j,p in enumerate(profile):
        code = p[2] if p[2]==profile[(j+1)%len(profile)][2] else "Q"
        i = start+j*len(angles)
        g[2][i:i+len(angles)] = [code]*len(angles)
    for d,v in [(.487,.604),(.472,.761)]:
        ring(g,"R",(d*w,0.,0.),AX,v*r,r*.0041,51,5)


def wheel_sector(x,r,a):
    return (x,-r*sin(a),r*cos(a))


def alloy_spokes(g):
    # Twenty real pierced cooling slots with a raised machined edge.
    for j,a in enumerate(circle(20)):
        back,rim,bevel,face,border = [],[],[],[],[]
        for t in circle(16):
            u,v = cos(t),sin(t)
            u,v = u*(1.+.24*v*v),v*(1.+.24*u*u)
            k = a+u*(.073-.006*v)
            r = .154+.033*v
            back.append(wheel_sector(.076,r,k))
            rim.append(wheel_sector(.123,r,k))
            bevel.append(wheel_sector(.135,r+.002*v,k+.012*u))
            face.append(wheel_sector(.138,r+.005*v,k+.027*u))
            d = max(abs(u),abs(v))
            border.append(wheel_sector(.138,.154+.049*v/d,a+.05*pi*u/d))
        start = len(g[2])
        skin(g,"L",[back,rim,bevel,face,border],True)
        g[2][start:start+16]=["S"]*16
        g[2][start+48:start+64]=["k"]*16


def wheel_hub(g,w,small):
    # The main wheels have a dished alloy spider. The unbraked nose pair
    # retains a solid wheel face and a narrower removable centre cap.
    depth = .166 if small else .139
    if small:
        profile = [(-.176,.036),(-.173,.182),(-.181,.237),(-.219,.265),
                   (-.236,.283),(-.241,.298),(-.183,.293),(.185,.296),(.219,.307),
                   (.232,.303),(.233,.291),(.223,.275),(.208,.259),(.176,.242),
                   (.166,.214),(.166,.127),(.177,.10),(.184,.076),(.179,.015)]
    else:
        profile = [(-.158,.029),(-.16,.225),(-.194,.254),(-.218,.267),
                   (-.239,.284),(-.246,.297),(-.241,.304),(-.184,.309),
                   (.156,.309),(.21,.311),(.223,.306),(.224,.299),(.215,.293),
                   (.198,.286),(.165,.269),(.149,.255),(.138,.238),(.138,.202),
                   (.121,.198),(.077,.199),(.073,.153),(.073,.107),
                   (.138,.105),(.145,.105),(.157,.097),(.166,.026)]
        alloy_spokes(g)
    step = len(g[2])
    n = 56
    lathe(g,"k",ZERO,AX,profile,n,True)
    if not small:
        g[2][step+18*n:step+22*n]=["G"]*(4*n)
    g[2][step+7*n:step+9*n]=["T"]*(2*n)
    ring(g,"L",(.222,0.,0.),AX,.299,.005,52,5)
    lathe(g,"k",ZERO,AX,[(depth-.012,.093),(depth+.008,.099),(depth+.024,.093),
          (depth+.026,.084),(depth+.04,.08),(depth+.058,.081),(depth+.062,.073),
          (depth+.063,.028),(depth+.071,.025),(depth+.072,.012)],40,True)
    ring(g,"S",(depth+.016,0.,0.),AX,.095,.004,36,5)
    for a in circle(16 if small else 20):
        p = wheel_sector(depth-.006,.213,a+.05*pi)
        cylinder(g,"S",p,vec(p,AX,.014),.018,10,.016)
        cylinder(g,"L",vec(p,AX,.012),vec(p,AX,.025),.0129,6,.0102)
    for a in circle(4):
        p = wheel_sector(depth+.062,.045,a)
        cylinder(g,"T",p,vec(p,AX,.005),.0056,6)
    a = -.674 if not small else 1.9
    p = wheel_sector(depth+.032,.082,a)
    q = wheel_sector(depth+.018,.206,a)
    moulding(g,"k",p,q,.032,.017,.006,AX)
    cylinder(g,"k",vec(q,AX,-.016),vec(q,AX,.013),.022,15)
    cylinder(g,"S",vec(q,AX,.01),vec(q,AX,.017),.0087,6)
    if not small:
        # Brake stack and attachment plates on the back side of the wheel.
        lathe(g,"G",ZERO,AX,[(-.298,.128),(-.286,.162),(-.248,.205),
              (-.222,.227),(-.214,.241),(-.165,.251),(-.153,.251)],34,True)
        for d,v in [(-.228,.221),(-.214,.235),(-.197,.241)]:
            ring(g,"S",(d,0.,0.),AX,v,.008,33,5)
        for t in circle(12):
            cylinder(g,"T",wheel_sector(-.219,.198,t),wheel_sector(-.251,.198,t),.015,7,.012)


def tires_and_rim(r,w,small=False):
    assembly = sheet()
    rubber_tyre(assembly,r,w,small)
    wheel_hub(assembly,w,small)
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
    if ch=="I":
        return .217,[[(.0,.0),(.217,.0),(.217,1.),(0.,1.)]]
    if ch=="K":
        return .918,[[(0.,0.),(.216,.0),(.216,.325),(.325,.442),(.671,.0),(.918,.0),
                     (.478,.593),(.9,1.),(.623,1.),(.216,.591),(.216,1.),(0.,1.)]]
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
    if ch=="W":
        return 1.266,[[(0.,1.),(.222,1.),(.354,.299),(.535,1.),(.734,1.),(.906,.299),
                       (1.047,1.),(1.266,1.),(1.033,.0),(.793,.0),(.634,.624),(.471,.0),(.23,.0)]]
    if ch=="X":
        return .944,[[(0.,0.),(.254,.0),(.472,.365),(.685,.0),(.944,.0),(.608,.531),
                      (.914,1.),(.668,1.),(.474,.689),(.282,1.),(.029,1.),(.328,.519)]]
    if ch=="Y":
        return .933,[[(0.,1.),(.242,1.),(.473,.583),(.692,1.),(.933,1.),
                      (.572,.404),(.572,.0),(.36,.0),(.36,.404)]]
    if ch=="-":
        return .429,[[(0.,.349),(.429,.349),(.429,.506),(0.,.506)]]
    if ch=="4":
        return .794,[[(.416,.0),(.614,.0),(.614,.213),(.794,.213),(.794,.385),(.614,.385),
                       (.614,1.),(.425,1.),(0.,.379),(0.,.213),(.416,.213)],
                      [(.416,.385),(.209,.385),(.416,.71)]]
    if ch=="7":
        return .778,[[(0.,1.),(.778,1.),(.778,.823),(.354,.0),(.123,.0),(.561,.814),(0.,.814)]]
    if ch=="8":
        a = arc2(.383,.744,.351,.27,-45.,225.,25)+arc2(.383,.282,.383,.297,133.,407.,24)
        b = arc2(.383,.728,.144,.121,n=26)[:-1]
        c = arc2(.383,.292,.168,.141,n=28)[:-1]
        return .766,[a,b,c]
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


def barrel(y):
    # Y, half beam, waist, keel, crown, upper-lobe pinch. The upper deck
    # flattens off over the second pair of doors and washes out at station 34.
    if y < .331:
        r = sqrt(max(.000001,y))
        return (.984*r,5.446+.022*y,5.446-1.071*r,5.446+1.088*r,0.,0.,0.)
    a,b = spline([(0.,0.,0.),(1.8,0.,0.),(3.33,.025,.016),(4.38,.117,.026),
                  (5.19,.207,.068),(5.78,.25,.116),(6.31,.25,.096),
                  (7.13,.156,.05),(8.1,.032,.008),(9.24,.0,.0)],y)
    return spline([
        (.331,.566,5.453,4.830,6.072,0.),
        (.57,.765,5.455,4.652,6.244,.0),
        (1.117,1.117,5.466,4.321,6.628,.0),
        (1.59,1.334,5.474,4.070,6.912,.02),
        (2.34,1.605,5.479,3.739,7.304,.039),
        (3.18,1.866,5.481,3.436,7.719,.042),
        (4.08,2.093,5.48,3.165,8.148,.048),
        (4.42,2.174,5.48,3.071,8.396,.054),
        (5.08,2.297,5.478,2.916,8.999,.098),
        (5.62,2.392,5.475,2.795,9.333,.198),
        (6.32,2.510,5.468,2.669,9.578,.353),
        (7.38,2.67,5.459,2.502,9.734,.543),
        (8.51,2.819,5.45,2.36,9.798,.628),
        (10.,2.981,5.441,2.214,9.827,.668),
        (12.4,3.165,5.438,2.074,9.834,.678),
        (15.8,3.25,5.438,2.007,9.836,.682),
        (21.2,3.25,5.438,2.007,9.831,.682),
        (23.73,3.25,5.438,2.007,9.808,.678),
        (25.86,3.25,5.438,2.007,9.716,.644),
        (28.3,3.25,5.438,2.007,9.515,.492),
        (32.24,3.25,5.438,2.007,9.032,.156),
        (34.56,3.25,5.438,2.007,8.818,.012),
        (36.74,3.25,5.438,2.007,8.795,0.),
        (48.24,3.25,5.438,2.007,8.795,0.),
        (50.06,3.25,5.452,2.078,8.795,0.),
        (52.43,3.25,5.519,2.288,8.795,0.),
        (54.1,3.236,5.601,2.514,8.795,0.),
        (55.82,3.178,5.728,2.81,8.809,0.),
        (57.87,3.061,5.921,3.232,8.842,0.),
        (60.,2.828,6.133,3.688,8.896,0.),
        (61.24,2.666,6.248,3.949,8.91,0.),
        (63.22,2.345,6.463,4.37,8.875,0.),
        (66.05,1.84,6.859,4.96,8.867,0.),
        (69.98,1.135,7.378,5.80,8.903,0.),
        (71.65,.848,7.574,6.158,8.915,0.),
        (72.6,.699,7.691,6.378,8.887,0.),
        (73.33,.570,7.771,6.581,8.75,0.),
        (73.84,.446,7.874,6.922,8.448,0.),
        (74.13,.336,7.948,7.434,8.301,0.),
        (74.20,.304,7.954,7.617,8.265,0.)
    ],y)+[a,b]


def softmin(a,b,s):
    return min(a,b)-.25*s*max(0.,1.-abs(a-b)/s)**2


def coaming(x,y,z):
    # Two intersecting planes for each windscreen half. Ease them into the
    # nose and crown, leaving short straight edges along the window posts.
    if y<2.17 or y>8.45 or z<6.89:
        return z
    r = .024+.63*ease((4.615-y)/1.1)
    d = sqrt(x*x+r*r)-r
    a = 8.367+.892*(y-4.416)-.623*d+.173*ease((4.49-y)/.93)
    b = 8.458+.476*(y-5.211)-1.541*(abs(x)-.965)+.69*max(y-6.35,0.)**2
    cap = softmin(a,b,.052)+.017
    t = ease((cap-7.22)/1.11)*ease((9.446-cap)/.475)
    return lerp(z,softmin(z,cap,.094),t)


def barrel_cut(y,frame,s,c):
    w,center,keel,top,pinch,a,b = frame
    k = top-center if c>0 else center-keel
    x = s*w*(1.-c*c*(pinch*s**4+a+b*s*s) if c>0 else 1.)
    return x,y,coaming(x,y,center+k*c)


def barrel_x(y,z,sgn=1.,d=0.):
    frame = barrel(y)
    w,center,keel,top,pinch,a,b = frame
    c = (z-center)/(top-center if z>center else center-keel)
    s = sqrt(max(.0,1.-c*c))
    x = w*s*(1.-c*c*(pinch*s**4+a+b*s*s) if c>0 else 1.)
    if coaming(x,y,z)<z-.00001:
        lo,hi = c,1.
        for i in range(14):
            c = (lo+hi)*.5
            x,u,v = barrel_cut(y,frame,sqrt(1.-c*c),c)
            if v>z:
                hi = c
            else:
                lo = c
    return (sgn*(x+d),y,z)


def barrel_z(x,y,sign=1.,offset=0.):
    frame = barrel(y)
    w,center,keel,top,pinch,a,b = frame
    s = clamp(abs(x)/w)
    if sign>0 and (pinch or a):
        lo,hi = s,1.
        for k in range(15):
            s = (lo+hi)*.5
            if s*w*(1.-(1.-s*s)*(pinch*s**4+a+b*s*s))>abs(x):
                hi = s
            else:
                lo = s
    c = sqrt(max(0.,1.-s*s))
    z = center+((top-center) if sign>0 else (keel-center))*c
    return x,y,coaming(x,y,z)+sign*offset


def liner_point(x0,y0,p,u,v,sgn):
    return (sgn*x0,y0+sgn*u,p+v)


def divided_loop(pts,step=.12):
    path = []
    for j,a in enumerate(pts):
        b = pts[(j+1)%len(pts)]
        n = int(max(abs(b[0]-a[0]),abs(b[1]-a[1]))/step)+1
        for k in range(n):
            path.append((lerp(a[0],b[0],k/n),lerp(a[1],b[1],k/n)))
    return path


def drum(p,q):
    return 50.588+1.146*q+.18*ease((q-7.)/2.)


def frame_uv(w,h,r,th,step=.092):
    base = roundrect(w,h,r,7)
    inset = roundrect(w-th*2,h-th*2,max(.003,r-th),7)
    rows = [[],[]]
    for i,a in enumerate(base):
        n = int((Vector(a)-Vector(base[i-1])).length/step)+1
        for k,q in enumerate([base,inset]):
            for t in fracs(n)[:-1]:
                b,c = q[i-1],q[i]
                rows[k].append((lerp(b[0],c[0],t),lerp(b[1],c[1],t)))
    return rows


def panel_uv(w,h,r,step=.1):
    r = min(.499*w,.499*h,r)
    z0 = .5*h-r
    heights = [-z0-r*cos(a) for a in interval(0.,pi/2.,6)[:-1]]
    levels = heights+interval(-z0,z0,int(z0*2/step)+1)+[-z for z in reversed(heights)]
    grid = []
    n = int(w/step)+1
    for v in levels:
        dx = .5*w-r+sqrt(max(0.,r*r-max(0.,abs(v)-z0)**2))
        grid.append([(u,v) for u in interval(-dx,dx,n)])
    return grid


def frame_on_shell(g,s,y,z,w,h,r,col,th,d,step=.093,delta=0.):
    rows = []
    for k,loop in enumerate(frame_uv(w,h,r,th,step)):
        rows.append([barrel_x(y+u,z+v,s,d+k*delta) for u,v in loop])
    skin(g,col,rows,True,s<0)


def hull_label(g,side,y,z,word,w,h,col,d=.012):
    for poly in inscription(word,w,h,space=.117,step=min(h*.68,.074)):
        patch(g,col,[barrel_x(y+side*u,z+v,side,d) for u,v in poly])


def aperture(g,s,y,z,w,h,cover,tint="c",lift=.0,blind=False):
    # Pressed rim • elastomer bead • shadow gap • inset acrylic pane.
    # Coordinates wrap the noncircular forebody rather than sit on a chord.
    def power(a):
        return (abs(a)**.753)*(1 if a>0 else -1)
    path = [(power(cos(a))*.5*w,power(sin(a))*.5*h) for a in circle(48)]
    def point(u,v,d):
        return barrel_x(y+u,z+v,s,d+lift)
    if blind:
        profile = [(1.,.002,"I"),(.946,.003,cover),(.924,.004,cover)]
    else:
        band = "P" if cover=="B" else "I"
        profile = [(1.,.001,band),(.965,.006,"P"),(.915,.009,"T"),(.887,.011,"G"),
                   (.837,.009,"K"),(.807,.007,tint)]
    for j,(size,offset,colour) in enumerate(profile):
        loop = [point(u*size,v*size,offset) for u,v in path]
        if j:
            skin(g,old,[prev,loop],True,s<0)
        old,prev = colour,loop
    if blind:
        return
    # The acrylic pane has a shallow rise towards the middle. All inner rings
    # share vertices, giving the reflected sky a continuous surface.
    rows = [prev]
    for size in (.712,.38,.127):
        depth = .00831-.00131*(size/.807)**6
        rows.append([point(u*size,v*size,depth) for u,v in path])
    skin(g,tint,rows,True,s<0)
    crown(g,tint,len(g[0])-len(path),len(path),point(.0,.0,.00831),s<0)


def crane_paths(radius):
    # The wings sweep aft in station space, hence no negative object scale is
    # needed when printing opposite sides of the vertical stabilizer.
    path = [(-.866,.243),(-.858,.268),(-.732,.224),(-.703,.251),
            (-.278,.055),(-.283,.032),(-.518,.128),(-.53,.10)]
    path += bezier2((-.529,.096),(-.302,-.054),(-.023,-.083),(.169,.242),17)
    path += bezier2((.17,.243),(.413,.259),(.667,.229),(.862,.18),14)
    for x,y in [(.819,.132),(.742,.073),(.667,.001)]:
        v = .374-(.819-x)*.892
        path += bezier2((x,y),(x-.116,y+.033),(v+.135,y+.054),(v,y+.04),7)
        path += bezier2((v-.021,y+.013),(v+.12,y+.023),(x-.187,y+.011),(x-.021,y-.012),7)
    path += bezier2((.603,-.054),(.343,-.015),(.169,-.042),(.022,-.136),12)
    path += bezier2((.026,-.141),(.163,-.262),(.333,-.337),(.538,-.372),10)
    path += bezier2((.478,-.431),(-.055,-.337),(-.315,-.003),(-.857,.236),16)
    bird = [(u*radius,v*radius) for u,v in path]
    rim = [arc2(.0,.0,radius*k,radius*k,n=144)[:-1] for k in [1.,.973]]
    return rim+[bird]


def crane_art(radius):
    outer,inner,bird = crane_paths(radius)
    return cut_contours([outer,inner],.061)+cut_contours([bird],.056)


def fin_station(z):
    # Generous dorsal fillet, straight spar, then a rounded blade end.
    front,depth = spline([
        (8.37,54.34,.713),(8.86,57.46,.723),(9.,58.98,.72),
        (9.25,60.15,.71),(9.67,61.25,.685),(10.45,62.39,.657),
        (12.39,64.57,.57),(15.75,68.32,.397),(18.97,71.927,.217),
        (19.265,72.267,.19),(19.365,72.563,.162),(19.4,72.842,.128)
    ],z)
    return front,76.25+.397*(z-19.4),depth


def fin_hinge(z):
    return 70.36+.652*(z-12.04)


def symmetric_foil(t):
    t = clamp(t)
    return 10.*(.2969*sqrt(t)-.126*t-.3516*t*t+.2843*t**3-.1014*t**4)


def fin_xyz(y,z,s,offset=.0):
    front,aft,half = fin_station(z)
    u = (y-front)/(aft-front)
    body = half*symmetric_foil(u)+.008*clamp(u/.35)
    return (s*(body+offset),y,z)


def clip_arm(points,ky,kz,b):
    # Keep the positive side of an oblique hinge. This divides the painted
    # crest between the fixed fin and its separate rotating surfaces.
    result = []
    for j,p in enumerate(points):
        q = points[j-1]
        d = ky*p[0]+kz*p[1]+b
        e = ky*q[0]+kz*q[1]+b
        if (d>0.)!=(e>0.) and abs(d)>1.e-8 and abs(e)>1.e-8:
            result.append((lerp(q[0],p[0],e/(e-d)),lerp(q[1],p[1],e/(e-d))))
        if d>=-1.e-8:
            result.append(p)
    return result


def vane_shade(rows,i,j):
    # Use the corner angles of the original loft before cutting the paint.
    # The hinge lip and the return into the bearing have very unequal widths.
    center = Vector(rows[i][j])
    total = Vector(ZERO)
    for dz in (-1,1):
        if 0<=i+dz<len(rows):
            b = Vector(rows[i+dz][j])-center
            for dy in (-1,1):
                a = Vector(rows[i][j+dy])-center
                c = Vector(rows[i+dz][j+dy])-center
                total += norm((a-b).cross(c))*(a.angle(b)*dy*dz)
    return norm(total)


def crane_inlay(g,rows,first,begin,flap,normals):
    # Cut the enamel directly into the fin and each moving rudder. Keep the
    # original section edges as constraints, including the hinge recess.
    sign = 1 if flap else -1
    gap = .008 if flap else -.012
    z0,z1 = (rows[0][0][2]+.013,rows[-1][0][2]-.013) if flap else (9.02,18.30)
    # Rows start with the 16 bearing samples on a rudder or the 28
    # leading-edge intervals on the fixed fin. Use only the blue panels.
    j0,j1 = (16,44) if flap else (28,74)
    i0 = max(0,sum(row[0][2]<10. for row in rows)-1)
    i1 = min(len(rows)-1,sum(row[0][2]<14.85 for row in rows))
    stride = len(rows[0])
    sites = [(i,j) for i in range(i0,i1+1) for j in range(j0,j1+1)]
    xyz = [Vector(rows[i][j]) for i,j in sites]
    chart = [Vector((y-70,z-12)) for x,y,z in xyz]
    panels = [(i,j) for i in range(i0,i1) for j in range(j0,j1)]
    w = j1-j0+1
    paths,edges = [],[]
    for path in crane_paths(2.404):
        line = [(69.882+u,12.426+v) for u,v in path]
        line = clip_arm(line,.0,1.,-z0)
        line = clip_arm(line,.0,-1.,z1)
        line = clip_arm(line,sign,-.652*sign,-(fin_hinge(0.)+gap)*sign)
        start = len(chart)
        chart.extend(Vector((y-70,z-12)) for y,z in line)
        for j,p in enumerate(line):
            edges.append((start+(j-1)%len(line),start+j))
            paths.append((*line[j-1],*p))
    def scan(z):
        return [a+(y-a)*(z-b)/(v-b) for a,b,y,v in paths if (b>z)!=(v>z)]
    # Sample the printed field independently of the underlying panel pitch.
    # The domain includes the inner counter and the gaps between the feathers.
    pitch = .0205
    for z in interval(10.018,14.834,235):
        cuts = sorted(scan(z))
        for a,b in zip(cuts[::2],cuts[1::2]):
            n = int((b-a)/pitch)
            chart.extend(Vector((a+(b-a)*(i+.5)/n-70,z-12)) for i in range(n))
    # Interpolate both position and normal on the same parent triangle.
    # The two separately editable colours share a continuous reflection.
    shades = [vane_shade(rows,i,j) for i,j in sites]
    grid = [p.to_3d() for p in chart[:len(sites)]]
    def project(a,tri,field):
        return mathutils.geometry.barycentric_transform(
            uv[a].to_3d(),*(grid[k] for k in tri),*(field[k] for k in tri))
    drop = set()
    for s in (-1.,1.):
        # The station loop returns on the opposite side, so the original
        # quad diagonals also reverse in the projected drawing.
        source = []
        for i,j in panels:
            k = (i-i0)*w+j-j0
            if s>0:
                source.extend([(k,k+1,k+w+1),(k,k+w+1,k+w)])
            else:
                source.extend([(k,k+1,k+w),(k+1,k+w+1,k+w)])
        uv,_,faces,ids,_,owners = mathutils.geometry.delaunay_2d_cdt(
            chart,edges,source,1,.000012,True)
        old = {a:i for a,v in enumerate(ids) for i in v if i<len(sites)}
        new,changed = [],set()
        for face,tags in zip(faces,owners):
            owner, = tags
            cell = owner//2
            y,z = sum((uv[i] for i in face),Vector((0.,0.)))/3
            white = sum(c>y+70 for c in scan(z+12))%2
            if white or any(i not in old for i in face):
                changed.add(cell)
            new.append((face,owner,cell,"W" if white else "B"))
        indices = {}
        for f,parent,cell,col in new:
            if cell not in changed:
                continue
            i,j = panels[cell]
            drop.add(begin+i*stride+(j if s>0 else stride-2-j))
            for a in f:
                if a in indices:
                    continue
                tri = source[parent]
                if a in old:
                    u,v = sites[old[a]]
                    index = first+stride*u+(v if s>0 else stride-1-v)
                    direction = shades[old[a]]
                else:
                    index = len(g[0])
                    g[0].append((s*project(a,tri,xyz).x,uv[a].x+70,uv[a].y+12))
                    direction = norm(project(a,tri,shades))
                normals[index] = (s*direction.x,direction.y,direction.z)
                indices[a] = index
            g[1].append(tuple(indices[a] for a in (f if s>0 else reversed(f))))
            g[2].append(col)
            g[3].append(True)
    for values in g[1:]:
        values[:] = [v for i,v in enumerate(values) if i not in drop]


def finish_vane(parent,name,g,mark,normals,pivot=ZERO):
    layers = []
    for white in (False,True):
        group = sheet()
        remap = {}
        for f,col,smooth in zip(*g[1:]):
            if (col=="W")!=white:
                continue
            for i in f:
                if i not in remap:
                    remap[i] = len(group[0])
                    group[0].append(g[0][i])
            group[1].append(tuple(remap[i] for i in f))
            group[2].append(col)
            group[3].append(smooth)
        if white:
            # Keep the fixed crest on the fuselage root and each moving
            # section on its own rudder, preserving the original pivots.
            obj = finish(parent if pivot==ZERO else host,mark,group,pivot=pivot)
        else:
            host = obj = finish(parent,name,group,pivot,pivot)
        layers.append((obj.data,list(remap)))
    # Each colour stores split normals in its own local frame. Pass the
    # decoded rim directions from blue to white and back so they agree
    # even at grazing angles alongside the hinge. Keep the end caps flat.
    rim = set(layers[0][1]).intersection(layers[1][1])
    for step,(mesh,keys) in enumerate([*layers,layers[0]]):
        vectors = [normals.get(i,ZERO) for i in keys]
        mesh.normals_split_custom_set([vectors[i] if face.use_smooth else ZERO
                                       for face in mesh.polygons for i in face.vertices])
        if step<2:
            for loop,corner in zip(mesh.loops,mesh.corner_normals):
                i = keys[loop.vertex_index]
                if i in rim:
                    normals[i] = corner.vector.copy()
    return host


def wing_profile(x):
    # Spar coordinates, metres. An inflection at the outboard pylon
    # continues into the long, progressively raked tip.
    le = 21.562+.9196*x
    if x>20.91:
        le = 40.7908+.8386*(x-20.91)
    te = 38.111+.327*x
    if x>10.47:
        te = 41.5347+.452*(x-10.47)
    if x>12.98:
        te = 42.6692+.545*(x-12.98)
    if x>20.49:
        te = 46.7622+.5891*(x-20.49)
    if x>30.82:
        le,te = spline([(30.82,49.1013,52.8476),(31.36,49.57,53.201),
                        (31.83,50.112,53.523),(32.55,51.217,54.036),
                        (33.28,52.488,54.575),(33.93,53.751,55.081),
                        (34.117,54.173,55.241),(34.167,54.341,55.303),
                        (34.2,54.62,55.34)],x)
    # Surface heights include the static droop of the wing on the ground.
    low,high,incidence = spline([
        (2.54,2.535,4.638,.288),(4.23,2.784,4.59,.231),
        (5.53,2.981,4.566,.206),(7.82,3.372,4.656,.168),
        (10.35,3.812,4.892,.114),(12.,4.057,5.054,.078),
        (14.5,4.446,5.286,.042),(18.46,4.939,5.643,.018),
        (21.34,5.232,5.848,-.013),(24.,5.513,6.039,-.032),
        (28.,5.88,6.288,-.079),(31.,6.131,6.464,-.131),
        (32.,6.224,6.534,-.172),(33.,6.394,6.632,-.204),
        (34.,6.619,6.785,-.265),(34.2,6.72,6.8,-.29)
    ],x)
    return le,te,low,high,incidence


def wing_surface(profile,y,s=1.):
    le,te,low,high,angle = profile
    u = clamp((y-le)/(te-le))
    # Broad upper pressure plateau, forward loading, and a lower inflection
    # ahead of the rear spar. The closed hem has a finite trailing thickness.
    camber = (.534-.128*u+.105*sin(pi*u)-.044*sin(2.*pi*u)+angle*(.4-u))
    a = (1.-u)
    thick = sqrt(u)*a*(1.466+.167*a-.423*u-.337*exp(-13.*u))+.013*u
    z = camber+s*thick*(.796 if s>0 else .986)
    return low+(high-low)*z


def wing_xyz(s,x,y,face=1.,offset=0.):
    p = wing_profile(x)
    return s*x,y,wing_surface(p,y,face)+offset*face


def aft_joint(k,x):
    if k==1:
        return 36.611+.325*x
    if k==2:
        return 40.379
    if k==3:
        return 32.351+.671*x
    if k==4:
        return 32.462+.641*x
    return wing_profile(x)[1]


def aft_rear(x):
    return 37.377+.327*x


def fairing_height(k,x,y):
    z = wing_surface(wing_profile(x),y,-1.)
    h = aft_joint(k,x)
    return z-.182-.115*ease((y-h)/.39)


def hinge_axis(s,a,b,k):
    def point(x):
        y = aft_rear(x) if k==5 else aft_joint(k,x)
        p = wing_profile(x)
        z = .5*(wing_surface(p,y)+wing_surface(p,y,-1.))
        return Vector((s*x,y,z))
    return point(a),s*(point(b)-point(a))


def roller_cover(g,s,x,k,aft):
    # The perforated actuator rail is visible when the Fowler track unfolds.
    p = wing_profile(x)
    h = aft_joint(k,x)
    depth = .84 if k==3 else 1.
    te = p[1]
    length = te-h+(.998 if k==1 else 1.338)
    if aft:
        sections = [(.075,.339,.263),(.227,.349,.268),(.43,.35,.274),
                    (.416*length,.346,.296),(.60*length,.338,.31),(.71*length,.298,.273),
                    (.83*length,.225,.20),(.918*length,.134,.116),(.984*length,.045,.04),
                    (length,.012,.011)]
    else:
        sections = [(-2.87,.012,.015),(-2.56,.091,.101),(-2.13,.163,.166),(-1.64,.229,.221),
                    (-1.01,.284,.248),(-.387,.317,.263),(-.064,.335,.259)]
    rows = []
    for d,w,r in fair_profile(sections,4):
        y = h+d
        height = wing_surface(p,y,-1.)
        z = height-depth*(.173+.221*ease((d+.587)/.95))-.092*ease((d-1.32)/.94)
        ringrow = []
        for a in circle(36):
            v = cos(a)
            ringrow.append((s*(x+w*sin(a)),y,z+depth*r*v*(1.-.312*max(v,0.))))
        rows.append(ringrow)
    skin(g,"F",rows,True,s<0)
    patch(g,"P",rows[-1 if aft else 0],(s<0)==aft)
    # The split reveals the inside of both halves of the fairing.
    # Turn each shell back from the opening to its recessed rib. The rim
    # and the cavity wall remain separate smoothing regions.
    end = rows[0 if aft else -1]
    inner_sections = rows[:14] if aft else rows[15:][::-1]
    lining = []
    for row in inner_sections:
        center = (Vector(row[0])+Vector(row[len(row)//2]))*.5
        lining.append([Vector(pt).lerp(center,.044) for pt in row])
    skin(g,"G",[end,lining[0]],True,(s>0)==aft,False,False)
    skin(g,"G",lining,True,(s>0)==aft)
    patch(g,"G",lining[-1],(s>0)==aft)
    tube(g,"I",end,.009,7,True)
    if aft:
        y = h+.176
        z = wing_surface(p,y,-1.)-.178*depth
        for v in [-.214,.214]:
            moulding(g,"D",(s*(x+v),y,z-.114),(s*(x+v),y+.321,z+.087),.078,.082,.014)
        for u in [-1.,1.]:
            y = h+.438
            t = wing_surface(p,y,-1.)
            z = t-.399*depth
            cylinder(g,"I",(s*(x+.34*u),y,z),(s*(x+.352*u),y,z),.061,24,.053)
            cylinder(g,"T",(s*(x+.348*u),y,z),(s*(x+.356*u),y,z),.031,16)
    else:
        y = h-.114
        z = wing_surface(p,y,-1.)-.295*depth
        for v in [-.233,.233]:
            cylinder(g,"S",(s*(x+v),y-.298,z+.019),(s*(x+v),y+.158,z+.019),.043,16)
            cylinder(g,"M",(s*(x+v),y-.067,z+.019),(s*(x+v),y+.194,z+.019),.026,16)
        for d in [-.473,-1.09]:
            n = min((abs(line[0][1]-h-d),j) for j,line in enumerate(rows))[1]
            tube(g,"I",rows[n],.0045,6,True)


def ventral_section(y):
    # The centre-body has a nearly flat floor. At its widest, the two
    # shoulders carry into the wing root as a pair of soft scallops.
    # Each station gives half-width, keel, outside knuckle and top of cove.
    beam,keel,shoulder,crown = spline([
        (20.492,1.492,2.606,2.86,3.194),(20.817,1.931,2.533,2.912,3.436),
        (21.428,2.328,2.311,2.996,3.619),(22.112,2.589,2.125,3.122,3.957),
        (23.461,2.924,1.957,3.327,4.595),(24.921,3.373,1.88,3.548,4.967),
        (26.732,3.61,1.819,3.636,5.196),(29.54,3.674,1.781,3.462,5.033),
        (32.443,3.626,1.769,3.352,4.904),(34.79,3.549,1.762,3.296,4.727),
        (36.786,3.469,1.762,3.236,4.584),(39.245,3.347,1.762,3.173,4.334),
        (40.964,3.242,1.781,3.086,4.118),(41.754,3.143,1.818,3.003,3.884),
        (42.865,2.974,1.948,2.926,3.56),(43.557,2.897,2.086,2.846,3.388),
        (44.478,2.646,2.289,2.769,3.159),(44.856,2.357,2.462,2.798,3.05),
        (45.217,2.146,2.551,2.818,3.03)
    ],y)
    return beam,keel,shoulder,crown


def fillet_point(s,y,u,frame,pad=.0):
    b,k,a,c = frame
    cols = [(0.,0.,k),(.95,b*.481,k+.006),(1.8,b*.618,k+.046),
            (2.6,b*.74,k+.139*(a-k)),(3.3,b*.813,k+.28*(a-k)),
            (4.56,b*.943,k+.51*(a-k)),(5.17,b*.987,k+.723*(a-k)),
            (6.,b,a),(6.76,b*.987,a+.412*(c-a)),
            (7.46,b*.943,a+.853*(c-a)),(8.3,b*.883,c),(9.55,b*.56,c-.065)]
    x,z = spline(cols,u)
    t = pi*(u-.76)/10.7
    return (s*(x+pad*max(.0,sin(t))),y,z-pad*cos(t))


def floor_panel(x,y,pad=.0):
    frame = ventral_section(y)
    a,b = .0,5.36
    for j in range(14):
        u = (a+b)*.5
        q = fillet_point(1.,y,u,frame)
        if q[0]>abs(x):
            b = u
        else:
            a = u
    return (x,y,q[2]-pad)


def powerplant_origins():
    origins = []
    for s in [1.,-1.]:
        origins.append((s*11.93,27.25,2.56))
        origins.append((s*21.18,35.86,3.646))
    return origins


def nacelle_rotation(x):
    return (-.009,.0,(-.01856 if x>0 else .01856))


def powerplants():
    return [obj for obj in scene.objects if obj.get("part")=="genx_2b67"]


def spool_copies(label,g,rotate=.0):
    base = None
    for station in powerplants():
        if base is None:
            obj = finish(station,label,g)
            base = obj
        else:
            obj = duplicate(station,base,ZERO)
        if rotate:
            animate(obj,"fan",AY,rotate)


def polar(y,r,theta):
    return (r*sin(theta),y,r*cos(theta))


def annulus(g,origin,rows,n=96,flip=False):
    vs = []
    for y,r,material in rows:
        vs.append([vec(origin,polar(y,r,a),1.) for a in circle(n)])
    i = len(g[2])
    skin(g,rows[0][2],vs,True,flip)
    for j,row in enumerate(rows[1:]):
        g[2][i+j*n:i+(j+1)*n] = [row[2]]*n


def spinner_height(r):
    return 1.536-.565*max(.0,1.-(r/.369)**1.58)**.543


def fan_blade(r):
    # Circumferential sweep, axial station of the leading edge, angular
    # width, true chord depth and stagger. Eased inflection near the tip.
    return spline([
        (.352,-.134,1.57,.195,.535,.082,.131),
        (.378,-.129,1.581,.198,.541,.084,.129),
        (.457,-.103,1.584,.22,.54,.095,.121),
        (.578,-.073,1.533,.265,.515,.112,.115),
        (.735,-.053,1.486,.319,.491,.121,.107),
        (.863,-.06,1.457,.372,.474,.123,.094),
        (.992,-.083,1.467,.421,.462,.121,.075),
        (1.067,-.096,1.487,.449,.449,.117,.065),
        (1.131,-.091,1.51,.476,.441,.112,.053),
        (1.213,-.06,1.54,.496,.422,.105,.042),
        (1.276,-.029,1.557,.505,.407,.096,.035),
        (1.32969,-.007,1.579,.511,.391,.088,.034)
    ],r)


def genx_point(y,rad,angle):
    # The bellmouth is scarfed back below the horizontal diameter.
    correction = -.0716*rad*cos(angle)*(1.-ease((y-.226)/1.65))
    return polar(y+correction,rad,angle)
def nacelle_skin(y):
    sections = [(0.,1.406),(.014,1.465),(.048,1.517),(.101,1.554),(.169,1.58),
                (.284,1.608),(.456,1.639),(.721,1.672),(1.188,1.708),
                (1.721,1.732),(2.189,1.73),(2.643,1.702),(3.217,1.66),
                (3.952,1.612),(4.317,1.567),(4.618,1.512),(4.936,1.458),
                (5.218,1.391),(5.464,1.309)]
    return spline(sections,y)[0]


def contact_point(y,t,offset=.0):
    return genx_point(y,nacelle_skin(y)+offset,t)


def scallop(a,n):
    # Nearly straight flanks, a tighter-radius point and a rounded valley.
    u = acos(max(-1.,min(1.,cos(a*n))))/pi
    if u<.33:
        return u*u/.33*.5/.788
    if u>.906:
        return 1.-(1.-u)**2/.094*.5/.788
    return (u-.165)/.788


def cowl_rim(a):
    crown = cos(a)
    root = 4.927+.041*crown+.093*crown*crown
    extension = .318+.05*crown+.072*max(.0,crown)**4
    return root+extension*scallop(a,18)


def nozzle_rim(a):
    return 5.931+.182*scallop(a+.1,12)


def bearing_pin(g,p,ax,w,r,dark=False):
    v = norm(ax)
    base = Vector(p)
    cylinder(g,"S" if dark else "k",base-v*w*.5,base+v*w*.5,r,16,r,.004)
    for s in [1.,-1.]:
        a = base+s*v*(w*.5)
        cylinder(g,"L",a,a+s*v*.005,.77*r,12)
        cylinder(g,"G" if dark else "T",a+s*v*.004,a+s*v*.012,.44*r,8)


def hardline(g,color,points,r=.008,elbows=False):
    # Fair the elbows of a hydraulic line without changing its end fittings.
    vs = [Vector(points[0])]
    for k in range(1,len(points)-1):
        a,b,c = Vector(points[k-1]),Vector(points[k]),Vector(points[k+1])
        if elbows:
            # The short return over the brake body needs a constant-radius
            # elbow tangent to both runs, even where their lengths differ.
            u,v = norm(b-a),norm(c-b)
            d = min(.049,.416*(b-a).length,.416*(c-b).length)
            axis = norm(u.cross(v))
            angle = acos(max(-1.,min(1.,u.dot(v))))
            center = b-d*u+axis.cross(u)*(d/tan(.5*angle))
            arm = b-d*u-center
            for t in fracs(6):
                vs.append(center+Quaternion(axis,t*angle)@arm)
            continue
        u,v = b+(a-b)*.294,b+(c-b)*.294
        for t in fracs(4):
            vs.append(u*(1.-t)**2+2.*b*t*(1.-t)+v*t*t)
    vs.append(Vector(points[-1]))
    tube(g,color,vs,r,7)


def wheel_stations():
    return [(s*x,y,.6604*.961) for s in [1.,-1.] for x,y in [(5.5,35.87),(1.92,38.94)]]


def hydraulic_ram(g,p,q,r):
    a,b = Vector(p),Vector(q)
    d = b-a
    n = d.length
    lathe(g,"k",p,d,[(.027*n,r*.78),(.081*n,r),(.099*n,1.098*r),(.122*n,r),
                    (.606*n,r),(.626*n,1.058*r),(.668*n,1.058*r),(.687*n,.859*r)],22,True)
    cylinder(g,"H",a+d*.657,a+d*.96,r*.604,17)
    cylinder(g,"G",a+d*.908,b,r*.75,17)
    ring(g,"T",a+d*.677,d,r*.96,.005,22,5)


def bevel_plate(g,col,outline,d,rev=False):
    q = Vector(d)
    path = rounded_loop(outline,.026,5)
    wall = [p+q for p in path]
    start,n = len(g[0]),len(path)
    skin(g,col,[path,wall],True,rev,False,False)
    center = sum(path,Vector(ZERO))/n
    crown(g,col,start,n,center,not rev)
    crown(g,col,start+n,n,center+q,rev)
    # Clock each rolled edge section to the plate thickness, so that a long
    # straight edge followed by a short return cannot turn the rim inside out.
    rim = []
    for i,p in enumerate(path):
        tangent = norm(norm(path[(i+1)%n]-p)+norm(p-path[i-1]))
        side = norm(tangent.cross(q))
        axis = side.cross(tangent)
        rim.append([p+.007*(side*sin(t)+axis*cos(t)) for t in circle(9)])
    skin(g,col,rim+[rim[0]],True)


def line_clamp(g,pos,ax,r):
    c = Vector(pos)
    a = norm(ax)
    for s in [1.,-1.]:
        cylinder(g,"T",c+a*(.026*s),c+a*(.009*s),r*.894,9)
    cylinder(g,"L",c-a*.009,c+a*.009,r,6)


def gate_point(s,u,t,wing,d):
    if wing:
        y = lerp(lerp(34.876,36.105,u),lerp(35.128,36.094,u),t)
        z0 = wing_surface(wing_profile(5.802),y,-1.)
        x = 5.78+.244*t+.721*max(.0,(t-.337)/.663)+.091*(.5-u)*t
        z = lerp(z0,1.397,t)
    else:
        y = lerp(lerp(38.547,39.903,u),lerp(38.651,39.708,u),t)
        x = 3.238+.291*ease(t/.39)-.455*max(.0,(t-.37)/.63)
        z = lerp(2.818,.789,t)
    return s*(x+d),y,z


# Assembly: daylight_coatings

def daylight_coatings(root):
    # sRGB paint chips. The identifier is kept local to the mesh construction.
    for row in [
        ("W","Cloud white • fuselage enamel",(241,242,240),.045,.297,.36),
        ("B","Midnight blue • tail and titles",(12,25,56),.132,.269,.34),
        ("N","Dark navy • control surfaces",(14,28,61),.097,.33,.26),
        ("b","Tail inspection hatch",(23,39,71),.12,.31,.22),
        ("F","White • fairings",(234,236,235),.065,.315,.32),
        ("P","Upper wing • pearl grey",(212,216,217),.10,.344,.26),
        ("A","Wing • walkway paint",(179,185,191),.14,.384,.19),
        ("I","Steel tape",(161,164,171),.19,.407,.08),
        ("h","Rib • zinc chromate",(117,126,97),.24,.478,.05),
        ("X","Insulating seat",(118,117,113),.15,.41,.12),
        ("v","Interior • warm blinds",(194,190,183),.12,.48,.19),
        ("V","Triplex • flight deck glass",(17,27,44),.49,.105,.62),
        ("C","Triplex • gold coating",(38,45,51),.57,.146,.64),
        ("c","Cabin glass • blue-grey tint",(24,33,45),.39,.186,.57),
        ("d","Cabin glass • reflected light",(43,52,63),.42,.165,.47),
        ("u","Wing • nickel erosion strip",(190,194,197),.65,.32,.17),
        ("n","Intake • satin aluminium",(199,201,203),.57,.341,.14),
        ("l","Inlet • perforated liner",(92,95,99),.31,.55,.05),
        ("t","Composite fan blades",(42,46,51),.37,.23,.22),
        ("i","Titanium blade edges",(207,204,198),.61,.29,.24),
        ("s","Spinner • black coating",(32,34,38),.26,.384,.23),
        ("T","Titanium castings",(105,111,117),.66,.38,.14),
        ("S","Annealed steel",(94,91,91),.68,.436,.08),
        ("q","Nozzle lip • nickel",(186,185,181),.67,.377,.12),
        ("E","Cowl • warm metal",(128,117,105),.72,.414,.08),
        ("e","Centrebody • heat staining",(101,73,89),.64,.303,.19),
        ("o","Oxidised crown • purple",(75,57,90),.64,.285,.15),
        ("p","Oxidised crown • blue",(48,55,83),.63,.312,.16),
        ("m","Heat stain • outer ring",(118,104,110),.68,.411,.16),
        ("L","Brushed aluminium",(175,180,186),.69,.34,.154),
        ("M","Polished nickel",(214,217,221),.84,.231,.162),
        ("H","Piston • hard chrome",(224,225,228),.96,.166,.27),
        ("k","Coated landing gear",(171,175,174),.37,.36,.104),
        ("G","Graphite",(58,61,65),.41,.413,.068),
        ("D","Panel gaps",(91,98,103),.17,.493,.06),
        ("K","Deep shadow",(16,18,20),.085,.563,.0),
        ("Q","Vulcanised tread",(45,45,47),.009,.751,.0),
        ("R","Sidewall rubber",(38,38,41),.015,.608,.065),
        ("J","Safety red",(181,33,24),.12,.341,.17),
        ("Y","Ochre service markings",(246,166,7),.07,.318,.23),
        ("O","Flag • vermilion",(219,36,26),.08,.311,.22),
        ("r","Port • ruby lens",(246,32,18),.15,.192,.69,.41),
        ("g","Starboard • jade lens",(6,192,123),.16,.193,.64,.52),
        ("w","Quartz • landing light",(255,243,209),.23,.157,.61,.64),
        ("a","Amber indicator",(255,145,38),.16,.245,.37,.31),
    ]:
        register(*row)


# Assembly: pressure_shell

def tail_lamp(g,side):
    # Anchor the saddle to the annular shoulder, clear of the exhaust.
    # Each section gives depth, radial centre, half-height and angular span.
    rings = [(0.,.307,.0025,.264,"T"),(.003,.355,.047,.304,"T"),
             (.006,.358,.053,.324,"T"),(.011,.358,.053,.324,"T"),
             (.015,.358,.051,.318,"T"),(.017,.358,.047,.293,"T"),
             (.017,.358,.041,.271,"S"),(.017,.358,.035,.237,"k"),
             (.015,.358,.033,.231,"w"),(.017,.358,.030,.219,"w"),
             (.019,.358,.024,.176,"w"),(.020,.358,.017,.127,"w"),
             (.0205,.358,.008,.061,"w")]
    rows = []
    for depth,r,h,width,col in rings:
        row = []
        for a in circle(64):
            t = radians(142.)+width*sin(a)
            q = r+h*cos(a)
            row.append((side*q*sin(t),74.2+depth,7.954+q*cos(t)))
        rows.append(row)
    first = len(g[2])
    skin(g,"T",rows,True,side<0)
    g[2][first:] = [v[-1] for v in rings[:-1] for pt in range(64)]
    patch(g,"w",rows[-1],side<0)


def pressure_shell(root):
    g = sheet()
    # The diagonal field and APU break are baked into the shell surface.
    # This keeps the enamel continuous even at oblique viewing angles.
    angles = [(sin(a),cos(a)) for a in circle(224)]
    front = [.331*t*t for t in fracs(24)[:-1]]
    stations = front+schedule([(.331,28),(1.117,54),(3.92,52),(5.76,40),(7.2,50),(11.5,30),
                               (16.,36),(24.,55),(35.,29),(47.,30),(51.,0)])
    rows = []
    ids = []
    for y in stations:
        frame = barrel(y)
        rows.append([barrel_cut(y,frame,s,c) for s,c in angles])
        ids.append("W")
    for first,factor,amount,col in [(True,1.,45,"W"),(False,0.,70,"B"),(False,1.,22,"W")]:
        if first:
            left = [51.]*len(angles)
            right = []
            for s,c in angles:
                y = 57.
                for i in range(7):
                    x,y,z = barrel_cut(y,barrel(y),s,c)
                    y = drum(y,z)
                right.append(y)
        elif not factor:
            left = right
            right = [71.8+.411*c for s,c in angles]
        else:
            left = right
            right = [74.2]*len(angles)
        for t in fracs(amount)[1:]:
            row = []
            for i,(s,c) in enumerate(angles):
                y = lerp(left[i],right[i],t)
                row.append(barrel_cut(y,barrel(y),s,c))
            rows.append(row)
            ids.append(col)
    skin(g,"W",rows,True)
    g[2][:] = [c for c in ids[1:] for a in angles]
    patch(g,"W",rows[0],True)
    finish(root,"double_deck_monocoque",g)
    trim = sheet()
    for y,r,c in [(1.134,.008,"D"),(6.88,.0027,"P"),(10.413,.0026,"P"),(22.102,.0024,"P"),
                  (35.39,.0032,"P"),(47.36,.0033,"P"),(52.06,.0032,"P"),(63.71,.005,"b"),(72.29,.004,"I")]:
        frame = barrel(y)
        path = [barrel_cut(y,frame,s,k) for s,k in angles]
        tube(trim,c,path,r,6,True)
    for a in [pi/4,-pi/4,3*pi/4,-3*pi/4]:
        pts = []
        for y in interval(.118,1.096,34):
            f = barrel(y)
            pts.append(barrel_cut(y,f,sin(a),cos(a)))
        tube(trim,"F",pts,.0074,6)
    finish(root,"radome_bonds_and_splices",trim)
    exhaust = sheet()
    p = (0.,74.2,7.954)
    # The last fuselage frame is deeper below the centreline. Return its
    # asymmetric edge to a round APU collar using the same angular stations.
    seat = [Vector(p)+Vector((s,0.,c))*.302 for s,c in angles]
    skin(exhaust,"L",[rows[-1],seat],True,smooth=False)
    lathe(exhaust,"L",p,AY,[(0.,.302),(.016,.301),(.02,.29),(.018,.248)],len(angles))
    # Carry the steel roll into the hot liner and terminate the recess on
    # the last ring. The dark insert uses the liner's own edge vertices.
    n = len(angles)
    lip = [(.006+.012*cos(a),.248-.008*sin(a)) for a in interval(0.,pi*.5,12)]
    lathe(exhaust,"S",p,AY,lip,n)
    lathe(exhaust,"E",p,AY,[lip[-1],(-.17,.236),(-.35,.191)],n)
    crown(exhaust,"K",len(exhaust[0])-n,n,(0.,73.85,7.954))
    for side in (-1.,1.):
        tail_lamp(exhaust,side)
    finish(root,"tailcone_apu",exhaust)


# Assembly: flight_deck

def windshield(side,j,u,v,d=0.):
    if j==0:
        x0,y0 = .966*u,4.439+.777*u
        y0 -= .101*max(.0,1.-abs(u-.40)/.40)
        x1,y1 = .783*u,5.062+.541*u
    elif j==1:
        x0,y0 = .966+.241*u,5.216+.636*u
        x1,y1 = .783+.091*u,5.603+.25*u
    else:
        x0,y0 = 1.207+.192*u,5.852+.493*u
        x1,y1 = .874+.139*u,5.853+.492*u
    return barrel_z(side*lerp(x0,x1,v),lerp(y0,y1,v),1.,d)


def glazed_band(g,s,j,w,h,mx,my):
    def section(u,v,d):
        return windshield(s,j,u,v,d)
    def seat(u,v,d,weight=1.):
        # The metal retainer follows the curved fuselage, but the laminate
        # sits on a nearly planar seat. Ease the difference through the seal.
        x,y,z = section(u,v,d)
        if j==0:
            plane = 8.367+.892*(y-4.416)-.623*(abs(x)-.024)
        else:
            plane = 8.458+.476*(y-5.211)-1.541*(abs(x)-.965)
        return (x,y,lerp(z,plane+.017+d,weight))
    # Perimeter strip, compression seal and the slightly dished glass.
    for a,b,c,r,col in [(0.,0.,.010,.003,"D"),(.005,.004,.013,.005,"I"),
                        (.009,.008,.015,.005,"M"),(mx-.003,my-.003,.015,.012,"L"),
                        (mx,my,.019,.015,"K"),(mx+.005,my+.005,.021,.016,"G"),
                        (mx+.011,my+.011,.016,.016,"K"),(mx+.019,my+.020,.014,.016,"K")]:
        loop = []
        for q in range(4):
            u0,v0 = [(w-a-r,h-b-r),(a+r,h-b-r),(a+r,b+r),(w-a-r,b+r)][q]
            for angle in interval(q*pi/2.,(q+1)*pi/2.,4):
                loop.append(((u0+r*cos(angle))/w,(v0+r*sin(angle))/h))
            u1,v1 = [(a+r,h-b),(a,b+r),(w-a-r,b),(w-a,h-b-r)][q]
            x,y = loop[-1]
            n = 29 if q%2==0 and j==0 else 15
            loop.extend([(lerp(x,u1/w,t),lerp(y,v1/h,t)) for t in fracs(n)[1:-1]])
        row = [seat(u,v,c,ease((a-mx)/.011)) for u,v in loop]
        if a:
            skin(g,previous_col,[prev,row],True,s<0)
        prev = row
        previous_col = col
    rows = [prev]
    # Slight biaxial camber, tangent at the centre of each pane. Keep the
    # outer reveal on the seal, including its four small corner radii.
    hu = max(abs(u-.5) for u,v in loop)
    hv = max(abs(v-.5) for u,v in loop)
    for factor in [.918,.80,.67,.53,.4,.29,.20,.12,.06,.01]:
        row = []
        for u,v in loop:
            a,b = (u-.5)*factor,(v-.5)*factor
            rise = .002*(1.-(a/hu)**2)*(1.-(b/hv)**2)
            row.append(seat(.5+a,.5+b,.014+rise))
        rows.append(row)
    tone = "V" if j!=1 else "C"
    skin(g,tone,rows,True,s<0)
    crown(g,tone,len(g[0])-len(loop),len(loop),seat(.5,.5,.016),s<0)
    for vertical in (True,False):
        if vertical:
            total = 17
        else:
            total = [28,10,12][j]
        for k in range(total):
            for end in (0,1):
                if vertical and j and not end:
                    continue
                u = lerp(.061,.939,k/(total-1))
                v = (mx/w if vertical else my/h)*.53
                if end:
                    v = 1.-v
                a,b = (v,u) if vertical else (u,v)
                p = section(a,b,.0163)
                normal = norm((Vector(section(a+.002,b,.0163))-Vector(p)).cross(
                    Vector(section(a,b+.002,.0163))-Vector(p)))*s
                cylinder(g,"T",vec(p,normal,-.002),vec(p,normal,.0014),.0042,7)
                cylinder(g,"D",vec(p,normal,.0013),vec(p,normal,.0016),.0016,5)


def flight_deck(root):
    frames = sheet()
    trim = sheet()
    for s in (1.,-1.):
        for j,info in enumerate([(1.22,.761,.051,.041),(.532,.652,.042,.039),(.55,.663,.041,.046)]):
            glazed_band(frames,s,j,*info)
        # Pantograph and blade sit below the inner windscreen on this flight deck.
        def tip(u,v,d):
            return windshield(s,0,u,v,d)
        pts = [tip(u,-.036,.017) for u in interval(.46,.998,23)]
        tube(trim,"K",pts,.0082,7)
        tube(trim,"T",[tip(u,-.041,.026) for u in interval(.45,.99,22)],.0042,6)
        base = tip(.532,-.14,.033)
        cylinder(trim,"I",tip(.532,-.14,-.006),base,.023,14,.017,.003)
        post = tip(.716,-.038,.047)
        cylinder(trim,"L",base,post,.0082,12,.005)
        tube(trim,"G",[tip(.51,-.139,.034),tip(.68,-.096,.039),post],.005,8)
        for u in (.613,.737,.858):
            a,b = tip(u,-.041,.031),tip(.733,-.059,.054)
            cylinder(trim,"L",a,b,.0039,8)
        for x,y in [(.189,4.48),(.361,4.013)]:
            anchor = barrel_z(s*x,y,1.,.007)
            bead(trim,"G",anchor,(.017,.02,.01),14,8)
            end = vec(anchor,(s*.12,-.531,.842),.057)
            cylinder(trim,"S",anchor,end,.0108,9,.008)
            cylinder(trim,"K",vec(end,AX,-.013),vec(end,AX,.013),.0108,9)
    finish(root,"six_pane_flight_deck",frames)
    finish(root,"windshield_wiper_linkage",trim)


# Assembly: passenger_cabins

def passenger_cabins(root):
    # Actual grouping of the two decks. The first and last aperture alongside
    # the nose suite are plugs. The aft pairs beside the galley are asymmetric.
    low = [
        (1.527,14,(0,13)),(10.665,22,(0,2)),(23.877,12,(0,1,2,3,4)),
        (30.481,1,()),(31.497,1,()),(32.513,1,()),(36.366,17,()),(47.752,24,(0,1,2))
    ]
    for s in (1.,-1.):
        high = [(9.655,10,(0,)),(16.256,18,(15,16,17))]
        if s>0:
            high.append((25.4,2,()))
        for second,blocks in [(False,low),(True,high)]:
            g = sheet()
            n = 0
            clear = 0
            for y0,count,blocked in blocks:
                for j in range(count):
                    span = .508*j
                    if not second and y0==36.366:
                        span += .052*min(j,4)
                    y = y0+span
                    z = (8.443 if second else 5.78)+.0013*(y-5.)
                    blank = j in blocked
                    clear += 0 if blank else 1
                    n += 1
                    col = "d" if (n+int(9*s))%11 in [1,5] else "c"
                    if not blank and n%23==7 and y>17.2:
                        col = "v"
                    aperture(g,s,y,z,.298,.381 if second else .425,
                             "B" if y>drum(y,z) else "W",col,0.,blank)
            obj = finish(root,"upper_deck_glazing" if second else "main_deck_glazing",g)
            obj["glazed"] = clear
            obj["blanked"] = n-clear


# Assembly: boarding_doors

def placard(g,s,y,z,w,h,sign,col="J",d=.012):
    def p(u,v,b):
        return barrel_x(y+u,z+v,s,d)
    frame_on_shell(g,s,y,z,w,h,.01,col,.004,d)
    if sign:
        hull_label(g,s,y,z,sign,w*.773,h*.558,col,d)
    else:
        for j in range(4):
            a = .5*h-(.218+j*.173)*h
            u = .38*w*(1.-.13*(j%3))
            patch(g,col,[p(m,n,1.) for m,n in [(-u,a-.0014),(u,a-.0014),(u,a+.0014),(-u,a+.0014)]],s<0)


def exit_handle(g,s,y,z):
    # Flush outside handle with a central fulcrum, polished rim, and two recesses.
    path = [(.044,.0),(.039,.064),(.029,.192)]
    path += arc2(.0,.237,.026,.031,0.,180.,8)
    path += [(-.034,.183),(-.047,.059),(-.063,.0),(-.047,-.059),(-.034,-.183)]
    path += arc2(.0,-.237,.026,.031,180.,360.,8)
    path += [(.029,-.192),(.039,-.064)]
    oldrow = []
    for f,d,col in [(1.122,.012,"X"),(1.046,.018,"q"),(.916,.018,"G"),(.774,.013,"E"),
                    (.708,.016,"L"),(.64,.026,"M"),(.587,.027,"L")]:
        row = [barrel_x(y+u*f,z+v*f,s,d) for u,v in path]
        if oldrow:
            skin(g,old,[oldrow,row],True,s<0)
        old,oldrow = col,row
    patch(g,"n",oldrow,s<0)
    p = barrel_x(y,z,s,.0245)
    cylinder(g,"M",p,vec(p,AX,.006*s),.043,18,.039,.002)
    cylinder(g,"D",vec(p,AX,.0059*s),vec(p,AX,.0068*s),.014,12)
    for dv in (-.225,-.157,.18,.239):
        bead(g,"G",barrel_x(y,z+dv,s,.028),(.002,.004,.004),9,5)


def entry_door(g,ink,s,y,z,index):
    upper = index==5
    dark = index==4
    w,h,r = (1.153,1.68,.133) if upper else (1.088,1.983,.125)
    def P(u,v,d):
        return barrel_x(y+u,z+v,s,d)
    frame_on_shell(g,s,y,z,w,h,r,"P" if dark else "I",.052,.0033,.070,.002)
    frame_on_shell(g,s,y,z,w-.096,h-.096,r-.048,"F" if dark else "X",.007,.0057,.074,.0011)
    frame_on_shell(g,s,y,z,w+.032,h+.032,r+.016,"P" if dark else "F",.006,.008,.07,.0016)
    # Stainless threshold crescent and the lower strike plate.
    apron = [(-w/2.,-.5*h-.092),(w/2.,-.5*h-.092),(w/2.,-.5*h-.012),(w/2.-.066,-.5*h+.043),
             (w/2.-.128,-.5*h-.004),(.123-w/2.,-.5*h-.004),(.063-w/2.,-.5*h+.043),(-w/2.,-.5*h-.012)]
    for face in cut_contours([apron],.074):
        patch(g,"G",[P(u,v,.005) for u,v in face],s<0)
    for u in interval(-w*.43,w*.43,11):
        bead(g,"T",P(u,-h*.5-.05,.006),(.002,.005,.005),8,4)
    if upper:
        u = -.357
        frame_on_shell(g,s,y+u,z-.037,.061,.313,.012,"I",.008,.008)
        tube(g,"J",[P(-.241,v,.013) for v in interval(-.18,.209,7)],.007,6)
        patch(g,"J",[P(a,b,.013) for a,b in [(-.263,.204),(-.219,.204),(-.241,.244)]],s<0)
        placard(ink,s,y-.241,z+.273,.15,.055,"OPEN")
        placard(ink,s,y,z-.411,.162,.067,"EXIT")
        placard(ink,s,y+.235,z+.23,.31,.084,"")
        return
    aperture(g,s,y+.224,z,.295,.415,"B" if dark else "W","d",.002)
    yy = y-.133
    exit_handle(g,s,yy,z-.033)
    for center in [.272,-.515]:
        frame_on_shell(g,s,y-.552,z+center,.458,.057,.005,"P" if dark else "I",.004,.0093)
        for u in [-.689,-.556]:
            cylinder(g,"M",P(u,center-.028,.009),P(u,center+.029,.009),.007,8)
    if dark:
        for u,v,b,a in [(.012,.783,.188,.093),(-.145,.352,.31,.138)]:
            patch(g,"F",[P(x,z0,.012) for x,z0 in xy_outline(u,v,b,a,.018)],s<0)
    placard(ink,s,y,z+.791,.164,.083,"EXIT",d=.015)
    placard(ink,s,y-.138,z+.353,.279,.103,"",d=.015)
    placard(ink,s,y+.009,z+.159,.14,.057,"OPEN",d=.015)
    tube(g,"J",[P(-.134+.193*cos(a),.138+.139*sin(a),.011) for a in interval(.87,2.384,14)],.0087,7)
    patch(g,"J",[P(a,b,.012) for a,b in [(-.046,.22),(.017,.214),(-.012,.261)]],s<0)
    if index==0 and s>0:
        skin(g,"Y",[[P(u+.681,v,.009) for u,v in row] for row in panel_uv(.279,.448,.006)])
        hull_label(ink,s,y+.683,z-.15,"WILLKOMMEN",.245,.020,"W",.012)
        hull_label(ink,s,y+.658,z-.186,"WELCOME",.198,.02,"W",.012)
    if index==1:
        pts = [P(.0,-h/2.-.062,.004),P(.0,-h/2.-.175,.007),P(.014,-h/2.-.43,.009),
               P(.009,-h/2.-.67,.011)]
        tube(g,"J",pts,.011,7)


def boarding_doors(root):
    g = sheet()
    ink = sheet()
    for s in (1.,-1.):
        for i,y in enumerate([9.502,22.857,34.667,46.321,60.733,15.24]):
            z = 8.636 if i==5 else 5.782+.0013*(y-5.)
            entry_door(g,ink,s,y,z,i)
    finish(root,"upper_and_main_boarding_doors",g)
    print_mesh(root,"door_placards",ink)


# Assembly: carrier_titles

def sweep_letter(strokes):
    path = [strokes[0]]
    for edge in strokes[1:]:
        if len(edge)==2:
            path.append(edge)
        else:
            path.extend(bezier2(path[-1],edge[:2],edge[2:4],edge[4:6],10)[1:])
    return path


def title_letters(ch):
    # A separate cut mask is used for each stroke counter. Coordinated
    # overshoots give the round letters the same apparent cap height.
    if ch=="L":
        return [[(0,0),(88,0),(88,27),(30,27),(30,130),(0,130)]]
    if ch=="u":
        return [sweep_letter([(0,94),(0,40),(0,11,13,-2,37,-2),(51,-2,61,4,65,13),
                             (66,0),(92,0),(92,94),(64,94),(64,42),(64,28,57,22,46,22),
                             (35,22,28,29,28,43),(28,94)])]
    if ch=="f":
        return [sweep_letter([(0,94),(0,73),(17,73),(17,0),(45,0),(45,73),(67,73),
                             (67,94),(45,94),(45,98),(45,107,51,110,67,108),(67,130),
                             (31,136,17,126,17,99),(17,94)])]
    if ch=="t":
        return [sweep_letter([(0,94),(0,73),(16,73),(16,29),(16,7,29,-4,66,0),
                             (66,22),(49,20,44,26,44,35),(44,73),(65,73),(65,94),
                             (44,94),(44,120),(16,120),(16,94)])]
    if ch in "hn":
        start = 130 if ch=="h" else 94
        return [sweep_letter([(0,start),(0,0),(28,0),(28,51),(28,65,34,72,46,72),
                             (58,72,65,65,65,51),(65,0),(93,0),(93,54),(93,81,81,96,56,96),
                             (42,96,33,91,27,83),(27,start)])]
    if ch=="a":
        stem = sweep_letter([(2,65),(29,65),(29,73,36,76,47,76),
            (58,76,64,72,64,65),(64,60,59,59,51,58),(18,54,0,52,0,28),
            (0,9,13,-2,34,-2),(48,-2,60,2,65,11),(66,0),(92,0),(92,58),
            (92,85,79,96,47,96),(17,96,3,85,2,65)])
        counter = sweep_letter([(64,42),(64,26,55,20,42,20),(32,20,28,23,28,29),
                                (28,37,34,39,45,40),(55,41,62,42,64,43)])
        return [stem,counter]
    return [sweep_letter([(1,30),(4,6,21,-2,45,-2),(75,-2,89,10,89,29),
            (89,51,73,55,49,59),(34,61,29,64,29,68),(29,73,33,76,44,76),
            (53,76,58,73,59,67),(86,67),(83,86,70,96,44,96),(17,96,2,86,2,67),
            (2,48,12,42,40,37),(56,34,62,33,62,27),(62,21,57,18,46,18),
            (35,18,29,21,28,30)])]


def name_below(ch):
    if ch in "nau":
        return .649,[[(u*.007,v*.0075) for u,v in path] for path in title_letters(ch)]
    if ch=="i":
        return .163,[[(0.,0.),(.163,.0),(.163,.71),(0.,.71)],
                     [(0.,.846),(.163,.846),(.163,1.01),(0.,1.01)]]
    if ch=="r":
        return .43,[[(0.,.718),(.142,.718),(.16,.616),(.247,.713),(.43,.732),(.43,.567),
                     (.269,.566),(.168,.467),(.168,.0),(0.,.0)]]
    if ch=="e":
        shape = [(0.68,.312),(.171,.312)]
        shape += bezier2((.171,.311),(.173,.127),(.426,.053),(.494,.215),13)
        shape.extend([(.665,.215)])
        shape += arc2(.342,.356,.343,.366,-22.,-179.,14)
        shape += arc2(.342,.356,.343,.366,179.,0.,16)
        counter = arc2(.346,.434,.171,.15,0.,180.,14)
        return .682,[shape,counter]
    if ch in "bdo":
        ext = arc2(.338,.356,.337,.369,0.,360.,32)[:-1]
        if ch=="b":
            ext = [(.0,1.),(.172,1.),(.172,.642)]+arc2(.358,.356,.324,.367,124.,-130.,26)+[(.145,.0),(.0,.0)]
        if ch=="d":
            ext = [(.676,1.),(.506,1.),(.506,.642)]+arc2(.317,.356,.316,.367,57.,311.,26)+[(.536,.0),(.676,.0)]
        return .68,[ext,arc2(.341,.358,.178,.213,n=26)[:-1]]
    if ch=="g":
        outer = [(.664,.711),(.524,.711),(.519,.646)]+arc2(.314,.366,.314,.357,55.,307.,29)
        outer += [(.502,.103)]+bezier2((.50,.063),(.503,-.113),(.224,-.137),(.177,-.011),12)
        outer += [(.013,-.011)]+bezier2((.013,-.016),(.041,-.331),(.666,-.349),(.666,.046),17)
        return .666,[outer,arc2(.332,.365,.177,.205,n=26)[:-1]]
    return letterform(ch)


def aircraft_name(g,s,y0,z0,text):
    glyphs = [name_below(ch) for ch in text]
    step = 1.214/sum(v+.081 for v,a in glyphs)
    point = -.605
    for width,contours in glyphs:
        for face in cut_contours(contours,.263):
            patch(g,"B",[barrel_x(y0+s*(point+u*step),z0+v*.159,s,.006) for u,v in face])
        point += (width+.081)*step


def carrier_titles(root):
    mark = sheet()
    printwork = sheet()
    for side in (1.,-1.):
        # Put the word in readable order on both sides, and fit each vertical
        # stroke to the shoulders of the forward double bubble.
        for offset,ch in zip([0,99,201,277,353,459,568,672,774],"Lufthansa"):
            contours = [[(.01136*(offset+u-433.),.01153*v) for u,v in shape]
                        for shape in title_letters(ch)]
            for face in cut_contours(contours,.067):
                patch(mark,"B",[barrel_x(15.401+side*u,6.302+v,side,.0054) for u,v in face])
        for face in crane_art(.407):
            patch(printwork,"B",[barrel_x(5.881+u,7.145+.966*v,side,.0057)
                                 for u,v in face],side<0)
        aircraft_name(printwork,side,11.045,5.038,"Boeing 747-8")
        aircraft_name(printwork,side,11.045,4.840,"Brandenburg")
        hull_label(printwork,side,52.134,5.082,"D-ABYA",1.979,.382,"K",.006)
        cy = 53.684
        for j,col in enumerate(["Y","O","K"]):
            p = 4.879+j*.135
            z = p+.135
            skin(mark,col,[[barrel_x(y,h,side,.006) for y in interval(cy-.336,cy+.336,9)]
                           for h in [p,z]],False,side<0)
    print_mesh(root,"carrier_wordmark",mark)
    print_mesh(root,"brandenburg_and_registration",printwork)


# Assembly: static_ports

def fuselage_bung(g,s,y,z,r,darken):
    center = Vector(barrel_x(y,z,s))
    a = norm(Vector(barrel_x(y+.011,z,s))-center)
    b = norm(Vector(barrel_x(y,z+.011,s))-center)
    n = norm(a.cross(b))*s
    p = center+n*.006
    cylinder(g,"I" if darken else "F",center-n*.004,p,r,24)
    cylinder(g,"G" if darken else "I",p,p+n*.003,r*.68,22)
    cylinder(g,"K",p+n*.003,p+n*.004,r*.368,16)
    if r>.08:
        ring(g,"L",p+n*.002,n,.81*r,.043*r,26,6)


def static_ports(root):
    probes = sheet()
    crest = sheet()
    for s in (1.,-1.):
        for i,(y,z) in enumerate([(4.73,4.991),(4.635,4.569)]):
            p = Vector(barrel_x(y,z,s))
            axis = norm((s,-.208,-.11-i*.12))
            lathe(probes,"S",p,axis,[(-.015,.059),(.005,.052),(.019,.036),(.092,.03),(.125,.022)],19,True)
            tip = p+axis*.121
            direction = norm((-.086*s,-1.,-.036))
            lathe(probes,"E",tip,direction,[(-.026,.017),(-.012,.024),(.105,.019),(.174,.013),(.398,.0083)],16,True)
            ring(probes,"S",tip+direction*.08,direction,.018,.0024,14,5)
            cylinder(probes,"K",tip+direction*.397,tip+direction*.4,.0059,12)
        for y,z,r in [(5.084,5.461,.057),(5.184,4.047,.049),(14.94,4.023,.111),
                      (15.55,3.757,.089),(21.336,5.229,.042),(47.165,3.41,.094),
                      (55.287,3.557,.065),(62.4,5.66,.103),(63.04,6.869,.069),(63.03,7.094,.045)]:
            fuselage_bung(probes,s,y,z,r,True)
        # Five folded triangular facets below the emergency escape hatch.
        for i in range(5):
            a = pi*(.50+.4*i)
            center = Vector((8.0+.188*cos(a),8.633+.161*sin(a)))
            corners = []
            for j in range(3):
                t = a+pi*j*2./3.
                corners.append(center+Vector((.115*cos(t),.095*sin(t))))
            for j,col in enumerate(["X","I","G"]):
                patch(crest,col,[barrel_x(y,z,s,.008) for y,z in
                                [center,corners[j],corners[(j+1)%3]]],s<0)
        hull_label(crest,s,8.0,8.305,"STAR ALLIANCE",.605,.044,"G",.007)
        for y in [9.5,22.86,34.67,46.32]:
            tube(probes,"P",[barrel_x(t,7.006-.06*(t-y)**2,s,.0024)
                             for t in interval(y-.97,y+.775,25)],.008,7)
    finish(root,"airspeed_probes_and_static_ports",probes)
    print_mesh(root,"alliance_badges",crest)


# Assembly: service_panels

def hold_door(g,y,z,w,h):
    s = -1.
    small = w<1.2
    frame_on_shell(g,s,y,z,w,h,.162,"I",.014,.004,.067)
    frame_on_shell(g,s,y,z,w-.032,h-.032,.146,"P",.011,.006,.083)
    for u in [-.248*w,.248*w]:
        frame_on_shell(g,s,y+u,z+.257*h,.302,.202,.021,"I",.008,.005,.054)
    for j in range(5 if small else 10):
        p = y+(j+.5)*w/(5 if small else 10)-w*.5
        path = [barrel_x(p+v*w*.5,z+h*.5-.043,s,.003) for v in
                interval(-.186 if small else -.088,.186 if small else .088,5)]
        tube(g,"L",path,.012,8)
    for j in range(4 if small else 8):
        p = y+(j+.5)*w/(4 if small else 8)-w*.5
        frame_on_shell(g,s,p,z-h*.5+.095,.102,.064,.012,"I",.006,.005,.028)
    for a in [-.308,-.158]:
        y1 = y+w*a
        panel = panel_uv(.135,.089,.011,.035)
        skin(g,"I",[[barrel_x(y1+u,z+v-.041,s,.012) for u,v in row] for row in panel],False,True)
        tube(g,"T",[barrel_x(y1+u,z-.041,s,.016) for u in [-.043,.043]],.008,8)
    for z1 in (z-.147,z-.024):
        frame_on_shell(g,s,y-w*.5-.188,z1,.224,.101,.009,"I",.011,.006)


def service_panels(root):
    g = sheet()
    hold_door(g,13.369,3.592,2.813,2.092)
    hold_door(g,50.695,3.58,2.811,2.11)
    hold_door(g,54.292,3.641,1.104,1.182)
    for s in (1.,-1.):
        for y,z in [(56.677,3.746),(59.799,4.31)]:
            frame_on_shell(g,s,y,z,.482,.212,.023,"T",.011,.006)
            for i in range(8):
                p = y-.195+i*.055
                tube(g,"G",[barrel_x(p+.021*t,z+.081*t,s,.009) for t in interval(-1.,1.,4)],.007,7)
        for z in (4.811,6.33):
            for y0,y1,skip in [(4.219,8.345,.16),(11.68,20.977,.16),(37.01,44.886,.17),(47.988,53.64,.21)]:
                n = int((y1-y0)/skip)
                tube(g,"F",[barrel_x(y,z,s,.0004) for y in interval(y0,y1,n)],.0024,5)
    finish(root,"belly_cargo_hatches",g)


# Assembly: communications

def blade_mast(g,y,sign,h,chord,rake,finish):
    z = barrel_z(.0,y,sign)[2]
    rows = []
    for d,ratio in [(-.042,1.),(.0,1.),(.12,.90),(.92,.42),(.978,.34),(1.,.276)]:
        row = []
        for t in circle(24):
            dx = (.023+.018*(1.-d))*sin(t)*(1.-.24*cos(t))
            dy = .5*ratio*chord*cos(t)
            row.append((dx,y+rake*d+dy,z+d*h*sign))
        rows.append(row)
    skin(g,finish,rows,True,sign>0,True)
    bead(g,"F",(.0,y,z),(.072,chord*.655,.029),28,11)


def communications(root):
    g = sheet()
    # Escape hatch over the left seat, with a flush metal handle.
    for k,row in enumerate(frame_uv(.665,.871,.153,.018,.023)):
        pts = [barrel_z(.435+u,7.057+v,1.,.004) for u,v in row]
        if k:
            skin(g,"I",[prev,pts],True)
        prev = pts
    tube(g,"L",[barrel_z(u,7.391,1.,.008) for u in interval(.387,.528,12)],.014,8)
    for y,z,h,c,r,m in [(14.55,1.,.39,.25,.144,"F"),(46.34,1.,.372,.224,.149,"F"),
                         (55.839,1.,.177,.194,.107,"F"),(47.,-1.,.322,.213,.116,"J"),
                         (26.45,-1.,.255,.175,.072,"F"),(64.36,-1.,.166,.187,.118,"B")]:
        blade_mast(g,y,z,h,c,r,m)
    # Set the flattened satcom dome on the roof. The lower perimeter is
    # scribed to the crown, with a returned lip over the base gasket.
    dome = []
    for d,a,b in [(-.01,.923,1.06),(.01,.916,1.064),(.043,.887,1.02),(.111,.795,.912),
                  (.196,.658,.758),(.249,.481,.608),(.277,.267,.397),(.284,.024,.035)]:
        dome.append([barrel_z(a*.745*sin(t),37.706+b*1.047*cos(t),1.,d) for t in circle(76)])
    skin(g,"F",dome,True,True,True)
    tube(g,"I",dome[1],.013,7,True)
    for y,a in [(9.415,.08),(10.841,.12),(13.091,.093),(41.635,.12),(44.12,.13)]:
        bead(g,"F",barrel_z(.0,y),(.118,a,.045),26,12)
    for y,sgn in [(12.22,1.),(28.247,-1.)]:
        center = barrel_z(.0,y,sgn,.092)
        if sgn<0:
            center = (.0,y,1.735)
        bead(g,"L",vec(center,AZ,-sgn*.061),(.108,.144,.053),32,12)
        bead(g,"r",vec(center,AZ,-sgn*.012),(.079,.118,.052),32,12)
    finish(root,"dorsal_links_beacons_and_escape_hatch",g)


# Assembly: vertical_stabilizer

def make_vane(g,low,high,flap,full,normals=None):
    # Each section travels from the upper (port) side across the nose and
    # returns along the starboard side, producing one continuous loft.
    rows = []
    zvals = interval(low,high,max(9,int(12*(high-low))))
    for z in zvals:
        le,te,w = fin_station(z)
        hy = fin_hinge(z)
        half = fin_xyz(hy,z,1.)[0]
        rowside = []
        if flap:
            # A nose bearing turns within a concave socket in the fin. The
            # cylinder is measured normal to the inclined hinge, not the ground.
            radius = half-.015
            for a in interval(.001,pi*.5,16)[:-1]:
                rowside.append((radius*sin(a),hy-1.19387*radius*cos(a),z))
            for y in interval(hy,te,28):
                x = fin_xyz(y,z,1.)[0]-.015*max(0.,1.-(y-hy)/.175)
                rowside.append((x,y,z))
        else:
            coat = max(le+.136,61.067+.976*(z-9.))
            ys = interval_cos(le,le+.084,12)+interval(le+.084,coat,16)[1:]
            ys += interval(coat,hy-.009,46)[1:]
            if full:
                ys += interval(hy-.009,te,21)[1:]
            for y in ys:
                x = fin_xyz(y,z,1.)[0]+.0015*max(.0,1.-(y-le)/.011)
                rowside.append((x,y,z))
            if not full:
                for a in interval(.0,pi*.5-.001,18)[1:]:
                    x = half*cos(a)
                    rowside.append((x,hy-.009-1.19387*(half+.019)*sin(a),z))
        rows.append(rowside+[(-x,u,v) for x,u,v in reversed(rowside)])
    first,begin = len(g[0]),len(g[2])
    skin(g,"B",rows,True,False,True)
    if not flap:
        n = len(rows[0])
        for j in range(len(rows)-1):
            for k in range(28):
                g[2][begin+j*n+k] = "F"
                g[2][begin+j*n+n-1-k] = "F"
            g[2][begin+j*n+n-29] = "F"
    if normals is not None:
        crane_inlay(g,rows,first,begin,flap,normals)


def vertical_stabilizer(root):
    blade = sheet()
    normals = {}
    make_vane(blade,8.39,8.998,False,True)
    make_vane(blade,9.,18.336,False,False,normals)
    make_vane(blade,18.338,19.4,False,True)
    for s in (-1.,1.):
        for top in [12.041,18.299]:
            tube(blade,"b",[fin_xyz(y,top,s,.002)
                            for y in interval(fin_hinge(top)-.596,fin_hinge(top)-.055,13)],.0065,6)
        for i in range(3):
            y0 = 72.71+.343*i
            tube(blade,"n",[fin_xyz(y0,z,s,.002) for z in interval(18.991,19.336,10)],.007,6)
        for j in range(2):
            z = 18.65+.214*j
            tube(blade,"b",[fin_xyz(y,z,s,.001)
                             for y in interval(fin_hinge(z)-.096,fin_station(z)[1]-.097,22)],.004,6)
    # Mask the unpainted leading edge from the top of the fillet to the cap.
    rows = []
    for z in interval(9.012,19.389,135):
        front,te,w = fin_station(z)
        points = [fin_xyz(y,z,1.,.0042) for y in interval_cos(front,front+.091,10)]
        rows.append(points+[(-x,y,v) for x,y,v in reversed(points)])
    # Separate port/starboard sheets with no chord across the whole leading edge.
    for s in (1.,-1.):
        skin(blade,"P",[[(s*x,y,z) for x,y,z in row[:11]] for row in rows],False,s<0)
    for z in (16.44,16.596):
        y = fin_station(z)[0]
        bead(blade,"L",(.0,y+.016,z),(.037,.066,.036),16,8)
    finish_vane(root,"swept_fin_and_dorsal_fillet",blade,"crane_fin",normals)
    vertical_controls(root)


def rudder_segment(root,lo,hi,name):
    vane = sheet()
    normals = {}
    make_vane(vane,lo,hi,True,False,normals)
    pivot = (.0,fin_hinge(lo),lo)
    for s in (-1.,1.):
        if lo<10.:
            path = [fin_xyz(70.452+.534*(z-9.),z,s,.002) for z in interval(lo+.02,hi-.02,40)]
            tube(vane,"K",path,.011,7)
            for k in range(4):
                z = lo+.33+.764*k
                y = 70.452+.534*(z-9.)
                tube(vane,"N",[fin_xyz(y+.494*t,z+t,s,.001) for t in interval(-.111,.111,7)],.019,8)
        for k in range(4):
            z = lerp(lo,hi,(k+.55)/4.)
            y = fin_station(z)[1]
            cylinder(vane,"D",fin_xyz(y-.061,z,s),(.0,y+.138,z),.009,7,.004)
    control = finish_vane(root,name,vane,name+"_crane",normals,pivot)
    animate(control,"rudder",(.0,.652,1.),12.)


def vertical_controls(root):
    rudder_segment(root,9.069,12.042,"rudder_lower")
    rudder_segment(root,12.058,18.295,"rudder_upper")


# Assembly: tailplane

def tail_chord(x):
    taper = ease((x-10.848)/.152)
    front = 62.549+.943*x+.108*taper
    rear = 72.422+.266*x-.072*taper
    a = 69.284+.526*x
    b = 7.287+.162*x
    return front,rear,a,b


def tail_face(s,x,y,surface=1.,offset=0.):
    front,rear,axis,h = tail_chord(x)
    t = clamp((y-front)/(rear-front))
    tip = 1.-.714*ease((x-10.911)/.089)
    thick = (.006+.0565*(rear-front)*tip*symmetric_foil(t))
    z = h-.008*(y-axis)+surface*(thick+offset)
    return s*x,y,z


def tail_panel(g,s,lo,hi,style):
    rows = []
    n = max(14,int((hi-lo)*14.))
    for x in interval(lo,hi,n):
        le,te,h,z = tail_chord(x)
        if style==2:
            ys = interval_cos(h+.024,h+.14,12)+interval(h+.14,te,19)[1:]
        else:
            ys = interval_cos(le,le+.246,16)+interval(le+.246,h-.025,36)[1:]
            if style==0:
                ys += interval(h-.025,te,18)[1:]
        cross = []
        for face in [1.,-1.]:
            row = []
            for y in ys:
                a,b,v = tail_face(s,x,y,face)
                if style==2:
                    w = .09+.91*sqrt(1.-max(0.,1.-(y-h-.024)/.115)**2)
                    v = lerp(z,v,w)
                row.append((a,b,v))
            cross += row if face>0 else list(reversed(row))
        rows.append(cross)
    k = len(g[2])
    skin(g,"P" if style!=2 else "F",rows,True,s>0,True)
    if style!=2:
        count = len(rows[0])
        for j in range(n):
            for i in range(16):
                g[2][k+count*j+i] = "u"
                g[2][k+count*j+count-2-i] = "u"
            g[2][k+count*j+count-1] = "u"
            if style==1:
                g[2][k+count*j+count//2-1] = "G"


def tailplane(root):
    for s in (1.,-1.):
        g = sheet()
        tail_panel(g,s,.325,1.85,0)
        tail_panel(g,s,1.851,9.36,1)
        tail_panel(g,s,9.361,10.843,0)
        tail_panel(g,s,10.844,11.,0)
        for side in (1.,-1.):
            for x in [2.09,3.734,5.3,6.967,8.633,9.377,10.682]:
                le,te,h,z = tail_chord(x)
                path = [tail_face(s,x,y,side,.0013) for y in interval(le+.286,h-.043,31)]
                tube(g,"A",path,.0041,6)
            for frac in (.184,.478):
                path = []
                for x in interval(.8,10.813,115):
                    le,te,h,z = tail_chord(x)
                    path.append(tail_face(s,x,lerp(le,h,frac),side,.0016))
                tube(g,"A",path,.0038,6)
        for x in [9.73,10.58]:
            y = tail_chord(x)[1]
            z = tail_face(s,x,y)[2]
            cylinder(g,"G",(s*x,y-.068,z),(s*x,y+.209,z),.0091,7,.0038)
        # Discharge wicks and the small identification light at the outer end.
        tip = tail_face(s,10.929,73.23,-1.)
        bead(g,"T",tip,(.061,.157,.034),22,8)
        bead(g,"w",vec(tip,AZ,-.017),(.046,.114,.027),22,8)
        finish(root,"horizontal_stabilizer",g)
        for lo,hi,name in [(1.92,5.052,"inboard"),(5.109,9.292,"outboard")]:
            ctrl = sheet()
            tail_panel(ctrl,s,lo,hi,2)
            y,z = tail_chord(lo)[2:]
            pivot = (s*lo,y,z)
            for f in [.09,.54,.915]:
                x = lerp(lo,hi,f)
                a,b,h,c = tail_chord(x)
                for face in (-1.,1.):
                    path = [tail_face(s,x,t,face,.003) for t in interval(h+.125,b-.079,17)]
                    tube(ctrl,"P",path,.0048,6)
            for x in [lo+.31,hi-.334]:
                y = tail_chord(x)[1]
                z = tail_face(s,x,y)[2]
                cylinder(ctrl,"G",(s*x,y-.075,z),(s*x,y+.173,z),.0074,7,.0037)
            surface = finish(root,"elevator_"+name,ctrl,pivot,pivot)
            animate(surface,"elevator",(1.,s*.526,s*.162),12.5)


# Assembly: lifting_surfaces

def main_panel(g,s,start,end,k):
    # Root rib to tip. Make real cutouts at the back instead of overlapping
    # static and moving copies of a complete planform.
    xs = interval(start,end,max(7,int((end-start)*7.85)))
    if k==0 and start>27.:
        xs = schedule([(start,18),(30.82,18),(33.42,12),(34.075,11),(34.2,0)])
    rows = []
    codes = []
    for x in xs:
        p = wing_profile(x)
        le,te,lo,hi,r = p
        last = aft_joint(k,x)-(.023 if k else 0.)
        ys = [le+(te-le)*u for u in interval_cos(0.,.057,16)]
        ys += interval(ys[-1],last,43)[1:]
        up = [(s*x,y,wing_surface(p,y,1.)) for y in ys]
        down = [(s*x,y,wing_surface(p,y,-1.)) for y in ys[1:]]
        rows.append(up+list(reversed(down)))
    begin = len(g[2])
    skin(g,"P",rows,True,s>0,True)
    n = len(rows[0])
    for j in range(len(rows)-1):
        i = begin+j*n
        material = "M" if k==1 and xs[j]<5.37 else "u"
        for u in range(16):
            g[2][i+u] = material
            g[2][i+n-1-u] = material
        if k:
            g[2][i+n//2] = "G"


def leading_light(g,s,x):
    p = wing_profile(x)
    def lens(u,v,d):
        a = x+u
        b = wing_profile(a)
        y = b[0]
        z = wing_surface(b,y)
        return s*a,y-.004-d+.142*v*v,z+v
    # The lens is elliptical in the leading-edge plane. It remains legible at
    # grazing incidence thanks to the separate reflector behind its chrome rim.
    prev = []
    for r,z,c in [(1.,-.005,"I"),(.94,.006,"M"),(.886,.011,"D"),(.747,.013,"G"),
                  (.605,.014,"s"),(.49,.019,"V"),(.368,.021,"c"),(.272,.023,"C")]:
        row = [lens(.149*r*cos(a),.107*r*sin(a),z) for a in circle(32)]
        if prev:
            skin(g,col,[prev,row],True,s<0)
        col,prev = c,row
    patch(g,"L",prev,s<0)


def top_seams(g,s,x0,x1,offset,kind,face=1.):
    pts = []
    for x in interval(x0,x1,72):
        p = wing_profile(x)
        y = lerp(p[0],p[1],offset)
        pts.append((s*x,y,wing_surface(p,y,face)+face*.0013))
    tube(g,kind,pts,.0047,6)


def lifting_surfaces(root):
    for s in (1.,-1.):
        g = sheet()
        fittings = sheet()
        for start,end,kind in [(2.571,3.66,0),(3.661,11.206,1),(11.207,13.042,2),
                               (13.043,20.848,3),(20.849,21.378,0),
                               (21.379,28.114,4),(28.115,34.2,0)]:
            main_panel(g,s,start,end,kind)
        for x in [4.15,4.738]:
            leading_light(fittings,s,x)
        for x0,x1 in [(3.09,20.914),(20.92,31.428),(31.43,34.09)]:
            for f in [.057,.171,.63]:
                top_seams(fittings,s,x0,x1,f,"I" if f>.1 else "T")
        for x in [4.52,5.208,6.57,7.954,9.29,10.66,11.98,13.13,14.84,16.56,18.2,19.85,
                  21.14,22.315,23.68,25.08,26.476,27.863,29.21,30.743,31.847]:
            p = wing_profile(x)
            lo,hi = p[0],p[1]
            seam = .627 if x<31. else .966
            tube(fittings,"I",[wing_xyz(s,x,y,1.,.002) for y in interval(lo+.017,lerp(lo,hi,seam),40)],.0043,6)
            tube(fittings,"A",[wing_xyz(s,x,y,-1.,.002) for y in interval(lerp(lo,hi,.24),lerp(lo,hi,.62),18)],.0043,6)
        for x in [29.29,29.69,30.1]:
            p = wing_profile(x)
            y = lerp(p[0],p[1],.805)
            tube(fittings,"I",[wing_xyz(s,x,k,1.,.003) for k in interval(y-.68,y+.11,12)],.0048,6)
        for x in [28.963,30.599,31.145]:
            p = wing_profile(x)
            y = p[1]
            z = wing_surface(p,y)
            cylinder(fittings,"D",(s*x,y-.04,z),(s*x,y+.225,z),.0068,8,.0034)
        x = 32.429
        p = wing_profile(x)
        y = p[0]
        z = wing_surface(p,y)
        pos = Vector((s*x,y,z))
        along = norm((s,1.7,.24))
        lathe(fittings,"G",pos,along,[(-.286,.012),(-.24,.051),(-.19,.071),(.156,.071),
                      (.215,.064),(.263,.045),(.284,.006)],22,True)
        pos += norm((s*1.68,-1.,.0))*.042
        lathe(fittings,"r" if s>0 else "g",pos,along,
              [(-.211,.006),(-.18,.047),(-.13,.056),(.051,.055),(.099,.038),(.13,.007)],20,True)
        bead(fittings,"w",pos+along*.162,(.042,.064,.034),20,10)
        finish(root,"raked_wing",g)
        finish(root,"wing_joints_and_lights",fittings)


# Assembly: trailing_edge

def aft_section(s,x,k,rear):
    p = wing_profile(x)
    h = aft_rear(x) if k==5 else aft_joint(k,x)
    first = h+.018
    last = aft_rear(x)-.017 if rear else p[1]
    width = min(.145,.465*(last-first))
    ys = [first+width*(1.-cos(u*pi*.5)) for u in fracs(10)]
    ys += interval(ys[-1],last,13)[1:]
    pos,neg = [],[]
    for y in ys:
        up = wing_surface(p,y)
        low = wing_surface(p,y,-1.)
        taper = sqrt(1.-max(0.,1.-(y-first)/width)**2)
        z = .5*(up+low)
        pos.append((s*x,y,z+.5*(up-low)*taper))
        neg.append((s*x,y,z-.5*(up-low)*taper))
    return pos+list(reversed(neg[1:]))


def aftfoil(g,s,a,b,k,rear):
    rows = [aft_section(s,x,k,rear) for x in interval(a,b,1+int(12.*(b-a)))]
    n = len(rows[0])
    start = len(g[2])
    skin(g,"P",rows,True,s>0,True)
    for j in range(len(rows)-1):
        i = start+n*j
        for k in range(4):
            g[2][i+k] = "T"
            g[2][i+n-1-k] = "T"
        g[2][i+n//2] = "I"
    for row in rows[1:-1:14]:
        tube(g,"I",[(x,y,z+.001) for x,y,z in row[4:n//2+1]],.0042,6)
    if not rear:
        tube(g,"A",[(p[n//2-1][0],p[n//2-1][1],p[n//2-1][2]+.001) for p in rows],.005,6)


def carriage(root,s,x,k,hinge,axis,angle,travel):
    # A slider spans the split track fairing, carried halfway along the
    # displacement of the flap. Its ends move inside the taper on each side.
    p = wing_profile(x)
    h = aft_joint(k,x)
    depth = 1. if k==1 else .84
    at = Vector((s*x,h,wing_surface(p,h,-1.)-.302*depth))
    rotated = Quaternion(axis.normalized(),radians(angle)) @ (at-hinge)
    movement = hinge+rotated+Vector(travel)-at
    v = norm((.0,1.,-.214))
    q = v.rotation_difference(movement.normalized())
    g = sheet()
    for side in [-1.,1.]:
        pt = at+Vector((.088*side,0.,-.007))
        cylinder(g,"T",pt-v*.555,pt+v*.555,.041,12)
        cylinder(g,"H",pt-v*.315,pt+v*.304,.043,12)
    moulding(g,"D",at-v*.543,at+v*.543,.127,.096,.009)
    for d in (-.46,.427):
        a = at+v*d
        cylinder(g,"G",vec(a,AX,-.119),vec(a,AX,.119),.051,16)
    link = finish(root,"fowler_carriage",g,at,at)
    animate(link,"flap",q.axis,q.angle*180./pi,movement*.5)


def aft_carrier(g,s,x,slide):
    # A fork rises out of the fairing. The narrow tongue below the second
    # flap slot moves aft and slightly inboard between its polished rails.
    y = aft_rear(x)+.176
    z = wing_surface(wing_profile(x),y,-1.)
    tip = Vector((s*x,y,z-.066))
    if slide:
        moulding(g,"D",(s*x,y+.044,z+.018),tip,.042,.073,.01,AY)
        cylinder(g,"S",vec(tip,AX,-.038),vec(tip,AX,.038),.035,14)
        for d in [-1.,1.]:
            cylinder(g,"H",vec(tip,AX,.034*d),vec(tip,AX,.046*d),.024,14)
        return
    for d in [-1.,1.]:
        rail = []
        for t in [-.23,.23,.84,1.33]:
            u = x+.084*d-.066*t
            v = y+.17*t
            w = wing_surface(wing_profile(u),v,-1.)-.089
            rail.append(Vector((s*u,v,w)))
        tube(g,"H",rail,.018,11)
        for q in [rail[0],rail[-1]]:
            moulding(g,"S",q,vec(q,AZ,-.233),.045,.057,.007,AY)
        moulding(g,"S",vec(rail[0],AZ,-.061),vec(rail[-1],AZ,-.061),.037,.096,.007)


def trailing_edge(root):
    for s in [1.,-1.]:
        fixed = sheet()
        for k,a,b,label,angle,travel,tracks in [
            (1,3.757,11.129,"inboard_flap",-19.,(-s*.031,.592,-.217),[6.122,8.907]),
            (2,11.274,12.989,"inboard_aileron",12.*s,None,[]),
            (3,13.122,20.765,"outboard_flap",-24.,(-s*.054,.661,-.213),[15.032,18.417]),
            (4,21.45,28.046,"outboard_aileron",11.*s,None,[]),
            (5,3.774,10.369,"aft_flap",-28.,(-s*.045,.723,-.528),[])]:
            g = sheet()
            hinge,axis = hinge_axis(s,a,b,k)
            if k==1:
                aftfoil(g,s,a,10.391,k,True)
                aftfoil(g,s,10.394,b,k,False)
            else:
                aftfoil(g,s,a,b,k,False)
            if k in (1,5):
                for x in [6.122,8.907]:
                    aft_carrier(g,s,x,k==5)
            for x in tracks:
                roller_cover(fixed,s,x,k,False)
                roller_cover(g,s,x,k,True)
                carriage(root,s,x,k,hinge,axis,angle,travel)
            if k in [2,4]:
                for x in [a+.115,b-.115]:
                    y = wing_profile(x)[1]
                    z = wing_xyz(s,x,y)[2]
                    cylinder(g,"G",(s*x,y-.046,z-.01),(s*x,y+.207,z-.018),.007,8,.003)
            o = finish(root,label,g,hinge,hinge)
            animate(o,"aileron" if k in [2,4] else "flap",axis,angle,travel)
        finish(root,"flap_fairings",fixed)


# Assembly: spoilers

def airbrake(g,bay,s,x0,x1,k):
    d = 1.483 if k==1 else 1.183
    rows = []
    for x in interval(x0,x1,14):
        h = aft_joint(k,x)
        p = wing_profile(x)
        pts = []
        for u in fracs(9):
            y = h-lerp(d,.049,u)
            z = wing_surface(p,y)
            pts.append((s*x,y,z))
        upper = [(a,b,c+.026) for a,b,c in pts]
        lower = [(a,b,c+.009) for a,b,c in pts]
        rows.append(upper+list(reversed(lower)))
    for strip in [1,4,7]:
        tube(bay,"S",[vec(row[strip],AZ,-.026) for row in rows],.0016,6)
    start = len(g[2])
    skin(g,"P",rows,True,s>0,True)
    for j in range(len(rows)-1):
        i = start+j*20
        g[2][i+9:i+20]=["D"]*11
    for idx in [0,9]:
        tube(g,"D",[pts[idx] for pts in rows],.0047,6)
    for idx in [0,-1]:
        tube(g,"D",rows[idx][:10],.0047,6)
    for row in rows[2:-1:5]:
        tube(g,"D",row[12:-1],.005,6)
    a,b = Vector(rows[0][0]),Vector(rows[-1][0])
    axis = norm(s*(b-a))
    origin = a+Vector((.0,-.053,.004))
    for i in [2,12]:
        u = Vector(rows[i][0])
        p = origin+axis*(u-origin).dot(axis)
        arm = norm(u-p)
        lathe(g,"T",p,axis,[(-.026,.011),(-.026,.017),(.026,.017),(.026,.011),(-.026,.011)],14)
        moulding(g,"k",p+arm*.014,u+arm*.009-Vector((.0,.0,.009)),.014,.042,.003,axis)
        cylinder(bay,"H",p-axis*.078,p+axis*.078,.008,10)
        for side in [-1.,1.]:
            q = p+axis*(side*.051)
            cylinder(bay,"T",q-axis*.011,q+axis*.011,.019,12)
            cylinder(bay,"T",q,vec(q,AZ,-.062),.014,10)
    return origin,axis


def spoilers(root):
    for s in [1.,-1.]:
        for k,edges,up in [(1,[6.042,8.18,10.341],43.),
                            (3,[13.391,15.03,16.704,18.414,20.04],35.)]:
            bay = sheet()
            for j in range(len(edges)-1):
                a = edges[j]+(.032 if k==1 and j==1 else .014)
                b = edges[j+1]-(.032 if k==1 and j==0 else .014)
                g = sheet()
                hinge,axis = airbrake(g,bay,s,a,b,k)
                panel = finish(root,"spoiler_panel",g,hinge,hinge)
                animate(panel,"brake",axis,up)
            finish(root,"spoiler_hinges",bay)


# Assembly: leading_flaps

def leading_panel(g,bay,s,a,b,k):
    # A dark fixed inner shroud is masked by the panel when stowed.
    cover,lining = [],[]
    for x in interval(a,b,13):
        p = wing_profile(x)
        chord = p[1]-p[0]
        width = min(.207*chord,.987)
        outer = []
        inner = []
        enclosure = []
        for u in interval_cos(.0,1.,19):
            # Chord lines turn slightly inboard under the swept leading
            # edge so the panels pass clear of the aft pylon shoulders.
            xi = x-.695*u*width
            pc = wing_profile(xi)
            y = pc[0]+.121+u*width
            z = wing_surface(pc,y,-1.)
            inner.append((s*xi,y,z-.026))
            outer.append((s*xi,y,z-.045-.036*sin(u*pi)))
            enclosure.append((s*xi,y,z-.006))
        cover.append(inner+list(reversed(outer)))
        lining.append(enclosure)
    start = len(g[2])
    skin(g,"P",cover,True,s>0,True)
    skin(bay,"K",lining,False,s<0)
    for j in range(len(cover)-1):
        i = start+j*40
        g[2][i:i+20] = ["S"]*20
        g[2][i+39] = "S"
        g[2][i+20:i+24] = ["u"]*4
    for idx in [0,-1]:
        tube(g,"D",cover[idx][20:],.006,6)
    for idx in [2,6,11]:
        tube(g,"S",cover[idx][2:18],.006,6)
    for idx in [24,39]:
        tube(g,"D",[row[idx] for row in cover],.005,7)
    for idx in [2,11]:
        tube(bay,"D",lining[idx][2:18],.004,6)
    return Vector(cover[0][0]),Vector(cover[-1][0])


def bullnose_hinges(g,bay,s,x,origin,along):
    # Split support lugs and a hollow bearing on the full-span hinge axis.
    p = origin + along*((s*x-origin.x)/along.x)
    profile = wing_profile(x)
    y = profile[0]+.121
    q = Vector((s*x,y,wing_surface(profile,y,-1.)-.035))
    q = q-along*(q-p).dot(along)
    arm = (q-p).normalized()
    lathe(g,"H",p,along,[(-.017,.012),(-.017,.018),(-.015,.02),(.015,.02),
                         (.017,.018),(.017,.012),(-.017,.012)],14)
    moulding(g,"S",p+arm*.014,q,.029,.016,.003,along)
    cylinder(bay,"T",p-along*.059,p+along*.059,.009,13)
    for d in [-1.,1.]:
        a = p+along*(.041*d)
        b = vec(a,AZ,.113)
        cylinder(bay,"k",a,b,.013,10)
        cylinder(bay,"k",a-along*.01,a+along*.01,.017,12)


def leading_flaps(root):
    for s in [1.,-1.]:
        bay = sheet()
        for k,coords in enumerate([[5.299,7.052,8.892,10.354],
                                    [13.486,14.529,15.966,17.403,18.843,19.728],
                                    [22.719,23.814,25.203,26.595,27.982,29.17,30.522]]):
            g = sheet()
            zero = None
            for a,b in zip(coords,coords[1:]):
                start,last = leading_panel(g,bay,s,a+.012,b-.012,k)
                if zero is None:
                    zero = start
            hinge = zero + Vector((s*.034,-.047,[.02,.041,.03][k]))
            axis = (last-zero).normalized()
            for a,b in zip(coords,coords[1:]):
                for t in [.154,.846]:
                    bullnose_hinges(g,bay,s,lerp(a,b,t),hinge,axis)
            o = finish(root,"krueger_panels",g,hinge,hinge)
            animate(o,"flap",s*axis,[-124.,-130.,-134.][k])
        finish(root,"krueger_shrouds",bay)


# Assembly: wing_root

def duct_intake(g,s,x,y,w,length):
    pt = floor_panel(s*x,y)
    for a in [-1.,1.]:
        y0 = y-.51*length
        y1 = y+.46*length
        dx = w*.46*a
        tube(g,"L",[floor_panel(s*x+dx,v,.017) for v in interval(y0,y1,14)],.018,8)
    frames = []
    for v,z in [(-.523,.007),(-.436,.028),(.162,.059),(.417,.138),(.467,.154),(.557,.116),(.609,.012)]:
        q = []
        for u in interval(-.5,.5,19):
            q.append(floor_panel(s*x+u*w,y+v*length,.008+z*(1.-.84*abs(u*2.)**5)))
        frames.append(q)
    skin(g,"F",frames,False,True)
    a,b = frames[3],frames[5]
    skin(g,"T",[[vec(p,AZ,-.012) for p in row] for row in [a,b]],False,True)
    surface = []
    for u in [-.33,.36]:
        surface.append([floor_panel(s*x+u*w,y+v*length,.016) for v in [-.47,-.093]])
    skin(g,"D",surface)


def wing_root(root):
    rows,frames,ys = [],[],interval(20.492,45.217,126)
    us = schedule([(0.,9),(1.8,12),(4.56,12),(6.,13),(7.46,11),(9.55,0)])
    for y in ys:
        f = ventral_section(y)
        row = [fillet_point(1.,y,u,f) for u in us]
        rows.append([(-x,v,z) for x,v,z in reversed(row[1:])]+row)
        frames.append(f)
    g = sheet()
    skin(g,"F",rows,True,True,True)
    for s in [1.,-1.]:
        # Bright root doubler at the landing-light station.
        plate = []
        for y in interval(24.029,27.918,41):
            f = ventral_section(y)
            a = ease((y-24.029)/1.146)
            plate.append([fillet_point(s,y,u,f,.006) for u in interval(4.726-.493*a,6.45+.89*a,18)])
        skin(g,"u",plate,False,s>0)
        for n in [0,-1]:
            tube(g,"T",[row[n] for row in plate],.006,7)
        for u,axis in [(2.354,"P"),(4.12,"A"),(7.93,"I")]:
            tube(g,axis,[fillet_point(s,y,u,f,.003) for y,f in zip(ys,frames)],.005,7)
        for y in [23.574,24.932,27.89,31.293,33.972,36.411,40.385,42.921]:
            f = ventral_section(y)
            tube(g,"I",[fillet_point(s,y,u,f,.004) for u in us],.007,7)
        for x0,y0,dx,dy in [(.0,23.739,.0,12.221),(.74,34.239,.0,2.203),
                            (.822,38.687,.51,-.981),(1.938,35.935,.72,-.653)]:
            tube(g,"D",[floor_panel(s*(x0+u*dx),y0+dy*u,.005) for u in fracs(34)],.005,6)
        duct_intake(g,s,.681,29.378,.484,1.117)
        duct_intake(g,s,.412,32.578,.351,.762)
        for x,y in [(1.452,27.888),(1.209,34.182),(.851,24.921)]:
            around = [floor_panel(s*x+u,y+v,.005) for u,v in roundrect(.361,.281,.043)]
            tube(g,"I",around,.007,7,True)
            for u in [-.106,.106]:
                bead(g,"T",floor_panel(s*x+u,y,.011),(.017,.037,.012),12,6)
    finish(root,"centre_body_and_ducts",g)


# Assembly: fan_stages

def composite_blades(g):
    table = []
    for v in fracs(34):
        r = .357+(1.32969-.357)*v
        theta,y0,w,c,f,twist = fan_blade(r)
        face,back = [],[]
        for u in [0.,.0018,.019,.094,f+.022,.259,.385,.52,.676,.82,.932,.986,1.]:
            # Chordwise camber, the short-radius titanium wrap, and a
            # tapered blunt exit edge in axial view.
            dy = c*u*(1.+.187*sin(u*pi))
            a = .065-w*u*(1.-.252*sin(pi*u))-.764*twist*sin(u*pi)
            thickness = (.0252-.0125*v)*(1.-.397*u)*sqrt(max(.0,4.*u*(1.-u)))
            face.append((y0+dy-thickness,r,theta+a-thickness*.433/r))
            back.append((y0+dy+thickness,r,theta+a+thickness*.433/r))
        table.append(face+list(reversed(back[1:-1])))
    for az in circle(18):
        n = len(table[0])
        rows = [[polar(y,r,theta+az) for y,r,theta in row] for row in table]
        start = len(g[2])
        skin(g,"t",rows,True,True,True)
        for j in range(len(rows)-1):
            i = start+n*j
            g[2][i:i+4] = ["i"]*4
            g[2][i+n-4:i+n] = ["i"]*4
        for t in [1,3]:
            p = rows[t][2]
            bead(g,"i",p,(.003,.005,.004),8,4)


def fan_spinner(g):
    profile = [(spinner_height(r),r,"s") for r in interval_cos(.005,.369,29)]
    profile += [(1.554,.369,"s"),(1.559,.373,"T"),(1.569,.377,"L"),(1.584,.373,"T"),
                (1.585,.363,"M"),(1.646,.356,"n"),(2.089,.387,"G"),(2.13,.392,"T"),
                (2.131,.005,"G")]
    annulus(g,ZERO,profile,96)
    seal = [polar(profile[0][0],.005,a) for a in circle(48)]
    patch(g,"s",seal,True)
    for t in circle(18):
        for a,r in [(-.096,.0076),(-.045,.0059),(.052,.0092)]:
            center = polar(1.418,.363,t+a)
            bead(g,"M",center,(r,r,r),9,5)
    # Lufthansa spiral, converging towards the apex. The strip is fitted
    # over the actual dome, including the shaded return near its side.
    rows = []
    for u in fracs(121):
        a = -1.08+7.69*u
        r = .016+.316*u**1.23
        w = (.002+.019*u**1.22)*(.62+.38*ease((1.-u)*63.))
        rows.append([polar(spinner_height(k)-.0025,k,a) for k in interval(r-w,r+w,4)])
    skin(g,"F",rows,False,True)


def fan_stages(root):
    for at in powerplant_origins():
        base = attach(root,"genx_2b67",None,at)
        base.rotation_euler = nacelle_rotation(at[0])
    fan = sheet()
    fan_spinner(fan)
    composite_blades(fan)
    spool_copies("fan_18_blades",fan,214.)


# Assembly: bypass_flow

def vane_ring(g,label,r0,r1,y0,dy,chord,angle,sweep,thickness,count):
    for a in circle(count):
        sections = []
        for t in fracs(6):
            y = y0+dy*t
            r = lerp(r0,r1,t)
            top,base = [],[]
            for u in [.0,.004,.063,.297,.644,.91,.995,1.]:
                p = a+sweep*t+angle*u+.031*sin(u*pi)
                w = thickness*(1.-.487*u)*sqrt(4.*u*(1.-u))/r
                top.append(polar(y+chord*u,r,p+w))
                base.append(polar(y+chord*u,r,p-w))
            sections.append(top+list(reversed(base[1:-1])))
        skin(g,label,sections,True,False,True)


def bypass_flow(root):
    g = sheet()
    # Inlet guide vanes on the core and a second inclined row into the bypass.
    vane_ring(g,"n",.387,.633,2.22,-.014,.146,.079,.015,.009,68)
    vane_ring(g,"n",.674,1.355,2.351,.262,.488,.237,-.068,.018,47)
    for y,r,m in [(2.193,.422,"S"),(2.192,.625,"M"),(2.397,.676,"T"),(2.713,1.313,"L")]:
        ring(g,m,(.0,y,.0),AY,r,.013,76,8)
    annulus(g,ZERO,[(2.154,.002,"S"),(2.154,.396,"G"),(2.19,.414,"S"),(2.36,.417,"G"),
                     (2.357,.59,"K"),(2.23,.593,"T"),(2.196,.612,"M"),(2.196,.629,"M"),(2.216,.648,"S"),
                     (2.377,.679,"T"),(2.669,.722,"T"),(2.817,.782,"S"),(3.03,.875,"S"),
                     (3.429,.979,"S"),(3.763,1.015,"T"),(3.92,1.014,"S")],88)
    spool_copies("guide_vanes",g)


# Assembly: inlet_and_cowl

def outer_shroud(g):
    # The inlet barrel, machined lip and reverser carry through to the tips
    # of the chevrons. These are genuine cut-back surfaces with an inner lip.
    angles = circle(288)
    bands = []
    faces = []
    for y,r,m in [(4.17,1.202,"l"),(3.98,1.205,"l"),(3.62,1.226,"l"),(3.13,1.289,"S"),
                  (2.749,1.341,"T"),(2.58,1.347,"L"),(2.365,1.348,"I"),
                  (2.23,1.343,"T"),(2.137,1.344,"G"),(2.071,1.344,"S"),
                  (1.491,1.344,"u"),(1.458,1.344,"G"),(1.23,1.344,"u"),
                  (1.107,1.342,"n"),(.94,1.327,"n"),(.731,1.305,"n"),
                  (.525,1.294,"n"),(.265,1.298,"n"),(.137,1.311,"n"),
                  (.093,1.319,"n"),(.053,1.333,"n"),(.026,1.348,"n"),
                  (.008,1.369,"n"),(.0,1.406,"n")]:
        bands.append([genx_point(y,r,a) for a in angles])
        faces.append(m)
    for y in [.0035,.012,.024,.043,.068,.091,.126,.162,.196,.238,.266,.283,.287,.291,.312,
              .384,.605,.85,1.062,1.148,1.168,1.177,1.183,1.209,1.374,1.64,1.928,2.14,
              2.32,2.56,2.606,2.623,2.633,2.638,2.644,2.674,2.717,2.832,3.077,3.355,3.692,3.968,4.197,4.38]:
        seam = y in (.287,1.177,2.633,2.638)
        bands.append([contact_point(y,a,-.0012 if seam else .0) for a in angles])
        faces.append("I" if seam else ("n" if y<.29 else "W"))
    lip = [cowl_rim(a) for a in angles]
    for u in [.195,.441,.732,.935,.992,1.]:
        bands.append([contact_point(lerp(4.38,y,u),a) for a,y in zip(angles,lip)])
        faces.append("W")
    for d,q in [(0.,.006),(.006,.014),(.031,.038),(.059,.052)]:
        bands.append([polar(y-d,nacelle_skin(y)-q,a) for a,y in zip(angles,lip)])
        faces.append("q" if d<.01 else "G")
    for u in [.082,.238,.424,.731,.915]:
        bands.append([polar(lerp(y-.059,4.17,u),lerp(nacelle_skin(y)-.052,1.202,u),a)
                      for a,y in zip(angles,lip)])
        faces.append("G")
    bands.append(bands[0])
    faces.append("G")
    n = len(angles)
    start = len(g[2])
    skin(g,"W",bands,True)
    for j,m in enumerate(faces[1:]):
        i = start+n*j
        g[2][i:i+n]=[m]*n


def acoustic_panels(g):
    # Inner barrel joint lines and fasteners on the retaining collar.
    for j,a in enumerate(circle(12)):
        pts = [genx_point(y,r-.001,a) for y,r in [(.158,1.309),(.263,1.298),(.525,1.294),
                                 (.731,1.305),(.94,1.327),(1.107,1.342),(1.234,1.344)]]
        tube(g,"I",pts,.0026,6)
        if j in (3,9):
            tube(g,"I",[contact_point(y,a,.001) for y in interval(.0,.288,12)],.0048,6)
    for k,a in enumerate(circle(54)):
        c = polar(1.471,1.342,a)
        bead(g,"L",c,(.005,.004,.005),8,4)


def inlet_and_cowl(root):
    g = sheet()
    outer_shroud(g)
    acoustic_panels(g)
    spool_copies("scarfed_inlet_and_bypass_chevrons",g)


# Assembly: hot_section

def mixer(g):
    # A second, shorter row of scallops on the gas-generator nozzle.
    angles = circle(144)
    rows,cols = [],[]
    for y,r,m in [(3.85,1.007,"S"),(4.103,1.001,"S"),(4.451,.987,"S"),
                  (4.844,.946,"T"),(5.13,.898,"E"),(5.432,.831,"q"),
                  (5.623,.792,"q"),(5.63,.786,"S"),(5.65,.782,"L"),(5.735,.771,"q"),
                  (5.764,.752,"E"),(5.772,.742,"s"),(5.78,.731,"m")]:
        rows.append([polar(y,r,a) for a in angles])
        cols.append(m)
    for u in [.127,.336,.56,.747,.967,1.]:
        row = []
        for a in angles:
            y = lerp(5.78,nozzle_rim(a),u)
            row.append(polar(y,.731-(y-5.78)*.222,a))
        rows.append(row)
        cols.append("E")
    for l in [.011,.063,.136,.286]:
        row = []
        for a in angles:
            y = nozzle_rim(a)
            row.append(polar(y-l,.713-(y-5.78)*.222+l*.16,a))
        rows.append(row)
        cols.append("q" if l<.02 else "G")
    rows.append([polar(5.45,.584,a) for a in angles])
    cols.append("K")
    rows.append([polar(5.45,.441,a) for a in angles])
    cols.append("K")
    n = len(angles)
    start = len(g[2])
    skin(g,"q",rows,True)
    for j,m in enumerate(cols[1:]):
        i = start+n*j
        g[2][i:i+n]=[m]*n


def hot_cone(g):
    annulus(g,ZERO,[(5.351,.448,"K"),(5.891,.488,"T"),(6.04,.489,"S"),
            (6.105,.478,"p"),(6.167,.463,"p"),(6.194,.456,"o"),
            (6.253,.437,"o"),(6.278,.429,"e"),(6.287,.426,"m"),
            (6.307,.421,"o"),(6.332,.414,"e"),
            (7.418,.071,"e"),(7.45,.067,"o"),(7.463,.056,"S"),
            (7.521,.056,"E"),(7.533,.051,"q"),(7.533,.043,"q"),(7.375,.039,"G")],96)
    for a in circle(3):
        tube(g,"m",[polar(6.322,.417,a),polar(7.42,.072,a)],.0028,6)
    for a in circle(51):
        bead(g,"m",polar(6.316,.419,a),(.0058,.0058,.0058),8,4)
    for a in circle(11):
        patchloop = []
        for u,v in roundrect(.218,.258,.027,4):
            y = 5.389+v
            rad = lerp(.902,.812,(y-5.13)/.398)
            patchloop.append(polar(y,rad,a+u))
        tube(g,"T",patchloop,.0047,7,True)
        for u in [-.065,.065]:
            bead(g,"G",polar(5.467,.829,a+u),(.017,.017,.017),10,6)
    for j in range(13):
        a = 1.036+.314*j
        for y,r in [(5.576,.805),(5.695,.778)]:
            bead(g,"S",polar(y,r,a),(.008,.008,.008),8,4)


def hot_section(root):
    g = sheet()
    mixer(g)
    hot_cone(g)
    spool_copies("core_nozzle_and_heat_shield",g)


# Assembly: engine_pylons

def pylon_frame(y,outer):
    # Half width, lateral drift, lower and upper ordinates on a strut station.
    # The longer strut on stations 1 and 4 is reduced in width at the aft tie.
    table = [
        (1.347,.028,-.122,1.682,1.736),(1.37,.115,-.131,1.66,1.752),
        (1.434,.157,-.14,1.588,1.781),(1.62,.198,-.14,1.49,1.843),
        (2.086,.244,-.128,1.396,1.921),(2.753,.287,-.119,1.38,1.98),
        (3.867,.353,-.113,1.329,2.019),(4.455,.414,-.076,1.199,2.03),
        (4.884,.498,-.049,1.021,2.041),(5.164,.528,-.01,.891,2.073),
        (5.502,.55,.017,.783,2.108),(5.786,.548,.034,.674,2.098),
        (6.302,.528,.056,.532,2.089),(6.794,.503,.065,.422,2.061),
        (7.313,.464,.082,.417,2.032),(8.045,.397,.081,.429,2.013),
        (8.446,.366,.078,.519,2.014),(8.843,.299,.053,.766,2.017),
        (9.375,.199,.03,1.103,2.027),(9.943,.077,.0,1.599,2.036),(10.126,.027,.0,1.834,2.039)]
    a,b,c,d = spline(table,y)
    return a*(.959 if outer else 1.),b,c,d+(.08 if outer else .0)


def pylon_mount(y,t,w,outer):
    a,b,c,d = pylon_frame(y,outer)
    return b+t*a,y,lerp(c,d,w)


def pylon_panel(g,s,y,t,w,h,outside):
    for u,v in [(w,h)]:
        pts = []
        for a,b in roundrect(u,v,.027):
            x,k,z = pylon_mount(y+a,s,t,outside)
            pts.append((x+s*.006,k,z+b))
        tube(g,"I",pts,.0056,7,True)
    for t0 in [y-w*.314,y+w*.314]:
        q = pylon_mount(t0,s,t,outside)
        bead(g,"T",q,(.008,.012,.012),8,6)


def faired_strut(g,outer):
    section = [(.0,1.),(.421,.991),(.732,.972),(.876,.941),(.94,.90),(.991,.82),
               (1.,.71),(1.,.205),(.998,.164),(.961,.134),(.816,.091),(.567,.019),
               (.323,.006),(.0,.0)]
    section = section+[(-x,v) for x,v in reversed(section[1:-1])]
    ys = schedule([(1.347,8),(1.62,10),(3.867,9),(5.13,9),(6.794,19),(9.943,5),(10.126,0)])
    rows = []
    for y in ys:
        a,b,c,d = pylon_frame(y,outer)
        rows.append([(b+t*a,y,lerp(c,d,w)) for t,w in section])
    first = len(g[2])
    skin(g,"F",rows,True,False,True)
    n = len(section)
    for i in range(len(rows)-1):
        if ys[i] < 4.72 or ys[i]>8.74:
            continue
        start = first+n*i+9
        col = "E" if ys[i]<6. or ys[i]>7.265 else "m"
        if ys[i]<5.31:
            col = "T"
        g[2][start:start+9] = [col]*9
    for s in [1.,-1.]:
        for y in [2.211,3.108,4.249,4.861,5.551,6.197,7.033,8.32,9.021]:
            a,b,c,d = pylon_frame(y,outer)
            vals = [(b+s*t*(a+.003),y,lerp(c,d,w)) for t,w in section[:14]]
            tube(g,"I",vals,.0041,7)
        for row in [6,8,10]:
            vals = [v[row if s>0 else n-row] for v in rows[24:-13]]
            tube(g,"T" if row==10 else "I",vals,.0048,7)
        for y,w,h in [(4.995,.17,.186),(5.803,.231,.215),(6.522,.29,.235),
                      (7.216,.206,.257),(8.023,.201,.204)]:
            pylon_panel(g,s,y,.453,w,h,outer)
        x,y,z = pylon_mount(6.211,s,.328,outer)
        for j in range(4):
            tube(g,"I",[(x+s*.004,y+.018*k+(.003*j),z+j*.013) for k in range(-3,4)],.0028,6)
        for y in interval(5.495,7.995,39):
            c = pylon_mount(y,s*.976,.145,outer)
            bead(g,"I",c,(.006,.006,.006),8,4)
    # A pair of individual nickel service plates on the lower heat shield.
    for s in [-1.,1.]:
        q = pylon_mount(5.963,s*.62,.04,outer)
        bead(g,"L",q,(.076,.116,.036),21,9)


def engine_pylons(root):
    copies = {}
    for station in powerplants():
        outer = abs(station.location.x)>19.
        if outer in copies:
            duplicate(station,copies[outer],ZERO)
        else:
            g = sheet()
            faired_strut(g,outer)
            copies[outer] = finish(station,"outer_pylon" if outer else "inner_pylon",g)


# Assembly: nacelle_fittings

def nacelle_wrap(g,color,y,t,w,h,d):
    rows = []
    for z in interval(y-.5*w,y+.5*w,max(1,int(w*18.))):
        rows.append([contact_point(z,t+b/nacelle_skin(z),d) for b in interval(-.5*h,.5*h,max(2,int(h*36.)))])
    skin(g,color,rows)


def nacelle_stencil(g,s):
    # Hinge checks and safety placards on both sides of the cowling. Use
    # strokes for the fine-print area below the hazard pictograms.
    y = 2.129
    angle = 2.19*s
    nacelle_wrap(g,"J",y-.152,2.685*s,.021,1.962,.003)
    nacelle_wrap(g,"F",y,angle,.237,.239,.004)
    for t in [-.05,.041]:
        a = angle+t*.61
        nacelle_wrap(g,"J",y-.038,a,.027,.028,.009)
        nacelle_wrap(g,"s",y+.021,a,.057,.057,.009)
    for d in [-.012,.001,.017]:
        nacelle_wrap(g,"J" if d<.0 else "T",y+.052,angle+s*(.042+d),.177,.011,.009)
    for t in [-.107,.107]:
        nacelle_wrap(g,"T",y+t,angle,.004,.216,.009)
    for t in [1.231,1.594,1.772]:
        for i in range(3):
            nacelle_wrap(g,"T",.524+.032*i,s*t,.018,.03,.004)
    for v,y0 in [(2.358,.711),(2.476,1.749)]:
        a = v*s
        pts = [contact_point(y0+.078*cos(t),a+.046*sin(t),.004) for t in circle(26)]
        tube(g,"T",pts,.008,6,True)
        tube(g,"J",[contact_point(y0+.041*u,a+.03*u,.006) for u in [-1.,1.]],.007,6)
    for y0,v,w,h in [(.736,2.38,.199,.339),(1.651,2.626,.221,.135),(3.776,1.542,.332,.224),
                     (3.408,2.346,.188,.117),(4.323,2.89,.224,.144)]:
        a = s*v
        pts = [contact_point(y0+u,a+b/nacelle_skin(y0),.003) for u,b in roundrect(w,h,.039)]
        tube(g,"I",pts,.004,6,True)
        if y0>3.5:
            for d in [-.017,.021]:
                nacelle_wrap(g,"T",y0,a+d,.047,.05,.006)
    for i in range(5):
        nacelle_wrap(g,"T",4.018+.019*i,s*2.94,.008,.289,.005)


def cowl_latches(g):
    for s in [-1.,1.]:
        for f in [.266,.993,2.372]:
            for i in range(13):
                p = contact_point(f+.065*i,3.063*s,.004)
                bead(g,"I",p,(.006,.006,.006),7,4)
        for k in range(9):
            mark = contact_point(2.57+.282*k,3.082*s,.006)
            bead(g,"T",mark,(.025,.063,.009),12,6)
            bead(g,"s",mark,(.009,.045,.011),12,6)
    pt = contact_point(.878,3.0,.002)
    bead(g,"s",pt,(.093,.069,.019),18,7)
    for d in [.272,.394]:
        for s in [1.,-1.]:
            pt = contact_point(4.547,pi+s*d,.005)
            bead(g,"F",pt,(.072,.182,.036),18,9)


def vortex_chine(g,s):
    # One inboard chine on each pod.
    top = []
    for y,w,r in fair_profile([(.383,.009,.0),(.411,.012,.085),(.473,.014,.163),
                         (.599,.016,.227),(.783,.017,.265),(1.06,.013,.226),
                         (1.423,.009,.113),(1.593,.003,.007)],4):
        a = -.721*s
        length = nacelle_skin(y)
        row = [(y,length-.017,a+w),(y,length+.39*r,a+w*.754),(y,length+r,a+.002),
               (y,length+r+.003,a),(y,length+r,a-.002),(y,length+.39*r,a-w*.754),
               (y,length-.017,a-w)]
        top.append([genx_point(d,rad,angle) for d,rad,angle in row])
    skin(g,"F",top,True,True,True)
    tube(g,"I",[row[3] for row in top],.004,6)


def nacelle_fittings(root):
    g = sheet()
    cowl_latches(g)
    for s in [1.,-1.]:
        nacelle_stencil(g,s)
    spool_copies("nacelle_access_and_warnings",g)
    chines = {}
    for engine in powerplants():
        s = 1. if engine.location.x>0 else -1.
        if s in chines:
            duplicate(engine,chines[s],ZERO)
        else:
            foil = sheet()
            vortex_chine(foil,s)
            chines[s] = finish(engine,"vortex_chine",foil)


# Assembly: landing_wheels

def landing_wheels(root):
    nr,r = .635,.6604
    front,main = tires_and_rim(nr,.508,True),tires_and_rim(r,.5334)
    nose_copy,main_copy = None,None
    for s in [1.,-1.]:
        p = (s*.455,7.74,nr*.961)
        nose_copy = on_axle(root,"nose_wheel",front,nose_copy,p,s)
        for x,y in [(1.92,38.94),(5.5,35.87)]:
            for dx in [1.,-1.]:
                for dy in [1.,-1.]:
                    p = (s*x+dx*.595,y+.72*dy,r*.961)
                    main_copy = on_axle(root,"main_wheel",main,main_copy,p,dx)


# Assembly: truck_beams

def floating_discs(g,x,y):
    s = 1. if x>0 else -1.
    # Brake torque arms, cross pins and two line couplings per disc.
    a = Vector((x,y,-.112))
    b = Vector((x,y,.117))
    moulding(g,"k",a,b,.081,.048,.014,AY)
    for p in [a,b]:
        bearing_pin(g,p,AX,.081,.046)
        q = vec(p,AX,.074*s)
        cylinder(g,"T",p,q,.026,8)
    leg = Vector((x*.92,y,-.194))
    moulding(g,"k",a,leg,.061,.052,.012,AY)
    bearing_pin(g,leg,AX,.052,.043)
    tube(g,"G",[(x*.79,y,.127),(x*.807,y-.035,.18),(x*.93,y-.03,.182),(x,y,.144)],.0085,7)


def axle_assembly(g,y):
    v = 1. if y>.0 else -1.
    z = .0
    lathe(g,"k",(.0,y,z),AX,[(-.419,.072),(-.335,.083),(-.278,.097),(-.206,.098),
               (-.189,.104),(-.175,.118),(-.13,.118),(-.108,.105),(.108,.105),
               (.13,.118),(.175,.118),(.189,.104),(.206,.098),(.278,.097),
               (.335,.083),(.419,.072)],32,True)
    q = Vector((.0,y,.0))
    for s in [-1.,1.]:
        ring(g,"G",(.18*s,y,.0),AX,.11,.009,22,6)
        p = Vector((s*.066,y+v*.098,.0))
        cylinder(g,"T",p,vec(p,AY,v*.028),.017,6)
        floating_discs(g,.268*s,y)
        hardline(g,"K",[(.248*s,y,.121),(.213*s,y+.02*v,.135),(.187*s,y+.055*v,.103),
                     (.172*s,y+.104*v,-.053),(.101*s,y+.124*v,-.113),(.072*s,y+.054*v,-.111)],.011)
    moulding(g,"k",(.0,y+v*.101,-.021),(.0,y+v*.133,-.087),.115,.035,.01)
    cylinder(g,"k",(.0,y+v*.147,-.074),(.0,y+v*.147,-.118),.058,17)
    ring(g,"T",(.0,y+v*.147,-.115),AZ,.03,.009,16,6)
    hardline(g,"K",[(0.,y+v*.083,.067),(.0,y+v*.14,.119),(-.012,y+v*.15,.221),
                (-.083,y+v*.081,.31),(-.145,y-v*.196,.274),(-.102,y-v*.233,.051)],.0135)
    line_clamp(g,(.0,y+v*.097,.089),(.0,1.,v),.019)
    for s in [-1.,1.]:
        a = (.103*s,y*.161,.151)
        b = (.174*s,y*.866,.126)
        moulding(g,"k",a,b,.056,.047,.009)
        cylinder(g,"S",a,b,.026,12)


def articulated_truck(g):
    # Central trunnion and the cast carrier shared by all four bogies.
    rows = []
    for y,w,z0,z1 in [(-.765,.101,-.085,.061),(-.686,.126,-.106,.092),(-.551,.116,-.114,.096),
                       (-.286,.137,-.132,.152),(-.117,.166,-.163,.197),(.0,.182,-.175,.227),
                       (.117,.166,-.163,.197),(.286,.137,-.132,.152),(.551,.116,-.114,.096),
                       (.686,.126,-.106,.092),(.765,.101,-.085,.061)]:
        rows.append([(x,y,z+(z1+z0)*.5) for x,z in reversed(roundrect(2.*w,z1-z0,.047))])
    skin(g,"k",rows,True,False,True)
    bearing_pin(g,(.0,.0,.093),AX,.429,.113)
    cylinder(g,"k",(.0,.0,.041),(.0,.0,.218),.15,26,.139,.012)
    cylinder(g,"H",(.0,.0,.201),(.0,.0,.527),.105,24)
    for s in [1.,-1.]:
        axle_assembly(g,.72*s)
        for x in [-.111,.111]:
            cylinder(g,"T",(x,s*.146,-.068),(x,s*.568,-.065),.021,10)
            cylinder(g,"G",(x,s*.401,-.081),(x,s*.505,-.081),.032,9)
    for f in [-1.,1.]:
        for j in range(3):
            x = (.082+.019*j)*f
            hardline(g,"G",[(x,.47,.073),(x,.51,.117),(x,.188,.227),(x*1.4,.062,.285),
                     (x*1.4,-.103,.27),(x,-.268,.204),(x,-.612,.151),(x,-.689,.067)],.007,True)


def truck_beams(root):
    g = sheet()
    articulated_truck(g)
    base = None
    for p in wheel_stations():
        if base is None:
            base = finish(root,"main_bogie",g,p)
        else:
            duplicate(root,base,p)


# Assembly: shock_struts

def wing_column(g):
    lathe(g,"k",ZERO,AZ,[(.44,.108),(.45,.151),(.477,.158),(.512,.159),(.534,.147),
                         (.634,.148),(.703,.172),(.729,.178),(.903,.169),(.955,.155),
                         (1.012,.15),(2.219,.15),(2.326,.153),(2.511,.147),(2.735,.189),(2.77,.194)],32,True)
    for z,r in [(.482,.159),(.55,.151),(.873,.169),(.956,.156),(1.037,.151),
                (1.112,.151),(1.194,.149),(1.386,.151),(1.781,.151),(1.937,.149),
                (2.111,.149),(2.234,.151)]:
        cylinder(g,"T",(.0,.0,z-.009),(.0,.0,z+.009),r+.006,34)
    for j in range(5):
        a = -.51+j*.162
        dx,dy = .162*sin(a),.162*cos(a)
        d = .083 if j in (0,4) else .0
        hardline(g,"J" if j==4 else "L",[(dx,dy,.89),(dx,dy,1.192),
            (dx+d,dy,1.311),(dx+d,dy,1.673),(dx,dy,1.801),(dx,dy,2.124),
            (dx-.105,dy-.059,2.29),(dx-.137,dy-.065,2.358),(dx-.137,dy-.138,2.516),(dx-.19,dy-.135,2.737)],.007)
        for z in [.901,1.093]:
            line_clamp(g,(dx,dy,z),AZ,.013)
        hardline(g,"K",[(dx,dy,.901),(dx,.176,.793),(dx,.232,.741),
                 (dx-.064,.381,.602),(dx-.131,.591,.575),(dx-.107,.754,.491),
                 (dx-.053,.781,.29),(dx-.04,.707,.151)],.0097)
    lower,upper = Vector((.0,-.172,.755)),Vector((.0,-.58,2.52))
    lathe(g,"k",lower,upper-lower,[(-.012,.089),(.09,.123),(.323,.127),(.554,.093),
                        (.619,.087),(.627,.117),(.934,.119),(1.277,.128),(1.892,.128)],22,True)
    for v,r in [(.33,.092),(.48,.119),(.625,.126),(.818,.127)]:
        ring(g,"T",blend(lower,upper,v),upper-lower,r,.008,22,5)
    bearing_pin(g,lower,AX,.272,.081)
    for d in [-1.,1.]:
        pt = Vector((d*.139,-.127,.677))
        moulding(g,"k",pt,vec(lower,AX,d*.109),.078,.048,.012)
        pt = Vector((d*.092,-.387,1.187))
        bearing_pin(g,pt,AX,.101,.044,True)


def trailing_scissors(g):
    # Two wishbones pivot at the rear of the leg, with a separate locking
    # ram and a shorter link passing into the bogie.
    base = Vector((.0,.061,.693))
    middle = Vector((.0,.775,.601))
    lower = Vector((.0,1.027,.464))
    lock = Vector((.0,.742,.142))
    bearing_pin(g,base,AX,.463,.082,True)
    bearing_pin(g,middle,AX,.208,.059,True)
    bearing_pin(g,lower,AX,.135,.045)
    bearing_pin(g,lock,AX,.154,.042)
    for s in [-1.,1.]:
        p,q,r = vec(base,AX,s*.183),vec(middle,AX,s*.077),vec(lower,AX,s*.037)
        moulding(g,"S",p,q,.054,.099,.014)
        moulding(g,"S",q,r,.042,.053,.013)
        hardline(g,"K",[vec(p,AZ,.05),vec(q,AZ,.037),vec(r,AZ,.054),
                       vec(r,AZ,-.02),vec(lock,AX,.033*s)],.008)
    cylinder(g,"S",lower,lock,.029,13,.024)
    hydraulic_ram(g,(.0,.09,.881),(.0,.781,.663),.066)
    hydraulic_ram(g,(-.096,.138,.842),(-.091,.59,.714),.038)
    for s in [1.,-1.]:
        p = (.127*s,.371,.561)
        q = (.17*s,.469,.549)
        moulding(g,"k",(.157*s,.281,.688),p,.047,.046,.009)
        bearing_pin(g,q,AX,.102,.038)
        moulding(g,"k",p,q,.047,.048,.008)


def body_column(g):
    lathe(g,"k",ZERO,AZ,[(.397,.106),(.403,.135),(.411,.155),(.46,.157),
                         (.506,.135),(.616,.151),(.639,.166),(.737,.166),
                         (.774,.154),(1.074,.141),(1.315,.135)],28,True)
    for h,r in [(.445,.157),(.51,.138),(.768,.154),(.792,.153),(1.027,.145)]:
        ring(g,"T",(.0,.0,h),AZ,r,.009,27,5)
    bearing_pin(g,(.0,.163,.587),AX,.198,.047)
    moulding(g,"k",(.0,.126,.731),(.0,.187,.947),.217,.093,.012)
    for s in [-1.,1.]:
        for j in range(2):
            x = s*(.068+.031*j)
            hardline(g,"G",[(x,.123,1.144),(x,.183,1.043),(x,.212,.733),
                (x+.087*s,.124,.511),(x+.113*s,.136,.328),(x,.565,.284),(x,.781,.212),(x,.738,.067)],.011)
            line_clamp(g,(x,.195,.762),AZ,.016)
        bearing_pin(g,(s*.087,.238,.903),AY,.019,.009)
    # Cross-over manifold under the steering damper.
    bearing_pin(g,(.0,.736,.208),AX,.273,.052)
    cylinder(g,"k",(.0,.73,.06),(.0,.73,.219),.048,18)
    for s in [-1.,1.]:
        hardline(g,"K",[(.0,.711,.211),(.092*s,.712,.234),(.11*s,.627,.247),
                       (.17*s,.468,.163),(.176*s,.182,.287),(.108*s,.072,.58)],.0125)


def shock_struts(root):
    wing,body = sheet(),sheet()
    wing_column(wing)
    trailing_scissors(wing)
    body_column(body)
    for j,(g,k) in enumerate([(wing,"wing_oleo_and_torque_links"),(body,"body_oleo")]):
        pt = wheel_stations()[j]
        prototype = finish(root,k,g,pt)
        duplicate(root,prototype,(-pt[0],pt[1],pt[2]))


# Assembly: drag_braces

def wing_brace(g,s):
    a = Vector((s*5.234,35.911,1.606))
    b = Vector((s*4.289,35.974,2.506))
    end = Vector((s*3.824,35.97,2.962))
    rootpt = Vector((s*5.382,35.888,2.878))
    bearing_pin(g,a,AY,.178,.079)
    bearing_pin(g,b,AY,.138,.072)
    bearing_pin(g,end,AY,.235,.104)
    moulding(g,"T",end,(s*3.792,35.97,3.218),.241,.16,.025,AX)
    moulding(g,"k",rootpt,(s*5.471,35.883,2.94),.137,.082,.017,AY)
    for d in [-1.,1.]:
        p = (s*4.16,35.963+d*.037,3.272)
        moulding(g,"k",blend(b,rootpt,.18),p,.043,.039,.006,AY)
    bearing_pin(g,rootpt,AY,.219,.083)
    # Ribs of the transverse side brace and the short upper link of the lock.
    moulding(g,"k",(s*5.517,35.875,1.438),a,.116,.125,.021,AY)
    moulding(g,"S",a,b,.132,.084,.018,AY)
    for d in [-1.,1.]:
        p = vec(a,AY,.046*d)
        q = vec(b,AY,.046*d)
        moulding(g,"L",p,q,.052,.013,.006,AY)
        u = vec(end,AY,.057*d)
        moulding(g,"k",q,u,.079,.031,.012,AY)
        h = blend(b,rootpt,.534)
        v = vec(h,AY,.055*d)
        moulding(g,"k",q,v,.066,.027,.011,AY)
        moulding(g,"k",v,vec(rootpt,AY,.082*d),.066,.031,.008,AY)
        bearing_pin(g,v,AY,.057,.041)
    for t in [.27,.41,.61,.75]:
        p = blend(a,b,t)
        moulding(g,"k",vec(p,AY,-.052),vec(p,AY,.052),.043,.029,.008,AZ)
    hydraulic_ram(g,blend(a,b,.311)+Vector((.0,.065,.037)),(s*4.647,36.061,2.287),.041)
    p = Vector((s*4.661,36.061,2.293))
    cylinder(g,"S",p,blend(a,b,.732),.021,9)
    q = Vector((s*5.648,35.998,2.534))
    r = Vector(gate_point(s,.738,.563,True,-.074))
    hydraulic_ram(g,q,r,.037)
    for pt in [q,r]:
        bearing_pin(g,pt,AY,.076,.038)
    hardline(g,"G",[(s*5.175,35.985,1.723),(s*4.91,36.011,1.948),
                  (s*4.857,36.067,2.065),(s*4.563,36.088,2.412),
                  (s*4.425,36.054,2.765),(s*4.175,36.045,3.209)],.009)


def cast_strut(g,a,b,s):
    u,v,w = triad(b-a,AY)
    def point(t,side,h):
        z = .096+.058*t
        return blend(a,b,t)+u*(side*z)+w*h
    # The body-gear side stay has a shallow web and deep flanges. The
    # rounded pockets face aft, while the lock cylinder runs below.
    for start,end in [(.015,.523),(.568,.996)]:
        mid = (start+end)*.5
        moulding(g,"k",point(start,0.,-.031),point(end,0.,-.031),.194+.104*mid,.079,.023,w)
        for side in [-1.,1.]:
            p = point(start,side,.012)
            q = point(end,side,.012)
            moulding(g,"k",p,q,.038,.178,.014,w)
            moulding(g,"k",point(start,side*.912,.008),point(end,side*.912,.008),.054,.059,.017,w)
        for t in [start+.012,end-.012]:
            moulding(g,"k",point(t,-1.,.037),point(t,1.,.037),.039,.129,.012,w)
    for t in [.147,.235,.371,.681]:
        width = .094 if t<.2 else .119
        moulding(g,"k",point(t,-1.,.04),point(t,1.,.04),.028,width,.012,w)
    for t in [.202,.314]:
        for d in [-.39,.39]:
            q = point(t,d,.0)
            cylinder(g,"T",q,q+w*.018,.013,8)
    for t in [.021,.55,.927]:
        half = .125+.057*t
        p = point(t,.0,.041 if t>.2 else .0)
        bearing_pin(g,p,u,2.*half,.056)
        for j,side in enumerate([-.81,-.16,.57]):
            q = p+u*(half*side)
            r = point(t+(.066 if t<.9 else -.067),side,.025)
            moulding(g,"k",r,q,.056,.101,.013,w)
            cylinder(g,"k",q-u*.029,q+u*.029,.056,14)
        for side in [-.51,.2,.84]:
            q = p+u*(half*side)
            r = point(t-.065,side,.026)
            moulding(g,"L",r,q,.056,.096,.012,w)
            cylinder(g,"L",q-u*.029,q+u*.029,.054,14)
    p = point(.018,.0,.0)
    moulding(g,"k",p,(s*1.923,39.058,1.35),.193,.133,.031,w)
    moulding(g,"k",p,(s*1.92,39.093,1.687),.111,.103,.025,w)
    switch = Vector((s*1.92,39.138,1.686))
    moulding(g,"k",switch-Vector((.0,.0,.136)),switch+Vector((.0,.0,.136)),.221,.108,.013,AY)
    moulding(g,"L",switch,switch+Vector((.0,.0,.096)),.11,.118,.005,AY)
    for k in range(5):
        line = vec(switch,AY,.059)
        p = Vector(vec(line,AZ,.038+.008*k))
        cylinder(g,"D",p-Vector((.035,.0,.0)),p+Vector((.034,.0,.0)),.0018,5)
    for dx in [-.097,.097]:
        for dz in [-.122,.121]:
            c = switch+Vector((dx,.05,dz))
            cylinder(g,"T",c,vec(c,AY,.009),.0075,6)


def body_brace(g,s):
    a = Vector((s*2.058,39.107,1.345))
    b = Vector((s*2.786,38.846,2.334))
    cast_strut(g,a,b,s)
    p = Vector((s*2.21,38.976,1.327))
    q = Vector((s*2.977,38.626,2.031))
    hydraulic_ram(g,p,q,.071)
    bearing_pin(g,p,AY,.127,.072)
    bearing_pin(g,q,AY,.138,.065)
    moulding(g,"k",p,a,.086,.114,.017,AY)
    moulding(g,"k",q,blend(a,b,.877),.128,.134,.019,AY)
    for t in [.336,.39,.48,.536]:
        cylinder(g,"T",blend(p,q,t-.008),blend(p,q,t+.008),.076,17)
    arm = Vector(gate_point(s,.257,.59,False,-.071))
    end = blend(p,q,.331)
    hydraulic_ram(g,arm,end,.033)
    bearing_pin(g,arm,AY,.101,.048)
    bearing_pin(g,end,AY,.124,.061)
    p = (s*2.01,38.895,1.39)
    moulding(g,"k",p,(s*2.346,37.711,1.966),.109,.143,.019)
    hardline(g,"G",[(s*2.095,38.997,1.297),(s*2.31,39.035,1.394),
               (s*2.39,38.884,1.452),(s*2.594,38.786,1.777),(s*2.819,38.633,2.207)],.011)


def drag_braces(root):
    g = sheet()
    for s in [1.,-1.]:
        body_brace(g,s)
        wing_brace(g,s)
    finish(root,"side_braces_and_locks",g)


# Assembly: main_gear_bays

def wheel_well(g,s,under_wing):
    if under_wing:
        a,b = 3.676,5.858
        start,end = 34.843,36.135
    else:
        a,b = .677,2.81
        start,end = 38.202,39.539
    def face(x,y,pad):
        if under_wing:
            return wing_xyz(s,x,y,-1.,pad)
        return floor_panel(s*x,y,pad)
    surfaces = []
    for x in interval(a,b,22):
        surfaces.append([face(x,y,.009) for y in interval(start,end,12)])
    skin(g,"s",surfaces,False,s<0)
    for t in interval(a,b,14):
        tube(g,"T",[face(t,y,.024) for y in interval(start,end,11)],.013,7)
    for y in [start,end,start+.233,end-.364]:
        tube(g,"S",[face(x,y,.016) for x in interval(a,b,22)],.016,8)
    for c in [a+.03,b-.03]:
        tube(g,"T",[face(c,y,.029) for y in interval(start,end,12)],.049,11)
    start,end = start-.11,end+.074
    for a0,b0 in [(a,b),(a+.256,b-.231)]:
        tube(g,"T",[face(a0,y,.013) for y in interval(start,end,14)],.007,6)


def inner_door(g,s):
    # Small inboard body-gear door. The tie rod runs from the reinforced
    # inner face of the panel to a bearing on the shock strut.
    def at(u,t,d=.0):
        y = lerp(lerp(38.619,39.603,u),lerp(38.638,39.524,u),t)
        z = lerp(1.79,1.431-.019*u,t)
        return Vector((s*(lerp(.704,.638,t)+d),y,z))
    bevel_plate(g,"F",[at(a,b) for a,b in [(0.,0.),(1.,0.),(1.,1.),(0.,1.)]],
                (-s*.035,.0,.0),s<0)
    # Rolled stiffeners and rivets sit on the rear face, below the top hinge.
    for u in [.037,.253,.609,.959]:
        moulding(g,"k",at(u,.137,.001),at(u,.943,.001),.012,.006,.0025,AX)
        for t in interval(.191,.837,7):
            cylinder(g,"T",at(u+.013,t,-.002),at(u+.013,t,.0025),.0036,7,.0029)
    for t in [.166,.924]:
        for u in interval(.065,.928,20):
            cylinder(g,"T",at(u,t,-.002),at(u,t,.0025),.0036,7,.0029)
    for u in (.127,.862):
        cylinder(g,"k",at(u-.068,.113,.013),at(u+.068,.113,.013),.021,15)
        p = at(u,.205,.006)
        moulding(g,"k",at(u,.106,.006),p,.045,.023,.005,AX)
        bearing_pin(g,p,AX,.017,.012)
    u,t = .568,.658
    base = at(u,t,.002)
    a = at(u,t,.054)
    b = Vector((s*1.723,38.951,1.538))
    p = at(u,t-.143,.004)
    q = at(u,t+.143,.004)
    moulding(g,"k",p,q,.112,.015,.006,AX)
    for delta in (-1.,1.):
        for z in (p,q):
            tip = z+Vector((s*.008,delta*.041,.0))
            cylinder(g,"T",vec(tip,AX,-s*.009),vec(tip,AX,s*.005),.007,6)
        dy = delta*.024
        for pivot,v in [(a,base),(b,Vector((s*1.849,38.95,1.538)))]:
            moulding(g,"k",vec(v,AY,dy),vec(pivot,AY,dy),.013,.045,.006)
            cylinder(g,"k",vec(pivot,AY,dy-.006),vec(pivot,AY,dy+.006),.023,16)
    for pivot in (a,b):
        bearing_pin(g,pivot,AY,.069,.016)
    cylinder(g,"L",a,b,.0114,16)
    for p,q in [(a,b),(b,a)]:
        axis = norm(q-p)
        cylinder(g,"T",p,vec(p,axis,.058),.016,15,.013)
        cylinder(g,"k",vec(p,axis,.056),vec(p,axis,.074),.0167,6)
        cylinder(g,"k",vec(p,axis,.087),vec(p,axis,.118),.0132,14)


def wing_door_hem(g,s,edge):
    # Join the outer and inner skins of the tapered door to the rolled
    # aluminium shoe. Share the door's last chordwise row across the fold.
    rails = []
    for i,y in enumerate(interval(35.051,36.068,8)):
        first = len(g[0])
        for a in interval(.0,pi,16):
            g[0].append((s*(6.81+.015*sin(a)),y,1.369+.015*cos(a)))
        rails.append([edge+i]+list(range(first,first+17))+[edge+17-i])
    for a,b in zip(rails,rails[1:]):
        for i in range(18):
            face = (a[i],a[i+1],b[i+1],b[i])
            g[1].append(face if s>0 else face[::-1])
        g[2].extend(["L"]+["T"]*16+["P"])
        g[3].extend([False]+[True]*16+[False])
    # Close the splayed ends independently of the planar half-round caps.
    for j in (0,-1):
        a = rails[j]
        for face in [(a[0],a[1],a[-2]),(a[0],a[-2],a[-1]),tuple(a[1:-1])]:
            g[1].append(face[::-1] if (j==0)==(s>0) else face)
            g[2].append("T")
            g[3].append(False)


def main_gear_door(g,s,wing):
    rows = []
    for t in interval(.0,1.,20):
        row = [gate_point(s,u,t,wing,.0) for u in fracs(8)]
        row += [gate_point(s,u,t,wing,-.054) for u in interval(1.,.0,8)]
        rows.append(row)
    # The hinge cap follows the chordwise camber. The wing-gear panel
    # continues into a rolled shoe where the body-gear panel ends flat.
    start = len(g[0])
    first = len(g[1])
    skin(g,"F",rows,True,s>0)
    for j in range(len(rows)-1):
        # Sharp returns do not share their normals with the broad outer sheet.
        g[3][first+18*j+8] = False
        g[3][first+18*j+17] = False
    for j in ((0,) if wing else (0,len(rows)-1)):
        k = start+j*18
        for i in range(8):
            face = (k+i,k+i+1,k+16-i,k+17-i)
            g[1].append(face if (j==0)==(s>0) else face[::-1])
            g[2].append("F")
            g[3].append(False)
    for n in [0,8]:
        path = [row[n] for row in rows]
        if wing:
            # Stop the edge moulding just above the fold instead of running
            # its tilted end cap through the aluminium return.
            path[-1] = gate_point(s,n/8,.994,True,.0)
        tube(g,"L",path,.009,6)
    for n in [6,16]:
        tube(g,"I",rows[n][:9],.0048,6)
    # Rolled inner edges, stiffeners, inspection panels and fastener runs.
    for u in [.085,.274,.721,.92]:
        path = [gate_point(s,u,t,wing,-.067) for t in interval(.037,.963,20)]
        tube(g,"k",path,.018,7)
        for t in interval(.058,.923,13):
            p = gate_point(s,u,t,wing,-.085)
            bead(g,"D",p,(.006,.008,.009),7,4)
    for t in [.102,.344,.796]:
        path = [gate_point(s,u,t,wing,-.083) for u in interval(.035,.961,12)]
        tube(g,"L",path,.018,8)
    for a,b in [(.394,.577),(.547,.259)]:
        panel = [gate_point(s,u+a,v+b,wing,-.056) for u,v in roundrect(.167,.121,.013)]
        tube(g,"I",panel,.008,7,True)
    a = gate_point(s,.051,.008,wing,-.028)
    b = gate_point(s,.951,.008,wing,-.028)
    cylinder(g,"L",a,b,.032,13)
    for t in [.125,.275,.678,.883]:
        p = blend(a,b,t)
        cylinder(g,"T",vec(p,AY,-.053),vec(p,AY,.053),.044,14)
    for side in [0.,1.]:
        thickness = .186 if wing else .223
        section = []
        for t in interval(.016,.987,24):
            x,y,z = gate_point(s,side,t,wing,-.013)
            # The folded edge sits proud of the door. A coplanar flange here
            # would flicker against the sidewall when viewed from behind.
            y -= .0035*(1.-2.*side)
            d = thickness*(.59+.57*sin(t*pi))
            q = [(x,y,z),(x-s*d,y,z),(x-s*d,y+.023*(1.-2.*side),z),(x,y+.023*(1.-2.*side),z)]
            section.append(q)
        skin(g,"k",[rounded_loop(profile,.004,3) for profile in section],
             True,(side>.5)==(s>0),True)
        for points in section[::3]:
            cylinder(g,"T",points[1],vec(points[1],AX,-s*.005),.008,7)
        for i in [0,1]:
            tube(g,"L",[row[i] for row in section],.008,7)
    if wing:
        wing_door_hem(g,s,start+18*(len(rows)-1))
    else:
        inner_door(g,s)
        for u in [.05,.31,.75,.96]:
            p = gate_point(s,u,.115,False,-.133)
            cylinder(g,"k",p,(s*3.047,p[1],2.426),.027,12)
            bearing_pin(g,p,AY,.072,.038)
        for u in [.18,.36,.59,.756]:
            pts = [gate_point(s,u,t,False,.005) for t in interval(.036,.95,19)]
            tube(g,"P",pts,.007,6)


def main_gear_bays(root):
    g = sheet()
    for s in [1.,-1.]:
        for wing in [True,False]:
            wheel_well(g,s,wing)
            main_gear_door(g,s,wing)
    finish(root,"wheel_wells_and_doors",g)


# Assembly: steering_collar

def steering_lights(g,x):
    y,z = 7.293,1.684
    # Glass lamp cups with a narrow silver reflector behind the outer rim.
    moulding(g,"k",(x,y+.049,z-.093),(x,y+.066,z+.115),.184,.113,.013,AY)
    cylinder(g,"k",(x,y-.045,z),(x,y+.063,z),.079,24)
    for h,r,col in [(.047,.085,"k"),(.069,.083,"s"),(.076,.073,"L"),(.083,.059,"M")]:
        cylinder(g,col,(x,y-h,z),(x,y-h+.022,z),r,28)
    bead(g,"w",(x,y-.088,z),(.047,.017,.047),28,13)
    ring(g,"T",(x,y-.074,z),AY,.084,.009,28,6)
    for q in [-1.,1.]:
        cylinder(g,"T",(x+q*.051,y-.011,z+.094),(x+q*.051,y+.024,z+.094),.008,7)


def steering_collar(root):
    g = sheet()
    shaft = Vector((.0,7.643,.0))
    # The crown of the wheel is just aft of the strut centreline.
    lathe(g,"k",(.0,7.74,.6102),AX,[(-.471,.076),(-.227,.077),(-.183,.113),
          (-.105,.117),(.0,.118),(.105,.117),(.183,.113),(.227,.077),(.471,.076)],30,True)
    for d in [-.148,.148]:
        ring(g,"T",(d,7.74,.61),AX,.115,.007,18,6)
    lathe(g,"k",shaft,AZ,[(.564,.043),(.583,.121),(.606,.15),(.68,.151),
           (.823,.147),(.947,.118),(1.024,.124),(1.046,.136),(1.095,.128)],30,True)
    cylinder(g,"H",(.0,7.643,1.032),(.0,7.643,1.479),.102,32)
    lathe(g,"k",shaft,AZ,[(1.286,.115),(1.307,.139),(1.342,.147),(1.387,.145),
            (1.408,.135),(1.647,.132),(1.739,.168),(1.864,.148),(2.027,.144),
            (2.041,.157),(2.426,.161),(2.59,.164)],33,True)
    for z,r in [(1.354,.14),(1.392,.135),(1.525,.134),(1.798,.153),(2.036,.158),(2.199,.164)]:
        ring(g,"T",vec(shaft,AZ,z),AZ,r,.009,26,6)
    a,b,c = Vector((.0,7.604,.651)),Vector((.0,6.918,.952)),Vector((.0,7.549,1.473))
    for q,r in [(a,.036),(b,.041),(c,.038)]:
        bearing_pin(g,q,AX,.313,r)
    for s in [-1.,1.]:
        p = vec(a,AX,s*.112)
        q = vec(b,AX,s*.093)
        r = vec(c,AX,s*.119)
        moulding(g,"k",p,q,.042,.071,.009)
        moulding(g,"k",q,r,.041,.066,.011)
        cylinder(g,"T",vec(q,AX,-.014*s),vec(r,AX,-.021*s),.013,8)
        bearing_pin(g,(s*.147,7.697,1.761),AX,.059,.077)
        blade = vec(c,AX,s*.141)
        moulding(g,"k",blade,(s*.158,7.889,1.476),.065,.034,.007)
        cylinder(g,"S",(s*.16,7.891,1.394),(s*.16,7.891,1.584),.039,11)
        cylinder(g,"T",(s*.154,7.877,1.48),(s*.164,7.987,1.48),.043,10)
        hydraulic_ram(g,(s*.164,7.952,1.48),(s*.12,8.352,1.48),.066)
        bearing_pin(g,(s*.104,8.321,1.48),AX,.14,.065)
        cylinder(g,"k",(s*.142,7.349,1.687),(s*.11,7.593,1.762),.041,11)
        hardline(g,"G",[(s*.041,7.792,2.292),(s*.171,7.781,2.095),
            (s*.157,7.721,1.911),(s*.191,7.719,1.778),(s*.193,7.797,1.646),
            (s*.207,7.917,1.584),(s*.171,7.928,1.488)],.013)
        hardline(g,"G",[(s*.073,7.462,2.231),(s*.064,7.473,1.909),
             (s*.095,7.449,1.768),(s*.164,7.416,1.697),(s*.172,7.37,1.641)],.012)
        steering_lights(g,s*.161)
    for ox in [-.104,.104]:
        cylinder(g,"k",(ox,7.46,1.65),(ox,7.46,1.805),.024,12)
        bearing_pin(g,(ox,7.422,1.712),AX,.102,.042)
        moulding(g,"k",(ox,7.463,1.686),(ox,7.337,1.715),.052,.088,.013)
    for j in range(3):
        z = 1.417+j*.064
        cylinder(g,"k",(.0,7.643,z-.014),(.0,7.643,z+.014),.185,25)
        moulding(g,"k",(.0,7.674,z),(.0,7.887,z),.249,.027,.005)
    bearing_pin(g,(.0,7.831,1.867),AX,.389,.065)
    p = (.0,7.797,1.882)
    q = (.0,8.618,2.438)
    hydraulic_ram(g,p,q,.072)
    bearing_pin(g,p,AX,.424,.073)
    for d in [-1.,1.]:
        moulding(g,"T",(d*.102,8.319,1.479),(d*.051,7.807,1.487),.047,.061,.009)
    bearing_pin(g,blend(p,q,.677),AX,.124,.066)
    cylinder(g,"k",(.0,7.678,2.126),(.0,8.011,2.613),.085,18)
    moulding(g,"k",(.0,8.103,1.479),(.0,8.103,1.504),.382,.125,.008,AY)
    finish(root,"steering_links_and_lamp_cups",g)


# Assembly: nose_doors

def nose_lid(s,u,t,d):
    x = .676+.096*t
    y = 7.306+u-.063*t
    z = 2.565-.127*u-.557*t
    return s*(x+d),y,z


def nose_doors(root):
    g = sheet()
    rows = []
    for u in interval(-.677,.677,20):
        rows.append([barrel_z(u,y,-1.,.011) for y in interval(6.773,7.934,14)])
    skin(g,"s",rows)
    for s in [1.,-1.]:
        path = [barrel_z(s*.646,y,-1.,.006) for y in interval(4.953,8.737,38)]
        tube(g,"I",path,.006,6)
        for y in [4.989,6.771,7.883,8.689]:
            tube(g,"I",[barrel_z(x,y,-1.,.005) for x in interval(-.678,.678,29)],.006,6)
        p = [nose_lid(s,u,t,.0) for u,t in [(-.498,0.),(.498,.0),(.498,1.),(-.498,1.)]]
        bevel_plate(g,"W",p,(-s*.035,.0,.0),s<0)
        for u in [-.461,-.254,.223,.461]:
            cylinder(g,"k",nose_lid(s,u,.0,-.054),nose_lid(s,u,.975,-.054),.016,10)
        for d in [-.339,.361]:
            p = Vector(nose_lid(s,d,.511,-.061))
            q = Vector((s*.183,7.315+d,2.518))
            hydraulic_ram(g,p,q,.023)
            t = barrel_z(q.x,q.y,-1.,-.06)
            bearing_pin(g,q,AY,.068,.031)
            moulding(g,"T",q,t,.073,.053,.007,AY)
            bearing_pin(g,p,AY,.046,.033)
        p = nose_lid(s,-.497,.0,-.024)
        q = nose_lid(s,.497,.0,-.024)
        cylinder(g,"T",p,q,.042,13)
        for u in [-.383,-.168,.237,.384]:
            p = nose_lid(s,u,.0,-.02)
            moulding(g,"k",p,barrel_z(s*.617,p[1],-1.,-.021),.074,.046,.007,AY)
        for face in inscription("YA",.436,.312,.0,.274):
            patch(g,"B",[nose_lid(s,s*u,.5-v/.557,.0012) for u,v in face])
    finish(root,"ya_registration_doors",g)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Preserve the navy crane artwork. Keep the upper wing more diffuse than the glossy hull.
    # Separate etched inlet panels, composite blades, titanium strips and hot chevrons.
    apply_finishes(root, [
        layer("W", "paint", .037, .317, .284, coat=(.584,.139), pitch=3.486),
        layer("B N b", "paint", .096, .304, .247, coat=(.592,.135), pitch=2.856),
        layer("P", "paint", .102, .455, .291, coat=(.337,.188), pitch=3.413),
        layer("F", "paint", .062, .351, .301, coat=(.486,.158)),
        layer("A", "satin", .09, .767, .43, pitch=.754),
        layer("V", "glass", .432, .08, coat=(.725,.051)),
        layer("C", "glass", .563, .118, coat=(.66,.069), colour="373a3d"),
        layer("c", "glass", .359, .133, coat=(.571,.084)),
        layer("d", "glass", .404, .119, coat=(.619,.081)),
        layer("w", "glass", .321, .097, coat=(.651,.056)),
        layer("v X", "trim", .06, .634),
        layer("D K", "trim", .021, .792),
        layer("I L u", "alloy", .863, .409, .437, pitch=1.07),
        layer("T", "alloy", .796, .501, .465),
        layer("S E", "temper", .754, .527, .463, pitch=1.13),
        layer("M", "chrome", .956, .147),
        layer("n", "alloy", .933, .309, .374, pitch=.925),
        layer("l", "liner", .292, .695, .715, pitch=.15),
        layer("t", "weave", .278, .507, .203, pitch=.093),
        layer("i", "alloy", .912, .334, .323, pitch=.473),
        layer("s", "paint", .128, .382, .218, coat=(.387,.178), pitch=.783),
        layer("q", "alloy", .878, .407, .447),
        layer("m e", "temper", .77, .529, .584, pitch=1.243),
        layer("p o", "temper", .741, .476, .513, pitch=.917),
        layer("G", "satin", .231, .675, .313),
        layer("k", "paint", .173, .47, .347, coat=(.245,.206)),
        layer("H", "chrome", .979, .121),
        layer("R", "rubber", .017, .804, .658, colour="282a2d"),
        layer("Q", "rubber", .008, .864, .819, colour="373739"),
    ])
