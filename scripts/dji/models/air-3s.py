"""DJI Air 3S travel camera. The front arms stay upright when stowed.
All dimensions are visual exterior landmarks in millimetres.
"""

air_body=[
    (-101.74,13.16,76.43,80.2,84.46,.58,.83),
    (-100.74,18.64,73.21,80.46,87.51,.49,.88),
    (-98.16,25.24,71.19,80.58,89.61,.62,.69),
    (-94.56,31.41,68.83,80.73,91.38,.77,.84),
    (-89.61,35.86,66.51,81.07,92.58,.83,.87),
    (-85.64,37.36,62.46,80.19,93.38,.94,.83),
    (-80.15,37.44,50.26,78.66,94.34,.84,.84),
    (-74.73,36.65,40.47,76.18,94.97,.68,.66),
    (-67.01,35.14,29.37,68.52,95.41,.62,.66),
    (-58.21,34.95,24.12,67.66,95.51,.63,.67),
    (-44.29,33.31,23.41,65.56,94.88,.58,.6),
    (-23.27,30.58,24.11,65.22,93.37,.51,.51),
    (-1.77,27.76,24.42,65.84,93.15,.49,.48),
    (18.82,26.09,25.66,66.17,93.41,.48,.44),
    (45.32,26.06,26.42,66.95,94.23,.44,.44),
    (63.43,27.19,27.03,67.63,94.84,.51,.52),
    (78.84,32.42,29.06,71.17,95.24,.64,.72),
    (85.56,33.38,31.01,72.21,95.13,.89,.85),
    (91.89,31.78,33.42,71.78,94.52,.88,.92),
    (97.82,28.52,36.74,71.12,93.48,.76,.82),
    (101.35,25.14,38.82,69.67,92.26,.71,.64),
    (104.25,21.81,45.38,68.23,90.31,.66,.57),
    (105.36,17.62,49.24,67.81,87.74,.53,.46)]


def window_band(name,at,w,h,corner,taper,depth,mat):
    """Continuous chamfered trapezoid for the rangefinder and the two windows."""
    rows=[]
    for offset,relief in ((.53,0),(.19,.093),(0,.26),(0,depth-.26),
                          (.15,depth-.11),(.43,depth-.038),(.72,depth)):
        rows.append([(at[0]+x*(1-taper*z/h),at[1]-relief,at[2]+z)
                     for x,z in outline(w-2*offset,h-2*offset,corner-offset,14)])
    return sections(name,rows,m[mat])

