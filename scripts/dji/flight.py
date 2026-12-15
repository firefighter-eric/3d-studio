"""Surfaces and detail tools for exterior product illustrations in millimetres."""


def airframe_finish(shell, lower, wing, prop='414144'):
    m['shell']=paint('Moulded upper shell',shell,.446,.116,.173)
    m['lower']=paint('Lower case',lower,.501,.097,.188)
    m['wing']=paint('Folding arm finish',wing,.455,.13,.146)
    m['prop']=paint('Composite blade',prop,.447,.137,.077)
    m['cap']=paint('Propeller retainer','3f4044',.4,.29)
    m['mark']=paint('Hub paint','9b9ca1',.38,.24)
    m['tip']=paint('Orange safety tip','f6a53a',.413,.035)
    m['rim']=paint('Milled rotor','47484c',.295,.66)
    m['rotor']=paint('Satin rotor','2f3034',.37,.44,.103)
    m['gimbal']=paint('Gimbal cladding','393a3e',.493,.162,.14)
    m['gimbal2']=paint('Camera face','303036',.458,.177,.104)
    m['sight']=paint('Curved sensor glass','ffffff',.165,.19,display='optic',coat=.23)
    m['main']=paint('Main objective','ffffff',.143,.24,display='pocket-optic',coat=.37,glow=.053)
    m['indicator']=paint('Frosted diffuser','b8b7b3',.31,.38,coat=.37)


def fastener(at,n,r=1.46,metal='rim'):
    group('Small fastener',at,frame(n))
    disc('Counterbore',(0,0,-.06),r*1.18,r*.21,m['gap'],T,.073,30)
    lathe('Screw',zero,[(r*.95,0),(r,.072*r),(.93*r,.16*r),(.73*r,.23*r),
                         (.45*r,.24*r),(.29*r,.21*r),(.26*r,0)],m[metal],T,30)
    disc('Hex',(0,0,r*.235),r*.43,.037,m['gap'],T,0,6)
    end()


def profile(table,x):
    """Shape-preserving cubic interpolation, monotone on each interval."""
    if x<=table[0][0]:
        return table[0][1:]
    if x>=table[-1][0]:
        return table[-1][1:]
    j=1
    while table[j][0]<x:
        j+=1
    a,b=table[j-1],table[j]
    h=b[0]-a[0]
    s=(x-a[0])/h
    out=[]
    for k in range(1,len(a)):
        slope=(b[k]-a[k])/h
        prev=(a[k]-table[j-2][k])/(a[0]-table[j-2][0]) if j>1 else slope
        post=(table[j+1][k]-b[k])/(table[j+1][0]-b[0]) if j<len(table)-1 else slope
        u=2*slope*prev/(slope+prev) if slope*prev>0 else 0
        v=2*slope*post/(slope+post) if slope*post>0 else 0
        out.append(a[k]+s*s*(3-2*s)*(b[k]-a[k])+h*s*(1-s)*((1-s)*u-s*v))
    return out


def knots(table,cuts=4):
    return [a[0]+(b[0]-a[0])*j/cuts for a,b in zip(table,table[1:]) for j in range(cuts)]+[table[-1][0]]


def signpow(x,power):
    if abs(x)<1e-12:
        return 0
    return abs(x)**power*(1 if x>0 else -1)


def air_point(c,y,a):
    # Shoulder station is the widest point. Upper and lower flanks have
    # independent fullness. Use negative X so the loft faces out along Y.
    w,z0,z,z1,tu,tl=c
    p=tu if sin(a)>0 else tl
    return (-w*signpow(cos(a),p),y,z+(z1-z if sin(a)>0 else z-z0)*signpow(sin(a),p))


def skin(name,table,finish,cuts=4,count=128):
    rows=[]
    for y in knots(table,cuts):
        c=profile(table,y)
        rows.append([air_point(c,y,k*tau/count) for k in range(count)])
    return sections(name,rows,finish)


