"""Ping An Finance Centre, Shenzhen. As-built north tower.
The local -Y direction is east, towards the principal office entrance.
The attached mall is south of the tower, toward local -X.
"""
HEIGHT=599.1
LOBBY=15.84
LINTEL=12.694
SHOULDER=552.15
TIP_BASE=587.56
TURN=pi*.5
FACES=[0,TURN,pi,TURN*3]
# The seven office zones, interspersed with full-width refuge, services
# and sky lobby strips. Storey numbers follow KPF's published section.
OFFICE=[(11,24),(27,35),(38,47),(52,63),(65,78),(83,94),(96,109)]
SERVICE={25,26,36,37,48,49,64,79,80,95,110,111}
SKY={50,51,81,82}
SEED=[489412]
Z=[0,0,8.01,LOBBY,21.26,26.543,31.913,37.283,42.603,47.903,53.203,58.2]
for k in range(11,116):
    pitch=5.3 if k in SERVICE else 6.333 if k in SKY else 4.5
    if k>=112:pitch=(SHOULDER-Z[112])/4
    Z.append(Z[-1]+pitch)

def palette():
    finishes.update({
        "linen":("c2c2bf",.688,.299),"satin":("cdcbc8",.771,.253),
        "cut-edge":("deddd6",.62,.213),"trim":("7d868d",.812,.272),
        "joint":("424955",.569,.32),"jamb":("1a2230",.415,.29),
        "backing":("202936",.316,.398),"shade":("101c27",.143,.373),
        "frame":("2e3b46",.535,.322),"ring":("8592a3",.564,.334),
        "front":("a4afba",.589,.273),"window-bronze":("967969",.413,.345),
        "grating":("42515e",.595,.264),"port":("566477",.537,.288),
        "triangle":("b5b5b5",.588,.275),"edge":("ece9df",.742,.215),
        "foil":("a1a5a6",.653,.345),"well":("0d1118",.028,.65),
        "granite-grey":("53555b",.349,.316),"riser":("d5d2cc",.121,.552),
        "beige":("ccc3b0",.151,.496),"alum":("847569",.678,.269),
        "glass-back":("354354",.484,.181),"rose-bronze":("b48a73",.353,.235),
        "ceiling":("d6cbb6",.213,.435),"screen":("605858",.413,.328),
        "planter":("726f68",.091,.549),"walk":("bfbab4",.133,.528),
        "drain-grille":("544e4d",.216,.457),"roof-glass":("7497ae",.588,.112),
        "platinum":("dddcda",.573,.221),"shade-fin":("383941",.718,.258),
    })
    for j,t in enumerate(["455868","48596a","4b5c71","526579","54657a","5b6d7d","52647c","475768"]):
        paint("insulated"+str(j),t,.584,.111)
    for j,t in enumerate(["c5c3be","c6c4c0","c7c5bf","c7c5c2","c3c2be"]):
        paint("stone"+str(j),t,.133,.512)
    paint("clerestory","7996a7",.632,.138,.645)
    paint("arcade","96a6b5",.294,.093,.176)
    paint("clerestory-edge","97a8bc",.636,.164)
    paint("cable-glass","7f94a5",.476,.162,.441)
    paint("indirect-light","ffc66f",.078,.471,light=2.597)
    paint("office-light","f2e1c8",.085,.392,light=.393)
    paint("fixture","fff0c4",.054,.394,light=3.154)
    paint("beacon","f31421",.167,.263,light=.887)

def pos(x,d,z):
    return (x,-d,z)

def hpt(p,z):
    return (p[0],p[1],z)

def lerp(p,q,k):
    return Vector(p).lerp(Vector(q),k)

def clamp(x):
    return max(0,min(1,x))

def piece(values,z):
    for (h,p),(t,q) in zip(values,values[1:]):
        if z<=t:return p+(q-p)*clamp((z-h)/(t-h))
    return values[-1][1]

def low(z):
    return clamp((Z[36]-z)/Z[36])

def high(z):
    return clamp((z-Z[97])/(SHOULDER-Z[97]))

def depth(z):
    # Flaring entrance wall, plumb shaft and upper setback. The final
    # rake and slope of the open crown are independent of this function.
    return 27.93+8.137*low(z)-5.167*high(z)

def facewidth(z):
    return 15.021+1.644*low(z)-1.887*high(z)

def chamfer(z):
    # Each corner window is pulled back into a recessed notch. Above
    # the second sky lobby two inclined planes replace the square corner.
    return piece([(0,28.539),(129,26.751),(Z[36],25.882),(385,25.882),
                  (460,25.126),(SHOULDER,20.163)],z)

def bevel_at(z):
    return piece([(0,.162),(345,.162),(382,2.344),(451,6.021),
                  (478,7.894),(SHOULDER,6.441)],z)

def centre(u,z,extra=0):
    return pos(u*facewidth(z),depth(z)+extra,z)

def shoulder(sign,z,scale=1):
    # Wide creased stainless jackets wrap the eight mega-columns. The
    # width only narrows at the transition into the observation level.
    a=facewidth(z)
    d=depth(z)
    c=chamfer(z)
    b=bevel_at(z)
    k=(1+.149*low(z)-.232*high(z))*scale
    l=piece([(0,3.902),(131.8,2.933),(330,1.979),(453,1.944),(SHOULDER,1.747)],z)
    toe=min(c-b-.11,a+2.884*k)
    return [pos(sign*x,y,z) for x,y in [
        (a,d-.019),(a+.156*k,d+.296),(a+.314*k,d+l*.617),
        (a+.473*k,d+l),(a+1.64*k,d+l+.553*k),
        (a+2.149*k,d+l+.229*k),(a+2.017*k,d+.733),
        (toe,c+.182),(toe,c)]]

def replicate(root):
    # Use Blender linked assemblies so a single edited elevation propagates.
    for i in (1,2,3):
        corner=linked(root,root.parent,"linked-tower-side-"+str(i))
        corner.rotation_euler.z=TURN*i

# Assembly: tower_body
def ribs(group):
    s=skin()
    trim=skin()
    slots=[0,.233,.462,.786,1.]
    for sign in [-1,1]:
        for floor in range(1,116):
            lo,t=max(.087,Z[floor]),Z[floor+1]
            a=shoulder(sign,lo)
            b=shoulder(sign,t)
            for j,key in enumerate(["jamb","front","linen","satin","edge","front","linen","shade"]):
                values=slots if j in [1,2,5,6] else [0,.5,1] if j==3 else [0,1]
                for u,v in zip(values,values[1:]):
                    p=lerp(a[j],a[j+1],u)
                    q=lerp(a[j],a[j+1],v)
                    y=lerp(b[j],b[j+1],u)
                    x=lerp(b[j],b[j+1],v)
                    points=[p,q,x,y]
                    checker(s,key,points if sign>0 else points[::-1])
                    beam(trim,"joint",p,y,.018,.022)
                beam(trim,"joint",a[j],a[j+1],.027,.033)
                if j==3:
                    beam(trim,"cut-edge",a[3],b[3],.087,.101)
                    beam(trim,"trim",a[4],b[4],.053,.074)
            if floor==115:
                cap=shoulder(sign,SHOULDER)
                loft(s,"satin",[cap,[pos(sign*facewidth(SHOULDER),18,SHOULDER)]],smooth=False)
    finish(s,"folded-column-jackets",group)
    finish(trim,"column-panel-seams",group)

