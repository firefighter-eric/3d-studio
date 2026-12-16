"""Meta Quest 3, white headset / standard straps. Millimetres, front -Y.

The lens spacing is a chosen 64 mm setting. The straps represent the open
posture in Meta's renders; there is no fixed envelope for the flexible web.
"""


def quest_finishes():
    m.update({
        'porcelain':paint('Porcelain shell','e7e5e4',.391,.056,.127,coat=.041),
        'whiteband':paint('Peripheral casing','e5e2df',.414,.073,.164),
        'snow':paint('Warm polymer','e8e6e4',.46,.083,.16),
        'snowedge':paint('Rolled lip','efeeeb',.326,.097,.092),
        'logo':paint('Meta relief','fafafa',.251,.209,glow=.069,coat=.189),
        'shelf':paint('Housing return','898786',.556,.037,.105),
        'shadow':paint('Shell seam','494548',.51,.083),
        'foot':paint('Control bed','b4aeac',.556,.055),
        'grip':paint('IPD wheel','e6e5e0',.474,.058,.239),
        'front':paint('Sensor glass','2d2c2e',.156,.227,coat=.358),
        'camera':paint('Camera mount','414044',.328,.18),
        'tracking':paint('Tracking lens','22242b',.09,.245,coat=.367),
        'arm':paint('Speaker textile','eeebe9',.654,.01,.55,'twill'),
        'band':paint('Elastic webbing','eeebe9',.679,.013,.612,'twill'),
        'hem':paint('Woven piping','ddd9d6',.631,.021,.543,'knit'),
        'loop':paint('Hook and loop','dedbd7',.775,.009,.67,'knit'),
        'foam':paint('Facial foam','353337',.772,.013,.866,'knit'),
        'skirt':paint('Facial interface','403e42',.49,.078,.257),
        'insert':paint('Facial joint','252429',.493,.071,.206),
        'latex':paint('Optical seal','29272a',.572,.046,.147),
        'bead':paint('Lens seal','1a191b',.393,.083,.195),
        'baffle':paint('Baffle','100f11',.337,.285,.085),
        'coating':paint('Pancake lens','776caf',.126,.372,0,'pancake',.034,.27),
    })


def boundary(a):
    return signed(cos(a),.709),signed(sin(a),.751)


def front_depth(x,z):
    return -.49+20.566*abs(x/82.074)**2.375+9.132*((z-47.914)/37.74)**2


def nose(x,z):
    if z>=29 or abs(x)>23.368:
        return 0
    return (1-soft((abs(x)-.391)/22.977))*(1-soft((z-11.31)/17.69))


def sill(x,z):
    return 42.753-10.915*((z-46.611)/45.26)**2+2.832*soft((z-70)/21)-6.771*nose(x,z)


def contour(a,r):
    u,v=boundary(a)
    x=81.218*r*u
    z=47.936+37.265*r*v
    return x,front_depth(x,z),z


def body_point(a,g,back):
    x,y,z=contour(a,1.)
    u,v=boundary(a)
    x+=5.184*u*g
    z+=(6.762*v-.27)*g
    z+=nose(x,z)*back*12.919
    return (x,y,z)


