"""RS 5, working axes. Z=54 is the foot of the battery handgrip.
The optional tracker, shoe and quick-open stand follow the DJI hero shot.
"""


def tripod_leg():
    # A domed top skin and an open moulded underside, visible on the
    # front and rear product photos. Stations are along the extended leg.
    rows=[]
    for y,w,bottom,high in [(10.7,17.96,31.21,42.91),(14.1,20.51,30.43,43.62),
                (20.27,20.3,31.38,42.54),(26.7,19.95,31.756,41.06),
                (103,18.85,15.199,23.33),(129,18.2,9.557,17.24),
                (133,18.12,7.88,16.24),(136,18.04,5.19,15.52),
                (141,18.01,3.76,14.37),(146.77,17.29,3.75,13.12),
                (150.78,13,4.03,11.96),(153.3,8.41,4.73,10.68),
                (154.33,2.42,5.91,9.49)]:
        r=w/2
        crown=min(3.42,r*.68)
        section=[(r-.14,bottom+.32),(r,bottom+.81),(r,high-crown-.63)]
        section.extend(((r-.34)*cos(pi*j/36),high-crown*(1-sin(pi*j/36))) for j in range(37))
        section.extend([(-r,high-crown-.63),(-r,bottom+.81),(-r+.14,bottom+.32),
                        (-r+.36,bottom+.09),(-r+.77,bottom),(r-.77,bottom),(r-.36,bottom+.09)])
        rows.append([(-x,y,z) for x,z in section])
    sections('Domed leg',rows,m['grip'])
    # Open grid along the raked underside. The ribs terminate at both rails.
    group('Underside lattice',(0,78,37.55-.217*78),Matrix.Rotation(-atan2(.217,1),3,'X'))
    panel('Rib bed',(0,0,.01),15.51,102.4,2.33,.46,m['motor'],.18,D,steps=9)
    for s in (-1,0,1):
        panel('Longitudinal rib',(s*7.23,0,-2.06),1.09,102.2,.45,4.42,m['motor'],.16,D,steps=4,bevel=3)
    for i in range(14):
        start=-50+i*(100/13)
        panel('Cross rib',(0,start,-2.02),14.69,.97,.43,4.42,m['motor'],.147,D,steps=3,bevel=3)
        if i==13:
            break
        for sign in (-1,1):
            span_panel('Brace',(sign*7.1,start,-1.94),(0,start+100/13,-1.94),
                       .82,4.14,.39,m['motor'],.11,D)
    end()
    panel('Anti skid',(0,142.26,2.61),14.85,18.54,5.24,5.22,m['rubber'],1.54,D)
    for k in range(11):
        panel('Sole tread',(0,136.2+k*1.18,.132),10.3,.43,.21,.26,m['black'],.1,D,steps=3,bevel=2)
    panel('Leg bearing',(0,15.91,36.86),21.66,16.27,4.85,16.98,m['motor'],2.71,T)
    disc('Pivot pin',(0,17.34,36.61),3.29,21.79,m['track'],R,.31,56)
    for s in (-1,1):
        bolt((10.84*s,17.34,36.61),(s,0,0),2.41)


def stand():
    group('Quick opening stand')
    lathe('Stand centre',zero,[(10.5,22.6),(14.3,23.47),(15.35,26.16),(15.81,37.22),
                               (15.82,51.97),(15.26,53.52),(13.71,54),(9.71,54),(9.71,23)],
          m['motor'],T,144)
    # A central captive spindle joins the quick-open hub to the grip.
    lathe('Mount boss',zero,[(9.96,49.71),(10.24,51.28),(10.24,53.23),
                              (9.67,53.98),(2.62,53.98),(2.62,58.64),(2.34,58.97)],
          m['screw'],T,96,False)
    # Offset the external thread by half a turn from the tapped insert.
    verts,faces=[],[]
    for j in range(170):
        a,z=-tau*j/64,55.14+j*1.27/64
        for r,h in [(2.6,.287),(3.01,.054),(3.01,-.054),(2.6,-.287)]:
            verts.append((r*cos(a),r*sin(a),z+h))
        if j:
            for i in range(3):
                k=j*4+i
                faces.append((k-4,k,k+1,k-3))
    mesh('Stand thread',verts,faces,m['steel'])
    ring('Grip seal',(0,0,53.95),14.43,9.69,.166,m['black'],T,.064,96)
    turn_knob((0,0,24.07),D,10.27,8.03,lands=16,finish='track')
    cylinder_logo((0,0,46.13),15.85,7.73,m['black'])
    for i in range(3):
        group('Stand leg',zero,Matrix.Rotation((i*2)*pi/3,3,'Z'))
        tripod_leg()
        end()
    end()


