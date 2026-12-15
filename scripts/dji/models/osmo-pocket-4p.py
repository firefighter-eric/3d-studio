"""Osmo Pocket 4P. Z is measured up from the USB connector."""


def pick_up():
    group('Grip')
    # Fillet into a short circular neck. The joint between body halves
    # follows the crown and stays behind the rotary display.
    path = [(0,25.6,16.6,3,1.7),(.33,27.55,18.63,3.41,1.7),
            (1.2,29.34,20.45,4.5,1.7),(2.73,30.72,22.15,5.21,1.7),
            (4.56,31.46,23.6,5.36,1.7),(6.4,31.92,23.92,5.51,1.7),
            (11,31.92,23.92,5.51,1.7),(32,31.92,23.92,5.51,1.7),
            (34,31.6,23.72,5.36,1.8),(36.5,31.6,22.4,5.16,2.46),
            (39.5,31.92,21.73,5.04,2.795),(41.2,31.92,21.7,5,2.81),
            (83,31.92,21.7,5,2.81),(86,31.59,21.7,5.08,2.81),
            (88.75,31.08,21.31,5.89,2.81),(90.2,30.1,21.18,6.38,2.81),
            (91.9,27.28,21,7,2.81),(94.44,22.35,20.79,9.75,2.81),
            (95.46,21.44,20.64,10.31,2.81),(96.85,21.16,20.36,10.17,2.81)]
    handle = sections('Curved handgrip',[
        [(x,y+yc,z) for x,y in outline(w,h,r,22)] for z,w,h,r,yc in path],m['grip'])
    for p in handle.data.polygons:
        if max(abs(k) for k in p.normal)>.99999:
            p.use_smooth=False
    usb_c(handle,(0,1.45,0),D)
    for s in (-1,1):
        axis = (s,0,0)
        recess(handle, panel('Rail slot',(s*15,2.05,3.38),11.42,2.07,.87,3.42,m['gap'],.18,axis))
        panel('Slide rail',(s*13.8,2.05,3.38),11.33,1.89,.79,.86,m['black'],.15,axis)
        disc('Stereo pickup',(s*15.95,2.7,81.1),.85,.16,m['gap'],axis,.04,48)
        ring('Pickup grille rim',(s*16.01,2.7,81.1),.86,.66,.067,m['edge'],axis,.016,48)
    for z in (8.55,15.16):
        recess(handle,panel('Strap tunnel',(15.12,-3.36,z),2.85,5.66,1.04,3.9,m['gap'],.19,R))
        panel('Strap shadow',(13.8,-3.36,z),2.71,5.62,1,.85,m['gap'],.2,R)
    panel('Card seam',(-15.72,1.04,23.3),10.77,19.04,1.76,.44,m['gap'],.19,L)
    panel('MicroSD lid',(-15.87,1.04,23.3),10.51,18.71,1.55,.52,m['rubber'],.18,L)
    panel('Thumbnail',(-16.1,1.04,15.6),4.57,1.38,.66,.18,m['black'],.08,L)
    lettering('microSD',(-16.153,1.04,24.06),9.56,1.74,m['grey'],L,90)
    panel('TPE border',(0,13.35,46.1),22.67,85.31,3.72,1.08,m['black'],.44,B)
    panel('Rear inlay',(0,13.75,46.1),22.13,84.64,3.42,.72,m['soft'],.32,B)
    for i in range(-13,14):
        # Diagonal ridges are truncated by the edges of the rubber panel.
        z = 46.1+i*3.7
        l, r = max(-9.54, (6.6-z)/.89), min(9.54, (85.6-z)/.89)
        if r>l:
            span_panel('Diagonal grip',(l,14.06,z+l*.89),(r,14.06,z+r*.89),2.3,.63,1.14,m['soft'],.29,B)
    logo((0,14.41,14.23),9.33,m['grey'],B)
    lettering('POCKET',(-15.99,1.06,76.26),10.62,1.84,m['white'],L,-90)
    disc('Omni microphone',(0,14.37,82.1),1,.21,m['gap'],B,.06)
    panel('Lower inset',(0,-10.01,17.77),24.35,30.1,3.22,1.03,m['black'],.4)
    panel('Rubber pad',(0,-10.36,17.77),23.89,29.55,3.15,.68,m['soft'],.31)
    lettering('OSMO',(0,-10.72,9.43),13.46,3.42,m['alloy'],relief=.06)
    end()


