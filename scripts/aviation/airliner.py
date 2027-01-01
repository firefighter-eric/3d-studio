def pigment(key):
    if key not in materials:
        record = PAINT[key]
        rgb, metal, rough = record[:3]
        colour = [int(rgb[i:i+2],16)/255. for i in (0,2,4)]
        linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in colour]
        mat = bpy.data.materials.new(key)
        mat.diffuse_color = (*linear, 1.0)
        mat.metallic = metal
        mat.roughness = rough
        mat.use_nodes = True
        p = mat.node_tree.nodes.get("Principled BSDF")
        p.inputs["Base Color"].default_value = mat.diffuse_color
        p.inputs["Metallic"].default_value = metal
        p.inputs["Roughness"].default_value = rough
        if len(record) > 3:
            p.inputs["Coat Weight"].default_value = record[3]
            p.inputs["Coat Roughness"].default_value = rough * .63
        if len(record) > 4:
            p.inputs["Emission Color"].default_value = mat.diffuse_color
            p.inputs["Emission Strength"].default_value = record[4]
        mat.use_backface_culling = True
        materials[key] = mat
    return materials[key]


def link(parent, part, data=None, pos=(0,0,0)):
    obj = bpy.data.objects.new(part, data)
    scene.collection.objects.link(obj)
    obj["part"] = part
    obj.parent = parent
    obj.location = pos
    return obj


def pivot(parent, part, pos, motion, axis, degrees, travel=None):
    obj = link(parent, part, None, pos)
    obj["motion"] = motion
    obj["axis"] = list(mathutils.Vector(axis).normalized())
    obj["degrees"] = float(degrees)
    if travel:
        obj["travel"] = list(travel)
    return obj


def blank():
    # Vertices, faces, material keys per face, flat face indices.
    return ([], [], [], [])


def finish(parent, part, b, pos=(0,0,0)):
    verts, faces, names, flat = b
    m = bpy.data.meshes.new(part)
    m.from_pydata(verts, [], faces)
    slots = {}
    for key in names:
        if key not in slots:
            slots[key] = len(slots)
            m.materials.append(pigment(key))
    m.polygons.foreach_set("material_index", [slots[k] for k in names])
    smooth = [True] * len(faces)
    for i in flat:
        smooth[i] = False
    m.polygons.foreach_set("use_smooth", smooth)
    m.update()
    return link(parent, part, m, pos)


def surface(b, mat, rows, wrap=True, flip=False, caps=False, flat=False):
    # Row direction crossed with column direction is the outside normal.
    v, f, keys, edges = b
    s, j, n = len(v), len(f), len(rows[0])
    for row in rows:
        v.extend(row)
    for r in range(len(rows)-1):
        i = s + r*n
        for a in range(n if wrap else n-1):
            h = i+a
            k = i+(a+1)%n
            f.append((h,k,k+n,h+n) if flip else (h,h+n,k+n,k))
    if caps:
        for offset, reverse in [(s, flip), (s+n*(len(rows)-1), not flip)]:
            ring = list(range(offset,offset+n))
            f.append(ring[::-1] if reverse else ring)
            edges.append(len(f)-1)
    keys.extend([mat]*(len(f)-j))
    if flat:
        edges.extend(range(j,len(f)))


def polygon(b, mat, coords, flip=False):
    s = len(b[0])
    b[0].extend(coords)
    b[3].append(len(b[1]))
    f = list(range(s,s+len(coords)))
    b[1].append(f[::-1] if flip else f)
    b[2].append(mat)


def ring_angles(n):
    return [(math.cos(i*math.tau/n),math.sin(i*math.tau/n)) for i in range(n)]


def stroke(b, mat, points, radius, n=8, closed=False, caps=True):
    # A continuous parallel-transport frame keeps small pipes, window seals
    # and rounded door corners smooth even on a compound curve.
    p = [mathutils.Vector(v) for v in points]
    if closed:
        p.append(p[0])
    u = None
    rows = []
    disk = ring_angles(n)
    for i,c in enumerate(p):
        a = p[i-1] if i else p[-2] if closed else c
        z = p[i+1] if i<len(p)-1 else p[1] if closed else c
        d = ((z-c).normalized() + (c-a).normalized()).normalized()
        if u is None:
            u = d.orthogonal().normalized()
        else:
            u = (u-d*u.dot(d)).normalized()
        v = u.cross(d)
        rad = radius[i] if isinstance(radius,list) else radius
        rows.append([c+u*(rad*x)+v*(rad*y) for x,y in disk])
    surface(b, mat, rows, caps=caps and not closed)


