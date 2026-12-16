"""Nintendo Switch 2, both controllers fitted and the U stand closed.
The housing is 13.9 mm thick. The separate thumbsticks and triggers
span 30.7 mm. No video or display artwork is included.
"""


def finishes():
    handheld_finishes()
    m.update({
        'blue':paint('Blue rail','6ecde6',.381,.177,.155,glow=.147),
        'orange':paint('Coral rail','fa6c50',.362,.163,.136,glow=.147),
        'stand':paint('Kickstand','313439',.432,.104,.35),
        'shell':paint('Joy-Con shell','303236',.462,.073,.351),
        'brand':paint('Switch lettering','828789',.421,.26,.091),
        'touch':paint('Directional pad','2b2e32',.539,.073,.25),
        'rail':paint('Slider rib','26282a',.446,.159,.193),
        'joint':paint('Controller seam','121516',.429,.057,.184),
    })


def thumbstick(x,z,accent):
    stick_socket(x,-7.116,z,9.596)
    group('Analogue stick',(x,-7.12,z),frame(F))
    # Relief cuts in the mushroom, not decals on a disc. The thumb pad
    # dishes gently at the centre and meets a raised round rim.
    lathe('Carrier',zero,[(4.08,2.31),(4.472,3.27),(5.063,3.557),
          (7.97,4.058),(8.416,4.158),(8.498,4.304),(8.942,4.82),
          (9.176,5.433),(9.178,5.861),(9.02,6.15)],m['seat'],T,210,False)
    ring('Colour reveal',(0,0,6.286),9.281,8.425,1.24,m[accent],T,.168,223)
    ring('Cap seam',(0,0,6.911),8.762,7.08,.53,m['gap'],T,.175,236)
    points=[(8.593,6.555,0),(8.633,6.864,0),(8.603,7.114,0),
            (8.504,7.387,0),(8.323,7.614,0),(8.176,7.772,0),
            (8.075,7.833,.23),(7.959,7.907,1),(7.484,8.226,1),
            (6.647,8.501,1),(6.292,8.582,1),(6.121,8.616,.27),
            (6.062,8.651,0),(5.752,8.744,0),(5.21,8.81,0),
            (4.93,8.799,0),(4.43,8.71,0),(3.18,8.538,0),(2.282,8.479,0),(1.324,8.446,0)]
    rows=[]
    for r,d,amplitude in points:
        row=[]
        for a in steps(0,tau,416)[:-1]:
            g=amplitude*soft((.084-abs(sin(2*a)))/.061)
            row.append((r*cos(a),r*sin(a),d-.361*g))
        rows.append(row)
    # End in a single shallow fan. A densely sampled near-zero radius
    # collapses after 16-bit position quantisation on a 272 mm object.
    n=len(rows[0])
    verts=sum(rows,[])
    last=len(verts)-n
    faces=strips(len(rows),n)
    faces.extend((last+j,last+(j+1)%n,len(verts)) for j in range(n))
    faces.append(tuple(reversed(range(n))))
    mesh('Thumb pad',verts+[(0,0,8.431)],faces,m['cap'],flat=1)
    for angle in range(0,360,90):
        group('Witness groove',zero,Matrix.Rotation(radians(angle),3,'Z'))
        cord('Floor',[(r,0,d-.336) for r,d,k in points if k==1],.084,m['buttonwall'],9)
        end()
    end()


