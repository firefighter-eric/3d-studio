"""EOS R5 Mark II with the screen folded in and RF mount exposed.
Dimensions in mm. The stepped top deck is lofted by shoulder station,
leaving the angular eyebrow and eyepiece independently editable.
"""
CX,CZ,FLANGE=18.14,44.45,18.76


def rf():
    group('RF interface',(CX,FLANGE,CZ))
    lathe('Boss',zero,[(34.01,-12),(34.08,-3.33),(34.01,-2.55),(33.81,-1.87),
                       (33.57,-1.72),(31.16,-1.6),(27.31,-1.66),(27.31,-12)],m['paint'],F,280)
    ring('Trim',(0,1.23,0),33.37,32.14,1.14,m['edge'],F,.141,256)
    ring('Seal',(0,1,0),32.88,26.93,1.21,m['gap'],F,.073,236)
    ring('Seat',(0,.925,0),32.31,26.83,1.85,m['silver'],F,.251,360)
    ring('Brush rim',(0,.037,0),31.69,31.56,.112,m['steel'],F,.039,320)
    ring('Retainer',(0,2.97,0),28.44,26.88,4.23,m['black'],F,.174,225)
    for a in [0,52,128,212,270,328]:
        x,z=29.43*cos(radians(a)),29.43*sin(radians(a))
        screw((x,.154,z),F,1.39,True,a*1.73)
    panel('Red alignment mark',(0,-.044,29.31),1.05,3.44,.193,.147,m['dot'],.067,F)
    for a,b in [(18,72),(116,174),(217,284)]:
        arc_band('Fork',(0,1.91,0),F,27.71,25.4,.74,a,b,m['strap'],.114)
        arc_band('Contact leaf',(0,4.28,0),F,27.81,25.47,.57,a-9,b-6,m['alloy'],.096)
    disc('Lock pin',(-28.95,-.317,0),1.18,1.49,m['steel'],F,.231,84)
    ring('Mirror box',(0,14.12,0),28.43,26.87,17.36,m['flat'],F,.21,233)
    for i in range(9):
        ring('Trap',(0,6.3+1.46*i,0),27.17,26.14,.79,m['black'],F,.108,168)
    for z in [-17.91,17.91]:
        panel('Baffle',(0,14.32,z),39.48,8.96,2.59,11.5,m['flat'],.48)
    for x in [-21.82,21.82]:
        panel('Curtain guide',(x,16.06,0),4.91,31.15,1.82,8.34,m['flat'],.42)
    arc_band('Contact rail',(0,7.53,0),F,26.62,19.47,4.12,221,318,m['hard'],.271)
    for i,a in enumerate(steps(237,302,11)):
        x,z=22.38*cos(radians(a)),22.38*sin(radians(a))
        disc('Hole',(x,5.41,z),.92,.23,m['gap'],F,.074,39)
        disc('Terminal',(x,5.17,z),.574,.86,m['contact'],F,.281,51)
    optical_stack(0,0,20.49,36,24)
    panel('Sensor rim',(0,20.18,0),37.62,25.68,.49,.27,m['coating'],.117,F)
    end()
    group('Lens controls')
    button((-18.01,25.11,14.94),F,4.74,'')
    for depth,mat,k in [(2.51,'gap',1),(2.44,'pad',.847)]:
        rows=[]
        for u,w,d in [(0,11,0),(.21,12.2,.41),(.78,12.2,.58),(.98,11.55,.36),(1,10.96,0)]:
            rows.append([(55.41+x*k,25.27-u*depth-(1-k)*8.64,44.71+v*(1-.052*x)*k) for x,v in outline(w,12.88+d,2.92,14)])
        sections('Release paddle',rows,m[mat])
    for i,mat in enumerate(['gap','hard']):
        panel('Remote cap',(47.51,25.01-i*.96,11.13),20.83-i*1.25,11.6-i*1.14,5,1.83,m[mat],.8,F,28)
    end()


def button(at,axis,r,label='',ink='ink',rot=0):
    group('Control '+label,at,frame(axis,rot))
    disc('Recess',zero,r+.88,1.21,m['gap'],T,.541)
    disc('Skirt',(0,0,.151),r+.35,1.27,m['hard'],T,.412)
    disc('Top',(0,0,.89),r,1.32,m['pad'],T,.627,77)
    if label:
        lettering(label,(0,0,1.571),min(len(label)*1.42,r*1.52),1.82 if len(label)>1 else 2.43,m[ink],T)
    end()


