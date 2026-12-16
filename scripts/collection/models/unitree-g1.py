"""G1 23 DOF, Rev 1.0, stock rubber hands. Unitree ROS visual geometry."""


def g1_finishes():
    m.update({
        'silver':paint('Satin alloy','c5c9d4',.337,.47,.144,coat=.074),
        'prism':paint('Shell clearcoat','d1d4dc',.329,.435,.113,coat=.128),
        'gun':paint('Joint sleeve','656976',.386,.557,.121),
        'dark':paint('Drive case','343741',.416,.263,.191),
        'drive':paint('Knee drive','282b33',.39,.399,.114),
        'rubberhand':paint('Rubber hand','272931',.652,.008,.527),
        'shoe':paint('Foot jacket','22252d',.498,.084,.397),
        'grip':paint('Outsole','14171d',.715,.014,.562),
        'shellhead':paint('Crown','2b2f3b',.404,.381,.123),
        'neck':paint('Neck base','272a32',.377,.365,.162),
        'letter':paint('Unitree badge','424755',.314,.54),
        'smoke':tinted('Smoked insert','27334d',.479,.15,.194),
        'guide':paint('Cobalt light guide','173cae',.167,.3,glow=.81,coat=.416),
        'dome':paint('Sensor dome','292b34',.135,.47,coat=.47),
        'led':paint('Battery indicator','72e597',.193,.151,glow=1.4),
        'cyan':paint('Visor perimeter','118bff',.233,.11,glow=3.93),
        'blade':paint('Cyan bar','36c5ff',.166,.168,glow=2.19),
        'optic':paint('Depth camera','132c45',.097,.369,coat=.423),
    })


def tint_links(parts):
    palette={
        'pelvis':'dark','pelvis_contour_link':'gun','hip_pitch_link':'dark',
        'hip_roll_link':'silver','hip_yaw_link':'silver','knee_link':'silver',
        'ankle_pitch_link':'gun','ankle_roll_link':'shoe','torso_link':'prism',
        'logo_link':'letter','head_link':'shellhead','shoulder_pitch_link':'silver',
        'shoulder_roll_link':'silver','shoulder_yaw_link':'prism',
        'elbow_link':'silver','wrist_roll_rubber_hand':'silver',
    }
    # Assign disconnected shells by the size of their welded vertex sets.
    # Values refer to the pinned revision, including its small L/R differences.
    finishes={
        'pelvis_contour_link':{8653:'dark'},
        'torso_link':{14666:'gun',11258:'drive',4463:'dark',1485:'black',
                      5877:'dark',3362:'gun',318:'drive',3713:'steel',124:'drive',117:'dark'},
        'hip_roll_link':{485:'gun',488:'gun'},
        'hip_yaw_link':{589:'drive',203:'gun',200:'gun'},
        'knee_link':{778:'dark',773:'dark',684:'gun',469:'gun',470:'gun',244:'steel',238:'steel'},
        'ankle_roll_link':{829:'grip',832:'grip',966:'gun',98:'edge'},
        'shoulder_yaw_link':{979:'drive',988:'drive'},
    }
    for (name,label),obj in parts.items():
        link=name.replace('left_','').replace('right_','')
        data=obj.data
        default=palette[link]
        if link in finishes:
            groups,tags=islands(data)
            keys=[finishes[link].get(len(g),default) for g in groups]
            inks=[keys[tags[p.vertices[0]]] for p in data.polygons]
        elif link=='head_link':
            datum=UNITREE_FRAMES[name][0][2]
            inks=[]
            for face in data.polygons:
                x,y,z=face.center*1000
                window=hypot(x,y-3.68)<22.15 and 437<z-datum<459.4
                inks.append('dome' if window else default)
        elif link in ('elbow_link','wrist_roll_rubber_hand'):
            # Use the part's axial coordinate, so the collar and hand stay
            # on the correct side of their mould lines in a different pose.
            origin,basis=UNITREE_FRAMES[name]
            axis=Matrix(basis).col[0]
            seam,ink=(70.87,'drive') if link=='elbow_link' else (121.28,'rubberhand')
            level=Vector(origin).dot(axis)+seam
            inks=[ink if p.center.dot(axis)*1000>level else default for p in data.polygons]
        else:
            inks=[default]*len(data.polygons)
        slots=list(dict.fromkeys(inks))
        for key in slots:
            data.materials.append(m[key])
        data.polygons.foreach_set('material_index',[slots.index(ink) for ink in inks])
        micro_finish(obj,32)