def visor():
    group('Curved visor')
    angles=steps(0,tau,376)[:-1]
    rows=[]
    for r in steps(.004,1,71):
        rows.append([contour(a,r) for a in angles])
    for grow,depth in [(.128,.043),(.243,.144),(.292,.276),(.319,.541),(.318,.869)]:
        rows.append([(x+grow*u,y+depth,z+grow*v) for a in angles
                     for x,y,z in [contour(a,1.)] for u,v in [boundary(a)]])
    edge=rows[-1]
    for r in steps(.98,.015,21):
        rows.append([(x*r, mix(14.549,y+1.782,r),47.41+(z-47.41)*r) for x,y,z in edge])
    sections('Compound front',rows,m['porcelain'],True,True)
    # Recessed graphite reveal between the two white mouldings.
    joint=[]
    for d,h in [(.098,.292),(.287,.307),(.588,.224),(.869,.227),(1.142,.343),(1.182,1.832)]:
        joint.append([(x+d*u,y+h,z+d*v) for a in angles
                      for x,y,z in [contour(a,1.)] for u,v in [boundary(a)]])
    sections('Cooling slit',joint,m['shadow'],False,True)
    # The front edge wraps into the rear join. The relief at the underside
    # grows with depth to form a real opening over the bridge of the nose.
    rows=[]
    plan=[(.122,1.507,0),(.132,.681,0),(.158,.36,0),(.19,.272,0),
          (.232,.287,0),(.318,.418,0),(.432,.706,0),(.556,1.174,0),
          (.676,1.817,0),(.78,2.683,0),(.868,3.727,0),(.937,4.97,.05),
          (.978,6.123,.12),(.997,7.259,.19)]
    plan+=[(1,0,h) for h in steps(.008,1,41)]
    for g,depth,progress in plan:
        row=[]
        for a in angles:
            x,y,z=body_point(a,g,progress if not depth else .106*progress)
            base=z
            if depth:
                y+=depth
            else:
                base=body_point(a,g,0)[2]
                y=mix(y+7.33,sill(x,base),progress)
            row.append((x,y,z))
        rows.append(row)
    flange=rows[-1]
    for inset,dep in [(.037,.331),(.118,.562),(.311,.714),(.61,.783),(.872,.796)]:
        rows.append([(x-inset*u,y+dep,z-inset*v)
                     for a,(x,y,z) in zip(angles,flange)
                     for u,v in [boundary(a)]])
    # Leave a smooth return behind the optics, not a diagonal cap across
    # the contoured rear opening.
    original=rows[-1]
    for k in steps(.989,.018,31):
        row=[]
        for x,y,z in original:
            h=47.44+(z-47.44)*k
            row.append((x*k,mix(43.,y,k),h+7.941*nose(x*k,h)*(1-k)))
        rows.append(row)
    rim=rows[0]
    rows=[[(x*r,mix(15.,y+.38,r),47.65+(z-47.65)*r) for x,y,z in rim]
          for r in steps(.013,.989,23)]+rows
    shell=sections('Main housing',rows,m['whiteband'],True,True)
    end()
    return shell

def mini_camera(y,wide):
    group('Sensor stack',(0,y,1.679))
    r=3.946 if wide else 3.548
    disc('Clearance',zero,r+.35,.113,m['gap'],T,.047,126)
    ring('Shoulder',(0,0,.104),r+.136,r-.296,.193,m['black'],T,.068,141)
    disc('Stop',(0,0,.116),r-.199,.149,m['camera'],T,.062,117)
    ring('Machining',(0,0,.228),r-.63,r-.738,.093,m['alloy'],T,.04,112)
    disc('Baffle',(0,0,.198),r-1.284,.262,m['iris'],T,.085,117)
    lathe('Glass',zero,[(1.877,.208),(1.874,.283),(1.632,.441),(1.181,.483),
                         (.719,.507),(.316,.515)],m['tracking'],T,155,False)
    disc('Pupil',(0,0,.507),.814,.046,m['iris'],T,.022,101)
    end()


