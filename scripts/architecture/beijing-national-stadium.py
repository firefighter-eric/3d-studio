"""Beijing National Stadium. A metre-scale study of the 2008 athletics layout.
+X east, +Y north. All levels are measured from the infield. P1 looks
north, P7 east. See the accompanying journal references for the two grids.
"""
UP=Vector((0,0,1))
AX,AY=148.2,166.15
PX,PY=133,156.5
HX,HY=63.75,92.65
GROUND=6.087
TOP=69.21
COUNT=24
DA=tau/COUNT
RNG=[25739]

def colours():
    finishes.update({
        "pearl":("dedbd7",.387,.337),"outer":("eee9e3",.419,.288),
        "torsion":("ddd8d2",.407,.295),"ceramic":("e5ded7",.378,.329),
        "edge":("d6d1ca",.431,.363),"graphite":("878681",.355,.38),
        "mesh":("a6a6a5",.537,.387),"body":("beb8b0",.38,.363),
        "back":("b8b2ab",.354,.341),"gusset":("b3b1ad",.331,.45),
        "weld":("a7a197",.592,.372),"beam":("c5c0b8",.29,.385),
        "internal":("afaba4",.291,.416),"cream":("ddd4c4",.2,.438),
        "membrane":("eeece6",.142,.453),"tent":("c9c1ba",.27,.446),
        "screen":("d3cec7",.482,.305),"cap":("f5f4ed",.21,.297),
        "steps":("b9b3a8",.132,.548),"shutter":("726e6a",.163,.513),
        "stairs":("b3ada8",.244,.456),"joint":("8e8a83",.312,.458),
        "ash":("92908a",.089,.634),"oyster":("b6b0a8",.09,.656),
        "bridge":("716e69",.29,.479),"niche":("383237",.37,.419),
        "terrace":("9d9a94",.13,.599),"porcelain":("f0e7db",.125,.461),
        "rail":("b6b3aa",.681,.329),"bar":("7a7469",.437,.359),
        "seal":("393536",.482,.38),"glass":("52646a",.614,.156),
        "suite":("4a4548",.633,.192),"board":("1e2123",.389,.256),
        "obsidian":("1f1e22",.193,.379),"iron":("49474a",.512,.407),
        "maroon":("792124",.158,.48),"terra":("a72826",.145,.435),
        "lacquer":("b92d31",.189,.354),"coral":("ce3831",.218,.405),
        "signal":("e74136",.104,.342),"fence":("7b3537",.38,.369),
        "track":("b8554d",.024,.836),"border":("cd6956",.022,.827),
        "asphalt":("a95b53",.008,.811),"field":("688640",.02,.882),
        "mow":("779745",.018,.848),"runner":("497041",.02,.885),
        "line":("faf8e4",.01,.791),"mark":("f1eabd",.015,.702),
        "blue":("789099",.05,.772),"sand":("d7c787",.023,.725),
        "rubber":("302e2c",.011,.736),"white":("efebdf",.168,.374),
        "cloud":("dedad4",.181,.361),"silk":("a5a2a3",.142,.406),
        "cranberry":("9d1921",.134,.389),"chilli":("bf2027",.12,.406),
        "poppy":("dc352e",.132,.381),"melon":("ee6858",.166,.354),
        "rose":("e89b8b",.194,.376),"navy":("42404a",.18,.343),
        "wash":("636066",.192,.366),"street":("9e9b96",.072,.679),
        "step-light":("f8e7c9",.19,.302),"panel":("d6d3cf",.36,.355),
    })
    paint("etfe","a5b1bb",.307,.228,.365)
    paint("ptfe","c7c5bf",.174,.391,.796)
    paint("back-screen","7a7977",.427,.337,.566)
    paint("wing","afb6bd",.354,.217,.459)
    paint("ruby","ac2234",.422,.229,.648)
    paint("box-pane","667074",.566,.189,.537)
    paint("terra","cb2c25",.148,.418,light=.131)
    paint("lacquer","be2c24",.152,.473,light=.098)
    paint("warm","ffe5ac",.192,.266,light=1.351)
    paint("wash-red","fe4834",.147,.246,light=.573)
    paint("flood","e5ecf2",.281,.237,light=.309)

def v(x,y,z=0):return Vector((x,y,z))
def xy(p):return v(p[0],p[1])
def level(p,h):return v(p[0],p[1],h)
def ray(a):return v(sin(a),cos(a))
def left(d):return v(-d.y,d.x)
def mod(a):return (a+pi)%tau-pi
def polar(p):return atan2(p.x,p.y)
def lerp(p,q,u):return p*(1-u)+q*u
def clip(a):return max(0,min(1,a))
def offset(p,z,d=0):return p+UP*z+xy(p).normalized()*d

# A grid of equal 37.958 m arcs on the 313 x 266 m support ellipse.
# Equal angles would shift the diagonal trusses by several metres.
def support_grid():
    alphas=[0]
    total=0
    n=720
    for i in range(n):
        a=(i+.5)*tau/n
        ds=hypot(PX*cos(a),PY*sin(a))*tau/n
        s=37.95791318*len(alphas)
        if total+ds>=s and len(alphas)<COUNT:
            alphas.append((i+(s-total)/ds)*tau/n)
        total+=ds
    return alphas
ANGLES=support_grid()

def station(k):
    i=floor(k)
    a=ANGLES[i%COUNT]
    b=ANGLES[(i+1)%COUNT]
    return a+(b-a)%tau*(k-i)

def foot(k,h=GROUND):
    a=station(k)
    return v(PX*sin(a),PY*cos(a),h)

def normal(k):
    p=foot(k)
    return v(p.x/PX**2,p.y/PY**2).normalized()

def opening(a,lower=False):
    return v((63.752 if lower else HX)*sin(a),(93.359 if lower else HY)*cos(a))

def sag(r,d):return r-sqrt(max(0,r*r-d*d))

# A toroidal patch fitted to the two sections. The central steel datum
# sits below the covering. The eave returns are rolled separately.
def roof_height(p):
    lo=54.8-sag(850,p.y)
    return lo+sag(720+54.8-lo,p.x)

def normal_top(p):
    return v(-p.x/720,p.y/850,1).normalized()

def shoulder(a):
    return v(139.8*sin(a),157.52*cos(a))

def top(p,d=0):
    return level(p,roof_height(p)-d)

def ext(a,t):
    # Parameter runs up the wall to the crown of the return (0..2).
    # Upper corner radius follows the change from high to low eaves.
    end=shoulder(a)
    r=roof_height(end)
    turn=8.233-1.006*cos(a)**2
    if t<=1:
        s=clip(t)
        # A short easing of the battered wall at its maximum projection.
        u=s if s<.87 else s+(s-.87)**2*(1-s)/.0169
        return v(lerp(133.9,AX-.608,u)*sin(a),lerp(157.37,AY-.607,u)*cos(a),
                 lerp(GROUND+.044,r-turn,s))
    phi=(t-1)*pi/2
    return v((139.8+(AX-.608-139.8)*cos(phi))*sin(a),
             (157.52+(AY-.607-157.52)*cos(phi))*cos(a),
             r-turn*(1-sin(phi)))

def nwall(a,t):
    u=ext(a+.0008,t)-ext(a-.0008,t)
    d=ext(a,min(2,t+.001))-ext(a,max(0,t-.001))
    return d.cross(u).normalized()

def skin_point(a,t,d=0):
    return ext(a,t)-nwall(a,t)*d

def band_box(s,key,path,normals,b,h=None,bvl=.041):
    # Swept welded box section. A moving frame keeps the wide face tangent
    # to the regulating surface through the curved eave and avoids flips.
    w,l=b/2,(h if h else b)/2
    e=min(bvl,w*.344,l*.344)
    ringpts=[(w,l-e),(w-e,l),(-w+e,l),(-w,l-e),(-w,-l+e),
             (-w+e,-l),(w-e,-l),(w,-l+e)] if e else [(w,l),(-w,l),(-w,-l),(w,-l)]
    rows=[]
    for i,p in enumerate(path):
        tangent=(path[min(len(path)-1,i+1)]-path[max(0,i-1)]).normalized()
        u=normals[i].cross(tangent).normalized()
        n=tangent.cross(u).normalized()
        rows.append([tuple(p+u*x+n*y) for x,y in ringpts])
    loft(s,key,rows,smooth=False,caps=True)

def roofline(s,key,path,w,d):
    band_box(s,key,path,[normal_top(p) for p in path],w,d,.038)

def wallline(s,key,coords,w,d=None,inset=0):
    ns=[nwall(a,t) for a,t in coords]
    pts=[ext(a,t)-n*inset for (a,t),n in zip(coords,ns)]
    band_box(s,key,pts,ns,w,d)
    return pts

def taper_wall(a,t):
    return ext(a,t)-nwall(a,t)*.09

def intersection(p,d,rx,ry):
    a=(d.x/rx)**2+(d.y/ry)**2
    b=p.x*d.x/rx**2+p.y*d.y/ry**2
    c=(p.x/rx)**2+(p.y/ry)**2-1
    q=p+d*((sqrt(max(0,b*b-a*c))-b)/a)
    return atan2(q.x/rx,q.y/ry)

