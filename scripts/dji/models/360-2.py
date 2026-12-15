"""Osmo 360 II. Dual spherical windows, magnetic mounting shoe and rear guard latches."""


def fisheye(axis, coating):
    group('Touch side lens' if axis == F else 'Reverse lens', (0, 0, 21.08),
          Matrix.Rotation(0 if axis == F else pi, 3, 'Z'))
    disc('Protective seat', (0,-11.56,0), 17.24, 1.02, m['rubber'], edge=.28, count=192)
    ring('Graphite detent', (0,-12.03,0), 16.83, 15.58, .59, m['black'], edge=.16, count=192)
    path = [(15.56,12.22),(15.63,12.3),(15.57,12.65),(15.43,12.79),(15.18,12.86),
            (13.08,13.11),(12.83,13.19),(12.6,13.13),(12.45,12.76),(12.4,12.08)]
    relief = [-.18*max(0, cos(tau*12*j/288))**3 for j in range(288)]
    lathe('Scalloped replaceable glass bezel', zero, path, m['bezel'], count=288,
          mod=[relief if i < 4 else [0]*288 for i in range(len(path))])
    ring('Inner blackout', (0,-12.8,0), 12.76, 12.26, .56, m['iris'], count=192)
    optic('Ultra wide front element', (0,-12.91,0), 12.52, 5.24, coating, count=256, steps=54)
    panel('Alignment notch', (0,-11.68,-17.39), 3.52, 1.3, .42, .64, m['gap'])
    end()


def shoe(shell):
    group('Magnetic shoe')
    recess(shell, panel('Shoe pocket',(0,0,-40.32),46.79,15.79,2.21,4.72,m['gap'],axis=D))
    sole=panel('Magnetic landing surface',(0,0,-39.13),46.42,15.51,2.11,2.63,
               m['alloy'],.41,D,steps=14,bevel=6)
    for part in (sole,shell):
        recess(part,disc('Bore',(0,0,-38.06),3.25,6.65,m['gap'],D,0,96))
    jack((0,0,-40.42),D,5.34,3.98)
    for side in (-1,1):
        # In the underside drawing each slot has an open outer half.
        # The smaller inner wall supports a short trapezoid at mid-height.
        x=18.14*side
        recess(sole,panel('Latch channel',(x,0,-39.96),8.11,11.53,.89,3.08,
                          m['gap'],.17,D,steps=10))
        panel('Recess floor',(x,0,-38.47),8.02,11.46,.83,.34,m['gap'],.134,D)
        panel('Inner return',(x-3.29*side,0,-39.25),1.82,11.07,.55,1.98,
              m['black'],.16,D)
        panel('Catch seat',(x-2.53*side,0,-39.05),3.18,10.94,.48,1.66,
              m['alloy'],.16,D)
        rows=[]
        for z,w,h,offset in [(-40.36,1.79,4.05,1.39),(-40.32,2.06,4.54,1.37),
                 (-40.17,2.32,4.91,1.32),(-39.78,2.32,4.99,1.32),
                 (-39.66,2.19,4.93,1.43),(-39.49,1.49,4.69,1.71),
                 (-39.12,1.23,4.69,1.81),(-38.76,1.47,4.97,1.78)]:
            rows.append([(x-offset*side+u,y*(1-.125*side*u),z)
                         for u,y in outline(w,h,.24,8)])
        sections('Stepped latch lip',rows,m['edge'])
        # Return the rim down the channel. The cavity remains open.
        rows=[]
        for w,h,r,z in [(8.44,11.82,.98,-40.28),(8.41,11.81,.97,-40.41),
                 (8.31,11.72,.92,-40.464),(8.07,11.48,.86,-40.464),
                 (7.86,11.27,.78,-40.38),(7.76,11.17,.73,-40.21),
                 (7.72,11.13,.72,-38.54),(8.16,11.55,.85,-38.54)]:
            rows.append([(x+u,-v,z) for u,v in outline(w,h,r,10)])
        mesh('Recess rim',sum(rows,[]),strips(len(rows),44,True),m['black'])
        for y in (-4.05,4.05):
            c=(6*side,y,-40.43)
            recess(sole,disc('Contact well',c,1.21,1.84,m['gap'],D,.097,63))
            disc('Socket',(6*side,y,-39.95),1.19,1.06,m['black'],D,.11,62)
            ring('Contact seal',(6*side,y,-40.38),1.15,.87,.17,m['rubber'],D,.066,68)
            disc('Charge pin',(6*side,y,-40.396),.83,.228,m['gold'],D,.038,73)
    for p in sole.data.polygons:
        if abs(p.normal.z)>.99999:
            p.use_smooth=False
    end()