def indicator_pack():
    group('Battery cassette')
    for x,y,lean in ((96.06,-16.61,.028),(96.27,-10.04,.047),(96.637,-3.46,.052),(96.898,3.11,.018)):
        z=UNITREE_FRAMES['torso_link'][0][2]+185.5
        normal=Vector((1,-lean,0)).normalized()
        point=Vector((x,y,z))
        ring('Indicator bezel',point,2.02,1.38,.72,m['drive'],normal,.117,56)
        disc('Status point',point+normal*.202,1.476,.558,m['led'],normal,.233,48)
    end()


def g1_visor():
    # Front rim stations traced from the stock housing in its own datum.
    # The projection folds under the forehead above the camera array.
    group('Visor assembly',(0,0,UNITREE_FRAMES['head_link'][0][2]-791.72))
    path=[(0,-52.59,1177),(8,-52.49,1177.8),(15,-52.19,1180),(23,-51.52,1185),
          (31,-50.30,1194),(36,-48.94,1204),(40,-47.45,1215),(43,-45.96,1226),
          (45,-44.79,1235),(46,-44.22,1245),(46.7,-45.28,1252),(46.5,-50.17,1260),
          (45.8,-56.04,1266),(44,-61.14,1271),(41,-64.96,1275),(36,-68.29,1279),
          (30,-70.36,1281.74),(23,-71.93,1283.94),(15,-72.99,1285.55),
          (7.4,-73.53,1286.43),(0,-73.74,1286.72)]
    path+=[(-x,y,z) for x,y,z in reversed(path[1:-1])]
    knots=[Vector(v) for v in path]
    sweep=[]
    for i,b in enumerate(knots):
        a,c,d=knots[i-1],knots[(i+1)%len(knots)],knots[(i+2)%len(knots)]
        for t in steps(0,1,9)[:-1]:
            sweep.append(((1-t)**3*a+(4-6*t*t+3*t**3)*b+(1+3*t+3*t*t-3*t**3)*c+t**3*d)/6)
    cord('Light guide gasket',[p+Vector((0,.65,0)) for p in sweep],2.27,m['guide'],18,True)
    cord('Cyan perimeter',[p-Vector((0,.829,0)) for p in sweep],1.368,m['cyan'],18,True)
    cord('Diffusion filament',[p-Vector((0,1.655,0)) for p in sweep],.646,m['blade'],12,True)

    # Optical window remains translucent. Retain the opening through the
    # sides and the factory geometry of the sensor below the crown.
    table=[(1181,3),(1184,13.4),(1192,24.8),(1205,33.8),(1221,39.58),
           (1235,42.71),(1243,43.1),(1246,39.9),(1249,32.2),(1251,19)]
    cover=[]
    for z in samples([k[0] for k in table],5):
        w=profile(table,z)[0]
        cover.append([(u*w,-48.7+.124*(z-1181)+.79*u*u,z) for u in steps(-1,1,40)])
    mantle('Shaded window',cover,m['smoke'],1.21,.14)

    # The oblique slot is recessed beneath the overhang.
    tilt=(0,-.674,-.739)
    group('Depth array',(0,-52.17,1264.43),frame(tilt))
    panel('Camera strip',(0,0,-.5),74.35,14.92,6.88,1.36,m['iris'],.32,T)
    for x,r in ((-30.4,3.36),(-18.86,2.79),(-9.7,2.31),(20.53,1.06),(30.4,3.36)):
        ring('Porthole',(x,0,.268),r+.46,r,.29,m['gun'],T,.074,48)
        disc('Optical recess',(x,0,.36),r,.22,m['black'],T,.069,56)
        ring('Lens coating',(x,0,.508),r*.856,r*.54,.153,m['optic'],T,.067,56)
        disc('Pupil',(x,0,.526),r*.546,.16,m['iris'],T,.069,52)
    end()
    cushion('Status bar gasket',(0,-45.13,1252.4),(33.23,1.22,3.06),m['guide'],(.91,.69))
    cushion('Status bar',(0,-46.03,1252.4),(31.5,1.15,2.17),m['cyan'],(.908,.807),n=88)
    cushion('Diffuser',(0,-46.43,1252.4),(30.38,.96,1.583),m['blade'],(.91,.769),n=80)
    end()


def model(key):
    g1_finishes()
    parts=unitree_visuals()
    assert len(parts)==27
    tint_links(parts)
    indicator_pack()
    g1_visor()
    g1_drive_trim()
    g1_waist()


