"""US-market Cybertruck Premium AWD with the suspension in Medium.

Millimetres, measured aft from the foremost point of the bumper. Shape
stations and the tilt of the individual folds were estimated using the
Tesla exterior, cargo bed and dimensions chapters. Nominal wheelbase,
overhangs and suspension references use the metric table.
"""
front,rear=878.3,4513.3
axles=[front,rear]
ridge=2375
length=5682.9
step=257
flank=[(283,941),(1510,960),(2612,963),(3660,960),(4860,928),(5632,907)]


def width(y):
    return profile(flank,y)[0]


def crease(y):
    return mix(1025.6,1787.84,y/ridge) if y<ridge else mix(1787.84,shoulder(5632), (y-ridge)/(5632-ridge))


def shoulder(y):
    return 1117.8+(y-285)*.043


def door(s,y,z,dx=0):
    # Two separate bends below the continuous rising shoulder line.
    bend=606+.006*(y-285)
    sx=width(y)+dx-.060*(shoulder(y)-z)-.19*max(0,bend-z)
    if z>shoulder(y):
        sx=width(y)+dx-.384*(z-shoulder(y))
    return Vector((s*sx,y,z))


def hip(s,y):
    return door(s,y,shoulder(y))


def crown(s,y):
    return door(s,y,crease(y))


def fold(name,path,n,mat,t=6,r=2):
    """Press a polygon inward. Keep the broad sheets flat and give only
    the cut edge a rolled finish so its highlight survives close views.
    """
    center=sum([Vector(p) for p in path],Vector(zero))/len(path)
    normal=Vector(n).normalized()
    path=[Vector(p) for p in path]
    direction=Vector(zero)
    for a,b in zip(path,path[1:]+path[:1]):
        direction+=(a-center).cross(b-center)
    if direction.dot(normal)<0:
        path.reverse()
    verts=[]
    ring=[]
    for i,c in enumerate(path):
        left=(path[i-1]-c).normalized()
        right=(path[(i+1)%len(path)]-c).normalized()
        k=(left+right).normalized()
        ring.append(k/max(.3,k.dot(left.cross(normal).normalized())))
    r=min(r,t*.49)
    for a in steps(0,pi/2,5):
        verts.extend(v-normal*(r*(1-cos(a)))+k*r*(1-sin(a)) for v,k in zip(path,ring))
    verts.extend(v-normal*t for v in path)
    count=len(path)
    faces=[(i*count+j,(i+1)*count+j,(i+1)*count+(j+1)%count,i*count+(j+1)%count)
           for i in range(6) for j in range(count)]
    faces+=[tuple(range(count)),tuple(reversed(range(6*count,7*count)))]
    return mesh(name,verts,faces,mat,True,flat=2)


def strip(name,points,thickness,mat):
    cord(name,points,thickness,mat,10)


def side_panels(s):
    group('Cold-formed stainless panels')
    # The triangles outside the doors terminate at the fender extensions.
    for a,b in [(285,1507),(1514,2623),(2630,3642),(3649,3912),(3912,5173),(5173,5632)]:
        stations=steps(a,b,max(8,int((b-a)/39)))
        press=[]
        for y in stations:
            z=606+.006*(y-285)
            if b==1507:
                z=max(z,min(1032,1025+min(1,(y-547)/262,(1164-y)/352)*383))
            elif a==3912:
                z=max(z,min(1073,1063+min(.04,(y-4213)/305,(4822-y)/344)*456))
            elif a==5173:
                z=693+.109*(y-5173)
            bottom=y-68*bound((y-5173)/459) if a==5173 else y
            press.append([door(s,bottom,z),hip(s,y)])
        quad('Facing',press,m['inox'],(s,0,0))
    for a,b in [(1514,2623),(2630,3642),(3649,3912)]:
        c,d=606+.006*(a-285),606+.006*(b-285)
        fold('Lower facet',[door(s,a,424),door(s,b,424),door(s,b,d),door(s,a,c)],(s,0,-.24),m['inox'],12,3)
        strip('Return',[door(s,y,427,1) for y in steps(a,b,12)],3,m['edge'])
    for i,y in enumerate([1510.5,2626.5,3645.5]):
        strip('Door gap',[door(s,y,z,-1.4) for z in [415,606+.006*(y-285),shoulder(y)]],4.7,m['joint'])
        strip('Door hem',[door(s,y-4.1,z,-.88) for z in [425,606+.006*(y-285),shoulder(y)]],1.7,m['inox'])
        for sign in (-1,1):
            fold('Inner return',[door(s,y+sign*3,z,v) for z,v in [(412,0),(shoulder(y),0),
                 (shoulder(y),-99),(412,-99)]],(0,-sign,0),m['dark'],3,1.4)
    panel('Running board',(s*819,2688,346),208,2496,29,164,m['black'],13,T,steps=9)
    fold('Rocker trim',[door(s,y,z,20) for y,z in [(1449,434),(3950,434),(3888,274),(1415,274)]],
         (s,0,-.2),m['liner'],57,5)
    strip('Rocker top',[door(s,y,412,15) for y in steps(1510,3910,68)],5,m['rubber'])
    end()