def deck(table,x,y,lower=False):
    w,z0,z,z1,tu,tl=profile(table,y)
    p=tl if lower else tu
    return z+((z0 if lower else z1)-z)*max(0,1-abs(x/w)**(2/p))**(p/2)


def survey(table,x,y,lower=False):
    h=.016
    n=Vector((deck(table,x-h,y,lower)-deck(table,x+h,y,lower),
              deck(table,x,y-h,lower)-deck(table,x,y+h,lower),2*h)).normalized()
    return Vector((x,y,deck(table,x,y,lower))), -n if lower else n


def seam(name,points,radius=.17,material='gap',closed=False,count=10):
    path=[Vector(p) for p in points]
    rows=[]
    normal=Vector(T)
    for j,p in enumerate(path):
        t=(path[(j+1)%len(path) if closed else min(len(path)-1,j+1)]-
           path[j-1 if closed else max(j-1,0)]).normalized()
        normal=(normal-t*normal.dot(t)).normalized()
        if normal.length<.1:
            normal=t.orthogonal().normalized()
        up=t.cross(normal)
        rows.append([p+radius*(normal*cos(k*tau/count)+up*sin(k*tau/count)) for k in range(count)])
    return mesh(name,sum(rows,[]),strips(len(rows),count,closed),m[material])


def sensor(at,n,r,depth=1.4,rim='lower',port='sight',divisions=72):
    group('Vision port',at,frame(n))
    disc('Mount',(0,0,-depth*.54),r*1.23,depth*1.36,m[rim],T,min(.74,depth*.42),divisions)
    ring('Glass surround',(0,0,.016*r),r*1.038,r*.784,.16*r,m['black'],T,.052*r,divisions)
    ring('Inner step',(0,0,.035*r),r*.79,r*.695,.095*r,m['rim'],T,.023*r,divisions)
    optic('Asphere',(0,0,.071*r),r*.73,r*.319,m[port],T,divisions,13)
    end()


def tapered_arm(start,stop,stations,material='wing',name='Arm',count=60):
    """Loft a sculpted arm along its actual axis, not a scaled cylinder."""
    a,b=Vector(start),Vector(stop)
    n=(b-a).normalized()
    x=Vector(T).cross(n).normalized()
    z=n.cross(x)
    rows=[]
    for t in knots(stations,5):
        w,h,p,v,up=profile(stations,t)
        ctr=a+(b-a)*t+x*v+z*up
        rows.append([ctr+x*(w/2*signpow(cos(k*tau/count),p))+
                     z*(h/2*signpow(sin(k*tau/count),p)) for k in range(count)])
    return sections(name,rows,m[material])


def blade(at,angle,span,hand,width,rest=False,lift=0,marks=.036,style=0):
    """Display blade with a swept outline, a rolled leading edge and a fine tip.
    The curve is an illustration. It does not encode a functional prop profile.
    """
    group('Blade',at,Matrix.Rotation(radians(angle),3,'Z'))
    stations=[(0,.38,0,.125,0),(.044,.355,.006,.12,0),(.079,.334,.009,.11,1),
              (.113,.38,.014,.091,4),(.174,.593,-.011,.079,11.03),
              (.265,.873,-.069,.073,17.91),(.395,1,-.109,.069,18.2),
              (.516,.991,-.109,.063,15.82),(.623,.835,-.051,.058,13.4),
              (.786,.581,.017,.047,10.72),(.907,.369,.069,.042,9.24),
              (.975,.231,.089,.031,8.71),(.992,.201,.091,.026,7.03),
              (1,.144,.097,.014,6.61)]
    if style:
        stations=[(u,w*(.91+.09*cos(3*u)),y*.58,d,a*.83) for u,w,y,d,a in stations]
    def section(t):
        chord,sweep,d,twist=profile(stations,t)
        angle=radians(hand*(1.76 if rest else twist))
        hw=.5*width*chord
        # Folded leaves nest on two levels almost immediately outside
        # their pins, then run nearly parallel to the moulded case.
        v=min(1,t/.153)
        dz=lift*v*v*(3-2*v) if rest else lift*t
        row=[]
        for i in range(40):
            u=cos(tau*i/40)
            y=hw*u
            z=width*d*(.48*sin(tau*i/40)*(1+.36*hand*u)+.41*(1-u*u))
            row.append((t*span,y*cos(angle)-z*sin(angle)+hand*width*sweep,
                        y*sin(angle)+z*cos(angle)+dz))
        return row
    rows=knots(stations,5)
    if marks:
        t=1-marks
        sections('Blade shell',[section(u) for u in rows if u<t]+[section(t)],m['prop'])
        sections('Blade safety stripe',[section(t)]+[section(u) for u in rows if u>t],m['tip'])
    else:
        sections('Blade shell',[section(u) for u in rows],m['prop'])
    end()


