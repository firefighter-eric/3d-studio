"""DJI Mavic 4 Pro, Infinity Gimbal and two stationary display poses.
y, half beam, keel, shoulder, crown, top and bottom section fullness.
"""

hull=[
    (-80.3,18.3,75.43,87.1,94.3,.83,.88),
    (-78.1,28.4,60.2,80.1,104.3,.96,.88),
    (-75.6,33.83,49.77,73.84,108.84,.81,.9),
    (-70.83,38.92,39.22,69.93,110.61,.78,.95),
    (-65.1,42.17,33.11,67.11,111.57,.74,.91),
    (-59.6,44.71,30.52,67.42,112.73,.69,.88),
    (-52.82,45.64,29.62,65.47,114.21,.66,.77),
    (-45.81,45.51,30.12,64.42,115.26,.61,.75),
    (-35.87,42.7,31.82,65.77,116.19,.57,.65),
    (-24.19,38.24,33.24,67.69,116.68,.51,.57),
    (-7,34.81,34.5,68.74,117.2,.49,.54),
    (34.26,33.46,34.62,70.82,116.33,.48,.51),
    (55.36,33.17,34.43,71.34,115.31,.48,.54),
    (66.92,34.42,34.21,73.67,114.48,.56,.66),
    (77.41,40.14,33.71,79.9,113.76,.73,.87),
    (87.44,42.83,34.22,80.71,112.85,.81,.94),
    (95.11,41.74,35.81,80.91,111.92,.89,.95),
    (101.41,38.79,39.32,80.7,110.47,.87,.98),
    (109.87,35.03,42.85,78.22,106.83,.61,.63),
    (116.32,30.94,45.24,74.35,99.23,.53,.58),
    (120.11,28.91,46.11,72.83,91.74,.55,.48),
    (124.51,25.91,47.11,71.41,85.69,.51,.49),
    (126.51,23.44,48.76,69.25,84.82,.45,.44),
    (127.21,21.01,50.77,68.14,83.48,.42,.43)]