def console_keys(side):
    left=side<0
    y=-7.119
    x=side*117.512
    thumbstick(x,86.051 if left else 57.067,'blue' if left else 'orange')
    for i,c in enumerate('AXYB'):
        phi=i*pi/2
        u=x+8.657*cos(phi)
        z=(57.115 if left else 86.096)+8.361*sin(phi)
        press_key(u,y,z,3.984,'' if left else c,'ink',1.715,3.46,'touch' if left else 'button')
        if left:
            pad_arrow(u,y-1.739,z,i*90-90)
    group('Plus' if not left else 'Minus',(107.226*side,y,102.431),frame(F))
    for a in [0,90] if not left else [0]:
        panel('Recess',zero,6.419,2.293,.443,.093,m['gap'],.036,T,a)
        panel('Button',(0,0,.657),5.759,1.612,.222,1.47,m['button'],.188,T,a)
    end()
    u=side*110.355
    if not left:
        group('Home',(u,y,36.512),frame(F))
        disc('Cutout',zero,4.392,.21,m['gap'],T,.1,107)
        ring('Light pipe',(0,0,.212),4.174,3.591,.41,m['edge'],T,.166,123)
        disc('Home',(0,0,.531),3.606,1.188,m['button'],T,.24,126)
        group('Glyph',(0,0,1.147))
        prism('Roof',[(-2.269,.352),(0,2.013),(2.269,.352),(1.763,.352),
              (1.763,-1.637),(-1.763,-1.637),(-1.763,.352)],.039,m['gap'])
        panel('Window',(0,-.472,.023),.988,1.034,.048,.024,m['button'],.01,T)
        end()
        end()
    group('Capture' if left else 'C button',(u,y,36.512 if left else 24.56),frame(F))
    panel('Opening',zero,6.856,6.954,1.139,.165,m['gap'],.079,T)
    panel('Key',(0,0,.618),6.077,6.231,.81,1.419,m['button'],.295,T)
    if left:
        disc('Inset',(0,0,1.34),2.194,.059,m['rail'],T,.026,85)
        ring('Bead',(0,0,1.353),2.22,2.082,.067,m['alloy'],T,.029,103)
    else:
        lettering('C',(0,0,1.344),2.94,3.316,m['gap'],T,bold=True)
    end()


def joy_shell(side,y0,y1,bevel,finish):
    rows=[]
    for y,loss,inset in zip(steps(y0,y1,len(bevel)-1),bevel,[min(.67,q) for q in bevel]):
        # Smooth exterior return, reduced rounding on the magnetic rail.
        inner=100.586+inset
        w=136.-loss
        lo=.278+loss
        hi=115.074-loss
        row=[]
        for phi in steps(-pi/2,0,55):
            row.append((106.12+(w-106.12)*signed(cos(phi),.84),30.88+(30.88-lo)*signed(sin(phi),.84)))
        for phi in steps(0,pi/2,55):
            row.append((106.12+(w-106.12)*signed(cos(phi),.949),85.818+(hi-85.818)*signed(sin(phi),.949)))
        for phi in steps(pi/2,pi,12):
            row.append((inner+.77+.77*cos(phi),hi-.77+.77*sin(phi)))
        for phi in steps(pi,pi*1.5,12):
            row.append((inner+.77+.77*cos(phi),lo+.77+.77*sin(phi)))
        rows.append([(side*x,y,z) for x,z in row])
    sections('Grip',rows,m[finish],True,side>0)


def shoulder(side,label,profile_points,mat,upper=False):
    """Loft through a bent path around the outside of the grip.
    Trigger section turns down behind the rail, then curls back in.
    Angular taper and end returns leave room for the ejection button.
    """
    rows=[]
    for a in samples([0,.017,.049,.16,.41,.814,1.256,1.414,1.502,1.54],11):
        row=[]
        amount=soft(1-min(a,1.54-a)/.079)
        for radius,y in profile_points:
            # Slightly different return radii at the two extremes.
            f=(28.31-radius)/12
            rad=radius+(1.672+.051*f)*sin(a)**2
            if upper:
                rad+=2.281*soft(f)*sin(2*a)**2
            rad=mix(rad,22.713 if upper else 27.319,amount*(.211 if upper else .105))
            v=mix(y,7.892 if upper else -2.71,amount*.189)
            lift=6.081*soft((a-1.114)/.43)*soft((v-6.24)/8.54) if upper else 0
            row.append((side*(105.882+rad*sin(a)),v,87.632+rad*cos(a)+lift))
        rows.append(row)
    sections(label,rows,m[mat],True,side>0)