def arches(s,c):
    group('Flares and wheelhouses')
    back=c>3000
    # A hexagonal arch, not a circular cutout, with an inner liner and
    # a splayed outer flange. First coordinate is the longitudinal offset.
    if not back:
        out=[(258,672),(294,706),(543,1038),(1176,1056),(1515,614),(1513,382)]
        inside=[(366,625),(384,668),(590,963),(1140,978),(1425,592),(1420,328)]
    else:
        out=[(3902,336),(3907,630),(4204,1085),(4831,1104),(5181,694),(5181,331)]
        inside=[(3991,319),(3999,609),(4256,1001),(4784,1018),(5097,649),(5097,331)]
    cases=[]
    for outer,inner in zip(out,inside):
        run=[]
        for t,x in [(0,0),(.024,.23),(.064,.47),(.91,.96),(.987,1),(1,.962)]:
            y,z=mix(outer[0],inner[0],t),mix(outer[1],inner[1],t)
            run.append((s*mix(abs(door(s,y,z)[0])-8,1015.8,x),y,z))
        cases.append(run)
    for a,b in zip(cases,cases[1:]):
        quad('Angled flare',[a,b],m['liner'],(s,0,0))
    for j in range(5):
        a,b=inside[j:j+2]
        quad('Liner return',[[(s*w,y,z) for w in [1009,962,734,599]] for y,z in (a,b)],
             m['lining'],(0,c-a[0],437-a[1]))
        strip('Edge radius',[cases[j][-2],cases[j+1][-2]],3.2,m['rubber'])
    mesh('Wheel tub wall',[(s*598,y,z) for y,z in inside],[tuple(range(len(inside)))],m['dark'],False,flip=s>0)
    # Mud guard on the aft edge, with a moulded rib near the road.
    y=inside[-1][0]
    fold('Splash guard',[(s*x,y+v,z) for x,v,z in [(661,12,595),(997,11,594),(981,77,235),(707,76,249)]],
         B,m['liner'],23,6)
    if back and s>0:
        # Charge port flap in the driver's rear wheel arch trim.
        route=[(4844,1069),(4888,1018),(5084,785),(5027,759),(4801,1021)]
        strip('Charging flap seam',[(1012,y,z) for y,z in route+[route[0]]],3.5,m['trim'])
        ribbon('Charger indicator',[(1013,4933,904),(1013,4994,829)],8,3,m['glass'],R,1)
    for x in (744,922):
        disc('Clip',(s*x,y+66,337),8.6,9,m['black'],B,2,20)
    end()

def side_window(s):
    group('Side window openings')
    def point(y,z,x=0):
        return door(s,y,z,x)
    def top(y):
        return crease(y)-65
    def low(y):
        return shoulder(y)+69
    n=(s,0,.384)
    lead=778
    # Triangular forward quarter, main glass, black B pillar, rear pane
    # and the short trailing pillar share the same lower boundary.
    for a,b in [(285,lead),(lead,ridge),(ridge,3649)]:
        if b==lead:
            fold('A-post foot',[hip(s,285),hip(s,b),crown(s,b)],n,m['inox'],27,4)
        else:
            fold('Door shoulder',[hip(s,a),hip(s,b),point(b,low(b)),point(a,low(a))],n,m['inox'],24,3)
            fold('Roof rail',[crown(s,a),crown(s,b),point(b,top(b)),point(a,top(a))],n,m['inox'],42,4)
    # Each boundary (bottom, top) has its own rake.
    divisions=[(778,778),(1510,1717),(1542,1750),(2386,2375),
               (2536,2604),(2748,2786),(3493,3458),(3649,3612)]
    for j,((a,l),(b,r)) in enumerate(zip(divisions,divisions[1:])):
        glass=j in (0,2,3,5)
        positions=[point(a,low(a)),point(b,low(b)),point(r,top(r))]
        if j:
            positions.append(point(l,top(l)))
        if not glass:
            fold('Gloss pillar',positions,n,m['trim'],47,4)
        else:
            center=sum(positions,Vector(zero))/len(positions)
            pts=[center+(p-center)*1.002 for p in positions]
            mesh('Side glass',pts,[tuple(range(len(pts)))],m['side'] if j!=5 else m['shade'],False,flip=s<0)
        for u,v in zip(positions,positions[1:]+positions[:1]):
            if j==2 and u==positions[1] or j==3 and u==positions[-1]:
                continue
            if j>0 and u==positions[-1] and not glass:
                continue
            strip('Frit',[u,v],6.7,m['trim'])
    for a,b in [(1510,1539),(2627,2664),(3645,3649)]:
        strip('Upright seam',[hip(s,a),point(b,low(b))],3.9,m['joint'])
    for y,z in [(2571,1321),(3557,1399)]:
        at=point(y,z,8)
        panel('Touch pad',at,44,94,8,9,m['black'],3,n)
        panel('Door release',at+Vector(n)*4.9,29,68,7,6,m['glass'],1.8,n)
        panel('Latch witness',at+Vector(n)*8+Vector((0,0,18)),17,2,.9,2,m['grey'],.9,n)
    # The sail stands proud of the bed channel. Its top edge meets
    # the upper roof rail in a continuous line all the way to the gate.
    fold('C-pillar',[hip(s,3649),point(3649,low(3649)),point(3612,top(3612)),crown(s,3649),
         crown(s,5632)],n,m['sail'],38,3)
    strip('Fold radius',[hip(s,y) for y in samples([285,1510,2626,3649,5632],34)],2.3,m['inox'])
    strip('Roof hem',[crown(s,y) for y in samples([285,ridge,3649,5630],19)],3.4,m['sail'])
    end()


