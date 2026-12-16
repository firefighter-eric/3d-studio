"""Mercedes-AMG G 63, US model year 2027, standard 20 inch wheels.
Stations use the nose of the bumper for zero. The separate bright brush
guard extends forward of that datum. Overall length includes the spare.
"""
from mathutils.geometry import tessellate_polygon

axles=[819,3709.52]
track=1653.54
waist,rail=1179,1867
arch=[(0,895),(171,894),(245,888),(310,863),(360,817),(411,734),
      (486,601),(534,505),(582,412),(618,377)]


def rounded(corners,r,n=10):
    """Round a convex outline, keeping the straight lines between bends."""
    path=[]
    for j,(x,y) in enumerate(corners):
        a,b=corners[j-1],corners[(j+1)%len(corners)]
        d=r[j] if isinstance(r,tuple) else r
        left=min(.47,d/hypot(a[0]-x,a[1]-y))
        right=min(.47,d/hypot(b[0]-x,b[1]-y))
        for t in steps(0,1,n):
            path.append((x+(1-t)**2*left*(a[0]-x)+t*t*right*(b[0]-x),
                         y+(1-t)**2*left*(a[1]-y)+t*t*right*(b[1]-y)))
    return path


def arch_edge(y):
    d=min(abs(y-c) for c in axles)
    return profile(arch,d)[0] if d<618 else 380


def belt(y):
    return profile([(112,1105),(198,1119),(712,1154),(1269,1172),(1460,waist),(4512,waist)],y)[0]


def skin(y,z,s):
    k=bound((z-380)/(belt(y)-380))
    x=862+7*sin(pi*k)-21*soft((k-.93)/.07)-17*soft((.082-k)/.082)
    x-=4.4*soft((824-z)/36)
    x-=32*soft((y-4436)/76)+31*soft((206-y)/94)
    return Vector((s*x,y,z))


def sill_point(y,z,s):
    if z<=waist:
        return skin(y,z,s)
    return Vector((s*(841-89*(z-waist)/(rail-waist)),y,z))


def skins(s):
    group('Shoulder, wheelhouses and arch extensions')
    ys=samples([112,157,198,233,291,368,492,588,715,817,904,1040,1128,1278,
          1375,1500,1760,2344,2606,2908,3157,3307,3491,3675,3890,4025,4156,4297,4369,4450,4512],12)
    rows=[]
    for y in ys:
        l=max(384,arch_edge(y))
        h=belt(y)
        rows.append([skin(y,mix(l,h,t),s) for t in steps(0,1,66)])
    quad('Long side pressing',rows,m['coat'],(s,0,0))
    for c in axles:
        inner=[]
        rolls=[]
        # The flares have a flat crown, two rounded bends and a longer
        # trailing edge. The wheel tub has the same actual section.
        for d in samples([-a[0] for a in reversed(arch[1:])]+[a[0] for a in arch],9):
            h=profile(arch,abs(d))[0]
            run=profile(arch,min(618,abs(d)+.1))[0]-profile(arch,max(0,abs(d)-.1))[0]
            slope=-run/.2*copysign(1,d)
            t=1/sqrt(1+slope*slope)
            dy=slope*t
            y=c+d
            fall=soft((abs(d)-508)/110)
            row=[]
            for w,dist in [(864,51),(899,48),(967,36),(984,27),(991,19),(991.87,11),(990,3),(982,0),(966,-4),(935,-6)]:
                row.append((s*(w-13*fall),y+dist*dy,h+dist*t))
            rolls.append(row)
            inner.append([(s*x,y,h-1) for x in (974-13*fall,942,861,717,564)])
        quad('Flared wheel arch',rolls,m['coat'],(s,0,.7))
        quad('Arch lining',inner,m['lining'],D)
        cord('Wheel arch piping',[r[0] for r in rolls],4,m['black'])
        cord('Inner arch lip',[r[-2] for r in rolls],5,m['black'])
        side=[r[-1] for r in inner]
        mesh('Recess back',side,[tuple(range(len(side)))],m['dark'],False,flip=s<0)
    for y0,y1 in [(218,1424),(3097,4330)]:
        y0=max(y0,200)
        cord('Wing seal',[skin(y,belt(y)-1,s)+Vector((s*4,0,-2)) for y in steps(y0,y1,51)],2.5,m['joint'])
    end()


