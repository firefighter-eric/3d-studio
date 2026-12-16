"""ILCE-1M2 with the eyecup fitted, no cap and the four-axis display folded.
The camera is registered to its lens seat, not to the optical glass.
"""
CX,CZ,SEAT=12.95,40.8,21.86


def mount():
    group('E mount',(CX,SEAT,CZ))
    lathe('Shoulder',zero,[(30.22,-6.7),(30.22,-2.1),(30.16,-1.54),(30.02,-1.3),(29.85,-1.21),
                           (26,-1.21),(23.6,-1.25),(23.6,-6.7)],m['mag'],F,280)
    ring('Cinnabar tracer',(0,1.09,0),29.25,28.49,.97,m['orange'],F,.19,280)
    ring('Gasket',(0,.96,0),28.6,27.35,1.27,m['gap'],F,.12,270)
    ring('Registration face',(0,.87,0),28.04,22.62,1.74,m['silver'],F,.21,330)
    for i,(r,th) in enumerate([(25.53,0),(25.53,45),(25.53,135),(25.53,180),(25.53,225),(25.53,315)]):
        a=radians(th)
        screw((r*cos(a),-.007,r*sin(a)),F,1.43,True,i*31)
    disc('Index',(15.13,-.026,20.36),1.19,.135,m['ink'],F,.06)
    disc('Lock pin',(-21.82,-.365,-13.43),.98,1.4,m['strap'],F,.16)
    arc_print('E-mount',(0,-.016,0),25.48,90,3.95,1.96,m['white'])
    ring('Throat',(0,11.7,0),23.87,22.67,14.5,m['flat'],F,.27,200)
    ring('Leaf spring',(0,3.36,0),23.94,23.24,4.18,m['alloy'],F,.11,228)
    for a,b in [(14,63),(121,183),(244,322)]:
        arc_band('Clamp', (0,1.76,0),F,23.8,21.85,1.02,a,b,m['steel'],.095)
        arc_band('Spring plate',(0,3.52,0),F,23.51,21.43,.37,a+4,b-4,m['alloy'],.054)
    for y in [5.25,6.76,8.28,9.8,11.3,12.8,14.3,15.8]:
        ring('Light trap',(0,y,0),22.86,22.24,.86,m['black'],F,.17,182)
    for z in [-17.71,17.71]:
        panel('Mask',(0,13.52,z),37.4,9.6,2,9,m['flat'],.33)
        for y in steps(10.27,16,6):
            panel('Rib',(0,y,z*.766),36.8,.48,.18,.38,m['black'],.13)
    arc_band('Terminal block',(0,6.94,0),F,22.93,17.23,3.45,222,309,m['paint'],.32)
    for a in steps(229,296,9):
        x,z=19.16*cos(radians(a)),19.16*sin(radians(a))
        disc('Insulator',(x,5.18,z),.89,.28,m['gap'],F,.105,54)
        disc('Contact',(x,4.71,z),.46,1.04,m['contact'],F,.26,54)
    optical_stack(0,0,18.49,35.9,24)
    end()
    group('Bayonet release',(-12.9,24.7,21.91),frame(F,37))
    panel('Trim',zero,5.8,10.63,2.8,2.43,m['gap'],.57,T)
    panel('Release',(0,0,1.32),4.26,9.15,2.09,3.21,m['pad'],.67,T)
    end()