def roof_patch(y,t):
    # A very shallow crown carries the reflection across each sheet.
    # The two main planes keep a sharp dihedral at the roof peak.
    z=crease(y)
    edge=crown(1,y)[0]
    return Vector((edge*t,y,z-(1-t*t)*0.001-abs(t)**2*1.9))


def canopy():
    group('Glass canopy and windscreen')
    for y0,y1,fill in [(285,688,'inox'),(688,753,'trim'),(753,2260,'screen'),
              (2260,ridge,'glass'),(ridge,2495,'glass'),(2495,3498,'panorama'),(3498,3672,'glass')]:
        ys=steps(y0,y1,max(6,int((y1-y0)/29)))
        u=.999 if fill=='inox' else .86 if y0>=ridge else .952
        for j,(a,b) in enumerate([(-1,-u),(-u,u),(u,1)]):
            if fill=='inox' and j!=1:
                continue
            xs=steps(a,b,61 if j==1 else 6)
            quad('Skylight' if y0>=ridge else 'Windshield' if y0>300 else 'Hood',
                 [[roof_patch(y,x)+Vector((0,(1-x*x)*46*bound((900-y)/200),0)) for x in xs] for y in ys],
                 m[fill if j==1 else 'trim'],T)
        if y0>300:
            strip('Glass seal',[roof_patch(y0,t)+Vector((0,(1-t*t)*46*bound((900-y0)/200),.2)) for t in steps(-1,1,54)],4.1,m['black'])
    for s in (-1,1):
        strip('Upper side rail',[roof_patch(z,s*.995) for z in samples([687,ridge,3681],50)],7.9,m['trim'])
        strip('Seal',[(roof_patch(y,.95*s)) for y in steps(714,2280,63)],5,m['black'])
        # Thick A and B returns are visible from across the cockpit.
        ribbon('A pillar',[roof_patch(y,.923*s)+Vector((0,0,-44)) for y in steps(725,ridge,33)],74,59,m['dark'],T,13)
        ribbon('Roof liner',[roof_patch(y,.881*s)+Vector((0,0,-37)) for y in steps(ridge,3681,33)],128,61,m['dark'],T,12)
        ribbon('Inner pillar',[door(s,y,z,-49) for y,z in [(2640,1128),(2677,1572),(2686,1723)]],112,71,m['black'],(s,0,.38),9)
    # One long parked wiper, with a separate spring arm and pivot.
    base=roof_patch(780,.899)
    disc('Wiper pivot',base,31,56,m['black'],(0,-.315,1),6,43)
    for h,w,t,name in [(12,33,.917,'Blade'),(27,19,.917,'Aerofoil'),(44,23,.898,'Arm')]:
        ribbon(name,[roof_patch(y,t)+Vector((0,0,h+6*sin(pi*(y-805)/1475))) for y in steps(805,1532 if h>35 else 2280,49)],
               w,14,m['black'],(0,-.315,1),4)
    panel('Camera cluster',(0,2213,1686),289,344,34,64,m['trim'],16,(0,-.319,1))
    for x in (-59,0,59):
        disc('Fascia',(x,2042,1650),24,49,m['black'],F,5,53)
        disc('Camera aperture',(x,2016,1650),17,9,m['lens'],F,3,41)
    end()


def rearview(s):
    group('Triangular door mirrors')
    # Upper swept point, flat foot and chamfered outside corner.
    at=(s*949,1685,1280)
    panel('Mount',at,141,82,17,93,m['trim'],12,(s,0,.22))
    form=[(976,1303),(1027,1461),(1185,1363),(1206.65,1324),(1190,1289),(1004,1289)]
    rows=[]
    for f,y in [(.21,1487),(.76,1531),(.965,1623),(1,1699),(.998,1714),(.97,1722),(.906,1722),(.89,1707)]:
        rows.append([(s*mix(1071,x,f),y+(x-1071)*.091,mix(1355,z,f)) for x,z in form])
    sections('Mirror shell',rows,m['black'],reverse=s<0)
    fold('Mirror optic',[(s*mix(1071,x,.877),1717+(x-1071)*.091,mix(1355,z,.877)) for x,z in form],
         (-s*.091,1,0),m['steel'],6,2)
    for u,v in zip(rows[5],rows[5][1:]+rows[5][:1]):
        strip('Mirror lip',[u,v],3.2,m['black'])
    end()

def fascia(s,t,z,move=0):
    # A shallow flat in the middle, a swept corner and a short outer edge.
    k=bound((t-.645)/.355)
    return Vector((s*t*(913+(z-708)*.047),33+28*t*t+222*k+move,z+27*k))