def grip():
    group('Palm grip')
    # Elliptical heel, scooped inner edge and scallop beneath the shutter.
    keys=[(0,-65.92,-32.2,2.06,54,11.75),(.49,-67.94,-30.94,1.13,54,12.57),
          (1.85,-68.96,-30.79,.29,54,13.42),(3.7,-69.17,-30.61,.11,54,13.92),
          (13,-69.25,-30.6,0,54,14.61),(34,-69.08,-30.19,.5,54,14.8),
          (45,-68.97,-29.98,1.79,54,15.19),(53,-68.86,-29.91,4.26,54,15.26),
          (57.7,-68.58,-29.68,4.97,54,15.64),(62,-68.47,-29.41,3.34,54,15.85),
          (65.24,-68.43,-29.26,1.16,54,15.91),(68.68,-68.21,-29.92,1.02,53,15.63),
          (70.16,-67.86,-30.19,1.86,53,15.48),(74.47,-65.93,-31.14,4.46,51,15.81),
          (79.53,-62.72,-32.98,8.85,47,14.62),(82.11,-59.34,-34.61,11.51,42,12.23),
          (83.63,-55.32,-38.26,15.11,32,7.52)]
    def row(z):
        l,r,f,b,t=profile(keys,z)
        result=[]
        for u,v in outline(r-l,b-f,t,29):
            x=u+(r+l)*.5
            y=v+(f+b)*.5
            y+=6.64*soft((-x-48)/20)*soft((32-y)/27)
            x+=2.94*soft((-x-57)/10)*soft((y-26)/8)
            x+=2.09*soft((x+40)/11)*soft((y-10)/14.7)
            result.append((x,y,z-3.44*soft((y-23)/11)*soft((z-70)/12)))
        return result
    for a,b,mat in [(0,2.33,'hard'),(2.29,2.57,'gap'),(2.53,69.93,'grip'),(69.91,70.19,'gap'),(70.17,83.63,'mag')]:
        sections('Wrap',[row(v) for v in samples([a]+[z[0] for z in keys if a<z[0]<b]+[b],6)],m[mat])
    group('Shutter',(-46.91,9.41,79.46),Matrix.Rotation(radians(29.62),3,'X'))
    disc('Collar',(0,0,-1.16),6.22,2.91,m['hard'],T,.84,97)
    ring('Gasket',(0,0,.19),5.92,4.91,.85,m['gap'],T,.39)
    disc('Release',(0,0,.71),5.09,2.14,m['pad'],T,.998,108)
    end()
    button((-40.33,15.56,83.46),T,2.03)
    lettering('M-Fn',(-40.21,20.27,83.66),4.77,1.37,m['ink'],T,180)
    panel('Wheel well',(-51.04,22.51,82.58),15.47,7.52,1.63,2.07,m['gap'],.72,T)
    knurl((-51.04,22.56,80.01),R,6.14,13.12,39,'hard',5,.44)
    end()


