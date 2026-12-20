"""ROMO P with the transparent water-tank base. Dimensions in mm.
The chambers and tubing are optical stand-ins for structures visible through
the product, not a plumbing or electrical diagram. Home position faces -Y.
"""


def finishes():
    m['porcelain']=paint('Ceramic white','eaebed',.303,.052,.052,coat=.26)
    m['abs']=paint('Dove ABS','cccfd3',.39,.086,.092)
    m['cast']=paint('Cool cast polymer','a9afb5',.412,.145,.091)
    m['silver']=paint('ROMO satin plate','c5c9cb',.267,.69,.076,coat=.085)
    m['rim']=m['alloy']
    m['seal']=paint('Grey seal','6b7279',.49,.15)
    m['hose']=paint('Flexible ducting','858e98',.388,.24,.081)
    m['cap']=clear_finish('Clear polycarbonate','ccdeec',.186,.097,.54)
    m['lip']=clear_finish('Polished wall return','8798a4',.42,.112)
    m['bin']=clear_finish('Smoked bin','5b6876',.45,.157)
    m['ir']=clear_finish('Dark infrared cover','0d1016',.62,.097)
    m['window']=paint('Sensor glass','ffffff',.13,.28,display='optic',coat=.31)
    m['mop']=paint('Grey microfibre','8a8c91',.86,0,1.74)
    m['wool']=paint('Chenille tips','bfc2c7',.78,0,1.31)
    m['cloth']=paint('Dust bag fabric','e2e4e8',.77,.01,.94)
    m['orange']=paint('Amber silicone','f58b49',.41,.13,.097)


def romo_plate(at,width,axis=T):
    # Attached individually to both the clear cover and the tower manifold.
    group('Aluminium badge',at,frame(axis))
    panel('Badge',zero,width,.411*width,7.41,4.3,m['silver'],1.62,T)
    lettering('ROMO',(0,0,2.21),width*.414,width*.105,m['edge'],T,bold=True,relief=.27)
    for s in (-1,1):
        for k in (-1,1):
            fastener((s*(width*.5-9.65),k*(width*.205-9.65),2.03),T,2.67,'steel')
    end()


