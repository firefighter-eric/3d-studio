"""Interchangeable photography lenses. Work along +Y from the filter rim
towards the flange. Angle zero is the index at the top, +90 the G side.
All glass is an exterior optical approximation, without a ray prescription.
"""


def lens_finishes():
    m.update({
        'tube':paint('Barrel enamel','1f1e21',.375,.27,.36),
        'trim':paint('Smooth anodising','17181b',.298,.547,.071,coat=.123),
        'focus':paint('Focus rubber','232326',.533,.017,.34),
        'zoom':paint('Zoom rubber','1d1d1f',.546,.019,.29),
        'pad':paint('Grip pad','1c1d1f',.44,.118,.25),
        'hard':paint('Control ring','1d1e21',.327,.185,.18),
        'click':paint('Switch cap','29282c',.417,.182,.25),
        'face':paint('Name ring','212023',.398,.319,.23),
        'baffle':paint('Light trap','101014',.483,.196,.11),
        'mount':paint('Bayonet','c5c5c7',.243,.825,.064),
        'dot':paint('Index mark','ed4012',.317,.136),
        'ink':paint('White fill','e7e7e8',.482,.018),
        'leaf':paint('Aperture leaf','554951',.386,.516,.23,glow=.292),
        'blade':paint('Blade edge','15131b',.337,.368),
        'amber':paint('Amber reflection','a97848',.119,.634,glow=.39,coat=.82),
        'indigo':paint('Fluoride reflection','4a3873',.105,.663,glow=.49,coat=.8),
        'rear':tinted('Rear coating','27465a',.29,.086,.53),
        'front':paint('Front coating','ffffff',.087,.448,display='coating',glow=.581,coat=.34),
        'optical':tinted('Low dispersion','244344',.175,.122,.377),
        'inner':paint('Rear glass','182428',.104,.343,glow=.31,coat=.76),
    })
    for key,alpha,tone in [('front',.323,None),('rear',.217,'406885'),('optical',.179,'476050')]:
        mat=m[key]
        bsdf=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        bsdf.inputs['Alpha'].default_value=alpha
        mat.diffuse_color=(*mat.diffuse_color[:3],alpha)
        mat.use_backface_culling=True
        if tone:
            bsdf.inputs['Emission Color'].default_value=srgb(tone)
            bsdf.inputs['Emission Strength'].default_value=.515


def around(label,y,r,angle):
    a=radians(angle)
    n=Vector((sin(a),0,cos(a)))
    u=Vector(B)
    group(label,Vector((0,y,0))+r*n,Matrix((u,n.cross(u),n)).transposed())


def shell(name,y0,y1,r,inside,finish='tube',edge=.26,segments=192):
    return ring(name,(0,(y0+y1)/2,0),r,inside,y1-y0,m[finish],B,edge,segments)


def barrel(name,points,inner,finish='tube'):
    # Keep the bore open right through the stepped or conical outer tube.
    section=[(r,y) for y,r in points]+[(inner,points[-1][0]),(inner,points[0][0])]
    return lathe(name,zero,section,m[finish],B,256)


def fluted(y0,y1,r,count,finish='focus',depth=.67):
    # Rounded crowns, steep walls and shallow troughs. Rounded lead-in
    # at each end, with relief dying away at the edge of the moulding.
    rows=[]
    for t,k in [(0,-.18),(.19,0),(.42,.68),(.62,.98),(.73,1),(.84,1)]:
        rows.append((y0+t,k))
    rows.extend([(y1-(t-y0),k) for t,k in reversed(rows)])
    strips=[]
    for y,progress in rows:
        row=[]
        for i in range(count):
            for phase,v in [(0,0),(.12,.05),(.215,.72),(.28,.94),(.36,1),(.66,1),(.73,.93),(.8,.68),(.9,.05)]:
                a=tau*(i+phase)/count
                rho=r-depth*(1-v*progress)
                row.append((rho*cos(a),y,-rho*sin(a)))
        strips.append(row)
    sections('Flutes',strips,m[finish],False)
    shell('Sleeve',y0-.051,y1+.051,r-depth+.026,r-depth-1.55,finish,.183,244)


