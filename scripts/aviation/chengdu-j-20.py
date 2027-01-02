"""J-20 single-seat air-show study. All dimensions in metres.

Station zero is the nose. The positive transverse coordinate is the port
side. The section curves, fittings and lettering are original display
geometry, interpolated from photographs rather than engineering sections.
"""
L = 21.2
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


def paint_finish(s):
    # Each patch is shaped in aircraft coordinates. Its smooth edge can
    # therefore cross the split between wing, flap, and aileron.
    colors = []
    # The two wings of the display jet have different paint boundaries.
    # These stations are independent of base mesh topology.
    port=((11.92,2.937),(12.93,3.276),(13.487,3.102),(13.865,3.365),
          (14.365,3.398),(14.791,3.222),(15.68,3.462),(16.083,3.53),
          (16.173,3.338),(16.205,2.389),(16.424,1.917),(16.805,1.817),
          (17.331,1.922),(18.37,2.553),(19.04,2.291))
    starboard=((11.836,2.742),(12.645,2.736),(13.88,3.261),(14.686,3.317),
               (15.127,3.463),(15.434,3.927),(15.894,4.095),(16.347,5.447),
               (16.756,5.722),(17.284,5.672),(17.478,4.984),(17.623,3.236),(18.627,2.235))
    lobes=(
        (-.26,5.719,.622,.888,.58),(.467,6.948,.813,.831,.979),
        (-.579,7.251,.851,.819,.112),(-.871,8.313,.446,.892,.841),
        (.288,9.876,1.283,.801,1.03),(.958,10.721,.527,1.238,.143),
        (-.666,9.647,.713,.521,1.373),(-1.426,9.323,.48,1.074,.32),
        (-.336,10.745,.516,.633,.922),(1.719,12.237,.591,.836,.786),
        (-1.76,13.126,.867,.701,-.744),(-2.474,13.74,.592,.954,-.391),
        (.428,14.823,.91,1.156,1.15),(-.314,14.392,.57,1.044,.25),
        (-.811,16.077,.624,1.307,-1.18),(.94,15.974,.588,1.072,.43),
        (-.042,17.371,.892,1.046,.412),(.796,18.48,.41,1.376,.729)
    )
    for x, y, z in s["pts"]:
        a=abs(x)
        u=y+.163*math.sin(2.28*x+.73*y)+.059*math.sin(9.33*x-y)+.033*math.cos(13.17*x+2.871*y)
        v=x+.136*math.sin(2.755*y-.429*x)+.053*math.cos(7.6*y+1.7*x)
        shade=1.34
        if a<3.24:
            for cx,cy,dx,dy,slant in lobes:
                w=v-cx
                d=u-cy-slant*w
                if abs(w)<dx*1.21 and abs(d)<dy*1.21:
                    shade=min(shade,(w/dx)**2+(d/dy)**2)
        island=ease(1.154,.853,shade)
        wing=ease(1.882,2.391,a)
        tip=0.
        if a>1.611 and y>11.:
            edge=a+.032*math.cos(8.27*y+13.036*x)+.026*math.cos(19.243*y+8.65*x)
            station=y+.056*math.sin(4.74*x+1.16*y)+.017*math.cos(12.09*x)
            limit=spline(port if x>0 else starboard,station)[0]
            tip=ease(limit-.077,limit+.083,edge)
            if x<0:
                tip=1.-tip
                tip=max(tip,ease(16.76,17.551,y)*ease(2.24,3.614,a))
        elif a>1.611:
            edge=a-.28*math.cos(1.692*y+1.59*x)-.066*math.cos(13.291*x)
            tip=ease(2.36,2.493,edge)*ease(6.749,7.232,y)
        patch=lerp(island,tip,wing)
        darken=max(ease(2.154,2.72,z),ease(1.31,2.381,a))*ease(3.611,5.478,y)
        base=lerp(.143,.214-.061*patch,darken)
        base-=.009*ease(3.11,6.2,a)+.038*wing*tip
        base-=.014*ease(5.9,7.16,y)*ease(8.51,7.226,y)*ease(1.452,.62,a)
        base+=.005*math.sin(x*11.63+y*1.81)*math.cos(z*13.17-y*3.1)
        colors.extend((base*.926,base*.981,base*1.094,1.))
    return flush(s,colors)


def deck_cut(s):
    # Width to the rebated edge of the cockpit opening. The nearly straight
    # skirt runs lower than the glazing and lifts with it when open.
    if s <= 2.616 or s >= 5.94:
        return 0.
    return spline(((2.616,0.),(2.675,.123),(2.85,.268),(3.07,.422),
                   (3.31,.543),(3.4,.566),(3.97,.598),(4.836,.633),
                   (5.38,.645),(5.604,.641),(5.679,.595),
                   (5.841,.342),(5.915,.144),(5.94,0.)),s)[0]


def cone_joint(k, u):
    # Stepped insulating edge around the removable grey nose cone.
    if k == 0:
        if u>.741:
            return 1.846+.462*(1-u)
        if u>.527:
            return 1.878+.316*(.741-u)
        return 1.856+.186*(.527-u)
    if k == 1:
        if u<.159:
            return 1.846
        if u<.511:
            return 1.846-.584*(u-.159)
        if u<.677:
            return 1.641
        return 1.641-.481*(u-.677)
    if k == 2:
        return 1.486+.051*u
    return 1.537


def nose_stations():
    return intervals((0.,.08,.74,1.375,2.054,2.616,2.675,2.81,3.31,3.4,3.7,4.823,4.9,5.604,5.679,5.841,5.915,5.94,6.16),.036)


def nose_station(t,k,u,start):
    fit=ease(1.18,1.84,t)*ease(2.71,1.84,t)
    offset=(.003 if start else -.003) + cone_joint(k,u)-1.84
    return t+fit*offset


def fore_sections(s):
    # Half breadth, upper centre, chine, lower arris (x,z), keel, keel breadth.
    return spline((
        (0.,   .002,2.061,2.06,.0014,2.059,2.058,.0006),
        (.22,  .088,2.158,2.079,.061,1.98,1.974,.024),
        (.63,  .241,2.332,2.122,.169,1.845,1.818,.075),
        (1.19, .419,2.534,2.171,.293,1.702,1.648,.144),
        (1.88, .586,2.739,2.226,.427,1.601,1.532,.221),
        (2.5,  .690,2.866,2.271,.517,1.551,1.474,.269),
        (3.13, .753,2.995,2.31, .568,1.489,1.402,.313),
        (3.98, .811,3.122,2.368,.619,1.414,1.323,.37),
        (4.81, .856,3.182,2.44, .657,1.345,1.25,.431),
        (5.38, .909,3.211,2.502,.682,1.344,1.241,.472),
        (5.9,  .989,3.19, 2.58, .696,1.355,1.259,.501),
        (6.16,1.021,3.165,2.616,.704,1.361,1.27,.514)
    ),s)


def crown(b, top, chine, x):
    t = x/b
    return lerp(top, chine, (.64 + .36*t*t)*t*t)


def fore_top(s, x, add=0.):
    b, top, chine = fore_sections(s)[:3]
    return x, s, crown(b,top,chine,abs(x)) + add


def shoulder_start(u):
    if u<.245:
        return 5.086 - 1.238*u
    return lerp(4.783,6.109,(u-.245)/.755)


def fore_lower(g, k, u, s=6.16):
    b, top, chine, hx, hz, bottom, foot = g
    if k == 1:
        # Faceted cheek evolving into the raised inlet shoulder.
        blend = ease(shoulder_start(u),6.176,s)
        bulge = blend*(.309 - .192*u)*math.sin(PI*u)**1.16
        return lerp(b,hx,u)+bulge, lerp(chine,hz,u)
    if k == 2:
        return lerp(hx,foot,u), lerp(hz,bottom,u) + u*(1-u)*.019*min(1.,b)
    return foot*(1-u), bottom


def fore_cheek(s, u, sign, add=0.):
    x, z = fore_lower(fore_sections(s), 1, u, s)
    return sign * (x+add), s, z


def mid_sections(s):
    # The short outer chine widens into the wing glove. The lower corner
    # moves inboard under the tail as the two circular fairings separate.
    return spline((
        (6.16,1.021,3.165,2.616,1.801,2.442,1.314,1.411,.704,1.361,1.27,.514),
        (6.45,1.062,3.138,2.64,1.841,2.5,1.368,1.394,.731,1.343,1.244,.532),
        (6.95,1.076,3.102,2.662,1.888,2.562,1.438,1.334,.803,1.291,1.17,.573),
        (8.,1.11,3.065,2.68,1.914,2.579,1.491,1.268,.931,1.244,1.163,.673),
        (9.65,1.183,3.025,2.689,1.95,2.557,1.533,1.254,1.095,1.221,1.166,.82),
        (10.68,1.246,3.012,2.67,2.268,2.502,1.581,1.276,1.162,1.229,1.173,.877),
        (11.84,1.294,3.002,2.652,2.562,2.468,1.492,1.306,1.204,1.232,1.18,.96),
        (12.69,1.338,3.005,2.653,2.607,2.456,1.416,1.302,1.224,1.218,1.158,.942),
        (13.92,1.429,3.001,2.66,2.628,2.474,1.543,1.34,1.286,1.185,1.145,.863),
        (15.3,1.516,2.99,2.702,2.615,2.487,1.842,1.481,1.382,1.276,1.211,.782),
        (16.28,1.543,2.974,2.68,2.533,2.452,2.011,1.698,1.386,1.396,1.31,.704),
        (17.92,1.565,2.897,2.583,2.467,2.428,2.23,1.978,1.493,1.54,1.457,.649),
        (18.9,1.575,2.845,2.529,2.44,2.412,2.3,2.063,1.542,1.62,1.506,.616)
    ), s)


def barrel_point(deg):
    a = math.radians(deg)
    return .786+.735*math.cos(a), 2.108+.735*math.sin(a)


def tail_section(k, u):
    if k == 0:
        if u < .063:
            x, z = barrel_point(157)
            return x*u/.063, z-.028*(1-u/.063)**2
        return barrel_point(157-139*(u-.063)/.937)
    if k == 1:
        return bez(barrel_point(18),(1.647,2.351),(2.123,2.556),(2.417,2.42),u)
    if k == 2:
        return bez((2.417,2.42),(2.452,2.408),(2.455,2.398),(2.45,2.38),u)
    if k == 3:
        return bez((2.45,2.38),(2.441,2.345),(2.205,2.198),(2.08,2.161),u)
    if k == 4:
        return bez((2.08,2.161),(1.891,2.099),(1.532,2.112),barrel_point(-14),u)
    if k == 5:
        return barrel_point(-14-105*u)
    if u < .778:
        return barrel_point(-119-38*u/.778)
    x, z = barrel_point(-157)
    return x*(1-u)/.222, z+.034*((u-.778)/.222)**2


def wing_glove(x,y):
    # Both parts use the same height and transverse tangent along the
    # shoulder. The two undersides continue into the centre body.
    z,m=spline(((11.76,2.491,-.105),(12.093,2.499,-.116),
                (12.581,2.545,-.12),(13.122,2.589,-.105),
                (13.83,2.616,-.082),(14.44,2.623,-.065),
                (15.12,2.615,-.052),(15.88,2.594,-.026),
                (16.63,2.565,.006),(17.38,2.525,.021),
                (17.87,2.501,.024),(18.132,2.48,.016),
                (18.38,2.466,.006),(18.91,2.444,-.038)),y)
    return z+m*(x-2.313)


def mid_point(s, g, k, u):
    b,top,side,w,ridge,bx,bz,hx,hz,bottom,foot = g
    lead = ease(7.33,6.16,s)
    shift = 0.
    if k == 0:
        x = u*b
        z = crown(b,top,side,x)
    elif k == 1:
        slope = 2.72*(top-side)/b
        x,z = bez((b,side),(b+.102,side-.102*slope),(w-.22,ridge+.041),(w,ridge),u)
        shift = -.363*u
    elif k == 2:
        x,z = bez((w,ridge),(w+.019,ridge-.005),(w+.025,ridge-.014),(w+.016,ridge-.038),u)
        shift = -.363+.006*u
    elif k == 3:
        # Rounded undercut below the shoulder, tapering inboard towards
        # the front edge of the open main-wheel bay.
        f = ease(9.614,12.43,s)*ease(16.337,14.15,s)
        tuck = .728*(1-(1-u)**11) + .272*u
        x = lerp(w+.016,bx,lerp(u,tuck,f))
        z = lerp(ridge-.038,bz,u)
        shift = -.357+.312*u
    elif k == 4:
        x,z = bez((bx,bz),(bx-.038,bz-.057),(hx+.131,hz+.011),(hx,hz),u)
        shift = -.045*(1-u)
    elif k == 5:
        x = lerp(hx,foot,u)
        z = lerp(hz,bottom,u) + .019*u*(1-u)
    else:
        x,z = foot*(1-u),bottom
    if s > 13.28:
        r,t = tail_section(k,u)
        f = ease(13.28,18.9,s)
        x,z = lerp(x,r,f),lerp(z,t,f)
        hump = math.sin(f*PI)
        # Keep both slopes continuous across the barrel/shoulder join.
        bulge=hump*ease(2.392,2.131,x)
        z += .123*bulge*math.exp(-((x-.827)/.475)**2) if k<=1 else 0.
        z -= .072*bulge*math.exp(-((x-.844)/.525)**2) if k>=3 else 0.
    if k<=1 and x<2.415 and s>11.735:
        aft=ease(15.472,18.23,s)
        weight=ease(.927+.61*aft,1.857+.254*aft,x)*ease(2.415,2.354,x)
        weight*=ease(11.735,12.447,s)*ease(18.9,18.256,s)
        target=wing_glove(x,s)-.412*max(0.,x-2.304)**1.67
        z=lerp(z,target,weight)
    return x,s+shift*lead,z


def well_start(k,u):
    # Raked forward lip visible in opposite front three-quarter views.
    if k==3:
        return spline(((.224,12.438),(.437,12.398),(.784,12.492),(1.,12.613)),u)[0]
    return spline(((0.,12.613),(.185,12.636),(.563,12.657),(.849,12.679),(1.,12.701)),u)[0]


def mid_surface(s, k, u, sign=1, add=0.):
    x,t,z = mid_point(s,mid_sections(s),k,u)
    if k in (0,1):
        z += add
    elif k >= 4:
        z -= add
    else:
        x += add
    return sign*x,t,z


def intervals(nodes, step):
    out = [nodes[0]]
    for a,b in zip(nodes, nodes[1:]):
        out.extend(line(a,b,math.ceil((b-a)/step))[1:])
    return out


def hood_edge(s):
    x = deck_cut(s)
    z = fore_top(s,x)[2]
    return x,z


def canopy_height(s):
    return spline(((2.616,2.91),(2.808,2.936),(3.048,3.031),(3.425,3.257),
                   (3.765,3.449),(4.084,3.523),(4.266,3.535),(4.521,3.52),
                   (4.962,3.438),(5.389,3.339),(5.731,3.245),(5.94,3.192)),s)[0]


def hood_point(s,t,add=0.):
    edge,foot=hood_edge(s)
    half,z=spline(((2.616,.005,2.902),(2.808,.052,2.927),(3.028,.239,2.968),
                   (3.17,.33,2.934),(3.331,.413,2.884),(3.386,.43,2.883),
                   (3.854,.475,2.922),(4.382,.505,2.976),(5.389,.527,3.071),
                   (5.594,.522,3.099),(5.788,.338,3.139),
                   (5.94,.006,3.187)),s)
    half=max(.002,min(half,edge*.95))
    z=max(foot+.012,z)
    angle=1.31+.162*ease(3.06,3.8,s)*ease(5.76,4.61,s)
    f=(math.cos(t*angle)-math.cos(angle))/(1-math.cos(angle))
    rise=max(.004,canopy_height(s)-z)
    x=half*math.sin(t*angle)/math.sin(angle)
    return x+add*math.sin(t*angle),s,z+f*rise+add*math.cos(t*angle)


def wing_y(x):
    leading = 16.625 + 1.133*(x - 6.505)
    trailing = 18.106 + .21*(6.505-x)
    hinge = 17.316 + .205*(6.505-x)
    return leading, trailing, hinge


def wing_at(x, y, upper=1, add=0.):
    # The spanwise thickness variation carries across the flap cut.
    a = abs(x)
    f = clamp((a - 2.25)/4.255)
    lo,hi,hinge = wing_y(a)
    t = clamp((y-lo)/(hi-lo))
    mid = 2.299+.041*t+.107*(1-f)
    fat = (.038+.168*(1-f)**1.24)*2.59*math.sqrt(t)*(1.002-t)
    crown_z=mid+fat+.004
    base_z=mid-fat-.004
    if a<3.023:
        v=max(0.,2.313-a)
        top=wing_glove(a,y)-.015*v-1.653*v*v
        t=lerp(1.,ease(.036,.484,y-lo),ease(2.353,2.647,a))
        crown_z=lerp(crown_z,min(top,crown_z+.055*t),ease(3.023,2.405,a))
        base_z=min(crown_z-.008,base_z)
    return x,y,lerp(base_z,crown_z,.5+upper*.5)+upper*add


def wing_strip(s, key, p, q, sign, h=1, radius=.0045, n=25):
    path = []
    for f in line(0.,1.,n):
        x = sign * lerp(p[0],q[0],f)
        y = lerp(p[1],q[1],f)
        path.append(wing_at(x,y,h,.0014))
    if key=="outline":
        ribbon(s,key,[vec(p)+vec((0.,0.,.0018*h)) for p in path], [vec(Z)*h for p in path],radius)
    else:
        conduit(s,key,path,radius,7)


