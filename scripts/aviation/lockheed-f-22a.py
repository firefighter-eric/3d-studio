"""F-22A / Tyndall display livery. Sculpted from public airshow photographs.

Exterior study with a representative empty cockpit. Station distances in
this file are artist's control points measured from the nose. The aircraft
is assembled in Blender metres with +X to port and the nose facing -Y.

The public dimensions in the companion study fix the overall envelope.
All cross sections, pocket depths, small fittings and hinge lines are
visual approximations. The landing gear is displayed down. Sheets of
registration marks and paint are modelled separately from moving surfaces.
"""

L = 18.923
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


def flush(s, colour=None, crease=48):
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
        layer = data.color_attributes.new(name="Pigment", type="FLOAT_COLOR", domain="POINT")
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
            conduit(s,"scarlet",path,.00175,7)
        for j in range(14):
            t=.121+j*.071
            a=vec((0.,math.cos(t),math.sin(t)))
            b=axis.cross(a)
            p=c+axis*(.482*width)+a*(radius*.744)
            block(s,"contact",p,(radius*.024,radius*(.044+.008*(j%3)),radius*.009),
                  0.,axis,b)


def wheel_hub(s,center,r,width,main):
    # An open eight-spoke casting for the mains and the solid front dish.
    c=vec(center)
    h=width*.5
    rim=.581 if main else .554
    rod(s,"gunmetal",c-vec(X)*h*.497,c+vec(X)*h*.497,r*.563 if main else .531*r,62)
    rod(s,"steel",c-vec(X)*h*.967,c+vec(X)*h*.967,r*.141,48,.006)
    for side in (-1,1):
        axis=vec((side,0.,0.))
        outer=side>0 and main
        key="gunmetal" if main and not outer else "ceramic"
        profile=((.454,.55),(.711,.565),(.799,.566),(.857,.566),(.862,.559),
                 (.858,.545),(.844,.535),(.809,.535),(.797,.517),(.761,.511),
                 (.758,.473),(.774,.457),(.781,.444),(.769,.437),(.465,.437))
        rows=[(h*a,r*b*rim/.566) for a,b in profile]
        swatch=[key]*14
        for j in (0,6,9):
            swatch[j]="alloy"
        revolve(s,swatch,c,axis,rows,92,False)
        if outer:
            for j in range(8):
                yaw=j*PI*.25
                chord=[]
                back=[]
                # Fillets pinch the spoke at its waist.
                for t in line(.174,.477,20):
                    k=spline(((.174,.31,.897),(.253,.236,.843),(.321,.168,.825),
                              (.385,.156,.806),(.423,.195,.773),(.477,.291,.758)),t)
                    span,d=k
                    edge=[]
                    base=[]
                    for a in line(-1.,1.,12):
                        phi=yaw+span*a
                        p=c+vec((0.,-math.sin(phi),math.cos(phi)))*t*r
                        edge.append(p+axis*h*(d-.038*a*a))
                        base.append(p+axis*h*.477)
                    chord.append(edge)
                    back.append(base)
                grid(s,"ceramic",chord,reverse=True)
                for a in (0,-1):
                    grid(s,"ceramic",[[p[a],q[a]] for p,q in zip(chord,back)],reverse=a!=0)
                axis0=vec((0.,-math.sin(yaw),math.cos(yaw)))
                p=c+axis*h*.79+axis0*(.404*r)
                rod(s,"alloy",p,p+axis*.0043,.016,18,.001)
                rod(s,"ceramic",p+axis*.003,p+axis*.0071,.012,14,.001)
                rod(s,"steel",p+axis*.006,p+axis*.009,.006,6,.0005,False)
        elif not main:
            dish=((.751,.438),(.754,.39),(.731,.36),(.69,.315),(.653,.241),
                  (.658,.224),(.829,.194),(.881,.179),(.88,.123))
            revolve(s,"ceramic",c,axis,[(h*a,r*b) for a,b in dish],72,False)
            for j in range(6):
                phi=(j+.33)*TAU/6
                p=c+vec((0.,-math.sin(phi),math.cos(phi)))*(.291*r)+axis*h*.681
                rod(s,"steel",p-axis*.002,p+axis*.0021,r*.043,16,.001)
                rod(s,"alloy",p+axis*.0019,p+axis*.0041,r*.028,6,.00033,False)
        else:
            ring=((.414,.429),(.761,.447),(.87,.429),(.933,.371),(.935,.249),
                  (.912,.212),(.819,.161),(.768,.142))
            revolve(s,"steel",c,axis,[(h*a,r*b)for a,b in ring],80,False)
            for j in range(10):
                phi=j*TAU/10
                a=vec((0.,-math.sin(phi),math.cos(phi)))
                p=c+axis*h*.97+a*(.348*r)
                block(s,"gunmetal",p,(.088,.068,.049),.008,axis,a,2)
                bright_bolt(s,p+axis*.025,axis,.01,"steel","gunmetal")
        # Recessed centre cap with alternating flats and rounded dowels.
        key="ceramic" if outer else "alloy"
        cap=((.467,.22),(.753,.235),(.894,.219),(.917,.193),(.935,.162),
             (.932,.153),(.906,.14),(.953,.128),(.967,.097))
        if main:
            revolve(s,key,c,axis,[(h*a,r*b) for a,b in cap],56,True)
            for j in range(8):
                phi=(j+.5)*TAU/8
                p=c+vec((0.,-math.sin(phi),math.cos(phi)))*(.19*r)+axis*h*.923
                rod(s,"steel",p-axis*.002,p+axis*.002,.01,16,.001)
                rod(s,key,p+axis*.001,p+axis*.0074,.007,6,.001,False)
        else:
            p=c+axis*.884*h
            rod(s,"alloy",p,p+axis*.029,.039,24,.003)
            rod(s,"steel",p+axis*.022,p+axis*.035,.028,12,.002)
        p=c+axis*h*.967
        rod(s,"alloy",p-axis*.001,p+axis*.002,r*.072,28,.0008)
        phi=1.243
        p=c+vec((0.,-math.sin(phi),math.cos(phi)))*(.504*r)+axis*h*.759
        rod(s,"steel",p-axis*.004,p+axis*.019,.0062,14,.001)
        rod(s,"gunmetal",p+axis*.017,p+axis*.022,.0053,8,.0008)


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


def camouflage(s):
    # Low contrast scalloped overspray continues over the joints of the
    # main planes. These painterly marks are defined in aircraft space.
    patches = (
        (.717,6.647,.578,.56,-.558),(-.942,6.931,.424,.724,.615),
        (1.121,7.478,.561,1.13,-.863),(-1.45,7.886,.391,1.12,-.728),
        (-.901,8.407,.552,1.636,-1.095),(1.128,9.768,.643,1.432,.076),
        (-1.51,9.124,.556,1.14,-.487),(.421,10.237,.981,.617,.532),
        (.33,10.812,.435,.724,-.284),(-.293,11.026,1.091,.819,.266),
        (.899,12.011,.412,1.523,.813),(-.914,12.675,.429,1.669,-1.02),
        (.058,12.342,1.015,.947,.202),(-.104,14.067,.41,.653,-.748)
    )
    colors=[]
    for x,y,z in s["pts"]:
        a=abs(x)
        rough=.0025*math.cos(9*x+6*y)*math.sin(7*y-2*z)
        rough+=.0021*math.cos(14.67*x-8.12*y)*math.cos(28*y-2*z)
        crown=ease(1.691,2.477,z)
        b=ease(2.253,2.947,a)
        metal=lerp(.211,.272,lerp(crown,.671,b))+rough
        if y<5.2:
            metal+=.027*ease(2.3,1.3,y)*crown
        if y<15.587 and a<6.66 and y>5.398:
            u=a+.047*math.cos(5.825*y+2*x)+.016*math.sin(14.36*y-6*x)
            v=y+.053*math.cos(5.743*x-2*y)+.027*math.sin(9.32*x+13.16*y)
            if a<2.461:
                r=1.24
                for cx,cy,dx,dy,k in patches:
                    p=(u if x>0 else -u)-cx
                    if abs(p)<=1.16*dx:
                        q=v-cy-p*k
                        r=min(r,(p/dx)**2+(q/dy)**2)
                stain=ease(1.169,.749,r)
            else:
                stain=0.
            if a>1.779:
                f=u-2.54
                fore=9.693+f*.912+.128*math.sin(1.36*v+3*x)
                rear=14.382-f*.287+.151*math.cos(3.71*x)
                fade=min(v-fore,rear-v,6.245-u,u-2.581-.527*math.cos(2*v))
                wing=ease(-.139,.121,fade)
                stain=lerp(stain,wing,ease(1.776,2.642,a))
            if a<2.3:
                mask=ease(2.114,2.476,z)
            else:
                mask=ease(-.0015,.017,z-midplane(a,y))
                leading=8.511+(a-2.256)*.907
                margin=(y-leading)-.59
                stripe=ease(.081,.0,abs(margin))*.074
                metal+=mask*stripe
            metal-=mask*(.102*stain+.012*math.sin(4.718*x-1.81*y))
        if y>13.732 and a<1.82:
            metal-=.084*ease(13.732,16.021,y)*ease(1.799,1.149,a)
        metal+=.009*math.cos(2.1*y-.422*x)*crown
        # Small variations of the finish and warmer stains along the belly.
        grain=.0126*math.sin(117.132*x+9.6*y)*math.cos(108.452*y+11.12*z)
        grain+=.0092*math.cos(31.06*x+11.*z)*math.sin(66.72*y-12.563*z)
        tide=.0137*math.sin(14.535*x+2.1*y)*math.cos(4.606*y+x*2.742)
        tide+=.011*math.sin(39.6*x+10.381*y)*math.sin(21.71*y+19.1*z)
        grain+=tide*ease(1.053,2.741,y)
        stain=0.
        if a<2.047 and z<2.038:
            span=ease(1.923,1.257,a)
            ventral=span*ease(1.985,1.123,z)*ease(8.179,11.294,y)
            var=.81+.081*math.sin(9.741*x+8.63*y)+.111*math.cos(27.4*x+3.27*y)
            streak=ease(10.916,14.833,y)*ease(16.36,15.117,y)
            streak*=1.+.16*math.sin(74.712*x-2.77*y)
            stain=ventral*var*(.055+.059*streak)
            stain+=.014*span*ease(2.138,.966,z)*ease(1.95,2.461,y)
        metal=max(.059,metal+grain-stain)
        colors.extend((metal*.957+stain*.117,metal*.99,metal*1.045-stain*.112,1.))
    return flush(s,colors,47)


def fore_values(y):
    # Half-width, chine height, crown, keel, keel flat and chine curvature.
    return spline((
        (0., .0021,1.739,1.741,1.737,.00031,1.91),
        (.112,.091,1.746,1.811,1.671,.009,1.883),
        (.384,.233,1.765,1.953,1.548,.026,1.851),
        (.784,.398,1.793,2.096,1.441,.046,1.759),
        (1.243,.536,1.826,2.201,1.35,.068,1.612),
        (1.676,.627,1.857,2.284,1.284,.083,1.543),
        (2.073,.687,1.885,2.371,1.232,.097,1.489),
        (2.264,.708,1.897,2.445,1.203,.111,1.46),
        (2.694,.744,1.927,2.605,1.152,.145,1.428),
        (3.527,.799,1.981,2.857,1.081,.196,1.349),
        (4.346,.843,2.033,3.019,1.025,.219,1.235),
        (4.772,.867,2.068,3.063,1.009,.229,1.113),
        (5.204,.908,2.132,3.079,.993,.231,1.047),
        (5.663,.955,2.204,3.089,.976,.232,1.018),
        (6.105,.99,2.259,3.037,.965,.236,1.016),
        (6.543,1.023,2.295,2.949,.957,.243,1.008),
        (7.194,1.062,2.362,2.817,.953,.263,1.003),
        (7.804,1.085,2.414,2.736,.951,.267,1.001),
        (8.544,1.102,2.43,2.682,.949,.273,1.001)
    ),y)


def canopy_form(t,u):
    # Continuous crown with corners swept aft at the windscreen and a
    # reversed scallop at the back. t follows the sill, u is half-arc.
    width=spline(((0,.306),(.13,.396),(.4,.492),(.693,.532),(.87,.519),(1.,.463)),t)[0]
    ctr=2.264+3.399*t
    crown=spline(((2.264,2.445),(2.468,2.558),(2.948,2.842),
                  (3.453,3.121),(3.808,3.248),(4.078,3.28),
                  (4.357,3.261),(4.855,3.184),(5.361,3.117),(5.663,3.089)),ctr)[0]
    rim=2.387+.338*t-.018*t*(1-t)
    theta=1.168+.163*math.sin(PI*t)
    a=u*theta
    x=width*math.sin(a)/math.sin(theta)
    y=ctr+u*u*lerp(.451,-.427,t)
    z=crown-(crown-rim)*(1.-math.cos(a))/(1.-math.cos(theta))
    return x,y,z


def deck_edge(y,top):
    if y<2.264 or y>5.663:
        return 0.,top
    if y<2.715:
        x,h,z=canopy_form(0.,math.sqrt(clamp((y-2.264)/.451)))
    elif y<=5.236:
        x,h,z=canopy_form((y-2.715)/2.521,1.)
    else:
        x,h,z=canopy_form(1.,math.sqrt(clamp((5.663-y)/.427)))
    return x,z


def brow_profile(y,g):
    w,c,t,b,k,h=g
    x,z=deck_edge(y,t)
    # Express the crown in full-section coordinates. Using an incomplete
    # Bezier arch here would pinch the surface where the canopy cut begins.
    a=.157+.159*ease(1.722,2.331,y)+.092*ease(4.223,5.623,y)-.207*ease(5.777,7.411,y)
    d=(x/w)**2
    return x,a,(z-c)/((1.-d)*(1.-a*d))


def fore_skin(y,g,profile,zone,u,sign):
    w,c,t,b,k,h=g
    if zone and y>5.667:
        f=ease(5.667,6.456,y)
        values=scoop_values(y)
        k=lerp(k,values[4],f)
        b=lerp(b,values[3],f)
    if zone==0:
        lip,a,height=profile
        x=lerp(lip,w,u)
        d=(x/w)**2
        z=c+height*(1.-d)*(1.-a*d)
    elif zone==1:
        x=lerp(w,k,u)
        along=max(0.,1.-u)**h
        if y<4.28:
            # The ogive rounds into the narrow centreline, and flattens
            # into a distinct chine before reaching the nose wheel.
            r=(k/w)**h
            rounded=((x/w)**h-r)/(1.-r)
            along=lerp(rounded,along,ease(1.92,4.28,y))
        z=b+(c-b)*along
    else:
        x=k*(1.-u)
        drop=(.012+.011*ease(5.5,3.9,y))*ease(0.,1.612,y)*ease(6.855,4.515,y)
        if y<4.28:
            r=(k/w)**h
            drop=lerp(.5*h*(c-b)*r/(1.-r),drop,ease(1.92,4.28,y))
        z=b-drop*(2*u-u*u)
    return (sign*x,y,z)


def fore_uv(zone,y,u,sign):
    g=fore_values(y)
    profile=brow_profile(y,g) if zone==0 else None
    return fore_skin(y,g,profile,zone,u,sign)


def scoop_edge(f,side):
    # y of the four raked creases around each intake.
    if side==0:
        return lerp(4.772,5.687,f)
    if side==1:
        return lerp(5.687,6.208,f)
    if side==2:
        return lerp(6.208,5.613,f)
    return lerp(5.613,4.772,f)


def scoop_values(y):
    return spline((
        (4.772,1.817,1.917,1.179,.98,.294),
        (5.687,1.886,1.92,1.197,.98,.289),
        (6.208,1.943,1.936,1.236,.977,.28),
        (6.917,2.018,1.964,1.304,.965,.256),
        (7.727,2.136,2.019,1.367,.956,.267),
        (8.544,2.257,2.041,1.412,.949,.273)
    ),y)


def scoop_rail(y,g,q,zone,u,sign):
    w,c,t,b,k,h=g
    xo,zo,xl,zl,xi=q
    if zone==0:
        # Rising blend from the shallow inlet roof into the chine.
        x=lerp(w,xo,u)
        z=lerp(c,zo,u)+.087*math.sin(PI*u)*ease(4.774,7.361,y)*ease(8.853,7.057,y)
    elif zone==1:
        # Outer wall has a returned corner near the keel.
        f=ease(.699,1.,u)
        x=lerp(xo,xl,u)+.039*f*math.sin(PI*u)
        z=lerp(zo,zl,u)
    elif zone==2:
        x=lerp(xl,xi,u)
        z=zl-.008*math.sin(PI*u)*ease(7.145,6.341,y)
    else:
        x=lerp(xi,w,u)+.009*math.sin(PI*u)
        z=lerp(zl,c,u)
    return sign*x,y,z


def scoop_uv(zone,y,u,sign):
    return scoop_rail(y,fore_values(y),scoop_values(y),zone,u,sign)


def skin_uv(zone,sign,p):
    y,u=p
    if zone<3:
        return vec(fore_uv(zone,y,u,sign))
    if zone<7:
        return vec(scoop_uv(zone-3,y,u,sign))
    return vec(spine_uv(zone-7,y,u,sign))


def canopy_station(t,u):
    # Map the topological rectangle onto the two swept end bows. The front
    # bow forms a shallow W along the lower edge of the transparency.
    w=min(1.,abs(u)*1.25)
    front=.054-.142*w+.304*w**3.1
    rear=.953-.012*w-.016*w*w
    if t<.2:
        a=front*t*5.
    elif t>.8:
        a=lerp(rear,1.,(t-.8)*5.)
    else:
        a=lerp(front,rear,(t-.2)/.6)
    edge=.874-.092*(2.*a-1.)**2
    v=edge*w+max(0.,abs(u)-.8)*5.*(1.-edge)
    return a,v if u>=0. else -v


def canopy_point(t,u):
    a,v=canopy_station(t,u)
    x,y,z=canopy_form(a,v)
    return vec((x*.995,y+.002*(.5-a),z+.007))


def canopy_normal(t,u):
    d=canopy_point(t+.0008,u)-canopy_point(t-.0008,u)
    e=canopy_point(t,u+.0008)-canopy_point(t,u-.0008)
    return e.cross(d).normalized()


def canopy_layer(t,u,d=0.):
    p=canopy_point(t,u)
    if d:
        p+=canopy_normal(t,u)*d
    return p


def frame_path(sign):
    path=[(0.,sign*u) for u in line(0.,1.,38)[:-1]]
    path.extend((t,float(sign)) for t in line(0.,1.,81)[:-1])
    path.extend((1.,sign*u) for u in line(1.,0.,43))
    return path


def rear_values(y):
    # Rising shoulders merge with two barrel crowns. The underbody rolls
    # away sooner, around the main gear cutouts and under the tail.
    return spline((
        (8.544,.689,1.102,2.257,1.412,2.682,2.568,2.43,2.041,.949,.949,.949),
        (9.07,.686,1.147,2.343,1.43,2.663,2.562,2.403,2.055,.945,.944,.943),
        (9.911,.687,1.214,2.391,1.441,2.632,2.568,2.367,2.077,.94,.937,.938),
        (10.818,.689,1.25,2.408,1.447,2.609,2.589,2.355,2.085,.94,.942,.94),
        (11.64,.688,1.276,2.425,1.466,2.586,2.633,2.346,2.079,.967,.943,.94),
        (12.275,.688,1.311,2.423,1.461,2.54,2.671,2.338,2.063,1.048,.971,.978),
        (12.863,.69,1.333,2.382,1.453,2.472,2.688,2.329,2.036,1.109,.992,1.058),
        (13.312,.689,1.345,2.296,1.443,2.389,2.69,2.321,2.029,1.174,1.036,1.16),
        (13.889,.689,1.34,2.145,1.421,2.311,2.674,2.312,2.023,1.27,1.099,1.242),
        (14.66,.687,1.331,1.949,1.376,2.324,2.622,2.319,2.017,1.396,1.181,1.331),
        (15.167,.687,1.317,1.87,1.339,2.383,2.581,2.347,2.007,1.457,1.236,1.372),
        (15.754,.687,1.311,1.865,1.311,2.406,2.516,2.406,1.984,1.397,1.284,1.394)
    ),y)


def deck_curvature(x,span,a,b,g0,g1):
    r=x*(1.-x)
    return lerp(a,b,x*x*(3.-2.*x))+span*r*((1.-x)*g0-x*g1)
def spine_point(y,g,j,u,sign=1):
    a,b,c,d,p,q,r,t,f,h,k=g
    s=ease(8.544,12.386,y)
    if j==0:
        x=a*u
        z=deck_curvature(u,a,p,q,0.,-.284*(1.-s))
    elif j==1:
        x=lerp(a,b,u)
        z=deck_curvature(u,b-a,q,r,-.284*(1.-s),-.336-.771*s+.493*ease(14.921,15.754,y))
    elif j==2:
        x=lerp(b,c,u)
        z=lerp(r,t,u)+.021*math.sin(PI*u)*ease(8.544,9.644,y)
        z+=.057*math.sin(PI*u)*ease(13.941,15.754,y)
        mix=ease(8.636,9.366,y)*ease(14.877,13.942,y)
        mix*=ease(.112,.843,u)*ease(.989,.934,u)
        if mix>0.:
            upper=midplane(x,y)+main_thickness(x,y)+(.886-u)*.097
            z=lerp(z,upper,mix)
    elif j==3:
        x=lerp(c,d,u)+.039*ease(.699,1.,u)*math.sin(PI*u)*(1.-s)
        z=lerp(t,f,u)-(.041*s+.041*ease(13.041,15.754,y))*math.sin(PI*u)
    elif j==4:
        x=lerp(d,a,u)
        z=deck_curvature(u,d-a,f,h,-.679*ease(11.568,13.714,y),0.)
    else:
        x=a*(1.-u)
        z=deck_curvature(u,a,h,k,0.,0.)
    if y<9.07 and j<2:
        z=lerp(2.43+.252*(1.-(x/1.102)**2)*(1.-.201*(x/1.102)**2),
               z,ease(8.544,9.07,y))
    return sign*x,y,z


def spine_uv(j,y,u,sign):
    return spine_point(y,rear_values(y),j,u,sign)


def well_station(zone,u,forward):
    if forward:
        if zone==3:
            return 10.838+.224*u
        return 11.062+.341*u
    if zone==3:
        return 12.588-.074*u
    return 12.514-.393*u


