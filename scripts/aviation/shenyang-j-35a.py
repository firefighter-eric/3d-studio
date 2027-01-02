"""Shenyang J-35A. Original airshow exterior study, PLAAF 64062.

The visual controls follow the nose-to-tail axis in metres. Positive X
is port. Modelled at rest, crewless and without external stores. The
shape, colour and stance were fitted to public photography. The moving
panels, translucent canopy and visible recesses are for display only.
No production CAD, external geometry, images or lettering assets used.
"""

L = 17.3
X = (1, 0, 0)
Y = (0, 1, 0)
Z = (0, 0, 1)
PI = math.pi
TAU = 2 * PI

# Assembly helpers

def vec(p):
    return mathutils.Vector(p)


def clamp(a, low=0., high=1.):
    return min(max(a, low), high)


def lerp(a, b, f):
    return a + (b - a) * f


def line(a, b, n):
    return [lerp(a, b, i / n) for i in range(n + 1)]


def ease(a, b, x):
    t = clamp((x - a) / (b - a))
    return t * t * (3 - 2 * t)


def tangent(a, b):
    if a * b <= 0:
        return 0.
    return 2 * a * b / (a + b)


def spline(rows, s):
    # Shape-preserving cubic for an arbitrary number of station ordinates.
    if s <= rows[0][0]:
        return rows[0][1:]
    if s >= rows[-1][0]:
        return rows[-1][1:]
    i = 0
    while s > rows[i + 1][0]:
        i += 1
    a, b = rows[i], rows[i + 1]
    prev, after = rows[max(0, i - 1)], rows[min(len(rows) - 1, i + 2)]
    h = b[0] - a[0]
    t = (s - a[0]) / h
    f = t * t * (3 - 2 * t)
    values = []
    for j in range(1, len(a)):
        m = (b[j] - a[j]) / h
        m1 = tangent((a[j] - prev[j]) / (a[0] - prev[0]), m) if prev != a else m
        m2 = tangent((after[j] - b[j]) / (after[0] - b[0]), m) if b != after else m
        values.append(lerp(a[j], b[j], f) + h * t * (1 - t) * ((1 - t) * m1 - t * m2))
    return values


def bez(a, b, c, d, u):
    v = 1 - u
    return tuple(x * v**3 + 3 * y * v * v * u + 3 * z * v * u * u + w * u**3
                 for x, y, z, w in zip(a, b, c, d))


def curved(points, n):
    return [bez(*points, i/n) for i in range(n + 1)]


def world_origin(parent):
    org = vec((0., L / 2, 0.))
    p = parent
    while p.parent is not None:
        org += p.location
        p = p.parent
    return org


def put(parent, name, data, at):
    obj = bpy.data.objects.new(name, data)
    workshop["scene"].collection.objects.link(obj)
    obj.parent = parent
    obj["part"] = name
    obj.location = vec(at) - world_origin(parent)
    return obj


def joint(parent, key, pivot, motion, axis, travel_degrees, shift=None):
    obj = put(parent, key, None, pivot)
    obj.empty_display_size = .12
    obj["motion"] = motion
    obj["axis"] = list(vec(axis).normalized())
    obj["degrees"] = float(travel_degrees)
    if shift is not None:
        obj["travel"] = list(shift)
    return obj


def batch(parent, name, at=None):
    return dict(parent=parent, name=name, at=world_origin(parent) if at is None else vec(at),
                pts=[], faces=[], indices=[], slots={}, smooth=[])


def mesh(s, key, points, faces, smooth=True, reverse=False):
    count = len(faces)
    first = len(s["pts"])
    s["pts"].extend(points)
    if reverse:
        s["faces"].extend(tuple(first + i for i in reversed(f)) for f in faces)
    else:
        s["faces"].extend(tuple(first + i for i in f) for f in faces)
    slots = s["slots"]
    if isinstance(key, str):
        s["indices"].extend([slots.setdefault(key, len(slots))] * count)
    else:
        if len(key) != count:
            raise ValueError(s["name"] + " material count")
        s["indices"].extend(slots.setdefault(k, len(slots)) for k in key)
    s["smooth"].extend([smooth] * count if isinstance(smooth, bool) else smooth)


def flush(s, colour=None, crease=48, domain="POINT"):
    name = s["name"]
    p, q, r = s["at"]
    verts = [(x - p, y - q, z - r) for x, y, z in s["pts"]]
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], s["faces"])
    for key in s["slots"]:
        data.materials.append(materials[key])
    data.polygons.foreach_set("material_index", s["indices"])
    data.polygons.foreach_set("use_smooth", s["smooth"])
    if colour is not None:
        layer = data.color_attributes.new(name="Pigment", type="FLOAT_COLOR", domain=domain)
        layer.data.foreach_set("color", colour)
        data.color_attributes.active_color = layer
    data.update()
    if crease:
        data.set_sharp_from_angle(angle=math.radians(crease))
    return put(s["parent"], name, data, s["at"])


def grid(s, key, rows, closed=False, caps=False, reverse=False, smooth=True):
    # Positive column direction crossed into the positive row direction.
    n = len(rows[0])
    w = n if closed else n - 1
    faces = []
    for i in range(len(rows) - 1):
        a = i * n
        faces.extend((a + j, a + (j + 1) % n, a + n + (j + 1) % n, a + n + j)
                     for j in range(w))
    normals = [smooth] * len(faces)
    if not isinstance(key,str) and len(key)==len(rows)-1 and w>1:
        key=[k for k in key for j in range(w)]
    if caps:
        faces.extend((tuple(reversed(range(n))), tuple(range((len(rows) - 1) * n, len(rows) * n))))
        normals.extend([False, False])
        if not isinstance(key, str):
            key = key + [key[0], key[-1]]
    mesh(s, key, [p for row in rows for p in row], faces, normals, reverse)


def basis(axis, hint=Z):
    n = vec(axis).normalized()
    v = vec(hint)
    if abs(n.dot(v)) > .999:
        v = n.orthogonal()
    u = (v - n * n.dot(v)).normalized()
    return u, n.cross(u), n


def revolve(s, key, center, axis, profile, n=44, caps=True, hint=Z, smooth=True):
    u, v, d = basis(axis, hint)
    c = vec(center)
    radial = [u * math.cos(i*TAU/n) + v * math.sin(i*TAU/n) for i in range(n)]
    rows = [[c + d * y + a * r for a in radial] for y, r in profile]
    if not isinstance(key, str):
        key = [k for k in key for i in range(n)]
    grid(s, key, rows, True, caps, False, smooth)


def rod(s, key, a, b, r, n=24, bevel=0., smooth=True):
    d = vec(b) - vec(a)
    h = d.length
    f = min(bevel, h * .42, r * .75)
    profile = [(0, r - f), (f, r), (h - f, r), (h, r - f)] if f else [(0, r), (h, r)]
    revolve(s, key, a, d, profile, n, True, Z, smooth)


def conduit(s, key, points, radius, n=10, caps=True, loop=False):
    # A transported section prevents kinks on the curved harnesses.
    chain = [vec(p) for p in points]
    directions = [chain[i+1] - chain[i] for i in range(len(chain)-1)]
    if loop:
        directions.append(chain[0]-chain[-1])
    dirs = [d.normalized() for d in directions]
    tangents = []
    for i, p in enumerate(chain):
        if i == 0 and not loop:
            tangents.append(dirs[0])
        elif i == len(chain) - 1 and not loop:
            tangents.append(dirs[-1])
        else:
            tangents.append((dirs[i-1] + dirs[i]).normalized())
    u = basis(tangents[0])[0]
    ring = [(math.cos(i*TAU/n), math.sin(i*TAU/n)) for i in range(n)]
    rows = []
    previous=tangents[0]
    for i, (p, d) in enumerate(zip(chain, tangents)):
        # Shortest rotation, keeping the round section through elbow bends.
        b=previous.cross(d)
        u=(u+b.cross(u)+b.cross(b.cross(u))/max(.00001,1+previous.dot(d))).normalized()
        previous=d
        v = d.cross(u)
        r = radius[i] if isinstance(radius, (tuple, list)) else radius
        rows.append([p + u * (x * r) + v * (y * r) for x, y in ring])
    if loop:
        rows.append(rows[0])
    grid(s, key, rows, True, caps and not loop)


def bead(s, key, center, r, n=24, steps=15, axis=Z):
    u, v, d = basis(axis, X)
    rx, ry, rz = r if isinstance(r, tuple) else (r, r, r)
    e = vec(center)
    ring = [u*(rx*math.cos(a*TAU/n)) + v*(ry*math.sin(a*TAU/n)) for a in range(n)]
    rows = []
    for j in range(steps+1):
        a = lerp(-1.535, 1.535, j/steps)
        rows.append([e + d*(rz*math.sin(a)) + p*math.cos(a) for p in ring])
    grid(s, key, rows, True, True)


