"""Static Optimus Gen 2 exterior. The 1730 mm stature is an indicative
scale. Geometry follows the white exhibition prototype in Tesla's front
three-quarter portrait and the November 2025 showroom photographs.
"""


def finishes():
    m.update({
        'ivory':paint('Ceramic white','eeeef0',.302,.092,.06,coat=.113),
        'ivory2':paint('Articulated white','e5e6e9',.33,.099,.091,coat=.082),
        'seam':paint('Panel return','282a30',.463,.171),
        'neck':paint('Neck knit','191a21',.715,.017,.898,'knit'),
        'shield':paint('Obsidian visor','0b0d12',.118,.453,coat=.43),
        'cheek':paint('Mask surround','22232b',.487,.156,.387,'twill'),
        'shell':paint('Lower thorax','24252b',.318,.352,.118,coat=.069),
        'joint':paint('Joint gaiter','181920',.704,.018,.741,'twill'),
        'core':paint('Carbon case','1b1e25',.452,.283,.178),
        'motor':paint('Hip drive','292b31',.395,.437,.208),
        'clamp':paint('Drive flange','363841',.293,.576),
        'alloy2':paint('Cast frame','202127',.433,.404,.197),
        'fastener':paint('Fastener','45464a',.328,.742),
        'shaft':paint('Rod coating','55565c',.192,.743),
        'silicon':paint('Palm pad','1b1c23',.647,.09,.514),
        'mark':paint('Metal inlay','6d6e72',.228,.644),
        'boots':paint('Shoe upper','2c2c31',.49,.081,.29),
        'tread':paint('Rubber outsole','15161a',.648,.061,.297),
    })


# Each station gives Z, centre X/Y, half-width, half-depth and exponent.
HEAD=[(1494,0,-5,44,45,2.55),(1500,0,-24,46,70,2.598),(1506,0,-31,49,82,2.92),
      (1513,0,-29,56,87,2.984),(1534,0,-21,66,97,2.854),(1567,0,-13,75,110,2.583),
      (1601,0,-9,79,116,2.394),(1624,0,-8,79.992,114.4,2.281),
      (1653,0,-5,76,105,2.221),(1678,0,-4,69,93,2.13),
      (1699,0,-5,55.11,75,2.075),(1712.2,0,-7,43.27,57.97,2.033),
      (1722,0,-8,29.35,38.24,2.018),(1727.62,0,-8,14.25,18.7,2.006),
      (1729.37,0,-8,6.939,9.51,2.),(1730,0,-8,.096,.12,2.)]
VISOR=[(0,1507),(23,1509),(51,1517.877),(64,1525.343),(73,1536.77),
       (78.1,1551.058),(84.4,1607.9),(88.9,1630.28),(96.3,1643.78),
       (109,1653.73),(132.6,1662.09),(160,1668),(180,1669)]


def head():
    group('Visor and collar')
    fairing('Stretch collar',[(1375,0,18,143,82,3.02),(1386,0,17.456,142.71,84.58,3.016),
             (1391,0,16.411,139.126,83.618,2.997),(1401,0,14.673,122.73,79.811,2.849),
             (1411,0,10.716,107.81,77.725,2.731),
             (1429,0,7,84,73,2.485),(1450,0,8,66.9,62,2.18),
             (1472,0,6,59.64,57.894,2.201),(1490,0,1,58.8,60,2.32),
             (1509,0,-3,60,66,2.31),(1541,0,-8,65.21,79.3,2.51)],m['neck'],128,6)
    fairing('Under mask',HEAD,m['cheek'],144,6)
    def visor(u,t):
        a=(2*u-1)*pi
        h=profile(VISOR,abs(a)*180/pi)[0]
        z=mix(h,1729.981,sin(1.57*t))
        return on_part(HEAD,z,a,1.32*bound((1730-z)/3)**.348)
    mantle('Smoked optical surface',[[visor(u,t) for u in steps(0,1,176)[:-1]] for t in steps(0,1,85)],
           m['shield'],1.6,.384,True)
    cord('Fine visor surround',[visor(t,0) for t in steps(0,1,280)[:-1]],.879,m['alloy'],10,True)
    end()