def romo_lid():
    group('Lift-off cap')
    disc('Upper chassis',(0,0,73.45),166,7,m['abs'],T,2.2,224)
    ring('Cover groove',(0,0,79.5),165.9,160.8,7.11,m['seal'],T,.73,208)
    ring('Inner flange',(0,0,82.52),161.7,153.3,9,m['porcelain'],T,2.14,208)
    # The white bumper returns into the cover at the two shoulder splits.
    for s in (-1,1):
        rows=[]
        for i in range(92):
            a=pi*.535*i/91
            rows.append([(s*(148.2+u)*sin(a),-(148.2+u)*cos(a),84.4+v)
                          for u,v in outline(22.9,13.64,4.74,7)])
        sections('Bumper shoulder',rows,m['porcelain'],reverse=s>0)
        panel('Lid latch',(s*145,20,84),27,16.7,4.3,8,m['cast'],1.77,T)
    # One clear convex sheet closing the central lift-out section.
    lathe('Clear window',zero,[(161.17,82.67),(161.45,86.74),(161.25,89.77),
          (160.49,91.53),(157.54,93.19),(144,94.37),(122,95.56),(95,96.58),
          (48,97.61),(18,97.92),(.24,98)],m['cap'],T,224,False)
    ring('Clear edge',(0,0,90.66),161.75,159.14,2.62,m['lip'],T,.61,216)
    ring('Window glint',(0,0,92.73),158.6,157.53,1.1,m['silver'],T,.4,196)
    end()
    group('Under the top cover')
    panel('Motor bed',(0,-22,79),188,129,26,7,m['cast'],2,T)
    panel('Vacuum housing',(0,-3,81),171,111,29,12,m['seal'],3,T)
    for side in (-1,1):
        panel('Heat sink',(side*63,1,86),38,84,9,7,m['silver'],1.82,T)
        for j in range(-6,7):
            panel('Sink rib',(side*63,j*5.37+1,90.17),30,2.67,.94,2.32,m['cast'],
                  .61,T,side*23,steps=3,bevel=2)
        panel('Duct socket',(side*114,-66,81.44),25.13,28.14,7.11,17.81,m['abs'],4.28,T)
        fastener((side*114,-70,90.4),T,2.13,'steel')
        seam('Return elbow',[(side*86,15,82),(side*97,26,82),(side*104,48,82),
              (side*110,56,80)],7.53,'cast',count=20)
        for k in range(5):
            panel('Identification bar',(side*117,28+k*3.1,77.3),14-k%3,1.22,.54,.82,m['silver'],.34,T,steps=4)
        bank=[(side*114,-62,80),(side*108,-49,82),(side*101,-25,82),
              (side*97,-9,82),(side*88,2,82),(side*79,6,82)]
        seam('Intake elbow',bank,10.41,'hose',count=26)
        for k in range(7):
            a=Vector(bank[1]).lerp(Vector(bank[2]),k/6)
            ring('Duct band',a,11.08,9.34,1.13,m['silver'],Vector(bank[2])-Vector(bank[1]),.28,28)
    # Pleated central filter, with crossing retaining bars and smoked window.
    panel('Cyclone seal',(0,58,80.24),81,169,12,8.68,m['seal'],3.1,T)
    panel('Filter seat',(0,57,84),73,162,9,6,m['cast'],2,T)
    panel('Filter bed',(0,59,87.06),59,143,6,1.31,m['hose'],.44,T)
    for i in range(34):
        panel('HEPA fold',(0,i*3.8-.4,88),52.4,1.81,.74,2.63,m['abs'],.56,T,steps=4,bevel=2)
    for j in range(4):
        panel('Filter truss',(0,13.8+28.7*j,90.22),57.8,2.83,.76,2.2,m['abs'],
              .51,T,31*(-1)**j,steps=5,bevel=3)
    bezel('Filter latch',(0,57,89.18),73,161,8.3,4.88,6.31,'silver',T)
    panel('Bin cover',(0,57,92.24),72,159,8,1.41,m['bin'],.53,T)
    for x,y,r in ((-91,69,25),(94,95,18)):
        disc('Clear coupling',(x,y,81.5),r*1.42,10,m['porcelain'],T,2,96)
        for k,finish in enumerate(('silver','seal','cast','black','silver')):
            ring('Drive cap',(x,y,86+k*.71),r-k*2.55,r-k*2.55-2.37,3.34,m[finish],T,.43,72)
        disc('Hub',(x,y,88),r*.32,4.6,m['edge'],T,1)
        fastener((x,y,90.23),T,2.68)
    for j in range(11):
        a=j*tau/11
        fastener((140*cos(a),140*sin(a),77.32),T,2.41,'steel')
    romo_plate((16,-52,91.64),151)
    panel('Key deck',(0,-102,84.12),127,34,8.53,13.92,m['porcelain'],3.26,T)
    panel('Key recess',(26,-103,91.41),57,15.4,7.27,1.59,m['seal'],.69,T)
    for s in (-1,1):
        x=26+s*13.83
        panel('Key',(x,-103,92.34),26.31,13,6.31,2.04,m['abs'],.93,T)
        if s>0:
            ring('Power icon',(x,-103,93.42),3.01,2.38,.23,m['seal'],T,.07,36)
            panel('On',(x,-101.12,93.51),.88,3.77,.4,.21,m['seal'],.057,T,steps=5)
        else:
            seam('Dock glyph',[(x+dx,-103+dy,93.42) for dx,dy in
                 [(-2.1,-2.4),(-2.1,.8),(0,2.62),(2.1,.8),(2.1,-2.4)]],.36,'seal',True)
    panel('Service slit',(-36,-103,91.38),24,4,1.9,1.32,m['alloy'],.5,T)
    end()


