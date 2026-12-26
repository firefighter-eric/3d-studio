"""DJI Goggles 3, antennas extended, 64 mm IPD. Width at the aerial tips
is 205 mm. The strap and rear pack extend beyond the published front unit.
"""


def mask_finishes():
    m['visor']=paint('Faceted visor','919195',.422,.125,.119,coat=.079)
    m['top']=paint('Forehead rest','929399',.481,.062,.185)
    m['lower']=paint('Lower graphite','2f3034',.434,.143,.13)
    m['skirt']=paint('Facial interface','29292e',.537,.036,.236)
    m['rim']=paint('Turned eyecup','47484b',.314,.524,.15)
    m['mesh']=paint('Grille trim','55565c',.442,.211)
    m['strap']=paint('Woven band','242529',.711,.017,.74)
    m['weave']=paint('Warp thread','38393c',.791,.029,.61)
    m['aerial']=paint('Aerial composite','45454a',.483,.061,.17)
    m['eye']=paint('Eyepiece glass','ffffff',.115,.42,display='pocket-optic',coat=.46)
    m['cmos']=paint('Pass through glass','ffffff',.17,.259,display='optic',coat=.34)


# Each x-station holds the sill, two-tone split, crown, front and rear.
visor_table = [(0,9,42,81,-54,18),(5,9.11,41.83,80.4,-53,18.1),
    (16,10.21,35.61,74.12,-49.14,19.4),(28,10.42,37.74,71.63,-47.21,20.32),
    (43,11.46,40.87,70.85,-44.84,22.71),(55,13.76,42.71,69.31,-40.17,25.09),
    (64,15.36,43.96,68.44,-35.2,26.87),(70,18.33,44.17,65.89,-30.99,27.62),
    (75,22.48,42.72,61.73,-24.61,26.34),(78,27.53,40.27,56.03,-16.18,23.1),
    (79.12,32.15,40.29,50.3,-6.12,17.2),(79.53,38,40.1,43.67,3.5,10)]


def visor(x):
    return profile(visor_table,abs(x))


