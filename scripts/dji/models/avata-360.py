"""Avata 360, visual exterior study in two camera poses.

Coordinates are in millimetres. Horizontal orientation of the envelope and
placement of the guards are inferred from the front and elevated views.
The shell, camera cradle and blades describe appearance only.
"""


def av_camera(panorama):
    # Both views share a single head. The forward lens faces up when
    # the common cradle is rotated, exposing the vented end at the front.
    group('Rolling panoramic camera',(0,-77.52,27.75),
          Matrix.Rotation(-pi/2 if panorama else 0,3,'X'))
    sections_table=[(0,33.71,34.7,9.48),(7.8,33.54,34.68,9.27),
                    (13.74,33.11,34.3,8.94),(17.63,32.57,33.55,8.43),
                    (21.52,30.99,31.94,7.41),(24.76,28.37,29.67,6.09),
                    (26.42,26.33,27.76,5.17),(27.44,24.32,25.67,4.54),
                    (27.75,22.91,24.24,4.47)]
    points=knots(sections_table,4)
    rows=[]
    for z in [-k for k in points[:0:-1]]+points:
        w,h,r=profile(sections_table,abs(z))
        rows.append([(x,y,z) for x,y in outline(w,h,r,22)])
    body=sections('Double ended barrel',rows,m['gimbal2'])
    for side in (-1,1):
        ax=(0,side,0)
        # The lens seat rolls into a low serrated rim and a fine bright
        # edge. The domed front element carries its own centred UV map.
        group('Lens cell',(0,side*16.51,0),frame(ax))
        disc('Back plate',(0,0,-.46),14.89,4.28,m['black'],T,.83,164)
        lathe('Lens finger grip',zero,[(14.47,.46),(14.83,.71),(14.91,1.08),
            (14.88,1.65),(14.69,1.89),(14.37,2.04),(13.05,2.04),
            (12.87,1.97),(12.37,1.68),(10.72,1.66),(10.72,.2)],m['rotor'],T,320,
            mod=[[.0657*cos(i*pi/2) if 1<=j<=4 else 0 for i in range(320)] for j in range(11)])
        ring('Face of bezel',(0,0,1.9),14.2,13.18,.32,m['alloy'],T,.084,163)
        ring('Lens retainer',(0,0,1.82),12.17,10.77,.27,m['iris'],T,.052,175)
        ring('Etched edge',(0,0,1.946),11.32,11.22,.07,m['edge'],T,.019,184)
        optic('Objective',(0,0,1.94),10.98,3.53,m['main'],T,182,44)
        end()
        # A fine split around each end cap, a small recessed grip on
        # the side opposite the lens, and the moulded axle covers.
        w,h,r=profile(sections_table,22.47)
        seam('End joint',[(x,y,22.47*side) for x,y in outline(w,h,r,20)],.116,'gap',True)
        n=(0,side,.253*(-side))
        group('Inset grip',(0,side*16.455,-side*19.32),frame(n))
        recess(body,panel('Grip cut',zero,14.34,4.19,1.02,2.43,m['gap'],.37,T))
        panel('Grip pocket',(0,0,-1.12),14.09,4.09,.92,.94,m['gap'],.43,T)
        panel('Finger ledge',(0,-.76*side,-.571),13.21,1.71,.56,.72,m['rubber'],.26,T)
        end()
        # Short stepped cooling slots terminate either side of the
        # inscription. The slots are cut into the curved ends.
        for x,y,wid in ((0,8.83,31.74),(0,5.74,31.74),(0,-8.83,31.74),(0,-5.74,31.74),
                        (-11.85,-2.31,7.76),(11.85,-2.31,7.76),
                        (-11.85,1.46,7.76),(11.85,1.46,7.76)):
            recess(body,panel('Relief',(x,y,side*27.76),wid,1.05,.48,3.68,m['gap'],
                              .24,T,steps=4,bevel=2))
            panel('Vent shadow',(x if not x else x*.936,y,side*25.98),
                  min(wid,26.36) if not x else 5.6,1.02,.46,.72,m['gap'],.16,T,steps=4,bevel=2)
        lettering('AVATA 360',(0,0,side*27.762),13.63,1.9,m['white'],(0,0,side),0,True)
        axle=(side,0,0)
        disc('Camera bearing',(side*17.22,0,0),11.35,3.19,m['black'],axle,.77,112)
        disc('Pivot coupling',(side*18.43,0,0),9.98,1.63,m['alloy'],axle,.41,112)
        ring('Dust shield',(side*17.56,0,0),10.76,9.42,1.19,m['rim'],axle,.26,92)
    end()

