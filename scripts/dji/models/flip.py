"""DJI Flip exterior. Millimetres. The fore and aft shrouds have different
track widths, opposite cant and independent upper and lower webs. This study
depicts the unfolded product, using the two views in the Flip manual.
"""


def flip_hub(side,front):
    # The dark inner assembly is separated from the guard plates by two
    # narrow collars. The propeller leaves sit between both sets of spokes.
    lathe('Motor exterior',zero,[(6.9,-5.85),(7.4,-5.55),(7.94,-4.81),(8.06,-4.51),
          (8.06,-3.74),(7.83,-3.51),(7.87,2.64),(7.73,3.01),
          (7.42,3.37),(7.31,4.51),(6.91,5.11)],m['rotor'],T,112,False)
    for h in (-3.71,3.29):
        ring('Turned band',(0,0,h),8.08,7.11,.51,m['rim'],T,.16,76)
    disc('Base plate',(0,0,-6.08),10.39,2.59,m['shell'],D,.85,128)
    ring('Base rebate',(0,0,-7.35),4.31,3.79,.69,m['rim'],D,.18,80)
    disc('Lower pad',(0,0,-7.41),3.86,1.07,m['lower'],D,.47,91)
    fastener((0,0,-7.96),D,1.56,'steel')
    disc('Hub shoulder',(0,0,5.19),8.72,1.18,m['alloy'],T,.42,96)
    plate=disc('Hub moulding',(0,0,6.61),10.3,2.39,m['shell'],T,.96,128)
    for i in range(3):
        group('Flange top',zero,Matrix.Rotation(tau*i/3,3,'Z'))
        fastener((0,6.28,7.76),T,1.41,'steel')
        # Curved slot on the other half of this sector.
        group('Relief',zero,Matrix.Rotation(pi/3,3,'Z'))
        rows=[]
        for z in (4.73,8.45):
            rows.append([((6.31+y)*sin(x/6.31),(6.31+y)*cos(x/6.31),z)
                         for x,y in outline(6.93,1.88,.93,9)])
        recess(plate,sections('Air slot',rows,m['black']))
        end()
        end()
    for f in plate.data.polygons:
        if abs(f.normal.z)>.9999:
            f.use_smooth=False
    ring('Axle bezel',(0,0,7.76),3.94,2.56,.69,m['lower'],T,.21,76)
    disc('Axle seal',(0,0,7.86),2.64,.64,m['shell'],T,.23,64)
    fastener((0,0,8.17),T,1.12,'steel')
    angle=(55.93 if front else -45.1) if side>0 else (124.07 if front else 225.1)
    for i in range(2):
        a=angle+180*i
        root=(8.12*cos(radians(a)),8.12*sin(radians(a)),0)
        blade(root,a,44.97,side*(1 if front else -1),14.71,marks=0)
        disc('Fold pin',root,2.68,3.13,m['prop'],T,.44,55)


