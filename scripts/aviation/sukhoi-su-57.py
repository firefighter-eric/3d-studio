"""Su-57. Original exterior study informed by multiple public airshow views.

Coordinates are visual controls in metres from the front of the nose.
The aircraft sits on deployed landing gear with an empty cockpit.
+X points to port, −Y towards the nose in Blender. Published dimensions
are approximate. Section contours, finishes, gaps, cockpit fittings and
articulations are approximations for display, with no internal systems.
"""

L = 19.7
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
    for i, (p, d) in enumerate(zip(chain, tangents)):
        u = (u - d * d.dot(u)).normalized()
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
        r+=(.078 if radius>.35 else .051)*ease(.777,.488,r)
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
        across=(r-q).cross(n).normalized()*(width*.5)
        rows.append((p+depth*n-across,p+depth*n+across))
        bases.append((p-.00041*n-across,p-.00041*n+across))
    if closed:
        rows.append(rows[0])
        bases.append(bases[0])
    grid(s,key,rows)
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

def bands(kind,port):
    # Hand-laid steps in the blue-grey livery of the fourth prototype.
    # Each stripe records the changes of colour along a station line.
    if kind == "nose":
        return ((1.398,),(1.478,6.701,7.111,7.294,8.052),
                (1.533,6.983,7.113,7.293,8.052),(1.597,6.983,7.116),
                (1.626,6.294,6.51,6.978,7.119),
                (1.663,4.374,4.574,5.443,6.511,6.788,7.122),
                (1.737,3.944,4.17,4.374,4.574,5.443,6.511,6.788,7.131),
                (1.809,3.944,4.574,5.114,5.212,5.519,6.511,6.788,7.129),
                (1.849,3.521,4.574,5.114,5.212,5.519,8.102),
                (1.954,3.521,4.737,4.886,5.212,5.519,8.102),
                (2.018,3.118,3.337,3.902,4.737,4.886,8.102),
                (2.079,2.505,2.882,3.118,3.337,3.902,4.661,5.055,8.102),
                (2.113,2.505,2.882,3.118,3.337,3.448,4.661,5.055,8.102),
                (2.148,1.852,2.064,2.505,2.882,3.118,8.102),
                (2.183,1.852,2.19,2.481,8.102),
                (2.223,1.911,2.26,2.462,8.102),(3.501,2.048,8.102))
    if kind == "fin":
        return ((2.806,14.792,15.051,15.216,16.836,17.021,17.252),
                (2.943,15.213,16.763,16.925,17.135),
                (3.043,15.112,17.009),
                (3.159,15.204,16.767,17.005,17.264),
                (3.278,15.474,16.952),
                (3.402,15.605,16.786),
                (3.542,15.871,16.984),
                (3.687,15.727,16.571,16.644,16.931),
                (3.806,15.948,16.777),
                (3.927,16.139,16.597,16.737,16.804),
                (4.041,16.497,16.827),
                (4.151,16.128,16.788),
                (4.239,16.458,16.639),
                (4.7,))
    if kind == "inner":
        return ((2.801,14.807,14.961,15.213,16.887),
                (2.975,15.283,15.595,15.774,16.847),
                (3.122,15.362,17.123),
                (3.251,15.527,15.759,15.863,17.043),
                (3.362,15.699,17.155),
                (3.512,15.634,16.551,16.677,16.964),
                (3.622,15.902,16.501,16.746,16.954),
                (3.716,15.816,15.917,16.095,16.826),
                (3.883,16.146,16.968),
                (3.992,16.073,16.355,16.563,16.815),
                (4.092,15.883,16.753),
                (4.215,16.345,16.531),
                (4.76,))
    if kind == "jaw":
        return ((.116,2.613,2.917,3.367,5.199,5.497,7.994),
                (.234,3.109,3.579,4.102,6.093,6.859,8.135),
                (.361,3.406,3.741,5.149,5.667,5.821,6.549,7.204,8.094),
                (.536,6.712,6.978,7.561,8.098),
                (.658,6.063,6.821,7.509,8.033),(1.15,))
    if kind=="splitter":
        return ((1.377,6.162,6.463,7.331,7.886),
                (1.451,6.602,7.851),(1.507,6.639,6.989,7.249,7.791),
                (1.58,6.766,7.389),(1.673,6.972,7.325),
                (2.33,))
    if kind=="door":
        return ((1.114,11.437,12.909),
                (1.205,11.371,12.931),
                (1.297,11.004,11.186,11.479,12.927),
                (1.375,10.846,12.948),
                (1.462,10.329,10.71,11.24,12.908),
                (1.566,10.539,10.906,11.066,12.933),
                (1.673,10.138,12.962),
                (1.867,11.058,11.436,11.728,12.915),
                (2.416,10.887,12.94))
    if kind=="lip":
        return ((1.249,10.527,14.448),
                (1.344,10.128,10.645,11.033,14.324),
                (1.417,10.311,10.71,11.403,14.617),
                (1.573,10.73,10.98,11.369,14.277),
                (1.776,11.25,11.728,12.358,14.311),(3.28,11.877,14.463))
    if kind == "under":
        return ((.121,2.137,2.394,2.695,3.055,3.292,3.551,3.774,17.917),
                (.237,2.719,2.993,3.295,3.65,4.342,17.599,17.841,18.184),
                (.359,3.011,3.892,4.234,17.988),
                (.462,3.768,4.154,4.452,4.856,5.472,18.084),
                (.561,4.182,4.466,4.791,5.867,6.714,18.004),
                (.677,4.429,4.937,6.169,7.416,8.133,17.911),
                (.819,5.642,6.098,6.851,8.337,8.684,17.932),
                (1.066,5.552,6.117,6.581,7.027,8.706,18.339),
                (1.294,6.302,6.783,9.056,17.961),
                (1.523,10.486,10.862,11.243,17.942),
                (1.669,10.11,10.883,11.793,12.137,12.456,17.942),
                (1.883,10.274,10.691,11.174,17.942),
                (2.153,9.637,9.982,11.891,17.942),
                (2.317,10.005,10.616,11.724,17.942),
                (2.513,10.284,10.686,11.105,11.687,12.125,17.737),
                (2.694,11.122,11.593,12.244,16.983),
                (2.841,11.471,16.583,16.745,17.169),
                (3.001,11.773,12.156,12.335,15.897,16.279,16.734),
                (3.167,11.981,16.412),
                (3.329,11.665,12.121,12.694,15.802),
                (3.471,12.271,16.551),
                (3.634,12.718,15.775),
                (3.794,12.542,15.773,15.988,16.328),
                (3.942,12.134,12.415,12.917,15.621,15.905,16.262),
                (4.114,12.624,13.164,13.341,15.921),
                (4.267,12.921,13.822,14.236,16.023),
                (4.416,12.775,15.446,15.717,15.881),
                (4.556,13.144,15.942),
                (4.718,13.592,15.701),
                (4.887,13.116,13.289,13.795,15.453),
                (5.047,13.921,15.857),
                (5.213,14.123,14.632,14.757,15.536),
                (5.391,14.743,15.468),
                (5.547,14.865,15.683),
                (5.698,14.791,15.257),
                (7.1,))
    # The two wings and opposite fillets carry different stepped edges.
    # Follow the asymmetric patches seen in the overhead view of 054.
    core=((.312,4.899,17.463,18.369,18.642),
          (.447,4.899,17.159,17.406,17.668,18.019,18.727),
          (.629,4.899,17.644,18.227,18.678),
          (.713,4.899,7.945,8.179,18.377),
          (.811,4.899,6.417,6.683,7.221,7.483,7.881,8.718,18.377),
          (.924,7.584,7.763,8.491,18.377))
    if port:
        return core+(
            (1.118,8.451,18.347),
            (1.251,7.949,8.341,9.304,18.347),
            (1.414,9.189,9.597,9.924,18.347),
            (1.789,9.794,18.347),
            (1.941,11.021,17.219),
            (2.083,10.358,10.901,11.021,17.438),
            (2.217,11.023,17.977),
            (2.378,11.914,17.163),
            (2.566,11.069,11.452,12.352,16.539,16.826,17.738),
            (2.603,10.771,11.452,12.352,17.517),
            (2.746,10.771,11.452,11.596,16.584,16.882,17.416),
            (2.898,11.596,16.975),
            (2.965,11.509,11.994,12.861,16.861),
            (3.131,13.273,16.518),
            (3.169,12.135,12.791,13.273,16.518),
            (3.269,11.893,12.791,13.174,16.615),
            (3.317,11.893,12.211,12.948,16.615),
            (3.385,12.948,16.317),
            (3.501,12.449,12.774,12.948,16.317),
            (3.602,12.948,13.139,13.748,16.318),
            (3.665,12.943,13.355,13.748,16.318),
            (3.847,12.495,16.236),
            (3.925,12.768,15.411),
            (3.988,13.074,15.411),
            (4.156,13.796,15.742),
            (4.224,13.171,15.708),
            (4.291,13.171,15.13,15.529,15.708),
            (4.391,13.658,15.711),
            (4.551,13.658,13.924,14.237,15.213),
            (4.659,13.451,15.213),
            (4.814,13.863,15.556),
            (4.897,13.863,14.962,15.137,15.443),
            (4.959,14.323,15.451),
            (5.062,14.045,14.272,14.323,15.451),
            (5.243,14.323,14.909),
            (5.362,14.323,14.909,15.086,15.384),
            (5.463,14.323,14.909),
            (7.32,))
    return core+(
        (1.137,7.844,18.347),
        (1.247,7.792,8.193,8.385,18.347),
        (1.331,7.891,18.347),
        (1.438,8.118,18.347),
        (1.524,9.271,18.347),
        (1.596,8.628,8.966,9.271,18.347),
        (1.699,8.111,9.031,9.114,18.347),
        (1.862,9.114,17.523),
        (1.913,9.435,17.22),
        (2.088,10.629,17.438),
        (2.264,11.355,17.977),
        (2.324,9.914,10.417,11.356,17.164),
        (2.388,10.157,11.059,11.998,17.738),
        (2.449,10.157,11.059,12.112,17.738),
        (2.526,11.368,11.792,12.119,17.512),
        (2.714,11.079,16.584,16.882,17.362),
        (2.811,12.118,16.973),
        (2.961,12.633,16.759),
        (3.176,11.817,16.527),
        (3.271,12.892,16.679),
        (3.456,13.117,16.331),
        (3.537,12.229,16.324),
        (3.631,12.229,12.797,13.44,16.317),
        (3.773,12.522,12.824,13.177,16.331),
        (3.921,12.522,16.332),
        (4.042,13.355,15.478),
        (4.184,12.837,13.441,13.653,15.478),
        (4.223,12.837,13.441,13.948,15.478,15.726,15.965),
        (4.331,13.948,15.478),
        (4.371,13.794,15.629),
        (4.497,13.402,15.937),
        (4.56,13.298,14.167,14.368,15.937),
        (4.614,13.489,13.99,14.242,15.937),
        (4.719,13.489,13.99,14.355,15.324),
        (4.844,13.788,15.149),
        (4.948,14.388,15.173,15.247,15.615),
        (5.021,14.297,15.616),
        (5.179,13.968,15.184),
        (5.326,14.318,15.184),
        (5.473,14.844,15.184),
        (5.605,14.37,15.194),
        (5.697,14.756,15.524),
        (5.741,15.037,15.524),
        (7.32,))


def cut_band(pts, uv, cut, axis, corners, links):
    # Insert livery boundaries *in* the shell. Neighbouring polygons
    # share the same new vertices, right around a curved inlet or fin.
    left, right = [], []
    a = corners[-1]
    da = uv[a][axis]-cut
    for b in corners:
        db = uv[b][axis]-cut
        if (da < -.00010 and db > .00010) or (db < -.00010 and da > .00010):
            edge = (min(a,b), max(a,b), cut)
            if edge not in links:
                links[edge] = len(pts)
                t = da / (da-db)
                pts.append(tuple(lerp(u,v,t) for u,v in zip(pts[a],pts[b])))
                uv.append(tuple(lerp(u,v,t) for u,v in zip(uv[a],uv[b])))
            left.append(links[edge])
            right.append(links[edge])
        if db < .00010:
            left.append(b)
        if db > -.00010:
            right.append(b)
        a,da = b,db
    if len(left)<3 or len(right)<3:
        return (corners,)
    return (left,right)


def index_after(array, key):
    a,b=0,len(array)
    while a<b:
        i=(a+b)//2
        if key<array[i]:
            b=i
        else:
            a=i+1
    return a


def enamel(s, kind, rows, reverse=False, closed=False):
    # Orient pixels along the fuselage even on oblique flying surfaces.
    # Clip the local grid against both families of stripe boundaries.
    table = bands(kind,rows[-1][-1][0]>=0.)
    dark = [row[1:] for row in table]
    y0 = min(p[1] for row in rows for p in row)
    y1 = max(p[1] for row in rows for p in row)
    pts = [tuple(p) for row in rows for p in row]
    if kind in ("fin","inner","splitter","lip","door"):
        uv = [(z,y) for x,y,z in pts]
    elif kind=="nose":
        uv = [(z-.161*(y-2),y) for x,y,z in pts]
    else:
        uv = [(abs(x),y) for x,y,z in pts]
    n = len(rows[0])
    w = n if closed else n-1
    faces = [(j+i*n,(j+1)%n+i*n,(j+1)%n+(i+1)*n,j+(i+1)*n)
             for i in range(len(rows)-1) for j in range(w)]
    stops = [row[0] for row in table]
    v0,v1=min(p[0] for p in uv),max(p[0] for p in uv)
    a=index_after(stops,v0)
    b=min(len(table),index_after(stops,v1)+1)
    boundaries = sorted(set(y for row in dark[a:b] for y in row if y0<y<y1))
    for axis,cuts in enumerate((stops[a:b-1],boundaries)):
        if not cuts:
            continue
        pieces=[]
        links={}
        for f in faces:
            seq=[uv[i][axis] for i in f]
            i=index_after(cuts,min(seq)+.00010)
            high=max(seq)-.00010
            if i>=len(cuts) or cuts[i]>=high:
                pieces.append(f)
                continue
            while i<len(cuts) and cuts[i]<high:
                g=cut_band(pts,uv,cuts[i],axis,f,links)
                if len(g)==2:
                    pieces.append(g[0])
                    f=g[1]
                i+=1
            pieces.append(f)
        faces=pieces
    keys=[]
    for f in faces:
        v=sum(uv[i][0] for i in f)/len(f)
        y=sum(uv[i][1] for i in f)/len(f)
        row=min(len(dark)-1,index_after(stops,v))
        keys.append("denim" if index_after(dark[row],y)%2 else "chalk")
    mesh(s,keys,pts,faces,True,reverse)


def lacquer(s):
    # Slightly different pigments on opposite sides of a sharp pixel
    # boundary without a second skin or a depth offset. Use per-corner
    # values so that highlights can still run continuously along the shell.
    shades = {"denim":(.051,.114,.157), "chalk":(.754,.751,.699),
              "fog":(.451,.504,.521), "deep":(.034,.069,.109),
              "smoke":(.193,.239,.277), "stone":(.32,.36,.399), "opal":(.622,.658,.676),
              "oxide":(.317,.036,.019), "ink":(.025,.057,.078),
              "void":(.006,.008,.011), "buffer":(.743,.851,.804),
              "saffron":(.809,.302,.015), "silver":(.571,.603,.584)}
    tone=[shades[k] for k in s["slots"]]
    patina=[]
    for x,y,z in s["pts"]:
        v=.976+.021*math.sin(17.5*y+3*x+12*z)+.017*math.sin(66*x+8*z+2*y)
        v+=.015*math.sin(39.1*x-57.1*y+114*z)+.016*math.cos(165*x-7*y+75*z)
        v+=.016*math.sin(198*x+177*y+135*z)*math.sin(53*x-167*y+41*z)
        v-=.19*ease(1.997,1.282,z)*ease(7.6,13.4,y)
        v-=.15*ease(12.74,16.1,y)*ease(2.49,1.9,abs(x))*ease(2.527,2.128,z)
        patina.append(v)
    values=[]
    for face,k in zip(s["faces"],s["indices"]):
        r,g,b=tone[k]
        for i in face:
            v=patina[i]
            values.extend((v*r,v*g,v*b,1.))
    s["slots"]={"livery":0}
    s["indices"]=[0]*len(s["faces"])
    return flush(s,values,39,"CORNER")



def fore_profile(y):
    # Half-width at the chine, its height, keel, cockpit deck,
    # crown roundness, lower cheek flattening.
    return spline((
        (.009, .006,1.671,1.666,1.676,1.52,0.),
        (.059, .029,1.674,1.643,1.701,1.571,0.),
        (.309, .124,1.686,1.558,1.794,1.637,.012),
        (.775, .293,1.708,1.449,1.939,1.71,.049),
        (1.294,.426,1.739,1.364,2.077,1.78,.145),
        (1.832,.535,1.771,1.319,2.227,1.875,.306),
        (2.247,.602,1.796,1.307,2.349,1.972,.459),
        (2.57, .647,1.821,1.312,2.447,2.113,.541),
        (2.946,.688,1.854,1.318,2.541,2.161,.624),
        (3.317,.722,1.891,1.327,2.621,2.188,.718),
        (3.711,.756,1.923,1.34,2.714,2.213,.797),
        (4.032,.784,1.945,1.353,2.805,2.256,.821),
        (4.262,.804,1.956,1.36,2.858,2.213,.847),
        (4.692,.841,1.973,1.375,2.939,1.988,.888),
        (5.013,.872,1.988,1.383,3.043,1.997,.923),
        (5.304,.894,1.997,1.393,3.091,2.002,.957),
        (5.922,.963,2.026,1.414,3.006,1.974,1.),
        (6.711,1.038,2.047,1.449,2.891,1.895,1.),
        (7.589,1.134,2.062,1.495,2.761,1.808,1.),
        (8.241,1.242,2.078,1.523,2.701,1.78,1.)), y)


def cheek(profile,y,t,side,upper):
    w,h,keel,crown,n,k = profile
    t=abs(t)
    if upper:
        shoulder=lerp(t**n,1-math.sqrt(max(0.,1-t**2)),.24*(1-k))
        z=lerp(crown,h,shoulder)
    else:
        flared=clamp((t-.646)/.354)
        tread=.082*t**2.18+.918*flared**1.489
        z=lerp(keel,h,lerp(t**2.107,tread,k))
    return vec((side*w*t,y,z))


def sill(y):
    return spline(((2.525,.093),(2.603,.184),(2.824,.308),(3.207,.414),
                   (3.638,.473),(4.04,.481),(4.398,.488),(4.783,.464),
                   (5.011,.367),(5.142,.241),(5.214,.12)),y)[0]


def screen_y(t,u):
    # The bow leans back as it descends to the side rails.
    return t+u*u*spline(((2.525,0.),(3.26,.131),(3.782,.232),
                         (4.342,.186),(4.948,-.028),(5.214,0.)),t)[0]


def screen(t,u):
    y=screen_y(t,u)
    p=fore_profile(y)
    w=sill(y)
    base=cheek(p,y,w/p[0],1,True).z
    apex=spline(((2.525,2.441),(2.633,2.489),(2.978,2.664),
                 (3.334,2.861),(3.782,3.111),(4.063,3.194),
                 (4.238,3.214),(4.482,3.203),(4.858,3.162),
                 (5.072,3.124),(5.214,3.092)),t)[0]
    q=u*u
    k=ease(2.661,3.911,t)*ease(5.214,4.97,t)
    return vec((u*w,y,lerp(base,apex,1-q*(1-k*.451+k*.451*q*q*q))))


def screen_normal(t,u):
    a=screen(t+.0008,u)-screen(t-.0008,u)
    b=screen(t,u+.0008)-screen(t,u-.0008)
    return b.cross(a).normalized()


def shield(t,u,h=0.):
    return screen(t,u)+screen_normal(t,u)*h


