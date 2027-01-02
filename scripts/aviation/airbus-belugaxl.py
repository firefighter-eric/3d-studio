# Studio construction tools. Each part uses an indexed mesh and a local palette.
# Distances in metres. Longitudinal dimensions below are stations aft of the nose.
from math import sin, cos, tan, acos, asin, atan2, floor, radians, pi, sqrt, exp
from mathutils import Vector, Quaternion

ZERO = (0., 0., 0.)
AX = (1., 0., 0.)
AY = (0., 1., 0.)
AZ = (0., 0., 1.)
OFFSET = 31.56
FLOOR = 5.092
JOIN = 7.851
CROWN = 12.953
HINGE = (0., 11.723, 12.971)
LOW = 1.271
AFT = 14.4
RADIUS = 2.862
BELLY = 2.463
POD = 9.369
FAN_LIP = 19.649
FAN_H = 2.573
NOSE_AXLE = 8.210
MAIN_AXLE = NOSE_AXLE + 22.19
MAIN_HALF = 5.34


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


def rubber_tyre(g,r,w):
    # Axial and radial coordinates as fractions of the half-width and radius.
    # The very bottom is flattened for a loaded wheel on the apron.
    profile = [
        (-.679,.406,"R"),(-.723,.459,"R"),(-.817,.56,"R"),(-.932,.683,"R"),
        (-.988,.753,"R"),(-1.,.812,"R"),(-.967,.883,"R"),(-.854,.945,"Q"),
        (-.697,.977,"Q"),(-.535,.987,"Q"),(-.464,.988,"K"),(-.452,.972,"K"),
        (-.425,.972,"K"),(-.414,.991,"Q"),(-.197,.996,"Q"),(-.169,.997,"K"),
        (-.157,.978,"K"),(-.125,.978,"K"),(-.115,.999,"Q"),(0.,1.,"Q"),
        (.115,.999,"K"),(.125,.978,"K"),(.157,.978,"K"),(.169,.997,"Q"),
        (.197,.996,"Q"),(.414,.991,"K"),(.425,.972,"K"),(.452,.972,"K"),
        (.464,.988,"Q"),(.535,.987,"Q"),(.697,.977,"Q"),(.854,.945,"R"),
        (.967,.883,"R"),(1.,.812,"R"),(.988,.753,"R"),(.974,.716,"Q"),
        (.968,.713,"Q"),(.95,.707,"R"),(.932,.683,"R"),(.817,.599,"R"),
        (.756,.492,"R"),(.722,.446,"R"),(.676,.409,"R"),(-.679,.406,"R")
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
    # Machined outer rim, inner bowl and bearing cap. The main wheels have
    # a dark brake pack; the steering wheels carry white-painted covers.
    tyre=r*(.2032/.525 if small else .2921/.7)
    scale=.5*w
    plate="F" if small else "K"
    dish="P" if small else "G"
    sections=[(-.79,.07,"S"),(-.778,.551,"G"),(-.765,.941,"T"),
        (-.723,1.042,"L"),(-.71,1.085,"n"),(-.599,1.089,"T"),
        (.671,1.079,"D"),(.739,1.117,"n"),(.819,1.12,"F"),
        (.862,1.102,"F"),(.869,.995,"F"),(.85,.93,dish),
        (.732,.887,dish),(.681,.779,plate),(.69,.591,plate),
        (.751,.541,dish),(.918,.496,dish),(.96,.416,dish),
        (.984,.382,"n"),(.986,.323,"n"),(.948,.302,plate),(.946,.021,plate)]
    rows=[]
    for u,v,col in sections:
        rows.append([(u*scale,-v*tyre*sin(a),v*tyre*cos(a)) for a in circle(52)])
    k=len(g[2])
    skin(g,"T",rows,True,False,True)
    g[2][k:-2]=[c for u,v,c in sections[:-1] for j in range(52)]
    for u,v,rr,material in ((.862,1.064,.014,"n"),(.861,.978,.013,"P"),
            (.848,.922,.022,dish),(.916,.502,.014,"G"),(.984,.372,.011,"M")):
        ring(g,material,(scale*u,.0,.0),AX,tyre*v,rr*tyre,48,6)
    for t in circle(10 if small else 18):
        radius=.744*tyre
        point=Vector((.69*scale,radius*sin(t),radius*cos(t)))
        cylinder(g,"G",vec(point,AX,-.006),vec(point,AX,.008),.091*tyre,12)
        cylinder(g,"S",vec(point,AX,.008),vec(point,AX,.019),.073*tyre,6,.065*tyre)
        cylinder(g,"M",vec(point,AX,.019),vec(point,AX,.022),.029*tyre,10)
    cylinder(g,"P" if small else "T",(.838*scale,.0,.0),(.997*scale,.0,.0),.337*tyre,38,.386*tyre,.007)
    for a in circle(5 if small else 7):
        p=(scale,.273*tyre*sin(a),.273*tyre*cos(a))
        cylinder(g,"L",vec(p,AX,-.003),vec(p,AX,.007),.01,6)
    p=(.796*scale,-.765*tyre,-.134*tyre)
    cylinder(g,"T",vec(p,AX,-.029),vec(p,AX,.023),.009,11)
    bead(g,"J",vec(p,AX,.025),(.007,.01,.01),10,5)
    if not small:
        # Disc stack, pressure cylinders and a ring of torque rods.
        a=(-.77*scale,.0,.0)
        lathe(g,"G",a,AX,[(-.208,.19),(-.181,.212),(-.166,.241),
            (-.134,.246),(-.027,.252),(.002,.25)],44,True)
        for i in range(7):
            ring(g,"S",vec(a,AX,-.124+i*.016),AX,.248,.007,38,5)
        for t in circle(10):
            b=Vector(a)+Vector((-.137,.184*sin(t),.184*cos(t)))
            cylinder(g,"k",vec(b,AX,-.073),vec(b,AX,.041),.042,12,.046,.006)
            cylinder(g,"T",vec(b,AX,-.088),vec(b,AX,-.068),.018,8)
            c=Vector(a)+Vector((-.119,.236*sin(t),.236*cos(t)))
            cylinder(g,"L",vec(c,AX,-.043),vec(c,AX,.128),.012,9)
        ring(g,"D",vec(a,AX,-.205),AX,.109,.027,33,7)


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
        return .855,[[(0.,0.),(.217,0.),(.217,.399),(.643,.399),(.643,0.),(.855,0.),
                      (.855,1.),(.643,1.),(.643,.591),(.217,.591),(.217,1.),(0.,1.)]]
    if ch=="K":
        return .897,[[(.0,.0),(.217,.0),(.217,.339),(.314,.439),(.639,.0),(.897,.0),
                      (.461,.589),(.851,1.),(.586,1.),(.217,.603),(.217,1.),(.0,1.)]]
    if ch=="I":
        return .217,[[(.0,.0),(.217,.0),(.217,1.),(0.,1.)]]
    if ch=="J":
        a = [(0.,.344)]+arc2(.338,.304,.338,.318,180.,360.,20)
        a.extend([(.676,1.),(.459,1.)])
        a.extend(arc2(.335,.32,.124,.153,0.,-180.,15))
        return .676,[a+[(.211,.344)]]
    if ch=="L":
        return .685,[[(0.,0.),(.685,0.),(.685,.193),(.217,.193),(.217,1.),(0.,1.)]]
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
    if ch=="-":
        return .429,[[(0.,.349),(.429,.349),(.429,.506),(0.,.506)]]
    if ch=="1":
        return .452,[[(0.,.648),(.244,.771),(.244,0.),(.452,0.),(.452,1.),(.266,1.),(.199,.921),(0.,.835)]]
    if ch=="2":
        a = bezier2((.012,.688),(.016,.904),(.147,1.014),(.372,1.014))
        a.extend(bezier2(a[-1],(.596,1.014),(.725,.891),(.725,.706))[1:])
        a.extend(bezier2(a[-1],(.725,.458),(.437,.347),(.275,.18))[1:])
        a.extend([(.738,.18),(.738,0.),(0.,0.),(0.,.128)])
        a.extend(bezier2(a[-1],(.204,.453),(.52,.537),(.52,.71))[1:])
        a.extend(bezier2(a[-1],(.52,.861),(.236,.89),(.221,.681))[1:])
        return .738,[a]
    if ch=="4":
        return .794,[[(.416,.0),(.614,.0),(.614,.213),(.794,.213),(.794,.385),(.614,.385),
                       (.614,1.),(.425,1.),(0.,.379),(0.,.213),(.416,.213)],
                      [(.416,.385),(.209,.385),(.416,.71)]]
    if ch=="5":
        a = [(.703,1.),(.103,1.),(.042,.476),(.208,.449)]
        a.extend(bezier2(a[-1],(.297,.551),(.528,.566),(.528,.328))[1:])
        a.extend(bezier2(a[-1],(.528,.143),(.253,.056),(.212,.271))[1:])
        a.extend(bezier2((0.,.26),(.025,.069),(.137,-.015),(.359,-.015)))
        a.extend(bezier2(a[-1],(.597,-.015),(.742,.137),(.742,.346))[1:])
        a.extend(bezier2(a[-1],(.742,.603),(.547,.771),(.256,.653))[1:])
        a.extend([(.279,.819),(.703,.819)])
        return .742,[a]
    if ch in "69":
        a = bezier2((.73,.761),(.684,.986),(.514,1.014),(.379,1.014))
        a.extend(bezier2(a[-1],(.189,1.014),(0.,.891),(0.,.486))[1:])
        a.extend(bezier2(a[-1],(0.,.133),(.122,-.015),(.373,-.015))[1:])
        a.extend(arc2(.376,.329,.378,.344,-90.,119.,21)[1:])
        a.extend(bezier2(a[-1],(.218,.862),(.436,.94),(.516,.733))[1:])
        b = arc2(.377,.328,.163,.179,n=22)[:-1]
        if ch=="9":
            a = [(.757-x,1.-z) for x,z in a]
            b = [(.757-x,1.-z) for x,z in b]
        return .754,[a,b]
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

def barrel_half(z):
    # Squared breadth permits a fair crown, including the last few millimetres.
    return sqrt(max(0.,spline([
        (FLOOR,RADIUS**2),(5.316,2.986**2),(5.66,3.215**2),
        (6.163,3.535**2),(6.636,3.812**2),(7.122,4.066**2),
        (7.636,4.244**2),(8.14,4.348**2),(8.641,4.396**2),
        (8.952,4.400**2),(9.523,4.356**2),(10.112,4.232**2),
        (10.612,4.059**2),(11.002,3.885**2),(11.368,3.642**2),
        (11.772,3.293**2),(12.102,2.912**2),(12.432,2.421**2),
        (12.672,1.853**2),(12.822,1.348**2),(12.912,.827**2),
        (CROWN,.0)],z)[0]))


def head_joint(z):
    return lerp(JOIN,11.67,(z-FLOOR)/(CROWN-FLOOR))


def brow_curve(z):
    # Sagittal line of the main-deck door. The closed lip sits over the pilots.
    return spline([(FLOOR,2.44),(5.53,2.709),(6.316,3.218),
                  (7.377,3.87),(8.223,4.406),(9.04,4.934),
                  (9.734,5.479),(10.39,6.086),(10.927,6.674),
                  (11.522,7.425),(11.991,8.162),(12.326,8.907),
                  (12.607,9.59),(12.809,10.323),(12.918,11.003),
                  (12.947,11.409),(CROWN,11.657)],z)[0]


def door_pt(z,a,lining=.0):
    # The outer and inner edges agree on one inclined closing plane.
    zs=lerp(z,lerp(FLOOR+.136,CROWN-.183,(z-FLOOR)/(CROWN-FLOOR)),lining)
    r=barrel_half(z)*(1.-.046*lining)
    joint=head_joint(zs)-.013
    yf=brow_curve(z)+(.203-.29313*((z-FLOOR)/(CROWN-FLOOR))**5)*lining
    k=spline([(FLOOR,4.983),(5.76,4.27),(6.64,3.044),(7.45,1.652),
              (8.73,.462),(10.86,.0)],z)[0]
    u=1.-cos(a)
    return (r*sin(a),joint-(joint-yf)**2*(1.-u)/(joint-yf+k*u+.00000001),zs)


def chine_band(z):
    # Planform sections of the lowered crew compartment and radome.
    y,c,w2=spline([(LOW,3.571,3.571,.0),(1.286,3.016,3.643,.351**2),
        (1.351,2.293,3.874,.774**2),(1.508,1.621,4.317,1.348**2),
        (1.802,1.016,4.875,1.881**2),(2.017,.653,5.146,2.156**2),
        (2.279,.324,5.392,2.375**2),(2.561,.088,5.611,2.507**2),
        (2.732,.009,5.778,2.578**2),(2.814,.0,5.859,2.614**2),
        (2.938,.018,5.983,2.663**2),(3.095,.087,6.122,2.708**2),
        (3.319,.338,6.314,2.747**2),(3.497,.652,6.482,2.77**2),
        (3.641,1.034,6.621,2.79**2),(3.738,1.328,6.76,2.808**2),
        (3.792,1.493,6.829,2.818**2),(3.944,1.658,6.933,2.827**2),
        (4.236,1.88,7.164,2.842**2),(4.524,2.075,7.373,2.853**2),
        (FLOOR,2.44,JOIN,RADIUS**2)],z)
    return y+.007*(1.-ease(y/1.195)),c,sqrt(max(.0,w2))


def chine_rake(z):
    return spline([(LOW,.0),(1.44,1.972),(1.801,5.624),(2.256,9.511),
                  (2.638,12.164),(2.884,12.694),(3.298,11.817),
                  (3.528,9.913),(3.713,7.759),(3.93,6.607),
                  (4.167,6.091),(4.652,5.403),(FLOOR,4.983)],z)[0]


def chin_fair(w,cosine):
    factor=.125+.875*ease(cosine/.399)
    return w*sqrt(max(0.,1.-cosine*cosine*factor))


def chine_pt(z,a):
    y,c,w=chine_band(z)
    u=1.-cos(a)
    x=chin_fair(w,cos(a))*(1 if a>0 else -1)
    return (x,c-(c-y)**2*(1.-u)/(c-y+chine_rake(z)*u+.00000001),z)


def keel_z(y):
    return spline([(3.571,LOW),(3.683,LOW+.00089),(4.328,1.296),(5.237,1.372),
                   (7.357,1.668),(10.654,2.206),(12.237,2.403),
                   (13.322,2.457),(AFT,BELLY)],y)[0]


def chin_turn(u,t):
    a=u*pi*.5
    z=FLOOR-(FLOOR-LOW)*cos(a)
    yf,c,w=chine_band(z)
    rate=ease(t)
    x=lerp(w*(1 if u>0 else -1),RADIUS*sin(a),rate)
    y=lerp(c,AFT,t)
    z+=cos(a)*(keel_z(lerp(3.571,AFT,t))-LOW)
    return (x,y,z)


def chine_x(y,z):
    yf,c,w=chine_band(z)
    if y<=c:
        d=c-yf
        u=(y-yf)*d/max(.0000001,d*d+chine_rake(z)*(c-y))
        return chin_fair(w,1.-u)
    if y>=AFT:
        return RADIUS*sqrt(max(.0,1.-((FLOOR-z)/(FLOOR-BELLY))**2))
    for j in range(5):
        t=clamp((y-c)/(AFT-c))
        h=keel_z(lerp(3.571,AFT,t))
        a=acos(clamp((FLOOR-z)/(FLOOR-h)))
        y0,c,w=chine_band(FLOOR-(FLOOR-LOW)*cos(a))
    return lerp(w,RADIUS*sin(a),ease(t))


def shell_shape(y):
    # Lower and upper skins carry separate curvature into the conical tail.
    # Columns: keel, junction height, crown, waist, envelope, elliptical blend.
    return spline([
        (AFT,BELLY,FLOOR,CROWN,RADIUS,4.4,.0),
        (37.622,BELLY,FLOOR,CROWN,RADIUS,4.4,.0),
        (39.3,BELLY,FLOOR,12.893,RADIUS,4.385,.0),
        (41.35,BELLY,FLOOR,12.681,RADIUS,4.282,.0),
        (42.5,2.481,5.098,12.487,2.853,4.183,.0),
        (43.84,2.572,5.142,12.236,2.814,4.012,.057),
        (46.12,2.973,5.378,11.694,2.723,3.705,.131),
        (48.584,3.540,5.768,10.958,2.601,3.253,.296),
        (50.127,3.971,6.021,10.457,2.482,2.954,.443),
        (52.034,4.507,6.38,9.981,2.303,2.518,.659),
        (53.781,4.983,6.678,9.534,2.046,2.127,.837),
        (55.406,5.411,6.939,9.065,1.79,1.815,.944),
        (57.392,5.952,7.193,8.552,1.314,1.314,1.),
        (58.918,6.385,7.286,8.165,.929,.929,1.),
        (60.167,6.745,7.374,7.962,.6,.6,1.),
        (60.896,7.032,7.434,7.817,.396,.396,1.),
        (61.118,7.103,7.44,7.765,.336,.336,1.)],y)


def hull_side_at(z,form):
    low,crease,roof,r,w,t=form
    if z<=crease:
        return r*sqrt(max(0.,1.-((z-crease)/(crease-low))**2))
    v=clamp((z-crease)/(roof-crease))
    bell=barrel_half(lerp(FLOOR,CROWN,v))
    partial=w*bell/4.4+(r-w*RADIUS/4.4)*(1.-ease(v*2.1))
    return lerp(partial,r*sqrt(max(.0,1.-v*v)),t)


def hull_skin(side,y,z,d=.0):
    if y>=AFT:
        x=hull_side_at(z,shell_shape(y))
    elif z<=FLOOR:
        x=chine_x(y,z)
    else:
        x=barrel_half(z)
    return (side*(x+d),y,z)


def keel(side,y,x,d=.0):
    low,h,z,r,w,t=shell_shape(y)
    return (side*x,y,h-(h-low)*sqrt(max(.0,1.-(x/r)**2))-d)


def fore_fan(g,col,row,point,rev=False):
    idx=len(g[0])
    g[0].extend(row+[point])
    q=idx+len(row)
    for i in range(idx,q-1):
        g[1].append((i,q,i+1) if rev else (i,i+1,q))
        g[2].append(col)
        g[3].append(True)


def panel_center(g,col,rim,center,rev):
    # The rim has many collinear samples. Fan to a point on the curved
    # panel instead of leaving the cap to a planar n-gon tessellator.
    ring=len(g[0])
    n=len(rim)
    hub=ring+n
    g[0].extend(rim+[center])
    for i in range(n):
        a,b=ring+i,ring+(i+1)%n
        g[1].append((a,hub,b) if rev else (a,b,hub))
        g[2].append(col)
        g[3].append(True)


def deck_screens():
    # Lower inner corner followed by the lower outer, upper outer and
    # upper inner. Fit independently to the three camera-facing panels.
    geometry=[
        [(.047,1.576,3.853),(.784,1.983,3.857),(.756,2.397,4.293),(.046,2.035,4.296)],
        [(.893,2.071,3.824),(1.333,2.744,3.755),(.987,2.622,4.351),(.855,2.36,4.306)],
        [(1.354,2.861,3.776),(1.566,3.366,3.829),(1.247,3.007,4.188),(1.058,2.685,4.232)]]
    out=[]
    for corners in geometry:
        a,b,c,d=[Vector(p) for p in corners]
        n=norm((c-a).cross(d-b))
        center=(a+b+c+d)*.25
        rect=[p-n*n.dot(p-center) for p in (a,b,c,d)]
        plane=[]
        for i,p in enumerate(rect):
            q=rect[(i+1)%4]
            plane.append((p,norm(n.cross(q-p))))
        out.append((rect,center,n,plane))
    return out


def fair_brow(p,screens):
    x,y,z=p
    if z<3.604 or z>4.675 or abs(x)>1.822 or y>3.886:
        return p
    frac=.0
    ordinate=.0
    for rect,center,n,plane in screens:
        # In the station direction the normal form of the glass surface is linear.
        b=center.y-(n.x*(abs(x)-center.x)+n.z*(z-center.z))/n.y
        d=Vector((abs(x),b,z))
        dist=min((d-r).dot(w) for r,w in plane)
        if dist<-.16:
            continue
        k=ease((dist+.153)/.119)
        frac+=k
        ordinate+=(b+.011)*k
    if frac<.0001:
        return p
    return (x,lerp(y,ordinate/frac,min(1.,frac)),z)


def glass_at(screen,side,u,v,depth):
    (a,b,c,d),center,n,plane=screen
    p=a.lerp(b,u).lerp(d.lerp(c,u),v)+n*depth
    return (side*p.x,p.y,p.z)


def frame_samples(w,h,r,edges=5,arcs=5):
    corners=roundrect(w,h,r,arcs)
    pts=[]
    for j,(u,v) in enumerate(corners):
        pts.append((u,v))
        if (j+1)%(arcs+1)==0:
            a,b=corners[(j+1)%len(corners)]
            for t in fracs(edges)[1:-1]:
                pts.append((lerp(u,a,t),lerp(v,b,t)))
    return pts


def xl_identity():
    cross=[(-1.616,8.334),(-.945,9.02),(-1.619,9.705),(-1.157,9.693),(-.691,9.244),(-.227,9.679),
        (.272,9.679),(-.437,9.004),(.262,8.336),(-.17,8.336),(-.684,8.788),(-1.143,8.336)]
    ell=[(.347,9.678),(.693,9.678),(.693,8.644),(1.612,8.644),(1.612,8.334),(.347,8.334)]
    four=[(-.457,8.695),(-.457,8.905),(.331,9.522),(.639,9.522),(.639,8.903),
          (.849,8.903),(.849,8.694),(.639,8.694),(.639,8.512),(.343,8.512),(.343,8.695)]
    counter=[(-.076,8.903),(.343,9.239),(.343,8.903)]
    return [("f",.006,[cross]),("f",.006,[ell]),("B",.012,[four,counter])]


def section_sense(s,y,z):
    a=Vector(hull_skin(s,y+.004,z))-Vector(hull_skin(s,y-.004,z))
    b=Vector(hull_skin(s,y,z+.004))-Vector(hull_skin(s,y,z-.004))
    return norm(a.cross(b))*s


def decal(g,col,s,y,z,w,h,d=.009):
    rows=[]
    for v in interval(z-.5*h,z+.5*h,1+int(h/.068)):
        rows.append([hull_skin(s,u,v,d) for u in interval(y-.5*w,y+.5*w,1+int(w/.068))])
    skin(g,col,rows,False,s<0)


def side_bead(g,col,s,y,z,width,height,rad,d=.005):
    pts=frame_samples(width,height,min(rad,min(width,height)*.42),max(1,int(max(width,height)/.076)),5)
    tube(g,col,[hull_skin(s,y+a,z+b,d*.46) for a,b in pts],d,6,True)


def lift_pin(obj,degrees):
    animate(obj,"hatch",AX,degrees)
    obj["sequence"]=[.0,.0,.4,.0,.895,1.,1.,1.]
    return obj


def cove(y,t,d=.0):
    low,h,roof,r,w,m=shell_shape(y)
    z=lerp(5.024,roof-.178,cos(t*pi*.5))
    src=lerp(FLOOR,roof,cos(t*pi*.5))
    width=.956*hull_side_at(src,(low,h,roof,r,w,m))
    s=1 if t>.0 else -1
    return (s*width-d*sin(t*pi*.5),y,z-d*cos(t*pi*.5))


def arch_start(t):
    z=lerp(5.024,CROWN-.178,cos(t*pi*.5))
    return head_joint(z)+.071


def hatch_purlin(z,a,h):
    x,y,w=door_pt(z,a,1.)
    local=(z-FLOOR)/(CROWN-FLOOR)
    return (x*(1.-.26*h),y+cos(a)*h*(1.-local),w-h*local**3)


def access_hole(crew=False):
    # Shared coaming geometry on the curved keel, not a floating dark panel.
    if crew:
        t0,t1,a=.664,.807,.117
        sample=interval(-a,a,14)
    else:
        t0,t1,a=.344,.51,.122
        sample=schedule([(-.122,1),(-.117,14),(.117,1),(.122,0)])
    path=[chin_turn(u,t0) for u in sample[:-1]]
    path.extend([chin_turn(a,t) for t in interval(t0,t1,17)[:-1]])
    path.extend([chin_turn(u,t1) for u in sample[::-1][:-1]])
    path.extend([chin_turn(-a,t) for t in interval(t1,t0,17)[:-1]])
    return path


def stair_base(x,a,b):
    c,s=cos(radians(6.88)),sin(radians(6.88))
    return (x,10.8+a*c-b*s,2.218+a*s+b*c)


def sky_capital(ch):
    # Bold, squared cut vinyl for the large service titles.
    if ch=="A":
        return [[(.0,.0),(.42,1.),(.598,1.),(1.,.0),(.79,.0),(.505,.68),
            (.378,.357),(.558,.357),(.627,.163),(.291,.163),(.219,.0)]]
    if ch=="R":
        arc=[(.0,.0),(.0,1.),(.601,1.)]
        arc.extend(bezier2(arc[-1],(.835,1.),(.99,.888),(.99,.669))[1:])
        arc.extend(bezier2(arc[-1],(.99,.486),(.897,.402),(.742,.348))[1:])
        arc.extend([(.967,.0),(.66,.0),(.329,.519),(.585,.519)])
        arc.extend(bezier2(arc[-1],(.788,.519),(.783,.787),(.593,.787))[1:])
        return [arc+[(.268,.787),(.268,.0)]]
    if ch=="S":
        out=[(.883,.735)]
        for c,d,e in [((.643,.853),(.273,.878),(.273,.748)),
              ((.273,.602),(.996,.709),(.996,.304)),
              ((.996,.071),(.823,-.016),(.513,-.016)),
              ((.298,-.016),(.159,.012),(.0,.072))]:
            out.extend(bezier2(out[-1],c,d,e,12)[1:])
        out.append((.074,.283))
        for c,d,e in [((.291,.189),(.729,.139),(.729,.274)),
              ((.729,.425),(.019,.326),(.019,.706)),
              ((.019,.908),(.193,1.017),(.475,1.017)),
              ((.68,1.017),(.872,.976),(.961,.944))]:
            out.extend(bezier2(out[-1],c,d,e,12)[1:])
        return [out]
    if ch=="Z":
        return [[(.0,.0),(.387,1.),(.622,1.),(1.,.0),(.789,.0),(.723,.197),
             (.286,.197),(.212,.0)],[(.358,.4),(.649,.4),(.505,.751)]]
    if ch=="G":
        pts=arc2(.49,.5,.49,.513,35.,351.,42)
        pts.extend([(.987,.532),(.49,.532),(.592,.34),(.742,.34)])
        pts.extend(arc2(.49,.497,.278,.302,-34.,37.-360.,39))
        return [pts]
    width,paths=letterform(ch)
    return [[(x/width,y) for x,y in path] for path in paths]


def airbus_word(z,title=True):
    out=[]
    if title:
        bounds=[(.0,2.559),(2.694,3.224),(3.573,5.451),(5.718,7.703),(7.972,9.87),(10.042,11.89)]
        label="AIRBUS"
    else:
        bounds=[(.0,1.341),(1.484,2.727),(2.918,4.117),(4.218,5.543),(5.683,7.176),(7.053,8.776)]
        label="BELUGZ"
    for ch,ab in zip(label,bounds):
        path=[[(lerp(ab[0],ab[1],u),v*z) for u,v in contour] for contour in sky_capital(ch)]
        out.extend(cut_contours(path,.071))
    return out


def foil_lens(t):
    # Full, rounded entrance. A finite edge survives the last span station.
    return 10.*(.2969*sqrt(t)-t*(.1260+t*(.3516-t*(.2843-.1015*t))))


def dorsal_stations(z):
    q=(z-10.16)/8.79
    le=lerp(50.624,59.133,q)+.167*(1.-sqrt(max(.0,1.-clamp((z-18.787)/.163)**2)))
    te=lerp(59.202,62.278,q)
    blue=lerp(51.199,59.658,q)
    limit=min(te,lerp(57.773,60.104,(z-10.16)/2.596))
    return le,blue,limit,te


def fin_half(y,z):
    le,blue,limit,te=dorsal_stations(z)
    t=clamp((y-le)/(te-le))
    k=lerp(.058,.046,(z-10.16)/8.79)
    return (te-le)*k*foil_lens(t)


def upright(s,y,z,d=.0):
    return (s*(fin_half(y,z)+d),y,z)


def tailcap_stations(z):
    # The aft extension over the APU narrows and meets the fixed fin platform.
    first=44.65+.665*(z-7.2)
    last=61.079-.041*(z-7.2)
    w=lerp(.686,.423,(z-7.2)/2.929)
    return first,last,w


def tailcap_half(y,z):
    a,b,w=tailcap_stations(z)
    t=clamp((y-a)/(b-a))
    return w*spline([(.0,.083),(.297,1.178),(.558,1.036),(.716,.833),
                  (.826,.64),(.907,.403),(.971,.199),(1.,.051)],t)[0]


def tailcap(s,y,z,d=.0):
    return (s*(tailcap_half(y,z)+d),y,z)


def dorsal_ramp(z):
    # Two break points in the slim extension forward of the box spar.
    return spline([(9.22,43.177),(12.318,43.24),(12.339,44.907),(12.359,48.69),
            (12.386,49.01),(12.413,49.13),(13.411,51.94),
            (14.384,54.681),(14.479,54.894),(14.567,54.982),
            (14.78,55.194)],z,True)[0]


def dorsal_crown(y):
    return spline([(43.177,9.22),(43.24,12.318),(44.907,12.339),(48.69,12.359),
            (49.01,12.386),(49.13,12.413),(51.94,13.411),(54.681,14.384),
            (54.894,14.479),(54.982,14.567),(55.194,14.78),(56.,15.56)],y,True)[0]


def dorsal(s,y,z,d=.0):
    cap=dorsal_crown(y)
    q=clamp((cap-z)/.417)
    w=(.135+.066*ease((y-46.)/6.376))*sqrt(1.-(1.-q)**2)
    return (s*(w+d),y,z)


def clear_deck_roof(g):
    # Trim the hidden roots of the two fin fairings at the crown of the hull
    # so neither extends down through the freight hold lining.
    pts,faces,cols,smoothing=g
    cutoff=[max(y-51.436,z-shell_shape(y)[2]+.114) for x,y,z in pts]
    results=sheet()
    table={}
    for face,col,smooth in zip(faces,cols,smoothing):
        contour=[]
        for i,j in enumerate(face):
            k=face[i-1]
            if (cutoff[j]<.0)!=(cutoff[k]<.0):
                key=(min(k,j),max(k,j))
                if key not in table:
                    a,b=key
                    t=cutoff[a]/(cutoff[a]-cutoff[b])
                    table[key]=len(results[0])
                    results[0].append(tuple(lerp(pts[a][i],pts[b][i],t) for i in range(3)))
                contour.append(table[key])
            if cutoff[j]>=.0:
                if j not in table:
                    table[j]=len(results[0])
                    results[0].append(pts[j])
                contour.append(table[j])
        if len(contour)>2:
            results[1].append(tuple(contour))
            results[2].append(col)
            results[3].append(smooth)
    return results


def fence_span(z):
    # Lower and upper radii of the two canted stabiliser end plates.
    return spline([(7.115,59.388,59.463,.0),(7.136,59.117,59.909,.55),
        (7.19,58.961,60.353,.959),(7.285,58.859,60.813,.994),
        (7.355,58.855,61.109,1.),(7.412,58.861,61.297,1.),
        (7.745,58.968,62.142,1.),(8.025,59.059,62.734,1.),
        (8.066,59.071,62.73,1.),(11.809,60.268,62.484,1.),
        (11.884,60.314,62.479,.956),(11.962,60.538,62.474,.867),
        (12.085,61.238,62.464,.777),(12.166,62.071,62.459,.575),
        (12.181,62.329,62.457,.47),(12.191,62.425,62.456,.19)],z)


def fence_sheet(s,y,z,face=1,d=.0):
    a,b,f=fence_span(z)
    u=clamp((y-a)/(b-a))
    w=.042+(.076-.016*(z-7.122))*foil_lens(u)
    x=9.712-.0775*(z-7.111)
    return (s*(x+face*(w*f+d)),y,z)


def hstab_plan(x):
    q=(x-1.945)/7.692
    first=lerp(54.149,58.985,q)
    last=lerp(59.973,62.687,q)
    hinge=lerp(58.241,61.437,q)
    z=lerp(6.791,8.036,q)
    return first,last,hinge,z


def hstab(s,x,y,f=1,d=.0):
    a,b,c,h=hstab_plan(x)
    q=clamp((y-a)/(b-a))
    w=lerp(.054,.043,(x-1.945)/7.692)*(b-a)*foil_lens(q)
    z=h+.04*(q-.5)+.006*sin(pi*q)
    return (x*s,y,z+f*(w+d))


def glove(y):
    # Broad, rounded lower shell joining the two centre spars and belly.
    # Stations give the width, centreline keel, chine, upper fairing, exponent.
    return spline([
        (16.58,.091,2.681,2.813,2.941,2.),
        (17.067,.628,2.566,2.746,3.112,2.),
        (17.825,1.598,2.464,2.863,3.319,2.15),
        (18.311,2.322,2.337,3.003,3.635,2.32),
        (19.056,2.937,2.191,3.175,3.986,2.586),
        (20.49,3.465,2.052,3.484,4.451,2.697),
        (22.553,3.844,1.989,3.601,4.793,2.736),
        (25.533,4.063,1.973,3.697,4.712,2.756),
        (27.688,4.131,1.964,3.746,4.532,2.766),
        (31.025,4.013,1.985,3.484,4.053,2.752),
        (32.361,3.861,2.031,3.331,3.848,2.713),
        (34.134,3.47,2.105,3.253,3.745,2.628),
        (35.812,2.928,2.223,3.054,3.563,2.584),
        (37.104,2.296,2.379,2.836,3.253,2.431),
        (37.814,1.695,2.462,2.756,3.135,2.253),
        (38.412,.918,2.539,2.676,2.947,2.131),
        (39.1,.072,2.659,2.739,2.892,2.)],y)


def glove_xyz(x,y,section,d=.0):
    w,base,h,top,e=section
    z=h-(h-base)*sqrt(max(.0,1.-(abs(x)/w)**e))
    return (x,y,z-d)


def underwing(x,y,d=.0):
    return glove_xyz(x,y,glove(y),d)


def root_edge(x,y,section,d=.0):
    w,base,h,top,e=section
    rise=.616*ease((y-17.057)/1.797)*(1.-ease((y-20.763)/3.05))
    rise+=.37*ease((y-27.8)/3.621)*(1.-ease((y-33.)/3.3))
    z=h+(top-h+rise)*sqrt(max(.0,1.-(abs(x)/w)**3.74))
    # The centre section of the upper skin runs below the cargo tracks.
    z-=max(0.,z-4.948)*(1.-ease((abs(x)-2.607)/.37))
    return (x,y,z+d)


def fairing_stroke(g,col,points,r=.006,d=.005):
    tube(g,col,[underwing(x,y,d) for x,y in points],r,6)


def wing_stations(x):
    # Leading and trailing stations; edge elevations; half-thickness; wash.
    return spline([
        (2.521,18.416,32.131,4.101,3.334,.786,.243),
        (3.154,18.873,32.228,4.249,3.432,.779,.239),
        (3.698,19.541,32.317,4.361,3.614,.771,.227),
        (4.331,20.285,32.373,4.456,3.844,.758,.208),
        (5.296,21.176,32.399,4.555,4.101,.725,.187),
        (7.399,22.927,32.43,4.738,4.384,.634,.15),
        (9.219,24.408,32.481,4.921,4.646,.541,.119),
        (9.891,24.863,32.622,4.984,4.738,.501,.104),
        (11.971,26.278,33.403,5.156,4.977,.433,.093),
        (14.091,27.683,34.228,5.298,5.112,.374,.089),
        (17.492,29.932,35.549,5.532,5.358,.302,.075),
        (20.036,31.614,36.534,5.754,5.577,.255,.066),
        (22.883,33.501,37.64,6.019,5.844,.203,.056),
        (26.004,35.581,38.838,6.303,6.146,.146,.039),
        (28.442,37.218,39.719,6.542,6.415,.117,.031),
        (28.876,37.535,39.842,6.601,6.463,.107,.024),
        (29.061,37.754,39.893,6.647,6.518,.093,.02)],x)


def xl_camber(section,u):
    a,b,f,r,h,k=section
    bump=5.424*u*(1.-u)*(.801-u*.711)
    return lerp(f,r,u)+k*bump


def xl_thickness(section,u):
    a,b,f,r,h,k=section
    # Rounded stagnation point with a rear-loaded crown and fine trailing land.
    q=u*(.793+.207*u)
    return h*foil_lens(q)+.006*u**4


def xl_foil(side,x,section,u,face,d=.0):
    a,b,f,r,h,k=section
    z=xl_camber(section,u)+face*(xl_thickness(section,u)+d)
    return (side*x,lerp(a,b,u),z)


def wing_point(side,x,u,face,d=.0):
    return xl_foil(side,x,wing_stations(x),u,face,d)


def slat_border(x):
    return spline([(2.521,.098),(4.183,.094),(8.782,.113),(9.769,.118),
              (13.399,.129),(17.865,.139),(21.305,.149),
              (24.587,.163),(28.61,.184),(29.061,.19)],x)[0]


def rear_hinge(x):
    return spline([(2.521,.701),(4.254,.708),(9.452,.719),
              (12.714,.731),(16.87,.75),(19.31,.755),
              (22.428,.752),(26.21,.757),(29.061,.778)],x)[0]


def spoiler_joint(x):
    return rear_hinge(x)-spline([(4.21,.119),(12.,.127),(16.84,.136),(19.305,.15)],x)[0]


def flap_tracks():
    # Forebody, centre hinge and back of the four canoe fairings.
    # Height is the reference ground clearance, slats and flaps stowed.
    return [(7.445,27.284,30.411,32.946,3.752,.249),
            (10.814,28.905,31.432,33.653,4.263,.245),
            (14.169,30.311,32.486,34.826,4.509,.253),
            (17.567,31.711,33.742,36.081,4.884,.232)]


def wing_loop(g,s,x0,x1,role,key,well=False):
    rows=[]
    n=4+int((x1-x0)*9)
    for x in interval(x0,x1,n):
        section=wing_stations(x)
        a,b,f,r,h,k=section
        seam=.009/(b-a)
        if role==0:
            values=interval_cos(.0,slat_border(x)-seam,29)
        elif role==1:
            values=interval_cos(slat_border(x)+seam,rear_hinge(x)-seam,51)
        else:
            values=interval_cos(rear_hinge(x)+seam,1.,35)
        if well:
            # The fixed underside ends on the perimeter of the main-gear
            # opening. Its upper wing skin remains continuous across the bay.
            if role==1:
                bottom=interval_cos(values[0],(28.518-a)/(b-a),44)
            else:
                bottom=interval_cos((30.817-a)/(b-a),values[-1],23)
            lower=[xl_foil(s,x,section,v,-1) for v in bottom]
            upper=[xl_foil(s,x,section,v,1) for v in values[::-1]]
            rows.append(lower+upper if role==2 else upper+lower)
            continue
        loop=[xl_foil(s,x,section,v,-1) for v in values]
        loop.extend([xl_foil(s,x,section,v,1) for v in values[::-1]])
        if not role:
            loop.pop()
        rows.append(loop)
    if well:
        skin(g,key,rows,False,s<0)
        return
    start=len(g[2])
    skin(g,key,rows,True,s<0,True)
    m=len(rows[0])
    for j in range(n):
        i=start+m*j
        if role==0:
            k=m//2
            for p in range(9):
                g[2][i+p]="u"
                g[2][i+m-1-p]="u"
            g[2][i+k]="D"
        elif role==1:
            g[2][i+m//2-1]=g[2][i+m-1]="G"
        else:
            g[2][i+m//2-1]="L"
            g[2][i+m-1]="D"


def pylon_wing(x,y):
    sec=wing_stations(x)
    t=clamp((y-sec[0])/(sec[1]-sec[0]))
    return xl_camber(sec,t)-xl_thickness(sec,t)


def trent_parts():
    return [o for o in scene.objects if o.get("part")=="trent_772b_60"]


def fit_pair(label,g,rotation=.0):
    source=None
    for body in trent_parts():
        if source is None:
            part=finish(body,label,g)
            source=part
        else:
            part=duplicate(body,source,ZERO)
        if rotation:
            animate(part,"fan",AY,rotation)


def trent_axis():
    return -.01127


def meridian(y,r,a):
    return (r*sin(a),y,r*cos(a))


def trent_cowl(y):
    # Fan doors, reverser shoulders and the smooth run into the common nozzle.
    return spline([
        (.0,1.313),(.009,1.342),(.037,1.372),(.087,1.397),
        (.188,1.423),(.295,1.441),(.515,1.473),(.872,1.505),
        (1.371,1.521),(1.891,1.525),(2.622,1.519),(3.073,1.506),
        (3.594,1.47),(4.317,1.407),(5.282,1.286),(5.963,1.183),
        (6.819,1.027),(7.31,.949),(7.32,.945)],y)[0]


def trent_outer(y,r,a):
    # Scarf along the inlet and a flattened gearcase under the fan.
    z=r*cos(a)
    ratio=1.+.00984*(1.-ease((y-2.994)/2.446))
    flatten=ease((y-.154)/.581)*(1.-ease((y-3.192)/1.431))
    k=max(.0,-z-1.153)
    ratio+=flatten*.022*max(.0,-cos(a))
    return (r*sin(a),y-.0793*z*(1.-ease((y-.132)/1.271)),z*ratio+flatten*.67*k*k)


def outer_casing(y,a,d=.0):
    return trent_outer(y,trent_cowl(y)+d,a)


def flow_skin(g,sections,n=90,exterior=False):
    rows=[]
    angles=circle(n)
    for j,(y,r,col) in enumerate(sections):
        if exterior:
            # Fade the scarf and gearbox fairing out on the two *internal*
            # runs. The fan casing between them is a circular bore.
            if j==0 or j==len(sections)-1:
                w=.0
            elif sections[j+1][0]<y:
                w=ease((sections[0][0]-y)/.853) if y<sections[0][0] else ease((y-sections[-1][0])/1.57)
            else:
                w=1.
            row=[]
            for a in angles:
                x,v,z=trent_outer(y,r,a)
                row.append((x,lerp(y,v,w),lerp(r*cos(a),z,w)))
            rows.append(row)
        else:
            rows.append([meridian(y,r,a) for a in angles])
    k=len(g[2])
    skin(g,sections[0][2],rows,True)
    for i,p in enumerate(sections[1:]):
        start=k+n*i
        g[2][start:start+n]=[p[2]]*n


def spool_y(r):
    return 1.409-.694*sqrt(max(.0,1.-(r/.369)**1.528))


def stator_cascade(g,col,start,end,r0,r1,sweep,camber,lean,thick,n):
    for a in circle(n):
        rows=[]
        for t in fracs(6):
            y0,y1=lerp(start[0],end[0],t),lerp(start[1],end[1],t)
            r=lerp(r0,r1,t)
            left=[]
            right=[]
            for u in interval_cos(.0,1.,7):
                y=lerp(y0,y1,u)
                angle=a+t*lean+u*sweep+camber*sin(pi*u)
                v=thick*(1.-.437*u)*sqrt(4.*u*(1.-u))/r
                left.append(meridian(y,r,angle+v))
                right.append(meridian(y,r,angle-v))
            rows.append(left+right[-2:0:-1])
        skin(g,col,rows,True,False,True)


def pivot_pin(g,center,length,r,axis=AX):
    a=norm(axis)
    c=Vector(center)
    h=length*.5
    cylinder(g,"n",c-a*h,c+a*h,r,18,r,.004)
    for s in (-1,1):
        p=c+a*h*s
        cylinder(g,"G",p,p+a*s*.006,.714*r,16)
        cylinder(g,"T",p+a*s*.006,p+a*s*.013,.56*r,6)
        cylinder(g,"M",p+a*s*.013,p+a*s*.017,.286*r,9)


def ram(g,a,b,r,finish="k",k=.653):
    p,q=Vector(a),Vector(b)
    cylinder(g,finish,p,p.lerp(q,k),r,16)
    cylinder(g,"H",p.lerp(q,k-.016),q,.718*r,16)
    cylinder(g,"L",p.lerp(q,k-.061),p.lerp(q,k+.006),1.061*r,18)
    cylinder(g,"T",p.lerp(q,k+.011),p.lerp(q,k+.044),.789*r,16)


def landing_lamp(g,p,r):
    # Parabolic reflector and stone guard on the steerable lower crosshead.
    lathe(g,"T",p,AY,[(-.076,.918*r),(-.064,r),(.0,r),
         (.033,.874*r),(.049,.447*r)],22,True)
    cylinder(g,"G",vec(p,AY,-.075),vec(p,AY,-.081),r*.872,28)
    cylinder(g,"M",vec(p,AY,-.081),vec(p,AY,-.086),r*.76,28)
    cylinder(g,"w",vec(p,AY,-.086),vec(p,AY,-.09),r*.631,26)
    bead(g,"w",vec(p,AY,-.091),(r*.489,.016,r*.489),18,8)


def nose_board(s,y,v,d=.0):
    y=8.102+.824*(y-8.102)
    z=1.091+.119*(y-7.397)+v
    x=.656-(y-7.474)*.0235+.061*(1.818-z)+d
    return (x*s,y,z)


def steering_axle():
    return .525*.961


def main_height():
    return .70*.961


def mlg_cover(s,y,z,d=.0):
    # A jog in the gear doors clears the outboard tyre on the front axle.
    x=5.77+.081*(z-2.3)+.025*(y-29.43)
    return (s*(x+d),y,z)


# Assembly: enamel

def enamel(root):
    # Name, neutral daylight swatch in sRGB, metalness, roughness and clearcoat.
    rows = [
        ("W", "Porcelain aircraft white", (243,244,243), .06,.32,.27),
        ("F", "Fairing • porcelain", (233,235,235), .07,.34,.25),
        ("A", "Lower hull • pearl grey", (195,204,219), .10,.35,.22),
        ("P", "Access panel • light ash", (213,220,226), .16,.32,.21),
        ("I", "Panel seal • cool white", (178,188,199), .12,.43,.10),
        ("B", "Airbus • Atlantic blue", (9,43,121), .075,.28,.29),
        ("Y", "Deck markings • saffron", (237,183,54), .08,.32,.21),
        ("o", "Airbus • upper sweep", (67,101,187), .11,.29,.24),
        ("p", "Airbus • lower sweep", (88,133,205), .10,.30,.19),
        ("c", "Airbus • ice", (177,205,241), .10,.31,.21),
        ("j", "Airbus • sky", (106,152,211), .09,.32,.21),
        ("d1", "Fin • azure", (50,78,159), .13,.31,.21),
        ("d2", "Fin • cornflower", (105,142,206), .11,.31,.21),
        ("d3", "Fin • pale blue", (160,189,229), .16,.32,.23),
        ("d4", "Fin • pearl", (212,226,237), .16,.31,.24),
        ("f", "Beluga • slate lettering", (163,176,194), .08,.33,.22),
        ("N", "Beluga • deep cobalt", (3,28,89), .07,.30,.28),
        ("U", "Beluga • Baltic", (9,29,56), .08,.29,.28),
        ("m", "Beluga • pupil", (8,12,24), .12,.27,.36),
        ("y", "Beluga • iris", (57,86,119), .15,.31,.27),
        ("V", "Window • laminated bronze glass", (17,32,53), .47,.13,.64),
        ("v", "Rear quarter-light", (52,87,113), .59,.15,.56),
        ("C", "Window • oblique reflection", (35,62,87), .53,.17,.52),
        ("n", "Intake • brushed aluminium", (202,205,208), .47,.39,.19),
        ("l", "Throat • satin white", (222,224,222), .22,.38,.15),
        ("t", "Fan • concave titanium", (73,71,67), .56,.47,.05),
        ("M", "Polished nickel alloy", (216,220,226), .82,.25,.14),
        ("L", "Satin aluminium", (182,187,194), .72,.36,.12),
        ("H", "Axle chrome", (215,221,226), .95,.18,.28),
        ("s", "Spinner • smoked steel", (95,89,87), .45,.49,.05),
        ("i", "Blade • edge", (117,114,109), .71,.38,.09),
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
        ("Z", "Frame • zinc chromate", (183,168,123), .27,.46,.03),
        ("a1", "Shell • anodised sand", (188,177,150), .37,.41,.06),
        ("a2", "Portal • buff primer", (137,128,108), .23,.46,.03),
        ("a3", "Liner • aluminium", (152,155,150), .47,.38,.04),
        ("a4", "Stringer • ochre", (139,118,83), .24,.49,.03),
        ("a5", "Closed cell gasket", (55,59,55), .06,.63,.04),
        ("a6", "Walkway • stud plate", (118,118,110), .31,.49,.05),
        ("a7", "Antiskid", (65,67,68), .21,.49,.04),
        ("b", "Cargo deck • deep blue", (34,65,95), .42,.38,.13),
        ("k", "Strut anti-corrosion paint", (169,176,176), .40,.39,.13),
        ("r", "Port navigation ruby", (247,36,20), .16,.19,.67, .45),
        ("g", "Starboard navigation jade", (0,187,122), .17,.21,.68,.54),
        ("w", "Quartz landing lamp", (255,244,202), .22,.16,.67,.63),
        ("a", "Amber lens", (255,133,31), .17,.23,.39,.28),
    ]
    for values in rows:
        register(*values)


# Assembly: pressurised_sections

def mask_strip(a):
    return spline([(.0,3.787,4.531),(.156,3.77,4.523),(.293,3.724,4.464),
                   (.509,3.605,4.382),(.788,3.541,4.357),(1.08,3.519,4.381),
                   (1.336,3.537,4.434),(pi*.5,3.621,4.582)],a)


def crew_shell(root):
    g=sheet()
    # The dark smile is colour-divided directly on the curved skin here.
    angles=interval(-pi*.5,pi*.5,254)
    rows=schedule([(LOW+.00015,4),(1.278,5),(1.315,9),(1.419,13),
              (1.8,21),(2.514,11),(2.814,16),(3.329,14),(3.635,0)])
    n=len(rows)-1
    panes=deck_screens()
    panels=[[] for i in range(n+46+20+1)]
    for a in angles:
        z0,z1=mask_strip(abs(a))
        levels=[z+(z0-3.635)*ease((z-3.076)/.559) for z in rows]
        levels.extend(interval(z0,z1,46)[1:])
        levels.extend(interval(z1,FLOOR-.013,20)[1:])
        for row,z in zip(panels,levels):
            row.append(fair_brow(chine_pt(z,a),panes))
    skin(g,"W",panels)
    for i in range(n*254,(n+46)*254):
        g[2][i]="U"
    fore_fan(g,"W",panels[0],(.0,3.571,LOW),True)
    finish(root,"crew_capsule",g)
    h=sheet()
    ulist=schedule([(-1.,47),(-.122,1),(-.117,14),(.117,1),(.122,47),(1.,0)])
    tlist=schedule([(.0,31),(.344,17),(.51,18),(.664,17),(.807,14),(1.,0)])
    body=[]
    for t in tlist:
        row=[]
        for u in ulist:
            x,y,z=chin_turn(u,t)
            row.append((x,y,z-.013*ease((abs(u)-.862)/.138)*(1.-ease(t/.074))))
        body.append(row)
    # Two genuine apertures. Side reveals are built from exactly these rims.
    def field(a,b,c,d):
        skin(h,"W",[row[c:d+1] for row in body[a:b+1]],False,True)
    for a,b in ((0,31),(48,66),(83,97)):
        field(a,b,0,110)
    for a,b,i in ((31,48,47),(66,83,48)):
        field(a,b,0,i)
        field(a,b,110-i,110)
    finish(root,"chin",h)

def freight_shell(root):
    g=sheet()
    def barrel_arc(t):
        z=FLOOR+(CROWN-FLOOR)*cos(t*pi*.5)
        x=barrel_half(z)*(1 if t>.0 else -1)
        return x,z
    rows=[]
    cross=[barrel_arc(t) for t in interval(-1.,1.,156)]
    for t in schedule([(.0,2),(.012,10),(.386,18),(1.,0)]):
        row=[]
        for x,z in cross:
            y=lerp(head_joint(z)+.013,AFT,t)
            row.append((x,y,z))
        rows.append(row)
    skin(g,"W",rows)
    for side in (1,-1):
        rim=[(side*RADIUS,y,FLOOR) for y in interval(JOIN,AFT,34)]
        skin(g,"W",[rim,[(x,y,z-.0133) for x,y,z in rim]],False,side>0)
    finish(root,"cargo_collar",g)
    h=sheet()
    arr=[]
    for y in schedule([(AFT,26),(36.,8),(39.3,10),(42.5,17),(46.12,16),
              (49.89,16),(53.781,12),(56.682,18),(59.123,9),(60.167,12),(61.118,0)]):
        form=shell_shape(y)
        low,seam,roof,r,w,t=form
        ringpts=[]
        for u in interval(-1.,1.,156)[:-1]:
            z=lerp(seam,roof,cos(u*pi*.5))
            x=hull_side_at(z,form)
            ringpts.append((x*(1 if u>.0 else -1),y,z))
        for u in interval(1.,-1.,100)[:-1]:
            ringpts.append((r*sin(u*pi*.5),y,lerp(seam,low,cos(u*pi*.5))))
        arr.append(ringpts)
    skin(h,"W",arr,True)
    finish(root,"fuselage",h)


def pressurised_sections(root):
    crew_shell(root)
    freight_shell(root)


# Assembly: main_deck_door

def main_deck_door(root):
    g=sheet()
    rays=interval(-pi*.5,pi*.5,156)
    levels=[FLOOR+(CROWN-FLOOR)*sin(pi*.5*v) for v in fracs(94)[:-1]]
    shell=[]
    for d,col in ((.0,"W"),(1.,"Z")):
        rows=[[door_pt(z,a,d) for a in rays] for z in levels]
        skin(g,col,rows,False,d>.5)
        tip=door_pt(CROWN,0.,d)
        fore_fan(g,col,rows[-1],tip,d>.5)
        shell.append(rows)
    for s in (1,-1):
        edges=[]
        for v in (0.,1.):
            edges.append([door_pt(z,s*pi*.5,v) for z in levels+[CROWN]])
        skin(g,"k",edges,False,s>0)
    skin(g,"k",[row[0] for row in shell],False,True)
    o=finish(root,"cargo_door",g,HINGE,HINGE)
    lift_pin(o,-60.)


# Assembly: face_markings

def instrument_light(window,index,side):
    g=sheet()
    panes=["V","C","v"]
    r=(.057,.201,.157)[index]
    edge=("K","W","U")[index]
    levels=[(1.145,1.123,-.062,"U"),(1.114,1.106,.009,edge),
            (1.09,1.089,.022,edge),(1.064,1.066,.024,edge),
            (1.031,1.033,.023,"D"),(1.004,1.005,.019,"K"),
            (.988,.986,.014,panes[index])]
    rows=[]
    for w,h,y,col in levels:
        pts=frame_samples(w,h,r,12,7)
        rows.append([glass_at(window,side,u+.5,v+.5,y) for u,v in pts])
    for f in interval(.96,.043,7):
        rows.append([glass_at(window,side,u*f+.5,v*f+.5,.014+.0037*(1.-f*f)) for u,v in pts])
    i=len(g[1])
    skin(g,panes[index],rows,True,side<0)
    g[2][i:i+len(pts)*len(levels)]=[row[3] for row in levels for j in pts]
    panel_center(g,panes[index],rows[-1],glass_at(window,side,.5,.5,.0177),side<0)
    for j,(u,v) in enumerate(frame_samples(1.068,1.065,r,8,1)):
        p=glass_at(window,side,u+.5,v+.5,.02)
        q=glass_at(window,side,u+.5,v+.5,.026)
        cylinder(g,"T" if index==1 else "K",p,q,.0036,7)
    return g


def cabin_wiper(g,front,s):
    p=glass_at(front,s,.808,-.081,.087)
    q=glass_at(front,s,.541,.121,.054)
    u=glass_at(front,s,.791,-.022,.068)
    cylinder(g,"G",glass_at(front,s,.808,-.081,-.067),p,.023,18,.018,.002)
    cylinder(g,"M",p,vec(p,AZ,.011),.011,12)
    moulding(g,"K",p,u,.024,.012,.003,AX)
    moulding(g,"G",u,q,.012,.015,.004,AZ)
    def blade_point(f,h):
        return glass_at(front,s,f,.037+f*.075,h)
    for a,b,h,r,col in ((.052,.962,.02,.007,"K"),(.076,.938,.032,.006,"G"),
                          (.212,.795,.047,.006,"K")):
        cylinder(g,col,blade_point(a,h),blade_point(b,h),r,10)
    for v in (.358,.707):
        base=blade_point(v,.048)
        cylinder(g,"G",base,q,.007,9)
        for d in (-.1,.1):
            cylinder(g,"T",base,blade_point(v+d,.028),.004,8)


def glazing(root):
    windows=deck_screens()
    wipers=sheet()
    for side in (1,-1):
        for i,window in enumerate(windows):
            finish(root,"windscreen",instrument_light(window,i,side))
        cabin_wiper(wipers,windows[0],side)
    finish(root,"wipers",wipers)

def smile(root):
    g=sheet()
    for side in (1,-1):
        def aft(t,f):
            z0,z1=spline([(.0,3.621,4.582),(.465,3.769,4.687),
                   (1.,3.977,4.823)],t)
            z=lerp(z0,z1,f)
            y=lerp(chine_band(z)[1]-.023,8.356,t)
            return hull_skin(side,y,z,.009)
        def tip(y,f):
            a,b=spline([(8.356,3.977,4.823),(8.81,4.188,4.937),
              (9.373,4.486,5.089),(9.948,4.794,5.269),
              (10.466,5.069,5.463),(10.766,5.18,5.514),
              (11.096,5.223,5.532),(11.436,5.198,5.516),
              (11.655,5.203,5.489),(11.773,5.249,5.436),
              (11.815,5.314,5.388),(11.822,5.343,5.361)],y)
            return hull_skin(side,y,lerp(a,b,f),.009)
        rows=[]
        for f in fracs(46):
            row=[aft(t,f) for t in fracs(25)]
            row[0]=vec(row[0],AX,-.01*side)
            row.extend([tip(y,f) for y in interval_cos(8.356,11.822,66)[1:]])
            rows.append(row)
        skin(g,"U",rows,False,side<0)
    finish(root,"smile",g)

def eyes(root):
    # Painted outlines follow the double curvature of the upper shell.
    g=sheet()
    def contour(col,d,arcs):
        path=[]
        for a,b,c,e in arcs:
            path.extend(bezier2(a,b,c,e,18)[:-1])
        for cell in cut_contours([path],.041):
            for side in (-1,1):
                patch(g,col,[hull_skin(side,y,z,d) for y,z in cell],side<0)
    contour("m",.008,[
        ((13.236,6.438),(13.381,6.733),(13.864,7.114),(14.321,7.106)),
        ((14.321,7.106),(14.817,7.096),(14.897,6.733),(15.217,6.557)),
        ((15.217,6.557),(15.351,6.487),(15.279,6.356),(15.18,6.351)),
        ((15.18,6.351),(14.97,6.115),(14.757,5.795),(14.229,5.809)),
        ((14.229,5.809),(13.633,5.811),(13.456,6.069),(13.317,6.293)),
        ((13.317,6.293),(13.239,6.295),(13.183,6.36),(13.236,6.438))])
    contour("U",.011,[
        ((13.669,6.716),(13.368,5.707),(15.012,5.639),(14.893,6.753)),
        ((14.893,6.753),(15.222,5.693),(13.116,5.527),(13.669,6.716))])
    contour("y",.014,[
        ((13.731,6.802),(13.581,5.979),(14.93,5.987),(14.817,6.845)),
        ((14.817,6.845),(15.193,5.788),(13.283,5.713),(13.731,6.802))])
    contour("f",.017,[
        ((13.764,6.347),(13.845,6.423),(14.079,6.27),(14.035,6.157)),
        ((14.035,6.157),(13.904,6.158),(13.779,6.197),(13.764,6.347))])
    contour("F",.012,[
        ((14.092,6.969),(14.269,7.081),(14.597,6.994),(14.699,6.874)),
        ((14.699,6.874),(14.783,6.495),(14.094,6.528),(14.092,6.969))])
    print_mesh(root,"eye_graphics",g)

def forehead(root):
    g=sheet()
    for col,d,paths in xl_identity():
        for cell in cut_contours(paths,.061):
            face=[]
            for x,z in cell:
                a=asin(x/barrel_half(z))
                face.append(vec(door_pt(z,a),AY,-d))
            patch(g,col,face)
    print_mesh(chart("cargo_door"),"xl_number",g,HINGE)


def face_markings(root):
    glazing(root)
    smile(root)
    eyes(root)
    forehead(root)


# Assembly: avionics

def avionics(root):
    g=sheet()
    ycap=1.166
    # Build the round radar cover to its vertical separation plane.
    a,b=LOW,2.81
    for j in range(18):
        c=(a+b)*.5
        if chine_band(c)[0]<ycap:
            b=c
        else:
            a=c
    lo=c
    a,b=2.81,3.81
    for j in range(18):
        c=(a+b)*.5
        if chine_band(c)[0]>ycap:
            b=c
        else:
            a=c
    hi=c
    levels=sorted(interval_cos(lo+.0006,hi-.0006,61)+[2.814])
    rows=[]
    for z in levels:
        f,ctr,w=chine_band(z)
        q=asin(clamp(chine_x(ycap,z)/w))
        rows.append([vec(chine_pt(z,a),AY,-.007) for a in interval(-q,q,68)])
    skin(g,"F",rows)
    fore_fan(g,"F",rows[0],(.0,ycap-.007,lo),True)
    fore_fan(g,"F",rows[-1],(.0,ycap-.007,hi))
    tube(g,"I",[row[-1] for row in rows]+[row[0] for row in rows[::-1]],.0054,7,True)
    for side in (1,-1):
        for az in (-32.,12.,58.):
            pts=[]
            a=radians(az)
            for t in interval(.17,.93,11):
                z=2.763+.921*t*sin(a)
                x=chine_x(ycap,z)*cos(a)*t
                q=asin(x/chine_band(z)[2])
                pts.append(vec(chine_pt(z,side*q),AY,-.008))
            tube(g,"I",pts,.0022,6)
        # Two angled angle-of-attack vanes and the lower projecting probe.
        for j,(y,z,d) in enumerate([(2.933,3.154,.099),(2.876,2.515,.095),(2.65,1.781,.056)]):
            n=section_sense(side,y,z)
            a=hull_skin(side,y,z)
            lathe(g,"L",a,n,[(-.021,d*.91),(.003,d),(.009,d*.89),(.013,.56*d)],30,True)
            ring(g,"T",vec(a,n,.009),n,d*.72,d*.034,28,5)
            cylinder(g,"E",a,vec(a,n,.047),d*.51,20,d*.29,.003)
            u,v,w=triad(n)
            for k in circle(6):
                p=Vector(a)+n*.011+d*.84*(u*cos(k)+w*sin(k))
                cylinder(g,"G",p-n*.003,p+n*.002,.0042,8)
            if j<2:
                p=Vector(a)+n*.033
                q=Vector(a)+n*.167+Vector((.0,.057 if j==0 else -.029,.028 if j==0 else -.043))
                moulding(g,"S",p,q,.049,.007,.0026,AZ)
                moulding(g,"n",p+Vector((.0,.021,.003)),q+Vector((.0,.021,.003)),.006,.005,.0018)
            else:
                p=vec(a,n,.107)
                cylinder(g,"G",a,p,.028,14,.014)
                cylinder(g,"S",vec(p,AY,-.154),vec(p,AY,.018),.01,18,.015,.002)
                cylinder(g,"K",vec(p,AY,-.155),vec(p,AY,-.152),.007,14)
                decal(g,"G",side,2.708,1.938,.092,.017)
        for y,z in ((4.374,3.401),(4.374,4.034)):
            for u in (-1,1):
                zz=1 if z>3.9 else -1
                col="O" if zz>0 else "J"
                decal(g,col,side,y+.17*u,z,.019,.065)
                decal(g,col,side,y+.151*u,z+.025*zz,.043,.014)
        # Maintenance marks and the outline below the sliding side glass.
        for j,z in enumerate((3.556,3.522,3.487)):
            decal(g,"J" if not j else "I",side,2.597,z,.251-.022*j,.011,.011)
        decal(g,"J",side,2.96,3.49,.38,.069,.012)
        for j in range(11):
            decal(g,"W",side,2.806+j*.029,3.49,.015,.031,.015)
        tube(g,"J",[hull_skin(side,2.696+t*.247,3.771-.253*t,.025) for t in fracs(12)],.01,7)
        decal(g,"J",side,5.143,2.263,.194,.096)
        decal(g,"W",side,5.143,2.263,.105,.019,.011)
        tube(g,"I",[hull_skin(side,5.168,lerp(1.414,2.208,t),.006) for t in fracs(24)],.005,6)
        for y in (5.158,5.294):
            pos=hull_skin(side,y,1.596)
            n=section_sense(side,y,1.596)
            cylinder(g,"T",vec(pos,n,-.01),vec(pos,n,.004),.021,12)
        side_bead(g,"I",side,11.16,4.612,.372,.269,.056,.008)
        side_bead(g,"I",side,12.147,4.612,.372,.269,.056,.008)
        for y in (13.929,14.45,14.963):
            p=hull_skin(side,y,2.918)
            n=section_sense(side,y,2.918)
            lathe(g,"T",p,n,[(-.016,.071),(.007,.076),(.011,.049)],20)
            cylinder(g,"K",p,vec(p,n,.013),.051,20)
        if side<0:
            decal(g,"J",side,10.461,6.244,.284,.172)
            decal(g,"W",side,10.461,6.244,.164,.021,.012)
        pos=hull_skin(side,15.623,6.963)
        n=section_sense(side,15.623,6.963)
        cylinder(g,"n",vec(pos,n,-.018),vec(pos,n,.013),.079,24,.055,.004)
        cylinder(g,"E",pos,vec(pos,n,.018),.049,24)
        aft=hull_skin(side,16.301,6.155)
        moulding(g,"F",vec(aft,n,-.08),vec(aft,n,.181),.42,.092,.024)
        moulding(g,"n",vec(aft,n,.126),vec(aft,n,.22),.501,.046,.017)
    finish(root,"probes",g)


# Assembly: forward_tunnel

def pressure_roof(root):
    g=sheet()
    rays=interval(-pi*.5,pi*.5,144)
    rim=[chine_pt(FLOOR-.013,a) for a in rays]
    inner=[(x*.991,y+.027*cos(a),z-.031) for (x,y,z),a in zip(rim,rays)]
    aft=[(x,JOIN+.05,z) for x,y,z in inner]
    skin(g,"k",[rim,inner])
    skin(g,"F",[inner,aft])
    tube(g,"a5",[(x*.996,y+.011*cos(a),z-.005) for (x,y,z),a in zip(rim,rays)],.006,7)
    tube(g,"I",inner,.0051,7)
    for s in (1,-1):
        for a in interval(.178,1.411,11):
            x,y,z=chine_pt(FLOOR-.013,s*a)
            cylinder(g,"n",(x*.981,y+.036,z-.035),(x*.981,y+.036,z-.027),.016,12)
        for y in (3.584,4.217,4.87,5.522):
            x=chine_x(y,FLOOR-.013)-.139
            moulding(g,"I",(s*.074,y,5.049),(s*x,y,5.049),.016,.005,.0016)
        for x in (.407,.922,1.429,1.936):
            y=chine_pt(FLOOR-.013,asin(x/RADIUS))[1]+.08
            moulding(g,"I",(s*x,y,5.049),(s*x,7.798,5.049),.013,.006,.002)
        for y in (4.236,5.217):
            moulding(g,"T",(s*.045,y,5.048),(s*.319,y,5.048),.181,.016,.005)
            for k in (.081,.285):
                cylinder(g,"M",(s*k,y,5.052),(s*k,y,5.059),.016,10)
    finish(root,"flight_deck_roof",g)

def cargo_lining(root):
    g=sheet()
    # Match all 156 crown segments of the outer freight collar.
    arc=interval(-1.,1.,156)
    rows=[]
    for u in fracs(10):
        rows.append([cove(lerp(arch_start(t),12.6,u),t) for t in arc])
    for y in schedule([(12.6,16),(37.,22),(45.,19),(51.34,0)])[1:]:
        rows.append([cove(y,t) for t in arc])
    skin(g,"a1",rows,False,True)
    patch(g,"a2",rows[-1],True)
    finish(root,"hold_lining",g)
    g=sheet()
    plate=[]
    for t in arc:
        z=lerp(FLOOR,CROWN,cos(t*pi*.5))
        plate.append((barrel_half(z)*(1 if t>.0 else -1),head_joint(z)+.013,z))
    # Fold the trim back to the liner. Keep the inner bead forward of
    # the lining and wind the return continuously through the bend.
    lip=[vec(cove(arch_start(t),t,.046),AY,-.025) for t in arc]
    skin(g,"a2",[plate,lip],False,True)
    skin(g,"n",[lip,rows[0]],False,True)
    tube(g,"a5",[(x*.995,y-.002,z-.021) for x,y,z in plate],.014,8)
    tube(g,"L",lip,.014,9)
    for t in interval(-.984,.984,84):
        y=arch_start(t)
        x,unused,z=cove(y,t,-.041)
        cylinder(g,"M",(x,y-.039,z),(x,y-.049,z),.018,9)
    finish(root,"hold_frame",g)


def forward_tunnel(root):
    pressure_roof(root)
    cargo_lining(root)


# Assembly: cargo_systems

def cargo_ribs(root):
    g=sheet()
    steps=interval(-1.,1.,62)
    for j in range(79):
        y=9.866+.522*j
        rows=[]
        for h,v in ((-.008,-.043),(.044,-.043),(.047,-.019),(.088,-.017),
                    (.091,.022),(.044,.021),(.044,.043),(-.008,.043)):
            rows.append([cove(max(y,arch_start(t)+.247*(12.91-y))+v,t,h) for t in steps])
        skin(g,"a2",rows,False,True,False,False)
    for t in interval(-.957,.957,34):
        row=schedule([(arch_start(t)+.102,5),(14.,16),(37.4,18),(45.1,14),(51.315,0)])
        pts=[cove(y,t,.014) for y in row]
        tube(g,"a4",pts,.0155,6)
    for side in (1,-1):
        for t in (.952,.864,.382):
            row=interval(arch_start(t)+.15,48.,50)
            tube(g,"a3",[cove(y,side*t,.118) for y in row],.026,8)
            for j in range(12):
                y=13.24+2.998*j
                p=cove(y,side*t,.116)
                cylinder(g,"T",vec(p,AY,-.047),vec(p,AY,.047),.039,12)
        for j in range(16):
            y=12.811+2.21*j
            for u in (.493,.789):
                p=cove(y,side*u,.106)
                q=cove(y,side*u,.149)
                n=(1.,.0,.0)
                moulding(g,"G",vec(p,AY,-.256),vec(p,AY,.256),.118,.103,.018,n)
                moulding(g,"w",vec(q,AY,-.224),vec(q,AY,.224),.076,.077,.014,n)
    finish(root,"hold_ribs",g)

def conveyor(root):
    g=sheet()
    rows=[]
    for y in schedule([(7.872,2),(8.739,24),(40.,17),(47.51,14),(51.347,0)]):
        w=cove(y,1.)[0]+.041
        rows.append([(-w,y,5.026),(w,y,5.026)])
    skin(g,"a6",rows)
    p=sheet()
    for s in (-1,1):
        for x in (.026,.665,1.277,2.321,2.559):
            y0=7.855 if x>2. else 5.781
            y1=49.011 if x<2. else 46.656
            moulding(p,"L",(s*x,y0,5.042),(s*x,y1,5.042),.023,.034,.004)
        moulding(p,"a7",(s*.345,7.86,5.041),(s*.345,50.423,5.041),.56,.034,.003)
        moulding(p,"Y",(s*.72,7.85,5.04),(s*.72,50.414,5.04),.042,.033,.004)
        for j in range(41):
            y=8.064+j
            x=2.54 if y<45. else 1.348
            moulding(p,"a5",(s*.045,y,5.051),(s*x,y,5.051),.014,.017,.002)
        for x in (1.496,1.987):
            y0=5.798
            y1=46.56
            moulding(g,"T",(s*x,y0,5.042),(s*x,y1,5.042),.328,.037,.014)
            for dx in (-.138,.138):
                moulding(g,"n",(s*x+dx,y0,5.067),(s*x+dx,y1,5.067),.043,.034,.006)
            for y in interval(5.943,46.439,151):
                lathe(g,"k",(s*x,y,5.043),AX,[(-.126,.032),(-.107,.048),(.107,.048),(.126,.032)],16,True)
        for x in (1.326,1.696,2.169):
            moulding(p,"L",(s*x,5.811,5.047),(s*x,46.558,5.047),.058,.084,.01)
        for j in range(36):
            y=9.456+j*1.06
            x=2.431*s
            moulding(g,"a7",(x,y-.159,5.081),(x,y+.159,5.081),.183,.102,.022)
            for v in (-.115,.115):
                cylinder(g,"n",(x-.086,y+v,5.093),(x+.086,y+v,5.093),.061,12)
            moulding(g,"Y" if j%3 else "O",(x,y-.093,5.134),(x,y+.093,5.134),.104,.071,.013)
            for k in (-1,1):
                cylinder(g,"T",(x+k*.052,y,5.084),(x+k*.052,y,5.155),.024,10,.017)
        for y in interval(8.66,45.92,16):
            x=s*.932
            cylinder(g,"T",(x,y,5.027),(x,y,5.042),.102,16)
            ring(g,"n",(x,y,5.047),AZ,.079,.012,16,5)
            moulding(g,"Y",(x-.057,y,5.044),(x+.057,y,5.044),.029,.025,.008)
        for x in (.461,1.072):
            moulding(p,"T",(s*x,5.806,5.066),(s*x,7.707,5.066),.097,.038,.009)
        moulding(p,"J",(s*.142,5.814,5.068),(s*2.214,5.814,5.068),.028,.038,.005)
    finish(root,"cargo_track",g)
    finish(root,"cargo_floor",p)


def cargo_systems(root):
    cargo_ribs(root)
    conveyor(root)


# Assembly: visor_ribs

def crown_lintel(t,h,dy):
    # Curve of the innermost door doubler just forward of the closing plane.
    z=lerp(FLOOR+.218,CROWN,cos(t))
    x=barrel_half(z)*(1 if t>=0 else -1)
    clearance=ease((abs(t)-.813)/.145)*ease((1.463-abs(t))/.124)
    a=x*(.959+.006*clearance-h*abs(sin(t))*(.288-.235*clearance))
    b=z-(.142+h)*cos(t)
    return (a,head_joint(b)-.047-dy,b)


def lightened_header(g):
    # Each bay has a metal return around the lightening hole, on both skins.
    angles=[.0,.047,.097,.148,.198,.249,.3,.346,.389,.432,.475,
            .517,.556,.594,.631,.67,.709,.747,.783,.82,.86,.9,.94,.98,
            1.02,1.06,1.10,1.14,1.18,1.22,1.26,1.3,1.34,1.38,1.42,1.46,1.5,1.54,1.569]
    radii=circle(24)
    for side in (-1,1):
        for j,stop in enumerate(angles[1:]):
            start=angles[j]
            t=(start+stop)*.5*side
            dt=.5*(stop-start)
            length=(Vector(crown_lintel(start,.11,.0))-Vector(crown_lintel(stop,.11,.0))).length
            hole=min(.069,.293*length)
            rows=[]
            for inner,d in ((True,.0),(False,.0),(False,.028),(True,.028),(True,.0)):
                path=[]
                for u in radii:
                    a,b=cos(u),sin(u)
                    r=1./max(abs(a),abs(b))
                    at=t+dt*a*(hole*2./length if inner else r)
                    h=.118+b*(hole if inner else .118*r)
                    path.append(crown_lintel(at,h,d))
                rows.append(path)
            mark=len(g[2])
            skin(g,"a2",rows,True,True,False,False)
            for i in range(len(radii)):
                g[2][mark+3*len(radii)+i]="a5"
    for h in (.018,.229):
        tube(g,"n",[crown_lintel(t,h,.019) for t in interval(-1.569,1.569,256)],.016,9)


def visor_ribs(root):
    g=sheet()
    # Lower doubler and two channels framing the passenger-side cutouts.
    rays=interval(-pi*.5,pi*.5,98)
    for j in range(14):
        z=FLOOR+.208+j*.577
        h=.137 if j in (0,11) else .088
        rows=[]
        for d,dz in ((.0,-.045),(h*.3,-.045),(h*.3,-.013),
                     (h,-.013),(h,.037),(.0,.038)):
            rows.append([hatch_purlin(z+dz,a,d) for a in rays])
        skin(g,"a2",rows,False,False,False,False)
    for a in interval(-1.471,1.471,24):
        tube(g,"a4",[hatch_purlin(z,a,.021) for z in interval(FLOOR+.142,12.946,59)],.019,8)
    for s in (1,-1):
        for angle in (1.471,1.536):
            path=[hatch_purlin(z,s*angle,.043) for z in interval(5.114,12.672,84)]
            tube(g,"a1",path,.038,10)
        for j in range(17):
            z=5.353+.401*j
            a=s*1.504
            u=hatch_purlin(z,a,.046)
            v=hatch_purlin(z,a,.078)
            cylinder(g,"a4",u,v,.078,14,.068)
            cylinder(g,"a5",u,vec(v,AX,-.011*s),.055,14)
        for j in range(14):
            a=s*(.05+j*.111)
            u=hatch_purlin(FLOOR+.183,a,.079)
            v=hatch_purlin(FLOOR+.183,a,.146)
            cylinder(g,"a5",u,v,.051,15)
        for j in range(7):
            a=s*(.083+j*.236)
            p=door_pt(FLOOR+.06,a,.9)
            cylinder(g,"k",p,vec(p,AZ,.092),.046,14,.038)
            cylinder(g,"M",vec(p,AZ,.021),vec(p,AZ,.097),.021,14)
            u=door_pt(FLOOR+1.1+j*.752,s*1.531,.52)
            moulding(g,"G",vec(u,AZ,-.077),vec(u,AZ,.077),.113,.066,.013,AY)
    tube(g,"a5",[door_pt(FLOOR,a,.371) for a in rays],.013,7)
    for s in (1,-1):
        tube(g,"a5",[door_pt(z,s*pi*.5,.304) for z in interval(FLOOR+.042,12.899,101)],.0096,7)
    lightened_header(g)
    finish(chart("cargo_door"),"door_ribs",g,pivot=HINGE)


# Assembly: door_actuation

def xl_bearing(g,center,rad=.103,b=.045):
    profile=[(-b,rad-.007),(-b+.007,rad),(b-.007,rad),(b,rad-.007),(b,.05),
              (b-.003,.046),(-b+.003,.046),(-b,.05),(-b,rad-.007)]
    lathe(g,"k",center,AX,profile,34)
    for sign in (-1,1):
        ring(g,"T",vec(center,AX,sign*b),AX,.064,.0056,26,6)


def xl_shaft(g,center,s,run):
    a,b=vec(center,AX,-.084*s),vec(center,AX,run*s)
    cylinder(g,"M",a,b,.04,24,.04,.004)
    cylinder(g,"S",a,vec(a,AX,.019*s),.071,24,.069,.002)
    cylinder(g,"n",vec(a,AX,-.007*s),a,.033,8)


def arm_rotate(point,pivot,t):
    offset=Vector(point)-Vector(pivot)
    return Vector((point[0],pivot[1]+cos(t)*offset.y-sin(t)*offset.z,
                    pivot[2]+sin(t)*offset.y+cos(t)*offset.z))


def arm_angle(a,b):
    # Signed angular displacement confined to the fuselage longitudinal plane.
    return atan2(a.y*b.z-a.z*b.y,a.y*b.y+a.z*b.z)


def arm_solution():
    # Each side has a cranked two-piece lifting beam and a separate ram.
    # The dimensions here are silhouette estimates from cargo loading photos.
    a=Vector((.0,10.791,10.531))
    b=Vector((.0,9.78,9.547))
    c=Vector((.0,8.142,11.476))
    p=Vector((.0,9.51,10.76))
    q=Vector((.0,7.552,12.144))
    opened=arm_rotate(b,HINGE,-pi/3)
    low=(c-a).length
    high=(opened-c).length
    rows=[]
    for i in range(145):
        f=i/144.
        rate=f*f*(3.-2.*f)
        top=arm_rotate(b,HINGE,-rate*pi/3)
        distance=(top-a).length
        along=(distance*distance+low*low-high*high)/(2.*distance)
        offset=sqrt(max(.0,low*low-along*along))
        v=(top-a)/distance
        joint=a+v*along+Vector((.0,-v.z,v.y))*offset
        # A two-circle intersection fixes the knee. Keep both cranks rigid.
        lower=arm_angle(c-a,joint-a)
        upper=arm_angle(opened-c,top-joint)
        eye=arm_rotate(q,c,upper)+joint-c
        bend=arm_rotate(p,a,lower)
        if i==0:
            start=(a,b,joint,bend,eye)
            refs=(lower,upper,eye-a)
        l=lower-refs[0]
        h=upper-refs[1]-l
        w=arm_angle(refs[2],eye-a)
        d=(eye-a).length-refs[2].length
        rows.append([.4+.495*f,rate,l,h,w,d])
    # Identical time knots keep all links synchronized in the viewer.
    timing=[]
    for column in range(1,6):
        keyframes=[.0,.0]
        for row in rows:
            keyframes.extend([row[0],clamp(row[column]/rows[-1][column])])
        keyframes.extend([1.,1.])
        timing.append(keyframes)
    return start,timing,rows[-1]


def lift_web(g,a,u,b,h0,h1,h2):
    # A forged box link with two flanges and a radiused elbow.
    start=a+(u-a).normalized()*.071
    end=b+(u-b).normalized()*.071
    l=start.lerp(u,.742)
    r=end.lerp(u,.742)
    path=[start.lerp(l,t) for t in fracs(8)[:-1]]
    path.extend([l.lerp(u,t).lerp(u.lerp(r,t),t) for t in fracs(13)])
    path.extend([r.lerp(end,t) for t in fracs(8)[1:]])
    cross=[]
    flank=[]
    for i,pos in enumerate(path):
        tangent=(path[min(len(path)-1,i+1)]-path[max(0,i-1)]).normalized()
        across=Vector(AX)
        up=across.cross(tangent)
        f=i/(len(path)-1)
        h=spline([(.0,h0),(.22,h1*.934),(.48,h1),(.77,h1*.967),(1.,h2)],f)[0]
        cross.append([pos+across*x+up*y for x,y in reversed(roundrect(.073,h,.011,4))])
        flank.append((pos,up,h))
    skin(g,"k",cross,True,False,True)
    for side in (-1,1):
        rib=[]
        for pos,up,h in flank:
            p=pos+up*(h*.422*side)
            rib.append([p+Vector(AX)*x+up*y for x,y in reversed(roundrect(.092,.019,.004,3))])
        skin(g,"n",rib,True,False,True)
        for i in (3,8,13,16,21,26):
            pos,up,h=flank[i]
            for edge in (-1,1):
                p=pos+up*(h*.277*edge)
                cylinder(g,"M",vec(p,AX,.035*side),vec(p,AX,.04*side),.011,12)


def crank_block(g,center,s,w):
    # Fork on the coaming, pivot pin, six retaining screws and outer doubler.
    start=vec(center,AX,.105*s)
    tip=vec(center,AX,s*w)
    cylinder(g,"k",start,tip,.119,24,.13,.008)
    cylinder(g,"L",start,vec(start,AX,s*.026),.103,28,.129,.002)
    for t in circle(6):
        pin=Vector(start)+Vector((.0,.09*cos(t),.09*sin(t)))
        cylinder(g,"M",pin,vec(pin,AX,-.007*s),.013,6)
    for z in (-.116,.116):
        p=vec(start,AZ,z*.562)
        q=vec(tip,AZ,z)
        moulding(g,"S",vec(p,AX,.023*s),q,.117,.064,.011,AZ)
    moulding(g,"k",vec(tip,AZ,-.162),vec(tip,AZ,.162),.108,.169,.017,AY)


def ram_tube(g,p,tip):
    # Leave the bore open so the polished piston can run inside it.
    d=tip-p
    u=d.normalized()
    cylinder(g,"T",p+u*.081,p+u*.183,.052,18,.049,.005)
    path=[(.152,.041),(.198,.055),(1.872,.055),(1.921,.05),(1.946,.043),
              (1.95,.031),(1.946,.029),(.19,.029),(.152,.041)]
    lathe(g,"G",p,u,path,26)
    for offset in (.212,.29,.993,1.786,1.861):
        ring(g,"T",p+u*offset,u,.056,.0065,24,6)
    ring(g,"M",p+u*1.944,u,.038,.005,26,7)
    tube(g,"D",[p+u*k+Vector(AX)*d for k,d in
         ((.204,.046),(.228,.059),(.356,.065),(1.656,.065),(1.741,.05))],.006,7)


def door_actuation(root):
    door=chart("cargo_door")
    (pivot,upper,knee,turn,eye),timing,throws=arm_solution()
    door["sequence"]=timing[0]
    g=sheet()
    h=sheet()
    for sign in (1,-1):
        l=3.652*sign
        u=3.848*sign
        r=3.536*sign
        a=Vector(vec(pivot,AX,l))
        b=Vector(vec(upper,AX,u))
        c=Vector(vec(knee,AX,3.797*sign))
        d=Vector(vec(knee,AX,3.93*sign))
        p=Vector(vec(turn,AX,3.859*sign))
        q=Vector(vec(eye,AX,3.972*sign))
        start=Vector(vec(pivot,AX,r))
        stop=Vector(vec(eye,AX,r))
        xl_shaft(g,start,sign,.271)
        crank_block(g,a,sign,.271)
        xl_shaft(h,b,sign,.286)
        crank_block(h,b,sign,.269)
        first=sheet()
        xl_bearing(first,a,.119)
        lift_web(first,a,p,c,.183,.223,.184)
        xl_bearing(first,c,.109)
        cylinder(first,"M",vec(c,AX,-.061*sign),vec(d,AX,.065*sign),.04,26)
        cylinder(first,"T",vec(c,AX,-.069*sign),vec(c,AX,-.049*sign),.061,8)
        arm=finish(root,"door_arm",first,a,a)
        animate(arm,"hatch",AX,throws[2]*180./pi)
        arm["sequence"]=timing[1]
        last=sheet()
        xl_bearing(last,d,.108)
        xl_bearing(last,b,.107)
        lift_web(last,d,q,b,.163,.211,.19)
        cylinder(last,"M",vec(stop,AX,-.064*sign),q,.04,24)
        cylinder(last,"T",vec(stop,AX,-.071*sign),vec(stop,AX,-.053*sign),.06,8)
        cylinder(last,"k",vec(q,AX,-.052*sign),vec(q,AX,.052*sign),.124,32,.124,.009)
        cap=vec(q,AX,.052*sign)
        cylinder(last,"L",cap,vec(q,AX,.061*sign),.082,26,.081,.003)
        cylinder(last,"T",vec(q,AX,.061*sign),vec(q,AX,.066*sign),.044,8)
        for angle in circle(6):
            pt=Vector(cap)+Vector((.0,.096*sin(angle),.096*cos(angle)))
            cylinder(last,"M",pt,vec(pt,AX,sign*.007),.009,6)
        link=finish(arm,"door_link",last,d-a,d)
        animate(link,"hatch",AX,throws[3]*180./pi)
        link["sequence"]=timing[2]
        barrel=sheet()
        xl_bearing(barrel,start,.097)
        ram_tube(barrel,start,stop)
        block=finish(root,"door_ram",barrel,start,start)
        animate(block,"hatch",AX,throws[4]*180./pi)
        block["sequence"]=timing[3]
        rod=sheet()
        xl_bearing(rod,stop,.082,.037)
        direction=(stop-start).normalized()
        cylinder(rod,"M",stop-direction*1.858,stop-direction*.062,.024,22)
        cylinder(rod,"T",stop-direction*.14,stop-direction*.06,.033,17,.047,.008)
        piston=finish(block,"door_piston",rod,stop-start,stop)
        animate(piston,"hatch",AX,.0,direction*throws[5])
        piston["sequence"]=timing[4]
        # Two trunnions outside the central crown.
        x=sign*1.089
        center=(x,HINGE[1],HINGE[2])
        xl_shaft(g,center,sign,.183)
        xl_bearing(h,center,.068,.04)
        block=vec(center,AX,.132*sign)
        for delta,col in ((.0,"k"),(.021,"n")):
            p=vec(block,AX,delta*sign)
            moulding(g,col,vec(p,AZ,.026),vec(p,AZ,-.228),.064,.138,.018,AY)
        moulding(h,"n",vec(center,AY,-.062),vec(center,AY,-.281),.071,.067,.012,AZ)
        p=vec(center,AY,-.246)
        moulding(h,"k",p,vec(p,AZ,-.236),.066,.107,.013,AY)
    finish(door,"door_anchors",h,pivot=HINGE)
    finish(root,"door_pedestals",g)


# Assembly: entry_frame

def entry_frame(root):
    g=sheet()
    rim=access_hole(True)
    w1=[vec(p,AZ,.119) for p in rim]
    w2=[(x,y,4.481) for x,y,z in rim]
    skin(g,"a5",[rim,w1],True,True,False,False)
    skin(g,"a3",[w1,w2],True,True,False,False)
    patch(g,"D",w2,True)
    tube(g,"G",[(x*1.012,y,z) for x,y,z in w1],.008,8,True)
    for x in (-.455,.455):
        cylinder(g,"k",(x,11.014,4.254),(x,12.184,4.254),.039,14)
        cylinder(g,"k",(x,11.043,2.947),(x,11.043,4.393),.033,14)
        for z in (3.103,3.541,3.982):
            moulding(g,"S",(x,10.981,z),(x,12.23,z),.061,.051,.017)
    for y in (11.049,11.932):
        moulding(g,"w",(-.278,y,4.473),(.278,y,4.473),.074,.041,.015)
    for x in (-.416,.416):
        moulding(g,"n",(x,10.73,2.41),(x,10.786,2.309),.051,.04,.009)
    for side in (-1,1):
        pin=Vector(stair_base(.0,.0,-.03))
        cylinder(g,"M",vec(pin,AX,.237*side),vec(pin,AX,.429*side),.014,18)
        for u in (.246,.413):
            center=vec(pin,AX,side*u)
            cylinder(g,"L",vec(center,AX,-.014),vec(center,AX,.014),.028,18)
            moulding(g,"T",center,(side*u,10.761,2.291),.024,.039,.005,AY)
    finish(root,"crew_bay",g)
    g=sheet()
    for side in (1,-1):
        y0,z0=10.411,2.879
        decal(g,"J",side,y0,z0,.269,.107,.011)
        for face in inscription("EXIT",.219,.071,space=.19,step=.025):
            patch(g,"W",[hull_skin(side,y0+side*p,z0+v,.014) for p,v in face])
        for axis in (0,1):
            arrow=[(.18,-.019),(.523,-.019),(.523,-.036),(.599,.0),
                   (.523,.036),(.523,.019),(.18,.019)]
            for face in cut_contours([arrow],.03):
                if axis:
                    poly=[hull_skin(side,y0+v,z0-u*.617,.015) for u,v in face]
                else:
                    poly=[hull_skin(side,y0-u,z0+v,.013) for u,v in face]
                patch(g,"J",poly,(axis==0)==(side>0))
    print_mesh(root,"exit_marks",g)


# Assembly: access_ladder

def step_beam(g,x):
    # Lightened web with four rounded triangular apertures between treads.
    cells=[[(.178,.078),(1.288,.078),(1.288,.162),(.178,.162)]]
    for i in range(4):
        u=.224+i*.263
        v=u+.209
        cell=[(u,.089),(u+.021,.151),(v,.089)]
        cells.append([tuple(p[:2]) for p in rounded_loop([(a,b,.0) for a,b in cell],.019,5)])
    for cell in cells:
        rings=[[stair_base(x+dx,y,z) for y,z in cell] for dx in (-.009,.009)]
        skin(g,"L",rings,True,False,False,False)
    for cell in cut_contours(cells,.38):
        for dx in (-.009,.009):
            patch(g,"k",[stair_base(x+dx,y,z) for y,z in cell],dx<0)


def access_ladder(root):
    g=sheet()
    up=(.0,-sin(radians(65.5)),cos(radians(65.5)))
    edge=frame_samples(1.034,1.416,.091,18,7)
    panel=[]
    for delta,z in ((.982,-.012),(.998,-.009),(1.,-.004),(1.,.023),(.982,.032)):
        panel.append([stair_base(u*delta,.754+v*delta,z+.136*u*u) for u,v in edge])
    skin(g,"F",panel,True)
    for k,rev in ((0,True),(-1,False)):
        contour=[panel[k]]
        for rate in interval(.936,.037,17):
            contour.append([stair_base(x*rate,.754+v*rate,(-.012 if k==0 else .032)+.136*(x*rate)**2) for x,v in edge])
        skin(g,"W",contour,True,rev)
        panel_center(g,"W",contour[-1],stair_base(.0,.754,-.012 if k==0 else .032),rev)
    rect=[stair_base(x,.746+v,-.0165+.136*x*x) for x,v in roundrect(.256,.217,.018,5)]
    patch(g,"J",rect,True)
    # Starboard ramp placard visible looking back up the lowered panel.
    alert=[("CAUTION",.113),("CHECK",.089),("WIND CONDITIONS",.218),
           ("BEFORE",.109),("OPENING DOOR",.191)]
    for i,(word,w) in enumerate(alert):
        for face in inscription(word,w,.019,space=.159,step=.012):
            patch(g,"W",[stair_base(u,.669+.039*i-v,-.0195+.136*u*u) for u,v in face])
    moulding(g,"W",stair_base(-.061,.684,-.019),stair_base(.061,.684,-.019),.002,.0015,.0003)
    for x,v in edge[2::3]:
        cylinder(g,"I",stair_base(x*.951,.754+v*.963,-.013+.134*x*x),
                 stair_base(x*.951,.754+v*.963,-.016+.134*x*x),.005,7)
    for side in (1,-1):
        x=.449*side
        moulding(g,"k",stair_base(x,.077,.182),stair_base(x,1.379,.182),.061,.229,.007)
        for y in (.094,.721,1.341):
            moulding(g,"n",stair_base(x,y,.049),stair_base(x,y,.292),.044,.05,.008,AY)
            cylinder(g,"S",stair_base(x,y,.104),stair_base(x+.051*side,y,.104),.016,10)
        for d in (.127,.276):
            moulding(g,"L",stair_base(x,.131,d),stair_base(x,1.361,d),.078,.018,.007)
        cylinder(g,"M",stair_base(x,.826,.28),stair_base(x,.277,.469),.027,14,.034,.004)
        cylinder(g,"T",stair_base(x,.369,.438),stair_base(x,.134,.42),.016,14)
        cylinder(g,"S",stair_base(x,.331,.386),stair_base(x,1.08,.299),.014,12)
    for y in (.199,.496,.793,1.09,1.369):
        moulding(g,"k",stair_base(-.456,y,.251),stair_base(.456,y,.251),.099,.028,.008,up)
        for d in (-.023,.023):
            moulding(g,"a7",stair_base(-.421,y+d-.014,.265+d),stair_base(.421,y+d-.014,.265+d),.008,.006,.002,up)
    pin=Vector(stair_base(.0,.0,-.03))
    for side in (-1,1):
        center=vec(pin,AX,.331*side)
        lathe(g,"n",center,AX,[(-.048,.032),(-.044,.036),(.044,.036),(.048,.032),
                  (.048,.018),(-.048,.018),(-.048,.032)],24)
        near=vec(vec(center,AY,.026),AZ,.012)
        moulding(g,"n",near,stair_base(.331*side,.078,.019),.056,.016,.005,AY)
    hatch=finish(root,"access_hatch",g,pin,pin)
    animate(hatch,"lift",AX,-65.5)
    hatch["sequence"]=[.0,.0,.192,1.,1.,1.]
    h=sheet()
    for side in (1,-1):
        x=side*.362
        step_beam(h,x)
        for z in (.074,.166):
            moulding(h,"L",stair_base(x,.177,z),stair_base(x,1.288,z),.044,.017,.007)
        for y in (.2,1.201):
            cylinder(h,"M",stair_base(x-.015,y,.113),stair_base(x+.015,y,.113),.021,12)
    for v in (.208,.471,.734,.997,1.26):
        moulding(h,"k",stair_base(-.368,v,.113),stair_base(.368,v,.113),.094,.026,.006,up)
        moulding(h,"G",stair_base(-.329,v-.013,.127),stair_base(.329,v-.013,.127),.026,.006,.002,up)
    for j in range(5):
        u=-.35+.14*j
        pierced_web(h,"n",stair_base(u,1.157,.122),stair_base(u+.14,1.157,.122),AY,.017,.116,.034)
    slide=finish(hatch,"telescopic_ladder",h,pivot=pin)
    stroke=Vector(stair_base(.0,1.175,.0))-Vector(stair_base(.0,.0,.0))
    animate(slide,"lift",AX,.0,stroke)
    slide["sequence"]=[.0,.0,.194,.0,.356,1.,1.,1.]

    # The narrow starboard handrail swings out as the steps slide down.
    # Two equal arms keep the rail parallel to the longerons at all times.
    rail=sheet()
    delta=-.183
    run=.462
    z0=.199
    rail_x=-.519
    rail_z=z0+run
    ca=stair_base(rail_x,.171,rail_z)
    cb=stair_base(rail_x,1.305,rail_z)
    along=(Vector(cb)-Vector(ca)).normalized()
    lathe(rail,"n",ca,along,[(.0,.01),(.0,.012),(.003,.013),(1.13,.013),
         (1.134,.01),(1.134,.003),(1.043,.003),(1.043,.009),(.0,.009),(.0,.01)],18)
    lathe(rail,"G",ca,along,[(-.004,.009),(-.004,.014),(.014,.014),(.014,.009),(-.004,.009)],16)
    joints=[.916,1.264]
    first=None
    phases=[.0,.0,.192,.0,.322,1.,1.,1.]
    for index,station in enumerate(joints):
        frame=sheet()
        arm=sheet()
        p=Vector(stair_base(-.481,station,z0))
        q=Vector(stair_base(-.481,station+delta,rail_z))
        axp=Vector(vec(p,AX,-.016))
        axq=Vector(vec(q,AX,-.016))
        cylinder(frame,"M",vec(p,AX,-.031),vec(p,AX,.027),.009,14)
        cylinder(frame,"T",vec(p,AX,-.039),vec(p,AX,-.031),.016,6)
        cylinder(frame,"n",vec(p,AX,-.006),vec(p,AX,.034),.035,18)
        finish(hatch,"rail_feet",frame,pivot=pin)
        for point in (axp,axq):
            lathe(arm,"k",point,AX,[(-.005,.021),(-.004,.023),(.004,.023),(.005,.021),
                  (.005,.012),(-.005,.012),(-.005,.021)],18)
        axis=(q-p).normalized()
        start=axp+axis*.021
        end=axq-axis*.021
        cylinder(arm,"T",start,end,.006,12)
        moulding(arm,"L",start,start.lerp(end,.575),.012,.026,.003,axis.cross(Vector(AX)))
        cylinder(arm,"n",start.lerp(end,.411),end,.006,14,.006,.001)
        node=finish(hatch,"rail_support",arm,p-pin,p)
        animate(node,"lift",AX,-30.5)
        node["sequence"]=phases
        if first is None:
            first=node
            origin=p
            elbow=q
        cylinder(rail,"M",vec(q,AX,-.045),q,.008,14)
        cylinder(rail,"T",q,vec(q,AX,.006),.012,6)
        cylinder(rail,"G",stair_base(rail_x,station+delta-.037,rail_z),
                stair_base(rail_x,station+delta+.037,rail_z),.0145,16,.0145,.003)
    handle=finish(first,"stair_rail",rail,elbow-origin,elbow)
    animate(handle,"lift",AX,30.5)
    handle["sequence"]=phases
    tube_tip=sheet()
    p=vec(ca,along,-.012)
    cylinder(tube_tip,"n",p,vec(ca,along,.356),.007,18,.007,.002)
    cylinder(tube_tip,"T",p,vec(p,along,.004),.008,13)
    inner=finish(handle,"rail_extension",tube_tip,pivot=elbow)
    animate(inner,"lift",AX,.0,along*(-.291))
    inner["sequence"]=[.0,.0,.232,.0,.387,1.,1.,1.]


# Assembly: dorsal_wrap

def dorsal_wrap(root):
    g=sheet()
    for side in (-1,1):
        def fill_band(d,samples):
            rows=[]
            for j,pt in enumerate(samples[:-1]):
                a,b=pt[0],samples[j+1][0]
                for z in interval(a,b,int(3+(b-a)*8))[:-1]:
                    y1,y2=spline(samples,z)
                    rows.append((z,y1,y2))
            rows.append(samples[-1])
            out=[]
            for z,y1,y2 in rows:
                stripe=[]
                for y in interval(y1,y2,38):
                    h=shell_shape(y)
                    s=clamp((z-FLOOR)/(CROWN-FLOOR))
                    top=ease((s-.714)/.286)
                    v=z+s*(h[2]-CROWN)
                    x=hull_side_at(v,h)
                    stripe.append((side*(x+d*(1.-top)),y,v+d*top))
                out.append(stripe)
            skin(g,"f",out,False,side<0)
        fill_band(.009,[(3.881,29.12,32.11),(5.558,30.648,33.29),(6.773,31.66,34.284)])
        fill_band(.009,[(3.881,36.526,39.44),(5.563,35.318,38.068),(6.773,34.284,37.076)])
        fill_band(.009,[(6.773,31.66,37.076),(8.399,32.874,35.836)])
        fill_band(.009,[(8.399,32.874,35.836),(10.098,31.72,37.19)])
        fill_band(.009,[(10.098,31.72,34.28),(11.666,30.36,33.25),
                  (12.383,29.784,32.673),(12.82,29.449,32.344),(12.947,29.377,32.284),
                  (CROWN,29.374,32.28)])
        fill_band(.009,[(10.098,34.28,37.19),(11.666,35.473,38.405),
                  (12.383,36.282,39.137),(12.82,36.723,39.542),(12.947,36.861,39.685),
                  (CROWN,36.866,39.691)])
        if side>0:
            fill_band(.014,[(4.931,38.163,39.685),(11.674,38.163,39.685)])
            fill_band(.014,[(4.931,39.685,43.44),(6.465,39.685,43.44)])
        else:
            fill_band(.014,[(5.447,28.914,30.431),(12.241,28.914,30.431)])
            fill_band(.014,[(5.447,25.099,28.914),(6.947,25.099,28.914)])
    finish(root,"xl_wrap",g)


# Assembly: billboard

def billboard(root):
    g=sheet()
    for maker,z,h,col,start_port,start_starboard in (
        (True,7.099,2.026,"j",17.237,28.631),
        (False,7.708,1.419,"N",29.469,37.403)):
        for cell in airbus_word(h,maker):
            for s,y0 in ((1,start_port),(-1,start_starboard)):
                patch(g,col,[hull_skin(s,y0+s*y,z+v,.026) for y,v in cell])
    for s in (-1,1):
        for cell in inscription("F-GXLJ",1.493,.273,.007,.147,.039):
            patch(g,"U",[hull_skin(s,45.996+s*y,6.116+z,.012) for y,z in cell])
    print_mesh(root,"airbus_titles",g)


# Assembly: rear_sash

def rear_sash(root):
    # Solve the painted boundaries on the actual loft. Keep the wrap
    # continuous around both the top and the keel of the tapered body.
    g=sheet()
    rows=[]
    for t in interval(-pi*.5,pi*.5,124):
        v=sin(t)
        def half(y):
            low,seam,roof,r,w,k=shell_shape(y)
            return seam+v*(seam-low if v<0 else roof-seam)
        edges=[]
        for y0 in (41.237,47.822):
            a,b=y0+1.,y0+13.
            for j in range(16):
                y=.5*(a+b)
                if y>y0+.978*half(y):
                    b=y
                else:
                    a=y
            edges.append(.5*(a+b))
        row=[]
        for y in interval(edges[0],edges[1],57):
            z=half(y)
            x=hull_side_at(z,shell_shape(y))
            row.append((x+.009*cos(t),y,z+.009*v))
        rows.append(row)
    skin(g,"B",rows)
    skin(g,"B",[[(-x,y,z) for x,y,z in row] for row in rows],False,True)
    finish(root,"blue_sash",g)
    g=sheet()
    cuts=schedule([(7.673,11),(9.531,4),(9.894,0)])
    for side in (-1,1):
        for i in range(3):
            rows=[]
            for z in cuts:
                a,b,w=tailcap_stations(z)
                edges=(a,41.237+.978*z,47.822+.978*z,b)
                rows.append([tailcap(side,y,z) for y in interval(edges[i],edges[i+1],16)])
            skin(g,"B" if i==1 else "W",rows,False,side<0)
        rows=[]
        for t in fracs(5):
            z=9.894+.236*t
            a,b,w=tailcap_stations(z)
            after=lerp(b,59.102,ease(t))
            edges=(a,41.237+.978*z,47.822+.978*z,after)
            row=[]
            for j in range(3):
                for y in interval(edges[j],edges[j+1],16):
                    if j and y==edges[j]:
                        continue
                    x=tailcap_half(y,z)
                    p=fin_half(y,10.16)
                    coord=lerp(x,p*1.123+.009,t*ease((y-51.)/1.541))
                    row.append((side*coord,y,z))
            rows.append(row)
        start=len(g[2])
        skin(g,"W",rows,False,side<0)
        for j in range(start,len(g[2])):
            if 16<=(j-start)%48<32:
                g[2][j]="B"
        top=rows[-1]
        first=len(g[2])
        skin(g,"W",[top,[(.0,y,z) for x,y,z in top]],False,side<0)
        for j in range(16,32):
            g[2][first+j]="B"
        for i in (53.292,57.012,60.289):
            tube(g,"I" if i>57.3 else "N",[tailcap(side,i,z,.004)
                for z in interval(7.546,9.893,19)],.008,6)
    after=[tailcap(1,tailcap_stations(z)[1],z) for z in cuts]+[r[-1] for r in rows[1:]]
    skin(g,"P",[after,[(-x,y,z) for x,y,z in after]],False,True)
    rows=[]
    for y,w,h in fair_profile([(50.764,.12,.084),(51.239,.45,.221),(51.728,.551,.287),
            (52.411,.602,.32),(54.958,.594,.324),(55.712,.487,.165),
            (56.142,.368,.063),(57.58,.183,.047),(57.688,.163,.039)],4):
        rows.append([(w*sin(t),y,10.132+h*cos(t)) for t in circle(44)])
    skin(g,"B",rows,True,False,True)
    for y,w,c in [(57.686,.166,"W"),(58.167,.117,"W"),(58.659,.064,"P")]:
        rows=[[(w*sin(t),y,10.132+.041*cos(t)) for t in circle(24)],
              [(.69*w*sin(t),y+.502,10.132+.031*cos(t)) for t in circle(24)]]
        skin(g,c,rows,True,False,True)
    finish(root,"tail_pedestal",clear_deck_roof(g))


# Assembly: directional_tail

def directional_stabilizer(root):
    g=sheet()
    zs=schedule([(10.16,18),(12.758,34),(18.655,4),(18.782,5),(18.899,6),(18.95,0)])
    for side in (1,-1):
        for i in range(3):
            rows=[]
            for z in zs:
                if i==2 and z>12.758:
                    break
                a,b,c,d=dorsal_stations(z)
                if i==0:
                    span=interval_cos(a,b,16)
                elif i==1:
                    span=interval_cos(b,c,54)
                else:
                    span=interval(c,d,14)
                rows.append([upright(side,y,z) for y in span])
            skin(g,"B" if i==1 else "W",rows,False,side<0)
    for z in (10.16,18.95):
        a,b,c,d=dorsal_stations(z)
        sections=[("W",interval_cos(a,b,16)),("B",interval_cos(b,c,54))]
        if d>c:
            sections.append(("W",interval(c,d,14)))
        for col,span in sections:
            if span[0]==a:
                # The two sides converge at the leading edge.
                patch(g,col,[upright(1,a,z),upright(1,span[1],z),upright(-1,span[1],z)],z<12.)
                span=span[1:]
            skin(g,col,[[upright(s,y,z) for y in span] for s in (1,-1)],False,z<12.)
    for za,zb,col in ((10.16,12.756,"W"),(12.756,18.95,"B")):
        pts=[upright(1,dorsal_stations(z)[3],z) for z in interval(za,zb,22)]
        skin(g,col,[pts,[(-x,y,z) for x,y,z in pts]],False,True)
    finish(root,"vertical_stabilizer",g)
    g=sheet()
    # Sample the fillet at each longitudinal change in crown slope.
    # The two sharp turns below the fin otherwise lie across the
    # diagonals of adjacent cells instead of on their common edge.
    end=dorsal_stations(14.78)[0]+.514
    stations=schedule([(43.177,5),(43.24,11),(44.907,24),(48.69,5),
            (49.01,4),(49.13,13),(51.436,5),(51.94,21),(54.681,4),
            (54.894,4),(54.982,4),(55.194,5),(end,0)])
    for s in (1,-1):
        panels=[]
        for y in stations[1:-1]:
            top=min(14.78,dorsal_crown(y))
            bottom=max(9.22,10.16+(y-.514-50.624)*8.79/8.509)
            panels.append([dorsal(s,y,top-(top-bottom)*u*u)
                           for u in fracs(40)])
        skin(g,"W",panels,False,s<0)
        for j,y,z in ((0,43.177,9.22),(-1,end,14.78)):
            point=dorsal(s,y,z)
            for u,v in zip(panels[j],panels[j][1:]):
                patch(g,"W",[point,u,v],(j==0)==(s>0))
        for i,z0,z1,col,rad in ((0,10.,12.362,"I",.014),(1,10.358,12.489,"I",.057),
                              (2,12.975,14.652,"P",.008)):
            trace=[]
            for z in interval(z0,z1,28):
                y=(47.277 if not i else 50.22-.441*(z-10.44) if i==1 else 52.244+.79*(z-z0))
                if y>dorsal_ramp(z):
                    trace.append(dorsal(s,y,z,.002))
            if len(trace)>1:
                tube(g,col,trace,rad,8)
    finish(root,"dorsal_fillet",clear_deck_roof(g))

def rudder_seals(root):
    g=sheet()
    for s in (-1,1):
        for a,b,col,rad in (
              ((57.09,10.192),(61.165,18.936),"N",.016),
              ((52.349,10.558),(54.545,13.083),"p",.009),
              ((54.713,13.458),(59.782,18.887),"N",.007),
              ((57.396,10.181),(59.093,10.18),"I",.011)):
            pts=[upright(s,lerp(a[0],b[0],t),lerp(a[1],b[1],t),.013) for t in fracs(43)]
            tube(g,col,pts,rad,8)
        for z in (10.591,11.76,12.886,14.007,15.135,16.289,17.54,18.516):
            y=lerp(57.09,61.165,(z-10.192)/8.744)
            a=upright(s,y-.055,z,.014)
            b=upright(s,y+.081,z,.014)
            cylinder(g,"N",a,b,.027,12,.022)
    for z in (17.47,17.918,18.365,18.83):
        y=dorsal_stations(z)[3]
        cylinder(g,"N",(.0,y-.043,z),(.0,y+.091,z),.023,12,.014)
        cylinder(g,"S",(.0,y+.051,z),(.0,y+.232,z),.011,8,.005)
    finish(root,"rudder_joints",g)

def fin_ribbons(root):
    # Vector livery on both sides of the changing airfoil. The six ribbons
    # are drawn in a skewed design plane, with lighter overlaps.
    g=sheet()
    def coords(x,h):
        v=max(.001,(h-76.+.307*(x-38.))/561.777)
        z=lerp(18.95,12.758,v)
        u=clamp((x-38.-211.*v)/(153.+214.*v))
        le,b,c,d=dorsal_stations(z)
        return max(b+.0005,min(c-.001,lerp(d,b,u))),z
    def fill(col,d,points):
        p=[]
        def contour(seq):
            a=seq[0]
            path=[a]
            for part in seq[1:]:
                if len(part)==2:
                    path.append(part)
                else:
                    path.extend(bezier2(path[-1],part[0],part[1],part[2],part[3])[1:])
            return path
        path=[coords(x,y) for x,y in contour(points)]
        for quad in cut_contours([path],.079):
            for s in (-1,1):
                patch(g,col,[upright(s,y,z,d) for y,z in quad],s<0)
    fill("o",.005,[(168.,36.),(188.,31.),
        ((209.,156.),(282.,261.),(404.,235.),31),(467.,296.),
        ((390.,352.),(201.,330.),(168.,36.),33)])
    fill("d1",.005,[(154.,42.),(164.,38.),
        ((177.,344.),(355.,449.),(512.,341.),38),(578.,404.),
        ((442.,546.),(117.,414.),(154.,42.),41)])
    fill("o",.005,[(145.,45.),(151.,43.),
        ((114.,415.),(405.,689.),(620.,441.),48),(665.,484.),
        ((517.,739.),(83.,611.),(145.,45.),55)])
    fill("d2",.009,[(177.,404.),((251.,378.),(333.,270.),(316.,145.),32),
         (378.,205.),((369.,360.),(261.,435.),(195.,447.),32)])
    fill("d2",.009,[(210.,484.),((294.,474.),(421.,400.),(414.,239.),39),
         (469.,295.),((451.,420.),(330.,521.),(224.,525.),33)])
    fill("o",.009,[(235.,553.),((373.,550.),(493.,431.),(512.,338.),35),
         (562.,390.),((487.,529.),(344.,606.),(252.,590.),33)])
    # The inner end of each northern arc turns to pearl at the nose.
    fill("d3",.011,[(315.,145.),(379.,207.),((366.,337.),(269.,433.),(197.,445.),29),
        (178.,404.),((267.,363.),(338.,237.),(315.,145.),26)])
    fill("d1",.014,[(180.,403.),((240.,378.),(281.,309.),(292.,286.),16),
        ((305.,294.),(327.,305.),(344.,306.),8),
        ((308.,378.),(243.,438.),(195.,446.),21)])
    fill("d4",.022,[(315.,146.),(378.,205.),((375.,249.),(364.,283.),(349.,313.),10),
        ((327.,308.),(306.,299.),(291.,289.),9),
        ((319.,245.),(328.,191.),(315.,146.),10)])
    fill("d3",.017,[(240.,370.),((254.,354.),(263.,343.),(273.,327.),5),
        ((287.,342.),(303.,355.),(321.,364.),6),
        ((309.,381.),(297.,394.),(281.,405.),5),
        ((265.,397.),(254.,381.),(240.,370.),5)])
    fill("d3",.017,[(236.,483.),((292.,468.),(335.,437.),(372.,389.),14),
        (425.,390.),((381.,457.),(299.,507.),(262.,512.),17)])
    fill("d4",.022,[(323.,436.),((339.,425.),(355.,409.),(373.,384.),7),
        ((394.,389.),(414.,390.),(438.,388.),8),
        ((425.,412.),(407.,435.),(378.,458.),7),
        ((358.,454.),(336.,444.),(323.,436.),7)])
    fill("d4",.022,[(413.,240.),(466.,294.),((453.,304.),(434.,310.),(408.,314.),9),
        ((414.,285.),(415.,266.),(413.,240.),8)])
    fill("d4",.022,[(511.,338.),(555.,380.),(531.,431.),
        ((499.,451.),(477.,459.),(444.,464.),11),
        ((471.,437.),(499.,399.),(511.,338.),11)])
    fill("d3",.017,[(299.,548.),((332.,543.),(356.,529.),(375.,520.),9),
        ((398.,527.),(416.,530.),(444.,532.),8),
        ((414.,552.),(386.,568.),(351.,578.),9),
        ((333.,571.),(313.,560.),(299.,548.),9)])
    print_mesh(root,"airbus_fin_graphic",g)


def directional_tail(root):
    directional_stabilizer(root)
    rudder_seals(root)
    fin_ribbons(root)


# Assembly: aft_surfaces

def tail_endplates(root):
    levels=schedule([(7.1153,6),(7.136,6),(7.19,4),(7.285,4),(7.355,3),
               (7.412,6),(7.745,5),(8.025,3),(8.066,24),(11.809,5),
               (11.884,4),(11.962,5),(12.085,6),(12.166,4),(12.181,3),
               (12.191,0)])
    for side in (1,-1):
        g=sheet()
        rows=[]
        for z in levels:
            a,b,f=fence_span(z)
            ys=interval_cos(a,b,45)
            row=[fence_sheet(side,y,z) for y in ys]
            row.extend([fence_sheet(side,y,z,-1) for y in ys[::-1]])
            rows.append(row)
        # The bevels turn onto the flat leading and trailing faces at
        # a hard break. Preserve their normals separately from the skins.
        skin(g,"W",rows,True,side<0,True)
        length=len(rows[0])
        for j in range(len(rows)-1):
            for i in (length//2-1,length-1):
                g[3][j*length+i]=False
        for z in (11.836,11.695):
            a,b,f=fence_span(z)
            cylinder(g,"L",fence_sheet(side,b-.07,z,.2),
                     vec(fence_sheet(side,b,z,.2),AY,.071),.011,10,.007)
        finish(root,"endplate",g)
    g=sheet()
    for side in (1,-1):
        for color,offset,paths in xl_identity():
            contours=[]
            for path in paths:
                border=[]
                for u,v in path:
                    if color=="B":
                        y=(60.272 if side>0 else 60.929)+side*1.309*u
                    else:
                        y=(60.892 if side>0 else 60.823)+side*1.416*u
                    z=9.665+1.641*(v-9.021)+.069*(y-61.137)
                    border.append((y,z))
                # Clip the oversize light-grey letters against the rolled edges.
                for edge in (0,1):
                    cut=[]
                    def dist(p):
                        y,z=p
                        a,b,w=fence_span(z)
                        return y-a-.026 if edge==0 else b-y-.013
                    for j,p in enumerate(border):
                        q=border[j-1]
                        a,b=dist(p),dist(q)
                        if a*b<.0:
                            cut.append(blend(p,q,a/(a-b)))
                        if a>=.0:
                            cut.append(p)
                    border=cut
                contours.append(border)
            for cell in cut_contours(contours,.041):
                patch(g,color,[fence_sheet(side,y,z,1,offset) for y,z in cell],side<0)
    print_mesh(root,"endplate_titles",g)

def tailplane(root):
    for s in (1,-1):
        g=sheet()
        for start,end,section in ((.511,2.184,0),(2.195,9.065,1),(2.195,9.065,2),(9.076,9.638,0)):
            count=3+int((end-start)*12)
            panels=[]
            for x in interval(start,end,count):
                a,b,c,h=hstab_plan(x)
                if section==2:
                    row=interval_cos(c+.012,b,25)
                else:
                    row=interval_cos(a,a+.222,14)[:-1]+interval_cos(a+.222,c-.012,31)
                    if section==0:
                        row.extend(interval(c-.012,b,12)[1:])
                panel=[]
                for side in (-1,1):
                    coords=[]
                    for y in row:
                        xx,yy,zz=hstab(s,x,y,side)
                        if section==2:
                            v=clamp((y-c-.012)/.103)
                            zz=lerp(h,zz,.394+.606*sqrt(1.-(1.-v)**2))
                        coords.append((xx,yy,zz))
                    panel.extend(coords if side<0 else coords[::-1])
                panels.append(panel if section==2 else panel[:-1])
            n=len(panels[0])
            k=len(g[2])
            skin(g,"P" if section!=2 else "F",panels,True,s<0,True)
            for j in range(count):
                i=k+j*n
                if section==2:
                    g[2][i+n-1]="G"
                else:
                    g[2][i+n-1]="u"
                    for q in range(14):
                        g[2][i+q]=g[2][i+n-1-q]="u"
                    if section==1:
                        g[2][i+n//2]="D"
            if section==1:
                for line in panels[6:-1:17]:
                    tube(g,"I",line[14:43],.005,5)
                    tube(g,"I",line[-15:-44:-1],.005,5)
        for x in (7.586,8.192,8.767,9.43):
            a,b,c,h=hstab_plan(x)
            p=Vector(hstab(s,x,b,-1))
            cylinder(g,"T",p-Vector(AY)*.109,p+Vector(AY)*.062,.019,10,.013)
            cylinder(g,"S",vec(p,AY,.057),(s*x,63.12-(9.43-x)*.421,p.z),.008,8,.005)
        for x in (2.326,3.74,5.768,7.676,8.932):
            a,b,c,h=hstab_plan(x)
            bead(g,"F",hstab(s,x,c,-1),(.072,.196,.039),16,9)
        finish(root,"horizontal_stabiliser",g)


def aft_surfaces(root):
    tail_endplates(root)
    tailplane(root)


# Assembly: tail_detail

def tailcone(root):
    # Common outlet ring, heat shield, light and service fasteners.
    g=sheet()
    p=(0.,61.118,7.437)
    lathe(g,"S",p,AY,[(-.249,.252),(-.056,.261),(.076,.268),(.077,.286),
            (.06,.297),(.048,.299),(.04,.311),(.0,.336),(-.084,.356)],84,False,True)
    ring(g,"E",vec(p,AY,.062),AY,.287,.011,74,10)
    lathe(g,"K",p,AY,[(-.281,.247),(-.179,.258),(.027,.264)],84,False,True)
    cylinder(g,"K",vec(p,AY,-.322),vec(p,AY,-.218),.263,64)
    for t in circle(21):
        q=(.332*cos(t),61.125,7.437+.332*sin(t))
        bead(g,"T",q,(.008,.009,.008),9,5)
    bead(g,"M",(.0,61.117,7.21),(.062,.075,.034),22,9)
    bead(g,"w",(.0,61.185,7.218),(.028,.015,.016),20,8)
    for s in (-1,1):
        # Segmented joint around the HTP pivot.
        def collar(t,f=1.,d=.0):
            y=55.707+(1.681-.413*cos(t))*cos(t)*f
            z=6.776+(.91+.128*sin(t))*f*sin(t)
            return hull_skin(s,y,z,d)
        columns=interval_cos(.0,2.*pi,92)[:-1]
        rows=[[collar(t,f,d) for t in columns] for f,d in
                ((.345,.144),(.591,.124),(.847,.084),(.984,.071),(1.,.036),(1.014,.016))]
        skin(g,"L",rows,True,s>0)
        tube(g,"M",rows[-1],.024,10,True)
        for t in circle(58):
            a=collar(t,.924,.075)
            bead(g,"T",a,(.011,.013,.013),8,5)
        for k in range(23):
            t=(.215+.026*k)*pi
            tube(g,"E",[collar(t,f,.121-(f-.635)*.154) for f in (.676,.75,.85,.955)],.006,6)
        ring(g,"T",hull_skin(s,59.523,7.281,.006),(s,.232,-.065),.058,.011,20,6)
        decal(g,"P",s,59.511,7.26,.172,.232,.003)
        decal(g,"D",s,59.54,7.258,.104,.177,.01)
        for z in (6.171,6.88):
            for k in (-1.,1.):
                y=49.459+.188*k
                decal(g,"J",s,y,z,.092,.042,.021)
                decal(g,"r",s,y+.031*k,z+(.044 if z<6.34 else -.044),.028,.072,.023)
        for y in (57.02,60.277):
            pts=[]
            low,h,roof,r,w,t=shell_shape(y)
            for a in interval(.0,pi,55):
                z=h-(h-low if a<pi*.5 else roof-h)*cos(a)
                x=hull_skin(s,y,z,.003*sin(a))[0]
                pts.append((x,y,z-.003*cos(a)))
            tube(g,"I",pts,.005,6)
    for y,col in [(55.057,"J"),(49.954,"J")]:
        ringpts=[[keel(1,y+.433*r*cos(t),.435*r*sin(t),.019) for t in circle(54)]
             for r in (.786,.93,1.)]
        skin(g,col,ringpts,True,True)
        for sign in (1,-1):
            tube(g,"J",[keel(1,y+(x*.916)*sign,x,.023)
                for x in interval(-.236,.236,16)],.023,8)
    for y,k in ((58.269,1.),(58.971,.9),(59.316,.86)):
        x=.22*k
        pts=[keel(1,y+dy,dx,.016) for dx,dy in frame_samples(.4*k,.321*k,.045,4,5)]
        tube(g,"G",pts,.013,8,True)
        for j in range(4):
            path=[keel(1,y+(j-1.5)*.056*k,v,.014) for v in interval(-.177*k,.177*k,12)]
            tube(g,"L",path,.018,7)
    finish(root,"apu_pivot_caps",g)

def ventral_fences(root):
    g=sheet()
    for s in (-1,1):
        rows=[]
        for t in fracs(54):
            x=lerp(1.753,.797,t)
            y=lerp(46.113,53.351,t)
            z=keel(1,y,x,-.031)[2]+.01
            p=(s*x,y,z)
            end=(s*(x+.316),y+.934-.829*t,z-.427-.045*t)
            row=[]
            for a,d in ((.0,-.012),(.0,.012),(.031,.019),(.951,.012),
                        (.99,.007),(1.,.0),(.99,-.007),(.951,-.012),(.031,-.019)):
                row.append(vec(blend(p,end,a),AX,s*d))
            rows.append(row)
        skin(g,"W",rows,True,s<0,True)
        for i in range(2,53,9):
            tube(g,"I",[rows[i][k] for k in (2,3)],.002,5)
    finish(root,"ventral_strakes",g)


def tail_detail(root):
    tailcone(root)
    ventral_fences(root)


# Assembly: centre_section

def belly_fairing(root):
    g=sheet()
    profile=[]
    edge=[]
    for y in schedule([(16.58,13),(17.825,21),(20.49,16),(22.553,17),
                 (25.533,28),(31.025,29),(35.812,18),(37.814,12),(39.1,0)]):
        sec=glove(y)
        w,h,chine,top,e=sec
        ringpts=[glove_xyz(w*sin(a),y,sec) for a in interval(pi*.5,-pi*.5,72)[:-1]]
        ringpts.extend([root_edge(w*sin(a),y,sec) for a in interval(-pi*.5,pi*.5,52)[:-1]])
        profile.append(ringpts)
    skin(g,"F",profile,True)
    # Trim indication where the bulged lower panel runs into the original barrel.
    for j in (0,1):
        trace=[]
        for t in interval(-1.21,1.21,124):
            x=RADIUS*sin(t)
            z=FLOOR-(FLOOR-BELLY)*cos(t)
            a,b=(16.59,24.62) if not j else (29.54,39.09)
            for i in range(17):
                y=.5*(a+b)
                sec=glove(y)
                k=glove_xyz(x,y,sec)[2]<=z<=root_edge(x,y,sec)[2] and abs(x)<sec[0]
                if k==bool(j):
                    a=y
                else:
                    b=y
            trace.append((x+.003*sin(t),y,z-.004*cos(t)))
        tube(g,"D",trace,.009,7)
    for y in (19.103,23.72,26.324,28.583,32.16,34.675,36.196):
        w=glove(y)[0]-.025
        fairing_stroke(g,"I",[(x,y) for x in interval_cos(-w,w,90)],.004,.004)
    for s in (-1,1):
        for x,y,w,h,r in ((1.452,19.536,.615,.909,.071),(1.844,33.121,.641,.774,.055),
                         (1.488,34.645,.41,.573,.038),(.273,36.197,.325,.716,.035)):
            pts=frame_samples(w,h,r,13,5)
            coords=[(x1+s*x,y+y1) for x1,y1 in pts]
            fairing_stroke(g,"I",coords+[coords[0]],.006,.004)
            for dx in (-.304,.304):
                for dy in (.356,-.356):
                    p=underwing(x*s+dx*w,y+dy*h,.003)
                    bead(g,"L",p,(.012,.018,.007),10,5)
        pts=[]
        for y in interval(20.527,34.92,42):
            pts.append((s*glove(y)[0]*.773,y))
        fairing_stroke(g,"I",pts,.008,.005)
        y=34.662
        rows=[]
        for t in fracs(9):
            rows.append([underwing(s*(2.021+u*.107),y+t*.572,.05*t+.004)
                     for u in interval(-1.,1.,8)])
        skin(g,"P",rows,False,s>0)
        skin(g,"D",[rows[-1],[vec(p,AZ,.066) for p in rows[-1]]],False,s>0)
    finish(root,"wing_body_fairing",g)

def belly_graphic(root):
    g=sheet()
    def underneath(edges,d=.008):
        rows=[]
        for j,point in enumerate(edges[:-1]):
            n=3+int(17.*(edges[j+1][0]-point[0]))
            for q in fracs(n)[:-1]:
                x=lerp(point[0],edges[j+1][0],q)
                y0=lerp(point[1],edges[j+1][1],q)
                y1=lerp(point[2],edges[j+1][2],q)
                rows.append([underwing(x,y,d) for y in interval(y0,y1,31)])
        x,y0,y1=edges[-1]
        rows.append([underwing(x,y,d) for y in interval(y0,y1,31)])
        skin(g,"f",rows)
    underneath([(-3.427,28.684,31.491),(-2.307,28.124,30.721),
                   (-1.1,27.267,29.701),(.0,26.279,28.69)])
    underneath([(-3.427,21.246,23.866),(-2.307,22.061,24.669),
                   (-1.1,23.137,25.554),(.0,23.981,26.279)])
    underneath([(.0,23.981,28.69),(.962,24.009,28.751),(1.806,24.018,28.953)])
    underneath([(1.806,24.018,26.511),(2.568,23.684,25.919),
                    (3.665,23.127,25.663)])
    underneath([(1.806,26.511,28.953),(2.568,27.115,29.972),
                    (3.665,28.48,31.973)])
    underneath([(-3.214,23.142,24.328),(2.347,23.142,24.328)],.012)
    underneath([(1.214,21.107,23.142),(2.347,21.107,23.142)],.012)
    for side,lower,upper in ((1,23.127,25.663),(1,28.48,31.973),
                              (-1,21.246,23.866),(-1,28.684,31.491)):
        # Follow the rolled edge under each root.
        strips=[]
        for t in fracs(16):
            row=[]
            for y in interval(lower,upper,31):
                sec=glove(y)
                w,base,h,top,e=sec
                start=3.665 if side>0 else 3.427
                x=w*sin(lerp(asin(start/w),pi*.5,t))
                xx,y,z=glove_xyz(side*x,y,sec,.008*(1.-t))
                row.append((xx+side*.009*t,y,z))
            strips.append(row)
        for t in fracs(18)[1:]:
            row=[]
            for y in interval(lower,upper,31):
                sec=glove(y)
                w=sec[0]
                x=w*cos(t*.793)
                xx,y,z=root_edge(side*x,y,sec,t*.008)
                row.append((xx+side*.009*(1.-t),y,z))
            strips.append(row)
        skin(g,"f",strips,False,side<0)
    for face in airbus_word(1.618,False):
        patch(g,"N",[underwing(.805-z,31.954-1.153*y,.019) for y,z in face])
    print_mesh(root,"belly_beluga",g)


def centre_section(root):
    belly_fairing(root)
    belly_graphic(root)


# Assembly: wing_surfaces

def wing_box(root):
    for side in (1,-1):
        g=sheet()
        wing_loop(g,side,2.521,4.281,1,"P")
        wing_loop(g,side,4.281,5.882,1,"P",True)
        wing_loop(g,side,5.882,29.057,1,"P")
        finish(root,"wing_box",g)
        g=sheet()
        # The fixed landing-light section, one inner slat, pylon cover,
        # and six outboard leading-edge slats on each semispan.
        edges=[2.521,4.051,8.984,9.76,13.349,16.714,20.014,23.357,26.649,28.704,29.06]
        for j,x1 in enumerate(edges[1:]):
            wing_loop(g,side,edges[j]+.009,x1-.009,0,"n" if j in (0,2,9) else "F")
        finish(root,"slats",g)
        g=sheet()
        for a,b,c in ((2.521,4.261,"P"),(5.882,9.616,"F"),
               (9.643,19.416,"F"),(19.445,23.817,"P"),
               (23.839,27.571,"P"),(27.591,29.057,"P")):
            wing_loop(g,side,a,b,2,c)
        wing_loop(g,side,4.281,5.882,2,"F",True)
        finish(root,"double_ailerons_flaps",g)

def wing_panels(root):
    g=sheet()
    for s in (1,-1):
        edges=[4.312,6.798,9.593,12.164,14.551,17.005,19.402]
        for i,x0 in enumerate(edges[:-1]):
            x1=edges[i+1]
            rows=[]
            for x in interval(x0+.016,x1-.016,27):
                sec=wing_stations(x)
                us=interval(spoiler_joint(x),rear_hinge(x)-.0055,14)
                rows.append([xl_foil(s,x,sec,u,1,.006) for u in us])
            skin(g,"F",rows,False,s>0)
            tube(g,"I",[line[0] for line in rows],.009,6)
            tube(g,"D",[line[-1] for line in rows],.009,6)
            for line in [rows[0],rows[-1]]:
                tube(g,"I",line,.011,6)
            for x in (x0+.214,.5*(x0+x1),x1-.206):
                u=spoiler_joint(x)
                tube(g,"L",[wing_point(s,x,q,1,.007) for q in interval(u,u+.009,4)],.018,8)
        for j,x in enumerate((4.051,6.866,8.984,9.76,13.349,16.714,20.014,23.357,26.649,28.701)):
            sec=wing_stations(x)
            for f in (1,-1):
                hi=spoiler_joint(x) if f>0 and x<19.4 else rear_hinge(x)
                tube(g,"I",[xl_foil(s,x,sec,u,f,.002)
                    for u in interval(slat_border(x),hi,26)],.006,6)
        for x0,x1 in ((4.21,9.118),(9.676,27.63)):
            for f in (-1,1):
                for k in (0,1):
                    line=[]
                    for x in interval(x0,x1,77):
                        u=(slat_border(x)+.016 if k==0 else rear_hinge(x)-.182)
                        line.append(wing_point(s,x,u,f,.001))
                    tube(g,"I",line,.004,5)
        # Wingwalk double rule with breaks by the suspension pylon.
        for start,end in ((3.224,8.844),(9.772,21.672)):
            for a in (.0,.017):
                path=[]
                for x in interval(start,end,72):
                    path.append(wing_point(s,x,slat_border(x)+.044+a,1,.005))
                tube(g,"D" if a==.0 else "I",path,.006,6)
        for x in (19.94,21.506,23.29,24.157,26.211,27.135,27.968,28.522):
            p=Vector(wing_point(s,x,1.,-1))
            cylinder(g,"L",vec(p,AY,-.069),vec(p,AY,.064),.017,10,.015)
            cylinder(g,"T",vec(p,AY,.061),vec(p,AY,.214),.008,10,.004)
    finish(root,"spoilers_panels",g)


def wing_surfaces(root):
    wing_box(root)
    wing_panels(root)


# Assembly: flap_supports

def canoe_loop(s,x,y,z0,z1,w):
    points=[]
    for a in circle(40):
        u,v=sin(a),cos(a)
        k=abs(u)**.841*(1 if u>0 else -1)
        j=abs(v)**.728*(1 if v>0 else -1)
        z=lerp(z0,z1,(1.+j)*.5)
        points.append((s*(x+w*k*(1.+.112*v)),y,z))
    return points


def transport_fairing(g,s,track):
    x,fore,pivot,aft,base,w=track
    data=[(.0,.019,.018),(.031,.143,.157),(.113,.372,.406),
         (.319,.798,.848),(.514,.991,.989),(.659,1.,1.),
         (.755,.946,.991),(.859,.761,.913),(.938,.54,.746),
         (.984,.338,.538),(1.,.296,.422)]
    def at(y):
        t=(y-fore)/(aft-fore)
        k,v=spline(data,t)
        b=wing_stations(x)[1]
        tail=ease((y-b+.467)/1.011)
        roof=pylon_wing(x,y)+.043*ease(t/.1)+.012
        z=roof-(roof-base)*v-.057*(1.-ease(t/.137))
        z=lerp(z,z-.049,tail)
        peak=lerp(roof,lerp(base,roof,.737),tail)
        return canoe_loop(s,x,y,z,peak,w*k)
    for a,b,col in ((fore,pivot-.019,"F"),(pivot-.016,pivot+.011,"L"),
                   (pivot+.014,aft-.322,"F"),(aft-.319,aft,"W")):
        section=[at(y) for y in interval_cos(a,b,5+int(11*(b-a)))]
        skin(g,col,section,True,s<0,True)
    y0,y1=pivot-.221,pivot+.227
    for face in (-1,1):
        p=at(pivot)[10*face]
        n=(s*face,0.,0.)
        lathe(g,"n",p,n,[(-.044,.062),(.003,.073),(.007,.07),(.011,.052)],20,True)
        cylinder(g,"L",vec(p,n,.007),vec(p,n,.013),.031,16)
    for y in (pivot-.657,pivot+.592):
        coords=at(y)
        tube(g,"I",coords,.004,6,True)
    for v in (4,36):
        trace=[at(y)[v] for y in interval(fore+.582,pivot-.046,26)]
        tube(g,"I",trace,.007,6)


def flap_supports(root):
    for side in (1,-1):
        g=sheet()
        for track in flap_tracks():
            transport_fairing(g,side,track)
        for x in (10.288,11.725,13.12,15.8,16.215,18.996,20.417,22.823,24.684,26.802):
            sec=wing_stations(x)
            offset=rear_hinge(x)
            p=xl_foil(side,x,sec,offset,-1)
            m=xl_foil(side,x,sec,offset-.039,-1)
            n=xl_foil(side,x,sec,offset+.05,-1)
            bead(g,"P",vec(p,AZ,-.019),(.056,.118,.034),14,8)
            for q in (1,-1):
                key=vec(vec(p,AX,q*.033),AZ,-.048)
                cylinder(g,"k",m,key,.014,9)
                cylinder(g,"T",n,key,.014,9)
        finish(root,"flap_track_fairings",g)


# Assembly: lighting_and_registration

def tip_fences(root):
    g=sheet()
    for s in (1,-1):
        for i in range(2):
            rings=[]
            for d in interval(.0 if i==0 else .095,.095 if i==0 else 1.,8 if i==0 else 23):
                leading=lerp(37.694,39.784,d)
                trailing=lerp(39.883,40.509,d)
                abscissa=lerp(28.994,30.15,d)-.036*(1.-d)**7
                z=lerp(6.564,7.992,d)
                k=(.087-.063*d)*sqrt(1.-clamp((d-.974)/.026)**2)
                def tip(t,sign):
                    y=lerp(leading,trailing,t)
                    h=k*(foil_lens(t)+.128*t)*sign
                    return (s*(abscissa-.767*h),y,z+.638*h-.049*t)
                points=interval_cos(.0,1.,33)
                row=[tip(t,-1) for t in points]+[tip(t,1) for t in points[:0:-1]]
                rings.append(row)
            if i==1:
                end=rings.pop()
                for j,p in enumerate(end):
                    x,y,z=p
                    end[j]=(x,y,z+(.003 if j>33 else -.003))
                rings.append(end)
            skin(g,"F" if i==0 else "B",rings,True,s<0,True)
        y,z=37.653,6.591
        # A teardrop navigation light cover precedes the wing fence.
        base=(s*28.949,y,z)
        bead(g,"I",base,(.109,.32,.091),30,17)
        bead(g,"T",(s*29.009,y+.031,z+.016),(.068,.258,.077),30,16)
        bead(g,"r" if s>0 else "g",(s*29.044,y+.037,z+.012),(.066,.109,.059),30,16)
        bead(g,"w",(s*29.023,y-.16,z+.017),(.028,.064,.031),20,12)
        bead(g,"w",(s*29.006,y+.233,z+.028),(.026,.055,.032),20,12)
        for side in (-1,1):
            p=(s*29.985,39.642,7.842)
            bead(g,"p",vec(p,AX,side*.017),(.012,.029,.026),12,6)
    finish(root,"wingtip_fences",g)
    g=sheet()
    for face in inscription("F-GXLJ",4.226,.804,.035,.18,.043):
        points=[]
        for u,v in face:
            x=22.894+u
            sec=wing_stations(x)
            y=35.732+.536*u-v
            points.append(xl_foil(1,x,sec,(y-sec[0])/(sec[1]-sec[0]),-1,.005))
        patch(g,"U",points)
    print_mesh(root,"port_registration",g)

def landing_beams(root):
    g=sheet()
    for s in (-1,1):
        x=3.753
        previous=[]
        for r,d,col in [(1.,-.031,"L"),(.894,.014,"M"),(.807,.018,"G"),
                        (.693,.021,"D"),(.613,.037,"L"),(.49,.046,"n"),
                        (.438,.048,"w"),(.313,.058,"w")]:
            row=[]
            for t in circle(38):
                a,b=x+.17*r*cos(t),.137*r*sin(t)
                y,te,z,e,k1,k2=wing_stations(a)
                row.append((s*a,y-d+b*b*1.39,z-.041+b))
            if len(previous):
                skin(g,old,[previous,row],True,s<0)
            old,previous=col,row
        patch(g,"w",previous,s<0)
        for x in (8.979,9.73):
            p=wing_point(s,x,.0,1)
            bead(g,"u",p,(.036,.072,.034),14,7)
        for x in (4.842,6.433,8.119,10.381,12.728,13.991,15.912,17.482,19.211,
                   20.843,22.639,24.029,25.921,27.108,28.247):
            sec=wing_stations(x)
            a=slat_border(x)
            for dx in (-.028,.028):
                u=xl_foil(s,x+dx,sec,a-.013,-1)
                v=xl_foil(s,x+dx,sec,a+.016,-1)
                rod=vec(u,AZ,-.027)
                cylinder(g,"T",u,rod,.018,9)
                cylinder(g,"L",rod,v,.017,9)
            tube(g,"D",[xl_foil(s,x+dx,sec,a,-1,.014) for dx in (-.043,.043)],.016,12)
    finish(root,"root_lights_hinges",g)


def lighting_and_registration(root):
    tip_fences(root)
    landing_beams(root)


# Assembly: trent_fans

def trent_fans(root):
    for side in (1,-1):
        node=attach(root,"trent_772b_60",None,(side*POD,FAN_LIP,FAN_H))
        node.rotation_euler.x=trent_axis()
    g=sheet()
    stages=[(spool_y(r),r,"K") for r in interval_cos(.004,.369,36)]
    stages.extend([(1.447,.369,"D"),(1.453,.372,"G"),(1.467,.374,"T"),
               (1.469,.37,"G"),(1.599,.371,"G"),(1.932,.399,"G"),
               (1.962,.401,"T"),(1.973,.384,"T"),(1.973,.005,"G")])
    flow_skin(g,stages,96)
    patch(g,"K",[meridian(stages[0][0],.004,a) for a in circle(48)],True)
    white=[]
    for t in fracs(152):
        angle=.27-10.54*t
        r=.033+.196*t**1.609
        half=(.016-.007*t)*(.381+.619*ease(t/.024)*ease((1.-t)/.033))
        white.append([meridian(spool_y(v)-.003,v,angle) for v in interval(r-half,r+half,4)])
    skin(g,"W",white,False,False)
    for t in circle(26):
        for a,y,r in ((.045,1.415,.369),(.16,1.467,.374)):
            bead(g,"S",meridian(y,r,t+a),(.005,.008,.005),9,5)
    # Wide-chord fan, 26 individual hollow-blade profiles. The leading
    # edge sweeps aft outboard and the tip changes stagger.
    radii=interval(.364,1.23698,23)
    dims=[(.364,-.119,1.497,.125,.438,.056,.105),
          (.397,-.112,1.511,.132,.448,.065,.113),
          (.479,-.101,1.506,.167,.449,.084,.11),
          (.623,-.089,1.475,.231,.425,.107,.083),
          (.786,-.072,1.436,.291,.406,.108,.061),
          (.931,-.057,1.427,.335,.384,.096,.048),
          (1.036,-.035,1.442,.358,.357,.084,.041),
          (1.127,-.004,1.469,.375,.338,.073,.036),
          (1.23698,.035,1.521,.379,.319,.067,.033)]
    table=[]
    for r in radii:
        v=(r-.364)/.87298
        theta,y0,sweep,chord,bow,twist=spline(dims,r)
        lo=[]
        hi=[]
        for u in interval_cos(.0,1.,17):
            y=lerp(y0,y0+chord,u)-bow*sin(pi*u)
            a=theta+u*sweep+twist*sin(pi*u)
            k=lerp(.0217,.0098,v)*(1.-.518*u)*sqrt(max(.0,4.*u*(1.-u)))
            lo.append((y-k,a+.757*k/r))
            hi.append((y+k,a-.757*k/r))
        table.append(lo+hi[-2:0:-1])
    for a in circle(26):
        panels=[]
        for r,profile in zip(radii,table):
            panels.append([meridian(y,r,a+t) for y,t in profile])
        n=len(panels[0])
        k=len(g[2])
        skin(g,"t",panels,True,False,True)
        for j in range(23):
            g[2][k+j*n:k+j*n+2]=["i","i"]
            g[2][k+j*n+n-2:k+j*n+n]=["i","i"]
    fit_pair("trent_fan_26",g,-242.)


# Assembly: powerplant

def inlet_and_nozzle(root):
    g=sheet()
    bore=[(2.76,1.218,"G"),(2.628,1.251,"G"),(2.421,1.251,"D"),
          (2.362,1.25,"G"),(2.141,1.25,"G"),(1.983,1.249,"Q"),
          (1.919,1.249,"G"),(1.733,1.25,"D"),(1.621,1.25,"G"),
          (1.371,1.25,"G"),(1.326,1.248,"T"),(1.231,1.237,"T")]
    flow_skin(g,bore,132)
    p=[(1.231,1.237,"T"),(1.067,1.224,"D"),(.786,1.208,"D"),
       (.639,1.196,"T"),(.513,1.187,"T"),(.388,1.183,"L"),(.293,1.182,"n"),
       (.191,1.191,"n"),(.112,1.209,"n"),(.059,1.231,"n"),(.028,1.254,"n"),
       (.01,1.277,"n"),(.0,1.313,"n")]
    for a,b,n,col in ((.0,.188,12,"n"),(.188,.261,5,"n"),
               (.261,.277,2,"L"),(.277,1.363,19,"W"),(1.363,1.376,1,"I"),
               (1.376,3.065,18,"W"),(3.065,3.082,2,"I"),(3.082,4.282,16,"F"),
               (4.282,5.518,14,"W"),(5.518,5.53,1,"I"),(5.53,6.816,13,"F"),
               (6.816,6.832,1,"T"),(6.832,7.306,9,"q"),(7.306,7.32,2,"L")):
        p.extend([(y,trent_cowl(y),col) for y in interval(a,b,n)[1:]])
    p.extend([(7.32,.926,"M"),(7.303,.919,"S"),(7.156,.934,"S"),
       (6.825,.972,"G"),(6.391,1.013,"S"),(5.833,1.067,"G"),
       (5.326,1.087,"G"),(4.832,1.095,"D"),(4.019,1.142,"T"),
       (3.717,1.153,"D"),(3.199,1.189,"D"),(2.76,1.218,"D")])
    flow_skin(g,p,132,True)
    for y in (1.222,1.302,1.993,2.379):
        ring(g,"T",(.0,y,.0),AY,1.245,.005,94,6)
    for i,t in enumerate(circle(48)):
        c=meridian(7.315,.935,t)
        bead(g,"S",c,(.006,.006,.006),8,5)
    fit_pair("intake_common_nozzle",g)

def guide_vanes(root):
    g=sheet()
    stator_cascade(g,"D",(2.034,2.228),(2.073,2.248),.398,.613,.078,.019,-.044,.008,65)
    stator_cascade(g,"T",(2.235,2.582),(2.449,2.796),.649,1.229,-.147,.043,.052,.016,44)
    flow_skin(g,[(2.009,.004,"K"),(2.009,.398,"G"),(2.04,.404,"T"),
             (2.284,.399,"D"),(2.287,.607,"K"),(2.167,.61,"D"),
             (2.038,.612,"T"),(2.026,.618,"M"),(2.029,.635,"L"),
             (2.065,.645,"T"),(2.469,.66,"D"),(2.973,.704,"D"),
             (3.619,.729,"G"),(4.329,.754,"G"),(5.178,.743,"G"),
             (5.523,.701,"E"),(5.814,.675,"S"),(5.848,.665,"E"),
             (5.848,.652,"E"),(5.647,.664,"S"),(5.384,.67,"G"),
             (5.198,.671,"G")],96)
    stator_cascade(g,"G",(5.031,5.271),(5.141,5.326),.308,.678,.092,.032,.017,.015,21)
    flow_skin(g,[(5.006,.677,"K"),(5.009,.311,"G"),(5.523,.282,"S"),
             (5.83,.24,"E"),(6.122,.173,"S"),(6.296,.092,"S"),
             (6.366,.043,"E"),(6.374,.011,"S")],76)
    cylinder(g,"K",(.0,6.352,.0),(.0,6.374,.0),.011,20)
    for a in (0.,pi):
        sections=[]
        for t in fracs(8):
            r=.673+t*.54
            sec=[]
            for v in circle(24):
                u=.5-.5*cos(v)
                sec.append(meridian(2.62+2.994*u,r,a+.061*sin(v)))
            sections.append(sec)
        skin(g,"G",sections,True,False,True)
    fit_pair("bypass_stators",g)


def powerplant(root):
    inlet_and_nozzle(root)
    guide_vanes(root)


# Assembly: jet_furniture

def cowl_decal(g,col,y,angle,w,h,d=.004):
    rows=[]
    for p in interval(y-.5*w,y+.5*w,1+int(w*13)):
        heights=interval(-.5*h,.5*h,1+int(h*21))
        rows.append([outer_casing(p,angle+v/trent_cowl(p),d) for v in heights])
    skin(g,col,rows)


def reverse_markings(g,s):
    # Four closed pivot doors, the upper one split around the access pad.
    shape=[(3.113,.753),(4.028,.753),(4.238,.873),(4.238,1.386),
            (4.077,1.491),(3.122,1.491)]
    for sign in (1,-1):
        pts=[]
        for j,p in enumerate(shape):
            a,b=shape[j-1]
            c,d=p
            for t in fracs(14)[:-1]:
                v=lerp(b,d,t)
                theta=v if sign==1 else pi-v
                pts.append(outer_casing(lerp(a,c,t),s*theta,.004))
        tube(g,"I",pts,.006,6,True)
        for angle in (.862,1.412):
            r=angle if sign==1 else pi-angle
            cowl_decal(g,"n",3.384,s*r,.293,.033)
            cowl_decal(g,"L",3.993,s*r,.133,.024)
        for angle in (1.335,1.358):
            r=angle if sign==1 else pi-angle
            for a in (3.369,3.68):
                cowl_decal(g,"k",a,s*r,.144,.009,.005)
        r=.953 if sign==1 else pi-.953
        for y in (3.166,3.844,4.191):
            for offset in (0.,.019):
                bead(g,"I",outer_casing(y,s*(r+offset),.004),(.005,.006,.006),7,4)
    for y in (3.324,3.822):
        cowl_decal(g,"n",y,s*pi*.5,.192,.024)
    cowl_decal(g,"J",1.384,s*2.122,.017,1.004,.006)
    for y,a in ((1.244,2.054),(1.589,2.067)):
        p=outer_casing(y,a*s,.004)
        bead(g,"J",p,(.025,.038,.034),12,7)
        cowl_decal(g,"W",y,s*a,.021,.048,.03)
    for y,t,col in ((1.523,2.071,"J"),(1.788,2.093,"J"),(2.303,1.641,"T")):
        for poly in inscription("DANGER",.188,.041,.0,.111,.019):
            patch(g,col,[outer_casing(y+s*u,s*(t-v/trent_cowl(y)),.009) for u,v in poly])
    cowl_decal(g,"I",2.658,s*2.154,.389,.341,.005)
    cowl_decal(g,"K",2.658,s*2.154,.343,.257,.009)
    for i in range(5):
        cowl_decal(g,"G",2.54+.052*i,s*2.138,.016,.185,.011)
    for i,a in enumerate((1.482,1.654,1.802,1.983,2.095)):
        y=2.286-.062*i
        for j in (-1,1):
            cowl_decal(g,"D",y+.072*j,s*a,.039,.041,.006)
        for j in (-1,0,1):
            cowl_decal(g,"T",y+.088*j,s*(a-.031),.042,.009,.006)
    for y in (5.553,6.766):
        for t in interval(.299,2.948,27):
            bead(g,"I",outer_casing(y,s*t,.001),(.005,.007,.005),7,4)
    for y,angle in ((3.576,2.616),(5.681,.723),(4.817,1.572)):
        rim=[outer_casing(y+u,s*(angle+v/trent_cowl(y)),.004)
            for u,v in frame_samples(.197,.172,.027,5,4)]
        tube(g,"I",rim,.004,6,True)
        cowl_decal(g,"k",y,s*angle,.042,.038)


def door_furniture(root):
    g=sheet()
    for sign in (-1,1):
        reverse_markings(g,sign)
    for a in (.183,-.183,pi):
        tube(g,"I",[outer_casing(y,a,.005) for y in interval(1.369,6.77,68)],.005,6)
    for i in range(11):
        y=1.543+.429*i
        t=pi+.025*(-1 if i%2 else 1)
        cowl_decal(g,"k",y,t,.179,.078)
        cowl_decal(g,"T",y,t,.117,.039,.008)
    for t in (pi+.12,pi-.12):
        for y in (2.637,3.12,4.317,4.843):
            cowl_decal(g,"k",y,t,.041,.074,.006)
    for s in (1,-1):
        rows=[]
        angle=1.128*s
        for y,height,thickness in fair_profile([(1.548,.012,.007),(1.617,.066,.011),
                   (1.741,.153,.016),(1.913,.199,.019),(2.114,.209,.021),
                   (2.183,.142,.019),(2.216,.047,.013)],4):
            r=trent_cowl(y)
            row=[]
            for f,k in ((-.1,1.),(.45,.86),(.94,.593),(1.,.0),
                        (.94,-.593),(.45,-.86),(-.1,-1.)):
                row.append(trent_outer(y,r+f*height,angle+k*thickness))
            rows.append(row)
        skin(g,"F",rows,True,True,True)
        tube(g,"P",[row[3] for row in rows],.005,6)
    for side in (1,-1):
        a=2.612*side
        p=outer_casing(2.076,a)
        v=(sin(a),.216,cos(a))
        lathe(g,"P",p,v,[(-.015,.041),(.023,.084),(.048,.078),(.101,.039)],14,True)
        cylinder(g,"S",vec(p,v,.098),vec(p,v,.122),.021,10)
    p=outer_casing(2.854,pi)
    cylinder(g,"T",p,vec(p,AZ,-.132),.016,12,.012)
    fit_pair("cowl_access",g)

def suspension(y):
    # Upper line, lower line, greatest half breadth, percentage shoulder height.
    return spline([(.537,1.469,1.338,.091,.36),(.912,1.522,1.344,.198,.39),
        (1.453,1.601,1.38,.237,.445),(2.27,1.684,1.377,.259,.436),
        (3.08,1.742,1.356,.284,.513),(4.177,1.913,1.289,.288,.548),
        (4.63,2.142,1.241,.318,.55),(4.887,2.425,1.201,.358,.57),
        (5.133,2.569,1.148,.386,.61),(5.373,2.53,1.084,.409,.619),
        (6.418,2.321,.988,.365,.598),(6.875,2.263,.968,.329,.596),
        (7.16,2.147,1.023,.292,.631),(7.475,2.063,1.166,.254,.616),
        (8.41,1.967,1.39,.196,.567),(9.722,1.997,1.548,.103,.551),
        (10.666,2.056,1.673,.012,.55)],y)


def shroud(s,y,f,d=.0):
    hi,lo,w,ratio=suspension(y)
    u=clamp((y-4.185)/1.138)
    a=f-.5
    corr=abs(2.*a)**(2.48+u*.96)
    x=w*(1.-.126*max(.0,f-ratio))*sqrt(max(.0,1.-corr))
    z=lerp(lo,hi,f)
    if 4.887<y<7.16 and f<.15:
        # Tuck the pylon saddle between the outer cowl and the common
        # exhaust liner. Leave the upper profile and inspection ports alone.
        rise=spline([(4.887,.0),(5.373,.032),(5.856,.061),
                     (6.418,.052),(6.875,.029),(7.16,.0)],y)[0]
        z+=rise*(1.-ease(f/.15))
    return (s*(x+d),y,z)


def pylons(root):
    g=sheet()
    ys=schedule([(.537,13),(1.453,11),(3.08,15),(4.177,12),
            (4.887,7),(5.133,16),(6.418,18),(8.41,14),(10.666,0)])
    for s in (1,-1):
        for i in range(3):
            rows=[]
            for y in ys:
                lower=lerp(.108,.035,ease((y-5.741)/.707))
                upper=lerp(.812,.545,ease((y-4.297)/1.926))
                edges=(.0,lower,upper,1.)
                rows.append([shroud(s,y,v) for v in interval_cos(edges[i],edges[i+1],16)])
            k=len(g[2])
            skin(g,("L","P","F")[i],rows,False,s>0)
            if i==1:
                for j,y in enumerate(ys[:-1]):
                    if y>5.47:
                        g[2][k+16*j:k+16*(j+1)]=["e"]*16
        for y in (1.681,3.106,4.552,6.047,6.717):
            tube(g,"I",[shroud(s,y,f,.002) for f in interval(.084,.975,21)],.006,6)
        for y,f,width,height in ((5.112,.223,.109,.081),(6.261,.342,.141,.189),(6.986,.277,.081,.111)):
            row=[]
            for t in circle(32):
                y0=y+width*sin(t)
                hi,lo,w,r=suspension(y0)
                row.append(shroud(s,y0,f+height*cos(t)/(hi-lo),.004))
            tube(g,"T",row,.009,6,True)
            circles=[]
            for radius in (.006,.38,.72,.96):
                inside=[shroud(s,y+radius*width*sin(t),f+radius*height*cos(t)/
                    (suspension(y)[0]-suspension(y)[1]),.01) for t in circle(32)]
                circles.append(inside)
            skin(g,"n",circles,True,s<0)
            patch(g,"n",circles[0],s>0)
        edge=[shroud(s,y,.546,.005) for y in interval(5.937,9.691,21)]
        tube(g,"I",edge,.006,6)
        line=[shroud(s,4.19+u,.762-.215*u,.007) for u in fracs(21)]
        tube(g,"G",line,.019,9)
    fit_pair("wing_pylons",g)


def jet_furniture(root):
    door_furniture(root)
    pylons(root)


# Assembly: contact_patches

def contact_patches(root):
    for small in (False,True):
        r,w=(.525,.395) if small else (.7,.53)
        h=steering_axle() if small else main_height()
        wheel=tires_and_rim(r,w,small)
        source=None
        for s in (-1,1):
            if small:
                source=on_axle(root,"steering_tyre",wheel,source,(s*.355,NOSE_AXLE,h),s)
            else:
                for y in (MAIN_AXLE-.99,MAIN_AXLE+.99):
                    for k in (1,-1):
                        p=(s*(MAIN_HALF+k*.7),y,h)
                        source=on_axle(root,"main_tyre",wheel,source,p,s*k)


# Assembly: nose_running_gear

def steerable_leg(root):
    g=sheet()
    # Rectangular opening trimmed to the compound curvature of the chin.
    rim=access_hole()
    top=[(x,y,3.163) for x,y,z in rim]
    skin(g,"k",[rim,[vec(p,AZ,.06) for p in rim]],True,True,False,False)
    skin(g,"X",[[vec(p,AZ,.06) for p in rim],top],True,True,False,False)
    patch(g,"D",top,True)
    tube(g,"D",rim,.015,7,True)
    tube(g,"k",top,.032,8,True)
    for side in (1,-1):
        panels=[]
        for t in interval(.748,1.,10):
            panels.append([vec(chin_turn(side*u,lerp(.344,.51,t)),AZ,.012)
                         for u in interval(.034,.122,11)])
        skin(g,"P",panels,False,side>0)
        tube(g,"G",panels[0],.012,6)
        tube(g,"D",[row[0] for row in panels],.012,6)
        for y in (7.742,8.443,9.011):
            moulding(g,"L",(side*.591,y,1.955),(side*.591,y,3.066),.059,.066,.016,AY)
        for i in range(5):
            a=side*(.218+.053*i)
            pts=[(a,7.441,2.247),(a,7.553,2.528),(a,7.783,2.845),
                 (a,8.241,2.89),(a,8.922,2.777),(a,9.03,2.409)]
            tube(g,"T",pts,.013,8)
    finish(root,"nose_well",g)
    g=sheet()
    y=NOSE_AXLE
    h=steering_axle()
    axle=(.0,y,h)
    cylinder(g,"T",(-.325,y,h),(.325,y,h),.103,32)
    for s in (-1,1):
        lathe(g,"L",axle,(s,0.,0.),[(.039,.083),(.093,.12),(.119,.124),(.138,.108)],26,True)
    lathe(g,"k",axle,AZ,[(-.081,.091),(-.047,.121),(.0,.134),(.073,.125),
              (.15,.105),(.162,.084),(.304,.081)],33,True)
    p=(.0,y,1.103)
    cylinder(g,"H",vec(axle,AZ,.236),vec(p,AZ,.036),.079,29,.083)
    lathe(g,"k",p,AZ,[(-.031,.101),(-.022,.119),(.033,.123),(.068,.119),
              (.089,.115),(.109,.114),(.116,.094),(.164,.094),(.189,.11),
              (.496,.123),(.641,.142),(.738,.123),(1.578,.152)],32,True)
    for station,w,col in ((.029,.121,"O"),(.077,.118,"G"),(.201,.11,"T"),
                        (.296,.119,"L"),(.344,.121,"T"),(.422,.126,"L"),(.593,.142,"G")):
        ring(g,col,vec(p,AZ,station),AZ,w,.009,26,7)
    pivot_pin(g,(.0,y,2.667),1.158,.161)
    # Torque links and the steering jacks.
    for side in (-1,1):
        x=.091*side
        top=(x,8.289,1.402)
        knee=(x,8.647,1.218)
        foot=(x,8.27,.833)
        for a,b in ((top,knee),(knee,foot)):
            moulding(g,"P",a,b,.065,.079,.014)
            tube(g,"T",[vec(a,AX,.024*side),vec(b,AX,.024*side)],.009,8)
        pivot_pin(g,knee,.071,.053)
        pivot_pin(g,top,.081,.071)
        cylinder(g,"L",foot,(.0,8.207,.792),.036,14)
        ram(g,(side*.447,8.867,2.638),(side*.081,8.181,1.699),.057)
        ram(g,(side*.128,8.127,1.291),(side*.068,7.661,2.291),.043,"D",.477)
        valve=(side*.22,8.348,1.599)
        cylinder(g,"k",vec(valve,AZ,-.135),vec(valve,AZ,.231),.066,19,.054,.01)
        for v in (-.074,-.031,.097,.116):
            ring(g,"T",vec(valve,AZ,v),AZ,.062,.007,16,6)
        cylinder(g,"P",vec(valve,AZ,-.069),(.0,8.261,1.462),.077,14)
        path=[(side*.111,8.292,.63),(side*.129,8.312,.884),(side*.173,8.573,1.02),
              (side*.189,8.753,1.181),(side*.192,8.735,1.305),
              (side*.183,8.449,1.384),(side*.219,8.392,1.524)]
        tube(g,"K",fair_profile(path,4),.011,8)
        for t in (-.031,.031):
            tube(g,"D",fair_profile([(side*.216+t,8.36,1.663),
              (side*.261+t,8.286,1.894),(side*.187+t,8.199,2.114),
              (side*.143+t,8.217,2.391),(side*.178+t,8.23,2.693)],3),.011,7)
    for z in (1.293,1.389):
        cylinder(g,"L",(-.599,8.148,z),(.599,8.148,z),.026,14)
    for side in (-1,1):
        p=(side*.598,8.122,1.318)
        cylinder(g,"k",vec(p,AX,-side*.125),vec(p,AX,.056*side),.052,13)
        landing_lamp(g,p,.066)
        landing_lamp(g,(side*.285,8.109,1.394),.041)
    finish(root,"nose_leg",g)

def registration_doors(root):
    g=sheet()
    h=sheet()
    rim=[(7.369,.006),(8.383,.006),(8.392,.527),(8.37,.587),
         (8.334,.629),(8.266,.656),(8.18,.662),(7.552,.662),
         (7.496,.381),(7.371,.193)]
    for s in (-1,1):
        rows=[]
        for offset in (-.032,-.017,.0,.004):
            row=rounded_loop([nose_board(s,y,v,offset) for y,v in rim],.036,4)
            rows.append(row)
        skin(g,"P",rows,True,s<0,True,False)
        g[2][-1]="W"
        # Clip the red field inside the radiused bottom and aft door edges.
        stripe=[nose_board(s,y,v,.005) for y,v in ((7.708,.017),(8.361,.017),
                                                    (8.370,.265),(7.711,.265))]
        patch(h,"J",stripe,s<0)
        for word,x,z,w,d,color in [("LJ",8.019,.429,.575,.267,"U"),
                   ("NO",8.071,.181,.092,.047,"W"),("TOW",8.071,.112,.112,.047,"W")]:
            for face in inscription(word,w,d,.0,.132,.047):
                patch(h,color,[nose_board(s,x+s*u,z+v,.013) for u,v in face])
        pt=[(-.041,.0),(.012,-.018),(.012,-.006),(.064,-.006),
                       (.064,.006),(.012,.006),(.012,.017)]
        for cell in cut_contours([pt],.03):
            patch(h,"J",[nose_board(s,7.627-u,.145+v,.011) for u,v in cell],s>0)
        for u in interval(.091,.211,9):
            patch(h,"G",[nose_board(s,7.681+k,u+v,.011)
                for k,v in xy_outline(.0,.0,.016,.004,.001,2)],s<0)
        for y in (7.568,8.162):
            edge=nose_board(s,y,.621,-.028)
            block=(s*.493,y,1.975)
            moulding(g,"k",edge,block,.091,.047,.011)
            cylinder(g,"T",vec(edge,AY,-.051),vec(edge,AY,.051),.028,16)
            for offset in (-.051,.051):
                cylinder(g,"L",vec(edge,AY,offset),vec(edge,AY,offset*1.14),.019,10)
        pin=nose_board(s,7.636,.257,-.042)
        cylinder(g,"T",vec(pin,AY,-.074),vec(pin,AY,.074),.035,12)
        ram(g,pin,(.217*s,7.776,2.079),.024)
        for y in (7.585,7.959,8.327):
            a=nose_board(s,y,.603,-.034)
            b=nose_board(s,y,.054,-.034)
            moulding(g,"I",a,b,.031,.024,.007,AY)
    finish(root,"forward_gear_doors",g)
    print_mesh(root,"lj_ground_panels",h)


def nose_running_gear(root):
    steerable_leg(root)
    registration_doors(root)


# Assembly: main_running_bay

def main_gear_wells(root):
    for side in (-1,1):
        g=sheet()
        def p(x,y,t):
            sec=wing_stations(x)
            u=clamp((y-sec[0])/(sec[1]-sec[0]))
            low=xl_camber(sec,u)-xl_thickness(sec,u)
            high=low+.091+.926*xl_thickness(sec,u)
            return (side*x,y,lerp(low,high,t))
        xs=interval(4.281,5.882,18)
        ys=interval(28.518,30.817,26)
        upper=[[p(x,y,1.) for x in xs] for y in ys]
        skin(g,"k",upper,False,side>0)
        edges=[p(x,ys[0],.0) for x in xs[:-1]]
        edges.extend([p(xs[-1],y,.0) for y in ys[:-1]])
        edges.extend([p(x,ys[-1],.0) for x in xs[:0:-1]])
        edges.extend([p(xs[0],y,.0) for y in ys[:0:-1]])
        shadow=[(x-side*.006*(abs(x)-5.1),y-.007*(y-29.65),z+.042) for x,y,z in edges]
        skin(g,"T",[edges,shadow],True,side>0,False,False)
        end=[]
        for x,y,z in shadow:
            a,b,c=p(abs(x),y,1.)
            end.append((x,y,c))
        skin(g,"k",[shadow,end],True,side>0,False,False)
        tube(g,"G",edges,.014,8,True)
        for y in (28.594,29.012,29.477,30.009,30.419,30.733):
            a,b=p(4.286,y,.921),p(5.876,y,.921)
            moulding(g,"n",a,b,.058,.075,.012)
            for x in (4.313,5.849):
                moulding(g,"L",p(x,y,.052),p(x,y,1.),.056,.061,.011,AX)
        for i in range(5):
            y=28.681+i*.076
            coords=[p(x,y,.817) for x in interval(4.294,5.874,12)]
            tube(g,"D",coords,.017,7)
            for j in (3,9):
                ring(g,"M",coords[j],AX,.018,.007,11,5)
        # The larger inward-folding wheel doors close after extension.
        for y in (28.243,31.772):
            coords=[]
            for x in interval(1.506,4.043,14):
                coords.append(underwing(side*x,y,.012))
            tube(g,"D",coords,.011,7)
        for x in (1.506,3.695):
            coords=[]
            for y in interval(28.243,31.772,28):
                coords.append(underwing(side*x,y,.014))
            tube(g,"I",coords,.013,7)
        for y in (28.806,30.97):
            path=[underwing(side*x,y,.019) for x in interval(1.623,1.817,6)]
            tube(g,"T",path,.014,7)
        finish(root,"main_gear_bay",g)

def main_gear_covers(root):
    g=sheet()
    for side in (1,-1):
        rim=[(28.61,2.324),(29.313,2.196),(29.393,2.151),(29.393,1.675),
               (30.395,1.906),(30.19,3.632),(30.097,3.901),
               (28.869,3.796),(28.745,3.554),(28.602,2.481)]
        sets=[]
        for d in (-.061,-.017,.0):
            path=rounded_loop([mlg_cover(side,y,z,d) for y,z in rim],.065,5)
            sets.append(path)
        skin(g,"P",sets,True,side<0,True,False)
        g[2][-1]="F"
        tube(g,"n",sets[0],.014,7,True)
        for y in (28.896,29.265,29.612,30.032):
            low=2.433 if y<29.4 else 1.944
            z=3.672
            p=mlg_cover(side,y,low,-.079)
            q=mlg_cover(side,y,z,-.079)
            moulding(g,"I",p,q,.062,.081,.012,AX)
            for y1 in (low+.112,z-.112):
                p0=mlg_cover(side,y,y1,-.107)
                cylinder(g,"L",p0,vec(p0,AX,side*.06),.024,12)
        for y in (28.907,30.118):
            a=mlg_cover(side,y,3.762,-.047)
            b=mlg_cover(side,y,3.964,-.127)
            moulding(g,"L",a,b,.095,.158,.018,AY)
            pivot_pin(g,a,.171,.043,AY)
        a=mlg_cover(side,29.663,2.189,-.092)
        b=(5.431*side,30.119,2.577)
        ram(g,b,a,.05)
        pivot_pin(g,a,.156,.045,AY)
        for z in (3.269,3.613):
            tube(g,"I",[mlg_cover(side,y,z,.0) for y in interval(28.789,30.216,12)],.006,6)
    finish(root,"main_gear_doors",g)


def main_running_bay(root):
    main_gear_wells(root)
    main_gear_covers(root)


# Assembly: main_carriages

def bogie_frame(g):
    # Bearings, axle carrier and compensator links. The beam climbs over the
    # articulation point between the two pairs of brakes.
    stations=[(-1.151,.052,.044,.065),(-1.126,.111,.115,.006),
              (-1.053,.161,.171,.0),(-.927,.162,.166,.0),
              (-.828,.124,.14,.04),(-.624,.108,.117,.072),
              (-.294,.127,.144,.116),(-.169,.151,.174,.144),
              (.0,.155,.182,.155)]
    stations+=[(-y,w,h,z) for y,w,h,z in stations[-2::-1]]
    sections=[]
    for y,w,h,z in fair_profile(stations,3):
        sections.append([(w*sin(t),y,h*cos(t)+z) for t in circle(28)])
    skin(g,"k",sections,True,False,True)
    pivot_pin(g,(.0,.0,.184),.437,.123)
    ring(g,"T",(.2,.0,.184),AX,.104,.007,28,6)
    for direction in (1,-1):
        y=.99*direction
        cylinder(g,"T",(-.465,y,.0),(.465,y,.0),.108,28)
        for sign in (1,-1):
            h=sign
            p=(h*.186,y,.0)
            a=(h*.166,.771*direction,.006)
            b=(h*.114,.216*direction,.102)
            lathe(g,"k",p,(h,.0,.0),[(-.083,.152),(-.027,.173),(.012,.149),
                   (.022,.117),(.029,.117),(.071,.105),(.088,.125),
                   (.111,.137),(.124,.131)],24,True)
            for radius,col,k in ((.143,"L",-.017),(.114,"G",.024),(.121,"T",.116)):
                ring(g,col,vec(p,AX,k*h),AX,radius,.008,23,6)
            moulding(g,"T",a,b,.054,.084,.017)
            ram(g,(h*.246,.927*direction,-.108),(h*.169,.034*direction,.062),.034,"k",.644)
            for t in circle(7):
                u=Vector(p)+Vector((h*.021,.13*sin(t),.13*cos(t)))
                cylinder(g,"n",u,vec(u,AX,h*.013),.013,6)
            # Twin hydraulic lines with clamps and a flexible run to each brake.
            for j in (-1,1):
                coords=[(.273*sign,y+.101*j,.153),(.257*sign,y+.096*j,.201),
                   (.196*sign,y+.088*j,.228),(.164*sign,y*.67+.074*j,.236),
                   (.153*sign,y*.533+.069*j,.267),(.198*sign,y*.339+.046*j,.308),
                   (.178*sign,y*.251+.029*j,.41),(.152*sign,y*.218+.019*j,.466)]
                path=fair_profile(coords,3)
                tube(g,"K",path,.012,7)
                for k in (0,12,18):
                    cylinder(g,"k",path[k],path[k+1],.016,9)
        for sign in (1,-1):
            x=.062*sign
            a=(x,y,.133)
            b=(x,y+direction*.12,.29)
            c=(x,y+direction*.196,.297)
            moulding(g,"k",a,b,.042,.052,.01,AX)
            cylinder(g,"L",b,c,.026,12)
            d=(x,y+.202*direction,.195)
            cylinder(g,"T",c,d,.014,10)
        pivot_pin(g,(.0,y+.191*direction,.297),.206,.034)
    for sign in (1,-1):
        x=.061*sign
        a=(x,.204,.381)
        b=(x,.741,.198)
        ram(g,a,b,.044)
        moulding(g,"k",(x,.147,.217),a,.059,.042,.008)
        moulding(g,"T",(x,.826,.137),b,.066,.051,.01)
    pivot_pin(g,(.0,.207,.374),.251,.052)
    pivot_pin(g,(.0,.747,.194),.241,.05)


def four_wheel_trucks(root):
    g=sheet()
    bogie_frame(g)
    truck=finish(root,"articulated_bogie",g,(MAIN_HALF,MAIN_AXLE,main_height()))
    duplicate(root,truck,(-MAIN_HALF,MAIN_AXLE,main_height()))

def kingpin(s,z):
    return (s*MAIN_HALF,MAIN_AXLE-.091*(z-.868),z)


def pillar_boss(g,s,z,r,h,col):
    p=kingpin(s,z)
    lathe(g,col,p,(.0,-.091,1.),[(-h*.5,r*.913),(-h*.5+.012,r),
         (h*.5-.012,r),(h*.5,r*.913)],24,True)


def oleo(g,s):
    a=Vector(kingpin(s,.869))
    b=Vector(kingpin(s,4.113))
    axis=b-a
    for face in (-1,1):
        c=vec(a,AX,face*.161)
        d=vec(kingpin(s,1.139),AX,.084*face)
        moulding(g,"k",c,d,.086,.145,.024,AY)
        bead(g,"L",c,(.064,.157,.16),19,11)
    cylinder(g,"T",kingpin(s,1.051),kingpin(s,1.138),.142,28,.132,.012)
    cylinder(g,"H",kingpin(s,1.097),kingpin(s,1.922),.116,34)
    lathe(g,"k",a,axis,[(.927,.174),(.956,.183),(1.071,.183),
            (1.139,.148),(1.229,.16),(1.306,.166),(2.741,.155),
            (2.864,.19),(3.136,.196),(3.211,.168)],34,True)
    for z,r,h,col in ((1.123,.157,.053,"T"),(1.816,.178,.073,"G"),
            (1.888,.192,.044,"L"),(1.957,.188,.066,"L"),
            (2.147,.185,.078,"k"),(2.495,.178,.129,"k"),
            (2.841,.19,.076,"T"),(3.532,.192,.056,"L"),
            (3.637,.179,.068,"L"),(3.84,.208,.171,"k")):
        pillar_boss(g,s,z,r,h,col)
    pivot_pin(g,kingpin(s,4.136),.986,.161)
    for d in (1,-1):
        x=s*MAIN_HALF+.116*d
        p=(x,30.468,1.114)
        q=(x,30.789,1.469)
        t=(x,30.419,2.013)
        for u,v in ((p,q),(q,t)):
            moulding(g,"k",u,v,.082,.121,.019)
            tube(g,"L",[vec(u,AX,.043*d),vec(v,AX,.043*d)],.013,8)
        ram(g,(x,30.232,1.162),(x,30.113,2.343),.036)
        for j in (-1,1):
            u=.059*j
            route=[(x+.051*d,30.19+u,1.126),(x+.052*d,30.239+u,1.219),
               (x+.122*d,30.114+u,1.414),(x+.133*d,30.106+u,1.677),
               (x+.103*d,30.246+u,1.812),(x+.098*d,30.271+u,2.024),
               (x+.086*d,30.218+u,2.239),(x+.082*d,30.07+u,3.271),
               (x+.118*d,30.064+u,3.913)]
            tube(g,"Q",fair_profile(route,5),.015,8)
            for i in (0,4,6):
                r=route[i]
                cylinder(g,"k",vec(r,AZ,-.021),vec(r,AZ,.023),.021,10)
    for y,z,r in ((30.469,1.114,.06),(30.789,1.469,.07),(30.417,2.013,.076)):
        pivot_pin(g,(s*MAIN_HALF,y,z),.36,r)
    # Inboard folding side stay and articulated drag brace.
    A=(s*5.258,30.244,2.044)
    B=(s*4.662,30.159,2.852)
    C=(s*3.731,30.032,3.667)
    D=(s*4.767,29.643,3.302)
    for u,v,r in ((A,B,.087),(B,C,.093),(B,D,.047)):
        cylinder(g,"k",u,v,r,20,r*.936,.009)
        for k in (.07,.93):
            ring(g,"L",blend(u,v,k),Vector(v)-Vector(u),r,.01,18,7)
    for p in (B,C,D):
        pivot_pin(g,p,.236,.081,AY)
    ram(g,(s*5.223,30.096,3.65),D,.064)
    ram(g,(s*5.192,29.983,3.308),(s*4.498,30.097,3.033),.048,"T",.508)
    p=(s*5.336,30.051,2.963)
    q=(s*4.772,28.684,3.89)
    ram(g,p,q,.078)
    pivot_pin(g,p,.329,.076)
    pivot_pin(g,q,.209,.074)


def main_gear_struts(root):
    g=sheet()
    for side in (-1,1):
        oleo(g,side)
    finish(root,"telescopic_oleos",g)


def main_carriages(root):
    four_wheel_trucks(root)
    main_gear_struts(root)


# Assembly: fuselage_access

def blade_aerial(g,pos,height,chord,rake,tip,direction,col):
    x,y,z=pos
    rows=[]
    contour=interval_cos(.0,1.,14)
    for t in schedule([(.0,4),(.117,6),(.892,5),(1.,0)]):
        a=y+lerp(-chord*.5,rake,t)
        w=lerp(chord,tip,t)*(1.-.171*ease((t-.939)/.061))
        thickness=(.021+.023*(1.-ease(t/.124)))*(1.-.724*ease((t-.91)/.09))
        outline=[(x+thickness*foil_lens(u),a+w*u,z+direction*t*height)
                 for u in contour]
        outline.extend([(x-thickness*foil_lens(u),a+w*u,z+direction*t*height)
                 for u in contour[:0:-1]])
        rows.append(outline)
    skin(g,col,rows,True,direction<0,True)
    bead(g,"P",pos,(.093,chord*.632,.027),22,8)


def dorsal_antennas(root):
    g=sheet()
    for y,h,w,r,c in ((18.314,.43,.249,.186,"F"),(35.198,.414,.256,.197,"F"),
                (38.539,.248,.188,.084,"P")):
        z=shell_shape(y)[2]+.002
        blade_aerial(g,(.0,y,z),h,w,r,w*.209,1,c)
    for y,w,h in ((36.947,.212,.26),(16.183,.18,.187)):
        z=underwing(.0,y)[2] if y>17. else BELLY
        blade_aerial(g,(.0,y,z),h,w,.086,.046,-1,"F")
    for y,w,h,c in ((16.311,.118,.078,"r"),(16.724,.071,.051,"M"),
             (34.579,.046,.03,"P"),(35.657,.056,.034,"P"),
             (14.287,.079,.038,"P")):
        z=shell_shape(y)[2]
        cylinder(g,"P",(.0,y,z-.019),(.0,y,z+.021),w,24,w*.977,.003)
        if c=="r":
            ring(g,"M",(.0,y,z+.021),AZ,w*.759,.01,24,6)
        bead(g,c,(.0,y,z+.024),(w*.681,w*.79,h*.836),20,8)
    for s in (-1,1):
        for x,y in ((.483,16.193),(.471,17.215),(.562,34.312)):
            z=shell_shape(y)[2]-.009-.047*x*x
            cylinder(g,"I",(s*x,y,z-.021),(s*x,y,z+.015),.051,16)
            bead(g,"F",(s*x,y,z+.014),(.045,.061,.016),13,6)
        for y in (13.038,13.526,14.619):
            z=2.497
            bead(g,"P",(.438*s,y,z),(.068,.211,.028),17,7)
        # Small ventral fairings just aft of the gear.
        for y in (34.691,36.122):
            rows=[]
            for t,a,b,c in ((.0,.132,.0,.021),(.364,.203,.085,.031),
                           (.864,.227,.166,.05),(1.,.218,.161,.066)):
                pts=[]
                for u,v in roundrect(a,c,.012,3):
                    x=s*1.617+u
                    pts.append(underwing(x,y+t*.294,b+v))
                rows.append(pts[::-1])
            skin(g,"P",rows,True,False,True)
            patch(g,"D",[vec(p,AY,.005) for p in rows[-1]][::-1],True)
    finish(root,"aerials",g)

def lower_hold(root):
    g=sheet()
    s=-1
    # Right-side lower hold and adjacent bulk access, both closed.
    for i,(y,z,w,h) in enumerate(((42.67,3.128,2.78,1.68),(45.65,3.128,1.07,1.11))):
        seal="I" if not i else "U"
        for delta,col,rad in ((.047,seal,.009),(.0,"P" if not i else "N",.005)):
            loop=frame_samples(w+delta,h+delta,.09,31,7)
            pts=[hull_skin(s,y+u,z+h*.5+v,.019) for u,v in loop]
            tube(g,col,pts,rad,6,True)
        if not i:
            decal(g,"I",s,y,z+h+.03,w+.074,.041,.018)
            for j,t in enumerate(interval(y-1.29,y+1.29,21)):
                x,p,q=hull_skin(s,t,z+h+.058,.022)
                cylinder(g,"P" if j%2 else "L",(x,p-.052,q),(x,p+.052,q),.031,11)
                if j%2:
                    decal(g,"I",s,t,z+h+.138,.031,.087,.014)
                    decal(g,"D",s,t,z+h+.157,.018,.031,.017)
        py=y-.388*w
        pz=z+.357*h
        loop=frame_samples(.274,.301,.021,7,4)
        tube(g,seal,[hull_skin(s,py+u,pz+v,.027) for u,v in loop],.008,6,True)
        decal(g,"D",s,py,pz,.143,.054,.031)
        decal(g,"T",s,py,pz+.051,.143,.015,.029)
        for j in range(4):
            decal(g,"I",s,py+.252,pz+.049-j*.024,.134-j*.009,.007,.024)
    for y,z,w,h in ((40.887,3.578,.438,.247),(40.807,4.289,.259,.245),
                    (41.638,3.978,.195,.325)):
        side_bead(g,"I",s,y,z,w,h,.036,.006)
        decal(g,"n",s,y,z,.1,.041)
    for side in (-1,1):
        for i in range(6):
            y=17.527+.141*i
            decal(g,"n",side,y,4.217,.047,.013,.006)
        for y in (11.16,12.147):
            for j in range(6):
                decal(g,"P",side,y,4.503+.038*j,.289,.01,.006)
        pts=[]
        for y in interval(8.221,42.409,227):
            z=shell_shape(y)[1]+.01
            pts.append(hull_skin(side,y,z,.008))
        tube(g,"I",pts,.005,5)
    finish(root,"lower_hold_access",g)


def fuselage_access(root):
    dorsal_antennas(root)
    lower_hold(root)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Keep the eyes and smile under clear paint, separate from the low cockpit glazing.
    # Use satin primer for the raised door structure and bright rails on the cargo deck.
    apply_finishes(root, [
        layer("W", "paint", .047, .31, .301, coat=(.582,.131), pitch=3.997),
        layer("F P", "paint", .076, .369, .298, coat=(.465,.158), pitch=2.737),
        layer("U B N j p o d1 d2 d3 d4", "paint", .106, .295, .264, coat=(.578,.131), pitch=3.143),
        layer("m y f", "paint", .079, .306, .249, coat=(.518,.137), pitch=2.376),
        layer("V", "glass", .43, .087, coat=(.672,.052)),
        layer("C v", "glass", .399, .115, coat=(.608,.068)),
        layer("w", "glass", .283, .099, coat=(.642,.053)),
        layer("Z X a2 a4", "paint", .109, .595, .343, coat=(.191,.249)),
        layer("a1", "alloy", .464, .677, .39, pitch=1.611),
        layer("a3 L", "alloy", .82, .468, .379, pitch=.98),
        layer("a5 K D I", "trim", .048, .733),
        layer("a6", "alloy", .617, .622, .538),
        layer("a7", "satin", .07, .936, .599, pitch=.531),
        layer("k O Y", "paint", .138, .469, .354, coat=(.265,.214)),
        layer("M n", "alloy", .92, .324, .377, pitch=.936),
        layer("T t", "alloy", .781, .45, .364, pitch=.61),
        layer("i u", "alloy", .879, .389, .352),
        layer("G", "satin", .263, .672, .316),
        layer("E q", "temper", .771, .541, .56, pitch=1.241),
        layer("S e", "temper", .839, .494, .607, pitch=.93),
        layer("H", "chrome", .968, .124),
        layer("R", "rubber", .013, .833, .648, colour="28292b"),
        layer("Q", "rubber", .011, .854, .799, colour="36383a"),
    ])