def main_edges(x):
    lead=8.511+(x-2.256)*.907
    trail=15.493+(x-2.758)*.894
    if x>2.758:
        trail=15.493-(x-2.758)*.29631
    if x>5.937:
        trail=14.551-(x-5.937)*.889
    slat=lead+.476-.063*ease(2.41,6.782,x)
    hinge=14.318-.128*(x-2.796)
    return lead,trail,slat,hinge


def midplane(x,y):
    return 2.018-.0284*(x-2.258)+.0057*(y-11.211)


def main_thickness(x,y):
    lead,trail,slat,hinge=main_edges(x)
    u=clamp((y-lead)/(trail-lead))
    span=clamp((x-2.292)/4.49)
    thick=lerp(.178,.031,span**.861)*(.981-.13*ease(2.443,1.81,x))
    airfoil=max(0.,math.sin(PI*u))**.699*(1.28-.59*u)
    glove=.018*ease(2.728,1.863,x)*ease(9.45,10.28,y)*ease(14.955,13.673,y)
    return .0041+thick*airfoil+glove


def main_surface(x,y,h,sign,offset=0.):
    z=midplane(x,y)+h*(main_thickness(x,y)+offset)
    return vec((x*sign,y,z))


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


def wing_patch(s,key,start,end,sign,h,n=27,m=1,offset=.002):
    rows=[]
    for i in line(0.,1.,n):
        a,b=[(lerp(k[0],j[0],i),lerp(k[1],j[1],i)) for k,j in zip(start,end)]
        rows.append([main_surface(lerp(a[0],b[0],u),lerp(a[1],b[1],u),h,sign,offset)
                     for u in line(0.,1.,m)])
    q=rows[0][1]-rows[0][0]
    w=rows[1][0]-rows[0][0]
    swap=q.cross(w).z*h<0.
    grid(s,key,rows,reverse=swap)
    tape_return(s,key,rows,vec(Z)*h*(offset+.00033),swap)


def wing_ink(s,key,points,sign,h,r=.003,offset=.0028):
    path=strokes(points,r,.031)
    rows=[[main_surface(p.x,p.y,h,sign,offset) for p in row] for row in path]
    grid(s,key,rows,reverse=sign*h<0.)
    tape_return(s,key,rows,vec(Z)*h*(offset+.00043),sign*h<0.,points[0]==points[-1])


def tail_edges(x):
    a=14.868+.909*(x-1.923)
    b=18.057+.99426*(x-1.923)
    if x>2.794:
        b=L-.331*(x-2.794)
    if x==2.794:
        b=L
    return a,min(L,b)


def tail_surface(x,y,h,sign,add=0.):
    front,back=tail_edges(x)
    t=clamp((y-front)/(back-front))
    w=.101-.0273*(x-1.923)
    z=2.011+.0098*(x-1.923)+.0047*(y-16.798)
    thickness=.0047+w*math.sin(PI*t)**.755*(1.183-.384*t)
    root_clip=.153*ease(2.339,1.923,x)*ease(16.534,14.877,y)
    return vec(((x+root_clip)*sign,y+.909*root_clip,z+h*(thickness+add)))


def fin_profile(z):
    front=12.971+.474*(z-2.32)
    rear=16.882-.483*(z-2.48)
    return front,rear,rear-.866


def fin_surface(y,z,h,sign,add=0.):
    a,b,k=fin_profile(z)
    u=clamp((y-a)/(b-a))
    f=(z-2.119)/2.961
    thickness=.005+.082*(1.-.668*f)*(math.sin(PI*u)**.747)*(1.-.34*u)
    x=1.542+.512*(z-2.32)+.024*(y-12.96)
    return vec((sign*(x+h*(thickness+add)),y,z))


def fin_ink(s,key,sign,coords,offset=.003,h=1):
    # Fan the glyphs and insignia in parameter space so they sit flush
    # against the fin camber rather than on a common floating plane.
    center=tuple(sum(p[k] for p in coords)/len(coords) for k in (0,1))
    p=fin_surface(center[0],center[1],h,sign,offset)
    ring=[]
    for a,b in zip(coords,coords[1:]+coords[:1]):
        n=max(1,math.ceil(math.hypot(a[0]-b[0],a[1]-b[1])/.024))
        ring.extend((lerp(a[0],b[0],j/n),lerp(a[1],b[1],j/n)) for j in range(n))
    points=[p]
    faces=[]
    count=len(ring)
    level=max(1,math.ceil(max(math.hypot(x-center[0],y-center[1]) for x,y in ring)/.038))
    for i in range(1,level+1):
        for j,(x,y) in enumerate(ring):
            a=1+(i-1)*count+j
            b=1+(i-1)*count+(j+1)%count
            points.append(fin_surface(lerp(center[0],x,i/level),lerp(center[1],y,i/level),h,sign,offset))
            faces.append((0,a,b) if i==1 else (a-count,a,b,b-count))
    normal=(points[1]-p).cross(points[2]-p)
    swap=normal.x*sign*h<0.
    mesh(s,key,points,faces,True,swap)
    cap=points[-count:]
    grid(s,key,[[p-vec(X)*sign*h*(offset+.00025) for p in cap],cap],True,reverse=swap)


def fin_stroke(s,key,sign,coords,r,offset=.003,h=1):
    rows=[]
    for pair in strokes(coords,r,.019):
        rows.append([fin_surface(p.x,p.y,h,sign,offset) for p in pair])
    grid(s,key,rows,reverse=sign*h<0.)
    tape_return(s,key,rows,vec(X)*sign*h*(offset+.0005),sign*h<0.,coords[0]==coords[-1])


def stencil(letter):
    # Chamfered airframe stencils on a normalized em square.
    if letter=="T":
        return (((0,1),(1,1)),((.5,1),(.5,0)))
    if letter=="Y":
        return (((0,1),(.5,.449),(1,1)),((.5,.465),(.5,0)))
    if letter=="A":
        return (((0,0),(.448,1),(.552,1),(1,0)),((.164,.316),(.836,.316)))
    if letter=="F":
        return (((0.,0.),(0.,1.),(1.,1.)),((0.,.524),(.783,.524)))
    if letter=="0":
        return (((.245,1.),(.758,1.),(1.,.846),(1.,.157),(.758,0.),(.245,0.),
                 (.0,.157),(.0,.846),(.245,1.)),)
    if letter=="5":
        return (((1.,1.),(.027,1.),(.027,.595),(.781,.595),
                (1.,.45),(1.,.149),(.775,0.),(.212,0.),(.0,.144),(.0,.216)),)
    if letter=="9":
        return (((.0,.185),(.0,.132),(.233,0.),(.773,0.),(1.,.154),
                (1.,.852),(.773,1.),(.234,1.),(.0,.847),(.0,.644),
                (.236,.49),(.769,.49),(1.,.644)),)
    return ()


def thermal_finish(s):
    # Vary the tint in streaks parallel to the wear on each petal.
    color=[]
    for x,y,z in s["pts"]:
        u=abs(x)
        phase=math.cos(43.12*u+5.27*y+z*1.156)
        fleck=.023*math.sin(115.71*y+31.42*u)*math.cos(45.3*z+39.2*x)
        band=.035*math.sin(24.91*u+y*.364)*math.cos(y*7.951)+fleck
        band+=.024*math.cos(53.88*u+5.17*y)*math.sin(12.9*y+z*8.85)
        band+=.028*math.sin(172.59*x+57.989*y)*math.sin(89.516*y-3.451*z)
        edge=ease(.323,.441,abs(u-.691))
        soot=ease(15.894,15.417,y)*.14
        base=.259+band-.034*phase-soot-.068*edge
        oxide=.084*ease(.41,.98,phase)
        color.extend((base*1.147,base*(.991-oxide*.351),base*(.898-oxide),1.))
    return flush(s,color)


def fairing_point(sign,u,v,h):
    # The two canoe fairings taper to the horizontal outer chisel.
    g=rear_values(15.754)
    start=vec(spine_point(15.754,g,2 if h>0 else 3,u if h>0 else 1.-u,sign))
    x=lerp(1.294,1.893,u)
    y=lerp(17.406,18.006,u)
    z=lerp(1.96,2.013,u)
    p=start.lerp(vec((sign*x,y,z)),v)
    over=.14*math.sin(PI*v)*(.86-.71*u)
    p.z+=h*(.0065*v+over)
    return p


def splitter_point(u,v,h,sign):
    # Central chisel, with the lower edge reflecting a warmer finish.
    start=vec(spine_uv(0 if h>0 else 5,15.754,u*.141/.687 if h>0 else 1.-u*.141/.687,sign))
    peak=vec((u*.012*sign,17.442-.039*u,1.979+h*.006))
    delta=vec((0.,0.,.029*h))
    a=vec((.141*u*sign,16.233,1.907+h*.268))
    b=vec((.139*u*sign,16.621,1.914+h*.171))
    if v<=.315:
        return start.lerp(a,v/.315)
    if v<=.592:
        return a.lerp(b,(v-.315)/.277)
    f=(v-.592)/.408
    return b.lerp(peak,f)+delta*math.sin(PI*f)


def petal_point(u,t,h,sign,dist=0.):
    # Two swept straight edges meet at the point of the ferrule.
    x=.699+.483*u
    root_y=15.813
    rear=16.223+.337*(1.-abs(u))
    y=lerp(root_y,rear,t)
    rise=(y-root_y)*.719
    z=1.921+h*(.239+rise)
    return vec((x*sign,y,z))+vec((0.,-.376-.208*ease(.0,.281,t),.812*h))*dist


def cover_marks(s,z,sign,outline,key="seam",tone=None,n=0,stud=.0,depth=.0019,width=.004):
    # Inset lines on the skin with a ring of flush fittings where visible.
    if tone:
        skin_fill(s,tone,z,sign,outline,depth,n or 6)
    skin_edge(s,key,z,sign,outline,width,depth+.00087,True,.024)
    if stud:
        p=(sum(q[0] for q in outline)/len(outline),sum(q[1] for q in outline)/len(outline))
        line0=[(lerp(p[0],a,.907),lerp(p[1],b,.904)) for a,b in outline]
        worn_studs(s,z,sign,line0+line0[:1],stud,.0041,depth+.0014,"grey")


def worn_studs(s,zone,sign,points,delta=.038,rad=.0047,offset=.0038,tone="seam"):
    for a,b in zip(points,points[1:]):
        steps=max(1,round((skin_uv(zone,sign,b)-skin_uv(zone,sign,a)).length/delta))
        for f in line(.043,.957,steps):
            p=(lerp(a[0],b[0],f),lerp(a[1],b[1],f))
            n=skin_frame(zone,sign,p)
            q=skin_uv(zone,sign,p)+n*offset
            u,v,d=basis(n)
            outline=[q+(u*math.cos(t)+v*math.sin(t))*rad for t in line(0.,TAU,9)[:-1]]
            plate(s,tone,outline)


def crown_coord(y,x):
    a=fore_values(y)
    k,h=deck_edge(y,a[2])
    return y,(x-k)/(a[0]-k)


def shoulder_patch(s,sign,levels,start,end,offset,key):
    # Parametrise the patch in real x so the cut at the canopy sill does
    # not cause a kink. The two ends can have different sweep angles.
    rows=[]
    for t in line(0.,1.,levels):
        a,b=[(lerp(i[0],j[0],t),lerp(i[1],j[1],t)) for i,j in zip(start,end)]
        row=[]
        for u in line(0.,1.,16):
            p=crown_coord(lerp(a[0],b[0],u),lerp(a[1],b[1],u))
            row.append(skin_uv(0,sign,p)+offset*skin_frame(0,sign,p))
        rows.append(row)
    a,b=rows[0][0],rows[0][1]
    grid(s,key,rows,reverse=(b-a).cross(rows[1][0]-a).z<0)


def outline_crown(s,sign,points,width=.003,depth=.0029,key="seam",stud=False):
    coords=[]
    for a,b in zip(points,points[1:]+points[:1]):
        amount=max(4,math.ceil(math.hypot(a[0]-b[0],a[1]-b[1])/.024))
        for t in line(0.,1.,amount)[:-1]:
            coords.append(crown_coord(lerp(a[0],b[0],t),lerp(a[1],b[1],t)))
    skin_edge(s,key,0,sign,coords,width,depth,True,.021)
    if stud:
        for y,u in coords[::2]:
            p=(y,u)
            n=skin_frame(0,sign,p)
            c=skin_uv(0,sign,p)+n*(depth+.00041)
            a,b,d=basis(n)
            disc=[c+(a*math.cos(t)+b*math.sin(t))*.005 for t in line(0.,TAU,9)[:-1]]
            plate(s,"grey",disc)


def wing_face(s,key,coords,sign,h,depth=.003,steps=6):
    center=sum((vec((x,y,0.)) for x,y in coords),vec((0.,0.,0.)))/len(coords)
    edge=[]
    for a,b in zip(coords,coords[1:]+coords[:1]):
        n=max(1,math.ceil(math.hypot(a[0]-b[0],a[1]-b[1])/.028))
        for f in line(0.,1.,n)[:-1]:
            edge.append(vec((lerp(a[0],b[0],f),lerp(a[1],b[1],f),0.)))
    verts=[main_surface(center.x,center.y,h,sign,depth)]
    faces=[]
    n=len(edge)
    for i in range(1,steps+1):
        for j,p in enumerate(edge):
            q=center.lerp(p,i/steps)
            verts.append(main_surface(q.x,q.y,h,sign,depth))
            a=1+(i-1)*n+j
            b=1+(i-1)*n+(j+1)%n
            faces.append((0,a,b) if i==1 else (a-n,a,b,b-n))
    reverse=(edge[0]-center).cross(edge[1]-center).z*h*sign<0
    mesh(s,key,verts,faces,True,reverse)
    grid(s,key,[[v-vec(Z)*h*(depth+.0004) for v in verts[-n:]],verts[-n:]],True,reverse=reverse)


def wing_flush(s,key,x,y,sign,h,r=.0046,depth=.0035):
    corners=[(x+r*math.cos(a),y+r*math.sin(a)) for a in line(0.,TAU,9)[:-1]]
    cap=[main_surface(i,j,h,sign,depth) for i,j in corners]
    grid(s,key,[[v-vec(Z)*h*(depth+.0004) for v in cap],cap],True,reverse=sign*h<0)
    plate(s,key,cap,reverse=sign*h<0)


# Assembly: shell
def colours(root):
    # Metallic greys and cool leading-edge tape beneath honey-coloured glazing.
    material("dorsal", "92969b", .568, .407, paint=True)
    material("pewter", "838892", .514, .443)
    material("belly", "8a8d91", .426, .435)
    material("radome", "8a8f94", .342, .423)
    material("satin", "adb1b5", .284, .418)
    material("lip", "c1c4c3", .229, .405)
    material("outline", "afb4b8", .23, .469)
    material("service", "646e79", .245, .49)
    material("shadow", "4e5864", .26, .495)
    material("grey", "59616b", .27, .49)
    material("groove", "282e37", .2, .55)
    material("seal", "191f28", .15, .56)
    material("dark", "090e14", .08, .86)
    material("throat", "292f36", .25, .67)
    material("canopy", "b57b3e", .68, .119, .588, paint=True)
    material("hud", "3a9f7c", .454, .143, .657, .112)
    material("mirror", "2e4854", .68, .116)
    material("seat", "434845", .08, .74)
    material("belt", "646a5a", .081, .624)
    material("cloth", "343a3c", .092, .799)
    material("harness", "7d8584", .195, .522)
    material("ochre", "dbad43", .3, .47)
    material("ceramic", "c7cece", .26, .38)
    material("rubber", "1c2026", .043, .733)
    material("contact", "292b2f", .03, .61)
    material("piston", "cad2d2", .94, .165)
    material("alloy", "929b9f", .76, .36)
    material("fastener", "a0a4a5", .72, .34)
    material("steel", "676e77", .82, .314)
    material("gunmetal", "343942", .73, .35)
    material("tungsten", "5b6064", .63, .426)
    material("brushed", "8f897f", .85, .338)
    material("oxide", "56535a", .78, .365)
    material("heat", "969092", .71, .414)
    material("smoke", "bfaeab", .484, .468, paint=True)
    material("inside", "464349", .43, .596)
    material("guide", "b7b78d", .32, .396, glow=.088)
    material("beam", "eaf6fb", .41, .19, glow=.5)
    material("ruby", "ed3740", .28, .156, glow=2.35)
    material("jade", "27ca83", .32, .189, glow=2.34)
    material("scarlet", "9d392c", .26, .508)
    material("screen", "20313b", .46, .153)
    material("mask", "a4a9ae", .4, .394)
    material("medium", "727780", .424, .465)
    material("darkcoat", "626972", .486, .454)
    material("chalk", "c0beb9", .118, .504)
    material("seam", "747881", .26, .468)
    material("edge", "8d9296", .301, .427)
    material("inox", "bbb8b0", .735, .404)
    material("lining", "a28e84", .468, .643)
    material("ash", "605d5e", .649, .431)
    material("annealed", "918278", .63, .47, paint=True)
    material("bay", "bab5ac", .123, .435)
    material("clay", "817061", .539, .481)
    material("cover", "eeeae1", .163, .451)
    material("coaming", "292d34", .106, .582)
    material("carbon", "1a1e21", .232, .657)
    material("fabric", "65705d", .069, .763)
    material("cylinder", "56b22f", .261, .394)
    material("safety", "f4c855", .35, .37)
    material("tape", "7e91c2", .327, .418)
    material("black", "101317", .085, .852)


def dome_line(zone,u):
    # Small joggles follow the panel seam along the two ogive halves.
    if zone==0:
        q=.064*max(0.,1.-abs(u-.22)*14.)
        q+=.044*max(0.,1.-abs(u-.354)*19.)
        return 1.421-.156*u-.039*math.sin(8*PI*u)+q
    if zone==1:
        return 1.265-.157*u+.045*max(0.,1.-abs(u-.409)*16.)
    return 1.108+.017*u


def fore_stations(zone):
    if zone==0:
        # Coincident rings at the open cockpit boundary.
        front=[2.264+.451*v*v for v in line(0.,1.,30)]
        rear=[5.663-.427*v*v for v in line(1.,0.,30)]
        return (line(1.751,2.264,17)[:-1]+front[:-1]+line(2.715,5.236,92)[:-1]
                +rear[:-1]+intervals((5.663,6.1,6.917,7.727,8.544),.034))
    return intervals((1.751,2.264,3.537,4.348,4.681,5.613,6.519,6.917,7.727,8.544),.041)


def fuselage(root):
    fore=batch(root,"forebody")
    visor=batch(root,"nose_cap")
    jointline=batch(root,"nose_joint")
    tip=[]
    for sign in (-1,1):
        sides=[]
        for zone,count in enumerate((47,33,14)):
            nodes=line(0.,1.,count)
            if zone==0:
                nodes=intervals((0.,.149,.22,.291,.306,.354,.406,1.),.022)
            if zone==1:
                nodes=intervals((0.,.343,.409,.47,1.),.03)
            if zone==2:
                nodes=[1.-(1.-v)**1.58 for v in nodes]
            cap=[]
            band=[]
            for u in nodes:
                y=dome_line(zone,u)
                cap.append([fore_uv(zone,y*t**1.27,u,sign) for t in line(0.,1.,40)])
                band.append([fore_uv(zone,y+t,u,sign) for t in (0.,.005,.018)])
            sides.extend(section[0] for section in cap[:-1])
            grid(visor,"radome",list(zip(*cap)),reverse=sign<0)
            n=len(nodes)-1
            grid(jointline,["seam"]*n+["edge"]*n,list(zip(*band)),reverse=sign<0)
            rows=[]
            for t in line(0.,1.,17)[:-1]:
                rows.append([fore_uv(zone,lerp(dome_line(zone,u)+.018,1.751,t),u,sign) for u in nodes])
            for y in fore_stations(zone):
                if zone==2 and 4.681<y<6.519:
                    continue
                if zone==1 and y>6.917:
                    break
                g=fore_values(y)
                profile=brow_profile(y,g) if zone==0 else None
                pts=[fore_skin(y,g,profile,zone,u,sign) for u in nodes]
                if zone==2 and y==6.519:
                    grid(fore,"dorsal",rows,reverse=sign<0)
                    rows=[]
                rows.append(pts)
            grid(fore,"dorsal",rows,reverse=sign<0)
        if sign<0:
            tip.extend(sides)
            tip.append(cap[-1][0])
        else:
            tip.extend(reversed(sides[1:]))
    hub=len(tip)
    mesh(visor,"radome",tip+[(0.,0.,1.739)],[(hub,i,(i+1)%hub) for i in range(hub)],False)
    flush(visor)
    flush(jointline)
    camouflage(fore)


def aperture_point(j,u,sign):
    # Compound corner radii on the offset opening, following the inlet
    # ramp rather than using a rectangular opening on a vertical plane.
    corners=((.954,4.979,2.028),(1.658,5.571,1.921),
             (1.117,6.013,1.133),(.477,5.482,1.185))
    a,b,c,d=[vec(corners[(j+i)%4]) for i in (-1,0,1,2)]
    r=.092 if j!=1 else .101
    q=.101 if j==0 else .092
    if u<r:
        f=(u/r+1.)*.5
        p=b+(a-b)*(r*(1.-f)**2)+(c-b)*(r*f*f)
    elif u>1.-q:
        f=(1.-u)/q
        v=(1.+f)*.5
        p=c+(b-c)*(q*v*v)+(d-c)*(q*(1.-v)**2)
    else:
        p=b.lerp(c,u)
    return vec((p.x*sign,p.y,p.z))