def ribbon(s,key,path,axes,radius):
    rows=[]
    for index,p in enumerate(path):
        along=path[min(len(path)-1,index+1)]-path[max(0,index-1)]
        across=along.cross(axes[index]).normalized()*radius
        rows.append([p-across,p+across])
    grid(s,key,rows)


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


def emblem_strokes():
    # Open-outline stars with separate side bars and the 八一 lettering.
    star=[]
    for j in range(10):
        t=j*PI/5
        r=1. if j%2==0 else .407
        star.append((r*math.sin(t),-r*math.cos(t)))
    marks=[star+[star[0]]]
    for g in (-1,1):
        a=(g*1.037,-.233)
        b=(g*2.672,-.233)
        c=(g*2.672,.278)
        d=(g*.657,.278)
        e=(g*.619,.084)
        marks.append([a,b,c,d,e,a])
    marks.extend((((-.18,-.061),(-.206,.036),(-.279,.131)),
                  ((-.2,-.091),(-.116,-.091),(-.089,.046),(-.047,.122)),
                  ((.031,.004),(.267,.004))))
    return marks


def spindle(s,key,center,length,radius,ratio=.75,n=32,rows=20):
    x,y,z = center
    sections = []
    for u in line(.004,.997,rows):
        r = radius*math.sin(PI*u)**ratio
        sections.append([(x+r*math.sin(t),y+(u-.5)*length,z+.86*r*math.cos(t))
                         for t in line(0.,TAU,n)[:-1]])
    grid(s,key,sections,True,True)


def canard_at(sign, f, t, h=1, add=0.):
    # The parked foreplanes have their leading edges raised. Their local
    # coordinates remain in this attitude until the display control moves.
    x = 1.967 + 1.961*f
    y = lerp(6.787 + 2.092*f,9.437+.206*f,t)
    z = 2.539+.319*f+.023*(t-.5)
    bevel = 1-.73*ease(.988,1.,f)-.29*ease(.014,0.,f)
    z += h*(.004 + (1.03-.62*f)*.294*math.sqrt(t)*(1-t))*bevel + add*h
    a=math.radians(-14.078)
    yp=8.261+(y-8.261)*math.cos(a)-(z-2.539)*math.sin(a)
    zp=2.539+(y-8.261)*math.sin(a)+(z-2.539)*math.cos(a)
    return sign*x,yp,zp


def fin_edges(v):
    if v < .13:
        a=17.031+3.861*v
    elif v < .177:
        a=17.533-(v-.13)*5.93
    else:
        a=17.254+2.817*(v-.177)
    b=19.663+1.465*v
    if v>.88:
        b=20.952-(v-.88)*1.041
    return a,b


def fin_at(sign, h, v, t, extra=0.):
    a,b=fin_edges(v)
    y=lerp(a,b,t)
    thickness=(.119-.068*v)*2.534*math.sqrt(t)*(1-t) + .005
    thickness*= 1-.68*ease(.985,1.,v)
    x=2.096+1.253*v+(.249-.029*v)*(y-(18.536+1.709*v))+(thickness+extra)*h
    rocker=.055*ease(.287,0.,t)*ease(.143,0.,v)
    return sign*x,y,2.563+2.127*v+rocker-.137*t*v**4


def fin_mark(sign, y, z, extra=.002):
    v=(z-2.563)/2.127
    a,b=fin_edges(v)
    return fin_at(sign,1,v,(y-a)/(b-a),extra)


def tail_extension(k,u,d,sign):
    x,z=tail_section(k,u)
    f=clamp((x-1.485)/.966)
    y=18.9 + d*(2.3-.172*f)
    x=lerp(x,1.802+.526*f,d**1.611)
    h=2.291+.038*f+.037*clamp((z-2.248)/.167,-1.,1.)
    z=lerp(z,h,d**1.371)
    return sign*x,y,z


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
        for a,r in ((.914,.646),(.965,.805),(.943,.855)):
            flare=.0031*radius
            h=width*a*.5
            revolve(s,"contact",c,axis,
                    [(h-flare*2,r*radius+flare),(h+flare,r*radius),(h-flare*2,r*radius-flare)],
                    92,False)
        # The mould marks and red index line are physical geometry.
        for j in range(2):
            t=2.981+j*1.283
            path=[]
            for f in line(.596,.891,19):
                rise=math.sqrt(max(0.,1.-((f-.757)/.285)**2))
                u=.695+.276*rise
                path.append((x+side*width*u*.5,y+radius*f*math.cos(t),z+radius*f*math.sin(t)))
            conduit(s,"scarlet",path,.0031,7)
        for j in range(14):
            t=.121+j*.071
            a=vec((0.,math.cos(t),math.sin(t)))
            b=axis.cross(a)
            p=c+axis*(.482*width)+a*(radius*.744)
            block(s,"contact",p,(radius*.024,radius*(.044+.008*(j%3)),radius*.009),
                  0.,axis,b)


def wheel_hub(s, center, r, width, n, outside, deep):
    c=vec(center)
    h=width/2
    # Machined dish, inset annular channels and a darker brake cover.
    revolve(s,"alloy",c,X,[(-h*.79,r*.497),(h*.79,r*.497)],56,False)
    rod(s,"steel",c-vec(X)*h*.85,c+vec(X)*h*.85,.122*r,32)
    for shift in (-1,1):
        axis=vec((shift,0.,0.))
        key="tungsten" if deep and shift==outside else "ceramic" if not deep else "gunmetal"
        profile=((.764,.521),(.883,.524),(.913,.516),(.926,.487),(.908,.471),
                 (.855,.448),(.753,.438),(.731,.361),(.741,.287),(.819,.227),
                 (.862,.199),(.864,.125),(.856,.099))
        d=[(h*a,r*b)for a,b in profile]
        revolve(s,[key,key,key,"alloy",key,key,key,key,"alloy",key,key,"steel"],c,axis,d,64,False)
        rod(s,"steel",c+axis*(.764*h),c+axis*(.947*h),r*.132,32,.004)
        rod(s,"alloy",c+axis*(.876*h),c+axis*(.955*h),r*.112,8,.003,False)
        rod(s,"groove",c+axis*(.945*h),c+axis*(.959*h),r*.053,18,.001)
        for j in range(n):
            phi=j*TAU/n
            radial=vec((0.,math.cos(phi),math.sin(phi)))
            p=c+axis*(.751*h)+radial*(.366*r)
            rod(s,"groove",p-axis*.01,p+axis*.001,.069*r,16,.002)
            rod(s,"seal",p,p+axis*.002,.049*r,14,.001)
            p=c+axis*(.864*h)+radial*(.164*r)
            rod(s,"gunmetal",p-axis*.002,p+axis*.003,.032*r,12)
            rod(s,"fastener",p+axis*.002,p+axis*.009,.023*r,6,.0009,False)
            phi+=PI/n
            p=c+axis*(.758*h)+vec((0.,math.cos(phi),math.sin(phi)))*(.401*r)
            rod(s,"alloy",p-axis*.004,p+axis*.003,.023*r,10)
        if deep and shift!=outside:
            bracket=c+axis*(h*.847)
            revolve(s,"tungsten",bracket,axis,[(0.,r*.43),(.025,r*.427),(.037,r*.405),
                    (.037,r*.294),(.019,r*.271),(0.,r*.267)],59,False)
            for t in line(0.,TAU,7)[:-1]:
                a=vec((0.,math.cos(t),math.sin(t)))
                p=bracket+axis*.047+a*(.348*r)
                block(s,"gunmetal",p,(.077,.063,.044),.008,axis,a)
                bright_bolt(s,p+axis*.023,axis,.01,"steel","seal")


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


def skin_uv(zone, sign, p):
    s,u=p
    if zone<0:
        g=fore_sections(s)
        if zone==-1:
            x=g[0]*u
            return vec((sign*x,s,crown(g[0],g[1],g[2],x)))
        x,z=fore_lower(g,-1-zone,u,s)
        return vec((sign*x,s,z))
    return vec(mid_surface(s,zone,u,sign))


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
    for i,p in enumerate(points):
        n=skin_frame(zone,sign,nodes[i])
        q=points[i-1] if i>0 or closed else p
        r=points[(i+1)%len(points)] if i<len(points)-1 or closed else p
        across=(r-q).cross(n).normalized()*(width*.5)
        rows.append((p+depth*n-across,p+depth*n+across))
    if closed:
        rows.append(rows[0])
    grid(s,key,rows)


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


def flush_fastener(s, key, zone, sign, p, r):
    n=skin_frame(zone,sign,p)
    q=skin_uv(zone,sign,p)+.0017*n
    u,v,w=basis(n)
    pts=[q+r*(math.cos(t)*u+math.sin(t)*v) for t in line(0.,TAU,8)[:-1]]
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


# Assembly: airframe
def colours(root):
    # Cool irregular greys of the flying display aircraft.
    material("dorsal", "818996", .397, .426, paint=True)
    material("pewter", "79818c", .34, .44)
    material("belly", "686f78", .26, .49)
    material("radome", "5b6a75", .195, .462)
    material("satin", "939da4", .28, .435)
    material("lip", "d0d8d8", .283, .405)
    material("outline", "aab4ba", .18, .482)
    material("service", "646e79", .245, .49)
    material("shadow", "4e5864", .26, .495)
    material("grey", "59616b", .27, .49)
    material("groove", "282e37", .2, .55)
    material("seal", "191f28", .15, .56)
    material("dark", "090e14", .08, .86)
    material("throat", "292f36", .25, .67)
    material("canopy", "746771", .52, .116, .309)
    material("hud", "72d78a", .52, .119, .481, .395)
    material("mirror", "2e4854", .68, .116)
    material("gold", "907350", .72, .196)
    material("seat", "434845", .08, .74)
    material("belt", "646a5a", .081, .624)
    material("cloth", "343a3c", .092, .799)
    material("harness", "7d8584", .195, .522)
    material("ochre", "dbad43", .3, .47)
    material("ceramic", "c7cece", .26, .38)
    material("rubber", "1f2226", .021, .647)
    material("contact", "292b2f", .03, .61)
    material("piston", "cad2d2", .94, .165)
    material("alloy", "929b9f", .76, .36)
    material("fastener", "a0a4a5", .72, .34)
    material("steel", "676e77", .82, .314)
    material("gunmetal", "343942", .73, .35)
    material("tungsten", "45474d", .78, .411)
    material("brushed", "8f897f", .85, .338)
    material("oxide", "56535a", .78, .365)
    material("heat", "817771", .8, .374)
    material("inside", "464349", .43, .596)
    material("burnt", "685f59", .59, .55)
    material("guide", "cdc9a8", .32, .34, glow=.17)
    material("beam", "eaf6fb", .41, .19, glow=.5)
    material("ruby", "ed3740", .28, .156, glow=2.35)
    material("jade", "27ca83", .32, .189, glow=2.34)
    material("scarlet", "9d392c", .26, .508)
    material("screen", "20313b", .46, .153)


def forebody(root):
    cone = batch(root, "radome")
    hull = batch(root, "forebody")
    for sign in (-1,1):
        for k, cols in enumerate((64,63,18,24)):
            nodes = nose_stations()
            for start, end, target in ((0.,1.84,cone),(1.84,6.16,hull)):
                for a,b in zip((start,4.823) if k==3 and start else (start,),
                               (4.823,end) if k==3 and start else (end,)):
                    gap = a==4.823
                    rings = []
                    for t in [a]+[p for p in nodes if a<p<b]+[b]:
                        row = []
                        for u in line(0.,1.,cols):
                            y = nose_station(t,k,u,start)
                            g = fore_sections(y)
                            if k==0:
                                x = lerp(deck_cut(y),g[0],u)
                                z = crown(g[0],g[1],g[2],x)
                            else:
                                f = u*(1-.314/g[-1]) if gap else u
                                x,z = fore_lower(g,k,f,y)
                            row.append((sign*x,y,z))
                        rings.append(row)
                    finish = "radome" if start==0 else "dorsal" if k==0 else "belly"
                    grid(target, finish, rings, reverse=sign<0)
                    if start==0:
                        delta = [(x*.997,y+.011,z+(2.151-z)*.002)for x,y,z in rings[-1]]
                        grid(target, "shadow", [rings[-1],delta],reverse=sign<0)
                    if k==0 and start==0:
                        tip = rings[0]
                        plate(target,"radome",[tip[0],tip[-1],(0.,0.,2.058)],sign<0)
    flush(cone)
    paint_finish(hull)


def centrebody(root):
    skin = batch(root,"fuselage")
    for sign in (-1,1):
        for k, cols in enumerate((79,67,5,28,24,33,28)):
            nodes = intervals((6.16,6.403,7.15,9.6,12.438,12.701,13.28,14.,16.45,18.9),.044)
            spans = [(6.16,18.9)]
            if k == 6:
                spans = [(6.16,7.15),(7.15,18.9)]
            if k == 3:
                spans = [(6.16,12.438),(12.438,14.),(14.,18.9)]
            if k == 4:
                spans = [(6.16,12.438),(14.,18.9)]
            for a,b in spans:
                rows = []
                for s in [p for p in nodes if a<=p<=b]:
                    g = mid_sections(s)
                    u1 = 1-.314/g[-1] if k==6 and b==7.15 else 1.
                    if k==3 and a==12.438:
                        u1=.224
                    row = []
                    us=line(0.,u1,cols)
                    if k==3:
                        us=line(0.,.224,9)
                        if u1>.224:
                            us.extend(line(.224,1.,25)[1:])
                    if k==1 and s>11.106:
                        # Concentrate rings along the saddle where the loft
                        # and the separate wing skin meet tangentially.
                        lo=0.
                        hi=1.
                        for j in range(12):
                            u=(lo+hi)*.5
                            if mid_point(s,g,k,u)[0]<2.313:
                                lo=u
                            else:
                                hi=u
                        curve=min(.046,(1.-u)*.55)
                        us=line(0.,u-curve,48)[:-1]+line(u-curve,u+curve,10)[:-1]+line(u+curve,1.,9)
                    for u in us:
                        if b==12.438 and s>9.6 and (k==4 or u>.224):
                            y=s+(well_start(k,u)-12.438)*ease(9.6,12.438,s)
                            x,t,z=mid_point(y,mid_sections(y),k,u)
                        else:
                            x,t,z=mid_point(s,g,k,u)
                        row.append((sign*x,t,z))
                    rows.append(row)
                finish="dorsal" if k<=2 else "belly"
                if a==6.16 and 1<=k<=4:
                    limit=math.ceil((6.403-6.16)/.044)
                    finish=["lip" if j<limit else finish for j in range(len(rows)-1)
                            for i in range(len(rows[0])-1)]
                grid(skin,finish,rows,reverse=sign<0)
    paint_finish(skin)


def liner_end(s, edge, first, sign):
    # Two open arcs run between the same upper and lower corners. Connect
    # them in sample order, retaining every point of the planar dark end.
    # This avoids ears entirely within one of the straight rim segments.
    n = len(edge)
    i, j = 0, n - 1
    faces = []
    while j - i > 1:
        advance = (i + 1) * (n - first) < (n - j + 1) * first
        k = i + 1 if advance else j - 1
        faces.append((i, k, j))
        if advance:
            i = k
        else:
            j = k
    mesh(s, "dark", edge, faces, False, sign > 0)


def liner_seal(s, rim, first):
    # Follow the collar with a closed moving frame. Distribute the small
    # remaining twist around the loop instead of folding the last quad.
    path = [vec(p) for p in rim]
    steps = [b - a for a, b in zip(path, path[1:] + path[:1])]
    axes = [(steps[j-1].normalized() + v.normalized()).normalized()
            for j, v in enumerate(steps)]
    u = basis(axes[0], Y)[0]
    start = u.copy()
    axes.append(axes[0])
    lengths = [0.]
    frames = [u]
    for j, delta in enumerate(steps):
        u = axes[j].rotation_difference(axes[j+1]) @ u
        frames.append(u)
        lengths.append(lengths[-1] + delta.length)
    angle = math.atan2(axes[0].dot(u.cross(start)), u.dot(start))
    rows = []
    for j, p in enumerate(path):
        turn = angle * lengths[j] / lengths[-1]
        x = mathutils.Quaternion(axes[j], turn) @ frames[j]
        y = axes[j].cross(x)
        gap = min((p - path[0]).length, (p - path[first]).length)
        radius = lerp(.0021, .007, ease(.003, .035, gap))
        rows.append([p + (math.cos(a)*x + math.sin(a)*y)*radius
                     for a in line(0., TAU, 8)[:-1]])
    grid(s, "groove", rows + [rows[0]], True)


