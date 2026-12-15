"""Ronin 4D with X9, powered zoom, LiDAR and top monitor.
Plate floor at zero, pan centre on Y=0. Displayed as on the product tile,
with removable handgrips off and PROSSD inserted. Dimensions in millimetres.
"""


def link(name, start, stop, radius, mat, count=42):
    a,b=Vector(start),Vector(stop)
    disc(name,(a+b)*.5,radius,(b-a).length,mat,b-a,.13,count)


def cable(name, segments, radius, mat):
    # Cubic curves with transported section frames. Keep the cable clear of
    # the hinge and do not let it flip as a tangent moves through vertical.
    rows=[]
    normal=Vector(R)
    for i,segment in enumerate(segments):
        a,b,c,d=[Vector(p) for p in segment]
        for k in range(1 if i else 0,25):
            t=k/24
            s=1-t
            mid=a*s**3+3*b*t*s**2+3*c*t*t*s+d*t**3
            tangent=((b-a)*s**2+(c-b)*2*s*t+(d-c)*t*t).normalized()
            normal=(normal-tangent*normal.dot(tangent)).normalized()
            if normal.length<.2:
                normal=tangent.orthogonal().normalized()
            up=tangent.cross(normal)
            rows.append([mid+radius*(normal*cos(j*tau/22)+up*sin(j*tau/22)) for j in range(22)])
    sections(name,rows,mat)


def fibre_panel(name,p,q,w,d,r):
    part=span_panel(name,p,q,w,d,r,m['weave'],1.67,R)
    # Physical tile scale is independent of link length and surface direction.
    layer=part.data.uv_layers.new().data
    values=[]
    for polygon in part.data.polygons:
        x,y,z=map(abs,polygon.normal)
        a,b=(1,2) if x>max(y,z) else (0,2) if y>z else (0,1)
        for j in polygon.vertices:
            pt=part.data.vertices[j].co
            values.extend((pt[a]/.024,pt[b]/.024))
    layer.foreach_set('uv',values)


def body():
    group('Chassis')
    panel('Long bottom plate',(0,110,4.48),95.7,187.32,10.12,8.96,m['motor'],1.19,D)
    panel('Narrow shoe',(0,151.31,12.06),98.14,106.07,7.53,9.66,m['track'],1.63,D)
    for y in (29,59.81,116,173.59):
        for s in (-1,1):
            bolt((s*31.32,y,.03),D,3.71)
    for y in (37,62.4,131.11,156.51,181.91):
        ring('Recess lip',(0,y,-.04),5.48,3.38,.38,m['edge'],D,.071,60)
        disc('Socket',(0,y,-.083),3.58,.081,m['gap'],D,.031,44)
    lettering('RONIN 4D',(0,203.72,4.76),21.03,2.55,m['printed'],B)
    panel('Front heat sink',(0,113.41,67.16),100.67,47.03,8.93,112.86,m['black'],2.68,T)
    # The heat sink extends in front of the magnesium side panels. Separate
    # fins leave genuine air channels and cast shadows at grazing angles.
    for k in range(-8,9):
        x=k*5.52
        h=89.12 if abs(k)<6 else 79.05
        panel('Cooling fin',(x,95.72,58.01),2.35,19.98,.96,h,m['motor'],.84,T,steps=4,bevel=3)
    for s in (-1,1):
        n=(s,0,0)
        for k in range(4):
            panel('Corner vane',(51.97*s,105.17+k*5.73,54.51),2.2,74.38,.91,6.19,m['track'],.77,n,steps=4)
        for h in (25.55,48.41,73.83):
            if s>0:
                panel('Fin bridge',(0,92.08,h),103.35,9.16,2.45,1.93,m['motor'],.75,T)
            disc('Retention boss',(s*52.51,104.77,h),4.21,6.17,m['motor'],n,.68,52)
            bolt((s*55.69,104.77,h),n,2.42)
    rows=[]
    for z,w,a,b,r in [(11.26,92.31,104.2,202.9,7.12),(13.37,101.77,101,205.23,8.24),
                  (17.12,106.34,99.61,206.42,8.54),(25.18,106.77,109.58,207.1,7.65),
                  (31.46,106.77,117.61,207.1,7.61),(95,106.77,117.61,207.1,7.61),
                  (104.62,107.21,108.41,207.1,8.33),(113.4,107.37,98.27,207.11,10.23),
                  (127.56,107.36,95.6,207,9.78),(138.54,107.24,97.52,206.74,10.32),
                  (143.46,106.64,100.16,205.31,10.43),(147.15,105.74,102.87,199.11,11.04),
                  (150.32,104.54,106.51,185.44,10.45),(153.31,100.22,111.85,168.6,9.52),
                  (154.72,91.15,115.47,157.36,8.73)]:
        rows.append([(x,(a+b)*.5+y,z) for x,y in outline(w,b-a,r,17)])
    sections('Main die casting',rows,m['coat'])
    for s in (-1,1):
        n=(s,0,0)
        disc('Vertical stage motor',(s*47.51,121.45,129.31),24.79,18.11,m['motor'],n,2.19,128)
        disc('Motor recess',(s*56.41,121.45,129.31),19.37,1.46,m['gap'],n,.53,98)
        ring('Machined rim',(s*57.04,121.45,129.31),18.94,16.53,.92,m['rail'],n,.28,112)
        disc('Motor centre',(s*56.83,121.45,129.31),16.61,1.28,m['coat'],n,.56,108)
        for a in (0,pi*2/3,-pi*2/3):
            bolt((s*55.96,121.45-22.53*cos(a),129.31+22.53*sin(a)),n,2.12)
        for y,z in ((126.78,19.33),(197.04,141.16)):
            bolt((s*53.33,y,z),n,3.01)
        for y in (120.82,170.63):
            disc('Datum',(47.86*s,y,4.77),2.1,.34,m['gap'],n,.099,36)
    end()