def inlet_cover(root,sign):
    shell=batch(root,"intake_fairing")
    rim=batch(root,"intake_lip")
    shade=batch(root,"intake_liner")
    contour=[]
    aperture=[]
    for j in range(4):
        nodes=intervals((0.,.101,.895,1.),.016)
        limit=6.917 if j==3 else 8.544
        rows=[]
        for t in line(0.,1.,75 if j!=3 else 36):
            row=[]
            for u in nodes:
                y=lerp(scoop_edge(u,j),limit,t)
                row.append(scoop_uv(j,y,u,sign))
            rows.append(row)
        grid(shell,"dorsal",rows,reverse=sign<0)
        contour.extend(vec(p) for p in rows[0][:-1])
        aperture.extend(aperture_point(j,u,sign) for u in nodes[:-1])
        if j==3:
            # Continue the black splitter behind the rim.
            inside=[fore_uv(1,6.917,1.-u,sign) for u in nodes]
            grid(shade,"groove",[rows[-1][1:-1],inside[1:-1]],reverse=sign<0)
            plate(shade,"groove",[rows[-1][0],rows[-1][1],inside[1]],sign<0)
            plate(shade,"groove",[rows[-1][-2],rows[-1][-1],inside[-2]],sign<0)
    n=len(aperture)
    rows=[]
    for f,d in ((0.,0.),(.033,-.001),(.081,-.004),(.747,-.008),
                (.923,-.006),(.976,-.002),(1.,.008)):
        row=[]
        for a,b in zip(contour,aperture):
            row.append(a.lerp(b,f)+vec((0.,d,0.)))
        rows.append(row)
    grid(rim,[k for k in ("edge","mask","satin","satin","mask","seam") for i in range(n)],
         rows,True,False,sign>0)
    track=[rows[-1]]
    for u in (.016,.034,.067,.138,.31,.53,.79,1.):
        row=[]
        for p in aperture:
            x=lerp(p.x,sign*.949,u*.319)
            z=lerp(p.z,1.694,u*.333)
            y=lerp(p.y+.008,6.911,u)
            row.append((x,y,z))
        track.append(row)
    grid(shade,[k for k in ("darkcoat","service","shadow","throat","groove","seal","black","dark")
                for i in range(n)],track,True,False,sign>0)
    center=vec((.951*sign,6.917,1.704))
    mesh(shade,"dark",list(track[-1])+[center],[(i,(i+1)%n,n) for i in range(n)],
         True,sign>0)
    camouflage(shell)
    flush(rim)
    flush(shade)


def inlets(root):
    for sign in (-1,1):
        inlet_cover(root,sign)


def amber_glass(pivot):
    glass=batch(pivot,"canopy_glazing")
    rgba=[]
    rows=[]
    for t in line(.2,.8,122):
        row=[]
        for u in line(-.8,.8,92):
            p=canopy_point(t,u)
            row.append(p)
            # The most pronounced gold is on the flanks. The cooler crown
            # is still translucent so silhouettes remain visible on orbit.
            copper=ease(.139,.681,abs(u))*ease(.205,.464,t)*ease(.82,.596,t)
            rim=ease(.304,.202,t)+ease(.711,.803,t)
            tone=1.-.248*rim+.071*math.cos(6.4*t)
            rgba.extend((lerp(.091,.477,copper)*tone,lerp(.174,.302,copper)*tone,
                         lerp(.211,.107,copper)*tone,1.))
        rows.append(row)
    grid(glass,"canopy",rows)
    flush(glass,rgba)


def canopy_frame(pivot):
    frame=batch(pivot,"canopy_frame")
    seal=batch(pivot,"canopy_seals")
    inner=batch(pivot,"canopy_inner")
    for lo,hi,lower,upper,nt,nu in ((0.,.2,-1.,1.,24,97),(.8,1.,-1.,1.,16,97),
                                    (.2,.8,-1.,-.8,108,13),(.2,.8,.8,1.,108,13)):
        for part,d,key,reverse in ((frame,0.,"mask",False),(inner,-.028,"coaming",True)):
            rows=[[canopy_layer(t,u,d) for u in line(lower,upper,nu)] for t in line(lo,hi,nt)]
            grid(part,key,rows,reverse=reverse)
    for sign in (-1,1):
        path=frame_path(sign)
        outer=[canopy_point(t,u) for t,u in path]
        panels=[canopy_layer(t,u,-.028) for t,u in path]
        grid(inner,"coaming",[outer,panels],reverse=sign>0)
        trim=[canopy_layer(t,u,-.021)-vec(Y)*(.013*ease(.82,1.,t)) for t,u in path]
        conduit(seal,"carbon",trim,.0069,8)
        a=[(.2,sign*u) for u in line(0.,.8,37)[:-1]]
        a.extend((t,.8*sign) for t in line(.2,.8,91)[:-1])
        a.extend((.8,sign*u) for u in line(.8,0.,37))
        outer=[canopy_point(t,u) for t,u in a]
        panels=[canopy_layer(t,u,-.028) for t,u in a]
        grid(inner,"groove",[outer,panels],reverse=sign<0)
        conduit(seal,"seal",outer,.0056,10)
        conduit(seal,"carbon",panels,.0046,8)
        path=[(t,.968*sign) for t in line(.05,.958,91)]
        conduit(seal,"medium",[canopy_layer(t,u,.00031) for t,u in path],.0029,6)
        for t in (.326,.579,.644):
            path=[(t+.036*f,.8*sign+.192*sign*f) for f in line(0.,1.,11)]
            conduit(seal,"groove",[canopy_layer(a,b,0.) for a,b in path],.0047,8)
        # Identification plate with two lines of very small tick marks.
        badge=[]
        for t in line(.364,.466,25):
            badge.append([canopy_layer(t,u*sign,.0021) for u in line(.941,.993,5)])
        grid(seal,"ceramic",badge,reverse=sign<0)
        for j in range(18):
            t=.369+j*.0052
            for k in (0,1):
                v=.95+.02*k
                line0=[]
                for a in (t,t+.0023+.0005*((k+j)%4)):
                    line0.append([canopy_layer(a,b*sign,.0029) for b in (v,v+.007)])
                grid(seal,"medium",line0,reverse=sign<0)
        for t in line(.085,.907,31):
            p=canopy_layer(t,.94*sign,-.028)
            n=-canopy_normal(t,.94*sign)
            rod(inner,"fastener",p-n*.003,p+n*.002,.0048,9)
        for t in (.115,.22,.41,.654,.831):
            p=canopy_layer(t,.991*sign,-.023)
            n=canopy_normal(t,.991*sign)
            block(inner,"gunmetal",p-n*.006,(.025,.102,.026),.004,n,n.cross(vec(Y)))
            for k in (-1,1):
                q=p-n*.021+vec((0,k*.03,0))
                bright_bolt(inner,q,-n,.006)
    conduit(seal,"shadow",[canopy_layer(t,0.,0.) for t in line(0.,.2,13)],.00348,8)
    for sign in (-1,1):
        p=vec((.251*sign,5.157,2.742))
        end=canopy_layer(.847,.39*sign,-.036)
        cast_link(inner,"gunmetal",p,end,X,.044,.019,.004)
        bright_bolt(inner,p+vec(X)*(.013*sign),(sign,0,0),.016)
        q=vec((sign*.079,2.454,2.389))
        rod(inner,"ceramic",q-vec(X)*.079,q+vec(X)*.079,.028,31,.003)
        for a in (-.043,.047):
            c=q+vec(X)*a
            rod(inner,"tape",c-vec(X)*.005,c+vec(X)*.005,.0285,27)
        for a in (-1,1):
            p=q+vec(X)*(.073*a)
            end=canopy_layer(.148,p.x*2.88,-.016)
            cast_link(inner,"alloy",p,end,X,.018,.016,.001)
    flush(frame)
    flush(seal)
    flush(inner)


def glazing(root):
    pivot=joint(root,"canopy_hinge",(0.,5.321,2.783),"canopy",X,-22.44,(0.,-.116,.17))
    amber_glass(pivot)
    canopy_frame(pivot)


def shell(root):
    colours(root)
    fuselage(root)
    inlets(root)
    glazing(root)


# Assembly: flight_deck
def cockpit_bowl(s):
    # Lined to the actual cut in the forebody. The dark cavity continues
    # around the front combing and behind the seat.
    foot=[]
    for sign in (-1,1):
        corner=[]
        for t,u in frame_path(sign):
            a,v=canopy_station(t,u)
            corner.append(vec(canopy_form(a,v)))
        deflections=((1.,1.,0.),(.996,1.001,-.023),(.976,1.002,-.042),(.916,.962,-.066),
                     (.897,.939,-.081),(.876,.884,-.306),(.843,.826,-.581))
        rows=[]
        for sx,sy,dz in deflections:
            rows.append([(p.x*sx,4.+(p.y-4.)*sy,p.z+dz) for p in corner])
        rows.append([(p.x*.797,4.+(p.y-4.)*.786,1.735) for p in corner])
        n=len(corner)-1
        grid(s,[key for key in ("seal","carbon","coaming","gunmetal","carbon","coaming","carbon")
                for i in range(n)],rows,reverse=sign<0)
        foot.extend(rows[-1][:-1] if sign>0 else list(reversed(rows[-1]))[:-1])
        rail=[vec((p.x*.938,4.+(p.y-4.)*.963,p.z-.058)) for p in corner]
        conduit(s,"seal",rail,.0071,9)
        for i in range(47,117,3):
            p=rail[i]
            rod(s,"steel",p-vec(Z)*.017,p+vec(Z)*.003,.0055,10)
        for t in (.106,.354,.553,.748,.911):
            x,y,z=canopy_form(t,sign)
            p=(x*.92,y,z-.06)
            block(s,"steel",p,(.022,.063,.009),.002,(0,-.134,1))
            block(s,"black",vec(p)+vec(Z)*.004,(.017,.041,.005),.001,(0,-.134,1))
    middle=vec((0.,4.,1.735))
    mesh(s,"black",foot+[middle],[(i,(i+1)%len(foot),len(foot)) for i in range(len(foot))],False)


def console_furniture(s,sign):
    # Non-operating black equipment faces, knobs and armrests.
    x=sign*.334
    shelf=vec((x,4.034,2.121))
    block(s,"carbon",(x,4.034,1.921),(.139,1.013,.386),.022)
    block(s,"coaming",shelf,(.149,1.059,.043),.009)
    for i in range(6):
        y=3.596+i*.159
        block(s,"black",(x,y,2.142),(.124,.141,.006),.002,steps=2)
        for k in (-1,1):
            for m in (-1,1):
                p=(x+k*.047,y+m*.056,2.146)
                rod(s,"steel",p,vec(p)+vec(Z)*.002,.0037,8)
        if i in (0,1,3,5):
            for k in range(3):
                for j in range(2):
                    p=vec((x+(k-1)*.028,y+(j-.5)*.046,2.147))
                    key="mask" if (i+j+k)%4==0 else "gunmetal"
                    rod(s,key,p,p+vec(Z)*.011,.0082,10,.001)
                    if (i+k)%2==0:
                        rod(s,"alloy",p,p+vec((.0,.004*sign,.021)),.0026,8)
        else:
            for k in range(2):
                p=vec((x+(k-.5)*.046,y,2.15))
                rod(s,"gunmetal",p,p+vec(Z)*.019,.017,20,.002)
                block(s,"medium",p+vec(Z)*.019,(.003,.018,.002),0.)
    block(s,"rubber",(x,4.211,2.196),(.117,.316,.076),.031)
    if sign<0:
        # Outboard hand support with a corrugated leather gaiter.
        p=vec((x,3.881,2.164))
        for j in range(6):
            rod(s,"rubber",p+vec(Z)*(.014*j),p+vec(Z)*(.014*j+.015),.046-.0029*j,24,.003)
        conduit(s,"carbon",curved((p,p+vec((.01,0,.173)),p+vec((.012,.012,.159)),
                                    p+vec((.018,.021,.206))),19),.026,15)
        block(s,"coaming",p+vec((.018,.025,.207)),(.072,.058,.073),.022)
        rod(s,"scarlet",p+vec((.01,.032,.227)),p+vec((.01,.035,.248)),.011,14)
    else:
        for j in (-1,1):
            p=vec((x+j*.027,3.953,2.164))
            block(s,"gunmetal",p,(.046,.163,.053),.009)
            cast_link(s,"carbon",p,p+vec((0,-.056,.091)),X,.039,.034,.006)
            block(s,"rubber",p+vec((0,-.068,.119)),(.051,.087,.045),.019)


def recesses(s):
    block(s,"carbon",(0.,5.022,2.166),(.604,.188,.743),.022)
    block(s,"seal",(0.,5.169,2.574),(.542,.383,.096),.029,(0,.19,1))
    for i in range(11):
        y=5.036+i*.026
        block(s,"gunmetal",(0.,y,2.648-.19*(y-5.036)),(.401,.013,.012),.003,(0,.19,1))
    for sign in (-1,1):
        for i in range(4):
            x=sign*(.267+i*.017)
            hose(s,"coaming",((x,4.612,2.447),(x+sign*.043,4.721,2.73),
                 (x,5.036,2.797),(x*.84,5.238,2.559)),.0077)
        center=vec((sign*.242,5.292,2.689))
        rod(s,"gunmetal",center-vec(X)*.042,center+vec(X)*.042,.067,25,.004)
        for v in (-1,1):
            p=center+vec(X)*(.037*v)
            cast_link(s,"steel",p,p+vec((0,-.091,-.124)),X,.051,.023)
            bright_bolt(s,p+vec(X)*(.0115*v),(v,0,0),.014)
        p=vec((.218*sign,5.182,2.72))
        q=vec((.218*sign,5.001,2.978))
        cast_link(s,"carbon",p,q,X,.043,.021,.005)
        rod(s,"alloy",p-vec(X)*.018,p+vec(X)*.018,.029,24,.003)
        bright_bolt(s,q+vec(X)*(.012*sign),(sign,0,0),.014)
        # Folding lugs are fixed deliberately inside the rear deck.
        rod(s,"alloy",center,center+vec((0,-.126,-.167)),.018,18)
        console_furniture(s,sign)


def cockpit(root):
    s=batch(root,"cockpit")
    cockpit_bowl(s)
    recesses(s)
    flush(s)


def inactive_display(s,x,z,w,h):
    axis=vec((0.,1.,.285)).normalized()
    upright=vec((1.,0.,0.)).cross(axis)
    center=vec((x,3.634-(z-2.286)*.285,z))
    block(s,"coaming",center,(w+.032,h+.034,.042),.008,axis)
    block(s,"rubber",center+axis*.021,(w+.011,h+.013,.013),.006,axis)
    block(s,"screen",center+axis*.027,(w,h,.006),.002,axis)
    for i in range(5):
        for side in (-1,1):
            p=center+axis*.024+vec(X)*(w*(i-2)*.189)+upright*(side*(h*.5+.011))
            block(s,"medium",p,(.012,.006,.005),.0007,axis,steps=1)
            p=center+axis*.024+upright*(h*(i-2)*.185)+vec(X)*(side*(w*.5+.012))
            block(s,"gunmetal",p,(.008,.011,.005),.001,axis,steps=1)


def top_coaming(s):
    rows=[]
    for y in line(2.793,3.623,33):
        r=(y-2.793)/.83
        w=.143+.051*ease(.0,1.,r)
        z=2.629+.156*ease(.0,1.,r)
        row=[]
        for u in line(-1.,1.,21):
            row.append((u*w,y-.095*r**4,z-.047*u*u))
        rows.append(row)
    grid(s,"coaming",rows)
    for sign in (-1,1):
        rail=[row[-1 if sign>0 else 0] for row in rows]
        conduit(s,"rubber",rail,.008,10)
        points=[[(x,y,z),(x*.961,y,2.412)] for x,y,z in rail]
        grid(s,"carbon",points,reverse=sign<0)
        p=vec((.125*sign,3.432,2.75))
        q=p+vec((.011*sign,-.014,.202))
        c=q+vec((-.027*sign,.031,.035))
        cast_link(s,"rubber",p,q,Y,.027,.052,.004)
        cast_link(s,"carbon",q,c,Y,.044,.038,.004)
        bright_bolt(s,q+vec(Y)*.019,Y,.009)
        x=.149*sign
        cheek=[(x,y,z) for y,z in ((3.289,2.689),(3.348,2.827),(3.395,2.921),
               (3.386,2.966),(3.417,2.99),(3.456,2.981),(3.447,2.895),
               (3.497,2.846),(3.552,2.811),(3.489,2.657))]
        panel(s,"rubber",cheek,(sign,0.,0.),.027,.0026)
        raked=[(x+.0024*sign,y,z) for y,z in ((3.316,2.719),(3.364,2.85),
               (3.433,2.861),(3.518,2.796),(3.498,2.70))]
        panel(s,"coaming",raked,(sign,0.,0.),.007,.0018)
        for y,z in ((3.381,2.82),(3.422,2.834),(3.421,2.948),(3.497,2.782)):
            p=vec((x+.0037*sign,y,z))
            rod(s,"gunmetal",p-vec(X)*.005*sign,p,.0071,12,.001)
        for j in range(8):
            p=vec(rows[6+j*3][10+sign*8])
            rod(s,"gunmetal",p-vec(Z)*.004,p+vec(Z)*.002,.0066,10,.001)
    for end in (0,-1):
        line0=rows[end]
        inner=[(x*.961,y,2.412) for x,y,z in line0]
        grid(s,"carbon",[line0,inner],reverse=end==0)
    block(s,"coaming",(0.,3.545,2.286),(.632,.667,.129),.028,(0,1,.285))
    block(s,"carbon",(0.,3.427,2.235),(.612,.673,.186),.04,(0,1,.285))
    block(s,"groove",(0.,3.285,2.746),(.173,.247,.04),.018,(0,-.23,1))
    block(s,"mirror",(0.,3.285,2.769),(.14,.197,.009),.004,(0,-.23,1))
    for sign in (-1,1):
        for j in range(9):
            y=2.873+j*.032
            block(s,"gunmetal",(sign*.043,y,2.63+.156*ease(2.793,3.612,y)),(.068,.014,.014),
                  .003,(0,-.16,1),steps=2)
    # Decorative clear combiner above an unpowered instrument hood.
    panel(s,"hud",((-.117,3.451,2.781),(.117,3.451,2.781),(.117,3.419,2.93),
               (.097,3.412,2.968),(-.097,3.412,2.968),(-.117,3.419,2.93)),
          (0.,1.,.226),.009,.002)
    inactive_display(s,0.,2.282,.241,.219)
    inactive_display(s,0.,2.511,.134,.129)
    for sign in (-1,1):
        inactive_display(s,sign*.226,2.31,.134,.133)
        inactive_display(s,sign*.226,2.486,.134,.103)
        p=vec((sign*.277,3.708,2.182))
        rod(s,"gunmetal",p-vec(Y)*.084,p,.034,25,.002)
        rod(s,"coaming",p,p+vec(Y)*.016,.023,16,.002)
        for i in range(3):
            block(s,("oxide" if i else "ochre"),(sign*(.159+i*.027),3.657,2.168),
                  (.018,.014,.016),.002,steps=2)


def dashboard(root):
    s=batch(root,"instrument_hood")
    top_coaming(s)
    flush(s)


def padded_harness(deck, side, points, width, lap=False):
    ribbon = [vec((side*x,y,z)) for x,y,z in curved(points,20)]
    outward = vec(Z) if lap else -vec(Y)
    across = vec(Y) if lap else vec(X)*side
    for shift,span,key in ((0.,width,"belt"),(-.435*width,.004,"harness"),(.435*width,.004,"harness")):
        rows=[]
        for p in ribbon:
            q = p + outward*(.002 if shift else 0.)
            rows.append([q+across*(shift+u) for u in (-span/2,span/2)])
        reverse=side<0 if lap else side>0
        grid(deck,key,rows,reverse=reverse)
        if shift==0.:
            underside=[[q-outward*.004 for q in row]for row in rows]
            grid(deck,key,underside,reverse=not reverse)
            for i in (0,-1):
                grid(deck,"cloth",[rows[i],underside[i]],reverse=(i==0)!=reverse)
    for edge in (-.5,.5):
        conduit(deck,"cloth",[p+across*(edge*width) for p in ribbon],.003,7)


def head_box(s):
    # Reshaped head box with a recessed cushion, lifting horns and silver
    # rub plates. Curvature tightens towards the top edge.
    rows=[]
    for z,w,d,b in ((2.612,.159,.098,.022),(2.653,.189,.102,.019),
                    (2.721,.187,.117,.012),(2.953,.177,.117,.015),
                    (2.985,.163,.117,.017),(3.031,.13,.075,.018),
                    (3.037,.117,.071,.009)):
        y=4.658+(z-2.612)*.282
        row=[]
        for j,(i,k) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for a in line(PI*.5*j,PI*.5*(j+1),5):
                row.append((i*(w-b)+b*math.cos(a),y+k*(d-b)+b*math.sin(a),z))
        rows.append(row)
    grid(s,"coaming",rows,True,True)
    up=(0,.264,.965)
    block(s,"carbon",(0.,4.592,2.846),(.287,.092,.263),.036,up)
    block(s,"cloth",(0.,4.551,2.842),(.249,.063,.246),.029,up)
    for sign in (-1,1):
        x=sign*.183
        plate_path=[(x,y,z) for y,z in ((4.57,2.661),(4.746,2.674),(4.844,2.944),
                   (4.802,2.981),(4.683,2.974),(4.614,2.86))]
        panel(s,"seal",plate_path,(sign,0,0),.022,.006)
        for y,z in ((4.638,2.729),(4.726,2.764),(4.696,2.896),(4.779,2.917)):
            bright_bolt(s,(x,y,z),(sign,0,0),.009,"alloy","seal")
        p=(sign*.149,4.703,2.979)
        q=(sign*.166,4.732,3.017)
        cast_link(s,"carbon",p,q,X,.041,.04,.002)
        block(s,"alloy",(sign*.159,4.709,3.016),(.057,.043,.015),.004,up)
        # Dull aluminium data labels and two clamps on the side rails.
        c=vec((sign*.19,4.657,2.827))
        block(s,"chalk",c,(.024,.113,.051),.003,up)
        for i in range(4):
            y=4.654+.003*math.sin(i*1.17)
            d=(.0196-.0099*i)
            p=(sign*.2021,y+.26*d,2.827+.966*d)
            block(s,"gunmetal",p,(.001,.068+.005*i,.0026),.00041,up,X,1)
        block(s,"chalk",(sign*.194,4.638,2.747),(.019,.076,.027),.002,up)
        block(s,"gunmetal",(sign*.204,4.639,2.749),(.001,.052,.003),.00041,up,X,1)
        p=vec((sign*.213,4.781,2.674))
        cast_link(s,"alloy",p,(sign*.221,4.722,2.824),X,.036,.032,.004)
        for i in (-1.,1.):
            u=vec((sign*.234,4.758+.011*i,2.724))
            bright_bolt(s,u,(sign,0,0),.005,"alloy","coaming")
        for j in range(3):
            y=4.637+.005*j
            q=(sign*.2,y,2.706-.004*j)
            hose(s,"seal",(q,(sign*.269,y+.014,2.732),(sign*.28,y-.039,2.686),
                 (sign*.25,4.454+.014*j,2.367)),.005)
    # Small airshow placard on the forward edge.
    block(s,"chalk",(0.,4.69,3.003),(.139,.015,.027),.003,up)
    for i,w in enumerate((.098,.073)):
        block(s,"shadow",(0.,4.68,3.001+.008*i),(w,.008,.003),0.,up)