TORSO=[(927,0,-31,37,41,3.04),(930,0,-28,46,56,3.208),
       (952,0,-12,67,78.42,3.141),(974,0,0,96.92,93.717,3.351),
       (987,0,4.47,113.41,98.166,3.532),(1003,0,5,120.919,100.391,3.604),
       (1032,0,5.3,122.174,102.959,3.484),(1068,0,5.1,122.083,105.63,3.342),
       (1128,0,5.4,126.723,109.296,3.298),(1183,0,5.55,133.144,112.17,3.35),
       (1225,0,5.737,141.6,115.064,3.286),(1240,0,5.13,148.33,117.113,3.313),
       (1255,0,5.272,152.79,118.862,3.21),(1276,0,7.721,153.415,117.474,3.166),
       (1310,0,13.719,153.11,110.46,3.114),(1340,0,18.78,152.56,102.528,3.122),
       (1379,0,18.55,146.412,86.7,3.023),(1394,0,15.277,135.94,80.91,2.983),
       (1401,0,12.07,119.64,76.29,2.833)]


def shoulder_angle(z):
    return profile([(1031,94),(1081,93),(1098,89),(1109,73.74),(1124,68.992),
                    (1150,65.46),(1246,66.02),(1301,61.7),(1373,56.043),(1400,56)],z)[0]


def chest(a,z):
    # The pectoral break runs back under the shoulder rather than straight
    # across the chest. Flatten the flanks below it to catch a vertical strip.
    s,c=sin(a),cos(a)
    counter=soft((z-1121)/97)*soft((1354-z)/77)
    q=z-16.707*s*s*counter
    x,y,_=on_part(TORSO,q,a,0)
    if c>0:
        y-=7.41*soft((z-1149)/105)*soft((1373-z)/122)*c
        y+=7.541*exp(-((abs(x)-98.781)/17.414)**2)*c*soft((1243-z)/35)*soft((z-1000)/132)
    return Vector((x,y,z))


def tesla_inlay():
    # Planar artwork is wrapped onto the double-curved chest as raised foil.
    def ink(i,poly):
        points=[]
        for x,y in poly:
            x+=(i-2)*32.224
            z=1319.74+y
            lo,hi=-1.04,1.04
            for _ in range(18):
                a=(lo+hi)/2
                if chest(a,z).x<x:
                    lo=a
                else:
                    hi=a
            p=chest((lo+hi)*.5,z)
            points.append(tuple(p+Vector((0,-.335,.075))))
        trim(mesh('Letter inlay',points,[tuple(range(len(points)))],m['mark'],False),.43,.048)
    def stroke(i,y):
        ink(i,[(-4.69,y),(4.69,y),(5.839,y+2.043),(-5.839,y+2.043)])
    stroke(0,3.45)
    ink(0,[(-1.03,-5.28),(1.03,-5.28),(1.03,3.46),(-1.03,3.46)])
    for y in (-5.262,-.94,3.45):
        stroke(1,y)
    ink(2,[(-5.711,-5.267),(5.522,-5.267),(5.522,1.117),(-3.474,1.117),
           (-3.474,3.4),(4.667,3.4),(5.694,5.493),(-5.573,5.493),
           (-5.573,-.928),(3.392,-.928),(3.392,-3.16),(-4.784,-3.16)])
    ink(3,[(-5.343,-5.267),(4.736,-5.267),(5.765,-3.193),(-3.142,-3.193),
           (-3.142,4.55),(-5.343,5.541)])
    stroke(4,3.45)
    ink(4,[(-5.474,-5.264),(-3.341,-5.264),(-3.341,-1.021),(3.341,-1.021),
           (3.341,-5.264),(5.474,-5.264),(5.474,1.111),(-5.474,1.111)])


def thorax():
    group('Thorax')
    # Dark belly pan and continuous foam core underneath the white covers.
    def core(u,t):
        a=tau*u
        z=mix(927,1399,t)
        sink=3.057*soft((z-(1039+16.47*(1-cos(a))))/10)
        return chest(a,z)-sink*Vector((sin(a),-cos(a),0))
    sections('Underbody shell',[[core(u,t) for u in steps(0,1,144)[:-1]]
                                for t in steps(0,1,107)],m['shell'])
    def front(u,t):
        b=u*2-1
        z=mix(1051.5+13.34*abs(b)**3.043,1386.5-1.511*b*b,t)
        return chest(radians(shoulder_angle(z))*b,z)
    mantle('Chest armour',[[front(u,t) for u in steps(0,1,132)] for t in steps(0,1,87)],
           m['ivory'],2.146,.694)
    def back(u,t):
        b=u*2-1
        z=mix(1092.23-26.52*b*b,1384-4.23*b*b,t)
        arc=profile([(1052,85),(1136,85.2),(1192,79.3),(1221,67.3),
                     (1241,57),(1301,52),(1384,59)],z)[0]
        return chest(pi+radians(arc)*b,z)
    mantle('Scapular cover',[[back(u,t) for u in steps(0,1,122)] for t in steps(0,1,84)],
           m['ivory2'],2.279,.663)
    tesla_inlay()
    end()