def handle():
    group('Battery grip')
    base=panel('Grip base',(0,0,63.22),33.43,47.62,12.5,18.43,m['motor'],1.71,T,steps=17)
    recess(base,disc('Tripod recess',(0,0,56.97),3.32,6.64,m['gap'],D,.12,96))
    jack((0,0,54.005),D,6.23)
    usb_c(base,(0,-23.81,63.09),F)
    # Keep the port and tongue under the closed rubber cap. The lips turn
    # around the 12.5 mm corner of the base on either side of the USB mark.
    for name,y,w,h,r,t,finish in [('Port gasket',-23.58,18.92,11.94,2.14,.94,'gap'),
                                  ('Dust flap',-23.81,18.09,11.16,1.96,.92,'motor')]:
        rows=[]
        # Extrude in X. The two central faces have a straight section for
        # the symbol, followed by cylindrical sections on both sides.
        xsteps=[4.215,4.63,5.42,6.16,6.82]
        xsteps.extend(w/2-r+r*s for s,c in easing(12))
        for x in [-v for v in reversed(xsteps)]+xsteps:
            dx=max(0,abs(x)-4.215)
            rise=12.5-sqrt(12.5**2-dx**2)
            dy=max(0,abs(x)-w/2+r)
            height=h-2*r+2*sqrt(max(0,r*r-dy*dy))
            d=max(0,abs(x)-w/2+.35)
            inset=.35-sqrt(max(0,.35**2-d*d))
            rows.append([(x,y+rise+u,63.09+v) for u,v in
                         outline(t-2*inset,height,.41-inset,7)])
        sections(name,rows,m[finish])
    panel('Pull lip',(8.47,-23.48,63.09),1.56,5.74,.68,.67,m['black'],.25)
    panel('USB stem',(0,-24.28,63.09),6.26,.32,.152,.05,m['black'],.011)
    disc('Source mark',(-2.99,-24.28,63.09),.65,.05,m['black'],edge=.015,count=36)
    for s in (-1,1):
        x=-1.46 if s<0 else -.37
        span_panel('USB fork',(x,-24.28,63.09),(x+.99,-24.28,63.09+s*1.25),
                   .29,.05,.14,m['black'],.015)
        panel('USB branch',(x+1.62,-24.28,63.09+s*1.25),1.47,.29,.14,.05,m['black'],.015)
    disc('Port mark',(.85,-24.28,61.84),.48,.05,m['black'],edge=.01,count=24)
    panel('Port square',(1.91,-24.28,64.34),.96,.91,.11,.05,m['black'],.02)
    mesh('End arrow',[(2.77,-24.313,62.46),(3.98,-24.313,63.09),
                      (2.77,-24.313,63.72)],[(0,1,2)],m['black'],False)
    for poly in base.data.polygons:
        if max(abs(poly.normal.y),abs(poly.normal.z))>.99999:
            poly.use_smooth=False
    panel('Battery test',(16.56,9,63.2),8.14,6.51,2.05,.96,m['black'],.41,R)
    for i in range(4):
        panel('Battery pip',(16.75,-7.4+i*3.27,63.17),1.13,3.18,.51,.23,m['grey'],.087,R)
    panel('Battery gasket',(0,0,72.72),32.63,46.88,12.04,.69,m['gap'],.28,T)
    rows=[]
    for z,w,d,y,r in [(72.92,33,46.74,0,12.5),(74.77,33.17,46.83,0,12.84),
                      (79,33.03,46.52,.16,13.1),(83.21,32.96,44.9,.87,13.01),
                      (86.85,32.93,42,2.37,12.8),(90.42,32.91,39.63,3.41,12.63),
                      (96.27,32.22,39.03,3.62,12.5),(151.38,32.23,39.01,3.61,12.51),
                      (163.08,32.44,39.66,3.41,12.78),(168.74,32.64,41.5,2.67,13.2),
                      (173.04,33.75,46.49,.24,14.31),(177.1,35.31,51.17,-1.91,15.37),
                      (180.48,37.92,54.05,-2.35,15.82)]:
        rows.append([(x,y+dy,z) for x,dy in outline(w,d,r,18)])
    sections('Waisted handle',rows,m['grip'])
    for s in (-1,1):
        panel('Flush spine',(s*16.07,10.14,125.79),5.23,104.57,2.51,.53,m['motor'],.22,(s,0,0))
        lettering('RONIN',(s*16.24,1.26,106.2),31.98,6.77,m['black'],(s,0,0),-90)
    panel('Lock plate',(0,-1.92,181.77),39.23,57,15.9,4.94,m['motor'],1.52,T)
    end()