def rotor(at,r,side,front,heading,length,width,folded=False,flip=False,tip=.036,
          restHeading=None,lean=0,lift=0,style=0,body='wing',bridge=False,pins=False):
    """Assembly origin is the ledge under the dark bell. Preserve that datum
    when the complete front arm flips over for the storage pose."""
    group('Rotor station',at,Matrix.Rotation(radians(lean),3,'Y') @
          Matrix.Rotation(pi if flip else 0,3,'X'))
    hand=side*(-1 if front else 1)
    lathe('Lower pod',zero,[(r*.72,-r*1.071),(r*.87,-r*1.01),(r*.988,-r*.868),
          (r*1.035,-r*.71),(r*1.04,-r*.62),(r*1.009,-r*.132),(r*.995,-r*.041),
          (r*.956,0),(r*.82,.01*r)],m[body],T,94,False)
    lathe('Bell',zero,[(r*.862,-r*.03),(r*.935,r*.009),(r*.977,r*.051),
          (r*.981,r*.134),(r*.948,r*.153),(r*.95,r*.212),(r*.983,r*.231),
          (r*.986,r*.821),(r*.967,r*.897),(r*.906,r*.94),(r*.91,r*1.02),
          (r*.978,r*1.04),(r*.977,r*1.115),(r*.931,r*1.153),(r*.61,r*1.167)],
          m['rotor'],T,112,False)
    for z in (.177,.972):
        ring('Circumferential seam',(0,0,z*r),.961*r,.854*r,.077*r,m['black'],T,r*.023,76)
    disc('Upper bearing', (0,0,r*1.171),r*.694,r*.26,m['black'],T,r*.059,78)
    disc('Drive cap',(0,0,r*1.319),r*.46,r*.24,m['rim'],T,r*.039,70)
    for j in range(8):
        group('Rotor vents',zero,Matrix.Rotation(tau*j/8,3,'Z'))
        panel('Vent',(0,r*.78,r*1.158),r*.34,r*.103,r*.05,r*.048,m['gap'],r*.016,T,
              -14*side,steps=4,bevel=2)
        end()
    disc('Drive post',(0,0,r*1.485),r*.29,r*.268,m['rotor'],T,r*.051,60)
    for i in range(2):
        theta=heading+180*i
        a=radians(heading+180*i)
        root=(.604*r*cos(a),.604*r*sin(a),1.535*r)
        if folded:
            theta=restHeading[i] if isinstance(restHeading,tuple) else restHeading
        blade(root,theta,length-.604*r,hand,width,folded,lift[i] if isinstance(lift,tuple) else lift,tip,style)
        disc('Fold pin',root,r*.209,r*.367,m['cap'],T,r*.04,46)
    # Propeller cap has a separate finish so the physical envelope can also
    # be measured with the propellers excluded, as in the product specs.
    if pins:
        # Unbridged version with two individually capped, inset pin heads.
        group('Split hub',zero,Matrix.Rotation(radians(heading),3,'Z'))
        for i in (-1,1):
            x=i*.604*r
            disc('Hub retainer',(x,0,1.561*r),.321*r,.598*r,m['cap'],T,r*.038,72)
            disc('Hub washer',(x,0,1.845*r),.276*r,.034*r,m['prop'],T,r*.014,52)
            disc('Hub screw',(x,0,1.864*r),.195*r,.058*r,m['mark'],T,r*.022,52)
            for angle in (0,90):
                panel('Hub socket',(x,0,1.893*r),.241*r,.066*r,.024*r,.015*r,m['prop'],.005*r,
                      T,angle+31,steps=3,bevel=2)
            if hand<0:
                ring('Index',(x,0,1.861*r),.291*r,.255*r,.041*r,m['mark'],T,.013*r,48)
        end()
    elif bridge:
        group('Bridge',zero,Matrix.Rotation(radians(heading),3,'Z'))
        panel('Hub',(0,0,1.738*r),1.932*r,.611*r,.299*r,.195*r,m['cap'],r*.077,T)
        panel('Hub recess',(0,0,1.83*r),1.828*r,.467*r,.231*r,.043*r,m['prop'],r*.02,T)
        for i in (-1,1):
            disc('Hub screw',(i*.641*r,0,1.851*r),.151*r,r*.048,m['mark'],T,r*.019,38)
            disc('Hub socket',(i*.641*r,0,1.875*r),.089*r,r*.012,m['prop'],T,0,6)
            if hand>0:
                ring('Index',(i*.641*r,0,1.86*r),.186*r,.144*r,.035*r,m['tip'],T,.009*r,36)
        end()
    else:
        disc('Hub',(0,0,r*1.713),r*.829,r*.142,m['cap'],T,r*.052,76)
        disc('Dome',(0,0,r*1.781),r*.548,r*.11,m['cap'],T,r*.047,72)
        for i in (-1,1):
            a=radians(heading+90*i)
            group('Hub index',zero,Matrix.Rotation(a,3,'Z'))
            arc=[(r*.64*cos(j*.05),r*.64*sin(j*.05),r*1.785) for j in range(-7,8)]
            seam('Index',arc,.045*r,'tip' if hand>0 else 'mark')
            end()
    if not front:
        panel('Rear beacon',(0,-.992*r,-.522*r),1.04*r,.419*r,.197*r,.195*r,m['rim'],.07*r)
        panel('Diffuser',(0,-1.075*r,-.522*r),.937*r,.318*r,.147*r,.181*r,m['indicator'],.063*r)
        for k in (-1,1):
            disc('LED',(k*.238*r,-1.164*r,-.522*r),.131*r,.048*r,m['steel'],F,.02*r,28)
    end()