def sensors():
    m['clear']=tinted('AR cover','36373a',.302,.138,.229)
    for side in [-1,0,1]:
        x=33.957*side
        z=28.037
        y=front_depth(x,z)
        a=(front_depth(x+.05,z)-front_depth(x-.05,z))*10
        b=(front_depth(x,z+.05)-front_depth(x,z-.05))*10
        normal=Vector((a,-1,b*.839)).normalized()
        # Keep the long axes of the three pills parallel in front view.
        v=Vector((.011*side,b*.839+.011*side*a,1)).normalized()
        u=v.cross(normal).normalized()
        group('Imaging island' if side else 'Depth sensor',(x,y+.642,z),Matrix((u,v,normal)).transposed())
        rows=[]
        for w,h,r,d in [(16.591,32.834,8.28,-2.373),(16.569,32.762,8.211,-1.071),
                        (16.225,32.455,8.074,-.619),(15.624,31.78,7.784,-.251),
                        (15.162,31.38,7.472,.187),(14.772,30.94,7.332,.724),
                        (14.27,30.43,7.091,1.794),(13.89,30.023,6.919,2.43),
                        (13.513,29.624,6.741,2.668),(13.239,29.392,6.602,2.74),
                        (12.894,29.013,6.429,2.743),(12.691,28.83,6.331,2.644),
                        (12.596,28.758,6.292,2.449),(12.599,28.757,6.293,1.38)]:
            rows.append([(px,pz,d) for px,pz in outline(w,h,r,38)])
        sections('Sloping trim',rows,m['snowedge'])
        panel('Seat',(0,0,1.511),12.762,28.891,6.313,.329,m['front'],.131,T,steps=28)
        if side:
            mini_camera(6.256,True)
            mini_camera(-6.519,False)
            panel('Cover glass',(0,0,2.489),12.632,28.792,6.291,.262,m['clear'],.122,T,steps=38)
        else:
            panel('Depth window',(0,0,2.073),12.623,28.774,6.307,1.129,m['iris'],.176,T,steps=42)
            disc('Activity diode',(0,7.364,2.647),.491,.055,m['alloy'],T,.021,83)
            disc('Emitter',(0,7.364,2.672),.317,.039,m['edge'],T,.016,91)
        end()
    # Two continuous lobes laid onto the real front curvature.
    ctrl=[(-5.471,-1.101),(-4.992,1.46),(-3.418,2.721),(-1.928,2.421),
          (-.006,.265),(1.756,-2.098),(3.43,-2.711),(4.828,-2.395),
          (5.521,-1.139),(4.924,1.298),(3.614,2.652),(2.199,2.398),
          (.392,.398),(-1.517,-2.055),(-3.175,-2.728),(-4.888,-2.426)]
    loop=[]
    for i,p in enumerate(ctrl):
        for t in steps(0,1,10)[:-1]:
            v0,v1,v2,v3=[Vector(ctrl[(i+k)%len(ctrl)]) for k in [-1,0,1,2]]
            x,z=.5*((2*v1)+(-v0+v2)*t+(2*v0-5*v1+4*v2-v3)*t*t+(-v0+3*v1-3*v2+v3)*t**3)
            z+=72.775
            loop.append((x,front_depth(x,z)+.302,z))
    cord('Infinity',loop,.592,m['logo'],16,True)

def pad_centre(a):
    ca,sa=cos(a),sin(a)
    x=73.31*signed(ca,.799)
    z=47.793+signed(sa,.687)*(39.395 if sa>=0 else 43.201)
    y=92.412-(37.76+15.751*max(0,-sa))*abs(sa)**1.825
    z+=6.132*(1-soft((abs(x)-10.192)/26.553))*max(0,-sa)
    y+=8.411*max(0.,-sa)*soft((abs(x)-21.823)/21.486)
    # The contact ellipse is fuller above the temples and drawn in below
    # the cheekbones. These offsets also keep the nose clear in profile.
    y+=4.29*soft((z-65.431)/23.211)+3.411*soft((13.81-z)/9.826)
    y-=4.614*soft((46.281-z)/21.784)*soft((z-6.72)/11.527)
    return Vector((x,y,z))


def pad_cross(a):
    d=pad_centre(a+.0005)-pad_centre(a-.0005)
    radial=Vector((d.z,0,-d.x)).normalized()
    normal=d.normalized().cross(radial).normalized()
    if normal.y<0:
        normal=-normal
    return radial,normal


def face_edge(a,offset):
    u,v=boundary(a)
    x,_,z=body_point(a,1,0)
    return Vector((x-u*offset,sill(x,z)+.51,z-offset*v+12.919*nose(x,z)))