def waist_drive(at,r,height,centre=False):
    group('Waist bearing' if centre else 'Hip housing',at)
    h=height*.5
    lathe('Machined case',zero,[(r*.74,-h),(r*.94,-h),(r-.4,-h+1),
          (r,-h+1.844),(r,h-2.236),(r-.579,h-.795),(r-1.8,h),(r*.684,h)],
          m['motor'],T,104,False)
    for q in (-1,1):
        disc('Drive flange',(0,0,q*h),r*1.026,4.286,m['clamp'],T,.72,84)
        disc('Circular cover',(0,0,q*(h+2.2)),r*.92,2.912,m['core'],T,.641,80)
        for i in range(6):
            a=i*tau/6
            bolt((.805*r*sin(a),.805*r*cos(a),q*(h+3.552)),(0,0,q),2.178,m['fastener'])
    for deg in (-51,51,134,226):
        rad=radians(deg)
        group('Lugs', (sin(rad)*r,-cos(rad)*r,0),Matrix.Rotation(rad,3,'Z'))
        for q in (-1,1):
            z=q*(h-9.574)
            panel('Mounting ear',(0,-1.643,z),20.71,16.12,6.836,14.611,m['alloy2'],1.411)
            bolt((0,-9.052,z),F,4.229,m['fastener'])
        end()
    for q in (-1,1):
        for a in (-.399,.399):
            axis=(sin(a)*q,-cos(a)*q,0)
            p=Vector(axis)*r
            bolt(p,axis,2.201,m['fastener'],False)
        z=-h*.461 if centre else h*.492
        panel('Inspection rim',(0,-q*r,z),21.24,13.44,3.413,2.214,m['alloy2'],.425,(0,-q,0))
        panel('Drive cover',(0,-q*(r+1.11),z),18.34,11,2.611,.386,m['gap'],.156,(0,-q,0))
    end()


def waist():
    group('Floating pelvis')
    waist_drive((0,-6,884),42.881,49,True)
    disc('Spinal sleeve',(0,-4,925),40.39,31,m['core'],T,2.347,92)
    ring('Waist seal',(0,-4,916),43.81,36.642,3.717,m['clamp'],T,.421,92)
    panel('Pelvic crossmember',(0,34,867),225,79.83,24.18,84,m['alloy2'],7.913)
    panel('Service cover',(0,77.841,867),146,54,14,7,m['core'],2.891,B)
    for side in (-1,1):
        mirrored('Hip cradle',side)
        disc('Transverse joint',(109,22,862.661),48.452,114,m['alloy2'],F,3.128,92)
        disc('Pivot rim',(109,81,862.661),45.18,7.248,m['clamp'],B,1.711,92)
        disc('Blind hub',(109,85,862.661),40.221,4.832,m['core'],B,1.114,88)
        for i in range(8):
            a=i*pi/4
            bolt((109+33.662*sin(a),87.416,862.661+33.662*cos(a)),B,2.707,m['fastener'])
        for y in (-16.52,57.314):
            p=Vector((26,y,924))
            v=Vector((106,y,881))-p
            group('Upper bridge',p+v*.5,Matrix.Rotation(.493,3,'Y'))
            panel('Chamfered yoke',zero,110,27,11,26,m['motor'],3.343)
            panel('Yoke relief',(0,0,13.49),60.892,12.91,5.727,1.197,m['alloy2'],.46,T)
            end()
        waist_drive((109,-21,857.711),39.904,49.573)
        disc('Steering collar',(109,1.72,821.52),39.268,22.46,m['core'],T,2.383)
        disc('Split collar',(109,1.72,820.11),40.922,7.182,m['clamp'],T,1.038)
        for i in range(12):
            a=i*pi/6
            axis=(sin(a),-cos(a),0)
            bolt((40.671*axis[0]+109,1.72+40.671*axis[1],820),axis,1.93,m['fastener'],False)
        for q in (-1,1):
            panel('Clevis',(109+q*28.619,4.7,797.8),48,57,21,13.19,m['alloy2'],2.991,R)
        disc('Femur pivot',(109,4,780.641),16.55,81.106,m['motor'],R,1.18)
        for q in (-1,1):
            disc('Pressure plate',(109+q*39.77,4,780.641),12.112,6.705,m['clamp'],R,.86)
            bolt((109+q*43.1,4,780.641),(q,0,0),5.63,m['fastener'])
        panel('Hinge leg',(109,5,752),43.873,81.28,17.968,30.4,m['alloy2'],3.645,R)
        disc('Lower hinge',(109,-1.413,741.978),17.936,84.781,m['motor'],R,1.027)
        finish_side(side)
    end()