def contour(name,at,pts,r,d,axis,mat):
    # Round the corners of a convex counter-clockwise outline, keeping its
    # support lines fixed. The second radius is a shallow rolled perimeter.
    unit=frame(axis)
    rows=[]
    for h,inset in [(-d/2,1),(-d/2+.44,.21),(-d/2+1,0),(d/2-1,0),(d/2-.4,.22),(d/2,1)]:
        row=[]
        for j,(x,y) in enumerate(pts):
            p=Vector((x,y))
            u=(p-Vector(pts[j-1])).normalized()
            v=(Vector(pts[(j+1)%len(pts)])-p).normalized()
            n=Vector((u.y,-u.x))
            stop=Vector((v.y,-v.x))
            center=p-(n+stop)*(r/(1+n.dot(stop)))
            for i in range(17):
                s=i/16
                w=center+(n*(1-s)+stop*s).normalized()*(r-inset)
                row.append(Vector(at)+unit @ Vector((w.x,w.y,h)))
        rows.append(row)
    return sections(name,rows,mat)


def battery():
    group('Battery mount')
    panel('Battery socket',(0,211.41,81.17),109.45,136.73,9.45,8.54,m['gap'],1.44,B)
    panel('Power distributor',(0,225.59,81.33),111.34,140.43,8.87,30.08,m['coat'],4.94,B)
    panel('Latch seam',(0,235.64,81.32),111.59,139.89,8.38,1.37,m['black'],.54,B)
    panel('End housing',(0,239.24,81.53),110.58,139.18,7.76,7.45,m['motor'],2.06,B)
    for s in (-1,1):
        n=(s,0,0)
        panel('Side intake',(55.61*s,221.44,57.68),11.38,53.47,4.13,1.31,m['gap'],.56,n)
        for k in range(10):
            panel('Vent bridge',(55.94*s,221.44,35.2+k*4.91),10.14,1.51,.59,1.32,m['track'],.51,n,steps=3,bevel=2)
        disc('Eject well',(55.14*s,221.58,110.11),8.06,2.97,m['gap'],n,.87,74)
        disc('Release',(56.77*s,221.58,110.11),6.61,4.38,m['motor'],n,1.08,72)
    panel('Rear vent',(0,243.01,25.16),94.41,20.15,5.24,3.03,m['gap'],1.29,B)
    for j in range(-7,8):
        panel('Exhaust fin',(j*5.52,244.48,25.17),1.96,18.5,.84,4.11,m['track'],.72,B,steps=4,bevel=3)
    panel('Guard',(0,245.87,25.13),91.37,1.3,.61,1.21,m['motor'],.43,B)
    shell=panel('Removable pack',(0,248.27,93.64),88.94,115.62,6.81,22.64,m['track'],3.98,B)
    for points in [[(-38,49),(-38,39),(38,-17),(38,49)],
                   [(-38,28),(-38,-36),(38,-36),(38,-28)]]:
        recess(shell,contour('Recess',(0,259.73,93.64),points,4.44,5.92,B,m['gap']))
    for p in shell.data.polygons:
        if abs(p.normal.y)>.99999:
            p.use_smooth=False
    disc('Charge test', (22.27,259.61,47.87),5.57,.67,m['motor'],B,.21,58)
    for j in range(4):
        disc('Battery state',(6.01-6.11*j,259.67,47.87),.91,.26,m['printed'],B,.11,30)
    end()