def shoulders(root):
    inside = batch(root,"inlet_liner")
    for sign in (-1,1):
        casing = batch(root,"intake")
        border = []
        # Wrap the leading edge over a deep, dark sculpted return. One side
        # of the opening continues directly into the raised fuselage cheek.
        for k,count in ((1,67),(2,5),(3,34),(4,24)):
            levels=line(0.,1.,count) if k!=3 else line(0.,.224,9)[:-1]+line(.224,1.,25)
            for u in levels[:-1]:
                border.append(mid_surface(6.16,k,u))
        first = len(border)
        for u in line(1.,0.,63)[:-1]:
            x,z=fore_lower(fore_sections(6.16),1,u)
            border.append((x,6.16,z))
        rings = []
        for d, shrink in ((0.,0.),(-.005,.024),(.009,.054),(.039,.076),(.118,.092),(.238,.107),
                          (.438,.125),(.745,.161),(.98,.248),(1.29,.38),(1.61,.549),(1.95,.768)):
            row = []
            for i,(x,s,z) in enumerate(border):
                # Ease the cheek into the same corner tangent as the lip.
                # Farther inside, finish the swept opening on a single plane.
                t = (i-first)/(len(border)-first)
                end = ease(.438,1.95,d)
                scale = 1. - .65*ease(0.,.33,t)*ease(1.,.67,t)*(1.-end)
                mix = ease(0.,.725,d)
                yr = s+d+.056*mix*(1.751-x)
                if d<0.:
                    # The rolled lip returns directly aft where its edges
                    # meet the shallow cheek. Keep the rim itself fixed.
                    yr += .006*max(ease(first-9,first,i),ease(9.,0.,i))
                stop = border[first][1]+d+.056*(1.751-border[first][0])
                yr = lerp(yr,stop,end)
                xr = lerp(x,1.147,shrink*scale)-.089*mix
                zr = lerp(z,2.043,shrink*scale)-.071*mix
                row.append((sign*xr,yr,zr))
            rings.append(row)
        # The outer boundary enters the duct facing inward.
        for j,(a,b) in enumerate(zip(rings,rings[1:])):
            outer = "lip" if j<3 else "grey" if j<5 else "throat" if j<7 else "dark"
            inner = "satin" if j<5 else "grey" if j<6 else "throat" if j<7 else "dark"
            keys = [outer]*first + [inner]*(len(a)-first)
            grid(casing if j<4 else inside,keys,[a,b],True,False,sign>0)
        liner_end(inside, rings[-1], first, sign)
        # Fine secondary seal around the throat.
        liner_seal(inside, rings[6], first)
        # The pale inlet blister has a pointed, swept leading seam.
        cover = []
        for f in line(0.,1.,34):
            row = []
            for u in line(.003,.995,64):
                s = lerp(shoulder_start(u),6.16,f)
                row.append(fore_cheek(s,u,sign,.00165))
            cover.append(row)
        grid(casing,"satin",cover,reverse=sign<0)
        # Lower inspection seams are slender, flush to the sloped side.
        for s in (6.335,6.374):
            track = [mid_surface(s,3,u,sign,.001) for u in line(0.,1.,28)]
            conduit(casing,"shadow",track,.0035,8)
        flush(casing)
    flush(inside)


def airframe(root):
    colours(root)
    forebody(root)
    centrebody(root)
    shoulders(root)


# Assembly: cockpit_and_fittings
def canopy_stiffener(trim,sign):
    # Folded channels and the bright small catches on the inside of the hood.
    for c in (3.346,3.821,4.336,4.95,5.379):
        w,z=hood_edge(c)
        x,y,h=hood_point(c,sign)
        base=vec((sign*(w-.083),c,z+.022))
        outward=vec((-.79*sign,0.,-.614))
        block(trim,"gunmetal",base,(.048,.109,.035),.006,(.61*sign,0.,.792))
        for off in (-.037,.037):
            a=base+vec((0.,off,0.))
            bright_bolt(trim,a+outward*.019,outward,.008,"gold","seal")
        root=base+vec((-.013*sign,0.,-.008))
        rod(trim,"alloy",root-vec((0.,.032,0.)),root+vec((0.,.032,0.)),.009,16)
    for c in (3.718,4.896):
        x,y,z=hood_point(c,sign)
        p=vec((x,y,z))-.019*vec((sign,0.,1.))
        trail=[p+vec((sign*i,j,k))for i,j,k in (
               (-.012,-.097,-.021),(-.066,-.097,-.019),(-.085,-.073,-.016),
               (-.085,.073,-.016),(-.066,.097,-.019),(-.012,.097,-.021))]
        conduit(trim,"seal",trail,.009,12)
    y=2.846
    edge,z=hood_edge(y)
    a=vec((sign*(edge-.057),y,z-.015))
    # Neck down the elbow and collars under the shallow front fairing.
    # Keep both outer ends and the line of the attachment unchanged.
    b=a+vec((-.071*sign,-.09,.016))
    c=a+vec((-.231*sign,-.102,.018))
    conduit(trim,"ceramic",[a,b,c],[.021,.0135,.021],16)
    rod(trim,"ceramic",a,a+vec((0.,.047,-.021)),.024,20,.003)
    for t in (.056,.235,.882):
        pt=b.lerp(c,t)
        radius=lerp(.016,.024,t)
        rod(trim,"alloy",pt-vec(X)*.003,pt+vec(X)*.003,radius,16)


def hood_lands(rail, rows, sign):
    # At each narrow tip fix the diagonals of the seven tapering quads,
    # so the underside cannot fold through the skin on triangulation.
    faces=[]
    mats=[]
    panels=("pewter","pewter","service","seal","gunmetal","seal","seal")
    n=len(panels)
    last=len(rows)-2
    for j in range(last+1):
        for i,mat in enumerate(panels):
            a=n*j+i
            b=n*j+(i+1)%n
            quad=(a,b,b+n,a+n)
            if j in (0,last):
                if (i in (0,n-1)) != (j==last):
                    quad=quad[1:]+quad[:1]
                faces.extend((quad[:3],(quad[0],quad[2],quad[3])))
                mats.extend((mat,mat))
            else:
                faces.append(quad)
                mats.append(mat)
    smooth=[True]*len(faces)
    faces.extend((tuple(reversed(range(n))),tuple(range(n*(last+1),n*(last+2)))))
    mesh(rail,mats+[panels[0],panels[-1]],[p for row in rows for p in row],
         faces,smooth+[False,False],sign<0)


def hood(root):
    pivot=joint(root,"canopy_hinge",(0.,5.96,3.201),"canopy",X,-27.)
    glass=batch(pivot,"transparency")
    rail=batch(pivot,"canopy_frame")
    trim=rail
    glass_rows=[]
    # One-piece transparent hood and the narrow arch underneath the glazing.
    ts=line(-1.,1.,96)
    ss=intervals((2.808,3.028,3.33,3.69,4.266,4.95,5.389),.021)
    for s in ss:
        glass_rows.append([hood_point(s,t) for t in ts])
    grid(glass,"canopy",glass_rows)
    flush(glass)
    returns=[]
    for a,b in ((2.619,2.808),(5.389,5.938)):
        rows=[]
        inner=[]
        for s in line(a,b,28):
            row=[hood_point(s,t) for t in ts]
            rows.append(row)
            inner.append([(x*.987,y,z-.019)for x,y,z in row])
        # Return the two tray skins at both longitudinal edges. Share
        # the skin vertices to keep the edge closed even at the taper.
        n=len(ts)
        d=n*len(rows)
        for k in (0,n-1):
            for j in range(len(rows)-1):
                i=len(rail["pts"])+j*n+k
                face=(i,i+n,i+n+d,i+d)
                returns.append(tuple(reversed(face)) if k else face)
        grid(rail,"pewter",rows)
        grid(rail,"seal",inner,reverse=True)
        grid(rail,"gunmetal",[rows[-1],inner[-1]])
        grid(rail,"gunmetal",[inner[0],rows[0]])
    for ring in (glass_rows[0],glass_rows[-1]):
        conduit(trim,"seal",ring,.008,10)
    for sign in (-1,1):
        rows=[]
        nodes=intervals((2.619,2.675,2.808,3.028,3.17,3.33,3.386,4.382,
                         5.389,5.604,5.679,5.841,5.915,5.938),.021)
        seal=[]
        for s in nodes:
            edge,z=hood_edge(s)
            x,y,h=hood_point(s,1.)
            d=min(1.,edge/.2)
            path=bez((x,h),(x+(edge-x)*.238,h-.009*d),
                     (edge-(edge-x)*.247,z+.006+(h-z)*.268),(edge-d*.002,z+.005),.43)
            # On the end tapers the outside skin is only 12 mm high.
            # Limit the two inner lands to the space below that skin.
            rim,lip=edge-d*.002,edge-d*.009
            def land(xp,zp,f):
                xp=max(xp,lerp(lip,x,f))
                a,b=path
                if xp<a:
                    top=lerp(h,b,(xp-x)/(a-x))
                else:
                    top=lerp(b,z+.005,(xp-a)/(rim-a))
                lower=lerp(z+.0014+.0025*f,zp,ease(.016,.045,edge))
                return (sign*xp,s,min(lower,top-.0037))
            rows.append([(sign*x,s,h),(sign*path[0],s,path[1]),(sign*rim,s,z+.005),
                         (sign*lip,s,z+.002),land(edge-d*.041,z+.007,.39),
                         land(edge-d*.062,z+.013,.68),(sign*(x-.009*d),s,h-.017)])
            seal.append(lerp(.132,1.,ease(.012,.064,h-z))*lerp(.228,1.,ease(0.,.09,edge)))
        hood_lands(rail,rows,sign)
        conduit(trim,"seal",[hood_point(s,sign)for s in ss],.0067,10)
        conduit(trim,"groove",[row[4]for row in rows],[r*.0073 for r in seal],8)
        conduit(trim,"harness",[row[5]for row in rows[3:-5]],[r*.0048 for r in seal[3:-5]],8)
        for s in line(3.026,5.617,24):
            edge,z=hood_edge(s)
            x,y,h=hood_point(s,1.)
            q=bez((x,h),(x+(edge-x)*.238,h-.009),
                  (edge-(edge-x)*.247,z+.006+(h-z)*.268),(edge-.002,z+.005),.43)
            a,b=lerp(q[0],edge-.002,.48),lerp(q[1],z+.005,.48)
            bright_bolt(trim,(sign*(a+.001),s,b),(.8*sign,0.,.6),.0047,"alloy","shadow")
        canopy_stiffener(trim,sign)
        rod(rail,"gunmetal",(sign*.061,5.826,3.176),(sign*.141,5.968,3.192),.021,16)
        rod(rail,"steel",(sign*.087,5.965,3.197),(sign*.178,5.965,3.197),.026,18,.004)
    # The full arch is exposed from below when the hood is raised.
    # Seat a 1.5 mm strap under the glazing, clear of the tube and side seals.
    start=len(rail["pts"])
    n=len(ts)
    shifts=(-.033,-.0235,.0235,.033)
    d=n*len(shifts)
    stripes=[key for key in ("gunmetal","seal","gunmetal") for _ in ts[:-1]]
    # The slight bevel on the feet follows the curved rubber rail.
    for offset,end,inside in ((-.001,.99317,False),(-.0025,.99334,True)):
        arch=line(-end,end,n-1)
        bands=[[hood_point(3.73+.284*t*t+u,t,offset) for t in arch] for u in shifts]
        grid(rail,stripes,bands,reverse=inside)
    # Fold the metal around both long edges and close the feet at the rails.
    for edge in (range(n),range(n-1,d,n),range(d-1,d-n-1,-1),range(d-n,-1,-n)):
        for i,j in zip(edge,edge[1:]):
            a,b=start+i,start+j
            returns.append((a,a+d,b+d,b))
    conduit(trim,"seal",[hood_point(3.73+.284*t*t,t,-.028) for t in ts],.023,14)
    for sign in (-1,1):
        # Paired serpentine filaments in the overhead transparency.
        lead=[]
        for s in line(3.793,5.381,152):
            f=.089+.041*math.tanh(3.18*math.cos(16.6*s))
            lead.append(hood_point(s,f*sign,-.0045))
        conduit(trim,"harness",lead,.0027,7)
        lead=[hood_point(5.294+.064*math.cos(4.43*u),u*sign,-.0053) for u in line(.071,.93,33)]
        conduit(trim,"gunmetal",lead,.0033,8)
    rail["faces"].extend(returns)
    rail["indices"].extend([rail["slots"]["gunmetal"]]*len(returns))
    rail["smooth"].extend([False]*len(returns))
    flush(rail)


def sill_return(cockpit, foot, sign):
    # The cut in the dorsal skin and the cockpit sill have different
    # station spacing. Join their actual edge samples, including the
    # two small triangular openings where the cut meets the centreline.
    deck=[]
    for t in nose_stations():
        y=nose_station(t,0,0.,1.84)
        w,z=hood_edge(y)
        if y<2.618:
            deck=[(0.,y,z)]
        else:
            deck.append((sign*w,y,z))
            if y>=5.94:
                break
    # Seat the reveal on the inner lip of the sill. Its outer rim is
    # allowed to sit underneath the skin and would expose a reversed
    # sliver on the steepest part of the crown.
    lower=[row[1] for row in foot]
    # Leave room for the hinge arm beneath its fixed side cover.
    def hinge_gap(edge):
        def sample(y):
            for a,b in zip(edge,edge[1:]):
                if a[1]<=y<=b[1]:
                    t=(y-a[1])/(b[1]-a[1])
                    return tuple(lerp(p,q,t) for p,q in zip(a,b))
        return ([p for p in edge if p[1]<5.912]+[sample(5.912)],
                [sample(5.925)]+[p for p in edge if p[1]>5.925])

    for top,base in zip(hinge_gap(deck),hinge_gap(lower)):
        n=len(top)
        i,j=0,0
        faces=[]
        while i<n-1 or j<len(base)-1:
            if j==len(base)-1 or (i<n-2 and
               (vec(top[i+1])-vec(base[j])).length < (vec(top[i])-vec(base[j+1])).length):
                faces.append((i,i+1,n+j))
                i+=1
            else:
                faces.append((i,n+j+1,n+j))
                j+=1
        mesh(cockpit,"gunmetal",top+base,faces,False,sign<0)
    if sign>0:
        for k in (0,-1):
            x,y,z=lower[k]
            plate(cockpit,"seal",[deck[k],(x,y,z),(-x,y,z)],k<0)
            w=deck_cut(y)
            plate(cockpit,"seal",[(-x,y,z),(x,y,z),(w,y,2.05),(-w,y,2.05)],k<0)


def tub(root):
    cockpit = batch(root,"cockpit")
    straps = batch(root,"canopy_rail")
    nodes=intervals((2.618,2.675,2.808,3.028,3.17,3.31,3.4,4.836,
                     5.38,5.604,5.679,5.841,5.915,5.939),.027)
    for sign in (-1,1):
        inner=[]
        foot=[]
        for s in nodes:
            w,t=hood_edge(s)
            d=min(w/.16,1.)
            inner.append([(sign*(w-d*.091),s,t-.041),(sign*(w-d*.09),s,t-.159),
                          (sign*(w*.815),s,2.053),(0.,s,2.05)])
            bevel=lerp(.008,.004,ease(.007,.029,w))
            foot.append([(sign*(w+.003*d),s,t-bevel),(sign*(w-.02*d),s,t-.008),
                         (sign*(w-.058*d),s,t-.012),(sign*(w-.089*d),s,t-.013),
                         (sign*(w-.091*d),s,t-.041)])
        grid(cockpit,"throat",inner,reverse=sign>0)
        grid(cockpit,"gunmetal",foot,reverse=sign>0)
        sill_return(cockpit,foot,sign)
        conduit(straps,"seal",[row[1]for row in foot],.009,11)
        conduit(straps,"brushed",[row[3]for row in foot],.0037,9)
        for s in line(3.142,5.595,30):
            w,z=hood_edge(s)
            bright_bolt(straps,(sign*(w-.063),s,z-.012),Z,.0065,"harness","grey")
        for s in (3.473,3.945,4.226,4.712,5.306):
            w,z=hood_edge(s)
            block(straps,"seal",(sign*(w-.055),s,z-.011),(.041,.083,.01),.004)
            block(straps,"steel",(sign*(w-.053),s,z-.009),(.018,.054,.009),.002)
        rod(straps,"gunmetal",(.067*sign,5.96,3.201),(.211*sign,5.96,3.201),.028,32,.006)
        rod(straps,"piston",(.107*sign,5.96,3.201),(.103*sign,5.96,3.201),.031,26,.002)
        block(straps,"pewter",(sign*.155,5.988,3.167),(.171,.139,.132),.037)
    # Forward glare shield, sloping cheeks and flat light combiner shelf.
    rows=[]
    for y,r,h in ((2.945,.18,2.872),(3.029,.247,2.896),(3.141,.289,2.944),
                  (3.463,.342,3.013),(3.626,.355,3.035),(3.749,.346,2.96),(3.788,.336,2.92)):
        rows.append([(r*t,y,h-.112*ease(.43,1.,abs(t))-.021*abs(t)) for t in line(-1.,1.,36)])
    grid(cockpit,"seal",rows)
    for side,j in ((1,-1),(-1,0)):
        cheek=[]
        for row in rows:
            x,s,z=row[j]
            cheek.append([(x,s,z),(x*.931,s,2.227)])
        grid(cockpit,"throat",cheek,reverse=side<0)
        for s,t in ((3.341,2.924),(3.613,2.977)):
            bright_bolt(cockpit,(side*.222,s,t),(.456*side,-.163,.972),.0075,"alloy","seal")
    conduit(cockpit,"groove",rows[-1],.017,10)
    grid(cockpit,"groove",[rows[-1],[(x*.931,y,2.227)for x,y,z in rows[-1]]])
    grid(cockpit,"seal",[[ (x*.931,y,2.227)for x,y,z in rows[0]],rows[0]])
    grid(cockpit,"throat",[[(x*.931,y,2.227)for x,y,z in row]for row in rows],reverse=True)
    # The narrow black ramp disappearing beneath the forward canopy lip.
    bridge=[]
    for y in line(2.693,3.057,22):
        w,z=hood_edge(y)
        h=2.862+.014*math.cos(5.2*(y-2.693))
        bridge.append([(min(.212,w*.47)*t,y,h-.044*t*t)for t in line(-1.,1.,25)])
    grid(cockpit,"throat",bridge)
    # Turn the forward edge down behind the narrow gap under the seal.
    grid(cockpit,"throat",[[(x,y,z-.032) for x,y,z in bridge[0]],bridge[0]])
    tilt=(0.,-.178,.984)
    block(cockpit,"gunmetal",(0.,3.366,2.993),(.282,.472,.056),.011,tilt)
    rod(cockpit,"groove",(0.,3.318,3.004),(0.,3.318,3.021),.081,36,.005)
    bead(cockpit,"mirror",(0.,3.318,3.016),(.075,.075,.013),36,8)
    for sign in (-1,1):
        q=(sign*.112,3.479,3.041)
        block(cockpit,"seal",q,(.036,.124,.041),.007,tilt)
        path=[(sign*.116,3.407,3.021),(sign*.128,3.523,3.074),(sign*.117,3.598,3.205)]
        conduit(cockpit,"seal",path,.013,13)
    # The green tint remains visible inside the smoked transparency.
    ring=[]
    for t in line(0.,TAU,80)[:-1]:
        a,b=math.cos(t),math.sin(t)
        x=.134*math.copysign(abs(a)**.762,a)
        dz=math.copysign(abs(b)**.784,b)
        ring.append((x,3.544+.079*dz,3.171+.118*dz))
    plate(cockpit,"hud",ring)
    conduit(cockpit,"seal",ring,.0095,12,False,True)
    conduit(cockpit,"groove",ring[:40],.0114,9)
    for i in (-1,1):
        ring=[(.014*i+.116*i*u,3.605-.047*u,3.261-.073*u*u)for u in line(0.,1.,19)]
        conduit(cockpit,"gunmetal",ring,.005,9)
    # Low comb-shaped fairing behind the headrest.
    for sign in (-1,1):
        line1 = []
        for s in line(5.147,5.75,34):
            w,z = hood_edge(s)
            line1.append([(sign*w*.795,s,z-.062),(sign*w*.579,s,z+.038),
                          (sign*w*.169,s,z+.071),(0.,s,z+.093)])
        grid(cockpit,"groove",line1,reverse=sign>0)
        a=line1[0]
        grid(cockpit,"seal",[a,[(p[0],p[1],2.185)for p in a]],reverse=sign<0)
        aft=line1[-1]
        grid(cockpit,"seal",[aft,[(p[0],p[1],2.185)for p in aft]],reverse=sign>0)
        # Close the thin side visible through the gap beside the sill.
        # Meet both end panels at their existing base height.
        side=[row[0] for row in line1]
        grid(cockpit,"seal",[side,[(x,y,2.185)for x,y,z in side]],reverse=sign>0)
        conduit(cockpit,"throat",[p[1] for p in line1],.013,10)
        for i in range(9):
            s = 5.276+i*.038
            w,z = hood_edge(s)
            rod(cockpit,"seal",(sign*.08,s,z+.08),(sign*w*.522,s,z+.044),.008,10)
        # Looms and clips on the raised cover behind the pilot's shoulders.
        for j in range(3):
            f=sign*(.203+.042*j)
            pts=curved(((.168*sign,5.045,2.823+j*.027),(f,5.066,3.11+j*.022),
                        (1.2*f,5.38,3.064+j*.01),(1.03*f,5.604,3.015)),22)
            conduit(straps,"seal" if j==1 else "gunmetal",pts,.0145-.002*j,10)
            for i in (4,14):
                rod(straps,"steel",pts[i],pts[i+1],.017-.002*j,14,.002)
        block(straps,"groove",(sign*.259,5.527,3.023),(.139,.058,.072),.013)
    flush(cockpit)
    flush(straps)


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