FEMUR=[(429,106,-49,38,53,2.31),(449,106,-50,45.613,58.517,2.323),
       (501,107,-49.42,49.317,64.867,2.44),(580,108,-42.3,57.464,74.318,2.794),
       (655,108.753,-29.306,62.416,81.547,2.876),(704,109,-14.321,61.484,76.729,2.859),
       (756,109,1.235,56.62,66.651,2.831),(808,109,3.262,49.867,55.329,2.751)]
# The high outside flange wraps the bearing while the inner face falls
# away to expose the hip link. An oblique gap meets the dark inner knee.
FEMUR_EDGE=[(-180,711,440),(-140,689,438),(-112,677,436),(-90,676,509),
            (-69,677,557),(-53,680,535),(-44,685,482),(-39,694,454),
            (-23,701,467),(0,704,470),(28,713,467),(49,731,458),
            (60,763,449),(77,801,442),(84,805,439),(93,801,437),
            (107,777,436),(127,732,437),(146,719,437),(180,711,440)]


def femur():
    group('Femur')
    def seam(a):
        return profile(FEMUR_EDGE,a*180/pi)
    def outer(u,t):
        a=(2*u-1)*pi
        top,bottom=seam(a)
        return on_part(FEMUR,mix(bottom,top,t),a)
    mantle('Rolled thigh cover',[[outer(u,t) for u in steps(0,1,148)[:-1]] for t in steps(0,1,72)],
           m['ivory'],3.346,.831,True)
    def liner(u,t):
        a=(2*u-1)*pi
        top,bottom=seam(a)
        z=mix(440+21.47*max(0,cos(a))**4,top-2.774,t)
        return on_part(FEMUR,z,a,-4.483)
    mantle('Graphite lining',[[liner(u,t) for u in steps(0,1,108)[:-1]] for t in steps(0,1,32)],
           m['core'],2.071,.813,True)
    # The oblique panel gap follows the compound bend up the inner thigh.
    for a0 in (-42,131):
        a=radians(a0)
        top,bottom=seam(a)
        path=[on_part(FEMUR,z,a+radians(1.432)*sin(pi*(z-bottom)/(top-bottom)),.055)
              for z in steps(bottom+.37,top-.44,86)]
        cord('Flank seam',path,.49,m['seam'])
    for q in (-1,1):
        panel('Bearing support',(109+38.042*q,1.97,731),75,128,34,11.44,m['core'],3.281,R)
        disc('Upper bearing',(109+q*41.674,2.29,745.713),23.842,10.398,m['alloy2'],R,1.46)
        bolt((109+q*46.742,2.29,745.713),(q,0,0),6.674)
    panel('Femur bed',(109,-17.823,673.11),82,79.264,21,94.133,m['core'],6.19)
    # The bridge and the two inner collars stay behind the cutbacks.
    axle('Internal spine',(109,-22,691),(106,-48,442),18.744,m['core'],2.452)
    for z in (527,659):
        x,y,w,d,p=profile(FEMUR,z)
        disc('Panel support',(x,y,z),w-1.911,9.441,m['core'],T,1.494)
    disc('Knee pivot',(106,-46,438),30.31,52.395,m['joint'],R,5.46,96)
    for q in (-1,1):
        disc('Patella bushing',(106+q*24.213,-46,438),16.344,4.467,m['clamp'],R,1.483)
        bolt((106+q*26.402,-46,438),(q,0,0),6.662)
    end()


TIBIA=[(59,106,11.3,14.207,19.146,2.46),(94,106,11.87,15.215,24.348,2.682),
       (138,106,3.6,16.113,28.587,2.64),(217,106,-8.613,19.73,37.216,2.838),
       (293,106,-24.556,22.823,44.974,2.726),(366,106,-39.805,28.294,45.686,2.473),
       (411,106,-45.936,32.86,49.927,2.36),(438,106,-49.39,37.617,54.671,2.242),
       (470,106,-50.77,43.712,55.416,2.334)]


