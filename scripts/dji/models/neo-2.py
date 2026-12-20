"""Neo 2 exterior, with guards and without the optional transceiver.
Outer outline and upper lattice laid out from the orthogonal catalogue view.
"""


def neo_stay(name,path,width,depth,material='cage'):
    rows=[]
    points=[Vector(x) for x in path]
    for k,p in enumerate(points):
        along=(points[min(k+1,len(points)-1)]-points[max(0,k-1)]).normalized()
        x=Vector(T).cross(along).normalized()
        z=along.cross(x)
        rows.append([p+x*a+z*b for a,b in outline(width,depth,min(width,depth)*.31,5)])
    sections(name,rows,m[material])


def neo_duct(side,front):
    # The two shrouds meet on a short flat in the middle of each side.
    # The inside wall remains concentric. The outside flares at the top.
    profile=[(31.72,-9.67),(32.73,-9.27),(33.91,-8.29),(35.04,-6.64),
             (35.78,-4.83),(36.23,-2.12),(36.45,1.66),(36.45,2.42),
             (36.39,2.73),(36.16,2.88),(35.91,2.89),(35.61,2.71),
             (35.46,2.41),(35.11,-.06),(34.49,-2.39),(33.33,-4.86),
             (31.78,-6.42),(31.2,-6.61),(30.86,-6.44),(30.73,-5.72),
             (30.67,.83),(30.44,1.07),(30.11,1.07),(29.91,.81),
             (29.92,-8.39),(30.17,-9.21),(30.51,-9.52),(30.76,-9.67)]
    rows=[]
    for r,z in profile:
        row=[]
        for j in range(232):
            a=tau*j/232
            y=r*sin(a)
            if front:
                y=min(y,32.44+.25*(r-36.45))
            else:
                y=max(y,-32.44-.25*(r-36.45))
            x=side*max(-32.17+.17*(36.45-r),r*cos(a))
            row.append((x,y,z*.687+1.31))
        rows.append(row)
    mesh('Flared shroud',sum(rows,[]),strips(len(rows),232,True),m['base'],flip=side<0)
    # Thin braces connect the two shells radially at the rim.
    for a in (-122,-53,0,56,118):
        angle=radians(a) if side>0 else radians(180-a)
        group('Shroud tie',zero,Matrix.Rotation(angle,3,'Z'))
        panel('Radial tie',(32.58,0,-1.16),5.39,1.44,.63,6.74,m['lower'],.47,T,
              steps=4,bevel=3)
        end()
    for i in range(12):
        a=tau*i/12
        # Three larger ribs carry the bottom boss and nine thinner ones
        # occupy the remaining sectors of the open underside.
        group('Radial rib',zero,Matrix.Rotation(a,3,'Z'))
        w=2.24 if i%4==2 else .94
        neo_stay('Spoke',[(4.61,0,-10.91),(6.46,0,-10.71),
            (10.8,0,-10.14),(22.61,0,-7.91),(27.71,0,-6.68),
            (29.61,0,-5.87),(30.61,0,-4.69)],w,2.51,'base')
        if w>1:
            neo_stay('Rib inset',[(6.31,0,-11.94),(10.81,0,-11.38),
                (22.41,0,-9.17),(27.47,0,-7.98)],.73,.42,'trim')
        end()
    disc('Lower bearing',(0,0,-10.92),7.17,3.78,m['base'],D,.94,102)
    for j in range(3):
        angle=tau*j/3
        fastener((3.62*cos(angle),3.62*sin(angle),-12.77),D,1.21,'black')


