"""Ray-Ban Meta Wayfarer Gen 2, RW4012 601/71 50-22, open temples.
Front and side outlines laid out from Ray-Ban's orthogonal gallery images.
The printed 150 mm temple length follows the curved centre line.
"""


def finishes():
    m['frame']=paint('Polished black frame','151519',.178,.089,.019,coat=.49)
    m['inside']=paint('Inside gloss','19191d',.243,.112,.052,coat=.31)
    m['arm']=paint('Injected black temple','151519',.204,.083,.036,coat=.43)
    m['optical']=clear_finish('G-15 green','434f38',.82,.155,.47)
    m['facet']=paint('Polished lens bevel','20271e',.121,.118,coat=.33)
    m['sensor']=paint('Camera glass','231934',.092,.47,coat=.53)
    m['diode']=paint('Capture light','706e69',.201,.39,coat=.36)
    m['hinge']=paint('Brushed hinge','acaba8',.299,.82,.069)
    m['rim']=paint('Lens barrel','3d3938',.182,.61)
    m['ink']=paint('Enamel inlay','e7e5db',.246,.23)
    m['mark']=paint('Temple engraving','90908f',.373,.29)
    m['arc']=paint('Lens reflection','633e70',.142,.36,coat=.37)


# Rim and lens contours run clockwise from the bridge, with matched stations
# so the interpolated annuli retain the sharp upper outside corners.
outside=[(.0,15.14),(6.52,16.14),(15,18.82),(27.22,21.77),(40,23.44),
    (53.12,23.69),(65.82,22.85),(71.93,21.83),(72.49,19.64),
    (72.12,12.32),(70.93,10.33),(67.78,8.88),(65.12,5.24),(63.51,-1.63),
    (60.27,-12.97),(56.78,-18.07),(50.56,-20.92),(39,-22.74),
    (27.67,-22.41),(20.32,-19.79),(14.31,-13.46),(9.78,-4.12),(6.09,5.28),
    (3.73,6.99),(0,7.41)]
inside=[(11.46,10.82),(13.21,13.28),(17.76,15.44),(27.56,17.98),(40,19.49),
    (48,19.49),(53,18.83),(56,17.5),(57.88,16.16),
    (59.76,13.45),(60.39,11.59),(60.87,8.72),(60.91,5.68),(60.11,-.87),
    (57.04,-11.18),(53.78,-15.84),(48.27,-18.62),(38.61,-20.04),
    (28.89,-19.67),(22.7,-17.4),(17.87,-12.32),(13.82,-4.08),(11.42,3.87),
    (11.07,6.53),(11.09,8.77)]


def bow(x,z):
    return .00173*x*x-.103*z+.00079*z*z


def lens_sag(x,z):
    return bow(x,z)+.85+.00346*((x-36)**2+(z-.1)**2)-2.17


def contours():
    outer=closed_curve(outside,8)
    inner=closed_curve(inside,8)
    # Normalise to the published boxing dimensions, including the bridge gap.
    left,right=min(p.x for p in inner),max(p.x for p in inner)
    bottom,top=min(p.y for p in inner),max(p.y for p in inner)
    inner=[Vector((11+50*(p.x-left)/(right-left),40.6*(p.y-bottom)/(top-bottom)-20.67)) for p in inner]
    return outer,inner


def rim_and_glass(s):
    outer,inner=contours()
    if s>0:
        eyewire(outer,inner)
    # Lens back and front are independent curved surfaces with a rolled edge.
    glass(s,inner)