def oval(b, mat, centre, radii, n=24, levels=12):
    x,y,z = centre
    a,r,h = radii
    disk = ring_angles(n)
    rows = []
    for j in range(levels+1):
        t = (j/levels-.5)*(math.pi-.016)
        rows.append([(x+a*u*math.cos(t), y+r*math.sin(t), z+h*v*math.cos(t)) for u,v in disk])
    surface(b, mat, rows, caps=True)


def rounded(cx, cy, width, height, rx, ry, corners=6, sides=1):
    # Counterclockwise. All four sides may have curvature after projection.
    p = []
    for i,(a,b) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        x, y = cx+a*(width*.5-rx), cy+b*(height*.5-ry)
        for j in range(corners+1):
            t = (i+j/corners)*math.pi*.5
            p.append((x+rx*math.cos(t),y+ry*math.sin(t)))
        x,y = p[-1]
        for j in range(1,sides):
            if i%2:
                p.append((x,y-b*(height-ry*2)*j/sides))
            else:
                p.append((x-a*(width-rx*2)*j/sides,y))
    return p


def profile(table, x):
    # Monotone piecewise cubic Hermite interpolation of measured stations.
    # Slope limiting keeps the crown and pinch points free from overshoot.
    if x<=table[0][0]:
        return table[0][1:]
    if x>=table[-1][0]:
        return table[-1][1:]
    index = 0
    while table[index+1][0] < x:
        index += 1
    a,b = table[index:index+2]
    h = b[0]-a[0]
    f = (x-a[0])/h
    c,p,q = table[max(index-1,0)], table[min(index+2,len(table)-1)], []
    for i in range(1,len(a)):
        m = (b[i]-a[i])/h
        u = (a[i]-c[i])/(a[0]-c[0]) if c!=a else m
        w = (p[i]-b[i])/(p[0]-b[0]) if p!=b else m
        g = 2*m*u/(m+u) if m*u>0 else 0
        k = 2*m*w/(m+w) if m*w>0 else 0
        q.append(a[i]+f*(h*g+f*(h*(3*m-2*g-k)+f*h*(g+k-2*m))))
    return q


def bezier(points, count):
    # Piecewise cubic Beziers in two or three dimensions.
    path = []
    for k in range(0,len(points)-1,3):
        for i in range(count):
            t = i/count
            u = 1-t
            w = (u**3,3*u*u*t,3*u*t*t,t**3)
            path.append(tuple(sum(w[j]*points[k+j][h] for j in range(4)) for h in range(len(points[0]))))
    return path+[points[-1]]

def skin(d, s, angle, off=0):
    r, base, roof, drop = fus(s)
    c,v = cos(angle), sin(angle)
    z = (base+roof)*.5 + ((roof-base)*.5+off)*v - drop*c*c
    return (d*(r+off)*c, s-MID, z)


def theta_at(s,z):
    r,b,a,k = fus(s)
    y = z-(b+a)*.5+k
    h = (a-b)*.5
    # Solve the quadratic in sin(theta) by the root continuous at k=0.
    v = (2*y)/(h+sqrt(max(0,h*h+4*k*y)))
    return math.asin(max(-1,min(1,v)))


def cabin(d,s,z,off=0):
    return skin(d,s,theta_at(s,z),off)


def band_cut(path, s):
    active = []
    for i,(x,t) in enumerate(path):
        u,v = path[i-1]
        if (x<=s<u) or (u<=s<x):
            active.append(radians(t+(s-x)/(u-x)*(v-t)))
    return sorted(active)


def body_shell(parent, paths):
    # Front windows are through openings. The narrow opaque overlap beneath
    # the metal gasket spans one small cell, leaving the whole glass area open.
    b = blank()
    rings = []
    for start,end,n in BODY_ROWS:
        rings += [start+(end-start)*i/n for i in range(n)]
    rings.append(LENGTH)
    angles = [-pi*.5+pi*i/208 for i in range(209)]
    for d in (1,-1):
        for j,s in enumerate(rings):
            b[0].extend(skin(d,s,t) for t in angles)
            if not j:
                continue
            mid = (s+rings[j-1])*.5
            holes = []
            if paths and mid < GLASS_END:
                for path in paths:
                    cut = band_cut(path,mid)
                    if len(cut)==2:
                        holes.append(cut)
            first = len(b[0])-2*len(angles)
            for i,angle in enumerate(angles[:-1]):
                t = (angle+angles[i+1])*.5
                if holes and any(lo<=t<=hi for lo,hi in holes):
                    continue
                p = first+i
                q = p+len(angles)
                b[1].append((p,q,q+1,p+1) if d>0 else (p,p+1,q+1,q))
                b[2].append(body_panel(mid,t))
    finish(parent,"fuselage",b)
    trim = blank()
    line = []
    for d in (1,-1):
        for i in range(200):
            t = d*pi*(i/200-.5)
            line.append(skin(d,nose_join(t),t,.0005))
    stroke(trim,"Seam",line,.005,10,True)
    stroke(trim,"Edge",[(p[0],p[1]+.012,p[2]) for p in line],.0036,8,True)
    for s,rad,style in PRESSURE_JOINTS:
        path = [skin(1,s,tau*i/256,.001) for i in range(256)]
        stroke(trim,style,path,rad,8,True)
    finish(parent,"pressure-joins",trim)


