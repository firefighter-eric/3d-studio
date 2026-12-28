"""Yellow Crane Tower, Wuhan, 1985. West elevation faces -Y.

All coordinates in metres. Column axes are an interpretation of the first
floor plan in the Wuhan exhibition. The 30 m and 18 m squares describe
the storeys, before the projecting roof and the edge of the podium.
"""

finishes.update({
    "cinnabar":("a76049",.06,.56), "verm":("9a4e3c",.04,.52),
    "wine":("773429",.05,.61), "lacquer":("502522",.12,.41),
    "lintel":("965342",.07,.55), "bark-red":("6c392d",.08,.58),
    "lip":("c47c5a",.1,.53), "crimson":("a51c12",.15,.59),
    "bluegreen":("286557",.09,.5), "juniper":("194638",.04,.57),
    "pistachio":("8ba57d",.1,.62), "slate":("355c66",.05,.64),
    "under":("251816",.07,.71), "transom":("4c5353",.45,.24),
    "jade":("76a090",.09,.43), "sea":("497966",.07,.55),
    "russet":("894826",.05,.65), "rosewood":("89382a",.1,.44),
    "clay":("ac5825",.08,.43), "ochre":("c97225",.1,.33),
    "tang":("dc802a",.15,.32), "straw":("e09033",.12,.31),
    "glaze":("dd8730",.16,.27), "ginger":("ec9f35",.18,.31),
    "honey":("c88031",.17,.34), "light":("ecab53",.18,.37),
    "casting":("b16428",.52,.38), "fillet":("d8894a",.44,.31),
    "pearl":("ad3431",.51,.26), "gold":("ffc855",.56,.3),
    "lemon":("ffdf81",.54,.33), "night":("17191d",.08,.54),
    "stone":("cdc1a8",.02,.75), "flag":("b8ac93",.03,.72),
    "fawn":("a59782",.03,.72), "rope":("d79525",.15,.55),
    "paper":("d62419",.05,.51), "silk":("e84421",.15,.43),
    "wire":("483d33",.22,.53)
})

# Eave half reach, return, central wing, drip datum, two tip heights
# (relative), then the same three half dimensions and lift at the ridge.
ROOFS=[
    (19.436,16.18,11.88,7.535,3.53,3.52,13.506,11.708,5.36,3.338),
    (14.826,12.943,8.833,19.16,3.25,3.06,11.604,9.952,5.327,1.688),
    (14.826,12.943,8.833,26.16,3.25,3.06,11.604,9.952,5.327,1.688),
    (14.826,12.943,8.833,33.16,3.25,3.06,11.604,9.952,5.327,1.688),
    (13.03,12.025,6.37,42.035,2.99,1.22,8.44,8.03,2.668,1.652),
]
# Raised gallery slab heights, plan, centres of uprights.
GALLERIES=[
    (13.609,12.21,11.195,7.6,11.,7.),
    (21.208,11.66,9.983,6.017,11.,5.1),
    (28.208,11.66,9.983,6.017,11.,5.1),
    (35.284,9.,8.705,5.659,8.66,5.),
]
QUARTERS=[0,pi/2,pi,3*pi/2]

def pt(x,y,z=0):return Vector((x,y,z))
def pos(x,d,z,a):return pt(x*cos(a)+d*sin(a),x*sin(a)-d*cos(a),z)
def lerp(a,b,u):return a+(b-a)*u
def ends(k,d,c,w):
    return [(-c,-c),(-w,-c),(-w,-d),(w,-d),(w,-c),(c,-c)][k]

def plan(d,c,w):
    return [tuple(pos(x,-y,0,a))[:2] for a in QUARTERS
            for x,y in [ends(j,d,c,w) for j in range(5)]]

def copies(s,g,name,z=0):
    p=finish(s,name,g,(0,0,z))
    for a in QUARTERS[1:]:repeat(p,g,(0,0,z),a)
    return p

def module(g,store,label,p,a=0,scale=1,s=None,part=None):
    if label in store:return repeat(store[label],g,p,a,scale)
    o=finish(s,part or label,g,p,a)
    o.scale=(scale,)*3 if isinstance(scale,(float,int)) else scale
    store[label]=o
    return o

def post(s,key,p,w,h,b=.012):box(s,key,p,(w,w,h),bevel=b)

def scales(s,key,ps,r):
    tube(s,key,ps,r,8)
    for j in range(1,len(ps)-1,3):
        rod(s,key,ps[j],ps[j].lerp(ps[j+1],.158),r+.012,10)

def tile_point(i,k,u,v):
    # Parameterised crease-to-crease strips. u runs along the eave, v
    # climbs from the tile end towards the inner flashing. The two adjoining
    # patches use exactly the same rise function along their common hip.
    d,c,w,z,l,b,D,C,W,h=ROOFS[i]
    a=ends(k,lerp(d,D,v),lerp(c,C,v),lerp(w,W,v))
    e=ends(k+1,lerp(d,D,v),lerp(c,C,v),lerp(w,W,v))
    x,y=lerp(a[0],e[0],u),lerp(a[1],e[1],u)
    # Each corner has its own sweep. Side returns turn up in the
    # opposite direction to the long centre eave.
    f=l-.864
    t=b-.864
    if k==2:
        up=f*max(0,1-(1-abs(2*u-1))*w/3.55)**2.85
    elif k in (0,4):up=t*(1-u if k==0 else u)**2.55
    else:up=f*(u if k==1 else 1-u)**2.16
    return pt(x,y,z+h*(.37*v+.63*v**2.05)+up*(1-v)**2.33)

def ridge_point(i,k,t):
    return tile_point(i,k,0,t)+pt(0,0,.124)

