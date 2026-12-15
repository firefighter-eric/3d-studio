"""Mini 5 Pro exterior study based on the unfolded and folded product views.
The high twin brows, the underslung yoke and the battery are separate lofts.
"""

backbone=[
    (-71.93,9.27,53.52,55.89,57.41,.78,.75),
    (-70.71,16.67,51.82,55.44,59.37,.55,.58),
    (-68.33,22.12,49.39,55.04,60.81,.5,.64),
    (-58.22,25.81,45.36,54.42,63.06,.57,.68),
    (-45.56,29.51,39.41,52.71,64.42,.69,.65),
    (-38.26,31.29,30.43,48.74,64.79,.68,.63),
    (-32.84,31.33,21.38,42.23,64.87,.54,.59),
    (-27.66,30.9,15.81,41.44,64.86,.46,.51),
    (-19.11,28.81,12.63,40.91,64.71,.53,.54),
    (-9.29,25.32,11.61,39.42,64.53,.57,.54),
    (.87,23.58,11.94,38.81,64.11,.53,.47),
    (14.38,23.07,12.77,38.07,63.81,.51,.49),
    (31.23,23.72,13.58,37.79,62.98,.53,.55),
    (44.52,25.63,14.26,37.14,61.92,.54,.61),
    (55.14,30.43,15.49,38.12,60.73,.67,.81),
    (62.47,31.49,16.89,38.65,59.94,.7,.82),
    (69.58,27.96,18.51,39.29,58.65,.76,.83),
    (74.01,24.83,19.42,39.23,56.61,.58,.67),
    (77.28,19.33,21.13,39.57,52.14,.48,.54),
    (78.5,14.72,22.46,39.61,47.74,.45,.47)]


def mini_brows(s):
    group('Forward vision',(s*23.35,3.63,0))
    table=[
        (-77.64,2.79,49.74,52.51,55.32,.76,.79),
        (-77.12,6.61,46.21,52.12,58.52,.78,.87),
        (-75.64,9.23,44.84,52.27,59.68,.81,.84),
        (-72.72,11.23,44.04,52.71,60.97,.89,.84),
        (-68.27,12.31,43.95,53.22,62.17,.98,.81),
        (-60.38,12.77,43.28,54.34,63.49,.91,.74),
        (-52.03,12.61,40.61,53.92,64.19,.92,.72),
        (-46.5,12.03,35.38,52.26,64.29,.93,.79),
        (-40.58,10.65,29.48,46.62,62.78,.79,.69),
        (-35.56,9.04,22.64,45.75,60.14,.58,.55),
        (-30.02,7.63,20.15,41.67,54.6,.46,.54)]
    shell=skin('Twin brow',table,m['shell'],6,128)
    # Trim the pocket before adding the independent black rings and glass.
    axis=Vector((s*.533,-.836,.143)).normalized()
    c=Vector((s*5.93,-75.81,52.97))
    recess(shell,disc('Round port',c+axis*2.81,5.58,10.38,m['black'],axis,.46,91))
    disc('Lens seat',c-axis*2.72,6.54,5.41,m['wing'],axis,1.07,114)
    sensor(c+axis*.23,axis,5.16,1.71,'wing')
    group('Inner window',(-s*5.16,-76.94,51.86),Matrix.Rotation(radians(-s*6.73),3,'Z'))
    recess(shell,panel('Flat port',zero,8.94,8.78,3.76,4.93,m['black'],.72))
    panel('Secondary rim',(0,1.72,0),9.64,9.45,4.04,4.48,m['wing'],.86)
    panel('Range window',(0,-.51,0),8.48,8.16,3.63,.757,m['visor'],.29)
    panel('Coating',(0,-.87,.05),7.78,7.49,3.38,.14,m['glass'],.06)
    end()
    seam('Mould break',[air_point(profile(table,-67.52),-67.52,k*tau/128) for k in range(128)],.108,'join',True)
    seam('Side seam',[(s*profile(table,y)[0],y,profile(table,y)[2]) for y in knots(table)
                      if -68.19<y<-35.57],.117,'join')
    end()


