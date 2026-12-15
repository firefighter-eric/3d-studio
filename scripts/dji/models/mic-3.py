"""DJI Mic 3 dual-transmitter kit with the digital receiver facing up."""


def transmitter(side):
    group('Transmitter '+str(side),(35.1*side,0,31.18))
    # Horizontal part line at the base of the rounded cap. The radius
    # differs along the two axes. Keep the LED normal to the curved side.
    def section(z,d):
        return [(u,v+.285,z) for u,v in outline(11.98-5.62*d,28.2-13.64*d,4.16-1.87*d,18)]
    rounds=easing(17)
    lower=[section(-7.35-6.67*c,1-s) for s,c in rounds]
    lower.extend([section(6.46,0),section(6.57,.011),section(6.61,.034)])
    sections('Satin TX body',lower,m['tx'])
    sections('Cap joint',[section(6.56,.017),section(6.76,.017)],m['gap'])
    upper=[section(6.7,.032),section(6.74,.013),section(6.83,0)]
    upper.extend([section(7.35+6.82*s,1-c) for s,c in rounds])
    shell=sections('Curved transmitter cap',upper,m['tx'])
    face_axis=(-side,0,0)
    panel('Perimeter gap',(-side*5.52,.28,-1.33),25.87,23.51,5.71,1.24,
          m['gap'],.59,face_axis,steps=17)
    panel('Front shield',(-side*5.83,.28,-1.34),25.61,23.27,5.63,1.32,
          m['face'],.643,face_axis,steps=19,bevel=8)
    logo((-side*6.502,.28,-1.36),12.91,m['white'],face_axis)
    contact_pad((0,.285,-14.02),True)
    # The dark grille and the separate record lamp sit below the lip.
    recess(shell,panel('Grille well',(0,1.37,14.12),5.29,10.93,1.55,.99,m['gap'],.19,T))
    panel('Wind screen',(0,1.37,13.84),5.16,10.81,1.48,.55,m['black'],.13,T)
    for j in range(-6,7):
        for i in range(-3,4):
            x,y=(i+.5*(j%2))*.645,j*.754
            if abs(y)>4.24 and abs(x)>1.65:
                continue
            disc('Acoustic mesh',(x,1.36+y,14.119),.251,.058,m['edge'],T,0,14)
            disc('Port',(x,1.36+y,14.148),.156,.021,m['gap'],T,0,14)
    lamp=(0,-.104,.9946)
    recess(shell,panel('Record lamp seat',(0,-7.7,14.08),4.07,1.84,.87,1.1,m['gap'],.19,lamp))
    panel('Record LED rim',(0,-7.7,13.81),3.96,1.74,.85,.59,m['black'],.113,lamp)
    panel('Recording LED',(0,-7.73,14.074),3.35,1.27,.61,.134,m['glass'],.057,lamp)
    # The left window is the record lamp, the right is the link lamp.
    a=radians(25.87)
    n=Vector((0,-cos(a),sin(a)))
    c=Vector((0,-6.995,7.35))+n*6.82
    recess(shell,panel('LED counterbore',c,3.88,1.92,.934,1.36,m['gap'],.24,n))
    panel('Indicator rim',c-n*.31,3.83,1.86,.912,.69,m['black'],.191,n,steps=15)
    panel('Flush indicator',c-n*.029,3.35,1.48,.719,.217,m['txled' if side>0 else 'led'],
          .089,n,steps=13)
    for j,z in enumerate([3.83,-4.73]):
        panel('Seal',(0,-13.81,z),3.72,6.95,1.85,.35,m['gap'])
        panel('Switch',(0,-13.935,z),3.39,6.57,1.63,.62,m['graphite'],.31)
        if side>0 and j==0:
            panel('Power key',(0,-14.253,z),1.47,4.49,.71,.23,m['orange'],.101)
        elif side>0:
            for v in (-.69,.69):
                ring('Link symbol',(0,-14.281,z+v),.88,.64,.132,m['white'],count=32)
        else:
            disc('REC',(0,-14.302,z),.93,.156,m['red'],count=32)
    end()
    mic_clip(side,35.1,12.66,m['graphite'])


def receiver():
    group('Mic 3 receiver',(0,0,30))
    body=panel('Receiver chassis',(0,1.64,.24),53.85,26.28,4.41,14.55,m['tx'],1.93,steps=19,bevel=9)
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
    contact_pad((14.46,1.64,-12.9),False)
    # Two keys and the wired expansion port below the receiver.
    recess(body,panel('Expansion opening',(-16.9,1.64,-12.74),10.61,4.17,
                      1.62,3.18,m['gap'],.32,D))
    panel('Expansion socket',(-16.9,1.64,-11.49),10.16,3.82,1.48,.85,m['gap'],.34,D)
    recess(body,panel('Key pocket',(-26.86,1.64,-4.14),8.93,4.57,2.22,.96,m['gap'],.18,L))
    panel('Key seat',(-26.61,1.64,-4.14),8.81,4.43,2.16,.53,m['black'],.14,L)
    panel('RX power',(-26.84,1.64,-4.14),8.06,3.64,1.76,.19,m['graphite'],.082,L)
    for j in range(11):
        panel('Socket pad',(-16.9+(j-5)*.72,1.64,-11.93),.34,1.65,.16,
              .13,m['gold'],.03,D,steps=4,bevel=2)
    for p in body.data.polygons:
        if max(abs(p.normal.x),abs(p.normal.z))>.99999:
            p.use_smooth=False
    logo((0,8.947,1.84),14,m['white'],B)
    panel('Cold shoe base',(0,-7.17,1.29),18.1,22.48,2.51,4.09,m['graphite'],1.26)
    for s in (-1,1):
        panel('Clip rail',(s*6.97,-9.84,1.34),3.71,19.72,1.23,2.57,m['black'],.66)
    panel('Spring clip',(0,-11.52,1.34),18.69,22.03,1.93,2.7,m['tx'],.8)
    logo((-5.21,-12.893,8.35),5.69,m['black'])
    lettering('DJI Mic 3',(2.69,-12.893,9.11),8.32,1.54,m['black'])
    lettering('Receiver',(2.69,-12.893,7.12),8.32,1.31,m['black'])
    end()


def model(variant):
    sound_case(55.24,37.14,18.57,108.5,'a2a2a2',((35.1,.285,17.16),(14.46,1.64,17.1)))
    m['tx']=paint('Mic 3 titanium','606063',.39,.39,.27)
    m['face']=paint('Mic 3 charcoal','333538',.43,.14,.49)
    for s in (-1,1):
        transmitter(s)
    receiver()
