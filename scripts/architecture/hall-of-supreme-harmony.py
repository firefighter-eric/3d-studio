"""Hall of Supreme Harmony, Beijing. Qing configuration. South is -Y.
All dimensions in metres. The common three-hall podium is cropped after
the first court. Documentation, dimensions, photographs and views in JSON.
"""
Z=8.13
TOP=7.24
LEVELS=(0,4.06,5.65,TOP)
STEPS=(23,9,9)
TREAD=.406
BAY=(4.235,9.785,15.335,20.885,26.445,30.065)
X=tuple(-v for v in reversed(BAY))+BAY
Y=(-16.675,-13.055,-5.59,5.59,13.055,16.675)
# Front of the projecting terrace, half width, east/west return, back,
# centre link half width. Stairs descend towards the south forecourt.
COURT=((50.858,43.108,64.5,31.9,32.6),(47.204,39.454,60,28.6,28.2),(43.55,35.8,55.8,25.2,24.1))
PORT=14.18
WALK=4.05
UP=Vector((0,0,1))
# Horizontal radii, hip inset, elevation at eave, rise to upper edge.
ROOFS=((33.94,20.55,7.495,16.38,2.87),(30.38,16.99,16.99,21.93,9.86))

def point(x,y,z=0):return Vector((x,y,z))
def pos(a,r,z=0):return point(sin(a)*r,-cos(a)*r,z)
def mix(p,q,u):return p+(q-p)*u
def angle(d):return atan2(d.y,d.x)
def clamp(v):return min(1,max(0,v))
def smooth(v):
    v=clamp(v)
    return v*v*(3-2*v)
def places(a,b,n):
    return [(i+.5)*(b-a)/n+a for i in range(n)]