def legend(text,y,r,angle,w,h,roll=90,finish='ink'):
    around('Engraving',y,r+.031,angle)
    lettering(text,zero,w,h,m[finish],T,roll)
    end()


def barrel_tick(y,r,angle,w=1.69,h=.36,finish='ink'):
    around('Index',y,r+.023,angle)
    panel('Stroke',zero,w,h,h*.32,.065,m[finish],.016,T,steps=5,bevel=2)
    end()


def acoating(at,r,sag,finish,axis=F,curvature=1.):
    # Shallow convex surface with a well-defined normal at the optical axis.
    profile=[]
    for i in range(37,-1,-1):
        t=max(.0001,i/37)
        profile.append((r*t,sag*(1-t*t*(1+.23*curvature*(t*t-1)))))
    basis=frame(axis)
    rings=[[Vector(at)+basis@Vector((rad*cos(a),rad*sin(a),z)) for a in steps(0,tau,232)[:-1]] for rad,z in profile]
    uv=[(.5+.5*rad/r*cos(a),.5+.5*rad/r*sin(a)) for rad,z in profile for a in steps(0,tau,232)[:-1]]
    mesh('Crown',sum(rings,[]),strips(len(rings),232),m[finish],uv=uv)


def iris(y,r,opening,n):
    group('Diaphragm',(0,y,0))
    for i in range(n):
        a=tau*i/n
        # Overlapping cambered petals with a trailing polished seam. Use
        # a shallow pitch to keep neighbours optically separate.
        rows=[]
        for t in steps(0,1,22):
            row=[]
            for u in steps(0,1,11):
                v=a+tau/n*1.079*u-.77*t+.132*t*t
                radius=mix(opening,r,t)-.13*sin(pi*u)*(1-t)
                row.append((radius*cos(v),.073*u,radius*sin(v)))
            rows.append(row)
        quad('Petal',rows,m['leaf'],F)
        cord('Blade seam',[row[0] for row in rows],.057,m['blade'],7)
    shell('Retaining ring',-.55,.44,r+.67,r-.59,'baffle',.145)
    end()


def rear_seat(y,r,bore,ears,pads,protrusion,glass,angles,socket=None):
    group('Lens interface',(0,y,0))
    gasket=shell('Gasket',-1.05,-.19,r+.634,r-1.1,'pad',.17)
    flange=shell('Face',-1.61,0,r,bore-1.26,'mount',.19,232)
    shell('Back shoulder',-.22,protrusion-.43,bore,glass+.69,'mount',.23)
    shell('Rear bezel',protrusion-.47,protrusion,bore-.3,bore-1.31,'trim',.149)
    shell('Light seal',-2.79,protrusion-.69,bore-1.05,glass,'baffle',.14)
    for a0,a1 in angles:
        arc_band('Locking ear',(0,protrusion-.95,0),B,ears,bore-.354,1.48,a0,a1,m['mount'],.16)
    for i,a in enumerate(steps(16,376,5)[:-1]):
        rr=(r+bore)*.5
        screw((rr*cos(radians(a)),-.103,rr*sin(radians(a))),B,.99,True,23*i)
    if socket is not None:
        u,v,outer,seal=socket
        # The bore intersects a planar machined face. Keep the cut from
        # smoothing the neighbouring coplanar triangles into a depression.
        for poly in flange.data.polygons:
            if abs(poly.normal.y)>.9999:
                poly.use_smooth=False
        pin=1.45 if pads==9 else 1.23
        inside=pin-.016 if pads==9 else (1.204 if pads==12 else 1.127)
        ring('Socket bevel',(u,-.062,v),pin+.253,inside,.19,m['mount'],B,.094,84)
        cutter=disc('Lock pin relief',(u,-.47,v),pin,2.04,m['gap'],B,.081,68)
        for obj in [outer,seal,gasket,flange]:
            recess(obj,cutter)
        disc('Socket floor',(u,-1.36,v),1.21,.171,m['gap'],B,.05)
    else:
        disc('Index hole',(r-1.98,-.06,0),1.02,.23,m['black'],B,.066)
    arc_band('Terminal rail',(0,protrusion-.8,0),B,bore-.26,glass,1.36,231,316,m['hard'],.135)
    for a in steps(250 if pads==9 else 244,290 if pads==9 else 311,pads-1):
        rad=25.22 if pads==9 else .56*bore+.44*glass
        x,z=-rad*cos(radians(a)),rad*sin(radians(a))
        panel('Spring pad',(x,protrusion-.09,z),1.32,min(3.54,bore-glass-.71),.32,.171,m['gold'],.061,B,a-90,6)
    for j in range(5):
        shell('Rear light trap',-2.15+j*.76,-1.59+j*.76,glass+.12,glass-.49,'trim',.126,136)
    if pads==9:
        end()
        return
    acoating((0,-3.92,0),glass+.05,1.79,'rear',B)
    shell('Inner air gap',-9.5,-3.87,glass+.04,glass-1.07,'baffle',.177)
    acoating((0,-9.44,0),glass-.7,1.63,'optical',B,-1)
    end()


