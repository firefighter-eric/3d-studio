"""Road car components. The nose points along -Y, stations run aft from the bumper."""
def road_finishes(name,colour):
    m.update({
        'coat':paint(name,colour,.235,.29,coat=.57),
        'dark':paint('Undertray','17191c',.48,.07),
        'lining':paint('Wheel arch liner','141517',.76),
        'tire':paint('Sidewall','202122',.63,.01),
        'tread':paint('Tread','16171a',.72),
        'rim':paint('Diamond cut aluminium','e4e6e9',.246,.86,coat=.18),
        'spoke':paint('Cast alloy','989ca3',.32,.73),
        'rotor':paint('Disc face','888789',.4,.69,.1),
        'vent':paint('Vent bore','262529',.7),
        'caliper':paint('Brake caliper','313233',.31,.43,coat=.25),
        'screen':tinted('Windscreen','303f4c',.43,.091,.14),
        'side':tinted('Side window','212c39',.49,.119,.19),
        'lamp':tinted('Outer lens','242939',.15,.083,.18),
        'day':paint('Daytime LED','eef7ff',.17,.31,glow=.87),
        'light':paint('Light strip','ec1522',.213,.32,glow=.27,coat=.36),
        'tail':paint('Ruby diffuser','82101b',.16,.33,coat=.43),
        'trim':paint('Piano black','0c1012',.162,.24,coat=.3),
        'leather':paint('Leather','2f3033',.54,0,.26),
        'inlay':paint('Seat insert','424346',.7,0,.37),
        'floor':paint('Carpet','1d1d20',.83,0,.32),
        'joint':paint('Panel gaps','202225',.49,.09),
    })


def brake_pack(radius,caliper_angle,mark):
    """Local wheel coordinates: X,Y radial plane, Z towards the observer."""
    ring('Friction annulus',(0,0,-65),radius,89,29,m['rotor'],T,1.45,128)
    disc('Hat',(0,0,-46),95,36,m['spoke'],T,4.1,84)
    ring('Bevelled rotor edge',(0,0,-65),radius+.3,radius-2,28.9,m['edge'],T,.9,108)
    for k in range(30):
        for j in range(4):
            v=tau*(k+.13*j+.09*(j%2))/30
            r=mix(101,radius-10,(j+.38*(k%2))/3.38)
            x,y=r*cos(v),r*sin(v)
            # A rolled, dark countersink under each drilled-hole highlight.
            lathe('Countersink',(x,y,-50.54),[(3.91,0),(3.73,.38),(3.03,.51),(.03,.52)],
                  m['vent'],T,10,False)
    group('Carrier',zero,Matrix.Rotation(caliper_angle,3,'Z'))
    pad=radius-19
    panel('Fixed calliper',(pad,0,-62),73,199,32,82,m['caliper'],14,T,steps=10)
    panel('Bridge',(pad-2,0,-23),51,146,16,15,m['caliper'],5,T)
    for j in (-1,1):
        disc('Shoulder bolt',(pad-18,j*70,-19),7.4,11,m['steel'],T,.93,24)
        disc('Bolt socket',(pad-18,j*70,-13.5),4,1,m['black'],T,.1,6)
    if mark:
        lettering(mark,(pad,0,-15.3),111,9.55,m['white'],T,90,relief=.6)
    end()


def rolling_stock(sign,y,track,section,aspect,rim_inches,brake,front,brand):
    """Nominal unloaded diameter with separate bead, shoulders and grooves."""
    bead=rim_inches*12.7
    radius=bead+aspect*.01*section
    half=section/2
    # In wheel space +Y points up and the positive Z axis is outboard.
    group('Road wheel',(sign*track/2,y,radius),frame((sign,0,0)))
    rows=[(bead-7,-half*.85),(bead+10,-half*.938),(bead+19,-half*.966),
          (mix(bead,radius,.52),-half),(radius-24,-half*.977),(radius-9,-half*.927),
          (radius-3,-half*.874),(radius-.85,-half*.823)]
    shoulder=half*.823
    for g in [-.58,-.19,.19,.58]:
        x=g*shoulder
        for dz,dr in [(-5,0),(-4.1,-1),(-3.4,-6.7),(-2.6,-7.4),(2.6,-7.4),(3.4,-6.7),(4.1,-1),(5,0)]:
            rows.append((radius+dr-.66*g*g,x+dz))
    rows.extend([(r,-z) for r,z in reversed(rows[:8])])
    lathe('Tyre casing',zero,rows,m['tire'],T,224)
    for f in (.355,.411,.56):
        r=mix(bead,radius,f)
        ring('Sidewall rib',(0,0,half*(.991 if f<.5 else 1)),r,r-1.27,2.4,m['tread'],T,.45,144)
    marking=str(section)+'/'+str(aspect)+' ZR '+str(rim_inches)
    for j,char in enumerate(marking):
        if char==' ':
            continue
        a=radians(6.1+(len(marking)/2-j)*2.84)
        r=mix(bead,radius,.479)
        lettering(char,(-sin(a)*r,cos(a)*r,half+.6),10,15,m['tread'],T,a*180/pi,relief=1.21)
    # Chevron slots around both shoulders, with unequal pitch across the two rows.
    for side in (-1,1):
        for j in range(64):
            k=tau*(j+.36*side)/64
            band=[]
            for f,dr,da in [(.38,-.04,0),(.49,.01,.008),(.71,-.15,.032),(.823,-.7,.039),
                            (.874,-2.8,.039),(.927,-8.8,.037),(.956,-17.7,.034)]:
                band.append([((radius+dr)*cos(k+t+da),(radius+dr)*sin(k+t+da),side*f*half) for t in (-.003,.003)])
            quad('Shoulder siping',band,m['tread'],flip=side<0)
    lip=half*.923
    group('Wheel face',(0,0,lip))
    lathe('Rim barrel',zero,[(bead-11,-lip*1.95),(bead+4,-lip*1.97),(bead+6,-lip*1.92),
          (bead+4,-5),(bead+9,-2),(bead+9,2),(bead+8,4),(bead+5,5),(bead+1,4),
          (bead-1,2),(bead-3,-7),(bead-10,-14),(bead-15,-15),(bead-17,-20),(bead-17,-26),
          (bead-10,-34),(bead-10,-lip*1.88)],m['rim'],T,160)
    brake_pack(brake,(0 if sign>0 else pi)+(0 if front else pi),brand)
    alloys(bead,sign,front)
    end()
    end()