def skin_uv(zone,sign,p):
    y,t=p
    if zone in ("chine","jaw"):
        return cheek(fore_profile(y),y,t if zone=="chine" else 1-t,sign,zone=="chine")
    if zone in ("dorsal","keel"):
        return deck_point(y,deck_values(y),t if zone=="dorsal" else 1-t,sign,zone=="dorsal")
    if zone in ("shoulder","underwing"):
        return shoulder_point(y,t if zone=="shoulder" else 1-t,sign,zone=="shoulder")
    if zone=="cowl":
        return duct_point(mouth(t),t,y,sign)
    if zone in ("wing","bottom_wing"):
        above=zone=="wing"
        x=t if above else -t
        a,b=wing_outline(x)
        f=math.sqrt(clamp((y-a)/(b-a)))
        h=.0183*ease(6.363,6.568,x)*math.sin(PI*f)
        return vec((x*sign,y,wing_z(x,y,above)+(h if above else -h)))
    if zone in ("tailplane","tailplane_under"):
        above=zone=="tailplane"
        return plane_point(t if above else -t,y,sign,above)
    if zone=="saddle":
        return saddle_point(y,vent_housing(y),t,sign)
    if zone=="hood_back":
        return shield(y,t*sign,.0032)
    if zone=="cheek_text":
        return cheek_number(y,-t,sign)
    if zone=="hot_metal":
        return hot_point(y,t,sign,0.)
    if zone in ("outer_fin","inner_fin"):
        outside=zone=="outer_fin"
        return fin_ink(y,-t if outside else t,sign,outside)
    raise ValueError(zone)



def deck_values(y):
    # Centerline deck and belly contours, half-width at the shoulder
    # and the section passing into the broad centre of the wing.
    return spline((
        (5.922,.963,3.006,2.026,1.414,.078),
        (6.57,1.023,2.914,2.11,1.447,.082),
        (7.244,1.054,2.825,2.192,1.488,.087),
        (7.69,1.046,2.771,2.23,1.482,.099),
        (8.233,1.023,2.707,2.258,1.538,.122),
        (8.698,.946,2.667,2.29,1.559,.151),
        (9.589,.904,2.607,2.314,1.601,.162),
        (10.331,.884,2.581,2.32,1.633,.171),
        (11.826,.864,2.527,2.352,1.695,.186),
        (12.851,.845,2.497,2.425,1.746,.232),
        (13.763,.844,2.481,2.502,1.775,.31),
        (14.264,.844,2.476,2.437,1.791,.48),
        (15.379,.842,2.511,2.441,1.816,.68),
        (16.68,.801,2.588,2.5,1.839,.756),
        (17.041,.774,2.599,2.446,1.845,.799),
        (17.843,.789,2.601,2.342,1.871,.843),
        (18.418,.734,2.572,2.291,1.946,.863),
        (18.789,.593,2.548,2.29,2.024,.881),
        (19.243,.327,2.461,2.322,2.159,.909),
        (19.601,.105,2.393,2.345,2.27,.922),
        (19.694,.009,2.361,2.347,2.33,.932)), y)


def deck_point(y,g,u,side,above):
    w,top,flank,low,roundness=g
    if above:
        f=lerp(u**1.974,u*u*(3.-2.*u),ease(5.922,7.244,y))
        wedge=.27*u+.338*u*u+.392*clamp((u-.523)/.477)
        f=lerp(f,wedge,ease(16.34,18.39,y))
        z=lerp(top,flank,f)
        t=ease(7.244,10.377,y)
        h=ease(10.14,14.264,y)
        slope=lerp(lerp(-.476,-.174,t),1.129,h)
        z+=w*slope*ease(5.922,7.244,y)*(u-1)*u**(2+6*h)*ease(16.031,14.264,y)
    else:
        mix=ease(6.321,8.213,y)
        u0=lerp(.646,.838,mix)
        slope=clamp((u-u0)/(1.-u0))
        f=lerp(lerp(.082,.038,mix)*u**2.18+lerp(.918,.962,mix)*slope**1.489,
               u**2.374,ease(17.231,18.817,y))
        z=lerp(low,flank,f)
    return vec((side*w*u,y,z))
def wing_outline(x):
    if x<=6.363:
        first=9.978+(x-3.136)*1.1471
    else:
        first=13.68+(x-6.363)*1.0785
    if x<3.815:
        aft=15.232+(x-3.136)*1.376
    elif x<6.562:
        aft=16.166-(x-3.815)*.1627
    else:
        aft=15.719-(x-6.562)*.925
    return first,aft


def wing_mid(x,y):
    # The outboard portion rises slightly towards the tip, more
    # noticeably along the painted aft edge than at the leading edge.
    a,b=wing_outline(x)
    f=clamp((y-a)/(b-a))
    t=clamp((x-3.136)/3.864)
    return 2.087+(y-9.978)*.029+.012*t+.061*t*t+.079*t**1.77*f**1.4


def wing_z(x,y,above):
    a,b=wing_outline(x)
    f=clamp((y-a)/(b-a))
    t=clamp((x-3.136)/3.864)
    heave=wing_mid(x,y)
    chord=(.0137+math.sqrt(f)*((1.-f)**.849)*2.236*lerp(.165,.033,t))
    return heave+(chord if above else -chord)


def shoulder_first(q):
    if q<.771:
        return lerp(7.244,8.237,q/.771)
    return lerp(8.237,9.978,(q-.771)/.229)


def arch(x):
    return spline(((.844,2.437),(.953,2.59),(1.128,2.739),(1.318,2.81),
                   (1.46,2.827),(1.602,2.81),(1.791,2.739),(1.966,2.59),
                   (2.082,2.474),(2.217,2.418),(2.557,2.363),(3.136,2.306)),x)[0]


def shoulder_point(y,q,side,above):
    g=deck_values(y)
    x=lerp(g[0],3.136,q)
    t=ease(7.244,10.377,y)
    if above:
        outside=wing_z(3.136,y,True)
        s0=lerp(-.476,-.174,t)
        top=lerp(g[2],outside,q*q*(3-2*q))
        top+=(3.136-g[0])*q*(1-q)*((1.-q)*s0+.034*q)
        # Two local crowns form over the widely spaced nacelles.
        arc=arch(x)+(outside-2.306)*ease(2.517,3.136,x)
        delta=arch(g[0])-g[2]
        arc-=delta*(1-ease(g[0],1.312,x))
        z=lerp(top,arc,ease(10.14,14.264,y))
        if y<11.58:
            # Match the rear edge of the movable root panel. Fade the
            # crease into the central spine over the first few stations.
            start=shoulder_first(q)
            a=deck_values(start)
            d=wing_z(3.136,start,True)
            slope=lerp(-.476,-.174,ease(7.244,10.377,start))
            local=lerp(a[2],d,q*q*(3-2*q))+(3.136-a[0])*q*(1-q)*((1-q)*slope+.034*q)
            target=lerp(2.192,2.126,q/.771) if q<.771 else lerp(2.126,2.1007,(q-.771)/.229)
            z+=(target-local)*ease(start+1.546,start,y)
    else:
        outside=wing_z(3.136,y,False)
        base=spline(((7.244,1.923),(7.993,1.888),(8.794,1.865),(9.978,1.816),
                     (11.478,1.738),(12.687,1.786),(14.264,1.988),(15.232,2.154)),y)[0]
        z=lerp(base,outside,q*q*(3.-2.*q))
        z+=.029*(1.-t)*(q-.27)
        z-=.071*ease(.581,.771,q)*ease(1.,.771,q)*ease(10.3,8.237,y)
        z+=.114*ease(.563,.0,q)*ease(shoulder_first(q)+.423,shoulder_first(q),y)
    return vec((side*x,y,z))


def foreplane_point(q,t,side,above):
    # The broad forward root panel is separate from the inlet below it.
    y0=lerp(5.932,7.617,q)
    x0=lerp(1.012,2.496,q)
    y1=lerp(7.22,8.21,q)
    x1=lerp(1.081,2.649,q)
    z0=lerp(2.048,2.013,q)
    y=lerp(y0,y1,t)
    x=lerp(x0,x1,t)
    rises=lerp(2.113,2.047,q)
    chord=lerp(.011,.079,math.sqrt(t))+.016*math.sin(PI*t)
    h=lerp(z0,rises,t)
    return vec((side*x,y,h+(chord if above else -chord)))



def mouth(t):
    # The inlet rim recedes on its lower and outboard faces.
    path=((-0.128,1.012,7.713,1.916),
          (0.,1.517,7.989,1.909),
          (.119,2.049,8.312,1.891),
          (.136,2.091,8.358,1.883),
          (.153,2.106,8.442,1.839),
          (.287,1.907,9.081,1.302),
          (.316,1.849,9.242,1.176),
          (.353,1.729,9.346,1.117),
          (.39,1.614,9.308,1.103),
          (.5,1.286,9.099,1.088),
          (.611,.938,8.861,1.092),
          (.652,.867,8.771,1.116),
          (.697,.882,8.601,1.232),
          (.836,.958,7.813,1.854),
          (.852,.964,7.742,1.902),
          (.872,1.012,7.713,1.916),
          (1.,1.517,7.989,1.909),
          (1.119,2.049,8.312,1.891))
    return vec(spline(path,t))


def duct_point(lip,t,q,side):
    # A rounded lip becomes a full nacelle. The lower contour remains
    # distinct right back to the metal fairing at the end of the cowl.
    s=math.sin(TAU*t)
    c=math.cos(TAU*t)
    y=lerp(lip.y,14.264,q)
    u=ease(8.239,13.82,y)
    k=clamp((y-lip.y)/(10.532-lip.y))
    xp=math.copysign(abs(s)**lerp(.628,1.,u),s)
    zp=math.copysign(abs(c)**lerp(.678,1.,u),c)
    x0=lerp(1.475,1.46,u)
    x=x0+xp*lerp(.677,.666,u)
    keel=spline(((8.367,1.131),(9.661,1.073),(10.099,1.021),(11.337,1.064),
                 (12.416,1.225),(13.381,1.324),(14.264,1.382)),y)[0]
    peak=spline(((8.317,1.971),(10.126,2.128),(11.343,2.186),
                 (12.63,2.415),(13.571,2.678),(14.264,2.823)),y)[0]
    z=lerp(keel,peak,.5+.5*zp)
    a=1.-(1.-k)**2.05
    return vec((side*lerp(lip.x,x,a),y,lerp(lip.z,z,a)))


def liner_point(t,side,offset,wx,wz):
    p=mouth(t)
    x=lerp(1.434,p.x,wx)
    z=lerp(1.503,p.z,wz)
    y=p.y+offset+(p.z-z)*.215
    return vec((x*side,y,z))



def wing_limits(x,region):
    y0,y1=wing_outline(x)
    leading=y0+.566
    trailing=15.326-(x-3.815)*.1627
    if region=="lead":
        return y0,leading-.011
    if region=="aft":
        return trailing+.012,y1
    if region=="center":
        return leading+.011,trailing-.012
    if region=="inner":
        return leading+.011,y1
    if region=="rail":
        return y0,y1
    raise ValueError(region)


def wing_shell(s,side,x0,x1,region,n,m,ends):
    columns=line(x0,x1,n)
    for above in (True,False):
        rows=[]
        for t in line(0.,1.,m):
            row=[]
            for x in columns:
                a,b=wing_limits(x,region)
                y=lerp(a,b,t*t if region in ("lead","rail") else t)
                z=wing_z(x,y,above)
                if x>6.363:
                    z+=(1 if above else -1)*.0183*ease(6.363,6.568,x)*math.sin(PI*t)
                row.append(vec((side*x,y,z)))
            rows.append(row)
        if region=="lead" or (region=="rail" and x1>6.363):
            key="chalk" if region=="lead" or x1<5. else "fog"
            grid(s,key,rows,reverse=(side<0)==above)
        else:
            enamel(s,"upper" if above else "under",rows,(side<0)==above)
        for cut in ("root","tip","front","rear"):
            if cut not in ends:
                continue
            if cut in ("root","tip"):
                rim=[r[0 if cut=="root" else -1]for r in rows]
            else:
                rim=rows[0 if cut=="front" else -1]
            y0=0 if cut in ("tip","front") else -1
            key="fog" if region in ("lead","rail") or cut=="rear" else "smoke"
            mid=[vec((x,y,wing_mid(abs(x),y)))
                 for x,y,z in rim]
            grid(s,key,[mid,rim],reverse=(side<0)!=(above!=(y0==0)))


def wing_pivot(root,part,side,x0,x1,action,angle,region):
    first=[]
    for x in (x0,x1):
        y=wing_limits(x,region)[1 if region=="lead" else 0]
        upper=(angle*side>0.) if region=="aft" else False
        z=wing_z(x,y,upper)
        first.append(vec((side*x,y,z)))
    return joint(root,part,first[0],action,first[1]-first[0],angle)



def fin_point(q,t,side,outer):
    a=lerp(14.477,16.197,q)
    b=lerp(17.413,16.831,q)
    y=lerp(a,b,t)
    z=lerp(2.607+.187*t,4.50,q)
    x=lerp(2.494+.052*t,3.332+.011*t,q)
    form=math.sqrt(t)*(1-t)**.938
    r=lerp(.013,.006,q)+.267*form*lerp(1.,.279,q)
    return vec((side*(x+(r if outer else -r)),y,z))


def fin_ink(y,z,side,outer):
    # Map the markings onto the same swept and canted patch as the fin.
    q=(z-2.69)/1.81
    for step in range(5):
        t=clamp((y-14.477-1.72*q)/(2.936-2.302*q),.00007,.99993)
        q=clamp((z-2.607-.187*t)/(1.893-.187*t),.00004,.99996)
    return fin_point(q,t,side,outer)


def badge(s,zone,side,y0,x0,radius,up):
    # Stacked colours of the star share edges, preserving the narrow
    # double outline on the compound curvature of the painted surface.
    contour=[]
    for j in range(10):
        a=PI*j/5
        b=PI*(j+1)/5
        ra=1. if not j%2 else .381966
        rb=1. if j%2 else .381966
        for k in range(6):
            u=lerp(ra*math.cos(a),rb*math.cos(b),k/6.)
            v=lerp(ra*math.sin(a),rb*math.sin(b),k/6.)
            contour.append((u*up[0]-v*up[1],u*up[1]+v*up[0]))
    p=(y0,x0)
    v=[skin_uv(zone,side,p)+.0029*skin_frame(zone,side,p)]
    faces=[]
    names=[]
    n=len(contour)
    for i,r in enumerate((.182,.356,.513,.684,.793,.964,1.)):
        for j,(a,b) in enumerate(contour):
            k=(y0+a*radius*r,x0+b*radius*r)
            v.append(skin_uv(zone,side,k)+.0029*skin_frame(zone,side,k))
            start=1+i*n+j
            stop=1+i*n+(j+1)%n
            faces.append((0,start,stop) if not i else (start-n,start,stop,stop-n))
            names.append("scarlet" if i<4 or i==6 else ("ink" if i==4 else "white"))
    mesh(s,names,v,faces,True,side>0)
    base=[skin_uv(zone,side,(y0+a*radius,x0+b*radius)) for a,b in contour]
    grid(s,"scarlet",[base,v[-n:]],True,reverse=side>0)


def vent_housing(y):
    # Rising outboard saddles and the separate tapered, pale fairings.
    return spline((
        (13.499,2.293,2.595,2.322,2.454,2.272),
        (13.847,2.214,2.681,2.318,2.509,2.177),
        (14.477,2.062,2.815,2.29,2.566,2.013),
        (15.413,1.995,2.853,2.269,2.623,1.951),
        (16.179,1.978,2.863,2.266,2.673,1.965),
        (17.048,1.985,2.864,2.257,2.727,2.054),
        (17.382,2.013,2.848,2.266,2.749,2.117),
        (17.794,2.071,2.808,2.27,2.614,2.163),
        (18.265,2.185,2.708,2.277,2.469,2.205),
        (18.732,2.382,2.597,2.287,2.335,2.258),
        (18.918,2.485,2.503,2.294,2.301,2.287)),y)


def saddle_point(y,g,t,side):
    a,b,mid,high,low=g
    sn=math.sin(t*TAU)
    cs=math.cos(t*TAU)
    w=lerp(.77,.95,ease(17.413,18.9,y))
    # The fairing has a shallow chine, not a circular cross section.
    v=math.copysign(abs(sn)**w,sn)
    x=lerp(a,b,.5+.5*v)+.085*cs*cs*ease(18.8,17.4,y)
    f=abs(cs)**lerp(1.384,1.93,ease(17.401,18.74,y))
    z=lerp(mid,high if cs>0. else low,f)
    return vec((side*x,y,z))


def plane_edge(x):
    a=15.283+(x-2.89)*1.1351
    b=18.87-(x-2.89)*.1756 if x<=4.771 else 18.54-(x-4.771)*3.479
    return a,b


def plane_point(x,t,side,above):
    f=(x-2.89)/2.116
    a,b=plane_edge(x)
    y=lerp(a,b,t)
    mid=2.246+.024*(y-15.283)/3.57+.034*f
    r=.0072+.269*math.sqrt(t)*(1.-t)**.91*(1.-.96*f)
    return vec((side*x,y,mid+(r if above else -r)))



def collar_profile(y):
    # Radii are visual controls, and the inner end is intentionally blank.
    return spline((
        (14.261,2.104,.665,.719,.129,.107,.091),
        (14.307,2.106,.667,.721,.208,.182,.155),
        (14.572,2.114,.666,.718,.23,.173,.146),
        (14.93,2.121,.666,.71,.381,.306,.241),
        (15.319,2.125,.664,.697,.345,.262,.181),
        (15.691,2.128,.661,.678,.235,.217,.199),
        (15.736,2.128,.659,.675,.197,.16,.135),
        (15.767,2.129,.658,.673,.32,.262,.212),
        (16.116,2.13,.656,.653,.31,.239,.205),
        (16.47,2.143,.649,.641,.238,.205,.179),
        (16.721,2.158,.644,.636,.328,.254,.171),
        (16.816,2.164,.64,.632,.212,.198,.177),
        (16.887,2.17,.634,.63,.159,.136,.117),
        (16.914,2.173,.634,.629,.112,.138,.193),
        (16.984,2.179,.631,.625,.109,.124,.171),
        (17.033,2.183,.628,.622,.171,.148,.117),
        (17.126,2.193,.622,.615,.273,.206,.149),
        (17.287,2.213,.608,.607,.218,.189,.152),
        (17.354,2.218,.598,.598,.14,.123,.108)),y)


def hot_point(y,t,side,raise_by):
    z,a,b,r,g,k=collar_profile(y)
    w=TAU*t
    n=clamp((y-14.297)/1.429)
    ridge=.004*(1.-math.cos(n*17*TAU))
    f=raise_by+ridge
    return vec((side*(1.46+math.sin(w)*(a+f)),y,z+math.cos(w)*(b+f)))


def heat_tint(value,r,g,b,y,t):
    # Variation follows the grain of individual rings and panel joints.
    q=math.sin(t*17.41+7.317*y)
    h=math.sin(117*y+t*198.02)+math.cos(159*y+t*78.03)
    v=value*(.949+.086*q+.023*h+.074*math.sin(397.3*y+t*9))
    v*=.969+.109*math.sin(t*11.23)*math.cos(y*8.82)
    pink=math.sin(t*28.715+23.41*y)*.067
    return (v*r*(1.-pink),v*g,v*b*(1.+pink),1.)


def exit_point(side,y,w,r):
    z=2.218+.046*ease(17.406,18.391,y)
    r*=1.-.021*ease(17.7,18.379,y)
    return vec(((1.46+r*math.sin(w))*side,y,z+r*math.cos(w)))



def cheek_number(y,z,side):
    if y<=5.922:
        g=fore_profile(y)
        q=clamp((g[3]-z)/(g[3]-g[1]))**(1./g[4])
        return cheek(g,y,q,side,True)
    g=deck_values(y)
    a,b=0.,1.
    for j in range(17):
        t=.5*(a+b)
        if deck_point(y,g,t,side,True).z>z:
            a=t
        else:
            b=t
    return deck_point(y,g,.5*(a+b),side,True)