def front_cell(r,filter_radius,optical_radius,depth,label,filter_mark,shade=0):
    # The threaded filter bore sits forward of the first optical surface.
    shell('Rolled lip',0,5.1,r,filter_radius,'trim',.29,296)
    for i in range(6):
        shell('Thread',.47+i*.72,.945+i*.72,filter_radius+.09,filter_radius-.36,'hard',.112,198)
    if shade:
        for a in range(0,360,90):
            arc_band('Hood mount',(0,2.83,0),F,r+shade,r-.12,2.69,a+7,a+71,m['trim'],.22)
    shell('Engraved face',4.99,7.42,filter_radius+.41,optical_radius+1.28,'face',.23,222)
    shell('Name rim',4.91,5.33,filter_radius-.21,filter_radius-.64,'black',.12)
    shell('Inner rim',4.91,5.33,optical_radius+1.98,optical_radius+1.29,'trim',.12)
    ink_radius=(filter_radius+optical_radius+1.4)*.5
    arc_print(label,(0,4.962,0),ink_radius,90,111/ink_radius,2.25,m['ink'])
    arc_print(filter_mark,(0,4.962,0),ink_radius,201,90/ink_radius,1.91,m['ink'])
    shell('Taper seat',6.37,depth+1,optical_radius+1.67,optical_radius-.08,'baffle',.32)
    for i in range(4):
        shell('Stray light groove',6.29+.53*i,6.67+.53*i,optical_radius+.88,optical_radius-.54,'trim',.116)
    acoating((0,depth,0),optical_radius,depth*.422,'front')
    acoating((0,depth+4,0),optical_radius,depth*.31,'optical',F,-.66)


def optical_train(front,back,r,rear,blades,stop):
    # A multi-stage conical baffle leads to the diaphragm. Wall reflections
    # get progressively cooler as they approach the recessed pupil.
    y=mix(front,back,.534)
    shell('Interior',front,y,r+1.19,r,'baffle',.122)
    lathe('Optical well',zero,[(r+.64,front),(r+.64,y),(r*.78,y-.75),(r*.85,front+10),(r,front)],m['baffle'],B,244)
    for i in range(11):
        v=front+1.05+i*.96
        rad=r*(.988-i*.014)
        shell('Rib',v,v+.619,rad+.57,rad-.26,'trim' if i%4 else 'indigo',.13)
    acoating((0,front+12,0),r*.86,3.71,'rear')
    for i in range(3):
        shell('Reflection rim',front+12+i*1.5,front+12.72+i*1.5,r*.856-i*.24,r*.812-i*.23,['amber','indigo','lens'][i],.272)
    iris(y,r*.88,stop,blades)
    shell('Cell',y+.15,back,r*.89,rear-.64,'baffle',.151)
    for i in range(4):
        for axis in [F,B]:
            j=y+2.28+i*.96 if axis==F else back-.7-i*.79
            shell('Stop',j,j+.54,rear-.51,rear-1.52,['trim','lens','indigo','trim'][i],.136)
    disc('Pupil',(0,mix(y,back,.55),0),rear-.54,.43,m['inner'],F,.16,232)
    acoating((0,mix(y,back,.51),0),rear-1.31,2.26,'optical')
    acoating((0,mix(y,back,.594),0),rear-1.31,1.96,'front',B)