def romo_vision():
    group('Front sensor array')
    # The fascia follows the bumper cylinder instead of floating on a tangent.
    def tile(name,w,h,r,surface,thickness,key):
        rows=[]
        for delta,dz in [(0,-thickness),(0,-.27),(.17,0),(.54,.18)]:
            rows.append([((surface+dz)*sin(x/surface),-(surface+dz)*cos(x/surface),58+z)
                  for x,z in outline(w-delta*2,h-delta*2,r-delta,16)])
        # Fill the curved centre with strips, avoiding a planar ngon across the glass.
        n=len(rows[0])
        mesh(name,sum(rows,[]),strips(len(rows),n),m[key])
        if key not in ('glass','ir'): return
        for s in (-1,1):
            pts=[]
            for j in range(42):
                x=(w*.5-.56)*j/41
                ht=h*.5-.56
                if x>w*.5-r:
                    ht=h*.5-r+sqrt(max(0,(r-.56)**2-(x-w*.5+r)**2))
                pts.extend([(s*(surface+.18)*sin(x/surface),-(surface+.18)*cos(x/surface),58+z) for z in (-ht,ht)])
            mesh(name+' surface',pts,[(k,k+2,k+3,k+1) for k in range(0,len(pts)-2,2)],m[key],flip=s<0)
    tile('Bumper inlay',132,46,10,171.33,4.3,'glass')
    for side in (-1,1):
        n=(side*.203,-.979,0)
        c=Vector(n)*172+Vector((0,0,58))
        disc('Fisheye collar',c,12.41,2.27,m['black'],n,.84,83)
        ring('Vision retainer',c+Vector(n)*1.01,10.76,9.44,1.41,m['edge'],n,.29,86)
        optic('Stereo camera',c+Vector(n)*1.65,9.72,1.22,m['window'],n,84,15)
    panel('Range slit',(0,-173.26,54),28,5.34,1.91,1.04,m['alloy'],.43)
    panel('Auxiliary light',(0,-173.84,54),20.22,2.38,1.08,.58,m['white'],.26)
    tile('Infrared window',130,44,9,175.32,2.9,'ir')
    end()


def romo_drive():
    group('Cleaning deck')
    for s in (-1,1):
        # Recessed tread blocks and the separate wheel spindle.
        panel('Wheel bay',(s*128,14,24),47,98,12,13,m['seal'],4.81,D)
        group('Drive wheel',(s*128,13,39.5))
        disc('Tyre',zero,37.67,30.73,m['rubber'],R,3.92,89)
        for j in range(34):
            group('Tread',zero,Matrix.Rotation(tau*j/34,3,'X'))
            panel('Lug',(0,0,37.96),28,4.84,1.14,2.82,m['black'],.64,T,(-1)**j*4,steps=3,bevel=2)
            end()
        joint('wheel-'+('left' if s<0 else 'right'))
        end()
        group('Mop carrier',(s*66.81,94.87,0))
        disc('Floating platen',(0,0,13.1),60.09,9.82,m['cast'],D,3.19,106)
        disc('Textile pad',(0,0,5.62),60.41,10.74,m['mop'],D,4.29,141)
        # Concentric tuft rows with corrugated perimeters. The pads share a
        # tangent plane with the castor but keep a clear gap at their centres.
        for j in range(10):
            r=12+j*5.03
            path=[(r-2.27,5.01),(r+1.87,4.8),(r+2.18,7.78),(r+1.17,8.36),(r-.93,8.36),(r-2.29,7.73)]
            ripples=[[.58*sin(k*tau*(25+2*j)/176+j) for k in range(176)] for _ in path]
            lathe('Tuft loop',(0,0,8.36),path,m['wool' if j%2 else 'mop'],D,176,True,ripples)
        disc('Mop clip',(0,0,5.41),9.6,6.47,m['abs'],D,1.49,68)
        joint('mop-'+('left' if s<0 else 'right'))
        end()
        group('Side broom',(s*108,-79,8))
        disc('Sweeper hub',zero,11.1,8.43,m['cast'],D,1.11,64)
        fastener((0,0,-4.18),D,2.87,'alloy')
        for j in range(3):
            group('Flexible whisk',zero,Matrix.Rotation(radians(s*(j*120-30)),3,'Z'))
            panel('Broom arm',(15,0,0),23,6.9,3.36,5.83,m['abs'],1.72,T)
            for k in range(-5,6):
                seam('Bristle',[(20,k*.37,0),(27,k*.4,-.72),(34,k*.53,-3.8),
                     (39,k*.69,-6.4)],.39,'cast',count=6)
            end()
        joint('brush-'+('left' if s<0 else 'right'))
        end()
    # The opposed helical strips ride on separate drums with a central parting.
    panel('Brush aperture',(0,-17.5,25.01),204,56,8,12,m['seal'],3,D)
    bezel('Roller cassette',(0,-17.5,17.83),203,53,7.73,4.26,11.92,'abs',D)
    for s in (-1,1):
        group('Split roller',(s*46,-17.51,20.2))
        disc('Brush core',zero,15.81,88.54,m['alloy'],R,1.26,73)
        for j in range(5):
            rows=[]
            for i in range(51):
                t=i/50
                a=j*tau/5+s*3.2*t
                rows.append([(85*t-42.5,r*cos(a+b),r*sin(a+b)) for r,b in
                            [(14,-.106),(18.74,-.008),(19.34,.086),(15,.127)]])
            sections('Spiral fin',rows,m['orange' if s<0 else 'rubber'])
        joint('drum-'+('left' if s<0 else 'right'))
        end()
    ring('Castor surround',(0,-119,17.32),27.56,19.57,13.31,m['cast'],D,2.23,84)
    disc('Ball wheel',(0,-119,16.13),16.13,16.45,m['rubber'],R,6.73,80)
    end()