def panels():
    group('Recording side')
    for y,z,r,icon in [(153.72,136.56,5.94,'ON'),(153.72,118.74,5.83,'4D'),
                       (154.01,65.85,5.23,'C1'),(168.24,65.85,5.23,'C2'),
                       (187.11,129.43,7.28,'REC'),(166.51,136.22,3.95,'')]:
        disc('Switch recess',(53.55,y,z),r,1.61,m['gap'],R,.77,64)
        disc('Tactile button',(54.71,y,z),r-.68,2.78,m['red'] if icon=='REC' else m['motor'],R,.89,70)
        if icon:
            lettering(icon,(56.16,y,z),r*1.08,2.52,m['printed'] if icon!='REC' else m['black'],R)
    disc('Status light',(53.78,145.67,143.01),1.14,.46,m['white'],R,.12,32)
    lettering('LOCK',(53.48,166.55,142.07),7.11,1.68,m['printed'],R)
    panel('Wheel bed',(53.28,191.57,95.05),13.67,24.38,3.65,3.11,m['gap'],.72,R)
    turn_knob((50.25,191.71,95.06),T,9.89,17.71,lands=66)
    lettering('MULTI',(53.48,191.6,110.72),9.81,1.86,m['printed'],R)
    panel('USB seam',(53.37,195.1,67.3),12.1,17.13,1.83,1.01,m['gap'],.4,R)
    panel('Port rubber',(53.92,195.1,67.3),11.07,16.21,1.57,1.06,m['grip'],.41,R)
    lettering('USB',(54.47,195.11,67.31),6.65,2.51,m['black'],R)
    for s in (-1,1):
        n=(s,0,0)
        panel('Grip contact bed',(s*53.39,137.7,85.31),35.65,27.83,3.83,3.68,m['motor'],1.47,n)
        panel('Socket recess',(s*55.18,137.7,85.31),33.11,19.28,2.48,.66,m['black'],.29,n)
        for sign in (-1,1):
            panel('Dovetail',(s*56.13,137.7,85.31+10.19*sign),33.05,3.94,1.61,3.12,m['track'],.79,n)
            for k in (-1,1):
                bolt((s*57.72,137.7+k*13.34,85.31+10.19*sign),n,1.49)
        for j in range(3):
            for i in range(2):
                disc('Pogo recess',(s*55.55,137.1+3.37*i,80.86+j*4.47),1.69,.77,m['gap'],n,.24,32)
                disc('Gold contact',(s*55.98,137.1+3.37*i,80.86+j*4.47),1.15,.71,m['gold'],n,.23,28)
    group('Gimbal selectors',(53.38,167.21,85.7),frame(R))
    panel('Selector boot',zero,18.72,17.77,3.01,1.12,m['gap'],.53,T)
    for k in (-1,1):
        panel('Selector rail',(k*4.32,0,.81),3.51,15.13,1.41,1.02,m['black'],.42,T)
        panel('Selector',(k*4.32,0,1.54),3.19,4.17,1.04,1.35,m['rail'],.57,T)
        panel('Index',(k*4.32,0,2.3),2.82,.64,.28,.29,m['white'],.13,T)
    lettering('GIMBAL MODE',(0,12.22,.18),20.31,1.53,m['printed'],T)
    for i,txt in enumerate(('OFF   PF','FOLLOW  PT','LOCK FPV')):
        lettering(txt,(0,4.72-i*4.71,1.21),8.15,1.45,m['white'],T)
    lettering('RECENTER    Z MODE',(0,-11.05,.17),23.44,1.65,m['printed'],T)
    end()
    group('PROSSD')
    panel('Caddy recess',(53.38,181.26,37.8),40.69,39.84,3.11,.77,m['gap'],.33,R)
    panel('Mount',(54.58,181.08,37.82),38.27,37.94,2.67,3.12,m['track'],1.11,R)
    for dz in (-16.69,16.69):
        bolt((56.22,181.04,37.84+dz),R,2.02)
    panel('PROSSD body',(63.65,181.14,37.78),95.13,30.33,4.12,16.82,m['motor'],2.65,R)
    panel('Front cap',(64.01,149.43,37.8),24.98,30.09,3.89,17.42,m['track'],2.11,R)
    lettering('PROSSD',(72.76,154.52,37.82),14.68,2.13,m['white'],R,90)
    panel('Heat spreader',(72.34,190.03,37.76),64.98,23.72,1.52,1.74,m['rail'],.44,R)
    for k in range(-4,5):
        panel('Flute',(73.58,190.05,37.79+2.55*k),64.88,1.42,.69,1.46,m['brushed'],.56,R,steps=4,bevel=3)
    logo((72.13,225.19,37.82),7.13,m['printed'],R,90)
    end()
    end()
    group('I/O side')
    for z,label in ((62,'HDMI'),(87,'MIC')):
        panel('Seal',(-53.41,194.06,z),18.96,22.74,2.34,1.21,m['gap'],.42,L)
        panel('Flap',(-54.02,194.06,z),18.14,22.04,2.17,1.21,m['grip'],.42,L)
        lettering(label,(-54.67,194.06,z),8.74,2.33,m['black'],L)
        panel('Tab',(-54.6,202.37,z),1.81,8.11,.71,1.19,m['rubber'],.38,L)
    ring('Power socket',(-55.85,189.59,35.62),9.12,5.74,6.72,m['motor'],L,.84,84)
    ring('Contact rim',(-59.41,189.59,35.62),6.84,5.48,2.96,m['edge'],L,.53,76)
    disc('Connector well',(-54.42,189.59,35.62),5.78,1.68,m['gap'],L,.39,64)
    for a in range(6):
        disc('Pin',(-56.02,189.59+3.14*cos(a*pi/3),35.62+3.14*sin(a*pi/3)),.44,1.68,m['gold'],L,.14,22)
    lettering('DC IN',(-53.46,175.31,35.69),7.74,2.27,m['printed'],L)
    panel('Socket frame',(-54.12,185.69,124.6),22.88,18.76,3.31,2.77,m['gap'],.82,L)
    panel('Monitor connector',(-60.72,185.91,124.57),19.21,14.42,2.72,13.73,m['track'],1.25,L)
    bolt((-67.75,189.87,124.57),L,3.71,'steel')
    logo((-67.67,181.67,124.55),6.21,m['black'],L,-90)
    end()