def mini_hull():
    group('Body mouldings')
    body=skin('Crown and belly',backbone,m['shell'],6,168)
    body.data.materials.append(m['lower'])
    for p in body.data.polygons:
        if p.normal.z<-.001:
            p.material_index=1
    recess(body,panel('Camera well',(0,-63.51,28.72),49.31,47.95,9.46,53.67,m['black'],1.72))
    # The vertical grille sits behind the overhanging bridge.
    panel('Intake',(0,-65.62,45.38),28.08,15.84,4.14,4.88,m['gap'],1.71)
    for i in range(-4,5):
        group('Louvre',(i*2.82,-68.01+.114*i*i,44.66),Matrix.Rotation(radians(12.48),3,'X'))
        panel('Vane',zero,.91,18.04,.43,9.08,m['rotor'],.39,steps=5)
        end()
    panel('Carrier',(0,-38.33,31.51),41.26,32.38,7.91,7.21,m['gimbal'],1.82)
    for s in (-1,1):
        mini_brows(s)
        group('Gimbal stop',(s*25.63,-38.29,26.41))
        station=[(-18.02,1.24,3.72),(-17.37,1.97,4.82),(-9.69,3.16,6.98),
                 (-2.33,5.77,10.22),(2.41,7.56,13.45),(8.71,8.04,16.23),(14.22,7.22,11.14)]
        rows=[[(x,y,z) for x,y in outline(w,d,min(w,d)*.33,10)] for z,w,d in station]
        sections('Chin fin',rows,m['lower'])
        fastener((s*3.37,-1.24,1.52),(s,0,0),1.33)
        end()
        seam('Body parting',[(s*profile(backbone,y)[0],y,profile(backbone,y)[2])
                            for y in knots(backbone) if -33<y<74],.114,'join')
        p,n=survey(backbone,s*19.79,32.07)
        c=p+Vector((s*.93,.58,-1.32))
        axis=Vector((s*.51,.37,.77)).normalized()
        recess(body,disc('Upward well',c+axis*1.3,6.67,10.31,m['gap'],axis,1.13,88))
        disc('Port moulding',c-axis*2.84,7.79,5.89,m['shell'],axis,1.42,112)
        sensor(c+axis*.55,axis,5.61,1.94,'shell')
        for x,y in ((18.61,-22.17),(20.64,54.84),(9.43,70.27)):
            p,n=survey(backbone,s*x,y,True)
            fastener(p,n,1.42)
    mini_battery(body)
    mini_belly()
    end()

def mini_battery(body):
    group('Rear panel')
    seam('Battery seam',[air_point(profile(backbone,55.42),55.42,k*tau/136) for k in range(136)],.141,'join',True)
    p,n=survey(backbone,0,54.61)
    group('Rear controls',p,frame(n))
    logo((0,-10.32,.29),10.54,m['print'],T,180)
    for k in range(4):
        x=(k-1.5)*3.43
        disc('Gauge cutout',(x,-3.6,.312),.978,.56,m['black'],T,.224,39)
        disc('Gauge lens',(x,-3.6,.572),.646,.29,m['indicator'],T,.101,37)
    panel('Key seat',(0,3.17,-.26),14.56,7.43,2.01,1.07,m['join'],.48,T)
    panel('Check capacity',(0,3.17,.24),13.69,6.74,1.71,.98,m['wing'],.42,T)
    end()
    for s in (-1,1):
        # Hollow louvred triangles flanking the central dorsal ridge.
        group('Intake bevel',(s*19.27,58.66,56.12),frame((s*.43,.171,.91),s*-14.7))
        panel('Recess',zero,10.47,17.67,3.51,3.14,m['lower'],1.31,T)
        panel('Black pocket',(0,0,1.46),9.57,16.78,3.32,.87,m['gap'],.39,T)
        for j in (-1,0,1):
            panel('Vent',(0,j*3.55,1.93),9.12,1.07,.51,.84,m['rotor'],.32,T,-s*14,steps=6)
        end()
        p,n=survey(backbone,s*26.14,66.65,True)
        group('Battery latch',p,frame(n,90))
        panel('Latch channel',zero,14.17,12.44,4.41,2.78,m['lower'],1.26,T)
        panel('Push plate',(0,0,1.26),12.71,11.14,3.93,1.62,m['wing'],.74,T)
        for k in range(-2,3):
            panel('Grip',(k*1.74,0,2.02),.89,7.37,.41,.419,m['shell'],.163,T,steps=4)
        end()
    group('Connections',(0,76.64,42.14))
    recess(body,panel('Port cutout',zero,31.41,10.13,3.59,12.8,m['gap'],1.17,B))
    io=panel('I/O plate',(0,-3.75,0),31.14,9.86,3.46,10.32,m['lower'],1.08,B)
    usb_c(io,(8.37,1.41,0),B)
    card_slot(io,(-5.76,1.41,0),B)
    for f in io.data.polygons:
        if f.normal.y>.99999:
            f.use_smooth=False
    end()
    end()