def canopy(parent,paths):
    b = blank()
    trim = blank()
    for d in (1,-1):
        for j,path in enumerate(paths):
            s0 = sum(p[0] for p in path)/len(path)
            angle = sum(p[1] for p in path)/len(path)
            # Radially lofted laminated panes with a recessed perimeter, black
            # seal, stainless surround, second seal and two rows of fasteners.
            section = [(.004,-.002),(.12,-.001),(.25,.0005),(.4,.001),(.55,.0015),
                       (.7,.002),(.81,.003),(.89,.004),(.936,.005),(.948,.007),
                       (.96,.011),(.985,.012),(1,.014),(1.011,.016),(1.026,.015),
                       (1.067,.012),(1.076,.009),(1.09,.002),(1.095,-.005)]
            loft = []
            for scale,depth in section:
                ring = []
                for s,t in path:
                    u = s0+(s-s0)*scale
                    ring.append(skin(d,u,radians(angle+(t-angle)*scale),depth))
                loft.append(ring)
            surface(b,"Cockpit" if j==0 else "Heat",loft[:9],flip=d<0)
            polygon(b,"Cockpit" if j==0 else "Heat",loft[0],d<0)
            surface(trim,"Gasket",loft[8:12],flip=d<0)
            surface(trim,"Mullion",loft[11:16],flip=d<0)
            surface(trim,"Edge",loft[15:17],flip=d<0)
            surface(trim,"Seam",loft[16:],flip=d<0)
            for i in (10,16):
                stroke(trim,"Gasket" if i==10 else "Seam",loft[i],.0045,7,True)
            # Paired rows with equal pitch along the arclength of the rim.
            for width in (1.007,1.05):
                last = None
                for s,t in path:
                    p = Vector(skin(d,s0+(s-s0)*width,radians(angle+(t-angle)*width),.0175))
                    if last is None or (p-last).length>.038:
                        oval(trim,"Steel",p,(.0054,.0054,.0054),10,5)
                        last = p
    finish(parent,"windshield",b)
    finish(parent,"flightdeck-gaskets",trim)


def bin_panel(b,d,mat,outline,off):
    # Centre-out triangulation on a compound surface. Extra rings give wide
    # lettering or a service hatch the same curvature as the skin beneath it.
    x0 = sum(u for u,v in outline)/len(outline)
    z0 = sum(v for u,v in outline)/len(outline)
    rows = []
    n = max(2,1+int(max(abs(v-z0) for u,v in outline)/.05))
    for j in range(n+1):
        f = max(.01,j/n)
        rows.append([cabin(d,x0+(u-x0)*f,z0+(v-z0)*f,off) for u,v in outline])
    surface(b,mat,rows,flip=d<0)
    fan_cap(b,mat,rows[0],d<0)


def seam_line(b,d,mat,line,r,off=.003,end=True,n=8):
    stroke(b,mat,[cabin(d,x,z,off) for x,z in line],r,n,end)


def cabin_window(d,parent,slots):
    for start,z,kind in slots:
        b = blank()
        section = [
            (.167,.206,-.004),(.165,.205,.004),(.163,.202,.012),
            (.155,.195,.017),(.15,.19,.016),(.147,.188,.014),
            (.141,.18,.012),(.138,.177,.008),(.134,.174,.006),
        ]
        rows = []
        for x,h,depth in section:
            x,h = x*.871,h*.939
            p = rounded(start,z,x*2,h*2,x*.87,h*.59,10,3)
            rows.append([cabin(d,s,k,depth) for s,k in p])
        surface(b,"Score",rows[:3],flip=d>0)
        surface(b,"Edge",rows[2:5],flip=d>0)
        surface(b,"Gasket",rows[4:8],flip=d>0)
        surface(b,"Ink",rows[7:],flip=d>0)
        for k in (.85,.60,.35,.08):
            p = rounded(start,z,.2334*k,.3268*k,.101*k,.097*k,10,3)
            rows.append([cabin(d,s,h,.006+.006*(1-k*k)) for s,h in p])
        surface(b,kind,rows[8:],flip=d>0)
        fan_cap(b,kind,rows[-1],d<0)
        finish(parent,"cabin-pane",b)