def air_camera():
    group('Twin camera',(0,-86.495,35.16))
    pod=[(-19.25,15.53,-18.59,-2,18.1,.54,.48),
         (-18.81,16.92,-20.21,-2,19.74,.5,.52),
         (-17.13,17.94,-21.54,-2,20.68,.46,.53),
         (-14.82,18.44,-22.42,-2,21.44,.46,.54),
         (-11.76,18.59,-22.76,-2,21.91,.49,.55),
         (-6.12,18.66,-22.74,-2,21.95,.57,.61),
         (.48,18.68,-22.47,-2,21.47,.64,.74),
         (6.11,18.61,-21.68,-2,20.28,.69,.78),
         (12.33,17.68,-19.4,-2,18.71,.76,.86),
         (16.05,15.8,-17.13,-2,15.21,.82,.92),
         (19.79,12.42,-13.37,-2,10.83,.84,.94),
         (22.08,8.19,-9.14,-2,5.82,.89,.97)]
    skin('Camera shell',pod,m['gimbal'],6,168)
    seam('Service break',[air_point(profile(pod,-9.57),-9.57,i*tau/160) for i in range(160)],.15,'black',True)
    surround=window_band('Front casting',(0,-17.2,-.61),34.27,40.27,6.57,.054,3.4,'filter')
    for i,(x,z,w,h,t,r,finish) in enumerate([(3.02,8.97,21.37,16.36,.24,5.57,'sight'),
                                             (.64,-8.28,25.69,16.92,-.173,6.98,'main')]):
        group('Medium tele' if i==0 else 'Wide', (x,0,z))
        recess(surround,window_band('Optical opening',(0,-16.1,0),w-.24,h-.24,3.41,t,6.93,'gap'))
        window_band('Rebate',(0,-18.43,0),w,h,3.55,t,1.13,'black')
        window_band('Coated window',(0,-19.13,0),w-1.32,h-1.47,3.16,t,.67,'glass')
        # A stepped rim is sunk into the casting. A rectangular slab would
        # otherwise cover both objectives when viewed at a grazing angle.
        apertures=[]
        for dz,u in [(0,0),(.12,.15),(.12,.68),(.08,.99),(-.06,1.23),
                     (-.52,1.72),(-.96,2.01),(-1.27,2.14)]:
            apertures.append([(a*(1-t*b/h),-20.48-dz,b) for a,b in outline(w-2*u,h-2*u,3.55-u,13)])
        sections('Chamfered filter surround',apertures,m['black'],False)
        ring('Screw bezel',(0,-19.78,0),r*.999,r*.847,.36,m['rim'],F,.094,112)
        ring('Retaining step',(0,-19.78,0),r*.852,r*.715,.39,m['black'],F,.09,112)
        optic('Objective',(0,-19.78,0),r*.862,.677,m[finish],F,138,24)
        end()
    for poly in surround.data.polygons:
        if poly.normal.y<-.99999:
            poly.use_smooth=False
    logo((-9.84,-20.605,12.38),4.52,m['white'])
    lettering('E70',(-12.29,-20.605,4.34),3.62,1.06,m['white'],bold=True)
    lettering('E24',(-12.29,-20.605,2.57),3.62,1.06,m['white'],bold=True)
    for s in (-1,1):
        axis=(s,0,0)
        disc('Pitch axle',(18.22*s,1.26,-.64),10.24,4.86,m['black'],axis,.94,100)
        disc('Circular side cap',(22.39*s,1.26,-.64),9.42,6.18,m['gimbal2'],axis,1.48,96)
        panel('Pitch fork',(s*22.36,12.59,-.39),30.27,15.42,7.57,6.21,m['gimbal2'],1.72,axis)
        for z in (-8.41,9.67):
            fastener((s*17.92,-10.76,z),axis,.88,'black')
    panel('Suspension shoe',(0,-5,-22.52),17.49,16.32,2.56,3.54,m['black'],1.14,D)
    for i in range(-2,3):
        panel('Louvres',(i*3.17,-13.15,-22.61),2.11,2.02,.32,.56,m['gap'],.18)
    for i in range(-3,4):
        panel('Cooler',(i*2.37,-6.15,21.74),1.23,10.11,.54,1.61,m['gimbal2'],.37,T)
    disc('Roll motor',(0,26.34,0),15.92,19.81,m['rotor'],B,1.56,116)
    panel('Cross yoke',(0,24.34,0),46.17,17.74,5.56,8.12,m['gimbal'],2.09,B)
    panel('Yaw bracket',(0,23.01,17.42),27.63,24.94,5.41,12.36,m['black'],2.16,T)
    disc('Yaw motor',(0,13.68,26.21),14.37,11.43,m['rotor'],T,1.23,116)
    disc('Isolation mount',(0,13.68,34.96),16.28,10.12,m['black'],T,1.16,112)
    end()

def air_window(shell,at,axis,r):
    # The face is nearly tangent to the shoulder. Sink a genuine pocket
    # so the upward roll of the canopy cannot occlude the optical surface.
    n=Vector(axis).normalized()
    c=Vector(at)
    recess(shell,disc('Canopy aperture',c+n*2,r*1.137,9.41,m['gap'],n,.88,103))
    disc('Bushing',c-n*3.31,r*1.311,6.62,m['shell'],n,1.75,103)
    sensor(c+n*.157,n,r,1.19,'shell')


