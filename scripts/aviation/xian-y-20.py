# Studio construction tools. Each part uses an indexed mesh and a local palette.
# Distances in metres. Longitudinal dimensions below are stations aft of the nose.
from math import sin, cos, tan, acos, asin, atan2, floor, radians, pi, sqrt, exp
from mathutils import Vector, Quaternion

ZERO = (0., 0., 0.)
AX = (1., 0., 0.)
AY = (0., 1., 0.)
AZ = (0., 0., 1.)
OFFSET = 23.5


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
    # Close the last ring of a curved panel with radial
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


def folded_return(g,col,face,lining,reverse):
    # Hidden backing and gasket profiles are visual estimates.
    # Keep both shaped faces smooth and all the narrow folds crisp. Share
    # their boundary indices so the backing and end caps meet exactly.
    a=len(g[0])
    skin(g,col,face,False,reverse)
    b=len(g[0])
    skin(g,col,lining,False,not reverse)
    width=len(face[0])
    span=b-a
    border=list(range(width))+list(range(2*width-1,span,width))
    border+=list(range(span-2,span-width-1,-1))+list(range(span-2*width,0,-width))
    for i,j in zip(border,border[1:]+border[:1]):
        strip=(a+j,a+i,b+i,b+j)
        g[1].append(strip[::-1] if reverse else strip)
        g[2].append(col)
        g[3].append(False)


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


def vent_bowl(g,r,w,n):
    # One lightened radial casting, a genuine bore through each sector, then
    # the annular brake drum behind it. Repeat around the axle.
    for theta in circle(n):
        rows=[]
        for x,dr,bt,rect in [(.223,.071,.605,False),(.629,.071,.605,False),
                             (.649,.076,.644,False),(.655,.101,1.,True)]:
            pts=[]
            for phi in circle(12):
                c,s=cos(phi),sin(phi)
                u=max(abs(c),abs(s)) if rect else 1.
                rho=.321+dr*c/u
                a=theta+bt*(pi/n)*s/u
                pts.append((.5*w*(x+.57*(rho-.297)),-r*rho*sin(a),r*rho*cos(a)))
            rows.append(pts)
        k=len(g[2])
        skin(g,"p",rows,True,True)
        g[2][k:k+12]=["G"]*12
        a=theta+pi/n
        p=(.352*w,-.39*r*sin(a),.39*r*cos(a))
        cylinder(g,"L",vec(p,AX,-.009),vec(p,AX,.009),.014*r,6)


def wheel_hub(g,r,w,small):
    # The outboard profile is a warm painted ring, silver half-cover and
    # a recessed graphite brake pack. Positive X points away from the spindle.
    profile=[
        (-.849,.059,"T"),(-.845,.251,"G"),(-.79,.316,"T"),(-.77,.403,"G"),
        (-.771,.439,"T"),(-.726,.481,"k"),(-.681,.521,"p"),(-.591,.528,"p"),
        (.658,.528,"p"),(.718,.535,"p"),(.785,.533,"p"),(.822,.511,"p"),
        (.812,.473,"p"),(.78,.443,"p"),(.71,.411,"k"),(.532,.402,"T"),
        (.338,.397,"G"),(.308,.381,"K"),(.296,.264,"K"),(.337,.227,"T"),
        (.637,.226,"p"),(.73,.212,"p"),(.751,.194,"M"),(.764,.182,"n"),
        (.821,.175,"n"),(.835,.149,"n"),(.851,.094,"n"),(.856,.036,"L"),
        (.858,.006,"L")]
    rows=[]
    angles=circle(48)
    for x,z,code in profile:
        rows.append([(.5*w*x,-r*z*sin(a),r*z*cos(a)) for a in angles])
    k=len(g[2])
    skin(g,"T",rows,True,False,True)
    g[2][k:-2]=[c for x,z,c in profile[:-1] for i in angles]
    for rad,dep,m,rr in [(.513,.408,"p",.009),(.439,.389,"p",.006),(.223,.34,"p",.012),
                           (.183,.389,"L",.007),(.079,.428,"n",.004)]:
        ring(g,m,(dep*w,0.,0.),AX,rad*r,rr*r,44,5)
    vent_bowl(g,r,w,12 if small else 24)
    cylinder(g,"L",(.424*w,0.,0.),(.44*w,0.,0.),.045*r,12,.037*r,.002)
    for i,a in enumerate(circle(10 if small else 18)):
        p=(.402*w,-.459*r*sin(a),.459*r*cos(a))
        cylinder(g,"L",vec(p,AX,-.019),vec(p,AX,.005),.013*r,6)
        if i%6==0:
            u=(0.,-sin(a),cos(a))
            cylinder(g,"J",p,vec(p,u,.056*r),.006,6)
        q=(.375*w,-.209*r*sin(a),.209*r*cos(a))
        cylinder(g,"T",vec(q,AX,-.011),vec(q,AX,.009),.013*r,6)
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


def kun_stations():
    # X half-breadth, equator, keel, roof and exponents of the two quadrants.
    # The centre of each section moves up the curved tail independently of its crown.
    return [
        (0.,   .004, 2.500,2.496,2.504,1.,1.),
        (.007, .101, 2.500,2.400,2.600,1.,1.),
        (.030, .200, 2.505,2.310,2.712,1.,1.),
        (.082, .311, 2.525,2.211,2.814,1.,1.),
        (.178, .428, 2.565,2.088,2.952,1.,1.),
        (.337, .549, 2.612,1.982,3.123,1.,1.),
        (.612, .719, 2.68,1.868,3.382,1.,1.),
        (.912, .879, 2.765,1.766,3.642,1.,1.),
        (1.27, 1.026,2.855,1.675,3.939,1.,1.),
        (1.86, 1.278,2.963,1.561,4.456,.993,.995),
        (2.44, 1.521,3.044,1.476,4.966,.99,.99),
        (2.88, 1.699,3.128,1.408,5.176,.991,.99),
        (3.47, 1.886,3.18,1.328,5.424,.995,.986),
        (4.25, 2.075,3.283,1.228,5.705,1.,.981),
        (5.02, 2.217,3.327,1.128,5.871,.998,.973),
        (6.55, 2.412,3.371, .992,6.033,.99,.952),
        (8.25, 2.574,3.406, .889,6.061,.968,.928),
        (10.35,2.651,3.433, .824,6.081,.954,.898),
        (13.4, 2.664,3.443, .817,6.088,.95,.859),
        (21.8, 2.664,3.447, .811,6.096,.939,.83),
        (23.6, 2.664,3.491, .838,6.171,.938,.822),
        (25.1, 2.663,3.566, .964,6.257,.931,.818),
        (27.4, 2.657,3.784,1.311,6.372,.928,.84),
        (29.4, 2.638,4.041,1.664,6.522,.944,.886),
        (31.4, 2.563,4.381,2.076,6.706,.954,.927),
        (33.2, 2.415,4.698,2.562,6.872,.965,.946),
        (35.3, 2.183,5.069,3.168,6.986,.989,.957),
        (36.8, 1.963,5.323,3.602,7.003,1.,.972),
        (38.7, 1.637,5.548,4.219,6.922,1.,.991),
        (40.3, 1.201,5.785,4.803,6.708,1.,1.),
        (41.57, .747,5.878,5.279,6.456,1.,1.),
        (42.22, .421,5.924,5.575,6.259,1.,1.),
        (42.45, .252,5.933,5.731,6.132,1.,1.),
        (42.539,.111,5.94,5.845,6.041,1.,1.),
        (42.563,.004,5.94,5.936,5.944,1.,1.)
    ]


def kun_section(y):
    return spline(kun_stations(),y)


def kun_cap(y):
    return spline([(8.18,0.,0.),(8.85,.085,.16),(11.4,.52,.45),(12.89,.831,.625),
                   (13.87,.943,.683),(15.5,.96,.725),(17.42,.913,.719),(19.5,.668,.663),
                   (22.71,.163,.376),(24.36,.043,.11),(25.48,0.,0.)],y)


def kun_in_section(y,sec,angle,shim=0.):
    w,c,b,t,p,q=sec
    s=sin(angle)
    h=cos(angle)
    power=p if h>0. else q
    x=(w+shim)*abs(s)**power*(1. if s>=0. else -1.)
    z=c+((t-c+shim) if h>0. else (b-c-shim))*abs(h)**power
    if h>0. and 8.18<y<25.48:
        lift,spread=kun_cap(y)
        z+=lift*ease((h-.317)/.529)*(.92+.08*h)
        x+=spread*s*ease((h-.14)/.64)
    return x,y,z


def kun_point(y,angle,shim=0.):
    return kun_in_section(y,kun_section(y),angle,shim)


def kun_floor_t(sec,x):
    return pi-asin(clamp(abs(x)/sec[0])**(1./sec[-1]))


def kun_rail(y,x,shim=0.):
    sec=kun_section(y)
    a=kun_floor_t(sec,x)
    return kun_in_section(y,sec,a if x>=0. else -a,shim)


def kun_angle(y,z):
    w,c,b,t,p,q=kun_section(y)
    if z<c:
        return pi-acos(clamp((c-z)/(c-b))**(1./q))
    angle=acos(clamp((z-c)/(t-c))**(1./p))
    if 8.18<y<25.48 and z>c+.65:
        a,h=0.,pi*.5
        for _ in range(17):
            m=(a+h)*.5
            if kun_in_section(y,(w,c,b,t,p,q),m)[2]>z:
                a=m
            else:
                h=m
        angle=(a+h)*.5
    return angle


def kun_side(side,y,z,shim=0.):
    return kun_point(y,side*kun_angle(y,z),shim)


def kun_polar(y,angle,shim=0.):
    a=radians(angle)
    return kun_point(y,a,shim)


def cargo_lip(y):
    # Sill beneath the longeron, followed by the raked side-petal hinges.
    return lerp(2.012,1.384,clamp((y-31.4)/7.3))


def kun_door_point(y,x,shim=0.):
    return kun_rail(y,cargo_lip(y)*x,shim)


def flag_star(x,z,r,t=0.):
    return [(x+v*sin(t+i*pi/5.),z+v*cos(t+i*pi/5.)) for i,v in enumerate([r,r*.381966]*5)]


def ramp_z(y):
    return 1.58+.196*(y-25.1)


def cargo_center(y):
    return lerp(1.099,.765,(y-31.4)/7.3)


def tail_scallop(x):
    return 1.83*max(0.,1.-(abs(x)/1.384)**3.19)**1.078


def cargo_leaf(y,t,side,height=0.):
    if not side:
        x=t*(cargo_center(y)-.021)
    else:
        x=side*lerp(cargo_center(y)+.021,cargo_lip(y)-.036,t)
    a=kun_floor_t(kun_section(y),x)
    return kun_point(y+tail_scallop(x)*ease((y-35.2)/3.5),a if x>0. else -a,height)


def hood_base(y,t,shim=0.):
    # The gate closes against a horseshoe-shaped pressure rim. Blend its
    # arched return into the taper outboard of the tail-collision guards.
    blend_y=clamp((41.98-y)/3.28)
    a=kun_angle(38.7,4.832)
    point=kun_point(y,t,shim)
    if abs(t)<a or blend_y==0.:
        return point
    v=kun_point(38.7,t)[0]
    return kun_point(y+tail_scallop(v)*blend_y,t,shim)


def rear_hinge(side,y):
    f=(y-31.4)/7.3
    return side*lerp(2.244,1.603,f),y,lerp(2.83,4.705,f)


def liner_bounds(y):
    top=spline([(10.32,5.61),(16.1,5.73),(24.2,5.69),(26.,5.814),
                (29.91,6.05),(32.51,6.241),(36.7,6.515),(38.712,6.424)],y)[0]
    w=cargo_lip(y)-.06
    z=kun_rail(y,cargo_lip(y))[2]+.195 if y>25.1 else lerp(1.531,1.805,ease((y-24.51)/.59))
    return w,z,top


def cowl_duct_curve(f,t):
    angle=radians(30.4+1.21*f)
    width=radians(1.54+5.104*f)
    return angle+t*width


def cowl_duct_depth(y,a):
    if y<=10.721 or y>=11.512:
        return .0
    f=(y-10.721)/.791
    diff=abs(abs(a)-cowl_duct_curve(f,.0))
    span=radians(1.54+5.104*f)
    return -.067*ease((f-.012)/.903)*ease((1.-f)/.104)*ease((span-diff)/.038)


def screen_uv(seat,u,v):
    ll,lr,ur,ul=[
        ((1.748,2.74),(2.318,39.72),(2.637,25.46),(2.292,2.51)),
        ((2.421,43.25),(2.934,54.21),(3.124,35.83),(2.728,28.33)),
        ((3.057,57.02),(3.759,62.019),(3.775,43.96),(3.232,36.94))
    ][seat]
    y0=lerp(ll[0],lr[0],u)
    y1=lerp(ul[0],ur[0],u)
    t0=lerp(ll[1],lr[1],u)
    t1=lerp(ul[1],ur[1],u)
    # Take some of the curvature out of the forward lights, preserving
    # the break in the lower line at the wiper pivot.
    sag=4.*u*(1.-u)
    y=lerp(y0,y1,v)-sag*lerp([.105,.017,.006][seat],[.092,.009,.007][seat],v)
    return y,lerp(t0,t1,v)


def screen(side,seat,u,v,h):
    y,t=screen_uv(seat,u,v)
    return kun_polar(y,side*t,h)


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
            line.append(kun_side(side,*p,h))
            break
        q=points[(i+1)%len(points)]
        for u in fracs(steps)[:-1]:
            y,z=lerp(p[0],q[0],u),lerp(p[1],q[1],u)
            line.append(kun_side(side,y,z,h))
    tube(g,col,line,r,7,loop)


def circular_port(g,side,y,z,r,code="C",lip="k",shim=.012):
    # Recessed porthole with metallic reveal and a separately curved lens.
    def lens(t,a,h):
        return kun_side(side,y+t*r*cos(a),z+t*r*sin(a),shim+h)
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
        return [kun_side(side,lerp(y,cy,u),lerp(z,cz,u),d) for y,z in rim]
    rows=[line(u) for u in interval(0.,.939,steps)]
    rev=area*side<0.
    skin(g,col,rows,True,rev)
    centre_patch(g,col,rows[-1],rev)


def flank_bar(g,side,col,y0,z0,y1,z1,d=.006):
    m=max(1,int(abs(y1-y0)/.12)+1)
    n=max(1,int(abs(z1-z0)/.119)+1)
    skin(g,col,[[kun_side(side,y,z,d) for y in interval(y0,y1,m)] for z in interval(z0,z1,n)],
         False,side*(y1-y0)*(z1-z0)<0.)


def reflector(g,side,y,z,length):
    a,b=y-.5*length,y+.5*length
    flank_bar(g,side,"D",a-.012,z-.112,b+.012,z+.112)
    flank_bar(g,side,"j",a,z-.091,b,z+.091,.009)
    for i in range(6):
        c=lerp(a,b,(i+.5)/6.)
        w=length*.076
        flank_bar(g,side,"p",c-w,z-.073,c+w,z+.073,.012)
        if i in (1,4):
            flank_bar(g,side,"j",c-w*.41,z+.022,c+w*.41,z+.039,.013)