def mini_belly():
    group('Lower cover')
    panel('Underbody',(0,14.74,14.19),39.92,82.19,10.66,8.54,m['lower'],3.22,D)
    panel('Device label',(0,25.31,10.03),27.45,27.82,2.92,.78,m['wing'],.33,D)
    lettering('DJI MINI 5 PRO',(0,18.12,9.61),18.15,1.7,m['rotor'],D)
    logo((0,28.14,9.61),8.77,m['rotor'],D)
    ring('Light bezel',(0,4.24,10.16),4.79,3.61,1.41,m['rim'],D,.29,84)
    disc('Fill lamp',(0,4.24,9.94),3.74,1.19,m['indicator'],D,.51,76)
    disc('Emitter',(0,4.24,9.41),1.6,.44,m['gold'],D,.18,48)
    for s in (-1,1):
        panel('Lower pod fairing',(s*14.77,-14.26,11.36),12.24,13.31,6.07,6.17,m['lower'],2.59,D)
        sensor((s*14.77,-14.26,8.66),(s*.094,-.16,-.983),4.4,2.13,'lower')
        panel('Rest',(s*17.61,52.27,15.13),6.12,16.04,2.71,13.84,m['lower'],1.93,D)
        panel('Grip pad',(s*17.61,52.27,8.03),5.41,13.68,2.26,1.29,m['rubber'],.52,D)
    for y in (-18.11,-10.44):
        panel('Imaging window',(0,y,9.94),17.95,5.12,2.53,1.29,m['glass'],.51,D)
        for k in (-1,0,1):
            disc('Range port',(5.61*k,y,9.34),1.34,.256,m['iris'] if k else m['lens'],D,.099,37)
    end()