def cushion_frame(s):
    tilt=(0,.239,.971)
    block(s,"gunmetal",(0.,4.222,1.828),(.454,.551,.155),.026)
    block(s,"seal",(0.,4.192,1.899),(.429,.501,.067),.021)
    for j in range(6):
        y=3.996+.076*j
        block(s,"seat",(0.,y,1.926),(.414,.091,.058),.028)
        if j<5:
            conduit(s,"seal",[(-.184,y+.037,1.947),(.184,y+.037,1.947)],.0016,7)
    block(s,"rubber",(0.,4.52,2.301),(.438,.197,.814),.039,tilt)
    for i in range(8):
        z=2.004+i*.089
        y=4.327+(z-2.004)*.247
        block(s,"fabric",(0.,y,z),(.361,.131,.095),.041,tilt)
    for sign in (-1,1):
        x=.235*sign
        plate_path=[(x,y,z) for y,z in ((4.029,1.795),(4.594,1.798),(4.987,2.762),
                    (4.815,2.816),(4.623,2.662),(4.483,2.539),(4.321,2.118),(4.044,2.014))]
        panel(s,"gunmetal",plate_path,(sign,0,0),.031,.008)
        x=.201*sign
        for i in range(4):
            z=2.134+.17*i
            p=(.236*sign,4.49+.079*i,z)
            bright_bolt(s,p,(sign,0,0),.012)
        rod(s,"gunmetal",(x,4.643,1.906),(x,4.977,2.748),.034,22,.003)
        rod(s,"steel",(x,4.944,2.647),(x,5.004,2.81),.022,20,.004)
        rod(s,"carbon",(x,4.744,2.656),(x,4.847,2.942),.024,20,.004)
        block(s,"seal",(sign*.208,4.521,2.631),(.044,.169,.063),.017,tilt)
        block(s,"cloth",(sign*.187,4.378,2.236),(.048,.102,.476),.023,tilt)
        conduit(s,"coaming",curved(((sign*.182,4.08,1.956),(sign*.232,4.278,1.96),
                (sign*.176,4.21,2.326),(sign*.187,4.463,2.488)),28),.013,10)
    # The green cylinder visible behind the restraint at open-canopy views.
    p=vec((-.232,4.843,2.803))
    axis=vec((0.,-.46,.888)).normalized()
    revolve(s,"cylinder",p,axis,[(-.149,.021),(-.138,.038),(-.115,.047),
           (.096,.047),(.123,.04),(.135,.029),(.14,.021)],36)
    for h in (-.091,.063):
        rod(s,"rubber",p+axis*h,p+axis*(h+.022),.05,30,.003)
        rod(s,"seal",p+axis*(h+.003),p+axis*(h+.018),.051,28,.001)
        b=p+axis*(h+.01)-vec(X)*.049
        block(s,"alloy",b,(.005,.021,.013),.0015,axis)
        bright_bolt(s,b-vec(X)*.002,-vec(X),.004,"steel","seal")
    rod(s,"alloy",p+axis*.138,p+axis*.166,.018,22,.002)
    rod(s,"steel",p+axis*.166,p+axis*.176,.015,24,.002)
    hose(s,"seal",(p+axis*.167,(-.271,4.765,3.038),(-.277,4.938,2.929),
                   (-.254,4.911,2.67)),.008)
    back=vec((-.278,4.905,2.925))
    conduit(s,"steel",curved((back,(-.299,4.989,2.822),
            (-.284,4.664,2.813),(-.247,4.687,2.604)),27),.006,10)
    for t in (.061,.12,.493,.762,.874):
        a=vec(bez(back,(-.299,4.989,2.822),(-.284,4.664,2.813),(-.247,4.687,2.604),t))
        b=vec(bez(back,(-.299,4.989,2.822),(-.284,4.664,2.813),(-.247,4.687,2.604),t+.061))
        rod(s,"alloy",a,b,.009,17,.001)
    # Thin cheek panels, fastener strip and triangular bracket at the back.
    for side in (-1,1):
        edges=((5.192,2.711),(5.158,2.826),(4.979,2.789),(4.912,2.748),(4.926,2.672))
        pts=[(side*.194,y,z) for y,z in edges]
        panel(s,"coaming",pts,(side,0.,0.),.034,.004)
        path=[(side*.196,5.159,2.814),(side*.196,4.994,2.78)]
        conduit(s,"seal",path,.008,11)
        for t in line(.036,.958,9):
            a=vec(path[0]).lerp(vec(path[1]),t)
            rod(s,"alloy",a-vec(X)*side*.003,a+vec(X)*side*.009,.0028,12)
        cast_link(s,"carbon",(side*.151,4.981,2.696),(side*.145,4.778,2.936),X,.058,.051,.005)
        a=vec((side*.148,4.938,2.772))
        b=vec((side*.16,4.802,2.938))
        rod(s,"steel",a,b,.012,14,.001)
        for t in line(0.,1.,24):
            u=a.lerp(b,t)
            rod(s,"carbon",u,u+(b-a).normalized()*.0043,.014,14,.001)
    for j in (-1,1):
        q=p+axis*(.069*j)
        r=q+vec((.061,.032,.011))
        cast_link(s,"gunmetal",q,r,Y,.031,.024,.005)
        rod(s,"steel",q+vec(Y)*.016,r+vec(Y)*.016,.007,14,.001)


def woven_belts(s):
    for side in (-1,1):
        chain=((.094,4.48,2.702),(.163,4.289,2.599),(.137,4.298,2.21),(.036,4.129,2.001))
        padded_harness(s,side,chain,.062)
        padded_harness(s,side,((.188,4.178,1.951),(.141,4.115,2.029),
                               (.096,4.12,2.018),(.034,4.132,2.)),.071,True)
        for t in (.293,.516):
            x,y,z=bez(*chain,t)
            p=vec((side*x,y,z))
            block(s,"alloy",p,(.083,.018,.046),.005,(0,.235,.972))
            block(s,"carbon",p-vec(Y)*.012,(.064,.008,.03),.003,(0,.235,.972))
            block(s,"harness",p-vec(Y)*.017,(.057,.012,.018),.001,(0,.235,.972))
        rod(s,"steel",(side*.179,4.436,2.636),(side*.068,4.436,2.636),.016,18,.002)
    p=vec((0.,4.13,2.003))
    rod(s,"alloy",p-vec(Y)*.038,p+vec(Y)*.012,.048,32,.004)
    rod(s,"coaming",p-vec(Y)*.042,p-vec(Y)*.031,.037,29,.003)
    block(s,"ochre",p-vec(Y)*.047,(.034,.009,.014),.002)
    for j in range(18):
        arc=line(PI*j/18,PI*(j+1)/18,5)
        conduit(s,"safety" if j%2==0 else "carbon",
                [(.075*math.cos(a),3.954,1.907+.078*math.sin(a)) for a in arc],
                .011,9,False)


def seating(root):
    seat=batch(root,"seat")
    cushions=batch(root,"restraints")
    head_box(seat)
    seat["pts"]=[(x,y-.119,z) for x,y,z in seat["pts"]]
    cushion_frame(seat)
    woven_belts(cushions)
    flush(seat)
    flush(cushions)


def flight_deck(root):
    cockpit(root)
    dashboard(root)
    seating(root)


# Assembly: flying_surfaces
def side_panel(s,sign,j,lower,nodes):
    stations=line(0.,1.,nodes)
    rows=[]
    for q in line(0.,1.,55):
        row=[]
        for u in stations:
            f=well_station(j,u,lower)
            y=lerp(8.544,f,q) if lower else lerp(f,15.754,q)
            row.append(spine_uv(j,y,u,sign))
        rows.append(row)
    grid(s,"dorsal",rows,reverse=sign<0)


def shoulders(root):
    shell=batch(root,"blended_body")
    for sign in (-1,1):
        for j,n in ((0,24),(1,21),(2,32),(5,20)):
            rows=[]
            for y in intervals((8.544,9.07,9.911,10.838,12.588,13.889,14.66,15.754),.046):
                g=rear_values(y)
                rows.append([spine_point(y,g,j,u,sign) for u in line(0.,1.,n)])
            grid(shell,"dorsal",rows,reverse=sign<0)
        for j,n in ((3,36),(4,24)):
            side_panel(shell,sign,j,True,n)
            side_panel(shell,sign,j,False,n)
    camouflage(shell)


def close_wing_end(s,key,top,bottom,sign,tip):
    # Both polylines run from the front edge towards the back edge.
    grid(s,key,[top,bottom],reverse=(sign>0)==tip,smooth=False)


def main_strip(s,sign,section,xs,count):
    rows=[]
    for x in xs:
        lead,trail,slat,hinge=main_edges(x)
        if section==0:
            a=lead
            b=slat-.003
        elif section==1:
            a=slat+.003
            b=hinge-.014
        elif section==2:
            a=hinge+.036
            b=trail
        else:
            a=slat+.003
            b=trail
        top=[]
        bottom=[]
        for t in line(0.,1.,count):
            # Packed edge loops keep the leading radius and returns smooth.
            u=.5-.5*math.cos(PI*t)
            y=lerp(a,b,u)
            h=main_thickness(x,y)
            z=midplane(x,y)
            for side in (1,-1):
                p=vec((sign*x,y,z+side*h))
                if section==2:
                    p.y+=.018*ease(.087,0.,u)
                if side>0:
                    top.append(p)
                else:
                    bottom.append(p)
        row=list(reversed(top))
        p,q=top[0],bottom[0]
        if section==2:
            for f in line(.0,1.,11)[1:-1]:
                v=p.lerp(q,f)
                v.y-=.042*math.sin(PI*f)
                row.append(v)
        row.extend(bottom)
        if section==1:
            p,q=bottom[-1],top[-1]
            for f in (.167,.882):
                v=p.lerp(q,f)
                v.y+=.009
                row.append(v)
        rows.append(row)
        if x==xs[0] or x==xs[-1]:
            close_wing_end(s,"dorsal",top,bottom,sign,x==xs[-1])
            if section==2:
                edge=[top[0]]+row[count+1:count+11]+[bottom[0]]
                plate(s,"dorsal",edge,(x==xs[0])==(sign>0))
            if section==1:
                plate(s,"dorsal",[bottom[-1]]+row[-2:]+[top[-1]],(x==xs[0])==(sign>0))
    grid(s,"dorsal",rows,True,False,sign<0)


def hinge_fairing(s,sign,moving):
    x=4.979
    y=main_edges(x)[3]
    rows=[]
    span=(.574,.999) if moving else (.001,.502)
    for t in line(*span,31):
        d=y+(t-.537)*1.402
        w=.179*(math.sin(PI*t)**.719)*(.832+.396*t)
        z=midplane(x,d)-main_thickness(x,d)+.011
        rows.append([(sign*x+w*math.sin(a),d,z-w*.367+w*.425*math.cos(a))
                     for a in line(0.,TAU,36)[:-1]])
    grid(s,"pewter",rows,True,True)


def wing_hardware(s,sign,lo,hi):
    y=main_edges(lo)[3]
    axis=vec((sign,-.128,-.02913)).normalized()
    # A narrow graphite shroud sits along the hinge line between the
    # discrete bearings, leaving a sliver of room behind the moving leaf.
    a=vec((sign*lo,y-.0076,midplane(lo,y)))-axis*.004
    rod(s,"gunmetal",a,a+axis*((hi-lo+.008)*1.00853),.0156,23,.0019)
    for x in line(lo+.118,hi-.118,5):
        y=main_edges(x)[3]
        c=vec((sign*x,y-.015,midplane(x,y)))
        rod(s,"gunmetal",c-.065*axis,c+.065*axis,.018,23,.002)
        for j in (-1,1):
            p=c+axis*(j*.053)
            rod(s,"steel",p-axis*.009,p+axis*.009,.021,22,.0015)
            block(s,"shadow",p+vec((0.,-.051,0.)),(.021,.076,.035),.005)


def flying_panel(root,sign,aileron):
    lo,hi=(4.523,5.929) if aileron else (2.801,4.515)
    x=(lo+hi)*.5
    y=main_edges(x)[3]
    pivot=(sign*x,y,midplane(x,y))
    key="aileron" if aileron else "flap"
    axis=(1.,-.128*sign,-.0291296*sign)
    degrees=sign*11.12 if aileron else -21.69
    joint0=joint(root,key+"_hinge",pivot,key,axis,degrees)
    skin=batch(joint0,key)
    main_strip(skin,sign,2,line(lo,hi,53),35)
    camouflage(skin)
    edge=batch(joint0,key+"_trim")
    if aileron:
        hinge_fairing(edge,sign,True)
    for h in (1,-1):
        a=main_edges(lo)[1]
        b=main_edges(hi)[1]
        wing_patch(edge,"satin",((lo,a-.062),(lo,a-.003)),((hi,b-.062),(hi,b-.003)),sign,h,37,3)
        wing_ink(edge,"seam",[(lo+.021,a-.132),(hi-.023,b-.132)],sign,h,.0031,.0031)
        for x in (lo+.039,hi-.039):
            wing_ink(edge,"medium",[(x,main_edges(x)[1]-.142),(x,main_edges(x)[3]+.076)],sign,h,.0021)
    flush(edge)


def wings(root):
    for sign in (-1,1):
        skin=batch(root,"main_wing")
        main_strip(skin,sign,0,intervals((1.768,2.758,5.937,6.7818),.042),22)
        main_strip(skin,sign,1,line(2.793,5.937,103),57)
        main_strip(skin,sign,3,intervals((1.768,2.758,2.7928),.041),61)
        main_strip(skin,sign,3,line(5.9372,6.7818,34),49)
        camouflage(skin)
        ledge=batch(root,"leading_edge")
        beam=batch(root,"flap_tracks")
        # A recessed return in the stationary leading-edge joint keeps the
        # thin painted strip from appearing unsupported at oblique angles.
        channel=[]
        for x in intervals((1.769,2.758,5.937,6.78176),.035):
            y=main_edges(x)[2]
            ring=[]
            for v,h in ((-.0038,-1),(.0038,-1),(.0038,1),(-.0038,1)):
                ring.append(main_surface(x,y+v,h,sign,-.00073))
            channel.append(ring)
        grid(ledge,"shadow",channel,True,True,sign<0,False)
        for h in (1,-1):
            rows=[]
            for x in line(2.457,6.7818,104):
                a,b,c,d=main_edges(x)
                rows.append([main_surface(x,y,h,sign,.00131) for y in line(a+.021,c-.009,18)])
            grid(ledge,"satin",rows,reverse=h*sign>0)
            tape_return(ledge,"satin",rows,vec(Z)*h*.00151,h*sign>0)
            rows=[]
            for x in line(2.457,6.7818,105):
                a,b,c,d=main_edges(x)
                rows.append([main_surface(x,y,h,sign,.00218) for y in line(a+.031,a+.114,8)])
            grid(ledge,"mask",rows,reverse=h*sign>0)
            tape_return(ledge,"mask",rows,vec(Z)*h*.00101,h*sign>0)
            a=main_edges(2.445)[2]
            b=main_edges(6.766)[2]
            wing_ink(ledge,"shadow",[(2.445,a),(6.766,b)],sign,h,.006)
            wing_ink(ledge,"edge",[(2.445,a+.035),(6.766,b+.035)],sign,h,.011)
        for a,b in ((2.801,4.515),(4.523,5.929)):
            wing_hardware(beam,sign,a,b)
        hinge_fairing(beam,sign,False)
        spindle(beam,"pewter",(2.391*sign,14.548,1.881),1.318,.225,.779,39,49)
        flush(ledge)
        flush(beam)
        flying_panel(root,sign,False)
        flying_panel(root,sign,True)


def stabilators(root):
    for sign in (-1,1):
        a=vec((1.796*sign,16.875,2.019))
        b=vec((1.92296*sign,16.875,2.019))
        base=batch(root,"tail_bearing")
        rod(base,"gunmetal",a,b,.067,51,.004)
        rod(base,"steel",a.lerp(b,.451),a.lerp(b,.581),.096,51,.003)
        flush(base)
        hinge=joint(root,"tailplane_hinge",b,"elevator",X,-29.52)
        surface=batch(hinge,"stabilator")
        rows=[]
        colors=[]
        for x in intervals((1.923,2.018,2.05,2.794,4.231,4.426),.024):
            aa,bb=tail_edges(x)
            row=[]
            for h in (1,-1):
                for t in line(1.,0.,77) if h>0 else line(0.,1.,77):
                    y=lerp(aa,bb,.5-.5*math.cos(PI*t))
                    pt=tail_surface(x,y,h,sign)
                    row.append(pt)
                    clearance=min((y-aa)*.739,(bb-y)*(.705 if x<2.794 else .946),x-1.923,4.426-x)
                    change=ease(.184,.221,clearance)
                    base=lerp(.353,.248,change)
                    if h<0:
                        base*=.792
                    else:
                        # Lobed patches on the upper tailplanes, with a small
                        # area of pale primer towards the outboard corner.
                        warp=.035*math.sin(8.1*x-1.41*y)+.052*math.cos(4.71*x+5.1*y)
                        field=min(x-2.34,4.185-x,y-aa-.381,bb-y-.357)
                        cloud=ease(-.091,.067,field+warp)
                        if sign>0:
                            cloud*=ease(.034,.185,abs(y-18.117+x*.096)+3.771-x)
                        base-=cloud*.091
                        base+=.052*ease(.025,.014,abs(clearance-.222))
                    base+=.009*math.sin(2.714*x+2.7*y)+.012*math.cos(3.5*x-y)
                    base+=.012*math.sin(57.09*x+23.7*y)*math.cos(71.5*y+1.11*x)
                    colors.extend((base*.943,base,base*1.074,1.))
            rows.append(row)
        grid(surface,"dorsal",rows,True,True,sign<0)
        flush(surface,colors)
        details=batch(hinge,"tailplane_trim")
        for h in (1,-1):
            for row in ((1.974,14.966,1.974,18.021),(4.376,17.174,4.376,18.313),
                        (1.984,15.014,4.38,17.187),(2.829,18.86,4.369,18.351),
                        (1.979,18.047,2.779,18.838)):
                x,y,u,v=row
                cells=strokes(((x,y),(u,v)),.0021,.025)
                lines=[[tail_surface(p.x,p.y,h,sign,.00161) for p in cell] for cell in cells]
                grid(details,"seam",lines,reverse=sign*h<0.)
            for j in range(12):
                y=15.422+j*.166
                p=tail_surface(2.02,y,h,sign,.0014)
                rod(details,"grey",p-vec(Z)*(.002*h),p+vec(Z)*(.00015*h),.0045,8)
        flush(details)


def coat_fin(s):
    rgba=[]
    for x,y,z in s["pts"]:
        a,b,hinge=fin_profile(z)
        margin=min((y-a)*.907,(b-y)*.912,5.08-z,z-2.218)
        ink=ease(.182,.228,margin)
        if y<hinge:
            # Rounded dark field on each face behind the Tyndall codes.
            d=min((y-a)*.779-.334,(hinge-y)*.829-.153,z-2.526,4.556-z)
            d-=.297*ease(3.317,4.342,z)*ease(13.98,15.216,y)
            if abs(x)<1.542+.512*(z-2.32)+.024*(y-12.96):
                d=min((y-a)*.878-.235,(hinge-y)*.832-.083,z-2.992,4.846-z)
                d-=.284*ease(2.864,3.301,z)*ease(3.913,3.529,z)*ease(14.519,15.398,y)
            d+=.024*math.sin(9*z+6*y)+.035*math.cos(3*y-z)
            patch=ease(-.093,.076,d)
        else:
            patch=.12*ease(.265,.351,b-y)
        base=lerp(.351,.226,ink)-.102*patch*ink
        base+=.011*math.cos(3.61*y-9.31*z)
        base+=.012*math.sin(56.2*z+13.6*y)*math.cos(22.25*z-87.1*y)
        rgba.extend((base*.937,base*.975,base*1.049,1.))
    flush(s,rgba)


def swept_fin(s,sign,rudder,shoe):
    rows=[]
    for z in line(2.117,2.463,12) if shoe else line(2.527 if rudder else 2.463,5.08,94):
        a,b,k=fin_profile(z)
        if not shoe:
            if rudder:
                a=k+.013
            else:
                b=k-.015
        row=[]
        for h in (1,-1):
            for t in line(0.,1.,44) if h>0 else line(1.,0.,44):
                u=.5-.5*math.cos(PI*t)
                y=lerp(a,b,u)
                if rudder:
                    y+=.011*ease(.059,.0,u)*ease(4.872,3.102,z)
                row.append(fin_surface(y,z,h,sign))
        rows.append(row)
    grid(s,"dorsal",rows,True,True,sign<0)


def fins(root):
    for sign in (-1,1):
        shell=batch(root,"vertical_tail")
        swept_fin(shell,sign,False,True)
        swept_fin(shell,sign,False,False)
        coat_fin(shell)
        cap=batch(root,"fin_hardware")
        axis=(.500408*sign,-.483,1.)
        pivot=vec((1.542+.512*.162+.024*(16.015-12.96),16.015,2.482))
        pivot.x*=sign
        rudder=joint(root,"rudder_pin",pivot,"rudder",axis,-21.86*sign)
        skin=batch(rudder,"rudder")
        swept_fin(skin,sign,True,False)
        coat_fin(skin)
        guide=batch(rudder,"rudder_trim")
        for h in (1,-1):
            for z in (2.56,3.227,4.04,4.7):
                y=fin_profile(z)[2]
                p=fin_surface(y-.026,z,h,sign,.0012)
                rod(cap,"alloy",p-vec(X)*(.003*sign*h),p+vec(X)*(.00011*sign*h),.0058,9)
            fin_stroke(cap,"seam",sign,[(13.199,2.468),(15.938,2.468)],.0032,.00181,h)
            fin_stroke(cap,"seam",sign,[(14.221,4.867),(14.811,4.867)],.003,.00179,h)
            fin_stroke(guide,"seam",sign,[(14.897,4.867),(15.656,4.867)],.003,.00179,h)
            fin_stroke(guide,"edge",sign,[(15.998,2.684),(14.931,4.93)],.021,.0018,h)
        a=fin_surface(fin_profile(2.48)[2]-.013,2.48,0,sign)
        b=fin_surface(fin_profile(5.067)[2]-.013,5.067,0,sign)
        rod(cap,"gunmetal",a,b,.014,22,.002)
        for z in (2.737,3.537,4.252,4.892):
            center=fin_surface(fin_profile(z)[2]-.018,z,0,sign)
            rod(cap,"gunmetal",center-vec(axis)*.092,center+vec(axis)*.092,.016,23,.003)
        flush(guide)
        flush(cap)