def section(k,x):
    if k not in workshop:
        workshop[k] = lifting_stations(k)
        workshop[k+"-rows"] = {}
    cache = workshop[k+"-rows"]
    if x not in cache:
        cache[x] = hinge_station(k,x,profile(workshop[k],x))
    return cache[x]


def foil(k,d,x,u,face=0,lift=0):
    # Airfoil section given as leading/trailing stations, nose & tail datum,
    # maximum depth, camber, trailing-edge radius and span of the moving surface.
    a,b,z0,z1,depth,camber,lip,hinge = section(k,x)
    c = z0+(z1-z0)*u + 4*camber*u*(1-u)
    f = 1.4845*sqrt(max(0,u))-.63*u-1.758*u*u+1.4215*u**3-.518*u**4
    h = c+(f*depth+lip*u**3)*face+lift
    y = a+(b-a)*u-MID
    return (d*h,y,x) if k=="fin" else (d*x,y,h)


def offset_path(rows,origin):
    v = Vector(origin)
    return [[Vector(p)-v for p in row] for row in rows]


def wing_piece(parent,part,k,d,X,cut,materials_span,motion=None):
    # The pressure side and suction side meet on a rounded nose, with a
    # finite edge at the rear. Control surfaces have their own end ribs.
    movable = cut=="control"
    v = blank()
    rows = []
    pivot_pos = (0,0,0)
    if movable:
        u0 = max(0,min(1,section(k,X[0])[-1]))
        u1 = max(0,min(1,section(k,X[-1])[-1]))
        pivot_pos = foil(k,d,X[0],u0)
        axis = Vector(foil(k,d,X[-1],u1))-Vector(pivot_pos)
        key,degrees,travel = motion
        parent = pivot(parent,key+"-axis",pivot_pos,key,axis,degrees,travel)
    for x in X:
        a,b,z,h,depth,camber,lip,split = section(k,x)
        start = split+.006/(b-a) if movable else 0
        end = split-.005/(b-a) if cut=="fixed" else 1
        n = 28 if movable else 69
        row = []
        for j in range(n+1):
            u = start + (end-start)*(.5-.5*cos(pi*j/n))
            row.append(foil(k,d,x,u,1))
        tail = [foil(k,d,x,end,-1)]
        for j in range(1,n+1 if movable else n):
            u = end-(end-start)*(.5-.5*cos(pi*j/n))
            tail.append(foil(k,d,x,u,-1))
        rows.append(row+tail+[row[0]])
    if movable:
        rows = offset_path(rows,pivot_pos)
    flip = d<0 if k!="fin" else d>0
    skin_mat,leading,lower = materials_span
    n = 28 if movable else 69
    margin = 0 if movable else 9
    stops = ((0,margin,leading),(margin,n,skin_mat),(n,n+1,"Edge"),
             (n+1,n*2+2-margin,lower),(n*2+2-margin,n*2+2,leading))
    # Keep the airfoil smooth through the material boundaries.
    surface(v,skin_mat,rows,False,flip)
    for i in range(len(rows)-1):
        for l,r,name in stops:
            for j in range(l,min(r,len(rows[0])-1)):
                v[2][i*(len(rows[0])-1)+j] = name
    polygon(v,"Seam" if movable else skin_mat,rows[0][:-1],flip)
    polygon(v,"Edge",rows[-1][:-1],not flip)
    finish(parent,part,v)
    return parent


def spacing(a,b,n):
    return [a+(b-a)*i/n for i in range(n+1)]


def chord(k,x,y):
    a,b = section(k,x)[:2]
    return min(1,max(0,(y-a)/(b-a)))


def panel_stroke(b,mat,k,d,coords,r=.006,f=1,closed=False,off=.002):
    path = [foil(k,d,x,u,f,off*f) for x,u in coords]
    stroke(b,mat,path,r,7,closed)


def line_between(k,a,b,u,v,n):
    return [(x,chord(k,x,u+(x-a)/(b-a)*(v-u))) for x in spacing(a,b,n)]


def pod(b,mat,table,n=56,rows=36):
    # Streamwise fairing sections in aircraft stations.
    disk = ring_angles(n)
    grid = []
    for y in spacing(table[0][0],table[-1][0],rows):
        x,z,r,h = profile(table,y)
        grid.append([(x+r*u,y-MID,z+h*w) for u,w in disk])
    surface(b,mat,grid,caps=True)

def turn(b,mat,section_table,n=96,cap=False):
    # Revolve a local axial section around Blender +Y.
    disk = ring_angles(n)
    rows = [[(c*r,y,t*r) for c,t in disk] for y,r in section_table]
    surface(b,mat,rows,caps=cap)