def flip_guard(side,front):
    # Reprojected from the plan and both profiles on pp. 14–15. The rims
    # slope down towards one another. Keep the 280 × 233 mm envelope
    # measured at the outer tangent of the rolled rim.
    pitch=radians(-2.64 if front else 2.21)
    reach=57.44*cos(pitch)+.51*abs(sin(pitch))
    p=Vector((side*(82.54 if front else 59.84),
              (reach-116.5) if front else (116.5-reach),27.07 if front else 26.31))
    tilt=Matrix.Rotation(pitch,3,'X')
    angle=radians(20.98 if front else -33.67)
    if side>0:
        angle=pi-angle
    group('Fore cage' if front else 'Aft cage',p,tilt)
    lathe('Rolled guard',zero,[(54.96,-5.37),(55.32,-5.34),(55.91,-5.04),(56.62,-4.34),
          (57.11,-3.17),(57.35,-1.93),(57.44,-.51),(57.46,2.83),
          (57.42,4.92),(57.24,5.61),(56.81,5.94),(56.13,6.09),
          (55.03,6.08),(54.73,5.79),(54.64,5.14),(54.55,-4.89),(54.65,-5.21)],
          m['rimWhite'],T,304)
    ring('Rim split',(0,0,4.94),57.45,57.17,.173,m['join'],T,.047,256)
    flip_hub(side,front)
    for i in range(16):
        az=angle+tau*i/16
        for upper in (True,False):
            # The lower layer lines up with the front bridge, while the
            # rear anchor row is staggered slightly around the rim.
            phase=az if upper else az+side*radians(.41 if front else 2.31)
            z=5.67 if upper else -5.19
            group('Spoke',zero,Matrix.Rotation(phase,3,'Z'))
            if not upper or i!=0:
                # Small moulded anchors cradle the ends of each carbon rod.
                disc('Carbon strut',(31.86,0,z),.422,45.74,m['carbon'],R,0,16)
                disc('Spoke collar',(10.12,0,z),.887,2.78,m['lower'],R,.21,20)
                panel('Rim socket',(54.5,0,z),4.54,2.36,.84,2.89,m['rimWhite'],
                      .69,T if upper else D,steps=5,bevel=3)
                disc('Spoke ferrule',(53.29,0,z),.736,2.12,m['rimWhite'],R,.18,20)
                if not upper:
                    panel('Underside lug',(55.11,0,-5.63),3.15,4.09,.91,2.27,
                          m['rimWhite'],.67,D,steps=5,bevel=3)
            else:
                stations=[(0,4.91,2.26,.64,0,0),(.1,5.11,2.41,.5,0,0),
                          (.59,4.91,2.94,.56,0,.21),(.84,4.74,3.31,.46,0,.23),
                          (.94,5.7,3.95,.39,0,.29),(1,7.29,4.54,.42,0,.33)]
                tapered_arm((7.32,0,6.14),(56.72,0,5.14),stations,'shell','Bridge',48)
                panel('Index',(32.82,0,7.44),.26,4.82,.11,.54,m['join'],.09,T,steps=4)
            end()
    end()
    mount=p+tilt @ Vector((55.46*cos(angle),55.46*sin(angle),5.08))
    # Keep both pivots inboard of the guard. Only the short joint
    # crosses the edge of the ring to meet the structural spoke.
    pivot=Vector((side*(23.91 if front else 8.37),-30.46 if front else 17.43,34.02))
    length=12.46 if front else 10.91
    group('Folding hinge',pivot)
    disc('Hinge barrel',zero,5.66,length,m['lower'],B,.92,81)
    disc('Pivot shell',zero,5.85,length-2.9,m['wing'],B,.67,92)
    for k in (-1,1):
        fastener((0,k*(length*.5+.025),0),(0,k,0),1.43,'edge')
    end()
    tapered_arm(mount,pivot,[(0,8.67,5.81,.46,0,0),(.26,8.23,6.12,.41,0,.39),
              (.71,10.46,8.64,.44,0,.44),(1,12.78,9.61,.63,0,0)],'wing','Joint',52)
    if front:
        # The two feet are staggered along the circumference, visible in
        # the underside drawing. The pads still sit on one ground plane.
        phi=radians(-54.5 if side>0 else 213.17)
        direction=Vector((cos(phi),sin(phi),0))
        floor=p+direction*56.52
        group('Guard foot',(floor.x,floor.y,0),Matrix.Rotation(phi,3,'Z'))
        rows=[]
        for z,w,h,x,r in [(.26,5.41,9.09,3.96,1.42),(.58,5.64,9.48,4.2,1.55),
            (1.21,5.83,9.79,4.22,1.58),(18.47,6.63,11.04,4.33,1.86),
            (22.45,6.91,11.67,4.31,1.91),(23.74,7.24,11.96,4.06,1.93),
            (25.12,8.53,12.76,3.47,1.98),(26.49,10.2,13.38,2.76,2.04),
            (35.81,10.32,13.62,2.77,2.11),(38.41,10.13,13.64,2.64,2.23),
            (39.01,9.56,12.94,2.56,2.18)]:
            rows.append([(x+u,v,z*(.872 if side<0 else .895)) for u,v in outline(w,h,r,12)])
        sections('Foot',rows,m['rimWhite'])
        panel('Traction pad',(3.96,0,.37),5.26,8.86,1.41,.74,m['lower'],.29,D)
        end()


