"""Sydney Opera House | Bennelong Point.
Z is metres above nominal harbour level. X goes east, +Y is the bisector
of the two hall axes towards the harbour. The origin in plan is Utzon's
survey stud on the Monumental Steps. The centre of each roof fan, not
the axis of the hall, is the pole of that half-shell's meridians.
"""
Z=Vector((0,0,1))
X=Vector((1,0,0))
Y=Vector((0,1,0))
R=246*.3048
KEEL=.6096
ANGLE=radians(11.25)
DEG=radians(3.65)
G,BOX,POD,UPPER,FOYER=3.6,9.14,12.8,15.54,18.59
def pt(x,y,z=0):return Vector((x,y,z))
def station(h,p):
    x,y,z=p
    a=ANGLE if h==0 else -ANGLE if h==1 else 0.
    return pt(x*cos(a)-y*sin(a)-(33.681 if h==2 else 0),y*cos(a)+x*sin(a),z)
def mix(a,b,t):return a*(1-t)+b*t
def perp(u,v):return (v-u*u.dot(v)).normalized()
def arc(u,v):return acos(min(1.,max(-1.,u.dot(v))))
def centre(a,b,c):
    u=b-a
    v=c-a
    n=u.cross(v)
    circum=a+(u.dot(u)*v.cross(n)+v.dot(v)*n.cross(u))/(2*n.dot(n))
    d=n.normalized()*sqrt(R*R-(circum-a).length**2)
    return circum+d if d.z<0 else circum-d
def fan(a,b,heel,plinth):
    o=centre(a,b,heel)
    f=(heel-o).normalized()
    apex=(perp(f,a-o)+perp(f,b-o)).normalized()
    pole=f*cos(plinth/R)-apex*sin(plinth/R)
    u=perp(pole,a-o)
    w=perp(pole,b-o)
    return o,pole,u,perp(u,w),arc(u,w),plinth
def geo(f,t):
    o,p,u,v,phi,plinth=f
    return u*cos(phi*t)+v*sin(phi*t)
def endat(f,t):
    o,p,u,v,phi,plinth=f
    d=geo(f,t)
    return R*(atan2(d.x,p.x)+acos((KEEL-o.x)/(R*hypot(p.x,d.x))))
def point(f,t,m,r=R):
    o,p,u,v,phi,plinth=f
    return o+r*(p*cos(m/R)+geo(f,t)*sin(m/R))

RIDGES=[[[61.32,40.21],[98.17,33.79],[141.56,67],[158.93,52.91],[182.32,43.3]],[[79.3,34.87],[107.57,30.97],[142.26,61.91],[155.98,48.79],[175.08,39.75]],[[24.57,26.54],[51.81,23.21],[67.34,27.04]]]
STARTS=[[[61.32,40.21],[98.17,33.79],[133.9,45.42],[153.44,40.11]],[[79.3,34.87],[107.57,30.97],[136.4,40.47],[153.1,37.15]],[[24.57,26.54],[51.81,23.21]]]
FEET=[[[15.136,78.84,12.8],[24.2,123.27,12.8],[27.54,143.86,15.54],[23.75,162.98,19.52]],[[11.33,91.19,12.8],[19.2,130.1,12.8],[21.83,144.51,15.54],[19,157.8,18.59]],[[14.85,43.51,9.14],[11.38,57.69,12.8]]]
def mainfan(h,i):
    ridge=RIDGES[h]
    a=pt(KEEL,*STARTS[h][i])
    b=pt(KEEL,*ridge[i+1])
    return fan(a,b,pt(*FEET[h][i]),5.6 if h==2 else 6.9)

def seat(f,t):
    # The intersection with the sloping plinth is not a constant arc length.
    z=point(f,.5,f[-1]).z
    m=f[-1]
    for j in range(3):
        p=point(f,t,m)
        m+=(z-p.z)/max(.17,(point(f,t,m+.12).z-p.z)/.12)
    return m
def lip(f,k,a,r=R):
    return point(f,k,mix(seat(f,k),endat(f,k),a),r)
def cuts(f):
    # 3.65 degrees on centre. The two end zones absorb the closure.
    n=round(f[4]/DEG)
    return [0]+[.5+(i-n/2)*DEG/f[4] for i in range(1,n)]+[1]
def datum(h):return station(h,(0,0,0))
def angle(h):return ANGLE if h==0 else -ANGLE if h==1 else 0.
def panel(s,k,grid,smooth=True):
    loft(s,k,grid,False,smooth)
def faceup(s,k,p,normal=Z):
    solid(s,k,p if (p[1]-p[0]).cross(p[-1]-p[0]).dot(normal)>=0 else p[::-1])
def zed(p,z):return pt(p.x,p.y,z)
def trace(s,k,path,w,h=None):
    for a,b in zip(path,path[1:]):beam(s,k,a,b,w,h)
def plane(s,k,a,b):
    panel(s,k,[a,b],False)
def across(s):
    k=len(s["v"])
    s["v"].extend([(-p[0],p[1],p[2]) for p in s["v"]])
    s["slots"]*=2
    s["smooth"]*=2
    s["f"].extend([[v+k for v in f[::-1]] for f in s["f"]])
def pair(s,key,root,h,**meta):
    across(s)
    return finish(s,key,root,datum(h),angle(h),group="ABC"[h],**meta)
def palette():
    finishes.update({
        "fins-blue":("315462",.61,.21),"marine":("538095",.68,.26),
        "teal":("99b5b8",.45,.24),
        "hoganas":("f8f7ee",.16,.21),"snow":("f6f4ea",.17,.154),
        "unglazed":("f3ecd8",.01,.67),"frit":("d2caba",.02,.64),
        "cement":("cbbfa9",.03,.56),"fins":("e2dac7",.03,.58),
        "float":("3c3834",.66,.16),"gold":("765132",.74,.34),
        "mullion":("2f251f",.61,.35),"ebony":("251d1d",.18,.64),
        "patina":("503b2b",.71,.39),"cocoa":("6a4c39",.08,.6),
        "mouth":("202023",.14,.77),"bush":("81583c",.14,.54),
        "tarana":("c49f89",.06,.63),"pebble":("bd9781",.01,.67),
        "stone":("b78e7a",.02,.68),"rose":("d4ad90",.06,.55),
        "shadow":("816357",.02,.77),"sand":("d1bdaa",.04,.73)})
SILL=[
    [(25.19,128.06,12.8,129.49,48.68),(27.53,147.12,15.54,149.54,42.86)],
    [(20.07,133.94,12.8,132.60,43.11),(21.91,146.85,15.54,149.43,39.73)]]
def sill(h,i):
    x,y,z,q,w=SILL[h][i-1]
    return fan(pt(KEEL,q,w),pt(KEEL,*STARTS[h][i+1]),pt(x,y,z),6.9)

def along(ps,t):
    x=min(1.,max(0.,t))*(len(ps)-1)
    j=min(len(ps)-2,int(x))
    return mix(ps[j],ps[j+1],x-j)
def liprow(f,k,steps,a=0.,b=1.,depth=0.):
    start=seat(f,k)
    tip=endat(f,k)
    return [point(f,k,mix(start,tip,t),R-depth) for t in circle(a,b,steps)]
def splitrange(h,i):
    # Corners on the two main arcs, taken from Fig.20b and foyer sections.
    spans=[[(.213,.266),(.195,.163),(.117,.149)],
           [(.19,.203),(.167,.145),(.109,.128)],[(.26,.103)]]
    l=sill(h,i) if i else mainfan(h,i)
    r=mainfan(h,i+1)
    a,b=spans[h][i]
    P=lip(l,1,a)
    Q=lip(r,0,b)
    B=lip(l,1,1)
    if i==0 and h!=2:
        C=pt(20.85,98.18,16.35) if h==0 else pt(16.07,107.59,15.84)
        return [P,C,Q],B,l,r,a,b
    return [P,Q],B,l,r,a,b
def trim(s,k,grid,side):
    a=grid[0][0]
    flip=(grid[0][-1]-a).cross(grid[-1][0]-a).dot(side)<0
    panel(s,k,grid[::-1] if flip else grid)
def skinpoint(a,b,c,o,u,v,d=0.):
    return o+(mix(mix(a,b,u),c,v)-o).normalized()*(R-d)
def sideset(h,i):
    pp,c,_,_,_,_=splitrange(h,i)
    result=[]
    for a,b in zip(pp,pp[1:]):
        o=centre(a,b,c)
        result.append((a,b,c,o))
    return result

SOUTH=-.9144
LOWER=16.75
SLAB=1.8288
def span(a,b,n):
    return [mix(a,b,(j+.5)/n) for j in range(n)]
def flat(s,k,x,y,z,w,d):
    solid(s,k,[(x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z)])
def counter(s,x,y,z,r=.019,slots=True):
    solid(s,"gold",[(x+r*cos(a),y+r*sin(a),z+.0006) for a in circle(0,tau,10)[:-1]])
    if slots:
        flat(s,"mouth",x,y,z+.0012,r*1.37,.0038)
        flat(s,"mouth",x,y,z+.0015,.0038,r*1.37)
