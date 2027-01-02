# Studio construction tools. Each part uses an indexed mesh and a local palette.
# Distances in metres. Longitudinal dimensions below are stations aft of the nose.
from math import sin, cos, tan, acos, asin, atan2, floor, radians, pi, sqrt, exp
from mathutils import Vector, Quaternion

ZERO = (0., 0., 0.)
AX = (1., 0., 0.)
AY = (0., 1., 0.)
AZ = (0., 0., 1.)
OFFSET = 19.45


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


def centre_patch(g, col, boundary, reverse=False, smooth=False):
    # Close the small convex centre of a curved panel with radial
    # triangles. Long straight sections must keep every sampled vertex.
    first = len(g[0])
    count = len(boundary)
    middle = first + count
    g[0].extend(boundary)
    g[0].append(sum((Vector(p) for p in boundary), Vector(ZERO))/count)
    for i in range(count):
        a, b = first+i, first+(i+1)%count
        g[1].append((a,middle,b) if reverse else (a,b,middle))
    g[2].extend([col]*count)
    g[3].extend([smooth]*count)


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


def rubber_tyre(g,r,w,hinge):
    # Axial and radial coordinates as fractions of the half-width and radius.
    # Keep the loaded contact patch tangent to the apron while it sweeps
    # about the trunnion. A completely flat cut would dip below ground.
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
            y = -z*r*sin(a)
            v = max(-.961*r+hinge-sqrt(hinge*hinge-y*y),u)
            bulge = 1.+.038*ease((-u/r-.782)/.129)
            row.append((.5*w*x*bulge,y,v))
        rows.append(row)
    start = len(g[2])
    skin(g,"R",rows,True)
    g[2][start:] = [c for x,z,c in profile[:-1] for i in angles]
    # A narrow bead around the shoulder and two moulding rings on the sidewall.
    ring(g,"R",(w*.485,0.,0.),AX,.89*r,r*.0047,68,4)
    ring(g,"Q",(w*.492,0.,0.),AX,.766*r,r*.004,58,5)
    ring(g,"R",(w*.474,0.,0.),AX,.857*r,r*.005,58,5)


def pressed_web(g,r,w,small):
    # Each sector surrounds a true radial ventilation slot. The perforated
    # face turns back into the wheel rather than using a painted proxy hole.
    count=14 if small else 18
    for theta in circle(count):
        loops=[]
        for scale,depth,rim in ((1.,.0,True),(1.092,.0,False),(1.026,-.002,False),
                                (1.,-.007,False),(.967,-.023,False),(.951,-.051,False)):
            pts=[]
            for t in circle(24):
                a,b=cos(t),sin(t)
                if rim:
                    q=1./max(abs(a),abs(b))
                    h=.346+.13*a*q
                    v=theta+(pi/count)*b*q
                else:
                    q=scale*(abs(a)**4+abs(b)**4)**(-.25)
                    h=.346+.091*a*q
                    v=theta+.421*(pi/count)*b*q
                face=w*(.331+.047*((h-.337)/.133)**2)
                pts.append((face+depth,-r*h*sin(v),r*h*cos(v)))
            loops.append(pts)
        skin(g,"n",loops[:3],True)
        skin(g,"T",loops[2:4],True)
        skin(g,"G",loops[3:],True)


def wheel_hub(g,r,w,small):
    body=[(-.433,.131),(-.422,.347),(-.386,.414),(-.364,.499),(-.33,.541),
          (.336,.541),(.396,.557),(.419,.558),(.428,.546),(.426,.528),
          (.415,.511),(.389,.502),(.38,.476)]
    lathe(g,"S" if not small else "l",ZERO,AX,[(w*x,r*h) for x,h in body[:5]],68)
    lathe(g,"l",ZERO,AX,[(w*x,r*h) for x,h in body[4:]],68)
    cylinder(g,"K",(.114*w,.0,.0),(.145*w,.0,.0),r*.499,68)
    pressed_web(g,r,w,small)
    for h,x,col,size in ((.536,.426,"L",.008),(.517,.42,"P",.006),(.484,.389,"L",.008),
                (.461,.376,"n",.004),(.217,.366,"T",.009)):
        ring(g,col,(x*w,.0,.0),AX,h*r,r*size,54,7)
    cylinder(g,"G",(-.437*w,.0,.0),(.34*w,.0,.0),r*.216,48,chamfer=.008)
    cylinder(g,"k",(.311*w,.0,.0),(.393*w,.0,.0),r*.219,44,r*.191,.005)
    cylinder(g,"n",(.364*w,.0,.0),(.456*w,.0,.0),r*.163,48,r*.153,.004)
    cylinder(g,"W",(.448*w,.0,.0),(.472*w,.0,.0),r*.147,44,r*.142,.004)
    cylinder(g,"I",(.469*w,.0,.0),(.474*w,.0,.0),r*.042,24)
    for j,u in enumerate(circle(8 if small else 12)):
        y,z=-.193*r*sin(u),.193*r*cos(u)
        cylinder(g,"G",(.351*w,y,z),(.392*w,y,z),r*.031,16,r*.028)
        cylinder(g,"L",(.388*w,y,z),(.424*w,y,z),r*.025,6)
        cylinder(g,"T",(.422*w,y,z),(.431*w,y,z),r*.014,12)
        if j%6==2:
            a=Vector((.421*w,-.511*r*sin(u),.511*r*cos(u)))
            b=Vector((.432*w,-.586*r*sin(u),.586*r*cos(u)))
            moulding(g,"J",a,b,.012,.031,.003,AX)
    grip=(.074 if small else .084)*r
    cylinder(g,"G",(-.526*w,0.,0.),(-.344*w,0.,0.),r*.375,48,r*.403,.012)
    if not small:
        ring(g,"G",(-.396*w,.0,.0),AX,.453*r,.008,40,7)
    for v in circle(9 if small else 11):
        y,z=-.297*r*sin(v),.297*r*cos(v)
        cylinder(g,"T",(-.597*w,y,z),(-.476*w,y,z),grip,14,grip,.009)
        cylinder(g,"L",(-.604*w,y,z),(-.593*w,y,z),grip*.68,10)
        cylinder(g,"S",(-.61*w,y,z),(-.598*w,y,z),grip*.32,6)
    ring(g,"M",(-.534*w,0.,0.),AX,.175*r,.01,36,6)


def tires_and_rim(r,w,small=False):
    assembly = sheet()
    rubber_tyre(assembly,r,w,nose_hinge()[2] if small else main_centre()[2])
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
    if ch=="I":
        return .217,[[(.0,.0),(.217,.0),(.217,1.),(0.,1.)]]
    if ch=="M":
        return 1.064,[[(0.,0.),(.19,.0),(.19,.746),(.434,.0),(.624,.0),(.873,.746),
                       (.873,.0),(1.064,.0),(1.064,1.),(.753,1.),(.534,.307),(.309,1.),(0.,1.)]]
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
    if ch=="V":
        return .964,[[(0.,1.),(.234,1.),(.483,.258),(.741,1.),(.964,1.),(.609,0.),(.361,0.)]]
    if ch=="-":
        return .429,[[(0.,.349),(.429,.349),(.429,.506),(0.,.506)]]
    if ch=="1":
        return .452,[[(0.,.648),(.244,.771),(.244,0.),(.452,0.),(.452,1.),(.266,1.),(.199,.921),(0.,.835)]]
    if ch=="3":
        a=bezier2((.011,.738),(.041,.96),(.22,1.017),(.378,1.017))
        a.extend(bezier2(a[-1],(.597,1.017),(.739,.907),(.739,.737))[1:])
        a.extend(bezier2(a[-1],(.739,.642),(.698,.566),(.593,.532))[1:])
        a.extend(bezier2(a[-1],(.708,.495),(.769,.411),(.769,.287))[1:])
        a.extend(bezier2(a[-1],(.769,.112),(.616,-.018),(.381,-.018))[1:])
        a.extend(bezier2(a[-1],(.154,-.018),(.017,.089),(.0,.281))[1:])
        a.append((.202,.281))
        a.extend(bezier2(a[-1],(.223,.184),(.292,.157),(.382,.157))[1:])
        a.extend(bezier2(a[-1],(.486,.157),(.551,.213),(.551,.307))[1:])
        a.extend(bezier2(a[-1],(.551,.405),(.475,.451),(.276,.441))[1:])
        a.append((.276,.61))
        a.extend(bezier2(a[-1],(.45,.597),(.531,.635),(.531,.721))[1:])
        a.extend(bezier2(a[-1],(.531,.796),(.47,.849),(.371,.849))[1:])
        a.extend(bezier2(a[-1],(.299,.849),(.247,.825),(.212,.738))[1:])
        return .769,[a]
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
    # Fine servicing marks stand in for unreadable maintenance stencils.
    # Only the line spacing and type colour have a photographic basis.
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


def timed(obj,a,b):
    if a>0. and b<1.:
        obj["sequence"]=[0.,0.,a,0.,b,1.,1.,1.]
    elif a>0.:
        obj["sequence"]=[0.,0.,a,0.,1.,1.]
    else:
        obj["sequence"]=[0.,0.,b,1.,1.,1.]
    return obj


def shell_form(y):
    # Horn, roof, max half-breadth, round of bilge, lower half-breadth,
    # sheer chine and keel. The planing step is a jump in the last two.
    return spline([
        (0.,3.807,.018,3.791,.003,3.777,3.775),
        (.017,3.892,.162,3.791,.048,3.694,3.692),
        (.062,3.982,.291,3.797,.108,3.584,3.582),
        (.142,4.071,.413,3.804,.156,3.502,3.499),
        (.264,4.151,.518,3.818,.181,3.433,3.431),
        (.411,4.221,.586,3.837,.196,3.396,3.392),
        (.563,4.274,.644,3.853,.198,3.376,3.371),
        (.671,4.308,.684,3.858,.187,3.353,3.35),
        (.757,4.331,.721,3.859,.153,3.304,3.294),
        (.833,4.348,.746,3.86,.115,3.168,3.162),
        (.902,4.364,.767,3.86,.089,2.943,2.938),
        (.952,4.382,.793,3.86,.061,2.736,2.735),
        (1.014,4.401,.814,3.86,.075,2.63,2.624),
        (1.185,4.45,.865,3.859,.221,2.566,2.335),
        (1.47,4.538,.939,3.862,.449,2.455,2.065),
        (1.88,4.657,1.022,3.893,.677,2.298,1.743),
        (2.42,4.806,1.116,3.941,.856,2.126,1.402),
        (2.834,4.918,1.185,3.963,.973,2.011,1.182),
        (3.017,4.966,1.21,3.971,1.018,1.963,1.092),
        (3.237,5.115,1.243,3.978,1.063,1.915,.998),
        (3.775,5.591,1.323,3.984,1.154,1.799,.812),
        (4.06,5.723,1.363,3.99,1.19,1.748,.741),
        (4.36,5.783,1.409,3.996,1.233,1.695,.692),
        (4.95,5.819,1.481,4.001,1.313,1.615,.611),
        (5.71,5.809,1.55,4.004,1.405,1.521,.526),
        (6.87,5.759,1.63,4.009,1.498,1.423,.481),
        (8.63,5.679,1.683,4.014,1.58,1.35,.457),
        (10.99,5.63,1.7,4.022,1.601,1.314,.473),
        (13.62,5.624,1.687,4.038,1.592,1.27,.493),
        (15.59,5.593,1.621,4.031,1.534,1.184,.51),
        (17.52,5.53,1.605,4.022,1.507,1.311,.53),
        (20.39,5.34,1.591,4.024,1.479,1.888,1.04),
        (22.76,5.242,1.536,4.056,1.42,2.14,1.48),
        (25.32,5.199,1.389,4.129,1.28,2.21,1.617),
        (29.23,5.159,1.127,4.248,1.003,2.323,1.805),
        (32.19,5.133,.901,4.349,.785,2.394,1.93),
        (34.49,5.111,.686,4.514,.596,2.48,2.016),
        (34.81,5.104,.659,4.55,.499,2.502,2.066),
        (34.977,5.097,.64,4.575,.385,2.559,2.193),
        (35.062,5.091,.626,4.596,.304,2.767,2.52),
        (35.15,5.085,.61,4.617,.246,3.331,2.91),
        (35.258,5.075,.587,4.638,.168,3.859,3.478),
        (35.412,5.053,.56,4.657,.146,4.076,3.969),
        (35.561,5.023,.521,4.658,.137,4.167,4.089),
        (35.79,4.997,.438,4.66,.121,4.232,4.168),
        (35.969,4.947,.332,4.659,.091,4.308,4.27),
        (36.116,4.851,.217,4.659,.063,4.44,4.41),
        (36.176,4.75,.117,4.659,.034,4.543,4.525),
        (36.196,4.673,.016,4.659,.004,4.644,4.642)
    ],y)


def hull_form(y,rear=False):
    top,w,d,c,h,k=shell_form(y)
    if rear or y>15.59:
        h,k=spline([
            (15.59,1.511,.796),(16.563,1.66,.85),(18.77,1.985,1.013),
            (20.16,2.191,1.181),(22.137,2.453,1.406),(23.571,2.641,1.571),
            (25.182,2.773,1.739),(26.2,2.809,1.848)
        ],y) if y<26.2 else (h,k)
    if 26.2<=y<35.561:
        h,k=spline([
            (26.2,2.809,1.848),(29.23,2.846,2.192),(32.19,2.852,2.502),
            (34.49,2.843,2.737),(34.64,2.911,2.746),(34.817,3.158,2.803),
            (34.974,3.523,3.122),(35.15,3.841,3.61),(35.26,3.978,3.818),
            (35.412,4.109,3.998),(35.561,4.167,4.089)
        ],y)
    # The nose fairing broadens before its undercut sweeps up into the bow.
    w+=spline([(0.,0.),(.056,.025),(.26,.084),(.61,.142),(.89,.139),(1.27,.119),(2.31,.051),(3.68,0.)],y)[0]
    if y<=.757:
        h=k+.0004
        c=.00036
    elif y<.952:
        c=.00036
        h=k+.0004
    if .952<=y<13.62:
        c=spline([(.952,.00036),(1.014,.011),(1.185,.15),(1.47,.282),(1.88,.392),
            (2.42,.505),(2.83,.587),(3.775,.707),(4.95,.829),(6.87,1.029),
            (8.63,1.25),(10.99,1.49),(13.62,1.592)],y)[0]
    return top,w,d,c,h,k


def hull_power(y):
    return 2.+.48*ease((1.52-y)/.82)+.29*ease((y-1.)/5.)-.25*ease((y-29.)/5.)+.13*exp(-((y-3.88)/.91)**2)


def breadth(sec,y,z):
    top,w,d,c,h,k=sec
    if z>=d:
        e=hull_power(y)
        return w*max(0.,1.-clamp((z-d)/(top-d))**e)**(1./e)
    f=clamp((d-z)/(d-h))
    e=2.+.31*exp(-((y-1.307)/.565)**2)+.53*ease((y-1.35)/1.79)*ease((35.7-y)/.9)
    flare=ease((2.359-y)/1.134)+ease((y-35.07)/.41)
    b=1.-(1.-f**e)**(1./e)
    v=lerp(f*f,b,clamp(flare))
    rake=ease((y-1.7)/1.39)*ease((11.1-y)/4.4)
    v=lerp(v,f*f*f*f,rake)
    power=2.051
    hull=1.-(1.-f**power)**.494
    ramp=ease((y-1.07)/1.04)
    hull=lerp(hull,f**2.67,ramp)
    v=lerp(v,hull,ease((y-.32)/.51)*ease((2.77-y)/.995))
    x=lerp(w,c,v)
    if .671<y<1.88:
        # Fair the transverse bow stem into the overhanging weather radome.
        # Its narrower stem section continues below the radome shoulder.
        size=spline([(.671,.018),(.757,.12),(.838,.31),(.899,.41),(.977,.559),
                     (1.11,.708),(1.247,.835),(1.414,.918),(1.88,1.)],y)[0]
        stem=lerp(c,w*size,(1.-f**2.417)**.51)
        rim=spline([(.671,3.35),(.757,3.328),(.833,3.311),(.917,3.302),(1.4,3.224)],y)[0]
        roundness=clamp((d-z)/(d-rim))
        cap=w*(1.-roundness**2.051)**.494
        width=.136*ease((1.88-y)/.683)*ease((d-z)/.286)*ease((z-h)/.293)
        join=width*max(0.,1.-abs(stem-cap)/max(width,.0001))**2*.25
        x=lerp(x,max(stem,cap)+join,ease((y-.671)/.109)*ease((1.88-y)/.47))
    return x


def chine(side,y,z,d=.0):
    return (side*(breadth(hull_form(y),y,z)+d),y,z)


def upper_section(sec,y,u,side):
    top,w,d,c,h,k=sec
    z=d+(top-d)*cos(pi*.5*u) if u<=1. else d+(h-d)*sin(pi*.5*(u-1.))
    return (side*breadth(sec,y,z),y,z)


def bottom_height(sec,x,y):
    top,w,d,c,h,k=sec
    f=clamp(abs(x)/c)
    vee=.054-.098*ease((y-1.06)/1.08)*ease((9.18-y)/3.)
    return lerp(k,h,f+vee*sin(pi*f)*ease((y-.89)/.28)*ease((35.1-y)/3.))


def btm(x,y,rear=False):
    return bottom_height(hull_form(y,rear),x,y)


def buttock(side,x,y,off=.0):
    return side*x,y,btm(x,y)+off


def forewell():
    return (4.125,6.784,.524)


def tank_doors():
    return [(12.43,13.898,.298,1.18),(14.027,15.495,.298,1.18)]


def hull_stations():
    return schedule([(0.,6),(.06,9),(.264,8),(.563,5),(.757,7),(.833,7),(.902,9),(.952,7),(1.014,12),(1.185,6),(1.32,7),(1.47,10),(1.835,2),(1.88,15),(2.834,9),(3.017,13),(3.237,21),(3.775,13),(4.125,7),(4.36,16),(4.94,8),(5.71,9),(6.784,6),(7.64,7),(8.7,12),(10.38,8),(10.55,9),(10.739,8),(10.891,10),(12.43,7),(13.898,2),(14.027,8),(15.495,4),(15.59,10),(17.52,15),(22.76,20),(29.23,19),(34.49,5),(34.64,10),(34.977,4),(35.062,5),(35.15,7),(35.412,8),(35.969,6),(36.176,5),(36.196,0)])


def rail_profile(y):
    # Height of the external spray deflector, outboard edge and underside.
    return spline([
        (.989,2.675,.084,.015),(1.017,2.746,.323,.032),
        (1.053,2.828,.487,.091),(1.115,2.896,.58,.17),
        (1.32,2.856,.683,.359),(1.47,2.784,.771,.451),
        (1.835,2.678,.93,.603),
        (2.946,2.471,1.132,.949),(4.45,2.308,1.339,1.211),(6.,2.172,1.492,1.386),
        (8.7,2.035,1.682,1.615),(10.38,1.993,1.748,1.705),
        (10.55,1.987,1.753,1.707),(10.739,1.982,1.72,1.687),(10.891,1.974,1.67,1.638)
    ],y)

def rail_program(y,sec):
    high,w,k=rail_profile(y)
    body=sec[3]
    ratio=ease((y-1.014)/1.145)*ease((10.891-y)/.476)
    # Oilcan-free bow loft. The ledge grows from a smooth nose into a
    # rolled edge and returns under itself before the first step.
    width=max(body+.014,k)
    return high,max(w,breadth(sec,y,high)+.051),lerp(body,width,ratio),ratio