def office(group):
    s=skin()
    p=skin()
    frames=skin()
    mechanics=skin()
    blinds=skin()
    # The central glass wall is divided into twenty lites across, with ten
    # projecting mullion fins and narrow gasket strips between them.
    for floor in range(3,116):
        bottom,top=Z[floor],Z[floor+1]
        upper_view=floor>=112
        key="backing" if floor in SERVICE else None
        if floor in SERVICE:
            for j in range(15):
                z=bottom+(top-bottom)*(j+.279)/15
                beam(mechanics,"grating",centre(-1,z,.096),centre(1,z,.096),.311,.084)
                beam(mechanics,"jamb",centre(-.993,z-.056,.151),centre(.993,z-.056,.151),.122,.032)
        if floor in SKY or upper_view:
            d=depth(bottom)
            box(blinds,"trim",(0,-d+3.123,bottom+.281),(facewidth(bottom)*2,5.946,.467))
        for j in range(20):
            u,v=j*.1-1,(j+1)*.1-1
            # Real recesses and two-tone spandrels give depth even when
            # viewed along the curtain wall in grazing light.
            start=bottom+.094
            end=top-.74
            if not key:
                n=int(sample(SEED,0,5))+(1 if floor%3 else 0)
                fill="insulated"+str(n)
                if floor in SKY or upper_view:fill="clerestory"
            else:fill=key
            segments=[(fill,start,end),("glass-back" if not key else "shade",end,top+.103)]
            for mat,h,t in segments:
                solid(s,mat,[centre(u,h),centre(v,h),centre(v,t),centre(u,t)])
            beam(frames,"jamb",centre(u,start),centre(u,top+.105),.056,.063)
            beam(frames,"cut-edge" if floor in SKY else "frame",centre(u,top+.019,.027),centre(v,top+.019,.027),.092,.114)
            if j%2==1:beam(frames,"frame",centre(u,end,.034),centre(v,end,.034),.052,.063)
            if floor in SKY or upper_view:
                solid(blinds,"office-light" if j%7==3 else "backing",[
                    centre(u,start,-4),centre(v,start,-4),centre(v,top,-4),centre(u,top,-4)])
                beam(blinds,"satin",centre(u,start,-.36),centre(u,top,-.36),.144,.168)
                for h in [top-1.11,top-1.341]:
                    beam(blinds,"indirect-light",centre(u,h,-1.918),centre(v,h,-1.918),.127,.101)
        if floor%2==0:
            beam(frames,"frame",centre(-1,bottom+.868,.017),centre(1,bottom+.868,.017),.053,.064)
    finish(s,"twenty-panel-central-curtain",group)
    finish(frames,"mullions-and-stack-joints",group)
    finish(mechanics,"louvered-refuge-bands",group)
    finish(blinds,"sky-lobbies-and-observation-glass",group)
    # A faceted satin cover folds over each vertical fin. Deep bronze
    # closures shade the glass and receive the canopy struts at street level.
    for j in range(10):
        u=-.8181818+j*2/11
        def rib(z):
            x=u*facewidth(z)
            d=depth(z)
            t=.32+.063*low(z)-.047*high(z)
            f=.884+.131*low(z)-.252*high(z)
            if z>537:f*=1-.884*clamp((z-537)/(SHOULDER-537))
            return [pos(x+a*t,d+b*f,z) for a,b in [(-.94,-.09),(-1,.73),(-.89,.769),
                    (0,1.),(.931,.769),(1,.731),(.87,-.08)]]
        bottom=LINTEL if j in [0,9] else 8.84
        lo=rib(bottom)
        solid(p,"trim",lo)
        for t in Z[4:]:
            hi=rib(t)
            for k,key in enumerate(["trim","edge","linen","satin","edge","trim"]):
                checker(p,key,[lo[k],lo[k+1],hi[k+1],hi[k]])
                if k in (2,3):
                    beam(p,"joint",lo[k],lo[k+1],.039,.042)
            beam(p,"edge",lo[3],hi[3],.033,.039)
            lo=hi
        solid(p,"foil",lo[::-1])
    finish(p,"chevron-fins",group,fins=10)

def transition(group):
    # A change of section occurs between each pair of folded jackets:
    # the rectangular corner floor is clipped increasingly deeply and
    # finally returns as a fine grille below the open roof.
    panels,metal,slots,blades=skin(),skin(),skin(),skin()
    def corner(az,z):
        c=chamfer(z)
        b=bevel_at(z)
        p=pos(c-b,c,z)
        q=pos(c,c-b,z)
        return lerp(p,q,az)
    for floor in range(1,116):
        h,t=Z[floor:floor+2]
        if floor==1:h=.087
        for side in [-1,1]:
            def side_pt(u,z,d=0):
                c=chamfer(z)
                b=bevel_at(z)
                x=shoulder(1,z)[-1][0]
                x=x+(c-b-x)*u
                # The folds in adjacent faces meet at a chamfer on the bisector.
                return pos(x,c+d,z) if side==1 else pos(c+d,x,z)
            def infill(mesh,key,q):
                checker(mesh,key,q if side==1 else q[::-1])
            for j in range(6):
                x,y=j/6,(j+1)/6
                p,q,r,v=side_pt(x,h),side_pt(y,h),side_pt(y,t),side_pt(x,t)
                key="insulated"+str(int(sample(SEED,0,5)))
                if floor in SERVICE:key="jamb"
                if floor<=2:key="glass-back"
                infill(panels,key,[p,q,r,v])
                beam(metal,"jamb",p,v,.052,.062)
                beam(metal,"frame",p,q,.094,.119)
                z=lerp(p,v,.778)
                u=lerp(q,r,.778)
                beam(metal,"joint",z,u,.062,.065)
            if floor in SERVICE:
                for k in range(16):
                    z=h+(t-h)*(k+.45)/16
                    beam(blades,"grating",side_pt(0,z,.134),side_pt(1,z,.134),.218,.104)
            # Alternating triangular bays in the reveals. Set the louvres
            # at a pitch independent of the office floor mullions.
            def fold(z):
                return piece([(0,.039),(48,.219),(131.8,.983),(214,.023),(302,.95),
                              (382,.063),(459,.994),(536,.033),(SHOULDER,.015)],z)
            for k in range(2):
                z=h+(t-h)*k/2
                w=h+(t-h)*(k+1)/2
                x,y=fold(z),fold(w)
                def boundary(z):return piece([(0,.039),(300,.039),(367,.59),(453,.59),(507,.039)],z)
                # Always retain a narrow rail beside the dark relief.
                def cut(z,x):
                    u=min(x,boundary(z))
                    v=max(x,boundary(z))
                    return side_pt(u,z,.077),side_pt(v,z,.077)
                p,q=cut(z,x)
                v,r=cut(w,y)
                infill(slots,"shade",[p,q,r,v])
                beam(metal,"linen",side_pt(x,z,.198),side_pt(y,w,.198),.153,.153)
                if floor not in SERVICE:
                    for l in range(7):
                        u=(l+.417)/7
                        a,b=lerp(p,v,u),lerp(q,r,u)
                        if (a-b).length<.129:continue
                        n=Vector((0,-.092,0)) if side==1 else Vector((.092,0,0))
                        beam(blades,"grating",a+n,b+n,.16,.046)
            p=side_pt(0,h)
            q=side_pt(0,t)
            corner0=corner(0 if side==1 else 1,h)
            corner1=corner(0 if side==1 else 1,t)
            beam(metal,"linen",corner0,corner1,.168,.157)
            beam(metal,"edge",p,q,.093,.085)
        # Full-depth dark corner recess with horizontal stainless blades.
        a,b,c,d=corner(0,h),corner(1,h),corner(1,t),corner(0,t)
        checker(panels,"well",[a,b,c,d])
        count=round((t-h)/.391)
        if t>344:
            n=Vector((.147,-.147,0))
            for k in range(count):
                u=(k+.426)/count
                p,q=lerp(a,d,u),lerp(b,c,u)
                beam(blades,"port",p+n,q+n,.452,.113)
                beam(blades,"trim",p+2*n,q+2*n,.027,.056)
            for u in [.226,.5,.774]:
                beam(metal,"steel",lerp(a,b,u)+2*n,lerp(d,c,u)+2*n,.034,.041)
            for x,y in [(a,d),(b,c)]:
                beam(metal,"satin",x+n,y+n,.489,.583)
    finish(panels,"clipped-corner-walls",group)
    finish(metal,"diagonal-fold-strips",group)
    finish(slots,"ventilation-reveals",group)
    finish(blades,"corner-louvre-cassettes",group)