def nose():
    group('Frunk, light bar and bumper')
    for s in (-1,1):
        us=samples([0,.25,.50,.645,1],17)
        leading=[]
        for t in us:
            p=fascia(s,t,1041)
            p.z+=47*bound((t-.645)/.355)
            leading.append(p)
        # The forward edge of the hood and the bow in the lamp share a
        # plan view. The rear edge exactly follows the rake of the glass.
        rows=[]
        bridge=[]
        for u,p in zip(us,leading):
            q=roof_patch(285,s*u)+Vector((0,46*(1-u*u),0))
            rows.append([p.lerp(q,w) for w in steps(0,1,14)])
            bridge.append([p,fascia(s,u,1011),fascia(s,u,1002)])
        quad('Nose upper',rows,m['inox'],T)
        quad('Upper lamp return',bridge,m['inox'],F)
        for z,h,d,finish in [(999,77,0,'trim'),(990,48,-4,'day'),(985,41,-6,'white'),
                (979,23,-6.8,'day'),(951,8,-4,'edge'),(943,231,-1,'inox'),(711,31,1,'joint')]:
            quad('Front panel',[[fascia(s,t,z,d),fascia(s,t,z-h,d)] for t in us],m[finish],F)
        strip('Edge reveal',[fascia(s,t,712,-1) for t in us],3.3,m['black'])
        # Close the seam behind each lamp at the corner of the fender.
        edge=[hip(s,285),door(s,285,685)]
        quad('Corner cap',[[edge[0],leading[-1],fascia(s,1,1002)],
             [edge[1],fascia(s,1,678),fascia(s,1,708)]],m['inox'],(s,0,0))
        quad('Wrap',[[fascia(s,1,z),door(s,293,z+27)] for z in steps(681,1002,9)],m['inox'],(s,0,0))
        # Horizontal sections run from the central duct, around the corner,
        # and finish at the inner return ahead of the tyre. Keep both
        # knuckles continuous down to the angled skid shield.
        corners=[
            [(606,49,714),(640,53,714),(911,245,736),(925,275,733),(935,324,721),(696,328,692)],
            [(606,39,636),(640,45,635),(928,232,658),(948,268,656),(950,337,653),(694,332,648)],
            [(606,14,628),(640,17,628),(942,221,651),(966,251,649),(966,351,648),(694,342,641)],
            [(606,12,608),(640,16,608),(941,220,628),(968,253,626),(968,350,624),(694,340,622)],
            [(606,25,444),(633,29,443),(922,237,456),(953,263,451),(964,343,450),(692,342,438)],
            [(606,51,399),(621,56,398),(906,267,412),(946,279,408),(956,341,406),(692,341,403)],
            [(601,143,366),(620,148,366),(884,282,371),(922,295,372),(941,345,363),(692,343,354)]]
        for j in range(6):
            for i in range(5):
                quad('Bumper fold',[[(s*x,y,z) for x,y,z in row[i:i+2]] for row in corners[j:j+2]],
                     m['trim' if j==0 else 'alloy' if j==1 else 'liner' if j<5 else 'black'],
                     (s*.47,-1,0) if i<=2 else (s,0,0) if i==3 else B,smooth=False)
        fold('Corner closure',[(s*x,y,z) for x,y,z in corners[-1]],D,m['liner'],13,4)
        strip('Bumper shoulder',[(s*x,y,z) for x,y,z in corners[2][0:5]],3.1,m['liner'])
        fold('Ahead of tyre',[(s*x,y,z) for x,y,z in [(691,310,432),(946,321,444),
              (944,377,296),(701,377,299)]],F,m['dark'],22,4)
        panel('Bumper end cap',(s*825,306,574),161,299,23,157,m['black'],9,F)
        panel('Wing lining',(s*748,353,703),243,351,27,121,m['lining'],12,F)
        group('Headlamp',(s*539,39,666),frame((s*.05,-1,0)))
        panel('Lamp surround',zero,289,64,7,28,m['black'],4,T)
        panel('Reflector',(0,0,14),251,41,5,9,m['edge'],3,T)
        for i in range(-5,6):
            panel('Emitter',(18*i,0,20),15,32,2,6,m['white'],1,T,steps=3)
        panel('Cover lens',(0,0,26),248,42,7,6,m['lamp'],2,T)
        end()
        strip('Marker',[(s*(670+209*v),48+146*v,670+19*v) for v in steps(0,1,16)],6,m['amber'])
        ribbon('Side flasher',[(s*945,259,681),(s*953,327,682)],16,13,m['amber'],(s,0,0),4)
        strip('Tow eye',[(s*(510+x),y,z) for x,y,z in [(-47,146,452),
                (-52,49,413),(-36,24,407),(36,24,407),(52,49,413),(47,146,452)]],15,m['alloy'])
    panel('Central bumper',(0,173,568),1261,275,19,296,m['black'],13,F)
    panel('Bumper bridge',(0,91,594),1274,69,7,160,m['liner'],6,F)
    panel('Air dam rim',(0,81,408),1243,34,9,94,m['liner'],8,F)
    panel('Skid plate',(0,233,360),1219,354,26,36,m['dark'],11,(0,-.272,-1))
    panel('Forward camera recess',(0,15,665),153,48,8,26,m['trim'],4,F)
    disc('Camera inset',(0,7,665),21,13,m['alloy'],F,3,36)
    disc('Camera window',(0,4,665),14,8,m['lens'],F,3,48)
    panel('Intake',(0,24,485),1265,148,14,31,m['gap'],6,F)
    for j in range(-14,15):
        panel('Vertical fin',(41*j,10,486),5,138,2,16,m['alloy'],2,F,steps=2,bevel=2)
    for j in range(6):
        panel('Intake slat',(0,9,425+24*j),1240,6,2,17,m['black'],2,F,steps=3)
    panel('Camera cowl',(0,13,577),336,82,5,24,m['liner'],4,F)
    end()