def tail_codes(s,sign):
    for text,x,z,w,h,tracking,stroke in (
        ("TY",14.157,2.872,.408,.527,.098,.083),
        ("AF",14.064,2.72,.078,.09,.021,.014),
        ("05",14.064,2.603,.078,.088,.021,.014),
        ("099",14.322,2.603,.182,.205,.048,.043)):
        for i,ch in enumerate(text):
            y=x+i*(w+tracking)
            for chain in stencil(ch):
                path=[]
                for u,v in chain:
                    yy=y+stroke*.48+(w-stroke*.96)*u
                    zz=z+stroke*.38+(h-stroke*.76)*v
                    if ch in ("T","Y") and v==0.:
                        zz-=stroke*.38
                    path.append((14.56+sign*(yy-14.56),zz))
                fin_stroke(s,"chalk",sign,path,stroke*.5,.0039)
    # A miniature shield and ribbon, simplified from the low-contrast
    # badge in the static display photographs.
    x=14.721
    z=3.777
    frame=((-1,.853),(-.692,1.03),(.683,1.03),(1.,.853),
           (.921,.321),(.792,-.067),(.49,-.397),(.0,-.617),
           (-.49,-.397),(-.792,-.067),(-.921,.321),(-1.,.853))
    ribbon0=((-1.101,-.16),(-1.121,-.422),(-.697,-.702),(0.,-.948),(.697,-.702),
             (1.121,-.422),(1.101,-.16),(.752,-.403),(.0,-.733),(-.752,-.403),(-1.101,-.16))
    for outline in (frame,ribbon0):
        pts=[(x+sign*u*.157,z+v*.188) for u,v in outline]
        fin_stroke(s,"outline",sign,pts,.0041,.0038)
    for h in (-1,1):
        points=((.0,-.101),(.069,-.038),(.109,.113),(.053,.063))
        fin_ink(s,"outline",sign,[(x+sign*h*u,z+v) for u,v in points],.0043)
        for i in range(3):
            fin_stroke(s,"chalk",sign,[(x+sign*h*(.014+i*.015),z-.063+i*.021),
                         (x+sign*h*(.032+i*.015),z+.128)],.0039,.004)
        for i in range(7):
            u=(.026+i*.019)*h
            a=z-.158+.426*abs(u)
            fin_stroke(s,"edge",sign,[(x+u,a),(x+u+.002,a+.013)],.004,.0041)
    fin_stroke(s,"chalk",sign,[(x,z-.081),(x,z+.144)],.009,.004)
    fin_stroke(s,"chalk",sign,[(x-.026,z+.074),(x+.027,z+.074)],.007,.004)


def tail_art(root):
    s=batch(root,"tail_markings")
    for sign in (-1,1):
        tail_codes(s,sign)
        a=(14.297,4.063)
        b=(14.632,4.749)
        fin_stroke(s,"shadow",sign,[(14.292,4.037),(14.649,4.774)],.037,.0041)
        fin_stroke(s,"guide",sign,[a,b],.019,.0066)
        fin_stroke(s,"seam",sign,[(14.445,4.414),(14.484,4.394)],.0021,.0081)
        fin_stroke(s,"satin",sign,[(13.318,2.429),(14.431,4.807),(14.811,4.807)],.014,.0021)
        fin_stroke(s,"seam",sign,[(13.291,2.461),(14.387,4.782)],.003,.00275,-1)
        for h in (-1,1):
            for j in range(12):
                z=2.805+.174*j
                y=fin_profile(z)[0]+.246
                p=fin_surface(y,z,h,sign,.0018)
                rod(s,"edge",p-vec(X)*.0027*sign*h,p+vec(X)*.00033*sign*h,.0045,10)
    flush(s)


def flying_surfaces(root):
    shoulders(root)
    wings(root)
    stabilators(root)
    fins(root)
    tail_art(root)


# Assembly: tail_section
def chisel_side(s,sign):
    for outer in (False,True):
        ends=[]
        columns=line(0.,1.,16)
        stations=intervals((0.,.112,.315,.396,.592,.754,.927,1.),.029)
        for h in (1,-1):
            rows=[]
            for v in stations:
                row=[]
                for u in columns:
                    if outer:
                        p=fairing_point(sign,u,v,h)
                    else:
                        p=splitter_point(u,v,h,sign)
                    row.append(p)
                rows.append(row)
            ends.append(rows)
            grid(s,"mask" if h>0 else "pewter",rows,reverse=sign*h<0)
        top,bottom=ends
        grid(s,"medium",[top[-1],bottom[-1]],reverse=sign<0)
        for index in (0,-1):
            if not outer and index==0:
                continue
            rows=[[row[index] for row in top],[row[index] for row in bottom]]
            if outer:
                keys=["pewter" if u<.694 else "mask" for u in stations[:-1]]
            else:
                keys=["tungsten" if u<.592 else "pewter" for u in stations[:-1]]
            flip=(index==0)!=(sign>0)
            if outer and index==-1:
                # Both contours start on the same chine. Close the first
                # edge with a triangle before the side grows in thickness.
                plate(s,keys[0],[rows[0][0],rows[0][1],rows[1][1]],flip)
                rows=[row[1:] for row in rows]
                keys=keys[1:]
            grid(s,keys,rows,reverse=flip)
        if outer:
            v=.456
            for h in (1,-1):
                rail=[]
                for u in columns:
                    p=fairing_point(sign,u,v-.109*u,h)
                    rail.append(p)
                conduit(s,"seam",rail,.0029,7)
        else:
            for v in (.596,.878,.902):
                cap=[splitter_point(u,v,1,sign) for u in columns]
                conduit(s,"seam",cap,.0023,8)
                rail=[splitter_point(1.,v,h,sign) for h in (1,-1)]
                conduit(s,"shadow",rail,.0022,8)
        for h in (1,-1):
            rail=[]
            for v in stations:
                p=fairing_point(sign,.241,v,h) if outer else splitter_point(.689,v,h,sign)
                rail.append(p)
            conduit(s,"edge",rail,.0023,7)


def aperture_liner(s,sign):
    g=rear_values(15.754)
    for h in (1,-1):
        xs=intervals((.141,.687,1.24,1.311),.022)
        collar=[]
        recess=[]
        for x in xs:
            if x<=.687:
                j=0 if h>0 else 5
                q=x/.687 if h>0 else 1.-x/.687
            else:
                j=1 if h>0 else 4
                q=(x-.687)/.624 if h>0 else (1.311-x)/.624
            collar.append(spine_point(15.754,g,j,q,sign))
            recess.append((x*sign,15.754,1.908+h*.232))
        grid(s,"oxide",[collar,recess],reverse=sign*h<0)
        rail=[]
        for f in line(0.,1.,33):
            p=vec((sign*lerp(.155,1.219,f),15.754,1.908+h*.232))
            rail.append(p)
        conduit(s,"tungsten",rail,.018,15)
        for j in range(12):
            x=.196+.091*j
            p=vec((sign*x,15.756,1.908+h*.28))
            rod(s,"gunmetal",p-vec(Y)*.002,p+vec(Y)*.016,.023,18,.002)
            rod(s,"oxide",p+vec(Y)*.014,p+vec(Y)*.023,.015,13,.001)
    plate(s,"seal",[(x*sign,15.754,z) for x,z in ((1.24,2.14),(1.311,2.14),
                   (1.311,1.676),(1.24,1.676))],sign<0)
    # Sectioned display recess with nested dark liners.
    rows=[]
    loop=((-1.,.956),(-.926,1.),(.927,1.),(1.,.946),(1.,-.945),(.92,-1.),(-.92,-1.),(-1.,-.945))
    for y,w,h in ((14.837,.478,.211),(15.114,.501,.246),(15.334,.51,.247),
                  (15.629,.523,.238),(15.754,.5495,.232)):
        rim=loop
        if y==15.754:
            rim=((-1.,1.),(-.926,1.),(.927,1.),(1.,1.),(1.,-1.),(.92,-1.),(-.92,-1.),(-1.,-1.))
        rows.append([((.6905+x*w)*sign,y,1.908+z*h) for x,z in rim])
    grid(s,[k for k in ("seal","throat","inside","tungsten") for i in range(8)],rows,True,False,sign>0)
    plate(s,"black",rows[0],sign<0)
    for h in (-1,1):
        for i in range(12):
            x=(.239+i*.083)*sign
            conduit(s,"groove",[(x,15.053,1.908+h*.236),(x,15.327,1.908+h*.244),
                        (x,15.634,1.908+h*.235),(x,15.742,1.908+h*.227)],.0081,8)
        for y in (14.969,15.133):
            block(s,"carbon",(.692*sign,y,1.908+h*.211),(.924,.061,.027),.005)


def cheek_scorch(patches,sign,side):
    # The two triangular sheets on either side of a rectangular recess carry
    # irregular pale heat halos and dark rubbed marks on a warm grey ground.
    x=.141 if side<0 else 1.24
    n=-sign*side
    for h in (-1,1):
        rows=[]
        colors=[]
        for a in line(0.,.259,44):
            row=[]
            hi=16.019+a*.826
            lo=15.754
            for y in line(lo,hi,63):
                phase=47.44*y+10.74*a+3.51*h+3.952*sign
                ripple=math.sin(91.13*y+112.47*a+n)*math.cos(132.8*a-y*183.569)
                swirl=math.sin(phase)*math.cos(22.97*y-54.9*a+3.*sign)
                burn=abs(a-.17-.009*swirl-.0048*ripple+.006*h)
                band=math.exp(-875.*burn**2)
                raw=math.sin(17.1*y+31.*a+sign+h*3.37)
                streak=ease(.031,.007,burn)*ease(.374,.86,raw+.317*swirl+.278*ripple)
                edge=ease(.039,.003,hi-y)
                halo=ease(.012,.0,abs((hi-y)-.076-.008*swirl))
                inside=ease(.87,.09,(y-lo)/(hi-lo))
                val=.57-.384*inside+.072*swirl+.33*band-.13*edge+.032*ripple
                val*=1.-.854*streak-.17*halo
                warmth=.123*raw+.044*swirl
                colors.extend((val*1.052,val*(1.-warmth*.446),val*(.966-warmth),1.))
                row.append((x*sign+n*.00132,y,1.908+h*a))
            rows.append(row)
        grid(patches,"smoke",rows,reverse=n*h<0)
        patches["tone"].extend(colors)


def cheek_perforations(s,sign,side):
    # Visible rows of pinprick dimples in the exposed metal surface.
    x=.141 if side<0 else 1.24
    n=-sign*side
    for h in (-1,1):
        outline=[]
        for p in ((15.555,.235),(15.757,.299),(16.241,.26),(16.022,.0),(15.555,.0)):
            outline.append((x*sign+n*.001,p[0],1.908+p[1]*h))
        panel(s,"heat",outline,(n,0.,0.),.012,.003)
        for j in range(21):
            z=.013+j*.01154
            span=.231+.203*z/.25
            count=round(span/.0131)
            for i in range(count):
                y=15.776+((i+.286*(j%2))/count)*span
                p=vec((sign*x+n*.00167,y,1.908+h*z))
                r=.00203+.0003*math.sin(i*14.+j*5.341)
                dots=[p+vec((0.,r*math.cos(a),r*math.sin(a))) for a in line(0.,TAU,7)[:-1]]
                plate(s,"groove",dots,n<0)
        a=vec((x*sign+n*.0009,16.022,1.908))
        b=vec((x*sign+n*.0009,16.241,1.908+h*.259))
        cast_link(s,"seal",a,b,X,.022,.012,.002)
        rod(s,"steel",a+vec((0.,.025,.0)),b+vec((0.,.025,.0)),.005,10)
        # Link the rear diagonal of the cheek to the inside of the fairing.
        # Matching the heights across both rails prevents twisted triangles.
        if side>0:
            line0=[]
            overlap=[]
            for u in line(0.,1.,27):
                y=16.023+.213*u
                z0=1.908+h*.259*u
                v=.616-.211*u
                p=vec((x*sign+n*.001,y,z0))
                q=vec(((1.311-.017*v+.0036)*sign,15.754+1.652*v,z0))
                line0.append([p.lerp(q,t) for t in line(0.,1.,9)])
                overlap.append([r-vec(X)*n*.0031 for r in line0[-1]])
            grid(s,"gunmetal",line0,reverse=n*h<0)
            grid(s,"gunmetal",overlap,reverse=n*h>0)
            grid(s,"gunmetal",[line0[-1],overlap[-1]],reverse=n*h<0)
            for j in (0,-1):
                rows=[[row[j] for row in sheet] for sheet in (line0,overlap)]
                grid(s,"gunmetal",rows,reverse=(j==0)==(n*h>0))
        # Exposed bracket on top and bottom of each moving petal.
        x0=(x-.026*side)*sign
        corners=[(x0,y,1.914+h*d) for y,d in
                 ((15.759,.239),(16.213,.567),(15.822,.48),(15.777,.451))]
        panel(s,"heat",corners,(n,0,0),.021,.004)
        rod(s,"inox",corners[0],corners[1],.011,13,.002)
        for i in range(2):
            p=vec((x0,15.856+.094*i,1.914+h*(.418+.021*i)))
            rod(s,"seal",p-vec(X)*n*.002,p+vec(X)*n*.002,.0221,18,.001)
    rod(s,"groove",(x*sign,15.761,1.908),(x*sign,16.024,1.908),.0048,10)


def boat_tail(root):
    skin=batch(root,"aft_chisels")
    liners=batch(root,"exhaust_liner")
    sides=batch(root,"exhaust_sidewalls")
    patches=batch(root,"exhaust_cheeks")
    patches["tone"]=[]
    for sign in (-1,1):
        chisel_side(skin,sign)
        aperture_liner(liners,sign)
        for side in (-1,1):
            cheek_perforations(sides,sign,side)
            cheek_scorch(patches,sign,side)
    flush(skin)
    flush(liners)
    flush(sides)
    flush(patches,patches["tone"])


def petal_panel(s,sign,h):
    us=line(-1.,1.,62)
    ts=line(0.,1.,38)
    sheets=[]
    for outside in (-1,1):
        rows=[]
        for t in ts:
            row=[]
            for u in us:
                d=.024+.047*(1.-t)**1.45 if outside>0 else 0.
                row.append(petal_point(u,t,h,sign,d))
            rows.append(row)
        grid(s,"annealed",rows,reverse=outside*sign*h<0)
        sheets.append(rows)
    inner,outer=sheets
    grid(s,"annealed",[inner[0],outer[0]],reverse=sign*h<0)
    grid(s,"annealed",[inner[-1],outer[-1]],reverse=sign*h>0)
    for i in (0,-1):
        rows=[[row[i] for row in layer] for layer in (inner,outer)]
        grid(s,"annealed",rows,reverse=(i==0)==(sign*h>0))


def petal_wear(s,sign,h):
    # Hand placed wear. Irregular nested patches carry a darker baked edge.
    marks=()
    if sign>0 and h>0:
        marks=((-0.311,.904,.066,.039,.082),(-.344,.686,.051,.096,.031),
               (-.301,.803,.013,.013,-.009),(-.913,.877,.02,.045,-.005))
    elif h>0:
        marks=((-0.21,.735,.011,.072,-.013),(-.294,.581,.019,.076,-.025),
               (-.42,.292,.019,.117,-.036),(.119,.627,.011,.076,.009))
    elif sign<0:
        marks=((.303,.119,.023,.051,-.003),(-.562,.685,.012,.03,.002))
    for j,(p,q,w,d,bias) in enumerate(marks):
        rows=[]
        n=36 if w>.03 else 24
        for r,y in ((.62,-.0018),(.931,-.0012),(1.052,-.00086)):
            row=[]
            for i,a in enumerate(line(0.,TAU,n)[:-1]):
                f=r*(1.+.213*math.sin(i*9.111+j*.731)+.117*math.cos(i*3.764+j*.233))
                u=p+f*(1.44*w*math.cos(a)+bias*.437*math.sin(a))
                v=q+f*d*math.sin(a)
                row.append(petal_point(u,v,h,sign,y))
            rows.append(row)
        plate(s,"groove",rows[0],reverse=h*sign>0)
        grid(s,["oxide"]*n+["tungsten"]*n,rows,True,reverse=h*sign<0)


def petal_ribs(s,sign,h):
    petal_wear(s,sign,h)
    for u in (-1.,1.):
        edge=[]
        for t in line(0.,1.,27):
            p=petal_point(u,t,h,sign,0.)
            q=petal_point(u,t,h,sign,.024+.047*(1.-t)**1.45)
            edge.append([p,q])
        direction=vec((u*sign,0.,0.))
        outer=[[p+direction*.014,q+direction*.014] for p,q in edge]
        reverse=u*sign*h>0
        grid(s,"brushed",outer,reverse=reverse)
        grid(s,"ash",[[a[0],b[0]] for a,b in zip(edge,outer)],reverse=reverse)
        grid(s,"inox",[[a[1],b[1]] for a,b in zip(edge,outer)],reverse=not reverse)
        grid(s,"ash",[edge[-1],outer[-1]],reverse=not reverse)
        grid(s,"ash",[edge[0],outer[0]],reverse=reverse)
        for t in (.081,.153,.211,.346,.432,.511,.621,.783,.884,.966):
            c=petal_point(u,t,h,sign,.014)+direction*.014
            rod(s,"tungsten",c-direction*.002,c+direction*.002,.0048,10)
    # Straight split brass edging on the chevrons.
    for u in (-1.,1.):
        edge=[]
        for t in line(0.,u,30):
            p=petal_point(t,1.,h,sign,-.001)
            q=petal_point(t,1.,h,sign,.024)
            edge.append([p,q])
        outer=[]
        for i,(p,q) in enumerate(edge):
            ridge=vec((.334*u*sign*ease(0.,1.,i),.49,.34*h)).normalized()
            outer.append([p+ridge*.01,q+ridge*.01])
        reverse=u*h*sign<0
        grid(s,"inox",outer,reverse=reverse)
        grid(s,"brushed",[[a[1],b[1]] for a,b in zip(edge,outer)],reverse=not reverse)
        grid(s,"oxide",[[a[0],b[0]] for a,b in zip(edge,outer)],reverse=reverse)
        conduit(s,"oxide",[row[0] for row in outer],.0027,7)
    for u in (-.69,-.34,0.,.342,.69):
        path=[]
        for v in line(0.,1.,25):
            d=.024+.047*(1.-v)**1.45
            path.append(petal_point(u,v,h,sign,d))
        conduit(s,"ash",path,.0038,8)
        conduit(s,"brushed",[petal_point(u,v,h,sign,-.00037) for v in line(.008,.979,22)],.0021,7)
    for j in range(14):
        row=[]
        u=-.966+.136*j
        for v in line(.039,.912,16):
            f=.009*math.cos(7.1*v+u*3.31)
            row.append([petal_point(u+f,v,h,sign,-.0004),petal_point(u+.009+f,v,h,sign,-.0004)])
        grid(s,"lining",row,reverse=sign*h>0)
    base=petal_point(0.,.0,h,sign,.017)
    rod(s,"tungsten",base-vec(X)*.495,base+vec(X)*.495,.016,32,.002)


def nozzles(root):
    for sign in (-1,1):
        for h in (1,-1):
            pivot=petal_point(0.,0.,h,sign)
            mount=joint(root,"nozzle_hinge",pivot,"nozzle",X,-8.14*h)
            sides=batch(mount,"exhaust_petal")
            edging=batch(mount,"exhaust_bead")
            petal_panel(sides,sign,h)
            petal_ribs(edging,sign,h)
            thermal_finish(sides)
            flush(edging)


def tail_section(root):
    boat_tail(root)
    nozzles(root)


# Assembly: forward_gear
def running_gear(root):
    first=(1.628,11.693,.432)
    second=(-1.628,11.693,.432)
    front=(0.,5.598,.274)
    for center,r,w,n,name in ((first,.449,.294,4,"main"),(front,.286,.182,4,"nose")):
        rubber=batch(root,name+"_tire",center)
        metal=batch(root,name+"_rim",center)
        wheel_tyre(rubber,center,r,w,n,156 if name=="main" else 124)
        wheel_hub(metal,center,r,w,name=="main")
        for piece in (rubber,metal):
            obj=flush(piece)
            if name=="main":
                match=put(root,piece["name"],obj.data,second)
                match.rotation_euler.z=PI


def steering_fork(s):
    # Oval forged cross section around the single steering wheel. The
    # rising shoulder carries a small return lip on its forward edge.
    outline=[]
    rings=[]
    for sign in (-1,1):
        run=[]
        for f in line(0.,1.,21):
            run.append((sign*(.119+.005*f*f),5.598+.038*f,.274+.206*f))
        if sign<0:
            outline.extend(run)
            for a in line(-PI/2,PI/2,45)[1:-1]:
                outline.append((.124*math.sin(a),5.636+.029*math.cos(a)**2,.48+.128*math.cos(a)))
        else:
            outline.extend(reversed(run))
    for i,p in enumerate(outline):
        n=vec(outline[min(i+1,len(outline)-1)])-vec(outline[max(0,i-1)])
        u,v,d=basis(n,Y)
        f=ease(.433,.279,p[2])
        b=ease(.44,.61,p[2])
        a=.041+.011*f+.034*b
        h=.019+.004*f+.006*b
        rings.append([vec(p)+u*a*math.cos(t)+v*h*math.sin(t) for t in line(0.,TAU,26)[:-1]])
    grid(s,"ceramic",rings,True,True)
    for side in (-1,1):
        axis=vec((side,0,0))
        p=vec((side*.098,5.598,.274))
        q=p+axis*.051
        rod(s,"ceramic",p,q,.0451,32,.005)
        rod(s,"steel",p-axis*.013,p+axis*.003,.039,28,.002)
        rod(s,"alloy",q-axis*.001,q+axis*.0038,.032,28,.0013)
        rod(s,"brushed",q+axis*.003,q+axis*.011,.0225,12,.001)
        bright_bolt(s,q+axis*.01,axis,.0181,"steel","gunmetal")
        g=(side*.137,5.629,.461)
        bright_bolt(s,g,axis,.0092,"alloy","gunmetal")
        p0=vec((.141*side,5.604,.317))
        p1=vec((.143*side,5.626,.444))
        conduit(s,"ceramic",[p0,p1],.0046,7)
        rod(s,"brushed",(side*.115,5.607,.487),(side*.136,5.585,.507),.0049,13)
    plinth=(0.,5.671,.601)
    rod(s,"ceramic",plinth,(0.,5.677,.665),.066,48,.011)
    cast_link(s,"ceramic",(0.,5.706,.613),(0.,5.768,.609),X,.052,.086)