def g1_drive_trim():
    for side,sign in (('left_',1),('right_',-1)):
        # Stock 23 DOF fixed hand. Do not add the optional pitch/yaw unit.
        origin,basis=UNITREE_FRAMES[side+'wrist_roll_rubber_hand']
        group('Wrist seals',origin,Matrix(basis))
        for x,rad,w in ((-26.5,30.93,1.95),(-23.38,30.88,1.92),(-20.31,30.53,1.75),
                        (-17.4,30.13,1.6),(-4.5,29.7,1.46),(-2.31,29.68,.86)):
            ring('Collar rib',(x,0,0),rad,28.63,w,m['alloy'],R,.294,96)
        for j in range(8):
            a=tau*(j+.5)/8
            group('Catch',(-10.1,29.29*cos(a),29.29*sin(a)),Matrix.Rotation(a-pi/2,3,'X'))
            panel('Lock keeper',zero,9.9,7.29,.68,.48,m['black'],.14,T)
            panel('Tab',(0,0,.212),8.38,5.9,.37,.441,m['gun'],.119,T)
            end()
        end()

        origin,basis=UNITREE_FRAMES[side+'hip_yaw_link']
        group('Inner knee drive',origin,Matrix(basis))
        n=(0,-sign,0)
        p=Vector((-78.273,-45.239*sign,-177.34))
        ring('Seal',p,35.55,34.52,.67,m['gap'],n,.185,128)
        disc('Access cap',p+Vector(n)*.22,34.64,.863,m['drive'],n,.355,128)
        ring('Centre plug',p+Vector(n)*.707,6.89,6.34,.37,m['black'],n,.119,80)
        for j in range(4):
            a=tau*(j+.5)/4
            bolt(p+Vector((29.3*cos(a),-sign*.665,29.3*sin(a))),n,1.514,m['alloy'])
        end()

        origin,basis=UNITREE_FRAMES[side+'shoulder_roll_link']
        group('Shoulder cap',origin,Matrix(basis))
        ring('Circular keyline',(40.236,sign*.39,.124),18.397,18.045,.267,m['gun'],R,.085,128)
        disc('Flush cover',(40.237,sign*.39,.124),18.083,.327,m['prism'],R,.121,128)
        end()

        origin,basis=UNITREE_FRAMES[side+'shoulder_yaw_link']
        group('Inner elbow',origin,Matrix(basis))
        for x,z in ((-5.2,-71.36),(10.73,-91.52),(15.91,-55.32)):
            bolt((x,-sign*41.43,z),n,1.827,m['alloy'])
        end()

        origin,basis=UNITREE_FRAMES[side+'knee_link']
        group('Shin carrier',origin,Matrix(basis))
        for x,z in ((40.31,-210.2),(37.1,-233.8)):
            for y in (-12.2,12.2):
                bolt((x,y,z),(1,0,-.133),1.88,m['edge'])
        end()


def g1_waist():
    group('Pelvic cover and waist bearing',UNITREE_FRAMES['pelvis'][0])
    fairing('Recessed front cover',[
        (-137,0,-37.84,9,2.28,3),(-126,0,-51.7,10,4.02,4),
        (-111,0,-58,12.5,4.76,5),(-101,0,-61,14.4,6.48,5.2),
        (-79,0,-63,20.9,10.56,6.5),(-74,0,-63,21.2,10.7,7),
        (-47,0,-59.9,21.3,10.99,7),(-44,0,-59.12,20.89,10.86,6.4),
        (-41.72,0,-58.1,18.91,9.72,6.1),(-40.33,0,-57.74,16.19,6.13,5.8),
    ],m['dark'],80,4)
    panel('Switch cover',(0,-72.48,-61.94),34.27,34.6,3.85,2.57,m['gun'],.614,(0,-1,.093))
    for sign in (-1,1):
        for x,y,z in ((16.2,-54.49,-37),(43.26,-55.24,-82.27)):
            bolt((sign*x,y,z),(sign*.128,-1,.39) if z>-50 else (sign*.41,-1,-.321),1.637,m['alloy'])
    for z,rad,width in ((-23.75,47.72,1.51),(-14.07,44.68,1.227),(-2.79,44.5,1.66),(9.7,42.86,.92)):
        ring('Waist joint seam',(0,0,z),rad,rad-2.4,width,m['black'],T,.31,128)
    end()