def av_guard(side,front,drop):
    # Rolled profile of the open white hoop. On the shared edge the
    # outer wall blends into its neighbour without reducing the opening.
    perimeter=[(44.26,-11.31),(45.71,-11.23),(46.65,-11.01),
        (47.57,-10.53),(48.39,-9.78),(49.16,-8.69),(49.77,-7.53),
        (50.19,-6.19),(50.24,-3.55),(50.22,-1.66),(50.17,-.73),
        (50.04,-.29),(49.72,0),(49.21,.13),(48.42,.13),(47.85,.04),
        (46.76,-.28),(45.79,-.88),(44.89,-1.87),(44.21,-3.1),
        (43.65,-4.49),(43.33,-5.96),(43.09,-7.59),(42.99,-9.55),
        (43.12,-10.51),(43.39,-10.98),(43.75,-11.23)]
    rows=[]
    for r,z in perimeter:
        row=[]
        for i in range(320):
            a=tau*i/320
            across=r*cos(a)
            limit=44.79+min(0,(r-46.78)*.36)
            y=min(r*sin(a),limit) if front else max(r*sin(a),-limit)
            row.append((side*across,y,z))
        rows.append(row)
    mesh('Flared integral guard',sum(rows,[]),strips(len(rows),320,True),
         m['shell'],flip=side<0)
    # A slight part line at the junction of the two shells.
    pts=[]
    for i in range(242):
        t=radians(118.9+i*122.2/241)
        pts.append((side*50.158*cos(t),50.158*sin(t),-4.53))
    seam('Outside mould joint',[(-x,y,z) for x,y,z in pts],.084,'joint',count=8)
    # Three radial supports meet the lowered seat under the motor.
    for a in ((-108,12,132) if front else (107,-13,-133)):
        group('Bottom stay',zero,Matrix.Rotation(radians(a if side>0 else 180-a),3,'Z'))
        table=[(0,8.14,4.6,.57,0,0),(.16,7.08,4.18,.54,0,-.73),
            (.32,4.81,3.38,.59,0,-.85),(.68,4.62,3.37,.66,0,-.39),
            (.82,5.21,3.91,.56,0,.03),(.93,7.14,5.67,.56,0,.89),
            (1,11.7,5.89,.62,0,1.57)]
        tapered_arm((2,0,-16.77-drop),(46.87,0,-11.64),table,'lower','Radiused motor stay',34)
        end()
    # Two pairs of small feet on the outside rim.
    for a in ((-85,-14) if front else (85,14)):
        group('Perimeter bumper',zero,Matrix.Rotation(radians(a if side>0 else 180-a),3,'Z'))
        rows=[]
        for z,w,h,xc in [(-15.22,2.39,3.71,45.54),(-14.89,3.11,4.57,45.59),
                    (-14.51,3.73,5.14,45.88),(-12.46,4.61,8.54,46.06),
                    (-11.14,5.19,11.41,46.37),(-8.67,5.71,14.3,46.42)]:
            rows.append([(xc+x,y,z) for x,y in outline(w,h,min(2.53,w*.43),7)])
        sections('Raised tab',rows,m['lower'])
        panel('Elastomer tip',(45.62,0,-15.22),2.23,3.53,.93,.63,m['joint'],.23,D,steps=6)
        end()