def bulbs(s):
    for g in (-1,1):
        n=vec((g*.037,-1.,-.074)).normalized()
        p=vec((g*.093,5.399,.948))
        profile=((- .097,.024),(-.086,.056),(-.061,.072),(-.014,.073),(-.009,.076),
                 (.001,.076),(.004,.07),(.001,.068),(-.011,.059),(-.042,.038),(-.047,.021))
        revolve(s,["steel","alloy","ceramic","steel","ceramic","brushed","alloy",
                   "piston","piston","steel"],p,n,profile,44)
        # Fresnel arcs on the lens, and a small centre bulb.
        bead(s,"beam",p,(.067,.067,.019),42,17,n)
        bead(s,"cover",p+n*.018,(.018,.018,.006),32,10,n)
        a,b,c=basis(n)
        for r in (.024,.032,.044,.055,.062):
            z=.019*math.sqrt(1.-(r/.067)**2)
            line0=[p+n*z+(a*math.cos(t)+b*math.sin(t))*r for t in line(0.,TAU,36)[:-1]]
            conduit(s,"cover",line0,.0012,5,False,True)
        for j in range(6):
            q=p+n*.003+(a*math.cos(j*PI/3)+b*math.sin(j*PI/3))*.0731
            bright_bolt(s,q,n,.0031,"alloy","gunmetal")
        q=p-n*.078
        cast_link(s,"ceramic",q,(.034*g,5.649,.957),X,.04,.027)
        hose(s,"gunmetal",(q,(.124*g,5.543,.92),(.151*g,5.524,1.084),
                          (.045*g,5.661,1.127)),.0064)
    rod(s,"alloy",(-.145,5.486,.953),(.145,5.486,.953),.022,24,.003)
    block(s,"ceramic",(0.,5.535,.956),(.049,.192,.101),.017)


def forward_leg(root):
    fork=batch(root,"nose_gear")
    steering_fork(fork)
    n=vec((0.,.165,1.)).normalized()
    p=vec((0.,5.676,.641))
    profile=((.0,.058),(.023,.06),(.029,.056),(.037,.042),(.215,.042),(.222,.067),
             (.235,.071),(.276,.071),(.282,.067),(.331,.067),(.34,.081),(.36,.081),
             (.368,.066),(.478,.068),(.488,.081),(.504,.081),(.511,.067),(.747,.068),
             (.763,.084),(.807,.087))
    revolve(fork,["ceramic","alloy","steel","piston","steel","brushed","ceramic","alloy",
                  "ceramic","alloy","ceramic","alloy","ceramic","alloy","ceramic",
                  "alloy","ceramic","alloy","ceramic"],p,n,profile,48)
    for g in (-1,1):
        x=.039*g
        lo=(x,5.746,.611)
        mid=(x,5.973,.665)
        top=(x,5.819,.95)
        cast_link(fork,"ceramic",lo,mid,X,.031,.019,.004)
        cast_link(fork,"ceramic",mid,top,X,.034,.022,.004)
        cast_link(fork,"alloy",top,(x,5.728,.94),X,.053,.043)
        hose(fork,"gunmetal",(top,(g*.096,5.983,1.103),(g*.123,5.857,1.293),
                            (g*.056,5.814,1.378)),.008)
        rod(fork,"brushed",(g*.057,5.711,1.104),(g*.078,5.69,1.093),.019,17,.003)
    for y,z,w,r in ((5.807,.961,.09,.027),(5.973,.665,.054,.017),
                    (5.778,1.125,.108,.024),(5.805,1.432,.178,.051)):
        a=vec((-w,y,z))
        b=vec((w,y,z))
        rod(fork,"alloy",a,b,r,24,.003)
        bright_bolt(fork,a,-vec(X),r*.7,"steel","gunmetal")
        bright_bolt(fork,b,X,r*.7,"steel","gunmetal")
    a=(0.,6.048,1.138)
    b=(0.,6.294,1.447)
    cast_link(fork,"ceramic",(0.,5.784,.999),a,X,.062,.079,.006)
    cast_link(fork,"ceramic",a,b,X,.079,.081)
    rod(fork,"piston",(0.,5.841,1.183),(0.,6.201,1.312),.02,25,.003)
    rod(fork,"alloy",(0.,6.019,1.246),(0.,6.239,1.327),.032,22,.004)
    rod(fork,"steel",(0.,6.183,1.328),(0.,6.221,1.339),.039,19,.004)
    for g in (-1,1):
        for x,y,z in ((.061*g,6.292,1.447),(.139*g,5.805,1.435)):
            cast_link(fork,"ceramic",(x,y,z),(x,y,1.56),X,.093,.042)
            bright_bolt(fork,(x+.027*g,y,z),(g,0.,0.),.026,"steel","gunmetal")
    bulbs(fork)
    flush(fork)


def gear_fairing(sign,t,v,depth=0.):
    # Narrow paired fairings follow the rising cheeks of the forebody.
    u=lerp(.974,.776,v)
    y1=4.461+.205*v+.048*ease(.421,.636,v)
    y2=6.125+.231*v-.014*math.sin(PI*v)
    y=lerp(y1,y2,t)
    p=vec(fore_uv(1,y,u,sign))
    p.z-=.118*(1.-v)**1.36+.012
    p.x+=sign*(.018+.024*math.sin(PI*v)-depth)
    return p


def fairing_skin(s,sign):
    layers=[]
    for depth,key in ((.0,"belly"),(.025,"bay")):
        rows=[]
        for v in line(0.,1.,17):
            rows.append([gear_fairing(sign,u,v,depth) for u in line(0.,1.,55)])
        grid(s,key,rows,reverse=(depth>0.)==(sign>0))
        layers.append(rows)
    front,inside=layers
    for j in (0,-1):
        edge=[[r[j] for r in layer] for layer in layers]
        grid(s,"satin",[front[j],inside[j]],reverse=(j==0)==(sign>0))
        grid(s,"satin",edge,reverse=(j==0)!=(sign>0))
    for v in (.082,.914):
        chain=[gear_fairing(sign,t,v,-.0017) for t in line(.034,.967,42)]
        conduit(s,"seam",chain,.0024,8)
    for i in range(27):
        t=.044+.035*i
        p=gear_fairing(sign,t,.138,-.0001)
        axis=vec((sign,0.,-.257)).normalized()
        rod(s,"seam",p-axis*.002,p+axis*.0018,.0036,9)
    for t in (.086,.217,.373,.533,.663,.817,.94):
        chain=[gear_fairing(sign,t,v,.025) for v in line(.07,.981,12)]
        conduit(s,"ceramic",chain,.012,9)
        if t in (.217,.663):
            q=gear_fairing(sign,t,.125,.024)
            p=vec((sign*.19,q.y,1.102))
            cast_link(s,"alloy",p,q,Y,.032,.036,.004)
            a=vec((sign*.195,q.y,1.182))
            b=vec((sign*.199,q.y,1.345))
            cast_link(s,"ceramic",a,p,Y,.041,.041)
            rod(s,"steel",a,b,.016,14)
            rod(s,"alloy",a-vec(Y)*.041,a+vec(Y)*.041,.022,18,.003)


def forward_bay(root):
    tub=batch(root,"nose_well")
    skin=batch(root,"nose_doors")
    for sign in (-1,1):
        axes=intervals((4.681,5.613,6.519),.041)
        wall=[]
        top=[]
        for y in axes:
            p=vec(fore_uv(2,y,0.,sign))
            q=vec((.216*sign,y,1.565))
            wall.append([p,p.lerp(q,.18),q])
            top.append([q,(0.,y,1.565)])
        grid(tub,"bay",wall,reverse=sign<0)
        grid(tub,"groove",top,reverse=sign<0)
        conduit(tub,"ceramic",[r[0] for r in wall],.009,10)
        for y in line(4.786,6.495,11):
            p=vec(fore_uv(2,y,0.,sign))-vec((sign*.005,0.,-.036))
            q=vec((sign*.205,y,1.561))
            block(tub,"ceramic",p.lerp(q,.5),(.023,.034,(p-q).length),.004,q-p,X,2)
            for z in (1.11,1.291,1.487):
                bright_bolt(tub,(.207*sign,y,z),(-sign,0,0),.008,"alloy","gunmetal")
        for y in (5.067,5.689,5.996,6.402):
            x=.205*sign
            block(tub,"alloy",(x,y,1.338),(.032,.097,.242),.004)
            rod(tub,"steel",(x*.889,y,1.239),(x*.889,y,1.433),.01,14,.001)
        for j in range(3):
            x=sign*(.167-.016*j)
            z=1.439+.032*j
            chain=[(sign*.212,4.768,z-.101),(x,4.913,z),(x,5.415,z),
                   (x,5.508,z+.024),(x,6.078,z+.024),(x,6.216,1.565)]
            conduit(tub,"gunmetal" if j<2 else "alloy",chain,.0091,9)
            for y in (4.976,5.337,5.704,6.025):
                k=z+(.024 if y>5.5 else 0.)
                block(tub,"alloy",((x+.211*sign)*.5,y,k),(.234-abs(x),.016,.019),.003)
                rod(tub,"ceramic",(x,y-.011,k),(x,y+.011,k),.012,13,.001)
        for y in (4.681,6.519):
            rows=[]
            for u in line(0.,1.,11):
                rows.append([fore_uv(2,y,u,sign),(sign*.216*(1-u),y,1.565)])
            grid(tub,"bay",rows,reverse=(y==4.681)==(sign>0))
        fairing_skin(skin,sign)
    for y in (4.893,5.377,6.051,6.427):
        block(tub,"ceramic",(0.,y,1.534),(.424,.043,.067),.004)
    flush(tub)
    flush(skin)


def forward_gear(root):
    running_gear(root)
    forward_leg(root)
    forward_bay(root)


# Assembly: main_carriage
def bay_rim(sign,t,v):
    zone,u=(3,v) if v<=1. else (4,v-1.)
    a=well_station(zone,u,True)
    b=well_station(zone,u,False)
    return vec(spine_uv(zone,lerp(a,b,t),u,sign))


def bay_liner(sign,t,v,f):
    start=bay_rim(sign,t,v)
    x=1.853-.523*v
    y=lerp(11.113,12.327,t)+.09*(v-1.)*(1.-2.*t)
    p=vec((sign*x,y,1.748))
    return start.lerp(p,f)


def well_ribs(s,sign):
    for t in (0.,1.):
        for v in (.313,.5,.733,.91,1.181,1.523,1.811):
            p=bay_liner(sign,t,v,.09)
            q=bay_liner(sign,t,v,.982)
            d=vec((0.,.011*(1.-2.*t),0.))
            c=p.lerp(q,.5)+d
            block(s,"ceramic",c,(.022,.037,(p-q).length),.006,q-p,Y,2)
            for f in (.21,.88):
                a=p.lerp(q,f)+2.*d
                bright_bolt(s,a,d,.008,"alloy","gunmetal")
    for t in (.109,.33,.569,.829):
        a=bay_liner(sign,t,0.,1.)
        b=bay_liner(sign,t,2.,1.)
        block(s,"ceramic",a.lerp(b,.5)-vec(Z)*.021,(.053,.035,(b-a).length),.005,b-a,Z,2)
        for f in (.067,.423,.725,.895):
            p=a.lerp(b,f)-vec(Z)*.049
            bright_bolt(s,p,-vec(Z),.009,"alloy","gunmetal")
        # Inboard wall ribs rising to the ceiling.
        c=bay_liner(sign,t,2.,.052)
        block(s,"ceramic",b.lerp(c,.5)+vec(X)*.014*sign,
              (.029,.03,(b-c).length),.003,b-c,Y,2)
    for i in range(4):
        x=(.938+.039*i)*sign
        y=11.326-.043*i
        z=1.601+.015*i
        nodes=[(x,11.15,z-.139),(x,y,z),(x,11.627,z),(x,11.724,z+.021),
               (x,12.04,z+.021),(x,12.197,1.763)]
        conduit(s,"gunmetal" if i%2==0 else "alloy",nodes,.011,10)
        for y0 in (11.451,11.939):
            k=z+(.021 if y0>11.7 else 0.)
            rod(s,"ceramic",(x,y0-.014,k),(x,y0+.014,k),.015,13,.002)
            block(s,"alloy",(x,y0,(1.748+k)*.5),(.022,.021,1.751-k),.002)
    for t in (.127,.46,.889):
        for u in (.343,.696):
            p=bay_liner(sign,t,2.,u)
            n=vec((sign,0.,-.101)).normalized()
            block(s,"bay",p+n*.009,(.119,.14,.043),.009,n,Y)
            rod(s,"alloy",p+n*.019,p+n*.039,.029,19,.003)
            bright_bolt(s,p+n*.041,n,.017,"ceramic","gunmetal")
    for v in (.291,1.623):
        a=bay_liner(sign,.753,v,1.)
        block(s,"ceramic",a-vec(Z)*.043,(.142,.211,.094),.013)
        block(s,"gunmetal",a-vec(Z)*.091,(.107,.148,.008),.0014)
        for j in range(4):
            p=a-vec(Z)*.099+vec((.021*sign,.041-j*.022,0.))
            block(s,"bay",p,(.046+.008*j,.005,.002),0.)


def main_bays(root):
    shell=batch(root,"main_wells")
    truss=batch(root,"bay_ribs")
    # Follow both edges of the cutout with the exact skin ordinates.
    values=line(0.,1.,36)[:-1]+line(1.,2.,24)
    ts=line(0.,1.,36)
    border=[(0.,v) for v in values[:-1]]+[(t,2.) for t in ts[:-1]]
    border+=[(1.,v) for v in reversed(values[1:])]+[(t,0.) for t in reversed(ts[1:])]
    for sign in (-1,1):
        rows=[]
        for r in (0.,.024,.053,.079,.127,.951,1.):
            rows.append([bay_liner(sign,t,v,r) for t,v in border])
        n=len(border)
        keys=[k for k in ("seam","alloy","ceramic","alloy","bay","gunmetal") for i in range(n)]
        grid(shell,keys,rows,True,reverse=sign<0)
        cap=[[bay_liner(sign,t,v,1.) for v in values] for t in ts]
        grid(shell,"bay",cap,reverse=sign<0)
        conduit(shell,"seam",rows[0],.008,10,False,True)
        conduit(shell,"ceramic",rows[2],.007,9,False,True)
        well_ribs(truss,sign)
    flush(shell)
    flush(truss)


def compression_strut(s,sign):
    # All link positions are a static, approximate airshow pose.
    n=vec((sign,0.,0.))
    p=vec((1.349*sign,11.69,.431))
    d=vec((.052*sign,-.187,1.)).normalized()
    stem=[(-.041,.053),(-.026,.069),(.074,.074),(.091,.066),(.112,.074),
          (.169,.074),(.185,.071),(.203,.052),(.39,.052),(.402,.08),(.41,.082),
          (.484,.082),(.488,.089),(.506,.089),(.515,.079),(.763,.079),
          (.778,.086),(.829,.086),(.845,.068),(.964,.071),(.976,.094),
          (1.036,.094),(1.051,.073),(1.165,.073),(1.182,.109)]
    keys=("gunmetal","steel","alloy","alloy","alloy","steel","gunmetal","piston",
          "steel","alloy","ceramic","alloy","ceramic","alloy","ceramic","alloy",
          "ceramic","alloy","ceramic","alloy","ceramic","alloy","alloy","steel")
    revolve(s,list(keys),p,d,stem,48)
    for t,r,depth,key in ((.121,.077,.013,"steel"),(.443,.086,.015,"gunmetal"),
                          (.539,.085,.021,"ceramic"),(.737,.084,.014,"steel"),
                          (.869,.073,.014,"alloy"),(.997,.098,.039,"ceramic")):
        c=p+d*t
        rod(s,key,c,c+d*depth,r,32,.0026)
    # Rounded trunnions and a stepped axle.
    q=p-n*.051
    profile=[(.0,.048),(.005,.056),(.033,.059),(.039,.071),(.097,.072),
             (.103,.05),(.145,.049),(.155,.069),(.174,.069),(.18,.048),(.264,.047)]
    revolve(s,["steel","alloy","steel","gunmetal","alloy","steel","alloy","steel","gunmetal","steel"],
            q,n,profile,36)
    bright_bolt(s,q,-n,.032,"alloy","gunmetal")
    c=p+d*1.18
    rod(s,"steel",c-n*.237,c+n*.351,.091,33,.008)
    for offset in (-.199,.21,.322):
        base=c+n*offset
        cast_link(s,"ceramic",base,(base.x,base.y,1.74),X,.147,.066,.013)
        rod(s,"alloy",base-n*.042,base+n*.042,.106,29,.007)
        bright_bolt(s,base+n*.043,n,.051,"steel","gunmetal")
    for j in (-1,1):
        a=p+d*.145+n*.047*j+vec(Y)*.041
        b=p+d*.271+n*.047*j+vec(Y)*.239
        c=p+d*.528+n*.047*j+vec(Y)*.066
        cast_link(s,"gunmetal",a,b,X,.049,.027,.006)
        cast_link(s,"alloy",b,c,X,.047,.033,.005)
        bright_bolt(s,b+n*j*.016,n*j,.011,"steel","gunmetal")
        cast_link(s,"ceramic",c,p+d*.541+n*.043*j,X,.076,.037)
    for altitude,shift,span,r in ((.142,.052,.069,.024),(.271,.239,.067,.02),
                                   (.528,.066,.081,.021),(.786,.0,.193,.04)):
        c=p+d*altitude+vec(Y)*shift
        rod(s,"steel",c-n*span,c+n*span,r,20,.002)
        bright_bolt(s,c+n*span,n,r*.62,"alloy","gunmetal")


def gear_fittings(s,sign):
    n=vec((sign,0.,0.))
    p=vec((1.349*sign,11.69,.431))
    d=vec((.052*sign,-.187,1.)).normalized()
    # Diagonal stay and pale trailing strip as seen from the side.
    a=p+d*.392
    b=vec((1.112*sign,11.293,1.052))
    c=vec((1.075*sign,11.22,1.705))
    cast_link(s,"ceramic",a,b,Y,.092,.063,.008)
    cast_link(s,"alloy",b,c,X,.102,.08,.012)
    block(s,"ceramic",c,(.191,.153,.117),.017)
    for end in (a,b,c):
        rod(s,"alloy",end-vec(Y)*.064,end+vec(Y)*.064,.046,20,.004)
        bright_bolt(s,end-vec(Y)*.065,-vec(Y),.027,"steel","gunmetal")
    p1=a.lerp(c,.74)
    rod(s,"piston",a,p1,.027,22,.003)
    rod(s,"alloy",a.lerp(c,.527),c,.043,26,.004)
    rod(s,"steel",a.lerp(c,.54),a.lerp(c,.603),.048,26,.003)
    a=p+d*.784
    b=vec((1.69*sign,11.285,1.369))
    c=vec((1.818*sign,11.123,1.737))
    cast_link(s,"ceramic",a,b,X,.082,.062)
    cast_link(s,"ceramic",b,c,X,.099,.062)
    for q in (a,b,c):
        rod(s,"steel",q-n*.049,q+n*.049,.033,21,.003)
        bright_bolt(s,q+n*.049,n,.023,"alloy","gunmetal")
    # Flexible lines snake around the rear of the casting.
    for j in (0,1):
        x=(1.419+j*.017)*sign
        a=vec((1.45*sign,11.806,.435))
        b=vec(((1.266-.031*j)*sign,11.802,.779))
        c=vec(((1.343-.033*j)*sign,11.648,1.239))
        e=vec((x,11.465,1.662))
        hose(s,"gunmetal",(a,(x,11.849,.299),((1.25-.033*j)*sign,11.966,.365),b),.0094)
        hose(s,"gunmetal",(b,((1.28-.023*j)*sign,11.742,.905),
                              ((1.225-.021*j)*sign,11.879,1.094),c),.0096)
        hose(s,"gunmetal",(c,(1.27*sign,11.637,1.395),(x,11.668,1.511),e),.0081)
        rod(s,"steel",e,(x,11.418,1.747),.017,14,.002)
        rod(s,"alloy",b-n*.016,b+n*(.121+j*.034),.016,14,.002)
    for z in (1.018,1.108,1.237):
        a=vec((1.387*sign,11.577,z))
        b=a-vec(Y)*.095
        rod(s,"brushed",a,b,.013,18,.002)
        bright_bolt(s,b,-vec(Y),.013,"steel","gunmetal")


def main_trucks(root):
    stand=batch(root,"main_gear")
    for sign in (-1,1):
        compression_strut(stand,sign)
        gear_fittings(stand,sign)
    flush(stand)


def door_span(v):
    samples=((0.,.944,2.754,11.182,12.114),(.151,1.081,2.733,11.101,12.256),
             (.259,1.18,2.682,11.043,12.299),(.412,1.319,2.598,11.159,12.185),
             (.533,1.429,2.558,11.036,12.303),(.633,1.52,2.547,11.104,12.297),
             (.823,1.692,2.506,11.191,12.221),(1.,1.853,2.473,11.307,12.149))
    z,x,a,b=spline(samples,v)
    for i in range(1,len(samples)):
        if v<=samples[i][0]:
            m,n=samples[i-1],samples[i]
            f=(v-m[0])/(n[0]-m[0])
            a=lerp(m[-2],n[-2],f)
            b=lerp(m[-1],n[-1],f)
            break
    return z,x,a,b


def door_shape(sign,t,v,inset=0.):
    z,x,a,b=door_span(v)
    x+=.019*math.sin(PI*t)*math.sin(PI*v)
    z+=.012*(t-.5)
    return vec((sign*(x-inset),lerp(a,b,t),z))


