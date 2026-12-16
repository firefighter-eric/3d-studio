"""Unitree Go2. Static arrangement of the vendor's published visual meshes."""


def go2_finishes():
    m.update({
        'shell':paint('Pale grey shell','a7b2c1',.378,.216,.159,coat=.117),
        'silver':paint('Satin aluminium','d2d4db',.361,.389,.134,coat=.091),
        'mark':paint('White printing','fafcff',.45,.031),
        'decal':paint('Sensor panel','222933',.363,.296,.136),
        'metal':paint('Sensor cage','414957',.357,.401,.138),
        'polymer':paint('Scanning window','19202c',.161,.348,coat=.37),
        'sole':paint('Rubber sole','26272d',.634,.041,.527),
        'livery':paint('Unitree graphics','f0f3f9',.391,.082,glow=.079),
        'flank':paint('Battery cassette','a2afbe',.386,.244,.1),
        'seam':paint('Lacquer reveal','48505d',.318,.414),
        'rub':paint('Dark elastomer','3f4854',.574,.03,.356),
        'grille':paint('Vent shadow','141b25',.507,.218),
        'strut':paint('Shield rail','79828e',.335,.42,.117),
        'sleeve':paint('Pivot plug','b5bec8',.358,.295,.148),
        'mirror':paint('Faceted reflector','cbd1d5',.173,.817),
        'garnet':paint('Optical multicoat','632941',.112,.377,coat=.472),
        'optics':paint('Forehead camera','0c2036',.095,.462,coat=.47),
        'lamp':paint('Floodlight','f9e36a',.299,.177,glow=.497),
        'charge':paint('Battery charge','58da88',.236,.116,glow=1.23),
    })


def model(key):
    go2_finishes()
    parts=unitree_visuals()
    assert len(parts)==33
    for (name,label),obj in parts.items():
        # The calf file already includes a coarser sole in nearly the
        # same place as the dedicated foot. Keep it in the source scene,
        # hidden, and show only the more detailed one on the webpage.
        obj.data.materials.append(m[label])
        if name.endswith('_calf') and label=='sole':
            obj.hide_render=True
            obj.hide_viewport=True
            continue
        micro_finish(obj,36)
    group('Go2 body',UNITREE_FRAMES['base'][0])
    go2_face()
    go2_pack()
    go2_top()
    go2_badges()
    end()
    go2_legs()