def corners(w,d,z=0):
    return [point(i*w,j*d,z) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
def square(s,key,rows,center=origin):
    x,y,b=center
    loft(s,key,[[(x+p.x,y+p.y,z+b) for p in corners(w/2,d/2)] for w,d,z in rows],smooth=False,caps=True)

def trim(s,key,p,q,r,n=8):
    tube(s,key,[p,q],r,n)
def trace(s,key,ps,r,n=7,m=5):
    tube(s,key,curve(ps,m),r,n)
def roll(s,key,at,az,width,height,r,n=16):
    x,y,z=at
    tube(s,key,[(x+u*cos(az),y+u*sin(az),z+height*sin(a)) for a in circle(0,tau,n) for u in (width*cos(a),)],r,6,False)

def stamp(store,g,k,s,part,at=origin,az=0,scale=1):
    if k not in store:
        obj=finish(s,part,g,at,az)
        obj.scale=(scale,)*3 if isinstance(scale,(int,float)) else scale
        store[k]=obj
        return obj
    return repeat(store[k],g,at,az,scale,part)

def palette():
    for i,c in enumerate(("bf7c38","d18d42","d99545","bf7c34","cb853a","d38e44")):
        paint("saffron"+str(i),c,.14,.26)
    for i,c in enumerate(("beb5a3","d2c9b8","d3cab9","dcd4c1","c3bbaa","d7cfbf")):
        paint("marble"+str(i),c,.015,.61)
    for i,c in enumerate(("777672","81827f","87857e","84837f","777874","797c78")):
        paint("block"+str(i),c,.01,.79)
    for k,c,m,r,l in [
        ("stone","e2dcce",.05,.55,0),("river","9e9785",.01,.67,0),
        ("bronze","443a2d",.73,.43,0),("patina","485445",.61,.44,0),
        ("verdigris","567568",.48,.46,0),("pale","8f8a6b",.47,.47,0),
        ("redwood","a82720",.09,.32,.015),("vermilion","b44031",.025,.68,0),
        ("lacquer","88231f",.12,.33,.043),("oxblood","641c1c",.14,.39,.023),
        ("cloud","307e76",.07,.49,.061),("turquoise","4fa897",.08,.42,.074),
        ("azure","193a6c",.13,.41,.068),("cobalt","112e91",.13,.36,.07),
        ("green","164c44",.07,.52,.056),("teal","19363c",.1,.45,.04),
        ("indigo","112538",.08,.49,.038),("yellow","e4b452",.49,.34,.117),
        ("gilding","f3c874",.65,.32,.175),("gold","c58c33",.69,.31,.139),
        ("amber","c58532",.12,.27,0),("honey","ebb057",.13,.26,0),
        ("ochre","703318",.15,.41,0),("night","31201e",.06,.55,.03),
        ("silk","a79574",.015,.61,.045),("brick","393935",.08,.29,.045),
        ("scroll","e9d5a6",.25,.41,.07),("moss","68756b",.24,.69,0),
        ("claret","881e20",.035,.72,.06),("jade","396458",.32,.39,.11)]:
        paint(k,c,m,r,light=l)

def tiers(i):
    f,w,x,b,l=COURT[i]
    y=(-28.4,-23.75,-20)[i]
    return [point(u,v) for u,v in [(-w,-f),(w,-f),(w,y),(x,y),(x,b),(l,b),
        (l,37),(-l,37),(-l,b),(-x,b),(-x,y),(-w,y)]]

def sides(xs,ys):
    return [(xs,ys[-1],0),(ys,xs[-1],pi/2),(xs,ys[-1],pi),(ys,xs[-1],-pi/2)]

def world(u,r,z,az):
    return point(u*cos(az)+r*sin(az),u*sin(az)-r*cos(az),z)

def roof(i,u,d):
    # u runs parallel to the eave, d uphill. Same law on adjoining faces
    # gives a continuous corner upturn, including the curved hidden bed.
    x,y,l,b,h=ROOFS[i]
    t=clamp(d/l)
    rise=(.322*t+.447*t*t+.231*t*t*t) if i else (.61*t+.39*t*t)
    return b+h*rise+(1.024 if i else .935)*clamp(1-(u-.847*d)/6.12)**2.23*(1-t)**1.72

# Assembly: podia
def podia(root):
    palette()
    g=node("three-sumeru-terraces",root)
    seed=[279]
    for j in range(3):
        s=skin()
        ringpath=tiers(j)
        a,h=LEVELS[j:j+2]
        zy=h-a
        cover=[(u.x,u.y) for u in ringpath]
        prism(s,"river",cover,a,h-.035)
        for k,p in enumerate(ringpath):
            other=ringpath[(k+1)%len(ringpath)]
            az=angle(other-p)
            outside=pos(az,1)
            lng=(other-p).length
            # Masonry is laid in staggered courses. The belly mouldings
            # project in shallow successive steps on the head and foot.
            for i,(z,t,d,e) in enumerate([(0,.066,.15,.13),(.066,.104,.11,.075),(.104,.13,.078,.045),
                (.13,.376,.037,.037),(.376,.617,.037,.037),(.617,.647,.056,.067),
                (.647,.687,.067,.146),(.687,.744,.14,.09),(.744,.786,.08,.08),
                (.786,.818,.09,.152),(.818,.851,.163,.145),(.851,.88,.126,.14),(.88,1,.155,.154)]):
                row=round(lng/(1.88 if j==0 else 1.74))+i%3
                gap=lng/row
                for f in range(row):
                    col="marble"+str(int(sample(seed,0,6)))
                    first=f*gap+.004-(.02 if not f and k!=6 else 0)
                    last=(f+1)*gap-.004+(.02 if f==row-1 and k!=6 else 0)
                    start,end=mix(p,other,first/lng),mix(p,other,last/lng)
                    loft(s,col,[[b+outside*u+UP*(a+v*zy) for b,u in ((start,-.075),(start,r),(end,r),(end,-.075))]
                        for v,r in ((z,d),(t,e))],smooth=False,caps=True)
        # Leave a recessed joint between the large slabs and run a different
        # paving bond down the imperial way. Only exposed portions are cut.
        w=COURT[j][2]
        f=-COURT[j][0]
        shelf=ringpath[2].y
        ystop=37
        nxt=tiers(j+1) if j<2 else None
        def xrange_at(v):
            return COURT[j][1] if v<shelf else w if v<COURT[j][3] else COURT[j][4]
        def lane(v0,v1):
            target=xrange_at((v0+v1)/2)
            for sign in [-1,1]:
                for x1,x2,st in [(0,1.1,1.1),(1.1,1.7,.6),(1.7,target,.857)]:
                    n=round((x2-x1)/st)
                    if n<1:continue
                    dx=(x2-x1)/n
                    for k in range(n):
                        mid=(k+.5)*dx+x1
                        if j==2 and mid<31 and -18.3<v0 and v1<18.3:continue
                        if nxt and v0>nxt[0].y:
                            W=COURT[j+1][4] if v0>=nxt[4].y else (COURT[j+1][1] if v0<nxt[2].y else COURT[j+1][2])
                            if mid+dx<W:continue
                        key=("marble" if mid<1.7 else "block")+str(int(sample(seed,0,6)))
                        box(s,key,(sign*mid,(v0+v1)/2,h-.026),(dx-.011,v1-v0-.009,.052))
        for v0,v1 in [(f,shelf),(shelf,COURT[j][3]),(COURT[j][3],ystop)]:
            n=round((v1-v0)/.575)
            vs=circle(v0,v1,n)
            for a0,a1 in zip(vs,vs[1:]):lane(a0,a1)
        finish(s,"sumeru-"+str(j+1),g)
    s=skin()
    # The gallery is carried on a distinct 63.93 by 37.17 m hall dais.
    square(s,"marble3",[(63.93,37.17,TOP),(63.93,37.17,TOP+.124),(63.7,36.94,TOP+.17),
        (63.66,36.9,7.82),(63.78,37.02,7.9),(63.93,37.17,7.97),(63.93,37.17,Z-.046)])
    for side in range(4):
        w,d=(63.93,37.17) if side%2==0 else (37.17,63.93)
        for x in places(-w/2,w/2,round(w/1.43)):
            box(s,"river",world(x,d/2-.119,7.53,side*pi/2),(.014,.023,.46),side*pi/2)
    # Kiln-black "gold" paving indoors, light border on the gallery.
    for y in places(-18.585,18.585,57):
        for x in places(-31.965,31.965,99):
            key="brick" if abs(x)<26.4 and abs(y)<13.05 else "marble"+str(int(sample(seed,0,6)))
            box(s,key,(x,y,Z-.03),(63.93/99-.005,37.17/57-.005,.06))
    finish(s,"tai-ming",g)

# Assembly: parapets
def parapets(root):
    palette()
    g=node("balustrades",root)
    post,drip,panel=skin(),skin(),skin()
    square(post,"stone",[(.34,.34,0),(.34,.34,.123),(.284,.284,.142),(.284,.284,1.025),
        (.271,.271,1.065),(.298,.298,1.087),(.297,.297,1.157)])
    turn(post,"marble3",[(.131,1.153),(.159,1.19),(.163,1.432),(.149,1.5),(.094,1.559),(0,1.595)],14)
    ring(post,"stone",.157,1.217,.014,14,5)
    trace(post,"stone",[radial(u*3.27*tau,.16-.09*u**8,1.242+.301*u) for u in circle(0,1,25)],.027,5,1)
    for side in (0,pi/2,pi,pi*1.5):
        a=pos(side,.165,1.38)
        roll(post,"stone",a,side,.085,.093,.017,9)
        oval(post,"marble3",a,(.044,.044,.044),6,4)
        for i in (-1,1):
            beam(post,"marble3",world(.112*i,.143,.18,side),world(.112*i,.143,1.006,side),.012)
    # The water outlets extend through the top fascia at post centres.
    # Rebated jaw, curled brow, eye, horn and round bore, 280 mm wide.
    loft(drip,"marble2",[[point(x*r,y,z+t) for x,t in [(-1,0),(-.97,-.124),(-.63,-.152),
        (.63,-.152),(.97,-.124),(1,0),(.93,.071),(-.93,.071)][::-1]]
        for y,z,r in [(-1.047,-.123,.137),(-.91,-.165,.135),(-.72,-.178,.14),(-.37,-.099,.139),(-.04,-.082,.14)]],
        smooth=False,caps=True)
    oval(drip,"stone",(0,-1.011,-.113),(.146,.123,.115),9,6)
    trim(drip,"reveal",(0,-1.041,-.137),(0,-1.149,-.137),.043,10)
    roll(drip,"stone",(0,-1.136,-.137),0,.059,.054,.021,10)
    for i in [-1,1]:
        oval(drip,"stone",(i*.088,-.847,-.108),(.084,.124,.091),8,5)
        oval(drip,"marble0",(i*.146,-.894,-.089),(.035,.043,.033),7,5)
        trace(drip,"marble3",[(i*.12,y,z) for y,z in [(-.988,-.126),(-.93,-.056),(-.843,-.035),(-.711,-.097),(-.612,-.079),(-.59,-.042)]],.028,5,2)
        for q in range(3):
            tube(drip,"stone",[(i*.139,-.808+.1*q,-.23+.02*q),(i*.146,-.712+.1*q,-.14+.02*q),(i*.125,-.59+.1*q,-.113+.02*q)],.025,5)
    # A pierced panel spans one module. Scale only tangentially.
    for z,h,w,d in [(.065,.13,1,.28),(.36,.485,.98,.135),(.622,.059,1,.214),(.93,.134,1,.217),
                    (1.017,.07,1,.247),(.131,.058,1,.192)]:
        box(panel,"marble3",(0,0,z),(w,d,h))
    for side in [-1,1]:
        box(panel,"stone",(0,side*.069,.387),(.68,.017,.343),bevel=.008)
        for z in [.22,.554]:
            box(panel,"marble4",(0,side*.08,z),(.682,.012,.014))
    for x in [-.325,0,.325]:
        square(panel,"stone",[(.135,.145,.644),(.114,.125,.681),(.079,.094,.716),(.08,.104,.8),(.156,.146,.854),(.155,.163,.873)],(x,0,0))
        box(panel,"stone",(x,0,.753),(.124,.15,.061))
    library={}
    for i in range(3):
        xy=tiers(i)
        h=LEVELS[i+1]
        for j,p in enumerate(xy):
            if j==6:continue
            q=xy[(j+1)%len(xy)]
            az=angle(q-p)
            vector=(q-p).normalized()
            d=(q-p).length
            ends=[(0,d)]
            if j==0:
                w=COURT[i][1]
                ends=[(0,w-PORT-2.9),(w-PORT+2.9,w-WALK),(w+WALK,w+PORT-2.9),(w+PORT+2.9,d)]
            if j in (1,11):
                m=abs(p.y+35.6)
                ends=[(0,m-2.15),(m+2.15,d)]
            for a,b in ends:
                n=max(1,round((b-a)/1.922))
                step=(b-a)/n
                for k in range(n+1):
                    loc=p+vector*(a+step*k)+UP*h-pos(az,.198)
                    if a+step*k<.01:loc+=vector*.198
                    if a+step*k>d-.01:loc-=vector*.198
                    if k<n or b<d-.01 or j==5:
                        stamp(library,g,"post",post,"wangzhu",loc,az)
                        stamp(library,g,"drain",drip,"chi-outlet",loc,az)
                    if k<n:
                        stamp(library,g,"slab",panel,"marble-railing",p+vector*(a+step*(k+.5))+UP*h-pos(az,.198),az,(step-.19,1,1))

# Assembly: steps
def steps(root):
    palette()
    g=node("imperial-approach",root)
    rail=skin()
    for z,width,depth in [(0,.22,.21),(.645,.18,.18),(.93,.142,.198),(1.016,.068,.227)]:
        box(rail,"marble2",(0,0,z+.02),(1,depth,width))
    box(rail,"stone",(0,0,.37),(1,.137,.492))
    for u in (-.317,0,.317):
        square(rail,"stone",[(.159,.166,.662),(.062,.11,.767),(.15,.171,.893)],(u,0,0))
    post=skin()
    box(post,"marble2",(0,0,.541),(.302,.302,1.256),bevel=.021)
    turn(post,"stone",[(.122,1.153),(.163,1.177),(.154,1.48),(.098,1.55),(0,1.583)],14)
    for z in [1.229,1.319,1.409]:
        ring(post,"marble3",.16,z,.022,14,5)
    seed=[426]
    def flight(t,w,run,lo,hi,n,mode):
        s=skin()
        dy=run/n
        dz=(hi-lo)/n
        for side in ([-1,1] if mode=="ramp" else [0]):
            for k in range(n):
                x=.5*(1.88+w)*side
                dw=w-1.88 if side else w*2
                key="marble"+str(int(sample(seed,0,6)))
                rect(s,key,x-dw/2,k*dy-run,lo,x+dw/2,(k+1)*dy-run+.004,lo+dz*(k+1))
                box(s,"stone",(x,k*dy-run+.016,lo+dz*(k+1)-.023),(dw,.062,.046),bevel=.01)
        slope=atan2(hi-lo,run)
        mid=(lo+hi)/2
        if mode=="ramp":
            box(s,"marble4",(0,-run/2,mid+.117),(3.78,hypot(run,hi-lo),.15),tilt=slope)
            for x in [-1.874,-1.551,1.551,1.874]:
                box(s,"marble3",(x,-run/2,mid+.183),(.065,hypot(run,hi-lo),.105),tilt=slope)
            art=skin()
            # Framed cloud-scroll flanks and serpentine dragons in high relief.
            for x in [-1,1]:
                trace(art,"stone",[(x*(1.716+.089*sin(a*2*pi)),a*.703,.011) for a in circle(0,run/.703,107)],.033,6,2)
            for row in range(5):
                sg=(-1)**row
                c=(row+.5)*run/5
                u=[(sg*(1.292*cos(1.69*pi*t+.438)),c+(t-.5)*3+.333*sin(5*t*pi),.061) for t in circle(0,1,44)]
                taper(art,"marble2",u,.045,.146,10)
                tube(art,"stone",[(x,y,z+.112) for x,y,z in u],.037,6)
                x,y,z=u[-1]
                oval(art,"marble3",(x,y,z),(.226,.198,.181),12,7)
                for sign in (-1,1):
                    trace(art,"stone",[(x+sign*.079,y,z),(x+sign*.213,y-.294,z+.13),(x+sign*.267,y-.083,z+.114),(x+sign*.21,y-.078,z+.081)],.024,6,4)
                for k in [9,15,24,31]:
                    x,y,z=u[k]
                    j=.335*(-1)**k
                    trace(art,"marble3",[(x,y,z),(x-j,y-.127,z),(x-.8*j,y-.27,z),(x-1.5*j,y-.39,z)],.056,7,3)
            for col in range(5):
                for v in range(15):
                    x=(col-2)*.579+sample(seed,-.106,.106)
                    y=(v+.5+sample(seed,-.24,.24))*run/15
                    tube(art,"marble3",[(x+.17*a*cos(8*a),y+.153*a*sin(8*a),.032) for a in circle(.23,1.3,18)],.034,6)
            obj=finish(art,"carved-cloud-ramp",t,(0,-run-.09,lo+.223))
            obj.rotation_euler.x=slope
            obj.scale.y=1/cos(slope)
        for side in [-1,1]:
            x=side*w
            loft(s,"marble2",[[(x-.206,v,lo),(x-.206,v,b),(x+.206,v,b),(x+.206,v,lo)] for v,b in
                ((-run,lo+.207),(0,hi+.207))],smooth=False,caps=True)
            beam(s,"stone",(x,-run,lo+.21),(x,0,hi+.21),.491,.126)
            m=max(1,round(run/1.945))
            for k in range(m):
                y=(k+.5)*run/m-run
                at=point(x,y,hi+.247+(hi-lo)*y/run)
                # Rake all portions of a panel but leave posts vertical.
                panel=skin()
                panel["v"]=[point(x+p[1],y-p[0]*run/m,at.z+p[2]-p[0]*(hi-lo)/m) for p in rail["v"]]
                for key in ("keys","smooth","slots","f"):panel[key]=rail[key]
                finish(panel,"raking-parapet",t)
                stamp(lib,t,"post",post,"stair-post",(x,y-run/(2*m),at.z-(hi-lo)/(2*m)))
        finish(s,"limestone-flight",t)
    lib={}
    run=sum(STEPS)*TREAD
    flight(node("ramp-flight",g,(0,-COURT[2][0],0)),WALK,run,0,TOP,41,"ramp")
    for sign in [-1,1]:
        flight(node("court-flight",g,(sign*PORT,-COURT[2][0],0)),2.9,run,0,TOP,41,"stair")
        flight(node("side-flight",g,(sign*COURT[2][1],-35.6,0),sign*pi/2),2.15,run,0,TOP,41,"stair")
    s=skin()
    for r in [1,-1]:
        for x,w in [(-7.14,3.312),(0,6.822),(7.14,3.312)]:
            for i in range(5):
                box(s,"marble2",(x,r*(18.585+.195+i*.39),TOP+.089*(5-i)),(w,.396,.178*(5-i)),bevel=.013)
            for side in (-1,1):
                p=x+side*w/2
                beam(s,"marble3",(p,r*20.535,TOP+.185),(p,r*18.56,Z+.103),.288,.268)
    finish(s,"hall-steps",g)

# Assembly: structure
def structure(root):
    palette()
    g=node("eleven-by-five",root,at=(0,0,Z))
    lib={}
    red=skin()
    purple=skin()
    gilt=skin()
    for s,key,h,r in [(red,"redwood",6.56,.442),(purple,"lacquer",11.87,.493),(gilt,"gold",11.87,.5)]:
        turn(s,"marble1",[(r*1.3,.004),(r*1.298,.064),(r*1.24,.084),(r*1.21,.145),(r*1.18,.167),
            (r*1.19,.203),(r*.99,.24)],36)
        turn(s,"night",[(r*.995,.189),(r,.231),(r,.295)],36)
        drum(s,key,r,.287,h,48,bevel=.012)
        for z in [.336,h-.046]:
            ring(s,"yellow" if s is gilt else "oxblood",r,z,.014,40,6)
        for i in [0,1,2]:
            band(s,["teal","cloud","gold"][i],r+.003,h-.244+.057*i,.057,40)
    # Six columns carry original coiling dragons. Model raised bodies,
    # backs, whiskers, antlers, fins, scales and clouds on the gilded ground.
    def curl(a,h,r=.521):
        return pos(a,r,h)
    for j in range(2):
        offset=j*pi
        def helix(v,k=0,dr=0):
            return curl(v*7.55+offset+.28*sin(v*7.55)+k,.64+10.88*v+.206*sin(8*pi*v),.507+dr)
        taper(gilt,"gilding",[helix(v) for v in circle(0,1,153)],.038,.091,9)
        for sign in [-1,1]:
            tube(gilt,"yellow",[helix(v,sign*(.06+.068*v),.039+.014*sin(v*400)) for v in circle(.012,1,204)],.017,6)
        for i in range(69):
            u=(i+.5)/69
            tube(gilt,"gold",[helix(u+.0024*cos(q),.151*sin(q),.068+.035*u) for q in circle(-pi/2,pi/2,5)],.012,5)
        for j0 in range(6):
            u=.12+.151*j0
            side=(-1)**j0
            leg=[helix(u-.012*t+.007*cos(t*7),side*t*.87,.021) for t in circle(.09,1,13)]
            taper(gilt,"yellow",leg,.046,.022,7)
            for w in [-1,0,1]:
                taper(gilt,"gilding",[leg[-1],helix(u-.003+w*.005,side*.97,.043),helix(u-.007+w*.009,side*1.11,.02)],.018,.004,5)
        v=.855
        a=7.55*v+offset+.28*sin(v*7.55)
        h=helix(v).z
        oval(gilt,"yellow",curl(a,h,.525),(.141,.166,.242),13,9)
        for k in (-1,1):
            oval(gilt,"gilding",curl(a+.139*k,h+.104,.636),(.061,.059,.053),9,6)
            trace(gilt,"yellow",[curl(a+.199*k,h+.011),curl(a+.311*k,h+.316),curl(a+.52*k,h+.359),curl(a+.61*k,h+.54)],.033)
            trace(gilt,"gilding",[curl(a,h-.21,.602),curl(a+.44*k,h-.132),curl(a+.606*k,h-.432),curl(a+.88*k,h-.54)],.014)
    for i in range(38):
        a=i*2.4
        z=.61+i*.284
        tube(gilt,"yellow",[curl(a+.29*sin(q)*q/9,z+.179*cos(q)*q/9) for q in circle(.7,10,16)],.016,6)
    for ix,x in enumerate(X):
        for iy,y in enumerate(Y):
            if ix in [0,11] or iy in [0,5]:s,name=red,"eave-column"
            elif ix in [5,6] and iy in [2,3,4]:s,name=gilt,"dragon-column"
            else:s,name=purple,"gold-line-column"
            stamp(lib,g,name,s,name,(x,y,0))
    # Enclosed east and west bays, backing walls and north facade.
    s=skin()
    for sign in (-1,1):
        for p,q in [(sign*30.065,.71),(sign*26.445,.44)]:
            for key,bot,top,b in [("block2",0,.815,q+.21),("marble4",.815,.924,q+.23),
                    ("vermilion",.924,6.35 if q>.6 else 11.659,q)]:
                y0,y1=-13.055,13.055 if top>10 else 16.675
                box(s,key,(p,(y0+y1)*.5,(bot+top)/2),(b,y1-y0,top-bot))
        box(s,"vermilion",(sign*28.255,13.055,3.154),(3.62,.475,6.176))
        box(s,"vermilion",(sign*16.712,16.675,3.111),(26.489,.677,6.2))
        box(s,"block2",(sign*16.63,17.015,.425),(26.677,.291,.85))
        box(s,"vermilion",(sign*15.071,13.055,5.915),(22.74,.495,11.796))
        for x in [26.45,30.066]:
            box(s,"marble4",(sign*x,14.739,.387),(.913,3.72,.775))
    finish(s,"lime-and-vermilion-walls",g)
    s=skin()
    # Tie timbers and secondary columns, with cloud-block caps.
    for i in [1,2,3,4]:
        y=Y[i]
        for j in range(1,10):
            x1,x2=X[j:j+2]
            for z,k,h in [(10.02,"teal",.66),(10.453,"cloud",.144),(10.695,"indigo",.333),(10.967,"yellow",.074)]:
                box(s,k,((x1+x2)/2,y,z),(x2-x1,.592,h))
    for x in X[1:-1]:
        for i in range(1,4):
            y1,y2=Y[i:i+2]
            for z,key in [(10.055,"teal"),(10.376,"gold"),(10.586,"green")]:
                box(s,key,(x,(y1+y2)*.5,z),(.56,y2-y1,.083 if key=="gold" else .448))
        for y in [-5.59,5.59]:
            for z,k,w,d in [(9.334,"lacquer",1.056,.775),(9.558,"cloud",1.38,1.165),(9.792,"green",1.916,1.496)]:
                box(s,k,(x,y,z),(w,d,.226),bevel=.027)
        for z in [11.55,14.24,17.59,20.34]:
            if (z>=17 and abs(x)>15.4) or (z>12 and abs(x)>20.89):continue
            wid={11.55:12.72,14.24:10.12,17.59:4.17,20.34:1.58}[z]
            box(s,"night",(x,0,z),(.546,2*wid,.637))
            for sign in [-1,1]:
                y=sign*wid*.56
                if z<20 and (z>15 or abs(x)<15.4):
                    box(s,"oxblood",(x,y,z+1.513),(.498,.508,3.034))
    finish(s,"stacked-beams",g)

# Assembly: screens
def screens(root):
    palette()
    g=node("south-doors",root,(0,0,Z))
    lib={}
    # One decorated leaf in local coordinates. The tilted hexagonal network
    # is clipped at the rebates so the ornaments never run onto the stiles.
    def leaf(fixed=False):
        s=skin()
        z0,z1=1.902,4.162
        for x in (-.455,.455):
            box(s,"redwood",(x,0,2.305),(.09,.125,4.431),bevel=.009)
        for z,h in [(.174,.173),(1.298,.178),(1.812,.198),(4.257,.197),(4.477,.125)]:
            box(s,"lacquer",(0,0,z),(.852,.124,h),bevel=.008)
            for sign in [-1,1]:
                for x in [-.327,-.221,.221,.327]:
                    oval(s,"gold",(x,.067*sign,z),(.032,.021,.042),8,5)
            box(s,"yellow",(0,-.064,z-h*.48),(.793,.01,.013))
        for bot,top in [(.254,1.219),(1.39,1.714),(4.326,4.436)]:
            mid=(bot+top)/2
            box(s,"lacquer",(0,0,mid),(.821,.057,top-bot))
            for k in [-1,1]:
                box(s,"gold",(k*.383,-.047,mid),(.025,.035,top-bot))
                box(s,"gold",(0,-.049,mid+k*(top-bot)*.441),(.769,.035,.026))
            if top<4:
                for j in [-1,1]:
                    trace(s,"yellow",[(j*.339,-.041,mid),(j*.26,-.041,mid+.24*(top-bot)),
                        (j*.123,-.041,mid),(j*.234,-.042,mid-.133*(top-bot)),(j*.238,-.043,mid)],.015)
        for r in [.291,.324]:
            roll(s,"gold",(0,-.043,.751),0,r,r,.012,26)
        # A circular medallion and corner leaf scrolls on the sill panel.
        tube(s,"gilding",[(.17*cos(a),-.058,.746+.204*sin(a*1.53)) for a in circle(.1,1.98*pi,28)],.027)
        for x in (-1,1):
            for v in [-1,1]:
                trace(s,"gold",[(x*.102,-.051,.751+.355*v),(x*.314,-.051,.751+.371*v),
                    (x*.241,-.057,.751+.283*v),(x*.328,-.054,.751+.124*v)],.016)
        if fixed:box(s,"night",(0,.036,(z0+z1)*.5),(.846,.033,z1-z0))
        w=.408
        for x in [-w,w]:
            box(s,"gold",(x,-.021,(z0+z1)/2),(.026,.054,z1-z0))
        def clip(a,b):
            x,y=a
            dx,dy=b[0]-x,b[1]-y
            lo,hi=0,1
            for n,u,t,v in [(x,dx,-w,w),(y,dy,z0,z1)]:
                if abs(u)<.00001:
                    if n<t or n>v:return
                else:
                    p,q=(t-n)/u,(v-n)/u
                    lo=max(lo,min(p,q))
                    hi=min(hi,max(p,q))
            if hi-lo>.025:
                beam(s,"redwood",(x+dx*lo,-.011,y+dy*lo),(x+dx*hi,-.011,y+dy*hi),.017,.028,up=(0,1,0))
        # Three interlocked lozenges per module with a pierced rosette.
        for i in range(-1,6):
            for j in range(14):
                x=(i-2.5)*.164+.082*(j%2)
                v=z0+j*.182
                for dx in [-.082,.082]:
                    clip((x,v),(x+dx,v+.182))
                if -w+.007<x<w-.007 and z0+.01<v<z1-.01:
                    for a in (0,pi/3,2*pi/3):
                        p,q=.043*cos(a),.051*sin(a)
                        clip((x-p,v-q),(x+p,v+q))
                    oval(s,"yellow",(x,-.031,v),(.023,.013,.024),6,3)
        box(s,"bronze",(.426,-.071,1.656),(.121,.048,.266),bevel=.019)
        roll(s,"yellow",(.429,-.129,1.61),0,.064,.081,.012,17)
        return s
    door=leaf()
    sash=leaf(True)
    frame=skin()
    for i in range(11):
        l,r=X[i]+.384,X[i+1]-.384
        count=6 if i==5 else 2 if i in [0,10] else 4
        u=(r-l)/count
        box(frame,"lacquer",((l+r)/2,-13.066,4.638),(r-l+.288,.441,.231))
        box(frame,"marble4",((l+r)/2,-13.055,.052),(r-l,.403,.116))
        fixed=i in (0,1,9,10)
        for k,x in enumerate(places(l,r,count)):
            a=0
            y=-13.055
            if i==5 and k in [2,3]:
                sign=1 if k==2 else -1
                a=sign*1.431
                x=x+sign*u*(cos(a)-1)*.5
                y+=u*sin(abs(a))/2
            stamp(lib,g,"window" if fixed else "door",sash if fixed else door,
                "lattice-light" if fixed else "gilded-leaf",(x,y,0),a,(u-.007,1,1))
        if fixed:
            for z,k,h in [(1.45,"yellow",.072),(1.558,"green",.148),(1.672,"redwood",.162)]:
                box(frame,k,((l+r)/2,-13.198,z),(r-l,.241,h),bevel=.012)
        for j in [-1,1]:
            x=(l+r)*.5+j*.391*(r-l)
            beam(frame,"oxblood",(x,-13.229,4.64),(x+j*.113*(r-l),-13.21,4.087),.137,.226)
    for az,r in [(0,13.055),(pi,13.055),(pi,16.675)]:
        box(frame,"oxblood",world(0,r,5.488,az),(60.126 if az==0 else 52.96,.346,1.509),az)
        for z,k,h in [(4.802,"gold",.093),(4.957,"green",.184),(5.162,"teal",.158),
                      (5.465,"cloud",.403),(5.732,"turquoise",.091),(6.07,"green",.482)]:
            box(frame,k,world(0,r+.237,z,az),(52.91,.126,h),az)
    for x in places(-3.511,3.511,6):
        stamp(lib,g,"back",sash,"north-screen",(x,16.665,0),pi,(1.167,1,1))
        stamp(lib,g,"back",sash,"north-screen",(x,13.055,0),pi,(1.167,1,1))
    finish(frame,"pierced-architraves",g)

# Assembly: caifang
def caifang(root):
    palette()
    g=node("polychrome-timber",root)
    # Olive-green lintel, alternating blue and green ground with raised
    # gilded borders. The dragon/pearl and scroll motifs remain geometry.
    def runner(top):
        s=skin()
        dy=.338
        col="azure" if top else "green"
        alt="green" if top else "azure"
        box(s,col,(0,0,0),(5.55,.644,.636))
        for v in [-1,1]:
            for z,d,h,k in [(.293,.688,.058,"cloud"),(.253,.679,.021,"yellow"),(.344,.693,.041,"indigo")]:
                box(s,k,(0,0,v*z),(5.55,d,h))
        for x in [-1,1]:
            for z in [-1,1]:
                for u,k in [(0,"turquoise"),(.05,"yellow"),(.093,"indigo")]:
                    line=[(x*(.86+u),-dy,z*.249),(x*(1.047+u),-dy,z*.124),(x*(1.056+u),-dy,z*.089),
                          (x*(1.158+u),-dy,z*.087),(x*(1.234+u),-dy,0)]
                    tube(s,k,line,.017,6)
            for v in [.2,.18,.158]:
                roll(s,alt if v==.2 else "yellow" if v==.18 else col,(x*1.744,-dy,.001),0,v*2.114,v,.014,20)
            tube(s,"yellow",[(x*(1.757+a*.034*sin(a)),-.354,a*.015*cos(a)) for a in circle(.1,9.2,23)],.012,6)
            for side in [-1,1]:
                trace(s,"yellow",[(x*.06,-dy,.052*side),(x*.244,-dy,.13*side),
                    (x*.35,-dy,.029*side),(x*.516,-dy,.139*side),(x*.743,-dy,.121*side),
                    (x*.921,-dy,.015*side),(x*.856,-dy,-.046*side)],.021,6,3)
                trace(s,"yellow",[(x*2.459,-dy,side*.21),(x*2.113,-dy,side*.178),
                    (x*2.17,-dy,side*.04),(x*2.367,-dy,side*.121),(x*2.233,-dy,side*.161)],.014,6,3)
            for n in range(4):
                oval(s,"gold",(x*(.256+n*.149),-.349,.021*cos(n*pi)),(.056,.029,.058),7,4)
            for u in (2.508,2.597):
                box(s,"gold",(x*u,-dy,0),(.031,.024,.512))
        roll(s,"yellow",(0,-.345,0),0,.092,.089,.018,16)
        oval(s,"gilding",(0,-.36,0),(.058,.027,.057),9,6)
        return s
    lib={}
    pane=[runner(False),runner(True)]
    for tier,z in ((0,14.324),(1,19.81)):
        s=skin()
        xs=X[1:-1] if tier else X
        ys=Y[1:-1] if tier else Y
        for grid,r,az in sides(xs,ys):
            n=len(grid)-1
            w=2*grid[-1]
            for l,h in zip(grid,grid[1:]):
                for j,v in enumerate([z-.61,z]):
                    stamp(lib,g,j,pane[j],"dragon-frieze",world((l+h)*.5,r,v,az),az,((h-l)/5.55,1,.59 if not j else 1))
            for dz,d,h,k in [(-1.05,.726,.185,"teal"),(-.912,.678,.131,"cloud"),(-.835,.692,.025,"yellow"),
                (-.406,.737,.121,"indigo"),(-.339,.709,.055,"turquoise"),(.427,.76,.16,"green"),(.529,.443,.09,"yellow")]:
                box(s,k,world(0,r,z+dz,az),(w+.456,d,h),az)
            if tier:
                for u in grid:
                    for h,k,v in [(0,"teal",.659),(.3,"cloud",.056),(-.3,"cloud",.055),(-.486,"green",.281)]:
                        box(s,k,world(u,r+.384,z+h,az),(.575,.274,v),az)
                    roll(s,"yellow",world(u,r+.521,z,az),az,.197,.214,.02,16)
                    for m in range(8):
                        a=m*pi/4
                        oval(s,"gold",world(u+.121*cos(a),r+.528,z+.122*sin(a),az),(.044,.044,.044),8,5)
            if not tier:
                for u in grid:
                    for sign in [-1,1]:
                        if u*sign>=grid[-1]-.001:continue
                        a=world(u,r+.124,z-1.799,az)
                        b=world(u+1.246*sign,r+.124,z-1.123,az)
                        beam(s,"lacquer",a,b,.16,.191)
                        trace(s,"cloud",[world(u+sign*m,r+.214,z-v,az) for m,v in
                            [(.365,1.657),(.539,1.434),(.692,1.377),(.811,1.301),(.741,1.257),(.711,1.284)]],.04)
            else:
                box(s,"teal",world(0,r-.064,19.51,az),(w+.225,.424,3.316),az)
            for i in range(n):
                mid=(grid[i]+grid[i+1])/2
                b=grid[i+1]-grid[i]
                tube(s,"lacquer",[world(mid+k*b/2,r+1.644,z+1.004,az) for k in [-1,1]],.104,12)
        finish(s,"double-lintels",g)
    # Painted rafter tails above the lintel are closed by the soffit.
    for i in [0,1]:
        s=skin()
        xs,ys=(X[1:-1],Y[1:-1]) if i else (X,Y)
        z=21.746 if i else 16.135
        for grid,r,a in sides(xs,ys):
            w=grid[-1]+1.337
            for h,k in [(-.002,"azure"),(.143,"cloud"),(.293,"oxblood")]:
                box(s,k,world(0,r+.025,z+h,a),(2*w,2.876,.147),a)
            for u in places(-w,w,round(w/.637)):
                box(s,"teal",world(u,r+.158,z-.133,a),(.147,2.311,.134),a)
        finish(s,"eave-coffers",g)
    # Interior architraves face the entrance.
    for a in [0,pi]:
        for v in [-5.59,5.59,13.055]:
            for x1,x2 in zip(X[1:-2],X[2:-1]):
                stamp(lib,g,1,pane[1],"interior-frieze",point((x1+x2)*.5,v,Z+10.029),a,
                    ((x2-x1)/5.55,1.1,1.01))

# Assembly: bracketing
def bracketing(root):
    palette()
    g=node("dougong",root)
    lib={}
    # The seven and nine cai sets have three and four progressive throws
    # either side of the central axis respectively. Model the sloped ang
    # separately from the horizontal gong. Cap-plates alternate in section.
    def unit(n):
        s=skin()
        h=(.955 if n==3 else 1.13)/(n+1)
        def dou(x,y,z,r):
            square(s,"green",[(r*.69,r*.69,0),(r,r,.053),(r,.95*r,.104)],(x,y,z))
            box(s,"yellow",(x,y,z+.091),(r+.001,r+.001,.014))
        def bow(x,y,z,w,th,k):
            beam(s,k,(x-w*.306,y,z),(x+w*.306,y,z),th,.088)
            for sign in (-1,1):
                a=point(x+sign*.292*w,y,z)
                b=point(x+sign*.457*w,y,z+.068)
                beam(s,k,a,b,th,.09)
                box(s,"turquoise",(x+sign*w*.442,y,z+.079),(.129,th,.082))
                dou(x+sign*.416*w,y,z+.1,.114)
        dou(0,0,0,.323)
        for i in range(n+1):
            z=.128+i*h
            d=.291*i
            bow(0,-d,z,.699 if i>0 else .527,.124,"azure" if i%2 else "cloud")
            if i and i<n:
                bow(0,d,z,.547,.127,"green")
            if i==n:break
            box(s,"cloud",(0,0,z),(.113,2*d+.679,.125))
            for sign in [-1,1]:
                y=sign*(d+.269)
                if i:
                    a=point(0,sign*.023,z+.054)
                    b=point(0,y+sign*.213,z-.096)
                    beam(s,"azure",a,b,.147,.109)
                    box(s,"turquoise",(0,b.y,b.z),(.155,.097,.127),tilt=-sign*.139)
                    box(s,"yellow",(0,b.y+sign*.049,b.z),(.081,.024,.062))
                dou(0,y,z+.081,.174)
        return s
    for i in (0,1):
        s=unit(3+i)
        xs,ys=(X[1:-1],Y[1:-1]) if i else (X,Y)
        z=20.376 if i else 14.891
        p=skin()
        for grid,r,a in sides(xs,ys):
            w=grid[-1]
            for v,b in zip(grid,grid[1:]):
                n=9 if v==-4.235 else round((b-v)/.93)
                for j in range(n):
                    u=v+j*(b-v)/n
                    corner=j==0 and v==-w
                    az=a-pi*.25 if corner else a
                    name=("nine" if i else "seven")+"-cai"
                    stamp(lib,g,i,s,name,world(u,r,z,a),az,(1,1.35 if corner else 1,1))
                    if corner:
                        stamp(lib,g,i,s,name,world(u,r,z,a),a)
                        stamp(lib,g,i,s,name,world(u,r,z,a),a-pi/2)
            for j,(dr,h) in enumerate(((.33,.492),(.641,.713),(.956,.956),(1.26,1.109))):
                if j==3 and not i:continue
                box(p,"teal",world(0,r+dr,z+h,a),(2*w+2*dr,.184,.101),a)
                box(p,"yellow",world(0,r+dr+.097,z+h,a),(2*w+2*dr,.015,.018),a)
        finish(p,"eave-purlins",g)

# Assembly: yellow_tiles
def yellow_tiles(root):
    palette()
    seed=[274]
    g=node("double-hipped-roof",root)
    lib={}
    tip=skin()
    # Barrel tile with a wa-dang end disc, raised design and lower drip.
    trim(tip,"amber",(0,.113,.046),(0,-.027,.046),.103,20)
    trim(tip,"ochre",(0,-.027,.046),(0,-.038,.046),.078,19)
    roll(tip,"honey",(0,-.036,.046),0,.094,.094,.009,20)
    tube(tip,"honey",[(.039*cos(a),-.041,.044+.046*sin(1.45*a)) for a in circle(-.312,6.147,20)],.008,5)
    for xx in (-1,1):
        trace(tip,"honey",[(xx*x,-.042,z) for x,z in [(.017,.061),(.006,.087),(.031,.094),(.04,.076)]],.005,5,3)
    oval(tip,"amber",(0,.149,.141),(.037,.049,.052),8,5)
    drip=skin()
    loft(drip,"amber",[[point(u,t,v) for u,v in [(-.127,-.006),(-.071,.015),(.071,.015),(.127,-.006),
        (.102,-.065),(.056,-.079),(0,-.113),(-.058,-.081),(-.1,-.065)]] for t in (-.034,.106)],smooth=False,caps=True)
    tube(drip,"honey",[(x,-.037,z) for x,z in [(-.115,-.008),(-.089,-.053),(0,-.103),(.089,-.053),(.115,-.008)]],.012,6)
    roll(drip,"ochre",(0,-.036,-.04),0,.051,.026,.008,11)
    for i,(x,y,run,base,h) in enumerate(ROOFS):
        for j,(w,d) in enumerate(((x,y),(y,x))):
            facegroup=node("roof-face",g,az=j*pi/2)
            s=skin()
            wood=skin()
            n=round(2*w/.326)
            pitch=2*w/n
            # The hip bed is continuous. Work on iso-height rectangular
            # contours so the diagonal edges are shared with the end faces.
            for dz,key in [(-.317,"night"),(-.039,"ochre")]:
                rows=[]
                for a in circle(0,run-.002,44):
                    row=[(v,-d+a,roof(i,w-abs(v),a)+dz) for v in circle(-w+a,w-a,80)]
                    rows.append(row if dz>-.1 else row[::-1])
                loft(wood,key,rows,False)
            for u in [(m/n-.5)*w*2 for m in range(n)]:
                q=min(w-.001,u+pitch)
                def elev(t,v):return roof(i,w-abs(t),v)
                z=elev(u,0)
                for key,top,bot,y0 in [("oxblood",.012,-.194,.013),("teal",-.194,-.385,.035),("green",-.385,-.438,.043)]:
                    loft(wood,key,[[point(k,-d+t,elev(k,0)+v) for t,v in [(y0,bot),(.222,bot),(.222,top),(y0,top)]]
                        for k in [u,q]],smooth=False,caps=True)
                for sign in [-1,1]:
                    line=[]
                    for du,dz in [(-.075,-.077),(-.075,.07),(.068,.07),(.068,-.021),(.01,-.021),(.01,.021)]:
                        tx=(u+q)/2+sign*du
                        line.append((tx,-d+.028,elev(tx,0)-.283+sign*dz))
                    tube(wood,"yellow",line,.009,4)
                if u>-w+.06:
                    stamp(lib,facegroup,"seal",tip,"wa-dang",(u,-d,z))
                stamp(lib,facegroup,"apron",drip,"drip-tile",((u+q)/2,-d-.016,elev((u+q)/2,0)))
                mid=(u+q)/2
                depth=min(run,w-abs(mid))
                # The pan has a shallow concave trough and a raised lip
                # which disappears under the adjacent barrel tiles.
                for cover in [0,1]:
                    at=u if cover else mid
                    if cover and u<-w+.099:continue
                    reach=min(run,w-abs(at))
                    if reach<.113:continue
                    z0=elev(at,0)
                    z1=elev(at,reach)
                    count=max(1,round(hypot(reach,z1-z0)/(.393 if cover else .256)))
                    stops=[reach*t*(1+.219*t*(1-t)) for t in circle(0,1,count)]
                    if cover:
                        profile=[(.093*sin(q),.039+.112*cos(q)) for q in circle(-pi/2,pi/2,8)]
                    else:
                        profile=[(pitch*q,.091*q*q*3.75-.013) for q in circle(-.492,.492,6)]
                    for t in range(count):
                        v0,v1=stops[t:t+2]
                        k0="saffron"+str(int(sample(seed,0,6))) if cover else ("amber" if (t+j)%3==1 else "ochre")
                        rows=[]
                        for v,rel in [(v0,.006),(v0+.021,.012),(v1,.002)]:
                            rows.append([(at+q,-d+v,elev(at+q,v)+dz+rel) for q,dz in profile])
                        loft(s,k0,rows,False)
                        loft(s,"ochre",[[point(a,b,c-.011) for a,b,c in rows[0]],rows[0]],False)
                if depth<.204:continue
                # Rafters converge towards the corner beam at the hips.
                for layer in range(2):
                    a=.088+.418*layer
                    b=min(3.86,depth+.15)
                    if b-a<.12:continue
                    H=.462+.164*layer
                    p=(mid,-d+a,elev(mid,a)-H)
                    q=(mid,-d+b,elev(mid,b)-H)
                    if layer:trim(wood,"redwood",p,q,.094,9)
                    else:beam(wood,"azure",p,q,.144,.144)
                    trim(wood,"cloud",p,(mid,-d+a-.023,p[2]),.081,5+6*layer)
                    trim(wood,"yellow",(mid,-d+a-.022,p[2]),(mid,-d+a-.029,p[2]),.039,5+6*layer)
            finish(s,"barrels-and-pans",facegroup)
            finish(wood,"flying-rafters",facegroup)
            other=linked(facegroup,g,"roof-face")
            other.rotation_euler.z=j*pi/2+pi

# Assembly: ridge_sculpture
def ridge_sculpture(root):
    palette()
    g=node("thirteen-ridges",root)
    lib={}
    # Model the procession in side elevation, facing towards negative X
    # (away from the ridge). Forelegs, folded wings and tails differ for
    # individual animals. Repetition is limited to corresponding hips.
    def animal(i):
        s=skin()
        key="amber"
        def path(ps,r1,r2=None,n=7):
            taper(s,key,curve(ps,4),r1,r2,n)
        def vol(x,y,z,a,b,c):
            oval(s,key,(x,y,z),(a,b,c),12,8)
        box(s,"ochre",(0,0,.017),(.29,.194,.034),bevel=.009)
        if i==11:
            # Larger end animal has a prominent forehead, bill and mane.
            vol(.021,0,.278,.239,.16,.207)
            vol(-.134,0,.371,.173,.152,.15)
            vol(-.253,0,.37,.151,.113,.071)
            vol(-.246,0,.286,.117,.101,.044)
            for j in [-1,1]:
                vol(-.201,j*.13,.418,.033,.032,.037)
                path([(-.297,j*.067,.427),(-.189,j*.136,.478),(-.03,j*.097,.504),(-.092,j*.059,.583)],.023,.004)
                for k in range(5):
                    path([(-.112+k*.042,j*.156,.398-k*.031),(.086+k*.015,j*.148,.524-k*.042),
                        (.204+k*.015,j*.111,.62-k*.031),(.189+k*.012,j*.108,.738-k*.037)],.056,.012)
                vol(.054,j*.093,.103,.108,.064,.079)
                path([(-.124,j*.11,.26),(-.067,j*.136,.132),(-.181,j*.089,.061)],.056,.035)
            return s
        if i==10:
            # Xingshi, winged figure carrying a pestle.
            vol(.02,0,.25,.076,.083,.142)
            vol(-.012,0,.404,.072,.072,.079)
            vol(-.063,0,.381,.048,.047,.035)
            for j in [-1,1]:
                path([(.021,j*.036,.175),(-.061,j*.043,.121),(-.023,j*.052,.05),(-.089,j*.067,.041)],.038,.024)
                path([(.017,j*.064,.336),(-.081,j*.073,.252),(-.133,j*.016,.29)],.029,.023)
                for k in range(4):
                    path([(.04,j*.052,.26-k*.016),(.108,j*.074,.324-k*.019),(.125+k*.017,j*.082,.456-k*.039)],.026,.009)
            trim(s,key,(-.157,.014,.172),(-.083,.014,.432),.014,9)
            return s
        bird=i in [0,2]
        if bird:
            vol(0,0,.157,.131,.084,.099)
            path([(-.052,0,.126),(-.11,0,.242),(-.152,0,.234)],.041,.029)
            vol(-.114,0,.235,.041,.034,.042)
            for j in [-1,1]:
                path([(-.03,.052*j,.111),(.009,j*.056,.051),(-.053,j*.058,.036)],.024,.019)
                for k in range(4):
                    path([(-.04,j*.059,.157),(.11,j*.082,.178-k*.014),
                        (.147+.017*k,j*.029,.334-k*.039)],.031,.008)
            if not i:
                vol(.003,0,.29,.05,.063,.077)
                vol(-.012,0,.381,.04,.042,.044)
                vol(.014,0,.424,.026,.036,.02)
                for j in [-1,1]:
                    path([(.007,j*.052,.281),(-.056,j*.068,.192),(-.014,j*.082,.112)],.029,.018)
                    path([(-.023,j*.044,.311),(-.057,j*.042,.276),(-.082,0,.289)],.029,.014)
            else:
                for k in range(3):
                    path([(.053,0,.132),(.137,0,.24),(.09+.032*k,0,.448-k*.035)],.025,.004)
            return s
        horse=i in (4,5)
        horn=i in (1,8,9)
        mane=i in (3,6)
        long=i in (1,7)
        h=.382 if horse or long else .341
        vol(.061,0,.141,.078,.083,.119)
        vol(.009,0,.227,.077,.072,.105)
        path([(.059,0,.159),(-.026,0,.257),(-.051,0,h)],.069,.052 if horse else .067)
        vol(-.055,0,h,.058 if horse else .069,.061 if horse else .074,.069)
        vol(-.121,0,h-.026,.063 if horse or long else .041,.047,.039)
        for j in [-1,1]:
            vol(-.096,j*.055,h+.017,.018,.017,.017)
            path([(-.047,j*.057,.222),(-.088,j*.054,.114),(-.076,j*.064,.062),(-.116,j*.059,.041)],.031,.018)
            path([(.051,j*.061,.154),(.04,j*.058,.104),(.096,j*.057,.066),(.042,j*.062,.044)],.042,.021)
            path([(-.045,j*.042,h+.029),(-.017,j*.049,h+.066),(-.017,j*.048,h+.102)],.023,.003)
            if horn:
                path([(-.051,j*.019,h+.03),(-.004,j*.079,h+.096),(.044,j*.052,h+.133)],.019,.005)
            if mane or long:
                for k in range(5):
                    vol(-.052+.022*k,j*.062,h+.039-.028*k,.041,.032,.038)
            if i==4:
                for k in range(4):
                    path([(-.012,j*.056,.234),(.05,j*.086,.274-k*.018),(.112+.015*k,j*.048,.401-k*.029)],.022,.004)
            if i==7:
                for k in range(4):
                    vol(.108+.01*k,j*.033,.245+k*.028,.03,.029,.018)
        path([(.102,0,.176),(.146,0,.077),(.176,0,.141),(.149,0,.226 if i%2 else .159)],.023,.012)
        return s
    figures=[animal(i) for i in range(12)]
    def make_hip(i,x,y,length):
        d=skin()
        for r,t,key in [(.331,.112,"amber"),(.206,.246,"honey"),(.109,.378,"amber"),
                        (.096,.55,"ochre"),(.125,-.239,"lacquer")]:
            ps=[point(u*sqrt(2),0,roof(i,u,u)+t) for u in circle(.012,length,65)]
            if t<0:
                for p,q in zip(ps,ps[1:]):beam(d,key,p,q,.496,.272)
            else:
                tube(d,key,ps,r,14)
        for sign in [-1,1]:
            tube(d,"honey",[point(u*sqrt(2),.189*sign,roof(i,u,u)+.344) for u in circle(.06,length,62)],.049,10)
        # At the carved end of the diagonal beam the mask is separate
        # from the tile roll and the first animal above it.
        z=roof(i,.011,.011)
        oval(d,"amber",(-.115,0,z-.143),(.192,.258,.19),15,8)
        oval(d,"ochre",(-.257,0,z-.195),(.108,.163,.103),14,8)
        for sign in [-1,1]:
            oval(d,"honey",(-.257,sign*.139,z-.1),(.057,.054,.059),11,6)
            oval(d,"ochre",(-.313,sign*.139,z-.09),(.02,.022,.024),9,5)
            trace(d,"honey",[(-.279,sign*.094,z-.048),(-.211,sign*.208,z+.003),(-.039,sign*.2,z-.069),(.028,sign*.221,z-.027)],.031)
            trace(d,"amber",[(-.291,sign*.143,z-.214),(-.154,sign*.223,z-.122),(.051,sign*.238,z-.234)],.024)
        # Short vertical bed joints preserve the segmented silhouette.
        for u in places(.021,length,round(length*sqrt(2)/.374)):
            z=roof(i,u,u)
            box(d,"amber",(u*sqrt(2),0,z+.443),(.103,.281,.205))
            box(d,"ochre",(u*sqrt(2),0,z+.304),(.021,.49,.211))
        return d
    for i,(x,y,length,b,h) in enumerate(ROOFS):
        d=make_hip(i,x,y,length)
        for sx in [-1,1]:
            for sy in [-1,1]:
                t=node("corner-ridge",g,(x*sx,y*sy,0),atan2(-sy,-sx))
                stamp(lib,t,100+i,d,"hip-roll")
                for j,s in enumerate(figures):
                    u=(.164+j*.398+(0 if j!=11 else .266))/sqrt(2)
                    name="rider" if j==0 else "chuishou" if j==11 else "ridge-beast"
                    obj=stamp(lib,t,j,s,name,(u*sqrt(2),0,roof(i,u,u)+.626),0,1.331 if j==11 else 1)
                    obj["order"]=j
                    obj["figure"]=("仙人骑凤","龙","凤","狮","天马","海马","狻猊","狎鱼","獬豸","斗牛","行什","垂兽")[j]
    s=skin()
    # Four short inner ridges on the skirt terminate below the upper wall.
    x,y,l,b,h=ROOFS[0]
    for grid,r,a in sides(X[1:-1],Y[1:-1]):
        w=grid[-1]+.106
        for v in [0,.22]:
            trim(s,"amber",world(-w,r+.221,b+h+v,a),world(w,r+.221,b+h+v,a),.186,15)
        box(s,"ochre",world(0,r+.18,b+h,a),(2*w,.405,.482),a)
    # Main tiled ridge across five axial bays.
    span=BAY[2]
    for z,d,h,k in [(31.706,1.138,.476,"ochre"),(31.946,1.038,.153,"amber"),
        (32.211,.814,.467,"amber"),(32.48,1.012,.096,"honey")]:
        box(s,k,(0,0,z),(span*2,d,h))
    for x in places(-span,span,81):
        for j in [-1,1]:
            roll(s,"honey",(x,j*.414,32.204),0,.126,.163,.023,12)
            oval(s,"ochre",(x,j*.42,32.204),(.082,.033,.105),8,5)
    for y in [-.385,0,.385]:
        trim(s,"amber",(-span,y,32.557),(span,y,32.557),.208,20)
    finish(s,"zhengji",g)

# Assembly: dragon_ends
def dragon_ends(root):
    palette()
    s=skin()
    def sculpt(path,widths,k="amber"):
        pts=curve(path,6)
        v=[]
        for a,b in zip(widths,widths[1:]):v.extend(circle(a,b,6)[:-1])
        tube(s,k,pts,v+[widths[-1]],13)
    # A dragon biting the central ridge with the end of its tail
    # curling towards the roof. Baseline 31.65, crest 35.05.
    sculpt([(0,0,.211),(.211,0,.696),(.438,0,1.475),(.509,0,2.206),
        (.258,0,2.887),(-.308,0,3.171),(-.769,0,2.947),(-.757,0,2.508),
        (-.442,0,2.371),(-.358,0,2.586),(-.477,0,2.681)],
        [.422,.714,.661,.531,.36,.221,.157,.135,.104,.103,.043])
    oval(s,"amber",(0,0,.682),(.969,.715,.633),29,17)
    oval(s,"ochre",(-.31,0,1.318),(.747,.604,.534),26,16)
    oval(s,"amber",(-.734,0,1.233),(.671,.483,.275),23,14)
    oval(s,"amber",(-.987,0,.316),(.496,.471,.184),26,14)
    for j in [-1,1]:
        for t in [-1.236,-1.092,-.943,-.794,-.645]:
            taper(s,"honey",[(t,j*.451,1.198),(t-.025,j*.467,.967),(t-.012,j*.453,.831)],.071,.013,10)
        oval(s,"amber",(-.606,j*.495,1.576),(.312,.267,.24),18,11)
        oval(s,"ochre",(-.678,j*.699,1.579),(.111,.103,.113),12,9)
        oval(s,"honey",(-.739,j*.772,1.62),(.034,.031,.029),9,6)
        sculpt([(-1.166,.317*j,1.378),(-.723,.629*j,1.849),(-.126,.654*j,1.906),
                (.173,.425*j,2.241),(-.03,.348*j,2.36)], [.114,.114,.092,.079,.031],"honey")
        for k in range(4):
            sculpt([(-.149,j*.701,1.528-k*.191),(.366,j*.623,1.17-k*.102),
                (1.122+.143*k,j*.354,.981-k*.219),(.992+.218*k,j*.201,1.348-k*.228)],
                [.082,.119,.078,.023])
        sculpt([(-1.243,j*.357,1.221),(-1.294,j*.522,1.386),(-.879,j*.729,1.124),(-.342,j*.808,.841),
                (-.6,j*.793,.674),(-.687,j*.729,.812)], [.049,.046,.041,.038,.035,.018],"honey")
        for k in range(5):
            for m in range(3):
                x=.196+.195*m-.049*k
                roll(s,"honey",(x,j*(.601-.029*k),1.736+.186*k),0,.113,.149,.041,10)
        trace(s,"honey",[(.906,j*.069,1.637),(.917,j*.123,2.319),(.478,j*.135,2.964),
              (-.29,j*.059,3.307),(-.678,j*.062,3.161)],.034,9)
    # Sword hilt behind the head.
    drum(s,"ochre",.135,1.497,3.003,20,(.96,0,0),.035)
    drum(s,"amber",.224,2.31,2.459,22,(.96,0,0),.036)
    oval(s,"amber",(.96,0,3.026),(.282,.236,.304),21,13)
    for z in [2.58,2.674,2.768]:
        ring(s,"honey",.147,z,.029,19,7,(.96,0,0))
    high=max(p[2] for p in s["v"])
    for j,p in enumerate(s["v"]):s["v"][j]=(p[0],p[1],p[2]*3.4/high)
    a=finish(s,"chiwen",root,(BAY[2],0,31.65))
    repeat(a,root,(-BAY[2],0,31.65),pi)

# Assembly: inscription
def inscription(root):
    palette()
    g=node("taihedian",root,(0,-15.663,20.09))
    s=skin()
    box(s,"lacquer",(0,.055,0),(2.122,.31,2.558),bevel=.066)
    box(s,"cobalt",(0,-.109,0),(1.774,.066,2.25),bevel=.024)
    for x in [-1,1]:
        box(s,"gold",(x*.899,-.119,0),(.063,.138,2.307),bevel=.012)
        box(s,"gold",(0,-.116,x*1.138),(1.838,.136,.047),bevel=.014)
        beam(s,"redwood",(x*.72,0,.937),(x*.72,1.746,.454),.177,.176)
        beam(s,"lacquer",(x*.72,0,-.903),(x*.72,1.876,-1.134),.152,.133)
    # Four projecting, scalloped cloud boards. Their parallel faces
    # converge inwards at the back of the plaque.
    for i in range(4):
        a=i*pi/2
        w,d=(1.174,.921) if i%2 else (.918,1.167)
        def board(u,y,v):
            return point(u*cos(a)-v*sin(a),y,v*cos(a)+u*sin(a))
        rim=[]
        for u in circle(-1,1,86):
            x=abs(u)
            z=.219-.091*x+.018*cos(u*7*pi)+.047*cos(u*5*pi)+.156*x**12
            rim.append(board(u*w*(1+.271*x**4),-.316,d+z))
        tube(s,"gold",rim,.018,6)
        for k in range(len(rim)-1):
            u,v=2*k/(len(rim)-1)-1,2*(k+1)/(len(rim)-1)-1
            loft(s,"oxblood",[[board(m*w,-.117,d-.04),p,p+point(0,.187,0),board(m*w,.137,d-.039)] for p,m in
                    ((rim[k+1],v),(rim[k],u))],smooth=False,caps=True)
        for sign in [-1,1]:
            tube(s,"yellow",[board(sign*w*(.768+.011*t*cos(t)),-.339,d+.125+.011*t*sin(t)) for t in circle(0,8.82,19)],.013,5)
    finish(s,"cloud-board",g)
    # Original outline strokes in a local 100-unit grid. Individual brush
    # starts, turns, softened taper and lifting of the foot are in relief.
    paths=[
        [[(13,39,4),(36,35,6),(77,27,7),(84,28,3)],[(46,6,4),(45,18,7),(42,48,6),(33,71,5),(17,88,4),(4,91,.5)],
         [(43,44,5),(62,65,7),(77,80,7),(97,91,.6)],[(40,68,3),(49,79,7),(55,83,2)]],
        [[(11,31,1),(27,23,5),(51,4,6),(55,9,3)],[(8,49,2),(23,45,6),(56,34,5),(61,38,2)],
         [(35,19,5),(36,39,6),(37,80,6),(34,92,4),(22,82,.5)],[(37,44,4),(22,62,6),(5,77,.5)],
         [(39,48,4),(52,55,5),(56,68,3)],[(58,34,4),(62,45,6),(68,70,5)],[(60,37,3),(87,30,7),(91,34,6),(85,58,6)],
         [(65,60,4),(84,55,6),(91,57,3)]],
        [[(22,18,3),(48,13,6),(46,25,5),(24,29,5)],[(26,18,3),(22,40,5),(15,59,5),(5,77,1)],
         [(22,43,4),(48,40,5)],[(29,31,3),(27,54,4)],[(41,30,3),(40,54,4)],[(18,59,4),(49,54,5)],
         [(26,61,3),(20,78,6),(13,90,1)],[(36,63,4),(45,79,6),(48,87,1)],
         [(48,41,2),(57,29,4),(59,14,5),(74,10,5),(73,28,5),(80,33,5),(88,30,5),(86,20,1)],
         [(52,48,3),(77,41,5),(71,55,5),(60,69,5),(45,80,1)],
         [(54,51,3),(66,67,6),(79,78,8),(97,88,1)]]]
    for i,strokes in enumerate(paths):
        s=skin()
        for j,stroke in enumerate(strokes):
            rows=[]
            ctrl=curve(stroke,4)
            for k,(x,z,r) in enumerate(ctrl):
                p=ctrl[max(0,k-1)]
                q=ctrl[min(len(ctrl)-1,k+1)]
                a=atan2(q[0]-p[0],q[1]-p[1])
                v=point((x-50)*.00668,-.157-j*.0012,.696*(1-i)+(50-z)*.00657)
                u=point(cos(a),0,sin(a))*max(.005,r*.00638)
                rows.append([v+u*b+point(0,h,0) for b,h in [(-1,.022),(1,.022),(1,-.011),(.717,-.022),(-.75,-.022),(-1,-.011)]])
            loft(s,"gilding",rows,smooth=False,caps=True)
        finish(s,"inscription-"+str(i),g)

# Assembly: bronze
def bronze(root):
    palette()
    g=node("terrace-furnishings",root,(0,0,TOP))
    lib={}
    # Cast incense tripods and urns at either side of the imperial way.
    def vessel(key,base):
        s=skin()
        if base:
            square(s,"marble3",[(1.46,1.46,0),(1.46,1.46,.127),(1.214,1.214,.192)])
        for i in range(3):
            a=tau*i/3
            taper(s,key,[pos(a,.379,.132 if base else 0),pos(a,.352,.288),pos(a,.312,.489)],.071,.098,12)
            oval(s,key,pos(a,.373,.178 if base else .052),(.096,.117,.052),11,6)
        turn(s,key,[(0,.342),(.183,.347),(.337,.389),(.422,.474),(.48,.605),(.437,.808),
            (.414,.884),(.421,.954),(.462,.987),(.464,1.04),(.421,1.04),(.394,.97),(.391,.812),(.35,.643),(0,.612)],28)
        for z,r in ((.541,.457),(.748,.451),(.849,.427),(.949,.424)):
            ring(s,"pale",r,z,.017,26,6)
        for j in [-1,1]:
            trace(s,key,[(j*x,0,z) for x,z in [(.39,.68),(.603,.83),(.558,1.281),(.41,1.232),(.446,1.004)]],.046,8,5)
        if base:
            turn(s,"patina",[(.431,1.031),(.421,1.124),(.264,1.202),(.117,1.239),(.063,1.319)],24)
            oval(s,key,(0,0,1.372),(.099,.099,.122),11,6)
            for i in range(18):
                u=tau*i/18
                oval(s,"bronze",pos(u,.406,1.124),(.034,.031,.034),6,4)
        return s
    urn=vessel("verdigris",True)
    for sign in [-1,1]:
        for n in range(9):
            stamp(lib,g,"urn",urn,"incense-tripod",(sign*(17.95+1.935*n),-41.601,0))
        for i,(x,y,z) in enumerate([(6.766,-58.494,0),(19.94,-54.794,0),(9.435,-48.61,4.06)]):
            stamp(lib,root,"jug",urn,"lower-brazier",(sign*x,y,z),scale=.944)
    # Water vats with two beast-mask handles and a plinth, one per side.
    s=skin()
    turn(s,"bronze",[(0,.054),(.528,.054),(.769,.172),(.952,.466),(1.07,.962),
          (1.044,1.321),(.903,1.537),(.986,1.674),(.848,1.674),(.816,1.454),(0,1.302)],42)
    for h,rr in [(.116,.731),(.301,.877),(1.471,.956),(1.621,.965)]:
        ring(s,"pale",rr,h,.028,39,6)
    for j in [-1,1]:
        oval(s,"patina",(1.002*j,0,1.093),(.212,.271,.277),15,9)
        roll(s,"bronze",(1.161*j,0,.859),pi/2,.251,.278,.051,22)
        for v in [-1,1]:
            oval(s,"bronze",(1.199*j,.133*v,1.176),(.064,.077,.063),9,7)
    for j in [-1,1]:
        stamp(lib,g,"vat",s,"water-vat",(j*30.657,-20.98,0),.41*j)
    # The white marble plinth shared by turtle and crane. Petal lobes
    # follow the lower ring and pearl beads sit just below the coping.
    s=skin()
    square(s,"marble2",[(1.494,1.494,0),(1.48,1.48,.083),(1.4,1.4,.169),(1.389,1.389,.256),
        (1.25,1.25,.312),(1.334,1.334,.459),(1.426,1.426,.532),(1.491,1.491,.614),(1.491,1.491,.76)])
    for a in [0,pi/2,pi,1.5*pi]:
        for x in places(-.697,.697,13):
            oval(s,"stone",world(x,.656,.386,a),(.087,.084,.113),8,5)
        for x in places(-.69,.69,19):
            oval(s,"marble3",world(x,.708,.544,a),(.044,.044,.044),7,4)
    plinth=s
    s=skin()
    # Crane. Two distinct legs, swept contour of the neck, tail pinions,
    # crest, split beak and individual folded flight feathers.
    for j in [-1,1]:
        x=.111*j
        for k in [-1,0,1]:
            taper(s,"bronze",[(x,j*.073,.043),(x+.049*k,-.163+j*.073,.024),(x+.079*k,-.259,.014)],.018,.008,9)
        taper(s,"bronze",[(x,j*.073,.027),(x,j*.073+.041,.568),(x,-.045,.974)],.022,.038,13)
        oval(s,"bronze",(x,j*.073+.041,.568),(.033,.037,.044),9,7)
    oval(s,"bronze",(0,0,1.035),(.237,.389,.354),24,14)
    for j in [-1,1]:
        oval(s,"bronze",(.19*j,.01,1.111),(.102,.41,.213),19,10)
        for k in range(10):
            x=(.267-.007*k)*j
            taper(s,"patina" if k%3==1 else "bronze",curve([(x,-.206,1.247-.023*k),(x,.14,1.256-.017*k),
                (x*.673,.398,1.011-k*.013),(x*.446,.521-k*.007,.562+.043*k)],5),.039,.009,8)
    taper(s,"bronze",curve([(0,-.169,1.129),(0,-.301,1.334),(0,-.286,1.653),(0,-.299,1.966),
        (0,-.386,2.216),(0,-.468,2.285)],8),.128,.044,14)
    oval(s,"bronze",(0,-.465,2.288),(.068,.105,.083),18,12)
    oval(s,"copper",(0,-.445,2.341),(.041,.061,.037),11,7)
    for j in [-1,1]:
        oval(s,"pale",(.062*j,-.494,2.308),(.012,.013,.012),9,6)
        taper(s,"bronze",[(0,-.508,2.302+j*.018),(0,-.689,2.451+j*.014),(0,-.822,2.579+j*.004)],.029,.003,10)
    crane=s
    s=skin()
    # Dragon tortoise. Hexagonal scutes, marginal shields and toe claws.
    for i in [-1,1]:
        for j in [-1,1]:
            y=.299*i
            taper(s,"patina",curve([(.269*j,y,.326),(.419*j,y,.263),(.451*j,y-.102,.091),(.457*j,y-.268,.076)],6),.157,.089,13)
            for l in [-1,0,1]:
                oval(s,"bronze",(.449*j+l*.058,y-.266,.059),(.041,.105,.046),11,6)
    oval(s,"bronze",(0,.054,.407),(.529,.713,.378),32,19)
    rim=[(.589*cos(a),.051+.754*sin(a),.411-.031*cos(4*a)) for a in circle(0,tau,53)]
    tube(s,"patina",rim,.047,9)
    def shell(x,y):return point(x,y+.051,.407+.381*sqrt(max(.001,1-(x/.533)**2-(y/.719)**2)))
    for q in range(-3,4):
        for r in range(-3,4):
            v=[(.217*q+.126*cos(a),.241*(r+.5*(q%2))+.139*sin(a)) for a in circle(0,tau,6)]
            if any((x/.531)**2+(y/.716)**2>.996 for x,y in v):continue
            tube(s,"pale",[shell(mix(x1,x2,t),mix(y1,y2,t)) for (x1,y1),(x2,y2) in zip(v,v[1:]) for t in circle(0,1,5)[:-1]],.007,5)
    taper(s,"patina",curve([(0,-.316,.311),(0,-.622,.433),(0,-.781,.673),(0,-.803,.866),(0,-.85,.912)],6),.174,.098,15)
    oval(s,"patina",(0,-.858,.931),(.156,.191,.158),16,11)
    oval(s,"bronze",(0,-1.038,.985),(.124,.126,.073),15,8)
    for j in [-1,1]:
        oval(s,"pale",(.128*j,-.936,1.002),(.031,.036,.039),13,8)
        trace(s,"bronze",[(.117*j,-1.05,1.013),(.151*j,-.914,1.097),(.139*j,-.751,1.022),(.14*j,-.66,1.208)],.034)
        trace(s,"bronze",[(0,-1.12,.936),(.104*j,-1.14,.907),(.176*j,-1,.963),(.205*j,-.826,.815)],.019)
    for z in [.614,.672,.73,.788]:
        for a in circle(.1,tau-.1,9)[:-1]:
            oval(s,"pale",(.119*cos(a),-.771+.111*sin(a),z),(.028,.029,.026),6,4)
    for j in [-1,1]:
        for k,x in enumerate((5.82,9.631)):
            base=(j*x,-40.959,0)
            stamp(lib,g,"stone",plinth,"animal-pedestal",base)
            stamp(lib,g,k,crane if not k else s,"bronze-crane" if not k else "dragon-tortoise",
                (j*x,-40.959,.76),-j*.944 if k else j*1.251,1.22 if k else 1)

# Assembly: measures
def measures(root):
    palette()
    g=node("time-and-measure",root,(0,0,TOP))
    s=skin()
    square(s,"marble4",[(1.669,1.669,0),(1.669,1.669,.11),(1.546,1.546,.183),
        (1.474,1.474,.309),(1.306,1.306,.344),(1.306,1.306,.417)])
    for i in [-1,1]:
        square(s,"marble2",[(.386,.549,.387),(.305,.503,1.76),(.47,.58,1.81)],(i*.371,0,0))
    for k in range(3):
        box(s,"marble3",(0,-1.211+k*.238,.069*(k+1)),(1.229,.341,.138*(1+k)),bevel=.009)
    square(s,"marble2",[(1.383,1.384,1.797),(1.521,1.52,1.972),(1.596,1.596,1.996),
        (1.601,1.601,2.111),(.692,.692,2.122),(.69,.691,2.221),(.453,.467,2.469)])
    base=finish(s,"sundial",g,(33.57,-39.16,0))
    s=skin()
    drum(s,"marble3",.433,-.051,.051,72,bevel=.017)
    for v in (-1,1):
        for h in [.328,.241,.39]:
            ring(s,"river",h,.051*v,.004,72,5)
        for i in range(144):
            a=tau*i/144
            trim(s,"river",pos(a,.246 if i%12==0 else .326 if i%3==0 else .362,v*.051),pos(a,.392,v*.051),.0037,5)
        for a in circle(0,tau,12)[:-1]:
            p=pos(a,.289,v*.053)
            box(s,"river",p,(.033,.005,.007),a)
            box(s,"river",p,(.006,.039,.007),a)
    drum(s,"bronze",.015,-.634,.636,18,bevel=.006)
    obj=finish(s,"equatorial-dial",base,(0,-.162,2.577))
    obj.rotation_euler.x=radians(-50.08)
    s=skin()
    for i in range(4):
        box(s,"marble2",(0,0,.084+.172*i),(2.211-.222*i,2.211-.222*i,.172),bevel=.04)
    square(s,"marble3",[(1.408,1.408,.594),(1.308,1.308,.779),(1.211,1.211,.909),(1.39,1.39,1.042),
        (1.363,1.363,1.14),(1.031,1.031,1.28),(.957,.957,1.74),(1.329,1.329,1.998),
        (1.62,1.62,2.138),(1.688,1.688,2.195),(1.669,1.669,2.31)])
    for j in range(4):
        a=j*pi/2
        for x in places(-.659,.659,13):
            oval(s,"stone",world(x,.598,.923,a),(.079,.075,.114),10,6)
            oval(s,"stone",world(x,.721,2.043,a),(.086,.084,.089),10,5)
        for x in places(-.392,.392,3):
            roll(s,"marble1",world(x,.501,1.483,a),a,.132,.197,.022,18)
        box(s,"marble1",world(.503,.503,2.778,a),(.152,.152,.983),a,bevel=.017)
        box(s,"marble2",world(0,.517,3.238,a),(1.146,.193,.187),a)
        for u in places(-.576,.576,8):
            box(s,"marble3",world(u,.592,3.321,a),(.072,.213,.082),a)
        for u in places(-.772,.772,13):
            v=abs(u)
            trace(s,"marble3",[world(u,.803,3.394+.212*v**4,a),world(u*.75,.614,3.443+.127*v**4,a),
                                world(u*.31,.268,3.573,a),world(0,0,3.764,a)],.043,7,3)
        trace(s,"stone",[world(.817,.817,3.587,a),world(.577,.577,3.532,a),world(0,0,3.829,a)],.074)
    square(s,"marble1",[(1.42,1.42,3.317),(1.603,1.603,3.398),(1.081,1.081,3.455),(.166,.166,3.721)])
    finish(s,"jialiang",g,(-33.57,-39.16,0))

# Assembly: throne
def throne(root):
    palette()
    g=node("throne-room",root,(0,4.554,Z))
    # A freestanding dais, steps and runners on all sides of the throne.
    s=skin()
    for z,w,d,h,k in [(0,7.793,7.713,.223,"night"),(.223,7.519,7.539,1.386,"lacquer"),(1.609,7.682,7.684,.245,"gold"),
                        (1.854,7.8,7.812,.124,"night"),(1.978,7.798,7.811,.022,"claret")]:
        box(s,k,(0,0,z+h/2),(w,d,h),bevel=.012)
    for a in (0,pi/2,pi,pi*1.5):
        for u in (-3.01,-2.453,-1.899,1.899,2.453,3.01):
            square(s,"night",[(.114,.114,0),(.097,.097,.311),(.119,.119,.406),(.085,.085,.65)],world(u,3.771,1.997,a))
            oval(s,"gold",world(u,3.771,2.718,a),(.091,.091,.129),12,7)
        for sign in [-1,1]:
            for h in (2.123,2.611):
                box(s,"night",world(sign*2.627,3.77,h,a),(1.54,.088,.089),a)
        for i in range(7):
            h=2*(7-i)/7
            r=4.022+i*.392
            box(s,"oxblood",world(0,r,h/2,a),(3.143,.409,h),a)
            box(s,"gold",world(0,r+.198,h-.026,a),(3.164,.061,.051),a,bevel=.012)
            box(s,"claret",world(0,r,h,a),(1.37,.414,.019),a)
            for sign in [-1,1]:
                x=sign*1.576
                box(s,"night",world(x,r,h*.5+.117,a),(.212,.417,h+.19),a)
                box(s,"gold",world(.708*sign,r,h+.013,a),(.027,.411,.02),a)
        for sign in [-1,1]:
            for h in (.126,.73):
                beam(s,"night",world(1.627*sign,3.84,1.935+h,a),world(1.627*sign,6.605,.047+h,a),.079,.079)
            for j in [0,2,4,6]:
                trim(s,"night",world(1.629*sign,3.995+.398*j,1.881-.287*j,a),
                     world(1.629*sign,3.995+.398*j,2.749-.286*j,a),.061)
    finish(s,"nanmu-dais",g)
    # The backscreen grows towards the middle in seven steps.
    old=node("seven-fold-screen",g,(0,.161,2))
    old.scale=(.799,.785,.751)
    def qilong(a,cx,cy,cz,w,h,k):
        # Miniature carved relief. Each dragon is one spiral with a pair
        # of antlers, raised back, curled whiskers and four outspread paws.
        def loc(u,v,rel=0):
            return point(cx+w*u,cy-abs(w)*rel,cz+h*v)
        def dragonpath(t,offset=0):
            return loc(.37*sin(9.87*t+k)+offset,.804*t-.4+.048*sin(t*21+k),.019)
        taper(a,"yellow",[dragonpath(t) for t in circle(0,1,53)],.019*abs(w),.071*abs(w),7)
        tube(a,"gilding",[dragonpath(t,.033)+point(0,-abs(w)*(.016+.023*t),0)
            for t in circle(.183,1,46)],.01*abs(w),6)
        for j in range(17):
            u=.053+j*.05
            tube(a,"gold",[dragonpath(u+.008*cos(q),.061*sin(q))+point(0,-.04*abs(w),0)
                for q in circle(-pi/2,pi/2,5)],.009*abs(w),5)
        for j in range(4):
            u=.177+j*.159
            sign=(-1)**j
            p=dragonpath(u)
            end=loc(.365*sign,u*.81-.314,.056)
            trace(a,"gilding",[p,loc(.313*sign,u*.81-.473,.046),end],.025*abs(w),6,3)
            for j1 in [-1,0,1]:
                taper(a,"gold",[end,end+point(w*.079*sign,-abs(w)*.023,j1*.032*h)],.014*abs(w),.006*abs(w),5)
        p=dragonpath(.86)
        oval(a,"yellow",p,(.091*abs(w),.077*abs(w),.108*abs(w)),11,7)
        for j in [-1,1]:
            trace(a,"gold",[p,p+point(w*j*.094,0,.089*abs(w)),p+point(w*j*.066,0,.203*abs(w))],abs(w)*.019,6,3)
            trace(a,"gilding",[p,p+point(w*j*.121,-abs(w)*.043,-.076*abs(w)),
                    p+point(w*j*.174,-abs(w)*.012,-.024*abs(w))],.012*abs(w),6,3)
    for i in range(-3,4):
        s=skin()
        h=4.202-abs(i)*.313
        w=1.011 if not i else .823
        x=0 if not i else .094*(1 if i>0 else -1)+i*.823
        box(s,"lacquer",(0,0,h/2),(w,.127,h))
        for k in [-1,1]:
            box(s,"gold",(k*(w/2-.04),-.066,h/2),(.066,.071,h),bevel=.013)
            box(s,"yellow",(k*(w/2-.096),-.096,h/2),(.017,.051,h))
        for z in (.121,.642,.984,h-.812,h-.492,h-.064):
            box(s,"gold",(0,-.076,z),(w-.132,.056,.052),bevel=.009)
        z0,z1=1.034,h-.858
        box(s,"bronze",(0,-.064,(z0+z1)*.5),(w-.265,.036,z1-z0))
        for u in [-1,1]:
            box(s,"gold",(u*(w-.269)/2,-.087,(z0+z1)/2),(.042,.038,z1-z0))
        for j in range(2):
            qilong(s,0,-.109,z0+(z1-z0)*(.25+.5*j),w-.27,(z1-z0)*.539,i+j*.7)
        for k in range(14):
            z=z0+(z1-z0)*(k+.5)/14
            xx=.194*cos(k*1.13)
            tube(s,"gold",[(xx+.0071*a*sin(a),-.114,z+.0089*a*cos(a)) for a in circle(.5,10,17)],.012,6)
        for z in (.352,.801,h-.661,h-.271):
            box(s,"bronze",(0,-.069,z),(w-.233,.028,.198))
            trace(s,"yellow",[(u*w,-.092,z+.053*cos(u*8*pi)) for u in circle(-.329,.329,24)],.014,6,2)
            for j in [-1,1]:
                trace(s,"gold",[(u*w,-.081,z+.073*sin(u*11*pi+j)) for u in circle(-.33,.33,22)],.011,5,1)
        for j in range(3):
            crest=[(p*w,-.083,h+.017+j*.089+v) for p,v in
                [(-.493,0),(-.354,.014),(-.266,.139),(.266,.139),(.354,.014),(.493,0)]]
            trace(s,["gold","redwood","yellow"][j],crest,.049,7,4)
        for k in [-1,1]:
            trace(s,"lacquer",[(k*.337,.012,h-.026),(k*.276,.015,h+.134),
                (k*.051,.019,h+.147),(0,0,h+.179)],.073)
            trace(s,"gold",[(k*.374,-.053,h+.275),(k*.219,-.079,h+.51),
                (-k*.084,-.086,h+.383),(k*.044,-.131,h+.31)],.047)
            oval(s,"yellow",(k*.262,-.139,h+.463),(.091,.089,.112),12,8)
        finish(s,"carved-backscreen",old,(x,1.042-.061*i*i,0),az=-i*.108)
    s=skin()
    # Chair: 1.585 m seat, 0.490 m seat height. Footstool is detachable.
    for u,v,h,w,d,k in [(0,0,.064,1.583,.942,"yellow"),(0,0,.128,1.482,.821,"gold"),
        (0,0,.236,1.424,.811,"indigo"),(0,0,.369,1.501,.869,"gold"),(0,0,.458,1.585,.957,"yellow")]:
        a=.064 if h==.458 else .128 if h==.064 else .134 if h!=.236 else .223
        box(s,k,(u,v,h), (w,d,a),bevel=.021)
    for sign in [-1,1]:
        for v in [-.409,.409]:
            oval(s,"gold",(.644*sign,v,.052),(.106,.068,.052),16,9)
        for k in range(2):
            line=[(.51*sin(a),sign*.426,.245+.076*cos(2*a+k*pi)) for a in circle(-1.551,1.551,37)]
            tube(s,"gilding",line,.018,7)
        for j in [-1,1]:
            roll(s,"yellow",(.568*j,sign*.425,.248),0,.086,.091,.019,18)
            for u in places(.127,.485,4):
                roll(s,"gold",(j*u,sign*.42,.254),0,.049,.061,.012,15)
    box(s,"gold",(0,.35,.895),(.421,.108,.832),bevel=.027)
    for k in [-1,1]:
        box(s,"gilding",(k*.177,.279,.921),(.025,.039,.807),bevel=.009)
    box(s,"bronze",(0,.293,.921),(.329,.028,.74))
    qilong(s,0,.263,.929,.319,.811,1.19)
    for side in [-1,1]:
        for j in [0,1]:
            for k in range(3):
                r=.021+.006*j
                x=side*(.201+k*.215)
                line=[(x+r*a*sin(a)*.4,-.417-j*.012,.235+.01*a*cos(a)) for a in circle(0,11,31)]
                tube(s,"yellow",line,.009,5)
        box(s,"gold",(0,side*.45,.369),(1.464,.054,.071))
        for z in [.069,.385]:
            for u in places(-.722,.722,35):
                oval(s,"gilding",(u,side*.469,z),(.016,.008,.017),8,5)
    for k in [-1,1]:
        for i,(x,y,h) in enumerate([(.687,-.321,1.008),(.672,.287,1.218),(.236,.369,1.385)]):
            drum(s,"gold",.035,.467,h,13,(k*x,y,0))
            tube(s,"gilding",[(k*x+.052*sin(a),y-.052*cos(a),.498+(h-.507)*a/(6*pi)) for a in circle(0,6*pi,52)],.025,8)
            oval(s,"gold",(k*x,y,h+.035),(.084,.057,.072),13,8)
            for d in [-1,1]:
                oval(s,"gold",(k*x,y-.052,h+.025),(.049,.039,.032),9,6)
                oval(s,"bronze",(k*x+.032*d,y-.06,h+.064),(.009,.009,.009),8,5)
                trace(s,"gilding",[(k*x+.036*d,y-.041,h+.038),(k*x+.047*d,y+.043,h+.106),
                                   (k*x+.021*d,y+.058,h+.183)],.011)
        trace(s,"yellow",[(.703*k,-.388,.939),(.648*k,-.189,1.072),(.731*k,.177,1.139),
            (.618*k,.349,1.25),(.379*k,.363,1.325),(.237*k,.357,1.383),(0,.368,1.445)],.035,10,5)
        for i in range(3):
            trace(s,"gold",[(.223*k,.351,1.32),(.084*k,.388,1.447+.056*i),
                (.197*k,.411,1.532+.057*i),(.139*k,.432,1.509+.044*i)],.024)
    for sign in [-1,1]:
        for j in [0,1]:
            trace(s,"gold",[(.237*sign,.32,1.304+j*.049),(.392*sign,.289,1.218+j*.061),(.486*sign,.278,1.351+j*.067),
                (.576*sign,.351,1.196+j*.041),(.642*sign,.201,1.225+j*.063)],.024,7)
        for k in range(4):
            trace(s,"yellow",[(.659*sign,.302,.631+.108*k),(.573*sign,.135,.778+.094*k),
                (.686*sign,-.088,.664+.126*k),(.67*sign,-.296,.724+.093*k)],.024,7)
    for sign in [-1,1]:
        trace(s,"gold",[(0,.33,1.515),(.074*sign,.297,1.607),(.146*sign,.307,1.629),
            (.129*sign,.253,1.534),(.228*sign,.27,1.521)],.017,8,5)
        oval(s,"gilding",(.038*sign,.293,1.621),(.027,.023,.027),9,7)
        oval(s,"bronze",(.038*sign,.261,1.621),(.011,.012,.012),9,7)
        trace(s,"gilding",[(0,.238,1.589),(.138*sign,.215,1.564),(.183*sign,.191,1.473)],.01,6,6)
    oval(s,"yellow",(0,.273,1.583),(.066,.051,.034),14,9)
    oval(s,"yellow",(0,.358,1.608),(.103,.088,.117),16,12)
    # Scale the sculptural crest, never the seat.
    lo=min(p[2] for p in s["v"])
    hi=max(p[2] for p in s["v"])
    for j,(x,y,z) in enumerate(s["v"]):
        s["v"][j]=(x,y,.49+1.235*(z-.49)/(hi-.49) if z>.49 else .49*(z-lo)/(.49-lo))
    finish(s,"dragon-throne",g,(0,.026,2))
    s=skin()
    box(s,"gold",(0,0,.233),(.866,.384,.134),bevel=.014)
    for x in [-1,1]:
        for y in [-1,1]:
            trace(s,"gold",[(x*.369,y*.157,.226),(x*.395,y*.152,.132),(x*.354,y*.17,.026)],.025)
    for u in places(-.344,.344,5):
        roll(s,"yellow",(u,-.195,.22),0,.056,.044,.012,12)
    finish(s,"footstool",g,(0,-.727,2))

# Assembly: ceiling
def ceiling(root):
    palette()
    g=node("zaojing",root,(0,2.925,Z+9.414))
    s=skin()
    # Shallow recessed green coffers with gilded tracery. The largest
    # central bay is open through the flat ceiling for the dragon well.
    box(s,"green",(0,0,.185),(.972,.973,.151))
    for a in (0,pi/2,pi,pi*1.5):
        box(s,"teal",world(0,.456,.081,a),(.971,.063,.112),a)
        box(s,"yellow",world(0,.423,.059,a),(.84,.019,.021),a)
        box(s,"cloud",world(0,.395,.081,a),(.822,.023,.022),a)
        for sign in [-1,1]:
            trace(s,"gold",[world(sign*x,r,.079,a) for x,r in [(.079,.316),(.3,.281),
                (.331,.187),(.284,.222),(.311,.313)]],.014,5,3)
    for r in [.268,.303]:
        ring(s,"yellow",r,.092,.013,19,5)
    tube(s,"gold",[(.195*cos(a),.207*sin(2*a),.081) for a in circle(-2.731,2.756,28)],.026,5)
    lib={}
    for x in range(-27,28):
        for y in range(-16,11):
            if max(abs(x),abs(y))<=2:continue
            stamp(lib,g,0,s,"painted-caisson",(x*.964,y*.966,0))
    s=skin()
    square(s,"gold",[(4.91,4.91,1.414),(4.914,4.915,1.566)])
    for a in range(4):
        for k,(w,z,h) in enumerate([(2.422,.061,.217),(2.298,.189,.104),(2.203,.276,.122),(2.093,.368,.117)]):
            box(s,["gold","yellow","ochre","gilding"][k],world(0,w,z,a*pi/2),(w*2+.136,.193,h),a*pi/2,bevel=.022)
        for u in places(-2.324,2.324,18):
            oval(s,"gold",world(u,2.43,-.046,a*pi/2),(.073,.073,.072),8,5)
    for j in range(2):
        loft(s,"gold",[[pos(pi/4+a*pi/2+j*pi/4,r,z) for a in range(4)] for r,z in [(3.056,.395),(2.805,.521)]],smooth=False)
        for a in range(4):
            p,q=[pos(pi/4+k*pi/2+j*pi/4,2.864,.317+j*.061) for k in (a,a+1)]
            beam(s,"yellow",p,q,.118,.114)
    for j in range(4):
        r=2.159-j*.155
        z=.447+.145*j
        annulus(s,"gold",r-.123,r+.066,z,z+.168,8)
        for a in circle(0,tau,8)[:-1]:
            beam(s,"gilding",pos(a,r,z),pos(a+pi/4,r,z),.057,.062)
    for a in circle(0,tau,72)[:-1]:
        trim(s,"yellow",pos(a,1.661,.926),pos(a,1.336,1.293),.058,7)
    for a in circle(0,tau,8)[:-1]:
        for r in (1.803,2.016):
            line=[pos(a+.17+.045*q*cos(q)/5,r+.015*q*sin(q),.417+(2.08-r)) for q in circle(0,12.33,29)]
            tube(s,"gold",line,.035,6)
        for e in [0,.199,.418,.57]:
            p=pos(a+e,1.226,.997)
            tube(s,"gold",[p+point(.012*q*sin(q),.014*q*cos(q),.128) for q in circle(0,12,28)],.029,6)
    for i in range(3):
        ring(s,["yellow","gold","gilding"][i],1.478-.065*i,1.093+.056*i,.076,64,8)
    # Coiled body, scales, snout, eyes and beard over the hanging sphere.
    def coil(u,t=0):
        return pos(1.7+tau*1.47*u,1.251-.98*u+.097*sin(u*21)+t,1.21-.681*u+.08*sin(u*33))
    taper(s,"yellow",[coil(u) for u in circle(0,1,126)],.088,.237,12)
    tube(s,"gilding",[coil(u,.153*u) for u in circle(0,1,103)],.031,9)
    for u in circle(.12,.992,66):
        ring(s,"gold",.072+.068*u,-.118*u,.024,11,6,coil(u))
    oval(s,"gold",(0,.136,.569),(.439,.362,.337),20,11)
    oval(s,"yellow",(0,-.15,.429),(.269,.284,.189),19,10)
    for i in [-1,1]:
        oval(s,"gilding",(.211*i,-.107,.354),(.122,.119,.14),15,9)
        oval(s,"bronze",(.222*i,-.151,.252),(.054,.061,.057),11,7)
        trace(s,"yellow",[(i*.174,.17,.467),(i*.498,.364,.715),(i*.569,.253,.866),(i*.655,.087,.769)],.076,8,7)
        trace(s,"gold",[(i*.093,-.278,.331),(i*.548,-.365,.549),(i*.606,-.881,.685),(i*.392,-.726,.616)],.041,7,6)
        for k in range(4):
            trace(s,"yellow",[(i*.324,.006,.552),(i*(.484+k*.079),-.228+.153*k,.334),
                (i*(.776+.082*k),-.364+.129*k,.681)],.044,7)
    turn(s,"gold",[(.067,.32),(.119,.217),(.125,.089),(.153,-.026),(.193,-.123)][::-1],28)
    for a in circle(0,tau,6)[:-1]:
        trim(s,"gold",pos(a,.128,.122),pos(a,.381,-.236),.023)
        oval(s,"pale",pos(a,.398,-.274),(.082,.082,.09),11,8)
    oval(s,"brass-trim",(0,0,-.264),(.234,.234,.233),26,14)
    finish(s,"coiled-dragon-and-pearl",g)

# Assembly: offerings
def offerings(root):
    palette()
    g=node("ceremonial-pairs",root,(0,4.554,Z+2))
    lib={}
    # Two animal stands flanking the throne.
    s=skin()
    for j in range(4):
        a=j*pi/2
        x,y,z=world(.224,.226,0,a)
        turn(s,"night",[(.046,0),(.039,.17),(.029,.311),(.036,.731),(.057,.767),(.057,.841),(.039,.902),(.041,.964)],13,(x,y,0))
        for v in [.069,.714,.811]:
            ring(s,"gold",.047,v,.009,12,6,(x,y,0))
        for h in [.997,1.154]:
            box(s,"azure",world(0,.241,h,a),(.232,.041,.092),a)
            box(s,"turquoise",world(0,.263,h,a),(.198,.007,.071),a)
            roll(s,"gold",world(0,.271,h,a),a,.061,.026,.009,12)
    for z in [.094,.914,1.082,1.221]:
        box(s,"night",(0,0,z),(.543,.536,.047),bevel=.014)
    box(s,"teal",(0,0,1.063),(.483,.471,.29))
    oval(s,"jade",(0,0,1.437),(.151,.196,.241),17,9)
    for i in [-1,1]:
        for j in [-1,1]:
            trace(s,"jade",[(.104*i,j*.104,1.422),(.131*i,j*.134,1.293),(.113*i,j*.141-.043,1.245)],.039)
    oval(s,"patina",(0,-.124,1.693),(.167,.137,.143),19,12)
    oval(s,"jade",(0,-.228,1.662),(.118,.114,.057),12,9)
    taper(s,"gold",curve([(0,-.169,1.8),(0,-.089,1.853),(0,.011,1.872)],5),.044,.007)
    for j in [-1,1]:
        for i in range(5):
            v=i*.061-.123
            oval(s,"jade",(.169*j,v,1.49),(.045,.053,.163),12,8)
        for k in range(3):
            trace(s,"gold",[(.087*j,-.164,1.51),(.012*j,-.244,1.55+k*.019),(.137*j,-.23,1.573+k*.041)],.012)
        trace(s,"patina",[(.081*j,-.064,1.766),(.112*j,.011,1.826),(.171*j,.101,1.812)],.037)
        oval(s,"bronze",(.023*j,-.331,1.684),(.014,.016,.012),7,5)
        trace(s,"gold",[(.125*j,-.216,1.713),(.089*j,-.242,1.769),(.021*j,-.229,1.733)],.017,7,5)
    for sign in [-1,1]:
        oval(s,"gold",(.104*sign,-.204,1.716),(.019,.027,.028),8,5)
        stamp(lib,g,0,s,"luduan",(sign*1.221,-.417,0),-sign*.243)
    # Vases carried by miniature elephants.
    s=skin()
    box(s,"night",(0,0,.078),(.623,.671,.156),bevel=.026)
    oval(s,"jade",(0,.036,.491),(.211,.262,.176),18,9)
    for j in [-1,1]:
        for k in [-1,1]:
            trim(s,"patina",(j*.121,k*.156,.154),(j*.133,k*.146,.442),.056,10)
        oval(s,"jade",(j*.14,-.221,.539),(.092,.04,.126),12,9)
        taper(s,"ivory",[(j*.074,-.288,.486),(j*.082,-.413,.432),(j*.091,-.454,.453)],.019,.003)
    oval(s,"jade",(0,-.24,.521),(.121,.137,.14),14,10)
    taper(s,"jade",curve([(0,-.33,.566),(0,-.374,.362),(.047,-.457,.323),(.032,-.496,.374)],5),.058,.015)
    box(s,"gold",(0,0,.669),(.336,.314,.06),bevel=.024)
    turn(s,"jade",[(.073,.683),(.067,.732),(.133,.816),(.137,.911),(.059,.998),(.061,1.062),(.091,1.073)],17)
    for j in [-1,1]:
        stamp(lib,g,1,s,"elephant-and-vase",(j*2.212,-.747,0),-j*.392)
    s=skin()
    # The fragrance pavilions and cranes stand inside the two outer bays.
    for i in range(6):
        a=i*pi/3
        p=pos(a,.286)
        trim(s,"gold",p,p+UP*1.662,.025,8)
        trace(s,"gilding",[pos(a,.453,1.802),pos(a,.319,1.765),pos(a,.127,1.934),pos(a,.051,2.138)],.027)
    for r,z in [(.346,.047),(.331,1.164),(.349,1.608),(.347,1.734)]:
        drum(s,"yellow",r,z-.033,z+.034,6,bevel=.013)
    turn(s,"gold",[(.448,1.741),(.344,1.758),(.189,1.826),(.098,1.989),(.042,2.136),(0,2.263)],6,smooth=False)
    turn(s,"jade",[(.073,1.175),(.127,1.219),(.116,1.356),(.128,1.377),(.053,1.457)],18)
    for j in [-1,1]:
        stamp(lib,g,2,s,"incense-pavilion",(j*3.052,-2.476,0))
    s=skin()
    drum(s,"bronze",.246,.005,.078,18)
    for j in [-1,1]:
        trim(s,"yellow",(.061*j,.057*j,.074),(.062*j,.068*j,.744),.021)
        oval(s,"gold",(.073*j,0,.848),(.087,.321,.161),14,9)
    oval(s,"yellow",(0,0,.805),(.138,.279,.196),17,10)
    taper(s,"yellow",curve([(0,-.097,.852),(0,-.224,1.124),(0,-.161,1.412),(0,-.244,1.472)],6),.074,.021)
    oval(s,"gold",(0,-.227,1.437),(.063,.08,.062),12,7)
    taper(s,"yellow",[(0,-.278,1.444),(0,-.482,1.495)],.019,.004)
    for j in [-1,1]:
        stamp(lib,g,3,s,"gilt-crane",(j*2.199,-2.824,0),-j*.61)
    # Outline of the reinstated four-character tablet in reading order,
    # right to left. Strokes remain separate from the yellow ground.
    s=skin()
    box(s,"night",(0,.02,0),(6.648,.243,2.56),bevel=.043)
    box(s,"yellow",(0,-.124,0),(6.167,.069,2.058),bevel=.017)
    for j in [-1,1]:
        box(s,"gold",(j*3.149,-.132,0),(.083,.122,2.294))
        box(s,"gold",(0,-.137,j*1.142),(6.35,.144,.084))
    glyphs=[
      [[(1,2),(3,2),(1.3,5),(3,5),(2,8),(1,9)],[(1,6),(2.7,8.1),(5,9),(9.6,9)],
       [(4,2),(8.3,2),(8,5),(4,5)],[(3,3.5),(9,3.5)],[(3.7,6.3),(8.7,6.3)],[(3,7.6),(9.2,7.6)],[(6,.5),(6,8.6)]],
      [[(1,3),(3.6,3)],[(2.45,.6),(2.33,9.7)],[(2.4,3.5),(.8,7)],[(2.56,4.4),(3.62,5.6)],
       [(4,1.45),(9,1.45)],[(5.7,1.6),(5.1,2.9),(6.3,2.9),(6.3,7.7),(5.2,7.2)],[(4.1,4),(4.1,6.4),(5.4,6.1),(5.4,4),(4,4)],
       [(6.8,3.1),(8.8,3),(7.9,6.2),(6.9,7.6)],[(7.1,4.5),(9.1,7.5)],[(3.8,9.2),(9.5,9)]],
      [[(2.9,.5),(1,3.3),(3,3.1)],[(3.6,2.1),(.91,5.8),(3.3,5.2)],[(2.4,5.5),(2.1,9.7)],[(1,6.9),(.65,8.7)],[(3,6.5),(3.7,8.1)],
       [(4.3,2),(8.7,.7)],[(4.7,2.7),(5.4,3.8)],[(6.2,2.5),(6.8,3.5)],[(8.8,2.2),(7.7,3.96)],
       [(3.9,5.5),(9.4,5.1)],[(6.8,4.2),(5,6.98),(8.9,9.4)],[(8.3,5.6),(7.2,7.7),(4.1,9.55)]],
      [[(1,.9),(2.1,2.2)],[(4.2,.8),(3.4,2.4)],[(.5,2.9),(5,2.69)],[(1,4.1),(1.1,9),(4.68,8.6),(4.6,4),(1,4)],
       [(2.4,3),(2.2,5.1),(1.4,6.5)],[(3.3,3),(3.3,6.1),(4.1,6.1)],[(1.2,7.1),(4.5,7)],
       [(5.28,4.1),(9.5,3.7)],[(7.1,.59),(6.94,5.43),(6.1,7.85),(4.94,9.46)],[(7.3,4.09),(8.1,7.39),(9.6,9.1)],[(8.3,1.13),(9,2.11)]]]
    for i,paths in enumerate(glyphs):
        for ps in paths:
            trace(s,"night",[((1.5-i)*1.441+(x-5)*.134,-.181,(5-y)*.155) for x,y in ps],.047,8,3)
    for x in [-2.144,2.144]:
        trim(s,"bronze",(x,.05,1.225),(x,.05,2.551),.037,11)
    finish(s,"jian-ji-sui-you",g,(0,-7.286,4.912))