def driver_cell(front_y,seat_y,base,span=1,colour='leather',steering=-1,steering_rise=0):
    """Seat bolsters, binnacle, centre bridge and interior returns visible through glass."""
    group('Cockpit',(0,seat_y,base),Matrix.Diagonal((span,span,span)))
    front=(front_y-seat_y)/span
    panel('Floor',(0,0,-111),1280,1640,89,84,m['floor'],29,T)
    panel('Centre tunnel',(0,-106,56),251,1100,58,271,m['leather'],42,T)
    panel('Console lid',(0,-51,196),179,449,46,40,m['inlay'],15,T)
    panel('Selectors',(0,-367,199),227,300,33,25,m['trim'],12,T)
    panel('Lever',(0,-340,243),59,34,13,92,m['alloy'],7,T)
    for i in (-1,1):
        for j in range(6):
            panel('Rocker',(i*71,-414+j*30,213),31,22,3,6,m['black'],2,T,steps=2,bevel=2)
    for s in (-1,1):
        x=371*s
        cushion('Seat pad',(x,-40,61),(243,251,80),m[colour],(.58,.42))
        cushion('Back',(x,154,358),(232,78,309),m[colour],(.51,.58),94)
        cushion('Fabric',(x,90,303),(151,43,219),m['inlay'],(.43,.56),68)
        cushion('Headrest',(x,246,679),(141,80,131),m[colour],(.52,.55),27)
        for k in (-1,1):
            cushion('Outer bolster',(x+k*183,58,301),(56,109,261),m[colour],(.72,.79),92)
            cushion('Thigh bolster',(x+k*194,-61,101),(52,216,59),m[colour])
            cord('Stitching',[(x+k*152,2+v*.3,v+251) for v in steps(-163,243,12)],2,m['grey'])
        for j in range(3):
            cord('Cushion joint',[(x+i,20+j*27+3*(i/190)**2,212+j*90) for i in steps(-140,140,15)],2,m[colour])
        cushion('Door liner',(s*695,-80,206),(63,578,257),m['floor'],(.45,.44))
        cushion('Arm support',(s*620,-60,258),(47,278,58),m['leather'])
        cushion('Inner rail',(s*694,-60,455),(59,599,39),m['leather'])
    cushion('Cross-car pad',(0,front,418),(704,226,118),m[colour],(.52,.46))
    x=339*steering
    cushion('Binnacle',(x,front+90,499),(243,146,115),m['floor'])
    panel('Dashboard glass',(0,front+228,423),331,137,13,14,m['glass'],6,B)
    panel('Vents',(0,front+202,334),336,55,14,25,m['black'],7,B)
    for j in (-1,0,1):
        panel('Louvre',(0,front+218,334+11*j),328,3,1,11,m['edge'],.8,B)
    group('Driver controls',(x,front+346,408+steering_rise),frame((0,1,.335)))
    ring('Steering rim',zero,181,149,34,m[colour],T,14.6,104)
    disc('Column',(0,0,-106),54,222,m['dark'],T,9)
    for a in (0,pi,pi*1.5):
        group('Wheel spoke',zero,Matrix.Rotation(a,3,'Z'))
        panel('Spoke',(100,0,-3),115,41,13,28,m['alloy'],6,T)
        panel('Control',(99,0,12),46,35,6,4,m['trim'],1,T)
        end()
    disc('Steering hub',zero,78,54,m[colour],T,19)
    end()
    end()