def lower_leg():
    group('Tibia and ankle')
    def lower(a):
        return 382.9+62.286*(abs(a)/1.611)**1.856
    # Stop the cap where the thigh line and shin intersect.
    def knee(u,t):
        a=1.611*(2*u-1)
        return on_part(TIBIA,mix(lower(a)+.421,466.619-20.714*(a/1.611)**2,t),a)
    mantle('Patellar cap',[[knee(u,t) for u in steps(0,1,72)] for t in steps(0,1,36)],
           m['ivory2'],2.36,.583)
    def shin(u,t):
        a=(2*u-1)*(1.459+.149*soft((t-.771)/.219))
        z=mix(76.498+7.47*abs(sin(a)),lower(a)-.476,t)
        return on_part(TIBIA,z,a)
    mantle('Front shin rail',[[shin(u,t) for u in steps(0,1,72)] for t in steps(0,1,77)],
           m['ivory'],4.049,.826)
    def calf(u,t):
        a=pi+(2*u-1)*1.341
        z=mix(86.3+113.72*abs(sin(a))**2,424.42-32.94*abs(sin(a)),t)
        x,y,_=on_part(TIBIA,z,a)
        factor=soft((z-85)/171)
        crown=soft((z-309.036)/105.87)
        return 106+(x-106)*(1.217+.85*factor-1.123*crown),y+33.166+9.658*factor-55.74*crown,z
    mantle('Calf guard',[[calf(u,t) for u in steps(0,1,68)] for t in steps(0,1,69)],
           m['ivory2'],2.283,.729)
    panel('Rear knuckle',(106,-14,394.88),57.93,75.671,22.36,40.11,m['core'],4.906,R)
    axle('Calf backbone',(106,48,80),(106,2,417),14.86,m['alloy2'],1.954)
    for q in (-1,1):
        a=Vector((106+32.56*q,-24.311,387.867))
        b=Vector((106+26.728*q,54.861,73.47))
        v=b-a
        sliding_link(a,b,17.912,m['motor'],m['alloy2'],m['core'],.139,.497)
        axle('End sleeve',a+v*.485,a+v*.68,8.322,m['motor'],.612)
        axle('Lower shoulder',a+v*.649,a+v*.688,9.174,m['core'])
        for j,p in enumerate((a,b)):
            disc('Rod eye',p,11.338 if j else 12.917,13.148,m['alloy2'],R,1.183)
            axle('Shank',p+Vector((-q*28,0,0)),p+Vector((q*6.891,0,0)),5.102,m['shaft'])
            bolt(p+Vector((q*7.066,0,0)),(q,0,0),5.556,m['steel'])
        for t in (.181,.344,.452):
            bolt(a+v*t+Vector((q*17.901,0,0)),(q,0,0),1.882,m['fastener'])
    disc('Ankle pivot',(106,11,79.427),14.64,31.318,m['ivory2'],R,1.481)
    panel('Foot saddle',(106,32,56),67.914,51.867,19.729,29.613,m['alloy2'],3.281,R)
    for q in (-1,1):
        bolt((106+q*16.234,11,79.427),(q,0,0),6.258,m['edge'])
    end()