def lid(s,k,x,y,z,w,d):
    path=[]
    for h,u in ((-.091,0),(-.009,0),(0,.008)):
        path.append([(x+i*(.5*w-u),y+j*(.5*d-u),z+h) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
    loft(s,k,path,True,False,True)
def pave(s,x1,x2,y1,y2,z,studs=False,step=SLAB):
    nx=max(1,round((x2-x1)/step))
    ny=max(1,round((y2-y1)/1.2192))
    w,d=(x2-x1)/nx,(y2-y1)/ny
    for j,y in enumerate(span(y1,y2,ny)):
        for i,x in enumerate(span(x1,x2,nx)):
            code=(i*53+89*j+i*j*3)%31
            key="stone" if code<3 else "tarana" if code<18 else "pebble"
            lid(s,key,x,y,z,w-.014,d-.014)
            if studs:
                for a in (-1,1):
                    for b in (-1,1):
                        counter(s,x+a*(w*.5-.093),y+b*(d*.5-.093),z,.018,studs==2)
def parapet(s,path,tall=1.047,wire=False,hue="patina"):
    for a,b in zip(path,path[1:]):
        dr=b-a
        if dr.length<.04:continue
        side=pt(-dr.y,dr.x,0).normalized()
        skew=.13 if wire else .058
        size=max(1,round(dr.length/(2.29 if wire else 1.829)))
        for u in circle(0,1,size)[:-1]:
            p=mix(a,b,u)
            q=p+Z*tall+side*skew
            beam(s,hue,p,q,.038,.062,side)
            beam(s,hue,p+side*.198,mix(p,q,.66),.027,.048,side)
            drum(s,"zinc",.076,0,.048,10,p)
            drum(s,"zinc",.05,0,.031,10,p+side*.198)
        levels=([(t,.006) for t in circle(.16,tall-.127,8)] if wire else [(.405,.023),(.622,.018)])+[(tall,.056)]
        for h,r in levels:
            off=Z*h+side*(skew*h/tall)
            rod(s,hue if r>.02 else "anodised",a+off,b+off,r,12 if r>.02 else 5)
    p=path[-1]
    beam(s,hue,p,p+Z*tall,.062,.062)
def setlevel(h,i):
    return FEET[h][i][2]

def flight(s,a,b,y1,y2,z1,z2,n,rests=(),amount=1.19,div=1.829):
    tread=(y2-y1-len(rests)*amount)/n
    riser=(z2-z1)/n
    left=a
    modules=max(1,round((b-a)/div))
    unit=(b-a)/modules
    y=y1
    for j in range(n):
        z=z1+(j+1)*riser
        run=tread+(amount if j+1 in rests else 0.)
        # Recess the riser below the projecting, chamfered edge of the tread.
        rect(s,"shadow",a,y+.018,z-riser,b,y+run,z-.036)
        for i,x in enumerate(span(left,b,modules)):
            k="pebble" if (i*37+j*13)%7<2 else "tarana"
            rect(s,k,x-unit*.5+.003,y,z-riser*.76,
                 x+unit*.5-.003,y+run-.001,z,.008)
        y+=run
def ground(s,a,b,y1,y2,z,studs=False):
    rect(s,"shadow",a,y1,z-.234,b,y2,z-.07)
    pave(s,a,b,y1,y2,z,studs)
def heightwalk(s,xa,xb,ya,yb,z1,z2):
    for x in (xa+.183,xb-.183):
        parapet(s,[pt(x,ya-.32,z1),pt(x,ya,z1),pt(x,yb,z2),pt(x,yb+.37,z2)])

def right(p,q):
    return pt(q.y-p.y,p.x-q.x).normalized()
def strip(s,k,p,q,low,top,depth=.22,back=0.,bevel=0.):
    length=(q-p).length
    a=atan2(q.y-p.y,q.x-p.x)
    box(s,k,zed((p+q)*.5,(low+top)/2)-right(p,q)*(back+depth/2),
        (length,depth,top-low),a,bevel)
def edgewall(s,p,q,h0,h1,z0,z1,thick=.229,back=0.):
    # P to Q follows the perimeter anticlockwise, including sloping heads.
    d=q-p
    out=right(p,q)
    n=max(1,round(d.length/1.2192))
    gap=min(.007/d.length,.01)
    for j in range(n):
        l=j/n+gap
        r=(j+1)/n-gap
        a=mix(p,q,l)-out*back
        b=mix(p,q,r)-out*back
        pa=zed(a,mix(h0,h1,l))
        pb=zed(b,mix(h0,h1,r))
        qa=zed(a,mix(z0,z1,l))
        qb=zed(b,mix(z0,z1,r))
        k="tarana" if j%7 else "pebble"
        loft(s,k,[[u,v,v-out*thick,u-out*thick] for u,v in [(pa,pb),(qa,qb)]],True,False,True)
    # Continuous dark backing behind the joints.
    a=p-out*(thick+back-.01)
    b=q-out*(thick+back-.01)
    faceup(s,"shadow",[zed(a,h0),zed(b,h1),zed(b,z1),zed(a,z0)],out)
def cladding(s,p,q,low,top,depth=.219,back=0.):
    edgewall(s,p,q,low,low,top,top,depth,back)
def lights(s,p,q,low,top,recess=.219,k="float",pitch=1.335,doors=False):
    v=(q-p)
    out=right(p,q)
    u=v.normalized()
    n=max(1,round(v.length/pitch))
    p=p-out*recess
    q=q-out*recess
    strip(s,"mouth",p,q,low,top,.079,.186)
    for i in range(n):
        a=mix(p,q,i/n)
        b=mix(p,q,(i+1)/n)
        strip(s,k,a,b,low+.034,top-.022,.048,.043,.011)
        strip(s,"mullion",a-u*.041,a+u*.041,low,top,.164,-.023,.006)
        strip(s,"patina",a-u*.019,a+u*.019,low+.023,top-.028,.023,-.042)
        if doors:
            z=low+1.066
            x=mix(a,b,.17 if i%2 else .83)
            beam(s,"brass-trim",zed(x,z-.342)+out*.095,zed(x,z+.342)+out*.095,.032)
            for h in (z-.279,z+.279):
                rod(s,"gold",zed(x,h),zed(x,h)+out*.114,.021,8)
            for f in span(.02,.98,12):
                y=mix(a,b,f)
                strip(s,"paving",y-.023*u,y+.023*u,low+1.21,low+1.249,.014,.022)
    for z in ([low+.048,top-.049]+([low+2.29] if doors and top>low+2.4 else [])):
        strip(s,"patina",p,q,z-.043,z+.043,.184,-.05,.007)
    strip(s,"mullion",q-u*.041,q+u*.041,low,top,.164,-.023)

# East and west façades step back independently below the fanlights.
def harbour(h,t,back=0.):
    if h==0:
        x=mix(-61.93,-9.32,t)
        y=185.0856-(x+19.84)**2*.00662
    else:
        x=mix(12.67,53.75,t)
        y=176.57-(x-23.67)**2*.00817
    return pt(x,y-back)
def sillheight(h):
    return 17.259 if h==0 else 15.948
def stepback(h):
    return 4.942 if h==0 else 3.311
def quaydoor(h,t):
    return harbour(h,t,stepback(h))

# Assembly: vaults
def vaults(root):
    palette()
    finishes.update({"tile-bed":("c6bca9",.027,.75)})
    for h in range(3):
        for i in range(len(FEET[h])+(2 if h!=2 else 0)):
            f=mainfan(h,i) if i<len(FEET[h]) else sill(h,i-3)
            r=skin()
            n=len(cuts(f))-1
            ts=circle(0.,1.,n*5)
            b=[seat(f,t) for t in ts]
            a=[endat(f,t) for t in ts]
            panel(r,"tile-bed",[[point(f,t,mix(l,k,w),R-.018) for t,l,k in zip(ts,b,a)] for w in circle(0.,1.,96)])
            panel(r,"cement",[[point(f,t,mix(l,k,w),R-.314) for t,l,k in zip(ts,b,a)] for w in circle(1.,0.,64)])
            row=[point(f,t,endat(f,t),R) for t in ts]
            # Keystone box and flashing. The actual ridge is a small circle.
            for x1,x2,d,k in ((0,.29,.007,"fins"),(.29,.47,.015,"unglazed"),(.47,KEEL,.004,"unglazed")):
                panel(r,k,[[pt(x,p.y,p.z-d) for p in row] for x in (x1,x2)])
            for x in (0.,.457):
                tube(r,"frit",[pt(x,p.y,p.z-.024) for p in row],.017,7)
            panel(r,"fins",[[pt(x,p.y,p.z-2.59) for p in row] for x in (KEEL,0)])
            panel(r,"cement",[[pt(KEEL,p.y,p.z-z) for p in row] for z in (2.59,.007)])
            for j in range(n+1):
                t=j/n
                w=point(f,t,endat(f,t))
                beam(r,"frit",pt(0,w.y,w.z-2.589),pt(KEEL,w.y,w.z-2.589),.018,.014)
                if 0<j<n:
                    for x in (.184,.437):
                        for y in (-.137,.137):
                            drum(r,"shadow",.037,w.z-2.599,w.z-2.586,9,pt(x,w.y+y))
            # Finish the extremities, the ridge cheeks and the toes.
            for end in (0,1):
                k=1 if end else -1
                p=point(f,end,endat(f,end))
                rect(r,"cement",0,p.y-.028,p.z-2.59,KEEL,p.y+.028,p.z-.011)
                beam(r,"flashing",pt(0,p.y,p.z-.052),p-Z*.052,.067,.1)
                dim=circle(0.,1.,96)
                if end==0:dim=dim[::-1]
                rows=[]
                for w in dim:
                    m=mix(seat(f,end),endat(f,end),w)
                    q=point(f,end,m)
                    h2=.89+1.72*w
                    v=pt(KEEL,q.y,q.z-2.58)
                    u=point(f,end,m,R-h2)
                    rows.append([q,mix(u,v,w**18)])
                outside=k*Y+.15*X
                trim(r,"fins",[[l[j] for l in rows] for j in (0,1)],outside)
                tube(r,"chrome",[l[0]-Z*.025 for l in rows],.021,8)
                tube(r,"cement",[l[1] for l in rows],.053,9)
                for layer,th in ((.175,.018),(.237,.034),(.831,.025)):
                    tube(r,"frit" if layer>.2 else "flashing",[mix(l[0],l[1],layer)+k*Y*.009 for l in rows],th,7)
                count=max(3,round((endat(f,end)-seat(f,end))/4.572))
                for u in circle(0,1,count)[1:-1]:
                    j=round(u*96)
                    p,q=rows[j]
                    rod(r,"frit",p-Z*.035,q,.014,7)
                    for d in (.31,.69):
                        x=mix(p,q,d)
                        rod(r,"cement",x,x+k*Y*.037,.061,9)
                        rod(r,"zinc",x+k*Y*.034,x+k*Y*.047,.024,8)
            foot=[point(f,t,m) for t,m in zip(ts,b)]
            inner=[p-X*1.41 for p in foot]
            z0=lip(f,.5,0).z
            plane(r,"fins",[zed(p,z0-.22) for p in foot],[p+Z*.165 for p in foot])
            plane(r,"cement",inner,foot)
            for j,t in enumerate(cuts(f)):
                x=lip(f,t,.019)
                for d in (.13,.31):
                    v=x+Z*d-X*.02
                    rod(r,"shadow",v-X*.15,v,.078,11)
                    rod(r,"cement",v,v+X*.023,.039,9)
            pair(r,"main-shell" if i<4 else "louvre-shell",root,h,fan_index=i+1)

# Assembly: rafters
def endcut(f,t,d):
    o,p,_,_,_,_=f
    g=geo(f,t)
    return R*(atan2(g.x,p.x)+acos((KEEL+.076-o.x)/((R-d)*hypot(p.x,g.x))))
def fork(s,f,l,r):
    mid=(l+r)*.5
    q0=seat(f,mid)
    q1=endat(f,mid)
    joints=[q0]+[f[5]+4.572*j for j in range(1,16) if q0+.84<f[5]+4.572*j<q1-1.13]+[q1]
    for j,(b,e) in enumerate(zip(joints,joints[1:])):
        profile=[]
        for m in circle(b+.006,e-.006,5):
            v=(m-q0)/(q1-q0)
            width=R*sin(m/R)*(r-l)*f[4]
            web=min(.344,.172/width)
            a=max(.027,min(.83,1-2*.197/width))
            d=.96+1.56*v
            throat=d-.35-.217*v
            gap=min(throat-.15,.329+.87*max(0,width-.755))
            # Flanges, two webs and the deep central keel of each Y.
            path=[(-.986,.284),(-a,.284),(-a,.322),(0,gap),(a,.322),(a,.284),(.986,.284),
                  (.986,.49),(web,throat),(web,d-.065),(.78*web,d),(-.78*web,d),
                  (-web,d-.065),(-web,throat),(-.986,.49)]
            vtx=[]
            for du,depth in path:
                t=mix(l,r,.5*(1+du))
                k=mix(seat(f,t),endcut(f,t,depth),v)
                vtx.append(point(f,t,k,R-depth))
            profile.append(vtx)
        loft(s,"fins" if j%4!=2 else "cream",profile,True,False,True)
        if j>0:
            tube(s,"cement",profile[0][8:14],.012,6)
        if j<2:
            a,b=profile[2][10],profile[2][11]
            for t in (.24,.76):
                p=mix(a,b,t)
                q=p-(p-f[0]).normalized()*.011
                rod(s,"shadow",p,q,.029,8)
    return len(joints)-1

def rafters(root):
    palette()
    finishes.update({"cream":("dfd7c5",.024,.61)})
    for h in range(3):
        for i in range(len(FEET[h])+(2 if h!=2 else 0)):
            f=mainfan(h,i) if i<len(FEET[h]) else sill(h,i-3)
            s=skin()
            segs=0
            edge=cuts(f)
            for l,r in zip(edge,edge[1:]):
                segs+=fork(s,f,l,r)
            pair(s,"fan-ribs",root,h,fan_index=i+1,ribs=(len(edge)-1)*2,precast=segs*2)

# Assembly: gussets
def sideface(s,params,left,right):
    a,b,c,o=params
    N=64
    us=circle(0.,1.,24)
    vs=circle(0.,1.,N)
    rows=[]
    for depth,k in ((.016,"hoganas"),(.364,"cement")):
        grid=[[skinpoint(a,b,c,o,t,w,depth) for t in us] for w in vs[:-1]]+[[c-depth*(c-o).normalized()]]
        panel(s,k,grid if depth<.1 else grid[::-1])
        rows.append(grid)
    plane(s,"fins",rows[1][0],rows[0][0])
    for t,pp in ((0,left),(1,right)):
        edge=[skinpoint(a,b,c,o,t,w) for w in vs]
        inner=[skinpoint(a,b,c,o,t,w,.73) for w in vs]
        # Ruled patch between a small circle of D and a meridian of A or C.
        if pp:
            trim(s,"unglazed",[edge[:-1],pp[:-1]],X+Z)
            trim(s,"cement",[inner,[p-Z*.86 for p in pp]],-X-Z)
        else:
            trim(s,"fins",[edge,inner],Y*(2*t-1))
        tube(s,"frit",edge,.039,8)
        tube(s,"fins",inner,.114,9)
    for t in us:
        if round(t*24)%6==0:
            tube(s,"fins",[skinpoint(a,b,c,o,t,v,.418) for v in vs],.095,8)
    # Precast transverse members. Retain the V of the side-shell tiles.
    n=max(4,round((c-(a+b)*.5).length/2.286))
    for j in range(n):
        v=j/n
        path=[skinpoint(a,b,c,o,u,v,.43) for u in us]
        trace(s,"fins",path,.212,.222)
        path=[skinpoint(a,b,c,o,u,v,.007) for u in us]
        tube(s,"frit",path,.022,7)
    tube(s,"zinc",rows[0][0],.067,9)

def sideglass(s,h,i,pp,l,r,a,b):
    # These raked sides sit above individual stepped terraces.
    floor1=FEET[h][i][-1]
    floor2=FEET[h][i+1][-1]
    top=liprow(l,1,10,0,a)+[along(pp,z) for z in circle(0,1,32)[1:-1]]+liprow(r,0,10,b,0)
    bottom=[]
    for p in top:
        w=max(0,min(1,(p.y-top[0].y)/(top[-1].y-top[0].y)))
        lower=mix(floor1,floor2,w)
        bottom.append(zed(p,lower-.065)+X*min(.99,.19*(p.z-lower)))
    for w in (0.,.57,.974):
        d=.57 if w==0 else (.974 if w<.9 else 1.)
        row=[mix(x,y,w) for x,y in zip(bottom,top)]
        last=[mix(x,y,d) for x,y in zip(bottom,top)]
        plane(s,"float" if d<1 else "patina",row,last)
        tube(s,"mullion",row,.064,8)
    for j,(x,y) in enumerate(zip(bottom,top)):
        if j%3==2 or j==10:
            beam(s,"patina",x,y,.061,.102)
            beam(s,"ebony",x-X*.19,y-X*.19,.036,.36)
    trace(s,"gold",top,.064,.078)
    for d in (0.,.54):
        band=[p-Z*(.75+d)-X*.16 for p in bottom]
        trace(s,"stone",band,.36,.59)
    # Close the shoulders back into the granite wall rather than to grade.
    plane(s,"shadow",[p-X*.51-Z*1.62 for p in bottom],bottom)

def bronze(s,l,r):
    # Metal screen between the arched sill and the trailing edge of the
    # preceding fan, above the short two-rib louvre shell.
    aa=liprow(l,1,48,0,1,.32)
    bb=liprow(r,0,48,0,1,.009)
    A=[p+Y*.24 for p in aa]
    B=[p+Z*.068-Y*.039 for p in bb]
    grid=[[mix(a,b,t) for a,b in zip(A,B)] for t in circle(0,1,8)]
    trim(s,"fins-blue",grid,X+Y)
    for path in (A,B):
        trace(s,"mullion",path,.18,.18)
    for j,(a,b) in enumerate(zip(A,B)):
        beam(s,"marine" if j%3 else "patina",a,b,.134,.208)
        rod(s,"teal",a+Y*.081,b+Y*.081,.033,6)
        if not j%4:
            beam(s,"cocoa",a-Y*.2,b-Y*.2,.16,.26)
    for path in grid[1:-1]:
        tube(s,"gold",path,.023,6)
    for k in range(2):
        path=aa if not k else bb
        plane(s,"mullion",path,A if not k else B)
    for p in grid[::2]:
        a=p[-1]
        b=pt(0,a.y,a.z)
        beam(s,"patina",a,b,.124)
    plane(s,"mullion",[p[-1] for p in grid],[pt(0,p[-1].y,p[-1].z) for p in grid])

def gussets(root):
    palette()
    for h in range(3):
        for i in range(len(FEET[h])-1):
            pp,c,l,r,a,b=splitrange(h,i)
            sides=sideset(h,i)
            for j,params in enumerate(sides):
                s=skin()
                sideface(s,params,liprow(l,1,64,a) if j==0 else None,liprow(r,0,64,b) if j==len(sides)-1 else None)
                pair(s,"side-shell",root,h)
            glass=skin()
            sideglass(glass,h,i,pp,l,r,a,b)
            pair(glass,"side-light",root,h)
            if i==0:continue
            s=skin()
            bronze(s,mainfan(h,i),l)
            pair(s,"louvre-wall",root,h)

# Assembly: foyers
def walltop(f,t,u):
    p=lip(f,t,u,R-(.65+1.78*u))
    return pt(p.x+.62*u,p.y,p.z+.17)
def terminals(h,tail):
    i=len(FEET[h])-1 if tail else 0
    f=mainfan(h,i)
    if h==2:t=.878 if tail else .194
    else:t=(1-2/len(cuts(f))) if tail else 4/len(cuts(f))
    # Set out equal angular divisions around the mullion origin.
    m=walltop(f,t,1)
    n=walltop(f,t,(.304 if h==2 else .271) if tail or h==2 else 0.)
    direction=1 if tail else -1
    centre_y=n.y-direction*(12.56 if h==0 else 10.95 if h==1 else 7.6)
    theta=atan2(n.x,abs(n.y-centre_y))
    count=((17,14,11) if tail else (11,9,11))[h]
    result=[]
    for k in range(count+1):
        a=k*theta/count
        lo,hi=0.,1.
        for j in range(15):
            u=(lo+hi)*.5
            p=walltop(f,t,u)
            if atan2(p.x,abs(p.y-centre_y))<a:hi=u
            else:lo=u
        result.append(pt(0,m.y,m.z) if k==0 else p)
    return f,t,centre_y,result

def mullions(s,strip,k,g):
    # Every glazed cell has straight edges, never a continuous bent light.
    for j,(a,b) in enumerate(zip(strip,strip[1:])):
        div=max(1,round((a[0]-b[0]).length/2.13))
        for v in range(div):
            lo=[mix(q,r,v/div) for q,r in zip(a,b)]
            hi=[mix(q,r,(v+1)/div) for q,r in zip(a,b)]
            for l in range(len(a)-1):
                faceup(s,g,
                       [lo[l],lo[l+1],hi[l+1],hi[l]],Y*k+Z*(.29 if j else 0))
            if v>0:
                trace(s,"patina",lo,.027,.043)
        trace(s,"gold" if j else "patina",b,.081,.094)
        for index,(p,q) in enumerate(zip(a,b)):
            if index==0 and j==0:
                for x,y in zip(circle(0.,1.,14),circle(0.,1.,14)[1:]):
                    beam(s,"gold",mix(p,q,x)-X*.07,mix(p,q,y)+X*.07,.02)
            beam(s,"mullion",p-Y*k*.094,q-Y*k*.094,.083,.18,X)
            beam(s,"brass-trim" if j else "patina",p+Y*k*.029,q+Y*k*.029,.057,.076,X)
            if j>=1:
                for u in (.27,.73):
                    rod(s,"gold",mix(p,q,u),mix(p,q,u)+Y*k*.046,.039,8)

def ribwall(s,top,middle,elbow,sill,base,sign,restaurant):
    # Interior components are limited to the parts visible through glass:
    # steel hangers, plywood fluting, shaded return, parapet, pendants.
    dr=Y*sign
    gap=.987 if restaurant else 1.747
    for i in range(len(top)-1):
        p,q=top[i:i+2]
        a,b=middle[i:i+2]
        c,d=elbow[i:i+2]
        m,n=sill[i:i+2]
        if p.z-base>5:
            low=zed(mix(p,q,.5),base+2.32)-dr*(gap+1.171)
            hi=mix(p,q,.5)-Z*.87-dr*gap
            beam(s,"cocoa",low,hi,.137,.486,X)
        back=dr*(gap+1.914)
        for r,t in zip(circle(0,1,6),circle(0,1,6)[1:]):
            x=mix(p,q,r)-back
            y=mix(p,q,t)-back
            k="bush" if i%4 else "cocoa"
            faceup(s,k,[x,y,zed(y,base+.334),zed(x,base+.334)],dr)
            beam(s,"gold",x+dr*.032,zed(x,base+.23)+dr*.032,.026,.048)
        faceup(s,"ebony",[zed(m,base),zed(n,base),zed(q-back,base),zed(p-back,base)])
        # Pairs of discrete rods carry the splayed bays and diagonal ties.
        if i:
            A=a-dr*.179
            B=b-dr*.179
            C=c-dr*.278
            D=d-dr*.278
            for e,f in ((A,D),(B,C)):
                rod(s,"brass-trim",e,f,.016,7)
            for e,f in ((A,C),(A,zed(A,base-.061)),(C,m-dr*.181)):
                beam(s,"patina",e,f,.057,.079)
            v=mix(a,c,.358)
            for z in (.29,.69):
                e=mix(v,b,z)
                rod(s,"anodised",e-dr*.077,e+dr*.019,.026,8)
        if i>0 and i%3==0:
            h=min(base+(3.273 if restaurant else 5.613),a.z-.533)
            w=zed(mix(a,b,.5),h)-dr*(gap+.267)
            rod(s,"patina",w,zed(w,min(p.z,q.z)-.6),.012,7)
            # Bronze pendant cage with an opal globe.
            r=.174 if restaurant else .296
            oval(s,"opal",w,(r*.82,r*.82,r*.92),12,8)
            for theta in circle(0,tau,8)[:-1]:
                tube(s,"brass-trim",[w+Z*r*cos(a0)+(X*cos(theta)+Y*sin(theta))*r*sin(a0) for a0 in circle(0,pi,10)],.008,6)
        if i%2==0:
            l=zed(a,base+(1.101 if restaurant else 1.318))-dr*.74
            r=zed(b,base+(1.101 if restaurant else 1.318))-dr*.74
            for offset in (0,.47,.96):
                beam(s,"brass-trim",l-Z*offset,r-Z*offset,.054)
            rod(s,"gold",l,zed(l,base),.036,9)
def lantern(s,h,tail):
    f,t,oy,top=terminals(h,tail)
    sign=1. if tail else -1.
    count=len(top)-1
    cone=tail or h==2
    if cone:
        if h==0:base,z1,z2,z3,z4=18.59,29.16,22.18,20.98,18.59
        elif h==1:base,z1,z2,z3,z4=17.28,26.55,20.77,19.81,17.28
        elif tail:base,z1,z2,z3,z4=12.8,17.99,15.12,14.67,12.8
        else:base,z1,z2,z3,z4=9.14,17.02,12.86,12.52,9.14
        low=FEET[h][len(FEET[h])-1 if tail else 0][-1]
        middle=[]
        bend=[]
        ledge=[]
        bottom=[]
        for j,p in enumerate(top):
            t0=j/count
            t1=t0
            z=min(p.z-.015,z1-(z1-low-3.81)*t1**1.64)
            A=zed(p,z)
            M=pt(0,oy,z)
            dr=(A-M).normalized()
            radius=(A-M).length
            end=radius+((7.29,6.82,4.07)[h]+(.43 if tail else -.22)*t0)
            front=dr*end
            w=(1-t0)**.48
            zlo=min(z-0.04,z3+1.12*t0**3)
            b=zed(mix(A,M+front,.63),min(z-.02,z2+(1-w)*1.2))
            c=zed(M+front,zlo)
            d=zed(M+front*.91,min(zlo-.1,z4))
            middle.append(A)
            bend.append(b)
            ledge.append(c)
            bottom.append(d)
        mullions(s,[top,middle,bend,ledge,bottom],sign,"amber" if h==2 else "smoke")
        trace(s,"patina",ledge,.29,.31)
        tube(s,"gold",ledge,.171,10)
        ribwall(s,top,middle,bend,bottom,base,sign,h==2)
        for j in range(1,count-1,4):
            q=bottom[j+1]-Y*sign*1.48-Z*1.29
            for k in (j,j+2):
                p=ledge[k]-Y*sign*.51
                beam(s,"patina",p,q,.18,.26)
                rod(s,"anodised",p,q,.045,9)
        for j in range(1,count,2):
            beam(s,"gold",ledge[j]-Y*sign*.18,zed(bend[j],z4-.14),.075)
        rim=bottom
        for z in (base-.31,base-1.35):
            path=[zed(p,z) for p in rim]
            trace(s,"pebble",path,.23,.081)
        rimface=[zed(p,base-1.33) for p in rim]
        plane(s,"tarana",rimface,rim)
        # A concealed lobby bulkhead and the return to the side stairs.
        backY=top[-1].y-sign*.28
        endwall=[top[-1],middle[-1],bend[-1],ledge[-1],bottom[-1]]
        # The flared margin returns to the concrete pedestal.
        jamb=walltop(f,t,.001)
        angular=[top[-1],mix(top[-1],jamb,.49),mix(top[-1],jamb,.76),mix(top[-1],jamb,.88),jamb]
        trim(s,"smoke",[endwall,angular],X)
        for a,b in zip(endwall[1:],angular[1:]):beam(s,"gold",a,b,.071)
        trace(s,"patina",endwall,.121,.094)
        trace(s,"patina",angular,.11,.126)
        bulk=[pt(0,backY,base-.19),pt(0,backY,z1),pt(top[-1].x,backY,base)]
        faceup(s,"bush",bulk,Y*sign)
        return
    # A1 and B1, the tall, almost vertical curtain walls.
    bottom=[zed(p,POD-.12) for p in top]
    mullions(s,[top,bottom],sign,"smoke")
    for i in range(1,count):
        a=top[i]
        b=bottom[i]
        beam(s,"mullion",a+Y*.21,b+Y*.21,.098,.38)
    for j in range(6):
        row=[mix(a,b,.14+.153*j)+Y*.44 for a,b in zip(top,bottom)]
        trace(s,"gold",row,.032,.057)
    trace(s,"patina",bottom,.21,.28)
    # Concealed concave spandrel behind the glass and entry floor.
    for a,b,p,q in zip(top,top[1:],bottom,bottom[1:]):
        faceup(s,"mouth",[a+Y*2,b+Y*2,q+Y*2,p+Y*2],-Y)

def foyers(root):
    palette()
    paint("opal","ffe3af",.03,.37,1,1.873)
    paint("smoke","365266",.48,.128,.657)
    paint("amber","625043",.37,.153,.537)
    for h in range(3):
        for k in (0,1):
            s=skin()
            lantern(s,h,k)
            pair(s,"north-fanlight" if k else "southern-foyer",root,h)

# Assembly: lids
from mathutils import Matrix
# Set out on the great circle of each rib. The square runs diagonally and
# thirteen pitches run from one chevron to the next. Each precast lid has
# a matt cream perimeter with glossy off-white field tiles.
COURSE=2.275
OFFSET=.256
HALF=.12/sqrt(2)
HOP=COURSE/26

def halfplane(vertices,n,c):
    keep=[]
    a=vertices[-1]
    fa=a[0]*n[0]+a[1]*n[1]+a[2]*n[2]+c
    for b in vertices:
        fb=b[0]*n[0]+b[1]*n[1]+b[2]*n[2]+c
        if (fa>0)!=(fb>0):
            t=fa/(fa-fb)
            keep.append((mix(a[0],b[0],t),mix(a[1],b[1],t),mix(a[2],b[2],t)))
        if fb>0:keep.append(b)
        a=b
        fa=fb
    return keep

def onmer(x,m):
    t=m/R
    return x,sqrt((R*sin(t))**2-x*x),R*cos(t)

def leaf(poly):
    a,b,c=poly[0],poly[1],poly[-1]
    return abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))>.000063