def controls():
    group('Command unit')
    profile=[(183,37.3,54.6,-1.36,15.7),(185,38.64,55.9,-1.07,16.4),
             (190,40.21,56.13,-.12,16.6),(197,41.25,56.9,.02,16.5),
             (202,43.57,58.68,-.17,16.1),(208,47.34,62.12,-1.08,15.73),
             (212,49.56,63.74,-1.26,15.14),(217,50.41,64.16,-1.46,15.55),
             (237,50.48,64.61,-1.67,15.42),(247,49.5,63.68,-1.74,15.51),
             (251,47.55,60.29,-1.67,15.32),(253,43.51,56.75,-1.63,14.85)]
    sections('Receiver block',[[(x,y+y0,z) for x,y in outline(w,d,r,16)] for z,w,d,y0,r in profile],m['coat'])
    panel('Bearing shell',(0,-6.73,236.71),43.64,46.82,12.64,39.91,m['motor'],2.16,T)
    disc('Pan housing',(0,-11.53,237.92),25.51,35.62,m['motor'],T,2.11,152)
    cylinder_logo((0,-11.53,232.7),25.558,10.43,m['white'])
    disc('Pan detent',(0,-11.53,255.98),24.71,1.42,m['gap'],T,.39,136)
    disc('Rotating rim',(0,-11.53,258.7),25.63,4.87,m['motor'],T,.83,148)
    group('Front wheel and trigger',(0,-34.35,196.6),Matrix.Rotation(radians(-14.4),3,'X'))
    disc('Shadow plate',(0,0,8.39),13.63,4.74,m['black'],T,.84,104)
    turn_knob((0,0,4.41),D,13.55,9.76,True,76)
    panel('Trigger root',(0,3,-7),27.1,17.22,6.35,19.47,m['motor'],2.33)
    panel('Trigger boot',(0,-6.26,-8.9),22.27,12.76,4.22,5.92,m['rubber'],2.39)
    panel('Trigger pad',(0,-8.14,-8.97),17.93,10.51,3.91,5.28,m['track'],1.97)
    end()
    for s in (-1,1):
        n=(s,0,0)
        group('Accessory rail',(s*25.65,-10.39,226.18))
        panel('NATO seat',zero,16.42,32.71,3.28,6.91,m['motor'],1.35,n)
        panel('Rail contact bed',(s*3.24,0,0),13.49,15.58,1.43,.89,m['gap'],.37,n)
        for j in range(3):
            for k in range(4):
                disc('RSA pad',(s*3.68,(k-1.5)*2.62,(j-1)*2.41),.79,.18,m['gold'],n,.07,24)
        for v in (-1,1):
            bolt((s*3.55,0,v*11.67),n,2.51)
            panel('Dovetail',(s*3.41,v*8.27,0),2.16,28.15,.77,4.25,m['track'],.54,n)
        end()
    group('Battery lock',(20.48,10.09,200.62))
    disc('Lock wheel',zero,9.31,7.65,m['motor'],R,.83,84)
    span_panel('Lever',(5,0,0),(5,11.3,6.61),6.21,4.47,3.08,m['edge'],.85,R)
    disc('Pivot',(6,0,0),6.38,3.89,m['edge'],R,.73,80)
    bolt((8.05,0,0),R,3.21,'steel')
    end()
    panel('Mode gate',(24.88,13.15,232.44),7.11,14.1,2.79,2.89,m['black'],1.08,R)
    panel('Mode selector',(26.03,13.15,233.14),6.28,6.79,1.89,2.62,m['track'],.63,R)
    for j,mode in enumerate(['FPV','PTF','PF']):
        lettering(mode,(25.26,4.99,227.5+5.13*j),4.61,1.92,m['grey'],R)
    for j,v in enumerate(['ON','RS']):
        side_switch((-24.91,9.87,217.81+20*j),L,v)
    group('Operator panel',(0,29.76,220))
    panel('Screen surround',(0,0,9.87),41.15,43.71,6.09,6.34,m['black'],2.71,B)
    panel('Touch glass',(0,3.12,9.91),37.74,38.51,4.21,1.19,m['glass'],.52,B)
    face('Gimbal status',(0,3.73,9.93),33.11,32.61,2.11,
         paint('RS status display','ffffff',.19,.06,display='rs-status',glow=.35),B)
    for z,label in [(-20.79,'M'),(-36,'')]:
        disc('Button',(-10.66,-.3,z),6.56,6.77,m['black'],B,.78,84)
        disc('Button face',(-10.66,3.18,z),5.27,1.84,m['motor'],B,.71,72)
        if label:
            lettering(label,(-10.66,4.15,z),4.33,4.11,m['white'],B)
        else:
            disc('Shutter dot',(-10.66,4.12,z),1.79,.13,m['red'],B,.05,60)
    disc('Joystick boot',(9.87,-.95,-26.87),10.37,9.19,m['rubber'],B,2.62,92)
    disc('Stick',(9.87,4.63,-26.87),4.04,5.21,m['motor'],B,.77,76)
    turn_knob((9.87,7.44,-26.87),B,6.38,3.8,lands=36)
    end()
    end()