def flightdeck(root):
    seat = batch(root,"seat")
    harness = batch(root,"lap_belts")
    # The quilted cushion is built from narrow, overlapping pads with a
    # continuous welt. The seat back and side plates incline independently.
    block(seat,"gunmetal",(0.,4.573,2.198),(.464,.579,.161),.027)
    block(seat,"cloth",(0.,4.519,2.278),(.439,.542,.093),.041)
    block(seat,"seal",(0.,4.844,2.735),(.462,.183,.998),.038,(0,.239,.971))
    for i in range(7):
        y = 4.304+.071*i
        block(seat,"seat",(0.,y,2.322),(.389,.078,.048),.022)
    for i in range(8):
        z = 2.368+.082*i
        y = 4.633+(z-2.368)*.233
        block(seat,"seat",(0.,y,z),(.372,.118,.091),.036,(0,.239,.971))
    # Flared head box and recessed upholstery.
    blocks=[]
    for z,y,w,r,d in ((3.008,4.849,.169,.021,.131),(3.066,4.864,.198,.025,.149),
                       (3.236,4.906,.186,.029,.142),(3.303,4.93,.163,.029,.119),
                       (3.331,4.937,.108,.027,.094)):
        row = []
        for j,(a,b) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for t in line(j*PI/2,(j+1)*PI/2,6):
                row.append((a*(w-r)+r*math.cos(t),y+b*(d-r)+r*math.sin(t),z))
        blocks.append(row)
    grid(seat,"groove",blocks,True,True)
    block(seat,"cloth",(0.,4.766,3.178),(.266,.106,.258),.049,(0,.238,.972),steps=5)
    block(seat,"seat",(0.,4.723,3.17),(.228,.05,.209),.024,(0,.238,.972))
    for side in (-1,1):
        # Reinforcement castings, headrest fittings, webbing and buckles.
        p = [(side*.229,y,z) for y,z in ((4.456,2.19),(4.746,2.19),(5.031,3.131),
              (4.921,3.171),(4.775,3.016),(4.602,2.573),(4.443,2.431))]
        panel(seat,"gunmetal",p,(side,0,0),.027,.008)
        rod(seat,"steel",(side*.178,4.821,2.245),(side*.178,5.077,3.197),.032,18,.004)
        rod(seat,"piston",(side*.178,5.029,3.026),(side*.178,5.086,3.227),.019,16,.003)
        for j in range(4):
            z=2.478+.173*j
            bright_bolt(seat,(side*.229,4.667+(z-2.478)*.344,z),(side,0,0),.017)
        block(seat,"alloy",(side*.179,4.876,3.164),(.034,.114,.104),.012,(0.,.247,.969))
        for z in (3.136,3.185):
            bright_bolt(seat,(side*.198,4.876,z),(side,0,0),.012,"fastener","seal")
        block(seat,"scarlet",(side*.164,4.804,3.21),(.024,.029,.079),.009)
        for z in (3.124,3.147,3.17):
            block(seat,"guide",(side*.16,4.772,z),(.039,.009,.007),.003)
        padded_harness(harness,side,((.095,4.795,3.053),(.15,4.624,2.997),
                        (.176,4.588,2.589),(.071,4.506,2.421)),.069)
        padded_harness(harness,side,((.194,4.587,2.395),(.07,4.451,2.388),
                        (.102,4.457,2.409),(.036,4.5,2.428)),.078,True)
        for z,y,x in ((2.925,4.655,.131),(2.755,4.602,.135)):
            block(harness,"alloy",(side*x,y,z),(.085,.027,.05),.007,(0,.239,.971))
            block(harness,"seal",(side*x,y-.014,z),(.065,.013,.029),.005,(0,.239,.971))
            block(harness,"belt",(side*x,y-.023,z),(.056,.015,.018),.006,(0,.239,.971))
    rod(harness,"alloy",(0.,4.466,2.43),(0.,4.516,2.43),.047,32,.005)
    rod(harness,"scarlet",(0.,4.453,2.43),(0.,4.48,2.43),.031,28,.005)
    for j in range(20):
        a,b = PI*j/20,PI*(j+1)/20
        conduit(seat,"ochre" if j%2==0 else "seal",
                [(.086*math.cos(v),4.259,2.284+.081*math.sin(v)) for v in line(a,b,4)],.012,10,False)
    for group in (seat,harness):
        group["pts"]=[(x,y,z+.039*ease(2.212,3.016,z))for x,y,z in group["pts"]]
        flush(group)


def instruments(root):
    panelset = batch(root,"display_panel")
    consoles = batch(root,"console")
    # A blank, non-operational display. The faceplate sits on the pilot side.
    slope=vec((0.,.106,.994)).normalized()
    normal=vec((0.,.994,-.106)).normalized()
    center=vec((0.,3.752,2.723))
    block(panelset,"seal",center,(.651,.089,.294),.031,slope)
    block(panelset,"gunmetal",center+normal*.047,(.533,.03,.242),.014,slope)
    block(panelset,"screen",center+normal*.062,(.489,.012,.203),.005,slope)
    for j in range(8):
        for sign in (-1,1):
            dx=(j-3.5)*.055
            a=center+normal*.069+slope*(.116*sign)+vec((dx,0,0))
            block(panelset,"harness",a,(.027,.018,.011),.003,slope)
            for dy in (-.002,.002):
                block(panelset,"alloy",a+normal*.009+slope*dy,(.017,.004,.0018),.00065,slope)
    for sign in (-1,1):
        x=.288*sign
        for j in range(4):
            p=center+normal*.049+slope*(.089-j*.061)+vec((x,0,0))
            rod(panelset,"alloy",p,p+normal*.008,.019,16,.002)
            rod(panelset,"seal",p+normal*.007,p+normal*.023,.015,16,.002)
            rod(panelset,"harness",p+normal*.023,p+normal*.0238,.006,12)
        block(panelset,"seal",(sign*.088,3.679,2.144),(.138,.114,.149),.011,up=(0.,.399,.917))
        for z in line(2.11,2.19,4):
            rod(panelset,"steel",(sign*.035,3.74,z),(sign*.141,3.74,z),.005,10)
        x=.322*sign
        block(consoles,"groove",(x,4.416,2.37),(.167,1.067,.346),.018)
        for j in range(3):
            y=4.009+j*.346
            block(consoles,"gunmetal",(x,y,2.552),(.132,.309,.029),.009)
            for yy in (y-.125,y+.125):
                for i in (-1,1):
                    bright_bolt(consoles,(x+i*.049,yy,2.569),Z,.0055)
            if j==1:
                continue
            for k in range(4):
                y1=y-.083+.055*k
                rod(consoles,"harness",(x-.025,y1,2.563),(x-.025,y1,2.594),.011,12,.002)
                rod(consoles,"steel",(x+.029,y1,2.563),(x+.029,y1,2.578),.009,12,.003)
                rod(consoles,"guide" if k==2 else "fastener",
                    (x+.029,y1,2.576),(x+.029,y1+.014,2.597),.004,8)
                block(consoles,"outline",(x+.002,y1-.016,2.567),(.015,.006,.002),.0006)
        if sign<0:
            ball = (.323*sign,4.337,2.72)
            for j in range(6):
                z=2.568+.012*j
                rod(consoles,"seal",(x,4.339,z),(x,4.339,z+.011),.045-.004*j,18,.004)
            rod(consoles,"throat",(x,4.34,2.594),ball,.022,22,.004)
            bead(consoles,"groove",ball,(.04,.053,.073),24,15)
            block(consoles,"seal",(x,4.326,2.77),(.072,.064,.056),.019)
            rod(consoles,"scarlet",(x,4.36,2.78),(x,4.369,2.78),.009,14,.001)
        else:
            for v in (-.027,.027):
                block(consoles,"groove",(x+v,4.33,2.581),(.044,.195,.055),.022)
                rod(consoles,"alloy",(x+v,4.356,2.593),(x+v,4.327,2.685),.009,12,.001)
                block(consoles,"seal",(x+v,4.326,2.686),(.05,.084,.071),.018)
    flush(consoles)
    flush(panelset)


def cockpit_and_fittings(root):
    hood(root)
    tub(root)
    flightdeck(root)
    instruments(root)


# Assembly: wings_and_tail
def wing_rib(x, sign, flap, cap):
    leading,trailing,hinge = wing_y(x)
    if flap:
        nodes = [hinge+.013,hinge+.021,hinge+.037]
        nodes.extend(line(hinge+.078,trailing-.214,11))
        nodes.extend(line(trailing-.207,trailing,8))
    else:
        nodes = [leading+(j/13)**2*.314 for j in range(14)]
        nodes.extend(line(leading+.329,hinge-.067,88))
        nodes.extend((hinge-.039,hinge-.025,hinge-.016))
    row = []
    for h in (1,-1):
        for y in nodes if h>0 else reversed(nodes):
            z = wing_at(x,y,h)[2]
            if abs(y-hinge)<.036:
                z -= h*.012*ease(.036,.013,abs(y-hinge))
            if cap:
                mid=wing_at(x,y,0)[2]
                z = lerp(z,mid,cap)
            row.append((sign*x,y,z))
    keys=[]
    for p,q in zip(row,row[1:]+row[:1]):
        y=(p[1]+q[1])/2
        if abs(y-hinge)<.023:
            finish = "shadow"
        elif y<=leading+.317 or y>=trailing-.247 or x>=6.303:
            finish = "lip"
        else:
            finish = "dorsal" if len(keys)<len(nodes) else "belly"
        keys.append(finish)
    return row,keys


def delta(root):
    # The three independent solids meet at recessed hinge faces rather
    # than dark lines painted on a single continuous surface.
    for sign in (-1,1):
        fixed=batch(root,"wing")
        for j,(a,b) in enumerate(((2.161,6.505),(2.596,4.637),(4.664,6.505),(2.152,2.569))):
            kind = ("wing","inboard_flap","outboard_aileron","wing_fillet")[j]
            parent = root
            if j in (1,2):
                p=wing_at(sign*a,wing_y(a)[2],0)
                q=wing_at(sign*b,wing_y(b)[2],0)
                axis=(vec(q)-vec(p))*sign
                travel = -11. if j==1 else 8.*sign
                parent=joint(root,("flap_pivot" if j==1 else "aileron_pivot"),p,
                             "flap" if j==1 else "aileron",axis,travel)
            section = batch(parent,kind) if j in (1,2) else fixed
            extra=(2.259,2.295,2.303,2.313,2.319,2.336,2.377,2.424)if a<2.176 else ()
            nodes=intervals((a,)+extra+(b-.016,b-.004,b),.038)
            if b==6.505:
                nodes=sorted(nodes+[6.303])
            rows=[]
            slots=[]
            for x in nodes:
                taper=.72*ease(6.478,6.505,x)
                row,keys=wing_rib(x,sign,j>0,taper)
                rows.append(row)
                if x!=b:
                    slots.extend(keys)
            grid(section,slots,rows,True,True,sign>0)
            if j:
                paint_finish(section)
            # Rounded hinge sleeves, paired corner fittings and inspection slots.
            if j in (1,2):
                fittings=batch(parent,"flap_hardware")
                for f in (.163,.749):
                    x=lerp(a,b,f)
                    p=wing_at(sign*x,wing_y(x)[2],0)
                    d=axis.normalized()*.078
                    rod(fittings,"steel",vec(p)-d,vec(p)+d,.029,24,.005)
                    for side in (-1,1):
                        c=vec(p)+d*(.72*side)
                        rod(fittings,"shadow",c-d*.129,c+d*.129,.033,18,.004)
                for g in (a+.065,b-.072):
                    h=wing_y(g)[2]
                    wing_strip(fittings,"service",(g,h+.067),(g,h+.507),sign,1,.0034,17)
                    for k in range(5):
                        bright_bolt(fittings,wing_at(sign*g,h+.096+.068*k,1,.0019),Z,
                                    .0069,"grey","shadow")
                flush(fittings)


def wing_skin(root):
    seals=batch(root,"wing_seams")
    markers=batch(root,"wing_lights")
    for sign in (-1,1):
        for h in (-1,1):
            for dx,finish,r in ((.314,"grey",.005),(.421,"shadow",.0058)):
                x1,x2=2.786,5.998
                wing_strip(seals,finish,(x1,wing_y(x1)[0]+dx),(x2,wing_y(x2)[0]+dx),sign,h,r,80)
            for x in (2.787,5.991):
                lo=wing_y(x)[0]
                wing_strip(seals,"grey",(x,lo+.015),(x,lo+.425),sign,h,.006,18)
            for x in (3.336,4.748,5.476):
                y=wing_y(x)[0]+.424
                wing_strip(seals,"outline",(x,y),(x+.141,y+.157),sign,h,.013,8)
            for age in (.124,.406):
                a,b=2.802,6.251
                p=a,wing_y(a)[2]-age
                q=b,wing_y(b)[2]-age
                wing_strip(seals,"service",p,q,sign,h,.0037,51)
            for x in (2.864,4.311,5.621):
                y=wing_y(x)[2]-.071
                wing_strip(seals,"guide",(x,y),(x+.157,y-.033),sign,h,.009,8)
            # A recessed oval position light, lens and guard on both faces.
            p=vec(wing_at(sign*6.105,16.941,h,.002))
            n=vec((.013*sign,.025,h)).normalized()
            rod(markers,"shadow",p-n*.014,p+n*.004,.084,40,.004)
            rod(markers,"seal",p,p+n*.014,.059,36,.003)
            bead(markers,"ruby" if sign==1 else "jade",p+n*.012,(.041,.041,.024),24,12,n)
            for t in (0.,PI*.66,PI*1.33):
                bright_bolt(markers,p+vec((.068*math.sin(t),.068*math.cos(t),h*.007)),
                            n,.0048,"alloy","groove")
        for mark in emblem_strokes():
            path=[(sign*3.916-.256*u,16.973+.256*v) for u,v in mark]
            rows=[[wing_at(p.x,p.y,1,.0027) for p in segment] for segment in strokes(path,.0082,.024)]
            grid(seals,"outline",rows)
        for x in (3.116,5.685):
            y=wing_y(x)[2]-.504
            p=wing_at(sign*x,y,-1)
            spindle(seals,"belly",p,1.009,.122,.79)
            for j in (0,1):
                y1 = y+.188*j
                ring = []
                r=.122*math.cos(PI*.188*j)**.79
                for a in line(.517,2.625,25):
                    ring.append((p[0]+r*math.cos(a),y1,p[2]-.86*r*math.sin(a)))
                conduit(seals,"service",ring,.004,8)
    flush(markers)
    flush(seals)