def sweep_strip(s,i,k):
    d,c,w,z,l,b,D,C,W,h=ROOFS[i]
    m=round((tile_point(i,k,0,0)-tile_point(i,k,1,0)).xy.length/.236)
    n=26 if i==0 else 18
    height=pt(0,0,1)
    rows=circle(0,1,n)
    seq=circle(0,1,m)
    # The upper surface and the coffered ceiling are independent skins.
    for level,key,sign in [(-.066,"ochre",1),(-.378,"juniper",-1)]:
        loft(s,key,[[tile_point(i,k,u,v)+height*level for u in seq[::sign]]
                    for v in rows],False)
    def face_band(v,a,b,key):
        path=[tile_point(i,k,u,v) for u in seq]
        loft(s,key,[[p+height*x for p in path] for x in (a,b)],False)
    for a,b,key in [(-.378,-.281,"slate"),(-.281,-.2,"bluegreen"),
                    (-.2,-.15,"lip"),(-.15,-.063,"russet")]:
        face_band(0,a,b,key)
    face_band(1,-.066,-.378,"lintel")
    tube(s,"glaze",[tile_point(i,k,x,1) for x in seq],.117,10)
    for j in range(m):
        u=(j+.5)/m
        pts=[tile_point(i,k,u,v) for v in rows]
        tang=(pts[1]-pts[0]).normalized()
        tip=pts[0]
        # Tapered glazed cylinders alternate with concave pan tiles. Use
        # swept profiles, including sockets and end disks, near the viewer.
        key=["tang","glaze","ginger","glaze","straw","glaze"][(j*19+k)%6]
        tube(s,key,pts,[lerp(.065,.052,v) for v in rows],8)
        for e in range(1,n-1,2):
            rod(s,"honey",pts[e],pts[e].lerp(pts[e+1],.118),lerp(.071,.058,e/n),8)
        for t,a,b,r in [("ginger",.038,-.044,.081),("light",-.044,-.066,.065),
                        ("honey",-.066,-.073,.048),("gold",-.073,-.084,.023)]:
            rod(s,t,tip+a*tang,tip+b*tang,r,12)
        # Recessed side laps between adjacent crests.
        if j:
            strip=[]
            for v in rows:
                p=tile_point(i,k,j/m,v)
                h1=tile_point(i,k,u,v)
                h2=tile_point(i,k,u-1/m,v)
                strip.append([h2-height*.019,p-height*.053,h1-height*.019])
            loft(s,["ochre","straw","ochre","tang"][j%4],strip,False)
            sag=strip[0]
            loft(s,"honey",[ [p-height*t for p,t in zip(sag,[.044,.083,.044])],sag],False,False)
        if j%2==0:
            path=[p-height*.366 for p in pts[::3]]
            if n%3:path.append(pts[-1]-height*.366)
            tube(s,"bluegreen" if j%4 else "sea",path,.095,8)
            p=tip-height*.367
            rod(s,"jade",p+tang*.106,p-tang*.02,.101,10)
            rod(s,"gold",p-tang*.02,p-tang*.034,.046,8)
    if k in (0,2,3):
        path=[ridge_point(i,k,t) for t in circle(0,1,32)]
        # Raking fascia, glazed hip caps, studs and projecting timber corner.
        tube(s,"bark-red",[p-height*.644 for p in path],.211,10)
        tube(s,"bluegreen",[p-height*.409 for p in path],.163,10)
        for lift,width,colour in [(-.187,.167,"ochre"),(-.04,.127,"tang"),(.092,.096,"glaze")]:
            scales(s,colour,[p+height*lift for p in path],width)
        for j in range(1,24,2):
            p=path[j]-height*.164
            nrm=(path[j-1]-path[j+1]).cross(height).normalized()
            for sign in (-1,1):
                oval(s,"light",p+nrm*(sign*.163),(.05,.05,.05),8,4)
    else:
        tube(s,"clay",[ridge_point(i,k,t)-height*.163 for t in circle(0,1,28)],.092,9)

# Assembly: first_tiles
def first_tiles(root):
    g=node("glazed-apron",root)
    s=skin()
    for k in range(5):sweep_strip(s,0,k)
    copies(s,g,"lower-draped-eave")

# Assembly: middle_tiles
def middle_tiles(root):
    g=node("suspended-roofs",root)
    s=skin()
    for k in range(5):sweep_strip(s,1,k)
    o=copies(s,g,"golden-eave")
    for z in [7,14]:
        for a in QUARTERS:repeat(o,g,(0,0,z),a)

# Assembly: upper_tiles
def upper_tiles(root):
    g=node("lookout-roof",root)
    s=skin()
    for k in range(5):sweep_strip(s,4,k)
    copies(s,g,"top-wing")

