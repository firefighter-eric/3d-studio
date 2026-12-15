"""DJI Lito X1. Exterior reconstruction for the two static catalogue poses.

The top and underside of this airframe differ substantially from the Mini.
The cut-away bow carries two shallow, swept windows and an open camera bay.
"""

hull=[
    (-68.45,3.97,47.8,49.67,52.36,.65,.71),
    (-67.91,14.12,46.43,50.06,53.16,.53,.45),
    (-66.7,19.31,45.21,50.42,54.13,.54,.47),
    (-63.4,23.98,43.35,50.84,55.55,.52,.53),
    (-58.7,25.65,42.71,51.16,56.93,.55,.53),
    (-52.3,26.42,40.07,50.92,57.98,.52,.63),
    (-42.41,27.13,31.74,49.61,58.94,.55,.57),
    (-35.31,27.65,20.32,47.46,59.49,.5,.51),
    (-30.32,28.61,15.42,45.82,59.91,.53,.57),
    (-23.71,29.13,12.88,44.33,60.15,.54,.63),
    (-15.63,28.84,11.93,43.71,60.21,.55,.64),
    (-1.21,27.43,11.04,42.46,60.09,.57,.62),
    (13.23,25.91,11.31,41.18,59.55,.5,.53),
    (27.13,24.81,11.62,40.26,58.56,.55,.53),
    (35.83,25.24,11.99,40.13,57.78,.56,.54),
    (45.52,29.32,12.66,40.32,56.76,.6,.52),
    (53.64,31.78,13.87,40.11,55.72,.67,.53),
    (59.48,29.12,14.76,39.74,54.74,.63,.48),
    (64.72,26.93,15.17,39.35,53.79,.59,.51),
    (69.49,23.24,15.88,38.61,52.54,.46,.43),
    (71.5,19.86,16.73,38.46,51.12,.48,.45),
    (72.6,16.46,18.31,38.11,48.24,.43,.47)]


def swept_window(body,side):
    # A rounded trapezoid, pinched on the inboard edge. Each layer has
    # its own wall thickness and a slight crown across the width.
    at=(side*18.34,-65.31,50.24)
    group('Forward window',at,frame((side*.469,-.874,.087),side*10.7))
    def layer(name,w,h,slices,finish):
        rows=[]
        for f,d in slices:
            row=[]
            for j in range(104):
                a=j*tau/104
                x,y=signpow(cos(a),.693),signpow(sin(a),.693)
                row.append((w*x*f,h*y*(1+.16*side*x)*f,d+.84*(1-f*f)))
            rows.append(row)
        return sections(name,rows,m[finish])
    recess(body,layer('Socket',7.31,5.88,[(1,-5),(1,5)],'black'))
    layer('Flared rebate',8.11,6.54,[(.83,-7.11),(.99,-5.19),(1,-4.13),
        (.993,-2.49),(.946,-1.13),(.885,-.31),(.822,.07),(.74,.16),(.671,.09)],'shell')
    layer('Glazing gasket',6.28,4.87,[(.93,-.59),(1,-.21),(.99,.18),(.93,.27)],'join')
    layer('Lidar glass',5.98,4.21,[(.97,-.16),(1,.09),(.98,.29),(.94,.33),(.85,.37),
        (.74,.39),(.57,.39),(.36,.41),(.17,.41),(.04,.41)],'visor')
    end()


