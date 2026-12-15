"""Osmo Mobile 8P with collapsed feet and mounted phone in landscape orientation."""


def handset_grip():
    group('Retracted stand')
    hub=disc('Tripod collar',(0,0,6.27),17.51,12.35,m['gun'],T,1.65,176)
    recess(hub,disc('Thread clearance',(0,0,2.91),3.28,7.54,m['gap'],T,0,72))
    jack((0,0,.095),D,5.68,4.87)
    ring('Lower bumper',(0,0,.58),15.66,13.94,1.16,m['rubber'],D,.41,144)
    for i in range(3):
        group('Leg '+str(i+1),zero,Matrix.Rotation(i*tau/3,3,'Z'))
        recess(hub,panel('Folded leg well',(0,-16.22,4.2),12,7,2.57,4,m['gap'],.69))
        panel('Knuckle',(0,-15.41,4.45),11.33,6.21,2.47,3.5,m['rubber'],.81)
        panel('Flat toe',(0,-16.73,4.33),10.63,5.41,2.42,1.73,m['gun'],.73)
        end()
    end()
    ring('Base reveal',(0,0,10.51),17.73,16.92,.58,m['gap'],T,.11,144)
    group('Grip')
    path = [(16.95,10.82),(17.42,10.93),(17.79,11.37),(17.96,12.81),
            (18.01,22.57),(17.94,50.11),(17.84,67.68),(17.73,78.24),
            (17.71,88.24),(17.86,96.67),(18.18,107.32),(18.42,120.27),
            (18.36,134.43),(18.12,142.13),(17.81,145.47),(17.3,146.11)]
    grip=lathe('Contoured handle',zero,path,m['gun'],T,192,False)
    usb_c(grip,(-18.41,0,126.24),L,90,4.3)
    panel('Power gasket',(18.13,0,125.97),8.87,12.45,4.43,1.36,m['rubber'],.6,R)
    panel('Power button',(18.68,0,125.97),8.02,11.52,4,1.07,m['dark'],.48,R)
    ring('On mark',(19.226,0,125.97),2.21,1.83,.05,m['grey'],R,count=64)
    panel('Ink gap',(19.25,0,127.87),1.42,.98,.2,.04,m['dark'],.017,R)
    panel('On stroke',(19.277,0,127.72),.44,2.43,.2,.04,m['grey'],.013,R)
    panel('Trigger seat',(0,17.01,121.57),17.32,24.63,5.08,7.36,m['gun'],2.5,B)
    panel('Trigger well',(0,20.04,121.57),15.87,22.98,4.09,3.99,m['gap'],1.71,B)
    panel('Trigger',(0,21.5,121.83),13.23,19.72,3.45,4.31,m['dark'],1.67,B)
    for i in range(-3,4):
        panel('Finger ridge',(0,23.64,118.23+i*.73),10.38,.42,.21,.24,m['rubber'],.093,B,steps=5)
    end()


def frame_tap():
    group('FrameTap remote',(0,0,119.88))
    panel('Receiver saddle',(0,-13.24,0),33.05,55.03,6.08,16.74,m['gun'],3.81)
    panel('Carrier rim',(0,-21.27,0),32.76,52.86,5.77,3.37,m['black'],1.5)
    panel('Hand unit',(0,-22.76,0),32.16,52.34,5.58,6.26,m['gun'],2.64,steps=17)
    panel('OLED rim',(0,-25.63,7.11),30.76,33.12,4.43,1.44,m['dark'],.66,steps=18)
    panel('Black glass',(0,-26.29,7.11),30.14,32.66,4.13,.72,m['glass'],.31)
    screen=paint('FrameTap OLED','ffffff',.19,.08,display='remote',glow=.29,coat=.19)
    face('Live remote',(0,-26.67,5.84),25.14,25.14,.81,screen)
    panel('Function',(-16,-21.91,-12.01),3.14,6.89,1.43,.91,m['dark'],.31,L)
    group('Video key',(8.11,-25.44,-15.44))
    disc('Ring recess',zero,5.34,.95,m['gap'],edge=.37,count=104)
    disc('Switch',(0,-.78,0),4.74,1.49,m['button'],edge=.64,count=104)
    ring('Record ring',(0,-1.51,0),3.59,2.8,.143,m['red'],edge=.061,count=96)
    disc('Silk pad',(0,-1.57,0),2.87,.22,m['button'],edge=.099,count=96)
    end()
    group('Joystick',(-8.04,-25.49,-15.44))
    disc('Joystick rim',zero,6.36,1.37,m['black'],edge=.66,count=104)
    lathe('Bellows',zero,[(5.93,.15),(5.82,.95),(5.3,1.22),(4.47,1.51),(3.6,1.64),
                         (3.34,1.97),(2.94,2.37),(2.1,2.44),(2.1,.1)],m['rubber'])
    disc('Stick',(0,-2.64,0),3.89,1.42,m['dark'],edge=.66,count=104)
    disc('Grip pad',(0,-3.25,0),4.83,1.61,m['gun'],edge=.68,count=112)
    for j in range(-6,7):
        for i in range(-6,7):
            x,y=i*.55,j*.55
            if x*x+y*y<13.28:
                lathe('Cross hatch',(x,-4.04,y),[(.306,0),(.21,.14),(.117,.19)],m['gun'],count=4,loop=False)
    end()
    end()
    cylinder_logo((0,0,26.88),18.042,11.27,m['white'])