def rail_z(y):
    return crease(y)-31


def vault():
    group('Load bed')
    # Floor width, useful length and end heights follow the AWD chart.
    start=3694
    stop=start+1824.6
    z=808
    panel('Bed pan',(0,4606,z-62),1479,1850,25,104,m['liner'],8,T)
    for i in range(-7,8):
        for a,b in [(start+23,4721),(4742,stop-38)]:
            panel('Raised channel',(i*83,(a+b)/2,z-3),38,b-a,11,23,m['black'],8,T,steps=6)
    panel('Underfloor lid seal',(0,4732,z-4),1279,9,4,9,m['gap'],2,T)
    panel('Latch surround',(0,5413,z+3),148,59,12,12,m['trim'],5,T)
    panel('Handle',(0,5417,z+12),109,27,6,16,m['alloy'],5,T)
    panel('Cab rear wall',(0,3611,972),1664,659,22,163,m['dark'],11,B)
    panel('Rear window',(0,3613,1426),1341,277,31,18,m['shade'],8,B)
    panel('Window header',(0,3609,1560),1482,89,13,111,m['trim'],9,T)
    for s in (-1,1):
        panel('Cab back jamb',(s*697,3603,1412),153,282,13,117,m['trim'],7,B)
        panel('Rear glass lower seal',(s*365,3618,1292),730,25,6,93,m['trim'],5,B)
        ys=steps(3654,5511,33)
        side=[]
        for y in ys:
            q=crown(s,y)
            rail_y=y+107*soft((y-5410)/101)
            side.append([crown(s,rail_y),(s*716,rail_y,crease(rail_y)-5),(s*694,rail_y,crease(rail_y)-20),(s*694,y,q.z-68),
                         (s*746,y,q.z-117),(s*746,y,z+260),(s*647.7,y,z+219),(s*647.7,y,z-13)])
        for i in range(7):
            quad('Upper rail' if i<2 else 'Moulded liner',[row[i:i+2] for row in side],
                 m['liner' if i<=1 else 'black'],T if i==0 else (-s,0,0))
        for h,r,name in [(29,8,'trim'),(57,6,'edge'),(116,9,'day'),(177,9,'alloy')]:
            x=687 if h<90 else 741
            strip('Rail insert',[(s*x,y,crease(y)-h) for y in steps(3700,5482,37)],r,m[name])
        # Fill the outside of the cargo box where it runs over the axles.
        panel('Bed support',(s*804,4476,1170),117,1490,29,169,m['lining'],13,T)
        for y in (3818,5393):
            panel('Tie-down recess',(s*646,y,z+101),121,95,13,5,m['trim'],2,(-s,0,0))
            ring('Tie-down',(s*635,y,z+101),37,27,17,m['edge'],(-s,0,0),4,39)
            fold('Anchor access',[(s*x,y+d,crease(y+d)+.3) for x,d in [(743,-44),(787,-44),
                 (787,44),(743,44)]],(0,.14,1),m['black'],9,2)
    # The cover is part-open like the illustration in the Exterior chapter.
    for j in range(21):
        y=3690+j*39
        panel('Slat',(0,y,rail_z(y)),1400,38.64,5,32,m['slat'],4,(0,.141,1),steps=4)
        strip('Tonneau step',[(x,y+15,rail_z(y)+13) for x in (-682,682)],2.2,m['black'])
    for j in range(3):
        y=5547-52*j
        n=(0,.14,1)
        center=Vector((814,y,crease(y)-1))
        panel('Release switch',center,61,49,7,8,m['black'],3,n)
        if j:
            a=(-1)**j
            fold('Switch arrows',[(814+x,y+d*a,crease(y+d*a)+4) for x,d in [(-13,-8),(13,-8),(0,11)]],
                 n,m['grey'],1,.4)
        else:
            panel('Gate icon',center+Vector(n)*5,27,15,4,1.5,m['grey'],.7,n)
    end()