def vertical_stage():
    group('Z axis')
    for s in (-1,1):
        n=(s,0,0)
        fibre_panel('Long carbon cheek',(32*s,53,58),(32*s,113,139),35.47,11.41,9.8)
        fibre_panel('Lower carbon rod',(32*s,44,21),(32*s,107.76,96.67),19.63,8.11,8.91)
        panel('Base hinge',(s*32,34.74,16.91),20.31,33.78,5.21,13.02,m['track'],1.82,n)
        span_panel('Knuckle',(s*32,39.73,21.07),(s*32,39.73,46.82),17.79,14.86,8.72,m['track'],1.11,n)
        for y,z in ((39.73,21.07),(39.73,46.82)):
            disc('Hinge cap',(s*39.69,y,z),5.15,1.72,m['steel'],n,.43,62)
            bolt((s*40.54,y,z),n,3.24)
        bolt((s*38.54,34.74,6.91),n,3.73)
    panel('Coupler',(0,15.42,24.06),74.23,43.89,7.11,15.91,m['motor'],1.63,T)
    for k in (-1,1):
        disc('Pin',(k*18.32,40.46,48.81),6.42,32.51,m['motor'],R,.66,60)
    logo((0,16.17,5.22),9.13,m['white'])
    end()
    group('Pan cartridge',(0,-8.52,-1.91))
    lathe('Yaw motor',zero,[(22.33,11.43),(24.33,11.93),(27.72,15.92),(27.94,17.22),
        (27.94,32.28),(27.32,33.72),(25.71,34.06),(25.66,46.38),(23.77,47.49),
        (23.72,87.43),(22.18,89.15)],m['motor'],T,134,False)
    turn_knob((0,0,38.9),T,28.74,8.76,lands=96,finish='track')
    for j in range(8):
        group('Quick release dog',zero,Matrix.Rotation(j*pi/4,3,'Z'))
        panel('Dog',(0,-28.37,38.96),8.46,9.01,1.42,2.69,m['track'],.51)
        end()
    disc('Index',(0,-25.91,45.36),1.22,.34,m['red'],edge=.14,count=40)
    for s,word in [(-1,'TIGHT'),(1,'LOOSE')]:
        group('Fastener print',zero,Matrix.Rotation(s*.431,3,'Z'))
        lettering(word,(0,-28.01,31.32),6.91,1.67,m['printed'])
        end()
    panel('Release outline',(0,-27.81,26.71),16.22,11.91,2.98,1.37,m['gap'],.63)
    panel('Release key',(0,-28.81,26.76),14.19,9.95,2.43,1.82,m['track'],.74)
    turn_knob((0,0,61.09),T,25.37,18.29,lands=132)
    for k in (54.02,57.12,60.22,63.32,66.42):
        ring('Circumferential groove',(0,0,k),25.46,24.71,.56,m['alloy'],T,.15,148)
    disc('Lock collar',(0,0,81.71),24.77,21.52,m['track'],T,.94,132)
    disc('Cap',(0,0,92.86),25.66,1.94,m['motor'],T,.81,112)
    panel('Pan tab',(0,-24.7,85.31),24.47,12.8,3.11,7.38,m['motor'],.88)
    disc('Lock screw',(25.8,0,86.52),6.13,11.73,m['motor'],R,.72,60)
    turn_knob((32.08,0,86.52),R,6.21,5.86,lands=36,finish='rail')
    bolt((35.02,0,86.52),R,3.9)
    bent_link('Pan arm',[(0,y,z) for y,z in [(0,85.28),(40.21,85.28),(44.9,85.87),(48.46,87.48),
        (51.18,90.14),(56.2,105.7),(70.42,121.1),(75.34,126.33)]],R,11.61,30.55,2.46,m['coat'])
    end()