def neo_fan(side,front):
    lathe('Column',zero,[(6.13,-11.64),(6.74,-11.21),(7.05,-10.46),
          (7.14,-9.63),(7.15,-5.93),(7.34,-5.69),(7.34,-5.13),
          (6.97,-4.93),(6.84,-3.24),(6.77,-3.11)],m['base'],T,92,False)
    # The bell, three blades and retainers rotate as a unit. The fixed
    # column, ducts and upper web remain on the airframe.
    group('Three-blade rotor')
    lathe('Bell',zero,[(6.32,-3.66),(6.65,-3.19),(6.76,-2.43),(6.75,-.54),
          (6.53,-.22),(5.81,.08),(5.31,.23),(4.99,.71)],m['rotor'],T,94,False)
    ring('Bell chamfer',(0,0,-2.84),6.766,6.48,.29,m['rim'],T,.047,80)
    for i in range(12):
        group('Bell window',zero,Matrix.Rotation(tau*i/12,3,'Z'))
        panel('Rotor vents',(6.734,0,-1.62),1.68,1.09,.41,.073,m['black'],.034,R,12,steps=4,bevel=2)
        panel('Winding',(6.78,0,-1.62),1.13,.54,.22,.038,m['coil'],.014,R,12,steps=4,bevel=2)
        end()
    disc('Hub centre',(0,0,1.74),5.74,3.87,m['prop'],T,.54,88)
    ring('Top ring',(0,0,3.66),5.09,3.98,.54,m['cap'],T,.16,76)
    disc('Axle cap',(0,0,3.68),3.94,.94,m['cap'],T,.31,78)
    for s in (-1,1):
        fastener((s*2.01,0,4.14),T,.93,'black')
    if front!=(side>0):
        seam('Pairing mark',[(4.51*cos(j*.084),4.51*sin(j*.084),3.96)
                            for j in range(9,28)],.26,'index')
    # Broad, rounded three-leaf silhouette, with a softer trailing edge
    # and a visibly thicker root. Pitch reduces toward the tip.
    hand=side*(1 if front else -1)
    for j in range(3):
        a=tau*j/3+(0 if side>0 else pi)+radians(2*hand)
        group('Broad leaf',zero,Matrix.Rotation(a,3,'Z'))
        table=[(5.38,2.31,-.41,.92),(7.41,3.74,-.21,.86),(15.93,5.29,.38,.68),
               (19.36,5.53,.27,.59),(21.88,5.04,-.67,.51),(24.17,4.66,-1.26,.44),
               (26.32,4.13,-1.86,.36),(27.44,3.28,-2.22,.32),
               (28.04,1.61,-2.76,.27),(28.31,.4,-2.99,.17)]
        rows=[]
        for x in knots(table,6):
            half,off,depth=profile(table,x)
            row=[]
            for k in range(42):
                t=k*tau/42
                u=cos(t)
                y=u*half
                pitch=.535-.0114*x
                z=1.94+.81*(1-u*u)+pitch*hand*y+sin(t)*depth
                row.append((x,y+hand*off,z))
            rows.append(row)
        sections('Blade shell',rows,m['prop'])
        end()
    fan_joint(side,front)
    end()


def neo_web(side):
    # Two nested hoops, supported by three radial webs and arched legs.
    for r,z,h in ((18.89,14.86,2.71),(28.98,12.53,2.73)):
        ring('Upper hoop',(0,0,z),r+.42,r-.54,h,m['cage'],T,.229,191)
    disc('Spider',(0,0,14.93),2.21,2.66,m['cage'],T,.72,73)
    for j in range(3):
        a=tau*j/3 if side>0 else pi-tau*j/3
        group('Web',zero,Matrix.Rotation(a,3,'Z'))
        neo_stay('Bridge',[(0,0,14.94),(4.91,0,14.96),(11.41,0,14.87),
            (15.01,0,14.58),(18.89,0,14.08),(25.87,0,12.91),(28.93,0,12.51),
            (30.73,0,11.83),(32.19,0,10.52),(33.17,0,8.71),(33.87,0,6.61),
            (34.31,0,4.13),(34.46,0,1.59)],1.11 if j else 1.48,2.76)
        end()
        # Three secondary clips land on the lower rim, between main stays.
        group('Latch',zero,Matrix.Rotation(a+pi/3,3,'Z'))
        neo_stay('Arch',[(28.63,0,12.61),(29.58,0,11.83),(30.68,0,10.58),
                 (31.63,0,8.31),(32.26,0,6.19),(32.71,0,3.96),(32.83,0,.98)],1.16,2.39)
        panel('Clip',(32.85,0,1.66),5.81,2.61,.97,2.11,m['cage'],.72,T,steps=5)
        end()