def go2_face():
    # Optical centres from the circular openings on the stock nose.
    group('Nose strip',(-.2217,-327.057,42.994),frame(F))
    ring('Recessed camera mount',(0,0,-.118),7.24,5.681,.672,m['black'],T,.13,96)
    ring('Barrel rim',(0,0,.179),5.903,5.475,.447,m['alloy'],T,.063,96)
    disc('Light well',(0,0,-.008),5.631,.396,m['gap'],T,.099,80)
    for j in range(4):
        r=5.264-.493*j
        ring('Baffle',(0,0,.217),r,r-.267,.22,m['iris'],T,.086,80)
    lathe('Fisheye element',zero,[(3.719,.14),(3.719,.325),(3.35,.47),(2.91,.616),
          (2.346,.746),(1.9,.851),(.83,.946),(.14,.981)],m['optics'],T,112,False)
    ring('Lens interference',(0,0,.792),2.239,1.939,.175,m['garnet'],T,.071,80)
    cushion('Entrance pupil',(0,0,.885),(1.922,1.922,.277),m['iris'],(.995,.995),n=72,bands=19)
    # Fine print below the real aperture is too small to transcribe reliably.
    # Short registration marks convey the arc without made-up specifications.
    ring('Index land',(0,0,.517),11.766,7.149,1.089,m['decal'],T,.181,120)
    for i in range(29):
        a=(i-14)*.0871
        r=10.13
        panel('Barrel index',(sin(a)*r,-cos(a)*r,1.083),.22,.883 if i%4 else 1.25,
              .081,.13,m['grey'],.019,T,roll=a*180/pi,steps=2,bevel=1)
    end()
    group('Illuminator',(-.2217,-327.057,6.994),frame(F))
    ring('Lamp seat',zero,9.012,7.716,.978,m['rub'],T,.206,120)
    ring('Bright rim',(0,0,.53),8.593,7.341,1.101,m['steel'],T,.206,120)
    lathe('Light cup',zero,[(7.895,-.57),(7.853,.628),(7.537,.976),(7.208,1.132),
          (6.93,1.127),(6.638,1.048),(6.542,.871),(5.884,.718),(5.237,.487),
          (4.537,.126),(4.408,-.179),(4.338,-.312),(3.753,-.381),(3.67,-.495)],
          m['mirror'],T,136)
    ring('Reflector edge',(0,0,.825),9.287,8.408,.845,m['mirror'],T,.208,112)
    ring('Cup lip',(0,0,1.079),7.118,6.749,.268,m['silver'],T,.085,96)
    ring('Beaded seal',(0,0,.007),4.665,3.77,.594,m['seam'],T,.079,80)
    disc('Emitter carrier',(0,0,-.052),3.958,.405,m['black'],T,.089,80)
    ring('Emitter shroud',(0,0,.213),3.868,2.993,.313,m['rub'],T,.103,96)
    ring('Emitter ring',(0,0,.246),2.963,2.493,.397,m['mirror'],T,.058,88)
    ring('Phosphor rim',(0,0,.236),2.353,1.776,.39,m['gold'],T,.116,72)
    disc('Emitter base',(0,0,.152),1.773,.245,m['strut'],T,.082,80)
    cushion('LED core',(0,0,.306),(1.391,1.391,.693),m['lamp'],(.92,.92),n=72,bands=20)
    end()
    # Joint line above the two number fields, following the cheeks of the
    # vendor mesh. Each half stops short of the black sensor strip.
    cheek=[
        (14.5,-329.55,42.10),(15,-329.37,42.50),(15.5,-328.10,42.98),
        (16,-326.67,43.40),(18,-321.83,44.94),(20,-317.47,46.19),
        (22,-313.28,47.23),(24,-309.15,48.12),(26,-304.97,48.85),
        (28,-300.88,49.41),(30,-296.82,49.89),(32,-292.72,50.34),
        (34,-288.74,50.68),(36,-284.79,51.02),(38,-280.89,51.34),
        (40,-277.06,51.69),(42,-273.30,52.06),(44,-269.64,52.45),
        (46,-266.11,52.84),(48,-262.72,53.22),(50,-259.49,53.58),
        (52,-256.43,53.92),(54,-253.53,54.25),(56,-250.79,54.56),
        (58,-248.19,54.86),(60,-245.74,55.14),(62,-243.43,55.39),
        (64,-241.18,55.63),
    ]
    for sign in (-1,1):
        line=[]
        for x in samples([p[0] for p in cheek],4):
            y,z=profile(cheek,x)
            line.append((-.2217+sign*(x+.069),y-.083,z+.024))
        cord('Crown joint',line,.228,m['seam'],12)
    # The round boss on the crown and the upper lens cover are part of the DAE.
    ring('Sensor top seal',(-.22,-221,83.21),22.23,21.37,.824,m['seam'],T,.137,112)


def pack_radius(z):
    rows=[(-56,74.12),(-53,81.58),(-50,85.91),(-47,89.02),(-44,91.41),
          (-41,93.29),(-38,94.62),(-35,95.6),(-32,96.32),(-29,96.65),
          (-26,96.8),(-15,96.8),(-3,96.8),(7,96.78),(12,96.66),(15,96.36)]
    return profile(rows,z)[0]


def go2_pack():
    # The cover follows the roll under the side shell. Retain the catches
    # and all three pocket cutters as editable elements in the master.
    group('Battery and catches')
    cy,cz,w,h,r=23.8,-20.5,117.1,67.3,4.83
    deck=[]
    for z in samples([cz-h/2,cz-h/2+r,cz-37/2,-24.6,-3,cz+h/2-r,cz+h/2],12):
        a=max(0,abs(z-cz)-h/2+r)
        span=w/2-r+sqrt(max(0,r*r-a*a))
        deck.append([(pack_radius(z)+2.68,y+cy,z) for y in steps(-span,span,51)])
    seam=[row[-1] for row in deck]+[row[0] for row in reversed(deck)]
    cord('Battery perimeter',[(x-.48,y,z) for x,y,z in seam],.737,m['seam'],12,True)
    lid=mantle('Battery cover',deck,m['flank'],3.19,.371)
    for sign in (-1,1):
        y=cy+sign*26.19
        tool=panel('Latch cutter',(98.34,y,-22.72),27.18,26.86,4.71,12,m['gap'],.09,R,steps=8,bevel=1)
        tool.data.polygons.foreach_set('use_smooth',[False]*len(tool.data.polygons))
        recess(lid,tool)
        panel('Latch pocket',(96.93,y,-22.72),27.44,27.22,5,1.28,m['grille'],.226,R)
        panel('Release paddle',(97.823,y+sign*3.93,-22.72),17.61,23.4,3.91,1.557,m['strut'],.682,R)
        panel('Catch lip',(98.31,y-sign*9.517,-22.72),4.02,21.59,1.976,2.125,m['sleeve'],.679,R)
        panel('Latch return',(98.884,y-sign*6.944,-22.72),1.673,18.92,.819,.879,m['strut'],.357,R)
    tool=panel('Power button cutter',(98.34,cy,.91),15.73,20.77,6.46,10.49,m['gap'],.13,R,steps=9,bevel=1)
    tool.data.polygons.foreach_set('use_smooth',[False]*len(tool.data.polygons))
    recess(lid,tool)
    panel('Switch recess',(97.22,cy,.91),16.02,21.24,6.6,1.414,m['seam'],.2,R)
    panel('Membrane switch',(98.45,cy,.96),13.26,18.28,5.67,1.37,m['sleeve'],.552,R)
    arc=[(99.206,cy+3.14*sin(a),1.04+3.14*cos(a)) for a in steps(.596,tau-.596,44)]
    cord('Power symbol',arc,.243,m['seam'],8)
    panel('Power key stroke',(99.184,cy,3.637),.52,3.661,.246,.22,m['seam'],.095,R,steps=5)
    for z in (-14.09,-20.29,-26.49,-32.69):
        x=pack_radius(z)+2.66
        axis=(1,0,-.199) if z<-30 else R
        ring('Charge port',(x,cy,z),1.889,1.483,.54,m['seam'],axis,.142,48)
        disc('Status LED',(x+.157,cy,z),1.548,.487,m['charge'],axis,.181,48)
    for y in (-85.2,-44.2,93.7):
        bolt((89.034,y,-47),(1,0,-.876),2.628,m['seam'])
    end()