def hood():
    group('Rising hood and fender shelves')
    def bonnet(y,u):
        k=abs(u)
        t=bound((y-113)/1347)
        width=824+17*t
        h=belt(y)+18*(1-t)*soft((.943-k)/.123)
        rise=32+29*sin(pi*.59*t)
        h+=rise*soft((.846-k)/.289)+8*(1-k*k)
        h-=29*soft((177-y)/64)
        return Vector((width*u,y,h))
    xs=steps(-1,1,130)
    ys=samples([113,123,137,184,283,459,666,926,1161,1392,1460],11)
    quad('Clamshell bonnet',[[bonnet(y,x) for x in xs] for y in ys],m['coat'],T)
    quad('Leading lip',[[bonnet(113,u)+Vector((0,dy,dz)) for dy,dz in
                        [(0,0),(-8,-7),(-12,-18),(-9,-38),(5,-49),(32,-46)]] for u in xs],m['coat'],F)
    for s in (-1,1):
        quad('Fender turn',[[bonnet(y,s),skin(y,belt(y),s),skin(y,belt(y)-12,s)] for y in ys],m['coat'],(s,0,1))
        cord('Fender shut line',[bonnet(y,.801*s)+Vector((0,0,1)) for y in ys],3.4,m['joint'])
        cord('Trailing bonnet gap',[bonnet(1452,u*s) for u in steps(0,1,46)],3,m['joint'])
        cord('Bonnet bead',[bonnet(y,.574*s)+Vector((0,0,1.1)) for y in ys[23:]],3.5,m['coat'])
        # High-mounted front turn indicators sit on separate pads.
        c=bonnet(314,.849*s)
        panel('Indicator pedestal',c+Vector((0,0,-13)),162,282,38,28,m['coat'],8,T)
        panel('Indicator gasket',c,154,274,33,13,m['black'],5,T)
        panel('Indicator base',c+Vector((0,0,10)),145,259,28,15,m['steel'],6,T)
        for j in range(9):
            panel('Marker prism',c+Vector((0,20*j-82,20)),117,11,4,14,m['white'],3,T,steps=5)
        cushion('Raised lens',c+Vector((0,-8,21)),(74,124,31),m['cover'],(.65,.41),14)
    star(bonnet(229,0)+Vector((0,0,3)),(0,-.124,1),37,True)
    end()


def glasswork(position,s,shell,holes):
    """Cut the glass openings into the sheet. No opaque wall behind a pane."""
    # In the front/rear plane the horizontal coordinate is X. On the
    # two flanks it is the longitudinal station.
    def project(u,z,offset):
        if position=='side':
            return sill_point(u,z,s)+Vector((offset*s,0,0))
        t=(z-waist)/(rail-waist)
        if position=='front':
            return Vector((u,1460+390*t-offset-24*max(0,1-(u/850)**2),z))
        return Vector((u,4512-108*t+offset,z))
    points=[]
    paths=[]
    for path in [shell]+[list(reversed(h)) for h in holes]:
        paths.append([Vector((x,y,0)) for x,y in path])
        points.extend(project(x,y,0) for x,y in path)
    faces=tessellate_polygon(paths)
    mesh('Pillars and window openings',points,faces,m['coat'],False,flip=position=='back' or (position=='side' and s<0))
    n=(s,0,.15) if position=='side' else B if position=='back' else F
    for j,path in enumerate(holes):
        x0=sum(x for x,y in path)/len(path)
        y0=sum(y for x,y in path)/len(path)
        panes=[]
        for fraction,offset in [(1.003,-3),(1.001,5),(.994,9),(.976,9),(.966,7),(.955,3),(.944,-6),(.939,-8)]:
            panes.append([project(mix(x0,x,fraction),mix(y0,y,fraction),offset) for x,y in path])
        sections('Window seal',panes,m['trim'],False)
        mat=m['screen'] if position=='front' or (position=='side' and j==0) else m['privacy']
        verts=[project(x0,y0,-4)]+panes[-1]
        count=len(verts)-1
        invert=(verts[1]-verts[0]).cross(verts[2]-verts[0]).dot(Vector(n))<0
        mesh('Window',verts,[(0,i+1,(i+1)%count+1) for i in range(count)],mat,True,flip=invert)
        cord('Glass edging',panes[4],3.5,m['black'],8,True)
    if position=='side':
        cord('A-post reveal',[project(1460+390*u,waist+u*(rail-waist),1) for u in steps(0,1,26)],17,m['coat'])
        cord('D-post reveal',[project(4512-108*u,waist+u*(rail-waist),1) for u in steps(0,1,26)],16,m['coat'])