def air_fuselage():
    group('Fairing')
    body=skin('Canopy',air_body,m['shell'],5,168)
    body.data.materials.append(m['lower'])
    for f in body.data.polygons:
        if f.normal.z<-.01:
            f.material_index=1
    # Undercut the entire chin. The yaw stack is visible inside this well.
    recess(body,panel('Chin pocket',(0,-86.3,40.41),57.64,58.42,12.51,65.04,m['gap'],3.32))
    group('Rear interface',(0,100.86,48.24))
    recess(body,panel('Interface bay',zero,27.84,12.98,3.67,15.96,m['gap'],1.12,B))
    io=panel('Media block',(0,-2.89,0),27.36,12.61,3.35,15.32,m['rotor'],1.07,B)
    usb_c(io,(0,4.77,2.51),B)
    card_slot(io,(0,4.77,-2.27),B)
    for f in io.data.polygons:
        if f.normal.y>.99999:
            f.use_smooth=False
    end()
    panel('Gimbal liner',(0,-55.92,46.42),52.78,44.27,13.84,7.7,m['black'],2.76)
    panel('Overhang',(0,-78.28,69.91),37.13,31.19,9.41,3.35,m['black'],1.41,D)
    group('Forward visor',(0,-100.26,79.38),Matrix.Rotation(radians(-8.75),3,'X'))
    window_band('Visor seal',(0,4.51,0),34.98,9.43,2.44,.283,6.12,'rim')
    window_band('Trapezoidal glass',(0,1.77,0),34.03,8.86,2.3,.276,3.65,'visor')
    window_band('Coating',(0,-1.27,1.14),31.63,5.21,1.75,.208,.67,'glass')
    for i in range(5):
        disc('Window',(i*1.68,-1.89,-2.89),.45,.067,m['iris'],F,.024,28)
    end()
    for s in (-1,1):
        ax=Vector((s*.59,-.735,.326)).normalized()
        air_window(body,(s*28.73,-96.53,83.42),ax,5.98)
        arc=[(-101.45,.1),(-101.34,10.26),(-100.82,15.92),(-98.7,21.15),(-96.32,26.49),(-90.42,32.64),(-82.12,34.35)]
        path=[]
        for a,b in zip(arc,arc[1:]):
            for k in range(8):
                y,x=[v+(u-v)*k/8 for v,u in zip(a,b)]
                path.append((s*x,y,deck(air_body,x,y)))
        seam('Brow',path,.124,'lower')
        seam('Canopy line',[(s*w,y,z) for y in knots(air_body,5) if -84<y<101
                            for w,z0,z,z1,top,low in [profile(air_body,y)]],.127,'shadow')
        for j in range(3):
            p,n=survey(air_body,s*(21.73+j*1.45),-31.71+j*7.43,True)
            group('Lower exhaust',p,frame(n,90))
            panel('Slot',(0,0,-.05),4.91,10.14,2.42,.79,m['rotor'],.33,T)
            panel('Opening',(0,0,.27),3.69,9.16,1.81,.43,m['gap'],.17,T)
            end()
        for x,y in ((26.83,-50.39),(18.29,1.94),(25.92,83.32)):
            point,n=survey(air_body,s*x,y,True)
            fastener(point,n,1.32)
        air_window(body,(s*24.68,98.74,85.76),(s*.56,.771,.351),5.89)
    end()


def air_power():
    group('Removable battery')
    for s in (-1,1):
        path=[]
        for j in range(95):
            u=j/94
            y=-9.13+109.04*u
            x=s*(16.19-1.82*u)*min(1,.69+u*14)
            path.append((x,y,deck(air_body,x,y)))
        seam('Battery spine',path,.151,'shadow')
        curve=[(-52.73,27.04),(-41.14,23.72),(-26.13,22.82),(-7.16,24.44),
               (9.23,25.41),(23.11,25.83),(33.84,25.33),(42.04,24.47),(56.41,23.28),(77.6,26.86)]
        seam('Scallop',[(s*x,y,deck(air_body,x,y)) for y in knots(curve,9)
                         for x in profile(curve,y)],.151,'shadow')
        p,n=survey(air_body,s*25.42,40.63)
        group('Side button',p,frame(n,90))
        panel('Latch base',zero,22.84,8.21,3.52,2.21,m['lower'],.97,T)
        panel('Eject',(0,0,1.15),21.41,6.86,2.93,1.06,m['wing'],.51,T)
        for j in range(-3,4):
            panel('Texture',(j*1.88,0,1.63),.87,4.81,.42,.36,m['shell'],.15,T,steps=5)
        end()
    seam('Top seam',[(x,-9.13,deck(air_body,x,-9.13)) for x in range(-11,12)],.151,'shadow')
    p,n=survey(air_body,0,30.72)
    group('Airframe marking',p+n*.065,frame(n,180))
    logo(zero,12.46,m['print'],T)
    end()
    seam('Back cover',[air_point(profile(air_body,78.25),78.25,i*tau/150) for i in range(150)],.137,'shadow',True)
    group('Capacity display',(0,104.02,70.26))
    panel('Battery cap',zero,40.79,29.76,7.83,3.35,m['wing'],1.51,B)
    panel('Button recess',(10.78,1.49,0),11.61,7.27,3.51,1.12,m['lower'],.49,B)
    panel('Capacity button',(10.78,2.22,0),10.64,6.64,3.2,1.71,m['wing'],.68,B)
    for j in range(4):
        x=.63-j*4.16
        disc('Black surround',(x,1.67,0),1.17,.42,m['black'],B,.161,36)
        disc('Gauge',(x,1.84,0),.796,.47,m['indicator'],B,.189,36)
    end()
    end()

