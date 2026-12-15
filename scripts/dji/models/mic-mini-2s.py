"""Mic Mini 2S in the two-transmitter set, without the optional cable or fur."""


def pearl_tx(side):
    group('Mini 2S transmitter',(side*34.24,0,31.09))
    n=(-side,0,0)
    shell=panel('Pearl case',(side*.51,0,.0495),27.39,27.879,6.18,12.48,m['pearl'],3.49,n,steps=20,bevel=10)
    panel('Face split',(-side*4.42,0,0),27.19,26.79,5.57,.42,m['frost'],.19,n,steps=17)
    panel('Front',(-side*4.79,0,0),27.06,26.7,5.62,3.94,m['pearl'],1.88,n,steps=20,bevel=10)
    logo((-side*6.77,0,0),13.61,m['cap'],n)
    for y in (-7.94,7.94):
        n=Vector((0,.068*y/7.94,.997685))
        c=Vector((0,y,13.963))
        recess(shell,panel('Windscreen pocket',c,3.69,1.94,.67,1.09,m['gap'],.18,n))
        panel('Windscreen socket',c-n*.31,3.61,1.86,.64,.64,m['frost'],.15,n)
        panel('Socket lining',c-n*.058,3.11,1.39,.51,.16,m['black'],.06,n)
    # Three staggered rows, as seen in the clip drawing on page 9.
    for i in range(-1,2):
        count=3 if i else 4
        for j in range(count):
            x,y = i*1.895, (j-(count-1)*.5)*2.155
            recess(shell,disc('Bored grille',(x,y,13.789),.727,1.79,m['gap'],T,0,28))
            lathe('Inlet lip',(x,y,13.989),[(.74,-.072),(.76,.004),(.7,.039),
                                         (.6,.021),(.53,-.071),(.53,-.48),(.687,-.5)],m['frost'],T,32)
            disc('Internal screen',(x,y,13.529),.62,.11,m['gap'],T,.026,32)
    # In the two wells the same unit is turned through 180 degrees.
    # Mount the recording and link lights tangent to the rounded corners.
    contact_pad((0,0,-13.89),True)
    for s in (-1,1):
        a=radians(24)
        n=Vector((0,-s*cos(a),sin(a)))
        c=Vector((0,-s*7.515,7.814))+n*6.18
        recess(shell,panel('Lens rebate',c,3.94,1.92,.92,1.13,m['gap'],.19,n))
        panel('Status mount',c-n*.26,3.85,1.83,.89,.574,m['frost'],.18,n)
        panel('Status light',c-n*.034,3.12,1.34,.65,.18,
              m['txled'] if side==s else m['cap'],.077,n)
    for p in shell.data.polygons:
        if p.normal.z>.99999:
            p.use_smooth=False
    n=(0,-side,0)
    for z in (3.64,-4.11):
        panel('Key joint',(0,-side*13.62,z),3.8,7.01,1.88,.47,m['frost'],.22,n)
        panel('Key',(0,-side*13.913,z),3.32,6.53,1.65,.55,m['pearl'],.26,n)
    panel('Orange insert',(0,-side*14.226,3.64),1.51,4.68,.71,.126,m['orange'],.05,n)
    for v in (-.61,.61):
        ring('Link icon',(0,-side*14.19,-4.11+v),.87,.59,.069,m['cap'],n,count=48)
    n=(0,side,0)
    disc('Switch inset',(0,side*13.64,1.04),3.54,.49,m['frost'],n,.22,88)
    disc('Multifunction switch',(0,side*13.91,1.04),3.12,.61,m['pearl'],n,.29,88)
    ring('Record ring',(0,side*14.24,1.04),2.35,1.82,.098,m['orange'],n,count=76)
    end()
    mic_clip(side,34.24,13.52,m['frost'])