def grip():
    # Each level gives left and right edges, front, heel, corner softness.
    # The finger relief runs around the front, the inner wall flattens
    # against the mounting plate and the top rises to meet the shutter.
    stations=[(0,-64.76,-32.8,3.8,43,11.7),(.68,-66.58,-31.2,2,44,12.86),
              (2.35,-67.4,-30.45,1.01,45,13.25),(4.57,-67.7,-30.34,.43,46,13.54),
              (13,-67.86,-30.43,.21,46,13.69),(28,-68.05,-30.25,0,46,14.04),
              (42,-67.6,-30.48,1.27,46,14.65),(49,-66.81,-30.24,3.56,46,14.96),
              (54,-66.25,-30.19,5.82,46,14.84),(57,-66.07,-29.86,6.37,46,14.32),
              (60,-66.08,-29.32,5.43,46,13.91),(63,-66.76,-28.71,2.29,46,14),
              (65,-67.14,-28.06,.96,46,14.31),(68,-67.22,-27.88,1.37,46,14.71),
              (71,-66.85,-28.22,2.32,46,15.1),(74,-65.8,-29.01,5.32,46,15.2),
              (76,-63.3,-30.42,9,45,14.9),(77,-60.6,-32.7,12,43,13.9),
              (78,-56.76,-35.7,16,40,10.24),(78.41,-55,-38,18,37,7.86)]
    def row(z,shrink):
        l,r,f,b,radius=profile(stations,z)
        line=[]
        for u,v in outline(r-l-shrink*2,b-f-shrink*2,radius-shrink,26):
            x=u+(l+r)/2
            y=v+(f+b)/2
            y+=5.04*soft((-x-47)/18)*soft((32-y)/29)
            x+=1.94*soft((-x-54)/10)*soft((y-4)/8)
            # Moulded wrap broadens where it joins the inner front plate.
            x+=5.18*soft((x+40)/9.6)*soft((y-15.5)/11)
            line.append((x,y,z-2.48*soft((y-18)/8)*soft((z-70)/7)))
        return line
    group('Grip')
    for i,(z0,z1,mat) in enumerate([(0,4.51,'hard'),(4.5,4.84,'gap'),(4.82,64.98,'grip'),(64.95,65.24,'gap'),(65.21,78.41,'mag')]):
        keys=[z0]+[p[0] for p in stations if z0<p[0]<z1]+[z1]
        sections('Mould '+str(i),[row(z,.14 if mat=='gap' else .09*(1-soft(min(z-z0,z1-z)/.24))) for z in samples(keys,6)],m[mat])
    group('Sloped shutter pod',(-43.5,12.73,75.19),Matrix.Rotation(radians(27.5),3,'X'))
    cushion('Pod',(0,1,-3.12),(17.61,13.23,4.98),m['mag'],(.63,.79),n=100)
    disc('Gasket',zero,8.44,4.74,m['gap'],T,.54)
    disc('Switch',(0,0,2.04),7.94,2.5,m['paint'],T,.63)
    panel('Lever',(0,-7.15,2.16),6.36,5.5,1.19,2.32,m['paint'],.65,T)
    for x in (-1.9,0,1.9):
        panel('Rib',(x,-8.73,3.19),.84,2,.31,.51,m['pad'],.14,T)
    disc('Shutter',(0,0,3.21),5.09,1.85,m['pad'],T,.81,104)
    for y,s in [(-1.29,'OFF'),(3.06,'ON')]:
        lettering(s,(-10.91,y,2.12),4.29,1.56,m['ink'],T,180)
    end()
    disc('Front wheel housing',(-45.15,9.025,67.81),9.01,3.35,m['gap'],T,.47)
    knurl((-45.15,9.025,67.9),T,9.02,2.61,32,'pad',relief=.62)
    end()

def sony_print(at,w,axis=F,roll=0):
    group('Wordmark',at,frame(axis,roll))
    lettering('SONY',zero,w,.219*w,m['ink'],T,0,True)
    # Serifs on the terminals of the N and Y.
    for u,v,l in [(.061,-1,.113),(.061,1,.12),(.253,1,.113),(.312,1,.106),(.449,1,.101),(.38,-1,.121),(-.392,-1,.092),(-.309,1,.062)]:
        panel('Terminal',(u*w,v*w*.094,0),w*l,.032*w,.021,.013,m['ink'],.003,T,steps=3,bevel=1)
    end()


def alpha(at,scale,axis=F,roll=0):
    group('Alpha mark',at,frame(axis,roll))
    cord('Loop',[(scale*(1.89*cos(t)+.64*sin(t)-.56),scale*2.11*sin(t),0) for t in steps(0,tau,70)],scale*.32,m['ink'],14,True)
    cord('Stroke',[(x*scale,y*scale,0) for x,y in [(2.59,2.23),(1.93,.37),(1.48,-1.36),(1.55,-1.86),(1.82,-2.08),(2.37,-2.02),(2.82,-1.66)]],scale*.343,m['ink'],14)
    end()