def model(variant):
    magnesium = paint('360 magnesium grey','616062',.47,.23,.74)
    coating = paint('Dual fish eye AR','ffffff',.113,.19,display='optic',coat=.47)
    oled = paint('2 inch panorama','ffffff',.19,.05,display='desert',glow=.27,coat=.3)
    m['bezel'] = paint('Graphite rim','484749',.42,.39,.32)
    key = paint('Tactile membrane','4c4c4e',.55,.13,.22)
    ink = paint('Dark red shutter','af2231',.45,.22)
    shell = panel('Monocoque', zero,59.7,81,10,23.22,magnesium,4.88,steps=26,bevel=12)
    # Split line lies just ahead of the removable back. The rear lid is slightly inset.
    panel('Rear cap seal',(0,7.22,0),59.61,80.92,10,.33,m['rubber'],.06,steps=22)
    panel('Rear cap lip',(0,7.54,0),59.5,80.82,10,.41,magnesium,.29,steps=22)
    fisheye(F,coating)
    fisheye(B,coating)
    group('Touch panel')
    panel('Display weather seal',(0,-11.34,-18.1),52.68,39.96,5.4,1.12,m['rubber'],.38,steps=18)
    panel('Button membrane',(0,-11.67,-18.05),52.13,39.59,5.25,.74,key,.23,steps=20)
    levels = [(-11.34,0),(-11.98,0),(-12.07,.055),(-12.12,.14)]
    rows = []
    for y,d in levels:
        row = [(x,y,z-13.27) for x,z in outline(52.12-2*d,30.07-2*d,4.12-d,18)[:38]]
        row += [(x,y,z-13.27) for x,z in outline(52.12-2*d,30.07-2*d,.31-d,18)[38:]]
        rows.append(row)
    sections('Asymmetric cover glass',rows,m['glass'])
    face('Live panorama',(0,-12.137,-13.23),44.23,24.99,.85,oled)
    ring('Record surround',(-12.24,-12.077,-32.99),2.65,1.92,.19,m['black'],edge=.07,count=88)
    ring('Record key',(-12.24,-12.18,-32.99),2.39,2.03,.106,ink,count=88)
    disc('Key centre',(-12.24,-12.08,-32.99),2.02,.19,key,edge=.07)
    panel('Function bevel',(12.23,-12.08,-32.99),4.68,4.68,.55,.19,m['alloy'],.08)
    panel('Function centre',(12.23,-12.185,-32.99),3.66,3.66,.25,.08,key,.032)
    panel('Front microphone',(0,-12.05,-32.99),1.29,2.33,.62,.19,m['gap'])
    for i in range(5):
        panel('Mesh',(0,-12.15,-33.57+i*.29),1.05,.072,.026,.036,m['alloy'],.01,steps=3,bevel=2)
    end()
    group('Rear accessory fittings')
    for side in (-1,1):
        for z,x in [(34,23.43),(3.42,26.0),(-34.25,23.23)]:
            angle = side*(29 if z>30 else -29 if z<0 else 0)
            recess(shell,panel('Protector pocket',(x*side,11.36,z),5.6,4.77,2.34,2,m['gap'],.23,B,angle))
            panel('Anchor insert',(x*side,10.82,z),5.45,4.65,2.29,.85,m['black'],.24,B,angle)
            ring('Retainer',(x*side,11.24,z),1.8,.97,.37,m['edge'],B,.12,64)
            disc('Screw head',(x*side,11.265,z),1.05,.16,m['gap'],B,.03,44)
            disc('Socket',(x*side,11.35,z),.66,.04,m['alloy'],B,0,6)
    disc('Pressure vent',(0,11.626,2.31),.86,.09,m['gap'],B)
    logo((0,11.644,-17),11.8,m['grey'],B)
    panel('Rear status port',(0,11.56,-30),14.72,6.73,2.12,.64,m['rubber'],.18,B)
    panel('Tinted window',(0,11.88,-30.4),13.5,4.16,1.34,.33,m['glass'],.12,B)
    panel('Pilot light',(0,12.06,-29.76),8.24,.77,.35,.06,m['green'],.023,B)
    panel('Rear mic',(0,11.59,-35.36),15.76,1.04,.48,.24,m['gap'],.06,B)
    for i in range(-15,16):
        panel('Audio grille',(i*.48,11.73,-35.36),.122,.96,.05,.115,magnesium,.023,B,steps=3,bevel=2)
    end()
    group('Port covers and controls')
    for side in (-1,1):
        axis = (side,0,0)
        width = 33.55 if side < 0 else 22.3
        h = -13.81 if side < 0 else -20.32
        panel('Lid gasket',(side*29.64,0,h),17.3,width,2.61,.65,m['gap'],.24,axis)
        panel('Battery' if side < 0 else 'USB-C',(side*29.75,0,h),16.82,width-.52,2.48,.64,magnesium,.25,axis)
        panel('Release track',(side*30.04,0,h+2),6.7,9.81,1.41,.25,m['black'],.12,axis)
        panel('Spring release',(side*30.17,0,h+1),6.25,7.21,1.25,.33,m['rubber'],.11,axis)
        for i in range(-3,4):
            panel('Finger grip',(side*30.30,0,h+1+i*.81),4.85,.36,.17,.34,m['alloy'],.1,axis,steps=5)
        panel('Audio strip',(0,side*6.51,40.24),16.85,1.79,.87,.45,m['gap'],.2,T)
        panel('Strip bridge',(0,side*6.51,40.44),15.98,.38,.17,.095,magnesium,.038,T)
        disc('Top mic',(side*17.35,0,40.46),.86,.08,m['gap'],T,.026,40)
    lettering('OSMO 360 II',(-29.87,0,17.75),22.68,3.66,m['black'],L,90,bold=True)
    for i in range(3):
        panel('Side speaker',(29.74,0,-5.48+i*2.19),5.73,1.41,.69,.37,m['gap'],.16,R)
    panel('Power kerf',(29.8,0,6.12),13.72,10.71,3.66,.38,m['black'],.15,R)
    panel('Power',(30.07,0,6.12),13.37,10.31,3.38,.8,key,.36,R)
    ring('Power mark',(30.478,0,6.12),2.02,1.65,.052,m['grey'],R,.015,72)
    panel('Power cut',(30.501,0,7.93),1.55,.9,.15,.042,key,.012,R)
    panel('Power stroke',(30.528,0,7.75),.4,2.45,.18,.035,m['grey'],.011,R)
    end()
    shoe(shell)
    for p in shell.data.polygons:
        if max(abs(v) for v in p.normal) > .99999:
            p.use_smooth=False