def shoulder():
    group('Magnesium chassis')
    body=panel('Cast body',(-.41,46.46,35.48),136,70.64,7.85,41.9,m['grip'],3.07,F,steps=24,bevel=10)
    recess(body,disc('RF well',(CX,26,CZ),28.14,29.73,m['gap'],F,.12,228))
    panel('Rear case',(0,64.14,35.41),134.36,68.23,6.17,13.81,m['mag'],3.06,B,steps=24,bevel=10)
    deck=[(64,-68.16,67.73,25.29,69.63,6.19),(70.08,-68.26,67.74,25.07,69.91,6.39),
          (71.34,-68.04,67.61,24.83,69.81,6.86),(76.1,-66.36,66.02,24.77,68.74,7.46),
          (78.62,-63.51,63.72,25.32,67.86,8.13),(79.75,-59.54,59.13,26.54,66.72,8.29),
          (80.24,-50.96,53.84,28.4,65.64,9.12),(80.63,-34.41,44.41,31.23,62.81,9.83)]
    rows=[]
    for z in samples([k[0] for k in deck],7):
        a,b,f,l,r=profile(deck,z)
        rows.append([(x+(a+b)/2,y+(f+l)/2,z+(2.71*soft((30-abs(x-17))/21)+1.33-x*.017)*soft((z-74)/7)*soft((19-abs(y))/14)) for x,y in outline(b-a,l-f,r,31)])
    hump=sections('Shoulder casting',rows,m['mag'])
    recess(hump,disc('Hollow',(CX,27,CZ),28.12,29.76,m['gap'],F,.1,224))
    panel('EOS trim',(52.77,25.52,68.83),22,16.61,2.85,2.01,m['mag'],.94,F)
    panel('Variant badge',(55.43,24.63,65.22),15.93,9.56,2.09,1.61,m['alloy'],.71,F)
    for l,x,z,w,h,y in [('EOS',54.91,74.87,10.61,3.77,24.48),('R5',55.73,68.04,6.32,3.91,23.79),('Mark II',55.89,64.27,9.21,1.98,23.79)]:
        lettering(l,(x,y,z),w,h,m['ink'],F,0,l!='EOS')
    disc('Lamp bezel',(-19.51,24.81,77.31),2.62,1.84,m['pad'],F,.5)
    disc('Assist',(-19.51,23.85,77.31),1.93,.51,m['glass'],F,.21)
    for a in [6,143,263]:
        disc('Twin microphones',(52.4+cos(radians(a))*1.16,36.41+sin(radians(a))*1.13,80.55),.46,1.37,m['gap'],T,.11,36)
    end()


def finder():
    group('EVF',(CX,0,0))
    keys=[(70,53.2,22.21,70.9,9.63),(77.2,50.42,21.71,73.6,9.34),
          (81.42,47.44,20.41,75.81,9.61),(84.23,43.54,20.47,77.35,9.16),
          (88.12,39.84,22.13,78.13,8.52),(93.83,34.41,24.66,78.14,7.61),
          (96.86,30.24,25.12,77.01,6.71),(97.21,27.47,27.06,75.86,6.16)]
    rows=[]
    for z in samples([k[0] for k in keys],9):
        w,f,b,r=profile(keys,z)
        if z>=84.23:
            f=22.67+(z-89.32)*.43113+1.49*soft((z-93)/4.21)
            r=min(r,w/2-12.61) if z<94 else r-3.61*soft((97.38-z)/3.43)
            b-=1.47*soft((z-89.75)/6)
        rows.append([(x,(b+f)/2+y,z-1.1*soft((y-7)/8)*soft((z-89.43)/7.05)) for x,y in outline(w,b-f,r,26)])
    sections('Viewfinder casting',rows,m['mag'])
    # Sloping brow in front of the finder
    group('Nameplate',(0,22.67,89.32),Matrix.Rotation(radians(-23.32),3,'X'))
    canon_mark(zero,24.96)
    end()
    hotshoe((0,54.27,97.2))
    panel('Rear housing',(0,72.49,79.34),47.36,31.7,7.43,17.2,m['hard'],2.77,B,steps=19)
    panel('Seal',(0,81.33,79.94),46.82,31.51,7.23,.63,m['gap'],.29,B)
    panel('Backing',(0,83.34,79.94),46.56,31.3,7.14,4.14,m['pad'],1.42,B)
    contours=[(83.5,42,31,7.94),(85.74,44.32,31.14,7.7),(88.39,43.77,30.33,7.85),
              (90.62,44.86,31.45,8.24),(92.41,45.8,32.66,8.15),(93.37,44.12,31.21,7.53),
              (93.5,41.93,30.14,7.15),(93.46,35.55,26.72,6.43),(93.11,32.33,25.84,5.43),
              (92.35,30.32,24.77,5.04),(87.72,28.43,22.21,4.62),(84.21,27.66,22.06,4.41)]
    sections('Soft eyecup',[[(-x,y,z+79.7) for x,z in outline(w,h,r,27)] for y,w,h,r in contours],m['pad'],False)
    panel('Ocular baffle',(0,86.21,79.7),32.27,25.74,4.91,1.49,m['gap'],.69,B)
    panel('Ocular frame',(0,86.83,79.7),21.51,15.41,4.71,1,m['iris'],.36,B)
    cushion('Exit pupil',(0,87.39,79.7),(8.53,.563,6.03),m['coating'],(.71,.85),n=106,bands=51)
    panel('Eye sensor',(0,86.94,89.11),5.38,1.37,.55,.494,m['glass'],.23,B)
    knurl((-23.11,75.65,74.17),L,5.76,3.98,31,'pad')
    end()


