"""Marina Bay Sands. Retain metres throughout authoring.

Our local +X follows the hotels from Tower 1 to Tower 3. +Y is the bay.
The outermost western and eastern walls run on different curves. Their
backs define the full-height atrium openings. The park uses its own axis,
with framed movement links, a much longer nose than tail and a curved
soffit. No site imagery is used in the model.
"""

finishes.update({
    "silver-edge":("c0c8c7",.64,.306), "shell":("e4e2d9",.42,.387), "tongue":("99a4ac",.51,.374),
    "veil":("697e83",.62,.176), "white":("f3f1e8",.35,.37),
    "dust":("e6e2d8",.26,.56), "clip":("45545c",.64,.327),
    "rubber":("1b2429",.18,.57), "grey":("94948c",.41,.404),
    "edge":("b2d4d0",.57,.195), "tinted":("9bc0c1",.48,.137),
    "fin":("8bc3c7",.21,.177), "rail":("9bacad",.67,.29),
    "sand":("e6dbbd",.09,.498), "light":("efeadc",.09,.375),
    "apartment":("263b41",.66,.192), "ivory":("ece7d8",.13,.467),
    "blind":("88775e",.174,.62), "warm":("78674e",.37,.274),
    "breeze":("666059",.31,.45), "charcoal":("262c32",.37,.46),
    "slatted":("4e5153",.42,.41), "frame":("a1a29b",.64,.284),
    "turquoise":("298a96",.33,.116), "pool":("1d7f8e",.37,.148),
    "splash":("87bec5",.34,.172), "tile":("b4bbb7",.17,.352),
    "fabric":("faf5eb",.021,.673), "coconut":("685744",.04,.74),
    "cambium":("908270",.065,.73), "redwood":("77573c",.07,.496),
    "wine":("97483f",.1,.623), "cherry":("ac8665",.1,.57),
    "coir":("b59a7a",.04,.633), "mat":("8c6645",.12,.48),
    "casement":("233637",.56,.264), "honey":("efc88e",.098,.376),
    "grotto":("303b40",.37,.463), "celadon":("9baea7",.34,.27),
    "canvas":("e5ddc8",.04,.655), "scoria":("625340",.033,.662),
    "atrium":("71919a",.57,.152), "spruce":("28382e",.025,.78),
    "hedge":("4b6733",.04,.72), "vine":("658445",.016,.827),
    "blossom":("bd466b",.036,.648), "violet":("884373",.011,.719),
    "coral":("e47885",.01,.67), "clay":("987961",.055,.765),
    "ash":("b4b1a9",.07,.676), "ash-grey":("918f8a",.061,.679),
    "pebble":("817d73",.041,.748), "paver":("c8bfad",.03,.642),
    "lawn":("637944",.015,.887), "asphalt":("56595a",.05,.794),
    "ochre":("e2b734",.12,.657), "teak":("926e51",.096,.55),
    "pv":("273444",.63,.24), "copper-roof":("9c846e",.46,.367),
})
for i,c in enumerate(("87a2ae","84a2ae","839daa","89a5b3","809baa","8099a6","93a7ae","718b99")):
    finishes["low-e"+str(i)]=(c,.71,.172+(i%3)*.009)
for i,c in enumerate(("6d5943","876d51","917a61","af9474","86684c","b39e80")):
    finishes["deck"+str(i)]=(c,.069,.512)

# Frame digitised from the three L-shaped footprints and the transverse
# SkyPark section. The dimensions of the drawn straight chord and the local
# cross-section are 340 m and 38 m. The radius is a plan fit.
R=555.
H=183.9
NOSE=56.68711
END=156+NOSE
START=-131.65
SPAN=66.5
POOL=151.
ZPOOL=200.
TOP=206.9
BASE=.251
LEVELS=[BASE,6.901]+circle(10.5,159.49,47)+circle(159.49,H,5)[1:]
D0=(52.5,31.,20.)
DE=(11.5,11.75,12.5)
DW=(12.35,12.35,12.55)

def vec(x,y,z=0):return Vector((x,y,z))
def mix(a,b,t):return a+(b-a)*t
def clamp(t):return max(0.,min(1.,t))
def polar(a,x,y,z=0):
    return vec((R-y)*sin(a)+x*cos(a)-39,R-(R-y)*cos(a)+x*sin(a)-7,z)
def tower(i,x,y,z=0):return polar(radians((i-1)*10.945),x+17.2,y,z)
def arcpt(t,d,z):return polar(t/R,0,d,z)
def drift(t):return -1.1-.012*t+3.3*max(0,(t-146)/66.63333)**2
def half(t):
    a=(t+126)/5.65 if t< -126 else max(0.,(t-156)/NOSE)
    return 19*sqrt(max(0.,1-a*a))
def park(t,d,z):return arcpt(t,d+drift(t),z)
def rimpoint(t,k,z):return park(t,half(t)*k,z)

def east(i,z):
    small=DE[i]
    if z<116:return -(small+(D0[i]-small)*((116-z)/116)**(2.99,2.21,2.01)[i])
    return -(small+(16.21-small)*((z-116)/(H-116))**2)
def west(i,z):
    small=DW[i]
    if z<82:return small+(14.68-small)*((82-z)/82)**2
    return small+(16.44-small)*((z-82)/(H-82))**2
def delta(z):return 10*clamp((H-z)/(H-15))
def extent(front,z):
    # Left edge stays put; the bronze side walls at the opposite
    # ends slide past each other as the two slabs taper in reverse.
    return 65.4-delta(z) if front else 55.9+delta(z)
def pos(front,u,z):return -32.7+u*extent(front,z)
def edge(i,front,z):return west(i,z) if front else east(i,z)
def outer(i,front,u,z,t=0):
    return vec(pos(front,u,z),edge(i,front,z)+(t if front else -t),z)
def rad(t,d,z=0):return vec(cos(t)*d,sin(t)*d,z)
def course(s,key,pts,thick):
    for p,q in zip(pts,pts[1:]):beam(s,key,p,q,thick)
def wallstrip(s,key,loop,offset):
    # Outward facing first ring; extrude behind the finish.
    loft(s,key,[[v-offset for v in loop],loop],smooth=False,caps=True)
def rail(s,key,p,q,r=.027):rod(s,key,p,q,r,10)
def prismbar(s,key,coords,depth):wallstrip(s,key,coords,vec(0,0,depth))

# Each tower is independent in Blender. These functions are also used by
# the atrium and by the glazed restaurants at the underside of the deck.
def interior(i,front,z):
    # Back faces of the two legs meet at the link truss on level 23.
    ratio=clamp(1-z/LEVELS[22])
    if front:return 1.32*ratio
    return -(D0[i]-13.52)*ratio**(1.87,1.69,1.22)[i]-.097*(1-ratio)

