"""Tokyo Skytree, Sumida. Above-grade study in metres.

The drawing axes follow Nikken Journal no.12 pp.10–15. One corner points up
the plan (+Y), the departure lobby is to the north of the core. North in
the drawings is about 12 degrees clockwise from +Y. All construction levels
are local GL, with the observation decks at 350 and 450.
"""

X,Y,Z=(Vector(p) for p in ((1,0,0),(0,1,0),(0,0,1)))
O=Vector(origin)
D=pi/180
BAY=tau/24
EDGE=68
LEG=EDGE/sqrt(3)
# Obayashi's three closure stages are followed by the four documented pitches.
NODES=[0,20,36,50]+[50+12.5*j for j in range(1,9)]+list(range(160,271,10))
NODES.extend(270+j*7.5 for j in range(1,7))
NODES.extend(range(320,331,5))

def pt(x,y,z):
    return Vector((x,y,z))

def pol(a,r=1,z=0,x=0):
    return Vector(radial(a,r,z,x))

def ort(a):
    return pt(cos(a),sin(a),0)

def palette():
    finishes.update({
        "aijiro":("e2e6ec",.24,.336), "sora":("cbd3dd",.33,.384),
        "socket":("b5becb",.36,.43), "clamp":("939eac",.53,.357),
        "seam":("8995a2",.32,.425), "porcelain":("efeeea",.05,.25),
        "galvanised":("858c93",.64,.379), "galv-dark":("4d5660",.69,.329),
        "silicone":("313945",.36,.52), "astragal":("535a60",.57,.387),
        "metal-panel":("bac1c9",.52,.315), "frit":("9ba7b4",.42,.342),
        "ipanel":("56585c",.05,.64), "ink":("252931",.15,.56),
        "ash":("414040",.01,.73), "rubber":("181a1d",.02,.68),
        "rosewood":("925b43",.18,.48), "pipe-blue":("608494",.27,.268),
        "logo":("19689a",.45,.269), "lane":("d5a434",.04,.56),
        "joint":("7b7b79",.026,.8), "slate":("8b8b88",.07,.67),
        "rail":("989ca0",.84,.237), "gutter":("43494e",.45,.51),
        "shaft-wall":("475365",.43,.376), "shaft-glass":("324a63",.61,.207),
        "bluegrey":("456073",.5,.167), "mirror":("526c76",.72,.155),
        "equinox":("af865f",.51,.27), "sunset":("7e5342",.31,.385),
        "way":("215661",.29,.38), "light-trim":("c5c9ce",.41,.296),
        "roof":("657552",.04,.74), "key-block":("4a505a",.02,.76),
        "lobby":("f1e6d6",.017,.526),"wooden":("945731",.19,.482), "stone":("b6afaa",.02,.688),
    })
    if "clear" not in materials:
        paint("clear","7093af",.47,.127,.40)
        paint("inclined","5b748f",.46,.141,.58)
        paint("galleria","85aaae",.47,.143,.45)
        paint("glass-floor","718f94",.34,.164,.33)
        paint("shuttle","5a7388",.42,.184,.7)
        paint("lamp","fff3d6",.12,.295,1,2.15)
        paint("guide","d0eff8",.1,.212,1,1.23)
        paint("beacon","f6311e",.09,.19,1,2.9)
        paint("exit","65f3b7",0,.36,1,.8)

def array(s,name,parent,n,offset=0):
    item=finish(s,name,parent,az=offset)
    for i in range(1,n):
        repeat(item,parent,az=offset+tau*i/n)
    return item

def between(vals,z):
    """Piecewise cubic, matching the joint coordinates at section planes."""
    if z<=vals[0][0]: return vals[0][1]
    if z>=vals[-1][0]: return vals[-1][1]
    i=next(j for j in range(1,len(vals)) if vals[j][0]>=z)
    b,c=vals[i-1],vals[i]
    a,d=vals[max(0,i-2)],vals[min(len(vals)-1,i+1)]
    t=(z-b[0])/(c[0]-b[0])
    v=(c[0]-b[0])*(c[1]-a[1])/(c[0]-a[0])
    w=(c[0]-b[0])*(d[1]-b[1])/(d[0]-b[0])
    return b[1]+(c[1]-b[1])*t*t*(3-2*t)+t*(1-t)*((1-t)*v-t*w)

def shaft_radius(z):
    # Nikken's two control circles: diameters 32 and 18 m, GL+315/495.
    return 16-(z-315)*7/180

def point(j,z):
    """Circle through a base ordinate, tangent to the cone at 315 m.

    The three intermediate foot ordinates are a fit to H50/H100/H200,
    not to the perspective photograph. Use straight pipes from weld to weld.
    """
    a=j*BAY
    if z>=315:
        return pol(a,shaft_radius(z),z)
    k=(j+4)%8-4
    x=(0,6.985,14.819,23.862,EDGE/2)[abs(k)]
    foot=pol(a-k*BAY,LEG/2,0,x if k>=0 else -x)
    if z==0: return foot
    p=pol(a,16,315)
    # Local frame in the plane of the chord and its tangent.
    t=pol(a,7,-180).normalized()
    chord=foot-p
    offset=chord-t*t.dot(chord)
    radius=chord.length_squared/(2*offset.length)
    n=offset.normalized()
    phi=asin(((315-z)/radius+n.z)/hypot(t.z,n.z))+atan2(-n.z,-t.z)
    m=p+radius*(sin(phi)*t+(1-cos(phi))*n)
    m.z=z
    return m

def inboard(j,z):
    r=between([(0,22.09),(50,19.76),(100,17.58),(150,15.93),(200,14.53),
               (240,13.4),(270,12.95),(315,12.55),(330,12.34)],z)
    return pol(j*BAY,r,z)

def polar_box(s,k,a,r,z,w,d,h,b=0,t=0,u=0):
    box(s,k,pol(a,r,z,u),(w,d,h),a,b,t)

def triple(s,name,par):
    return array(s,name,par,3)

def arcslab(s,k,low,high,ri,ro,a,b,n):
    if b-a>1e-6: annulus(s,k,ri,ro,low,high,n,(a,b))

def guard(s,a,b,r,z,n,h=1.14,k="galvanised",infill=False):
    for q in circle(a,b,n):
        rod(s,k,pol(q,r,z-.062),pol(q,r,z+h),.026,10)
        polar_box(s,k,q,r,z+.033,.109,.113,.092,.01)
    if infill:
        turn(s,"clear",[(r-.019,z+.115),(r-.019,z+h-.045)],n,arc=(a,b),smooth=False)
    else:
        for d in (.28,.56,.83): ring(s,k,r,z+d*h,.0135,n,7,arc=(a,b))
    ring(s,k,r,z+h,.039,n,12,arc=(a,b))

def lamps(s,a,r,z,w,h=.066):
    polar_box(s,"gasket",a,r,z,w+.11,.18,h+.044,.014)
    polar_box(s,"lamp",a,r,z-h*.49-.016,w,.124,.015)

def opposed(s,k,x,y,z,w,d,h,b=0):
    for f in (-1,1): box(s,k,(x*f,y,z),(w,d,h),0,b)

def rib(s,k,a,r1,z1,r2,z2,w,d):
    beam(s,k,pol(a,r1,z1),pol(a,r2,z2),d,w,ort(a))

PAVERS=[37.5,142.5,217.5,322.5,397.5]

# On the 1:250 wall section, the glass moves out by 1.70 m for
# every 5 m of rise. On the two plans one centre line is at each quarter.
def facade(z):
    return 23.31+.34*(z-350)

def banded(s,k,ri,ro,z,t,n=192):
    annulus(s,k,ri,ro,z-t,z,n)

def cone(s,k,z1,z2,radii=None,n=96,delta=0):
    r1,r2=radii if radii else (facade(z1),facade(z2))
    turn(s,k,[(r1+delta,z1),(r2+delta,z2)],n,smooth=False)

def glazedoor(s,a,r,z,width=2.3):
    for f in (-1,1):
        polar_box(s,"astragal",a,r,z+1.16,.119,.194,2.32,u=f*(.5*width+.056))
        polar_box(s,"shuttle",a,r+.007,z+1.161,width*.5-.032,.046,2.304,u=f*width*.25)
        polar_box(s,"rail",a,r-.021,z+1.05,width*.5-.025,.089,.051,u=f*width*.25)
    polar_box(s,"galvanised",a,r,z+2.434,width+.32,.26,.237,.023)
    polar_box(s,"rail",a,r,z+.014,width+.056,.134,.028)
    polar_box(s,"exit",a,r+.145,z+2.437,.58,.058,.163,.012)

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
    "X":"0069 0960","Y":"093469 3430","Z":"09690060","-":"0454","1":"173930 1050","2":"081959686655120060","3":"09596866553454625100","4":"090464 5059",
    "5":"69090544546362511001","6":"68593814021150516263541405","0":"19596867626150100102070819",
    ".":"3031","_":""}

def lettering(s,k,word,p,u,v,height,weight=.069,aspect=1):
    u=u*(height/9*aspect)
    v=v*(height/9)
    start=p-u*((len(word)*8.6-2.6)*.5)-v*4.5
    for j,c in enumerate(word):
        for g in LETTER[c].split():
            tube(s,k,[start+u*(int(x)+j*8.6+(3 if c=="I" else 0))+v*int(y)
                      for x,y in zip(g[::2],g[1::2])],height*weight,6)

# A positive angle climbs anticlockwise. A level landing at either end
# completes the turn to the inside of the 445/450 m platform.
START=120*D
PATH=sqrt(114**2-5**2)/tau

def spiral(s,k,profile,az,zs,closed=False,smooth=False):
    # Sections are clockwise as seen in (radius, elevation). Profiles start
    # at the top inside corner of a slab and run radially outwards.
    loft(s,k,[[tuple(pol(a,r,z+h)) for r,h in profile] for a,z in zip(az,zs)],
         closed=closed,smooth=smooth,caps=closed)

def summit(a):
    # The second, reverse ramp climbs to the Sorakara marker then falls.
    x=abs((a-300*D+pi)%tau-pi)/D
    return 450+1.2*max(0,min(1,(114-x)/88))

# Plan registration: the eastern corner of the entry canopy is the
# intersection of the two long diagonals on Tobu's Sky Arena drawing.
HALL=((-33.76,-25.632),(33.76,-25.632),(44.176,-5.469),
      (18.023,39.822),(-18.023,39.822),(-44.176,-5.469))
DECK=15
LEVEL2=5.17

def plaza(u,v):
    # Coordinates in a 1036-wide A3 drawing. 420 mm at 1:300.
    unit=126/1036
    return 44.176+(u-362)*unit,-5.469+(541-v)*unit

def around(outline):
    segments=[]
    for i,(x,y) in enumerate(outline):
        p=pt(x,y,0)
        q=pt(*outline[(i+1)%len(outline)],0)
        segments.append((i,p,q,atan2(q.y-p.y,q.x-p.x)))
    return segments

def inset(outline,depth):
    pts=[]
    for i,p,q,a in around(outline):
        delta=pol(a)
        x,y=outline[i-1]
        t=atan2(p.y-y,p.x-x)
        back=pol(t)
        if isinstance(depth,tuple):
            c=back.dot(delta)
            r=p-((depth[i]-c*depth[i-1])*delta+(depth[i-1]-c*depth[i])*back)/(1-c*c)
        else:
            r=p-depth*(back+delta)/(1+delta.dot(back))
        pts.append((r.x,r.y))
    return pts

def slab(s,k,outline,z,h,hole=0):
    if hole<=0:
        prism(s,k,outline,z-h,z)
        return
    for i,p,q,a in around(outline):
        n=ceil((q-p).length/1.7)
        for j in range(n):
            u=p.lerp(q,j/n)
            v=p.lerp(q,(j+1)/n)
            w=hole*v.normalized()
            t=hole*u.normalized()
            prism(s,k,[(r.x,r.y) for r in (u,v,w,t)],z-h,z)

def glazing_run(s,L,z,h,spacing,portal=(),kind="inclined"):
    count=round(L/spacing)
    d=L/count
    for j in range(count):
        x=(j+.5)*d-L*.5
        if j in portal:
            box(s,"clear",(x,.076,z+1.236),(d-.053,.057,2.415))
            box(s,"astragal",(x,.055,z+2.524),(d-.011,.231,.164))
            box(s,"beacon",(x,-.069,z+2.531),(.551,.025,.021))
            box(s,"ink",(x,-.072,z+2.491),(.573,.029,.044))
            box(s,"rail",(x,.003,z+.745),(d-.035,.078,.026))
            box(s,"clamp",(x,.001,z+.034),(d-.015,.111,.068))
            box(s,kind,(x,.071,z+(h+2.616)/2),(d-.041,.096,h-2.619))
        else:
            box(s,kind,(x,.073,z+h*.5),(d-.038,.093,h-.037))
            box(s,"galvanised",(x,.067,z+.117),(d,.146,.232))
        box(s,"socket",(x,.052,z+h-.111),(d,.134,.221))
        box(s,"rail",(x,.036,z+h-.362),(d,.08,.037))
    for j in range(count+1):
        x=j*d-L*.5
        box(s,"astragal",(x,.08,z+h*.5),(.061,.197,h))
        box(s,"rail",(x,-.033,z+h*.5),(.032,.044,h))
        if j%3==0:
            box(s,"seam",(x,.32,z+h*.5),(.122,.349,h))

def gate_run(s,z,x,title):
    # Front face looks down local -Y.
    p=pt(x,-.047,z+2.968)
    box(s,"metal-panel",p,(5.84,.17,.483),0,.042)
    lettering(s,"logo",title,p-Y*.114,X,Z,.239,.083,.839)
    for u in (-2.9,2.9):
        box(s,"galvanised",(x+u,.441,z+1.501),(.136,1.178,3.033))
    box(s,"light-trim",(x,.068,z+.015),(5.762,.507,.027))

def linear_guard(s,p,q,h=1.13,glass=False,colour="rail"):
    d=q-p
    n=max(1,ceil(d.length/1.243))
    for j in range(n+1):
        u=p+d*(j/n)
        rod(s,colour,u-.067*Z,u+h*Z,.026,11)
        drum(s,"socket",.073,.0,.079,10,u)
    if glass:
        solid(s,"clear",[p+.114*Z,q+.114*Z,q+(h-.061)*Z,p+(h-.061)*Z])
    else:
        for j in range(1,n*9):
            u=p+d*(j/(n*9))
            rod(s,"seam",u+Z*.084,u+Z*h,.011,6)
    for t in (.082,h*.773,h):
        rod(s,colour,p+Z*t,q+Z*t,.033 if t==h else .02,12)

# Assembly: tripod
def tripod(root):
    palette()
    par=node("kanae",root,axes=3,edge=EDGE,closure=50,round_plan=315)
    # Four legs of each rhombus land on separate plinths. The other five
    # uprights on each of the three faces begin on the steep V's, not at GL.
    s=skin()
    for i,p in enumerate([point(j,0) for j in (3,4,5)]+[inboard(4,0)]):
        x,y,_=p
        r=(1.47,1.93,1.47,1.37)[i]
        drum(s,"precast",r,0,.525,40,(x,y,0),.043)
        drum(s,"socket",r-.114,.514,.75,64,(x,y,0),.034)
        drum(s,"sora",r-.238,.749,.932,52,(x,y,0),.044)
        for j in range(32):
            q=p+pol(j*tau/32,r-.174)
            rod(s,"galvanised",q+Z*.748,q+Z*.863,.043,6)
            rod(s,"clamp",q+Z*.843,q+Z*.885,.027,10)
    triple(s,"anchor-shoes",par)
    # Same steel saddles and ladder ears recur at every main welded node.
    # Use local space and rotate them onto the actual batter of the chord.
    straps=skin()
    for t in (-1.22,-.93,-.63,-.34,-.08,.26,.56,.88,1.22):
        ring(straps,"socket",1.058,t,.024,32,5)
        for j in range(7):
            a=tau*j/7
            polar_box(straps,"sora",a,1.016,t,.112,.205,.054)
            bolt(straps,"clamp",a,1.105,t,.043,.033)
    for a in (0,pi/2,pi,3*pi/2):
        for x in (-.142,.142):
            for d in (-1,1):
                z=1.43*d
                polar_box(straps,"aijiro",a,1,z,.051,.12,.22,u=x)
                bolt(straps,"socket",a,1.04,z,.033,.053,x)
    weld=skin()
    for z in (-.048,.048): ring(weld,"sora",1.001,z,.009,38,4)
    band(weld,"socket",1.003,0,.055,40)
    library={}
    def mount(piece,key,p,normal,r,sz,parent):
        if key not in library:
            item=finish(piece,key,parent,p)
            library[key]=item
        else:
            item=repeat(library[key],parent,p)
        item.scale=(r,r,sz)
        item.rotation_mode="QUATERNION"
        item.rotation_quaternion=Z.rotation_difference(normal.normalized())
    def size(j,z):
        if j==4:
            return between([(0,1.15),(50,1.036),(100,.82),(150,.645),(200,.553),(270,.508),(330,.478)],z)
        if j in (3,5,9):
            return between([(0,.787),(50,.656),(100,.582),(200,.532),(315,.504)],z)
        return .55-min(z/315,1)*.042
    def site(j,z):
        return inboard(4,z) if j==9 else point(j,z)
    family=node("one-third",par)
    for j in (0,1,2,3,4,5,6,7,9):
        skinsteel=skin()
        start=max(0,3-min(j,8-j)) if j!=9 else 0
        grid=NODES[start:]
        for lo,hi in zip(grid,grid[1:]):
            p,q=site(j,lo),site(j,hi)
            if lo==0:
                p=p.lerp(q,.594/hi)
            r,b=size(j,lo),size(j,hi)
            # Extend butt ends to avoid tangent slivers at the change in pitch.
            v=(q-p).normalized()
            taper(skinsteel,"aijiro",[p-.042*v,q+.042*v],r,b,52 if lo<112 else 36)
            for f in ((.33,.67) if lo<55 else (.5,)):
                mount(weld,"field-weld",p.lerp(q,f),v,r*(1-f)+b*f,.521,family)
            if hi<330:
                nxt=site(j,NODES[NODES.index(hi)+1])
                mount(straps,"step-irons",q,nxt-p,b,min(1.29,1.86*b),family)
        finish(skinsteel,"corner-column" if j==4 else "back-chord" if j==9 else "exterior-chord",family)
    # Horizontal and diagonal pipes are T- and K-welds; no socket balls.
    for start,end in ((0,50),(50,150),(150,270),(270,330)):
        s=skin()
        d=skin()
        for i,(lo,hi) in enumerate(zip(NODES,NODES[1:])):
            if not start<=lo<end: continue
            for j in range(8):
                k=min(j,7-j)
                if i<2-k: continue
                a,b=(j,j+1) if j<4 else (j+1,j)
                p=site(b,lo)
                q=site(a,hi)
                t=site(b,hi)
                if lo==0:
                    p=p.lerp(q,.041)
                radius=.5 if i==2-k else .391 if hi<=62.5 else .33 if hi<=150 else .29 if hi<=270 else .254
                rod(s,"aijiro",p,q,radius,28)
                rod(s,"sora",q,t,.19 if hi<=200 else .164,22)
                for f in (.16,.84):
                    v=(q-p).normalized()
                    u=p.lerp(q,f)
                    rod(d,"socket",u-.014*v,u+.014*v,radius+.007,24)
            for j in (3,5):
                p,q=site(9,hi),site(j,hi)
                rod(s,"sora",p,q,.187,16)
                a,b=(j,9) if i%2 else (9,j)
                p=site(a,lo)
                q=site(b,hi)
                if not lo: p=p.lerp(q,.04)
                rod(s,"aijiro",p,q,.30 if lo<180 else .211,20)
            if hi<=100:
                rod(s,"sora",site(3,hi),site(5,hi),.201,18)
        finish(s,"tube-truss",family,low=start,high=end)
        finish(d,"branch-seams",family)
    for j in (1,2):
        copy=linked(family,par,"one-third")
        copy.rotation_euler.z=tau*j/3

