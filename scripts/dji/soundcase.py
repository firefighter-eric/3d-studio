"""Machined clamshell case shared by the two 106.3 mm DJI charging sets.
The 42.5 mm dimension is the front-to-back span when closed.
"""


def magnet_badge(x):
    group('Clip magnet', (x,-17.05,4.26))
    panel('Backing',zero,15.77,15.77,3.68,4.17,m['rubber'],.62,D)
    panel('Magnet face',(0,0,-2.04),14.77,14.77,3.08,.56,m['cap'],.21,D)
    # Clip the engraved diagonal lines to the actual rounded face.
    for k in range(-18,19):
        offset = k*.72
        run = min(7.03-abs(offset)*.5, sqrt(max(0,8.88**2*.5-offset**2*.25)))
        if run > .1:
            span_panel('Brushed striation',(offset/2-run,-offset/2-run,-2.33),
                       (offset/2+run,-offset/2+run,-2.33),.24,.044,.117,m['graphite'],.018,D)
    # Lid opens around -X, so its outside bottom reads upright from the front.
    logo((0,0,-2.398),10.62,m['white'],D)
    end()


def sound_lid(opening):
    group('Open lid', (0,21.25,32.11), Matrix.Rotation(radians(-opening),3,'X'))
    cap = panel('Lid shell',(0,-21.25,13.47),106.3,42.5,8,27.18,m['case'],1.96,T,steps=21,bevel=8,back_edge=.53)
    recess(cap,panel('Liner recess',(0,-21.25,11.73),104.44,40.64,7.4,25.44,m['gap'],1.44,D,steps=16))
    liner = panel('Moulded liner',(0,-21.25,12.43),104.09,40.35,7.11,24.81,m['graphite'],.77,D,steps=18)
    recess(liner,panel('Equipment cavity',(0,-21.25,7.27),99.7,27.51,4.24,18.71,m['gap'],1.85,D,steps=15))
    # Deep shoulders clear each transmitter. Pads and shallow mouldings
    # sit inside the same cavity, not on the plane of the opening.
    for s in (-1,1):
        recess(liner,panel('Relief at TX',(s*33.6,-21.25,7.54),12.5,34.61,2.21,18.76,m['gap'],1.58,D))
        panel('End stop',(s*23.42,-20.94,11.17),5.83,15.2,2.78,12.31,m['rubber'],1.68,D)
        panel('Magnet socket',(s*8.81,-17.05,10.02),17.21,17.18,3.61,13.87,m['black'],1.42,D)
        magnet_badge(s*8.81)
        panel('Stop',(s*46.2,-23.91,15.31),6.82,15.21,2.47,2.91,m['black'],.71,D)
    for body in (liner,cap):
        recess(body,panel('Latch clearance',(0,-41.48,3.36),31.65,11.79,1.04,12.16,m['gap'],.45,D))
        for p in body.data.polygons:
            if abs(p.normal.y)>.99999 or abs(p.normal.z)>.99999:
                p.use_smooth=False
    panel('Latch block',(0,-39.77,5.29),30.78,4.84,.73,7.66,m['rubber'],.42,D)
    panel('Steel catch',(0,-38.8,1.68),31.11,3.74,.41,1.24,m['case'],.36,D)
    panel('Spring keeper',(0,-36.81,2.09),21.23,3.56,.61,2.6,m['black'],.49,D)
    logo((0,-21.25,27.087),29.46,m['graphite'],T)
    end()
    for s in (-1,1):
        disc('Hinge barrel',(s*21,20.64,32.08),2.04,37.5,m['black'],R,.41,76)
        disc('Hinge axis',(s*39.83,20.64,32.08),1.47,1.31,m['edge'],R,.19,72)
        for x in (8,25,37):
            ring('Pin bearing',(s*x,20.64,32.08),2.29,1.77,3.1,m['cap'],R,.14,48)
    disc('Hinge tube',(0,20.64,32.08),1.84,5.55,m['cap'],R,.19)


def dock_pins(at,tx):
    # The well floor is at 15.445. The contact faces meet the corresponding
    # device at its own seating height. Spacing is estimated from the manual.
    x,y,z=at
    group('Cradle pins',(x,y,15.424))
    h=z-15.424
    panel('Spring block',(0,0,(h-.47)*.5),4.77,6.87 if tx else 4.96,.82,
          h-.47,m['rubber'],.18,T,steps=7,bevel=3)
    for u in (-1.05,1.05):
        for v in ((-2.16,0,2.16) if tx else (-1.05,1.05)):
            disc('Plunger',(u,v,h-.464),.68,.39,m['edge'],T,.069,32)
            disc('Contact',(u,v,h-.254),.432,.295,m['gold'],T,.123,32)
    end()


def contact_pad(at,tx):
    group('Charging terminals',at)
    panel('Contact carrier',zero,4.59,6.59 if tx else 4.59,.79,.177,m['black'],
          .047,D,steps=9,bevel=3)
    for u in (-1.05,1.05):
        for v in ((-2.16,0,2.16) if tx else (-1.05,1.05)):
            disc('Charging pad',(u,v,-.073),.734,.098,m['gold'],D,.031,42)
    end()


