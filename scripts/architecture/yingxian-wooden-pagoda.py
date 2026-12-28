"""Pagoda of Fogong Temple, south front. Dimensions in metres.

The zero plane and pinnacle follow the April 2011 survey. A common
regular octagon is used to transfer averaged side lengths to post axes.
The neighbouring sides share the same post at an arris. Each eave has
its own rolled profile rather than a uniform scaling of one level.
"""

from math import tan

finishes.update({
    "red-ochre":("984b39",.02,.72), "verm":("823f30",.03,.67),
    "brick":("924535",.01,.83), "cinnabar":("ad503b",.01,.79),
    "pale":("ae7156",.03,.72), "crimson":("984e40",.03,.62),
    "soot":("271c17",.01,.86), "oak0":("734633",.03,.71),
    "oak1":("905a41",.03,.66), "oak2":("7a4935",.02,.68),
    "oak3":("634333",.02,.7), "oak4":("ab7657",.03,.67),
    "oak5":("82543e",.02,.72), "teak":("61402e",.03,.57),
    "cypress":("8b644a",.01,.61), "cut":("986c49",.02,.72),
    "exposed":("bb8865",.03,.76), "khaki":("c2a879",.03,.73),
    "ash":("a59a89",.03,.79), "mort":("887662",.02,.81),
    "lime0":("baa48d",.03,.73), "lime1":("b49b82",.03,.74),
    "lime2":("ae967c",.03,.7), "lime3":("99866e",.03,.71),
    "lime4":("bead92",.01,.75), "lime5":("d9c6ab",.03,.71),
    "flag0":("9d896e",.03,.69), "flag1":("b3997b",.03,.68),
    "flag2":("bca386",.03,.67), "flag3":("c7b194",.03,.7),
    "grey-rock":("8a7870",.03,.73), "dark-rock":("6e6459",.02,.65),
    "tile0":("706960",.09,.57), "tile1":("6f6962",.08,.55),
    "tile2":("857b70",.08,.54), "tile3":("605d56",.05,.59),
    "tile4":("948878",.08,.55), "tile5":("5d584e",.06,.58),
    "pan":("565049",.02,.67), "rake":("bda786",.08,.58),
    "head":("c0b39c",.08,.56), "crack":("503929",.01,.9),
    "stain":("493329",.09,.66), "shutter":("60392a",.05,.58),
    "lattice":("995642",.03,.68), "veil":("302623",.08,.51),
    "indigo":("30425e",.09,.6), "dust":("cabab0",.08,.72),
    "ink":("332521",.01,.69), "gold":("bd9052",.34,.43),
    "lichen":("7e7752",.04,.84), "hemp":("bea474",.02,.8),
    "iron":("3c3530",.54,.42), "patina":("686956",.33,.58),
    "crown":("635341",.48,.47), "gilt":("ba924f",.43,.36)
})

DIAG=tan(pi/8)
SECTORS=[j*pi/4 for j in range(8)]
BASE=4.10
EDGE=15.135
FLOOR=[BASE,19.702,28.622,37.072,44.702]
# One octagon side, clear central structural bay, inner ring side,
# post height from the published means. Converted from mm.
SPAN=[9.441,9.264,8.914,8.509,8.071]
CENTRE=[4.312,4.232,3.855,3.781,3.697]
INNER=[5.278,5.231,5.074,5.044,4.798]
HEIGHT=[8.812,2.843,2.798,2.802,2.69]
PLATFORM=[13.123,12.679,12.096,11.629]
# eave z, apothem, corner lift, upper apothem and elevation, cap rows
TILES=[
    (10.195,18.28,.712,11.451,12.213,49),
    (14.892,15.918,.608,11.307,16.808,43),
    (23.772,15.251,.687,10.911,25.606,42),
    (32.647,14.212,.639,10.328,34.498,40),
    (41.073,13.425,.581,9.875,42.832,38),
    (48.778,12.656,.615,1.097,55.28,36)
]

def pt(x,y,z=0):return Vector((x,y,z))
def mix(p,q,t):return p+(q-p)*t
def world(x,d,z,a):return pt(x*cos(a)+d*sin(a),x*sin(a)-d*cos(a),z)
def octagon(r,a=0):
    return [tuple(world(-r*DIAG,r,0,b+a))[:2] for b in SECTORS]

def centre(z):
    # Deliberately small offset, increasing through the second storey.
    # A large local displacement is modelled on its own, not extrapolated
    # to the whole body. This is not a point cloud of current deformation.
    t=min(1,max(0,(z-FLOOR[1])/HEIGHT[1]))
    u=min(1,max(0,(z-FLOOR[2])/23))
    return pt(.028+.217*t+.065*u if z>15 else 0,.221*t+.123*u)

def fixed(p):return p+centre(p.z)
def distance(i):return SPAN[i]/(2*DIAG)
def azimuth(q):return atan2(q.y,q.x)
def shade(prefix,i):return prefix+str(int(i)%6)

def unit(store,g,label,s,loc=origin,az=0,scale=1,part=None):
    if label in store:return repeat(store[label],g,loc,az,scale)
    o=finish(s,part or label,g,loc,az)
    o.scale=(scale,)*3 if isinstance(scale,(float,int)) else scale
    store[label]=o
    return o

def sectors(s,g,label,z=0,off=origin,layer=None):
    # One full bay, eight linked directions. A removable southern
    # sector allows inspection of the laced timber mezzanines.
    store={}
    for j,a in enumerate(SECTORS):
        o=unit(store,g,label,s,Vector(off)+pt(0,0,z),a)
        if layer and j in (0,1,7):
            o["display_layer"]=layer

def section_post(s,colour,p,q,r,n=24):
    # Slight entasis, square-to-round termination and a checked end.
    pts=[mix(p,q,t) for t in (0,.012,.166,.684,.963,1)]
    tube(s,colour,pts,[r*f for f in (.973,1.,1.018,.99,.935,.84)],n)
    for j in range(4):
        a=j*1.566+.39
        u=pt(cos(a),sin(a))
        pts=[mix(p,q,t)+u*r*(1.006-.046*t) for t in circle(.03+j*.085,.302+j*.113,4)]
        taper(s,"crack",pts,.009,.002,5)

def post_plan(i):
    r=distance(i)
    e=SPAN[i]/2
    c=CENTRE[i]/2
    return r,e,c

def arc_stone(s,p,a,r):
    x,y,z=p
    box(s,"grey-rock",p,(2.396*r,2.396*r,.142),a,.029)
    drum(s,"ash",r*1.17,.062,.145,18,p,.018)
    ring(s,"dark-rock",r*.999,.158,.015,22,5,p)