def touch(k,sign):
    p=foot(k)
    # Tangent on the segmented inner ring, measured on the lower chord.
    x,y=p.x/63.752,p.y/93.359
    return atan2(x,y)+sign*acos(1/hypot(x,y))

def steel_arm(k,sign):
    p=xy(foot(k))
    t=touch(k,sign)
    target=opening(t,True)
    d=(p-target).normalized()
    end=intersection(p,d,139.8,157.52)
    tip=intersection(p,d,AX-.608,AY-.607)
    az=station(k)
    az+=mod(tip-az)
    curvepts=[(az-mod(tip-station(k))*(1-s),s) for s in circle(0,1,12)]
    for t1 in circle(1,2,19)[1:]:
        ax=ext(pi/2,t1).x
        ay=ext(0,t1).y
        curvepts.append((intersection(p,d,ax,ay),t1))
    return curvepts,top(shoulder(end)),target,t

def closing_path(k):
    # P1 to P9, P2 to P10 etc. A short chord replaces the intersection
    # between successive tangents. End spans turn onto the ring.
    left_arm,p,q,a=steel_arm(k,1)
    right_arm,r,s,b=steel_arm(k+8,-1)
    return p,q,s,r,a,b

def secondary_span(j,sign):
    stream=[343476+j*124951+sign*375147]
    shift=sample(stream,.071,.364)
    k1=j+.477+sign*shift
    k2=k1+sign*sample(stream,4.634,6.226)
    return station(k1),station(k2),k1,k2

# Seats follow tangential arcs. The centre of the tight end-zone curve
# lies on the north/south axis, and the flank centre lies across the pitch.
# X radius, Y radius, lateral radius, first step, rise law, pitch, rows.
TIERS=[
    (63.57,97.11,270,.441,.221,.00278,.813,35),
    (79.12,112.49,286,9.833,.381,.0021,.826,25),
    (99.885,131.7,307,21.391,.397,.0017,1.021,3),
    (101.726,128.57,308,24.707,.525,.00178,.817,36),
]
UPPER=[5,5,6,8,11,14,18,21,24,27,30,33,34,35,36]
def bowl_info(tier):
    x,y,rs,z,h,f,d,n=TIERS[tier]
    re=(2*rs*x-x*x-y*y)/(2*(rs-y))
    a=atan2(rs-x,y-re)
    return re,a

def level_of(tier,u):
    x,y,rs,z,h,f,d,n=TIERS[tier]
    return z+h*u+f*u*u

def at_bowl(tier,k,row):
    # k = 0..15 over the north-east quadrant. The two radii and
    # tangency change between tiers. s and n are local tangent and normal.
    x,y,rs,z,h,f,d,n=TIERS[tier]
    re,a=bowl_info(tier)
    if k<=10.5:
        phi=a*k/10.5
        center=v(0,y-re)
        radius=re
    else:
        phi=a+(pi/2-a)*(k-10.5)/4.5
        center=v(x-rs,0)
        radius=rs
    outward=ray(phi)
    return center+outward*(radius+row*d)+UP*level_of(tier,row),outward,-left(outward)

def walk(tier,k,row,z):
    return level(at_bowl(tier,k,row)[0],z)

def block_length(tier,k,row):
    re,a=bowl_info(tier)
    u=TIERS[tier][6]*row
    return min(1,max(0,10.5-k))*(re+u)*a/10.5+min(1,max(0,k-9.5))*(TIERS[tier][2]+u)*(pi/2-a)/4.5

def sections(parent,key,s):
    src=finish(s,key,parent)
    for sx,sy in [(-1,1),(-1,-1),(1,-1)]:
        repeat(src,parent,scale=(sx,sy,1))
    return src

def row_count(tier,k):
    return UPPER[k] if tier==3 else TIERS[tier][-1]

def tunnel(tier,k):
    if tier==0:
        if k==3:return (0,15,4.433)
        if k%2==0:return (16,24,3.038)
    if tier==1 and k%2==1:return (7,14,2.751)
    if tier==3 and k>=5:return (7,13,2.978)
    return (-1,-1,0)

def available(tier,k,j):
    length=block_length(tier,k,j+.5)
    lo,hi,w=tunnel(tier,k)
    gap=w+.236 if lo<=j<hi else 0
    landing=1.371 if tier!=2 else 1.125
    if tier==3 and k==0:return []
    a=landing/(2*length)
    if gap:
        u=.5-gap/(2*length)
        return [(a,u),(1-u,1-a)] if (u-a)*length>.49 else []
    return [(a,1-a)]

def bay_k(tier,k,j,u):
    if k!=10:return k+u
    # Arc-length fraction through the join between the two centres.
    re,a=bowl_info(tier)
    d=TIERS[tier][6]*j
    cut=.5*(re+d)*a/10.5/block_length(tier,k,j)
    return k+(.5*u/cut if u<cut else .5+.5*(u-cut)/(1-cut))

def bays(tier,k,j):
    a,b,width=tunnel(tier,k)
    if a<=j<b:
        half=width*.5/block_length(tier,k,j+.5)
        return [(0,.5-half),(.5+half,1)]
    return [(0,1)]

def seating_plan():
    # Reconstruct 91,000 nominal places. Allocate seats by usable row length
    # after subtracting aisles and tunnel mouths. This is not a seating chart.
    rows=[]
    extras=[]
    total=0
    for t in range(4):
        for k in range(15):
            for j in range(row_count(t,k)):
                width=block_length(t,k,j+.5)
                for lo,hi in available(t,k,j):
                    length=width*(hi-lo)
                    n=floor(length/.505)
                    if length/(n+1)>.478:
                        extras.append((-length/(n+1),len(rows)))
                    rows.append([t,k,j,lo,hi,n])
                    total+=n
    for score,i in sorted(extras)[:22750-total]:rows[i][-1]+=1
    if sum(r[-1] for r in rows)!=22750:raise RuntimeError("seat count")
    return rows

# Assembly: loadbearing
def loadbearing(root):
    colours()
    root["design_grid"]=[313,266,37.958]
    root["roof_projection"]=[332.3,296.4]
    root["opening_above"]=[185.3,127.5]
    root["opening_below"]=[186.718,127.504]
    root["key_levels"]=[0,GROUND,40.1,68.5,TOP]
    props,arms,diags,lower,ridge,web,rim,bases,welds,crib=[skin() for i in range(10)]
    primary=node("twenty-four-portals",root,stations=24,depth=12)
    for k in range(COUNT):
        a=station(k)
        c=foot(k)
        n=normal(k)
        lat=left(n)
        z=roof_height(c)-12
        head=level(c,z)
        # The diamond spine is plumb. Two rectangular legs lean out and
        # turn into the upper chords. The largest face stays on the outside.
        band_box(props,"back",[c,head],[n*.781+lat*.624]*2,1.596,1.284)
        box(bases,"ash",c+UP*.354+n*.331,(3.36,3.642,.781),-a,.081)
        box(bases,"gusset",c+UP*.732+n*.33,(3.11,3.374,.194),-a,.042)
        for j in (-1,1):
            for m in range(7):
                pos=c+n*(j*1.482+.33)+lat*(m-3)*.419
                drum(bases,"joint",.073,.81,.89,8,pos)
                drum(bases,"weld",.05,.87,.953,6,pos)
        for sign in (-1,1):
            coords,bend,target,t=steel_arm(k,sign)
            # Both legs share the same shoe. Lower web nodes correspond
            # to the diamonds visible through the outside frame.
            az=station(k)
            delta=mod(coords[12][0]-az)
            coords=[(a+sign*.004*(1-u),u) if u<1 else (a,u) for a,u in coords]
            pts=wallline(arms,"outer",coords,1.2,1.2)
            arm=pts[12]
            h=clip((z-GROUND)/(arm.z-GROUND))
            root_arm=ext(az+delta*h,h)
            beam(diags,"back",head,root_arm,1.08,.995)
            # The odd portals span a crossing landing. Set the two web
            # nodes on its upper and lower chords to keep both runs open.
            edges=[.038,.286,.527,.77,1]
            if k%2:
                edges=[.038]+[(s-GROUND)/(z-GROUND) for s in (10.443,15.579,21.812)]+[1]
            for i,(s1,s2) in enumerate(zip(edges,edges[1:])):
                first=level(c,lerp(GROUND,z,s1))
                last=level(c,lerp(GROUND,z,s2))
                mid=(s1+s2)*.5*h
                outer=ext(az+delta*mid,mid)
                if k%2 and i==2:
                    lower_lip=ext(az+delta*s1*h,s1*h)
                    upper_lip=ext(az+delta*s2*h,s2*h)
                    if sign<0:
                        beam(diags,"back",upper_lip,last,.826,.781)
                    else:
                        beam(diags,"back",lower_lip,first,.826,.781)
                else:
                    if i>0:
                        beam(diags,"internal",first,outer,.878,.761)
                    beam(diags,"body",outer,last,.826,.781)
            # Triangulate the curved steel haunch.
            for p,q in [(arm,head),(bend,head),(pts[22],head)]:
                beam(diags,"body",p,q,.788,.71)
            beam(diags,"beam",arm,level(bend,z+5.473),.562,.527)
            beam(diags,"beam",level(bend,z+5.473),head,.562,.527)
            for p in [3,8,12,16,21,26]:
                at=pts[p]
                tangent=(pts[p+1]-pts[p-1]).normalized()
                surf=nwall(*coords[p])
                band_box(welds,"edge",[at-tangent*.016,at+tangent*.016],[surf,surf],1.211,1.211,.049)
        # Each half truss is developed independently up to its tangent.
        # This keeps the four clipped ends where the grid is tightest.
        for sign in (1,-1):
            _,bend,target,t=steel_arm(k,sign)
            contact=opening(t)
            base=xy(foot(k))
            length=(target-base).length
            cells=round(length/13.79)
            def railpath(u,upper):
                p=lerp(base,contact if upper else target,u)
                return top(p,0 if upper else 12)
            path=[railpath(i/cells,True) for i in range(cells+1)]
            under=[railpath(i/cells,False) for i in range(cells+1)]
            roofline(ridge,"pearl",[bend]+path,1.024,1.022)
            roofline(lower,"body",under,.837,.871)
            for j in range(cells):
                u=(j+.5)/cells
                m=railpath(u,False)
                for x in [path[j],path[j+1]]:
                    beam(web,"body",x,m,.69,.682)
                if j==0 or j==cells-1 or j%3==1:
                    beam(web,"beam",path[j],under[j],.628,.634)
                near=path[j].lerp(path[j+1],.5)
                if j%2==0:
                    beam(web,"internal",m,near,.319,.323)
                if j>=cells-2:continue
                bp=xy(near)
                n=left(xy(target-base).normalized())
                p,q=top(bp+n*3.461,6),top(bp-n*3.461,6)
                beam(crib,"internal",path[j],p,.25,.252)
                beam(crib,"internal",path[j+1],q,.25,.252)
                beam(crib,"internal",p,q,.213,.227)
                beam(crib,"internal",m,p,.218,.227)
                beam(crib,"internal",m,q,.218,.227)
        p,q,r,s,a,b=closing_path(k)
        # Lower faces remain visible through the side screens.
        if abs(mod(a-b))>.008:
            path=[top(opening(a+mod(b-a)*i/5)) for i in range(6)]
            roofline(ridge,"ceramic",path,1.108,1.03)
            roofline(lower,"body",[top(opening(a+mod(b-a)*i/5,True),12) for i in range(6)],.942,.984)
    for i in range(144):
        a,b=i*tau/144,(i+1)*tau/144
        p,q=top(opening(a)),top(opening(b))
        x,y=top(opening(a,True),12),top(opening(b,True),12)
        beam(rim,"pearl",p,q,1.2,1.195)
        beam(rim,"beam",x,y,1.032,.983)
        if i%2==0:beam(rim,"body",p,x,.737,.73)
        if i%2==0:beam(rim,"beam",p,y,.492,.58)
        else:beam(rim,"beam",q,x,.492,.58)
    for s,key in [(props,"vertical-diamond-posts"),(arms,"forty-eight-shoulders"),
                  (diags,"portal-haunches"),(lower,"segmented-lower-chords"),
                  (ridge,"tangent-upper-chords"),(web,"warren-truss-webs"),
                  (rim,"oculus-girder"),(bases,"column-shoes"),
                  (welds,"shoulder-splices"),(crib,"web-bridging")]:
        finish(s,key,primary)