def sound_case(rx_width, tx_center, pocket_width, opening, color, terminals=None):
    m['case']=paint('Bead blasted case',color,.465,.38,.24)
    m['cap']=paint('Accessory satin','acacaf',.37,.62,.17)
    m['graphite']=paint('Mic liner','333337',.47,.135,.31)
    m['orange']=paint('DJI signal orange','ef8540',.32,.11)
    m['led']=paint('White battery lights','f5fcff',.22,glow=1.6)
    m['txled']=paint('Mic link green','21f457',.21,glow=.94)
    group('Charging cradle')
    case = panel('Case base',(0,0,16.16),106.30,42.50,8.03,31.98,m['case'],.59,T,steps=20,bevel=8,back_edge=2.12)
    recess(case,panel('Tray bay',(0,0,18.73),103.91,40.1,7.21,32.5,m['gap'],.78,T,steps=17))
    recess(case,panel('Latch well',(0,-20.9,30),31.93,8,2.16,21,m['gap'],.67))
    usb_c(case,(0,21.25,11.22),B,inset=2.82)
    panel('Snap pocket',(0,-19.07,26),31.91,12.71,1.62,3.92,m['gap'],.53)
    panel('Front catch',(0,-20.21,28.84),31.14,17.95,2.01,2.74,m['case'],.62)
    panel('Thumb recess',(0,-21.54,25.5),21.48,2.33,1.14,.41,m['graphite'],.19)
    panel('Thumb bar',(0,-21.81,25.7),20.91,2.01,.98,.87,m['case'],.43)
    for i in range(4):
        x=i*6.12-9.18
        disc('LED sleeve',(x,-21.238,11.21),.91,.09,m['black'],F,.034,44)
        disc('Charge LED',(x,-21.276,11.21),.618,.097,m['led'],F,.04,48)
    tray=panel('Precision insert',(0,0,18.26),103.72,39.93,7.18,29.89,m['graphite'],.53,T,steps=18)
    recess(tray,panel('USB clearance',(0,19.41,11.22),9.36,3.65,1.72,4.66,m['gap'],.09,B))
    for x,w,h in [(-tx_center,pocket_width,30.82),(tx_center,pocket_width,30.82),(0,rx_width,23.58)]:
        recess(tray,panel('Seat',(x,0,25.01),w,h,min(4.44,w*.19),20,m['gap'],1.43,T,steps=11))
        panel('Recess floor',(x,0,15.19),w-.87,h-.9,min(4.47,w*.19),.51,m['gap'],.23,T)
        if terminals is None:
            for i in (-1,0,1):
                disc('Contact',(x+i*1.88,0,15.81),.62,.92,m['gold'],T,.16,32)
        else:
            px,py,pz=terminals[0 if x else 1]
            dock_pins((px if x>=0 else -px,py,pz),bool(x))
    if terminals:
        recess(tray,panel('Relief at receiver clip',(0,-11.72,27.1),20.71,4.13,1.16,
                           16.33,m['gap'],.93,T,steps=7))
    for body in (case,tray):
        for p in body.data.polygons:
            if max(abs(v) for v in p.normal)>.99999:
                p.use_smooth=False
    for s in (-1,1):
        panel('Foot',(s*43.95,0,.192),4.58,30.86,2.2,.385,m['rubber'],.17,D)
    panel('Label recess',(0,0,.15),68.4,29.3,2.18,.21,m['alloy'],.097,D)
    lettering('DJI',(0,-3.4,.026),10,3.86,m['grey'],D)
    lettering('CHARGING CASE',(0,4,.026),24.6,1.74,m['grey'],D)
    end()
    sound_lid(opening)


def mic_clip(side, center, thick, mat):
    group('Magnetic lapel clip',(side*center,0,30.76))
    n = (side,0,0)
    panel('Backing plate',(side*(thick/2-.07),0,0),23.53,22.74,4.12,1.42,m['rubber'],.6,n)
    panel('Magnetic pad',(side*(thick/2+1.24),0,0),20.16,20.31,4.29,2.16,m['black'],.82,n)
    panel('Spring',(side*(thick/2+2.47),0,.01),20.44,24.76,3.07,1.51,mat,.46,n,steps=14)
    logo((side*(thick/2+3.24),0,0),9.5,m['black'],n)
    for z in (-8.99,8.99):
        for i in range(2):
            panel('Grip rib',(side*(thick/2+3.33),0,z+i*.65),9,.41,.2,.33,mat,.155,n,steps=4)
    disc('Pivot rod',(side*(thick/2+1.71),0,7.46),.83,21.89,m['edge'],F,.09,42)
    disc('Spring pin',(side*(thick/2+1.71),-10.92,7.46),.54,.19,m['black'],F,.06,36)
    end()


def gain_dial(at,radius,depth,axis,orange):
    group('Knurled dial',at,frame(axis))
    disc('Lower bearing',(0,0,-depth*.42),radius+.73,.67,m['alloy'],T,.23,112)
    # Alternating lands are machined into the hub, not floating ribs.
    profile=[(radius-.32,-depth/2),(radius,-depth/2+.27),(radius,depth/2-.35),
             (radius-.26,depth/2-.09),(radius-.91,depth/2),(radius-1.33,depth/2),(radius-1.33,-depth/2)]
    count=288
    lathe('Knurled black wheel',zero,profile,m['alloy'],T,count,
          mod=[[(-.16 if j%4<2 else 0) if k in (1,2) else 0 for j in range(count)] for k in range(len(profile))])
    disc('Finger pad',(0,0,depth/2-.21),radius-.89,.43,m['graphite'],T,.14,104)
    if orange:
        ring('Wheel accent',(0,0,depth/2),radius-.79,radius-1.16,.07,m['orange'],T,count=128)
    end()