def body():
    group('Main airframe')
    shell=skin('Upper case',hull,m['shell'],5,152)
    shell.data.materials.append(m['lower'])
    for p in shell.data.polygons:
        # Longitudinal split follows the shoulder through the rear hinge.
        if p.normal.z<-.002:
            p.material_index=1
    recess(shell,disc('Gimbal well',(0,-91.85,65.53),39.82,74.48,m['gap'],F,.93,178))
    recess(shell,panel('Belly clearance',(0,-82.38,37.12),70.2,49.22,19.46,47.38,m['black'],2.17))
    disc('Well lining',(0,-55.32,65.53),39.44,2.38,m['gap'],F,.92,160)
    ring('Bay rim',(0,-56.09,65.53),39.68,35.74,4.33,m['rotor'],F,.74,146)
    for s in (-1,1):
        seam('Panel joint',[(s*c[0],y,c[2]) for y in knots(hull,5) if -73<y<121 for c in [profile(hull,y)]],.17,'lower')
        outline_xy=[(-75.04,0),(-74.46,11),(-72.33,17.64),(-68.94,20.21),(-59.13,25.19),
                    (-54.11,28.92),(-51.73,34.59)]
        path=[]
        for a,b in zip(outline_xy,outline_xy[1:]):
            for k in range(10):
                u=k/10
                y,x=[v+(w-v)*u for v,w in zip(a,b)]
                path.append((x*s,y,deck(hull,x,y)))
        seam('Nose seam',path,.2,'lower')
        x,y=s*25.8,-42.08
        z=deck(hull,x,y)
        axis=(s*.166,-.224,.96)
        sensor((x,y,z+1.36),axis,7.87,7.31,'shell')
        # Paired vertical windows at the corners of the forehead.
        point,norm=survey(hull,s*30.08,-68.69)
        group('Front window',point,frame((s*.46,-.65,.59)))
        panel('Visor rim',zero,5.19,11.7,2.58,4.76,m['lower'],1.39,T)
        panel('Dark aperture',(0,0,2.23),3.93,9.15,1.94,1.71,m['glass'],.77,T)
        end()
        point,norm=survey(hull,s*27.86,-45.24,True)
        sensor(point+norm*1.42,norm,7.48,6.57)
        for xx,yy in ((23,-3.81),(21.12,61.15),(32.12,-58.7)):
            p,n=survey(hull,s*xx,yy,True)
            fastener(p,n,1.61)
    p,n=survey(hull,0,29.84)
    sensor(p+n*.36,n,7.52,2.46,'shell')
    for s in (-1,1):
        panel('Lens guard',(0,29.87+s*6.94,p.z+1.3),7.84,3.47,1.71,3.86,m['shell'],1.27,T)
    p,n=survey(hull,0,76.18)
    group('Rear emblem',p+n*.047,Matrix.Rotation(radians(-4.51),3,'X'))
    logo(zero,14.41,m['printed'],T,180)
    end()
    for s in (-1,1):
        p,n=survey(hull,s*31.98,48.51)
        group('Battery latch',p,frame(n,-90))
        panel('Latch groove',zero,21.23,8.57,3.41,.67,m['lower'],.27,T)
        panel('Button',(0,0,.33),19.88,7.53,2.97,.88,m['wing'],.37,T)
        for j in range(-2,3):
            panel('Grip line',(j*2.27,0,.84),.84,5.21,.41,.34,m['shell'],.13,T,steps=3)
        end()
    group('Battery status',(0,126.67,67.48))
    panel('Seal',zero,44.11,34.31,7.16,1.43,m['lower'],.63,B)
    panel('End panel',(0,.59,0),43.19,33.25,6.82,1.63,m['wing'],.74,B)
    panel('Key recess',(10.21,1.44,0),14.29,8.36,4.16,.54,m['gap'],.21,B)
    panel('Power test',(10.21,1.69,0),13.24,7.54,3.75,.88,m['lower'],.41,B)
    for j in range(4):
        x=-2.05-j*4.58
        disc('Charge recess',(x,1.42,0),1.22,.48,m['gap'],B,.22,38)
        disc('Charge dot',(x,1.68,0),.83,.38,m['indicator'],B,.16,36)
    end()
    group('Card bay',(0,119.04,93.54),Matrix.Rotation(radians(23.2),3,'X'))
    recess(shell,panel('Concealed I/O recess',zero,41.02,12.76,3.06,15.61,m['gap'],.67,B))
    ports=panel('Bay panel',(0,-1.37,0),40.81,12.44,2.92,13.58,m['lower'],1.42,B)
    usb_c(ports,(-8.67,5.42,0),B)
    card_slot(ports,(7.66,5.42,0),B)
    for f in ports.data.polygons:
        if f.normal.y>.91:
            f.use_smooth=False
    end()
    for s in (-1,1):
        panel('Ejector',(s*30.51,114.26,66.07),16.61,11.08,4.31,4.18,m['lower'],1.71,(s,.45,0))
        for j in range(-2,3):
            panel('Latch score',(s*(32.46-j*.88),115.21+j*1.95,66.07),.71,7.63,.35,.64,
                  m['wing'],.29,(s,.45,0),steps=3)
        pts=[]
        for i in range(39):
            y=12.76+2.26*i
            w,z0,z1,z2,top,low=profile(hull,y)
            pts.append((s*w,y,z1))
        seam('Battery break',pts,.229,'gimbal')
    seam('Battery collar',[air_point(profile(hull,101.8),101.8,k*tau/156) for k in range(156)],.192,'lower',True)
    group('Rear intake',(0,108.47,105.91),Matrix.Rotation(radians(-28),3,'X'))
    panel('Intake lip',zero,45.1,12.84,6.24,5.27,m['lower'],1.64,T)
    panel('Dark channel',(0,0,2.48),41.71,9.88,4.81,.93,m['gap'],.45,T)
    for k in range(-4,5):
        panel('Vane',(4.16*k,0,2.94),.92,9.38,.44,1.12,m['rotor'],.4,T,steps=4)
    end()
    end()