def gimbal():
    group('Roll motor',(0,65.28,126.44),Matrix.Rotation(radians(56.5),3,'X'))
    disc('Stator',(0,0,-8.87),26.27,21.71,m['motor'],T,2.14,128)
    ring('Split',(0,0,1.58),25.28,20.11,1.78,m['gap'],T,.47,108)
    disc('Rotor',(0,0,8.72),24.67,12.96,m['coat'],T,1.04,128)
    panel('Trunnion seat',(0,0,15.33),49.61,32.52,11.46,9.74,m['motor'],1.79,T)
    bent_link('U shaped transverse yoke',[(x,0,z) for x,z in [
        (-71,33),(-64,25.77),(-55,21),(-42,18.73),(-23,16.67),(-10,16),(0,16),
        (10,16),(23,16.67),(42,18.73),(55,21),(64,25.77),(71,33)]],B,13.74,24.83,3.09,m['motor'])
    end()
    for s in (-1,1):
        n=(s,0,0)
        group('Pitch stage')
        bent_link('Pitch arm',[(s*70,y,z) for y,z in [(37,143.6),(27.18,148.21),(17.33,152.94),(9,158.91),(4.35,166.18),
            (-7.11,176.41),(-15.51,181.71)]],R,21.24,20.71,3.7,m['motor'])
        for y,z in ((31.67,141.78),(36.49,147.91)):
            bolt((s*80.42,y,z),n,1.74)
        disc('Tilt housing',(s*71.21,-17.92,182.7),23.27,20.36,m['motor'],n,1.83,136)
        disc('Outer cap',(s*80.81,-17.92,182.7),21.72,2.68,m['coat'],n,1.03,118)
        ring('Turned lip',(s*82.11,-17.92,182.7),18.12,16.45,1.37,m['rail'],n,.36,108)
        disc('Insert',(s*82.11,-17.92,182.7),16.18,1.18,m['track'],n,.48,96)
        ring('Motor break',(s*60.71,-17.92,182.7),20.16,13.33,1.62,m['gap'],n,.45,98)
        disc('Rotor',(s*58.8,-17.92,182.7),17.21,3.81,m['track'],n,.67,86)
        panel('Travel slider',(s*50.86,-10.22,182.7),54.94,25.81,4.91,15.14,m['motor'],1.32,n)
        panel('Tilt slot',(s*58.4,-13.5,182.7),38.51,9.79,4.63,1.28,m['gap'],.51,n)
        panel('Release key',(s*51.04,-37.78,182.68),11.82,21.31,3.13,1.98,m['track'],.67)
        disc('Lock shaft',(s*51.21,-14.45,197.55),5.47,8.96,m['track'],T,.53,58)
        disc('Lock nut',(s*51.21,-14.45,203.66),6.03,7.14,m['rail'],T,.77,72)
        panel('Lock lever',(s*56.47,-14.46,204.71),4.39,12.98,1.37,5.17,m['rail'],.62,T)
        end()


def imager():
    group('X9 sensor module',(0,0,182.7))
    hull=[(-45,-28),(-33,-49),(33,-49),(45,-28),(45,24),(30,49),(-30,49),(-45,24)]
    contour('X9 body',(0,9,0),hull,5.81,31.63,F,m['coat'])
    contour('Case seam',(0,21.69,0),hull,5.81,2.14,F,m['motor'])
    contour('Rear cover',(0,26.29,0),[(a*.986,b*.986) for a,b in hull],5.11,8.01,F,m['motor'])
    panel('Rear duct',(0,30.21,0),57.52,67.4,9.11,2.14,m['black'],.87,B)
    for j in range(-9,10):
        panel('X9 fins',(2.65*j,31.42,0),1.06,56.76,.51,1.27,m['motor'],.47,B,steps=4,bevel=2)
    logo((0,30.35,37.41),12,m['printed'],B)
    ring('DL release boundary',(0,-7.23,0),44.35,37.76,2.33,m['gap'],F,.77,162)
    ring('Vermilion mount',(0,-8.47,0),43.77,39.09,1.71,m['orange'],F,.51,168)
    ring('Mounting collar',(0,-9.22,0),40.19,33.71,3.27,m['rail'],F,.53,160)
    for a in range(6):
        bolt((38.57*cos(pi*a/3),-10.97,38.57*sin(pi*a/3)),F,1.43)
    panel('Release pedestal',(25.73,-8.19,34.4),12.37,9.54,1.91,5.71,m['motor'],.81,F,-40)
    panel('Release pad',(25.5,-11.41,34.28),7.74,6.47,1.17,2.58,m['track'],.42,F,-40)
    panel('Mount tab',(0,-6.55,49.81),15.08,12.41,2.73,6.39,m['motor'],.77)
    lettering('ZENMUSE X9 8K',(0,-6.91,-46.31),26.22,2.52,m['printed'])
    for x in (-38.78,38.78):
        bolt((x,-6.96,-30.22),F,2.22)
        bolt((x,-6.96,28.76),F,2.22)
    end()