def diamonds(j,k,stop):
    first=OFFSET+j*COURSE
    count=ceil((first+COURSE)*k*1.12/HOP)+1
    result=[]
    for col in range(-count,count+1):
        x=col*HOP
        start=first+abs(x)
        for n in range(13):
            m=start+(2*n+1)*HOP
            if abs(x)-HALF>k*(m+HALF):continue
            a=HALF if n!=0 else HALF-.006
            b=HALF if n!=12 else HALF-.006
            shape=[onmer(x,m-a),onmer(x+b,m),onmer(x,m+b),onmer(x-a,m)]
            margin=k*shape[0][1]-abs(x)
            cream=n==0 or margin<.095
            if margin<.119:
                shape=halfplane(shape,(-1,k,0),-.009)
                if len(shape)<3:continue
                shape=halfplane(shape,(1,k,0),-.009)
                if len(shape)<3:continue
            for vector,c in stop:
                shape=halfplane(shape,vector,c)
                if len(shape)<3:break
            if len(shape)>2 and leaf(shape):
                result.append(("unglazed" if cream else "snow",shape))
    return result

def zone(f,l,r):
    o,p,u,v,phi,pl=f
    d=geo(f,(l+r)/2)
    e=d.cross(p).normalized()
    k=sin(phi*(r-l)*.5)/cos(phi*(r-l)*.5)
    heel=point(f,.5,pl).z
    stop=[((e.x,d.x,p.x),o.x-KEEL-.012),((e.z,d.z,p.z),o.z-heel-.048)]
    start=min(seat(f,t) for t in (l,r,.5*(l+r)))
    end=max(endat(f,t) for t in (l,r,.5*(l+r)))
    lo=max(seat(f,t) for t in (l,r,.5*(l+r)))
    hi=min(endat(f,t) for t in (l,r,.5*(l+r)))
    return (e,d,p),k,stop,range(floor((start-1.2-OFFSET)/COURSE),ceil((end+.05-OFFSET)/COURSE)),lo+.2,hi-2.83