# Widths at the shoulder, depth of the underside and crown height. The
# longitudinal crease drops behind the visor and rises again at the cell.
crown=[
    (-70.28,23.76,60.51,78.17,4.02,2.64),
    (-69.71,25.12,59.87,78.63,4.17,2.94),
    (-68.91,25.8,59.46,78.87,4.28,3.12),
    (-65.74,26.3,57.97,79,4.44,3.34),
    (-56.29,27.41,53.33,78.87,4.81,3.46),
    (-42.79,28.16,46.61,78.37,5.48,3.68),
    (-32.59,28.31,41.72,77.99,5.78,3.71),
    (-30.27,28.54,41.52,77.86,5.82,3.81),
    (-24.71,28.87,43.94,77.62,5.73,3.95),
    (-12.84,29.28,49.18,77.02,5.18,4.18),
    (4.84,29.32,49.13,75.81,5.07,4.32),
    (26.77,29.19,49.12,73.89,4.74,4.42),
    (42.26,28.62,49.09,71.37,4.39,4.59),
    (49.43,28.09,49.05,69.84,4.32,4.67),
    (54.67,27.64,49.04,68.57,4.21,4.78),
    (57.32,26.73,49.03,65.31,3.83,4.35),
    (59.94,24.29,49.07,59.33,2.33,3.17),
    (60.86,22.63,49.07,54.48,1.37,2.32),
    (61.13,21.81,49.11,51.54,.48,1.12)]


def flip_row(y,width,lo,hi,taper,radius,rake=0):
    h=hi-lo
    out=[]
    for x,z in outline(2*width,h,radius,18):
        t=z/h+.5
        out.append((-x*(1-t*taper/width),y+rake*(t-.5),lo+t*h))
    return out


def upper_body():
    group('Crown')
    rows=[]
    for y in knots(crown,5):
        w,lo,hi,t,r=profile(crown,y)
        rake=4.04*max(0,min(1,(-y-49)/19))
        rows.append(flip_row(y,w,lo,hi,t,r,rake))
    lid=sections('Sloping roof',rows,m['shell'])
    # The yaw bearing is recessed into the nose. The cavity continues
    # through the lower tray and clears the yoke behind the pitch motors.
    recess(lid,panel('Gimbal pocket',(0,-51.33,32.5),39.92,45.99,4.67,
                     52.46,m['gap'],1.53))
    seam('Battery joint',flip_row(-12.89,*profile(crown,-12.89)),.17,'join',True)
    for side in (-1,1):
        path=[]
        for y in knots(crown,4):
            w,lo,hi,t,r=profile(crown,y)
            path.append((side*(w-.26*t/(hi-lo)-.31),y+.14,lo+1.52))
        seam('Case joint',path,.117,'join')
        p=Vector((28.37*side,37.27,55.71))
        axis=Vector((side,0,.177)).normalized()
        group('Battery catch',p,frame(axis))
        recess(lid,panel('Opening',zero,18.61,13.82,2.37,10.96,m['gap'],1.36,T))
        panel('Under button',(0,0,-3.04),18.54,13.68,2.28,4.36,m['join'],.71,T)
        panel('Latch bevel',(0,0,-.93),17.28,11.4,2.34,2.59,m['lower'],.77,T)
        panel('Latch',(0,.57,.13),14.64,8.09,1.44,1.88,m['wing'],.79,T)
        if side<0:
            for j in range(-3,4):
                panel('Latch grip',(0,.57+.96*j,1.04),11.81,.46,.19,.28,m['shell'],.13,T,steps=4)
        panel('Witness mark',(0,-4.97,.29),8.73,.94,.39,.26,m['index'],.11,T)
        end()
    logo((0,36.48,profile(crown,36.48)[2]+.074),12.14,m['grey'],(0,.153,1))
    end()