def eyewire(outer,inner):
    rows=[]
    # Rolled outside corners, wide front land, and a recessed inner lens stop.
    for t,depth in [(.16,1),(.081,.996),(.032,.951),(.008,.87),(0,.721),
                    (0,.287),(.009,.156),(.027,.081),(.069,.021),(.13,0),
                    (.32,-.008),(.56,-.011),(.81,0),(.893,.012),(.952,.047),
                    (.989,.11),(1,.24),(1,.64),(.991,.803),(.972,.906),(.924,.977),(.86,.999)]:
        row=[]
        for i,(a,b) in enumerate(zip(outer,inner)):
            p=a.lerp(b,t)
            x,z=p
            # Moulded nose rests grow continuously from the bridge on the rear.
            pad=max(0,1-((x-9.4)/6.7)**2-((z-.45)/11.1)**2)**1.53
            ear=max(0,min(1,(x-54)/14))
            thick=5.07+3.42*ear+6.74*pad
            # The first and last bridge landmarks lie on the centre plane.
            # Ease the next 6 mm of the rim into a tangent, unbroken saddle.
            if i>=len(outer)-8 or i==0:
                w=max(0,(t-.16)/.84)
                x=b.x*w
                if 0<i<len(outer) and t<=.16:
                    z=mix(outside[-1][1],outside[0][1],(i+8-len(outer))/8)
            row.append((x,bow(x,z)+depth*thick,z))
        rows.append(row)
    # Share actual vertices across the bridge. Omit the coincident internal
    # wall instead of allowing two rounded frame halves to overlap.
    n=len(outer)
    right=sum(rows,[])
    points=[]
    faces=[]
    mapping={}
    for side in (1,-1):
        for face in strips(len(rows),n,True):
            if face[0]//n<9 and face[0]%n>=n-8:
                continue
            indices=[]
            for idx in face:
                x,y,z=right[idx]
                key=(idx,side if x!=0 else 0)
                if key not in mapping:
                    mapping[key]=len(points)
                    points.append((side*x,y,z))
                indices.append(mapping[key])
            faces.append(indices[::-1] if side>0 else indices)
    mesh('Continuous Wayfarer bridge',points,faces,m['frame'])


def glass(s,inner):
    rings=[]
    for t in steps(.008,1,33):
        row=[]
        for p in inner:
            x=36+(p.x-36)*t
            z=p.y*t
            row.append((s*x,lens_sag(x,z),z))
        rings.append(row)
    lensrows=[[(x,y+1.57,z) for x,y,z in row] for row in reversed(rings)]
    # Front normals point towards -Y.
    sections('G-15 lens',rings,m['optical'],False,reverse=s<0)
    sections('G-15 inside',lensrows,m['optical'],False,reverse=s<0)
    n=len(inner)
    # Explicit centre fans avoid a pinhole in macro shots.
    for layer,offset,flip in [(rings[0],0,s>0),(lensrows[-1],1.57,s<0)]:
        mesh('Optical centre',layer+[(s*36,lens_sag(36,0)+offset,0)],
             [(n,j,(j+1)%n) for j in range(n)],m['optical'],flip=flip)
    sections('Lens edging',[rings[-1],lensrows[0]],m['facet'],False,reverse=s<0)
    cord('Bevel line',[(s*x,bow(x,z)+.87,z) for x,z in inner],.113,m['facet'],10,True)
    if s<0:
        ray_signature(0,.82,m['ink'])
    else:
        lettering('RB',(56.1,lens_sag(56.1,2.51)+1.64,2.51),1.96,1.15,m['mark'],(.33,-1,.09),relief=.008)