def tile(s,k,poly,bevel):
    # Backs meet the shared grout bed. Flat glazed fields have a small
    # relief edge. Only borders need a return on bespoke cut pieces.
    if not bevel:
        solid(s,k,poly)
        return
    n=len(poly)
    c=pt(0,0)
    for p in poly:c+=Vector(p)
    c/=n
    rim=[(c+(Vector(p)-c)*1.005)*.999686 for p in poly]
    top=[c+(Vector(p)-c)*.986 for p in poly]
    loft(s,k,[rim,top],True,True)
    i=len(s["v"])
    face(s,k,list(range(i-n,i)))

def partset(js,k,stop,stock):
    s=skin()
    tiles=count=0
    for j in js:
        pieces=diamonds(j,k,stop)
        if not pieces:continue
        count+=1
        tiles+=len(pieces)
        for key,polygon in pieces:
            tile(s,key,polygon,stock or key=="unglazed")
    return s,count,tiles
def mount(parent,stock,key,axes,o,js,k,stop):
    if key not in stock:
        s,count,tiles=partset(js,k,stop,not stop)
        if not tiles:return 0,0
        obj=finish(s,"chevron",parent,o)
        stock[key]=obj
        obj["lids"]=count
        obj["tiles"]=tiles
    else:
        src=stock[key]
        obj=repeat(src,parent,o)
        obj["lids"]=src["lids"]
        obj["tiles"]=src["tiles"]
    obj.rotation_euler=Matrix(axes).transposed().to_euler()
    return obj["lids"],obj["tiles"]