def motor_link():
    group('Pan yoke')
    disc('Neck reveal',(0,0,146.53),16.58,.96,m['gap'],T,.29,144)
    disc('Chrome shoulder',(0,0,147.18),17.18,.59,m['edge'],T,.18,176)
    ring('Shaft skirt',(0,0,148.11),17.3,16.82,.87,m['button'],T,.19,128)
    disc('Pan motor',(0,0,155.39),17.74,16.17,m['gun'],T,1.77,180)
    disc('NFC ring',(0,0,163.34),16.38,1.52,m['dark'],T,.65,168)
    disc('NFC disc',(0,0,163.95),12.65,.78,m['gun'],T,.33,152)
    lettering('N',(0,0,164.39),5.29,6,m['grey'],T)
    for i in (0,1):
        panel('Follow LED',(9.63+i*2.38,-14.88+i*1.9,150.86),1.21,2.94,.58,.45,m['black'],.2,(.54,-.85,.03))
    panel('Rear mark',(0,17.63,153.11),2.49,6.35,1.11,.4,m['black'],.16,B)
    span_panel('Pan extension',(8.32,0,157.07),(36.27,0,157.17),13.69,18.84,6.81,m['gun'],2.48)
    disc('Fold barrel',(36.27,0,163.42),8.84,21.28,m['gun'],F,1.38,128)
    disc('Shoulder',(32.45,1.41,164.01),8.67,14.79,m['gun'],F,1.51,112)
    disc('Front cap',(36.27,-10.68,163.42),7.11,1.45,m['button'],F,.66,128)
    ring('Turn witness',(36.27,-11.39,163.42),6.69,5.81,.14,m['gun'],F,.061,104)
    disc('Rear cap',(36.27,10.68,163.42),7.11,1.48,m['edge'],B,.66,128)
    end()
    group('Tilt arm',(36.27,0,163.42),Matrix.Rotation(radians(23.07),3,'Y'))
    panel('Swept arm',(0,0,37.61),15.24,83.55,5.77,17.73,m['gun'],2.84,steps=16)
    panel('Inlaid collar',(0,-8.51,14.73),6.72,13,1.12,1.12,m['dark'],.47)
    panel('Sliding lock',(0,-8.94,14.51),6.2,11.87,.77,.56,m['gun'],.24)
    disc('Detent',(0,-8.86,49.08),1.07,.38,m['alloy'],F,.16,64)
    for x in (-1,1):
        panel('Arm edge',(x*7.45,0,38.72),9.36,58.51,2.34,.53,m['gun'],.25,(x,0,0))
    group('Tilt joint',(0,0,76.85))
    disc('Pivot',(0,0,0),15.93,13.61,m['gun'],R,3.33,172)
    disc('Motor',(-10.42,0,0),16.04,8.44,m['gun'],L,.97,144)
    disc('Tilt rim',(-14.9,0,0),14.92,1.17,m['edge'],L,.51,144)
    disc('Outer cover',(6.47,0,0),12.34,1.13,m['gun'],R,.51,112)
    ring('Bearing seam',(-6.23,0,0),16.18,14.81,.57,m['gap'],R,.18,128)
    end()
    end()