def finder():
    group('EVF',(CX,0,0))
    # The brow is wider at the foot and rakes backwards above the print.
    sections('Brow',[[(u,v+(a+b)*.5,z) for u,v in outline(w,b-a,r,18)] for z,w,a,b,r in [
        (65.8,39,24.1,63,4),(67.4,42.8,22.8,65,3.5),(78.46,42.25,22.31,65,2.44),
        (79.18,42.13,22.39,65,2.39),(79.89,41.92,22.73,65,2.24),
        (92.71,29.87,30.14,60,1.64),(93.19,29.12,30.77,59.7,1.62),(93.36,28.28,31.33,59.21,1.57)]],m['mag'])
    sony_print((0,26.16,86.1),23.29,(0,-.866,.5))
    hotshoe((0,47.99,92.9),18.7)
    panel('Ocular chassis',(0,63.3,79.22),38.1,25.83,7.78,22.65,m['mag'],1.69,B)
    panel('Rear housing',(0,70.71,79.1),39.31,24.47,8.23,11.32,m['paint'],1.4,B)
    disc('Dioptre',(18.89,63.4,79.42),5.24,1.83,m['hard'],R,.66)
    lettering('T*',(19.14,56.68,85.48),3.39,1.78,m['dot'],R)
    panel('Lens bezel',(0,76.04,79.2),30.4,21,5.1,3.66,m['hard'],1.38,B)
    panel('Shade',(0,77.68,79.42),24.42,17.7,3.48,1.8,m['gap'],.76,B)
    panel('Glass',(0,78.62,79.43),18.54,14.09,2.85,.85,m['finder'],.39,B)
    for k in range(3):
        panel('Seal',(0,79.11+.21*k,70.45),16-1.85*k,4.81-1.45*k,.87,.86,m[['hard','gap','black'][k]],.34,B)
    panel('IR window',(0,80.13,70.19),6.82,2.24,.39,.36,m['glass'],.17,B)
    rows=[]
    for a in steps(0,tau,32):
        rows.append([(u,78.68+4.22*sin(a),79.08+v) for u,v in outline(38.58+6.19*cos(a),23.7+5.63*cos(a),8.41+3.05*cos(a),32)])
    sections('Rubber eyepiece',rows,m['rubber'],False,True)
    end()


def rotary(x,y,z,r,legends):
    group('Mode dial',(x,y,z))
    disc('Travel',zero,r+1.15,1.86,m['gap'],T,.33,112)
    disc('Mode collar',(0,0,1.65),r+.47,3,m['paint'],T,.36,156)
    ring('Separation',(0,0,3.21),r,r-.56,.28,m['gap'],T,.06,144)
    knurl((0,0,6.02),T,r,5.4,54,'paint',6,.389)
    disc('Legend plate',(0,0,8.48),r-.33,.88,m['hard'],T,.403,150)
    disc('Catch',(0,0,8.97),3.82,.39,m['gap'],T,.136,66)
    disc('Lock',(0,0,9.19),2.67,.58,m['pad'],T,.274,66)
    for j,letter in enumerate(legends):
        angle=radians((1-j)*360/len(legends))
        lettering(letter,(r*.674*cos(angle),r*.674*sin(angle),8.95),min(.99*len(letter)+.82,5.2),1.54 if len(letter)>2 else 2.28,
                  m['ink'] if letter!='AUTO' else m['guide'],T,270+(1-j)*360/len(legends))
    panel('Finger lock',(r*.55,-r*.86,2.07),5.75,4.48,.66,3.31,m['paint'],.45,T,18)
    for k in range(4):
        panel('Flute',(r*.55-1.29+.86*k,-r*.90+.28*k,3.62),.51,2,.2,.34,m['pad'],.081,T,18,steps=4)
    end()