def goggles_shell():
    upper,lower,split=[],[],[]
    xs=knots(visor_table,7)
    for x in [-i for i in reversed(xs[1:])]+xs:
        lo,z,hi,y,b=visor(x)
        h=hi-z
        r=min(11,h*.59,(b-y)*.39)
        k=min(1,(b-y)/29,h/12)
        # Positive section normal along X. Rolled surfaces meet on a
        # continuous seam that rises around the outside of each camera.
        top=[(y,z),(y+.41,z+.22),(y+.66,z+.47),(b-1.4*k,z+.19),(b,z+.32),
             (b,hi-.46*h),(b-.82*k,hi-.29*h),(b-3.3*k,hi-.14*h),
             (b-6.33*k,hi-.06*h),(b-10.7*k,hi-.023*h),((y+b)*.5,hi),(y+r,hi-.027*h)]
        top += [(y+r*(1-sin(t)), hi-.027*h-r*(1-cos(t))) for t in [i*pi/28 for i in range(1,15)]]
        top += [(y-.41,z+h*.31),(y-.32,z+.89),(y-.24,z+.31)]
        upper.append([(x,v,w) for v,w in top])
        h=z-lo
        k=min(1,h/16,(b-y)/28)
        bottom=[(y,z-.12),(y+.23*k,z-h*.31),(y+.96*k,z-h*.57),(y+2.67*k,z-h*.76),
                (y+5.67*k,z-h*.86),(y+9.65*k,lo+.71*k),((y+b)*.5,lo),(b-7.8*k,lo+1.42*k),
                (b-2.11*k,lo+3.66*k),(b,lo+h*.32),(b,z-.11),(b-.78,z+.1),(y+.48,z+.04)]
        lower.append([(x,v,w) for v,w in bottom])
        split.append((x,y-.17,z))
    sections('Eyewear upper fairing',upper,m['visor'])
    sections('Lower camera fairing',lower,m['lower'])
    seam('Housing joint',split,.31,'black')
    panel('Nose cap',(0,-53.67,36.6),13.38,42.42,2.37,4.1,m['lower'],1.37,F)
    panel('Bridge inset',(0,-55.38,36.7),11.41,41.57,1.87,1.37,m['aerial'],.49,F)
    # The centre bridge widens into the lower grille.
    rows=[]
    for z,w,y in [(10.78,17,-47.1),(13.7,19.8,-50.7),(21,17.14,-52.72),(36,13.7,-53.23),(44.21,12.51,-53.28)]:
        rows.append([(x,y+v,z) for x,v in outline(w,5.12,2.13,8)])
    sections('Lower nose insert',rows,m['lower'])
    logo((0,-21,81.27),11.22,m['mesh'],T)
    for s in (-1,1):
        x=32*s
        lo,z,hi,y,b=visor(x)
        n=Vector((.13*s,-1,.019)).normalized()
        group('Real View camera',(x,y-.34,39.18),frame(n))
        disc('Camera surround',zero,7.36,5.68,m['lower'],T,1.35,93)
        ring('Chamfer',(0,0,2.34),6.67,5.37,2.32,m['rim'],T,.47,92)
        ring('Blackout',(0,0,3.06),5.48,4.77,1.34,m['black'],T,.36,91)
        optic('Camera front',(0,0,3.27),4.84,1.47,m['cmos'],T,105,21)
        end()
        x=62*s
        n=(s*.46,-1,.13)
        disc('Corner lens seat',(x,-37.67,51.63),2.81,3.73,m['mesh'],n,.79)
        ring('Pin surround',(x,-39.02,51.92),2.3,1.71,1.82,m['rim'],n,.41,54)
        disc('Corner pin',(x,-39.73,52.03),1.6,.72,m['black'],n,.24,42)
        group('Cheek vent',(s*57,-35.21,29.88),Matrix.Rotation(s*.463,3,'Z')@Matrix.Rotation(-s*.172,3,'Y'))
        panel('Outer recess',(0,-1.42,0),36.27,22.14,6.35,9.03,m['lower'],2.7,F)
        bezel('Vent frame',(0,-5,0),35.42,21.91,6.71,2.33,3.12,'aerial')
        panel('Duct shadow',(0,-5.69,0),31.68,18.33,5.1,1.53,m['gap'],.69,F)
        for i in range(-8,9):
            panel('Vent fin',(i*1.6,-6.71,0),.46,15.88-.047*i*i,.22,1.31,m['mesh'],.2,F,
                  -s*7,steps=3,bevel=2)
        panel('Air channel cap',(-s*5.06,-7.61,.21),26.62,10.26,3.01,6.92,m['lower'],1.43)
        end()
        group('Top exhaust',(s*38,-18.32,70.92),Matrix.Rotation(s*.232,3,'Z'))
        panel('Recess',zero,28.52,8.7,3.52,1.68,m['mesh'],.66,T)
        panel('Filter bed',(0,0,.61),27.44,7.38,2.87,1.07,m['gap'],.46,T)
        for k in range(-1,2):
            for j in range(-6,7):
                ring('Mesh cell',(j*1.86+.83*(k%2),k*1.63,1.14),1.07,.78,.49,m['mesh'],T,.04,6)
        end()
        panel('Diopter foot',(32*s,-8,10.47),18.1,22,7.9,6.04,m['black'],1.68,D)
        disc('Diopter clutch',(32*s,-8,6.76),6.37,4.84,m['alloy'],D,.94)
        ring('Adjustment index',(32*s,-8,6.23),6.58,5.31,.73,m['rim'],D,.22,72)
        group('Diopter',(32*s,-8,3.18))
        disc('Knurled wheel',zero,6.79,6.36,m['lower'],D,1.26,78)
        for i in range(26):
            group('Thumb ridges',zero,Matrix.Rotation(i*tau/26,3,'Z'))
            panel('Grip ridge',(6.75,0,0),.83,3.63,.41,.92,m['black'],.28,R,steps=3,bevel=2)
            end()
        ring('Lock', (0,0,-3.01),4.97,4.61,.25,m['rim'],D,.047,46)
        joint('diopter-'+('left' if s<0 else 'right'))
        end()