def av_motor(side,front):
    hand=side*(1 if front else -1)
    disc('Motor seat',(0,0,-17.66),9.98,6.32,m['lower'],T,1.48,96)
    disc('Mount face',(0,0,-20.61),8.12,1.12,m['shell'],D,.39,96)
    for a in (0,120,240):
        fastener((5.2*cos(radians(a)),5.2*sin(radians(a)),-21.12),D,1.26)
    disc('Motor axle',(0,0,-21.15),1.51,.31,m['rim'],D,.093,42)
    lathe('Drive housing',zero,[(7.42,-16.2),(8.53,-15.81),(9.26,-14.8),
           (9.48,-14.23),(9.55,-13.46),(9.55,-2.98),(9.42,-2.51),(9.16,-2.11),
           (8.76,-1.96),(7.98,-1.96),(7.62,-2.23),(7.4,-2.98),(7.4,-6.73),
           (1.68,-6.73),(1.68,-16.2)],m['rotor'],T,112)
    ring('Index band',(0,0,-2.19),9.16,8.41,.55,
         m['index'] if hand<0 else m['rim'],T,.119,104)
    disc('Drive centre',(0,0,-4.63),3.71,8.29,m['alloy'],T,.76,84)
    for i in range(12):
        group('Metal inlay',zero,Matrix.Rotation(tau*i/12,3,'Z'))
        panel('Coil end',(5.94,0,-5.31),2.84,1.96,.68,3.26,m['copper'],
              .71,T,steps=4,bevel=3)
        end()
    # A matt two-hole retainer on the prop and a shallow washer below.
    theta=radians((76 if front else 12)*side)
    group('Retainer',zero,Matrix.Rotation(theta,3,'Z'))
    panel('Hub plate',(0,0,-.43),15.12,4.41,2.19,3.32,m['cap'],.58,T,steps=16)
    disc('Hub crown',(0,0,.864),3.98,1.98,m['cap'],T,.49,92)
    for j in (-1,1):
        fastener((j*5.49,0,1.192),T,1.21)
    disc('Hub centre',(0,0,1.81),1.61,.28,m['rim'],T,.11,62)
    end()
    # Four swept broad leaves. Radius is based on the catalogue diameter.
    # Use an illustrative camber and static clock angles from the front view.
    for j in range(4):
        a=90*j+(31.5 if front else -33)
        group('Blade',zero,Matrix.Rotation(radians(a if side>0 else 180-a),3,'Z'))
        stations=[(2.51,1.64,-.51,1.11),(5.91,2.36,-.62,1.07),
            (8.75,3.66,-1.82,.94),(12.61,6.1,-3.05,.81),
            (19.29,8.53,-4.41,.68),(24.02,9.01,-4.58,.56),(29.2,8.73,-4.51,.51),
            (33.6,7.77,-3.57,.47),(37.48,6.33,-2.03,.44),(40.17,4.14,-.71,.37),
            (41.36,1.23,.98,.25),(41.54,.19,.72,.13)]
        rows=[]
        for x in knots(stations,6):
            half,off,thick=profile(stations,x)
            row=[]
            for k in range(44):
                t=tau*k/44
                y=cos(t)*half
                z=-1.38+.102*half*sin(t)**2-hand*.47*y+sin(t)*thick
                row.append((x,y+hand*off,z))
            rows.append(row)
        sections('Blade shell',rows,m['prop'])
        end()