def input_dial():
    group('Controls')
    panel('Display pivot support',(0,-9.29,66.34),30.94,52.94,4.08,4.93,m['grip'],1.06)
    panel('Key panel joint',(0,-11.76,66.37),29.35,51.6,3.5,.33,m['black'],.13)
    panel('Key pad',(0,-11.87,66.37),28.65,50.98,3.36,.56,m['grip'],.25)
    for x in (-7.02,7.02):
        disc('Key surround',(x,-12.08,48.97),4.83,.53,m['alloy'],edge=.2,count=92)
        disc('Finger well',(x,-12.32,48.97),4.34,.29,m['gap'],edge=.13,count=92)
        disc('Function key',(x,-12.52,48.97),3.98,.73,m['key'],edge=.31,count=92)
    lettering('C',(7.02,-12.906,48.97),2.67,2.91,m['black'])
    ring('Zoom',(-7.17,-12.9,49.24),1.79,1.51,.06,m['black'],count=60)
    for ang in (0,90):
        panel('Plus',(-7.17,-12.91,49.24),1.92,.35,.17,.034,m['black'],.013,F,ang)
    panel('Loupe',(-5.65,-12.91,47.79),1.43,.37,.18,.04,m['black'],.016,F,-45)
    panel('Speaker frame',(0,-9.15,37.31),9.82,2.65,1.19,1.77,m['grip'],.45)
    panel('Speaker port',(0,-10,37.31),8.86,1.67,.8,.27,m['gap'])
    for i in range(-9,10):
        panel('Speaker fin',(i*.41,-10.17,37.31),.12,1.45,.052,.088,m['alloy'],.033,steps=3,bevel=2)
    for r, y, mat in [(1.11,-9.79,m['black']),(.72,-10.18,m['green'])]:
        disc('Recording light',(-8.12,y,37.35),r,.91,mat,edge=.33)
    group('5D joystick',(-7.93,-2.29,29.44))
    disc('Thumb boss',(0,-9.35,0),7.92,3.39,m['grip'],edge=.51,count=128)
    disc('Joystick kerf',(0,-11.0,0),6.55,.42,m['gap'],edge=.19)
    lathe('Joystick bellows',zero,[(6.08,11),(5.94,11.49),(5.01,11.92),(4.39,12),(3.95,12.53),
                                    (3.21,12.86),(2.15,13.51),(2,14.7),(1.33,14.7),(1.33,11)],m['rubber'])
    ring('Throttle band',(0,-14.05,0),4.81,2,1.65,m['edge'],edge=.24)
    disc('Knob',(0,-15.21,0),4.99,2.23,m['rubber'],edge=.51,count=128)
    ring('Grip border',(0,-16.27,0),4.55,3.93,.28,m['black'],edge=.11)
    for i in range(-5,6):
        for j in range(-5,6):
            x,z=.74*i,.74*j
            if x*x+z*z<13.1:
                lathe('Knurl',(x,-16.307,z),[(.414,0),(.365,.13),(.146,.37),(.09,.39)],m['soft'],count=4,loop=False)
    end()
    group('Shutter',(6.78,0,28.11))
    disc('Recess',(0,-10.73,0),4.2,.44,m['gap'],edge=.15,count=104)
    disc('Keycap',(0,-11.14,0),3.56,.97,m['key'],edge=.32,count=104)
    ring('Capture ring',(0,-11.645,0),2.55,1.91,.068,m['red'],count=92)
    end()
    end()


def display(vertical):
    group('OLED carrier',(0,0,73.63))
    disc('Rotary bearing',(0,-12.72,0),11.24,1,m['black'],edge=.23)
    if vertical:
        w,h = 30.84,49.16
    else:
        w,h = 49.16,30.84
    panel('Backplate',(0,-14.43,0),w,h,3.84,3.52,m['grip'],.99,steps=18)
    panel('Polished edge',(0,-16.1,0),w-.65,h-.65,3.3,.53,m['alloy'],.24,steps=18)
    panel('Cover glass',(0,-16.38,0),w-1.33,h-1.33,2.92,.51,m['glass'],.23,steps=18)
    oled = paint('Pocket dual aspect OLED','ffffff',.207,.02,
                 display='vertical' if vertical else 'summit',glow=.3,coat=.26)
    dims=(24.98,44.24) if vertical else (44.24,24.98)
    face('2 inch panel',(0,-16.65,0),*dims,.78,oled)
    end()


