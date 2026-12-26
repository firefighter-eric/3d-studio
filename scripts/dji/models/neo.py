"""DJI Neo, first generation, fitted with removable top guards.
Plan derived from the top and belly product views. Motor stations, the
three-legged spider and the narrow, open gimbal are specific to this model.
"""


def neo_rib(name, path, width, thick, material):
    pts = [Vector(p) for p in path]
    rows = []
    for k,p in enumerate(pts):
        t = (pts[min(k+1,len(pts)-1)]-pts[max(0,k-1)]).normalized()
        across = Vector(T).cross(t).normalized()
        normal = t.cross(across)
        rows.append([p+across*x+normal*y for x,y in outline(width,thick,min(width,thick)*.32,4)])
    sections(name, rows, m[material])


def first_guard(side, front):
    # Rolled airfoil wall. At the waist, front and rear duct share a flat web.
    path = [(28.91,-7.14),(29.38,-7.38),(29.82,-7.21),(30.57,-6.29),
            (32.04,-3.09),(33.41,1.24),(33.83,3.71),(33.9,4.37),
            (33.79,4.87),(33.46,5.04),(32.81,5.01),(32.52,4.64),
            (32.29,3.33),(31.33,.33),(29.33,-4.76),(28.79,-6.26),(28.76,-6.94)]
    rows = []
    sign = 1 if front else -1
    for r,z in path:
        row = []
        for j in range(216):
            a = j*tau/216
            x = max(-29.34+.24*(33.9-r), r*cos(a))
            y = min(31.05-.57*(33.9-r), r*sin(a))
            row.append((x*side,y*sign,z))
        rows.append(row)
    mesh('Neo duct lip',sum(rows,[]),strips(len(rows),216,True),m['wing'],flip=side*sign<0)
    ring('Single inner safety hoop',(0,0,10.31),19.17,17.97,2.31,m['guard'],T,.27,164)
    disc('Spider crown',(0,0,12.33),2.22,2.22,m['guard'],T,.88,55)
    # The upper lattice legs do not align with the load-bearing ribs underneath.
    for i,theta in enumerate((-51,-127,86)):
        a = radians(theta if side==1 else 180-theta)*sign
        group('Guard bow',zero,Matrix.Rotation(a,3,'Z'))
        neo_rib('Guard arch',[(0,0,12.4),(4.1,0,12.39),(11,0,11.91),
               (18.6,0,10.37),(24,0,9.02),(28.4,0,7.23),(30.6,0,6.21),
               (31.67,0,5.48),(32.7,0,4.16)] if i!=2 else
               [(0,0,12.42),(8,0,12.17),(18.6,0,10.31),(24,0,9.04),
                (29,0,7.35),(31.45,0,6.86)],1.96 if i==0 else 1.53,2.43,'guard')
        if i!=2:
            neo_rib('Snap return',[(30.6,0,6.11),(32.48,0,5.54),(33.18,0,4.23),
                (32.78,0,1.09),(30.41,0,-4.51),(29.84,0,-5.53)],4.84,1.61,'guard')
            panel('Guard lock',(32.46,0,1.23),2.78,1.21,.49,1.06,m['lower'],.24,R,steps=6)
        end()
    for i in range(3):
        a = radians(2+120*i)
        if side<0: a=pi-a
        group('Motor support',zero,Matrix.Rotation(sign*a,3,'Z'))
        neo_rib('Hollow spoke',[(4.8,0,-9.84),(8.5,0,-9.28),(26,0,-6.89),
                (28.29,0,-6.63),(29.83,0,-5.76)],3.31,2.96,'wing')
        neo_rib('Spoke channel',[(6.5,0,-11.11),(10,0,-10.53),(27.88,0,-8.11)],
                1.41,.42,'groove')
        end()
    disc('Moulded motor mount',(0,0,-9.1),6.34,7.41,m['lower'],T,.92,78)
    disc('Axle foot',(0,0,-12.34),5.81,1.45,m['wing'],D,.46,76)
    for j in range(3):
        a = tau*j/3+.48
        fastener((3.14*cos(a),3.14*sin(a),-13.08),D,1.28,'rim')