def bezel(name,at,w,h,r,t,d,finish,axis=F,roll=0):
    """Double wall with a soft rolled lip. The opening is a real through hole."""
    c=Vector(at)
    b=frame(axis,roll)
    e=min(.27*t,d*.33)
    rows=[]
    for offset,z in [(e,-d*.5),(0,-d*.5+e),(0,d*.5-e),(.24*e,d*.5-.29*e),(e,d*.5),
                  (t-e,d*.5),(t-.21*e,d*.5-.33*e),(t,d*.5-e),(t,-d*.5+e),(t-e,-d*.5)]:
        rows.append([c+b @ Vector((x,y,z)) for x,y in outline(w-offset*2,h-offset*2,r-offset,12)])
    return mesh(name,sum(rows,[]),strips(len(rows),len(rows[0]),True),m[finish])


def card_slot(shell,at,n,roll=0):
    """Recessed removable-media slot alongside the independent USB aperture."""
    point=Vector(at)
    axis=Vector(n).normalized()
    recess(shell,panel('Card aperture',point-axis*1.83,13.56,2.72,.81,5.33,m['gap'],.27,n,roll))
    panel('Reader',point-axis*4.37,13.54,2.64,.66,.67,m['gap'],.29,n,roll)
    panel('Card edge',point-axis*2.38,11.29,1.28,.21,3.95,m['black'],.15,n,roll)
    bezel('Card lip',point,13.96,3.18,.92,.29,.46,'rim',n,roll)