def foreplanes(root):
    fittings=batch(root,"foreplane_sockets")
    for sign in (-1,1):
        pivot=joint(root,"foreplane_pivot",(1.946*sign,8.261,2.539),"elevator",X,14.078)
        wing=batch(pivot,"foreplane")
        rows=[]
        slots=[]
        nodes=intervals((0.,.009,.054,.842,.878,.886,.99,.997,1.),.022)
        for f in nodes:
            # Carry each paint boundary along its own station so the
            # narrow leading stripe stays smooth as the chord shortens.
            lower=.089+.125*f*f
            upper=.91-.124*f*f
            ys=[lower*(j/12)**2 for j in range(12)]
            ys+=line(lower,upper,39)+line(upper,1.,12)[1:]
            pts=[canard_at(sign,f,t,1) for t in ys]
            pts.extend(canard_at(sign,f,t,-1) for t in reversed(ys))
            row_keys=[]
            for h in (1,-1):
                for t in ys if h==1 else reversed(ys):
                    edge=t<lower or t>=upper if h==1 else t<=lower or t>upper
                    row_keys.append("lip" if edge or f>=.878 else "dorsal" if h>0 else "belly")
            if f<1:
                slots.extend(row_keys)
            rows.append(pts)
        grid(wing,slots,rows,True,True,sign>0)
        paint_finish(wing)
        spindle(fittings,"pewter",(1.873*sign,8.262,2.505),.871,.086,.734)
        rod(fittings,"belly",(1.824*sign,8.261,2.539),(1.943*sign,8.261,2.539),.059,46,.013)
        rod(fittings,"steel",(1.9*sign,8.261,2.539),(1.986*sign,8.261,2.539),.039,42,.008)
        for slot in (0.,1.):
            x=1.925+.014*slot
            rod(fittings,"alloy",(x*sign,8.261,2.539),((x+.006)*sign,8.261,2.539),.047,34,.002)
        seals=batch(pivot,"foreplane_seams")
        for t in (.084,.917):
            path=[canard_at(sign,.043,u,1,.002) for u in line(t,.5,17)]
            conduit(seals,"shadow",path,.004,7)
        for h in (-1,1):
            for k in (0,1):
                path=[]
                for f in line(.05,.887,34):
                    y=.079+.118*f*f if k==0 else .921-.131*f*f
                    path.append(canard_at(sign,f,y,h,.002))
                conduit(seals,"grey",path,.0036,7)
            for u in line(.169,.828,11):
                p=canard_at(sign,.044,u,h,.0012)
                bright_bolt(seals,p,(0,.222*h,.975*h),.006,"grey","shadow")
        flush(seals)
    flush(fittings)


def aftbody(root):
    # Two tapered extensions frame the circular exhausts. Their section at
    # the break coincides with the shoulder of the centre-body loft.
    for sign in (-1,1):
        shell=batch(root,"tail_fairing")
        rows=[]
        slots=[]
        ds=intervals((0.,.36,.626,.784,.839,.911,.939,.973,1.),.027)
        for d in ds:
            row=[]
            keys=[]
            for k,n in ((1,49),(2,5),(3,28),(4,24)):
                for u in line(0.,1.,n)[:-1]:
                    row.append(tail_extension(k,u,d,sign))
                    finish = "dorsal" if k<=2 else "belly"
                    if k<3:
                        if d>.796-.061*u:
                            finish="satin"
                        if d>.927-.136*u:
                            finish="lip"
                    keys.append(finish)
            row.append(tail_extension(4,1.,d,sign))
            keys.append("belly")
            rows.append(row)
            if d<1.:
                slots.extend(keys)
        grid(shell,slots,rows,True,False,sign<0)
        plate(shell,"satin",rows[-1],sign<0)
        paint_finish(shell)
        fins=batch(root,"ventral_fin")
        # Shallow swept ventral strakes; a separate rain-grey tip on each.
        vrows=[]
        colors=[]
        vs=line(0.,1.,38)
        for v in vs:
            a=17.846+.809*v
            b=19.933-.211*v
            x=2.011+.387*v
            z=2.214-.978*v
            line1=[]
            for h in (-1,1):
                for u in line(.0,1.,29) if h==-1 else line(1.,0.,29):
                    thick=.006+(.089-.058*v)*2.571*math.sqrt(u)*(1-u)
                    thick*=1-.64*ease(.956,1.,v)
                    line1.append((sign*(x+thick*h),lerp(a,b,u),z+.117*v*u))
                    if v<1.:
                        colors.append("satin" if u<.082 or v>.887 else "belly")
            vrows.append(line1)
        grid(fins,colors,vrows,True,True,sign<0)
        spindle(fins,"belly",(2.021*sign,18.846,2.169),2.362,.118,.88)
        flush(fins)
    spine=batch(root,"tail_spine")
    # Close the short saddle between the circular shrouds. Follow the
    # two adjacent barrel radii right over their inward-facing arcs.
    for sign in (-1,1):
        web=[]
        for t in line(0.,1.,32):
            x,z=barrel_point(157.+46.*t)
            web.append([(sign*x*u,18.9,z+lerp(-.028,.034,t)*(1.-u)**2)
                        for u in line(0.,1.,10)])
        grid(spine,"service",web,reverse=sign<0)
    rows=[]
    for d in line(0.,1.,33):
        r=.149*(1-d**1.769)+.006
        z=2.088+.025*d
        h=.326*(1-d**1.361)+.018
        rows.append([(r*math.sin(a),18.772+1.174*d,z+h*math.cos(a))
                     for a in line(0.,TAU,56)[:-1]])
    grid(spine,"pewter",rows,True,True)
    flush(spine)


def fin_pigment(v,t,h):
    # Boundaries of the darker island are intentionally asymmetric.
    q=t+.014*math.sin(29*v)+.027*math.cos(19*v-4.9*t)
    outside=.3+.068*math.cos(5.24*v)
    island=((q-.475)/outside)**2+((v-.472)/.368)**2
    cloud=ease(1.13,.935,island)
    pale=max(ease(.109-.026*(1.-v),.086-.026*(1.-v),t),ease(.863-.032*v,.89-.032*v,t))
    val=lerp(.174,.089,cloud)
    val=lerp(val,.343,pale)
    # Dark cap over the lighter leading and trailing strips.
    cap=ease(.852,.857,v-.018*t)
    val=lerp(val,.097,cap)
    return (val*.917,val*.981,val*1.069,1.)


def fin_numbers(b,sign):
    # Condensed outline stencils, read left-to-right on either side.
    glyphs={
        "6":(((1.,.83),(1.,.931),(.839,1.),(.16,1.),(0.,.928),(0.,.074),(.16,0.),
              (.839,0.),(1.,.071),(1.,.441),(.834,.514),(0.,.514)),),
        "2":(((0.,.786),(0.,.932),(.16,1.),(.837,1.),(1.,.93),(1.,.645),
              (.035,.254),(.035,0.),(1.,0.)),),
        "1":(((.133,.879),(.503,1.),(.503,0.)),),
        "0":(((.16,0.),(0.,.074),(0.,.931),(.164,1.),(.833,1.),(1.,.928),
              (1.,.073),(.835,0.),(.16,0.)),),
        "3":(((0.,.835),(0.,.93),(.166,1.),(.842,1.),(1.,.935),(1.,.589),
              (.832,.512),(1.,.445),(1.,.074),(.84,0.),(.161,0.),(0.,.07),(0.,.165)),
             ((.281,.512),(.832,.512)))
    }
    for j,digit in enumerate("62103"):
        for curve in glyphs[digit]:
            stroke=[(18.614+sign*((j-2)*.22+(x-.5)*.143),2.927+.316*z) for x,z in curve]
            rows=[[fin_mark(sign,p.x,p.y,.0031) for p in edge] for edge in strokes(stroke,.0202)]
            grid(b,"outline",rows,reverse=sign<0)


def canted_fins(root):
    shoe=batch(root,"fin_saddles")
    for sign in (-1,1):
        # Low saddle with a shadow line between it and the moving fin.
        shoe_rows=[]
        for y in intervals((16.569,17.213,17.793,18.536,19.164,19.771,19.941),.033):
            x=2.096+.249*(y-18.536)
            span,crest=spline(((16.569,.012,2.432),(16.919,.095,2.472),
                               (17.381,.16,2.49),(17.929,.178,2.517),
                               (18.534,.16,2.549),(18.873,.151,2.536),
                               (19.415,.096,2.51),(19.722,.069,2.485),
                               (19.941,.009,2.392)),y)
            base=2.381+.021*ease(18.,16.,y)
            half=(crest-base)*.5
            fords=[]
            for t in line(0.,TAU,36)[:-1]:
                q=math.sin(t)
                b=math.cos(t)
                width=q*(1.-.223*b-.211*b*b)
                z=base+half*(1.+math.copysign(abs(b)**.734,b))
                fords.append((sign*(x+width*span),y,z))
            shoe_rows.append(fords)
        grid(shoe,"pewter",shoe_rows,True,True,sign<0)
        normal=vec((1.253*sign,0,2.127)).normalized()
        p=vec((2.096*sign,18.536,2.563))
        rod(shoe,"groove",p-normal*.124,p+normal*.046,.059,32,.006)
        pivot=joint(root,"tail_pivot",p,"rudder",normal,5.25)
        fin=batch(pivot,"tail_fin")
        rows=[]
        colors=[]
        vs=intervals((0.,.046,.13,.177,.827),.012)
        vs+=line(.827,.88,24)[1:]+intervals((.88,.926,.989,1.),.012)[1:]
        us=[(j/14)**2*.088 for j in range(14)]+line(.088,1.,77)
        for v in vs:
            row=[]
            for h in (1,-1):
                for t in us if h>0 else reversed(us):
                    row.append(fin_at(sign,h,v,t))
                    colors.extend(fin_pigment(v,t,h))
            rows.append(row)
        grid(fin,"dorsal",rows,True,True,sign<0)
        flush(fin,colors)
        stencil=batch(pivot,"serial")
        fin_numbers(stencil,sign)
        for a,b in ((.562,.687),(.693,.82)):
            for u,w,key in ((.293,.062,"shadow"),(.298,.038,"guide")):
                rows=[]
                for v in line(a,b,17):
                    y=fin_edges(v)[0]+u
                    height=2.563+2.127*v
                    shift=.005 if key=="guide" else .003
                    rows.append([fin_mark(sign,y+dy,height,shift) for dy in (-w,w)])
                grid(stencil,key,rows,reverse=sign<0)
        for v in (.057,.861):
            path=[fin_at(sign,1,v+.018*t if v>.8 else v,t,.0023) for t in line(.008,.991,36)]
            conduit(stencil,"service",path,.0038,7)
        flush(stencil)
    flush(shoe)


def throat_skin(a,y,r):
    return .786+r*math.sin(a),y,2.108+r*math.cos(a)


def linked_pair(s):
    obj=flush(s)
    x,y,z=s["at"]
    put(s["parent"],s["name"],obj.data,(-x,y,z))


def exhaust(root):
    center=(.786,18.9,2.108)
    apron=batch(root,"exhaust_shroud",center)
    petals=batch(root,"nozzle",center)
    liner=batch(root,"exhaust_liner",center)
    # Painted ring, narrow gaskets and a scalloped rear rim.
    sector=TAU/16
    rows=[]
    for y0,zig,rad in ((18.886,0.,.733),(18.924,0.,.735),(19.072,.093,.729),
                        (19.093,.094,.725),(19.091,.094,.713),(19.064,.093,.706)):
        row=[]
        for a in line(0.,TAU,224)[:-1]:
            y=y0 + zig*abs((a/sector)%1-.5)*2
            row.append(throat_skin(a,y,rad))
        rows.append(row)
    keys=[k for k in ("pewter","pewter","service","steel","groove") for i in range(224)]
    grid(apron,keys,rows,True)
    revolve(apron,"service",center,Y,[(0.,.735),(0.,.685)],224,False)
    # Dark return below the hinges, visible hairline between adjacent petals.
    revolve(apron,["groove","steel","heat","tungsten","groove","gunmetal"],center,Y,
            [(.015,.712),(.229,.708),(.319,.7),(.373,.694),(.392,.691),(.473,.668),(1.14,.583)],
            160,False)
    revolve(apron,"tungsten",center,Y,
            [(1.131,.586),(1.146,.586),(1.156,.58),(1.159,.571),
             (1.153,.563),(1.112,.564),(1.038,.567)],192,False)
    # Each shingle has a raised central brake, rolled longitudinal edges,
    # doubled inner surface, and a return at the lip of the exit.
    for j in range(16):
        a=j*sector
        key=("heat","brushed","oxide","heat")[j%4]
        rows=[]
        mats=[]
        rim=((-1.,-.01),(-.96,.0),(-.811,.007),(-.75,.001),(-.64,.0),(-.36,.002),
             (-.089,.003),(-.056,.008),(.056,.008),(.089,.003),(.36,.002),(.64,.0),
             (.75,.001),(.811,.007),(.96,.0),(1.,-.01))
        parts=((19.031,.699,.494),(19.167,.703,.497),(19.235,.704,.498),
               (19.247,.702,.498),(19.253,.693,.498),(19.304,.695,.496),
               (19.368,.691,.482),(19.461,.679,.477),(19.733,.644,.466),
               (19.981,.61,.474),(20.061,.598,.482),(20.088,.595,.484),
               (20.094,.588,.484),(20.092,.574,.484),(20.068,.571,.483),
               (19.949,.58,.478),(19.684,.61,.482),(19.534,.642,.49))
        for i,(y,r,k) in enumerate(parts):
            row=[]
            for u,b in rim:
                x=a+sector*(.5+k*u)
                radius=r+b*(.641 if i<3 or i>12 else 1.)
                axial=y+(.012*(1-u*u) if 8<i<15 else 0.)
                row.append(throat_skin(x,axial,radius))
            rows.append(row)
            if i<len(parts)-1:
                for m in range(len(rim)-1):
                    paint=key
                    if m in (0,14):
                        paint="tungsten"
                    elif i in (2,3):
                        paint="steel"
                    elif i==4:
                        paint="gunmetal"
                    elif i in (10,11):
                        paint="oxide"
                    elif i==12:
                        paint="brushed"
                    elif i>12:
                        paint="burnt" if m in (5,6,7,8) else "inside"
                    mats.append(paint)
        grid(petals,mats,rows)
        for i in (0,-1):
            track=[row[i] for row in rows]
            # Return from the exterior lip onto the recessed inner face.
            plate(petals,"tungsten",track,i==-1)
        for offset in (.083,.917):
            phi=a+sector*offset
            radial=(math.sin(phi),0.,math.cos(phi))
            for t,r in ((19.412,.687),(19.989,.611)):
                bright_bolt(petals,throat_skin(phi,t,r),radial,.0083,"tungsten","steel")
        # Broad recessed dark strips directly under the shingle overlaps.
        strips=[]
        for u in line(0.,1.,9):
            y=19.271+.786*u
            radius=lerp(.683,.589,u)
            strips.append([throat_skin(a+sector*f,y,radius-.012*abs(f))
                           for f in line(-.17,.17,7)])
        for y,rad in ((20.063,.586),(20.067,.576),(20.054,.569),(19.995,.573)):
            strips.append([throat_skin(a+sector*f,y,rad-.009*abs(f))
                           for f in line(-.17,.17,7)])
        grid(petals,"oxide",strips)
        # Inner ceramic vanes are stepped independently of the exterior.
        rows=[]
        profile=((19.892,.597),(19.91,.575),(19.914,.565),(19.9,.562),
                 (19.764,.576),(19.372,.622),(19.158,.635),(18.97,.62),(18.842,.58))
        for y,r in profile:
            row=[]
            for t in line(0.,1.,42):
                amp=1. if y<19.89 else ease(.595,.566,r)
                r0=r+amp*(.011*math.cos(t*TAU*4)+.003*math.cos(t*TAU*8))
                row.append(throat_skin(a+sector*t,y,r0))
            rows.append(row)
        keys=[key for key in ("inside","burnt","tungsten","burnt","inside","inside","inside","inside") for i in range(42)]
        grid(liner,keys,rows)
        conduit(liner,"burnt",[row[0] for row in rows],.0055,8)
        for t in (.25,.5,.75):
            path=[throat_skin(a+t*sector,y,r+.01) for y,r in profile[2:]]
            conduit(liner,"tungsten",path,.005,6)
    # Softly lit depth and a dark, non-functional backplate.
    revolve(liner,["inside","burnt","tungsten","dark","inside","dark"],center,Y,
            [(1.142,.574),(1.092,.577),(.927,.582),(.655,.627),(.193,.657),(-.16,.62),(-.444,.53)],
            136,False)
    for i in range(7):
        g=18.885-.059*i
        r=.604-.019*i
        revolve(liner,"inside",(.786,g,2.108),Y,
                [(.018,r+.027),(.016,r),(.009,r-.01),(-.014,r-.01),(-.017,r+.009)],92,False)
    rod(liner,"dark",(.786,18.271,2.108),(.786,18.49,2.108),.548,112,.008)
    for i in range(3):
        r=.149+.122*i
        revolve(liner,"inside",(.786,18.485,2.108),Y,
                [(0.,r+.014),(.02,r+.016),(.028,r+.009),(.028,r),(.016,r-.007),(0.,r-.008)],84,False)
    linked_pair(apron)
    linked_pair(petals)
    linked_pair(liner)


def wings_and_tail(root):
    delta(root)
    wing_skin(root)
    foreplanes(root)
    aftbody(root)
    canted_fins(root)
    exhaust(root)