# Assembly: stairs
def stairs(root):
    palette()
    # 2,552 rises from grade to 450 per Sumida. The per-landing distribution
    # is a reconstruction. There are two separate stairs in the concrete
    # cylinder and a common continuation above the level 375 transfer.
    par=node("escape-stairs",root,route=2552,levels=90,changeover=375)
    flights={}
    total=0
    for i in range(90):
        upper=i>=75
        count=28+(floor((i+1)*32/90)-floor(i*32/90))
        key=(i%2,count,upper,i==0)
        z=5*i
        total+=count
        if key in flights:
            repeat(flights[key],par,(0,0,z))
            continue
        s=skin()
        h=5/count
        run=2.19
        y=run/2
        for side in ((1,) if upper else (1,-1)):
            prev=0
            for j,n in enumerate([10,count-19,9]):
                sign=1 if (i+j)%2==0 else -1
                # Low and high landings touch at exactly the common riser.
                pos=(1-sign)*.5
                mid=(1.921 if not pos else .681) if not upper else (-.62+pos*1.24)
                x=side*mid
                u=prev*h
                v=(prev+n)*h
                for m in range(n):
                    a=(m+.5)*run/n-y
                    d=sign*a
                    p=(m+1)*h+u
                    box(s,"galvanised",(x,d,p-.024),(1.166,run/n+.004,.048))
                    box(s,"slate",(x,d,p-.007),(1.138,run/n-.024,.016))
                    box(s,"lane",(x,d-sign*(run/n-.028)*.5,p-.009),(1.14,.023,.021))
                    box(s,"clamp",(x,d-sign*(run/n-.012)*.5,p-h*.5-.008),(1.14,.019,h-.018))
                for k in (-1,1):
                    a=x+.567*k
                    beam(s,"sora",(a,-y*sign,.094 if not (i or j) else u-.053),(a,y*sign,v-.053),.071,.138)
                    p=pt(a,-y*sign,u+h+.941)
                    q=pt(a,y*sign,v+.941)
                    rod(s,"rail",p,q,.027,10)
                    for m in (0,3,6,n):
                        tip=p.lerp(q,m/n)
                        rod(s,"aijiro",tip-Z*(1.027 if i+j+m==0 else 1.132),tip,.019,8)
                    rod(s,"socket",p-Z*.43,q-Z*.43,.015,8)
                x0,x1=(.088,2.505) if not upper else (-1.21,1.21)
                x2=x1 if upper else 1.942
                poly=[(x0,y),(x1,y),(x1,2.12),(x2,2.54),(x0,2.54)]
                if upper:
                    poly=[(x0,y),(x1,y),(x1,2.54),(x0,2.54)]
                poly=[(a*side,b*sign) for a,b in poly]
                prism(s,"galvanised",poly[::side*sign],v-.108,v)
                for a in (1.68,2.37):
                    if upper:
                        beam(s,"socket",(-1.389,sign*a,v-.21),(1.389,sign*a,v-.21),.115,.21)
                    else:
                        beam(s,"socket",(0,sign*a,v-.21),(side*sqrt(3.67**2-a*a),sign*a,v-.21),.149,.21)
                rear=pt(0 if upper else 1.19*side,sign*2.38,v)
                box(s,"gasket",rear-Z*.16,(1.03,.225,.09))
                box(s,"lamp",rear-Z*.207,(.94,.186,.029))
                prev+=n
        flights[key]=finish(s,"common-flight" if upper else "paired-flight",par,(0,0,z),rises=count)
    assert total==2552
    s=skin()
    box(s,"soffit",(0,0,187.48),(.129,6.812,374.96))
    for side in (-1,1):
        beam(s,"socket",(side*2.572,1.29,0),(side*2.572,1.29,374.91),.093,.097)
        beam(s,"socket",(side*2.572,-1.29,0),(side*2.572,-1.29,374.91),.093,.097)
    # Cast-in rings leave doors at the public and principal service levels.
    breaks=[0,15,100,125,150,200,250,300,340,345,350,360,370]
    for j,z in enumerate(breaks):
        high=(breaks+[375])[j+1]
        r=3.6 if z<100 else 3.4
        a=pi if (z//5)%2 else 0
        arcslab(s,"precast",z,z+2.285,r,4,a+.432,a+tau-.432,86)
        annulus(s,"precast",r,4,z+2.285,high,96)
        sign=-1 if not a else 1
        if z:
            box(s,"galvanised",(0,sign*3.43,z-.072),(2.811,1.79,.144))
        for side in (-1,1):
            x=side*.795
            box(s,"ink",(x,sign*3.742,z+1.122),(1.459,.128,2.244))
            box(s,"ipanel",(x,sign*3.664,z+1.083),(1.326,.036,2.158))
            box(s,"exit",(x,sign*3.636,z+1.952),(.492,.031,.137))
            box(s,"rail",(x,sign*3.594,z+1.04),(1.047,.12,.061))
    finish(s,"shinbashira",root,diameter=8,lower_wall=.4,upper_wall=.6,fixed_to=125)
    s=skin()
    # Frame over the last landing. Leave the two escape ends open.
    for x in (-1.35,1.35):
        box(s,"soffit",(x,0,413.699),(.124,5.21,72.602))
    for y in (-2.639,2.639):
        first=377.398
        last=450-(5 if y<0 else 0)
        box(s,"soffit",(0,y,(first+last)/2),(2.83,.127,last-first))
    box(s,"sora",(0,1.827,374.962),(.20,1.453,.076))
    for x in (-2.72,2.72):
        box(s,"soffit",(x,0,376.2),(.112,4.16,2.4))
    box(s,"sora",(0,2.963,374.92),(3.33,.842,.16))
    box(s,"sora",(0,-2.887,449.926),(2.625,.696,.148))
    finish(s,"steel-stair-enclosure",root)

# Assembly: spine
def spine(root):
    palette()
    par=node("isolation",root,restrained=125,damper_zone=250)
    s=skin()
    for j in range(12):
        a=(j+.5)*BAY*2
        rod(s,"clamp",pol(a,5.259,0),pol(a,5.259,375),.168,18)
        for z in range(5,126,5):
            if (j%6 in (2,3)) and z in (15,100,125): continue
            rib(s,"socket",a,3.878,z-.83,5.256,z-.32,.21,.22)
            rib(s,"socket",a,3.887,z-.29,5.253,z-.303,.28,.21)
        for z in range(10,376,10):
            rib(s,"galvanised",a,5.22,z-.107,9.87 if z<=330 else 6.85,z-.107,.176,.31)
    for z in range(5,376,5):
        annulus(s,"clamp",5.083,5.425,z-.289,z-.084,12)
    finish(s,"isolation-sleeve",par)
    # Tangential oil cylinder and exposed piston. No rigid radial beams
    # across the annular separation joint above the anchorage level.
    s=skin()
    p=pt(-1.29,-3.769,0)
    q=pt(1.834,-4.787,0)
    v=(q-p).normalized()
    for i,(x,y,rad) in enumerate(((-1.29,-3.72,.23),(1.794,-4.795,.19))):
        drum(s,"galvanised",rad,-.32,.32,24,(x,y,0),.024)
        drum(s,"rail",.09,-.35,.353,16,(x,y,0),.021)
        box(s,"socket",(x,y+(.21 if not i else -.14),0),(.38,.578,.413),.38,.025)
    rod(s,"pipe-blue",p,p+v*2.24,.159,28)
    for d in (.32,.521,1.936,2.16):
        rod(s,"galvanised",p+v*d,p+v*(d+.064),.186,22)
    rod(s,"chrome",p+v*2.225,q,.091,22)
    rod(s,"brass",p+v*2.227,p+v*2.313,.125,18)
    pipe(s,"rail",[p+v*d+Z*h for d,h in ((.394,.131),(.394,.26),(2.04,.26),(2.04,.13))],.021,8)
    first=None
    for z in (141,161,181,201,221,241,261,281,301,321,336,356,371):
        for j in range(6):
            a=j*tau/6+.5*BAY
            if first is None:
                first=finish(s,"oil-piston",par,(0,0,z),a)
            else: repeat(first,par,(0,0,z),a)
    # Two opposite banks of panoramic shuttle bays in a twelve-sided well.
    # The exposed curtain wall repeats at five metre intervals. The four
    # southbound doors face 340–350, the north pair face the upper gallery.
    s=skin()
    for j in range(12):
        a=(j+.5)*tau/12
        u,v=ort(a),pol(a)
        for r in (5.229,10.411):
            p=pol(a-BAY,r)
            box(s,"clamp",p+2.5*Z,(.192,.228,5),a-BAY)
        for i in range(3):
            x=(i-1)*1.793
            key="shaft-glass" if j in (0,1,4,5,6,7,10,11) else "frit" if (i+2*j)%5 else "metal-panel"
            polar_box(s,key,a,10.052,2.495,1.774,.122,4.961,u=x)
            polar_box(s,"anodised",a,10.12,2.5,.044,.097,4.975,u=x-.893)
            if j in (0,5,6,11):
                polar_box(s,"sora",a,10.157,2.5,.032,.103,4.991,u=x)
        for z in (.114,4.918):
            polar_box(s,"seam",a,10.164,z,5.452,.092,.171)
        polar_box(s,"rail",a,10.178,2.462,5.432,.055,.071)
        # Behind the shell, side and back rails frame the lift cars.
        polar_box(s,"ink",a,5.216,2.499,2.749,.096,4.998)
        for x in (-1,1):
            box(s,"galv-dark",v*7.496+u*(2.009*x)+2.5*Z,(.083,4.706,4.997),a+BAY*x)
            polar_box(s,"rail",a,7.412,2.5,.134,.171,5,u=1.637*x)
        rib(s,"sora",a,5.293,4.894,10.049,4.894,.16,.19)
    for j,z in enumerate(range(0,330,5)):
        if not j: src=finish(s,"shaft-curtain",par)
        else: repeat(src,par,(0,0,z))
    # Lift cars at public lobbies, machinery and guides remain visible from
    # the lift-well study, independently of the outside envelope.
    s=skin()
    box(s,"clamp",(0,-7.47,1.525),(2.779,3.591,3.293),0,.18)
    for z in (-.142,3.049,3.39):
        box(s,"sora",(0,-7.47,z),(2.792,3.71,.16),0,.046)
    for x in (-1.496,1.496):
        box(s,"galvanised",(x,-7.463,1.56),(.138,.241,3.756))
        for z in (.018,3):
            box(s,"ink",(x,-7.45,z),(.242,.49,.286),0,.044)
    for i in range(6):
        x=(i-2.5)*.127
        rod(s,"clamp",(x,-7.39,3.4),(x,-7.39,4.6),.048,18)
        rod(s,"rail",(x,-7.39,3.54),(x,-7.39,5.21),.029,8)
    for i,a in enumerate((-3*BAY,-BAY,BAY,3*BAY)):
        z=(340,180,350,75)[i]
        if not i: src=finish(s,"tembo-shuttle",par,(0,0,z),a)
        else: repeat(src,par,(0,0,z),a)
    for a,z in ((pi-BAY,350),(pi+BAY,445)):
        repeat(src,par,(0,0,z),a,name="upper-lift-car")
    s=skin()
    for j in range(12):
        a=(j+.5)*2*BAY
        rod(s,"socket",pol(a,5.228,375),pol(a,5.228,460),.154,16)
        box(s,"shaft-wall",pol(j*2*BAY,5.045,417.41),(2.719,.077,84.96),j*2*BAY)
    for j in range(2):
        a=pi+(1-2*j)*BAY
        for x in (-1.535,1.535):
            polar_box(s,"steel",a,7.941,407.5,.083,.239,105,u=x)
        for x in (-.72,.72):
            polar_box(s,"shuttle",a,9.85,410,1.432,.081,60,u=x)
    for j in range(12):
        a=(j+.5)*2*BAY
        if 4<=j<=7: continue
        polar_box(s,"frit",a,5.143,410,2.689,.251,60)
    for z in range(380,441,5):
        annulus(s,"clamp",5.08,5.562,z-.165,z,12)
        for j in (-1,0,1):
            rib(s,"sora",pi+2*j*BAY,5.04,z-.171,10.192,z-.171,.171,.319)
        for a in (pi-BAY,pi+BAY): polar_box(s,"sora",a,9.856,z-.128,5.33,.273,.21)
    finish(s,"upper-well",par)

# Assembly: gangways
def gangways(root):
    palette()
    par=node("access",root)
    # Radial links to the twelve-sided shaft. They stop at the steel well.
    s=skin()
    walks=skin()
    for j in range(-4,4):
        for e,z in enumerate(NODES[3:]):
            corner=j==-4
            a=j*BAY
            p=point(j,z)
            v=pol(atan2(p.x,-p.y))
            if corner: p=inboard(j,z)
            q=pol(a,10.177,z)
            if j%2==0 or not e%2:
                beam(s,"sora",q-Z*.209,p-Z*.209,.305,.34)
                beam(s,"aijiro",q-Z*.047,p-Z*.047,.368,.049)
                beam(s,"aijiro",q-Z*.365,p-Z*.365,.368,.049)
            if j%2 or e%3: continue
            start=q+v*1.423-Z*.073
            end=p-v*.724-Z*.073
            dx=end-start
            if dx.length<.42: continue
            normal=dx.cross(Z).normalized()
            beam(walks,"galvanised",start,end,.796,.05)
            n=ceil(dx.length/1.72)
            for count in (-1,1):
                m=normal*.39*count
                beam(walks,"clamp",start+m,end+m,.064,.187)
                for h in (.51,1.046):
                    rod(walks,"galv-dark",start+m+Z*h,p+m+Z*(h-.073),.022,8)
                for i in range(n+1):
                    u=start+m+dx*(i/n)
                    rod(walks,"clamp",u,u+Z*1.045,.027,8)
            for d in range(2,int(dx.length/.17)):
                u=start+dx.normalized()*(d*.17)
                beam(walks,"galv-dark",u-.343*normal+Z*.024,u+.343*normal+Z*.024,.021,.011)
    triple(s,"radial-trimmers",par)
    triple(walks,"inspection-spurs",par)
    s=skin()
    for j in range(12):
        a=j*2*BAY
        p=pol(a,11.581)
        q=pol(a+2*BAY,11.581)
        beam(s,"clamp",p,q,.095,.171)
        for i in range(5):
            u=p.lerp(q,i/5)
            rod(s,"galv-dark",u,u+Z*1.06,.028,8)
        for h in (.492,.822,1.06):
            rod(s,"galvanised",p+Z*h,q+Z*h,.023,8)
        for t in range(4):
            b=a+t*BAY/2
            r=11.193/cos(b-a-BAY)
            beam(s,"socket",pol(b,10.141,-.401),pol(b,r,-.096),.106,.134)
    annulus(s,"galvanised",10.548,11.608,-.136,-.029,12)
    for z in range(20,331,5):
        if z==20:
            loop=finish(s,"shaft-catwalk",par,(0,0,z))
        else: repeat(loop,par,(0,0,z))
    s=skin()
    for j in range(12):
        a=(j+.5)*2*BAY
        for x in (-.2,.2):
            v=pol(a,10.411,20,x)
            rod(s,"clamp",v,pol(a,10.411,329.7,x),.043,12)
        for z in range(22,330,5):
            polar_box(s,"socket",a,10.354,z,.597,.191,.078)
        for j2 in range(2):
            v=pol(a,10.454,24,.092*j2-.046)
            rod(s,"galv-dark",v,v+Z*305,.034,8)
    finish(s,"service-risers",par)
    # Circular light collars at the three corners. The flange is a real
    # grating with service gaps, bracket housings and outward flood optics.
    s=skin()
    annulus(s,"galv-dark",.686,1.993,-.168,-.059,64)
    annulus(s,"sora",1.947,2.017,-.243,.151,96)
    for t in range(24):
        a=t*tau/24
        rib(s,"sora",a,.682,-.415,1.991,-.138,.092,.123)
        polar_box(s,"clamp",a,1.459,.022,.29,.764,.184,.021)
        polar_box(s,"galv-dark",a,1.477,.185,.249,.33,.251,.032,.27)
        polar_box(s,"guide",a,1.573,.266,.201,.124,.142,.018,.27)
        for x in (-.102,.102):
            bolt(s,"steel",a,1.91,-.074,.033,.14,x)
    for h in (-.31,.059): ring(s,"galvanised",.742,h,.054,64,8)
    r=point(4,125)
    for j in range(3):
        if not j: light=finish(s,"illuminator-collar",par,r)
        else: repeat(light,par,point(4+8*j,125),j*tau/3)
    # Service decks at the equipment bands, with castellated handrails.
    s=skin()
    for z in (73.8,147.1,223.8,268.9):
        for j in range(3):
            a=(j*8+4)*BAY
            r=inboard(4,z).xy.length
            p=pol(a,r,z)
            for q in range(8):
                b=q*tau/8+a
                rod(s,"clamp",p+pol(b,.53,-.52),p+pol(b,1.41,-.12),.06,9)
                rod(s,"galvanised",p+pol(b,1.427,-.105),p+pol(b,1.427,1.068),.027,8)
            for h,w in ((-.121,.113),(.49,.023),(1.056,.037)):
                ring(s,"galvanised",1.425,h,w,24,8,p)
            for k in range(10):
                b=a+tau*k/10
                o=p+pol(b,.954)
                box(s,"galv-dark",o,(.656,.973,.104),b)
            beam(s,"galvanised",pol(a,11.296,z-.081),p,.847,.142)
    finish(s,"inspection-collars",par)

# Assembly: tembo
def tembo(root):
    palette()
    par=node("tembo-deck",root,hall=350,restaurant=345,lower=340,glazing_bays=96)
    # Cantilevered lower cone. The shaft steps in above the 330 m ring.
    s=skin()
    for z in (330,335):
        annulus(s,"galv-dark",5.32,15.141,z-.222,z,96)
    for k in range(4):
        a=PAVERS[k]*D
        arcslab(s,"sora",337.545,337.811,5.181,18.953,a+.102,PAVERS[k+1]*D-.102,43)
        arcslab(s,"sora",337.545,337.811,5.181,13.82,a-.102,a+.102,5)
        arcslab(s,"glass-floor",337.582,337.63,13.813,18.466,a-.102,a+.102,5)
        arcslab(s,"sora",337.545,337.811,18.46,18.953,a-.102,a+.102,5)
    band(s,"silicone",18.976,337.77,.316,192)
    annulus(s,"clamp",10.13,13.615,337.325,337.646,96)
    for r in (12.96,13.72,18.57,18.852): ring(s,"socket",r,337.522,.047,144,8)
    for j in range(24):
        p=j*BAY
        rod(s,"aijiro",point(j,330),pol(p,18.18,337.61),.411,32)
        rod(s,"sora",point(j,330),pol(p-(1 if j%2 else -1)*BAY,14.89,335),.187,20)
        rod(s,"aijiro",point(j,330),pol(p,14.899,335),.37,28)
        rod(s,"sora",pol(p,14.899,335),pol(p,14.901,337.66),.37,28)
        rod(s,"sora",pol(p,14.899,335),pol(p+BAY,14.899,335),.161,20)
        rod(s,"aijiro",pol(p,18.129,337.342),pol(p,27.269,365.921),.344,24)
        for z in (337.4,340,345,350,355,360):
            r=facade(z)-.959
            if j in (4,5,6,7) and z in (345,350):
                rib(s,"clamp",p,11.2,z-.253,15.84,z-.262,.195,.37)
                rib(s,"clamp",p,18.41,z-.253,r,z-.262,.195,.37)
            else:
                rib(s,"clamp",p,11.2,z-.253,r,z-.262,.195,.37)
            polar_box(s,"socket",p,r,z-.244,.888,.903,.186,.026)
        if j%2==0:
            rod(s,"aijiro",pol(p,14.9,335),pol(p,shaft_radius(350),350),.567,32)
            rod(s,"aijiro",pol(p,shaft_radius(350),350),pol(p,shaft_radius(375),375),.55,32)
        for k in range(4):
            a=p+k*BAY/4
            rib(s,"clamp",a,18.96,337.531,16.05,337.531,.025,.024)
    finish(s,"outrigger-columns",par)
    s=skin()
    banded(s,"astragal",5.27,13.41,340,.285)
    # Make four real apertures for the laminated 48 mm walk-on panels.
    for k in range(4):
        a=PAVERS[k]*D
        arcslab(s,"ash",339.761,340,13.41,18.864,a+.102,PAVERS[k+1]*D-.102,21)
        arcslab(s,"ash",339.761,340,13.41,14.56,a-.102,a+.102,5)
        arcslab(s,"ash",339.761,340,17.74,18.864,a-.102,a+.102,5)
        arcslab(s,"glass-floor",339.952,340,14.51,17.79,a-.102,a+.102,6)
        # The lower glazing at the soffit shares these radial boundaries.
        for b in circle(a-.102,a+.102,2):
            rib(s,"rail",b,14.477,339.953,17.834,339.953,.099,.119)
        for r in (14.55,16.16,17.745):
            arcslab(s,"rail",339.831,340.002,r-.042,r+.042,a-.102,a+.102,8)
    for z in (345,350):
        # Clear the stair and the two escalator wells on the eastern side.
        banded(s,"ash",5.271,15.952,z,.179)
        radius=facade(z)-.67
        for i,j in ((-89,59.6),(89.85,92),(119,271)):
            arcslab(s,"ash",z-.179,z,15.951,radius,i*D,j*D,max(2,int((j-i)/3)))
        for i,j in ((59.6,89.85),(92,119)):
            arcslab(s,"ash",z-.202,z,18.164,radius,i*D,j*D,11)
    for z in (340,345,350):
        r=facade(z)-.174
        banded(s,"ipanel",facade(z)-1.227,r,z-.009,.154)
        banded(s,"silicone",r-.438,r-.116,z+.114,.117)
        guard(s,0,tau,r-1.517,z,96,1.019,"rail",True)
        for j in range(96):
            a=j*tau/96
            if not 59<j*3.75<120 and (z!=340 or all(abs(j*3.75-b)>6 for b in PAVERS)):
                rib(s,"clamp",a,10.6,z-.004,r-1.298,z-.004,.014,.009)
            polar_box(s,"socket",a,r-.416,z+.117,r*tau/96-.048,.312,.041)
            for i in range(4):
                polar_box(s,"gasket",a,r-.307-.064*i,z+.138,r*tau/96-.092,.028,.012)
    for z in (355,360,365,370):
        banded(s,"ipanel",5.5,facade(z)-.291 if z<365 else 27.442,z,.273)
    finish(s,"observation-decks",par)
    s=skin()
    green=skin()
    for low,high,k in ((337.637,340.031,"metal-panel"),(340.031,342.579,"inclined"),
                       (342.579,345.031,"metal-panel"),(345.031,347.679,"inclined"),
                       (347.679,350.038,"metal-panel"),(350.038,355.067,"inclined"),
                       (355.067,365.583,"metal-panel")):
        target=green if k=="inclined" else s
        cone(target,k,low,high)
        cone(s,"silicone",low-.025,low+.072,delta=.029)
        cone(s,"astragal",low-.078,low-.018,delta=.031)
    cone(s,"astragal",352.811,352.957,delta=.017)
    for z in (357.566,360.1,362.789,365.33):
        cone(s,"socket",z-.029,z+.027,delta=.026)
    finish(s,"inclined-sill-bands",par)
    finish(green,"tembo-glass",par)
    # Main mullion projects in front of the glass for the maintenance rail.
    s=skin()
    for u in range(2):
        a=u*tau/96
        for z1,z2 in zip((337.6,340,345,350,355,360),(340,345,350,355,360,365.64)):
            rib(s,"silicone",a,facade(z1)-.126,z1,facade(z2)-.126,z2,.151,.288)
            rib(s,"astragal",a,facade(z1)+.02,z1,facade(z2)+.02,z2,.081,.137)
            if not u:
                rib(s,"rail",a,facade(z1)+.131,z1,facade(z2)+.131,z2,.057,.144)
            for z in (z1+.211,z2-.213):
                for dx in (-.023,.023):
                    bolt(s,"steel",a,facade(z)+(.175 if not u else .063),z,.014,.036,dx)
    array(s,"gondola-pair",par,48)
    s=skin()
    # The upper plant grille has a shadow gap between two silver bands.
    def crown_radius(z):
        return 27.266+max(0,z-365.5)*.18
    for z1,z2 in ((365.566,367.932),(368.134,370.228),(371.411,374.288)):
        r=crown_radius(z1)
        cone(s,"metal-panel",z1,z2,(crown_radius(z1),crown_radius(z2)),192)
        annulus(s,"galv-dark",26.566,r+.041,z1-.092,z1+.061,192)
        cone(s,"clamp",z2-.118,z2,(crown_radius(z2-.118),crown_radius(z2)),192,.041)
    band(s,"gasket",26.717,370.673,3,192)
    banded(s,"clamp",26.666,28.758,365.617,.187)
    banded(s,"galvanised",5.143,28.84,374.402,.257)
    guard(s,0,tau,27.49,374.401,96,.93,"steel")
    for r in (16.32,22.14,24.901,26.553):
        banded(s,"socket",r-.125,r+.125,374.588,.216)
    for j in range(192):
        a=tau*j/192
        for z1,z2 in ((365.6,367.953),(368.167,370.194),(371.419,374.379)):
            rib(s,"socket",a,crown_radius(z1),z1,crown_radius(z2),z2,.036,.057)
        if not j%2:
            polar_box(s,"socket",a,27.041,370.775,.117,.483,1.202)
            polar_box(s,"gasket",a,27.324,370.768,.652,.877,.516,.055)
            polar_box(s,"guide",a,27.799,370.786,.412,.108,.18,.037)
    finish(s,"skyline-lantern",par)

# Assembly: lobby
def lobby(root):
    palette()
    par=node("deck-interiors",root)
    # Open stair to 350, two moving flights in the adjacent sector.
    # The handrail follows the same arc as each stair nosing.
    for z in (340,345):
        for escalator in (False,True):
            lo,hi=(59.6,89.85) if escalator else (92,119)
            s=skin()
            n=27 if escalator else 30
            ri,ro=15.951,18.164
            for j in range(n):
                a=(lo+(hi-lo)*j/n)*D
                b=(lo+(hi-lo)*(j+1)/n)*D
                d=z+5*(j+1)/n
                arcslab(s,"zinc" if escalator else "slate",d-5/n-.031,d,ri,ro,a,b,1)
                arcslab(s,"lane" if escalator else "rail",d-.046,d+.002,ri,ro,a,a+.0015,1)
                if escalator:
                    for k in range(6):
                        q=a+(k+.5)*(b-a)/6
                        rib(s,"gasket",q,ri,d,ro,d,.011,.008)
                else:
                    rib(s,"astragal",a,ri,d-.071,ro,d-.071,.013,.115)
            for r in (16.036,17.062,18.074):
                p=[pol((lo+(hi-lo)*j/n)*D,r,z+5*j/n) for j in range(n+1)]
                pipe(s,"gasket",[u+Z*1.027 for u in p],.061 if escalator else .044,10)
                pipe(s,"ink",[u-Z*.154 for u in p],.105,10)
                for j,u in enumerate(p):
                    if j in (0,n) or not j%4:
                        box(s,"astragal",u+Z*.407,(.09,.134,1.251),(lo+(hi-lo)*j/n)*D)
                    if j:
                        v=p[j-1]
                        if escalator:
                            checker(s,"clear",[v,u,u+Z,v+Z])
                            beam(s,"gasket",v+Z*.046,u+Z*.046,.18,.35)
                        else:
                            for k in (1,2,3):
                                rod(s,"rail",v+Z*(.25*k),u+Z*(.25*k),.018,8)
                if r!=17.062:
                    guard(s,lo*D,hi*D,r+(.153 if r>18 else -.143),z+5,6,1.061,"astragal",True)
            finish(s,"escalators" if escalator else "gallery-stair",par,landing=z+5)
    s=skin()
    for z in (340,345,350):
        # Sober charcoal soffits, suspended timber comb and downlights.
        high=z+(4.52 if z!=350 else 4.637)
        r=facade(high)
        banded(s,"ink",5.274,15.882,high-.632,.101)
        if z==350:
            banded(s,"ink",15.882,r-.767,high,.089)
        else:
            arcslab(s,"ink",high-.089,high,15.882,r-.863,119*D,419.6*D,101)
            banded(s,"ink",18.165,r-.767,high,.089)
        band(s,"ink",15.815,high-.418,.693)
        for a in range(12):
            t=a*tau/12
            if z==350:
                for d in (-1,1):
                    rod(s,"aijiro",pol(t,14.665,350),pol(t+d*.193,13.697,354),.251,26)
            if a in (2,3,4) or (z==340 and min(abs((a*30-12-q+180)%360-180) for q in PAVERS)<7.7): continue
            polar_box(s,"gasket",t-.21,16.543,z+.493,.69,.335,.981,.049)
            polar_box(s,"astragal",t-.21,16.494,z+1.058,1.127,.59,.168,.049,-.47)
            polar_box(s,"bluegrey",t-.21,16.539,z+1.141,1.059,.54,.029,.009,-.47)
            for x in range(-3,4):
                polar_box(s,"guide",t-.21,16.508,z+1.161,.096,.018,.026,t=-.47,u=x*.132)
            if a%3==0:
                box(s,"gasket",pol(t,17.209,high-.731),(.089,.075,1.434),t)
                polar_box(s,"astragal",t,17.21,high-1.294,1.491,.142,.86,.045)
                polar_box(s,"mirror",t,17.124,high-1.294,1.395,.047,.785)
        for j in range(48):
            a=tau*j/48
            p=pol(a,12.6)
            drum(s,"astragal",.137,high-.793,high-.677,14,p)
            drum(s,"lamp",.074,high-.811,high-.783,14,p)
            if not 59<j*7.5<120 or z==350:
                q=pol(a,18.344)
                drum(s,"astragal",.111,high-.174,high-.069,14,q)
                drum(s,"lamp",.078,high-.185,high-.132,14,q)
    finish(s,"tembo-soffits",par)
    s=skin()
    for z in (340,345,350):
        high=z+(4.52 if z!=350 else 4.637)
        for k in range(6):
            a=k*tau/432
            polar_box(s,"rosewood",a,15.903,high-.394,.103,.201,.879,.008)
        polar_box(s,"gasket",0,15.874,high-.833,1.416,.399,.083)
    array(s,"timber-comb",par,72)
    s=skin()
    # Six framed shuttle portals and four service bays. The stainless panels
    # sit further back than their return jambs, with a fine centre seam.
    for z in (340,345,350):
        for j in range(12):
            a=(j+.5)*2*BAY
            if j in (0,1,5,6,10,11):
                w=2.002
                for d in (-1,1):
                    polar_box(s,"steel",a,10.164,z+1.19,.989,.047,2.38,.006,u=d*.508)
                    polar_box(s,"chrome",a,10.263,z+1.246,.16,.293,2.48,.017,u=d*1.107)
                    polar_box(s,"shaft-glass",a,10.145,z+1.876,1.577,.199,3.762,u=d*1.971)
                    polar_box(s,"rail",a,10.318,z+1.057,.204,.08,.684,.022,u=d*1.444)
                    for f in range(2):
                        bolt(s,"guide",a,10.366,z+1.03+f*.183,.051,.008,d*1.444,16)
                polar_box(s,"ink",a,10.165,z+3.146,w+.214,.324,1.478)
                polar_box(s,"exit",a,10.359,z+2.772,.392,.037,.144)
                polar_box(s,"gasket",a,10.117,z+1.198,.037,.08,2.403)
            else:
                for k in range(4):
                    polar_box(s,"ipanel" if (j+k)%3 else "shaft-wall",a,10.472,z+1.971,1.386,.165,3.941,u=(k-1.5)*1.405)
                if j in (2,8): glazedoor(s,a,10.637,z)
        for j in range(12):
            a=j*2*BAY
            polar_box(s,"rail",a,10.738,z+1.964,.253,.455,3.918,.043)
        ring(s,"galvanised",10.683,z+3.742,.072,96,9)
    finish(s,"lift-lobbies",par)
    # Restaurant 634 at 345. The seats flank the tangential table, keeping
    # the sightline perpendicular to the strip of green-grey glazing.
    s=skin()
    box(s,"equinox",(0,0,.742),(1.086,.69,.072),0,.047)
    box(s,"porcelain",(0,0,.776),(1.024,.647,.013))
    drum(s,"astragal",.072,.037,.725,12)
    drum(s,"ink",.263,0,.045,18,bevel=.012)
    for f in (-1,1):
        x=f*.322
        turn(s,"porcelain",[(0,.785),(.09,.785),(.123,.81),(.128,.819),(.111,.819),(.079,.796),(0,.796)],26,(x,0,0))
        for y in (-.148,.148):
            box(s,"rail",(x,y,.792),(.19,.018,.009))
        p=pt(f*.149,-.199,.785)
        turn(s,"clear",[(.039,0),(.006,.011),(.005,.084),(.037,.104),(.046,.163),(.04,.193)],20,p)
        box(s,"cedar",(f*.769,0,.434),(.468,.404,.086),0,.043)
        for y in (-.18,.18):
            for k in (-.181,.181):
                rod(s,"cedar",(f*.769+k,y,0),(f*.769+k*.961,y*.91,.416),.018,8)
            rod(s,"cedar",(f*.917,y,.422),(f*1.008,y,.891),.02,8)
        box(s,"cedar",(f*.981,0,.786),(.056,.413,.162),0,.022)
    for m,j in enumerate(list(range(-7,5))+list(range(14,24))):
        a=(j+.5)*tau/36
        at=pol(a,17.883,345.003)
        if not m: table=finish(s,"sky-restaurant",par,at,a)
        else: repeat(table,par,at,a)

# Assembly: relay
def relay(root):
    palette()
    par=node("relay",root,top_of_steel=497)
    def r(z): return shaft_radius(z)
    s=skin()
    banded(s,"galv-dark",5.172,15.464,385,.429,48)
    for j in range(12):
        a=j*2*BAY
        b=a+BAY
        p=pol(a,r(375),375)
        rod(s,"aijiro",p,pol(a,r(385),385),.575,24)
        for c in (-1,1):
            rod(s,"sora",pol(a,r(375),375),pol(a+c*BAY*2,r(385),385),.215,16)
        # Recessed service penthouse and ventilation banks.
        polar_box(s,"frit",b,14.929,379.659,7.994,.219,10.533)
        for k in range(19):
            polar_box(s,"socket",b,15.043,379.677,.037,.056,10.601,u=(k-9)*.419)
        if j%3!=1:
            for u in range(7):
                x=(u-3)*1.021
                polar_box(s,"galv-dark",b,15.046,380.957,.628,.079,5.891,u=x)
                for k in range(21):
                    polar_box(s,"galvanised",b,15.117,378.256+.266*k,.624,.177,.061,t=-.45,u=x)
        else:
            polar_box(s,"astragal",b,15.032,375.632,2.061,.112,2.499,u=1.917)
            polar_box(s,"rail",b,15.144,375.598,.097,.108,.797,u=1.271)
        for k in range(5):
            a1=a+2*BAY*(k+.5)/5
            for d in (-.122,.122):
                polar_box(s,"socket",a1,26.9,374.912,.063,.079,1.048,u=d)
            polar_box(s,"socket",a1,26.896,375.355,.409,.653,.37,.047,.39)
            polar_box(s,"guide",a1,27.231,375.482,.371,.068,.295,.023,.39)
        if j%3==0:
            rod(s,"galvanised",pol(a,27.211,374.286),pol(a,27.211,376.237),.082,12)
            drum(s,"beacon",.136,376.147,376.413,16,pol(a,27.211),.037)
        for h in range(385,435,5):
            p1=pol(a,r(h),h)
            p2=pol(a,r(h+5),h+5)
            p3=pol(a+BAY*2,r(h),h)
            p4=pol(a+BAY*2,r(h+5),h+5)
            rod(s,"aijiro",p1,p2,.493 if h<405 else .471,32)
            rod(s,"sora",p1,p3,.173,16)
            rod(s,"aijiro",*( (p1,p4) if not j%2 else (p3,p2) ),.273,21)
            if j%2==0:
                rib(s,"sora",a,5.31,h-.221,r(h),h-.221,.176,.243)
            for v in (-.463,.59):
                p=p1+Z*v
                ring(s,"clamp",.521,0,.039,24,6,p)
                for d in (-1,1):
                    polar_box(s,"socket",a,r(h)+.477,h+v,.112,.134,.092,u=d*.172)
        p=pol(a,r(435),435)
        rod(s,"sora",p,pol(a+2*BAY,r(435),435),.177,18)
        rod(s,"aijiro",p,pol(a,r(442.118),442.118),.476,30)
        for d in (-1,1):
            rod(s,"aijiro",p,pol(a+d*BAY,13.62,442.231),.377,26)
            rod(s,"sora",pol(a,r(430),430),pol(a+d*BAY,12.27,435),.218,21)
    finish(s,"tv-transfer",par)
    s=skin()
    for h in range(385,435,5):
        arcslab(s,"galv-dark",h-.109,h,5.419,9.795,pi+2*BAY,3*pi-2*BAY,40)
        for j in range(12):
            if j in (5,6): continue
            a=(j+.5)*BAY*2
            for k in range(4):
                polar_box(s,"galvanised" if k%3 else "seam",a,8.177,h+2.5,1.072,.116,4.969,u=1.091*(k-1.5))
            for z in (h+.387,h+4.756):
                polar_box(s,"seam",a,8.297,z,4.37,.116,.177)
        if not h%10:
            guard(s,-4*BAY,4*BAY,9.65,h,14,1.085,"galv-dark")
    finish(s,"upper-service",par)
    # Six small landing levels on each relay bank, complete with rear arms,
    # rain hoods, coax feeders, grating, winch and folding access rails.
    s=skin()
    for j in range(6):
        z=405.16+j*5
        R=r(z)
        polar_box(s,"galv-dark",0,R+1.138,z-.093,3.021,6.62,.167)
        for d in (-1,1):
            rib(s,"galv-dark",0,R-1.621,z-1.463,R+4.094,z-.171,.149,.211)
            polar_box(s,"galvanised",0,R+1.139,z+.021,.132,6.632,.184,u=1.463*d)
            for h in (.42,.867,1.092):
                rod(s,"rail",(1.483*d,-R+2.133,z+h),(1.483*d,-R-4.476,z+h),.019,8)
            for k in range(5):
                polar_box(s,"galvanised",0,R+1.149+1.61*(k-2),z+.536,.047,.048,1.103,u=1.48*d)
            polar_box(s,"galvanised",0,R+4.437,z+.533,.047,.059,1.173,u=1.48*d)
            rail=pt(.798*d,-R-.281,z+.929)
            rod(s,"galvanised",rail,(d*.592,-R-2.938,z+.432),.059,8)
            rod(s,"galvanised",rail,(d*.592,-R-2.938,z+1.413),.053,8)
        for k in range(41):
            polar_box(s,"clamp",0,R-2.046+k*.158,z+.004,2.829,.025,.012)
        p=pt(0,-R-2.853,z)
        turn(s,"socket",[(1.041,0),(1.09,.113),(1.031,.259)],28,p)
        turn(s,"metal-panel",[(1.01,.244),(1.027,.435),(.945,1.676),(.895,1.836),(.767,1.996),(.502,2.17),(.235,2.229),(0,2.245)],32,p)
        for m,z1 in enumerate((.26,.55,1.18,1.68)):
            ring(s,"clamp",1.039-.031*m,z1,.024,28,6,p)
        for k in range(10):
            a=k*tau/10
            rod(s,"seam",p+pol(a,1.032,.368),p+pol(a,.953,1.644),.009,7)
        pipe(s,"rubber",[p+pt(.223,.378,1),p+pt(.117,1.342,1),pt(.964,-R+.178,z+1.953),pt(1.121,-R+2.101,z+2.267)],.036,8)
    bank=finish(s,"service-bank",par,az=136*D)
    for a in (17,63,118,219,248):
        repeat(bank,par,az=D*a)
    s=skin()
    for h in (395.16,400.16):
        a=248*D
        R=r(h)
        polar_box(s,"galv-dark",a,R+1.138,h-.093,3.021,6.62,.167)
        for d in (-1,1):
            beam(s,"clamp",pol(a,R-1.21,h-1.531,1.217*d),pol(a,R+3.998,h-.189,1.217*d),.143,.231)
            for k in range(5):
                polar_box(s,"galvanised",a,R-1.997+k*1.601,h+.573,.077,.061,1.11,u=d*1.412)
            for k in (.27,.69,1.094):
                rod(s,"rail",pol(a,R-2,h+k,d*1.412),pol(a,R+4.413,h+k,d*1.412),.024,8)
    for a in (10,75,90,122,165,194,222,252,265,312):
        z=392.15
        u=a*D
        p=pol(u,r(z)+.78,z)
        beam(s,"galvanised",p-pol(u,2.419),p,.137,.154)
        for i in range(2):
            polar_box(s,"galvanised",u,r(z)-.5,z+2*(i-.5),4.716,1.421,.114)
            polar_box(s,"seam",u,r(z)+.083,z+2*(i-.5)+.196,4.716,.133,.297)
    finish(s,"relay-balconies",par)
    s=skin()
    for h in (392,391.475):
        for j in range(12):
            if j not in ((0,2,4,6,8,10) if h==392 else (1,3,5,8,11)): continue
            a=(j+.5)*tau/12-2*D
            p=pol(a,r(h)+.884,h)
            rod(s,"clamp",p-pol(a,2.674),p,.169,16)
            rod(s,"socket",p-pol(a,.35),p+pol(a,.16),1.263,40)
            rod(s,"sora",p+pol(a,.149),p+pol(a,.22),1.21,40)
            for q in range(24):
                w=p+1.224*(ort(a)*sin(tau*q/24)+Z*cos(tau*q/24))
                rod(s,"rail",w,w+pol(a,.199),.024,6)
            for f in (-1,1):
                rod(s,"galvanised",p-Z*.607,pol(a+f*BAY,r(h),h-1.488),.061,9)
    finish(s,"round-relays",par)

# Assembly: helix
def helix(root):
    palette()
    par=node("galleria",root,lower=445,upper=450,length=114,mean_radius=PATH)
    # Measure on the sloping centreline. The lower panes continue under
    # the overhang, behind the brushed metal nosing and the handrails.
    def zz(i): return 445+5*max(0,min(1,i/72))
    def point_at(i,r,h): return pol(START+i*D*5,r,zz(i)+h)
    s=skin()
    glazing=[(18.22,-.872),(19.206,-.26),(19.696,.603),
             (19.862,1.543),(19.62,2.451),(18.97,3.241),(18.059,3.783)]
    mullion=[(17.942+1.653*cos(t),1.479+2.038*sin(t)) for t in circle(-1.231,1.491,16)]
    az=[START+i*5*D/8 for i in range(-24,601)]
    floor=[zz(i/8) for i in range(-24,601)]
    spiral(s,"galvanised",[(15.487,-.073),(18.918,-.073),
           (18.624,-.875),(18.283,-.933),(15.488,-.632)],az,floor,True)
    spiral(s,"stone",[(15.461,0),(18.946,0),(18.946,-.083),(15.461,-.083)],az,floor,True)
    spiral(s,"sora",[(18.114,3.719),(18.103,3.903),(15.391,3.943),(15.384,3.219)],az,floor,True)
    for r in (16.72,18.08):
        spiral(s,"seam",[(r,-.002),(r+.013,.001)],az,floor)
    for i in range(-3,75):
        a,b=START+i*D*5,START+(i+1)*D*5
        z=zz(i)
        h=zz(i+1)
        radial_beam=[(15.747,3.331),(17.013,3.368),(18.131,3.307)]
        # Clear part of the barrel and six independent transoms. Each sash
        # is hinged to a circular white rib by four pairs of small cleats.
        spiral(s,"galleria",glazing[::-1],[a,b],[z,h])
        for j,(r,t) in enumerate(glazing):
            beam(s,"silicone",pol(a,r,z+t),pol(b,r,h+t),.065,.088)
            beam(s,"astragal",pol(a,r+.03,z+t),pol(b,r+.03,h+t),.048,.054)
        tube(s,"silicone",[pol(a,r,z+t) for r,t in glazing],.067,10)
        tube(s,"rail",[pol(a,r+.046,z+t) for r,t in glazing],.029,8)
        tube(s,"porcelain",[pol(a,r,z+t) for r,t in mullion],.087,18)
        for k in range(1,6):
            r,t=glazing[k]
            q=pt(r-17.942,0,t-1.479).normalized()
            p=pol(a,r,z+t)
            p1=p-pol(a,q.x*.316,q.z*.36)
            beam(s,"silicone",p,p1,.057,.08)
            for u in (-.054,.054):
                rod(s,"clamp",p1+ort(a)*u,p+ort(a)*u,.014,8)
                rod(s,"astragal",p1+ort(a)*u,p1+ort(a)*(1.6*u),.042,6)
        if i%3==0:
            rib(s,"aijiro",a,14.176,z-.718,18.556,z-.313,.213,.281)
        if 0<=i<72:
            inner=[(15.612+.113*t*t,.04+t*1.715) for t in circle(0,1,7)]
            inner.extend((15.725+1.521*(1-cos(t)),1.755+1.449*sin(t)) for t in circle(.108,pi/2,13))
            for r in (17.733,18.207):
                inner.append((r,3.204))
            spiral(s,"porcelain",inner[::-1],[a,(a+b)*.5,b],[z,(z+h)*.5,h],smooth=True)
            tube(s,"seam",[pol(a,r+.001,z+t-.004) for r,t in inner],.009,7)
            tube(s,"rail",[pol(a,16.043,z+.22),pol(a,16.043,z+.912)],.042,12)
            polar_box(s,"sora",a,16.043,z+.157,.185,.183,.332,.023)
            polar_box(s,"socket",a,16.043,z+.465,.105,.13,.4,.017)
        else:
            spiral(s,"porcelain",radial_beam,[a,b],[z,h])
        # Integral downlights, tangent handrails and two transparent guards.
        c=(a+b)*.5
        p=pol(c,17.663)
        drum(s,"galv-dark",.105,(z+h)*.5+3.137,(z+h)*.5+3.235,24,p,.014)
        drum(s,"lamp",.078,(z+h)*.5+3.133,(z+h)*.5+3.146,16,p)
        polar_box(s,"rail",a,18.91,z+.619,.071,.111,1.249,.019)
        polar_box(s,"metal-panel",a,18.922,z+.068,.221,.209,.144,.015)
        for t in (.19,.52,.848,1.12):
            rod(s,"rail",pol(a,18.81,z+t),pol(a,18.986,z+t),.026,10)
        spiral(s,"clear",[(18.971,1.198),(18.971,.131)],[a,b],[z,h])
        for u in (-.058,.058):
            drum(s,"clamp",.026,z+.135,z+.165,8,pol(a,18.923,0,u))
    for r,t,w in [(18.862,1.23,.048),(18.815,1.088,.035),(18.809,.834,.03),
                  (18.815,.521,.018),(18.834,.185,.033),(16.044,.938,.04)]:
        tube(s,"rail",[point_at(i/6,r,t) for i in (range(433) if r<17 else range(-18,451))],w,12)
    for i in (-3,75):
        a=START+i*5*D
        z=zz(i)
        solid(s,"inclined",[pol(a,r,z+h) for r,h in [(15.49,-.611)]+glazing+[(15.49,3.586)]])
        for j in range(4):
            polar_box(s,"astragal",a,15.61+j*.95,z+1.573,.105,.102,3.801)
        for t in (.622,1.492,2.442):
            rib(s,"astragal",a,15.278,z+t,19.604,z+t,.091,.073)
    finish(s,"glass-helix",par)

# Assembly: sorakara
def sorakara(root):
    palette()
    par=node("sorakara",root,highest_platform=451.2)
    s=skin()
    for z,ro in [(442.16,14.731),(445,15.56),(450,11.388),(455,15.728)]:
        banded(s,"metal-panel",5.144,ro,z,.338)
        if z<451: banded(s,"slate",5.431,ro-.061,z+.00054,.067)
    turn(s,"metal-panel",[(14.37,441.834),(15.583,444.972)],144,smooth=False)
    banded(s,"socket",14.281,15.502,445,.193)
    # A core of twelve steel pipes and twenty-four perimeter posts.
    for i in range(24):
        a=i*BAY
        if i%2==0:
            rod(s,"aijiro",pol(a,shaft_radius(442.118),442.118),pol(a,shaft_radius(465),465),.397,32)
            rod(s,"aijiro",pol(a,shaft_radius(442.118),442.118),pol(a+BAY,15.432,445),.264,24)
            rod(s,"aijiro",pol(a,shaft_radius(442.118),442.118),pol(a,15.432,445),.294,24)
            rod(s,"aijiro",pol(a,shaft_radius(442.118),442.118),pol(a-BAY,15.432,445),.264,24)
            for z in (445,450,455):
                ring(s,"seam",.41,z,.042,28,6,pol(a,shaft_radius(z)))
        rod(s,"porcelain",pol(a,15.433,444.621),pol(a,15.431,455.977),.221,28)
        rod(s,"aijiro",pol(a,12.781,442.159),pol(a,15.433,444.994),.139,21)
        rib(s,"aijiro",a,15.431,455.891,shaft_radius(461.193),461.193,.216,.339)
        for j in range(6):
            rib(s,"socket",a+j*BAY/6,14.357,441.816,15.56,444.933,.023,.052)
        for z in (445,450):
            if i in (10,11,12,13): continue
            p=a+.5*BAY
            polar_box(s,"porcelain",p,5.235,z+2.312,1.407,.069,4.608)
            polar_box(s,"socket",p,5.28,z+.13,1.437,.151,.273)
        if i in (11,13):
            for h in (445,450):
                glazedoor(s,a,9.968,h,2.643)
                for f in (-1,1):
                    polar_box(s,"socket",a,9.916,h+1.89,1.166,.199,3.966,u=f*2.07)
                    polar_box(s,"ink",a,10.021,h+1.591,.261,.038,.742,u=f*1.754)
                    polar_box(s,"guide",a,10.055,h+1.754,.093,.021,.123,u=f*1.754)
                polar_box(s,"ash",a,9.931,h+3.422,5.326,.156,1.571)
                lettering(s,"lamp",str(h),pol(a,10.049,h+3.04),ort(a),Z,.37)
            for k in (-1,1):
                rib(s,"metal-panel",a+k*BAY,5.167,449.889,10.344,449.889,.17,9.836)
        if i<7 or i>12:
            polar_box(s,"clamp",a,8.333,447.826,.076,3.084,5.601)
    finish(s,"upper-deck-core",par)
    # The glass appears above the helical roof. Return panels at the two
    # landings seal the break in the inner cylinder, out of the walking path.
    s=skin()
    glass=skin()
    def radius(z): return 16.06+(z-450)*.317
    for i in range(72):
        a=START+D*5*i
        b=a+D*5
        c=.5*(a+b)
        z1=445+5*i/72
        z2=z1+5/72
        if i<3:
            z1=z2=450
        # Opaque cladding stops at the gallery cut-outs.
        for h in (445,450):
            if (h==445 and i>68) or (h==450 and i<3): continue
            if h==445:
                turn(s,"frit",[(15.522,h),(15.522,449.677)],1,arc=(a,b),smooth=False)
            else:
                spiral(s,"ash",[(15.398,1),(15.398,0)],
                       [a,b],[h,h])
                solid(s,"frit",[pol(a,15.391,h),pol(b,15.391,h),
                    pol(b,15.391,max(451.001,z2+3.836)),pol(a,15.391,max(451.001,z1+3.836))])
        f1,f2=z1+3.843,z2+3.843
        solid(s,"socket",[pol(a,15.421,f1),pol(a,radius(f1),f1),pol(b,radius(f2),f2),pol(b,15.421,f2)])
        solid(glass,"inclined",[pol(a,radius(f1),f1),pol(b,radius(f2),f2),
              pol(b,radius(454.543),454.543),pol(a,radius(454.543),454.543)])
        for u,v in [(f1,454.543),(454.543,458.117)]:
            rib(s,"silicone",a,radius(u)-.026,u,radius(v)-.026,v,.148,.239)
            rib(s,"astragal",a,radius(u)+.061,u,radius(v)+.061,v,.077,.111)
            for h in (u+.19,v-.239):
                bolt(s,"rail",a,radius(h)+.119,h,.022,.044,.019)
        # Alternating transparent slots behind service louvers.
        polar_box(s,"metal-panel" if (i+3)%18<9 or i%2==0 else "galv-dark",a,13.478,461.184,1.182,.138,6.167)
        polar_box(s,"clamp",a,13.551,461.202,.039,.119,6.231,u=.57)
        if (i+3)%18>=9 and i%2:
            for j in range(17):
                polar_box(s,"seam",a,13.572,459.321+j*.191,1.149,.275,.052,t=.38)
    cone(s,"metal-panel",454.517,458.119,(radius(454.517),radius(458.119)),72)
    cone(s,"galv-dark",454.246,454.567,(radius(454.246),radius(454.567)),72,.017)
    banded(s,"astragal",13.337,18.682,458.145,.231,144)
    banded(s,"metal-panel",5.194,13.652,464.311,.384)
    banded(s,"galvanised",12.911,13.727,463.138,1.272)
    guard(s,0,tau,13.318,464.31,72,1.031)
    for j in range(12):
        a=j*BAY*2
        rod(s,"aijiro",pol(a,shaft_radius(458.173),458.173),pol(a+BAY*2,shaft_radius(464.389),464.389),.253,19)
        for r in (5.134,9.712):
            rib(s,"sora",a,r,464.221,r,465,.214,.363)
    finish(s,"upper-skin",par)
    finish(glass,"upper-glass",par)

# Assembly: summit_walk
def summit_walk(root):
    palette()
    par=node("return-ramp",root)
    s=skin()
    # Transfer gallery behind the outer glass, climbing 1.2 metres over
    # 88 degrees on each side of the highest point. Flat at lift landings.
    az=circle(0,tau,720)
    zs=[summit(a) for a in az]
    spiral(s,"porcelain",[(11.36,0),(15.579,0),(15.579,-.327),(11.36,-.327)],az,zs,True)
    spiral(s,"galvanised",[(11.478,-.121),(11.478,-1.393)],az,zs)
    for r in (11.628,14.79):
        spiral(s,"seam",[(r,.001),(r+.041,.001)],az,zs)
    for r,h in [(11.51,.986),(14.919,1.154)]:
        angles=circle((190 if r<13 else 135)*D,(420 if r<13 else 480)*D,452)
        for t in (.127,.797,h):
            tube(s,"rail",[pol(a,r,summit(a)+t) for a in angles],.035 if t>.4 else .028,12)
        for a in angles[::4]:
            z=summit(a)
            polar_box(s,"rail",a,r,z+h/2,.061,.053,h,.011)
            polar_box(s,"metal-panel",a,r,z+.045,.14,.121,.087,.011)
        spiral(s,"clear",[(r-.017,h-.027),(r-.017,.13)],angles,[summit(a) for a in angles])
    for j in range(72):
        a=D*5*(j+.5)
        h=summit(a)
        rib(s,"socket",a,11.449,h-.0208,15.379,h-.0208,.013,.0433)
        lamps(s,a,12.196,454.413,.73)
        lamps(s,a,14.248,454.416,.53)
        if 126<j*5<190:
            lamps(s,a,13.051,449.391,.787)
        if j%3==0:
            rib(s,"metal-panel",a,10.331,454.64,15.584,454.64,.097,.103)
    for r in (12.496,14.841):
        ring(s,"seam",r,454.619,.053,144,8)
    # Sorakara marker: illuminated circular glass surround and plated letters.
    a=300*D
    p=pol(a,11.907)
    drum(s,"socket",.517,451.174,454.618,64,p,.077)
    for j in range(15):
        z=451.237+j*.227
        ring(s,"guide",.52,z,.017,56,8,p)
        ring(s,"seam",.528,z+.047,.012,56,7,p)
    for n in range(12):
        t=n*tau/12
        v=p+pol(t,.588)
        rod(s,"rail",v+Z*451.164,v+Z*454.651,.018,8)
    polar_box(s,"ipanel",a,12.543,452.862,1.134,.102,.846,.042)
    polar_box(s,"ink",a,12.591,452.881,1.07,.053,.796,.045)
    lettering(s,"guide","451.2",pol(a,12.638,452.936),ort(a),Z,.235,.077,.843)
    lettering(s,"lamp","SORAKARA",pol(a,12.638,452.649),ort(a),Z,.077)
    for r in (.586,.629,.694):
        ring(s,"guide",r,451.207,.018,48,9,p)
    finish(s,"summit-landing",par)
    # The radial panels flank, never traverse, the two landings.
    s=skin()
    for a,h in ((112.5*D,445),(127.5*D,450)):
        arcslab(s,"porcelain",h-.227,h,14.973,16.134,a-7.5*D,a+7.5*D,16)
        for c in (a-7.5*D,a+7.5*D):
            rib(s,"frit",c,14.967,h+1.578,16.036,h+1.578,.109,3.159)
        polar_box(s,"way",a,15.465,h+2.732,2.757,.141,.476,.023)
        polar_box(s,"guide",a,15.542,h+2.738,1.963,.031,.077)
    finish(s,"galleria-turns",par)

# Assembly: crown_truss
def crown_truss(root):
    palette()
    par=node("transmission",root,roof=497)
    s=skin()
    def R(z): return shaft_radius(z)
    # The upper steelwork lands on the twelve posts of the core.
    for j in range(12):
        a=2*j*BAY
        c=a+2*BAY
        for i in range(6):
            h=464.268+5.4*i
            p=pol(a,R(h),h)
            q=pol(c,R(h),h)
            v=pol(a,R(h+5.4),h+5.4)
            w=pol(c,R(h+5.4),h+5.4)
            rod(s,"aijiro",p,v,.395,36)
            rod(s,"sora",p,q,.148,16)
            rod(s,"aijiro",*((p,w) if j%2 else (q,v)),.234,24)
            for h1 in (.27,4.884):
                ring(s,"socket",.403,0,.024,28,6,p+Z*h1)
                for d in (-.11,.11):
                    polar_box(s,"sora",a,R(h)+.379,h+h1,.058,.081,.072,u=d)
            if j%2==0:
                rod(s,"aijiro",pol(a,3.365,h-1.214 if i else h),
                    p,.192,18)
            if i<3 or i==5:
                rib(s,"socket",a,3.491,h-.148,R(h),h-.148,.117,.219)
            if i<3:
                for k in range(4):
                    polar_box(s,"metal-panel",a+BAY,8.171,h+2.696,1.102,.109,5.377,u=(k-1.5)*1.091)
                polar_box(s,"clamp",a+BAY,8.227,h+.155,4.411,.134,.301)
        for h in (480.46,496.66):
            rod(s,"sora",pol(a,R(h),h),pol(c,R(h),h),.173,16)
        for k in range(3):
            u=a+(k+.5)*2*BAY/3
            polar_box(s,"socket",u,9.291,497.26,.184,1.126,.193)
            drum(s,"galvanised",.039,497.336,498.546,14,pol(u,9.712))
        p=pol(a,4.329,464.126)
        rod(s,"socket",p,p+Z*16.31,.214,16)
        rod(s,"aijiro",p+16.311*Z,pol(a,2.511,493.14),.19,22)
    for z,r in ((464.339,8.176),(469.668,8.176),(475.068,8.176),
                (480.47,8.31),(485.855,5.763),(491.26,5.516),(497,11.143)):
        banded(s,"galv-dark",3.151,r,z,.194,72)
        if z>=480.47:
            guard(s,0,tau,r-.168,z,36,1.104)
    finish(s,"mast-table",par)
    # Current sensor at GL+497. A thick split torus and narrow return
    # conductor leave space for a terminal and instrument enclosure.
    s=skin()
    for j in range(36):
        a=tau*j/36
        rib(s,"galvanised",a,2.873,496.539,11.131,496.539,.197,.562)
        rib(s,"socket",a,3.461,496.276,9.915,496.276,.241,.149)
        if j%3==0:
            rib(s,"sora",a,R(493.833),493.833,11.02,496.689,.119,.137)
            polar_box(s,"socket",a,10.706,497.11,.183,.27,.21)
            rod(s,"clamp",pol(a,10.657,497),pol(a,10.799,499.18),.058,12)
            if j%9==0:
                drum(s,"beacon",.15,499.054,499.273,16,pol(a,10.797),.051)
    for r in (3.696,6.38,8.994,11.135):
        banded(s,"seam",r-.096,r+.039,496.922,.69,108)
    for z,r,w,k in ((497.56,3.527,.072,"rubber"),(497.432,3.527,.026,"pipe-blue"),
                    (497.512,3.233,.043,"galvanised")):
        ring(s,k,r,z,w,156,16,arc=(.036,tau-.029))
    for j in range(48):
        a=(j+.5)*tau/48
        polar_box(s,"socket",a,3.46,497.183,.071,.521,.36)
        polar_box(s,"clamp",a,3.511,497.441,.094,.19,.209,.017)
    polar_box(s,"galvanised",0,3.524,497.547,.512,.429,.301,.032)
    box(s,"socket",(.084,-4.159,497.531),(1.271,.613,1.042),0,.064)
    box(s,"astragal",(.084,-4.478,497.593),(1.071,.054,.769),0,.023)
    for h in (.139,.262,.385,.508):
        box(s,"seam",(-.093,-4.521,497.231+h),(.62,.082,.046))
    pipe(s,"rubber",[(0,-3.716,497.578),(.12,-3.822,497.461),(.233,-4,497.439)],.028,14)
    finish(s,"rogowski-ring",par)

# Assembly: gain_mast
def gain_mast(root):
    palette()
    par=node("gain-mast",root,posts=6,width=6)
    s=skin()
    for i in range(6):
        a=i*tau/6
        b=a+tau/6
        for j in range(27):
            h=485+5*j
            p=pol(a,2.492,h)
            q=pol(b,2.492,h)
            rod(s,"aijiro",p,p+Z*5,.508,32)
            rod(s,"sora",p,q,.146,16)
            rod(s,"sora",p,q+5*Z,.17,18)
            if j<5 or j>23 or 8<j<12:
                rod(s,"sora",q,p+5*Z,.108,16)
            for z in (h+.541,h+4.453):
                ring(s,"socket",.521,z,.023,28,7,pol(a,2.492))
                polar_box(s,"clamp",a,3.037,z,.222,.244,.097)
                for f in (-1,1):
                    bolt(s,"galvanised",a,3.144,z,.026,.024,.061*f)
            for z in (h+1.303,h+3.677):
                polar_box(s,"seam",a,2.045,z,.952,.124,.126)
        # Coax risers inside the hexagon and two lines at the outside ears.
        for u in range(-2,3):
            p=pol(a,1.924,481,u*.142)
            rod(s,"ipanel",p,p+Z*139,.062,10)
        for f in (-.793,.793):
            p=pol(a,2.44,483,f)
            rod(s,"clamp",p,p+Z*137,.048,10)
        for z in range(486,618,4):
            polar_box(s,"clamp",a,1.895,z,.871,.24,.073)
            polar_box(s,"galvanised",a,2.419,z,1.741,.202,.059)
        rod(s,"sora",pol(a,2.492,485),pol(a,4.366,480.373),.396,27)
    finish(s,"six-chords",par)
    s=skin()
    # A protected internal ladder and cage follow the mast to the damper floor.
    for d in (-1,1):
        box(s,"socket",(.33*d,.737,549.991),(.059,.091,139.772))
        for j in range(70):
            box(s,"clamp",(.33*d,1.21,480.518+j*2),(.054,.86,.121))
    for j in range(461):
        h=480.566+.302*j
        rod(s,"galvanised",(-.321,.704,h),(.321,.704,h),.024,10)
    for j in range(115):
        h=480.86+1.208*j
        ring(s,"galvanised",.51,h,.019,18,6,(0,.192,0),(-2.263,2.263))
    for a in (-2.263,-1.091,0,1.091,2.263):
        p=pt(0,.192,480.917)+pol(a,.514)
        rod(s,"socket",p,p+138*Z,.016,8)
    finish(s,"internal-ladder",par)

# Assembly: broadcast
def broadcast(root):
    palette()
    par=node("broadcast",root,tv_panels=640,stacks=4,sides=20)
    # Four TV banks with two four-high arrays on each of the twenty faces.
    # A single 400 x 1500 mm radome is instanced; the rail and backplate
    # are separate parts so a panel can be replaced in the source file.
    s=skin()
    box(s,"porcelain",(0,0,0),(.4,.279,1.5),0,.082)
    box(s,"sora",(0,.127,0),(.389,.036,1.482),0,.013)
    for h in (-.598,.598):
        for x in (-.146,.146):
            rod(s,"socket",(x,.143,h),(x,.172,h),.018,6)
        box(s,"clamp",(0,.186,h),(.346,.072,.051))
    rod(s,"galvanised",(0,.14,0),(0,.32,0),.052,12)
    v=skin()
    for x in (-.317,.317):
        box(v,"galvanised",(x,-4.052,4.68),(.104,.137,7.963))
        box(v,"galv-dark",(x,-4.135,4.68),(.426,.035,7.743))
        rod(v,"rubber",(x,-3.832,1.016),(x,-3.832,8.284),.042,8)
        for k in range(4):
            z=1.832+k*1.827
            box(v,"clamp",(x,-4.209,z),(.354,.131,1.284),0,.047)
            pipe(v,"rubber",[(x,-4.38,z),(x,-3.838,z-.06),(x,-3.832,z-.365)],.022,8)
            for d in (-.719,.719):
                box(v,"socket",(x,-4.189,z+d),(.237,.086,.101))
                for f in (-.087,.087):
                    bolt(v,"rail",0,4.207,z+d,.023,.046,x+f)
    for h in (1.043,2.923,4.763,6.615,8.124):
        box(v,"galvanised",(0,-3.903,h),(1.249,.143,.148))
        for d in (-1,1):
            beam(v,"socket",(d*.157,-2.272,h),(d*.561,-3.811,h),.086,.094)
    for j in range(4):
        h=576.682+9.752*j
        for i in range(20):
            a=i*tau/20
            if not (j or i): carrier=finish(v,"tv-backplane",par,at=(0,0,h),az=a)
            else: repeat(carrier,par,(0,0,h),a)
            for k in range(4):
                for f in (-1,1):
                    p=pol(a,4.482,h+1.832+k*1.827,.317*f)
                    if not (j or i or k) and f<0: panel=finish(s,"uhf-panel",par,p,a)
                    else: repeat(panel,par,p,a)
    # The lowest TV row has three short heads per bracket and an extra
    # tier on its western face.
    for i in range(12):
        a=i*tau/12
        n=3 if i==9 else 2
        s=skin()
        for j in range(n):
            h=563.716+(j-(n-1)/2)*1.301
            polar_box(s,"clamp",a,4.46,h,2.087,.206,1.261,.063)
            for d in (-.668,0,.668):
                polar_box(s,"ivory",a,4.727,h,.463,.387,.986,.172,u=d)
                rod(s,"socket",pol(a,3.427,h,d),pol(a,4.657,h,d),.112,12)
                polar_box(s,"galvanised",a,3.326,h,.133,1.89,1.067,u=d)
            polar_box(s,"galv-dark",a,3.809,h,2.136,.131,.179)
        finish(s,"mx-sector",par)
    # FM, two open grid belts, four by nine positions apiece.
    s=skin()
    for y in (4.332,4.593):
        for x in (-1.477,0,1.477):
            box(s,"aijiro",(x,-y,0),(.067,.058,3.919))
        for z in (-1.952,-.83,0,.83,1.952):
            box(s,"metal-panel",(0,-y,z),(2.981,.099,.072))
    for q in range(-4,5):
        rod(s,"socket",(q*.327,-4.425,-1.906),(q*.327,-4.425,1.906),.016,8)
    for q in range(-12,13):
        rod(s,"seam",(-1.464,-4.414,q*.154),(1.464,-4.414,q*.154),.016,8)
    for x in (-.497,.497):
        box(s,"sora",(x,-5.377,0),(.077,.088,2.414))
        for z in (-1.162,1.162):
            beam(s,"sora",(x,-5.351,z),(x,-4.486,z),.072,.07)
            box(s,"sora",(0,-5.377,z),(1.086,.071,.07))
    for z in (-1.662,0,1.662):
        for d in (-1,1):
            box(s,"galvanised",(d*1.387,-3.455,z),(.093,1.941,.117))
        box(s,"socket",(0,-3.479,z),(2.811,.243,.107))
    rod(s,"rail",(0,-4.371,0),(0,-5.689,0),.091,14)
    box(s,"ivory",(0,-5.688,0),(.493,.323,1.241),0,.143)
    for j in range(2):
        for k in range(4):
            p=Z*((508.431,542.435)[j]+4.042*k+2.021)
            for i in range(9):
                a=i*tau/9+(j-.5)*D*10
                if j+k+i==0: src=finish(s,"fm-grid",par,p,a)
                else: repeat(src,par,p,a)

# Assembly: antenna_walks
def antenna_walks(root):
    palette()
    par=node("antenna-walks",root)
    # Perforated catwalks above each array, with a discontinuous outer
    # safety net supported on angle brackets.
    for z,r in ((507.82,6.553),(525.2,6.558),(541.84,6.635),(559.34,6.727),
                (560.824,5.444),(566.426,6.144),(576.682,5.912),(586.434,5.912),
                (596.186,5.912),(605.938,5.912),(615.69,5.912)):
        s=skin()
        for n in range(40):
            a=tau*n/40
            arcslab(s,"seam",z-.072,z,3.138,r-.061,a+.006,a+.143,3)
            rib(s,"galv-dark",a,2.362,z-.174,r,z-.174,.113,.214)
            if n%2==0:
                rib(s,"galvanised",a,2.369,z-1.168,3.936,z-.307,.123,.135)
            for j in range(4):
                rib(s,"galvanised",a+(j+.5)*tau/160,3.18,z-.004,r-.138,z-.004,.027,.014)
            if n%10==1:
                polar_box(s,"seam",a,r-.311,z+.585,.617,.307,1.118,.035)
                polar_box(s,"galv-dark",a,r-.146,z+.558,.494,.062,.971,.025)
        for t in (3.089,r-1.1,r-.073):
            banded(s,"galvanised",t-.061,t+.061,z+.026,.356,80)
        guard(s,0,tau,r-.131,z,40,1.108,"galvanised")
        finish(s,"maintenance-deck",par)
    s=skin()
    for lo,hi,r in ((507.96,525.16,6.557),(541.91,559.24,6.673),
                    (566.432,576.521,6.053),(576.841,615.604,5.927)):
        for j in range(40):
            a=tau*j/40
            for dx in (0,.059):
                rod(s,"galvanised",pol(a+dx,r,lo),pol(a+dx,r,hi),.013 if dx==0 else .006,6)
        for h in range(1,int(hi-lo)):
            ring(s,"seam",r,lo+h,.006,80,5)
    finish(s,"safety-net",par)

# Assembly: dampers
def dampers(root):
    palette()
    par=node("tip",root,altitude=634)
    # MHI's 6 x 6 x 4.2 m envelopes. Floor and gallery are separate from
    # the pendulum frame and springs. Internal profiles estimated from
    # photographs; the different weights are represented by the plate stack.
    for i,z in enumerate((620,625)):
        g=node("damper",par,(0,0,z),mass_tonnes=(40,25)[i])
        s=skin()
        for d in (-1,1):
            for x in (-1,1):
                box(s,"socket",(2.811*x,1.977*d,.092),(.378,2.046,.184))
                box(s,"metal-panel",(1.977*x,2.809*d,.092),(2.046,.382,.184))
                for k in range(5):
                    for p in (pt(2.798*x,(1.362+k*.36)*d,0),pt((1.362+k*.36)*x,2.798*d,0)):
                        drum(s,"rail",.037,.154,.213,6,p)
        drum(s,"galv-dark",1.887,0,.155,64,bevel=.044)
        drum(s,"seam",1.634,.15,.229,72,bevel=.023)
        for j in range(28):
            a=j*tau/28
            drum(s,"clamp",.049,.219,.3,6,pol(a,1.511))
        turn(s,"metal-panel",[(1.486,.227),(1.222,.773),(1.062,.813)],12,smooth=False)
        turn(s,"ink",[(1.062,.806),(.926,1.31)],12)
        oval(s,"seam",(0,0,1.287),(.678,.678,.583),32,18)
        rod(s,"galvanised",(-.759,0,1.27),(.762,0,1.27),.166,24)
        rod(s,"clamp",(0,-.767,1.27),(0,.767,1.27),.186,24)
        for j in range(4):
            a=pi*j/2
            for d in (-.651,.651):
                p,q=pol(a,1.157,1.35,d),pol(a,2.715,1.018,d)
                rod(s,"rail",p,q,.079,18)
                rod(s,"ipanel",p.lerp(q,.52),q,.152,18)
                rod(s,"socket",p.lerp(q,.86),q,.166,18)
                a1=ort(a)
                tube(s,"galvanised",[p.lerp(q,t*.493)+.138*(Z*cos(14*pi*t)+a1*sin(14*pi*t))
                     for t in circle(0,1,104)],.029,8)
                polar_box(s,"metal-panel",a,2.693,.687,.418,.429,1.211,.059,u=d)
                for f in (-1,1):
                    bolt(s,"galvanised",a,2.863,1.039,.068,.082,d+f*.102)
            polar_box(s,"galv-dark",a,2.593,.2,5.25,.532,.231)
            polar_box(s,"socket",a,2.776,1.31,5.19,.301,.159)
            for f in (-1,1):
                polar_box(s,"aijiro",a,2.53,.853,.124,.124,1.32,u=f*2.532)
                polar_box(s,"aijiro",a,2.531,1.61,5.143,.082,.062)
            polar_box(s,"clamp",a,1.244,1.738,2.536,.188,.647,.02)
            for k in range(6):
                x=(k-2.5)*.41
                bolt(s,"ash",a,1.343,1.76,.144,.023,x,22)
                bolt(s,"seam",a,1.362,1.76,.086,.015,x,16)
        box(s,"galvanised",(0,0,1.486),(2.574,2.574,.215),0,.033)
        box(s,"socket",(0,0,2.063),(2.863,2.863,.182),0,.031)
        for j in range(10 if not i else 6):
            box(s,"metal-panel" if j%3 else "sora",(0,0,3.934-.166*j),
                (3.264,3.264,.156),0,.031)
        box(s,"astragal",(0,0,2.591),(2.593,2.593,.912))
        box(s,"aijiro",(0,0,4.085),(3.571,3.571,.19),0,.048)
        for f in (-1,1):
            for d in (-1,1):
                p=pt(1.683*f,1.682*d,0)
                rod(s,"clamp",p+Z*2.052,p+Z*4.2,.059,16)
                for h in (2.176,3.665,4.033): drum(s,"rail",.091,h,h+.053,8,p)
                beam(s,"galvanised",pt(1.131*f,1.131*d,1.761),p+Z*2.722,.132,.164)
        finish(s,"inverted-pendulum",g)
    s=skin()
    for z in (620,625,630.041):
        drum(s,"socket",4.903,z-.318,z,96)
        for r in (3.892,4.517):
            banded(s,"seam",r-.054,r+.036,z+.011,.065)
        for i in range(12):
            a=i*pi/6
            rib(s,"galv-dark",a,1.756,z-.434,4.982,z-.434,.217,.268)
            if z<630:
                lamps(s,a,3.478,z+4.462,.811)
    for j in range(12):
        a=j*tau/12
        for r,z,t in ((6.432,620,5.945),(7.692,630.182,6.413)):
            rod(s,"galvanised",pol(a,4.611,z-.421),pol(a,r,z-.335),.094,14)
            rod(s,"galv-dark",pol(a,t,z-.14),pol(a+2*BAY,t,z-.14),.111,14)
        rod(s,"galv-dark",pol(a,2.461,615.831),pol(a,5.631,619.819),.176,14)
        rod(s,"galv-dark",pol(a,6.213 if j<3 else 4.682,620.098),pol(a,7.536,629.975),.142,16)
        rod(s,"clamp",pol(a,4.901,619.86),pol(a,4.901,630),.091,16)
        rod(s,"galv-dark",pol(a,4.433,620),pol(a,4.433,630),.094,16)
        for k in (625.349,626.71):
            polar_box(s,"seam",a,4.91,k,.641,.229,.163)
        for j1 in range(5):
            b=a+.5*D+6*j1*D
            rod(s,"galvanised",pol(b,6.363,620),pol(b,7.67,630.117),.009,6)
    for z,r in ((620,6.527),(630.23,7.873)):
        banded(s,"galvanised",4.837,r,z,.206,12)
        for j in range(12):
            a=j*tau/12
            b=(j+1)*tau/12
            for i in range(4):
                p=pol(a,r-.084,z).lerp(pol(b,r-.084,z),i/4)
                rod(s,"clamp",p,p+Z*1.069,.037,10)
            for h in (.189,.526,1.037):
                rod(s,"clamp",pol(a,r-.081,z+h),pol(b,r-.081,z+h),.032,12)
    turn(s,"metal-panel",[(4.87,619.741),(4.87,630.108)],96)
    # Outside stair to the upper service platform. The adjacent three
    # braces start on the outer catwalk to clear the walking line.
    for j in range(28):
        h=620+5*(j+1)/28
        a=-.218+j*.049
        arcslab(s,"clamp",h-.067,h,4.947,5.982,a,a+.049,3)
        arcslab(s,"galvanised",h-.197,h-.029,4.955,5.967,a,a+.004,1)
        if not j%2:
            rod(s,"galvanised",pol(a,5.951,h-.059),pol(a,5.951,h+1.079),.031,8)
            rod(s,"galvanised",pol(a,5.951,h+1.079),pol(a+.098,5.951,h+1.436),.03,10)
        rib(s,"galv-dark",a,4.777,h-.14,5.981,h-.14,.065,.148)
    arcslab(s,"galvanised",624.801,625,4.418,5.998,1.154,1.922,14)
    guard(s,1.154,1.922,5.928,625,6)
    finish(s,"damper-drum",par)
    s=skin()
    drum(s,"seam",1.051,630.044,630.293,48,bevel=.052)
    for i in range(12):
        a=tau*i/12
        p=pol(a,5.682)
        drum(s,"socket",.153,630.219,631.376,16,p)
        drum(s,"beacon",.177,631.345,631.671,21,p,.042)
        if i%2==0:
            rod(s,"clamp",p+630.285*Z,p+633.334*Z,.046,16)
            rod(s,"rail",p+633.192*Z,p+634*Z,.022,14)
            rod(s,"rail",p+630.303*Z,pol(a,3.369,630.159),.028,10)
            for d in (-1,1):
                rod(s,"seam",p+Z*631.756,pol(a+d*.216,5.94,630.205),.018,8)
    turn(s,"galvanised",[(.314,630.268),(.165,631.762),(.102,632.071)],32)
    rod(s,"socket",pt(0,0,631.826),pt(0,0,633.511),.087,16)
    rod(s,"rail",pt(0,0,633.341),pt(0,0,634),.028,16)
    for z in (630.621,631.91,633.331):
        ring(s,"socket",.183 if z<633 else .087,z,.022,24,8)
    finish(s,"air-terminals",par)

# Assembly: podium
def podium(root):
    palette()
    par=node("tower-yard",root,plaza=DECK)
    s=skin()
    # Cut the district at the low retail wings. Leave the south side open
    # for the canal walk, with a low stepped kerb and a continuous joint.
    outline=[(-52.5,-45.2),(101.5,-45.2),(104.6,-42.1),(104.6,51.4),(-52.5,51.4)]
    slab(s,"paving",outline,.133,.133,5.157)
    for y in (-43.74,-42.795,-39.75,-38.32,-37.442,-33.681):
        box(s,"joint",(24.751,y,.121),(153.672,.103,.034))
    for j in range(149):
        x=-51.741+1.038*j
        box(s,"joint",(x,-37.282,.119),(.018,15.755,.031))
        for y in (-41.718,-34.515):
            box(s,"limestone",(x,y,.126),(1.009,1.041,.023))
        if j%9==0:
            for k in range(16):
                box(s,"drain",(x+k*.036,-42.809,.139),(.022,.164,.013))
    box(s,"socket",(24.535,-44.953,.147),(154.068,.49,.096))
    for j in range(40):
        x=-51.1+j*3.886
        drum(s,"galvanised",.107,.153,.95,20,(x,-44.95,0),.066)
        for z in (.619,.8): ring(s,"ivory",.109,z,.013,16,7,(x,-44.95,0))
    finish(s,"terrace-base",par)
    # The south promenade is stepped back below the observation lobby.
    s=skin()
    lower=((-41.38,-29.968),(35.67,-29.968),(47.132,-23.519),
           (47.132,42.93),(-41.38,42.93))
    for z,outer in ((LEVEL2,lower),(10.017,inset(HALL,1.211)),(15,HALL)):
        slab(s,"lobby",outer,z,.282,10.242)
        for i,p,q,a in around(outer):
            beam(s,"metal-panel",p+Z*(z-.312),q+Z*(z-.312),.217,.604)
            beam(s,"rail",p+Z*(z-.584),q+Z*(z-.584),.268,.083)
            n=ceil((q-p).length/1.801)
            for m in range(n):
                u=p.lerp(q,m/n)
                rod(s,"seam",u+Z*(z-.611)+pol(a,.119),u+Z*z+pol(a,.119),.013,7)
    for z in (4.501,9.401,14.373):
        for j in range(12):
            a=j*2*BAY
            rib(s,"ipanel",a,10.162,z,21.176,z,.297,.512)
    for j in range(5):
        for i in range(-5,6):
            x,y=6.697*i,-19.443+j*12.174
            if x*x+y*y<11.9**2: continue
            length=14.875 if abs(x)+y*.577<35.278 else 5
            p=pt(x,y,.115)
            rod(s,"ipanel",p,p+length*Z,.357,26)
            for h in (.445,length-.397):
                ring(s,"rail",.358,h,.019,22,6,p)
    finish(s,"intermediate-slabs",par)
    for ix,outline in enumerate((inset(HALL,1.017),inset(HALL,1.561))):
        for i,p,q,a in around(outline):
            w=skin()
            l=(q-p).length
            if ix==0:
                start=.133
                h=LEVEL2-start-.231
                n=round(l/1.682)
                glazing_run(w,l,start,h,1.682,range(n//2-2,n//2+2),"clear")
                if i in (0,2,4):
                    gate_run(w,start,0,"TOKYO_SKYTREE")
                    box(w,"silicone",(0,1.067,.141),(6.24,2.722,.019))
                    for k in (-3.24,3.24):
                        box(w,"stone",(k,-.42,.648),(.562,.681,1.034),0,.069)
                        box(w,"way",(k,-.744,.776),(.481,.084,.638),0,.032)
            else:
                for j,(z,h) in enumerate(((LEVEL2,4.581),(10.017,4.692))):
                    n=round(l/1.347)
                    glazing_run(w,l,z,h,1.347,range(n//2-1,n//2+1) if j==0 else (),"shuttle")
                    box(w,"frit",(0,-.041,z+h-.518),(l,.159,1.114))
                    for k in range(n):
                        x=(k+.5)*l/n-l/2
                        box(w,"seam",(x,-.143,z+h-.873),(l/n-.016,.056,.033))
                if i==0:
                    for x in (-21.14,19.52):
                        box(w,"porcelain",(x,-1.036,8.372),(10.837,2.285,.127),0,.036,.227)
                        for j in range(42):
                            u=x-5.281+j*.258
                            box(w,"ivory" if j%3 else "equinox",(u,-2.133,8.024),(.255,.053,.216),0,.018)
            finish(w,"lower-curtain",par,(p+q)*.5,a)

# Assembly: departure
def departure(root):
    palette()
    par=node("departure",root,level=4)
    # Perimeter roof with the six-sided slot round the steel feet.
    s=skin()
    centre=[(-31.86,-20.638),(31.86,-20.638),(34.739,-16.401),
            (2.1,38.672),(-2.1,38.672),(-34.739,-16.401)]
    for i,p,q,a in around(HALL):
        u=pt(*centre[i],0)
        v=pt(*centre[(i+1)%6],0)
        prism(s,"sora",[(b.x,b.y) for b in (p,q,v,u)],19.126,19.981)
        # Integral planted roof growing back from the parapet.
        A=p.lerp(u,.123)
        B=q.lerp(v,.123)
        P=p.lerp(u,.829)
        Q=q.lerp(v,.829)
        if i not in (1,3,5):
            prism(s,"roof",[(b.x,b.y) for b in (A,B,Q,P)],19.979,20.067)
            n=ceil((B-A).length/.673)
            for k in range(n):
                w=A.lerp(B,(k+.5)/n)
                t=P.lerp(Q,(k+.5)/n)
                beam(s,"turf",w+20.064*Z,t+20.064*Z,.086,.052)
        # The tube edges remain visible through the atrium glass.
        beam(s,"socket",u+Z*20.014,v+Z*20.014,.194,.219)
        n=ceil((v-u).length/1.781)
        for j in range(n):
            w=u.lerp(v,j/n)
            t=u.lerp(v,(j+1)/n)
            solid(s,"clear",[w+Z*15.019,t+Z*15.019,t+Z*21.011,w+Z*21.011])
            rod(s,"socket",w+Z*15,w+Z*21.066,.066,12)
        for h in (15.211,18.909,21.033):
            beam(s,"astragal",u+Z*h,v+Z*h,.119,.158)
    finish(s,"atrium",par)
    for i,p,q,a in around(HALL):
        s=skin()
        L=(q-p).length
        for k in range(22):
            box(s,"metal-panel",(0,-.078,19.124+k*.039),(L,.159,.023),0,0,-.09)
        for z in (19.011,19.991):
            box(s,"socket",(0,-.041,z),(L,.289,.096))
            box(s,"rail",(0,-.174,z+.038),(L,.113,.031))
        box(s,"sora",(0,1.488,19.062),(L,3.176,.136))
        count=ceil(L/1.724)
        for k in range(count):
            x=(k+.5)*L/count-L/2
            box(s,"seam",(x,1.419,18.982),(.013,2.949,.046))
            if k%2==0:
                drum(s,"seam",.086,18.968,18.997,12,(x,1.539,0))
                drum(s,"lamp",.069,18.962,18.981,16,(x,1.539,0))
            if k%3==0:
                box(s,"astragal",(x,-.163,19.493),(.013,.022,.969))
        for h in (20.143,20.25):
            box(s,"rail",(0,.217,h),(L,.037,.037))
        for j in range(count):
            box(s,"galvanised",((j+.5)*L/count-L*.5,.214,20.123),(.023,.069,.298))
        # Built-up letters and standoffs on the actual entrance fascia.
        if i in (0,2,3,4):
            for x in range(-3,4): box(s,"galv-dark",(x,-.181,19.397),(.047,.123,.206))
            lettering(s,"seam","TOKYO_SKYTREE",pt(0,-.243,19.482),X,Z,.514,.087,.957)
            lettering(s,"logo","TOKYO_SKYTREE",pt(0,-.28,19.501),X,Z,.514,.079,.957)
            tube(s,"logo",[pt(3.283+.066*cos(t),-.286,19.306+.066*sin(t)) for t in circle(0,tau,16)],.01,6)
        finish(s,"departure-canopy",par,(p+q)*.5,a)
    for i,p,q,a in around(inset(HALL,(2.61,1.874,2.61,1.334,2.61,1.874))):
        s=skin()
        L=(q-p).length
        # Main entry has a pair of door groups flanking the fixed wind lobby.
        n=2*round(L/3.919)
        main=i in (2,4,0)
        portals=([n//2+m for m in (-7,-6,-5,-4,3,4,5,6)] if main else [])
        glazing_run(s,L,15,3.973,L/n,portals,"clear")
        if main:
            for d in (-1,1):
                x=d*L/n*5
                # Recessed mats at both door banks.
                box(s,"rubber",(x,-.208,15.007),(7.327,1.079,.012))
                box(s,"joint",(x,.722,15.009),(7.544,.877,.016))
                for k in range(13):
                    box(s,"slate",(x,-.707+k*.078,15.014),(7.303,.008,.005))
                for u in (-3.451,3.451):
                    p1=pt(x+u,-1.972,15)
                    drum(s,"astragal",.228,0,.072,32,p1,.021)
                    rod(s,"steel",p1,p1+1.038*Z,.049,18)
                    drum(s,"galvanised",.078,.879,1.033,16,p1,.031)
                polar_box(s,"ink",0,1.397,16.273,.868,.11,1.061,.038,u=x-d*4.167)
                polar_box(s,"way",0,1.46,16.331,.776,.031,.844,.015,u=x-d*4.167)
                for f in (-1,1):
                    box(s,"socket",(x-d*4.167+.32*f,-1.394,15.418),(.032,.064,.835))
                for k in range(6):
                    box(s,"light-trim",(x-d*4.167,-1.491,16.53-.058*k),(.432,.011,.021))
            for k in (-2,-1,0,1,2):
                box(s,"frit" if k%2 else "porcelain",(k*1.852,.181,16.974),(1.831,.132,3.517))
            for d in (-1,1):
                for j in range(3):
                    x=d*(2.638+j*1.277)
                    box(s,"wooden",(x,-.084,16.778),(.946,.046,2.462))
                    box(s,"logo" if j%2 else "way",(x,-.122,16.665),(.891,.042,2.046))
                    for k in range(5):
                        box(s,"lamp",(x,-.157,17.372-k*.074),(.393+.061*(k%3),.012,.026))
                    for k in range(12):
                        box(s,"light-trim",(x,-.167,16.871-k*.036),(.674,.013,.01))
                for j in range(8):
                    x=d*(2.01+.407*j)
                    p1=pt(x,-1.092,15)
                    box(s,"silicone",p1+Z*.032,(.37,.429,.062),0,.028)
                    taper(s,"logo",[p1+.044*Z,p1+.677*Z],.19,.039,16)
                    turn(s,"ivory",[(.118,.363),(.087,.483)],18,p1)
            lettering(s,"ink","TOKYO_SKYTREE",pt(0,-.048,17.183),X,Z,.119)
            lettering(s,"ipanel","MAIN_ENTRANCE",pt(0,-.051,16.924),X,Z,.117)
            for k in range(8):
                box(s,"seam",(0,-.06,16.662-.054*k),(1.102+.127*(k%2),.011,.014))
            for j in range(17):
                t=j*2.4
                r=.253*sqrt(j/16)
                bolt(s,("equinox","way","lane","logo","rosewood")[j%5],0,.048,17.723+sin(t)*r,.034,.013,r*cos(t),16)
        finish(s,"entrance-doors",par,(p+q)*.5,a)

# Assembly: tickets
def tickets(root):
    palette()
    par=node("ticketing",root)
    # Main ticket desk faces northeast. Use local axes for the S-shaped
    # queuing corral, staff terminals and the safety screen.
    s=skin()
    box(s,"wooden",(0,2.069,16.918),(14.494,.413,3.786))
    box(s,"ipanel",(0,.283,15.581),(14.593,.97,1.161),0,.05)
    box(s,"ivory",(0,-.211,15.607),(14.473,.103,.733),0,.02)
    box(s,"seam",(0,.216,16.204),(14.965,1.367,.133),0,.042)
    box(s,"ipanel",(0,1.064,17.82),(14.846,1.771,.23),0,.031)
    lettering(s,"guide","TICKETS",pt(.01,.153,17.917),X,Z,.307)
    for i in range(6):
        x=(i-2.5)*2.385
        box(s,"ash",(x,1.73,17.025),(1.913,.154,.91),0,.033)
        box(s,"mirror",(x,1.647,17.039),(1.848,.033,.848))
        for j in range(4):
            box(s,"frit",(x,1.619,17.26-j*.127),(1.497,.023,.047))
        box(s,"ink",(x,.347,16.487),(.093,.075,.46))
        box(s,"ipanel",(x,.285,16.65),(.748,.118,.395),0,.031,.261)
        box(s,"guide",(x,.209,16.656),(.633,.017,.326),0,0,.261)
        box(s,"ink",(x+.698,-.069,16.34),(.194,.294,.173),0,.027,.132)
        box(s,"exit",(x+.698,-.143,16.429),(.161,.1,.01))
        lettering(s,"ivory",str(i+1),pt(x,-.269,15.562),X,Z,.272)
        box(s,"lamp",(x,.997,17.693),(1.839,.137,.013))
    finish(s,"desk",par,(24.288,12.17,0),120*D)
    s=skin()
    for row in range(3):
        for k in range(8):
            x=(k-3.5)*1.737
            y=-2.581-row*.956
            p=pt(x,y,15)
            drum(s,"astragal",.186,0,.086,24,p,.029)
            drum(s,"rail",.044,.055,.969,16,p)
            drum(s,"way",.068,.855,1.011,16,p,.022)
            if k<7:
                box(s,"logo",(x+.872,y,15.913),(1.693,.012,.059))
        if row<2:
            box(s,"logo",((-1)**row*6.079,y-.478,15.914),(.014,.891,.059))
    finish(s,"queue",par,(24.288,12.17,0),120*D)

# Assembly: arena
def arena(root):
    palette()
    par=node("sky-arena",root)
    # The entire east entrance plaza up to a cut through the East Yard.
    s=skin()
    east=[(44.176,-5.469),(73.6,-5.469),(79.3,-6.563),(84.6,-8.701),
          (90.047,-12.365),(96.217,-19.442),(101.6,-28.214),(104.6,-28.214),
          (104.6,51.4),(18.023,51.4),(18.023,39.822)]
    north=[(-52.5,-5.469),(-44.176,-5.469),(-18.023,39.822),(18.023,39.822),
           (18.023,51.4),(-52.5,51.4)]
    for outline in (east,north):
        slab(s,"paving",outline,DECK,.821)
        slab(s,"cladding",outline,DECK-.819,.333)
        for i,p,q,a in around(outline):
            for h in (10.014,LEVEL2):
                beam(s,"galv-dark",p+Z*(h-.431),q+Z*(h-.431),.211,.251)
    for x1,x2,y1,y2 in ((44.176,104.6,-5.469,51.4),(-52.5,-44.176,-5.469,51.4),(-44.176,44.176,39.822,51.4)):
        for z in (10.014,LEVEL2):
            rect(s,"clamp",x1,y1,z-.577,x2,y2,z)
    for z in (10.014,LEVEL2):
        for side in (-1,1):
            poly=[(18.023*side,39.822),(44.176*side,-5.469),(44.176*side,39.822)]
            slab(s,"clamp",poly if side==1 else poly[::-1],z,.566)
    for x in (46.695,55.496,64.29,73.086,81.81,90.594,100.67,-49.436):
        for y in (-3.151,5.873,14.617,23.328,32.169,40.928,49.32):
            rod(s,"socket",pt(x,y,.131),pt(x,y,14.216),.39,26)
            drum(s,"galv-dark",.49,0,.645,24,(x,y,0))
        for k in range(3):
            y=-4.983+k*16.317
            beam(s,"galvanised",pt(x,y,13.599),pt(x,y+16.317,13.599),.498,.654)
    for i,p,q,a in around(east):
        if i==10 or i==9: continue
        if i==0:
            linear_guard(s,pt(55.138,-5.469,15),q+15*Z,1.146,True,"astragal")
        elif i<6 or i==8:
            linear_guard(s,p+Z*15,q+Z*15,1.146,True,"astragal")
        w=skin()
        L=(p-q).length
        for j,z in enumerate((.133,LEVEL2,10.014)):
            glazing_run(w,L,z,(4.611,4.428,3.779)[j],1.733,(),"shuttle")
            box(w,"seam",(0,-.117,z+3.571),(L,.316,.163))
        finish(w,"east-basement",par,(p+q)*.5,a)
    for i,p,q,a in around(north):
        if i in (1,2,3): continue
        linear_guard(s,p+Z*15,q+Z*15)
        w=skin()
        for j,z in enumerate((.133,LEVEL2,10.014)):
            glazing_run(w,(p-q).length,z,(4.611,4.428,3.779)[j],1.733,(),"shuttle")
        finish(w,"north-return",par,(p+q)*.5,a)
    finish(s,"sky-arena-deck",par)
    # Banded stone paving. The pattern continues across the structural
    # joint except for the twin cover strips alongside the drainage channel.
    s=skin()
    stream=[147]
    for j in range(85):
        x=-51.559+1.828*j
        y0=max(-5.469,39.822-(abs(x)-18.023)*1.7321)
        if y0>=50.888: continue
        y1=50.797
        if j%3==0:
            rect(s,"joint",x-.093,y0,14.987,x+.091,y1,15.004)
            rect(s,"light-trim",x-.283,y0,14.995,x-.129,y1,15.004)
        else:
            rect(s,"soffit",x-.043,y0,14.989,x+.043,y1,15.004)
        for t in range(round((y1-y0)/1.41)):
            y=y1-t*1.41
            if y-1.411<y0: continue
            k=("granite" if sample(stream)<.21 else "limestone") if j%5==0 else "cladding"
            rect(s,k,x+.196,y-1.367,14.972,x+1.471,y-.039,15.003)
    x,y=plaza(409,541)
    rect(s,"astragal",x-.374,y,14.941,x+.374,51.217,15.011)
    for j in range(18):
        u=x-.322+j*.038
        rect(s,"seam",u,y,14.978,u+.027,51.211,15.013)
    for u,v in ((268,176),(356,176),(265,262),(356,262),(432,256),(518,256),
          (432,346),(519,346),(432,396),(519,396),(550,323),(638,323),(550,413),(638,413)):
        x,y=plaza(u,v)
        box(s,"seam",(x,y,14.973),(2.541,2.541,.077))
        box(s,"soffit",(x,y,14.966),(2.437,2.437,.094))
        for f in (-.153,.153):
            for g in (-.153,.153):
                drum(s,"rail",.073,15.012,15.018,16,(x+f,y+g,0))
    for j in range(3):
        for k in range(3):
            x,y=plaza(771+15*j,307+k*15)
            box(s,"astragal",(x,y,15.063),(1.851,1.844,.159))
            box(s,"shaft-glass",(x,y,15.124),(1.736,1.716,.086),0,.017)
            for d in (-.41,.41):
                box(s,"steel",(x+d,y,15.169),(.029,1.721,.022))
    finish(s,"kasuri-paving",par)

# Assembly: landscape
def landscape(root):
    palette()
    par=node("sky-garden",root)
    s=skin()
    planting=[]
    rng=[343156]
    # Brick tree grates, slatted timber benches and stainless end rails.
    trunks=[(436,191),(508,190),(556,190),(604,190),(666,190),(724,190),
            (629,237),(688,237),(666,310),(727,310),(678,334),(738,334),(688,358),(749,358),
            (486,527),(509,481),(581,518),(654,481),(799,264)]
    for i,(u,v) in enumerate(trunks):
        x,y=plaza(u,v)
        h=sample(rng,3.563,5.411)
        box(s,"limestone",(x,y,15.012),(2.949,3.191,.044))
        box(s,"turf",(x,y,15.03),(2.793,3.029,.047))
        drum(s,"slate",.597,15.039,15.073,30,(x,y,0))
        for j in range(12):
            arcslab(s,"drain",15.071,15.079,.187,.56,j*pi/6,j*pi/6+.284,4)
        for f in (-1,1):
            beam(s,"cedar",pt(x+f*.416,y,15.048),pt(x+.02*f,y,16.348),.062,.066)
        planting.append((x,y,15.065,h,i*2.373,False))
    # Street trees are taller than the nursery stock on the upper terrace.
    for i,x in enumerate((-46,-41,-36,-30,-24,-15,-9,9,15,22,29,37,44,50)):
        y=-40.862+.018*(i%3)
        drum(s,"seam",.893,.132,.271,32,(x,y,0),.023)
        drum(s,"turf",.783,.224,.29,36,(x,y,0))
        planting.append((x,y,.271,sample(rng,5.331,8.062),i*2.251,False))
    # Grass apron below the glass bridge.
    for u1,u2 in ((469,528),(537,602),(610,674)):
        x,y=plaza(u1,533)
        x1,y1=plaza(u2,474)
        rect(s,"turf",x,y,15.002,x1,y1,15.039)
    for i in range(16):
        x,y=plaza(440+i*26.894,103+(i>6)*6)
        if i==6: continue
        rect(s,"limestone",x-1.527,y-1.862,15,x+1.549,y+1.841,15.372)
        rect(s,"turf",x-1.477,y-1.801,15.302,x+1.479,y+1.786,15.398)
        for j in (0,1):
            planting.append((x,y+j*1.736-.838,15.325,sample(rng,1.543,2.637),2.411*i+1.772*j,False))
        if i%3: continue
        for n in range(11):
            box(s,"wooden",(x,y-2.27+.051*(n-5),15.487),(3.027,.042,.048))
        for t in (-1.272,0,1.272):
            box(s,"zinc",(x+t,y-2.261,15.247),(.079,.52,.446))
    for u,v in ((579,520),(636,520),(799,326),(738,265),(691,294),(459,492)):
        x,y=plaza(u,v)
        for j in range(11):
            box(s,"cedar",(x,y+.051*(j-5),15.481),(2.668,.044,.052))
        for f in (-.932,.932):
            box(s,"granite",(x+f,y,15.231),(.177,.478,.455))
    # Wind screens rise on both sides of the link; the open ends provide passage.
    for u1,u2 in ((429,491),(499,565),(570,631),(637,672)):
        x,y=plaza(u1,469)
        x1,y1=plaza(u2,469)
        linear_guard(s,pt(x,y,15.017),pt(x1,y,15.017),3.401,True,"astragal")
    finish(s,"street-furniture",par)
    # Distant shrubs use the common crown. For street and courtyard
    # specimens, branch into shoots with curved leaf blades.
    grove(par,planting[33:],3)
    templates=[]
    for i,(x,y,z,h,a,slim) in enumerate(planting[:33]):
        if i<5:
            obj=finish(zelkova(i),"zelkova",par,(x,y,z),a)
            obj.scale=(h,h,h)
            templates.append(obj)
        else:
            repeat(templates[i%5],par,(x,y,z),a,h)

def zelkova(seed):
    stream=[seed+9157]
    def rnd(a,b): return sample(stream,a,b)
    s=skin()
    taper(s,"bark",[(0,0,0),(.003,.003,.06),(-.003,.002,.29),(.003,.009,.392),
           (-.018,.007,.613),(.016,.002,.796)],.019,.004,10)
    for j in range(15):
        a=2.399964*j+seed
        h=.351+.037*j
        p=pt(0,.003,h-.049)
        v=pol(a,.09*(1-.031*j),rnd(.089,.148))+p
        q=pol(a,.209-.009*j,h+.119)
        m=v.lerp(q,.52)+.052*Z
        taper(s,"bark",[p,v,m,q],.009,.0023,6)
        for k in range(4):
            u=a+(-1 if k%2 else 1)*rnd(.36,1.278)
            t=pol(u,rnd(.052,.118),rnd(.03,.112))
            w=v.lerp(q,(k+1)*.245)
            taper(s,"cedar",[w,w+t*.57,w+t],.0041,.001,5)
            for l in range(4):
                B=w+t*(l*.215+.238)
                A=u+l*2.399
                S=pol(A,rnd(.027,.079),rnd(.007,.066))
                rod(s,"cedar",B,B+S,.00094,5)
                for n in range(11):
                    b=A+n*2.399
                    T=pol(b,rnd(.018,.044),rnd(-.021,.024))
                    E=ort(b)*rnd(.007,.017)
                    M=B+S*(.316+.068*n)
                    c=M+T*.487+.0033*Z
                    k1="foliage"+str(min(5,max(0,int(rnd(0,4)+j/13))))
                    solid(s,k1,[M,c-E,M+T,c])
                    solid(s,k1,[M,c,M+T,c+E])
    return s

# Assembly: terraces
def terraces(root):
    palette()
    par=node("south-promenade",root)
    s=skin()
    # Three switchbacks on the southeast return. Each has a level
    # intermediate landing and an independent pair of steel stringers.
    for i,(x,y,dx,lo,hi) in enumerate(((63,-32.42,-1,.133,LEVEL2),
            (52.32,-21.934,1,LEVEL2,10.014),(63,-11.43,-1,10.014,15))):
        rise=(hi-lo)/30
        mid=(hi+lo)/2
        box(s,"granite",(x+dx*5.34,y,mid-.203),(1.32,4.235,.406))
        for f in (-1,1):
            p=pt(x+dx*4.68,y+f*2.054,mid)
            linear_guard(s,p,p+1.32*dx*X,1.088)
        for k in range(2):
            x0=x+k*6*dx
            z0=lo+(hi-lo)*k/2
            for j in range(15):
                a=pt(x0+dx*(j+.5)*.312,y,z0+rise*(j+1))
                box(s,"slate",a-.097*Z,(.3122,4.205,.194))
                box(s,"rail",a-.125*dx*X-.002*Z,(.056,4.19,.006))
                box(s,"light-trim",a-.156*dx*X-.08*Z,(.02,4.19,.08))
                for f in (-1,1):
                    t=a+2.054*f*Y
                    for m in (-.099,0,.099):
                        rod(s,"galv-dark",t+m*X-.061*Z,t+m*X+1.097*Z,.017,8)
                    if not j%3:
                        box(s,"lamp",t-.064*Y*f+.21*Z,(.134,.058,.083))
            for f in (-1,1):
                p=pt(x0,y+f*2.054,z0)
                q=pt(x0+4.68*dx,y+f*2.054,z0+15*rise)
                for t in (1.088,.898):
                    rod(s,"rail",p+Z*t,q+Z*t,.043,14)
                if not i and not k: p=p.lerp(q,.133)
                beam(s,"galv-dark",p-.202*Z,q-.202*Z,.136,.395)
                beam(s,"galvanised",p-.372*Z,q-.372*Z,.187,.067)
                beam(s,"galv-dark",p-.152*Z-Y*.933*f,q-.152*Z-Y*.933*f,.189,.377)
        if i:
            for f in (-1,1):
                p=pt(x+dx*5.341,y+f*1.678,mid-.33)
                rod(s,"galv-dark",pt(p.x,p.y,.131),p,.117,18)
                drum(s,"galvanised",.214,.123,.51,24,(p.x,p.y,0),.049)
    finish(s,"arena-stair",par)
    s=skin()
    for x1,y1,x2,y2,z in ((46.916,-34.671,52.32,-19.786,LEVEL2),
             (63,-24.083,68.502,-9.231,10.014),(44.176,-13.576,52.32,-5.469,15),
             (52.32,-9.264,55.138,-5.469,15)):
        rect(s,"limestone",x1,y1,z-.702,x2,y2,z)
        rect(s,"sora",x1,y1-.017,z-.79,x2,y1+.112,z-.049)
    for x,y,z in ((47.52,-33.349,5.128),(51.359,-24,5.128),(47.517,-20.855,5.128),
                  (67.72,-23.473,9.98),(64,-18.87,9.98),(67.72,-10.361,9.98),
                  (44.833,-12.909,14.90),(51.531,-12.918,14.90),(54.43,-8.366,14.90)):
        rod(s,"socket",pt(x,y,.141),pt(x,y,z),.236,26)
        for h in (.167,z-.826):
            drum(s,"seam",.296,h,h+.259,24,(x,y,0),.021)
    for z,pts in [(LEVEL2,[(52.32,-34.616),(47.006,-34.616),(47.006,-30.09)]),
                  (LEVEL2,[(52.32,-30.356),(52.32,-24.023)]),
                  (10.014,[(63,-24.01),(68.391,-24.01),(68.391,-9.284),(63,-9.284)]),
                  (10.014,[(63,-19.86),(63,-13.521)]),
                  (15,[(52.32,-13.515),(44.24,-13.515),(44.24,-5.469)]),
                  (15,[(52.32,-9.158),(55.118,-9.158),(55.118,-5.47)])]:
        for b,c in zip(pts,pts[1:]):
            linear_guard(s,pt(*b,z),pt(*c,z),1.18,True,"astragal")
    # Keep a continuous border to the second-floor terrace on the canal.
    for f in (-1,1):
        p=pt(f*35.492,-29.77,LEVEL2)
        q=pt(f*2.031,-29.77,LEVEL2)
        linear_guard(s,p,q,1.133,True,"astragal")
        for j in range(12):
            x=f*(4.087+2.589*j)
            box(s,"soffit",(x,-29.206,LEVEL2+.201),(2.591,.812,.416))
            box(s,"turf",(x,-29.206,LEVEL2+.429),(2.569,.795,.062))
            for k in range(5):
                oval(s,"foliage"+str((k+j)%5),pt(x+(k-2)*.49,-29.206,LEVEL2+.548),
                     (.329,.287,.243+.052*(j%2)),10,6)
    linear_guard(s,pt(-2.031,-29.77,LEVEL2),pt(2.031,-29.77,LEVEL2),1.133,True)
    linear_guard(s,pt(35.492,-29.77,LEVEL2),pt(47.02,-23.605,LEVEL2),1.135,True)
    rect(s,"paving",43.29,-23.629,LEVEL2-.592,46.933,-19.819,LEVEL2)
    for x in (-39.684,-33.412,-25.637,-17.372,-10.104,10.104,17.372,25.637,33.412):
        p=pt(x,-28.654,.132)
        rod(s,"socket",p,p+Z*4.857,.214,23)
        drum(s,"seam",.297,.132,.514,22,(x,-28.654,0))
    for x in range(-29,30,2):
        box(s,"seam",(x,-26.332,4.775),(1.138,.181,.277))
        box(s,"lamp",(x,-26.332,4.635),(.936,.11,.033))
    finish(s,"planted-terrace",par)

# Assembly: bridge
def bridge(root):
    palette()
    par=node("east-link",root)
    s=skin()
    # Steel rim, trusses and underside access panels at four metres clear.
    z=20.07
    _,y=plaza(379,449)
    x1=88.863
    start=37.096
    pitch=(x1-start)/40
    rect(s,"slate",start,y-2.413,19.037,x1,y+2.413,z)
    rect(s,"astragal",start,y-2.42,23.821,x1,y+2.42,24.13)
    for j in range(40):
        x=start+(j+.5)*pitch
        rect(s,"metal-panel",x-.64,y-2.307,19,x+.64,y+2.307,19.086)
        rect(s,"metal-panel",x-.636,y-2.368,24.129,x+.637,y+2.362,24.248)
        for d in (-1,1):
            box(s,"astragal",(x,y+d*2.38,19.529),(1.303,.173,1.105))
            box(s,"mirror",(x,y+d*2.483,19.482),(1.287,.057,.835))
            box(s,"inclined",(x,y+d*2.307,21.946),(1.273,.083,3.791))
            box(s,"galv-dark",(x+.639,y+d*2.369,21.633),(.078,.139,4.783))
            box(s,"rail",(x+.639,y+d*2.447,21.663),(.031,.029,4.731))
            if j%3==1:
                box(s,"ipanel",(x+.632,y+d*2.128,22),(.241,.239,3.971))
            if j%4==0:
                drum(s,"lamp",.136,18.982,19.032,20,(x,y+d*1.117,0))
        if j%2==0:
            box(s,"lamp",(x,y,23.801),(.347,2.81,.057))
    for d in (-1,1):
        for h in (20.301,21.113,23.914):
            beam(s,"astragal",pt(start,y+d*2.38,h),pt(x1,y+d*2.38,h),.187,.112)
        for u in (395,425,497,569,641,696):
            x,_=plaza(u,431)
            drum(s,"ipanel",.164,15.007,19.186,22,(x,y+d*2.211,0))
            for h in (15.015,18.733):
                drum(s,"clamp",.212,h,h+.265,20,(x,y+d*2.211,0))
            if d==1: beam(s,"socket",pt(x,y-2.273,19.087),pt(x,y+2.273,19.087),.29,.169)
    # A short glazed lookout lounge, facing the plaza above the lettered canopy.
    for d in (-1,1):
        for j in range(9):
            x=22.81+1.62*j
            box(s,"shuttle",(x,y+d*3.553,21.897),(1.586,.127,3.838))
            box(s,"seam",(x+.808,y+d*3.659,21.897),(.079,.111,3.831))
    for k in range(5):
        box(s,"shuttle",(22.033,y+1.407*(k-2),21.961),(.138,1.388,3.914))
        box(s,"socket",(21.968,y+1.407*(k-2)+.69,21.959),(.146,.081,3.937))
    rect(s,"socket",21.817,y-3.723,23.878,37.428,y+3.723,24.278)
    rect(s,"roof",21.929,y-3.611,24.278,37.316,y+3.611,24.322)
    rect(s,"socket",21.928,y-3.689,19.921,37.128,y+3.689,20.097)
    for j in range(9):
        x=23.816+j*1.431
        for d in (-1,1):
            p=pt(x,y+d*2.795,20.09)
            drum(s,"socket",.236,0,.049,18,p)
            drum(s,"astragal",.055,.051,.512,14,p)
            drum(s,"wooden",.222,.507,.597,24,p,.024)
            polar_box(s,"wooden",0,-y-3.241*d,20.919,1.443,.534,.076,.02,u=x)
    finish(s,"glazed-link",par)
    s=skin()
    # End wall of the adjacent retail volume only. No fictitious model
    # of the rest of the mall is included in the measured footprint.
    poly=((85.918,3.651),(104.515,-5.828),(104.515,30.634),(100.394,30.634),
          (100.394,12.349))
    for z1,z2 in ((15,19.67),(19.67,24.385)):
        top=z2-.061
        slab(s,"slate",poly,top,.389)
        for i,p,q,a in around(poly):
            length=(q-p).length
            if length<.7: continue
            for k in range(ceil(length/1.614)):
                n=ceil(length/1.614)
                u=p.lerp(q,k/n)
                v=p.lerp(q,(k+1)/n)
                if i==4 and 3.36<u.y<8.44 and z1>19: continue
                solid(s,"shuttle" if i==4 or z1==15 else "frit",[u+Z*z1,v+Z*z1,v+Z*top,u+Z*top])
                rod(s,"socket",u+Z*z1,u+Z*top,.063,12)
            for h in (z1+.17,z1+3.348,z2-.293):
                beam(s,"astragal",p+Z*h,q+Z*h,.179,.264)
    finish(s,"east-yard-edge",par)

# Assembly: east_terraces
def east_terraces(root):
    palette()
    par=node("arched-terraces",root)
    s=skin()
    # Continue the east-yard retail return under the stairs. The successive
    # setbacks leave a planted strip along the sinuous southern edge.
    base=[(73.6,-5.469),(79.3,-6.563),(84.6,-8.701),
          (90.047,-12.365),(96.217,-19.442),(101.6,-28.214),(104.6,-28.214)]
    outer=[(73.6,-24.083),(79.3,-24.414),(84.6,-25.127),
           (90.047,-26.873),(96.217,-29.836),(101.6,-34.159),(104.6,-37.5)]
    edges=[]
    for j,f in enumerate((1,.523)):
        z=(LEVEL2,10.014)[j]
        edge=[((1-f)*x+f*t,(1-f)*y+f*w) for (x,y),(t,w) in zip(base,outer)]
        edges.append(edge)
        for k,(d,e) in enumerate(zip(edge,edge[1:])):
            outline=[d,e,base[k+1],base[k]]
            slab(s,"limestone",outline,z,.732)
            p,q=pt(*d,z),pt(*e,z)
            beam(s,"soffit",p-Z*.562,q-Z*.562,.079,.697)
            for h in (-.821,-.703,-.046):
                beam(s,"socket",p+Z*h,q+Z*h,.147,.129)
            linear_guard(s,p,q,1.13,True,"astragal")
            for i in range(5):
                x,y,_=p.lerp(q,(i+.5)/5)
                cyl=pt(x,y+.951,z)
                if x>103.75: continue
                oval(s,"foliage"+str((k+i)%5),cyl+Z*.398,(.813,.522,.348),9,6,.17)
                if i==1:
                    rod(s,"socket",pt(x,y+1.32,.132 if j==0 else LEVEL2),pt(x,y+1.32,z-.382),.303,18)
            for h,w in ((.117,.106),(.933,.993),(1.51,.084)):
                t=pt(0,h,.137)
                beam(s,"granite" if h!=.933 else "turf",p+t,q+t,w,.247)
        x1,y1=edge[0]
        rect(s,"slate",68.471,y1,z-.732,73.6,-5.452,z)
        if j:
            rect(s,"slate",63,-9.231,z-.732,68.473,-5.452,z)
        else:
            rect(s,"slate",52.32,-19.786,z-.732,68.471,-5.452,z)
            rect(s,"slate",47.132,-19.786,z-.732,52.32,-5.452,z)
            rect(s,"slate",63,-24.083,z-.732,68.483,-19.786,z)
            linear_guard(s,pt(63,-24.083,z),pt(73.6,-24.083,z),1.11,True)
    # Kiosk doors set into the returns between the entrance stairs and terrace.
    for z,h,edge in ((.133,4.308,edges[0]),(LEVEL2,4.111,edges[1])):
        for k,(a,b) in enumerate(zip(edge,edge[1:])):
            p,q=pt(*a,0),pt(*b,0)
            w=skin()
            glazing_run(w,(p-q).length,z,h,1.385,(1,2) if not k%2 else (),"inclined")
            L=(p-q).length
            box(w,"ipanel",(0,-.084,z+3.717),(L,.219,.749))
            for d in (-1,0,1):
                box(w,"lamp",(d*L*.252,-.196,z+3.679),(.429,.034,.104))
            finish(w,"shop-window",par,(p+q)*.5+Y*1.886,atan2(q.y-p.y,q.x-p.x))
        for x in (51.868,57.558,62.11,69.84):
            p=pt(x,-7.5,z)
            rod(s,"socket",p,p+Z*h,.234,16)
    for x in range(53,74,3):
        rod(s,"socket",pt(x,-17.644,.123),pt(x,-17.644,LEVEL2-.431),.159,18)
    # A chamfered sleeve brings the bridge into the oblique East Yard wall.
    prism(s,"slate",[(88.81,3.39),(92.323,3.39),(94.083,8.239),(88.81,8.239)],19.117,20.07)
    prism(s,"socket",[(88.81,3.39),(92.323,3.39),(94.083,8.239),(88.81,8.239)],23.814,24.131)
    for f in (-1,1):
        y=5.813+2.372*f
        box(s,"inclined",(91.342,y,21.931),(5.074,.139,3.857))
        for k in range(5): box(s,"galv-dark",(88.845+k*1.234,y,21.93),(.067,.178,4.171))
    finish(s,"east-terraces",par)
    # Three small groups of seats set back from the shop doors and view axis.
    s=skin()
    for j in range(3):
        p=pt(12.04+j*3.119,-27.348,LEVEL2)
        drum(s,"ash",.301,.008,.063,16,p)
        drum(s,"socket",.074,.042,.767,16,p)
        drum(s,"oak",.565,.76,.824,36,p,.021)
        for a in (-1.88,.671,2.019):
            v=p+pol(a,.868)
            drum(s,"cedar",.259,.455,.5,24,v,.019)
            for f in (-1,1):
                for g in (-1,1):
                    e=pt(.153*f,.153*g,0)
                    rod(s,"galvanised",v+e*1.119,v+e+.472*Z,.023,10)
            v1=v+pol(a,.207)
            rod(s,"galvanised",v1+.439*Z,v1+.818*Z,.029,8)
            box(s,"wooden",v1+.808*Z,(.461,.069,.193),a,.028)
    for i in range(12):
        x=21+i*1.011
        for h in (5.572,8.667,10.661):
            box(s,"galvanised",(x,-24.312,h),(.038,.171,.197))
    finish(s,"terrace-cafe",par)