def mini_camera():
    group('One inch camera',(0,-61.82,28.42))
    pod=[
        (-14.52,10.41,-10.99,-.51,11.42,.58,.56),
        (-13.23,12.51,-12.16,-.27,12.56,.54,.49),
        (-11.46,13.48,-13.01,-.24,13.25,.54,.54),
        (-8.17,13.88,-13.21,0,13.48,.51,.58),
        (-3.11,13.81,-13.22,0,13.53,.58,.59),
        (4.37,13.66,-13.04,0,13.21,.58,.61),
        (8.48,13.23,-12.74,0,12.89,.62,.73),
        (11.34,12.62,-11.88,0,12.16,.68,.78),
        (13.16,10.33,-10.12,0,10.78,.73,.76),
        (14.84,7.43,-8.2,0,8.32,.78,.92)]
    skin('Camera',pod,m['gimbal2'],7,158)
    seam('Lens joint',[air_point(profile(pod,-8.33),-8.33,k*tau/142) for k in range(142)],.139,'black',True)
    bezel('Filter rim',(0,-14.41,0),24.21,25.14,7.11,1.79,3.78,'filter')
    panel('Recessed fascia',(0,-14.44,0),21.19,22.07,5.57,2.14,m['filter'],.66)
    panel('Mirror',(0,-15.52,.97),13.07,12.19,4.53,.71,m['glass'],.29)
    ring('Machined edge',(0,-15.84,.97),5.79,4.71,.49,m['rim'],F,.138,133)
    ring('Black mask',(0,-15.93,.97),4.74,4.04,.51,m['black'],F,.116,128)
    optic('Objective',(0,-15.94,.97),4.26,.74,m['main'],F,164,29)
    lettering('1-INCH',(0,-15.554,-8.21),8.56,1.64,m['black'],bold=True)
    lettering('E24',(-8.56,-15.58,1.31),3.37,1.28,m['white'],bold=True)
    lettering('F1.8',(-8.56,-15.58,-.61),3.58,1.24,m['white'],bold=True)
    for s in (-1,1):
        group('Radiator')
        for j in range(-4,5):
            panel('Fin',(2.37*j,-1.41,s*13.11),1.31,17.48,.62,2.57,m['rotor'],.46,T,steps=5)
        end()
        axis=(s,0,0)
        disc('Side axle',(s*14.63,.67,0),7.74,5.76,m['black'],axis,.73,100)
        disc('Tilt drive',(s*17.11,.67,0),8.18,4.07,m['rotor'],axis,.71,106)
        disc('Tilt cover',(s*20.11,.67,0),7.42,4.56,m['gimbal'],axis,1.17,99)
        # A swept side link carries the joint back to the roll drum.
        rows=[]
        for y,w,h,x,z in [(-2,3.45,7.46,19.31,1.27),(3,4.17,10.26,19.74,2.46),
                (8,4.29,10.46,19.81,5.33),(15,4.73,9.83,18.86,9.07),
                (21,4.96,10.32,16.72,10.48),(26,5.14,9.76,14.94,11.3)]:
            rows.append([(s*x-u,y,z+v) for u,v in outline(w,h,1.41,12)])
        sections('Suspension',rows,m['gimbal'])
    path=[(-18.27,-2.78),(-17.67,-9.86),(-15.14,-12.29),(-8.47,-14.65),
          (0,-15.37),(8.47,-14.65),(15.14,-12.29),(17.67,-9.86),(18.27,-2.78)]
    rows=[]
    for x,z in path:
        rows.append([(x,.46+y,z+b) for y,b in outline(8.97,3.81,1.17,10)])
    sections('Lower yoke',rows,m['gimbal'])
    disc('Yaw bearing',(0,1.27,-17.84),7.14,7.11,m['rotor'],D,.89,103)
    disc('Yaw end cap',(0,1.27,-21.38),6.22,1.27,m['gimbal'],D,.57,102)
    panel('Mount',(0,22.36,10.31),31.71,9.62,3.87,7.13,m['black'],1.77,B)
    disc('Back ring',(0,18.71,.17),9.28,10.41,m['rotor'],B,1.35,90)
    end()

def mini_foot(pos,s,packed):
    group('Leg',pos,Matrix.Rotation(pi if packed else 0,3,'X'))
    rows=[]
    for z,x,w,h in [(-36.17,12.84,4.29,9.13),(-35.64,12.86,4.48,9.34),
                    (-30.52,12.85,4.61,9.46),(-15.44,12.79,4.93,10.18),
                    (-11.61,12.36,5.71,10.92),(-9.71,10.93,8.83,12.49),
                    (-8.63,8.63,13.53,12.93),(-7.74,6.34,18.13,13.75),
                    (-3.62,5.64,19.56,14.74),(-2.83,4.85,19.73,14.68),
                    (-2.42,4.12,19.54,13.48)]:
        bend=0 if packed else min(1,max(0,(-z-13)/23))
        dz=z*(44.31/36.37 if packed else 24.71/36.37)
        if packed and z<-15:
            x,w,h=10.34,8.98,5.61
        rows.append([(s*(x*(1 if packed else .74)-4.38*bend)+u,-4.51*bend+v,dz)
                     for u,v in outline(w,h,1.28,12)])
    sections('Fore leg',rows,m['wing'])
    panel('Shoe',(s*10.34,0,-44.31) if packed else (s*5.13,-4.51,-24.71),8.77 if packed else 4.11,4.31 if packed else 8.77,1.46,1.06,m['rubber'],.51,D)
    if packed:
        panel('Inlay',(s*6.02,0,-30.41),4.78,21.11,1.28,.91,m['lower'],.29,(-s,0,0))
    else:
        group('Grip groove',(s*5.23,-2.17,-16.52),Matrix.Rotation(radians(s*15.61),3,'Y'))
        panel('Inlay',zero,4.31,12.91,1.13,1.14,m['lower'],.31,(-s,0,0))
        end()
    panel('Marker',(s*.34,-8.66,-3.47),5.87,3.51,.89,.91,m['black'],.34)
    panel('Lens',(s*.34,-8.97,-3.47),4.62,2.49,.69,.73,m['indicator'],.32)
    end()