def first_rotor(side,front):
    hand = side*(1 if front else -1)
    group('Rotor assembly',zero,Matrix.Rotation(radians(8*hand+side*15),3,'Z'))
    lathe('Motor bell',zero,[(5.71,-7.04),(6.18,-6.58),(6.23,-5.83),
           (6.19,-2.19),(5.91,-1.46),(5.39,-1.18),(4.67,-.79)],m['rotor'],T,96,False)
    ring('Turned motor band',(0,0,-5.45),6.28,6,.58,m['rim'],T,.09,84)
    disc('Blade seat',(0,0,.15),5.19,3.66,m['prop'],T,.64,86)
    disc('Hub washer',(0,0,1.92),4.14,1.24,m['cap'],T,.41,88)
    for s in (-1,1):
        fastener((s*2.24,0,2.47),T,.94,'black')
    if hand>0:
        seam('Blade key',[(4.44*cos(t*.1),4.44*sin(t*.1),1.96) for t in range(13,21)],.17,'mark')
    # Broad, swept roots and the characteristic near-flat nose of the 2 inch blades.
    table = [(4.32,2.31,0,.95),(6.2,3.79,-.19,.83),(9.63,5.17,-1.41,.65),
             (15.84,6.22,-2.76,.49),(19.9,5.73,-2.47,.38),(23.57,4.77,-2.21,.27),
             (24.69,3.53,-2.23,.22),(25.18,1.59,-2.31,.18),(25.27,.23,-2.42,.084)]
    for i in range(3):
        group('Neo propeller leaf',zero,Matrix.Rotation(tau*i/3,3,'Z'))
        rows=[]
        for x in knots(table,6):
            half,off,thick = profile(table,x)
            row=[]
            for j in range(36):
                a = j*tau/36
                u = cos(a)
                v = half*u
                z = .74+.92*(1-u*u)+hand*v*(.52-.013*x)+thick*sin(a)*(1+.23*hand*u)
                row.append((x,v+off*hand,z))
            rows.append(row)
        sections('Neo composite airfoil',rows,m['prop'])
        end()
    fan_joint(side,front)
    end()


def first_side(side):
    for front in (True,False):
        sign = -1 if front else 1
        center = (side*44.6,sign*31.1,19.4 if front else 23.18)
        group('Front fan' if front else 'Rear fan',center)
        first_guard(side,front)
        first_rotor(side,front)
        end()
        # Smooth triangular gussets spread out into the ducts.
        for y0,y1,wide in [(1.13,23.1,11.4),(41.5,55.46,8.63)]:
            rows=[]
            for k in range(29):
                y = y0+(y1-y0)*k/28
                outside = 44.6-sqrt(max(0,29.34**2-(y-31.1)**2))
                inside = 13.1
                cx = (outside+inside)*.5
                h = wide*(1-.24*k/28)
                if y0>40: h *= 1-.84*(k/28)**6
                rows.append([(cx*side-x,sign*y,center[2]-1.22+v)
                            for x,v in outline(max(1,outside-inside),h,1.09,9)])
            sections('Wing root',rows,m['wing'],reverse=sign<0)
    panel('Waist spar',(side*44.6,0,20.61),37.2,4.8,1.94,8.94,m['wing'],1.48,T)
    for k in (-1,1):
        neo_rib('Spar taper',[(side*15,0,19.65),(side*24,k*.46,19.44),
                (side*32,k*1.22,20.24),(side*40,k*1.24,21.03)],4.54,10.11,'wing')
    neo_rib('Guard join',[(side*26.2,0,26.57),(side*31,0,27.27),(side*44.6,0,27.31),
                (side*58,0,27.66),(side*61.21,0,26.54)],1.63,2.81,'guard')
    # A lowered clip carries the high rear hoop across to the front guard.
    neo_rib('Latch at waist',[(side*46.75,-4.1,27.86),(side*46.8,-1.2,27.17),
                 (side*46.8,1.4,29.45),(side*46.96,4.4,31.19)],1.94,2.69,'guard')
    for k in (-1,1):
        neo_rib('Snap bridge',[(side*47,k*2,27.87),(side*54,k*2.1,27.24),
             (side*59,k*2.71,25.91),(side*61.51,k*5.63,23.47),(side*61.58,k*6.13,20.65)],1.47,2.29,'guard')