def top_plate():
    rotary(-19.17,42.9,75.18,9.87,['AUTO','P','A','S','M','1','2','3'])
    rotary(46.66,42.14,75.18,9.94,['Hi','BRK','*','Lo','Mid','Hi+','H','MF'])
    for label,xc,radius in [('S&Q',-19.17,10.37),('AF-S',46.66,10.44)]:
        for j,char in enumerate(label):
            a=(j-.5*(len(label)-1))*.139
            lettering(char,(xc-radius*sin(a),(42.9 if xc<0 else 42.14)+radius*cos(a),77.14),1.1,1.29,m['ink'],(-sin(a),cos(a),0))
    for x,y,r,style in [(-55.7,53.84,8.1,0),(-38.63,57.61,7.62,1)]:
        disc('Well',(x,y,76.12),r+.88,2.06,m['gap'],T,.54)
        knurl((x,y,78.17),T,r,3.99,35+style*31,'paint',4*style,.47)
        disc('Cover',(x,y,80.1),r-.54,.34,m['pad'],T,.126,99)
        if not style:
            disc('Lock',(x,y,80.47),2.34,.67,m['hard'],T,.311)
    for x,c in [(-51.11,'C1'),(-35.36,'C2')]:
        button((x,29.93,77.27),T,3.53,c,slope=180)
    ring('Focal plane',(-45.09,39.68,76.69),1.31,1.06,.11,m['ink'],T)
    panel('Datum',(-45.09,39.68,76.71),5.01,.23,.09,.064,m['ink'],.02,T)
    panel('Index',(-19.34,55.4,76.7),.54,1.79,.18,.09,m['ink'],.02,T)
    alpha((44.38,61.17,76.79),.393,T,180)
    lettering('1 II',(41.29,61.17,76.79),3.28,1.82,m['ink'],T,180)


def button(at,axis,r,label='',color='pad',slope=0):
    group('Button '+label,at,frame(axis,slope))
    disc('Collar',zero,r+1.02,1.5,m['hard'],T,.61,72)
    disc('Gasket',(0,0,.66),r+.34,.42,m['gap'],T,.19,72)
    disc('Cap',(0,0,1),r,1.36,m[color],T,.661,72)
    if label:
        lettering(label,(0,0,1.711),min(1.03*len(label)+.98,r*1.6),1.42 if len(label)>2 else 1.79,m['ink'],T)
    end()

def monitor():
    group('4-axis monitor',(20.43,0,30.6))
    panel('Recess',(0,63.95,0),74.76,60.71,2.8,3.1,m['gap'],1.13,B)
    panel('Cradle',(0,65.26,0),73.72,59.87,2.19,3.48,m['hard'],1.4,B)
    panel('Back',(0,68.91,0),71.12,57.77,1.27,6.17,m['mag'],.94,B)
    panel('Trim',(0,72,0),70.25,57.39,1.03,1.25,m['paint'],.54,B)
    panel('Black mask',(0,72.65,0),69.24,55.97,.83,.29,m['border'],.139,B)
    face('LCD',(-.22,72.8,1.92),61.9,42.1,.47,m['display'],B)
    for z,h,mat in [(-18.78,18.54,'mag'),(-8.84,1.41,'gap'),(-.3,15.77,'paint'),(8.2,1.35,'gap'),(18.48,19.34,'mag')]:
        panel('Pivot block',(38.31,68.14,z),7.65,7.51,2.39,h,m[mat],.38,T)
    for s in [-1,1]:
        disc('Pivot cap',(38.25,68.12,s*28.22),2,.51,m['hard'],T,.167)
        screw((38.25,68.12,s*28.48),T if s>0 else D,.73)
    end()