def ray_signature(s,size,mat):
    def map_point(u,v):
        if not s:
            return (-49.4+u,lens_sag(49.4-u,14.11+v)-.071,14.11+v)
        y=29+s*u
        x,z,w,h=profile(temple,y)
        return (s*(x+w*.5*(1+.051*(1-(v/(.5*h))**2))+.08),y,z+v)
    # Hand-shaped wire lettering following the lens or temple curvature.
    marks=[[(0,2),(.7,2.69),(1.87,3.12),(2.52,3.17),(2.88,2.81),(2.67,2.35),
       (2.03,1.98),(.82,1.61),(1.59,1.1),(2.46,.47),(3.41,.1)],
       [(1.31,2.42),(.61,-.04)],[(3.71,1.85),(3.34,2.01),(2.86,1.72),(2.58,.99),
       (2.92,.83),(3.6,1.69),(3.42,.83),(3.88,1.06),(4.17,2.16),(4.02,1.03),
       (4.44,1.29),(4.93,2.22),(4.12,-.55),(3.61,-.99),(3.47,-.81),(3.69,-.32),
       (4.12,.33),(5.24,1.69)],[(5.47,1.92),(5.91,2.03)],
       [(6.72,3.54),(5.97,.59)],[(6.19,2.93),(6.76,3.91),(7.68,4.23),(8.14,4.17),
       (8.31,3.82),(8.02,3.4),(7.01,2.83),(7.83,2.88),(8.19,2.42),(7.92,1.84),
       (7.27,1.48),(6.29,1.01)],[(9.42,2.82),(9.09,3.07),(8.56,2.61),
       (8.29,1.99),(8.63,1.86),(9.31,2.8),(9.2,1.86),(9.57,2.17),(9.99,3.16),
       (9.74,2.02),(10.71,3.26),(10.93,3.22),(10.67,2.19),(11.32,2.67)]]
    for stroke in marks:
        fine=[]
        for a,b in zip(stroke,stroke[1:]):
            for t in (0,.5):
                fine.append(map_point((mix(a[0],b[0],t)-5.61)*size,(mix(a[1],b[1],t)-1.66)*size))
        fine.append(map_point((stroke[-1][0]-5.61)*size,(stroke[-1][1]-1.66)*size))
        cord('Ray-Ban script',fine,.093*size,mat,8)


def camera_cluster(s):
    x,z=s*66.3,15.75
    n=Vector((s*.226,-1,-.076)).normalized()
    group('Recording LED' if s<0 else 'Ultra wide camera',(x,bow(x,z)-.126,z),frame(n))
    disc('Module gasket',zero,3.86,.53,m['gap'],T,.17,127)
    ring('Polished rim',(0,0,.16),3.53,3.09,.46,m['rim'],T,.093,126)
    ring('Sensor recess',(0,0,.27),3.12,2.61,.24,m['black'],T,.068,104)
    if s>0:
        optic('Imaging element',(0,0,.27),2.66,.25,m['sensor'],T,127,21)
        ring('IR ring',(0,0,.497),1.43,1.31,.056,m['arc'],T,.013,96)
        disc('Lens well',(0,0,.518),1.24,.061,m['iris'],T,.023,96)
        optic('Lens pupil',(0,0,.553),.78,.23,m['lens'],T,76,16)
    else:
        disc('Diffuser',(0,0,.29),2.67,.28,m['diode'],T,.091,91)
        for j in range(3):
            ring('Fresnel ridges',(0,0,.43),1.09+.38*j,.984+.38*j,.063,m['rim'],T,.018,72)
        optic('Frosted lens',(0,0,.46),2.71,.29,m['smoke'],T,96,21)
    end()


# Centre X, centre Z, thickness and height at successive temple stations.
temple=[
    (13.51,68.22,15.49,7.5,11.92),(14.81,68.37,15.54,7.79,12.21),
    (19.27,68.51,15.48,7.97,12.83),(29.34,68.77,15.61,8.14,13.37),
    (49.19,69.21,15.71,8.41,13.81),(78.32,69.87,14.87,8.34,14.67),
    (94.52,69.77,14.61,7.68,14.63),(102.4,69.27,14.77,6.51,12.27),
    (110.2,68.58,15.22,5.71,9.78),(118.5,67.83,14.41,5.24,8.04),
    (125.2,66.94,12.08,4.74,7.93),(131.32,65.13,8.11,4.61,8.85),
    (136.81,62.83,2.58,4.73,10.27),(141.76,60.89,-4.08,5.22,11.97),
    (146.78,59.86,-10.38,5.61,13.49),(149.81,59.34,-12.67,5.47,10.73),
    (153.31,59.05,-14.13,4.77,6.82),(154.76,59.04,-14.46,2.91,4.27),
    (155.19,59.05,-14.64,.57,1.23)]