def hold_button(y,r,angle):
    around('Focus hold',y,r,angle)
    disc('Base',(0,0,-.47),7.25,1.69,m['trim'],T,.51,117)
    disc('Recess',(0,0,.32),6.19,.24,m['gap'],T,.076,103)
    ring('Rim',(0,0,.397),5.72,4.88,.36,m['hard'],T,.138,109)
    disc('Centre',(0,0,.518),4.76,.54,m['pad'],T,.263,99)
    end()


def slider(y,r,angle,w,h,caption,rot=0,grooves=True):
    around('Selector',y,r-.32,angle)
    group(caption,zero,Matrix.Rotation(radians(rot),3,'Z'))
    panel('Surround',zero,w+1.24,h+1.98,1.29,1.11,m['hard'],.36,T)
    panel('Channel',(0,0,.567),w,h+.35,.98,.31,m['gap'],.141,T)
    panel('Switch',(-w*.075,0,.703),w*.783,h-.38,1.01,.92,m['click'],.335,T)
    if grooves:
        for x in steps(-.39*w,.235*w,9):
            panel('Rib',(x,0,1.161),.415,h-.79,.195,.23,m['pad'],.099,T)
    panel('Needle',(-w*.075,0,1.31),.49,h-.74,.166,.144,m['ink'],.067,T)
    if caption:
        lettering(caption,(0,h/2+2.08,.203),w*.88,1.83,m['ink'],T)
    end()
    end()


def g_master(y,r,badge=64.5):
    m['badge']=paint('G Master','df3a10',.302,.24,coat=.359)
    around('G badge',y,r,badge)
    panel('Cutout',zero,9.86,6.89,1.24,.369,m['gap'],.18,T)
    panel('Enamel',(0,0,.14),9.39,6.41,1.09,.286,m['badge'],.139,T)
    lettering('G',(0,0,.309),5.78,4.65,m['ink'],T,bold=True)
    panel('Bar',(2.16,-.29,.323),1.844,.77,.035,.05,m['ink'],.016,T)
    end()
    for angle in [0,90]:
        hold_button(y,r,angle)
    slider(y,r,116.5,14.7,5.29,'AF     MF',grooves=False)
    for i in [-1,1]:
        barrel_tick(y+.9*i,r,109.83,.59,1.3)


def sony_aperture(y,r,values,text):
    # The engraved f-numbers wrap about the barrel. View vertically from
    # above with the white witness at the largest opening.
    for i,t in enumerate(values):
        phi=i*11.69
        legend(t,y,r,phi,1.46*len(t)+.39,2.12,90,'ink' if t!='A' else 'dot')
        barrel_tick(y+2.24,r,phi,1.54,.26)
        if i<len(values)-2:
            for k in [1,2]:
                barrel_tick(y+2.48,r,phi+k*11.69/3,1.01,.2)
    barrel_tick(y+4.94,r+.27,0,1.93,.72)
    # Lay out each character individually to follow the curved plaque.
    for rise,width,mat in [(0,5.21,'gap'),(.152,4.85,'hard')]:
        arc_band('Plaque',(0,y+9.99,0),F,r+.444+rise,r-.11,width,67.1,112.9,m[mat],.11)
    for j,char in enumerate(text):
        if char!=' ':
            legend(char,y+9.99,r+.598,(len(text)*.5-j-.5)*37/len(text),.44 if char in '1.' else 1.4,
                   .41 if char=='.' else 2.38)