# Assembly: crest
def crest(root):
    g=node("pointed-roof",root)
    s=skin()
    def canopy(k,u,t):
        p=tile_point(4,k,u,1)
        r=.964-.913*t
        return pt(p.x*r,p.y*r,43.561+2.986*(.755*t+.245*t*t))
    for k in range(5):
        n=round((canopy(k,1,0)-canopy(k,0,0)).length/.247)
        rows=circle(0,1,22)
        seq=circle(0,1,n)
        loft(s,"tang",[[canopy(k,u,t) for u in seq] for t in rows],False)
        for j,u in enumerate(seq[:-1]):
            tmax=.97-.5*((j%4)!=0)-.19*(j%2)
            pts=[canopy(k,u,t*tmax) for t in rows]
            tube(s,["glaze","straw","ginger"][j%3],pts,[.068-.022*t for t in rows],8)
            for b in range(1,len(pts)-2,3):
                rod(s,"honey",pts[b],pts[b].lerp(pts[b+1],.14),.073-.02*b/22,8)
        foot=[tile_point(4,k,u,1) for u in seq]
        loft(s,"ochre",[foot,[canopy(k,u,0) for u in seq]],False)
        if k in (0,2,3):
            scales(s,"glaze",[canopy(k,0,t)+pt(0,0,.141) for t in rows],.138)
            scales(s,"light",[canopy(k,0,t)+pt(0,0,.298) for t in rows],.064)
    prism(s,"juniper",[(-8.1,-8.1),(8.1,-8.1),(0,0)],43.132,43.553)
    # One triangular quadrant, including the two small shoulder facets.
    copies(s,g,"lantern-hip")
    s=skin()
    turn(s,"casting",[(0,46.146),(1.113,46.146),(1.225,46.242),(1.24,46.381),
          (1.117,46.495),(.883,46.669),(.689,46.738),(.64,46.916),(0,46.916)],112)
    for l in range(2):
        for j in range(12):
            a=j*pi/6+l*pi/12
            rows=[]
            for t in circle(0,1,15):
                r=.45+.756*t+.211*sin(t*pi)+.13*l
                w=.085+.206*sin(t*pi)-.08*t
                h=46.692+.294*t+.188*t**5-.26*l
                rows.append([pos(r*sin(w*q),r*cos(w*q),h+.092*q*q,a) for q in circle(-1,1,8)])
            loft(s,"fillet" if l else "casting",rows,False)
            tube(s,"fillet",rows[-1],.025,7)
            for sign in (0,-1):
                tube(s,"honey",[row[sign] for row in rows],.019,6)
    # Three turned bosses, a collar, the red orb and short terminal.
    for m,(z,h,r) in enumerate([(46.955,1.464,.981),(48.457,1.184,.706),(49.656,.686,.407)]):
        turn(s,"fillet" if m!=2 else "ginger",
             [(r*(.565+.453*sin(t*pi)**.69-.116*t),z+h*t) for t in circle(0,1,42)],96)
        for a in circle(0,tau,24)[:-1]:
            tube(s,"casting",[radial(a,r*(.565+.453*sin(t*pi)**.69-.116*t),z+h*t)
                               for t in circle(.01,.99,18)],.007,6)
        drum(s,"casting",.477*r,z+h-.077,z+h+.116,82,bevel=.036)
        for H,r1 in [(z,.559*r),(z+h,.482*r)]:ring(s,"gold",r1,H,.029,88)
    oval(s,"pearl",(0,0,50.726),(.349,.349,.374),60,31)
    ring(s,"casting",.347,50.71,.011,76)
    drum(s,"gold",.151,51.024,51.117,48,bevel=.019)
    turn(s,"bell-alloy",[(.048,51.113),(.033,51.337),(0,51.4)],32)
    finish(s,"lotus-triple-gourd",g)

# Assembly: birds
def birds(root):
    g=node("eave-sculptures",root)
    bird=skin()
    # Winged ceramic terminals. X along ridge, looking out. Separate
    # comb, beak, feathers and curled ribbons on each cheek.
    turn(bird,"tang",[(0,-.126),(.16,-.126),(.137,.062),(.192,.117),(.149,.2),(0,.231)],24)
    oval(bird,"glaze",(-.01,0,.286),(.187,.142,.26),24,13)
    tube(bird,"glaze",curve([(0,0,.332),(.116,0,.465),(.127,0,.607),(.074,0,.681)],6),
         [.119-.049*t for t in circle(0,1,18)],12)
    oval(bird,"ginger",(.064,0,.692),(.125,.081,.082),20,12)
    taper(bird,"light",[(.141,0,.701),(.231,0,.687),(.262,0,.647)],.039,.004)
    for j in range(4):
        path=curve([(-.007,0,.707),(-.092,.008,.754+j*.023),(-.191+.014*j,0,.686+.036*j)],5)
        taper(bird,"ginger",path,.028,.003,8)
    for sign in (-1,1):
        oval(bird,"casting",(.116,.07*sign,.708),(.023,.017,.019),12,7)
        for j in range(7):
            y=sign*(.103+.005*j)
            pts=curve([(.065,y,.368),(-.058,y,.203+j*.02),(-.211,y,.341+j*.036),
                       (-.288+j*.035,y*.91,.628+j*.019)],6)
            taper(bird,"light" if j%2 else "honey",pts,.031,.007,8)
        tube(bird,"casting",[(-.118+.087*cos(t),sign*.139,.366+.09*sin(t)) for t in circle(0,tau,26)],.014,7)
    bell=skin()
    rod(bell,"wire",(0,0,.07),(0,0,-.178),.009,9)
    turn(bell,"brass",[(.139,-.441),(.141,-.408),(.106,-.392),(.081,-.23),(.057,-.194),
                       (.031,-.183),(.019,-.166),(0,-.166)],32)
    ring(bell,"casting",.109,-.382,.011,26)
    rod(bell,"brass",(0,0,-.27),(0,0,-.664),.008,9)
    oval(bell,"brass",(0,0,-.464),(.035,.035,.036),14,7)
    loft(bell,"casting",[[(-w,-.012,z),(w,-.012,z),(w,.012,z),(-w,.012,z)]
                        for w,z in [(.01,-.79),(.069,-.721),(.008,-.643)]],caps=True)
    store={}
    for i in range(5):
        for a in QUARTERS:
            for k,az in [(0,-pi/4),(2,-pi/4),(3,pi/4)]:
                u=tile_point(i,k,0,0)
                p=pos(u.x,-u.y,u.z,a)
                module(g,store,"corner-bird",p+pt(0,0,.086),a+az,s=bird)
                module(g,store,"wind-bell",p+pos(0,-.055,-.646,a+az),a+az,s=bell)
            if i in (0,4):
                for k,az in [(2,-pi/4),(3,pi/4)]:
                    u=tile_point(i,k,0,1)
                    module(g,store,"ridge-bird",pos(u.x,-u.y,u.z+.15,a),a+az,1.417,bird)