def zoom():
    # Lens datum at the mount. 100.1 to the filter rim, 117.2 to the hood.
    group('DL PZ 17-28 T3.0',(0,-10.83,182.7),frame(F))
    lathe('Main sleeve',zero,[(34.48,-1.28),(37.28,1.22),(37.81,2.61),(37.81,10.41),
          (37.53,11.48),(37.64,68.61),(38.49,71.41),(38.62,78.22),(37.63,81.11),
          (37.56,95.41),(37.08,96.24),(33.52,96.36),(32.51,93.23),(32.51,80),(4,80),(4,0)],
          m['motor'],T,184)
    for z in (5.42,12.74,61.94,68.23,78.17,88.12):
        ring('Lens barrel seam',(0,0,z),38.84,36.56,.81,m['black'],T,.19,159)
    knots=[(37.45,13.68),(38.41,14.94),(38.61,15.47),(38.61,58.12),
           (38.31,58.69),(37.46,59.24)]
    ribs=[-.24 if i%4 in (0,1) else 0 for i in range(560)]
    lathe('Servo zoom barrel',zero,knots,m['coat'],T,560,True,
          mod=[ribs if i in (2,3) else [0]*560 for i in range(6)])
    ring('Marking band',(0,0,70.2),39,37.78,15.41,m['motor'],T,.34,156)
    for s in (-1,1):
        for mark,y,w,h in [('17',7.11,6.26,4.84),('-',2.66,1.78,.56),('28',-1,6.29,4.74),('T3.0',-6.11,7.15,2.66)]:
            n=(s*sqrt(1-(y/39)**2),y/39,0)
            # In this local frame, forward is +Z, typography up is +Y.
            lettering(mark,(39.03*n[0],39.03*n[1],70.11),w,h,m['printed'],n,-s*90)
    group('Servo')
    panel('Zoom motor',(0,-38.23,35.05),47.43,67.74,10.67,29.16,m['motor'],2.59,(0,-1,0))
    panel('Service cover',(0,-53.26,35.19),29.04,58.11,5.23,2.33,m['track'],1.06,F)
    for s in (-1,1):
        for a in (11.83,57.56):
            bolt((s*9.81,-54.51,a),F,2.05)
    end()
    ring('Filter rim',(0,0,97.01),37.82,33.65,6.18,m['track'],T,.55,152)
    for j in range(4):
        ring('Filter thread',(0,0,96.62+j*.84),34.18,33.12,.53,m['alloy'],T,.13,116)
    lathe('Internal light trap',zero,[(33.71,83.97),(33.77,95.92),(31.43,95.83),
          (30.77,94.15),(28.08,94.11),(27.45,92.41),(25.6,92.41),
          (24.77,91.47),(22.41,91.31),(21.48,89.41),(19.08,88.57),
          (18.42,86.43),(16.74,86.27),(16.36,82.27)],m['black'],T,172)
    for j,(r,h) in enumerate(((31.03,94.25),(27.29,92.46),(24.49,91.46),(19.42,88.64))):
        ring('Baffle',(0,0,h),r,r-.47,.47,m['alloy'],T,.17,136)
    optic('Lens front',(0,0,85.84),17.55,4.12,m['coated'],T,180,33)
    # Closed, double-walled rectangular shade with a rounded lip.
    outlines=[(78.22,73.16,16.61,89.44),(79.12,72.87,15.56,94.67),(82.61,71.57,10.77,110.3),
              (83.73,71.33,9.02,116.31),(83.32,70.95,8.77,117.13),(82.41,70.02,8.32,117.2),
              (80.43,67.89,7.23,117.17),(79.87,67.36,7.15,116.79),(79.75,67.19,7.11,116.11),
              (77.91,66.94,9.59,109.74),(74.72,68.81,14.61,93.1),(74.12,69.46,14.42,89.44)]
    rows=[[(x,y,z) for x,y in outline(w,h,r,22)] for w,h,r,z in outlines]
    mesh('Hood',sum(rows,[]),strips(len(rows),len(rows[0]),True),m['motor'])
    end()