def gasket():
    group('Removable interface')
    # A continuous horseshoe over the brow and cheeks. Feed the mould
    # into the fabric with an intermediate retention bead.
    angle=steps(-pi/2+.129,pi*1.5-.129,363)
    rows=[]
    for t,d,r in [(-.027,1.369,0),(.002,1.392,0),(.009,1.45,0),(.037,1.5,0)]+[
                  (k,1.5,0) for k in steps(.05,1,44)]+[(1,2.51,1.247),(.94,3.461,2.516)]+[
                  (k,3.685,2.59) for k in steps(.89,-.049,36)]:
        ring=[]
        for a in angle:
            u,v=pad_cross(a)
            wrap=soft((abs(cos(a))-.246)/.597)*soft((r-.294)/2.188)
            start=face_edge(a,d+wrap*10.976)
            f=soft(min(a-angle[0],angle[-1]-a)/.139)
            finish=pad_centre(a)+(6.813-r-8.671*wrap)*u*f-2.147*v*f
            p=start.lerp(finish,t)
            p+=u*((1.47-2.86*wrap)*sin(t*pi))
            ring.append(tuple(p))
        rows.append(ring)
    # Cross sections close around the thin wall rather than over the nose.
    sections('Facial skirt',[list(r) for r in zip(*rows)],m['skirt'])
    for inset,r in [(1.689,.247),(3.122,.261)]:
        cord('Interlock',[tuple(face_edge(a,inset)) for a in angle],r,m['insert'],11)
    # Woven outer skin with a relaxed inner lip and eased ends.
    trim=[]
    grid=[]
    tex=[]
    arc=0
    prev=pad_centre(angle[0])
    for a in angle:
        c=pad_centre(a)
        u,v=pad_cross(a)
        arc+=(c-prev).length
        prev=c
        k=min(a-angle[0],angle[-1]-a)
        blend=sqrt(max(.004,1-(1-bound(k/.156))**2))
        brow=max(0.,sin(a))
        thick=9.806+2.631*brow-1.214*max(0.,-sin(a))
        p=[]
        for theta in steps(0,tau,64):
            dx=-1.643+thick*signed(cos(theta),.837)
            dy=8.387*signed(sin(theta),.824)
            p.append(tuple(c+u*dx*blend+v*dy*blend))
            tex.append((arc/24,theta*10.51/24))
        grid.append(p)
        if k>.127:
            trim.append(tuple(c+u*5.011-v*5.29))
    quad('Comfort pad',grid,m['foam'],uv=tex)
    for j in [0,-1]:
        mesh('Hem end',grid[j][:-1],[tuple(range(64))],m['foam'],False,flip=j==0)
    cord('Join bead',trim,.396,m['insert'],11)
    end()


def inner_height(x,z):
    # A shallow raised bridge at the wearer sensor. The two optical
    # assemblies stand proud of the soft surround on discrete barrels.
    g=nose(x,z)
    h=sqrt(((abs(x)-32.0)/28.45)**2+((z-46.41)/28.17)**2)
    return 45.324+8.692*(1-soft((h-.683)/.559))+1.941*exp(-.012*x*x)*soft((z-48)/21)-7.443*g


def ocular_deck():
    group('Optics')
    angles=steps(0,tau,338)[:-1]
    rows=[]
    for t in steps(.004,1,83):
        pts=[]
        for a in angles:
            u,v=boundary(a)
            x=84.633*t*u
            z=47.116+42.339*t*v
            z+=nose(84.633*u,47.116+42.339*v)*11.907*t**1.86
            y=inner_height(x,z)
            y=mix(y,face_edge(a,2.51).y+.36,soft((t-.915)/.085))
            pts.append((x,y,z))
        rows.append(pts)
    rows.append([(x, y-3.815,z) for x,y,z in rows[-1]])
    # This is the black sealing diaphragm between barrels, not a flat plate.
    sections('Diaphragm',rows,m['latex'],False)
    disc('Centre',(0,inner_height(0,47.116)-.421,47.116),.923,.85,m['latex'],B,.13)
    for s in [-1,1]:
        eyepiece(s)
        eye_relief(s)
    h=inner_height(0,67.96)
    panel('Wear sensor frame',(0,h,67.96),4.953,8.099,2.448,1.022,m['baffle'],.452,B,steps=19)
    panel('Proximity',(0,h+.42,67.96),4.016,7.106,1.987,.419,m['front'],.196,B,steps=19)
    end()