def roll_mount():
    group('Roll arm')
    group('Cantilever',(-10,-37,268), Matrix.Rotation(radians(29.88),3,'Z'))
    span_panel('Bridge',(0,0,0),(75.21,0,-27.78),15.7,16.85,7.78,m['dark'],2.51)
    span_panel('Arm crown',(6,8.24,-2.21),(63.1,8.24,-23.25),13.87,1.13,6.93,m['gun'],.52,B)
    panel('Arm lock',(44.07,8.92,-16.24),11.72,4.69,1.37,1.52,m['dark'],.71,B,20.23)
    end()
    group('Roll housing',(-10,-37,268))
    housing=disc('Rotor',(0,-1.05,0),17.42,23.84,m['gun'],B,2.68,168)
    usb_c(housing,(-17.47,-.71,0),L,90)
    disc('Pot cap',(0,10.46,0),15.53,1.91,m['gun'],B,.86,136)
    disc('Magnet ferrule',(0,-14.04,0),16.71,2.76,m['black'],edge=.54,count=152)
    ring('Identification ring',(0,-15.54,0),15.02,13.66,.63,m['edge'],edge=.24,count=136)
    disc('Mount plate',(0,-16.84,0),14.62,3.62,m['gun'],edge=.74,count=146)
    panel('Slide rail',(0,-20.47,0),11.7,76.4,4.85,4.74,m['edge'],1.6)
    panel('Phone seat',(0,-23.16,0),32.6,61.77,6.61,5.83,m['white'],1.66)
    for s in (-1,1):
        panel('Clamp rail',(0,-24.41,s*31.49),35.81,12.06,2.83,6.52,m['edge'],1.48)
        panel('Grip pad',(0,-29.28,s*35.31),39.38,7.05,3.43,13.18,m['rubber'],2.6)
        panel('Alloy jaw',(0,-33.18,s*36.67),39.43,6.51,3.24,8.78,m['clamp'],2.62)
        panel('Finger ledge',(0,-37.39,s*36.33),34.01,3.68,1.83,1.23,m['clamp'],.56)
    panel('Sensor foot',(0,-26,-44.71),17.25,20.09,3.33,12.19,m['dark'],2.49)
    panel('Tracker',(0,-28.44,-59.01),38.2,15.09,5.4,14.61,m['gun'],2.78,steps=16)
    panel('Tracker surround',(0,-35.27,-59.01),36.21,13.58,4.71,1.39,m['black'],.66)
    panel('Diffuser',(-7.19,-36.02,-59.01),19.78,10.69,2.68,1.31,m['light'],.55)
    disc('AI camera',(9.66,-36.27,-59.01),5.47,1.16,m['black'],edge=.48,count=112)
    ring('Camera seal',(9.66,-36.69,-59.01),4.5,3.72,.36,m['edge'],edge=.154,count=92)
    optic('Vision element',(9.66,-36.83,-59.01),3.85,.95,m['tracking'],count=96,steps=18)
    for z in (-56.64,-61.47):
        disc('Control',(19.03,-28.1,z),1.64,.77,m['dark'],R,.33,48)
    end()
    end()


def display_phone():
    group('Illustrative landscape phone',(-10,-67.54,268))
    shell=panel('Handset rim',zero,147.5,71.07,13.52,8.54,m['clamp'],1.76,steps=23,bevel=8)
    usb_c(shell,(73.75,0,0),R,90)
    for p in shell.data.polygons:
        if abs(p.normal.x)>.99999:
            p.use_smooth=False
    panel('Back glass',(0,4.13,0),145.86,69.42,12.77,.61,m['white'],.285,B,steps=22)
    for s in (-1,1):
        for i in range(5):
            disc('Speaker',(73.76,0,s*(9.16+2.19*i)),.62,.076,m['gap'],R,.025,32)
        for t in (-1,1):
            panel('Antenna break',(s*57.3,0,t*35.51),1.07,5.88,.2,.08,m['white'],.034,(0,0,t))
    for x,w in [(-51.1,10.18),(-37.4,10.18),(49.28,15.01)]:
        panel('Volume and power',(x,0,-35.73),w,2.85,1.34,.94,m['edge'],.41,D)
    panel('Camera bump',(-49.1,5.32,-10.56),37.47,37.47,9.37,2.15,m['clamp'],1,B,steps=18)
    for dx,dz in [(-8.37,-8.36),(7.33,0),(-8.37,8.37)]:
        pos=(-49.1+dx,6.91,-10.56+dz)
        disc('Phone objective',pos,7.43,1.83,m['edge'],B,.53,82)
        disc('Phone iris',(pos[0],7.76,pos[2]),6.26,.33,m['glass'],B,.16,76)
        optic('Phone camera',(pos[0],7.91,pos[2]),4.49,.51,m['tracking'],B,80,13)
    disc('Flash',(-42,6.57,.4),3.22,.57,m['light'],B)
    panel('Display seal',(0,-4.23,0),146.21,69.85,13.12,.41,m['rubber'],.18,steps=18)
    panel('OLED cover',(0,-4.44,0),145.84,69.51,12.97,.54,m['glass'],.24,steps=23)
    screen=paint('Phone viewfinder','ffffff',.203,.082,display='court',glow=.24,coat=.37)
    face('Landscape preview',(0,-4.73,0),118.53,66.71,.91,screen)
    disc('Front camera',(-65.34,-4.731,0),1.93,.052,m['iris'],count=48)
    optic('Selfie lens',(-65.34,-4.764,0),1.11,.067,m['tracking'],count=48,steps=8)
    end()


def model(variant):
    m['button']=paint('OM brushed cap','b7ad9f',.315,.4,.23)
    m['gun']=paint('OM graphite','76787d',.44,.25,.32)
    m['dark']=paint('OM tilt motor','51535a',.38,.32,.24)
    m['clamp']=paint('OM ceramic grey','cbcccd',.29,.55)
    m['light']=paint('OM diffuser','fff5e8',.39,.035,.19,glow=.18)
    m['tracking']=paint('OM tracking optics','ffffff',.097,.35,display='optic',coat=.42)
    handset_grip()
    frame_tap()
    motor_link()
    roll_mount()
    display_phone()