def hull_edge(sec,y,side):
    top,w,d,c,h,k=sec
    pts=[upper_section(sec,y,t,side) for t in interval(0.,1.,57)]
    z0=lerp(h,d,.568)
    for z in interval(d,z0,19)[1:]:
        pts.append((side*breadth(sec,y,z),y,z))
    high,x,k,s=rail_program(y,sec)
    ctrl=[]
    if s>.0:
        for z in interval(z0,high+.052,12)[1:]:
            ctrl.append((breadth(sec,y,z),z))
        minx=breadth(sec,y,high)
        k0=max(c+.014,rail_profile(y)[2])
        dy=high-h
        ctrl+= [
            (minx+.004,high+.026),(minx+.012,high+.012),
            (lerp(minx,x,.421),high+.007),(x-.037,high+.009),
            (x-.009,high+.003),(x,high),(x+.004,high-.015),(x+.003,high-.033),
            (x-.003,high-.049),(x-.016,high-.065),(x-.038,high-.073),
            (x-.052,high-.082),(x-.062,high-.113)]
        # Preset tangent at the rail foot. The return radius is explicit.
        for u in interval(0.,1.,8)[1:]:
            z=lerp(high-.113,h+.042,u)
            v=lerp(x-.062,k0+.012,u)+.019*sin(pi*u)
            ctrl.append((v,z))
        ctrl.extend([(k0+.009,h+.017),(k0+.004,h+.006),(k0,h)])
    for i in range(35):
        z=h+(z0-h)*(1.-(i+1)/35.)**1.84
        v=breadth(sec,y,z)
        if s>.0:
            z=lerp(z,ctrl[i][1],s)
            surface=breadth(sec,y,z)
            v=surface+s*(ctrl[i][0]-breadth(sec,y,ctrl[i][1]))
        pts.append((side*v,y,z))
    return pts


def wrap_slot(g,side,x0,x1,y0,y1,roof,col="h"):
    # A rebated lower edge and a continuous inner wall around the opening.
    xy=[]
    for x in interval(x0,x1,18)[:-1]:
        xy.append((x,y0))
    for y in interval(y0,y1,26)[:-1]:
        xy.append((x1,y))
    for x in interval(x1,x0,18)[:-1]:
        xy.append((x,y1))
    for y in interval(y1,y0,26)[:-1]:
        xy.append((x0,y))
    floor=[buttock(side,x,y) for x,y in xy]
    shoulder=[vec(p,AZ,.055) for p in floor]
    head=[(side*x,y,roof) for x,y in xy]
    skin(g,"m",[floor,shoulder],True,side>0)
    skin(g,col,[shoulder,head],True,side>0)
    patch(g,col,head,side>0)
    tube(g,"K",[vec(p,AZ,.018) for p in floor],.011,7,True)


def door_sheet(g,side,x0,x1,a,b,t,liner):
    # Outside follows the chine curvature. The rolled perimeter is visible
    # when the door opens.
    border=[]
    lower=[]
    upper=[]
    for y in interval(a,b,19):
        row=[buttock(side,x,y,.001) for x in interval(x0,x1,13)]
        lower.append(row)
        upper.append([vec(p,AZ,t) for p in row])
    skin(g,"z",lower,False,side>0)
    skin(g,liner,upper,False,side<0)
    for v in (lower,upper):
        border.append(v[0][:-1]+[r[-1] for r in v[:-1]]+v[-1][:0:-1]+[r[0] for r in v[:0:-1]])
    skin(g,"m",border,True,side<0)
    for p in (lower[1],lower[-2]):
        for q in p[1:-1:3]:
            cylinder(g,"d",vec(q,AZ,-.002),vec(q,AZ,.004),.0084,8)


def axially(g,col,x,y,z,length,r,n=20,ch=.002):
    cylinder(g,col,(x-length*.5,y,z),(x+length*.5,y,z),r,n,r,ch)


def elbow_bar(g,col,start,end,bore,thick,up=AZ):
    a=Vector(start)
    b=Vector(end)
    d=b-a
    u,v,w=triad(d,up)
    cylinder(g,col,a+u*thick,a-u*thick,bore,24,bore,.008)
    cylinder(g,col,b+u*thick,b-u*thick,bore*.83,24,bore*.83,.007)
    moulding(g,col,a,b,thick,1.34*bore,.008,up)
    for j in (-1,1):
        h=w*(j*bore*.78)
        cylinder(g,col,a+h,b+h*.83,thick*.39,12,thick*.33)
    for p in (a,b):
        cylinder(g,"H",p+u*(thick+.005),p-u*(thick+.005),.64*bore,24)
        for j in (-1,1):
            cylinder(g,"T",p+u*(j*thick),p+u*(j*(thick+.012)),.46*bore,6)


def piston(g,px,y,a,b,r,col="l"):
    cylinder(g,col,(px,y,a),(px,y,b),r,36,r,.005)


def leg_band(g,px,y,z,r,length,col):
    piston(g,px,y,z-length*.5,z+length*.5,r,col)
    ring(g,"T",(px,y,z),AZ,r,.004,32,6)


def main_centre():
    return (2.266,16.516,3.267)


def nose_hinge():
    return (0.,4.851,1.76)


def moving_mesh(root,name,g,pivot,axis,degrees,a=.0,b=.39,mode="gear"):
    obj=finish(root,name,g,pivot,pivot)
    animate(obj,mode,axis,degrees)
    return timed(obj,a,b)


def blister(y):
    # Sponson station. Inboard shoulder disappears into the chine.
    return spline([
        (12.754,1.574,.102,3.101,.043),
        (12.8,1.561,.187,3.108,.114),
        (12.949,1.54,.394,3.121,.245),
        (13.282,1.53,.672,3.136,.42),
        (13.893,1.526,.99,3.159,.574),
        (14.78,1.513,1.221,3.197,.692),
        (15.66,1.502,1.358,3.227,.734),
        (16.078,1.5,1.383,3.231,.761),
        (17.96,1.504,1.38,3.235,.765),
        (19.936,1.502,1.344,3.227,.761),
        (20.528,1.51,1.21,3.215,.738),
        (21.118,1.51,.924,3.159,.666),
        (21.458,1.515,.672,3.12,.541),
        (21.654,1.511,.441,3.09,.399),
        (21.784,1.504,.222,3.061,.217),
        (21.837,1.493,.103,3.051,.037)
    ],y)


def blister_point(side,y,t,dy=.0):
    x0,w,cz,h=blister(y)
    co,si=cos(t),sin(t)
    a=1.-.6*ease((y-14.44)/1.81)*ease((21.76-y)/1.87)
    b=1.-.53*ease((y-14.76)/1.66)*ease((21.47-y)/1.42)
    x=x0+w*abs(si)**a
    z=cz+h*(1. if co>=0. else -1.)*abs(co)**b
    return side*(x+dy),y,z


def camber_line(sec,u):
    y0,y1,z0,z1,thick,cam=sec
    return lerp(z0,z1,u)+cam*4.*u*(1.-u)*(1.21-.42*u)


def foil_half(sec,u):
    r=.2969*sqrt(max(0.,u))-.126*u-.3516*u*u+.2843*u**3-.1015*u**4
    return 5.*r*sec[4]


def span_xyz(side,x,sec,u,face,offset=0.):
    return side*x,lerp(sec[0],sec[1],u),camber_line(sec,u)+face*(foil_half(sec,u)+offset)


def wing_loop(side,x,sec,u0,u1,n=24):
    lower=[span_xyz(side,x,sec,u,-1) for u in interval_cos(u0,u1,n)]
    upper=[span_xyz(side,x,sec,u,1) for u in interval_cos(u1,u0,n)]
    aft=[blend(lower[-1],upper[0],u) for u in (.044,.956)]
    if u0<1.e-7:
        return lower+aft+upper[:-1]
    fore=[blend(upper[-1],lower[0],u) for u in (.039,.961)]
    return lower+aft+upper+fore



def main_profile(x):
    return spline([
        (0.,13.062,19.167,5.969,5.758,.979,.103),
        (2.,13.111,19.061,5.978,5.773,.971,.109),
        (6.744,13.272,18.848,6.016,5.823,.83,.095),
        (9.173,13.428,18.698,6.067,5.882,.77,.09),
        (12.423,14.046,18.421,6.121,5.987,.634,.074),
        (17.71,15.113,18.015,6.248,6.181,.372,.051),
        (19.092,15.418,17.869,6.282,6.237,.293,.039),
        (19.268,15.497,17.858,6.289,6.243,.265,.038),
        (19.364,15.598,17.84,6.29,6.25,.193,.037),
        (19.392,15.698,17.827,6.29,6.251,.116,.031),
        (19.4,15.811,17.794,6.29,6.255,.025,.027)
    ],x,True)


def plan(side,x,u,face=1,offset=0.):
    return span_xyz(side,x,main_profile(x),u,face,offset)


def flap_gap(x):
    return spline([(0.,.764),(2.,.764),(6.744,.741),(9.173,.727),(12.423,.738),(19.4,.703)],x,True)[0]


def track_ribs():
    return (3.068,5.674,8.167,11.247)


def split_sections():
    return [(1.995,6.738),(6.765,12.392),(12.459,19.066)]


def stiffener(g,col,side,x0,x1,u0,u1,face=1,offset=.004):
    rows=[[plan(side,x,u,face,offset) for u in interval(u0,u1,6)] for x in interval(x0,x1,10)]
    skin(g,col,rows,False,side*face>0)


def hinge_center(side,x):
    return Vector(plan(side,x,flap_gap(x),0))

def heat_tile(g,side,x0,x1,moving):
    strips=[]
    for x in interval(x0,x1,32):
        sec=main_profile(x)
        start=flap_gap(x)+.039 if moving else .363
        end=.999 if moving else flap_gap(x)-.004
        strips.append([span_xyz(side,x,sec,t,-1.,.004) for t in interval(start,end,19)])
    skin(g,"u1" if not moving else "f",strips,False,side<0)
    for x in interval(x0+.17,x1-.16,5):
        sec=main_profile(x)
        start=flap_gap(x)+.051 if moving else .398
        end=.991 if moving else flap_gap(x)-.012
        path=[span_xyz(side,x,sec,t,-1.,.006) for t in interval(start,end,10)]
        tube(g,"G",path,.0036,6)


def fairing_lobe(g,side,x,tab,code):
    p=Vector(plan(side,x,.78,-1))
    rows=[]
    for y,d,w in fair_profile(tab,5):
        sec=main_profile(x)
        t=clamp(.78+y/(sec[1]-sec[0]))
        roof=span_xyz(side,x,sec,t,-1.)[2]+.021
        low=p.z-d
        path=[]
        for a in circle(42):
            h,z=sin(a),cos(a)
            v=(1. if z>0. else -1.)*abs(z)**.637
            u=(1. if h>0. else -1.)*abs(h)**.71
            path.append((p.x+w*u*(1.+.064*v),p.y+y,lerp(low,roof,.5+.5*v)))
        rows.append(path)
    skin(g,code,rows,True,False,True)
    return rows


def flap_aft_body(g,side,x):
    chord=main_profile(x)[1]-main_profile(x)[0]
    reach=.208*chord
    tab=[(-.045,.624,.163),(.024,.677,.192),(.159,.781,.196),(.302,.812,.183),
         (.444,.772,.168),(.641,.621,.141),(.819,.45,.117),(1.,.242,.083),
         (1.115,.047,.029),(1.134,-.002,.008)]
    tab=[(y*reach/1.134,d,w) for y,d,w in tab]
    rows=fairing_lobe(g,side,x,tab,"f")
    tube(g,"G",rows[3],.006,7,True)
    p=Vector(plan(side,x,.78,-1))+Vector((0.,.142,-.366))
    cylinder(g,"G",vec(p,AX,-.188),vec(p,AX,.188),.161,36,chamfer=.007)
    for sign in (-1,1):
        q=vec(p,AX,.191*sign)
        cylinder(g,"f",q,vec(q,AX,.009*sign),.132,26,chamfer=.003)
        ring(g,"u1",q,AX,.143,.005,36,7)


def outrigger_section(y):
    return spline([
        (12.529,3.666,.026,3.63,3.616,.007),
        (12.592,3.727,.164,3.61,3.513,.009),
        (12.753,3.81,.304,3.584,3.368,.012),
        (13.008,3.868,.411,3.514,3.224,.022),
        (13.453,3.922,.516,3.398,3.076,.041),
        (14.002,3.93,.571,3.266,2.972,.061),
        (14.941,3.885,.605,3.098,2.857,.102),
        (15.920,3.81,.611,2.946,2.781,.133),
        (16.442,3.773,.603,2.908,2.742,.152),
        (16.516,3.766,.593,2.912,2.758,.153),
        (17.119,3.654,.504,2.985,2.855,.183),
        (17.88,3.466,.369,2.993,2.934,.212),
        (18.386,3.293,.308,2.942,2.924,.227)
    ],y)


def chine_run(y,u):
    top,w,lip,keel,d=outrigger_section(y)
    return w*u,lerp(keel,lip,u)+.039*sin(pi*u)*ease((y-12.55)/.5)*ease((18.37-y)/1.44)


def pontoon_x():
    return 15.105


def power_pads():
    return [
        ((-8.772,10.56,5.787),14.),((-4.025,10.268,5.787),-.4),
        ((4.025,10.268,5.787),13.),((8.772,10.56,5.787),24.5)]


def cowl_frame(y):
    # Positive and negative radii are independent. The top extends into
    # the front spar while the lower half rises towards the jet pipe.
    return spline([
        (.222,.461,.452,.454,.014),(.249,.491,.489,.491,.018),
        (.291,.519,.543,.55,.023),(.388,.562,.592,.586,.038),
        (.587,.621,.631,.608,.054),(.815,.654,.643,.612,.058),
        (1.268,.667,.639,.618,.061),(1.998,.671,.639,.619,.063),
        (2.566,.67,.628,.612,.073),(2.868,.677,.627,.602,.08),
        (3.066,.688,.629,.583,.084),(3.581,.703,.626,.551,.089),
        (4.137,.697,.579,.52,.092),(4.593,.671,.474,.48,.107),
        (4.86,.618,.419,.427,.123),(5.116,.57,.372,.312,.131),
        (5.3,.48,.331,.168,.145),(5.449,.36,.276,.091,.151),
        (5.61,.185,.159,.041,.168),(5.673,.056,.08,.021,.193)
    ],y)


def cowl_xyz(side,y,t,off=0.,sec=None):
    w,a,b,d=sec or cowl_frame(y)
    c=cos(t)
    x=side*(w+off)*sin(t)
    z=d+((a if c>=0. else b)+off)*c
    if c<0. and .222<y<.751 and abs(x)<.213:
        # Carry the top of the chin scoop inside the cowling, leaving
        # the rolled edge, throat and grille clear of the lower skin.
        roof=spline([(.222,-.446),(.249,-.473),(.276,-.487),
                     (.291,-.492),(.331,-.498),(.444,-.502),
                     (.553,-.504),(.66,-.534),(.751,-.563)],y)[0]
        z+=max(.0,roof-(d-b))*(1.-ease((abs(x)-.031)/.182))
    return (x,y,z)


def exhaust_point(y,x,off=.0):
    sec=cowl_frame(y)
    return cowl_xyz(1,y,pi-asin(x/sec[0]),off,sec)


def exhaust_ring(a,b,d,angles):
    return [exhaust_point(4.203+b*cos(t),a*sin(t),d) for t in angles]


def yaw_station(z):
    return 34.128+.552*(z-5.302)


def tail_fin_sec(z):
    # The dorsal extension and fin share a single loft.
    a,h=spline([
        (4.717,23.403,.647),(4.981,23.879,.696),(5.137,24.191,.719),
        (5.237,24.554,.733),(5.442,25.468,.742),(6.146,28.757,.723),
        (6.601,30.989,.693),(6.668,31.221,.684),(6.759,31.34,.678),
        (7.015,31.498,.651),(7.637,31.832,.614),(8.846,32.49,.588),
        (9.722,32.97,.557),(10.238,33.246,.539),(10.713,33.474,.499),
        (11.059,33.662,.435),(11.302,33.926,.261)
    ],z)
    return a,35.45+.5451*(z-5.047),0.,0.,h,0.


def fin_mark(side,y,z,h=.0):
    sec=tail_fin_sec(z)
    return side*(h+foil_half(sec,clamp((y-sec[0])/(sec[1]-sec[0])))),y,z


def yaw_edge(sec,z,d):
    return clamp((yaw_station(z)+d-sec[0])/(sec[1]-sec[0]))


def yaw_loop(z,u0,u1,n):
    return [(t[2],t[1],z) for t in wing_loop(1,z,tail_fin_sec(z),u0,u1,n)]


def horizontal_sec(x):
    y0=33.426+.2065*x+.098*ease((x-7.276)/.158)
    y1=38.356-.1214*x-.027*ease((x-7.295)/.139)
    z=10.956+.0019*x
    thickness=spline([(0.,.531),(1.27,.493),(6.371,.302),
                      (7.173,.228),(7.34,.201),(7.41,.13),(7.434,.026)],x)[0]
    return y0,y1,z,z-.069+.0006*x,thickness,-.017


def pitch_y(x):
    return 37.094-.0431*x


def pitch_xz(x):
    sec=horizontal_sec(x)
    return x,pitch_y(x),camber_line(sec,(pitch_y(x)-sec[0])/(sec[1]-sec[0]))


def pitch_u(x,d=.0):
    sec=horizontal_sec(x)
    return (pitch_y(x)+d-sec[0])/(sec[1]-sec[0])