def romo_machine():
    group('ROMO P')
    disc('Lower deck',(0,0,40.2),164.71,33,m['abs'],T,7,240)
    ring('Lower sill',(0,0,28),170.32,154.2,15.12,m['porcelain'],T,3.4,230)
    ring('Bumper shadow',(0,0,33.47),172.28,161,1.4,m['cast'],T,.4,242)
    bumper=lathe('Circular bumper',zero,[(164,27),(171,28),(174,30),(175.5,35),
          (175.5,79),(175,84.27),(173.4,88.1),(170.7,90.56),(167.21,91.7),
          (162.1,91.7),(161.6,89.8),(162,80),(160,68),(160,32)],m['porcelain'],T,304)
    recess(bumper,panel('Stereo aperture',(0,-160,58),127,44.2,9.44,48,m['gap'],1.41))
    for s in (-1,1):
        group('Edge rangefinder',zero,Matrix.Rotation(s*radians(74),3,'Z'))
        panel('Side bezel',(0,-174.77,51.3),24,14,4.82,1.22,m['cast'],.52)
        panel('Wall sensor',(0,-175.29,51.3),19.11,9.4,3.55,1.35,m['seal'],.52)
        end()
        panel('Charging contact',(s*37,171.38,48),23.74,8.67,2.26,1.74,m['steel'],.54,B)
        for j in range(18):
            a=s*radians(109+2.3*j)
            group('Air discharge',zero,Matrix.Rotation(a,3,'Z'))
            panel('Flute',(0,-175.41,58),2.23,34.2,1.08,.46,m['seal'],.17,F,steps=4,bevel=2)
            end()
    romo_lid()
    romo_vision()
    romo_drive()
    joint('robot')
    end()