# Assembly: secondary
def secondary(root):
    colours()
    group=node("interwoven-steel",root)
    RNG[0]=432844
    chords,facing,gutter,braces,joins,lanes,saddles=[skin() for i in range(7)]
    # Secondary frames pass through rotated planes on the sloping wall.
    # Across the roof each straight line joins the two fillets and stays
    # outside the inner ring. The as-built adjustments are inferred.
    legs=[]
    for k in range(COUNT):
        for side in (-1,1):
            profile=steel_arm(k,side)[0]
            legs.append((station(k)+side*.004,profile[12][0]))
    def landing(a,h,skip=0):
        best=1e6
        drift=0
        for x,y in legs:
            j=mod(x+h*mod(y-x)-a)
            if skip>abs(j):continue
            if abs(j)<best:best,drift=abs(j),j
        return a+drift
    for j in range(24):
        for sign in [1,-1]:
            a,b,k1,k2=secondary_span(j,sign)
            p,q=shoulder(a),shoulder(b)
            samples=circle(0,1,18)
            pts=[top(lerp(p,q,t),.019) for t in samples]
            roofline(chords,"ceramic" if j%2 else "torsion",pts,1.002,1.012)
            for d in [-1,1]:
                side=left(q-p).normalized()*d*.423
                for x,y in zip(pts,pts[1:]):
                    beam(gutter,"bar",x+side+UP*.523,y+side+UP*.523,.084,.045)
            for i in [3,7,11,15]:
                u=pts[i]
                w=pts[i+2]
                beam(braces,"edge",u-UP*.438,w-UP*3.31,.284,.313)
                beam(braces,"mesh",u-UP*3.47,w-UP*.454,.284,.313)
                beam(braces,"internal",u-UP*3.415,w-UP*3.343,.28,.272)
            for index in (0,1):
                a0,a1=(a,b) if index==0 else (b,a)
                orient=sign if index==0 else -sign
                at=shoulder(a0)
                d=(at-shoulder(a1)).normalized()
                enda=intersection(at,d,AX-.608,AY-.607)
                # The main run continues to a column or terminates where
                # it meets a steep brace. Part of the lower bay stays open.
                sta=round(k1 if index==0 else k2)
                span=sample(RNG,.384,1.254)
                low=enda-orient*span*DA
                anchor=station(round(sta-orient*span))
                low=low+mod(anchor-low)*.635
                ht=sample(RNG,.191,.513)
                if index==0 and j%3!=0:
                    low=anchor
                    ht=.028
                elif j%5==2:
                    ht=.639
                low=landing(low,ht)
                spanang=mod(enda-low)
                coords=[(low+spanang*(t-ht)/(1-ht),t) for t in circle(ht,1,14)]
                for t in circle(1,2,15)[1:]:
                    ax,ay=ext(pi/2,t).x,ext(0,t).y
                    coords.append((intersection(at,d,ax,ay),t))
                run=wallline(facing,"pearl" if index else "outer",coords,1.186,1.161,.057)
                if ht>.05:
                    # The shoe of the brace lands on a collector.
                    h2=max(.053,clip(ht+sample(RNG,-.385,.378)))
                    a2=landing(low+orient*.185,h2,.086)
                    b2=mod(a2-low)
                    coords2=[(low+b2*t,lerp(ht,h2,t)) for t in circle(0,1,9)]
                    wallline(joins,"ceramic",coords2,1.187,1.087,.077)
                for i in [5,11,17,21,25]:
                    p1,p2=run[i-1],run[i+1]
                    surf=nwall(*coords[i])
                    center=run[i]
                    u=(p2-p1).normalized()*.022
                    band_box(joins,"edge",[center-u,center+u],[surf,surf],1.195,1.169,.041)
    for j in range(COUNT):
        # Triangulate the lower skirt, deliberately allowing horizontal
        # apertures under the long external stairs. The courses below are
        # unrelated to the level concrete concourses behind them.
        for orient in (-1,1):
            h=(.152,.245,.309,.114,.181,.221)[(j+orient*2)%6]
            z=(.616,.762,.89,.552,.684,.773)[(j+3*orient)%6]
            first=j if orient==1 else j+1
            a0=landing(station(first)+orient*.054,h)
            a1=landing(station(first+orient*sample(RNG,1.19,1.716)),z)
            a2=mod(a1-a0)
            coords=[(a0+a2*t,lerp(h,z,t)) for t in circle(0,1,20)]
            wallline(joins,"torsion",coords,1.177,1.119,.076)
        # Narrow, steep infill webs land between the main V-shaped legs.
        # Their upper ends share existing crossings on the inclined wall.
        for i in range(2 if j%4 in (0,2) else 1):
            x=j+sample(RNG,.124,.455)+i*.367
            low=station(x)
            ht=sample(RNG,.496,.936)
            end=landing(low+sample(RNG,-.126,.155),ht,.011)
            coords=[(low+mod(end-low)*s,ht*s) for s in circle(0,1,19)]
            spine=wallline(joins,"outer",coords,1.091,1.085,.055)
            pos=level(spine[0],GROUND+.136)
            box(joins,"body",pos,(1.38,1.41,.278),-low,.031)
            for j1 in (-1,1):
                for j2 in (-1,1):
                    a1=pos+ray(low)*(j1*.594)+left(ray(low))*(j2*.594)
                    drum(joins,"bar",.058,.12,.189,6,a1)
        # Irregularly spaced additional collector lines across the eaves.
        p=xy(steel_arm(j,1)[1])
        mid=xy(steel_arm(j+3,-1)[1])
        path=[top(lerp(p,mid,t),.032) for t in circle(0,1,9)]
        roofline(lanes,"edge",path,.941,.958)
        p=top(opening(station(j+.5)),1.413)
        q=top(shoulder(station(j+.609)),1.52)
        for i in range(6):
            o=xy(lerp(p,q,i/6))
            u=xy(lerp(p,q,(i+1)/6))
            x,y=top(o,1.642),top(u,1.642)
            beam(saddles,"internal",x,y,.205,.323)
            if i%2==1:
                beam(saddles,"mesh",x,top(u,7.352),.225,.197)
    for s,key in [(chords,"secondary-roof-frames"),(facing,"rotated-facade-planes"),
             (gutter,"channel-gutters"),(braces,"secondary-inclined-braces"),
             (joins,"interwoven-collectors"),(lanes,"shoulder-edge-plates"),
             (saddles,"interior-saddles")]:
        finish(s,key,group)