neo_one_shell = [
    (-64.2,10.6,12.4,22,31.22,.56,.46),(-62.1,13.1,11.1,23.7,36.76,.55,.45),
    (-58,14.82,10.44,26.58,40.51,.54,.43),(-49,15.52,9.41,27,45.31,.51,.46),
    (-43,15.81,8.3,26,46.78,.47,.51),(-33,16.12,7.52,25.46,47.44,.51,.51),
    (-20,16.58,7.66,25.57,47.72,.46,.6),(-5,17.17,8.11,25.98,47.85,.48,.61),
    (16,17.48,8.36,26.29,47.76,.55,.61),(38,17.1,8.5,26.85,47.47,.54,.56),
    (49,16.18,9.02,26.22,46.62,.54,.57),(55,14.81,9.79,26.62,44.88,.61,.57),
    (58.51,11.17,11.52,26.14,42.44,.56,.68),(59.02,8.2,15.84,26.41,37.71,.54,.68)]


def first_camera():
    # Black tilting barrel sits between the two cheeks of the white nose.
    panel('Gimbal back wall',(0,-44.18,25.66),20.52,31.87,4.43,4.08,m['black'],1.29)
    for s in (-1,1):
        n=(s,0,0)
        disc('Pitch servo',(9.86*s,-53.64,24.73),8.76,2.09,m['rim'],n,.45,108)
        ring('Drive flange',(9.53*s,-54.07,24.73),8.64,6.79,.86,m['gimbal'],n,.28,94)
    group('Single-axis camera',(0,-54.07,24.73))
    disc('Pitch barrel',zero,10.22,17.18,m['gimbal2'],R,1.24,126)
    panel('Objective body',(0,-3.14,0),16.81,15.95,5.46,11.73,m['gimbal2'],1.46)
    for j in range(-3,4):
        panel('Vent',(j*1.92,1.43,10.17-.032*j*j),.77,5.1,.37,.57,m['gap'],.18,T,steps=4)
    lathe('Lens shroud',zero,[(7.03,7.68),(7.68,8.72),(7.6,9.91),(7.11,10.42),
          (6.45,10.39),(6.27,10.08),(5.92,9.8),(5.71,8.71)],m['black'],F,136)
    for i in range(4):
        r=6.61-i*.37
        ring('Lens step',(0,-10.23+.14*i,0),r,r-.31,.34,m['alloy' if i==0 else 'iris'],F,.042,128)
    optic('Neo objective',(0,-9.93,0),5.48,.98,m['main'],F,152,26)
    joint('camera-pitch')
    end()