def rear():
    group('Thumb rest and controls')
    panel('Console',(-36.33,64.56,32.11),41.86,62.85,5.04,6.02,m['mag'],1.86,B)
    # Re-entrant curve clears the multi-selector and the control wheel.
    rows=[]
    shape=[(4,-54.3,-43.17,69.1),(16,-54.52,-41.41,69.73),(26,-56.29,-42.73,70.51),
           (33,-57.94,-40.01,71.07),(39,-58.49,-34,71.93),(49,-57.15,-32.77,72.3),
           (55,-55.97,-31.64,72.22),(60,-52.7,-30.91,71),(61.48,-49,-33.5,69.3)]
    for z in samples([p[0] for p in shape],8):
        l,r,y=profile(shape,z)
        rows.append([((l+r)/2+u,(64+y)/2+v-1.19,z) for u,v in outline(r-l,y-64,2.86,14)])
    sections('Thumb pad',rows,m['grip'])
    panel('Command ledge',(-.75,63.89,66.07),119.26,12.65,5.01,6.91,m['mag'],2.64,B)
    for x,z,r,label in [(53.67,67.29,3.14,'C3'),(-12.03,67.29,3.14,''),(-24.7,66.37,3.85,'AF-ON'),
                         (-46.35,65.68,2.94,'AEL'),(-24.98,39.96,2.61,'Fn'),(-25.25,8.29,2.7,''),(-35.68,8.29,2.7,'')]:
        button((x,67.52,z),B,r,label)
    ring('Record',(-12.03,69.25,67.29),2.51,2.05,.064,m['dot'],B,.026,66)
    for i,(w,h,r,mat) in enumerate([(11.78,7.01,3.42,'gap'),(10.12,5.64,2.74,'pad')]):
        panel('Menu',(42.25,67.52+i,67.34),w,h,r,1.91,m[mat],.75,B)
    lettering('MENU',(42.25,69.53,67.4),7.32,1.67,m['ink'],B)
    lettering('DISP',(-30.14,67.79,36.92),4.1,1.25,m['ink'],B)
    lettering('ISO',(-40.14,68.31,24.37),2.38,1.39,m['ink'],B)
    lettering('C4',(-39.33,67.64,12.54),3.08,1.62,m['ink'],B)
    lettering('+',(-32.2,67.41,68.92),1.47,1.47,m['ink'],B)
    ring('Magnifier',(-32.2,67.43,68.92),1.37,1.12,.05,m['ink'],B)
    cord('Handle',[(-33,67.43,68),(-33.86,67.43,67.05)],.122,m['ink'])
    for x,z,w,h in [(-25.25,8.29,3.02,2.39),(-35.68,8.03,1.99,2.04)]:
        cord('Border',[(x+u,69.27,z+v) for u,v in outline(w,h,.13,4)],.105,m['ink'],8,True)
    for dx in [-.41,.41]:
        cord('Basket',[(-35.68+dx,69.27,7.12),(-35.68+dx,69.27,8.94)],.08,m['ink'])
    panel('Lid',(-35.68,69.27,9.42),2.87,.21,.1,.13,m['ink'],.05,B,-9)
    mesh('Play',[(x,69.28,z) for x,z in [(-24.64,7.56),(-26.08,8.29),(-24.64,8.97)]],[(0,1,2)],m['ink'])
    group('Multi selector',(-25,67.47,50.8),frame(B))
    disc('Base',zero,6.57,2.54,m['paint'],T,1.02)
    disc('Seal',(0,0,1.29),5.15,1.06,m['gap'],T,.5)
    disc('Pad',(0,0,2.19),4.5,1.96,m['pad'],T,.91)
    for i,r in enumerate([0,1.53,3.09]):
        n=[1,6,12][i]
        for a in steps(0,tau,n)[:-1]:
            cushion('Pip',(r*cos(a),r*sin(a),3.13),(.6,.6,.37),m['pad'],(.76,.84),n=16,bands=9)
    end()
    group('Control wheel',(-29.45,67.51,24.41),frame(B))
    for i,(r,mat) in enumerate([(11.68,'mag'),(9.52,'gap'),(8.98,'paint'),(5.76,'alloy'),(3.95,'gap'),(3.56,'pad')]):
        disc('Control',(0,0,i*.584),r,1.41,m[mat],T,.49,115)
    for a in steps(0,360,36)[:-1]:
        u=radians(a)
        panel('Ridge',(7.37*cos(u),7.37*sin(u),1.94),2.46,.76,.34,.73,m['hard'],.32,T,a,6)
    end()
    end()