# Assembly: roof
def panels():
    # Make a planar graph from the actual chord plan. Split members at
    # crossings. Walking the directed edges extracts the bounded cells
    # to be glazed, with no independent, arbitrary roof triangulation.
    edges=[]
    inside=[j*tau/144 for j in range(144)]
    outside=[j*tau/144 for j in range(144)]
    for j in range(COUNT):
        for sign in (-1,1):
            arc,bend,_,theta=steel_arm(j,sign)
            inside.append(theta%tau)
            outside.append(arc[-1][0]%tau)
            edges.append((xy(bend),opening(theta)))
            a,b,_,_=secondary_span(j,sign)
            edges.append((shoulder(a),shoulder(b)))
            outside.extend([a%tau,b%tau])
        edges.append((xy(steel_arm(j,1)[1]),xy(steel_arm(j+3,-1)[1])))
    for boundary,is_opening in [(inside,True),(outside,False)]:
        angles=sorted(set(boundary))
        for i,a in enumerate(angles):
            b=angles[i-1]
            edges.append((opening(a),opening(b)) if is_opening else (shoulder(a),shoulder(b)))
    def cross(p,q):return p.x*q.y-p.y*q.x
    pts={}
    def key(p):
        k=(round(p.x,3),round(p.y,3))
        pts[k]=p
        return k
    chops=[[(0,key(p)),(1,key(q))] for p,q in edges]
    for i,(a,b) in enumerate(edges):
        d=b-a
        for j in range(i):
            p,q=edges[j]
            if min(a.x,b.x)>max(p.x,q.x)+.001 or min(p.x,q.x)>max(a.x,b.x)+.001:continue
            if min(a.y,b.y)>max(p.y,q.y)+.001 or min(p.y,q.y)>max(a.y,b.y)+.001:continue
            e=q-p
            det=cross(d,e)
            if abs(det)<.000001:continue
            s=cross(p-a,e)/det
            t=cross(p-a,d)/det
            if min(s,t)<-.000001 or max(s,t)>1.000001:continue
            if s<1e-6:k=key(a)
            elif s>.999999:k=key(b)
            elif t<1e-6:k=key(p)
            elif t>.999999:k=key(q)
            else:k=key(a+d*s)
            chops[i].append((s,k))
            chops[j].append((t,k))
    adj={}
    for cuts in chops:
        nodes=[j for _,j in sorted(cuts)]
        for a,b in zip(nodes,nodes[1:]):
            if a==b:continue
            adj.setdefault(a,set()).add(b)
            adj.setdefault(b,set()).add(a)
    tours={}
    for k,ns in adj.items():
        tours[k]=[a for _,a in sorted([(atan2(a[1]-k[1],a[0]-k[0]),a) for a in ns])]
    seen=set()
    cells=[]
    for first in tours:
        for second in tours[first]:
            cycle=[]
            a,b=first,second
            while (a,b) not in seen:
                seen.add((a,b))
                cycle.append(pts[a])
                ns=tours[b]
                a,b=b,ns[ns.index(a)-1]
            if len(cycle)<3:continue
            area=.5*sum(cross(cycle[j-1],p) for j,p in enumerate(cycle))
            if .049<area<3250:
                cells.append((area,cycle))
    # The analytic annulus includes small slivers lost to the polygonal
    # approximation. A missing oculus boundary loses entire panel rows.
    area=sum(a for a,poly in cells)
    expected=pi*(139.8*157.52-HX*HY)
    if abs(area-expected)>.001*expected:
        raise RuntimeError("Incomplete roof panel coverage")
    return cells

def roof(root):
    colours()
    films,trim,purlins,ceiling,arches,side,frame,lights,cap=[skin() for i in range(9)]
    cells=panels()
    group=node("double-membrane",root,local_fields=len(cells),plan_coverage_m2=sum(a for a,p in cells))
    RNG[0]=344141
    count=0
    for area,poly in cells:
        # The smallest fragments belong to the cap plates. Larger voids
        # receive individually cambered fields. Panel seams are inferred.
        center=sum(poly,v(0,0))/len(poly)
        n=len(poly)
        if area<6:
            for i,p in enumerate(poly):
                q=poly[i-1]
                solid(trim,"panel",[top(center,.164),top(q,.164),top(p,.164)])
            continue
        count+=1
        rise=min(.655,.072*sqrt(area))
        crown=top(center,.226-rise)
        for i,p in enumerate(poly):
            q=poly[i-1]
            length=(p-q).length
            x,y=top(q,.187),top(p,.187)
            if length<.012:continue
            # The edge of the film is captured below the capping strip.
            # Use two courses to carry the slight pillow across its span.
            div=max(1,ceil(length/5))
            for j in range(div):
                u,w=lerp(q,p,j/div),lerp(q,p,(j+1)/div)
                a,b=top(u,.19),top(w,.19)
                d,e=top(lerp(center,u,.721),.188-.664*rise),top(lerp(center,w,.721),.188-.664*rise)
                key="wing" if area>188 else "etfe"
                checker(films,key,[a,b,e,d])
                solid(films,key,[crown,d,e])
            if length>2.45 and area>14.1:
                v1=top(lerp(p,q,.5),.129)
                if i%2==0 and area>32:
                    tube(purlins,"mesh",[v1,top(lerp(v1,center,.5),.195-.689*rise),crown],.064,6)
                beam(trim,"body",x+UP*.108,y+UP*.108,.207,.133)
    group["cambered_fields"]=count
    # The acoustic soffit below the space frame has its own seam layout.
    # Approximate 13 m separation; the reveal is laced with mesh windows.
    cells=96
    def soff(a,u,h=0):
        p=lerp(opening(a,True),foot_by_angle(a),u)
        return top(p,12.915+h)
    def foot_by_angle(a):
        return v(PX*sin(a),PY*cos(a))
    for i in range(cells):
        a,b=tau*i/cells,tau*(i+1)/cells
        for j in range(8):
            p,q=soff(a,j/8),soff(b,j/8)
            x,y=soff(a,(j+1)/8),soff(b,(j+1)/8)
            mid=soff((a+b)*.5,(j+.5)/8,.182)
            for u,w in [(p,x),(x,y),(y,q),(q,p)]:
                solid(ceiling,"ptfe",[u,w,mid])
            rod(arches,"beam",p,x,.081,7)
            rod(arches,"mesh",p,q,.073,7)
            if j%2==0:
                rod(arches,"edge",p,mid,.022,6)
                rod(arches,"edge",y,mid,.022,6)
        # Upper cantilever returns. Use a narrow strip to reveal the
        # secondary sections on the underside of the rounded roof.
        for j in range(9):
            t,u=1.114+.886*j/9,1.114+.886*(j+1)/9
            p,q=skin_point(a,t,.228),skin_point(b,t,.228)
            x,y=skin_point(a,u,.228),skin_point(b,u,.228)
            checker(films,"wing",[p,x,y,q])
            beam(trim,"mesh",p,x,.045,.062)
            if j==0:rod(trim,"beam",p,q,.054,7)
        def rimpoint(az,h):
            p=lerp(opening(az,True),opening(az),h)
            return top(p-xy(p).normalized()*.649,12.892-13.069*h)
        for lo,hi in [(0,.103),(.103,.291),(.291,.691),(.691,1)]:
            p,q=rimpoint(a,lo),rimpoint(b,lo)
            x,y=rimpoint(a,hi),rimpoint(b,hi)
            window=.103==lo and i%8 in [1,2,3,4,5,6]
            checker(side,"glass" if window else "membrane",[p,q,y,x])
            if window:
                beam(side,"edge",p,y,.106,.109)
                for k in range(3):
                    rod(frame,"mesh",lerp(p,x,(k+1)/4),lerp(q,y,(k+1)/4),.036,7)
            beam(frame,"edge",p,x,.131,.145)
            beam(frame,"back",p,q,.091,.122)
        p,q=rimpoint(a,1),rimpoint(b,1)
        beam(frame,"cap",p,q,.365,.384)
        # Camera and floodlight racks are on the long edges of the opening.
        if abs(sin(a))>.65 and i%8 in [1,2,3,4,5,6]:
            center=lerp(p,q,.5)
            normal=xy(center).normalized()
            az=polar(normal)
            for z in [.805,1.44]:
                beam(lights,"rail",p+UP*z,q+UP*z,.092,.097)
            for k in range(6):
                pos=lerp(p,q,(k+.5)/6)
                if k%2==0:beam(lights,"bar",pos,pos+UP*1.62,.081,.081)
                for z in [.754,1.313]:
                    c=pos+UP*z
                    box(lights,"mesh",c,(.536,.383,.436),-az,.023,.246)
                    box(lights,"flood",c-normal*.184-UP*.038,(.482,.055,.363),-az,.02,.246)
        # Crest cap strips and fixings traced around the opening-side edge
        # of the rolled corner. The highest capping follows the 69.21 m level.
        for j in range(4):
            ca=lerp(a,b,j/4)
            cb=lerp(a,b,(j+1)/4)
            u,w=top(shoulder(ca)),top(shoulder(cb))
            beam(cap,"edge",u+UP*.295,w+UP*.295,.206,.31)
            if i%4==0 and j==0:
                h=min(TOP,u.z+.71)
                drum(cap,"body",.122,.277,h-u.z,10,u)
    for s,k in [(films,"etfe-outer-film"),(trim,"aluminium-seam-trim"),
                (purlins,"film-subframes"),(ceiling,"acoustic-soffit"),
                (arches,"soffit-tubes"),(side,"oculus-lining"),(frame,"inner-screen-posts"),
                (lights,"lighting-banks"),(cap,"crest-cappings")]:
        finish(s,k,group)