def triggers(s):
    group('Two stage shoulders')
    shoulder(s,'Rail lip',[(26.17,-5.11),(27.06,-4.786),(27.91,-3.04),(28.059,-1.51),
                           (28.09,.18),(27.92,1.199),(25.817,1.171),(25.396,-3.923)],'gap')
    shoulder(s,'Bumper',[(26.237,-4.892),(26.847,-4.799),(27.329,-4.578),
                          (27.773,-4.134),(28.087,-3.556),(28.281,-2.834),
                          (28.365,-1.714),(28.32,-.763),(28.274,-.345),(28.105,-.184),
                          (26.841,-.071),(25.644,-.46),(25.586,-4.301)],'button')
    shoulder(s,'Trigger well',[(27.98,-.25),(28.161,.131),(28.146,1.331),
                         (27.774,2.889),(26.047,5.776),(23.861,9.044),(22.786,12.231),
                         (19.43,12.926),(16.236,10.619),(15.47,8.989),(15.316,5.818),
                         (19.76,.028)],'joint',True)
    shoulder(s,'Trigger',[(26.129,.184),(27.691,.146),(28.123,.336),(28.196,1.132),
                         (28.006,2.249),(27.486,3.636),(26.891,4.669),(25.583,6.245),
                         (24.433,7.505),(23.406,9.066),(22.961,10.261),(22.568,11.732),
                         (22.281,13.196),(22.091,13.852),(21.779,14.257),(21.242,14.596),
                         (20.69,14.74),(20.121,14.77),(19.614,14.76),(18.812,14.66),
                         (18.176,14.441),(17.501,14.039),(16.907,13.563),(16.422,12.807),
                         (16.051,11.679),(15.863,10.603),(15.966,8.609),(16.247,7.014),
                         (17.703,5.484),(21.394,2.348)],'touch',True)
    lettering('ZR' if s>0 else 'ZL',(s*113.867,14.79,106.92),3.644,1.168,m['print'],B,s*24)
    panel('Eject recess',(s*107.368,7.106,95.671),9.811,8.153,1.99,.481,m['gap'],.23,B)
    panel('Release',(s*107.368,9.624,95.671),8.823,7.38,1.947,5.319,m['button'],1.827,B,steps=21)
    end()


def controller(s):
    group('Joy-Con 2 '+('L' if s<0 else 'R'))
    # Matched shells with the parting line running around the handhold.
    front=[2.51*(1-sqrt(max(0,1-(1-t)**5)))+.019*(1-t) for t in steps(0,1,30)]
    back=[5.866*(1-sqrt(max(0,1-t**2.29))) for t in steps(0,1,34)]
    joy_shell(s,-7.12,-.461,front,'shell')
    joy_shell(s,-.516,-.173,[.19,.161,.182,.161,.19],'joint')
    joy_shell(s,-.229,7.119,back,'shell')
    panel('Inboard seal',(s*100.401,0,57.746),.587,111.22,.276,12.91,m['joint'],.251,F)
    panel('Rail flash',(s*100.396,-5.977,57.176),.386,101.899,.19,.977,
          m['blue' if s<0 else 'orange'],.122,F)
    panel('Rail flash',(s*100.396,6.29,57.74),.374,100.43,.155,.741,
          m['blue' if s<0 else 'orange'],.136,B)
    console_keys(s)
    triggers(s)
    joy_marks(s)
    end()

