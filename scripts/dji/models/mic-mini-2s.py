"""Mic Mini 2S in the two-transmitter set, without the optional cable or fur."""


def pearl_tx(side):
    group('Mini 2S transmitter',(side*34.24,0,31.09))
    n=(-side,0,0)
    shell=panel('Pearl case',(side*.52,0,0),28.58,28.04,6.18,12.48,m['pearl'],3.49,n,steps=20,bevel=10)
    panel('Face split',(-side*4.42,0,0),27.19,26.79,5.57,.42,m['frost'],.19,n,steps=17)
    panel('Front',(-side*4.79,0,0),27.06,26.7,5.62,3.94,m['pearl'],1.88,n,steps=20,bevel=10)
    logo((-side*6.78,0,0),13.61,m['cap'],n)
    for y in (-8.11,8.11):
        panel('Windscreen socket',(0,y,13.91),3.69,1.61,.67,.44,m['frost'],.18,T)
        panel('Socket lining',(0,y,14.08),3.22,1.28,.51,.14,m['black'],.06,T)
    for j in range(-2,3):
        for i in range(-1,2):
            x,y = i*2.04+.54*(j%2), j*1.93
            recess(shell,disc('Bored grille',(x,y,13.82),.727,1.79,m['gap'],T,0,28))
            lathe('Inlet lip',(x,y,14.02),[(.74,-.072),(.76,.004),(.7,.039),
                                         (.6,.021),(.53,-.071),(.53,-.48),(.687,-.5)],m['frost'],T,32)
            disc('Internal screen',(x,y,13.56),.62,.11,m['gap'],T,.026,32)
    for p in shell.data.polygons:
        if p.normal.z>.99999:
            p.use_smooth=False
    panel('Status mount',(0,-14.23,10.01),3.88,1.81,.88,.46,m['frost'],.22)
    panel('Status light',(0,-14.45,10.02),3.11,1.31,.65,.18,m['txled'] if side>0 else m['cap'],.077)
    if side>0:
        for z in (3.64,-4.11):
            panel('Key joint',(0,-14.22,z),3.8,7.01,1.88,.55,m['frost'],.24)
            panel('Key',(0,-14.51,z),3.32,6.53,1.65,.71,m['pearl'],.32)
        panel('Orange insert',(0,-14.88,3.64),1.51,4.68,.71,.12,m['orange'],.05)
        for v in (-.61,.61):
            ring('Link icon',(0,-14.9,-4.11+v),.87,.59,.069,m['cap'],count=48)
    else:
        disc('Switch inset',(0,-14.26,1.04),3.54,.49,m['frost'],edge=.22,count=88)
        disc('Multi function switch',(0,-14.56,1.04),3.12,.61,m['pearl'],edge=.29,count=88)
        ring('Record ring',(0,-14.89,1.04),2.35,1.82,.08,m['orange'],count=76)
    end()
    mic_clip(side,34.24,13.52,m['frost'])


def slim_rx():
    group('Mini receiver',(0,0,32.1))
    body=panel('Receiver unibody',(-1.34,2.75,0),43.82,29.61,2.63,10.34,m['mini'],1.09,steps=18)
    usb_c(body,(-23.25,2.75,-5),L,90)
    recess(body,disc('Audio opening',(-22.64,2.75,5.27),3.7,4.76,m['gap'],L,.19,74))
    disc('Audio insert',(-22.21,2.75,5.27),3.59,1.54,m['black'],L,.22,80)
    ring('Audio collar',(-22.78,2.75,5.27),2.94,1.76,.76,m['edge'],L,.16,80)
    for p in body.data.polygons:
        if abs(p.normal.x)>.99999:
            p.use_smooth=False
    group('Manual gain',(20.88,2.75,9.07))
    gain_dial(zero,5.59,4.72,R,False)
    disc('Dial pad',(2.32,0,0),4,.1,m['black'],R,.042,80)
    panel('Index',(2.39,0,2.81),.57,1.75,.28,.09,m['grey'],.04,R)
    for i in range(-2,3):
        a=radians(52*i)
        lettering(str(i),(2.42,-2.83*sin(a),2.83*cos(a)),.82,.91,m['grey'],R,52*i)
    end()
    panel('Antenna cap',(-1.48,2.75,14.56),41.48,8.85,1.42,.49,m['mini'],.19,T)
    lettering('MIC MINI',(-13.54,2.76,14.85),11.72,2.28,m['grey'],T)
    for i in (-1,1):
        panel('RX indicator',(-3.61,2.76+i,14.85),2.44,.96,.47,.13,m['txled'],.061,T)
        lettering(str(1 if i>0 else 2),(-.85,2.76+i,14.85),.46 if i>0 else .82,1.24,m['grey'],T)
    panel('Spring seat',(0,-4.37,1.19),14.3,18.69,1.64,4.36,m['graphite'],.49)
    panel('Camera clip',(0,-9.06,1.89),19.06,22.74,1.91,4.66,m['mini'],.91)
    lettering('DJI Mic Mini 2S',(0,-11.42,9.8),15.13,1.75,m['edge'])
    lettering('Receiver',(0,-11.42,7.17),9.41,1.15,m['edge'])
    logo((0,7.94,0),14.08,m['white'],B)
    for x in (-17.1,-14.28,-11.46):
        panel('Level marker',(x,7.96,8.31),1.31,3.36,.63,.24,m['black'],.1,B)
        panel('LED',(x,8.083,8.31),.74,2.64,.37,.06,m['txled'],.021,B)
    panel('Side key',(20.55,2.76,-3.21),4.35,7.53,2.11,1.21,m['black'],.5,R)
    panel('Key insert',(21.03,2.76,-3.21),3.62,6.67,1.77,.69,m['mini'],.32,R)
    for x in (-3.18,0,3.18):
        for y in (1.16,4.34):
            disc('Charging pad',(x,y,-14.8),.77,.11,m['gold'],D,.023,36)
    end()


def model(variant):
    sound_case(48.51,36.05,19.31,109,'9c9b98')
    m['pearl']=paint('Mini pearl TX','ececeb',.39,.02,.17,coat=.14)
    m['frost']=paint('Clip pearl grey','b3b5b9',.54,.06,.16)
    m['mini']=paint('Mini compact receiver','454547',.43,.24,.23)
    for side in (-1,1):
        pearl_tx(side)
    slim_rx()