# Assembly: tiers
def tiers(root):
    colours()
    group=node("precast-seating-bowl",root)
    tread,riser,rails,gang,portals,bulk,mark,gates=[skin() for _ in range(8)]
    for t in range(4):
        pitch=TIERS[t][6]
        for k in range(15):
            rows=row_count(t,k)
            lo,hi,width=tunnel(t,k)
            for j in range(rows):
                z=level_of(t,j)
                zp=level_of(t,j-1) if j else z-(.411 if t==0 else .915)
                for a,b in bays(t,k,j):
                    def point(u,jj,h):
                        return walk(t,bay_k(t,k,j+.5,u),jj,h)
                    for e in range(3):
                        u=lerp(a,b,e/3)
                        w=lerp(a,b,(e+1)/3)
                        p,q=point(u,j,z),point(w,j,z)
                        x,y=point(u,j+1,z),point(w,j+1,z)
                        checker(tread,"steps" if t==0 else "terrace",[p,q,y,x])
                        checker(riser,"ash",[level(q,zp),level(p,zp),p,q])
                        beam(mark,"joint",p,q,.035,.033)
                        if j==0:
                            beam(bulk,"stairs",p,q,.324,.318)
                            # Fascia and glazed edge protecting the front row.
                            h=.727 if t!=2 else .844
                            beam(rails,"rail",p+UP*h,q+UP*h,.064,.072)
                            beam(rails,"bar",p,p+UP*h,.067,.081)
                            if t:
                                checker(rails,"box-pane" if t==2 else "ruby",[p,q,q+UP*h,p+UP*h])
                            elif k!=3:
                                beam(rails,"rail",p+UP*.335,q+UP*.335,.038,.047)
                        # The underside of the inclined tiers is visible
                        # from the circulation galleries and between legs.
                        x0=level(x,z-.929)
                        y0=level(y,z-.929)
                        if t:
                            checker(bulk,"terra" if t==3 else "internal",
                                    [level(q,zp-.913),level(p,zp-.913),x0,y0])
                        if j==rows-1:
                            checker(bulk,"maroon" if t==3 else "body",[x,x0,y0,y])
                            beam(rails,"rail",x+UP*1.096,y+UP*1.096,.065,.069)
                            beam(rails,"rail",x,x+UP*1.107,.059,.055)
                    if a>.001 or b<.999:
                        side=a if a>.001 else b
                        p,q=point(side,j,z),point(side,j+1,z)
                        h=level_of(t,lo)
                        beam(portals,"steps",p+UP*.128,q+UP*.128,.218,.231)
                        if j>lo:
                            checker(portals,"ash",[level(p,h-.25),level(q,h-.25),q,p])
                        rod(portals,"rail",p+UP*1.093,q+UP*1.093,.047,8)
                        rod(portals,"rail",p,p+UP*1.093,.039,7)
                        if j==hi-1:
                            r=point(1-side,j+1,z)
                            if b<.999:
                                beam(portals,"stairs",q,r,.353,.357)
                                beam(gates,"niche",q-UP*.311,r-UP*.311,.34,.426)
                                beam(gates,"warm",q-UP*.341,r-UP*.341,.377,.053)
                if lo<=j<hi:
                    a,b=bays(t,k,j)
                    p,q=point(a[1],j,level_of(t,lo)),point(b[0],j,level_of(t,lo))
                    x,y=point(a[1],j+1,level_of(t,lo)),point(b[0],j+1,level_of(t,lo))
                    checker(portals,"bridge",[p,q,y,x])
                # The radial stair at each block joint has finer steps than
                # the seat planks. Handrails are broken up at the landings.
                for side in (0,1):
                    fraction=(.671 if t!=2 else .54)/block_length(t,k,j+.5)
                    first=side if side==0 else side-fraction
                    end=side+fraction if side==0 else side
                    a0,a1=bay_k(t,k,j+.5,first),bay_k(t,k,j+.5,end)
                    if j+1==rows:continue
                    rise=level_of(t,j+1)-z
                    div=2 if t==0 else 3
                    for m in range(div):
                        h=z+.009+rise*m/div
                        l0,l1=j+m/div,j+(m+1)/div
                        p,q=walk(t,a0,l0,h),walk(t,a1,l0,h)
                        x,y=walk(t,a0,l1,h),walk(t,a1,l1,h)
                        checker(gang,"stairs",[p,q,y,x])
                        beam(gang,"body",x-UP*.074,y-UP*.074,.077,.164)
                        beam(mark,"line",p,q,.054,.026)
                    if side==1 and j%6 in (1,2,3):
                        p,q=walk(t,k+1,j,z),walk(t,k+1,j+1,z+rise)
                        rod(rails,"rail",p+UP*.895,q+UP*.895,.038,7)
                        if j%6==1:rod(rails,"rail",p,p+UP*.895,.041,7)
                        if j%6==3:rod(rails,"rail",q,q+UP*.895,.041,7)
            if t==3 and k and rows>UPPER[k-1]:
                for j in range(UPPER[k-1],rows):
                    z=level_of(t,j)
                    p,q=walk(t,k,j,z),walk(t,k,j+1,z)
                    beam(rails,"rail",p+UP*.897,q+UP*.897,.05,.05)
                    beam(rails,"rail",p,p+UP*.897,.058,.062)
                    checker(bulk,"terra",[p,q,q-UP*.962,p-UP*.993])
    for s,key in [(tread,"tangential-seat-planks"),(riser,"precast-risers"),(rails,"bowl-handrails"),
              (gang,"radial-aisles"),(portals,"vomitories"),(bulk,"cantilever-soffits"),
              (mark,"step-noses"),(gates,"gate-lightboxes")]:
        sections(group,key,s)

# Assembly: chairs
def chairs(root):
    colours()
    rows=seating_plan()
    family=node("athletics-seating",root,capacity=91000,layout="2008 estimate")
    RNG[0]=42935
    # Individual curved bucket shells include a return around the lip.
    # All have a pedestal set into the riser below. Edit any quarter to
    # update the linked sections without 91,000 independent scene objects.
    profiles=[]
    for s,r in [(-.222,1),(-.132,0),(.132,0),(.222,1)]:
        cross=[(-.219+.024*r,.438),(-.201+.014*r,.387),(.162,.372),
               (.222,.479),(.282-.04*r,.841-.075*r),(.248-.052*r,.876-.075*r),
               (.15-.018*r,.545),(.101,.441+.034*r),(-.094,.428+.024*r)]
        profiles.append([(s,p,h) for p,h in cross])
    for t,name in enumerate(["lower","middle","suites","upper"]):
        s=skin()
        count=0
        for tier,k,j,a,b,number in rows:
            if t!=tier:continue
            z=level_of(t,j)
            for i in range(number):
                u=lerp(a,b,(i+.5)/number)
                bay=bay_k(t,k,j+.5,u)
                pt,back,across=at_bowl(t,bay,j+.463)
                pt=level(pt,z)
                g=sample(RNG)
                red=("poppy","chilli","cranberry")[int(sample(RNG,0,3))]
                light=("white","cloud","silk")[int(sample(RNG,0,3))]
                blend=(.029+.104*j/35,.145+.513*j/25,.316,.77+.203*j/36)[t]
                key=light if g<blend else red
                if .76<g<.812 and t==1:key="rose"
                rows3=[[tuple(pt+across*w+back*d+UP*h) for w,d,h in section] for section in profiles]
                loft(s,key,rows3,smooth=True,caps=True)
                # Low-profile rectangular post, visible in the aisle study.
                o=pt+back*.022
                beam(s,"rail",o-UP*.021,o+UP*.416,.076,.084,across)
                count+=1
        src=sections(family,name+"-bucket-seats",s)
        src["chairs_per_quadrant"]=count
        family[name]=count*4