def greenhouse():
    group('Glasshouse')
    for s in (-1,1):
        glasswork('side',s,[(1460,waist),(4512,waist),(4404,rail),(1850,rail)],[
            rounded([(1603,1267),(2457,1267),(2457,1804),(1919,1804)],(37,65,94,79)),
            rounded([(2654,1267),(3321,1267),(3311,1804),(2654,1804)],(71,72,92,93)),
            rounded([(3527,1267),(4268,1267),(4192,1804),(3472,1804)],(65,62,82,86))])
        cord('D-pillar insert',[sill_point(4340-69*t,1316+446*t,s)+Vector((s*3,0,0))
            for t in steps(0,1,20)],23,m['trim'],14)
    shell=[(-841,waist),(841,waist),(752,rail),(-752,rail)]
    glasswork('front',1,shell,[rounded([(-789,1236),(789,1236),(699,1825),(-699,1825)],(74,74,95,95))])
    glasswork('back',1,shell,[rounded([(-541,1312),(534,1312),(518,1746),(-525,1746)],75)])
    panel('Roof perimeter',(0,3124,1881),1552,2636,97,46,m['trim'],17,T,steps=17)
    cushion('Cab roof',(0,3124,1905),(782,1329,61),m['coat'],(.6,.09),n=128,bands=40)
    for s in (-1,1):
        ribbon('Gutter',[(s*775,y,1879) for y in steps(1819,4426,37)],29,32,m['black'],T,13)
        for j in [0,1]:
            quad('A-pillar return' if not j else 'Tail corner',[
                [(s*(841-t*89),1460+t*390-u*4,waist+t*(rail-waist)) if not j else
                 (s*(841-t*89),4512-t*108+u*4,waist+t*(rail-waist)) for u in steps(-1,1,5)]
                for t in steps(0,1,36)],m['coat'],(s,0,0))
    quad('Cowl',[[ (s*841,1460,waist),(s*841,1458,1241),(s*841,1487,1234)] for s in steps(-1,1,74)],m['coat'],T)
    for k in (-1,1):
        path=[(k*324+t*310,1475+t*6,1292+t*13) for t in steps(-1,1,33)]
        cord('Screen blade',path,9,m['trim'])
        cord('Wiper arm',[(k*324+246,1450,1244),(k*324+118,1450,1287),(k*324,1468,1293)],10,m['black'])
    panel('Camera housing',(0,1791,1780),207,102,23,29,m['trim'],11,(0,-1,.62))
    panel('Inside mirror',(0,1883,1685),237,84,27,41,m['dark'],16,B)
    end()

def star(at,n,r,solid=False):
    group('Three-pointed star',at,frame(n))
    if solid:
        disc('Enamel pad',zero,r,4,m['trim'],T,1.9,99)
    ring('Bright star bezel',zero,r,.893*r,r*.093,m['rim'],T,.033*r,121)
    for k in range(3):
        group('Star arm',zero,Matrix.Rotation(2*k*pi/3,3,'Z'))
        mesh('Facets',[(r*x,r*y,2+r*z) for x,y,z in [(-.131,-.052,.005),(0,.96,.011),
            (.131,-.052,.005),(0,-.073,.134),(0,0,-.045)]],
            [(0,3,1),(1,3,2),(0,1,4),(1,2,4),(2,3,0)],m['rim'],False)
        end()
    end()