def joy_marks(s):
    group('Rear identification',(s*106.72,7.128,71.413),frame(B,-90))
    cord('Capsule',[(u,v,.012) for u,v in outline(15.784,3.412,1.7,16)],.189,m['print'],8,True)
    lettering('Nintendo',(0,0,.013),13.779,2.098,m['print'],T,bold=True)
    panel('Rule',(10.001,0,0),.149,9.07,.051,.048,m['print'],.015,T)
    for i,t in enumerate(['Nintendo Co., Ltd.','Joy-Con 2 (R)' if s>0 else 'Joy-Con 2 (L)']):
        lettering(t,(18.474,3.147-i*1.442,.024),14.718,1.132,m['print'],T)
    lettering('NOM',(14.93,-1.252,.016),7.779,3.936,m['print'],T)
    lettering('NYCE',(22.612,-.369,.016),5.229,1.57,m['print'],T)
    for a in [-1,1]:
        panel('Box rule',(14.93,-1.252+2.496*a,0),7.891,.292,.109,.039,m['print'],.015,T)
    cord('Triangle',[(x,y,0) for x,y in [(26.32,-1.75),(31.52,-1.75),(28.92,2.614)]],.211,m['print'],6,True)
    lettering('R-NZ',(34.826,-.264,.017),5.679,2.759,m['print'],T)
    cord('Box',[(x+40.315,y-.125,0) for x,y in outline(4.397,4.044,.421,6)],.178,m['print'],6,True)
    lettering('KC',(40.315,-.125,.017),3.496,2.115,m['print'],T)
    lettering('CE',(46.546,0,.014),7.664,4.664,m['print'],T)
    for i,t in enumerate(['UK','CA']):
        lettering(t,(53.388,1.304-2.633*i,.012),4.619,2.342,m['print'],T)
    cord('Bin',[(x+59.511,y,0) for x,y in [(-1.307,1.068),(1.313,1.068),(1.064,-1.68),(-1.04,-1.68)]],
         .131,m['print'],6,True)
    panel('Recycling',(59.51,-3.064,0),4.192,.731,.119,.033,m['print'],.012,T)
    for a in [-41,41]:
        panel('Bin',(59.53,0,.014),.246,5.792,.104,.037,m['print'],.016,T,a,4)
    end()


def back_mark():
    group('Rear emblem',(0,6.967,65.471),frame(B))
    # Left half is outlined, right half is solid with a circular knockout.
    edge=[(-10.711,11.344)]
    for a in steps(pi/2,pi,24):
        edge.append((-15.687+5.711*cos(a),5.633+5.711*sin(a)))
    for a in steps(pi,1.5*pi,24):
        edge.append((-15.687+5.711*cos(a),-5.633+5.711*sin(a)))
    edge.extend([(-10.711,-11.344),(-10.711,-9.526)])
    for a in steps(1.5*pi,pi,24):
        edge.append((-15.375+4.187*cos(a),-5.339+4.187*sin(a)))
    for a in steps(pi,pi/2,24):
        edge.append((-15.375+4.187*cos(a),5.339+4.187*sin(a)))
    edge.append((-10.711,9.526))
    prism('Open half',edge,.036,m['brand'])
    panel('Divider',(-11.587,0,0),1.749,19.071,.066,.041,m['brand'],.013,T)
    disc('Left dot',(-15.806,4.666,.012),2.159,.058,m['brand'],T,.025,103)
    right=[(-8.261,11.344),(-8.261,-11.344)]
    for a in steps(-pi/2,0,26):
        right.append((-4.596+5.581*cos(a),-5.76+5.581*sin(a)))
    for a in steps(0,pi/2,26):
        right.append((-4.596+5.581*cos(a),5.76+5.581*sin(a)))
    disc_half=prism('Solid half',right,.041,m['brand'])
    recess(disc_half,disc('Knockout',(-3.889,-1.101,0),2.279,.511,m['gap'],T,.074,111))
    # Follow the round bowl and diagonal foot of the printed numeral.
    group('Numeral',(12.377,0,0))
    digit=[(-8.397,6.927),(-5.044,3.384)]
    for t in steps(0,1,36):
        digit.append((-5.044+9.282*t-1.048*t*t,3.535+11.852*t-10.977*t*t))
    for t in steps(0,1,24):
        digit.append((3.19+.729*t-3.789*t*t,4.392-5.433*t))
    digit.extend([(-8.263,-8.048),(-8.263,-11.27),(8.71,-11.27),(8.71,-6.739),
                  (.511,-6.739),(5.237,-2.69)])
    for t in steps(0,1,33):
        digit.append((5.308+6.336*t-4.907*t*t,-2.593+7.869*t+.949*t*t))
    for t in steps(0,1,50)[:-1]:
        k=1-t
        digit.append((6.711*k**3+3*4.377*k*k*t-3*3.407*k*t*t-8.397*t**3,
                      6.304*k**3+3*13.004*k*k*t+3*12.954*k*t*t+6.927*t**3))
    prism('Two',digit,.036,m['brand'])
    end()
    for title,n,y,w,h in [('NINTENDO',4.961,-17.699,3.121,3.362),('SWITCH',6.928,-24.317,5.857,6.221)]:
        for j,c in enumerate(title):
            lettering(c,((j-(len(title)-1)/2)*n,y,.021),w if c!='I' else w*.25,h,m['brand'],T,bold=True)
    end()