def eyepiece(s):
    group('Pancake cell',(s*32,52.983,46.471),frame(B))
    angles=steps(0,tau,228)[:-1]
    # The clipped lower inside corner leaves clearance at the bridge.
    def xy(a,r):
        u,v=signed(cos(a),.914),signed(sin(a),.923)
        corner=1-.093*soft((u*s-v-.677)/.886)
        return (r*u*corner,r*v*corner*1.011)
    for label,material,levels in [
        ('Bellows','insert',[(27.921,-4.557),(27.952,-2.37),(27.163,-.941),
                            (26.432,.911),(25.696,2.436),(24.773,3.164),(23.621,3.349),(22.419,3.34)]),
        ('Seat','bead',[(24.381,3.182),(23.991,3.581),(23.391,3.796),(22.111,3.743),
                        (21.985,3.664),(21.795,3.541),(21.573,3.331),(21.131,3.293)]),
        ('Light trap','baffle',[(21.401,3.271),(21.041,3.572),(20.841,3.607),
                                (20.773,3.553),(20.673,3.371),(20.258,3.316),
                                (20.165,3.217),(20.019,2.843),(20.011,.248)])]:
        rows=[[(x,y,z) for a in angles for x,y in [xy(a,r)]] for r,z in levels]
        sections(label,rows,m[material],False)
    rows=[]
    uv=[]
    for t in steps(1,.001,49):
        row=[]
        for a in angles:
            x,y=xy(a,20.321*t)
            row.append((x,y,3.773-1.916*t*t))
            uv.append((.5+s*x/43.821,.5+y/44.761))
        rows.append(row)
    faces=strips(len(rows),len(angles))
    faces.append(tuple(range(len(uv)-len(angles),len(uv))))
    mesh('Optical face',sum(rows,[]),faces,m['coating'],uv=uv)
    end()


def eye_relief(s):
    group('Eye relief',(s*63.396,48.824,46.812),frame(Vector((.659*s,1,0))))
    panel('Recess',(0,0,-1.876),3.987,9.787,1.971,4.991,m['baffle'],.614,T)
    panel('Actuator',(0,0,.572),3.231,8.887,1.61,1.102,m['skirt'],.519,T,steps=24)
    for i in range(4):
        disc('Index',((i-1.5)*2.112,-8.391,-2.253),.788,5.986,m['black'],T,.281,58)
        disc('Setting',((i-1.5)*2.112,-8.391,.776),.457,.128,m['grey' if i==2 else 'iris'],T,.057,49)
    end()

def hull_width(z):
    v=(z-47.666)/44.027
    return 86.402*(max(.001,1-abs(v)**(2/.751)))**(.709/2)


def floor_z(x):
    return 47.666-44.027*(max(.001,1-abs(x/86.402)**(2/.709)))**(.751/2)


def rocker_rim(w,h,r):
    rim=outline(w,h,r,13)
    out=[]
    for a,b in zip(rim,rim[1:]+rim[:1]):
        out.append(a)
        if abs(b[0]-a[0])>2:
            out.extend((mix(a[0],b[0],t),a[1]) for t in steps(0,1,22)[1:-1])
    return out


def lower_key(label,x,y,w,h,r,finish,reach):
    # Bend the volume rocker around the case in both directions.
    for gap,lift in [(True,.055),(False,reach)]:
        rows=[]
        for k,z0 in [(.496,-1.31),(.042,-.271),(0,-.151),(.014,.088),
                     (.067,.512),(.186,.817),(.351,.969),(.533,1)]:
            inset=k-(.328 if gap else 0)
            row=[]
            for u,v in rocker_rim(w-2*inset,h-2*inset,r-inset):
                a=x+u
                row.append((a,y-v+u*.183*abs(x)/x,floor_z(a)-(z0*lift if z0>=0 else z0)))
            rows.append(row)
        for t in steps(.921,.04,24):
            rows.append([(x+u*t,y-v*t+u*t*.183*abs(x)/x,floor_z(x+u*t)-lift)
                        for u,v in rocker_rim(w-2*inset,h-2*inset,r-inset)])
        rows.insert(0,[(u,v,18.331) for u,v,z in rows[0]])
        sections('Clearance' if gap else label,rows,m['shelf' if gap else finish])
    if finish=='grip':
        for i in range(-9,10):
            a=x+i*.538
            y0=y+i*.538*.183
            ang=Vector((floor_z(a+.5)-floor_z(a-.5),0,-1))
            panel('Dial grooves',(a,y0,floor_z(a)-reach),.229,3.937,.103,.214,
                  m['snowedge'],.08,ang,1.69,steps=5,bevel=4)