def cradle():
    group('Yaw axis',(0,1.05,96.78))
    disc('Pan bearing',(0,0,.41),10.18,1.15,m['black'],T,.16,160)
    lathe('Pan housing',zero,[(10.05,.89),(10.48,1.13),(10.54,1.37),(10.54,7.57),
                             (10.49,8.17),(10.24,8.65),(9.8,9.05),(9.3,9.2),
                             (8.34,9.2),(8.34,.92)],m['pod'],T,172)
    disc('Motor top',(0,0,8.91),8.98,.58,m['pod'],T,.16,128)
    disc('Turning plate',(0,0,9.26),7.91,.51,m['black'],T,.2,128)
    end()
    group('Roll bearing')
    rows = []
    for z,w,d,y,r in [(105.48,13.03,12.44,3.31,4.98),(106.35,13.84,13.72,3.63,4.46),
                      (107,14.33,14.4,5.15,4.26),(108,14.41,14.34,6.43,4.11),
                      (109.4,14.22,13.81,8.19,3.85),(111.24,13.87,13.31,9.06,3.31),
                      (114.81,13.65,14.86,13.92,2.58),(117.65,13.73,15.17,16.71,2.23),
                      (121.91,13.94,15.3,20.23,2.12),(125.41,14.34,15.52,23.37,2.38),
                      (129.33,14.87,15.87,26.81,2.58),(135.86,15.53,15.82,29.65,2.47)]:
        rows.append([(x,y+v,z) for x,v in outline(w,d,r,13)])
    sections('Swept roll neck',rows,m['pod'])
    group('Roll contacts',(0,21.46,0))
    disc('Roll motor shell',(0,5.5,136.17),10.43,22.39,m['pod'],B,.91,166)
    ring('Rear cap groove',(0,16.64,136.17),9.17,8.71,.17,m['black'],B,.042,116)
    disc('Rear cap',(0,16.64,136.17),8.74,.312,m['pod'],B,.136,136)
    panel('Accessory socket',(0,16.78,139.12),7.24,2.02,1,.12,m['gap'],.043,B)
    for i in range(-2,3):
        disc('Gold pin',(i*1.27,16.845,139.12),.47,.092,m['gold'],B,.043,48)
    end()
    end()
    group('Tilt axis')
    # Rear yoke wraps around the camera heat sink and enters both motors.
    panel('Trunnion bridge',(0,8.4,136.17),42.03,13.42,6.62,14.6,m['pod'],1.63,B,steps=16)
    for s in (-1,1):
        n=(s,0,0)
        panel('Yoke cheek',(s*19.87,-1.23,136.17),25.42,13.82,6.86,6.32,m['pod'],1.84,n,steps=15)
        disc('Camera bearing',(s*15.48,-10.62,136.17),8.52,3.96,m['black'],n,.42,124)
        disc('Tilt motor',(s*19.56,-10.62,136.17),10.67,7.98,m['pod'],n,1.37,176)
        ring('Cap line',(s*23.58,-10.62,136.17),9.73,8.93,.48,m['black'],n,.16,124)
        disc('Brushed tilt end',(s*23.88,-10.62,136.17),9.72,1.42,m['pod'],n,.79,176)
    end()


def imaging():
    group('Dual camera',(0,-12.29,136.17))
    screen = paint('Dual graphite glass','39393b',.225,.175,coat=.21)
    ar = paint('Pocket AR optics','ffffff',.115,.15,display='pocket-optic',glow=.11,coat=.57)
    panel('Vented back',(0,6.68,0),29.15,46.35,7.51,14.45,m['pod'],4.07,steps=19,bevel=9)
    panel('Labyrinth seam',(0,.28,0),29.21,46.33,7.55,1.53,m['black'],.41,steps=19)
    panel('Camera housing',(0,-4.97,0),29.36,46.66,7.49,11.42,m['pod'],2.91,steps=19,bevel=9)
    for u in range(-2,3):
        panel('Heat sink groove',(u*3.67,13.65,0),2.74,37.4-abs(u)*.52,1.37,.71,m['black'],.32,B)
        panel('Radiator fin',(u*3.67,13.91,0),1.97,36.69-abs(u)*.53,.97,.65,m['alloy'],.29,B)
    for z,label,width,height in [(11.95,'3X',23.45,18.56),(-9.47,'1-INCH',24.45,20.93)]:
        group(label,(0,0,z))
        panel('Machined frame',(0,-10.48,0),width+.42,height+.39,6.31,.92,m['rim'],.4,steps=18)
        panel('Lens glass',(0,-10.79,0),width,height,6.17,.58,screen,.25,steps=19)
        radius=7.36 if z>0 else 7.79
        panel('Lens well',(0,-11.08,0),radius*2,radius*2-.17,radius*.7,.22,m['gap'],.071,steps=20)
        for r0,r1,y,mat in [(1,.914,-11.21,m['alloy']),(.919,.833,-11.24,m['iris']),
                            (.84,.763,-11.32,m['edge']),(.78,.705,-11.39,m['iris'])]:
            ring('Lens element',(0,y,0),r0*radius,r1*radius,.16,mat,edge=.056,count=120)
        optic('Optical surface',(0,-11.377,0),(.845 if z>0 else .735)*radius,1.24 if z>0 else 1.28,ar,count=156,steps=21)
        lettering(label,(0,-11.105,-height*.5+1.03),3.5 if z>0 else 7.72,1.21,m['grey'])
        end()
    end()


def model(variant):
    m['grip']=paint('Pocket graphite body','5d5d60',.5,.13,.42)
    m['pod']=paint('Pocket motor finish','636368',.4,.23,.21)
    m['soft']=paint('Herringbone grip','47474a',.56,.05,.48)
    m['key']=paint('Ceramic grey','57575a',.41,.25,.19)
    m['rim']=paint('Precision bezel','646568',.345,.61)
    group('Handset',(0,-1.76,0))
    pick_up()
    input_dial()
    display(variant=='alternate')
    end()
    cradle()
    imaging()