def lito_dorsal(body):
    group('Upper air inlets')
    for side in (-1,1):
        # Follow the rounded shoulders with three progressively longer
        # apertures. Sink the back wall behind the sloping louvre faces.
        for i in range(3):
            x,y=side*(17.13+i*1.48),43.44+i*6.74
            p,n=survey(hull,x,y)
            across=Vector((1,-.614*side,0))
            across=(across-n*across.dot(n)).normalized()
            group('Crown slot',p,Matrix((across,n.cross(across),n)).transposed())
            w=9.29+2.1*i
            recess(body,panel('Cut',(0,0,-1.39),w,3.89,1.91,6.83,m['gap'],.82,T,steps=8))
            panel('Deep slot',(0,0,-3.47),w,3.87,1.91,1.24,m['gap'],.55,T)
            panel('Vane',(0,1.46,-1.05),w-1.19,1.16,.57,1.87,m['lower'],.47,T)
            end()
        curve=[(12.76,38.36),(14.41,37.59),(16.72,38.18),(20.74,40.74),
               (25.43,44.58),(27.88,48.91),(28.5,51.21),(28.09,53.96),
               (26.73,55.94),(16.77,62.68),(13.82,63.37),(12.12,62.21),
               (11.25,59.44),(11.21,43.61),(11.59,40.37)]
        seam('Vent border',[survey(hull,side*x,y)[0] for x,y in curve],.171,'join',True)
    end()
    pos,n=survey(hull,0,-23.42)
    sensor(pos,n,5.44,1.9,'shell',divisions=111)
    pos,n=survey(hull,0,49.36)
    x=Vector(R)
    group('Power controls',pos,Matrix((x,n.cross(x),n)).transposed())
    logo((0,-7.33,.34),10.14,m['print'],T,180)
    for k in range(4):
        u=(k-1.5)*3.18
        disc('LED seat',(u,2.51,.084),.954,.58,m['gap'],T,.186,48)
        disc('Light pipe',(u,2.51,.342),.673,.29,m['indicator'],T,.115,48)
    panel('Button seat',(0,9.14,-.41),12.38,7.91,2.36,1.65,m['join'],.62,T)
    panel('Power switch',(0,9.14,.243),11.88,7.36,2.16,1.19,m['shell'],.45,T)
    end()
    group('Connector shelf',(0,71.99,42.37))
    recess(body,panel('Recess',zero,30.81,8.91,3.26,12.65,m['gap'],.82,B))
    tray=panel('Dust shield',(0,-4.25,0),30.43,8.73,3.19,8.74,m['lower'],.77,B)
    usb_c(tray,(8.14,.12,0),B)
    card_slot(tray,(-5.66,.12,0),B)
    for poly in tray.data.polygons:
        if poly.normal.y>.99999:
            poly.use_smooth=False
    end()


def lito_belly(body):
    group('Belly cover')
    # Twin scallops leave a narrow central web under the camera.
    panel('Camera stop',(0,-34.38,16.3),48.58,10.32,4.12,12.7,m['lower'],3.51)
    panel('Trapezoid',(0,-40.72,15.62),8.42,3.63,.78,.7,m['join'],.28)
    panel('Nose bumper',(0,-40.96,15.62),7.87,3.21,.57,.86,m['wing'],.34)
    p,n=survey(hull,0,-19.17,True)
    sensor(p,n,5.7,2.31,'lower',divisions=113)
    p,n=survey(hull,7.72,-22.36,True)
    panel('Infrared rebate',p,7.52,3.26,1.47,1.33,m['lower'],.52,n)
    panel('Infrared window',p+n*.44,6.98,2.84,1.36,.77,m['glass'],.29,n)
    for side in (-1,1):
        group('Wing socket', (side*26.56,-33.76,31.21))
        curve=[( -18.39, 6.54,12.32,1.26),(-17.72,8.33,15.27,2.17),
            (-14.72,10.74,17.32,2.64),(-8.22,12.33,19.42,3.21),
            (-3.11,12.91,19.84,3.27),(1.34,12.81,19.96,3.19),
            (8.22,11.04,18.76,1.99),(13.17,10.53,16.85,.28),
            (16.76,8.61,15.11,-.91),(18.24,5.12,12.21,-1.42)]
        rows=[]
        for z in knots(curve,5):
            w,h,off=profile(curve,z)
            rows.append([(x+side*off,y,z) for x,y in outline(w,h,w*.37,13)])
        sections('Socket shell',rows,m['wing'])
        fastener((side*3.27,-9.73,-4.61),F,1.51,'alloy')
        fastener((side*2.32,.17,-18.28),D,1.33)
        seam('Bearing separation',[(x+side*3.15,y,-10.83) for x,y in outline(11.94,19.05,4.77)],.142,'join',True)
        end()
        p,n=survey(hull,side*22.1,-54.3,True)
        disc('Screw well',p,1.84,1.95,m['lower'],n,.41,44)
        fastener(p+n*.97,n,1.12)
        # Thin power pack with side latches and a small rib at each end.
        p,n=survey(hull,side*24.28,58.36,True)
        group('Cell latch',p,frame((side*.7,.23,-.682)))
        panel('Press release',zero,15.28,11.72,3.47,4.41,m['lower'],1.97,T)
        panel('Surround',(0,0,1.93),12.85,6.91,2.64,1.31,m['join'],.49,T)
        panel('Lever',(0,0,2.53),11.97,6.47,2.43,1.04,m['wing'],.41,T)
        for k in (-1,1):
            fastener((k*3.19,.05,3.06),T,1.48)
        end()
        p,n=survey(hull,side*18.61,64.88,True)
        panel('Rear pad',p,4.49,11.79,1.88,4.53,m['lower'],1.72,n)
        panel('Elastomer',p+n*2.11,3.94,10.87,1.77,1.12,m['rubber'],.41,n)
    panel('Battery casing',(0,29.61,12.66),44.13,69.33,9.72,7.82,m['lower'],3.31,D)
    panel('Cell joint',(0,29.61,9.33),43.26,68.59,9.31,1.53,m['join'],.55,D)
    panel('Cell lid',(0,29.61,9.14),42.68,68.04,9.08,2.97,m['wing'],1.27,D)
    panel('Finger well',(0,-1.37,7.96),18.51,11.19,4.94,1.39,m['lower'],.59,D)
    end()