# Assembly: concourse
def concourse(root):
    colours()
    zone=node("concrete-bowl-and-galleries",root)
    slab,frames,wall,counters,glass,balconies,mullions=[skin() for _ in range(7)]
    balconies2,lamps,shield,consoles,ribbon_lights,rakes=[skin() for _ in range(6)]
    floors=[GROUND,10.742,15.324,19.871,24.654,29.249]
    def distance(k):
        p,d,t=at_bowl(3,k,0)
        a=intersection(p,d,PX,PY)
        return (v(sin(a)*PX,cos(a)*PY)-xy(p)).length
    def g(k,loc,z):
        p,d,w=at_bowl(3,k,0)
        return level(p+d*loc,z)
    def edge(k,i):
        return distance(k)-(7.46,7.98,6.53,6.184,5.92,5.874)[i]
    def floor_start(k,i):
        # Depth depends on the projection of the overhanging tiers.
        p,d,w=at_bowl(3,k,0)
        j=[19,6,16,24,1,11][i]
        r=[0,1,1,1,3,3][i]
        return (walk(r,k,j,0)-xy(p)).dot(d)
    def chandelier(p):
        # Suspended faceted fixtures on the gallery grid.
        h=2.398
        rod(lamps,"rail",p,p-UP*(h-1),.036,7)
        at=p-UP*h
        drum(lamps,"flood",.624,.105,.734,10,at)
        for i in range(10):
            a=tau*i/10
            b=tau*(i+1)/10
            x=at+ray(a)*1.065+UP
            y=at+ray(b)*1.065+UP
            u=at+ray((a+b)*.5)*.339
            solid(lamps,"warm" if i%2 else "flood",[x,u,y])
            rod(lamps,"body",u,x,.029,6)
            rod(lamps,"rail",x,y,.027,6)
            rod(lamps,"mesh",x,at+UP*(h-.91),.025,6)
    for b in range(30):
        k=b/2
        end=k+.5
        high=b>=10
        o,d,t=at_bowl(3,k,0)
        # Inclined exposed columns tapering toward and along the bowl.
        skew=sin(5.08*b+.83)*.206
        p=g(k,edge(k,0)-2.149,GROUND)
        endk=min(15,max(0,k+skew))
        q=g(endk,edge(endk,5)-2.209,floors[5]-.244)
        if b:beam(frames,"stairs",p,q,.894,.853,d)
        else:beam(frames,"stairs",p+t*.231,q+t*.231,.432,.863,d)
        if b==29:
            beam(frames,"stairs",g(end,edge(end,0)-2.149,GROUND)-t*.223,
                 g(end,edge(end,5)-2.209,floors[5]-.241)-t*.223,.436,.86,d)
        beam(frames,"steps",g(k,5.61,GROUND-.141),g(k,1.763,24.43),.784,.887,d)
        beam(frames,"steps",g(k,-6.98,GROUND-.141),g(k,-8.64,14.72),.83,.819,d)
        for tier in (1,3):
            length=row_count(tier,int(k))
            j=0
            while j<length:
                j2=min(j+5,length)
                a=walk(tier,k,j,level_of(tier,j)-1.572)
                c=walk(tier,k,j2,level_of(tier,j2)-1.536)
                beam(rakes,"terra" if tier==3 else "body",a,c,1,1.2 if tier==3 else 1)
                j=j2
            if tier==3 and length>=13:
                seat=walk(3,k,length-1,level_of(3,length-1)-1.492)
                beam(rakes,"coral",g(k,edge(k,5)-3.257,29.162),seat,.963,1.11,d)
                if length>=24:
                    beam(rakes,"terra",g(k,8.74,24.259),walk(3,k,21,level_of(3,21)-1.35),.819,.966,d)
        for i in range(1,6):
            z=floors[i]
            lo=floors[i-1]
            dep=floor_start(k,i)
            length=edge(k,i)
            beam(frames,"body" if i<5 else "stairs",g(k,dep,z-.582),g(k,length,z-.582),.6,1)
            for j in range(2):
                u=k+.25*j
                w=u+.25
                p=g(u,edge(u,i),z)
                q=g(w,edge(w,i),z)
                a=g(u,floor_start(u,i),z)
                c=g(w,floor_start(w,i),z)
                loft(slab,"oyster",[[p,q,c,a],[p-UP*.203,q-UP*.203,c-UP*.203,a-UP*.203]],
                     smooth=False,caps=True)
                for h,wid,th,m in [(-.536,.934,.86,"stairs"),(-.061,1.083,.192,"body"),
                                     (-.893,.915,.161,"cream")]:
                    beam(balconies,m,p+UP*h,q+UP*h,wid,th)
                is_exit=i==5 and any(abs(mod(atan2(p.x/PX,p.y/PY)-station(jj+ss*.177)))<.021 for ss in (-1,1) for jj in range(0,24,2))
                for h in ([] if is_exit else (.166,1.178)):
                    beam(balconies2,"rail",p+UP*h,q+UP*h,.063,.069)
                for h in ([] if is_exit else (0,.5)):
                    base=lerp(p,q,h)
                    beam(balconies2,"bar",base,base+UP*1.195,.061,.062)
                if not is_exit:checker(balconies2,"ruby",[p,q,q+UP*1.147,p+UP*1.147])
                if i==5:
                    h=p.z+1
                    beam(ribbon_lights,"signal",p-UP*.983,q-UP*.983,.243,.131)
                # Lobbies and recessed entrances behind the public decks.
                a=g(u,edge(u,i-1)-7.281,lo)
                c=g(w,edge(w,i-1)-7.281,lo)
                opening=(b+i)%5 in (0,3,4) or i==1 or (i==5 and not high)
                if opening:
                    for f in range(3):
                        x,y=lerp(a,c,f/3),lerp(a,c,(f+1)/3)
                        checker(glass,"glass" if i==1 else "suite",[x,y,level(y,z-.2),level(x,z-.2)])
                        beam(mullions,"seal",x,level(x,z-.209),.086,.103,d)
                        if i==1:
                            pos=lerp(x,y,.823 if j==0 else .184)+d*.139
                            rod(mullions,"chrome",pos+UP*.617,pos+UP*1.629,.037,7)
                    beam(mullions,"seal",a+UP*2.684,c+UP*2.684,.143,.149)
                    beam(counters,"maroon",level(a,z-.782),level(c,z-.782),.759,.834)
                    beam(counters,"warm",level(a,z-1.211),level(c,z-1.211),.709,.058)
                else:
                    beam(wall,"lacquer" if i<5 else "terra",
                         level(a,(lo+z)/2),level(c,(lo+z)/2),.712,z-lo)
                    for h in [0,.5]:
                        beam(wall,"maroon",lerp(a,c,h)+d*.34,level(lerp(a,c,h)+d*.34,z-.324),.072,.097)
            if (i==5 or (b%2 and i%2)) and b>0:
                chandelier(g(k+.25,length-3.682,z-.173))
        # Faceted acoustic closure behind the last row and roll-over rail.
        rows=UPPER[int(k)]
        h=level_of(3,rows-1)
        for j in range(4):
            s=k+.125*j
            u=s+.125
            a=walk(3,s,rows+.982,h-.795)
            c=walk(3,u,rows+.982,h-.795)
            p=top(a,13.115)
            q=top(c,13.115)
            for v0,v1 in ((0,.237),(.237,.923),(.923,1)):
                i1,i2=lerp(a,p,v0),lerp(c,q,v0)
                i3,i4=lerp(c,q,v1),lerp(a,p,v1)
                checker(shield,"back-screen" if v0 else "body",[i1,i2,i3,i4])
                beam(shield,"mesh",i1,i4,.099,.112)
                beam(shield,"beam",i1,i2,.124,.165)
                if v0==.237:rod(shield,"beam",i1,i3,.033,6)
            beam(shield,"graphite",walk(3,s,rows,h-.644),a,.286,.266)
        # Dark glazed box fronts, continuous segmented advertising bands.
        for j in range(4):
            u=k+j*.125
            w=u+.125
            p=walk(2,u,3.637,21.93)
            q=walk(2,w,3.637,21.93)
            x,y=level(p,23.811),level(q,23.811)
            checker(glass,"suite" if j!=2 else "glass",[p,q,y,x])
            beam(mullions,"iron",p,x,.135,.092,d)
            beam(mullions,"rail",p,q,.159,.215)
            beam(mullions,"seal",x,y,.221,.278)
            if j==0:
                beam(wall,"iron",p,walk(2,u,6.738,21.931),.134,2.657)
            for tier,z,hue in ((1,9.294,"board"),(2,20.814,"board"),(3,24.329,"maroon")):
                a=walk(tier,u,-.438,z)
                c=walk(tier,w,-.438,z)
                beam(consoles,hue,a,c,.652,.769)
                beam(consoles,"rail",a-UP*.383,c-UP*.383,.697,.057)
                if tier==3:
                    beam(consoles,"signal",a-d*.345,c-d*.345,.099,.484)
                    beam(consoles,"brass-trim",a-d*.366+UP*.188,c-d*.366+UP*.188,.087,.167)
                if j==1 and tier==1:
                    beam(consoles,"warm",a-d*.338,c-d*.338,.101,.077)
    for s,key in [(slab,"concourse-slabs"),(frames,"inclined-concourse-columns"),
                  (wall,"service-cores"),(counters,"concession-canopies"),(glass,"box-fronts"),
                  (balconies,"precast-parapet-beams"),(balconies2,"ruby-deck-rails"),
                  (mullions,"lobby-doors"),(lamps,"folded-pendant-lights"),
                  (shield,"back-of-stand-screen"),(consoles,"ribbon-displays"),
                  (ribbon_lights,"rake-washing"),(rakes,"vermillion-tribune-beams")]:
        sections(zone,key,s)
    # Freestanding video displays on the two short ends, before the
    # 2015 changes. Inactive panels, with a rear access platform.
    s=skin()
    pos=125.731
    rect(s,"obsidian",-9.281,pos-.278,23.342,9.281,pos+.481,32.416,.112)
    for i in range(32):
        for j in range(12):
            x=-8.944+i*.559
            z=23.779+j*.691
            rect(s,"board" if (i+j)%5 else "gasket",x,pos-.344,z,x+.55,pos-.258,z+.683)
    for x in (-8.648,-5.04,0,5.04,8.648):
        beam(s,"bar",v(x,pos+.644,23.37),v(x,pos+.644,32.39),.336,.364)
        for z in (23.708,26.518):
            beam(s,"graphite",v(x,pos+.645,z),v(x,129.71,24.19),.318,.365)
    rect(s,"iron",-9.169,pos+.568,24.021,9.169,129.31,24.247)
    src=finish(s,"north-south-video-boards",zone)
    repeat(src,zone,az=pi)

