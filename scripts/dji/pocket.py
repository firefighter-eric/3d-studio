"""Shared machining for the Pocket 4 series, in mm. Front = operator + screen.
The visible features are reconstructed from photos, not engineering internals.
"""


def pocket_finishes(single):
    m['grip']=paint('Pocket graphite body','6f6f71' if single else '58585a',.49,.17,.44)
    m['pod']=paint('Pocket motor finish','525254' if single else '4b4b4d',.365,.38,.18)
    m['soft']=paint('Diagonal TPE','373739' if single else '353537',.627,.04,.78)
    m['key']=paint('Ceramic grey','6d6d70' if single else '5d5d5f',.448,.14,.22)
    m['rim']=paint('Milled graphite','666669',.365,.46)
    m['cap']=paint('Circular satin face','545457' if single else '505053',.43,.32,.1)
    m['end']=paint('Motor end bevel','858587',.31,.58,.08)
    m['tint']=paint('Chamfer reflection','738382',.212,.76)
    m['seal']=paint('Moulded kerf','202024',.6,.01)
    if single:
        m['signal']=paint('Amber shutter','ff9438',.38,.16,glow=.25)
    else:
        m['signal']=paint('Vermilion shutter','ff2c3b',.36,.12,glow=.22)
    m['stamp']=paint('Pressed logotype','29292b',.49,.13)
    m['mesh']=paint('Woven stainless','5b5b5d',.47,.29)


def aperture(w,h,r,steps,bow):
    # Each side of the lens opening has a continuous crown instead of a
    # straight segment at its widest point. Keep a short flat at each pole.
    if not bow or r>=.49*w:
        return outline(w,h,r,steps)
    a,b=w*.5,h*.5
    points=[]
    for i in range(steps+1):
        t=i/steps
        x=a-r*t*t*(1.11-.11*t)
        y=.012+(b-.012)*(1-(1-t)**2*(1+.36*t))
        points.append((x,y))
    return (points + [(-x,y) for x,y in reversed(points)] +
            [(-x,-y) for x,y in points] + [(x,-y) for x,y in reversed(points)])


def rebate(label, at, rows, mat, axis=F, steps=20, bowed_from=None):
    """Open rectangular annulus. Profile goes up the outer wall, back down the inside."""
    c, basis = Vector(at), frame(axis)
    verts = [c+basis @ Vector((x,y,z)) for i,(w,h,r,z) in enumerate(rows)
             for x,y in aperture(w,h,r,steps,bowed_from is not None and i>=bowed_from)]
    return mesh(label, verts, strips(len(rows),4*(steps+1)), mat)


def microphone(shell, center, axis, radius):
    c,n=Vector(center),Vector(axis)
    recess(shell,disc('Pickup bore',c-n*.48,radius,1.42,m['gap'],axis,.1,56))
    ring('Pickup lip',c-n*.05,radius+.048,radius-.14,.21,m['rim'],axis,.035,64)
    disc('Dark fabric',c-n*.35,radius-.04,.23,m['gap'],axis,.026,48)
    group('Mic weave',c,frame(axis))
    for i in range(-3,4):
        x=i*(radius-.19)/3.5
        h=sqrt((radius-.14)**2-x*x)*2
        for angle in (45,135):
            t=radians(angle)
            panel('Screen wire',(x*cos(t),x*sin(t),-.181 if angle==45 else -.14),
                  .056,h,.027,.048,m['mesh'],.012,T,angle,steps=2,bevel=1)
    end()