def rangefinder():
    group('Upper ranging module')
    bent_link('LiDAR bracket',[(0,y,z) for y,z in [(-4,216.28),(-11,223.51),(-16,226.48),
        (-20,228.18),(-29,228.29),(-70,228.29)]],R,3.68,15.6,1.11,m['track'])
    panel('Riser shoe',(0,-66.66,230.47),26.91,25.92,3.42,3.46,m['motor'],.71,T)
    group('Rangefinder',(0,-61.04,246.62))
    panel('Optical block',zero,47,30.78,5.12,25.91,m['track'],2.18)
    rows=[]
    for y,w,h,z in [(10,46.31,29.24,0),(16,46.44,29.31,.01),(23,43.51,26.33,.75),
                    (52,38.61,17.16,1.17),(56,37.94,14.04,1.21),(58.04,34.36,11.11,1.21)]:
        rows.append([(-x,y,z+dz) for x,dz in outline(w,h,4.11,12)])
    sections('Tapered case',rows,m['motor'])
    disc('Adjuster',(0,1.67,16.34),6.65,3.82,m['motor'],T,.57,62)
    turn_knob((0,1.67,18.05),T,7.64,2.37,lands=44)
    panel('Scan window frame',(7.42,-13.01,.06),25.15,25.78,2.44,1.41,m['black'],.48)
    panel('Dichroic window',(7.42,-13.79,.04),23.62,24.29,1.72,.72,m['scan'],.31)
    ring('Camera seat',(-12.42,-13.12,8.17),5.51,4.21,1.27,m['black'],F,.29,66)
    optic('Ranging witness',(-12.42,-13.47,8.17),4.47,.91,m['scan'],count=70,steps=12)
    logo((-12.39,-13.02,-.78),9.02,m['printed'])
    for s in (-1,1):
        for z in (-9.91,10.13):
            bolt((23.57*s,-6.12,z),(s,0,0),1.61)
        for i in range(8):
            panel('Louvre',(s*23.23,7.95,9.98-i*2.91),11.26,1.62,.59,1.01,m['gap'],.46,(s,0,0),steps=4)
    for z in (-11.07,11.01):
        bolt((-19.41,-12.84,z),F,1.33)
    panel('Cable exit',(-28.33,-.61,1.5),16.01,10.14,1.56,12.69,m['motor'],.77,T)
    panel('Elbow',(-35.77,-.61,-4.19),7.38,9.83,1.44,15.97,m['track'],.76,T)
    end()
    cable('Head link',[[(-35.77,-61.65,236.16),(-35.77,-61.65,208.33),(-49.5,-64.19,204.03),(-50.71,-35.64,189.11)]],
          1.77,m['rubber'])
    end()


def handle():
    group('Upper bridge')
    panel('Saddle',(0,149.3,152.39),77.96,88.03,11.06,7.07,m['motor'],1.69,T)
    panel('Handle mount',(0,149.31,160.51),38.52,88.26,6.17,9.12,m['track'],1.27,T)
    for x in (-27.45,27.45):
        for y in (115.58,181.16):
            bolt((x,y,155.94),T,3.35)
    for y in (114.82,142.18):
        turn_knob((0,y,169.74),T,7.58,9.74,lands=44,finish='track')
    link_points=[(0,y,z) for y,z in [(164,161),(202,201.3),(208.76,209.1),(211,214),
                 (211.83,222),(210.51,229.4),(206.47,233.28),(198.5,234.92),(171.68,235.11),(100,235.11)]]
    bent_link('Handle frame',link_points,R,23.88,34.24,4.71,m['coat'])
    panel('Upper grip',(0,152.91,234.71),36.11,94.72,10.81,24.72,m['grip'],3.41,T)
    for s in (-1,1):
        disc('Bushing',(s*17.61,208.29,231.54),10.97,2.65,m['track'],(s,0,0),.83,79)
        for k in range(4):
            disc('Locating hole',(s*18.98,208.29+7.46*cos(k*pi/2),231.54+7.46*sin(k*pi/2)),1.21,.57,
                 m['black'],(s,0,0),.21,26)
        bolt((s*19.01,208.29,231.54),(s,0,0),3.31)
    panel('Front head',(0,100.28,235.11),38.51,35.84,6.11,36.39,m['motor'],2.77)
    panel('Front shroud',(0,81.84,235.11),37.71,34.76,5.91,4.18,m['track'],1.51)
    panel('Mounting pad',(0,79.41,235.11),26.47,24.12,4.01,2.58,m['motor'],.88)
    panel('Grip insert',(0,78.14,235.07),23.08,20.13,3.17,.74,m['grip'],.34)
    panel('Lock tab',(0,84.14,254.38),9.18,6.41,1.71,5.07,m['track'],.81,T)
    for x in (-12.73,12.73):
        for z in (222.57,247.65):
            bolt((x,79.64,z),F,1.77)
    turn_knob((21.03,99.16,234.73),R,14.89,11.63,lands=52,finish='track')
    panel('Accessory shoe',(0,99.13,254.31),22.87,25.12,2.31,3.04,m['track'],.58,T)
    for s in (-1,1):
        panel('Rail',(s*9.57,99.13,256.07),4.61,24.87,1.25,3.47,m['motor'],.47,T)
    cable('Monitor loom',[[(-60,184.57,124.61),(-79,135.21,127.27),(-37,139.37,150.53),(-25,154,154.26)],
        [(-25,154,154.26),(-10,175.21,158.6),(32.1,201.39,148.11),(32.23,153.22,154.33)],
        [(32.23,153.22,154.33),(32.4,88.16,161),(36.61,42.41,243.83),(89.12,86.43,235.11)]],2.09,m['rubber'])
    end()