def antenna(s):
    base=Vector((s*66.5,-22.26,66.5))
    tip=Vector((s*96.8,-22.26,106.3))
    direction=(tip-base).normalized()
    disc('Hinge base',base-direction*2.66,7.2,8.93,m['lower'],direction,1.19,84)
    disc('Hinge collar',base+direction*1.32,6.87,2.74,m['rim'],direction,.51,84)
    group('Articulated paddle',base,Matrix.Rotation(s*atan2(30.3,39.8),3,'Y'))
    # Narrow capsule with a moulded part line and nested flat front.
    length=(tip-base).length
    panel('Antenna back',(0,0,.5*(length+7)),11.4,length+4.4,5.7,8.45,m['aerial'],1.81)
    panel('Antenna seam',(0,-3.52,.5*(length+7)),11.21,length+4.09,5.57,1.64,m['lower'],.66)
    panel('Antenna face',(0,-4.15,.5*(length+7)),10.73,length+3.71,5.24,1.03,m['aerial'],.41)
    joint('antenna-'+('left' if s<0 else 'right'))
    end()


def goggles_padding():
    # Continuous rear facial seal. The valley below the bridge clears the nose.
    seal=[(0,28,26),(9,28,24),(18,31,15),(39,34,12),(52,38,10),
          (60,44,12),(66,46,22),(68,43,43),(64,38,55),(52,33,64),
          (27,29,69),(0,28,70),(-27,29,69),(-52,33,64),(-64,38,55),
          (-68,43,43),(-66,46,22),(-60,44,12),(-52,38,10),(-39,34,12),
          (-18,31,15),(-9,28,24)]
    points=closed_curve(seal,7)
    for k,name in enumerate(('Inner eye well','Rolled foam gasket')):
        rows=[]
        for i,p in enumerate(points):
            v=(points[(i+1)%len(points)]-points[i-1]).normalized()
            u=v.cross(Vector(B)).normalized()
            n=v.cross(u)
            rows.append([p+Vector(B)*(-11 if k==0 else .44)+u*a+n*b for a,b in
                        outline(15.22 if k else 16.42,19.1 if k else 15.41,7.35,8)])
        mesh(name,sum(rows,[]),strips(len(rows),len(rows[0]),True),m['skirt' if k else 'lower'])
    for s in (-1,1):
        group('Optical barrel',(s*32,23,40.4))
        disc('Eyepiece body',zero,23.64,13.4,m['gap'],B,3.41,114)
        ring('Thread mount',(0,6.07,0),20.59,15.51,5.41,m['lower'],B,.72,116)
        ring('Adjustment bezel',(0,8.61,0),18.14,14.32,3.11,m['black'],B,.49,124)
        ring('Field stop',(0,8.71,0),14.47,13.37,2.83,m['rim'],B,.38,119)
        optic('Eyepiece',(0,9.17,0),13.71,4.64,m['eye'],B,137,29)
        for j in range(-8,9):
            t=j*.146
            panel('Diopter graduation',(16.03*sin(t),10.24,16.03*cos(t)),.31,1.13 if j%2 else 1.69,
                  .13,.13,m['white'],.04,B,t*180/pi,steps=3,bevel=1)
            if j%4==0:
                lettering(str(j//2),(16.37*sin(t),10.32,16.4*cos(t)),1.38,1.49,m['white'],B,t*180/pi)
        end()
        antenna(s)
    panel('Proximity window',(0,26,57.1),7.81,4.11,1.98,3.33,m['glass'],.87,B)
    panel('Forehead hinge',(0,2.41,80.4),23.01,27.11,4.84,10.81,m['lower'],2.64,T)
    for i,(y,z,w,h,d,key) in enumerate([(-2,92,109,29,25,'top'),(10,92,108,28,9,'lower'),(18,92,103,25,14,'skirt')]):
        curved_band('Brow rest',y,z,w,h,d,11,key)


def curved_band(name,y,z,width,h,d,sweep,key):
    rows=[]
    for i in range(81):
        u=i/40-1
        k=1-.08*u*u-.32*abs(u)**10
        rows.append([(u*.5*width,y+sweep*u*u+a,z-3.73*u*u+b) for a,b in outline(d*k,h*k,min(h,d)*k*.392,10)])
    sections(name,rows,m[key])



def goggles_band():
    # Forehead and battery wrap in opposite directions.
    curved_band('Battery liner',95,57,107,56,13,-10.3,'skirt')
    curved_band('Battery core',111,57,111,63,24,-10.3,'lower')
    curved_band('Battery seal',123,57,110,63,3,-10.3,'mesh')
    curved_band('Battery shell',129,57,109,61,12.3,-10.3,'top')
    for s in (-1,1):
        for k in (-1,1):
            fastener((s*39.16,129.71,54+19*k),(s*.26,1,0),1.92,'black')
        panel('Band clamp',(s*53.2,105.2,54),15,36,3.2,5.37,m['lower'],1.63,(s,0,0))
        bezel('Band buckle',(s*69.16,15.5,58),15,23,3,2.54,5.87,'black',(s,0,0),-19*s)
        # Woven bands bow out at the temples and taper into the rear pack.
        sections_table=[(9,68.7,58),(26,73.42,56.37),(42,76.85,55.31),
                        (64,76.97,54.5),(81,72.62,53.7),(96,63.71,53),(104.2,54.63,52.31)]
        rows=[]
        for y in knots(sections_table,14):
            x,z=profile(sections_table,y)
            rows.append([(s*x-u,y,z+v) for u,v in outline(2.46,19.5,1.13,5)])
        sections('Side strap',rows,m['strap'])
        for j in range(87):
            y=14+j
            x,z=profile(sections_table,y)
            panel('Woven rib',(s*(x+1.23),y,z),.43,18.31,.192,.216,m['weave'],.07,
                  (s,0,0),2.87*s,steps=2,bevel=1)
    disc('Tension clutch',(0,135,57),17.5,3,m['lower'],B,.96,96)
    group('Ratchet',(0,141,57))
    disc('Tensioner',zero,15.84,10.13,m['aerial'],B,2.16,112)
    ring('Dial bezel',(0,4.36,0),13.32,12.7,1.58,m['lower'],B,.32,89)
    for i in range(36):
        group('Ratchet teeth',zero,Matrix.Rotation(tau*i/36,3,'Y'))
        panel('Tooth',(0,0,15.56),1.78,5.64,.76,.99,m['lower'],.31,T,steps=3,bevel=2)
        end()
    joint('tension')
    end()
    arc_print('LOCK',(0,135.06,57),20,0,1.65,2.81,m['mesh'],B)


def model(variant):
    mask_finishes()
    goggles_shell()
    goggles_padding()
    goggles_band()
    disc('Back key',(-67,9,66.91),3.62,1.83,m['lower'],(-.26,0,1),.46)
    disc('Five way socket',(-66,-3.2,67.41),5.43,1.41,m['black'],(-.26,0,1),.56)
    disc('Jog dial',(-66.41,-3.2,68.71),3.36,3.13,m['aerial'],(-.26,0,1),.73)
    for j in range(4):
        disc('Charge indicator',(-79.24,2.12+j*2.91,40.8),.71,.78,m['grey'],L,.21,23)
    panel('USB flap',(-76.71,3.34,29.32),17.3,6.2,2.55,3.41,m['lower'],1.18,L)
    lettering('TYPE-C',(-78.44,3.46,29.32),10.27,1.53,m['grey'],L)