# Assembly: podium
def podium(root):
    # The west balustrade faces the crane monument. Open stairs to the
    # east plus lateral access, separated by stone stringers.
    g=node("paved-podium",root)
    s=skin()
    sections=[(17.282,14.62,10.68,.012),(17.282,14.62,10.68,.123),
              (17.172,14.51,10.57,.204),(17.172,14.51,10.57,.611),
              (17.289,14.627,10.687,.66),(17.289,14.627,10.687,.753)]
    for k in range(len(sections)-1):
        loft(s,["flag","fawn","stone","flag","stone"][k],
             [[(x,y,z) for x,y in plan(d,c,w)] for d,c,w,z in sections[k:k+2]],smooth=False)
    prism(s,"flag",plan(*sections[-1][:3]),.739,.779)
    prism(s,"fawn",plan(17.23,14.56,10.62),0,.024)
    # 30 x 30 m ground plan marked by the stone bed below the columns.
    bed=skin()
    prism(bed,"stone",plan(15,12.742,8.42),.768,.788)
    finish(bed,"ground-bed",g)
    finish(s,"podium-masonry",g)
    rail=skin()
    post(rail,"stone",(0,0,.533),.259,1.078)
    for z,w,h in [(.074,.373,.148),(.946,.296,.113),(1.065,.306,.055)]:
        post(rail,"flag",(0,0,z),w,h)
    turn(rail,"stone",[(0,1.071),(.127,1.085),(.123,1.137),(.156,1.172),(.157,1.217),
                         (.124,1.252),(.135,1.311),(.087,1.33),(.064,1.365),(0,1.368)],28)
    for j in range(8):
        t=j*pi/4
        oval(rail,"flag",radial(t,.114,1.203),(.052,.048,.056),10,5)
    s=skin()
    st={}
    visited=set()
    def pole(p):
        k=tuple(round(x,2) for x in p)
        if k not in visited:
            module(g,st,"lotus-parapet",p,s=rail)
            visited.add(k)
    def railing(p,q,n):
        for j in range(n):
            u=lerp(p,q,j/n)
            v=lerp(p,q,(j+1)/n)
            pole(u)
            pole(v)
            for z,d,h,key in [(.178,.196,.336,"stone"),(.396,.233,.116,"flag"),
                              (.846,.19,.144,"stone"),(.936,.207,.047,"flag")]:
                beam(s,key,u+pt(0,0,z),v+pt(0,0,z),d,h)
            for t in [.282,.718]:
                c=lerp(u,v,t)
                turn(s,"stone",[(.112,.423),(.094,.492),(.074,.683),(.122,.742),(.113,.787)],
                     16,c)
    for a in QUARTERS:
        for j in [0,1,3,4]:
            x,y=ends(j,17.041,14.381,10.441)
            u,v=ends(j+1,17.041,14.381,10.441)
            railing(pos(x,-y,.778,a),pos(u,-v,.778,a),1 if j in [1,3] else 2)
        width=0 if not a else (3.774 if a==pi else 3.381)
        if width:
            for b in range(5):
                last=17.289+.424*(b+1)
                box(s,"stone" if b%2 else "flag",pos(0,last-.212,.0779*(5-b),a),
                    (width*2+.264,.427,.1558*(5-b)),a,.006)
                box(s,"stone",pos(0,last-.018,.1558*(5-b)-.022,a),
                    (width*2+.232,.076,.044),a,.005)
            for sign in (-1,1):
                x=width*sign
                u,v=pos(x,17.041,.778,a),pos(x,19.364,.174,a)
                railing(u,v,1)
                post(s,"flag",v-pt(0,0,.086),.385,.175)
                beam(s,"flag",u-pt(0,0,.151),v-pt(0,0,.01),.342,.254)
                railing(u,pos(10.441*sign,17.041,.778,a),3)
        else:
            railing(pos(-10.441,17.041,.778,a),pos(10.441,17.041,.778,a),6)
        for j in range(-12,13):
            x=.8*j
            beam(s,"fawn",pos(x,15,.779,a),pos(x,17.265,.779,a),.009,.004)
        for j in [15.75,16.5]:
            beam(s,"fawn",pos(-10.621,j,.779,a),pos(10.621,j,.779,a),.009,.004)
    finish(s,"stone-stairs",g)

# Assembly: posts
def posts(root):
    g=node("cylindrical-frame",root)
    # 18 axes per sector. One of the two diagonal boundary lines belongs
    # to the neighbouring quarter, so there are no doubled corner pillars.
    stations=[(x,15,7.162,.362) for x in (-7,-3,3,7)]
    stations.extend((x,11,19.213 if abs(x)==7 else 33.178,.292) for x in (-7,-5,-3,3,5,7))
    stations.extend([(11,11,7.774,.352),(-5,8.414,41.611,.273),(5,8.414,41.611,.273),
                     (8.215,8.215,42.066,.273),(-3,7,41.561,.291),(3,7,41.561,.291),
                     (7,7,41.561,.291),(3,3,43.061,.396)])
    store={}
    for a in QUARTERS:
        for x,y,h,r in stations:
            s=skin()
            label=(h,r)
            if label not in store:
                drum(s,"verm",r,.788,h,38,bevel=.018)
                for lo in [.784,13.609,21.208,28.208,35.284]:
                    if lo>h:continue
                    turn(s,"fawn" if lo<1 else "bark-red",
                         [(r*1.085,lo),(r*1.129,lo+.033),(r*1.11,lo+.115),
                          (r*1.004,lo+.133)],36)
                    ring(s,"lip",r+.002,lo+.161,.009,40,6)
                ring(s,"rosewood",r+.009,h-.492,.012,40,6)
            module(g,store,label,pos(x,y,0,a),a,s=s,part="round-column")
    # Upstand and supporting wall behind the first roof. Gilded perforated
    # transoms show in the narrow band under the balcony.
    s=skin()
    prism(s,"under",plan(11.088,9.228,6.482),8.774,13.022)
    for i,p in enumerate(ROOFS):
        d,c,w,z,f,b,D,C,W,h=p
        prism(s,"juniper",plan(D+.032,C+.038,W+.037),z+h-.343,z+h-.041)
        if i<4:
            prism(s,"honey",plan(D+.024,C+.021,W+.024),z+h-.058,z+h+.029)
    finish(s,"ceiling-cassettes",g)
    s=skin()
    for x in circle(-6.411,6.411,122):
        beam(s,"bluegreen",(x,-11.152,11.478),(x+.404,-11.152,12.867),.039,.046)
        beam(s,"bluegreen",(x+.388,-11.141,11.478),(x,-11.141,12.867),.034,.041)
    for x in [-6.266,-2.965,2.965,6.266]:
        box(s,"stone",(x,-11.191,12.463),(.675,.567,.943),bevel=.051)
    copies(s,g,"perforated-upstand")

