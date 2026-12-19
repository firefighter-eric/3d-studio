"""Osmo Pocket 4. Operator-facing, 20 mm equivalent single camera.

Registration: 698 px overall in the 870 px front plate. Tilt ends span
176 px, lens housing 128 px high, pan motor 110 px across. The fourth
contact and rear vent returns are visible in DJI's standard-combo photos.
"""


def single_window():
    # The outer mask is a bowed rectangle, the interior has a circular port.
    # Both lie above a true cavity in the front casting.
    group('Magnetic front glass',(0,-12.32,1.02))
    mask=paint('Single camera mask','1c2224',.181,.23,coat=.31)
    trim=paint('Warm filter bevel','d5c8b8',.29,.49)
    rebate('Steel surround',zero,[(23.57,17.09,4.6,-1.6),(23.69,17.22,4.77,.24),
           (23.54,17.12,4.72,.42),(23.31,16.84,4.61,.49),
           (23.06,16.63,4.49,.49),(22.82,16.42,4.42,.27)],m['end'],steps=28,bowed_from=0)
    rebate('Magnetic filter mask',zero,[(23.19,16.78,4.61,-.22),(23.15,16.74,4.57,.33),
           (23.04,16.63,4.51,.49),(22.79,16.38,4.38,.54),
           (22.49,16.08,4.22,.55),(17.08,12.35,3.23,.55),(16.54,11.97,3.11,.41),
           (16.43,11.87,3.06,-.33)],mask,steps=28,bowed_from=0)
    rebate('Bright perimeter',zero,[(16.98,12.24,3.23,.29),(16.94,12.21,3.21,.5),
           (16.83,12.09,3.19,.55),(16.64,11.92,3.14,.52),(16.53,11.78,3.1,.3)],trim,steps=28,bowed_from=0)
    rebate('Optic bed',zero,[(16.74,12.02,3.17,-.74),(16.71,11.99,3.16,.38),
           (16.56,11.88,3.09,.48),(16.26,11.58,2.96,.48),
           (10.45,10.45,5.18,.32),(10.11,10.11,5.05,.24),(10.03,10.03,5.01,-.68)],m['rim'],steps=28,bowed_from=0)
    ring('Port seal',(0,-.04,0),5.066,4.69,.38,m['black'],edge=.078,count=164)
    ring('Pupil chamfer',(0,-.064,0),4.82,4.57,.194,m['tint'],edge=.052,count=164)
    objective(False,4.73,.1,single=True)
    end()


def camera_pod():
    group('One inch camera',(0,-7.03,130.95))
    # Independent shoulders and a shallow equatorial part line. The shell
    # follows the rounded profile of the sensor can between the end bells.
    front=panel('Camera casting',(0,-6.34,0),26.02,26.5,4.58,12.26,m['pod'],
                2.77,steps=32,bevel=14,back_edge=.22)
    cavity=[[(x,y,z+1.02) for x,z in aperture(23.44,16.95,4.55,28,True)]
            for y in (-6.82,-16)]
    recess(front,sections('Bowed objective pocket',cavity,m['gap']))
    machined_edges(front)
    panel('Optical black',(0,-7.39,1.02),22.17,15.18,4.4,1.08,m['gap'],.46,steps=21)
    single_window()
    panel('Light seal',(0,-.16,0),25.74,26.21,4.52,.38,m['seal'],.11,steps=24)
    # Vent openings wrap from the back to the top and bottom. The fins are
    # independent rounded castings, stopping just below the shell surface.
    back=panel('Heat spreader',(0,6.19,0),26.02,26.5,4.58,12.53,
               m['pod'],4.24,B,steps=29,bevel=15,back_edge=.22)
    recess(back,panel('Radiator bay',(0,9.86,0),15.21,30.21,2.63,12.19,m['gap'],.91,B))
    machined_edges(back)
    panel('Cooling well',(0,7.28,0),15.08,24.26,2.7,7.83,m['gap'],3.13,B,steps=18,bevel=8)
    for x in (-5.46,-2.73,0,2.73,5.46):
        panel('Heat sink web',(x,7.26,0),9.38,25.69,4.68,1.13,m['alloy'],.29,R,
              steps=24,bevel=6)
    end()


def single_cradle():
    gimbal_base(98.32,11.27,9.47)
    group('Inclined gimbal arm')
    # On this body the support meets a short, four-contact roll motor.
    # Blend the flat top of the pan motor first, then the rising strut.
    rows=[]
    for j in range(25):
        a=1.078*j/24
        y=3.92+6.63*sin(a)
        z=102.77+6.63*(1-cos(a))
        w=15.99-1.56*sin(a)
        d=8.79-1.13*sin(a)
        rows.append([(x,y-v*sin(a),z+v*cos(a)) for x,v in outline(w,d,1.78,17)])
    for y,z,w,d in [(11.13,109.34,14.59,7.79),(13.04,112.92,14.61,7.76),
                    (15.47,117.43,14.63,7.82),(17.54,121.26,14.77,7.95),
                    (19.43,124.81,15.03,8.06),(20.52,126.87,15.6,8.14)]:
        rows.append([(x,y-v*sin(a),z+v*cos(a)) for x,v in outline(w,d,1.77,17)])
    sections('Radius into support',rows,m['pod'],reverse=True)
    end()
    group('Roll axis',(0,0,130.95))
    disc('Roll sleeve',(0,13.31,0),10.62,4.69,m['pod'],B,.65,144)
    ring('Isolation gasket',(0,15.69,0),10.21,7.91,.54,m['black'],B,.17)
    disc('Roll motor',(0,19.88,0),10.89,8.17,m['pod'],B,.73,176)
    roll_end(23.88,0,10.31,4)
    end()

    group('Tilt axis',(0,0,130.95))
    # The cheeks turn inwards just aft of the sensor, leaving an air gap
    # between the back of the radiator and the curved cross member.
    rows=[]
    path=[(-15.62,-7.04,0),(-15.62,1.2,0)]
    for side in (-1,1):
        for j in range(23):
            a=(j*pi/44)+(pi/2 if side==1 else 0)
            path.append((side*10.43-5.19*cos(a),3.61+5.19*sin(a),a))
    path.extend([(15.62,1.2,pi),(15.62,-7.04,pi)])
    for x,y,a in path:
        rows.append([(x+u*cos(a),y-u*sin(a),v) for u,v in outline(4.29,14.42,1.09,17)])
    sections('Wraparound fork',rows,m['pod'],reverse=True)
    for side in (-1,1):
        group('Tilt motor',(0,-6.73,0),frame((side,0,0)))
        disc('Bearing',(0,0,13.08),9.98,1.28,m['black'],T,.36,148)
        lathe('Stepped motor casing',zero,[(9.66,13.28),(10.2,13.36),(10.56,13.53),
              (10.72,13.79),(10.78,14.07),(10.78,15.76),(10.75,15.99),
              (10.66,16.31),(10.52,16.41),(9.71,16.48),(9.35,16.32),(9.35,13.4)],
              m['pod'],T,188)
        ring('End cap line',(0,0,16.49),10.4,9.77,.315,m['seal'],T,.09,160)
        lathe('Tapered end bell',zero,[(9.97,16.31),(10.51,16.41),(10.58,16.52),
              (10.54,16.73),(10.21,17.72),(10.13,17.86),(10.01,17.97),
              (9.84,18.05)],m['cap'],T,184,loop=False)
        ring('Polished rim',(0,0,17.986),10.03,9.92,.095,m['rim'],T,.035,144)
        end()
    end()


def model(variant):
    handset(variant=='alternate',single=True)
    single_cradle()
    camera_pod()