def neo_side(side):
    for front in (True,False):
        pos=(side*49.05,-28.27 if front else 37.05,18.44 if front else 22.21)
        group('Forward duct' if front else 'Aft duct',pos)
        neo_duct(side,front)
        neo_fan(side,front)
        neo_web(side)
        end()
    # Tie the two adjacent shrouds together with a radiused waist and
    # a pair of swept inner ribs. The negative space stays open.
    for s in (-1,1):
        radius=49.05+s*19.28
        rows=[]
        for y,w,off in [(-8.11,9.31,.21),(-5.89,7.24,1.39),(-3.47,5.76,2.43),
                (-1.19,4.02,3.76),(0,3.42,4.16),(1.19,4.02,3.76),
                (3.47,5.76,2.43),(5.89,7.24,1.39),(8.11,9.31,.21)]:
            rows.append([(side*(radius+off*s)-u,y+4.43,z+15.23+.086*y)
                         for u,z in outline(w,12.72,min(1.82,w*.38),9)])
        sections('Joining rib',rows,m['base'])
    panel('Central web',(side*49.05,4.43,18.26),44.83,4.57,1.76,9.68,m['base'],1.43,T)
    neo_stay('Divider',[(side*x,4.39,z) for x,z in ((29.32,21.22),(33.28,22.67),
                         (49.05,22.84),(65.13,22.61),(70.8,21.12))],2.17,4.64)
    for s in (-1,1):
        neo_stay('Gusset',[(side*18.33,4.42+10.92*s,14.88),(side*21.56,4.42+10.37*s,14.91),
                 (side*24.91,4.42+8.16*s,15.31),(side*31.73,4.42+2.21*s,15.73)],4.14,9.34,'base')
    # Small hollow triangular mouldings just in front of the blades.
    group('Corner fin',(0,0,16.64))
    outline_pts=[(44.26,-63.83),(46.52,-65.01),(47.81,-67.66),
        (48.39,-71.14),(49.12,-72.11),(50.42,-72.61),(51.71,-72.57),
        (53.24,-72.31),(54.29,-71.49),(67.91,-58.98),(70.38,-56.47),
        (72.19,-54.21),(73.69,-51.69)]
    neo_stay('Fin edge',[(x*side,y,0) for x,y in outline_pts],1.79,6.28,'wing')
    for x,y in ((51.46,-72.2),(58.04,-67.59)):
        neo_stay('Fin brace',[(side*x,y,0),(side*(x+4.11),y+5.03,0),
            (side*(x+6.64),y+8.41,0)],1.29,5.71,'wing')
    end()


neo_shell=[
    (-67.83,16.22,6.88,18.14,20.33,.47,.48),
    (-66.46,16.88,5.44,18.86,22.21,.51,.51),
    (-62.33,17.24,4.93,19.53,26.14,.55,.48),
    (-54.99,17.63,4.23,19.56,32.42,.61,.51),
    (-46.84,17.97,3.73,19.79,38.71,.63,.51),
    (-38.45,18.16,2.67,20.21,39.01,.57,.47),
    (-29.53,18.51,1.94,21.61,39.18,.51,.45),
    (-22.51,18.83,1.71,21.84,39.24,.53,.46),
    (-7.61,19.33,1.64,22.03,39.21,.51,.46),
    (4.61,19.52,1.61,22.07,39.17,.5,.47),
    (20.34,19.1,1.61,22.16,38.97,.52,.47),
    (37.47,18.76,1.88,22.17,38.77,.54,.48),
    (48.11,18.32,2.36,21.49,38.31,.58,.52),
    (55.06,17.82,2.97,20.82,38.27,.53,.57),
    (60.81,16.83,3.26,19.81,38.23,.6,.59),
    (65.81,15.92,3.68,19.17,37.88,.63,.61),
    (69.66,14.47,4.61,18.44,35.84,.65,.57),
    (71.44,12.68,6.02,17.92,30.41,.51,.46),
    (72.53,10.63,8.34,17.84,26.81,.45,.47)]