def controls():
    group('Top plate')
    panel('LCD rubber',(-19.08,46.77,81.64),25.52,25.33,2.1,1.92,m['gap'],.91,T)
    panel('Shoulder lens',(-19.08,46.77,82.41),24.46,24.16,1.77,.71,m['border'],.31,T)
    panel('Info LCD',(-19.08,46.77,82.74),21.67,20.91,.76,.143,m['lcd'],.06,T)
    for l,x,y,w,h in [('M',-12.91,39.94,3.32,3.38),('8000',-23.21,39.94,7.61,3.36),
                      ('-3 . . 2 . . 1 . . I . . 1 . . 2 . . 3+',-19.01,48.18,16.91,1.53),('ISO 51200',-22.73,53.32,9.04,2.38),('H+',-12.22,53.32,3,1.82)]:
        lettering(l,(x,y,82.844),w,h,m['grey'],T,180)
    for i in range(4):
        panel('Cell',(-11.61-i*.71,44.2,82.841),.57,1,.093,.043,m['grey'],.019,T)
    for i in range(17):
        panel('Scale',(-11.97-i*.88,49.77,82.841),.133,.47 if i%4 else .84,.056,.053,m['grey'],.023,T)
    group('Mode control',(-44.77,55.26,81.34))
    disc('Socket',zero,11.07,2.89,m['gap'],T,.931,108)
    disc('Power switch',(0,0,1.62),10.76,2,m['hard'],T,.54,128)
    arc_band('Lever',(0,0,1.55),T,15.71,9,2.41,224,287,m['pad'],.27)
    panel('Switch tab',(-6.59,-10.94,2.74),4.09,6.17,1.27,2.47,m['paint'],.79,T,-32)
    knurl((0,0,4.6),T,10.27,4.86,68,'hard',5,.414)
    disc('Dial face',(0,0,6.89),9.92,1.05,m['paint'],T,.48,132)
    ring('Button seal',(0,0,7.37),5.03,4.22,.52,m['gap'],T,.21)
    button((0,0,7.21),T,4.11,'MODE','ink',180)
    end()
    lettering('OFF  LOCK  ON',(-46.11,37.13,81.16),15.68,1.86,m['ink'],T,175)
    disc('Movie seal',(-39.02,31.85,81.31),4.71,1.81,m['pad'],T,.76)
    button((-39.02,31.85,82.14),T,2.96)
    disc('Movie dot',(-39.02,31.85,83.7),1.22,.092,m['red'],T,.04)
    button((-34.63,41.82,81.84),T,2.55)
    lettering('*',(-33.91,46.22,82.34),2.41,2.31,m['ink'],T,180)
    group('Photo / video',(50.71,56.22,80.54))
    disc('Base',zero,7.16,2.53,m['gap'],T,.68,110)
    disc('Selector',(0,0,1.81),6.49,2.82,m['pad'],T,.87,119)
    panel('Lever',(0,.77,3.33),2.1,13.02,1.02,1.85,m['paint'],.841,T)
    panel('Stripe',(0,-4.41,4.27),.6,2.66,.21,.08,m['white'],.039,T)
    lettering('CAM   MOV',(0,-9.61,1.16),9.61,1.41,m['ink'],T,180)
    end()
    end()