def go2_top():
    group('Dorsal fittings')
    for sign in (-1,1):
        # Upper surface heights at 2 mm intervals across the housing.
        # The ridges turn down along their outer edges and curve across
        # at the tail. A flat insert would disappear from the side.
        path=[
            (-78,64.35,62.71,60.85,59.10,57.66,56.41,55.27),
            (-74,63.20,61.62,59.93,58.36,57.13,55.95,54.94),
            (-67,61.61,60.16,58.64,57.48,56.42,55.52,54.61),
            (-51,59.41,58.36,57.29,56.56,55.87,55.24,54.56),
            (-32,58.29,57.59,56.86,56.33,55.77,55.20,54.56),
            (-16,57.86,57.32,56.75,56.28,55.79,55.22,54.56),
            (0,57.63,57.16,56.68,56.24,55.77,55.21,54.56),
            (22,57.56,57.11,56.65,56.19,55.73,55.19,54.56),
            (45,58.03,57.57,57.02,56.42,55.84,55.24,54.59),
            (69,58.92,58.73,58.17,57.36,56.51,55.61,54.78),
            (88,59.36,59.82,59.62,58.94,57.95,56.82,55.63),
            (94,59.30,60.06,60.09,59.55,58.63,57.39,56.12),
            (98,59.24,60.17,60.39,59.95,59.06,57.85,56.52),
        ]
        rows=[]
        for y in samples([p[0] for p in path],4):
            row=[(-.2217+(52+2*i)*sign,y,z+.448) for i,z in enumerate(profile(path,y))]
            rows.append(row[::sign])
        mantle('Rail insert',rows,m['seam'],1.59,.213)
        for yy in (-74.2,94.3):
            bolt((-.2217+58*sign,yy,profile(path,yy)[3]+.445),(.344*sign,0,1),1.41,m['alloy'])
        for y,z in ((-106.95,-95.06),(108.93,-75.23)):
            panel('Underbody bumper',(-.22+sign*46.48,y,z),24.78,22.3,6.49,2.94,
                  m['rub'],1.031,(0,.096,-1),roll=0)
    panel('Expansion cover',(-.22,82.62,57.08),58.93,26.31,2.7,.443,m['seam'],.106,T)
    panel('Expansion hatch',(-.22,82.62,57.32),57.6,25.02,2.28,.746,m['shell'],.246,T)
    for sign in (-1,1):
        bolt((sign*21.52-.22,90.07,57.711),T,1.47,m['edge'])
    for x in (-15.96,15.47):
        panel('Recess',(x,-78.23,57.38),9.68,3.06,1.11,1.474,m['rub'],.37,(0,.135,1))
    end()