def arm(s):
    hinge = (66.71*s,14.37,15.41)
    n = (s,0,0)
    panel('End piece',(s*67.17,11.07,15.62),8.11,11.17,1.67,5.74,m['frame'],1.14,F)
    panel('Hinge pocket',(s*64.41,13.28,15.84),5.44,10.76,1.17,2.11,m['inside'],.69,n)
    for j in (-1,1):
        disc('Knuckle',(s*66.71,14.37,15.41+3.63*j),2.41,2.93,m['hinge'],T,.27,57)
    disc('Steel pin',hinge,1.14,10.44,m['rim'],T,.16,47)
    disc('Screw head',(s*66.71,14.37,20.71),1.76,.42,m['hinge'],T,.17,66)
    panel('Driver slot',(s*66.71,14.37,20.94),2.34,.37,.15,.11,m['alloy'],.036,T,17,steps=4)
    group('Open temple')
    rows=[]
    for y in samples([k[0] for k in temple],8):
        x,z,w,h = profile(temple,y)
        row=[]
        for a,b in outline(w,h,min(w*.402,h*.469,1.61+max(0,y-92)*.026),12):
            # Slight crown in both directions gives a rolling specular edge.
            aa=a*(1+.051*(1-(b/(.5*h))**2))
            row.append((s*x-aa,y,z+b))
        rows.append(row)
    sections('Sculpted temple',rows,m['arm'])
    disc('Pivot lug',hinge,2.31,4.04,m['hinge'],T,.28,58)
    panel('Electronics lid',(s*64.48,24.36,15.54),13.63,9.48,2.45,.86,m['hinge'],.31,(-s,0,0))
    for j in (-1,1):
        disc('Hold down',(s*63.97,24.36+3.8*j,15.54),1.27,.49,m['rim'],n,.139,39)
        panel('Hinge screw slot',(s*63.68,24.36+3.8*j,15.54),1.37,.29,.13,.08,m['alloy'],.029,n,27,steps=3)
    for j in range(2):
        disc('Charging pad',(s*64.07,17.4,13.73+j*3.41),1.03,.48,m['gold'],(-s,0,0),.12,45)
    engraving='RAY-BAN META   RW4012 601/71   50     22     150' if s>0 else 'Made in China       CE      RAY-BAN     |     META'
    lettering(engraving,(s*65.04,55,15.13),39.72,1.16,m['mark'],(-s,.021,0),relief=.012)
    # Metal script on the outward face. Map each stroke to the convex wall.
    ray_signature(s,1.07,m['ink'])
    for y in (46,82):
        x,z,w,h=profile(temple,y)
        disc('MEMS port',(s*(x+.526*w),y,z+3.61),.49,.3,m['gap'],n,.067,26)
        ring('Port rim',(s*(x+.526*w),y,z+3.61),.56,.42,.102,m['rim'],n,.028,36)
    for y in (81.14,92.3):
        x,z,w,h=profile(temple,y)
        panel('Acoustic slot',(s*x,y,z-h*.5),3.67,8.94,1.76,.64,m['gap'],.31,D)
        for i in range(10):
            panel('Speaker guard',(s*x,y+(i-4.5)*.69,z-h*.5-.33),2.96,.22,.102,.16,
                  m['rim'],.068,D,steps=3,bevel=1)
    if s<0:
        panel('Capture button rebate',(-68.54,22.76,22.12),4.18,9.27,1.91,1.1,m['gap'],.48,T)
        panel('Capture button',(-68.54,22.76,22.54),3.81,8.81,1.76,1.49,m['lower'],.63,T)
    else:
        panel('Power switch pocket',(65.02,33.72,15.72),6.34,2.54,1.19,.86,m['gap'],.41,L)
        panel('Slider',(64.69,32.63,15.72),3.36,1.99,.89,.98,m['grey'],.35,L)
    joint('temple-'+('left' if s<0 else 'right'),hinge)
    end()


def model(variant):
    finishes()
    m['lower']=paint('Key finish','202023',.32,.071,.077)
    m['smoke']=clear_finish('Capture cover','120e17',.61,.137)
    for s in (-1,1):
        rim_and_glass(s)
        camera_cluster(s)
        arm(s)