def alloys(r,sign,is_front):
    disc('Brake splash shield',(0,0,-102),196,3,m['dark'],T,1.2,96)
    disc('Hub',zero,74,28,m['spoke'],T,8,88)
    ring('Turned lip',(0,0,6),r+6,r-8,6,m['rim'],T,2,151)
    star((0,0,18),T,36,True)
    for k in range(5):
        group('Twin five spoke',zero,Matrix.Rotation(radians(90+72*k),3,'Z'))
        disc('Bolt well',(44,34,14),13,4,m['trim'],T,1.6,48)
        disc('Wheel nut',(44,34,16),10,15,m['spoke'],T,1.5,6)
        for side in (-1,1):
            rows=[]
            face_rows=[]
            for t,y,z,w in [(0,12,-10,29),(.14,23,-8,29),(.21,29,-5,29),(.29,34,-4,28),
                            (.36,37,-4,28),(.66,45,-5,29),(.88,51,-6,33),(.96,52,-7,39),(1,53,-10,52)]:
                x=mix(34,sqrt((r-3)**2-y**2),t)
                rows.append([(x,y*side+u,z+v) for u,v in outline(w,37,5,5)])
                face_rows.append([(x,y*side+u,z+v+18.55) for u,v in outline(w-12,1.5,.68,4)])
            sections('Forged arm',rows,m['spoke'])
            sections('Machined crown',face_rows,m['rim'])
        end()
    disc('Valve stem',(42,206,-12),6,36,m['black'],T,1.92,28)


def hinge(at,axis,width):
    group('External hinge',at,frame(axis))
    panel('Hinge shadow',zero,width,97,8,16,m['black'],3,T)
    panel('Hinge leaf',(0,0,8),width-5,84,7,12,m['coat'],4,T)
    for k in range(3):
        disc('Barrel',(0,(k-1)*27,17),12,25,m['coat'],B,2.1,32)
    disc('Axle',(0,0,17),6,88,m['alloy'],B,1.2,24)
    for side in (-1,1):
        disc('Screw',(side*(width/2-12),0,14),4.5,2.36,m['edge'],T,.82,18)
    end()


def handle(at,axis):
    group('Lock and pull',at,frame(axis))
    panel('Finger pocket',zero,112,78,33,12,m['joint'],5,T)
    for k in (-1,1):
        panel('Handle anchor',(91*k,0,12),32,39,7,29,m['trim'],6,T)
    ribbon('Grip',[(-107,0,24),(-93,0,34),(-71,0,38),(74,0,39),(92,0,37),(105,0,29)],
           29,24,m['black'],T,9)
    disc('Release',(89,0,49),11,6,m['steel'],T,2.2,44)
    panel('Key slot',(89,0,52),2.4,14,.95,1.25,m['trim'],.43,T)
    end()