def maintenance_cross(s,side,x,y):
    for j in (-1,1):
        path=[(y-.023,x-j*.023),(y+.023,x+j*.023)]
        skin_edge(s,"oxide","wing",side,path,.005,.0019+j*.0004,False,.023)


def hinge_blanking(s,side,x0,x1,front):
    rows=[]
    for x in line(x0,x1,54):
        y=wing_limits(x,"lead" if front else "aft")[1 if front else 0]
        a=wing_z(x,y,True)
        b=wing_z(x,y,False)
        if front:
            points=[(y+.021,b+.004),(y+.008,b+.006),(y+.007,a-.011),(y+.021,a-.007)]
        else:
            points=[(y-.015,b+.009),(y-.026,b+.005),(y-.026,a-.008),(y-.008,a-.008)]
        rows.append([vec((side*x,u,z))for u,z in points])
    grid(s,"ink",rows,True,True,reverse=side>0)



def survey_disc(s,zone,side,p,r=.027):
    # Small segmented calibration target visible on prototype photos.
    n=skin_frame(zone,side,p)
    u,v,d=basis(n)
    c=skin_uv(zone,side,p)+n*.0019
    rim=[]
    for t in line(0.,TAU,36)[:-1]:
        rim.append(c+(u*math.sin(t)-v*math.cos(t))*r)
    grid(s,"saffron",[[a-n*.003 for a in rim],rim],True)
    plate(s,"saffron",rim)
    c+=n*.0008
    ring=[c+(a-c+n*.0008)*.811 for a in rim]
    mesh(s,["void" if (i//9)%2 else "saffron" for i in range(36)],[c]+ring,
         [(0,i+1,(i+1)%36+1)for i in range(36)])
    rod(s,"saffron",c,c+n*.0006,r*.128,12)


def access_legend(s,zone,side,p,w,h,key):
    y,t=p
    edge=[(y-w*.5,t-h*.5),(y+w*.5,t-h*.5),(y+w*.5,t+h*.5),(y-w*.5,t+h*.5)]
    skin_edge(s,key,zone,side,edge,.0032,.0021,True)
    for j in range(3):
        for i in range(4):
            y0=y-w*(.44-i*.224)
            t0=t+h*(.296-.289*j)
            skin_edge(s,key,zone,side,[(y0,t0),(y0+w*(.151+.01*((i+2*j)%5)),t0)],
                      .0033,.0023)



def hinge_bulge(s,side,x0,on_flap):
    # The small fairings at the two hinge lines are split at the joint.
    # Their aft sections travel with the panel below each moving surface.
    inner=x0<4.9
    if on_flap:
        stations=((0.,.891,.854),(.068,.971,.881),(.207,.942,.813),
                  (.573,.569,.456),(.934,.135,.101),(1.,.029,.021))
    else:
        stations=((0.,.024,.018),(.083,.121,.099),(.543,.676,.583),
                  (.814,.921,.872),(.959,.998,.994),(1.,.869,.863))
    rows=[]
    for t in line(0.,1.,30):
        w,h=spline(stations,t)
        w*=.162 if inner else .117
        h*=.167 if inner else .131
        row=[]
        for a in line(0.,PI,28):
            x=x0+w*math.cos(a)
            y0=15.326-(x-3.815)*.1627
            y1=wing_outline(x)[1]
            if on_flap:
                y=lerp(y0+.028,y1-.047,t)
            else:
                y=lerp(y0-(1.422 if inner else .884),y0-.021-.0085*math.sin(a),t)
            z=wing_z(x,y,False)+.0023-h*math.sin(a)**1.199
            row.append(vec((side*x,y,z)))
        rows.append(row)
    if on_flap:
        grid(s,"fog",rows[:3],reverse=side<0)
        grid(s,"stone" if not inner else "opal",rows[2:6],reverse=side<0)
        grid(s,"chalk",rows[5:],reverse=side<0)
    else:
        grid(s,"denim",rows[:-2],reverse=side<0)
        grid(s,"smoke",rows[-3:],reverse=side<0)
    for i in (0,-1):
        plate(s,"deep" if (i==0)==on_flap else "fog",rows[i],(side<0)!=(i==0))
    if not on_flap:
        for row in (rows[17],rows[27]):
            conduit(s,"deep",row[1:-1],.0029,7)
    else:
        conduit(s,"smoke",rows[5][1:-1],.0023,7)


def cap_markings(s,side):
    # A narrow gray cover follows the ridge, with small calibration
    # targets on the tip and both sides of the tail cone.
    top=[(17.436,.0014),(17.439,.259),(18.302,.284),(18.362,.169),(18.36,.0014)]
    skin_edge(s,"deep","dorsal",side,top,.018,.0024,False,.014)
    skin_fill(s,"stone","dorsal",side,top,.0031,36)
    stud_line(s,"dorsal",side,[(17.476,.231),(18.296,.254)],.068,.0054,"smoke")
    path=[(17.903,.43),(18.228,.466),(18.231,.776),(17.901,.724)]
    skin_fill(s,"smoke","dorsal",side,path,.0032,15)
    skin_edge(s,"deep","dorsal",side,path,.007,.0036,True,.018)
    for i in range(8):
        y=17.951+i*.0317
        t=.491+.0036*i
        skin_edge(s,"deep","dorsal",side,[(y,t),(y+.001,t+.172)],.009,.0048,False,.012)
    for zone in ("dorsal","keel"):
        for y in (15.126,17.145,18.759):
            dark="stone" if y>18. else "deep"
            skin_edge(s,dark,zone,side,[(y,.0013),(y,.991)],.0051,.0019,False,.018)
            if y>18.:
                stud_line(s,zone,side,[(y-.026,.097),(y-.029,.957)],.104,.0052,"smoke")
    survey_disc(s,"keel",side,(19.037,.128),.029)
    survey_disc(s,"keel",side,(19.051,.616),.019)
    if side>0:
        survey_disc(s,"dorsal",side,(19.013,.007),.029)
        for q in (-1,1):
            p=skin_uv("dorsal",1,(19.145,.002))
            v=vec((.027,.028*q,-.006*q))
            rod(s,"smoke",p-v,p+v,.0027,9)
        flush_fastener(s,"ink","dorsal",side,(16.217,.008),.022)
    for y,q in ((14.725,.519),(16.591,.212),(16.777,.509),(18.589,.658)):
        flush_fastener(s,"stone","dorsal",side,(y,q),.0064)
    for coords in (
        [(14.277,.133),(15.402,.125),(16.927,.162),(17.425,.243)],
        [(14.288,.837),(15.061,.864),(15.619,.851),(16.997,.778),(17.739,.868)],
        [(16.496,.303),(16.781,.307),(16.903,.416),(16.878,.521),(16.49,.558)],
        [(17.796,.406),(17.742,.372),(17.434,.365)]):
        skin_edge(s,"smoke","dorsal",side,coords,.0043,.0016)
    stud_line(s,"dorsal",side,[(14.656,.812),(16.169,.787),(17.239,.764)],.053,.0041,"smoke")


# Assembly: front_shell
def colours(root):
    material("livery","D8E0D5",.158,.41,paint=True)
    for key,color in (
        ("denim","3F5F71"),("chalk","E0E1DD"),("fog","AFBABD"),("stone","9CA5AB"),
        ("deep","324957"),("ink","121B22"),("slot","10141A"),("matte","22272E"),
        ("lateral","5C6D7B"),("seal","414B51"),("groove","495B62"),("crest","D7DFDD"),
        ("white","F4F1DE"),("scarlet","B42124"),("brick","912421"),("amber","E58A22"),
        ("typo","2A3D50"),("stencil","6E7076"),("stripe","A6A9A3"),
        ("tyre_stamp","9E8562"),("buffer","80999C"),("sage","658283"),
        ("coal","2A353F"),("foam","242727"),("fabric","48483D"),("strap","918665"),
        ("cream","CEBE8A"),("olive","685F44"),("jade","246849"),("plum","784835"),
        ("cable","14171A"),("glove","424C4E"),("console","152A30"),("bezel","354345"),
        ("cast","A2AAAC"),("primer","738582"),("hub","CCC9BA"),("guard","B6CAC4")):
        material(key,color,.123,.51)
    for key,color,metal,rough in (
        ("cone","E4EBE9",.084,.37),("charcoal","151D23",.119,.697),
        ("rubber","181A1C",.031,.824),("contact","282A2A",.045,.742),
        ("silver","C3CBCC",.77,.245),("chrome","DBD8D0",.921,.146),
        ("fastener","889096",.661,.335),("steel","555964",.79,.32),
        ("bronze","B18A62",.753,.32),("nickel","7F796E",.782,.379),
        ("char","504942",.74,.341),("deep_metal","282B2C",.558,.446),
        ("inside","AB9A81",.31,.551),("smoked","776D67",.512,.48),
        ("landing","F4EBC9",.491,.129),("visor","224349",.719,.126)):
        material(key,color,metal,rough)
    material("patina","887E71",.781,.352,paint=True)
    material("glass","68919E",.458,.147,.42,paint=True)
    material("reflector","53BE9E",.534,.101,.486)
    material("red","D91922",.47,.141,1.,1.82)
    material("green","31C5B1",.43,.15,1.,1.6)
    material("aqua","FDF9E6",.58,.182,1.,1.65)


def contour(root):
    radome=batch(root,"radome")
    ring=batch(root,"radome_join")
    sides=batch(root,"forebody")
    well=batch(root,"nose_well")
    tub=batch(root,"cockpit_shell")
    for sign in (-1,1):
        for upper in (True,False):
            reverse=(sign==-1)==upper
            for front,end in ((0.,1.809),(1.809,1.822)):
                rows=[]
                for y in line(front or .009,end,73 if not front else 5):
                    g=fore_profile(y)
                    row=[]
                    for t in line(0.,1.,48):
                        v=cheek(g,y,t,sign,upper)
                        if front:
                            inset=.0028*math.sin(PI*(y-front)/(end-front))
                            v-=vec((v.x,0.,v.z-g[1])).normalized()*inset
                        row.append(v)
                    rows.append(row)
                grid(ring if front else radome,"seal" if front else "cone",rows,reverse=reverse)
                if not front:
                    base=rows[0]
                    cap=[(0.,0.,1.671)]+base
                    mesh(radome,"cone",cap,[(0,i+2,i+1) for i in range(len(base)-1)],True,reverse)
            if upper:
                windows=((1.822,2.525,False),(2.525,5.244,True),(5.244,5.922,False))
            else:
                windows=((1.822,5.772,False),(5.772,5.922,True))
            for start,end,opening in windows:
                rows=[]
                nodes=intervals([start,end],.022)
                if opening and upper:
                    nodes=intervals([2.525,2.603,2.824,3.207,3.638,4.014,4.398,4.783,5.011,5.142,5.214,5.244],.013)
                support=[]
                for y in nodes:
                    g=fore_profile(y)
                    x0=(sill(y)+.007+.028*ease(4.96,5.244,y) if upper else .286) if opening else 0.
                    u0=x0/g[0]
                    row=[cheek(g,y,t,sign,upper) for t in line(u0,1.,54)]
                    if opening:
                        p=row[0]
                        inside=vec((p.x,p.y,1.686 if upper else 1.873))
                        support.append((p,inside))
                    rows.append(row)
                enamel(sides,"nose" if upper else "jaw",rows,reverse)
                if opening:
                    grid(tub if upper else well,"matte" if upper else "primer",
                         support,reverse=(sign==1)==upper)
                    grid(tub if upper else well,"coal" if upper else "cast",
                         [[vec((0.,v.y,v.z)),v] for p,v in support],reverse=reverse)
                    for y in (start,end) if upper else (start,):
                        g=fore_profile(y)
                        r=(sill(y)+.007+.028*ease(4.96,5.244,y) if upper else .286)/g[0]
                        edge=[cheek(g,y,t,sign,upper) for t in line(0.,r,22)]
                        other=[vec((p.x,p.y,1.686 if upper else 1.873)) for p in edge]
                        grid(tub if upper else well,"matte" if upper else "primer",
                             [edge,other],reverse=reverse==(y==start))
        row=[skin_uv("chine",sign,(y,1.)) for y in line(1.819,5.922,92)]
        conduit(ring,"fog",row,.0048,8)
    flush(radome)
    flush(ring)
    lacquer(sides)
    flush(tub)
    flush(well)


def glazing(root):
    fixed=batch(root,"windscreen")
    fixed_trim=batch(root,"windframe")
    node=joint(root,"canopy_hinge",(0.,5.298,3.111),"canopy",X,-29.)
    moving=batch(node,"hood")
    surround=batch(node,"canopy_frame")
    for win,frame,start,end,g0,g1 in (
        (fixed,fixed_trim,2.525,3.749,2.614,3.722),
        (moving,surround,3.778,5.214,3.811,4.89)):
        rows=[]
        for t in line(g0,g1,66):
            rows.append([screen(t,u) for u in line(-.948,.948,72)])
        grid(win,"glass",rows)
        edge=rows[0][:-1]+[row[-1] for row in rows[:-1]]+list(reversed(rows[-1][1:]))+[row[0]for row in reversed(rows[1:])]
        tint=[]
        for row in rows:
            for p in row:
                x,y,z=p
                glint=.518+.479*math.sin(y*3.393-1.272*x+z*.443)
                k=ease(.475,.177,abs(x))*glint
                tint.extend((.082+.137*k,.159+.118*k,.226+.128*k,1.))
        flush(win,tint)
        for a,b,lo,hi,amount in ((start,g0,-1.,1.,8),(g1,end,-1.,1.,12),
                                 (g0,g1,-1.,-.948,85),(g0,g1,.948,1.,85)):
            n=47 if lo==-1. and hi==1. else 7
            upper=[]
            lower=[]
            for t in line(a,b,amount):
                r0=[]
                r1=[]
                for u in line(lo,hi,n):
                    normal=screen_normal(t,u)
                    p=screen(t,u)
                    r0.append(p+normal*.0032)
                    r1.append(p-normal*lerp(.0263,.006,ease(4.92,5.191,t)))
                upper.append(r0)
                lower.append(r1)
            grid(frame,"denim",upper)
            grid(frame,"matte",lower,reverse=True)
            for j in (0,-1):
                grid(frame,"seal",[lower[j],upper[j]],
                     reverse=j!=0)
                grid(frame,"seal",[[r[j] for r in q]for q in (lower,upper)],reverse=(j==0))
        conduit(frame,"seal",edge,.0054,9,True,True)
        for t in (g0-.007,g1+.007):
            line1=[shield(t,u,.0037)for u in line(-.961,.961,87)]
            conduit(frame,"fog",line1,.0034,8)
        for side in (-1,1):
            line1=[shield(t,side*.963,.0044)for t in line(g0,g1,69)]
            conduit(frame,"fog",line1,.0024,8)
            for t in line(g0+.017,g1-.017,18):
                a=shield(t,side*.982,.003)
                n=screen_normal(t,side*.982)
                rod(frame,"stone",a-n*.001,a+n*.0012,.0032,10)
        if win==moving:
            for side in (-1,1):
                window=[(4.944,.876),(4.966,.502),(5.086,.464),(5.095,.913)]
                skin_fill(frame,"matte","hood_back",side,window,.0026,8)
                skin_edge(frame,"seal","hood_back",side,window,.007,.0031,True,.011)
        else:
            # A recessed rubber lip seals the windscreen against the
            # front of the canopy while still clearing it on the upswing.
            seal=[]
            gutter=[]
            for u in line(-.999,.999,94):
                limit=lerp(3.7755,3.752,ease(.637,.923,abs(u)))
                profile=[(3.744,-.001),(3.746,.0028),(limit-.003,.0022),
                         (limit,-.001),(limit-.0002,-.009),
                         (limit-.0017,-.019),(limit-.002,-.0263),(3.744,-.027)]
                seal.append([shield(t,u,h)for t,h in profile])
                gutter.append([shield(t,u,h)for t,h in ((3.732,-.036),(3.747,-.041),
                    (3.751,-.053),(3.792,-.054),(3.797,-.056),(3.797,-.061),
                    (3.739,-.061),(3.732,-.057))])
            grid(frame,"matte",seal,True,True,reverse=True)
            grid(frame,"seal",gutter,True,True,reverse=True)
        ridge=3.791 if win==moving else 3.738
        upper=[shield(ridge,u,-.0267)for u in line(-.97,.97,90)]
        lower=[shield(ridge,u,-.0468)for u in line(-.97,.97,90)]
        bar=[[p+vec((0.,.013,.0)),q+vec((0.,.013,.0)),q-vec((0.,.013,.0)),p-vec((0.,.013,.0))]
             for p,q in zip(upper,lower)]
        grid(frame,"sage",bar,True,True,reverse=True)
        for u in line(-.936,.936,19):
            p=shield(ridge,u,-.047)
            n=screen_normal(ridge,u)
            rod(frame,"seal",p+n*.002,p-n*.001,.0053,10)
        flush(frame)
    clamps=batch(root,"hinge_blocks")
    y,z=5.298,3.111
    for side in (-1,1):
        block(clamps,"seal",(side*.101,y,z-.036),(.044,.088,.071),.009)
        rod(clamps,"fastener",(side*.075,y,z),(side*.131,y,z),.019,32,.003)
        rod(clamps,"steel",(side*.078,y,z),(side*.133,y,z),.01,28,.002)
    flush(clamps)
    grip=batch(node,"hood_latch")
    rod(grip,"steel",(-.073,y,z),(.073,y,z),.015,42,.003)
    block(grip,"denim",(0.,5.227,3.111),(.097,.154,.021),.006)
    block(grip,"denim",(0.,5.181,3.10),(.109,.065,.042),.007)
    flush(grip)


def front_shell(root):
    colours(root)
    contour(root)
    glazing(root)


# Assembly: center_section
def spine(root):
    skin=batch(root,"spine")
    tail=batch(root,"stinger")
    tip=batch(root,"tail_cap")
    bay=batch(root,"forward_well")
    for side in (-1,1):
        for above in (True,False):
            reverse=(side==-1)==above
            for a,b,group in ((5.922,7.576,skin),(7.576,14.264,skin),
                              (14.264,18.759,tail),(18.759,19.694,tip)):
                rows=[]
                liner=[]
                for y in line(a,b,math.ceil((b-a)/.032)):
                    g=deck_values(y)
                    well=a==5.922 and not above
                    t=.286/g[0] if well else 0.
                    row=[deck_point(y,g,u,side,above) for u in line(t,1.,40)]
                    rows.append(row)
                    if well:
                        p=row[0]
                        edge=vec((p.x,y,1.873))
                        liner.append((p,edge,vec((0.,y,1.873))))
                if liner:
                    grid(bay,"primer",liner,reverse=side<0)
                    rim=liner[-1]
                    floor=[deck_point(b,g,u,side,above) for u in line(0.,t,13)]
                    grid(bay,"cast",[floor,[vec((p.x,p.y,1.873))for p in floor]],reverse=side<0)
                if group==tip:
                    grid(tip,"cone",rows,reverse=reverse)
                    edge=rows[-1]
                    mesh(tip,"cone",[(0.,19.7,2.346)]+edge,
                         [(0,i+1,i+2)for i in range(len(edge)-1)],True,reverse)
                elif group==tail:
                    enamel(tail,"upper" if above else "under",rows,reverse)
                else:
                    kind=("nose" if above else "splitter") if a==5.922 else ("upper" if above else "under")
                    enamel(skin,kind,rows,reverse)
        row=[deck_point(y,deck_values(y),1.,side,True)for y in line(17.85,19.679,58)]
        conduit(tip,"stone",row,.0028,8)
    lacquer(skin)
    lacquer(tail)
    flush(tip)
    flush(bay)


def web_patch(s,side,top,low,high,start,stop):
    rows=[]
    n=math.ceil((stop-(start if start else shoulder_first(low)))/.044)
    m=max(4,math.ceil((high-low)*66))
    for step in line(0.,1.,n):
        row=[]
        for q in line(low,high,m):
            y=lerp(shoulder_first(q) if start is None else start,stop,step)
            row.append(shoulder_point(y,q,side,top))
        rows.append(row)
    enamel(s,"upper" if top else "under",rows,(side<0)==top)


def shoulders(root):
    skin=batch(root,"wing_blend")
    gear=batch(root,"main_wells")
    for side in (-1,1):
        for low,high in ((0.,.565),(.565,.771),(.771,1.)):
            web_patch(skin,side,True,low,high,None,14.264)
            web_patch(skin,side,False,low,high,None,10.247)
            web_patch(skin,side,False,low,high,12.935,14.264)
        for low,high in ((0.,.483),(.935,1.)):
            web_patch(skin,side,False,low,high,10.247,12.935)
        for top in (True,False):
            web_patch(skin,side,top,.565,1.,14.264,15.232)
        rows=[]
        for y in line(10.247,12.935,38):
            e=shoulder_point(y,.483,side,False)
            f=shoulder_point(y,.935,side,False)
            rows.append((e,vec((e.x,y,2.102)),vec((f.x,y,2.122)),f))
        grid(gear,"primer",rows,reverse=side==1)
        for idx in (0,-1):
            r=rows[idx]
            lip=[shoulder_point(r[0].y,q,side,False)for q in line(.483,.935,19)]
            grid(gear,"cast",[lip,[r[1].lerp(r[2],q)for q in line(0.,1.,19)]],
                 reverse=(side==1)==(idx==0))
        return_lip=[]
        for y in line(7.244,14.264,147):
            edge=shoulder_point(y,0.,side,False)
            return_lip.append((edge,edge+vec((-.122*side,0.,.081))))
        grid(skin,"smoke",return_lip,reverse=side<0)
        plate(skin,"smoke",[return_lip[0][0],shoulder_point(7.244,0.,side,True),return_lip[0][1]],side<0)
        for left,right in ((0.,.771),(.771,1.)):
            per=[]
            for q in line(left,right,45):
                y=shoulder_first(q)
                per.append((shoulder_point(y,q,side,False),shoulder_point(y,q,side,True)))
            grid(skin,"fog",per,reverse=side==1)
        edge=[]
        for q in line(.565,1.,49):
            edge.append((shoulder_point(15.232,q,side,False),shoulder_point(15.232,q,side,True)))
        grid(skin,"smoke",edge,reverse=side==-1)
    lacquer(skin)
    flush(gear)


def forward_panels(root):
    for side in (-1,1):
        pivot=joint(root,"apex_hinge",(side*1.081,7.22,2.113),"leadingEdge",
                    (side*1.568,.99,-.066),side*12.5)
        leaf=batch(pivot,"root_panel")
        for above in (True,False):
            rows=[[foreplane_point(q,t,side,above) for q in line(0.,1.,39)]
                  for t in [0.,.0017,.006]+line(.011,1.,32)]
            grid(leaf,"chalk",rows,reverse=(side<0)==above)
        for a in (0.,1.):
            row=[]
            for q in line(0.,1.,39):
                row.append((foreplane_point(q,a,side,False),foreplane_point(q,a,side,True)))
            grid(leaf,"fog" if a==0. else "smoke",row,reverse=(side==1)==(a==0.))
            row=[]
            for t in [0.,.0017,.006]+line(.011,1.,32):
                row.append((foreplane_point(a,t,side,False),foreplane_point(a,t,side,True)))
            grid(leaf,"fog",row,reverse=(side==1)==(a==1.))
        line1=[foreplane_point(q,.101,side,True)+vec((0,0,.0008))for q in line(.067,.937,40)]
        conduit(leaf,"stone",line1,.00195,7)
        lacquer(leaf)


def ducts(root):
    outside=batch(root,"nacelles")
    lips=batch(root,"intake_lips")
    tunnels=batch(root,"intake_shadow")
    for side in (-1,1):
        theta=line(0.,1.,108)[:-1]
        rim=[(mouth(t),t) for t in theta]
        rows=[]
        for q in line(0.,1.,109):
            rows.append([duct_point(p,t,q,side) for p,t in rim])
        enamel(outside,"lip",rows,side<0,True)
        bevel=[]
        for a,b,c in ((0.,1.,1.),(-.004,.992,.989),(-.004,.961,.939),
                      (.003,.939,.899),(.018,.928,.879),(.042,.921,.874)):
            bevel.append([liner_point(t,side,a,b,c)for t in theta])
        grid(lips,["stone","fog","seal","steel","steel"],bevel,True,reverse=side>0)
        # Keep both dark returns below the wing root as its underside
        # descends. Keep the rim fixed and carry the two ribs with the liner.
        shade=[bevel[-1]]
        for q in line(0.,1.,36)[1:]:
            row=[]
            for t,p in zip(theta,bevel[-1]):
                end=vec((side*(1.489+.347*math.sin(TAU*t)),10.963,1.49+.222*math.cos(TAU*t)))
                row.append(p.lerp(end,q))
            shade.append(row)
        keys=["stone","lateral","lateral","seal","seal","seal"]
        keys+=["matte"]*7+["charcoal"]*10+["slot"]*13
        grid(tunnels,keys,shade,True,reverse=side>0)
        plate(tunnels,"slot",shade[-1],side>0)
        for q in (.21,.441):
            row=[p.lerp(r,q) for p,r in zip(shade[0],shade[-1])]
            conduit(tunnels,"slot",row,.0056,7,True,True)
    lacquer(outside)
    flush(lips)
    flush(tunnels)


def cowl_details(root):
    s=batch(root,"cowl_stencils")
    for side in (-1,1):
        area="cowl"
        skin_fill(s,"white",area,side,
                  [(.017,.168),(.053,.172),(.043,.322),(.022,.32)],.0022,7)
        for j in range(10):
            u=.174+j*.0132
            skin_fill(s,"amber" if j<4 else "brick",area,side,
                      [(.021,u),(.048,u),(.046,u+.011),(.021,u+.011)],.0032,3)
        skin_fill(s,"brick",area,side,
                  [(.021,.305),(.046,.305),(.06,.328),(.033,.314)],.0032,3)
        skin_edge(s,"stencil",area,side,[(.079,.183),(.323,.192),(.336,.24),(.339,.314),(.28,.328)],
                  .0034,.0013,False)
        for j in range(4):
            for i in range(4):
                u=.205+j*.0197
                k=.156+i*.0261
                skin_fill(s,"stencil",area,side,
                          [(k,u),(k+.0212,u),(k+.0212,u+.0158),(k,u+.0158)],.0021,3)
        for j in range(2):
            q=.423+j*.105
            skin_edge(s,"groove",area,side,[(q,.362),(q+.063,.362),(q+.061,.418),(q,.418)],
                      .0033,.0012,True)
        for j in range(11):
            p=(.119+j*.0081,.287)
            flush_fastener(s,"stone",area,side,p,.0058)
    flush(s)


def center_section(root):
    spine(root)
    shoulders(root)
    forward_panels(root)
    ducts(root)
    cowl_details(root)


# Assembly: swept_wing
def wing_decks(root):
    for side in (-1,1):
        base=batch(root,"main_wing")
        wing_shell(base,side,3.136,3.204,"rail",7,58,("tip","front","rear"))
        wing_shell(base,side,3.204,3.357,"inner",7,46,("front","tip","rear"))
        wing_shell(base,side,3.357,6.363,"center",106,52,("front","rear"))
        for x in (3.823,5.163):
            hinge_bulge(base,side,x,False)
        lacquer(base)
        end=batch(root,"wingtip")
        wing_shell(end,side,6.363,6.562,"rail",12,44,("root","front","rear"))
        wing_shell(end,side,6.562,7.,"rail",22,44,("tip","front","rear"))
        lacquer(end)


def flaps(root):
    faces=("root","tip","front","rear")
    for side in (-1,1):
        p=wing_pivot(root,"leading_hinge",side,3.22,6.341,"leadingEdge",9.*side,"lead")
        s=batch(p,"leading_slat")
        wing_shell(s,side,3.22,6.341,"lead",84,31,faces)
        for x in (3.464,4.532,5.709,6.047,6.242):
            y=wing_outline(x)[0]
            skin_edge(s,"fog","wing",side,[(y+.096,x),(y+.483,x)],.0031,.0016)
        for x in (4.799,5.989):
            maintenance_cross(s,side,x,wing_outline(x)[0]+.385)
        slat=[(wing_outline(x)[0]+.466,x) for x in (3.276,6.289)]
        stud_line(s,"wing",side,slat,.059,.0043,"stone")
        skin_edge(s,"fog","wing",side,slat,.0035,.0013)
        skin_fill(s,"fog","bottom_wing",side,
                  [(10.208,-3.291),(11.727,-4.615),(11.975,-4.483),(10.651,-3.295)],.0018,36)
        lacquer(s)
        p=wing_pivot(root,"flap_hinge",side,3.376,4.959,"flap",-16.*side,"aft")
        s=batch(p,"flap")
        wing_shell(s,side,3.376,3.815,"aft",22,23,faces[:1]+faces[2:])
        wing_shell(s,side,3.815,4.959,"aft",44,23,faces[1:])
        hinge_bulge(s,side,3.823,True)
        flap_path=[(15.396,x)for x in (3.767,4.112,4.29)]
        skin_edge(s,"smoke","wing",side,flap_path,.0038)
        skin_edge(s,"smoke","wing",side,[(15.418,4.832),(15.899,4.832)],.003)
        stud_line(s,"wing",side,[(15.461,3.451),(15.241,4.795)],.066,.0042,"stone")
        lacquer(s)
        p=wing_pivot(root,"aileron_hinge",side,4.993,6.341,"aileron",10.5,"aft")
        s=batch(p,"aileron")
        wing_shell(s,side,4.993,6.341,"aft",47,26,faces)
        hinge_bulge(s,side,5.163,True)
        skin_edge(s,"stone","wing",side,[(15.164,5.187),(15.861,5.187)],.0043)
        skin_edge(s,"fog","wing",side,[(15.039,6.303),(15.682,6.303)],.0036)
        maintenance_cross(s,side,5.704,15.429)
        stud_line(s,"wing",side,[(15.224,5.088),(15.023,6.287)],.055,.0041,"stone")
        lacquer(s)


def spurs(root):
    s=batch(root,"fin_saddles")
    v=batch(root,"saddle_inlets")
    for side in (-1,1):
        theta=line(0.,1.,76)[:-1]
        ys=intervals((13.499,14.63,15.232,16.413,17.382,18.193,18.918),.039)
        rows=[]
        for y in ys:
            g=vent_housing(y)
            rows.append([saddle_point(y,g,q,side) for q in theta])
        enamel(s,"upper",rows,side<0,True)
        plate(s,"chalk",rows[-1],side<0)
        front=rows[0]
        center=vec((2.465*side,13.521,2.354))
        lip=[lerp(p,center,.054)+vec((0,-.007,0)) for p in front]
        inside=[lerp(p,center,.135)+vec((0,-.01,0)) for p in front]
        shadow=[lerp(p,center,.367)+vec((0,.182,0))for p in front]
        grid(v,["lateral","steel","slot"],[front,lip,inside,shadow],True,reverse=side>0)
        plate(v,"slot",shadow,side>0)
        block(v,"steel",(side*2.448,13.494,2.39),(.244,.011,.007),.0021)
        for y in (14.923,16.927,17.416):
            ring=[saddle_point(y,vent_housing(y),q,side) for q in theta]
            conduit(v,"groove",ring,.0028,7,False,True)
        rod(v,"steel",(2.519*side,15.915,2.603),(2.519*side,15.91,2.691),.092,44,.005)
        rod(v,"deep_metal",(2.519*side,15.912,2.647),(2.519*side,15.91,2.679),.141,48,.003)
        rod(v,"seal",(side*2.758,17.053,2.265),(side*2.887,17.053,2.265),.081,36,.002)
    lacquer(s)
    flush(v)


def swept_wing(root):
    wing_decks(root)
    flaps(root)
    spurs(root)


# Assembly: tail_assembly
def fins(root):
    for side in (-1,1):
        p=joint(root,"vertical_hinge",(side*2.519,15.91,2.694),"rudder",
                (side*.119,-.061,1.),9.)
        s=batch(p,"vertical_fin")
        trim=batch(p,"fin_trim")
        shell=[]
        for outer in (True,False):
            rows=[[fin_point(q,t,side,outer) for t in [0.,.00065,.0023,.004]+line(.008,1.,64)]
                  for q in line(0.,1.,56)]
            enamel(s,"fin" if outer else "inner",rows,(side<0)==outer)
            shell.append(rows)
            area="outer_fin" if outer else "inner_fin"
            sign=-1 if outer else 1
            skin_edge(trim,"stone",area,side,[(16.,sign*4.237),(16.895,sign*4.237)],.003,.0012)
            stud_line(trim,area,side,[(16.026,sign*4.213),(16.887,sign*4.213)],.037,.0041,"stone")
            for a,b,c,d in ((.062,.851,.078,.139),(.102,.648,.891,.798),(.232,.228,.265,.77)):
                points=[fin_point(lerp(a,b,t),lerp(c,d,t),side,outer)for t in line(0.,1.,20)]
                path=[(p.y,sign*p.z)for p in points]
                skin_edge(s,"stone" if c<.11 else "smoke",area,side,path,.0035,.0012)
            for q,t in ((.919,.286),(.919,.611),(.918,.827),(.064,.508),(.064,.828)):
                p=fin_point(q,t,side,outer)
                flush_fastener(s,"smoke",area,side,(p.y,sign*p.z),.0061)
            lo=[(15.262,sign*2.803),(15.226,sign*2.976),(15.786,sign*3.026),(15.912,sign*2.846)]
            skin_edge(s,"smoke",area,side,lo,.0043,.0015,True)
            stud_line(s,area,side,lo,.057,.0044,"smoke",True)
            uv=[(16.151,sign*2.796),(16.445,sign*2.826),(16.448,sign*2.926),(16.153,sign*2.904)]
            skin_edge(s,"smoke",area,side,uv,.0046,.0015,True)
            for j in range(5):
                y0=16.184+j*.051
                skin_edge(s,"smoke",area,side,[(y0,2.849*sign),(y0,2.89*sign)],.012,.0014)
            stud_line(s,area,side,[(14.926,2.832*sign),(16.118,4.118*sign)],.053,.0041,"stone")
        outer,inner=shell
        for j in (0,-1):
            grid(s,"smoke" if j==0 else "opal",[inner[j],outer[j]],reverse=(side<0)==(j==0))
            grid(s,"fog",[[r[j] for r in a] for a in (inner,outer)],reverse=(side<0)!=(j==0))
        for q in (.677,.702):
            a=fin_point(q,1.,side,True)
            b=fin_point(q,1.,side,False)
            pt=a.lerp(b,.5)
            rod(trim,"seal",pt-vec((0.,.014,.001)),pt+vec((0.,.018,.002)),.008,16,.0007)
            rod(trim,"fastener",pt+vec((0.,.006,.001)),pt+vec((0.,.079,.006)),.0037,14)
        badge(trim,"outer_fin",side,16.207,-3.523,.294,(0.,-1.))
        lacquer(s)
        flush(trim)


def elevators(root):
    for side in (-1,1):
        p=joint(root,"tailplane_hinge",(side*2.89,17.053,2.265),"elevator",X,-12.5)
        s=batch(p,"stabilator")
        edge=batch(p,"plane_rim")
        z=vec((0.,0.,.001))
        for i,(start,stop,n) in enumerate(((2.89,4.771,52),(4.771,5.006,13))):
            shell=[]
            for above in (True,False):
                rows=[[plane_point(x,t,side,above) for x in line(start,stop,n)]
                      for t in [0.,.001,.004]+line(.009,1.,58)]
                enamel(s,"upper" if above else "under",rows,(side<0)==above)
                shell.append(rows)
                if i==0:
                    rail=[plane_point(x,.062,side,above)+(z if above else -z)
                          for x in line(2.937,4.693,48)]
                    conduit(edge,"stripe",rail,.0018,6,True)
            top,bottom=shell
            for j in (0,-1):
                grid(s,"fog",[bottom[j],top[j]],reverse=(side<0)==(j==0))
            grid(s,"fog" if i else "smoke",[[r[-i] for r in a]for a in (bottom,top)],
                 reverse=(side<0)!=(i==0))
        for zone,sign in (("tailplane",1),("tailplane_under",-1)):
            for points in (
                [(.409,2.961),(.432,3.431),(.438,3.641),(.353,3.695),(.37,4.022)],
                [(.146,3.134),(.841,3.129),(.901,3.29)],
                [(.962,2.997),(.941,3.585),(.897,4.609),(.876,4.823)],
                [(.095,4.041),(.311,4.041),(.321,4.38),(.126,4.38)],
                [(.727,4.289),(.611,4.423),(.636,4.537),(.711,4.567)]):
                path=[(t,x*sign)for t,x in points]
                skin_edge(s,"stone",zone,side,path,.004,.0012)
            stud_line(s,zone,side,[(.082,sign*3.063),(.075,sign*4.593)],.05,.0042,"stone")
            stud_line(s,zone,side,[(.178,sign*3.156),(.832,sign*3.156)],.064,.004,"stone")
            for x,t in ((3.449,.525),(3.575,.417),(4.188,.437),(4.391,.646)):
                flush_fastener(s,"stone",zone,side,(t,sign*x),.007)
        for x in (4.649,4.731):
            p=(plane_point(x,1.,side,True)+plane_point(x,1.,side,False))*.5
            rod(edge,"stone",p-vec(Y)*.016,p+vec(Y)*.021,.0064,14,.0008)
            rod(edge,"stripe",p+vec(Y)*.014,p+vec(Y)*.083,.0025,12)
        lacquer(s)
        flush(edge)


def insignia(root):
    s=batch(root,"wing_stars")
    for side in (-1,1):
        badge(s,"wing",side,14.356,5.627,.426,(-1.,0.))
        badge(s,"bottom_wing",side,14.44,-5.726,.413,(-1.,0.))
    flush(s)


def tail_assembly(root):
    fins(root)
    elevators(root)
    insignia(root)


# Assembly: hot_section
def aft_blend(root):
    s=batch(root,"aft_fillets")
    for side in (-1,1):
        for above in (True,False):
            rows=[]
            for y in line(15.221,18.901,73):
                z=2.246+.024*(y-15.283)/3.57
                u=clamp((y-15.283)/3.587)
                r=.0072+.259*math.sqrt(u)*(1-u)**.91
                x1=lerp(2.879,2.534,ease(18.84,18.91,y))
                row=[]
                for v in line(0.,1.,15):
                    x=lerp(2.477,x1,v)
                    h=lerp(.033,.008,ease(17.848,18.886,y))
                    k=lerp(h,r,v*v)
                    row.append(vec((side*x,y,z+(.002 if above else -.002)+(k if above else -k))))
                rows.append(row)
            enamel(s,"upper" if above else "under",rows,reverse=(side<0)==above)
            rim=[r[-1] for r in rows]
            grid(s,"smoke",[[vec((p.x,p.y,2.246+.024*(p.y-15.283)/3.57))for p in rim],rim],
                 reverse=(side<0)==above)
            for j in (0,-1):
                pts=rows[j]
                grid(s,"fog" if j else "smoke",
                     [[vec((p.x,p.y,2.246+.024*(p.y-15.283)/3.57))for p in pts],pts],
                     reverse=(side<0)!=(above!=(j==0)))
        for left in (True,False):
            rows=[]
            for y in line(14.251,17.14,51):
                x0,xc,x1=(.699,.827,.927) if left else (1.961,2.086,2.269)
                rows.append([vec((side*x,y,z)) for x,z in
                             ((x0,2.323),(xc,2.339),(x1,2.328),(x1,2.174),(xc,2.159),(x0,2.195))])
            grid(s,"deep",rows,True,True,reverse=side<0)
    lacquer(s)


def collars(root):
    s=batch(root,"titanium")
    edge=batch(root,"hoops")
    tint=[]
    theta=line(0.,1.,108)[:-1]
    for side in (-1,1):
        rows=[]
        stations=[14.268]+line(14.297,15.726,17*7)
        stations+=intervals((15.752,16.493,16.721,16.887,16.914,16.984,17.033,17.126,17.354),.028)
        for y in stations:
            row=[]
            z,a,b,r,g,k=collar_profile(y)
            for t in theta:
                row.append(hot_point(y,t,side,0.))
                v=.978+.062*math.sin(30*PI*t)
                v*=.588+.41*abs(math.cos(t*TAU))
                tint.extend(heat_tint(v,r,g,k,y,t*TAU))
            rows.append(row)
        grid(s,"patina",rows,True,reverse=side<0)
        first=[duct_point(mouth(t),t,1.,side)for t in theta]
        grid(edge,"char",[first,rows[0]],True,reverse=side<0)
        surface=[]
        metal=[]
        for x in line(.849,2.118,63):
            q=(x-.844)/(3.136-.844)
            surface.append(shoulder_point(14.264,q,side,True))
            t=math.asin(clamp((x-1.46)/.667,-1.,1.))/TAU
            metal.append(hot_point(14.293,t,side,.0012))
        grid(edge,"char",[surface,metal],reverse=side<0)
        for y,key,w,rise in (
            (14.289,"deep_metal",.02,.0026),(15.733,"steel",.012,.0027),
            (15.765,"nickel",.016,.0026),(16.286,"char",.013,.0024),
            (16.684,"deep_metal",.009,.0018),(16.872,"steel",.018,.0039),
            (17.039,"deep_metal",.021,.0036),(17.284,"steel",.018,.0023),
            (17.343,"char",.019,.0022)):
            profile=[(-w*.5,-.001),(-w*.443,rise),(w*.419,rise),(w*.5,-.001)]
            rim=[[hot_point(y+a,t,side,b) for t in theta] for a,b in profile]
            grid(edge,key,rim,True,reverse=side<0)
        band=[rows[-1]]
        for y,r in ((17.355,.588),(17.351,.571),(17.298,.56),
                    (16.829,.526),(16.668,.477)):
            band.append([exit_point(side,y,TAU*t,r)for t in theta])
        grid(edge,["char","nickel","deep_metal","slot","slot"],band,True,reverse=side<0)
        plate(edge,"slot",band[-1],side<0)
    flush(s,tint)
    flush(edge)


def exhaust(root):
    for side in (-1,1):
        pivot=joint(root,"exhaust_cradle",(1.46*side,17.299,2.218),"nozzle",X,-6.)
        s=batch(pivot,"exhaust_liner")
        shell=batch(pivot,"exhaust_petals")
        trim=batch(pivot,"exhaust_fittings")
        tint=[]
        angles=line(0.,TAU,144)[:-1]
        profile=[(17.136,.482),(17.243,.528),(17.403,.546),(17.475,.549),
                 (17.529,.561),(17.647,.559),(17.815,.537),(18.219,.477),
                 (18.376,.451),(18.381,.444),(18.372,.433),(18.262,.421),
                 (17.917,.419),(17.786,.429),(17.718,.445),(17.713,.444),
                 (17.441,.435),(17.17,.424),(17.116,.397)]
        keys=["slot","char","steel","nickel","char","deep_metal","char","deep_metal",
              "char","nickel","inside","inside","smoked","steel","char","smoked","char","deep_metal"]
        rows=[]
        for y,r in profile:
            rows.append([exit_point(side,y,w,r)for w in angles])
        grid(s,keys,rows,True,reverse=side<0)
        # A dark recess closes the display shell.
        for a in range(4):
            rim=rows[-1]
            r=(.331,.267,.156,.089)[a]
            y=(17.086,17.079,17.084,17.093)[a]
            segment=[exit_point(side,y,w,r)for w in angles]
            grid(s,"matte" if a==0 else "slot",[rim,segment],True,reverse=side<0)
            rows.append(segment)
        plate(s,"slot",rows[-1],side<0)
        for j in range(16):
            mid=TAU*(j+.5)/16
            # Folded lips and narrow, recessed lines between the petals.
            rear=18.389+.0032*math.sin(j*4.93)
            stations=((17.474,.549,.057,.58,.211,.17,.127),
                      (17.481,.558,.059,1.08,.264,.217,.149),
                      (17.554,.571,.061,.91,.315,.259,.17),
                      (17.63,.57,.061,.86,.314,.222,.154),
                      (17.681,.565,.061,.73,.224,.172,.129),
                      (17.688,.564,.061,.97,.132,.137,.144),
                      (17.796,.551,.06,.86,.194,.182,.158),
                      (17.929,.531,.059,.96,.136,.117,.105),
                      (18.105,.505,.059,.86,.178,.154,.127),
                      (18.213,.489,.059,.95,.131,.12,.107),
                      (18.352,.469,.058,.94,.108,.114,.129),
                      (rear-.009,.463,.058,.74,.173,.155,.128),
                      (rear,.457,.057,.79,.194,.166,.145),
                      (rear-.003,.45,.056,.62,.182,.161,.139),
                      (rear-.043,.445,.056,.56,.171,.155,.152))
            rows=[]
            for i,(y,r,w,shade,rr,gg,bb) in enumerate(stations):
                pts=[]
                for q in (-1.,-.954,-.89,-.77,-.515,-.24,0.,.24,.515,.77,.89,.954,1.):
                    angle=mid+q*w*PI
                    radius=r-.011*ease(.789,1.,abs(q))-.0021*q*q
                    pts.append(exit_point(side,y,angle,radius))
                    v=shade*(.93+.087*math.cos(j*42.98)+.037*math.sin(33.1*q))
                    v*=1.-.37*ease(.823,.979,abs(q))
                    tint.extend(heat_tint(v,rr,gg,bb,y,angle))
                rows.append(pts)
            grid(shell,"patina",rows,reverse=side<0)
            for k in (0,-1):
                rim=[r[k]for r in rows]
                rail=[p.lerp(vec((side*1.46,p.y,2.249)),.042)for p in rim[:-3]]
                flip=(side==1)==(k==0)
                grid(trim,"char",[rail,rim[:-3]],reverse=flip)
                mesh(trim,"char",[rail[-1],rim[-1],rim[-2],rim[-3],rim[-4]],
                     [(0,1,2),(0,2,3),(0,3,4)],False,flip)
            for q in (-1.,1.):
                w=mid+q*.119
                a=exit_point(side,17.627,w,.57)
                b=vec((side*math.sin(w),0.,math.cos(w)))
                bright_bolt(trim,a,b,.011,"nickel","char")
            for q in (-1.,1.):
                w=mid+q*.165
                track=[exit_point(side,y,w,r)for y,r in
                       ((17.733,.432),(17.811,.421),(17.92,.415),(18.224,.416),(18.363,.426))]
                conduit(trim,"char",track,.0052,7)
        flush(s)
        flush(shell,tint)
        flush(trim)


def shield_plate(s,side,y0,t0,dy,dt,tone):
    rim=[]
    corners=((-1.,-.63),(-.69,-1.),(.69,-1.),(1.,-.63),
             (1.,.63),(.69,1.),(-.69,1.),(-1.,.63))
    for a,b in zip(corners,corners[1:]+corners[:1]):
        for q in range(9):
            rim.append((lerp(a[0],b[0],q/9),lerp(a[1],b[1],q/9)))
    y,t=y0,t0
    z,r0,r1,r,g,b=collar_profile(y)
    offset=.012 if y<15.716 else .0054
    p=vec((side*(1.46+(r0+offset)*math.sin(t*TAU)),y,z+(r1+offset)*math.cos(t*TAU)))
    pts=[p]
    faces=[]
    keys=[]
    n=len(rim)
    for j,(size,drop) in enumerate(((.28,0.),(.55,0.),(.757,0.),(.918,0.),(.966,.001),
                                    (1.,.002),(1.,.017))):
        for i,(u,v) in enumerate(rim):
            y=y0+dy*u*size
            t=t0+dt*v*size
            z,r0,r1,r,g,b=collar_profile(y)
            x=side*(1.46+(r0+offset-drop)*math.sin(t*TAU))
            pts.append(vec((x,y,z+(r1+offset-drop)*math.cos(t*TAU))))
            a=1+j*n+i
            b=1+j*n+(i+1)%n
            faces.append((0,a,b) if not j else (a-n,a,b,b-n))
            keys.append(tone if j<4 else ("char" if j==4 else "steel"))
    mesh(s,keys,pts,faces,True,side>0)
    for i in (5,19,32,42,56,68):
        a=pts[1+3*n+i]
        normal=vec((a.x-1.46*side,0.,a.z-2.131)).normalized()
        bright_bolt(s,a,normal,.0065,"char","steel")


def titanium_details(root):
    s=batch(root,"titanium_plates")
    for side in (-1,1):
        for y,t,dy,dt,key in ((14.908,.051,.15,.028,"silver"),(14.924,.473,.159,.036,"nickel"),
                               (15.941,.067,.164,.024,"fastener"),(15.972,-.039,.166,.023,"silver"),
                               (15.93,-.105,.172,.026,"fastener"),(16.16,.501,.189,.031,"steel")):
            shield_plate(s,side,y,t,dy,dt,key)
        for t in (.024,.142,.383,.61,.833,.955):
            rim=[hot_point(y,t,side,.0013) for y in line(15.777,16.863,43)]
            conduit(s,"char",rim,.0026,6)
            spots=[(15.862,t-.005),(16.822,t-.005)]
            stud_line(s,"hot_metal",side,spots,.088,.0067,"nickel")
        for y in (15.789,16.834,17.236):
            for j in range(49):
                t=(j+.35)/49
                if abs(math.cos(t*TAU))>.448:
                    flush_fastener(s,"nickel","hot_metal",side,(y,t),.0091)
        for t in (-.092,.145,.413,.591):
            for i in range(17):
                y=14.297+(i+.5)*1.429/17
                p=hot_point(y,t,side,.0004)
                normal=vec((p.x-side*1.46,0.,p.z-2.118)).normalized()
                rod(s,"char",p-normal*.003,p+normal*.0014,.0053,9)
    flush(s)


def hot_section(root):
    aft_blend(root)
    collars(root)
    exhaust(root)
    titanium_details(root)


# Assembly: wheel_sets
def alloy_disc(s,c,r,w,main):
    # Stepped, machined wheel rim. Outer covers differ between the two trucks.
    h=w*.5
    outer=vec(X)
    inner=-outer
    scale=1. if main else .956
    rod(s,"steel",c-inner*(.61*h),c-inner*(-.72*h),.534*r*scale,84,.006)
    outer_lip=[(.566,.541),(.709,.554),(.782,.573),(.819,.584),(.841,.582),
               (.858,.57),(.857,.551),(.844,.545),(.805,.534),(.813,.497),
               (.821,.484),(.811,.463),(.788,.454),(.764,.449),
               (.752,.436),(.754,.419),(.742,.409),(.713,.398)]
    keys=["char","steel","cast","silver","silver","hub","hub","stone","hub","hub",
          "hub","hub","hub","fastener","steel","deep_metal","steel"]
    for d in (outer,inner):
        tone=keys if d.x>0 else ["steel" if j not in (2,6,13) else "fastener" for j in range(17)]
        revolve(s,tone,c,d,[(h*a,r*b*scale) for a,b in outer_lip],104,False)
    shield=[(.716,.415),(.747,.398),(.81,.389),(.811,.367),(.834,.337),(.847,.303),
            (.852,.249),(.85,.208),(.837,.196),(.791,.189),(.774,.182),(.772,.171)]
    keys=["deep_metal","silver","hub","hub","hub","hub","hub","cast","steel",
          "cast","steel"] if main else ["silver","cast","hub","hub","hub","steel",
                                         "silver","cast","hub","silver","steel"]
    revolve(s,keys,c,outer,[(h*a,r*b*scale)for a,b in shield],104,False)
    if main:
        rod(s,"charcoal",c+outer*h*.52,c+outer*h*.795,r*.177,72,.0021)
        for j,ct in enumerate((1,7,14)):
            for i in range(ct):
                q=TAU*(i+j*.354)/ct
                head=c+outer*(h*.789)+vec((0.,math.sin(q),math.cos(q)))*(.068*j*r)
                revolve(s,"steel",head,outer,[(-.004,.0123),(.0026,.0135),(.0037,.0088)],10)
                rod(s,"deep_metal",head+outer*.003,head+outer*.0042,.0069,8)
        for j in range(12):
            q=(j+.211)*TAU/12
            p=c+outer*h*.84+vec((0.,math.sin(q),math.cos(q)))*(.313*r)
            bright_bolt(s,p,outer,.0095,"fastener","steel")
        for sign in (-1,1):
            p=c+outer*(h*.8)+vec((0.,.019*sign,sign*.394*r))
            block(s,"hub",p,(.044,.07,.021),.004,outer,Z)
            bright_bolt(s,p+outer*.011,outer,.012,"silver","steel")
    else:
        cap=[(.716,.179),(.927,.185),(.947,.168),(.989,.151),(.998,.132),(.99,.124),(.982,.111)]
        revolve(s,["silver","cast","cast","hub","cast","fastener"],c,outer,
                [(a*h,b*r)for a,b in cap],72)
        for j in range(8):
            q=j*PI/4
            radial=vec((0.,math.sin(q),math.cos(q)))
            p=c+outer*(h*.839)+radial*(.299*r)
            rod(s,"steel",p-outer*.004,p+outer*.003,.011,16,.001)
            rod(s,"silver",p+outer*.002,p+outer*.0043,.0063,6,.0009,False)
            a=q+.392
            p=c+outer*(h*.825)+vec((0.,math.sin(a),math.cos(a)))*(.346*r)
            block(s,"steel",p,(.027,.012,.0053),.0019,outer,outer.cross(radial),2)
    back=[(.61,.424),(.733,.419),(.812,.407),(.823,.378),(.864,.347),(.92,.34),
          (.932,.286),(.948,.285),(.984,.261),(.981,.208)]
    revolve(s,["steel","fastener","char","nickel","char","steel","char","steel","fastener"],
            c,inner,[(a*h,b*r) for a,b in back],84,True)
    for k in range(10):
        a=(k+.353)*TAU/10
        arm=vec((0.,math.cos(a),-math.sin(a)))
        o=c+inner*(.856*h)+arm*(.318*r)
        block(s,"deep_metal",o,(r*.094,r*.116,r*.098),.003,inner,arm,2)
        bright_bolt(s,o+inner*r*.047,inner,r*.021,"fastener","char")
    rod(s,"steel",c+inner*.78*h,c+inner*1.15*h,r*.181,48,.006)
    rod(s,"char",c+inner*1.14*h,c+inner*1.18*h,r*.142,56,.003)


def wheels(root):
    for name,center,r,w,num in (("main",(2.516,12.517,.488),.501,.353,5),
                               ("nose",(.157,6.463,.287),.302,.212,4)):
        c=vec(center)
        rubber=batch(root,name+"_tire",c)
        disc=batch(root,name+"_wheel",c)
        wheel_tyre(rubber,c,r,w,num,156 if name=="main" else 128)
        alloy_disc(disc,c,r,w,name=="main")
        for a in (rubber,disc):
            obj=flush(a)
            peer=put(root,a["name"],obj.data,(-c.x,c.y,c.z))
            peer.rotation_euler.z=PI


def splash_guard(root):
    s=batch(root,"spray_comb")
    c=vec((0.,6.463,.287))
    rod(s,"fastener",c-vec(X)*.286,c+vec(X)*.286,.027,36,.003)
    for side in (-1,1):
        axis=vec((side,0.,0.))
        rim=((6.415,.31),(6.435,.348),(6.549,.337),(6.784,.31),(6.805,.262),
             (6.808,.123),(6.727,.107),(6.533,.103),(6.419,.262))
        panel(s,"guard",[(side*.288,y,z)for y,z in rim],axis,.014,.005)
        p=c+axis*.288
        rod(s,"cast",p-axis*.012,p+axis*.012,.046,36,.002)
        rod(s,"steel",p+axis*.009,p+axis*.019,.0265,28,.002)
        bright_bolt(s,p+axis*.017,axis,.016,"silver","groove")
        for j in range(4):
            z=.15+j*.0365
            y=6.673-.02*j
            shape=[(y,z+.016),(6.768,z+.011),(6.785,z-.011),(y+.042,z-.009)]
            panel(s,"deep_metal",[(side*.289,a,b) for a,b in shape],axis,.003,.0011)
            rod(s,"guard",(side*.288,y-.03,z+.015),(side*.287,6.784,z+.021),.0048,12)
        for z in (.133,.289):
            bright_bolt(s,(side*.288,6.553,z),axis,.005)
        rib=vec((side*.088,6.838,.217))
        block(s,"charcoal",rib,(.014,.014,.18),.003)
    for j in range(5):
        z=.122+j*.0376
        deck=[]
        for t in line(-1.,1.,52):
            x=.284*t
            y=6.891-.098*abs(t)**6
            rim=[(-.052,-.004),(-.013,-.008),(.005,-.004),(.009,.003),
                 (.006,.007),(-.023,.008),(-.054,.007)]
            deck.append([(x,y+a,z+b+.002*t*t)for a,b in rim])
        grid(s,"guard",deck,True,True)
    flush(s)


def nose_ram(s):
    low=vec((0.,6.069,.434))
    high=vec((0.,6.216,1.612))
    axis=(high-low).normalized()
    rod(s,"steel",low,high,.052,52,.0014)
    for t,key,h,r in (
        (0.,"cast",.078,.068),(.077,"silver",.025,.071),(.099,"chrome",.162,.051),
        (.249,"silver",.025,.069),(.274,"char",.023,.071),(.297,"steel",.16,.081),
        (.451,"cast",.018,.09),(.468,"steel",.046,.084),(.514,"seal",.021,.082),
        (.537,"cast",.12,.093),(.657,"char",.024,.102),(.679,"steel",.064,.092),
        (.743,"silver",.172,.068),(.915,"hub",.032,.076),(.947,"cast",.218,.072)):
        a=low+axis*t
        rod(s,key,a,a+axis*h,r,48,.0026)
    for t,r,key in ((.033,.07,"steel"),(.072,.07,"cast"),(.241,.059,"steel"),
                    (.387,.083,"fastener"),(.578,.094,"steel"),(.714,.092,"silver")):
        a=low+axis*t
        rod(s,key,a,a+axis*.007,r,44,.0009)
    # The swept fork passes between the two tyres.
    contour=[(6.001,.406),(6.027,.503),(6.144,.482),(6.188,.409),(6.253,.337),
             (6.423,.334),(6.489,.329),(6.507,.275),(6.47,.237),(6.158,.24),(6.042,.302)]
    panel(s,"cast",[(.033,y,z)for y,z in contour],X,.066,.008)
    rod(s,"steel",(-.065,6.091,.424),(.065,6.091,.424),.049,42,.006)
    rod(s,"bronze",(-.045,6.463,.287),(.045,6.463,.287),.056,36,.003)
    for side in (-1,1):
        d=vec((side,0.,0.))
        bright_bolt(s,(side*.064,6.091,.424),d,.023,"hub","groove")
        cast_link(s,"nickel",(side*.046,6.028,.446),(side*.046,5.966,.585),X,.037,.019,.006)
        cast_link(s,"cast",(side*.046,5.966,.585),(side*.046,6.056,.789),X,.034,.021,.004)
        cast_link(s,"cast",(side*.066,6.075,.771),(side*.111,6.15,.925),X,.028,.022,.004)
        bright_bolt(s,(side*.109,6.105,.827),d,.023,"steel","cast")
        rod(s,"steel",(side*.037,6.071,.935),(side*.115,6.092,.932),.032,32,.0021)
        hose(s,"cable",[(side*.052,6.089,.492),(side*.101,5.916,.512),
                         (side*.078,5.955,.729),(side*.075,6.091,.913)],.0084)
        hose(s,"cable",[(side*.075,6.093,.91),(side*.134,6.159,.994),
                         (side*.092,6.283,1.204),(side*.046,6.476,1.467)],.009)
        hose(s,"steel",[(side*.05,6.141,.451),(side*.079,6.212,.454),
                         (side*.046,6.263,.508),(side*.033,6.354,.401)],.0068)
        p=vec((side*.089,6.131,.96))
        rod(s,"fastener",p,p+d*.062,.039,32,.002)
        rod(s,"cast",p+d*.06,p+d*.222,.031,28,.003)
        rod(s,"brick",p+d*.169,p+d*.184,.032,22,.0007)
        rod(s,"nickel",p+d*.213,p+d*.236,.028,24,.0014)
    rod(s,"fastener",(0.,6.259,1.097),(0.,6.877,1.297),.048,34,.004)
    rod(s,"steel",(0.,6.721,1.246),(0.,7.426,1.498),.061,38,.007)
    rod(s,"bronze",(0.,6.674,1.228),(0.,6.771,1.264),.066,38,.003)


def front_leg(root):
    s=batch(root,"steering_fork")
    nose_ram(s)
    rod(s,"cast",(-.26,6.206,1.595),(.26,6.206,1.595),.108,42,.0071)
    rod(s,"steel",(-.278,7.411,1.491),(.278,7.411,1.491),.049,38,.006)
    for side in (-1,1):
        block(s,"cast",(side*.226,6.226,1.718),(.079,.247,.337),.026)
        block(s,"primer",(side*.217,7.411,1.632),(.098,.134,.463),.021)
        for p in ((side*.208,6.171,1.573),(side*.218,7.416,1.499)):
            bright_bolt(s,p,(0.,0.,-1.),.02)
        for i in range(8):
            y=5.923+i*.19
            block(s,"primer",(side*.265,y,1.669),(.043,.022,.393),.004)
        for i in range(3):
            x=side*(.075+.072*i)
            rod(s,"cable" if i==0 else "cast",(x,6.362,1.863),(x,7.549,1.854),.012,16)
    flush(s)


def running_lamp(s,p,axis,r):
    profile=[(-.092,.54),(-.072,.84),(-.046,.978),(-.025,1.056),(-.012,1.061),
             (-.005,.986),(-.001,.931),(-.006,.878),(-.014,.877)]
    revolve(s,["steel","cast","steel","seal","silver","silver","fastener","nickel"],
            p,axis,[(y,k*r)for y,k in profile],60,True)
    d=vec(axis).normalized()
    glass=[]
    for q in line(0.,1.,15):
        glass.append((lerp(-.012,.011,math.sin(q*PI*.497)),.882*r*math.cos(q*PI*.497)))
    revolve(s,"landing",p,d,glass,60)
    rod(s,"aqua",p+d*.009,p+d*.013,r*.318,36,.0016)
    u,v,d=basis(d)
    for j in range(8):
        t=j*PI/4
        a=p+(u*math.sin(t)+v*math.cos(t))*(.968*r)
        rod(s,"groove",a-d*.008,a-d*.002,.0025,6)


def nose_hardware(root):
    light=batch(root,"landing_lamps")
    s=batch(root,"steering_panels")
    running_lamp(light,vec((0.,5.937,1.159)),(0.,-1.,.041),.096)
    running_lamp(light,vec((0.,6.011,1.322)),(0.,-.97,-.224),.055)
    block(light,"steel",(0.,6.108,1.195),(.089,.181,.234),.018)
    for side in (-1,1):
        d=vec((side,0.,0.))
        path=[(5.829,1.407),(6.363,1.429),(6.476,1.249),(6.358,1.113),
              (5.778,1.073),(5.808,1.148),(5.748,1.267)]
        panel(s,"stone",[(side*.28,y,z)for y,z in path],d,.026,.004)
        zone=[(5.846,1.284),(6.267,1.316),(6.339,1.206),(5.898,1.178)]
        for i in range(2):
            a=vec((side*.281,zone[i][0],zone[i][1]))
            b=vec((side*.281,zone[i+1][0],zone[i+1][1]))
            c=vec((side*.281,zone[i+2][0],zone[i+2][1]))
            e=vec((side*.281,zone[(i+3)%4][0],zone[(i+3)%4][1]))
            conduit(s,"groove",[a,b],.0032,7)
            conduit(s,"groove",[c,e],.0032,7)
        rod(s,"cast",(side*.28,5.855,1.407),(side*.28,6.333,1.431),.011,16,.001)
        for y in (5.889,6.104,6.319):
            rod(s,"seal",(side*.28,y-.034,1.408),(side*.28,y+.034,1.414),.014,20,.0013)
        for t in line(0.,1.,9):
            p=vec((side*.28,5.845+.51*t,1.104+t*.037))
            bright_bolt(s,p,d,.0052,"silver","groove")
        rod(s,"cast",(side*.119,6.127,1.616),(side*.253,6.271,1.181),.011,18,.002)
        rod(s,"cast",(side*.264,6.452,1.399),(side*.263,7.558,1.476),.013,16,.001)
    flush(s)
    flush(light)


def shock_body(s,side):
    axis=vec((side,0.,0.))
    axle=vec((2.228*side,12.517,.488))
    foot=vec((2.178*side,12.51,.552))
    elbow=vec((2.128*side,12.558,1.337))
    hinge=vec((2.406*side,12.605,1.978))
    rod(s,"steel",axle-axis*.079,axle+axis*.138,.082,48,.004)
    rod(s,"char",axle-axis*.102,axle+axis*.014,.098,48,.009)
    rod(s,"cast",axle-axis*.117,axle-axis*.088,.074,48,.004)
    rod(s,"steel",axle-axis*.125,axle-axis*.115,.051,48,.0018)
    rod(s,"bronze",axle-axis*.129,axle-axis*.124,.036,36,.001)
    d=(elbow-foot).normalized()
    path=[(-.067,.061),(-.059,.082),(-.031,.094),(.071,.099),(.103,.095),(.116,.076),
          (.138,.064),(.47,.064),(.48,.086),(.495,.093),(.547,.093),(.555,.083),
          (.574,.085),(.585,.111),(.632,.111),(.644,.105),(.733,.105),(.754,.114),
          (.811,.114),(.831,.091)]
    materials0=["steel","steel","char","steel","cast","steel","chrome","silver",
                "fastener","char","fastener","cast","steel","char","steel","steel",
                "char","smoked","steel"]
    revolve(s,materials0,foot,d,path,52)
    for t,r in ((.142,.066),(.46,.066),(.513,.094),(.543,.094),(.714,.106)):
        p=foot+d*t
        rod(s,"nickel" if t>.5 else "fastener",p,p+d*.009,r,46,.0009)
    rod(s,"steel",elbow,hinge,.11,44,.009)
    rod(s,"char",elbow.lerp(hinge,.28),elbow.lerp(hinge,.593),.118,46,.004)
    rod(s,"cast",elbow.lerp(hinge,.481),elbow.lerp(hinge,.537),.13,46,.003)
    rod(s,"steel",hinge-vec(Y)*.236,hinge+vec(Y)*.222,.121,48,.006)
    rod(s,"steel",elbow-axis*.135,elbow+axis*.131,.106,46,.006)
    for j in (-1,1):
        off=axis*(j*.124)
        bright_bolt(s,elbow+off,axis*j,.044,"fastener","slot")
        q0=foot+axis*(j*.037)-vec(Y)*.078
        knee=vec((side*(2.146+j*.038),12.284,.798))
        q1=foot+d*.603+axis*(j*.039)-vec(Y)*.092
        cast_link(s,"steel",q0,knee,X,.051,.029,.006)
        cast_link(s,"cast",knee,q1,X,.047,.028,.004)
        bright_bolt(s,knee+axis*(j*.018),axis*j,.013)
    rod(s,"nickel",foot+axis*.114+d*.001,foot+axis*.154+d*.001,.049,36,.002)
    hose(s,"cable",[axle-axis*.062,foot-vec(Y)*.23,elbow-vec(Y)*.238,elbow-axis*.081],.013)
    hose(s,"cable",[axle-axis*.093,foot-axis*.205+vec(Y)*.193,
                     elbow-axis*.163+vec(Y)*.201,elbow-axis*.074],.012)
    hose(s,"cable",[elbow-axis*.077,elbow-axis*.056+vec(Y)*.237,
                     hinge-axis*.168+vec(Y)*.173,hinge-axis*.228],.018)
    hose(s,"cast",[elbow-axis*.066,elbow-axis*.098-vec(Y)*.106,
                   foot-axis*.106-vec(Y)*.094,axle-axis*.102],.009)
    hose(s,"cast",[elbow-axis*.071,elbow-axis*.129-vec(Y)*.085,
                   hinge-axis*.088-vec(Y)*.161,hinge-axis*.173],.011)
    for j in range(10):
        t=j*TAU/10
        head=elbow+vec((math.cos(t)*.108,math.sin(t)*.108,0.))+.115*d
        bright_bolt(s,head,d,.012,"nickel","steel")


def main_legs(root):
    s=batch(root,"main_oleos")
    bay=batch(root,"main_bay_detail")
    for side in (-1,1):
        shock_body(s,side)
        d=vec((side,0.,0.))
        head=vec((side*2.367,12.588,1.864))
        knee=vec((side*2.24,11.911,1.759))
        toe=vec((side*2.134,12.478,1.369))
        for j in (-1,1):
            block(s,"cast",head+vec(Y)*(.207*j)+vec((0.,0.,.111)),(.318,.081,.286),.018)
            cast_link(s,"fastener",head+d*.094*j,knee+d*.063*j,X,.061,.044,.007)
            cast_link(s,"steel",knee+d*.063*j,toe+d*.064*j,X,.054,.042,.007)
        rod(s,"fastener",(side*2.13,11.146,2.044),knee,.046,28,.006)
        rod(s,"cast",(side*2.13,11.146,2.044),(side*2.176,11.516,1.915),.068,38,.009)
        rod(s,"chrome",(side*2.176,11.516,1.915),knee,.042,36,.002)
        rod(s,"steel",knee-d*.142,knee+d*.142,.055,32,.003)
        for q in line(10.298,12.875,9):
            block(bay,"primer",(side*2.513,q,2.096),(.857,.034,.063),.009)
            block(bay,"cast",(side*2.517,q,2.066),(.848,.051,.012),.003)
            for j in (0,1,2):
                x=side*(2.266+j*.277)
                bright_bolt(bay,(x,q,2.06),(0.,0.,-1.),.009)
        for j in range(3):
            x=side*(2.643+j*.059)
            rod(bay,"cable" if j==1 else "cast",(x,10.318,2.042),(x,12.879,2.043),.013,18)
        for j in (0,1):
            x=side*(2.327+j*.119)
            rod(bay,"silver",(x,10.328,2.042),(x,11.171,2.042),.022,20,.002)
            block(bay,"seal",(x,10.819,2.049),(.071,.035,.059),.008)
        for k in range(4):
            y=10.409+k*.758
            block(bay,"steel",(side*2.94,y,2.012),(.071,.119,.152),.008)
            rod(bay,"silver",(side*2.94,y-.096,1.974),(side*2.94,y+.096,1.974),.035,22,.003)
    flush(s)
    flush(bay)


def door_skin(side,t,u,raise_by):
    x,y0,y1,z=spline((
        (0.,2.934,11.113,12.88,1.015),
        (.071,2.921,10.968,12.88,1.099),
        (.144,2.866,10.763,12.871,1.167),
        (.29,2.705,10.497,12.859,1.249),
        (.421,2.578,10.311,12.845,1.332),
        (.527,2.488,10.237,12.841,1.408),
        (.612,2.512,10.254,12.846,1.49),
        (.786,2.722,10.301,12.866,1.701),
        (.929,2.881,10.337,12.875,1.859),
        (1.,2.943,10.356,12.88,1.951)),t)
    y=lerp(y0,y1,u)
    x+=.071*ease(.652,1.,u)*math.sin(PI*t)
    z+=.066*(u-.29)+.024*math.sin(y*1.589)
    return vec((side*(x+raise_by),y,z))


def main_covers(root):
    skin=batch(root,"gear_doors")
    frame=batch(root,"door_pressings")
    for side in (-1,1):
        for sidewall in (False,True):
            offset=-.031 if sidewall else 0.
            rows=[]
            for t in line(0.,1.,55):
                rows.append([door_skin(side,t,u,offset) for u in line(0.,1.,46)])
            if sidewall:
                inside=rows
                grid(frame,"primer",rows,reverse=side==1)
            else:
                outside=rows
                enamel(skin,"door",rows,side<0)
        for j in (0,-1):
            grid(frame,"cast",[inside[j],outside[j]],reverse=(side>0)!=(j==0))
            grid(frame,"stone",[[r[j] for r in w] for w in (inside,outside)],
                 reverse=(side>0)==(j==0))
        for t in (.141,.559,.86):
            path=[door_skin(side,t,u,-.041)for u in line(.019,.985,38)]
            conduit(frame,"cast",path,.015,12)
        for u in (.043,.241,.457,.733,.962):
            path=[door_skin(side,t,u,-.033)for t in line(.045,.979,28)]
            conduit(frame,"cast",path,.015,11)
            for t in (.123,.579,.854):
                bright_bolt(frame,door_skin(side,t,u,-.053),(-side,0.,0.),.009)
        for u in (.137,.547,.861):
            anchor=door_skin(side,.976,u,-.022)
            rod(frame,"steel",anchor-vec(Y)*.12,anchor+vec(Y)*.12,.028,20,.002)
            rod(frame,"fastener",anchor,anchor+vec((.035*side,.017,.105)),.033,22,.005)
            for j in (-1,1):
                p=anchor+vec((0.,j*.073,0.))
                rod(frame,"cast",p-vec(Y)*.018,p+vec(Y)*.018,.041,18,.0027)
        p=door_skin(side,.634,.251,-.044)
        rod(frame,"steel",p,(2.263*side,11.316,1.83),.021,20,.003)
        rod(frame,"chrome",(2.263*side,11.316,1.83),(2.182*side,11.382,2.059),.016,22,.002)
        for t in (.06,.913):
            skin_line=[door_skin(side,t,u,.0006)for u in line(.029,.963,36)]
            conduit(frame,"seal",skin_line,.0019,7)
            for u in line(.039,.968,22):
                a=door_skin(side,t+.018,u,.0014)
                d=vec((side,0.,0.))
                rod(frame,"stencil",a-d*.002,a,.0043,8)
    lacquer(skin)
    flush(frame)


def wheel_sets(root):
    wheels(root)
    splash_guard(root)
    front_leg(root)
    nose_hardware(root)
    main_legs(root)
    main_covers(root)


# Assembly: cockpit
def headrest(s):
    # Rounded crown, inset suede panel and small caps on the outer face.
    shape=((2.548,4.489,.173,.132,.031),(2.615,4.52,.18,.129,.027),
           (2.725,4.58,.189,.12,.031),(2.836,4.624,.188,.119,.031),
           (2.963,4.688,.168,.112,.034),(3.014,4.712,.153,.094,.039),
           (3.037,4.719,.124,.07,.035),(3.044,4.72,.092,.056,.03))
    rows=[]
    for z,y,w,d,r in shape:
        row=[]
        for j,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for a in line(j*PI/2,(j+1)*PI/2,8):
                row.append(((w-r)*sx+r*math.cos(a),y+(d-r)*sy+r*math.sin(a),z))
        rows.append(row)
    grid(s,"foam",rows,True,True)
    tilt=vec((0.,.396,.918)).normalized()
    block(s,"matte",(0.,4.504,2.846),(.318,.111,.329),.048,tilt,steps=7)
    block(s,"glove",(0.,4.474,2.857),(.282,.129,.273),.055,tilt,steps=7)
    block(s,"foam",(0.,4.433,2.866),(.214,.065,.224),.028,tilt,steps=6)
    for side in (-1,1):
        d=vec((side,0.,0.))
        a=vec((side*.184,4.637,2.874))
        rod(s,"steel",a-d*.026,a+d*.019,.051,44,.005)
        rod(s,"bronze",a+d*.012,a+d*.026,.038,42,.002)
        rod(s,"cream",a+d*.026,a+d*.028,.029,40,.001)
        p=vec((side*.177,4.682,2.978))
        block(s,"cream",p,(.017,.077,.051),.006,tilt,X)
        for sign in (-1,1):
            bright_bolt(s,p+d*.009+tilt*.016*sign,d,.006,"bronze","groove")
        panel(s,"steel",[(side*.195,y,z)for y,z in
                         ((4.428,2.656),(4.602,2.795),(4.757,2.83),(4.702,2.638))],d,.026,.006)
        bright_bolt(s,(side*.196,4.591,2.737),d,.022,"silver","seal")
        bright_bolt(s,(side*.196,4.644,2.685),d,.019,"silver","seal")
        rod(s,"seal",(side*.18,4.713,2.519),(side*.18,4.923,2.928),.031,36,.007)
        rod(s,"nickel",(side*.18,4.769,2.617),(side*.18,4.796,2.666),.036,32,.004)
        hose(s,"cable",[(side*.178,4.551,2.846),(side*.235,4.598,2.772),
                         (side*.25,4.673,2.746),(side*.211,4.777,2.556)],.009)
    block(s,"cream",(0.,4.833,2.956),(.165,.008,.039),.003,tilt)
    for x in (-.021,0.,.021):
        block(s,"typo",(x,4.838,2.959),(.008,.005,.025),.001,tilt)


def cushions(s):
    tilt=(0.,.353,.935)
    block(s,"charcoal",(0.,4.109,1.782),(.494,.588,.193),.027)
    block(s,"fabric",(0.,4.126,1.884),(.454,.504,.117),.048)
    for j in range(6):
        block(s,"olive",(0.,3.935+.073*j,1.934),(.418,.079,.056),.026,steps=5)
    block(s,"seal",(0.,4.409,2.277),(.449,.221,.861),.057,tilt,steps=5)
    block(s,"fabric",(0.,4.324,2.276),(.389,.127,.769),.051,tilt,steps=5)
    for j in range(8):
        a=2.009+j*.084
        block(s,"olive",(0.,4.141+.379*(a-2.009),a),(.371,.102,.103),.042,tilt,steps=5)
    for side in (-1,1):
        d=vec((side,0.,0.))
        corners=((3.841,1.76),(4.448,1.742),(4.81,2.687),(4.682,2.717),
                 (4.453,2.454),(4.24,2.088),(4.052,2.012),(3.86,1.999))
        panel(s,"coal",[(side*.239,y,z)for y,z in corners],d,.024,.011)
        rod(s,"steel",(side*.202,4.434,1.843),(side*.202,4.831,2.681),.041,32,.005)
        block(s,"seal",(side*.183,4.291,2.302),(.069,.161,.669),.03,tilt,steps=5)
        block(s,"fabric",(side*.193,4.332,2.536),(.074,.149,.307),.034,tilt,steps=7)
        for j in range(4):
            bright_bolt(s,(side*.231,4.44+j*.052,2.079+j*.139),d,.011,"cast","seal")
        for j in (0,1):
            p=(side*.236,4.566+j*.101,2.448+j*.031)
            q=(side*.239,4.661+j*.053,2.656+j*.046)
            cast_link(s,"coal",p,q,X,.033,.019,.004)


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


def seating(root):
    s=batch(root,"cockpit_seat")
    headrest(s)
    cushions(s)
    for side in (-1,1):
        webbing(s,side,((.143,4.353,2.698),(.128,4.185,2.438),
                        (.117,4.107,2.254),(.049,4.019,1.991)),.059,False)
        webbing(s,side,((.218,4.145,2.062),(.148,4.023,1.975),
                        (.081,4.001,1.991),(.016,4.002,1.997)),.064,True)
        block(s,"coal",(side*.144,4.359,2.692),(.071,.094,.047),.014,(0.,.318,.946))
        block(s,"strap",(side*.144,4.345,2.696),(.059,.066,.047),.013,(0.,.318,.946))
        block(s,"steel",(side*.119,4.193,2.432),(.073,.026,.072),.005,(0.,.336,.941))
        block(s,"strap",(side*.119,4.179,2.432),(.046,.005,.045),.002,(0.,.336,.941))
        for x in (.081,.155):
            rod(s,"silver",(side*x,4.174,2.408),(side*x,4.201,2.461),.005,16)
        bright_bolt(s,(side*.119,4.179,2.436),(0.,-1.,.21),.011,"silver","seal")
    rod(s,"silver",(0.,4.,1.969),(0.,4.,2.016),.054,40,.006)
    rod(s,"brick",(0.,4.,2.014),(0.,4.,2.022),.032,36,.002)
    block(s,"glove",(0.,3.954,1.99),(.111,.023,.019),.006)
    flush(s)


def upper_coaming(s):
    # Narrow antiglare coaming follows the transparent fixed bow.
    body=[]
    profile=((2.685,.132,2.386),(2.825,.19,2.439),(3.087,.261,2.527),
             (3.249,.303,2.547),(3.513,.361,2.581),(3.663,.388,2.596),
             (3.729,.392,2.592))
    for y in line(2.685,3.729,31):
        width,z=spline(profile,y)
        crown=[(width*t,y,z-.086*abs(t)**2.51) for t in line(-1.,1.,30)]
        crown.extend(((width*.987,y,z-.103),(width*.847,y,2.237),(-width*.847,y,2.237),
                      (-width*.987,y,z-.103)))
        body.append(crown)
    grid(s,"charcoal",body,True,True)
    rim=body[-1][:31]
    conduit(s,"foam",rim,.009,10)
    for side in (-1,1):
        path=[]
        for r in body:
            path.append(r[0 if side<0 else 30])
        conduit(s,"console",path,.0061,8)
        plate_points=[(side*.16,3.244,2.501),(side*.16,3.356,2.718),
                      (side*.16,3.503,2.783),(side*.16,3.643,2.561)]
        panel(s,"coal",plate_points,(side,0.,0.),.017,.005)
        p=vec((side*.158,3.485,2.755))
        bright_bolt(s,p,(side,0.,0.),.0145,"fastener","coal")
        rod(s,"steel",(side*.131,3.296,2.596),(side*.149,3.51,2.824),.0077,20,.0021)
        bright_bolt(s,(side*.147,3.51,2.818),(side,0.,0.),.008,"cast","glove")
        rod(s,"charcoal",(side*.264,3.537,2.523),(side*.265,3.614,2.548),.016,22,.003)
    block(s,"coal",(0.,3.411,2.573),(.327,.323,.06),.014)
    block(s,"visor",(0.,3.418,2.604),(.236,.272,.018),.008)
    for y in (3.379,3.397):
        glass=[(-.142,y,2.616),(.142,y,2.616),(.137,y+.134,2.816),(.114,y+.145,2.842),
               (-.114,y+.145,2.842),(-.137,y+.134,2.816)]
        if y==3.379:
            plate(s,"reflector",glass,True)
            conduit(s,"jade",glass[1:],.0037,10)
        else:
            conduit(s,"glove",glass[:2],.004,9)
    rod(s,"steel",(0.,3.103,2.53),(0.,3.161,2.566),.024,24,.003)
    rod(s,"visor",(0.,3.097,2.526),(0.,3.106,2.533),.018,26,.002)
    block(s,"cream",(0.,3.686,2.574),(.081,.043,.016),.005)


def instruments(s):
    # Black glass in a parked aircraft. Small, nonfunctional blank screens.
    block(s,"console",(0.,3.527,2.171),(.751,.291,.648),.037)
    block(s,"coal",(0.,3.66,2.26),(.683,.046,.488),.022)
    for side in (-1,1):
        x=side*.147
        block(s,"bezel",(x,3.691,2.315),(.273,.036,.283),.014,steps=4)
        block(s,"slot",(x,3.707,2.315),(.239,.009,.234),.004)
        block(s,"visor",(x,3.713,2.315),(.222,.003,.221),.0012)
        for edge in (-1,1):
            for j in range(7):
                dx=j*.029-.087
                block(s,"lateral",(x+dx,3.711,2.315+edge*.127),(.017,.006,.009),.001,steps=1)
                block(s,"seal",(x+.127*edge,3.71,2.315+dx),(.008,.006,.016),.001,steps=1)
        for j in range(3):
            x=side*(.085+j*.089)
            rod(s,"steel",(x,3.681,2.098),(x,3.714,2.098),.025,20,.003)
            rod(s,"seal",(x,3.711,2.098),(x,3.722,2.098),.021,18,.002)
            block(s,"cream",(x,3.722,2.111),(.003,.004,.011),0.)
        for j in range(4):
            block(s,"amber" if j==2 else "seal",(side*.318,3.687,2.202+j*.047),
                  (.033,.013,.026),.002)
    rod(s,"steel",(0.,3.702,1.836),(0.,3.821,2.031),.023,24,.004)
    rod(s,"seal",(0.,3.82,2.022),(0.,3.85,2.201),.039,32,.008)
    bead(s,"matte",(0.,3.851,2.186),(.057,.048,.054),24,16)
    block(s,"brick",(.028,3.891,2.2),(.023,.012,.011),.004)
    bright_bolt(s,(-.015,3.89,2.209),Y,.011,"cast","seal")


def console_rails(s,side):
    x=side*.327
    block(s,"sage",(x,4.072,2.008),(.179,.807,.543),.02)
    block(s,"console",(x,4.056,2.278),(.161,.746,.046),.011)
    for j in range(3):
        y=3.833+.218*j
        block(s,"bezel",(x,y,2.303),(.126,.204,.013),.005)
        for k in range(4):
            for m in range(2):
                p=vec((x-.028+m*.056,y-.063+k*.043,2.31))
                key="steel" if j==2 else ("amber" if not m and k==1 else "seal")
                rod(s,key,p,p+vec(Z)*.009,.012,14,.002)
                if j==2:
                    rod(s,"cast",p+vec(Z)*.008,p+vec((0.,.007,.021)),.004,10)
    if side==1:
        rod(s,"steel",(x,4.098,2.298),(x,4.039,2.415),.016,22,.003)
        block(s,"matte",(x,4.042,2.417),(.099,.065,.052),.018)
        rod(s,"brick",(x-.047,4.045,2.414),(x-.06,4.045,2.414),.013,20,.002)
    for j in range(3):
        hose(s,"cable",[(x,4.329+.038*j,2.314),(x+.043*side,4.596,2.418),
                         (x+.032*side,4.71,2.419),(x,4.832,2.731+j*.041)],.0073)
    for j in (0,1):
        block(s,"coal",(side*.277,4.64+j*.176,2.218),(.092,.214,.867),.016,(0.,.208,.978))
    path=[]
    for y in line(3.42,4.973,54):
        x=sill(y)
        g=fore_profile(y)
        a=cheek(g,y,x/g[0],side,True)
        path.append(vec((a.x-.009*side,y,a.z-.047)))
    conduit(s,"sage",path,.013,12)
    for i in range(2,50,4):
        p=path[i]
        block(s,"primer",p,(.021,.036,.037),.003)
        bright_bolt(s,p-vec(X)*side*.012,(-side,0.,0.),.006,"silver","glove")


def flight_deck(root):
    s=batch(root,"instruments")
    upper_coaming(s)
    instruments(s)
    for side in (-1,1):
        console_rails(s,side)
    flush(s)


def number_outline(s,side,offset,shape,key,radius,z0):
    path=[]
    for a,b in shape:
        y=5.923+side*(a+offset)*.965
        z=2.362+.269*b+.034*(y-5.906)
        path.append((y,z))
    closed=path[0]==path[-1]
    if not closed and key=="white":
        for i,j in ((0,1),(-1,-2)):
            a=vec((path[i][0],path[i][1],0.))
            d=(a-vec((path[j][0],path[j][1],0.))).normalized()
            path[i]=(a.x+.009*d.x,a.y+.009*d.y)
    rows=[]
    lower=[]
    for band in strokes(path,radius,.01):
        edge=[]
        base=[]
        for y,z,_ in band:
            p=cheek_number(y,z,side)
            n=vec((side*.792,.018,.608))
            edge.append(p+n*z0)
            base.append(p-n*.00048)
        rows.append(edge)
        lower.append(base)
    grid(s,key,rows,reverse=side<0)
    for j in (0,-1):
        grid(s,key,[[p[j]for p in patches]for patches in (lower,rows)],reverse=(side<0)!=(j==0))
        if not closed:
            grid(s,key,[lower[j],rows[j]],reverse=(side<0)==(j==0))


def numerals(root):
    s=batch(root,"prototype_number")
    shapes=(
        (-.266,((-.077,.07),(.065,.07),(.085,.146),(.085,.855),(.066,.93),(-.073,.93),
                (-.096,.852),(-.096,.139),(-.077,.07))),
        (-.004,((.082,.934),(-.087,.934),(-.087,.531),(.064,.531),(.089,.45),
                (.089,.137),(.068,.072),(-.071,.072),(-.094,.139))),
        (.253,((.073,-.002),(.073,.935),(.042,.935),(-.098,.331),(-.098,.267),(.102,.267))))
    for side in (-1,1):
        for offset,shape in shapes:
            number_outline(s,side,offset,shape,"white",.025,.0018)
            number_outline(s,side,offset,shape,"ink",.015,.0036)
    flush(s)


def cockpit(root):
    seating(root)
    flight_deck(root)
    numerals(root)


# Assembly: forward_trim
def dome(s):
    # Small offset pearl dome and its tapering socket, ahead of the windscreen.
    c=vec((-.145,2.37,2.397))
    n=vec((0.,-.966,.259))
    profile=[(-.147,.063),(-.121,.089),(-.078,.092),(-.034,.105),
             (-.021,.111),(-.009,.109),(.001,.112),(.007,.109)]
    revolve(s,["denim","denim","denim","steel","bronze","nickel","silver"],c,n,profile,68)
    lens=[]
    for t in line(.04,1.555,31):
        lens.append((.101*math.sin(t),.106*math.cos(t)))
    revolve(s,"landing",c,n,lens,60)
    u,v,w=basis(n)
    for j in range(34):
        a=TAU*j/34
        d=u*math.sin(a)+v*math.cos(a)
        p=c+.11*d
        rod(s,"seal",p-.004*d,p+.003*d,.0043,8)
    skirt=[(2.213,.014,2.318,2.284),(2.286,.095,2.316,2.358),(2.375,.136,2.343,2.418),
           (2.528,.123,2.372,2.435),(2.617,.065,2.387,2.424)]
    rows=[]
    for y in line(2.229,2.617,24):
        w,z0,z1=spline(skirt,y)
        rows.append([(-.145+w*math.sin(a),y,lerp(z0-.081,z1,.5+.5*math.cos(a)))
                     for a in line(0.,TAU,42)[:-1]])
    grid(s,"denim",rows,True,True)


def vent_labels(s,side):
    vents=(((5.233,.346),(5.239,.212),(5.349,.211),(5.321,.327)),
           ((5.402,.304),(5.438,.206),(5.515,.219)))
    # Two smaller swept vents follow the larger opening on the hood.
    for shape in vents:
        skin_edge(s,"lateral","chine",side,shape,.009,.0022,True,.013)
        skin_fill(s,"ink","chine",side,shape,.0027,6)
        skin_edge(s,"seal","chine",side,shape[:2],.008,.003,False,.011)
    for i,(y,z) in enumerate(((4.086,2.128),(4.481,2.128))):
        path=[(y-.06,-z),(y+.055,-z),(y+.055,-z-.158),(y-.06,-z-.158)]
        skin_edge(s,"deep","cheek_text",side,path,.006,.0019,True,.026)
        skin_fill(s,"lateral","cheek_text",side,
                  [(y-.026,-z-.019),(y+.019,-z-.022),(y+.028,-z-.141),(y-.024,-z-.136)],
                  .0025,3)
        for k in range(3):
            skin_edge(s,"fog","cheek_text",side,
                      [(y-.016,-z-.031-k*.044),(y+.015,-z-.031-k*.044)],.005,.0031)
    for j,(y,z) in enumerate(((4.353,2.35),(4.763,2.437),(4.917,2.57))):
        path=[(y-.143,-z),(y+.146,-z),(y+.146,-z-.056),(y-.143,-z-.056)]
        skin_edge(s,"brick","cheek_text",side,path,.0032,.0022,True)
        for a in range(2):
            for b in range(3):
                k=y-.126+.089*b
                z1=z+.017+.021*a
                skin_edge(s,"brick","cheek_text",side,
                          [(k,-z1),(k+.063-.005*a,-z1)],.003,.0026)


def front_fittings(root):
    s=batch(root,"canopy_fittings")
    dome(s)
    for side in (-1,1):
        vent_labels(s,side)
        a=(5.192,.678)
        p=skin_uv("chine",side,a)
        d=skin_frame("chine",side,a)
        revolve(s,["denim","steel","deep_metal","nickel","silver"],p,d,
                [(-.013,.073),(.001,.073),(.012,.065),(.024,.05),(.025,.044),(.021,.036)],48)
        rod(s,"visor",p+d*.02,p+d*.027,.031,32,.002)
        rod(s,"silver",p+d*.026,p+d*.029,.014,26,.001)
        for y,x,dia in ((3.266,.394,.021),(6.132,.239,.058)):
            area="chine" if y<4. else "dorsal"
            p=skin_uv(area,side,(y,x))
            n=skin_frame(area,side,(y,x))
            rod(s,"seal",p-n*.011,p+n*.01,dia,32,.003)
            bead(s,"white",p+n*.009,(dia*.823,dia*.725,dia*.61),26,16,n)
        shape=[(5.126,.768),(5.294,.756),(5.35,.591)]
        skin_edge(s,"deep","chine",side,shape,.005,.0014)
        for i in range(3):
            k=5.366+.061*i
            p=(k,.639+.026*i)
            flush_fastener(s,"ink","chine",side,p,.008)
    c=vec((0.,5.979,2.999))
    d=vec((0.,.137,1.)).normalized()
    revolve(s,["deep","seal","fastener","chalk","chalk"],c,d,
            [(-.056,.156),(-.014,.172),(.004,.171),(.008,.164),(.012,.151),(.015,.12)],68)
    rod(s,"white",c+d*.015,c+d*.016,.121,56,.0004)
    flush(s)


def wing_blister(y,t,side):
    inner,outer,z0,shoulder,peak=spline((
        (8.076,2.252,2.333,1.943,1.974,1.99),
        (8.164,2.155,2.468,1.888,1.981,2.017),
        (8.252,2.104,2.653,1.823,1.997,2.064),
        (8.502,2.061,2.726,1.746,2.009,2.08),
        (9.11,2.003,2.915,1.665,2.028,2.086),
        (9.548,2.016,3.012,1.63,2.041,2.082),
        (9.932,2.023,3.106,1.609,2.058,2.089),
        (10.174,2.068,3.116,1.602,2.044,2.11),
        (10.242,2.107,3.114,1.622,2.041,2.111)),y)
    sn=math.sin(t*TAU)
    cs=math.cos(t*TAU)
    u=math.copysign(abs(sn)**.722,sn)
    x=lerp(inner,outer,(u+1)*.5)
    w=math.copysign(abs(cs)**.756,cs)
    z=lerp(shoulder,peak if w>0. else z0,abs(w))
    z+=.011*(sn+.1)*ease(8.187,8.972,y)
    return vec((side*x,y,z))


def roots(root):
    s=batch(root,"root_fairings")
    trim=batch(root,"root_trim")
    for side in (-1,1):
        theta=line(0.,1.,72)[:-1]
        rows=[[wing_blister(y,t,side) for t in theta]for y in line(8.076,10.242,69)]
        grid(s,"chalk",rows,True,True,reverse=side<0)
        for t in (.292,.461):
            path=[wing_blister(y,t,side)for y in line(8.192,10.206,71)]
            conduit(trim,"stripe",path,.0024,7)
        rim=[wing_blister(10.195,t,side)for t in theta]
        conduit(trim,"stone",rim,.0032,7,False,True)
        for t in line(.413,.533,8):
            p=wing_blister(10.187,t,side)
            rod(trim,"stencil",p-vec(Z)*.001,p+vec(Z)*.0027,.0053,8)
        # Narrow outboard continuation, beside the open main wheel well.
        cover=[]
        for y in line(10.188,13.77,91):
            a,b,z,h=spline(((10.188,2.993,3.113,1.763,2.075),
                            (10.357,2.986,3.126,1.78,2.089),
                            (11.744,2.994,3.129,1.846,2.139),
                            (12.937,2.999,3.124,1.889,2.14),
                            (13.46,3.003,3.108,1.971,2.164),
                            (13.77,3.039,3.076,2.04,2.203)),y)
            cover.append([vec((side*lerp(a,b,.5+.5*math.sin(t*TAU)),y,
                               lerp(z,h,.5+.5*math.cos(t*TAU))))for t in line(0.,1.,32)[:-1]])
        enamel(s,"under",cover,side<0,True)
        plate(s,"fog",cover[0],side>0)
        plate(s,"deep",cover[-1],side<0)
        skin_edge(trim,"stencil","shoulder",side,[(8.248,.764),(8.689,.806),(9.748,.946)],.004,.0021)
        stud_line(trim,"shoulder",side,[(8.347,.755),(9.111,.839),(9.784,.935)],.058,.0042,"stripe")
        skin_edge(trim,"stripe","shoulder",side,[(8.493,.775),(8.788,.812),(9.65,.904)],.0038,.0017)
        for t in (.12,.41,.74,.927):
            x=lerp(1.081,2.649,t)
            y=lerp(7.22,8.21,t)
            z=lerp(2.113,2.047,t)
            k=vec((side*x,y+.014,z))
            axis=vec((side*1.568,.99,-.066)).normalized()
            rod(trim,"groove",k-axis*.071,k+axis*.071,.0086,20,.001)
    lacquer(s)
    flush(trim)


def forward_trim(root):
    front_fittings(root)
    roots(root)


# Assembly: lower_trim
def wing_finish(root):
    s=batch(root,"wing_panels")
    strip=batch(root,"wing_lights")
    for side in (-1,1):
        hinge_blanking(s,side,3.246,6.315,True)
        hinge_blanking(s,side,3.406,4.943,False)
        hinge_blanking(s,side,5.017,6.316,False)
        for uv,tone,w in (
            ([(10.909,3.326),(12.642,4.836),(12.945,4.836),(13.691,5.483)],"fog",.0042),
            ([(10.787,3.221),(13.943,5.976)],"fog",.0028),
            ([(10.936,3.383),(11.56,3.942),(12.054,3.946),(12.091,3.786),
              (11.963,3.382),(11.772,3.382)],"fog",.0036),
            ([(12.721,4.094),(12.434,4.096),(12.519,4.503),(13.104,5.031),
              (13.263,4.982),(13.297,4.714),(13.195,4.558),(12.721,4.094)],"stone",.0041),
            ([(13.714,3.248),(13.809,4.92),(14.069,5.221)],"smoke",.0042),
            ([(14.246,3.184),(14.474,5.096)],"smoke",.0036),
            ([(15.237,3.453),(14.822,6.061),(14.873,6.303)],"smoke",.0048),
            ([(14.024,6.088),(14.236,6.296),(14.698,6.293),(14.76,6.188),(14.688,6.09)],"stone",.0035),
            ([(13.964,6.391),(14.382,6.799),(14.978,6.797),(14.978,6.409)],"opal",.037),
            ([(13.868,6.44),(14.685,6.932),(15.184,6.52)],"stone",.0044)):
            skin_edge(s,tone,"wing",side,uv,w,.0015)
        for uv in (
            [(10.968,3.331),(12.767,4.905),(13.34,5.382)],
            [(12.721,4.126),(13.169,4.557),(13.237,4.866)],
            [(13.833,4.048),(13.874,4.846)],[(14.276,6.255),(14.731,6.255)],
            [(13.891,6.43),(14.726,6.968),(15.186,6.568)],
            [(15.199,3.454),(14.776,6.094)]):
            stud_line(s,"wing",side,uv,.043,.0041,"stone")
        for x,y in ((3.629,12.327),(4.195,13.028),(5.039,13.497),(5.718,14.923),
                    (6.532,14.678),(3.761,14.325)):
            maintenance_cross(s,side,x,y)
        for uv in (
            [(10.879,-3.319),(12.668,-4.887),(13.441,-5.544)],
            [(14.216,-3.411),(14.357,-4.944),(14.553,-5.209)],
            [(14.867,-6.148),(15.189,-4.152)],
            [(14.241,-6.239),(14.666,-6.241),(14.705,-6.077),(14.279,-6.089)],
            [(13.868,-6.44),(14.612,-6.94),(15.228,-6.518)]):
            skin_edge(s,"stone","bottom_wing",side,uv,.004,.0016)
            stud_line(s,"bottom_wing",side,uv,.064,.0049,"stone")
        # The wingtip casing has separate lamps, lenses and short trailing wicks.
        x=6.416
        y=wing_outline(x)[0]
        z=wing_z(x,y,True)-.0137
        axis=vec((side*.711,.704,.003))
        bead(strip,"seal",(side*x,y+.013,z),(.035,.022,.072),28,15,axis)
        bead(strip,"red" if side>0 else "green",(side*(x+.004),y-.006,z+.001),
             (.022,.014,.048),30,18,axis)
        for x in (6.42,6.514):
            y=wing_outline(x)[1]
            z=wing_z(x,y,True)-.0137
            p=vec((side*x,y,z))
            rod(strip,"lateral",p-vec(Y)*.021,p+vec(Y)*.024,.0068,14,.0008)
            rod(strip,"fastener",p+vec(Y)*.013,p+vec(Y)*.113,.0022,12)
            rod(strip,"seal",p+vec(Y)*.111,p+vec(Y)*.12,.0032,12)
    lacquer(s)
    flush(strip)


def bottom_vents(s,side):
    # Narrow dark grilles sit on either side of the central panel line.
    for layer,dx,dy,key in ((.0022,.089,.242,"smoke"),(.0033,.076,.228,"ink"),
                             (.0041,.064,.217,"void")):
        shape=[(11.396+dy*t,1.-(.271+dx*q)/.87) for t,q in
               ((-1,-1),(1,-1),(1,1),(-1,1))]
        skin_fill(s,key,"keel",side,shape,layer,6)
    for y in line(11.208,11.581,11):
        skin_edge(s,"deep","keel",side,[(y,.641),(y,.745)],.0032,.0048,False,.021)
    if side<0:
        skin_fill(s,"ink","cowl",side,[(.123,.427),(.326,.428),(.317,.517),(.114,.513)],.003,12)
        for y in line(.131,.308,12):
            skin_edge(s,"deep","cowl",side,[(y,.431),(y,.512)],.006,.0044,False,.023)
        for t in line(.438,.501,5):
            skin_edge(s,"void","cowl",side,[(.124,t),(.318,t)],.008,.0049,False,.022)
    for j in range(8):
        offset=j*.018
        skin_edge(s,"fog","cowl",side,[(.077+offset,.531),(.069+offset,.624)],.016,.0021)
    for t in (.361,.648,.832):
        start=.051 if t>.76 else .022
        coaming=[(start,t),(.299,t),(.483,t+.019)]
        skin_edge(s,"smoke" if t<.75 else "stone","cowl",side,coaming,.0037,.0016)
        stud_line(s,"cowl",side,[(start,t+.008),(.286,t+.008)],.047,.0041,"stone")
    for y in (.289,.519,.773,.983):
        skin_edge(s,"smoke","cowl",side,[(y,t)for t in line(.212,.829,18)],.004,.0024,False,.021)


def ventral_panels(root):
    s=batch(root,"keel_panels")
    for side in (-1,1):
        bottom_vents(s,side)
        for a,b in ((7.632,12.223),(13.023,17.624)):
            bow=[(a,.998),(a-.108,.818),(a+.044,.681),(a-.119,.338),
                 (a-.097,.216),(a+.021,.183),(b-.089,.176),
                 (b+.021,.263),(b-.074,.46),(b+.044,.604),(b-.079,.863),(b,.998)]
            skin_edge(s,"ink","keel",side,bow,.007,.0018)
            skin_edge(s,"smoke","keel",side,[(a+.118,.169),(b-.128,.169)],.004,.0023)
            for y in (a+.195,b-.447):
                path=[(y,.833),(y+.279,.831),(y+.281,.896),(y,.898)]
                skin_edge(s,"smoke","keel",side,path,.004,.0013,True,.018)
        for y in (12.389,12.827):
            small=[(y,.285),(y+.058,.349),(y+.051,.571),(y,.637)]
            skin_edge(s,"smoke","keel",side,small,.0042,.0014)
        for y,t in ((8.362,.157),(9.675,.185),(11.827,.137),(12.71,.28),
                    (13.537,.291),(14.51,.316),(18.047,.445)):
            flush_fastener(s,"void","keel",side,(y,t),.013)
        skin_edge(s,"smoke","underwing",side,[(13.026,.446),(13.61,.505),(14.183,.517)],.004)
        skin_edge(s,"fog","underwing",side,[(9.334,.388),(9.813,.396),(10.163,.223)],.004)
        skin_edge(s,"smoke","cowl",side,[(.544,.27),(.817,.296),(.929,.269)],.004)
    for a,b in ((7.632,12.223),(13.023,17.624)):
        skin_edge(s,"void","keel",1,[(a,.999),(b,.999)],.016,.0019)
    lacquer(s)


def fairing_returns(root):
    s=batch(root,"aft_returns")
    for side in (-1,1):
        rows=[]
        for y in line(17.028,18.287,35):
            right=spline(((17.028,.877),(17.661,.881),(17.924,.91),(18.149,.944),(18.287,.919)),y)[0]
            left=lerp(.737,.59,ease(17.,18.3,y))
            z=lerp(2.28,2.248,ease(17.,18.3,y))
            h=lerp(.081,.016,ease(17.186,18.287,y))
            rows.append([(side*x,y,z+h*t)for x,t in
                         ((left,1.),(right-.032,.55),(right,.238),(right,-.323),
                          (right-.033,-.747),(left,-1.))])
        grid(s,"deep",rows,True,True,reverse=side<0)
        rows=[]
        for y in line(17.202,18.678,43):
            left=spline(((17.202,2.031),(17.723,2.045),(18.112,2.018),(18.678,2.335)),y)[0]
            right=lerp(2.253,2.492,ease(17.185,18.678,y))
            z=lerp(2.327,2.291,ease(17.312,18.671,y))
            w=lerp(.082,.014,ease(17.332,18.678,y))
            rows.append([(side*x,y,z+w*t)for x,t in
                         ((left,.32),(left+.039,.694),(right,1.),
                          (right,-1.),(left+.043,-.743),(left,-.268))])
        grid(s,"deep",rows,True,True,reverse=side<0)
    lacquer(s)


def lower_trim(root):
    wing_finish(root)
    ventral_panels(root)
    fairing_returns(root)


# Assembly: service_trim
def jaw_panels(s,side):
    section=[(2.334,.223),(2.504,.024),(2.997,.026),(3.184,.214),
             (3.087,.379),(2.454,.431)]
    skin_fill(s,"buffer","jaw",side,section,.0017,26)
    skin_edge(s,"opal","jaw",side,section,.004,.0019,True,.018)
    stud_line(s,"jaw",side,section,.036,.0037,"fog",True)
    seams=(
        [(1.891,.014),(1.893,.964)],
        [(2.243,.011),(2.262,.151),(2.327,.407),(2.381,.684)],
        [(3.35,.014),(3.408,.307),(3.494,.554),(3.571,.887)],
        [(3.469,.035),(3.518,.341),(3.618,.599),(3.636,.814)],
        [(3.875,.037),(3.991,.53),(4.105,.633)],
        [(4.448,.032),(4.47,.279),(4.515,.382),(4.595,.595)],
        [(5.411,.079),(5.485,.289),(5.516,.469),(5.569,.591)],
        [(3.469,.035),(4.448,.032)],
        [(4.12,.531),(4.594,.601),(5.569,.591)],
        [(3.747,.714),(3.963,.816),(4.153,.798),(4.237,.682)])
    for i,profile in enumerate(seams):
        skin_edge(s,"fog" if i not in (3,5) else "stone","jaw",side,profile,.0036,.0016,False,.017)
        if i in (0,1,3,4,5,7):
            stud_line(s,"jaw",side,[(y+.016,t)for y,t in profile],.032,.0041,"stone")
    for t in (.386,.526,.695,.832):
        start=.162+.141*t
        skin_edge(s,"fog","jaw",side,[(start,t),(1.237,t+.026),(1.791,t+.053)],.0041,.0013)
    skin_edge(s,"stone","chine",side,[(.102,.983),(.865,.988),(1.792,.986)],.004,.0017)
    for y,t in ((1.698,.191),(3.276,.285)):
        survey_disc(s,"jaw",side,(y,t),.031)
    for y,t in ((3.285,.057),(3.297,.134),(3.321,.237)):
        flush_fastener(s,"ink","jaw",side,(y,t),.0097)
        flush_fastener(s,"stone","jaw",side,(y-.029,t),.0063)
    access_legend(s,"jaw",side,(4.896,.189),.309,.069,"stone")
    skin_edge(s,"stone","jaw",side,[(5.047,.075),(5.111,.126),(5.155,.074)],.004)
    for y in (4.935,5.225):
        skin_edge(s,"ink","jaw",side,[(y,.067),(y+.041,.067)],.009)
        skin_edge(s,"ink","jaw",side,[(y+.02,.049),(y+.02,.084)],.007)
    for y in (4.134,4.276,4.537):
        flush_fastener(s,"deep","jaw",side,(y,.674),.0071)
    skin_edge(s,"ink","jaw",side,[(4.316,.993),(4.609,.995),(5.718,.997)],.0081)
    n=skin_frame("jaw",side,(5.831,.231))
    p=skin_uv("jaw",side,(5.831,.231))
    for j in range(4):
        a=j*PI/2
        c=p+vec((0.,.026*math.cos(a),0.))+n.cross(vec(Y))*(.026*math.sin(a))
        rod(s,"ink",c-n*.004,c+n*.004,.0092,10)


def prow(root):
    s=batch(root,"forward_panels")
    for side in (-1,1):
        jaw_panels(s,side)
        for uv in (
            [(1.844,.147),(1.845,.964)],
            [(2.078,.892),(2.373,.917),(2.564,.854)],
            [(2.442,.557),(2.725,.714),(3.541,.817)],
            [(2.29,.141),(2.199,.578),(2.265,.794)],
            [(3.247,.713),(3.301,.923),(3.311,.986)],
            [(4.012,.681),(3.999,.795),(4.333,.856),(4.673,.879)],
            [(4.118,.633),(4.493,.661),(4.681,.719)],
            [(5.501,.934),(5.523,.821),(5.401,.778)]):
            skin_edge(s,"stone","chine",side,uv,.0032,.0018,False,.019)
        stud_line(s,"chine",side,[(2.218,.807),(2.754,.881),(3.337,.851)],.045,.0039,"stone")
        stud_line(s,"chine",side,[(2.901,.526),(3.453,.677),(3.883,.678)],.036,.0035,"fog")
        skin_edge(s,"stone","chine",side,[(3.421,.922),(3.363,.982)],.005,.0016)
        for t in (.931,.966):
            p=(3.347,t)
            flush_fastener(s,"ink","chine",side,p,.0092)
        for i,(y,t) in enumerate(((3.256,.979),(3.339,.962),(4.033,.675),(4.707,.641))):
            flush_fastener(s,"fog","chine",side,(y,t),.008)
        n=skin_frame("keel",side,(6.613,.359))
        p=skin_uv("keel",side,(6.613,.359))
        bead(s,"ink",p+n*.006,(.041,.115,.016),28,15,n)
        skin_edge(s,"fog","keel",side,[(6.074,.583),(6.568,.612),(7.337,.593)],.003)
        stud_line(s,"keel",side,[(6.029,.561),(7.32,.574)],.046,.0041,"stone")
    lacquer(s)


def spine_vents(s,side):
    # A subdued blue inspection line runs around the swept dorsal shoulder.
    line1=[(6.395,.461),(7.041,.456),(8.139,.515),(8.682,.565),(9.925,.628),
           (10.61,.614),(11.51,.57),(12.281,.446),(12.722,.375)]
    skin_edge(s,"deep","dorsal",side,line1,.0076,.0016)
    skin_edge(s,"denim","dorsal",side,[(y,t+.012)for y,t in line1],.0041,.0015)
    for y0,y1 in ((6.404,7.134),(8.121,8.372),(11.197,11.626),(12.464,13.128)):
        a=lerp(.221,.294,ease(9.55,12.431,y0))
        b=lerp(.581,.694,ease(9.55,12.431,y0))
        skin_edge(s,"deep","dorsal",side,[(y0,a),(y0+.016,b),(y1,b),(y1-.017,a)],
                  .0031,.0013,False,.026)
    skin_edge(s,"smoke","dorsal",side,[(11.579,.031),(11.58,.827)],.0071,.0023)
    stud_line(s,"dorsal",side,[(11.607,.096),(11.607,.81)],.036,.004,"smoke")
    skin_fill(s,"deep","dorsal",side,[(5.974,.24),(6.088,.211),(6.118,.36),(5.976,.357)],
              .002,5)
    for t in (.252,.301,.328):
        skin_edge(s,"ink","dorsal",side,[(5.985,t),(6.092,t)],.008,.0026)
    for y,t in ((6.492,.331),(7.484,.368),(9.431,.287),(11.121,.741)):
        flush_fastener(s,"stone","dorsal",side,(y,t),.0057)
    if side>0:
        for y in (6.541,8.581,10.656):
            p=skin_uv("dorsal",side,(y,.002))
            rod(s,"deep",p-vec(Z)*.015,p+vec(Z)*.005,.048,32,.001)
            rod(s,"stone",p+vec(Z)*.003,p+vec(Z)*.007,.034,28,.001)
            rod(s,"deep",p+vec(Z)*.007,p+vec(Z)*.008,.019,24)
            flush_fastener(s,"ink","dorsal",side,(y+.116,.002),.018)
    for y,t in ((9.413,.133),(9.449,.106),(9.58,.111),(9.581,.142)):
        flush_fastener(s,"smoke","shoulder",side,(y,t),.0083)
    shape=[(9.31,.179),(9.406,.013),(9.659,.013),(9.594,.176)]
    skin_edge(s,"deep","shoulder",side,shape,.011,.0021,True)
    skin_fill(s,"stone" if side>0 else "deep","shoulder",side,shape,.0022,12)
    for i in range(11):
        a=.025+i*.0131
        off=.591*(a-.025)
        skin_edge(s,"smoke","shoulder",side,[(9.434-off,a),(9.616-off,a)],.008,.0035)
    path=[(8.188,.348),(8.301,.239),(8.765,.248),(8.685,.357)]
    skin_edge(s,"stone","shoulder",side,path,.0042,.0019,True)
    stud_line(s,"shoulder",side,path,.049,.0044,"stone",True)
    for coords in (
        [(8.559,.741),(9.129,.772),(10.523,.838),(11.479,.873),(11.52,.986)],
        [(9.311,.303),(10.336,.338),(10.334,.739)],
        [(10.761,.571),(11.832,.589),(12.036,.716),(12.372,.811)],
        [(11.532,.018),(11.621,.584)],
        [(12.597,.071),(12.768,.461),(12.706,.622),(12.849,.759)],
        [(12.772,.943),(13.665,.896),(13.943,.857)],
        [(13.199,.017),(13.286,.537),(13.41,.647)],
        [(13.904,.107),(13.912,.371),(13.851,.473)]):
        skin_edge(s,"smoke","shoulder",side,coords,.0035,.0013)
        stud_line(s,"shoulder",side,[(y+.019,t)for y,t in coords],.052,.0036,"smoke")
    for y,t in ((13.068,.143),(13.811,.557)):
        p=skin_uv("shoulder",side,(y,t))
        n=skin_frame("shoulder",side,(y,t))
        rod(s,"deep",p-n*.007,p+n*.005,.051,36,.002)
        rod(s,"stone",p+n*.005,p+n*.008,.041,28,.001)
        rod(s,"ink",p+n*.008,p+n*.01,.024,22)
        flush_fastener(s,"ink","shoulder",side,(y-.106,t),.0172)


def dorsal_fittings(root):
    s=batch(root,"service_panels")
    hardware=batch(root,"dorsal_fittings")
    for side in (-1,1):
        spine_vents(s,side)
        cap_markings(s,side)
        p=skin_uv("shoulder",side,(13.968,.292))
        n=skin_frame("shoulder",side,(13.968,.292))
        rod(hardware,"seal",p-n*.032,p+n*.018,.054,34,.002)
        bead(hardware,"silver",p+n*.012,(.046,.061,.029),30,17,n)
        skin_fill(s,"smoke","shoulder",side,
                  [(13.962,.354),(14.001,.325),(14.139,.333),(14.162,.376),(14.119,.413),(13.985,.403)],
                  .0021,7)
        window=[(14.817,.83),(14.776,.882),(15.266,.893),(15.329,.834)]
        skin_edge(s,"stone","saddle",side,window,.016,.0024,True,.016)
        skin_fill(s,"void","saddle",side,window,.0029,12)
        skin_edge(s,"silver","saddle",side,window[:2],.012,.0039)
        for y in (14.357,14.439,14.518):
            skin_edge(s,"smoke","saddle",side,[(y,.128),(y+.004,.227)],.0038,.0017)
        for q in (.127,.906):
            skin_edge(s,"smoke","saddle",side,[(14.618,q),(16.259,q),(17.346,q)],.0046,.0021)
            stud_line(s,"saddle",side,[(14.628,q+.011),(17.237,q+.011)],.052,.0041,"stone")
    lacquer(s)
    flush(hardware)


def service_trim(root):
    prow(root)
    dorsal_fittings(root)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Preserve the painted pixel boundaries and heat gradients on the metal skins.
    # Separate bright overlapping hoop edges from the oxidised nozzle interior.
    apply_finishes(root, [
        layer("livery", "satin", .173, .554, .357, pitch=2.13),
        layer("cone", "satin", .071, .633, .256),
        layer("fog denim stone sage", "satin", .198, .5, .305),
        layer("seal groove cable", "trim", .024, .738),
        layer("matte coal console bezel", "trim", .055, .676),
        layer("primer cast", "paint", .071, .587, .3, coat=(.164,.25)),
        layer("glass", "glass", .435, .105, coat=(.67,.057)),
        layer("landing aqua", "glass", .336, .098, coat=(.571,.066)),
        layer("visor reflector", "glass", .532, .128, coat=(.56,.085)),
        layer("steel fastener", "alloy", .867, .413, .419),
        layer("lateral charcoal slot", "satin", .098, .783, .252),
        layer("white brick scarlet stripe", "satin", .065, .611, .255),
        layer("deep_metal", "alloy", .716, .577, .411),
        layer("patina", "temper", .821, .487, .555, pitch=1.167),
        layer("char", "temper", .75, .558, .619),
        layer("nickel silver", "alloy", .897, .359, .475, pitch=.458),
        layer("inside", "temper", .372, .815, .709),
        layer("smoked", "temper", .596, .627, .625),
        layer("bronze", "alloy", .842, .431, .412),
        layer("rubber", "rubber", .006, .865, .661, colour="25282b"),
        layer("contact", "rubber", .012, .781, .76, colour="383937"),
        layer("hub guard", "paint", .08, .499, .273, coat=(.351,.216)),
        layer("chrome", "chrome", .985, .133),
        layer("foam glove fabric olive", "weave", .021, .915, .625),
        layer("strap", "weave", .032, .746, .51, pitch=.037),
    ])