def kickstand(housing):
    group('Fold-out support',(0,6.92,0),frame(B))
    corners=[(-90.564,57.757,1.98),(-80.721,57.757,1.98),(-80.721,11.55,3.313),
             (80.721,11.55,3.313),(80.721,57.757,1.98),(90.564,57.757,1.98),
             (90.564,2.672,10.382),(6.728,2.672,.589),(5.938,4.248,.693),
             (-5.938,4.248,.693),(-6.728,2.672,.589),(-90.564,2.672,10.382)]
    group('Pocket',(0,0,-.826))
    slot=prism('Stand recess',eased_contour(corners,17),3.239,m['gap'])
    recess(housing,slot)
    end()
    group('Hinge cover',(0,0,-1.521))
    prism('Dark reveal',eased_contour(corners,17),1.586,m['gap'])
    end()
    keys=[]
    for i,(x,z,r) in enumerate(corners):
        a=1 if x>0 else -1
        dx=.358 if i in [1,2,3,4,7,8,9,10] else -.358
        keys.append((x+a*dx,z+(-.351 if z>9 else .351),r))
    group('Stand',(0,0,-.742))
    prism('U support',eased_contour(keys,19),1.584,m['stand'],.223,5)
    for s in [-1,1]:
        panel('Pivot slot',(85.747*s,56.943,.753),6.351,.231,.088,.047,m['rail'],.021,T)
    end()
    end()


def rim(housing):
    group('USB-C and audio')
    usb_c(housing,(38.184,.184,115.379),T)
    usb_c(housing,(0,-1.066,.534),D)
    headphone_jack(housing,(50.611,.064,115.379))
    cord('Headband',[(50.611+1.09*cos(t),2.761+1.092*sin(t),115.395) for t in steps(-.19,pi+.19,20)],
          .084,m['print'],8)
    for s in [-1,1]:
        panel('Ear',(50.611+s*.99,2.49,115.397),.566,1.35,.213,.051,m['print'],.012,T)
    end()
    group('Air outlet')
    for i in range(3):
        x=-12.036+16.621*i
        recess(housing,panel('Vent pocket',(x,.433,114.051),15.369,5.259,2.601,4.503,m['gap'],.164,T,steps=17))
        panel('Black core',(x,.433,112.206),15.33,5.229,2.592,.536,m['pore'],.128,T)
        for u in steps(-7.04,7.04,15):
            v=max(0,abs(u)-4.995)
            h=sqrt(2.573**2-v*v)*2
            panel('Fin',(x+u,.433,113.741),.37,h,.17,2.608,m['vent'],.164,T,steps=6,bevel=4)
    end()
    group('Volume and power')
    for x,w in [(-81.905,7.076),(-67.158,15.433)]:
        panel('Channel',(x,.524,115.347),w+.72,4.412,2.141,.297,m['gap'],.109,T)
        panel('Key',(x,.524,115.588),w,3.885,1.908,.723,m['button'],.334,T,steps=18)
    legend_power((-81.905,.468,115.919),1.148,m['gap'])
    for x in [-72.15,-62.196]:
        panel('Indicator',(x,.544,115.96),1.99,.292,.133,.031,m['gap'],.013,T)
    panel('Positive',(-62.196,.544,115.961),.292,1.99,.133,.031,m['gap'],.013,T)
    panel('Divider',(-67.158,.524,115.962),1.949,3.438,.443,.033,m['rail'],.013,T)
    group('Legend',(-67.158,3.489,115.369),Matrix.Rotation(radians(-8.13),3,'X'))
    lettering('VOLUME',zero,9.745,1.069,m['print'],T)
    end()
    indicator((-41.931,.532,115.393),1.771)
    cross_screw((-23.612,.532,115.39),T,1.203)
    panel('Microphone',(88.007,.191,115.386),.893,2.589,.439,.053,m['gap'],.017,T)
    end()
    group('Game card cover')
    panel('Cut line',(69.856,-1.391,115.332),26.684,8.713,1.431,.211,m['gap'],.103,T)
    panel('Cover',(69.856,-1.493,115.337),26.026,8.057,1.216,.25,m['shell'],.119,T)
    lettering('GAME CARD',(69.856,-.409,115.489),12.576,1.316,m['print'],T)
    for s in [-1,1]:
        route=[(69.856+13.188*s,2.918+4.032*sin(a),111.347+4.032*cos(a)) for a in steps(0,pi/2,32)]
        route.extend([(69.856+(11.754+1.434*cos(a))*s,6.967,110.377-1.434*sin(a))
                      for a in steps(0,pi/2,16)])
        cord('Cover seam',route,.136,m['gap'],9)
    panel('Lower seam',(69.856,6.954,108.943),23.829,.259,.124,.108,m['gap'],.045,B)
    panel('Lip',(69.856,6.972,108.839),14.79,1.046,.512,.179,m['joint'],.083,B)
    end()