def lito_hull():
    body=skin('Pearl crown',hull,m['shell'],6,164)
    body.data.materials.append(m['lower'])
    for poly in body.data.polygons:
        if poly.normal.z<-.0001:
            poly.material_index=1
    recess(body,panel('Gimbal opening',(0,-58.82,17.81),42.78,50.33,8.95,46.89,m['black'],2.81))
    for side in (-1,1):
        swept_window(body,side)
        seam('Shell split',[(side*profile(hull,y)[0],y,profile(hull,y)[2])
                            for y in knots(hull) if -61.99<y<69.45],.12,'join')
        seam('Dorsal crease',[survey(hull,side*profile(hull,y)[0]*.61,y)[0]
                              for y in knots(hull) if -65.3<y<37.93],.112,'highlight')
    lito_dorsal(body)
    lito_belly(body)


def lito_camera():
    # The central objective sits behind a stepped square mask. The two
    # recessed lips are open and the camera sides terminate in pitch caps.
    pod=[
        (-12.21,8.49,-8.47,0,8.62,.44,.42),
        (-11.29,9.79,-9.32,0,9.62,.46,.45),
        (-8.27,10.66,-10.14,.17,10.29,.46,.46),
        (-4.13,10.98,-10.71,.13,10.74,.51,.49),
        (1.67,11.19,-10.93,.14,10.94,.53,.6),
        (6.49,10.84,-10.69,.24,10.51,.66,.68),
        (9.65,9.81,-9.76,.31,9.67,.74,.77),
        (11.88,7.79,-8.06,.45,7.82,.79,.86),
        (12.71,6.17,-6.02,.51,6.44,.86,.9)]
    skin('Optics housing',pod,m['gimbal2'],9,164)
    seam('Cap join',[air_point(profile(pod,-1.51),-1.51,j*tau/128) for j in range(128)],.137,'black',True)
    bezel('Metal frame',(0,-12.36,0),18.93,18.58,4.69,1.29,4.28,'filter')
    for k in range(3):
        bezel('Inner baffle',(0,-13.72+.49*k,0),16.73-k*1.01,16.51-k*.99,3.84-k*.48,.684,.63,'black')
    panel('Mirror',(0,-12.47,0),14.81,14.47,3.77,1.26,m['glass'],.54)
    ring('Barrel',(0,-13.11,.04),6.47,5.28,.61,m['alloy'],F,.14,119)
    ring('Aperture',(0,-13.29,.04),5.32,4.41,.57,m['black'],F,.131,108)
    optic('Objective',(0,-13.26,.04),4.56,1.22,m['main'],F,152,26)
    disc('Roll drive',(0,14.83,1.37),9.91,8.26,m['black'],B,1.07,106)
    disc('Roll cover',(0,18.61,1.37),9.16,4.83,m['gimbal'],B,1.04,110)
    disc('Suspension',(0,10.37,12.11),9.36,7.83,m['rotor'],T,.89,115)
    disc('Yaw housing',(0,10.37,16.37),9.93,5.86,m['black'],T,1.15,106)
    panel('Back plate',(0,21.89,6.48),34.56,23.31,6.12,7.48,m['rotor'],2.07,B)
    for side in (-1,1):
        n=(side,0,0)
        disc('Tilt bearing',(side*11.2,1.61,.07),7.02,4.71,m['black'],n,.63,95)
        disc('Torque ring',(side*13.61,1.61,.07),7.58,3.73,m['rim'],n,.87,110)
        disc('Pitch cover',(side*15.24,1.61,.07),7.13,4.73,m['gimbal'],n,.93,107)
        rows=[]
        for y,w,h,x,z in [(-1.46,3.84,6.26,15.14,1.43),(2.75,4.16,10.71,15.31,1.03),
                (7.19,4.28,11.64,15.52,2.23),(12.73,4.37,10.37,14.51,4.49),
                (16.94,4.73,10.06,12.81,6.48),(19.61,5.39,8.26,10.31,7.28)]:
            rows.append([(side*x-u,y,z+v) for u,v in outline(w,h,1.45,12)])
        sections('Side arm',rows,m['gimbal'])
        fastener((side*15.47,15.41,7.49),n,1.06)