def avic_title_glyph(index):
    # Custom polygon strokes for 中航通航 on a 20-unit em.
    strokes=[]
    def bar(a,b,c,d):
        strokes.append([(a,b),(c,b),(c,d),(a,d)])
    def poly(points):
        strokes.append(points)
    if index==0:
        bar(.77,4.214,3.05,14.994)
        bar(16.95,4.214,19.23,14.994)
        bar(3.05,4.214,16.95,6.331)
        bar(3.05,12.184,16.95,14.29)
        for a,b in ((.301,4.214),(6.331,12.184),(14.29,19.774)):
            bar(8.831,a,11.169,b)
    elif index==1:
        poly([(4.09,2.262),(4.881,.287),(7.141,.607),(6.409,2.262)])
        bar(1.657,2.262,9.134,4.194)
        bar(1.657,4.194,3.486,9.531)
        bar(7.335,4.194,9.134,9.531)
        bar(.467,9.531,10.01,11.394)
        poly([(1.657,11.394),(3.486,11.394),(3.157,15.761),(1.947,19.79),(.231,18.61),(1.438,15.121)])
        poly([(7.335,11.394),(9.134,11.394),(9.134,17.531),(8.731,18.992),(7.691,19.395),
              (5.481,19.395),(5.088,17.346),(7.335,17.346)])
        for z in (4.97,11.942):
            poly([(3.795,z+.614),(5.371,z),(6.828,z+3.137),(5.183,z+3.807)])
        poly([(12.492,.871),(14.588,.183),(16.264,3.781),(13.876,3.781)])
        bar(9.775,3.781,19.582,5.841)
        bar(11.319,7.474,17.262,9.528)
        poly([(11.319,9.528),(13.403,9.528),(13.277,14.597),(12.617,17.042),
              (10.593,19.784),(8.906,18.535),(10.609,16.204),(11.17,13.932)])
        poly([(15.26,9.528),(17.262,9.528),(17.262,17.185),(17.87,17.185),
              (18.008,14.384),(19.878,15.052),(19.476,18.361),(18.677,19.207),
              (16.363,19.207),(15.26,18.374)])
    else:
        poly([(1.161,1.596),(2.846,.241),(5.908,3.52),(4.059,5.004)])
        bar(.732,6.596,5.033,8.624)
        bar(2.924,8.624,5.033,15.049)
        poly([(.317,17.625),(2.924,15.049),(5.033,15.049),(7.392,16.802),(10.548,17.2),
              (19.74,16.876),(19.03,19.236),(10.251,19.236),(6.608,18.725),(4.134,17.244),
              (1.541,19.741)])
        poly([(6.45,.977),(18.834,.977),(18.834,2.478),(14.083,5.35),(11.876,5.35),
              (8.621,3.688),(10.215,2.82),(12.415,3.691),(14.392,2.659),(6.45,2.659)])
        bar(6.201,5.35,19.,7.021)
        bar(6.201,7.021,8.146,16.045)
        bar(11.487,7.021,13.464,15.612)
        poly([(17.064,7.021),(19.,7.021),(19.,14.85),(18.236,16.103),(15.112,16.103),
              (14.627,14.421),(17.064,14.421)])
        for y in (8.43,11.504):
            bar(8.146,y,11.487,y+1.669)
            bar(13.464,y,17.064,y+1.669)
    return strokes


def operator_title(width,height,step):
    film=[]
    for i,which in enumerate((0,1,2,1)):
        for path in avic_title_glyph(which):
            contour=[((i*24.+u-46.)*width/92.,(10.-v)*height/20.) for u,v in path]
            film.extend(cut_contours([contour],step))
    return film


def deck_screens():
    # Lower inner corner followed by the lower outer, upper outer and
    # upper inner. Fit independently to the three camera-facing panels.
    geometry=[
        [(.061,3.053,4.981),(.755,3.317,4.986),(.553,3.784,5.492),(.054,3.638,5.491)],
        [(.856,3.416,4.996),(1.196,4.024,4.933),(.804,4.113,5.505),(.657,3.911,5.516)],
        [(1.213,4.163,4.974),(1.223,4.615,5.061),(.954,4.643,5.474),(.87,4.247,5.502)]]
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


def deck_edge(p,screens):
    # Recess the formed skin beneath the flat glass. Fade back to the
    # compound curvature just outside each machined gasket.
    if p[1]<2.81 or p[1]>4.954 or p[2]<4.8:
        return p
    v=Vector(p)
    for rect,center,n,plane in screens:
        h=(v-center).dot(n)
        if h<-.002:
            continue
        clearance=min((v-r).dot(w) for r,w in plane)
        if clearance<-.12:
            continue
        factor=ease((clearance+.117)/.102)
        d=Vector((n.x,.0,n.z))
        v-=d*((h+.002)*factor/d.dot(n))
        v.x=max(.0,v.x)
    return tuple(v)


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


def flank_path(g,col,side,points,r,h=.002,steps=8,loop=False):
    line=[]
    for i,p in enumerate(points):
        if not loop and i==len(points)-1:
            line.append(chine(side,*p,h))
            break
        q=points[(i+1)%len(points)]
        for u in fracs(steps)[:-1]:
            y,z=lerp(p[0],q[0],u),lerp(p[1],q[1],u)
            line.append(chine(side,y,z,h))
    tube(g,col,line,r,7,loop)


def panel_face(g,col,side,y,z,uv,h=.006):
    patch(g,col,[chine(side,y+a,z+b,h) for a,b in uv],side<0)


def circular_port(g,side,y,z,r,code="C",lip="k",shim=.012):
    # Recessed porthole with metallic reveal and a separately curved lens.
    def lens(t,a,h):
        return chine(side,y+t*r*cos(a),z+t*r*sin(a),shim+h)
    rings=[(1.205,-.007,"D"),(1.179,.002,"D"),(1.137,.006,lip),(1.036,.008,lip),
           (1.,.006,"K"),(.921,.002,"K"),(.893,.003,code),(.74,.007,code),
           (.39,.011,code),(.019,.013,code)]
    rows=[[lens(t,a,h) for a in circle(38)] for t,h,c in rings]
    i=len(g[1])
    skin(g,code,rows,True,side<0)
    g[2][i:]=[k[2] for k in rings[:-1] for j in range(38)]
    patch(g,code,rows[-1],side<0)


def foil_region(g,col,side,uv,d=.007,steps=4):
    # Convex or star-shaped film with the vertex average inside; radiating
    # sectors follow both principal curvatures rather than clipping into the skin.
    n=len(uv)
    cy=sum(p[0] for p in uv)/n
    cz=sum(p[1] for p in uv)/n
    rim=[]
    area=0.
    for i,(y,z) in enumerate(uv):
        a,b=uv[(i+1)%n]
        area+=y*b-z*a
        k=max(1,int(max(abs(y-a),abs(z-b))/.083)+1)
        rim.extend([(lerp(y,a,u),lerp(z,b,u)) for u in fracs(k)[:-1]])
    def line(u):
        return [chine(side,lerp(y,cy,u),lerp(z,cz,u),d) for y,z in rim]
    rows=[line(u) for u in interval(0.,.939,steps)]
    rev=area*side<0.
    skin(g,col,rows,True,rev)
    centre_patch(g,col,rows[-1],rev)


def flank_bar(g,side,col,y0,z0,y1,z1,d=.006):
    m=max(1,int(abs(y1-y0)/.12)+1)
    n=max(1,int(abs(z1-z0)/.119)+1)
    skin(g,col,[[chine(side,y,z,d) for y in interval(y0,y1,m)] for z in interval(z0,z1,n)],
         False,side*(y1-y0)*(z1-z0)<0.)


