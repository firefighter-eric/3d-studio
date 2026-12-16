"""SEL2470GM2. Retracted at the 24 mm index, hood off.
The scalloped focus sleeve, zoom and aperture are three separate pieces.
"""


def zoom_controls():
    group('Rocker switches')
    g_master(44.63,38.24,64.68)
    # Smooth/tight control is displaced towards the underside.
    slider(45.39,38.18,-131,21.28,7.23,'',-90)
    for text,angle in [('SMOOTH',-119.35),('TIGHT',-140.53)]:
        legend(text,40.01,38.27,angle,11.18 if text=='SMOOTH' else 9.27,1.68,-90)
    for angle in [-127.6,-134]:
        barrel_tick(39.94,38.27,angle,1.53,.52)
    legend('SONY',44.74,38.24,-89.7,14.25,1.88,180)
    # Both iris switches lie on a conical shoulder.
    for a,label in [(90,'IRIS LOCK'),(-131,'CLICK')]:
        around(label,101.87,33.59,a)
        group('Inclined plate',zero,Matrix.Rotation(radians(30),3,'Y'))
        w,h=(7.06,5.91) if a>0 else (5.72,17.62)
        panel('Trim',zero,w+.93,h+1.08,.95,1.42,m['gap'],.37,T)
        panel('Key',(0,0,.64),w,h*.758,1.01,.97,m['hard'],.44,T)
        if a>0:
            panel('Switch',(0,0,1.11),.51,h*.681,.18,.36,m['pad'],.15,T)
        else:
            for j in range(-4,5):
                panel('Groove',(0,j*1.37,1.11),w*.89,.62,.253,.28,m['ink' if j==0 else 'click'],.13,T)
        end()
        end()
    for a,name in [(-125,'CLICK ON'),(-149,'OFF'),(79,'IRIS LOCK')]:
        legend(name,96.66,36.75,a,14.77 if a==79 else 12.02 if a==-125 else 5.61,1.77,90 if a>0 else -90)
    for a in [-135.1,-141.44]:
        barrel_tick(96.71,36.75,a,1.55,.54)
    around('Lock indicator',96.12,36.79,94.06)
    mesh('Index arrow',[(-.83,-.76,0),(.83,-.76,0),(0,.77,0)],[(0,1,2)],m['ink'])
    end()
    end()


def rear_scale():
    group('Mechanical iris ring')
    shell('Datum sleeve',81.56,83.91,36.66,29.27,'tube')
    fluted(83.77,88.13,37.48,138,'hard',.51)
    shell('Number band',87.39,92.76,36.64,28.13,'hard')
    shell('Gap',92.74,93.14,36.29,30.01,'gap',.11)
    shell('Index band',93.1,97.62,36.73,26.1,'tube')
    for i,t in enumerate(['2.8','4','5.6','8','11','16','22','A']):
        a=10.68*i
        legend(t,90.02,36.641,a,1.41*len(t)+.454,2.22,90,'ink' if i!=7 else 'dot')
        barrel_tick(92.02,36.654,a,1.14,.29)
        if i<6:
            for s in [3.56,7.12]:
                barrel_tick(92.11,36.654,a+s,.76,.19)
    barrel_tick(94.6,36.741,0,2.74,.694)
    end()


def model(variant):
    lens_finishes()
    group('FE 24–70 mm F2.8 GM II',(0,0,43.9))
    group('Front cell')
    front_cell(42.19,41,33.12,10.43,'','',.823)
    barrel('Extending rim',[(3.95,43.28),(4.11,43.7),(4.36,43.9),(10.31,43.9),(10.97,43.63),
                             (14.15,39.52),(14.92,38.45),(15.29,38.08)],35.13,'trim')
    barrel('Guide sleeve',[(7.36,40.88),(7.59,40.88),(12.6,36.01),(20.02,35.09)],33.01,'baffle')
    for j in range(4):
        shell('Stepped baffle',4.39+j*.136,5.15,40.79-j*1.415,39.78-j*1.415,'trim',.049)
    shell('Joint',14.92,17.66,37.84,33.64,'gap')
    barrel_tick(7.97,43.86,0,2.16,1.03,'dot')
    for i,c in enumerate('Ø82  0.21m/0.69ft-0.3m/0.99ft'):
        if c!=' ':
            legend(c,8.39,43.902,-152.44+i*1.62,.315 if c in '.1' else .829,.31 if c=='.' else 1.6,-90)
    end()
    group('Focus collar')
    shell('Inner',15.48,36.49,38.21,33.24,'trim')
    fluted(15.93,34.29,39.71,158,'focus',.73)
    barrel('Rear bevel',[(34.11,39.46),(34.6,39.36),(36.23,38.49),(36.43,38.26)],31.84,'trim')
    shell('Split',36.51,37.16,37.94,31.27,'gap')
    shell('Button ring',36.93,53.57,38.22,29.64,'tube',.37)
    end()
    group('Zoom mechanism')
    shell('Clearance',52.41,81.77,36.42,26.29,'gap')
    shell('Forward shoulder',53.88,56.09,38.61,31.65,'trim')
    fluted(54.39,76.55,39.18,146,'zoom',.71)
    barrel('Zoom bevel',[(76.34,38.83),(76.81,38.84),(77.17,38.69),(79.59,37.43),(80.57,36.74),(81.12,36.74)],29.2,'hard')
    for a,t in [(0,'24'),(21.31,'35'),(46.05,'50'),(69.73,'70')]:
        around('Focal length',79.55,37.498,a)
        group('Taper',zero,Matrix.Rotation(radians(27.7),3,'Y'))
        lettering(t,zero,3.39,2.23,m['ink'],T,90)
        end()
        end()
    barrel_tick(82.45,36.686,0,2.19,.72)
    end()
    rear_scale()
    group('Taper and name plaque')
    shoulder=barrel('Shoulder',[(97.55,36.61),(97.93,36.56),(105.99,31.64),(106.98,31.12),
                    (108.73,30.76),(117.73,30.76),(118.31,30.63),(118.61,30.16),(118.94,29.36)],21.26)
    for w,r,mat in [(5.31,31.046,'gap'),(4.93,31.249,'trim')]:
        arc_band('Name plate',(0,112.64,0),F,r,30.49,w,54.05,125.95,m[mat],.178)
    for i,c in enumerate('FE 2.8/24-70 GM II'):
        if c!=' ':
            legend(c,112.64 if c!='.' else 113.66,31.251,(8.5-i)*3.581,.42 if c in '.I' else 1.43,.43 if c=='.' else 2.36)
    seal=shell('Outer seal',118.66,119.72,29.57,22.31,'pad')
    legend('E-mount',115.96,30.774,104.37,9.24,1.76)
    around('Index',115.74,30.78,90)
    disc('Dot',zero,1.19,.14,m['ink'],T,.062,53)
    end()
    rear_seat(119.9,27.64,21.29,22.41,10,4.6,15.43,[(13,63),(123,181),(217,294)],(-21.82,-13.43,shoulder,seal))
    end()
    zoom_controls()
    optical_train(10.36,110.33,32.97,15.43,11,10.38)
    end()