def mini_wings(packed,drop):
    for s in (-1,1):
        for front in (True,False):
            group('Mini fore arm' if front else 'Mini rear arm')
            if front:
                root=Vector((s*30.46,-32.41,34.37-drop if packed else 37.29))
                pos=Vector((s*32.08,63.74,11.756) if packed else (s*113.8,-76.53,25.24))
            else:
                root=Vector((s*24.38,42.76,41.51-drop if packed else 44.23))
                pos=Vector((s*38.09,-39.1,50.484) if packed else (s*77.09,75.07,61.43))
            inv=front and packed
            stop=pos+Vector((0,0,5.04 if inv else -5.04))
            disc('Pivot shell',root,8.33,12.51,m['lower'],T,1.37,100)
            disc('Bush',root+Vector((0,0,.06)),8.62,11.37,m['wing'],T,1.51,94)
            ring('Pivot',root-Vector((0,0,5.03)),8.71,7.64,.39,m['join'],T,.15,86)
            fastener(root-Vector((0,0,6.27)),D,1.32)
            stations=[(0,14.76,10.84,.63,0,0),(.052,13.63,11.23,.64,0,.11),
                     (.141,12.13,11.11,.58,.1*s,.14),(.319,11.79,10.14,.52,.06*s,.17),
                     (.623,11.03,9.36,.58,.043*s,.13),(.801,10.44,8.66,.68,0,.26),
                     (.872,10.38,8.42,.66,0,.19),(.924,11.68,8.18,.81,0,.12),
                     (.96,13.51,8.37,.9,0,.07),(1,14.39,8.81,.94,0,0)]
            tapered_arm(root,stop,stations)
            axis=(stop-root).normalized()
            x=Vector(T).cross(axis).normalized()
            up=axis.cross(x)
            for t in (.143,.887):
                w,h,p,off,dz=profile(stations,t)
                center=root+(stop-root)*t+x*off+up*dz
                seam('Connector',[center+x*w*.501*signpow(cos(i*tau/72),p)+
                                 up*h*.501*signpow(sin(i*tau/72),p) for i in range(72)],.115,'join',True)
            if front:
                mini_foot(pos,s,packed)
                if s>0:
                    group('Arm type',root+(stop-root)*.495,Matrix((axis,x,up)).transposed())
                    lettering('MINI 5 PRO',(0,-5.55,.16),34.98,3.82,m['white'],roll=-.32,relief=.62)
                    end()
            else:
                panel('Aft skid',pos+Vector((0,.88,-9.78)),8.16,9.47,2.73,5.73,m['lower'],1.16,D)
                panel('Elastomer',pos+Vector((0,.94,-12.58)),7.37,8.27,2.11,1.45,m['rubber'],.59,D)
            if packed:
                heading=0 if s>0 else 180
                packed_angles=(90+23.47*s,90+17.23*s) if front else (90+26.74*s,90+21.83*s)
                lift=(1.42,-1.04) if front else (3.41,.41)
            else:
                heading=(58.17 if front else -34.68) if s>0 else (121.83 if front else 214.68)
                packed_angles=None
                lift=(12.91,-17.14) if front else (-18.94,15.281)
            rotor(pos,9.04,s,front,heading,76.2,19.51 if not packed else 17.46,packed,inv,.045,packed_angles,
                  lift=lift,style=1 if packed else 0,bridge=True)
            end()


def model(variant):
    airframe_finish('a5a5a7','8e8e92','969699','3c3d40')
    m['filter']=paint('Mini filter frame','4a4b50',.342,.48,.083)
    m['join']=paint('Injection seam','656666',.55,.07)
    m['print']=paint('Dorsal marking','d9d9dc',.367,.27)
    m['visor']=paint('Mini front glass','19191c',.217,.133,coat=.29)
    packed=variant=='folded'
    drop=1.49 if packed else -2.17
    group('Mini fuselage',(0,0,-drop),None if packed else Matrix.Rotation(radians(-5.41),3,'X'))
    mini_hull()
    end()
    group('Level gimbal',(0,7.85,-4.63 if packed else 1.38),Matrix.Scale(1.1,3))
    mini_camera()
    end()
    mini_wings(packed,drop)
