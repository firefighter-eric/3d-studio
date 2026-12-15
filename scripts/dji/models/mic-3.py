"""DJI Mic 3 dual-transmitter kit with the digital receiver facing up."""


def transmitter(side):
    group('Transmitter '+str(side),(35.1*side,0,31.18))
    face_axis=(-side,0,0)
    group('Capsule',zero,frame(face_axis))
    panel('Satin TX body',(0,0,-1.02),28.77,28.34,6.82,10.78,m['tx'],3.51,T,steps=18,bevel=9)
    panel('Perimeter gap',(0,0,2.37),28.49,28.13,6.7,.31,m['gap'],.14,T,steps=16)
    panel('Front shield',(0,0,3.57),28.38,28.02,6.61,5.56,m['tx'],2.72,T,steps=19,bevel=10)
    panel('Face',(0,0,6.28),22.23,22.14,4.18,.44,m['face'],.217,T)
    logo((0,0,6.517),13.31,m['white'],T)
    end()
    # The vents sit on the very narrow upper and front edges of the shell.
    panel('Wind screen',(-.33*side,1.39,14.03),6.26,11.9,1.95,.49,m['black'],.21,T)
    for j in range(-6,7):
        for i in range(-3,4):
            x,y=(i+.5*(j%2))*.76,j*.77
            if abs(y)>4.54 and abs(x)>1.88:
                continue
            disc('Acoustic mesh',(-.33*side+x,1.36+y,14.294),.254,.078,m['edge'],T,0,12)
            disc('Port',(-.33*side+x,1.36+y,14.338),.173,.021,m['gap'],T,0,12)
    panel('Record LED rim',(0,-7.16,14.05),4.07,1.62,.8,.48,m['black'],.14,T)
    panel('Recording LED',(0,-7.16,14.28),3.49,1.18,.58,.1,m['glass'],.04,T)
    panel('Connection LED rim',(0,-14.22,10.33),3.87,1.88,.9,.37,m['black'],.15)
    panel('Link light',(0,-14.39,10.33),3.13,1.22,.61,.14,m['txled' if side>0 else 'led'],.06)
    for j,z in enumerate([3.83,-4.73]):
        panel('Seal',(0,-14.29,z),3.72,6.95,1.85,.29,m['gap'])
        panel('Switch',(0,-14.5,z),3.39,6.57,1.63,.76,m['graphite'],.31)
        if side>0 and j==0:
            panel('Power key',(0,-14.92,z),1.47,4.49,.71,.23,m['orange'],.101)
        elif side>0:
            for v in (-.69,.69):
                ring('Link symbol',(0,-14.93,z+v),.88,.64,.063,m['white'],count=32)
        else:
            disc('REC',(0,-14.93,z),.93,.078,m['red'],count=32)
    end()
    mic_clip(side,35.1,12.86,m['graphite'])


def receiver():
    group('Mic 3 receiver',(0,0,30))
    body=panel('Receiver chassis',(0,1.64,0),53.85,28.69,4.41,14.55,m['tx'],1.93,steps=19,bevel=9)
    panel('Top seam',(0,1.64,13.29),53.68,14.41,3.86,.31,m['gap'],.11,T)
    panel('Fascia',(0,1.64,13.69),53.55,14.33,3.83,1.16,m['tx'],.52,T)
    panel('OLED border',(-6.61,1.64,14.24),37.26,12.32,3.52,.47,m['alloy'],.2,T)
    panel('OLED glass',(-6.61,1.64,14.44),36.51,11.86,3.01,.33,m['glass'],.14,T)
    screen=paint('Mic 3 receiver OLED','ffffff',.183,.11,display='audio',glow=.46)
    face('Stereo metering',(-6.61,1.64,14.63),30.41,9.88,.69,screen,T)
    gain_dial((18.86,1.64,14.48),6.73,2.31,T,True)
    for z,label in [(5.97,'OUT'),(-5.56,'PH')]:
        recess(body,disc('3.5 jack',(26,1.64,z),4.12,5.62,m['gap'],R,.36))
        disc('Seat',(24.68,1.64,z),4.078,2.87,m['black'],R,edge=.37)
        ring('Audio socket',(26.4,1.64,z),2.87,1.75,.81,m['alloy'],R,.21,80)
        disc('Insulator',(26.13,1.64,z),1.73,.046,m['gap'],R,0,44)
        lettering(label,(26.948,-3.27,z),4.68,1.27,m['white'],R,90)
    usb_c(body,(-26.925,1.66,3.28),L)
    for p in body.data.polygons:
        if abs(p.normal.x)>.99999:
            p.use_smooth=False
    logo((0,8.947,1.84),14,m['white'],B)
    panel('Cold shoe base',(0,-6.73,1.29),18.1,22.48,2.51,3.32,m['graphite'],1.26)
    panel('Spring clip',(0,-9.65,1.34),18.69,22.03,1.93,2.7,m['tx'],.8)
    logo((-5.21,-11.026,8.35),5.69,m['black'])
    lettering('DJI Mic 3',(2.69,-11.026,9.11),8.32,1.54,m['black'])
    lettering('Receiver',(2.69,-11.026,7.12),8.32,1.31,m['black'])
    end()


def model(variant):
    sound_case(55.24,37.14,18.57,108.5,'a2a2a2')
    m['tx']=paint('Mic 3 titanium','606063',.39,.39,.27)
    m['face']=paint('Mic 3 charcoal','333538',.43,.14,.49)
    for s in (-1,1):
        transmitter(s)
    receiver()
