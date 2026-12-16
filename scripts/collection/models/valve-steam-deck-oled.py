"""Steam Deck OLED, black. Measurements in millimetres. Face at Y = 0.
The grip roll is generated continuously from the front land to the palm
return. The rear switches follow that same transverse section.
"""


def deck_finishes():
    handheld_finishes()
    m.update({
        'power':paint('OLED power button','fd6918',.387,.126,.19,glow=.123),
        'paddle':paint('Grip paddle','28292c',.418,.12,.272),
        'pad':paint('Haptic pad','2e2f31',.528,.05,.348),
        'neck':paint('Joystick neck','101113',.237,.26,.092,coat=.293),
        'touchpad':paint('Capacitive surface','262628',.503,.145,.263),
        'key':paint('Gloss key','17171a',.241,.183,.083,coat=.259),
        'deck':paint('Control shell','292a2d',.474,.082,.317),
        'trig':paint('Rocker','1e2022',.431,.145,.311),
        'lever':paint('Paddle trigger','161719',.328,.211,.124,coat=.104),
        'etched':paint('Valve mark','141618',.591,.061),
        'frost':paint('Screen rim','45484a',.234,.465,.137),
        'metal':paint('Dark screw','282829',.344,.434,.115),
    })


# (Height, half width, face return, rear return, remaining grip depth).
BODY=[
    (0,116.98,4.82,13.318,.016),(.156,120.087,3.46,14.788,.036),
    (.65,124.226,2.14,16.83,.107),(1.543,128.526,1.088,18.47,.185),
    (2.537,131.77,.494,19.343,.293),(4.305,135.55,.079,19.967,.448),
    (6.103,138.56,0,20.006,.606),(9.117,141.701,0,20.006,.763),
    (13.364,144.474,0,20.006,.899),(20.85,146.936,0,20.006,.984),
    (29.416,147.971,0,20.006,1),(43.47,148.72,0,20.006,1),
    (57.3,149,0,20.006,1),(72.139,148.959,0,20.006,.97),
    (84.763,148.683,0,20.006,.942),(92.763,148.524,0,20.006,.947),
    (96.067,148.393,0,20.006,.883),(100.592,147.943,0,20.006,.781),
    (105,146.886,0,20.006,.637),(108,145.282,0,20.006,.517),
    (110.998,142.543,0,19.991,.377),(112.471,140.238,.157,19.676,.244),
    (114.42,136.131,.927,18.733,0),(115.972,130.683,2.691,16.941,0),
    (116.278,128.523,3.951,15.048,0),(116.39,126.13,4.814,14.411,0),
]


def rear_land(x,z):
    _,_,back,q=profile(BODY,z)
    # Shoulder radius changes over the palm. The inner end remains flat
    # across the intake and the battery cover.
    c=profile([(0,104.3),(4,107.6),(13,110.9),(23,111.98),(55,111.91),
               (78,111.672),(92,110.79),(103,110.317),(110,108.46),(116.39,104.91)],z)[0]
    height=17.678*q
    return back+height*soft((abs(x)-c+7.82)/21.748)


def wing(z):
    w,f,b,g=profile(BODY,z)
    # The dark ridge begins below the thumb area and sweeps inwards to
    # meet the bottom edge. Keep the whole trackpad on the flat land.
    start=profile([(0,100.69),(5,103.578),(29,119.995),(39,126.53),
                   (43.54,128.08),(48,128.619),(68.731,128.619),(74.18,132.72),
                   (79,139.82),(97,142.86),(109,135.96),(116.39,118.622)],z)[0]
    start=min(start,w-5.989)
    p=w-start
    t=soft((77.69-z)/5.286)
    hand=1.518*t
    mid=mix(f,b,.475)
    row=[(0,f,z),(79.51,f,z),(start-.75,f,z),(start-.249,f,z)]
    for u in steps(0,1,20):
        x=mix(start,w,u)
        # Elliptic front roll and a broad, convex outer cheek.
        y=mix(f,mid,1-sqrt(max(0,1-u**(2.58-.71*t))))
        y+=hand*sin(u*pi)**2
        row.append((x,y,z))
    # Keep the outside tangent at the mould parting line. Sweep around
    # the back along a flatter arc at the middle of the grip.
    end=min(129.58,w-7.11)
    y1=rear_land(end,z)
    for a in steps(0,pi/2,28)[1:]:
        x=mix(end,w,cos(a)**.813)
        y=mix(mid,y1,sin(a)**.689)
        row.append((x,y,z))
    for x in steps(end,94,36)[1:]:
        row.append((x,rear_land(x,z),z))
    return row+[(0,b,z)]