def glass_elevation(i,parent):
    # West facade. The glass fins are supported at the transoms. Their
    # spacing changes independently of the 40-piece curtain wall grid.
    s=skin()
    g=skin()
    for j,(lo,hi) in enumerate(zip(LEVELS,LEVELS[1:])):
        a,b=outer(i,True,0,lo,-.13),outer(i,True,1,lo,-.13)
        c,d=outer(i,True,1,hi,-.13),outer(i,True,0,hi,-.13)
        wallstrip(s,"rubber",[b,a,d,c],vec(0,.139,0))
        for k in range(40):
            u,v=(k+.01)/40,(k+.99)/40
            p,q,r,t=[outer(i,True,x,z,-.066) for x,z in
                     ((v,lo+.018),(u,lo+.018),(u,hi-.018),(v,hi-.018))]
            code=(k*7+j*5+(j//3)*13+i*2)%7
            key="low-e"+str(code if (k+5*j)%11<3 else (k%3+(j%2)))
            mechanical=j==23 and ((i<2 and k not in (5,6,7,8,13,14,25,26,27,35,37)) or
                                   (i==2 and k in (3,4,9,10,13,18,23,33,34,35)))
            if mechanical:
                wallstrip(s,"low-e4",[p,q,mix(q,r,.32),mix(p,t,.32)],vec(0,.052,0))
                wallstrip(s,"grotto",[mix(p,t,.32),mix(q,r,.32),mix(q,r,.94),mix(p,t,.94)],vec(0,.094,0))
                for n in range(17):
                    f=.336+.0358*n
                    beam(s,"clip" if n%4 else "frame",mix(p,t,f),mix(q,r,f),.145,.032)
                wallstrip(s,"low-e3",[mix(p,t,.94),mix(q,r,.94),r,t],vec(0,.062,0))
            else:
                # Small returns at the insulating glass edge catch the glints
                # between adjoining cassettes without warping their flat faces.
                wallstrip(s,key,[p,q,r,t],vec(0,.084,0))
                if j<49:
                    beam(s,"tongue",mix(p,t,.208),mix(q,r,.208),.042,.037)
            beam(s,"frame",q,r,.09,.034,up=(1,0,0))
        for dz,key,h in ((-.079,"clip",.11),(-.012,"edge",.043)):
            beam(s,key,a+vec(0,.102,dz),b+vec(0,.102,dz),.13,h)
        if j<4:continue
        for k in range(12):
            u=k/11
            p=outer(i,True,u,lo+.086,-.016)
            q=outer(i,True,u,hi-.093,-.016)
            d0=.665+.534*(1-abs(2*lo/H-1))**1.7
            d1=.665+.534*(1-abs(2*hi/H-1))**1.7
            r=q+vec(0,d1)
            t=p+vec(0,d0)
            wallstrip(g,"fin",[p,t,r,q],vec(.043,0))
            beam(g,"edge",t,r,.037,.069,up=(1,0,0))
            beam(g,"clip",p,q,.13,.074,up=(1,0,0))
            for bottom in (True,False):
                mount=p if bottom else q
                end=t if bottom else r
                z=-.019 if bottom else .019
                beam(g,"clip",mount-vec(0,.17),end,.105,.092)
                box(g,"rail",mount+vec(0,.165,z),(.174,.433,.147))
                for sign in (-1,1):
                    rod(g,"chrome",mount+vec(sign*.066,.145,z),mount+vec(sign*.101,.145,z),.037,6)
    finish(s,"bay-glass",parent)
    finish(g,"laminated-fins",parent)

def cheeks(i,parent):
    s=skin()
    v=skin()
    for front in (True,False):
        sy=1 if front else -1
        for j,(lo,hi) in enumerate(zip(LEVELS,LEVELS[1:])):
            yo=edge(i,front,lo)-sy*.27
            yt=edge(i,front,hi)-sy*.27
            yi=interior(i,front,lo)
            yj=interior(i,front,hi)
            x=-32.68
            def section_points(z,b,c):
                a=pos(front,1,z)-.02
                pt=[vec(x,b,z),vec(a,b,z),vec(a,c,z),vec(x,c,z)]
                return pt[::(-sy)]
            loft(s,"grotto",[section_points(lo,yo if front else max(yo,yt)+1.915,yi),
                             section_points(hi,yt if front else max(yo,yt)+1.915,yj)],smooth=False,caps=True)
            # Narrow courses rotate into the splayed leg. Side glazing in the
            # atrium is set behind these walls rather than flush with their edge.
            cuts=3 if hi-lo>4 else 2
            for side in (-1,1):
                u=0 if side<0 else 1
                for n in range(cuts):
                    a=(n+.006)/cuts
                    b=(n+.994)/cuts
                    l0,l1=mix(lo,hi,a),mix(lo,hi,b)
                    A=vec(pos(front,u,l0)+side*.091,mix(yo,yt,a)+.289*sy,l0)
                    B=vec(A.x,mix(yi,yj,a)+.032*sy,l0)
                    C=vec(pos(front,u,l1)+side*.091,mix(yi,yj,b)+.032*sy,l1)
                    D=vec(C.x,mix(yo,yt,b)+.289*sy,l1)
                    w=7
                    for m in range(w):
                        g=(m+.005)/w
                        f=(m+.995)/w
                        key="ivory" if (j*17+m*3+n+int(11*cos(j*.33+m)))%9 else "dust"
                        wallstrip(s,key,[mix(A,B,g),mix(A,B,f),mix(D,C,f),mix(D,C,g)][::(-sy*side)],vec(.18*side,0))
                a=outer(i,front,u,lo,.026)
                b=outer(i,front,u,hi,.026)
                beam(s,"shell",a,b,.371,.283,up=(1,0,0))
            if j<22:
                for side in (-1,1):
                    t=0 if side<0 else 1
                    x0=pos(front,t,lo)-side*.87
                    x1=pos(front,t,hi)-side*.87
                    for k in range(9):
                        a=vec(x0,yi-sy*.031,lo+.09)+vec(-side*k*1.584,0)
                        b=vec(x1,yj-sy*.031,hi-.08)+vec(-side*k*1.584,0)
                        beam(v,"edge",a,b,.094,.112,up=(1,0,0))
                    a=vec(x0,yi-sy*.18,lo+.72)
                    beam(v,"white",a,a-vec(13.82*side,0),.634,.277)
    finish(s,"stone-legs",parent)
    finish(v,"atrium-reveals",parent)

def garden_storey(kind):
    # A 55 m reference row. Scale across its frontage and storey height when
    # placing an instance. The edge planters do not repeat up every column.
    s=skin()
    rand=[94+kind*3331]
    w=55
    for j in range(11):
        x=2.5+5*j
        box(s,"white",(x,2.96,-.226),(4.995,5.976,.452),bevel=.035)
        box(s,"dust",(x,1.76,-.469),(4.93,3.49,.048))
        box(s,"sand",(x,.167,.031),(4.983,.286,.127))
        for k in range(4):
            u=x-1.875+1.25*k
            box(s,"tinted",(u,.522,.636),(1.226,.041,1.098))
            box(s,"clip",(u-.626,.52,.61),(.029,.095,1.169))
            box(s,"white",(u,.515,1.213),(1.249,.076,.081))
            if not k%2:
                box(s,"flashing",(u- .54,.538,.519),(.164,.146,.152))
        if kind==3 or (j+kind*2)%5==0:continue
        start=x-2.028+sample(rand,-.181,.551)
        count=23 if kind!=2 else 18
        box(s,"scoria",(x,.362,.184),(4.491,.452,.39),bevel=.034)
        box(s,"hedge",(x,.367,.399),(4.428,.381,.059))
        for k in range(count):
            u=start+3.87*k/count
            a=k*2.4
            z=.331+sample(rand,-.066,.171)
            health=sample(rand)
            centre=vec(u,.156+sample(rand,-.111,.119),z)
            # Creepers over the edge, broken up by pink flower clusters.
            for t in range(7):
                b=a+t*2.4
                p=centre+vec(cos(b)*.127,sin(b)*.142,.166*cos(t*.91))
                q=p+vec(cos(b)*.156,sin(b)*.14-.107,sin(2*b)*.107-.047)
                v=vec(-sin(b),cos(b),.184)*.076
                mid=mix(p,q,.58)
                key="hedge" if (t+k)%2 else "vine"
                solid(s,key,[p,mid-v,q,mid+v])
                if health>.68 and t%3==0:
                    oval(s,("blossom","coral","violet")[(k+kind+t//2)%3],q,(.091,.067,.095),5,3,.23)
    return s

def balconies(i,parent):
    s=skin()
    for j,(lo,hi) in enumerate(zip(LEVELS,LEVELS[1:])):
        # Upright sliding doors between successive terrace slabs, set back
        # from the narrower of the bounding edges.
        y=max(east(i,lo),east(i,hi))+1.91
        side=extent(False,lo)/11
        for n in range(11):
            x=pos(False,(n+.5)/11,lo)
            for k in range(3):
                u=x+(k-1)*side/3
                key="apartment" if (k+n+i*j*7)%8 else ("warm" if j%3 else "blind")
                box(s,key,(u,y,(lo+hi)*.5),(side/3-.012,.098,hi-lo))
                box(s,"frame",(u-side/6,y-.086,(lo+hi)*.5),(.083,.127,hi-lo))
            if not (j>=49 and n%2==0):
                u=x-side/2
                box(s,"ivory",(u,y-1.121,(lo+hi)*.5),(.217,2.39,hi-lo))
                beam(s,"white",outer(i,False,n/11,lo,-.482),
                     outer(i,False,n/11,hi,-.482),.38,.223,up=(1,0,0))
            if j<17:
                beam(s,"dust",outer(i,False,n/11,lo+(.065 if j==0 else 0),-.938),
                     outer(i,False,n/11,hi,-.938),.76,.158,up=(1,0,0))
        box(s,"clip",(-32.7+side*5.5,y-.151,hi-.327),(side*11,.17,.303))
    finish(s,"terrace-doors",parent)

def liftwall(i,parent):
    s=skin()
    # Transparent break between the two pale end walls. Below the link
    # floor this opens out into the negative space of the lobby.
    for j in range(22,len(LEVELS)-1):
        z,t=LEVELS[j],LEVELS[j+1]
        a=pos(True,1,z)
        b=pos(False,1,z)
        x,y=sorted((a,b))
        p,q=sorted((pos(True,1,t),pos(False,1,t)))
        for side in (-1,1):
            if side<0:
                l,r=-32.74,-32.22
                ll,rr=l,r
            else:
                l=x-.23
                r=y+.038
                ll=p-.23
                rr=q+.038
            loop=[[vec(l,-.685,z),vec(r,-.685,z),vec(r,.638,z),vec(l,.638,z)],
                  [vec(ll,-.685,t),vec(rr,-.685,t),vec(rr,.638,t),vec(ll,.638,t)]]
            loft(s,"atrium",loop,smooth=False,caps=True)
            beam(s,"rail",vec(ll,0,t),vec(rr,0,t),1.468,.082)
    finish(s,"end-slot",parent)

def bowl(t,a,inset=0):
    # The long axis follows the towers, but the underside folds up much
    # more quickly under the public lookout than under the pool.
    north=clamp((t-148)/(END-148))
    south=clamp((-126-t)/5.65)
    depth=(8.22-6.01*north*north)*half(t)/19
    return park(t,(half(t)-inset)*sin(a),198.135-(depth-inset)*cos(a))

def lines(s,key,p,q,n,w,h):
    for i in range(n):
        beam(s,key,mix(p,q,(i+.004)/n),mix(p,q,(i+.996)/n),w,h)

def glassbarrier(s,pts,h=1.26,key="tinted",posts=1):
    for i,p in enumerate(pts):
        if i%posts==0 or i==len(pts)-1:
            box(s,"rail",p+vec(0,0,h/2),(.061,.061,h+.09),bevel=.009)
            box(s,"silver-edge",p+vec(0,0,.063),(.134,.139,.161),bevel=.012)
        if i==0:continue
        a,b=pts[i-1],p
        o=vec(0,0,h)
        beam(s,"frame",a,b,.088,.146)
        rail(s,"rail",a+o,b+o,.035)
        z=vec(0,0,.04)
        solid(s,key,[a+z,b+z,b+o-z,a+o-z])
        for k in (0.087,.914):
            c=mix(a,b,k)+vec(0,0,.134)
            box(s,"clip",c,(.056,.061,.132))
def ends():
    return ([-126-5.65*cos(i*pi/26) for i in range(13)]+circle(-126,156,158)+
            [156+NOSE*sin(i*pi/98) for i in range(1,50)])
def arc_face(s,key,t,u,a,b,h,z):
    # A strip in polar coordinates; offsets measured normal to the park axis.
    p=[park(t,a,h),park(u,a,h),park(u,b,h),park(t,b,h)]
    prismbar(s,key,p,h-z)
def count_strip(s,key,t,u,a,b,h,z,n):
    for j in range(n):arc_face(s,key,mix(t,u,j/n),mix(t,u,(j+1)/n),a,b,h,z)

def bearing_z(i,x,y):
    p=tower(i,x,y)
    ax=p.x+39
    ay=548-p.y
    t=R*atan2(ax,ay)
    d=R-hypot(ax,ay)-drift(t)
    return bowl(t,asin(d/half(t))).z

def atrium_height(t):
    return 58.8-.159*(t+127)
def lane(t,d,z):return arcpt(t,d,z)

def palm(seed):
    rand=[seed*17+3]
    s=skin()
    top=vec(sample(rand,-.19,.26),sample(rand,-.36,.36),4.053)
    pts=[vec(top.x*u,top.y*u*u,top.z*u) for u in circle(0,1,14)]
    taper(s,"coconut",pts,.157,.091,10)
    for j,p in enumerate(pts[:-1]):
        drum(s,"cambium",.164-.0044*j,0,.027,10,p)
    for k in range(14):
        a=k*2.399+seed
        width=sample(rand,1.538,2.31)
        up=.417+1.325*k/14
        sag=sample(rand,.257,.586)*k/14+1.027*(1-k/14)
        def rib(u):
            return top+rad(a,width*u,up*u*(2-u)-sag*u*u)
        taper(s,"vine",[rib(u) for u in circle(0,1,7)],.046,.009,5)
        for j in range(16):
            u=.145+j*.05163
            for b in (-1,1):
                p=rib(u)
                tip=rib(u+.176)+rad(a+pi*.5,.39*b*sin(pi*u)**.58,-.29)
                w=rad(a,.078,.042)
                m=mix(p,tip,.42)+vec(0,0,.143)
                key="foliage"+str(1+(k+seed+j//5)%4)
                solid(s,key,[p,m-w,tip,m])
                solid(s,key,[p,m,tip,m+w])
    for j in range(8):
        oval(s,"coconut",top+rad(j*2.4,.147,-.139+j*.019),(.108,.083,.153),7,4)
    return s

def sunbed(s):
    for x in (-.316,.316):
        beam(s,"redwood",vec(x,-.83,.17),vec(x,.97,.17),.077,.119)
        for y in (-.66,.84):
            box(s,"teak",(x,y,.098),(.087,.09,.203),bevel=.017)
    for y in circle(-.96,.956,11):
        box(s,"mat",(0,y,.215),(.772,.163,.044),bevel=.013)
    box(s,"fabric",(0,.341,.317),(.763,1.28,.167),bevel=.076)
    box(s,"fabric",(0,-.612,.419),(.76,.677,.166),bevel=.064,tilt=-.313)
    oval(s,"canvas",vec(0,-.765,.588),(.302,.144,.081),12,6)

def brolly(s,h):
    drum(s,"clip",.319,0,.086,14)
    drum(s,"rail",.034,0,h+.036,12)
    for j in range(8):
        a,b=j*pi/4,(j+1)*pi/4
        p=vec(0,0,h)
        w=rad(a,1.374,h-.332)
        u=rad(b,1.374,h-.332)
        v=mix(w,u,.5)-vec(0,0,.095)
        solid(s,"fabric",[p,w,v])
        solid(s,"fabric",[p,v,u])
        rail(s,"ivory",vec(0,0,h-.542),mix(p,w,.636),.014)
        rail(s,"rail",p,w,.014)
        for m,n in ((w,v),(v,u)):
            solid(s,"canvas",[m,n,n-vec(0,0,.092),m-vec(0,0,.092)])
    drum(s,"rail",.064,h,h+.108,12,bevel=.023)

# Assembly: towers
def towers(root):
    # Each upper pair of slabs has its own angle to the waterfront.
    paint("fin","93bbbc",.17,.135,.447)
    paint("tinted","99c2c3",.26,.14,.529)
    modules={}
    for i in range(3):
        parent=node("hotel-"+str(i+1),root,tower(i,0,0),radians((i-1)*10.945))
        for j,z in enumerate(LEVELS):
            if j==0:continue
            key=3 if j==54 or j==23 else (j+2*i)%3
            at=outer(i,False,0,z)
            factor=(extent(False,z)/55,1,.98 if j<49 else 1.08)
            if key not in modules:
                obj=finish(garden_storey(key),"garden-row",parent,at)
                obj.scale=factor
                modules[key]=obj
            else:repeat(modules[key],parent,at,0,factor)
        liftwall(i,parent)

# Assembly: south
def south(root):
    p=node("south-walls",root,tower(0,0,0),radians(-10.945))
    glass_elevation(0,p)
    cheeks(0,p)
    balconies(0,p)

# Assembly: middle
def middle(root):
    p=node("centre-walls",root,tower(1,0,0))
    glass_elevation(1,p)
    cheeks(1,p)
    balconies(1,p)

# Assembly: north
def north(root):
    p=node("north-walls",root,tower(2,0,0),radians(10.945))
    glass_elevation(2,p)
    cheeks(2,p)
    balconies(2,p)

# Assembly: hull
def hull(root):
    section=ends()
    s=skin()
    lattice=skin()
    # Edge-to-edge triangular aluminium cassettes over a dark, recessed bed.
    for i,(t,u) in enumerate(zip(section,section[1:])):
        tail=i==0
        tip=i==len(section)-2
        for j in range(24):
            a,b=-pi*.5+pi*j/24,-pi*.5+pi*(j+1)/24
            p,q,r,w=bowl(t,a),bowl(t,b),bowl(u,b),bowl(u,a)
            if tail:tris=[(p,r,w)]
            elif tip:tris=[(p,q,w)]
            elif (i+j)%2:tris=[(p,q,w),(w,q,r)]
            else:tris=[(p,q,r),(r,w,p)]
            for poly in tris:
                mid=sum(poly,vec(0,0))/3
                n=(poly[1]-poly[0]).cross(poly[2]-poly[0]).normalized()
                if n.length<.5:continue
                solid(s,"clip",[v-n*.036 for v in poly])
                faceplate=[mix(v,mid,.014) for v in poly]
                wallstrip(s,"shell" if (i*7+j*13)%13 else "cladding",faceplate,n*.047)
            if not tail and not tip:
                beam(lattice,"tongue",p,q,.022,.021)
                if j in (1,23) and i%2==0:
                    box(lattice,"rail",p,(.132,.143,.184),t/R,bevel=.017)
        for side in (-1,1):
            p,q=bowl(t,side*pi/2),bowl(u,side*pi/2)
            for z,y,key in ((198.135,198.5,"shell"),(198.52,199.012,"cladding"),
                            (199.025,199.324,"shell"),(199.34,199.515,"white")):
                a=vec(p.x,p.y,z)
                b=vec(q.x,q.y,z)
                d=vec(0,0,y-z)
                v=(b-a).cross(d).normalized()*(-side)
                wallstrip(s,key,[a,b,b+d,a+d][::(-side)],v*.096)
            for z in (198.5,199.014,199.33):
                beam(lattice,"tongue",vec(p.x,p.y,z),vec(q.x,q.y,z),.058,.033)
    finish(s,"aluminium-belly",root)
    finish(lattice,"skin-joints",root)
    s=skin()
    for i,(t,u) in enumerate(zip(section,section[1:])):
        plan=[rimpoint(t,-1,199.512),rimpoint(u,-1,199.512),rimpoint(u,1,199.512),rimpoint(t,1,199.512)]
        if i==0:plan=plan[:3]
        elif i==len(section)-2:plan=plan[:2]+plan[3:]
        prismbar(s,"redwood",plan,1.436)
        # The teak boards turn with the structure. A change of direction
        # marks the steel movement joint between successive spans.
        n=4 if u-t>1 else 2
        for k in range(n):
            v,m=mix(t,u,(k+.012)/n),mix(t,u,(k+.988)/n)
            if half(v)<.038 or half(m)<.038:continue
            for j in range(7):
                a=-.997+1.994*j/7+.00087
                b=-.997+1.994*(j+1)/7-.00087
                p=[rimpoint(v,a,199.556),rimpoint(m,a,199.556),
                   rimpoint(m,b,199.556),rimpoint(v,b,199.556)]
                prismbar(s,"deck"+str((j*7+k*5+i*4+k*j)%6),p,.058)
    finish(s,"promenade",root)
    s=skin()
    for side in (-1,1):
        pts=[rimpoint(t,side*.992,199.561) for t in section]
        glassbarrier(s,pts,1.204)
        for j in range(5,len(pts)-3,5):
            o=pts[j]
            box(s,"clip",o+vec(0,0,.177),(.328,.19,.153),section[j]/R,bevel=.027)
            box(s,"led",o+vec(0,0,.26),(.271,.176,.031),section[j]/R,bevel=.009)
    finish(s,"hull-guard",root)

# Assembly: pivots
def pivots(root):
    for i in range(3):
        p=node("bearing-"+str(i+1),root,tower(i,0,0),radians((i-1)*10.945))
        s=skin()
        # L-shaped concrete cap and glass pavilion beneath the SkyPark.
        plan=[(-32.783,-16.221),(23.272,-16.221),(23.272,.083),
              (32.764,.083),(32.764,16.49),(-32.783,16.49)]
        prism(s,"dust",plan,H-.18,H+.043)
        for x,y,w in ((-4.692,-13.282,52.86),(-.07,13.215,61.31)):
            side=-1 if y<0 else 1
            box(s,"casement",(x,0 if side<0 else 8,H+.803),(w,9 if side<0 else 7.31,1.458))
            box(s,"white",(x,y*.44,H+1.773),(w+.333,14.274,.259),bevel=.046)
            n=round(w/1.492)
            for j in range(n):
                t=x+w*((j+.5)/n-.5)
                box(s,"tinted",(t,y,H+.917),(w/n-.027,.044,1.846))
                box(s,"silver-edge",(t+w/n*.5,y,H+.921),(.078,.107,1.87))
                box(s,"rail",(t,y,H+1.757),(w/n,.107,.082))
            for k in (-1,1):
                end=x+w*k*.5
                for j in range(9):
                    box(s,"tinted",(end,y*(j+.5)/9,H+.911),(.069,abs(y)/9-.036,1.824))
                    box(s,"silver-edge",(end,y*j/9,H+.94),(.119,.052,1.872))
        finish(s,"glass-roof-lounge",p)
        s=skin()
        for n,x in enumerate((-30.6,-20.1,-9.62,.76,11.13,21.21,28.54)):
            for side in (-1,1):
                if n==6 and (side<0 or i==2):continue
                if n==5 and i==2:
                    # Last transverse bearing station is 66.5 m short of
                    # the tip, along the centre of the roof.
                    x=(R-6.27*side)*sin((END-SPAN)/R-radians(10.945))/cos((END-SPAN)/R-radians(10.945))-17.2
                attach=vec(x,side*6.27,H+.06)
                box(s,"silver-edge",attach+vec(0,0,.31),(1.532,2.048,.797),bevel=.12)
                for dy in (0,4.76):
                    y=side*(6.27+dy)
                    q=vec(x,y,bearing_z(i,x,y)+.184)
                    beam(s,"white",attach,q,.868,.894)
                    box(s,"tongue",q-vec(0,0,.342),(1.11,1.141,.48),bevel=.058)
                if n in (0,6) or (n==5 and i==2):
                    c=attach+vec(0,0,.17)
                    q=vec(x,side*2.34,bearing_z(i,x,side*2.34)+.138)
                    beam(s,"white",c,q,.721,.686)
                for j in (-1,1):
                    rod(s,"rail",attach+vec(.408*j,0,.1),attach+vec(.408*j,0,.817),.081)
        finish(s,"forked-piers",p)

# Assembly: hotels
def hotels(root):
    # The strip under the towers is continuous. The two freestanding
    # sections of the folded lobby wall descend at the same grade.
    s=skin()
    reveal=skin()
    def glasspoint(t,side,q,e=0):
        z=mix(BASE,atrium_height(t),q)
        y=8.6 if side==1 else -15.21+.048*(t+61)
        y+=side*(.035*z+e+.339*cos((t+49)*.574))
        return lane(t,y,z)
    for i,(start,end) in enumerate(((-72.5,-9.),(30.,96.))):
        for k in range(28):
            t=mix(start,end,k/28)
            u=mix(start,end,(k+1)/28)
            for side in (-1,1):
                A=glasspoint(t,side,0)
                B=glasspoint(u,side,0)
                C=glasspoint(u,side,1)
                D=glasspoint(t,side,1)
                n=(B-A).cross(D-A).normalized()*(-side)
                wallstrip(s,"casement",[A,B,C,D][::(-side)],.276*n)
                for j in range((19,12)[i]):
                    lo=(j+.01)/(19,12)[i]
                    hi=(j+.99)/(19,12)[i]
                    a,b,c,d=[v+.16*n for v in (mix(A,D,lo),mix(B,C,lo),mix(B,C,hi),mix(A,D,hi))]
                    wallstrip(s,"atrium" if (k*2+j)%7 else "low-e1",[a,b,c,d][::(-side)],.122*n)
                    beam(reveal,"rail",a,b,.152,.075)
                    if not j%2 and side==1:
                        beam(reveal,"silver-edge",a+n*.108,b+n*.108,.291,.097)
                beam(s,"edge",A+n*.168,D+n*.168,.14,.167,up=(1,0,0))
                if k%4==0:
                    beam(reveal,"shell",A+n*.303,D+n*.303,.53,.194,up=(1,0,0))
                    for v in circle(.075,.96,17):
                        a=mix(A,D,v)
                        rod(reveal,"clip",a,a+n*.468,.052,8)
                beam(s,"shell",D,C,.769,.487)
            pts=[glasspoint(t,-1,1),glasspoint(u,-1,1),glasspoint(u,1,1),glasspoint(t,1,1)]
            prismbar(s,"silver-edge",pts,.455)
            for j in range(10):
                a,b=(j+.074)/10,(j+.926)/10
                prismbar(s,"low-e5",[w+vec(0,0,.049) for w in (
                    mix(pts[0],pts[3],a),mix(pts[1],pts[2],a),mix(pts[1],pts[2],b),mix(pts[0],pts[3],b))],.085)
            beam(reveal,"white",pts[0],pts[3],.106,.206)
    finish(s,"sloping-atrium",root)
    finish(reveal,"atrium-frames",root)
    # The end walls close the narrow voids inside each tower pair.
    for i in range(3):
        parent=node("atrium-head",root,tower(i,0,0),radians((i-1)*10.945))
        s=skin()
        for side in (-1,1):
            def screen(z,u):
                x=-32.59 if side<0 else mix(pos(False,1,z),pos(True,1,z),u)-.187
                if side<0 and not i:x-=4.73*clamp(1-abs((z-51)/51))
                return vec(x,mix(interior(i,False,z)-.224,interior(i,True,z)+.268,u),z)
            heights=[BASE+.08]+circle(3.625,LEVELS[22],27)
            for j,(z,h) in enumerate(zip(heights,heights[1:])):
                n=max(1,round((interior(i,True,z)-interior(i,False,z))/1.811))
                for k in range(n):
                    a,b=k/n,(k+1)/n
                    p,q,r,v=screen(z,a),screen(z,b),screen(h,b),screen(h,a)
                    wallstrip(s,"atrium" if (j+k)%6 else "low-e5",[p,q,r,v][::side],vec(side*.069,0))
                    beam(s,"edge",p,v,.088,.073,up=(0,1,0))
                a,b=screen(z,0),screen(z,1)
                beam(s,"shell",a,b,.22,.102)
                if side<0 and not i and h<53:
                    beam(s,"tongue",a,b,.79,.281)
                    # Stepped black blades in the eastern third of the opening.
                    beam(s,"white",a-vec(1.044,0),mix(a,b,.313)-vec(1.044,0),3.894,.203)
                    beam(s,"grotto",a-vec(2.715,0),mix(a,b,.313)-vec(2.715,0),.552,.34)
            if side<0 and not i:
                for q in (0,1):
                    pts=[screen(z,q) for z in heights[:20]]
                    course(s,"ivory",pts,.83)
                    course(s,"silver-edge",[p-vec(.521,0) for p in pts],.169)
                for k in range(4):
                    a=screen(51,.684+.103*k)
                    b=screen(BASE,.684+.103*k)
                    rail(s,"shell",a-vec(.918,0),b-vec(1.1,0),.173)
                    for z in range(4,51,3):
                        p=screen(z,.684+.103*k)
                        rail(s,"rail",p,p-vec(1.187,0),.081)
                box(s,"ivory",(-37.03,-5.74,51.47),(11.38,15.489,1.932),bevel=.126)
                box(s,"canvas",(-37.12,-5.83,50.45),(11.546,15.52,.237),bevel=.076)
                box(s,"breeze",(-37.08,-5.94,50.26),(10.285,14.283,.332))
        finish(s,"end-gables",parent)
        if i==0:
            s=skin()
            # Shallow steel and glass porte-cochère.
            for j in range(22):
                y=-38.03+j*1.75
                p=vec(-32.691,y,10.04)
                q=vec(-49.95+2.41*(j/22),y,7.931)
                a,b=p+vec(0,1.75),q+vec(.11,1.75)
                beam(s,"ivory",p,q,.142,.252)
                beam(s,"clip",p-vec(0,0,.814),q,.123,.125)
                for k in range(9):
                    u,v=k/9,(k+1)/9
                    x,w=mix(p,q,u),mix(a,b,u)
                    beam(s,"rail",x,w,.143,.192)
                    rail(s,"shell",x,mix(p,q,v)-vec(0,0,.817*(1-v)),.06)
                    prismbar(s,"tinted",[x,w,mix(a,b,v),mix(p,q,v)],.079)
                beam(s,"frame",q,b,.231,.264)
                if j%5==1:
                    f=mix(p,q,.827)
                    rod(s,"shell",vec(f.x,f.y,BASE),f,.22,12)
                if j>1 and j<21:
                    box(s,"casement",(-32.97,y+1.01,2.284),(.201,1.682,4.071))
                    box(s,"rail",(-33.04,y+.149,2.381),(.219,.079,4.267))
                    box(s,"honey",(-33.144,y+1.01,4.343),(.423,1.674,.094))
                    rail(s,"chrome",vec(-33.147,y+.485,.91),vec(-33.147,y+.485,1.641),.039)
            finish(s,"drop-off",parent)
    # Curved wing on the far side of Tower 3.
    s=skin()
    for j in range(35):
        t=141+j*2.13
        u=t+2.13
        z=16.11
        prismbar(s,"slatted",[lane(t,-13,z-.34),lane(u,-13,z-.34),lane(u,6.1,z-.34),lane(t,6.1,z-.34)],z-.34-BASE)
        prismbar(s,"silver-edge",[lane(t,-13.64,z),lane(u,-13.64,z),lane(u,6.78,z),lane(t,6.78,z)],.59)
        for side in (-1,1):
            y=6.28 if side==1 else -13.18
            beam(s,"dust",lane(t,y,BASE),lane(t,y,z),.402,.368,up=(1,0,0))
            for k in range(5):
                a=lane(t,y,2.4+2.56*k)
                b=lane(u,y,2.4+2.56*k)
                beam(s,"rail",a,b,.288,.109)
                for m in range(4):
                    rail(s,"edge",a+vec(0,0,m*.483+.31),b+vec(0,0,m*.483+.31),.037)
        if j%4==0:
            p=lane(t+1.6,-3.5,z)
            box(s,"grey",p+vec(0,0,.184),(3.183,10.03,.542),t/R,bevel=.091)
            for d in (-6.831,-3.512,-.193):
                p=lane(t+1.6,d,z+.461)
                drum(s,"clip",1.224,-.026,.129,28,p)
                for n in range(3):ring(s,"silver-edge",.411+n*.316,.149,.023,24,5,p)
    t=141+35*2.13
    for j in range(7):
        a=lane(t,-13.04,1.525+j*2.182)
        b=lane(t,6.135,1.525+j*2.182)
        beam(s,"rail",a,b,.275,.083)
        for k in range(6):
            c=vec(0,0,.325*k-.612)
            beam(s,"clip",a+c,b+c,.124,.074)
    for j in range(10):
        d=-13+19*j/9
        beam(s,"frame",lane(t,d,BASE),lane(t,d,16.004),.364,.174,up=(1,0,0))
    finish(s,"north-wing",root)

# Assembly: street
def street(root):
    # Local slice of Hotel Drive and the glazed landing of the elevated walk.
    s=skin()
    bed=skin()
    def boundary(t):
        return -61+.211*max(0,min(176,t+98))-.174*max(0,-123-t)
    def coursepoint(t,a,z):
        return lane(t,boundary(t)+a*(34-boundary(t)),z)
    plaza=[]
    for j in range(161):
        t=-151+j*2.3
        u=t+2.3
        plaza.append((t,u))
        for a,b,h,d,key in ((0,1,.203,.203,"ash-grey"),(.013,.976,.242,.056,"paver"),
                            (.858,.987,.259,.041,"asphalt")):
            p=[coursepoint(t,a,h),coursepoint(u,a,h),coursepoint(u,b,h),coursepoint(t,b,h)]
            prismbar(bed,key,p,d)
        for k in range(8):
            y0=.013+k*.845/8
            y1=y0+.845/8
            p=[coursepoint(t+.009,y0+.00018,BASE),coursepoint(u-.009,y0+.00018,BASE),
               coursepoint(u-.009,y1-.00018,BASE),coursepoint(t+.009,y1-.00018,BASE)]
            prismbar(bed,"ash" if (j+3*k)%21 else "paver",p,.014)
        for y in (.858,.988):
            beam(s,"ochre",coursepoint(t,y,.271),coursepoint(u,y,.271),.123,.017)
        if not j%2:
            beam(s,"fabric",coursepoint(t,.925,.276),coursepoint(u,.925,.276),.14,.011)
        if 8<j<121 and not 43<=j<=52:
            for y in (.8,.051):
                a=coursepoint(t,y,.28)
                b=coursepoint(u,y,.28)
                beam(s,"pebble",a,b,2.354,.103)
                beam(s,"lawn",a+vec(0,0,.078),b+vec(0,0,.078),2.111,.114)
                if y>.5 and j%6==0:
                    p=coursepoint(t,.842,.243)
                    q=p+vec(0,0,7.933)
                    drum(s,"grey",.176,0,.873,12,p,.026)
                    rod(s,"rail",p,q,.092,9)
                    tip=lane(t,29.56,8.82)
                    rod(s,"rail",q,tip,.069)
                    box(s,"frame",tip,(.37,.986,.182),t/R,bevel=.052)
                    box(s,"led",tip-vec(0,0,.097),(.277,.71,.047),t/R)
    finish(bed,"hotel-drive",root)
    trees=[]
    for j,(t,u) in enumerate(plaza):
        if j%3!=1 or j<=8 or j>=121 or 43<=j<=52:continue
        for y in (.8,.051):
            p=coursepoint(t+1,y,.394)
            trees.append((*p,6.99+2.112*cos(j),j*.72,False))
    for i in range(9):
        p=lane(-146,-46+i*7.123,BASE)
        drum(s,"ash-grey",1.738,0,.51,20,p,.084)
        drum(s,"lawn",1.63,.47,.54,20,p)
        trees.append((p.x,p.y,.765,7.432+.66*sin(i),1.12*i,False))
    grove(root,trees)
    finish(s,"avenue",root)
    s=skin()
    p=node("walkway",root,lane(-40.45,0,0),-40.45/R)
    for n,(a,b) in enumerate(((-48,-11.1),(7,33))):
        rect(s,"precast",-5.4,a,13.476,5.4,b,14.822,b=.092)
        rect(s,"paver",-5.417,a,14.809,5.417,b,14.934)
        for d in (-4.997,4.997):
            rect(s,"pebble",d-.487,a,14.869,d+.487,b,15.445,b=.084)
            rect(s,"spruce",d-.412,a,15.392,d+.412,b,15.529)
            glassbarrier(s,[vec(d,y,15.08) for y in circle(a,b,int((b-a)/1.32))],1.17)
        for d in (-3.396,3.396):
            for y in ((-37,-24.45) if not n else (12.835,22)):
                drum(s,"ivory",.713,BASE,13.658,24,vec(d,y))
                box(s,"shell",(d,y,13.2),(1.653,2.34,.677),bevel=.131)
    for side in (-1,1):
        y=-17.3 if side<0 else 10.24
        box(s,"grotto",(0,y,16.91),(9.274,2.562,4.899))
        box(s,"shell",(0,y,19.579),(10.991,4.376,.468),bevel=.04)
        for k in range(6):
            x=(k-2.5)*1.375
            b=y+side*1.338
            box(s,"balustrade",(x,b,16.882),(1.321,.124,3.921))
            box(s,"frame",(x-.689,b,16.882),(.074,.189,3.945))
            rail(s,"steel",vec(x+.446,b+side*.143,15.709),vec(x+.446,b+side*.143,16.643),.031)
            box(s,"honey",(x,b,18.934),(1.317,.167,.083))
        for d in (-4.22,4.22):
            box(s,"white",(d,b,17.151),(.452,.592,4.641))
    grove(p,[(d,y,15.466,3.928+.775*cos(y),y,True) for d in (-4.939,4.939)
             for a,b in ((-46,-16),(12,31)) for y in circle(a,b,int((b-a)/1.968))],3)
    finish(s,"garden-crossing",p)

# Assembly: swim
def swim(root):
    # Integrate along the water rectangle centre, including the changing
    # radial offset. The length of the overflow lip itself is different.
    start=-63.61
    lo,hi=start,start+160
    for j in range(22):
        stop=.5*(lo+hi)
        # derivative of park(t,12.82,z); drift is linear in this range
        path=sum(hypot((R-drift(t)-12.82)/R,.012) for t in circle(start,stop,128)[1:])
        if path*(stop-start)/128>POOL: hi=stop
        else: lo=stop
    s=skin()
    count_strip(s,"pool",start,stop,8.37,17.27,199.972,199.461,109)
    for key,a,b,z in (("splash",17.272,17.339,200.027),("ivory",17.34,17.536,199.792),
                      ("tile",8.079,8.483,200.076),("pebble",7.92,8.075,200.039)):
        count_strip(s,key,start,stop,a,b,z,199.41,164)
    for z in (199.641,199.765,199.93):
        pts=[park(t,17.318,z) for t in circle(start,stop,117)]
        course(s,"turquoise",pts,.052)
    for t in (start,stop):
        count_strip(s,"sand",t-.071,t+.071,7.94,17.346,200.093,199.466,1)
    finish(s,"pool-vessel",root)
    s=skin()
    # Sub-centimetric waves are geometric; their normals survive glTF export.
    for i,j in ((start,-18.93),(-18.93,40.61),(40.61,stop)):
        n=round((j-i)*4.28)
        rows=[]
        for t in circle(i,j,n):
            row=[]
            for d in circle(8.46,17.29,48):
                h=.011*sin(4*t+1.56*d)+.012*cos(7.31*d-1.801*t)+.006*sin(9.51*t-6*d)
                row.append(park(t,d,ZPOOL+h))
            rows.append(row)
        loft(s,"turquoise",rows[::-1],closed=False)
    finish(s,"ripples",root)
    # Shelves emerge from the water. Timber bridges divide the swim zones.
    s=skin()
    b=skin()
    chaise=skin()
    sunbed(chaise)
    umbrella=skin()
    brolly(umbrella,2.404)
    lounge=finish(chaise,"lounger",root,park(-61.02,3.021,200.171),-61.02/R)
    parasol=finish(umbrella,"parasols",root,park(-59.22,1.74,200.277),-59.22/R)
    samples={}
    for idx,(a,b0,n) in enumerate(((start,-18.93,5),(-18.93,40.61,7),(40.61,stop,6))):
        count_strip(s,"teak",a,b0,-2.1,8.185,200.145,199.491,32)
        count_strip(s,"cherry",a,b0,-2.071,1.937,200.255,200.131,31)
        for t in circle(a+.06,b0-.06,int((b0-a)*1.99)):
            beam(s,"coir" if int(t*2)%5 else "mat",park(t,1.976,200.138),park(t,7.912,200.138),.482,.065)
            beam(s,"coir" if int(t*2)%7 else "redwood",park(t,-2.031,200.235),park(t,1.918,200.235),.482,.084)
        for i,t in enumerate(circle(a+2.53,b0-2.485,n*2)):
            if i%2:
                count_strip(s,"tile",t-1.874,t+1.875,7.996,10.087,200.074,199.726,5)
                count_strip(s,"sand",t-.913,t+.913,6.973,8.038,200.306,200.139,3)
                tree=park(t,7.49,200.221)
                seed=(i+idx)%4
                scale=.834+.056*seed
                if seed not in samples:
                    sample_palm=finish(palm(79+seed*12),"sky-palm",root,tree,.779*t)
                    sample_palm.scale=(scale,scale,scale)
                    samples[seed]=sample_palm
                else:repeat(samples[seed],root,tree,.779*t,scale)
                for v in (-1.31,-.441,.441,1.31):
                    repeat(lounge,root,park(t+v,9.013,200.07),t/R,.906)
                if not (idx==0 and i==1):
                    repeat(parasol,root,park(t,1.251,200.273),t/R,.956)
            elif i not in (0,n*2):
                for j in (-1.63,-.661,.661,1.63):
                    repeat(lounge,root,park(t+j,3.185,200.167),t/R)
                    repeat(lounge,root,park(t+j,.55,200.275),t/R,.97)
            if i%4==0:
                for l in (-1,1):
                    pts=[park(t+l*.383,d,z) for d,z in ((7.382,200.128),(7.382,200.919),
                         (7.581,201.133),(8.022,201.133),(8.389,200.857),(8.954,199.818))]
                    tube(b,"chrome",pts,.042,9)
                for m in range(4):
                    p=park(t,8.013+m*.264,200.23-m*.109)
                    box(s,"shell",p,(.751,.276,.079),t/R,bevel=.026)
    for t in (start+1.64,-18.93,40.61,stop-1.64):
        for side in (-1,1):
            a=t+1.963*side
            beam(s,"shell",park(a,-2.1,200.151),park(a,17.105,200.123),.119,.286)
            rail(s,"rail",park(a,-2.1,200.31),park(a,17.105,200.282),.024)
        count_strip(s,"tile",t-1.956,t+1.956,-2.12,17.08,200.292,199.671,4)
        for j in range(17):
            beam(s,"paver",park(t-1.875,6.17+.593*j,200.284),park(t+1.875,6.17+.593*j,200.284),.572,.046)
        for j in (-1,1):
            for n in range(3):
                repeat(lounge,root,park(t+j*1.208,9.245+n*2.895,200.305),t/R-pi*.5*j)
    finish(s,"pool-terraces",root)
    finish(b,"pool-ladders",root)

# Assembly: kitchens
def kitchens(root):
    s=skin()
    # Single storey club below the arrays at Tower 2.
    a,b=-16.4,42.11
    count_strip(s,"shell",a-2,b+2,-16.998,-4.286,200.394,199.36,48)
    for y in (-14.48,-5.292):
        for j in range(37):
            t=mix(a,b,j/37)
            u=mix(a,b,(j+1)/37)
            beam(s,"apartment",park(t,y,201.761),park(u,y,201.761),.291,2.831)
            beam(s,"silver-edge",park(t,y,200.367),park(t,y,203.316),.137,.107,up=(1,0,0))
            for z in (200.662,202.612):
                beam(s,"rail",park(t,y,z),park(u,y,z),.323,.089)
            if j%4==0:
                for d in (-16.152,-4.039):
                    rod(s,"white",park(t,d,200.286),park(t,d,203.452),.158,10)
    for t in (a,b):
        beam(s,"tinted",park(t,-14.47,201.791),park(t,-5.291,201.791),.36,2.901)
        for y in circle(-14.64,-5.31,7):
            rod(s,"frame",park(t,y,200.381),park(t,y,203.386),.056)
    for t in circle(a,b,35):
        beam(s,"sand",park(t,-16.433,203.209),park(t,-3.541,203.209),.119,.26)
    count_strip(s,"white",a-1.26,b+1.73,-16.574,-3.434,203.519,203.219,48)
    count_strip(s,"shell",a-1.17,b+1.64,-16.451,-3.559,203.567,203.471,48)
    for j in range(4):
        start=-15.613+14.88*j
        end=start+12.03
        for l in range(12):
            t=mix(start,end,l/12)
            u=t+.96
            for k in range(6):
                d=-14.924+1.692*k
                arc_face(s,"pv",t,u,d,d+1.659,203.708,203.579)
                beam(s,"veil",park(t,d,203.712),park(u,d,203.712),.033,.029)
                for m in range(1,5):
                    z=t+m*.192
                    beam(s,"veil",park(z,d,203.711),park(z,d+1.656,203.711),.007,.013)
        if j<3:
            for k in range(3):
                t=end+1.39
                p=park(t,-12.184+2.3*k,203.533)
                box(s,"ash",p+vec(0,0,.259),(1.92,2.121,.543),t/R,bevel=.066)
                drum(s,"slatted",.737,.529,.591,18,p)
                ring(s,"frame",.648,.602,.036,20,6,p)
    finish(s,"clubhouse",root)
    # Stacked oval roofs, raised skylights, perimeter dining terraces.
    def line(x0,x1,r):
        return [vec(x1+r*cos(u),r*sin(u)) for u in circle(-pi/2,pi/2,29)]+[
                vec(x0+r*cos(u),r*sin(u)) for u in circle(pi/2,1.5*pi,29)]
    def deck(s,key,pts,z,h):
        prismbar(s,key,[p+vec(0,0,z) for p in pts],h)
    def edgeglass(s,pts,z,h):
        for p,q in zip(pts,pts[1:]+pts[:1]):
            n=ceil((q-p).length/1.384)
            for j in range(n):
                a=mix(p,q,j/n)
                b=mix(p,q,(j+1)/n)
                offset=vec(0,0,z+h/2)
                beam(s,"apartment" if j%9 else "warm-glass",a+offset,b+offset,.118,h)
                beam(s,"rail",a+vec(0,0,z),a+vec(0,0,z+h),.094,.094,up=(1,0,0))
                beam(s,"edge",a+vec(0,0,z+h*.768),b+vec(0,0,z+h*.768),.162,.076)
    dining=skin()
    drum(dining,"chrome",.083,0,.757,10)
    drum(dining,"clip",.331,0,.057,16)
    drum(dining,"canvas",.637,.72,.826,22,bevel=.031)
    for i in range(4):
        a=i*pi*.5
        p=rad(a,.951)
        box(dining,"teak",p+vec(0,0,.423),(.446,.492,.111),a,bevel=.051)
        box(dining,"fabric",p+vec(0,0,.476),(.418,.468,.081),a,bevel=.033)
        box(dining,"mat",p+rad(a,.218,.714),(.081,.462,.421),a,bevel=.032)
        for d in (-.176,.176):
            q=p+rad(a+pi/2,d)
            rail(dining,"rail",q,q+vec(0,0,.432),.031)
        drum(dining,"fabric",.118,.828,.848,12,rad(a,.418))
    tables=None
    for index,t in enumerate((-97.52,133.91)):
        p=node("rooftop-restaurant",root,park(t,1.862,0),t/R)
        s=skin()
        l,r=(-17.71,12.76) if index==0 else (-21.64,25.43)
        deck(s,"teak",line(l-1.663,r+2.668,13.677),200.12,.62)
        deck(s,"mat",line(l-1.407,r+2.421,13.569),200.186,.112)
        edgeglass(s,line(l,r,8.314),200.126,2.839)
        outline=line(l-.223,r+.313,9.642)
        deck(s,"white",outline,203.216,.318)
        deck(s,"tile",line(l,r,9.364),203.276,.104)
        for j,(a,b) in enumerate(zip(outline,outline[1:]+outline[:1])):
            beam(s,"shell",a+vec(0,0,203.24),b+vec(0,0,203.24),.166,.214)
            n=ceil((b-a).length/1.003)
            for k in range(n):
                f=mix(a,b,k/n)
                g=vec(max(l,min(r,f.x)),0)
                beam(s,"silver-edge",f+vec(0,0,203.299),g+vec(0,0,203.299),.044,.052)
                if not (k+j)%4:
                    v=mix(f,g,.053)
                    rod(s,"ivory",v+vec(0,0,200.105),v+vec(0,0,203.191),.095,8)
        edgeglass(s,line(l+2.22,r-3.288,5.513),203.146,.647)
        deck(s,"ceramic-white",line(l+1.389,r-2.844,6.375),203.971,.29)
        deck(s,"cladding",line(l+1.499,r-2.953,6.201),204.005,.15)
        finish(s,"oval-canopy",p)
        for x in circle(l,r,9 if index==0 else 14):
            for y in (-11.437,11.537):
                if tables is None:tables=finish(dining,"dining",p,(x,y,200.182))
                else:repeat(tables,p,(x,y,200.182))
        for x0,sign in ((l,-1),(r,1)):
            for a in circle(-1.274,1.274,9):
                repeat(tables,p,(x0+11.48*sign*cos(a),11.489*sin(a),200.182),sign*a)
        s=skin()
        x0=(10.424,-2.757)[index]
        y0=3.111
        # Screened lift head above the two public venues. Highest fixed
        # point at the aluminium coping. Roof gratings sit just below it.
        box(s,"silver-edge",(x0,y0,204.989),(17.318,10.311,3.48),bevel=.049)
        box(s,"clip",(x0,y0,TOP-.224),(17.552,10.516,.166),bevel=.033)
        for side in (-1,1):
            box(s,"shell",(x0,y0+side*5.128,TOP-.127),(17.557,.292,.254),bevel=.029)
            box(s,"shell",(x0+side*8.646,y0,TOP-.126),(.274,10.219,.252),bevel=.024)
        for d in (-1,1):
            for j in range(35):
                x=x0-8.647+.494*j
                y=y0+d*5.163
                box(s,"cladding",(x+.249,y,205.121),(.476,.084,3.063))
            for j in range(21):
                x=x0+d*8.669
                y=y0-4.914+.492*j
                box(s,"shell",(x,y,205.108),(.092,.476,3.117))
            for j in range(26):
                y=y0-4.461+.344*j
                box(s,"grey",(x0+d*4.106,y,206.874),(7.72,.239,.047))
        finish(s,"roof-houses",p)

# Assembly: decks
def decks(root):
    s=skin()
    trees=[]
    for m,(a,b) in enumerate(((-69.388,-18.611),(43.362,97.917))):
        # Park-side path, sharply defined planting frames, shaded spas.
        count_strip(s,"sand",a,b,-17.816,-2.02,200.132,199.432,47)
        count_strip(s,"lawn",a+.377,b-.741,-16.9,-5.387,200.304,200.114,48)
        for j in range(9):
            d=-4.966+j*.339
            count_strip(s,"deck"+str(j%6),a,b,d,d+.328,200.171,200.093,50)
        n=round((b-a)/5.823)
        for i,t in enumerate(circle(a+2.781,b-2.89,n)):
            if i%4==1:
                count_strip(s,"mat",t-1.37,t+1.37,-16.833,-4.945,200.377,200.129,4)
                for j in range(4):
                    p=park(t,-4.792+j*.349,200.311-j*.047)
                    box(s,"cherry",p,(2.742,.344,.099),t/R)
                continue
            for j,d in enumerate((-7.851,-13.38)):
                if (i+j)%5==0 and j==1:
                    p=park(t,d,200.269)
                    drum(s,"teak",2.698,0,.381,38,p,.053)
                    drum(s,"splash",2.375,.37,.498,42,p)
                    ring(s,"tile",2.512,.475,.157,48,9,p)
                    for k in range(5):
                        v=p+rad(k*1.257,2.36)
                        rail(s,"rail",v+vec(0,0,.31),v+vec(0,0,.944),.046)
                    continue
                p=park(t+1.03*sin(t+j),d,200.27)
                drum(s,"hedge",2.223,.002,.323,16,p,.124)
                trees.append((*p,4.311+1.051*sin(t+j),t+2.399*j,False))
                for k in range(15):
                    a0=k*2.4
                    u=p+rad(a0,1.836,.295)
                    oval(s,"foliage"+str((k+i)%6),u,(.452,.417,.356),7,4,.15)
        pts=[park(t,-17.136,200.126) for t in circle(a,b,54)]
        glassbarrier(s,pts,1.072,"tinted",2)
    for a,b,d in ((-122,-69,-14.132),(98.03,134.472,-14.351),(-120,-69,15.862),(-19.34,44.173,-17.614),
                  (92.886,154.881,16.141),(135.274,157.319,-13.895)):
        for t in circle(a,b,round((b-a)/4.015)):
            p=park(t,d,199.537)
            drum(s,"paver",1.284,0,.84,18,p,.091)
            drum(s,"scoria",1.181,.719,.891,18,p)
            trees.append((p.x,p.y,200.357,2.639+.743*sin(t),t*.388,True))
    # Paths around the roof houses link the lounge and the boardwalk.
    for a,b in ((-70.604,-63.118),(90.392,103.709)):
        count_strip(s,"teak",a,b,-5.842,16.996,200.157,199.451,15)
    p=park(95.4,11.769,200.124)
    drum(s,"sand",3.863,.013,.424,56,p,.058)
    drum(s,"turquoise",3.471,.351,.58,64,p)
    ring(s,"tile",3.651,.603,.198,64,10,p)
    for a in circle(0,1.86*pi,14):
        drum(s,"splash",.292,.579,.612,12,p+rad(a,2.522))
    for t,d in ((-73.118,14.86),(-68.052,-.712),(97.661,-3.322)):
        for j in range(4):
            v=park(t,d+.362*j,200.126-.145*j)
            box(s,"tile",v,(3.272,.382,.172),t/R)
    for y in circle(-10,11,7):
        p=park(-127.99,y,199.52)
        drum(s,"pebble",1.298,0,.764,16,p,.069)
        trees.append((p.x,p.y,200.239,2.886+.463*sin(y),y,True))
    grove(root,trees)
    finish(s,"sky-gardens",root)
    s=skin()
    # Lower and upper viewing platforms and a fan of shallow risers.
    def archpoint(a,d,h):
        return park(165+18.417*d*cos(a),d*12.215*sin(a),h)
    for j in range(52):
        a,b=mix(-pi/2,pi/2,j/52),mix(-pi/2,pi/2,(j+1)/52)
        for k in range(8):
            p,q=1+.0281*k,1+.0281*(k+1)
            h=200.69-.138*k
            prismbar(s,"deck"+str((k+j//16)%6),[archpoint(a,p,h),archpoint(a,q,h),
                       archpoint(b,q,h),archpoint(b,p,h)],h-199.467)
            beam(s,"ivory",archpoint(a,q,h),archpoint(b,q,h),.046,.035)
    pts=[archpoint(a,1.005,200.683) for a in circle(-pi/2,pi/2,52)]
    prismbar(s,"mat",pts,1.26)
    for j in range(1,32):
        d=mix(.14,.998,j/31)
        path=[archpoint(a,d,200.695) for a in circle(-pi/2,pi/2,38)]
        course(s,"teak",path,.034)
    for a,b in ((-pi/2,-1.293),(-1.054,-.246),(.246,1.054),(1.293,pi/2)):
        glassbarrier(s,[archpoint(u,1,200.703) for u in circle(a,b,int((b-a)*13))],1.227)
        for u in (a,b):
            p,q=archpoint(u,1,201.793),archpoint(u,1.265,200.571)
            rail(s,"chrome",p,q,.049)
            for w in (0,.5,1):
                f=mix(p,q,w)
                rail(s,"chrome",f,f-vec(0,0,1.176),.046)
    for j in range(3):
        a=(j-1)*.62
        p=archpoint(a,1.492,199.499)
        drum(s,"rail",.104,0,5.509,12,p)
        drum(s,"clip",.289,0,.257,18,p,.041)
        ring(s,"steel",1.435,3.66,.083,48,8,p)
        ring(s,"led",1.431,3.599,.04,48,6,p)
        for k in range(4):
            q=p+rad(k*pi/2,1.422,3.68)
            rail(s,"rail",q,p+vec(0,0,5.423),.026)
            rail(s,"rail",q,p+vec(0,0,3.15),.034)
    finish(s,"lookout",root)