def handle_shell():
    # The shoulder separates at the top of the side microphones.
    path=[(0,17.94,13.36,2.94,1.7),(.052,20.51,14.99,3.31,1.7),
          (.23,22.67,16.57,3.61,1.7),(.57,24.72,18.4,3.89,1.7),
          (1.09,26.61,20.15,4.27,1.7),(1.77,28.29,21.6,4.63,1.7),
          (2.62,29.88,22.72,4.98,1.7),(3.67,31.22,23.46,5.31,1.7),
          (4.8,32.24,23.82,5.59,1.7),(6.15,32.97,23.94,5.76,1.7),
          (7.61,33.39,23.96,5.88,1.7),(9.09,33.5,23.96,5.91,1.7),
          (32,33.5,23.96,5.91,1.7),
          (33.2,33.5,23.88,5.91,1.74),(34.5,33.5,23.45,5.83,1.955),
          (36.7,33.5,22.38,5.72,2.49),(38.4,33.5,21.87,5.68,2.745),
          # Local support loops keep the shoulder roll-off above the side vents.
          (40,33.5,21.75,5.68,2.805),(40.39,33.5,21.75,5.68,2.805),
          (78.86,33.5,21.75,5.68,2.805),(83.14,33.5,21.75,5.68,2.805),
          (83.64,33.5,21.75,5.68,2.805),
          (83.8,33.43,21.68,5.65,2.805),(83.87,33.24,21.49,5.58,2.805)]
    crown=[(84.02,33.24,21.49,5.58,2.805),(84.09,33.43,21.68,5.65,2.805),
           (84.24,33.5,21.75,5.68,2.805),(85.36,33.47,21.75,5.71,2.805),
           (86.63,33.27,21.74,5.88,2.8),(88.03,32.68,21.7,6.31,2.78),
           (89.51,32.26,21.66,6.92,2.73),(90.82,31.65,21.58,7.61,2.62),
           (92.38,30.21,21.45,8.77,2.43),(93.91,28.14,21.38,9.91,2.11),
           (95.14,26.34,21.37,10.4,1.8),(96.14,24.96,21.52,10.73,1.43),
           (97.05,23.46,21.9,10.92,1.19),(97.86,22.49,22.14,11,1.05),
           (98.28,22.25,22.21,11,1.05),(98.41,22.1,22.1,11,1.05)]
    for name,profile,mat in [('Handset casting',path,m['grip']),
                             ('Joint gasket',[(83.76,33,21.3,5.53,2.805),(84.17,33,21.3,5.53,2.805)],m['seal']),
                             ('Crown',crown,m['grip'])]:
        obj=sections(name,[[(x,y+yc,z) for x,y in outline(w,h,r,24)] for z,w,h,r,yc in profile],mat)
        if profile is path:
            handle=obj
    usb_c(handle,(0,1.45,0),D)
    for s in (-1,1):
        n=(s,0,0)
        recess(handle,panel('Rail slot',(s*15.21,2.05,3.38),11.42,2.16,.87,5.1,m['gap'],.18,n))
        panel('Slide rail',(s*13.18,2.05,3.38),11.33,2.02,.79,1.31,m['black'],.15,n)
        panel('Inner ramp',(s*13.89,2.05,3.11),9.87,.91,.38,.34,m['alloy'],.1,n)
        microphone(handle,(s*16.75,2.7,81.1),n,.83)
    recess(handle,panel('Lanyard cavity',(15.72,-7.49,12.81),2.79,12.28,1.24,5.61,m['gap'],.34,R))
    panel('Strap shadow',(13.26,-7.49,12.81),2.71,12.1,1.19,.85,m['gap'],.2,R)
    panel('Lanyard bridge',(14.61,-7.49,12.81),3.34,1.45,.61,1.27,m['rim'],.34,R)
    recess(handle,panel('Card rebate',(-16.41,1.04,23.3),11.07,19.44,1.96,2.56,m['gap'],.26,L))
    panel('Card seam',(-15.74,1.04,23.3),10.94,19.38,1.86,1.05,m['gap'],.21,L)
    lid=panel('MicroSD lid',(-16.18,1.04,23.3),10.62,19.06,1.69,1.21,m['soft'],.28,L)
    recess(lid,panel('Nail nick',(-16.98,1.04,13.9),4.78,2.9,1.37,1.56,m['gap'],.58,L))
    lettering('microSD',(-16.856,1.04,24.06),8.59,1.54,m['rim'],L,90)
    lettering('POCKET',(-16.824,1.35,73.12),10.82,1.77,m['grey'],L,-90)
    return handle