def av_fork(side):
    # The shoulder of each cheek flows into the guard. Below the
    # horizontal rangefinder there is a separate angled camera facet.
    table=[(-93.68,20.11,45.53,14.12,29.48),
           (-93.34,19.12,46.67,13.06,30.52),
           (-92.31,18.99,47.81,11.41,31.23),
           (-89.03,18.97,48.5,8.12,32.67),
           (-83.98,18.83,43.16,6.14,33.72),
           (-76.38,18.61,36.87,5.87,34.08),
           (-67.12,18.55,31.61,5.63,34.22),
           (-61.23,18.44,29.2,5.65,34.63),
           (-55.22,18.13,28.6,5.77,35.03),
           (-50.22,17.54,28.33,5.83,35.79),
           (-46.86,15.62,28.41,5.92,36.37),
           (-43.41,12.71,28.78,6.36,36.56),
           (-40.78,10.43,28.95,6.43,36.33),
           (-36.23,8.6,28.57,6.64,35.85),
           (-29.81,9.83,26.61,7.29,34.49)]
    rows=[]
    # Each cross section follows the edges of the flat inset plate on
    # the inboard side and the double curvature of the outboard shoulder.
    contour=[(0,.16),(.013,.079),(.045,.04),(.11,.013),(.22,0),
          (.38,.018),(.56,.058),(.68,.092),(.74,.146),(.79,.28),(.84,.51),
          (.896,.626),(.95,.692),(.977,.728),(1,.78),(.998,.842),(.991,.892),
          (.953,.93),(.887,.94),(.719,.949),(.603,.964),(.435,.991),
          (.312,1),(.154,.999),(.076,.984),(.021,.959),(.004,.913),(0,.757)]
    for y in knots(table,6):
        lo,hi,bottom,top=profile(table,y)
        row=[]
        for i,(u,v) in enumerate(contour):
            u0,v0=contour[(i+1)%len(contour)]
            for a in (.125,.5,.875):
                x=lo+(hi-lo)*((1-a)*u+a*u0)
                z=bottom+(top+1.71+3.35*((1-a)*u+a*u0)-bottom)*((1-a)*v+a*v0)
                row.append((side*x,y,z))
        rows.append(row)
    cheek=sections('Contoured vision cradle',rows,m['shell'],reverse=side>0)
    for p in cheek.data.polygons:
        if p.normal.y<-.998:
            p.use_smooth=False
    # A raised flange follows the inside edge of each forearm.
    panel('Axle plate',(side*18.98,-75.51,21.31),35.79,26.24,5.04,1.34,
          m['lower'],.46,(-side,0,0),steps=14)
    group('Front range window',(side*32.66,-93.41,25.86),frame(F))
    recess(cheek,panel('Window seat',(0,0,-.19),14.26,8.99,2.53,2.35,m['gap'],.36,T))
    panel('Laser window',(0,0,-.85),13.29,7.93,2.27,1.48,m['glass'],.31,T,steps=18)
    bezel('Inner reveal',(0,0,-.59),14.14,8.94,2.49,.68,1.71,'joint',T)
    end()
    fastener((side*43.32,-93.67,26.44),F,1.53)
    n=Vector((side*.119,-.704,-.7)).normalized()
    centre=Vector((side*33.73,-90.71,13.46))
    group('Angled down-view facet',centre,frame(n))
    panel('Camera platform',(0,0,-2.43),14.52,13.53,5.53,4.74,m['lower'],1.43,T)
    recess(cheek,disc('Optical well',(0,0,.81),6.22,4.23,m['gap'],T,.26,92))
    sensor((0,0,.22),T,5.32,1.54,'shell')
    end()
    fastener((side*22.69,-70.61,6.03),D,1.19)