def gate():
    group('Tailgate and rear lamps')
    # The stainless tailgate is raked, with its top edge set farther aft
    # than the sill. The dark pressure seal wraps the two outer corners.
    n=(0,1,-.117)
    panel('Gate core',(0,5523,1003),1693,628,14,78,m['black'],8,n)
    fold('Stainless face',[(s*x,y,z) for s,x,y,z in [(1,907,5627,1228),(-1,907,5627,1228),
         (-1,872,5570,729),(1,872,5570,729)]],n,m['inox'],52,5)
    panel('Lamp carrier',(0,5604,1280),1811,121,9,74,m['trim'],5,n)
    for s in (-1,1):
        strip('Tailgate seal',[(s*(885-27*t),5627-58*t,1221-t*479) for t in steps(0,1,27)],3.8,m['joint'])
    panel('Tail light bar',(0,5642,1282),1453,32,6,14,m['tail'],4,n)
    panel('Illuminated band',(0,5652,1287),1437,8,3,4,m['light'],1,n)
    panel('Stop light',(0,5650,1322),465,11,3,6,m['tail'],2,n)
    panel('Gate latch',(0,5643,1256),164,27,5,9,m['black'],4,n)
    disc('Reverse camera',(0,5653,1256),14,11,m['lens'],B,3,37)
    for s in (-1,1):
        x=817*s
        panel('Lamp wing',(x,5647,1279),169,51,5,13,m['tail'],4,n)
        for j in range(-7,8):
            panel('Chevron optic',(x+j*10.6,5656,1286),5,29,1,4,m['light'],1,n,-13*s,3,2)
        panel('Outer reflector',(x,5595,686),137,36,7,13,m['tail'],3,n)
        for y1,y2,z,finish in [(5191,5534,681,'joint'),(5402,5552,716,'light')]:
            ribbon('Reflector',[(s*884,y,z+(y-y1)*.08) for y in steps(y1,y2,11)],19,28,m[finish],(s,0,0),7)
        fold('Return',[(s*x,y,z) for x,y,z in [(907,5632,1332),(882,5568,726),(860,5154,678),
             (891,5112,1061)]],(s,0,0),m['inox'],35,3)
        # Upper step with a gap in the centre for the number plate.
        # Beneath it the departure face slopes back to the chassis.
        fold('Corner platform',[(s*x,y,641) for x,y in [(350,5308),(908,5127),
             (951,5558),(931,5676),(351,5682.9)]],T,m['liner'],148,8)
        fold('Quarter valance',[(s*x,y,z) for x,y,z in [(935,5103,634),(948,5641,631),
             (910,5624,491),(853,5534,387),(895,5154,321)]],(s,-.046,-.035),m['black'],151,6)
        fold('Lower facet',[(s*x,y,z) for x,y,z in [(210,5648,499),(911,5658,501),
             (868,5551,363),(214,5571,346)]],(0,1,-.39),m['liner'],238,5)
        for j in range(19):
            panel('Grip',(s*(387+29*j),5579,641),11,141,4,7,m['liner'],3,T,steps=6)
        # Short illuminated corner segments carry round the edge.
        panel('Rear marker',(s*797,5611,680),155,26,5,16,m['tail'],3,B)
        ribbon('Wing marker',[(s*899,y,705+.112*(y-5352)) for y in (5352,5506)],24,21,m['tail'],(s,0,0),5)
        fold('Gate corner',[(s*x,y,z) for x,y,z in [(909,5644,1338),(879,5572,728),
             (871,5514,741),(900,5524,1324)]],(s,0,0),m['sail'],46,3)
        panel('Tailgate jamb',(s*821,5516,1024),52,599,9,93,m['trim'],7,n)
        fold('Gate side trim',[(s*x,y,z) for x,y,z in [(905,5644,1338),(908,5627,1223),
             (882,5571,729),(858,5574,728),(889,5646,1338)]],B,m['sail'],18,2)
    panel('Lower fascia',(0,5418,422),1421,174,26,355,m['liner'],12,B)
    panel('Plate well',(0,5506,602),1825,208,14,151,m['liner'],8,B)
    panel('Rear plate mount',(0,5598,599),344,166,11,36,m['alloy'],7,B)
    for x in (-93,93):
        for z in (545,651):
            ring('Plate thread',(x,5624,z),9,5,8,m['edge'],B,1.8,25)
    panel('Plate sill',(0,5607,498),749,49,9,147,m['liner'],7,B)
    panel('Tow cover',(0,5602,421),540,146,14,78,m['black'],6,B)
    end()


def tire_blocks():
    """Six interlocking rows with alternating kick on the shoulders.
    Generate the tread blocks together instead of hundreds of loose objects.
    """
    verts=[]
    faces=[]
    for s in (-1,1):
        for j in range(3):
            for k in range(76):
                a=tau*(k+.31*j+.23*s)/76
                twist=(-1)**(k+j)
                # Cross-sections run from one shoulder to the next. Cut
                # two staggered 2 mm deep sipes into each raised lug.
                xs=[(-1,0),(-.87,0),(-.46,0),(-.42,.31),(-.385,2.2),(-.33,2.1),
                    (-.292,0),(.26,0),(.31,1.92),(.36,2),(.4,.24),(.44,0),(.87,0),(1,0)]
                pattern=[(-18,11,0),(-16.5,12.1,0),(-11,14,1.16),(-4,14,1.52),
                         (2,14,-1.43),(9,14,.22),(14,12,0),(16.7,10,0),(18,9,0)]
                prev=[]
                for u,span,shift in pattern:
                    z=20.5+j*40.7+u
                    outer=439.25-.024*max(0,z-89)**2
                    row=[]
                    for x,d in [(-1,8)]+xs+[(1,8)]:
                        r=outer-max(d,1.41*bound((abs(u)-16)/2),1.06*bound((abs(x)-.87)/.13))
                        q=a+(span*x+twist*(u*.29+shift*(1-x*x)))/437
                        row.append(len(verts))
                        verts.append((r*cos(q),r*sin(q),s*z))
                    if prev:
                        for h in range(len(row)-1):
                            face=(prev[h],prev[h+1],row[h+1],row[h])
                            faces.append(face if s>0 else face[::-1])
                    else:
                        faces.append(tuple(row[::-s]))
                    prev=row
                faces.append(tuple(prev[::s]))
    mesh('Individual tread blocks',verts,faces,m['tread'],False)