def rear():
    group('Vari-angle display',(17.62,70.71,31.13))
    for name,y,w,h,d,r,mat in [('Bezel',.84,84.01,61.72,5.76,2.14,'hard'),('Lip',3.37,82.82,60.64,1.62,1.7,'gap'),
                              ('Screen',4.06,80.95,59.82,.903,1.51,'border'),('LCD',4.54,70.17,46.78,.074,.77,'display')]:
        panel(name,(0,y,0),w,h,r,d,m[mat],min(.498*d,1.83),B,steps=17,bevel=8)
    for z,d,mat in [(-19.51,19.38,'mag'),(2.66,24.83,'paint'),(21.41,12.34,'mag')]:
        disc('Hinge',(45.48,-2.14,z),4.62,d,m[mat],T,.487,97)
    panel('Bracket',(41.12,-.43,2.66),8.74,23.72,1.05,5.12,m['hard'],.87,B)
    end()
    group('Rear panel')
    for x,z,r,l,col in [(57.46,67.24,2.81,'RATE','guide'),(48.67,67.24,2.81,'MENU','ink'),
                        (-29.61,56.71,2.98,'+','ink'),(-29.61,45.91,2.98,'INFO','ink'),
                        (-39.66,44.96,2.97,'Q','ink'),(-34.18,7.69,2.98,'>','guide'),(-43.18,7.69,2.98,'III','guide')]:
        button((x,71.81 if z>59 else 72.11,z),B,r,l,col)
    panel('Button plinth',(-36.43,68.31,26.83),24.83,53.26,4.61,6.55,m['mag'],2.71,B)
    group('Quick control',(-38.41,71.29,25.69),frame(B))
    disc('Dial socket',zero,12.54,2.28,m['gap'],T,.85,137)
    knurl((0,0,1.41),T,11.74,2.44,62,'hard',0,.36)
    disc('Concavity',(0,0,2.58),11.08,.63,m['pad'],T,.287,168)
    for i in range(36):
        a=i*10
        panel('Tick',(9.41*cos(radians(a)),9.41*sin(radians(a)),2.96),2.93,1.09,.54,.81,m['paint'],.394,T,a,7,4)
    ring('Skirt',(0,0,2.79),6.55,4.58,1.54,m['hard'],T,.69)
    button((0,0,3.19),T,4.57,'SET')
    end()
    edges=[(1.51,-64.12,-53.27,61.59,70.86),(3.04,-66.63,-50.17,61.26,73.91),
           (8.26,-67.95,-49.52,60,74.61),(14.16,-68.21,-49.81,60,74.02),
           (22.81,-68.22,-51.41,60,73.26),(29.19,-68.21,-51.46,60,73.78),
           (36.66,-68.18,-48.71,60,74.11),(44.11,-68.17,-44.82,60,74.16),
           (48.08,-68.07,-43.62,60,74.36),(53.07,-67.41,-36.73,60,75.42),
           (58.91,-62.77,-35.86,60,76.06),(62.11,-57.84,-36.91,60,75.81),
           (64.93,-52.07,-39.34,60,73.81),(65.26,-51.49,-40.19,60,72.11)]
    rows=[]
    for z in samples([k[0] for k in edges],6):
        l,r,f,b=profile(edges,z)
        rows.append([(x+(l+r)*.5,y+(f+b)*.5,z) for x,y in outline(r-l,b-f,4.13,17)])
    sections('Thumb rest',rows,m['grip'])
    group('AF cluster',(-41.47,69.31,69.45),Matrix.Rotation(radians(-18),3,'X'))
    panel('Bridge',(0,-3.91,0),46.42,17.26,6.21,12.67,m['mag'],3.65,B)
    for x,z,l in [(4.97,1.33,'AF-ON'),(-11.1,.31,'*'),(-19.01,-.73,'[ ]')]:
        button((x,2.84,z),B,3.14 if x>0 else 2.64)
        lettering(l,(x,2.48,z+4.86),5.47 if x>0 else 3,1.67,m['ink'],B)
    disc('Surround',(19.29,2.18,1.07),7.21,4.62,m['pad'],B,1.78,91)
    disc('Pivot',(19.29,4.18,1.07),5.84,2.81,m['gap'],B,.92,91)
    disc('Multi-controller',(19.29,5.72,1.07),4.91,2.61,m['hard'],B,.97,87)
    for i in range(-3,4):
        for j in range(-3,4):
            if i*i+j*j<=11:
                disc('Dimple',(19.29+i,7.02,1.07+j),.327,.231,m['alloy'],B,.103,24)
    end()
    end()