def flip_visor():
    group('Front display',(0,-71.07,68.85),Matrix.Rotation(radians(-12.52),3,'X'))
    for name,finish,w,h,start,stop in [('Gasket','gap',43.84,17.87,2.06,-1.22),
            ('Glass','glaze',43.14,17.33,1.21,-1.56)]:
        rows=[]
        for d,inset in [(stop,.54),(stop+.08,.26),(stop+.31,.04),(stop+.57,0),(start,0)]:
            rows.append(flip_row(d,w*.5-inset,-h*.5+inset,h*.5-inset,3.36,2.74-inset))
        sections(name,rows,m[finish])
    group('Indicator strip',(0,-1.601,-4.16))
    panel('On',( -10.64,0,0),2.44,1.44,.68,.14,m['lcd'],.05,steps=8)
    for i in range(5):
        x=(i-2)*4.17+1.74
        if i==0:
            disc('Profile',(x,0,0),.73,.18,m['lcd'],F,.044,26)
            for s in (-1,1):
                seam('Bracket',[(x+s*1.11,0,-.86),(x+s*1.33,0,-.71),
                        (x+s*1.33,0,.71),(x+s*1.11,0,.86)],.113,'lcd')
        elif i==1:
            seam('Vector',[(x-.93,0,-.76),(x+.76,0,.76),(x+.73,0,-.04)],.138,'lcd')
            seam('Arrow',[(x-.12,0,.78),(x+.76,0,.76)],.121,'lcd')
        elif i==4:
            disc('Head',(x,0,.68),.53,.18,m['lcd'],F,.06,26)
            panel('Curve',(x,0,-.62),2.31,.92,.44,.18,m['lcd'],.06,steps=4)
        else:
            a=1 if i==2 else .63
            seam('Orbit',[(x+1.14*cos(j*tau/36),0,a*sin(j*tau/36)) for j in range(36)],.126,'lcd',True)
            disc('Point',(x,0,0),.25,.19,m['lcd'],F,.04,21)
    end()
    end()