def sides(s):
    group('Doors and brightwork')
    for j,corners in enumerate([[(1561,511),(2534,511),(2534,waist),(1560,waist)],
                         [(2590,511),(3169,511),(3389,895),(3389,waist),(2590,waist)]]):
        path=rounded(corners,51)
        # Sample the long edges so the gap hugs the sculpted door skin.
        seam=[]
        for a,b in zip(path,path[1:]+path[:1]):
            count=1+int(hypot(a[0]-b[0],a[1]-b[1])/27)
            seam.extend(skin(mix(a[0],b[0],t),mix(a[1],b[1],t),s)+Vector((s,0,0))
                        for t in steps(0,1,count)[:-1])
        cord('Door seam',seam,3.4,m['joint'],8,True)
        y=1561 if j==0 else 2591
        for z in (731,1122):
            hinge(skin(y,z,s),(s,0,0),43)
        handle(skin(2377 if j==0 else 3260,1006,s),(s,0,0))
        if j==0:
            path=rounded([(1487,waist),(2563,waist),(2563,1855),(1870,1855)],57)
        else:
            path=rounded([(2594,waist),(3421,waist),(3390,1855),(2594,1855)],64)
        cord('Upper parting',[sill_point(y,z,s)+Vector((s,0,0)) for y,z in path],3,m['joint'],9,True)
    cord('Front panel reveal',[skin(1464-t*227,1176-396*t,s)+Vector((s,0,0))
         for t in steps(0,1,42)],3,m['joint'])
    # Thin body mouldings have a satin insert and a bright upper land.
    for a,b in [(276,1376),(1601,2256),(2499,2513),(2623,3133),(3411,4402)]:
        row=[skin(y,1009,s)+Vector((s*5,0,0)) for y in steps(a,b,20)]
        ribbon('Protective strip',row,39,16,m['black'],(s,0,0),7)
        ribbon('Bright fillet',[p+Vector((s*8,0,8)) for p in row],10,4,m['steel'],(s,0,0),1.8)
    for y,col in [(447,'amber'),(4261,'tail')]:
        panel('Side marker',skin(y,1007,s)+Vector((s*16,0,0)),236,15,6,6,m[col],2,(s,0,0))
    for text,h,z in [('V8 BITURBO',21,911),('4MATIC',14,884)]:
        lettering(text,skin(1463,z,s)+Vector((s*3.6,0,0)),125 if h==21 else 78,h,m['rim'],(s,0,0),relief=1.6)
    if s>0:
        path=outline(195,164,29,11)
        cord('Filler door',[skin(4275+y,1097+z*.79,s)+Vector((s*1.3,0,0)) for y,z in path],
             2.47,m['joint'],9,True)
    group('Running board')
    panel('Step',(s*868,2260,392),199,1804,36,81,m['black'],16,T)
    panel('Metal step',(s*868,2263,404),215,1833,29,38,m['steel'],12,T)
    for j in range(5):
        panel('Anti-slip rail',(s*(893+16*j),2261,425),8,1747,3,9,m['tire'],3,T,steps=5)
    for z in [384,407]:
        panel('Step rib',(s*975,2261,z),1763,9,4,7,m['rim'],3,(s,0,0))
    for y in [2906,3058]:
        n=Vector((s,0,-.3)).normalized()
        c=Vector((916*s,y,328))
        group('Side exhaust',c,frame(n)@Matrix.Diagonal((1.29,.82,1)))
        lathe('Chromed oval',zero,[(42,-219),(47,-183),(47,55),(46,62),(43,66),(38,66),(36,60),(36,-57)],m['rim'],T,92)
        disc('Inner sleeve',(0,0,43),37,25,m['trim'],T,5,81)
        end()
    end()
    group('Door mirror')
    cushion('Mirror base',(s*862,1635,1238),(62,115,53),m['trim'],(.55,.6))
    ribbon('Stem',[(s*850,1668,1233),(s*914,1654,1279),(s*1002,1647,1302)],66,68,m['black'],B,22)
    cushion('Housing',(s*992,1659,1318),(101.5,111,85),m['coat'],(.72,.79),17,n=72)
    panel('Mirror rim',(s*991,1748,1317),194,139,39,38,m['trim'],14,(-s*.078,1,0))
    panel('Mirror glass',(s*991,1769,1317),174,122,32,6,m['steel'],2,(-s*.078,1,0))
    ribbon('Signal lamp',[(s*(992+92*cos(a)),1659+109*sin(a),1302) for a in steps(-2.29,-.18,40)],
           17,12,m['white'],T,4)
    end()
    end()

def front_lights(s):
    group('Circular Multibeam')
    x=704*s
    panel('Wing front',(x,206,943),359,347,45,172,m['coat'],32,F,steps=22)
    panel('Lamp surround',(x,112,948),333,301,51,27,m['coat'],13,F,steps=24)
    ring('Lamp well',(x,99,949),137,113,19,m['joint'],F,5,128)
    ring('Lamp bezel',(x,91,949),133,119,13,m['rim'],F,4,137)
    disc('Optical chamber',(x,97,949),121,24,m['spoke'],F,5,137)
    ring('Reflector',(x,81,949),116,89,13,m['rim'],F,4,122)
    ring('DRL halo',(x,76,949),113,99,12,m['day'],F,4,122)
    panel('Upper reflector',(x,80,990),157,38,14,16,m['alloy'],7,F)
    panel('Upper optic',(x,70,990),127,27,9,10,m['lens'],4,F)
    for j in (-1,0,1):
        panel('Matrix',(x+j*52,67,944),49,47,11,23,m['steel'],10,F)
        disc('Matrix objective',(x+j*52,52,944),18.9,12,m['lens'],F,4,41)
    panel('Side flash',(x,60,976),173,13,6,6,m['day'],2.65,F)
    panel('Lower channel',(x,62,908),151,11,5,6,m['white'],2.2,F)
    cushion('Lens dome',(x,65,949),(126,31,126),m['cover'],(1.,1.),n=102,bands=54)
    end()


