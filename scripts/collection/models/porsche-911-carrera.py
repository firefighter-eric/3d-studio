"""992.2 Carrera Coupé, UK configurator 9921B2. Dimensions in mm.
The glass, doors, bonnet and fenders share stations. Heights follow the
white-room side elevation, with a correction for the nearer wheel plane.
"""

from math import acos, asin

axles=[(1016,335.3,387),(3466,357.25,404)]
# Station, centre, roof edge (x,z), sill (x,z), fender crest (x,z),
# shoulder half width and height. Small stations roll the two end caps.
stations=[
    (0,512,455,516,564,519,692,525,825,481),
    (6,539,455,543,564,547,692,549,838,482),
    (24,563,457,570,564,571,692,575,853,485),
    (60,584,460,592,566,599,690,603,864,496),
    (142,622,477,636,572,660,686,672,872,521),
    (274,681,511,702,596,739,684,759,883,556),
    (424,736,543,753,607,801,687,826,891,579),
    (627,786,560,797,629,843,695,862,899,553),
    (865,833,571,831,634,860,705,875,903,518),
    (1087,872,590,862,646,876,717,891,900,510),
    (1270,901,622,883,671,887,736,899,889,523),
    (1390,924,647,893,688,882,748,889,876,564),
    (1534,997,655,949,705,869,757,876,860,611),
    (1724,1096,634,1050,720,862,761,863,846,653),
    (1948,1203,609,1147,728,861,765,854,836,663),
    (2154,1268,595,1206,728,864,764,858,829,645),
    (2398,1298,585,1235,724,873,758,867,827,614),
    (2511,1302,582,1239,722,878,756,873,829,608),
    (2700,1297,574,1234,716,886,752,881,833,622),
    (2940,1276,560,1215,709,898,750,899,852,643),
    (3154,1244,544,1180,700,913,746,925,891,666),
    (3384,1197,531,1123,680,934,744,944,921,664),
    (3538,1155,516,1084,656,954,733,942,926,635),
    (3695,1112,502,1043,649,954,736,924,925,608),
    (3916,1046,500,1007,656,950,741,926,917,595),
    (4140,978,528,973,655,934,755,910,902,568),
    (4310,925,566,920,668,907,761,893,886,553),
    (4410,891,593,885,679,879,761,866,876,536),
    (4470,865,606,859,685,855,761,846,864,514),
    (4517,848,614,846,692,841,759,835,854,503),
    (4538,823,614,821,692,817,761,814,839,494),
    (4542,809,614,806,692,804,756,801,839,492),
]
cache={}


def at(s):
    if s not in cache:
        cache[s]=profile(stations,s)
    return cache[s]


def sweep(s,x):
    # Cubic plan-view corner wraps terminate before the wheel openings.
    u=abs(x)/900
    return s + (166*u*u+153*u**6)*soft(1-s/612) - (199*u*u+137*u**6)*soft((s-3897)/645) - 9*soft((s-4480)/62)


def lamp_basis(sign):
    c=Vector((sign*666,349,703))
    w=Vector((sign*122,29,3))
    h=Vector((sign*7,151,121))
    n=w.cross(h).normalized()*sign
    return c,w,h,n,Matrix((w,h,n)).transposed().inverted()


sockets={s:lamp_basis(s) for s in (-1,1)}


def vertex(x,s,z):
    p=Vector((x,sweep(s,x),z))
    if 430<abs(x) and s<635 and z>478:
        c,_,_,n,basis=sockets[1 if x>0 else -1]
        a,b,d=basis@(p-c)
        r=hypot(a,b)
        if r<1.56:
            p-=n*(d+13*soft((1.04-r)*5))*(1-soft((r-.99)/.57))
    return p


def crown(s,u):
    z,x,h=at(s)[:3]
    # The two inset valleys alongside the short front lid.
    a=abs(u)
    press=12*exp(-((a-.84)/.055)**2)*soft((s-85)/355)*soft((1478-s)/198)
    return vertex(x*u,s,z+(h-z)*(.47*a*a+.53*a**4)-press)