def cyber_wheel(s,y):
    group('20 inch all terrain',(s*886,y,439.25),frame((s,0,0)))
    form=[(247,-116),(267,-124),(312,-135),(353,-138),(384,-136),(420,-122),
          (427,-109),(431,-94),(433,-90),(433,-66),(432,-52),(433,-39),(433,-21),(433,0)]
    lathe('LT285/65R20',zero,form+[(r,-h) for r,h in reversed(form[:-1])],m['tire'],T,192)
    tire_blocks()
    for r in (304,313,353,369):
        ring('Sidewall rib',(0,0,137.3),r+1,r-1,3,m['tread'],T,.57,136)
    for j,char in enumerate('LT285/65R20'):
        a=radians(2.7*(5-j))
        lettering(char,(-335*sin(a),335*cos(a),138.3),10,15,m['tread'],T,2.7*(5-j),relief=1.01)
    # Seven moulded spokes also register with the relief on the sidewall.
    group('Rim and aerodynamic face',(0,0,126))
    lathe('Wheel barrel',zero,[(233,-249),(257,-248),(259,-8),(266,-6),(268,1),(267,5),
          (259,6),(255,3),(245,-7),(234,-18)],m['alloy'],T,167)
    brake_pack(188,pi if y>3000 else 0,None)
    disc('Backplate',zero,243,9,m['black'],T,3.5,104)
    disc('Centre cap',(0,0,51),87,33,m['cap'],T,4,7)
    disc('Medallion',(0,0,68),49,8,m['liner'],T,2,7)
    ring('Hub border',(0,0,73),46,42,4,m['edge'],T,1.9,7)
    for k in range(7):
        group('Aero spoke',zero,Matrix.Rotation(.5*pi+tau*k/7,3,'Z'))
        # Deep sides and a narrow bevel around each trapezoid.
        sections('Moulded spoke',[[(x,y,z) for x,y in [(r,-u),(r,u),(54,v),(54,-v)]]
            for r,u,v,z in [(302,33,23,14),(306,39,27,19),(285,38,28,48),
                            (283,35,25,51),(81,24,21,66)]],m['cap'])
        fold('Blade facet',[(78,-19,65),(283,-28,52),(283,28,52),(78,19,65)],T,m['pad'],5,2)
        fold('Inset',[(87,25,51),(249,39,45),(246,94,43),(195,163,43),(174,176,44),(75,58,51)],T,m['cap'],36,4)
        fold('Spoke end',[(285,-33,47),(306,-33,22),(306,33,22),(285,33,47)],(.9,0,.47),m['pad'],4,1)
        # Raised arrow-shaped indexing blocks, eight beside each blade.
        for j in range(-3,5):
            t=(j-.5)*.106
            group('Side grip',zero,Matrix.Rotation(t,3,'Z'))
            fold('Raised lug',[(365,-13,9),(409,-17,-.2),(417,11,-3),(377,15,11)],(.2,0,1),m['tread'],12,2)
            end()
        end()
    end()
    end()

def platform():
    group('Skid plates, battery enclosure and suspension')
    panel('Battery enclosure',(0,2675,335),1652,2621,63,156,m['dark'],19,T)
    for y in axles:
        panel('Subframe',(0,y,451),1210,909,143,320,m['dark'],49,T,steps=20)
        for s in (-1,1):
            disc('Half shaft',(s*600,y,435),42,495,m['edge'],(s,0,0),3,53)
            for k in (-1,1):
                strip('Control arm',[(s*464,y+309*k,354),(s*745,y+137*k,337),(s*815,y,360)],32,m['alloy'])
            disc('Strut',(s*621,y,621),33,468,m['edge'],T,6,56)
            for j in range(7):
                disc('Air spring',(s*621,y,679+31*j),74,40,m['lining'],T,15,48)
    for s in (-1,1):
        for x in (306,717):
            panel('Longitudinal rib',(s*x,2720,269),98,2406,44,24,m['liner'],7,T)
        for j in range(10):
            disc('Fastener',(s*786,1600+j*245,260),12,5,m['edge'],D,2,6)
    panel('Front trunk inner',(0,887,831),1269,1369,114,355,m['dark'],34,T)
    panel('Lower fascia',(0,396,494),1219,681,57,211,m['liner'],13,T)
    end()