def av_spine():
    table=[(-44.23,18.89,7.46,24.91,35.88,.57,.47),
           (-43.86,20.19,6.66,24.97,36.57,.54,.47),
           (-42.88,23.89,6.19,25.01,37.27,.54,.48),
           (-40.68,25.33,5.92,25.01,37.67,.52,.47),
           (-36.64,25.92,5.78,24.71,37.81,.5,.48),
           (-23.61,25.78,5.44,24.5,37.52,.47,.47),
           (-9.42,25.12,5.26,24.56,37.31,.48,.43),
           (10.52,24.93,5.39,24.39,36.96,.46,.42),
           (29.24,25.22,5.92,24.43,36.62,.44,.48),
           (50.28,24.93,6.18,24.1,36.13,.46,.54),
           (67.1,24.01,6.33,23.75,35.69,.46,.52),
           (85.14,22.87,6.42,23.44,35.19,.46,.53),
           (95.01,21.75,6.61,22.74,34.7,.47,.48),
           (97.74,20.62,6.93,22.66,34.29,.53,.48),
           (98.53,19.98,7.51,22.54,33.81,.59,.53),
           (98.98,19.06,8.18,22.41,33.18,.61,.59)]
    table=[(y,w,z0,z+.99,z1+2.92,tu,tl) for y,w,z0,z,z1,tu,tl in table]
    shell=skin('Fairing and battery',table,m['shell'],6,168)
    p,n=survey(table,0,-37.29)
    panel('Status well',p,6.92,2.85,.934,.35,m['joint'],.12,n)
    panel('Aircraft status',p+n*.148,6.05,2.08,.72,.36,m['green'],.154,n)
    p,n=survey(table,0,60.03)
    logo(p+n*.054,15.24,m['white'],n)
    # Parting line at the bottom of the removable pack and matching
    # release pads. Only the visible portions of the seam are carried.
    for side in (-1,1):
        edge=[air_point(profile(table,y),y,pi+.31 if side>0 else -.31)
              for y in knots(table,5) if 5<=y<98.49]
        seam('Pack split',edge,.14,'joint')
        n=(side,.083,0)
        group('Battery clip',(side*22.85,84.18,21.76),frame(n))
        panel('Button seat',zero,13.83,14.96,3.47,2.59,m['joint'],.94,T)
        panel('Pack release',(0,0,1.11),12.87,13.81,3.15,2.43,m['lower'],.83,T)
        for j in range(5):
            panel('Grip rib',(0,1.81*(j-2),2.39),9.34,1.12,.53,.59,
                  m['wing'],.28,T,steps=6,bevel=3)
        end()
        # Vents by the heel of the latch continue around the lower case.
        for j in range(5):
            y=56.13+3.67*j
            c=profile(table,y)
            x,z=c[0]*.948,13.67
            panel('Rear inlet',(side*x,y,z),1.72,9.74,.794,1.32,
                  m['joint'],.39,(side,.079,-.32),side*-24,steps=8)
    # Tail-mounted button and four independently defined level windows.
    panel('Power recess',(7.98,99.06,20.08),11.16,5.89,1.94,.45,m['rim'],.062,B)
    panel('Power key',(7.98,99.34,20.08),10.54,5.29,1.69,.32,m['wing'],.117,B)
    for j in range(4):
        x=-2.16-j*3.62
        panel('Level socket',(x,99.049,20.08),1.94,3.23,.83,.491,m['joint'],.06,B,steps=8)
        panel('Battery level',(x,99.19,20.08),1.37,2.57,.66,.218,
              m['green'] if j<3 else m['indicator'],.087,B,steps=8)
    # Ports in a separate low shoulder underneath the hoop.
    port=panel('Recessed connection bay',(23.24,36.96,11.79),30.13,10.74,3.61,
               7.81,m['lower'],1.43,R,steps=16)
    usb_c(port,(27.135,43.78,11.88),R)
    card_slot(port,(27.145,30.86,11.85),R)
    # Cut back the mating body behind the bay to expose both sockets.
    recess(shell,panel('Bay opening',(25.43,36.96,11.79),29.67,10.27,3.33,
                       10.27,m['gap'],.8,R,steps=10))
    for poly in port.data.polygons:
        if poly.normal.x>.99999:
            poly.use_smooth=False
    panel('Radiator cavity',(0,38.71,5.49),36.92,81.44,5.72,3.41,m['joint'],1.26,D)
    for i in range(-7,8):
        x=i*2.32
        length=75.68-.105*x*x
        panel('Extruded cooling fin',(x,38.07,3.47),1.18,length,.572,3.53,
              m['sink'],.39,D,steps=6,bevel=4)
    panel('Infrared mount',(0,75.61,4.41),22.75,9.42,3.5,4.85,m['lower'],1.32,D)
    panel('Lower window',(0,75.61,1.91),20.72,7.45,2.9,.433,m['glass'],.18,D)
    for x in (-6.41,0,6.41):
        disc('IR spot',(x,75.61,1.69),2.64,.32,m['lens'],D,.138,62)
        ring('Optical seal',(x,75.61,1.64),2.75,2.46,.27,m['alloy'],D,.11,63)
    for side in (-1,1):
        panel('Battery foot',(side*14.15,90.93,4.97),6.72,12.71,2.71,8.77,
              m['lower'],1.76,D)
        panel('Sole',(side*14.15,90.93,.65),5.61,11.56,2.16,1.3,m['rubber'],.53,D)
        for y in (-29.51,-11.19,79.65):
            p,n=survey(table,side*18.62,y,True)
            fastener(p,n,1.39)