def rear_grip():
    group('Overmould')
    panel('TPE border',(0,13.35,46.26),23.41,85.48,3.78,1.12,m['seal'],.44,B)
    panel('Rear inlay',(0,13.75,46.26),22.94,84.96,3.61,.88,m['soft'],.35,B)
    # In the rear view the grooves rise to the right. Shorten the ribs
    # over the rounded ends, following the outside of the TPE insert.
    for i in range(-13,14):
        z=46.1+i*3.99
        l,r=max(-10.02,(z-86.85)/1.06),min(10.02,(z-5.87)/1.06)
        if r-l<.4: continue
        if l<-8.6 and z-l*1.06>85.1: l+=.79
        if r>8.6 and z-r*1.06<7.2: r-=.79
        span_panel('Moulded rib',(l,14.09,z-1.06*l),(r,14.09,z-1.06*r),2.36,.59,1.18,m['soft'],.284,B)
    # Local smooth island for the buff logo, just proud of the rib crest.
    panel('Logo land',(0,14.29,14.23),11.24,6.43,2.91,.34,m['soft'],.165,B)
    logo((0,14.55,14.23),9.33,m['grey'],B)
    seat=disc('Rear mesh seat',(0,14.39,81.01),1.3,.86,m['soft'],B,.16,64)
    microphone(seat,(0,14.82,81.01),B,.94)
    end()


def display(vertical, single):
    # Eccentric pivot, 90 degrees clockwise. The screen slides down 7 mm
    # in portrait so that it conceals both keys without clipping their faces.
    group('OLED carrier',(-3.5,0,70.35))
    disc('Rotary bearing',(0,-12.76,0),10.83,1.8,m['black'],edge=.31)
    ring('Bearing lip',(0,-13.08,0),10.96,10.25,.49,m['rim'],edge=.16)
    group('Display assembly',(3.5,0,-3.5 if vertical else 3.5))
    w,h=(53.24,32.5) if single else (52.98,32.18)
    if vertical:
        w,h=h,w
    panel('Backplate',(0,-14.99,0),w,h,3.84,3.21,m['grip'],.77,steps=24,bevel=8)
    panel('Polished edge',(0,-16.41,0),w-1.42,h-1.42,3.21,.48,m['grip'],.219,steps=22)
    panel('Bond line',(0,-16.628,0),w-2.57,h-2.57,2.77,.21,m['seal'],.089,steps=24)
    # The bezel ends exactly on the outline of the active pixels. No glass
    # polygon behind the image at nearly the same depth (z-fighting).
    dx,dy=(24.98,44.24) if vertical else (44.24,24.98)
    # The chin rotates with the panel. In landscape the right border is wider.
    offset=(0,0,.76) if vertical else (-.76,0,0)
    frame_rows=[(w-2.93,h-2.93,2.85,16.69),(w-2.93,h-2.93,2.85,16.98),
                (w-3.02,h-3.02,2.82,17.09),(w-3.13,h-3.13,2.74,17.16),
                (w-3.27,h-3.27,2.64,17.18),(dx+.29,dy+.29,1.15,17.18),
                (dx,dy,1.005,17.18),(dx,dy,1.005,16.67)]
    verts=[(x+(offset[0] if i>=5 else 0),-d,y+(offset[2] if i>=5 else 0))
           for i,(a,b,r,d) in enumerate(frame_rows) for x,y in outline(a,b,r,18)]
    mesh('Smoked cover perimeter',verts,strips(len(frame_rows),76),m['glass'])
    still='lake' if single else 'alpine'
    oled=paint('Pocket dual aspect OLED','ffffff',.187,.12,
               display=still+'-portrait' if vertical else still,glow=.285,coat=.116)
    face('2 inch panel',(offset[0],-17.18,offset[2]),dx,dy,1.005,oled)
    end()
    end()