# Assembly: landing_gear
def wheels(root):
    nose=batch(root,"nose_wheel",(0.,6.458,.279))
    wheel_tyre(nose,nose["at"],.29,.23,4,136)
    wheel_hub(nose,nose["at"],.29,.23,8,1,False)
    flush(nose)
    main=batch(root,"main_wheel",(1.833,13.34,.451))
    wheel_tyre(main,main["at"],.461,.355,5,164)
    wheel_hub(main,main["at"],.461,.355,12,1,True)
    obj=flush(main)
    other=put(root,"main_wheel",obj.data,(-1.833,13.34,.451))
    other.rotation_euler[2]=PI


def gear_fork(s):
    # Bent fork with a variable oval section and a yoke above the wheel.
    rings=[]
    outline=[]
    for x in (-.147,.147):
        run=[]
        for f in line(0.,1.,15):
            run.append((x,6.458-.04*f,.279+.225*f))
        if x<0:
            outline.extend(run)
            for t in line(-PI/2,PI/2,43)[1:-1]:
                outline.append((.147*math.sin(t),6.418,.504+.134*math.cos(t)))
        else:
            outline.extend(reversed(run))
    for j,p in enumerate(outline):
        a=vec(outline[max(j-1,0)])
        b=vec(outline[min(j+1,len(outline)-1)])
        axis=(b-a).normalized()
        u,v,d=basis(axis,Y)
        f=ease(.49,.31,p[2])
        height=ease(.589,.644,p[2])
        rings.append([vec(p)+u*(.037+.011*f+.018*height)*math.cos(t)
                      +v*(.021+.008*f+.008*height)*math.sin(t) for t in line(0.,TAU,20)[:-1]])
    grid(s,"ceramic",rings,True,True)
    for g in (-1,1):
        p=(.121*g,6.458,.279)
        q=(.179*g,6.458,.279)
        rod(s,"ceramic",p,q,.053,32,.005)
        bright_bolt(s,q,(g,0,0),.028,"steel","gunmetal")
        bright_bolt(s,(.163*g,6.406,.502),(g,0,0),.012,"ceramic","steel")
        cast_link(s,"ceramic",(.135*g,6.404,.328),(.133*g,6.394,.492),X,.038,.026)
    rod(s,"steel",(-.143,6.458,.279),(.143,6.458,.279),.029,24)


def landing_lights(s):
    for side in (-1,1):
        x=.065*side
        point=(x,6.248,.994)
        block(s,"gunmetal",point,(.117,.14,.242),.052,steps=5)
        block(s,"groove",(x,6.184,.994),(.104,.046,.209),.022,steps=4)
        for dx in (-.02,.02):
            for dz in (-.074,-.037,0.,.037,.074):
                c=vec((x+dx,6.164,.994+dz))
                rod(s,"alloy",c,c-vec(Y)*.009,.018,16,.002)
                bead(s,"beam",c-vec(Y)*.009,(.014,.014,.005),16,8,Y)
        for dz in (-.111,.111):
            bright_bolt(s,(x,6.18,.994+dz),(0.,-1.,0.),.008,"fastener","seal")
        rod(s,"steel",(x,6.307,.994),(0.,6.373,.979),.019,16,.002)
        hose(s,"seal",((x,6.29,1.067),(x,6.237,1.242),(.151*side,6.363,1.238),
                         (.063*side,6.391,1.388)),.008)


def nose_undercarriage(root):
    tower=batch(root,"nose_gear")
    gear_fork(tower)
    rod(tower,"ceramic",(0.,6.418,.612),(0.,6.418,.713),.064,36,.012)
    rod(tower,"piston",(0.,6.418,.705),(0.,6.392,.916),.036,32,.004)
    c=vec((0.,6.4,.824))
    axis=vec((0.,-.105,1.)).normalized()
    revolve(tower,["alloy","ceramic","steel","ceramic","ceramic","ceramic","alloy",
                  "ceramic","alloy","ceramic","ceramic","alloy","ceramic"],c,axis,
            [(0.,.056),(.013,.067),(.049,.067),(.058,.06),(.174,.062),(.188,.078),(.216,.08),
             (.226,.076),(.304,.073),(.316,.082),(.344,.08),(.369,.069),(.524,.069),(.71,.088)],36)
    for g in (-1,1):
        p0=(.048*g,6.446,.647)
        p1=(.048*g,6.611,.747)
        p2=(.048*g,6.438,.86)
        cast_link(tower,"ceramic",p0,p1,X,.031,.021)
        cast_link(tower,"ceramic",p1,p2,X,.031,.021)
        hose(tower,"seal",((.074*g,6.381,1.347),(.149*g,6.271,1.17),
                             (.161*g,6.46,.993),(.09*g,6.44,.862)),.008)
    for y,z in ((6.391,.853),(6.372,1.165)):
        rod(tower,"alloy",(-.126,y,z),(.126,y,z),.024,18,.005)
    rod(tower,"steel",(0.,6.458,.89),(0.,6.749,1.058),.026,18,.004)
    cast_link(tower,"ceramic",(0.,6.741,1.053),(0.,7.041,1.482),X,.061,.083)
    cast_link(tower,"ceramic",(0.,6.748,1.055),(0.,6.837,1.451),X,.05,.037)
    rod(tower,"piston",(0.,6.487,.887),(0.,6.919,1.281),.021,15,.004)
    # Transverse bearing and the paired upper lugs of the drag brace.
    for y,z,h,r in ((6.328,1.474,.201,.044),(7.041,1.482,.089,.032),(6.837,1.451,.073,.028)):
        rail=vec((0.,y,z))
        rod(tower,"alloy",rail-h*vec(X),rail+h*vec(X),r,24,.006)
        for side in (-1,1):
            p=rail+(h-.026)*side*vec(X)
            q=vec((p.x,p.y,1.647))
            cast_link(tower,"ceramic",p,q,X,r*2.3,.033)
            bright_bolt(tower,p+vec(X)*side*.021,(side,0,0),r*.559,"steel","seal")
    landing_lights(tower)
    flush(tower)


def forewell(root):
    cavity=batch(root,"nose_well")
    door=batch(root,"nose_door")
    nodes=intervals((4.823,6.16,7.15),.042)
    edges=[]
    for y in nodes:
        bottom=fore_sections(y)[5] if y<=6.16 else mid_sections(y)[9]
        edges.append(bottom)
    for sign in (-1,1):
        rows=[[(sign*.314,y,z),(sign*.314,y,1.629)] for y,z in zip(nodes,edges)]
        grid(cavity,"alloy",rows,reverse=sign<0)
        conduit(cavity,"ceramic",[row[0] for row in rows],.011,9)
        for y in line(4.917,7.042,10):
            block(cavity,"ceramic",(sign*.301,y,1.431),(.026,.033,.423),.004)
        for y in (5.682,6.052,6.826,7.052):
            p=vec((sign*.257,y,1.34))
            q=vec((sign*.257,y,1.53))
            rod(cavity,"steel",p,q,.013,15,.002)
            for a in (p,q):
                rod(cavity,"ceramic",a-vec(X)*sign*.009,a+vec(X)*sign*.056,.019,16,.003)
                bright_bolt(cavity,a-vec(X)*sign*.01,(-sign,0,0),.011,"alloy","seal")
        # Paired service hoses rise from the forward bulkhead and sit
        # behind the lower rail, with clamps against the bay wall.
        for i in range(2):
            z=1.458+.038*i
            x=(.236-.021*i)*sign
            path=((.307*sign,4.896,z-.08),(x,5.1,z),(x,5.282,z),(x,6.109,z),
                  (x,6.177,z+.024),(x,6.211,1.635))
            conduit(cavity,"harness",path,.009,10)
            for y in (5.132,5.514,5.831,6.06):
                block(cavity,"alloy",((x+.314*sign)/2,y,z),(.322-abs(x),.013,.02),.004)
                rod(cavity,"ceramic",(x,y-.009,z),(x,y+.009,z),.013,14,.001)
    for sign,y,z in ((-1,4.823,edges[0]),(1,7.15,edges[-1])):
        plate(cavity,"throat",[(-.314,y,z),(.314,y,z),(.314,y,1.628),(-.314,y,1.628)],sign<0)
    block(cavity,"groove",(0.,5.98,1.657),(.633,2.358,.061),.005)
    # The single door hangs to starboard. Double skin, inner formed rim,
    # actuating rod and visible spring latches follow the irregular outline.
    def skinpoint(u,v,depth=0.):
        width=abs(v-.5)*2
        lo=4.518+.321*width
        hi=6.636-.263*width
        y=lerp(lo,hi,u)
        z=.764+.53*v+.013*(1-u)
        x=-.329-.121*math.sin(PI*v)+.011*(u-.5)
        return x+depth,y,z

    linings=[]
    for depth,key in ((0.,"pewter"),(.04,"ceramic")):
        rows=[[skinpoint(u,v,depth) for u in line(0.,1.,21)] for v in line(0.,1.,36)]
        grid(door,key,rows,reverse=depth==0.)
        outline=rows[0][:-1]+[row[-1] for row in rows][:-1]+list(reversed(rows[-1]))[:-1]
        outline+=[row[0] for row in reversed(rows)][:-1]
        linings.append(outline)
    grid(door,"satin",linings,True)
    for du,dv in ((0.,0.),(.026,.071)):
        path=[]
        for u,v in ((du,dv),(1-du,dv)):
            path.append(skinpoint(u,v,-.003))
        path+=[skinpoint(1-du,v,-.003) for v in line(.119,1-dv,24)]
        path+=[skinpoint(du,v,-.003) for v in line(1-dv,.12,24)]
        conduit(door,"satin",path,.011 if not du else .004,8,False,True)
    conduit(door,"alloy",linings[1],.009,8,False,True)
    for y in (4.927,6.303):
        block(door,"ceramic",(-.274,y,1.277),(.143,.069,.123),.011)
        rod(door,"alloy",(-.251,y-.08,1.264),(-.251,y+.08,1.264),.021,16,.003)
        cast_link(door,"ceramic",(-.244,y,1.283),(-.132,y,1.427),Y,.036,.029)
        rod(door,"alloy",(-.142,y,1.416),(-.142,y,1.637),.027,17,.004)
        rod(door,"alloy",(-.142,y-.039,1.419),(-.142,y+.039,1.419),.026,14,.003)
        cast_link(door,"steel",(-.313,y,.79),(-.365,y,.913),Y,.026,.023)
        bright_bolt(door,(-.281,y,.811),X,.015,"steel","gunmetal")
    rod(door,"gunmetal",(-.326,4.928,.809),(-.326,6.326,.809),.012,12,.002)
    rod(door,"piston",(-.399,5.593,.929),(-.151,5.69,1.291),.014,14)
    rod(door,"alloy",(-.184,5.681,1.222),(-.056,5.746,1.503),.024,18,.004)
    cast_link(door,"ceramic",(-.409,6.208,.934),(-.113,6.364,1.31),Y,.029,.024)
    for base,top in (((-.399,5.593,.929),(-.056,5.746,1.503)),
                     ((-.409,6.208,.934),(-.113,6.364,1.31))):
        a,b=vec(base),vec(top)
        block(door,"alloy",a+vec((.019,0.,-.013)),(.083,.063,.048),.008)
        rod(door,"steel",a-.052*vec(Y),a+.052*vec(Y),.021,18,.003)
        bright_bolt(door,a-.053*vec(Y),-vec(Y),.012)
        cast_link(door,"alloy",b,(b.x,b.y,1.635),Y,.037,.044)
        rod(door,"steel",b-.041*vec(Y),b+.041*vec(Y),.026,18,.003)
        bright_bolt(door,b-.042*vec(Y),-vec(Y),.015)
    hose(door,"gunmetal",((-.305,6.293,.811),(-.224,6.487,.868),(-.342,6.053,1.16),
                            (-.281,6.239,1.327)),.0068)
    # Inner identification stencil on the light inner door skin.
    segments=(
        ((.056,.747),(.093,.802),(.093,.204)),
        ((.265,.8),(.176,.8),(.155,.757),(.155,.249),(.176,.204),
         (.265,.204),(.286,.249),(.286,.757),(.265,.8)),
        ((.338,.74),(.356,.802),(.451,.802),(.469,.76),(.469,.554),
         (.451,.51),(.47,.463),(.47,.248),(.451,.204),(.356,.204),(.333,.26)),
    )
    # Mitre the two edges of a stroke at each change of direction, then
    # sample along the straight edges. A tangent taken independently at
    # each sample lets the inside of the stroke double back at the corner.
    def stamp(p):
        y = 4.989 + p.x
        v = p.y / .53
        width = abs(2*v-1)
        lower = 4.518 + .321*width
        upper = 6.636 - .263*width
        return skinpoint((y-lower)/(upper-lower), v, .0436)

    for digit, points in enumerate(segments):
        path = [vec((u*.975, v*.53, 0.)) for u,v in points]
        links = [(q-p).normalized() for p,q in zip(path, path[1:])]
        closed = points[0] == points[-1]
        corners = []
        for j,p in enumerate(path):
            a = links[j-1] if j or closed else links[0]
            b = links[j] if j<len(links) else links[0] if closed else links[-1]
            bisector = (a+b).normalized()
            edge = bisector.cross(vec(Z))*(.017/bisector.dot(a))
            left, right = p-edge, p+edge
            if digit==0 and j==1:
                left.y = p.y+.017
            corners.append((left, right))
        rows = []
        for j,(p,q) in enumerate(zip(corners, corners[1:])):
            steps = line(0.,1.,12)
            if digit==2 and j in (4,5):
                # Share the short side of the 3 with the horizontal stroke.
                level = path[5].y + (.017 if j==4 else -.017)
                cut = (level-p[1].y)/(q[1].y-p[1].y)
                steps = line(0.,cut,6)[:-1] + line(cut,1.,6)
            rows.extend([[a.lerp(b,t) for a,b in zip(p,q)] for t in steps[:-1]])
        rows.append(corners[-1])
        grid(door,"scarlet",[[stamp(p) for p in row] for row in rows])
        if digit==2:
            join = [row[1] for row in rows[54:67]]
            grid(door,"scarlet",[[stamp(vec((.38*.975,p.y,0.))),stamp(p)]
                                 for p in reversed(join)])
    flush(cavity)
    flush(door)


