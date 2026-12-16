"""BMW G82 LCI M4 Competition M xDrive. 4,801 x 1,887 x 1,398 mm.
The roof, rail and belt follow the blue UK specification views. The skew
of the lower door crease and the negative space behind the front wheel
are controlled separately from the glass perimeter.
"""
from math import acos, asin

front,rear=862,3719
axles=[(front,337.55,380),(rear,339.5,389)]
# y, centre z, roof edge (x,z), window base (x,z), wing (w,z), feature line
body=[
 (0,683,412,713,686,743,827,586,505),
 (12,722,413,736,686,762,846,596,504),
 (49,752,422,761,694,785,865,620,501),
 (149,782,453,801,708,825,896,670,510),
 (287,828,495,842,726,867,919,707,521),
 (503,875,551,883,743,895,932,735,538),
 (737,922,572,914,758,917,941,743,554),
 (865,940,583,925,765,923,943.5,734,565),
 (1092,960,606,943,771,936,939,722,589),
 (1284,979,636,961,787,941,925,733,612),
 (1450,989,674,966,799,941,899,763,638),
 (1570,1001,693,974,809,946,881,782,670),
 (1700,1070,688,1022,819,953,873,805,678),
 (1890,1172,658,1125,822,964,867,817,693),
 (2120,1284,623,1242,825,976,868,822,708),
 (2317,1362,602,1315,824,988,867,824,721),
 (2536,1393,586,1351,818,997,866,826,731),
 (2705,1398,579,1357,807,1007,870,833,740),
 (2911,1390,579,1347,796,1019,875,838,744),
 (3188,1365,569,1321,781,1038,888,847,742),
 (3406,1321,559,1284,762,1060,911,852,732),
 (3566,1286,556,1245,745,1081,935,846,710),
 (3727,1245,559,1200,730,1095,943.5,847,693),
 (3952,1187,569,1145,723,1101,938,845,678),
 (4170,1127,587,1106,728,1086,921,846,667),
 (4366,1081,609,1075,742,1069,900,846,647),
 (4538,1049,628,1042,756,1041,885,841,626),
 (4646,1036,637,1030,754,1026,878,835,612),
 (4710,1032,637,1024,750,1014,868,814,598),
 (4756,1023,635,1011,741,995,857,807,584),
 (4784,999,629,994,735,978,846,799,574),
 (4801,934,626,927,732,909,827,783,563),
]
cache={}


def dims(y):
    if y not in cache:
        cache[y]=profile(body,y)
    return cache[y]


def point(x,y,z):
    u=abs(x)/888
    a=(33+67*u**2+199*u**6+38*((z-493)/360)**2-11*soft((258-z)/61))
    b=89*u*u+159*u**6+60*((z-475)/390)**2+36*soft((z-767)/80)
    # Recess the number plate into the deck face before it turns down
    # into the convex bumper. Keep the lower deck rail uninterrupted.
    pocket=soft((363-abs(x))/97)*soft((z-654)/39)*soft((869-z)/49)
    b=mix(b,66,pocket)
    a+=15*soft((z-721)/124)*soft((abs(x)-399)/336)
    return Vector((x,y+a*soft(1-y/466)-b*soft((y-4225)/576),z))


def crown(y,u):
    z,x,h=dims(y)[:3]
    k=abs(u)
    q=soft((y-22)/254)*soft((1554-y)/381)
    # Paired bonnet pressings, flanked by the creases of the upper wings.
    a=soft((k-.154)/.087)*soft((.81-k)/.174)
    z=mix(z,h,.39*k*k+.61*k**5)-26*q*a
    z+=7*q*exp(-((k-.80)/.026)**2)
    return point(u*x,y,z)


def flank(y,t,sign):
    _,x,h,w,z=dims(y)[:5]
    dome=soft((y-1420)/574)*soft((4119-y)/525)
    return point(sign*mix(x,w,t+.18*t*(1-t)),y,mix(h,z,t)+dome*23*t*(1-t))


def wing(y,t,sign):
    _,_,_,x0,z0,w,h,_=dims(y)
    a=t*pi/2
    x=x0+(w-x0)*sin(a)**.96
    z=h+(z0-h)*cos(a)**.77
    return point(sign*x,y,z)


def low(y):
    return profile([(0,159),(120,150),(451,157),(1287,159),(3376,178),
                   (4080,193),(4395,214),(4641,231),(4801,248)],y)[0]