# Assembly: verandas
def verandas(root):
    g=node("open-galleries",root)
    st={}
    rail=skin()
    for z,d,h in [(.122,.143,.122),(.266,.092,.061),(.812,.084,.056),(.986,.133,.105)]:
        box(rail,"cinnabar",(0,0,z),(2.008,d,h),bevel=.008)
    for j in range(5):
        x=-1+.4*j
        for t in [0,.2]:
            post(rail,"verm",(x+t,0,.89 if not t else .238),.054,.123,.005)
        # A continuous double-key fret with through openings.
        for u,z,w,h in [(0,.521,.051,.503),(.194,.351,.052,.176),
                        (.31,.416,.148,.046),(.144,.699,.171,.047),
                        (.205,.581,.049,.199),(.132,.51,.124,.046)]:
            box(rail,"cinnabar",(x+u,0,z),(w,.054,h))
    bal=skin()
    post(bal,"cinnabar",(0,0,.556),.173,1.12)
    post(bal,"verm",(0,0,.084),.233,.157)
    post(bal,"lip",(0,0,1.077),.184,.082)
    post(bal,"cinnabar",(0,0,1.162),.146,.087)
    for j in range(4):
        box(bal,"gold",radial(j*pi/2,.088,1.127),(.033,.018,.033),j*pi/2,.006)
    for i,(z,d,c,w,t,x) in enumerate(GALLERIES):
        s=skin()
        prism(s,"lintel",plan(d-.06,c-.06,w-.06),z-.626,z-.135)
        prism(s,"cinnabar",plan(d,c,w),z-.142,z-.043)
        prism(s,"flag",plan(d-.014,c-.014,w-.014),z-.049,z)
        prism(s,"wine",plan(d-.033,c-.033,w-.033),z-.691,z-.62)
        finish(s,"lookout-deck" if i==3 else "gallery-deck",g)
        for a in QUARTERS:
            for j in range(5):
                u,v=ends(j,d-.146,c-.146,w-.146)
                b,e=ends(j+1,d-.146,c-.146,w-.146)
                p,q=pos(u,-v,z,a),pos(b,-e,z,a)
                n=max(1,round((q-p).length/2.15))
                az=atan2(q.y-p.y,q.x-p.x)
                scale=((q-p).length/n-.121)/2
                for k in range(n):
                    module(g,st,"fret-baluster",lerp(p,q,k/n),az,s=bal)
                    module(g,st,"key-fret",lerp(p,q,(k+.5)/n),az,(scale,1,1),rail)