def slim_rx():
    group('Mini receiver',(0,0,32.1))
    body=panel('Receiver unibody',(-1.34,2.75,.01),43.82,29.02,2.63,10.34,m['mini'],1.09,steps=18)
    # The manual shows the jack and linking key on the short side. USB-C is
    # under the receiver, in line with the adapter and four charging pads.
    usb_c(body,(-13.26,2.75,-14.5),D)
    contact_pad((11.62,2.75,-14.5),False)
    recess(body,panel('Adapter slot',(-.75,2.75,-14.37),11.5,11.89,.77,1.23,m['gap'],.21,D))
    panel('Adapter bed',(-.75,2.75,-13.92),11.36,10.23,.53,.58,m['graphite'],.134,D)
    panel('Alignment key',(-.75,1.93,-14.31),1.85,1.96,.39,.29,m['black'],.09,D)
    for x in (-2.59,1.09):
        for y in (-.44,3.8,5.97):
            ring('Adapter guide',(x,y,-14.23),.7,.44,.14,m['black'],D,.04,40)
            disc('Adapter terminal',(x,y,-14.27),.455,.18,m['gold'],D,.055,42)
    recess(body,disc('Audio opening',(-22.64,2.75,5.27),3.7,4.76,m['gap'],L,.19,96))
    ring('Audio insert',(-21.61,2.75,5.27),3.654,1.76,2.92,m['black'],L,.13,96)
    ring('Audio collar',(-22.78,2.75,5.27),2.94,1.76,.76,m['edge'],L,.16,96)
    disc('Jack well',(-20.36,2.75,5.27),1.81,.34,m['gap'],L,.06,80)
    recess(body,panel('Pairing opening',(-23.22,2.75,-5.21),3.86,7.02,1.88,1.17,m['gap'],.19,L))
    panel('Pairing rim',(-22.93,2.75,-5.21),3.77,6.91,1.82,.72,m['black'],.21,L)
    panel('Pairing key',(-23.14,2.75,-5.21),3.28,6.38,1.62,.36,m['mini'],.14,L)
    for z in (-4.52,-5.9):
        ring('Pairing symbol',(-23.32,2.75,z),1.04,.76,.059,m['grey'],L,.015,42)
    recess(body,disc('Gain clearance',(20.14,2.75,8.67),6.438,3.83,m['gap'],R,.08,112))
    disc('Dial spindle',(18.44,2.75,8.67),3.97,1.42,m['alloy'],R,.18,92)
    for p in body.data.polygons:
        if max(abs(p.normal.x),abs(p.normal.z))>.99999:
            p.use_smooth=False
    group('Manual gain',(20.715,2.75,8.67))
    gain_dial(zero,5.59,4.72,R,False)
    disc('Dial pad',(2.32,0,0),4,.1,m['black'],R,.042,80)
    panel('Index',(2.39,0,4.53),.43,1.17,.21,.09,m['grey'],.04,R)
    for i in range(-2,3):
        a=radians(52*i)
        lettering(str(i),(2.397,-2.86*sin(a),2.86*cos(a)),1.45 if i<0 else (.39 if i==1 else .76),
                  1.11,m['grey'],R,52*i)
    end()
    panel('Antenna cap',(-2.56,2.75,14.51),39.97,8.85,1.42,.49,m['mini'],.19,T)
    lettering('MIC RX',(-14.08,2.76,14.769),9.18,2.12,m['grey'],T)
    ring('RX indicator rim',(-5.65,2.76,14.744),.98,.73,.14,m['black'],T,.041,62)
    disc('RX indicator',(-5.65,2.76,14.772),.73,.133,m['txled'],T,.061,62)
    panel('Spring seat',(0,-4.37,1.19),14.3,18.69,1.64,4.36,m['graphite'],.49)
    for s in (-1,1):
        panel('Clip hinge',(s*5.46,-6.69,1.29),2.42,17.27,1.15,2.36,m['black'],.46)
    disc('Clip axle',(0,-6.87,7.68),.94,14.23,m['edge'],R,.21,56)
    panel('Camera clip',(0,-8.76,1.89),18.87,22.74,1.91,2.91,m['mini'],.73)
    lettering('DJI Mic Mini 2S',(0,-10.24,9.8),15.13,1.75,m['edge'])
    lettering('Receiver',(0,-10.24,7.17),9.41,1.15,m['edge'])
    logo((0,7.94,0),14.08,m['white'],B)
    for i in range(4):
        x=-17.1+i*2.83
        panel('Level marker',(x,7.96,8.31),1.31,3.36,.63,.24,m['black'],.1,B)
        panel('LED',(x,8.083,8.31),.74,2.64,.37,.06,m['orange' if i<2 else 'black'],.021,B)
        lettering(str(i+1),(x,7.942,5.49),.46 if not i else .82,1.21,m['grey'],B)
    panel('Side key',(20.55,2.76,-3.21),4.35,7.53,2.11,1.21,m['black'],.5,R)
    panel('Key insert',(21.03,2.76,-3.21),3.62,6.67,1.77,.69,m['mini'],.32,R)
    end()


def model(variant):
    sound_case(48.51,36.05,19.31,109,'9c9b98',((34.24,0,17.2),(11.62,2.75,17.6)))
    m['pearl']=paint('Mini pearl TX','ececeb',.39,.02,.17,coat=.14)
    m['frost']=paint('Clip pearl grey','b3b5b9',.54,.06,.16)
    m['mini']=paint('Mini compact receiver','454547',.43,.24,.23)
    for side in (-1,1):
        pearl_tx(side)
    slim_rx()