def wall(y,z,sign):
    _,_,_,x0,h0,w,h,crease=dims(y)
    if z>h:
        return wing(y,2*acos(bound((z-h)/(h0-h))**(1/.77))/pi,sign)
    t=bound((h-z)/(h-134))
    door=soft((y-1101)/389)*soft((3544-y)/626)
    base=33*t**2+door*(41*sin(pi*t)**2+16*soft((398-z)/77))
    bump=exp(-((z-crease)/74)**2)*soft((y-1064)/332)*soft((3730-y)/660)
    fold=exp(-((z-268-.029*(y-1430))/32)**2)*door*soft((3129-y)/455)
    x=w-base+13*bump-14*fold
    return point(sign*x,y,z)


def span(y,z,sign):
    if z>dims(y)[4]:
        return flank(y,1,sign)
    return wall(y,z,sign)


def aperture(sign):
    # Use exactly the same curves at both edges of an opening as on the
    # adjoining fender. Close the arch with a short, angled hem and well.
    for center,h,r in axles:
        arc=[(center-r,z) for z in steps(low(center-r),h,15)[:-1]]
        arc.extend((center-r*cos(a),h+r*sin(a)) for a in steps(0,pi,150))
        arc.extend((center+r,z) for z in steps(h,low(center+r),15)[1:])
        hem,lining=[],[]
        for y,z in arc:
            p=wall(y,z,sign)
            line=[]
            for d,b in [(-2,-10),(-1,-2),(1,2),(6,2.5),(14,2),(27,.8),(37,.16)]:
                line.append(wall(y+d*(y-center)/r,z+d*max(z-h,0)/r,sign)+Vector((sign*b,0,0)))
            hem.append(line)
            lining.append([p+Vector((-sign*u,0,0)) for u in [0,12,143,362]])
        quad('Arch flange',hem,m['coat'],(sign,0,0))
        quad('Wheel tub',lining,m['lining'],D)
        coords=[(sign*550,y,z) for y,z in arc]
        mesh('Rear of wheelhouse',coords,[tuple(range(len(arc)))],m['dark'],False,flip=sign<0)