def station_canopy():
    # Sweep from the rear over the arch to the raked transparent door.
    # Front lower edge rises over the docking bay; sides run down to the tray.
    levels=[(222.1,421,409,79,10),(220.6,423,409,79,10),(212,425,414,84,10),
            (169,425,420,86,10),(98,425,421,85,10),(19,422,418,85,10),
            (-41,416,412,87,10),(-56,409,405,86,10)]
    rows=[]
    for y,w,h,r,bottom in levels:
        rows.append([(-x,y,z+bottom+h*.5) for x,z in outline(w,h,r,23)])
    sections('Clear station sides',rows,m['cap'],False,True)
    # Rounded barrel hood, with a high opening and restrained optical highlights.
    profile_points=[(-199,13),(-203,105),(-202,200),(-198,295),(-190,348),
        (-179,376),(-162,396),(-139,409),(-108,415),(-62,416),(0,416),(62,416),
        (108,415),(139,409),(162,396),(179,376),(190,348),(198,295),
        (202,200),(203,105),(199,13)]
    border=[]
    for i in range(len(profile_points)-1):
        a,b=profile_points[i],profile_points[i+1]
        for j in range(6):
            t=j/6
            v=[Vector(profile_points[max(0,min(len(profile_points)-1,i+k))]) for k in (-1,0,1,2)]
            p,q,r,s=v
            border.append(q+.5*t*((r-p)+t*((2*p-5*q+4*r-s)+t*(3*(q-r)-p+s))))
    border.append(Vector(profile_points[-1]))
    def rake(z): return -113+(.158*(z-128))
    rows=[]
    for j in range(17):
        t=j/16
        rows.append([(x*(1.009-.009*t),-51*(1-t)+(rake(z)-8*(1-(x/204)**2))*t,
                      z+3*(1-t)) for x,z in border])
    def sheet(name,rows,key,flip=False):
        n=len(rows[0])
        faces=[(q,q+1,q+n+1,q+n) for i in range(len(rows)-1) for j in range(n-1) for q in [i*n+j]]
        mesh(name,sum(rows,[]),faces,m[key],flip=flip)
    sheet('Polished arch',rows,'cap',True)
    seam('Hood rail',rows[-1],2.83,'lip',count=14)
    seam('Trim joint',rows[0],1.95,'silver',count=12)
    # Vertical ruled front sheet bounded by the arch and the scalloped opening.
    rows=[]
    for j in range(33):
        row=[]
        for x,z in border[6:-6]:
            lo=45+88*max(0,1-(abs(x)/202)**5)**.53
            h=lo+(z-lo)*j/32
            row.append((x,rake(h)-8*(1-(x/204)**2),h))
        rows.append(row)
    sheet('Transparent facade',rows,'cap')
    seam('Bay edge',rows[0],2.14,'lip',count=14)
    seam('Silicone arch',rows[-1],1.52,'lip')
    panel('Tank cover',(0,104,431),359,237,55,18,m['cap'],8.86,T,steps=18)
    bezel('Tank seam',(0,104,431.32),347,218,48,2,4.27,'lip',T)
    for x in (-79,79):
        panel('Water lid',(x,110,424),150,168,22,13,m['abs'],5,T)
        panel('Recessed handle',(x,97,429.4),83,21.4,9.81,7.14,m['cast'],2.9,T)
        panel('Grip',(x,98,431.61),78.28,8.2,3.82,6.48,m['silver'],2.24,T)


def station_core():
    # Separate translucent tanks behind the bag and vacuum chambers.
    for s in (-1,1):
        panel('Removable reservoir',(s*93,128,284),177,172,37,272,m['lip'],15.18,T)
        panel('Tank liner',(s*93,131,282),165,166,34,264,m['abs'],17.18,T)
        for i in range(4):
            panel('Tank band',(s*93,128,187+i*50),180,174,36,2.82,m['cap'],1.24,T)
        panel('Tower spine',(s*187,75,189),25,234,11.69,286,m['abs'],10,T)
        for j in range(6):
            panel('Side shelf',(s*191,74,76+47*j),19,242,6.2,5.4,m['porcelain'],1.34,T)
        panel('Guide foot',(s*193,-16,56),26,217,12.5,95,m['porcelain'],7,T)
        panel('Entry runner',(s*191,-87,19),28,84,10.74,17,m['abs'],4.8,T)
    panel('Back lower rail',(0,198,91),389,46,22,157,m['abs'],11,T)
    panel('Service hatch',(0,222,212),283,287,28,6.51,m['abs'],2.71,B)
    bezel('Hatch line',(0,225,212),271,274,24,2.21,1.86,'cast',B)
    for j in range(14):
        panel('Exhaust vent',(0,225.47,154+j*5.44),149,2.56,1.17,1.63,m['seal'],.71,B,steps=4)
    panel('Dock shelf',(0,22,128),370,199,38,23,m['porcelain'],9,T)
    panel('Collection case',(0,11,202),346,167,34,139,m['abs'],13,T)
    panel('Impeller casing',(55,-16,296),171,106,16.32,90.18,m['porcelain'],12.1,T)
    for i in range(2):
        panel('Switch channel',(37+43*i,-69,281),29,49,4.1,5.8,m['cast'],1.87)
        for j in range(7):
            panel('Relay grille',(37+43*i,-72,264+j*5.73),23,1.72,.82,1.94,m['seal'],.37,steps=4)
    panel('Badge mount',(35,-25,369),131,65,11,61,m['abs'],6.92,T)
    romo_plate((35,-59.49,369),119,F)
    group('Visible fan',(-94,-24,318))
    disc('Exhaust housing',zero,62.43,61,m['silver'],F,9.62,112)
    ring('Fan duct',(0,-30,0),59,45,22,m['cap'],F,5.73,110)
    disc('Blower intake',(0,-32,0),43.11,5,m['alloy'],F,1.67,110)
    for i in range(12):
        group('Intake vanes',zero,Matrix.Rotation(tau*i/12,3,'Y'))
        panel('Baffle',(0,-35,25),5.7,37,2.26,4,m['cast'],1.35,F,17,steps=5)
        end()
    disc('Turbine boss',(0,-35,0),14.67,13,m['silver'],F,3.5,88)
    end()
    for j in range(21):
        t=j/20
        y=-59+16*(1-t)**2
        z=254+67*t
        ring('Corrugated intake',(-90,y,z),23.1,19.1,3.6,m['steel' if j%4 else 'hose'],
             (0,-.8*(1-t),1),.91,42)
    seam('Duct liner',[(-90,-59+16*(1-j/21)**2,254+67*j/21) for j in range(22)],20.9,'hose',count=32)
    disc('Supply socket',(112,-17,341.7),9,5.8,m['silver'],T,1.3,56)
    ring('Elbow collar',(112,-17,345.2),6.94,4.24,3.61,m['seal'],T,.62,56)
    seam('Supply line',[(112,-17,341),(112,-17,347),(113,-17,350),(116,-18,352),
        (121,-19,352.7),(137,-22,351),(144,-22,349),(149,-21,344),(153,-18,329),
        (154,-10,270),(163,3,259),(166,35,230)],4.37,'orange',count=24)
    for x in (-168,169):
        seam('Tank line',[(x,57,346),(x,44,366),(x,15,362),(x,-9,342),(x,-17,268)],8.38,'abs',count=26)