def roll_stage():
    group('Pan rail')
    panel('Pan bearing cap',(0,-12.11,265.49),51.67,48.61,16.17,11.26,m['track'],1.61,T)
    panel('Yaw lock',(0,-37.19,266.55),29.18,16.21,6.38,7.14,m['motor'],1.84)
    turn_knob((4.23,-45.34,266.55),F,8.93,10.69,lands=56)
    bolt((-18.11,-36.88,266.55),F,3.18)
    curved=[(0,y,z) for y,z in [(-15,266.08),(31,266.08),(46,266.08),(49.2,266.51),
             (52.2,267.63),(55.1,269.54),(57.61,272.31),(62.21,279),(81.45,307.3),
             (90.43,318.21),(97.13,324.11)]]
    bent_link('Rising pan arm',curved,R,13.4,29.53,3.65,m['coat'])
    panel('Adjustment bar',(0,25.52,272.48),14.32,46.58,3.04,1.86,m['motor'],.74,T)
    scale_marks((0,28.73,273.44),T,15,2.16,90)
    lettering('RS5',(14.81,34.39,266.12),16.83,6.93,m['white'],R)
    lettering('AUTO LOCK',(14.803,70.41,290.87),21.26,2.39,m['printed'],R,55.8)
    disc('Lock slider',(14.98,80.94,306.67),3.19,2.14,m['motor'],R,.61,64)
    disc('Lock slider grip',(16.19,80.94,306.67),2.61,.69,m['track'],R,.3,48)
    for s in (-1,1):
        bolt((s*14.83,85.41,312.98),(s,0,0),2.66)
    end()
    # Roll motor is canted down towards the operator. The cross slide and
    # its swept elbow share this tilted coordinate frame.
    group('Canted roll axis',(0,106,328.14),Matrix.Rotation(radians(51.69),3,'X'))
    disc('Rear bearing',(0,0,-7.66),25.97,31.91,m['motor'],T,2.51,164)
    disc('Roll cover',(0,0,-23.51),22.86,5.13,m['coat'],D,2.09,132)
    disc('Roll cap',(0,0,-26.02),18.64,2.41,m['motor'],D,1.12,132)
    ring('Roll split',(0,0,8.71),25.71,22.96,1.26,m['black'],T,.27,108)
    disc('Roll rotor',(0,0,15.32),25.88,12.08,m['coat'],T,1.61,148)
    for a in (pi*.5,pi*7/6,pi*11/6):
        bolt((23.8*cos(a),23.8*sin(a),-22.52),D,2.29)
    panel('Balance carriage',(0,0,23.37),41.61,34.74,7.26,15.27,m['motor'],1.95,T)
    panel('Crossbar',(0,0,26.51),61.73,24.13,4.57,10.32,m['track'],1.32,T)
    turn_knob((36.18,0,25.71),R,8.78,11.65,lands=56)
    for v in (-1,1):
        bolt((25.21,7.07*v,32),T,2.53)
    scale_marks((-41.01,-7.44,33.74),T,20,1.56)
    scale_marks((-41.01,6.55,33.74),T,20,1.56,180,False)
    path=[(x,0,z) for x,z in [(22.7,25.31),(-32,25.31),(-68,25.31),(-76.28,25.54),
          (-82.01,27.1),(-87,30.4),(-96,40),(-102.5,48),(-104.45,56),
          (-105,65),(-105,70.33),(-105,113),(-105,142.58)]]
    bent_link('Roll arm',path,B,16.11,26.94,4.64,m['coat'])
    lettering('RS 5',(-113.08,0,93.43),48.71,15.05,m['grey'],L,90,True)
    panel('Sliding slot',(-49.8,0,17.16),52.44,5.9,2.91,.46,m['gap'],.21,D)
    panel('Track inset',(-48.5,0,33.37),60.87,18.56,3.04,.56,m['track'],.27,T)
    span_panel('Clamp lever',(-18.4,11.45,26.2),(-43.18,11.45,26.2),6.67,4.78,3.27,m['motor'],1.27,B)
    bolt((-18.38,13.85,26.2),B,3.14)
    for sign in (-1,1):
        bolt((sign*18.51,0,20.95),(sign,0,0),3.18)
    end()