def av_bridge(side):
    # A radiused waist at each end of the common divider between hoops.
    # Keep the triangular aperture by the spine clear.
    for sign in (-1,1):
        rows=[]
        for y,w,d in [(-10.44,5.78,31.12),(-8.29,7.75,30.51),
                       (-6.11,10.22,28.86),(-3.18,12.66,25.71),
                       (-1.34,15.13,23.69),(0,16.14,22.69),
                       (1.34,15.13,23.69),(3.18,12.66,25.71),
                       (6.11,10.22,28.86),(8.29,7.75,30.51),(10.44,5.78,31.12)]:
            rows.append([(side*(72.45+sign*d)-x,y-4.545,28.75+z+.012*y)
                         for x,z in outline(w,11.09,min(2.74,w*.38),11)])
        sections('Fused guard waist',rows,m['shell'])
    panel('Central divider',(side*72.45,-4.545,28.54),45.03,5.21,2.17,10.87,m['shell'],
          1.78,T,steps=13)
    # Long, tapered inner and rear webs carry the guard onto the body.
    for a,b in [((17.8,-36.75,28.23),(34.67,-20.76,28.07)),
                ((17.81,28.21,27.74),(34.38,11.73,27.72)),
                ((16.94,75.67,26.28),(35.56,67.33,29.15))]:
        tapered_arm((side*a[0],a[1],a[2]),(side*b[0],b[1],b[2]),
            [(0,17.87,17.81,.76,0,0),(.182,15.12,15.43,.77,0,.31),
             (.44,13.44,12.14,.66,0,.43),(.73,10.44,10.62,.57,0,.48),
             (1,12.03,10.79,.62,0,0)],'shell','Swept root',64)


def av_blend():
    # Keep the individual lofts as editable parts in the master. Fuse the
    # guard and fairing in a separate display mesh for continuous highlights.
    import bmesh
    mould=bmesh.new()
    tools=[]
    for obj in list(bench['scene'].objects):
        if obj.type!='MESH' or not obj.name.startswith(('Flared integral guard',
                'Contoured vision cradle','Swept root','Fused guard waist',
                'Central divider','Fairing and battery','Camera platform')):
            continue
        mould.from_mesh(obj.data)
        for mod in obj.modifiers:
            if mod.type=='BOOLEAN':
                tools.append(mod.object)
        obj.hide_render=True
        obj.hide_viewport=True
    data=bpy.data.meshes.new('One-piece moulding')
    mould.to_mesh(data)
    mould.free()
    data.materials.append(m['fairing'])
    shell=bpy.data.objects.new('Continuous airframe',data)
    bench['collection'].objects.link(shell)
    fusion=shell.modifiers.new(name='Weld the fairing',type='REMESH')
    fusion.mode='VOXEL'
    fusion.voxel_size=.00054
    fusion.use_smooth_shade=True
    smooth=shell.modifiers.new(name='Fillet intersections',type='SMOOTH')
    smooth.factor=.84
    smooth.iterations=31
    reduce=shell.modifiers.new(name='Planar reduction',type='DECIMATE')
    reduce.ratio=.48
    for tool in tools:
        recess(shell,tool)


def model(variant):
    airframe_finish('a7a7aa','9d9ea1','a3a4a8','232427')
    m['fairing']=paint('Continuous moulding','a7a7aa',.528,.083)
    m['prop']=paint('Composite blade','232427',.594,.19,.061)
    m['index']=paint('Warm index band','fc9b43',.36,.36)
    m['joint']=paint('Guard seams','636469',.45,.17)
    m['copper']=paint('Motor copper','aa6a3d',.35,.66)
    m['sink']=paint('Belly cooling fins','888b8d',.51,.42,.1)
    av_camera(variant=='panorama')
    group('Body')
    av_spine()
    end()
    for side in (-1,1):
        group('Left cheek' if side<0 else 'Right cheek')
        av_fork(side)
        av_bridge(side)
        end()
        for front in (True,False):
            pos=(side*72.76,-49.26,34.86) if front else (side*72.14,40.18,34.97)
            group('Front rotor' if front else 'Rear rotor',pos)
            drop=4.855 if front else 3.875
            av_guard(side,front,drop)
            group('Recessed motor',(0,0,-drop))
            av_motor(side,front)
            end()
            end()
    av_blend()