def bag():
    group('Bag drawer',(0,-107,204),Matrix.Rotation(radians(-9),3,'X'))
    panel('Bag recess',(0,37,0),333,131,16,13,m['seal'],5.24)
    for j in range(2):
        panel('Detergent cartridge',(-132+j*54,25,0),49,106,9.12,32,m['abs' if j else 'porcelain'],6.25)
        for i in range(9):
            panel('Dosing mark',(-132+j*54,8.5,-36+8*i),15,1.43,.64,.88,m['cast'],.27,steps=3,bevel=2)
    # Fabric cross sections vary in depth at each pleat.
    rows=[]
    for j in range(85):
        t=j/84
        depth=12+(sin(pi*t)**.45)*(14.84+1.6*sin(t*40)+1.3*sin(t*74))
        rows.append([(40+224*(t-.5),20+y,z) for y,z in outline(depth,92+13*sin(pi*t),.43*depth,12)])
    sections('Filter bag',rows,m['cloth'])
    for x in (-12,54,120):
        panel('Fabric seam',(x,7,0),2.31,95,1.07,4.51,m['abs'],1.04,steps=6)
    bezel('Door frame',zero,346,143,19,8.21,15.4,'lip')
    bezel('Door gasket',(0,-1.23,0),329,126,14,3.81,11.1,'silver')
    panel('Collection window',(0,-7.11,0),330,127,14,3.9,m['cap'],1.82)
    panel('Door latch',(0,-9,-68),89,12.5,4.45,12,m['silver'],2.68)
    end()


def station():
    group('Water tank base')
    panel('Moulded floor',(0,0,5),425,453,73,10,m['porcelain'],4.44,T,steps=28)
    panel('Wash tray',(0,19,9.86),401,397,63,3.94,m['abs'],1.89,T)
    panel('Entry ramp',(0,-145,9.28),398,149,49,4.9,m['porcelain'],2,T)
    for s in (-1,1):
        for j in range(13):
            y=-207+j*7.67
            panel('Ramp rib',(s*129,y,11.74),57,1.95,.91,.96,m['abs'],.42,T,steps=3,bevel=2)
        disc('Wash plate',(s*66.81,73,11.81),64.17,1.39,m['cast'],T,.51,80)
        for i in range(6):
            ring('Mop rinse groove',(s*66.81,73,12.65),20+7*i,18+7*i,1.26,m['abs'],T,.59,72)
    station_core()
    station_canopy()
    bag()
    joint('station')
    end()


def model(variant):
    finishes()
    if variant!='robot':
        station()
    if variant!='station':
        group('Dock location',(0,-21.87,13.32) if variant=='default' else zero)
        romo_machine()
        end()
