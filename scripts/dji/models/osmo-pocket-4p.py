"""Osmo Pocket 4P. Studio pose, both lenses facing the operator.
159.5 mm from USB datum to lens housing. Manual v1.0 p7, product gallery.
"""


def dual_camera():
    group('Dual camera',(0,-12.23,135.76))
    # Front window surrounds are cut into the casting. The split line runs
    # BEHIND the tilt axis, with a second, finer break before the heatsink.
    back=panel('Magnesium back',(0,9.63,0),30.92,47.16,8.45,8.65,m['pod'],4.18,
               steps=24,bevel=12,back_edge=.19,axis=B)
    panel('Back seal',(0,5.27,0),30.59,46.86,8.34,.39,m['seal'],.12,steps=22)
    panel('Spine',(0,2.81,0),31.13,47.35,8.56,4.81,m['pod'],.23,steps=24)
    panel('Labyrinth seam',(0,.38,0),30.91,47.14,8.47,.37,m['seal'],.12,steps=22)
    shell=panel('Camera housing',(0,-6.22,0),31.21,47.48,8.62,12.94,m['pod'],2.18,
                steps=28,bevel=11,back_edge=.25)
    recess(back,panel('Cooling recess',(0,14.12,0),18.29,39.28,4.08,4.91,m['gap'],.72,B))
    panel('Heatsink shadow',(0,11.87,0),18.16,39.15,4.01,.79,m['gap'],.32,B)
    for u in range(-2,3):
        panel('Radiator fin',(u*3.47,13.09,0),1.29,38.92-abs(u)**3*.45,.63,
              2.72,m['alloy'],.32,B,steps=12)
    # The two countersinks have different heights, openings and depth profiles.
    # A short flat land at the bottom of each carries the focal-length marking.
    satin=paint('Satin window bevel','636363',.373,.59,.04)
    for z,label,w,h,iw,ih in [(12.31,'3X',24.02,18.21,15.36,13.28),
                               (-9.32,'1-INCH',23.91,21.71,17.37,15.37)]:
        group(label,(0,0,z))
        recess(shell,panel('Front aperture',(0,-11.85,0),w-.16,h-.16,6.08,9.04,m['gap'],.31,steps=24))
        panel('Back blacking',(0,-7.62,0),w-.21,h-.22,6.25,.86,m['gap'],.27)
        rebate('Window seat',zero,[(w-.13,h-.13,6.09,7.89),(w+.09,h+.09,6.2,12.54),
               (w+.09,h+.09,6.2,12.69),(w-.14,h-.14,6.09,12.69),
               (w-.24,h-.24,6.01,12.38)],m['pod'])
        lip=4.75 if z>0 else 5.62
        rebate('Satin countersink',zero,[(w,h,6.16,12.36),(w,h,6.16,12.65),
               (w-.09,h-.09,6.11,12.707),(w-.24,h-.25,6.04,12.71),
               (w-1.59,h-1.51,5.94,12.69),(iw+.94,ih+.79,lip+.34,11.53),
               (iw+.31,ih+.28,lip+.11,11.42),(iw,ih,lip,11.38),(iw,ih,lip,10.97)],
               satin,steps=36,bowed_from=5)
        rebate('Black optical gasket',zero,[(iw+.23,ih+.23,lip+.09,11.08),
               (iw+.07,ih+.07,lip+.03,11.34),(iw-.21,ih-.21,lip-.03,11.35),
               (iw-.42,ih-.42,lip-.08,11.25),(iw-.44,ih-.44,lip-.08,8.45)],
               m['black'],steps=36,bowed_from=0)
        objective(z>0, iw*.5+.02, 11.22)
        lettering(label,(0,-12.715,-h*.5+1.06),3.85 if z>0 else 7.48,
                  1.2 if z>0 else 1.39,m['white'],relief=.096)
        end()
    machined_edges(shell)
    machined_edges(back)
    end()


def cradle():
    gimbal_base(98.32,11.27,9.72)
    group('Swept roll arm')
    # Slices normal to a rounded elbow. The arm merges tangentially into
    # the turntable instead of stepping up the back of the pan cylinder.
    rows=[]
    for i in range(21):
        t=i/20
        a=t*.90
        y=3.7+9.33*sin(a)
        z=102.33+9.33*(1-cos(a))
        rows.append([(x,y-v*sin(a),z+v*cos(a)) for x,v in
                     outline(16.81-t*2.68,9.66-1.56*t,3.06-t*1.16,14)])
    for y,z,w,d,r in [(13.69,108.89,14.21,8.64,1.9),(20.13,116.11,14.26,9.84,1.91),
                      (25.39,122.21,14.54,10.31,1.93),(28.03,125.31,15.11,10.54,2.04),
                      (31.12,129.21,16.74,10.91,2.27),(33.62,133.06,17.49,10.45,2.61)]:
        rows.append([(x,y-v*sin(a),z+v*cos(a)) for x,v in outline(w,d,r,14)])
    sections('Inclined support',rows,m['pod'],reverse=True)
    group('Roll hub',(0,0,137.19))
    disc('Bearing seat',(0,11.23,0),8.59,3.98,m['black'],B,.54,144)
    disc('Rotor',(0,15.07,0),10.86,6.44,m['pod'],B,.93,170)
    ring('Running clearance',(0,18.42,0),10.55,8.53,.66,m['seal'],B,.15,144)
    disc('Roll motor shell',(0,28.14,0),10.94,19.34,m['pod'],B,.94,170)
    roll_end(37.692,0,9.76,5)
    end()
    end()
    group('Continuous tilt yoke',(0,0,137.19))
    # Rounded U channel in plan. Profile is perpendicular to each side or bend.
    rows=[]
    path=[(-19.96,-10.7,0),(-19.96,-2,0)]
    for side in (-1,1):
        for j in range(21):
            a=(j*pi/40)+(pi/2 if side==1 else 0)
            path.append((side*12.65-7.31*cos(a),.51+7.31*sin(a),a))
    path += [(19.96,-2,pi),(19.96,-10.7,pi)]
    for x,y,a in path:
        rows.append([(x+u*cos(a),y-u*sin(a),v) for u,v in outline(6.19,14.23,1.49,16)])
    sections('Yoke',rows,m['pod'],reverse=True)
    for s in (-1,1):
        n=(s,0,0)
        c=(0,-10.13,0)
        group('Tilt bearings',c,frame(n))
        disc('Camera bearing',(0,0,15.88),8.26,1.26,m['black'],T,.27,128)
        ring('Bearing land',(0,0,16.15),9.42,8.05,.51,m['alloy'],T,.14,144)
        disc('Tilt motor',(0,0,19.86),10.99,7.66,m['pod'],T,.82,176)
        ring('End cap split',(0,0,23.57),10.19,9.18,.54,m['seal'],T,.15,144)
        disc('Tilt end',(0,0,24.19),10.32,1.31,m['cap'],T,.45,176)
        ring('Edge polish',(0,0,24.656),9.889,9.776,.124,m['rim'],T,.043,154)
        end()
    end()


def model(variant):
    handset(variant=='alternate')
    cradle()
    dual_camera()