def monitor():
    group('Articulated monitor mount')
    disc('Cross shaft',(39.01,100.28,235.11),9.48,46.57,m['track'],R,.81,82)
    for x in (19.34,30.07,41.23,53.47):
        ring('Bearing collar',(x,100.28,235.11),11.33,7.16,5.13,m['motor'],R,.64,80)
    disc('Swivel',(42.16,100.28,235.11),11.13,32.92,m['motor'],T,.83,76)
    for z in (219.21,250.91):
        disc('Axle cap',(42.16,100.28,z),8.71,3.28,m['track'],T,.56,70)
        bolt((42.16,100.28,z+1.69*(1 if z>230 else -1)),T if z>230 else D,3.16)
    panel('Bracket cheek',(61.21,96.72,235.15),14.48,34.41,2.82,11.12,m['track'],.79)
    for z in (-11,11):
        bolt((61.21,91.04,235.15+z),F,3.19)
    end()
    group('5.5 inch main display',(131.68,100.71,235.07))
    panel('Monitor shell',zero,147.26,85.47,5.11,15.97,m['track'],2.73,steps=16)
    panel('Perimeter',(0,6.89,0),147.69,85.61,5.14,3.41,m['motor'],.81,B)
    panel('Cover glass',(0,8.59,0),141.52,79.71,3.24,1.48,m['glass'],.6,B)
    face('Monitor image',(0,9.38,0),121.76,68.49,.88,m['view'],B)
    for s in (-1,1):
        for k in (-1,1):
            bolt((s*65.18,-8.01,k*34.42),F,2.79)
            bolt((s*24.21,-8.71,k*13.44),F,1.86)
    panel('Backplate seam',(0,-7.98,0),58.69,35.26,2.15,.76,m['gap'],.27)
    panel('Backplate',(0,-8.41,0),57.72,34.33,2.01,.64,m['track'],.29)
    logo((0,-8.77,0),15.93,m['motor'])
    panel('Monitor plug',(-34.67,-11.41,0),19.58,14.63,1.89,9.91,m['motor'],1.24)
    panel('Overmould',(-42.32,-13.56,0),10.23,9.71,1.44,7.79,m['grip'],.73)
    panel('Tally seat',(0,-8.08,33.68),10.01,4.5,.87,.64,m['motor'],.27)
    panel('Tally',(0,-8.51,33.69),7.87,3.69,.71,.44,m['red'],.17)
    for i in range(3):
        panel('Function recess',(45.08,-8.21,14.96-i*14.96),10.41,9.49,1.77,1.17,m['gap'],.52)
        panel('Function key',(45.08,-9.12,14.96-i*14.96),9.21,8.83,1.71,2.01,m['grip'],.81)
    panel('Dial pod',(67.62,-5.11,0),14.41,41.01,2.87,23.01,m['coat'],1.83)
    turn_knob((73.49,-5.23,0),R,13.32,12.04,lands=64)
    for z in (-30.52,30.52):
        panel('Side key',(73.55,-.51,z),8.41,10.71,2.02,1.46,m['motor'],.62,R)
    panel('Lugs',(0,-9.46,-33.1),30.47,13.02,2.27,4.29,m['motor'],.72)
    for x in (-8.09,8.09):
        ring('Thread insert',(x,-11.48,-33.06),4.07,2.46,1.14,m['steel'],F,.33,56)
        disc('Recess',(x,-11.53,-33.06),2.54,.61,m['gap'],F,.27,46)
    end()


def model(variant):
    cinema_finish()
    m['coat']=paint('4D magnesium','47474b',.403,.24,.32)
    m['track']=paint('4D powder coat','555559',.409,.27,.18)
    m['red']=paint('Record lamp','c12229',.3,.11,glow=.11)
    m['rail']=paint('Ronin turned lip','69696b',.32,.63)
    m['brushed']=paint('PROSSD aluminium','a4a5a6',.4,.61,.11)
    m['scan']=paint('LiDAR window','5b8558',.184,.3,glow=.075,coat=.48)
    m['coated']=paint('DL PZ objective','ffffff',.109,.19,display='pocket-optic',glow=.078,coat=.34)
    m['view']=paint('Ronin monitor','ffffff',.22,.06,display='ronin-monitor',glow=.38)
    m['weave']=paint('4D twill','ffffff',.33,.34,display='twill',coat=.16)
    body()
    battery()
    panels()
    vertical_stage()
    group('Levelled optical assembly',(0,0,-2.48))
    gimbal()
    imager()
    zoom()
    rangefinder()
    end()
    group('Monitor and overhead handle',(0,0,3.11))
    handle()
    monitor()
    end()