def spinner(b,radius):
    cone = []
    path = []
    for i in range(47):
        u = .004+.996*i/46
        r = radius*(.228*u)
        y = radius*(-.475+.432*u**1.51)
        cone.append((y,r))
    turn(b,"Spinner",cone,96,True)
    for j in range(131):
        t = j/130
        u = .012+.972*t
        p = -1.226*tau*t-.545
        half = (.057+.038*sin(pi*t))*(1-.96*t**8)
        ring = []
        for j in range(5):
            f = (j/2-1)*half
            v = u-f*min(1,t*12+.037)
            rr = radius*(.228*v+.002)
            y = -.475+.432*v**1.51
            ring.append((rr*cos(p),radius*(y-.002),rr*sin(p)))
        path.append(ring)
    surface(b,"Porcelain",path,False,flip=True)
    turn(b,"Carbon",[(-radius*.047,radius*.224),(-radius*.03,radius*.237),
                     (-radius*.02,radius*.244),(.442*radius,.247*radius)])
    for u in (.004,.021):
        turn(b,"Steel",[(-u*radius,radius*.245),((-u+.005)*radius,radius*.248)])


def impeller(blades,R,sweep):
    blade = blank()
    rows = []
    n = 18
    for t in spacing(0,1,38):
        r = .241+.759*t
        edge = (.088*sin(tau*t-2)+.084*t*t-.257*t)*sweep
        span = (tau/blades)*(.379+.946*t-.347*t*t)
        length = .396-.128*t+.03*cos(t*pi)
        chord = []
        for j in range(n*2):
            u = .5-.5*cos(j*pi/n)
            bow = .033*(1-u)*sin(t*pi*1.54)+.14*t**5
            y = u*length+bow-.065-.064*t
            h = (.023-.014*t)*sin(j*pi/n)*(1.36-.73*u)
            theta = edge+span*(u+.371*sin(pi*u)) + h/r
            chord.append((r*R*cos(theta),y*R,r*R*sin(theta)))
        rows.append(chord)
    surface(blade,"Carbon",rows,caps=True)
    for i in range(len(rows)-1):
        for j in (0,1,2,n*2-1,n*2-2,n*2-3):
            blade[2][i*2*n+j] = "Silver" if j in (0,1,n*2-1) else "Titanium"
    return blade


def stator(radius, count, depth, shroud=0.):
    b = blank()
    for j in range(count):
        t = j*tau/count
        rows = []
        for u in spacing(0,1,8):
            r = (.42+.596*u)*radius
            q = t+.118*u
            rows.append([(r*cos(q+.057*x+.014*z),(.066*x+depth)*radius,
                          r*sin(q+.057*x+.014*z)) for x,z in ring_angles(10)])
        surface(b,"Steel",rows,flip=True,caps=True)
    turn(b,"Dark",[(depth*radius+.09,.38*radius),(depth*radius+.12,1.004*radius)],80)
    if shroud:
        # Rear face of the guide-vane support. The annular backing is
        # also visible looking forward from the bypass outlet.
        front=depth*radius
        inner,outer=.38*radius,1.004*radius
        lip=front+.12
        turn(b,"Dark",[(lip,outer),(lip+.71*shroud,outer),
                       (lip+shroud,outer-.28*shroud),
                       (front+.09+shroud,inner+.28*shroud),
                       (front+.09+.71*shroud,inner),(front+.09,inner)],80)
        # Shallow reinforcing ribs across the aft face follow its taper.
        for j in range(count):
            rows=[]
            for t in (.17,.25,.61,.92,.97):
                r=inner+t*(outer-inner)
                a=tau*j/count+.088*t
                y=front+.09+.03*t+shroud
                section=[(-.60,-.24),(-.46,.63),(-.31,.79),
                         (.31,.79),(.46,.63),(.60,-.24)]
                rows.append([(r*cos(a)-u*shroud*sin(a),y+v*shroud,
                              r*sin(a)+u*shroud*cos(a)) for u,v in section])
            surface(b,"Steel",rows,flip=True,caps=True)
    return b


def fan_set(parent,xyz,blades,r,sweep=1,speed=158,shroud=0.):
    centre = pivot(parent,"fan-hub",xyz,"fan",(0.,1.,0.),speed)
    family = "fan-"+str(blades)+"-"+str(r)+"-"+str(shroud)
    if family not in workshop:
        cone = blank()
        spinner(cone,r)
        cap = finish(centre,"spinner",cone)
        b = finish(centre,"fan-blade",impeller(blades,r,sweep))
        guide = finish(parent,"outlet-guide",stator(r,blades*2,.49,shroud),xyz)
        workshop[family] = (cap.data,b.data,guide.data)
    else:
        cap_mesh,blade_mesh,guide_mesh = workshop[family]
        link(centre,"spinner",cap_mesh)
        b = link(centre,"fan-blade",blade_mesh)
        link(parent,"outlet-guide",guide_mesh,xyz)
    for j in range(1,blades):
        o = link(centre,"fan-blade",b.data)
        o.rotation_euler[1] = tau*j/blades
    return centre