def thumb_pad():
    # Follow the circular joystick boss with tangent returns into the upper
    # and left edges. The groove and the rubber insert share the same path.
    path=[]
    for cx,cz,r,angle in [(8.49,30.34,4.04,0),(1.85,32.15,2.23,90),
                           (-8.51,29.76,8.13,0),(-10.27,19.37,2.26,90),
                           (-8.47,7.82,4.06,180),(8.47,7.82,4.06,270)]:
        for i in range(25):
            t=radians(angle+(-1 if angle==0 and cx<0 else 1)*90*i/24)
            sign=-1 if angle==0 and cx<0 else 1
            path.append((cx+r*cos(t),cz+r*sin(t),sign*cos(t),sign*sin(t)))
    for name,levels,mat in [
            ('Pad edge',[(.14,9.31),(.19,10.23),(.15,10.38),(.05,10.46)],m['seal']),
            ('Rubber insert',[(-.21,10.24),(0,10.39),(-.024,10.51),(-.086,10.608),
                              (-.177,10.679),(-.3,10.72)],m['soft'])]:
        rows=[[(x+d*nx,-depth,z+d*nz) for x,z,nx,nz in path] for d,depth in levels]
        pad=sections(name,rows,mat)
        recess(pad,disc('Record key well',(7.02,-10.71,28.79),4.63,1.97,m['gap'],edge=.26,count=140))
    lettering('OSMO',(0,-10.746,10.17),13.76,3.46,m['stamp'],relief=.081)