def coachwork():
    group('Fenders, door skin and upper ring')
    spans=[]
    last=0
    for y,z,r in axles:
        spans.append(samples([last]+[k[0] for k in body if last<k[0]<y-r]+[y-r],10))
        spans.append([y-r*cos(a) for a in steps(0,pi,147)])
        last=y+r
    spans.append(samples([last]+[k[0] for k in body if k[0]>last],10))
    for sign in (-1,1):
        for i,run in enumerate(spans):
            rows=[]
            for y in run:
                h=dims(y)[6]
                if i in (1,3):
                    c,z,r=axles[i//2]
                    l=z+sqrt(max(0,r*r-(y-c)**2))
                else:
                    l=low(y)
                limit=1 if l<h else 2*acos(bound((l-h)/(dims(y)[4]-h))**(1/.77))/pi
                rows.append([wing(y,t,sign) for t in steps(0,limit,26)[:-1]]+
                            [wall(y,mix(max(l,h),l,t),sign) for t in steps(0,1,43)])
            quad('Sculpted body side',rows,m['coat'],(sign,0,.25))
        aperture(sign)
        windows(sign)
    roof()
    end()


def windows(sign):
    group('Daylight opening')
    keys=[(1607,1,1),(1673,.803,.995),(1848,.422,.99),(2043,.214,.99),(2222,.105,.99),
          (2412,.055,.992),(2705,.044,.988),(3064,.045,.983),(3387,.11,.957),
          (3500,.178,.942),(3566,.247,.91),(3641,.421,.892),(3703,.654,.85),(3738,.803,.803)]
    sets=[[] for _ in range(5)]
    for a,b in [(0,1607),(3738,4801)]:
        quad('Pillar',[[flank(y,v,sign) for v in steps(0,1,26)] for y in
             samples([a]+[k[0] for k in body if a<k[0]<b]+[b],11)],m['coat'],(sign,0,.56))
    for y in samples([r[0] for r in keys],13):
        a,b=profile(keys,y)
        t=.5-.431*bound(min((y-1612)/196,(3710-y)/184))
        g=[0,a,mix(a,b,t),mix(a,b,1-t*.8),b,1]
        for j,(l,r) in enumerate(zip(g,g[1:])):
            sets[j].append([flank(y,v,sign) for v in steps(l,r,(9,5,22,5,4)[j])])
    for rows,mat in zip(sets,['coat','trim','side','trim','coat']):
        quad('Side surround',rows,m[mat],(sign,0,0))
    for rows in [sets[1],sets[3]]:
        cord('Flocked seal',[line[0] for line in rows],3.9,m['black'])
    quad('B pillar',[[flank(2911+u+v*(-63),v,sign)+Vector((sign*4,0,0)) for u in steps(0,75,8)]
         for v in steps(.054,.985,43)],m['trim'],(sign,0,0))
    # The rear quarter and rear side glass share the small return of the kink.
    cord('Quarter termination',[flank(3559+88*t,.31+.565*t,sign)+Vector((sign*4,0,0))
          for t in steps(0,1,24)],8,m['trim'])
    end()

def roof():
    group('Hood, C-pillars, roof and glass')
    for j,mat in enumerate(['coat','screen','weave','screen','coat']):
        cols=[]
        for u in steps(-1,1,139):
            knots=[0,1505+134*u*u,2278+128*u*u,3295-40*u*u,4285-52*u*u,4801]
            a,b=knots[j:j+2]
            vals=steps(a,b,[113,61,80,76,66][j])
            if j==0:
                vals=[a+(b-a)*((q-a)/(b-a))**1.55 for q in vals]
            if j==4:
                vals=[b-(b-a)*((b-q)/(b-a))**1.6 for q in vals]
            cols.append([crown(y,u) for y in vals])
        quad('Canopy',cols,m[mat],T)
        if j in (1,3):
            for edge in [0,-1]:
                cord('Window trim',[r[edge] for r in cols],4.3,m['black'])
                bands=[[p+Vector((0,0,2.6)) for p in (r[:5] if edge==0 else r[-5:])] for r in cols]
                quad('Frit border',bands,m['black'],T)
                quad('Screen rail',[[p+Vector((0,0,2.2)) for p in r] for r in
                     (cols[:5] if edge==0 else cols[-5:])],m['trim'],T)
                cord('Rail finish',cols[edge],5.2,m['black'])
    for sign in (-1,1):
        cord('Bonding channel',[crown(y,sign)+Vector((0,0,1)) for y in steps(2396,3268,60)],5,m['black'])
        cord('Roof fluting',[crown(y,.50*sign)+Vector((0,0,-5.5)) for y in steps(2351,3264,52)],6.8,m['weave'])
        blade=[crown(1575+145*u*u+10*sign,u)+Vector((0,0,8)) for u in steps(sign*.024,sign*.937,36)]
        cord('Wiper',blade,5.1,m['black'])
        cord('Wiper linkage',[blade[4],blade[12]+Vector((0,0,5)),blade[24]],4.6,m['alloy'])
    fin=[]
    for y,w,h in [(3135,4,3),(3166,20,16),(3234,29,31),(3265,26,42),(3286,16,32),(3298,1,2)]:
        c=crown(y,0)
        fin.append([c+Vector((w*cos(a),0,h*sin(a))) for a in steps(-.15,pi+.15,30)])
    sections('Aerial',fin,m['weave'],reverse=True)
    cushion('Interior mirror stalk',(0,2221,1245),(108,71,32),m['trim'],(.51,.6))
    panel('Dimming mirror',(0,2208,1202),232,77,21,55,m['dark'],16,B)
    panel('Mirror insert',(0,2237,1202),218,65,17,5,m['steel'],2,B)
    # Kick-up ends well above the lacquer of the deck lid.
    rows=[]
    for x in steps(-654,654,137):
        c=crown(4691,min(1,max(-1,x/637)))
        c.x=x
        t=1-.964*soft((abs(x)-554)/100)
        rows.append([c+Vector((0,y*t,z*t)) for y,z in
                    [(-49,-2),(-38,4),(-6,13),(19,24),(36,28),(39,24),(37,17),(22,4),(23,-11)]])
    sections('Lip spoiler',rows,m['weave'])
    end()


def roundel(c,n,r):
    group('Roundel',c,frame(n))
    disc('Outer ring',zero,r,3.1,m['spoke'],T,.81,100)
    disc('Inlay',(0,0,1.4),r*.965,2,m['trim'],T,.6,104)
    disc('Bright edge',(0,0,2.23),r*.671,.82,m['steel'],T,.21,96)
    for i in range(4):
        points=[(0,0,2.69)]+[(.628*r*cos(a),.628*r*sin(a),2.69) for a in steps(i*pi/2,(i+1)*pi/2,26)]
        mesh('Quarter',points,[tuple(range(len(points)))],m['white' if i%2==0 else 'badge'],False)
    for i,g in enumerate('BMW'):
        a=(1-i)*.722
        lettering(g,(-r*.821*sin(a),r*.821*cos(a),2.65),r*.183,r*.19,m['white'],T,a*180/pi,relief=.35)
    end()


def sport_mark(c,n,scale=1):
    group('Motorsport mark',c,frame(n)@Matrix.Diagonal((scale,)*3))
    for j,key in enumerate(['badge','indigo','red']):
        x=j*8.1-41
        mesh('Stripe',[(x,-11,0),(x+7,-11,0),(x+17,11,0),(x+10,11,0)],[(0,1,2,3)],m[key],False)
    lettering('M',(3,0,0),29,21,m['rim'],T,bold=True,relief=1.4)
    lettering('4',(31,0,0),19,22,m['rim'],T,relief=1.3)
    end()


def alloys(r,sign,is_front):
    # 826 M style wheels with five faceted forks and dark stepped pockets.
    disc('Forged centre',zero,73,29,m['alloy'],T,8.8,103)
    ring('Machined rim',(0,0,5),r+5,r-8,3,m['rim'],T,.88,192)
    for i in range(5):
        group('Double spoke',zero,Matrix.Rotation(radians(54+72*i),3,'Z'))
        p=(57,0,14)
        disc('Lug recess',p,14.2,2.2,m['trim'],T,.71,44)
        disc('Lug',(57,0,15),10,13,m['alloy'],T,1.7,6)
        disc('Socket',(57,0,22),6,2,m['trim'],T,.53,6)
        for k in (-1,1):
            rows=[]
            for t,c,w,z,d in [(0,23,19,6,23),(.17,31,23,2,24),(.337,39,30,-2,29),(.44,54,25,-4,28),
                           (.7,82,18,-8,24),(.93,103,16,-9,22),(1,109,23,-13,28)]:
                x=mix(41,r-29,t)
                rows.append([(x,k*c+u,z+v) for u,v in outline(w,d,3.5,4)])
            sections('Forged arm',rows,m['alloy'])
            for j in (-1,1):
                points=[]
                for t,c,w,z in [(0,23,19,17.3),(.17,31,23,14.1),(.337,39,30,12.5),(.44,54,25,10.2),
                            (.7,82,18,4.1),(.93,103,16,2.3),(1,109,23,1)]:
                    points.append((mix(41,r-29,t),k*c+j*(w*.5-3),z+.63))
                ribbon('Diamond cut land',points,7.21,2.5,m['rim'],T,.82)
        ribbon('Fork bridge',[(94,v,10.3) for v in steps(-32,32,9)],14,10,m['alloy'],T,4)
        ribbon('Cut accent',[(94,v,15.22) for v in steps(-30,30,9)],5.5,1.56,m['rim'],T,.7)
        end()
    roundel((0,0,16),T,35)
    disc('Valve stem',(-25,r-25,-6),5.4,31,m['trim'],T,1.2,20)


def belt(sign):
    group('Sill and side blade')
    door_keys=[(0,1582,944),(.12,1492,838),(.25,1460,693),(.414,1482,279),(.53,2122,265),
               (.64,2608,292),(.697,2713,333),(.83,2871,653),(.94,2882,837),(1,2825,1013)]
    door=[]
    for t in steps(0,1,196):
        y,z=profile(door_keys,t)
        door.append(span(y,z,sign)+Vector((sign*1.33,0,0)))
    cord('Door parting',door,2.72,m['joint'])
    rows=[]
    for y in steps(1251,3326,162):
        k=soft((y-1250)/398)*soft((3327-y)/507)
        h=low(y)
        p=wall(y,h,sign)
        rows.append([p+Vector((sign*(w*k+dx),0,dz)) for w,dx,dz in
                    [(0,-1,43),(16,4,12),(39,12,6),(48,13,-7),(51,12,-17),(43,9,-23),(0,4,-28),(0,-178,-30),(0,-171,12)]])
    sections('Side sill',rows,m['weave'],reverse=sign>0)
    # Radiator exit channels and the accent extending into the pressed door.
    profile_air=[(0,1277,645,646),(.08,1284,604,666),(.239,1307,562,688),
                 (.491,1347,620,742),(.769,1395,703,778),(.93,1442,767,785),(1,1456,784,784)]
    rows=[]
    for t in steps(0,1,72):
        y,z0,z1=profile(profile_air,t)
        rows.append([wall(y+u*6,mix(z0,z1,u),sign)+Vector((sign*(2+2*sin(pi*u)),0,0))
                    for u in steps(0,1,12)])
    quad('M gill',rows,m['trim'],(sign,0,0))
    for j in [16,33,49]:
        cord('Louvre',rows[j],3.2,m['alloy'])
    sport_mark(wall(1311,675,sign)+Vector((sign*9,0,0)),(sign,.075,0),.64)
    for width,height,offset,mat in [(124,41,4,'joint'),(116,34,7,'coat')]:
        rows=[]
        for u in steps(-1,1,45):
            y=2647+width*u
            h=height*sqrt(max(0,1-u*u))
            rows.append([wall(y,851+v*h+u*8,sign)+Vector((sign*(offset+4*(1-u*u)*(1-v*v)),0,0))
                         for v in steps(-1,1,18)])
        quad('Handle recess',rows,m[mat],(sign,0,0))
    ribbon('Door release',[wall(y,848+(y-2647)*.069,sign)+Vector((sign*19,0,0))
           for y in steps(2549,2745,29)],26,28,m['coat'],(sign,0,0),10)
    # Body-coloured foot, black yoke and thin carbon shell of the M mirrors.
    cushion('Mirror foot',(sign*801,1830,994),(51,128,46),m['trim'],(.56,.72),64)
    ribbon('Mirror strut',[(sign*810,1817,972),(sign*860,1881,976),(sign*944,1913,988)],
           59,44,m['black'],T,14)
    cushion('Mirror lower',(sign*938,1897,1007),(99,117,48),m['trim'],(.51,.73))
    cushion('Mirror cap',(sign*933,1887,1058),(107.5,110,57),m['weave'],(.61,.65),16)
    ribbon('Upper mirror tip',[(sign*813,1889,1072),(sign*869,1870,1078),(sign*938,1878,1094)],
           38,19,m['weave'],T,7)
    panel('Mirror seal',(sign*937,1983,1044),193,121,38,34,m['trim'],13,(-sign*.15,1,.093),steps=15)
    panel('Mirror glass',(sign*937,2001,1044),174,104,32,6,m['steel'],2,(-sign*.15,1,.093),steps=15)
    end()

def across(a,z,depth=0,back=False):
    """Distance along a horizontal fascia section. Continue onto the wing."""
    s=-1 if a<0 else 1
    x=abs(a)
    stop=4801 if back else 0
    edge=wall(stop,z,1)
    if x<=827:
        actual=x+(edge.x-827)*soft((x-513)/314)
        p=point(s*actual,stop,z)
    else:
        y=min((x-827)*1.05,465)
        p=wall(stop-y if back else y,z,s)
    k=soft((x-446)/474)
    n=Vector((s*k,(1 if back else -1)*(1-k*.83),0)).normalized()
    return p+depth*n


def close_end(sign,back):
    stop=4801 if back else 0
    _,x0,h0,x1,z1,w,h,d=dims(stop)
    edge=[crown(stop,u*sign) for u in steps(0,1,54)[:-1]]
    edge.extend(flank(stop,v,sign) for v in steps(0,1,45)[:-1])
    edge.extend(wing(stop,t,sign) for t in steps(0,1,44))
    rows=[]
    for p in edge:
        x=p.x
        col=[]
        for t in steps(0,1,45):
            z=mix(low(stop),p.z,t)
            xx=x+(wall(stop,min(z,h),sign).x-sign*827)*soft((abs(x)-624)/203)
            col.append(point(xx,stop,z))
        rows.append(col)
    quad('Tail stamping' if back else 'Nose stamping',rows,m['coat'],B if back else F)


def badge_plate(back):
    n=B if back else F
    y,z=(4754,754) if back else (7.75,404)
    direction=1 if back else -1
    panel('Plate carrier',(0,y-direction*14,z),548,130,11,25,m['trim'],6,n)
    panel('Plate',(0,y,z),523,111,7,11,m['white'],4,n)
    panel('Plate band',((-1 if not back else 1)*237,y+direction*6,z),39,106,4,1.8,m['indigo'],.5,n)
    lettering('D',((-1 if not back else 1)*237,y+direction*7,z-28),14,15,m['white'],n,relief=.56)
    lettering('M  DI 4014',((-1 if back else 1)*16,y+direction*6,z),412,72,m['trim'],n,bold=True,relief=1.7)
    disc('Seal',((1 if back else -1)*116,y+direction*7,z+17),19,1.5,m['edge'],n,.59,36)


def headlight(sign):
    group('Adaptive lamp')
    shape=[(416,579,580),(429,560,604),(477,539,625),(572,542,648),
           (734,566,688),(830,579,706),(966,605,727),(1075,665,702),(1094,682,682)]
    xs=samples([a[0] for a in shape],9)
    def lens(a,t,r):
        b,c=profile(shape,a)
        return across(sign*a,mix(b,c,t),r+8.5*sin(pi*t)*sin(pi*(a-416)/700))
    for label,l,r,d,mat in [('Mask',0,1,7,'trim'),('Optic',.063,.924,9,'iris'),
                             ('Hard coat',.025,.965,24,'lamp')]:
        quad(label,[[lens(a,t,d) for t in steps(l,r,22)] for a in xs],m[mat],(sign*.6,-1,0))
    cord('Lamp gasket',[lens(a,1,9) for a in xs]+[lens(a,0,9) for a in reversed(xs)],4.3,m['black'],10,True)
    for a in (489,626,784,918):
        inset=[]
        for x in steps(a-51,a+51,26):
            inset.append([lens(x,t,10+4*sin(pi*t)) for t in steps(.127,.746,12)])
        quad('Matrix reflector',inset,m['alloy'],(sign*.5,-1,0))
        cord('Chrome brow',[r[-1]+Vector((0,-2,0)) for r in inset],2.9,m['edge'])
    for a,k in [(636,.926),(818,1.1)]:
        p=lens(a,.52,12)
        n=Vector((sign*(.38 if a<700 else 1.4),-1,.067)).normalized()
        ring('Projector bezel',p,36*k,26*k,12,m['edge'],n,4,66)
        disc('Lamp projector',p,26*k,20,m['lens'],n,6,76)
        disc('Glass highlight',p+n*10,14,4,m['steel'],n,1.6,47)
    for a in [549,717]:
        for w,d,mat in [(52,14,'edge'),(27,18,'day')]:
            blade=[]
            for t in steps(.12,.88,26):
                x=a+24*t
                blade.append([lens(x+u,t,d) for u in steps(-w/2,w/2,6)])
            quad('Vertical signature',blade,m[mat],(sign*.5,-1,0))
        cord('LED brow',[lens(a+30+t*42,.87-.065*t,18) for t in steps(0,1,12)],4.4,m['day'])
    end()


def kidney(sign):
    group('Vertical kidney')
    rails=[(179,137,137),(181,55,219),(195,31,257),(222,23,272),(298,24,313),
           (371,25,342),(476,25,353),(539,26,336),(613,49,309),
           (641,69,287),(651,96,253),(655,150,150)]
    zs=samples([a[0] for a in rails],8)
    rows=[]
    for z in zs:
        a,b=profile(rails,z)
        rows.append([across(sign*mix(a,b,t),z,3) for t in steps(0,1,26)])
    quad('Radiator recess',rows,m['gap'],F)
    for edge in [0,1]:
        rim=[]
        for z in zs:
            u=profile(rails,z)[edge]
            rim.append([across(sign*(u+(1 if edge else -1)*dx),z,d)
                        for dx,d in [(-19,5),(-14,19),(-9,25),(0,28),(6,27),(11,20),(17,2),(30,0)]])
        quad('Moulded dark surround',rim,m['trim'],F)
        cord('Grille trim',[line[3] for line in rim],3,m['alloy'])
    for z in [208,239,274,311,351,434,472,504,551,583,616,636]:
        l,r=profile(rails,z)
        ribbon('Horizontal louvre',[across(sign*x,z,15) for x in steps(l+8,r-8,36)],11,18,m['black'],F,4)
    for offset in (96,176,268):
        ribbon('Air guide',[across(sign*(offset+25*sin(t*pi)),248+347*t,8) for t in steps(0,1,31)],
               13,9,m['alloy'],F,4)
    p=across(sign*286,373,21)
    disc('Round grille port',p,29,19,m['trim'],F,5)
    disc('Radar insert',p+Vector((0,-10,0)),21,4,m['dark'],F,1.63,46)
    if sign>0:
        sport_mark(across(237,598,26),(.014,-1,.11),.83)
    end()


def nose():
    group('Front clip')
    for s in (-1,1):
        close_end(s,False)
        kidney(s)
        headlight(s)
        # Triangular cooling apertures with a narrow dividing vane.
        intake=[(257,168,168),(285,164,235),(369,165,348),(417,167,362),
                (618,172,373),(662,186,366),(747,219,238),(753,223,223)]
        parts=[]
        for a in samples([row[0] for row in intake],8):
            b,c=profile(intake,a)
            parts.append([across(s*a,mix(b,c,t),5) for t in steps(0,1,13)])
        quad('Outboard intake',parts,m['gap'],F)
        for j in (0,-1):
            cord('Intake lip',[p[j] for p in parts if abs(p[j].x)<610],4.1,m['trim'])
        flange=[]
        for t in steps(0,1,43):
            x=s*(604+178*t)
            v=366-166*t
            taper=soft(t/.064)*soft((1-t)/.106)
            flange.append([across(x,v+u*taper,depth*taper) for u,depth in
                          [(0,11),(5,15),(14,16),(33,13),(66,6),(102,.01)]])
        quad('Intake shoulder',flange,m['coat'],(s*.6,-1,.1))
        ribbon('Turning vane',[across(s*(492+101*t),181+186*t,13) for t in steps(0,1,21)],19,21,m['weave'],F,7)
        air=[]
        for v in steps(0,1,38):
            air.append([across(s*(774+62*v+u*19*sin(pi*v)**.27),175+296*v,8) for u in steps(-1,1,8)])
        quad('Air curtain',air,m['black'],(s*.7,-1,0))
        edge=[]
        for x in steps(0,1231,142):
            h=159+26*soft((x-491)/254)
            edge.append([across(s*x,h+dz,dx) for dx,dz in
                        [(-9,2),(9,4),(13,1),(19,-16),(13,-26),(-23,-27),(-55,-18)]])
        sections('Painted lower lip',edge,m['weave'],reverse=s<0)
        for x,z in [(431,431),(719,416)]:
            p=across(s*x,z,5)
            n=(s*x*.001,-1,0)
            ring('Assist sensor',p,10.8,8.7,2,m['alloy'],n,.86,42)
            disc('Sensor',p,8.7,2.4,m['coat'],n,1.07,42)
        line=[flank(y,.826,s)+Vector((0,0,1)) for y in steps(18,1610,97)]
        cord('Bonnet gap',line,2.55,m['joint'])
        path=[crown(9+24*t*t,s*t)+Vector((0,0,.85)) for t in steps(0,1,67)]
        path.extend(flank(33-15*v,.826*v,s)+Vector((0,0,.85)) for v in steps(.01,1,22))
        cord('Hood line',path,2.36,m['joint'])
    roundel((0,39,689),(0,-.81,.59),40)
    badge_plate(False)
    end()

def tail_lamp(sign):
    group('Laser tail lamp')
    stations=[(272,856,856),(365,812,867),(533,805,891),(673,799,905),(774,777,911),
             (837,755,920),(927,754,926),(1092,793,928),(1177,833,919),(1196,872,873)]
    def lamp(a,t,d):
        lo,hi=profile(stations,a)
        return across(sign*a,mix(lo,hi,t),d+5*sin(pi*t),True)
    xs=samples([a[0] for a in stations],9)
    for label,a,b,d,key in [('Housing',0,1,6,'iris'),('Reflector',.067,.935,8,'tail'),
                            ('Inner shade',.19,.63,10,'trim'),('Glass',.026,.96,19,'ruby')]:
        quad(label,[[lamp(x,v,d) for v in steps(a,b,21)] for x in xs],m[key],(sign*.56,1,0))
    for j in range(3):
        path=[lamp(x,.578+.077*j,12) for x in steps(316+j*95,812+j*94,52)]
        path.extend(lamp(812+j*94+42*t,.578+.077*j+.13*t,12) for t in steps(.05,1,11))
        path.extend(lamp(854+j*94+53*t,.708+.077*j-.475*t,12) for t in steps(.05,1,16))
        path.extend(lamp(x,.23+.077*j,12) for x in steps(907+j*94,1135+j*8,21))
        cord('Fibre path',path,3.5,m['light'],10)
    cord('Stop blade',[lamp(x,.8,11) for x in steps(697,1144,49)],5,m['tail'])
    cord('Reverse',[lamp(x,.24,12) for x in steps(411,584,23)],4,m['grey'])
    end()


def tail():
    group('Trunk and valance')
    for sign in [-1,1]:
        close_end(sign,True)
        tail_lamp(sign)
        # The lower moulding swings forward across the wheel cut-outs.
        rows=[]
        for x in steps(0,1305,172):
            h=385-105*soft((x-546)/153)
            low_z=163+56*soft((x-397)/332)
            if x>827:
                low_z-=53*soft((x-827)/474)
                h-=61*soft((x-962)/343)
            rows.append([across(x*sign,z,d,True) for z,d in
                        [(h+8,-2),(h,1),(h-8,3),(h-24,5),(low_z+39,5),(low_z+25,7),
                         (low_z+8,4),(low_z,-9),(low_z,-74),(low_z+10,-161)]])
        quad('Rear insert',rows,m['dark'],(sign*.6,1,0))
        reflector=[]
        for z in steps(251,558,43):
            w=14*min(1,(558-z)/37,(z-251)/14)
            reflector.append([across(sign*(779+u),z,4,True) for u in steps(-w,w,8)])
        quad('Vertical reflector',reflector,m['tail'],(sign,1,0))
        blade=[across(x*sign,396-6*(x/588)**3,-1.45+6.4*soft(x/435),True) for x in steps(0,545,43)]
        blade.extend(across(x*sign,z,5,True) for x,z in [(575,384),(603,374),(631,343),(672,302)])
        cord('Lower crease',blade,3.64,m['alloy'])
        # Stepped rear kick plate, spanning the two exhaust apertures.
        ledge=[]
        for x in steps(9,576,82):
            h=350-9*soft((x-420)/131)
            ledge.append([across(sign*x,h+z,d-2.05,True) for z,d in
                         [(17,4),(11,6),(0,8),(-6,8),(-17,10),(-24,9)]])
        quad('Diffuser crown',ledge,m['alloy'],B)
        lid=[(0,598),(.17,598),(.65,601),(.816,639),(.92,743),(1,922)]
        seam=[]
        for t in steps(0,1,91):
            z=profile(lid,t)[0]
            seam.append(across(sign*637*t,z,12 if z>793 else 2.8,True))
        cord('Liftgate joint',seam,2.9,m['joint'])
        cord('Trunk joint',[crown(y,sign)+Vector((0,0,1.1)) for y in steps(4234,4801,55)],2.7,m['joint'])
        for x in (386,697):
            p=across(sign*x,519,1.7,True)
            ring('Sonar surround',p,10,8,3,m['alloy'],(sign*.3,1,.1),.75,43)
        for j in (0,1):
            a=sign*(281+131*j)
            p=across(a,232,13,True)
            n=(sign*.124,1,.04)
            group('Rolled tailpipe',p,frame(n))
            lathe('Burnished tip',zero,[(50,-130),(56,-31),(56,2),(55,6),(53,7.5),
                  (50,7.5),(48,6),(47,1),(47,-120)],m['alloy'],T,91)
            ring('Bright line',(0,0,7),54,49,2.3,m['spoke'],T,.97,102)
            disc('Dark bore',(0,0,-6),49,13,m['gap'],T,2,71)
            end()
        wing_rows=[]
        for x in steps(106,614,84):
            h=341-99*soft((x-489)/127)
            low_z=177+18*soft((x-511)/104)
            wing_rows.append([across(sign*x,z,d,True) for z,d in
                    [(h+13,-8),(h+9,3),(h,8.36),(h-13,7),(low_z+8,7),(low_z,5),(low_z,-91)]])
        quad('Carbon diffuser',wing_rows,m['weave'],(sign*.2,1,0))
        for x in [21,209,511]:
            p=across(sign*x,241,4,True)-Vector((0,99,0))
            panel('Diffuser strake',p,13,179,6,198,m['weave'],3.1,(sign*.12,1,0))
    badge_plate(True)
    roundel((0,4718,911),(0,1,.27),48)
    sport_mark(across(-409,923,10,True),(-.18,1,.17),1.19)
    end()


def model(variant):
    road_finishes('Portimao blue','1c469b')
    m.update({'weave':paint('Carbon twill','24262b',.255,.38,display='carbon',coat=.58),
              'badge':paint('Sky enamel','1a78bb',.241,.48,coat=.4),
              'indigo':paint('Ultramarine','18317f',.44),
              'caliper':paint('M red','b81c26',.238,.4,coat=.52),
              'inlay':paint('Kyalami insert','a95c2c',.62,0,.255),
              'ruby':tinted('Tinted blade','9d1520',.33,.08,.27)})
    bench['grain'][m['weave']]=1.
    coachwork()
    nose()
    tail()
    for sign in (-1,1):
        belt(sign)
        rolling_stock(sign,front,1610,275,35,19,190,True,'M')
        rolling_stock(sign,rear,1598,285,30,20,185,False,'M')
    group('Floorpan')
    panel('Flat floor',(0,2362,155),1170,4400,155,64,m['dark'],19,T)
    panel('Sill plate',(0,2295,157),1618,2093,75,53,m['dark'],14,T)
    for y in [294,4417]:
        panel('Cross-member',(0,y,180),1583,402,91,67,m['dark'],31,T)
    cushion('Dashboard closing panel',(0,1608,605),(747,162,288),m['floor'])
    cushion('Parcel shelf',(0,3694,967),(648,425,86),m['floor'],(.52,.67))
    cushion('Firewall',(0,3395,592),(759,173,342),m['leather'])
    for s in (-1,1):
        cushion('Rear headrest',(s*362,3457,1031),(149,81,112),m['leather'],(.62,.6),29)
    for sign in [-1,1]:
        # Dark inner waist and door tops at the lower edge of the side glass.
        rows=[]
        for y in steps(1614,3721,141):
            p=flank(y,1,sign)
            rows.append([p+Vector((-sign*x,0,z)) for x,z in [(2,2),(14,4),(37,4),(54,-2),(64,-28),(69,-133)]])
        quad('Interior window return',rows,m['leather'],(-sign,0,.4))
    driver_cell(1720,2494,364,1.037,'leather',1)
    end()