def belly():
    group('Centre spine')
    panel('Underbody moulding',(0,36.76,36.88),38.41,123.26,12.14,9.94,m['lower'],3.18,D)
    panel('Fin cavity',(0,37.57,32.02),31.86,113.11,8.38,3.08,m['gap'],1.26,D)
    for i in range(-6,7):
        x=i*2.29
        for ya,yb in ([(-14,87)] if abs(i)>3 else [(-14,10),(41,88)]):
            panel('Undertray rib',(x,(ya+yb)/2,30.31),1.23,yb-ya,.57,5.62,m['rotor'],.5,D,steps=4)
    for s in (-1,1):
        panel('Landing skid',(s*19.41,82.59,31.32),6.15,24.77,2.98,8.05,m['lower'],1.63,D)
        panel('Rubber sole',(s*19.41,82.68,27.1),5.27,21.45,2.37,1.48,m['rubber'],.67,D)
    panel('Optical bracket',(0,25.21,31.08),17.53,31.09,7.51,5.98,m['lower'],1.58,D)
    sensor((0,32.04,28.71),D,6.32,2.87,'lower')
    ring('Auxiliary rim',(0,17.81,28.26),6.13,4.28,1.46,m['rim'],D,.34,84)
    disc('Reflector',(0,17.81,28.22),4.57,1.21,m['steel'],D,.43,64)
    disc('Auxiliary LED',(0,17.81,27.53),2.06,.74,m['gold'],D,.32,40)
    panel('Certification inset',(0,54.18,27.56),19.14,21.78,1.81,.92,m['rotor'],.38,D)
    for j,title in enumerate(('DJI MAVIC 4 PRO','MAVIC','DJI')):
        lettering(title,(0,47.28+4.71*j,27.07),14.12 if j==0 else 7.21,1.41,m['grey'],D)
    group('Front skin',(0,-31.43,33.67))
    panel('Rangefinder bezel',zero,31.51,15.63,5.11,4.77,m['lower'],1.91,D)
    panel('Ranging glass',(0,0,-2.33),26.45,10.77,4.65,.97,m['glass'],.41,D)
    for s in (-1,1):
        disc('Sensor',(8.09*s,0,-2.79),2.99,.26,m['rim'],D,.096,52)
        fastener((16.52*s,2.74,-.81),D,1.55)
    panel('IR source',(0,0,-2.8),7.27,4.81,1.02,.35,m['iris'],.16,D)
    end()
    end()