def crown_section(parent):
    # Four pairs of stainless struts emerge from the fluted roof. The
    # openings between the head of the folded roof and the pyramid are clear.
    roof=skin()
    bars=skin()
    edge=skin()
    braces=skin()
    vent=skin()
    head=skin()
    def span(z):
        a=clamp((z-SHOULDER)/(TIP_BASE-SHOULDER))
        return (13.144-11.442*a,depth(SHOULDER)-21.463*a)
    def pane(u,z,v=0):
        w,d=span(z)
        return Vector(pos(w*u,d+v,z))
    gallery=570.9
    for j in range(10):
        x=-1+j*.2
        u=x+.093
        y=x+.2
        for i in range(8):
            a=SHOULDER+i*(gallery-SHOULDER)/8
            b=a+(gallery-SHOULDER)/8
            for p,q,k,h in [(x,u,-.23,.431),(u,y,.431,-.23)]:
                v=[pane(p,a,k),pane(q,a,h),pane(q,b,h),pane(p,b,k)]
                checker(roof,"foil" if h<0 else "linen",v)
                beam(edge,"joint",v[0],v[1],.041,.058)
                beam(edge,"trim",v[0],v[3],.086,.113)
                for r in [.121,.382,.718]:
                    a1,b1=lerp(v[0],v[1],r),lerp(v[3],v[2],r)
                    beam(bars,"shade-fin",a1,b1,.106,.164)
                    beam(edge,"satin",a1+Vector((0,-.076,.05)),b1+Vector((0,-.076,.05)),.042,.047)
                if i==7:beam(edge,"trim",v[2],v[3],.385,.12)
                if not i:beam(edge,"satin",v[0],v[1],.233,.276)
    for sign in [-1,1]:
        bottom=shoulder(sign,SHOULDER)
        top=[pos(sign*x,y,TIP_BASE) for x,y in [(7.04,9.03),(7.22,9.121),(7.411,9.469),
             (7.648,9.88),(9.063,9.88),(9.88,9.837),(9.844,9.188),(9.737,8.26),(9.615,7.18)]]
        for j in range(8):
            for k in range(8):
                a=k/8
                b=(k+1)/8
                p=lerp(bottom[j],top[j],a)
                q=lerp(bottom[j+1],top[j+1],a)
                v=lerp(bottom[j],top[j],b)
                t=lerp(bottom[j+1],top[j+1],b)
                u=[p,q,t,v]
                checker(braces,"satin" if j%3==0 else "linen",u if sign==1 else u[::-1])
                beam(edge,"joint",p,q,.034,.051)
                beam(edge,"trim",p,v,.034,.048)
                if j in (3,5,6):
                    for l in [.249,.502,.747]:
                        beam(edge,"trim",lerp(p,q,l),lerp(v,t,l),.025,.031)
        # Shadow face on the inside of each column, back and reveal plates.
        for k in range(12):
            u,w=k/12,(k+1)/12
            p,q=lerp(bottom[0],top[0],u),lerp(bottom[-1],top[-1],u)
            r,v=lerp(bottom[-1],top[-1],w),lerp(bottom[0],top[0],w)
            if k>=7:
                checker(braces,"foil",[p,q,r,v])
                beam(edge,"joint",p,q,.063,.093)
            if k<7:
                p1=pane(sign,SHOULDER+(gallery-SHOULDER)*k/7,-.181)
                p2=pane(sign,SHOULDER+(gallery-SHOULDER)*(k+1)/7,-.181)
                checker(roof,"shade",[p,p1,p2,v])
                for l in range(5):
                    u=(l+.25)/5
                    beam(edge,"grating",lerp(p,v,u),lerp(p1,p2,u),.191,.094)
                if k>4:
                    beam(braces,"satin",p,p1,.477,.521)
                    beam(braces,"linen",v,p1,.413,.438)
                beam(edge,"foil",p1,p2,.138,.288)
        u=pane(sign*.994,gallery,-.177)
        v=Vector(pos(sign*10.712,10.841,gallery))
        beam(braces,"satin",u,v,.89,.718)
        beam(braces,"trim",v,pane(sign*.987,gallery-3.717,-.251),.744,.769)
        beam(braces,"foil",u,pane(sign*.987,gallery-3.717,-.251),.413,.545)
        a,b=Vector(bottom[-1]),Vector(top[-1])
        beam(braces,"satin",bottom[0],top[0],.433,.766)
        for j in range(12):
            a1,b1=lerp(bottom[3],top[3],j/12),lerp(bottom[4],top[4],j/12)
            for t in (.179,.519,.899):
                pt=lerp(a1,b1,t)
                rod(edge,"joint",pt,pt+Vector((0,-.084,0)),.037,7)
        beam(braces,"trim",a,b,.814,.923)
        beam(braces,"linen",lerp(a,b,.177),pane(sign*.983,gallery,-.173),.873,.926)
        p,q=lerp(bottom[0],top[0],.892),top[0]
        beam(braces,"edge",p,Vector(q)-Vector((0,0,.325)),.563,.532)
    # Tie the underside plates together. Beam seats face the open sides.
    for k in range(11):
        x=(k-5)*1.642
        beam(edge,"joint",(x,-9.021,585.021),(x,-.009,585.021),.048,.051)
        beam(edge,"joint",(-9.032,x,585.017),(0,x,585.017),.052,.056)
    # Deep chamfer grilles, perimeter floor and window-washing machine cradles.
    a=Vector(shoulder(1,SHOULDER)[-1])
    b=Vector((-a.y,-a.x,a.z))
    m=Vector((9.615,-7.18,TIP_BASE))
    w=Vector((7.18,-9.615,TIP_BASE))
    for i in range(36):
        u=i/36*.477
        v=(i+1)/36*.477
        x,y=lerp(a,m,u),lerp(b,w,u)
        checker(vent,"backing",[x,y,lerp(b,w,v),lerp(a,m,v)])
        beam(edge,"trim",x,y,.28,.157)
    for i in range(2):
        sign=i*2-1
        p=pos(sign*9.634,11.037,gallery+.184)
        q=pos(sign*13.913,8.965,gallery-.164)
        beam(bars,"foil",p,q,.849,.697)
        beam(bars,"linen",pos(sign*7.029,11.24,gallery+.138),p,1.018,.982)
        beam(bars,"trim",p,pos(sign*9.443,12.162,gallery-4.165),.597,.663)
        for k in range(4):
            x=sign*(8.762+k*1.567)
            rod(edge,"steel",pos(x,10.758-k*.521,gallery+.38),pos(x,10.758-k*.521,gallery+1.106),.058,10)
        rod(edge,"trim",pos(sign*8.762,10.758,gallery+1.106),pos(sign*13.463,9.195,gallery+1.106),.064,12)
        for j in [-1,1]:
            rod(bars,"flashing",Vector(q)+Vector((.338*j,0,0)),
                pos(sign*13.778+.678*j,8.691,gallery-2.652),.086,9)
        beam(braces,"trim",q,pos(sign*11.232,11.171,gallery-.316),.352,.427)
        beam(braces,"satin",q,pos(sign*11.879,13.582,gallery-3.277),.512,.523)
        box(bars,"trim",pos(sign*13.787,8.689,gallery-2.634),(1.926,1.371,1.969),bevel=.107)
        for j in range(5):
            box(bars,"shade",pos(sign*13.781,9.414,gallery-2.959+j*.201),(1.448,.113,.074))
    for j in range(27):
        beam(bars,"cut-edge",pos((j-13)*.459,10.476,gallery-.043),pos((j-13)*.459,10.476,gallery+1.053),.037,.051)
    beam(bars,"steel",pos(-6,10.476,gallery+1.053),pos(6,10.476,gallery+1.053),.083,.079)
    # Folded panel grid on the four-sided stainless pyramid and soffit.
    def tip(u,t):
        r=(1-t)*9.88+t*.161
        return pos(r*u,r,TIP_BASE+(HEIGHT-TIP_BASE-.096)*t)
    for i in range(10):
        for j in range(6):
            a,b=i*.1,(i+1)*.1
            x,y=(j-3)/3,(j-2)/3
            p,q,v,t=tip(x,a),tip(y,a),tip(y,b),tip(x,b)
            checker(head,"foil" if (i+j)%7 else "front",[p,q,v,t])
            beam(head,"joint",p,q,.045,.053)
            beam(head,"trim",p,t,.051,.048)
        beam(edge,"satin",tip(1,i/10),tip(1,(i+1)/10),.102,.107)
    for j in range(6):
        x=-9.88+j*19.76/6
        y=x+19.76/6
        checker(head,"satin",[pos(x*.908,9.03,TIP_BASE-2.52),pos(y*.908,9.03,TIP_BASE-2.52),
                       pos(y,9.88,TIP_BASE),pos(x,9.88,TIP_BASE)])
        beam(edge,"joint",pos(x*.908,9.036,TIP_BASE-2.52),pos(x,9.88,TIP_BASE),.063,.076)
        box(edge,"fixture",pos(x*.74,8.57,TIP_BASE-2.6),(1.414,.169,.141))
        beam(edge,"joint",pos(x*.954,9.477,TIP_BASE-1.276),pos(y*.954,9.477,TIP_BASE-1.276),.047,.039)
        solid(head,"trim",[pos(x*.908,9.032,585.04),pos(x*.908,8.66,585.056),pos(y*.908,8.66,585.056),pos(y*.908,9.032,585.04)])
    for s,name in [(roof,"folded-steel-roof"),(braces,"open-crown-struts"),(bars,"cradles-and-railings"),
                   (edge,"fold-and-drip-edges"),(vent,"crown-vent"),(head,"pyramid-plates")]:
        finish(s,name,parent)