def foot():
    group('Foot',(106,31.72,0),Matrix.Rotation(radians(5.11),3,'Z'))
    # A continuous cap rises over the toes and wraps the ankle. The outsole
    # stays on the floor. The lateral opening is bounded by two rolled lips.
    def footprint(a):
        x,y=path_section((0,-84.37,50.92,135.422,2.714),a)
        x*=1-.176*soft((y+121.844)/98.452)
        return x-5.227*soft((-y-133)/68.977),y
    angles=steps(0,tau,152)[:-1]
    sole=[]
    for z,e in [(0,3.5),(.276,1.864),(.99,.83),(2.351,.154),(5.713,0),
                (10.93,.116),(12.258,.59),(12.962,1.434),(13.224,2.196)]:
        row=[]
        for a in angles:
            x,y=footprint(a)
            upturn=4.682*soft((-y-170.332)/55.527)
            row.append((x-e*sin(a),y+e*cos(a),z+upturn))
        sole.append(row)
    sections('Grip sole',sole,m['tread'])
    def vamp(u,t):
        a=tau*u
        x,y=footprint(a)
        vx,vy=path_section((0,.77,36.36,43.96,2.408),a)
        side_open=soft((y+122.14)/108.564)*soft((47.81-y)/31.953)
        dz=38.721*side_open+4.439*soft((-y-168.218)/55.746)
        ease=1-(1-t)**1.458
        s=t*(1-t)
        z=12.836+dz+(78.913-6.072*cos(a)-dz)*t
        px=mix(x,vx,ease)+s*sin(a)*8.492
        py=mix(y,vy,t**1.233)-6.32*cos(a)*s
        return px,py,z
    mantle('Instep and toe box',[[vamp(u,t) for u in steps(0,1,158)[:-1]] for t in steps(0,1,46)],
           m['boots'],2.98,.796,True)
    cord('Collar binding',[vamp(a/tau,1) for a in angles],1.19,m['seam'],10,True)
    cord('Lower piping',[vamp(a/tau,0) for a in angles],.811,m['black'],8,True)
    panel('Heel cradle',(0,-22.17,23.841),61.7,123.07,24.42,23.62,m['core'],6.188,T)
    disc('Shoe pivot',(0,-9.374,34.189),17.67,64.533,m['clamp'],R,1.998)
    for q in (-1,1):
        bolt((q*32.111,-9.374,34.189),(q,0,0),5.786)
    end()

ARM=[(943,207,-10,31.623,32.684,2.213),(973,205.6,-7.1,36.779,36.77,2.208),
     (1014,204.316,-2.771,43.417,42.613,2.181),(1048,204.48,2.873,45.617,46.313,2.116),
     (1084,204.849,6.98,41.976,42.983,2.331),(1115,204.606,9.013,41.632,43.67,2.288),
     (1184,203.211,13.428,45.088,46.698,2.238),(1221,202.177,15.22,46.438,48.89,2.14),
     (1250,202.738,15.921,49.418,51.99,2.196),(1291,203.617,16,52.116,55.512,2.21),
     (1313,203.173,16.61,52.012,55.41,2.146),(1342,201.771,16.628,46.972,50.5,2.107),
     (1360,199.63,15.604,39.78,43.533,2.055),(1375,196.127,14.221,24.139,28.378,2.071),
     (1381,194.916,13.2,4.313,6.221,2.042)]