def rf_finishes():
    lens_finishes()
    m['control']=paint('Control diamonds','242426',.381,.284,.087)
    m['stripe']=paint('L red band','e81520',.262,.28,coat=.173)
    m['satin']=paint('RF collar','bebcba',.336,.702,.132)


def diamonds(y0,y1,r,count,n,relief=.38):
    """A hollow control ring with intersecting diagonal grooves.
    The short facets break the reflection individually on each pyramid.
    """
    group('Knurled control ring')
    shell('Core',y0,y1,r-relief+.004,r-relief-1.48,'control',.151)
    verts=[]
    faces=[]
    for i in range(2*n-1):
        for j in range(count):
            k=len(verts)
            for u,v,t in [(0,0,0),(.5,.5,0),(0,1,0),(-.5,.5,0),
                          (0,.065,.21),(.435,.5,.21),(0,.935,.21),(-.435,.5,.21),
                          (0,.404,.97),(.096,.5,.97),(0,.596,.97),(-.096,.5,.97),(0,.5,1)]:
                a=(j+u+.5*(i%2))*tau/count
                rho=r-relief*1.06*(1-t)
                verts.append((rho*cos(a),mix(y0,y1,(.5*i+v)/n),-rho*sin(a)))
            for h in range(4):
                v=(h+1)%4
                faces.extend([(k+h,k+v,k+4+v,k+4+h),(k+4+h,k+4+v,k+8+v,k+8+h),(k+8+h,k+8+v,k+12)])
    mesh('Crosscut knurl',verts,faces,m['control'],False)
    end()


def rf_mark(y,r,label):
    around('Brand mark',y,r,0)
    canon_mark(zero,17.27,T,90,r)
    end()
    for i,char in enumerate(label):
        legend(char,y+7.41,r,(len(label)*.5-i-.5)*3.09,2.28 if char!='-' else 1.71,3.54 if char!='-' else .31)


def rf_bayonet(length):
    """Satin collar, registration pin recess and three separate ears."""
    group('RF mount')
    y=length
    shoulder=barrel('Mount collar',[(y-12.39,33),(y-10.27,33.57),(y-9.89,33.68),
                         (y-2.31,33.68),(y-1.97,33.38),(y-1.34,32.69),(y-1.3,31.98)],24.83,'satin')
    barrel_tick(y-4.59,33.69,59,2.97,.83,'stripe')
    seal=shell('Dust skirt',y-1.41,y-.16,32.71,24.81,'pad',.21)
    rear_seat(y,31.66,24.91,26.58,12,4.8,18.62,[(8,62),(104,160),(225,288)],
              (-28.95,0,shoulder,seal))
    end()


def rf_switches(y,r,zoom=False):
    group('Side controls')
    # Raised arc gives the switch faces their own pad without filling
    # the bore or making the full setting collar wider.
    arc_band('Control pad',(0,y,0),B,r+.87,r-.41,16.73,150.1,209.9,m['tube'],.52)
    for a,cap in [(70.02,'AF      MF'),(109.98,'ON     OFF' if zoom else 'FULL    0.8m')]:
        slider(y+1.27,r+.87,a,12.31,4.23,'',90,False)
        legend(cap,y-2.91,r+.88,a,11.96,1.66)
        if zoom and a>90:
            legend('STABILIZER',y-5.21,r+.88,a,13.03,1.63)
    end()