def tilt_stage():
    group('Tilt motor',(-108.53,-8.21,419.3))
    disc('Tilt core',zero,28.75,30.81,m['motor'],R,2.32,164)
    disc('Tilt cover',(-14.71,0,0),27.63,6.01,m['coat'],L,1.81,142)
    disc('Dish',(-17.6,0,0),23.74,2.62,m['motor'],L,1.15,138)
    ring('Chamfer',(-18.68,0,0),18.13,16.77,.67,m['track'],L,.27,124)
    for a in (0,pi*2/3,pi*4/3):
        bolt((-17.64,24.03*sin(a),24.03*cos(a)),L,2.13)
    ring('Aperture seam',(14.67,0,0),28.08,21.17,2.35,m['gap'],R,.51,132)
    disc('Rotor flange',(18.37,0,0),25.78,5.23,m['motor'],R,.81,124)
    disc('Axle',(23.57,0,0),16.24,9.07,m['track'],R,.91,112)
    disc('Axis lock',(-5.2,-28.74,0),2.55,1.88,m['motor'],edge=.61)
    end()
    group('Tilt rail',(-81.26,-8.21,0))
    column=panel('Balance mast',(0,0,405.41),17.74,134.77,2.34,30.28,m['track'],1.51)
    panel('Tilt cover',(0,0,471),17.99,31.12,2.52,3.61,m['motor'],.83,T)
    for i,z in enumerate((438.1,452.22)):
        usb_c(column,(3.17,-15.14,z),F,90)
        ring('Port pictogram',(-2.71,-15.17,z+2.35),1.04,.74,.061,m['printed'],F,.021,28)
        span_panel('Slash',(-3.61,-15.16,z+.91),(-1.81,-15.16,z-.29),.24,
                   .043,.12,m['printed'],.01)
        panel('Plug mark',(-2.71,-15.164,z-2.11),1.28,1.42,.31,.063,m['printed'],.02)
        panel('Plug stem',(-2.71,-15.164,z-3.03),.51,1.61,.23,.063,m['printed'],.02)
    for poly in column.data.polygons:
        if poly.normal.y<-.99999:
            poly.use_smooth=False
    # The graduations run top-to-bottom and continue behind the sliding clamp.
    panel('Scale spine',(5.5,-15.15,380.31),.14,63.41,.07,.042,m['grey'],.013)
    for i in range(64):
        if 24<i<51:
            continue
        z=411.81-i
        w=2.22 if i%10==0 else 1.61 if i%5==0 else .84
        panel('Graduation',(5.5-w*.5,-15.153,z),w,.145,.068,.048,m['printed'],
              .012,steps=3,bevel=2)
        if not i%10:
            lettering(str(i//10),(1.63,-15.171,z),.59 if i==10 else 1.62,2.42,m['printed'])
    lock=panel('Slide lock',(0,0,374.18),23.47,36.36,3.47,26.12,m['motor'],1.36,T)
    recess(lock,panel('Tilt guide',(0,0,374.18),17.91,30.43,1.57,28.45,m['gap'],.19,T))
    for s in (-1,1):
        panel('Clamp liner',(s*8.92,0,374.18),24.51,23.11,1.46,.17,m['black'],.06,(s,0,0))
    for poly in lock.data.polygons:
        if abs(poly.normal.z)>.99999:
            poly.use_smooth=False
    panel('Clamp cheek',(0,-17.57,376.49),17.84,17.84,3.51,4.74,m['track'],1.09)
    span_panel('Lever',(0,-20.23,376.04),(-.39,-20.23,353.57),6.84,4.86,3.42,m['motor'],1.06)
    disc('Lever pivot',(0,-21.31,376.04),6.54,3.11,m['alloy'],edge=.56,count=72)
    bolt((0,-22.91,376.04),F,3.29)
    turn_knob((0,0,339.88),D,8.18,11.65,lands=48)
    panel('Port cover',(0,0,478.99),11.26,19.51,2.74,14.91,m['edge'],1.27,T)
    panel('Tracker post',(0,0,488.76),15.7,17.45,2.36,13.61,m['motor'],2.23,T)
    disc('Tracking barrel',(0,-1.37,500.48),9.73,20.19,m['coat'],edge=2.22,count=128)
    disc('Tracker glass',(0,-11.13,500.48),8.71,1.67,m['glass'],edge=.56,count=126)
    ring('Follow light',(0,-11.96,500.48),7.88,6.74,.18,m['led'],edge=.074,count=118)
    ring('Lens ring',(0,-12.15,500.48),5.04,3.82,.41,m['alloy'],edge=.137,count=88)
    optic('Intelligent tracking',(0,-12.23,500.48),3.95,.87,m['optic'],count=104,steps=15)
    end()


def lock_lever(at,angle,width):
    group('Cam latch',at,Matrix.Rotation(radians(angle),3,'Z'))
    disc('Latch axle',zero,2.26,5.1,m['screw'],T,.19,64)
    disc('Pivot head',(0,0,2.18),3.84,2.12,m['edge'],T,.43,80)
    span_panel('Latch arm',(0,0,2.23),(width,0,2.23),5.44,1.98,2.72,m['edge'],.35,T)
    panel('Turned end',(width,0,.67),5.44,5.47,1.06,5.02,m['edge'],.53,T)
    bolt((0,0,3.27),T,2.12)
    end()


def upper_shoe():
    # DJI assembly drawing, pp. 9–10. The 1/4-inch thumb screw is supplied
    # loose for camera installation. Leave its stepped hole open on the rig.
    group('Upper camera plate',(0,24.32,10.23))
    rows=[]
    for z,w,h,r in [(0,51.88,30.61,1.81),(.38,52.73,31.43,2.26),(1.04,52.93,31.61,2.37),
                    (4.54,52.93,26.17,1.94),(5.16,52.93,25.78,1.88),
                    (6.04,52.93,31.2,2.01),(6.29,52.93,32.12,2.16),
                    (10.39,52.93,32.12,2.16),(10.77,52.65,31.97,2.12),(10.98,52.08,31.49,1.94)]:
        rows.append([(x,y,z) for x,y in outline(w,h,r,12)])
    upper=sections('Arca upper plate',rows,m['motor'])
    recess(upper,disc('Screw through hole',(0,0,5.52),3.29,14.24,m['gap'],T,.08,88))
    recess(upper,disc('Screw head counterbore',(0,0,1.43),7.79,5.27,m['gap'],D,.56,84))
    for p in upper.data.polygons:
        if abs(p.normal.z)>.99999:
            p.use_smooth=False
    ring('Recessed screw seat',(0,0,10.92),3.62,3.287,.19,m['screw'],T,.068,80)
    for s in (-1,1):
        panel('Rubber seat',(s*16.91,0,11.01),17.42,29.31,1.37,.29,m['gap'],.11,T)
        panel('Anti-slip pad',(s*16.91,0,11.43),16.51,28.69,1.16,.87,m['rubber'],.22,T,steps=14)
    stop=panel('Camera backstop',(0,14.23,12.33),16.01,4.04,1.29,4.62,m['track'],.42,T)
    recess(stop,disc('Stop scallop',(0,14.23,36.9),23.61,9.71,m['gap'],F,.02,120))
    panel('Backstop pad',(0,12.19,12.06),15.14,2.09,.68,.46,m['black'],.15)
    end()


def lower_shoe():
    group('Lower camera plate',(19.06,-15.6,376.31))
    rows=[]
    for z,w,h,r in [(0,37.67,104.58,2.43),(.47,38.32,105.36,2.61),
                    (1.16,38.42,105.48,2.66),(1.68,38.26,105.48,2.58),
                    (5.86,32.77,105.48,2.56),(6.27,32.65,105.48,2.44),
                    (6.61,34.12,105.48,2.56),(9.5,34.12,105.48,2.56),
                    (9.93,33.88,105.23,2.51),(10.27,33.24,104.73,2.14)]:
        rows.append([(x,y,z) for x,y in outline(w,h,r,13)])
    bed=sections('Dovetail rail',rows,m['track'])
    # Three recessed sockets at the lens end, with the centre index and
    # paired M4 legend visible from the front of the empty stabilizer.
    for x in (-6.71,0,6.71):
        recess(bed,disc('End bore',(x,-50.64,3.89),1.99,6.61,m['gap'],F,.08,64))
        ring('M4 insert',(x,-49.96,3.89),1.974,1.59,5.41,m['screw'],F,.11,56)
        disc('M4 seat',(x,-47.58,3.89),1.67,.67,m['gap'],F,.1,48)
        for i in range(4):
            ring('M4 crest',(x,-52.15+i*.71,3.89),1.65,1.46,.31,m['alloy'],F,.079,36)
    for s in (-1,1):
        lettering('M4',(s*4.46,-52.762,7.16),3.11,1.37,m['printed'])
        panel('M4 leader',(s*1.22,-52.75,7.02),1.93,.24,.094,.04,m['printed'],.016)
    panel('Socket index',(0,-52.75,6.76),.29,.79,.12,.04,m['printed'],.015)
    for p in bed.data.polygons:
        if abs(p.normal.y)>.99999:
            p.use_smooth=False
    panel('Plate inlay rim',(0,-28.65,10.241),16.04,46.94,1.58,.18,m['gap'],.074,T)
    panel('Front inlay',(0,-28.65,10.317),15.53,46.61,1.39,.29,m['motor'],.128,T)
    logo((12.31,-45.4,10.299),5.61,m['white'],T,-90)
    mesh('Arrow',[(-1.12,-47.71,10.49),(0,-50.51,10.49),(1.12,-47.71,10.49)],
         [(0,1,2)],m['white'],False)
    for s in (-1,1):
        n=(s*.836,0,.549)
        for i in range(49):
            y=-48+i*2
            panel('Rail tick',(s*16.93,y,5.12),.159,1.13 if i%5 else 1.59,.069,
                  .093,m['printed'],.019,n,steps=3,bevel=2)
            if i%5==0:
                lettering(str(i//5),(s*18.39,y,2.87),.54 if i==5 else 1.18,1.52,m['grey'],n)
    # The undercuts retain the flared base of the upper plate.
    for s in (-1,1):
        rows=[]
        for z,inset in [(10.22,16.09),(11.34,16.03),(14.89,13.34),(15.27,13.32),(15.65,14.02)]:
            far=22.91 if s>0 else 20.46
            rows.append([(x,24.32+s*(far+inset)/2+y,z) for x,y in
                         outline(33.32,far-inset,1.08,9)])
        sections('Arca jaw',rows,m['motor'])
    panel('Cam saddle',(0,49.18,12.29),32.16,6.23,1.54,4.18,m['motor'],.63,T)
    lock_lever((-7.48,48.97,14.29),8,20.11)
    disc('Safety pin',(17.55,46.72,12.61),1.81,4.11,m['edge'],R,.29,56)
    upper_shoe()
    end()


def plate():
    group('Camera bed')
    # The tilt platform has a rising shoulder at the mast and a thin
    # forward lip. The fore/aft dovetail drops into the opposite end.
    rows=[]
    for x,h in [(-69.55,19.28),(-68.91,19.4),(-66.11,19.41),(-61,19.13),
                (-58,18.84),(-14.21,14.51),(-10.71,14.39),(61.42,14.39),(62.04,13.54)]:
        rows.append([(x,y-7.73,361.97+h/2+z) for y,z in outline(30.71,h,2.11,12)])
    sections('Transverse slide',rows,m['track'])
    turn_knob((64.79,-7.72,368.01),R,5.98,8.89,lands=51)
    panel('Safety button housing',(-5.81,-23.11,369.37),9.84,5.92,2.91,1.1,m['gap'],.53)
    panel('Push release',(-5.81,-23.64,369.37),8.92,4.99,2.41,1.02,m['motor'],.39)
    panel('Camera symbol',(-46.79,-23.115,367.58),5.33,3.25,.38,.14,m['printed'],.05)
    disc('Lens symbol',(-46.79,-23.21,367.58),1.14,.082,m['black'],edge=.03,count=32)
    lettering('>',(-52.93,-23.11,367.57),2.47,3.81,m['white'])
    panel('Rail base',(19.06,-7.73,360.98),45.77,38.19,4.26,3.43,m['motor'],.68,T)
    for s in (-1,1):
        panel('Lock jaw',(19.06+s*22.24,-7.73,376.67),6.85,27.01,1.39,9.43,m['motor'],.73,T)
        panel('Dovetail catch',(19.06+s*19.46,-7.73,381.34),3.91,26.31,1.14,2.03,m['motor'],.55,T)
        bolt((19.06+s*22.41,-18.21,381.36),T,1.83)
    lock_lever((48.44,-8.71,375.29),-63,15.39)
    panel('Lever plinth',(49.16,-7.53,374.23),13.62,28.93,2.14,5.21,m['motor'],.61,T)
    turn_knob((49.93,7.77,367.41),B,6.26,8.1,lands=42)
    turn_knob((19.06,-8.14,355.33),D,7.81,8.66,lands=52)
    for s in (-1,1):
        bolt((19.06+s*17.21,-19.27,359.21),D,2.41)
    lower_shoe()
    end()


def model(variant):
    cinema_finish()
    m['led']=paint('RS green tally','84f051',.27,glow=.61)
    m['optic']=paint('RS tracker objective','ffffff',.104,.21,display='optic',coat=.38)
    stand()
    handle()
    controls()
    roll_stage()
    tilt_stage()
    plate()
    briefcase()


def briefcase():
    group('Electronic briefcase handle')
    panel('NATO jaw',(36.91,-10.32,226.82),29.84,34.76,4.89,16.43,m['motor'],1.66,R)
    panel('Clamp lip',(43.28,-10.32,226.82),27.42,30.39,3.01,4.81,m['track'],1.21,R)
    for s in (-1,1):
        for k in (-1,1):
            bolt((45.73,-10.32+s*10.36,226.82+k*11.46),R,1.72)
    disc('Lock post',(49.43,-10.32,226.82),5.27,9.43,m['motor'],R,.62,64)
    turn_knob((56.33,-10.32,226.82),R,8.03,10.92,lands=48)
    bolt((37.21,-14.43,209.49),D,3.01)
    arm=panel('Slotted side arm',(36.27,49.04,226.82),127.94,30.14,4.52,12.35,m['coat'],1.54,R)
    recess(arm,panel('Lightening cutout',(36.16,47.89,231.17),76.18,15.02,5.11,19.28,m['gap'],1.31,R))
    recess(arm,disc('Cable guide',(36.24,93.77,230.76),2.54,20,m['gap'],R,0,56))
    for p in arm.data.polygons:
        if abs(p.normal.x)>.99999:
            p.use_smooth=False
    for dz in (-7.4,7.4):
        bolt((42.49,93.71,230.96+dz),R,1.45)
    bent_link('Offset return',[(x,y,226.82) for x,y in [(36.27,101.42),(36.27,108.33),
             (35.45,112.84),(32.36,116.32),(20.01,120.54),(8.23,123.81),(2.42,128.47),
             (0,134.18),(0,149.53)]],T,12.37,30.11,3.16,m['coat'])
    disc('Pivot brake',(0,150,226.82),15.26,27.35,m['motor'],R,1.64,128)
    disc('Pivot face',(13.41,150,226.82),13.16,1.42,m['track'],R,.62,104)
    disc('Pivot axle',(-16.48,150,226.82),7.14,8.56,m['edge'],L,.66,76)
    turn_knob((-23,150,226.82),L,8.17,9.52,lands=48)
    bolt((-27.78,150,226.82),L,3.08)
    group('Auxiliary grip',(0,150,226.82),Matrix.Rotation(radians(-29),3,'X'))
    rows=[]
    for z,w,d,r in [(2.71,25.11,29.88,11),(15,25.37,31.75,11),(22.11,26.24,32.91,11),
                   (27.03,31.23,41.49,13.08),(32.21,33,42.34,14.8),(98.26,33.53,42.18,14.88),
                   (110.8,33.99,42.39,14.81),(117.42,37.21,45.08,14.12),(125.3,38.6,48.72,15.21),
                   (136.44,38.1,49.11,15.86),(140.33,34.26,46.82,13.61)]:
        rows.append([(x,y,z) for x,y in outline(w,d,r,12)])
    sections('Grip chassis',rows,m['motor'])
    panel('Auxiliary rubber',(0,0,71.94),34.31,42.96,15.32,85.91,m['grip'],1.59,T)
    for s in (-1,1):
        panel('Grip seam',(s*17.06,0,72),5.82,86.01,2.84,1,m['motor'],.39,(s,0,0))
    panel('Control cap',(0,0,137.41),37.16,45.23,13.17,11.76,m['motor'],2.71,T)
    disc('Secondary stick',(7,6,143.82),8.88,3.76,m['black'],T,.78,94)
    turn_knob((7,6,147.67),T,5.1,4.03,lands=32)
    for y,mark in [(-3,'M'),(11,'')]:
        disc('Key',(-8.08,y,143.45),5.37,3.26,m['track'],T,.68,64)
        if mark:
            lettering(mark,(-8.08,y,145.11),4.15,3.96,m['white'],T,180)
        else:
            disc('Tally',(-8.08,y,145.11),1.81,.21,m['red'],T,.09,48)
    lettering('RONIN',(0,-12.8,143.32),16.07,3.11,m['black'],T,180)
    ring('Handle thread',(0,-24.62,128.04),3.63,2.37,1.04,m['steel'],F,.17,76)
    disc('Thread seat',(0,-24.65,128.04),2.57,.14,m['gap'],F,.06,56)
    for s in (-1,1):
        bolt((s*19.11,4.11,128.03),(s,0,0),2.31)
    end()
    end()