def mould():
    rows=[]
    for z in sorted(samples([p[0] for p in BODY],5)+[74.579,74.824]):
        row=wing(z)
        rows.append(row+[(-x,y,z) for x,y,z in reversed(row[1:-1])])
    shell=sections('Continuous double grip',rows,m['deck'])
    flatten_mouth(shell)
    # Hairline parting on both faces of the two wings.
    for s in [-1,1]:
        path=[]
        for z in steps(1.61,70.05,88):
            x,y,_=wing(z)[4]
            path.append((s*x,y,z))
        for a in steps(0.08,pi/2,17):
            path.append((s*(128.619+4.69*(1-cos(a))),0,70.05+4.774*sin(a)))
        for x,y,z in wing(74.824)[4:25]:
            if x>133.523:
                path.append(((x-.135)*s,y,z))
        cord('Grip joint',path,.151,m['seat'],9)
        cord('Rear mould split',[(s*(profile(BODY,z)[0]-.074),9.46,z) for z in steps(12.51,94,91)],.103,m['seat'],9)
    return shell


def pad(s):
    x,z=s*105.125,58.92
    group('Trackpad',(x,0,z),frame(F))
    panel('Cut line',zero,33.614,33.614,4.454,.134,m['gap'],.045,T,steps=28)
    panel('Bezel',(0,0,.079),32.918,32.918,4.109,.249,m['seat'],.113,T,steps=27)
    panel('Haptic sensor',(0,0,.009),32.5,32.5,3.901,.555,m['pad'],.245,T,steps=32,bevel=9)
    end()


def thumb(s):
    x,z=s*101.671,91.819
    group('Capacitive stick',(x,0,z),frame(F))
    disc('Joint',zero,13.719,.281,m['gap'],T,.115,211)
    lathe('Flare',zero,[(13.771,-.108),(13.736,.052),(13.229,.418),(12.781,.823),
          (12.292,1.523),(11.572,2.549),(10.931,3.196),(10.46,3.451),(10.01,3.603),
          (9.553,3.619),(9.042,3.514),(8.582,3.306),(8.366,3.062),(8.189,2.029),
          (8.242,-.1)],m['housing'],T,244)
    lathe('Boot',zero,[(8.556,.006),(8.468,1.622),(7.577,2.946),(6.403,3.694),
          (5.61,4.111),(4.83,4.259)],m['gasket'],T,192,False)
    disc('Neck',(0,0,5.687),5.037,4.017,m['neck'],T,.313,171)
    lathe('Rim',zero,[(4.514,6.581),(5.39,6.944),(7.105,7.114),(8.269,7.179),
          (8.493,7.366),(8.572,7.746),(8.469,8.442),(7.975,9.779),(7.637,10.631),
          (7.166,11.127),(6.679,11.314),(6.058,11.316),(5.761,11.174),(5.626,11.017),
          (5.441,10.828),(5.448,8.876),(4.588,8.571)],m['cap'],T,277)
    # Repeated fine ridges have their own tilted sidewalls.
    rows=[]
    for r,h,delta in [(8.482,7.733,0),(8.476,7.91,.089),(8.349,8.488,.134),
                      (7.786,9.928,.142),(7.479,10.624,.111),(7.266,10.922,0)]:
        row=[]
        for i in range(122):
            for u,t in [(0,0),(.142,.21),(.31,.874),(.412,1),(.529,1),(.697,.79),(.887,.144)]:
                phi=tau*(i+u+.071*h)/122
                row.append(((r+t*delta)*cos(phi),(r+t*delta)*sin(phi),h))
        rows.append(row)
    sections('Grip grooves',rows,m['cap'],False)
    disc('Top sensor',(0,0,10.371),5.677,1.08,m['touchpad'],T,.31,237)
    ring('Bead',(0,0,10.941),5.926,5.397,.173,m['black'],T,.074,232)
    end()

def directional():
    group('Rocker',(-130.18,0,95.912),frame(F))
    for k,h,material in [(1.088,.06,'gap'),(1,1.948,'key')]:
        knots=[]
        for i in range(4):
            a=i*pi/2
            for x,y,d in [(-3.44,10.39,1.111),(3.44,10.39,1.111),(3.44,3.44,.853)]:
                knots.append((k*(x*cos(a)+y*sin(a)),k*(y*cos(a)-x*sin(a)),d))
        group('D-pad',(0,0,h-.181))
        obj=prism('Plus',eased_contour(knots,15),h*2+.673,m[material],.116 if k>1 else .792,7)
        if k==1:
            # The four arms rock around a lower central pivot.
            for vert in obj.data.vertices:
                loc=vert.co*1000
                if loc.y<-.84:
                    dist=hypot(loc.x+130.18,loc.z-95.912)
                    vert.co.y+=.00161*soft((11.-dist)/7.87)
        end()
    end()