def rear_duct(b,table,materials_seq,n=112):
    disk = ring_angles(n)
    rows = [[(c*r,y,t*r) for c,t in disk] for y,r in table]
    index = len(b[2])
    surface(b,materials_seq[0],rows)
    for j,k in enumerate(materials_seq):
        start = index+j*n
        b[2][start:start+n] = [k]*n


def rim(b,mat,table,n=72):
    disk = ring_angles(n)
    rows = []
    for x,r in table:
        row = []
        for c,s in disk:
            row.append((x,r*s,r*c))
        rows.append(row)
    surface(b,mat,rows)


def tyre(b,width,R,bore,h,grooves):
    w = width/2
    cheek = [(.63,bore/R-.023),(.766,bore/R),(.816,bore/R+.021),
             (.892,bore/R+.043),(.956,.595),(.992,.667),(1,.734),(.987,.811),
             (.948,.871),(.894,.913),(.823,.947),(.746,.969),(.677,.979)]
    profile_out = [(-x*w,r*R) for x,r in cheek]
    profile_out += [(-w*.596,R*.984)]
    # Recess the channels into the crown. Flatten only the tire contact,
    # keeping the root of each groove just clear of the ground.
    for i in range(grooves):
        if i*2==grooves:
            profile_out.append((0,R))
        x = ((i+.5)/grooves-.5)*1.187
        for u,q in [(-.074,0),(-.062,.0015),(-.044,.009),(-.032,.029),
                    (-.021,.034),(.021,.034),(.032,.029),(.044,.009),
                    (.062,.0015),(.074,0)]:
            a = x+u
            profile_out.append((a*w,R*(1-.036*a*a-q)))
    profile_out += [(w*.596,R*.984)]+[(x*w,r*R) for x,r in reversed(cheek)]
    disk = ring_angles(136)
    rows = []
    for x,r in profile_out:
        row = []
        for c,s in disk:
            # Only the tread and outer shoulder compress. On the inner
            # sidewall an unloaded groove offset would cover the wheel hub.
            side = min(1,max(0,(r/R-.745)/.165))
            relief = max(0,R*(.983-.018*(x/w)**2)-r)*side*side*(3-2*side)
            row.append((x,r*s,max(-h+relief,r*c)))
        rows.append(row)
    start = len(b[2])
    surface(b,"Rubber",rows)
    for j in range(len(rows)-1):
        if 13<=j<=len(rows)-15:
            kind = "Tread" if min(profile_out[j][1],profile_out[j+1][1])>R*.975 else "Grease"
            b[2][start+136*j:start+136*(j+1)] = [kind]*136
    first_sidewall = len(b[0])
    for edge in (-1,1):
        for x0,r0 in ((.956,.593),(.993,.665),(.978,.834),(.936,.887)):
            loop = [(edge*w*(x0+.002 if x0<.988 else .989),r0*R*s,r0*R*c) for c,s in ring_angles(112)]
            stroke(b,"Letter",loop,.004*R,6,True)
    # Raised tire legends and small radial index marks.
    for i in range(80):
        t = i*tau/80
        if i%20 in (0,1,2,15,16,17,18,19):
            pts = [(w*.983,R*u*sin(t),R*u*cos(t)) for u in (.794,.842)]
            stroke(b,"Letter",pts,.0044*R,5)
    for index in range(first_sidewall,len(b[0])):
        x,y,z = b[0][index]
        if z<-.93*h:
            b[0][index] = (x,y,-.93*h+.16*(z+.93*h))