def controls(handle):
    group('Function keys and speaker')
    panel('Display pivot support',(0,-9.24,67.3),32.49,52.95,4.4,4.91,m['grip'],1.1,steps=21)
    panel('Key panel joint',(0,-11.49,67.26),30.64,51.36,3.86,.69,m['seal'],.17)
    pad=panel('Switch deck',(0,-11.04,67.26),30.11,50.89,3.56,2.12,m['grip'],.46,steps=19)
    for x in (-7.32,7.32):
        c=(x,0,49.97)
        group('C key' if x>0 else 'Zoom key',c)
        recess(pad,disc('Counterbore',(0,-12.14,0),5.49,1.89,m['gap'],edge=.31,count=96))
        lathe('Concave finger rest',zero,[(5.57,11.62),(5.55,12.10),(5.49,12.10),
              (5.28,12.05),(5.08,11.98),(4.91,11.93),(4.73,11.89),(4.44,11.88),
              (4.18,11.87),(4.18,11.27)],m['grip'],count=128)
        disc('Key shadow',(0,-11.77,0),4.29,.38,m['gap'],edge=.12,count=96)
        disc('Function cap',(0,-11.94,0),4,1.24,m['key'],edge=.38,count=128)
        if x>0:
            lettering('C',(0,-12.578,0),2.69,2.97,m['stamp'],bold=True,relief=.06)
        else:
            ring('Zoom',(-.27,-12.57,.23),1.98,1.61,.095,m['stamp'],count=88)
            for ang in (0,90):
                panel('Plus',(-.27,-12.57,.23),1.96,.42,.17,.12,m['stamp'],.036,F,ang)
            panel('Loupe',(1.21,-12.57,-1.22),1.37,.42,.18,.11,m['stamp'],.031,F,-45)
        end()
    recess(handle,panel('Speaker cut',(0,-8.83,38.36),9.45,2.49,.71,3.52,m['gap'],.41))
    rebate('Speaker inner bevel',(0,0,38.36),[(9.75,2.93,.91,8.04),(9.71,2.88,.89,9.19),
           (9.38,2.57,.71,9.52),(9.06,2.26,.61,9.52),(8.64,1.84,.44,9.31),
           (8.59,1.79,.42,8.28)],m['rim'])
    panel('Speaker port',(0,-8.44,38.36),9.36,2.23,.61,.81,m['gap'])
    # Stamped diamond grille. Trim wires against the inner edge of the lip.
    for direction in (-1,1):
        for j in range(-11,12):
            x=j*.462
            lo,hi=max(-.945,x-4.34),min(.945,x+4.34)
            panel('Speaker mesh',(x-(lo+hi)*.5,-9.03-.024*direction,38.36+(lo+hi)*.5*direction),
                  .081,(hi-lo)*sqrt(2)+.11,.04,.095,m['mesh'],.034,F,45*direction,steps=3,bevel=2)
    disc('Lamp bezel',(-8.63,-8.99,38.36),.93,1.19,m['rim'],edge=.18)
    optic('Status LED',(-8.63,-9.55,38.36),.674,.24,paint('Indicator','54ff77',.29,glow=1.29),count=48,steps=9)
    end()
    group('Thumb rest')
    thumb_pad()
    end()
    group('5D joystick',(-8.51,0,29.76))
    lathe('Thumb boss',zero,[(7.58,9.17),(7.86,10.21),(7.79,10.68),(7.39,11.02),
          (7.1,11.21),(6.74,11.27),(6.24,11.24),(6.11,11.1),(6.11,9.21)],m['grip'])
    disc('Joystick kerf',(0,-10.88,0),6.45,.44,m['gap'],edge=.19)
    lathe('Joystick bellows',zero,[(6.08,11),(5.94,11.49),(5.01,11.92),(4.39,12),(3.95,12.53),
                                    (3.21,12.86),(2.15,13.51),(2,14.7),(1.33,14.7),(1.33,11)],m['rubber'])
    ring('Throttle band',(0,-14.05,0),4.81,2,1.65,m['rim'],edge=.24)
    disc('Knob',(0,-15.16,0),5.03,2.17,m['cap'],edge=.51,count=128)
    ring('Grip border',(0,-16.21,0),4.72,3.87,.44,m['rubber'],edge=.18)
    # Square pyramids share diagonal grooves. Roll off the contact face of
    # each pad to avoid a pattern of point highlights at wrist distance.
    for i in range(-5,6):
        for j in range(-5,6):
            x,z=.556*(i-j),.556*(i+j)
            if x*x+z*z<13.1:
                lathe('Diamond knurl',(x,-16.23,z),[(.563,0),(.537,.06),(.253,.274),
                      (.192,.306),(.136,.317)],m['cap'],count=4,loop=False)
    end()
    group('Shutter',(7.02,0,28.79))
    disc('Recess',(0,-10.32,0),4.72,1.26,m['gap'],edge=.15,count=112)
    ring('Shutter chamfer',(0,-10.823,0),4.37,4.07,.31,m['black'],edge=.11,count=96)
    disc('Keycap',(0,-11.17,0),3.7,1.11,m['cap'],edge=.39,count=112)
    ring('Capture ring',(0,-11.75,0),2.36,1.93,.146,m['signal'],count=128)
    end()


def handset(vertical, single=False):
    pocket_finishes(single)
    group('Handset',(0,-1.76,0))
    handle=handle_shell()
    rear_grip()
    controls(handle)
    # Boolean bores share edges with long, perfectly flat side faces. Break
    # normals at their mouths after the last cut, preserving the rolled corners.
    machined_edges(handle)
    display(vertical,single)
    end()


def machined_edges(shell):
    split=shell.modifiers.new('Isolate cut walls', 'EDGE_SPLIT')
    split.split_angle=radians(36)
    split.use_edge_angle=True
    split.use_edge_sharp=False