def housing_details(shell):
    group('Tracking and input')
    for s in [-1,1]:
        z=24.824
        dx=hull_width(z+.5)-hull_width(z-.5)
        axis=Vector((s,0,-dx)).normalized()
        group('Lateral tracking',(s*hull_width(z),29.409,z),frame(axis))
        recess(shell,disc('Well',(0,0,-.63),3.967,2.93,m['gap'],T,.091,115))
        lathe('Chamfer',zero,[(4.153,-1.859),(4.229,-.369),(4.162,-.117),(3.884,.036),
              (3.562,-.051),(3.187,-.312),(2.868,-.402),(2.445,-.501),(2.412,-1.722)],m['snow'],T,148)
        disc('Window',(0,0,-.675),2.541,.337,m['iris'],T,.143,125)
        ring('Lens surround',(0,0,-.504),1.629,1.241,.156,m['camera'],T,.072,121)
        lathe('Tracking',zero,[(1.362,-.561),(1.317,-.446),(1.267,-.332),(.888,-.217),
              (.446,-.167),(.142,-.151)],m['tracking'],T,107,False)
        disc('Aperture',(0,0,-.164),.608,.113,m['baffle'],T,.051,69)
        end()
    z=38.34
    axis=Vector((1,0,hull_width(z-.5)-hull_width(z+.5)))
    group('Power',(hull_width(z),30.92,z),frame(axis))
    disc('Well',(0,0,-.124),3.777,.456,m['shelf'],T,.193,159)
    disc('Power button',(0,0,.189),3.506,.895,m['snow'],T,.376,158)
    end()
    lower_key('Volume rocker',-53.343,25.021,22.234,4.642,2.303,'snow',.733)
    lower_key('Interocular wheel',40.113,22.498,12.575,5.382,2.639,'grip',1.123)
    for j in [-1,0,1]:
        x=-28.43+j*4.805
        axis=Vector((floor_z(x+.5)-floor_z(x-.5),0,-1))
        group('Charge contact',(x,21.016-.357*j,floor_z(x)),frame(axis))
        disc('Socket',zero,1.361,.171,m['foot'],T,.079,96)
        disc('Pogo pad',(0,0,.086),1.159,.067,m['steel'],T,.031,91)
        end()
    end()

def straps(label,path,w,h,axis,material,seams=False):
    # Align the repeat with the yarn run on each bend. One continuous
    # strip from each rounded edge to the next, with the join on the inside.
    path=[Vector(p) for p in path]
    cross=outline(h,w,h*.457,9)
    vertices=[]
    uv=[]
    edges=[[],[]]
    distance=0.
    up=Vector(axis)
    perim=[0.]
    for a,b in zip(cross,cross[1:]):
        perim.append(perim[-1]+hypot(b[0]-a[0],b[1]-a[1]))
    for i,p in enumerate(path):
        t=(path[min(i+1,len(path)-1)]-path[max(0,i-1)]).normalized()
        side=up.cross(t).normalized()
        if i:
            distance+=(p-path[i-1]).length
        for (depth,span),v in zip(cross,perim):
            vertices.append(tuple(p+side*depth+up*span))
            uv.append((distance/24,v/24))
        if seams:
            edges[0].append(tuple(p+up*(w/2-.102)))
            edges[1].append(tuple(p-up*(w/2-.102)))
    n=len(cross)
    faces=strips(len(path),n)
    faces.extend([tuple(reversed(range(n))),tuple(range(len(uv)-n,len(uv)))])
    mesh(label,vertices,faces,m[material],uv=uv,flat=2)
    if seams:
        for edge in edges:
            cord('Edge yarn',edge,.166,m['hem'],8)


def jack(shell,at):
    group('Headphone port',at,frame(L))
    recess(shell,disc('Jack bore',(0,0,-2.495),2.421,6.237,m['gap'],T,.164,122))
    ring('Flange',zero,3.484,2.156,.818,m['snow'],T,.341,166)
    ring('Insulator',(0,0,-.207),2.254,1.862,.916,m['foot'],T,.176,150)
    ring('Sleeve',(0,0,-2.771),2.148,1.768,5.419,m['steel'],T,.118,147)
    disc('Depth',(0,0,-5.12),1.861,.532,m['gap'],T,.113)
    for d in [-1.228,-2.782,-4.426]:
        ring('Pickup',(0,0,d),1.811,1.592,.251,m['gold'],T,.034,95)
    end()