def outboard_panel(s,sign):
    levels=intervals((0.,.151,.259,.412,.533,.633,.823,1.),.034)
    across=line(0.,1.,26)
    pieces=[]
    for inset,key in ((0.,"mask"),(.037,"bay")):
        rows=[[door_shape(sign,t,v,inset) for t in across] for v in levels]
        grid(s,key,rows,reverse=(inset>0.)==(sign>0))
        pieces.append(rows)
    for j in (0,-1):
        grid(s,"seam",[k[j] for k in pieces],reverse=(j==0)==(sign>0))
        grid(s,"seam",[[row[j] for row in k] for k in pieces],reverse=(j==0)!=(sign>0))
    for inset in (.038,-.0006):
        n=1 if inset>0 else -1
        t0=.034 if n>0 else .013
        v0=.04 if n>0 else .012
        loop=[door_shape(sign,t,v0,inset) for t in line(t0,1.-t0,18)[:-1]]
        loop+=[door_shape(sign,1.-t0,v,inset) for v in levels if v0<v<1.-v0]
        loop+=[door_shape(sign,t,1.-v0,inset) for t in line(1.-t0,t0,18)]
        loop+=[door_shape(sign,t0,v,inset) for v in reversed(levels) if v0<v<1.-v0]
        conduit(s,"ceramic" if n>0 else "seam",loop,.0131 if n>0 else .0029,8,False,True)
    for t in (.137,.403,.651,.874):
        chain=[door_shape(sign,t,v,.036) for v in levels[1:-1]]
        conduit(s,"ceramic",chain,.018,10)
        if t in (.137,.874):
            c=chain[-1]
            a=door_shape(sign,t,.64,.045)
            b=vec((sign*2.293,c.y,1.846))
            cast_link(s,"alloy",a,b,Y,.051,.05)
            rod(s,"steel",b-vec(Y)*.047,b+vec(Y)*.047,.037,21,.004)
            cast_link(s,"ceramic",c,b,Y,.089,.039)
            bright_bolt(s,a-vec(Y)*.028,-vec(Y),.017,"steel","gunmetal")
    mount=door_shape(sign,.575,.337,.083)
    c=vec((sign*2.046,11.918,1.766))
    cast_link(s,"ceramic",mount,door_shape(sign,.575,.217,.068),Y,.073,.056,.009)
    rod(s,"piston",mount,mount.lerp(c,.523),.022,24,.002)
    rod(s,"alloy",mount.lerp(c,.471),c,.034,24,.003)
    cast_link(s,"steel",c,(sign*2.224,11.941,1.848),Y,.056,.063)
    for end in (mount,c):
        rod(s,"steel",end-vec(Y)*.044,end+vec(Y)*.044,.03,17,.004)
        bright_bolt(s,end-vec(Y)*.045,-vec(Y),.016,"alloy","gunmetal")
    for v in (.045,.92):
        for t in line(.052,.947,17):
            p=door_shape(sign,t,v,-.0006)
            rod(s,"seam",p-vec(X)*.002*sign,p+vec(X)*.001*sign,.0036,9)


def inboard_panel(s,sign):
    # The small doors between the two wheels hang inboard of the oleos.
    points=[(11.313,.383),(11.91,.383),(12.049,.797),
            (11.916,.901),(11.481,.901),(11.305,.853),(11.183,.778)]
    face=[]
    for y,z in points:
        face.append(vec((sign*(1.423-.53*z),y,z)))
    n=vec((sign,0.,.53)).normalized()
    panel(s,"bay",face,n,.024,.005)
    panel(s,"seam",[p-n*.023 for p in face],-n,.011,.003)
    c=sum(face,vec((0.,0.,0.)))/len(face)
    conduit(s,"ceramic",[c.lerp(p,.908) for p in face],.009,8,False,True)
    conduit(s,"seam",[c.lerp(p,.942)-n*.024 for p in face],.0021,7,False,True)
    for y in (11.393,11.803):
        a=vec((sign*1.194,y,.441))
        b=vec((sign*.985,y,.831))
        cast_link(s,"ceramic",a,b,Y,.04,.033)
        cast_link(s,"alloy",a,(sign*1.351,11.664,.449),Y,.033,.026)
        cast_link(s,"ceramic",b,(sign*1.085,11.626,1.027),Y,.039,.036)
        for end in (a,b):
            bright_bolt(s,end-vec(Y)*.019,-vec(Y),.011,"steel","gunmetal")
    # Riveted yellow datum tab just inside the wheel line.
    a=vec((sign*1.024,11.573,.764))
    block(s,"ochre",a,(.099,.053,.004),.0016,n,Y)
    for j in range(4):
        c=a+vec(Y)*(.038-.022*j)+n*.0027
        block(s,"gunmetal",c,(.008,.033,.0017),.0004,n,Y,1)


def main_doors(root):
    panels=batch(root,"main_doors")
    for sign in (-1,1):
        outboard_panel(panels,sign)
        inboard_panel(panels,sign)
    flush(panels)


def main_carriage(root):
    main_bays(root)
    main_trucks(root)
    main_doors(root)


# Assembly: skin_decor
def side_lettering(s,sign):
    # Low visibility serial and the narrow formation panel.
    for i,ch in enumerate("099"):
        y=3.167+sign*(i-1)*.094
        for path in stencil(ch):
            chain=[(y+sign*(a-.5)*.061,.107-.075*b) for a,b in path]
            skin_edge(s,"chalk",1,sign,chain,.0135,.0039,False,.009)
    plaque=((3.332,.069),(3.358,.021),(3.681,.021),(3.714,.069))
    skin_fill(s,"shadow",1,sign,plaque,.0026,6)
    skin_fill(s,"guide",1,sign,((3.343,.066),(3.353,.046),(3.69,.046),(3.703,.066)),.0046,5)
    skin_edge(s,"shadow",1,sign,[(3.522,.045),(3.522,.068)],.0036,.0057)
    skin_edge(s,"seam",1,sign,[(3.021,.118),(3.735,.118)],.0027,.0017)
    # Small square static port immediately below the grey chine.
    pts=((2.536,.173),(2.601,.145),(2.663,.183),(2.591,.21))
    skin_fill(s,"shadow",1,sign,pts,.0027,4)
    skin_fill(s,"groove",1,sign,((2.56,.172),(2.601,.157),(2.64,.183),(2.597,.198)),.0037,4)


def forward_panels(s,sign):
    # Fastened panel on the foredeck.
    a=((1.586,.511),(1.726,.348))
    b=((2.455,.577),(2.611,.357))
    shoulder_patch(s,sign,36,a,b,.0021,"mask")
    outline_crown(s,sign,[a[0],a[1],b[1],b[0]],.0045,.0034)
    outline_crown(s,sign,[(1.643,.494),(1.757,.367),(2.556,.378),(2.426,.552)],
                  .0018,.0037,"edge",True)
    y=2.113
    skin_edge(s,"edge",0,sign,[crown_coord(y,.383),crown_coord(y-.127,.542)],.0041,.0036)
    skin_edge(s,"edge",0,sign,[crown_coord(y+.016,.383),crown_coord(y-.111,.542)],.0026,.0038)
    for k in range(7):
        x=.384+k*.023
        p=crown_coord(y-.128*k/7.,x)
        n=skin_frame(0,sign,p)
        c=skin_uv(0,sign,p)+n*.0033
        rod(s,"seam",c-n*.001,c+n*.001,.0048,9)
    skin_edge(s,"edge",0,sign,[(1.419,.52),(1.514,.881),(1.628,.856)],.009,.0018)
    # Radome chine and the zigzag tape on the lower section.
    outside=[(1.466,.122),(2.208,.123),(2.09,.357),(1.343,.373)]
    skin_fill(s,"seam",1,sign,outside,.0017,11)
    inside=[(1.487,.143),(2.178,.142),(2.068,.341),(1.372,.354)]
    skin_fill(s,"medium",1,sign,inside,.0028,10)
    skin_edge(s,"edge",1,sign,[(1.372,.354),(2.068,.341)],.007,.0036)
    skew=[(1.343,.381),(2.089,.364),(2.143,.433),(2.101,.667),
          (1.703,.728),(1.232,.627)]
    cover_marks(s,1,sign,skew,"seam","pewter",13,.074,.0018,.0042)
    aperture=[(1.79,.53),(1.919,.421),(2.032,.444),(1.904,.597)]
    skin_fill(s,"shadow",1,sign,aperture,.0033,6)
    skin_fill(s,"groove",1,sign,[(1.807,.523),(1.921,.431),(2.018,.454),(1.903,.585)],.0046,4)
    for j in range(9):
        t=(j+.4)/9.
        front=(1.816+.096*t,.524-.081*t)
        rear=(1.902+.098*t,.577-.121*t)
        skin_edge(s,"shadow",1,sign,[front,rear],.0043,.0054,False,.013)
    # A small service panel on the upper and lower cheek.
    skin_edge(s,"edge",0,sign,[(2.589,.774),(2.767,.681),(2.698,.156)],.0047,.0028)
    skin_edge(s,"seam",0,sign,[(3.021,.17),(3.169,.729),(4.316,.656)],.0039,.0025)
    big=[(2.498,.722),(2.623,.389),(2.589,.309),(2.725,.124),
         (4.933,.116),(5.167,.67),(4.732,.664),(4.561,.854),
         (2.693,.872),(2.584,.778)]
    skin_edge(s,"service",1,sign,big,.0066,.0021,True,.027)
    skin_edge(s,"edge",1,sign,[(2.612,.308),(2.746,.138),(4.926,.129)],.0053,.0022)
    stud_line(s,1,sign,[(2.615,.653),(2.661,.399),(2.626,.326),(2.752,.157),
              (4.908,.151),(5.126,.632)],.066,.0048,"seam")
    stud_line(s,1,sign,[(4.685,.656),(4.544,.842),(2.725,.851),(2.631,.761)],.077,.0046,"seam")
    for y in (2.963,3.548,4.177,4.437):
        chain=[(y,.14),(y-.016,.539),(y+.032,.847)]
        skin_edge(s,"edge",1,sign,chain,.0036,.0017)
        stud_line(s,1,sign,[(a-.022,u)for a,u in chain],.087,.0033,"seam")
    # Faint serration at the crest.
    for p in ([(1.349,.942),(1.615,.925),(1.674,.861)],
              [(3.761,.927),(3.812,.859),(4.41,.853),(4.521,.921)]):
        skin_edge(s,"edge",0,sign,p,.0039,.0017)


def side_plate(s,sign):
    # Aft side plate immediately below the rear edge of the canopy.
    corners=[(4.368,.017),(4.317,.637),(5.197,.661),(5.255,.471),
             (5.487,.482),(5.461,.144),(5.304,.064),(5.172,.042)]
    skin_edge(s,"seam",0,sign,corners,.0051,.0029,True,.02)
    for b in (.043,.093,.498,.559):
        line0=[(4.354+.81*b,.083),(4.314+.86*b,.588)]
        skin_edge(s,"edge",0,sign,line0,.003,.0026)
        stud_line(s,0,sign,line0,.033,.0051,"grey")
    stud_line(s,0,sign,[(4.458,.053),(5.165,.069)],.041,.0047,"grey")
    stud_line(s,0,sign,[(4.373,.598),(5.11,.618)],.034,.0048,"grey")
    # Small inverted warning triangle, printed at low contrast.
    tri=((4.917,.174),(5.153,.176),(5.044,.48))
    skin_fill(s,"mask",0,sign,tri,.0032,8)
    skin_fill(s,"edge",0,sign,((4.956,.225),(5.117,.228),(5.043,.422)),.0044,6)
    skin_edge(s,"satin",0,sign,tri,.0036,.0045,True,.014)
    for j in range(4):
        u=.253+j*.023
        d=.054-.01*j
        skin_edge(s,"mask",0,sign,[(5.039-d,u),(5.039+d,u)],.004,.0055)
    for y0 in (5.258,5.376):
        skin_edge(s,"edge",0,sign,[(y0,.621),(y0+.054,.798)],.0029,.0021)


def forward_probe(s,sign):
    p=(1.932,.252)
    n=skin_frame(1,sign,p)
    c=skin_uv(1,sign,p)
    revolve(s,"seam",c,n,[(.0,.056),(.004,.051),(.009,.044)],36)
    rod(s,"gunmetal",c+n*.006,c+n*.025,.029,21,.0036)
    q=c+n*.029
    axis=vec((.127*sign,-1.,-.089)).normalized()
    revolve(s,["steel","alloy","brushed","steel","piston","brushed"],q,axis,
            [(-.024,.018),(-.01,.024),(.013,.024),(.034,.014),(.057,.012),
             (.164,.006),(.179,.0042)],22)
    rod(s,"groove",q+axis*.177,q+axis*.18,.0032,16)
    for f in (.25,.75):
        p=(1.381+.71*f,.327)
        flush_fastener(s,"shadow",1,sign,p,.0051)


def fore_marks(root):
    ink=batch(root,"forward_stencils")
    ports=batch(root,"nose_ports")
    for sign in (-1,1):
        forward_panels(ink,sign)
        side_lettering(ink,sign)
        side_plate(ink,sign)
        forward_probe(ports,sign)
    mark=[(2.135,.0),(2.181,.032),(2.222,.03),(2.253,.0)]
    for sign in (-1,1):
        skin_fill(ports,"groove",0,sign,mark,.0031,5)
        skin_edge(ports,"seam",0,sign,mark,.0041,.0038)
    flush(ink)
    flush(ports)


def low_vis_badge(s,sign):
    # The five-pointed cutout exposes the underlying camouflage.
    h=sign
    # The port upper star sits slightly farther inboard than the
    # starboard marking under the wing in the two reference views.
    x,y=(4.968,12.949) if h>0 else (5.164,12.846)
    clocking=.671 if h>0 else .718
    c=math.cos(clocking)
    d=math.sin(clocking)
    key="satin" if h>0 else "service"
    r=.278
    path=[]
    for j in range(10):
        a=PI*.5+j*PI/5
        b=a+PI/5
        r1=.23 if j%2==0 else .08785
        r2=.23 if j%2==1 else .08785
        for t in line(0.,1.,10)[:-1]:
            u=lerp(r1*math.cos(a),r2*math.cos(b),t)
            v=lerp(r1*math.sin(a),r2*math.sin(b),t)
            f=r/math.hypot(u,v)
            path.append((u,v,u*f,v*f))
    rows=[]
    for t in line(0.,1.,9):
        row=[]
        for u0,v0,u1,v1 in path:
            u=lerp(u0,u1,t)
            v=lerp(v0,v1,t)
            row.append(main_surface(x+u*c+v*d,y+u*d-v*c,h,sign,.0043))
        rows.append(row)
    grid(s,key,rows,True)
    for side in (-1,1):
        for v1,v2 in ((-.1,-.077),(-.019,.019),(.077,.1)):
            rows=[]
            for v in line(v1,v2,4):
                row=[]
                for u in line(math.sqrt(r*r-v*v)-.0015,.539,13):
                    row.append(main_surface(x+side*u*c+v*d,y+side*u*d-v*c,h,sign,.0041))
                rows.append(row)
            grid(s,key,rows,reverse=side>0)
        points=[(x+side*u*c+v*d,y+side*u*d-v*c)
                for u,v in ((.539,-.1),(.561,-.1),(.561,.1),(.539,.1))]
        wing_face(s,key,points,sign,h,.0042,4)


def tip_lamp(s,sign,h):
    x,y=6.334,13.403
    corners=[(x+.125,y-.013),(x-.011,y+.146),(x-.128,y+.007),(x+.011,y-.142)]
    wing_face(s,"mask",corners,sign,h,.0038)
    wing_ink(s,"lip",corners+corners[:1],sign,h,.006,.0051)
    n=vec((.059*sign,0.,h)).normalized()
    p=main_surface(x,y,h,sign,.005)
    axis=vec((sign*.262,1.,0.))
    rod(s,"shadow",p-n*.002,p+n*.004,.052,24,.003)
    rod(s,"alloy",p+n*.002,p+n*.011,.045,26,.003)
    bead(s,"ruby" if sign>0 else "jade",p+n*.01,(.031,.039,.014),29,14,n)
    bead(s,"beam",p+n*.011+axis*.03,(.011,.014,.01),18,11,n)
    for u in (-1,1):
        for v in (-1,1):
            wing_flush(s,"seam",x+.043*u,y+.049*v,sign,h,.0052,.00495)


def inspect_hatch(s,x,y,sign):
    h=-1
    cover=[(x+.123,y),(x+.074,y+.146),(x-.075,y+.146),
           (x-.123,y),(x-.071,y-.149),(x+.071,y-.149)]
    wing_face(s,"edge",cover,sign,h,.0019,5)
    wing_ink(s,"seam",cover+cover[:1],sign,h,.0024,.00265)
    for i in range(12):
        a=TAU*i/12
        wing_flush(s,"service",x+.091*math.cos(a),y+.124*math.sin(a),sign,h,.0041,.0033)
    wing_ink(s,"seam",[(x-.067,y+.015),(x+.066,y+.015)],sign,h,.0032,.0031)


def plane_joints(s,sign,h):
    # Layered slat tape, an inboard diamond patch and a broad pale
    # return around the tips. Leave gaps at all the moving surfaces.
    light="mask" if h>0 else "edge"
    edges=[(2.434,9.714),(2.687,9.937),(2.692,10.426),(2.426,10.211)]
    wing_face(s,light,edges,sign,h,.0025,9)
    wing_ink(s,"seam",edges+edges[:1],sign,h,.0031,.0032)
    path=[(2.757,10.06),(3.026,10.297),(3.026,10.573),(2.755,10.335)]
    wing_face(s,"edge",path,sign,h,.0026,7)
    for x1,x2 in ((2.623,3.843),(3.857,5.216),(5.23,6.57)):
        a,b=main_edges(x1),main_edges(x2)
        wing_ink(s,"edge",[(x1,a[0]+.051),(x2,b[0]+.051)],sign,h,.0067,.0034)
        wing_ink(s,"seam",[(x1,a[0]+.042),(x1,a[2]-.016)],sign,h,.0027,.0036)
        for x in line(x1+.071,x2-.012,14):
            wing_flush(s,"seam",x,main_edges(x)[0]+.08,sign,h,.0037,.0043)
    tip=[(6.561,12.998),(6.764,13.115),(6.762,13.818),(6.401,14.097)]
    wing_face(s,light,tip,sign,h,.0033,12)
    wing_ink(s,"seam",tip+tip[:1],sign,h,.003,.0042)
    for k in (.054,.141):
        edge=[]
        for x in line(5.961,6.764,25):
            edge.append((x,main_edges(x)[1]-k))
        wing_ink(s,"satin" if k<.1 else "seam",edge,sign,h,.021 if k<.1 else .003,.0038)
    if h>0:
        # Two independently laid strips around the formation panel.
        wing_face(s,"mask",[(5.274,13.645),(5.822,13.575),(5.891,13.864),
                              (5.288,13.926)],sign,h,.0029,11)
        wing_face(s,"mask",[(5.739,13.583),(6.104,13.012),(6.554,13.148),
                              (6.32,13.85),(5.91,13.856)],sign,h,.00275,11)
        a,b=(5.313,13.801),(5.819,13.731)
        wing_ink(s,"shadow",[a,b],sign,h,.023,.0043)
        wing_ink(s,"guide",[(a[0]+.009,a[1]),(b[0]-.009,b[1])],sign,h,.011,.0057)
        for i in (.245,.51,.774):
            x=lerp(a[0],b[0],i)
            y=lerp(a[1],b[1],i)
            wing_ink(s,"shadow",[(x,y-.012),(x+.003,y+.012)],sign,h,.0014,.0063)
        for i in (3.412,4.193):
            y=main_edges(i)[2]+.143
            strip=[(i-.031,y-.071),(i+.023,y-.026),(i+.023,y+.047),(i-.031,y+.003)]
            wing_face(s,"service",strip,sign,h,.0039,3)
    else:
        for x,counts,y0 in ((3.185,4,10.614),(4.445,3,11.712)):
            for i in range(counts):
                inspect_hatch(s,x,y0+.708*i,sign)
            mark=[(x-.22,y0-.171),(x+.213,y0+.171),(x+.212,y0+.329+.708*(counts-1)),
                  (x-.216,y0+.327+.708*(counts-1)),(x-.22,y0-.171)]
            wing_ink(s,"edge",mark,sign,h,.0026,.0032)
        tip=[(3.88,13.338),(3.924,13.42),(3.876,13.511),(3.837,13.418)]
        wing_face(s,"service",tip,sign,h,.0026,3)
    for x in (3.205,4.599,5.961):
        y=main_edges(x)[2]
        rear=main_edges(x)[3]
        wing_ink(s,"seam",[(x,y+.074),(x+.011,y+.266)],sign,h,.0024,.0036)
        wing_ink(s,"seam",[(x,rear-.443),(x,rear-.066)],sign,h,.0024,.0036)


def wing_finish(root):
    signs=batch(root,"wing_markings")
    lamps=batch(root,"tip_lights")
    for sign in (-1,1):
        low_vis_badge(signs,sign)
        for side in (-1,1):
            plane_joints(signs,sign,side)
            tip_lamp(lamps,sign,side)
    flush(signs)
    flush(lamps)


def skin_decor(root):
    fore_marks(root)
    wing_finish(root)


# Assembly: upper_and_lower
def upper_grating(s,z,sign,outline,bars,layer=.0032):
    # An inset grille with parallel narrow dividers over the dark opening.
    c=(sum(p[0] for p in outline)*.25,sum(p[1] for p in outline)*.25)
    edge=[(lerp(c[0],p[0],1.067),lerp(c[1],p[1],1.073)) for p in outline]
    inner=[(lerp(c[0],p[0],.919),lerp(c[1],p[1],.921)) for p in outline]
    cover_marks(s,z,sign,edge,"grey","edge",9,.0,layer,.0038)
    skin_fill(s,"groove",z,sign,outline,layer+.0013,8)
    skin_fill(s,"seal",z,sign,inner,layer+.002,8)
    a,b,c,d=inner
    for i in range(bars):
        u=(i+.5)/bars
        p=(lerp(a[0],b[0],u),lerp(a[1],b[1],u))
        q=(lerp(d[0],c[0],u),lerp(d[1],c[1],u))
        skin_edge(s,"shadow",z,sign,[p,q],.0047,layer+.0031,False,.014)
    for f in (0.,1.):
        chain=[(lerp(i[0],j[0],f),lerp(i[1],j[1],f)) for i,j in ((a,d),(b,c))]
        skin_edge(s,"grey",z,sign,chain,.0058,layer+.0038,False,.018)


