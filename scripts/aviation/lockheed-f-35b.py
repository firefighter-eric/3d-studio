"""Lockheed Martin F-35B Lightning II. Original exterior study.

Crewless on its landing gear. Metres from nose towards the tail plane.
Positive X is port. Parent-local pivots support a sequence of display
poses inspired by public air show photography, with no flight logic.
All geometry and markings are built here. No external artwork or CAD.
"""

L = 15.6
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


def joint(parent, key, pivot, motion, axis, travel_degrees, shift=None, sequence=None):
    obj = put(parent, key, None, pivot)
    obj.empty_display_size = .12
    obj["motion"] = motion
    obj["axis"] = list(vec(axis).normalized())
    obj["degrees"] = float(travel_degrees)
    if shift is not None:
        obj["travel"] = list(shift)
    if sequence is not None:
        obj["sequence"] = [float(x) for x in sequence]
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
    rows=[groups[0]]
    for a,b in zip(groups,groups[1:]):
        n=max(1,math.ceil(max((b[0]-a[0]).length,(b[1]-a[1]).length)/stride))
        for t in line(0.,1.,n)[1:]:
            rows.append([p.lerp(q,t) for p,q in zip(a,b)])
    return rows


def wheel_tyre(s, center, radius, width, grooves, n=128):
    # Sculpted shoulder, raised bead, recessed longitudinal treads, and a
    # lightly compressed footprint under the loaded wheel.
    x,y,z = center
    flank = ((.432,.371),(.565,.438),(.67,.485),(.765,.489),(.779,.51),(.789,.537),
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


def blush(s,key="coat",matte=1.):
    # Long wavelength variation through the pigmented coat. The field is
    # sampled in aircraft coordinates so adjacent panels share the variation.
    base=[materials[k].diffuse_color for k in s["slots"]]
    ids=[0]*len(s["pts"])
    if len(base)>1:
        for j,face in zip(s["indices"],s["faces"]):
            for i in face:
                ids[i]=j
    vals=[]
    upper=s["name"] in ("spine","shoulders","wings","tail_booms","fins")
    lower=s["name"] in ("keel","flanks")
    for j,(x,y,z) in zip(ids,s["pts"]):
        a,b,c,_=base[j]
        rough=math.sin(y*13+x*5+z*9)*math.cos(y*8-x*17)
        fade=math.sin(2.9*y-3.38*x+2.2*z)*math.cos(3.41*x-.9*z)
        w=matte*(1.+.031*fade+.019*rough+.012*math.sin(30*x+10*z+31*y))
        if upper or lower:
            # Subtle streaks on the inboard panels and the aft fairing.
            ax=abs(x)
            panel=ease(5.42,8.05,y)*(1.-ease(10.831,13.361,y))
            line1=math.sin(17.71*x+.137*y+z*6.83)
            line2=math.cos(49.53*x+.874*y+rough)
            mist=math.sin(41.827*x-3.65*y+z+fade)
            smudge=.077*line1+.042*line2+.036*mist-.041
            falloff=(1.-ease(1.01,2.176,ax))*panel
            band=1.-ease(.05,.266,abs(ax-.594+.03*rough))
            edge=1.-ease(.091,.296,abs(ax-1.452+.072*fade))
            w*=1.+falloff*(smudge-.133*band-.068*edge)
            if lower:
                w*=1.-.129*ease(8.973,12.667,y)*(1.-ease(1.,1.874,ax))
            else:
                w*=1.-.137*ease(11.394,13.185,y)*(1.-ease(.467,1.48,ax))
        vals.extend((a*w,b*w,c*w,1.))
    s["slots"]={key:0}
    s["indices"]=[0]*len(s["faces"])
    return flush(s,vals,34)


def bow_rows(y):
    # Nose through the eyebrow and the rounded spine of the intake.
    # Each row follows the chine, cheek return, keel, sill and brow.
    return spline((
        (0.,.001,2.128,.00053,2.1274,2.127,.00063,2.1286,2.129),
        (.103,.051,2.137,.023,2.077,2.066,.031,2.163,2.176),
        (.341,.159,2.158,.083,1.977,1.941,.091,2.247,2.283),
        (.784,.332,2.193,.156,1.836,1.776,.186,2.391,2.455),
        (1.196,.456,2.226,.239,1.729,1.674,.259,2.481,2.554),
        (1.437,.514,2.245,.296,1.702,1.639,.295,2.521,2.6),
        (1.669,.561,2.266,.345,1.673,1.602,.317,2.606,2.682),
        (1.977,.613,2.294,.398,1.653,1.574,.408,2.644,2.828),
        (2.454,.681,2.339,.417,1.584,1.497,.503,2.599,3.087),
        (2.851,.723,2.374,.427,1.535,1.428,.555,2.554,3.308),
        (3.278,.779,2.411,.442,1.487,1.357,.589,2.623,3.43),
        (3.55,.821,2.432,.46,1.441,1.317,.603,2.664,3.441),
        (3.948,.891,2.464,.479,1.395,1.274,.617,2.736,3.365),
        (4.183,.928,2.478,.492,1.358,1.256,.677,2.951,3.362),
        (4.358,.951,2.486,.513,1.316,1.239,.746,3.092,3.342),
        (4.557,.975,2.49,.596,1.275,1.214,.746,3.103,3.328),
        (4.705,1.001,2.493,.684,1.252,1.206,.746,3.109,3.317)),y)


def bow_rail(side,y,data=None):
    q=data if data else bow_rows(y)
    return vec((side*q[5],y,q[6]))


def nose_surface(zone,side,y,t,data=None):
    d=data if data else bow_rows(y)
    w,z,a,b,f,v,h,k=d
    if zone=="deck":
        # Above the chine the surface runs down to the upper lip.
        m=ease(1.386,2.585,y)
        n=ease(3.7,4.705,y)
        gap=w-v
        x,height=bez((v,h),(v+.338*gap,h-(h-z)*(.197+.233*m-.21*n)),
                     (w-.338*gap,z+(h-z)*(.49-.436*n)),(w,z),t)
    elif zone=="bib":
        x=a*t
        height=lerp(f,b,t*t*(.831+.169*t*t))
    elif zone=="blister":
        r=ease(.179,1.95,y)
        u=ease(3.362,4.638,y)
        drop=z-b
        x,height=bez((w,z),(w-(w-a)*(.29+.084*r)+.189*u,z-drop*.369),
                     (a+(w-a)*(.683-.312*r)-.081*u,b+drop*(.173+.122*r)),
                     (a,b),t)
        # The belly of the cheek steepens near the edge of the inlet.
        dome=math.sin(PI*min(1.,t/.809))**2
        x+=.267*(4.705-y)*ease(3.746,4.571,y)*dome
    else:
        x=v*t
        height=lerp(k,h,t*t*(.826+.174*t))
    return vec((side*x,y,height))


def spine_rows(y):
    # Central spine under the fan cover, through the back and into the arch.
    return spline((
        (4.358,3.342,3.092),(4.557,3.328,3.103),(4.705,3.317,3.109),
        (5.364,3.254,3.071),(6.11,3.19,3.02),(6.734,3.126,2.975),
        (7.881,3.017,2.875),(8.662,2.974,2.815),(9.803,2.937,2.726),
        (11.306,2.906,2.617),(12.288,2.878,2.501),(12.874,2.838,2.388),
        (13.126,2.806,2.336)),y)


def spine_point(side,y,x,data=None):
    a,b=data if data else spine_rows(y)
    t=x/.746
    d=.136+.283*ease(9.,13.,y)
    return vec((x*side,y,lerp(a,b,t*t*(1.-d+d*t*t))))


def bubble_edge(side,y,t,data=None):
    # Slightly undercut sides, with the bowed clear cover rolling into the seal.
    r=data if data else bow_rows(y)
    a,h,k=r[5:8]
    u=ease(1.669,2.387,y)
    y1=y+.348*ease(3.117,3.948,y)
    x,Y0,height=bez((0.,y1,k),((.333+.302*u)*a,y1,k),
                     ((.667+.379*u)*a,lerp(y,y1,.486),h+(k-h)*(.735-.103*u)),
                     (a,y,h),t)
    return vec((side*x,Y0,height))


def bridge(side,y,t):
    # Flush wedge between the curved transparent edge and the lift-fan lid.
    start=bubble_edge(side,3.948,t)
    end=spine_point(side,4.358,t*.746)
    a=(y-3.948)/.41
    ref=bow_rail(side,y)
    drift=ref-(bow_rail(side,3.948).lerp(bow_rail(side,4.358),a))
    return start.lerp(end,a)+drift*(t*t)


def finish_nose(s,zone,side,stations,steps):
    rows=[]
    for y in stations:
        data=bow_rows(y)
        rows.append([nose_surface(zone,side,y,t,data)for t in line(0.,1.,steps)])
    keys=["radome" if y<1.437 else "ext" for y in stations[:-1]]
    grid(s,keys,rows,reverse=(side<0)!=(zone=="bib"))


def plan_edges(x):
    if x<2.224:
        f=(x-1.872)/.352
        a=7.218+.658*f
    else:
        a=7.876+.675*(x-2.224)
    b=12.356-.243*(x-1.872)
    return a,b


def wing_shape(x,y):
    # Swept and swept-back edges. Projecting the sections down the local
    # chord keeps the thickness rolling out gently at both extremities.
    a,b=plan_edges(x)
    r=clamp((x-1.872)/3.478)
    q=clamp((y-a)/(b-a))
    f=math.sqrt(q)
    h=(.138-.094*r)*math.sin(PI*(q*.66+f*.34))**.762
    axis=2.278-.003*r+.011*math.sin(q*PI)
    axis-=(.029+.059*r)*(1-q)**4+(.074-.076*r)*q**4
    return axis,h+.0048*(.7+.3*r)


def main_rows(y):
    # Longitudinal sections outside the central spine.
    w,top,low,a,b,d,e,h,f=spline((
        (4.705,1.477,2.251,2.251,1.192,1.559,.684,1.252,1.206,.43),
        (4.799,1.526,2.258,2.244,1.238,1.436,.684,1.233,1.198,.431),
        (5.045,1.672,2.278,2.252,1.284,1.328,.684,1.223,1.185,.435),
        (5.323,1.697,2.275,2.247,1.342,1.272,.684,1.218,1.173,.451),
        (6.256,1.749,2.266,2.252,1.41,1.246,.684,1.177,1.129,.483),
        (7.041,1.793,2.268,2.252,1.47,1.236,.684,1.153,1.09,.512),
        (7.218,1.872,2.25236,2.24564,1.49,1.243,.684,1.142,1.085,.52),
        (8.136,1.872,2.388,2.151,1.542,1.267,.684,1.117,1.054,.548),
        (9.24,1.872,2.418,2.121,1.578,1.337,.698,1.101,1.026,.572),
        (10.773,1.872,2.393,2.14,1.566,1.476,.761,1.126,1.041,.59),
        (11.525,1.872,2.354,2.157,1.478,1.598,.834,1.236,1.092,.627),
        (12.356,1.872,2.20736,2.20064,1.417,1.673,.877,1.466,1.194,.676),
        (12.52,1.794,2.222,2.161,1.448,1.69,.883,1.516,1.234,.698),
        (12.887,1.678,2.244,2.109,1.448,1.711,.884,1.605,1.296,.713),
        (13.126,1.602,2.234,2.055,1.406,1.73,.877,1.662,1.332,.734)),y)
    if 7.218<=y<=12.356:
        m,t=wing_shape(1.872,y)
        top,low=m+t,m-t
    # Soft paired returns either side of the ventral centre strip. The
    # short dip before the main wheels is held in the side view.
    rise=ease(5.061,6.782,y)*(1.-ease(9.008,11.195,y))
    h+=.061*rise
    e+=.043*rise
    # In frontal hover photographs the sides splay around the elongated
    # lower panels before drawing in ahead of the exhaust covers.
    d+=.223*ease(6.266,7.122,y)*(1.-ease(10.214,11.195,y))
    c,l=spine_rows(y)
    v=ease(4.705,5.435,y)
    edge=y-.471*(1.-ease(5.045,5.875,y))+.032*ease(4.705,5.034,y)*(1.-v)
    return w,top,low,a,b,d,e,h,f,c,l,edge,v


def shoulder_roll(t,y,m,w,top,z,f):
    # Two tangent cubics run from the high centre through a soft change
    # in curvature, into the substantially flatter outboard portion.
    foot=.746+f*(w-.746)
    a=ease(4.705,10.884,y)
    tail=ease(9.893,13.126,y)
    goal=lerp(2.525,2.451,a)
    goal=lerp(goal,2.347,tail)
    if t<=.5:
        gap=foot-.746
        slope=(m-z)*3.048
        return bez((.746,z),(.746+gap*.448,z-gap*slope*.448),
                   (foot-gap*.339,goal+gap*.154),(foot,goal),t*2)
    gap=w-foot
    return bez((foot,goal),(foot+gap*.339,goal-gap*.154),
               (w-gap*.273,top+gap*lerp(.119,.014,a)),(w,top),2*t-1.)


def skin_uv(zone,side,uv,data=None):
    y,t=uv
    if zone in ("deck","blister","bib","brow"):
        return nose_surface(zone,side,y,t,data)
    if zone=="spine":
        return spine_point(side,y,.746*t,data)
    w,top,low,a,b,d,e,h,f,c,l,edge,v=data if data else main_rows(y)
    q=ease(4.705,4.972,y)
    if zone=="apron":
        x,z=shoulder_roll(t,y,c,w,top,l,f)
        Y0=lerp(y,edge,t*t*(2.-t))
        if not v==1.:
            if t<=.5:
                px,py,pz=nose_surface("deck",1,4.705,2*t)
                x=lerp(.746+(px-.746)*(w-.746)/.731,x,v)
                Y0=lerp(y,Y0,v)
                z=lerp(l+(pz-3.109)*(l-top)/.858,z,v)
            else:
                u=2*t-1.
                x=lerp(lerp(.746+(.255/.731)*(w-.746),w,u),x,v)
                Y0=lerp(lerp(y,edge,u),Y0,v)
                z=lerp(lerp(l-.616*(l-top)/.858,top,u),z,v)
    elif zone=="flank":
        # Reverse the slope at the lower turn of the inlet. From there an
        # increasingly broad return blends into the outboard wheel shoulders.
        rise=ease(5.33,8.831,y)
        x,z=bez((w,low),(w-(w-a)*(.32-.165*rise),lerp(low,b,.34)),
                (a+(w-a)*(.304+.601*rise),lerp(low,b,.853)),(a,b),t)
        if q<1.:
            x=lerp(lerp(w,a,t),x,q)
            z=lerp(lerp(low,b,t),z,q)
        light=ease(4.705,4.746,y)*(1.-q)
        x+=light*.016*t
        Y0=lerp(edge,y+.036*(1.-q),t)-.118*light*math.sin(t*PI)
    elif zone=="sole":
        x,z=bez((d,e),(d+.261*(a-d),e+.105*ease(5.655,6.857,y)*(1.-ease(9.,12.5,y))),
                (a-.243*(a-d),b-.147+.103*ease(7.8,12.9,y)),(a,b),t)
        bulge=ease(5.537,7.042,y)*(1.-ease(9.193,11.164,y))
        z+=bulge*(.067*math.sin(.5*PI*min(1.,4.31*t))**2*(1.-ease(.216,.538,t))
                   -.036*math.sin(PI*ease(.435,1.,t)))
        Y0=y+.036*(1.-q)*t
        if q<1.:
            # Lower edge of the inlet and the short run to the keel.
            v2=clamp((t-.2)*1.25)
            p=nose_surface("blister",1,4.705,1.-(12./44)*min(1.,t*5.))
            x=lerp(lerp(p.x,a,v2),x,q)
            end=p.z+(e-1.252)*(1.-ease(.0,.238,t))
            z=lerp(lerp(end,b,v2),z,q)
            Y0=y+.036*(1.-q)*v2
        x+=ease(4.705,4.746,y)*(1.-q)*.016*t
    else:
        Y0=y
        x=d*t
        z=lerp(h,e,t*t*(.831+.169*t*t))
        z+=.092*math.cos(.5*t*PI)**4*ease(5.955,7.546,y)
    return vec((x*side,Y0,z))


def nacelle_band(s,side,zone,stations,segments,t0=0.,t1=1.):
    rows=[]
    for y in stations:
        data=spine_rows(y) if zone=="spine" else main_rows(y)
        rows.append([skin_uv(zone,side,(y,t),data)for t in line(t0,t1,segments)])
    grid(s,"ext",rows,reverse=(side<0)!=(zone in ("sole","keel")))


def canopy_point(side,y,t,inner=0.,data=None):
    # Taper the glazed portion smoothly, preserving the visible width of the
    # painted sill along the shallower slope of the forward transparency.
    trim=spline(((1.669,.601),(1.91,.676),(2.151,.817),(2.454,.872),
                 (2.851,.912),(3.34,.916),(3.948,.897)),y)[0]
    v=trim*t/.889 if t<.889 else trim+(1.-trim)*(t-.889)/.111
    p=bubble_edge(side,y,v,data)
    p.x*=.9915
    if inner:
        p.x*=1.-.057*inner
        p.z-=inner*(.028+.016*(1.-t))
        p.y+=inner*(.017-.041*ease(1.71,3.882,y))
    return p


def clear_borders(t):
    # Black rebate, clear width of the canopy and rear sloping edge.
    return 1.81+.081*t*t,3.847-.033*t*t


def canopy_bounds(t):
    begin,end=clear_borders(t)
    return (1.681,1.697,begin-.019,begin,end,end+.017,3.925,3.937)


def pane_tint(p):
    # Violet at the side, honey through the forward facets.
    x,y,z=p
    f=clamp(.191+.427*ease(2.395,3.926,y)+.286*ease(.03,.584,abs(x))
            +.063*math.sin(y*6.5+x*2.892+z))
    return (lerp(.565,.274,f),lerp(.372,.114,f),lerp(.157,.217,f),1.)


def wing_surface(side,x,y,face=1):
    z,h=wing_shape(x,y)
    return vec((side*x,y,z+face*h))


def wing_join(x):
    return 11.636-.243*(x-1.872)


def wing_pivot(x):
    return 2.248+.0108*(x-2.088)


def wing_leaf(side,x,y,face):
    p=wing_surface(side,x,y,face)
    u=y-wing_join(x)
    f=ease(.024,.116,u)
    round_nose=.048*math.sqrt(clamp(1.-((u-.075)/.055)**2))
    p.z=lerp(wing_pivot(x)+face*round_nose,p.z,f)
    return p


def stabilator_edges(x):
    if x<1.783:
        a=15.465-2.813*(x-1.014)/.769
    else:
        a=12.652+1.104*(x-1.783)/1.56
    return a,15.60-.553*(x-1.014)/2.329


def stabilator(side,x,y,face=1):
    a,b=stabilator_edges(x)
    t=clamp((y-a)/(b-a))
    f=(x-1.014)/2.329
    e=clamp((b-a)/1.776)
    h=(.119-.061*f)*e*math.sin(PI*t)**.604+.004
    axis=2.079+.185*f+.021*math.sin(PI*t)-.014*t
    return vec((x*side,y,axis+face*h))


def fin_station(t):
    x=1.393+.786*t
    y1=11.502+2.072*t
    y2=13.816+1.048*t
    split=13.178+1.269*t
    z=2.398+1.962*t
    return x,y1,y2,z,split


def fin_surface(side,t,y,face=1,move=False):
    x,a,b,z,c=fin_station(t)
    u=clamp((y-a)/(b-a))
    h=(.084-.052*t)*math.sin(PI*u)**.557+.0058-.003*t
    if move:
        f=ease(.022,.117,y-c)
        h=lerp(math.sqrt(max(0.,1.-((y-c-.073)/.053)**2))*(.051-.035*t),h,f)
    z-=.0251*u*t
    return vec(((x+face*h)*side,y,z))


def cap_surface(s,key,left,right,reverse=False):
    # Follow both lips through the thickness of a panel.
    grid(s,key,[left,right],reverse=reverse,smooth=False)


def skid_end(y):
    return spline((
        (13.126,1.602,2.234,2.055,.877,1.662),
        (13.38,1.529,2.217,2.067,.891,1.712),
        (13.724,1.415,2.204,2.055,.932,1.778),
        (13.953,1.328,2.131,2.027,.952,1.847),
        (14.162,1.178,2.066,2.018,1.012,1.963),
        (14.308,1.108,2.033,2.019,1.079,2.001)),y)


def rear_cutout(side,y,t,parts=None):
    # The recess has a lined inner shell even when the two covers open.
    w,top,low,a,b,d,e,h,f,c,l,edge,v=parts if parts else main_rows(y)
    if t<=.25:
        x,z=bez((d,e),(d-.012,lerp(e,1.88,.45)),(.828,1.811),(.825,2.01),4*t)
    elif t<=.5:
        x,z=bez((.825,2.01),(.821,2.117),(.774,2.237),(.732,2.283),4*t-1)
    else:
        x,z=bez((.732,2.283),(.573,2.616),(.348,2.762),(0.,2.762),2*t-1.)
    return vec((side*x,y,z))


def boom_shape(side,y,t,surface,row=None):
    w,hi,lo,d,e=row if row else skid_end(y)
    g=main_rows(13.126)
    start=skin_uv(surface,1,(13.126,t),g)
    blend=ease(13.126,14.308,y)
    if surface=="apron":
        x1=.746
        z1=2.336
        x2=d-.131*(1.-blend)
        z2=lerp(2.336,2.039,(y-13.126)/1.182)
        x=lerp(x2,w,(start.x-x1)/(.856))
        z=lerp(z2,hi,(start.z-z1)/(-.102))
    elif surface=="flank":
        x=lerp(lerp(d,w,.529/.725),w,(start.x-1.406)/.196)
        z=lerp(1.73+(e-1.662),lo,(start.z-1.73)/.325)
    else:
        x=lerp(d,lerp(d,w,.529/.725),(start.x-.877)/.529)
        z=e+(start.z-1.662)
    if surface=="flank":
        x=lerp(x,lerp(w,lerp(d,w,.758),t),blend)
        z=lerp(z,lerp(lo,e+.013,t),blend)
    elif surface=="sole":
        x=lerp(x,lerp(d,lerp(d,w,.758),t),blend)
        z=lerp(z,e+.013*t,blend)
    else:
        z=lerp(z,lerp(z2,hi,t)+.013*math.sin(t*PI),blend)
    return vec((x*side,y,z))


def shell_return(side,y,t,offset=0.,parts=None):
    # Twin lower fairings, with a scalloped rear lip and a dark return.
    k=ease(12.527,13.126,y)
    g=parts if parts else main_rows(y)
    d=g[5]
    e=g[6]
    # Bevel the inside of the centre seam, where the sawtooth lips part.
    x=lerp(.005+(.0041+.0049*offset)*k,d-.011,t)
    v=clamp(x/d)
    original=skin_uv("keel",side,(y,v),g).z
    rise=spline(((11.212,1.074),(11.68,1.144),(12.032,1.179),
                 (12.451,1.202),(12.728,1.221),(13.12,1.295)),y)[0]
    height=lerp(rise,e-.012,.741*t*t+.259*t**4)
    z=lerp(original,height,ease(11.214,11.714,y))-.007
    ledge=.129*(1.-t)+.042*(1.-abs((t*28.)%2.-1.))
    ledge_forward=.067*(1.-abs((t*8.)%2.-1.))*(1.-ease(11.212,11.584,y))
    return vec(((x-.014*t*offset)*side,y+k*ledge+ledge_forward,z+offset*.024))


def follow_loop(s,key,upper,inside,reverse=False):
    # Wind the exposed return from the inside of a shaped panel to its face.
    a=upper[0][:-1]+[r[-1]for r in upper[:-1]]
    a+=list(reversed(upper[-1]))[:-1]+[r[0]for r in reversed(upper[1:])]
    b=inside[0][:-1]+[r[-1]for r in inside[:-1]]
    b+=list(reversed(inside[-1]))[:-1]+[r[0]for r in reversed(inside[1:])]
    grid(s,key,[b,a],True,reverse=reverse,smooth=False)


def tail_joint(root):
    return joint(root,"thrust_pose",(0.,12.688,2.016),"nozzle",X,-82.3,
                 sequence=[0.,0.,.642,0.,.953,1.,1.,1.])


def cover_sphere(a,v,r=.714):
    radius=math.sqrt(max(.0002,r*r-v*v))
    return vec((radius*math.sin(a),12.688+v,1.889+radius*math.cos(a)))


def exit_point(a,v,r):
    return vec((r*math.sin(a),12.688+v,1.889+r*math.cos(a)))


def shell_colour(v,a,w):
    shade=.123+.079*math.sin(v*12.+.49*a)
    warmth=.008*math.cos(91.*v-14*a)
    varnish=.848+.052*math.cos(a*67)+.09*math.sin(47.*w)
    patina=.9+.16*math.cos(v*16.+a*2.)
    return ((shade+warmth)*varnish*patina,.847*shade*varnish,
            (shade*.787-warmth)*varnish*(1.929-patina),1.)


def by_name(name):
    return [o for o in workshop["scene"].objects if o.get("part")==name]


def hand(obj):
    return 1 if obj.location.x>0 else -1


def shell_band(s,key,bias,v,strip):
    rows=[]
    for shift,r in strip:
        row=[]
        for a in line(0.,TAU,112)[:-1]:
            w=v+shift+bias*math.sin(a)
            row.append(cover_sphere(a,w,r))
        rows.append(row)
    grid(s,key,rows,True)


def shell_frame(a,v,r=.721):
    p=cover_sphere(a,v,r)
    n=(p-vec((0.,12.688,1.889))).normalized()
    u=vec((math.cos(a),0.,-math.sin(a)))
    return p,n,u,n.cross(u)


def lid_leading(x):
    # The shallow V at the front centre of the overhead door is visible
    # as a distinctive dip in its silhouette when it is raised.
    return spline(((0.,4.491),(.377,4.424),(.503,4.439),(.597,4.473),
                   (.683,4.583),(.723,4.78)),abs(x))[0]


def lid_point(side,x,t,lining=False):
    a=lid_leading(x)
    y=lerp(a+.017,lid_rear(x),t)
    p=spine_point(side,y,x)
    if lining:
        p.x*=.989
        p.y+=.011-.023*t
        p.z-=.044+.075*(1.-(x/.714)**2)
        rr=(p.x/.135)**2+((p.y-5.367)/.14)**2
        p.z+=.039*max(0.,1.-rr)**1.43
    return p


def aux_point(side,t,r,inside=False):
    ledge=1.-abs((r*4.)%2.-1.)
    first=6.711+.048*ledge
    last=7.986-.048*ledge
    x=lerp(.058,.673,r)
    y=lerp(first,last,t)
    if inside:
        x=.365+(x-.365)*.959
        y+=.008-.016*t
    p=spine_point(side,y,x)
    if inside:
        p.z-=.039
    return p


def radial_fan(p,r,z):
    x,y=vec(p).xy
    d=math.sqrt(x*x+(y-5.32)**2)
    return vec((x*r/d,5.32+(y-5.32)*r/d,z))


def annulus_points(radius,z,count,angle=0.):
    return [vec((radius*math.cos(angle+TAU*j/count),
                 5.32+radius*math.sin(angle+TAU*j/count),z))for j in range(count)]


def lid_rear(x):
    return 6.124-.239*ease(.398,.482,abs(x))+.064*ease(.535,.711,abs(x))


def underside_point(side,rear,u,t,inner=0.):
    lower=.339 if rear else .047
    lip=1.-abs((4.*u)%2.-1.)
    a,b=(6.682+.045*lip,10.172-.042*lip) if rear else (4.819+.077*lip,6.221-.104*lip)
    y=lerp(a,b,t)+(.009-.018*t)*inner
    x=lerp(lower+.014,.983,u)+.009*inner*(1.-2.*u)
    p=skin_uv("keel",side,(y,x))
    p.z+=(.032+.018*math.sin(u*PI))*inner
    return p


def landing_light(s,p,n,r,bright=True):
    n=vec(n).normalized()
    p=vec(p)
    u,v,d=basis(n,X)
    block(s,"cast",p-n*.009,(2.39*r,2.39*r,1.049*r),.008,n,u)
    rod(s,"black",p,p+n*(.597*r),r*1.112,48,.003)
    revolve(s,["steel","silver","chrome","silver","chrome","visor"],
            p,n,[(.47*r,r),(.516*r,1.086*r),(.617*r,1.083*r),(.673*r,1.053*r),
                 (.70*r,.96*r),(.673*r,.898*r),(.588*r,.893*r)],56,False)
    for i in range(10):
        t=i*PI/5
        a=u*math.cos(t)+v*math.sin(t)
        block(s,"landing",p+a*(r*.581)+n*(r*.63),
              (r*.487,r*.279,r*.098),r*.032,n,a,2)
    bead(s,"aqua" if bright else "landing",p+n*(r*.632),
         (.88*r,.88*r,.201*r),48,14,n)
    for i in (-1,1):
        for j in (-1,1):
            bright_bolt(s,p+(u*i+v*j)*r*.955+n*r*.436,n,r*.076,"silver","char")


def ring_spring(s,a,b,radius,wire,count):
    p=vec(a)
    axis=vec(b)-p
    u,v,d=basis(axis)
    path=[]
    for t in line(0.,1.,13*count):
        a=TAU*t*count
        path.append(p+t*axis+radius*(u*math.cos(a)+v*math.sin(a)))
    conduit(s,"silver",path,wire,7)


def vent_bounds(x):
    u=(3.066-x)/.486
    return 9.253+.295*u,10.223+.161*u


def signed_skin(zone,side):
    if zone in ("sole","keel","bib","lower","service","wing","flaperon",
                "stab","fin","control","shield","lower_plate"):
        return side
    return -side


def colour_point(zone,side,uv):
    u,v=uv
    if zone=="side":
        if u>=13.126:
            return boom_shape(side,u,v,"flank")
        return skin_uv("flank",side,uv)
    if zone=="canopy":
        return canopy_point(side,u,v)
    if zone=="bridge":
        return bridge(side,u,v)
    if zone=="aux":
        return aux_point(side,u,v)
    if zone=="fan_roof":
        return lid_point(side,v*.711,u)
    if zone=="lower":
        return skin_uv("keel",side,(lerp(4.871,6.152,u),lerp(.132,.983,v)))
    if zone=="lower_plate":
        return underside_point(side,False,v,u)
    if zone=="upper_label":
        y,a,b=spline(((0.,4.759,.201,.291),(.212,4.842,.218,.302),
                      (.414,4.94,.235,.314),(.637,5.073,.263,.327),
                      (.846,5.204,.287,.349),(1.,5.294,.309,.368)),u)
        return skin_uv("flank",side,(y,lerp(a,b,v)))
    if zone=="lower_label":
        y,a,b=spline(((0.,4.791,.685,.787),(.138,4.843,.601,.684),
                      (.278,4.912,.539,.613),(.459,4.989,.482,.551),
                      (.658,5.102,.435,.503),(.874,5.218,.397,.459),
                      (1.,5.294,.368,.427)),u)
        return skin_uv("flank",side,(y,lerp(a,b,v)))
    if zone=="service":
        return underside_point(side,True,v,u)
    if zone in ("shield","shield_back"):
        # Invert the shallow rear scallop before adding a straight stencil.
        y=u
        dy=.129*(1.-v)+.042*(1.-abs((v*28.)%2.-1.))
        for j in range(6):
            y=u-ease(12.527,13.126,y)*dy
        return shell_return(side,y,v,1. if zone=="shield_back" else 0.)
    if zone in ("fin","fin_inside","control","control_inside"):
        outward=zone in ("fin","control")
        return fin_surface(side,v,u,1 if outward else -1,zone in ("control","control_inside"))
    if zone in ("wing","wing_under"):
        return wing_surface(side,u,v,1 if zone=="wing" else -1)
    if zone in ("flaperon","flaperon_under"):
        return wing_leaf(side,u,v,1 if zone=="flaperon" else -1)
    if zone in ("stab","stab_under"):
        return stabilator(side,u,v,1 if zone=="stab" else -1)
    if zone=="ramp":
        return skin_uv("apron",side,uv)if u>=4.705 else nose_surface("deck",side,u,2*v)
    return skin_uv(zone,side,uv)


def colour_frame(zone,side,uv):
    y,t=uv
    du=.0006
    a=colour_point(zone,side,(y-du,t))
    b=colour_point(zone,side,(y+du,t))
    c=colour_point(zone,side,(y,t-du))
    d=colour_point(zone,side,(y,t+du))
    return (b-a).cross(d-c).normalized()*signed_skin(zone,side)


def surface_path(zone,side,uv,step,closed):
    vertices=[]
    path=list(uv)
    if closed:
        path.append(path[0])
    for a,b in zip(path,path[1:]):
        n=max(1,math.ceil((colour_point(zone,side,b)-colour_point(zone,side,a)).length/step))
        vertices.extend((lerp(a[0],b[0],j/n),lerp(a[1],b[1],j/n))for j in range(n))
    if not closed:
        vertices.append(uv[-1])
    return vertices


def contour(s,key,zone,side,uv,width=.005,depth=.0017,closed=False,step=.038):
    # A centreline on the underlying patch, with a physically measured width.
    # Corners, clipped ends and edge returns stay in the local tangent plane.
    nodes=surface_path(zone,side,uv,step,closed)
    points=[colour_point(zone,side,p)for p in nodes]
    upper=[]
    lower=[]
    for i,p in enumerate(points):
        n=colour_frame(zone,side,nodes[i])
        q=points[i-1]if i>0 or closed else p
        r=points[(i+1)%len(points)]if i+1<len(points)or closed else p
        a=(p-q).cross(n).normalized()
        b=(r-p).cross(n).normalized()
        m=(a+b).normalized()
        shift=m*(width*.5/max(.63,m.dot(a),m.dot(b)))
        upper.append([p+n*depth-shift,p+n*depth+shift])
        lower.append([p-n*.0008-shift,p-n*.0008+shift])
    if closed:
        upper.append(upper[0])
        lower.append(lower[0])
    grid(s,key,upper)
    for i in (0,1):
        grid(s,key,[[q[i]for q in row]for row in (lower,upper)],reverse=i==0)
    if not closed:
        for i in (0,-1):
            grid(s,key,[lower[i],upper[i]],reverse=i!=0)


def infill(s,key,zone,side,uv,depth=.0016,levels=4,step=.032):
    # Convex patches tessellated radially along a curved surface.
    center=(sum(p[0]for p in uv)/len(uv),sum(p[1]for p in uv)/len(uv))
    edge=surface_path(zone,side,uv,step,True)
    sense=(uv[0][0]-center[0])*(uv[1][1]-center[1])-(uv[0][1]-center[1])*(uv[1][0]-center[0])
    flip=sense*signed_skin(zone,side)<0.
    points=[colour_point(zone,side,center)+depth*colour_frame(zone,side,center)]
    faces=[]
    base=[]
    m=len(edge)
    for k in range(1,levels+1):
        f=k/levels
        for j,p in enumerate(edge):
            t=(lerp(center[0],p[0],f),lerp(center[1],p[1],f))
            normal=colour_frame(zone,side,t)
            q=colour_point(zone,side,t)
            points.append(q+normal*depth)
            if k==levels:
                base.append(q-normal*.00072)
            a=1+(k-1)*m+j
            b=1+(k-1)*m+(j+1)%m
            faces.append((0,a,b)if k==1 else (a-m,a,b,b-m))
    mesh(s,key,points,faces,True,flip)
    grid(s,key,[base,points[-m:]],True,reverse=flip)


def row_studs(s,key,zone,side,uv,r=.0038,gap=.076,closed=False):
    path=list(uv)
    if closed:
        path.append(uv[0])
    for a,b in zip(path,path[1:]):
        count=int(round((colour_point(zone,side,a)-colour_point(zone,side,b)).length/gap))
        for j in range(count):
            f=(j+.5)/count
            t=(lerp(a[0],b[0],f),lerp(a[1],b[1],f))
            normal=colour_frame(zone,side,t)
            q=colour_point(zone,side,t)
            u,v,n=basis(normal)
            pts=[q+r*(u*math.cos(g)+v*math.sin(g))for g in line(0.,TAU,9)[:-1]]
            lip=[p+n*.00161 for p in pts]
            grid(s,key,[[p-n*.0006 for p in pts],lip],True)
            plate(s,key,lip)


def label_box(y,t,w,h,side=1,skew=0.,slip=0.):
    # Lower left, lower right, upper right and upper left in reading order.
    return [(y+u*w*side+v*slip,t+v*h+u*skew)
            for u,v in ((-.5,.5),(.5,.5),(.5,-.5),(-.5,-.5))]


def stamp_pos(bounds,x,y):
    a,b,c,d=bounds
    return tuple(lerp(lerp(a[i],b[i],x),lerp(d[i],c[i],x),y)for i in (0,1))


def glyph_set():
    # Stroked angular capitals, hand drawn on a six-by-nine grid. The narrow
    # counters and clipped corners are kept as geometry at any viewing angle.
    return {
        "A":"003960 1454","B":"00094968554505 4564614000","C":"6759190801105062",
        "D":"00094967624000","E":"69090060 0555","F":"000969 0555",
        "G":"68591907021050616434","H":"0009 6069 0464","I":"1019","J":"196961501002",
        "K":"0900 0369 2460","L":"090060","M":"00091934596960","N":"00096069",
        "O":"190802105061685919","P":"00095968655404","Q":"190802105061685919 3360",
        "R":"00095968655404 3460","S":"675919080515546361501002",
        "T":"0969 3930","U":"090110506169","V":"093069","W":"0910355069",
        "X":"0960 0069","Y":"093569 3530","Z":"09690060",
        "0":"190802105061685919","1":"17293930","2":"0719596866030060",
        "3":"07195968655425 546461501002","4":"50590363","5":"690905556461501002",
        "6":"6859190701105061645505","7":"09696720","8":"150608195968665515041050616455",
        "9":"0110506168591908041565","-":"1454",".":"2021",":":"2223 2627","/":"0069"}


def lettering(s,key,zone,side,bounds,text_value,stroke=.139,depth=.0036):
    # Fit an inscription to a bilinear patch, so words follow the slight
    # conicity of the chine and the slope of each warning field.
    font=glyph_set()
    p0,p1,p2,p3=[colour_point(zone,side,t)for t in bounds]
    n=colour_frame(zone,side,stamp_pos(bounds,.5,.5))
    h=.5*((p3-p0).length+(p2-p1).length)
    w=.5*((p1-p0).length+(p2-p3).length)
    reverse=(p1-p0).cross(p3-p0).dot(n)<0
    cursor=0.
    offsets=[]
    for ch in text_value:
        offsets.append(cursor)
        cursor+=4.5 if ch in " .I:" else 8.654
    width=max(1.,cursor-2.654)
    for ch,origin in zip(text_value,offsets):
        for path in font.get(ch,"").split():
            centers=[((origin+int(path[j]))*w/width,int(path[j+1])*h/9)
                     for j in range(0,len(path),2)]
            rows=[]
            for segment in strokes(centers,h*.5*stroke,.018):
                row=[]
                for v in segment:
                    uv=stamp_pos(bounds,v.x/w,v.y/h)
                    p=colour_point(zone,side,uv)
                    row.append(p+n*depth)
                rows.append(row)
            grid(s,key,rows,reverse=reverse)
            tape_return(s,key,rows,n*(depth+.00056),reverse,centers[0]==centers[-1])


def sealed_edge(s,zone,side,path,width=.035,closed=True,tone="lateral",face="panel",seam=.005):
    # The pale perimeter of an access cover is separate from the dark inset.
    contour(s,tone,zone,side,path,width,.0017,closed,.041)
    contour(s,face,zone,side,path,seam,.00287,closed,.03)


def turn_lock(s,zone,side,uv,angle,r=.021):
    # Asymmetric crescent of a recessed turn fastener with one white pip.
    p=colour_point(zone,side,uv)
    n=colour_frame(zone,side,uv)
    u,v,n=basis(n,Y)
    c=math.cos(angle)*u+math.sin(angle)*v
    revolve(s,["panel","line","line","grey","panel"],p,n,
            [(-.001,r),(.002,r),(.00239,.811*r),(.00125,.732*r),
             (.003,.476*r),(.0031,.178*r)],20)
    rows=[]
    for a in line(-1.276,1.188,16):
        d=u*math.cos(a+angle)+v*math.sin(a+angle)
        b=.981-.127*abs(a)
        rows.append([p+n*.0036+d*(.451*r),p+n*.0036+d*(b*r)])
    grid(s,"white",rows)
    bead(s,"header",p+n*.0032+c*.188*r,.178*r,11,5,n)


def stencil_finish(s,fade=.22):
    # In worn areas the sealant is closer to the surrounding grey.
    base=materials["ext"].diffuse_color
    lookup=[materials[k].diffuse_color for k in s["slots"]]
    wear=[]
    for x,y,z in s["pts"]:
        long=.27*math.sin(3.47*x+6.619*y+2.715*z)
        fine=.17*math.cos(53.223*x+13.818*y+17.219*z)
        marks=.35*math.cos(x*14.711+5.712*y-3.114*z)
        wear.append(clamp(fade*(1.+long+marks+fine),.0,.855))
    colors=[]
    for key,face in zip(s["indices"],s["faces"]):
        rgb=lookup[key]
        for i in face:
            t=wear[i]
            colors.extend((lerp(rgb[0],base[0],t),lerp(rgb[1],base[1],t),
                           lerp(rgb[2],base[2],t),1.))
    s["indices"]=[0]*len(s["faces"])
    s["slots"]={"mark":0}
    return flush(s,colors,39,"CORNER")


def sweep_box(x,y,slope,width,height,sign):
    # Corners for markings oblique to the chord.
    m=math.sqrt(1.+slope*slope)
    u=.5*width*sign/m
    v=.5*height/m
    return [(x+i*u-j*v*slope,y+i*u*slope+j*v)
            for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]


def edge_veil(s,zone,side,strips,sections):
    # Each section is a list of transverse UV points on the actual surface.
    rows=[]
    bases=[]
    for section in sections:
        row=[]
        base=[]
        for a,b,h in section:
            p=colour_point(zone,side,(a,b))
            n=colour_frame(zone,side,(a,b))
            row.append(p+h*n)
            base.append(p-.0008*n)
        rows.append(row)
        bases.append(base)
    n=colour_frame(zone,side,sections[0][0][:2])
    reverse=(rows[0][1]-rows[0][0]).cross(rows[1][0]-rows[0][0]).dot(n)<0
    grid(s,strips*(len(rows)-1),rows,reverse=reverse)
    follow_loop(s,"grey",rows,bases,reverse)


# Assembly: airframe
def colours(root):
    # The first British aircraft wore the lighter, contrasting seal borders.
    material("coat","696E75",.313,.417,paint=True)
    material("satin","807C72",.759,.349,paint=True)
    material("mark","918F95",.156,.513,paint=True)
    material("tinted","BF8B85",.407,.109,.365,paint=True)
    for key,color in (
        ("veil","9DA1A6"),("cap","919297"),("belt","77797D"),("lid","74767A"),
        ("light","A9ABB2"),("cloud","A3A4AD"),("wing","7E8185"),("lateral","777B80"),
        ("grey","595B61"),("fog","81858E"),("dark","414349"),("groove","292B30"),
        ("seal","2B2F34"),("slot","101216"),("flare","D3D4C9"),("bronzed","988375"),
        ("panel","55585E"),("strip","B9C090"),("leaf","6FB75E"),("grain","727962"),
        ("ext","63656B"),("ext2","66696F"),("subtle","73767B"),("deep","57595E"),
        ("film","85888D"),("line","3A3D42"),("shadow","34363B"),("letter","A6A9AE"),
        ("header","BABDC2"),("inside_lid","E1DFD9"),("inner_frame","BEBEB7"),
        ("cable","131618"),("console","1A272D"),("bezel","344247"),("glove","4A5357"),
        ("olive","615F42"),("foam","302F29"),("fabric","484A3F"),("strap","989272"),
        ("cream","D1C6A5"),("coal","252F38"),("jade","2B594F"),("plum","714238"),
        ("ink","131A22"),("white","EEECE2"),("scarlet","B12025"),("amber","E1A23B"),
        ("tyre_stamp","5E554B"),("cast","CBD0C9"),("primer","999E91"),("hub","DCDBD4")):
        material(key,color,.122,.52)
    for key,color,metal,rough in (
        ("radome","696B72",.198,.463),("slate","65696F",.312,.426),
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
    material("opal","CBB9A0",.929,.133)
    material("window","655465",.838,.095)
    material("camera","282126",.677,.118)
    material("optical","9F98BD",.721,.139,paint=True)
    material("cool","487075",.808,.176)
    material("hilite","C4CCC8",.429,.247)
    material("muff","736254",.725,.326)
    material("liner","BFAC93",.35,.537)
    material("black","1E2226",.158,.533)


def forward_body(root):
    s=batch(root,"forebody")
    shoulder=batch(root,"cheek")
    for side in (1,-1):
        stations=intervals([0.,.103,.784,1.196,1.437,1.669],.026)
        finish_nose(s,"brow",side,stations,23)
        finish_nose(s,"deck",side,stations+intervals(
            [1.669,1.977,2.851,3.948,4.358,4.705],.027)[1:],22)
        finish_nose(shoulder,"blister",side,stations+intervals(
            [1.669,1.977,2.851,3.948,4.358,4.705],.035)[1:],44)
        finish_nose(shoulder,"bib",side,stations+line(1.669,1.977,12)[1:],19)
        finish_nose(shoulder,"bib",side,line(4.358,4.705,16),22)
        # The canopy surround continues behind the slant of the moving lock.
        grid(s,"ext",[[bridge(side,y,t)for t in line(0.,1.,40)]
                      for y in line(3.948,4.358,18)],reverse=side<0)
        tip=[nose_surface(zone,side,0.,t)for zone,t in
             (("brow",0.),("brow",1.),("deck",1.),("bib",1.),("bib",0.))]
        plate(s,"radome",tip,side>0)
    blush(s)
    blush(shoulder)


def fuselage(root):
    deck=batch(root,"shoulders")
    skin=batch(root,"flanks")
    cowl=batch(root,"spine")
    keel=batch(root,"keel")
    knots=[4.705,4.746,4.799,4.972,5.045,5.323,5.875,6.256,7.041,7.218,
           7.233,7.286,8.136,9.24,10.773,11.525,12.317,12.356,12.52,12.887,13.126]
    stations=intervals(knots,.041)
    stations=[s for s in stations if s>4.972 or s==4.705]
    stations[1:1]=intervals([4.705,4.746,4.799,4.972],.01)[1:]
    for side in (1,-1):
        nacelle_band(deck,side,"apron",stations,44)
        nacelle_band(skin,side,"flank",stations,30)
        nacelle_band(skin,side,"sole",stations,25)
        for a,b in ((4.705,7.218),(12.356,13.126)):
            rows=[]
            for y in stations:
                if not a<=y<=b:
                    continue
                m=main_rows(y)
                p=skin_uv("apron",side,(y,1.),m)
                q=skin_uv("flank",side,(y,0.),m)
                depth=max(.0002,p.z-q.z)
                if y==4.705:
                    p.z+=.000054
                    q.z-=.000054
                rows.append([p.lerp(q,t)+vec((side*.127*depth*math.sin(PI*t),0.,0.))
                             for t in line(0.,1.,5)])
            grid(skin,"ext",rows,reverse=side<0)
        # Door apertures are actual openings in the skins.
        for left,right in ((4.358,4.417),(6.149,6.688),(8.011,13.126)):
            nacelle_band(cowl,side,"spine",intervals([left,right],.039),32)
        for left,right,t0,t1 in ((4.417,6.149,.969,1.),(6.688,8.011,0.,.061),
                                 (6.688,8.011,.925,1.)):
            nacelle_band(cowl,side,"spine",line(left,right,46),4,t0,t1)
        for left,right in ((4.705,4.762),(6.266,6.65),(10.218,11.195)):
            nacelle_band(keel,side,"keel",intervals([left,right],.029),30)
        nacelle_band(keel,side,"keel",line(6.65,10.218,100),11,0.,.339)
        nacelle_band(keel,side,"keel",line(4.762,6.266,47),5,0.,.047)
    for obj in (deck,skin,cowl,keel):
        blush(obj)


def intake_lip(side):
    # Trace the opening on the original four surfaces, right around to
    # the return on the rising cheek. The dark cavity begins inside this lip.
    chain=[skin_uv("apron",side,(4.705,t))for t in line(.5,1.,22)[:-1]]
    chain.extend(skin_uv("flank",side,(4.705,t))for t in line(0.,1.,30)[:-1])
    chain.extend(skin_uv("sole",side,(4.705,t))for t in line(1.,.2,20)[:-1])
    chain.extend(nose_surface("blister",side,4.705,t/44.)for t in range(32,0,-1))
    return chain


def intakes(root):
    tunnel=batch(root,"inlets")
    for side in (1,-1):
        wall=intake_lip(side)
        c=vec((side*1.069,4.705,1.967))
        rows=[wall]
        for gap,pull in ((.0021,.0035),(.0051,.0057),(.012,.0092),(.019,.0147),(.027,.023),(.029,.028)):
            rows.append([vec((x-side*.005*gap,y+pull,z))+
                         vec((c.x-x,0.,c.z-z)).normalized()*gap for x,y,z in wall])
        lip_keys=[]
        for k in ("ext2","ext2","ext","ext","grey","grey"):
            lip_keys.extend("dark" if 52<=i<72 else k for i in range(len(wall)))
        grid(tunnel,lip_keys,rows,True,reverse=side>0)
        rows=[rows[-1]]
        for t in line(0.,1.,38)[1:]:
            row=[]
            for x,y,z in rows[0]:
                f=ease(0.,1.,t)
                width=1.-.224*ease(0.,.53,t)-.248*t
                shift=(.067*ease(.02,.44,t)+.045*t)*side
                row.append((c.x+(x-c.x)*width+shift,lerp(y,5.996,t)+.125*f*(1-t),
                            c.z+(z-c.z)*(1.-.274*f)-.083*t))
            rows.append(row)
        lining_keys=[]
        tones=("ext2","grey","panel","dark","shadow","groove","black")
        for j,k in enumerate(["dark"]*3+["shadow"]*9+["black"]*7+["slot"]*19):
            for i in range(len(wall)):
                offset=max(0,78-i,i-97)
                lining_keys.append(tones[(j+offset)//2]if j+offset<14 and i>68 else k)
        grid(tunnel,lining_keys,rows,True,reverse=side>0)
        plate(tunnel,"slot",rows[-1],side>0)
    painted_surface(tunnel)


def hood(root):
    hinge=joint(root,"windscreen",(0.,1.65,2.656),"canopy",X,25.2,(0.,-.069,.096),
                sequence=[0.,0.,.153,1.,.248,1.,.407,0.,1.,0.])
    frame=batch(hinge,"canopy_frame")
    film=batch(hinge,"canopy_glass")
    tint=[]
    for side in (-1,1):
        groups=[(0.,.889,42),(.889,.907,3),(.907,.971,5),(.971,1.,3)]
        for low,high,count in groups:
            turns=line(low,high,count)
            for j,steps in enumerate([2,7,2,74,2,4,2]):
                clear=(high==.889 and j==3)
                obj=film if clear else frame
                rows=[]
                inner=[]
                for n in line(0.,1.,steps):
                    row=[]
                    backing=[]
                    for t in turns:
                        a=canopy_bounds(t)
                        y=lerp(a[j],a[j+1],n)
                        profile=bow_rows(y)
                        p=canopy_point(side,y,t,0.,profile)
                        if clear:
                            tint.extend(pane_tint(p))
                        else:
                            backing.append(canopy_point(side,y,t,1.,profile))
                        row.append(p)
                    rows.append(row)
                    if backing:
                        inner.append(backing)
                if clear:
                    grid(obj,"tinted",rows,reverse=side<0)
                    continue
                k="ext2"
                if j in (2,4) or low==.889:
                    k="groove"
                elif j in (0,6)or high==1.:
                    k="deep"
                grid(obj,k,rows,reverse=side<0)
                grid(obj,"coal",inner,reverse=side>0)
                for index in (0,-1):
                    cap=(j==0 and index==0) or (j==6 and index==-1)
                    cap=cap or (high==.889 and ((j==2 and index==-1)or(j==4 and index==0)))
                    if cap:
                        grid(obj,"seal",[rows[index],inner[index]],reverse=(side<0)!=(index==0))
                if low==.889 and j==3:
                    grid(obj,"seal",[[r[0]for r in rows],[r[0]for r in inner]],reverse=side<0)
                if high==1.:
                    grid(obj,"seal",[[r[-1]for r in rows],[r[-1]for r in inner]],reverse=side>0)
    flush(film,tint)
    painted_surface(frame)


def chord_rows(s,side,xs,origin,through,lt,rt):
    left=[]
    right=[]
    inner=[]
    outer=[]
    for face in (1,-1):
        rows=[]
        reverse=(face<0)!=(side<0)
        for x in xs:
            a,b=plan_edges(x)
            c=wing_join(x)
            if origin=="aft":
                a=c+.024
            if through=="joint":
                b=c-.032
            if face<0 and origin in ("forevent","aftvent"):
                if origin=="forevent":
                    b=vent_bounds(x)[0]
                else:
                    a=vent_bounds(x)[1]
            if face<0 and origin in ("frontwell","backwell"):
                if origin=="frontwell":
                    b=8.851
                else:
                    a=10.728
            if face>0 and origin in ("backwell","aftvent"):
                # Upper skin for both underside spans is laid in one pass.
                break
            segments=84 if origin!="aft" else 32
            if face<0 and origin in ("frontwell","forevent"):
                segments=35
            elif face<0 and origin in ("backwell","aftvent"):
                segments=21
            row=[]
            for j in range(segments+1):
                v=j/segments
                t=.5-.5*math.cos(v*PI)
                y=lerp(a,b,t)
                p=wing_leaf(side,x,y,face)if origin=="aft" else wing_surface(side,x,y,face)
                row.append(p)
            rows.append(row)
        if rows:
            grid(s,"ext",rows,reverse=not reverse)
            left.append([r[0]for r in rows])
            right.append([r[-1]for r in rows])
            inner.append(rows[0])
            outer.append(rows[-1])
    if origin in ("frontwell","backwell","forevent","aftvent"):
        for j in (0,-1):
            if (origin in ("frontwell","forevent"))==(j==0):
                path=[[wing_surface(side,x,plan_edges(x)[j] if j==0 or through!="joint"
                                     else wing_join(x)-.032,face)for x in xs]for face in (1,-1)]
                cap_surface(s,"ext",path[0],path[1],(side<0)!=(j==0))
        if lt or rt:
            # Only the short face next to the flap is exposed.
            for sign,x in ((-1,xs[0]),(1,xs[-1])):
                if (sign<0 and not lt)or(sign>0 and not rt):
                    continue
                a,b=wing_join(x)-.032,plan_edges(x)[1]
                g=[[wing_surface(side,x,y,k)for y in line(a,b,28)]for k in (1,-1)]
                cap_surface(s,"deep",g[0],g[1],(sign>0)!=(side<0))
        return
    cap_surface(s,"ext",left[0],left[1],side>0)
    cap_surface(s,"ext",right[0],right[1],side<0)
    if lt:
        cap_surface(s,"deep",inner[0],inner[1],side<0)
    if rt:
        cap_surface(s,"ext2",outer[0],outer[1],side>0)


def wings(root):
    fixed=batch(root,"wings")
    for side in (1,-1):
        chord_rows(fixed,side,line(1.872,1.916,4),"root","edge",False,False)
        for a,b,c,n,rt in ((1.916,2.063,"edge",9,True),(2.063,2.224,"joint",11,False),
                           (2.224,2.531,"joint",14,False)):
            for region in ("frontwell","backwell"):
                chord_rows(fixed,side,line(a,b,n),region,c,False,rt and region=="frontwell")
        chord_rows(fixed,side,line(2.531,2.58,4),"root","joint",False,False)
        for region in ("forevent","aftvent"):
            chord_rows(fixed,side,line(2.58,3.066,20),region,"joint",False,False)
        chord_rows(fixed,side,line(3.066,4.846,58),"main","joint",False,False)
        chord_rows(fixed,side,line(4.846,5.35,24),"tip","edge",False,True)
        x=4.846
        a,b=wing_join(x)-.032,plan_edges(x)[1]
        lips=[[wing_surface(side,x,y,k)for y in line(a,b,28)]for k in (1,-1)]
        cap_surface(fixed,"deep",lips[0],lips[1],side<0)
        x=2.091
        axle=joint(root,"flap_hinge",(x*side,wing_join(x),wing_pivot(x)),
                   "flap",(1.,-.243*side,.0108*side),-21.45,
                   sequence=[0.,0.,.411,0.,.837,1.,1.,1.])
        flap=batch(axle,"flaperons")
        chord_rows(flap,side,line(2.091,4.819,68),"aft","edge",True,True)
        blush(flap)
    blush(fixed)


def stabilators(root):
    for side in (1,-1):
        shaft=joint(root,"tail_socket",(1.602*side,13.824,2.142),"elevator",X,-21.77,
                    sequence=[0.,0.,.472,0.,.92,1.,1.,1.])
        body=batch(shaft,"tailplanes")
        xs=line(1.014,1.783,34)+line(1.783,3.343,58)[1:]
        section=[]
        for face in (1,-1):
            rows=[]
            for x in xs:
                a,b=stabilator_edges(x)
                row=[]
                for t in line(0.,PI,72):
                    y=a+.5*(b-a)*(1.-math.cos(t))
                    row.append(stabilator(side,x,y,face))
                rows.append(row)
            grid(body,"ext",rows,reverse=(face>0)==(side>0))
            section.append(rows)
        for j in (0,-1):
            upper,lower=section
            cap_surface(body,"ext2",[row[j]for row in upper],[row[j]for row in lower],
                        (j==0)==(side>0))
            cap_surface(body,"ext",upper[j],lower[j],(j==-1)==(side>0))
        blush(body)
        stud=batch(shaft,"tail_bearings")
        rod(stud,"steel",(1.429*side,13.824,2.142),(1.571*side,13.824,2.142),.046,42,.004)
        rod(stud,"grey",(1.433*side,13.824,2.142),(1.453*side,13.824,2.142),.068,42,.006)
        flush(stud)


def fin_laminate(s,side,section):
    parts=[]
    for face in (1,-1):
        rows=[]
        if section=="static":
            stations=intervals([-.14,0.,.04,.336,.773,.942,1.],.0146)
        else:
            stations=line(.054,.997,65)
        for t in stations:
            x,a,b,z,c=fin_station(t)
            move=section=="rudder"
            if move:
                a=c+.022
            else:
                b=c-.014
            row=[]
            for u in line(0.,PI,54):
                y=lerp(a,b,.5-.5*math.cos(u))
                row.append(fin_surface(side,t,y,face,move))
            rows.append(row)
        parts.append(rows)
        grid(s,"ext2",rows,reverse=(face<0)!=(side<0))
    a,b=parts
    for j in (0,-1):
        cap_surface(s,"subtle",a[j],b[j],(j==0)==(side>0))
        cap_surface(s,"ext",[row[j]for row in a],[row[j]for row in b],(j==0)!=(side>0))


def fins(root):
    fore=batch(root,"fins")
    for side in (1,-1):
        fin_laminate(fore,side,"static")
        axis=(.786*side,1.269,1.951)
        pivot=joint(root,"direction_hinge",(1.393*side,13.178,2.398),
                    "rudder",axis,-side*9.7,shift=(.01012*side,.01636,.0252),
                    sequence=[0.,0.,.399,0.,.688,1.,.919,.63,1.,.63])
        blade=batch(pivot,"rudders")
        fin_laminate(blade,side,"rudder")
        blush(blade)
    blush(fore)


def airframe(root):
    colours(root)
    forward_body(root)
    fuselage(root)
    intakes(root)
    hood(root)
    wings(root)
    stabilators(root)
    fins(root)


# Assembly: afterbody
def boom_ring(side,y):
    row=skid_end(y)
    a=[boom_shape(side,y,t,"apron",row)for t in line(0.,1.,44)]
    b=[boom_shape(side,y,t,"flank",row)for t in line(0.,1.,30)]
    c=[boom_shape(side,y,t,"sole",row)for t in line(1.,0.,25)]
    edge=[a[-1].lerp(b[0],t)+vec((side*.127*(row[1]-row[2])*math.sin(PI*t),0.,0.))
          for t in line(0.,1.,5)]
    bow=[]
    for t in line(0.,1.,32)[1:-1]:
        swell=.031*math.sin(t*PI)**.76*(1.-.916*ease(13.126,14.308,y))
        bow.append(c[-1].lerp(a[0],t)+vec((side*swell,0.,0.)))
    return a[:-1]+edge[:-1]+b[:-1]+c+bow


def rear_body(root):
    fairings=batch(root,"tail_booms")
    tunnel=batch(root,"arch")
    arches=batch(root,"arch_liner")
    for side in (1,-1):
        rows=[boom_ring(side,y)for y in line(13.126,14.308,47)]
        grid(fairings,"ext",rows,True,reverse=side<0)
        plate(fairings,"ext",rows[-1],side<0)
        # Shape the fixed shoe beneath the separated rudder.
        shoe=[]
        for t in line(-.148,.0522,18):
            x,a,b,z,c=fin_station(t)
            first=c-.22
            last=b-.271*ease(-.037,-.148,t)
            pts=[]
            for m in line(0.,TAU,48)[:-1]:
                u=.5*(1.-math.cos(m))
                y=lerp(first,last,u)
                px=x+.047*math.sin(m)-.073*ease(-.002,-.12,t)*u
                pts.append((px*side,y,z-.0056*u))
            shoe.append(pts)
        grid(fairings,"ext2",shoe,True,True,reverse=side<0)
        rod(tunnel,"grey",(1.209*side,13.824,2.142),(1.424*side,13.824,2.142),.079,48,.009)
        rod(tunnel,"dark",(1.382*side,13.824,2.142),(1.425*side,13.824,2.142),.067,39,.006)
        cavity=[]
        for y in intervals([11.195,11.525,12.356,12.887,13.126],.052):
            data=main_rows(y)
            cavity.append([rear_cutout(side,y,t,data)for t in line(0.,1.,64)])
        grid(arches,"shadow",cavity,reverse=side<0)
        contour=cavity[0]+[skin_uv("keel",side,(11.195,t))for t in line(0.,1.,32)[:-1]]
        plate(arches,"black",contour,side>0)
        # Narrow faceted lip along the upper edge of the circular exit.
        lip=[]
        for j in range(97):
            t=j/96.
            p=spine_point(side,13.126,.746*t)
            q=rear_cutout(side,13.126,1.-.5*t)
            ring=[]
            for u,dy in ((0.,0.),(.193,.019),(.301,.022),(.857,-.008),(1.,0.)):
                ring.append(p.lerp(q,u)+vec((0.,(1.-ease(.824,1.,t))*(dy+.016*math.sin(u*PI)*abs(math.sin(PI*t*10))),0.)))
            lip.append(ring)
        grid(tunnel,["ext","ext2","steel","dark"]*96,lip,reverse=side>0)
        p=rows[0][-32]
        shoe=rows[0][-31:]+[rows[0][0]]
        cheek=[rear_cutout(side,13.126,t)for t in line(0.,.5,32)[1:]]
        grid(tunnel,"dark",[[q,r]for q,r in zip(shoe,cheek)],reverse=side<0)
        plate(tunnel,"dark",[p,cheek[0],shoe[0]],side<0)
    blush(fairings)
    flush(tunnel)
    flush(arches)
    revolve_end=batch(root,"forward_collar")
    revolve(revolve_end,["deep_metal","nickel","char","steel","char","deep_metal"],
            (0.,11.192,1.976),Y,[(0.,.574),(.165,.641),(.206,.652),(.31,.657),
            (.355,.651),(.536,.678),(.714,.689)],96)
    flush(revolve_end)


def fairing_tint(s,n):
    # A darker heat-stained outer band and circularly brushed inner face,
    # with a very faint cool blue-violet transition just behind the crease.
    rgba=[]
    for j,(x,y,z) in enumerate(s["pts"]):
        a=abs(x)
        t=math.sin(a*53+y*3.04)*math.cos(y*.631-a*29.2)
        w=.922+.098*t+.043*math.sin(y*27.+a*113.)
        if j<n:
            q=ease(11.646,12.035,y+.015*t)
            u=1.-ease(.069,.287,abs(y-12.211))
            c=lerp(.205,.105,q)*w
            rgba.extend((c-u*.009,c*.982,c*(1.014+.109*q),1.))
        else:
            f=.68+.38*math.sin(a*85.451+2.977*y)**2
            q=.136*ease(11.623,12.701,y)
            c=w*(.164-.66*q)*f
            rgba.extend((c*1.081,c,c*.958,1.))
    s["slots"]={"satin":0}
    s["indices"]=[0]*len(s["faces"])
    flush(s,rgba)


def folding_covers(root):
    for side in (1,-1):
        arm=joint(root,"skirt_carrier",(.871*side,12.053,1.323),"nozzle",Y,
                  -side*8.2,shift=(.3299*side,.202,.22384),
                  sequence=[0.,0.,.479,0.,.637,1.,1.,1.])
        axle=joint(arm,"skirt_pivot",(.821*side,11.202,1.171),"nozzle",
                   (-.041*side,1.,-.033),-side*73.8,(.113*side,.026,.007),
                   sequence=[0.,0.,.352,0.,.581,1.,1.,1.])
        door=batch(axle,"nozzle_shields")
        exterior=[]
        lining=[]
        for y in line(11.212,13.12,53):
            parts=main_rows(y)
            path=line(0.,1.,56)
            exterior.append([shell_return(side,y,t,0.,parts)for t in path])
            lining.append([shell_return(side,y,t,1.,parts)for t in path])
        grid(door,"ext",exterior,reverse=side>0)
        grid(door,"steel",lining,reverse=side<0)
        follow_loop(door,"dark",exterior,lining,side>0)
        fairing_tint(door,len(path)*len(exterior))


def exit_finish(s,colour=None):
    # The swivel and petals are drawn on a common section template. Roll
    # the trailing edge upwards into the slimmer parked profile, including
    # the fine raised bands, before centring the mesh on its display pivot.
    points=[]
    for x,y,z in s["pts"]:
        q=ease(12.931,13.892,y)
        k=.958-.048*q
        points.append((k*x,y,2.016+.061*q+k*(z-1.889)))
    s["pts"]=points
    flush(s,colour)


def nozzle(root):
    # This is a sculpted sleeve on a single display pivot. It has no
    # functioning duct or representation of internal engine construction.
    node=tail_joint(root)
    sheath=batch(node,"swivel")
    barrel=batch(node,"exhaust")
    colors=[]
    rows=[]
    angles=line(0.,TAU,128)[:-1]
    for v in line(-.711,.218,54):
        row=[]
        for a in angles:
            p=cover_sphere(a,v)
            row.append(p)
            colors.extend(shell_colour(v,a,p.x))
        rows.append(row)
    grid(sheath,"satin",rows,True)
    plate(sheath,"satin",rows[0],True)
    colors.extend(colors[:4*len(angles)])
    exit_finish(sheath,colors)
    c=(0.,12.688,1.889)
    profile=[(.211,.677),(.223,.686),(.237,.687),(.239,.674),(.423,.649),
             (.427,.646),(.451,.631),(.746,.591),(.922,.572),(1.048,.561),
             (1.051,.547),(.723,.533),(.55,.52),(.343,.49),(.29,.499),
             (.052,.484),(-.196,.444),(-.238,.413)]
    revolve(barrel,["steel","smoked","steel","char","nickel","deep_metal","deep_metal",
                    "char","smoked","deep_metal","liner","inside","smoked","char","char",
                    "deep_metal","deep_metal"],c,Y,profile,128,False)
    rod(barrel,"black",(0.,12.428,1.889),(0.,12.454,1.889),.431,72)
    # Narrow internal corrugations run up the visible wall of the exit.
    for r,v in ((.395,-.217),(.343,-.206),(.296,-.215),(.224,-.221),(.182,-.206),(.112,-.22)):
        revolve(barrel,"char",c,Y,[(v-.009,r+.01),(v,r+.007),(v,r-.006),(v-.009,r-.01)],88,False)
    for j in range(2):
        v=.242+.088*j
        revolve(barrel,"steel",c,Y,[(v,.661),(v+.002,.688),(v+.011,.688),(v+.013,.661)],112,False)
    exit_finish(barrel)
    petals=batch(node,"outer_petals")
    tint=[]
    liner=batch(node,"liner")
    for j in range(18):
        # Each pair has an independent edge return, metallic cheek and liner.
        t0=j*TAU/18
        rows=[]
        inner=[]
        for v,r in ((.438,.674),(.462,.686),(.579,.68),(.685,.674),(.821,.667),
                    (.878,.659),(.921,.647),(.989,.628),(1.116,.612),(1.201,.601)):
            row=[]
            inside=[]
            for w in line(-1.,1.,24):
                phi=t0+w*.17294
                a=ease(.438,.649,v)
                b=ease(.87,1.201,v)
                tooth=.062*abs(math.sin(w*TAU))*(1.-a)
                z=v+tooth+b*(.05-.121*abs(w))
                edge=r-.009*w*w+.002*(1.-abs(w))-.002*ease(.86,.966,abs(w))
                row.append(exit_point(phi,z,edge))
                inside.append(exit_point(phi,z,edge-.029))
                r1,g1,b1,_=shell_colour(v,phi,w)
                gain=(1.-.65*ease(.75,.95,abs(w)))*(.808+.153*math.cos(j*6.8))
                tint.extend((gain*r1,gain*g1,gain*b1,1.))
            rows.append(row)
            inner.append(inside)
        grid(petals,"satin",rows)
        grid(liner,["deep_metal"]*5+["inside","liner","liner","liner"],inner,reverse=True)
        follow_loop(liner,"deep_metal",rows,inner)
        fill=[]
        for v,r in ((.482,.636),(.677,.625),(.834,.617),(.961,.61),(1.059,.591),(1.151,.57)):
            fill.append([exit_point(t0+TAU/36+.059*t,v-.052*abs(t)*ease(.89,1.15,v),r+.008*abs(t))
                         for t in line(-1.,1.,8)])
        grid(liner,"char",fill)
        back=[[p-.012*vec((p.x,0.,p.z-1.889)).normalized()for p in x]for x in fill]
        grid(liner,"inside",back,reverse=True)
        follow_loop(liner,"deep_metal",fill,back)
    exit_finish(petals,tint)
    exit_finish(liner)


def cowl_beads(s):
    # Recessed bands and staggered raised dimples on the exposed metal.
    for j in range(4):
        v=-.568+.084*j
        shell_band(s,"steel" if j%2 else "smoked",-.086,v,
                   [(-.042,.713),(-.037,.718),(.038,.718),(.04,.713)])
        for k in range(38):
            a=(k-18.5+.432*(j%2))*.067
            p,n,u,d=shell_frame(a,v-.086*math.sin(a),.716)
            revolve(s,"nickel",p,n,[(0.,.0096),(.0025,.0092),(.0045,.0076)],12)
            rod(s,"char",p+.00434*n,p+.00461*n,.0043,8)
    for j in range(13):
        a=(j-6)*.191
        line1=[]
        for t in line(-.549,-.266,26):
            v=t-.086*math.sin(a)
            line1.append(cover_sphere(a,v,.721))
        conduit(s,"char",line1,.003,8)
        for sign in (-1,1):
            for v in (-.522,-.433,-.346,-.301):
                p,n,u,d=shell_frame(a+.017*sign,v-.086*math.sin(a),.719)
                bright_bolt(s,p,n,.0052,"fastener","steel")
    shell_band(s,"char",-.086,-.205,
               [(-.036,.713),(-.032,.728),(-.012,.734),(.021,.731),(.029,.713)])
    shell_band(s,"nickel",-.086,-.205,
               [(-.013,.733),(-.011,.737),(.006,.737),(.009,.73)])
    shell_band(s,"steel",0.,.188,[(-.016,.709),(-.012,.726),(.014,.725),(.018,.706)])


def harness_runs(s):
    # Decorative piping traced from the visible profile of the swivel.
    p,n,u,d=shell_frame(.014,-.092,.717)
    u=(u-.24*d).normalized()
    d=n.cross(u)
    block(s,"nickel",p,(.232,.091,.031),.007,n,u)
    block(s,"steel",p+d*.007+n*.018,(.216,.068,.024),.006,n,u)
    block(s,"silver",p-d*.003+n*.029,(.202,.052,.008),.003,n,u)
    for i in (-1,1):
        for k in (-1,1):
            bright_bolt(s,p+n*.034+u*(.091*i)+d*(.019*k),n,.0052,"char","steel")
    for j in range(6):
        x=(j-2.5)*.029
        r=p+u*x+d*.057+n*.022
        rod(s,"steel",r-d*.024,r+d*.021,.011,14,.0016)
        strut_band(s,r+d*.009,d,.014,"silver",.016)
        path=[r+d*.016]
        angle=(j-2.33)*.191
        for i,t in enumerate(line(.03,1.,23)):
            a=lerp(x*1.64,angle,ease(.05,.9,t))
            v=lerp(-.018+.025*x,.159-.031*math.cos(j*5.),t)
            path.append(cover_sphere(a,v,.737+.003*math.sin(t*PI)))
        conduit(s,("silver","bronze","cable","nickel","cable","bronze")[j],path,.0059,10)
        p2,n2,u2,d2=shell_frame(a,v,.724)
        block(s,"char",p2,(.048,.041,.028),.005,n2,u2)
        bright_bolt(s,p2+n2*.015,n2,.006)
    for side in (-1,1):
        for j,key in enumerate(("cable","silver","plum","steel")):
            path=[]
            for t in line(0.,1.,51):
                a=(.178+.071*j+.692*t+.021*math.sin(PI*t*3))*side
                v=.015*j-.084-.053*math.sin(PI*t*2.)+.162*t
                path.append(cover_sphere(a,v,.723+.004*j))
            conduit(s,key,path,.0067,10)
            for i in (4,16,32,43):
                rod(s,"fastener",path[i],path[i+1],.0094,10)
        path=[]
        for t in line(0.,1.,52):
            a=(1.107-.048*math.sin(PI*t))*side
            v=-.488+.61*t
            path.append(cover_sphere(a,v,.736))
        conduit(s,"plum",path,.012,12)
        for i in (3,14,25,36,47):
            rod(s,"silver",path[i],path[i+2],.015,16)
    for j in range(4):
        a=.513+j*.055
        for v in (-.089,.088):
            p,n,u,d=shell_frame(a,v,.717)
            block(s,"char",p,(.017,.074,.021),.003,n,u)


def exhaust_vents(s):
    c=vec((0.,12.688,1.889))
    for j in range(36):
        a=(j+.27)*TAU/36
        t=j*PI/18
        rows=[]
        for y,r in ((-.205,.412),(.118,.477),(.286,.501),(.444,.515),
                    (.734,.534),(.951,.544),(1.039,.546)):
            rows.append([exit_point(a+q*.071,y,r-.006*math.cos(q*PI*.66))
                         for q in line(-1.,1.,5)])
        grid(s,"smoked" if j%4==2 else "inside",rows,reverse=True)
        behind=[[p+.006*vec((p.x,0.,p.z-1.889)).normalized()for p in x]for x in rows]
        grid(s,"char",behind)
        follow_loop(s,"char",rows,behind,True)
        for d in (-.063,.063):
            path=[exit_point(a+d,y,r)for y,r in
                  ((-.201,.407),(.113,.472),(.284,.497),(.448,.51),(.742,.531),(.982,.542))]
            conduit(s,"char",path,.0039,7)
        # Radial shadows behind the rim. No through-geometry.
        wedge=[]
        for v in line(0.,1.,8):
            h=.093+v*.312
            angle=t+.311*(1.-v)
            wedge.append([exit_point(angle+w*.114,-.177+w*.027,h)for w in line(-1.,1.,4)])
        grid(s,"deep_metal" if j%3 else "char",wedge,reverse=True)
        p=c+vec((.388*math.sin(a),-.189,.388*math.cos(a)))
        bright_bolt(s,p,Y,.008,"char","black")
    revolve(s,"deep_metal",c,Y,[(-.227,.131),(-.133,.107),(-.112,.073),
                               (-.109,.047),(-.114,.042),(-.121,.031)],71)
    for j in range(18):
        a=j*TAU/18
        pack=[]
        for v,r in ((.223,.682),(.238,.693),(.381,.691),(.417,.687),(.536,.68)):
            row=[]
            for t in line(-1.,1.,24):
                tooth=(.115*abs(math.sin(t*2.*PI)) if v==.536 else 0.)
                row.append(exit_point(a+t*.17336,v-tooth*.743,r-.0045*t*t))
            pack.append(row)
        grid(s,"char" if j%3!=1 else "smoked",pack)
        for i in (-1,1):
            p=exit_point(a+i*.134,.254,.692)
            bright_bolt(s,p,(math.sin(a),0.,math.cos(a)),.0056,"steel","char")


def exhaust_detail(root):
    parent=by_name("thrust_pose")[0]
    surface=batch(parent,"swivel_bands")
    cowl_beads(surface)
    exit_finish(surface)
    runs=batch(parent,"swivel_harness")
    harness_runs(runs)
    exit_finish(runs)
    vanes=batch(parent,"throat")
    exhaust_vents(vanes)
    exit_finish(vanes)


def afterbody(root):
    rear_body(root)
    folding_covers(root)
    nozzle(root)
    exhaust_detail(root)


# Assembly: upper_lift
def recess_border(s):
    rim=.746*.969
    # Travelling from the forward edge, around the closed rectangular
    # outline and inwards to the circular reveal.
    contour=[]
    for x in line(-rim,rim,44)[:-1]:
        contour.append(spine_point(1,4.417,x))
    for y in line(4.417,6.149,44)[:-1]:
        contour.append(spine_point(1,y,rim))
    for x in line(rim,-rim,44)[:-1]:
        contour.append(spine_point(1,6.149,x))
    for y in line(6.149,4.417,44)[:-1]:
        contour.append(spine_point(1,y,-rim))
    rows=[contour]
    for g,z in ((0.,2.948),(.029,2.936),(.069,2.932),(.771,2.919),(.968,2.917),(1.,2.91)):
        row=[]
        for p in contour:
            if not g:
                row.append(vec((p.x,p.y,z)))
            else:
                row.append(vec((p.x,p.y,z)).lerp(radial_fan(p,.681,z),g))
        rows.append(row)
    rows.append([radial_fan(q,.641,2.871)for q in contour])
    rows.append([radial_fan(q,.604,2.693)for q in contour])
    rows.append([radial_fan(q,.603,2.491)for q in contour])
    grid(s,["groove","cast","primer","inside_lid","inner_frame","steel","silver","steel","dark"],
         rows,True)
    plate(s,"black",rows[-1])
    for z,r in ((2.897,.669),(2.819,.631),(2.737,.613)):
        a=annulus_points(r,z,108)
        conduit(s,"fastener",a,.0061,8,loop=True)
    for j in range(28):
        p=annulus_points(.689,2.918,28,.146)[j]
        bright_bolt(s,p,Z,.0072,"steel","char")
    for side in (-1,1):
        for y in (4.591,6.046):
            x=.503*side
            block(s,"hub",(x,y,2.937),(.163,.144,.048),.008)
            block(s,"fastener",(x,y,2.956),(.143,.096,.026),.004)
            for j in (-1,1):
                bright_bolt(s,(x+.05*j,y,2.969),Z,.0093)


def overhead_seal(s,side):
    rows=[]
    for t in line(0.,1.,10):
        row=[]
        for x in line(0.,.746*.969,45):
            p=spine_point(side,lerp(4.417,lid_leading(x),t),x)
            row.append(p)
        rows.append(row)
    grid(s,"ext",rows,reverse=side<0)
    # Close the underside of the projecting V lip at the top of the well.
    # When the lid is raised this can be seen through the dip in profile.
    lower=[[p-vec(Z)*.039 for p in row] for row in rows[::5]]
    grid(s,"seal",[rows[-1],lower[-1]],reverse=side<0)
    grid(s,"seal",lower,reverse=side>0)


def main_lift(root):
    door=joint(root,"lift_lid",(0.,6.108,3.216),"liftFan",X,-62.6,
               sequence=[0.,0.,.426,0.,.776,1.,1.,1.])
    annulus=batch(root,"fan_recess")
    recess_border(annulus)
    flush(annulus)
    base=batch(root,"lift_arch")
    lid=batch(door,"upper_fan_hatch")
    for side in (-1,1):
        overhead_seal(base,side)
        for a,b,n,slotted in ((0.,.632,48,False),(.689,.746*.969,4,False),(.632,.689,4,True)):
            rows=[]
            for t in line(0.,1.,10):
                rows.append([spine_point(side,lerp(6.102 if slotted else lid_rear(x)+.012,6.149,t),x)
                             for x in line(a,b,n)])
            grid(base,"ext",rows,reverse=side<0)
            reverse=side>0
            lower=[[p-vec(Z)*.062 for p in row] for row in rows[::5]]
            grid(base,"seal",[rows[0],lower[0]],reverse=reverse)
            grid(base,"seal",lower,reverse=reverse)
            if not slotted:
                index=-1 if not a else 0
                lip=rows[0][index]
                upper=[spine_point(side,y,abs(lip.x))for y in line(lip.y,6.102,8)]
                grid(base,"dark",[upper,[p-vec(Z)*.062 for p in upper]],
                     reverse=reverse==(index==-1))
        outer=[]
        inner=[]
        for t in line(0.,1.,52):
            xs=line(0.,.711,42)
            outer.append([lid_point(side,x,t)for x in xs])
            inner.append([lid_point(side,x,t,True)for x in xs])
        grid(lid,"ext",outer,reverse=side<0)
        grid(lid,"inside_lid",inner,reverse=side>0)
        for i in (0,-1):
            grid(lid,"deep" if i==0 else "inner_frame",[outer[i],inner[i]],reverse=(i==0)==(side>0))
        grid(lid,"grey",[[r[-1]for r in outer],[r[-1]for r in inner]],reverse=side>0)
        path=[lid_point(side,.697,t,True)-vec((0.,0.,.0025))for t in line(.025,.964,56)]
        conduit(lid,"inner_frame",path,.0079,11)
        for t in (.193,.82):
            p=lid_point(side,.659,t,True)
            block(lid,"cast",p,(.062,.071,.033),.006)
            for j in (-1,1):
                bright_bolt(lid,p+vec((.019*j,0.,-.018)),(0.,0.,-1.),.006,"char","steel")
    flush(base)
    flush(lid)


def vane_point(u,v,face):
    angle=.229*u*u-.083*u+v*(.165-.052*u)
    ring=.139+.451*u
    high=2.715+.024*u+.016*math.sin(u*PI)
    z=high+(.05-.031*u)*v+.011*math.cos(v*PI/2)
    z+=face*(.0032+.0076*math.sqrt(max(0.,1.-v*v)))*(1.-.54*u)
    return vec((ring*math.cos(angle),5.32+ring*math.sin(angle),z))


def fan_disc(root):
    center=(0.,5.32,2.715)
    spin=joint(root,"fan_hub",center,"fan",Z,73.)
    hub=batch(spin,"spinner")
    revolve(hub,["steel","char","nickel","char","fastener","silver","nickel","smoked"],center,Z,
            [(-.083,.157),(-.057,.161),(.046,.159),(.067,.153),(.071,.155),
             (.077,.155),(.095,.135),(.119,.086),(.122,.053)],80)
    rod(hub,"steel",vec(center)+vec(Z)*.12,vec(center)+vec(Z)*.126,.041,30,.002)
    for j in range(12):
        a=TAU*j/12
        p=vec(center)+vec((.147*math.cos(a),.147*math.sin(a),.086))
        bright_bolt(hub,p,Z,.0041)
    flush(hub)
    blade=batch(spin,"fan_blade",center)
    skins=[]
    for face in (1,-1):
        rows=[[vane_point(u,v,face)for v in line(-1.,1.,13)]for u in line(0.,1.,28)]
        grid(blade,"nickel",rows,reverse=face>0)
        skins.append(rows)
    follow_loop(blade,"nickel",skins[0],skins[1],True)
    shared=flush(blade)
    for i in range(1,24):
        other=put(spin,"fan_blade",shared.data,center)
        other.rotation_euler.z=i*TAU/24
    stator=batch(root,"fan_shadows")
    for j in range(20):
        rows=[]
        for t in line(0.,1.,14):
            r=.124+.474*t
            a=j*TAU/20-.205*t*t
            rows.append([(r*math.cos(a+.15*u),5.32+r*math.sin(a+.15*u),2.573-.029*u)
                         for u in line(-1.,1.,7)])
        grid(stator,"char",rows,reverse=True)
    flush(stator)


def intake_tray(s,side):
    # Splayed shoulder grilles. The floor and lips follow the roof.
    a=.746*.061
    b=.746*.925
    shape=[]
    shape.extend((x,6.688)for x in line(a,b,17)[:-1])
    shape.extend((b,y)for y in line(6.688,8.011,40)[:-1])
    shape.extend((x,8.011)for x in line(b,a,17)[:-1])
    shape.extend((a,y)for y in line(8.011,6.688,40)[:-1])
    lip=[spine_point(side,y,x)for x,y in shape]
    rail=[p-vec((0.,0.,.061))for p in lip]
    tray=[vec((side*x,y,2.593))for x,y in shape]
    grid(s,["dark","primer"],[lip,rail,tray],True,reverse=side<0)
    plate(s,"slot",tray,side<0)
    for k in range(11):
        y=6.768+k*.112
        block(s,"steel",(side*.367,y,2.67),(.633,.124,.007),.0028,(0.,.713,.702))
        rod(s,"fastener",(side*.084,y-.041,2.712),(side*.639,y-.041,2.712),.0067,10)
    for x in (.122,.35,.579):
        rod(s,"silver",(side*x,6.712,2.808),(side*x,7.986,2.768),.0083,14)
    for l in (0,1):
        rows=[]
        for t in line(0.,1.,3):
            row=[]
            for r in line(0.,1.,30):
                x=lerp(a,b,r)
                k=1.-abs((r*4.)%2.-1.)
                start=6.688 if not l else 8.011
                end=6.693+.044*k if not l else 8.003-.044*k
                row.append(spine_point(side,lerp(start,end,t),x))
            rows.append(row)
        rev=(side<0)!=(l>0)
        grid(s,"ext",rows,reverse=rev)
        under=[[p-vec(Z)*.012 for p in row]for row in rows]
        grid(s,"dark",under,reverse=not rev)
        # The scalloped edge has a visible return into the open recess.
        grid(s,"grey",[under[-1],rows[-1]],reverse=not rev)
        for edge in (0,-1):
            cols=[[r[edge]for r in panel]for panel in (under,rows)]
            grid(s,"dark",cols,reverse=(edge==0)!=rev)


def auxiliary(root):
    tray=batch(root,"auxiliary_inlets")
    for side in (-1,1):
        intake_tray(tray,side)
        gate=joint(root,"dorsal_hinge",(.678*side,6.748,3.018),
                   "liftFan",(0.,1.,-.089),side*92.1,
                   sequence=[0.,0.,.454,0.,.715,1.,1.,1.])
        platework=batch(gate,"dorsal_intake_doors")
        shell=[]
        lining=[]
        for t in line(0.,1.,39):
            shell.append([aux_point(side,t,r)for r in line(0.,1.,30)])
            lining.append([aux_point(side,t,r,True)for r in line(0.,1.,30)])
        grid(platework,"ext",shell,reverse=side<0)
        grid(platework,"inside_lid",lining,reverse=side>0)
        follow_loop(platework,"grey",shell,lining,side<0)
        for dist in (.142,.49,.865):
            p=aux_point(side,dist,.744,True)
            block(platework,"inner_frame",p-vec((0.,0.,.013)),(.212,.045,.047),
                  .005,(side*.21,.088,1.))
            bright_bolt(platework,p-vec((0.,0.,.041)),(0.,0.,-1.),.009)
        flush(platework)
    flush(tray)


def fan_relief(s,side):
    # Narrow raised lip and counter-shaped pressed panel on the white face.
    for sense,key in ((0,"inner_frame"),(1,"white")):
        rows=[]
        for v in line(0.,1.,11):
            row=[]
            for x in line(0.,.564-.009*sense,39):
                h=.112-.023*sense
                f=math.sqrt(max(.006,1.-(x/.564)**7))
                t=.133+(v-.5)*h*f
                p=lid_point(side,x,t,True)
                p.z-=.0035+sense*.0041+.006*math.sin(v*PI)
                row.append(p)
            rows.append(row)
        grid(s,key,rows,reverse=side>0)
    for x in (.425,.675):
        for r in range(21):
            t=.24+r*.0341
            if x<.5 and t<.761:
                continue
            p=lid_point(side,x,t,True)
            bright_bolt(s,p,(0.,0.,-1.),.004,"hub","primer")


def stay_body(root,side):
    # A visual stay follows the rising lid. Its nested, hollow sleeves move
    # together with the white cover, leaving a visible chrome return.
    schedule=[0.,0.,.426,0.,.776,1.,1.,1.]
    c=vec((.661*side,6.108,2.949))
    tip=vec((.661*side,5.857,2.997))
    axis=(tip-c).normalized()
    shoulder=joint(root,"lid_stay",c,"liftFan",X,-40.36,sequence=schedule)
    for j in range(3):
        parent=shoulder
        if j:
            parent=joint(shoulder,"lid_slide",c,"liftFan",axis,1.2*j,
                         shift=axis*(j*.119),sequence=schedule)
        a,b,r=((.052,.173,.0155),(.043,.182,.0112),(.043,.182,.0077))[j]
        obj=batch(parent,"fan_stays")
        key=("hub","steel","chrome")[j]
        inset=r-.0021
        if j<2:
            revolve(obj,key,c,axis,[(a,inset),(a,r),(b-.009,r),(b-.008,r+.001),
                                  (b,r+.001),(b,inset),(a,inset)],24,False)
        else:
            rod(obj,key,c+a*axis,c+b*axis,r,18,.0009)
        flush(obj)


def fan_fittings(root):
    lid=by_name("lift_lid")[0]
    inside=batch(lid,"fan_access")
    base=batch(root,"stay_brackets")
    for side in (-1,1):
        fan_relief(inside,side)
        stay_body(root,side)
        p=vec((side*.661,5.857,2.993))
        block(inside,"hub",p,(.044,.056,.033),.006)
        bright_bolt(inside,p-vec((0.,0.,.017)),(0.,0.,-1.),.0092)
        p=vec((side*.661,6.115,2.949))
        block(base,"cast",p,(.047,.036,.04),.005)
        rod(base,"steel",p-vec((.034,0.,0.)),p+vec((.034,0.,0.)),.017,24,.001)
    for z,h,x0,y0,key in ((.002,.011,.083,.899,"grey"),(.002,.05,.13,.929,"cream")):
        rows=[]
        for y in (y0,y0+h):
            rows.append([lid_point(1,x,y,True)-vec((0.,0.,z)) for x in line(-x0,x0,24)])
        grid(inside,key,rows,reverse=True)
    painted_surface(inside)
    flush(base)


def upper_lift(root):
    main_lift(root)
    fan_disc(root)
    auxiliary(root)
    fan_fittings(root)


# Assembly: ventral_lift
def vent_rim(s,side,rear):
    a,b,r=(6.65,10.218,.339)if rear else (4.762,6.266,.047)
    contour=[skin_uv("keel",side,(a,t))for t in line(r,1.,20)[:-1]]
    contour.extend(skin_uv("keel",side,(y,1.))for y in line(a,b,41)[:-1])
    contour.extend(skin_uv("keel",side,(b,t))for t in line(1.,r,20)[:-1])
    contour.extend(skin_uv("keel",side,(y,r))for y in line(b,a,41)[:-1])
    lid=[vec((p.x,p.y,1.528 if rear else 1.679))for p in contour]
    walls=[contour,[p+vec(Z)*.038 for p in contour],lid]
    grid(s,["groove" if rear else "cast","primer"],walls,True,reverse=side>0)
    plate(s,"cast" if rear else "slot",lid,side>0)
    for start in (True,False):
        rows=[]
        for t in line(0.,1.,5):
            row=[]
            for u in line(0.,1.,28):
                step=1.-abs((4.*u)%2.-1.)
                if rear:
                    offset=.017+.04*step if start else .032+.038*step
                else:
                    offset=.016+.079*step if start else .016+.097*step
                y=a+t*offset if start else b-t*offset
                row.append(skin_uv("keel",side,(y,lerp(r,1.,u))))
            rows.append(row)
        grid(s,"ext",rows,reverse=start==(side>0))
        grid(s,"dark" if rear else "cast",[rows[-1],[p+vec(Z)*.064 for p in rows[-1]]],reverse=start==(side>0))


def belly_grille(s,side):
    for j in range(7):
        y=4.923+.178*j
        profile=[]
        for x in (.044,.093,.331,.523,.606,.672):
            row=[]
            for t in line(0.,TAU,24)[:-1]:
                z=math.cos(t)
                dy=.0157*math.sin(t)*(1.+.363*z)
                row.append((side*x,y+dy-.028*z+.029*z*z,1.473+.161*z))
            profile.append(row)
        grid(s,"steel",profile,True,True,reverse=side>0)
        rod(s,"nickel",(side*.039,y,1.492),(side*.673,y,1.492),.013,16)
        bright_bolt(s,(side*.264,y+.051,1.333),(0.,0.,-1.),.0065)
    for x in (.097,.621):
        block(s,"primer",(side*x,5.475,1.511),(.027,1.298,.229),.006)
        for j in range(5):
            rod(s,"char",(side*x,5.095+.201*j,1.385),
                 (side*x,5.095+.201*j,1.414),.007,10,.002)
    # Pale reveal and side bolts around the dark row of louvres.
    for x in (.074,.641):
        block(s,"cast",(x*side,5.492,1.343),(.023,1.274,.026),.005)
        for i in range(9):
            p=vec((x*side,4.891+i*.154,1.327))
            bright_bolt(s,p,(0.,0.,-1.),.0075,"nickel","steel")
    for y in (4.875,6.138):
        block(s,"primer",(.373*side,y,1.387),(.569,.047,.084),.008)
        for x in (.15,.234,.532,.602):
            p=vec((x*side,y,1.343))
            bright_bolt(s,p,(0.,0.,-1.),.0093,"fastener","black")
    # Shallow ledges and crossed conduits glimpsed through the lower
    # hatches in the frontal display pose.
    for j in range(8):
        y=6.823+.454*j
        block(s,"inner_frame",(.588*side,y,1.487),(.574,.051,.086),.004)
        for k in (1,-1):
            block(s,"nickel",((.588+.126*k)*side,y,1.438),(.057,.079,.03),.007)
            bright_bolt(s,((.588+.126*k)*side,y,1.415),(0.,0.,-1.),.011)
    for x,key,r,h in ((.362,"char",.025,1.384),(.482,"nickel",.014,1.36),
                      (.611,"silver",.013,1.401),(.732,"steel",.029,1.389)):
        a=vec((side*x,6.761,h))
        b=vec((side*(x+.068),10.12,h-.043))
        rod(s,key,a,b,r,16)
        for y in line(0.,1.,11):
            p=a.lerp(b,y)
            rod(s,"fastener",p-vec(Y)*.015,p+vec(Y)*.015,r+.0046,12)
    for x in (.363,.706):
        for y in (7.01,8.213,9.446):
            hose(s,"cable",[(side*x,y,1.481),(side*(x+.028),y+.076,1.30),
                             (side*(x+.092),y+.161,1.30),(side*(x+.103),y+.22,1.471)],.0071)
    # Quilted end lining visible just forward of the narrow rear cuff.
    rows=[]
    for t in line(0.,1.,57):
        row=[]
        for u in line(0.,1.,62):
            x=.341+.586*u
            a=.5+.5*math.cos(4.5*PI*(u+t))
            b=.5+.5*math.cos(4.5*PI*(u-t))
            z=1.379-.052*t-.025*(a*b)**.32
            row.append(vec((side*x,9.661+.524*t,z)))
        rows.append(row)
    grid(s,"primer",rows,reverse=side>0)
    # A planar back holds every return tangent to the same sloping shelf.
    # Reusing the quilt waves for the top edge leaves slots under the cap.
    backing=[[vec((p.x,p.y,1.402-.052*(p.y-9.661)/.524))for p in row]for row in rows]
    follow_loop(s,"inner_frame",rows,backing,side>0)
    plate(s,"primer",[backing[0][0],backing[0][-1],backing[-1][-1],backing[-1][0]],side<0)
    for j in range(3):
        y=7.151+.89*j
        a=vec((side*.749,y,1.401))
        b=vec((side*.478,y+.146,1.329))
        c=b+vec((side*.027,-.062,.119))
        cast_link(s,"primer",a,b,Y,.061,.038,.004)
        cast_link(s,"nickel",b,c,Y,.049,.029,.0036)
        bright_bolt(s,b-.024*vec(Y),-vec(Y),.011,"silver","char")


def underside_door(root,side,rear):
    if rear:
        # A starboard panel is open in the parked walkaround. A separate
        # frontal hover reference shows both lower flanks parted, then
        # another view of the underside shows them closed.
        ground=1. if side<0 else 0.
        stroke=1. if side<0 else .76
        reveal=.76 if side<0 else 1.
        hinge=joint(root,"belly_hinge",(.275*side,6.659,1.207),"hatch",
                    (.018*side,1.,-.017),side*56.5*stroke,(0.,0.,-.041*stroke),
                    [0.,0.,.153,ground,.248,ground,.407,0.,.691,0.,
                     .844,reveal,.963,reveal,1.,0.])
    else:
        hinge=joint(root,"fan_gate",(.684*side,4.773,1.219),"liftFan",
                    (0.,1.,-.026),-side*125.4,
                    sequence=[0.,0.,.431,0.,.746,.864,.952,.864,1.,1.])
    obj=batch(hinge,"belly_panels" if rear else "lower_fan_hatches")
    outer=[]
    lining=[]
    for t in line(0.,1.,50 if rear else 39):
        path=line(0.,1.,28)
        outer.append([underside_point(side,rear,u,t)for u in path])
        lining.append([underside_point(side,rear,u,t,1.)for u in path])
    grid(obj,"ext",outer,reverse=side>0)
    grid(obj,"inside_lid",lining,reverse=side<0)
    follow_loop(obj,"grey",outer,lining,side>0)
    if rear:
        for j in range(4):
            p=underside_point(side,True,.588,.169+.21*j,1.)
            q=underside_point(side,True,.176,.158+.21*j,1.)
            h=vec((0.,0.,.011))
            cast_link(obj,"inner_frame",p+.5*h,q+h,Y,.027,.031,.0022)
            rod(obj,"cast",q+h-.028*vec(Y),q+h+.028*vec(Y),.017,16,.002)
            bright_bolt(obj,q+h-.03*vec(Y),-vec(Y),.0084,"fastener","char")
    if not rear:
        # Light cast lips, pressed panel returns and the small hinge ears
        # along both ends of the two lower fan doors.
        for t in (.051,.276,.642,.954):
            chain=[underside_point(side,False,u,t,1.)for u in line(.073,.919,27)]
            conduit(obj,"inner_frame",chain,.0077,10)
            for k in range(3):
                h=4+k*8
                bright_bolt(obj,chain[h]+vec(Z)*.0063,Z,.0053,"hub","primer")
        for t in (.071,.896):
            p=underside_point(side,False,.742,t,1.)
            q=underside_point(side,False,.944,t,1.)
            r=q+vec((0.,.009,.027))
            cast_link(obj,"hub",p,r,Y,.028,.022,.0031)
            rod(obj,"primer",r-.037*vec(Y),r+.037*vec(Y),.015,16,.001)
            for i in (-1,1):
                bright_bolt(obj,r+vec(Y)*(.039*i),vec(Y)*i,.0097,"cast","nickel")
        block(obj,"primer",underside_point(side,False,.547,.711,1.)+.002*vec(Z),
              (.123,.052,.009),.003)
        for k in range(3):
            p=underside_point(side,False,.547,.699+.009*k,1.)
            block(obj,"inner_frame",p+.008*vec(Z),(.076-.017*k,.003,.002),.0007)
    for u in (.049,.949):
        chain=[underside_point(side,rear,u,t,1.)for t in line(.04,.96,43)]
        conduit(obj,"primer",chain,.0089,10)
    for t in (.145,.469,.852):
        p=underside_point(side,rear,.824,t,1.)
        block(obj,"primer",p+vec(Z)*.012,(.135,.082,.034),.005)
        for sign in (-1,1):
            bright_bolt(obj,p+vec((.041*sign,0.,.031)),Z,.0079)
    painted_surface(obj)


def ventral_lift(root):
    shell=batch(root,"vent_lining")
    interior=batch(root,"lower_louvres")
    for side in (1,-1):
        for rear in (False,True):
            vent_rim(shell,side,rear)
            underside_door(root,side,rear)
        belly_grille(interior,side)
    painted_surface(shell)
    flush(interior)


# Assembly: nose_assembly
def outboard_rim(s,c):
    d=vec(X)
    rod(s,"steel",c+d*.056,c+d*.088,.22,84,.0053)
    # Ten round-ended ports are holes in the cast face, including a dark
    # gasket and inner return around each edge.
    section=[(.075,.247),(.094,.25),(.108,.251),(.115,.247),(.121,.244),
             (.122,.241),(.117,.235),(.109,.234),(.105,.227),(.107,.224),
             (.108,.218),(.099,.211),(.099,.202),(.114,.199),(.118,.193),
             (.117,.188),(.115,.181),(.114,.176)]
    keys=["steel","cast","cast","silver","hub","hub","cast","char","char","cast",
          "hub","hub","cast","hub","cast","hub","hub"]
    revolve(s,keys,c,d,section,124,False)
    for i in range(10):
        a=(i+.188)*TAU/10
        u=vec((0.,math.cos(a),math.sin(a)))
        v=d.cross(u)
        delta=PI/10
        grid_uv=[(r,-delta)for r in line(.072,.18,9)[:-1]]
        grid_uv.extend((.18,t)for t in line(-delta,delta,10)[:-1])
        grid_uv.extend((r,delta)for r in line(.18,.072,9)[:-1])
        grid_uv.extend((.072,t)for t in line(delta,-delta,10)[:-1])
        rows=[]
        for m,depth,blend in ((1.,.114,0.),(1.34,.1155,.65),(1.132,.1167,1.),
                              (1.041,.1153,1.),(1.,.112,1.),(.984,.1,1.),(.918,.091,1.)):
            row=[]
            for radius,t in grid_uv:
                x,y=radius*math.cos(t),radius*math.sin(t)
                angle=math.atan2(y,x-.132)
                dx=.132+.0269*m*math.cos(angle)
                dy=.0227*m*(1.+.19*math.cos(angle))*math.sin(angle)
                row.append(c+d*depth+u*lerp(x,dx,blend)+v*lerp(y,dy,blend))
            rows.append(row)
        grid(s,["hub","hub","hub","cast","primer","steel"],rows,True)
        p=c+d*.115+u*.091
        bright_bolt(s,p,d,.006,"silver","nickel")
    revolve(s,["steel","cast","hub","cast","hub","hub","cast","silver","cast","hub"],c,X,
            [(.067,.079),(.114,.078),(.116,.074),(.124,.073),(.126,.067),
             (.141,.064),(.145,.062),(.147,.053),(.145,.044),(.146,.026),(.151,.019)],80)
    for j in range(6):
        a=TAU*j/6+.43
        p=c+d*.125+vec((0.,math.cos(a),math.sin(a)))*.066
        bright_bolt(s,p,d,.0051,"steel","groove")
    p=c+d*.116+vec((0.,-.154,-.076))
    rod(s,"nickel",p-d*.004,p+d*.023,.0075,14,.0012)
    rod(s,"char",p+d*.02,p+d*.031,.0082,16,.0012)


def inboard_rim(s,c):
    d=-vec(X)
    profile=[(.062,.225),(.075,.245),(.104,.247),(.111,.243),
             (.112,.236),(.099,.231),(.099,.215),(.093,.205),(.119,.195),
             (.121,.184),(.131,.183),(.132,.154),(.123,.148),(.129,.13),
             (.136,.117),(.14,.078),(.152,.072)]
    keys=["steel","steel","silver","cast","hub","steel","char","steel",
          "char","steel","nickel","char","deep_metal","nickel","char","steel"]
    revolve(s,keys,c,d,profile,98)
    for j in range(12):
        t=TAU*(j+.17)/12.
        n=vec((0.,math.cos(t),math.sin(t)))
        p=c+d*.132+n*.159
        block(s,"steel",p,(.051,.054,.037),.006,d,n,2)
        rod(s,"nickel",p-d*.014,p+d*.022,.016,18,.0017)
        bright_bolt(s,p+d*.022,d,.011,"cast","steel")
        rod(s,"char",p-.007*d+n*.052,p+.003*d+n*.052,.0089,14,.001)
    rod(s,"steel",c+d*.106,c+d*.196,.079,57,.006)
    rod(s,"cast",c+d*.172,c+d*.208,.07,53,.004)


def nose_rim(s,c):
    rod(s,"steel",c-vec(X)*.056,c+vec(X)*.056,.168,89,.005)
    profile=[(.051,.178),(.071,.181),(.076,.176),(.077,.169),(.073,.162),
             (.061,.159),(.062,.15),(.067,.144),(.073,.141),(.075,.118),
             (.068,.103),(.0679,.078),(.074,.064),(.075,.056),(.082,.051)]
    keys=["steel","cast","hub","hub","hub","char","cast","hub",
          "hub","hub","hub","cast","cast","char"]
    for side in (-1,1):
        axis=vec((side,0.,0.))
        revolve(s,keys,c,axis,profile,98,False)
        for j in range(7):
            a=(j+.573)*TAU/7
            p=c+axis*.074+vec((0.,.125*math.sin(a),.125*math.cos(a)))
            bright_bolt(s,p,axis,.0062,"cast","steel")
        revolve(s,["hub","cast","steel","fastener","char"],c,axis,
                [(.048,.067),(.071,.065),(.082,.057),(.083,.044),(.092,.039),(.092,.034)],56)
        rod(s,"char",c+axis*.091,c+axis*.096,.031,12,.0024)
        bright_bolt(s,c+axis*.096,axis,.021,"silver","steel")


def wheels(root):
    for main,c,r,w in ((True,vec((2.158,9.923,.404)),.414,.277),
                       (False,vec((0.,4.019,.285)),.294,.194)):
        key="main" if main else "nose"
        disc=batch(root,key+"_wheel",c)
        tyre=batch(root,key+"_tyre",c)
        wheel_tyre(tyre,c,r,w,4 if main else 3,160 if main else 140)
        if main:
            rod(disc,"char",c-vec(X)*.081,c+vec(X)*.079,.249,108,.004)
            inboard_rim(disc,c)
            outboard_rim(disc,c)
        else:
            nose_rim(disc,c)
        for part in (disc,tyre):
            obj=flush(part)
            if main:
                other=put(root,part["name"],obj.data,(-c.x,c.y,c.z))
                other.rotation_euler.z=PI


def yoke_end(s):
    # Only one side of the white cast fork runs down to the axle.
    stem=vec((0.,4.019,.664))
    block(s,"cast",stem+vec((.029,0.,0.)),(.198,.106,.069),.012)
    rod(s,"hub",stem-vec(Z)*.031,stem+vec(Z)*.051,.066,44,.005)
    profile=((-.047,.704),(.12,.704),(.151,.691),(.157,.65),(.155,.295),
             (.152,.257),(.136,.243),(.115,.252),(.108,.291),(.11,.541),
             (.104,.593),(.089,.618),(.066,.628),(-.044,.629))
    plate1=[(x,3.984,z)for x,z in profile]
    panel(s,"hub",plate1,(0.,-1.,0.),.07,.0038)
    for side in (1,-1):
        loop=((.029,.684),(.114,.684),(.137,.667),(.141,.597),(.14,.39),
              (.127,.386),(.123,.581),(.107,.627),(.084,.647),(.03,.65))
        panel(s,"cast",[(x,4.019+side*.036,z)for x,z in loop],(0.,side,0.),.0061,.0025)
    for y in (3.983,4.055):
        rod(s,"cast",(.135,y,.316),(.135,y,.612),.012,16,.0019)
    p=vec((.158,4.019,.285))
    rod(s,"cast",p-vec(X)*.083,p+vec(X)*.013,.0475,42,.0031)
    rod(s,"steel",p+vec(X)*.011,p+vec(X)*.018,.026,24,.0022)
    bright_bolt(s,p+vec(X)*.019,X,.018,"silver","char")
    bright_bolt(s,(.136,3.982,.305),(0.,-1.,0.),.0129,"silver","steel")
    for side in (-1,1):
        p=stem+vec((.042+side*.078,-.057,0.))
        bright_bolt(s,p,(0.,-1.,0.),.0095)


def nose_scissors(s):
    for side in (-1,1):
        x=side*.027
        a=vec((x,4.093,.683))
        b=vec((x*.65,4.267,.777))
        c=vec((x,4.136,.919))
        for j,(p,q)in enumerate(((a,b),(c,b))):
            d=(q-p).normalized()
            n=d.cross(vec(X))*(1. if j else -1.)
            loop=[p-d*.014+n*.021,p+d*.043+n*.028,q+n*.008,
                  q+d*.009,q-n*.009,p-d*.012-n*.019]
            panel(s,"hub",[e+vec((.008*side,0.,0.))for e in loop],
                  (side,0.,0.),.016,.002)
            rod(s,"cast",p-n*.009,q,.0072,14,.0011)
        for t,p in enumerate((a,b,c)):
            rod(s,"hub",p-vec(X)*.014,p+vec(X)*.014,.0154 if t==1 else .022,24,.0021)
            bright_bolt(s,p+vec((.014*side,0.,0.)),(side,0.,0.),.0086,"steel","char")
    for y,z in ((4.093,.683),(4.267,.777),(4.136,.919)):
        rod(s,"fastener",(-.037,y,z),(.037,y,z),.011,16)
    block(s,"cast",(0.,4.076,.686),(.075,.074,.041),.009)
    block(s,"hub",(0.,4.119,.926),(.087,.097,.048),.007)


def forward_gear(root):
    body=batch(root,"front_yoke")
    link=batch(root,"front_oleo")
    s=batch(root,"steering")
    yoke_end(body)
    nose_scissors(body)
    # The visible extension is set for the machine resting on the apron.
    c=vec((0.,4.019,.66))
    d=vec((0.,.049,1.)).normalized()
    profile=[(-.004,.041),(.036,.044),(.041,.044),(.228,.044),(.232,.071),
             (.238,.075),(.247,.075),(.25,.073),(.259,.069),(.264,.075),
             (.27,.075),(.278,.072),(.289,.072),(.302,.078),(.32,.078),
             (.324,.075),(.351,.088),(.407,.088),(.444,.085),(.875,.089),
             (1.132,.093)]
    revolve(link,["cast","steel","chrome","char","steel","nickel","steel","cast",
                  "cast","steel","cast","cast","hub","hub","steel","cast","cast",
                  "steel","dark","cast"],c,d,profile,64)
    for h,r in ((.342,.096),(.365,.1),(.45,.094),(.677,.1),(.802,.095),(.991,.09)):
        strut_band(link,c+d*h,d,r,"cast",.021)
        strut_band(link,c+d*(h-.012),d,r-.002,"nickel",.006)
    p=c+d*.354
    block(s,"cast",p+vec((0.,.058,0.)),(.213,.294,.063),.009,d)
    rod(s,"steel",p+vec((0.,.161,.002)),p+vec((0.,.161,.323)),.057,42,.0025)
    rod(s,"cast",p+vec((0.,.161,.058)),p+vec((0.,.161,.344)),.067,36,.0041)
    for h in (.097,.235,.296):
        strut_band(s,p+vec((0.,.161,h)),Z,.073,"hub",.024)
    for j in (-1,1):
        a=p+vec((j*.086,-.029,.112))
        b=vec((j*.149,4.039,1.608))
        cast_link(s,"primer",a,b,X,.049,.034)
        rod(s,"cast",(.087*j,4.069,1.556),(.087*j,4.196,1.384),.037,22,.003)
        bright_bolt(s,a+vec(X)*(.025*j),(j,0.,0.),.018,"silver","steel")
    rod(s,"steel",(-.327,4.088,1.716),(.331,4.088,1.716),.089,48,.006)
    for i in range(-2,3):
        strut_band(s,(.116*i,4.088,1.716),X,.097,"cast",.061)
    flush(body)
    flush(link)
    flush(s)
    light=batch(root,"taxi_light")
    center=vec((.067,3.831,1.264))
    landing_light(light,center,(0.,-1.,-.086),.063)
    for side in (-1,1):
        x=.058+.055*side
        cast_link(light,"cast",(x,3.839,1.186),(x,3.974,1.123),X,.028,.015,.003)
        cast_link(light,"hub",(x,3.862,1.281),(x,3.997,1.337),X,.032,.019,.002)
    hose(light,"cable",[(.058,3.922,1.282),(.159,3.934,1.402),
                         (.129,4.102,1.45),(.105,4.112,1.563)],.0071)
    flush(light)


def gear_door_point(side,u,t,inside=0.):
    # Swept forward return with short angular cutbacks and a flared belly.
    notch=1.-abs((t*6.)%2.-1.)
    y=lerp(1.99+.09*t+.038*notch,4.186-.057*ease(.86,1.,t),u)
    p=nose_surface("blister",1,y,.752+.126*u)
    b=lerp(1.404,1.11,ease(-.21,1.14,u))
    x0=p.x+.012-.067*u*u
    z0=p.z+.003
    a=.371-.079*u
    relief=.033*(1.-u)**2-.016*u*u
    x,z=bez((x0,z0),(x0+.147+relief,z0-.06),(a+.149+relief,b+.13),(a,b),t)
    return vec(((x-.017*inside)*side,y,z+.005*inside))


def door_support(s,side,u):
    p=gear_door_point(side,u,.135,1.)
    q=gear_door_point(side,u,.888,1.)
    root=p+vec((-.126*side,0.,.008))
    deflect=vec((0.,.012,0.))
    layers=[]
    for sign in (-1,1):
        chain=[]
        for t in line(.122,.907,17):
            r=gear_door_point(side,u,t,1.)
            chain.append(r+sign*deflect)
        inner=[e+vec((-.035*side,0.,.002))for e in chain]
        rows=[[v,w]for v,w in zip(chain,inner)]
        grid(s,"primer",rows,reverse=(side<0)==(sign<0))
        layers.append(rows)
    follow_loop(s,"hub",layers[0],layers[1],side<0)
    cast_link(s,"cast",p-vec(X)*(.031*side)-vec(Z)*.007,root,Y,.038,.041,.0036)
    cast_link(s,"cast",p-vec(X)*(.057*side)-vec(Z)*.076,root,Y,.033,.036,.0037)
    rod(s,"steel",root-vec(Y)*.051,root+vec(Y)*.051,.021,22,.002)
    for k in (.238,.855):
        q=gear_door_point(side,u,k,1.)-vec((side*.031,0.,0.))
        rod(s,"cast",q-vec(Y)*.018,q+vec(Y)*.018,.012,14,.0016)


def door_casting(s,side):
    # Scalloped return along the exposed front edge and a pale diagonal
    # reinforcement, visible in the low frontal photographs.
    x=vec((side,0.,0.))
    y=vec(Y)
    sections=[]
    for t in line(.047,.938,44):
        p=gear_door_point(side,.022,t,1.)
        width=spline(((0.,.027),(.275,.058),(.421,.044),(.606,.067),
                      (.743,.061),(.829,.032),(1.,.019)),t)[0]
        sections.append([p-.001*x,p+width*(-x)-y*.018])
    grid(s,"cast",sections,reverse=side<0)
    aft=[[p+y*.027 for p in row]for row in sections]
    grid(s,"primer",aft,reverse=side>0)
    follow_loop(s,"hub",sections,aft,side<0)
    lip=[q for p,q in sections]
    conduit(s,"hub",lip,.0087,12)
    for i in (2,8,19,25,32,41):
        p,q=sections[i]
        point=p.lerp(q,.589)-y*.0013
        bright_bolt(s,point,-y,.0078,"nickel","steel")
    # Thickened shoulders at the lugs, two small gussets and a lower catch.
    hub=vec((side*.284,2.132,1.646))
    a=gear_door_point(side,.029,.259,1.)-.037*x
    b=gear_door_point(side,.033,.573,1.)-.048*x
    c=gear_door_point(side,.014,.691,1.)-.025*x
    e=hub-x*.041+vec(Z)*.104
    for p,q,w in ((a,hub,.073),(b,hub,.039),(b,c,.045),(hub,e,.051)):
        cast_link(s,"cast",p,q,y,w,.027,.004)
        for t in (.107,.792):
            bright_bolt(s,p.lerp(q,t)-y*.014,-y,.0076,"hub","fastener")
    for p in (a,hub,b,c):
        rod(s,"primer",p-y*.024,p+y*.036,.021,20,.0029)
        rod(s,"nickel",p-y*.029,p-y*.022,.0141,14,.002)
        bright_bolt(s,p-y*.03,-y,.0087,"cast","steel")
    rod(s,"hub",e-.034*y,e+.119*y,.0341,24,.0032)
    hose(s,"fastener",[a+y*.053,hub+y*.136+vec(Z)*.037,
                         hub+y*.293,hub+y*.294+vec(Z)*.184],.0086)
    a=gear_door_point(side,.246,.717,1.)-.019*x
    b=gear_door_point(side,.246,.141,1.)-.019*x
    c=b-.139*x-.073*vec(Z)
    hinge_bracket(s,c,a,side,.061)
    cast_link(s,"primer",b,c,y,.043,.021,.0029)
    hose(s,"steel",[a,a-x*.053-y*.051,b-x*.087-y*.063,c],.0071)


def nose_bay(root):
    lining=batch(root,"front_well")
    s=batch(root,"front_braces")
    stations=line(1.977,4.358,61)
    wall=[nose_surface("bib",1,1.977,t)for t in line(-1.,1.,24)[:-1]]
    wall.extend(nose_surface("bib",1,y,1.)for y in stations[:-1])
    wall.extend(nose_surface("bib",1,4.358,t)for t in line(1.,-1.,24)[:-1])
    wall.extend(nose_surface("bib",-1,y,1.)for y in reversed(stations[1:]))
    top=[vec((p.x*.793,p.y,1.943))for p in wall]
    grid(lining,["grey","hub","cast"],[wall,[p+vec(Z)*.018 for p in wall],
         [vec((.926*p.x,p.y,1.798))for p in wall],top],True,reverse=True)
    plate(lining,"primer",top,True)
    for side in (1,-1):
        door=batch(root,"front_gear_covers")
        outer=[]
        inner=[]
        for t in line(0.,1.,30):
            path=line(0.,1.,54)
            outer.append([gear_door_point(side,u,t)for u in path])
            inner.append([gear_door_point(side,u,t,1.)for u in path])
        grid(door,"ext2",outer,reverse=side>0)
        grid(door,"hub",inner,reverse=side<0)
        follow_loop(door,"grey",outer,inner,side>0)
        for t in (.085,.922):
            curve=[gear_door_point(side,u,t,1.)for u in line(.021,.979,47)]
            conduit(door,"inner_frame",curve,.009,10)
        door_casting(door,side)
        for u in (.087,.463,.885):
            door_support(door,side,u)
        for t in (.026,.977):
            points=[gear_door_point(side,u,t)for u in line(.017,.971,49)]
            conduit(door,"grey",points,.00282,7)
        for i in range(18):
            u=.048+.053*i
            p=gear_door_point(side,u,.883)
            n=vec((.738*side,0.,-.675))
            bright_bolt(door,p+n*.0003,n,.0039,"grey","deep")
        for j in range(15):
            u=.056+.062*j
            p=gear_door_point(side,u,.73,1.)
            bright_bolt(door,p,(-side,0.,0.),.0058,"primer","steel")
        painted_surface(door)
        x=.279*side
        for h in range(6):
            y=2.153+h*.316
            p=vec((x,y,1.883))
            block(lining,"cast",p,(.092,.076,.121),.012)
            bright_bolt(lining,p-.063*vec(Z),(0.,0.,-1.),.009,"steel","nickel")
        for j in range(3):
            a=vec((x+side*j*.021,2.111,1.774))
            b=vec((x+side*j*.021,3.938,1.716))
            rod(lining,"steel" if j else "black",a,b,.0088,14)
            for u in (.152,.413,.641,.829):
                strut_band(lining,a.lerp(b,u),b-a,.012,"silver",.018)
        for k in (2.024,2.473,2.899,3.554):
            rod(lining,"cast",(.296*side,k,1.838),(.013*side,k,1.872),.016,14)
    a=vec((-.329,3.098,1.797))
    b=vec((-.049,3.974,1.116))
    d=(b-a).normalized()
    rod(s,"steel",a,b,.026,24,.0031)
    rod(s,"hub",a,a.lerp(b,.457),.043,35,.004)
    rod(s,"cast",a.lerp(b,.603),a.lerp(b,.914),.041,35,.0033)
    ring_spring(s,a.lerp(b,.502),a.lerp(b,.764),.052,.0048,18)
    for j in (-1,1):
        c=a.lerp(b,.118)+vec(X)*(.039*j)
        e=a.lerp(b,.414)+vec(X)*(.031*j)
        rod(s,"primer",c,e,.019,16,.0023)
        rod(s,"steel",c-d*.016,c+d*.027,.026,18,.0026)
        rod(s,"silver",e-d*.021,e+d*.016,.023,18,.0024)
        p=a.lerp(b,.288)-vec((.009,.018,.028))
        bright_bolt(s,p+vec(X)*(.084*j),vec(X)*j,.019,"steel","char")
        rod(s,"cast",p,p+vec(X)*(.086*j),.027,24,.0016)
    rod(s,"steel",a,a-vec(Y)*.481,.032,24,.004)
    rod(s,"cast",a-vec(Y)*.439,a-vec(Y)*.88,.038,28,.003)
    for t in (.03,.334,.44,.661,.826):
        strut_band(s,a-vec(Y)*t,Y,.042,"silver",.026)
    primer_loom(s,((-.197,2.051,1.883),(-.238,2.348,1.756)),
                ((-.173,2.561,1.919),(-.134,3.862,1.909)),(.023,0.,0.))
    for t in (.152,.229,.336,.478,.814,.921):
        strut_band(s,a.lerp(b,t),d,.047,"nickel",.02)
    for j in (-1,1):
        v=vec(X)*(.033*j)
        cast_link(s,"cast",b+v,b+v+vec((0.,.056,.009)),X,.037,.029,.003)
        hose(s,"cable",[(.188,3.413+.065*j,1.88),(.228,3.741,1.843),
                        (.184,3.992,1.711),(.132,4.043,1.634)],.008)
    painted_surface(lining)
    flush(s)


def optical_tone(x,y,z):
    a=.531+.453*math.cos(13.1*x-2.004*y)
    b=.487+.418*math.sin(x*15.367+y*11.835+z)
    return (.224+.297*a,.309+.204*b,.429+.078*a-.185*b,1.)


def chin_glass(root):
    shell=batch(root,"chin_surround")
    lens=batch(root,"chin_optics")
    hues=[]
    for side in (1,-1):
        top=[(0.,1.193,1.648),(.187,1.368,1.616),(.184,1.751,1.602),
             (.139,1.935,1.577),(0.,1.97,1.571)]
        bottom=[(0.,1.367,1.545),(.159,1.534,1.499),(.166,1.734,1.499),
                (.124,1.893,1.53),(0.,1.899,1.535)]
        upper=[vec((side*x,y,z))for x,y,z in top]
        raised=[p+vec((0.,-.034,.098))for p in upper]
        lower=[vec((side*x,y,z))for x,y,z in bottom]
        grid(shell,"deep",[upper,raised],reverse=side<0,smooth=False)
        plate(shell,"window",lower,side>0)
        for j in range(4):
            rows=[]
            for v in line(0.,1.,5):
                left=upper[j].lerp(lower[j],v)
                right=upper[j+1].lerp(lower[j+1],v)
                row=[left.lerp(right,t)for t in line(0.,1.,12)]
                rows.append(row)
                for p in row:
                    hues.extend(optical_tone(*p))
            grid(lens,"optical",rows,reverse=side>0)
            if j or side>0:
                conduit(shell,"fastener",[upper[j],lower[j]],.005,8)
            conduit(shell,"grey",[upper[j],upper[j+1]],.0051,8)
            conduit(shell,"silver",[lower[j],lower[j+1]],.0041,8)
        for r in range(1,6):
            path=[]
            for t in line(0.,1.,9):
                q=upper[0].lerp(upper[1],t).lerp(lower[0].lerp(lower[1],t),r/6.)
                path.append(q)
            conduit(shell,"cool",path,.00069,6)
    flush(lens,hues,16)
    flush(shell)


def nose_assembly(root):
    wheels(root)
    forward_gear(root)
    nose_bay(root)
    chin_glass(root)


# Assembly: landing_struts
def aft_oleo(s,side):
    x=vec((side,0.,0.))
    c=vec((side*1.909,9.923,.404))
    z=vec((-side*.081,.279,1.)).normalized()
    rod(s,"cast",c-.053*x,c+.131*x,.072,39,.006)
    rod(s,"fastener",c-.119*x,c-.037*x,.028,32,.003)
    block(s,"cast",c+z*.038,(.115,.159,.137),.019,z,x)
    # Main axle collar and compression split between the boot and chrome.
    profile=[(.016,.064),(.088,.066),(.099,.062),(.11,.052),(.121,.051),(.207,.051),
             (.215,.082),(.228,.084),(.238,.081),(.25,.087),(.279,.084),
             (.316,.078),(.354,.081),(.388,.079),(.436,.083),(.461,.079),
             (.509,.081),(.56,.081),(.586,.079),(.608,.084),(.649,.093),
             (.701,.095),(.795,.084),(1.664,.094),(1.807,.087)]
    keys=["cast","cast","hub","silver","chrome","steel","nickel","char",
          "steel","char","char","charcoal","charcoal","char","char","charcoal",
          "steel","dark","cast","cast","hub","cast","charcoal","cast"]
    revolve(s,keys,c,z,profile,61)
    for j in range(6):
        t=.256+.06*j
        strut_band(s,c+t*z,z,.088 if j in (0,3,5)else .083,
                   "steel" if j in (1,4)else "char",.013)
    for t,r,key in ((.614,.105,"nickel"),(.784,.101,"cast"),(1.122,.093,"silver"),
                    (1.242,.099,"steel"),(1.462,.101,"cast"),(1.588,.105,"cast")):
        strut_band(s,c+t*z,z,r,key,.037)
    p=c+z*.246
    n=.53*x-.848*vec(Y)
    rod(s,"char",p,p+n*.159,.021,21,.0026)
    rod(s,"nickel",p+n*.131,p+n*.163,.025,17,.0024)
    rod(s,"amber",p+n*.162,p+n*.192,.0236,19,.003)
    for i in (-1,1):
        a=c+x*(.022*i)-z*.066
        bright_bolt(s,a,(0.,0.,-1.),.011)
    p=c+z*1.687
    rod(s,"steel",p-.149*x,p+.235*x,.099,36,.004)
    for j in range(3):
        strut_band(s,p+x*(.148*(j-1)),x,.104,"cast",.05)
    rod(s,"cast",c+z*.694,c+z*.694-vec(Y)*.158,.057,29,.004)
    rod(s,"dark",c+z*.739,c+z*.739-vec(Y)*.15,.034,26,.002)


def cast_arm(s,a,b,front,widths):
    # A gentle rolled arris catches light along the length of the brace.
    d=(b-a).normalized()
    w=d.cross(front).normalized()
    f=w.cross(d)
    rows=[]
    for t in intervals([k[0]for k in widths],.029):
        hw,depth=spline(widths,t)
        path=[]
        for angle in line(0.,TAU,32)[:-1]:
            x,y=math.cos(angle),math.sin(angle)
            x=math.copysign(abs(x)**.387,x)
            y=math.copysign(abs(y)**.61,y)
            path.append(a.lerp(b,t)+w*(hw*x)+f*(depth*y))
        rows.append(path)
    grid(s,"cast",rows,True,True,True)


def fork_cast(s,side,q,r,edge):
    # The arched opening in the upper fork is cut all the way through
    # the casting, framing a dark bush and the lower cross pin.
    d=(r-q).normalized()
    f=edge.cross(d).normalized()
    w=d.cross(f)
    rows=[]
    contour=[(-.077,-.021),(-.043,-.021),(-.038,.008),(-.034,.066)]
    contour.extend((.034*math.sin(a),.066+.057*math.cos(a))
                   for a in line(-PI/2,PI/2,20)[1:])
    contour.extend([(.038,.008),(.043,-.021),(.077,-.021),(.082,-.017),
                    (.083,.02),(.074,.114),(.069,.162),(.061,.183),
                    (.049,.212),(.032,.227),(-.032,.227),(-.049,.212),
                    (-.061,.183),(-.069,.162),(-.074,.114),(-.083,.02),(-.082,-.017)])
    for dz,edge in ((-.042,.002),(-.04,0.),(.037,0.),(.044,.00197)):
        row=[]
        for i,(x,y)in enumerate(contour):
            sign=1 if 1<=i<=25 else -1
            x+=edge*sign*(1. if x>0 else -1.)*min(1.,abs(x)/.034)
            y+=edge*sign*ease(.025,.123,y)
            row.append(q+w*x+d*y+f*dz)
        rows.append(row)
    grid(s,"cast",rows,True,True)
    for j in (1,-1):
        p=q+w*(j*.059)
        rod(s,"cast",p-.019*w,p+.019*w,.041,29,.0029)
        rod(s,"steel",p-.021*w,p+.021*w,.032,23,.002)
        bright_bolt(s,p+w*(.023*j),j*w,.024,"silver","char")
        # Raised beads run up the fork between pairs of visible fasteners.
        beads=[q+w*(j*x)+d*y+f*.042 for x,y in
               ((.064,-.014),(.061,.026),(.055,.094),(.043,.141),(.028,.173))]
        conduit(s,"hub",beads,.0051,11)
        p=q+w*(.053*j)+d*.036+f*.044
        bright_bolt(s,p,f,.0074,"silver","steel")
    rod(s,"char",q-.086*w,q+.086*w,.032,29,.002)
    rod(s,"nickel",q-.018*w,q+.018*w,.047,26,.002)
    rod(s,"steel",q+.053*d,q+.092*d,.024,21,.002)
    strut_band(s,q+.059*d,d,.027,"silver",.012)
    bright_bolt(s,q+.049*f,f,.013,"silver","char")
    p=q+.21*d
    rod(s,"hub",p-.081*w,p+.081*w,.042,24,.003)
    for j in (-1,1):
        rod(s,"nickel",p+w*(.061*j),p+w*(.079*j),.028,18,.0016)
        bright_bolt(s,p+w*(.081*j),j*w,.019,"silver","steel")
        bright_bolt(s,p+w*(.038*j)+.047*f,f,.011,"hub","steel")


def tie_horns(s,side):
    w=vec(X)
    x=w*side
    p=vec((side*1.894,9.922,1.016))
    q=vec((side*1.968,9.496,1.499))
    r=vec((side*2.029,9.231,1.765))
    u=vec((side*2.063,9.177,2.119))
    d=(q-p).normalized()
    g=(r-q).normalized()
    f=w.cross(d).normalized()
    b=d.cross(f)
    # Tapered lower link and a projecting horseshoe on a darker backing.
    cast_arm(s,p,q,f,[(0.,.033,.022),(.037,.044,.029),(.109,.044,.034),
                      (.241,.032,.029),(.847,.033,.029),(.927,.037,.031),(1.,.025,.024)])
    fork_cast(s,side,q,r,w)
    cast_arm(s,q+.183*g,r,w.cross(g),[(0.,.054,.041),(.071,.064,.042),
             (.37,.06,.043),(.683,.065,.045),(1.,.064,.05)])
    cast_arm(s,r-g*.013,u,-vec(Y),[(0.,.055,.044),(.106,.067,.058),
             (.217,.063,.053),(.915,.052,.047),(1.,.061,.052)])
    for j in (-1,1):
        a=r-.15*g+w*(.039*j)+f*.039
        c=r+w*(.042*j)+f*.033
        e=u+w*(.041*j)-vec(Y)*.046
        conduit(s,"hub",[a,c,e],.0075,13)
        p0=r-.076*g+w*(.028*j)+f*.049
        bright_bolt(s,p0,f,.0125,"cast","steel")
        rod(s,"steel",p0+f*.004,p0+f*.018,.0064,12)
    # The front profile has a recessed pivot, an almost round raised pad
    # and two pierced ears bridging to the darker tube behind the strut.
    aft=vec((side*1.858,10.101,.993))
    cast_link(s,"hub",p,aft,b,.117,.126,.011)
    rod(s,"steel",p-.093*b,p+.093*b,.037,31,.004)
    rod(s,"cast",p-.064*b,p+.064*b,.043,31,.003)
    for j in (-1,1):
        a=p+.053*b*j
        cast_link(s,"cast",a-d*.006,a+.099*d,b,.061,.029,.004)
        rod(s,"cast",a-b*.019,a+.022*b,.053,26,.004)
        bright_bolt(s,a+b*(j*.041),b*j,.022,"silver","char")
        point=p+f*.049+b*j*.044
        bright_bolt(s,point,f,.0084,"nickel","steel")
    p0=p+f*.054-d*.031
    rod(s,"cast",p0-f*.044,p0+f*.029,.05,37,.004)
    rod(s,"steel",p0+f*.026,p0+f*.032,.036,34,.0018)
    bright_bolt(s,p0+f*.033,f,.027,"silver","char")
    rod(s,"dark",p0-.023*b+f*.045,p0+.023*b+f*.045,.0052,12)
    hose(s,"cable",[p-x*.067,p-x*.154+f*.039,
                     aft-x*.126-vec(Z)*.177,aft-x*.067-vec(Z)*.164],.0085)
    cast_link(s,"cast",p+.086*d,p+.136*d,b,.072,.041,.005)
    for j in (-1,1):
        a=vec((side*(1.958+.034*j),10.098,.927))
        m=vec((side*(1.939+.034*j),10.205,.677))
        c=vec((side*(1.918+.034*j),9.992,.479))
        cast_link(s,"steel",a,m,x,.046,.019,.005)
        cast_link(s,"steel",m,c,x,.046,.021,.004)
    # A bridge behind the dark boot joins the two small links to the tube.
    a=vec((1.958*side,10.098,.927))
    b0=vec((1.865*side,10.073,.927))
    cast_link(s,"steel",b0,a,x,.051,.122,.003)
    rod(s,"steel",a-x*.072,a+x*.071,.03,29,.0031)
    for sign in (1,-1):
        bright_bolt(s,a+x*(sign*.073),x*sign,.022,"silver","char")
    c=vec((1.918*side,9.992,.479))
    rod(s,"cast",c-x*.062,c+x*.06,.032,27,.0024)
    for sign in (1,-1):
        bright_bolt(s,c+x*(sign*.061),x*sign,.019,"hub","char")
    a=vec((1.847*side,9.342,1.891))
    lower=vec((1.846*side,9.982,1.18))
    axis=(lower-a).normalized()
    rod(s,"steel",a,lower,.036,31,.003)
    rod(s,"primer",a,a.lerp(lower,.511),.051,33,.004)
    for t in line(.326,.508,7):
        strut_band(s,a.lerp(lower,t),axis,.054,"silver",.011)
    rod(s,"steel",lower-x*.089,lower+x*.087,.042,26,.003)
    rod(s,"nickel",lower+.047*f,lower+.056*f,.044,39,.002)
    bright_bolt(s,lower+.059*f,f,.023,"hub","char")


def gear_braid(s,side):
    # Independent harness runs behind each tyre.
    for j in range(3):
        x=(1.825+.031*j)*side
        p=(x,10.023+.019*j,.356)
        hose(s,"cable",[p,(x,10.354,.348),(x,10.045,.639),
                         (x,10.203-.013*j,.922)],.0094)
        hose(s,"steel" if j==1 else "cable",[(x,10.203-.013*j,.922),
             (x,10.416,1.189),(x,9.835,1.603),(x+.094*side,10.246,1.947)],.0095)
    a=vec((1.838*side,9.99,.369))
    block(s,"cast",a,(.15,.104,.068),.007)
    a=vec((1.854*side,10.177,.914))
    block(s,"char",a,(.116,.055,.083),.0043)
    for t in (.719,.941,1.27):
        p=vec((1.894*side,10.025+.15*(t-.7),t))
        block(s,"steel",p,(.116,.092,.04),.005)
        bright_bolt(s,p-vec((.062*side,0.,0.)),(-side,0.,0.),.008)
    d=vec((1.985*side,9.86,1.398))
    b=vec((1.979*side,9.257,2.112))
    rod(s,"steel",d,b,.019,18)
    for t in line(.44,.836,8):
        strut_band(s,d.lerp(b,t),b-d,.027,"silver",.012)


def landing_struts(root):
    oleos=batch(root,"main_oleos")
    link=batch(root,"main_braces")
    harness=batch(root,"brake_lines")
    for side in (-1,1):
        aft_oleo(oleos,side)
        tie_horns(link,side)
        gear_braid(harness,side)
    flush(oleos)
    flush(link)
    flush(harness)


# Assembly: wheel_bays
def main_cavity(s,side):
    # Form the ledge from the actual opening cut into the lower wing.
    edge_a=intervals([1.916,2.063,2.224,2.531],.017)
    edge_b=line(8.851,10.728,54)
    points=[(x,8.851)for x in edge_a[:-1]]
    points.extend((2.531,y)for y in edge_b[:-1])
    points.extend((x,10.728)for x in reversed(edge_a[1:]))
    points.extend((1.916,y)for y in reversed(edge_b[1:]))
    seal=[]
    cuff=[]
    wall=[]
    ceiling=[]
    for x,y in points:
        p=wing_surface(side,x,y,-1)
        f=ease(2.331,2.531,x)
        j=ease(9.038,8.851,y)+ease(10.481,10.728,y)
        displacement=1.944+.09*(x-2.24)-.066*ease(10.21,10.728,y)
        q=vec(((x-.031*f)*side,y+.061*j*(9.82-y),displacement+.089*f+.032*j))
        e=vec(((x*.82+.178*2.236)*side,9.789+(y-9.789)*.919,q.z+.037))
        seal.append(p)
        cuff.append(q)
        wall.append(e)
        ceiling.append(vec((e.x,e.y,2.307)))
    edge=[[p.lerp(q,t)+vec((.015*side*math.sin(PI*t),0.,0.))
           for p,q in zip(seal,cuff)]for t in line(0.,1.,7)]
    grid(s,"ext",edge,True,reverse=side>0)
    grid(s,["primer","hub"],[cuff,wall,ceiling],True,reverse=side>0)
    plate(s,"cast",ceiling,side>0)
    for j in range(7):
        y=9.087+.235*j
        block(s,"primer",(2.22*side,y,2.261),(.42,.064,.108),.008)
        block(s,"steel",(2.241*side,y,2.217),(.274,.043,.021),.004)
    for j in range(3):
        x=(2.252+j*.043)*side
        rod(s,"steel" if j==1 else "black",(x,9.023,2.158),(x,10.531,2.158),.011,12)
        for y in (9.035,9.504,10.022,10.493):
            strut_band(s,(x,y,2.158),Y,.013,"silver",.015)
    # Transition into the inboard blister. The underside has a broad turn
    # before the more abrupt ridge on either end of the well.
    shapes=[]
    for y in (8.851,10.728):
        curve=[]
        for t in line(0.,1.,24):
            p=skin_uv("flank",side,(y,.637*(1.-t)))
            q=wing_surface(side,1.926+.591*t,y,-1)
            d=p.lerp(q,ease(.02,.77,t))
            d.z-=.128*math.sin(t*PI)
            d.x-=side*.022*(1.-ease(0.,.119,t))
            curve.append(d)
        shapes.append(curve)
    for j,edge in enumerate(shapes):
        rows=[]
        for k in line(0.,1.,18):
            row=[]
            for i,p in enumerate(edge):
                t=i/(len(edge)-1)
                depth=.623 if j else .684
                y=p.y+(-1. if not j else 1.)*depth*k
                if t<.375:
                    final=skin_uv("flank",side,(y,.637*(1.-t/.375)))
                    final.x-=side*(.0013+.021*(1.-ease(0.,.119,t)))
                else:
                    final=wing_surface(side,1.872+.645*(t-.375)/.625,y,-1)
                    final.z+=.0011
                p0=vec((p.x,y,p.z))
                row.append(p0.lerp(final,ease(0.,1.,k)))
            rows.append(row)
        grid(s,"ext",rows,reverse=(side<0)!=(j>0))
        # The cast rim must follow the sloping root to the skin at the top.
        # A fixed-width flange would leave a slit at the inboard corner.
        bottom=[vec((p.x,p.y,wing_surface(side,max(1.872,abs(p.x)),p.y,-1).z+.009))
                for p in edge]
        grid(s,"dark",[edge,bottom],reverse=(j>0)!=(side>0))


def gear_fairing(s,side):
    # The upper fairing runs from a broad return just below the lip of
    # the wing down to a narrow rolled edge above the removable panel.
    # In a near head-on photograph the little forward hollow stands out
    # as a dark crescent between the outboard shutter and the leg.
    slices=[]
    stops=[(8.742,2.345,2.113,.11,.096),
           (8.843,2.342,2.035,.184,.144),
           (8.983,2.334,1.972,.211,.204),
           (9.149,2.346,1.961,.19,.216),
           (9.277,2.368,1.942,.166,.242),
           (9.845,2.354,1.938,.179,.240),
           (10.32,2.351,1.937,.181,.247),
           (10.524,2.357,1.947,.163,.253),
           (10.692,2.353,2.016,.148,.161),
           (10.832,2.296,2.079,.104,.129)]
    for y in intervals([row[0]for row in stops],.037):
        e,c,w,h=spline(stops,y)
        row=[]
        for theta in line(0.,TAU,52)[:-1]:
            sn,cs=math.sin(theta),math.cos(theta)
            u=cs*(.868+.132*sn)
            x=e+w*u
            z=c+h*(.409+.587*sn+.362*u+.129*u*u)
            row.append((side*x,y,z))
        slices.append(row)
    grid(s,"ext",slices,True,True,side>0)
    # The aperture is asymmetric. A curved dark floor and concentric
    # rounded lip continue into the light catching the shoulder.
    points=[]
    for t in line(0.,1.,29)[:-1]:
        points.append(bez((2.169,1.875),(2.184,1.991),(2.296,2.069),(2.474,2.077),t))
    for t in line(0.,1.,29)[:-1]:
        points.append(bez((2.474,2.077),(2.411,2.001),(2.275,1.908),(2.169,1.875),t))
    contour=[]
    for f,h in ((1.01,.348),(1.124,.246),(1.15,.149),(1.1,.063),(1.04,.009),(1.,0.),(.902,.003),
                (.857,.011),(.819,.041),(.706,.069),(.401,.073)):
        row=[]
        for x,z in points:
            x=lerp(2.304,x,f)
            z=lerp(1.977,z,f)
            u=(x-2.169)/.305
            y=8.837-.162*u-.019*math.sin(PI*u)+h
            z+=.023+.112*ease(.041,.342,h)*(1.-.251*u)
            x+=.066*ease(.111,.333,h)*(1.-u)
            row.append((side*x,y,z))
        contour.append(row)
    grid(s,["ext","ext","ext2","ext2","ext2","panel","grey","deep","shadow","black"],contour,True,True,side>0)
    for pos in (.262,.696,.877):
        p=scab_point(side,pos,.022,1.)-.013*vec((side,0.,0.))
        q=p+vec((-.003*side,.002,.087))
        d=vec(Y)
        cast_link(s,"primer",p,q,d,.052,.043,.006)
        rod(s,"char",p-.068*d,p+.068*d,.018,17,.0017)
        for j in (1,-1):
            bright_bolt(s,p+.068*j*d,j*d,.015,"cast","nickel")


def scab_point(side,u,t,inside=0.):
    # More of the undulating rim appears from the back. In the side
    # photograph the step is an angular fold in the metal, followed by
    # a lip that turns back out towards the camera.
    x1,y1,z1,x2,y2,z2=spline((
        (0.,2.287,9.173,1.885,2.271,10.388,1.901),
        (.052,2.298,9.123,1.867,2.255,10.489,1.884),
        (.134,2.291,9.102,1.832,2.24,10.557,1.854),
        (.398,2.235,9.202,1.655,2.193,10.591,1.632),
        (.546,2.206,9.287,1.554,2.163,10.598,1.541),
        (.598,2.196,9.314,1.526,2.161,10.521,1.517),
        (.672,2.194,9.371,1.469,2.177,10.378,1.462),
        (.697,2.194,9.384,1.453,2.186,10.385,1.446),
        (.841,2.202,9.418,1.371,2.205,10.432,1.342),
        (.966,2.22,9.456,1.311,2.219,10.348,1.263),
        (1.,2.231,9.528,1.299,2.224,10.291,1.237)),t)
    arc=math.sin(PI*u)
    x=lerp(x1,x2,u)+(.013+.011*math.sin(t*PI))*arc
    y=lerp(y1,y2,u)+.024*arc*math.sin(PI*t)
    z=lerp(z1,z2,u)-.013*arc+.007*arc*math.sin(PI*t)
    return vec((side*(x-.022*inside),y,z+.005*inside))


def scab_door(s,side):
    outer=[]
    inner=[]
    for t in line(0.,1.,28):
        path=line(0.,1.,44)
        outer.append([scab_point(side,u,t)for u in path])
        inner.append([scab_point(side,u,t,1.)for u in path])
    grid(s,"ext",outer,reverse=side>0)
    grid(s,"hub",inner,reverse=side<0)
    follow_loop(s,"grey",outer,inner,side>0)
    for t in (.045,.963):
        path=[scab_point(side,u,t)for u in line(.031,.975,49)]
        conduit(s,"grey",path,.00382,9)
    for t in (.144,.897):
        for u in line(.096,.927,13):
            p=scab_point(side,u,t)
            n=vec((side,0.,.066))
            bright_bolt(s,p,n,.0047,"grey","deep")
    for t in (.135,.891):
        path=[scab_point(side,u,t,1.)for u in line(.05,.959,34)]
        conduit(s,"cast",path,.013,11)
    # The forward inside corner is framed by a serpentine cast brace.
    d=vec((side,0.,0.))
    e=vec(Y)
    lip=[scab_point(side,.017,t,1.)-d*(.011+.019*math.sin(t*PI))
         for t in line(.062,.972,27)]
    conduit(s,"hub",lip,.0127,14)
    for i in (2,6,13,17,21,24):
        rod(s,"primer",lip[i]-.021*e,lip[i]+.017*e,.0182,18,.002)
        bright_bolt(s,lip[i]-.022*e,-e,.0098,"steel","cast")
    for i,j in ((3,9),(10,18),(18,24)):
        a,b=lip[i],lip[j]
        q=a.lerp(b,.4)-d*.033
        cast_link(s,"cast",a,q,e,.026,.019,.002)
        cast_link(s,"hub",q,b,e,.027,.021,.002)
        bright_bolt(s,q-.012*e,-e,.0077,"nickel","char")
    for u in (.107,.461,.864):
        p=scab_point(side,u,.111,1.)-.012*d
        q=scab_point(side,u,.856,1.)
        r=p+vec((-.112*side,.017,0.))
        hinge_bracket(s,r,p,side,.084)
        for i in range(8):
            t=.179+i*.092
            n=vec((-side,0.,.433))
            bright_bolt(s,scab_point(side,u,t,1.),n,.008,"primer","fastener")
        block(s,"cast",q-vec(X)*(.014*side),(.047,.076,.062),.0045)


def balance_point(side,u,t,inside=0.):
    x=3.057-.461*u
    y=lerp(*vent_bounds(x),t)
    z=wing_surface(side,x,y,-1).z
    return vec((side*x,y+.014*(1.-2.*t),z-.008-.019*math.sin(PI*u)+.026*inside))


def balance_door(root,s,side):
    # Light catches the metal lip of this smaller door outboard of the wheel.
    xs=line(2.58,3.066,20)
    aa,ab=vent_bounds(xs[0])
    ba,bb=vent_bounds(xs[-1])
    path=[(x,vent_bounds(x)[0])for x in xs[:-1]]
    path.extend((xs[-1],y)for y in line(ba,bb,20)[:-1])
    path.extend((x,vent_bounds(x)[1])for x in reversed(xs[1:]))
    path.extend((xs[0],y)for y in line(ab,aa,20)[:-1])
    lip=[wing_surface(side,x,y,-1)for x,y in path]
    lo=[vec((p.x,p.y,2.203))for p in lip]
    rim=[vec((p.x*.853+.416*side,9.849+.877*(p.y-9.849),2.221))for p in lip]
    high=[vec((p.x,p.y,2.289))for p in rim]
    grid(s,["grey","primer","char"],[lip,lo,rim,high],True,reverse=side>0)
    plate(s,"slot",high,side>0)
    for j in range(10):
        y=9.56+.068*j
        block(s,"dark",(2.815*side,y,2.27),(.295,.018,.045),.002,(0.,-.247,1.))
    for x in (2.626,3.021):
        for i in range(4):
            y=9.499+.209*i-.232*(x-2.815)
            bright_bolt(s,(x*side,y,2.209),(0.,0.,-1.),.013)
    c=vec((3.063*side,9.749,2.162))
    axis=joint(root,"outboard_door",c,"liftFan",(0.,-side,0.),65.2,
               sequence=[0.,0.,.403,0.,.691,1.,1.,1.])
    pane=batch(axis,"vent_cover")
    outside=[]
    inside=[]
    for u in line(0.,1.,21):
        outside.append([balance_point(side,u,t)for t in line(0.,1.,37)])
        inside.append([balance_point(side,u,t,1.)for t in line(0.,1.,37)])
    grid(pane,"ext",outside,reverse=side>0)
    grid(pane,"deep",inside,reverse=side<0)
    follow_loop(pane,"grey",outside,inside,side>0)
    for u in (.115,.886):
        edge=[balance_point(side,u,t,1.)for t in line(.063,.937,32)]
        conduit(pane,"primer",edge,.008,9)
    for t in (.187,.818):
        p=balance_point(side,.019,t,1.)
        rod(pane,"steel",p-vec(Y)*.062,p+vec(Y)*.062,.017,15,.0024)
        block(pane,"cast",p+vec((-.039*side,0.,.006)),(.053,.081,.019),.003)
    for j,(u1,u2) in enumerate(((.297,.438),(.438,.638),(.638,.731))):
        rows=[]
        for u in line(u1,u2,8):
            row=[]
            dz=.022*math.cos(u*79.)
            for t in line(.215+dz,.791-dz,20):
                row.append(balance_point(side,u,t)-vec(Z)*.003)
            rows.append(row)
        grid(pane,"grain" if j==1 else "lateral",rows,reverse=side>0)
    painted_surface(pane)


def wheel_bays(root):
    bays=batch(root,"main_wells")
    door=batch(root,"main_covers")
    outlet=batch(root,"outboard_vents")
    for side in (-1,1):
        main_cavity(bays,side)
        gear_fairing(bays,side)
        scab_door(door,side)
        balance_door(root,outlet,side)
    painted_surface(bays)
    painted_surface(door)
    painted_surface(outlet)


# Assembly: crew_station
def tub_rail(root):
    # The rail follows the actual open edge. The aft end rises into a bow
    # before rolling over into the darker inner lining of the cockpit.
    s=batch(root,"cockpit_sill")
    close=[nose_surface("brow",1,1.669,t)for t in line(0.,1.,23)[:-1]]
    close.extend(bow_rail(1,y)for y in intervals([1.669,1.977,2.851,3.948],.027)[:-1])
    close.extend(bubble_edge(1,3.948,t)for t in line(1.,0.,40))
    close.extend([vec((-p.x,p.y,p.z))for p in reversed(close[1:-1])])
    path=[close]
    for i,b,d,h in ((0,.993,.001,.009),(1,.979,.003,.049),(2,.917,.044,.067),
                    (3,.898,.052,.078),(4,.867,.067,.108),(5,.806,.097,.177)):
        # Total contraction is greater at the sides. Leave the rounded high
        # crown behind the seat where it shows above the lower channels.
        ring=[]
        for p in close:
            u=(p.y-1.669)/2.627
            q=vec((p.x*b,p.y+d*(1.-2.*u),p.z-h))
            q.z+=.01*ease(2.96,3.39,p.z)*i/5.
            ring.append(q)
        path.append(ring)
    for b,d,h in ((.793,.111,2.351),(.732,.132,2.172),(.694,.154,1.983)):
        path.append([vec((p.x*b,p.y+d*(1.-2.*(p.y-1.669)/2.627),h))for p in close])
    grid(s,["seal","dark","coal","glove","seal","groove","coal","console","ink"],
         path,True)
    plate(s,"console",path[-1])
    conduit(s,"grey",path[3],.0047,9,False,True)
    conduit(s,"seal",path[4],.0079,11,False,True)
    conduit(s,"bezel",path[6],.004,8,False,True)
    for side in (-1,1):
        axis=vec((-side,0.,0.))
        for i,y in enumerate(line(1.97,3.895,19)):
            p=bow_rail(side,y)
            center=vec((p.x*.88,y,p.z-.102))
            n=(axis+.58*vec(Z)).normalized()
            if i in (1,5,11,16):
                block(s,"steel",center,(.043,.073,.052),.005)
                block(s,"char",center+axis*.023,(.01,.042,.021),.004)
                for j in (-1,1):
                    bright_bolt(s,center+axis*.023+vec(Y)*(.026*j),axis,.0071)
            else:
                bright_bolt(s,center+n*.005,n,.0061,"fastener","seal")
        for y in (2.257,2.482,2.859,3.223,3.581,3.87):
            p=bow_rail(side,y)
            a=vec((p.x*.79,y,p.z-.169))
            b=vec((p.x*.707,y,2.141))
            cast_link(s,"bezel",a,b,Y,.037,.029,.003)
            bright_bolt(s,a+axis*.012,axis,.0083,"fastener","seal")
        for k in range(3):
            a=[]
            for y in line(2.216,3.945,59):
                p=bow_rail(side,y)
                a.append((p.x*.75,y,p.z-.155-.02*k-.038*math.sin(5*(y-2.145))**2))
            conduit(s,"cable" if k!=1 else "glove",a,.0072,10)
            if not k:
                for i in (6,20,31,45,52):
                    p=vec(a[i])-vec(Z)*.02
                    block(s,"ink",p,(.027,.021,.067),.0031)
    painted_surface(s)


def tub(root):
    tub_rail(root)
    arch=batch(root,"rear_bulkhead")
    # Decorative rear screen, dark decking, two brackets and a short loom.
    for side in (-1,1):
        rows=[]
        for t in line(0.,1.,24):
            row=[]
            for u in line(0.,1.,48):
                p=bubble_edge(side,3.948,u)
                c=vec((p.x*.81,p.y-.083,p.z-.142))
                edge=vec((p.x*.728,3.831+.017*u,2.598))
                row.append(edge.lerp(c,t))
            rows.append(row)
        grid(arch,"coal",rows,reverse=side<0)
        for j in (2,6,18,22):
            conduit(arch,"glove" if j!=22 else "bezel",rows[j][:-4],.0081,11)
        for j in (6,34):
            chain=[r[j]for r in rows]
            conduit(arch,"seal",chain,.0122,12)
        d=vec((side,0.,0.))
        block(arch,"ink",(side*.211,3.939,2.531),(.39,.294,.177),.026)
        block(arch,"console",(side*.274,3.883,2.838),(.219,.136,.416),.032,(0.,.488,.876))
        up=vec((0.,.543,.84))
        p=vec((side*.321,3.916,2.883))
        block(arch,"bezel",p,(.12,.155,.161),.013,up)
        for i in range(5):
            q=p+vec((0.,-.073,.052))+up*((i-2)*.023)
            block(arch,"ink",q,(.086,.012,.009),.003,up)
        hose(arch,"cable",[p+d*.056,(side*.412,4.023,2.989),
                           (side*.402,4.067,3.115),(side*.159,4.086,3.124)],.014)
        for k in (0,1):
            p=vec((side*(.241+.117*k),3.844,2.595))
            q=vec((side*(.237+.084*k),4.088,3.093))
            rod(arch,"ink",p,q,.025,26,.004)
            for t in (.33,.68,.89):
                strut_band(arch,p.lerp(q,t),q-p,.031,"steel",.018)
        block(arch,"console",(side*.37,3.716,2.534),(.15,.192,.166),.014)
        for j in range(4):
            bright_bolt(arch,(side*.371,3.668+j*.036,2.618),Z,.0071)
    block(arch,"groove",(0.,4.082,3.117),(.417,.141,.093),.022,(0.,.562,.825))
    block(arch,"bezel",(0.,4.088,3.166),(.222,.102,.034),.012,(0.,.562,.825))
    flush(arch)


def brace_point(side,t,d,lift):
    y=2.849+.011*t*t+d
    p=canopy_point(side,y,t)
    dx=canopy_point(side,y,t+.001)-canopy_point(side,y,t-.001)
    dy=canopy_point(side,y+.001,t)-canopy_point(side,y-.001,t)
    return p-dx.cross(dy).normalized()*lift*side


def canopy_bow(root):
    parent=by_name("windscreen")[0]
    hoop=batch(parent,"canopy_bow")
    for side in (-1,1):
        rows=[]
        for t in line(0.,.918,65):
            r=1.+ease(.591,.864,t)*.327
            section=[(-.029,.009),(-.026,.006),(-.022,.005),(.019,.005),(.026,.007),
                     (.029,.011),(.028,.022),(.022,.033),(.017,.037),(-.017,.037),
                     (-.024,.034),(-.029,.024)]
            rows.append([brace_point(side,t,d*r,h)for d,h in section])
        grid(hoop,"ink",rows,True,True,reverse=side>0)
        for d,h in ((-.022,.036),(.024,.033)):
            chain=[brace_point(side,t,d,h)for t in line(0.,.895,49)]
            conduit(hoop,"seal",chain,.0034,9)
        for y in (1.966,3.811):
            t=.644 if y<2. else .694
            p=canopy_point(side,y,t)
            n=(canopy_point(side,y,t+.001)-canopy_point(side,y,t-.001)).normalized()
            f=(canopy_point(side,y+.001,t)-canopy_point(side,y-.001,t)).normalized()
            v=n.cross(f).normalized()*side
            block(hoop,"bronzed",p-v*.016,(.123,.049,.006),.002,v,n)
            block(hoop,"cream",p-v*.012,(.115,.041,.004),.0015,v,n)
            block(hoop,"ink",p-v*.021,(.126,.038,.004),.0015,v,n)
        # Latch rails and small blanking plates sit inside the return.
        for t in (.915,.961):
            chain=[canopy_point(side,y,t,1.)for y in line(1.881,3.851,61)]
            conduit(hoop,"coal" if t<.9 else "bezel",chain,.0076,11)
        d=vec((side,0.,0.))
        for j,y in enumerate(line(2.135,3.873,10)):
            p=canopy_point(side,y,.934,1.)
            if j in (0,3,6,9):
                block(hoop,"ink",p-d*.009,(.034,.074,.058),.006,(0.,-.08,1.))
                rod(hoop,"nickel",p-d*.019,p-d*.029,.011,13,.0016)
                rod(hoop,"char",p-d*.024,p-d*.031,.0061,10)
            else:
                bright_bolt(hoop,p-d*.005,-d,.0054,"steel","char")
        chain=[canopy_point(side,3.918,t,1.)for t in line(0.,.949,54)]
        conduit(hoop,"console",chain,.0148,15)
        for t in (.173,.381,.651,.795):
            p=canopy_point(side,3.91,t,1.)
            bright_bolt(hoop,p-vec(Y)*.006,-vec(Y),.009,"glove","coal")
        p=canopy_point(side,3.865,.726,1.)-d*.008
        block(hoop,"ink",p-d*.014,(.034,.109,.098),.009,(0.,.25,1.))
        block(hoop,"steel",p-d*.033,(.008,.073,.051),.003,(0.,.25,1.))
        rod(hoop,"cast",p-d*.034,p-d*.041,.012,14,.002)
    painted_surface(hoop)


def hood_links(root):
    # A pair of sliding props fills the front of the opened hood. Cosmetic
    # travel is matched to the shift and pitch of the moving frame.
    shift=vec((0.,-.049,.178))
    axis=shift.normalized()
    schedule=[0.,0.,.153,1.,.248,1.,.407,0.,1.,0.]
    moving=joint(root,"canopy_slide",(0.,1.821,2.562),"canopy",X,0.,shift,schedule)
    base=batch(root,"sill_guides")
    links=batch(moving,"sill_arms")
    clamp_body=batch(by_name("windscreen")[0],"hood_anchors")
    for side in (1,-1):
        p=vec((.145*side,1.821,2.562))
        c=p-axis*.069
        profile=[(-.208,.041),(-.181,.044),(-.174,.041),(-.101,.041),(-.094,.047),
                 (-.022,.047),(-.017,.051),(-.009,.051),(0.,.047),(.006,.036),
                 (.006,.03),(-.004,.028),(-.203,.028)]
        revolve(base,["cast","steel","cast","hub","cast","steel","nickel","steel",
                      "cast","hub","char","seal"],c,axis,profile,36,False)
        for j in (-1,1):
            block(base,"steel",c-axis*.12+vec(X)*(.061*j),(.048,.089,.162),.009,axis)
        block(base,"char",c-axis*.143-axis.cross(vec(X))*.049,(.133,.023,.124),.008,axis)
        rod(links,"silver",p-axis*.267,p-axis*.051,.023,31,.002)
        rod(links,"cast",p-axis*.059,p-axis*.021,.025,32,.002)
        block(links,"hub",p-axis*.018,(.069,.061,.033),.009,axis)
        n=vec((side,0.,0.))
        q=p+vec(Z)*.046
        block(clamp_body,"cast",q,(.063,.07,.074),.008)
        rod(clamp_body,"cast",q-n*.048,q+n*.048,.033,29,.003)
        bright_bolt(clamp_body,q+n*.048,n,.018,"steel","char")
        block(clamp_body,"seal",q+vec(Z)*.036,(.099,.085,.037),.009)
        chain=curved(((.175*side,1.847,2.678),(.241*side,1.832,2.681),
                      (.272*side,1.909,2.69),(.279*side,1.979,2.671)),20)
        conduit(clamp_body,"ink",chain,.0071,9)
    painted_surface(base)
    flush(links)
    painted_surface(clamp_body)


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


def head_box(s):
    # Concave black brow pad and tapered graphite head box. A pair of
    # chamfered guards and a little raised ear are visible in side elevation.
    rows=[]
    for z,y,w,d,r in ((2.88,3.633,.173,.114,.037),(3.018,3.701,.176,.119,.038),
                      (3.153,3.731,.159,.121,.032),(3.227,3.74,.139,.127,.029),
                      (3.277,3.741,.126,.114,.028),(3.293,3.739,.121,.104,.023),
                      (3.302,3.74,.097,.088,.021)):
        path=[]
        for k,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            path.extend(((w-r)*sx+r*math.cos(t),y+(d-r)*sy+r*math.sin(t),z)
                        for t in line(k*PI/2,(k+1)*PI/2,8))
        rows.append(path)
    grid(s,"ink",rows,True,True)
    ring=[]
    for t in line(0.,1.,25):
        z=lerp(2.985,3.245,t)
        y=3.466+.103*t
        w=.142+.034*math.sin(PI*t)-.025*t
        row=[]
        for u in line(-1.,1.,24):
            d=.027*u*u+.018*math.sin(PI*t)**.577
            row.append(vec((w*u,y-d,z)))
        ring.append(row)
    inner=[[v+vec(Y)*.092 for v in band]for band in ring]
    grid(s,"foam",ring)
    grid(s,"foam",inner,reverse=True)
    follow_loop(s,"ink",ring,inner)
    for i in (2,22):
        conduit(s,"coal",[row[i]for row in ring],.0027,9)
    up=vec((0.,.302,.953)).normalized()
    block(s,"charcoal",(0.,3.605,3.099),(.319,.164,.324),.051,up,X,6)
    block(s,"console",(0.,3.741,3.284),(.211,.172,.048),.019,up,X,4)
    for side in (-1,1):
        d=vec((side,0.,0.))
        outline=[(3.479,3.019),(3.422,3.103),(3.444,3.166),(3.597,3.289),
                 (3.704,3.316),(3.864,3.237),(3.879,3.055),(3.819,2.911),
                 (3.71,2.885),(3.566,2.931)]
        panel(s,"coal",[(side*.177,y,z)for y,z in outline],d,.025,.0052)
        c=vec((side*.18,3.673,3.113))
        ring=[(-.013,.067),(.009,.067),(.011,.062),(.014,.054),(.015,.038),
              (.024,.032),(.026,.028)]
        revolve(s,["ink","bezel","ink","coal","bezel","ink"],c,d,ring,39)
        bright_bolt(s,c+d*.027,d,.017,"steel","seal")
        for j in range(5):
            a=j*TAU*.2
            p=c+d*.017+vec((0.,.041*math.sin(a),.041*math.cos(a)))
            bright_bolt(s,p,d,.0052,"steel","seal")
        p=d*.134+vec((0.,3.666,3.298))
        block(s,"ink",p,(.081,.096,.088),.017,(0.,.181,1.),X,5)
        block(s,"bezel",p+d*.039,(.009,.058,.043),.003)
        block(s,"glove",p+d*.042,(.008,.027,.027),.002)
        block(s,"ink",d*.119+vec((0.,3.894,3.142)),(.077,.098,.225),.009,up)
        rod(s,"steel",d*.138+vec((0.,3.784,3.256)),
            d*.138+vec((0.,3.825,3.333)),.0054,12,.0012)
        frame=curved(((side*.166,3.438,3.076),(side*.234,3.405,3.024),
                      (side*.248,3.531,2.937),(side*.216,3.601,2.858)),19)
        conduit(s,"ink",frame,.0194,13)
        conduit(s,"bezel",[vec(p)+vec((side*.017,0.,.006))for p in frame],.0045,9)
        fasteners=[(3.497,3.179),(3.652,3.265),(3.766,3.244),(3.792,3.056)]
        for y,z in fasteners:
            bright_bolt(s,(side*.178,y,z),d,.0081,"fastener","char")
        name=d*.178+vec((0.,3.748,2.991))
        block(s,"cream",name,(.005,.066,.031),.001,up)
        for i in (1,-1):
            block(s,"coal",name+.003*d+i*.006*up,(.002,.052,.004),0.,up)
        p=d*.18+vec((0.,3.874,3.117))
        rod(s,"steel",p+vec(Z)*.068,p-vec(Z)*.253,.016,24,.0021)
        rod(s,"jade",p-vec(Z)*.133,p-vec(Z)*.252,.029,24,.006)


def seat_well(s):
    block(s,"ink",(0.,3.294,2.111),(.462,.594,.239),.024,Z,X,5)
    block(s,"coal",(0.,3.223,2.19),(.432,.49,.11),.047,Z,X,5)
    for j in range(5):
        y=3.039+j*.083
        p=vec((0.,y,2.231+.014*math.cos(6*y)))
        block(s,"fabric",p,(.416,.089,.067),.031,Z,X,6)
        for side in (-1,1):
            q=p+vec((.161*side,0.,.019))
            block(s,"olive",q,(.098,.091,.088),.032,Z,X,5)
    up=(0.,.343,.94)
    block(s,"console",(0.,3.517,2.577),(.448,.263,.926),.043,up,X,6)
    block(s,"coal",(0.,3.413,2.67),(.368,.161,.759),.059,up,X,7)
    for j in range(8):
        z=2.321+j*.083
        y=3.258+.361*(z-2.321)
        block(s,"fabric",(0.,y,z),(.317,.101,.102),.029,up,X,5)
        block(s,"olive",(0.,y-.036,z+.009),(.25,.051,.084),.019,up,X,5)
    for side in (-1,1):
        d=vec((side,0.,0.))
        flange=[(2.941,2.14),(2.958,2.277),(3.276,2.339),(3.494,2.893),
                (3.621,2.993),(3.786,2.911),(3.715,2.283),(3.682,2.088),
                (3.546,2.037),(3.084,2.038)]
        panel(s,"charcoal",[(side*.238,y,z)for y,z in flange],d,.023,.0053)
        stiff=vec((side*.237,3.523,2.581))
        block(s,"bezel",stiff,(.022,.057,.608),.009,up)
        for j in range(5):
            p=stiff+d*.011+vec(up)*(.118*(j-2))
            bright_bolt(s,p,d,.0069,"steel","seal")
        block(s,"foam",(side*.172,3.352,2.567),(.077,.163,.566),.036,up,X,6)
        block(s,"ink",(side*.167,3.515,2.875),(.102,.21,.207),.048,up,X,6)
        for i in (0,1):
            p=vec((side*(.132+.059*i),3.543,2.056))
            q=vec((side*(.144+.053*i),3.912,3.077))
            rod(s,"steel",p,q,.031,24,.004)
            rod(s,"silver",p,p.lerp(q,.183),.034,22,.005)
            for f in (.359,.687,.942):
                strut_band(s,p.lerp(q,f),q-p,.033,"char",.026)
        cast_link(s,"ink",(side*.211,3.66,2.387),(side*.218,3.816,2.952),d,.042,.017)
        block(s,"ink",(side*.192,3.104,2.314),(.059,.211,.062),.013,(0.,-.181,1.))
        for j in (-1,1):
            bright_bolt(s,(side*.24,3.089+.081*j,2.244),d,.009,"steel","seal")


def crew_seat(root):
    s=batch(root,"single_seat")
    head_box(s)
    seat_well(s)
    painted_surface(s)
    belts=batch(root,"safety_harness")
    for side in (-1,1):
        shoulder=((.124,3.394,2.921),(.126,3.247,2.769),
                  (.099,3.158,2.379),(.043,3.123,2.289))
        lap=((.209,3.177,2.336),(.146,3.143,2.272),
             (.089,3.111,2.296),(.013,3.113,2.292))
        webbing(belts,side,shoulder,.056,False)
        webbing(belts,side,lap,.071,True)
        p=vec((side*.122,3.415,2.907))
        up=vec((0.,.347,.938))
        block(belts,"ink",p,(.084,.087,.057),.013,up)
        block(belts,"strap",p-vec(Y)*.031+vec(Z)*.018,(.057,.065,.041),.012,up)
        v=curved(shoulder,20)[6]
        c=vec((side*v[0],v[1],v[2]))
        block(belts,"steel",c,(.07,.022,.06),.005,up)
        block(belts,"strap",c-vec(Y)*.011,(.052,.009,.042),.003,up)
        for sign in (-1,1):
            p=c+vec(X)*(.033*sign)-vec(Y)*.009
            rod(belts,"silver",p-up*.027,p+up*.027,.0044,14,.001)
        bright_bolt(belts,c-vec(Y)*.014,(0.,-1.,.231),.0089,"silver","seal")
    rod(belts,"steel",(0.,3.113,2.25),(0.,3.113,2.317),.045,44,.004)
    rod(belts,"ink",(0.,3.113,2.315),(0.,3.113,2.322),.039,39,.002)
    rod(belts,"plum",(0.,3.113,2.319),(0.,3.113,2.326),.029,39,.003)
    block(belts,"seal",(0.,3.071,2.299),(.097,.017,.018),.005)
    painted_surface(belts)


def eyebrow(s):
    # Padded angular coaming; there is no projecting combiner on this cockpit.
    sections=((2.031,.086,2.699),(2.085,.168,2.759),(2.143,.189,2.804),
              (2.412,.242,2.886),(2.661,.288,2.946),(2.734,.294,2.953),
              (2.745,.29,2.949))
    rows=[]
    for y in intervals([a[0]for a in sections],.019):
        w,h=spline(sections,y)
        r=ease(2.036,2.224,y)
        upper=[(.0,h),(.619,h-.006),(.738,h-.013),(.961,h-.046),
               (.992,h-.055),(1.,h-.066),(.963,h-.08),(.892,h-.083),
               (.878,h-.116),(.945,h-.197),(.95,2.404),(.917,2.391),(.756,2.373)]
        full=upper+[(0.,2.369)]+[(-a,b)for a,b in reversed(upper[1:])]
        rows.append([(w*x,y,lerp(min(z,2.729),z,r))for x,z in full])
    grid(s,"charcoal",rows,True,True)
    conduit(s,"ink",rows[-2][:9],.0054,10)
    conduit(s,"ink",rows[-2][-8:]+rows[-2][:1],.0054,10)
    for side in (-1,1):
        p=vec((.249*side,2.533,2.823))
        q=vec((.196*side,2.194,2.661))
        rod(s,"coal",p,q,.012,18,.002)
        block(s,"ink",(side*.251,2.63,2.62),(.079,.18,.362),.019,(0.,-.321,.947))
        p=vec((side*.229,2.578,2.303))
        block(s,"coal",p,(.199,.237,.294),.021)
        for j in range(3):
            block(s,"bezel",p+vec((0.,.126,.067-j*.022)),(.134,.018,.007),.002)
        block(s,"ink",(side*.127,2.401,2.118),(.112,.142,.066),.013,(0.,-.361,.933))
        for j in range(5):
            p=vec((.127*side,2.383+.016*j,2.153+.006*j))
            block(s,"glove",p,(.094,.008,.006),.002)
    block(s,"console",(0.,2.414,2.899),(.093,.134,.024),.01,(0.,-.232,.973))
    block(s,"glove",(0.,2.472,2.927),(.061,.037,.014),.004,(0.,-.232,.973))


def dark_panel(s,screen):
    # The wide glass panel is off. Construction is visual only.
    n=vec((0.,.939,.344)).normalized()
    d=vec((0.,-n.z,n.y))
    u=vec(X)
    c=vec((0.,2.772,2.599))
    block(s,"console",c-n*.043,(.584,.321,.132),.023,n,X,5)
    block(s,"bezel",c+n*.019,(.571,.279,.021),.008,n,X,4)
    block(s,"ink",c+n*.028,(.534,.241,.011),.005,n,X,4)
    block(screen,"camera",c+n*.034,(.502,.208,.005),.002,n,X,3)
    for sign in (-1,1):
        x=u*.269*sign
        for j in range(3):
            p=c+x+d*(.093*(j-1))+n*.029
            rod(s,"seal",p,p+n*.007,.012,19,.0016)
            rod(s,"glove",p+n*.005,p+n*.016,.0098,19,.0017)
            block(s,"cream",p+n*.017,(.002,.01,.001),0.,n,X)
        for j in range(5):
            p=c-n*.006+d*.177+u*(.069+j*.046)*sign
            block(s,"ink",p,(.042,.029,.034),.006,n,X)
            block(s,"glove",p+n*.017,(.036,.023,.007),.0024,n,X)
            block(s,"cream",p+n*.021,(.018,.002,.001),0.,n,X)
        for j in range(6):
            p=c+n*.033+d*.119*sign+u*(j-2.5)*.067
            bright_bolt(s,p,n,.0037,"fastener","seal")
    block(s,"ink",c+d*.176,(.086,.063,.063),.008,n,X)
    block(screen,"cool",c+d*.176+n*.031,(.065,.041,.004),.0018,n,X)
    chin=c-d*.196
    block(s,"console",chin,(.203,.117,.088),.02,n,X,4)
    for j in range(6):
        p=chin+u*((j-2.5)*.028)+n*.044
        block(s,"glove",p,(.022,.04,.008),.003,n,X)
        block(s,"seal",p+n*.006,(.014,.031,.007),.002,n,X)


def side_shelf(s,side):
    x=.323*side
    block(s,"ink",(x,3.175,2.157),(.168,.865,.411),.024)
    block(s,"console",(x,3.167,2.352),(.169,.882,.067),.011)
    for j in range(4):
        y=2.86+j*.204
        if j==1:
            continue
        block(s,"bezel",(x,y,2.39),(.143,.189,.016),.006)
        for a in (-1,1):
            for k in range(4):
                c=vec((x+a*.031,y+(k-1.5)*.038,2.397))
                if j==3 or j==2 and a>0:
                    rod(s,"seal",c,c+vec(Z)*.006,.013,12,.0012)
                    rod(s,"steel",c+vec(Z)*.005,c+vec((0.,.005*a,.023)),.0042,10,.0008)
                else:
                    ink="plum" if j==0 and k==2 and a==side else "glove"
                    block(s,"ink",c,(.05,.03,.012),.004,Z,X,2)
                    block(s,ink,c+vec(Z)*.006,(.043,.024,.009),.003,Z,X,2)
                    if k!=1:
                        block(s,"cast",c+vec(Z)*.011,(.018,.003,.001),0.)
            bright_bolt(s,(x+.056*a,y+.072*a,2.398),Z,.004,"steel","seal")
    if side>0:
        p=vec((x,3.063,2.392))
        block(s,"glove",p,(.139,.197,.035),.01)
        block(s,"ink",p+vec(Z)*.018,(.042,.17,.007),.003)
        a=p+vec(Z)*.023
        q=p+vec((0.,-.048,.149))
        rod(s,"steel",a,q,.021,26,.0024)
        block(s,"ink",q,(.125,.091,.061),.024,(0.,.246,.969),X,5)
        block(s,"coal",q+vec((.034,.027,.031)),(.045,.059,.026),.011)
        bright_bolt(s,q-vec(X)*.061,-vec(X),.013,"bezel","plum")
    else:
        p=vec((x,3.063,2.391))
        rows=[]
        for z,r,off in ((.0,.064,.0),(.024,.061,.0),(.032,.053,.0),(.036,.055,.0),
                        (.046,.044,.0),(.052,.051,.0),(.059,.037,.0),(.076,.027,.003),
                        (.097,.03,.007),(.144,.023,.014),(.171,.027,.021),
                        (.188,.043,.023),(.211,.042,.018),(.223,.029,.017)):
            rows.append([p+vec((r*math.sin(t),off-r*math.cos(t),z))
                        for t in line(0.,TAU,29)[:-1]])
        grid(s,"ink",rows,True,True)
        block(s,"coal",p+vec((.016,.021,.214)),(.079,.067,.054),.021,(0.,-.28,.96))
        for j in (-1,1):
            q=p+vec((.015+.018*j,.047,.219))
            rod(s,"plum" if j<0 else "glove",q,q+vec(Y)*.012,.012,18,.002)


def cockpit_panels(root):
    s=batch(root,"instrument_hood")
    panel_glass=batch(root,"panoramic_display")
    eyebrow(s)
    dark_panel(s,panel_glass)
    for side in (-1,1):
        side_shelf(s,side)
    painted_surface(s)
    flush(panel_glass)


def wing_cuff(s,side):
    section=[]
    for x in line(2.074,4.839,88):
        c=wing_join(x)
        z=wing_pivot(x)
        top=wing_surface(side,x,c-.032).z
        base=wing_surface(side,x,c-.032,-1).z
        strip=[(-.034,top-.001),(-.026,top-.002),(.031,top-.006),(.039,top-.009),
               (.039,top-.014),(.024,top-.02),(.007,lerp(z,top,.539)),
               (.011,lerp(z,top,.213)),
               (.012,z),(.011,lerp(z,base,.213)),(-.002,lerp(z,base,.512)),
               (-.013,base+.009),(-.025,base+.003),(-.034,base+.001)]
        section.append([(side*x,c+u,h)for u,h in strip])
    keys=["ext2","ext2","grey","dark","seal","seal","dark","seal","seal","dark",
          "grey","panel","panel","seal"]
    grid(s,keys*(len(section)-1),section,True,True,side>0)
    for x in (2.197,2.782,3.451,4.109,4.691):
        p=vec((x*side,wing_join(x)-.007,wing_pivot(x)))
        d=vec((side,-.243,.0108)).normalized()
        rod(s,"char",p-d*.054,p+d*.054,.019,25,.0016)
        for j in (-1,1):
            strut_band(s,p+d*.038*j,d,.02,"steel",.006)


def fin_cuff(s,side):
    rows=[]
    for t in line(.037,.999,74):
        x,a,b,z,c=fin_station(t)
        p=fin_surface(side,t,c-.014)
        k=abs(p.x)-x
        strip=[(-1.,-.016),(-.935,.009),(-.879,.031),(-.766,.031),(-.639,.012),
               (-.317,.013),(.0,.014),(.315,.013),(.625,.012),(.753,.033),
               (.887,.033),(.935,.008),(1.,-.016)]
        rows.append([((x+u*k)*side,c+v,p.z-v*t*.022)for u,v in strip])
    keys=["deep","panel","dark","seal","seal","seal","seal","dark","seal","seal",
          "grey","deep","seal"]
    grid(s,keys*(len(rows)-1),rows,True,True,side>0)
    for t in (.149,.373,.761,.908):
        x,a,b,z,c=fin_station(t)
        p=vec((side*x,c-.009,z-.011*t))
        d=vec((side*.786,1.269,1.951)).normalized()
        rod(s,"char",p-d*.063,p+d*.063,.017,22,.003)


def edge_seals(root):
    fixed=batch(root,"trailing_seals")
    for side in (1,-1):
        wing_cuff(fixed,side)
        fin_cuff(fixed,side)
    painted_surface(fixed)


def crew_station(root):
    tub(root)
    canopy_bow(root)
    hood_links(root)
    crew_seat(root)
    cockpit_panels(root)
    edge_seals(root)


# Assembly: insignia
def pale_ring(s,zone,side,y,t,w,h):
    boundary=[]
    rows=[]
    for j in range(11):
        f=lerp(.514,1.,j/10.)
        contour_pts=[]
        for u in line(0.,TAU,107)[:-1]:
            a,b=math.cos(u)*f,math.sin(u)*f
            point=(y+w*a,t+h*b)
            if zone=="blister":
                point=(y+w*a+.031*b,t+h*b-.019*a)
            if not j:
                boundary.append(point)
            normal=colour_frame(zone,side,point)
            contour_pts.append(colour_point(zone,side,point)+normal*.00258)
        rows.append(contour_pts)
    flip=signed_skin(zone,side)>0
    grid(s,"header",rows,True,reverse=flip)
    infill(s,"deep",zone,side,boundary,.00232,4)
    edge=[]
    for t0,p0 in enumerate(rows[-1]):
        inner=rows[-2][t0]
        v=rows[-1][(t0+1)%len(rows[-1])]
        n=(v-p0).cross(p0-inner).normalized()
        edge.append(p0+n*(.0035 if flip else -.0035))
    grid(s,"letter",[edge,rows[-1]],True,reverse=not flip)


def roundels(root):
    # Low visibility RAF ring on each cheek. The single large marking above
    # is on the port wing, with the lower marking on the opposite side.
    s=batch(root,"roundels")
    for side in (1,-1):
        pale_ring(s,"blister",side,2.593,.464,.187,.216)
    pale_ring(s,"wing",1,4.278,10.567,.196,.196)
    pale_ring(s,"wing_under",-1,3.984,10.506,.194,.194)
    painted_surface(s)


def serial(root):
    s=batch(root,"airframe_identity")
    for side in (1,-1):
        # RAF fin flash in the two grey tones of the 2016 machine.
        uv=[(12.987,.101),(13.211,.101),(13.346,.252),(13.122,.252)]
        infill(s,"cap","fin",side,uv,.0022,6)
        left=[uv[0],(13.099,.101),(13.234,.252),uv[-1]]
        infill(s,"panel","fin",side,left,.0032,7)
        contour(s,"light","fin",side,uv,.01,.0038,True)
        # Slightly canted with the shoulder. Read the registration normally
        # when looking at either flank.
        corners=[(12.617,.591),(13.236,.481),(13.232,.192),(12.611,.329)]
        if side<0:
            corners=[corners[i]for i in (1,0,3,2)]
        lettering(s,"letter","side",side,corners,"ZM137",.127,.00362)
        pts=[(13.356+.028*math.cos(t),.237+.071*math.sin(t))
             for t in line(0.,TAU,24)[:-1]]
        infill(s,"letter","side",side,pts,.0026,3)
    painted_surface(s)


def rescue_field(s,side):
    # Port emergency access has a forward arrow. On the starboard flank
    # the photograph shows a simple outlined placard instead.
    if side>0:
        border=[(3.588,.148),(3.735,.058),(3.741,.086),(4.145,.052),
                (4.157,.12),(3.754,.161),(3.757,.196)]
        contour(s,"letter","blister",side,border,.0071,.0028,True,.017)
        bounds=[(3.806,.141),(4.072,.113),(4.068,.071),(3.799,.101)]
        lettering(s,"header","blister",side,bounds,"RESCUE",.132,.0036)
        rows=(("TURN FWD MASTER LATCH",.419),("AND AFT MASTER LATCH",.393),("TO OPEN DOOR",.237))
        for i,(text_value,w)in enumerate(rows):
            p=label_box(3.985+.009*i,.168+.03*i,w,.0175,1,-.118*w,.0026)
            lettering(s,"letter","blister",side,p,text_value,.126,.0029)
    else:
        p=label_box(3.393,.154,.389,.081,-1,-.004,-.004)
        contour(s,"letter","blister",side,p,.006,.0027,True,.019)
        lettering(s,"header","blister",side,label_box(3.393,.154,.272,.048,-1),"RESCUE",.139)
        lettering(s,"letter","blister",side,label_box(3.393,.23,.424,.019,-1),
                  "CUT CANOPY ALONG LINE",.124,.0029)


def seat_badge(s,side):
    band=[(3.515,.012),(3.461,.982)]
    contour(s,"light","deck",side,band,.021,.0026,False,.013)
    uv=[(3.585,.266),(3.808,.273),(3.676,.876)]
    infill(s,"letter","deck",side,uv,.0024,8,.016)
    contour(s,"header","deck",side,uv,.0051,.0028,True,.014)
    lettering(s,"inside_lid","deck",side,label_box(3.694,.149,.117,.083,side),
              "DANGER",.111,.0036)
    lettering(s,"deep","deck",side,label_box(3.692,.382,.146,.082,side),
              "EJECTION",.157,.0039)
    lettering(s,"deep","deck",side,label_box(3.684,.507,.076,.08,side),
              "SEAT",.157,.0039)
    for j in (1,-1):
        a=3.551 if j<0 else 3.82
        b=3.618 if j<0 else 3.731
        box=[(a-.009,.331),(b-.009,.78),(b+.009,.78),(a+.009,.331)]
        if side<0:
            box=[box[i]for i in (1,0,3,2)]
        lettering(s,"letter","deck",side,box,"DANGER",.133,.0033)


def rescue(root):
    s=batch(root,"rescue_stencils")
    for side in (-1,1):
        rescue_field(s,side)
        seat_badge(s,side)
    painted_surface(s)
    collar=batch(by_name("windscreen")[0],"hood_stencils")
    for side in (1,-1):
        for i,msg in enumerate(("WARNING - DO NOT CUT CANOPY","WITHIN 3 INCHES OF CANOPY FRAME")):
            delta=i*.024
            pts=[(2.141,.94+delta),(2.778,.933+delta),(2.778,.917+delta),(2.141,.922+delta)]
            if side<0:
                pts=[pts[j]for j in (1,0,3,2)]
            lettering(collar,"header","canopy",side,pts,msg,.117,.00242)
    painted_surface(collar)


def intake_message(s,side):
    # Parametrise each half of the angular band along the visible surface.
    field=[(.0,.0),(1.,.0),(1.,1.),(.0,1.)]
    for upper in (True,False):
        zone="upper_label" if upper else "lower_label"
        infill(s,"letter",zone,side,field,.00212,12,.018)
        lettering(s,"shadow",zone,side,label_box(.267,.502,.438,.638,side),
                  "DANGER",.129,.00324)
        word="JET" if upper else "INTAKE"
        box=label_box(.858 if upper else .73,.5,.217 if upper else .418,.632,side)
        lettering(s,"shadow",zone,side,box,word,.136,.00324)
    tip=[(5.294,.309),(5.457,.364),(5.294,.427)]
    infill(s,"letter","flank",side,tip,.00212,7,.012)
    for a,b in ((4.989,5.258),(5.362,5.574)):
        uv=[(a,.187),(b,.185),(b,.151),(a,.153)]
        infill(s,"grain","flank",side,uv,.0019,4,.021)
        uv=[(a+.009,.184),(b-.009,.182),(b-.009,.155),(a+.009,.157)]
        infill(s,"strip","flank",side,uv,.0027,4,.021)
    border=[(4.595,.167),(4.639,.137),(5.696,.11),(5.744,.137),
            (5.705,.16),(4.646,.192)]
    infill(s,"letter","ramp",side,border,.0028,13,.023)
    box=[(4.66,.184),(5.683,.153),(5.683,.119),(4.66,.146)]
    if side<0:
        box=[box[i]for i in (1,0,3,2)]
    lettering(s,"panel","ramp",side,box,"DANGER-FAN INTAKE-DANGER",.143,.0046)
    lettering(s,"header","ramp",side,label_box(5.187,.198,.157,.018,side,-.003*side),
              "NO STEP",.131,.0033)


def engine_labels(root):
    s=batch(root,"inlet_stencils")
    for side in (1,-1):
        intake_message(s,side)
    painted_surface(s)
    for parent in by_name("dorsal_hinge"):
        side=hand(parent)
        panelwork=batch(parent,"auxiliary_stencil")
        lettering(panelwork,"letter","aux",side,label_box(.521,.168,.647,.083,side),
                  "DANGER JET INTAKE",.145,.0037)
        painted_surface(panelwork)
    for parent in by_name("fan_gate"):
        side=hand(parent)
        panelwork=batch(parent,"lift_stencil")
        lettering(panelwork,"header","lower",side,label_box(.494,.494,.615,-.093,side),
                  "DANGER FAN EXHAUST",.143,.0039)
        painted_surface(panelwork)


def insignia(root):
    roundels(root)
    serial(root)
    rescue(root)
    engine_labels(root)


# Assembly: inlet_markings
def nose_windows(s,glass,side):
    # Follow the two angular glazed patches and the sawtooth access seam
    # below the chine, measured in the taxiing and parked reference views.
    zone="blister"
    edge=[(1.391,.101),(1.416,.076),(2.034,.066),(2.089,.219),
          (2.012,.346),(2.081,.509),(1.899,.739),(1.793,.548),
          (1.459,.587),(1.382,.416),(1.414,.352),(1.386,.287),
          (1.418,.226)]
    sealed_edge(s,zone,side,edge,.049,True,"subtle","panel",.005)
    shade=[(1.498,.193),(1.889,.155),(1.712,.407),(1.505,.441),(1.455,.296)]
    infill(s,"grey",zone,side,shade,.0015,7,.019)
    shade=[(1.89,.155),(1.975,.17),(2.002,.237),(1.911,.379),(1.761,.282)]
    infill(s,"panel",zone,side,shade,.0015,6,.017)
    border=[(1.776,.567),(1.883,.31),(1.973,.369),(2.013,.518),(1.858,.667)]
    infill(s,"deep",zone,side,border,.00163,7,.015)
    rear=[(1.803,.521),(1.861,.375),(1.922,.394),(1.94,.509),(1.853,.573)]
    contour(s,"dark",zone,side,rear,.0071,.00286,True,.015)
    infill(glass,"camera",zone,side,rear,.00331,7,.014)
    forward=[(1.146,.69),(1.267,.512),(1.388,.531),(1.455,.758),
             (1.367,.756),(1.152,.719)]
    contour(s,"line",zone,side,forward,.0078,.0022,True,.014)
    infill(glass,"visor",zone,side,forward,.0027,9,.015)
    path=[(1.079,.884),(1.111,.77),(1.474,.885),(1.788,.922),(1.992,.923)]
    sealed_edge(s,zone,side,path,.03,False,"subtle","panel",.0037)
    row_studs(s,"line",zone,side,[(1.114,.822),(1.493,.936),(1.84,.959)],.00342,.039)
    path=[(1.405,.558),(1.672,.528),(1.782,.897),(1.486,.854)]
    contour(s,"line",zone,side,path,.0057,.00261,True,.017)
    row_studs(s,"grey",zone,side,[(1.457,.591),(1.65,.573),(1.732,.862)],.00359,.024)
    for y,t in ((1.292,.809),(1.619,.822)):
        lettering(s,"letter",zone,side,label_box(y,t,.121,.018,side,.011*side),
                  "CAUTION HOT",.119,.00327)
    # Slightly curved silver whisker with a lighter end fitting.
    n=colour_frame(zone,side,(1.611,.679))
    p=colour_point(zone,side,(1.611,.679))
    u,v,n=basis(n,Y)
    rows=[]
    for j in range(13):
        r=TAU*j/13
        rows.append(p+.058*math.cos(r)*u+.029*math.sin(r)*v)
    grid(s,"subtle",[[q-n*.004 for q in rows],[q+n*.0048 for q in rows]],True,True)
    start=p+n*.002
    end=vec((.426*side,1.371,1.843))
    path=[vec(p)for p in curved((start,start+n*.041,start+n*.062-u*.074,end),21)]
    conduit(glass,"steel",path,line(.014,.0047,len(path)-1),17)
    rod(glass,"silver",end,end-(path[-1]-path[-3])*1.61,.0051,20,.00091)
    # Small, paired registration targets just behind the upper seam.
    for j in (-1,1):
        a=2.146+.027*j
        pts=[(a+j*.011*math.cos(u),.092+.0196*math.sin(u))for u in line(-1.34,1.32,11)]
        contour(s,"veil",zone,side,pts,.00314,.0027)
        pts=[(a-j*.0124*math.cos(u),.092+.0186*math.sin(u))for u in line(-1.34,1.32,11)]
        contour(s,"veil",zone,side,pts,.00314,.0027)


def rescue_cover(s):
    # On the left cheek the two lobes have opposing latch recesses.
    zone="blister"
    outer=[(3.133,.271),(3.321,.109),(3.476,.102),(3.626,.323),
           (3.499,.424),(3.639,.627),(3.46,.812),(3.236,.761),
           (3.137,.594),(3.271,.469)]
    for uv in ([(3.132,.275),(3.326,.073),(3.475,.095),(3.641,.32),
                (3.49,.431),(3.253,.466)],
               [(3.271,.47),(3.499,.424),(3.631,.627),(3.448,.805),
                (3.232,.763),(3.142,.601)]):
        infill(s,"deep",zone,1,uv,.0012,9,.024)
    sealed_edge(s,zone,1,outer,.061,True,"subtle","line",.0064)
    for y,t,angle in ((3.359,.195,3.),(3.516,.278,.1),(3.31,.478,3.1),
                      (3.295,.686,3.01),(3.474,.719,.184)):
        turn_lock(s,zone,1,(y,t),angle,.0229)
    for j in range(2):
        box=label_box(3.309+.167*j,.622,.104,.0121,1,-.007)
        lettering(s,"letter",zone,1,box,("FWD","AFT")[j]+" MASTER",.109,.00291)
        box=label_box(3.31+.167*j,.646,.126,.0129,1,-.008)
        lettering(s,"cap",zone,1,box,"LATCH ACCESS",.144,.00314)


def cheek_fittings(root):
    s=batch(root,"cheek_service")
    glass=batch(root,"cheek_glazing")
    rescue_cover(s)
    for side in (-1,1):
        nose_windows(s,glass,side)
        path=[(4.245,.839),(4.219,.786),(4.371,.686),(4.691,.721)]
        contour(s,"line","blister",side,path,.006,.00173)
        # A flush strap crosses over the top and the chine in four pieces.
        for zone,sequence in (("brow",[(1.416,0.),(1.417,1.)]),
                              ("deck",[(1.417,.0),(1.398,.87),(1.394,.989)]),
                              ("blister",[(1.394,0.),(1.391,.101)]),
                              ("bib",[(1.078,.0),(1.079,.99)])):
            contour(s,"subtle",zone,side,sequence,.028,.00147,False,.025)
        path=[(4.287,.23),(4.486,.224),(4.47,.505),(4.282,.483)]
        infill(s,"lateral","deck",side,path,.0018,8,.019)
        contour(s,"panel","deck",side,path,.0035,.0027,True,.022)
        for j in (1,-1):
            p=[(4.39+j*.015*math.cos(t),.355+j*(.026*math.sin(t)+.033))
               for t in line(.18,PI*1.51,12)]
            contour(s,"header","deck",side,p,.0047,.0031)
        # Pale paint bands under the canopy rail, around the clear nose.
        path=[(1.481,.221),(1.681,.031),(2.022,.038),(2.039,1.),(1.522,.983)]
        infill(s,"subtle","deck",side,path,.00147,11,.029)
    recessed=[(1.787,.057),(3.207,.07),(3.311,.267),(3.287,.828),
              (2.933,.847),(2.127,.874),(1.961,.975),(1.735,.854),
              (1.597,.603),(1.693,.19)]
    sealed_edge(s,"deck",-1,recessed,.031,True,"subtle","panel",.005)
    contour(s,"panel","deck",-1,[(2.079,.065),(2.032,.576),(2.138,.861)],.005,.0029)
    infill(s,"grey","deck",1,[(1.828,.021),(2.024,.038),(2.039,.997),(1.815,.985)],.0022,9)
    painted_surface(s)
    flush(glass)


def service_skin(s,side):
    zone="flank"
    # The pentagonal bay cover on the side of the inlet has nine small
    # quick fasteners, picked out in white in the Fairford photographs.
    outer=[(5.493,.399),(5.636,.282),(5.847,.284),(5.971,.574),
           (5.547,.576)]
    infill(s,"deep",zone,side,outer,.00148,9,.017)
    sealed_edge(s,zone,side,outer,.042,True,"subtle","line",.0054)
    locks=[(5.561,.429,2.17),(5.649,.344,-1.73),(5.759,.344,-1.64),
           (5.85,.431,-.14),(5.599,.501,3.04),(5.662,.516,1.34),
           (5.736,.516,1.38),(5.809,.516,1.46),(5.893,.512,-.083)]
    for y,t,a in locks:
        turn_lock(s,zone,side,(y,t),a,.0194)
    # Carry the visible perimeter beyond the inlet and around the flank.
    panel_edge=[(5.847,.284),(6.076,.124),(7.442,.097),
                (7.599,.493),(7.422,.58),(7.146,.582),(7.074,.554),
                (6.572,.558),(6.483,.594),(5.971,.574)]
    sealed_edge(s,zone,side,panel_edge,.048,False,"subtle","panel",.0041)
    rear=[(7.64,.112),(7.637,.524),(7.737,.608),(8.366,.608),
          (8.426,.578),(8.889,.572)]
    sealed_edge(s,zone,side,rear,.042,False,"subtle","panel",.0044)
    band=[(4.801,.809),(5.29,.874),(5.669,.842),(5.664,.728),
          (5.823,.641),(7.409,.637),(7.619,.661),(8.641,.666)]
    sealed_edge(s,zone,side,band,.032,False,"subtle","panel",.0064)
    for path in ([(6.701,.029),(6.739,.095)],
                 [(7.958,.122),(8.147,.683),(8.177,.961)]):
        contour(s,"panel",zone,side,path,.0045)
    row_studs(s,"fog",zone,side,[(6.139,.167),(7.415,.142)],.0038,.079)
    row_studs(s,"dark",zone,side,[(5.998,.674),(7.369,.684)],.0036,.082)
    infill(s,"deep",zone,side,[(6.364,.857),(6.488,.843),(6.552,.903),
             (6.485,.957),(6.379,.941)],.00158,4,.016)
    turn_lock(s,zone,side,(6.449,.908),.113,.024)


def upper_scoop(s):
    # Asymmetrical raised vent on the right shoulder. The curved ramp and
    # its folded sidewalls converge into the coating to the rear.
    uv=[(5.598,.784),(5.654,.547),(5.827,.527),(6.057,.638),
        (6.003,.822),(5.737,.837)]
    infill(s,"grey","apron",-1,uv,.00169,8,.023)
    contour(s,"subtle","apron",-1,uv,.016,.00266,True,.022)
    base=[]
    roof=[]
    for v in line(0.,1.,22):
        a=5.638+v*.382
        b=5.725+v*.304
        y=b-a
        lower=[]
        upper=[]
        for u in line(0.,1.,19):
            t=lerp(.82,.556,u)+.043*v*u
            r=(a+u*y,t)
            p=colour_point("apron",-1,r)
            n=colour_frame("apron",-1,r)
            h=(.009+.039*math.sin(.821*PI*u))*(1.-v)**1.39
            lower.append(p+n*.00182)
            upper.append(p+n*(h+.00394))
        base.append(lower)
        roof.append(upper)
    grid(s,"ext2",roof,reverse=False)
    for j in (0,-1):
        grid(s,"deep",[[r[j]for r in sheet]for sheet in (base,roof)],reverse=j==0)
    grid(s,"slot",[base[0],roof[0]])
    grid(s,"grey",[base[-1],roof[-1]],reverse=True)
    for j in (1,18):
        rod(s,"lateral",base[0][j],roof[0][j],.00239,9)
    for j in (0,1):
        conduit(s,"grey" if j else "dark",roof[j],.00212,8)
    for j in range(2,18):
        a=base[0][j]
        b=roof[0][j]
        rod(s,"line",a,b,.00093,7)
    lettering(s,"letter","apron",-1,label_box(5.891,.502,.106,.014,-1),"NO STEP",.118,.0039)


def shoulder_grates(s):
    # The grilles are two individual inlays, each following the double
    # curvature of the shoulder. Fine slats are visible between each frame.
    for i,(y0,y1,t0,t1,count)in enumerate(((6.168,6.405,.517,.784,13),
                                           (6.502,6.864,.381,.758,18))):
        r=(t1-t0)*.026
        outer=[(y0+.044,t0),(y1+.045,t0),(y1-.023,t1),(y0-.033,t1)]
        infill(s,"inside","apron",-1,outer,.00161,11,.017)
        contour(s,"lateral","apron",-1,outer,.0189,.0022,True,.022)
        contour(s,"deep","apron",-1,outer,.0048,.0031,True,.022)
        for j in range(count):
            a=lerp(y0+.009,y1-.009,(.5+j)/count)
            path=[(a+.042,t0+r),(a-.027,t1-r)]
            keys=("smoked","bronzed","smoked","deep","smoked")
            key=keys[j%5]
            contour(s,key,"apron",-1,path,.0139,.00323,False,.026)
            contour(s,"char","apron",-1,path,.0048,.00373,False,.019)
        row_studs(s,"fog","apron",-1,[(y0-.044,t1+.021),(y1-.029,t1+.021)],.0046,.051)
        lettering(s,"cap","apron",-1,label_box(y0+.102,t1+.056,.142,.019,-1),
                  "NO STEP",.13,.00316)
    # Opposite shoulder is plain, with a single narrow flush insert.
    uv=[(5.228,.362),(5.385,.347),(5.573,.578),(5.407,.602)]
    infill(s,"lateral","apron",1,uv,.00181,6,.021)
    contour(s,"grey","apron",1,uv,.00381,.00231,True,.021)
    for j in (0,1):
        contour(s,"subtle","apron",1,[(5.405-.048*j,.547),(5.539-.048*j,.528)],.009,.00331)


def inlet_fittings(root):
    sidework=batch(root,"inlet_service")
    shoulder=batch(root,"inlet_plates")
    for side in (1,-1):
        service_skin(sidework,side)
        edge=[(4.779,.557),(4.8,.914),(4.82,.981),(5.451,.972),(6.988,.979)]
        contour(shoulder,"subtle","apron",side,edge,.031,.00169,False,.026)
        contour(shoulder,"grey","apron",side,edge,.0048,.00242,False,.021)
        row_studs(shoulder,"panel","apron",side,[(4.856,.91),(4.889,.582)],.00327,.059)
    upper_scoop(shoulder)
    shoulder_grates(shoulder)
    painted_surface(sidework)
    painted_surface(shoulder)


def inlet_markings(root):
    cheek_fittings(root)
    inlet_fittings(root)


# Assembly: dorsal_fittings
def shoulder_grid(s,side):
    zone="apron"
    # Four wide seams crossing the broad run of access covers beside
    # the spine. The end two have sawtooth edges facing outwards.
    overlay=[(9.087,.031),(9.087,.667),(11.255,.633),(11.256,.032)]
    contour(s,"subtle",zone,side,overlay,.074,.00153,True,.056)
    contour(s,"grey",zone,side,overlay,.0061,.00267,True,.039)
    for j in (0,1):
        a=9.087 if not j else 11.256
        b=a+(.098 if not j else -.091)
        pts=[(a,.036),(b,.137),(a,.236),(b,.336),(a,.432),
             (b,.532),(a,.637)]
        contour(s,"subtle",zone,side,pts,.048,.00197,False,.049)
    for y in (9.639,10.213,10.765):
        path=[(y,.002),(y,.632)]
        contour(s,"lateral",zone,side,path,.068,.00186)
        contour(s,"grey",zone,side,path,.006,.00248)
        row_studs(s,"panel",zone,side,[(y+.045,.114),(y+.045,.609)],.0038,.082)
    for i in (0,1):
        a=.245+.218*i
        path=[(9.644,a),(10.209,a)]
        contour(s,"subtle",zone,side,path,.064,.00209)
        contour(s,"panel",zone,side,path,.0057,.00258)
    path=[(7.087,.728),(7.314,.403),(7.411,.185),(7.694,.148),
          (7.777,.228),(7.756,.686),(7.338,.749)]
    if side>0:
        # This run merges into the forward wing break on the port side.
        path=[(7.021,.838),(7.218,.817),(7.656,.672),(8.016,.307),
              (8.271,.153),(8.38,.213),(8.048,.458),(7.741,.817),
              (7.676,.864),(7.182,.912)]
    contour(s,"subtle",zone,side,path,.048,.00174,True,.044)
    contour(s,"grey",zone,side,path,.0044,.00273,True,.033)
    for j in range(3):
        a=7.29+.135*j
        b=.821-.042*j if side>0 else .651-.021*j
        contour(s,"lateral",zone,side,[(a,b),(a+.057,b-.073)],.048,.0021)
    # Horizontal, then slightly swept, panel break behind the grille.
    path=[(11.272,.128),(11.737,.109),(11.833,.137),
          (12.22,.143),(12.42,.304),(12.794,.346),(13.008,.47)]
    contour(s,"grey",zone,side,path,.0048,.00217,False,.032)


def spine_grid(s):
    zone="spine"
    for side in (1,-1):
        edge=[(8.143,.008),(8.276,.249),(8.164,.464),(8.278,.679),
              (8.197,.897),(8.922,.896),(9.041,.718),(8.934,.494),
              (9.05,.247),(8.926,.0)]
        contour(s,"lateral",zone,side,edge,.051,.00182,False,.059)
        contour(s,"grey",zone,side,edge,.0056,.00274,False,.032)
        for y in (8.012,9.219):
            curve=[(y,.017),(y+.097,.243),(y-.009,.476),(y+.092,.716),(y,.926)]
            if y<8.1:
                curve=[(y+.066,t)for y,t in curve]
            contour(s,"subtle",zone,side,curve,.054,.00226,False,.044)
        contour(s,"subtle",zone,side,[(9.195,.443),(10.757,.443)],.076,.00191)
        contour(s,"grey",zone,side,[(9.195,.443),(10.752,.443)],.0047,.00293)
        for y in (9.647,10.212,10.753):
            path=[(y,.443),(y,.997)]
            contour(s,"lateral",zone,side,path,.062,.00222)
            contour(s,"grey",zone,side,path,.0049,.00286)
        # A wider chevron repeats over the top of the back.
        sweep=[(10.811,.209),(11.162,.21),(11.242,.322),(11.145,.48),
               (11.26,.664),(11.166,.864),(11.287,.943)]
        contour(s,"subtle",zone,side,sweep,.057,.00209,False,.043)
        contour(s,"grey",zone,side,sweep,.0048,.00287,False,.027)
        path=[(12.883,.027),(12.873,.395),(12.953,.564),
              (12.892,.713),(12.97,.834),(12.931,.987)]
        contour(s,"subtle",zone,side,path,.028,.00174)
        contour(s,"panel",zone,side,path,.005,.00281)
        row_studs(s,"line",zone,side,[(13.056,.071),(13.056,.86)],.004,.064)
        row_studs(s,"subtle",zone,side,[(11.849,.704),(12.515,.66)],.0047,.093)
    contour(s,"subtle",zone,1,[(10.753,-.462),(10.753,.469)],.071,.00184)
    contour(s,"grey",zone,1,[(10.753,-.469),(10.753,.469)],.0052,.00254)
    path=[(9.688,-.423),(10.146,-.425),(10.233,-.219),(10.155,.028),
          (10.245,.241),(10.152,.424),(9.69,.42),(9.598,.231),(9.671,.011),
          (9.585,-.231)]
    infill(s,"grey",zone,1,[(9.684,-.39),(10.131,-.389),(10.146,.391),
                             (9.673,.392)],.0014,11,.026)
    contour(s,"subtle",zone,1,path,.054,.0029,True,.047)
    box=[(9.876,-.282),(9.876,.282),(9.947,.282),(9.947,-.282)]
    lettering(s,"letter",zone,1,box,"NO STEP",.159,.0034)
    for y in (9.463,10.454):
        pts=[(y-.181,0.),(y-.084,.233),(y+.087,.233),
             (y+.173,0.),(y+.087,-.233),(y-.084,-.233)]
        infill(s,"subtle",zone,1,pts,.0017,7,.031)
        contour(s,"panel",zone,1,pts,.006,.00284,True)
        contour(s,"letter",zone,1,[(y,-.19),(y,.19)],.012,.00346)
        for t in (-.094,.094):
            turn_lock(s,zone,1,(y,t),1.33,.015)


def dorsal_seals(root):
    s=batch(root,"back_sealants")
    for side in (1,-1):
        shoulder_grid(s,side)
    spine_grid(s)
    stencil_finish(s,.274)


def shoulder_fairing(s,side):
    # The little asymmetric oval catches the light just forward of each fin.
    sections=[]
    for v in line(0.,PI,43):
        u=.5*(1.-math.cos(v))
        y=lerp(10.59,11.034,u)
        w,z=spline(((0.,.009,.009),(.085,.051,.036),(.237,.06,.078),
                    (.412,.061,.089),(.688,.054,.083),(.869,.045,.036),
                    (.965,.027,.016),(1.,.005,.005)),u)
        p=colour_point("apron",side,(y,.636))
        row=[]
        for t in line(0.,TAU,33)[:-1]:
            x=side*w*math.cos(t)
            h=z*math.sin(t)-x*side*.103
            row.append((p.x+x,y,p.z+h-.001))
        sections.append(row)
    keys=[]
    for j in range(len(sections)-1):
        if j<13:
            keys.append("belt" if j<7 else "grey")
        elif j<27:
            keys.append("grey" if j in (14,18,24)else "panel")
        else:
            keys.append("dark" if j<30 else "line")
    grid(s,keys,sections,True,True,side>0)
    foot=[(10.587+.215*(1-math.cos(t)),.636+.088*math.sin(t))
          for t in line(0.,TAU,37)[:-1]]
    contour(s,"panel","apron",side,foot,.0067,.00196,True)
    for y in (10.711,10.881):
        for j in (-1,1):
            turn_lock(s,"apron",side,(y,.636+.09*j),.13,.0071)


def dorsal_blade(s):
    # Small angled dark hatch on the shoulder of the central cover.
    seam=[(6.18,.001),(6.183,.404),(6.527,.411),
          (6.637,.212),(6.546,.008),(6.643,-.214),
          (6.533,-.406),(6.174,-.407),(6.182,-.01)]
    contour(s,"veil","spine",1,seam,.026,.00182)
    contour(s,"grey","spine",1,seam,.006,.00271)
    for sign in (1,-1):
        uv=[(6.431,.194),(6.516,.054),(6.612,.198),(6.517,.328)]
        infill(s,"panel","spine",sign,uv,.00171,7,.018)
        contour(s,"lateral","spine",sign,uv,.018,.0029,True,.023)
    center=spine_point(-1,6.531,.387)
    rows=[]
    for t in line(0.,1.,10):
        row=[]
        for a in line(0.,TAU,31)[:-1]:
            x=.038*math.cos(a)*(1.-.729*t)
            y=.133*math.sin(a)*(1.-.58*t)+.04*t
            z=-.055+.172*t+.238*x-.117*y
            row.append(center+vec((x,y,z)))
        rows.append(row)
    grid(s,["dark"]*3+["ext2"]*4+["grey","dark","panel"],rows,True,True)
    cap=center+vec((0.,.046,.111))
    bead(s,"lateral",cap,(.012,.05,.009),28,10)
    y=5.598
    path=[(y-.076,-.043),(y,-.134),(y+.077,-.059),
          (y+.077,.062),(y,.131),(y-.076,.048)]
    return path


def roof_fittings(root):
    s=batch(root,"dorsal_fairings")
    for side in (1,-1):
        shoulder_fairing(s,side)
    path=dorsal_blade(s)
    painted_surface(s)
    lid=batch(by_name("lift_lid")[0],"lift_hatch_seams")
    infill(lid,"panel","spine",1,path,.0021,7,.02)
    contour(lid,"subtle","spine",1,path,.012,.0035,True,.021)
    contour(lid,"veil","spine",1,[(5.595,-.101),(5.595,.103)],.009,.0038)
    for side in (1,-1):
        path=[(.046,.003),(.045,.504),(.042,.721),(.049,.926),(.117,.954),
              (.821,.95),(.956,.928),(.953,.743),(.947,.551),(.96,.017)]
        contour(lid,"subtle","fan_roof",side,path,.027,.00226,False,.021)
        row_studs(lid,"panel","fan_roof",side,[(.106,.898),(.865,.898)],.0043,.09)
        edge=[(.253,.773),(.462,.774),(.627,.767)]
        contour(lid,"panel","fan_roof",side,edge,.0053,.00172)
        lettering(lid,"lateral","fan_roof",side,label_box(.624,.853,.115,.022,side),
                  "NO STEP",.119,.00341)
    painted_surface(lid)
    for pivot in by_name("dorsal_hinge"):
        side=hand(pivot)
        edge=batch(pivot,"upper_seal")
        path=[(.041,.102),(.045,.333),(.042,.585),(.039,.822),(.041,.938),
              (.958,.938),(.962,.694),(.959,.463),(.957,.059)]
        contour(edge,"subtle","aux",side,path,.031,.00172,False,.032)
        contour(edge,"panel","aux",side,path,.005,.00248,False,.024)
        row_studs(edge,"fog","aux",side,[(.083,.863),(.915,.863)],.0042,.076)
        painted_surface(edge)


def dorsal_fittings(root):
    dorsal_seals(root)
    roof_fittings(root)


# Assembly: wing_decals
def leading_detail(s,zone,side):
    face=1 if zone=="wing" else -1
    sections=[]
    for x in line(2.316,5.312,113):
        a=plan_edges(x)[0]
        w=.461-.039*(x-2.316)
        section=[]
        for t,h in ((.026,.00142),(.082,.00157),(.151,.00168),(.233,.00172),
                    (.34,.00167),(.419,.00181),(.573,.00182),(.729,.00182),
                    (.762,.00188),(.793,.00182),(.862,.00173),(.96,.00169),
                    (1.,.00158)):
            section.append((x,a+w*t,h))
        sections.append(section)
    keys=["subtle","ext2","ext2","grey","ext2","ext2","subtle","panel",
          "grey","subtle","subtle","ext2"]
    edge_veil(s,zone,side,keys,sections)
    lip=[(2.306,7.947),(2.307,8.267),(2.311,8.414)]
    contour(s,"line",zone,side,lip,.0174,.00242,False,.019)
    for k,x in enumerate((2.822,3.793,4.734)):
        a,b=plan_edges(x)
        w=.461-.039*(x-2.316)
        if face>0:
            bounds=sweep_box(x,a+.471*w,.675,.15,.024,side*face)
            lettering(s,"letter",zone,side,bounds,"NO STEP",.151,.00368)
        row_studs(s,"grey",zone,side,[(x-.104,a+.844*w-.07),(x+.121,a+.844*w+.081)],
                  .0033,.046)
        contour(s,"grey",zone,side,[(x+.132,a+.112),(x+.132,a+w+.079)],.0049,.00273)
    path=[(2.291,8.398),(2.481,8.523),(2.593,8.608),(3.015,8.866),
          (4.931,10.099)]
    contour(s,"panel",zone,side,path,.0048,.00157)
    path=[(5.245,10.354),(5.307,10.42),(5.309,10.814)]
    contour(s,"lateral",zone,side,path,.031,.00242)
    row_studs(s,"line",zone,side,[(5.263,10.386),(5.284,10.492)],.0034,.037)


def tip_detail(s,zone,side):
    face=1 if zone=="wing" else -1
    border=[(4.906,10.854),(5.071,10.722),(5.266,10.889),(5.276,11.398),
            (4.908,11.47)]
    infill(s,"subtle",zone,side,border,.00156,11,.023)
    hatch=[(4.955,11.204),(4.955,10.868),(5.076,10.772),
           (5.213,10.915),(5.213,11.233)]
    contour(s,"deep",zone,side,hatch,.057,.00238,False,.061)
    contour(s,"grey",zone,side,hatch,.0053,.00319,False,.031)
    for x in (4.959,5.197):
        row_studs(s,"lateral",zone,side,[(x,10.928),(x,11.162)],.0037,.0589)
    tail=[(4.883,11.563),(5.291,11.463)]
    contour(s,"grey",zone,side,tail,.017,.00197)
    contour(s,"grey",zone,side,[(4.864,10.986),(4.864,11.559)],.005,.00228)
    if face>0:
        box=sweep_box(5.091,11.442,-.243,.162,.026,side)
        lettering(s,"letter",zone,side,box,"NO STEP",.151,.00356)
    # Shallow outline on the inner portion of the upper wing.
    if face>0:
        inner=[(2.41,11.037),(2.507,10.929),(2.631,10.941),
               (2.736,11.062),(2.645,11.197),(2.517,11.204)]
        infill(s,"subtle",zone,side,inner,.00149,8)
        contour(s,"panel",zone,side,inner,.0098,.00216,True,.028)
        for p in inner:
            n=colour_frame(zone,side,p)
            bright_bolt(s,colour_point(zone,side,p)+n*.0012,n,.00521,"grey","deep")
    else:
        # Pale broken lozenges and inboard service panels on the underside.
        for x,y,w,h in ((3.382,9.813,.347,.473),(4.073,10.342,.215,.352),
                        (4.492,10.658,.196,.289)):
            pts=[(x-w*.48,y),(x-w*.216,y-h*.574),(x+.155*w,y-.419*h),
                 (x+.474*w,y+.15*h),(x+.263*w,y+.56*h),
                 (x-.205*w,y+.509*h)]
            if side<0 and 3.92<x<4.172:
                continue
            infill(s,"ext2",zone,side,pts,.00172,9)
            contour(s,"subtle",zone,side,pts,.026,.00219,True,.043)
            contour(s,"panel",zone,side,pts,.005,.00294,True,.024)


def wing_finish(root):
    s=batch(root,"wing_borders")
    for side in (1,-1):
        for zone in ("wing","wing_under"):
            leading_detail(s,zone,side)
            tip_detail(s,zone,side)
            a,b=2.276,4.779
            path=[(a,wing_join(a)-.119),(b,wing_join(b)-.119)]
            contour(s,"grey",zone,side,path,.019,.00181)
            contour(s,"ext2",zone,side,[(a,wing_join(a)-.084),(b,wing_join(b)-.084)],
                    .038,.00194)
            row_studs(s,"panel",zone,side,[(a,wing_join(a)-.149),
                      (b,wing_join(b)-.149)],.0037,.092)
    stencil_finish(s,.161)


def flap_marking(s,zone,side):
    face=1 if zone=="flaperon" else -1
    xs=line(2.113,4.803,77)
    ribbons=[]
    for x in xs:
        c=wing_join(x)
        ribbons.append([(x,c+u,h)for u,h in ((.117,.0016),(.134,.00173),
                        (.151,.00177),(.181,.00173),(.221,.00171))])
    edge_veil(s,zone,side,["deep","grey","grey","ext2"],ribbons)
    a,b=xs[0],xs[-1]
    e,f=wing_join(a),wing_join(b)
    contour(s,"grey",zone,side,[(a,e+.649),(b,f+.649)],.029,.00173)
    contour(s,"deep",zone,side,[(a,e+.677),(b,f+.677)],.0057,.00245)
    row_studs(s,"panel",zone,side,[(a,e+.232),(b,f+.232)],.00361,.097)
    for x in (2.166,4.754):
        h=wing_join(x)
        contour(s,"panel",zone,side,[(x,h+.131),(x,h+.653)],.006,.00257)
        path=[(x-.034,h+.264),(x+.031,h+.249)]
        for r in (.0,.069,.142):
            contour(s,"lateral",zone,side,[(p,q+r)for p,q in path],.013,.00275)
    if face>0:
        box=sweep_box(4.614,wing_join(4.614)+.192,-.243,.153,.026,side)
        lettering(s,"letter",zone,side,box,"NO STEP",.153,.00382)


def trailing_borders(root):
    for hinge in by_name("flap_hinge"):
        side=hand(hinge)
        s=batch(hinge,"flap_finish")
        for zone in ("flaperon","flaperon_under"):
            flap_marking(s,zone,side)
        stencil_finish(s,.121)


def position_lamp(lights,platework,side,face):
    zone="wing" if face>0 else "wing_under"
    base=[(5.211,10.481),(5.264,10.429),(5.33,10.465),(5.336,10.708),
          (5.267,10.751),(5.219,10.694)]
    infill(platework,"dark",zone,side,base,.00255,7,.014)
    contour(platework,"fastener",zone,side,base,.0054,.00381,True,.026)
    # Paired lens assemblies. The coloured escutcheon wraps over the
    # leading end. A clear aft array sits in a satin metal ring.
    for j,y in enumerate((10.556,10.647)):
        uv=(5.291,y)
        p=colour_point(zone,side,uv)
        n=colour_frame(zone,side,uv)
        d=vec(Y)
        t=n.cross(d).normalized()
        key=("red" if side>0 else "green")if not j else "aqua"
        revolve(platework,["grey","fastener","dark","steel"],p,n,
                [(.0005,.041),(.0047,.041),(.0081,.0383),(.01,.035),(.011,.031)],36)
        bead(lights,key,p+n*.009,(.032,.03,.016),32,15,n)
        for k in (-1,1):
            q=p+t*.038*k+n*.0081
            rod(platework,"letter",q-n*.003,q+n*.002,.0029,7)
        for k in range(3):
            offset=(k-1)*.011
            points=[]
            for u in line(-.994,.994,16):
                h=math.sqrt(max(0.,1.-(offset/.03)**2))
                points.append(p+d*(.029*u*h)+t*offset+n*(.009+.016*math.sqrt(1-u*u)*h))
            conduit(platework,"letter",points,.00094,7)
    for uv in ((5.251,10.507),(5.232,10.662),(5.289,10.724)):
        p=colour_point(zone,side,uv)
        bright_bolt(platework,p+vec((.0,.0,.003*face)),(0.,0.,face),.0046,"silver","groove")


def wing_lights(root):
    lights=batch(root,"wingtip_lenses")
    platework=batch(root,"wingtip_mounts")
    for side in (1,-1):
        for face in (1,-1):
            position_lamp(lights,platework,side,face)
    flush(lights)
    painted_surface(platework)


def wing_decals(root):
    wing_finish(root)
    trailing_borders(root)
    wing_lights(root)


# Assembly: tail_decals
def fin_rim(s,zone,side):
    # Raised leading perimeter following the double sweep of the fin.
    sections=[]
    for t in line(.034,.982,77):
        x,a,b,z,c=fin_station(t)
        w=.376-.043*t if zone=="fin" else .186-.018*t
        row=[]
        for u in (.026,.077,.164,.277,.469,.617,.807,.966,1.):
            row.append((a+w*u,t,.00186))
        sections.append(row)
    keys=["subtle","ext2","deep","deep","deep","deep","deep","panel"]
    edge_veil(s,zone,side,keys,sections)
    sections=[]
    for t in line(.045,.984,67):
        x,a,b,z,c=fin_station(t)
        sections.append([(c-u,t,.00173)for u in (.036,.053,.077,.113,.133)])
    edge_veil(s,zone,side,["grey","panel","deep","grey"],sections)
    y0=13.768 if zone=="fin"else 13.503
    cap=[(y0,.89),(14.167,.89),(14.306,.983),(y0+.195,.983)]
    infill(s,"deep",zone,side,cap,.00148,8,.024)
    contour(s,"panel",zone,side,cap,.0061,.00214,True,.024)
    border=[(11.925,.026),(12.291,.032),(13.069,.041),(13.202,.071)]
    contour(s,"panel",zone,side,border,.007,.00223,False,.031)
    row_studs(s,"deep",zone,side,[(11.973,.058),(13.116,.061)],.00362,.092)
    if zone=="fin":
        # Slime light set in a muted grey housing and a thin upper glint.
        path=[(12.632,.413),(13.205,.701)]
        contour(s,"panel",zone,side,path,.048,.00278,False,.033)
        contour(s,"grain",zone,side,path,.033,.00318,False,.024)
        contour(s,"strip",zone,side,[(12.643,.419),(13.194,.696)],.021,.00394,False,.021)
        line1=[(13.581,.985),(14.372,.987)]
        contour(s,"fog",zone,side,line1,.019,.00241)
        row_studs(s,"lateral",zone,side,[(13.623,.953),(14.268,.961)],.0044,.082)
    else:
        for j in range(5):
            p=(14.018+j*.038,.918)
            turn_lock(s,zone,side,p,.0,.0097)
        for p in ((14.087,.934),(14.097,.947),(14.108,.934)):
            n=colour_frame(zone,side,p)
            bright_bolt(s,colour_point(zone,side,p)+.0023*n,n,.0079,"letter","grey")
        for y,t in ((11.984,.073),(13.196,.177)):
            row_studs(s,"lateral",zone,side,[(y,t),(y+.081,t+.064)],.0067,.021)
            row_studs(s,"fog",zone,side,[(y+.029,t),(y+.11,t+.064)],.0053,.021)


def fin_finish(root):
    s=batch(root,"fin_borders")
    for side in (1,-1):
        for zone in ("fin","fin_inside"):
            fin_rim(s,zone,side)
    stencil_finish(s,.084)
    for shaft in by_name("direction_hinge"):
        side=hand(shaft)
        s=batch(shaft,"rudder_finish")
        for zone in ("control","control_inside"):
            series=[]
            for t in line(.077,.976,66):
                x,a,b,z,c=fin_station(t)
                series.append([(c+d,t,.00168)for d in (.089,.118,.147,.168)])
            edge_veil(s,zone,side,["deep","grey","ext2"],series)
            row_studs(s,"grey",zone,side,[(13.489,.087),(14.597,.953)],.0046,.132)
            line1=[(13.823,.069),(14.761,.963)]
            contour(s,"grey",zone,side,line1,.0068,.00205,False,.035)
            seam=[(13.426,.074),(13.58,.119),(13.785,.119)]
            contour(s,"panel",zone,side,seam,.0082,.00201,False,.038)
        painted_surface(s)


def tailplane_finish(root):
    for shaft in by_name("tail_socket"):
        side=hand(shaft)
        s=batch(shaft,"tailplane_borders")
        for zone in ("stab","stab_under"):
            sweep=side if zone=="stab"else -side
            leading=[]
            for x in line(1.818,3.326,67):
                a,b=stabilator_edges(x)
                leading.append([(x,a+u,.00158)for u in (.016,.035,.058,.103,.134,.174)])
            edge_veil(s,zone,side,["subtle","ext2","grey","grey","panel"],leading)
            trailing=[]
            for x in line(1.133,3.327,83):
                a,b=stabilator_edges(x)
                trailing.append([(x,b-u,.00176)for u in (.019,.041,.072,.104,.158,.209,.238)])
            edge_veil(s,zone,side,["grey","deep","deep","deep","deep","grey"],trailing)
            inboard=[]
            for x in line(1.134,1.783,51):
                a,b=stabilator_edges(x)
                inboard.append([(x,a+u,.00171)for u in (.035,.078,.115,.182,.217)])
            edge_veil(s,zone,side,["ext2","grey","deep","grey"],inboard)
            path=[(3.176,13.856),(3.187,14.812),(2.991,14.878)]
            contour(s,"grey",zone,side,path,.039,.00246,False,.046)
            row_studs(s,"lateral",zone,side,[(3.131,13.914),(3.148,14.812)],.0037,.091)
            edge=[(1.783,12.869),(1.922,12.936),(2.133,13.099)]
            contour(s,"panel",zone,side,edge,.0078,.00221)
            path=[(1.976,15.106),(2.636,14.949)]
            row_studs(s,"grey",zone,side,path,.0037,.077)
            if zone=="stab":
                for x,y,w,h,f in ((2.478,15.126,.143,.027,-.238),
                                  (3.222,14.437,.133,.023,8.781)):
                    uv=sweep_box(x,y,f,w,h,sweep)
                    lettering(s,"letter",zone,side,uv,"NO STEP",.145,.00378)
        stencil_finish(s,.147)


def blast_warning(s,side):
    # Two-line outline on the outside of each moving fairing. It reads
    # upright when the curved shield is down beside the moving sleeve.
    zone="shield"
    border=label_box(12.774,.803,.458,-.173,side)
    contour(s,"cap",zone,side,border,.0062,.00279,True,.018)
    for j,msg in enumerate(("BEWARE","OF BLAST")):
        bounds=label_box(12.778,.839-.074*j,.328 if not j else .367,-.047,side)
        lettering(s,"header",zone,side,bounds,msg,.161,.00371)
    contour(s,"grey",zone,side,[(11.278,.688),(13.056,.71)],.0091,.00168)
    for v in (.062,.151,.61,.944):
        points=[(11.281,v),(12.051,v),(12.78,v),(13.086,v)]
        contour(s,"grey" if v<.1 else "deep",zone,side,points,.014,.00166,False,.023)
    for t in (.107,.915):
        row_studs(s,"fog",zone,side,[(11.356,t),(13.076,t)],.0046,.077)
    for y in (11.891,11.942):
        contour(s,"panel",zone,side,[(y,.022),(y,.961)],.015,.00182,False,.021)


def inner_shield(s,side):
    zone="shield_back"
    # Narrow pressed pads and low metal lips trace the visible edges.
    for v in (.041,.166,.931):
        path=[(11.264,v),(12.104,v),(13.078,v)]
        contour(s,"char",zone,side,path,.021,.00321,False,.021)
        contour(s,"smoked",zone,side,path,.0084,.0061,False,.023)
    for y in (11.281,12.978,13.065):
        profile=[(y,.048),(y,.923)]
        contour(s,"steel",zone,side,profile,.021,.0043,False,.026)
        contour(s,"bronze",zone,side,profile,.0081,.00492,False,.021)
    path=[(12.078,.229),(12.539,.229),(12.623,.301),
          (12.617,.543),(12.518,.612),(12.106,.612),(12.04,.537)]
    infill(s,"smoked",zone,side,path,.00358,11,.019)
    contour(s,"char",zone,side,path,.018,.00483,True,.021)
    for i in range(7):
        v=.286+.035*i
        contour(s,"muff",zone,side,[(12.11,v),(12.571,v)],.011,.0053)
    for y in (11.326,12.943):
        row_studs(s,"char",zone,side,[(y,.213),(y,.873)],.0057,.049)
    for t in (.116,.869):
        for y in (11.447,11.953,12.483,12.839):
            uv=(y,t)
            p=colour_point(zone,side,uv)
            n=colour_frame(zone,side,uv)
            bright_bolt(s,p+.0019*n,n,.0108,"silver","deep_metal")


def shield_details(root):
    for pivot in by_name("skirt_pivot"):
        side=hand(pivot.parent)
        s=batch(pivot,"shield_fittings")
        inner_shield(s,side)
        blast_warning(s,side)
        painted_surface(s,"satin")


def tail_decals(root):
    fin_finish(root)
    tailplane_finish(root)
    shield_details(root)


# Assembly: belly_details
def belly_steps(s):
    zone="keel"
    # Three contrasting inset patches either side of the longitudinal seam.
    for y,w,h,k in ((6.437,.128,.444,"grey"),(7.292,.18,.136,"line"),
                    (8.103,.19,.158,"slot"),(10.903,.179,.183,"ext2")):
        pts=[(y-w,-h*.486),(y-w*.582,-h),(y+w*.693,-h),
             (y+w,-h*.462),(y+w*.801,h*.68),(y+w*.511,h),
             (y-w*.657,h),(y-w,h*.481)]
        infill(s,k,zone,1,pts,.0027,8,.017)
        contour(s,"subtle",zone,1,pts,.019,.00239,True,.018)
        contour(s,"grey",zone,1,pts,.0042,.00326,True,.013)
    for j in range(7):
        y=7.178+j*.034
        contour(s,"dark",zone,1,[(y,-.125),(y+.032,.116)],.015,.00541)
    for side in (1,-1):
        path=[(6.682,.186),(6.976,.182),(7.123,.132),(7.408,.141),
              (7.544,.183),(8.307,.182),(8.687,.157),(9.928,.149),
              (10.159,.187)]
        contour(s,"panel",zone,side,path,.0067,.00198)
        contour(s,"grey",zone,side,[(10.298,.069),(10.427,.197),(10.704,.177),
               (10.812,.434),(11.122,.501)],.0063,.00218)
        contour(s,"panel",zone,side,[(6.321,.719),(6.429,.533),(6.583,.558)],.0061,.00251)
        row_studs(s,"lateral",zone,side,[(10.735,.304),(10.831,.793)],.00473,.057)
    # Small ventral blister in front of the folding fairings.
    ring=[(10.328+.174*math.cos(t),.207+.098*math.sin(t))
          for t in line(0.,TAU,52)[:-1]]
    infill(s,"dark",zone,1,ring,.0042,5,.019)
    contour(s,"grey",zone,1,ring,.0091,.0057,True,.012)
    rows=[]
    for v in line(0.,PI,27):
        y=10.328-.163*math.cos(v)
        p=colour_point(zone,1,(y,.207))
        w,h=.078*math.sin(v)**.591+.003,.11*math.sin(v)**.49+.003
        rows.append([p+vec((w*math.cos(q),0.,h*math.sin(q)))for q in line(0.,TAU,26)[:-1]])
    grid(s,["deep"]*6+["charcoal"]*12+["char"]*9,rows,True,True,True)


def aft_reveals(s,port):
    zone="sole"
    # Port dark round outlet and shadowed rim. A continuous glazed backing
    # avoids implying any internal construction behind the visible opening.
    center=(11.951,.529)
    field=[]
    for j,(w,h,d) in enumerate(((.179,.319,.00158),(.159,.287,.00351),
                                (.147,.251,.0064),(.137,.236,.0087),
                                (.124,.218,.0057),(.115,.198,.0036))):
        ring=[]
        for t in line(0.,TAU,58)[:-1]:
            uv=(center[0]+w*math.cos(t),center[1]+h*math.sin(t))
            p=colour_point(zone,1,uv)
            n=colour_frame(zone,1,uv)
            ring.append(p+n*d)
        field.append(ring)
    grid(port,["grey","char","smoked","char","deep_metal"],field,True)
    path=[(center[0]+.127*math.cos(t),center[1]+.211*math.sin(t))
          for t in line(0.,TAU,58)[:-1]]
    infill(port,"charcoal",zone,1,path,.00336,10,.011)
    for side in (-1,1):
        path=[(6.231,.129),(7.209,.184),(8.141,.192),(8.359,.246),
              (9.71,.235),(10.113,.135)]
        contour(s,"deep",zone,side,path,.039,.00167)
        contour(s,"panel",zone,side,path,.0062,.00247)
        path=[(5.407,.714),(5.691,.823),(6.229,.847),(8.773,.883),
              (9.071,.821),(10.152,.816),(10.277,.749)]
        contour(s,"grey",zone,side,path,.0075,.00214)
        path=[(10.21,.123),(10.34,.231),(10.268,.393),(10.427,.529),
              (10.378,.694),(10.544,.876),(11.201,.873)]
        contour(s,"subtle",zone,side,path,.029,.00189)
        contour(s,"grey",zone,side,path,.0063,.00261)
        for j in range(2):
            y=10.762+j*.597
            h=.434
            shape=[(y-.217,h-.107),(y-.149,h-.198),(y+.145,h-.198),
                   (y+.207,h-.092),(y+.188,h+.106),(y+.126,h+.196),
                   (y-.159,h+.196),(y-.211,h+.113)]
            infill(s,"ext2",zone,side,shape,.00149,7,.027)
            contour(s,"panel",zone,side,shape,.0061,.00264,True,.025)
            if side<0:
                contour(s,"grey",zone,side,[(y-.196,h),(y+.163,h)],.027,.00221)
        row_studs(s,"deep",zone,side,[(10.591,.705),(11.478,.705)],.0046,.082)
        contour(s,"grey",zone,side,[(11.628,.852),(11.811,.747),(12.386,.742),
               (12.567,.821),(12.934,.841)],.0063,.00247)
        shape=[(12.57,.174),(12.679,.133),(12.721,.383),(12.619,.396)]
        infill(s,"subtle",zone,side,shape,.00188,6,.016)
        if side>0:
            continue
        infill(s,"line",zone,side,[(10.236,.253),(10.397,.083),(10.383,.335)],
               .00293,5,.017)
        contour(s,"grey",zone,side,[(11.827,.299),(11.982,.146),
                (12.198,.188),(12.264,.477),(12.118,.692),(11.906,.623)],
                .0062,.0021,True,.024)


def lower_coating(root):
    s=batch(root,"keel_finish")
    port=batch(root,"port_recess")
    belly_steps(s)
    aft_reveals(s,port)
    stencil_finish(s,.118)
    flush(port)


def service_stripes(s,side):
    zone="service"
    # Subdued long streaks pick up the light when seen nearly edge on.
    sections=[]
    for a in line(.027,.971,68):
        row=[]
        for t,h in ((.136,.00147),(.177,.00154),(.23,.00163),(.275,.00165),
                    (.361,.00169),(.627,.00179),(.674,.00161),(.735,.00168),
                    (.82,.00173),(.861,.00181)):
            row.append((a,t,h))
        sections.append(row)
    edge_veil(s,zone,side,["ext2","subtle","ext2","ext","deep","grey",
                           "deep","grey","ext2"],sections)
    inset=[(.058,.218),(.147,.159),(.716,.144),(.767,.065),
           (.951,.104),(.94,.319),(.897,.541)]
    contour(s,"panel",zone,side,inset,.0067,.00254)
    for v in (.093,.918):
        row_studs(s,"grey",zone,side,[(.087,v),(.932,v)],.0039,.089)
    for j in range(3):
        p=(.137+j*.391,.823)
        turn_lock(s,zone,side,p,.13,.0118)


def hatch_finish(root):
    for holder in by_name("belly_hinge"):
        side=hand(holder)
        body=batch(holder,"lower_trim")
        service_stripes(body,side)
        stencil_finish(body,.281)
    for hinge in by_name("fan_gate"):
        side=hand(hinge)
        s=batch(hinge,"fan_door_finish")
        zone="lower_plate"
        for v in (.052,.941):
            row_studs(s,"grey",zone,side,[(.084,v),(.917,v)],.0043,.087)
        border=[(.066,.034),(.944,.034),(.941,.266),(.966,.436),
                (.952,.66),(.961,.864),(.888,.963),(.082,.963),
                (.057,.788),(.049,.512),(.066,.239)]
        contour(s,"subtle",zone,side,border,.018,.00173,True,.028)
        contour(s,"grey",zone,side,border,.0049,.00236,True,.021)
        stencil_finish(s,.211)


def brow_finish(root):
    s=batch(root,"brow_insets")
    # Pale circular spot and a dark trapezoidal pane side by side on the
    # shallow rise between the radome and the front of the windscreen.
    uv=[(1.482,.182),(1.535,.161),(1.562,.271),(1.545,.464),(1.486,.515)]
    infill(s,"panel","brow",1,uv,.00246,6,.009)
    contour(s,"line","brow",1,uv,.0046,.00338,True,.012)
    uv=[(1.491,.201),(1.537,.203),(1.545,.391),(1.495,.431)]
    infill(s,"camera","brow",1,uv,.0031,5,.008)
    uv=[(1.547+.034*math.sin(t),.284+.114*math.cos(t))for t in line(0.,TAU,39)[:-1]]
    infill(s,"flare","brow",-1,uv,.0021,5,.008)
    contour(s,"cap","brow",-1,uv,.0046,.0028,True,.009)
    for side in (-1,1):
        edge=[(1.628,.062),(1.632,.648),(1.601,.831),(1.618,.973)]
        contour(s,"panel","brow",side,edge,.005,.00202,False,.013)
        path=[(4.963,.294),(4.98,.677),(5.112,.805),(5.248,.725),
              (5.251,.345),(5.079,.241)]
        infill(s,"ext2","sole",side,path,.00215,9,.018)
        contour(s,"subtle","sole",side,path,.024,.00305,True,.022)
        contour(s,"panel","sole",side,path,.0047,.00342,True,.016)
        inset=[(5.018,.456),(5.081,.644),(5.178,.574),(5.11,.362)]
        infill(s,"grey","sole",side,inset,.00322,7,.017)
        uv=[(5.094+.026*math.cos(t),.502+.059*math.sin(t))for t in line(0.,TAU,31)[:-1]]
        infill(s,"belt","sole",side,uv,.00431,4,.012)
        path=[(5.299,.164),(5.461,.101),(5.895,.093),(6.044,.244),
              (5.899,.364),(5.43,.351)]
        contour(s,"panel","sole",side,path,.0049,.00227,True,.026)
        turn_lock(s,"sole",side,(5.946,.237),3.03,.031)
    painted_surface(s)


def fairing_reveal(s,side):
    # The short scalloped edge ahead of the pair of moving lower covers.
    edge=[]
    fold=[]
    for v in line(0.,1.,5):
        curve=[]
        upright=[]
        for t in line(0.,1.,56):
            p=shell_return(side,11.212,t)
            sweep=(p.y-11.212)*.931+.0009
            q=skin_uv("keel",side,(11.195,abs(p.x)/.802))
            curve.append(q+vec((0.,sweep*v,.00158*v)))
            upright.append(q+vec((0.,sweep-.009*v,.00158+.062*v)))
        edge.append(curve)
        fold.append(upright)
    grid(s,"ext2",edge,reverse=side>0)
    grid(s,["grey","nickel","char","char","primer"],fold,reverse=side>0)
    for j in range(4):
        point=fold[2][7+14*j]+.003*vec(Y)
        bright_bolt(s,point,Y,.0081,"nickel","char")
    line1=[rear_cutout(side,y,.037)-vec(X)*.011*side
           for y in line(11.253,11.995,28)]
    conduit(s,"char",line1,.017,14)
    for j in range(4):
        p=line1[3+6*j]
        block(s,"nickel",p+vec((side*.003,.026,.003)),(.027,.032,.073),.004)
        bright_bolt(s,p+vec((-.017*side,.026,.015)),(-side,0.,0.),.0081,"bronze","char")


def collar_position(a,t,r):
    return vec((r*math.sin(a),11.192+t,1.976-r*math.cos(a)))


def visible_rail(s):
    # Broken strips of heat staining, clamp bands and fine channels on the
    # exposed lower sleeve. These are surface details of the display model.
    for t,r in ((.208,.654),(.352,.661),(.563,.683),(.627,.689)):
        for j in range(-3,4):
            rows=[]
            for delta,v in ((-.017,-.021),(-.011,.008),(.011,.008),(.017,-.021)):
                rows.append([collar_position(a,t+delta,r+v)
                             for a in line(.425*j-.209,.425*j+.209,14)])
            grid(s,["char","fastener" if j%2 else "nickel","steel"],rows,reverse=True)
            for i in (0,-1):
                plate(s,"steel",[row[i]for row in rows],i==0)
            for angle in (-.157,.157):
                a=.425*j+angle
                p=collar_position(a,t,r+.009)
                bright_bolt(s,p,(math.sin(a),0.,-math.cos(a)),.0091,"silver","char")
    for j,key in enumerate(("nickel","char","bronze","steel")):
        path=[]
        for a in line(-1.39,1.39,124):
            t=.428+.027*j+.021*math.cos(a*6.57)
            t+=.084*ease(.782,1.219,abs(a))
            h=.693+.003*j+.008*(1.-math.cos(1.32*a))
            path.append(collar_position(a,t,h))
        conduit(s,key,path,.0093,12)
        for k in (7,19,41,61,82,104,116):
            rod(s,"silver",path[k],path[k+1],.0124,15,.0018)
    for side in (-1,1):
        a=side*.876
        n=vec((math.sin(a),0.,-math.cos(a)))
        p=collar_position(a,.373,.687)
        block(s,"char",p,(.172,.159,.059),.0095,n,Y)
        block(s,"steel",p+.031*n,(.151,.142,.029),.006,n,Y)
        v=n.cross(vec(Y))
        for u in (-1,1):
            for j in (-1,1):
                bright_bolt(s,p+.046*n+.056*j*vec(Y)+.053*u*v,n,.009,"silver","char")
        for j in range(3):
            p=collar_position(side*(.195+.236*j),.203,.669)
            a=side*(.195+.236*j)
            n=vec((math.sin(a),0.,-math.cos(a)))
            u=n.cross(vec(Y))
            block(s,"nickel",p,(.113,.142,.023),.007,n,Y)
            block(s,"steel",p+.012*n,(.091,.108,.021),.004,n,Y)
            for i in (-1,1):
                q=p+.018*n+u*.034*i
                rod(s,"silver",q+.021*vec(Y),q+.109*vec(Y),.0124,14,.0011)
    # A rounded fixed inset keeps the reveal dark as the separate sleeve
    # rotates. There is no visible through-hole beyond the outer housing.
    revolve(s,["char","smoked","nickel","steel","char","deep_metal","char"],
            (0.,11.192,1.976),Y,[(.689,.674),(.703,.686),(.711,.689),(.722,.69),
            (.737,.687),(.747,.653),(.752,.571),(.758,.347)],96)


def aft_races(root):
    s=batch(root,"fixed_reveal")
    for side in (-1,1):
        fairing_reveal(s,side)
    painted_surface(s,"satin")
    s=batch(root,"sleeve_relief")
    visible_rail(s)
    painted_surface(s,"satin")


def belly_details(root):
    lower_coating(root)
    hatch_finish(root)
    brow_finish(root)
    aft_races(root)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # The lift fan uses linked blades. Its nickel sheen follows each instance.
    # Preserve vertex variations on the skin, sensor facets and nozzle shields.
    apply_finishes(root, [
        layer("coat", "satin", .387, .526, .375, pitch=1.828),
        layer("mark", "satin", .178, .636, .257, pitch=1.828),
        layer("grey ext ext2", "satin", .334, .553, .315, pitch=1.828),
        layer("dark deep shadow black", "satin", .213, .672, .34),
        layer("tinted", "glass", .495, .084, coat=(.681,.051)),
        layer("optical", "glass", .667, .092, coat=(.82,.053)),
        layer("window cool", "glass", .748, .125, coat=(.604,.062)),
        layer("landing aqua visor camera", "glass", .423, .106, coat=(.536,.074)),
        layer("steel fastener silver", "alloy", .861, .411, .45),
        layer("nickel", "alloy", .872, .384, .407, pitch=.414),
        layer("deep_metal", "alloy", .715, .541, .415),
        layer("satin", "temper", .803, .478, .542, pitch=.942),
        layer("char", "temper", .747, .551, .582),
        layer("smoked", "temper", .588, .631, .607),
        layer("liner inside", "temper", .453, .752, .653),
        layer("bronze", "alloy", .824, .469, .477),
        layer("groove cable seal slot charcoal", "trim", .018, .743),
        layer("cast primer hub", "paint", .156, .489, .293, coat=(.225,.19)),
        layer("inside_lid inner_frame", "paint", .079, .501, .296, coat=(.29,.226)),
        layer("chrome", "chrome", .978, .122),
        layer("rubber", "rubber", .009, .829, .64, colour="292b2d"),
        layer("contact", "rubber", .019, .762, .789, colour="363737"),
        layer("coal glove", "weave", .045, .838, .396),
        layer("console bezel", "trim", .102, .637),
    ])