def pressure_panel(g,side,y,z,w,h,r,trim=.019,inner="P",base=.0):
    rings=[(-1.44,.002,"D"),(-1.14,.007,"N"),(-.87,.008,"K"),(.66,.009,"D"),
           (.92,.011,"I"),(1.25,.012,inner),(1.64,.015,inner)]
    m=max(4,int(max(w,h)*10.))
    rows=[]
    for s,d,k in rings:
        outline=frame_samples(w-2.*s*trim,h-2.*s*trim,max(.012,r-s*trim),m)
        rows.append([kun_side(side,y+a,z+b,d+base) for a,b in outline])
    start=len(g[1])
    skin(g,inner,rows,True,side<0)
    g[2][start:]=[s[2] for s in rings[:-1] for xy in outline]
    rim=[(y+a,z+b) for a,b in outline]
    foil_region(g,inner,side,rim,.015+base,max(4,m//2))


def camber_line(sec,u):
    y0,y1,z0,z1,thick,cam=sec
    return lerp(z0,z1,u)+cam*4.*u*(1.-u)*(1.21-.42*u)


def foil_half(sec,u):
    r=.2969*sqrt(max(0.,u))-.126*u-.3516*u*u+.2843*u**3-.1015*u**4
    return 5.*r*sec[4]


def root_airfoil(x):
    y0=13.094+.4915*(x-2.74)
    y1,z0,z1,d,bow=spline([
        (.393,21.975,6.216,5.884,.986,.112),
        (1.84,22.043,6.47,6.053,1.083,.152),
        (2.74,22.117,6.402,5.988,1.055,.148),
        (6.8,22.792,6.069,5.686,.941,.122),
        (10.94,23.48,5.721,5.36,.801,.094),
        (12.09,23.74,5.608,5.281,.754,.081),
        (18.434,25.235,5.031,4.837,.548,.048),
        (23.88,26.481,4.515,4.442,.334,.021),
        (24.758,26.687,4.418,4.367,.213,.01)
    ],x,True)
    return y0,y1,z0,z1,d,bow


def wing_xyz(side,x,u,face,offset=0.):
    sec=root_airfoil(x)
    return side*x,lerp(sec[0],sec[1],u),camber_line(sec,u)+face*(foil_half(sec,u)+offset)


def span_xyz(side,x,sec,u,face,offset=0.):
    return side*x,lerp(sec[0],sec[1],u),camber_line(sec,u)+face*(foil_half(sec,u)+offset)


def slot_start(x):
    # Chord fraction at the two Fowler hinges and the outboard roll surface.
    return spline([(2.74,.739),(10.94,.708),(18.434,.68),(24.758,.65)],x,True)[0]


def slat_end(x):
    return lerp(.109,.161,clamp((x-2.74)/22.))


def slat_panel_bounds():
    return [(2.812,6.552),(7.065,11.81),(12.399,18.827),(18.861,24.139)]


def guide_positions():
    return [3.367,5.787,7.685,10.662,12.996,15.14,17.981,19.527,21.754,23.491]


def fowler_bounds():
    return [(2.961,10.861),(10.967,18.348)]


def spoiler_bounds():
    return [(2.987,5.725),(5.846,8.259),(8.372,10.836),(10.951,13.484),
            (13.612,15.943),(16.049,18.32)]


def fairing_tracks():
    return [4.01,7.042,10.105,11.642,14.565,17.484]


def slot_u(x,zone):
    base=slot_start(x)
    if zone=="slat":
        return slat_end(x)
    if zone=="primary":
        return base+.593*(1.-base)
    return base


def wing_loop(side,x,sec,u0,u1,n=24):
    lower=[span_xyz(side,x,sec,u,-1) for u in interval_cos(u0,u1,n)]
    upper=[span_xyz(side,x,sec,u,1) for u in interval_cos(u1,u0,n)]
    aft=[blend(lower[-1],upper[0],u) for u in (.044,.956)]
    if u0<1.e-7:
        return lower+aft+upper[:-1]
    fore=[blend(upper[-1],lower[0],u) for u in (.039,.961)]
    return lower+aft+upper+fore


def span_pivot(side,x0,x1,zone):
    a=wing_xyz(side,x0,slot_u(x0,zone),0)
    b=wing_xyz(side,x1,slot_u(x1,zone),0)
    return a,norm(Vector(b)-Vector(a))


def store_control(root,side,key,g,x0,x1,motion,zone,degrees,travel=None,linked=False):
    a,axis=span_pivot(side,x0,x1,zone)
    obj=finish(root,key,g,a,a)
    animate(obj,motion,axis,degrees if linked else degrees*side,travel)
    return obj


def nose_hinge(side,x):
    edge=wing_xyz(side,x,slot_start(x),0)
    return vec(vec(edge,AY,.030),AZ,-.047)


def nose_knuckles(g,side,x0,x1,moving):
    # Complementary hinge leaves on the straight rotation axis.
    # Stationing and knuckles are inferred, not maintenance geometry.
    a=Vector(nose_hinge(side,x0))
    b=Vector(nose_hinge(side,x1))
    e=(b-a).normalized()
    fore=(Vector(AY)-e*e.y).normalized()
    for frac in (.08,.235,.408,.578,.817,.966):
        p=a.lerp(b,frac)
        if moving:
            cylinder(g,"T",p-e*.027,p+e*.027,.0082,20,chamfer=.001)
            cylinder(g,"M",p-e*.030,p+e*.030,.0056,20,chamfer=.0006)
            for sign in (-1,1):
                q=p+e*(.014*sign)
                cylinder(g,"G",q,q-fore*.068,.006,14)
        else:
            for sign in (-1,1):
                q=p+e*(.041*sign)
                cylinder(g,"T",q-e*.0108,q+e*.0108,.0084,20,chamfer=.001)
                cylinder(g,"G",q,q+fore*.045,.0062,14)
                cylinder(g,"L",q+e*(.010*sign),q+e*(.013*sign),.005,8)


def split_flap_panel(g,side,x0,x1,zone):
    rings=[]
    for x in interval(x0,x1,60):
        sec=root_airfoil(x)
        chord=sec[1]-sec[0]
        a=slot_u(x,"primary")
        if zone=="primary":
            u0=slot_start(x)+.061/chord
            u1=a-.011/chord
        else:
            u0=a+.012/chord
            u1=1.
        rings.append(wing_loop(side,x,sec,u0,u1,24))
    skin(g,"P" if zone=="primary" else "F",rings,True,side<0,True)


def fowler_motion(side,i,j):
    x0,x1=fowler_bounds()[i]
    # Screw displacement through a skew axis, fitted at the root and
    # outboard slot lips. Both leaves clear one another on extension.
    a=wing_xyz(side,x0,slot_start(x0),0)
    if i==0:
        axis=(-38.596,-11.7251*side,1.5754*side)
        stroke=(-.05*side,1.3296+j*.062,-.4074-j*.056)
    else:
        axis=(-36.8498,-9.9041*side,3.0965*side)
        stroke=(-.0053*side,1.1489+j*.062,.0626-j*.056)
    return a,axis,stroke


def fowler_actuator(root,side,i,j,label,g):
    a,axis,stroke=fowler_motion(side,i,j)
    obj=finish(root,label,g,a,a)
    return animate(obj,"flap",axis,Vector(axis).length,stroke)


def linkage_rod(g,side,x0,x1,second):
    for v in (.08,.235,.408,.578,.817,.966):
        x=lerp(x0,x1,v)
        if min(abs(x-q) for q in fairing_tracks())<.287:
            x+=.305
        pivot=wing_xyz(side,x,slot_u(x,"primary"),-1)
        eye=vec(pivot,AZ,-.079)
        if second:
            a,b=vec(eye,AY,-.193),vec(eye,AY,.093)
            cylinder(g,"H",a,b,.008,12)
            for sy in (.067,.097):
                p=vec(eye,AY,sy)
                cylinder(g,"T",p,vec(p,AZ,.122),.016,10)
        else:
            shell=vec(eye,AY,-.109)
            lathe(g,"T",shell,AY,[(0.,.038),(.001,.047),(.006,.051),(.056,.051),
                   (.063,.047),(.063,.038),(0.,.038)],18)
            for sign in (-1,1):
                lo=vec(vec(shell,AX,sign*.043),AY,.026)
                hi=vec(lo,AZ,.111)
                cylinder(g,"k",lo,hi,.011,8)


def engine_stations():
    return [(6.805,10.563,3.886),(12.092,13.011,3.702)]


def engine_attitude():
    return radians(-1.176)


def pod_copies(name,g,speed=.0):
    first=None
    for base in list(scene.objects):
        if base.get("part")!="d30_pod":
            continue
        if first is None:
            obj=finish(base,name,g)
            first=obj
        else:
            obj=duplicate(base,first,ZERO)
        if speed:
            animate(obj,"fan",AY,speed)


def axial(y,r,t):
    return r*sin(t),y,r*cos(t)


def annular(g,guide,n=80,steps=2):
    rows=[]
    for y,r in fair_profile([(a,b) for a,b,k in guide],steps):
        rows.append([axial(y,r,t) for t in circle(n)])
    i=len(g[1])
    skin(g,guide[0][2],rows,True)
    g[2][i:]=[p[2] for p in guide[:-1] for j in range(n*steps)]


def cowl_profile():
    return [(.12,.89),(.286,.912),(.612,.937),(.847,.945),(1.412,.956),(2.259,.954),
            (2.991,.939),(3.872,.906),(4.485,.874),(4.77,.854),(4.954,.831)]


def cowl_point(y,t,d=.0):
    return axial(y,spline(cowl_profile(),y)[0]+d,t)


def cowl_zone(g,col,lo,hi,start,end,h=.005):
    rows=[]
    for y in interval(lo,hi,max(2,round(abs(hi-lo)/.073))):
        rows.append([cowl_point(y,t,h) for t in interval(start,end,max(2,round(abs(end-start)*20.)))])
    skin(g,col,rows,False,start>end)


def cowl_stops(g,y,t,w,h):
    p=cowl_point(y,t,-.001)
    q=cowl_point(y,t,.012)
    radial=(sin(t),0.,cos(t))
    moulding(g,"T",vec(p,AY,-w*.5),vec(p,AY,w*.5),.009,h,.002,radial)
    cylinder(g,"k",p,q,.011,10)
    for sy in (-1,1):
        h1=vec(p,AY,sy*w*.367)
        cylinder(g,"M",h1,vec(h1,radial,.012),.004,7)


def cascade(g,r1,r2,y0,chord,sweep,lean,curl,count,color,width,rows,segments,edge):
    # Cambered blade sections on concentric radial bands.
    basis=[]
    for t in fracs(rows):
        r=lerp(r1,r2,t)
        y=y0+lean*t
        upper=[]
        lower=[]
        for u in interval_cos(.0,1.,segments):
            phase=sweep*(t-.5)+lerp(.57,1.215,t)*curl*(u-.41)
            phase+=.029*sin(u*pi)*(.846-.47*t)
            thickness=width*(1.-.23*t)*(1.-.412*u)*sqrt(max(.0,4.*u*(1.-u)))/r
            v=y+chord*u*(1.-.137*t)
            upper.append((v,r,phase+thickness))
            lower.append((v,r,phase-thickness))
        basis.append(upper+list(reversed(lower[1:-1])))
    for a in circle(count):
        frame=[[axial(y,r,t+a) for y,r,t in row] for row in basis]
        begin=len(g[1])
        skin(g,color,frame,True,False,True)
        steps=len(frame[0])
        for j in range(len(frame)-1):
            i=begin+j*steps
            g[2][i]=edge
            g[2][i+steps-1]=edge


def yaw_station(z):
    return 38.183+.798*(z-7.12)


def tail_fin_sec(z):
    a,thick=spline([(6.48,29.413,1.016),(6.75,30.236,1.039),(6.947,31.391,1.02),
               (7.145,32.273,.984),(7.443,32.99,.922),(7.863,33.846,.891),
               (8.29,34.433,.862),(9.74,35.577,.799),(12.77,37.929,.713),
               (13.95,38.731,.703),(14.47,39.118,.684),(14.713,39.378,.561),
               (14.855,39.718,.354),(14.934,40.03,.088),(14.945,40.24,.007)],z)
    trailing=spline([(6.48,39.951),(7.12,40.386),(10.222,42.806),(13.194,45.236),
              (13.73,45.354),(14.357,45.01),(14.679,43.75),(14.945,40.258)],z,True)[0]
    return a,trailing,0.,0.,thick,0.


def fin_mark(side,y,z,h=0.):
    sec=tail_fin_sec(z)
    return side*(h+foil_half(sec,clamp((y-sec[0])/(sec[1]-sec[0])))),y,z


def yaw_edge(sec,z,d):
    return clamp((yaw_station(z)+d-sec[0])/(sec[1]-sec[0]))


def yaw_loop(z,u0,u1,n):
    return [(t[2],t[1],z) for t in wing_loop(1,z,tail_fin_sec(z),u0,u1,n)]


def horizontal_sec(x):
    a=39.068+.6791*x
    b=44.211+.32811*x
    z=13.959+.0114*x
    thickness=spline([(.197,.534),(1.8,.477),(7.627,.176),(8.161,.135),(8.463,.088)],x)[0]
    return a,b,z, z+.018*(1.-x*.126),thickness,0.


def pitch_y(x):
    return 42.636+.4302*x


def pitch_xz(x):
    sec=horizontal_sec(x)
    return x,pitch_y(x),camber_line(sec,(pitch_y(x)-sec[0])/(sec[1]-sec[0]))


def pitch_u(x,d=0.):
    sec=horizontal_sec(x)
    return (pitch_y(x)+d-sec[0])/(sec[1]-sec[0])


def pod_stations(y):
    # Each cowl has an asymmetric horizontal breadth. Narrow the inboard
    # shoulder against the cargo sill without cutting into the ramp's travel.
    return spline([
        (10.588,2.131,2.142,2.116,1.721,1.755),
        (10.614,2.14,2.237,2.008,1.684,1.816),
        (10.694,2.167,2.348,1.907,1.608,1.916),
        (10.871,2.207,2.503,1.792,1.518,2.018),
        (11.191,2.263,2.672,1.674,1.421,2.101),
        (11.668,2.319,2.868,1.589,1.318,2.215),
        (12.712,2.407,3.207,1.462,1.112,2.459),
        (14.644,2.483,3.703,1.337,.793,2.736),
        (16.479,2.518,3.977,1.359,.618,2.844),
        (17.258,2.523,4.019,1.385,.579,2.841),
        (18.814,2.52,4.021,1.397,.567,2.799),
        (20.963,2.509,4.002,1.417,.562,2.659),
        (22.454,2.495,3.958,1.443,.595,2.542),
        (23.236,2.464,3.845,1.486,.792,2.462),
        (24.441,2.437,3.443,1.886,1.063,2.296),
        (25.086,2.409,3.176,2.042,1.24,2.231),
        (26.217,2.315,2.722,2.043,1.531,2.084),
        (27.088,2.206,2.334,2.039,1.752,1.941),
        (27.415,2.107,2.149,2.055,1.812,1.886),
        (27.464,2.088,2.101,2.074,1.843,1.862)],y)


def pod_at(side,y,sec,t,h=.0):
    cx,x1,x0,z0,z1=sec
    s,c=sin(t),cos(t)
    zmid=lerp(z0,z1,.467)
    z=zmid+c*((z1-zmid if c>0. else zmid-z0)+h)
    if s<0.:
        inner=max(x0,2.056-.79*ease((1.49-z)/.394))
        x=cx+s*(cx-inner+h)
    else:
        x=cx+s*(x1-cx+h)
    return side*x,y,z


def pod_point(side,y,t,h=.0):
    return pod_at(side,y,pod_stations(y),t,h)


def pod_face(side,y,z,h=.0):
    sec=pod_stations(y)
    q=lerp(sec[3],sec[4],.467)
    a=acos(max(-1.,min(1.,(z-q)/(sec[4]-q if z>q else q-sec[3]))))
    return pod_at(side,y,sec,a,h)


def bogie_edges(y):
    sec=pod_stations(y)
    q=lerp(sec[3],sec[4],.467)
    return acos((1.137-q)/(q-sec[3])),pi+asin((sec[0]-2.105)/(sec[0]-sec[2]))


def pod_hardware(g,side,col,yz,w):
    pts=[pod_face(side,y,z,.003) for y,z in yz]
    tube(g,col,pts,w,7)


def main_tyres():
    return [18.181,19.844,21.507]


def bogie_door_point(side,y,u,h=0.):
    t=bogie_edges(y)[0]
    x,v,z=pod_point(1,y,t)
    return side*(x+.649*u-.071*u**3+.44*h),v,z-.117*u-.328*u*u+h


def well_station(side,y):
    a,b=bogie_edges(y)
    sec=pod_stations(y)
    outer=pod_at(side,y,sec,a)
    inner=pod_at(side,y,sec,b)
    x=side*outer[0]
    return [inner,(side*2.113,y,1.35),(side*2.217,y,1.745),
            (side*2.573,y,2.176),(side*3.334,y,2.111),
            (side*(x-.093),y,1.657),outer]


# Assembly: enamel

def enamel(root):
    # Name, neutral daylight swatch in sRGB, metalness, roughness and clearcoat.
    rows = [
        ("F", "Kunpeng • slate aircraft lacquer", (101,112,133), .09,.425,.15),
        ("W", "Flow fillet • blue grey", (98,109,130), .10,.435,.14),
        ("P", "Flying surfaces • grey blue", (106,116,135), .08,.455,.17),
        ("A", "Radome • dielectric grey", (125,135,155), .025,.49,.09),
        ("B", "Nacelle • high temperature enamel", (93,103,124), .13,.415,.15),
        ("I", "Shell fasteners • cool enamel", (129,140,158), .14,.418,.11),
        ("N", "Fuselage • stencil black", (24,30,43), .07,.45,.11),
        ("Y", "Serial • light cadmium", (255,218,104), .05,.44,.13),
        ("y", "Insignia • golden yellow", (255,204,48), .06,.37,.17),
        ("f", "Flying colours • vermilion", (210,44,44), .055,.415,.19),
        ("p", "Reflector • ivory", (236,224,194), .16,.37,.17),
        ("c", "Chromate primer • pale", (176,186,119), .32,.43,.07),
        ("j", "Reflector • smoke", (173,182,193), .25,.39,.11),
        ("o", "Shroud • charcoal", (48,57,74), .14,.54,.07),
        ("V", "Windscreen • laminated blue", (21,36,49), .47,.13,.64),
        ("C", "Window • oblique reflection", (33,50,62), .53,.17,.52),
        ("n", "Intake • brushed aluminium", (202,205,208), .47,.39,.19),
        ("l", "Throat • de-iced", (133,138,145), .22,.38,.15),
        ("t", "Fan • concave titanium", (177,168,158), .41,.41,.09),
        ("M", "Polished nickel alloy", (216,220,226), .82,.25,.14),
        ("L", "Satin aluminium", (182,187,194), .72,.36,.12),
        ("H", "Axle chrome", (215,221,226), .95,.18,.28),
        ("s", "Spinner • straw yellow", (194,168,77), .45,.49,.05),
        ("i", "Blade • edge", (179,175,168), .69,.38,.12),
        ("u", "De-icer • leading edge", (177,183,190), .52,.34,.19),
        ("T", "Fan • forged titanium", (108,113,121), .74,.36,.13),
        ("G", "Graphite", (60,65,74), .49,.38,.08),
        ("D", "Recess • slate", (73,85,105), .17,.53,.05),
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
        ("b", "Cargo deck • non-slip", (83,94,91), .42,.38,.13),
        ("k", "Strut anti-corrosion paint", (169,176,176), .40,.39,.13),
        ("r", "Port navigation ruby", (247,36,20), .16,.19,.67, .45),
        ("g", "Starboard navigation jade", (0,187,122), .17,.21,.68,.54),
        ("w", "Quartz landing lamp", (255,244,202), .22,.16,.67,.63),
        ("a", "Amber lens", (255,133,31), .17,.23,.39,.28),
    ]
    for values in rows:
        register(*values)


# Assembly: pressure_hull

def dielectric_edge(t):
    return 1.294-.253*max(cos(t),0.)**2 + .019*max(-cos(t),0.)**2


def edge_section(y,hw,shim=0.):
    sec=kun_section(y)
    a=kun_floor_t(sec,hw)
    return [kun_in_section(y,sec,t,shim) for t in interval(-a,a,216)]


def lip_closure(g,y,w,facing):
    sec=kun_section(y)
    a=kun_floor_t(sec,w)
    u=interval(a,2.*pi-a,62)
    cut=[kun_in_section(y,sec,t) for t in u]
    liner=[kun_in_section(y,sec,t,-.092) for t in u]
    skin(g,"o",[cut,liner],False,facing>0)


def gate_with_insignia(root,shell,gate):
    # Lay the star and bars into the hull itself. The paint object and
    # the surrounding metal meet at shared positions with no overlay.
    cy,cz=30.289,3.832
    mid=len(gate[0])//2
    start=next(i for i,row in enumerate(gate) if row[mid][1]>=28.5)
    stop=next(i for i,row in enumerate(gate) if row[mid][1]>=32.)
    lo,hi=60,103
    # Keep the curved panel's complete rim and the original loft samples.
    rim=[(j,hi) for j in range(start,stop)]
    rim+=[(stop,k) for k in range(hi,lo,-1)]
    rim+=[(j,lo) for j in range(stop,start,-1)]
    rim+=[(start,k) for k in range(lo,hi)]
    panel=rim+[(j,k) for j in range(start+1,stop) for k in range(lo+1,hi)]
    points=[]
    for j,k in panel:
        x,y,z=gate[j][mid+k]
        points.append(Vector((y-cy,z-cz)))
    regions=[list(range(len(rim)))]
    colours=["F"]

    def stencil(colour,outline):
        area=sum(a*d-b*c for (a,b),(c,d) in zip(outline,outline[1:]+outline[:1]))
        if area<0:
            outline=outline[::-1]
        start=len(points)
        for (a,b),(c,d) in zip(outline,outline[1:]+outline[:1]):
            count=1+int(max(abs(c-a),abs(d-b))/.025)
            points.extend(Vector((lerp(a,c,u),lerp(b,d,u))) for u in fracs(count)[:-1])
        regions.append(list(range(start,len(points))))
        colours.append(colour)

    for sign in (-1,1):
        for a,b,c,d,col in [(1.516,.691,.364,.223,"y"),(1.467,.712,.401,.166,"f")]:
            stencil(col,[(sign*h,v) for h,v in [(a,d),(b,d),(c,-.061),(c,-d),(a,-d)]])
    for r,col in [(.681,"y"),(.536,"f")]:
        stencil(col,flag_star(0.,0.,r))
    for sign in (-1,1):
        glyph=[(.021,.124),(.078,.124),(.091,.048),(.122,.023),(.099,-.02),(.051,.012)]
        stencil("y",[(a*sign,b) for a,b in glyph])
    stencil("y",[(-.112,-.104),(.112,-.104),(.112,-.055),(-.112,-.055)])

    # Support the paint over the tapering fuselage, including the two
    # concave corners of each bar. Coordinates here are local to the star.
    points.extend(Vector((.028*i+.005,.026*j+.002))
                  for i in range(-54,55) for j in range(-23,26))
    uv,_,faces,sources,_,layers=mathutils.geometry.delaunay_2d_cdt(points,[],regions,0,.00004)
    paint=sheet()
    metal_index,paint_index={},{}
    def emit(corners,col):
        block,lookup=(shell,metal_index) if col=="F" else (paint,paint_index)
        ids=[]
        for p in corners:
            if p not in lookup:
                lookup[p]=len(block[0])
                block[0].append(p)
            ids.append(lookup[p])
        block[1].append(tuple(ids))
        block[2].append(col)
        block[3].append(True)

    # Retain the rest of the loft as quads, down to the cargo-door lip.
    for j,(a,b) in enumerate(zip(gate,gate[1:])):
        for i in range(len(a)-1):
            if start<=j<stop and lo<abs(i+.5-mid)<hi:
                continue
            emit((a[i],a[i+1],b[i+1],b[i]),"F")
    for side in (-1,1):
        sample=[]
        for (u,v),source in zip(uv,sources):
            if source and min(source)<len(panel):
                j,k=panel[min(source)]
                sample.append(gate[j][mid+side*k])
            else:
                sample.append(kun_side(side,cy+u,cz+v))
        for tri,ids in zip(faces,layers):
            if 0 in ids:
                order=tri if side>0 else tri[::-1]
                emit((sample[i] for i in order),colours[max(ids)])
    rim_indices={i:metal_index[p] for p,i in paint_index.items() if p in metal_index}
    return finish(root,"august_first_insignia",paint).data,rim_indices


def pressure_hull(root):
    # A continuous loft with two real openings. These and the cargo doors
    # are evaluated from the same set of keel and side contours.
    shell=sheet()
    nose=sheet()
    angles=interval(-pi,pi,216)
    rows=[]
    for v in schedule([(0.,4),(.008,8),(.066,8),(.26,14),(1.,0)]):
        rows.append([kun_point(dielectric_edge(t)*v,t) for t in angles])
    skin(nose,"A",rows)
    patch(nose,"A",rows[0][:-1],True)
    for angle,d in [(0.,.313),(38.,.482),(79.,.485),(111.,.309),
                    (146.,.411),(180.,.322),(-146.,.411),(-111.,.309),(-79.,.485),(-38.,.482)]:
        t=radians(angle)
        strip=[]
        for v in interval(d,.981,25):
            w=.0045+.003*(1.-v)
            strip.append([kun_point(dielectric_edge(t)*v,t+q,.001+.006*(1.-(q/w)**2))
                          for q in interval(-w,w,6)])
        skin(nose,"j",strip)
    line=[kun_point(dielectric_edge(t),t,.001) for t in angles[:-1]]
    tube(nose,"D",line,.008,8,True)
    finish(root,"dielectric_nose",nose)

    rows=[]
    for v in fracs(29):
        rows.append([kun_point(lerp(dielectric_edge(t),3.384,v),t) for t in angles])
    skin(shell,"F",rows)
    nose_cut=[edge_section(y,.775) for y in interval(3.384,4.834,24)]
    skin(shell,"F",nose_cut)
    lip_closure(shell,3.384,.775,1)
    lip_closure(shell,4.834,.775,-1)
    rows=[]
    ring_angles=angles[:]
    for s in (-1,1):
        ring_angles.extend([s*radians(22.176+.483*i) for i in range(36)])
    ring_angles.sort()
    for y in schedule([(4.834,16),(6.55,14),(8.25,22),(10.35,5),(10.721,31),(11.402,11),(11.512,15),(12.89,24),(15.5,32),
                       (19.5,20),(21.8,17),(23.6,16),(25.1,0)]):
        sec=kun_section(y)
        rows.append([kun_in_section(y,sec,t,cowl_duct_depth(y,t)) for t in ring_angles])
    skin(shell,"F",rows)
    gate=[]
    for y in schedule([(25.1,23),(27.4,20),(29.4,20),(31.4,18),(33.2,21),
                       (35.3,15),(36.8,23),(38.7,0)]):
        gate.append(edge_section(y,cargo_lip(y)))
    badge,seam=gate_with_insignia(root,shell,gate)
    # At the forward edge of the cargo opening the exposed face points
    # aft. Fold its lining forward into the fixed side of the joint.
    upper=kun_floor_t(kun_section(25.1),cargo_lip(25.1))
    turns=interval(upper,2.*pi-upper,62)
    lip=[[kun_point(25.1,t,d) for t in turns] for d in (0.,-.092)]
    back=[[kun_point(25.09,t,d) for t in turns] for d in (-.004,-.088)]
    folded_return(shell,"o",lip,back,False)
    tail=[]
    upper=kun_floor_t(kun_section(38.7),1.384)
    angles=interval(-pi,-upper,43)[:-1]+interval(-upper,upper,188)[:-1]+interval(upper,pi,43)
    for y in schedule([(38.7,29),(40.3,21),(41.57,14),(42.22,7),(42.45,8),(42.539,5),(42.563,0)]):
        tail.append([hood_base(y,t) for t in angles])
    skin(shell,"F",tail)
    patch(shell,"F",tail[-1][:-1])
    hull=finish(root,"transport_hull",shell).data
    # Keep specular reflections continuous across the two editable meshes.
    normals=[hull.vertices[seam[v.index]].normal if v.index in seam else v.normal
             for v in badge.vertices]
    badge.normals_split_custom_set_from_vertices(normals)

    sill=sheet()
    for side,i in [(-1,0),(1,-1)]:
        edge=[r[i] for r in gate]
        lip=[(x-side*.013,y,z+.062) for x,y,z in edge]
        inner=[(x-side*.109,y,z+.254) for x,y,z in edge]
        skin(sill,"D",[edge,lip,inner],False,side>0)
        tube(sill,"D",[(x-side*.013,y,z+.027) for x,y,z in edge],.014)
        edge=[r[i] for r in nose_cut]
        lip=[(x-side*.026,y,z+.034) for x,y,z in edge]
        inner=[(x-side*.046,y,z+.484) for x,y,z in edge]
        skin(sill,"k",[edge,lip,inner],False,side>0)
        tube(sill,"D",edge,.011)
    finish(root,"aperture_sills",sill)


# Assembly: ramp_and_doors

def freight_platform(root):
    w=sheet()
    y0,y1=25.12,31.361
    ys=interval(y0,y1,57)
    ts=interval(-.953,.953,64)
    floor=[]
    for y in ys:
        row=[]
        for t in ts:
            x,yy,z=kun_door_point(y,t)
            d=.211*(1.593-z)*max(0.,1.-(y-y0)/.98)
            row.append(kun_door_point(y+d,t))
        floor.append(row)
    skin(w,"W",floor,False,True)
    cover=[[(t*2.012,y,ramp_z(y)) for t in ts] for y in interval(y0,y1-.346,57)]
    skin(w,"b",cover)
    for i in (0,-1):
        skin(w,"X",[floor[i],cover[i]],False,i==-1)
        skin(w,"o",[[r[i] for r in floor],[r[i] for r in cover]],False,i==0)
    at=(0.,y0,1.583)
    platform=finish(root,"freight_platform",w,at,at)
    animate(platform,"hatch",AX,-11.09)

def freight_closures(root):
    for side in (0,1,-1):
        g=sheet()
        ys=interval(31.435,38.634,69)
        ts=interval(0.,1.,21) if side else interval(-1.,1.,48)
        depth=.076 if side else .084
        shell=[[cargo_leaf(y,t,side) for t in ts] for y in ys]
        liner=[[cargo_leaf(y,t,side,-depth) for t in ts] for y in ys]
        skin(g,"F",shell,False,side>=0)
        skin(g,"k",liner,False,side<0)
        for i,m in [(0,-1),(-1,1)]:
            skin(g,"f",[shell[i],liner[i]],False,(m<0)==(side<0))
            skin(g,"f" if i==0 else "D",[[r[i] for r in shell],[r[i] for r in liner]],
                 False,(m<0)!=(side<0))
        if side:
            at=rear_hinge(side,31.4)
            axis=(-.641*side,7.3,1.875)
            leaf=finish(root,"side_petal",g,at,at)
            animate(leaf,"hatch",axis,-side*68.7)
        else:
            at=(0.,40.53,4.955)
            door=finish(root,"roof_gate",g,at,at)
            animate(door,"hatch",AX,-22.35)


def ramp_and_doors(root):
    freight_platform(root)
    freight_closures(root)


# Assembly: threshold_and_tracks

def horseshoe_flange(bed):
    # The back of the opening curves around the raised centre leaf.
    # Bridge the actual hull and lining rings (43 and 31 steps per half)
    # without a T-junction. Return the flange inside the fixed tail.
    upper=kun_floor_t(kun_section(38.7),1.384)
    def rim(n,y,d):
        arc=interval(upper,pi,n)[:-1]+interval(-pi,-upper,n)
        start=len(bed[0])
        bed[0].extend(hood_base(y,t,d) for t in arc)
        return list(range(start,start+len(arc)))
    def face(v,smooth):
        bed[1].append(tuple(v))
        bed[2].append("D")
        bed[3].append(smooth)
    def band(a,b,smooth):
        # Advance at segment midpoints so the diagonals stay short.
        m,n=len(a)-1,len(b)-1
        i,j=0,0
        while i<m or j<n:
            u=(2*i+1)*n
            v=(2*j+1)*m
            panel=[a[i],b[j]]
            if u>=v:
                j+=1
                panel.append(b[j])
            if u<=v:
                i+=1
                panel.append(a[i])
            face(panel,smooth)
    def join_rings(a,b,c,d):
        band(a,b,True)
        band(b,c,False)
        band(c,d,True)
        band(d,a,False)
        face([a[0],d[0],c[0],b[0]],False)
        face([a[-1],b[-1],c[-1],d[-1]],False)
    join_rings(rim(43,38.7,0.),rim(31,38.7,-.087),
               rim(31,38.726,-.082),rim(43,38.726,-.005))
    # Complete the upper joint where the transverse cargo lining and
    # the tapered tail lining stop at different depths in the same plane.
    def crown(n,y,d):
        start=len(bed[0])
        for t in interval(-upper,upper,n):
            x,_,z=hood_base(38.7,t,d)
            bed[0].append((x,y,z))
        return list(range(start,start+n+1))
    join_rings(crown(44,38.7,-.093),crown(111,38.7,-.087),
               crown(111,38.694,-.085),crown(44,38.694,-.094))


def sill_elbow(bed,side):
    # Moulded graphite corner joining the horizontal and sloping seals.
    # The narrow toe lies between the ramp end and the side door.
    boot=[]
    for x in interval(1.79,1.938,22):
        z=min(2.751,kun_rail(31.376,x)[2]-.006)
        curl=ease((x-1.79)/.067)
        shape=[(31.329,2.953),(31.329,2.862),(31.363,2.829),
               (31.372,z+.017),(31.375,z),(31.411,z+.004),
               (31.42,z+.024),(31.422,2.899),(31.471,2.942),
               (31.471,2.967),(31.393,2.973)]
        line=rounded_loop(shape,.005,4)
        boot.append([(side*x,y,lerp(2.927+.229*(h-z),h,curl)) for y,h in line])
    skin(bed,"G",boot,True,side<0,True)


def arch_seal(bed,side):
    # Inclined inner stop along each cheek of the scallop. Its overlap
    # is on the cabin side, out of the path of both the centre and side doors.
    stops=[]
    contour=[(-.035,.031),(-.008,.017),(.001,.022),(.001,.078),
             (-.009,.095),(-.109,.142),(-.149,.14),(-.148,.121),
             (-.066,.102),(-.035,.081)]
    section=rounded_loop(contour,.004,3)
    for x in interval(.863,1.432,46):
        a=side*kun_floor_t(kun_section(38.7),x)
        y=38.7+tail_scallop(x)
        row=[]
        for u,d in section:
            sweep=ease((x-1.011)/.367)*ease((-u-.035)/.109)
            row.append(kun_point(y+u-.119*sweep,a,-d-.011*sweep))
        stops.append(row)
    skin(bed,"G",stops,True,side<0,True)


def threshold(root):
    # Interleaved knuckles, red edge strips and narrow rubber bellows.
    bed=sheet()
    for side in (-1,1):
        edge=[]
        for y in interval(25.1,31.405,56):
            edge.append([kun_rail(y,side*x,depth) for x,depth in (
                (2.024,-.021),(2.011,.001),(1.984,.0),(1.966,-.005),
                (1.954,-.013),(1.946,-.014),(1.94,-.01),(1.937,-.009))])
        # The underside remains visible past the end of the rubber return.
        back=[[(x-side*.003,y,z+.003) for x,y,z in row] for row in edge]
        folded_return(bed,"W",edge,back,side<0)
        # A graphite return on the fixed threshold sits above the clearance
        # for the lowering deck, keeping a dark joint when seen from inside.
        rail=[]
        for y in interval(25.116,31.33,72):
            h=kun_rail(y,2.012)[2]
            ring_line=[(1.924,h+.061),(1.925,h-.095),(1.937,h-.106),
                       (1.952,h-.089),(1.97,h-.036),(1.979,h-.007),
                       (1.998,h+.016),(2.,h+.076),(1.953,h+.132)]
            rail.append([(side*x,y,z) for x,z in ring_line])
        skin(bed,"G",rail,True,side>0,True)
        for y in [31.74,32.43,34.38,36.24]:
            c=rear_hinge(side,y)
            for u,v in ((-.136,-.052),(.052,.136)):
                a=rear_hinge(side,y+u)
                b=rear_hinge(side,y+v)
                cylinder(bed,"P",a,b,.029,18,.029,.006)
                z=(u+v)*.5+y
                p=rear_hinge(side,z)
                target=kun_rail(z,side*(cargo_lip(z)+.088),-.032)
                moulding(bed,"P",p,target,.059,.044,.009)
            cylinder(bed,"T",rear_hinge(side,y-.147),rear_hinge(side,y+.147),.011,14)
            if y==36.24:
                p=rear_hinge(side,y+.104)
                bead(bed,"P",vec(p,AX,side*.061),(.023,.16,.054),32,12)
                cylinder(bed,"P",p,vec(p,AX,side*.05),.026,12)
        # Double return behind the side petals. The lip overhangs the
        # closed door from above so each leaf can swing out underneath.
        gasket=[]
        for y in interval(31.47,38.615,64):
            x=cargo_lip(y)
            z=kun_rail(y,x)[2]
            # Flare the last part of the seal into the arched stop.
            flare=ease((y-38.14)/.314)
            gasket.append([(side*(x-d),y,z+h) for d,h in
                           [(.019,.042),(.021,.108),(.086,.14),(.148+.024*flare,.089),
                            (.153+.03*flare,.07-.014*flare),(.131+.016*flare,.059-.018*flare),
                            (.066,.085),(.047,.043)]])
        skin(bed,"G",gasket,True,side>0,True)
        # Seat the folded lower lip on the same station lines as the
        # aperture. Roll it back under the round weather strip, leaving
        # the original exposed section clear of the swinging door.
        stations=schedule([(31.4,18),(33.2,21),(35.3,15),(36.8,23),(38.7,0)])
        stations[0]=31.416
        under=[]
        for y in stations:
            x=cargo_lip(y)
            h=kun_rail(y,x)[2]
            lip=[kun_rail(y,side*(x-d),of) for d,of in
                 [(0.,0.),(.009,-.008),(.013,-.011),(.014,-.014)]]
            lip.extend((side*(x-d),y,h+z) for d,z in (
                (.025,.0005),(.022,.005),(.015,.008),(.006,.008),(.002,.005)))
            under.append(lip)
        skin(bed,"D",under,True,side<0,True)
    ts=interval(-.969,.969,64)
    rows=[]
    for u in fracs(6):
        row=[]
        for t in ts:
            z=kun_door_point(25.12,t)[2]
            end=25.102+.162*(1.59-z)
            row.append(kun_door_point(lerp(25.1,end,u),t,u*(.009+.048*(1.-t*t))))
        rows.append(row)
    # Back the curved nose of the threshold above the swept platform.
    backing=[[(x,y+.001,z+.003) for x,y,z in row] for row in rows]
    folded_return(bed,"D",rows,backing,True)
    horseshoe_flange(bed)
    for side in (-1,1):
        sill_elbow(bed,side)
        arch_seal(bed,side)
    finish(root,"hinge_sills",bed)

def deck_paths(deck,y0,y1,z0,slope):
    # Visible tracks are estimates from the Zhuhai display floor. Carry
    # each trim and ring on its deck normal, including the raised ramp.
    up=norm((0.,-slope,1.))
    along=norm((0.,1.,slope))
    def top(x,y,d):
        return Vector((x,y,z0+(y-y0)*slope))+d*up
    for side in (1,-1):
        def deck_run(x,z,w,h,col,b=.002):
            moulding(deck,col,top(x*side,y0+.005,z),top(x*side,y1-.005,z),w,h,b)
        for a,b,col in [(.006,.252,"b"),(.264,.417,"G"),(.43,.692,"k"),(.704,.795,"o"),
                         (.802,.854,"b"),(.87,1.039,"G"),(1.056,1.125,"o"),
                         (1.137,1.543,"b"),(1.552,1.816,"k")]:
            deck_run((a+b)*.5,.008,b-a,.016,col)
        for x in (.258,.423,.697,.862,1.048,1.13,1.548,1.832):
            deck_run(x,.013,.014,.019,"L")
        for x in (.341,.955):
            deck_run(x,.016,.109,.006,"K")
            for direction in (-1,1):
                edge=x+direction*.063
                deck_run(edge,.019,.021,.019,"L")
                deck_run(edge,.029,.007,.003,"n",.001)
            for j,y in enumerate(interval(y0+.132,y1-.132,round((y1-y0)/.225))):
                center=top(side*x,y,.022)
                cylinder(deck,"S",center-.058*Vector(AX),center+.058*Vector(AX),.009,12)
                cylinder(deck,"L",center-.048*Vector(AX),center+.048*Vector(AX),.019,18,chamfer=.0024)
                for k in (-1,1):
                    if j%2:
                        p=top(side*x+.063*k,y,.030)
                        cylinder(deck,"G",p,p+.002*up,.005,8)
        for x in (.56,1.674):
            for y in interval(y0+.147,y1-.147,round((y1-y0)/.719)):
                p=top(x*side,y,.016)
                cylinder(deck,"S",p-.003*up,p+.004*up,.075,40,chamfer=.002)
                cylinder(deck,"K",p+.003*up,p+.005*up,.063,36)
                ring(deck,"n",p+.005*up,up,.068,.003,36,7)
                ring(deck,"M",p+.011*up,up,.048,.006,32,8)
                a=p+.012*up
                cylinder(deck,"S",a-.053*along,a+.053*along,.008,10)
                for k in (-1,1):
                    pin=p+.012*up+.033*k*along
                    cylinder(deck,"k",pin-.009*along,pin+.009*along,.012,12,chamfer=.0017)
                    screw=p+.066*k*Vector(AX)+.007*up
                    cylinder(deck,"S",screw,screw+.002*up,.0037,6)
        for y in interval(y0+.056,y1-.056,round((y1-y0)/.719)):
            for a,b in ((.019,.239),(1.153,1.525)):
                moulding(deck,"G",top(side*a,y,.016),top(side*b,y,.016),.006,.002,.0007,up=up)
            for x in (.082,.188,.728,.771,1.082,1.201,1.477):
                p=top(side*x,y+.025,.015)
                cylinder(deck,"L",p,p+.003*up,.0085,10,chamfer=.0007)


def handling_deck(root):
    deck=sheet()
    y0,y1=10.32,25.086
    h=1.576
    moulding(deck,"b",(0.,y0,h-.03),(0.,y1,h-.03),3.796,.06,.018)
    deck_paths(deck,y0,y1,h,.0)
    finish(root,"load_tracks",deck)

    out=sheet()
    deck_paths(out,25.123,30.984,ramp_z(25.123),.196)
    # The frame at the end of the loading platform is a tapered sandwich with
    # an inset web, four rail sockets and a sloping return over the centre door.
    def end(x,v,d=0.):
        z=kun_rail(31.361,x)[2]
        return x,31.361-.346*v+d,lerp(z,ramp_z(31.015),v)
    for a,b,col in ((.021,.193,"G"),(.24,.57,"o"),(.59,.936,"k"),(.94,.99,"X")):
        skin(out,col,[[end(x,v,.005) for x in interval(-1.864,1.864,42)] for v in (a,b)],False,True)
    for a,b,col in ((.17,.204,"k"),(.56,.603,"L"),(.937,.989,"c")):
        pts=[end(x,a,.008) for x in interval(-1.865,1.865,52)]
        tube(out,col,pts,.011,7)
    for i,x in enumerate(interval(-1.745,1.745,18)):
        p=end(x,.032,.018)
        q=end(x,.972,.018)
        if i%2==1:
            moulding(out,"k",p,q,.034,.018,.006)
        else:
            moulding(out,"X",p,q,.055,.023,.008)
        for v in (.322,.791):
            center=end(x,v,.034)
            cylinder(out,"L",center,vec(center,(0.,.8,.6),.011),.014,8)
    for x in interval(-1.59,1.59,10):
        a,b=end(x-.095,.811,.012),end(x+.095,.811,.012)
        moulding(out,"G",a,b,.058,.018,.008,up=(0.,.74,.58))
    for x in (-1.794,-1.063,-.662,.662,1.063,1.794):
        p=end(x,.5,.023)
        cylinder(out,"E",p,vec(p,AY,.019),.029,14,.022,.004)
    for x in (-1.874,1.874):
        a,b=(x,25.137,ramp_z(25.137)),(x,30.986,ramp_z(30.986))
        moulding(out,"k",a,b,.057,.077,.008)
    platform=chart("freight_platform")
    finish(platform,"roller_extension",out,ZERO,(0.,25.12,1.583))


def threshold_and_tracks(root):
    threshold(root)
    handling_deck(root)


# Assembly: interior

def liner_slice(y,inset=0.):
    w,z,h=liner_bounds(y)
    a=w-inset
    crown=h-inset
    side=[(a,y,z),(a,y,z+.102),(a,y,lerp(z,crown,.32)),
          (a,y,lerp(z,crown,.59)),(a-.026,y,lerp(z,crown,.76))]
    for theta in interval(.12,pi*.5,14):
        x=a*.617+(a*.383-.026)*cos(theta)
        side.append((x,y,lerp(z,crown,.76+.24*sin(theta))))
    side.extend([(a*.38,y,crown),(a*.22,y,crown)])
    return [(-x,t,u) for x,t,u in side]+[(0.,y,crown)]+list(reversed(side))


def freight_liner(root):
    g=sheet()
    stations=schedule([(10.32,17),(16.1,22),(24.51,9),(25.1,41),(31.4,58),(38.694,0)])
    shell=[liner_slice(y) for y in stations]
    skin(g,"h",shell,False,True)
    patch(g,"X",shell[0])
    # Close off the aft pressure frame above the aperture, with the lower
    # edge contoured around the rising roof-gate bearings.
    upper=kun_floor_t(kun_section(38.7),1.384)
    outer=[hood_base(38.7,t,-.093) for t in interval(-upper,upper,len(shell[-1])-1)]
    skin(g,"X",[shell[-1],outer],False,True)
    angles=interval(-pi,-upper,31)[:-1]+interval(-upper,upper,111)[:-1]+interval(upper,pi,31)
    cover=[]
    for y in interval(38.7,41.998,38):
        cover.append([hood_base(y,t,-.087) for t in angles])
    skin(g,"h",cover,False,True)
    patch(g,"X",cover[-1][:-1],True)
    for y in interval(10.4,38.61,39):
        tube(g,"X",liner_slice(y,.016),.027,7)
        if y<25.05:
            for side in (-1,1):
                x=side*1.903
                moulding(g,"k",(x,y,1.586),(x,y,4.666),.037,.057,.005,AX)
    for side in (-1,1):
        for layer,amt in [(1,.014),(2,.014),(3,.014),(13,.013),(18,.016)]:
            path=[]
            for sl in shell:
                x,y,z=sl[layer]
                path.append((-x*side-.016*side,y,z-.006))
            tube(g,"X",path,amt,7)
        base=[[row[i] for row in shell] for i in (0,-1)][int(side>0)]
        pieces=[]
        for x,y,z in base:
            if y<25.1:
                edge=side*1.87,y,1.556
            else:
                a,b,c=kun_rail(y,side*cargo_lip(y))
                edge=a-side*.035,b,c+.115
            pieces.append([edge,(x,y,z)])
        skin(g,"Z",pieces,False,side<0)
    finish(root,"cargo_lining",g)

def freight_rails(root):
    g=sheet()
    for side in (-1,1):
        for t in (.76,1.62):
            h=4.925 if t>1 else 5.46
            moulding(g,"L",(side*t,10.38,h),(side*t,24.45,h),.047,.041,.012)
            for y in interval(10.64,24.32,16):
                cylinder(g,"k",(side*t,y,h),(side*t,y,h+.192),.012,8)
        for i,y in enumerate(interval(10.82,28.115,19)):
            h=liner_bounds(y)[2]-.241
            moulding(g,"D",(side*1.244,y-.231,h),(side*1.244,y+.232,h),.16,.051,.016)
            moulding(g,"w",(side*1.244,y-.181,h-.017),(side*1.244,y+.191,h-.017),.117,.031,.013)
            for k in (-1,1):
                cylinder(g,"k",(side*1.244,y+k*.16,h),(side*1.244,y+k*.16,h+.244),.014,8)
            x=side*1.872
            if i<=15:
                for j in range(5):
                    y1=y-.307+j*.131
                    cylinder(g,"D",(x,y1,1.863),(x,y1,3.91),.009,6)
                for j in range(10):
                    z=1.864+j*.227
                    cylinder(g,"b",(x,y-.388,z),(x,y+.393,z),.009,6)
                for z in (1.86,3.931):
                    cylinder(g,"L",(x,y-.383,z),(x,y+.383,z),.023,8)
                    for t in (-.301,.301):
                        cylinder(g,"k",(x,y+t,z),(side*1.971,y+t,z),.014,7)
        # Sloped stiffener, cut-out bays, and the actuation lines along each sill.
        for j in range(26):
            a=lerp(25.221,38.618,j/26)
            b=lerp(25.221,38.618,(j+1)/26)
            x,z,h=liner_bounds(a)
            x1,z1,h1=liner_bounds(b)
            p,q=(side*(x-.043),a,z+.176),(side*(x1-.043),b,z1+.176)
            pierced_web(g,"c",p,q,AZ,.045,.251,.075,12)
            for v in (-.137,.137):
                moulding(g,"X",vec(p,AZ,v),vec(q,AZ,v),.075,.031,.006)
            a,b=vec(p,AZ,.269),vec(q,AZ,.269)
            cylinder(g,"T",a,b,.024,10)
            cylinder(g,"L",a,blend(a,b,.089),.039,12)
        # Red longitudinal trim and pale liner bands visible through the
        # loading aperture. No removable upper passenger deck or ramps.
        for x in (.821,):
            for z in (.0,.071):
                path=[(side*x,y,liner_bounds(y)[2]-.061-z) for y in interval(10.395,38.652,88)]
                tube(g,"J" if z==.071 else "G",path,.026 if z else .018,12)
            for y in interval(10.62,36.854,22):
                h=liner_bounds(y)[2]
                a=Vector((side*x,y,h-.132))
                cylinder(g,"L",a-.013*Vector(AY),a+.013*Vector(AY),.032,16)
                cylinder(g,"S",a,a+.151*Vector(AZ),.011,9)
        if side==1:
            for a,b in ((10.353,23.8),(23.81,31.32),(31.33,38.61)):
                arch=[liner_slice(y,.008) for y in interval(a,b,24)]
                skin(g,"k",[row[5:-5] for row in arch],False,True)
        for y in interval(28.72,33.18,6):
            h=liner_bounds(y)[2]-.282
            x=side*1.243
            moulding(g,"D",(x,y-.146,h),(x,y+.146,h),.183,.051,.016)
            moulding(g,"w",(x,y-.12,h-.023),(x,y+.12,h-.023),.141,.033,.009)
            cylinder(g,"L",(x,y,h),(x,y,h+.263),.017,12)
        # Aft face of the forward cargo partition.
        for x in (.39,.739,1.113,1.51):
            moulding(g,"c",(side*x,10.372,1.622),(side*x,10.372,5.147),.061,.03,.012,AY)
        for i in range(6):
            z=2.14+i*.521
            moulding(g,"h",(side*.022,10.364,z),(side*1.897,10.364,z),.038,.055,.01)
    finish(root,"load_handling",g)


def interior(root):
    freight_liner(root)
    freight_rails(root)


# Assembly: petal_links

def petal_links(root):
    for side in (-1,1):
        obj=next(o for o in scene.objects if o.get("part")=="side_petal" and o.location.x*side>.0)
        g=sheet()
        for y in (31.74,32.43,34.38,36.24):
            a=rear_hinge(side,y-.046)
            b=rear_hinge(side,y+.046)
            lathe(g,"k",a,Vector(b)-Vector(a),[(0.,.013),(0.,.024),(.006,.027),(.09,.027),
                   (.095,.024),(.095,.013),(0.,.013)],20)
            c=rear_hinge(side,y)
            p=cargo_leaf(y,.863,side,-.024)
            q=cargo_leaf(y,.733,side,-.064)
            m=blend(c,p,.731)
            moulding(g,"L",vec(c,norm(Vector(p)-Vector(c)),.022),p,.057,.024,.004)
            cylinder(g,"G",m,q,.021,12)
            for v in (-.086,.086):
                point=cargo_leaf(y+v,.824,side,-.082)
                a=cargo_leaf(y+v,.958,side,-.073)
                b=cargo_leaf(y+v,.613,side,-.075)
                moulding(g,"G",a,b,.074,.021,.006)
                cylinder(g,"k",point,vec(point,AZ,.013),.018,8)
            for x in (.092,.463,.762):
                p=cargo_leaf(y,x,side,-.08)
                cylinder(g,"L",p,vec(p,AZ,.014),.019,8)
        for y in (31.583,33.06,35.051,36.94):
            a=cargo_leaf(y-.072,.052,side,-.04)
            b=cargo_leaf(y+.072,.052,side,-.04)
            cylinder(g,"T",a,b,.041,16,.041,.008)
            for q in (-.041,.036):
                a=cargo_leaf(y+q,.053,side,-.039)
                b=cargo_leaf(y+q,.133,side,-.04)
                cylinder(g,"L",a,b,.022,9)
        for x in (.103,.766):
            path=[cargo_leaf(y,x,side,-.074) for y in interval(31.454,38.61,48)]
            tube(g,"L",path,.018,8)
        for y in interval(31.61,38.485,10):
            p=cargo_leaf(y,.08,side,-.083)
            q=cargo_leaf(y,.833,side,-.085)
            moulding(g,"k",p,q,.044,.026,.006)
        pivot=rear_hinge(side,31.4)
        finish(obj,"side_door_joints",g,ZERO,pivot)

    g=sheet()
    for t in (-.845,.845):
        tube(g,"T",[cargo_leaf(y,t,0,-.083) for y in interval(31.451,38.62,62)],.026,8)
    for y in interval(31.521,38.491,13):
        tube(g,"X",[cargo_leaf(y,t,0,-.082) for t in interval(-.88,.88,24)],.024,7)
    # Narrow stepped overlaps at the rising centre leaf. The side leaves
    # travel out and down while the centre panel carries this lip upward.
    for side in (-1,1):
        seam=[]
        for y in interval(31.501,38.59,80):
            path=[]
            for x,d in ((-.053,-.027),(-.009,-.025),(.003,-.045),(.007,-.096),
                        (.054,-.143),(.051,-.162),(-.011,-.125),(-.024,-.075),(-.053,-.072)):
                t=(cargo_center(y)+x)/(cargo_center(y)-.021)
                path.append(cargo_leaf(y,t*side,0,d))
            seam.append(path)
        skin(g,"G",seam,True,side>0,True)
    finish(chart("roof_gate"),"keel_frame",g,ZERO,(0.,40.53,4.955))


# Assembly: flight_deck

def windscreen_unit(side,seat):
    g=sheet()
    panes=["V","C","V"]
    edges=[(1.084,1.107,-.002,"D"),(1.063,1.080,.012,"P"),
           (1.049,1.063,.022,"n"),(1.024,1.041,.024,"L"),
           (1.012,1.022,.023,"N"),(.987,.986,.014,"K"),(.979,.977,.013,panes[seat])]
    rows=[]
    for w,h,depth,col in edges:
        pts=frame_samples(w,h,.047,16,5)
        rows.append([screen(side,seat,u+.5,v+.5,depth) for u,v in pts])
    for h in interval(.96,.036,9):
        rows.append([screen(side,seat,.5+h*u,.5+h*v,.013+.006*(1.-h*h)) for u,v in pts])
    i=len(g[1])
    skin(g,panes[seat],rows,True,side<0)
    g[2][i:i+len(pts)*len(edges)]=[row[3] for row in edges for k in pts]
    patch(g,panes[seat],rows[-1],side<0,True)
    for k in (.0,1.):
        for t in (.066,.378,.663,.944):
            point=screen(side,seat,t,k*1.058-.029,.021)
            bead(g,"T",point,(.0047,.0047,.0047),8,4)
    return g


def wiper_arm(g,side):
    a=screen(side,0,.685,-.43,.025)
    p=screen(side,0,.685,-.43,.072)
    q=screen(side,0,.639,-.182,.079)
    tip=screen(side,0,.774,-.126,.084)
    cylinder(g,"D",screen(side,0,.685,-.43,-.008),p,.045,20,.034,.006)
    cylinder(g,"T",p,vec(p,AZ,.024),.024,14,.021,.004)
    moulding(g,"N",p,q,.026,.033,.006,AX)
    moulding(g,"N",q,tip,.031,.021,.005)
    for h,r,col in [(.034,.013,"K"),(.047,.009,"N"),(.073,.009,"N")]:
        path=[screen(side,0,t,-.115-.082*(t-.742)**2,h) for t in interval(.476,1.036,15)]
        tube(g,col,path,r,8)
    for t in (.558,.91):
        p=screen(side,0,t,-.13,.048)
        cylinder(g,"N",tip,p,.011,7)
    for t in (.531,.744,.972):
        cylinder(g,"G",screen(side,0,t,-.12,.072),screen(side,0,t,-.12,.018),.008,7)
    for q in (.0,.054):
        cylinder(g,"K",vec(a,AX,q*side),vec(p,AX,q*side),.006,7)


def flight_deck(root):
    trim=sheet()
    for side in (1,-1):
        for seat in range(3):
            finish(root,"windscreen",windscreen_unit(side,seat))
        wiper_arm(trim,side)
        for i in range(4):
            y=3.008+.02*i
            z=3.986-i*.17
            circular_port(trim,side,y,z,[.019,.021,.027,.042][i],"p","T",.004)
        # Paired static probes downstream of the observation lights.
        for z in (3.75,3.969):
            a=kun_side(side,4.413,z,-.015)
            b=vec(a,AX,side*.13)
            c=vec(b,(side*.64,-1.,-.01),.073)
            p=vec(c,AY,-.214)
            cylinder(trim,"D",a,b,.042,20,.022,.004)
            cylinder(trim,"L",b,c,.024,14,.015,.003)
            cylinder(trim,"H",c,p,.014,18,.01,.002)
            cylinder(trim,"N",p,vec(p,AY,-.011),.008,10)
    p=kun_point(1.27,0.)
    axis=norm((0.,-.923,.384))
    lo=vec(p,axis,-.031)
    hi=vec(p,axis,.033)
    cylinder(trim,"I",lo,hi,.066,28,.063,.005)
    ring(trim,"n",hi,axis,.047,.009,28,8)
    cylinder(trim,"V",hi,vec(hi,axis,.009),.042,24,.038,.003)
    finish(root,"flight_deck_fittings",trim)


# Assembly: access_hatches

def crew_hatch(g,side):
    y,z=6.903,2.665
    pressure_panel(g,side,y,z,1.139,2.008,.154,.029,"F")
    circular_port(g,side,y,z+.655,.103,"C","I",.024)
    for h in (2.329,2.991):
        p=kun_side(side,6.198,h,.037)
        q=kun_side(side,6.677,h,.038)
        v=Vector(q)-Vector(p)
        lathe(g,"P",p,v,[(0.,.008),(.047,.024),(.146,.056),(.254,.052),(.432,.016),
                          (v.length,.006)],24,True)
        collar=blend(p,q,.312)
        ring(g,"D",collar,v,.053,.006,18,7)
        a=kun_side(side,6.355,h,-.009)
        cylinder(g,"T",a,collar,.035,12,.032)
    for i in (-1,1):
        y0=y+i*.265
        p=kun_side(side,y0,1.598,.0)
        cylinder(g,"K",p,vec(p,AX,side*.023),.025,10)
    pressure_panel(g,side,y,1.801,.38,.091,.026,.008,"N",.016)
    flank_bar(g,side,"p",y-.129,1.789,y+.13,1.817,.034)
    flank_path(g,"D",side,[(6.862,1.911),(6.913,1.975),(6.958,1.911)],.009,.017)
    for j in range(2):
        flank_bar(g,side,"I",6.812,1.978+j*.024,6.975,1.989+j*.024,.022)
    # The small triangular drip lip is just above the rectangular personnel door.
    flank_path(g,"N",side,[(6.054,3.872),(6.803,3.921),(7.431,3.962),(7.953,3.975)],.014,.012)
    p=kun_side(side,9.669,2.396,.004)
    axis=(side,0.,-.321)
    cylinder(g,"T",p,vec(p,axis,.036),.09,22,.078,.008)
    cylinder(g,"k",vec(p,axis,.025),vec(p,axis,.054),.047,19,.041,.006)


def rescue_stencil(g,side,y,z):
    for j in (-1,1):
        for k in (-1,1):
            a,b=y+j*.705,z+k*.337
            flank_bar(g,side,"Y",a,b,a-j*.109,b-k*.031)
            flank_bar(g,side,"Y",a,b-k*.031,a-j*.032,b-k*.108)
    flank_bar(g,side,"Y",y-.046,z-.344,y+.046,z-.316)
    for j in range(10):
        a=y+(j-4.5)*.086
        flank_bar(g,side,"p",a-.017,z+.152,a+.016,z+.197)


def access_hatches(root):
    for side in (1,-1):
        g=sheet()
        crew_hatch(g,side)
        for y,z in ((9.417,4.146),(23.866,4.083)):
            pressure_panel(g,side,y,z,.561,.923,.089,.019,"P")
            circular_port(g,side,y,z-.186,.09,"C","I",.022)
            pressure_panel(g,side,y,z+.215,.129,.139,.019,.006,"p",.016)
            flank_bar(g,side,"o",y-.035,z+.17,y+.034,z+.205,.034)
            rescue_stencil(g,side,y,z-.757)
        pressure_panel(g,side,25.141,2.789,.786,1.34,.097,.016,"P")
        circular_port(g,side,25.141,2.942,.102,"P","I",.02)
        pressure_panel(g,side,25.142,2.649,.161,.179,.038,.007,"p",.016)
        flank_bar(g,side,"o",25.091,2.59,25.192,2.625,.034)
        pressure_panel(g,side,27.192,3.367,.219,.315,.025,.01,"I")
        circular_port(g,side,27.619,3.449,.087,"j","k",.01)
        for y,z in [(7.81,2.176),(8.992,2.93),(22.414,3.449),(24.577,2.711),(5.177,2.116)]:
            circular_port(g,side,y,z,.041,"n","T",.007)
        # Foil reflectors are split into six alternating panels.
        reflector(g,side,8.071,4.063,1.76)
        reflector(g,side,29.013,4.163,1.81)
        finish(root,"crew_and_escape_doors",g)


# Assembly: service_markings

def service_strokes(g,side,y,z,s,character):
    # Stroke outlines on a twenty-unit square. Each glyph reads normally
    # from the viewer's side, the sequence runs from nose to tail.
    def bar(x1,z1,x2,z2):
        flank_bar(g,side,"N",y+side*s*(x1-10),z+s*(10-z1),
                  y+side*s*(x2-10),z+s*(10-z2),.006)
    def slab(points):
        foil_region(g,"N",side,[(y+side*s*(a-10),z+s*(10-b)) for a,b in points],.0064,2)
    def box(a,b,c,d,w):
        bar(a,b,a+w,d)
        bar(c-w,b,c,d)
        bar(a+w,b,c-w,b+w)
        bar(a+w,d-w,c-w,d)
    if character==0:
        box(.83,4.414,19.17,14.196,2.118)
        for a,b in ((.313,4.414),(6.532,12.078),(14.196,19.78)):
            bar(8.935,a,11.065,b)
    elif character==1:
        box(.796,.84,19.201,19.184,1.973)
        for a,b,c,d in ((4.36,4.328,15.63,6.148),(4.989,8.272,15.015,10.092),
                        (4.012,13.713,15.831,15.588),(9.071,6.148,10.947,8.272),
                        (9.071,10.092,10.947,13.713)):
            bar(a,b,c,d)
        slab([(11.437,11.273),(13.085,10.486),(14.89,12.627),(13.128,13.57)])
    elif character==2:
        slab([(7.979,.8),(10.108,.074),(11.512,2.697),(9.216,2.697)])
        bar(.841,2.697,19.127,4.698)
        for a in (.841,16.886):
            bar(a,4.698,a+2.241,7.201)
        slab([(1.332,8.472),(6.842,5.098),(8.503,6.683),(2.739,10.431)])
        slab([(11.659,6.844),(13.25,5.203),(18.865,8.681),(17.343,10.444)])
        bar(3.147,10.686,16.814,12.714)
        bar(8.823,12.714,11.177,17.114)
        bar(.93,17.114,19.07,19.179)
    else:
        bar(.889,.942,19.123,3.045)
        for a in (.889,16.826):
            bar(a,3.045,a+2.297,5.262)
        bar(2.682,5.733,17.318,7.638)
        slab([(7.025,3.413),(9.196,3.879),(8.392,5.733),(6.043,5.733)])
        slab([(5.183,7.638),(7.52,7.638),(5.182,10.613),(2.562,10.613)])
        bar(2.562,10.613,17.646,12.592)
        bar(9.309,8.328,11.548,10.613)
        bar(9.309,12.592,11.548,14.697)
        bar(.48,14.697,19.52,16.761)
        bar(9.309,16.761,11.548,19.934)


def service_titles(root):
    g=sheet()
    for side in (-1,1):
        for i in range(4):
            service_strokes(g,side,4.91+.674*i,4.245,.0238,i)
        flank_bar(g,side,"N",6.919,4.516,7.247,4.616)
        flank_bar(g,side,"I",6.973,4.543,7.205,4.567,.009)
        for c in (3.419,3.675):
            flank_bar(g,side,"N",c-.038,2.79,c+.038,3.274,.005)
    finish(root,"service_titles",g)


def service_markings(root):
    service_titles(root)


# Assembly: carry_through

def box_panel(side,x0,x1):
    g=sheet()
    bottom=[]
    crown=[]
    after=[]
    for x in interval(x0,x1,max(19,round(11*(x1-x0)))):
        sec=root_airfoil(x)
        a=slat_end(x)
        b=slot_start(x)
        # The spoiler wells are inset into the top surface. A thin shelf
        # below the trailing leaf is distinct from the external skin.
        mid=lerp(a,b,.684)
        bot=[span_xyz(side,x,sec,u,-1) for u in interval(a,b,52)]
        top=[span_xyz(side,x,sec,u,1) for u in interval(a,mid,42)]
        cut=[span_xyz(side,x,sec,u,1,-.074) for u in interval(mid,b,24)]
        bottom.append(bot)
        crown.append(top)
        after.append(cut)
    skin(g,"F",bottom,False,side<0)
    skin(g,"F",crown,False,side>0)
    skin(g,"D",after,False,side>0)
    # A slot for each retracted slat track remains hidden inside the box.
    last=x0
    for cx in guide_positions()+[x1+.105]:
        lo=cx-.105
        hi=cx+.105
        if lo<last or lo>x1+.0001:
            continue
        row=[]
        for x in interval(last,lo,max(3,round((lo-last)*12.))):
            row.append([wing_xyz(side,x,slat_end(x),v) for v in [-1,1]])
        skin(g,"B",row,False,side>0)
        if hi<=x1:
            for f in (-1,1):
                row=[]
                for x in interval(lo,hi,5):
                    row.append([wing_xyz(side,x,slat_end(x),v) for v in (f*.58,f)])
                skin(g,"D",row,False,side*f>0)
        last=hi
    skin(g,"G",[[a[-1],b[0]] for a,b in zip(crown,after)],False,side>0)
    if x0 in (2.74,10.94):
        # Recess in the aft spar. The rounded flap noses retract into
        # a lined pocket below the spoiler well rather than a solid wall.
        pocket=[]
        for x in interval(x0,x1,84):
            p=wing_xyz(side,x,slot_start(x),-1)
            q=wing_xyz(side,x,slot_start(x),1,-.074)
            lo=vec(p,AZ,.015)
            hi=vec(q,AZ,-.012)
            pocket.append([p,lo,vec(lo,AY,-1.219),vec(hi,AY,-1.219),hi,q])
        for j,key in enumerate(("G","D","o","D","G")):
            skin(g,key,[row[j:j+2] for row in pocket],False,side<0)
    else:
        skin(g,"D",[[a[-1],b[-1]] for a,b in zip(bottom,after)],False,side<0)
    for i,m in [(0,-1),(-1,1)]:
        patch(g,"F",bottom[i]+list(reversed(after[i]))+list(reversed(crown[i])),side!=m)
    return g


def carry_through(root):
    for side in (1,-1):
        for x0,x1 in ((.417,2.74),(2.74,10.94),(10.94,18.434),(18.434,24.757)):
            finish(root,"upper_wing",box_panel(side,x0,x1))
        g=sheet()
        for x0,x1 in [(.417,2.739),(6.624,7.026),(11.882,12.355),(24.175,24.756)]:
            rings=[]
            for x in interval(x0,x1,16):
                rings.append(wing_loop(side,x,root_airfoil(x),.0,slat_end(x),19))
            skin(g,"F",rings,True,side<0,True)
        # Static trailing fillers end short of each moving panel.
        for x0,x1 in ((.427,2.84),(18.38,18.405),(24.024,24.756)):
            rings=[wing_loop(side,x,root_airfoil(x),slot_start(x),1.,26) for x in interval(x0,x1,12)]
            skin(g,"W",rings,True,side<0,True)
        finish(root,"wing_closings",g)


# Assembly: lift_surfaces

def lift_surfaces(root):
    # Separated leading edge slats with fixed engine-pylon notches;
    # the outboard nose gets its own spanwise break at station 18.84.
    for side in (1,-1):
        for j,(x0,x1) in enumerate(slat_panel_bounds()):
            g=sheet()
            rows=[]
            for x in interval(x0,x1,52):
                sec=root_airfoil(x)
                u=slat_end(x)-.021/(sec[1]-sec[0])
                rows.append(wing_loop(side,x,sec,.0,u,24))
            skin(g,"u",rows,True,side<0,True)
            for x in guide_positions():
                if x0<x<x1:
                    p=wing_xyz(side,x,slat_end(x),0)
                    q=vec(p,(.0,1.,-.061),.58 if j<3 else .421)
                    v=norm(Vector(q)-Vector(p))
                    moulding(g,"T",vec(p,v,-.067),q,.051,.049,.009)
                    cylinder(g,"L",p,q,.029,14)
                    cylinder(g,"G",vec(p,v,-.053),vec(p,v,.063),.041,14)
            linkage=[(-.409,-.119),(-.393,-.119),(-.354,-.119),(-.236,-.055)][j]
            store_control(root,side,"leading_slat",g,x0,x1,"flap","slat",21.5,(0.,*linkage))
        for i,(x0,x1) in enumerate(fowler_bounds()):
            for j,zone in enumerate(("primary","vane")):
                g=sheet()
                split_flap_panel(g,side,x0,x1,zone)
                if zone=="primary":
                    nose_knuckles(g,side,x0,x1,False)
                linkage_rod(g,side,x0,x1,j)
                fowler_actuator(root,side,i,j,"fowler_"+zone,g)
        g=sheet()
        x0,x1=18.462,23.972
        rows=[]
        for x in interval(x0,x1,68):
            sec=root_airfoil(x)
            u=slot_start(x)+.068/(sec[1]-sec[0])
            rows.append(wing_loop(side,x,sec,u,1.,24))
        skin(g,"P",rows,True,side<0,True)
        store_control(root,side,"roll_panel",g,x0,x1,"aileron","root",-15.75,linked=True)


# Assembly: spoiler_panels

def spoiler_x(x,u,h=.0):
    a,b=slat_end(x),slot_start(x)
    start=lerp(a,b,.684)
    return lerp(start,b,u)+(h/(root_airfoil(x)[1]-root_airfoil(x)[0]))


def speed_board(side,x0,x1,start_gap,end_gap):
    g=sheet()
    outer=[]
    inner=[]
    for x in interval(x0,x1,25):
        sec=root_airfoil(x)
        a,b=spoiler_x(x,.0,start_gap),spoiler_x(x,1.,-end_gap)
        outer.append([span_xyz(side,x,sec,u,1) for u in interval(a,b,19)])
        inner.append([span_xyz(side,x,sec,u,1,-.029) for u in interval(a,b,19)])
    skin(g,"P",outer,False,side>0)
    skin(g,"B",inner,False,side<0)
    for i in (0,-1):
        skin(g,"D",[[r[i] for r in outer],[r[i] for r in inner]],False,(i==0)==(side>0))
        skin(g,"D",[outer[i],inner[i]],False,(i==0)!=(side>0))
    return g


def spoiler_panels(root):
    for side in (1,-1):
        last=.417
        wells=sheet()
        for x0,x1 in spoiler_bounds():
            if x0>last+.02:
                finish(root,"spoiler_end",speed_board(side,last,x0-.022,.001,.003))
            g=speed_board(side,x0,x1,.028,.005)
            for x in interval(x0+.147,x1-.147,5):
                p=wing_xyz(side,x,spoiler_x(x,.0),1,-.014)
                axis=norm(Vector(wing_xyz(side,x+.112,spoiler_x(x+.112,.0),1))-
                          Vector(wing_xyz(side,x-.112,spoiler_x(x-.112,.0),1)))
                cylinder(wells,"L",vec(p,axis,-.072),vec(p,axis,.072),.011,12)
                for sign in (-1,1):
                    q=vec(p,axis,.053*sign)
                    cylinder(wells,"T",q,vec(q,AY,-.044),.008,8)
                line=[wing_xyz(side,x,spoiler_x(x,u),1,-.071) for u in interval(.087,.928,11)]
                tube(wells,"G",line,.008,7)
            a=wing_xyz(side,x0,spoiler_x(x0,.0),1,-.015)
            b=wing_xyz(side,x1,spoiler_x(x1,.0),1,-.015)
            for x in interval(x0+.185,x1-.185,5):
                pts=[wing_xyz(side,x,spoiler_x(x,u),1,-.03) for u in interval(.098,.941,12)]
                tube(g,"B",pts,.008,7)
            blade=finish(root,"lift_dumper",g,a,a)
            animate(blade,"brake",norm(Vector(b)-Vector(a)),side*41.)
            last=x1+.023
        finish(root,"spoiler_hardware",wells)
        finish(root,"outboard_skin",speed_board(side,last,24.757,.002,.003))


# Assembly: flap_carriages

def canoe_ring(side,x,y,top,low,half,shift=.0):
    points=[]
    for t in circle(32):
        u,v=sin(t),cos(t)
        # Narrow radius keel, flatter blended shoulder.
        r=abs(u)**.85*(1. if u>=0 else -1.)
        h=abs(v)**.726*(1. if v>=0 else -1.)
        z=lerp(low,top,.5+.5*h)
        points.append((side*(x+shift+r*half*(1.+.124*v)),y,z))
    return points


def track_body(fixed,carriage,side,x,i):
    # Recover the guide path in the local flap frame by inverse kinematics:
    # every intermediate pose passes through the bore of the fixed eye.
    a,axis,stroke=fowler_motion(side,i,0)
    n=norm(axis)
    r=Vector(axis).length
    edge=wing_xyz(side,x,slot_start(x),-1)
    offset=.238 if x<6. else (.367 if x<9. else .455)
    anchor=Vector(edge)+Vector((.0,offset,-.154))
    rail=[]
    for t in fracs(32):
        q=Quaternion(n,-radians(r)*t)
        rail.append(Vector(a)+q@(anchor-Vector(a)-Vector(stroke)*t))
    tube(carriage,"H",rail,.027,14)
    tube(carriage,"T",rail[21:],.031,14)
    e=norm(Vector((.0,1.,.208)))
    lathe(fixed,"L",anchor,e,[(-.018,.064),(-.018,.079),(-.011,.084),(.011,.084),
          (.018,.079),(.018,.064),(.011,.059),(-.011,.059),(-.018,.064)],28)
    for s in (-1,1):
        lo=vec(anchor,AX,s*.074)
        hi=vec(lo,(s*.33,-1.,.288),.193)
        cylinder(fixed,"T",lo,hi,.036,12)
        cylinder(fixed,"k",lo,vec(lo,AX,s*.057),.023,12)
    # The fixed fairing is hollow, leaving full travel for the carriage.
    sec=root_airfoil(x)
    y0,y1,z0,z1,_,_=sec
    at=anchor[1]
    depth=anchor[2]-rail[-1][2]
    dy=anchor[1]-rail[-1][1]
    dims=[
      (-3.198 if not i else -2.659,.018,.059,.068),
      (-2.66 if not i else -2.165,.168,.246,.49),
      (-dy-.551,.232,.55*depth+.271,.964),
      (-dy-.108,.258,depth+.254,1.),
      (-dy+.124,.256,depth+.251,.826),
      (-.413,.249,depth*.94+.261,.325),
      (-.206,.229,depth*.79+.245,.125),
      (-.127,.227,.457,.071)
    ]
    shell=[]
    for v in interval(dims[0][0],dims[-1][0],34):
        w,h,k=spline(dims,v)
        y=at+v
        u=clamp((y-y0)/(y1-y0))
        peak=camber_line(sec,u)-foil_half(sec,u)
        top=peak+lerp(.045,-.076,ease((v+offset+.11)/.21))
        if 6.<x<8.:
            top+=.028*ease((v+.43)/.134)
        shell.append(canoe_ring(side,x,y,top,peak+.045-h,w,-.064*k))
    skin(fixed,"B",shell,True,side<0)
    patch(fixed,"F",shell[0],side>0)
    # The fairing tapers around the bearing. An open longitudinal throat
    # lets the hooked flap mount pass without cutting through the shell.
    rim=[]
    for f in fracs(16):
        y=at+lerp(-.127,.155,f)
        u=clamp((y-y0)/(y1-y0))
        peak=camber_line(sec,u)-foil_half(sec,u)
        top=peak+lerp(-.048 if 6.<x<8. else -.076,-.144 if x<5. else -.093,ease(f))
        trace=canoe_ring(side,x,y,top,peak-lerp(.412,.417,f),lerp(.227,.18,f),-.00454)
        rim.append(trace[3:30])
    skin(fixed,"B",rim,False,side<0)
    inlet=[]
    for row in rim:
        inlet.append([(side*x+(p[0]-side*x)*.95,p[1],.931*p[2]+.069*anchor[2]-.006) for p in row])
    skin(fixed,"o",inlet,False,side>0)
    skin(fixed,"D",[rim[-1],inlet[-1]],False,side<0)
    for j in (0,-1):
        tube(fixed,"D",[p[j] for p in rim],.006,7)
    # Tapered rear shell with an articulated shoe and a captive guide tube.
    tail=[]
    q=anchor[1]+.206
    l=y1-q+(.148 if i else .112)
    dims=[(0.,.158,.31,.073),(.044,.179,.361,.034),(.191,.204,.419,.014),
          (.412,.193,.38,.032),(.534,.151,.348,.096),(.799,.097,.287,.117),
          (.921,.059,.227,.132),(.98,.028,.178,.183),(1.,.016,.131,.209)]
    for f in fracs(32):
        w,h,gap=spline(dims,f)
        y=q+l*f
        u=clamp((y-y0)/(y1-y0))
        clearance=.104*ease((y-lerp(edge[1],y1,.424))/.248)
        top=camber_line(sec,u)-foil_half(sec,u)-max(gap,clearance)
        tail.append(canoe_ring(side,x,y,top,top-h,w))
    skin(carriage,"W",tail,True,side<0,True)
    for j in (6,27):
        tube(carriage,"D",tail[j],.005,7,True)
    for sign in (-1,1):
        strips=[]
        for j in range(11,18):
            strips.append([vec(tail[j][k*sign],AX,sign*side*.004) for k in range(7,10)])
        skin(carriage,"j",strips,False,sign*side<0)
    for sign in (-1,1):
        # Bearing plate riveted to the underside of the primary flap.
        points=[]
        end=min(.298,(lerp(edge[1],y1,.593)-q-.083)/l)
        for f in interval(.024,end,12):
            y=q+l*f
            u=clamp((y-y0)/(y1-y0))
            p=wing_xyz(side,x+.049*sign,u,-1,-.022)
            points.append([p,vec(p,AZ,-.213)])
        skin(carriage,"k",points,False,side*sign<0)
        skin(carriage,"k",[[vec(v,AX,-sign*side*.015) for v in line] for line in points],False,side*sign>0)
        for k in (1,6,11):
            p=vec(points[k][0],AZ,-.058)
            cylinder(carriage,"T",vec(p,AX,-.028),vec(p,AX,.028),.023,12)
    pivot=vec(anchor,AY,.213)
    tip=vec(pivot,AZ,-.043)
    cylinder(carriage,"G",anchor,tip,.036,14,.047)
    cylinder(carriage,"T",vec(tip,AX,-.129),vec(tip,AX,.129),.037,20)
    for s in (-1,1):
        stud=vec(tip,AX,s*.088)
        foot=vec(stud,(.0,.181,.087),1.)
        cylinder(carriage,"k",stud,foot,.025,10)
        mount=vec(foot,AZ,.138)
        moulding(carriage,"G",foot,mount,.061,.078,.013,AY)
    for f in (.43,.73):
        u=lerp(slot_start(x),1.,f)
        b=wing_xyz(side,x,u,-1,-.018)
        v=vec(b,AZ,-.25)
        if f<.6:
            cylinder(carriage,"T",b,v,.044,12)


def flap_carriages(root):
    for side in (1,-1):
        for i in (0,1):
            fixed=sheet()
            carriage=sheet()
            for x in fairing_tracks()[3*i:3*i+3]:
                track_body(fixed,carriage,side,x,i)
            finish(root,"flap_fairings",fixed)
            mount,axis,stroke=fowler_motion(side,i,0)
            obj=next(o for o in scene.objects if o.get("part")=="fowler_primary"
                     and abs(o.location.x-mount[0])<.003)
            finish(obj,"track_shoes",carriage,ZERO,mount)


# Assembly: tips_and_badges

def tip_radius(y):
    return spline([(23.897,.007),(23.913,.046),(23.968,.081),(24.093,.116),(24.26,.145),
                   (24.564,.171),(24.771,.177),(25.104,.167),(25.538,.135),(25.988,.091),
                   (26.314,.054),(26.6,.048),(26.886,.043),(26.941,.027),(26.973,.002)],y)[0]


def flare_body(side,y,t,h=.0):
    r=tip_radius(y)+h
    return side*(24.818+r*sin(t)),y,4.438-.0137*(y-23.897)+r*cos(t)


def tip_lights(root):
    for side in (1,-1):
        g=sheet()
        bands=[(23.897,4,"P"),(23.94,7,"F"),(24.141,9,"F"),(24.398,6,"W"),
               (24.639,5,"W"),(24.769,7,"P"),(25.003,2,"N")]
        for i in range(11):
            bands.append((25.078+i*.082,3,"n" if i%2==0 else "N"))
        bands.extend([(25.98,4,"D"),(26.124,7,"F"),(26.541,6,"D"),(26.863,3,"M"),
                      (26.927,4,"w"),(26.973,0,"w")])
        rows=[]
        ids=[]
        for i,(y,n,k) in enumerate(bands[:-1]):
            for v in interval(y,bands[i+1][0],n)[:-1]:
                rows.append([flare_body(side,v,t) for t in circle(48)])
                ids.extend([k]*48)
        rows.append([flare_body(side,26.973,t) for t in circle(48)])
        skin(g,"W",rows,True,side<0,True)
        g[2][:-2]=ids
        for y in (24.654,24.747,26.825):
            p=(24.818*side,y,4.438-.0137*(y-23.897))
            ring(g,"T",p,AY,tip_radius(y),.004,48,6)
        # Side-looking optics, underwing flash unit, striped probe and bonding strip.
        rads=[(.098,"T",.002),(.082,"n",.004),(.058,"V",.007),(.0,"V",.009)]
        lights=[]
        for margin,k,h in rads:
            ringpts=[]
            for t in circle(57):
                u=.5+.483*sin(t)
                y=24.025+.562*u+margin*.56*sin(t)
                a=pi*.49+(.51+margin)*cos(t)*(.65+.41*u)
                ringpts.append(flare_body(side,y,a,h))
            lights.append(ringpts)
        for i,(m,col,h) in enumerate(rads[:-1]):
            skin(g,col,lights[i:i+2],True,side<0)
        for v in fracs(11):
            row=[]
            for t in circle(52):
                u=.5+.483*sin(t)*(1.-.98*v)
                y=24.025+.562*u
                a=pi*.49+.51*cos(t)*(.65+.41*u)*(1.-.98*v)
                row.append(flare_body(side,y,a,.009+.002*v))
            if v>0.:
                skin(g,"V",[last,row],True,side<0)
            last=row
        for y in (24.385,24.439):
            p=flare_body(side,y,1.586,.01)
            bead(g,"r" if side==1 else "g",p,(.009,.022,.041),16,8)
        p=(24.668*side,24.921,4.256)
        cylinder(g,"N",vec(p,AZ,.134),p,.044,20,.051,.007)
        bead(g,"w",p,(.042,.049,.041),16,10)
        for y in (25.241,25.914):
            p=(24.728*side,y,4.435)
            tube(g,"L",[vec(p,AZ,.071),vec(p,AX,-.124*side),vec(p,AZ,-.057)],.009,7)
        finish(root,"striped_navigation_tip",g)

def insignia_position(side,x,z,face,h):
    # Align the long arms with the structural sweep, independently of the slats.
    y=24.001+.414*(x-22.054)-z
    sec=root_airfoil(x)
    u=(y-sec[0])/(sec[1]-sec[0])
    return span_xyz(side,x,sec,u,face,h)


def wing_film(g,side,face,color,outline,h):
    area=sum(outline[i][0]*p[1]-p[0]*outline[i][1] for i,p in enumerate(outline[1:]+outline[:1]))
    x0=sum(v[0] for v in outline)/len(outline)
    y0=sum(v[1] for v in outline)/len(outline)
    uv=[]
    for j,p in enumerate(outline):
        b=outline[(j+1)%len(outline)]
        uv.extend([(lerp(p[0],b[0],u),lerp(p[1],b[1],u)) for u in fracs(5)[:-1]])
    rows=[]
    for a in interval(0.,.968,5):
        rows.append([insignia_position(side,lerp(x,x0,a),lerp(y,y0,a),face,h) for x,y in uv])
    skin(g,color,rows,True,area*side*face>0)
    centre_patch(g,color,rows[-1],area*side*face>0)


def wing_markings(root):
    g=sheet()
    for side in (1,-1):
        for face in (-1,1):
            for x in (-1,1):
                for a,b,c,d,k,h in [(1.389,.631,.311,.189,"y",.007),(1.343,.644,.345,.147,"f",.01)]:
                    pts=[(22.054+x*u,v) for u,v in [(a,d),(b,d),(c,-.05),(c,-d),(a,-d)]]
                    wing_film(g,side,face,k,pts,h)
                pts=[(.021,.109),(.076,.109),(.087,.034),(.117,.013),(.099,-.015),(.051,.012)]
                wing_film(g,side,face,"y",[(22.054+a*x,b) for a,b in pts],.017)
            for r,col,h in [(.618,"y",.008),(.506,"f",.013)]:
                wing_film(g,side,face,col,flag_star(22.054,0.,r),h)
            wing_film(g,side,face,"y",[(21.948,-.06),(22.155,-.06),(22.155,-.099),(21.948,-.099)],.017)
        # Two walkway boundaries and the lower spar seam stay on the fixed portion.
        for u,col,h,face,r in [(.205,"J",.006,1,.008),(.233,"D",.003,1,.006),
                 (.502,"D",.003,-1,.006),(.317,"D",.002,-1,.005)]:
            pts=[wing_xyz(side,x,u,face,h) for x in interval(2.924,24.299,111)]
            tube(g,col,pts,r,6)
        for j in range(22):
            x=3.152+j*.934
            for u0,u1,face in [(.239,.483,1),(.326,.491,-1)]:
                pts=[wing_xyz(side,x,u,face,.002) for u in interval(u0,u1,15)]
                tube(g,"D",pts,.004,5)
        for x in (5.832,8.89,11.952,14.942,17.838,20.764):
            p=wing_xyz(side,x,.367,1,.001)
            bead(g,"T",p,(.091,.141,.016),18,8)
            bead(g,"P",vec(p,AZ,.006),(.076,.128,.014),18,8)
            cylinder(g,"D",p,vec(p,AZ,.021),.022,10)
    finish(root,"wing_stencils",g)


def tips_and_badges(root):
    tip_lights(root)
    wing_markings(root)


# Assembly: intake_station

def engine_shells(root):
    for i,(x,y,z) in enumerate(engine_stations()):
        for side in (1,-1):
            base=attach(root,"d30_pod",None,(side*x,y,z))
            base.rotation_euler.x=engine_attitude()
            base["station"]=("port " if side>0 else "starboard ")+str(i+1)
    skinning=sheet()
    profile=[
        (1.859,.736,"K"),(1.681,.736,"G"),(1.538,.736,"K"),(1.237,.736,"G"),
        (1.084,.736,"D"),(.912,.734,"G"),(.793,.731,"T"),(.527,.718,"l"),
        (.383,.714,"l"),(.195,.723,"l"),(.107,.745,"L"),(.044,.769,"n"),
        (.012,.79,"n"),(.0,.813,"n"),(.006,.842,"n"),(.028,.865,"n"),
        (.064,.879,"n"),(.12,.89,"n"),(.134,.892,"B")]
    profile+=[(y,r,"B") for y,r in cowl_profile()[1:]]
    profile+=[(4.985,.825,"T"),(4.989,.807,"S"),(4.916,.797,"G"),(1.924,.765,"G"),
              (1.859,.736,"G")]
    annular(skinning,profile,112,3)
    for y,t,w,r in [(1.063,"T",.738,.006),(1.218,"K",.738,.007),
                    (.685,"L",.727,.006),(.336,"n",.715,.004)]:
        ring(skinning,t,(.0,y,.0),AY,w,r,88,6)
    pod_copies("slender_nacelle",skinning)

def fan_unit(root):
    inlet=sheet()
    # Gold-coloured stationary inlet cone and close-set inlet guide vanes.
    annular(inlet,[(.749,.004,"K"),(.748,.032,"K"),(.708,.033,"T"),(.697,.041,"s"),
                   (.704,.072,"s"),(.731,.113,"s"),(.763,.149,"s"),(.817,.19,"s"),
                   (.88,.217,"s"),(.944,.229,"s"),(1.005,.24,"s"),(1.036,.245,"G"),
                   (1.047,.244,"T"),(1.06,.241,"D"),(1.198,.243,"G"),(1.221,.244,"K"),
                   (1.221,.004,"K")],76,3)
    cylinder(inlet,"K",(.0,.737,.0),(.0,.765,.0),.026,36)
    for y,r in [(.974,.237),(1.036,.244),(1.199,.244)]:
        ring(inlet,"T",(.0,y,.0),AY,r,.004,54,6)
    cascade(inlet,.239,.738,1.064,.126,.016,-.03,.039,26,"G",.007,9,11,"T")
    for t in circle(13):
        p=axial(1.031,.244,t)
        bead(inlet,"L",p,(.005,.005,.005),8,5)
    pod_copies("inlet_stator",inlet)
    rotor=sheet()
    annular(rotor,[(1.24,.004,"G"),(1.24,.219,"T"),(1.248,.236,"L"),(1.277,.249,"T"),
                   (1.454,.266,"T"),(1.483,.267,"G"),(1.487,.004,"K")],76,2)
    cascade(rotor,.238,.7275,1.266,.17,-.083,.042,-.189,32,"T",.009,15,16,"i")
    for t in circle(32):
        p=axial(1.271,.245,t)
        q=vec(p,AY,-.017)
        cylinder(rotor,"L",p,q,.008,8)
    pod_copies("fan",rotor,175.)
    backing=sheet()
    annular(backing,[(1.503,.005,"K"),(1.503,.259,"T"),(1.517,.268,"G"),
                     (1.711,.293,"K"),(1.717,.726,"K"),(1.779,.734,"G")],66,2)
    cascade(backing,.264,.737,1.523,.111,.036,.008,.108,33,"G",.005,6,8,"T")
    pod_copies("outlet_stator",backing)


def intake_station(root):
    engine_shells(root)
    fan_unit(root)


# Assembly: exhaust_panels

def clamshell(g,which):
    # Scalloped tracks and hinge covers, above and below the heat-stained can.
    dims=[
        (4.928,.184,.829,.872),(5.017,.178,.812,.877),
        (5.339,.164,.759,.857),(5.844,.151,.688,.819),
        (6.105,.147,.654,.798),(6.181,.141,.641,.787),
        (6.275,.122,.637,.758),(6.437,.074,.641,.697),(6.482,.031,.642,.667)]
    rows=[]
    for y in interval(4.928,6.482,42):
        w,lo,hi=spline(dims,y)
        q=roundrect(w*2.,hi-lo,.031,5)
        rows.append([(x*which,y,which*(z+(hi+lo)*.5)) for x,z in reversed(q)])
    skin(g,"q",rows,True,False,True)
    for y in (5.07,6.186):
        w,lo,hi=spline(dims,y)
        a=[(x,y,which*(z+(hi+lo)*.5)) for x,z in roundrect(2.*w+.006,hi-lo+.006,.029)]
        tube(g,"G",a,.008,6,True)
    for sx in (1,-1):
        path=[]
        for y in interval(5.091,6.452,26):
            w,lo,hi=spline(dims,y)
            path.append((sx*w,y,which*lerp(lo,hi,.375)))
        tube(g,"T",path,.006,6)
        for y in (5.147,6.16,6.245):
            w,lo,hi=spline(dims,y)
            p=(sx*w,y,which*lerp(lo,hi,.537))
            cylinder(g,"G",vec(p,AX,-sx*.027),vec(p,AX,sx*.009),.026,13,.024,.004)


def exhaust_reverser(root):
    g=sheet()
    guide=[(4.826,.819,"S"),(4.989,.808,"T"),(5.03,.81,"q"),(5.091,.805,"E"),
           (5.334,.771,"q"),(5.834,.699,"q"),(6.115,.647,"q"),(6.262,.617,"E"),
           (6.354,.6,"E"),(6.38,.586,"S"),(6.381,.573,"G"),(6.336,.565,"G"),
           (6.149,.584,"K"),(5.434,.666,"G"),(4.726,.706,"K"),(4.424,.672,"G"),
           (4.255,.644,"K"),(4.211,.627,"K"),(4.209,.125,"S"),(4.391,.119,"S"),
           (4.632,.063,"G"),(4.735,.012,"G")]
    annular(g,guide,88,2)
    table=[(y,r) for y,r,c in guide[:10]]
    for i,y in enumerate(interval(5.106,6.292,11)):
        r=spline(table,y)[0]
        ring(g,"E" if i%3 else "S",(.0,y,.0),AY,r,.0025,74,6)
    for a in (pi*.5,pi*1.5):
        line=[]
        for y in interval(5.031,6.34,27):
            line.append(axial(y,spline(table,y)[0]+.001,a))
        tube(g,"E",line,.003,6)
    for i,p in enumerate(g[0]):
        x,y,z=p
        if y>5.94:
            g[0][i]=(x,y+ease((y-5.94)/.44)*(.056-.253*z*z/(x*x+z*z)),z)
    for sign in (-1,1):
        clamshell(g,sign)
    cascade(g,.122,.631,4.219,.137,.029,.021,.082,44,"G",.009,5,8,"S")
    ring(g,"S",(.0,4.534,.0),AY,.671,.009,68,6)
    pod_copies("ribbed_exhaust",g)

def powerplant_access(root):
    g=sheet()
    for y in (.144,.789,2.294,4.515,4.942):
        ring(g,"D",(.0,y,.0),AY,spline(cowl_profile(),y)[0]+.001,.0042,94,6)
    for t in (0.,.505,2.885,pi,3.391,2.*pi-.505):
        line=[cowl_point(y,t,.001) for y in interval(.814,4.926,33)]
        tube(g,"D",line,.0035,6)
    for side in (-1,1):
        for y,t in [(.761,1.248),(.761,2.19),(1.772,.558),(2.204,.77),(4.371,.692),
                     (2.262,2.844),(1.211,2.872),(3.224,2.899),(4.194,2.869)]:
            cowl_stops(g,y,side*t,.107,.042)
        for z in (.68,1.115,2.631):
            a=side*z
            for y in interval(.195,4.432,23):
                p=cowl_point(y,a,.001)
                q=cowl_point(y,a,.006)
                cylinder(g,"D",p,q,.0032,7)
        # Paired latches on the forward fan-cowl door.
        cowl_zone(g,"D",1.647,1.812,side*.912,side*1.187,.003)
        for u in (1.671,1.761):
            cowl_zone(g,"T",u,u+.031,side*.962,side*1.137,.005)
            cowl_zone(g,"n",u+.01,u+.023,side*1.014,side*1.105,.008)
            for a in (.956,1.141):
                p=cowl_point(u+.016,side*a,.014)
                bead(g,"G",p,(.008,.008,.008),8,4)
        cowl_zone(g,"I",3.566,4.06,side*2.169,side*2.311)
        cowl_zone(g,"B",3.739,4.036,side*2.186,side*2.295,.009)
        cowl_zone(g,"K",3.587,3.713,side*2.197,side*2.287,.009)
        cowl_zone(g,"D",1.83,1.991,side*2.183,side*2.261)
        for t in (2.871,3.012):
            for y in interval(1.066,4.707,10):
                cowl_zone(g,"T",y-.034,y+.034,side*t,side*(t+.024))
    pod_copies("removable_cowl_panels",g)


def exhaust_panels(root):
    exhaust_reverser(root)
    powerplant_access(root)


# Assembly: engine_suspension

def pylon_form(j,x,y,z):
    a,b=wing_xyz(1,x,.0,0)[1:],wing_xyz(1,x,.214,-1)[1:]
    lead=a[0]-y
    crown=b[1]-z+.201
    return [
        (.574,.018,.906,.948),(.831,.072,.883,.979),
        (1.147,.119,.861,1.079),(1.868,.155,.799,lerp(1.,crown,.374)),
        (2.613,.173,.751,lerp(1.,crown,.55)),(3.483,.172,.721,lerp(1.,crown,.708)),
        (lead-.139,.153,.739,crown-.177),(lead+.078,.143,.739,crown+.061),
        (lead+.348,.148,.793,crown+.173),
        (5.194,.153,.898,crown+.095),(5.911,.21,.944,crown),
        (6.427,.165,1.099,crown-.007),(6.894,.101,lerp(1.133,crown,.41),crown-.013),
        (7.241,.037,crown-.239,crown-.021),(7.334,.012,crown-.068,crown-.034)
    ]


def pylon_shell(g,at,j):
    x,y,z=at
    table=pylon_form(j,abs(x),y,z)
    rows=[]
    for v in interval(.574,7.334,97):
        w,lo,hi=spline(table,v)
        row=[(x+p,y+v,z+.5*(lo+hi)+q) for p,q in reversed(roundrect(2.*w,hi-lo,min(.078,w*.81),7))]
        rows.append(row)
    skin(g,"W",rows,True,False,True)
    for side in (-1,1):
        for a,b,col,m,h in [(2.952,4.035,"T",.052,.115),(3.004,3.986,"e",.061,.089)]:
            rows=[]
            for v in interval(a,b,25):
                w,lo,hi=spline(table,v)
                dx=.004 if col=="T" else .008
                rows.append([(x+side*(w+dx),y+v,z+hi-m-k) for k in (.0,h)])
            skin(g,col,rows,False,side<0)
        for v in (1.565,2.805,3.926):
            w,lo,hi=spline(table,v)
            a=(x+side*(w+.001),y+v,z+lo+.081)
            b=(x+side*(w+.001),y+v,z+hi-.083)
            cylinder(g,"D",a,b,.004,6)
        # Flush pylon vent and the tight flange beside the upper reverser.
        v=3.147
        w,lo,hi=spline(table,v)
        h=z+hi-.278
        pts=[(x+side*(w+.006),y+v+s,h+t) for s,t in
                  [(-.064,-.044),(.203,.006),(-.064,.063)]]
        patch(g,"K",pts,side<0)
        tube(g,"B",rounded_loop(pts,.042,6),.008,7,True)
        a=(x+side*.12,y+4.583,z+1.105)
        b=(x+side*.156,y+5.358,z+.957)
        moulding(g,"G",a,b,.091,.139,.014)
        for v in (5.266,5.535):
            p=(x+side*.174,y+v,z+1.065)
            cylinder(g,"L",vec(p,AX,-side*.041),vec(p,AX,side*.017),.042,12,.039,.004)


def engine_suspension(root):
    for j,(x,y,z) in enumerate(engine_stations()):
        for sign in (-1,1):
            g=sheet()
            pylon_shell(g,(x*sign,y,z),j)
            finish(root,"engine_pylon",g)


# Assembly: fin_and_rudder

def vertical_plane(root):
    g=sheet()
    rows=[]
    for z in schedule([(6.498,10),(7.14,12),(7.99,37),(13.54,12),
                       (14.67,12),(14.89,11),(14.944,0)]):
        sec=tail_fin_sec(z)
        end=yaw_edge(sec,z,-.067+.035*ease((z-7.33)/4.26))
        rows.append(yaw_loop(z,0.,end,58))
    skin(g,"F",rows,True,True,True)
    # The saddle widens into a strake and rolls off at the ramp crown.
    rows=[]
    for y in schedule([(29.484,13),(33.491,22),(37.6,8),(38.113,0)]):
        width,height,mid=spline([(29.484,.244,6.441,6.319),(30.184,.391,6.547,6.401),
                (31.985,.553,6.994,6.698),(33.431,.622,7.297,6.828),
                (34.993,.607,7.472,6.959),(37.717,.498,7.437,6.891),
                (37.961,.412,7.263,6.824),(38.113,.318,6.889,6.411)],y)
        row=[(width*sin(t),y,mid+(height-mid)*cos(t)) for t in circle(54)]
        rows.append(row)
    skin(g,"W",rows,True,False,True)
    # Base and cap seals leave a small mechanical slot for each leaf.
    for zs in [(6.398,7.034),(13.265,14.258)]:
        panels=[]
        for z in interval(zs[0],zs[1],13):
            start=yaw_edge(tail_fin_sec(z),z,-.468)
            panels.append(yaw_loop(z,start,1.,31))
        skin(g,"F",panels,True,True,True)
    finish(root,"swept_fin",g)

def rudder_panels(root):
    at=(0.,yaw_station(7.12),7.12)
    axis=(0.,.798,1.)
    for i,ab in enumerate([(7.129,10.19),(10.239,13.157)]):
        g=sheet()
        rows=[]
        for z in interval(ab[0],ab[1],34):
            sec=tail_fin_sec(z)
            u0=yaw_edge(sec,z,.069)
            rows.append(yaw_loop(z,u0,1.,42))
        skin(g,"P",rows,True,True,True)
        for side in (-1,1):
            for offset,width,height,col in [(1.069,.048,.003,"D"),(1.069,.023,.006,"j")]:
                rows=[[fin_mark(side,yaw_station(z)+offset+u,z,height) for u in (-width*.5,width*.5)]
                      for z in interval(ab[0]+.013,ab[1]-.013,18)]
                skin(g,col,rows,False,side<0)
            for t in (.115,.63,.819):
                z=lerp(ab[0],ab[1],t)
                y=yaw_station(z)+1.352
                shapes=[[fin_mark(side,y+v,z+u,.004) for v in (-.012,.012)] for u in (-.023,.023)]
                skin(g,"j",shapes,False,side<0)
        for v in (.026,.249,.71,.955):
            h=lerp(ab[0],ab[1],v)
            p=(0.,yaw_station(h)+.062,h)
            cylinder(g,"D",vec(p,norm(axis),-.056),vec(p,norm(axis),.056),.066,20,chamfer=.012)
        o=finish(root,"upper_rudder" if i else "lower_rudder",g,at,at)
        animate(o,"rudder",axis,18.)


def fin_and_rudder(root):
    vertical_plane(root)
    rudder_panels(root)


# Assembly: tailplane_group

def tail_crown(root):
    g=sheet()
    rows=[]
    for y in schedule([(38.781,18),(39.253,32),(41.341,21),(44.471,27),(46.685,0)]):
        w,z0,z1=spline([(38.781,.028,13.844,13.967),(39.051,.223,13.535,14.491),
                   (39.312,.316,13.404,14.741),(39.529,.406,13.331,14.859),
                   (39.946,.48,13.262,14.931),(40.507,.5,13.264,14.947),
                   (41.671,.474,13.282,14.904),(43.578,.427,13.308,14.72),
                   (44.627,.364,13.31,14.507),(45.759,.268,13.407,14.31),
                   (46.29,.201,13.592,14.244),(46.56,.123,13.83,14.156),
                   (46.677,.049,14.015,14.082),(46.685,.005,14.05,14.06)],y)
        rows.append([(w*sin(t),y,(z0+z1)*.5+.5*(z1-z0)*cos(t)) for t in circle(64)])
    skin(g,"F",rows,True,False,True)
    bead(g,"a",(0.,40.408,14.947),(.04,.061,.053),24,12)
    bead(g,"I",(0.,43.47,14.731),(.019,.05,.032),18,10)
    bead(g,"w",(0.,46.664,14.054),(.04,.027,.046),18,10)
    for side in (-1,1):
        # Swept fairing enclosing the horizontal tail adjustment mechanism.
        rows=[]
        for y in interval(39.351,42.511,30):
            width,z0,z1=spline([(39.351,.424,13.813,14.051),(39.534,.63,13.623,14.183),
                    (39.949,.712,13.37,14.536),(40.482,.736,13.224,14.679),
                    (42.141,.665,13.401,14.361),(42.413,.615,13.642,14.191),
                    (42.511,.489,13.807,14.055)],y)
            rows.append([(side*(.251+(width-.251)*sin(t)),y,
                          .5*(z0+z1)+.5*(z1-z0)*cos(t)) for t in circle(48)])
        skin(g,"W",rows,True,side<0,True)
        for y,z in [(39.387,13.43),(39.22,14.038),(39.253,14.172)]:
            a=fin_mark(side,y,z,-.041)
            b=fin_mark(side,y,z,.06)
            cylinder(g,"f",a,b,.017,12)
    finish(root,"tailplane_fillet",g)

def tail_planes(root):
    for side in (-1,1):
        g=sheet()
        rows=[]
        for x in interval(.361,8.409,72):
            rows.append(wing_loop(side,x,horizontal_sec(x),0.,pitch_u(x,-.021),43))
        skin(g,"F",rows,True,side<0,True)
        rows=[]
        for x in schedule([(8.157,7),(8.437,12),(8.531,0)]):
            f=ease((x-8.406)/.125)
            y0,p0,z0,z1,d,bow=horizontal_sec(x)
            end=lerp(pitch_y(x)-.029,47.,min(1.,max(.0,(x-8.403)/.071)))
            sec=(y0+.482*f,end-.345*f,z0,z1,.162*(1.-.968*f),bow)
            rows.append(wing_loop(side,x,sec,0.,1.,43))
        skin(g,"B",rows,True,side<0,True)
        for x in [2.431,4.423,6.384,7.764]:
            sec=horizontal_sec(x)
            tube(g,"D",wing_loop(side,x,sec,0.,pitch_u(x,-.046),38),.004,6)
        finish(root,"stabilizer",g)
        g=sheet()
        rows=[]
        for x in interval(.682,8.386,56):
            sec=horizontal_sec(x)
            sec=(sec[0],lerp(44.431,47.,x/8.386),sec[2],sec[3],sec[4],sec[5])
            rows.append(wing_loop(side,x,sec,(pitch_y(x)+.049-sec[0])/(sec[1]-sec[0]),1.,29))
        skin(g,"P",rows,True,side<0,True)
        for x in [1.842,3.851,5.98,7.441]:
            c=pitch_xz(x)
            p=(c[0]*side,c[1]+.047,c[2])
            cylinder(g,"D",vec(p,AX,-.06),vec(p,AX,.06),.026,16,chamfer=.006)
        x,y,z=pitch_xz(.682)
        p=(side*x,y,z)
        q=pitch_xz(8.386)
        axis=Vector((side*q[0],q[1],q[2]))-Vector(p)
        o=finish(root,"elevator",g,p,p)
        animate(o,"elevator",axis,side*15.)


def tailplane_group(root):
    tail_crown(root)
    tail_planes(root)


# Assembly: identification

def formation_strips(root):
    g=sheet()
    for side in (-1,1):
        for n in range(9):
            u,v,w,col,depth=0.,1.,.109,"B",.003
            if n>0:
                u,v,w,col,depth=(n-1)/8.+.007,n/8.-.007,.059,"p",.006
            rows=[]
            for f in interval(u,v,2 if n else 18):
                z=lerp(9.937,11.365,f)
                y=yaw_station(z)-.261
                rows.append([fin_mark(side,y+d,z-.798*d,depth) for d in (-w,w)])
            skin(g,col,rows,False,side<0)
        for z in (7.561,8.414,9.678,11.864,12.116,12.956):
            y0=yaw_station(z)-.426
            rows=[[fin_mark(side,yaw_station(zt)+d,zt,.006) for d in (-.453,-.389)]
                  for zt in (z-.023,z+.023)]
            skin(g,"D",rows,False,side<0)
            for d in (-.052,.052):
                y=y0+d
                cylinder(g,"I",fin_mark(side,y,z,-.003),fin_mark(side,y,z,.01),.013,10)
        for z,y in [(8.308,35.371),(11.799,38.061),(11.79,41.04),(8.882,38.961)]:
            a=fin_mark(side,y,z,-.006)
            b=fin_mark(side,y,z,.015)
            cylinder(g,"B",a,b,.062,18)
            cylinder(g,"j",b,vec(b,AX,side*.011),.023,16)
        # The small platform under the canton, visible on both flanks.
        p=fin_mark(side,38.677,11.051,.009)
        moulding(g,"D",vec(p,AY,-.205),vec(p,AY,.19),.161,.046,.009)
        for i in range(6):
            bead(g,"w",vec(vec(p,AX,.077*side),AY,-.164+i*.058),(.008,.01,.009),8,5)
    finish(root,"formation_strip",g)

def flag_foil(g,side):
    w=2.429
    y=38.392
    z=12.704
    h=w/30.
    rows=[[fin_mark(side,u,v,.006) for u in interval(y,y+w,24)] for v in interval(z-20*h,z,16)]
    skin(g,"f",rows,False,side<0)
    for a,b,r in [(5.,5.,3.),(10.,2.,1.),(12.,4.,1.),(12.,7.,1.),(10.,9.,1.)]:
        ang=atan2(5.-a,b-5.) if a>5. else 0.
        cy,cz=y+h*a,z-h*b
        points=flag_star(cy,cz,h*r,ang)
        p=fin_mark(side,cy,cz,.009)
        for i in range(10):
            u=fin_mark(side,points[i][0],points[i][1],.009)
            v=fin_mark(side,points[i-1][0],points[i-1][1],.009)
            patch(g,"y",[p,u,v],side<0)


def tail_code(g,side):
    for d,w,depth,col in [(.027,.167,.0048,"B"),(0.,.121,.008,"Y")]:
        for a in (-.961,-.526,-.091,.947):
            y=37.575+side*(a+d)
            rows=[[fin_mark(side,y+u,z,depth) for u in (-w*.5,w*.5)]
                   for z in interval(8.514-d,9.641+d,11)]
            skin(g,col,rows,False,side<0)
        for x0,x1,z0,z1 in [(.207,.629,9.523,9.641),(.207,.332,9.058,9.523),
                              (.207,.629,8.941,9.058),(.504,.629,8.638,8.941),
                              (.208,.629,8.514,8.638),(.208,.331,8.638,8.893)]:
            rows=[[fin_mark(side,37.575+side*u,z,depth) for u in interval(x0,x1+d,4)]
                  for z in interval(z0-d,z1+d,5)]
            skin(g,col,rows)


def fin_identity(root):
    g=sheet()
    for side in (-1,1):
        flag_foil(g,side)
        tail_code(g,side)
    finish(root,"flag_11151",g)


def identification(root):
    formation_strips(root)
    fin_identity(root)


# Assembly: sponson_group

def pod_outer(g,side,y0,y1,spacing):
    rows=[]
    for y in schedule(spacing):
        sec=pod_stations(y)
        rows.append([pod_at(side,y,sec,t) for t in circle(120)])
    skin(g,"F",rows,True,side<0)
    patch(g,"W",rows[0] if y0==10.588 else rows[-1],(y0==10.588)==(side>0))


def sponsons(root):
    for side in (-1,1):
        g=sheet()
        pod_outer(g,side,10.588,17.277,[(10.588,8),(10.694,12),(11.191,9),(11.937,16),
                                          (14.162,27),(17.277,0)])
        pod_outer(g,side,22.428,27.464,[(22.428,9),(23.236,17),(25.086,16),(26.916,12),
                                          (27.415,5),(27.464,0)])
        outside=[]
        liner=[]
        for y in interval(17.277,22.428,47):
            sec=pod_stations(y)
            a,b=bogie_edges(y)
            outside.append([pod_at(side,y,sec,t) for t in interval(b-2.*pi,a,82)])
            liner.append(well_station(side,y))
        skin(g,"F",outside,False,side<0)
        skin(g,"o",liner,False,side>0,False,False)
        for y,reverse in [(17.277,side<0),(22.428,side>0)]:
            a,b=bogie_edges(y)
            cavity=well_station(side,y)
            floored=[pod_point(side,y,t) for t in interval(a,b,43)]
            patch(g,"D",cavity+floored[1:-1],reverse)
            tube(g,"o",floored,.023,10)
        finish(root,"gear_sponson",g)

def pod_hatch(g,side,y0,y1):
    for h,col in [(0.,"P"),(-.035,"k")]:
        rows=[[bogie_door_point(side,y,u,h) for u in fracs(19)] for y in interval(y0,y1,13)]
        skin(g,col,rows,False,side*h<0 if h else side<0)
        if not h:
            for j in (-1,0):
                add=[bogie_door_point(side,rows[j][0][1],u,-.035) for u in fracs(19)]
                skin(g,"o",[rows[j],add],False,(j==0)==(side>0))
            for edge in (0,1):
                stripe=[[bogie_door_point(side,y,edge,d) for d in (0.,-.035)]
                        for y in interval(y0,y1,13)]
                skin(g,"D",stripe,False,(edge==0)==(side>0))
        for y in (y0+.082,y1-.082):
            if h:
                pts=[bogie_door_point(side,y,u,-.047) for u in interval(.021,.976,10)]
                tube(g,"L",pts,.021,8)
                a=bogie_door_point(side,y,.571,-.072)
                b=vec(bogie_door_point(side,y,0.),AX,-.096*side)
                b=vec(b,AZ,.177)
                cylinder(g,"H",a,b,.019,12)
                cylinder(g,"T",b,blend(b,a,.544),.03,12)
                cylinder(g,"L",vec(b,AY,-.045),vec(b,AY,.045),.037,12)
                c=bogie_door_point(side,y,.0,-.006)
                cylinder(g,"k",vec(c,AY,-.052),vec(c,AY,.052),.035,12)
                cylinder(g,"D",b,c,.028,10)
            else:
                for u in (.092,.388,.712,.928):
                    bead(g,"I",bogie_door_point(side,y,u,.002),(.011,.011,.011),8,5)


def bogie_hatches(root):
    for side in (-1,1):
        g=sheet()
        for a,b in [(17.312,19.011),(19.054,20.657),(20.707,22.394)]:
            pod_hatch(g,side,a,b)
        finish(root,"bogie_shields",g)


def sponson_group(root):
    sponsons(root)
    bogie_hatches(root)


# Assembly: fairing_fittings

def pod_badge(g,side,col,y,z,w,d,height):
    rows=[[pod_face(side,a,b,height) for a in interval(y-w*.5,y+w*.5,5)]
          for b in interval(z-d*.5,z+d*.5,5)]
    skin(g,col,rows,False,side<0)


def pod_lamp(g,side):
    # A transparent-looking aperture with a warm reflector and pale shield.
    y,z=10.962,1.742
    for width,height,shim,col in [(.227,.128,.008,"D"),(.203,.105,.013,"M"),(.189,.092,.023,"c")]:
        outline=roundrect(width*2.,height*2.,height*.95,9)
        rows=[]
        for u in interval(.003,1.,9):
            rows.append([pod_face(side,y+x*u,z+d*u,shim) for x,d in outline])
        skin(g,col,rows,True,side>0)
    p=pod_face(side,y-.093,z,.023)
    v=(side*.533,-.847,-.03)
    ring(g,"H",p,v,.088,.012,28,8)
    bead(g,"w",p,(.079,.083,.081),28,14)
    for i in range(3):
        h=1.695+.046*i
        pod_hardware(g,side,"j",[(11.05,h),(11.154,h)],.006)


def pod_hardware_panels(g,side):
    for y in (10.925,11.683,14.598,16.393,17.35,19.025,20.67,22.424,24.498,27.121):
        if 17.28<y<22.428:
            end=bogie_edges(y)[0]-.024
        else:
            end=pi*.988
        pts=[pod_point(side,y,t,.002) for t in interval(.407,end,46)]
        tube(g,"D",pts,.004,6)
    for y0,y1,cap in [(15.069,17.214,1.57),(22.579,25.271,1.657)]:
        ys=interval(y0,y1,21)
        for i in (0,1):
            pod_hardware(g,side,("D","I")[i],[(v,cap+.018*i) for v in ys],.008)
    for y,z in [(12.691,1.541),(14.39,1.316),(14.536,1.328),(17.05,1.299),
                (22.73,1.355),(22.92,1.353),(23.766,1.313),(24.162,1.292)]:
        p=pod_face(side,y,z)
        axis=(side,-.02,-.369)
        cylinder(g,"D",vec(p,axis,-.019),vec(p,axis,.009),.047,16)
        cylinder(g,"j",vec(p,axis,.006),vec(p,axis,.017),.032,14)
        pod_badge(g,side,"p",y,z+.112,.051,.021,.006)
    for y,z in [(17.163,1.643),(22.646,1.621),(23.977,1.482),(24.961,1.547)]:
        pod_badge(g,side,"P",y,z,.155,.106,.006)
        for x in (-.043,.043):
            pod_badge(g,side,"D",y+x,z,.015,.074,.012)
    # The exhaust on the starboard fairing and the paired aft scoops are
    # intentionally asymmetric. Each has a raised rim and a recessed grille.
    if side<0:
        y,z=15.976,1.742
        pod_badge(g,side,"D",y,z,.561,.53,.009)
        pod_badge(g,side,"L",y,z,.496,.478,.013)
        p=pod_face(side,y,z,.004)
        axis=(side,-.056,.122)
        lathe(g,"T",p,axis,[(.0,.188),(.023,.218),(.048,.21),
                            (.059,.192),(.044,.176),(.018,.173)],38,True)
        p=vec(p,axis,.021)
        cylinder(g,"K",p,vec(p,axis,.009),.172,36)
        ring(g,"T",vec(p,axis,.009),axis,.124,.005,32,5)
    else:
        points=[(11.348,1.98),(11.56,2.06),(11.577,1.987)]
        patch(g,"o",[pod_face(side,y,z,.01) for y,z in points],True)
    a,b=24.369,2.014
    face=[]
    for z in interval(b-.056,b+.056,6):
        face.append([pod_face(side,y,z,.021) for y in interval(a-.137,a+.137,9)])
    skin(g,"o",face,False,side<0)
    tube(g,"T",face[0],.017,8)
    tube(g,"I",face[-1],.009,8)
    pod_lamp(g,side)


def fairing_fittings(root):
    g=sheet()
    for side in (-1,1):
        pod_hardware_panels(g,side)
    finish(root,"sponson_lights_and_ports",g)


# Assembly: wheels

def wheelsets(root):
    main=tires_and_rim(.63,.475)
    front=tires_and_rim(.494,.435,True)
    w,n=None,None
    for side in (1,-1):
        for y in main_tyres():
            for sign in (1,-1):
                x=side*(3.054+.366*sign)
                w=on_axle(root,"main_wheel",main,w,(x,y,.63*.961),side*sign)
        n=on_axle(root,"nose_wheel",front,n,(side*.347,4.087,.494*.961),side)

def wheel_brakes(root):
    template=None
    b=sheet()
    profile=[(-.129,.122),(-.123,.164),(-.098,.164),(-.093,.199),(-.086,.203),
             (-.051,.203),(-.042,.194),(-.031,.141),(-.031,.073)]
    lathe(b,"G",ZERO,AX,profile,36,True)
    for i in range(5):
        x=-.088+i*.009
        ring(b,"S" if i%2 else "T",(x,0.,0.),AX,.203,.003,36,5)
    for a in circle(8):
        point=(-.096,.158*cos(a),.158*sin(a))
        cylinder(b,"T",point,vec(point,AX,.06),.041,14,chamfer=.005)
        cylinder(b,"L",vec(point,AX,.059),vec(point,AX,.068),.023,8)
    for side in (-1,1):
        for y in main_tyres():
            for sign in (-1,1):
                p=(side*(3.054+sign*.235),y,.63*.961)
                template=on_axle(root,"brake_pack",b,template,p,side*sign)


def wheels(root):
    wheelsets(root)
    wheel_brakes(root)


# Assembly: running_gear

def wheel_leg(g,side,y):
    x=side*3.054
    z=.63*.961
    a=(x,y,z)
    cylinder(g,"k",vec(a,AX,-.248),vec(a,AX,.248),.089,28,chamfer=.012)
    cylinder(g,"T",vec(a,AX,-.097),vec(a,AX,.097),.112,28,chamfer=.009)
    cylinder(g,"k",a,(x,y,.817),.091,22,.071,.012)
    cylinder(g,"H",(x,y,.748),(x,y,1.268),.064,36)
    lathe(g,"k",a,AZ,[(.458,.079),(.469,.098),(.536,.101),(.541,.091),(.884,.091),
                           (1.098,.136),(1.155,.148),(1.393,.148),(1.444,.111)],28,True)
    for t in (.498,.651,.867,1.194):
        ring(g,"L",vec(a,AZ,t),AZ,.106 if t<1. else .15,.012,24,6)
    tr=(x,y,1.933)
    cylinder(g,"k",vec(tr,AY,-.297),vec(tr,AY,.297),.131,24,chamfer=.019)
    for d in (-1,1):
        p=vec(tr,AY,d*.208)
        cylinder(g,"X",vec(p,AY,-.047),vec(p,AY,.047),.171,20)
        cylinder(g,"Z",p,vec(p,AZ,.317),.092,18)
        # Paired brake looms clear the inflated sidewalls and enter the jack.
        bx=x+d*.092
        tube(g,"G",[(bx,y-.139,.716),(bx,y-.159,.829),(bx,y-.146,.958),
                    (bx,y-.117,1.269),(bx,y-.168,1.536),(bx,y-.177,1.845)],.012,8)
        tube(g,"S",[(bx,y-.107,.762),(bx,y-.113,.862),(bx,y-.127,.951),
                    (bx,y-.093,1.303),(bx,y-.141,1.71)],.008,6)
        for t in (.97,1.257):
            cylinder(g,"L",(x,y-.079,t),(bx,y-.117,t),.014,8)
    pts=[(x,y+.053,.765),(x,y+.284,1.002),(x,y+.074,1.232)]
    for p in pts:
        cylinder(g,"k",vec(p,AX,-.089),vec(p,AX,.089),.049,14)
        for d in (-1,1):
            cylinder(g,"H",vec(p,AX,d*.089),vec(p,AX,d*.097),.028,8)
    for i in (0,1):
        for d in (-1,1):
            q=vec(pts[i],AX,d*.052)
            p=vec(pts[i+1],AX,d*.052)
            moulding(g,"L",q,p,.037,.072,.011)
    # Triangulated drag attachment to the forward and rear bay frames.
    for v in (-1,1):
        p=(x,y,1.332)
        q=(x-.193*side,y+.687*v,1.94)
        r=(x-.277*side,y+.769*v,2.231)
        cylinder(g,"k",p,q,.057,18,.05)
        cylinder(g,"T",q,r,.061,18)
        cylinder(g,"L",vec(q,AX,-.098),vec(q,AX,.098),.071,14,chamfer=.009)
        p0=(x-side*.092,y,1.29)
        p1=(x-side*.755,y+v*.36,1.716)
        cylinder(g,"k",p0,p1,.063,16,.055)
        cylinder(g,"X",p1,(x-side*.977,y+v*.36,1.695),.075,16)


def tandem_legs(root):
    for side in (-1,1):
        g=sheet()
        for y in main_tyres():
            wheel_leg(g,side,y)
        finish(root,"tandem_struts",g)

def bay_frames(root):
    for side in (-1,1):
        g=sheet()
        for j,y in enumerate((17.296,19.01,20.708,22.408)):
            pts=well_station(side,y)
            for i in range(6):
                p,q=pts[i:i+2]
                cylinder(g,"k",p,q,.042,12)
                if 1<=i<=4:
                    for d in (-1,1):
                        cylinder(g,"D",vec(p,AY,d*.039),vec(q,AY,d*.039),.015,8)
            if j<3:
                # Short inboard shield carries a row of pressed stiffening ribs.
                y0=y+.058
                p=well_station(side,y0)[0]
                y1=(19.01,20.708,22.408)[j]-.058
                q=well_station(side,y1)[0]
                a=vec(vec(p,AX,-side*.168),AZ,-.041)
                b=vec(vec(q,AX,-side*.168),AZ,-.041)
                moulding(g,"W",a,b,.385,.036,.012,(-side*.223,0.,1.))
                for d in (.041,.313,.612,.96):
                    center=blend(a,b,d)
                    hinge=vec(center,AX,-side*.149)
                    bar=vec(vec(center,AX,.18*side),AZ,.077)
                    cylinder(g,"D",vec(hinge,AZ,-.021),bar,.019,10)
                    if d in (.041,.96):
                        cylinder(g,"L",hinge,vec(bar,AZ,.338),.023,12)
        for i in [2,5]:
            pair=[well_station(side,y)[i] for y in interval(17.283,22.419,9)]
            tube(g,"T",pair,.044,10)
            for y in main_tyres():
                p=well_station(side,y)[i]
                cylinder(g,"k",vec(p,AY,-.058),vec(p,AY,.058),.058,16)
        finish(root,"bay_frames",g)


def running_gear(root):
    tandem_legs(root)
    bay_frames(root)


# Assembly: forward_strut

def nose_well(root):
    g=sheet()
    x0,x1=-.773,.773
    f,b=3.384,4.834
    for y in (f,b):
        edge=[kun_rail(y,x) for x in interval(x0,x1,60)]
        top=[(v[0],v[1],2.253) for v in edge]
        skin(g,"D",[edge,top],False,y==f)
        for x in (-.57,-.29,0.,.29,.57):
            sill=kun_rail(y,x)[2]
            p=(x,y,sill+.038)
            q=(x,y,2.225)
            moulding(g,"k",p,q,.046,.041,.01,AY)
    for x in (x0,x1):
        edge=[kun_rail(y,x) for y in interval(f,b,40)]
        top=[(x,q[1],2.253) for q in edge]
        skin(g,"o",[edge,top],False,x>0.)
        for y in (3.426,3.874,4.39,4.793):
            z=kun_rail(y,x)[2]
            p=(x,y,z)
            moulding(g,"k",p,(x,y,2.239),.068,.116,.014,AX)
            cylinder(g,"L",(x,y,2.121),(x*.668,y,2.23),.039,10)
    patch(g,"D",[(x0,f,2.253),(x0,b,2.253),(x1,b,2.253),(x1,f,2.253)])
    for y in (3.673,3.909,4.308,4.699):
        moulding(g,"X",(x0,y,2.232),(x1,y,2.232),.072,.091,.015)
    for v in (.548,-.629):
        tube(g,"T",[(v,3.387,1.911),(v,3.459,2.143),(v,3.592,2.193),
                    (v,4.557,2.193),(v,4.77,2.039),(v,4.816,1.734)],.018,10)
    finish(root,"nose_bay",g)

def steering_locks(g,x,y,z):
    for s in (-1,1):
        eye=(x+s*.07,y-.044,z+.154)
        elbow=(x+s*.07,y-.237,z+.358)
        top=(x+s*.073,y-.091,z+.593)
        for p,q in [(eye,elbow),(elbow,top)]:
            moulding(g,"L",p,q,.034,.065,.009)
        for p in (eye,elbow,top):
            cylinder(g,"k",vec(p,AX,-.025),vec(p,AX,.025),.043,16,chamfer=.006)
            cylinder(g,"T",p,vec(p,AX,.033*s),.019,8)
        hose=[(s*.092,y+.002,z+.045),(s*.093,y+.097,z+.161),(s*.098,y+.184,z+.431),
              (s*.101,y+.194,z+.628),(s*.104,y+.125,z+.719),(s*.09,y+.086,z+.836),
              (s*.167,y+.031,z+1.126)]
        tube(g,"G",hose,.012,8)
        p=(x+s*.063,y-.019,1.473)
        q=(x+s*.387,y+.584,1.958)
        cylinder(g,"k",p,q,.051,20,chamfer=.006)
        cylinder(g,"L",vec(q,AX,-.088),vec(q,AX,.088),.082,14)
        cylinder(g,"X",q,vec(q,AY,.249),.059,14)
        p=(x+s*.104,y+.029,1.197)
        q=(x+s*.526,y-.427,1.728)
        cylinder(g,"H",p,q,.026,16)
        cylinder(g,"k",q,blend(p,q,.486),.045,18)
        cylinder(g,"L",q,vec(q,AX,.248*s),.043,16)
    for h,d in [(1.328,.116),(1.566,.125)]:
        ring(g,"D",(x,y,h),AZ,d,.009,24,6)


def forward_oleo(root):
    g=sheet()
    x,y,z=0.,4.087,.494*.961
    cylinder(g,"T",(-.268,y,z),(.268,y,z),.069,24)
    for s in (-1,1):
        p=(s*.092,y,z)
        cylinder(g,"k",p,vec(p,AX,s*.114),.108,24,chamfer=.015)
        ring(g,"T",vec(p,AX,s*.04),AX,.106,.006,22,6)
    lathe(g,"k",(x,y,z),AZ,[(-.073,.057),(-.041,.089),(.072,.089),
                  (.128,.071),(.148,.074),(.183,.072)],24,True)
    cylinder(g,"H",(x,y,z+.156),(x,y,1.011),.056,27)
    lathe(g,"k",(x,y,z),AZ,[(.371,.079),(.394,.102),(.425,.104),(.437,.092),(.911,.092),
                  (.917,.115),(.988,.115),(1.311,.156),(1.498,.183),(1.559,.152)],29,True)
    for h in (.913,1.06,1.116,1.284):
        ring(g,"L",(x,y,h),AZ,.094,.007,24,6)
    p=(x,y,1.971)
    cylinder(g,"k",vec(p,AX,-.449),vec(p,AX,.449),.115,22)
    for d in (-1,1):
        q=vec(p,AX,d*.372)
        cylinder(g,"T",vec(q,AX,-.084),vec(q,AX,.084),.154,22,chamfer=.012)
        cylinder(g,"k",q,vec(q,AZ,.304),.096,18)
    steering_locks(g,x,y,z)
    finish(root,"nose_strut",g)


def forward_strut(root):
    nose_well(root)
    forward_oleo(root)


# Assembly: nose_shields

def nose_panel(side,y,u,h=0.):
    z=kun_rail(y,.775)[2]
    return side*(.791+.362*u-.032*u*u+.4*h),y,z-.141-.137*u-.041*u*u+h


def nose_shields(root):
    g=sheet()
    for side in (-1,1):
        for h,col in [(0.,"k"),(-.027,"F")]:
            rows=[[nose_panel(side,y,u,h) for u in fracs(12)] for y in interval(3.413,4.761,18)]
            skin(g,col,rows,False,(side<0)==(h==0.))
        for i in (0,1):
            y=3.413 if not i else 4.761
            rows=[[nose_panel(side,y,u,h) for u in fracs(12)] for h in (0.,-.027)]
            skin(g,"L",rows,False,(side>0)==(i==0))
            rows=[[nose_panel(side,y,i,h) for h in (0.,-.027)] for y in interval(3.413,4.761,18)]
            skin(g,"k",rows,False,(side>0)==(i==0))
        for u in (.058,.925):
            tube(g,"k",[nose_panel(side,y,u,.017) for y in interval(3.436,4.743,12)],.022,8)
        for y in (3.458,3.718,4.154,4.683):
            tube(g,"L",[nose_panel(side,y,u,.011) for u in interval(.019,.982,7)],.023,8)
            if y in (3.458,4.683):
                a=nose_panel(side,y,.063)
                b=(.735*side,y,kun_rail(y,.759)[2]+.091)
                cylinder(g,"k",a,b,.037,12)
                cylinder(g,"L",vec(a,AY,-.055),vec(a,AY,.055),.043,12)
                q=nose_panel(side,y,.63)
                cylinder(g,"H",q,b,.018,14)
                cylinder(g,"T",b,blend(b,q,.449),.026,14)
        a=nose_panel(side,4.464,.763)
        b=(side*.316,4.517,1.756)
        cylinder(g,"H",a,b,.014,13)
        cylinder(g,"k",b,blend(b,a,.695),.024,15)
        cylinder(g,"L",b,(side*.316,4.826,1.796),.037,14)
        seam=[kun_rail(y,.755*side,.003) for y in interval(2.016,3.379,19)]
        tube(g,"D",seam,.006,8)
        tube(g,"D",[kun_rail(2.016,x*side,.003) for x in interval(.0,.757,14)],.007,8)
    finish(root,"nose_hatches",g)


# Assembly: antenna_deck

def ram_scoop(g,side):
    # The ramp is cut into the fuselage loft and narrows upstream.
    for a,b,col in [(0.,.37,"I"),(.37,.46,"j"),(.46,.503,"o"),(.503,.619,"I"),(.619,.956,"N"),
                    (.956,.976,"T")]:
        rows=[]
        for f in interval(a,b,18):
            y=10.721+.791*f
            angles=[cowl_duct_curve(f,p)*side for p in interval(-.943,.943,18)]
            rows.append([kun_point(y,t,cowl_duct_depth(y,t)+.006) for t in angles])
        skin(g,col,rows,False,side<0)
    for q in (-1.,1.):
        pts=[]
        for f in fracs(30):
            y=10.721+.791*f
            t=side*cowl_duct_curve(f,q)
            pts.append(kun_point(y,t,.003))
        tube(g,"D",pts,.008,7)
    for y in (11.009,11.343):
        f=(y-10.721)/.791
        angles=[side*cowl_duct_curve(f,p) for p in interval(-.875,.875,11)]
        pts=[kun_point(y,t,cowl_duct_depth(y,t)+.018) for t in angles]
        tube(g,"T",pts,.012,9)
    for width,y,col in [(.238,11.049,"D"),(.137,11.139,"o")]:
        polygon=[(y-width*.5,5.824),(y+width*.5,5.862),(y+width*.5,5.751)]
        foil_region(g,col,side,polygon,.008 if col=="D" else .013,3)


def inspection_lights(g,side):
    y,z=9.435,5.237
    for scale,col,d in [(1.18,"D",.007),(1.04,"I",.011),(.897,"T",.017),(.719,"n",.021)]:
        shape=[(y+.178*scale*cos(t),z-.049*scale*cos(t)+.074*scale*sin(t)) for t in circle(38)]
        foil_region(g,col,side,shape,d,4)
    for i in (-1,1):
        p=kun_side(side,y+.078*i,z-.024*i,.021)
        bead(g,"w" if i<0 else "n",p,(.041,.05,.032),16,9)
    p=kun_side(side,11.697,3.211,.0)
    axis=norm((side,-.113,-.153))
    lathe(g,"D",p,axis,[(-.015,.126),(.0,.128),(.019,.115),(.024,.096),
                          (.018,.086),(.006,.086)],31,True)
    cylinder(g,"K",p,vec(p,axis,.016),.085,25)
    ring(g,"G",vec(p,axis,.016),axis,.068,.007,26,6)
    p=kun_side(side,9.662,2.396,.056)
    bead(g,"w",p,(.031,.043,.04),19,9)


def upper_scoops(root):
    g=sheet()
    for side in (1,-1):
        ram_scoop(g,side)
        inspection_lights(g,side)
    finish(root,"upper_intake_ducts",g)

def dorsal_mast(g,y,span,swept):
    p=kun_point(y,0.,-.016)
    x,y,z=p
    bead(g,"I",p,(.106,.192,.052),32,14)
    rings=[]
    for u,a,b,d in [(0.,-.145,.157,.078),(.091,-.111,.12,.054),
              (.144,-.093,.108,.049),(.944,-.076,.1,.037),(.988,-.072,.097,.023),
              (1.,-.069,.094,.022)]:
        dy=-span*u*(.17 if swept else .127)
        rings.append([(x+.5*d*sin(t),y+.5*(a+b)+.5*(b-a)*cos(t)+dy,z+u*span) for t in circle(23)])
    skin(g,"P",rings,True,True,True)
    if not swept:
        p=(x,y-.044,z+span-.011)
        bead(g,"I",p,(.067,.195,.014),26,8)
    else:
        p=(x,y-.044,z+span-.026)
        moulding(g,"I",vec(p,AY,-.081),vec(p,AY,.092),.017,.034,.005)


def access_collar(g,col,y,w,h,d):
    p=kun_point(y,0.,-.012)
    bead(g,"D",p,(w,h,.028),29,9)
    bead(g,col,vec(p,AZ,.016),(w*.92,h*.919,d),29,11)


def aerials(root):
    g=sheet()
    for y,sz in ((7.206,.368),(28.348,.373),(30.371,.352)):
        dorsal_mast(g,y,sz,y>30.)
    for y,s,d in [(4.908,.069,.039),(6.094,.165,.024),(6.621,.101,.035),
                  (7.826,.161,.032),(26.29,.094,.025),(27.459,.139,.039),(29.243,.116,.026)]:
        access_collar(g,"I",y,s*.82,s,d)
    p=kun_point(4.339,0.,-.013)
    q=vec(p,(0.,-.265,1.),.098)
    cylinder(g,"T",p,q,.036,16,.026,.005)
    cylinder(g,"L",q,vec(q,AZ,.014),.023,16)
    # A low dorsal blister is just visible behind the wing.
    bead(g,"W",kun_point(24.19,0.,-.051),(.362,.921,.189),41,19)
    p=kun_point(9.47,pi,.014)
    cylinder(g,"D",vec(p,AZ,.062),vec(p,AZ,-.027),.139,28,.111,.009)
    ring(g,"M",vec(p,AZ,-.022),AZ,.104,.009,31,6)
    bead(g,"r",vec(p,AZ,-.059),(.086,.088,.059),28,12)
    for y,d in [(8.924,.265),(11.007,.103),(13.72,.077),(16.288,.069)]:
        p=kun_point(y,pi,-.005)
        q=vec(p,(0.,.241,-1.),d)
        bead(g,"B",p,(.071,.161,.034),24,8)
        moulding(g,"B",p,q,.028,.148,.008,AY)
    finish(root,"aerials_and_beacons",g)


def antenna_deck(root):
    upper_scoops(root)
    aerials(root)


# Assembly: service_panels

def pressure_probes(g,side):
    # Small air-data vanes, static ports and drains on either side of
    # the radome. Lengths and cant are fitted to the low frontal photographs.
    for y,t,s in [(3.134,99.,.132),(2.91,114.,.093),(3.186,124.,.071),
                 (3.213,129.,.068),(1.811,140.,.059)]:
        a=radians(t)*side
        p=kun_point(y,a,.004)
        n=norm((sin(a),-.316,cos(a)))
        cylinder(g,"B",vec(p,n,-.012),vec(p,n,.016),.05 if s>.08 else .034,18)
        q=vec(p,n,s)
        q=vec(q,AY,-.069)
        cylinder(g,"n",p,q,.016,13,.012,.002)
        cylinder(g,"T",q,vec(q,AY,-s*.58),.012,13,.008)
    a=kun_polar(2.813,side*113.,.002)
    cylinder(g,"L",a,vec(a,(side,-.477,-.116),.046),.031,18,.022,.004)
    for y,z in [(3.323,1.984),(3.304,2.178),(4.072,2.389),(5.589,1.826)]:
        uv=[(y+w,z+h) for w,h in roundrect(.164,.086,.022)]
        foil_region(g,"B",side,uv,.006,2)
        flank_bar(g,side,"D",y-.066,z-.01,y+.059,z+.006,.009)
    for y in (1.728,2.382,3.115):
        p=kun_rail(y,.745*side)
        q=vec(p,(side*.27,-.08,-1.),.026)
        cylinder(g,"I",p,q,.032,14,.023)
        cylinder(g,"D",q,vec(q,AZ,-.013),.017,10)


def static_ports(root):
    g=sheet()
    for side in (-1,1):
        pressure_probes(g,side)
    for y in (1.694,2.044,3.286):
        p=kun_point(y,pi,.011)
        cylinder(g,"I",vec(p,AZ,.015),vec(p,AZ,-.024),.026,14)
    finish(root,"pressure_probes",g)

def barrel_line(g,side,rows,shade="D",width=.003):
    pts=[]
    for a,b in zip(rows,rows[1:]):
        n=max(1,int((abs(a[0]-b[0])+abs(a[1]-b[1])*.057)*7.))
        for u in fracs(n)[:-1]:
            pts.append(kun_polar(lerp(a[0],b[0],u),side*lerp(a[1],b[1],u),.0023))
    pts.append(kun_polar(rows[-1][0],side*rows[-1][1],.0023))
    tube(g,shade,pts,width,6)


def rivet_and_frame(g,side):
    for path in [
        [(3.981,34.),(3.904,46.),(3.876,63.),(3.86,78.),(3.86,90.),(3.979,116.),(4.07,146.)],
        [(4.061,57.),(7.711,62.),(10.416,61.)],
        [(4.31,48.),(7.811,50.),(9.671,50.)],
        [(8.294,.0),(8.294,32.),(8.296,59.),(8.297,69.)],
        [(11.622,.0),(11.622,33.),(11.622,75.)],
        [(14.317,66.),(17.803,66.),(21.436,68.),(23.816,63.7)],
        [(24.725,51.),(26.819,53.),(30.263,58.),(33.643,63.),(36.788,77.)],
        [(25.753,.0),(25.753,22.),(25.753,73.),(25.753,109.)],
        # End the frame under the reflector, clear of the painted bar.
        [(28.971,.0),(28.971,14.),(28.976,64.),(28.976,86.)],
        [(33.563,24.),(33.565,63.),(33.566,104.),(33.569,123.)],
        [(37.631,31.),(37.631,68.),(37.631,102.),(37.631,118.)],
        [(41.973,.0),(41.973,37.),(41.973,61.),(41.973,115.),(41.973,180.)]
    ]:
        barrel_line(g,side,path,width=.0035)
    for y,lo,hi in [(4.231,74.,121.),(8.319,83.,107.),(12.111,58.,97.),
                    (19.489,54.,96.),(22.302,57.,94.),(26.64,74.,115.),
                    (32.613,26.,114.),(37.734,63.,95.)]:
        pts=[kun_polar(y,q*side,.002) for q in interval(lo,hi,32)]
        tube(g,"W",pts,.004,6)
        for v in interval(lo,hi,int((hi-lo)/2.)):
            p=kun_polar(y+.039,v*side,.0021)
            bead(g,"I",p,(.005,.007,.007),6,4)
    for j,(y,z) in enumerate([(26.366,3.861),(32.885,4.094),(34.604,4.94),
                             (37.348,5.741),(12.058,4.214),(19.648,3.39)]):
        uv=roundrect(.216,.077,.03,4)
        foil_region(g,"P",side,[(y+dy,z+dz) for dy,dz in uv],.008,2)
        flank_bar(g,side,"B",y-.049,z-.015,y+.052,z+.016,.012)
        for d in (.079,-.079):
            bead(g,"D",kun_side(side,y+d,z,.012),(.012,.009,.009),7,4)


def skin_panels(root):
    g=sheet()
    for side in (-1,1):
        rivet_and_frame(g,side)
    finish(root,"body_joints",g)


def service_panels(root):
    static_ports(root)
    skin_panels(root)

# Assembly: flap_noses


def nose_profile(side,x,i,t):
    # Fair the visible leading edge into a rounded return. A tuck-in
    # section clears the deeper, more steeply dropping inboard root.
    root_weight=ease((7.3-x)/4.38)
    u=.5-.5*cos(t)
    length=.892 if i else 1.043-.106*root_weight
    y=lerp(.017,-length,u)
    h=.041+.014*root_weight
    z=-.047+.078*root_weight*u+.012*sin(pi*u)
    z+=h*sin(t)*(.91+.28*u)
    p=wing_xyz(side,x,slot_start(x),0)
    return vec(vec(p,AY,y),AZ,z)


def flap_noses(root):
    # A short shroud follows each of the four primary flap panels.
    # The secondary rotation models the change of incidence at the
    # slot. The dimensions inside the wing are illustrative.
    for side in (-1,1):
        for i,(x0,x1) in enumerate(fowler_bounds()):
            a=fowler_motion(side,i,0)[0]
            mount=next(o for o in scene.objects if o.get("part")=="fowler_primary"
                       and abs(o.location.x-a[0])<.003)
            start=Vector(nose_hinge(side,x0))
            end=Vector(nose_hinge(side,x1))
            g=sheet()
            rows=[]
            for x in interval(x0+.053,x1-.052,80):
                rows.append([nose_profile(side,x,i,t) for t in circle(52)])
            skin(g,"W",rows,True,side<0,True)
            nose_knuckles(g,side,x0,x1,True)
            part=finish(mount,"flap_shroud",g,start-Vector(a),start)
            animate(part,"flap",end-start,side*32.)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # The 11151 scheme is flatter at the radome and warmer on the gear.
    # Give the ramp a coarse finish, with cleaner metal on the cargo rollers.
    apply_finishes(root, [
        layer("F", "satin", .141, .639, .369, pitch=3.65),
        layer("A", "satin", .062, .721, .254, pitch=2.004),
        layer("W P", "satin", .169, .596, .354, pitch=2.84),
        layer("B", "paint", .178, .514, .315, coat=(.225,.237)),
        layer("y f Y", "paint", .064, .476, .282, coat=(.253,.226)),
        layer("o G", "satin", .244, .713, .336),
        layer("K D I", "trim", .088, .7),
        layer("b", "satin", .14, .929, .593, pitch=.67),
        layer("X c h Z", "paint", .101, .638, .35, coat=(.161,.289)),
        layer("k", "paint", .162, .501, .339, coat=(.257,.204)),
        layer("V", "glass", .417, .093, coat=(.682,.056)),
        layer("C", "glass", .394, .125, coat=(.597,.071)),
        layer("j w a", "glass", .389, .117, coat=(.596,.072)),
        layer("p", "chrome", .86, .169),
        layer("T", "alloy", .798, .48, .413),
        layer("L u", "alloy", .857, .42, .435, pitch=.982),
        layer("n l", "alloy", .899, .354, .415, pitch=.792),
        layer("M i", "alloy", .926, .329, .377, pitch=.527),
        layer("s", "paint", .263, .395, .301, coat=(.348,.172)),
        layer("S E", "temper", .779, .542, .536, pitch=1.128),
        layer("q e", "temper", .732, .634, .628, pitch=.94),
        layer("H", "chrome", .977, .117),
        layer("R", "rubber", .015, .846, .643, colour="27292b"),
        layer("Q", "rubber", .016, .88, .812, colour="383939"),
    ])