def arm():
    group('Shoulder and elbow')
    disc('Arm bearing',(164,14.511,1320.713),45.96,51.536,m['core'],R,7.144,88)
    disc('Bearing face',(178.139,14.511,1320.713),42.831,11.957,m['joint'],R,3.587)
    table=[(z,x,y,w-3.22,d-3.22,p) for z,x,y,w,d,p in ARM if z>=1184]
    fairing('Cap liner',table,m['alloy2'],76,4)
    def shoulder(u,t):
        a=tau*u
        h=1376.631-49.064*soft((sin(a)-.785)/.15)-7.118*soft((-sin(a)-.766)/.216)
        return on_part(ARM,mix(1224.116,h,t),a)
    mantle('Shoulder cup',[[shoulder(u,t) for u in steps(0,1,132)[:-1]] for t in steps(0,1,46)],
           m['ivory'],2.641,.881,True)
    disc('Upper arm coupling',(202.177,15.22,1223.117),45.148,15.393,m['core'],T,2.01,92)
    def bellows(u,t):
        z=mix(971.151,1141.54,t)
        distance=(z-1004.149)/15.72
        fold=(.5+.5*cos(distance*tau))**6
        return on_part(ARM,z,tau*u,-1.81-1.691*fold)
    mantle('Flexible elbow',[[bellows(u,t) for u in steps(0,1,80)[:-1]] for t in steps(0,1,132)],
           m['joint'],1.574,.283,True)
    def arm_cut(a):
        return 1100.193+18.658*abs(cos(a))**4-37.306*abs(sin(a))**5-6.412*sin(a)
    def sleeve(u,t):
        a=(u*2-1)*pi
        return on_part(ARM,mix(arm_cut(a),1222.64,t),a)
    mantle('Bicep',[[sleeve(u,t) for u in steps(0,1,124)[:-1]] for t in steps(0,1,43)],
           m['ivory2'],2.711,.691,True)
    for a in (0,pi):
        cord('Upper arm split',[on_part(ARM,z,a,.007)
             for z in steps(arm_cut(a),1222.6,61)],.521,m['seam'])
    def cuff(u,t):
        a=tau*u
        h=980.206+12.714*abs(sin(a))**2+63.356*soft((abs(sin(a))-.576)/.417)-5.913*sin(a)
        return on_part(ARM,mix(960.412,h,t),a)
    mantle('Lower elbow shield',[[cuff(u,t) for u in steps(0,1,136)[:-1]] for t in steps(0,1,38)],
           m['ivory'],2.553,.681,True)
    disc('Elbow base',(206,-7.4,967),32.835,17.731,m['core'],T,3.813)
    end()
    group('Forearm and wrist')
    # The twin ribs fork around an open wrist. Profile stations run from
    # the ball ends to the wider collar at the base of the elbow armour.
    def rib(u,t):
        z=mix(813.469,958.907,t)
        x,y,w,d,p=profile([(812,211,-36,16.68,19.22,2.222),
              (829,211,-32.36,22.339,21.571,2.226),(852,209.23,-27.92,28.7,23.43,2.32),
              (916,207.61,-16.64,32.055,29.618,2.219),
              (960,206,-7.632,34.391,34.417,2.154)],z)
        sweep=.357+.433*soft((z-915.141)/44)+.184*soft((861.396-z)/40.751)
        a=pi/2+(2*u-1)*sweep
        return (*path_section((x,y,w,d,p),a),z)
    for q in (-1,1):
        def rail(u,t):
            x,y,z=rib(u if q>0 else 1-u,t)
            if q<0:
                return 2*(205.326+6.014*(1-t))-x,y,z
            return x,y,z
        mantle('Forearm rib',[[rail(u,t) for u in steps(0,1,28)] for t in steps(0,1,56)],
               m['ivory2'],5.443,1.127)
        panel('Hinge ear',(211+q*14.71,-36.1,816.21),25.171,22.984,10.161,8.162,m['ivory2'],2.661,R)
        bolt((211+q*19.181,-36,812.138),(q,0,0),5.837,m['edge'])
    fairing('Forearm collar',[(941,206,-11,32.561,32.386,2.158),
            (952,206,-8.311,34.373,34.173,2.169),(958.977,205.98,-7.871,34.72,34.591,2.149)],m['ivory2'],80,4)
    disc('Carpal shaft',(211,-36.14,812.574),12.243,31.512,m['alloy2'],R,1.663)
    for q in (-1,1):
        a=Vector((206,-8+q*28,939.134))
        b=Vector((211,-36+q*20,812.578))
        sliding_link(a,b,15.227,m['motor'],m['core'],m['shaft'],.091,.735)
        axle('Tie anchor',a,Vector((206,-7.91,953.3)),6.576,m['alloy2'])
        axle('Mounting bar',b,Vector((211,-36,812.578)),6.063,m['alloy2'])
        for p in (a,b):
            disc('Tie rod eye',p,8.831,11.332,m['alloy2'],B,.647)
            bolt(p+Vector((0,5.547*q,0)),(0,q,0),4.887,m['steel'])
        axle('Wrist bar',b,Vector((211,-36,795.4)),6.289,m['alloy2'])
    disc('Wrist swivel',(211,-36,798.66),19.53,11.654,m['core'],T,2.121)
    end()

def phalanx(a,b,width,thick,distal=False,thumb=False):
    # Local Z points towards the wrist. The pad and hard back have a
    # different termination at the fingertip and at the folding joints.
    a,b=Vector(a),Vector(b)
    normal=Vector((-.601,.799,0) if thumb else B)
    n=(a-b).normalized()
    length=(a-b).length
    d=normal.cross(n).normalized()
    group('Distal pad' if distal else 'Finger link',b,Matrix((d,n.cross(d),n)).transposed())
    w,h=width/2,thick/2
    if distal:
        shape=[(-2.41,0,.38,w*.283,h*.283,2.231),
               (-.583,0,.726,w*.719,h*.684,2.36),(2.734,0,.793,w*.904,h*.838,2.654),
               (length*.38,0,1.15,w*.958,h*.899,2.59)]
    else:
        shape=[(-3.08,0,1.49,w*.698,h*.49,2.296),(-.618,0,1.182,w*.905,h*.711,2.731),
               (4.101,0,1.186,w*.955,h*.827,2.624)]
    shape.extend([(length*.694,0,1.212,w*.969,h*.842,2.492),
                  (length-1,0,1.104,w*.91,h*.792,2.535),
                  (length+2.54,0,1.052,w*.683,h*.508,2.116)])
    fairing('Grip',shape,m['silicon'],40,3)
    def back(u,t):
        a=(2*u-1)*(1.461 if distal else 1.633)
        first=(4.57 if distal else .267)+abs(sin(a))**3*(5.832 if distal else 1.896)
        last=length-1.273+.945*sin(a)**2
        k=.874+.146*soft(t*2.64)-.031*t
        x,y=path_section((0,-.497,w*k,h*k,2.417),a)
        return x,y,mix(first,last,t)
    mantle('Finger cap',[[back(u,t) for u in steps(0,1,24)] for t in steps(0,1,11)],
           m['ivory2'],.886,.225)
    if not distal:
        disc('Interphalangeal joint',(0,.318,0),h*.574,width*.835,m['core'],R,.468,32)
        for q in (-1,1):
            disc('Pivot end',(q*w*.85,.318,0),h*.283,.644,m['clamp'],R,.184,20)
    end()