def air_undertray():
    group('Air underside')
    panel('Foundation',(0,14.61,26.86),44.83,124.15,13.27,9.46,m['lower'],3.62,D)
    panel('Undertray',(0,24.13,23.13),34.53,102.78,11.23,5.78,m['wing'],2.1,D)
    for s in (-1,1):
        group('Keel',(s*15.16,49.48,21.55))
        panel('Heat exchanger',zero,8.74,50.61,3.84,3.78,m['rotor'],1.78,D)
        for j in range(-6,7):
            panel('Cooling vent',(0,3.24*j,-1.88),6.73,1.82,.79,.45,m['gap'],.16,D,steps=4)
        panel('Rear rest',(s*2.36,28.81,1.16),5.91,24.47,2.91,15.56,m['lower'],2.47,D)
        panel('Skid',(s*2.36,28.89,-6.59),5.18,21.46,2.42,1.8,m['rubber'],.79,D)
        end()
    panel('Vision recess',(0,-5.68,21.15),19.37,56.48,8.75,5.79,m['lower'],2.21,D)
    for y in (-24.56,12.83):
        sensor((0,y,18.16),D,5.94,3.41,'lower')
    ring('Fill light bezel',(0,-11.13,18.41),5.18,4.05,1.17,m['alloy'],D,.29,84)
    disc('Fill light',(0,-11.13,18.14),4.21,1.05,m['indicator'],D,.45,76)
    disc('Emitter',(0,-11.13,17.67),1.83,.31,m['gold'],D,.13,48)
    panel('Distance window',(0,.21,18.23),15.83,8.86,4.18,1.08,m['glass'],.48,D)
    for i in (-1,0,1):
        disc('Illuminator',(i*4.39,.21,17.74),1.72,.29,m['iris'] if i else m['lens'],D,.12,54)
    panel('Serial plate',(0,47.44,20.37),19.38,26.56,2.48,.84,m['shell'],.34,D)
    lettering('AIR 3S',(0,42.36,19.91),11.17,2.18,m['rotor'],D)
    logo((0,50.69,19.91),6.37,m['rotor'],D)
    for i in (-1,1):
        for y in (-25.18,18.23,67.72):
            fastener((i*11.62,y,20.37),D,1.3)
    end()


def air_leg(at,s,packed):
    group('Forefoot',at)
    rows=[]
    data=[(-51.21,5.09,6.92,23.74,-5.03),(-50.69,5.78,7.41,23.57,-4.98),
          (-46.24,6.36,7.79,21.84,-4.33),(-32.48,7.26,9.67,15.03,-3.31),
          (-22.53,8.68,11.21,10.74,-2.18),(-16.21,14.52,15.9,8.36,-1.57),
          (-12.48,21.49,20.81,5.05,-.82),(-9.71,23.47,22.87,1.38,0),
          (-7.36,23.56,23.98,.26,0)]
    for z,w,h,off,y in data:
        x0=s*(-2.23*off/23.74 if packed else -off)
        y0=y-(off*.53 if packed else 0)
        rows.append([(x+x0,y0+v,z*(68.95/51.26 if packed else 1)) for x,v in outline(w,h,min(w,h)*.42,12)])
    sections('Fairing leg',rows,m['wing'])
    foot=(-s*2.21,-17.66,-68.94) if packed else (-s*23.7,-5.01,-51.13)
    panel('Sole',foot,5.29,6.91,2.51,1.72,m['rubber'],.76,D)
    for i in (-1,1):
        fastener((s*6.78,i*9.37,-7.78),(s*.58,i*.82,0),1.37)
    panel('Position light',(s*9.93,-5.45,-8.81),5.66,6.37,2.63,2.34,m['rim'],.81,(s*.87,-.49,0))
    panel('Side window',(s*10.49,-5.81,-8.81),4.53,5.08,2.2,1.71,m['amber'],.74,(s*.87,-.49,0))
    end()


def air_marking():
    group('Applied arm graphics',(0,-6.48,.21),Matrix.Rotation(radians(.24),3,'Z'))
    lettering('AIR',(-7.71,0,0),14.57,5.61,m['white'],bold=True,relief=.392)
    lettering('3',(4.19,-.019,0),4.49,5.61,m['accent'],bold=True,relief=.392)
    lettering('S',(9.33,-.016,0),4.37,5.61,m['print'],relief=.392)
    end()