def front_controls(shell):
    # Recessed speakers on both sides. One multi-part cutter keeps each
    # opening independent without stacking more than twenty modifiers.
    holes=[]
    group('Display and deck')
    panel('Gasket',(0,-.032,58.253),174.039,108.718,1.789,.302,m['gap'],.14,F,steps=27)
    panel('Glass',(0,-.119,58.253),173.448,108.139,1.508,.275,m['bezel'],.132,F,steps=25)
    panel('OLED',(0,-.26,58.253),159.394,99.621,.564,.024,m['display'],.01,F,steps=21)
    directional()
    for i,c in enumerate('BYXA'):
        a=pi*.5*i
        press_key(130.204+8.641*cos(a),.044,95.914+8.524*sin(a),4.23,c,'ink',2.773,3.587,'key')
    for s in [-1,1]:
        pad(s)
        thumb(s)
        group('Menu strip',(s*114.578,.0,108.443),frame(F))
        panel('Well',zero,10.05,5.049,2.496,.194,m['gap'],.082,T)
        panel('Key',(0,0,.657),9.041,4.258,2.084,1.824,m['button'],.64,T,steps=21)
        if s==1:
            for h in [-.706,0,.706]:
                panel('Line',(0,h,1.584),2.706,.334,.141,.049,m['ink'],.019,T)
        else:
            for i in [-1,1]:
                cord('Window',[(u+.541*i,v-.377*i,1.607) for u,v in outline(1.851,1.438,.233,6)],.118,m['ink'],8,True)
        end()
        group('System',(96.964*s,0,33.367),frame(F))
        panel('Indent',zero,17.019,7.641,3.75,.244,m['gap'],.121,T)
        panel('Key',(0,0,.322),15.891,6.78,3.33,.962,m['button'],.374,T,steps=18)
        if s==1:
            for i in [-1,0,1]:
                disc('Dot',(2.611*i,0,.821),.743,.052,m['ink'],T,.023,93)
        else:
            for i,c in enumerate('STEAM'):
                lettering(c,((i-2)*2.021,0,.826),1.587,1.852,m['ink'],T,bold=True)
        end()
        disc('Mic',(59.797*s,-.289,112.606),.647,.058,m['gap'],F,.025,81)
        group('Speaker',(s*96.778,0,23.616),frame(F))
        for j,(n,dx) in enumerate([(4,0),(4,-.852),(3,-2.183)]):
            for i in range(n):
                x=s*(dx+(i-(n-1)/2)*4.388)
                z=-3.166*j
                holes.append((x+s*96.778,0,z+23.616))
                cord('Port bevel',[(u+x,v+z,-.009) for u,v in outline(3.842,1.561,.761,12)],.085,m['gasket'],8,True)
                panel('Opening',(x,z,-1.182),3.59,1.339,.655,.064,m['pore'],.027,T,steps=9)
                for k in range(5):
                    panel('Mesh',(x+(k-2)*.589,z,-1.136),.093,.874,.044,.045,m['vent'],.019,T,steps=4,bevel=2)
        end()
    openings(shell,holes,3.819,1.561,.761,1.212,F)
    end()


def sampled_rim(path,sub):
    out=[]
    for a,b in zip(path,path[1:]+path[:1]):
        out.append(a)
        if hypot(a[0]-b[0],a[1]-b[1])>1.54:
            for t in steps(0,1,sub)[1:-1]:
                out.append((mix(a[0],b[0],t),mix(a[1],b[1],t)))
    return out