def flip_underside():
    group('Lower cover')
    # The lower facets narrow into the hinge points, leaving the centre
    # tunnel and the back of the camera exposed below the white visor.
    table=[
        (-68.86,20.31,57.27,59.72,61.31,.43,.47),
        (-65.73,21.41,55.29,57.49,60.83,.51,.59),
        (-54.41,22.12,48.91,52.86,58.64,.46,.67),
        (-46.47,22.31,43.43,48.19,56.12,.41,.62),
        (-41.28,22.76,34.15,46.29,52.77,.48,.52),
        (-36.62,23.82,31.37,42.46,50.79,.31,.49),
        (-30.66,25.51,29.24,40.21,48.11,.38,.56),
        (-21.98,26.37,27.91,40.24,49.61,.46,.58),
        (-12.72,27.84,27.11,42.68,50.33,.33,.71),
        (-4.86,28.47,27.62,43.11,51.31,.31,.73),
        (9.37,28.47,29.78,42.91,51.26,.32,.71),
        (19.61,28.47,32.82,42.71,51.14,.36,.65),
        (31.92,28.42,34.43,42.53,50.98,.35,.63),
        (44.82,28.11,34.77,42.37,50.94,.49,.58),
        (50.87,27.78,35.24,42.76,50.92,.51,.54),
        (54.97,27.38,37.02,43.28,50.81,.61,.62),
        (57.43,26.41,39.71,45.16,50.46,.57,.64),
        (59.73,24.72,44.23,47.54,50.31,.53,.57),
        (60.61,22.73,47.16,48.59,49.78,.47,.45)]
    shell=skin('Lower tray',table,m['lower'],5,166)
    recess(shell,panel('Camera swing',(0,-52.13,30.36),39.44,51.52,5.41,52.7,m['black'],1.73))
    panel('Bay back',(0,-26.51,37.44),36.37,20.32,4.27,3.41,m['gimbal'],1.13)
    for side in (-1,1):
        p,n=survey(table,side*19.61,39.63,True)
        fastener(p,n,1.37)
        p,n=survey(table,side*23.91,-16.14,True)
        fastener(p,n,1.36)
        panel('Wing cheek',(side*20.79,-31.66,39.87),5.92,22.36,2.79,14.7,m['wing'],2.47,T)
        panel('Socket cover',(side*8.64,16.72,33.76),7.11,16.39,3.42,8.71,m['wing'],2.91,T)
    group('Imaging plate',(0,-12.56,26.82))
    panel('Window frame',zero,21.37,7.36,3.54,2.12,m['wing'],.94,D)
    for side in (-1,1):
        ring('IR frame',(6.67*side,0,-1.07),3.17,2.78,.81,m['rim'],D,.15,68)
        disc('IR glass',(6.67*side,0,-1.17),2.87,.71,m['glaze'],D,.33,74)
    sensor((0,0,-1.14),D,2.89,1.29,'lower',divisions=86)
    end()
    group('Speaker',(0,3.53,28.17),Matrix.Rotation(radians(6.71),3,'X'))
    # Recessed parallel openings with a dark backing and transverse ribs.
    grille=panel('Grille',zero,30.17,15.41,4.51,3.89,m['lower'],1.53,D)
    for i in range(-2,3):
        x=5.54*i
        length=12.59 if abs(i)<2 else 11.36
        recess(grille,panel('Slot',(x,0,-1.17),3.84,length,1.31,3.23,m['black'],.43,D,steps=7))
        panel('Speaker well',(x,0,-.57),3.76,length-.17,1.23,.43,m['gap'],.14,D)
        for y in (-3.36,0,3.36):
            panel('Divider',(x,y,-.94),3.93,.59,.23,.61,m['rotor'],.17,D,steps=3)
    for f in grille.data.polygons:
        if f.normal.z<-.99:
            f.use_smooth=False
    end()
    # The mode button and sockets only exist on the right flank.
    group('I/O',(28.43,15.83,41.02))
    recess(shell,panel('Side recess',zero,17.62,10.17,3.28,11.42,m['gap'],1.13,R))
    insert=panel('Connection panel',(-3.94,0,0),17.28,9.81,3.09,7.57,m['wing'],.87,R)
    usb_c(insert,(-.155,-.38,-1.84),R)
    card_slot(insert,(-.155,0,2.09),R)
    for f in insert.data.polygons:
        if f.normal.x>.99999:
            f.use_smooth=False
    end()
    for side in (-1,1):
        group('Keys',(side*28.46,(-.16 if side>0 else 16.23),41.78),frame((side,0,0)))
        panel('Switch channel',(0,0,-.13),8.96,7.22,1.89,1.16,m['join'],.39,T)
        panel('Action button',(0,0,.42),8.42,6.74,1.61,1.62,m['wing'],.67,T)
        if side>0:
            panel('Marker',(0,0,1.29),4.72,1.1,.47,.45,m['shell'],.17,T)
        else:
            for i in range(4):
                x=-7.83-i*3.18
                disc('Gauge bezel',(x,.61,-.26),.78,.86,m['gap'],T,.22,48)
                disc('LED',(x,.61,.17),.54,.34,m['indicator'],T,.11,43)
        end()
    end()