# Assembly: flyovers
def flyovers(root):
    colours()
    parent=node("twelve-pairs-of-crossing-stairs",root)
    stairs,walls,ledge,lights,rails,flight,bridge,support=[skin() for _ in range(8)]
    top_z=29.249
    height=(top_z-GROUND)/150
    for pair in range(12):
        for direction in (1,-1):
            def point(u,d,h):
                k=pair*2+1+direction*(u-.5)*1.679
                a=station(k)
                p,n=foot(k,h),normal(k)
                # The climbing outer face follows the batter of the wall.
                # Return stairs stay behind the upright truss spine.
                if direction>0:
                    r=ext(a,(h-GROUND)/(ext(a,1).z-GROUND))
                    return level(r,h)-n*(.492+d)
                return p-n*(1.125+d)
            def ramp(start,end,lo,hi,count):
                for j in range(count):
                    u=lerp(start,end,j/count)
                    w=lerp(start,end,(j+1)/count)
                    z0=lerp(lo,hi,j/count)
                    z=lerp(lo,hi,(j+1)/count)
                    p,q=point(u,.193,z0),point(u,3.109,z0)
                    a,c=point(w,.193,z),point(w,3.109,z)
                    checker(stairs,"steps",[level(p,z),level(q,z),c,a])
                    if hi>lo:checker(stairs,"back",[p,q,level(q,z),level(p,z)])
                    beam(ledge,"mesh",level(p,z+.004),level(q,z+.004),.048,.025)
                a,c=point(start,1.647,lo),point(end,1.647,hi)
                beam(flight,"stairs",a-UP*.357,c-UP*.357,2.952,.649)
                for d in (0,3.325):
                    p,q=point(start,d,lo),point(end,d,hi)
                    n=xy(point(start,0,lo)-point(start,1,lo)).normalized()
                    orient=-1 if not d else 1
                    beam(walls,"outer" if d==0 else "ceramic",p+UP*.078,q+UP*.078,.42,1.2)
                    beam(walls,"outer",p+UP*.79,q+UP*.79,.248,.753)
                    beam(ledge,"cap",p+UP*1.165,q+UP*1.165,.278,.068)
                    x=p+UP*.879+n*orient*.269
                    y=q+UP*.879+n*orient*.269
                    rod(rails,"rail",x,y,.046,8)
                    for j in range(4 if count>1 else 1):
                        center=lerp(x,y,(j+.5)/(4 if count>1 else 1))
                        beam(rails,"bar",center,center-n*orient*.18-UP*.061,.046,.047)
                        if j%2==0:
                            peg=center-UP*.39-n*orient*.046
                            tangent=xy(y-x).normalized()
                            beam(lights,"board",peg-tangent*.276,peg+tangent*.276,.056,.272)
                            pos=peg+n*orient*.036
                            beam(lights,"warm",pos-tangent*.237,pos+tangent*.237,.034,.21)
            for i in range(10):
                u=(i+.161)/10
                w=(i+.839)/10
                lo=GROUND+height*i*15
                hi=lo+height*15
                ramp(u,w,lo,hi,15)
                end=(i+1.161)/10 if i!=9 else 1
                ramp(w,end,hi,hi,1)
                if i==0:
                    ramp(0,u,lo,lo,1)
                p=point((w+end)*.5,.041,hi-.384)
                q=point((w+end)*.5,3.368,hi-.384)
                beam(support,"torsion",p,q,.7,.61)
                if i in (1,3,5,7):
                    k=pair*2+1+direction*((w+end)*.5-.5)*1.679
                    h=hi-(2.81 if i==5 else 1.294)
                    base=foot(k,h)
                    top0=base+normal(k)*(.146 if direction>0 else -.849)
                    beam(support,"body",q if direction>0 else p,top0,.45,.485)
                    if i in (3,5):
                        beam(support,"body",top0,foot(pair*2+1,h-(3.612 if i==5 else 1.43)),.455,.461)
                    else:
                        post=pair*2+(2 if direction*(i-4.5)>0 else 0)
                        if i==1:
                            shoe=foot(k-direction*.082,GROUND+.124)
                            beam(support,"body",top0,shoe,.548,.535)
                            box(support,"body",shoe,(.885,.936,.256),-station(k),.038)
                        else:
                            beam(support,"body",top0,foot(post,h-1.64),.455,.461)
            # Short final landings join the floor behind the two flights.
            a=point(1,1.654,top_z)
            k=pair*2+1+direction*.8395
            a-=left(normal(k))*direction*1.569
            b=foot(k,top_z)-normal(k)*6.574-left(normal(k))*direction*1.569
            beam(bridge,"stairs",a-UP*.334,b-UP*.334,3.803,.625)
            side=left(normal(k))
            p=a-side*direction*1.881
            q=b-side*direction*1.881
            beam(bridge,"pearl",p+UP*.467,q+UP*.467,.269,1.229)
            rod(rails,"rail",p+UP*1.129,q+UP*1.129,.049,8)
    for s,name in [(stairs,"external-stair-treads"),(walls,"box-stringers"),
                   (ledge,"stair-noses"),(lights,"step-lights"),(rails,"gallery-handrails"),
                   (flight,"crossing-flights"),(bridge,"deck-connections"),(support,"stair-hangers")]:
        finish(s,name,parent)