def block(s, key, center, size, radius=.002, up=Z, right=X, steps=3):
    # Rounded edge extrusions for hardware and recessed consoles.
    u, v, n = basis(up, right)
    x, y, z = (w/2 for w in size)
    c = vec(center)
    b = min(radius, .96*x, .96*y, .96*z)
    if b <= 0:
        rows = [[c + u*(sx*x) + v*(sy*y) + n*h for sx, sy in ((1,1),(-1,1),(-1,-1),(1,-1))]
                for h in (-z,z)]
        grid(s, key, rows, True, True, False, False)
        return
    rows = []
    for sign in (-1,1):
        for a in line(1.512 if sign < 0 else 0, 0 if sign < 0 else 1.512, steps):
            height = sign * (z - b + b*math.sin(a))
            rad = b * math.cos(a)
            row = []
            for j, (sx, sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
                corner = c + n*height + u*(sx*(x-b)) + v*(sy*(y-b))
                for phi in line(j*PI/2,(j+1)*PI/2,steps):
                    row.append(corner + u*(rad*math.cos(phi)) + v*(rad*math.sin(phi)))
            rows.append(row)
    grid(s, key, rows, True, True)


def panel(s, key, points, normal, depth, bevel=0.):
    # A narrow shoulder runs around the front face. Winding follows the normal.
    p = [vec(q) for q in points]
    n = vec(normal).normalized()
    c = sum(p, vec((0.,0.,0.))) / len(p)
    if (p[1]-p[0]).cross(c-p[0]).dot(n)<0:
        p.reverse()
    rows = [[q-n*depth for q in p]]
    if bevel:
        rows.append([q-n*min(.9*depth,bevel) for q in p])
        rows.append([q+(c-q).normalized()*bevel for q in p])
    else:
        rows.append(p)
    grid(s,key,rows,True,True,False,False)


def plate(s, key, points, reverse=False):
    mesh(s, key, points, [tuple(range(len(points)))], False, reverse)


def bright_bolt(s, center, axis, radius, key="fastener", socket="groove"):
    n = vec(axis).normalized()
    h = radius
    c = vec(center)
    revolve(s, key, c, n, [(-.28*h,h),(.2*h,h),(.38*h,.79*h)], 12)
    rod(s, socket, c + n*(.36*h), c + n*(.4*h), h*.38, 6, 0., False)


def material(key, rgb, metal=.18, rough=.48, opacity=1., glow=0., paint=False):
    # Input swatches are sRGB. Store scene-linear values in Blender.
    m = bpy.data.materials.new(MODEL + " / " + key)
    m.use_nodes = True
    bs = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    color = []
    for i in (0,2,4):
        k = int(rgb[i:i+2],16)/255
        color.append(((k+.055)/1.055)**2.4 if k>.04045 else k/12.92)
    m.diffuse_color = tuple(color) + (opacity,)
    m.metallic = metal
    m.roughness = rough
    bs.inputs["Metallic"].default_value = metal
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Base Color"].default_value = tuple(color) + (1.,)
    if opacity < 1.:
        bs.inputs["Alpha"].default_value = opacity
        m.surface_render_method = "BLENDED"
    if glow:
        bs.inputs["Emission Color"].default_value = tuple(color) + (1.,)
        bs.inputs["Emission Strength"].default_value = glow
    if paint:
        attr = m.node_tree.nodes.new("ShaderNodeVertexColor")
        attr.layer_name = "Pigment"
        m.node_tree.links.new(attr.outputs["Color"], bs.inputs["Base Color"])
    materials[key] = m


def intervals(nodes, step):
    out = [nodes[0]]
    for a,b in zip(nodes, nodes[1:]):
        out.extend(line(a,b,math.ceil((b-a)/step))[1:])
    return out


def strokes(points, radius, stride=.018):
    # Polygonal ink bands with mitered joins. Subdivide the outlines
    # before mapping them onto the double curvature of a painted surface.
    closed=points[0]==points[-1]
    pts=[vec((u,v,0.))for u,v in points]
    groups=[]
    for j,p in enumerate(pts):
        front=pts[j-1] if j else (pts[-2] if closed else p)
        back=pts[j+1] if j<len(pts)-1 else (pts[1] if closed else p)
        a=(p-front).cross(vec(Z)).normalized()
        b=(back-p).cross(vec(Z)).normalized()
        side=(a+b).normalized()
        shift=side*(radius/max(.389,side.dot(a),side.dot(b)))
        groups.append([p-shift,p+shift])
    # When two inward mitres meet on a short stroke (the head of the
    # numeral four), bevel their tips without moving the outer contour.
    for j,(a,b) in enumerate(zip(groups,groups[1:])):
        axis=pts[j+1]-pts[j]
        for i in (0,1):
            if (b[i]-a[i]).dot(axis)<0.:
                mid=(a[i]+b[i])*.5
                a[i],b[i]=mid-.12*axis,mid+.12*axis
    rows=[groups[0]]
    for a,b in zip(groups,groups[1:]):
        n=max(1,math.ceil(max((b[0]-a[0]).length,(b[1]-a[1]).length)/stride))
        for t in line(0.,1.,n)[1:]:
            rows.append([p.lerp(q,t) for p,q in zip(a,b)])
    return rows


def spindle(s,key,center,length,radius,ratio=.75,n=32,rows=20):
    x,y,z = center
    sections = []
    for u in line(.004,.997,rows):
        r = radius*math.sin(PI*u)**ratio
        sections.append([(x+r*math.sin(t),y+(u-.5)*length,z+.86*r*math.cos(t))
                         for t in line(0.,TAU,n)[:-1]])
    grid(s,key,sections,True,True)


def wheel_tyre(s, center, radius, width, grooves, n=128):
    # Sculpted shoulder, raised bead, recessed longitudinal treads, and a
    # lightly compressed footprint under the loaded wheel.
    x,y,z = center
    flank = ((.67,.485),(.765,.489),(.779,.51),(.789,.537),
             (.824,.541),(.842,.562),(.846,.577),(.887,.612),
             (.936,.671),(.958,.726),(.968,.76),(.961,.804),
             (.949,.837),(.923,.87),(.884,.902),(.84,.933),
             (.784,.955),(.717,.967),(.649,.978))
    profile = [(-a,r)for a,r in flank]
    profile.append((-.591,.985))
    for a in line(-.473,.473,grooves-1):
        r = 1.-.039*a*a
        profile.extend(((a-.046,r-.001),(a-.027,r-.004),(a-.021,r-.027),
                        (a+.021,r-.027),(a+.027,r-.004),(a+.046,r-.001)))
    profile.append((.591,.985))
    profile.extend(reversed(flank))
    rows=[]
    slot=[]
    for i,(a,r) in enumerate(profile):
        r+=(.128 if radius>.35 else .121)*ease(.777,.488,r)
        row=[]
        for j in range(n):
            t=j*TAU/n
            height=z+radius*r*math.cos(t)
            spread=1+.027*ease(radius*.31,.01,height)
            row.append((x+a*width*.5*spread,y-radius*r*math.sin(t),max(0.,height)))
        if i<len(profile)-1:
            mat="rubber"
            if abs(a)<.596 and r>.968:
                mat="contact"
            slot.extend([mat]*n)
        rows.append(row)
    grid(s,slot,rows,True)
    for side in (-1,1):
        axis=vec((side,0,0))
        c=vec(center)
        for a,r in ((.907,.682),(.965,.805),(.943,.855)):
            flare=.0031*radius
            h=width*a*.5
            revolve(s,"contact",c,axis,
                    [(h-flare*2,r*radius+flare),(h+flare,r*radius),(h-flare*2,r*radius-flare)],
                    92,False)
        # The mould marks and red index line are physical geometry.
        for j in range(2):
            t=2.981+j*1.283
            path=[]
            for f in line(.638,.891,19):
                rise=math.sqrt(max(0.,1.-((f-.757)/.285)**2))
                u=.695+.276*rise-.032*ease(.704,.617,f)
                path.append((x+side*width*u*.5,y+radius*f*math.cos(t),z+radius*f*math.sin(t)))
            conduit(s,"tyre_stamp",path,.00158,7)
        for j in range(14):
            t=.121+j*.071
            a=vec((0.,math.cos(t),math.sin(t)))
            b=axis.cross(a)
            p=c+axis*(.482*width)+a*(radius*.744)
            block(s,"contact",p,(radius*.024,radius*(.044+.008*(j%3)),radius*.009),
                  0.,axis,b)


def cast_link(s, key, a, b, axis, width, thickness, step=.007):
    d=vec(b)-vec(a)
    p=(vec(a)+vec(b))*.5
    block(s,key,p,(thickness,width,d.length),step,d,axis,2)
    for c in (vec(a),vec(b)):
        v=vec(axis).normalized()
        rod(s,key,c-v*(thickness*.527),c+v*(thickness*.527),width*.55,18,step*.6)
        rod(s,"steel",c-v*(thickness*.572),c+v*(thickness*.572),width*.26,14,step*.37)


def hose(s,key,points,r=.008):
    chain=curved(points,15)
    conduit(s,key,chain,r,10)
    for a,b in ((chain[0],chain[1]),(chain[-1],chain[-2])):
        u=(vec(b)-vec(a)).normalized()
        rod(s,"steel",vec(a)-u*.001,vec(a)+u*r*1.8,r*1.58,12,.0007)


def skin_frame(zone, sign, p):
    s,u=p
    a = skin_uv(zone,sign,(s-.0007,u))
    b = skin_uv(zone,sign,(s+.0007,u))
    c = skin_uv(zone,sign,(s,u-.0007))
    d = skin_uv(zone,sign,(s,u+.0007))
    return ((d-c).cross(b-a)*sign).normalized()


def skin_edge(s, key, zone, sign, uv, width=.005, depth=.0018, closed=False, step=.037):
    nodes=[]
    chain=list(uv)
    if closed:
        chain.append(uv[0])
    for a,b in zip(chain,chain[1:]):
        count=max(1,math.ceil((skin_uv(zone,sign,a)-skin_uv(zone,sign,b)).length/step))
        nodes.extend((lerp(a[0],b[0],i/count),lerp(a[1],b[1],i/count)) for i in range(count))
    if not closed:
        nodes.append(chain[-1])
    points=[skin_uv(zone,sign,p) for p in nodes]
    rows=[]
    bases=[]
    for i,p in enumerate(points):
        n=skin_frame(zone,sign,nodes[i])
        q=points[i-1] if i>0 or closed else p
        r=points[(i+1)%len(points)] if i<len(points)-1 or closed else p
        # Bisect the angle independently of the spacing on either side.
        tangent=(r-p).normalized()+(p-q).normalized()
        across=tangent.cross(n).normalized()*(width*.5)
        rows.append((p+depth*n-across,p+depth*n+across))
        bases.append((p-.00041*n-across,p-.00041*n+across))
    if closed:
        rows.append(rows[0])
        bases.append(bases[0])
    grid(s,key,rows)
    if zone in ("jaw","crown") and min(y for y,u in uv)<1.0:
        grid(s,key,bases,reverse=True)
    # Narrow returns tuck into the painted surface even when a grille is
    # viewed edge on. No strip is suspended above the primary skin.
    for j in (0,1):
        grid(s,key,[[a[j] for a in b] for b in (bases,rows)],reverse=j==0)
    if not closed:
        for j in (0,-1):
            grid(s,key,[bases[j],rows[j]],reverse=j!=0)


def skin_fill(s, key, zone, sign, uv, depth=.0018, levels=4):
    # Tessellate over the parametric surface instead of floating a flat decal.
    m=len(uv)
    center=(sum(p[0] for p in uv)/m,sum(p[1] for p in uv)/m)
    pts=[skin_uv(zone,sign,center)+depth*skin_frame(zone,sign,center)]
    faces=[]
    boundary=[]
    for a,b in zip(uv,uv[1:]+uv[:1]):
        count=max(1,math.ceil((skin_uv(zone,sign,a)-skin_uv(zone,sign,b)).length/.04))
        boundary.extend((lerp(a[0],b[0],j/count),lerp(a[1],b[1],j/count)) for j in range(count))
    m=len(boundary)
    swap=(boundary[0][0]-center[0])*(boundary[1][1]-center[1])
    swap-=(boundary[0][1]-center[1])*(boundary[1][0]-center[0])
    for i in range(1,levels+1):
        for j,p in enumerate(boundary):
            q=(lerp(center[0],p[0],i/levels),lerp(center[1],p[1],i/levels))
            pts.append(skin_uv(zone,sign,q)+depth*skin_frame(zone,sign,q))
            a=1+(i-1)*m+j
            b=1+(i-1)*m+(j+1)%m
            faces.append((0,a,b) if i==1 else (a-m,a,b,b-m))
    mesh(s,key,pts,faces,True,swap*sign>0.)
    base=[skin_uv(zone,sign,p)-.00055*skin_frame(zone,sign,p) for p in boundary]
    grid(s,key,[base,pts[-m:]],True,reverse=swap*sign>0.)


def flush_fastener(s, key, zone, sign, p, r):
    n=skin_frame(zone,sign,p)
    q=skin_uv(zone,sign,p)+.0017*n
    u,v,w=basis(n)
    pts=[q+r*(math.cos(t)*u+math.sin(t)*v) for t in line(0.,TAU,8)[:-1]]
    grid(s,key,[[a-n*.0022 for a in pts],pts],True)
    plate(s,key,pts)


def stud_line(s, zone, sign, uv, gap=.055, r=.0048, key="grey", closed=False):
    chain=list(uv)
    if closed:
        chain.append(uv[0])
    for a,b in zip(chain,chain[1:]):
        count=max(1,round((skin_uv(zone,sign,a)-skin_uv(zone,sign,b)).length/gap))
        for j in range(count):
            t=(j+.45)/count
            p=(lerp(a[0],b[0],t),lerp(a[1],b[1],t))
            flush_fastener(s,key,zone,sign,p,r)


def tape_return(s,key,rows,lift,reverse,closed=False):
    # Join the exposed edges of the film back to the underlying curvature.
    # Top and return use separate normals on the narrow rectangular lip.
    if closed:
        for j in (0,-1):
            edge=[r[j] for r in rows]
            grid(s,key,[[p-lift for p in edge],edge],reverse=(j==0)!=reverse)
    else:
        loop=rows[0][:-1]+[row[-1] for row in rows[:-1]]
        loop+=list(reversed(rows[-1]))[:-1]+[row[0] for row in reversed(rows[1:])]
        grid(s,key,[[p-lift for p in loop],loop],True,reverse=reverse,smooth=False)

def cover(t,u):
    # A swept arch. Side rails first descend towards the hoop, then rise
    # to the rear corners. The whole transparency lifts from its front.
    center=2.086+2.831*t
    h,r,w,phi=spline((
        (0.,   2.816,2.779,.283,.818),
        (.062, 2.89,2.773,.345,.922),
        (.173, 3.024,2.768,.421,1.109),
        (.352, 3.256,2.764,.514,1.336),
        (.472, 3.368,2.766,.545,1.422),
        (.593, 3.427,2.781,.552,1.479),
        (.721, 3.439,2.817,.547,1.472),
        (.884, 3.394,2.875,.535,1.408),
        (1.,   3.338,2.906,.521,1.295)
    ),t)
    w+=.014+.008*ease(0.,.45,t)
    r-=.042+.052*ease(0.,.43,t)
    x=w*math.sin(phi*u)/math.sin(phi)
    y=center+lerp(.419,-.23,t)*u*u
    z=h-(h-r)*(1.-math.cos(phi*u))/(1.-math.cos(phi))
    return (x,y,z)


def rim(y,crest):
    if y<2.086 or y>4.917:
        return 0.,crest
    if y<2.505:
        x,s,z=cover(0.,math.sqrt(clamp((y-2.086)/.419)))
    elif y<=4.687:
        x,s,z=cover((y-2.505)/2.182,1.)
    else:
        x,s,z=cover(1.,math.sqrt(clamp((4.917-y)/.23)))
    return x,z


def clear_point(t,u,side):
    x,y,z=cover(t,u)
    return vec((side*x,y,z))


def clear_normal(t,u,side):
    up=clear_point(t,u+.0006,side)-clear_point(t,u-.0006,side)
    # At either bow, use the one-sided tangent of the fitted hood.
    # Sampling beyond an end station would flatten only x and z.
    back=clear_point(min(1.,t+.0006),u,side)-clear_point(max(0.,t-.0006),u,side)
    return (up.cross(back)*side).normalized()


def profile(y):
    # Central chine, chine height, arch, keel, keel width,
    # curvature of the upper and lower surfaces, twin ridges.
    return spline((
        (0.,   .00147,2.245,2.246,2.244,.00037,.029,2.011,0.),
        (.096, .086,2.249,2.289,2.168,.021,.04,1.98,0.),
        (.327, .214,2.253,2.389,2.031,.044,.097,1.86,0.),
        (.69,  .371,2.264,2.535,1.884,.073,.131,1.672,0.),
        (1.102,.503,2.276,2.648,1.785,.126,.16,1.51,0.),
        (1.55, .604,2.292,2.722,1.719,.17,.192,1.398,0.),
        (1.93, .653,2.305,2.784,1.677,.215,.208,1.31,0.),
        (2.086,.672,2.309,2.816,1.66,.232,.214,1.27,0.),
        (2.505,.716,2.318,2.9,1.594,.269,.242,1.198,0.),
        (3.18, .778,2.334,3.082,1.49,.303,.324,1.134,0.),
        (3.51, .798,2.343,3.22,1.452,.312,.365,1.111,0.),
        (4.03, .838,2.351,3.362,1.422,.323,.408,1.097,0.),
        (4.55, .887,2.356,3.391,1.405,.339,.433,1.048,0.),
        (4.917,.968,2.358,3.338,1.399,.351,.503,1.012,0.),
        (5.174,1.031,2.352,3.286,1.396,.369,.62,1.001,0.),
        (5.878,1.138,2.345,3.191,1.39,.394,.717,1.001,0.),
        (6.68, 1.21,2.327,3.076,1.38,.412,.654,1.001,0.),
        (7.61, 1.268,2.31,2.951,1.354,.424,.533,1.001,.005),
        (8.75, 1.319,2.294,2.813,1.323,.421,.49,1.001,.03),
        (9.78, 1.347,2.263,2.706,1.307,.413,.411,1.001,.053),
        (10.92,1.36,2.213,2.624,1.312,.396,.289,1.001,.087),
        (11.86,1.374,2.142,2.562,1.337,.38,.18,1.001,.127)
    ),y)


def flank_values(y):
    # Outer shoulder, leading edge height, lower fold and floor.
    return spline((
        (4.821,1.536,2.137,1.014,1.399,.355),
        (5.387,1.594,2.148,1.017,1.391,.377),
        (5.878,1.648,2.168,1.027,1.39,.394),
        (6.621,1.724,2.185,1.044,1.381,.411),
        (7.725,1.851,2.194,1.08,1.354,.423),
        (8.315,1.966,2.19,1.127,1.333,.424),
        (8.951,1.994,2.178,1.139,1.328,.419),
        (9.772,2.008,2.128,1.146,1.317,.413),
        (10.73,2.,2.072,1.154,1.325,.397),
        (11.86,1.982,2.004,1.173,1.348,.38)
    ),y)


def crown_edge(y,g):
    w,c,t,b,k,h,m,r=g
    x,z=rim(y,t)
    d=(x/w)**2
    return x,(z-c)/((1.-d)*(1.-h*d))


def shell_point(zone,y,u,side,g,p,e):
    w,c,t,b,k,h,m,r=g
    if zone=="crown":
        x=lerp(e[0],w,u)
        f=x/w
        q=f*f
        z=c+e[1]*(1.-q)*(1.-h*q)+r*math.sin(f*PI)**2
    elif zone=="jaw":
        # The shallow bulge is continuous with the inner intake cheek.
        q=1.-u
        bulb=ease(4.25,5.449,y)*ease(6.31,5.449,y)*math.sin(PI*u)
        x=lerp(w,k,u)+bulb*(.16-.044*u)
        d=(k/w)**m
        z=b+(c-b)*lerp((((lerp(w,k,u)/w)**m)-d)/(1.-d),max(0.,q)**m,
                       ease(1.53,3.915,y))
    elif zone=="keel":
        x=k*(1.-u)
        d=(k/w)**m
        drop=lerp(.5*m*(c-b)*d/(1.-d),.0052*ease(7.87,5.2,y),ease(1.53,3.915,y))
        z=b-drop*u*(2.-u)
    else:
        a,f,l,zl,o=p
        if zone=="deck":
            x=lerp(w,a,u)
            slope=-2*(t-c)*(1-h)/w
            out=lerp(-.27,-.106,ease(5.17,7.87,y))
            d=u*u
            z=lerp(c,f,d*(3.-2.*u))+(a-w)*u*(1-u)*((1-u)*slope-u*out)
            z+=.022*ease(5.31,6.214,y)*ease(8.512,6.214,y)*math.sin(PI*u)**2
            z+=.032*ease(5.04,5.853,y)*ease(8.27,7.69,y)*math.sin(PI*u)**2
        elif zone=="side":
            x=lerp(a,l,u)
            z=lerp(f,zl,u)
            x+=(.012+.083*ease(5.405,9.311,y))*math.sin(PI*u)**2
            x+=.026*ease(8.11,10.917,y)*math.sin(3*PI*u)*u*u
        else:
            x=lerp(l,k if y>=5.878 else o,u)
            z=lerp(zl,b,u)+.0019*math.sin(PI*u)*ease(5.94,5.45,y)
    return (x*side,y,z)


def inlet_start(zone,u):
    if zone=="deck":
        return lerp(5.174,4.821,u)
    if zone=="side":
        return lerp(4.821,5.387,u)
    if zone=="floor":
        return lerp(5.387,5.878,u)
    return lerp(5.174,5.878,u)


def skin_uv(zone,side,p):
    if isinstance(zone,tuple):
        return skin_aft(zone,side,p)
    y,u=p
    g=profile(y)
    if zone=="belly":
        # Negative lateral coordinate follows the lower surface inwards.
        x=-u
        if y>11.86:
            if x<=.38:
                return skin_aft((0,-1),side,(y,x/.38))
            return skin_aft((1,-1),side,(y,(x-.38)/.793))
        if x<g[4]:
            return vec(shell_point("keel",y,1.-x/g[4],side,g,None,None))
        f=flank_values(y)
        return vec(shell_point("floor",y,(f[2]-x)/(f[2]-g[4]),side,g,f,None))
    return vec(shell_point(zone,y,u,side,g,flank_values(y),crown_edge(y,g)))


def subtle_finish(s,key="alloy",bias=1.):
    # Cool aluminium paint. Broad gloss variation in the crowns, slight
    # tone change on the lower half, and a restrained amount of streaking.
    colors=[]
    for x,y,z in s["pts"]:
        a=abs(x)
        tone=.798+.194*ease(1.714,2.283,z)-.049*ease(11.75,15.9,y)
        tone+=.041*ease(1.933,2.509,a)*ease(2.41,1.93,z)
        if y>10.9:
            heat=ease(11.782,15.01,y)*ease(1.391,.534,abs(a-.715))
            tone-=heat*(.037+.023*math.cos(28.1*a+.171*y))
        else:
            shade=ease(4.178,5.077,y)*ease(7.07,5.34,y)*ease(1.272,.825,a)
            tone-=shade*.046*ease(2.46,2.014,z)
        tone+=.018*math.sin(5.4*y+.71*a)*ease(1.64,3.017,z)
        tone+=.016*math.sin(6.3*y+.421*x+z)*math.sin(9.2*x-.81*y)
        tone+=.008*math.cos(13.6*y+5.1*x+12*z)
        tone+=.007*math.cos(42.1*x+43.5*z+5.5*y)
        tone+=.006*math.sin(191*x+19*y+4*z)
        tone*=bias
        # Cooler shadow beneath the chine and a restrained warm turn
        # near the well rims keep the broad panels readable at low angles.
        shadow=ease(2.234,1.659,z)*ease(1.32,.81,a)*ease(5.895,4.422,y)
        colors.extend((.374*tone*(1.+.034*shadow),.414*tone*(1.-.016*shadow),
                       .474*tone*(1.-.067*shadow),1.))
    return flush(s,colors,38)


def aperture(zone,side,u):
    return skin_uv(zone,side,(inlet_start(zone,u),u))


def door_station(u,back):
    # Zigzag edges remain visible with the covers dropped.
    edges=((0.,8.828,10.98),(.13,8.814,11.01),(.204,8.696,11.112),
           (.365,8.778,11.254),(.473,8.692,11.246),(.638,8.764,11.333),
           (.729,8.677,11.309),(.88,8.716,11.409),(1.,8.66,11.43))
    for a,b in zip(edges,edges[1:]):
        if u<=b[0]:
            j=2 if back else 1
            return lerp(a[j],b[j],(u-a[0])/(b[0]-a[0]))
    return edges[-1][2 if back else 1]


def side_cut(u):
    return .178+.749*u


def wheel_edge(side,u,back):
    return skin_uv("side",side,(door_station(u,back),side_cut(u)))


def outer_wall(s,side):
    # The framing follows the wheel well contour instead of masking a flat side.
    for a,b in ((0.,side_cut(0)),(side_cut(1.),1.)):
        stops=line(a,b,8)
        rows=[[skin_uv("side",side,(y,u)) for u in stops]
              for y in intervals([8.315,10.35,11.86],.049)]
        grid(s,"alloy",rows,reverse=side<0)
    stations=intervals([0.,.13,.204,.365,.473,.638,.729,.88,1.],.035)
    for back in (False,True):
        rows=[]
        for v in line(0.,1.,28 if back else 12):
            row=[]
            for f in stations:
                y=door_station(f,back)
                y=lerp(y,11.86,v) if back else lerp(8.315,y,v)
                row.append(skin_uv("side",side,(y,side_cut(f))))
            rows.append(row)
        grid(s,"alloy",rows,reverse=side<0)


def glass_point(t,u,lift=0.):
    side=1 if u>=0. else -1
    p=clear_point(t,abs(u),side)
    return p+lift*clear_normal(t,abs(u),side)


def hood_limits(s):
    return .031-.006*abs(s),.971-.012*s*s


def glazing_border(s,a,b,lo,hi,m,n,key,depth,outer):
    face=[]
    lining=[]
    for t in line(a,b,m):
        points=[]
        trim=[]
        for u in line(lo,hi,n):
            points.append(glass_point(t,u,outer))
            trim.append(glass_point(t,u,-depth))
        face.append(points)
        lining.append(trim)
    grid(s,key,face)
    grid(s,"seal",lining,reverse=True)
    for j in (0,-1):
        grid(s,"dark",[lining[j],face[j]],reverse=j!=0)
        grid(s,"seal",[[r[j] for r in q] for q in (lining,face)],reverse=j==0)


def glass_tint(points):
    values=[]
    for x,y,z in points:
        f=.454+.283*math.cos(4.41*y-1.636*x-1.375*z)
        b=.62+.32*math.sin(6.52*x+3.04*z-.839*y)
        a=.31+.659*ease(2.812,3.421,z)
        values.extend((.177+.253*f*a,.163+.182*f+.043*b,.158+.166*b-.083*f,1.))
    return values


def aft_base(panel,u,face,side):
    if face>0:
        if panel==0:
            return skin_uv("crown",side,(11.86,.38*u/1.374))
        if panel==1:
            return skin_uv("crown",side,(11.86,lerp(.38,1.173,u)/1.374))
        x=lerp(1.173,1.982,u)
        if x<=1.374:
            return skin_uv("crown",side,(11.86,x/1.374))
        return skin_uv("deck",side,(11.86,(x-1.374)/.608))
    if panel==0:
        return skin_uv("keel",side,(11.86,1.-u))
    if panel==1:
        return skin_uv("floor",side,(11.86,1.-u))
    return skin_uv("side",side,(11.86,1.-u))


def heat_rail(panel,u,face,side):
    # Both round rear shells grow out of the broad, flat forward floor.
    # Narrow ridges continue past the metal collars to make three points.
    a=.858
    rr=.537
    zc=1.958
    r=rr*math.sin(a)
    h=rr*math.cos(a)
    if panel==0:
        x=u*(.715-r)
        z=zc+face*(h+.045*(1.-u*u)-.033*math.sin(PI*u)**2)
    elif panel==1:
        t=a*(2*u-1)
        x=.715+rr*math.sin(t)
        z=zc+face*rr*math.cos(t)
    else:
        x=lerp(.715+r,1.834,u)
        fall=zc-1.871
        z=1.871+(face*h+fall)*(1.-u)**1.63
        z+=face*.028*(1.-u)*u
    return vec((x*side,14.857,z))


def aft_form(panel,u,face,side,y,p,q):
    if y<=14.857:
        f=(y-11.86)/2.997
        a=lerp(f,ease(0.,1.,f),.35)
        r=p.lerp(q,a)
        r.y=y
        r.z-=.067*math.sin(PI*f)*(1.-.9*u if panel==2 else 1.)
        if panel==2:
            r.x+=side*.018*math.sin(PI*f)*u
            r.z-=.046*math.sin(PI*f)*u
            r.z+=face*.042*math.sin(PI*f)*math.sin(PI*u)
        return r
    if panel==0:
        f=clamp((y-14.857)/(15.975-14.857))
        w=(1.-f)**.89
        x=(q.x*lerp(1.,.126,f)-side*.059*math.sin(PI*f)*u)
        z=1.883+.071*w+(q.z-1.954)*lerp(.012,1.,w)
    else:
        f=clamp((y-14.857)/(17.216-14.857))
        upper=1.834+.019*f
        lower=.715+.537*math.sin(.858)+.552*f
        lower+=.16*ease(17.081,17.216,y)
        x=side*lerp(lower,upper,u)
        z=1.871-.045*f+(q.z-1.871)*lerp(1.,.011,f)
        z-=.047*math.sin(PI*f)*(1.-u)
    return vec((x,y,z))


def skin_aft(zone,side,p):
    y,u=p
    panel=zone[0]
    face=zone[1]
    return aft_form(panel,u,face,side,y,aft_base(panel,u,face,side),heat_rail(panel,u,face,side))


def spine_crease(panel,side,y):
    return skin_aft((panel,1),side,(y,1. if panel==0 else 0.))


def ridge_closure(s,side,panel,up,down):
    # Inside the last few centimetres, tuck the bridge edges under
    # the outer petals. Retain a separate silver return along the join.
    start=0 if panel==2 else -1
    rails=[]
    for rear,front in zip(up,down):
        a,b=rear[start],front[start]
        y=a.y
        f=ease(15.886 if panel==2 else 15.745,14.857,y)
        rail=[]
        for t in line(0.,1.,18):
            q=a.lerp(b,t)
            bulge=.537*(math.sqrt(1.-((2*t-1)*math.cos(.858))**2)-math.sin(.858))*f
            q.x+=side*(bulge if panel==2 else -bulge)
            rail.append(q)
        rails.append(rail)
    grid(s,"alloy",rails,reverse=(panel==2)==(side>0))
    edge=up[-1]+list(reversed(down[-1]))
    if panel==2:
        edge=edge[:-1] if (edge[0]-edge[-1]).length<.0001 else edge
        edge=[p for i,p in enumerate(edge) if not i or (edge[i-1]-p).length>.00001]
    plate(s,"grey",edge,reverse=side<0)


def nozzle_axis(y):
    return 1.958-.04*(y-14.857)/.951


def wing_y(x):
    front=8.315+.7468*(x-1.966)
    if x<1.966:
        front=8.315
    back=13.459-.2434*(x-1.94)
    if x>5.327:
        back=12.6346-.7542*(x-5.327)
    a=front+.337-.046*(x-1.966)
    b=13.459-.2434*(x-1.94)-.732+.035*(x-2.)
    if x>5.327:
        b=lerp(b,11.857,(x-5.327)/.673)
    return front,a,b,back


def wing_z(x,y,face):
    a,b,c,d=wing_y(x)
    t=clamp((y-a)/(d-a))
    span=clamp((x-1.89)/4.11)
    rise=lerp(2.192,1.987,span)
    fall=lerp(1.896,1.992,span)
    z=lerp(rise,fall,t)
    # Chordwise curvature merges with the nearly flat shoulder.
    bulb=math.sin(PI*t**.821)**.665
    nose=math.sqrt(1.-(1.-min(1.,t*21.))**2)
    h=(lerp(.106,.032,span)+.008*math.cos(3.*span))*bulb
    thick=lerp(.006,.003,span)+h
    bias=lerp(-.087,.004,span)*bulb
    return z+bias+face*thick*(.72+.28*nose)


def wing_at(side,x,y,face):
    return vec((x*side,y,wing_z(x,y,face)))


def wing_pivot(side,kind,x):
    a,b,c,d=wing_y(x)
    y=b if kind=="lift" else c
    return .5*(wing_at(side,x,y,1)+wing_at(side,x,y,-1))


def wing_panel(s,side,start,stop,zone,forward=0.,aft=0.):
    xs=intervals([start,5.327,stop] if start<5.327<stop else [start,stop],.04)
    edge=([.00081,.0023,.0055,.011,.019,.028] if zone==0 else [])
    count=(14,35,17)[zone]
    steps=sorted(edge+line(0.,1.,count))
    n=len(steps)
    rows=[]
    keys=[]
    for i,x in enumerate(xs):
        ys=wing_y(x)
        a,b=ys[zone]+forward,ys[zone+1]-aft
        stations=[lerp(a,b,t) for t in steps]
        up=[wing_at(side,x,y,1) for y in stations]
        down=[wing_at(side,x,y,-1) for y in stations]
        rows.append(up+list(reversed(down)))
        if i:
            colors=[]
            for j,t in enumerate(steps[:-1]):
                k="alloy"
                if zone==0 and t<.35:
                    k="wing" if t>.085 else "veil"
                if zone==2 and t>.888:
                    k="wing"
                colors.append(k)
            last="grey" if aft else ("belt" if zone==2 else "alloy")
            first="grey" if forward else ("veil" if zone==0 else "alloy")
            keys.extend(colors+[last]+list(reversed(colors))+[first])
    # The perimeter has rounded skins but crisp end ribs.
    grid(s,keys,rows,True,False,reverse=side>0)
    for i in (0,-1):
        key="grey" if ((i==0 and start>2) or (i==-1 and stop<5.95)) else "veil"
        grid(s,key,[rows[i][:n],list(reversed(rows[i][n:]))],reverse=(side>0)!=(i==0),smooth=False)


def knuckle_fairing(s,side,x0,moving):
    # Paired teardrops appear below the trailing hinge in the underside view.
    v=wing_y(x0)[2]
    rows=[]
    for y in (line(v+.049,v+.508,24) if moving else line(v-.427,v-.063,20)):
        t=(y-v+.437)/.953
        width=.17*math.sin(PI*t)**.733
        depth=.109*math.sin(PI*t)**1.034
        ring=[]
        for a in line(0.,TAU,34)[:-1]:
            x=x0+width*math.sin(a)
            yc=y-.2084*(x-x0)
            z=wing_z(x,yc,-1)+.004*math.sin(PI*t)
            ring.append((side*x,yc,z+depth*math.cos(a)*(.11 if math.cos(a)>0. else 1.)))
        rows.append(ring)
    grid(s,"wing",rows,True,True,reverse=side<0)


def root_cove(s,side,a,b,kind):
    offset=vec((0.,.014 if kind=="lift" else -.017,0.))
    p=wing_pivot(side,kind,a)+offset
    q=wing_pivot(side,kind,b)+offset
    t=(q-p).normalized()
    n=12 if kind=="lift" else 9
    # Overlapping dark hinge sleeves fill the seam in plan view and
    # mask the bright, directly lit return inside the wing. The
    # relief near the narrow ends follows the tapered section.
    for i in range(n):
        y=p.lerp(q,i/n)
        z=p.lerp(q,(i+1.)/n)
        radius=.0204 if kind=="lift" else .0346
        f=lerp(.96,.66,ease(3.22,5.1,abs(y.x)))
        axis=vec((-t.y,t.x,0.)).normalized()
        up=t.cross(axis)
        rows=[]
        for point,r in ((y+t*.0004,radius-.0009),(y+t*.0013,radius),
                        (z-t*.0013,radius),(z-t*.0004,radius-.0009)):
            rows.append([point+r*(math.cos(k)*axis+math.sin(k)*f*up)
                         for k in line(0.,TAU,26)[:-1]])
        grid(s,"seal",rows,True,True)


def fin_y(z):
    a=11.719+(z-2.24)*1.174
    b=14.378+(z-2.496)*.476
    if z<4.108:
        c=14.904+(z-2.5)*.555
    else:
        c=15.796-(z-4.108)*1.018
    return a,b,c


def fin_point(side,face,y,z,offset=0.):
    a,b,c=fin_y(z)
    v=clamp((y-a)/(c-a))
    t=clamp((z-2.066)/2.484)
    h=lerp(.111,.027,t)*math.sin(PI*clamp(v**.89))**.643
    h+=.0068-.0031*t
    # A faint blister follows the lower inside hinge.
    if face<0.:
        d=((y-14.33)/.342)**2+((z-2.768)/.342)**2
        h+=.068*max(0.,1.-d)**2
    x=1.628+.47359*(z-2.24)+face*(h+offset)
    return vec((side*x,y,z-.041*v*ease(4.246,4.55,z)))


def fin_rib(s,side,band,levels,aft):
    rows=[]
    keys=[]
    tlist=sorted(line(0.,1.,band)+[.0013,.005,.012,.024,.992,.998])
    count=len(tlist)
    for i,z in enumerate(levels):
        a,b,c=fin_y(z)
        if aft=="rudder":
            start,stop=b+.017,c
        elif aft=="wall":
            start,stop=a,b-.014
        else:
            start,stop=a,c
        row=[]
        for face in (1,-1):
            use=reversed(tlist) if face<0. else tlist
            for t in use:
                y=lerp(start,stop,t)
                g=z
                if aft=="rudder":
                    g+=.028*t*(ease(2.697,2.498,z)-ease(3.999,4.191,z))
                    if t>.96:
                        g+=.003*t*ease(2.77,2.534,z)
                row.append(fin_point(side,face,y,g))
        rows.append(row)
        if i:
            k="cap" if z>4.278 else "alloy_gloss"
            keys.extend([k]*(count-1)+["grey" if aft=="wall" else "lid"])
            keys.extend([k]*(count-1)+["grey" if aft=="rudder" else "belt"])
    grid(s,keys,rows,True,False,reverse=side<0)
    for j in (0,-1):
        grid(s,"grey" if aft=="rudder" else "cap",
             [rows[j][:count],list(reversed(rows[j][count:]))],reverse=(side>0)==(j==0),smooth=False)


def tail_y(x):
    a=13.838+.779*(x-1.912)
    b=17.3-.245*(x-1.912)
    if x>3.689:
        b=16.8646-.823*(x-3.689)
    return a,b


def tail_point(side,face,x,y,h=0.):
    a,b=tail_y(x)
    f=clamp((x-1.912)/2.304)
    t=clamp((y-a)/(b-a))
    z=lerp(1.891,1.832,t)*(1.-f)+lerp(1.814,1.794,t)*f
    r=lerp(.071,.026,f)*math.sin(t**.761*PI)**.69
    return vec((side*x,y,z+face*(r+.0033+h)))


def tail_base(s,side):
    # A low saddle, feathered into the rear deck along both outer edges.
    rows=[]
    for y in intervals([11.309,11.718,11.86,13.391,14.55,14.857,14.958],.041):
        rise=ease(11.32,11.946,y)*ease(14.955,14.297,y)
        row=[]
        for f in line(-1.,1.,38):
            u=.302+(.205+.069*rise)*f
            if y<11.86:
                p=skin_uv("deck",side,(y,u))
            else:
                p=skin_aft((2,1),side,(y,u))
            p.z+=(.149*rise*(1.-f*f)**2-.014)
            row.append(p)
        rows.append(row)
    grid(s,"alloy",rows,reverse=side<0)


def tail_shoulder(s,side):
    rows=[]
    for y in intervals([13.642,14.48,15.24,16.722,17.167,17.264],.036):
        f=ease(13.642,13.974,y)*ease(17.264,17.117,y)
        x=lerp(1.824,1.891,f)+.013*ease(14.013,15.136,y)*ease(16.921,15.899,y)
        z=1.911-.028*(y-13.642)
        height=.008+.013*f+.059*ease(.74,0.,abs(y-15.24))
        w=min(x-.033,lerp(1.418,1.783,ease(15.9,17.257,y)))
        row=[]
        for a in line(0.,TAU,35)[:-1]:
            t=(1+math.sin(a))*.5
            u=lerp(w,x,t)
            row.append((side*u,y,z+height*math.cos(a)*(.646+.377*t)))
        rows.append(row)
    grid(s,"belt",rows,True,True,reverse=side<0)


def hot_point(side,y,angle,r):
    return vec((side*.715+r*math.sin(angle),y,nozzle_axis(y)+r*math.cos(angle)))


def exit_collar(s,side):
    cols=24
    loops=[]
    for a,b,r in ((14.808,0.,.525),(14.842,.011,.536),(14.855,.019,.542),
                  (14.879,.053,.545),(14.88,.053,.534),(14.879,.053,.528),
                  (14.89,.053,.534),(14.899,.053,.534),(14.956,.053,.531),
                  (14.963,.052,.53),(14.965,.052,.517),(14.892,.052,.502)):
        row=[]
        for i in range(cols):
            for w in line(-.5,.5,12)[:-1]:
                u=i+w
                y=a+b*(1.-2.*abs(w))
                row.append(hot_point(side,y,TAU*u/cols,r))
        loops.append(row)
    grid(s,["grey","belt","wing","groove","seal","silver","fastener","nickel",
            "silver","steel","deep_metal"],loops,True)


def iris_point(side,i,u,t,d=0.):
    a=(i+.5*u)*TAU/24.
    tooth=1.-abs(u)
    y=14.9+.91*t+(.016+.022*ease(.6,.97,t))*tooth
    r=.512-.126*t+.014*math.sin(PI*t)
    # Each dark cover panel has two longitudinal folds and a small raised tip.
    r+=.0045*ease(.978,.83,abs(u))+.0022*math.sin(2.2*PI*u)**2
    r+=.0041*ease(.938,.988,t)-.013*ease(.944,1.,abs(u))
    return hot_point(side,y,a,r+d)


def ceramic_point(side,i,u,t,d=0.):
    a=(i+.5*u)*TAU/24.
    y=14.611+1.181*t+.032*ease(.77,1.,t)*(1.-abs(u))
    r=.418-.056*t+.0086*math.sin(PI*t)
    return hot_point(side,y,a,r+d)


def exit_blade(s,side,i):
    cross=[-.985,-.967,-.934,-.882,-.82,-.74,-.59,-.42,-.38,-.21,0.,
           .21,.38,.42,.59,.74,.82,.882,.934,.967,.985]
    rows=[]
    for t in intervals([0.,.12,.31,.57,.813,.941,.974,.996,1.],.055):
        rows.append([iris_point(side,i,u,t) for u in cross])
    grid(s,"warm_metal",rows)
    for j,u in ((0,cross[0]),(-1,cross[-1])):
        rim=[row[j] for row in rows]
        depth=[iris_point(side,i,u,t,-.012) for t in intervals(
            [0.,.12,.31,.57,.813,.941,.974,.996,1.],.055)]
        grid(s,"deep_metal",[depth,rim],reverse=j==0)
    heel=[[iris_point(side,i,u,t,d) for u in cross] for t,d in (
         (1.,0.),(1.0014,-.003),(1.,-.0097),(.996,-.0146),(.976,-.0196),(.966,-.029))]
    grid(s,["fastener","char","deep_metal","steel","smoked"],heel)
    # The narrow inner vanes are lighter on the last few centimetres.
    inner=[]
    for t,d in ((0.,-.002),(.08,0.),(.18,.003),(.65,.0032),(.8,.002),
                (.85,.0015),(.903,0.),(.975,-.0026),(.999,-.003),(1.,.003)):
        inner.append([ceramic_point(side,i,u,t,d) for u in line(-1.,1.,9)])
    grid(s,["slot","deep_metal","char","smoked","inside","smoked","char",
            "deep_metal","char"],inner,reverse=True)
    ribs=[]
    for t in (.144,.391,.735,.884,.96):
        ribs.append([ceramic_point(side,i,u,t,d) for u,d in (
            (-.1,.005),(-.071,-.003),(-.031,-.006),(.031,-.006),(.071,-.003),(.1,.005))])
    grid(s,"deep_metal",ribs,reverse=True)


def metal_tint(s):
    colors=[]
    for x,y,z in s["pts"]:
        # Veins in the satin metal; colours are muted at the tips.
        phase=math.atan2(x-(.715 if x>0 else -.715),z-nozzle_axis(y))
        panel=round(phase*24./TAU)
        u=phase*24./TAU-panel
        a=ease(14.969,15.798,y)
        linework=.094*math.cos(phase*145+.65*math.cos(y*7))
        linework+=.18*math.sin(phase*61)+.143*math.cos(phase*83)
        linework+=.118*math.sin(panel*16.384)
        bruised=.5+.328*math.sin(panel*4.71+y*5.34)
        blue=.56+.327*math.cos(phase*13+y*7.1)
        k=(.174-.098*a)*(1.+linework)
        k*=.69+.31*ease(.492,.37,abs(u))
        k+=.027*ease(15.777,15.822,y)
        colors.extend((k*(.827+.245*bruised),k*(.851+.09*bruised),
                       k*(.994+.27*blue),1.))
    return flush(s,colors,39)


def collar_strap(s,side,i):
    # Pairs of shallow heat discolouration bands and cover studs.
    a=i*TAU/24
    normal=vec((math.sin(a),0.,math.cos(a)))
    p=hot_point(side,14.962,a,.5345)
    block(s,"steel",p,(.059,.028,.008),.003,normal,normal.cross(vec(Y)),2)
    rod(s,"bronze",p-normal*.001,p+normal*.006,.0097,18,.001)
    rod(s,"char",p+normal*.005,p+normal*.007,.0047,8)
    for t in (.174,.198,.307,.76,.813,.84):
        q=iris_point(side,i,0.,t,.00056)
        rod(s,"steel" if t<.24 else "nickel",q-.00159*normal,q+.00087*normal,
            .00296,9)
    for u in (-.77,.77):
        row=[[iris_point(side,i,v,t,.00051) for v in (u-.014,u+.014)]
             for t in line(.263,.867,13)]
        grid(s,"char",row)



def strut_band(s,center,axis,r,k="silver",height=.012):
    h=height*.5
    revolve(s,k,center,axis,[(-h,r-.003),(-h+.001,r),(h-.001,r),(h,r-.003)],39)


def hinge_bracket(s,p,q,side,width):
    a,b=vec(p),vec(q)
    d=vec((0.,1.,0.))
    m=(a+b)*.5+vec((-.014*side,0.,.021))
    for sign in (-1,1):
        n=d*(width*.51*sign)
        cast_link(s,"cast",a+n,m+n,d,.038,.016,.0021)
        cast_link(s,"cast",m+n,b+n,d,.041,.017,.0022)
        bright_bolt(s,b+n+d*(sign*.0095),d*sign,.0067,"silver","steel")
    for pt in (a,b):
        rod(s,"silver",pt-d*(width*.72),pt+d*(width*.72),.0115,20,.0013)
    rod(s,"fastener",m-d*(width*.6),m+d*(width*.6),.0131,22,.001)
    block(s,"hub",a,(.029,width+.026,.044),.0032)


def primer_loom(s,a,b,offset,n=3,gauge=.0068):
    # Brackets sit at each end of the twisted trunk, outside the wheel path.
    u=vec(offset)
    for i in range(n):
        c=u*(i-(n-1)*.5)
        hose(s,"cable" if i%2==0 else "steel",
             [vec(p)+c for p in (a[0],a[1],b[0],b[1])],gauge)



def surface_feature(zone,side,face,u,v,lift):
    if zone=="fin":
        return fin_point(side,face,u,v,lift)
    if zone=="wing":
        return wing_at(side,u,v,face)+vec((0.,0.,face*lift))
    return tail_point(side,face,u,v,lift)


def stripe(s,key,zone,side,face,points,width,lift=.0021,step=.024):
    # Narrow solid engraving mapped to the exact shape of the local skin.
    reverse=side*face<0
    if zone=="fin":
        n=vec((side*face,0.,0.))
    else:
        n=vec((0.,0.,face))
    path=strokes(points,width*.5,step)
    rows=[[surface_feature(zone,side,face,p.x,p.y,lift) for p in pair] for pair in path]
    grid(s,key,rows,reverse=reverse)
    tape_return(s,key,rows,n*(lift+.00073),reverse,points[0]==points[-1])


def small_studs(s,key,zone,side,face,points,r=.0034,gap=.054):
    d=vec((side*face,0.,0.)) if zone=="fin" else vec((0.,0.,face))
    for a,b in zip(points,points[1:]):
        n=max(1,int(round(math.hypot(b[0]-a[0],b[1]-a[1])/gap)))
        for i in range(n):
            f=(i+.5)/n
            x,y=lerp(a[0],b[0],f),lerp(a[1],b[1],f)
            row=[]
            for ang in line(0.,TAU,8)[:-1]:
                row.append(surface_feature(zone,side,face,x+r*math.cos(ang),
                                           y+r*math.sin(ang),.0019))
            if side*face<0:
                row.reverse()
            grid(s,key,[[p-d*.0028 for p in row],row],True)
            plate(s,key,row)


def painted_surface(s,key="mark"):
    # Merge matte stencil and sealant shades into one vertex-colour slot.
    lookup=[materials[name].diffuse_color for name in s["slots"]]
    colors=[]
    for idx,face in zip(s["indices"],s["faces"]):
        for j in face:
            colors.extend(lookup[idx])
    s["indices"]=[0]*len(s["faces"])
    s["slots"]={key:0}
    return flush(s,colors,38,"CORNER")



def nose_join(zone,u):
    if zone=="crown":
        pts=((.0,1.57),(.27,1.557),(.344,1.55),(.416,1.53),
             (.493,1.581),(.59,1.555),(.748,1.49),(1.,1.384))
    elif zone=="jaw":
        pts=((.0,1.384),(.118,1.304),(.3,1.371),(.529,1.306),
             (.631,1.338),(.838,1.202),(1.,1.265))
    else:
        return 1.265
    for a,b in zip(pts,pts[1:]):
        if u<=b[0]:
            return lerp(a[1],b[1],(u-a[0])/(b[0]-a[0]))
    return pts[-1][1]


def forward_shell(zone,y,u,side,g,e):
    if .827<y<2.066:
        dy=nose_join(zone,u)-1.55
        y+=dy*min((y-.827)/.723,(2.066-y)/.516)
        g=profile(y)
        e=crown_edge(y,g)
    return shell_point(zone,y,u,side,g,None,e)



def movable_inset(s,side,kind,start,stop):
    # Inset joints stay on their respective panels during deflection.
    for face in (-1,1):
        seam=[]
        for x in line(start+.035,stop-.035,24):
            a,b,c,d=wing_y(x)
            y=b-.041 if kind=="lift" else c+.048
            seam.append((x,y))
        stripe(s,"wing","wing",side,face,seam,.009,.00165)
        small_studs(s,"grey","wing",side,face,seam,.0032,.071)
        if kind=="lift":
            for x in (3.284,4.438):
                a,b,c,d=wing_y(x)
                stripe(s,"wing","wing",side,face,[(x,a+.034),(x,b-.053)],.009)
        else:
            for x in (start+.024,stop-.025):
                a,b,c,d=wing_y(x)
                path=[(x,c+.109),(x,d-.042)]
                stripe(s,"wing","wing",side,face,path,.007,.00159)
                small_studs(s,"grey","wing",side,face,path,.0027,.062)


def stabilator_markings(s,side):
    for face in (-1,1):
        nose=[]
        tail=[]
        for x in line(1.971,4.159,28):
            a,b=tail_y(x)
            nose.append((x,lerp(a,b,.078)))
            tail.append((x,lerp(a,b,.922)))
        for pts in (nose,tail):
            stripe(s,"wing","tail",side,face,pts,.0083,.00164)
            small_studs(s,"grey","tail",side,face,pts,.0028,.071)
        chain=[(2.065,14.566),(2.27,14.744),(2.329,16.662),(2.081,16.683),(2.065,14.566)]
        stripe(s,"wing","tail",side,face,chain,.0057,.00157)
        small_studs(s,"grey","tail",side,face,chain,.0027,.083)
        outline=[(3.971,15.827),(4.117,15.955),(4.099,16.368),(3.967,16.391),(3.971,15.827)]
        stripe(s,"wing","tail",side,face,outline,.0057,.00164)



def fixed_join(s,side,start,stop,front):
    # At the tips and roots the leading and trailing strips meet fixed
    # skin. Close the hinge recess there rather than continuing a slot
    # beneath the light housing.
    rows=[]
    for x in intervals([start,stop],.039):
        a,b,c,d=wing_y(x)
        low,high=(b-.0004,b+.0214) if front else (c-.0274,c+.0004)
        ups=[wing_at(side,x,y,1)for y in line(low,high,3)]
        downs=[wing_at(side,x,y,-1)for y in line(low,high,3)]
        rows.append(ups+list(reversed(downs)))
    grid(s,"alloy",rows,True,False,reverse=side>0)
    for j in (0,-1):
        grid(s,"veil",[rows[j][:4],list(reversed(rows[j][4:]))],
             reverse=(side>0)!=(j==0),smooth=False)


# Assembly: airframe
def colours(root):
    material("alloy","CED6E0",.288,.377,paint=True)
    material("alloy_gloss","C5D0D9",.413,.351,paint=True)
    material("warm_metal","91897F",.784,.339,paint=True)
    material("mark","B7C5CF",.146,.536,paint=True)
    material("tinted","BCAE73",.472,.089,.346,paint=True)
    for key,color in (
        ("veil","B9C3CF"),("cap","B2BAC5"),("belt","AAB3BD"),("lid","939DAA"),
        ("light","DAE0E3"),("cloud","D5D9DA"),("wing","B0BCC9"),("lateral","86929E"),
        ("grey","626D79"),("fog","B9C1C6"),("dark","49535E"),("groove","343D48"),
        ("seal","232C34"),("slot","0F151C"),("flare","D3D4C9"),("bronzed","988375"),
        ("panel","808996"),("strip","BCDC9A"),("leaf","6FB75E"),("grain","727962"),
        ("cable","131618"),("console","1A272D"),("bezel","344247"),("glove","4A5357"),
        ("olive","615F42"),("foam","302F29"),("fabric","484A3F"),("strap","989272"),
        ("cream","D1C6A5"),("coal","252F38"),("jade","2B594F"),("plum","714238"),
        ("ink","131A22"),("white","EEECE2"),("scarlet","B12025"),("amber","E1A23B"),
        ("tyre_stamp","A79473"),("cast","CBD0C9"),("primer","999E91"),("hub","DCDBD4")):
        material(key,color,.122,.52)
    for key,color,metal,rough in (
        ("radome","B5BDC8",.159,.409),("slate","A7B2BE",.339,.381),
        ("charcoal","161E25",.118,.684),("rubber","171A1D",.043,.814),
        ("contact","252728",.065,.739),("silver","CFD2D1",.768,.263),
        ("chrome","D5D2D0",.92,.181),("fastener","8A9299",.689,.348),
        ("steel","575F68",.794,.343),("bronze","A58864",.736,.351),
        ("nickel","85817C",.765,.368),("char","49454B",.75,.412),
        ("deep_metal","242427",.617,.456),("inside","95897A",.37,.561),
        ("smoked","6B6563",.501,.483),("visor","4C514F",.833,.15),
        ("landing","ECE9D6",.514,.112)):
        material(key,color,metal,rough)
    material("reflector","4EF070",.438,.099,.715,.881,paint=True)
    material("red","DF2238",.4,.133,1.,2.45)
    material("green","1BE796",.4,.139,1.,2.51)
    material("aqua","FBF5EB",.56,.172,1.,1.29)


def forebody(root):
    base=batch(root,"forebody")
    crown=batch(root,"spine")
    stations=intervals([0.,.096,.327,.69,1.102,1.55,1.93,2.086,2.505,3.51,
                        4.55,4.917,5.174,5.878,6.6,7.71,8.315,11.86],.044)
    # More samples through the swept opening, where the visible ridge
    # passes from the upper bow to the sill and back again.
    stations=[y for y in stations if y<2.086 or 2.505<y<4.687 or y>4.917]
    stations+= [2.086+.419*u*u for u in line(0.,1.,24)]
    stations+= [4.917-.23*u*u for u in line(0.,1.,24)]
    stations=sorted(stations)
    for side in (-1,1):
        rows=[]
        for y in stations:
            g=profile(y)
            e=crown_edge(y,g)
            rows.append([forward_shell("crown",y,u,side,g,e) for u in line(0.,1.,51)])
        grid(crown,["radome" if y<1.55 else "alloy" for y in stations[:-1]],
             rows,reverse=side<0)
        rows=[]
        body=intervals([0.,.096,.327,.69,1.102,1.55,2.086,2.505,3.718,4.55,5.174],.041)
        for y in body:
            g=profile(y)
            rows.append([forward_shell("jaw",y,u,side,g,None) for u in line(0.,1.,36)])
        for t in line(.05,1.,20):
            rows.append([skin_uv("jaw",side,(lerp(5.174,inlet_start("jaw",u),t),u))
                         for u in line(0.,1.,36)])
        # All upper corners on the same bow: taper those faces to triangles.
        cut=len(body)-1
        grid(base,["radome" if y<1.55 else "alloy" for y in body[:-1]],
             rows[:cut+1],reverse=side<0)
        point=rows[cut][0]
        grid(base,"alloy",[row[1:] for row in rows[cut:]],reverse=side<0)
        edge=[row[1] for row in rows[cut:]]
        mesh(base,"alloy",[point]+edge,[(0,i+1,i+2) for i in range(len(edge)-1)],True,side<0)
        for lo,hi in ((0.,3.718),(5.878,11.86)):
            ys=[y for y in body if y<=3.718] if not lo else intervals([lo,8.315,hi],.054)
            rows=[]
            for y in ys:
                g=profile(y)
                rows.append([forward_shell("keel",y,u,side,g,None) for u in line(0.,1.,16)])
            grid(base,["radome" if y<1.55 else "alloy" for y in ys[:-1]],
                 rows,reverse=side<0)
    edge=[]
    for zone in ("crown","jaw","keel"):
        edge.extend(skin_uv(zone,1,(0.,u)) for u in line(0.,1.,9)[:-1])
    end=skin_uv("keel",1,(0.,1.))
    loop=edge+[end]+[vec((-v.x,v.y,v.z)) for v in reversed(edge[1:])]
    plate(base,"radome",loop,True)
    subtle_finish(crown)
    subtle_finish(base,bias=.983)


def apron(root):
    s=batch(root,"shoulder")
    for side in (-1,1):
        for zone,n in (("deck",30),("side",37),("floor",27)):
            start=6.087
            rows=[]
            for f in line(0.,1.,31)[:-1]:
                rows.append([skin_uv(zone,side,(lerp(inlet_start(zone,u),start,f),u))
                             for u in line(0.,1.,n)])
            for y in intervals([start,6.621,7.725,8.315],.044):
                g=profile(y)
                p=flank_values(y)
                rows.append([shell_point(zone,y,u,side,g,p,None) for u in line(0.,1.,n)])
            if zone!="side":
                for y in intervals([8.315,8.951,9.772,10.73,11.86],.043)[1:]:
                    g=profile(y)
                    p=flank_values(y)
                    rows.append([shell_point(zone,y,u,side,g,p,None) for u in line(0.,1.,n)])
            grid(s,"alloy",rows,reverse=side<0)
        outer_wall(s,side)
    subtle_finish(s)


def breathing(root):
    lips=batch(root,"inlet_lips")
    cowl=batch(root,"inlet")
    for side in (-1,1):
        center=vec((side*1.014,5.338,1.847))
        throat=vec((side*1.017,6.65,1.889))
        loop=[]
        for zone,n in (("deck",30),("side",37),("floor",27),("jaw",36)):
            stops=line(1.,0.,n) if zone=="jaw" else line(0.,1.,n)
            loop.extend(aperture(zone,side,u) for u in stops[:-1])
        # Roll the three free edges slightly into the light. A folded
        # inner return leads to a shaded recess behind the lip.
        rimloops=[]
        for f,r in ((0.,0.),(.0014,.008),(.005,.017),(.011,.022),
                    (.02,.027),(.033,.031),(.089,.037)):
            row=[]
            for p in loop:
                q=p.lerp(center,r)
                q.y=p.y+f
                row.append(q)
            rimloops.append(row)
        grid(lips,["veil","lid","panel","dark","grey","lateral"],rimloops,True,
             reverse=side>0)
        turns=[rimloops[-1]]
        for t in line(0.,1.,35)[1:]:
            row=[]
            for i,p in enumerate(loop):
                d=(p-center)
                d.y=0.
                q=throat+d.normalized()*.315
                v=rimloops[-1][i].lerp(q,t)
                v.z+=math.sin(PI*t)*.012
                v.x+=side*math.sin(PI*t)*.034
                row.append(v)
            turns.append(row)
        for k,a,b in (("lateral",0,4),("dark",4,10),("groove",10,18),("seal",18,28),("slot",28,35)):
            keys=[]
            for j in range(a,b):
                for i in range(len(loop)):
                    use=k
                    if 80<=i<112 and j<9:
                        use="primer" if j>=2 else "fog"
                    if 65<=i<80 and j<5:
                        use="slate"
                    keys.append(use)
            grid(cowl,keys,turns[a:b+1],True,reverse=side>0)
        # Narrow recessed bead visible along the unpainted lower wall.
        for i in (61,65,78):
            chain=[turns[j][i].lerp(turns[j][i+1],.4) for j in range(1,10)]
            conduit(cowl,"dark",chain,.0035,9)
        plate(cowl,"slot",turns[-1],reverse=side>0)
    flush(lips,crease=36)
    flush(cowl,crease=31)


def canopy(root):
    node=joint(root,"forward_hinge",(0.,1.932,2.817),"canopy",X,31.6)
    node["sequence"]=[0.,0.,.493,0.,.881,1.,1.,1.]
    rimstrip=batch(root,"sill")
    frame=batch(node,"canopy_frame")
    window=batch(node,"canopy")
    # One-piece hood, with a dark inside hoop below the glass.
    rows=[[glass_point(t,u) for u in line(-.877,.877,78)] for t in line(.037,.952,108)]
    grid(window,"tinted",rows)
    flush(window,glass_tint(window["pts"]))
    for batch_obj,low,high,width,inner,z,depth,key in (
            (frame,.015,.982,.958,.877,.0039,.021,"wing"),
            (rimstrip,0.,1.,1.,.986,.0011,.012,"belt")):
        a,b=(.037,.952) if batch_obj is frame else (.005,.995)
        glazing_border(batch_obj,low,a,-width,width,7,72,key,depth,z)
        glazing_border(batch_obj,b,high,-width,width,8,72,key,depth,z)
        for side in (-1,1):
            lo,hi=(inner,width) if side>0 else (-width,-inner)
            glazing_border(batch_obj,a,b,lo,hi,103,5,key,depth,z)
    for side in (-1,1):
        for k,x,r,z in (("groove",.877,.004,.0008),("fog",.898,.0016,.0043),
                        ("dark",.989,.0017,-.0007)):
            conduit(frame if x<.96 else rimstrip,k,
                    [glass_point(t,x*side,z) for t in line(.031,.958,76)],r,8)
        for t in line(.045,.955,26):
            p=glass_point(t,side*.925,.0044)
            n=clear_normal(t,.925,side)
            rod(frame,"grey",p-n*.001,p+n*.00073,.00283,10)
    for t in (.037,.952):
        conduit(frame,"seal",[glass_point(t,u,.001) for u in line(-.877,.877,86)],.0043,9)
        v=t+(-.012 if t<.5 else .014)
        conduit(frame,"grey",[glass_point(v,u,.0046) for u in line(-.936,.936,86)],.0012,8)
        v=.005 if t<.5 else .995
        conduit(rimstrip,"groove",[glass_point(v,u,-.0004) for u in line(-.984,.984,86)],.0034,9)
    hoop=[]
    for u in line(-.895,.895,105):
        t=.405+.042*u*u
        hoop.append([glass_point(t+a,u,z) for a,z in ((-.014,-.007),(-.013,-.0021),
                    (.013,-.0021),(.014,-.007),(.013,-.032),(.012,-.037),
                    (-.012,-.037),(-.013,-.032))])
    grid(frame,"ink",hoop,True,True,reverse=True)
    for u in line(-.839,.839,23):
        t=.405+.042*u*u
        p=glass_point(t,u,-.037)
        n=clear_normal(t,abs(u),1 if u>=0 else -1)
        rod(frame,"grey",p+n*.001,p-n*.0017,.0042,9)
    for u in (-.878,.878):
        for t in (.154,.308,.68,.859):
            p=glass_point(t,u,-.024)
            block(frame,"dark",p,(.026,.062,.034),.004)
    # A pair of small exposed hinges supports the forward edge.
    for side in (-1,1):
        p=glass_point(.032,.25*side,-.022)
        a=vec((side*.091,2.179,2.714))
        b=vec((side*.091,2.184,2.611))
        cast_link(frame,"steel",b,a,X,.026,.022,.003)
        rod(frame,"silver",b-vec((.014,0.,0.)),b+vec((.014,0.,0.)),.011,26,.001)
        fixed=vec((side*.124,2.226,2.661))
        block(rimstrip,"dark",fixed,(.026,.157,.213),.011,steps=4)
        d=vec((side,0.,0.))
        for angle in (0.,.275,.552):
            c=vec((side*.136,1.932+.252*math.cos(angle)+.206*math.sin(angle),
                   2.817+.252*math.sin(angle)-.206*math.cos(angle)))
            bright_bolt(rimstrip,c,d,.013,"silver","dark")
        rod(rimstrip,"steel",(side*.136,2.145,2.599),(side*.136,2.34,2.584),
            .019,21,.003)
        cast_link(frame,"dark",a,p,X,.027,.016,.003)
        rod(frame,"silver",a-vec((.013,0.,0.)),a+vec((.013,0.,0.)),.008,18,.001)
        # Flared lower hinge cheeks and a shallow press-formed inner rib.
        cheek=((2.179,2.626),(2.163,2.719),(2.186,2.802),(2.211,2.826),
               (2.291,2.835),(2.312,2.812),(2.272,2.747),(2.219,2.649))
        panel(frame,"dark",[(side*.085,y,z) for y,z in cheek],d,.034,.005)
        shape=((2.199,2.681),(2.178,2.733),(2.205,2.797),
               (2.259,2.801),(2.243,2.761))
        panel(frame,"groove",[(side*.087,y,z) for y,z in shape],d,.003,.0008)
        rim=[vec((side*.088,y,z)) for y,z in shape]
        conduit(frame,"steel",rim,.0029,10,False,True)
        for y,z in ((2.189,2.753),(2.238,2.78),(2.21,2.719)):
            bright_bolt(frame,(side*.092,y,z),d,.0062,"silver","groove")
        for r,t0,t1,z in ((.208,.0,.438,.115),(.217,.22,.539,.124)):
            path=[]
            for t in line(t0,t1,18):
                path.append((side*z,1.932+.252*math.cos(t)+r*math.sin(t),
                            2.817+.252*math.sin(t)-r*math.cos(t)))
            conduit(rimstrip,"steel",path,.0069,12)
        # Thin catches and wiring lie just inboard of the side rail.
        rail=[]
        for t in line(.162,.934,62):
            rail.append(glass_point(t,side*.862,-.023))
        conduit(frame,"seal",rail,.0042,11)
        for j in (0,14,23,37,51,61):
            a=rail[j]
            b=glass_point(.162+.772*j/62,side*.909,-.015)
            cast_link(frame,"dark",a,b,Y,.011,.009,.0011)
            bright_bolt(frame,a,-d,.0048,"steel","groove")
    rod(frame,"steel",(-.079,2.236,2.754),(.079,2.236,2.754),.017,33,.0021)
    rod(frame,"dark",(-.036,2.236,2.754),(.036,2.236,2.754),.023,33,.0017)
    # The narrow band behind the bubble can be seen from above when open.
    rows=[]
    for x in line(-.841,.841,64):
        radius=.923+.019*abs(x)**1.88
        rows.append([glass_point(t,x,z) for t,z in (
            (radius,-.009),(radius+.002,-.006),(.958,-.0028),
            (.969,-.007),(.969,-.017),(.95,-.018),(radius,-.013))])
    grid(frame,"seal",rows,True,True,reverse=True)
    for u in line(-.816,.816,29):
        direction=clear_normal(.96,abs(u),1 if u>=0 else -1)
        q=glass_point(.946,u,-.019)
        bright_bolt(frame,q,-direction,.0042,"grey","ink")
    for side in (-1,1):
        for v in (.916,.941):
            conduit(frame,"belt",[glass_point(t,v*side,.0042) for t in line(.048,.944,96)],.0011,7)
        conduit(frame,"seal",[glass_point(t,.953*side,-.011) for t in line(.114,.976,97)],
                [.0025+.0045*ease(.083,.257,t) for t in line(.114,.976,97)],12)
        conduit(rimstrip,"seal",[glass_point(t,.989*side,-.0093)
                for t in line(.004,.996,121)],
                [.0035+.0053*ease(.083,.257,t) for t in line(.004,.996,121)],12)
        for t in (.194,.37,.564,.729,.889):
            p=glass_point(t,.919*side,-.025)
            n=clear_normal(t,.919,side)
            block(frame,"groove",p,(.031,.06,.013),.004,n,X)
            rod(frame,"silver",p-n*.007,p-n*.009,.0067,13,.0011)
    conduit(frame,"seal",[glass_point(.981,v,-.012)
            for v in line(-.953,.953,96)],.012,11)
    # Cushion and lip around the entire opening. A second return below
    # the seals keeps the closed hood opaque along its panel gaps.
    for side in (-1,1):
        corners=[]
        for t in line(.005,.995,97):
            # Keep the rolled sill's projected width positive through
            # the front quarter where the projected glass turns away.
            a=glass_point(t+.0001,.985*side)-glass_point(t-.0001,.985*side)
            d=vec((side*a.y,-side*a.x,0.)).normalized()
            p=glass_point(t,.987*side,-.001)
            path=[]
            for offset,depth in ((-.0022,.029),(-.0022,.0038),(-.0016,.0012),
                             (.0011,.0012),(.002,.004),(.002,.029)):
                path.append(p+d*offset-vec((0.,0.,depth)))
            corners.append(path)
        grid(rimstrip,["seal","dark","belt","seal","seal","seal"]*(len(corners)-1),
             corners,True,True,reverse=side<0)
        gasket=[]
        for t in line(.024,.986,109):
            x,y,z=glass_point(t,.98*side,-.001)
            k=ease(.065,.271,t)*ease(.996,.888,t)
            h=.021*k
            gasket.append([vec((x+side*(shift+.0087),y,z+dz)) for shift,dz in (
                (-.0021,-.019),(-.001,h),(.001,h+.001),(.0042,h-.001),(.006,-.019))])
        grid(rimstrip,["seal","seal","seal","belt","belt"]*(len(gasket)-1),gasket,True,True,reverse=side<0)
    for t,sign in ((.005,1.),(.995,-1.)):
        widths=line(-.959,.959,101)
        rows=[]
        for a,h in ((.0,.0),(.003,-.002),(.006,-.009),(.007,-.04)):
            rows.append([glass_point(t+sign*a,u,-.004)+vec((0.,0.,h))
                        for u in widths])
        grid(rimstrip,["belt","dark","seal"],rows,reverse=sign<0)
        # The black rubber return is visible beneath the closed seam.
        if sign<0:
            lip=[]
            for u in line(-.646,.646,87):
                lip.append([glass_point(t1,u,d) for t1,d in ((.993,-.028),
                            (.981,-.036),(.961,-.042),(.961,-.052),(.994,-.051))])
            grid(rimstrip,"seal",lip,True,True)
    flush(rimstrip)
    flush(frame)


def airframe(root):
    colours(root)
    forebody(root)
    apron(root)
    breathing(root)
    canopy(root)


# Assembly: superstructure
def afterbody(root):
    s=batch(root,"upper_fairings")
    t=batch(root,"lower_fairings")
    for side in (-1,1):
        for panel,n in ((0,23),(1,71),(2,47)):
            ys=intervals([11.86,12.59,13.65,14.857],.041)
            cross=line(0.,1.,n)
            if panel==2:
                cross=sorted(cross+[.201/.809])
            start=len(ys)-1
            if panel==0:
                ys+=intervals([14.857,15.89,15.975],.023)[1:]
            if panel==2:
                ys+=intervals([14.857,15.119,15.916,17.081,17.216],.036)[1:]
            cuts=[]
            for face,part in ((1,s),(-1,t)):
                base=[aft_base(panel,u,face,side) for u in cross]
                rim=[heat_rail(panel,u,face,side) for u in cross]
                rows=[[aft_form(panel,u,face,side,y,p,q) for u,p,q in zip(cross,base,rim)]
                      for y in ys]
                grid(part,"alloy",rows,reverse=face*side<0)
                cuts.append(rows[start:])
            if panel!=1:
                ridge_closure(t,side,panel,cuts[0],cuts[1])
    subtle_finish(s)
    subtle_finish(t,bias=.972)


def wings(root):
    for side in (-1,1):
        s=batch(root,"wing")
        wing_panel(s,side,1.856,6.,1,.021,.027)
        wing_panel(s,side,1.856,2.074,0)
        wing_panel(s,side,5.702,6.,0)
        wing_panel(s,side,1.856,2.126,2)
        wing_panel(s,side,5.34,6.,2)
        for start,end,front in ((1.856,2.074,True),(5.702,6.,True),
                                (1.856,2.126,False),(5.34,6.,False)):
            fixed_join(s,side,start,end,front)
        for end in (2.824,4.767):
            knuckle_fairing(s,side,end,False)
        for kind,a,b,degrees in (("lift",2.087,5.687,11.3),
                                 ("flap",2.137,3.887,-18.6),
                                 ("aileron",3.899,5.329,side*12.3)):
            pivot=wing_pivot(side,kind,a)
            axis=wing_pivot(side,kind,b)-pivot
            # Pose the common droop visible in photographs of 64062,
            # then the differential action on the outer panels. Show the
            # two movements in succession before opening the canopy.
            drop=[0.,0.,.188,1.,.307,1.,.439,0.,.673,0.,.889,1.,1.,1.]
            if kind=="aileron":
                carrier=joint(root,"outer_droop",pivot,"flap",axis,-18.6*side)
                carrier["sequence"]=drop
                node=joint(carrier,kind+"_knuckle",pivot,kind,axis,side*degrees)
                node["sequence"]=[0.,0.,.439,0.,.51,1.,.59,1.,.674,0.,1.,0.]
            else:
                motion="leadingEdge" if kind=="lift" else kind
                node=joint(root,kind+"_knuckle",pivot,motion,axis,side*degrees)
                node["sequence"]=drop if kind=="flap" else [
                    0.,0.,.191,.35,.311,.35,.491,1.,.627,1.,.886,.39,1.,.39]
            active=batch(node,kind+"_panel")
            if kind=="lift":
                wing_panel(active,side,a,b,0,0.,.013)
            else:
                wing_panel(active,side,a,b,2,.022,0.)
                knuckle_fairing(active,side,2.824 if kind=="flap" else 4.767,True)
            root_cove(s,side,a,b,kind)
            movable_inset(active,side,kind,a,b)
            subtle_finish(active)
        subtle_finish(s)


def fins(root):
    pedestal=batch(root,"fin_fairing")
    for side in (-1,1):
        tail_base(pedestal,side)
        tail_shoulder(pedestal,side)
        s=batch(root,"vertical_fin")
        fin_rib(s,side,47,intervals([2.023,2.302,2.496],.025),"foot")
        fin_rib(s,side,38,intervals([2.496,3.19,4.191],.026),"wall")
        fin_rib(s,side,47,intervals([4.191,4.278,4.55],.017),"cap")
        center=vec((side*(1.628+.47359*.256),14.378,2.496))
        axis=vec((side*.47359,.476,1.))
        node=joint(root,"rudder_hinge",center,"rudder",axis,9.25)
        node["sequence"]=[0.,0.,.341,0.,.492,1.,.578,1.,.767,0.,1.,0.]
        move=batch(node,"rudder")
        fin_rib(move,side,18,intervals([2.51,3.41,4.108,4.178],.027),"rudder")
        for i in range(9):
            p=center+axis*(.003+i*.187)
            q=p+axis*.182
            n=vec((0.,-.009,0.))
            rod(s,"dark",p+n,q+n,.015,17,.0014)
        subtle_finish(s,bias=.959)
        # Fine trailing whisker on the moving edge.
        for z in (4.017,3.871):
            a,b,c=fin_y(z)
            p=fin_point(side,1,c-.014,z)
            q=p+vec((-.009*side,.014,-.058))
            rod(move,"grey",p,q,.0029,9,.0004)
        subtle_finish(move,bias=.962)
    subtle_finish(pedestal)


def tailplanes(root):
    attach=batch(root,"tail_pins")
    for side in (-1,1):
        root_point=vec((side*1.888,15.24,1.866))
        node=joint(root,"tail_hinge",root_point,"elevator",X,-28.4)
        node["sequence"]=[0.,0.,.309,0.,.563,.255,.901,1.,1.,1.]
        s=batch(node,"elevator")
        rows=[]
        keys=[]
        xs=intervals([1.912,3.689,4.216],.039)
        stops=sorted(line(0.,1.,57)+[.00084,.0023,.0049,.0091,.022,.99,.997])
        count=len(stops)
        for x in xs:
            a,b=tail_y(x)
            row=[]
            for face in (1,-1):
                ts=reversed(stops) if face<0. else stops
                row.extend(tail_point(side,face,x,lerp(a,b,t)) for t in ts)
            rows.append(row)
            if x!=xs[0]:
                colors=["alloy" if .071<t<.936 else "wing" for t in stops[:-1]]
                keys.extend(colors+["grey"]+list(reversed(colors))+["cap"])
        grid(s,keys,rows,True,False,reverse=side>0)
        for j in (0,-1):
            grid(s,"lid",[rows[j][:count],list(reversed(rows[j][count:]))],
                 reverse=(side>0)!=(j==0),smooth=False)
        v=vec((side,0.,0.))
        # Hidden spindle extends from the root cheek into the turning
        # sleeve. The external rim covers the small radial clearance.
        revolve(attach,["grey","seal","seal","grey","seal","grey","grey","seal"],
                root_point,v,[(-.24,.047),(-.039,.047),(-.026,.062),(-.011,.062),
                (.012,.053),(.016,.049),(.017,.017),(.0227,.017),(.023,.015)],56)
        revolve(s,"seal",root_point,v,[(.019,.019),(.019,.041),(.02,.043),
                (.027,.045),(.097,.044),(.097,.032),(.056,.021),(.019,.019)],56,False)
        stabilator_markings(s,side)
        subtle_finish(s)
    flush(attach)


def outlets(root):
    for side in (-1,1):
        s=batch(root,"metal_collar")
        exit_collar(s,side)
        flush(s)
        s=batch(root,"petals")
        finish=batch(root,"petal_seals")
        for i in range(24):
            exit_blade(s,side,i)
            collar_strap(finish,side,i)
        metal_tint(s)
        flush(finish)
        throat=batch(root,"exhaust")
        envelope=[]
        for t in line(.0,.99,32):
            ring=[]
            for i in range(24):
                for u in line(-1.,1.,10)[:-1]:
                    ring.append(iris_point(side,i,u,t,-.014))
            envelope.append(ring)
        grid(throat,"deep_metal",envelope,True)
        grid(throat,"char",[envelope[-1],[iris_point(side,i,u,.983,-.041)
            for i in range(24) for u in line(-1.,1.,10)[:-1]]],True)
        center=(side*.715,14.611,nozzle_axis(14.611))
        revolve(throat,"slot",center,Y,[(.017,.421),(-.041,.424),(-.19,.407),
                (-.467,.399),(-.591,.373),(-.664,.319)],96,False)
        disk=[hot_point(side,13.993,a,.37) for a in line(0.,TAU,96)[:-1]]
        plate(throat,"slot",disk)
        for t in (-.511,-.435,-.313,-.209,-.105):
            r=.391+.023*t
            revolve(throat,"deep_metal",center,Y,[(t+.014,r+.019),(t+.01,r),(t+.004,r),
                    (t,r+.02)],92,False)
        flush(throat)


def superstructure(root):
    afterbody(root)
    wings(root)
    fins(root)
    tailplanes(root)
    outlets(root)


# Assembly: nose_running_gear
def wheel_rim(s,c,r,w,main):
    # Formed aluminium well with separate retaining lip and axle seat.
    h=.5*w
    rod(s,"steel",c-vec(X)*h*.646,c+vec(X)*h*.646,r*.601,92,.006)
    radial=[(.577,.612),(.7,.614),(.771,.625),(.798,.638),
            (.811,.638),(.833,.622),(.835,.61),(.823,.596),(.792,.588),
            (.773,.583),(.777,.559),(.781,.548),(.775,.53),
            (.753,.507),(.749,.473),(.72,.445)]
    keys=["char","hub","cast","silver","silver","hub","cast","cast",
          "grey","hub","hub","cast","hub","hub","steel"]
    for side in (-1,1):
        d=vec((side,0.,0.))
        slots=keys if not main or side>0 else [
            "steel" if j>7 else key for j,key in enumerate(keys)]
        revolve(s,slots,c,d,[(a*h,b*r) for a,b in radial],112,False)
        if main and side>0:
            cap=[(.717,.46),(.731,.434),(.807,.434),(.838,.42),(.901,.415),
                 (.917,.398),(.962,.36),(.976,.306),(.979,.239),(.964,.23),
                 (.945,.219),(.945,.201),(.951,.199),(.951,.192)]
            tones=["char","cast","hub","cast","hub","hub","hub","hub","cast",
                   "hub","silver","cast","silver"]
            revolve(s,tones,c,d,[(a*h,b*r)for a,b in cap],96,False)
            rod(s,"charcoal",c+d*h*.818,c+d*h*.95,.198*r,96,.004)
            # The small circular cover shows staggered rows of openings.
            for row in range(-6,7):
                for j in range(-6,7):
                    y=(j+.5*(row%2))*.0122
                    z=row*.01056
                    if y*y+z*z<.0685**2:
                        p=c+d*(h*.95)+vec((0.,y,z))
                        revolve(s,["cast","hub","fastener","deep_metal"],p,d,
                                [(-.0005,.00608),(.0012,.00548),(.00167,.00496),
                                 (.00181,.00433),(.00089,.00387)],9,False)
            for j in range(6):
                t=(j+.195)*PI/3
                n=vec((0.,math.sin(t),math.cos(t)))
                p=c+d*(h*.892)+n*(r*.424)
                cast_link(s,"hub",p+.016*n,p-.016*n,d,.014,.018,.002)
                bright_bolt(s,p+.009*d,d,.0068,"fastener","steel")
                p=c+d*(h*.806)+n*(r*.548)
                rod(s,"steel",p-d*.008,p+d*.004,.006,10)
        elif not main:
            dish=[(.718,.455),(.703,.443),(.691,.416),(.666,.366),
                  (.683,.263),(.716,.216),(.789,.202),(.799,.184),
                  (.805,.176),(.856,.172),(.889,.162),(.886,.123)]
            tones=["cast","cast","hub","hub","hub","cast","hub","steel",
                   "steel","fastener","steel"]
            revolve(s,tones,c,d,[(a*h,b*r)for a,b in dish],92,False)
            for j in range(6):
                q=(j+.427)*PI/3
                p=c+d*(h*.702)+vec((0.,r*.389*math.sin(q),r*.389*math.cos(q)))
                revolve(s,"cast",p,d,[(-.004,.015),(.002,.016),(.0045,.011)],18)
                rod(s,"fastener",p+d*.004,p+d*.008,.009,6,.001,False)
                rod(s,"steel",p+d*.0079,p+d*.009,.0048,10)
        else:
            back=[(.655,.469),(.697,.449),(.747,.43),(.796,.418),(.894,.391),
                  (.912,.37),(.905,.344),(.937,.319),(.94,.23),(.976,.221)]
            revolve(s,["steel","fastener","nickel","char","steel","steel",
                       "cast","steel","steel"],c,d,[(a*h,b*r)for a,b in back],93)
            for j in range(10):
                t=TAU*(j+.4)/10.
                n=vec((0.,math.sin(t),math.cos(t)))
                p=c+d*h*.927+n*r*.367
                block(s,"cast",p,(.053,.049,.043),.009,d,n,3)
                rod(s,"steel",p-.013*d,p+.024*d,.013,24,.0012)
                bright_bolt(s,p+d*.025,d,.011,"fastener","char")
            rod(s,"steel",c+d*.116,c+d*.205,.079,51,.004)
            rod(s,"cast",c+d*.17,c+d*.211,.065,42,.003)


def red_index(s,c,h,r):
    for i in range(6):
        t=(i+.554)*PI/3
        n=vec((0.,math.sin(t),math.cos(t)))
        v=vec(X).cross(n)
        stripe=[]
        for a,b in ((.834,.641),(.893,.676),(.958,.75),(.968,.815),
                    (.944,.855),(.894,.913)):
            p=c+n*b*r+vec(X)*(h*a+.00079)
            stripe.append([p+.003*v,p-.003*v])
        grid(s,"scarlet",stripe)
    for k in (.21,3.53):
        n=vec((0.,math.sin(k),math.cos(k)))
        v=vec(X).cross(n)
        center=c+n*(r*.789)+vec(X)*(h*.963)
        conduit(s,"scarlet",[center+.019*(math.cos(a)*n+math.sin(a)*v)
                              for a in line(.0,TAU,26)[:-1]],.0034,9,True,True)


def wheels(root):
    for main,c,r,w in ((True,vec((1.834,10.751,.407)),.419,.309),
                      (False,vec((0.,5.544,.287)),.296,.176)):
        key="main" if main else "nose"
        disc=batch(root,key+"_wheel",c)
        tyre=batch(root,key+"_tyre",c)
        wheel_tyre(tyre,c,r,w,3,156 if main else 128)
        wheel_rim(disc,c,r,w,main)
        if main:
            red_index(tyre,c,w*.5,r)
        for part in (disc,tyre):
            obj=flush(part)
            if main:
                other=put(root,part["name"],obj.data,(-c.x,c.y,c.z))
                other.rotation_euler.z=PI


def cast_yoke(s):
    # Rounded forged fork. The cross section turns with the crown,
    # widening where it seats the nose wheel axle.
    outline=[]
    stops=[(.125,.278,.048,.024),(.127,.305,.049,.023),
           (.129,.329,.034,.018),(.132,.406,.032,.0167),
           (.135,.518,.036,.0165),(.136,.566,.039,.017)]
    for x,z,w,h in stops:
        outline.append((-x,z,w,h,0.))
    for angle in line(.021,PI*.5,18):
        outline.append((-.051-.085*math.cos(angle),.569+.071*math.sin(angle),
                        .041,.018+.005*math.sin(angle),angle))
    outline.extend([(0.,.641,.047,.024,PI*.5)] +
                   [(-x,z,w,h,PI-a) for x,z,w,h,a in reversed(outline)])
    rows=[]
    for x,z,w,h,theta in outline:
        n=vec((-math.cos(theta),0.,math.sin(theta)))
        d=vec(Y)
        c=vec((x,5.544+.015*math.sin(theta),z))
        row=[]
        for i,(xsign,ysign) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            o=c+n*((h-.006)*ysign)+d*((w-.006)*xsign)
            for angle in line(i*PI/2,(i+1)*PI/2,5):
                row.append(o+.006*(math.cos(angle)*d+math.sin(angle)*n))
        rows.append(row)
    grid(s,"hub",rows,True,True)
    c=vec((0.,5.544,.287))
    for side in (-1,1):
        d=vec((side,0.,0.))
        revolve(s,["steel","fastener","cast","hub","hub","cast","silver","steel"],
                c,d,[(.063,.032),(.08,.034),(.087,.041),(.102,.041),(.113,.048),
                     (.139,.049),(.149,.042),(.15,.039),(.151,.03)],54)
        rod(s,"steel",c+.15*d,c+.158*d,.029,12,.0017,False)
        rod(s,"fastener",c+.155*d,c+.162*d,.022,36,.0024)
        rod(s,"steel",c+.161*d,c+.164*d,.0167,6,.001,False)
        points=[(side*x,y,z) for x,y,z in ((.141,5.535,.329),(.146,5.509,.477),
                                             (.153,5.504,.525),(.151,5.514,.58))]
        conduit(s,"cast",curved(points,24),.0039,9)


def optical_panel(s):
    # Twelve reflector bowls inside the single lamp on the nose strut.
    axis=vec((0.,-1.,-.069)).normalized()
    c=vec((-.017,5.301,.916))
    up=vec((0.,-.069,1.)).normalized()
    cast_link(s,"cast",(-.016,5.524,.936),(-.016,5.322,.936),X,.055,.055)
    block(s,"steel",c,(.126,.155,.073),.012,axis,X,5)
    block(s,"hub",c+axis*.034,(.127,.157,.026),.008,axis,X,4)
    block(s,"steel",c+axis*.047,(.118,.146,.007),.003,axis,X,3)
    for ix in (-1,0,1):
        for iz in (-1.5,-.5,.5,1.5):
            p=c+vec(X)*(.036*ix)+up*(iz*.035)+axis*.05
            revolve(s,["silver","silver","chrome","cast","landing","silver","landing"],
                    p,axis,[(-.006,.0175),(.0009,.0175),(.0022,.0167),
                            (.0026,.0158),(.002,.0153),(.0008,.0126),
                            (.0005,.0086),(.0023,.0069)],29)
            rod(s,"landing",p+axis*.001,p+axis*.003,.0042,18,.001)
    for dx in (-.054,.054):
        for dz in (-.069,.069):
            bright_bolt(s,c+vec(X)*dx+up*dz+axis*.051,axis,.0027,"silver","steel")
    for i in (-1,1):
        hose(s,"cable",[(.018*i,5.335,.883),(.043*i,5.45,.878),
                         (.074*i,5.5,.968),(.047*i,5.528,1.011)],.0055)


def nose_leg(root):
    s=batch(root,"nose_strut")
    cast_yoke(s)
    start=vec((0.,5.557,.64))
    up=vec((0.,.083,1.)).normalized()
    # Main piston and telescoping chrome sleeve, lock collars and scissor.
    revolve(s,["hub","cast","fastener","chrome","steel","cast","hub","hub","cast",
               "hub","cast","hub","cast","fastener","cast","cast"],start,up,[
               (-.006,.048),(.022,.055),(.031,.051),(.032,.047),
               (.227,.047),(.227,.055),(.231,.059),(.239,.059),
               (.241,.056),(.318,.056),(.327,.064),(.367,.064),(.375,.069),
               (.555,.068),(.578,.067),(.598,.075),(.981,.075)],50)
    for z,r,k in ((.244,.061,"cast"),(.289,.058,"silver"),(.349,.067,"hub"),
                  (.395,.072,"steel"),(.413,.078,"silver"),(.5,.071,"hub"),
                  (.687,.083,"silver"),(.812,.081,"cast")):
        strut_band(s,start+up*z,up,r,k)
    c=vec((0.,5.602,.971))
    for sign in (-1,1):
        x=sign*.034
        cast_link(s,"cast",(x,5.59,.653),(x,5.749,.765),X,.038,.017,.003)
        cast_link(s,"cast",(x,5.749,.765),(x,5.621,.966),X,.047,.019,.003)
        cast_link(s,"hub",(x,5.607,.967),(x,5.473,1.042),X,.074,.021)
        rod(s,"hub",(x,5.707,.722),(x,5.701,.864),.012,14,.002)
        block(s,"hub",c+vec((.031*sign,.012,.004)),(.081,.091,.112),.011,up,X,4)
        d=vec((sign,0.,0.))
        for y,z,r in ((5.603,.974,.022),(5.644,.963,.011),(5.579,.945,.009)):
            p=vec((.075*sign,y,z))
            bright_bolt(s,p,d,r,"hub","steel")
        hose(s,"cable",[(sign*.052,5.612,1.019),(sign*.096,5.704,1.021),
                        (sign*.111,5.705,1.2),(sign*.052,5.608,1.276)],.0065)
    rod(s,"silver",(-.061,5.749,.765),(.061,5.749,.765),.015,24,.002)
    cast_link(s,"cast",(-.064,5.641,1.119),(-.064,5.832,1.244),X,.068,.039,.0041)
    cast_link(s,"cast",(-.064,5.832,1.244),(-.064,5.81,1.571),X,.072,.044,.0041)
    rod(s,"hub",(-.158,5.671,1.144),(.158,5.671,1.144),.057,37,.003)
    for side in (-1,1):
        a=(.116*side,5.671,1.144)
        b=(.194*side,5.317,1.302)
        c=(.213*side,5.046,1.626)
        cast_link(s,"cast",a,b,X,.053,.043,.005)
        cast_link(s,"cast",c,b,X,.067,.049,.005)
        rod(s,"silver",a,c,.016,22,.003)
        rod(s,"hub",b,c,.021,26,.003)
        bright_bolt(s,(.218*side,b[1],b[2]),(.1*side,0.,0.),.016,"silver","steel")
    optical_panel(s)
    flush(s,crease=39)


def nose_door_edge(side,u,v):
    # Serrated leading and retreating edges, narrow black elastomer surround.
    a,b=spline(((0.,3.731,5.864),(.257,3.757,5.876),(.478,3.724,5.823),
                (.68,3.817,5.858),(.787,3.797,5.819),(1.,3.801,5.728)),v)
    y=lerp(a,b,u)
    x=lerp(.449,.407,u)-.039*v+.015*math.sin(PI*v)
    z=lerp(1.525,1.352,u)-lerp(.312,.297,u)*v-.018*math.sin(PI*u)
    return vec((x*side,y,z))


def nose_door(s,side):
    us=line(.0,1.,28)
    vs=[0.,.049,.251,.262,.469,.48,.678,.694,.785,.798,.939,1.]
    n=vec((side,0.,-.125)).normalized()
    side_a=[[nose_door_edge(side,u,v) for v in vs] for u in us]
    side_b=[[p-n*.023 for p in row] for row in side_a]
    grid(s,"lid",side_a,reverse=side<0)
    grid(s,"primer",side_b,reverse=side>0)
    for j in (0,-1):
        grid(s,"seal",[side_a[j],side_b[j]],reverse=(side<0)!=(j==0))
        a=[row[j] for row in side_a]
        b=[row[j] for row in side_b]
        grid(s,"seal",[a,b],reverse=(side<0)!=(j!=0))
    for t,u,v,key in ((.036,.015,.982,"hub"),(.966,.045,.967,"cast")):
        conduit(s,key,[nose_door_edge(side,f,t)-n*.0223 for f in line(u,v,24)],.007,10)
    for u in (.062,.423,.724,.941):
        a=nose_door_edge(side,u,.15)-n*.035
        y=a.y
        b=skin_uv("keel",side,(y,.177))+vec((0.,0.,.021))
        hinge_bracket(s,a,b,side,.051)
        for k in (.176,.815):
            p=nose_door_edge(side,u,k)-n*.023
            block(s,"hub",p,(.024,.058,.03),.006,n,Y,2)
            bright_bolt(s,p-n*.017,-n,.0071,"silver","steel")
    for i in range(36):
        for v in (.091,.916):
            p=nose_door_edge(side,.054+.026*i,v)-n*.023
            rod(s,"silver",p+n*.001,p-n*.0014,.0034,9)
    for v in (.897,.082):
        conduit(s,"grey",[nose_door_edge(side,t,v)-n*.023
                           for t in line(.027,.969,29)],.0011,6)


def nose_well(root):
    s=batch(root,"nose_well")
    lid=batch(root,"nose_doors")
    ys=intervals([3.718,4.285,5.319,5.878],.041)
    for side in (-1,1):
        nose_door(lid,side)
        p=[skin_uv("keel",side,(y,0.)) for y in ys]
        q=[vec((side*.267,y,1.922)) for y in ys]
        grid(s,"primer",[[a.lerp(b,t) for a,b in zip(p,q)] for t in line(0.,1.,7)],
             reverse=side>0)
        conduit(s,"seal",p,.007,9)
        conduit(s,"cast",[a+vec((-.016*side,0.,.026)) for a in p],.009,11)
        for y in (3.802,4.228,4.751,5.079,5.431,5.777):
            a=skin_uv("keel",side,(y,.052))
            b=vec((side*.249,y,1.921))
            cast_link(s,"cast",a,b,Y,.032,.025,.0032)
            cast_link(s,"hub",b,(-side*.002,y,1.898),Y,.043,.022,.0032)
        for u in (.34,.63):
            p=vec((side*.222,lerp(3.718,5.878,u),1.744))
            block(s,"cast",p,(.092,.283,.113),.009)
            block(s,"steel",p-vec((side*.047,0.,0.)),(.016,.238,.097),.003)
            for t in (-1,0,1):
                d=vec((-side,0.,0.))
                rod(s,"silver",p+d*.045+vec(Y)*t*.071,p+d*.068+vec(Y)*t*.071,.021,17,.002)
        primer_loom(s,[(side*.237,3.718,1.617),(side*.319,4.632,1.655)],
                    [(side*.184,5.412,1.612),(side*.147,5.869,1.806)],(0.,0.,.024))
        for i in range(8):
            z=1.51+.027*i
            rod(s,"cast",(side*.116,5.181,z),(side*.116,5.496,z),.013,13,.002)
    for y in (3.718,5.878):
        edge=[skin_uv("keel",1,(y,u)) for u in line(0.,1.,14)]
        edge.extend(vec((-p.x,y,p.z)) for p in reversed(edge[:-1]))
        grid(s,"primer",[edge,[vec((p.x*.267/edge[0].x,y,1.922)) for p in edge]],
             reverse=y>4.)
    block(s,"primer",(0.,4.79,1.932),(.574,2.21,.023),.007)
    for x in (-.134,.134):
        block(s,"cast",(x,4.487,1.754),(.187,.578,.087),.011)
        for i in range(9):
            block(s,"silver",(x,4.279+i*.048,1.712),(.132,.02,.009),.003)
    for a,b,r,k in ((3.793,4.417,.053,"cast"),(4.405,4.912,.034,"chrome"),
                    (4.589,5.133,.047,"hub")):
        rod(s,k,(0.,a,1.709),(0.,b,1.709),r,28,.004)
    rod(s,"silver",(-.27,5.046,1.626),(.27,5.046,1.626),.039,27,.002)
    rod(s,"cast",(-.279,5.671,1.619),(.279,5.671,1.619),.058,36,.002)
    flush(s)
    flush(lid)


def nose_running_gear(root):
    wheels(root)
    nose_leg(root)
    nose_well(root)


# Assembly: main_running_gear
def main_axle(s,side):
    # The port and starboard legs face the same way. The bright front
    # torque link and dark rear brake scissor are intentionally different.
    d=vec((side,0.,0.))
    c=vec((1.564*side,10.746,.407))
    up=vec((side*.011,-.021,1.)).normalized()
    rod(s,"steel",c-d*.035,c+d*.181,.067,43,.006)
    revolve(s,["cast","cast","hub","hub","cast","silver"],c,d,
            [(-.09,.044),(-.076,.059),(-.021,.069),(.041,.069),
             (.049,.062),(.078,.065),(.117,.07)],39)
    revolve(s,["cast","hub","hub","cast","cast","steel","chrome","silver",
               "cast","hub","cast","hub","hub","cast","cast","hub","cast",
               "silver","cast","hub","cast"],c,up,[
            (-.077,.058),(-.069,.07),(-.065,.075),(.036,.075),(.062,.072),
            (.067,.067),(.068,.055),(.201,.055),(.205,.073),(.21,.079),
            (.237,.079),(.241,.074),(.392,.074),(.428,.082),(.457,.092),
            (.521,.092),(.546,.084),(.623,.085),(.763,.085),(.83,.078),
            (1.336,.078),(1.501,.089)],48)
    for h,r,k,t in ((.041,.076,"hub",.01),(.013,.078,"cast",.008),(.219,.081,"cast",.012),
                    (.398,.082,"steel",.019),(.48,.096,"hub",.014),(.551,.087,"cast",.024),
                    (.7,.088,"cast",.034),(.808,.088,"silver",.02),(.879,.083,"steel",.019),
                    (1.039,.083,"cast",.028),(1.251,.087,"silver",.021)):
        strut_band(s,c+up*h,up,r,k,t)
    for h in (.405,.738,.886):
        for w in (d,-d):
            block(s,"scarlet",c+up*h+w*.083,(.024,.01,.007),.0011,w,up,2)
    diff=vec((0.,.156,.079))
    key=c+diff
    lock=key+vec((0.,.121,.122))
    for i in (-1,1):
        v=i*d*.049
        cast_link(s,"steel",key+v*.791,lock+v*.524,d,.065,.025)
        cast_link(s,"steel",lock+v*.524,c+v+vec((0.,.055,.309)),d,.071,.026)
        cast_link(s,"cast",key+v*.791,c+v+vec((0.,.036,-.016)),d,.049,.024)
        plate_a=vec((1.535*side,10.63,.942))+d*i*.051
        top=c+up*.571+d*i*.051
        cast_link(s,"cast",plate_a,top,d,.081,.021)
        bright_bolt(s,plate_a+d*i*.014,d*i,.017,"silver","steel")
        cast_link(s,"hub",plate_a,(1.558*side+i*.04,10.332,1.693),d,.042,.041)
    rod(s,"steel",lock-d*.072,lock+d*.072,.021,20,.002)
    rod(s,"steel",key-d*.051,key+d*.052,.018,19,.002)
    for z in (.884,.977):
        p=vec((1.553*side,10.733,z))
        cast_link(s,"hub",p,p+vec((0.,.149,.0)),d,.046,.065)
    rod(s,"cast",(1.553*side,10.875,.847),(1.553*side,10.875,1.021),.024,29,.002)
    rod(s,"silver",(1.553*side,10.875,.842),(1.553*side,10.875,.927),.026,31,.002)
    for j in (-1,1):
        p=c+vec((0.,.046,-.051))
        a=p+vec((side*j*.03,.027,.012))
        b=lock+vec((side*j*.041,.027,-.01))
        hose(s,"cable",[a,a+vec((0.,.195,-.19)),b+vec((0.,.099,-.07)),b],.0068)
        f=vec((side*(1.498+j*.016),10.785,.933))
        hose(s,"cable",[b,b+vec((-.086*side,.012,.052)),f+vec((-.051*side,.157,-.017)),f],.0081)
    for i in range(3):
        t=.017*i
        p=vec((side*(1.507+t),10.826,.945))
        q=vec((side*(1.49+t),10.814,1.362))
        r=vec((side*(1.498+t),10.948,1.762))
        for a,b in ((p,q),(q,r)):
            hose(s,"cable",[a,a+vec((-.03*side,.055,.101)),
                            b+vec((.011*side,-.014,-.105)),b],.0072)
    for z in (1.012,1.266,1.537):
        block(s,"fastener",(side*1.53,10.809,z),(.098,.051,.016),.004)
    for x,y,z,r in ((1.493,10.746,.469,.014),(1.485,10.732,.851,.021),
                    (1.47,10.722,1.108,.017),(1.489,10.72,1.301,.011)):
        bright_bolt(s,(side*x,y,z),-d,r,"hub","steel")


def main_legs(root):
    s=batch(root,"main_strut")
    for side in (-1,1):
        main_axle(s,side)
        a=(1.572*side,10.717,1.839)
        b=(.872*side,10.717,1.848)
        rod(s,"cast",a,b,.098,43,.009)
        rod(s,"steel",(1.478*side,10.717,1.839),(1.275*side,10.717,1.839),.114,41,.011)
        p=vec((1.575*side,10.728,1.407))
        q=vec((1.373*side,9.96,1.515))
        r=vec((1.103*side,9.312,1.814))
        axle=vec((side,0.,0.))
        for v in (-1,1):
            n=axle*v*.057
            cast_link(s,"cast",p+n,q+n*.5,axle,.069,.03,.004)
            cast_link(s,"hub",q+n*.5,r+n,axle,.073,.029,.005)
        rod(s,"silver",q-.08*axle,q+.08*axle,.025,29,.003)
        rod(s,"cast",q+vec((0.,.021,0.)),p+vec((0.,0.,.182)),.025,26,.004)
        rod(s,"chrome",p+vec((0.,0.,.173)),r,.019,26,.002)
    flush(s)


def rim_cycle(side):
    stops=intervals([0.,.13,.204,.365,.473,.638,.729,.88,1.],.043)
    top=[skin_uv("side",side,(y,side_cut(.0))) for y in line(8.828,10.98,48)[:-1]]
    edge=[wheel_edge(side,v,True) for v in stops[:-1]]
    foot=[skin_uv("side",side,(y,side_cut(1.))) for y in line(11.43,8.66,48)[:-1]]
    prow=[wheel_edge(side,v,False) for v in reversed(stops[1:])]
    return top+edge+foot+prow


def main_cavity(s,side):
    points=rim_cycle(side)
    inner=[vec((side*.858,.962*p.y+.372,1.73+(p.z-1.66)*.737)) for p in points]
    courses=[points,[],[],[],[],[],inner]
    for q,b in zip(points,inner):
        n=(q-b).normalized()
        courses[1].append(q-.017*n)
        courses[2].append(q-.047*n)
        for row,t in enumerate((.295,.631,.927)):
            courses[3+row].append(q.lerp(b,t))
    grid(s,["seal","silver","cast","primer","primer","cast"],courses,True,reverse=side>0)
    plate(s,"primer",inner,side>0)
    conduit(s,"hub",points,.0064,9,False,True)
    for y in (8.985,9.332,9.807,10.042,10.47,10.934):
        t=clamp((y-8.924)/2.05)
        c=(side*.91,y,1.749)
        block(s,"cast",c,(.096,.027,.475),.004)
        p=skin_uv("side",side,(y,side_cut(.997)))
        b=vec((side*.89,y,1.554-.065*t))
        cast_link(s,"cast",p+vec((0.,0.,.03)),b,Y,.026,.049,.003)
        if y<10.92:
            a=skin_uv("side",side,(y,side_cut(.004)))
            cast_link(s,"hub",a+vec((-.032*side,0.,-.027)),(side*.865,y,1.914),Y,.031,.043,.003)
    for i in range(3):
        y=9.236+i*.57
        p=vec((side*.983,y,1.743))
        block(s,"cast",p,(.109,.351,.215),.009)
        block(s,"primer",p+vec((.058*side,0.,0.)),(.012,.302,.122),.004)
        for j in range(3):
            center=p+vec((.052*side,.095*(j-1),.0))
            d=vec((side,0.,0.))
            rod(s,"silver",center,center+.036*d,.039,18,.004)
            rod(s,"fastener",center+.034*d,center+.054*d,.026,8,.001,False)
            hose(s,"cable",[center+.054*d,center+.187*d,center+vec((side*.117,.134,.158)),
                            center+vec((side*.092,.048,.221))],.0096)
        for j in (-1,1):
            block(s,"hub",(side*1.053,y+.114*j,1.861),(.128,.035,.068),.0053)
    for i in range(2):
        top=1.755+.143*i
        p=(1.256*side,8.83,top)
        q=(1.38*side,9.587,top-.066)
        r=(1.446*side,10.435,top-.041)
        end=(1.216*side,11.102,top)
        spans=((p,(1.396*side,8.978,top),(1.085*side,9.411,top),q),
               (q,(1.576*side,9.771,top),(1.216*side,10.131,top),r),
               (r,(1.553*side,10.762,top),(1.139*side,10.808,top),end))
        for a,b,c,d in spans:
            primer_loom(s,(a,b),(c,d),(.014*side,0.,.018),4 if i==0 else 3,.008)
    for u in (.126,.43,.895):
        p=wheel_edge(side,u,False)
        a=p+vec((side*-.063,.07,.012))
        b=a+vec((side*-.207,.004,.039))
        rod(s,"cast",a,b,.039,28,.002)
        rod(s,"silver",a,b*.26+.74*a,.042,28,.003)
        bright_bolt(s,a,(side,0.,0.),.023,"hub","steel")
    for y in (9.194,9.913,10.841):
        a=vec((side*1.162,y,1.835))
        b=vec((side*1.69,y,1.951))
        rod(s,"cast",a,b,.031,22,.0035)
        rod(s,"silver",b,b.lerp(a,.197),.041,25,.004)


def door_panel(side,u,v,front):
    # Two overlapping sapphire-grey panels with a stepped profile.
    flank=((0.,8.837,9.832,10.756),(.287,8.831,9.822,10.759),
           (.436,8.9,9.884,10.829),(.574,8.859,9.852,10.796),
           (.72,8.932,9.946,10.843),(.836,8.89,9.908,10.812),(1.,9.,9.973,10.86))
    a,b,c=spline(flank,v)
    if front:
        x=lerp(1.823,1.898,u)+v*(.285-.153*u)
        # The forward panel is folded, catching a highlight along its knee.
        x+=.096*min(v*1.763,(1.-v)*2.308)*(.984-.165*u)
        y=lerp(a,b,u)
        z=lerp(2.018,1.968,u)-v*.662
    else:
        x=lerp(1.863,1.829,u)+v*(.111-.09*u)
        x+=.022*math.sin(PI*v)
        y=lerp(b-.071,c,u)
        z=lerp(1.951,1.884,u)-v*(.697-.017*u)
    return vec((x*side,y,z))


def inner_cowl(s,side):
    # The neighbouring narrow door stands off the lower corner of the opening.
    y0=8.72
    rows=[]
    for t in line(0.,1.,16):
        y=y0+.718*t
        p=skin_uv("side",side,(y,side_cut(1.)))
        rows.append([p+vec((side*u*.12,.038*u,-u*.283)) for u in line(0.,1.,7)])
    grid(s,"lid",rows,reverse=side<0)
    rear=[[p-vec((side*.02,0.,.008)) for p in row] for row in rows]
    grid(s,"primer",rear,reverse=side>0)
    grid(s,"grey",[[row[-1]for row in rear],[row[-1]for row in rows]],reverse=side<0)
    for j in (0,-1):
        grid(s,"cast",[rows[j],rear[j]],reverse=(side>0)==(j==0))
    for j in (3,-4):
        a=rear[j][3]
        b=rows[j][0]+vec((side*-.053,0.,.031))
        hinge_bracket(s,a,b,side,.046)


def main_cowl(s,side,front):
    us=line(0.,1.,24)
    vs=[0.,.021,.196,.281,.296,.425,.438,.566,.589,.711,.727,.824,.845,.981,1.]
    rows=[[door_panel(side,u,v,front) for v in vs] for u in us]
    inner=[]
    n=vec((side,0.,.24 if front else .089)).normalized()
    for row in rows:
        inner.append([p-n*.026 for p in row])
    grid(s,"cap" if front else "lateral",rows,reverse=side<0)
    # Narrow pale inner return, dark structural strip and two latch tabs.
    line_a=[row[-1]+n*.0009 for row in rows]
    line_b=[row[-2]+n*.0009 for row in rows]
    grid(s,"seal",[line_b,line_a],reverse=side>0,smooth=False)
    lead=[rows[0][j]-n*.006 for j in range(len(vs))]
    conduit(s,"cast",lead,.0068,9)
    if front:
        base=door_panel(side,.035,.912,True)-n*.019
        q=vec((0.,-.058,.0))
        r=vec((0.,.0,-.034))
        path=[base+vec((0.,.027,0.)),base,base+q*.79,base+q*.913+r*.062,
              base+q*.981+r*.174,base+q+r*.309,base+q+r*.697,
              base+q*.981+r*.831,base+q*.913+r*.938,base+q*.79+r,base+r,
              base+r+vec((0.,.022,0.))]
        conduit(s,"hub",path,.0058,12)
        bright_bolt(s,base+q*.88+r*.11,n,.0065,"silver","cast")
        line_a=[door_panel(side,.005,v,front)+n*.0009 for v in vs]
        line_b=[door_panel(side,.024,v,front)+n*.0009 for v in vs]
        grid(s,"grey",[line_a,line_b],reverse=side<0)
    grid(s,"primer",inner,reverse=side>0)
    for j in (0,-1):
        grid(s,"seal",[rows[j],inner[j]],reverse=(side>0)==(j==0))
        grid(s,"grey",[[row[j]for row in rows],[row[j]for row in inner]],reverse=(side>0)==(j!=0))
    for u in (.145,.859):
        c=door_panel(side,u,.195,front)-n*.04
        a=skin_uv("side",side,(c.y,side_cut(.06)))+vec((-.089*side,0.,.055))
        hinge_bracket(s,c,a,side,.078)
        p=door_panel(side,u,.586,front)-n*.047
        top=door_panel(side,u,.943,front)-n*.041
        cast_link(s,"cast",c,top,Y,.047,.021,.003)
        block(s,"hub",p,(.085,.061,.052),.007,n,Y,3)
        anchor=vec((side*1.523,p.y,1.956))
        rod(s,"cast",p,anchor,.021,27,.002)
        rod(s,"silver",p.lerp(anchor,.63),anchor,.024,22,.002)
    for v in (.079,.693,.918):
        pts=[door_panel(side,t,v,front)-n*.0247 for t in line(.052,.949,17)]
        conduit(s,"cast",pts,.014,10)
    for i in range(17):
        for v in (.088,.951):
            p=door_panel(side,.065+.055*i,v,front)
            rod(s,"grey",p-.002*n,p+.00062*n,.0027,8)


def main_well(root):
    s=batch(root,"main_wells")
    lid=batch(root,"main_doors")
    for side in (-1,1):
        main_cavity(s,side)
        for front in (True,False):
            main_cowl(lid,side,front)
        # The little service flap visible in the Zhuhai port view is
        # absent on the starboard side of 64062 in the taxi close-up.
        if side>0:
            inner_cowl(lid,side)
    flush(s,crease=33)
    flush(lid,crease=27)


def main_running_gear(root):
    main_legs(root)
    main_well(root)


# Assembly: interior
def surround(root):
    s=batch(root,"cockpit_bowl")
    close=[]
    for u in line(.0,1.,34)[:-1]:
        close.append(clear_point(.0,u,1))
    for t in line(.0,1.,98)[:-1]:
        close.append(clear_point(t,1.,1))
    for u in line(1.,.0,34):
        close.append(clear_point(1.,u,1))
    close.extend(vec((-p.x,p.y,p.z)) for p in reversed(close[1:-1]))
    lips=[close]
    for shrink,h in ((.011,.017),(.028,.029),(.05,.035),(.052,.061),(.062,.119)):
        lips.append([vec((p.x*(1.-shrink),lerp(p.y,3.54,.16*shrink),p.z-h))
                     for p in close])
    lips.extend([[(p.x*f,lerp(p.y,3.523,t),z)for p in close]
                for f,t,z in ((.915,.026,2.47),(.902,.031,2.276),(.832,.04,1.975))])
    grid(s,["dark","seal","groove","console","coal","groove","glove","console"],
         lips,True)
    plate(s,"coal",lips[-1])
    conduit(s,"seal",lips[2],.0076,12,False,True)
    conduit(s,"grey",lips[3],.0036,9,False,True)
    conduit(s,"steel",lips[5],.004,9,False,True)
    for side in (-1,1):
        for i in range(18):
            y=2.594+.118*i
            x,z=rim(y,.0)
            c=vec((side*x*.949,y,z-.04))
            n=vec((-side,0.,.2)).normalized()
            if i in (3,8,11,15):
                block(s,"steel",c,(.017,.065,.057),.007,Z,X,2)
                for t in (-1,1):
                    rod(s,"silver",c+n*.01+vec(Y)*.021*t,c+n*.013+vec(Y)*.021*t,.009,13,.001)
            else:
                bright_bolt(s,c+n*.006,n,.0067,"fastener","seal")
        for y in (2.725,2.931,3.317,3.682,4.009,4.318):
            x,z=rim(y,.0)
            p=vec((side*x*.9,y,z-.128))
            q=p+vec((-.034*side,.012,-.378))
            cast_link(s,"console",p,q,Y,.034,.029,.0023)
        for t in (0.,.021):
            a=vec((side*.4,3.232,2.464+t))
            b=vec((side*.471,3.749,2.559+t))
            c=vec((side*.46,4.173,2.599+t))
            d=vec((side*.335,4.703,2.777+t))
            for u,v in ((a,b),(b,c),(c,d)):
                delta=(v-u)/3
                hose(s,"cable",[u,u+delta-vec(Z)*.117,v-delta-vec(Z)*.023,v],.007)
        v=vec((side,0.,0.))
        p=vec((side*.371,4.284,2.597))
        block(s,"console",p,(.112,.341,.114),.012)
        rod(s,"fastener",p-.031*vec(Y),p+.179*vec(Y),.036,26,.004)
        for j in (0,1,2):
            y=4.097+j*.092
            bright_bolt(s,(side*.318,y,2.601),-v,.0131,"silver","seal")
        # Rear pressure bulkhead, black padded shelf and small electrical boxes.
        block(s,"glove",(.222*side,4.678,2.714),(.412,.121,.488),.047,(0.,.142,.989),X,5)
        block(s,"console",(.235*side,4.495,2.86),(.423,.402,.113),.021,Z,X,4)
        block(s,"bezel",(.296*side,4.41,2.907),(.147,.21,.128),.013)
        for i in range(6):
            block(s,"groove",(.296*side,4.346+i*.029,2.97),(.132,.016,.011),.002)
        hose(s,"cable",[(.322*side,4.438,2.915),(.371*side,4.573,3.014),
                        (.346*side,4.689,3.038),(.136*side,4.747,2.964)],.014)
    for i in range(16):
        x=(i-7.5)*.037
        a=vec((x,4.492,2.92))
        b=vec((x,4.743,3.13))
        rod(s,"glove",a,b,.0072,10)
    block(s,"console",(0.,4.644,3.044),(.623,.322,.048),.014,(0.,-.59,.81),X,4)
    block(s,"glove",(0.,4.74,3.125),(.513,.16,.05),.014,(0.,-.546,.837),X,4)
    block(s,"coal",(0.,4.768,3.147),(.331,.141,.037),.01,(0.,-.546,.837),X,4)
    flush(s)


def cockpit_lining(root):
    surround(root)


def webbing(s,side,controls,wide,lap):
    path=[vec((x*side,y,z))for x,y,z in curved(controls,32)]
    axis=vec(Y) if lap else vec(X)*side
    up=vec(Z) if lap else -vec(Y)
    for r,key,w,shift in ((.5,"strap",0.,0.),(.032,"fabric",-.401,.001),(.032,"fabric",.401,.001)):
        rows=[]
        for p in path:
            q=p+axis*wide*w+up*shift
            rows.append([q+axis*(wide*x)for x in (-r,r)])
        reverse=side<0 if lap else side>0
        grid(s,key,rows,reverse=reverse)
        if w==0.:
            base=[[p-up*.005 for p in row]for row in rows]
            grid(s,key,base,reverse=not reverse)
            for i in (0,-1):
                grid(s,key,[[p[i]for p in arr]for arr in (base,rows)],reverse=(i==0)!=reverse)
                grid(s,key,[base[i],rows[i]],reverse=(i!=0)!=reverse)
            for j in (0,-1):
                conduit(s,"fabric",[a[j]for a in rows],.0017,7)


def headrest(s):
    # Side rails, line guards and the dark curved fore cushion seen
    # through the top of the transparency.
    rows=[]
    for z,y,w,d,r in ((2.869,4.062,.159,.096,.038),(2.981,4.093,.177,.11,.036),
                      (3.124,4.137,.167,.114,.047),(3.226,4.159,.152,.098,.049),
                      (3.273,4.172,.143,.093,.054),(3.301,4.179,.127,.082,.049),
                      (3.314,4.181,.099,.067,.041),(3.319,4.184,.082,.059,.036)):
        outline=[]
        for j,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            outline.extend(((w-r)*sx+r*math.cos(a),y+(d-r)*sy+r*math.sin(a),z)
                    for a in line(j*PI*.5,(j+1)*PI*.5,7))
        rows.append(outline)
    grid(s,"ink",rows,True,True)
    up=vec((0.,.269,.963)).normalized()
    block(s,"coal",(0.,4.044,3.119),(.31,.14,.347),.061,up,X,7)
    block(s,"foam",(0.,4.008,3.13),(.284,.102,.29),.044,up,X,7)
    block(s,"ink",(0.,4.176,3.305),(.141,.127,.041),.019,Z,X,5)
    block(s,"steel",(0.,4.186,3.326),(.119,.065,.012),.004)
    for side in (-1,1):
        d=vec((side,0.,0.))
        c=vec((side*.156,4.145,3.168))
        plate_shape=((3.859,2.88),(3.884,2.832),(4.209,2.817),
                     (4.307,3.105),(4.198,3.293),(4.107,3.29),(4.022,3.061))
        panel(s,"ink",[(side*.174,y,z)for y,z in plate_shape],d,.021,.006)
        rod(s,"coal",c-d*.036,c+d*.032,.052,39,.004)
        rod(s,"steel",c+d*.016,c+d*.037,.043,37,.004)
        rod(s,"bronze",c+d*.034,c+d*.039,.031,31,.002)
        bright_bolt(s,c+d*.039,d,.021,"steel","seal")
        v=vec((side*.173,4.185,3.283))
        block(s,"cream",v,(.024,.069,.024),.006,up,X)
        for x in (-1,1):
            bright_bolt(s,v+d*.012+vec(Y)*x*.021,d,.0047,"silver","seal")
        block(s,"seal",(side*.161,4.079,3.046),(.069,.247,.117),.024,up,X,5)
        block(s,"ink",(side*.169,4.209,3.149),(.058,.067,.181),.016,up,X,4)
        for j in range(3):
            bright_bolt(s,(side*.177,4.09+j*.055,2.979),d,.009,"silver","coal")
        rod(s,"steel",(side*.171,4.204,2.804),(side*.17,4.371,3.166),.029,32,.003)
        rod(s,"coal",(side*.173,4.251,3.016),(side*.173,4.389,3.274),.035,32,.006)
        block(s,"ink",(side*.179,4.359,3.209),(.062,.053,.114),.012,up)
        hose(s,"cable",[(side*.175,4.139,3.174),(side*.233,4.353,3.104),
                        (side*.249,4.194,2.962),(side*.231,4.166,2.78)],.012)
    block(s,"ink",(0.,4.311,3.067),(.352,.056,.251),.017,up,X,5)
    block(s,"cream",(0.,4.353,3.099),(.104,.006,.041),.002,up)
    for j in range(4):
        block(s,"ink",(0.,4.357,3.087+.007*j),(.075,.002,.003),0.,up)


def seat_shell(s):
    block(s,"ink",(0.,3.722,2.088),(.462,.575,.162),.037,Z,X,4)
    block(s,"fabric",(0.,3.675,2.157),(.434,.472,.095),.038,Z,X,6)
    for i in range(5):
        block(s,"olive",(0.,3.502+i*.077,2.198),(.414,.082,.048),.022,Z,X,6)
    tilt=(0.,.301,.954)
    block(s,"coal",(0.,4.031,2.571),(.431,.213,.839),.052,tilt,X,5)
    block(s,"foam",(0.,3.954,2.569),(.352,.101,.693),.04,tilt,X,5)
    for j in range(7):
        z=2.279+j*.089
        y=3.761+.313*(z-2.279)
        block(s,"fabric",(0.,y,z),(.31,.113,.114),.037,tilt,X,6)
        block(s,"olive",(0.,y-.048,z),(.253,.031,.07),.014,tilt,X,4)
    for side in (-1,1):
        d=vec((side,0.,0.))
        outline=((3.429,2.046),(3.45,2.224),(3.66,2.292),(3.8,2.321),
                 (3.992,2.854),(4.196,2.912),(4.242,2.789),(4.107,2.074))
        panel(s,"steel",[(side*.231,y,z)for y,z in outline],d,.022,.007)
        block(s,"fabric",(side*.184,3.858,2.536),(.068,.171,.544),.03,tilt,X,5)
        block(s,"seal",(side*.198,3.918,2.834),(.093,.217,.221),.036,tilt,X,6)
        for i in range(3):
            bright_bolt(s,(side*.233,3.769+i*.085,2.236+i*.119),d,.013,"steel","seal")
        p=(side*.194,4.054,2.034)
        q=(side*.194,4.355,2.874)
        rod(s,"steel",p,q,.03,37,.004)
        rod(s,"silver",p,(side*.194,4.116,2.221),.034,37,.003)
        cast_link(s,"ink",(side*.217,4.032,2.461),(side*.221,4.14,2.959),d,.042,.017)
        block(s,"cream",(side*.231,4.012,2.745),(.009,.085,.026),.002,tilt)


def seat(root):
    s=batch(root,"cockpit_seat")
    headrest(s)
    seat_shell(s)
    for side in (-1,1):
        webbing(s,side,((.132,3.901,2.911),(.128,3.736,2.726),
                        (.103,3.669,2.416),(.045,3.565,2.25)),.055,False)
        webbing(s,side,((.213,3.648,2.336),(.145,3.603,2.244),
                        (.083,3.572,2.251),(.016,3.568,2.257)),.065,True)
        block(s,"coal",(side*.136,3.921,2.892),(.081,.097,.058),.014,(0.,.29,.957))
        block(s,"strap",(side*.133,3.884,2.909),(.055,.072,.046),.011,(0.,.29,.957))
        v=curved(((.132,3.901,2.911),(.128,3.736,2.726),
                  (.103,3.669,2.416),(.045,3.565,2.25)),16)[6]
        c=vec((side*v[0],v[1],v[2]))
        up=vec((0.,.391,.92))
        block(s,"steel",c,(.069,.023,.059),.004,up)
        block(s,"strap",c-vec(Y)*.011,(.045,.007,.044),.003,up)
        for sign in (-1,1):
            p=c+vec(X)*sign*.033-vec(Y)*.007
            rod(s,"silver",p-up*.03,p+up*.03,.005,16)
        bright_bolt(s,c-vec(Y)*.014,(0.,-1.,.265),.009,"silver","seal")
    rod(s,"steel",(0.,3.565,2.221),(0.,3.565,2.274),.049,39,.004)
    rod(s,"plum",(0.,3.565,2.272),(0.,3.565,2.281),.031,37,.003)
    block(s,"coal",(0.,3.521,2.25),(.097,.025,.021),.006)
    flush(s)


def glass_bow(s,glass):
    # Green interference sheen over the curved display glass.
    points=[(2.939,.075),(2.948,.089),(2.993,.11),(3.059,.121),
            (3.131,.117),(3.168,.097),(3.189,.078),(3.195,.065)]
    shape=[]
    tones=[]
    for z in intervals([row[0]for row in points],.008):
        w=spline(points,z)[0]
        layer=[]
        for f in line(-1.,1.,32):
            x=f*w
            y=3.034+.641*(z-2.939)+.192*x*x+.012*f*f
            layer.append(vec((x,y,z)))
            t=clamp((z-2.938)/.259)
            flare=math.exp(-((f-.315)**2+(.09+2.86*(t-.417))**2)*4.)
            a=.333*ease(.551,.97,t)+.15*flare
            b=.236*ease(.335,.87,t)
            green=1.-.27*t-.45*t**9+.147*flare
            r=.024+a
            g=.91*green
            blue=.042+b
            tones.extend((r,g,blue,1.))
        shape.append(layer)
    grid(glass,"reflector",shape)
    surround=[row[0] for row in shape]+list(shape[-1][1:-1])
    surround.extend([row[-1] for row in reversed(shape)])
    conduit(s,"jade",surround,.0044,11)
    conduit(s,"seal",[p+vec((0.,.007,-.004))for p in surround],.0047,11)
    for side in (-1,1):
        d=vec((side,0.,0.))
        profile=((2.972,2.896),(3.005,2.927),(3.078,3.014),
                 (3.122,3.024),(3.169,2.946),(3.19,2.884))
        panel(s,"coal",[(side*.127,y,z)for y,z in profile],d,.017,.004)
        p=vec((side*.126,3.121,2.991))
        bright_bolt(s,p,d,.015,"steel","seal")
        bright_bolt(s,(side*.129,3.081,2.947),d,.007,"silver","seal")
        rod(s,"ink",(side*.124,3.017,2.887),(side*.124,3.183,3.136),.0071,16,.001)
    block(s,"ink",(0.,3.089,2.907),(.279,.226,.071),.013)
    block(s,"visor",(0.,3.101,2.941),(.196,.177,.012),.005)
    flush(glass,tones)


def dashboard(s):
    # Cloth-covered coaming with a central brow projection and projecting lip.
    rows=[]
    stops=((2.365,.134,2.702),(2.476,.199,2.763),(2.687,.277,2.789),
           (2.833,.311,2.817),(2.937,.327,2.841),(3.176,.354,2.849),
           (3.277,.349,2.844),(3.312,.333,2.83))
    for y in intervals([a[0]for a in stops],.022):
        w,z=spline(stops,y)
        row=[]
        for f in line(-1.,1.,41):
            x=f*w
            crown=.021-.124*abs(f)**2.95
            row.append((x,y,z+crown))
        row.extend(((.979*w,y,z-.125),(.904*w,y,2.459),(-.904*w,y,2.459),
                    (-.979*w,y,z-.125)))
        rows.append(row)
    grid(s,"console",rows,True,True)
    conduit(s,"foam",rows[-1][:42],.009,11)
    for j in (0,41):
        conduit(s,"bezel",[row[j]for row in rows],.0078,9)
    deck=[]
    for y,w,h in ((2.514,.052,2.766),(2.604,.093,2.815),(2.73,.136,2.871),
                  (2.85,.163,2.909),(3.011,.191,2.922),(3.16,.194,2.901),
                  (3.278,.173,2.881)):
        row=[(w*f,y,h-.038*abs(f)**4.2)for f in line(-1.,1.,28)]
        deck.append(row+[(w,y,h-.131),(-w,y,h-.131)])
    grid(s,"charcoal",deck,True,True)
    for side in (-1,1):
        p=vec((.118*side,2.87,2.903))
        bright_bolt(s,p,Z,.008,"steel","seal")
        block(s,"coal",(.141*side,3.211,2.91),(.096,.103,.027),.008)
        block(s,"seal",(.141*side,3.214,2.919),(.084,.06,.022),.007)
        pipe=[(.268*side,2.946,2.684),(.231*side,3.179,2.809),
              (.267*side,3.25,2.784),(.236*side,3.296,2.704)]
        hose(s,"cable",pipe,.007)
        for j in (0,1):
            p=vec((side*(.211+.081*j),3.266,2.79-.029*j))
            rod(s,"steel",p-vec(Z)*.014,p+vec(Z)*.014,.014,16,.002)


def center_display(s):
    # Switched off for the static display, no simulated instruments.
    block(s,"console",(0.,3.187,2.405),(.657,.173,.547),.021)
    block(s,"ink",(0.,3.258,2.555),(.644,.102,.337),.029)
    block(s,"bezel",(0.,3.307,2.562),(.569,.025,.266),.011)
    block(s,"slot",(0.,3.32,2.561),(.521,.007,.229),.003)
    block(s,"visor",(0.,3.326,2.561),(.497,.007,.212),.0031)
    for sign in (-1,1):
        for j in range(11):
            x=(j-5)*.041
            p=vec((x,3.321,2.56+sign*.124))
            block(s,"glove",p,(.023,.009,.011),.0015,Y,X,1)
        for i in range(6):
            c=vec((sign*.302,3.312,2.442+i*.047))
            rod(s,"bezel",c,c+vec(Y)*.013,.016,12,.0014)
            rod(s,"steel",c+vec(Y)*.012,c+vec(Y)*.019,.011,13,.0011)
        for j in (0,1,2):
            p=vec((sign*(.121+j*.071),3.271,2.344))
            rod(s,"bezel",p,p+vec(Y)*.021,.026,21,.0026)
            rod(s,"steel",p+vec(Y)*.019,p+vec(Y)*.041,.019,19,.002)
            block(s,"cream",p+vec((0.,.042,.012)),(.004,.006,.008),0.)
        block(s,"glove",(sign*.176,3.327,2.719),(.179,.061,.069),.015)
        for i in range(4):
            block(s,"plum" if i==0 else "seal",(sign*(.122+i*.034),3.357,2.721),
                  (.024,.011,.017),.002)
    block(s,"ink",(0.,3.284,2.341),(.147,.067,.101),.01)
    block(s,"visor",(0.,3.318,2.341),(.119,.007,.069),.002)


def lateral_console(s,side):
    x=.328*side
    block(s,"console",(x,3.691,2.177),(.174,.855,.383),.011)
    block(s,"ink",(x,3.711,2.373),(.173,.857,.026),.009)
    for i in range(4):
        y=3.426+.189*i
        block(s,"bezel",(x,y,2.386),(.143,.174,.016),.006)
        for j in range(2):
            for k in range(4):
                a=vec((x-.032+j*.058,y+.035*(k-1.5),2.394))
                if i==3 or i==1 and side<0:
                    rod(s,"steel",a,a+vec(Z)*.004,.012,14,.0012)
                    rod(s,"silver",a+vec(Z)*.003,a+vec((0.,.007,.021)),.004,11,.0008)
                else:
                    block(s,"plum" if k==2 and j==1 else "seal",a+vec(Z)*.003,
                          (.037,.023,.011),.0024,steps=2)
        for sign in (-1,1):
            bright_bolt(s,(x+.056*sign,y+.068*sign,2.394),Z,.0041,"steel","seal")
    if side>0:
        block(s,"glove",(x,3.598,2.417),(.125,.209,.057),.014)
        for a in (-1,1):
            q=vec((x+a*.029,3.613,2.447))
            rod(s,"steel",q,q+vec((0.,-.024,.091)),.017,21,.003)
            block(s,"ink",q+vec((0.,-.027,.088)),(.053,.087,.044),.013)
    else:
        p=vec((x,3.574,2.41))
        q=p+vec((0.,.031,.171))
        rod(s,"steel",p,q,.021,24,.003)
        rod(s,"coal",p+vec((.0,.012,.05)),q,.034,24,.008)
        bead(s,"ink",q,(.051,.054,.047),27,13)
        bright_bolt(s,q+vec((.017,.041,.01)),Y,.012,"plum","coal")


def instruments(root):
    s=batch(root,"dashboard")
    glass=batch(root,"hud_glass")
    glass_bow(s,glass)
    dashboard(s)
    center_display(s)
    for side in (-1,1):
        lateral_console(s,side)
    flush(s)


def interior(root):
    cockpit_lining(root)
    seat(root)
    instruments(root)


# Assembly: identity
def outline_star(s,zone,side,face,center,factor):
    # Star, interrupted five-sided arms and the small central 八一.
    pts=[]
    for i in range(11):
        a=i*PI/5.
        r=.204 if i%2==0 else .0782
        pts.append((math.sin(a)*r,math.cos(a)*r))
    pts[-1]=pts[0]
    groups=[(pts,.011)]
    for sign in (-1.,1.):
        edge=[(.473,.058),(.224,.058),(.123,-.015),
              (.145,-.069),(.473,-.069),(.473,.058)]
        groups.append(([(u*sign,v)for u,v in edge],.013))
    groups.extend((([(-.015,.036),(-.021,.013),(-.032,-.004)],.0089),
                   ([(-.009,.043),(.009,.043),(.016,.015),(.028,-.003)],.0094),
                   ([(-.031,-.026),(.031,-.026)],.0113)))
    for path,width in groups:
        if zone=="fin":
            real=[(center[0]+side*u*factor-.043*v,center[1]+v*factor*.891) for u,v in path]
        else:
            real=[(center[0]-side*face*u*factor,center[1]-v*factor) for u,v in path]
        stripe(s,"light",zone,side,face,real,width*factor,.0025,.016)


def tail_code(s,side):
    # Condensed angle-cut numerals. The reading order is the same on
    # both outboard faces, including the slant of the last character.
    glyphs={
        "6":(((1.,.8),(1.,.932),(.856,1.),(.162,1.),(0.,.916),(0.,.072),(.158,0.),
              (.845,0.),(1.,.065),(1.,.435),(.852,.507),(0.,.507)),),
        "4":(((.837,.0),(.837,.953),(.701,.953),(-.027,.277),(1.11,.277)),),
        "0":(((.156,0.),(.0,.073),(.0,.933),(.155,1.),(.849,1.),(1.,.93),
              (1.,.071),(.849,0.),(.156,0.)),),
        "2":(((.0,.762),(.0,.931),(.156,1.),(.825,1.),(1.,.925),(1.,.677),
              (.0,.213),(.0,.0),(1.,.0)),)
    }
    for j,digit in enumerate("64062"):
        for glyph in glyphs[digit]:
            pts=[]
            for x,z in glyph:
                u=(j-2)*.181+.112*(x-.5)
                y=13.625+side*u+.01*(z-.5)
                pts.append((y,2.691+.19*z-.029*side*u))
            stripe(s,"fog","fin",side,1,pts,.0353 if digit=="4" else .0372,.0025,.013)


def national_marks(root):
    s=batch(root,"national_insignia")
    code=batch(root,"serial_64062")
    for side in (-1,1):
        for face in (-1,1):
            outline_star(s,"wing",side,face,(3.533,11.382),1.386)
        outline_star(s,"fin",side,1,(14.142,3.463),1.)
        tail_code(code,side)
    flush(s)
    flush(code)


def fin_cap(s,side,face):
    for z,w in ((4.261,.0042),(4.282,.0071)):
        a,b,c=fin_y(z)
        stripe(s,"grey","fin",side,face,[(a+.022,z),(c-.009,z)],w,.0013)
    p=[(14.018,4.146),(15.102,4.156)]
    for dz in (0.,.018):
        chain=[(y,z+dz)for y,z in p]
        stripe(s,"lateral","fin",side,face,chain,.0025,.0016)
    small_studs(s,"grey","fin",side,face,[(14.109,4.118),(15.068,4.129)],.0039,.049)
    for i in range(3):
        y=14.748+.04*i
        stripe(s,"grey","fin",side,face,[(y,4.136),(y+.017,4.166)],.0027,.0018)



def fin_embroidery(root):
    s=batch(root,"fin_stencils")
    for side in (-1,1):
        for face in (-1,1):
            fin_cap(s,side,face)
            seam=[]
            for z in line(2.518,4.168,16):
                y=fin_y(z)[1]-.041
                seam.append((y,z))
            stripe(s,"panel","fin",side,face,seam,.0034,.0019)
            small_studs(s,"grey","fin",side,face,seam,.0036,.051)
            for z in (2.378,2.436):
                a,b,c=fin_y(z)
                path=[(a+.061,z),(a+.671,z-.017),(b-.097,z),(c-.143,z)]
                stripe(s,"panel","fin",side,face,path,.0038,.0017)
                small_studs(s,"grey","fin",side,face,[(x,h+.021)for x,h in path],.0032,.047)
            plates=[[(12.327,2.524),(12.55,2.71),(12.862,2.701),(12.721,2.522)],
                    [(13.811,3.741),(13.938,3.846),(14.069,3.84),(13.942,3.732)],
                    [(14.36,3.98),(14.406,4.034),(14.543,4.039),(14.478,3.983)]]
            for wall in plates:
                closed=wall+[wall[0]]
                stripe(s,"panel","fin",side,face,closed,.0029,.0018)
                small_studs(s,"grey","fin",side,face,closed,.0032,.054)
        # Narrow green formation-light strip ahead of the emblem.
        line_a=(13.39,3.366)
        line_b=(13.848,3.751)
        for width,lift,key in ((.048,.0016,"grey"),(.039,.0026,"dark")):
            stripe(s,key,"fin",side,1,[line_a,line_b],width,lift)
        for a,b in ((.019,.489),(.512,.985)):
            p=[(lerp(line_a[0],line_b[0],t),lerp(line_a[1],line_b[1],t))for t in (a,b)]
            stripe(s,"leaf","fin",side,1,p,.028,.0035)
            stripe(s,"strip","fin",side,1,p,.012,.0043)
        for y,z in ((13.362,3.342),(13.88,3.776)):
            stripe(s,"grey","fin",side,1,[(y-.076,z),(y+.073,z)],.0031,.0021)
        for y,z in ((14.087,2.957),(13.218,3.018),(13.83,2.597)):
            chain=[(y,z),(y+.077,z+.063),(y+.14,z+.063),(y+.067,z),(y,z)]
            small_studs(s,"grey","fin",side,1,chain,.0031,.031)
    painted_surface(s)


def radome_lines(s,side):
    for surface in ("crown","jaw","keel"):
        seam=[(nose_join(surface,t),t) for t in line(0.,1.,49)]
        skin_edge(s,"lid",surface,side,seam,.0051,.0017,step=.024)
        skin_edge(s,"cap",surface,side,[(y+.112,t)for y,t in seam],.0027,.0012)
        if surface!="keel":
            for d in (.081,.139):
                stud_line(s,surface,side,[(nose_join(surface,v)+d,v)
                          for v in line(.057,.979,8)],.056,.0028,"panel")
    for surface,a,b,u0,u1 in (("crown",.162,1.553,.237,.293),
                              ("crown",.421,1.55,.573,.596),
                              ("crown",1.249,1.406,.99,.923),
                              ("jaw",.166,1.314,.48,.514)):
        linework=[(lerp(a,b,t),lerp(u0,u1,t))for t in line(0.,1.,14)]
        skin_edge(s,"grey",surface,side,linework,.0056,.0019,step=.017)
        skin_edge(s,"fog",surface,side,[(y,t+.0052) for y,t in linework],.0032,.0024,step=.019)
    skin_edge(s,"cap","jaw",side,[(.086,.0),(1.377,.0)],.008,.0015,step=.019)
    skin_edge(s,"belt","crown",side,[(1.485,.991),(2.429,.993),
              (3.32,.984),(4.131,.983),(4.913,.989)],.007,.0018)
    skin_edge(s,"lateral","crown",side,[(1.703,.379),(1.911,.415),(2.021,.286),
              (2.076,.273),(2.163,.208),(2.291,.072),(2.437,.061)],.0038,.002,step=.015)
    stud_line(s,"crown",side,[(1.736,.372),(1.919,.401),(2.071,.281),(2.34,.085)],
              .043,.0028,"lateral")
    skin_edge(s,"lateral","crown",side,[(1.907,.418),(2.096,.437),(2.175,.398),
              (2.271,.301),(2.392,.207),(2.687,.184)],.0026,.0015,step=.014)


def service_bow(s,side):
    a=[(4.013,.369),(3.907,.353),(3.798,.343),(3.69,.338),(3.583,.339),
       (3.475,.346),(3.374,.356),(3.274,.373),(3.176,.395),(3.08,.42),
       (2.987,.445),(2.893,.471),(2.8,.495),(2.708,.518),(2.619,.539)]
    b=[(2.531,.908),(2.659,.895),(2.85,.878),(3.146,.85),(3.457,.828),
       (3.669,.816),(3.876,.809),(3.988,.808),(4.042,.624)]
    c=[(2.607,.517),(2.521,.538),(2.463,.552),(2.402,.573),(2.332,.596),
       (2.262,.628),(2.175,.667),(2.124,.821),(2.144,.943),
       (2.336,.921),(2.478,.91)]
    join=[a[-1],(2.578,.702),(2.594,.756),b[0]]
    for pts in (a+c+b,join):
        skin_edge(s,"groove","crown",side,pts,.0148,.00214,pts!=join,.014)
        skin_edge(s,"grey","crown",side,pts,.0072,.00247,pts!=join,.014)
    for y in (3.947,2.773):
        stud_line(s,"crown",side,[(y,.539),(y-.036,.799)],.045,.0027,"panel")
    skin_edge(s,"lid","crown",side,[(4.149,.288),(4.181,.314),
              (4.096,.772),(4.018,.856),(3.947,.865)],.003,.0018)
    # A small white triangular marker on the starboard brow.
    tri=[(4.257,.186),(4.09,.137),(4.119,.514)]
    skin_fill(s,"light","crown",side,tri,.0021,6)
    skin_edge(s,"panel","crown",side,tri,.003,.0024,True)
    for i in range(4):
        a=4.133+.021*i
        skin_edge(s,"grey","crown",side,[(a,.245),(a+.0018,.272)],.0038,.0037,step=.009)
    for i in range(2):
        a=4.128+.056*i
        skin_edge(s,"light","crown",side,[(a,.105),(a+.005,.136)],.009,.0021)


def upper_grille(s,side):
    pts=[(4.632,.29),(4.432,.284),(4.303,.775),(4.432,.784)]
    skin_fill(s,"panel","crown",side,pts,.0018,8)
    skin_edge(s,"cap","crown",side,pts,.0052,.0023,True)
    for j in range(17):
        a=.051+.056*j
        v=.295+.465*a
        p=lerp(4.626,4.429,a)
        q=lerp(4.435,4.306,a)
        skin_edge(s,"grey","crown",side,[(p,v),(q,v)],.0032,.0029,step=.013)
    for i in range(4):
        t=(i+.512)*.25
        y=lerp(4.62,4.435,t)
        z=lerp(4.436,4.315,t)
        skin_edge(s,"lateral","crown",side,[(y,.319),(z,.75)],.0021,.0032,step=.013)
    stud_line(s,"crown",side,[(4.656,.252),(4.414,.252),(4.276,.794),
              (4.44,.823),(4.656,.252)],.044,.0026,"panel")
    # Subdued pin rows along the lower edge and the canopy sill.
    for a in (.068,.116):
        curve=[(y,a) for y in line(2.529,4.658,33)]
        stud_line(s,"crown",side,curve,.054,.0022,"panel")
    pts=[(4.69,.028),(4.763,.014),(4.91,.042),(4.989,.247),
         (4.856,.545),(4.692,.841),(4.498,.863)]
    skin_edge(s,"belt","crown",side,pts,.0041,.00165,step=.016)
    stud_line(s,"crown",side,pts,.067,.0026,"panel")


def nose_panels(root):
    s=batch(root,"crown_access")
    for side in (-1,1):
        radome_lines(s,side)
        upper_grille(s,side)
        if side<0:
            service_bow(s,side)
    painted_surface(s)


def chin_lens(s):
    # Seven facets beneath the nose and a small, shallow black underside.
    boundary=[(0.,1.626,1.691),(.159,1.914,1.664),(.158,2.083,1.643),
              (0.,2.226,1.62),(-.158,2.083,1.643),(-.159,1.914,1.664)]
    middle=[(0.,1.662,1.657),(.148,1.929,1.634),(.145,2.07,1.616),
            (0.,2.201,1.596),(-.145,2.07,1.616),(-.148,1.929,1.634)]
    hub=[(0.,1.837,1.545),(.061,1.967,1.54),(.056,2.033,1.54),
         (0.,2.099,1.536),(-.056,2.033,1.54),(-.061,1.967,1.54)]
    inner=[(x*.91,1.97+(y-1.97)*.938,z-.004)for x,y,z in hub]
    grid(s,"lid",[boundary,middle],True,reverse=True,smooth=False)
    grid(s,["panel","grey","lateral","lateral","grey","panel"],[middle,hub],
            True,reverse=True,smooth=False)
    grid(s,"belt",[hub,inner],True,reverse=True,smooth=False)
    plate(s,"panel",inner,True)
    conduit(s,"lateral",hub,.0021,8,False,True)
    for a,b in zip(hub,middle):
        rod(s,"lateral",a,b,.0018,7)
    # The small dark forward canopy fitting sits above the bowed lid.
    rows=[]
    for y,w,z in ((1.565,.007,2.73),(1.621,.051,2.758),(1.716,.077,2.782),
                  (1.821,.071,2.789),(1.874,.051,2.785),(1.922,.008,2.786)):
        row=[]
        for f in line(-1.,1.,16):
            row.append((w*f,y,z-.02*f*f))
        row.extend(((w,y,2.684),(-w,y,2.684)))
        rows.append(row)
    grid(s,["belt","visor","steel","smoked","lid"],rows,True,True)
    for j in (-1,1):
        rod(s,"silver",(j*.036,1.636,2.748),(j*.036,1.664,2.761),.0081,15,.0021)
        rod(s,"steel",(j*.036,1.648,2.761),(j*.036,1.679,2.767),.0061,14,.001)


def cheek_disc(s,side):
    p=(1.548,.103)
    normal=skin_frame("jaw",side,p)
    c=skin_uv("jaw",side,p)+.001*normal
    u,v,d=basis(normal,Y)
    revolve(s,["panel","cloud","cloud"],c,d,
            [(-.002,.048),(.001,.047),(.0016,.046),(.0018,.043)],36)
    for j in (0,2):
        a=j*PI*.5+.048
        b=(j+1)*PI*.5-.048
        points=[c+d*.0021]+[c+d*.0021+.039*(math.cos(t)*u+math.sin(t)*v)for t in line(a,b,12)]
        plate(s,"dark",points)
    rod(s,"panel",c+.0019*d,c+.0023*d,.0064,11,.0003)
    outer=[(1.986,.403),(1.877,.374),(1.809,.51),
           (1.868,.625),(1.964,.652),(2.041,.552)]
    skin_edge(s,"lateral","jaw",side,outer,.0033,.0019,True)
    stud_line(s,"jaw",side,outer,.052,.0025,"panel",True)
    p=(1.941,.529)
    n=skin_frame("jaw",side,p)
    c=skin_uv("jaw",side,p)
    up=vec(Y)
    revolve(s,["lateral","fastener","steel","chrome","silver"],c,n,
            [(-.004,.037),(.002,.038),(.0041,.034),(.012,.031),(.026,.024),(.031,.022)],29)
    e=c+n*.028-up*.024
    f=e-up*.059+n*.048
    rod(s,"silver",c+n*.021,f,.0156,26,.0017)
    rod(s,"chrome",f+up*.012,f-up*.073,.0117,21,.0019)
    rod(s,"steel",f-up*.072,f-up*.076,.0075,17,.0012)
    for j in (0,1):
        t=skin_frame("jaw",side,(2.262,.541))
        v=skin_uv("jaw",side,(2.262,.541))+t*.0016
        rail=[(2.258,.384),(2.209,.514),(2.282,.673),
              (2.347,.591),(2.357,.511)]
        if j==0:
            skin_fill(s,"bronzed","jaw",side,rail,.0023,4)
            skin_edge(s,"grey","jaw",side,rail,.0064,.003,True)
            skin_edge(s,"flare","jaw",side,[(2.286,.495),(2.282,.601)],.008,.0038)
        else:
            n1,n2,d=basis(t,Y)
            for i in (-1,1):
                bright_bolt(s,v+n2*.033*i,d,.0042,"silver","steel")


def signal_patch(s,side):
    # Narrow illuminated green slit behind the quartered datum.
    shape=[(1.967,.181),(1.729,.191),(1.716,.203),(1.734,.243),
           (1.75,.251),(1.976,.24),(1.988,.229),(1.987,.194)]
    skin_fill(s,"leaf","jaw",side,shape,.0025,5)
    skin_edge(s,"dark","jaw",side,shape,.006,.0028,True,.014)
    skin_edge(s,"strip","jaw",side,[(1.957,.207),(1.752,.219)],.011,.0036)
    frame=[(2.018,.161),(1.689,.173),(1.706,.274),(2.06,.269)]
    skin_edge(s,"panel","jaw",side,frame,.0034,.0016,True)
    stud_line(s,"jaw",side,frame,.048,.0025,"grey",True)
    pts=[(3.063,.016),(2.142,.017),(2.104,.221),(3.025,.257)]
    skin_edge(s,"panel","jaw",side,pts,.0038,.0019,True)
    skin_edge(s,"grey","jaw",side,[(2.12,.228),(3.017,.264)],.0027,.0019)
    stud_line(s,"jaw",side,[(2.115,.049),(2.07,.239),
              (2.656,.277),(3.059,.284),(3.084,.052)],.063,.0028,"panel")
    sideplate=[(2.702,.384),(2.523,.386),(2.51,.49),
               (2.583,.621),(2.742,.608),(2.765,.509)]
    skin_edge(s,"lateral","jaw",side,sideplate,.0028,.0016,True)
    skin_edge(s,"belt","jaw",side,[(2.614,.409),(2.64,.593)],.0031,.0018)
    stud_line(s,"jaw",side,sideplate,.052,.0029,"grey",True)
    seam=[(1.52,.597),(1.617,.665),(2.401,.864),(2.871,.878),(3.91,.87),
          (4.21,.883),(4.322,.954),(5.229,.98)]
    skin_edge(s,"lateral","jaw",side,seam,.0033,.0017)
    stud_line(s,"jaw",side,[(y,t+.014)for y,t in seam],.072,.0027,"panel")
    for y,u in ((2.562,.242),(2.63,.281),(3.272,.033)):
        skin_edge(s,"light","jaw",side,[(y,u),(y+.033,u)],.0075,.0027)
        skin_edge(s,"light","jaw",side,[(y+.04,u),(y+.05,u)],.0075,.0027)
    for t in (.673,.711):
        skin_edge(s,"panel","jaw",side,[(1.718,t),(1.754,t+.087)],.0027,.0021)


def lower_bow(root):
    s=batch(root,"chin_fairing")
    q=batch(root,"cheek_datum")
    t=batch(root,"nose_stencils")
    chin_lens(s)
    for side in (-1,1):
        cheek_disc(q,side)
        signal_patch(t,side)
    flush(s,crease=36)
    flush(q)
    painted_surface(t)


def identity(root):
    national_marks(root)
    fin_embroidery(root)
    nose_panels(root)
    lower_bow(root)


# Assembly: warnings
def caution_glyph(s,side,glyph,f,lower):
    # Individually drawn condensed stroke lettering. No fonts, text objects
    # or image atlases; the chevrons remain sharp in close views.
    alphabet={
        "进":(((1,9),(2,8)),((0,6),(2,6),(2,2),(0,1)),((2,2),(4,1),(10,1)),
              ((3,8),(10,8)),((3,5),(10,5)),((5,10),(5,5),(4,3)),((8,10),(8,2))),
        "气":(((3,10),(2,8),(0,6)),((2,8),(10,8)),((3,6),(8,6)),
              ((1,4),(8,4),(8,2),(9,.5),(10,2))),
        "道":(((0,9),(2,8)),((0,6),(2,6),(2,2),(0,1)),((2,2),(4,1),(10,1)),
              ((4,10),(5,9)),((9,10),(8,9)),((3,8),(10,8)),((6,8),(6,7)),
              ((4,2.6),(4,6.7),(9,6.7),(9,2.6),(4,2.6)),((4,5.4),(9,5.4)),((4,4),(9,4))),
        "危":(((4,10),(1,7)),((3,9),(8,9),(6,7)),((10,7),(2,7),(2,4),(1,1)),
              ((4,5),(9,5),(8,3.4),(7,3.4)),((4,5),(4,1.4),(5,1),(9,1),(10,2.4))),
        "险":(((1,0),(1,9),(3,9),(2,6),(3,4),(3,3),(2,3)),
              ((3,6),(6.3,9.5),(8,8),(10,7)),((4,6),(9,6)),
              ((4,4.5),(5,2.2)),((6,4.5),(6.6,2.6)),((9,5),(7.5,1)),((3,1),(10,1))),
        "当":(((1,9),(3,7)),((9,9),(7,7)),((5,10),(5,6)),
              ((1,6),(9,6),(9,1),(1,1)),((2,3.5),(9,3.5))),
        "心":(((2,6),(1,2)),((4,7),(4,2),(5,1),(8,1),(8,2)),
              ((4,9),(6.5,7)),((8,6),(10,3))),
        "吸":(((1,2),(1,8),(3,8),(3,3),(1,3)),((4,9),(9,9),(8,6),(10,6),(9,4),(7,2),(5,1)),
              ((5,9),(5,5),(4,2),(3,1)),((5,7),(7,4),(10,1))),
        "入":(((3,9),(5,8),(7,4),(10,1)),((5,7),(4,4),(1,1)))
    }
    width=.081 if not lower else .06
    for path in alphabet[glyph]:
        pts=[]
        for x,z in path:
            t=f+(x/10.-.5)*side*width
            if lower:
                y=lerp(5.296,5.81,t)
                u=lerp(.741,.508,t)
            else:
                y=lerp(5.031,5.818,t)
                u=lerp(.275,.499,t)
            y-=.011*(z/10.-.5)
            u-=(.036 if lower else .041)*(z/10.-.5)
            pts.append((y,u))
        skin_edge(s,"dark","side",side,pts,.003 if lower else (.00234 if glyph=="道" else .0037),.0031,step=.021)


def inlet_lettering(root):
    s=batch(root,"inlet_warning")
    for side in (-1,1):
        outline=[(5.007,.228),(5.047,.322),(5.696,.508),
                 (5.279,.709),(5.321,.772),(5.934,.496)]
        for strip in ((0,1,2,5),(5,2,3,4)):
            skin_fill(s,"cloud","side",side,[outline[i]for i in strip],.0019,13)
        for lower,word,mid,step in ((False,"进气道",.618,.097),
                                    (False,"危险",.158,.098),
                                    (True,"当心吸入",.626,.081),
                                    (True,"危险",.156,.089)):
            for i,char in enumerate(word):
                caution_glyph(s,side,char,mid+side*(i-(len(word)-1)*.5)*step,lower)
        c=(5.118,.418)
        path=[(c[0]+.018*math.cos(t),c[1]+.015*math.sin(t))for t in line(0.,TAU,16)[:-1]]
        skin_edge(s,"cloud","side",side,path,.0036,.0028,True)
    painted_surface(s)


def side_graphics(s,side):
    points=[(5.047,.071),(5.22,.178),(5.827,.182),(6.82,.202),
            (6.926,.127),(7.741,.133),(7.86,.266),(7.717,.427),(7.745,.811)]
    skin_edge(s,"belt","side",side,points,.0034,.0017)
    stud_line(s,"side",side,points,.067,.0026,"panel")
    panels=[[(7.026,.366),(6.707,.335),(6.778,.444),(6.793,.569),
             (6.837,.662),(7.007,.677),(7.013,.54)],
            [(6.792,.324),(6.918,.239),(7.222,.261),(7.131,.342)],
            [(5.812,.358),(5.99,.293),(6.554,.307),(6.55,.644),
             (6.536,.859),(5.758,.82),(5.738,.72)]]
    for i,p in enumerate(panels):
        skin_edge(s,"lateral" if i!=2 else "belt","side",side,p,.003,.00165,True)
        if i!=2:
            stud_line(s,"side",side,p,.045,.0024,"grey",True)
    shadow=[(8.447,.661),(7.968,.607),(7.777,.68),
            (7.91,.891),(8.506,.876),(8.593,.775)]
    skin_fill(s,"lid","side",side,shadow,.0018,12)
    skin_edge(s,"panel","side",side,shadow,.0041,.0023,True)
    for y,u in ((7.861,.697),(8.066,.641),(8.514,.834),(8.198,.842)):
        flush_fastener(s,"fog","side",side,(y,u),.011)
    for q in (.0,.089):
        chain=[(7.288+q,.95),(6.955+q,.948),(5.575+q,.872),(5.568+q,.971)]
        skin_edge(s,"panel","side",side,chain,.0027,.00177)
        stud_line(s,"side",side,chain,.058,.0028,"grey")
    for u in (.262,.318):
        chain=[(7.543,u),(7.956,u+.013),(8.361,u+.011)]
        stud_line(s,"side",side,chain,.059,.0024,"panel")
    for y,u in ((7.038,.67),(7.025,.705),(7.984,.521),(8.296,.574)):
        shape=[(y-.012,u-.009),(y+.022,u-.011),(y+.022,u+.007),(y-.009,u+.009)]
        skin_fill(s,"fog","side",side,shape,.0026,2)
    for off in (.109,.182):
        path=[(inlet_start("side",u)+off,u)for u in line(.038,.197,5)]
        stud_line(s,"side",side,path,.039,.003,"panel")


def dorsal_scoop(s,marks,side):
    # A real opening above the shoulder, swept into the back of a low blister.
    widths=(.0,.043,.119,.237,.319,.448,.68,.787,.849,.896,1.)
    skin=[]
    for f in intervals([.0,.03,.13,.49,.834,.979,1.],.044):
        row=[]
        for v in widths:
            u=lerp(.084+.024*f,.624-.112*f,v)
            y=5.973+.528*f+.072*v+.018*math.sin(v*PI)
            p=skin_uv("deck",side,(y,u))
            x,z=spline(((.0,.0,-.004),(.119,.002,.022),(.396,.003,.043),
                        (.787,-.004,.082),(.849,-.014,.081),(.896,-.016,.069),
                        (1.,.001,-.006)),v)
            p.x+=side*x*(1.-f)
            p.z+=z*(1.-f**1.51)-.008*ease(.897,.993,f)
            row.append(p)
        skin.append(row)
    grid(s,"wing",skin,reverse=side<0)
    bases=[skin[0]]
    for h,drop in ((.007,.003),(.012,.007),(.036,.012),(.142,.026),(.269,.036)):
        pts=[p+vec((0.,h,-drop))for p in skin[0]]
        bases.append(pts)
    grid(s,["veil","grey","dark","seal","slot"],bases,reverse=side>0)
    grid(s,"slot",[bases[-1],[p-vec((0.,0.,.092))for p in bases[-1]]],reverse=side>0)
    for j in (2,6,8):
        p=skin[0][j]+vec((0.,.014,-.006))
        q=p+vec((0.,.186,-.036))
        rod(s,"seal",p,q,.0041,11)
    panel=[(5.581,.13),(5.839,.049),(6.711,.051),
           (6.89,.319),(6.766,.721),(5.544,.738)]
    skin_edge(marks,"belt","deck",side,panel,.0029,.0017,True)
    stud_line(marks,"deck",side,panel,.048,.0027,"panel",True)


def shoulder_vents(s,side):
    frame=[(7.548,.349),(7.47,.881),(7.705,.897),(7.76,.371)]
    skin_fill(s,"lateral","deck",side,frame,.00189,8)
    skin_edge(s,"panel","deck",side,frame,.0049,.0024,True)
    for i in range(16):
        f=.041+.0594*i
        a=lerp(7.55,7.48,f)
        b=lerp(7.745,7.692,f)
        u=lerp(.376,.86,f)
        skin_edge(s,"grey","deck",side,[(a,u),(b,u+.012)],.0048,.0029,step=.019)
        skin_edge(s,"belt","deck",side,[(a,u+.008),(b,u+.02)],.0035,.0031,step=.019)
    for i in (0,1,2):
        a=lerp(7.582,7.727,i*.5)
        skin_edge(s,"panel","deck",side,[(a,.366),(a-.066,.879)],.003,.0038)
    small=[(7.049,.432),(7.113,.319),(7.339,.304),(7.314,.675),(7.07,.653)]
    skin_edge(s,"belt","deck",side,small,.0027,.0016,True)
    stud_line(s,"deck",side,small,.059,.0024,"panel",True)
    for off in (.102,.158):
        path=[(inlet_start("deck",u)+off,u)for u in line(.01,.98,15)]
        stud_line(s,"deck",side,path,.043,.0029,"panel")
    chain=[(6.184,.891),(6.891,.917),(7.016,.821),(7.119,.914),
           (7.74,.927),(7.829,.659),(8.121,.527),(8.204,.87)]
    skin_edge(s,"belt","deck",side,chain,.0027,.00167)
    stud_line(s,"deck",side,chain,.066,.0028,"lid")


def inlet_panels(root):
    s=batch(root,"shoulder_scoops")
    linework=batch(root,"apron_seams")
    for side in (-1,1):
        side_graphics(linework,side)
        shoulder_vents(linework,side)
        dorsal_scoop(s,linework,side)
    painted_surface(linework)
    flush(s,crease=31)


def inset_belly(s,side,k,points):
    path=[(y,-x)for x,y in points]
    skin_fill(s,k,"belly",side,path,.0022,6)
    skin_edge(s,"panel","belly",side,path,.004,.00265,True,.015)


def lower_keel(s,side):
    # The dark lower zigzag seams follow the continuous floor. Only
    # engraved exterior contours are represented on this parked aircraft.
    path=[(7.262,-.02),(6.972,-.374),(7.126,-.58),(6.997,-.684),(7.195,-.965),
          (7.096,-1.056),(11.452,-1.056),(11.359,-.967),(11.583,-.661),
          (11.502,-.528),(11.617,-.389),(11.506,-.267),(11.603,-.175),(11.449,-.02)]
    skin_edge(s,"grey","belly",side,path,.017,.0022)
    skin_edge(s,"dark","belly",side,path,.0067,.0026)
    skin_edge(s,"panel","belly",side,[(7.109,-1.013),(11.416,-1.013)],.014,.00225)
    skin_edge(s,"lateral","belly",side,[(7.048,-.326),(11.529,-.326)],.0079,.0019)
    skin_edge(s,"grey","belly",side,[(7.256,-.012),(11.46,-.012)],.0252,.0021)
    for y in (7.278,11.248):
        stud_line(s,"belly",side,[(y,-.066),(y,-.922)],.084,.0025,"panel")
    for x in (.085,.931):
        stud_line(s,"belly",side,[(7.359,-x),(11.211,-x)],.086,.0023,"panel")
    path=[(5.91,-.072),(6.507,-.071),(6.46,-.014)]
    skin_edge(s,"grey","belly",side,path,.016,.0019)
    for y in (6.004,6.217):
        inset_belly(s,side,"panel",[(.048,y),(.051,y+.123),(.01,y+.094),
                      (.0,y+.103),(.0,y-.012)])
    for y in (6.005,6.453,6.879):
        skin_edge(s,"lateral","belly",side,[(y,-.234),(y+.102,-.301),(y+.075,-.411)],.0027,.0018)
    inset_belly(s,side,"grey",[(.552,11.773),(.615,11.778),(.652,11.824),
                  (.65,11.997),(.607,12.034),(.553,12.037),(.518,11.998),(.518,11.821)])
    inset_belly(s,side,"grey",[(.635,12.853),(.775,12.854),(.771,12.938),(.636,12.936)])
    for i in range(6):
        x=.656+.02*i
        skin_edge(s,"lateral","belly",side,[(12.856,-x),(12.93,-x)],.0052,.0035)
    path=[(12.804,-1.025),(12.889,-.991),(12.982,-1.041)]
    stud_line(s,"belly",side,path,.051,.0068,"light")
    inset_belly(s,side,"fog",[(0.,13.337),(.074,13.394),(.123,13.345),
                  (.123,13.662),(.068,13.622),(.0,13.657)])
    frame=[(14.278,-.909),(14.538,-.909),(14.554,-1.071),(14.284,-1.062)]
    skin_edge(s,"fog","belly",side,frame,.0062,.0023,True)
    for j in range(5):
        y=14.323+.043*j
        skin_edge(s,"fog","belly",side,[(y,-.963),(y+.002,-1.012)],.008,.0021)
    for y in (12.35,13.112,13.823,14.523):
        skin_edge(s,"panel","belly",side,[(y,-.155),(y+.037,-.334),
                  (y-.022,-.415),(y,-.864)],.004,.00173)


def lower_pickups(s):
    # Off-centre angular projection and the small central lower fin.
    outer=[(.419,6.464),(.637,6.464),(.63,6.797),(.429,6.79)]
    c=skin_uv("belly",1,(6.586,-.541))
    baseline=[skin_uv("belly",1,(y,-x))+vec((0.,0.,.004))for x,y in outer]
    lip=[c+vec((x,y,z)) for x,y,z in ((-.051,-.108,-.024),(.051,-.108,-.024),
              (.083,.11,-.017),(-.083,.11,-.017))]
    top=[c+vec((x,y,z)) for x,y,z in ((-.034,-.077,-.077),(.034,-.077,-.077),
              (.044,.037,-.061),(-.044,.037,-.061))]
    grid(s,["panel","belt","panel","grey","cream","veil","panel","dark"],
            [baseline,lip,top],True,False,True,False)
    plate(s,"belt",top,True)
    n=skin_uv("belly",1,(13.032,0.)).z
    outline=[(.0,-.09),(.063,-.042),(.063,.046),(.0,.106),(-.063,.046),(-.063,-.042)]
    rows=[]
    for h,f in ((.022,1.),(.0,1.),(-.029,.877),(-.089,.813)):
        rows.append([(x*f,13.037+y*f-.05*h,n+h)for x,y in outline])
    grid(s,"panel",rows,True,True,True,False)
    rim=[(p[0],p[1],p[2]-.0018)for p in rows[-1]]
    grid(s,"panel",[rows[-1],rim],True,reverse=True,smooth=False)
    plate(s,"grey",rim,True)


def belly_engraving(root):
    s=batch(root,"ventral_seals")
    t=batch(root,"lower_projections")
    for side in (-1,1):
        lower_keel(s,side)
    inset_belly(s,1,"grey",[(.111,6.091),(.141,6.057),(.186,6.061),
                 (.214,6.095),(.203,6.13),(.142,6.142)])
    lower_pickups(t)
    painted_surface(s)
    painted_surface(t)


def warnings(root):
    inlet_lettering(root)
    inlet_panels(root)
    belly_engraving(root)


# Assembly: exterior
def position_lamp(s,side,face):
    c=wing_at(side,5.588,11.996,face)
    n=vec((.039*side,.047*face,face)).normalized()
    tone="green" if side<0 else "red"
    revolve(s,["lid","wing","lateral","fastener","steel","dark","silver",tone,tone,tone],
            c,n,[(-.017,.065),(-.008,.081),(.003,.072),(.012,.061),
                 (.015,.057),(.014,.049),(.018,.046),(.0181,.042),
                 (.028,.039),(.036,.028),(.039,.014)],38)
    u,v,w=basis(n,Y)
    for i in range(8):
        a=TAU*i/8.
        p=c+n*.014+(u*math.cos(a)+v*math.sin(a))*.052
        rod(s,"fastener",p,p+.0014*n,.0022,9)
    block(s,"silver",c+.036*n,(.041,.007,.005),.0012,n,X,2)


def wing_lining(s,side,face):
    end=5.94
    front=[]
    rear=[]
    for x in line(2.073,end,44):
        a,b,c,d=wing_y(x)
        front.append((x,b+.045))
        rear.append((x,c-.073))
    for pts in (front,rear):
        stripe(s,"lid","wing",side,face,pts,.0041,.0016)
        small_studs(s,"panel","wing",side,face,pts,.0027,.056)
    for x in (2.236,2.916,4.391,5.247,5.819):
        a,b,c,d=wing_y(x)
        y=b+.091
        y1=c-.126
        if x==2.916:
            intervals0=((y,10.952),(11.88,y1))
        else:
            intervals0=((y,y1),)
        for m,n in intervals0:
            if n>m:
                path=[(x,m),(x-.049,lerp(m,n,.18)),(x-.049,lerp(m,n,.78)),(x,n)]
                stripe(s,"belt","wing",side,face,path,.0043,.00172)
                small_studs(s,"panel","wing",side,face,path,.0029,.087)
    outer=[(5.416,11.866),(5.607,11.798),(5.768,11.862),(5.782,12.17),
           (5.693,12.275),(5.451,12.347),(5.416,11.866)]
    stripe(s,"lid","wing",side,face,outer,.005,.00186)
    small_studs(s,"panel","wing",side,face,outer,.0031,.055)
    if face>0:
        panels=[[(2.237,9.321),(2.553,9.54),(2.537,10.184),(2.379,10.209),(2.228,10.083)],
                [(4.655,10.935),(4.826,11.053),(4.813,11.298),(4.617,11.249)],
                [(2.065,11.03),(2.169,10.91),(2.378,10.984),(2.384,11.481),(2.119,11.5)]]
        for panel in panels:
            pts=panel+[panel[0]]
            stripe(s,"belt","wing",side,face,pts,.0038,.00161)
            small_studs(s,"panel","wing",side,face,pts,.0025,.061)
    for x in (2.328,3.863,5.208):
        y=wing_y(x)[1]
        p=[(x-.053,y+.126),(x-.036,y+.099),(x+.037,y+.151),
           (x+.045,y+.179),(x-.053,y+.126)]
        stripe(s,"veil","wing",side,face,p,.0072,.00194)
    if face<0:
        for x in (2.824,4.767):
            y=wing_y(x)[2]
            path=[(x-.211,y-.021),(x-.211,y-.213),(x-.14,y-.414),
                  (x,y-.467),(x+.14,y-.447),(x+.211,y-.287),(x+.211,y-.101)]
            stripe(s,"lid","wing",side,face,path,.0046,.0017)
            small_studs(s,"panel","wing",side,face,path,.0029,.061)
        for x in (2.454,4.126,5.184):
            for y in (wing_y(x)[1]+.327,wing_y(x)[2]-.43):
                circle=[(x+.033*math.cos(t),y+.046*math.sin(t))for t in line(0.,TAU,21)]
                circle[-1]=circle[0]
                stripe(s,"belt","wing",side,face,circle,.0037,.0017)


def wing_details(root):
    lamp=batch(root,"tip_lights")
    s=batch(root,"wing_seams")
    for side in (-1,1):
        for face in (-1,1):
            position_lamp(lamp,side,face)
            wing_lining(s,side,face)
    flush(lamp,crease=34)
    painted_surface(s)


def spine_cap(s):
    # Low dorsal fairing immediately behind the rear bow.
    rows=[]
    for y,w,h in ((5.852,.016,.008),(5.915,.043,.044),(5.963,.055,.066),
                  (6.054,.052,.069),(6.126,.041,.041),(6.259,.019,.012),
                  (6.334,.007,.001)):
        z=profile(y)[2]-.004
        row=[]
        for j in range(31):
            a=j*PI/30.
            x=-w*math.cos(a)
            row.append((x,y,z+h*math.sin(a)**.63))
        row.extend(((w,y,z-.009),(-w,y,z-.009)))
        rows.append(row)
    grid(s,["belt","veil","light","wing","wing","belt"],rows,True,True)
    for side in (-1,1):
        p=vec((side*.046,5.951,profile(5.951)[2]+.027))
        rod(s,"silver",p,p+vec((side*.006,0.,.0)),.006,12,.001)
    # Discrete latch on the centre fairing behind it, with satin shoulders.
    c=skin_uv("crown",1,(7.112,.0))
    a=vec((0.,1.,-.132)).normalized()
    rows=[]
    for u,w,h in ((-.147,.007,.003),(-.102,.042,.014),(-.049,.049,.032),
                  (.047,.047,.031),(.107,.032,.011),(.166,.005,.001)):
        p=c+a*u
        rows.append([p+vec((w*math.sin(t),0.,h*math.cos(t)))for t in line(0.,TAU,29)[:-1]])
    grid(s,"belt",rows,True,True)


def dorsal_service(s,side):
    port=[(6.095,.377),(6.128,.361),(6.202,.357),(6.258,.384),
          (6.249,.415),(6.194,.43),(6.133,.416)]
    skin_fill(s,"grey","crown",side,port,.0024,5)
    skin_edge(s,"panel","crown",side,port,.0046,.0029,True)
    for j in range(4):
        y=6.131+j*.029
        skin_edge(s,"dark","crown",side,[(y,.379),(y+.002,.41)],.0071,.0037)
    p=[(5.808,.16),(5.998,.17),(6.118,.266),(6.117,.323),(5.933,.311),(5.805,.24)]
    skin_edge(s,"belt","crown",side,p,.0037,.0019,True)
    stud_line(s,"crown",side,p,.041,.0026,"panel",True)
    for off in (.012,.045):
        chain=[(4.963,.018+off),(5.191,.164+off),(5.218,.302+off),
               (5.28,.449+off),(5.22,.627+off),(5.38,.868+off)]
        skin_edge(s,"belt","crown",side,chain,.0033,.0017)
        if off<.02:
            stud_line(s,"crown",side,chain,.054,.0027,"panel")
    narrow=[(7.097,.173),(7.236,.118),(7.387,.119),
            (7.633,.183),(7.51,.222),(7.237,.227)]
    skin_edge(s,"belt","crown",side,narrow,.0038,.00186,True)
    stud_line(s,"crown",side,narrow,.05,.003,"lid",True)
    for v in (.414,.763):
        path=[(6.78,v),(7.563,v-.069),(7.997,v-.158),
              (8.46,v-.16),(9.014,v-.03),(10.104,v+.055),(11.33,v+.089)]
        skin_edge(s,"belt","crown",side,path,.0034,.0017)
        stud_line(s,"crown",side,path,.083,.0031,"lid")
    for y in (6.619,8.452,9.818,10.999):
        chain=[(y,.041),(y+.034,.209),(y-.047,.563),
               (y+.037,.746),(y-.021,.968)]
        skin_edge(s,"belt","crown",side,chain,.0032,.0017)
        stud_line(s,"crown",side,[(a+.027,b)for a,b in chain],.074,.0029,"lid")
    for y,w in ((7.37,.069),(8.749,.123),(10.18,.119),(11.419,.11)):
        shape=[(y-.168,.0),(y-.085,w),(y+.11,w),(y+.162,.0)]
        if 9.<y<10.9:
            skin_fill(s,"veil","crown",side,shape,.0024,6)
        skin_edge(s,"lateral","crown",side,shape,.0039,.0022)
    for y in (6.066,7.297,9.061,10.827):
        track=[(y,.841),(y+.071,.803),(y+.392,.797),(y+.443,.847),
               (y+.373,.96),(y+.056,.957)]
        skin_edge(s,"belt","crown",side,track,.0032,.0019,True)
        stud_line(s,"crown",side,track,.06,.003,"lid",True)
    band=[(8.406,.833),(8.556,.558),(9.17,.523),(9.321,.492),
          (10.542,.479),(11.58,.435)]
    skin_edge(s,"belt","deck",side,band,.004,.0016)
    stud_line(s,"deck",side,band,.078,.0027,"lid")
    for y in (8.91,9.938,10.914,11.518):
        chain=[(y,.041),(y+.042,.381),(y,.447),(y+.014,.701)]
        skin_edge(s,"belt","deck",side,chain,.0035,.00186)


def spine_slots(s,side):
    for y in (13.426,13.711):
        shape=[(y-.065,.0),(y-.067,.302),(y-.046,.372),(y+.05,.372),
               (y+.073,.331),(y+.073,.0)]
        skin_fill(s,"grey",(0,1),side,shape,.002,6)
        skin_edge(s,"lateral",(0,1),side,shape,.0047,.0026)
        for j in range(8):
            t=.031+.042*j
            skin_edge(s,"dark",(0,1),side,[(y-.054,t),(y+.051,t)],.0077,.003,step=.019)
            skin_edge(s,"lid",(0,1),side,[(y-.054,t+.016),(y+.051,t+.016)],.0032,.0037)
    path=[(13.221,.0),(13.317,.573),(13.812,.571),(13.883,.02)]
    skin_edge(s,"belt",(0,1),side,path,.0049,.0024)
    stud_line(s,(0,1),side,path,.052,.0035,"panel")
    for y in (12.13,12.427,13.061,14.408,14.713):
        path=[(y,.038),(y+.03,.16),(y+.013,.446),
              (y-.013,.565),(y+.041,.741),(y-.021,.943)]
        skin_edge(s,"lateral",(1,1),side,path,.0042,.0022)
        stud_line(s,(1,1),side,[(t+.027,u)for t,u in path],.058,.0032,"panel")
        path=[(y,.021),(y+.017,.216),(y-.018,.731),(y+.058,.969)]
        skin_edge(s,"belt",(0,1),side,path,.0031,.0019)
    for u in (.184,.637):
        edge=[(11.89,u),(12.616,u+.026),(13.04,u+.026),
              (13.681,u-.04),(14.774,u-.06)]
        skin_edge(s,"belt",(1,1),side,edge,.0034,.0019)
        stud_line(s,(1,1),side,edge,.079,.0027,"panel")
    for y in (13.121,14.177):
        shape=[(y,.784),(y+.059,.699),(y+.273,.694),(y+.305,.806),
               (y+.225,.862),(y+.081,.865)]
        skin_edge(s,"lateral",(1,1),side,shape,.0037,.00195,True)
        stud_line(s,(1,1),side,shape,.061,.0029,"panel",True)
    for y in (14.061,14.446,15.002,15.743):
        path=[(y,.108),(y+.043,.527),(y-.041,.729),(y,.874)]
        skin_edge(s,"lateral",(2,1),side,path,.0044,.00195)
        stud_line(s,(2,1),side,path,.059,.0037,"panel")
    for u in (.186,.564):
        chain=[(14.074,u),(14.486,u+.023),(15.532,u+.122),(16.171,u+.14)]
        skin_edge(s,"belt",(2,1),side,chain,.0032,.00191)
    for u in (.428,.771):
        stud_line(s,(0,1),side,[(14.623,u),(14.915,u),
                  (15.173,u+.134),(15.428,u+.123)],.047,.0033,"panel")


def dorsal_fittings(root):
    fairing=batch(root,"dorsal_fairings")
    s=batch(root,"spine_seals")
    for side in (-1,1):
        dorsal_service(s,side)
        spine_slots(s,side)
    spine_cap(fairing)
    painted_surface(s)
    flush(fairing)


def exterior(root):
    wing_details(root)
    dorsal_fittings(root)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # The fin and fuselage carry different pearlescent vertex gradients.
    # Keep the warm outer petals distinct from the cooler collar.
    apply_finishes(root, [
        layer("alloy", "satin", .343, .50, .32, pitch=1.93),
        layer("alloy_gloss", "satin", .431, .451, .322, pitch=1.93),
        layer("radome", "satin", .122, .629, .257),
        layer("veil lid panel grey lateral wing", "satin", .203, .59, .28),
        layer("dark slate cap", "satin", .283, .536, .26),
        layer("fog primer", "satin", .095, .713, .316),
        layer("seal groove slot belt", "trim", .022, .735),
        layer("tinted", "glass", .526, .088, coat=(.698,.059)),
        layer("reflector visor", "glass", .448, .113, coat=(.6,.08)),
        layer("landing", "glass", .215, .087, coat=(.68,.06)),
        layer("silver steel fastener", "alloy", .867, .432, .384),
        layer("nickel", "alloy", .906, .372, .464, pitch=.49),
        layer("deep_metal", "temper", .738, .571, .518),
        layer("warm_metal", "temper", .81, .46, .554, pitch=.748),
        layer("char bronze", "temper", .782, .528, .584, pitch=.748),
        layer("smoked inside", "temper", .502, .702, .63),
        layer("hub cast", "paint", .139, .5, .36, coat=(.269,.18)),
        layer("charcoal cable", "trim", .032, .699),
        layer("chrome", "chrome", .976, .13),
        layer("rubber", "rubber", .013, .855, .643, colour="292b2e"),
        layer("contact", "rubber", .023, .767, .783, colour="393a3b"),
        layer("console coal glove bezel", "trim", .096, .66),
        layer("foam fabric olive", "weave", .012, .903, .557),
        layer("strap plum", "weave", .04, .826, .532, pitch=.041),
        layer("mark light", "satin", .148, .66, .196),
    ])