def flip_camera():
    group('Gimbal',(0,-53.76,32.17),Matrix.Diagonal((1.127,1.049,1.118)))
    pod=[
        (-15.62,7.74,-7.68,0,7.78,.41,.41),
        (-14.39,8.66,-8.54,0,8.67,.43,.46),
        (-10.11,9.98,-9.46,0,9.89,.47,.48),
        (-5.28,10.47,-10.18,0,10.28,.46,.49),
        (1.58,10.67,-10.69,.21,10.67,.52,.59),
        (5.88,10.42,-10.01,.16,10.32,.58,.64),
        (9.16,9.33,-9.13,.46,9.58,.7,.78),
        (12.61,6.88,-6.86,.54,6.93,.81,.86)]
    skin('Camera body',pod,m['gimbal2'],9,142)
    bezel('Lens hood',(0,-15.72,0),16.41,16.39,4.69,1.21,4.13,'filter')
    for j in range(3):
        bezel('Filter baffle',(0,-17.31+.38*j,0),14.11-.73*j,14.08-.73*j,
              3.61-.34*j,.59,.56,'black')
    panel('Lens mask',(0,-15.93,0),13.26,13.17,3.67,.89,m['glass'],.36)
    ring('Lens barrel',(0,-16.39,0),5.94,4.96,.59,m['rim'],F,.12,101)
    ring('Internal step',(0,-16.66,0),4.99,4.13,.68,m['black'],F,.14,104)
    optic('Objective',(0,-16.58,0),4.24,.984,m['main'],F,143,24)
    disc('Roll bearing',(0,15.46,2.14),9.99,10.82,m['black'],B,.94,88)
    disc('Roll drive',(0,19.66,2.14),9.67,7.43,m['gimbal'],B,.94,82)
    disc('Yaw drive',(0,13.54,14.29),8.16,9.56,m['rotor'],T,1.04,101)
    disc('Yaw disc',(0,13.54,19.13),8.52,3.52,m['black'],T,.57,104)
    panel('Support',(0,21.81,3.73),29.3,19.81,6.44,4.62,m['black'],1.68)
    for side in (-1,1):
        n=(side,0,0)
        disc('Pitch bearing',(side*10.41,-1.59,0),6.76,5.71,m['black'],n,.71,91)
        disc('Pitch flange',(side*13.53,-1.59,0),7.11,5.64,m['rotor'],n,.79,101)
        disc('Pitch cover',(side*15.93,-1.59,0),6.69,3.61,m['gimbal'],n,1.31,105)
        rows=[]
        for y,w,h,x,z in [(-7.23,2.49,5.11,14.46,.31),(-2.34,3.41,11.23,14.92,1.03),
                (4.92,3.76,11.31,15.38,1.57),(9.41,3.84,10.82,14.24,2.13),
                (12.28,3.77,10.37,13.46,3.41),(15.72,4.13,9.46,11.32,4.48),
                (17.61,4.34,9.06,8.21,4.76)]:
            rows.append([(side*x-u,y,z+v) for u,v in outline(w,h,1.16,10)])
        sections('Roll yoke',rows,m['gimbal'])
        fastener((side*15.63,11.54,3.64),n,1.16)
    end()

def model(variant):
    airframe_finish('e2e2e4','d3d4d6','d9dadb','35363b')
    m['gimbal']=paint('Flip suspension','65666b',.42,.17,.13)
    m['gimbal2']=paint('Flip camera','68696c',.417,.15,.109)
    m['rimWhite']=paint('Flip rolled guard','e6e6e7',.474,.075,.112)
    m['carbon']=paint('Flip carbon ribs','454648',.439,.342,.13)
    m['join']=paint('Guard parting line','a5a6a9',.458,.135)
    m['filter']=paint('Flip camera hood','616265',.359,.347,.093)
    m['glaze']=paint('Flip front visor','18191b',.189,.083,coat=.41)
    m['lcd']=paint('Mode indicators','48cc51',.319,.086,glow=.38)
    m['index']=paint('Latch index','f78429',.387,.108)
    for side in (-1,1):
        for front in (True,False):
            flip_guard(side,front)
    upper_body()
    flip_visor()
    flip_underside()
    flip_camera()