def service_deck(root):
    s=skin()
    r=skin()
    c=chamfer(SHOULDER)-.31
    x=c-bevel_at(SHOULDER)-.36
    prism(s,"shade",[(-x,-c),(x,-c),(c,-x),(c,x),(x,c),(-x,c),(-c,x),(-c,-x)],SHOULDER-.42,SHOULDER-.01)
    box(s,"shade",(0,0,570.723),(21.84,21.84,.34),bevel=.117)
    box(s,"joint",(0,0,585.53),(18.07,18.07,1.01),bevel=.141)
    box(s,"linen",(0,0,HEIGHT-.076),(.373,.373,.152),bevel=.017)
    for x in [-1,1]:
        for y in [-1,1]:
            beam(r,"foil",(x*8.691,y*8.691,570.873),(x*7.492,y*7.492,585.061),1.453,1.587)
            drum(r,"beacon",.167,572.15,572.518,14,(x*9.37,y*9.42,0),.081)
            rod(r,"steel",(x*9.37,y*9.42,570.79),(x*9.37,y*9.42,572.213),.089,9)
    for i in range(6):
        x=(i-2.5)*2.5
        beam(s,"frame",(x,-7.875,584.889),(x,7.875,584.889),.121,.277)
        for sign in [-1,1]:
            box(r,"foil",(x,sign*7.523,571.318),(2.46,1.633,.824))
            box(r,"trim",(x,sign*7.523,571.761),(2.519,1.657,.133))
    for i in range(9):
        box(s,"joint",((i%3-1)*4.444,(i//3-1)*4.371,571.248),(4.337,4.216,.729))
        for j in range(9):
            box(r,"port",((i%3-1)*4.444,(i//3-1)*4.371+(j-4)*.437,571.647),(4.283,.237,.107))
    # A solid, dark tapered core occupies the area under the service deck.
    turn(s,"joint",[(19.3,SHOULDER-.169),(10.798,570.83)],24)
    finish(s,"crown-cavity-and-mechanical-deck",root)
    finish(r,"roof-ducts-and-warning-lamps",root)

def tower_body(root):
    palette()
    root["height"]=HEIGHT
    root["office_pitches"]=4.5
    root["floors"]=115
    root["zone_starts"]=[Z[x] for x,y in OFFICE]
    main=node("tower-east",root)
    office(main)
    ribs(main)
    transition(main)
    crown_section(main)
    replicate(main)
    service_deck(root)

# Assembly: tower_podium

def lobby_bay(parent,canopy=True):
    # Two-storey cable-net lobby, stone core and a folded, splayed canopy.
    dark,glass,lit,rods,can,wt,plinth=[skin() for i in range(7)]
    # Deep inward return and illuminated fins behind the glass.
    rect(dark,"granite-grey",-16.805,-36.16,.069,16.805,-15.198,.105)
    rect(dark,"ceiling",-16.51,-35.52,12.511,16.51,-18.006,13.233)
    rect(dark,"window-bronze",-16.72,-18.878,.109,16.72,-16.882,12.746)
    for side in [-1,1]:
        rect(dark,"beige",side*16.49-.18,-35.45,.11,side*16.49+.18,-18.713,12.699)
        for n in range(14):
            x=side*16.302
            box(rods,"alum",pos(x,19.12+n*1.228,6.32),(.07,.035,12.46))
    for j in range(27):
        x=(j-13)*1.212
        box(dark,"beige",pos(x,19.077,6.416),(1.177,.365,12.571))
        for i in range(7):
            box(dark,"window-bronze",pos(x,19.282,1.575*(i+1)),(1.144,.026,.016))
        box(lit,"fixture",pos(x-.567,19.305,8.218),(.212,.05,8.511))
        box(lit,"indirect-light",pos(x-.61,19.338,6.337),(.716,.077,11.986))
        box(wt,"riser",pos(x-.128,19.485,6.411),(.553,.483,12.569),bevel=.031)
    for j in range(13):
        d=19.335+j*1.321
        box(wt,"alum",pos(0,d,12.502),(32.675,.027,.028))
        for i in range(6):
            x=(i-2.5)*5.354
            box(rods,"screen",pos(x,d,12.478),(.361,.171,.045))
            for k in [-.085,.085]:
                drum(lit,"fixture",.056,12.429,12.476,10,pos(x+k,d,0))
    for i in range(11):
        x=(i-5)*2.943
        box(wt,"joint",pos(x,27.604,.109),(.053,16.139,.009))
    for i in range(9):
        box(wt,"joint",pos(0,20.322+i*1.934,.109),(32.548,.054,.009))
    # Stone reception counter, its bronze foot and lit apron.
    box(dark,"window-bronze",pos(0,22.61,.664),(10.93,1.894,1.117),bevel=.065)
    box(wt,"beige",pos(0,22.71,.783),(11.1,1.843,.846),bevel=.063)
    box(lit,"indirect-light",pos(0,23.563,.285),(10.819,.116,.104))
    for x in (-3.7,0,3.7):
        box(dark,"jamb",pos(x,22.66,1.429),(.498,.135,.36),bevel=.021)
    # Fine stainless cables and cast spiders rather than deep office mullions.
    def cord(u,z):
        return pos(16.615*u,36.061-.046*z,z)
    rows=[.115,2.704,5.079,7.812,9.688,11.315,LINTEL]
    for i in range(12):
        a=(i-6)/6
        b=(i-5)/6
        for k,(h,t) in enumerate(zip(rows,rows[1:])):
            p,q,r,v=cord(a,h),cord(b,h),cord(b,t),cord(a,t)
            if not (k<2 and 3<=i<9):
                solid(glass,"arcade",[p,q,r,v])
            if k>=2 or i<3 or i>8:
                beam(rods,"trim",p,q,.063,.062)
                beam(rods,"alum",p,v,.052,.052)
                x,y,z=p
                box(rods,"trim",(x,y,z),(.154,.178,.145),bevel=.016)
                rod(rods,"steel",(x,y-.071,z),(x,y+.45,z),.05,8)
                rod(rods,"shade-fin",(x,y+.421,z-.04),Vector(v)+Vector((0,.421,0)),.027,7)
                if 0<k<5:
                    for dx in [-.124,.124]:
                        for dz in [-.098,.098]:
                            rod(rods,"satin",(x,y+.032,z),(x+dx,y-.024,z+dz),.018,6)
                            rod(rods,"trim",(x+dx,y,z+dz),(x+dx,y-.082,z+dz),.033,8)
    for x in (-8.343,-13.855,8.343,13.855):
        box(rods,"alum",pos(x,35.94,6.395),(.163,.347,12.565))
    # Header and opaque perforated strips below the first office floor.
    def fac(u,z,d=0):return pos(u*facewidth(z),depth(z)+d,z)
    for j in range(11):
        a=(j-5.5)/5.5
        b=(j-4.5)/5.5
        checker(dark,"glass-back",[fac(a,LINTEL),fac(b,LINTEL),
                                         fac(b,LOBBY+.1),fac(a,LOBBY+.1)])
        beam(wt,"trim",fac(a,LINTEL),fac(a,LOBBY+.2),.157,.143)
        beam(rods,"jamb",fac(a,LINTEL),fac(b,LINTEL),.31,.231)
        # Closely spaced mechanical screens at the first five tiers.
        for k in range(22):
            u=a+(b-a)*(k+.39)/22
            beam(wt,"ring",fac(u,LINTEL,.068),fac(u,Z[7],.068),.061,.133)
        for z in [LOBBY,19.216,22.635,25.96,29.266,32.71,36.421]:
            beam(wt,"jamb",fac(a,z,.19),fac(b,z,.19),.223,.116)
    # Twin revolving doors, glazed wings, brush seals, peripheral curved
    # screens, drive covers, adjacent pairs of outward-opening side doors.
    for sign in [-1,1]:
        x=sign*2.411
        y=-36.311
        def rot(a,r,z):return Vector(radial(a,r,z))+Vector((x,y,0))
        for z,r,h,key in [(.137,2.335,.047,"trim"),(3.19,2.368,.083,"satin"),
                          (3.443,2.373,.446,"frame"),(3.724,2.332,.126,"trim")]:
            drum(rods,key,r,z-h/2,z+h/2,60,(x,y,0),.015)
        drum(rods,"trim",.114,.156,3.247,16,(x,y,0))
        for n in range(4):
            a=n*TURN+sign*.312
            box(rods,"jamb",rot(a,2.219,1.684),(.089,.098,3.039),a)
            for z in [.262,1.173,3.049]:
                rod(rods,"alum",rot(a,.113,z),rot(a,2.225,z),.035,9)
            solid(glass,"cable-glass",[rot(a,r,z) for r,z in [(.116,.224),(2.186,.224),
                                                                 (2.186,3.144),(.116,3.144)]])
        for off in [-TURN,TURN]:
            for i in range(16):
                a=off+(i-8)*.103
                b=a+.103
                if i%8==0:rod(rods,"trim",rot(a,2.299,.137),rot(a,2.299,3.196),.042,11)
                solid(glass,"cable-glass",[rot(a,2.311,.156),rot(b,2.311,.156),rot(b,2.311,3.151),rot(a,2.311,3.151)],True)
                for z in (.212,3.049):
                    beam(rods,"trim",rot(a,2.309,z),rot(b,2.309,z),.093,.137)
                if i==15:rod(rods,"alum",rot(b,2.31,.184),rot(b,2.31,3.172),.047,11)
        for i in range(2):
            cx=sign*(5.805+i*1.637)
            solid(glass,"cable-glass",[pos(cx+dx,36.029,z) for dx,z in
                                        [(-.783,.192),(.783,.192),(.783,2.911),(-.783,2.911)]])
            for k in [-1,1]:
                box(rods,"trim",pos(cx+.779*k,36.024,1.558),(.088,.142,2.92))
            for z in (.205,2.866):
                box(rods,"trim",pos(cx,36.027,z),(1.587,.165,.156))
            px=sign*6.627+sign*(i*2-1)*.18
            for z in (.751,1.921):
                rod(rods,"chrome",pos(px,36,z),pos(px,36.191,z),.027)
            rod(rods,"chrome",pos(px,36.194,.578),pos(px,36.194,2.038),.031)
        box(rods,"rose-bronze",pos(sign*6.52,36,2.995),(3.645,.41,.194))
        box(rods,"screen",pos(sign*8.098,36.173,2.703),(.29,.565,5.195))
        box(rods,"granite-grey",pos(sign*10.28,37.635,.674),(.477,.421,1.153),bevel=.059)
        solid(glass,"arcade",[pos(sign*4.831,36,3.033),pos(sign*8.233,36,3.033),
                              pos(sign*8.233,35.951,5.111),pos(sign*4.831,35.951,5.111)])
        solid(glass,"arcade",[pos(sign*.011,36,3.776),pos(sign*4.841,36,3.776),
                              pos(sign*4.841,35.944,5.123),pos(sign*.011,35.944,5.123)])
    if canopy:
        prism(can,"satin",[(-10.234,-42.817),(10.234,-42.817),(15.25,-35.674),(-15.25,-35.674)],5.386,5.901)
        rect(can,"ceiling",-10.266,-42.674,5.277,10.266,-35.921,5.432)
        box(can,"cut-edge",pos(0,42.795,5.911),(20.334,.138,.17),bevel=.033)
        box(can,"trim",pos(0,42.804,5.426),(20.664,.169,.205))
        for x in range(-9,10,3):
            box(can,"trim",pos(x,39.37,5.271),(.016,6.779,.016))
            box(can,"joint",pos(x,42.835,5.644),(.018,.047,.397))
            for y in (37.4,40.94):
                drum(can,"shade",.121,5.208,5.29,16,pos(x,y,0))
                drum(lit,"fixture",.082,5.179,5.245,16,pos(x,y,0))
        for y in [36.25,38.43,40.309,42.373]:
            box(can,"alum",pos(0,y,5.259),(20,.016,.016))
        for sign in [-1,1]:
            # Trapezoidal return with a ridge on the bevel and a second
            # compression member at the back of the folded canopy.
            def pt(x,d,z):return pos(sign*x,d,z)
            pairs=[(pt(10.137,42.563,5.57),pt(16.812,40.209,2.374),.714,.661),
                   (pt(13.461,36.036,5.59),pt(16.882,39.901,2.404),.821,.712),
                   (pt(16.962,39.457,2.701),pt(8.203,35.768,12.668),.969,.687)]
            for a,b,w,d in pairs:
                beam(can,"satin",a,b,w,d)
                for t in [.198,.541,.891]:
                    beam(can,"joint",lerp(a,b,t),lerp(a,b,t+.0031),w+.024,d+.018)
                beam(rods,"foil",Vector(a)+Vector((0,-w*.25,0)),Vector(b)+Vector((0,-w*.25,0)),w*.509,d+.073)
            a,b=pt(10.114,42.875,5.961),pt(15.716,38.536,4.272)
            c,d=pt(16.751,40.491,2.63),pt(13.95,36.749,5.84)
            solid(can,"trim",[a,b,c])
            beam(can,"joint",a,b,.089,.131)
            beam(can,"satin",b,c,.143,.169)
            solid(can,"linen",[a,d,b])
            beam(can,"cut-edge",a,c,.064,.112)
            beam(can,"foil",b,d,.232,.233)
        for sign in [-1,1]:
            beam(can,"trim",pos(sign*14.416,38.163,4.87),pos(sign*10.74,36.267,5.664),.31,.324)
            p,q=pos(sign*14.71,38.791,4.925),pos(sign*10.21,42.852,5.768)
            beam(can,"trim",p,q,.241,.233)
            beam(can,"cut-edge",p,Vector(q)+Vector((0,0,.115)),.077,.079)
            beam(can,"satin",p,pos(sign*10.637,36.721,5.715),.305,.331)
            beam(can,"joint",pos(sign*8.663,36.196,4.958),pos(sign*7.141,39.929,5.254),.259,.191)
        for k in range(29):
            a=k*pi/29-pi*.5
            b=(k+1)*pi/29-pi*.5
            u,v=pos(7.239*sin(a),35.89+5.347*cos(a),5.173),pos(7.239*sin(b),35.89+5.347*cos(b),5.173)
            beam(can,"alum",u,v,.281,.231)
            if k%2==1:drum(lit,"fixture",.051,5.049,5.087,9,(u[0],u[1],0))
    for sign in (-1,1):
        foot=[(sign*15.94,-40.794),(sign*18.347,-41.512),(sign*20.725,-40.208),
              (sign*21.352,-29.09),(sign*15.947,-29.041)]
        if sign==-1:foot.reverse()
        # Inclined granite base merging into the stainless cladding.
        peak=[(x*.955,y*.975,1.936+.45*(abs(x)-15.898)) for x,y in foot]
        for k in range(3):
            t=k/3
            q=(k+1)/3-.006
            loft(plinth,"granite-grey" if k!=1 else "joint",[
                [lerp(hpt(p,.088),v,u) for p,v in zip(foot,peak)] for u in (t,q)],smooth=False,caps=True)
        for p,v in zip(foot,peak):
            beam(plinth,"trim",hpt(p,.093),v,.036,.053)
    for part,title in [(plinth,"flared-plinths"),(glass,"lobby-cable-net"),
           (lit,"illuminated-stone-reveals"),(wt,"mechanical-screen"),
           (dark,"stone-lobby"),(rods,"revolving-glass-doors"),(can,"swept-entry-canopy")]:
        if part["f"]:finish(part,title,parent)

def retail(root):
    # Original podium before the PA Mall renovation. Building envelope from
    # the site plan. Translate the plan into local north/west coordinates.
    shell=node("retail-podium",root)
    glass,ribs,stone,lobby,top,wings,coping=[skin() for i in range(7)]
    roof_h=29.664
    outline=[(-114.621,-57.284),(-74.443,-57.284),(-53.924,-37.102),
             (-42.211,-30.511),(-32.749,-38.51),(-23.974,-27.712),
             (-23.974,26.978),(-37.021,35.681),(-44.744,28.894),
             (-51.864,33.336),(-83.026,19.387),(-108.723,19.387),(-114.621,13.437)]
    prism(stone,"beige",outline,9.74,roof_h-.878)
    prism(top,"soffit",outline,roof_h-.881,roof_h-.11)
    # Ground-level shops are recessed behind a soffit. Wrap the faceted
    # upper level in staggered cassettes with projecting metal lips.
    for i,start in enumerate(outline):
        end=outline[(i+1)%len(outline)]
        a,b=Vector(hpt(start,0)),Vector(hpt(end,0))
        span=(b-a).length
        u=(b-a)/span
        n=Vector((u.y,-u.x,0))
        def facade(q,d,h):
            return a+u*q+n*d+Vector((0,0,h))
        if i==5:continue
        for z,d,w,h,key in [(9.581,.112,.271,.372,"frame"),(9.433,.187,.295,.085,"fixture"),
              (9.829,.189,.412,.191,"satin"),(roof_h-.343,.017,.238,.523,"zinc"),
              (roof_h,.023,.185,.071,"trim"),(roof_h+.714,-.062,.223,.138,"satin")]:
            beam(coping,key,facade(0,d,z),facade(span,d,z),w,h)
        solid(glass,"cable-glass",[facade(0,0,roof_h-.1),facade(span,0,roof_h-.1),
                           facade(span,0,roof_h+.72),facade(0,0,roof_h+.72)])
        bays=max(2,round(span/2.56))
        for j in range(bays):
            lo,hi=span*j/bays,span*(j+1)/bays
            q=(lo+hi)*.5
            for v in [lo,q]:
                beam(ribs,"trim",facade(v,-.049,roof_h-.131),facade(v,-.049,roof_h+.768),.052,.063)
            # First two levels of retail glass.
            for z,t,key in [(.128,4.433,"arcade"),(4.437,5.237,"warm-glass"),
                            (5.231,8.697,"cable-glass"),(8.69,9.83,"rose-bronze")]:
                solid(glass,key,[facade(lo,-1.164,z),facade(hi,-1.164,z),
                  facade(hi,-1.164,t),facade(lo,-1.164,t)])
                beam(lobby,"shade-fin",facade(lo,-1.161,z),facade(hi,-1.161,z),.182,.113)
                beam(lobby,"trim",facade(lo,-1.153,z),facade(lo,-1.153,t+.113),.105,.105)
                if z<5:
                    beam(lobby,"alum",facade(q,-1.149,z),facade(q,-1.149,t),.068,.069)
            beam(lobby,"indirect-light",facade(lo,-2.211,4.185),facade(hi,-2.211,4.185),.164,.179)
            beam(lobby,"shade-fin",facade(lo,-3.901,4.96),facade(hi,-3.901,4.96),1.716,.267)
            beam(lobby,"rose-bronze" if (i+j//4)%3 else "granite-grey",
                 facade(lo,-4.357,4.912),facade(hi,-4.357,4.912),.34,9.664)
            if j%4==1 or not j:
                beam(lobby,"granite-grey",facade(lo,-.65,.076),facade(lo,-.65,9.746),.651,.76)
                beam(lobby,"trim",facade(lo,-.323,.364),facade(lo,-.323,9.425),.133,.137)
            if j%6==2:
                for v in [q-.176,q+.176]:
                    for z in (.552,2.113):
                        rod(lobby,"chrome",facade(v,-1.181,z),facade(v,-1.37,z),.035,9)
                    rod(lobby,"chrome",facade(v,-1.384,.326),facade(v,-1.384,2.34),.052,11)
            if j==0 or j==bays-1:
                z=lo if not j else hi
                solid(stone,"precast",[facade(z,0,.086),facade(z,-4.37,.086),
                                  facade(z,-4.37,9.74),facade(z,0,9.74)])
            for k in range(16):
                z=9.951+(roof_h-10.894)*k/16
                h=z+(roof_h-10.894)/16
                base=lo+.018
                cap=hi-.019
                plain=k>=14 or i in (2,3,4,6,7,8,11) or (i==12 and j>bays*.801)
                if plain:
                    beam(stone,"stone"+str(int(sample(SEED,0,5))),facade(base,.076,(z+h)*.5),
                                        facade(cap,.076,(z+h)*.5),.133,h-z-.027)
                else:
                    f=(j+k//2)%3==2
                    d=.193 if f else .067
                    checker(glass,"roof-glass" if f else "clerestory-edge",
                          [facade(base,.093,z),facade(cap,.093,z),facade(cap,d,h),facade(base,d,h)])
                    beam(ribs,"joint",facade(lo,d,h),facade(hi,d,h),.239,.077)
                    beam(ribs,"trim",facade(lo,.097,z),facade(lo,d,h),.069,.097)
                    beam(ribs,"satin",facade(base,.103,z),facade(cap,.103,z),.337 if f else .161,.199 if f else .063)
                    if f:
                        beam(ribs,"linen",facade(base,.239,z),facade(base,.211,h),.119,.087)
    # Setbacks surrounding the long skylight. Deck offsets and the two
    # flared planted terraces follow the original roof plan.
    upper=[(-101.172,-41.029),(-63.259,-41.029),(-37.19,-20.367),
           (-24.511,-18.843),(-24.511,21.393),(-49.163,29.421),(-93.29,12.703),(-101.172,10.344)]
    prism(wings,"beige",upper,roof_h-.118,37.246)
    for i,p in enumerate(upper):
        q=upper[(i+1)%len(upper)]
        if i==3:continue
        v=Vector(hpt(q,0))-Vector(hpt(p,0))
        n=Vector((v.y,-v.x,0)).normalized()
        count=max(2,round(v.length/1.829))
        for k in range(count):
            a,b=lerp(hpt(p,0),hpt(q,0),k/count),lerp(hpt(p,0),hpt(q,0),(k+1)/count)
            for j in range(6):
                z=29.514+j*1.279
                key="roof-glass" if i in [0,2,5] and j in (1,2,3,4) else "stone"+str(int(sample(SEED,0,5)))
                beam(wings,key,Vector(hpt(a,z+.646))+n*.041,Vector(hpt(b,z+.646))+n*.041,.122,1.256)
                beam(ribs,"joint",Vector(hpt(a,z))+n*.079,Vector(hpt(a,z+1.278))+n*.079,.028,.023)
        beam(coping,"satin",hpt(p,37.248),hpt(q,37.248),.39,.23)
        for z in [29.999,36.836]:
            beam(ribs,"shade-fin",hpt(p,z),hpt(q,z),.24,.096)
    prism(top,"stone2",upper,37.24,37.275)
    for sign in [-1,1]:
        base=[(-24.83,sign*16.874),(-43.21,sign*24.859),
              (-50.41,sign*33.442),(-94.337,sign*13.938),(-94.337,sign*4.769),
              (-60.214,sign*9.303),(-47.571,sign*14.427)]
        if sign==-1:base.reverse()
        def elev(x):return 46.169+.169*(x+57)
        head=[(x,y,elev(x)) for x,y in base]
        loft(wings,"beige",[[hpt(p,27.927) for p in base],head],smooth=False,caps=True)
        mid=Vector((-58.135,sign*18.671,elev(-58.135)))
        lawn=[lerp(q,mid,.122)+Vector((0,0,.156)) for q in head]
        solid(top,"turf",lawn)
        for k,p in enumerate(head):
            q=head[(k+1)%len(head)]
            count=max(2,round((Vector(q)-Vector(p)).length/2.135))
            for j in range(count):
                a,b=lerp(p,q,j/count),lerp(p,q,(j+1)/count)
                beam(coping,"coping",a,b,.529,.465)
                beam(coping,"satin",a+Vector((0,0,.91)),b+Vector((0,0,.91)),.059,.069)
                beam(ribs,"trim",a,a+Vector((0,0,.933)),.064,.064)
                solid(glass,"cable-glass",[a,b,b+Vector((0,0,.897)),a+Vector((0,0,.897))])
                beam(ribs,"seam",a,Vector(hpt(a,29.689)),.041,.051)
            for j in range(13):
                z=Vector((0,0,-1.082*j))
                beam(ribs,"seam",Vector(p)+z,Vector(q)+z,.072,.048)
            if k%2==0 and abs(p[1])>17:
                beam(coping,"trim",p,hpt(p,30.001),.441,.512)
                beam(coping,"satin",p,lerp(hpt(q,27.565),hpt(p,27.565),.573),.711,.836)
            a,b=lawn[k],lawn[(k+1)%len(head)]
            beam(coping,"granite",a,b,.363,.183)
            for j in range(count):
                v=lerp(a,b,j/count)+Vector((0,0,.348))
                oval(top,"foliage"+str(int(sample(SEED,0,5))),v,(.916,.816,.415),8,4,.279)
    # Sawtooth glass over the central arcade. The centre ridge and the
    # transverse ribs are separate from the glass for close elevation views.
    def vault(u,t):
        x=-30.77-60.163*t
        w=piece([(0,18.309),(.223,15.381),(.489,9.431),(1,4.986)],t)
        return Vector((x,w*u,55.638-t*13.122+3.585*(1-abs(u))*(1-.617*t)))
    for k in range(27):
        lo,hi=k/27,(k+1)/27
        for j in range(10):
            a,b=(j-5)/5,(j-4)/5
            p,q,v,w=vault(a,lo),vault(b,lo),vault(b,hi),vault(a,hi)
            checker(glass,"roof-glass",[p,q,v,w])
            beam(ribs,"trim",p,q,.091,.122)
            if k%3==0:beam(ribs,"steel",p,q,.117,.182)
            beam(ribs,"satin" if j==5 else "joint",p,w,.132,.164)
            if k==26:
                checker(wings,"clerestory-edge",[v,w,hpt(w,37.23),hpt(v,37.23)])
                beam(coping,"foil",v,w,.228,.334)
                beam(ribs,"seam",w,hpt(w,37.29),.129,.113)
        for sign in (-1,1):
            p,q=vault(sign,lo),vault(sign,hi)
            for j in range(6):
                z,w=j/6,(j+1)/6
                a,b=lerp(hpt(p,36.761),p,z),lerp(hpt(q,36.761),q,z)
                c,d=lerp(hpt(q,36.761),q,w),lerp(hpt(p,36.761),p,w)
                checker(wings,"clerestory-edge",[a,b,c,d])
                beam(ribs,"frame",a,b,.123,.091)
                beam(ribs,"steel",a,d,.105,.107)
            beam(coping,"linen",p,q,.388,.437)
    for i in range(4):
        x=-107.139
        y=-29.434+9.7*i
        box(coping,"flashing",(x,y,30.173),(5.119,8.511,1.249),bevel=.123)
        for j in range(3):
            drum(coping,"shade-fin",1.248,30.793,31.221,21,(x,y+(j-1)*2.648,0),.06)
            ring(coping,"steel",1.199,31.265,.051,24,5,(x,y+(j-1)*2.648,0))
            for k in range(7):
                alpha=tau*k/7
                box(coping,"port",(x+.595*sin(alpha),y+(j-1)*2.648-.595*cos(alpha),31.236),(.324,1.054,.074),alpha-.228)
            drum(coping,"flashing",.229,31.207,31.307,9,(x,y+(j-1)*2.648,0))
    for i in range(4):
        x=-96.146+6.887*i
        for j in range(26):
            box(top,"precast",(x,-50.117+.411*(j-13),29.694),(6.556,.359,.224))
    for m,name in [(top,"roof-terrace"),(wings,"paired-stone-wings"),
                  (coping,"plant-and-coping"),(glass,"retail-atrium-glass"),
                  (ribs,"projecting-cassettes"),(stone,"podium-cladding"),(lobby,"shopfronts")]:
        finish(m,name,shell)


def tower_podium(root):
    palette()
    SEED[0]=89917
    front=node("east-vestibule",root)
    lobby_bay(front)
    main=node("north-vestibule",root,az=TURN)
    lobby_bay(main,False)
    linked(main,root,"west-vestibule").rotation_euler.z=pi
    # The south side is occupied by the atrium.
    s,walk,metals,beds,fixtures=[skin() for j in range(5)]
    boundary=[(-124.9,-63.993),(-122.713,-65.8),(45.107,-65.8),(50.5,-59.388),
              (50.5,62.106),(47.092,67.2),(11.431,67.2),(-86.193,22.463),
              (-114.277,22.463),(-124.9,11.843)]
    prism(s,"walk",boundary,0,.081)
    rect(s,"beige",-38.99,-20.18,.082,-30.44,20.18,15.921)
    # Paved forecourt and long stainless grilles. Keep an unobstructed
    # footpath from the street camera to the entrance.
    for j in range(47):
        x=-37.87+1.791*j
        box(walk,"seam",(x,-46.218,.081),(.019,37.919,.012))
    for j in range(21):
        box(walk,"seam",(1.831,-28.661-1.784*j,.083),(81.001,.018,.014))
    for x in [-15.043,14.812]:
        box(walk,"riser",pos(x,48.584,.093),(.25,21.589,.019))
    for z in [43.977,56.119]:
        box(metals,"drain-grille",pos(0,z,.095),(37.816,.116,.026))
        for k in range(9):
            box(metals,"frame",pos(-16.632+k*4.139,z,.112),(.096,.137,.025))
    drive=curve([(-44.562,-63.37),(-37.129,-55.222),(-23.817,-51.246),(-2.718,-50.381),
                (20.071,-50.711),(26.367,-48.256),(32.38,-43.867),(39.115,-40.013),
                (43.168,-34.418),(44.387,-25.638),(44.337,31.89),(40.351,44.364),
                (32.022,51.94),(21.338,53.008),(13.691,49.332),(5.219,46.461),
                (-11.324,45.432),(-19.769,43.621),(-29.19,39.189),(-38.948,34.232)],11)
    ribbon(walk,"granite",drive,6.987,.103)
    for i,p in enumerate(drive[:-1]):
        a,b=Vector(hpt(p,.116)),Vector(hpt(drive[i+1],.116))
        u=(b-a).normalized()
        v=Vector((u.y,-u.x,0))
        for d in [-3.39,3.39]:
            beam(metals,"riser",a+v*d,b+v*d,.138,.027)
        if i%4==1:beam(walk,"granite",a,b,.121,.023)
    for x in (-28.391,32.042):
        drum(beds,"granite-grey",4.796,.081,.571,60,(x,-42.335,0),.11)
        drum(beds,"understory",4.619,.534,.597,60,(x,-42.335,0))
        ring(beds,"beige",4.61,.547,.147,58,6,(x,-42.335,0))
        for k in range(23):
            a=tau*k/23
            oval(beds,"foliage"+str(int(sample(SEED,0,5))),
               (x+3.565*sin(a),-42.335-3.562*cos(a),.807),(.801,.792,.592),8,5,.28)
        drum(beds,"water",2.841,.562,.598,46,(x,-42.335,0))
        for j in range(3):
            ring(beds,"satin",.418+j*.416,.591,.024,28,6,(x,-42.335,0))
    trees=[]
    street=[(x,-61.552) for x in (39,31,22,15,-15,-21,-27,-58,-64,-74,-81,-89,-97,-105,-113)]
    street+=[(46.442,y) for y in (-55,-48,47,55,61)]+[(x,62.477) for x in (39,30,21,12)]
    street+=[(x,56.491+.456*x) for x in (3,-5,-13,-22,-30,-39,-49,-57,-66)]
    for j,(x,y) in enumerate(street):
        az=.437 if y>20 and x<5 else 0
        h=sample(SEED,5.182,5.839 if x>44 else 8.731)
        box(beds,"planter",(x,y,.306),(4.816,2.921,.443),az,bevel=.116)
        box(beds,"turf",(x,y,.552),(4.583,2.727,.132),az)
        trees.append((x,y,.573,h,j*.835,False))
        for k in range(5):
            oval(beds,"foliage"+str((j+k)%5),
              (x+(k-2)*.671,y-.62+.567*((j+k)%2),.763),(.815,.791,sample(SEED,.28,.674)),9,5,.31)
    for x in [-67,-52,-31,-22,-15,-13,12,15,18,24,33]:
        y=-56.172 if x>-32 else -60.372
        drum(fixtures,"satin",.091,.09,.943,12,(x,y,0),.031)
        drum(fixtures,"trim",.097,.792,.869,12,(x,y,0))
        drum(fixtures,"indirect-light",.094,.815,.833,12,(x,y,0))
    for x in (-22.534,22.43):
        for i in range(5):
            drum(fixtures,"steel",.102,.09,.738,14,(x,-31.19-i*1.28,0),.029)
        box(fixtures,"granite-grey",(x,-38.538,1.317),(.789,.621,2.473),bevel=.058)
        box(fixtures,"glass-back",(x,-38.852,1.566),(.722,.052,1.111))
        for i in range(7):
            box(fixtures,"satin",(x,-38.883,1.163+i*.119),(.492 if i==6 else .312,.014,.023))
    finish(s,"forecourt",root)
    finish(walk,"east-drop-off",root)
    finish(beds,"terrace-planting",root)
    finish(metals,"drainage-and-kerbs",root)
    finish(fixtures,"street-furniture",root)
    grove(root,trees,5)
    retail(root)