def rf_skirt(length):
    """Variable-length cutback on the collar exposes the red witness line."""
    rows=[]
    for k,e,rad in [(0,0,34.08),(0,.29,34.57),(1,-.33,34.57),(1,-.11,34.47),
                     (1,0,34.19),(1,0,33.39),(1,-.24,33.26),(0,.11,33.26),(0,0,34.08)]:
        row=[]
        for a in steps(0,tau,288)[:-1]:
            shoulder=3.98*soft((abs(sin(a))-.59)/.272)
            y=length-10.92+k*(2.69+shoulder)+e
            row.append((rad*cos(a),y,-rad*sin(a)))
        rows.append(row)
    sections('Cutaway collar',rows,m['trim'],False)


def xcd_finishes():
    lens_finishes()
    for key, v in [('rear',.187),('optical',.191)]:
        bsdf=next(n for n in m[key].node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        bsdf.inputs['Emission Strength'].default_value=v
    m.update({
        'tube':paint('XCD black','212124',.353,.461,.187,coat=.043),
        'pattern':paint('H pattern','1d1d1f',.397,.381,.188),
        'mark':paint('Scale orange','ff8224',.353,.215,glow=.305),
        'recess':paint('Etched line','0c0c0f',.463,.246,.096),
        'disc':paint('Leaf shutter','383839',.397,.42,.147),
        'silver':paint('Plate lettering','b2afb0',.323,.639,.045),
        'emerald':paint('Reflection','15554c',.104,.527,glow=.35,coat=.41),
    })


def h_grip(y0,y1,r,tiles,rows):
    """Mill a slanted H relief into an unwrapped cylinder. Height
    sampling concentrates on the chamfers bordering each letter.
    """
    group('Recessed H grip')
    shell('Ring',y0-.012,y1+.012,r-.235,r-1.14,'pattern',.211,236)
    strips=[]
    # X positions are fractions of the pitch, Y positions of one row.
    xs=[-.5,-.491,-.478,-.463,-.449,-.43,-.375,-.345,-.332,-.314,-.293,
        -.21,-.185,-.164,-.146,-.128,-.111,-.057,.04,.109,.161,.18,
        .198,.219,.236,.342,.36,.38,.4,.423,.461]
    ts=[-.5,-.467,-.449,-.431,-.417,-.399,-.383,-.345,-.239,-.128,
        -.082,-.061,-.043,-.029,-.014,0,.014,.029,.043,.061,.082,.128,
        .239,.345,.383,.399,.417,.431,.449,.467,.5]
    for j in range(rows):
        for t in ts:
            if j and t==-.5:
                continue
            y=mix(y0,y1,(j+.5+t)/rows)
            row=[]
            for i in range(tiles):
                for x in xs:
                    vertical=min(.43-abs(t),.094-min(abs(x+.24),abs(x-.285)))
                    horizontal=min(.039-abs(t),.47+x,.297-x)
                    inset=soft(.5+max(vertical,horizontal)/.053)
                    radius=r-.163*inset-.19*soft(1-min(y-y0,y1-y)/.242)
                    a=-tau*(i+x-.282*(t+j))/tiles
                    row.append((radius*sin(a),y,radius*cos(a)))
            strips.append(row)
    sections('Chamfered impressions',strips,m['pattern'],False,True)
    end()


def xcd_mount(y):
    group('X system')
    shoulder=shell('Stainless shoulder',y-2.52,y-.38,36.07,28.76,'mount',.256)
    seal=shell('Mount seal',y-1.52,y-.12,35.89,28.92,'pad',.17)
    rear_seat(y,36.07,29.4,30.94,9,4.8,19.17,[(9,67),(115,172),(228,290)],
              (24.61,-22.73,shoulder,seal))
    for j,c in enumerate('HASSELBLAD'):
        legend(c,y-1.77,36.09,(4.5-j)*2.96,1.18,1.09,90,'recess')
    around('Registration dot',y-1.67,36.09,48)
    disc('Dot',zero,.57,.058,m['dot'],T,.019,49)
    end()
    end()


def xcd_label(y,r,label,name):
    # Small winged letter on the screwed-on identification plate.
    group('Plaque')
    a=71.6
    for dy,dr,h,mkey in [(0,0,12.44,'gap'),(.01,.058,12.11,'hard')]:
        arc_band('Tablet',(0,y+dy,0),F,r+.064+dr,r-.61,h,90-a-15.31,90-a+15.31,m[mkey],.25)
    for angle in [a-12.79,a+12.79]:
        for dy in [-4.57,4.57]:
            around('Rivet',y+dy,r+.144,angle)
            disc('Socket',zero,.624,.127,m['black'],T,.057,51)
            disc('Rivet',(0,0,.043),.44,.211,m['trim'],T,.098,51)
            end()
    around('Wings',y-2.33,r+.142,a)
    ring('Seal',zero,1.677,1.513,.073,m['silver'],T,.029,80)
    lettering(label,zero,1.833,1.9,m['silver'],T,90)
    for s in [-1,1]:
        for i in [-1,0,1]:
            panel('Wing',(.509*i,2.74*s,0),.123,2.47,.058,.061,m['silver'],.028,T,steps=4)
    end()
    for j,c in enumerate('HASSELBLAD'):
        legend(c,y+2.11,r+.139,a+(4.5-j)*2.704,1.108,1.658,90,'silver')
    end()
    legend('XCD',y-3.21,r,0,7.24,2.97,90,'mark')
    width=4.48 if len(name)==2 else 3.95
    for i,c in enumerate(name):
        legend(c,y+3.019,r,((len(name)-1)*.5-i)*width*180/(pi*r),
               width*.701 if c!='1' else 1.31,5.51 if c!='-' else .371)


def xcd_filter(r,thread,glass,inscription,mark,depth):
    group('Thread and hood bayonet')
    shell('Filter rim',0,4.62,r,thread,'tube',.162,308)
    shell('Ledge',1.64,3.48,r+.077,thread+.081,'trim',.076,304)
    shell('Bezel',4.43,6.03,r-.29,thread-.1,'trim',.074)
    for i in range(6):
        shell('Thread',.473+i*.698,.94+i*.698,thread+.079,thread-.324,'hard',.127,163)
    for a in [0,120,240]:
        arc_band('Hood tab',(0,2.72,0),F,r+.375,r-.31,1.48,90-a-8.36,90-a+8.36,m['trim'],.217)
    around('Witness',2.751,r+.375,0)
    panel('Orange witness',zero,1.285,1.927,.134,.061,m['mark'],.027,T)
    end()
    shell('Legend',4.59,6.59,thread+.13,glass+2.93,'face',.214,253)
    barrel('Flare cone',[(4.61,glass+3.68),(4.88,glass+3.39),(6.49,glass+.34),
                         (depth,glass+.37)],glass-.23,'baffle')
    for i in range(3):
        shell('Light arrestor',6.83+.621*i,7.22+.621*i,glass+.17,glass-.379,'trim',.079,191)
    radius=(thread+glass+3.64)/2
    arc_print(inscription,(0,4.559,0),radius,210,91/radius,2.168,m['ink'])
    arc_print(mark,(0,4.559,0),radius,-30,89/radius,2.066,m['ink'])
    group('H monogram',(0,4.56,radius))
    for i in [-1,1]:
        panel('Italics',(i*1.067,0,0),.946,3.667,.066,.032,m['ink'],.016,F,-17)
    panel('Cross bar',(-.389,0,0),3.411,.348,.047,.031,m['ink'],.014,F)
    end()
    end()


def shutter_tube(y,r,stop):
    group('Leaf shutter',(0,y,0))
    shell('Cell',-2.62,2.38,r+.58,stop+2.11,'disc',.209,176)
    shell('Inside edge',-.85,.17,stop+2.28,stop+1.23,'baffle',.17,171)
    for i in range(5):
        a=tau*i/5
        disc('Pivot',(r*.832*cos(a),-2.617,r*.832*sin(a)),.654,.13,m['hard'],F,.049,38)
    iris(.292,r,stop,9)
    end()