def neo_controls(shell):
    group('Power module')
    # The wide battery joint turns into longitudinal recesses and follows
    # the actual height of the moulded deck, even around the front corners.
    path=[]
    for side in (1,-1):
        for i in range(47):
            x=16.67*(i/46*2-1)
            y=-22.51+1.08*(x/16.67)**4 if side>0 else 55.27-2.78*(x/16.67)**4
            path.append(survey(neo_shell,x*side,y)[0])
        for j in range(58):
            y=(j/57-.5)*73.36*side+15.41
            x=16.71+.119*sin(j*pi/57)
            path.append(survey(neo_shell,x*side,y)[0])
    seam('Battery surround',path,.147,'joint',True)
    p,n=survey(neo_shell,6.36,-13.06)
    v=n.cross(Vector(R)).normalized()
    group('Power key',p,Matrix((v.cross(n),v,n)).transposed())
    panel('Key rebate',(0,0,-.24),9.21,6.84,2.21,1.02,m['joint'],.38,T)
    panel('Key',(0,0,.09),8.61,6.28,1.93,.84,m['shell'],.36,T)
    end()
    for i in range(4):
        p,n=survey(neo_shell,-1.62-2.66*i,-13.06)
        disc('LED rim',p,.74,.41,m['joint'],n,.19,37)
        disc('Capacity',p+n*.17,.54,.24,m['indicator'],n,.11,31)
    logo((0,38.66,38.83),10.97,m['white'],(0,.033,1))
    for side in (-1,1):
        group('Battery release',(side*19.31,4.11,25.86),frame((side,0,.137)))
        panel('Key channel',(0,0,-.77),19.14,9.77,3.43,2.71,m['joint'],.91,T)
        panel('Cell release',(0,0,.41),17.47,8.09,3.01,2.71,m['lower'],1.21,T)
        for j in range(-7,8):
            panel('Grip ridge',(j*.97,0,1.69),.49,5.31-.017*j*j,.22,.43,m['wing'],.201,T,
                  steps=4,bevel=3)
        end()
    group('Rear connection',(0,72.19,17.48))
    recess(shell,panel('Socket well',zero,14.79,7.16,2.69,12.42,m['gap'],.81,B))
    plate=panel('Socket carrier',(0,-3.16,0),14.42,6.84,2.61,6.48,m['base'],.63,B)
    usb_c(plate,(0,.08,0),B)
    for poly in plate.data.polygons:
        if poly.normal.y>.9999:
            poly.use_smooth=False
    end()
    end()


def neo_base():
    group('Belly')
    panel('Venturi',(0,2.67,3.17),29.11,80.32,5.73,5.11,m['base'],2.07,D)
    panel('Radiator',(0,2.67,.91),19.42,60.39,2.71,.64,m['trim'],.29,D)
    for j in range(-4,5):
        panel('Cooling fin',(2.18*j,2.69,.81),1.09,70.09,.52,1.61,m['base'],.34,D,steps=8)
    for side in (-1,1):
        for y in (-34.36,-4.57,34.31):
            fastener((side*12.23,y,1.04),D,1.19,'rim')
        panel('Rest',(side*11.44,59.63,3.72),2.34,16.75,1.13,6.93,m['base'],.87,D)
        panel('Rest pad',(side*11.44,59.63,.51),2.13,15.73,1.03,1.02,m['rubber'],.49,D)
        for i in range(4):
            panel('Side ridge',(side*16.05,i*14.62-20.21,6.14),4.16,8.37,1.92,4.46,m['base'],1.33,D)
    # The two tactile controls are at the edge of the floor on one side.
    for y in (5.36,16.87):
        panel('Underside key rim',(17.94,y,7.67),9.88,3.51,1.53,3.39,m['trim'],1.13,(.66,0,-.75))
        panel('Underside key',(18.88,y,6.44),8.82,2.76,1.31,1.41,m['wing'],.53,(.66,0,-.75))
    panel('IR stop',(0,43.41,2.59),8.76,4.17,1.91,3.09,m['base'],1.41,D)
    panel('IR shade',(0,43.41,1.02),6.71,2.93,1.34,.54,m['panel'],.23,D)
    for side in (-1,1):
        disc('IR glass',(side*1.43,43.41,.77),.91,.39,m['glass'],D,.16,44)
    panel('Lower port mount',(0,61.53,4.07),15.01,15.48,7.14,4.23,m['base'],1.57,D)
    sensor((0,61.53,2.39),D,5.13,2.31,'lower',divisions=103)
    end()