def pressure_panel(g,side,y,z,w,h,r,trim=.019,inner="P",base=.0):
    rings=[(-1.44,.002,"D"),(-1.14,.007,"N"),(-.87,.008,"K"),(.66,.009,"D"),
           (.92,.011,"I"),(1.25,.012,inner),(1.64,.015,inner)]
    m=max(4,int(max(w,h)*10.))
    rows=[]
    for s,d,k in rings:
        outline=frame_samples(w-2.*s*trim,h-2.*s*trim,max(.012,r-s*trim),m)
        rows.append([chine(side,y+a,z+b,d+base) for a,b in outline])
    start=len(g[1])
    skin(g,inner,rows,True,side<0)
    g[2][start:]=[s[2] for s in rings[:-1] for xy in outline]
    rim=[(y+a,z+b) for a,b in outline]
    foil_region(g,inner,side,rim,.015+base,max(4,m//2))



def flash_lines(y):
    # Station, top of red band, red baseline and blue baseline.
    a,b,c=spline([
        (2.532,2.539,2.537,2.175),(3.13,2.676,2.672,2.319),
        (3.86,2.831,2.825,2.444),(4.601,2.972,2.965,2.585),
        (5.453,3.149,3.107,2.752),(6.334,3.322,3.242,2.908),
        (7.845,3.608,3.441,3.141),(9.634,3.901,3.615,3.362),
        (11.46,4.175,3.777,3.584),(12.385,4.317,3.838,3.686),
        (14.122,4.509,3.939,3.86),(16.279,4.802,4.011,3.989),
        (18.861,4.997,4.067,4.065),(21.216,5.131,4.091,4.089),
        (23.955,5.195,4.104,4.102),(26.433,5.168,4.095,4.093),
        (28.342,5.124,4.074,4.072),(30.701,5.061,4.036,4.034),
        (32.732,5.002,3.988,3.986),(35.033,4.936,3.912,3.91)
    ],y)
    return a,b,c


def field_paint(g,code,side,coats,quality=14,d=.006):
    rows=[]
    for y,(low,high) in coats:
        sec=hull_form(y)
        if y<10.88:
            low=max(low,rail_profile(y)[0]+.019)
        if high-low<.001:
            continue
        zs=[lerp(low,high,1.-(1.-u)**1.45) for u in fracs(quality)]
        rows.append([(side*(breadth(sec,y,z)+d),y,z) for z in zs])
    if len(rows)>1:
        skin(g,code,rows,False,side>0)


def glove_table():
    tab=[
        (8.68,.179,5.617,5.566),(9.74,.74,5.666,5.348),(10.804,1.106,5.814,5.17),
        (11.629,1.257,5.947,5.031),(12.721,1.512,6.16,4.873),(13.602,1.741,6.395,4.739),
        (14.82,1.862,6.491,4.643),(16.346,1.95,6.393,4.543),
        (17.829,1.924,6.108,4.576),(19.103,1.756,5.844,4.652),
        (20.614,1.551,5.578,4.8),(21.811,1.221,5.439,4.866),
        (23.432,.913,5.293,4.97),(24.293,.513,5.217,5.021),(24.498,.107,5.175,5.073)]
    return tab


def crown(x,y,h=.0):
    top,w,d,c,b,k=hull_form(y)
    e=hull_power(y)
    z=d+(top-d)*max(0.,1.-(abs(x)/w)**e)**(1./e)
    if 8.68<y<24.498:
        width,a,b=spline(glove_table(),y)
        t=x/width
        if abs(t)<1.:
            roof=.5*(a+b+(a-b)*sqrt(1.-t*t)*(1.+.46*t*t))
            z=max(roof,z)
    if 13.062<y<19.167:
        sec=main_profile(abs(x))
        if sec[0]<y<sec[1]:
            u=(y-sec[0])/(sec[1]-sec[0])
            z=max(z,span_xyz(1,x,sec,u,1)[2])
    return x,y,z+h


def foil_station(side,x,y,face=1,off=.0):
    sec=main_profile(x)
    return span_xyz(side,x,sec,(y-sec[0])/(sec[1]-sec[0]),face,off)


def foil_band(x):
    return spline([(1.41,.285,.629),(6.74,.28,.611),(9.376,.276,.604),
                   (12.412,.25,.556),(18.551,.17,.486)],x,True)


def runway_lamp(g,side):
    x=13.457*side
    p=Vector((x,14.463,5.92))
    d=norm((0.,-1.,-.145))
    z=norm((0.,-.145,1.))
    rows=[]
    for w,h,y in [(.312,.197,-.165),(.327,.168,.021),(.311,.152,.064),(.29,.133,.076),
                  (.274,.125,.073),(.267,.117,.07),(.245,.1,.063)]:
        ring0=[p+Vector(AX)*a+z*b+y*d for a,b in roundrect(w,h,.043,6)]
        rows.append(ring0)
    i=len(g[2])
    skin(g,"F",rows,True)
    g[2][i:]=[col for col in ["F","W","M","P","K","G"] for q in rows[0]]
    patch(g,"G",rows[-1])
    for a in (-.064,.0,.064):
        q=p+Vector(AX)*a+d*.062
        cylinder(g,"M",q,q+d*.016,.031,24,.03,.003)
        ring(g,"D",q+d*.013,d,.029,.003,24,6)
        cylinder(g,"w",q+d*.016,q+d*.024,.025,26,.023,.002)
    bead(g,"F",p-d*.121+z*.03,(.141,.284,.119),28,14)


# Assembly: enamel

def enamel(root):
    # Name, neutral daylight swatch in sRGB, metalness, roughness and clearcoat.
    rows = [
        ("W", "Porcelain aircraft white", (243,244,243), .06,.32,.27),
        ("F", "Fairing • porcelain", (233,235,235), .07,.34,.25),
        ("A", "Lower hull • pearl grey", (195,204,219), .10,.35,.22),
        ("P", "Access panel • light ash", (213,220,226), .16,.32,.21),
        ("I", "Panel seal • cool white", (178,188,199), .12,.43,.10),
        ("B", "Kunlong • cobalt line", (5,105,174), .09,.29,.31),
        ("Y", "Waterline and propeller tips", (249,186,46), .09,.34,.27),
        ("o", "Crest • bright blue", (55,167,210), .09,.29,.24),
        ("p", "Crest • deep sea", (17,81,152), .12,.31,.22),
        ("c", "Crest • horizon", (181,217,235), .09,.34,.17),
        ("N", "Registration and titles", (23,79,134), .13,.29,.29),
        ("U", "Starboard • stencils", (19,115,161), .09,.31,.26),
        ("d", "Firefighting red • gloss enamel", (208,21,39), .08,.29,.32),
        ("z", "Marine bottom paint", (181,15,31), .10,.3,.33),
        ("m", "Marine sealant", (106,23,37), .09,.41,.14),
        ("f", "Graphite propeller", (48,51,59), .16,.38,.17),
        ("u1", "Anti-icing boot", (33,36,43), .12,.37,.22),
        ("u2", "Suction bell", (82,74,64), .42,.46,.09),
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
        ("h", "Gear bay • cream epoxy", (196,168,130), .17,.53,.13),
        ("X", "Door lining", (165,132,95), .24,.49,.09),
        ("Z", "Zinc phosphate primer", (194,189,130), .24,.44,.15),
        ("b", "Water tank • lining", (70,83,93), .34,.42,.11),
        ("k", "Strut anti-corrosion paint", (169,176,176), .40,.39,.13),
        ("r", "Port navigation ruby", (247,36,20), .16,.19,.67, .45),
        ("g", "Starboard navigation jade", (0,187,122), .17,.21,.68,.54),
        ("w", "Quartz landing lamp", (255,244,202), .22,.16,.67,.63),
        ("a", "Amber lens", (255,133,31), .17,.23,.39,.28),
    ]
    for values in rows:
        register(*values)


# Assembly: watertight_hull

def planking(g,y0,y1,rear,cut=False):
    stations=hull_stations()
    stations=[y0]+[v for v in stations if y0<v<y1]+[y1]
    rows=[hull_form(y,rear) for y in stations]
    for side in (1,-1):
        spans=[(.0,-1.)]
        if cut:
            spans=[(.0,cut[0]),(cut[1],-1.)] if cut[0] else [(cut[1],-1.)]
        for a,b in spans:
            strips=[]
            for y,sec in zip(stations,rows):
                width=sec[3]
                q=interval(a,width if b<0 else b,30 if not cut else 13)
                strips.append([(side*x,y,bottom_height(sec,x,y)) for x in q])
            skin(g,"W" if y0==0. or y0>=34.64 else "z",strips,False,side>0)


def watertight_hull(root):
    upper=sheet()
    keel=sheet()
    ys=hull_stations()
    screens=deck_screens()
    for i,(y0,y1,aft) in enumerate(((0.,1.014,False),(1.014,15.59,False),(15.59,36.196,True))):
        values=[y for y in ys if y0<=y<=y1]
        rows=[]
        for y in values:
            sec=hull_form(y,aft)
            a=hull_edge(sec,y,1)
            if 2.78<y<5.:
                a=[deck_edge(p,screens) for p in a]
            if y<1.014:
                a[-1]=(a[-2][0]*.425,y,lerp(sec[5],a[-2][2],.181))
            row=[(-x,y,z) for x,y,z in reversed(a)]+a[1:]
            if not i:
                row.append((0.,y,sec[5]))
            rows.append(row)
        skin(upper,"W",rows,not i)
        if not i:
            patch(upper,"W",rows[0],True)
        elif aft:
            patch(upper,"W",rows[-1]+[(0.,y1,sec[5])])
    start,end,width=forewell()
    planking(keel,1.014,start,False)
    planking(keel,start,end,False,(0.,width))
    cursor=end
    for a,b,x0,x1 in tank_doors():
        planking(keel,cursor,a,False)
        planking(keel,a,b,False,(x0,x1))
        cursor=b
    planking(keel,cursor,15.59,False)
    planking(keel,15.59,34.64,True)
    planking(keel,34.64,36.196,True)
    # A sharp aft-facing ventilating step separates the two planing surfaces.
    for side in (1,-1):
        y=15.59
        a,b=hull_form(y),hull_form(y,True)
        edges=[]
        for sec in (a,b):
            edges.append([(side*x,y,bottom_height(sec,x,y)) for x in interval(0.,sec[3],35)])
        skin(keel,"m",edges,False,side>0)
        rail=[upper_section(a,y,u,side) for u in interval(1.,2.,30)]
        return_path=[upper_section(b,y,u,side) for u in interval(2.,1.,30)]
        patch(upper,"F",rail+return_path[:-1],side>0)
    finish(root,"fuselage",upper)
    finish(root,"stepped_keel",keel)


# Assembly: forebody_spray

def spray_chines(root):
    # A replaceable rub rail stands clear of the shell under the cockpit.
    for side in (1,-1):
        g=sheet()
        ys=[y for y in hull_stations() if 1.014<y<10.891]
        rows=[]
        for y in ys:
            sec=hull_form(y)
            _,_,_,c,ch,_=sec
            high,x,k,s=rail_program(y,sec)
            width=k-c
            p=[(.0,.0),(.0,.036),(.179,.084),(.622,.121),(.829,.092),
               (.901,.038),(.916,.012),(.935,.003),(.969,.0),(1.,.0)]
            rows.append([(side*(c+width*u),y,ch+s*v) for u,v in p])
        skin(g,"T",[row[:5] for row in rows],False,side>0)
        skin(g,"W",[row[4:] for row in rows],False,side>0)
        for j in range(31):
            curve=[]
            for y in interval(1.672+.282*j,1.932+.282*j,7):
                high,x,x2,s=rail_program(y,hull_form(y))
                x+=.003
                if s<.999:
                    edge=hull_edge(hull_form(y),y,side)
                    curve.append([vec(edge[76+k],AX,.003*side) for k in (16,18,19,20,21)])
                    continue
                curve.append([(side*(x+d),y,high+z) for d,z in [(-.015,.004),(.001,-.007),(.004,-.029),(-.006,-.053),(-.019,-.065)]])
            skin(g,"D",curve,False,side<0)
            p=curve[1][2]
            cylinder(g,"M",vec(p,AX,-side*.008),vec(p,AX,side*.005),.007,8)
        finish(root,"spray_rail",g)

def spray_fittings(root):
    for side in (1,-1):
        g=sheet()
        for y in interval(1.553,10.207,66):
            top,w,d,c,z,k=hull_form(y)
            reach=rail_program(y,hull_form(y))[2]-c
            a=(side*(c+.008),y,z-.021)
            b=(side*(c+reach*.732),y,z+.028)
            cylinder(g,"L",a,b,.016,8)
            cylinder(g,"D",vec(b,AZ,.007),vec(b,AZ,-.027),.013,6)
        for rad,base,col in [(.024,.0,"I"),(.011,.024,"L"),(.007,.073,"M")]:
            rail=[]
            for y in interval(1.278,10.442,89):
                top,w,d,c,z,k=hull_form(y)
                rail.append((side*(c+base*ease((y-1.27)/1.67)),y,z-.01))
            tube(g,col,rail,rad,8)
        finish(root,"spray_clamps",g)


def forebody_spray(root):
    spray_chines(root)
    spray_fittings(root)


# Assembly: bow_landing_well

def bow_bay(root):
    g=sheet()
    a,b,w=forewell()
    wrap_slot(g,1,-w,w,a,b,2.213)
    x,y,z=nose_hinge()
    for s in (1,-1):
        axially(g,"G",s*.493,y,z,.098,.146,32)
        axially(g,"T",s*.446,y,z,.018,.129,36)
        ring(g,"L",(s*.439,y,z),AX,.121,.005,36,7)
        for q in circle(9):
            axially(g,"H",s*.438,y+.098*sin(q),z+.098*cos(q),.014,.011,6)
        for station in interval(a+.056,b-.056,9):
            foot=btm(w,station)
            moulding(g,"l",(s*.51,station,foot+.036),(s*.51,station,2.2),.029,.041,.006,AY)
            if abs(station-y)>.228:
                moulding(g,"X",(s*.475,station,2.06),(s*.378,station,2.212),.063,.081,.005,AY)
        for d in range(2):
            x0=s*(.49-.026*d)
            tube(g,"T" if d else "H",[(x0,a+.023,1.22),(x0,a+.138,1.71),(x0,a+.25,2.036),(x0,b-.164,2.036),(x0,b-.033,1.846)],.009,10)
    for station in interval(a+.126,b-.14,6):
        cylinder(g,"l",(-w,station,2.206),(w,station,2.206),.027,12)
    for s in (1,-1):
        for d,v in ((.0,.029),(.927,.999)):
            y0=a+d*(b-a)
            y1=a+v*(b-a)
            if d>.5:y0=b-.021
            rows=[[buttock(s,k,y) for k in interval(.0,w,15)] for y in interval(y0,y1,5)]
            skin(g,"z",rows,False,s>0)
        for j in interval(a+.22,b-.28,8):
            p=Vector(buttock(s,w,j,.025))
            cylinder(g,"T",p-Vector(AX)*(.01*s),p+Vector(AX)*(.023*s),.011,14)
    finish(root,"nose_well",g)

def bow_doors(root):
    a,b,w=forewell()
    for s in (1,-1):
        g=sheet()
        x0,x1=.005,w-.038
        door_sheet(g,s,x0,x1,a+.1,b-.036,.026,"X")
        for station in interval(a+.193,b-.21,7):
            path=[buttock(s,k,station,.03) for k in interval(x0+.028,x1-.022,5)]
            tube(g,"l",path,.016,8)
        for u in (.051,.396):
            tube(g,"X",[buttock(s,u,y,.037) for y in interval(a+.16,b-.18,23)],.023,10)
        # Transformation from the watertight closed surface to the apron pose.
        p=Vector(buttock(s,w-.048,a+.106,.002))
        q=Vector(buttock(s,w-.048,b-.105,.002))
        axis=norm(q-p)
        for t in (.147,.466,.827):
            a1=p+(q-p)*t
            cylinder(g,"L",a1-axis*.084,a1+axis*.084,.013,14)
        for face in inscription("130P",.234,.079,.024,.142,.021):
            patch(g,"W",[buttock(s,.216+v,4.558+s*u,-.005) for u,v in face])
        angle=s*44.
        rot=Quaternion(axis,radians(-angle))
        g[0][:]=[p+rot@(Vector(point)-p) for point in g[0]]
        moving_mesh(root,"bow_door",g,p,axis,angle,.415,.596)


def bow_landing_well(root):
    bow_bay(root)
    bow_doors(root)


# Assembly: bow_strut

def bow_strut(root):
    g=sheet()
    x,y,z=nose_hinge()
    ty=.373
    low=.961*ty
    axially(g,"l",0.,y,z,.848,.08,34)
    axially(g,"l",0.,y,z,.39,.118,32)
    for side in (1,-1):
        axially(g,"L",side*.413,y,z,.023,.091,30)
        axially(g,"l",side*.136,y,z,.031,.136,36)
        elbow_bar(g,"l",(side*.109,y-.012,z),(side*.109,y-.036,1.332),.054,.026)
    piston(g,0.,y,1.01,z,.106)
    piston(g,0.,y,.631,1.18,.079)
    piston(g,0.,y,.389,.707,.058,"H")
    piston(g,0.,y,.324,.521,.073)
    for v,r,h,col in [(.612,.083,.042,"T"),(.691,.091,.043,"l"),(.968,.115,.031,"G"),(.996,.116,.039,"l"),(1.156,.111,.022,"T"),(1.392,.116,.042,"l"),(1.611,.123,.039,"H")]:
        leg_band(g,0.,y,v,r,h,col)
    for s in (1,-1):
        a=(s*.033,y+.037,.413)
        mid=(s*.033,y+.192,.604)
        b=(s*.033,y+.063,.816)
        elbow_bar(g,"l",a,mid,.031,.014)
        elbow_bar(g,"l",mid,b,.032,.015)
        tube(g,"K",[(s*.094,y-.018,1.636),(s*.086,y-.089,1.424),(s*.077,y-.097,.98),(s*.069,y-.08,.781),
                    (s*.083,y-.129,.648),(s*.076,y-.158,.537),(s*.084,y-.093,.45),(s*.094,y,.4)],.009,10)
    axially(g,"T",0.,y,low,.283,.067,28)
    axially(g,"l",0.,y,low,.202,.083,28)
    finish_obj=moving_mesh(root,"nose_strut",g,(x,y,z),AX,88.)
    wheels=tires_and_rim(ty,.219,True)
    spare=None
    for s in (1,-1):
        spare=on_axle(finish_obj,"nose_wheel",wheels,spare,(s*.257,.0,low-z),s)


# Assembly: drop_system

def drop_tanks(root):
    # Four independent throats under two transverse pairs of water tanks.
    for s in (1,-1):
        g=sheet()
        for a,b,x0,x1 in tank_doors():
            wrap_slot(g,s,x0,x1,a,b,2.686,"b")
            for station in interval(a+.06,b-.06,7):
                moulding(g,"T",(s*x0,station,2.637),(s*x1,station,2.637),.021,.091,.006)
                for x in (x0+.012,x1-.012):
                    z=btm(x,station)
                    moulding(g,"T",(s*x,station,z+.205),(s*x,station,2.638),.027,.026,.005,AY)
            for x in (.401,.69,.995):
                p=(s*x,a+.025,2.586)
                cylinder(g,"n",p,(s*x,b-.025,2.586),.027,12)
            for y in (a+.025,b-.025):
                for x in (.487,.952):
                    cylinder(g,"M",(s*x,y,1.66),(s*x,y,2.593),.024,16)
                for t in interval(1.37,2.43,5):
                    cylinder(g,"k",(s*x0,y,t),(s*x1,y,t),.012,8)
            for x in (x0-.064,x1+.064):
                for y in interval(a+.039,b-.039,23):
                    p=buttock(s,x,y)
                    cylinder(g,"d",vec(p,AZ,-.007),vec(p,AZ,.013),.009,7)
        finish(root,"water_tank_baffles",g)

def drop_gates(root):
    for s in (1,-1):
        for a,b,x0,x1 in tank_doors():
            mid=.5*(x0+x1)
            for out in (False,True):
                lo=mid+.015 if out else x0+.032
                hi=x1-.032 if out else mid-.015
                g=sheet()
                door_sheet(g,s,lo,hi,a+.028,b-.028,.026,"d")
                for x in (lo+.044,hi-.044):
                    tube(g,"e",[buttock(s,x,y,.046) for y in interval(a+.052,b-.052,11)],.024,9)
                for y in interval(a+.097,b-.097,9):
                    tube(g,"n",[buttock(s,x,y,.047) for x in interval(lo+.042,hi-.042,6)],.017,7)
                u=hi if out else lo
                pin=Vector(buttock(s,u,a+.015,-.004))
                axis=norm(Vector(buttock(s,u,b-.015,-.004))-pin)
                for y in interval(a+.08,b-.084,7):
                    p=pin+axis*(y-pin.y)
                    cylinder(g,"m",p-axis*.064,p+axis*.064,.019,13)
                # Each outboard leaf starts above its partner on the V section.
                rotation=-s*54. if out else s*104.
                moving_mesh(root,"drop_gate",g,pin,axis,rotation,.728,1.,"hatch")


def drop_system(root):
    drop_tanks(root)
    drop_gates(root)


# Assembly: intakes

def intakes(root):
    # Two water pick-ups, stowed. Mouth and grille visible across the step.
    for s in (1,-1):
        g=sheet()
        x=s*.916
        y=15.59
        z=btm(x,y)+.142
        a=Vector((x,y,z))
        cross=roundrect(.346,.187,.03,6)
        d=Vector(AX)*s
        e=norm((-.476*s,0.,1.))
        f=d*.893+Vector(AZ)*.427
        path=[f*u+e*v for u,v in cross]
        q=Vector(AY)
        rows=[[a+q*w+r*k for r in path] for w,k in [(-.034,.91),(.016,1.064),(.19,1.),(.211,.962),(.222,.886),(.212,.797),(.183,.714),(.021,.631)]]
        j=len(g[2])
        skin(g,"n",rows,True,s>0)
        g[2][j:]=[col for col in ("k","n","L","M","L","T","G") for i in path]
        patch(g,"K",rows[-1],s>0)
        for u in interval(-.09,.09,4):
            cylinder(g,"i",a+f*u+q*.121-e*.081,a+f*u+q*.121+e*.081,.008,10)
        for sy in (.012,.161):
            for offset in (-.137,.137):
                p=a+f*offset+q*sy-e*.072
                cylinder(g,"L",p-e*.043,p,.017,8)
        for y0 in (16.642,18.92):
            z0=btm(s*.749,y0)
            p=(s*.749,y0,z0)
            cylinder(g,"k",vec(p,e,-.012),vec(p,e,.024),.066,28)
            cylinder(g,"F",vec(p,e,-.015),vec(p,e,.003),.051,28)
        finish(root,"water_scoop",g)


# Assembly: main_gear

def leg_columns(root):
    ox,y,z=main_centre()
    tyre=.545
    centre=tyre*.961
    rims=tires_and_rim(tyre,.36)
    source=None
    for s in (1,-1):
        x=ox*s
        station=(x,y,z)
        g=sheet()
        # Cantilever trunnion, forged upper barrel and chrome slider.
        axially(g,"T",s*2.042,y,z,.69,.167,40,.014)
        axially(g,"l",s*2.315,y,z,.485,.238,48,.023)
        for u,r in [(1.74,.216),(1.872,.199),(2.13,.251),(2.376,.272),(2.51,.25)]:
            axially(g,"l",s*u,y,z,.054,r,34,.009)
        piston(g,x,y,2.314,z,.187)
        piston(g,x,y,.889,2.732,.137)
        piston(g,x,y,.606,1.083,.108,"H")
        piston(g,x,y,.428,.648,.115)
        for a,r,l,col in [(.695,.12,.034,"l"),(.918,.143,.051,"l"),
                    (1.447,.143,.021,"k"),(1.49,.153,.032,"T"),(1.534,.171,.071,"l"),(1.773,.148,.027,"T"),
                    (2.096,.15,.026,"G"),(2.328,.201,.058,"k"),(2.56,.192,.039,"l"),(2.8,.204,.044,"h"),
                    (3.015,.209,.065,"l")]:
            leg_band(g,x,y,a,r,l,col)
        for c in (-1,1):
            axially(g,"G",x+c*.146,y,centre,.051,.128,32)
            axially(g,"L",x+c*.178,y,centre,.034,.102,36)
        axially(g,"l",x,y,centre,.297,.147,36)
        for az in (2.46,3.82,5.35):
            p1=(x+.151*cos(az),y+.164*sin(az),2.655)
            p2=(x+.231*cos(az),y+.251*sin(az),3.135)
            moulding(g,"l",p1,p2,.076,.109,.012,AY)
        # Outer door hinge and a flanged clevis at the bottom of the yoke.
        axially(g,"l",s*2.67,y,z,.376,.143,32)
        for offset in (-.118,.118):
            cylinder(g,"T",(x,y+offset,2.691),(s*2.726,y+offset*.96,2.707),.026,15)
            cylinder(g,"l",(x,y+offset,2.728),(s*2.726,y+offset*.87,2.738),.021,14)
            cylinder(g,"l",(x,y+offset,2.769),(s*2.726,y+offset*.94,2.909),.026,14)
        axially(g,"l",s*2.447,y,1.844,.32,.048,20)
        # Lower shock tube and data plates. The drag link swivels back
        # with the wheel leg, away from the fixed mount on the bay wall.
        piston(g,x,y,.86,.924,.142)
        for z0,z1,arc in ((1.251,1.386,.795),(1.548,1.689,.617)):
            rows=[]
            for h in (z0,z1):
                rows.append([(x+.138*sin(a),y-.138*cos(a),h) for a in interval(-arc,arc,28)])
            skin(g,"G",rows)
            for j in range(8):
                p=(x-.032,y-.139,z0+.018+.013*j)
                cylinder(g,"T",p,vec(p,AX,.062),.0018,6)
        for a in (-1,1):
            q=(s*(2.204+a*.033),16.139,1.872)
            r=(s*(2.255+a*.037),16.378,1.863)
            moulding(g,"l",q,r,.038,.068,.011)
            axially(g,"T",q[0],q[1],q[2],.048,.035,18)
            axially(g,"l",q[0],q[1],q[2],.052,.028,18)
            axially(g,"G",q[0],q[1],q[2],.055,.017,6)
            axially(g,"l",r[0],r[1],r[2],.052,.061,18)
        for sign in (-1.,1.):
            p0=(s*2.134,16.133,1.854+.089*sign)
            p1=(s*2.235,16.356,1.881+.067*sign)
            cylinder(g,"T",p0,p1,.011,13)
        for j in range(2):
            points=[(s*(a+j*.019),y+b,h) for a,b,h in [
                (2.381,-.108,2.683),(2.384,-.128,2.457),(2.373,-.139,2.331),
                (2.376,-.124,2.157),(2.359,-.132,2.112),(2.329,-.124,2.073),
                (2.31,-.133,1.972)]]
            tube(g,"G",points,.0074,8)
        moulding(g,"l",(s*2.33,y,2.878),(s*2.726,y,2.753),.094,.092,.013)
        for j in (-1,1):
            p1=(s*2.712,y+.096*j,2.731)
            p2=(s*2.778,y+.092*j,3.126)
            p3=(s*2.847,y+.092*j,3.264)
            cylinder(g,"l",p1,p2,.033,16)
            cylinder(g,"l",p2,p3,.036,16)
            axially(g,"T",s*2.729,y+.096*j,2.731,.032,.052,20)
        stay=moving_mesh(root,"main_strut",g,station,AX,90.)
        stay["leg"]=s
        for c in (1,-1):
            source=on_axle(stay,"main_wheel",rims,source,(s*.373*c,.0,centre-z),s*c)

def brake_lines(root):
    ox,y,z=main_centre()
    for s in (1,-1):
        parent=next(o for o in scene.objects if o.get("part")=="main_strut" and o.get("leg")==s)
        x=s*ox
        g=sheet()
        # Four brake pipes, return, couplings and the scissor lift arms.
        for j in (-1,1):
            p=(x+j*.063,y+.053,.551)
            mid=(x+j*.063,y+.332,.975)
            q=(x+j*.063,y+.097,1.461)
            elbow_bar(g,"l",p,mid,.042,.021)
            elbow_bar(g,"l",mid,q,.044,.023)
        for y0,h in [(y+.053,.551),(y+.334,.974),(y+.093,1.457)]:
            axially(g,"l",x,y0,h,.196,.039,21)
            axially(g,"G",x,y0,h,.213,.022,19)
        for j in range(5):
            dx=j*.028-.056
            c="K" if j%3==0 else "H"
            q=x+dx
            path=[(q,y+.14,3.392),(q,y+.223,3.285),(q,y+.237,3.052),(q,y+.219,2.841),
                  (q,y+.211,2.47),(q,y+.192,2.214),(q,y+.174,2.047),(q,y+.172,1.889),
                  (q,y+.188,1.49),(q,y+.192,1.405),(q,y+.277,1.237),
                  (q,y+.375,1.089),(q,y+.392,.987),(q,y+.376,.909),(q,y+.245,.721),
                  (q,y+.158,.579),(q+.105*s,y+.104,.497)]
            tube(g,c,path,.011,10)
            for v in (1.504,1.603,1.944,2.338,2.837,3.123):
                back=spline([(1.47,.188),(1.894,.173),(2.,.172),(2.471,.212),(2.82,.221),(3.125,.237)],v)[0]
                piston(g,q,y+back,v-.021,v+.022,.015,"T")
        for v,a in [(1.506,.193),(1.94,.174),(2.341,.21),(2.838,.22),(3.136,.239)]:
            moulding(g,"L",(x-.093,y+a,v),(x+.093,y+a,v),.044,.019,.007)
        for v in (1.345,1.647,2.468,2.635):
            axially(g,"H",x-.154*s,y,v,.09,.021,14)
            axially(g,"S",x-.164*s,y,v,.042,.032,6)
        finish(parent,"brake_lines",g,ZERO,(x,y,z))

def fairing_doors(root):
    ox,y,z=main_centre()
    for s in (1,-1):
        parent=next(o for o in scene.objects if o.get("part")=="main_strut" and o.get("leg")==s)
        g=sheet()
        profile=[
          (1.06,.612,.16,2.992),(1.144,.586,.146,2.964),(1.342,.508,.082,2.923),
          (1.412,.498,.062,2.903),(1.442,.472,.039,2.894),(1.666,.451,.012,2.894),
          (1.771,.681,-.099,2.894),(1.988,.668,-.095,2.894),(2.008,.48,.0,2.894),
          (2.756,.47,.0,2.894),(3.063,.459,.0,2.894),(3.22,.566,.0,2.894),
          (3.304,.563,.0,2.894),(3.428,.498,.0,2.889),(3.517,.354,.0,2.884),
          (3.559,.17,.0,2.879),(3.568,.022,.0,2.874)]
        rows=[]
        for i,v in enumerate(fair_profile(profile,4)):
            h,width,dy,xx=v
            pts=[]
            for u in interval(-1.,1.,17):
                pts.append((s*(xx+.018*(1.-u*u)),y+dy+u*width*.5,h))
            rows.append(pts+[(p[0]-s*.039,p[1],p[2]) for p in reversed(pts)])
        start=len(g[2])
        skin(g,"F",rows,True,s<0,True)
        g[2][start:-2]=[q for v in rows[:-1] for q in ["F"]*18+["l"]*17+["I"]]
        for h,dy,width,u in [(1.408,.061,.486,2.908),(1.447,.039,.466,2.902),(3.286,.0,.539,2.897)]:
            tube(g,"L",[(s*(u+.016*(1.-v*v)),y+dy+v*width*.5,h) for v in interval(-1.,1.,14)],.006,6)
        for j in (-1,1):
            for v in interval(1.494,3.129,33):
                axially(g,"l",s*2.898,y+j*.196,v,.013,.006,7)
            for v in (1.827,2.078,2.601,3.003):
                axially(g,"L",s*2.899,y+j*.156,v,.013,.014,13)
        axially(g,"n",s*2.902,y,z,.026,.097,36)
        axially(g,"F",s*2.916,y,z,.011,.085,36)
        finish(parent,"main_fairing_door",g,ZERO,(s*ox,y,z))


def main_gear(root):
    leg_columns(root)
    brake_lines(root)
    fairing_doors(root)


# Assembly: gear_cavity

def blister_skin(root):
    for side in (1,-1):
        g=sheet()
        for lo,hi in [(12.754,16.078),(19.936,21.837)]:
            stations=interval_cos(lo,hi,57)
            curve=interval(0.,pi*.5,39)[:-1]+[pi*.5]+interval(pi*.5,pi,39)[1:]
            rows=[[blister_point(side,y,t) for t in curve] for y in stations]
            skin(g,"F",rows,False,side<0)
            j=0 if lo<13. else -1
            patch(g,"F",rows[j],side>0 if not j else side<0)
            j=-1 if lo<13. else 0
            patch(g,"h",rows[j],side<0 if j else side>0)
            tube(g,"I",rows[j],.009,7)
        # A shallow cantilever roof leaves both folded wheels accessible.
        stations=interval(16.078,19.936,45)
        shape=[]
        for y in stations:
            x0,w,cz,h=blister(y)
            points=[(x0,cz+h),(1.63,3.998),(1.982,3.996),(2.32,3.986),(2.648,3.945),
                    (2.748,3.922),(2.818,3.878),(2.874,3.806),(2.89,3.72),
                    (2.88,3.683),(2.852,3.671),(2.834,3.759),(2.8,3.808),
                    (2.74,3.853),(2.64,3.882),(2.246,3.924),(x0,3.92)]
            shape.append([(side*u,y,z) for u,z in points])
        i=len(g[2])
        skin(g,"F",shape,True,side<0,True)
        g[2][i:-2]=[c for row in shape[:-1] for c in ["F"]*9+["I"]+["h"]*7]
        for y in (13.875,14.82,20.221,21.222):
            tube(g,"I",[blister_point(side,y,t) for t in interval(0.,pi,49)],.005,7)
        for y in (13.77,14.69):
            p=blister_point(side,y,1.671)
            axially(g,"I",p[0],y,p[2],.024,.044,28)
            axially(g,"G",p[0]+side*.014,y,p[2],.008,.029,22)
        finish(root,"gear_sponson",g)

def trunnion_box(root):
    ox,y,z=main_centre()
    for s in (1,-1):
        g=sheet()
        for ya in (16.161,16.737,17.028,17.467,17.906,18.345,18.784,19.223,19.662,19.887):
            moulding(g,"h",(s*1.61,ya,2.36),(s*1.61,ya,3.935),.047,.039,.012,AY)
            moulding(g,"h",(s*1.591,ya,3.912),(s*2.456,ya,3.912),.044,.035,.008)
        rows=[]
        for ya in interval(16.075,19.936,27):
            rows.append([(s*1.56,ya,3.931),(s*1.605,ya,3.931),(s*1.619,ya,3.88),
                         (s*1.62,ya,2.516),(s*1.604,ya,2.367),(s*1.534,ya,2.36)])
        skin(g,"h",rows,True,s<0,True)
        for h in (2.661,2.886,3.531,3.725):
            cylinder(g,"X",(s*1.624,16.079,h),(s*1.624,19.939,h),.024,12)
        # The bush remains fixed. A running clearance separates its flange
        # from the rotating shoulder.
        axially(g,"X",s*1.633,y,z,.108,.289,36)
        axially(g,"S",s*1.677,y,z,.022,.24,42)
        for t in circle(14):
            axially(g,"L",s*1.681,y+.258*sin(t),z+.258*cos(t),.021,.018,6)
        for y0 in (16.26,16.81):
            moulding(g,"l",(s*1.584,y0,3.096),(s*1.608,y0,3.923),.061,.174,.022,AY)
        for j in (0,1):
            points=[(s*(1.64+j*.021),ya,h) for ya,h in [(16.15,3.506),(16.327,3.686),(17.46,3.744),
                (18.85,3.766),(19.504,3.758),(19.809,3.568),(19.82,3.049),(19.615,2.911)]]
            tube(g,"G" if j else "L",points,.01,9)
        # Fixed coaming tucked into the outer wall in the tail of the bay.
        for ya in (19.852,19.919):
            cylinder(g,"X",(s*1.681,ya,3.741),(s*2.659,ya,3.741),.041,12)
        finish(root,"trunnion_box",g)


def gear_cavity(root):
    blister_skin(root)
    trunnion_box(root)


# Assembly: gear_shutters

def belly_trays(root):
    # Aft tray opens just before the wheels turn aft. Both trays close once
    # the torque links have passed through the plane of the fairing.
    for s in (1,-1):
        for i,(y0,y1) in enumerate(((16.154,17.019),(17.04,19.894))):
            root_x=1.654 if i else 1.97
            pin=(s*root_x,16.166,2.487)
            g=sheet()
            rows=[]
            for y in interval(y0,y1,38):
                c=1.159-.056*ease((y-19.24)/.69)
                if not i:
                    c=2.812-root_x+.006*ease((y-16.495)/.41)
                uv=[(-.007,.0),(.021,.016),(.097,.023),(c*.58,.025),(c-.097,.031),
                    (c-.012,.036),(c,.002),(c-.032,-.004),(c*.48,-.007),(.059,-.003)]
                rows.append([(s*(root_x+x),y,2.487+v) for x,v in uv])
            skin(g,"F",rows,True,s<0,True)
            for ya in interval(y0+.075,y1-.072,15 if i else 6):
                cylinder(g,"h" if i else "F",(s*(root_x+.044),ya,2.51),(s*(2.724 if i else 2.715),ya,2.51),.007,8)
            for ya in interval(y0+.081,y1-.081,6 if i else 3):
                cylinder(g,"G",(s*root_x,ya-.056,2.487),(s*root_x,ya+.056,2.487),.012,15)
            p=Vector(pin)
            if i:
                cover=moving_mesh(root,"aft_gear_shutter",g,p,AY,s*90.,.0,.08)
                cover["sequence"]=[0.,0.,.09,1.,.412,1.,.587,0.,1.,0.]
            else:
                mat=Quaternion(AY,s*radians(90.))
                g[0][:]=[p+mat@(Vector(q)-p) for q in g[0]]
                moving_mesh(root,"main_bay_shutter",g,p,AY,-s*90.,.414,.58)

def well_seals(root):
    for s in (1,-1):
        g=sheet()
        lines=[]
        for t in interval(-pi*.5,pi*.5,54):
            y0=19.259+.594*cos(t)
            z=3.207+.586*sin(t)
            x=2.866-.018*abs(sin(t))
            lines.append([(s*x,y0,z),(s*(x-.017),y0+.006,z),
                          (s*(x-.018),19.96,z),(s*(x-.009),19.951,z)])
        skin(g,"F",lines,True,s<0,True)
        tube(g,"I",[p[0] for p in lines],.007,7)
        rows=[]
        for y in schedule([(16.081,8),(16.311,8),(16.641,23),(18.202,10),
                             (18.608,12),(18.833,14),(19.283,0)]):
            low=spline([(16.081,3.286),(16.132,3.338),(16.231,3.513),(16.49,3.571),
                       (16.755,3.523),(17.1,3.514),(17.721,3.517),(18.2,3.531),
                       (18.387,3.596),(18.702,3.785),(19.11,3.817),(19.283,3.785)],y)[0]
            rows.append([(s*2.819,y,3.866),(s*2.833,y,3.809),(s*2.833,y,low+.019),
                         (s*2.828,y,low),(s*2.818,y,low+.017)])
        skin(g,"F",rows,True,s<0,True)
        tube(g,"I",[row[3] for row in rows],.004,7)
        rows=[]
        stations=schedule([(16.081,8),(16.31,12),(16.739,10),(17.254,8),(17.718,5),
                      (17.814,5),(17.976,5),(18.039,10),(18.57,11),(18.816,16),(19.281,0)])
        for y in stations:
            h=spline([(16.081,3.282),(16.126,3.169),(16.253,3.023),(16.46,2.968),
                       (16.748,3.013),(17.111,3.012),(17.694,3.015),(17.736,3.008),
                       (17.775,2.815),(17.813,2.789),(17.993,2.795),(18.068,2.997),
                       (18.38,3.031),(18.599,3.032),(18.662,3.014),(18.711,2.906),
                       (18.967,2.711),(19.281,2.621)],y)[0]
            rows.append([(s*x,y,z) for x,z in [(2.828,2.487),(2.828,h-.019),(2.838,h),
                        (2.844,h-.019),(2.844,2.565),(2.834,2.496)]])
        skin(g,"F",rows,True,s<0,True)
        tube(g,"I",[row[2] for row in rows],.004,7)
        rows=[]
        for y in interval(19.263,19.936,24):
            h=spline([(19.263,2.62),(19.499,2.655),(19.787,2.91),(19.862,3.127),(19.936,3.228)],y)[0]
            rows.append([(s*x,y,z) for x,z in [(2.821,2.488),(2.821,h-.015),(2.833,h),
                         (2.844,h-.022),(2.844,2.544),(2.829,2.491)]])
        skin(g,"F",rows,True,s<0,True)
        rows=[]
        for z in interval(2.508,3.812,36):
            y=16.136+.042*exp(-((z-3.27)/.081)**2)
            rows.append([(s*x,u,z) for x,u in [(2.842,16.071),(2.845,y),(2.822,y),(2.822,16.071)]])
        skin(g,"F",rows,True,s<0,True)
        rows=[]
        for y in interval(16.078,19.94,24):
            rows.append([(s*x,y,z) for x,z in [(1.45,2.292),(1.525,2.352),
                         (1.588,2.465),(1.619,2.49),(1.626,2.516),(1.594,2.54),(1.46,2.541)]])
        skin(g,"F",rows,True,s>0,True)
        # A tapered cheek ties the blister to the step. A fork in the
        # trailing side leaves room for the retracting torque strut.
        tab=[(14.82,1.596,1.886),(14.976,1.754,1.799),(15.178,1.868,1.731),
             (15.489,1.965,1.705),(15.902,2.071,1.698),(16.067,2.103,1.705)]
        stations=interval(14.82,16.067,47)
        rows=[]
        for y in stations:
            x,h=spline(tab,y)
            sec=hull_form(y)
            inner=min(x-.091,max(1.467,breadth(sec,y,max(h,sec[4]))-.026))
            line=[(inner,2.712),(x-.073,2.715),(x-.028,2.648),(x-.009,2.557),
                  (x,2.452),(x,h+.058),(x-.004,h+.019),(x-.018,h+.004),
                  (x-.044,h),(inner,h-.007),(inner,h+.071)]
            rows.append([(s*u,y,z) for u,z in line])
        skin(g,"W",rows,True,s<0,True)
        for h in (1.823,1.984,2.148,2.306,2.462):
            line=[]
            for y in stations:
                x,z=spline(tab,y)
                line.append((s*(x+.001),y,max(h,z+.061)))
            tube(g,"F",line,.0019,6)
        for y in (14.987,15.384,15.963,16.036):
            x,z=spline(tab,y)
            for u in interval(z+.047,2.522,18):
                axially(g,"I",s*x,y,u,.008,.005,8)
        x,z=spline(tab,16.036)
        tube(g,"I",[(s*x,16.036,h) for h in interval(z+.019,2.541,18)],.003,6)
        for j in (-1,1):
            p=(s*2.042,16.083,1.865+.098*j)
            axially(g,"T",p[0],p[1],p[2],.093,.031,16)
        for z in (1.743,1.996):
            moulding(g,"L",(s*1.992,16.082,z),(s*2.124,16.082,z),.042,.032,.005)
        for h in (2.141,2.554):
            moulding(g,"h",(s*2.056,16.087,h),(s*2.508,16.087,h),.034,.045,.008)
        moulding(g,"h",(s*2.494,16.087,2.14),(s*2.494,16.087,2.566),.036,.051,.007)
        for h in interval(2.196,2.496,6):
            p=(s*2.498,16.102,h)
            cylinder(g,"S",p,vec(p,AY,.008),.008,8)
        for h in (2.226,2.431):
            p=(s*2.341,16.08,h)
            cylinder(g,"X",p,vec(p,AY,.018),.057,24)
            ring(g,"h",vec(p,AY,.022),AY,.054,.007,24,8)
            cylinder(g,"S",p,vec(p,AY,.021),.042,24)
        rows=[]
        for y in interval(16.116,17.02,12):
            rows.append([(s*x,y,z) for x,z in [(1.536,2.494),(1.953,2.518),(1.956,2.486),(1.527,2.422)]])
        skin(g,"F",rows,True,s<0,True)
        for h in (1.744,1.992):
            moulding(g,"F",(s*2.035,16.092,h),(s*2.193,16.105,h),.044,.029,.005)
        moulding(g,"T",(s*2.113,16.086,1.847),(s*2.239,16.085,1.857),.026,.083,.008)
        for y in (16.147,16.909,17.116,18.022,18.937,19.817):
            axially(g,"L",s*1.627,y,2.487,.029,.019,14)
        finish(root,"bay_coaming",g)


def gear_shutters(root):
    belly_trays(root)
    well_seals(root)


# Assembly: wing_geometry

def pressure_collar(root):
    tab=glove_table()
    g=sheet()
    rows=[]
    for y,w,h,k in fair_profile(tab,6):
        cz=.5*(h+k)
        d=.5*(h-k)
        pts=[]
        for t in circle(116):
            c=cos(t)
            z=cz+d*c
            x=sin(t)*w
            if c>.0:
                z+=.46*d*c*sin(t)**2
            pts.append((x,y,z))
        rows.append(pts)
    skin(g,"W",rows,True,False,True)
    finish(root,"wing_glove",g)

def upper_wing(root):
    for side in (1,-1):
        g=sheet()
        sections=schedule([(0.,10),(2.,26),(6.744,15),(9.173,21),(12.423,32),(17.71,10),
                          (19.092,6),(19.268,6),(19.364,7),(19.392,5),(19.4,0)])
        rows=[wing_loop(side,x,main_profile(x),0.,flap_gap(x)-.00165,68) for x in sections]
        skin(g,"W",rows,True,side<0,True)
        for a,b in ((0.,1.956),(6.744,6.751),(12.411,12.438),(19.104,19.4)):
            xs=interval(a,b,20)
            if a>19.:
                xs=[a]+[x for x in sections if x>a]
            rows=[wing_loop(side,x,main_profile(x),flap_gap(x)-.00165,1.,34) for x in xs]
            skin(g,"W",rows,True,side<0,True)
        for face in (-1,1):
            rail=[plan(side,x,flap_gap(x)-.007,face,.001) for x in sections if 1.94<x<19.096]
            tube(g,"I",rail,.0038,6)
        finish(root,"wing",g)


def wing_geometry(root):
    pressure_collar(root)
    upper_wing(root)


# Assembly: flap_system

def trailing_panels(root):
    for side in (1,-1):
        for i,(a,b) in enumerate(split_sections()):
            g=sheet()
            fixed=i==2
            xs=interval(a,b,48)
            p=hinge_center(side,a)
            axis=norm(hinge_center(side,b)-p)
            rows=[]
            for x in xs:
                sec=main_profile(x)
                gap=flap_gap(x)+(.008 if not fixed else .015)
                outline=wing_loop(side,x,sec,gap,1.,38)
                section=[]
                for v in outline:
                    y=v[1]
                    w=clamp((y-lerp(sec[0],sec[1],gap))/.226)
                    mid=camber_line(sec,(y-sec[0])/(sec[1]-sec[0]))
                    section.append((v[0],y,mid+(v[2]-mid)*(.795+.205*sqrt(w))))
                rows.append(section)
            skin(g,"F" if fixed else "W",rows,True,side<0,True)
            for x in interval(a+.088,b-.093,10 if fixed else 8):
                for h in (.834,.961):
                    for face in (-1,1):
                        r=plan(side,x,h,face,.001)
                        cylinder(g,"I",vec(r,AZ,-.002),vec(r,AZ,.003),.011,8)
            if fixed:
                for x in interval(a+.388,b-.312,8):
                    q=Vector(plan(side,x,1.,0))
                    cylinder(g,"G",q-Vector(AY)*.09,q+Vector(AY)*.117,.006,9,.0035)
                    cylinder(g,"L",q-Vector(AY)*.083,q+Vector(AY)*.016,.009,9)
                moving_mesh(root,"aileron",g,p,axis,7.1,.542,.74,"aileron")
            else:
                pads=[x for x in track_ribs() if a<x<b]
                for x in pads:
                    flap_aft_body(g,side,x)
                heat_tile(g,side,pads[0],pads[1],True)
                flap=finish(root,"fowler_flap",g,p,p)
                animate(flap,"flap",axis,-17.*side,(.0,.357,-.103))
                timed(flap,.456,.704)

def canoe_fairings(root):
    for side in (1,-1):
        for x in track_ribs():
            p=Vector(plan(side,x,.78,-1))
            g=sheet()
            # The fixed track terminates just ahead of the rotating shoe.
            tab=[
                (-2.04,.062,.016),(-1.958,.148,.074),(-1.755,.293,.138),
                (-1.429,.344,.166),(-1.041,.362,.182),(-.794,.396,.189),
                (-.608,.487,.194),(-.42,.591,.193),(-.343,.651,.19),
                (-.314,.667,.179)]
            rows=fairing_lobe(g,side,x,tab,"f")
            for row in (rows[17],rows[34]):
                tube(g,"G",row,.004,7,True)
            center=p+Vector((0.,-.382,-.438))
            tail=center+Vector((0.,.29,.0))
            cylinder(g,"T",center,tail,.085,24)
            ring(g,"u1",vec(tail,AY,-.043),AY,.085,.014,22,7)
            for d in (-1,1):
                p0=vec(tail,AX,.086*d)
                cylinder(g,"S",p0,vec(p0,AY,.038),.017,13)
            finish(root,"flap_track",g)
        g=sheet()
        for a,b in ((3.068,5.674),(8.167,11.247)):
            heat_tile(g,side,a,b,False)
        finish(root,"exhaust_shield",g)


def flap_system(root):
    trailing_panels(root)
    canoe_fairings(root)


# Assembly: stabilising_floats

def floats(root):
    for s in (1,-1):
        g=sheet()
        origin=s*pontoon_x()
        rows=[]
        cols=["W"]*32+["F","B","B"]+["z"]*21
        for y in schedule([(12.529,9),(12.592,8),(12.753,8),(13.453,8),(14.941,14),
                           (16.442,4),(16.516,9),(17.88,7),(18.386,0)]):
            top,w,lip,keel,d=outrigger_section(y)
            h=lip+d
            line=[]
            for t in interval(.0,pi*.5,32):
                line.append((w*.986*sin(t),h+(top-h)*cos(t)**.94))
            line.extend([(.989*w,h-.067*d),(w,h-.89*d),(.995*w,lip),(.945*w,lip-.011)])
            line.extend([chine_run(y,u) for u in interval(.923,.0,19)])
            rows.append([(origin+a,y,b) for a,b in line]+[(origin-a,y,b) for a,b in line[-2:0:-1]])
        i=len(g[1])
        skin(g,"W",rows,True,False,True)
        palette=cols+list(reversed(cols))
        g[2][i:-2]=palette*(len(rows)-1)
        g[2][-1]="B"
        finish(root,"wing_float",g)

def float_ribs(root):
    for s in (1,-1):
        g=sheet()
        x=s*pontoon_x()
        line=[]
        for y in interval(12.726,18.305,75):
            line.append((x,y,outrigger_section(y)[3]))
        tube(g,"z",line,.009,8)
        for side in (-1,1):
            for y in (12.989,13.51,14.08,14.66,15.23,15.85,16.441,17.08,17.664,18.05):
                top,w,h,k,d=outrigger_section(y)
                path=[]
                for t in interval(.0,pi*.5,25):
                    path.append((x+side*.986*w*sin(t),y,h+d+(top-h-d)*cos(t)**.94))
                tube(g,"F",path,.0036,6)
                path=[]
                for t in interval(.942,.001,23):
                    u,v=chine_run(y,t)
                    path.append((x+side*u,y,v))
                tube(g,"z",path,.003,6)
                for t in interval(.041,.871,15):
                    u,v=chine_run(y,t)
                    p=(x+side*u,y,v)
                    cylinder(g,"d",vec(p,AZ,-.0048),vec(p,AZ,.008),.005,6)
            for r in (.29,.57,.86):
                pts=[]
                for y in interval(12.862,18.23,80):
                    a,b=chine_run(y,r)
                    pts.append((x+side*a,y,b))
                tube(g,"z",pts,.0045,6)
                for y in interval(12.943,18.266,71):
                    a,b=chine_run(y,r)
                    p=(x+side*a,y,b)
                    cylinder(g,"d",vec(p,AZ,-.005),vec(p,AZ,.006),.0065,6)
            for y in interval(12.863,18.3,81):
                h,w,z,k,d=outrigger_section(y)
                p=(x+side*.973*w,y,z+d+.031)
                axially(g,"F",p[0],y,p[2],.026,.0054,7)
        finish(root,"float_rivets",g)

def float_pylons(root):
    # Five members per float. Faired end fittings widen into the upper
    # and lower attachment plates instead of constant section steel tubes.
    for s in (1,-1):
        g=sheet()
        for j,(a,b,r,w) in enumerate([
            ((15.216,14.492,3.808),(15.037,15.352,6.064),.081,.162),
            ((15.21,16.342,3.664),(15.057,16.702,6.085),.075,.16),
            ((15.21,16.154,3.986),(15.032,15.496,5.736),.071,.118),
            ((14.961,14.595,3.808),(13.739,15.32,6.016),.042,.079),
            ((14.963,16.36,3.664),(13.728,16.688,6.083),.041,.081)
        ]):
            p=Vector((s*a[0],a[1],a[2]))
            q=Vector((s*b[0],b[1],b[2]))
            u,v,basis=triad(q-p,AY)
            rows=[]
            for t in schedule([(0.,7),(.114,6),(.462,8),(.88,7),(1.,0)]):
                center=p.lerp(q,t)
                edges=1.+2.72*exp(-t*23.)+3.2*exp((t-1.)*24.) if j!=2 else 1.+.35*(t-.5)**2
                rows.append([center+u*(r*edges*sin(z)*(1.-.23*cos(z)))+basis*(w*(1.+(edges-1.)*.52)*cos(z)) for z in circle(32)])
            skin(g,"F",rows,True,False,True)
            if j!=2:
                x1=b[0]
                sec=main_profile(x1)
                def point(k,dy,off):
                    x=x1+k
                    profile=main_profile(x)
                    return plan(s,x,clamp((b[1]+dy-profile[0])/(profile[1]-profile[0])),-1,off)
                path=[]
                for t in (1.,.983,.925,.86,.017):
                    path.append([point(r*3.71*t*cos(vv),w*2.68*t*sin(vv),.001+.016*ease((1.-t)/.27)) for vv in circle(35)])
                skin(g,"F",path,True,s>0)
                for z in circle(12):
                    where=point(r*3.31*cos(z),w*2.387*sin(z),.0092)
                    cylinder(g,"I",where,vec(where,AZ,-.006),.009,8)
            else:
                bead(g,"F",q,(.095,.19,.153))
        finish(root,"float_struts",g)


def stabilising_floats(root):
    floats(root)
    float_ribs(root)
    float_pylons(root)


# Assembly: airscrews

def blade_station(r):
    # Built in a rotating frame. Root shoulders change from near-round
    # pitch bearings through thick sections into swept, rounded blade tips.
    return spline([
        (.326,.0,.152,.142,46.),(.383,.0,.166,.146,46.),
        (.414,.0,.199,.133,45.),(.457,.002,.269,.101,44.),
        (.52,.003,.313,.077,40.5),(.762,.008,.381,.061,35.2),
        (1.037,.023,.412,.048,30.4),(1.302,.031,.425,.039,26.2),
        (1.497,.031,.438,.033,23.7),(1.653,.027,.419,.029,22.8),
        (1.789,.012,.355,.024,21.5),(1.89,-.017,.259,.023,20.1),
        (1.972,-.047,.164,.018,19.8),(2.002,-.059,.103,.015,19.6),
        (2.016,-.062,.058,.012,19.4),(2.023,-.059,.015,.006,19.3)
    ],r)


def blade_uv(r,u,face,off=.0,sec=None):
    x0,chord,d,angle=sec or blade_station(r)
    a=radians(angle)
    w=4.*u*(1.-u)
    c=(u-.475)*chord
    lift=face*(d*.52*sqrt(max(.0,w))*(.838+.352*u)+.00084+off)+w*.011*ease((r-.416)/.2)
    return x0+c*cos(a)-lift*sin(a), -c*sin(a)-lift*cos(a), r


def aerofoil():
    g=sheet()
    rs=schedule([(.326,5),(.414,5),(.52,9),(1.037,12),(1.497,7),(1.79,4),
                 (1.866,5),(1.972,3),(2.002,4),(2.023,0)])
    for face in (1,-1):
        # Continuous edge abrasion strip. Adjacent panels meet on their
        # precise borders without interpenetrating the yellow tip.
        for a,b in ((.326,1.497),(1.497,1.866),(1.866,2.023)):
            for i,(u0,u1,n) in enumerate(((.0,.919,19),(.919,1.,7))):
                rows=[]
                for r in rs:
                    if a-.0001<r<b+.0001:
                        sec=blade_station(r)
                        rows.append([blade_uv(r,u,face,sec=sec) for u in interval_cos(u0,u1,n)])
                col="i" if a>1.4 and i else ("Y" if a>1.8 else ("u1" if i else "f"))
                skin(g,col,rows,False,face<0)
        for shift,units,w in ((.39,17,.222),(.483,15,.189),(.587,8,.103)):
            for poly in small_type(w,units):
                pts=[blade_uv(.696+u,shift-v*3.91,face,.00185) for u,v in poly]
                patch(g,"Y",pts,face<0)
        for i in (-1,1):
            pts=[blade_uv(.555+(.026*i if j==1 else 0.),.42+d,face,.0035)
                 for j,d in enumerate((-.042,.0,.042))]
            tube(g,"Y",pts,.0028,5)
    for u in (0.,1.):
        rows=[[blade_uv(r,u,s) for s in (-1,1)] for r in rs]
        skin(g,"i" if u else "f",rows,False,u>.5)
    for r,col in ((.326,"G"),(2.023,"Y")):
        rows=[[blade_uv(r,u,s) for u in interval_cos(.0,1.,24)] for s in (-1,1)]
        skin(g,col,rows,False,r>1.)
    for r1,r2,rad,col in ((.314,.366,.122,"T"),(.365,.381,.129,"u1"),(.38,.406,.117,"G")):
        cylinder(g,col,(.0,.0,r1),(.0,.0,r2),rad,40,chamfer=.004)
    ring(g,"i",(.0,.0,.383),AZ,.118,.0035,42,7)
    return g


def airscrews(root):
    body=sheet()
    dome=[(-.646,.014),(-.643,.054),(-.621,.128),(-.571,.209),(-.522,.251),
          (-.461,.293),(-.388,.329),(-.317,.352),(-.216,.372),(-.147,.381),
          (-.111,.383),(-.026,.387),(.126,.397),(.19,.4),(.205,.393)]
    lathe(body,"f",ZERO,AY,fair_profile(dome,3),84,True)
    lathe(body,"u1",ZERO,AY,[(-.153,.38),(-.151,.384),(-.145,.384),(-.144,.381)],84)
    lathe(body,"G",ZERO,AY,[(.191,.397),(.193,.402),(.205,.402),(.21,.394)],84)
    for t in circle(18):
        p=Vector((sin(t),0.,cos(t)))
        q=p*.38+Vector(AY)*(-.174)
        cylinder(body,"T",q-p*.004,q+p*.002,.0055,9)
    spinner=None
    blade=None
    for pos,phase in power_pads():
        m=attach(root,"propeller",None,pos)
        animate(m,"propeller",AY,383.)
        spinner=duplicate(m,spinner,ZERO) if spinner else finish(m,"spinner",body)
        for i in range(6):
            blade=duplicate(m,blade,ZERO) if blade else finish(m,"scimitar",aerofoil())
            blade.rotation_euler.y=radians(phase+60.*i)


# Assembly: propulsion

def cowl_stations():
    middle=[4.203-.659*cos(t) for t in interval(0.,pi,48)]
    return schedule([(.222,4),(.291,8),(.587,5),(.855,12),(2.332,8),(3.01,6),
                     (3.544,0)])[:-1]+middle+interval(4.862,5.673,19)[1:]


def turboprop_cowls(root):
    g=sheet()
    ys=cowl_stations()
    for side in (-1,1):
        rows=[[],[],[]]
        for y in ys:
            sec=cowl_frame(y)
            w,a,b,d=sec
            t1=acos(min(.61,.123/a))
            t2=acos(-.087/b) if b>.09 else pi-.452
            if b<.139:
                t2=min(t2,pi-.465)
            if 3.544<y<4.862:
                cut=asin(.363*sqrt(max(0.,1.-((y-4.203)/.659)**2))/w)
            else:
                cut=.0
            for j,(ta,tb,n) in enumerate(((0.,t1,23),(t1,t2,6),(t2,pi-cut,31))):
                rows[j].append([cowl_xyz(side,y,t,sec=sec) for t in interval(ta,tb,n)])
        for col,panel in zip(("W","B","d"),rows):
            skin(g,col,panel,False,side<0)
    # The intake starts behind the propeller, not on its rotation plane.
    lathe(g,"G",ZERO,AY,[(.322,.387),(.26,.392),(.226,.408),(.222,.421),
                         (.221,.449),(.225,.454),(.231,.463)],96)
    lathe(g,"K",ZERO,AY,[(.312,.183),(.312,.414)],96)
    lathe(g,"T",ZERO,AY,[(.212,.182),(.218,.204),(.37,.222)],48,True)
    ring(g,"K",(.0,.234,.0),AY,.443,.011,96,9)
    for i,t in enumerate(circle(32)):
        p=Vector((sin(t),0.,cos(t)))
        u=Vector((cos(t),0.,-sin(t)))
        o=p*.20+Vector(AY)*.249
        b=p*.405+u*.046+Vector(AY)*.254
        moulding(g,"S",o,b,.011,.054,.004,AY)
    # Dropped oil-cooler fairing and recessed chin scoop.
    rows=[]
    tab=[(.276,.195,-.597,.116),(.295,.223,-.591,.147),(.331,.27,-.587,.171),
         (.442,.339,-.579,.229),(.644,.387,-.573,.263),(.922,.382,-.574,.263),
         (1.242,.364,-.556,.243),(1.613,.353,-.509,.216),(1.843,.323,-.466,.183),
         (2.071,.262,-.407,.137),(2.144,.192,-.35,.09)]
    for y,w,c,h in fair_profile(tab,6):
        rows.append([(w*sin(t),y,c+h*cos(t)) for t in circle(56)])
    skin(g,"d",rows,True)
    mouth=rows[0]
    throat=[]
    for y,w,h in ((.272,.187,.107),(.285,.177,.099),(.33,.167,.088),(.553,.152,.079)):
        throat.append([(w*sin(t),y,-.604+h*cos(t)) for t in circle(56)])
    skin(g,"z",[mouth]+throat[:2],True,True)
    skin(g,"K",throat[1:],True,True)
    patch(g,"K",throat[-1],True)
    # Seat the bars in both walls of the tapered oval, just behind the lip.
    u=(.36-.33)/(.553-.33)
    width=lerp(.167,.152,u)
    height=lerp(.088,.079,u)
    for x in interval(-.137,.137,14):
        h=height*sqrt(1.-(x/width)**2)+.004
        cylinder(g,"S",(x,.36,-.604-h),(x,.36,-.604+h),.004,12,chamfer=.001)
    tube(g,"m",rows[25],.005,7,True)
    for y,w,c,h in (tab[5],tab[6],tab[7],tab[8]):
        for side in (-1,1):
            z=c-h*.843
            cylinder(g,"m",(side*w*.52,y,z+.014),(side*w*.52,y,z-.03),.014,10)
    drain=(.0,1.114,-.798)
    cylinder(g,"z",drain,vec(drain,AZ,-.086),.027,18)
    cylinder(g,"E",vec(drain,AZ,-.084),vec(drain,AZ,-.096),.021,18)
    src=None
    for pos,phase in power_pads():
        src=duplicate(root,src,pos) if src else finish(root,"nacelle",g,pos)

def jet_pipes(root):
    g=sheet()
    # The aperture is modelled in the nacelle itself. Each elliptical
    # return through the skin leads into a progressively deeper inner duct.
    angles=circle(96)
    rows=[]
    for a,b,d in ((.364,.662,.0),(.36,.655,.006),(.355,.651,.005),(.351,.645,-.017),
                  (.35,.628,-.036),(.357,.634,-.046)):
        rows.append(exhaust_ring(a,b,d,angles))
    # Close the annular shadow beneath the wing skin, keeping the inner
    # duct proud of it all the way around the lip.
    rows.append([(.357*sin(t),4.203+.634*cos(t),-.245) for t in angles])
    skin(g,"z",rows[:5],True)
    skin(g,"K",rows[4:],True)
    patch(g,"K",rows[-1])
    rows=[]
    for a,b,d,delta in ((.296,.516,-.142,.0),(.304,.537,-.062,.016),(.302,.54,.016,.039),
                        (.297,.534,.046,.055),(.291,.523,.053,.056),
                        (.279,.511,.049,.055),(.274,.504,.023,.034),(.265,.473,-.061,.0),
                        (.234,.387,-.168,-.13),(.214,.347,-.234,-.187)):
        ring_pts=[exhaust_point(4.203+delta+b*cos(t),a*sin(t),d) for t in angles]
        rows.append([(x,y,min(z,-.264)) for x,y,z in ring_pts])
    skin(g,"S",rows[:3],True)
    skin(g,"E",rows[2:7],True)
    skin(g,"S",rows[6:8],True)
    rows.append([(.21*sin(t),4.003+.347*cos(t),-.255) for t in angles])
    skin(g,"K",rows[7:],True)
    patch(g,"K",rows[-1])
    for t in circle(52):
        p=exhaust_point(4.203+.724*cos(t),.407*sin(t),.001)
        n=norm((.631*sin(t),.113,-1.))
        cylinder(g,"m",vec(p,n,-.002),vec(p,n,.005),.009,8)
    tube(g,"m",exhaust_ring(.437,.78,.001,angles),.005,7,True)
    src=None
    for pos,phase in power_pads():
        src=duplicate(root,src,pos) if src else finish(root,"jetpipe",g,pos)

def cowl_details(root):
    g=sheet()
    for side in (-1,1):
        for y,a,b in ((.765,.0,2.69),(2.514,.0,3.14),(3.18,1.79,3.14),(4.75,.0,1.89)):
            arc=[cowl_xyz(side,y,u,.0022) for u in interval(a,b,46)]
            tube(g,"m" if a>1. else "D",arc,.0057,7)
            for i in range(18):
                u=lerp(a,b,(i+.5)/18.)
                q=cowl_xyz(side,y+.033,u,-.002)
                r=cowl_xyz(side,y+.033,u,.005)
                cylinder(g,"L" if u<1.7 else "m",q,r,.0073,8)
        for t,a,b in ((1.207,.765,2.513),(2.125,.765,2.514),(1.855,2.512,4.61),(.271,.765,3.18)):
            path=[cowl_xyz(side,y,t,.002) for y in interval(a,b,21)]
            tube(g,"m" if t>1.8 else "I",path,.0055,6)
        for t,a,count in ((1.38,.884,3),(1.508,1.878,5),(1.934,4.177,9)):
            for y in interval(a,a+.047*(count-1),count-1):
                edge=[cowl_xyz(side,y+u,t+v,.0042) for u,v in roundrect(.028,.212,.014)]
                patch(g,"K",edge,side>0)
                tube(g,"m" if t>1.8 else "D",edge,.0025,6,True)
        for i in range(4):
            y=1.022+.399*i
            p=cowl_xyz(side,y,2.081,.002)
            moulding(g,"E",vec(p,AY,-.047),vec(p,AY,.047),.025,.012,.004,AZ)
            p=cowl_xyz(side,y,1.243,.002)
            moulding(g,"P",vec(p,AY,-.05),vec(p,AY,.05),.025,.013,.004,AZ)
        for y,t in ((1.36,.536),(2.91,2.53)):
            path=[cowl_xyz(side,y+u,t+v,.003) for u,v in roundrect(.289,.319,.031)]
            tube(g,"m" if t>1.8 else "I",path,.004,7,True)
            for poly in small_type(.102,8):
                patch(g,"W" if t>1.8 else "D",[cowl_xyz(side,y+u*side,t-v,.006) for u,v in poly])
        for t in (2.53,2.63):
            p=cowl_xyz(side,2.565,t,-.011)
            q=cowl_xyz(side,2.565,t,.142)
            cylinder(g,"z",p,q,.009,10)
    src=None
    for pos,phase in power_pads():
        src=duplicate(root,src,pos) if src else finish(root,"cowling_panels",g,pos)


def propulsion(root):
    turboprop_cowls(root)
    jet_pipes(root)
    cowl_details(root)


# Assembly: directional_tail

def vertical_plane(root):
    g=sheet()
    rows=[]
    zs=schedule([(4.717,8),(5.137,10),(5.442,17),(6.601,13),(6.759,6),(7.015,34),
                 (10.238,8),(10.713,10),(11.302,0)])
    for z in zs:
        sec=tail_fin_sec(z)
        rows.append(yaw_loop(z,0.,yaw_edge(sec,z,-.032),62))
    skin(g,"W",rows,True,True,True)
    for z0,z1 in ((4.831,5.099),(10.403,10.976)):
        rows=[]
        for z in interval(z0,z1,12):
            sec=tail_fin_sec(z)
            rows.append(yaw_loop(z,yaw_edge(sec,z,-.022),1.,29))
        skin(g,"W",rows,True,True,True)
    # The root shoe rolls onto the afterbody instead of ending in a hard T.
    rows=[]
    tab=[(24.045,.124,5.217,5.061),(24.69,.237,5.268,4.947),(25.558,.344,5.372,4.836),
         (28.09,.394,5.409,4.748),(30.448,.428,5.421,4.729),(31.139,.408,5.367,4.774),
         (32.795,.321,5.264,4.871),(33.342,.281,5.234,5.021),(33.749,.13,5.121,5.03)]
    for y,w,hi,lo in fair_profile(tab,9):
        rows.append([(w*sin(t),y,lerp(lo,hi,.5+.5*cos(t))) for t in circle(48)])
    skin(g,"W",rows,True,False,True)
    for side in (-1,1):
        path=[fin_mark(side,y,10.445,.002) for y in interval(33.659,36.821,24)]
        tube(g,"I",path,.005,7)
        path=[fin_mark(side,yaw_station(z)-.046,z,.001) for z in interval(5.172,10.39,32)]
        tube(g,"I",path,.005,7)
        for y in interval(33.66,36.823,27):
            p=fin_mark(side,y,10.418,-.003)
            cylinder(g,"I",p,vec(p,AX,side*.009),.008,8)
    finish(root,"dorsal_fin",g)

def weather_helm(root):
    g=sheet()
    rows=[]
    at=(.0,yaw_station(5.302),5.302)
    axis=(0.,.552,1.)
    for z in schedule([(5.144,5),(5.31,51),(10.305,3),(10.35,0)]):
        sec=tail_fin_sec(z)
        gap=.032+.239*ease((5.302-z)/.178)
        rows.append(yaw_loop(z,yaw_edge(sec,z,gap),1.,43))
    skin(g,"W",rows,True,True,True)
    for z in (5.703,7.241,9.04,10.06):
        center=(.0,yaw_station(z)+.062,z)
        cylinder(g,"D",vec(center,norm(axis),-.06),vec(center,norm(axis),.06),.056,18,chamfer=.006)
    for side in (-1,1):
        for z in interval(5.298,10.307,22):
            y=tail_fin_sec(z)[1]-.054
            p=fin_mark(side,y,z,-.001)
            cylinder(g,"I",p,vec(p,AX,side*.0045),.005,8)
    o=finish(root,"rudder",g,at,at)
    animate(o,"rudder",axis,14.)

def tail_housing(root):
    g=sheet()
    # Square cut afterbody holds the adjustment housing and beacon mount.
    tab=[
        (33.216,.015,10.409,10.465,.0),(33.322,.095,10.334,10.774,.07),
        (33.469,.214,10.323,11.123,.08),(33.592,.287,10.368,11.317,.094),
        (33.746,.334,10.396,11.459,.119),(33.948,.371,10.423,11.56,.119),
        (34.166,.399,10.452,11.601,.17),(34.443,.42,10.478,11.622,.232),
        (34.787,.431,10.496,11.629,.247),(35.19,.421,10.522,11.612,.254),
        (35.661,.395,10.518,11.572,.276),(36.493,.335,10.509,11.464,.299),
        (37.33,.267,10.499,11.337,.319),(38.184,.153,10.472,11.211,.426),
        (38.712,.084,10.447,11.123,.56),(38.83,.062,10.439,11.1,.594)]
    rows=[]
    for y,w,lo,hi,f in fair_profile(tab,5):
        rows.append([(w*sin(t)*(1.+f*cos(t)**2),y,lerp(lo,hi,.5+.5*cos(t))) for t in circle(68)])
    skin(g,"W",rows,True,False,True)
    for i in (52,63,74):
        tube(g,"I",rows[i],.0035,6,True)
    p=(0.,34.724,11.621)
    bead(g,"P",p,(.077,.13,.028))
    bead(g,"r",vec(p,AZ,.023),(.052,.079,.056))
    for side in (-1,1):
        cylinder(g,"T",(side*.031,38.804,10.943),(side*.031,38.871,10.943),.027,14,.018)
        cylinder(g,"w",(side*.031,38.869,10.943),(side*.031,38.90,10.943),.017,14,.014)
    finish(root,"tail_crown",g)


def directional_tail(root):
    vertical_plane(root)
    weather_helm(root)
    tail_housing(root)


# Assembly: horizontal_stabiliser

def tail_plane(root):
    for side in (-1,1):
        g=sheet()
        xs=schedule([(0.,8),(.396,40),(6.982,4),(7.173,5),(7.34,6),(7.41,5),(7.434,0)])
        rows=[wing_loop(side,x,horizontal_sec(x),0.,pitch_u(x,-.016),53) for x in xs]
        skin(g,"W",rows,True,side<0,True)
        for a,b in ((.0,.382),(7.202,7.434)):
            rows=[wing_loop(side,x,horizontal_sec(x),pitch_u(x,-.016),1.,25)
                  for x in ([a]+[x for x in xs if a<x<b]+[b])]
            skin(g,"W",rows,True,side<0,True)
        for a,b in ((.253,3.758),(3.793,6.791)):
            rows=[]
            for x in interval(a,b,27):
                sec=horizontal_sec(x)
                row=[]
                for face in (-1,1):
                    for t in interval(1.,0.,20) if face<0 else interval(.05,1.,19):
                        q=span_xyz(side,x,sec,.095*t*t,face)
                        v=(side*x,q[1]-.007*(1.-t),q[2]+face*.006*ease(t*6.))
                        row.append(v)
                rows.append(row)
            skin(g,"u1",rows,False,side>0)
        for face in (-1,1):
            for x in (.694,3.775,6.794):
                path=[span_xyz(side,x,horizontal_sec(x),u,face,.001) for u in interval(.126,.731,17)]
                tube(g,"I",path,.004,7)
            path=[span_xyz(side,x,horizontal_sec(x),.596,face,.002) for x in interval(.709,6.994,34)]
            tube(g,"I",path,.0035,7)
        finish(root,"tailplane",g)

def pitch_control(root):
    for side in (-1,1):
        g=sheet()
        rows=[]
        a,b=.433,7.157
        for x in interval(a,b,48):
            sec=horizontal_sec(x)
            rows.append(wing_loop(side,x,sec,pitch_u(x,.027),1.,38))
        skin(g,"F",rows,True,side<0,True)
        for x in (.757,3.71,6.914):
            p,y,z=pitch_xz(x)
            center=(side*x,y+.038,z)
            cylinder(g,"G",vec(center,AX,-.07),vec(center,AX,.07),.044,18,chamfer=.005)
        for x in interval(3.27,7.05,6):
            p=span_xyz(side,x,horizontal_sec(x),1.,0)
            cylinder(g,"G",vec(p,AY,-.03),vec(p,AY,.153),.005,9,.003)
            cylinder(g,"M",vec(p,AY,-.081),vec(p,AY,.011),.009,10)
        p,y,z=pitch_xz(a)
        q,v,w=pitch_xz(b)
        at=(side*p,y,z)
        axis=(side*(q-p),v-y,w-z)
        o=finish(root,"elevator",g,at,at)
        animate(o,"elevator",axis,-12.*side)


def horizontal_stabiliser(root):
    tail_plane(root)
    pitch_control(root)


# Assembly: water_helm

def water_helm(root):
    # Small hydrodynamic blade under the stern. Locked in line in this view.
    g=sheet()
    rows=[]
    for z in interval(2.564,3.005,13):
        sec=(34.413+.156*(z-2.52),35.422-.02*(z-2.52),0.,0.,.117,0.)
        rows.append([(p[2],p[1],z) for p in wing_loop(1,z,sec,0.,1.,37)])
    skin(g,"F",rows,True,True,True)
    cylinder(g,"L",(.0,34.71,2.506),(.0,34.71,3.012),.062,23)
    for z in (2.665,2.89):
        cylinder(g,"M",(0.,34.454,z),(0.,34.238,z+.142),.023,16)
    finish(root,"water_rudder",g)


# Assembly: operator_crest

def clip_inscription(poly,leaf):
    def gap(p):
        y,z=p
        return y-yaw_station(z)-.033 if leaf else yaw_station(z)-y-.033
    out=[]
    for i,b in enumerate(poly):
        a=poly[i-1]
        h,k=gap(a),gap(b)
        if h*k<0.:
            out.append((lerp(a[0],b[0],h/(h-k)),lerp(a[1],b[1],h/(h-k))))
        if k>=.0:
            out.append(b)
    return out


def aviation_emblem(g,side):
    center=34.729
    height=9.218
    def layer(col,faces,d=.005):
        for polygon in faces:
            patch(g,col,[fin_mark(side,center+side*u,height+v,d) for u,v in polygon])
    outer=arc2(.0,.0,.879,.936,n=84)[:-1]
    inner=arc2(.079,.114,.773,.784,n=78)[:-1]
    layer("N",cut_contours([outer,inner],.074))
    arrow=[(-.604,.121),(.909,.991),(-.256,.053)]
    tip=[(.926,1.001),(.104,.026),(-.258,-.02),(-.192,.059)]
    wing=[(.215,.202),(.926,1.001),(.621,.004),(.108,.09)]
    for outline in (arrow,tip,wing):
        layer("p",cut_contours([outline],.041),.009)
    layer("o",cut_contours([[(.222,.307),(.908,.992),(.176,.306)]],.054),.012)
    title=[[(u+.138,v-.338) for u,v in path] for path in inscription("AVIC",.598,.18,step=.032)]
    layer("N",title,.005)


def operator_crest(root):
    fixed=sheet()
    moving=sheet()
    for side in (-1,1):
        aviation_emblem(fixed,side)
        for face in operator_title(2.72,.603,.046):
            poly=[(34.727+side*u,7.668+v) for u,v in face]
            for leaf,film in ((False,fixed),(True,moving)):
                part=clip_inscription(poly,leaf)
                if len(part)>2:
                    patch(film,"N",[fin_mark(side,y,z,.006) for y,z in part])
    print_mesh(root,"avic_crest",fixed)
    print_mesh(chart("rudder"),"rudder_title",moving,(.0,yaw_station(5.302),5.302))


# Assembly: viewports

def instrument_light(window,index,side):
    g=sheet()
    panes=["V","C","V"]
    r=(.066,.071,.17)[index]
    levels=[(1.145,1.123,-.057,"F"),(1.114,1.106,.009,"P"),
            (1.09,1.089,.022,"L"),(1.064,1.066,.024,"n"),
            (1.031,1.033,.023,"D"),(1.004,1.005,.019,"K"),
            (.988,.986,.011,panes[index])]
    rows=[]
    for w,h,y,col in levels:
        pts=frame_samples(w,h,r,12,7)
        rows.append([glass_at(window,side,u+.5,v+.5,y) for u,v in pts])
    for f in interval(.96,.043,7):
        rows.append([glass_at(window,side,u*f+.5,v*f+.5,.011+.0037*(1.-f*f)) for u,v in pts])
    i=len(g[1])
    skin(g,panes[index],rows,True,side<0)
    g[2][i:i+len(pts)*len(levels)]=[row[3] for row in levels for j in pts]
    centre_patch(g,panes[index],rows[-1],side<0,True)
    for j,(u,v) in enumerate(frame_samples(1.068,1.065,r,8,1)):
        p=glass_at(window,side,u+.5,v+.5,.02)
        q=glass_at(window,side,u+.5,v+.5,.026)
        cylinder(g,"T",p,q,.0038,7)
    return g


def cabin_wiper(g,front,s):
    q=glass_at(front,s,.075,-.075,.087)
    p=glass_at(front,s,.138,.456,.062)
    w=glass_at(front,s,.083,.031,.084)
    cylinder(g,"G",glass_at(front,s,.075,-.075,-.026),q,.038,16,.029,.003)
    cylinder(g,"M",q,vec(q,AZ,.012),.013,12)
    moulding(g,"K",q,w,.028,.022,.004,AX)
    moulding(g,"G",w,p,.017,.015,.004,AZ)
    def blade_point(f,h):
        return glass_at(front,s,.086+.115*f,f,h)
    for a,b,h,r,col in ((.036,.864,.021,.009,"K"),(.046,.858,.038,.006,"G"),
                          (.142,.735,.05,.006,"K")):
        cylinder(g,col,blade_point(a,h),blade_point(b,h),r,10)
    for v in (.284,.611):
        base=blade_point(v,.051)
        cylinder(g,"G",base,p,.008,9)
        for d in (-.124,.124):
            cylinder(g,"T",base,blade_point(v+d,.031),.005,8)


def glazing(root):
    windows=deck_screens()
    wipers=sheet()
    for side in (1,-1):
        for i,window in enumerate(windows):
            finish(root,"windscreen",instrument_light(window,i,side))
        cabin_wiper(wipers,windows[0],side)
    finish(root,"wipers",wipers)

def pressure_pickup(g,s,y,z,delta=.0):
    circular_port(g,s,y,z,.053,"T","P",.007)
    base=chine(s,y,z,.0)
    step=vec(base,AX,s*(.085+delta))
    tip=vec(step,(s,-.84,-.124),.061)
    p=vec(tip,AY,-.161)
    cylinder(g,"L",base,step,.033,17,.025,.004)
    cylinder(g,"M",step,tip,.025,15,.017,.002)
    cylinder(g,"T",tip,p,.014,15,.009,.002)
    cylinder(g,"K",p,vec(p,AY,-.004),.006,12)


def cabin_fittings(root):
    g=sheet()
    for side in (-1,1):
        for y,z,d in ((4.89,4.869,.026),(4.847,4.341,.031)):
            pressure_pickup(g,side,y,z,d)
        for y,z,r in ((2.71,3.665,.054),(2.721,3.343,.04),
                      (3.964,3.141,.036),(4.562,3.468,.043),(3.606,4.223,.029)):
            circular_port(g,side,y,z,r,"K","L",.007)
            for t in circle(6):
                p=chine(side,y+r*.76*sin(t),z+r*.76*cos(t),.012)
                cylinder(g,"i",p,vec(p,AX,side*.009),.0037,7)
            for poly in small_type(.067,5):
                patch(g,"J",[chine(side,y-.117+side*u,z+.019+v,.0045) for u,v in poly])
        # Flush upper lamp frame and its segmented translucent cells.
        for w,h,code,off in ((.172,.098,"P",.004),(.147,.082,"D",.007),(.116,.069,"L",.009)):
            outline=roundrect(w,h,.014)
            panel_face(g,code,side,5.369,4.512,outline,off)
        for dx in interval(-.044,.044,4):
            for dz in (-.016,.016):
                p=chine(side,5.369+dx,4.512+dz,.01)
                cylinder(g,"l",p,vec(p,AX,side*.005),.009,12)
    finish(root,"pitot_and_static",g)


def viewports(root):
    glazing(root)
    cabin_fittings(root)


# Assembly: rescue_flash

def rescue_flash(root):
    def engine_red(y):
        top,a,b=flash_lines(y)
        return a,min(top,hull_form(y)[0]-.031)
    def cobalt(y):
        top,a,b=flash_lines(y)
        return b,a
    def nose_swoop(y):
        return spline([(4.972,1.935,2.217),(6.392,2.186,2.533),
                       (8.136,2.61,2.887),(9.723,2.96,3.123),(11.453,3.272,3.338),
                       (12.51,3.444,3.447)],y)
    def stern_blue(y):
        return spline([(21.093,3.929,3.933),(23.528,3.847,3.896),
                  (26.462,3.733,3.872),(28.539,3.642,3.823),
                  (30.792,3.55,3.786),(32.831,3.453,3.749),(34.88,3.343,3.699)],y)
    for side in (1,-1):
        g=sheet()
        field_paint(g,"d",side,[(v,engine_red(v)) for v in interval(4.03,35.033,419)],32)
        field_paint(g,"B",side,[(v,cobalt(v)) for v in interval(2.543,17.716,251)],11)
        field_paint(g,"d",side,[(v,nose_swoop(v)) for v in interval(4.972,12.51,172)],11)
        field_paint(g,"B",side,[(v,stern_blue(v)) for v in interval(21.093,34.88,174)],10)
        finish(root,"rescue_livery",g)


# Assembly: identity

def identity(root):
    g=sheet()
    for side in (1,-1):
        for word,y,z,width,height,col,slant in (
            ("AG600M",4.34,3.786,2.133,.396,"B",.179),
            ("B-130P",26.271,4.436,2.295,.437,"W",.081)):
            for face in inscription(word,width,height,slant,.129,.032):
                patch(g,col,[chine(side,y+u*side,z+v,.011) for u,v in face])
        for face in operator_title(.733,.146,.035):
            patch(g,"N",[chine(side,10.837+u*side,2.807+v,.009) for u,v in face])
        for y in (28.934,31.016,33.222):
            z=flash_lines(y)[1]+.047
            flank_bar(g,side,"m",y-.109,z-.029,y+.109,z+.029,.012)
            for sign in (-1,1):
                p=chine(side,y+.083*sign,z,.009)
                cylinder(g,"S",p,vec(p,AX,.007*side),.009,10)
    print_mesh(root,"registration",g)


# Assembly: entry_points

def crew_entrance(root):
    y,z=6.897,3.786
    for side in (1,-1):
        g=sheet()
        rows=[]
        values=[
            (.801,1.574,.002,"F"),(.795,1.563,.014,"W"),(.774,1.542,.017,"D"),
            (.713,1.486,.019,"D"),(.698,1.468,.021,"F"),(.665,1.435,.022,"F"),
            (.656,1.426,.008,"I")]
        for w,h,l,code in values:
            rows.append([chine(side,y+a,z+b,l) for a,b in frame_samples(w,h,.063,16,5)])
        skin(g,"D",rows,True,side<0)
        g[2][:]=[code for w,h,l,code in values[:-1] for k in rows[0]]
        pressure_panel(g,side,y+.188,z+.043,.074,.236,.031,.006,"G",.008)
        for col,dy,dz,w,h,d in [
            ("J",.098,.038,.029,.284,.009),("F",.0,-.608,.384,.107,.011),
            ("J",.096,.204,.074,.012,.011),("J",.096,-.128,.074,.012,.011)]:
            flank_bar(g,side,col,y+dy-.5*w,z+dz-.5*h,y+dy+.5*w,z+dz+.5*h,d)
        for station,h,code,units,width in [(y,z-.612,"J",12,.266),
                (y,z+.305,"J",7,.17),(y-.119,z+.158,"J",9,.123),
                (y-.119,z+.109,"J",8,.121),(y-.119,z+.062,"J",9,.153),
                (y-.119,z+.035,"J",7,.138),(y+.649,z-.354,"J",9,.188)]:
            for path in small_type(width,units):
                patch(g,code,[chine(side,station+u*side,h+v,.016) for u,v in path])
        pressure_panel(g,side,y,z+.493,.246,.089,.031,.005,"F",.002)
        # Brackets, hinges, latch detent and a wedge-section drip rail.
        for h in (.473,-.412):
            for j in range(3):
                p=chine(side,y-.362,z+h+(j-1)*.04,.019)
                cylinder(g,"L",vec(p,AZ,-.018),vec(p,AZ,.018),.01,12)
        for zz in (.112,-.182):
            circular_port(g,side,y-.093,z+zz,.021,"J","P",.009)
        pts=[]
        for station in interval(y-.626,y+.625,28):
            t=(station-y)*1.6
            h=4.706-.041*t*t
            w=(1.-t*t)*.034+.007
            shape=[(-.008,.004),(w-.006,.008),(w,-.006),(.006,-.018)]
            pts.append([chine(side,station,h+dz,off) for off,dz in shape])
        skin(g,"W",pts,True,side<0,True)
        finish(root,"crew_door",g)

def observation_port(root):
    y,z=8.854,4.06
    for side in (1,-1):
        g=sheet()
        stages=[
            (.829,.701,.001,"I"),(.811,.689,.018,"F"),
            (.792,.665,.044,"W"),(.773,.645,.062,"D"),
            (.754,.629,.075,"W"),(.729,.614,.085,"F"),(.597,.483,.087,"M"),
            (.573,.456,.083,"D"),(.552,.433,.075,"K"),(.533,.412,.073,"C")]
        rows=[]
        for w,h,l,code in stages:
            rows.append([chine(side,y+a,z+b,l) for a,b in frame_samples(w,h,.332*h,7,7)])
        for v in interval(.97,.037,18):
            rows.append([chine(side,y+a*v,z+b*v,.073+.092*(1.-v*v)**.811)
                         for a,b in frame_samples(.533,.412,.136,7,7)])
        skin(g,"C",rows,True,side<0)
        g[2][:len(stages)*len(rows[0])]=[code for w,h,l,code in stages for p in rows[0]]
        patch(g,"C",rows[-1],side<0,True)
        for a,b in frame_samples(.671,.552,.176,4,2):
            p=chine(side,y+a,z+b,.083)
            cylinder(g,"L",p,vec(p,AX,side*.008),.008,8)
        finish(root,"observation_port",g)


def entry_points(root):
    crew_entrance(root)
    observation_port(root)


# Assembly: service_ports

def service_ports(root):
    g=sheet()
    for side in (1,-1):
        for y in (11.968,13.034):
            circular_port(g,side,y,4.168,.113,"V","T",.012)
            circular_port(g,side,y+.061,4.231,.014,"L","E",.024)
        for y in (13.564,14.993):
            pressure_panel(g,side,y,4.013,.237,.433,.091,.012,"m",.008)
            pressure_panel(g,side,y,4.029,.194,.369,.077,.005,"u1",.025)
            for i in range(9):
                z=3.911+.033*i
                p=chine(side,y,z,.044)
                moulding(g,"m",vec(p,AY,-.077),vec(p,AY,.077),.026,.015,.004)
        for y,z in ((13.957,4.866),(14.614,4.834)):
            circular_port(g,side,y,z,.113,"k","I",.007)
            for t in interval(-.071,.071,5):
                p=chine(side,y,z+t,.023)
                cylinder(g,"D",vec(p,AY,-.053),vec(p,AY,.053),.005,7)
        y,z=24.44,3.429
        pressure_panel(g,side,y,z,.474,.547,.065,.006,"F",.003)
        circular_port(g,side,y-.076,3.783,.046,"V","M",.011)
        pressure_panel(g,side,y+.012,z+.033,.243,.163,.036,.004,"F",.017)
        for h in (.092,-.083):
            for poly in small_type(.105,6):
                patch(g,"J",[chine(side,y+side*a,z+h+b,.036) for a,b in poly])
        for h in (.032,-.032):
            p=chine(side,y+.041,z+h,.034)
            cylinder(g,"J",p,vec(p,AX,.011*side),.015,9)
    finish(root,"service_ports",g)


# Assembly: bow_assembly

def nose_lighting(root):
    g=sheet()
    # The shaped lower bezel holds a two-row array, with a dark return
    # between the optical face and the weather-resistant frame.
    a=Vector((0.,.761,3.218))
    v=norm((0.,1.,.338))
    up=norm((.0,-.338,1.))
    right=Vector(AX)
    rings=[(.31,.188,.216,"F"),(.305,.177,.061,"F"),(.298,.159,.012,"W"),
           (.274,.142,-.015,"M"),(.249,.13,-.022,"D"),(.235,.117,-.019,"K"),
           (.216,.104,-.009,"V")]
    rows=[]
    for w,h,y,col in rings:
        rows.append([a+right*x+up*z+v*y for x,z in roundrect(w,h,.039,7)])
    skin(g,"K",rows,True)
    g[2][:]=[row[3] for row in rings[:-1] for p in rows[0]]
    patch(g,"V",rows[-1])
    for x in (-.074,-.025,.025,.074):
        for z in (-.022,.022):
            p=a+right*x+up*z-v*.012
            cylinder(g,"M",p,p-v*.009,.022,18,.019,.002)
            ring(g,"L",p-v*.008,v,.018,.002,18,6)
            cylinder(g,"w",p-v*.006,p-v*.014,.016,16,.014,.002)
    for side in (1,-1):
        # Flexible bumper and lifting point on the keel behind the bow.
        p=buttock(side,.007,1.685,-.008)
        axially(g,"z",p[0],p[1],p[2]-.034,.063,.055,18,.006)
        axially(g,"T",p[0],p[1],p[2]-.036,.073,.026,18,.003)
        axially(g,"m",p[0],p[1],p[2]-.036,.079,.014,16)
    finish(root,"nose_lamp",g)

def weather_radome(root):
    g=sheet()
    for side in (1,-1):
        lower=[]
        for u in fracs(43):
            y,z=spline([
                (.0,.671,3.35),(.191,.72,3.351),(.326,.839,3.366),(.471,.879,3.391),
                (.627,.913,3.449),(.751,.934,3.53),(.895,.946,3.724),(1.,.948,3.86)],u)
            upper,w,d,c,h,k=hull_form(y)
            x=breadth((upper,w,d,c,h,k),y,max(z,h))
            lower.append((side*(x+.001),y,z-.001))
        tube(g,"I",lower,.0043,7)
        path=[]
        for t in fracs(37):
            y=.97-.022*t
            p=upper_section(hull_form(y),y,t,side)
            path.append((p[0]+side*.001*sin(t*pi*.5),y,p[2]+.001*cos(t*pi*.5)))
        tube(g,"I",path,.005,7)
        for i in (29,35):
            p=lower[i]
            cylinder(g,"T",vec(p,AX,-.003*side),vec(p,AX,.006*side),.0085,9)
        # Dielectric panel diverter strips follow the actual curvature.
        for t in (.478,1.373):
            path=[]
            for y in interval(.137,.801 if t>1. else .864,39):
                sec=hull_form(y)
                z=lerp(sec[2],sec[0],cos(t*pi*.5)) if t<=1. else lerp(sec[2],max(3.34,sec[5]),sin((t-1.)*pi*.5))
                x=breadth(sec,y,z)
                path.append((side*x,y,z))
            tube(g,"F",path,.0051,7)
        access=roundrect(.907,.428,.076,6)
        flank_path(g,"I",side,[(1.829+u,3.815+v) for u,v in access],.0035,.001,5,True)
        for u,v in frame_samples(.94,.456,.081,6,1):
            p=chine(side,1.829+u,3.815+v,.002)
            cylinder(g,"I",p,vec(p,AX,side*.004),.005,8)
        path=[chine(side,y,z,.006) for y,z in [(1.046,4.037),(1.121,4.006)]]
        tube(g,"D",path,.012,9)
        circular_port(g,side,1.073,4.069,.019,"K","L",.008)
        for poly in small_type(.077,6):
            patch(g,"J",[chine(side,1.085+side*u,3.93+v,.006) for u,v in poly])
        path=[]
        for y in interval(1.041,5.93,37):
            z=spline([(1.041,3.576),(2.317,3.511),(2.752,3.492),(4.044,3.365),(5.93,3.311)],y)[0]
            path.append(chine(side,y,z,.001))
        tube(g,"I",path,.0028,6)
    finish(root,"radome_bonds",g)

def draught_marks(root):
    g=sheet()
    for s in (-1,1):
        for y,x0,spacing,n in ((2.311,.039,.0764,5),(32.114,.093,.19,4)):
            c=hull_form(y)[3]
            limit=x0+spacing*n
            path=[buttock(s,x,y,-.0048) for x in interval(x0,min(c,limit),26)]
            tube(g,"Y",path,.008,8)
            for i in range(n+1):
                x=x0+i*spacing
                if x>=c:
                    continue
                w=.17 if i==n else (.055 if i==0 else .092)
                path=[buttock(s,x+(.635 if y<10. and i<n else .0)*(v-y),v,-.006) for v in interval(y,y+w,5)]
                tube(g,"Y",path,.0075,7)
            if y<10.:
                p=buttock(s,x0,y,-.005)
                height=p[2]
                tube(g,"Y",[buttock(s,u,y+(u-x0)*1.887,-.005) for u in interval(x0,0.,7)],.008,9)
                lathe(g,"Y",(s*.017,y-.063,height+.028),AZ,[(.0,.007),(.011,.006)],9,True)
            else:
                z0=hull_form(y)[4]
                path=[chine(s,y,z,.0045) for z in interval(z0,z0+.34,11)]
                tube(g,"Y",path,.008,7)
                for i in range(1,4):
                    z=z0+.112*i
                    path=[chine(s,y+v,z,.005) for v in interval(.0,.145 if i==3 else .079,5)]
                    tube(g,"Y",path,.007,7)
        for y,w,x,c in [(1.864,.122,.247,"W"),(1.751,.059,.171,"W"),(2.566,.096,.393,"Y")]:
            for poly in small_type(w,6):
                patch(g,c,[buttock(s,x+u,y+1.681*u-1.731*v,-.009) for u,v in poly],s<0)
    finish(root,"draught_gauges",g)


def bow_assembly(root):
    nose_lighting(root)
    weather_radome(root)
    draught_marks(root)


# Assembly: flight_surfaces

def walkways(root):
    for side in (1,-1):
        g=sheet()
        for j in (0,1):
            sections=schedule([(1.41,8),(2.,24),(6.744,15),(9.173,18),
                               (12.423,27),(17.71,8),(18.551,0)])
            rows=[[plan(side,x,foil_band(x)[j]+q,1,.0047) for q in (-.0037,.0037)] for x in sections]
            skin(g,"D",rows,False,side>0)
            for x in (1.41,18.551):
                path=[plan(side,x,u,1,.0046) for u in interval(*foil_band(x),23)]
                tube(g,"D",path,.012,7)
        # Fuel filler latches, witness rings and access panels.
        for x0 in (5.351,10.931):
            sec=main_profile(x0)
            y0=lerp(sec[0],sec[1],.43)
            rows=[]
            stages=[(.089,.002,"L"),(.077,.009,"I"),(.073,.011,"S"),
                    (.059,.013,"m"),(.03,.014,"m")]
            for r,h,col in stages:
                rows.append([foil_station(side,x0+r*cos(t),y0+r*sin(t),1,h) for t in circle(30)])
            i=len(g[2])
            skin(g,"m",rows,True,side<0)
            g[2][i:]=[a[2] for a in stages[:-1] for p in rows[0]]
            patch(g,"m",rows[-1],side<0)
            p=foil_station(side,x0,y0,1,.014)
            moulding(g,"L",vec(p,AX,-.039),vec(p,AX,.039),.011,.007,.002)
            for t in circle(8):
                p=foil_station(side,x0+.08*cos(t),y0+.08*sin(t),1,.008)
                cylinder(g,"S",p,vec(p,AZ,.004),.005,8)
        for face in (-1,1):
            for x in (2.031,6.744,12.423,14.84,17.719,19.103):
                path=[plan(side,x,u,face,.001) for u in interval_cos(.0,flap_gap(x)-.01,43)]
                tube(g,"I",path,.0035,7)
            path=[plan(side,x,.092,face,.001) for x in sections]
            tube(g,"I",path,.0036,7)
        for j,(a,b) in enumerate(((7.68,9.741),(9.781,12.362))):
            xs=interval(a,b,28)
            rows=[[plan(side,x,lerp(flap_gap(x)-.116,flap_gap(x)-.009,t),1,.002)
                   for t in fracs(12)] for x in xs]
            skin(g,"F",rows,False,side>0)
            tube(g,"I",[row[0] for row in rows],.0062,8)
            for row in (rows[0],rows[-1]):
                tube(g,"I",row,.0061,8)
            for x in interval(a+.341,b-.331,3):
                stiffener(g,"P",side,x-.145,x-.139,flap_gap(x)-.113,flap_gap(x)-.014,1,.004)
                stiffener(g,"P",side,x+.139,x+.145,flap_gap(x)-.113,flap_gap(x)-.014,1,.004)
                p=plan(side,x,flap_gap(x)-.112,1,.004)
                cylinder(g,"k",vec(p,AX,-.075),vec(p,AX,.075),.006,9)
        finish(root,"wing_service_panels",g)
    marks=sheet()
    for s in (-1,1):
        # Upper right, lower left. Stencil size and clearances inferred.
        for path in inscription("B-130P",2.93,.584,.0,.15,.041):
            patch(marks,"K",[foil_station(s,17.258+u,16.26-v,-s,.009) for u,v in path])
    print_mesh(root,"wing_registration",marks)

def wing_lights(root):
    for side in (1,-1):
        g=sheet()
        runway_lamp(g,side)
        p=Vector((19.321*side,15.793,6.309))
        for i,col in enumerate(["I","G","r" if side>0 else "g"]):
            r=(.067,.057,.047)[i]
            bead(g,col,(p.x+.005*side*i,p.y,p.z+.017*i),(r,r*1.593,r*.76),29,14)
        p=Vector((19.371*side,16.117,6.296))
        cylinder(g,"L",vec(p,AX,-.034*side),vec(p,AX,.021*side),.048,25,.042,.004)
        bead(g,"w",vec(p,AX,.017*side),(.011,.036,.034),24,13)
        p=Vector((19.19*side,17.819,6.249))
        cylinder(g,"I",vec(p,AY,-.117),vec(p,AY,.018),.021,19,.018,.002)
        bead(g,"w",vec(p,AY,.022),(.015,.023,.014),22,11)
        finish(root,"approach_and_nav",g)


def flight_surfaces(root):
    walkways(root)
    wing_lights(root)


# Assembly: maintenance

def radio_fin(g,x,y,w,h,sweep):
    stages=[(.0,1.,.029),(.018,.987,.022),(.853,.645,.011),
            (.951,.599,.009),(.983,.549,.006),(1.,.442,.004)]
    p=crown(x,y)
    section=[]
    for u,s,width in stages:
        upright=[]
        for t in circle(28):
            a=cos(t)
            b=sin(t)
            upright.append((x+width*a*(1.-.52*b),y+w*s*b+sweep*u,p[2]+.021+h*u))
        section.append(upright)
    skin(g,"F",section,True,False,True)
    bead(g,"I",p,(.059,w*1.54,.028),24,12)
    bead(g,"W",vec(p,AZ,.013),(.052,w*1.409,.026),26,12)
    for d in (-1.,1.):
        p0=vec(p,AY,d*1.13*w)
        cylinder(g,"L",vec(p0,AZ,.021),vec(p0,AZ,.027),.008,9)


def dorsal_service(root):
    g=sheet()
    for y0,y1,w in ((4.841,12.377,.553),(16.732,24.745,.461)):
        for y in (y0,y1):
            tube(g,"D",[crown(x,y,.0068) for x in interval(-w,w,26)],.011,7)
        for s in (-1,1):
            tube(g,"D",[crown(s*w,y,.0073) for y in interval(y0,y1,101)],.011,7)
    for y in (5.374,6.229,8.102,9.478,11.144,19.728,21.471,22.218,24.28):
        for s in (-1,1):
            path=[crown(s*x,y,.0032) for x in interval(.416,.646,8)]
            tube(g,"I",path,.0037,6)
    for x,y,w,h,sweep in ((.0,8.087,.139,.41,.176),(-.431,15.797,.132,.384,.191),
                           (.0,25.137,.118,.29,.098)):
        radio_fin(g,x,y,w,h,sweep)
    for y,width,length in ((5.266,.436,.384),(7.441,.556,.421),(9.926,.491,.341),
                             (21.018,.595,.446),(22.386,.718,.673)):
        contour=frame_samples(width,length,.047,8,6)
        frame=[crown(x,y+v,.009) for x,v in contour]
        tube(g,"k",frame,.0041,7,True)
        rows=[]
        for t in interval(1.,.059,8):
            rows.append([crown(x*t,y+v*t,.008) for x,v in contour])
        skin(g,"F",rows,True)
        centre_patch(g,"F",rows[-1])
        for x,v in frame_samples(width-.024,length-.024,.039,6,1):
            p=crown(x,y+v,.0082)
            cylinder(g,"T",p,vec(p,AZ,.004),.004,7)
        for x in (-.25*width,.25*width):
            p=crown(x,y,.011)
            moulding(g,"I",vec(p,AY,-.113),vec(p,AY,.112),.056,.016,.006)
            cylinder(g,"L",vec(p,AY,-.1),vec(p,AY,.103),.009,9)
    for x,y in ((.0,6.324),(.0,23.323),(-.761,19.629),(.757,19.629)):
        p=crown(x,y)
        bead(g,"P",p,(.094,.147,.038),28,13)
        bead(g,"F",vec(p,AZ,.011),(.092,.141,.042),28,13)
    p=crown(.777,19.577)
    bead(g,"D",p,(.118,.23,.035),31,15)
    bead(g,"G",vec(p,AZ,.019),(.111,.227,.042),31,15)
    for t in interval(-.119,.119,5):
        a=vec(vec(p,AY,t),AZ,.051)
        cylinder(g,"I",vec(a,AX,-.078),vec(a,AX,.078),.005,7)
    finish(root,"dorsal_service",g)

def blister_latches(root):
    for side in (-1,1):
        g=sheet()
        y=14.334
        t=1.347
        def station(u,v,d):
            return blister_point(side,y+u,t-v/.62,d)
        paths=[]
        for w,h,d in ((.278,.173,.004),(.261,.154,.008),(.244,.139,.009)):
            paths.append([station(u,v,d) for u,v in frame_samples(w,h,.028,7,6)])
        skin(g,"I",paths,True,side<0)
        layers=[[station(u*s,v*s,.01) for u,v in frame_samples(.244,.139,.028,7,6)]
                for s in interval(1.,.047,4)]
        skin(g,"W",layers,True,side<0)
        centre_patch(g,"W",layers[-1],side<0)
        for a,b in frame_samples(.224,.127,.026,3,1):
            p=station(a,b,.011)
            cylinder(g,"T",p,vec(p,AX,side*.004),.0052,9)
        for y0 in (13.935,14.746):
            for v in interval(.498,2.3,19):
                p=blister_point(side,y0,v,.002)
                cylinder(g,"k",p,vec(p,AX,.004*side),.005,7)
        for z in (.547,2.431):
            path=[blister_point(side,y0,z,.003) for y0 in interval(13.269,16.054,32)]
            tube(g,"I",path,.0031,7)
        finish(root,"sponson_access",g)


def maintenance(root):
    dorsal_service(root)
    blister_latches(root)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Keep the waterline and tip markings separate from the subdued marine bottom paint.
    # Use fine composite texture on the propeller faces and dark resilient de-icing boots.
    apply_finishes(root, [
        layer("W", "paint", .041, .313, .277, coat=(.597,.132), pitch=2.961),
        layer("F P l", "paint", .064, .365, .296, coat=(.482,.16)),
        layer("d", "paint", .068, .287, .274, coat=(.619,.121), pitch=2.653),
        layer("B Y N p o", "paint", .099, .319, .237, coat=(.497,.151)),
        layer("z", "paint", .046, .493, .394, coat=(.314,.23), pitch=1.853),
        layer("m D I K", "trim", .033, .706),
        layer("h k X", "paint", .128, .473, .332, coat=(.269,.207)),
        layer("b", "paint", .07, .539, .306, coat=(.209,.237)),
        layer("V", "glass", .427, .086, coat=(.708,.052)),
        layer("C", "glass", .388, .115, coat=(.638,.072)),
        layer("w", "glass", .281, .099, coat=(.644,.056)),
        layer("T L", "alloy", .817, .444, .411),
        layer("M n", "alloy", .915, .327, .399),
        layer("i", "alloy", .848, .417, .389, pitch=.413),
        layer("G", "satin", .256, .638, .392),
        layer("f", "weave", .187, .516, .192, pitch=.078),
        layer("u1", "rubber", .033, .746, .406, pitch=.31),
        layer("S e", "temper", .777, .529, .621, pitch=.83),
        layer("E", "temper", .713, .58, .623, pitch=.642),
        layer("H", "chrome", .976, .127),
        layer("R", "rubber", .015, .826, .636, colour="28292b"),
        layer("Q", "rubber", .012, .851, .797, colour="383939"),
    ])