def guard():
    group('Three-part brush guard')
    for s in (-1,1):
        coords=[(0,467),(483,467),(530,464),(558,453),(596,420),(632,407),
                (679,403),(809,403),(846,409),(875,425),(914,467),(925,494),(929,556),
                (929,669),(926,698),(913,714),(891,722),(548,722),(0,722)]
        path=[]
        for x,z in coords:
            y=-63+49*soft((x-464)/466)
            path.append((s*x,y,z))
        cord('Bent tubular rail',path,32,m['guard'],30)
        for z in [462,722]:
            panel('Clamp',(s*500,-57,z),86,89,18,74,m['guard'],15,F)
            for h in [-19,19]:
                disc('Fastener',(s*500,-92,z+h),6,4,m['edge'],F,1.9,8)
        panel('Front strut',(s*498,-24,614),85,371,24,98,m['guard'],17,F)
        panel('Strut web',(s*500,-70,591),72,138,13,16,m['rim'],7,F)
        n=(0,-1,0)
        panel('Lower foot',(s*734,4,438),363,73,28,91,m['guard'],17,n)
    panel('Skid plate',(0,36,401),1092,105,38,136,m['spoke'],25,(0,-1,-.27))
    for j in range(-5,6):
        panel('Rib',(84*j,-29,391),51,35,10,17,m['edge'],5,F)
    end()


def nose():
    group('AMG grille, light buckets and bumper')
    panel('Front cross member',(0,183,907),1710,359,41,117,m['coat'],25,F)
    panel('Grille seal',(0,107,954),1106,327,43,63,m['black'],23,F)
    panel('Grille frame',(0,96,954),1090,318,42,57,m['coat'],21,F)
    panel('Radiator core',(0,77,954),1046,292,46,43,m['gap'],21,F,steps=23)
    for k in range(-6,7):
        z=954+k*19
        panel('Horizontal bar',(0,53,z),1002,6,2,13,m['alloy'],1.8,F,steps=4)
    for s in (-1,1):
        for k in range(7):
            x=s*(46+71.6*k)
            path=[(x*(1-.017*u),34-8*(1-u*u),954+139*u) for u in steps(-1,1,29)]
            ribbon('AMG grille rib',path,17,44,m['black'],F,6)
            ribbon('Bright upright',[(x,y-21,z) for x,y,z in path],9,5,m['rim'],F,2)
        front_lights(s)
        panel('Wing end',(s*848,205,838),120,279,39,177,m['coat'],39,F)
    disc('Radar face',(0,24,955),126,37,m['trim'],F,11,122)
    star((0,6,955),F,120)
    panel('AMG grille plaque',(336,11,991),122,29,6,15,m['dark'],4,F)
    lettering('AMG',(337,2,991),87,14,m['rim'],F,relief=1.4)
    # Front bumper has a separate bridge over the lower cooling grille.
    panel('Bumper',(0,178,591),1871,366,96,318,m['coat'],57,F,steps=21)
    panel('Bumper trim',(0,131,499),1839,176,68,219,m['black'],37,F)
    panel('Underbumper grille',(0,29,570),849,168,15,33,m['gap'],11,F)
    for s in (-1,1):
        panel('Lower intake',(s*721,32,562),348,186,48,55,m['trim'],23,F)
        for x in (623,707,801):
            panel('Louvre',(s*x,7,569),27,154,10,32,m['alloy'],6,F)
        panel('Wraparound bumper',(s*903,211,600),159,344,69,261,m['coat'],65,F)
        for x in (687,842):
            ring('Distance sensor',(s*x,18,673),12,9,4,m['alloy'],F,1.4,34)
    # Visible hollow honeycomb sections inside the bright tubing.
    for j in range(6):
        for i in range(-14,15):
            x=28*i+14*(j%2)
            z=507+j*24
            ring('Honeycomb',(x,9,z),16.53,12.6,16,m['alloy'],F,.68,6)
    disc('Cruise sensor',(-318,-1,574),39,15,m['trim'],F,4)
    disc('Cruise optic',(-318,-7,574),22,12,m['glass'],F,2)
    panel('Plate support',(0,19,684),560,90,12,44,m['black'],6,F)
    guard()
    end()


def rear_lights(s):
    x=s*743
    z=727
    group('Rear LED')
    panel('Rear housing',(x,4519,z),270,112,17,43,m['black'],12,B)
    panel('End lens',(x,4541,z),257,97,15,27,m['tail'],10,B)
    for j in (-1,1):
        panel('Illuminated track',(x,4556,z+20*j),234,13,6,6,m['light'],2.2,B)
    for j in range(-7,8):
        panel('Lens prism',(x+14*j,4556,z),4,21,1,3,m['tail'],.71,B,steps=2,bevel=2)
    panel('Rear cover',(x,4560,z),248,88,16,12,m['redglass'],5,B)
    end()