def air_arms(stowed,drop):
    for s in (-1,1):
        for front in (True,False):
            group('Forward boom' if front else 'Aft boom')
            root=Vector((s*32.36,-54.12,59.78 if stowed else 67.91) if front else (s*25.61,58.24,33.89 if stowed else 66.97))
            if stowed:
                pos=Vector((s*38.041,80.16,70.065) if front else (s*38.041,-68.64,19.104))
            else:
                pos=Vector((s*150.465,-90.02,51.99) if front else (s*132.54,146.367,79.025))
            inv=stowed and not front
            stop=pos+Vector((0,0,7.28 if inv else -7.28))
            disc('Joint',root,10.41,15.66,m['lower'],T,1.37,104)
            disc('Clamp',root,10.49,14.65,m['wing'],T,1.6,108)
            for q in (-1,1):
                ring('Pivot gap',root+Vector((0,0,q*6.37)),10.58,10.12,.35,m['shadow'],T,.084,70)
            fastener(root-Vector((0,0,7.88)),D,1.82)
            stations=[(0,19.19,15.11,.66,0,0),(.049,16.83,14.26,.69,0,.02),
                      (.131,14.78,12.87,.62,.13*s,.07),(.347,13.48,12.38,.61,.11*s,.26),
                      (.59,13.17,11.71,.6,.04*s,.21),(.793,12.1,10.64,.68,0,.16),
                      (.864,12.08,10.29,.73,0,.11),(.919,14.04,10.12,.82,0,.05),
                      (.965,16.77,11.16,.81,0,0),(1,18.94,11.83,.87,0,0)]
            tapered_arm(root,stop,stations)
            along=(stop-root).normalized()
            x=Vector(T).cross(along).normalized()
            up=along.cross(x)
            for t in (.163,.878):
                w,h,p,off,z=profile(stations,t)
                middle=root+(stop-root)*t+x*off+up*z
                seam('Panel joint',[middle+x*w*.501*signpow(cos(k*tau/72),p)+
                                    up*h*.501*signpow(sin(k*tau/72),p) for k in range(72)],.105,'shadow',True)
            if front:
                if s>0:
                    group('Designator',root+(stop-root)*.474,Matrix((along,x,up)).transposed())
                    air_marking()
                    end()
                air_leg(pos,s,stowed)
            if not front:
                group('Rear support',pos,Matrix.Rotation(pi if inv else 0,3,'X'))
                # The rectangular stop and amber side window face forward
                # when the rear arm is turned under the folded aircraft.
                panel('Rear stop',(s*1.41,3.11,-13.84),10.91,7.47,3.62,6.91,m['wing'],1.71,D)
                panel('Foot strip',(s*1.46,3.17,-17.27),9.39,5.87,2.81,1.32,m['rubber'],.61,D)
                panel('Side lens seat',(s*3.58,10.61,-8.11),6.09,11.61,2.82,2.34,m['lower'],.78,(s*.288,.958,0))
                panel('Reflector',(s*3.72,11.54,-8.11),4.51,9.39,2.18,1.25,m['amber'],.61,(s*.288,.958,0))
                end()
            if stowed:
                angle=0 if s>0 else 180
                packed=(-90-19.21*s,-90-13.65*s)
                lift=(2.31,-1.46) if front else (1.86,-1.53)
            else:
                angle=(57.03 if front else -51.7) if s>0 else (122.97 if front else 231.7)
                packed=None
                lift=(8.52,-10.53) if front else (-32.73,29.63)
            rotor(pos,11.8,s,front,angle,110.5,24.29,stowed,inv,.038,packed,0,lift,1)
            end()


def model(variant):
    airframe_finish('a5a5a6','88898d','999a9e','363639')
    m['filter']=paint('Air dual lens frame','414245',.312,.394,.134)
    m['visor']=paint('Forward rangefinder','1b181b',.219,.277,coat=.34)
    m['shadow']=paint('Casing joint','626365',.62,.05)
    m['print']=paint('Air silver','e1e2e3',.38,.48)
    m['accent']=paint('Air orange','f59346',.47,.095)
    m['amber']=paint('Side light','ae8354',.25,.393,coat=.23)
    stowed=variant=='folded'
    drop=10.38 if stowed else 0
    group('Aircraft',(0,0,-drop) if stowed else (0,8.56,2.005),
          None if stowed else Matrix.Rotation(radians(6.25),3,'X'))
    air_fuselage()
    air_power()
    air_undertray()
    end()
    group('Stabilised camera',(0,0,-drop if stowed else -4.13))
    air_camera()
    end()
    air_arms(stowed,drop)