def earpiece(s):
    group('Hinge and sound')
    n=(s,0,0)
    centre=(s*83.174,39.284,62.292)
    # The pivot and its rotational clearance are visible from above.
    disc('Bearing',(s*80.794,39.284,62.292),11.679,5.466,m['snow'],n,.682,164)
    ring('Seal',centre,12.592,11.698,.711,m['shadow'],n,.282,174)
    inner=panel('Speaker',(s*86.004,70.123,62.292),91.418,31.46,15.68,7.97,
                m['snow'],3.139,n,steps=43,bevel=12)
    # The knit cover has a rounded front and straight outlet for the elastic.
    rows=[]
    for x,r in [(88.68,14.83),(88.741,15.139),(88.974,15.766),
                (89.412,16.001),(90.212,16.102),(91.067,16.098),
                (91.586,15.947),(91.858,15.623),(91.956,15.229),(91.978,14.982)]:
        row=[(s*x,111.71,62.292+r)]
        row.extend((s*x,39.284+r*cos(a),62.292+r*sin(a)) for a in steps(pi/2,pi*1.5,94))
        row.append((s*x,111.71,62.292-r))
        rows.append(row)
    cover=sections('Woven arm',rows,m['arm'],True,s<0)
    # Cut the textile and hard carrier separately. The carrier contains the
    # socket, so the bore remains open through both layers of material.
    if s==1:
        recess(cover,panel('USB insert',(91,39.284,62.292),14.64,9.416,4.631,6.041,m['gap'],.194,R))
        mount=panel('USB moulding',(89.558,39.284,62.292),14.423,9.178,4.491,4.672,
                    m['snow'],.571,R,steps=27,bevel=7)
        usb_c(mount,(91.895,39.284,62.292),R,inset=2.934)
        recess(inner,panel('Socket pocket',(90.31,39.284,62.292),12.712,6.842,3.31,5.708,m['gap'],.417,R))
        for i,t in enumerate(['Meta Quest 3','Designed by Meta']):
            lettering(t,(82.019,67.823,64.368-i*3.336),22.696,1.621,m['foot'],L)
    else:
        recess(cover,disc('Audio insert',(-91,39.284,62.292),3.56,6.233,m['gap'],L,.072,134))
        ring('Audio insert',(-90.528,39.284,62.292),3.439,2.393,2.095,m['snow'],L,.223,149)
        jack(inner,(-91.571,39.284,62.292))
    # Upper acoustic opening and the curved ear-facing outlet.
    p=(s*84.328,74.817,77.354)
    axis=Vector((-s*.461,0,.887))
    panel('Top opening',p,16.365,2.113,1.049,1.267,m['shelf'],.443,axis,steps=16)
    panel('Mesh',Vector(p)+axis*.608,15.871,1.694,.835,.111,m['baffle'],.051,axis,steps=17)
    line=[]
    for a in steps(-1,1,51):
        line.append((s*(82.062+.872*a*a),101.714-4.331*a*a,61.839+a*7.314))
    cord('Acoustic slot',line,1.131,m['shelf'],14)
    cord('Acoustic cloth',[(x-.284*s,y,z) for x,y,z in line],.957,m['baffle'],15)
    end()


def horizontal_strap():
    group('Split back strap')
    for s in [-1,1]:
        earpiece(s)
        path=[(90.64*s,y,62.292) for y in steps(110.916,140.471,13)[:-1]]
        # The two overlapping tails have different radii at the back.
        for a in steps(0,2.106,155):
            t=soft((a-.374)/.344)
            f=(1.18*s-.351)*t
            path.append(((90.64+f)*cos(a)*s,140.471+(99.509+f)*sin(a),
                         62.292-1.76*soft(a/1.134)))
        straps('Stretch band',path,32.052,2.31,T,'band',True)
    # The fabric loops and yoke are a single assembly. Both sliders
    # capture the two overlapping ends of the circumferential strap.
    for s in [-1,1]:
        origin=strap_mount(s)
        n=Vector((sin(.528)*s,cos(.528),0)).normalized()
        group('Adjuster',origin,frame(n))
        path=[(0,v,u) for u,v in outline(7.183,34.872,3.451,19)]
        straps('Slider sleeve',path+[path[0]],15.518,1.679,R,'band')
        panel('Keeper',(0,0,-3.913),14.953,29.631,2.19,.614,m['loop'],.273,T,steps=17)
        end()
    end()