def neo_windows(side):
    group('Front shoulder',(side*31.82,-60.34,14.48),
          Matrix.Rotation(radians(side*5.14),3,'Z'))
    # A left display and a right ranging window. Both have a slim raised
    # rim and a separate inner face, unlike one continuous front visor.
    panel('Wing fairing',zero,34.88,15.04,3.52,11.71,m['wing'],2.61)
    # Recess the two unequal windows in a stepped elastomer gasket.
    panel('Bumper seal',(side*.66,-5.36,0),26.62,12.54,3.65,1.97,m['trim'],.89)
    panel('Window moulding',(side*.66,-5.43,0),25.74,11.58,3.27,2.06,m['base'],.91)
    if side<0:
        panel('Display bezel',(-1.03,-6.33,0),23.73,9.73,2.36,1.32,m['black'],.57)
        panel('Status display',(-1.03,-6.98,0),18.34,6.81,.67,.19,m['panel'],.073)
        face('Display cover',(-1.03,-7.086,0),17.94,6.48,.74,m['smoke'])
        panel('Tab',(10.71,-6.58,0),1.54,3.94,.66,.96,m['wing'],.32)
    else:
        panel('Rangefinder',(-1.84,-6.36,0),17.36,9.44,1.62,1.47,m['mirror'],.63)
        for j in (-1,1):
            x=-1.84+j*4.24
            panel('Receiver recess',(x,-7.098,0),6.91,7.71,1.45,.083,m['glass'],.03)
            disc('Return aperture',(x,-7.17,0),2.61,.13,m['black'],F,.059,76)
            optic('Range lens',(x,-7.24,0),1.84,.21,m['laser'],F,66,10)
        face('Laser filter',(-1.84,-7.52,0),17.18,9.18,1.58,m['filter'])
        panel('Light port',(9.63,-6.41,0),4.26,9.44,1.43,1.37,m['panel'],.54)
        panel('Join',(-1.84,-7.09,0),.23,8.81,.11,.15,m['joint'],.061,steps=4)
    end()
    # Rounded clip over the leading face. It meets the forward leg
    # of the upper hoop, and leaves both triangular apertures open.
    neo_stay('Front bridge',[(side*x,y,z) for x,y,z in [(28.44,-63.09,21.36),
             (30.02,-61.84,22.17),(30.32,-59.46,23.41),(31.19,-56.05,24.24),
             (32.73,-54.47,25.69),(34.79,-52.77,29.93)]],3.28,2.43,'cage')
    neo_stay('Clip return',[(side*x,y,z) for x,y,z in [(29.83,-63.31,21.61),
             (33.56,-63.99,21.86),(45.41,-63.97,21.61),
             (50.31,-62.87,21.27),(54.41,-60.93,21.09)]],4.08,2.43,'cage')
    # Inside fillets extend only as far as the circular opening.
    for rear in (True,False):
        s=1 if rear else -1
        y=37.05 if rear else -28.27
        rows=[]
        for i in range(37):
            t=i/36
            xx=14.03+.06*t
            yy=(16.48+(10.26 if rear else 16.57)*t)
            outside=49.05-sqrt(max(.01,32.22**2-min(32.21,yy)**2))
            w=outside-xx
            rows.append([((xx+outside)*.5*side-a,y+s*yy,(17.84 if rear else 14.72)+b)
                         for a,b in outline(w,12.21,2.49,11)])
        sections('Shoulder',rows,m['wing'],reverse=not rear)