def camera():
    group('Infinity gimbal',(0,-94.93,65.53))
    ball_profile=[
        (-32.49,15.97,-19.24,-6.33,20.64,.47,.41),
        (-31.36,19.44,-23.76,-6.16,24.14,.47,.45),
        (-29,21.53,-27.46,-5.12,27.77,.59,.62),
        (-25.51,23.65,-30.33,-4.03,30.75,.67,.74),
        (-20.32,25.76,-32.62,-2,32.81,.71,.84),
        (-13.19,27.14,-34.46,-1,34.25,.76,.87),
        (1.31,27.63,-34.86,0,34.88,.78,.87),
        (12.22,26.93,-33.61,0,33.61,.78,.9),
        (21.75,24.81,-30.71,0,30.71,.82,.89),
        (29.11,20.03,-23.92,0,23.92,.88,.92),
        (33.73,12.91,-16,0,16,.94,.94),(36.52,4.66,-6.57,0,6.57,1,1)]
    skin('Ball housing',ball_profile,m['gimbal'],6,160)
    seam('Shell seam',[air_point(profile(ball_profile,-19.64),-19.64,k*tau/164) for k in range(164)],.21,'black',True)
    panel('Camera surround',(0,-32.11,0),37.78,46.91,10.91,1.63,m['gimbal2'],.67)
    lettering('H A S S E L B L A D',(0,-32.963,20.71),21.27,2.06,m['white'],bold=True)
    for i,(x,z,w,h,r,a) in enumerate([(0,9.22,24.72,19.59,6.8,7.09),
                                     (-9.44,-11.54,17.82,17.42,4.72,5.14),
                                     (9.22,-11.45,18.33,18.24,8.82,6.22)]):
        group(('Wide module','Medium tele','Telephoto')[i],(x,-32.97,z))
        bezel('Window lip',(0,-.33,0),w,h,r,.97,1.14 if not i else .96,'black')
        panel('Lens pocket',(0,2.16,0),w,h,r,4.37,m['gap'],.46)
        panel('Lens seat',(0,1.03,0),w-1.64,h-1.51,r-.59,2.12,m['rim'],.43)
        panel('Window',(0,.21,0),w-2.13,h-2.17,r-.99,.53,m['glass'],.21)
        ring('Retainer',(0,-.117,0),a*1.123,a*.917,.38,m['black'],F,.13,112)
        ring('Revealed edge',(0,-.114,0),a*.917,a*.831,.31,m['rim'],F,.089,104)
        optic('Hasselblad objective',(0,-.19,0),a*.868,.49 if not i else .35,
              m['hasselblad'] if not i else m['sight'],count=128,steps=23)
        end()
    disc('Azimuth shaft',(0,36.21,0),22.69,11.81,m['rotor'],B,1.23,120)
    ring('Roll track',(0,31.83,0),35.82,29.96,9.37,m['black'],B,1.27,160)
    for s in (-1,1):
        n=(s,0,0)
        group('Cradle trunnion')
        disc('Bearing',(s*28.07,.77,0),17.62,4.13,m['black'],n,.89,114)
        disc('Pitch motor',(s*30.64,.77,0),15.68,6.91,m['rotor'],n,1.37,110)
        rows=[]
        for y,w,z0,z1 in [(-16.38,1.72,-9.68,6.25),(-15.2,4.11,-13.17,8.18),
            (-12.5,6.91,-16.22,9.47),(-6,7.79,-17.59,10.17),(5,7.97,-17.87,10.54),
            (14,8.17,-15.25,9.52),(22,8.23,-12,8.71),(29,7.63,-8.5,8.24),(34,4.44,-6,6)]:
            cx=32.14-4.34*max(0,(y-17)/17)
            rows.append([(s*cx-x,y,(z0+z1)*.5+z) for x,z in outline(w,z1-z0,min(w*.46,2.77),12)])
        sections('Gimbal cheeks',rows,m['gimbal'])
        panel('Fork',(s*32.64,-6.88,11.72),6.51,20.01,2.41,5.47,m['rotor'],1.26,T)
        fastener((s*35.97,-.84,-3.52),n,1.31)
        end()
    end()


def landing_leg(c,s,folded):
    group('Fore leg',c,Matrix.Rotation(pi if folded else 0,3,'X'))
    rows=[]
    for z,w,h,off,y in [(-69.12,4.72,7.04,9.16,-4.92),(-68.36,5.49,7.71,9.13,-4.86),
                    (-64.6,6.21,8.57,8.55,-4.71),(-43.28,7.86,11.03,5.43,-3.31),
                    (-32.37,9.79,13.75,3.73,-2.23),(-24.11,14.91,17.7,2.39,-1.88),
                    (-17.12,22.19,24.28,.71,-.53),(-13.43,27.06,28.01,.14,-.16),
                    (-9.67,30.04,29.83,0,0)]:
        rows.append([(x-s*off,y+v,z*(58 if folded else 56.93)/71) for x,v in outline(w,h,w*.45,10)])
    # The strut rotates with the front arm.
    sections('Strut',rows,m['wing'])
    panel('Foot',(s*-9.14,-4.93,-56.96 if folded else -55.89),5.09,7.29,2.48,2.08,m['rubber'],1.04,D)
    panel('Pod light',(s*10.91,-5.61,-8.7),13.31,6.15,3.02,3.47,m['rim'],1.21,(s*.88,-.48,0))
    panel('Clear lens',(s*12.13,-6.61,-8.7),11.78,4.22,1.94,1.73,m['indicator'],.78,(s*.88,-.48,0))
    fastener((s*14.15,4.73,-9.4),(s*.95,.31,0),1.26)
    end()