def tail():
    group('Side-opening tailgate')
    panel('Back wall',(0,4447,818),1736,734,62,137,m['coat'],47,B,steps=18)
    panel('Tailgate reveal',(0,4517,918),1194,511,35,8,m['black'],3.1,B)
    panel('Tailgate skin',(0,4519,916),1182,506,31,26,m['coat'],11,B,steps=18)
    for s in [-1,1]:
        cord('Tailgate channel',[(s*(598-53*u),4514-108*u,waist+u*(rail-waist)) for u in steps(0,1,47)],
             4.2,m['joint'])
        rear_lights(s)
    for z in [797,1222]:
        hinge((568,4528 if z<1000 else 4504,z),B,86)
    handle((-379,4535,988),B)
    lettering('AMG',(751,4521,964),163,23,m['rim'],B,bold=True,relief=2.3)
    lettering('G 63',(-755,4521,964),158,27,m['rim'],B,relief=2.4)
    panel('Stop lamp',(0,4447,1746),561,49,22,31,m['trim'],10,B)
    panel('Stop strip',(0,4464,1743),475,19,9,12,m['light'],5,B)
    # Offset spare, locking band, bright rolled end and a painted carrier.
    group('Spare wheel',(159,4511.87,1162),frame(B))
    disc('Backing plate',zero,303,72,m['dark'],T,21,136)
    lathe('Spare tyre',zero,[(331,43),(378,55),(395,89),(396,257),(371,296),(329,318),(260,256),(276,62)],m['tire'],T,192)
    lathe('Clamping band',zero,[(375,62),(393,68),(405,79),(409,97),(409,117),(408,222),
          (408,268),(403,289),(391,311),(379,322),(363,323),(372,295),(383,262),(383,81)],m['rim'],T,213)
    ring('Seal',(0,0,311),392,375,16,m['black'],T,6,147)
    lathe('Painted cover',zero,[(2,270),(380,268),(387,292),(382,312),(370,328),
          (340,338),(290,343),(232,347),(118,351),(35,351),(.09,351)],m['spare'],T,204,False)
    panel('Central applique',(171,0,348),302,117,16,7,m['alloy'],3,T)
    disc('Centre inset',(0,0,350),74,6,m['black'],T,2.6,96)
    star((0,0,351),T,70,True)
    panel('Latch',(0,-392,177),77,42,9,87,m['alloy'],7,T)
    end()
    panel('Rear bumper',(0,4511,528),1912,258,107,271,m['coat'],91,B,steps=27)
    panel('Bumper lower apron',(0,4510,408),1840,90,42,225,m['spoke'],35,B,steps=18)
    for s in (-1,1):
        panel('Bumper corner seam',(s*626,4644,523),5,101,2,4,m['joint'],1,B)
        panel('Trim bead',(s*732,4645,594),328,14,6,9,m['rim'],4,B)
    panel('Rear step',(0,4528,647),1192,156,17,34,m['dark'],9,T)
    for j in range(-20,21):
        panel('Non-slip rib',(27*j,4522,667),12,119,4,7,m['black'],3,T,steps=3)
    panel('Number plate recess',(0,4636,523),512,196,29,34,m['joint'],14,B)
    panel('Rear number plate',(0,4654,523),348,163,19,9,m['white'],4,B)
    lettering('G 63',(0,4660,523),216,66,m['alloy'],B,relief=2)
    for s in [-1,1]:
        panel('Rear bumper reflector',(s*739,4644,561),216,24,11,13,m['tail'],6,B)
        for x in (419,679,859):
            ring('Bumper sensor',(s*x,4646,508),11.6,9,4,m['edge'],B,1,37)
    panel('Hitch carrier',(0,4351,347),560,185,64,197,m['dark'],34,B)
    panel('Receiver',(0,4519,309),91,85,15,176,m['alloy'],12,B)
    panel('Receiver opening',(0,4607,308),62,61,6,6,m['gap'],2,B)
    end()