def paddle(s,z,index):
    # Build every contour against the grip section, then offset in Y.
    # Keeping the seam and key on the same return avoids floating keys.
    group('Rear switch')
    for w,h,lift,finish in [(23.957,22.594,.493,'gap'),(22.943,21.375,1.486,'paddle')]:
        rows=[]
        for shrink,y in [(1.198,-1.14),(.266,-.291),(.021,.023),(0,lift*.356),
                         (.093,lift*.631),(.232,lift*.767),(.491,lift*.913),(.782,lift*.98)]:
            row=[]
            for x,v in sampled_rim(outline(w-2*shrink,h-2*shrink,3.883-shrink,11),26):
                q=111.098+x
                u=z+v+.023*x
                row.append((q*s,rear_land(q,u)+y,u))
            rows.append(row)
        # The outward face is curved as well. Contract its support
        # loops until the final planar cap spans just half a millimetre.
        for k in steps(.986,.018,31):
            row=[]
            for x,v in sampled_rim(outline(w-1.564,h-1.564,3.101,11),26):
                q=111.098+x*k
                u=z+v*k+.023*x*k
                row.append((q*s,rear_land(q,u)+lift+.091*(1-k*k),u))
            rows.append(row)
        # Never bridge the entire curved underside with a warped ngon.
        rows.insert(0,[(x,19.318,z0) for x,y0,z0 in rows[0]])
        sections('Contour',rows,m[finish],True,s>0)
    x=102.982*s
    a=-(rear_land(x+.12,z+4)-rear_land(x-.12,z+4))/.24
    axis=Vector((a,1,0)).normalized()
    lettering(('R' if s>0 else 'L')+str(index),(x,rear_land(x,z+4)+1.597,z+4),3.177,2.301,m['etched'],axis)
    end()


def rear_body():
    group('Rear enclosure')
    for s in [-1,1]:
        paddle(s,57.247,4)
        paddle(s,33.923,5)
        path=[]
        for u in steps(0,1,54):
            x=mix(104.831,125.791,1-(1-u)**2)
            z=mix(2.68,24.89,u**2)
            path.append((s*x,rear_land(x,z),z))
        for z in steps(25,69.468,52):
            path.append((s*125.791,rear_land(125.791,z)-.086,z))
        for a in steps(.041,pi/2,22):
            x=125.791+5.111*(1-cos(a))
            z=69.468+5.111*sin(a)
            path.append((s*x,rear_land(x,z),z))
        for x,y,z in reversed(wing(74.579)[24:-1]):
            if x>131.091:
                path.append((s*min(148.78,x),y,z))
        cord('Grip parting',path,.135,m['seat'],9)
        for x,z in [(96.99,111.723),(26.762,101.128),(28.868,7.932),(109.186,11.816)]:
            # The two lower outer fasteners sit on the return.
            dx=(rear_land(x+.2,z)-rear_land(x-.2,z))/.4
            dz=(rear_land(x,z+.2)-rear_land(x,z-.2))/.4
            normal=Vector((-s*dx,1,-dz)).normalized()
            group('Torx',(s*x,rear_land(x,z)+.033,z),frame(normal))
            disc('Shadow',zero,1.805,.178,m['gap'],T,.073,77)
            ring('Lip',(0,0,.035),1.947,1.624,.184,m['seat'],T,.081,97)
            disc('Head',(0,0,.075),1.343,.17,m['metal'],T,.082,83)
            prism('Socket',[((.703+.144*cos(6*a))*cos(a),(.703+.144*cos(6*a))*sin(a))
                           for a in steps(0,tau,48)[:-1]],.346,m['gap'])
            end()
    group('Rear mark',(0,20.02,65.328),frame(B))
    cord('Inset',[(x,y,0) for x,y in outline(34.396,10.367,.428,7)],.191,m['alloy'],8,True)
    panel('Relief',zero,34.075,10.094,.214,.222,m['etched'],.082,T)
    for i,c in enumerate('VALVE'):
        h=4.27 if i==4 else 6.078
        lettering(c,((i-2)*6.122,3.039-.5*h,.128),h*.791,h,m['housing'],T,bold=True)
    end()
    group('Identification',(-58.573,20.017,31.438),frame(B))
    lettering('STEAM DECK     OLED',(-4.42,8.56,0),42.968,3.643,m['etched'],T)
    for i,t in enumerate(['VALVE CORPORATION      STEAM DECK OLED','HANDHELD SYSTEM     •     512 GB',
                          'INPUT    15 V      3 A     USB TYPE C']):
        lettering(t,(-4.479,3.384-i*3.387,.005),41.771,1.291,m['etched'],T)
    end()
    end()

def openings(obj,centres,w,h,r,depth,axis):
    """One manifold tool for a row of ports with disjoint mouths."""
    basis=frame(axis)
    points=[]
    faces=[]
    for pos in centres:
        k=len(points)
        contour=outline(w,h,r,16)
        n=len(contour)
        for d in [-depth,.691]:
            points.extend(Vector(pos)+basis@Vector((x,y,d)) for x,y in contour)
        faces.extend([tuple(k+i for i in f) for f in strips(2,n)])
        faces.append(tuple(reversed(range(k,k+n))))
        faces.append(tuple(range(k+n,k+n+n)))
    tool=mesh('Apertures',points,faces,m['gap'],False)
    recess(obj,tool)