def casting(b,width,bore,vents,main,axle=0.):
    w = width/2
    r = bore
    lip = [(-1.03,.84),(-1.02,.972),(-.94,1.024),(-.86,1.045),(-.79,1.04),(-.744,.995),
           (.728,.996),(.769,1.057),(.806,1.077),(.846,1.066),(.863,1.016),
           (.812,.973),(.791,.929),(.717,.918),(.542,.852),(.483,.787),
           (.511,.643),(.578,.485),(.646,.431),(.673,.031),(.65,.001)]
    rim(b,"Hub",[(k*w,a*r) for k,a in lip],96)
    if axle:
        # Dished inboard casting and the raised inner bearing on an
        # unbraked nose wheel. Match the axle and the original bead seat.
        inner=[(-1.048*w,.93*axle),(-1.048*w,axle+.009),
               (-1.033*w,axle+.013),(-.912*w,axle+.015),
               (-.864*w,.618*r),(-.848*w,.712*r),(-.903*w,.766*r),
               (-1.015*w,.809*r),(-1.03*w,.84*r)]
        rim(b,"Hub",inner,96)
        rim(b,"Steel",[(-1.049*w,axle),(-1.069*w,axle+.004),
                       (-1.069*w,axle+.008),(-1.047*w,axle+.011)],96)
        for j in range(vents):
            t=(j+.5)*tau/vents
            y,z=.663*r*sin(t),.663*r*cos(t)
            ram(b,"Titanium",(-.84*w,y,z),(-.916*w,y,z),.034*r,.034*r,8)
            ram(b,"Silver",(-.915*w,y,z),(-.928*w,y,z),.023*r,.021*r,8)
    for k in (-1,1):
        rim(b,"Silver",[(k*w*.799,r*1.078),(k*w*.819,r*1.078)])
    bell = [(.657,.418),(.706,.41),(.747,.32),(.76,.264),(.985,.226),
            (.989,.192),(.995,.111),(.996,.005)]
    rim(b,"Steel",[(k*w,a*r) for k,a in bell])
    rim(b,"Carbon",[(.84*w,.26*r),(.91*w,.265*r),(.96*w,.252*r),(.978*w,.226*r)])
    if main:
        stack = [(-1.572,.03),(-1.57,.51),(-1.523,.624),(-1.43,.782),(-1.38,.81),
                 (-1.22,.815),(-1.104,.806),(-.976,.836)]
        rim(b,"Brake",[(x*w,y*r) for x,y in stack])
        for j in range(6):
            x = -1.37+.057*j
            rim(b,"Steel",[(x*w,.804*r),((x+.011)*w,.845*r),((x+.028)*w,.853*r),((x+.039)*w,.80*r)],64)
    for j in range(vents):
        t = tau*j/vents
        a = t+pi/vents
        p = [r*sin(t),r*cos(t)]
        u,v = r*sin(a),r*cos(a)
        if main:
            oval(b,"Dark",(.455*w,p[0]*.7,p[1]*.7),(.063*w,.126*r,.126*r),18,8)
            for x in (1.443,1.201):
                stroke(b,"Titanium",[(-w*x,p[0]*.782,p[1]*.782),(-w*(x-.172),p[0]*.782,p[1]*.782)],.079*r,10)
        stroke(b,"Amber" if j==0 else "Titanium",[(k*w,.687*u,.687*v) for k in (.459,.568)],r*.066,6)
        stroke(b,"Silver",[(k*w,.687*u,.687*v) for k in (.56,.605)],r*.045,12)
        for rr,depth in ((.35,.826),(.869,.691)):
            stroke(b,"Steel",[(k*w,rr*u,rr*v) for k in (depth-.19,depth)],.04*r,8)
            stroke(b,"Silver",[(k*w,rr*u,rr*v) for k in (depth,depth+.028)],.035*r,6)
    stroke(b,"Wine",[(.673*w,.813*r*sin(t),.813*r*cos(t)) for t in spacing(-.24,.077,11)],.023*r)


def wheel(parent,pos,outward,main,spec,axle=0.):
    width,R,bore,h,vents,grooves = spec
    style = "main-wheel" if main else "nose-wheel"
    if style not in workshop:
        b = blank()
        tyre(b,width,R,bore,h,grooves)
        casting(b,width,bore,vents,main,axle)
        o = finish(parent,style,b,pos)
        workshop[style] = o.data
    else:
        o = link(parent,style,workshop[style],pos)
    if outward<0:
        o.rotation_euler[2] = pi
    return o


def side_panel(b,mat,x,coords,t):
    # A structural door built from its two faces and a closed perimeter.
    layers = [[(x+u,y-MID,z) for y,z in coords] for u in (-t*.5,t*.5)]
    flip = sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(coords,coords[1:]+coords[:1]))>0
    surface(b,mat,layers,True,flip,True,True)


def ram(b,mat,p,q,r1,r2,n=20):
    d = Vector(q)-Vector(p)
    u = d.orthogonal().normalized()
    v = u.cross(d.normalized())
    rows = []
    ring = ring_angles(n)
    for f,r in ((0,r1*.85),(.046,r1),(.935,r2),(1,r2*.87)):
        rows.append([Vector(p)+d*f+u*(r*c)+v*(r*s) for c,s in ring])
    surface(b,mat,rows,caps=True)