def main_wells(root):
    well=batch(root,"wheel_wells")
    panels=batch(root,"main_doors")
    for sign in (-1,1):
        rows=[]
        border=[]
        for y in intervals((12.438,12.701,13.28,14.),.044):
            f=(y-12.438)/(14.-12.438)
            a=mid_surface(y,3,.224,sign)
            b=mid_surface(lerp(12.701,14.,f),4,1.,sign)
            rows.append([a,(sign*1.681,lerp(12.472,14.,f),2.329),
                         (sign*1.316,lerp(12.482,14.,f),2.312),
                         (sign*1.221,lerp(12.541,14.,f),1.947),
                         (sign*1.205,lerp(12.661,14.,f),1.48),b])
            border.append([a,b])
        grid(well,"throat",rows,reverse=sign<0)
        for side,row in ((-1,rows[0]),(1,rows[-1])):
            y=12.55 if side<0 else 14.
            low=[mid_surface(well_start(4,u) if side<0 else 14.,4,u,sign) for u in line(1.,0.,24)[1:]]
            edge=[mid_surface(well_start(3,u) if side<0 else 14.,3,u,sign) for u in line(1.,.224,25)[1:-1]]
            # The raked well edge is not coplanar with the internal ribs.
            # Use the same stations as the adjacent loft to close both ends.
            loop=row+low+edge
            n=len(loop)
            mid=(1.398*sign,12.466 if side<0 else 14.,1.873)
            mesh(well,"grey",loop+[mid],[(i,(i+1)%n,n)for i in range(n)],True,side!=sign)
            conduit(well,"alloy",low+edge,.012,9)
            for i in range(2):
                d=side*(.029+i*.045)
                a=vec((sign*(1.361+i*.064),y-d*.415,1.384))
                b=vec((sign*(1.381+i*.064),y-d*.581,1.692))
                c=vec((sign*(1.394+i*.064),y-d*.626,2.198))
                q=a+vec((-.096*sign,0.,.038))
                conduit(well,"harness",[q,a,b,c,c+vec((0.,0.,.143))],.009,10)
                for point in (q,a,c):
                    rod(well,"alloy",point+vec(Y)*side*.102,point-vec(Y)*side*.017,.015,13,.002)
        for i in (0,1):
            conduit(well,"service",[row[i] for row in border],.016,10)
        for y in line(12.841,13.913,6):
            block(well,"alloy",(sign*1.503,y,2.276),(.402,.029,.042),.009)
            block(well,"alloy",(sign*1.243,y,1.724),(.064,.038,.603),.009)
            rod(well,"steel",(sign*1.241,y,1.95),(sign*1.336,y,2.288),.019,12)
            block(well,"harness",(sign*1.242,y,1.43),(.096,.054,.069),.008)
            rod(well,"steel",(sign*1.219,y,1.432),(sign*1.301,y,1.432),.018,13,.003)
            bright_bolt(well,(sign*1.302,y,1.432),(sign,0,0),.014)
        for y in (13.027,13.461):
            rail=(sign*1.525,y,2.253)
            block(well,"harness",rail,(.351,.074,.121),.013)
            for u in line(1.396,1.675,4):
                bright_bolt(well,(u*sign,y,2.192),-vec(Z),.016,"steel","seal")
        for y in (12.896,13.662):
            hose(well,"seal",((sign*1.379,y,1.272),(sign*1.348,y-.036,1.766),
                  (sign*1.333,y+.04,2.161),(sign*1.654,y,2.261)),.019)
        # Canted door seen edge-on from the nose, with a curved lower
        # cutout. Its edge is inset towards the centreline relative to the
        # broadest section of fuselage beside the main wheels.
        uv=((0.,.057),(.097,0.),(.893,.0),(.989,.104),(.981,.594),
            (.933,.811),(.87,.889),(.64,.971),(.517,1.),(.353,.964),
            (.163,.868),(.052,.722),(.026,.329))
        def dooredge(u,v,extra=0.):
            x=1.946+.35*v-.177*u+.085*v*u
            y=12.688+1.207*u+.582*v*(1-u)
            z=2.041-.811*v-.016*u
            return sign*(x+extra),y+.157*extra,z+.51*extra
        normal=vec((sign*.88,.138,.434)).normalized()
        plane=[dooredge(u,v) for u,v in uv]
        panel(panels,"belly",plane,normal,.051,.009)
        lining=[dooredge(lerp(u,.5,.066),lerp(v,.5,.076),-.049) for u,v in uv]
        panel(panels,"service",lining,-normal,.02,.006)
        conduit(panels,"alloy",lining,.009,10,False,True)
        bead_path=[dooredge(lerp(u,.5,.097),lerp(v,.5,.097),-.001)for u,v in uv]
        conduit(panels,"shadow",bead_path,.0045,7,False,True)
        for u in (.174,.819):
            p=vec(dooredge(u,.093,-.081))
            q=vec(dooredge(u,.757,-.087))
            cast_link(panels,"harness",p,q,Y,.039,.031)
            a=vec((sign*(1.653-.04*u),p.y,2.238))
            cast_link(panels,"alloy",p,a,Y,.064,.057)
            cast_link(panels,"ceramic",a,(sign*1.698,p.y,2.302),Y,.048,.028)
            rod(panels,"gunmetal",a-vec(Y)*.059,a+vec(Y)*.059,.034,21,.006)
            joint_low=q.lerp(p,.338)
            cast_link(panels,"harness",joint_low,a,Y,.028,.022)
            bright_bolt(panels,q-vec(Y)*.027,-vec(Y),.014,"steel","seal")
            for at in (.156,.294,.512,.676):
                p=vec(dooredge(u,at,-.082))
                bright_bolt(panels,p,-normal,.012,"alloy","seal")
        axis_a=vec(dooredge(.396,.787,-.062))
        axis_b=vec((1.498*sign,13.196,1.582))
        c=vec(dooredge(.099,.194,-.052))
        d=vec(dooredge(.131,.759,-.055))
        e=vec(dooredge(.863,.219,-.052))
        f=vec(dooredge(.51,.958,-.077))
        cast_link(panels,"steel",c,d,Y,.036,.031)
        cast_link(panels,"ceramic",d,e,Y,.037,.026)
        cast_link(panels,"harness",d,f,Y,.041,.027)
        cast_link(panels,"alloy",axis_a,d,Y,.043,.036)
        for p in (c,d,e,f):
            rod(panels,"alloy",p-.029*vec(Y),p+.029*vec(Y),.022,16,.003)
            bright_bolt(panels,p-.029*vec(Y),-vec(Y),.015,"steel","groove")
        rod(panels,"piston",axis_a,axis_b,.012,16)
        rod(panels,"steel",axis_a.lerp(axis_b,.376),axis_b,.021,16,.004)
        for u in (.136,.476,.832):
            for v in (.119,.626):
                bright_bolt(panels,dooredge(u,v,.003),normal,.0072,"grey","groove")
        for p,r in ((axis_a,.024),(axis_b,.027)):
            rod(panels,"gunmetal",p-vec(Y)*r,p+vec(Y)*r,r,18,.004)
    flush(panels)
    flush(well)


def main_undercarriage(root):
    leads=batch(root,"brake_lines")
    for sign in (-1,1):
        tower=batch(root,"main_gear")
        c=vec((1.427*sign,13.273,.854))
        top=vec((1.602*sign,13.102,2.284))
        axis=(top-c).normalized()
        h=(top-c).length
        arm=vec((sign,0.,0.))
        rod(tower,"ceramic",top-.168*arm,top+.134*arm,.087,27,.011)
        for x in (-.139,.106):
            a=top+arm*x
            b=vec((a.x,a.y,2.333))
            cast_link(tower,"alloy",a,b,X,.181,.059)
        profile=((-.062,.061),(-.049,.087),(-.022,.105),(.025,.106),(.038,.117),(.064,.117),
                 (.083,.09),(.142,.09),(.16,.113),(.291,.113),(.307,.087),
                 (.352,.078),(.671,.078),(.701,.091),(.953,.097),(.998,.114),
                 (1.126,.114),(1.151,.091),(h,.10))
        revolve(tower,"ceramic",c,axis,profile,42)
        for loc,r,t,key in ((.021,.111,.027,"steel"),(.088,.098,.018,"alloy"),(.316,.089,.021,"steel"),
                            (.378,.087,.019,"alloy"),(.633,.086,.027,"alloy"),(.779,.103,.063,"harness"),
                            (.853,.104,.024,"steel"),(1.102,.119,.019,"alloy")):
            a=c+axis*loc
            rod(tower,key,a,a+axis*t,r,32,.003)
        end=vec((1.563*sign,13.34,.451))
        rod(tower,"piston",end,c,.059,34,.005)
        rod(tower,"steel",end,end.lerp(c,.47),.083,38,.009)
        rod(tower,"gunmetal",end-.068*arm,end+.213*arm,.099,36,.008)
        rod(tower,"alloy",end-.062*arm,end+.068*arm,.106,36,.017)
        rod(tower,"steel",end-.079*arm,end-.058*arm,.076,32,.007)
        for a in line(.0,TAU,9)[:-1]:
            p=end+vec((0.,.081*math.sin(a),.081*math.cos(a)))-arm*.062
            bright_bolt(tower,p,-arm,.0089)
        for shift in (-1,1):
            y=13.31+.085*shift
            a=vec((1.419*sign,y,.834))
            b=vec((1.615*sign,y,.697))
            d=vec((1.532*sign,y,.537))
            cast_link(tower,"ceramic",a,b,Y,.041,.037)
            cast_link(tower,"steel",b,d,Y,.048,.037)
            for p in (a,b,d):
                rod(tower,"alloy",p-vec(Y)*.031,p+vec(Y)*.031,.016,15,.002)
            # Twin collars flank the brake carrier.
            cast_link(tower,"gunmetal",end+vec((0.,.077*shift,0.)),end+arm*.097+vec((0.,.161*shift,-.016)),
                      X,.055,.04)
        for i in (-1,1):
            p=c+axis*.38+vec((.075*sign,i*.049,0.))
            q=c+axis*.897+vec((.113*sign,i*.073,0.))
            cast_link(tower,"ceramic",p,q,arm,.036,.037)
            cast_link(tower,"ceramic",q,c+axis*1.087+vec((.085*sign,i*.081,0.)),arm,.067,.053)
            bright_bolt(tower,q+arm*.031,arm,.016)
        # Twin outer rails stand off the pale shock absorber. The
        # transverse members leave three dark openings between them.
        for i in (-1,1):
            u=arm*.109+vec((0.,.066*i,0.))
            cast_link(tower,"ceramic",c+axis*.487+u,c+axis*1.184+u,arm,.028,.034)
        for index,t in enumerate((.486,.726,.954,1.193)):
            center=c+axis*t+arm*.109
            rod(tower,"ceramic",center-vec(Y)*.09,center+vec(Y)*.09,.021,16,.003)
            bright_bolt(tower,center+arm*.021,arm,.012)
            if index:
                v=1. if index==2 else -1.
                a=center+vec((0.,.06*v,0.))
                b=a-axis*.229-vec((0.,.12*v,0.))
                cast_link(tower,"ceramic",a,b,arm,.024,.027)
        # The triangular side link and the short diagonal retainers.
        l0=vec((1.529*sign,13.199,1.143))
        l1=vec((1.708*sign,13.019,1.821))
        l2=vec((1.646*sign,12.821,2.233))
        cast_link(tower,"ceramic",l0,l1,Y,.07,.045)
        cast_link(tower,"ceramic",l1,l2,Y,.076,.057)
        cast_link(tower,"ceramic",l1,(1.65*sign,13.302,2.219),Y,.055,.051)
        rod(tower,"piston",l0+vec((0.,-.045,.155)),l1+vec((0.,-.045,0.)),.023,18,.004)
        for i in (0,1):
            y=13.396+.029*i
            path=((1.601*sign,y,.519),(1.386*sign,y+.159,.624),(1.181*sign,y+.124,.985),
                  ((1.331+.022*i)*sign,y,1.227))
            hose(leads,"seal",path,.0124-.0024*i)
            hose(leads,"gunmetal",(path[-1],(1.377*sign,y,1.457),
                 (1.563*sign,y,1.885),(1.671*sign,13.451,2.228)),.0114-.002*i)
        p=c+axis*.114+arm*.107
        hose(leads,"seal",(p,p+arm*.117+vec((0.,-.076,.044)),
             c+axis*.636+vec((.147*sign,-.093,0.)),c+axis*.824+arm*.108),.011)
        for s in (.388,.658,.898,1.122):
            a=c+axis*s
            rod(leads,"steel",a+vec((-.109*sign,0.,0.)),a+vec((-.078*sign,.124,0.)),.013,14,.001)
        # Small fittings on the front of the suspension fork.
        for z,y,x in ((.558,13.191,1.544),(.741,13.196,1.498),(.854,13.184,1.422)):
            p=vec((x*sign,y,z))
            rod(tower,"steel",p,p+vec(Y)*.123,.027,17,.003)
            bright_bolt(tower,p,-vec(Y),.016)
        for j in (-1,1):
            m=vec((1.403*sign,13.295+.063*j,1.021))
            n=vec((1.426*sign,13.345+.081*j,.791))
            k=vec((1.527*sign,13.331+.073*j,.553))
            hose(leads,"gunmetal",(m,m+vec((-.09*sign,.053*j,-.004)),n-vec(X)*sign*.127,n),.013)
            hose(leads,"seal",(n,n-vec((.142*sign,-.021*j,.066)),k-vec((.044*sign,-.038*j,.112)),k),.011)
            p=vec((sign*1.529,13.342+.111*j,.435))
            q=p+vec((-.013*sign,.039*j,.116))
            cast_link(tower,"alloy",p,q,arm,.036,.031)
            rod(tower,"steel",p,p+arm*.112,.017,14,.003)
        for i in range(2):
            y=13.396+.029*i
            p=vec(((1.331+.022*i)*sign,y,1.227))
            rod(leads,"alloy",p-vec(Z)*.028,p+vec(Z)*.023,.0185,13,.002)
            q=c+axis*.402
            cast_link(tower,"steel",p+vec(Z)*.012,q,Y,.023,.019)
            p=vec(((1.403+.008*i)*sign,13.295+.063*(2*i-1),1.021))
            q=p+arm*.071
            rod(leads,"alloy",p-.018*arm,q,.021,14,.004)
            rod(leads,"gunmetal",p-.023*arm,p-.013*arm,.019,7,.002,False)
        for y in (13.206,13.371):
            p=(1.411*sign,y,.847)
            q=(1.389*sign,y,1.101)
            cast_link(tower,"alloy",p,q,arm,.028,.032)
            for a in (p,q):
                bright_bolt(tower,vec(a)-arm*.018,-arm,.013)
        flush(tower)
    flush(leads)


def landing_gear(root):
    wheels(root)
    nose_undercarriage(root)
    forewell(root)
    main_wells(root)
    main_undercarriage(root)


# Assembly: exterior_detail
def chin(root):
    prism=batch(root,"chin_prism")
    # Smoked, chamfered four-sided glazing beneath the nose.
    top=((0.,1.751,1.558),(.27,2.187,1.532),(0.,2.813,1.464),(-.27,2.187,1.532))
    ring=((0.,1.781,1.54),(.259,2.187,1.513),(0.,2.796,1.446),(-.259,2.187,1.513))
    base=((0.,2.136,1.267),(.099,2.327,1.248),(0.,2.525,1.251),(-.099,2.327,1.248))
    foot=((0.,2.152,1.255),(.087,2.329,1.235),(0.,2.514,1.239),(-.087,2.329,1.235))
    grid(prism,["groove"]*4+["gunmetal"]*4+["groove"]*4,[foot,base,ring,top],True,True,False,False)
    for j in range(4):
        i=(j+1)%4
        q=[vec(base[j]),vec(base[i]),vec(ring[i]),vec(ring[j])]
        n=(q[1]-q[0]).cross(q[-1]-q[0]).normalized()
        c=sum(q,vec((0.,0.,0.)))/4
        small=[p.lerp(c,.119)+n*.004 for p in q]
        k=("gold","mirror","mirror","gold")[j]
        panel(prism,k,small,n,.01,.004)
        conduit(prism,"steel",small,.0032,8,False,True)
        if j in (1,2):
            bright_bolt(prism,q[-1].lerp(c,.454)+n*.006,n,.009,"alloy","seal")
    conduit(prism,"harness",ring,.0076,10,False,True)
    flush(prism)


def nose_skin(root):
    details=batch(root,"nose_access")
    lenses=batch(root,"flush_windows")
    for sign in (-1,1):
        # Subtle longitudinal strips on the fore cone. Their runs stop well
        # short of the tip and follow its changing radius.
        for u,end in ((.334,1.929),(.737,1.913)):
            uv=[(.587,u-.033),(1.307,u-.014),(end,u-.006)]
            skin_edge(details,"shadow",-1,sign,uv,.0069,.0014)
            skin_edge(details,"satin",-1,sign,uv,.0038,.0022)
        uv=[(.498,.991),(.848,.977),(1.463,.971)]
        skin_edge(details,"grey",-2,sign,uv,.007,.0016)
        skin_edge(details,"satin",-2,sign,uv,.0036,.0024)
        uv=[(1.891,.985),(2.032,.687),(2.054,.461),(2.171,.256),(2.338,.138)]
        skin_edge(details,"service",-1,sign,uv,.004)
        stud_line(details,-1,sign,uv,.051,.0044,"harness")
        upper=((1.981,.982),(2.136,.709),(2.319,.714),(2.671,.75),
               (2.907,.761),(3.025,.828),(3.022,.904),(3.079,.988))
        skin_edge(details,"grey",-1,sign,upper,.0049)
        studs=[(s,u+.012)for s,u in upper]
        stud_line(details,-1,sign,studs,.047,.0041)
        studs=[(1.967,.986),(2.181,.984),(2.669,.983),(3.077,.982),(3.772,.981),(4.514,.98)]
        stud_line(details,-1,sign,studs,.046,.00485,"harness")
        # Bands surrounding the flush amber trapezoid and adjacent service markings.
        edge=((1.977,.004),(1.988,.174),(1.841,.438),(1.822,.673),(1.667,.876),
              (1.681,.976),(2.422,.967),(2.711,.941))
        skin_edge(details,"shadow",-2,sign,edge,.0046)
        stud_line(details,-2,sign,[(s+.019,u) for s,u in edge],.052,.0045,"grey")
        amber=((1.929,.436),(2.031,.257),(2.063,.512),(1.992,.597),(1.933,.596))
        split=((1.929,.441),(2.031,.257),(2.057,.468),(1.935,.514))
        skin_fill(lenses,"gunmetal",-2,sign,amber,.003)
        skin_fill(lenses,"gold",-2,sign,split,.004)
        skin_edge(details,"seal",-2,sign,amber,.0061,.0045,True)
        for r in (-1,1):
            skin_edge(details,"service",-2,sign,((2.031+.025*r,.611),(2.091-.025*r,.682)),.0054)
        light=((2.109,.433),(2.148,.357),(2.551,.449),(2.561,.535),(2.525,.585),(2.121,.499))
        skin_fill(details,"satin",-2,sign,light)
        skin_edge(details,"grey",-2,sign,light,.004,.0028,True)
        # Faceted maintenance covers below the cockpit rail.
        boxline=((2.969,.005),(2.986,.185),(4.447,.271),(4.495,.579),(4.184,.813),
                 (2.763,.836),(2.714,.651),(2.74,.418),(2.977,.189))
        skin_edge(details,"shadow",-2,sign,boxline,.0041)
        stud_line(details,-2,sign,[(s-.016,u+.008)for s,u in boxline],.066,.0047,"grey")
        cover=((2.682,.485),(2.751,.392),(2.939,.385),(2.977,.448),(2.963,.571),
               (2.903,.641),(2.726,.636))
        skin_edge(details,"grey",-2,sign,cover,.0051,.0023,True)
        p=skin_uv(-2,sign,(2.819,.505))
        n=skin_frame(-2,sign,(2.819,.505))
        q=p+n*.069+vec((0.,-.034,0.))
        rod(lenses,"steel",p-n*.003,p+n*.025,.023,18,.004)
        rod(lenses,"alloy",p+n*.021,q,.011,14,.001)
        rod(lenses,"fastener",q+vec((0.,-.062,0.)),q+vec((0.,.054,0.)),.0077,12,.0015)
        stepmark=((4.031,.604),(4.101,.538),(4.091,.483),(4.172,.408),(4.271,.407),
                  (4.283,.492),(4.223,.553),(4.228,.608),(4.162,.688),(4.041,.688))
        skin_fill(details,"satin",-2,sign,stepmark)
        skin_edge(details,"grey",-2,sign,stepmark,.004,.0028,True)
        uv=((3.059,.139),(3.18,.022),(3.93,.023),(3.814,.142))
        skin_fill(details,"grey",-2,sign,uv)
        for a in (3.198,3.553):
            skin_fill(lenses,"guide",-2,sign,((a,.099),(a+.041,.057),(a+.27,.057),(a+.238,.099)),.0031)
        for s in (3.739,4.162):
            oval=[(s+.047*math.cos(t),.81+.042*math.sin(t))for t in line(0.,TAU,24)[:-1]]
            skin_fill(details,"shadow",-2,sign,oval)
        tri=((4.611,.778),(4.835,.791),(4.751,.865))
        skin_fill(details,"outline",-1,sign,((4.702,.798),(4.79,.804),(4.75,.844)))
        skin_edge(details,"outline",-1,sign,tri,.0044,.0021,True)
        for s in (4.348,4.846):
            skin_edge(details,"grey",-1,sign,((s,.931),(s+.072,.93)),.006,.0021)
    # Narrow crown port ahead of the windshield.
    for q,t,w,key in ((2.37,.178,.061,"outline"),(2.37,.159,.052,"bronze"),(2.108,.104,.023,"satin")):
        r=.035
        outline=[]
        for j,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for v in line(j*PI/2,(j+1)*PI/2,4):
                x=sx*(t*.5-r*.46)+r*.46*math.cos(v)
                z=q+sy*(w-r*.4)+r*.4*math.sin(v)
                outline.append(fore_top(z,x,.006 if key=="bronze" else .003))
        plate(lenses,"gold" if key=="bronze" else key,outline)
    flush(details)
    flush(lenses)