def neo_camera():
    group('Neo camera',(0,-56.45,15.74),Matrix.Diagonal((1.03,1.01,1.017)))
    pod=[
        (-11.83,6.48,-7.39,-.46,7.43,.64,.66),
        (-11.04,7.41,-8.81,-.14,8.77,.61,.62),
        (-9.41,8.16,-9.96,0,9.84,.58,.59),
        (-4.19,8.64,-10.96,0,10.88,.49,.62),
        (1.67,8.73,-11.27,.24,11.63,.47,.6),
        (5.64,8.25,-10.77,.26,11.81,.54,.66),
        (9.74,7.51,-9.91,.43,10.17,.71,.72),
        (12.41,5.26,-7.18,.44,7.39,.78,.81)]
    group('Tilting camera')
    skin('Optics module',pod,m['gimbal2'],10,174)
    seam('Camera cap',[air_point(profile(pod,-2.72),-2.72,j*tau/124) for j in range(124)],
         .103,'black',True)
    lathe('Lens hood',zero,[(6.46,10.83),(7.02,11.27),(7.13,11.86),(7.11,12.62),
          (6.72,12.96),(6.31,13.04),(6.08,12.87),(5.96,11.36)],m['black'],F,144)
    panel('Outer mask',(0,-11.74,0),12.98,12.97,5.22,.94,m['glass'],.39)
    ring('Retainer',(0,-12.21,0),6.11,5.62,.86,m['alloy'],F,.179,103)
    optic('Objective',(0,-12.23,0),5.74,1.31,m['main'],F,168,32)
    for j,(r,y) in enumerate([(5.98,-12.65),(5.78,-12.73),(5.49,-12.78)]):
        ring('Optical thread',(0,y,0),r,r-.094,.117,m['rim' if j==1 else 'black'],F,.018,144)
    for side in (-1,1):
        disc('Pitch axle',(side*8.46,-.22,0),6.26,1.13,m['alloy'],(side,0,0),.27,92)
    joint('camera-pitch',(0,-.22,0))
    end()
    disc('Roll drum',(0,12.19,1.37),9.94,9.42,m['black'],B,1.02,115)
    disc('Roll plate',(0,15.51,1.37),9.62,4.57,m['gimbal'],B,.89,107)
    panel('Suspension',(0,14.84,10.41),25.87,17.53,4.26,7.61,m['gimbal'],1.63,B)
    group('Strain relief')
    for j in range(-3,4):
        x=j*1.31
        seam('Flexible lead',[(x,10.6,8.12),(x,11.9,11.19),(x,13.75,13.51),
             (x,15.68,14.21),(x,17.21,13.72),(x,18.94,11.6)],.397,'rubber')
    end()
    for j in range(-2,3):
        panel('Exhaust',(j*2.49,6.45,11.49),1.28,7.41,.61,1.23,m['black'],.52,T,steps=5)
        panel('Vent',(2.49*j,2.36,-10.99),1.16,7.71,.55,1.21,m['black'],.47,D,steps=5)
    for side in (-1,1):
        n=(side,0,0)
        disc('Pitch drive',(side*9.03,-.22,0),8.89,4.36,m['rotor'],n,.59,112)
        disc('Pitch disc',(side*11.46,-.22,0),8.16,2.92,m['gimbal'],n,.54,109)
        disc('Pitch cover',(side*13.21,-.22,0),7.76,2.67,m['black'],n,.52,103)
        rows=[]
        for y,x,w,z,h in [(-1.91,12.42,1.96,0,9.52),(1.17,12.38,2.51,.52,12.19),
                (6.43,12.15,2.93,1.34,13.62),(10.71,11.91,3.16,2.71,14.21),
                (14.11,10.54,3.86,3.66,13.42),(16.61,8.17,4.82,4.83,12.84)]:
            rows.append([(side*x-u,y,z+v) for u,v in outline(w,h,1.26,11)])
        sections('Pitch support',rows,m['black'])
    end()


def neo_body():
    group('Neo centre')
    shell=skin('One piece body',neo_shell,m['shell'],7,164)
    shell.data.materials.append(m['lower'])
    for poly in shell.data.polygons:
        if poly.normal.z<-.002:
            poly.material_index=1
    recess(shell,panel('Open chin',(0,-58.47,13.17),29.72,41.16,6.47,36.86,m['black'],1.84))
    recess(shell,panel('Upper yoke relief',(0,-62.93,34.91),29.27,32.44,5.77,29.84,m['black'],1.18,T))
    panel('Camera bed',(0,-40.23,19.04),29.24,26.33,4.64,4.69,m['black'],1.51)
    for s in (-1,1):
        neo_windows(s)
        seam('Side split',[(s*profile(neo_shell,y)[0],y,profile(neo_shell,y)[2])
                           for y in knots(neo_shell) if -57<y<70],.12,'joint')
    sensor((0,63.93,38.78),(0,.138,.99),5.61,3.12,'joint',divisions=129)
    neo_controls(shell)
    neo_base()
    neo_camera()
    end()


def model(variant):
    airframe_finish('a2a2a5','858689','929397','38383b')
    m['base']=paint('Neo shroud','898a8d',.462,.097,.162)
    m['cage']=paint('Neo safety hoops','76767a',.443,.136,.152)
    m['trim']=paint('Neo lower ribs','505154',.446,.171,.15)
    m['filter']=clear_finish('IR filter','161418',.76,.16)
    m['smoke']=clear_finish('Status cover','424444',.34)
    m['coil']=paint('Copper windings','704434',.39,.66)
    m['laser']=paint('Range optics','251e29',.21,.36,coat=.32)
    m['index']=paint('Orange hub index','fe9437',.37,.051)
    m['joint']=paint('Pack seam','3e3f41',.41,.173)
    m['panel']=paint('Neo display','252526',.276,.08,coat=.124)
    m['mirror']=paint('Laser window','202023',.239,.082,coat=.27)
    m['print']=paint('Moulded text','b9babc',.458,.181)
    for s in (-1,1):
        neo_side(s)
    neo_body()