def covers():
    group('Interface flaps',(67.321,45.62,39.21),frame(R))
    panel('Door bed',zero,37.08,64.42,3.59,2.11,m['gap'],1,T)
    for i,(x,y,w,h,l) in enumerate([(-9.15,8.33,17.31,45.28,'MIC'),(-9.15,-22.61,17.31,16.16,'X'),
                                    (8.93,16.88,18.09,28.96,'USB'),(8.93,-14.11,18.09,32.69,'HDMI')]):
        panel('Flap '+l,(x,y,.93),w,h,2.21,1.78,m['pad'],.58,T,steps=16)
        lettering(l,(x,y+(8.51 if i==0 else -2.17 if i==2 else 0),1.842),7.47 if len(l)>1 else 2.96,2.71,m['gap'],T)
    panel('Fingernail',(14.38,8.01,1.52),2.41,15.96,1.14,.52,m['gap'],.25,T)
    ring('Monitor',(-9.15,-6.21,1.81),1.91,1.44,.239,m['gap'],T,.096)
    end()
    group('Memory bay',(-67.17,48.56,34.09),frame(L))
    panel('Seam',zero,37.41,49.33,2.15,1.62,m['gap'],.72,T)
    panel('Cover',(0,0,.551),36.54,48.46,2.04,1.87,m['mag'],.77,T)
    panel('Catch',(9.44,0,1.07),17.31,24.94,2.33,1.42,m['hard'],.69,T)
    panel('Lock',(13.37,0,1.44),9.12,23.97,1.12,1.11,m['grip'],.55,T)
    lettering('<  CARD OPEN',(-2.56,0,1.523),20.46,1.77,m['gap'],T,-90)
    for i in range(4):
        for j in range(2):
            disc('Lock dot',(4.29+j*2.61,i*3+j*1.42-5.17,1.85),.791,.421,m['pad'],T,.201,25)
    end()
    for s in (-1,1):
        group('Recessed strap bar',(s*64.49,47.69,75.53),frame((s*.88,0,.51)))
        panel('Notch',zero,17.47,5.22,2.59,4.91,m['paint'],1.2,T)
        panel('Slot',(0,0,2.44),14.88,3.51,1.61,.91,m['gap'],.44,T)
        disc('Bar',(0,1.09,2.71),1.23,14.48,m['alloy'],R,.43,54)
        for x in (-6.72,6.72):
            panel('Anchor',(x,.51,2.24),2.49,3.66,1.21,3.26,m['hard'],1.07,T)
        end()


def baseplate():
    group('Base')
    foot=panel('Foot',(-.69,46.08,1.77),135.15,41.51,6.24,3.54,m['mag'],1.54,D,steps=19)
    panel('Battery seam',(-50.51,28.46,.671),30.21,52.13,10.31,1.22,m['gap'],.47,D)
    panel('Battery cover',(-50.51,28.46,.54),29.18,51.19,10.17,1.08,m['hard'],.49,D)
    panel('Catch',(-57.42,26.8,.286),7.62,11.71,1.61,.61,m['gap'],.28,D)
    panel('Latch',(-57.42,26.8,.238),3.91,10.51,1.45,.55,m['pad'],.26,D)
    p=(CX,38.76,.626)
    recess(foot,disc('Socket bore',p,4.31,4.22,m['gap'],D,.108,92))
    disc('Socket',p,4.41,.624,m['gap'],D,.15,84)
    ring('Thread',p,3.89,2.82,1.24,m['strap'],D,.21)
    for x,y in [(-17.3,33.56),(-9.16,55.39),(5.49,33.56),(CX,55.39),(30.61,33.56),(54.92,34.41),(59.58,55.39)]:
        screw((x,y,.139),D,1.51)
    for x in (-1,1):
        for i in range(8):
            panel('Tripod grip',(CX+x*9.23,34.05+i*2.4,.065),8.12,.33,.13,.166,m['pad'],.079,D)
    panel('Label',(-6.27,43.01,.084),20.54,16.21,1.03,.214,m['alloy'],.087,D)
    for i,l in enumerate(['Canon','EOS R5 Mark II','MADE IN JAPAN','HDMI']):
        lettering(l,(-6.27,48.03-i*3.21,-.038),7.62 if i==0 else 14.21,2.06 if i==0 else 1.17,m['grey'],D,180)
    for i in range(7):
        panel('Inlet',(-22.91+i*8.87,61.39,.238),7.01,3.64,.56,.533,m['gap'],.112,D)
    end()


def model(variant):
    photographic_finishes('CMOS coating')
    m['coating']=paint('Cover glass','382640',.158,.328,glow=.23,coat=.43)
    m['lcd']=paint('Shoulder display','464653',.3,.16,glow=.32,coat=.19)
    shoulder()
    rf()
    grip()
    finder()
    controls()
    rear()
    covers()
    baseplate()