def typecase():
    # Monoline outlines drawn in an 8 by 10 square, like the stencils on
    # the access panels. A through F in a coordinate are 10 through 15.
    return {
        "0":"2060718288796A2A1908021120",
        "1":"1331505A 2A8A","2":"0211206071828374460A8A",
        "3":"01102060718283746434 64758688796A1A09","4":"6A60800787",
        "5":"80000464658688692A1A09","6":"81706030110208092A6A79878574642404",
        "7":"00808375583A","8":"7424140302112060718283746787896A2A09071624",
        "9":"856525140302112060718288796A2A19",
        "A":"0A408A 1666","B":"0A0060718283741404 64758688796A0A",
        "C":"82716030110208092A6A7988","D":"0A0050718288795A0A",
        "E":"80000A8A 0575","F":"0A0080 0575","G":"826120110208192A6A79888555",
        "H":"000A 808A 0585","I":"404A","J":"107078692A1908",
        "K":"000A 8006 358A","L":"000A8A","M":"0A0046808A","N":"0A008A80",
        "O":"2060718288796A2A1908021120","P":"0A0060718284756505","Q":"2060718288796A2A1908021120 578A",
        "R":"0A0060718283746505 458A","S":"817060201102031425667788796A2A1908",
        "T":"0080 404A","U":"0008192A6A798880","V":"004A80","W":"002A456A80",
        "X":"008A 800A","Y":"004580 454A","Z":"00800A8A","-":"1575",
        ".":"494A","/":"0A80","'":"5241",
    }


def paint_point(slot,u,z,distance):
    kind,d = slot[:2]
    if kind=="body":
        return cabin(d,d*u,z,distance)
    if kind=="plate":
        return (d*(slot[2]+distance),d*u-MID,z)
    if kind=="under" or kind=="over":
        sign = 1 if kind=="over" else -1
        x = d*u*sign
        a,b = section("wing",x)[:2]
        return foil("wing",d,x,.432+(z-20.449)/(b-a),sign,distance*sign)
    if kind=="fin":
        return foil("fin",d,z,chord("fin",z,d*u),1,distance)
    raise ValueError(kind)


def brush(b,key,slot,points,width,depth=.006):
    # Offset in the tangent drawing plane, then lift both edges onto the
    # three-dimensional skin. The paint has no simulated tubular height.
    if len(points)<2:
        return
    loop = points[0]==points[-1]
    path = [Vector(point) for point in points]
    rows = []
    for j,v in enumerate(path):
        p = path[j-1] if j else path[-2] if loop else v
        q = path[j+1] if j+1<len(path) else path[1] if loop else v
        before = (v-p).normalized()
        after = (q-v).normalized()
        t = (before+after).normalized()
        miter = min(1.72,1/max(.1,max(t.dot(before),t.dot(after))))
        normal = Vector((-t.y,t.x))*(width*.5*miter)
        centre = v
        if not loop and j==0:
            centre = v-after*(width*.42)
        if not loop and j==len(path)-1:
            centre = v+before*(width*.42)
        a,k = centre-normal,centre+normal
        if rows:
            pieces = min(18,int((v-p).length/.049))
            for i in range(1,pieces+1):
                pair = [u.lerp(w,i/(pieces+1)) for u,w in zip(previous,(a,k))]
                rows.append([paint_point(slot,x,z,depth) for x,z in pair])
        rows.append([paint_point(slot,x,z,depth) for x,z in (a,k)])
        previous = (a,k)
    surface(b,key,rows,False)


def legend(b,mat,slot,text,x,z,width,height,weight=.145,slant=.045,depth=.006):
    letters = typecase()
    guides = [(.47 if c in " I" else 1) for c in text]
    pitch = width/sum(guides)
    for char,advance in zip(text,guides):
        if char!=" ":
            for seq in letters[char].split():
                stroke_path = []
                for k in range(0,len(seq),2):
                    px = int(seq[k],16)/8
                    pz = 1-int(seq[k+1],16)/10
                    stroke_path.append((x+pitch*(advance*.5+(px-.5)*.705+slant*(pz-.5)),z+height*pz))
                brush(b,mat,slot,stroke_path,min(height,pitch)*weight,depth)
        x += advance*pitch

def fan_cap(b,key,ring,flip=False):
    center = tuple(sum(q[i] for q in ring)/len(ring) for i in range(3))
    start = len(b[0])
    b[0].append(center)
    b[0].extend(ring)
    for j in range(len(ring)):
        a = start+1+j
        c = start+1+(j+1)%len(ring)
        b[1].append((start,c,a) if flip else (start,a,c))
        b[2].append(key)


def attach(parent,name,b):
    b[0][:] = [Vector(p)-parent.location for p in b[0]]
    return finish(parent,name,b)