def lower(housing):
    group('Air intake')
    for s in [-1,1]:
        x=41.052*s
        recess(housing,panel('Grille recess',(x,.224,1.449),41.404,6.669,2.18,3.679,m['gap'],.186,D))
        panel('Lining',(x,.227,2.887),41.25,6.58,2.079,.573,m['pore'],.184,D)
        for j in range(3):
            for i in range(18 if j!=1 else 19):
                w=(i-8.5-(.5 if j==1 else 0))*2.201
                ring('Honeycomb',(x+w,.224+(j-1)*1.91,1.937),1.346,1.026,1.776,m['vent'],D,.081,6)
        panel('Speaker',(77.378*s,-4.736,.587),16.183,1.876,.887,.222,m['gap'],.091,D,steps=14)
        for i in range(17):
            panel('Mesh',(77.378*s+(i-8)*.877,-4.743,.493),.182,1.439,.089,.089,m['vent'],.039,D,steps=4,bevel=2)
        cross_screw((11.894*s,-1.064,.512),D,1.248)
        disc('Guide hole',(16.336*s,-1.113,.492),2.083,.13,m['gap'],D,.059,87)
        ring('Dock cup',(16.336*s,-1.113,.429),1.83,1.29,.119,m['alloy'],D,.048,87)
        panel('Foot',(95.371*s,1.381,.421),2.271,5.416,1.038,.805,m['rubber'],.326,D)
    end()


def tablet():
    group('Console')
    # Asymmetric cross section. The cover glass breaks sharply to the
    # flat control edge, the back rolls away on a much larger radius.
    rows=[]
    for x,sh in [(-100.18,.664),(-100.151,.409),(-100.061,.223),(-99.946,.112),(-99.77,.029),(-99.57,0),
                 (99.57,0),(99.77,.029),(99.946,.112),(100.061,.223),(100.151,.409),(100.18,.664)]:
        row=[]
        for i,(sy,sz,r) in enumerate([(1,1,4.032),(-1,1,1.913),(-1,-1,1.814),(1,-1,3.934)]):
            q=r-sh
            for a in steps(i*pi/2,(i+1)*pi/2,24):
                row.append((x,(6.95-r if sy>0 else -6.79+r)+q*cos(a),
                            (115.379-r if sz>0 else .534+r)+q*sin(a)))
        rows.append(row)
    shell=sections('Console body',rows,m['housing'])
    flatten_mouth(shell)
    # Front glass is edge bonded. The inactive LCD retains its own
    # measured 16:9 outline and a narrow light trap under the rim.
    panel('Seal',(0,-6.701,57.518),195.832,108.148,1.307,.298,m['gap'],.132,F,steps=27)
    panel('Black surround',(0,-6.794,57.518),195.224,107.594,1.173,.29,m['bezel'],.126,F,steps=25)
    panel('7.9 inch LCD',(0,-6.946,57.518),174.886,98.373,.793,.021,m['display'],.009,F,steps=22)
    kickstand(shell)
    back_mark()
    rim(shell)
    lower(shell)
    end()


def model(variant):
    finishes()
    tablet()
    for s in [-1,1]:
        controller(s)