# Assembly: wainscot
def wainscot(root):
    g=node("framed-doors",root)
    wood=skin()
    box(wood,"transom",(0,.07,2.091),(.99,.082,4.15))
    for x in [-.455,.455]:
        box(wood,"rosewood",(x,0,2.1),(.087,.14,4.194),bevel=.009)
        box(wood,"lip",(x*.897,-.042,2.09),(.013,.075,4.158))
    for z in [.132,.788,1.079,3.338,4.115]:
        box(wood,"wine",(0,-.009,z),(.9,.117,.109),bevel=.008)
        box(wood,"lip",(0,-.066,z-.044),(.831,.019,.019))
    for z,h in [(.461,.498),(.93,.172)]:
        box(wood,"lintel",(0,0,z),(.824,.093,h),bevel=.017)
        box(wood,"verm",(0,-.055,z),(.718,.044,h-.109),bevel=.016)
    for x in (-.286,.286):
        box(wood,"lacquer",(x,-.035,2.177),(.036,.067,2.138))
    for z in (1.267,2.941,3.137,3.638):
        box(wood,"rosewood",(0,-.044,z),(.861,.047,.039))
    for x in [-.216,.214]:
        for z in [1.436,2.761,3.704]:
            for a in [-1,1]:
                beam(wood,"verm",(x-.147,-.058,z),(x,-.058,z+.143*a),.042,.032,up=(0,1,0))
                beam(wood,"verm",(x,-.058,z+.143*a),(x+.147,-.058,z),.042,.032,up=(0,1,0))
    box(wood,"brass-trim",(.369,-.088,1.622),(.077,.026,.216),bevel=.009)
    pipe(wood,"gold",[(.37,y,z) for y,z in [(-.088,1.69),(-.129,1.679),(-.139,1.527),(-.093,1.499)]],.014,8)
    s=skin()
    st={}
    # At ground level the doors stand well inside the outer colonnade.
    for z,d,top in [(.788,10.556,10.428),(13.609,7.315,20.55),(21.208,7.268,27.55),
                    (28.208,7.268,34.921),(35.284,6.91,43.271)]:
        box(s,"under",(0,0,(z+top)/2),(2*d-.174,2*d-.174,top-z))
        h=4.709 if z<1 else 3.916
        for a in QUARTERS:
            n=22 if z<1 else 14
            for j in range(n):
                x=lerp(-d,d,(j+.5)/n)
                p=pos(x,d+.024,z,a)
                module(g,st,"lattice-door",p,a,(d*2/n,1,h/4.196),wood)
            for j in range(n//2+1):
                p=pos(lerp(-d,d,2*j/n),d+.048,z+h/2,a)
                box(s,"lacquer",p,(.084,.226,h),a,.01)
            box(s,"bark-red",pos(0,d+.038,z+h+.157,a),(2*d,.29,.334),a,.022)
            for j in range(n):
                p=pos(lerp(-d,d,(j+.5)/n),d+.021,z+h+.582,a)
                box(s,"sea",p,(2*d/n-.028,.136,.525),a,.015)
                box(s,"jade",p+pos(0,.073,0,a),(2*d/n-.125,.029,.429),a,.009)
    finish(s,"shadow-core",g)

# Assembly: lanterns
def lanterns(root):
    g=node("east-entry-lanterns",root)
    s=skin()
    def silk(t):
        return (.78*(sin(t*pi)**.787)*(.95+.051*sin(t*pi)),.56*cos(pi*t))
    loft(s,"paper",[[(radial(a,r*(1+.014*sin(a*24)),z)) for a in circle(0,tau,96)[:-1]]
                   for r,z in [silk(t) for t in circle(.92,.08,26)]])
    for i in range(24):
        a=i*pi/12
        path=[radial(a,r+.006,z) for r,z in [silk(t) for t in circle(.09,.91,23)]]
        tube(s,"silk",path,.009,6)
    for k in (-1,1):
        drum(s,"gold",.22,k*.555-.065,k*.555+.065,40,bevel=.022)
        ring(s,"rope",.236,k*.512,.017,42,8)
        ring(s,"rope",.196,k*.606,.015,38,7)
    rod(s,"rope",(0,0,.609),(0,0,1.693),.032,10)
    drum(s,"crimson",.038,-1.696,-.539,18)
    for i in range(24):
        a=i*pi/12
        taper(s,"rope" if i%3 else "gold",[radial(a,r,h) for r,h in
              [(.154,-.611),(.156,-.872),(.178,-1.117+.014*sin(7*a))]],.018,.013,6)
    for j in range(3):ring(s,"gold",.044,-1.397-j*.061,.008,24,6)
    s1=skin()
    for a in QUARTERS:
        box(s1,"wine",pos(0,12.346,5.622,a),(17.061,.453,.344),a,.023)
        for x in (-7.24,-3.09,3.09,7.24):
            box(s1,"bark-red",pos(x,12.9,5.68,a),(.292,4.507,.401),a,.019)
    finish(s1,"cross-rails",g)
    st={}
    for a in QUARTERS[1:]:
        for x in [-8.298,-4.086,-1.363,1.363,4.086,8.298]:
            module(g,st,"silk-lantern",pos(x,12.339,3.872,a),a,s=s)

# Assembly: eaves
def eaves(root):
    g=node("painted-joinery",root)
    store={}
    relief=skin()
    # A single painted bay between bracket sets. Robe-shaped green field,
    # stepped side pieces, eight petal roundel, three colours of outlining.
    box(relief,"rosewood",(0,0,0),(1.997,.217,.836))
    outline=[(-.95,-.379),(-.95,-.278),(-.789,-.235),(-.621,-.187),
             (-.53,-.043),(-.4,.011),(-.318,.201),(-.173,.254),(-.144,.321),(0,.347)]
    outline+= [(-x,z) for x,z in outline[-2::-1]]
    loft(relief,"sea",[[(x,-.122,z),(x,-.122,-.389),(x,-.1,-.389),(x,-.1,z)]
                        for x,z in outline],smooth=False)
    for key,y,h,r in [("pistachio",-.151,.063,.029),("lip",-.173,.095,.018)]:
        tube(relief,key,[(x,y,z+h) for x,z in outline[1:-1]],r,7)
    for a in QUARTERS:
        for b in (a,a+pi/4):
            p=(.142*cos(b),-.141,.142*sin(b)-.112)
            oval(relief,"pistachio",p,(.074,.019,.07),8,4)
    rod(relief,"light",(0,-.121,-.112),(0,-.171,-.112),.099,16)
    for sign in (-1,1):
        tube(relief,"jade",[(sign*(.451+.423*t),-.158,-.264+.071*sin(t*tau)) for t in circle(0,1,18)],.019,7)
    box(relief,"lip",(0,-.143,-.39),(2.002,.099,.048))
    # The visible bracket is a carved concrete imitation of timber. Use
    # distinct cross arms, cushion blocks, cheek pieces and a rolling end.
    dou=skin()
    for j in range(3):
        y=-.181-.397*j
        z=-.694+.224*j
        box(dou,"cinnabar",(0,y,z),(.316,.385,.279),bevel=.041)
        box(dou,"bark-red",(0,y-.109,z+.132),(.858+j*.092,.253,.156),bevel=.026)
        for sign in (-1,1):
            box(dou,"lip",(sign*(.348+j*.041),y-.117,z+.172),(.116,.207,.154),bevel=.019)
        box(dou,"lintel",(0,y-.191,z+.183),(.211,.711,.115),bevel=.016)
    beam(dou,"cinnabar",(0,-.129,-1.145),(0,-1.364,-.083),.179,.128)
    beam(dou,"lintel",(0,-.063,-.688),(0,-.068,-1.447),.175,.182,up=(0,1,0))
    for y,z in [(-.078,-1.358),(-.423,-.79),(-.88,-.547)]:
        rod(dou,"lip",(-.117,y,z),(.117,y,z),.053,11)
    # Curved brackets central and at the end bays.
    bracket=skin()
    points=curve([(.069,-1.934),(.291,-1.851),(.358,-1.521),(.516,-1.409),
                  (.641,-.966),(.87,-.627),(1.209,-.38),(1.546,-.271),(1.714,-.045)],6)
    loft(bracket,"lintel",[[(-.12,-r,z),(.12,-r,z),(.12,-r,0),(-.12,-r,0)]
                           for r,z in points],caps=True)
    for sign in (-1,1):
        tube(bracket,"lip",[(sign*.123,-r,z) for r,z in points],.026,8)
        for j in range(4):
            edge=[(sign*.122,-(.304+.211*j+.104*cos(t)), -1.22+.272*j+.119*sin(t))
                   for t in circle(-.31,pi*1.68,17)]
            tube(bracket,"cinnabar",edge,.018,6)
    for i,(d,c,w,z,l,b,D,C,W,h) in enumerate(ROOFS):
        s=skin()
        # Main girders sit in planes one or two metres behind the eave.
        t,u,v=(15,11.116,7.063) if i==0 else (11.,8.997,5.)
        if i==4:
            # The top plan has a shallow setback at the signboard.
            t,u,v=8.72,8.159,3.
        drop=1.989 if i!=4 else 2.63
        for j in range(5):
            x,y=ends(j,t,u,v)
            X,Y=ends(j+1,t,u,v)
            p,q=pt(x,y,z),pt(X,Y,z)
            r=(q-p).length
            az=atan2(Y-y,X-x)
            normal=pt(sin(az),-cos(az))
            for Z,width,height,key in [(-drop,.548,.542,"lintel"),
                  (-drop+.431,.369,.403,"jade"),(-drop+.689,.462,.113,"verm"),
                  (-drop+.781,.451,.082,"lip"),(-drop+1.244,.277,.942,"wine"),
                  (-drop+1.757,.522,.17,"lintel"),(-drop+1.898,.325,.139,"slate")]:
                beam(s,key,p+pt(0,0,Z),q+pt(0,0,Z),width,height)
            n=max(1,round(r/1.71))
            for k in range(n):
                m=lerp(p,q,(k+.5)/n)
                box(s,"pistachio",m+normal*.187-pt(0,0,drop-.428),
                    (r/n-.106,.019,.284),az,.005)
                for a in QUARTERS:
                    loc=pos(m.x,-m.y,z-drop+1.257,a)
                    module(g,store,"cloud-painted-bay",loc+pos(0,.045,0,a+az),az+a,(r/n/2,1,1),relief)
                    if j==2 or r>2.44:
                        module(g,store,"lapped-bracket",pos(m.x,-m.y,z-.126,a)+pos(0,.209,0,a+az),a+az,s=dou)
            proj=1.733 if not i else 1.64
            for h1,w1,k1 in [(.388,.414,"bark-red"),(.26,.282,"rosewood"),(.151,.211,"lip")]:
                beam(s,k1,p+normal*proj+pt(0,0,-h1),q+normal*proj+pt(0,0,-h1),w1,.165)
            if j in (0,2,4):
                for f in circle(.004,.996,max(1,round(r/1.591))):
                    m=lerp(p,q,f)
                    beam(s,"lintel",m-pt(0,0,.248),m+normal*proj-pt(0,0,.364),.172,.229)
            if j in (0,2,3):
                edge=tile_point(i,j,0,0)
                gl=(edge-p).normalized()
                for a in QUARTERS:
                    module(g,store,"curled-knee",pos(p.x,-p.y,p.z-.298,a),
                           a+atan2(gl.x,-gl.y),(1.362,1.131,1.277),bracket)
                span=(edge-p).xy.length
                beam(s,"lintel",p-pt(0,0,.422),p+pt(gl.x,gl.y,.091)*span*.776,.317,.362)
        for x in [-v,v] if i==4 else [-v,-3,3,v]:
            beam(s,"cinnabar",(x,-t+.216,z-drop-.417),(x,-t-2.17,z-.315),.218,.204)
            box(s,"lip",(x,-t-.313,z-drop+.093),(.236,.237,.936),bevel=.038)
            for a in QUARTERS:
                module(g,store,"curled-knee",pos(x,t+.181,z-.412,a),a,s=bracket)
            for k in (1,-1):
                path=curve([(x,-t,z-drop-.967),(x+.272*k,-t,z-drop-.949),
                      (x+.575*k,-t,z-drop-.566),(x+1.083*k,-t,z-drop-.436)],6)
                loft(s,"lip",[[(xx,-t-.13,h1),(xx,-t+.13,h1),(xx,-t+.13,z-drop-.262),
                   (xx,-t-.13,z-drop-.262)][::k] for xx,y,h1 in path],caps=True)
        copies(s,g,"cross-girders")

# Assembly: tablets
def tablets(root):
    # Original strokes. Coordinate pairs are hexadecimal on a 16 x 16
    # square, downwards from top left. Grouped strokes stay editable.
    hand={
        "黃":"13D2 4145A5B1 16E6 383C 38C7CB3C 3AB9 737B 5D1F 9DDE",
        "鶴":"15236355 413517 372E 3766 3978 3B7A 2E7D 455D B193 839B 83D2D685 95D4 98D7 9AF9DECB 8C7F ACAD CCDD 3456",
        "樓":"1554 313F 3419 3558 7274 72D1D474 56F5 7779 77D6D979 A0A9 5BEA 997BEE DABC6E",
        "氣":"413516 3493E3 35B4 2766B6BCDEFEFC 4AAB 767F 3859 998A 7A4C1E 7ABE",
        "吞":"D1A27224 16F5 72571A 8799CD 39C8BD3E3A",
        "雲":"31C1 1513E2E5 7387 2454 2656 A4C4 A6D6 39C8 1BEA 7A4EBD ABEE",
        "夢":"13F2 4154 A0A4 25D5C82825 5658 9397 1C19F9EC 696C4B 6ABA8D4F 5B8D",
        "南":"1383E2 8176 272F 27D6DDBF 486A A879 49B9 4BBBDC 797E",
        "維":"31252345 552854 437954 4A6B 392D 4B5D 6B7C A067 878E 8266 87F6 89E8 8DEB B3BE 96F4 C0D2",
        "高":"7182 13E2 35B4B73735 18E8DEBE 4ABAAC4D4A",
        "拱":"1654 313E1D 0966 76F4 81A8 C1C9 69F9 9B6E BBDD",
        "勢":"1172 3136 0565 2628 4858 1978 3739 8463 84C3C8E9F7 A08969 7698 3ACABF9E 795C1E",
        "連":"1234 1636372B 1D3B79AEFD 64E2 A1AC 65D5DA6A65 67C7 5CDF",
        "衡":"4115 551A 282E 9175 94B397 6686B5B966 6897 887C4F 6BBB 8AAE 9BBE D3F2 C6F6 D6DECE",
        "岳":"C19435 343A 3486D6 979A 1AEA 8A8E 3C3DCCCA",
        "楚":"1473 4147 3416 4566 85E3 B1B7 B385 B3E6 2888E7CB 878E 8ACC 5A4C1F 4CAEEE",
        "天":"32B1 1686E5 8176593C0E 769ABEED",
        "極":"1564 313F 350A 3458 7191D0 9265988B7B 6988 678685 79AB8C6D B5E4CD B6DD 5EFD",
        "目":"232E 23C2BD2D 37B6 3ABB",
        "簾":"3124 3362 4455 A186 92F2 C2C4 3686F5 372B0E 7779 B6BC 49D8DA4A 48E7 4BDC 6C4E 8B8E ABAD CBDD",
        "卷":"2335 B4A5 1685D5 1AE8 7166380B 87B9FB 5ABAAE9B 595D6EDEDC",
        "乾":"1372 4145 2575772925 2777 0B7A 484F B087 94E3 97D6AB8DEDFC",
        "坤":"1474 313C 0D7A 647BCD 74F3EA6B64 66E6 B1BE",
        "北":"1654 505E 0C5A 919BADCDFB F494",
        "斗":"3254 2647 1AEA A0AF",
        "平":"2282D1 1989E8 3547 C496 717E",
        "臨":"2171 212C7B 23737636 5173 2777 2966 485B A067 94E3 95D6C88595 6ABE9D6E6A BAEADEBB",
        "橫":"1564 414F 3418 4457 76E5 8174 B2C4 6989E8EA7C79 97AA 88D9 8C6E CCEE",
        "九":"1383B298ADDEFA 5166492D0F",
        "派":"1234 0647 0E39 D29365 654C2F D39778 778DAB 99BBFC E6B9"
    }
    panels=[("黃鶴樓","氣吞雲夢"),("南維高拱","勢連衡岳"),
            ("楚天極目","簾卷乾坤"),("北斗平臨","雲橫九派")]
    g=node("inscribed-tablets",root)
    for a,names in zip(QUARTERS,panels):
        for j,name in enumerate(names):
            z,d,w,h=(39.732,9.52,5.754,2.853) if not j else (6.214,15.556,4.31,1.739)
            s=skin()
            box(s,"bark-red",(0,.082,0),(w+.092,.21,h+.083),bevel=.021)
            box(s,"night",(0,-.081,0),(w,.16,h),bevel=.021)
            for b in (-1,1):
                if j==0:
                    box(s,"gold",(b*(w*.5-.078),-.158,0),(.142,.081,h),bevel=.013)
                    box(s,"gold",(0,-.16,b*(h*.5-.078)),(w-.152,.081,.141),bevel=.013)
                    box(s,"lemon",(0,-.199,b*(h*.5-.014)),(w,.026,.031),bevel=.008)
                else:
                    box(s,"wire",(b*(w*.5-.032),-.158,0),(.05,.043,h),bevel=.007)
                box(s,"gold",(b*w*.29,-.086,-h*.5-.13),(.586,.222,.222),bevel=.026)
                box(s,"bark-red",(b*w*.29,.82,0),(.36,1.62,h*.84),bevel=.041)
                for l in range(3):
                    rod(s,"casting",(b*w*.29+.142*(l-1),-.194,-h*.5-.13),
                        (b*w*.29+.142*(l-1),-.215,-h*.5-.13),.039,8)
            advance=(w-.49)/len(name)
            size=min(advance*.991,h*.698)/16
            for index,char in enumerate(name):
                shift=advance*((len(name)-1)*.5-index)
                for k,line in enumerate(hand[char].split()):
                    ctrls=[]
                    for t in range(0,len(line),2):
                        u=int(line[t],16)-7.52
                        v=7.61-int(line[t+1],16)
                        ctrls.append((shift+(u+.087*v)*size*.915,-.172-.0016*k,(v+.054*u)*size*1.126))
                    path=curve(ctrls,4)
                    widths=[size*(.24+.357*sin(pi*t)**.618+.073*cos(7*t+k)) for t in circle(0,1,len(path)-1)]
                    tube(s,"gold" if k%4==0 else "lemon",path,widths,9)
            # Separate square seal next to the writing.
            b=-w*.5+.281
            box(s,"gold",(b,-.184,-h*.277),(.122,.064,.13),bevel=.013)
            for u in (-1,1):
                box(s,"casting",(b+u*.021,-.219,-h*.277),(.012,.014,.094))
            finish(s,"gilt-tablet",g,pos(0,d,z,a),a,inscription=name)
    # Fan-shaped carved spandrels on both sides of the top sign.
    s=skin()
    for sign in (-1,1):
        rim=curve([(2.47,38.048),(3.251,38.171),(3.477,38.543),
                   (3.928,38.707),(4.219,39.136),(4.746,39.302),(5.049,39.763),
                   (5.534,39.951),(6.031,40.693),(6.382,41.241)],6)
        def panel(x,z,u):return (sign*x,-8.955+u,z)
        loft(s,"cinnabar",[[panel(x,z,-.149),panel(x,z,.146),panel(x,41.72,.146),
                            panel(x,41.72,-.149)][::sign] for x,z in rim],caps=True)
        for a,key in [(.058,"lip"),(.137,"lintel")]:
            tube(s,key,[panel(x,z+a,-.154) for x,z in rim],.029,7)
        for j in range(4):
            for k in range(3+j):
                x=2.89+.485*k
                z=38.835+j*.622
                path=[panel(x+.242*cos(t)*t/9,z+.206*sin(t)*t/9,-.168)
                      for t in circle(.51,9,22)]
                tube(s,"lintel",path,.024,6)
    copies(s,g,"carved-fan")

# Assembly: texture
def texture(root):
    masonry_surface("Lime dressing",{"stone":.51,"flag":.61,"fawn":.59},"rock",2.31,384,257)
    masonry_surface("Ochre paint",{"cinnabar":.17,"lintel":.23,"verm":.21},"lime",2.12,384,98)