def cheek_panels(root):
    markings=batch(root,"service_panels")
    optics=batch(root,"inspection_ports")
    for sign in (-1,1):
        # Stepped access panel and its three flush hinge covers.
        cover=((7.94,.713),(7.875,.524),(8.066,.363),(10.631,.353),(10.669,.463),(10.57,.739))
        if sign<0:
            skin_fill(markings,"service",3,sign,((8.63,.021),(9.778,.018),(9.991,.974),(8.825,.98)),.0016,10)
            skin_fill(markings,"grey",3,sign,((7.057,.011),(7.72,.014),(7.98,.96),(7.274,.97)),.0018,8)
        skin_edge(markings,"groove",3,sign,cover,.015,.005,True,.024)
        skin_edge(markings,"service",3,sign,((7.968,.692),(7.91,.532),(8.093,.381),(10.555,.375)),.006,.004)
        for base in (8.988,9.657,10.321):
            hinge=((base-.021,.687),(base+.019,.652),(base+.221,.654),(base+.253,.724),
                   (base+.206,.774),(base+.019,.779))
            skin_fill(markings,"shadow",3,sign,hinge,.0068)
            skin_edge(markings,"groove",3,sign,hinge,.0089,.0077,True)
            skin_edge(markings,"service",3,sign,[(base+.036,.694),(base+.22,.695)],.005,.0077)
        edge=((10.369,.013),(10.768,.263),(10.876,.424),(10.766,.576),(10.781,.811),(11.605,.816))
        skin_edge(markings,"shadow",3,sign,edge,.009,.0032)
        skin_edge(markings,"service",3,sign,((7.664,.255),(7.886,.316),(7.928,.461)),.005,.004)
        # Pair of angular ports behind each intake lip.
        face=((6.474,.509),(6.437,.326),(6.614,.146),(6.78,.157),(6.821,.353),(6.697,.514))
        second=((7.249,.547),(7.156,.357),(7.283,.204),(7.53,.215),(7.624,.382),(7.477,.545))
        for j,hexagon in enumerate((face,second)):
            skin_fill(markings,"satin" if sign<0 else "pewter",3,sign,hexagon,.0043)
            skin_edge(markings,"grey",3,sign,hexagon,.014,.005,True)
            tab=[(lerp(y,6.626+j*.773,1.121),lerp(u,.347,1.092)) for y,u in hexagon]
            skin_edge(markings,"service",3,sign,tab,.0058,.0025,True)
            stud_line(markings,3,sign,tab,.053,.0039,"grey",True)
        skin_edge(markings,"service",3,sign,((6.415,.566),(7.768,.585),(7.721,.061),(7.104,.061),(7.07,.566)),.007,.003)
        # A shallow round fairing with a faceted centre.
        point=skin_uv(3,sign,(6.931,.783))
        normal=skin_frame(3,sign,(6.931,.783))
        revolve(optics,["shadow","steel","satin","alloy"],point,normal,
                [(-.008,.109),(.009,.104),(.032,.082),(.041,.081),(.076,.044)],16)
        rod(optics,"ceramic",point+normal*.052,point+normal*.078,.049,5,.001,False)
        inset=((7.203,.841),(7.24,.782),(7.345,.777),(7.36,.848),(7.328,.878),(7.223,.882))
        skin_fill(optics,"gold",3,sign,inset,.002)
        skin_edge(optics,"gunmetal",3,sign,inset,.009,.003,True)
        if sign>0:
            arrow=((7.398,.864),(7.482,.835),(7.484,.849),(7.696,.847),(7.701,.889),
                   (7.507,.892),(7.506,.904))
            skin_edge(markings,"outline",3,sign,arrow,.007,.003,True)
            for f in (.86,.874):
                skin_edge(markings,"outline",3,sign,((7.519,f),(7.633,f)),.0035,.003)
        # Fine join beneath the forward strake and dark saddle below the canard.
        for k in (2,3):
            skin_edge(markings,"service",k,sign,((8.11,.003),(8.342,.137),(8.431,.891)),.005,.004)
        uv=((7.503,.013),(7.714,.05),(8.131,.091),(8.431,.111),(8.783,.078),(9.416,.015))
        skin_edge(markings,"grey",3,sign,uv,.01,.003)
        p=((11.024,.01),(11.189,.091),(11.221,.182),(11.251,.263),(11.436,.319))
        skin_edge(markings,"shadow",3,sign,p,.007,.003)
        # Low-contrast fuselage emblem, conformed to the curved aft fairing.
        for mark in emblem_strokes():
            path=[(.299*u,.318*v) for u,v in mark]
            rows=[]
            for edge in strokes(path,.0092,.014):
                row=[]
                for q in edge:
                    y=16.793+sign*q.x
                    v=.11+q.y+.129*(y-16.793)
                    zone=4 if v<0 else 5
                    p=(y,1.+v*1.74) if v<0 else (y,v)
                    n=skin_frame(zone,sign,p)
                    row.append(skin_uv(zone,sign,p)+.0036*n)
                rows.append(row)
            grid(markings,"outline",rows,reverse=True)
    flush(markings)
    flush(optics)


def access_notches(s, sign, zone, y, u, count, step):
    line1=[(y,u)]
    for j in range(count):
        a=y+j*step
        line1.extend(((a+.25*step,u+.027),(a+.75*step,u-.027),(a+step,u)))
    skin_edge(s,"service",zone,sign,line1,.0062,.0024)


def dorsal_detail(root):
    hatches=batch(root,"dorsal_hatches")
    inserts=batch(root,"upper_fittings")
    for sign in (-1,1):
        # The staggered top panels run alongside the canopy fairing and
        # meet at the centreline. Their fasteners are nearly flush.
        beam=((6.47,.0),(6.836,.304),(8.671,.317),(9.571,.294),(9.686,.22),(9.697,.0))
        skin_edge(hatches,"service",0,sign,beam,.0053)
        stud_line(hatches,0,sign,[(s,u+.013) for s,u in beam],.074,.0047)
        skin_edge(hatches,"grey",0,sign,((6.209,.0),(6.486,.286),(6.56,.465),(6.597,.731),
                  (6.536,.879),(6.586,.985)),.0048)
        for y,sy,rt,key in ((6.847,.204,.207,"outline"),(9.145,.115,.12,"lip"),(13.665,.111,.109,"outline")):
            plate_uv=((y-sy,.002),(y-sy,.809*rt),(y-.611*sy,rt),(y+sy*.652,rt),
                      (y+sy,.738*rt),(y+sy,.002))
            skin_fill(hatches,key,0,sign,plate_uv,.003)
            skin_edge(hatches,"satin",0,sign,plate_uv,.0053,.004,True)
        for y in (7.742,8.872,10.963):
            rect=((y-.102,.711),(y+.102,.72),(y+.097,.866),(y-.103,.853))
            skin_edge(hatches,"grey",0,sign,rect,.006,.0025,True)
        vent=((11.024,.237),(11.182,.252),(11.178,.501),(11.029,.487))
        skin_fill(inserts,"shadow",1,sign,vent,.003)
        skin_edge(inserts,"grey",1,sign,vent,.009,.004,True)
        for q in line(.29,.465,8):
            skin_edge(inserts,"groove",1,sign,((11.045,q),(11.161,q+.009)),.007,.0048)
        # Wing glove service plate, painted top louvres and bright latch keys.
        glove=((10.258,.733),(10.466,.949),(11.965,.983),(11.654,.67),(11.267,.713))
        skin_edge(hatches,"service",1,sign,glove,.005,.003,True)
        chamfer=((10.716,.952),(11.982,.625),(12.243,.626),
                 (12.572,.924),(12.342,.991),(11.094,.987))
        skin_fill(hatches,"lip",1,sign,chamfer,.004,13)
        skin_edge(hatches,"satin",1,sign,chamfer,.0063,.0046,True)
        for v,s in ((.711,11.749),(.713,12.453),(.72,13.449)):
            skin_edge(hatches,"grey",1,sign,((s-.141,v),(s-.081,v+.067),(s+.137,v+.057)),.005,.002)
        for s in (12.731,13.862,16.224,17.773):
            p=((s,.055),(s+.06,.121),(s+.086,.31),(s+.091,.572),(s+.075,.801),(s+.028,.986))
            skin_edge(hatches,"service",0,sign,p,.0056,.0021)
            stud_line(hatches,0,sign,[(y+.024,u)for y,u in p],.092,.0044,"harness")
        access_notches(hatches,sign,0,14.416,.895,6,.134)
        access_notches(hatches,sign,0,17.773,.891,6,.125)
        for s in (14.405,17.048):
            v=.326 if s<15 else .7185
            opening=((s-.102,v-.067),(s+.095,v-.062),(s+.119,v+.059),(s-.084,v+.069))
            skin_fill(inserts,"shadow",0,sign,opening,.0029)
            for u in line(v-.049,v+.046,6):
                skin_edge(inserts,"groove",0,sign,((s-.087,u),(s+.086,u)),.0059,.0045)
            for j in range(2):
                a=s-.129+j*.255
                skin_edge(inserts,"grey",0,sign,((a,v-.087),(a,v+.084)),.0052,.003)
        # Heat shields and marks on the curved upper nacelles.
        for y,u,r in ((16.151,.348,.056),(17.291,.464,.044),(18.51,.605,.047)):
            oval=[(y+r*math.cos(t),u+r*.375*math.sin(t))for t in line(0.,TAU,25)[:-1]]
            skin_fill(hatches,"service",0,sign,oval,.0035)
            skin_edge(hatches,"grey",0,sign,oval,.0056,.0043,True)
        for y in (18.285,18.782):
            skin_edge(hatches,"service",0,sign,((y,.018),(y,.972)),.0087,.0021,False,.013)
            stud_line(hatches,0,sign,((y-.029,.061),(y-.029,.944)),.068,.005,"steel")
        for u in (.196,.736):
            path=((16.912,u),(17.453,u+.051),(18.265,u+.055),(18.789,u+.049))
            skin_edge(hatches,"grey",0,sign,path,.0045,.0024)
        # Fillets along the outer spars and transition to the small aft bodies.
        for y in (15.133,16.394,17.779,18.82):
            skin_edge(hatches,"service",1,sign,((y,.018),(y+.073,.591),(y+.082,.974)),.0061,.0024)
        # A dark, non-functional service blister on the spine.
        p=[(15.142,.01),(15.216,.099),(15.914,.116),(16.218,.051),(16.23,.01)]
        skin_edge(hatches,"shadow",0,sign,p,.007,.0024)
    # A conformal cover follows the falling spine and ends before the split.
    fair=[]
    for y in line(15.219,16.059,42):
        r=.174*(math.sin(PI*(y-15.215)/.851)**.714)
        fair.append([mid_surface(y,0,abs(t)*r/1.54,1 if t>=0 else -1,.001+.296*r*(1-t*t))
                     for t in line(-1.,1.,28)])
    grid(inserts,"service",fair)
    for y in (15.434,15.659,15.848):
        g=mid_surface(y,0,.0)
        r=.174*(math.sin(PI*(y-15.215)/.851)**.714)
        rod(inserts,"grey",(0.,y,g[2]+.043),(0.,y,g[2]+r*.296+.003),.017,17,.001)
    flush(hatches)
    flush(inserts)


def ventral_skin(root):
    skin=batch(root,"belly_panels")
    feet=batch(root,"belly_fairings")
    for sign in (-1,1):
        # Closed ventral skin. Only the panel impressions are represented.
        panel1=((7.563,.93),(7.674,.797),(7.571,.65),(7.694,.483),
                (7.576,.339),(7.692,.207),(7.631,.086),(7.728,.054),
                (12.275,.034),(12.416,.13),(12.306,.271),(12.469,.425),
                (12.334,.57),(12.47,.726),(12.332,.875),(12.47,.98))
        skin_edge(skin,"shadow",6,sign,panel1,.011,.0023,False,.026)
        for v in (.422,.854):
            skin_edge(skin,"service",6,sign,((7.784,v),(12.202,v)),.005,.0023)
        for a,b in ((7.238,7.518),(12.667,13.326),(13.726,13.885)):
            skin_edge(skin,"service",6,sign,((a,.056),(b,.963)),.0062,.0023)
        for s in (7.749,12.202,13.206,15.151):
            path=((s,.104),(s,.66),(s+.076,.89))
            skin_edge(skin,"service",5,sign,path,.0051,.0023)
            stud_line(skin,5,sign,[(y+.018,u)for y,u in path],.05,.004)
        for a,b in ((7.624,9.361),(9.544,11.335),(11.513,12.303)):
            uv=((a,.153),(a+.067,.059),(b-.05,.074),(b,.174),(b,.669),(b-.107,.828),(a+.041,.831),(a,.69))
            skin_edge(skin,"grey",5,sign,uv,.0067,.0024,True)
        fore=((2.936,.12),(3.072,.056),(4.702,.061),(4.755,.246),(4.756,.967))
        skin_edge(skin,"grey",-4,sign,fore,.0043,.002)
        for y in (3.013,4.635):
            stud_line(skin,-3,sign,((y,.103),(y,.898)),.045,.0044)
        for y in (7.455,8.641,10.928,11.566,14.184):
            s=y+.013*sign
            oval=[(s+.072*math.cos(t),.5+.133*math.sin(t)) for t in line(0.,TAU,22)[:-1]]
            skin_fill(skin,"service",4,sign,oval,.0025)
            skin_edge(skin,"grey",4,sign,oval,.0045,.0033,True)
        for y in (16.721,18.292,18.738):
            path=((y,.015),(y,.246),(y-.035,.441),(y,.62),(y+.016,.981))
            skin_edge(skin,"grey",5,sign,path,.0054,.0029)
            path=((y+.016,.015),(y,.54),(y,.963))
            skin_edge(skin,"grey",6,sign,path,.0054,.0028)
        # Two shallow housings alongside the fixed fairings.
        x,y,z=mid_surface(15.646,5,.613,sign)
        spindle(feet,"service",(x,y,z),.458,.061,.632,22,24)
        q=mid_surface(6.832,5,.28,sign)
        spindle(feet,"belly",q,.218,.048,.721,18,17)
        for i in range(2):
            n=skin_frame(6,sign,(14.473,.821-.11*i))
            p=skin_uv(6,sign,(14.473,.821-.11*i))
            rod(feet,"grey",p-n*.004,p+n*.012,.035,21,.003)
            rod(feet,"groove",p+n*.011,p+n*.015,.017,15,.001)
    skin_edge(skin,"grey",6,1,((7.153,1.),(7.624,1.),(12.47,1.),(16.002,1.)),.009,.003)
    flush(skin)
    flush(feet)


def exterior_detail(root):
    chin(root)
    nose_skin(root)
    cheek_panels(root)
    dorsal_detail(root)
    ventral_skin(root)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # 62103. Keep the painted islands continuous across the canards and wing.
    # Metallic and coating values describe only the colour in daylight.
    apply_finishes(root, [
        layer("dorsal", "satin", .33, .552, .36, pitch=2.17),
        layer("pewter", "satin", .26, .564, .32),
        layer("belly grey", "satin", .21, .654, .31),
        layer("satin service", "satin", .27, .578, .29),
        layer("radome", "satin", .065, .68, .26, colour="54606a"),
        layer("lip", "paint", .15, .453, .31, colour="b4bec3"),
        layer("outline scarlet ochre", "trim", .045, .55),
        layer("canopy", "glass", .39, .077, coat=(.68,.057), colour="725564"),
        layer("hud", "glass", .31, .083, coat=(.39,.061)),
        layer("seal groove", "trim", .015, .72),
        layer("seat cloth", "weave", .006, .903, .55),
        layer("belt harness", "weave", .032, .756, .52, pitch=.046),
        layer("ceramic", "paint", .062, .423, .26, coat=(.21,.217)),
        layer("fastener steel alloy", "alloy", .86, .426, .43, pitch=.48),
        layer("brushed", "alloy", .91, .375, .55),
        layer("gunmetal", "alloy", .77, .512, .39),
        layer("piston", "chrome", .97, .128),
        layer("heat", "temper", .87, .462, .61, colour="918077", pitch=.69),
        layer("oxide", "temper", .79, .527, .64, colour="695e60", pitch=.7),
        layer("tungsten", "alloy", .82, .51, .52, colour="575457"),
        layer("inside burnt", "temper", .58, .719, .7, pitch=.77),
        layer("rubber", "rubber", 0., .87, .71, colour="292a2b"),
        layer("contact", "rubber", 0., .746, .8, colour="323336"),
    ])