def cockpit():
    group('White dash and black cabin')
    panel('Floor',(0,2550,510),1701,2290,31,181,m['floor'],29,T)
    for s in (-1,1):
        for center,w in [(2090,1114),(3138,930)]:
            panel('Door lining',(s*824,center,923),w,511,43,107,m['leather'],27,(s,0,0))
            panel('White insert',(s*763,center,1030),w-100,132,18,32,m['white'],13,(s,0,0))
            panel('Armrest',(s*724,center,901),465,63,19,125,m['black'],17,(s,0,0))
            panel('Window control',(s*731,center-132,935),51,93,9,16,m['trim'],6,T)
            strip('Speaker seam',[(s*764,y,1134) for y in steps(center-w/2,center+w/2,16)],4,m['edge'])
    for x,y,w in [(-422,2216,249),(422,2216,249),(-498,3121,241),(0,3121,231),(498,3121,241)]:
        cushion('Seat squab',(x,y,701),(w,258,74),m['leather'],(.45,.42),n=72)
        cushion('Seat back',(x,y+153,1027),(w,94,329),m['leather'],(.43,.69),102,n=76)
        cushion('Seat center',(x,y+68,1001),(w*.73,39,271),m['inlay'],(.38,.43),89)
        cushion('Head restraint',(x,y+266,1380 if x else 1334),(141,85,114),m['leather'],(.47,.48),19)
        for s in (-1,1):
            cushion('Shoulder pad',(x+s*w*.817,y+64,1033),(46,76,271),m['leather'],(.61,.69),81)
            strip('Seam',[(x+s*w*.674,y+38+u*.287,1031+u) for u in steps(-237,248,24)],2,m['alloy'])
            disc('Support',(x+s*67,y+263,1318),7,121,m['steel'],T,2,26)
    panel('Console',(0,2143,683),329,968,24,349,m['leather'],18,T)
    panel('Console cover',(0,2309,876),326,438,33,62,m['inlay'],18,T)
    for x in (-65,65):
        disc('Cup holder',(x,2014,855),58,12,m['trim'],T,3,36)
        ring('Cup holder ring',(x,2014,864),60,54,9,m['alloy'],T,1.8,49)
    panel('Second row display',(0,2642,806),273,166,12,37,m['black'],6,(0,1,.43))
    panel('Rear display cover',(0,2660,814),253,149,9,8,m['glass'],3,(0,1,.43))
    panel('Upper dash',(0,1407,1118),1681,777,73,117,m['floor'],27,T)
    panel('Instrument face',(0,1715,1046),1610,142,23,202,m['white'],15,B)
    panel('Outlet',(0,1819,1110),1472,14,5,7,m['trim'],3,B)
    panel('Screen',(0,1870,1114),450,261,10,27,m['black'],7,(0,1,.196))
    panel('Cover glass',(0,1884,1117),445,255,8,6,m['glass'],2,(0,1,.196))
    group('Steer-by-wire',(410,1936,1072),frame((0,1,.47)))
    outline_points=[(x,y,0) for x,y in outline(358,242,104,17)]
    cord('Steering wheel',outline_points,19,m['leather'],18,True)
    disc('Hub',(0,0,-68),61,162,m['black'],T,7,53)
    panel('Airbag',zero,167,149,41,78,m['leather'],17,T)
    panel('Spokes',(0,16,-13),348,67,19,35,m['black'],8,T)
    for s in (-1,1):
        disc('Scroll wheel',(s*111,19,12),16,27,m['edge'],B,2,35)
        for j in range(-1,2):
            panel('Control key',(s*141,18+j*16,6),20,10,3,5,m['trim'],2,T)
    lettering('TESLA',(0,12,40),86,11,m['grey'],T,relief=.73)
    end()
    panel('Rear-view mirror',(0,2294,1569),246,83,14,22,m['black'],9,B)
    panel('Reflector',(0,2306,1569),239,73,11,4,m['edge'],2,B)
    end()


def model(variant):
    road_finishes('Stainless base','b5b6b6')
    m.update({
        'inox':paint('Brushed steel','c5c4c1',.374,.763,.119,'brush',coat=.065),
        'sail':paint('Upper stainless sheet','bdbfbe',.382,.746,.10,'brush'),
        'slat':paint('Vault shutter','464749',.442,.6),
        'liner':paint('Moulded cladding','343536',.49,.13,.195),
        'cap':paint('Wheel cover','48484a',.41,.35,.163),
        'pad':paint('Spoke face','59595a',.36,.45),
        'tire':paint('All terrain','1d1e1f',.722,.021,.2),
        'shade':tinted('Rear privacy glass','1c2432',.673,.134,.135),
        'panorama':tinted('Glass canopy','19212e',.66,.123,.197),
        'amber':paint('Marker','cf7d26',.29,.18,glow=.084)
    })
    platform()
    nose()
    canopy()
    cockpit()
    vault()
    gate()
    for s in (-1,1):
        side_panels(s)
        side_window(s)
        rearview(s)
        for c in axles:
            arches(s,c)
            cyber_wheel(s,c)