def rosette(s,x,d,z,r):
    for j in range(6):
        t=j*pi/3
        oval(s,"hemp",(x+r*.634*cos(t),-d,z+r*.634*sin(t)),(.31*r,.018,.31*r),7,4)
    rod(s,"gold",(x,-d,z),(x,-d-.041,z),.36*r,12)

def tile_at(i,t,v):
    # A cylindrical roll between two hips. Corners turn up only over
    # the last few tile widths, far less than in later timber towers.
    z,r,l,d,h,n=TILES[i]
    u=mix(r,d,v)
    lift=l*abs(t)**5.1*(1-v)**1.699
    return pt(t*DIAG*u,-u,z+lift+(h-z)*(.665*v+.335*v**2.44))

def tiles(g,i):
    s=skin()
    z,r,l,d,h,n=TILES[i]
    Z=pt(0,0,1)
    steps=42 if i==5 else 22 if i==0 else 18
    across=circle(-1,1,n)
    runs=circle(0,1,steps)
    for dz,key,sign in [(-.042,"pan",1),(-.284,"oak0",-1)]:
        loft(s,key,[[tile_at(i,t,v)+Z*dz for t in across[::sign]] for v in runs],False)
    for t in (0,1):
        path=[tile_at(i,u,t) for u in across]
        loft(s,"oak1",[[p+Z*b for p in path] for b in [-.291,-.041][::(1-2*t)]],False)
    for j in range(n):
        x=2*(j+.5)/n-1
        # Halve the number of rolls twice as the top roof narrows.
        until=1.
        if i==5:
            if j%2:until=.548
            elif j%4:until=.793
            elif j%8:until=.922
        run=circle(0,until,max(5,round(steps*until)))
        ps=[tile_at(i,x,v) for v in run]
        key=shade("tile",j*13+i*3)
        tube(s,key,ps,[.078*(1-(.46 if i==5 else .166)*v) for v in run],9)
        for k in range(1,len(ps)-1,2):
            rr=.089*(1-(.46 if i==5 else .166)*run[k])
            rod(s,shade("tile",j+i),ps[k],mix(ps[k],ps[k+1],.112),rr,8)
        start=ps[0]
        normal=(ps[0]-ps[1]).normalized()
        for a,b,rr,tone in [(-.024,.048,.097,"rake"),(.048,.072,.091,"head"),
                            (.072,.082,.07,"tile1"),(.082,.091,.04,"head")]:
            rod(s,tone,start+a*normal,start+b*normal,rr,14)
        for a in SECTORS[::2]:
            p=start+normal*.093+world(.047*cos(a),0,.047*sin(a),0)
            oval(s,"rake",p,(.015,.011,.017),7,4)
        # Tilt the pans up slightly against the edge of the next roll.
        if j:
            pieces=[]
            for v in runs:
                centreline=tile_at(i,x-1/n,v)
                pieces.append([tile_at(i,x-2/n,v)-Z*.016,centreline-Z*.038,
                               tile_at(i,x,v)-Z*.016])
            loft(s,shade("tile",j+3),pieces,False)
            a,p,b=pieces[0]
            loft(s,"rake",[[a-Z*.024,p-Z*.083,b-Z*.024],pieces[0]],False)
        # Two ranks of exposed rafters, a square tail over a round one.
        ps=[tile_at(i,x,v) for v in runs[::3]]
        if steps%3:ps.append(tile_at(i,x,1))
        tube(s,"oak2",[p-Z*.316 for p in ps],.097,8)
        rod(s,"cut",start-Z*.316-normal*.067,start-Z*.316+normal*.053,.1,10)
        beam(s,shade("oak",j),start-Z*.153,ps[1]-Z*.149,.157,.162)
        rod(s,"khaki",start-Z*.159,start-Z*.159+normal*.028,.027,8)
    # Only the left hip is added to each wedge to avoid a double ridge.
    hip=[tile_at(i,-1,t) for t in circle(0,1,35)]
    for v,key,w in [(-.463,"teak",.19),(-.052,"tile1",.195),(.064,"rake",.144),(.167,"head",.081)]:
        tube(s,key,[p+v*Z for p in hip],w,10)
    for j in range(0,34,2):
        rod(s,"tile2",hip[j]+Z*.129,mix(hip[j],hip[j+1],.118)+Z*.129,.135,10)
    # Capped tip, upstanding tail and hanging bell.
    p=hip[0]
    turn(s,"tile1",[(.144,.08),(.162,.171),(.11,.31),(.094,.445),(.123,.48),(.077,.531),(0,.559)],18,p)
    oval(s,"head",p+pt(0,0,.576),(.056,.052,.076),14,8)
    rod(s,"iron",p-Z*.514,p-Z*.791,.014,9)
    turn(s,"patina",[(.115,-1.021),(.113,-.986),(.074,-.923),(.066,-.826),(.024,-.798),(0,-.77)],26,p)
    ring(s,"crown",.116,-1.013,.011,26,6,p)
    rod(s,"iron",p-Z*.914,p-Z*1.23,.013,8)
    oval(s,"iron",p-Z*1.118,(.036,.039,.05),10,7)
    loft(s,"patina",[[p+pt(x*w,y*.008,q) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                     for q,w in [(-1.384,.006),(-1.281,.067),(-1.193,.008)]],caps=True)
    for d0,h0,w0,key in [(.133,-.322,.076,"oak5"),(.379,-.461,.097,"cypress"),
                          (.68,-.488,.164,"oak2"),(1.306,-.479,.113,"oak3")]:
        u=d0/(r-d)
        path=[tile_at(i,x,u)+Z*h0 for x in across]
        tube(s,key,path,w0,9)
    sectors(s,g,"grey-tile-sector",off=centre(z),layer="south" if i<5 else None)

def bearing(s,x,y,z,w):
    # One flared bearing block with a squared seat.
    h=w*.618
    loft(s,"oak1",[[pt(x+u*b,y+v*b,z+h*t) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                   for b,t in [(w*.322,0),(w*.344,.227),(w*.5,.615),(w*.5,1)]],
                   caps=True,smooth=False)
    box(s,"cut",(x,y,z+h*.277),(.716*w,.715*w,h*.062))

def arm(s,x,y,z,span,w,h,a,k):
    # A stepped gong arm with a rolled lower edge like the measured sections.
    path=[(-1,.807),(-.951,.478),(-.88,.328),(-.717,.211),
          (-.676,.076),(-.6,0),(.6,0),(.676,.076),(.717,.211),
          (.88,.328),(.951,.478),(1,.807)]
    def q(u,t,b):
        return pt(x+u*span*.5*cos(a)-t*w*sin(a),y+u*span*.5*sin(a)+t*w*cos(a),z+b*h)
    loft(s,k,[[q(u,-.5,b),q(u,.5,b),q(u,.5,1),q(u,-.5,1)] for u,b in path],
         caps=True,smooth=False)

def ang(s,y,z,span,d,a=0):
    # Raking lever with a slanted cut. Its square butt stops short of the
    # ridge end. The warmer end grain is visible from below.
    rows=[]
    for t in (0,1):
        rows.append([world(x,y+(span+lip)*t,z+.212-.414*t+v,a)
                   for x,lip,v in [(-d/2,.227,-.1),(-d/2,0,.103),(d/2,0,.103),(d/2,.227,-.1)]])
    rows=[row[::-1] for row in rows]
    loft(s,"oak4",rows,smooth=False)
    solid(s,"cut",rows[1])
    solid(s,"oak0",rows[0][::-1])

def set_gong(kind,steps):
    # The smaller intercolumn set uses fewer transverse arms. The corner
    # carries two adjacent sets at 22.5 degrees plus the diagonal one.
    s=skin()
    regular=kind in ("post","corner")
    bearing(s,0,0,0,.454 if regular else .389)
    for j in range(steps):
        z=.209+.253*j
        d=.373*j
        y=-d
        if regular or j%2==0:
            length=(1.077+.244*j) if regular else .791
            arm(s,0,y,z,length,.211,.198,0,shade("oak",3*j+1))
            for b in [-1,1]:
                bearing(s,b*length*.391,y,z+.178,.193)
        if j<steps-1:
            if j>=steps-2 and regular:
                ang(s,d-.216,z,.548,.201)
            else:
                arm(s,0,y-.121,z,1.157,.197,.186,pi/2,shade("oak",j+2))
            bearing(s,0,y-.402,z+.139,.224)
        else:
            box(s,"cypress",(0,y,z+.292),(1.733 if regular else .919,.199,.156),bevel=.014)
        if kind=="corner" and j<steps-1:
            for sign in (-1,1):
                a=sign*pi/8
                m=world(0,d+.193,z,a)
                arm(s,m.x,m.y,z,.966,.164,.18,a+pi/2,"oak1")
                if j>0:
                    m=world(0,d+.579,z+.174,a)
                    bearing(s,m.x,m.y,m.z,.212)
    if kind=="corner":
        ang(s,0,.55,(steps-1)*.373-.056,.301)
    return s

def brackets(g,i,platform,st):
    if platform:
        level=i-1
        d=distance(i)-.075
        mid=CENTRE[i]/2
        z=FLOOR[i]-1.886
        over=PLATFORM[level]-d
        end=FLOOR[i]-.277
    else:
        d=EDGE if i<0 else distance(i)-.051
        mid=2.241 if i<0 else CENTRE[i]/2
        z=BASE+.135+4.193 if i<0 else FLOOR[i]+HEIGHT[i]+.035
        eave,r=TILES[i+1][:2]
        over=r-d-1.23
        end=eave-.259
    e=d*DIAG
    for j,a in enumerate(SECTORS):
        # One set on each of three post axes, smaller intermediate
        # bearings on the long bays. Share a single fan on the arris.
        for k,x in enumerate((-e,-(e+mid)/2,-mid,-mid/3,mid/3,mid,(e+mid)/2)):
            kind="corner" if not k else "post" if k in (2,5) else "inter"
            steps=(5 if i in (0,2,4) else 4) if not platform else 4
            steps-=int(kind=="inter")
            label=(kind,steps)
            assembly=None if label in st else set_gong(kind,steps)
            swing=(a-pi/8 if not k else a)
            loc=fixed(world(x,d,z,a))
            # Leave the noses just under the eave purlin or platform.
            clearance=(.326 if kind=="corner" else .201) if platform else .144
            yy=over/(.373*(steps-1)+clearance)
            if kind=="corner":yy/=cos(pi/8)
            if kind=="inter":yy*=.786
            zz=(end-z)/(.574+(steps-1)*.253)
            ob=unit(st,g,label,assembly,loc,swing,(.893,yy,zz),"bracket-"+kind)
            if j in (0,1,7):ob["display_layer"]="south"
    s=skin()
    for t,h,w in [(0,.03,.294),(.47,.505,.154),(.78,.812,.171),(1,.946,.254)]:
        u=d+over*t
        box(s,"oak3" if not h else "oak1",(0,-u,mix(z,end,h)),(u*2*DIAG,.292,w),bevel=.013)
    for x in [-e,-mid,mid]:
        beam(s,"oak2",(x,-d,z+.238),(x*(d+over)/d,-d-over,end-.152),.212,.21)
    if not platform:
        # Opaque back of each bracket bay. The painted frieze and
        # floriated capitals sit behind, never in front of, the arms.
        radius,inner=TILES[i+1][1],TILES[i+1][3]
        upper=tile_at(i+1,0,min(1,(radius-d+.225)/(radius-inner))).z
        top=min(upper-.112,end+1.175)
        foot=z-.248
        box(s,"oak2",(0,-d+.391,(top+foot)*.5),(2*(d-.384)*DIAG,.137,top-foot))
        for u in range(12):
            x=d*DIAG*2*((u+.5)/12-.5)
            box(s,"khaki",(x,-d+.301,z+.328),(d*DIAG/6-.038,.061,.546),bevel=.016)
            rosette(s,x,d-.249,z+.332,.158)
        for b in (-.029,.661):
            box(s,"lichen",(0,-d+.247,z+b),(2*e-.148,.097,.119),bevel=.011)
    else:
        box(s,"oak0",(0,-d+.289,z+.777),(2*(d-.293)*DIAG,.138,1.691))
        for k in range(11):
            x=(k-5)*e/5.5
            box(s,"oak1",(x,-d+.194,z+.753),(.069,.088,1.484))
    sectors(s,g,"projecting-purlins",off=centre(z),layer="south")


# Assembly: lower_roofs
def lower_roofs(root):
    g=node("double-eaves",root)
    tiles(g,0)
    tiles(g,1)

# Assembly: upper_roofs
def upper_roofs(root):
    for i in range(2,6):
        g=node("hip-roof-"+str(i),root)
        tiles(g,i)

# Assembly: platforms
def platforms(root):
    g=node("platform-brackets",root)
    st={}
    for i in range(1,5):brackets(g,i,True,st)

# Assembly: roof_sets
def roof_sets(root):
    g=node("roof-brackets",root)
    st={}
    for i in range(-1,5):brackets(g,i,False,st)

# Assembly: ashlar
def ashlar(root):
    g=node("two-stone-plinths",root)
    # Upper terrace has a projection on three sides. Lower terrace
    # has four. Offset the vertical joints of successive stone courses.
    base=[]
    upper=[]
    seed=[4591]
    s=skin()
    for j,a in enumerate(SECTORS[::2]):
        for x,d in [(-20.13,20.13),(-6.719,20.13),(-6.719,24.718),
                    (6.719,24.718),(6.719,20.13)]:
            base.append(world(x,d,0,a))
        t=17.735
        w=t*DIAG
        for x,d in [(-w,t)]+([] if j==2 else [(-5.51,t),(-5.51,21.355),
                                  (5.51,21.355),(5.51,t)])+[(w,t)]:
            upper.append(world(x,d,0,a))
    # Continuous inner core, with lower landing and a cap under the posts.
    for i,(chain,z0,z1,rows) in enumerate([(base,0,2.012,7),(upper,2.012,BASE,7)]):
        prism(s,"mort",[(p.x,p.y) for p in chain],z0,z1-.109)
        prism(s,"lime1",[(p.x*1.001,p.y*1.001) for p in chain],z1-.114,z1)
        for p,q in zip(chain,chain[1:]+chain[:1]):
            w=(q-p).length
            v=(q-p).normalized()
            normal=pt(v.y,-v.x)
            for j in range(rows):
                h=(z1-z0-.108)/rows
                cursor=0
                while cursor<w-.031:
                    span=sample(seed,.65,1.357)
                    if not cursor and j%2:span*=.52
                    b=cursor+span
                    if b>w-.363:b=w
                    m=p+v*((cursor+b)/2)+normal*.026+pt(0,0,z0+(j+.5)*h)
                    box(s,shade("lime",sample(seed,0,6)),m,(b-cursor-.01,sample(seed,.103,.156),h-.009),
                        azimuth(v),sample(seed,.008,.02))
                    cursor=b
            n=round(w/1.28)
            for k in range(n):
                box(s,shade("lime",k+i),mix(p,q,(k+.5)/n)-normal*.141+pt(0,0,z1-.057),
                    (w/n-.008,.543,.121),azimuth(v),.008)
    for j in range(-24,25):
        x=j*.79
        for k in range(-24,25):
            y=k*.79
            if abs(x)+abs(y)<26.11 or max(abs(x),abs(y))<17.981:continue
            box(s,"flag"+str(int(sample(seed,0,4))),(x,y,2.011),(.784,.781,.031),bevel=.006)
    t=skin()
    prism(t,"lime1",octagon(17.735),BASE-.155,BASE+.006)
    finish(t,"octagonal-cap",g)
    # Drill lines between the individual pavers, confined to the upper apron.
    for a in SECTORS:
        for y in [15.35,15.91,16.47,17.03,17.502]:
            beam(s,"ash",world(-y*DIAG,y,BASE+.006,a),world(y*DIAG,y,BASE+.006,a),.011,.005)
        for t in circle(-1,1,15)[:-1]:
            beam(s,"ash",world(14.92*DIAG*t,14.92,BASE+.006,a),world(17.59*DIAG*t,17.59,BASE+.006,a),.009,.005)
    finish(s,"dressed-masonry",g)

# Assembly: approaches
def approaches(root):
    g=node("return-staircases",root)
    def flight(p,q,width,count):
        d=q-p
        v=pt(d.x,d.y)
        run=v.length
        v.normalize()
        tangent=pt(v.y,-v.x)
        az=azimuth(tangent)
        s=skin()
        for j in range(count):
            a=j/count
            b=(j+1)/count
            m=p+v*((a+b)*run/2)+pt(0,0,b*d.z/2)
            box(s,shade("lime",3*j+j//3),m,(width,run/count+.002,b*d.z),az,.006)
            c=p+v*(a*run-.013)+pt(0,0,b*d.z-.034)
            box(s,"lime4",c,(width-.092,.064,.068),az,.006)
            for x in (-.287,.202):
                beam(s,"ash",c+width*x*tangent+pt(0,0,.033),
                     c+width*x*tangent+v*(run/count)+pt(0,0,.033),.009,.005)
        for sign in (-1,1):
            shift=sign*tangent*(width*.5+.097)
            loft(s,"lime2",[[p+v*a+tangent*b+pt(0,0,h)+shift for b,h in
                  [(-.108,0),(-.108,r),(.108,r),(.108,0)]]
                  for a,r in [(0,.235),(run,d.z+.137)]],smooth=False,caps=True)
            beam(s,"lime4",p+shift+pt(0,0,.223),q+shift+pt(0,0,.13),.257,.065)
        finish(s,"stone-risers",g)
    for a in [0,pi/2,3*pi/2]:
        for sign in [-1,1]:
            flight(world(10.397*sign,23.836,0,a),world(10.397*sign,20.067,2.012,a),2.675,12)
            flight(world(8.89*sign,19.008,2.012,a),world(5.473*sign,19.008,BASE,a),2.131,12)
    # Short northern stair from the temple side.
    flight(pt(0,28.472,0),pt(0,24.686,2.012),2.794,12)
    flight(pt(0,21.288,2.012),pt(0,17.69,BASE),2.794,12)

# Assembly: guardians
def guardians(root):
    # Separate paws, curled tail, mane locks and a creased muzzle.
    g=node("corner-guardians",root)
    st={}
    sites=[]
    for a in SECTORS:sites.append((world(-7.131,17.41,BASE,a),a-pi/8))
    for a in [0,pi/2,3*pi/2]:
        for k in (-1,1):sites.append((world(5.217*k,21.081,BASE,a),a+k*.148))
        sites.append((world(-6.224,24.389,2.012,a),a-pi/6))
    for j,(p,a) in enumerate(sites):
        s=skin()
        if j%3 not in st:
            key=shade("lime",2*j+2)
            box(s,"lime2",(0,0,.066),(.534,.702,.132),bevel=.038)
            oval(s,key,(0,.087,.224),(.184,.262,.147),20,10,.038)
            for k in (-1,1):
                oval(s,key,(k*.121,-.166,.181),(.067,.168,.064),12,8)
                oval(s,key,(k*.089,-.151,.365),(.088,.076,.083),12,8)
                oval(s,"mort",(k*.069,-.272,.372),(.023,.016,.015),9,5)
            oval(s,key,(0,-.154,.363),(.151,.138,.146),22,11,.022)
            oval(s,key,(0,-.268,.317),(.096,.062,.046),14,8)
            for t in circle(-2.033,2.033,11):
                oval(s,key,(.158*sin(t),-.139,.308+.157*cos(t)),(.042,.074,.064),10,5,.048)
            taper(s,key,curve([(-.126,.184,.164),(-.126,.321,.242),
                     (.097,.258,.313),(.08,.142,.368),(-.046,.168,.369)],6),.043,.021)
        unit(st,g,j%3,s,p,a,.916+.036*(j%5),"corner-lion")

# Assembly: posts
def posts(root):
    # 24 peristyle posts. 24 outer and 8 inner each for the five
    # open storeys and four braced intermediate storeys. No duplication
    # of corner columns on the adjoining sides.
    g=node("column-rings",root)
    stone=skin()
    for j,a in enumerate(SECTORS):
        for k,x in enumerate((-EDGE*DIAG,-2.241,2.241)):
            p=world(x,EDGE,BASE+.135,a)
            q=world(.997*x,EDGE-.047,BASE+.135+4.193,a)
            s=skin()
            section_post(s,shade("oak",j+k),p,q,.263)
            finish(s,"veranda-post",g)
            arc_stone(stone,p-pt(0,0,.131),a,.255)
    finish(stone,"peristyle-footings",g)
    # 2020 documentation records marked local lean on the southwest.
    # Its northern intermediate post is modelled separately. The lean in
    # neighbouring posts falls away rapidly towards the opposite side.
    for i,z in enumerate(FLOOR):
        r,e,c=post_plan(i)
        for a in SECTORS:
            for j,x in enumerate((-e,-c,c,0)):
                y=r if j<3 else INNER[i]/(2*DIAG)
                t=x if j<3 else -INNER[i]/2
                p=fixed(world(t,y,z,a))
                h=HEIGHT[i]
                q=fixed(world(t*.996,y-.047,z+h,a))
                if i==1 and j<3:
                    bias=(1+cos(a+pi/4))**3/8
                    lean=.057+.342*bias+.095*(j==1)*bias
                    q=p+pt(lean/sqrt(2),lean/sqrt(2),h)+world(-x*.006,-.036,0,a)
                    if j==1 and abs(a-7*pi/4)<.01:
                        q=p+pt(.576/sqrt(2),.576/sqrt(2),2.805)
                s=skin()
                radius=[.314,.314,.306,.286,.272][i]-(.019 if j in (1,2) else 0)
                section_post(s,"verm" if i==0 else shade("oak",j+2*i),p,q,radius,30)
                if i==0:arc_stone(s,p,a,radius)
                finish(s,"aisle-post" if j==3 else "wall-post",g)
    # Post heads are connected by paired rails and radial ties. Ties stop
    # at the internal octagon so there is a well at the centre of each ring.
    for i,z in enumerate(FLOOR):
        r,e,c=post_plan(i)
        h=z+HEIGHT[i]
        s=skin()
        rr=INNER[i]/(2*DIAG)
        for j,d in enumerate([r,rr]):
            for v,w,key in [(-.236,.254,"oak2"),(.048,.342,"oak1")]:
                box(s,key,(0,-d+.045,h+v),(d*DIAG*2,w,.311),bevel=.014)
        for x in (-e,-c,c):
            beam(s,"oak3",(x,-r,h-.113),(x*rr/r,-rr,h-.113),.298,.314)
        for v in (.19,.282):
            box(s,"crimson",(0,-r,h+v),(e*2,.446,.082),bevel=.013)
        sectors(s,g,"paired-ties",off=centre(h))

# Assembly: braced
def braced(root):
    g=node("braced-interlayers",root)
    for i in range(4):
        z=FLOOR[i+1]
        h=z-3.258
        r,e,c=post_plan(i+1)
        rr=INNER[i+1]/(2*DIAG)
        s=skin()
        for j,a in enumerate(SECTORS):
            for k,x in enumerate((-e,-c,c,-rr*DIAG)):
                d=r+.127 if k<3 else rr
                p=world(x,d,h,0)
                q=world(x,d-.105,z-.213,0)
                u=skin()
                section_post(u,shade("oak",k+2),p,q,.22,18)
                finish(u,"concealed-post",g,centre(h),a)
        for d in [r+.127,rr]:
            for zz in (h+.135,z-.369):
                box(s,"oak3",(0,-d,zz),(2*d*DIAG,.351,.261),bevel=.016)
            for j,(x,y) in enumerate([(-d*DIAG,-c*d/r),(-c*d/r,c*d/r),(c*d/r,d*DIAG)]):
                beam(s,shade("oak",j), (x,-d+.133,h+.196),(y,-d+.133,z-.338),.172,.199)
                beam(s,shade("oak",j+2),(y,-d-.083,h+.196),(x,-d-.083,z-.338),.178,.201)
        for x in [-e,-c,c]:
            for v in [h+.082,z-.297]:
                beam(s,"oak1",(x,-r-.141,v),(x*rr/r,-rr,v),.248,.294)
            beam(s,"oak2",(x,-r,h+.312),(x*rr/r,-rr,z-.47),.222,.196)
            beam(s,"oak0",(x,-r,z-.454),(x*rr/r,-rr,h+.362),.21,.185)
        sectors(s,g,"crossed-struts",off=centre(h))
        s=skin()
        # Weathering boards over the outside edge of each braced cavity.
        for k in range(9):
            w=(r+.326)*DIAG*2/9
            box(s,"khaki",((k-4)*w,-r-.323,h+.608),(w-.007,.112,1.316),bevel=.009)
        sectors(s,g,"mezzanine-cladding",off=centre(h),layer="south")
        s=skin()
        prism(s,"teak",octagon(r+.384),h-.266,h+.021)
        prism(s,"oak3",octagon(PLATFORM[i]),z-.224,z)
        prism(s,"oak4",octagon(PLATFORM[i]+.032),z-.316,z-.217)
        finish(s,"slab-and-platform",g,centre(h))

# Assembly: facade
def facade(root):
    g=node("octagonal-curtain",root)
    # Set the outer walls back behind the first-floor colonnade. A deep
    # doorway to north and south runs through the first ring.
    s=skin()
    for j,a in enumerate(SECTORS):
        r,e,c=post_plan(0)
        spans=[(-e,-1.243),(1.243,e)] if not j%4 else [(-e,e)]
        for x,y in spans:
            for key,z,h,w in [("grey-rock",BASE,.897,.426),("brick",4.997,7.299,.42),
                              ("khaki",12.296,.316,.438),("oak1",12.611,.312,.467)]:
                box(s,key,world((x+y)/2,r-.227,z+h/2,a),(y-x,w,h),a)
            for k in range(1,4):
                box(s,"dark-rock",world((x+y)/2,r-.008,BASE+k*.219,a),(y-x,.018,.016),a)
            for k in range(11):
                t=(k+.369)/11
                box(s,"dark-rock",world(mix(x,y,t),r-.009,BASE+.217*(k%4)+.099,a),
                    (.019,.022,.217),a)
        if not j%4:
            box(s,"brick",world(0,r-.204,10.037,a),(2.495,.419,5.531),a)
            box(s,"soot",world(0,r-3.515,BASE+1.584,a),(2.675,.105,3.24),a)
            for b in [-1,1]:
                box(s,"oak2",world(1.273*b,r-.994,BASE+1.63,a),(.207,2.46,3.26),a,.013)
                box(s,"oak0",world(1.341*b,r+.062,BASE+1.63,a),(.216,.299,3.26),a,.025)
                for k in range(13):
                    box(s,"cut",world(1.131*b,r+.079-k*.165,BASE+1.551,a),(.036,.027,3.066),a)
                box(s,"brick",world(1.59*b,r-1.885,BASE+1.603,a),(.616,3.192,3.206),a)
            box(s,"oak1",world(0,r-.677,BASE+3.196,a),(3.74,2.121,.267),a,.012)
            for v,h in [(r+.242,.172),(r+.581,.111)]:
                box(s,"dark-rock",world(0,v,BASE+h/2,a),(3.422,.37,h),a,.013)
        for k in range(5):
            x=2*EDGE*DIAG*((k+.5)/5-.5)
            box(s,"oak5",world(x,EDGE-.029,BASE+3.938,a),(EDGE*DIAG*.4,.291,.58),a)
            box(s,"khaki",world(x,EDGE+.126,BASE+3.94,a),(EDGE*DIAG*.375,.033,.433),a,.011)
            for u in range(3):
                b=world(x+.5*(u-1),EDGE+.163,BASE+3.929,a)
                rod(s,"lichen",b,b+world(0,.016,0,a),.051,12)
        for z,d,w in [(BASE+.058,r,.146),(8.012,EDGE,.277),(8.473,EDGE,.166)]:
            box(s,"oak2",world(0,d,z,a),(d*2*DIAG,.302,w),a,.017)
        for x in [-EDGE*DIAG,-2.241,2.241]:
            beam(s,"oak0",world(x,EDGE,8.293,a),world(x*r/EDGE,r,8.293,a),.255,.372)
    finish(s,"vermilion-sanctuary",g)
    s=skin()
    # Timber soffit and transverse joists at the peristyle.
    for k in range(20):
        r=10.855+.215*k
        box(s,"oak"+str((k*41)%6),(0,-r,8.716),(r*DIAG*2,.213,.09))
    for k in range(19):
        x=(k-9)*.65
        beam(s,"oak1",(x,-15.051,8.576),(x*.734,-11.174,8.576),.107,.165)
    sectors(s,g,"lower-soffit")
    s=skin()
    prism(s,"soot",octagon(11.19),8.938,9.122)
    prism(s,"oak3",octagon(11.461),13.686,13.954)
    finish(s,"ground-coffers",g)

# Assembly: shutters
def shutters(root):
    g=node("window-bays",root)
    # Paired wooden grilles in an outer panel with a lattice transom.
    win=skin()
    box(win,"veil",(0,.07,1.29),(2.128,.107,2.588))
    for b in (-1,1):
        x=b*.501
        box(win,"verm",(x,-.027,.422),(.99,.152,.811),bevel=.017)
        box(win,"oak1",(x,-.111,.41),(.818,.048,.607),bevel=.013)
        for u in range(-4,5):
            box(win,"lattice",(x+u*.096,-.065,1.665),(.027,.049,1.476))
        for v in range(11):
            box(win,"lattice",(x,-.054,.983+.14*v),(.937,.033,.024))
        for k in [-1,1]:
            box(win,"shutter",(x+k*.458,-.088,1.341),(.075,.096,2.49),bevel=.008)
        for h in [.903,1.643,2.412]:
            box(win,"red-ochre",(x,-.076,h),(.91,.137,.068),bevel=.006)
        rod(win,"patina",(x*.298,-.129,1.292),(x*.298,-.161,1.292),.024,11)
    for z in [.058,.817,2.503]:
        box(win,"oak4",(0,-.094,z),(2.146,.14,.119),bevel=.008)
    st={}
    for j,a in enumerate(SECTORS):
        for i,z in enumerate(FLOOR[1:],1):
            r,e,c=post_plan(i)
            s=skin()
            h=HEIGHT[i]
            for k,(x1,x2) in enumerate([(-e,-c),(-c,c),(c,e)]):
                x=(x1+x2)/2
                width=x2-x1-.29
                opened=(k==1 and j%2==0)
                frames=2 if k==1 else 1
                for l in range(frames):
                    xw=x+width*((l+.5)/frames-.5)
                    if not opened:
                        o=unit(st,g,"sash",win,fixed(world(xw,r-.129,z,a)),a,
                               ((width/frames)/2.114,1,h/2.611),"lattice-sash")
                        if j in (0,1,7):o["display_layer"]="south"
                    else:
                        box(s,"soot",(xw,-r+1.151,z+h/2),(width/2+.12,.128,h))
                        u=x+width*(l-.5)*.947
                        box(s,"oak5",(u,-r+.438,z+h/2),(.178,1.273,h),bevel=.026)
                        for v in range(6):
                            box(s,"verm",(u+.093*(1-2*l),-r+.062+.178*v,z+h/2),(.037,.131,h))
                box(s,"verm",(x,-r+.139,z+h-.16),(x2-x1,.267,.321),bevel=.013)
            box(s,"cypress",(0,-r+.059,z+.107),(2*e,.389,.214),bevel=.013)
            # Slats decked radially below the open guardrail.
            d=PLATFORM[i-1]
            for k in range(6):
                b=mix(r,d,(k+.5)/6)
                box(s,shade("oak",2*k),(0,-b,z+.005),(2*b*DIAG,(d-r)/6-.01,.026))
            for x in [-d*DIAG,-d*DIAG/2,0,d*DIAG/2]:
                box(s,"oak4",(x,-d+.105,z+.554),(.124,.127,1.143),bevel=.012)
                box(s,"oak1",(x,-d+.105,z+.128),(.207,.211,.179),bevel=.013)
                box(s,"pale",(x,-d+.105,z+1.107),(.139,.143,.112),bevel=.021)
            for key,b,w,t in [("oak1",.183,.147,.156),("cypress",.369,.087,.064),
                              ("red-ochre",.941,.138,.10),("pale",1.,.164,.034)]:
                box(s,key,(0,-d+.114,z+b),(2*(d-.081)*DIAG,w,t),bevel=.008)
            o=finish(s,"balcony-rail",g,centre(z),a)
            if j in (0,1,7):o["display_layer"]="south"

# Assembly: pinnacle
def pinnacle(root):
    g=node("iron-finial",root,centre(55.28))
    s=skin()
    prism(s,"tile2",octagon(1.084),54.933,55.874)
    for a in SECTORS:
        box(s,"soot",world(0,1.09,55.42,a),(.416,.042,.69),a,.017)
        box(s,"rake",world(0,1.134,55.768,a),(.481,.171,.071),a,.015)
    loft(s,"rake",[[(x,y,z) for x,y in octagon(r)] for r,z in
           [(1.065,55.839),(1.21,56.162),(1.43,56.224),(1.399,56.356),
            (1.123,56.466),(1.184,56.647),(1.365,56.776),(1.351,56.88)]],smooth=False,caps=True)
    # Long central mast, lotus support, inverted bowl and diminishing wheels.
    drum(s,"iron",.071,51.322,65.738,34)
    turn(s,"crown",[(.532,56.786),(.91,56.922),(.95,57.196),(1.095,57.549),
                  (1.113,58.107),(.983,58.676),(.762,59.174),(.651,59.277),
                  (.436,59.374),(.27,59.574)],72)
    for j in range(32):
        a=j*pi/16
        tube(s,"iron",[radial(a,r,z) for r,z in [(1.,57.259),(1.124,57.784),
             (1.124,58.088),(.998,58.686),(.776,59.189),(.619,59.297)]],.018,7)
        r0=.753
        strip=[]
        for t in circle(0,1,9):
            w=.19*(1-.977*t*t)
            strip.append([world(w*b,r0+.62*t+.061*b*b,56.823+.642*t+.062*b*b,a)
                           for b in circle(-1,1,7)])
        loft(s,"patina",strip,False)
        tube(s,"gilt",[row[3] for row in strip],.023,7)
    for j in range(5):
        z=59.282+j*.316
        r=1.016-j*.041
        ring(s,"iron",r,z,.066,68,9)
        ring(s,"patina",r*.869,z+.064,.039,64)
        for k in range(24):
            a=k*pi/12
            rod(s,"crown",radial(a,.158,z+.088),radial(a,r,z),.034,8)
            if j<4:rod(s,"iron",radial(a,r-.06,z),radial(a,r-.101,z+.324),.036,8)
    turn(s,"iron",[(.852,60.611),(.904,60.664),(.232,60.941),(.079,60.942)],56)
    # The open sphere is wirework, not a solid globe.
    ctr=61.739
    for a in circle(0,pi,19)[:-1]:
        path=[radial(a,.681*cos(t),ctr+.796*sin(t)) for t in circle(0,tau,48)]
        tube(s,"patina",path,.014,6)
    for t in circle(-1.363,1.363,14):
        ring(s,"crown",.688*cos(t),ctr+.791*sin(t),.015,52,6)
    turn(s,"iron",[(.095,62.511),(.067,63.92),(.048,65.322),(.037,65.733),(0,65.838)],28)
    for z,r in [(62.814,.184),(63.424,.142),(64.745,.122),(65.686,.093)]:
        oval(s,"crown",(0,0,z),(r,r,r*1.16),22,12)
        ring(s,"iron",r,z,r*.096,28,6)
    for a in (0,pi/2):
        tube(s,"iron",[world(.348*cos(t),0,62.837+.198*sin(t),a)
                         for t in circle(pi,tau,36)],.026,8)
    finish(s,"five-wheel-spire",g)
    s=skin()
    p=pt(0,-.109,62.492)
    q=pt(0,-TILES[5][1]/cos(pi/8),49.845)
    def chain(t):
        return mix(p,q,t)-pt(0,0,1.229*sin(pi*t))
    # Lay the links along the sagging centre line in alternating planes.
    rod(s,"iron",p+pt(0,.107,0),p-pt(0,.087,.095),.032,10)
    rod(s,"iron",q+pt(0,.091,.106),q-pt(0,0,.167),.023,9)
    for j in range(146):
        t=(j+.5)/146
        m=chain(t)
        v=(chain(t+.005)-chain(t-.005)).normalized()
        n=pt(1,0,0) if j%2 else v.cross(pt(1,0,0))
        tube(s,"iron",[m+.095*cos(a)*v+.032*sin(a)*n for a in circle(0,tau,14)],.0104,6)
    for a in SECTORS:
        if not a:o=finish(s,"anchor-chain",g,origin,pi/8)
        else:repeat(o,g,origin,a+pi/8)

# Assembly: inscriptions
def inscriptions(root):
    # Compact hand-drawn stroke coordinates, not scans of the plaques or
    # a redistributed typeface. The vertical Shijia Ta panel is independent.
    g=node("historic-inscriptions",root)
    hand={
        "天":"32B1 1686E5 7266380D 769BED",
        "極":"1564 313F 350A 3458 7191D0 9367978C7B 6988 66888969 B5E4CD B6DD 5EFD",
        "高":"7182 13E2 35B4B73735 18E8DEBE 4ABAAC4D4A",
        "雲":"31C1 1513E2E5 7387 2454 2656 A4C4 A6D6 39C8 1BEA 7A4EBD ABEE",
        "峻":"151A5A54 3239 A183C3 B2E5 8668 C6E8 986B 88D8AB5E 79BDEE",
        "神":"1232 14735518 474E 4668 8389 83D3D989 86D6 A1AF",
        "工":"3383C2 838D 1E8DFD",
        "下":"1262E2 727E 7697DB",
        "奇":"2373D2 714616 86A6D7 18E7 C8CDAD 3A9A9C3D3A",
        "觀":"1252 2124 4144 152535361615 4574764645 581A 292E 2877 2A6A 487D 2C7B 2E7D 82D2DA8A82 84D4 87D7 A98C5E B9BDEEED",
        "城":"1655 312C 0D6B 67471D 74E3 78A99B8C A0B9CEEFEA D2E3 D6AABF",
        "金":"822617 8294F6 4786B6 1988D8 767D 395C C9AB 1EFD",
        "鎮":"4105 4354 2555 1757 364D 193B 594B 1E6B 72F1 B085 76D4DB7A76 79D8 6CEB 9C6F BDEF",
        "永":"6172 54848E6D 18661B0C 8788BFED D688",
        "萬":"13E2 4155 A0A4 45C4C83835 36C6 1A1E 2AE9EECF 747B 4CBC A9CC",
        "古":"1585E4 8279 39C8CD3E39",
        "瞻":"131D 13626C1D 1666 1969 A077 94C395 74F3796F A587 C6E7 89D8 8AD9 9CDBDE9E9C",
        "柱":"1574 414F 350B 4568 92B3 86E5 7AE9 B5BE 5EFD",
        "地":"1555 222C 0B5A 67E4DCAC 736D9DEFEC A2AA",
        "軸":"1362 414F 2529 25646929 2766 1A6A 848B 84E3DA8B 87D7 B2BE",
        "正":"31D1 828D 8785C6 484D 1EED",
        "直":"13E2 8285 353D 35B4BC 38B7 3AB9 1EFD",
        "宮":"7183 1613E3D6 45C4C74745 877A 39B9BD3D39",
        "聳":"4114 4417 3528 717484 7478 D2B6E8 18E8 484D C8CE 4AC9 4BCB 2DDC",
        "釋":"5103 1325 6555 0756 323E 371A0C 385A 7174 71E1E4 74E4 9194 B1B4 86D6 A4A8 78F7 889A D8BA 7AD9 6CEB AA9F",
        "迦":"1133 05252B 0D3B8DCEFE 4495989B7A 716839 B3BB B3F3FB BAF9",
        "塔":"0555 212C 0D5A 53F2 7174 C0C4 A46948 A4C6F7 78D8 6A7F 6AD9DD 7EDE",
        "於":"2133 1574 343811 35747B5A 9186 91B5F7 9778 C9DB 9CDE",
        "中":"242A 24D3D928 817E",
        "立":"7183 1484D4 365B C68D 1DDE",
        "不":"2182E1 A16538 777E 8798DA",
        "倚":"4107 352F 75D4 A28756 A5D7 6909 5AE9 C9CEAE 7B9B9D7D7B",
        "拱":"1654 313E1D 0966 76F4 81A8 C1C9 69F9 9B6E BBDD",
        "辰":"43D2 43480E 56C5 38E8 585E9C A8BDEEDB D699",
        "壯":"2345 312E 1645 2659 76E5 B1BE 7EDE",
        "雁":"34D2 34371E 674B 686E 9469 8A8F 9BEA CAE9 A7E6 8CDC 8EED",
    }
    items=[
        (0,8.317,15.808,3.894,1.163,"萬古觀瞻"),
        (0,13.267,13.322,4.443,1.419,"天柱地軸"),
        (0,18.274,13.616,2.678,1.095,"正直"),
        (0,22.182,12.992,4.241,1.531,"天宮高聳"),
        (0,30.861,12.852,1.794,3.416,"釋迦塔"),
        (0,39.463,11.856,4.319,1.502,"天下奇觀"),
        (0,47.057,10.984,4.096,1.281,"峻極神工"),
        (4,8.318,15.811,4.116,1.152,"永鎮金城"),
        (4,31.016,12.76,3.892,1.298,"中立不倚"),
        (4,47.083,10.933,1.016,1.567,"拱辰"),
        (1,31.086,12.722,3.984,1.271,"峻極於天"),
        (1,39.391,11.764,2.011,1.011,"壯觀")]
    for k,(j,z,r,w,h,words) in enumerate(items):
        a=j*pi/4
        s=skin()
        vertical=w<h
        board="indigo" if not k else "dust" if vertical else "khaki"
        lettering="gold" if not k else "ink"
        box(s,"oak3",(0,.053,0),(w+.144,.144,h+.146),bevel=.021)
        box(s,board,(0,-.043,0),(w,.057,h),bevel=.017)
        for side in [-1,1]:
            box(s,"cypress",(0,-.065,side*(h+.063)/2),(w+.149,.096,.082),bevel=.012)
            box(s,"oak2",(side*(w+.048)/2,-.057,0),(.066,.099,h+.019),bevel=.009)
            box(s,"hemp",(0,-.084,side*(h-.085)/2),(w-.063,.024,.036))
            beam(s,"oak0",(w*.321*side,.07,.19*h),(w*.321*side,1.974,.37*h),.137,.168)
            for t in [-1,1]:
                rod(s,"iron",(side*(w*.5+.033),-.112,t*h*.349),
                    (side*(w*.5+.033),-.128,t*h*.349),.017,10)
        step=(h-.118)/len(words) if vertical else (w-.192)/len(words)
        unit_size=min(step*.935,w*.688 if vertical else h*.834)/16
        for b,char in enumerate(words):
            shift=((len(words)-1)*.5-b)*step
            for l,code in enumerate(hand[char].split()):
                controls=[]
                for index in range(0,len(code),2):
                    x=int(code[index],16)-7.5
                    v=7.5-int(code[index+1],16)
                    controls.append(pt((0 if vertical else shift)+(x+.065*v)*unit_size,
                                       -.067-l*.00033,(shift if vertical else 0)+(v+.04*x)*unit_size))
                path=curve(controls,4)
                widths=[unit_size*(.217+.312*sin(t*pi)**.69+.055*cos(7*t+l))
                        for t in circle(0,1,len(path)-1)]
                tube(s,lettering,path,widths,8)
        if k==5:
            for b in [-1,1]:
                box(s,"ash",(b*2.645,.018,0),(.73,.146,1.439),bevel=.023)
                for t in range(4):
                    box(s,"mort",(b*2.645,-.065,.332-.216*t),(.411,.042,.042))
        o=finish(s,"inscribed-board",g,fixed(world(0,r,z,a)),a,text=words)
        if not j or j==1:o["display_layer"]="south"

# Assembly: surfaces
def surfaces(root):
    rock={shade("lime",j):.572+.037*j for j in range(6)}
    rock.update({"ash":.521,"grey-rock":.76,"mort":.627})
    masonry_surface("Weathered masonry",rock,"ashlar",1.725,384,504)
    wood={shade("oak",j):.283+.029*j for j in range(6)}
    wood.update({"cypress":.274,"cut":.318,"verm":.261,"lattice":.312,"shutter":.26,
                 "exposed":.279,"red-ochre":.307,"teak":.367})
    masonry_surface("Fir grain",wood,"timber",1.657,384,541)
    masonry_surface("Lime stucco",{"brick":.371,"khaki":.203,"dust":.219},"lime",2.707,288,332)