def hand():
    group('Hand',(211,-36,798.421),Matrix.Rotation(1.212,3,'Z')@Matrix.Rotation(-.126,3,'X'))
    disc('Connector',zero,18.362,13.077,m['alloy2'],T,1.217)
    disc('Wrist band',(0,0,-11.531),21.226,13.525,m['ivory2'],T,1.454,96)
    ring('Cuff joint',(0,0,-12.303),21.33,20.522,.643,m['seam'],T,.122,84)
    for q in (-1,1):
        panel('Clip',(q*20.8,0,-12.414),10.378,14.381,2.88,4.91,m['ivory'],.792,R)
        bolt((q*23.249,0,-12.061),(q,0,0),2.04)
    palm=[(-104,4.864,-1,35.988,9.132,3.291),(-98.41,4.25,0,41.473,13.998,3.528),
          (-85.3,3.5,.643,42.089,15.566,3.691),(-70,2.454,1.343,39.436,18.676,3.182),
          (-53,0,1.63,35.792,19.467,2.864),(-31,-.117,.271,26.402,18.967,2.611),
          (-18.42,0,0,20.051,18.291,2.265),(-12.836,0,0,18.389,17.781,2.278)]
    fairing('Palm',palm,m['silicon'],76,4)
    def dorsal(u,t):
        a=(u*2-1)*mix(1.571,1.159,t)
        x=path_section(profile(palm,-98),a)[0]
        start=-102.76+.088*x+2.679*cos((x+36.15)*tau/20.12)
        z=mix(start,-24.034-14.563*sin(a)**4,t)
        return on_part(palm,z,a,1.292)
    mantle('Dorsal shell',[[dorsal(u,t) for u in steps(0,1,98)] for t in steps(0,1,39)],
           m['ivory'],1.486,.328)
    bolt(on_part(palm,-40.128,0,1.343),F,1.743,m['mark'])
    # Stagger the MCP joints, curve each digit independently and turn
    # the thumb across the palm. Individual links remain editable.
    for i,(length,gap,size) in enumerate([(76.2,-4.,19.93),(82.49,-1.4,19.41),(76.91,2.946,18.39),(65.273,6.8,16.72)]):
        x=-26.116+20.291*i
        z=-101.531+1.386*i
        a=Vector((x,-2.153,z))
        for j,(fraction,flex) in enumerate([(.414,3.372),(.31,13.644),(.276,27.661)]):
            angle=radians(flex+1.446*i)
            b=a+Vector((gap*fraction,length*fraction*sin(angle),-length*fraction*cos(angle)))
            phalanx(a,b,size*(1-.069*j),21.231-1.151*j-1.168*i,j==2)
            a=b
    cushion('Thenar pad',(-29,8.551,-63.826),(20.287,16.51,22.573),m['silicon'],(.981,.948),n=52)
    a,b,c=(-36.54,11.583,-66.28),(-53.22,19.283,-101.523),(-58.226,25.644,-130.321)
    phalanx(a,b,25.942,25.382,thumb=True)
    phalanx(b,c,23.123,23.738,True,True)
    end()


def model(key):
    finishes()
    head()
    thorax()
    waist()
    for s in (-1,1):
        mirrored('Limb',s)
        femur()
        lower_leg()
        foot()
        # Relax the arms slightly forward of the hip joint.
        pose=Matrix.Rotation(-.007,3,'Y')@Matrix.Rotation(-.054,3,'X')
        pivot=Vector((195,16,1320))
        group('Rest pose',pivot-pose@pivot,pose)
        arm()
        hand()
        end()
        finish_side(s)