def wings(folded,drop):
    for s in (-1,1):
        for front in (True,False):
            group('Front arm' if front else 'Rear arm')
            root=Vector((s*36.14,-46.93,65.12-drop) if front else (s*32.87,79.04,86.15-drop))
            if folded:
                at=Vector((s*46.95,111.49,53.24) if front else (s*46.95,-78.68,105.33))
            else:
                at=Vector((s*179.87,-102.46,56.93) if front else (s*156.01,184.53,111.26))
            endz=8.81 if folded and front else -8.81
            stop=at+Vector((0,0,endz))
            disc('Shoulder recess',root,12.21,18.86,m['lower'],T,1.73,96)
            disc('Bearing boss',root+Vector((0,0,.74)),12.45,17.94,m['wing'],T,2.26,112)
            for dz in (-7.22,6.91):
                ring('Split',root+Vector((0,0,dz)),12.51,11.67,.41,m['lower'],T,.11,74)
            fastener(root-Vector((0,0,9.46)),D,2.12)
            stations=[(0,23,19.1,.82,0,0),(.054,20.84,17.33,.88,0,.21),(.143,18.45,14.74,.87,s*.43,.13),
               (.38,16.77,13.61,.87,s*.24,-.07),(.69,15.47,12.6,.85,s*.09,-.21),
               (.856,15.04,12.29,.83,0,-.43),(.912,16.31,13.73,.81,0,-.29),
               (.959,20.96,13.81,.89,0,-.1),(1,22.11,13.48,.91,0,0)]
            tapered_arm(root,stop,stations)
            u=(stop-root).normalized()
            across=Vector(T).cross(u).normalized()
            up=u.cross(across)
            for pos in (.141,.851):
                w,h,p,a,b=profile(stations,pos)
                origin=root+(stop-root)*pos+across*a+up*b
                seam('Arm joint',[origin+across*w*.501*signpow(cos(k*tau/72),p)+
                                  up*h*.501*signpow(sin(k*tau/72),p) for k in range(72)],.149,'lower',True)
            if front and s==1:
                group('Arm type',root+(stop-root)*.51,Matrix((u,across,up)).transposed())
                lettering('MAVIC 4 PRO',(0,-8.06,-.26),49.88,5.23,m['grey'])
                end()
            if front:
                landing_leg(at,s,folded)
            if folded:
                # Propeller roots remain on opposite sides of the hinge.
                theta=0 if s>0 else 180
                packed=(90+18.1*s,90-3.12*s) if front else (90+18.52*s,90+12.42*s)
                lifts=(2.05,-1.49) if front else (1.73,-2.22)
            else:
                theta=(57.1 if front else -32.6) if s>0 else (122.9 if front else 212.6)
                packed=None
                lifts=(15.6,-22.0) if front else (-44.0,32.0)
            rotor(at,14.78,s,front,theta,133.5,31.67,folded,folded and front,
                  .036,packed,0,lifts)
            end()


def model(variant):
    airframe_finish('999a9f','797b81','888a90','363639')
    m['gimbal']=paint('Infinity grey','46474a',.443,.201,.13)
    m['printed']=paint('Mavic silver','d8d8d9',.41,.36)
    m['hasselblad']=paint('Hasselblad glass','ffffff',.106,.18,display='pocket-optic',coat=.31,glow=.079)
    folded=variant=='folded'
    drop=0 if folded else 16.49
    group('Airframe',(0,0,-drop))
    body()
    belly()
    camera()
    end()
    wings(folded,drop)