def flank(s,v,sign):
    _,x,h,x1,z1=at(s)[:5]
    dome=soft((s-1280)/661)*soft((3890-s)/573)
    u=v+(.23+.15*dome)*v*(1-v)
    z=mix(h,z1,v)+dome*24*v*(1-v)
    return vertex(sign*mix(x,x1,u),s,z)


def outer(s,t,sign):
    _,_,_,x0,z0,xc,zc,w,h=at(s)
    # Rolling from the belt crease over the highlight and down the wing.
    if t<=1:
        x=mix(x0,xc,t)
        z=z0+(zc-z0)*(.42*t+.58*(1-(1-t)**2))
    else:
        a=(t-1)*pi/2
        x=xc+(w-xc)*(sin(a)**.90)
        z=zc+(h-zc)*(1-cos(a))**1.12
    return vertex(sign*x,s,z)


def bottom(s):
    z=profile([(0,177),(330,156),(640,152),(1560,158),(2680,167),(3620,186),
               (4020,212),(4330,228),(4542,239)],s)[0]
    for y,c,r in axles:
        if abs(s-y)<r:
            return c+sqrt(max(0,r*r-(s-y)**2))
    return z


def sidewall(s,z,sign):
    *_,w,h=at(s)
    if z>h:
        a=bound((z-h)/max(1,at(s)[6]-h))
        return outer(s,1+2*acos(1-(1-a)**(1/1.12))/pi,sign)
    # Door hollow and turned-in skirt with a narrow lower shoulder.
    k=bound((h-z)/(h-155))
    hollow=soft((s-1281)/478)*soft((3260-s)/507)
    recess=34*k*k+25*hollow*sin(pi*k)**2-10*exp(-((z-233)/36)**2)*hollow
    return vertex(sign*(w-recess),s,z)


def door(s,z,sign):
    if z>=at(s)[6]:
        return flank(s,1,sign)
    return sidewall(s,z,sign)


def arches(sign):
    for index,(s0,z0,r) in enumerate(axles):
        arc=[(s0-r,z) for z in steps(160,z0,15)[:-1]]
        arc.extend((s0-r*cos(a),z0+r*sin(a)) for a in steps(0,pi,150))
        arc.extend((s0+r,z) for z in steps(z0,195,15)[1:])
        rim=[]
        well=[]
        for s,z in arc:
            dx=(s-s0)/r
            dz=max(0,z-z0)/r
            p=sidewall(s,z,sign)
            line=[]
            for d,b in [(-1,-7),(0,-.8),(2,2),(6,2.6),(16,1.85),(28,.15)]:
                line.append(sidewall(s+d*dx,z+d*dz,sign)+Vector((sign*b,0,0)))
            rim.append(line)
            well.append([p+Vector((-sign*u,0,0)) for u in (0,17,185,347)])
        quad('Turned wing lip',rim,m['coat'],(sign,0,0))
        quad('Wheelhouse',well,m['lining'],D)
        mesh('Tub inner',[(sign*544,s,z) for s,z in arc]+[(sign*544,s0+r,132),(sign*544,s0-r,132)],
             [tuple(range(len(arc)+2))],m['lining'],False,flip=sign<0)