def doors():
    group('I/O covers')
    panel('Gap',(61.59,45.42,34.11),33.77,61.87,2.15,1.32,m['gap'],.49,R)
    for j,(y,z,w,h) in enumerate([(37.55,51.77,17.23,23.96),(37.55,34.42,17.23,10.42),
                                  (37.55,10.3,17.23,13.01),(53.99,59.29,14.87,16.32),
                                  (53.99,44.98,14.87,11.63),(53.99,21.13,14.87,35.39)]):
        panel('Door',(62.14,y,z),w,h,.97,2,m['hard'],.43,R)
        panel('Pull',(63.2,y-w*.3,z-h*.41),w*.33,.86,.22,.83,m['pad'],.23,R)
    screw((62.27,31.75,23.38),R,1.25)
    for j in range(2):
        panel('Slot',(62.32,37.64+4.46*j,23.38),3.39,1.47,.67,.27,m['black'],.11,R)
    end()
    group('Card bay')
    panel('Door outline',(-64.49,55.44,33.61),26.61,65.18,4.85,3.29,m['gap'],1.3,L)
    panel('Hatch',(-65.35,55.44,33.61),25.8,64.21,4.64,2.62,m['mag'],1.11,L)
    panel('Pad',(-66.17,55.33,33.77),23.64,61.36,4.11,1.98,m['grip'],.82,L)
    panel('Switch well',(-66.85,54.35,34.67),17.71,19.74,2.04,.79,m['gap'],.29,L)
    panel('Catch',(-66.97,59.21,36.26),7.16,13.81,1.95,1.13,m['pad'],.5,L)
    lettering('OPEN',(-67.28,48.81,34.72),6.11,1.68,m['grey'],L,-90)
    for j in range(7):
        for i in range(4):
            disc('Stud',(-67.56,57.28+1.24*i,33.21+j*1.12),.28,.41,m['pad'],L,.128,18)
    end()


def floorplate():
    group('Lower cover')
    panel('Base',(-.61,45.44,1.52),122.38,33.42,6.28,2.94,m['hard'],1.18,D)
    panel('Battery well',(-47.11,25.43,1.68),27.65,38.1,5.05,3.26,m['gap'],.88,D)
    panel('Hatch',(-47.11,25.43,.85),27.14,37.69,4.89,1.7,m['mag'],.59,D)
    panel('Catch',(-47.11,38.99,.28),11,4.54,1.36,.55,m['hard'],.23,D)
    ring('Boss',(CX,43.5,.53),7.02,3.03,1.05,m['strap'],D,.171)
    disc('Thread',(CX,43.5,.79),3.19,.71,m['gap'],D,.11)
    for i in range(4):
        ring('Rim',(CX,43.5,.12+i*.088),3.02,2.69,.11,m['steel'],D,.021)
    for i,(x,y) in enumerate([(-58.75,55.62),(-25.15,33.54),(-20,55.4),(27.28,56.31),(54.33,32.01),(54.24,57.08)]):
        screw((x,y,.21),D,1.14,False,i*34)
    lettering('ILCE-1M2',(-7.58,48.33,.062),15.51,2.33,m['grey'],D)
    end()


def model(variant):
    photographic_finishes('Exmor coating')
    m['orange']=paint('Mount enamel','cc3611',.269,.718,coat=.21)
    body=panel('Magnesium shell',(-1.51,46.03,35.44),125.98,70.82,6.38,38.48,m['mag'],3.21,F,steps=23,bevel=13)
    recess(body,disc('Imaging cavity',(CX,27.5,CZ),23.7,27.5,m['gap'],F,.13,210))
    panel('Parting line',(-1.51,46.03,63.68),126.14,38.69,6.37,.31,m['gap'],.09,T)
    panel('Upper plate',(-1.51,45.27,70.21),126.26,37.38,6.39,13.03,m['mag'],.52,T)
    mount()
    grip()
    finder()
    top_plate()
    alpha((47.43,26.48,68.01),.98)
    panel('One',(47.43,26.75,61.02),.73,3.16,.039,.17,m['ink'],.023)
    panel('Serif',(47.05,26.75,62.44),.88,.37,.03,.17,m['ink'],.023)
    for x,mat in [(-18.97,'finder'),(-13.76,'ink')]:
        disc('Illuminator surround',(x,26.29,72.12),2.05,1.52,m['hard'],F,.44)
        disc('Window',(x,25.56,72.12),1.39,.94,m[mat],F,.46)
    button((-21.14,26.71,46.88),F,2.63,'C5')
    for x,y,z,angle in [(65.26,38.26,70.87,19),(-65.26,42.63,73.95,65)]:
        sign=1 if x>0 else -1
        ring('Strap eye',(x,y,z),2.79,1.31,2.82,m['strap'],F,.46,92)
        panel('Tongue',(x-sign*3.06,y,z-1.3),6.2,5.37,1.41,2.81,m['strap'],.65,F,angle*sign)
        disc('Bushing',(x-sign*3.31,y,z-1.31),3.15,1.27,m['alloy'],R,.42)
    monitor()
    rear()
    doors()
    floorplate()