def lito_leg(p,side,packed):
    group('Flared foot',p,Matrix.Rotation(pi if packed else 0,3,'X'))
    rows=[]
    for z,x,w,h,r in [(-27.97,7.54,5.37,9.12,1.51),(-27.64,7.58,5.63,9.28,1.59),
              (-25.61,7.89,5.79,9.55,1.62),(-19.44,8.94,5.89,9.91,1.74),
              (-14.27,9.78,6.52,10.14,1.84),(-11.52,9.41,8.58,10.54,2.16),
              (-9.38,7.61,13.38,11.51,2.53),(-8.21,6.37,15.86,12.13,2.41),
              (-5.61,6.24,16.12,12.56,2.13),(-4.03,5.89,16.01,12.57,1.96),
              (-3.37,5.31,15.35,12.38,1.81),(-2.96,4.73,14.69,12.17,1.69)]:
        t=min(1,max(0,(-z-9.38)/18.59))
        if packed:
            x+=2.54*t
        else:
            x+=1.99+t*1.03
        if packed:
            w,h=w*(1-t)+h*t,h*(1-t)+w*t
        rows.append([(side*x+a,b-(0 if packed else 4.81*t),z*(1.53 if packed else 32.86/28.47))
                     for a,b in outline(w,h,r,15)])
    sections('Fore leg',rows,m['wing'])
    panel('Foot pad',(side*(10.08 if packed else 10.56),0 if packed else -4.81,-42.96 if packed else -32.47),
          8.43 if packed else 4.94,4.94 if packed else 8.43,1.31,.78,m['lower'],.36,D)
    if packed:
        panel('Leg inlay',(side*5.9,0,-27.61),4.93,15.14,1.41,2.51,m['lower'],.55,(-side,0,0))
    end()