def underside():
    group('Ladder chassis and running gear')
    panel('Underfloor',(0,2285,437),1375,3810,113,156,m['dark'],43,T)
    panel('Front shield',(0,704,315),907,950,143,82,m['dark'],36,T)
    panel('Rear tank',(0,3381,348),1103,735,136,188,m['lining'],51,T)
    for s in (-1,1):
        panel('Side member',(s*471,2273,337),99,4095,39,152,m['dark'],24,T)
        panel('Threshold',(s*740,2249,429),187,1758,58,115,m['dark'],41,T)
        panel('Body flange',(s*740,2306,568),153,1679,33,315,m['floor'],32,T)
        # The bright side pipes continue inwards to the silencers.
        panel('Muffler',(s*607,2578,308),194,595,67,134,m['alloy'],42,T)
        for j in (-1,1):
            cord('Exhaust branch',[(s*290,1150,338),(s*373,1652,298),
                 (s*(567+j*47),2307,296),(s*(573+j*48),2842,299),(s*644,2982+j*72,342),
                 (s*775,2982+j*72,365)],32,m['alloy'])
    for j in range(-4,5):
        panel('Cooling channel',(j*90,729,259),23,597,11,11,m['rim'],4,T,steps=5)
    for y in axles:
        disc('Axle tube',(0,y,389),63,1492,m['dark'],(1,0,0),7,66)
        cushion('Differential',(0,y,370),(176,182,148),m['dark'],(.62,.72))
        for s in (-1,1):
            panel('Lower link',(s*605,y,347),268,213,67,61,m['dark'],22,T)
            disc('Damper',(s*576,y+89,548),29,296,m['alloy'],T,6,39)
    disc('Propeller shaft',(0,2283,362),48,2880,m['spoke'],B,6,61)
    end()


def cabin():
    driver_cell(1620,2190,633,1.06,'leather',steering=1,steering_rise=94)
    group('Cabin')
    panel('Door sill',(0,2843,593),1581,2792,76,139,m['floor'],35,T)
    panel('Cargo cover',(0,3943,1080),1531,1020,84,221,m['floor'],41,T)
    panel('Headlining',(0,3132,1857),1499,2500,74,41,m['inlay'],15,T)
    panel('Instrument glass',(183,1884,1118),778,168,13,25,m['glass'],7,B)
    for x in [-612,-133,-45,43,131,611]:
        disc('Dashboard duct',(x,1863,982),44,108,m['trim'],B,6,48)
        ring('Vent surround',(x,1918,982),43,36,9,m['rim'],B,4,56)
        for j in range(-1,2):
            panel('Vent blade',(x,1921,982+j*15),61,6,2,8,m['alloy'],2,B)
    for s in (-1,1):
        for y in [2202,2999]:
            panel('Inner door panel',(s*748,y,989),778,453,44,89,m['leather'],23,(s,0,0))
            panel('Handle',(s*696,y,1062),217,31,14,17,m['spoke'],6,(s,0,0))
        for x in [-53,53]:
            disc('Headrest support',(s*394+x,2424,1426),8,161,m['steel'],T,3,32)
        cushion('Upper headrest',(s*394,2444,1491),(148,91,102),m['leather'],(.44,.52))
        panel('Seat base',(s*394,2164,639),451,488,88,293,m['dark'],52,T)
    for j in [-1,0,1]:
        x=477*j
        cushion('Bench seat',(x,3078,793),(255,289,101),m['leather'],(.51,.31))
        cushion('Bench back',(x,3291,1068),(254,99,337),m['leather'],(.42,.48),98)
        cushion('Rear headrest',(x,3372,1459-60*(j==0)),(132,85,101),m['leather'],(.49,.55))
    end()


def model(variant):
    road_finishes('Iridium silver','bdc0c5')
    m.update({
        'guard':paint('AMG guard','c3c5c9',.22,.72,coat=.23),
        'spare':paint('Spare cover','c7c9cc',.29,.47,coat=.4),
        'cover':tinted('Signal cover','d2d8dd',.31),
        'redglass':tinted('Tail cover','951327',.4),
        'privacy':tinted('Privacy glass','252f35',.635,.125,.16),
        'screen':tinted('Window glass','495454',.416,.098,.12),
        'amber':paint('Amber','e39824',.24,.33),
        'caliper':paint('AMG Red','be1d27',.34,.38)
    })
    underside()
    cabin()
    for s in (-1,1):
        skins(s)
        sides(s)
        for j,y in enumerate(axles):
            rolling_stock(s,y,track,275,50,20,184,j==0,'AMG')
    hood()
    greenhouse()
    nose()
    tail()