def go2_legs():
    for leg,sign in (('FL',1),('FR',-1),('RL',1),('RR',-1)):
        n=(0,sign,0)
        origin,basis=UNITREE_FRAMES[leg+'_thigh']
        group(leg+' upper link',origin,Matrix(basis))
        ring('Drive gasket',(.25,-48.479*sign,.61),48.24,46.08,.731,m['seam'],n,.119,124)
        for a in (0,pi):
            for z in (-17.23,17.41):
                x=.25+41.34*cos(a)
                bolt((x,-52.65*sign,z),(cos(a),0,z*.012),1.74,m['edge'])
        # Flush service screws in the front of the cast leg.
        for x,z in ((28.69,-27),(17.4,-57),(8.45,-90)):
            bolt((x,0,z),(1,0,-.35),2.32,m['mirror'])
        p=Vector((0,16.01*sign,-213))
        ring('Knee insert',p,6.55,5.57,.92,m['sleeve'],n,.224,80)
        disc('Pivot bushing',p+Vector(n)*(.238),5.61,.621,m['seam'],n,.184,80)
        bolt(p+Vector(n)*(.537),n,3.69,m['edge'])
        end()

        origin,basis=UNITREE_FRAMES[leg+'_calf']
        group(leg+' lower link',origin,Matrix(basis))
        # The arch and the rubber tread come directly from the source.
        axle('Pivot barrel',(0,-9.611,0),(0,9.611,0),8.52,m['alloy'],.437,72)
        for s in (-1,1):
            bolt((26.81,s*7,-186),(.857,s*.523,.11),1.799,m['edge'])
        for x,y,z in ((18.26,11.11,-163),(20.06,13.56,-126),(14,16.52,-80)):
            bolt((x,y*sign,z),(-.11,sign,.045),1.765,m['strut'])
        end()


def shoulder_curve(z):
    stations=[(11,96.704),(12.5,96.64),(14,96.49),(16,96.26),
              (20,95.51),(24,94.39),(28,92.86),(32,90.92),(36,88.47),
              (40,85.43),(43,82.67),(45,80.57),(47,78.42),(49,76.13),
              (51,73.79),(52,72.63),(53,71.48),(54,70.46)]
    return profile(stations,z)[0]


def print_strip(path,small):
    # Split each outline into narrow ribbons in order to follow the
    # double-curved side panel without chords cutting through the housing.
    us=sorted(set(p[1] for p in path))
    for a,b in zip(us,us[1:]):
        edges=[]
        for (x,z),(y,v) in zip(path,path[1:]+path[:1]):
            if min(z,v)<(a+b)*.5<max(z,v):
                edges.append((mix(x,y,(a-z)/(v-z)),mix(x,y,(b-z)/(v-z))))
        edges=[p for _,p in sorted((sum(p),p) for p in edges)]
        for left,right in zip(edges[::2],edges[1::2]):
            patch=[]
            for t in steps(.0001,.9999,max(2,int((b-a)*2))):
                q=mix(a,b,t)
                z=(24.85+(q-8)*.099) if small else 27.84+(q-8)*.879
                row=[]
                for e in (left,right):
                    u=mix(*e,t)+.211*(q-8)-68.0
                    if small:
                        row.append((-.2217+.122*u,-328.291,z))
                    else:
                        row.append((shoulder_curve(z)+.429,23.8+.911*u,z))
                patch.append(row)
            ink=quad('Silkscreen',patch,m['livery'],smooth=False)
            trim(ink,.089 if small else .31,0)


def go2_badges():
    # Removable cover, over the earlier deeply recessed mixed-case wordmark.
    group('Side and nose graphics')
    rows=[]
    for z in steps(12.03,51.21,87):
        rows.append([(shoulder_curve(z)+.221,y,z) for y in steps(-126.12,126.55,6)])
    mantle('Side skin',rows,m['shell'],.886,.143)
    panel('Nose print field',(-.2217,-327.717,24.85),18.42,6.14,1.5,1.03,m['decal'],.119,F)
    outlines=[
        [(0,16),(5.5,16),(5.5,3.9),(6.4,3.1),(12.6,3.1),(13.3,4),(13.3,16),
         (18.67,16),(18.67,2.6),(16.2,0),(2.31,0),(0,2.4)],
        [(21.09,0),(21.09,16),(27,16),(34.37,6.87),(34.37,16),(39.49,16),
         (39.49,0),(34.23,0),(26.28,9.45),(26.28,0)],
        [(42.03,0),(42.03,21.35),(47.68,21.35),(47.68,0)],
        [(56.57,-4.94),(56.57,12.62),(49.47,12.62),(49.47,16),(70.26,16),
         (70.26,12.62),(62.47,12.62),(62.47,-4.94)],
        [(72.36,0),(72.36,16),(87.27,16),(89.89,14.23),(89.89,8.49),
         (87.69,6.43),(85.24,6.43),(91.12,0),(84.24,0),(78.45,7.86),(78.45,9.15),
         (83.59,9.15),(84.43,9.71),(84.43,12.48),(83.59,12.9),(77.71,12.9),(77.71,0)],
    ]
    for delta in (92.92,113.89):
        outlines.append([(x+delta,z) for x,z in [(0,0),(0,14.03),(1.97,16),(18.67,16),
                          (18.67,12.62),(5.55,12.62),(5.55,9.68),(17.33,9.68),
                          (17.33,6.2),(5.55,6.2),(5.55,3.47),(18.67,3.47),(18.67,0)]])
    for path in outlines:
        print_strip(path,False)
        print_strip(path,True)
    end()