def objective(tele, radius, face_depth, single=False):
    """A curved annular element, internal stops and a recessed entrance pupil.
    Radial samples are concentric about the optical axis, not billboard images.
    """
    r=radius
    group('60 mm equivalent' if tele else '20 mm equivalent',(0,-face_depth,0))
    lathe('Light trap',zero,[(r+.21,-4.6),(r+.21,-.21),(r+.08,-.12),
          (r-.04,-.14),(r-.23,-.33),(r-.26,-2.33),(r-.27,-4.6)],m['iris'],count=144)
    ring('Turned shoulder',(0,.38,0),r-.12,r-.42,.17,m['rim'],edge=.058,count=152)
    outer=r-.38
    pupil=r*(.49 if tele else .402 if single else .314)
    # Keep a separate annular surface so the iris moves against it when orbiting.
    sag=.79 if tele else .63
    profile=[(outer,-2.96),(outer,-1.23)]
    for i in range(25):
        u=outer+(pupil-outer)*i/24
        profile.append((u,-1.14+sag*(1-(u/outer)**2)))
    profile.extend([(pupil-.08,profile[-1][1]-.085),(pupil-.08,-3.19)])
    prefix='tele' if tele else 'single' if single else 'wide'
    coating=paint('60 mm coating' if tele else 'Pocket AR optics','ffffff',
                  .145 if tele else .165,.32,display=prefix+'-ar',
                  glow=.175,coat=.145)
    count=152
    verts=[(u*cos(tau*j/count),-v,u*sin(tau*j/count)) for u,v in profile for j in range(count)]
    uv=[(.5+x/(2*outer),.5+z/(2*outer)) for x,y,z in verts]
    mesh('Aspheric crown',verts,strips(len(profile),count),coating,uv=uv)
    if single:
        ring('Silver lens ring',(0,.627,0),4.028,3.35,.37,paint('Optical silver','aaaaac',.42,.29),edge=.07,count=176)
        ring('Inner silver rim',(0,.529,0),3.37,3.19,.26,m['edge'],edge=.061,count=160)
    ring('Retaining bevel',(0,.73,0),pupil+.21,pupil-.092,.117,m['tint'],edge=.031,count=128)
    for j in range(3):
        u=pupil-.13*j
        ring('Blackened internal stop',(0,.89+.26*j,0),u+.13,u-.16,.215,
             m['rim'] if j==0 else m['iris'],edge=.03,count=122)
    ring('Inner reflection',(0,1.48,0),pupil-.19,pupil-.31,.116,m['tint'],count=112)
    disc('Aperture floor',(0,3.02,0),pupil+.1,.57,m['iris'],count=104)
    tint=paint('Telephoto pupil' if tele else 'Wide pupil','ffffff',.132 if tele else .108,
               .24,display=prefix+'-pupil',glow=.36,coat=.18)
    optic('Inner optical element',(0,2.69,0),pupil-.17,.95 if tele else 1.06,tint,count=128,steps=19)
    end()


def gimbal_base(z, radius, height):
    # Position of the yaw axis follows the shoulder's final section.
    group('Yaw axis',(0,-.71,z))
    disc('Pan bearing',(0,0,.33),10.73,1.08,m['black'],T,.19,144)
    ring('Slip line',(0,0,.72),10.92,10.1,.21,m['alloy'],T,.06)
    r=radius
    lathe('Pan housing',zero,[(r-.51,.83),(r-.21,.92),(r-.05,1.09),(r,1.29),
          (r,height-2.46),(r-.01,height-2.19),(r-.06,height-2.06),
          (r-1.51,height-.24),(r-1.71,height-.076),(r-1.93,height),
          (8.34,height),(8.34,.92)],m['pod'],T,164)
    disc('Motor top',(0,0,height-.31),9.15,.61,m['pod'],T,.14,136)
    end()


def roll_end(y, z, radius, pins):
    group('Accessory plate',(0,y,z))
    r=radius
    ring('Rear cap groove',zero,r,r-.56,.28,m['seal'],B,.061,128)
    disc('Rear cap',(0,.066,0),r-.38,.43,m['cap'],B,.165,144)
    panel('Socket chamfer',(0,.26,2.71),pins*1.28+1.27,2.33,1.16,.32,m['rim'],.14,B)
    panel('Accessory socket',(0,.39,2.71),pins*1.28+.88,1.93,.96,.24,m['gap'],.107,B)
    for i in range(pins):
        x=(i-(pins-1)*.5)*1.28
        ring('Insulator',(x,.52,2.71),.559,.398,.174,m['black'],B,.036,48)
        disc('Gold pin',(x,.551,2.71),.421,.134,m['gold'],B,.048,52)
    end()