def lito_wings(packed):
    for side in (-1,1):
        for front in (True,False):
            group('Lito outriggers')
            if front:
                root=Vector((side*32.14,-33.7,25.74) if packed else (side*32.14,-31.11,35.42))
                pos=Vector((side*31.61,59.61,10.018) if packed else (side*109.21,-79.621,32.86))
            else:
                root=Vector((side*26.23,48.23,43.32) if packed else (side*26.23,45.97,51.87))
                pos=Vector((side*37.8,-24.52,51.62) if packed else (side*74.27,84.81,69.257))
            flip=front and packed
            stop=pos+Vector((0,0,3.86 if flip else -3.86))
            disc('Axle sleeve',root,6.47,12.31,m['lower'],T,1.01,98)
            disc('Rotating lug',root,6.91,11.76,m['wing'],T,1.34,102)
            fastener(root+Vector((0,0,6.11)),T,1.41)
            if not front:
                panel('Socket shadow',root,15.96,21.17,4.81,12.59,m['wing'],1.33,T)
                panel('Top shroud',root+Vector((0,0,7.32)),18.35,25.33,8.14,4.81,m['shell'],1.61,T)
                panel('Lower shroud',root-Vector((0,0,7.32)),16.81,22.96,6.45,4.31,m['lower'],1.47,T)
            stations=[(0,12.64,11.54,.61,0,0),(.052,11.96,11.23,.64,0,.08),
                     (.151,10.42,10.47,.52,0,.12),(.376,9.56,9.38,.48,0,.08),
                     (.589,9.02,8.93,.49,0,.05),(.779,8.88,8.67,.49,0,0),
                     (.842,8.92,8.61,.49,0,0),(.902,9.97,8.36,.57,0,.07),
                     (.957,12.29,8.43,.65,0,.09),(1,14.34,8.66,.74,0,0)]
            tapered_arm(root,stop,stations,count=76)
            axis=(stop-root).normalized()
            x=Vector(T).cross(axis).normalized()
            up=axis.cross(x)
            for t in (.133,.862):
                w,h,k,off,dz=profile(stations,t)
                center=root+(stop-root)*t+x*off+up*dz
                seam('Arm joint',[center+x*w*.501*signpow(cos(i*tau/84),k)+
                                  up*h*.501*signpow(sin(i*tau/84),k) for i in range(84)],.115,'join',True)
            if front:
                lito_leg(pos,side,packed)
                fastener(root+(stop-root)*.118+up*5.36,up,1.46)
                if (side>0) != packed:
                    group('Arm lettering',root+(stop-root)*.36,Matrix((axis,x,up)).transposed())
                    lettering('LITO X1',(0,-4.756,.01),22.96,3.81,m['print'],bold=True,relief=.55)
                    end()
            if packed:
                heading=0 if side>0 else 180
                packed_angles=(90+23.71*side,90+17.75*side) if front else (90+24.11*side,90+16.59*side)
                lift=(1.54,-.93) if front else (4.77,2.24)
            else:
                heading=(52.13 if front else -51.43) if side>0 else (127.87 if front else 231.43)
                packed_angles=None
                lift=(4.87,-10.51) if front else (-13.22,8.31)
            group('Low-profile bell',pos,Matrix.Diagonal((1,1,.68)))
            rotor(zero,8.85,side,front,heading,76.2,19.04 if not packed else 18.54,
                  packed,flip,.057,packed_angles,lift=tuple(d/.68 for d in lift),style=1 if packed else 0,pins=True)
            end()
            end()


def model(variant):
    airframe_finish('d4d4d6','cacace','ccccce','36373a')
    m['filter']=paint('Lito lens hood','4a4b4f',.363,.36,.117)
    m['visor']=paint('Lito front windows','212125',.296,.113,coat=.29)
    m['rotor']=paint('Brushed silver bells','c6c7c9',.373,.475,.071)
    m['join']=paint('Shell parting','89898b',.54,.06)
    m['print']=paint('Graphite printing','929295',.448,.23)
    m['highlight']=paint('Edge detail','d2d2d3',.51,.08)
    packed=variant=='folded'
    group('White shell',(0,0,0 if packed else 8.09),None if packed else Matrix.Rotation(radians(-3.97),3,'X'))
    lito_hull()
    end()
    group('Level camera',(0,-56.9,25.36) if packed else (0,-55.64,31.42))
    lito_camera()
    end()
    lito_wings(packed)