def inlet_roof(s,sign):
    # Anti-reflective panels and the two narrow vents behind the lip.
    a=[(5.062,.099),(5.319,.375),(5.464,.284),(5.277,.08)]
    skin_fill(s,"mask",3,sign,a,.0024,8)
    skin_edge(s,"edge",3,sign,[(5.277,.086),(5.461,.263),(5.828,.34)],.0061,.0034)
    skin_edge(s,"seam",3,sign,[(4.939,.037),(5.828,.978)],.0038,.0021)
    strip=[(5.867,.562),(6.201,.745),(6.764,.197),(6.417,.047)]
    skin_fill(s,"mask",3,sign,strip,.0024,10)
    screen=[(6.426,.119),(6.508,.217),(6.201,.554),(6.019,.565)]
    upper_grating(s,3,sign,screen,6,.0034)
    path=[(5.693,.691),(6.076,.747),(6.849,.194),(6.852,.021)]
    skin_edge(s,"edge",3,sign,path,.011,.0032)
    broad=[(6.677,.676),(6.778,.396),(6.843,.359),(7.438,.173),
           (7.952,.197),(8.082,.471),(7.53,.777),(7.132,.712)]
    cover_marks(s,3,sign,broad,"seam","edge",11,.063,.0019,.0044)
    patch=[(7.651,.718),(7.762,.833),(8.512,.198),(8.452,.092)]
    skin_fill(s,"mask",3,sign,patch,.0039,15)
    skin_edge(s,"satin",3,sign,[(7.721,.757),(8.495,.132)],.027,.0047)
    for i in range(19):
        t=i/18.
        p=(lerp(7.756,8.443,t),lerp(.766,.175,t))
        n=skin_frame(3,sign,p)
        c=skin_uv(3,sign,p)+n*.0047
        rod(s,"seam",c-n*.002,c+n*.0006,.0047,9)
    edge=[(6.256,.16),(5.708,.075),(5.595,.175),(5.311,.178)]
    skin_edge(s,"edge",3,sign,edge,.0035,.0034)
    tab=[(5.411,.073),(5.484,.102),(5.47,.171),(5.399,.138)]
    skin_fill(s,"satin",3,sign,tab,.0041,5)
    skin_edge(s,"clay",3,sign,[(5.449,.101),(5.409,.123)],.012,.0053)


def upper_cheek(s,sign):
    # The crown widens sharply when the glazing ends. This diamond is
    # positioned by its coordinates in plan to keep all four edges straight.
    a=((5.391,.768),(5.59,.699))
    b=((5.507,.925),(5.721,.916))
    shoulder_patch(s,sign,25,a,b,.0027,"medium")
    outline_crown(s,sign,[a[0],a[1],b[1],b[0]],.0035,.0038,"seam")
    a=((5.433,.773),(5.591,.724))
    b=((5.52,.911),(5.697,.9))
    shoulder_patch(s,sign,19,a,b,.0042,"shadow")
    outline_crown(s,sign,[(5.383,.591),(5.584,.637),(5.756,.944),(5.496,.93),
                         (5.341,.895)],.0041,.0025,"mask")
    dash=[(6.453,.367),(6.476,.659),(7.098,.658),(7.077,.362)]
    cover_marks(s,0,sign,dash,"seam","edge",12,.046,.0023,.0048)
    dash=[(6.5,.382),(6.532,.626),(7.01,.62),(7.019,.384)]
    skin_fill(s,"medium",0,sign,dash,.0032,12)
    for i in range(13):
        y=6.53+.038*i
        skin_edge(s,"seam",0,sign,[(y,.391),(y+.014,.615)],.0043,.0046)
    a=[(5.877,.233),(6.241,.262),(6.397,.549),(6.285,.926),
       (5.909,.911),(5.716,.53)]
    skin_edge(s,"seam",0,sign,a,.0036,.0025,True,.019)
    stud_line(s,0,sign,[(6.381,.563),(6.251,.881),(5.968,.879)],.047,.0043,"seam")
    skin_edge(s,"edge",0,sign,[(5.865,.942),(7.714,.92),(8.29,.833)],.0056,.0021)
    for y in (7.221,7.274,7.592,8.147):
        skin_edge(s,"edge",0,sign,[(y,.031),(y+.012,.685)],.0042,.0022)
    row=[(7.741,.322),(8.248,.322),(8.457,.927),(7.966,.933)]
    skin_edge(s,"seam",0,sign,row,.0037,.0022,True)
    stud_line(s,0,sign,[(7.797,.371),(8.203,.37),(8.405,.878)],.059,.0041,"seam")
    # Black and white dorsal beacon on a small angular mounting.
    patch=[(6.735,.0),(6.811,.07),(6.891,.07),(6.937,.0)]
    skin_fill(s,"medium",0,sign,patch,.0027,6)
    patch=[(5.775,.0),(5.777,.299),(5.949,.388),(5.914,.0)]
    skin_fill(s,"mask",0,sign,patch,.0024,10)


def side_tape(s,sign):
    # A long line follows the lower crease of each intake.
    broad=[(6.181,.089),(6.687,.074),(7.339,.11),(7.613,.559),
           (7.279,.781),(6.484,.773),(6.184,.367)]
    skin_edge(s,"seam",4,sign,broad,.0041,.0024,True)
    skin_edge(s,"edge",4,sign,[(6.447,.801),(7.371,.814),(8.012,.244),(8.528,.24)],
              .0084,.0026)
    stud_line(s,4,sign,[(6.434,.745),(7.237,.749),(7.568,.567)],.073,.0042,"seam")
    for f in (.028,.051):
        skin_edge(s,"edge",4,sign,[(5.987,f),(7.756,f),(8.512,f)],.0045,.0023)
    small=[(6.874,.214),(7.106,.214),(7.14,.247),(7.12,.337),(6.878,.337)]
    cover_marks(s,4,sign,small,"seam","edge",6,.058,.0024,.0046)
    strip=[(7.749,.794),(7.985,.583),(8.517,.591),(8.532,.901),(7.892,.897)]
    skin_edge(s,"seam",4,sign,strip,.0044,.0024,True)
    stud_line(s,4,sign,[(7.903,.872),(8.494,.881)],.054,.0046,"seam")


def inlet_detail(root):
    tape=batch(root,"shoulder_panels")
    for sign in (-1,1):
        upper_cheek(tape,sign)
        inlet_roof(tape,sign)
        side_tape(tape,sign)
    z=fore_values(6.84)[2]
    p=vec((0.,6.84,z))
    rod(tape,"shadow",p,p+vec(Z)*.011,.039,24,.003)
    bead(tape,"beam",p+vec(Z)*.013,(.023,.031,.014),26,12)
    flush(tape)


def dorsal_marks(s,sign):
    guide=[(8.666,.0),(8.666,.599),(9.57,.288),(9.623,.0)]
    skin_fill(s,"satin",7,sign,guide,.0028,13)
    slash=[(8.666,.241),(8.666,.451),(9.574,.279),(9.52,.134)]
    skin_fill(s,"shadow",7,sign,slash,.0042,13)
    for y,u in ((8.838,.206),(9.1,.151),(9.37,.102)):
        skin_fill(s,"shadow",7,sign,[(y,.0),(y,u),(y+.039,u-.01),(y+.039,.0)],.0041,4)
    hatch=[(9.487,.0),(9.583,.301),(10.105,.274),(10.231,.0)]
    skin_fill(s,"medium",7,sign,hatch,.0035,14)
    skin_edge(s,"grey",7,sign,hatch,.009,.0051,True,.024)
    skin_edge(s,"edge",7,sign,[(9.598,.263),(10.074,.239)],.004,.0057)
    for y in (9.701,9.843,9.983):
        skin_edge(s,"seam",7,sign,[(y,.189),(y+.009,.239)],.0034,.0047)
    # Thin weathered surround continues into the centre service strip.
    band=[(10.071,.0),(10.167,.328),(10.516,.4),(11.441,.431),
          (11.751,.337),(11.969,.0)]
    skin_fill(s,"seam",7,sign,band,.0018,16)
    skin_edge(s,"edge",7,sign,band,.006,.0029,False,.023)
    patch=[(10.549,.0),(10.641,.181),(10.738,.207),(10.839,.016),(10.843,.0)]
    skin_fill(s,"mask",7,sign,patch,.0031,7)
    zigzag=[(10.341,.0),(10.329,.105),(10.296,.19),(10.382,.362)]
    skin_edge(s,"mask",7,sign,zigzag,.018,.0037)
    # Contrast around a dark opening in the photo reference.
    edge=[(11.395,.0),(11.454,.32),(11.734,.451),(14.586,.406),
          (14.922,.0)]
    skin_fill(s,"alloy",7,sign,edge,.002,24)
    rear=[(11.614,.0),(11.706,.203),(12.076,.209),(12.097,.0)]
    skin_fill(s,"groove",7,sign,rear,.0035,8)
    skin_edge(s,"satin",7,sign,rear,.0076,.0041,False)
    for i in range(11):
        f=.013+.017*i
        a=11.639+.388*f
        skin_edge(s,"shadow",7,sign,[(a,f),(12.056,f+.002)],.0038,.0051)
    for i in range(29):
        y=12.252+i*.081
        w=.404+.021*math.sin(i*.431)
        if i%5==0:
            skin_edge(s,"seam",7,sign,[(y,.019),(y+.046,.389)],.0038,.0033)
        else:
            skin_edge(s,"edge",7,sign,[(y,.038),(y+.046,w)],.0027,.0031)
    for v in (.451,.49):
        skin_edge(s,"edge",7,sign,[(11.758,v),(14.604,v-.014)],.0052,.0029)
    skin_edge(s,"seam",7,sign,[(14.984,.002),(15.197,.413),(15.254,.99)],.0091,.0025)
    skin_edge(s,"seam",8,sign,[(15.254,.0),(15.163,.31),(15.194,.892)],.0087,.0024)
    for j in range(6):
        u=.318+.032*j
        skin_edge(s,"satin",8,sign,[(14.527+.024*(j%3),u),(14.602,u)],.0093,.0032)
    # Slightly darker bands at the meeting edges of the two engine covers.
    for y0 in (12.566,13.851,14.774):
        skin_edge(s,"seam",7,sign,[(y0,.51),(y0+.057,.991)],.0042,.0024)
        skin_edge(s,"seam",8,sign,[(y0+.057,.0),(y0+.027,.72)],.0043,.0024)
    layout=[(8.817,.47),(8.979,.784),(9.676,.751),(10.453,.677),
            (10.45,.487),(10.268,.414),(9.846,.418),(9.636,.346)]
    skin_edge(s,"edge",7,sign,layout,.0037,.0022,True,.023)
    for y0 in (8.812,9.305,9.94):
        points=[(y0,.74),(y0+.188,.831),(y0+.174,.975)]
        skin_edge(s,"seam",7,sign,points,.004,.0023)


def shoulder_hatches(s,sign):
    cover=[(9.8,.102),(10.2,.104),(10.321,.188),(10.053,.451),
           (9.834,.439),(9.682,.245)]
    cover_marks(s,9,sign,cover,"service","medium",8,.048,.0024,.0056)
    panel0=[(9.822,.148),(10.113,.146),(10.241,.205),(10.023,.387),
            (9.918,.38),(9.743,.252)]
    skin_fill(s,"edge",9,sign,panel0,.0035,8)
    cover=[(10.769,.13),(11.041,.139),(11.11,.266),(10.862,.469),
           (10.621,.456),(10.534,.291)]
    cover_marks(s,9,sign,cover,"grey","mask" if sign>0 else "seam",8,.055,.0029,.0063)
    r=[(10.792,.205),(10.984,.216),(10.919,.31),(10.814,.381),
       (10.633,.365),(10.662,.316)]
    skin_fill(s,"grey",9,sign,r,.0049,7)
    if sign>0:
        r=[(10.819,.229),(10.941,.236),(10.779,.369),(10.654,.353)]
        upper_grating(s,9,sign,r,7,.0051)
    else:
        skin_fill(s,"shadow",9,sign,[(10.796,.197),(10.99,.204),(10.985,.286),
                  (10.792,.404),(10.598,.402),(10.622,.302)],.0051,7)
    path=[(9.23,.533),(10.263,.514),(10.627,.5),(11.213,.517),
          (11.376,.252),(11.507,.182)]
    skin_edge(s,"seam",9,sign,path,.0088,.0027)
    stud_line(s,9,sign,[(y,u+.021)for y,u in path],.056,.0041,"seam")
    for y in (8.671,9.167,11.409,12.401):
        path=[(y,.09),(y+.038,.289),(y-.036,.498)]
        skin_edge(s,"edge",9,sign,path,.0057,.0026)
    trace=[(8.867,.075),(9.433,.156),(9.532,.344),(9.361,.359),(8.912,.254)]
    skin_edge(s,"edge",9,sign,trace,.0043,.0023,True)
    for y0 in (9.433,11.257):
        chain=[(y0,.11),(y0+.043,.461),(y0-.171,.787),(y0-.281,.945)]
        skin_edge(s,"seam",8,sign,chain,.0041,.0023)
        stud_line(s,8,sign,[(y+.027,u) for y,u in chain],.071,.0042,"seam")
    points=[(11.736,.19),(12.01,.193),(11.895,.831),(11.712,.807)]
    skin_fill(s,"medium",8,sign,points,.0024,8)
    for j in range(5):
        y=11.755+j*.029
        skin_edge(s,"edge",8,sign,[(y,.221),(y-.031,.804)],.0051,.0035)


def dorsal_service(root):
    upper=batch(root,"dorsal_detail")
    for sign in (-1,1):
        dorsal_marks(upper,sign)
        shoulder_hatches(upper,sign)
    flush(upper)


def runway_edges(s,sign):
    # Fine staggered seams across the lower fuselage. Only the wheel
    # wells open on this static airframe.
    tape=[(6.239,.055),(6.367,.067),(6.497,.239),(6.413,.367),
          (6.496,.443),(6.451,.71),(6.774,.934),(8.543,.94)]
    skin_edge(s,"service",5,sign,tape,.0054,.0024)
    a=[(6.379,.081),(6.516,.231),(6.449,.354),(6.533,.443),
       (6.488,.703),(6.801,.911),(8.529,.913)]
    stud_line(s,5,sign,a,.054,.0043,"seam")
    body=[(6.481,.272),(6.527,.398),(6.509,.47),(6.567,.639),(6.571,.817),(8.536,.817)]
    skin_edge(s,"edge",5,sign,body,.0094,.0019)
    skin_edge(s,"seam",5,sign,[(6.736,.663),(8.534,.68)],.0036,.0026)
    for u in (.111,.176,.281):
        skin_edge(s,"seam",5,sign,[(6.531,u),(7.539,u+.002),(8.543,u+.011)],.004,.0022)
        stud_line(s,5,sign,[(6.501,u+.015),(8.521,u+.026)],.094,.0037,"seam")
    for y in (6.679,7.324,7.991,8.212):
        a=[(y,.083),(y+.093,.233),(y+.081,.34)]
        skin_edge(s,"seam",5,sign,a,.0038,.0022)
    skin_edge(s,"service",2,sign,[(6.521,.987),(8.544,.987)],.0051,.0023)
    skin_edge(s,"service",12,sign,[(8.544,.993),(10.919,.994),(11.252,.473)],.0051,.0023)
    skin_edge(s,"seam",12,sign,[(8.544,.43),(10.717,.43),(10.949,.761)],.0043,.0021)
    stud_line(s,12,sign,[(8.571,.462),(10.699,.462)],.066,.0041,"seam")
    for v in (.119,.198,.369,.766):
        b=well_station(4,v,True)
        skin_edge(s,"seam",11,sign,[(8.544,v),(10.815,v+.007),(b-.112,v)],.004,.0026)
        stud_line(s,11,sign,[(8.576,v+.023),(10.803,v+.03)],.081,.0037,"seam")
    path=[(10.973,.053),(10.834,.107),(10.936,.212),(10.902,.368),
          (11.08,.739),(11.239,.992)]
    skin_edge(s,"service",11,sign,path,.0056,.0022)
    for y0 in (8.789,9.128,9.789,10.51):
        a=[(y0,.103),(y0+.087,.252),(y0+.106,.405)]
        skin_edge(s,"edge",11,sign,a,.0048,.0021)
    # Lower cheek joints continue the breaks in the intake panels.
    for i in (.297,.59,.878):
        x=6.495+.484*i
        path=[(x,i),(7.881,i),(8.54,i+.01)]
        skin_edge(s,"seam",4,sign,path,.0053,.0025)
        end=10.576+.281*i
        path=[(8.544,i+.01),(9.913,i+.01),(end,i+.013)]
        skin_edge(s,"seam",10,sign,path,.0052,.0025)
        stud_line(s,10,sign,[(8.586,i+.033),(end,i+.038)],.113,.0041,"seam")
    lozenge=[(7.351,.629),(7.452,.784),(7.742,.786),(7.65,.623)]
    skin_fill(s,"edge",4,sign,lozenge,.0031,6)
    cover_marks(s,10,sign,[(9.237,.661),(9.357,.773),(9.768,.782),(9.733,.67)],
                "seam","edge",5,.051)


def lower_mesh(s,sign):
    # Paired dark diamonds on the centre keel, in diminishing sizes.
    for y,u,w,l in ((11.451,.232,.19,.179),(12.063,.177,.148,.139),(12.659,.121,.096,.104)):
        a=(y-l,u)
        b=(y,u-w)
        c=(y+l,u)
        d=(y,u+w)
        contour=[]
        for q in (a,b,c,d):
            contour.append((y+(q[0]-y)*1.14,u+(q[1]-u)*1.147))
        skin_edge(s,"seam",12,sign,contour,.0064,.0021,True)
        skin_fill(s,"groove",12,sign,[a,b,c,d],.0027,8)
        for j in range(13):
            f=(j+.51)/13
            t=1.-abs(f-.5)*2.
            u0=u+w*(2.*f-1.)
            skin_edge(s,"shadow",12,sign,[(y-.978*l*t,u0),(y+.978*l*t,u0)],.005,.0037)
    for outline in ([(11.242,.513),(11.439,.49),(11.671,.616)],
                    [(11.625,.012),(11.851,.356),(12.189,.555),(12.471,.963)],
                    [(12.331,.04),(12.672,.386),(13.047,.928)],
                    [(12.787,.013),(13.033,.485),(13.447,.605),(13.932,.96)]):
        skin_edge(s,"seam",12,sign,outline,.0051,.0024)
    for y0 in (13.32,14.16,14.51,15.089):
        a=[(y0,.031),(y0+.078,.231),(y0-.097,.502),(y0+.143,.872)]
        skin_edge(s,"seam",12,sign,a,.0046,.0024)
        a=[(y0,.976),(y0-.021,.638),(y0-.136,.456),(y0+.117,.047)]
        skin_edge(s,"service",11,sign,a,.0048,.0026)
        stud_line(s,11,sign,[(i+.039,j)for i,j in a],.062,.004,"grey")
    a=[(12.71,.06),(12.94,.322),(12.93,.952),(13.04,.988)]
    skin_edge(s,"service",11,sign,a,.005,.0025)
    for f in (.138,.793):
        skin_edge(s,"seam",11,sign,[(12.664,f),(14.591,f),(15.743,f)],.0045,.0022)
    for y0 in (12.749,13.338,14.119,14.645,15.241):
        path=[(y0,.122),(y0+.176,.461),(y0+.067,.994)]
        skin_edge(s,"seam",10,sign,path,.004,.0025)
        stud_line(s,10,sign,[(a+.036,b)for a,b in path],.063,.0043,"seam")
    for v in (.249,.838):
        skin_edge(s,"seam",10,sign,[(12.717,v),(15.592,v)],.0042,.0026)
    fair=[(14.311,.598),(14.4,.876),(15.438,.851),(15.48,.581)]
    cover_marks(s,10,sign,fair,"service",None,0,.091,.0024,.004)


def belly_finish(root):
    lower=batch(root,"belly_detail")
    for sign in (-1,1):
        runway_edges(lower,sign)
        lower_mesh(lower,sign)
    p=vec((.0,11.486,.929))
    bead(lower,"shadow",p,(.127,.193,.065),36,16)
    bead(lower,"groove",p-vec(Z)*.033,(.113,.161,.081),36,18)
    cir=[(0.111*math.cos(t),11.486+.156*math.sin(t),.891) for t in line(0.,TAU,52)[:-1]]
    conduit(lower,"seal",cir,.005,8,False,True)
    flush(lower)


def upper_and_lower(root):
    inlet_detail(root)
    dorsal_service(root)
    belly_finish(root)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Keep the golden canopy gradient and the heat spots on each paddle.
    # The leading panels and nose cap break up the metallic sheen of the spine.
    apply_finishes(root, [
        layer("dorsal", "satin", .505, .506, .395, pitch=2.03),
        layer("radome", "satin", .165, .612, .29, colour="7b858a"),
        layer("edge satin mask", "satin", .255, .541, .26, pitch=1.18),
        layer("medium darkcoat", "satin", .364, .636, .3),
        layer("pewter grey belly", "satin", .297, .642, .33),
        layer("canopy", "glass", .56, .083, coat=(.67,.058)),
        layer("hud screen", "glass", .34, .122, coat=(.48,.075)),
        layer("ceramic cover", "paint", .087, .466, .31, coat=(.22,.19)),
        layer("coaming seal groove seam", "trim", .014, .71),
        layer("carbon", "weave", .16, .726, .27, pitch=.073),
        layer("seat cloth fabric", "weave", .012, .944, .67),
        layer("harness belt", "weave", .041, .745, .54, pitch=.052),
        layer("steel alloy fastener", "alloy", .87, .441, .42),
        layer("piston", "chrome", .974, .124),
        layer("annealed", "temper", .769, .533, .575, pitch=.95),
        layer("smoke", "temper", .547, .616, .512, pitch=.95),
        layer("inside lining", "temper", .48, .758, .68),
        layer("tungsten heat", "temper", .816, .469, .55, pitch=.67),
        layer("oxide ash", "temper", .72, .591, .615),
        layer("brushed inox", "alloy", .89, .37, .54, pitch=.535),
        layer("rubber", "rubber", .0, .83, .62, colour="29292b"),
        layer("contact", "rubber", .0, .713, .8, colour="333539"),
    ])