def strap_mount(s):
    return Vector((90.289*sin(.528)*s,140.471+99.158*cos(.528),60.741))


# The centre line is measured in profile. Y is distance back from the
# front vertex of the visor; Z is height from the lower pad.
ARCH=[
    (32.514,85.391),(37.217,91.267),(42.138,97.588),
    (49.1,106.989),(58.2,117.72),(67.2,126.413),(76.3,132.946),
    (85.4,138.128),(94.5,142.169),(103.6,144.981),(112.6,147.46),
    (121.7,148.55),(130.8,149.361),(139.9,149.691),(149,148.883),
    (158,147.044),(167.1,143.717),(176.2,139.381),(185.3,134.241),
    (194.4,126.667),(203.4,117.34),(212.5,104.742),(221.6,87.328),
    (225.49,77.184),
]


def crest(y,d=0):
    a=profile(ARCH,y)[0]
    slope=profile(ARCH,y+.5)[0]-profile(ARCH,y-.5)[0]
    normal=Vector((0,-slope,1)).normalized()
    return Vector((0,y,a))+normal*d

def fork(s):
    target=strap_mount(s)
    start=130.754
    ys=steps(start,225.49,129)
    path=[]
    for y in ys:
        t=(y-start)/(225.49-start)
        c=crest(y)
        x=mix(s*7.531,target.x,soft(t**1.092))
        path.append(Vector((x,c.y+(target.y-225.49)*t,c.z-1.839*t**3)))
    # Turn the weave from the plane of the crown into the tangent plane
    # of each of the two rear sleeves without twisting the yarn direction.
    arc=0
    uv=[]
    verts=[]
    left=[]
    right=[]
    for j,p in enumerate(path):
        t=j/(len(path)-1)
        a=.528*soft(t/.798)
        across=Vector((cos(a),-s*sin(a),0))
        tangent=(path[min(j+1,len(path)-1)]-path[max(0,j-1)]).normalized()
        depth=across.cross(tangent).normalized()
        across=tangent.cross(depth).normalized()
        width=15.151-.513*soft(t/.467)
        if j:
            arc+=(p-path[j-1]).length
        shape=outline(2.348,width,1.075,10)
        run=0
        for i,(d,v) in enumerate(shape):
            point=p+d*depth+v*across
            verts.append(tuple(point))
            if i:
                run+=hypot(d-shape[i-1][0],v-shape[i-1][1])
            uv.append((arc/24,run/24))
        left.append(tuple(p+across*(width*.5-.112)))
        right.append(tuple(p-across*(width*.5-.112)))
    count=len(shape)
    faces=strips(len(path),count)
    faces.extend([tuple(reversed(range(count))),tuple(range(len(uv)-count,len(uv)))])
    mesh('Split tail',verts,faces,m['band'],uv=uv,flat=2)
    for line in [left,right]:
        cord('Selvedge',line,.167,m['hem'],8)


def crown_strap():
    group('Crown adjustment')
    panel('Bridge',(0,37.212,87.946),36.127,8.364,3.305,3.298,m['baffle'],1.489,T,steps=21)
    panel('Latch',(0,37.377,88.249),34.97,7.446,2.792,3.672,m['skirt'],1.256,T,steps=23)
    path=[crest(y) for y in steps(33.86,131.941,161)]
    straps('Top web',path,30.339,2.421,R,'band',True)
    # Rounded fold over the front fixing and a separate hook-and-loop tab.
    fold=[crest(y,2.386) for y in steps(34.728,105.219,96)]
    straps('Fold back',fold,30.112,1.985,R,'loop',True)
    for x in [-13.96,13.96]:
        cord('Stitch',[(x,p.y,p.z+.896) for p in fold[-33:]],.142,m['hem'],8)
    for s in [-1,1]:
        fork(s)
    end()


def model(variant):
    quest_finishes()
    shell=visor()
    sensors()
    gasket()
    ocular_deck()
    housing_details(shell)
    horizontal_strap()
    crown_strap()