def shell():
    group('Continuous wings and roof')
    # Keep each wheel arch tangent to its vertical returns.
    runs,ys=[],[]
    start=0
    for y,z,r in axles:
        run=samples([start]+[row[0] for row in stations if start<row[0]<y-r]+[y-r],9)
        runs.append(run)
        runs.append([y-r*cos(a) for a in steps(0,pi,144)])
        start=y+r
    runs.append(samples([start]+[row[0] for row in stations if row[0]>start],9))
    ys=[y for run in runs for y in run[:-1]]+[4542]
    for sign in (-1,1):
        for i,run in enumerate(runs):
            rowset=[]
            for s in run:
                if i in (1,3):
                    y,c,r=axles[(i-1)//2]
                    z0=c+sqrt(max(0,r*r-(s-y)**2))
                else:
                    z0=bottom(s)
                h=at(s)[8]
                # Split the parametric section at the maximum beam.
                rowset.append([sidewall(s,mix(z0,max(z0,h),v),sign) for v in steps(0,1,28)])
            quad('Lower sill and door',rowset,m['coat'],(sign,0,0))
        arch_rows=[]
        for s in ys:
            z0=bottom(s)
            h=at(s)[8]
            low=1.
            if z0>h:
                low=2*acos(1-bound((at(s)[6]-z0)/(at(s)[6]-h))**(1/1.12))/pi
            arch_rows.append([outer(s,v,sign) for v in steps(0,1,12)[:-1]]+
                             [outer(s,1+v,sign) for v in steps(0,low,34)])
        quad('Rear haunch and front wing',arch_rows,m['coat'],(0,0,1))
        arches(sign)
        side_glazing(sign)
    sections_glass()
    end()

def side_glazing(sign):
    group('Quarter light and door glass')
    def row(s,v):
        return flank(s,v,sign)
    for a,b in [(0,1652),(3433,4542)]:
        quad('Sail panel',[[row(y,v) for v in steps(0,1,23)] for y in
             samples([a]+[s[0] for s in stations if a<s[0]<b]+[b],12)],m['coat'],T)
    # One bright aperture surrounds both panes. The tip of the quarter glass
    # closes above the rising lower rail, behind the black B pillar.
    keys=[(1652,.994,.994),(1691,.71,.994),(1750,.553,.992),(1887,.34,.991),
          (2047,.203,.992),(2190,.112,.991),(2373,.069,.988),(2600,.067,.983),
          (2810,.079,.978),(3070,.122,.969),(3240,.209,.927),(3365,.343,.846),
          (3409,.456,.775),(3428,.549,.697),(3433,.626,.626)]
    ys=samples([k[0] for k in keys]+[],13)
    band=[[],[],[],[],[]]
    for s in ys:
        a,b=profile(keys,s)
        stop=bound(min((s-1735)/115,(3302-s)/170))
        f=.5-(.412*stop)
        limits=[0,a,mix(a,b,f),mix(a,b,1-f),b,1]
        for j,(l,r) in enumerate(zip(limits,limits[1:])):
            band[j].append([row(s,v) for v in steps(l,r,(8,5,17,4,3)[j])])
    for i,rows in enumerate(band):
        quad('Side aperture',rows,[m['coat'],m['trim'],m['side'],m['trim'],m['coat']][i],(sign,0,.2))
    for j in [1,3]:
        cord('Window seal',[r[0 if j==1 else -1] for r in band[j]],4.7,m['black'])
    quad('B-post',[[row(2672+u*96+64*(1-v),v)+Vector((sign*3,0,0)) for u in steps(0,1,10)]
         for v in steps(.064,.987,36)],m['trim'],(sign,0,0))
    for side in (0,1):
        cord('Window divider',[row(2673+96*side+64*(1-v),v)+Vector((sign*4,0,0)) for v in steps(.08,.98,20)],
             2.2,m['black'])
    end()


def sections_glass():
    xs=steps(-1,1,112)
    def border(u):
        return (0,1280+184*u*u,2054+100*u*u,3111+16*u*u,3858-93*u*u,4124-57*u*u,4542)
    materials=['coat','screen','coat','screen','trim','coat']
    for k,material in enumerate(materials):
        count=(103,56,74,55,28,71)[k]
        cols=[]
        for u in xs:
            a,b=border(u)[k:k+2]
            vals=steps(a,b,count)
            if k==0:
                vals=[a+(b-a)*(i/count)**1.65 for i in range(count+1)]
            if k==5:
                vals=[b-(b-a)*(1-i/count)**1.65 for i in range(count+1)]
            cols.append([crown(s,u) for s in vals])
        quad('Crown and glass',cols,m[material],T)
        if k in (1,3):
            for sign in (-1,1):
                def border_p(u,t,delta=3.3):
                    l,r=border(u)[k:k+2]
                    return crown(mix(l,r,t),u)+Vector((0,0,delta))
                for l,r,seq in [(0,1,steps(.938,1,6)),(0,.054,steps(0,.94,60)),(.954,1,steps(0,.94,60))]:
                    quad('Frit',[[border_p(sign*u,v) for u in seq] for v in steps(l,r,34 if r-l>.5 else 4)],m['black'],T)
                cord('Glass lip',[border_p(sign,t) for t in steps(0,1,47)],4,m['black'])
                for v in (0,1):
                    cord('Glass joint',[border_p(sign*u,v) for u in steps(0,1,53)],4,m['black'])
    # Recessed vertical rear grille and twin central stop lights.
    for i in range(-12,13):
        if i==0:
            continue
        u=i*.077
        colour=m['light'] if abs(i)==1 else m['black'] if i%2 else m['alloy']
        ribbon('Deck slat',[crown(s,u)+Vector((0,0,7)) for s in
               steps(3871-91*u*u,4116-59*u*u,19)],(27 if abs(i)==1 else 12),13,colour,T,3)
    for v in (-1,1):
        cord('Rear spoiler edge',[crown(4321+45*u*u,v*u) for u in steps(0,1,62)],2.2,m['joint'])


def alloys(r,sign,front):
    # Five split Y pairs, two narrow branches flowing from each forged foot.
    disc('Hub',zero,75,27,m['spoke'],T,8.7,104)
    for i in range(5):
        group('Split spoke',zero,Matrix.Rotation(radians(-90+72*i),3,'Z'))
        for s in (-1,1):
            rows=[]
            for t,w,d,y,z in [(0,29,36,12,-9),(.09,27,34,18,-10),(.21,22,30,26,-8),
                                (.43,15,25,36,-2),(.74,13,19,49,3),(.94,13,17,56,2),(1,18,22,59,-4)]:
                rows.append([(mix(64,r-5,t),s*y+u,z+v) for u,v in outline(w,d,3.4,4)])
            sections('Web',rows,m['rim'])
        p=(58*cos(pi/5),58*sin(pi/5),13.7)
        disc('Wheel well',p,14.7,1.9,m['black'],T,.75,48)
        disc('Wheel bolt',p,10.1,11,m['alloy'],T,1,6)
        disc('Bolt recess',(p[0],p[1],19.31),6.8,.6,m['black'],T,.2,6)
        end()
    ring('Centre ring',(0,0,14),39,34,3,m['rim'],T,1.2,86)
    disc('Hub cover',(0,0,14),34,4,m['spoke'],T,1.4,86)
    shield((0,0,16.51),T,33,True)
    disc('Valve stem',(25,-r+23,-9),5,24,m['black'],T,.7,22)


def shield(at_point,normal,width,mono=False):
    group('Crest',at_point,frame(normal)@Matrix.Diagonal((width,width,width)))
    pts=[(-.5,.59),(-.21,.64),(.21,.64),(.5,.59),(.46,-.18),(.32,-.4),(0,-.64),(-.32,-.4),(-.46,-.18)]
    mesh('Escutcheon',[(x,y,0) for x,y in pts],[tuple(reversed(range(len(pts))))],m['steel' if mono else 'gold'],False)
    for i in range(4):
        k=1 if i<2 else -1
        panel('Inlay',(k*.246,.32-.16*(i%2)-.5*(k<0),.014),.34,.083,.015,.02,
              m['black' if mono or i%2 else 'tail'],.005,T,steps=3,bevel=1)
    panel('Centre',zero,.33,.46,.13,.05,m['alloy'],.014,T,steps=4,bevel=1)
    cord('Crest perimeter',[(x,y,.015) for x,y in pts],.021,m['alloy'],8,True)
    cord('Rampant badge',[(x,y,.033) for x,y in
         [(-.09,.049),(-.048,.077),(-.053,.14),(.042,.077),(.046,-.03),(.094,-.099),(.027,-.086),(-.06,-.173)]],
         .031,m['black'])
    end()

def lamps(sign):
    group('Matrix headlamp')
    origin,w,h,n,_=sockets[sign]
    def glass(u,v,d):
        return origin + w*u + h*v + n*(d+11*max(0,1-u*u-v*v))
    def disk(label,levels,mat):
        quad(label,[[glass(r*cos(a),r*sin(a),d) for a in steps(0,tau,124)] for r,d in levels],mat,T)
    disk('Laid-back surround',[(1.05,-3),(1.035,1.5),(1.022,3.5),(1.009,4),(.98,3.7),(.951,1.2)],m['joint'])
    disk('Outer bezel',[(1.008,3.7),(.993,6),(.977,6.4),(.964,5.8),(.947,4)],m['edge'])
    disk('Dark cup',[(r,3.3) for r in steps(.976,.001,26)],m['iris'])
    disk('Reflector',[(.84,4.3),(.83,5.4),(.807,5.6),(.79,4.4)],m['alloy'])
    disk('Projector holder',[(.46,4.1),(.45,6),(.41,6.4),(.38,4.1)],m['edge'])
    disk('Projector',[(r,6+8*(1-(r/.38)**2)) for r in steps(.38,.001,17)],m['lens'])
    for k in range(4):
        arc=[glass(.701*cos(a),.701*sin(a),7) for a in steps(pi/4+pi*k/2-.32,pi/4+pi*k/2+.32,21)]
        cord('Matrix carrier',arc,8.1,m['alloy'],12)
        cord('Four point light',[p+Vector((0,0,5)) for p in arc],5.1,m['day'],12)
    disk('Clear headlight lens',[(r,7+14*(1-r*r)) for r in steps(1,.001,28)],m['lamp'])
    end()


def nose():
    group('Front apron')
    # Width-dependent radiator openings and folded returns. All offsets
    # follow the same plan-view curve as the outer shell.
    aperture=[(0,317,179),(302,317,178),(407,324,179),(436,333,181),(463,374,184),
              (491,388,186),(637,397,189),(713,397,186),(748,389,180),(762,367,179),
              (768,318,178),(775,184,177),(777,177,177),(803,177,177)]
    def p(x,z,depth=0):
        return Vector((x,sweep(0,x)+depth,z))
    for sign in (-1,1):
        xs=[sign*u for u in samples([v[0] for v in aperture],7)]
        body=[]
        return_edge=[]
        radiator=[]
        flange=[]
        for x in xs:
            u=abs(x)
            h,l=profile(aperture,u)
            # Match the apron to the fore edge of each adjacent patch.
            x0=x*(1-.01*soft((u-732)/71))
            a0=abs(x0)+(825-abs(x0))*soft((u-771)/32)
            if a0<=455:
                top=crown(0,sign*a0/455)
            elif a0<=564:
                ratio=(a0-455)/109
                top=flank(0,(1.23-sqrt(1.23**2-4*.23*ratio))/.46,sign)
            elif a0<=692:
                top=outer(0,(a0-564)/128,sign)
            else:
                top=outer(0,1+2*asin(bound((a0-692)/133)**(1/.9))/pi,sign)
            line=[]
            edge=soft((u-771)/32)
            for t,d in [(0,12),(.025,6),(.07,2),(.14,1),(.25,0),(.4,0),(.6,0),(.82,0),(.95,0),(1,0)]:
                z=mix(h,top.z,t)
                xx=mix(mix(x0,top.x,t),sidewall(0,min(481,z),sign).x,edge)
                line.append(p(xx,z,d*(1-edge)))
            body.append(line)
            return_edge.append([p(x0,h,12),p(x0,h-3,20),p(x0,h-8,45),p(x0,h-10,70)])
            radiator.append([p(x0,l-6,57),p(x0,h+1,57)])
            flange.append([p(x0,l+22,62),p(x0,l+10,27),p(x0,l+4,9),p(x0,l,4),p(x0,154,10)])
        quad('Upper valance',body,m['coat'],F)
        quad('Undercut',return_edge,m['dark'],D)
        quad('Cooling core',radiator,m['gap'],F)
        quad('Apron ledge',flange,m['coat'],F)
        quad('Splitter',[[p(x,165,35),p(x,166,9),p(x,158,2),p(x,140,6),p(x,131,18),p(x,131,365)]
                         for x in xs],m['dark'],F)
        cap=[]
        for y in steps(0,626,74):
            l=bottom(y)
            a=sidewall(y,l,sign)
            cap.append([a+Vector((sign*u,0,d)) for u,d in [(-4,4),(2,3),(4,0),(4,-9),(2,-18),(-4,-22),(-233,-24)]])
        quad('Outboard splitter',cap,m['dark'],(sign,0,-1))
        for j in range(12):
            z=218+j*13.4
            a=456 if z<327 else 476
            b=743-14*soft((z-345)/23)
            ribbon('Cooling fins',[p(sign*x,z,45) for x in steps(a,b,26)],3.2,14,m['alloy'],F,1.5)
        for j in range(2):
            z=249+j*34
            blade=[]
            for u in steps(0,1,40):
                x=sign*(385+368*u)
                c=p(x,z+10*u,19)
                blade.append([c+Vector((0,-v,w)) for w,v in outline(18*min(1,.016+7*u),39,4,6)])
            sections('Aero blade',blade,m['trim'],reverse=sign<0)
        for x in (310,424,752):
            ribbon('Intake divider',[p(x*sign,z,45) for z in steps(194,profile(aperture,x)[0],6)],
                   14,49,m['dark'],F,5)
        baffle=[]
        for z in steps(191,326,15):
            baffle.append([p(sign*(x+(z-191)*.26),z,off) for x,off in
                           [(288,53),(288,29),(295,17),(306,12),(404,14),(417,23),(417,60)]])
        quad('Intake frame',baffle,m['dark'],F)
        for x,z in [(277,408),(719,438)]:
            axis=Vector((sign*x*.0009,-1,0)).normalized()
            ring('Sensor seat',p(sign*x,z,1),10.6,8.8,3,m['joint'],axis,.5,36)
            disc('Ultrasonic',p(sign*x,z,1.3),8.84,3,m['coat'],axis,.8,36)
        # Tucked indicator behind the blade and below the lamp.
        row=[]
        for s in steps(346,636,36):
            t=(s-346)/290
            row.append([sidewall(s,z,sign)+Vector((sign*2,0,0))
                        for z in steps(561+13*t,564+44*t**.46,5)])
        quad('Marker housing',row,m['trim'],(sign,0,0))
        cord('Side marker',[sidewall(s,581+8*(s-523)/110,sign)+Vector((sign*4,0,0))
                            for s in steps(494,635,26)],3.14,m['white'])
        lamps(sign)
        cord('Frunk seam',[crown(s,sign*(.79+.18*soft((s-109)/1175)))+Vector((0,0,.7))
                           for s in steps(85,1447,99)],2.25,m['joint'])
    cord('Front lid edge',[crown(85,u)+Vector((0,0,.71)) for u in steps(-.791,.791,65)],2.17,m['joint'])
    shield(crown(192,0)+Vector((0,0,4)),(0,-.4,1),55)
    end()

def rear():
    group('Light bridge')
    # Use a single seam across the fascia and around the two rear corners.
    # u = 1 is the last body station. Beyond it the lamp turns onto the wing.
    def corner(u,z,d=0):
        sign=-1 if u<0 else 1
        a=abs(u)
        offset=soft((a-.64)/.36)
        if a<1:
            x=u*sidewall(4542,z,1).x
            p=Vector((x,sweep(4542,x),z))
        else:
            p=sidewall(4542-600*(a-1),z,sign)
        return p+Vector((sign*offset*(3+d*.6),d*(1-.53*offset),0))

    def point(x,z,shift=0):
        return Vector((x,sweep(4542,x)+shift,z))

    def lamp(u,v,d):
        e=abs(u)
        tip=soft((e-1.526)/.394)
        k=e+.064*(2*v-1)*soft((e-1)/.72)
        h=801-11*soft((e-.36)/1.33)
        z=h-91*(1-v)*(1-tip*.99)
        return corner(copysign(k,u),z,d)
    band=steps(-1.92,1.92,396)
    quad('Black bridge',[[lamp(u,v,d) for v,d in
         [(0,0),(.02,2),(.09,3),(.28,3),(.41,1),(.54,2),(.82,2),(.97,2),(1,0)]]
           for u in band],m['trim'],B)
    for radius,h,d,material in [(1.446,.25,4,'tail'),(1.349,.094,6.3,'light')]:
        rows=[]
        for u in steps(-radius,radius,340):
            t=1-.983*soft((abs(u)-radius+.109)/.109)
            rows.append([lamp(u,.802+(v-.5)*h*t,d+sin(pi*v)*2.7) for v in steps(0,1,10)])
        quad('Light blade',rows,m[material],B)
    for sign in (-1,1):
        quad('Reverse bar',[[lamp(sign*u,v,4) for v in steps(.088,.238,4)]
                            for u in steps(.43,1.41,96)],m['edge'],B)
        cord('Spoiler parting',[lamp(t*sign,1,1) for t in steps(0,1.92,114)],2.4,m['joint'])
    for i,letter in enumerate('PORSCHE'):
        x=90*(3-i)
        lettering(letter,point(x,732,6),48,21,m['rim'],(x*.00043,1,0),relief=1.75)
    end()
    group('Rear bumper')
    def line(u):
        return 417-11*u*u
    def lip(u):
        return 172+67*soft((abs(u)-.27)/.73)
    outer_rows=[]
    skirt=[]
    for u in steps(-1,1,250):
        e=abs(u)
        w=1-soft((e-.35)/.171)
        recess=36*w*(1-e**2)
        l=line(u)
        outer_rows.append([corner(u,z,d) for z,d in
                           [(806,-9),(796,0),(728,0),(711,0),(698,3),(669,5),(630,8),
                            (596,8),(583,7),(572,-recess),(565,-recess-2),(478,-recess-3),
                            (437,-recess+1),(l+8,5),(l,4)]])
        low=lip(u)
        skirt.append([corner(u,z,d) for z,d in [(l+3,2),(l,5),(l-8,6),(l-26,4),
                      (l-66,3),(low+33,0),(low+19,1),(low+6,4),(low,0),(low,-68),(low,-225)]])
    quad('Licence plate pocket',outer_rows,m['coat'],B)
    quad('Lower valance',skirt,m['dark'],B)
    panel('Rear plate',(0,4502,497),539,124,9,13,m['coat'],4,B)
    lettering('911',(0,4510,497),154,41,m['alloy'],B,bold=True,relief=2.8)
    panel('Number plate light',(0,4520,563),56,17,6,17,m['black'],3,B)
    lettering('911 Carrera',(0,4539,672),265,23,m['alloy'],B,relief=3.2)
    for side in (-1,1):
        for x in (319,701):
            p=point(side*x,495,1 if x>400 else -26)
            ring('Rear sensor',p,10,8,4,m['joint'],(side*x*.0009,1,0),.6,38)
        rows=[]
        for u in steps(1,1.71,90):
            upper=line(u)-19*soft((u-1.21)/.28)-146*soft((u-1.44)/.27)
            low=bottom(4542-(u-1)*600)
            rows.append([corner(side*u,mix(low,upper,v),4) for v in steps(0,1,14)])
        quad('Bumper corner',rows,m['dark'],(side,0,0))
        for finish,d,width in [('black',6,23),('tail',8,15)]:
            rows=[]
            for u in steps(.78,1.44,76):
                t=1-.88*soft((abs(u-1.11)-.288)/.042)
                rows.append([corner(side*u,line(u)-30+v*t,d+2*cos(pi*v/(2*width)))
                             for v in steps(-width,width,9)])
            quad('Swept reflector',rows,m[finish],(side,1,0))
        edge=[point(side*x,h,-.82) for x,h in [(0,321),(299,321),(468,321),(545,319),
               (576,314),(598,300),(616,277),(638,225),(644,199)]]
        cord('Diffuser crease',edge,9.8,m['black'])
        # Form each outlet from a rolled hollow profile. The black lining
        # stays behind the bright rim, visible at oblique angles.
        group('Twin outlet',(side*453,4456,248),frame((side*.24,1,0)))
        for mat,levels in [('trim',[(228,112,9),(226,110,35),(216,104,42),(198,95,42),(193,86,27)]),
                           ('steel',[(199,93,19),(198,92,44),(196,90,46),(190,84,46),(188,82,43),(186,80,12)])]:
            rows=[[(x+side*y*.077,y,z) for x,y in outline(w,h,26,12)] for w,h,z in levels]
            rows.append(rows[0])
            sections('Rolled finisher',rows,m[mat],False)
        panel('Black cavity',(0,0,19),191,84,23,31,m['gap'],4,T)
        for dx in (-48,33):
            ring('Inner silencer',(side*dx,1,31),36,31,18,m['alloy'],T,1.2,52)
            disc('Inner bore',(side*dx,1,33),31,8,m['gap'],T,2,52)
        end()
    end()


def side_details(sign):
    group('Door')
    def edge(s,z):
        return door(s,z,sign)+Vector((1.2*sign,0,0))
    path=[]
    table=[(0,1580,858),(.11,1514,757),(.22,1492,606),(.34,1501,415),
           (.42,1520,240),(.57,2123,252),(.69,2408,269),(.78,2569,337),
           (.9,2722,627),(.955,2757,774),(1,2706,875)]
    for t in steps(0,1,195):
        s,z=profile(table,t)
        path.append(edge(s,z))
    cord('Door perimeter',path,2.83,m['joint'])
    # Flush release and lower opening along the belt contour.
    for label,w,h,step,mat in [('Door pocket',230,45,4,'joint'),('Release',223,39,6,'coat')]:
        line=[]
        for z0 in steps(-.995,.995,14):
            line.append([edge(2561+u*w/2*(1-.15*z0**4)+z0*8,681+z0*h/2)+Vector((sign*step,0,0))
                         for u in steps(-1,1,26)])
        quad(label,line,m[mat],(sign,0,0))
    # Long moulding under the door and a separate black aerodynamic edge.
    rows=[]
    for y in steps(1399,3073,114):
        p=sidewall(y,175,sign)
        rows.append([p+Vector((sign*u,0,z)) for u,z in
                     [(0,17),(5,0),(6,-17),(5,-33),(-3,-40),(-32,-43),(-90,-21),(-63,11)]])
    sections('Rocker guard',rows,m['dark'],reverse=sign>0)
    cushion('Mirror plinth',(sign*769,1827,852),(75,91,58),m['trim'],(.61,.55),14)
    ribbon('Mirror arm',[(sign*775,1827,855),(sign*823,1851,892),(sign*925,1860,895)],
           66,54,m['black'],T,19)
    cushion('Mirror lower',(915*sign,1855,900),(99,124,42),m['trim'],(.65,.72))
    cushion('Mirror cover',(914*sign,1851,938),(102.5,123,61),m['coat'],(.68,.77))
    panel('Mirror surround',(908*sign,1938,927),175,121,39,23,m['black'],9,(sign*-.13,1,.084),steps=17)
    panel('Mirror insert',(908*sign,1949,927),156,104,36,7,m['steel'],2,(sign*-.13,1,.084),steps=17)
    end()


def model(variant):
    road_finishes('Carrera white','eceef0')
    shell()
    nose()
    rear()
    for sign in (-1,1):
        side_details(sign)
        rolling_stock(sign,1016,1568,235,40,19,165,True,'PORSCHE')
        rolling_stock(sign,3466,1540,295,35,20,165,False,'PORSCHE')
    group('Floor and cabin')
    panel('Floor tray',(0,2249,151),1140,4102,112,61,m['dark'],21,T)
    panel('Door rail floor',(0,2231,172),1610,1621,80,58,m['dark'],18,T)
    for y in (416,4088):
        panel('Axle cover',(0,y,199),1475,525,132,58,m['dark'],24,T)
    cushion('Bulkhead',(0,1386,550),(689,145,315),m['floor'])
    cushion('Firewall',(0,3082,569),(658,171,268),m['floor'])
    cushion('Parcel tray',(0,3440,844),(594,421,65),m['floor'],(.43,.47))
    driver_cell(1575,2311,306,.958)
    # Interior mirror and camera plinth visible through the two screens.
    cushion('Sensor shroud',(0,2028,1178),(103,92,42),m['trim'],(.67,.54),24)
    ribbon('Mirror stalk',[(0,2014,1189),(0,2085,1147),(0,2090,1104)],25,26,m['black'],R,9)
    panel('Rear view mirror',(0,2095,1093),245,79,27,42,m['dark'],17,B)
    panel('Rear view insert',(0,2116,1093),230,67,23,5,m['edge'],2,B)
    for sign in (-1,1):
        blade=[]
        for u in steps(-.45,.45,42):
            x=u+sign*.467
            y=1319+188*x*x+12*sin(6*u+sign)
            blade.append(crown(y,x)+Vector((0,0,5)))
        cord('Wiper blade',blade,5.3,m['black'])
        cord('Wiper support',[blade[6]+Vector((-80,0,0)),blade[11]+Vector((0,0,6)),blade[26]],4.8,m['dark'])
        cord('Spoiler return',[crown(y,sign) for y in steps(4366,4542,42)],2,m['joint'])
    end()