def first_belly(body):
    group('Belly cartridge')
    panel('Battery seal',(0,15,9.02),30.1,81.93,5.48,6.89,m['groove'],2.73,D)
    panel('Battery pack',(0,15,8.34),29.48,80.79,5.18,9.91,m['lower'],2.93,D)
    panel('Latch surround',(0,-15.42,3.87),12.71,13.22,2.52,1.69,m['gap'],.49,D)
    panel('Cell catch',(0,-15.42,3.22),11.64,12.21,2.13,1.76,m['wing'],.68,D)
    for j in range(3):
        panel('Release bar',(0,-16.02+j*2.43,2.21),9.51,1.26,.53,.81,m['shell'],.29,D)
    panel('Belly fairing',(0,-31.67,8.46),28.83,21.08,4.66,12.73,m['shell'],2.74,D)
    panel('IR window recess',(0,-33.72,2.16),23.26,8.92,4.37,1.56,m['groove'],.68,D)
    for s in (-1,1):
        sensor((s*6.51,-33.72,1.58),D,2.81,1.27,'lower')
        panel('Front landing boss',(s*12.49,-24.72,4.72),2.92,7.46,1.12,9.44,m['lower'],1.17,D)
        fastener((s*12.24,-43.87,10.29),D,1.16)
    disc('Range emitter',(0,-33.72,1.09),1.24,.58,m['glass'],D,.17)
    panel('Rear skid',(0,51.87,2.76),17.61,4.31,1.58,5.52,m['lower'],1.14,D)
    usb_c(body,(0,59.02,27.17),B)
    end()


def first_deck():
    group('Mode selector',(0,-28.11,47.42))
    panel('Selector moulding',(0,0,-1.36),20.74,27.63,2.63,3.15,m['shell'],.31,T)
    panel('Key line',(0,0,.25),20.52,27.43,2.45,.37,m['groove'],.13,T)
    panel('Control membrane',(0,0,.18),20.14,27.11,2.28,.64,m['shell'],.24,T)
    panel('Shutter well',(0,-9.32,.47),10.17,5.03,1.43,.27,m['groove'],.076,T)
    panel('Shutter',(0,-9.32,.73),9.41,4.42,1.28,.7,m['shell'],.214,T)
    for j in range(4):
        disc('Level indicator',((j-1.5)*2.56,9.21,.51),.53,.12,m['indicator'],T,.052,36)
    ring('Cell icon',(5.89,9.21,.5),.69,.42,.081,m['mark'],T,.019,32)
    for j in range(6):
        x,y = (j%3-1)*5.74, -2.46+(j//3)*5.63
        if j in (0,2,3):
            ring('Orbit glyph',(x,y,.54),1.18,.94,.06,m['mark'],T,.018,32)
            disc('Target',(x,y,.53),.37,.048,m['mark'],T,0,20)
        else:
            for s in (-1,1):
                panel('Track glyph',(x+s*1.06,y,.53),.27,2.29,.13,.07,m['mark'],.018,T,steps=3,bevel=2)
            panel('Track dot',(x,y,.53),.92,1.02,.39,.071,m['mark'],.02,T,steps=4)
    end()
    logo((0,36.71,47.65),9.61,m['white'],(0,.029,1))
    p,n = survey(neo_one_shell,0,47.34)
    panel('Power switch seal',p,10.33,6.64,1.92,.51,m['groove'],.22,n)
    panel('Power switch',p+n*.177,9.94,6.24,1.8,.72,m['shell'],.32,n)
    for s in (-1,1):
        lettering('NEO',(s*16.22,-32.41,28.73),7.1,2.65,m['mark'],(s,-.035,.088),bold=True)
        seam('Tool split',[(s*profile(neo_one_shell,y)[0],y,profile(neo_one_shell,y)[2])
            for y in knots(neo_one_shell) if -61<y<56],.074,'groove')


def model(variant):
    airframe_finish('dedee1','c4c6c9','d5d6d9','33343a')
    m['guard']=paint('First generation guard','e2e3e5',.44,.07,.115)
    m['groove']=paint('Pearl grey seam','898c92',.57,.08)
    m['mark']=paint('Silkscreen','6f747d',.48,.14)
    for side in (-1,1):
        first_side(side)
    shell=skin('Neo monocoque',neo_one_shell,m['shell'],7,156)
    recess(shell,panel('Open gimbal channel',(0,-58.83,24),20.77,33.18,2.26,62,m['black'],.79,T))
    first_camera()
    first_deck()
    first_belly(shell)