def speaker_net(w,h,pitch,r):
    # Honeycomb tubing is isolated from the shell; the aperture walls
    # mask its cut edges and the cavity lining is visible through it.
    vertices=[]
    faces=[]
    for j in range(-16,17):
        y=.86599*pitch*j
        if abs(y)>h*.5:
            continue
        for i in range(-4,5):
            x=pitch*(i+.5*(j%2))
            if abs(x)>w/2 or x*x+max(0,abs(y)-(h-w)/2)**2>(w*.537)**2:
                continue
            k=len(vertices)
            for side,depth in [(r,-.27),(r,0),(r*.768,.037),(r*.73,0),(r*.73,-.27)]:
                for a in steps(pi/6,pi/6+tau,6)[:-1]:
                    vertices.append((x+side*cos(a),y+side*sin(a),depth))
            faces.extend(tuple(k+v for v in f) for f in strips(5,6,True))
    mesh('Honeycomb',vertices,faces,m['vent'],False)


def cooling(obj):
    group('Cooling')
    top=[(x,8.77,116.39) for x in steps(-25.82,25.82,10)]
    openings(obj,top,3.916,8.625,1.931,4.083,T)
    for p in top:
        group('Exhaust',p,frame(T))
        panel('Well',(0,0,-3.713),3.951,8.644,1.94,.666,m['pore'],.149,T)
        group('Inset',(0,0,-1.226))
        speaker_net(4.1,8.832,1.224,.707)
        end()
        end()
    rear=[(x,20.006,34.74) for x in steps(34.111,80.91,5)]
    openings(obj,rear,7.925,24.862,3.928,4.53,B)
    for p in rear:
        group('Intake',p,frame(B))
        panel('Well',(0,0,-4.002),7.942,24.936,3.949,.682,m['pore'],.252,T)
        group('Grille',(0,0,-1.34))
        speaker_net(8.023,25.11,1.478,.859)
        end()
        cord('Lip',[(x,y,0) for x,y in outline(7.984,24.901,3.936,21)],.142,m['buttonwall'],8,True)
        end()
    end()


def ports(obj):
    group('Connectors')
    usb_c(obj,(51.117,8.763,116.396),T)
    headphone_jack(obj,(-50.435,8.762,116.39))
    indicator((65.044,8.773,116.389),1.121)
    for x,tag in [(-82.694,'minus'),(-71.4,'plus'),(77.923,'standby')]:
        disc('Seat',(x,8.764,116.304),3.969,.271,m['gap'],T,.121,133)
        disc('Button',(x,8.764,116.572),3.215,.712,
             m['power' if tag=='standby' else 'button'],T,.294,156)
        if tag=='standby':
            legend_power((x,8.764,116.937),1.303,m['buttonwall'])
        else:
            panel('Minus',(x,8.764,116.933),3.216,.691,.304,.041,m['gap'],.018,T)
            if tag=='plus':
                panel('Plus',(x,8.764,116.935),.691,3.216,.304,.041,m['gap'],.018,T)
    # The microSD tray sits on the underside of the unit.
    openings(obj,[(74.92,10.781,.0)],13.971,2.322,1.098,5.371,D)
    panel('Socket',(74.92,10.781,5.146),14.13,2.396,1.061,.565,m['gap'],.16,D)
    panel('Lip',(74.92,10.083,1.254),12.878,.734,.339,1.469,m['buttonwall'],.281,D)
    for j in range(8):
        panel('Terminal',(74.92+(j-3.5)*1.169,11.129,4.661),.698,.484,.206,.781,m['gold'],.197,D)
    end()


def deck_socket_height(x,y):
    return (3.713*soft((122-x)/8.499)+5.12*soft((x-140.331)/10.773)
            +8.32*soft((130.831-x)/11.618)*soft((y-17.734)/9.479))


def deck_key_top(x,y,front):
    lateral=soft((x-117.917)/30.29)
    if front:
        return 116.956-lateral*8.141-.523*soft((y-14)/6)
    return 115.429-lateral*7.531-8.283*soft((y-21.433)/16.117)