# Assembly: athletics
def athletics(root):
    colours()
    parent=node("summer-athletics-configuration",root)
    grass,track,kerb,lines,field,marks,rails,boundary=[skin() for j in range(8)]
    R,L,D=36.50,42.195,1.22
    # The calculation line is 0.30 m from the kerb in lane one and
    # 0.20 m from the lane line elsewhere. Two straights are 84.39 m.
    parent["running_line"]=4*L+tau*(R+.3)
    parent["lanes"]=9
    parent["turf"]=[105,68]
    # The two bends have different tangent directions on the ground.
    def bend(sign,a,r,h):return v(sign*r*cos(a),sign*(L+r*sin(a)),h)
    def line(s,sign,key,a,b,r,w,h,n=144):
        for j in range(n):
            t=lerp(a,b,j/n)
            u=lerp(a,b,(j+1)/n)
            p,q=bend(sign,t,r,h),bend(sign,u,r,h)
            c,d=bend(sign,t,r+w,h),bend(sign,u,r+w,h)
            checker(s,key,[p,c,d,q])
    numbers=["abcdef","bc","abged","abgcd","fgbc","afgcd","afgecd","abc","abcdefg","abcdfg"]
    def digit(n,p,a,r):
        dx,dy=ray(a)*r,left(ray(a))*r
        for m,d in enumerate([(-1,1,1,1),(1,1,1,0),(1,0,1,-1),(-1,-1,1,-1),
                              (-1,-1,-1,0),(-1,0,-1,1),(-1,0,1,0)]):
            if "abcdefg"[m] not in numbers[n]:continue
            x,y,i,j=d
            beam(marks,"line",p+dx*x+dy*y*1.885,p+dx*i+dy*j*1.885,.092,.015)
    for sign in (-1,1):
        # Physical upstand to the track, scuppers and inspection joints.
        for j in range(156):
            p,q=bend(sign,j*pi/156,R-.033,.152),bend(sign,(j+1)*pi/156,R-.033,.152)
            beam(kerb,"porcelain",p,q,.066,.059)
            if j%3==0:beam(kerb,"rail",p,p+(q-p)*.07,.074,.069)
        beam(kerb,"porcelain",v(sign*(R-.033),-L,.152),v(sign*(R-.033),L,.152),.066,.059)
        for k in range(10):
            r=R+D*k
            line(lines,sign,"line",0,pi,r-.05,.05,.142,198)
            low=-L if sign>0 else -58.222
            end=L if sign>0 else 68.962
            x=sign*(r-.025)
            beam(lines,"line",v(x,low,.141),v(x,end,.141),.05,.011)
            if k>=9:continue
            line(track,sign,"track" if k%2 else "border",0,pi,r,D,.127)
            x=sign*(r+D/2)
            beam(track,"track" if k%2 else "border",v(x,-L,.11),v(x,L,.11),D,.034)
            delta=pi*(D*k-.1) if k else 0
            start=delta/(r+.2)
            # Stagger the 200 m starts on the reverse bend, the full lap
            # starts on the home bend. Show the changeover ticks in blue.
            if sign==-1:start*=2
            a,b=bend(sign,start,r+.015,.154),bend(sign,start,r+D-.018,.154)
            beam(lines,"line",a,b,.056,.014)
            if k:
                th=start-1.32/(r+.57)
                digit(k+1,bend(sign,th,r+D*.5,.153),pi/2-th+(.0 if sign==1 else pi),.209)
            for dt in (.182,.287):
                phi=start+dt
                a=bend(sign,phi,r,.153)
                b=bend(sign,phi,r+.271,.153)
                c=bend(sign,phi+.011,r,.153)
                solid(marks,"blue" if dt<.2 else "mark",[a,b,c])
        for x in (R+11.482,R+11.917):
            a=v(sign*x,-L,.138)
            b=v(sign*x,L,.138)
            if sign>0:beam(kerb,"mark",a,b,.044,.014)
    # Finish, sprint starts, hurdle position markings and lane numbers.
    for y in (-L,-L+100,-L+110):
        beam(lines,"line",v(-R,y,.156),v(-R-D*9,y,.156),.056,.019)
    for k in range(9):
        x=-R-D*(k+.5)
        digit(k+1,v(x,-L+1.389,.156),-pi/2,.238)
        for y in range(10):
            a=v(x-D*.451,-L+13.72+9.14*y,.155)
            beam(marks,"blue",a,a+v(.207,0),.042,.014)
    # Turf stripes are cut around a 105 x 68 m football footprint.
    # Athletics configuration leaves the playing surface unmarked.
    for j in range(20):
        yy=-52.5+5.25*j
        rect(grass,"field" if j%2 else "mow",-34,yy,.091,34,yy+5.25,.156)
    for side in (-1,1):
        x=side*35.085
        box(grass,"runner",(x,0,.124),(2.166,85.26,.055))
        for j in range(46):
            y=-51.79+j*2.303
            p=v(34.342*side,y,.161)
            box(field,"rubber",p,(.396,.361,.056),bevel=.024)
            turn(field,"border",[(.146,.027),(.117,.177),(.079,.314),(.04,.48),(.03,.481)],9,p)
            turn(field,"line",[(.119,.176),(.086,.288)],9,p)
        # Long jump and triple jump runways and takeoff boards.
        x=side*52.193
        for d in (-.61,.61):
            beam(marks,"line",v(x+d,-39.17,.157),v(x+d,39.17,.157),.05,.013)
        for a in (-1,1):
            y=43.834*a
            box(field,"line",(x,y,.117),(3.154,9.661,.087))
            box(field,"sand",(x,y,.156),(2.999,9.48,.053))
            for j in range(33):
                beam(field,"limestone",v(x-1.489,y+(j-16)*.274,.181),v(x+1.489,y+(j-16)*.274,.181),.024,.026)
            for z in (1.5,11,13):
                box(marks,"line",(x,(39-z)*a,.16),(1.22,.2,.023))
                box(marks,"rubber",(x,(39-z+.147)*a,.159),(1.22,.092,.026))
        # Landing mats at the ends of the field, upright standards and
        # levelling plates. Two throwing rings share the red apron.
        y=side*61.837
        for j in range(5):
            box(field,"blue",(1.6*(j-2),y,.494),(1.578,4.427,.72),bevel=.116)
        box(field,"navy",(0,y,.919),(8,4.49,.197),bevel=.09)
        for j in (-1,1):
            p=v(j*2.104,y-side*2.71,.124)
            box(field,"iron",p,(.875,1.049,.146),bevel=.042)
            rod(field,"porcelain",p,p+UP*2.913,.046,12)
            rod(field,"signal",p+UP*1.054,p+UP*1.491,.056,9)
            q=v(j*17.853,y-side*3.438,.129)
            drum(field,"steps",1.097,0,.014,56,q)
            ring(field,"white",1.067,.021,.028,64,7,q)
            for m in (-1,1):
                pt=q+v(sin(m*.304),-side*cos(m*.304))*1.101
                beam(marks,"line",pt,pt+v(sin(m*.304),-side*cos(m*.304))*3.678,.048,.014)
        rod(field,"mark",v(-2.193,y-side*2.71,2.057),v(2.193,y-side*2.71,2.057),.034,10)
    for k in range(15):
        if k==3:continue
        for i in range(3):
            a=k+i/3
            b=k+(i+1)/3
            p,q=walk(0,a,-1.029,.102),walk(0,b,-1.029,.102)
            beam(boundary,"shutter",p+UP*.366,q+UP*.366,.212,.848)
            beam(boundary,"maroon",p+UP*.749,q+UP*.749,.289,.169)
            for h in (.934,1.252):
                rod(rails,"rail",p+UP*h,q+UP*h,.036,7)
            for h in (0,.5):
                c=lerp(p,q,h)
                rod(rails,"bar",c,c+UP*1.261,.041,7)
    sections(parent,"pitch-edge-rails",rails)
    sections(parent,"lower-bowl-barrier",boundary)
    for s,key in [(grass,"striped-turf"),(track,"nine-lane-track"),(kerb,"track-kerb"),
                  (lines,"staggered-lines"),(marks,"sprint-grid"),(field,"field-events")]:
        finish(s,key,parent)

# Assembly: podium
def podium(root):
    colours()
    parent=node("plinth-cut-at-roof-projection",root)
    plinth,apron,paving,drains,doors,security,wall,vents=[skin() for j in range(8)]
    # The section is cut back to the overhead roof projection so the
    # footprint does not include an arbitrary piece of the Olympic Park.
    zero=v(0,0)
    def perimeter(u,h,move=0):
        return v((AX+move)*sin(u),(AY+move)*cos(u),h)
    def surf(u,d,h):
        p=perimeter(u,h,-.548)
        a=walk(0,u*30/pi,22,h)
        return lerp(a,p,d)
    for i in range(120):
        a,b=pi*i/240,pi*(i+1)/240
        p=surf(a,0,GROUND)
        q=surf(b,0,GROUND)
        # Do not run the upper plaza level across the competition field.
        c,d=level(p,.093),level(q,.093)
        solid(apron,"asphalt",[level(zero,.093),d,c])
        solid(plinth,"shutter",[zero,perimeter(a,0,-2.178),perimeter(b,0,-2.178)])
        checker(plinth,"body",[c,d,q,p])
        for j in range(18):
            start,end=j/18,(j+1)/18
            x1,x2=surf(a,start,GROUND),surf(b,start,GROUND)
            y1,y2=surf(a,end,GROUND),surf(b,end,GROUND)
            checker(paving,["street","street","terrace","street","street"][(3*i+j)%5],[x1,x2,y2,y1])
            if j>8:
                beam(drains,"shutter" if j==14 else "joint",x1,x2,.087 if j==14 else .034,.022)
                beam(drains,"joint",x1,y1,.037,.018)
        z=GROUND
        profile=[(-2.178,0),(-2.178,.459),(-1.412,.727),(-1.412,4.781),
                 (-.361,5.193),(-.361,5.491),(0,5.592),(0,z),(-.548,z)]
        finish_keys=["shutter","bridge","steps","ash","bridge","stairs","cream","stairs"]
        for j,((r1,z1),(r2,z2)) in enumerate(zip(profile,profile[1:])):
            x,y=perimeter(a,z1,r1),perimeter(b,z1,r1)
            u,w=perimeter(a,z2,r2),perimeter(b,z2,r2)
            checker(plinth,finish_keys[j],[x,u,w,y])
        p,q=perimeter(a,.751,-1.414),perimeter(b,.751,-1.414)
        beam(drains,"ash",p,level(p,4.783),.045,.057)
        if 4<=i%20<14:
            p=perimeter(a,.893,-1.283)
            q=perimeter(b,.893,-1.283)
            beam(wall,"iron",p+UP*1.948,q+UP*1.948,.232,3.733)
            for n in range(12):
                u=UP*(.13+n*.282)
                beam(vents,"shutter",p+u,q+u,.326,.141)
        if 15<=i%20<=18:
            p=perimeter(a,.571,-1.371)
            q=perimeter(b,.571,-1.371)
            for n in range(3):
                r,s=lerp(p,q,n/3),lerp(p,q,(n+1)/3)
                beam(doors,"glass",r+UP*1.959,s+UP*1.959,.389,3.874)
                beam(doors,"iron",r,r+UP*3.932,.418,.162)
            beam(doors,"back",p+UP*3.131,q+UP*3.131,.46,.121)
        for h in (.11,.445,.792,1.157):
            a1,a2=perimeter(a,z+h,-.381),perimeter(b,z+h,-.381)
            rod(security,"rail",a1,a2,.032 if h<1 else .045,7)
        for w in (a,(a+b)*.5):
            at=perimeter(w,z,-.381)
            rod(security,"bar",at,at+UP*1.148,.044,7)
            drum(security,"seal",.142,0,.058,9,at)
    for s,key in [(plinth,"exposed-plinth"),(paving,"upper-plaza"),
                  (apron,"apron-surfacing"),(drains,"plaza-joint-grid"),
                  (doors,"plinth-glazing"),(wall,"recessed-service-ports"),
                  (vents,"service-louvres"),(security,"balustrade-stanchions")]:
        sections(parent,key,s)
