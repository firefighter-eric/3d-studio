"""RF 24-70mm F2.8 L IS USM, retracted at the 24 mm index.
The zoom ring has a taper through the knurling and a separate engraved
skirt. The control and focus grips are independent in the master.
"""


def zoom_sleeve():
    group('Variable section grip')
    # Unbroken ribs follow the waist. Each station retains its local
    # moulding depth rather than scaling the flute relief with diameter.
    profile_y=[(55.93,41.86,0),(56.04,42.11,.47),(56.26,42.51,.9),
               (56.6,42.69,1),(69.34,42.69,1),(72.46,42.69,1),(73.31,42.52,1),
               (78.42,40.97,1),(79.62,40.77,1),(86.23,40.77,1),
               (86.47,40.64,.86),(86.71,40.34,.44),(86.83,40.19,0)]
    rows=[]
    for y in samples([pt[0] for pt in profile_y],3):
        r,k=profile(profile_y,y)
        row=[]
        for i in range(134):
            for p,h in [(0,0),(.074,.045),(.131,.72),(.185,.924),(.267,.99),(.539,1),
                        (.636,.97),(.728,.88),(.8,.57),(.88,.091),(.953,.011)]:
                a=tau*(i+p)/134
                radius=r-.72*(1-h*k)
                row.append((radius*cos(a),y,-radius*sin(a)))
        rows.append(row)
    sections('Zoom knurl',rows,m['zoom'],False)
    barrel('Backing sleeve',[(54.29,41.52),(55.87,41.89),(57.21,42.01),(72.6,42.01),
                             (73.42,41.83),(79.05,40.23),(80.42,40.14),(85.23,40.14),
                             (86.41,40.02),(89.62,39.97)],34.03,'zoom')
    shell('Scale skirt',86.55,91.37,40.31,34,'hard',.23)
    for a,label in [(0,'24'),(-18.39,'35'),(-43.75,'50'),(-69.48,'70')]:
        legend(label,89.07,40.33,a,3.11,2.48)
    shell('Gap',91.19,91.86,39.92,33.04,'gap',.096)
    end()


def selectors():
    group('AF and stabiliser')
    for angle,marks in [(58.66,['AF    MF']),(90.91,['ON   OFF','STABILIZER'])]:
        around('Control',101.32,40.19,angle)
        panel('Rebate',zero,14.27,6.33,1.74,.72,m['tube'],.34,T)
        panel('Channel',(0,0,.341),12.71,5.39,1.03,.31,m['gap'],.151,T)
        panel('Tab',(-.67,0,.54),9.83,4.88,1.23,1.13,m['click'],.52,T)
        for x in [-3.59,-1.64,.34,2.34]:
            panel('Indent',(x,0,1.12),.32,4.04,.14,.159,m['hard'],.074,T)
        panel('Position',(-.68,0,1.17),.64,4.17,.249,.14,m['ink'],.05,T)
        end()
        for j,label in enumerate(marks):
            legend(label,101.31,40.19,angle-6.41-3.84*j,10.89 if not j else 12.96,1.74,0)
    slider(99.74,40.26,-86,11.16,4.49,'',0,True)
    legend('LOCK',99.74,40.19,-92.73,7.95,1.87,180)
    end()


def model(variant):
    rf_finishes()
    group('RF 24-70mm F2.8 L IS USM',(0,0,44.25))
    group('Hood seat')
    front_cell(42.22,41,33.17,12.12,'CANON LENS RF24-70mm F2.8 L IS USM','Ø82',.48)
    shell('Foot',3.91,8.47,42.14,40.71,'trim')
    shell('Ridge',5.92,7.84,43.94,40.79,'hard',.264)
    shell('Separation',7.68,8.4,43.15,38.32,'gap',.113)
    shell('Front tube',8.23,13.55,43.94,38.14,'tube',.193)
    shell('Red ring',13.53,14.69,43.91,38.39,'stripe',.11)
    barrel_tick(6.99,43.95,88.37,1.18,.92,'stripe')
    end()
    group('Control and focus rings')
    shell('Control sleeve',14.44,32.12,43.18,38,'hard',.16)
    diamonds(14.94,25.53,44.18,168,6,.47)
    shell('Trim',25.66,31.04,43.93,38.01,'tube',.28)
    shell('Split',30.99,32.01,43.68,38.01,'gap',.12)
    fluted(31.73,49.08,44.25,189,'focus',.617)
    shell('Focus journal',31.62,52.14,42.64,35.74,'trim',.35)
    shell('Lip',48.98,49.83,43.96,39.91,'hard',.17)
    barrel('Taper',[(49.86,43.81),(50.12,43.89),(52.51,43.89),(55.81,42.56),(56.17,42.19)],34.83)
    end()
    zoom_sleeve()
    group('Control housing')
    barrel('Tail',[(91.57,39.97),(91.81,40.17),(111.84,40.17),(112.42,40.06),
                   (115.91,37.88),(116.69,37.27),(117.09,36.93),(117.44,34.46)],27.13)
    barrel_tick(92.85,40.2,0,1.74,.512)
    rf_mark(99.26,40.19,'24-70')
    selectors()
    rf_skirt(125.7)
    rf_bayonet(125.7)
    end()
    optical_train(12.07,116.2,33.06,18.62,9,9.06)
    end()