def lids(root):
    palette()
    store={}
    N=T=0
    for h in range(3):
        parents=[]
        for sign in (1,-1):
            dest=node("tile-lids",root,datum(h),angle(h),group="ABC"[h])
            dest.scale.x=sign
            parents.append(dest)
        for i in range(len(FEET[h])+(2 if h<2 else 0)):
            f=mainfan(h,i) if i<len(FEET[h]) else sill(h,i-3)
            edge=cuts(f)
            for index,(l,r) in enumerate(zip(edge,edge[1:])):
                axes,k,stop,rng,lo,hi=zone(f,l,r)
                # Every ordinary fan has the same geometry from the pole.
                # Five-course cassettes share actual Blender mesh data.
                blocks={}
                custom=[]
                for j in rng:
                    b=OFFSET+j*COURSE
                    if lo<b and b+COURSE<hi and 0<index<len(edge)-2:
                        blocks.setdefault(j//5,[]).append(j)
                    else:
                        custom.append(j)
                for dest in parents:
                    for js in blocks.values():
                        n,t=mount(dest,store,tuple(js),axes,f[0],js,k,[])
                        N+=n
                        T+=t
                    n,t=mount(dest,store,("end",h,i,index),axes,f[0],custom,k,stop)
                    N+=n
                    T+=t
    print("Cladding",N,T)

# Assembly: infill
def scribe(poly,edge,k,positive):
    keep=[]
    a=poly[-1]
    fa=(a[edge]-k)*positive
    for b in poly:
        fb=(b[edge]-k)*positive
        if (fa>=0)!=(fb>=0):
            t=fa/(fa-fb)
            keep.append((mix(a[0],b[0],t),mix(a[1],b[1],t)))
        if fb>=0:keep.append(b)
        a,fa=b,fb
    return keep

def inlay(s,f):
    a,b,c,o=f
    n=((a+b+c)/3-o).normalized()
    u=perp(n,b-a)
    v=n.cross(u)
    hull=[((p-o).dot(u),(p-o).dot(v)) for p in (a,b,c)]
    if hull[2][1]<hull[0][1]:hull.reverse()
    count=0
    low=min(p[1] for p in hull)
    high=max(p[1] for p in hull)
    pitch=.1246
    for j in range(ceil((high-low)/pitch)):
        z=low+j*pitch+.003
        strip=scribe(hull,1,z,1)
        if len(strip)<3:continue
        strip=scribe(strip,1,z+.12,-1)
        if len(strip)<3:continue
        x1=min(x for x,y in strip)
        x2=max(x for x,y in strip)
        for i in range(floor(x1/pitch),ceil(x2/pitch)):
            x=i*pitch+.0023
            tile=scribe(strip,0,x,1)
            if len(tile)<3:continue
            tile=scribe(tile,0,x+.12,-1)
            if len(tile)<3:continue
            skinpts=[o+u*p+v*q+n*sqrt(R*R-p*p-q*q) for p,q in tile]
            if (skinpts[1]-skinpts[0]).cross(skinpts[-1]-skinpts[0]).length<.00035:continue
            border=j%18==0 or x<x1+.135 or x>x2-.21 or len(tile)>4
            solid(s,"unglazed" if border else "hoganas",skinpts)
            count+=1
    return count

def infill(root):
    palette()
    total=0
    for h in range(3):
        bridge=node("paired-wings",root,datum(h),angle(h))
        for i in range(len(FEET[h])-1):
            for params in sideset(h,i):
                s=skin()
                count=inlay(s,params)
                wing=finish(s,"flank-tiles",bridge,tiles=count)
                twin=repeat(wing,bridge,scale=(-1,1,1))
                twin["tiles"]=count
                total+=2*count
    print("Spherical spandrel pieces",total)

# Assembly: broadwalk
def foreshore():
    # The sea wall follows the CMP site plan. Crop south of the survey mark,
    # well behind the visitor in the street view.
    north=[(-75.04,187.9),(-74.34,190.35),(-72.23,191.56),(-66.7,191.56),
           (-66.7,189.76),(-56.9,189.76),(-56.9,192.04)]
    rim=curve([(-56.9,192.04),(-44,199.65),(-32,205.32),(-14,209.41),
               (2.4,210.81),(17.8,209),(29.6,205.5),(39.15,197.23),(43.24,191.28)],6)
    return [(-86.51,-16.31),(-86.51,48.36),(-85.11,50.18),(-81.21,50.18),
            (-80.67,47.3),(-75.04,47.3)]+north+rim[1:]+[(54.54,174.88),(58.19,174.88),
            (58.19,142.6),(50.76,123.32),(50.76,27.12),(53.11,27.12),(70.76,-16.31)]

def broadwalk(root):
    palette()
    finishes.update({"rise":("a88771",.04,.69),"tide":("575449",.07,.78),"stain":("796d56",.08,.71)})
    shore=foreshore()
    s=skin()
    prism(s,"rise",shore[::-1],0,G-.06)
    for a,b in zip(shore,shore[1:]):
        p=pt(*a)
        q=pt(*b)
        v=q-p
        out=pt(-v.y,v.x).normalized()
        n=max(1,round(v.length/1.829))
        for j in range(n):
            r=mix(p,q,j/n)+.006*v.normalized()
            t=mix(p,q,(j+1)/n)-.006*v.normalized()
            z=.58+.07*sin(j*.73+p.y)
            for h0,h1,k,th in ((0,z,"tide",.136),(z,z+.24,"stain",.127),
                       (z+.243,G-.23,"stone" if j%7 else "rise",.132),
                       (G-.214,G,"tarana",.235)):
                beam(s,k,r+Z*((h1+h0)/2),t+Z*((h1+h0)/2),th,h1-h0)
            if j%5==2:
                u=mix(r,t,.5)+Z*(G-.431)
                rod(s,"mullion",u,u+out*.121,.062,12)
        rod(s,"patina",p+Z*1.061,q+Z*1.061,.023,7)
    finish(s,"sea-wall",root)

    # The outline need not be convex. Clip only the boundary strip of each
    # paving row, leaving the grid uninterrupted across the main forecourt.
    a=skin()
    rows=ceil((210.81+16.31)/1.2192)
    for j in range(rows):
        y=-16.31+1.2192*j
        points=[]
        for (x1,y1),(x2,y2) in zip(shore,shore[1:]):
            if min(y1,y2)<=y+.6096<max(y1,y2):
                points.append(mix(x1,x2,(y+.6096-y1)/(y2-y1)))
        if len(points)<2:continue
        points.sort()
        for l,r in zip(points[::2],points[1::2]):
            left=-50+SLAB*ceil((l+50+1.29)/SLAB)
            right=-50+SLAB*floor((r+50-1.29)/SLAB)
            if right>left:
                pave(a,left,right,y,y+1.2192,G)
            for x0,x1 in ((l+.16,left),(right,r-.16)):
                if x1-x0<.067:continue
                # Slide cut slabs back into the true perimeter on both edges.
                low=y+.008
                high=y+1.212
                p=[]
                for yy in (low,high):
                    xx=[]
                    for (u,v),(w,z) in zip(shore,shore[1:]):
                        if min(v,z)<=yy<max(v,z):xx.append(mix(u,w,(yy-v)/(z-v)))
                    xx.sort()
                    if len(xx)<2:break
                    p.append((max(x0,xx[0]+.08),min(x1,xx[-1]-.08)))
                if len(p)==2 and min(b-a0 for a0,b in p)>.05:
                    prism(a,"tarana",[(p[0][0],low),(p[0][1],low),(p[1][1],high),(p[1][0],high)],G-.083,G-.001)
    # Narrow wedges along the curved shoreline use cut paving.
    for p,q in zip(shore[1:-1],shore[2:]):
        p0,q0=pt(*p),pt(*q)
        v=q0-p0
        if v.length<.05:continue
        outer=pt(-v.y,v.x).normalized()
        for w in (.108,.265):
            beam(a,"stone",p0+G*Z-outer*w-Z*.025,q0+G*Z-outer*w-Z*.025,.154,.049)
    finish(a,"broadwalk",root)
    # Historic bronze handrails and late wire infill.
    s=skin()
    path=[pt(x,y,G) for x,y in shore[5:]]
    inner=[]
    for j,p in enumerate(path):
        d=(path[min(len(path)-1,j+1)]-path[max(0,j-1)]).normalized()
        inner.append(p+.335*pt(d.y,-d.x))
    parapet(s,inner,1.082,True)
    finish(s,"bronze-rail",root)

# Assembly: concourse
def girder(depth,length):
    s=skin()
    rows=[]
    W=86/47
    # Fig.13, T through V and U back to T. Maintain the upper bearing
    # at the joints in the paving. Nominal folded wall thickness 178 mm.
    for y in circle(SOUTH+.121,LOWER,25)[:-1]+circle(LOWER,LOWER+length,56):
        if y<LOWER:
            u=(y-SOUTH)/(LOWER-SOUTH)
            z=mix(G-.34,BOX-.109,u)-.31*sin(pi*u)
            q=sin(pi*u)**1.08
            d=depth
        else:
            u=(y-LOWER)/length
            z=BOX-.109
            q=sin(pi*u)**1.34
            d=depth
        w=.879*W/2
        t=.178
        r=.103+q*.491
        p=.104+q*.069
        rows.append([(x,y,z-h) for x,h in
            [(-W*.497,0.),(-r,.031),(-p*.42,d-t),(.42*p,d-t),(r,.031),(W*.497,0.),
             (W*.497,.178),(min(w,r+.167),.183),(p+.072,d),(-p-.072,d),
             (-min(w,r+.167),.183),(-W*.497,.178)]])
    loft(s,"cement",rows,True,False,True)
    for u in (.131,.499,.877):
        y=mix(LOWER,LOWER+length,u)
        rect(s,"fins",-.124,y-.25,BOX-.15-depth,.124,y+.25,BOX-.11-depth,.014)
        for b in (-.07,.07):drum(s,"flashing",.022,BOX-.165-depth,BOX-.14-depth,9,pt(b,y))
    return s
def concourse(root):
    palette()
    W=86/47
    short=None
    full=None
    for j in range(47):
        x=-50+(j+.5)*W
        if j<26:
            if short is None:short=finish(girder(1.14,41.5),"short-fold",root,pt(x,0))
            else:repeat(short,root,pt(x,0))
        else:
            if full is None:full=finish(girder(1.37,50),"long-fold",root,pt(x,0))
            else:repeat(full,root,pt(x,0))
    s=skin()
    # The covered road passes from the west to the turning bay under the processional approach.
    rect(s,"tarmac",-65.21,21.16,G,35.91,39.86,G+.022)
    for x in span(-65,35.2,28):
        rect(s,"paving",x-.92,30.486,G+.022,x+.92,30.587,G+.025)
    for y in (21.603,39.41):
        rect(s,"drain",-64.97,y-.136,G+.025,35.85,y+.139,G+.035)
        for x in span(-64.96,35.8,845):
            rect(s,"zinc",x-.017,y-.11,G+.036,x+.017,y+.11,G+.055)
        rect(s,"tarana",-64.96,y-.08,G+.022,35.81,y+.04,G+.129)
    for k in (-1,1):
        y=30.5+8.28*k
        for x in span(-47,34,14):
            p=pt(x,y,G)
            drum(s,"zinc",.108,0,.818,16,p,.031)
            drum(s,"anodised",.109,.604,.674,16,p)
            ring(s,"flashing",.113,.024,.016,14,7,p)
    for x in span(-47,36,10):
        for y in (21.3,30.5,39.8):
            p=pt(x,y,7.298)
            box(s,"mullion",p,(2.35,.177,.086),bevel=.027)
            box(s,"led",p-Z*.048,(2.13,.122,.034),bevel=.014)
            for d in (-1,1):
                rod(s,"zinc",p+X*d,p+X*d+Z*1.457,.014,7)
    # Structural boxes behind the vehicle concourse.
    rect(s,"cement",-49.9,56.835,G,-2.429,58.255,BOX-.074)
    rect(s,"cement",-2.422,65.45,G,36.17,66.77,BOX-.071)
    for x,y,x0,y0 in ((-50,56.15,-2.427,56.8),(-2.422,64.73,36,65.461)):
        rect(s,"patina",x,y,G,x0,y0,G+3.36)
        for u in span(x,x0,round((x0-x)/1.34)):
            box(s,"float",pt(u,y-.054,5.35),(1.289,.071,3.19),bevel=.023)
            box(s,"gold",pt(u-.639,y-.085,5.27),(.059,.092,3.335))
    for a in (-50,36):
        for j in range(12):
            u,v=j/12,(j+1)/12
            p=pt(a,mix(SOUTH,LOWER,u),mix(G-.21,BOX-.18,u))
            q=pt(a,mix(SOUTH,LOWER,v),mix(G-.21,BOX-.18,v))
            beam(s,"tarana",p,q,.158,.67)
        beam(s,"stone",pt(a,LOWER,BOX-.35),pt(a,LOWER+41.5,BOX-.35),.142,.648)
    # Screen off the wedge below the steps, right up to the carriageway.
    for x in span(-50,36,47):
        rect(s,"tarana",x-.91,16.198,G-.03,x+.91,16.29,BOX-.198)
        rect(s,"cocoa",x-.564,16.282,G+.54,x+.545,16.416,G+2.48)
        for h in (G+.597,G+2.38):
            rect(s,"gold",x-.473,16.414,h,x+.472,16.441,h+.03)
    profile=[pt(0,SOUTH,G-.061),pt(0,LOWER,G-.067),pt(0,LOWER,BOX-.136)]
    for a in (-50.017,35.842):
        loft(s,"pebble",[[pt(x,p.y,p.z) for p in profile] for x in (a,a+.175)],True,False,True)
    finish(s,"covered-concourse",root)

# Assembly: approach
# Shared stroke construction with the Eiffel study, scaled to the metalwork.
LETTER={
    "A":"00294960 1454","B":"0009495867554505 45546362514000",
    "C":"68591908070211205061","D":"000939586762413000",
    "E":"69090060 0555","F":"690900 0555","G":"685919080702112050616434",
    "H":"0009 6960 0565","I":"0900","J":"196962512001",
    "K":"0900 0369 2560","L":"090060","M":"0009346960",
    "N":"00096069","O":"19596867626150100102070819",
    "P":"0009495867554404","Q":"19596867626150100102070819 3260",
    "R":"0009495867554404 3460","S":"685919080715546362511001",
    "T":"0969 3930","U":"09021120506169","V":"093069","W":"0910345069",
    "X":"0069 0960","Y":"093469 3430","Z":"09690060","-":"0454","_":""}
LETTER.update({"1":"183930 1060","9":"00205068691908051464",
               "5":"690905455463625100","0":"19596861605010010919",
               ".":"2030"})
def inscription(s,k,word,p,u,v,f):
    start=p-u*((len(word)*8.6-2.6)*f*.5)
    for j,c in enumerate(word):
        for g in LETTER[c].split():
            trace(s,k,[start+u*((int(x)+j*8.6+(3 if c=="I" else 0))*f)+v*int(y)*f
                       for x,y in zip(g[::2],g[1::2])],f*1.21,f*.87)
def approach(root):
    palette()
    s=skin()
    # Sequence inferred from the low-angle photograph of the stairs.
    flight(s,-50,36,SOUTH,LOWER,G,BOX,42,(6,24))
    finish(s,"monumental-steps",root,risers=42)
    s=skin()
    datum_height=G+(BOX-G)/14
    # The centre cross is the datum. Short form of the commemorative text,
    # with the name and date legible when viewed from the south.
    P=pt(0,0,datum_height+.004)
    drum(s,"gold",.137,-.006,0,108,P,.002)
    drum(s,"patina",.134,0,.0007,108,P)
    ring(s,"gold",.135,0,.0018,96,6,P)
    beam(s,"ebony",P-X*.132+Z*.0008,P+X*.132+Z*.0008,.0014)
    for axis in (X,Y):
        beam(s,"mouth",P-axis*.026+Z*.001,P+axis*.026+Z*.001,.0032)
    for j,(word,f) in enumerate([("SYDNEY_OPERA_HOUSE",.00086),("J.J._CAHILL",.00083),
                                   ("PREMIER_OF_NEW_SOUTH_WALES",.000704),("MARCH_1959",.00096)]):
        inscription(s,"ebony",word,P-Y*(.051+.017*j)+Z*.00114,X,Y,f)
    finish(s,"survey-mark",root)
    s=skin()
    ground(s,-50,36,LOWER,44.64,BOX,1)
    ground(s,-1.8,36,44.64,50.14,BOX,1)
    ground(s,36,46,46,50.14,BOX,1)
    ground(s,-1.8,7.65,50.14,60.09,BOX,2)
    rect(s,"cement",-1.8,60.09,BOX-.22,7.65,65.5,BOX-.1)
    pave(s,-1.8,7.65,60.09,65.52,BOX)
    # Eastern return beside the vehicular approach.
    flight(s,36,46,29,46,G,BOX,42,(6,24))
    heightwalk(s,36,46,29,46,G,BOX)
    profile=[pt(0,y,z) for y,z in [(29,G-.208),(46,G-.208),(46,BOX-.154)]]
    for a,b in ((36,36.218),(45.78,46)):
        loft(s,"pebble",[[pt(x,p.y,p.z) for p in profile] for x in (a,b)],True,False,True)
    for j in range(14):
        y=mix(29,46,j/14)
        z=mix(G,BOX,j/14)
        beam(s,"cement",pt(36,y,z-.31),pt(46,y,z-.31),1.318,.52)
    rect(s,"stone",35.88,16.75,G-1,36.04,46.001,BOX-.158)
    rect(s,"shadow",36,46,G,46,50.14,BOX-.071)
    rect(s,"tarana",36,45.843,G,46,46,BOX-.19)
    # Retain the two distinct runs up to the open promenade with a
    # recessed, level route to the box office in between.
    for a,b,y0,y1 in ((-50,-48.732,44.64,55.58),(-18.611,-1.8,44.64,55.58),(7.65,46,50.14,62.78)):
        flight(s,a,b,y0,y1,BOX,POD,24,(12,),1.41)
        if b-a>2.6:heightwalk(s,a,b,y0,y1,BOX,POD)
        else:parapet(s,[pt(a+.175,y0,BOX),pt(a+.175,y1,POD)])
        for j in (a,b-.154):
            loft(s,"stone",[[pt(x,y0,BOX-.154),pt(x,y1,BOX-.154),pt(x,y1,POD-.15)] for x in (j,j+.154)],True,False,True)
        for k in range(23):
            t=(k+.5)/23
            z=mix(BOX,POD,t)
            rect(s,"cement",a+.1,mix(y0,y1,k/23),BOX-.195,b-.1,mix(y0,y1,(k+1)/23),max(BOX-.17,z-.179))
    # Podium core inside the restaurant.
    ground(s,-48.732,-18.611,44.64,46.107,BOX)
    # The inclined apron inside the flanking stairs begins *behind* C1.
    # Hoist its northern edge onto the higher podium exactly under C2.
    loft(s,"pebble",[[pt(x,46.107,BOX-.168),pt(x,55.58,BOX-.168),
                     pt(x,55.58,POD),pt(x,46.107,BOX)]
                     for x in (-48.732,-18.611)],True,False,True)
    for a in (-1.8,7.65):
        rect(s,"tarana",a-.121,55.58,BOX-.02,a+.121,65.75,POD)
    ground(s,-50,-1.8,55.58,67.57,POD,1)
    ground(s,7.65,46,62.78,67.57,POD,1)
    ground(s,-1.8,7.65,60.09,67.57,POD,1)
    for x,y0,y1,z in ((-50,LOWER,44.64,BOX),(36,LOWER,45.99,BOX),(46,46.,50.14,BOX),
                        (-50,55.58,109.83,POD),(46,62.78,118.3,POD)):
        a=x+(.167 if x<0 else -.164)
        parapet(s,[pt(a,y0,z),pt(a,y1,z)])
    heightwalk(s,-49.97,35.98,SOUTH,LOWER,G,BOX)
    finish(s,"terrace-stairs",root)

# Assembly: galleries
def westwall(s):
    p=pt(-50,55.58)
    q=pt(-50,44.64)
    edgewall(s,p,q,G,G,POD,BOX)
    cladding(s,q,pt(-50,40.89),G,BOX)
    cladding(s,pt(-50,40.89),pt(-50,LOWER),BOX-1.141,BOX-.105)
    cladding(s,pt(-50,16.75),pt(-50,16.43),G,BOX-.114)
    cladding(s,pt(-50,40.89),pt(-50,40.61),G,BOX-.158)
    strip(s,"mullion",pt(-50,40.89),pt(-50,LOWER),BOX-1.198,BOX-1.141,.35)
    # Modern large splayed reveals behind the 2006 western colonnade.
    cladding(s,pt(-50,111.62),p,10.371,POD)
    lights(s,pt(-50,111.62),p,9.374,10.371,.31,"float",1.18)
    cladding(s,pt(-50,111.62),p,7.76,9.374)
    cladding(s,pt(-50,65.47),p,G,7.76)
    cladding(s,pt(-50,111.62),pt(-50,108.1),G,7.76)
    spacing=(108.1-65.47)/9
    for j in range(9):
        y=65.47+spacing*j
        t=.36
        a=pt(-50,y+spacing)
        b=pt(-50,y)
        cladding(s,a,a-Y*t,G,7.76)
        cladding(s,b+Y*t,b,G,7.76)
        A=a-Y*(t+.624)+X*1.35
        B=b+Y*(t+.624)+X*1.35
        cladding(s,a-Y*t,A,G,7.76)
        cladding(s,B,b+Y*t,G,7.76)
        entrance=(j%3==1)
        if not entrance:
            cladding(s,b+Y*t,a-Y*t,G,G+.935,1.469,-1.4)
        lights(s,A,B,G if entrance else G+.933,7.524,.033,"float",1.24,entrance)
        strip(s,"gold",A,B,7.52,7.777,.17,-.027)
        if entrance:
            rect(s,"reveal",-50.008,y+t+.034,G,-48.42,y+spacing-t-.034,G+.019)
    rect(s,"cement",-54.469,65.33,7.278,-49.77,108.28,7.642)
    cladding(s,pt(-54.49,108.31),pt(-54.49,65.3),7.235,8.37)
    cladding(s,pt(-54.49,65.3),pt(-49.91,65.3),7.235,8.37)
    cladding(s,pt(-49.91,108.31),pt(-54.49,108.31),7.235,8.37)
    for y in circle(65.55,108.01,9):
        rect(s,"cement",-54.192,y-.17,G,-53.781,y+.17,7.28,.012)
        for x in (-54.227,-53.794):
            rect(s,"pebble",x,y-.164,G,x+.052,y+.164,7.273)
    for y in span(65.64,108.11,9):
        for x in (-50.59,-53.23):
            drum(s,"gold",.131,7.246,7.291,24,pt(x,y))
            drum(s,"led",.098,7.24,7.248,24,pt(x,y))
        for j in (-1,1):
            rect(s,"stone",-54.16,y+1.124*j-.53,7.624,-49.954,y+1.124*j+.53,7.682)
    for y in span(65.47,108.1,17):
        drum(s,"zinc",.077,G,G+.82,14,pt(-55.88,y),.019)
        drum(s,"anodised",.078,G+.633,G+.68,14,pt(-55.88,y))
def eastwall(s):
    # The two horizontal strips of the Utzon Room and the continuous
    # service windows, tucked behind deep granite-clad reveals.
    p=pt(46,46)
    q=pt(46,50.14)
    r=pt(46,62.78)
    t=pt(46,82.45)
    u=pt(46,118.85)
    cladding(s,p,q,G,BOX)
    edgewall(s,q,r,G,G,BOX,POD)
    cladding(s,r,t,G,5.58)
    lights(s,r,t,5.58,6.289,.36,"float",1.365)
    cladding(s,r,t,6.289,7.687)
    lights(s,r,t,7.687,10.46,.442,"float",1.287)
    cladding(s,r,t,10.46,POD)
    cladding(s,t,u,G,9.094)
    lights(s,t,u,9.094,10.462,.254)
    cladding(s,t,u,10.462,POD)
    for a,b,z in ((r,t,5.57),(r,t,7.68),(r,t,10.46),(t,u,9.09),(t,u,10.47)):
        strip(s,"pebble",a,b,z-.066,z+.066,.675,-.095)
    rect(s,"stone",35.88,46.03,G,45.8,65.67,BOX-.067)
    rect(s,"cement",36.041,50.14,BOX-.07,45.958,62.77,BOX+.001)
    strip(s,"patina",pt(35.86,45.91),pt(35.86,16.82),G,BOX-.336,.15,.015)
    for y in span(16.85,45.78,22):
        rect(s,"gold",35.691,y-.042,G,35.891,y+.042,BOX-.442)
def galleries(root):
    palette()
    s=skin()
    westwall(s)
    finish(s,"west-colonnade",root)
    s=skin()
    eastwall(s)
    finish(s,"utzon-room",root)
    s=skin()
    ground(s,-50,46,67.57,111.62,POD)
    ground(s,-32,46,111.62,118.85,POD)
    ground(s,-18,20,118.85,133.96,POD)
    rect(s,"mouth",-46.77,67.61,G,-.1,111.648,POD-.171)
    rect(s,"mouth",6.17,66.65,G,44.625,118.829,POD-.204)
    # Folded soffits flank the entry passage below the two long flights.
    for x1,x2,y in ((-49.82,-2.45,55.58),(-2.43,35.89,62.78)):
        rect(s,"cement",x1,y,BOX-.198,x2,67.57,BOX+.023)
    for x1,x2,y in ((-49.77,-20.88,43.761),(-20.79,-1.831,44.72),
                     (-1.752,7.57,60.04),(7.68,45.8,50.23)):
        strip(s,"gold",pt(x1,y),pt(x2,y),BOX-.17,BOX-.061,.062)
    finish(s,"plateau",root)
    s=skin()
    P=pt(-1.8,60.13)
    Q=pt(7.65,60.13)
    lights(s,P,Q,BOX,12.17,.22,"float",1.2,True)
    cladding(s,P,Q,12.17,12.707)
    for x in span(-1.6,7.51,7):
        drum(s,"led",.079,12.165,12.186,16,pt(x,60.137))
    rect(s,"patina",-1.81,59.95,12.065,7.66,60.31,12.191,.033)
    for a,b in ((pt(-1.71,55.95),pt(-1.71,60.11)),(pt(7.53,60.11),pt(7.53,55.86))):
        cladding(s,a,b,BOX,12.72,.25,-.053)
    for j in (-1,1):
        x=2.91+j*4.57
        beam(s,"tarana",pt(x,56.119,12.746),pt(x,60.02,12.746),.419,.108)
    parapet(s,[pt(-1.55,60.339,POD),pt(7.52,60.339,POD)])
    finish(s,"box-office",root)

# Assembly: waterfront
def ribbonrow(s,h,p,q):
    # Faceted cladding over continuous horizontal windows. The restaurant
    # end of the smaller hall has one mostly solid middle storey.
    z=sillheight(h)
    d=stepback(h)
    if h==0:
        levels=[(G,5.965,.126,1),(5.965,9.132,0.,0),(9.132,10.525,1.866,1),
                (10.525,13.212,1.615,0),(13.212,14.921,4.22,1),(14.921,z,d,0)]
    else:
        levels=[(G,5.949,1.348,1),(5.949,12.613,0.,0),(12.613,14.261,2.755,1),(14.261,z,d,0)]
    for j,(l,u,shift,glazed) in enumerate(levels):
        a=p-shift*Y
        b=q-shift*Y
        if glazed:
            lights(s,a,b,l,u,.089,"fins-blue",1.023,j==0)
            if j>0:
                strip(s,"gold",a,b,l,l+.074,.197,-.121)
        else:
            cladding(s,a,b,l,u,.32)
            strip(s,"stone",a,b,l,l+.108,.355,-.022)
            strip(s,"tarana",a,b,u-.121,u,.521,-.033)
        if j>0:
            lo=levels[j-1][2]
            k="shadow" if shift<lo else "pebble"
            m=[zed(x,l) for x in (p-Y*lo,q-Y*lo,b,a)]
            faceup(s,k,m,(-1 if shift<lo else 1)*Z)
        if j!=0:
            # Returns into the stepped end terraces.
            for m0,m1 in ((p,p+X*.19),(q,q-X*.19)):
                if abs(m0.x-harbour(h,0).x)<.01 or abs(m0.x-harbour(h,1).x)<.01:
                    p0=m0-shift*Y
                    p1=m0-Y*5.212
                    if m1.x<m0.x:cladding(s,p1,p0,l,u)
                    else:cladding(s,p0,p1,l,u)
    # The concealed floor extends under the bronze and glass folded plane.
    A=pt(-57.37,164.47) if h==0 else pt(11.48,161.74)
    B=pt(-7.69,164.47) if h==0 else pt(51.51,161.74)
    X0=harbour(h,0).x
    X1=harbour(h,1).x
    faceup(s,"pebble",[zed(p-Y*d,z),zed(q-Y*d,z),
                      zed(mix(A,B,(q.x-X0)/(X1-X0)),z),
                      zed(mix(A,B,(p.x-X0)/(X1-X0)),z)])
def waterfront(root):
    palette()
    for h in range(2):
        s=skin()
        n=44 if h==0 else 34
        path=[harbour(h,t) for t in circle(1.,0.,n)]
        for i,(p,q) in enumerate(zip(path,path[1:])):
            ribbonrow(s,h,p,q)
            if i%4==1:
                x=mix(p,q,.5)
                k=sillheight(h)
                for z,shift in ((5.946,.031),(k-.292,stepback(h))):
                    y=zed(x,z)-Y*shift
                    rod(s,"patina",y,y+Y*.123,.061,9)
                a=zed(x,5.799)+Y*.131
                drum(s,"mullion",.047,G,5.902,12,zed(a,0))
                ring(s,"patina",.075,G+.014,.013,12,6,zed(a,0))
        for p,q in zip(path,path[1:]):
            strip(s,"patina",p,q,5.872,5.978,.16,-.04)
            strip(s,"stone",p,q,5.963,6.265,.13,-.108)
        for t in (0.,1.):
            a=harbour(h,t)
            b=a-Y*5.68
            if t==1:a,b=b,a
            lights(s,a,b,G,5.966,.082)
        finish(s,"harbour-galleries",root,group="AB"[h])

# Assembly: plinths
def support(s,p,q,windows):
    # Left and right ends of paired cross-sections. The higher granite
    # sides follow the glass shoulders up to the next fan heel.
    for k in range(2):
        a=p[k]
        b=q[k]
        if k==0:a,b=b,a
        if not windows:
            edgewall(s,a,b,G,G,a.z,b.z)
            continue
        # Long recessed strip on the outer, low end of each side.
        cladding(s,a,b,G,9.187)
        lights(s,zed(a,0),zed(b,0),9.187,10.221,.319,"float",1.22)
        edgewall(s,a,b,10.221,10.221,a.z,b.z)
    for k in range(2):
        u=p[k]
        v=q[k]
        beam(s,"pebble",u-Z*.114,v-Z*.114,.277,.183)
    faceup(s,"pebble",[p[0],p[1],q[1],q[0]])
def plinths(root):
    palette()
    for h in range(2):
        s=skin()
        if h==0:
            dims=[(-50,-1.711,111.62,POD),(-50,-1.216,118.3,POD),
                  (-52.21,1.31,125.48,13.73),(-55.73,1.138,134.02,15.48),
                  (-56.83,1.011,137.37,15.54),(-56.97,.171,146.15,17.771),
                  (-57.09,-2.42,153.91,19.38),(-57.23,-5.13,157.73,19.42),
                  (-57.37,-7.69,164.47,17.261)]
        else:
            dims=[(6.11,46,118.85,POD),(5.736,46.65,126.78,POD),
                  (5.323,49.8,136.01,15.52),(5.31,51.29,139.07,15.54),
                  (5.835,51.721,145.17,17.391),(6.519,51.44,149.52,18.383),
                  (8.193,51.376,153.31,18.42),(11.48,51.51,161.74,15.95)]
        ps=[[pt(l,y,z),pt(r,y,z)] for l,r,y,z in dims]
        for i,(a,b) in enumerate(zip(ps,ps[1:])):
            support(s,a,b,i<3)
        P,Q=ps[-1]
        # Spandrels die into the recessed northern ribbon behind the glass.
        c=quaydoor(h,0)
        d=quaydoor(h,1)
        cladding(s,c,P,G,P.z)
        cladding(s,Q,d,G,Q.z)
        for a,b in ((P,c),(Q,d)):
            beam(s,"pebble",zed(a,a.z-.102),zed(b,a.z-.102),.163,.228)
        edgewall(s,ps[0][0],ps[0][1],G,G,POD-.215,POD-.215)
        finish(s,"wing-plinth",root,group="AB"[h])
        s=skin()
        # Socket blocks, concrete pads and stainless lugs, each set
        # directly on the local origin of the folded rib's end section.
        for i in (1,2,3):
            f=mainfan(h,i)
            n=len(cuts(f))-1
            path=[point(f,t,seat(f,t)) for t in circle(0,1,n*2)]
            z=path[0].z
            for p,q in zip(path,path[1:]):
                strip(s,"pebble",p+X*.16,q+X*.16,z-1.08,z-.115,2.036)
                strip(s,"shadow",p+X*.084,q+X*.084,z-.148,z-.084,1.775)
                strip(s,"cement",p+X*.12,q+X*.12,z-.099,z+.075,1.72)
            for p in path[1::2]:
                v=p+X*.125
                rod(s,"gold",v-Z*.052,v-X*.83-Z*.052,.029,8)
                drum(s,"zinc",.049,-.182,.117,8,v)
        pair(s,"shell-bearings",root,h)
    s=skin()
    # Between the two auditoria the open cleft widens towards Bennelong Point.
    # The centre passage below terminates at the bronze vehicle doors.
    flight(s,1.45,5.17,133.96,142.39,POD,UPPER,18,(9,))
    heightwalk(s,1.45,5.17,133.96,142.39,POD,UPPER)
    rect(s,"shadow",1.343,133.64,G,5.36,142.39,POD-.05)
    ground(s,1.073,5.485,142.39,147.94,UPPER,1)
    a=pt(5.45,147.92)
    b=pt(.95,147.92)
    strip(s,"mullion",a,b,G,7.81,.358)
    for x in span(.96,5.41,22):
        rect(s,"patina",x-.095,147.91,G,x+.095,147.972,7.755,.013)
        rect(s,"gold",x+.047,147.965,G,x+.067,148.003,7.616)
    cladding(s,a,b,7.79,13.828)
    lights(s,a,b,13.828,15.317,.312,"fins-blue")
    cladding(s,a,b,15.317,15.49)
    for x1,x2 in ((.161,1.472),(5.122,6.122)):
        rect(s,"stone",x1,134.01,G,x2,147.917,15.451)
    parapet(s,[pt(5.459,147.72,UPPER),pt(.931,147.72,UPPER)])
    finish(s,"central-passage",root)

# Assembly: seastairs
def hood(s,out,anchor,w,height):
    # Folded granite-clad hoods to the service doors.
    axis=Z.cross(out)
    lo=anchor+Z*.005
    P=lo+Z*height
    R=P+out*.07
    T=P+Z*.211-out*.114
    S=R-Z*.691+out*1.324
    foot=anchor+out*.121
    strip(s,"mouth",foot-axis*(w/2),foot+axis*(w/2),anchor.z,P.z,.42,-.198)
    lights(s,foot-axis*(w*.49),foot+axis*(w*.49),anchor.z,P.z-.236,-.29,"patina",1.048,True)
    for a,b in zip(circle(-w*.5-.18,w*.5+.18,4),circle(-w*.5-.18,w*.5+.18,4)[1:]):
        x1,x2=axis*(a+.005),axis*(b-.005)
        loft(s,"pebble",[[p+x for p in (R,T,S+Z*.18,S)] for x in (x2,x1)],True,False,True)
        rod(s,"patina",S+x1,S+x2,.04,9)
    for a in (-1,1):
        u=axis*a*(w*.5+.156)
        faceup(s,"shadow",[S+u,R+u,zed(R,S.z-.9)+u],u)
        rod(s,"gold",P+u+Z*.065,S+u,.046,10)
        for t in (.33,.6):
            drum(s,"led",.063,0,.02,10,P+u*.72+out*t-Z*.369)
def seastairs(root):
    palette()
    for h in range(2):
        s=skin()
        west=h==0
        sign=-1 if west else 1
        out=sign*X
        wall=-57.369 if west else 51.739
        edge=-59.868 if west else 53.692
        ztop=12.441 if west else 11.37
        start,end=(135.58,163.761) if west else (136.71,160.123)
        steps=57 if west else 51
        depth=2 if west else 1.691
        rest=steps//3
        ratio=(end-start-depth*2)/steps
        riser=(ztop-G)/steps
        y=start
        for k in range(3):
            a=pt(edge,y)
            b=pt(edge,y+ratio*rest)
            L=G+k*rest*riser
            H=L+rest*riser
            flight(s,min(edge,wall),max(edge,wall),a.y,b.y,L,H,rest)
            if west:edgewall(s,b,a,G-.108,G-.108,H+1.01,L+1.01)
            else:edgewall(s,a,b,G-.108,G-.108,L+1.01,H+1.01)
            for lateral in (edge-sign*.197,wall+sign*.048):
                u=pt(lateral,y,L+.864)
                v=pt(lateral,b.y,H+.864)
                rod(s,"patina",u,v,.045,10)
                if k<2:rod(s,"patina",v,v+Y*depth,.045,10)
                for t in span(0.,1.,5):
                    p=mix(u,v,t)
                    rod(s,"gold",p,p-out*.167,.022,7)
            for u,v in zip(circle(0,1,rest),circle(0,1,rest)[1:]):
                z=mix(L,H,v)
                if z>G+.201:
                    rect(s,"pebble",min(wall,edge)+.05,mix(a.y,b.y,u),G-.041,
                        max(wall,edge)-.05,mix(a.y,b.y,v),z-.127)
            y=b.y
            if k<2:
                ground(s,min(edge,wall),max(edge,wall),y,y+depth,H)
                rect(s,"tarana",min(edge,wall),y,G-.061,max(edge,wall),y+depth,H-.195)
                if west:cladding(s,b+Y*depth,b,G-.064,H+1.01)
                else:cladding(s,b,b+Y*depth,G-.064,H+1.01)
                y+=depth
        # Portals and high parapet where the stairs turn onto the landing.
        depth=(168.1 if west else 165.747)-end
        last=harbour(h,0 if west else 1)
        x=last.x
        rect(s,"tarana",min(wall,x),end,G-.123,max(wall,x),end+depth,ztop-.102)
        ground(s,min(wall,x),max(wall,x),end,end+depth,ztop)
        U=pt(x,end)
        V=pt(x,end+depth)
        if west:cladding(s,V,U,G-.013,ztop+1.01)
        else:cladding(s,U,V,G-.013,ztop+1.01)
        # Side of the projection below the steps.
        v1=pt(x,151.71 if west else 151.08)
        v2=pt(x,end)
        xa=edge-sign*.011
        if west:
            rect(s,"tarana",x,v1.y,G-.11,xa,v2.y,8.661)
            cladding(s,v2,v1,G,9.121,.22,-.013)
            rect(s,"pebble",x,v1.y,8.651,xa,v2.y,9.11)
        hood(s,out,pt(x,155.63 if west else 155.12,G),2.331,3.578)
        for a in (start+1.9,start+3.32):
            p=pt(edge+sign*.11,a,G+.811)
            rod(s,"gold",p-Z*.811,p,.046)
        finish(s,"quay-steps",root,group="AB"[h],risers=steps)
    s=skin()
    # Guard the top edge and connect the rising and falling upper walks.
    for side in (-1,1):
        path=([(-49.83,109.83,POD),(-49.83,118.28,POD),(-51.91,125.48,13.73),
              (-55.52,134.03,15.48),(-56.62,137.37,15.54),(-56.719,146.15,17.77),
              (-56.88,153.91,19.38),(-57.06,157.73,19.42),(-57.191,164.47,17.261)]
              if side<0 else [(45.836,118.3,POD),(45.841,118.85,POD),(46.475,126.78,POD),
              (49.62,136.01,15.52),(51.12,139.07,15.54),(51.556,145.17,17.39),
              (51.254,149.52,18.38),(51.21,153.31,18.42),(51.34,161.74,15.95)])
        parapet(s,[pt(*p) for p in path],.976)
    finish(s,"upper-rail",root)

# Assembly: precinct
def post():
    s=skin()
    for r,l,h in ((.187,0,.036),(.148,.036,.238),(.094,.181,.491),
                  (.068,.49,2.672),(.059,2.672,3.779),(.118,3.775,3.86)):
        drum(s,"patina",r,l,h,20,origin,.009)
    for a in circle(0,tau,6)[:-1]:
        drum(s,"brass-trim",.018,.025,.049,6,pt(.161*cos(a),.161*sin(a)))
    for z in (.256,2.587,2.685,3.747):
        ring(s,"gold",.078,z,.0095,20,6)
    oval(s,"opal",pt(0,0,4.061),(.226,.226,.235),24,14)
    for a in circle(0,tau,6)[:-1]:
        v=X*cos(a)+Y*sin(a)
        tube(s,"gold",[v*.232*sin(t)+Z*(4.061-.241*cos(t)) for t in circle(.317,pi-.147,13)],.005,5)
    ring(s,"gold",.232,4.062,.009,24,7)
    drum(s,"patina",.055,4.283,4.319,18)
    return s
def table():
    s=skin()
    drum(s,"mullion",.233,.002,.038,24,origin,.012)
    drum(s,"gold",.046,.032,.767,16)
    drum(s,"ebony",.419,.731,.754,40)
    drum(s,"cedar",.411,.746,.784,48,origin,.009)
    ring(s,"gold",.407,.763,.006,48,6)
    for a in circle(0,tau,4)[:-1]:
        d=X*cos(a)+Y*sin(a)
        t=Z.cross(d)
        u=d*.76
        drum(s,"bush",.192,.438,.482,22,u,.013)
        for k in (-1,1):
            for j in (-1,1):
                p=u+d*k*.112+t*j*.117
                rod(s,"mullion",p+d*k*.052+Z*.006,p+Z*.449,.014,7)
            rod(s,"gold",u+d*.113+t*k*.114+Z*.458,u+d*.192+t*k*.148+Z*.816,.012,7)
        loft(s,"bush",[[u+d*r*cos(v)+t*.198*sin(v)+Z*z for v in circle(-.872,.872,9)] for r,z in ((.18,.689),(.204,.82))],False,True)
        for z in (.65,.81):
            tube(s,"mullion",[u+d*.198*cos(v)+t*.198*sin(v)+Z*z for v in circle(-.872,.872,9)],.011,7)
    return s
def precinct(root):
    palette()
    paint("opal","ffe3af",.03,.37,1,1.873)
    lights_at=[pt(-72.29,y,G) for y in (63.7,77.7,91.7,105.7,119.7,133.7,147.7,161.7,175.7,187.1)]
    lights_at.extend([pt(x,y,G) for x,y in [(-59,187.24),(-48,194.41),(-34,201.92),(-20,205.53),
                     (-6,207.862),(8,207.87),(22,205.5),(36,197.195),(45.51,183.04),(54,171.46),
                     (55.42,157.46),(55.42,143.46),(50.137,129.821)]])
    first=finish(post(),"globe-lantern",root,lights_at[0])
    for p in lights_at[1:]:repeat(first,root,p)
    tables=[pt(x,y,G) for x in (-60.21,-57.23) for y in (69.88,73.1,81.88,85.09,96.6,99.72)]
    first=finish(table(),"terrace-table",root,tables[0])
    for p in tables[1:]:repeat(first,root,p)
    # Paving strips leading up to the service route, turning bay, and the
    # short cropped connection to the southern end of the precinct.
    s=skin()
    for j in range(5):
        z=G+.017
        for y in (40.77+j*.32,20.872-j*.32):
            rect(s,"stone",-66.371,y,z-.034,-50.42,y+.27,z,.013)
    for x in span(-73.26,-52.27,11):
        rect(s,"zinc",x-.88,43.146,G,x+.88,43.379,G+.011)
        for i in range(16):rect(s,"drain",x-.83+i*.106,43.16,G+.009,x-.781+i*.106,43.355,G+.016)
    path=[(-65.189,21.159),(-65.189,39.86),(-69.34,39.516),(-73.466,37.81),
          (-77.507,34.72),(-80.113,29.97),(-80.24,24.73),(-80.24,-16.305),
          (-71.413,-16.305),(-71.413,13.039),(-70.16,17.326),(-68.14,19.671)]
    prism(s,"tarmac",path,G-.02,G+.021)
    for p,q in zip(path[1:],path[2:]+path[:1]):
        beam(s,"tarana",pt(*p,G+.059),pt(*q,G+.059),.191,.119)
    for j in range(9):
        y=-15.98+j*3.812
        rect(s,"paving",-75.885,y,G+.02,-75.791,y+1.671,G+.024)
    finish(s,"approach-road",root)