def rocker(name,s,shape,finish,lower,front):
    rows=[]
    outline_xy=sampled_rim(eased_contour(shape,14),25)
    mean=(130,13.511 if front else 26)
    for t,scale in [(0,.671),(.013,.727),(.048,.807),(.101,.884),(.217,.954),
                    (.371,.988),(.561,1),(.746,.998),(.816,.987),(.87,.981),
                    (.921,.972),(.959,.958),(.987,.941),(.998,.921),(1,.91)]+[
                    (1,k) for k in steps(.885,.029,27)]:
        row=[]
        for a,b in outline_xy:
            x=mix(mean[0],a,scale)
            y=mix(mean[1],b,scale)
            floor=lower+deck_socket_height(x,y)
            ceiling=deck_key_top(x,y,front)
            row.append((s*x,y,mix(floor,ceiling,t)))
        rows.append(row)
    sections(name,rows,m[finish],True,s<0)


def shoulder_socket(shell,s):
    # Machine a continuous S-shaped seat around the bumper tongue.
    # Its rear return tracks the transition from the flat back to the grip.
    profile_xy=[(105.391,7.214,3.422),(151.7,7.214,4.302),(151.7,43.021,1.19),
                (124.395,43.021,1.731),(116.241,17.928,5.634),(105.391,16.486,3.814)]
    rim=sampled_rim(eased_contour(profile_xy,19),23)
    origin=(131.55,21.17)
    rows=[]
    for e,h in [(1.216,0),(.725,.067),(.398,.243),(.143,.421),(.029,.696),(0,.917),(0,28)]:
        row=[]
        for a,b in rim:
            x=mix(a,origin[0],e/21)
            y=mix(b,origin[1],e/13)+soft((h-3)/11.21)*.57*soft((x-131)/17)
            z=93.71+deck_socket_height(x,y)
            row.append((s*x,y,z+h))
        rows.append(row)
    # Follow the curved grip across the floor of the cut, including the
    # two fillets that rise to meet the lever ends.
    base=rows[0]
    for k in steps(.96,.028,26):
        inset=[]
        for a,b,h in base:
            x=mix(origin[0],abs(a),k)
            y=mix(origin[1],b,k)
            inset.append((s*x,y,93.71+deck_socket_height(x,y)))
        rows.insert(0,inset)
    recess(shell,sections('Cast pocket',rows,m['gap'],True,s<0))
    # Backing just behind the two separate finger levers.
    panel('Damper',(s*132.391,16.773,98.019),21.592,16.216,3.223,9.929,m['gap'],1.691,T)
    cushion('Lever seat',(s*135.008,24.989,95.071),(10.181,11.742,3.616),m['seat'],(.42,.598))
    panel('Bumper lining',(s*114.694,12.219,104.769),16.699,8.2,2.717,14.47,m['gap'],1.869,T)


def triggers(obj):
    group('Shoulder controls')
    for s in [-1,1]:
        shoulder_socket(obj,s)
        bumper=[(106.049,7.834,3.554),(148.337,7.834,5.078),(147.021,16.367,1.527),
                (118.921,21.954,.683),(116.097,16.09,4.012),(106.049,15.874,2.939)]
        trigger=[(119.612,23.207,1.038),(146.777,17.649,1.48),(145.476,37.602,10.764),
                 (124.281,37.741,9.174)]
        rocker('Bumper',s,bumper,'trig',94.335,True)
        rocker('Trigger',s,trigger,'lever',94.119,False)
        for i,y in [(1,14.312),(2,24.628)]:
            # Align the legend to the local slope of the curved trigger.
            x=128.016
            h=deck_key_top(x,y,i==1)
            dx=(deck_key_top(x+.2,y,i==1)-deck_key_top(x-.2,y,i==1))/.4
            dy=(deck_key_top(x,y+.2,i==1)-deck_key_top(x,y-.2,i==1))/.4
            n=Vector((-s*dx,-dy,1)).normalized()
            u=Vector((1,0,s*dx)).normalized()
            group('Shoulder legend',(s*x,y,h+.046),Matrix((u,n.cross(u),n)).transposed())
            lettering(('R' if s>0 else 'L')+str(i),zero,4.219,2.689,m['etched'],T,-10.222*s)
            end()
    # The mould joint runs through the plane behind the top controls.
    cord('Upper split',[(x,15.346,116.187) for x in steps(-106.13,106.13,46)],.138,m['seat'],9)
    end()


def model(variant):
    deck_finishes()
    group('Steam Deck OLED')
    shell=mould()
    triggers(shell)
    cooling(shell)
    ports(shell)
    front_controls(shell)
    rear_body()
    end()
