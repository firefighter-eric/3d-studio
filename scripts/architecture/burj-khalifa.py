"""Burj Khalifa. Concourse +0.00, metres, +Y north.
A/B/C refer to the three concrete wings. As one end disappears its two
neighbours continue at the previous plan, including the scalloped valleys.
The core then steps in the intervening directions. Estimates between
published datums follow the SOM stacking diagram and the erection sequence.
"""
DEG=pi/180
UP=Vector((0,0,1))
ABC=(-120*DEG,120*DEG,0)
TIPS=(pi,60*DEG,-60*DEG)
# Nominal floor labels are not a count of equally spaced compartments.
# (L, height) control the pitch in each service/sky lobby zone.
ZONES=((7,34.),(16,63.7),(17,68.6),(19,74.55),(39,140.55),(40,145.2),
       (41,150.),(43,159.6),(44,163.8),(73,259.5),(74,264.6),(76,269.8),
       (77,274.8),(109,390.),(110,394.8),(111,399.6),(112,404.4),
       (120,436.4),(121,440.55),(122,443.2),(123,445.65),(124,452.),
       (125,457.9),(136,501.9),(137,507.1),(139,512.7),
       (148,555.),(154,585.4),(156,596.6),(159,615.8),(160,623.),
       (161,629.4),(162,635.8))
STEPS=(7,19,26,35,43,53,65,76,87,99,112,124,139,144,148,154,156,159)
TECH=(16,17,41,42,73,74,109,110,136,137,154,155)
MAST=(635.8,655.,674.2,693.4,712.6,731.8,751.,760.6,770.2,779.8,792.,804.,816.,828.)
def elevation(level):
    for (i,z),(j,t) in zip(ZONES,ZONES[1:]):
        if i<=level<=j:return z+(t-z)*(level-i)/(j-i)
    return 6+level*4

def pt(x,y,z=0):return Vector((x,y,z))
def pos(a,r,z=0):return pt(sin(a)*r,-cos(a)*r,z)
def local(x,r,z=0,a=0):return Vector(radial(a,r,z,x))
def rot(p,a):return local(p.x,-p.y,p.z,a)
def lerp(p,q,u):return p+(q-p)*u
def angle(p):return atan2(p.y,p.x)
def between(a,b,n):return [a+(b-a)*(i+.5)/n for i in range(n)]
def centre(p,q):return (p+q)*.5
def zed(p,z):return p+z*UP
def axis(a):return pt(cos(a),sin(a))
def xy(ps):return [(p.x,p.y) for p in ps]
def shell(s,k,path,z1,z2,closed=True):
    loft(s,k,[[zed(p,z) for p in path] for z in (z1,z2)],closed,False,closed)
def line(s,k,a,b,r,n=8):tube(s,k,[a,b],r,n)
def stair(s,k,x,r,z,w,d,h,a=0,b=0):box(s,k,local(x,r,z,a),(w,d,h),a,b)
def rowpoints(p,q,n):
    return [lerp(p,q,v) for v in circle(0,1,n)]
def arcpoints(r,a,b,n,at=None):
    if at is None:at=pt(0,0)
    return [at+pos(t,r) for t in circle(a,b,n)]
def sweep(s,k,path,w,z,h):
    ribbon(s,k,xy(path),w,z+h/2,h)
def ruled(s,k,pp,qq,smooth=False):
    loft(s,k,[pp,qq],False,smooth)
def edge(s,k,path,z,r,n=7):tube(s,k,[zed(p,z) for p in path],r,n)
def stamp(store,g,k,s,part,at=origin,az=0,scale=1):
    if k not in store:
        obj=finish(s,part,g,at,az)
        obj.scale=(scale,)*3 if isinstance(scale,(int,float)) else scale
        store[k]=obj
        return obj
    return repeat(store[k],g,at,az,scale,part)

def palette():
    for i,t in enumerate(("66819e","7189a5","748eaa","8096ad","667e9e","5b7090")):
        paint("unit"+str(i),t,.617,.15)
    paint("vent","1f242b",.309,.32)
    paint("blade","758093",.784,.269)
    paint("backpan","9aa5b5",.64,.282)
    paint("finger","d6d9e4",.916,.14)
    paint("satin","c7cbd3",.799,.262)
    paint("mullion","a9b5c3",.826,.238)
    paint("screen","8eaabb",.491,.143,.345)
    paint("filter","aecad3",.408,.17,.219)
    paint("sunset","866551",.52,.28)
    paint("teak","785347",.06,.56)
    paint("spa","4c9da6",.44,.145)
    paint("atrium","2a3944",.43,.28)
    paint("riser","706e6e",.23,.46)
    paint("marble","c6bab0",.16,.33)
    paint("lightstone","e5dbce",.11,.42)
    paint("path","ae9886",.09,.57)
    paint("zit","5b5148",.1,.615)
    paint("ground","8d837d",.16,.465)
    paint("pin","fff1d4",.16,.338,1,.41)
    paint("beacon","ec342e",.09,.34,1,1.18)

# Each continuous plan line goes from left to right as seen from outside.
# Layer 0 follows the 1 ft/pixel plan. A bay is 9 m, with a varying chord,
# then a pointed end curved in plan. Each return is a panel joint.
def spaced(points,n):
    ds=[0]
    for p,q in zip(points,points[1:]):ds.append(ds[-1]+(p-q).length)
    out=[points[0]]
    j=1
    for d in circle(0,ds[-1],n)[1:-1]:
        while ds[j]<d:j+=1
        out.append(lerp(points[j-1],points[j],(d-ds[j-1])/(ds[j]-ds[j-1])))
    return out+[points[-1]]
def wing(n):
    pts=[pos(-pi/3,17.6)]
    if n==4:
        return [pt((8.8*sqrt(3))*v,-8.8-3.52*(1-v*v)) for v in circle(-1,1,20)]
    x,r=12.36,11.14
    pts.extend(rowpoints(pts[-1],local(-x,r),3)[1:])
    for _ in range(3-n):
        for v in circle(0,1,6)[1:]:
            pts.append(local(-x+1.16*v-1.117*4*v*(1-v),r+9*v))
        x-=1.16
        r+=9
    # Two cubic arcs through the shoulder, cheek, and sharp central arris.
    # Subdivide by *distance* so the glass is evenly set out at the nose.
    tip=[]
    cheek=(1.264,1.145,1.13,1.119)[n]
    for t in circle(0,1,96):
        u=1-t
        tip.append(local(-x*(u*u*u+3*u*u*t*cheek+3*u*t*t*.977),
                         r+(14.08+.34*n)*(3*u*u*t*.349+3*u*t*t*.624+t*t*t)))
    pts.extend(spaced(tip,13+n)[1:])
    return pts+[pt(-p.x,p.y) for p in pts[-2::-1]]

def wingindex(i,tier):
    return max(0,min(4,(tier+2-i)//3))

# Core tips and, above them, rotated triplets of diminishing steel petals.
# Shape changes at alternating 60-degree bisectors. The shared return
# coordinates allow one petal to stop without coincident internal facades.
def petal(stage,cut):
    if stage==0 and not cut:
        profile=wing(4)
        return [rot(p,-pi/3) for p in profile[10:]]+[rot(p,pi/3) for p in profile[1:11]]
    if stage==4 and cut:return arcpoints(1.05,-pi/3,pi/3,6)
    # Alternate the persistent and retiring triads at the same junction.
    if cut or stage==4:
        w,t,n=((12.32,9.66,10),(9.66,7.72,8),(7.72,5.88,7),
                 (4.31,2.19,5),(1.05,2.075,4))[stage]
        if stage==4:
            return [local(sin(v)*w*sin(pi/3),t+(w*.5-t)*(1-cos(v))**.66)
                    for v in circle(-pi/2,pi/2,n*2)]
        return [pos(a,t+(w-t)*(.5-.5*cos(a*3))) for a in circle(-pi/3,pi/3,n*2)]
    if stage<=2:
        path=petal(stage-1,True)
        n=len(path)//2
        return [rot(p,-pi/3) for p in path[n:]]+[rot(p,pi/3) for p in path[1:n+1]]
    return [pos(a,4.31+1.53*(.5+.5*cos(a*3))) for a in circle(-pi/3,pi/3,12)]

def shellparts(tier):
    if tier<12:
        return [(a,wing(wingindex(i,tier)),wingindex(i,tier)) for i,a in enumerate(ABC)]
    family=(tier-12)//3
    rotors=(TIPS,(ABC[1],ABC[2],ABC[0]),TIPS,TIPS,ABC)[family]
    return [(a,petal(family,i<tier%3),5+family*2+int(i<tier%3)) for i,a in enumerate(rotors)]

def loopplan(tier):
    parts=shellparts(tier)
    # Sort by increasing azimuth, independent of which wing steps first.
    return [rot(p,az) for az,path,k in sorted(parts) for p in path[:-1]]

# Concourse, hotel court, upper arrival; grade, support height and azimuth.
GATES=((-pi/3,.08,25),(pi/3,6.,20),(pi,10.,20))
OUTER=26.36
SPAN=52.2*DEG
ORIGIN=23.13
CENTER=ORIGIN+OUTER*cos(SPAN)
def lobby(a,r=OUTER,z=0):return pos(a,r,z)+pt(0,-ORIGIN)
def flank(a,r=OUTER,z=0):return pos(pi-a,r,z)+pt(0,-2*CENTER+ORIGIN)
def lens(r):
    return [lobby(a,r) for a in circle(-SPAN,SPAN,36)]+[flank(a,r) for a in circle(SPAN,-SPAN,36)[1:-1]]

# Assembly: facade
def facade(root):
    palette()
    tower=node("buttressed-core",root)
    store={}
    stream=[130544]
    glass_count=0
    for level in range(7,162):
        tier=sum(level>=change for change in STEPS)-1
        z=elevation(level)
        pitch=elevation(level+1)-z
        # The drawing shows two deep floors across each plant band.
        if level in (18,75,138):
            continue
        plant=level in TECH
        if level in (17,74,137):
            pitch=elevation(level+2)-z
        floor=node("concrete-level" if level<156 else "steel-level",tower,
                   at=(0,0,z),level=level,tier=tier,metres=z)
        for j,(az,path,key) in enumerate(shellparts(tier)):
            variant=(level*5+j+level//5)%3
            code=(key,-1 if plant else variant)
            n=len(path)-1
            if not plant:glass_count+=n
            s=skin()
            if code not in store:
                for i,(p,q) in enumerate(zip(path,path[1:])):
                    a=angle(q-p)
                    m=centre(p,q)
                    w=(q-p).length
                    out=pos(a,1)
                    u=axis(a)
                    before=path[i-1] if i else p-(q-p)
                    b=angle(u+(p-before).normalized())
                    # Vision glass with recessed silicone, a double silver
                    # spandrel over each slab and polished rounded bullnose.
                    if key<4 and (i==0 or i==n-1):
                        # Dark recessed service returns stay legible between
                        # two bright projecting scallops even from the plaza.
                        solid(s,"vent",[p,q,zed(q,1),zed(p,1)])
                        box(s,"zinc",p+.5*UP,(.083,.14,1.),a)
                        for h in (.016,.981):
                            box(s,"mullion",m+.031*out+h*UP,(w,.094,.018),a)
                        for h in between(.124,.864,7):
                            box(s,"titanium",m+.013*out+h*UP,(w,.038,.008),a)
                    elif not plant:
                        c=round(sample(stream,1.1,3.1))
                        if sample(stream)<.13:c=(variant+2*i)%6
                        k="unit"+str(c)
                        solid(s,k,[p,q,zed(q,1),zed(p,1)])
                        box(s,"backpan",m+.019*out+.123*UP,(w,.042,.176),a)
                        box(s,"mullion",m+.039*out+.065*UP,(w,.021,.054),a)
                        box(s,"gasket",m+.025*out+.025*UP,(w,.028,.03),a)
                        for h in (.015,.094,.219):
                            box(s,"satin",m+.061*out+h*UP,(w,.061,.012),a)
                        box(s,"seal",p+.5*UP,(.087,.054,1.),b)
                        box(s,"mullion",p+.076*pos(b,1)+.498*UP,(.049,.14,.987),b)
                        # Pointed noses get the wider corner cover.
                        wfin=.079 if i==n//2 and key<4 else .054
                        verts=[p+local(wfin*sin(t),.151+.078*cos(t),0,b)
                               for t in circle(0,tau,12)[:-1]]
                        shell(s,"finger",verts,.004,.996)
                        for h in (.011,.989):
                            box(s,"mullion",p+.133*pos(b,1)+h*UP,(wfin*2+.009,.091,.013),b)
                    else:
                        # The mechanical strip changes profile as well as
                        # reflectance. Raked silver blades project past the
                        # black louvres and throw a deep horizontal shadow.
                        solid(s,"vent",[p,q,zed(q,1),zed(p,1)])
                        for h in between(0,1,5):
                            box(s,"zinc",m+.148*out+(h-.021)*UP,(w+.032,.259,.067),a)
                            box(s,"blade",m+.208*out+h*UP,(w+.059,.295,.041),a,0,-.176)
                            box(s,"blade",m+.271*out+(h+.021)*UP,(w+.049,.137,.016),a)
                            for f in (-.086,.058,.083):
                                box(s,"titanium",m+.051*out+(h+f)*UP,(w+.004,.106,.011),a)
                        box(s,"titanium",p+.082*pos(b,1)+.5*UP,(.071,.192,1),b)
            part="plant-louvres" if plant else "silver-fins"
            unit=stamp(store,floor,code,s,part,origin,az,(1,1,pitch))
            unit["unit_widths"]=n
        top=z+pitch
        if min(abs(top-elevation(v)) for v in STEPS)<.01 or level==161:
            s=skin()
            plan=loopplan(tier)
            shell(s,"soffit",[p*.998 for p in plan],top-.433,top-.021)
            shell(s,"cladding",[p*.999 for p in plan],top-.041,top)
            finish(s,"transfer-deck",tower)
    tower["vision_positions"]=glass_count

# Assembly: balconies
def height_on(path,x):
    h=0
    for p,q in zip(path,path[1:]):
        if min(p.x,q.x)<=x<=max(p.x,q.x) and abs(q.x-p.x)>.00001:
            h=max(h,-lerp(p,q,(x-p.x)/(q.x-p.x)).y)
    return h

def lounge(s,x,r):
    for u in (-.225,.225):
        for v in (-.216,.216):
            line(s,"chrome",local(x+u,r+v,.063),local(x+u,r+v,.468),.018)
        line(s,"chrome",local(x+u,r-.216,.429),local(x+u,r-.286,.909),.018)
    stair(s,"limestone",x,r,.49,.512,.493,.072,0,.028)
    stair(s,"brass-trim",x,r-.288,.82,.489,.05,.22,0,.016)

def pergola(s,x,r):
    poles=[local(x+t,r) for t in (-1.73,1.73)]
    for p in poles:
        line(s,"satin",zed(p,.062),zed(p,2.71),.074,18)
        drum(s,"steel",.129,.06,.137,24,p,.011)
    arc=arcpoints(1.03,0,pi,32,poles[1])+arcpoints(1.03,pi,tau,32,poles[0])
    sweep(s,"finger",arc+[arc[0]],.098,2.745,.238)
    for dr in between(-1,1,15):
        dx=1.735+sqrt(1.03**2-dr**2)
        stair(s,"satin",x,r+dr,2.776,2*dx,.081,.091)
    for t in (-.625,.625):
        for u in (-.32,.32):
            line(s,"steel",local(x+t,r+u,.06),local(x+t,r+u,.8),.031)
        for u in (-.81,.81):lounge(s,x+t,r+u)
    stair(s,"marble",x,r,.8,1.74,.88,.078,0,.038)

def scope(s,x,r,phi):
    p=local(x,r)
    a=pos(phi,1)
    drum(s,"titanium",.201,.058,.126,24,p,.022)
    line(s,"satin",zed(p,.122),zed(p,1.372),.079,16)
    drum(s,"finger",.122,1.161,1.281,20,p)
    for u in (-.081,.081):
        m=zed(p,1.408)+u*axis(phi)
        line(s,"mullion",m-.188*a,m+.237*a,.069,14)
        line(s,"vent",m-.256*a,m-.159*a,.042,14)
        line(s,"vent",m+.207*a,m+.266*a,.082,14)
        line(s,"unit0",m+.25*a,m+.268*a,.068,14)
        line(s,"steel",m-.25*UP,m,.024)

def balcony_pool(s,R):
    # Raised freeform plunge pool on the sky lobby terrace.
    path=[]
    for t in circle(0,tau,72)[:-1]:
        x=4+3.22*sin(t)
        path.append(local(x,R-4.156-.783*x+(1.334-.36*sin(t*2))*cos(t)))
    shell(s,"marble",[p for p in path],.062,.596)
    shell(s,"spa",[p for p in path],.596,.605)
    edge(s,"lightstone",path+[path[0]],.625,.139,10)
    for x in (3.8,4.46):
        r=R-4.156-.783*x
        tube(s,"finger",curve([local(x,r-.611,.586),local(x,r-.847,1.345),
                                local(x,r-1.514,1.426),local(x,r-1.893,.595)],8),.029,9)
    for i in range(4):
        r=R-4.156-4.1*.783-2.707+.248*i
        stair(s,"marble",4.1,r,.134+i*.063,1.14,.29,.143+i*.126,0,.012)

def davit(s,x,r,scale):
    # Folded telescopic maintenance arm with swivel ring, winch and basket.
    p=local(x,r)
    drum(s,"titanium",.47*scale,.053,.429,20,p,.027)
    drum(s,"mullion",.33*scale,.411,.891,20,p,.018)
    for v in (-1,1):
        line(s,"zinc",local(x,r+.114*v,.847),local(x-.32*scale,r+.114*v,1.863),.063)
    stair(s,"satin",x+.21*scale,r,1.947,2.348*scale,.348,.316,0,.039)
    stair(s,"zinc",x-1.*scale,r,1.635,.703*scale,.528,.974,0,.039)
    stair(s,"satin",x+1.5*scale,r,1.972,1.449*scale,.211,.187)
    for v in (-1,1):
        line(s,"titanium",local(x+2.181*scale,r+.082*v,1.998),local(x+2.181*scale,r+.299*v,.451),.017)
    for z in (.17,.886):
        stair(s,"satin",x+2.181*scale,r,z,.62,.781,.072)
    for u in (-.292,.292):
        for v in (-.366,.366):
            line(s,"steel",local(x+2.181*scale+u,r+v,.145),local(x+2.181*scale+u,r+v,.891),.018)

def balconies(root):
    palette()
    for tier in range(1,19):
        level=STEPS[tier] if tier<18 else 162
        z=elevation(level)
        az,path,key=shellparts(tier-1)[(tier-1)%3]
        if tier<=12:new=wing((tier-1)//3+1)
        elif tier<=15:new=petal(0,True)
        else:new=petal(1,True)
        lip=-path[len(path)//2].y
        s=skin()
        access=level in (124,148)
        rooms=level in (43,76)
        tall=5.23 if level==124 else 4.02 if access else 3.41 if rooms else 2.96 if tier<=12 else 1.132
        points=[p for p in path if -p.y>=lip-(14.4 if tier<=12 else 8.95 if tier<=15 else 4.69)]
        start=points[0]
        stop=local(start.x,height_on(new,start.x)+.091)
        returns=rowpoints(stop,start,max(1,round((stop-start).length/1.37)))[:-1]
        points=returns+points+[pt(-p.x,p.y) for p in reversed(returns)]
        if tier<=12 or access:
            # Planked surfaces stop at the inside of the guard, with a
            # separate stone sill against the new facade.
            w=(9.36,10.16,11.19,11.96)[key] if tier<=12 else 8.91
            for x in between(-w,w,int(w*13.4)):
                r0=height_on(new,x)+.094
                r1=height_on(path,x)-.136
                if r1>r0:
                    stair(s,"teak" if rooms or access else "marble",x,(r0+r1)*.5,.041,.145,r1-r0,.077)
        for i,p in enumerate(points):
            p=p*.998
            line(s,"mullion",zed(p,.006),zed(p,tall),.081 if access else .055,12)
            drum(s,"steel",.092,.003,.172,14,p,.009)
            if i:
                q=points[i-1]*.998
                for v in (.17,1.092,tall-.055):
                    line(s,"finger",zed(p,v),zed(q,v),.044 if v>1.2 else .028)
                if tier<=12 or access:
                    for lo,hi in ((.148,1.101),(1.223,tall-.053)):
                        if hi>lo:
                            solid(s,"filter",[zed(q,lo),zed(p,lo),zed(p,hi),zed(q,hi)])
                if access:
                    for v in (1.071,1.224,2.08):
                        line(s,"mullion",zed(p,v),zed(q,v),.021)
                    for u in (-.09,.09):
                        for v in (.203,1.068,1.26,tall-.124):
                            oval(s,"chrome",zed(lerp(p,q,.5+u),v),(.031,.031,.043),8,4)
            if tier<=12:
                q=p-p.normalized()*(.574 if access else .842)
                line(s,"chrome",zed(p,tall-.177),zed(q,tall-.177),.029)
                line(s,"steel",zed(q,tall-.177),zed(p,tall-.725),.02)
        sweep(s,"mullion",points,.145,.104,.208)
        if access:
            support=[p*.998-p.normalized()*.574 for p in points]
            edge(s,"finger",support,tall-.177,.048,10)
            for j,p in enumerate(support):
                if j%2==0:
                    line(s,"satin",zed(p,.051),zed(p,tall-.162),.105,16)
                    for u in (.236,1.06,tall-.207):
                        line(s,"finger",zed(p,u),zed(points[j],u),.034,7)
        if rooms:
            balcony_pool(s,lip)
            pergola(s,-3.671,lip-6.573)
        elif level==124:
            for x in (-8,-4,0,4,8):
                scope(s,x,height_on(path,x)-1.688,x*.064)
            for x in (-6.36,-2.546,2.546,6.36):
                r=height_on(path,x)-4.431
                for u in (-.68,.68):
                    stair(s,"zinc",x+u,r,.281,.092,.473,.394)
                stair(s,"teak",x,r,.484,1.65,.505,.086,0,.023)
        elif level==148:
            for x in (-3.82,0,3.82):
                scope(s,x,height_on(path,x)-1.679,x*.11)
            for x in (-2.2,2.2):
                lounge(s,x,lip-6.04)
        elif tier<=12:
            davit(s,-1.59,lip-4.143,1)
        if tier<=12 or access:
            for x in (-.63,.63):
                r=height_on(new,x)
                a=atan2(height_on(new,x-.31)-height_on(new,x+.31),.62)
                d=local(x,r)+pos(a,.262)
                box(s,"seal",zed(d,1.291),(1.143,.063,2.434),a)
                box(s,"unit2",zed(d+.044*pos(a,1),1.291),(1.017,.031,2.291),a)
                c=d+.137*pos(a,1)-axis(a)*(.304 if x>0 else -.304)
                line(s,"chrome",zed(c,.814),zed(c,1.638),.023,8)
                for v in (.854,1.574):line(s,"steel",zed(c,v),zed(c-.111*pos(a,1),v),.015)
        finish(s,("at-the-top" if access else "sky-lobby" if rooms else "setback-terrace"),
               root,(0,0,z),az,level=level)

# Assembly: pinnacle
def beacon(s,p):
    drum(s,"steel",.089,0,.068,14,p,.01)
    drum(s,"beacon",.068,.065,.17,18,p,.014)
    drum(s,"finger",.072,.165,.183,18,p)
    for a in circle(0,tau,5)[:-1]:
        q=p+pos(a,.073)
        line(s,"steel",zed(q,.035),zed(q,.171),.006,5)

def pinnacle(root):
    palette()
    structure=node("crown",root)
    store={}
    for i in range(9):
        tier=18+i
        z,limit=MAST[i],MAST[i+1]
        body=node("spire-tier",structure,(0,0,z),tier=tier)
        h=limit-z
        ht=h/6
        for a,profile,key in shellparts(tier):
            # Two cladding modules between the deeper structural rings.
            for j in range(6):
                s=skin()
                if key not in store:
                    for m,(p,q) in enumerate(zip(profile,profile[1:])):
                        b=angle(q-p)
                        mid=centre(p,q)
                        f=pos(b,1)
                        w=(q-p).length
                        solid(s,("unit1" if m%5 else "unit2") if tier<24 else "mullion",
                              [p,q,zed(q,1),zed(p,1)])
                        rail=.036 if tier<24 else .014
                        box(s,"backpan",mid+.5*rail*f+.092*UP,(w,.043,.171),b)
                        for u in (.025,.163,.985):
                            box(s,"satin",mid+1.43*rail*f+u*UP,(w+.015,rail*1.6,.022),b)
                        box(s,"mullion",p+.81*rail*f+.5*UP,(2*rail,.092,1.),b)
                        box(s,"finger",p+2.1*rail*f+.5*UP,(2.4*rail,.131,.994),b)
                        box(s,"zinc",mid+.011*f+.901*UP,(w,.034,.022),b)
                stamp(store,body,key,s,"spire-cassettes",(0,0,j*ht),a,(1,1,ht))
        s=skin()
        footprint=loopplan(tier)
        shell(s,"satin",[p*.996 for p in footprint],h-.091,h)
        if tier<24:
            # Welded internal bracing, floor diaphragms and perimeter chords.
            r=(6.51,6.51,6.51,3.63,3.63,3.63)[i]
            axes=[footprint[q]*.906 for q in range(0,len(footprint),3)]
            for k,(p,q) in enumerate(zip(axes,axes[1:]+axes[:1])):
                line(s,"flashing",p,zed(p,h),.127,10)
                for j in range(3):
                    z0,z1=j*h/3,(j+1)*h/3
                    line(s,"zinc",zed(p,z1-.133),zed(q,z1-.133),.098,8)
                    line(s,"zinc",zed(p,z1 if (j+k)%2 else z0),zed(q,z0 if (j+k)%2 else z1),.086)
                if k%3==0:
                    r0=p.normalized()*min(r,p.length)
                    line(s,"zinc",zed(r0,h-.16),zed(p.normalized()*1.04,h-.16),.083)
            a,path,key=shellparts(tier)[tier%3]
            track=[rot(p,a) for p in path[3:-3]]
            for j,p in enumerate(track):
                q=p*.97
                line(s,"mullion",zed(q,h),zed(q,h+.921),.031)
                if j:
                    b=track[j-1]*.97
                    for d in (.17,.463,.9):
                        line(s,"satin",zed(q,h+d),zed(b,h+d),.024)
            if tier%3==2:
                for a in ABC:
                    p=pos(a,min(footprint[k].length for k in range(len(footprint)))*.86,h)
                    beacon(s,p)
        finish(s,"welded-truss",body)
    # Rolled tube with stepped outside diameters and weld bands.
    s=skin()
    for a,b,r in ((623.,779.8,1.05),(779.8,792.,1.05),(792.,804.,.75),
                  (804.,816.,.675),(816.,827.88,.60)):
        drum(s,"mullion",r,a,b,84,bevel=.036)
        for z in between(a,b,max(1,round((b-a)/4.85))):
            ring(s,"satin",r,z,.014,72,6)
        if a>=779:
            drum(s,"finger",r+.029,b-.103,b-.004,72,bevel=.019)
            for t in circle(0,tau,20)[:-1]:
                drum(s,"zinc",.023,b-.009,b+.028,6,pos(t,r-.06))
            for t in ABC:
                line(s,"flashing",pos(t,r,a),pos(t,r,b),.017,7)
    for a in ABC:
        for z,r in ((791.87,.937),(803.91,.697),(815.912,.616)):
            beacon(s,pos(a,r,z+.124))
    finish(s,"telescopic-mast",structure)
    s=skin()
    # Architectural plate and hatch. The air terminal is a separate part.
    drum(s,"satin",.75,827.861,828.,96,bevel=.013)
    finish(s,"summit-platform",structure)
    s=skin()
    ring(s,"zinc",.604,828.,.009,80,6)
    box(s,"gasket",(0,-.064,827.999),(.721,.722,.009),bevel=.003)
    box(s,"flashing",(0,-.064,828.009),(.68,.701,.012),bevel=.004)
    for x in (-.213,.213):
        box(s,"steel",(x,.293,828.011),(.091,.047,.027))
    for i,t in enumerate(circle(0,tau,8)[:-1]):
        p=pos(t,.674)
        drum(s,"steel",.057,827.995,828.051,18,p)
        line(s,"mullion",zed(p,828.017),zed(p,829.021),.023,12)
        if i in (1,5):beacon(s,zed(p,829.021))
    for z in (828.167,828.55,829.02):
        ring(s,"finger",.674,z,.019,96,8)
    for i,t in enumerate(circle(0,tau,28)[:-1]):
        drum(s,"titanium",.012,827.993,828.017,6,pos(t,.728))
    finish(s,"inspection-hatch",structure)
    s=skin()
    p=pt(0,.671)
    drum(s,"finger",.042,828.16,829.36,24,p,.009)
    turn(s,"satin",[(.023,829.31),(.021,829.654),(0,829.8)],24,p)
    finish(s,"air-terminal",structure)

# Assembly: pavilions
def tension_skin(s,h):
    angles=circle(-SPAN,SPAN,36)
    for r in (OUTER,OUTER-1.50):
        for a in angles:
            p=lobby(a,r)
            line(s,"flashing",zed(p,4.51),zed(p,h+.834),.016,8)
        for a,b in zip(angles,angles[1:]):
            p=lobby(a,r)
            q=lobby(b,r)
            solid(s,"screen" if r==OUTER else "filter",
                  [zed(p,4.539),zed(q,4.539),zed(q,h+.846),zed(p,h+.846)])
    # Cable net at the first skin. The strut returns to the second glazing
    # plane with a pair of oblique ties. Joint bosses are individual fasteners.
    levels=circle(4.53,h+.819,11 if h>21 else 9)
    for j,z in enumerate(levels):
        for r in (OUTER,OUTER-1.5):
            edge(s,"steel",[lobby(a,r) for a in angles],z,.021,6)
        for i,a in enumerate(angles):
            f=lobby(a,OUTER,z)
            b=lobby(a,OUTER-1.5,z)
            line(s,"steel",b,f,.021)
            line(s,"finger",f-pos(a,.069),f+pos(a,.051),.073,12)
            line(s,"titanium",f+pos(a,.049),f+pos(a,.063),.029,8)
            if j:
                v=levels[j-1]
                line(s,"anodised",b,lobby(a,OUTER,v),.011,5)
                line(s,"anodised",f,lobby(a,OUTER-1.5,v),.011,5)
                if i in (0,1,2,33,34,35):
                    line(s,"steel",f,lobby(angles[i+1],OUTER,v),.016,6)
                    line(s,"steel",lobby(a,OUTER,v),lobby(angles[i+1],OUTER,z),.016,6)
        if j in (2,3):
            for r in (OUTER-.13,OUTER-1.287):
                edge(s,"mullion",[lobby(a,r) for a in angles],z,.025)
    for a in (SPAN,-SPAN):
        p=lobby(a)
        q=lobby(a,OUTER-1.5)
        solid(s,"screen",[p,q,zed(q,h+.82),zed(p,h+.82)])

def glass_roof(s,h):
    arc=[lobby(a,OUTER-3.4) for a in circle(-SPAN,SPAN,36)]
    sweep(s,"flashing",arc,.347,h-.17,.71)
    for i in range(10):
        a=(i-4.5)*2*asin(1.7/(OUTER-3.4))
        p=lobby(a,OUTER-3.4)
        drum(s,"satin",.293,0,h,36,p,.026)
        drum(s,"chrome",.339,.042,.288,32,p,.028)
        drum(s,"steel",.344,h-.838,h-.319,32,p,.03)
        for v in range(1,int(h/2.5)):
            ring(s,"mullion",.293,2.5*v,.013,30,6,p)
    for t in between(-SPAN,SPAN,72):
        p=lobby(t,OUTER-3.51,h+.031)
        q=lobby(t,OUTER-.032,h+.494)
        beam(s,"satin",p,q,.108,.222)
        beam(s,"finger",p+.119*UP,q+.119*UP,.176,.043)
        x=p.x
        r=ORIGIN+(OUTER-3.46)*cos(t)
        depth=2*(r-CENTER)
        if depth>.052:
            beam(s,"flashing",local(x,r,h+.01),local(x,r-depth,h+.01),.12,.37)
    # Inset elliptical skylight, drainage channels and outer fascia
    shell(s,"mullion",lens(OUTER),h+.687,h+.854)
    shell(s,"zinc",lens(OUTER-.254),h+.843,h+.897)
    shell(s,"satin",lens(OUTER-.464),h+.889,h+.934)
    for r in (OUTER-.048,OUTER-.392):
        edge(s,"finger",lens(r)+[lens(r)[0]],h+.923,.051)
    top=[local(10.52*sin(a),CENTER+5.319*cos(a)) for a in circle(0,tau,96)]
    shell(s,"unit1",top[:-1],h+.921,h+1.018)
    edge(s,"anodised",top,h+1.037,.092,9)
    for x in between(-10.49,10.49,19):
        r=5.36*sqrt(1-(x/10.52)**2)
        stair(s,"flashing",x,CENTER,h+1.026,.061,r*2,.065)
    for v in (-2.693,0,2.693):
        stair(s,"steel",0,CENTER+v,h+1.051,21.04*sqrt(1-(v/5.319)**2),.036,.036)
    # A back wall of curved metal and bronze, connected to the inner lobby.
    path=[flank(a) for a in circle(SPAN,-SPAN,36)]
    for i,(p,q) in enumerate(zip(path,path[1:])):
        if abs(centre(p,q).x)>8:
            solid(s,"unit2",[p,q,zed(q,h+.695),zed(p,h+.695)])
        else:
            solid(s,"atrium",[zed(p,4.2),zed(q,4.2),zed(q,h+.695),zed(p,h+.695)])
        line(s,"satin",p,zed(p,h+.695),.084,10)
        if abs(p.x)<8:
            line(s,"brass-trim",p+.105*pt(0,-1),zed(p+.105*pt(0,-1),h+.675),.035)
    for z in circle(.37,h+.55,8):edge(s,"mullion",path,z,.062)
    for side in (-1,1):
        stair(s,"unit1",side*8,23.7,h/2,.143,13.661,h)
        for r in between(16.98,30.48,9):
            stair(s,"steel",side*8,r,h/2,.26,.099,h)
    stair(s,"mullion",0,23.704,h+.28,16.22,13.661,.575)
    stair(s,"satin",0,23.704,h+.678,16.16,13.63,.242)
    for x in (-5.28,0,5.28):
        stair(s,"sunset",x,24,2.18,4.9,.16,4.36)
        for v in (-1.2,1.2):
            stair(s,"finger",x+v,24.11,1.719,2.29,.116,3.41)
            stair(s,"chrome",x+v,24.18,1.75,.021,.031,3.34)

def entrance_hood(s):
    # Steel cantilever over the kerb. Clear slot at the outermost edge.
    for i,t in enumerate(circle(-SPAN,SPAN,48)):
        p=lobby(t,OUTER-2.86,4.354)
        q=lobby(t,OUTER+5.38,4.886)
        beam(s,"zinc",p,q,.089,.193)
        beam(s,"finger",p-.094*UP,q-.094*UP,.162,.039)
        beam(s,"satin",p+.094*UP,q+.094*UP,.162,.039)
        if i:
            for a,b,k in ((0,.849,"cladding"),(.85,1,"filter")):
                u,v=lerp(p,q,a),lerp(p,q,b)
                left=lerp(prev,last,a)
                right=lerp(prev,last,b)
                solid(s,k,[left,right,v,u])
                solid(s,k,[left+.055*UP,u+.055*UP,v+.055*UP,right+.055*UP])
        prev,last=p,q
    for r,z in ((OUTER-2.66,4.37),(OUTER+4.126,4.806),(OUTER+5.38,4.89)):
        path=[lobby(t,r) for t in circle(-SPAN,SPAN,96)]
        sweep(s,"finger",path,.097,z,.282)
        edge(s,"pin",path,z-.154,.019)
    # Bronze portal registers and three revolving doors.
    for a in (-.223,0,.223):
        p=lobby(a,OUTER-1.587)
        for z in (.065,3.105):
            drum(s,"flashing",1.691,z-.052,z+.052,48,p,.02)
        ring(s,"pin",1.611,3.012,.022,48,6,p)
        line(s,"chrome",p,zed(p,3.112),.072,14)
        for b in (a+pi/2,a-pi/2):
            path=arcpoints(1.661,b-.871,b+.871,16,p)
            for v in (.127,1.132,2.958):
                edge(s,"brass-trim",path,v,.031)
            shell(s,"screen",path,.094,3.09,False)
            for v in (path[0],path[-1]):line(s,"steel",v,zed(v,3.11),.045)
        for b in circle(a+.492,a+tau+.492,4)[:-1]:
            q=p+pos(b,1.588)
            solid(s,"filter",[zed(p,.167),zed(q,.167),zed(q,2.998),zed(p,2.998)])
            for z in (.171,1.095,2.962):
                line(s,"chrome",zed(p,z),zed(q,z),.029,7)
            line(s,"mullion",zed(q,.119),zed(q,3.08),.036)
    for a,b in zip(circle(-SPAN,SPAN,28),circle(-SPAN,SPAN,28)[1:]):
        p,q=lobby(a,OUTER-1.51),lobby(b,OUTER-1.51)
        z=3.126 if abs(a+b)<.63 else .035
        solid(s,"screen",[zed(p,z),zed(q,z),zed(q,4.612),zed(p,4.612)])
        line(s,"finger",zed(p,z),zed(p,4.602),.052)
        for v in (z,3.126,4.23):line(s,"satin",zed(p,v),zed(q,v),.061,8)
    # Ceiling downlights.
    for a in between(-SPAN,SPAN,30):
        for r in (OUTER-.56,OUTER+2.61):
            z=4.463+(r-OUTER)*.064
            drum(s,"satin",.112,z-.042,z+.045,16,lobby(a,r))
            drum(s,"pin",.086,z-.059,z+.037,16,lobby(a,r))

def pavilions(root):
    palette()
    cabs={}
    lids={}
    awning={}
    for a,grade,h in GATES:
        body=node("cable-pavilion",root,(0,0,grade),a,elevation=grade)
        s=skin()
        if h not in cabs:tension_skin(s,h)
        stamp(cabs,body,h,s,"double-cable-net")
        s=skin()
        if h not in lids:glass_roof(s,h)
        stamp(lids,body,h,s,"ten-column-roof")
        s=skin()
        if not awning:entrance_hood(s)
        stamp(awning,body,"hood",s,"kerbside-canopy")

# Assembly: base_wings
def podium_path(index):
    controls=(
        [(15.24205,8.8),(15.379,24),(15.96,32),(15.62,42.6),(13.59,50.8),
         (15.28,59.2),(14.78,66.29),(12.61,73.32),(8.38,80.791),(4.87,85.016),(0,90)],
        [(15.24205,8.8),(15.21,15.46),(14.94,28.95),(14.47,38.52),(13.08,45.84),
         (12.61,51.71),(12.86,56.11),(10.35,62.539),(4.985,68.651),(0,72)],
        [(15.24205,8.8),(14.96,16.113),(13.934,25.21),(13.77,30.8),(12.213,37.12),
         (12.263,42.5),(12.146,49.06),(9.52,54.34),(4.32,60.012),(0,63)])
    half=spaced([local(-x,r) for x,r in curve(controls[index],9)],(57,46,39)[index])
    return half+[pt(-p.x,p.y) for p in half[-2::-1]]

def podium_facade(s,path,k):
    levels=((.035,6.,10.,14.,18.),(18.,22.,26.),(26.,30.,34.))[k]
    for i,(p,q) in enumerate(zip(path,path[1:])):
        a=angle(q-p)
        tangent=axis(a)
        c=centre(p,q)
        u=pos(a,1)
        w=(q-p).length
        for j,(z,top) in enumerate(zip(levels,levels[1:])):
            ht=top-z
            m=zed(c,(z+top)*.5)
            # Wide support fins appear in alternate paired bays. Their ends
            # turn around the corner rather than stopping in the glazing.
            key="unit"+str((i%3)+1) if z>6 else "atrium"
            solid(s,key,[zed(p,z),zed(q,z),zed(q,top),zed(p,top)])
            box(s,"backpan",zed(c,z+.461)+.06*u,(w,.114,.793),a)
            for h in (.018,.231,.842,ht-.127):
                box(s,"satin",zed(c,z+h)+.083*u,(w,.087,.034),a)
            if k==0 and z>0 and i%2==0:
                box(s,"mullion",m+.074*u,(w*.817,.021,ht-.111),a)
                for v in (-.346,.346):
                    box(s,"finger",m+.146*u+v*w*tangent,(.064,.185,ht-.022),a)
            if k>0 and j==1:
                # Alternating open-backed and glazed strips, behind fins.
                box(s,"titanium",m+.031*u,(w*.99,.053,ht*.694),a)
                for h in between(.956,ht-.288,6):
                    box(s,"anodised",zed(c,z+h)+.142*u,(w,.276,.061),a,0,.124)
        z,top=levels[0],levels[-1]
        lo=zed(p,z)
        hi=zed(p,top)
        line(s,"mullion",lo,hi,.081,12)
        if i%2==0:
            line(s,"finger",lo+u*.211,hi+u*.211,.107,14)
            for h in levels[1:]:
                box(s,"chrome",zed(p,h-.196)+.192*u,(.29,.436,.097),a)
            box(s,"satin",centre(lo,hi)+.075*u,(.108,.277,top-z),a)
        else:
            box(s,"satin",centre(lo,hi)+.07*u,(.067,.142,top-z),a)
    for z in levels[1:]:
        sweep(s,"satin",path,.246,z-.109,.219)
        edge(s,"finger",path,z+.012,.026,7)
    outline=path+[pt(0,0)]
    shell(s,"zinc",[v*.999 for v in outline],top-.21,top+.028)
    shell(s,"marble",[v*.994 for v in outline],top+.025,top+.056)

def inner_curve(s,points,r,h):
    # Low parapet and perforated-steel plant screen.
    sweep(s,"satin",points,.356,h+.251,.46)
    for z in (.101,.512,2.966,3.138):
        sweep(s,"finger",points,.136,h+z,.109)
    for i,p in enumerate(points):
        b=p-p.normalized()*.211
        if i%2==0:
            line(s,"steel",zed(p,h),zed(p,h+3.185),.071,12)
            for z in (1.68,2.911):
                line(s,"mullion",zed(p,h+z),zed(b,h+z),.034)
        if i:
            q=points[i-1]
            solid(s,"filter",[zed(q,h+.34),zed(p,h+.34),zed(p,h+3.104),zed(q,h+3.104)])
            if -p.y>r:
                for z in (.621,1.406,2.012):
                    line(s,"anodised",zed(p,h+z),zed(q,h+z),.022)
    for j in (-1,1):
        p=local(j*9.4,r-5.773,h) if r>74. else local(j*2.653,r+2.388,h)
        box(s,"zinc",zed(p,.666),(2.329,1.817,1.121))
        box(s,"satin",zed(p,1.22),(2.394,1.924,.133))
        for x in (-.54,.54):
            q=p+pt(x,0,1.257)
            drum(s,"vent",.438,0,.047,32,q)
            for a in circle(0,tau,8)[:-1]:
                box(s,"flashing",q+pos(a,.214,.062),(.086,.356,.021),a+.236)
            for radius in (.126,.225,.323,.425):ring(s,"satin",radius,.097,.012,28,6,q)
            drum(s,"zinc",.091,0,.106,24,q)
        for v in between(.197,1.134,8):
            box(s,"flashing",zed(p,v)+pt(0,-.938),(2.126,.083,.04))

def flyroof(s,path,k,top):
    # Continuously turning parapet, planting and a pointed recess aligned
    # with the petal's spine. Heights are relative to the terrace surface.
    stream=[3801+k]
    z=top+.061
    for side in (-1,1):
        row=[p for p in path if p.x*side>=0 and -p.y>(47.,52.,40.)[k]]
        for d,w,t in ((.81,.27,"ground"),(1.57,.83,"cedar"),(2.18,.18,"lightstone")):
            ps=[p*(1-d/p.length) for p in row]
            # Move towards the centre of the lobe as well as the core.
            qs=[pt(p.x*(1-.082*d),p.y) for p in ps]
            sweep(s,t,qs,w,z+.13,.25)
        for p in row[1:-1]:
            q=pt(p.x*.857,p.y+1.655)
            for n in (-1,1):
                oval(s,"foliage"+str(round(sample(stream,0,4))),q+pt(n*.122,0,z+.379),
                     (.428,.573,sample(stream,.198,.483)),9,4,.144)
    if k==0:
        pond=[]
        for side in (-1,1):
            data=[(0,73.122),(3.65,72.568),(6.017,74.22),(4.76,78.24),(2.6,81.324),(0,83.547)]
            half=[local(side*x,r) for x,r in curve(data,6)]
            pond+=half[:-1] if side<0 else half[-1:0:-1]
        shell(s,"zinc",pond,z-.011,z+.127)
        shell(s,"water",pond,z+.116,z+.203)
        edge(s,"coping",pond+pond[:1],z+.237,.109,9)
        for x in (-1.91,0,1.91):
            for radius in (.338,.631,.866):
                ring(s,"spa",radius,z+.203,.019,32,5,local(x,76.664))
    elif k==1:
        arch=[local(4.24*sin(t),61.742-1.42*abs(sin(t))+1.898*cos(t)) for t in circle(0,tau,64)[:-1]]
        shell(s,"satin",arch,z-.012,z+.166)
        shell(s,"spa",arch,z+.159,z+.201)
        edge(s,"satin",arch+arch[:1],z+.219,.068)
    for p in path:
        if -p.y>(42.,50.,39.)[k]:
            p=p*.998
            drum(s,"satin",.079,top+2.511,top+3.174,12,p)

def base_wings(root):
    palette()
    group=node("petal-podium",root)
    cache={}
    for k,(r,top) in enumerate(((90.,18.),(72.,26.),(63.,34.))):
        s=skin()
        path=podium_path(k)
        podium_facade(s,path,k)
        points=[p for p in path if -p.y>(42,50,39)[k]]
        inner_curve(s,points,(75.4,63.451,52.2)[k],top)
        flyroof(s,path,k,top)
        for a in ABC:stamp(cache,group,k,s,"stepped-wing",origin,a)
    # Fixed joints along the spine of the terraces and vertical covers.
    for a in TIPS:
        s=skin()
        for j in (-1,1):
            line(s,"satin",local(j*.082,17.612,.031),local(j*.082,17.612,34.),.067,10)
        finish(s,"core-joint",group,origin,a)

# Assembly: approaches
def outline(t):
    return 85.5-11.7*cos(3*t)

def ribbon_strip(s,key,pp,qq,z):
    for p,q,u,v in zip(pp,pp[1:],qq,qq[1:]):
        checker(s,key,[zed(p,z),zed(u,z),zed(v,z),zed(q,z)])

def petal_grade(i,t,r):
    # The pavilions meet three arrival levels. Blend only behind the
    # protected forecourts and under the footprint of the podium.
    h=GATES[i][1]
    h2=GATES[(i+(1 if t>=0 else -1))%3][1]
    k=max(0,min(1.,(abs(t)/DEG-38)/44))
    z=h+(h2-h)*k*k*(3-2*k)
    w=min(1,r/18.)
    return z*w+5.28*(1-w)

def datum(s,i):
    edgepoints=[]
    outer=[]
    for t in circle(-pi/3,pi/3,120):
        rad=outline(t)
        u=pos(t,1)
        chain=[u*r+UP*petal_grade(i,t,r) for r in (0,18.,57.,76. if rad>80. else 69.,rad-1.64,rad-.24,rad)]
        edgepoints.append(chain)
        outer.append(chain[-1])
    for j,(l,r) in enumerate(zip(edgepoints,edgepoints[1:])):
        solid(s,"ground",[l[0],l[1],r[1]])
        for k in range(1,6):
            col="ground" if k==5 else "marble" if k==4 else "granite"
            checker(s,col,[l[k],l[k+1],r[k+1],r[k]])
        p=l[-1]
        q=r[-1]
        v=pt(q.x,q.y)
        u=pt(p.x,p.y)
        checker(s,"riser" if j%4 else "ground",[u,v,q,p])
        solid(s,"riser",[pt(0,0),v,u])
    for t in circle(-pi/3,pi/3,30)[:-1]:
        a=pos(t,18,petal_grade(i,t,18)+.008)
        b=pos(t,outline(t)-.25,petal_grade(i,t,outline(t)-.25)+.008)
        if abs(t)<.667:beam(s,"ground",a,b,.027,.011)
    tube(s,"lightstone",[p-pt(0,0,.044) for p in outer],.035,7)

def lamppost(s):
    drum(s,"titanium",.164,0,.144,18,bevel=.013)
    taper(s,"zinc",[pt(0,0,.082),pt(0,0,3.36),pt(0,0,4.21)],.074,.04,10)
    line(s,"zinc",pt(0,0,4.17),pt(0,.727,4.258),.039,8)
    oval(s,"titanium",(0,.77,4.293),(.131,.329,.076),14,7)
    oval(s,"pin",(0,.79,4.253),(.113,.292,.046),13,6)

def dropoff(s):
    # A clipped portion of the three porte-cochere loops. Two bands of
    # hand-set stone mark the curb with a stainless bollard line inside it.
    bends=[]
    for r in (32.19,35.81,39.43):
        median=[lobby(a,r) for a in circle(0,.426,28)]
        route=curve([median[-1],local(.57*r,.81*r+ORIGIN),
                     local(26.84+(r-35.81)*.31,51.48+.926*(r-35.81)),
                     local(31.63-(r-35.81)*.857,55.772+.408*(r-35.81)),
                     local(35.476-(r-35.81)*.884,62.85+.402*(r-35.81)),
                     local(39.495-(r-35.81)*.859,69.751+.291*(r-35.81))],9)
        median.extend(Vector(p) for p in route[1:])
        bends.append([pt(-p.x,p.y) for p in median[:0:-1]]+median)
    ribbon_strip(s,"tarmac",bends[0],bends[1],.033)
    ribbon_strip(s,"tarmac",bends[1],bends[2],.033)
    for j in (0,2):
        path=bends[j]
        sweep(s,"lightstone",path,.293,.089,.155)
        sweep(s,"zinc",path,.126,.168,.013)
    for radius in (30.09,30.38,31.829,41.79,42.14):
        sweep(s,"riser",[lobby(t,radius) for t in circle(-.519,.519,60)],.083,.063,.035)
    for i,v in enumerate(circle(-.583,.583,20)):
        if abs(v)<.073:continue
        p=lobby(v,31.117)
        drum(s,"titanium",.122,.01,.084,20,p,.009)
        drum(s,"chrome",.091,.073,.876,22,p,.017)
        for z in (.71,.799):ring(s,"pin",.092,z,.015,18,6,p)
        drum(s,"flashing",.101,.869,.909,20,p,.012)
    for x in between(-2.14,2.14,7):
        stair(s,"granite",x,58.914,.041,.341,6.81,.01)
    for t in (-.382,.382):
        p=lobby(t,28.474)
        for v in (-1.46,1.46):
            q=p+axis(t)*v
            box(s,"titanium",zed(q,.357),(.196,.237,.684),t,.038)
        for v in between(-.27,.27,5):
            box(s,"teak",p+pos(t,v,.708),(3.741,.092,.074),t,.016)
    # Paving in front of each three-door group.
    for radius in between(25.3,31.65,10):
        edge(s,"ground",[lobby(a,radius) for a in circle(-.754,.754,58)],.026,.012)
    for t in circle(-.72,.72,38):
        beam(s,"ground",lobby(t,24.811,.031),lobby(t,31.74,.031),.025,.021)

def plantings(s):
    # Clipped parterres. Keep the radial walk between the pavilions clear.
    for side in (-1,1):
        bank=[(4.6,64.38),(9.13,63.97),(17.876,60.97),(23.745,58.87),
              (28.02,60.01),(32.119,65.001),(36.,71.678),(27.37,71.843),
              (18.12,70.224),(11.22,69.041),(4.72,66.237)]
        bank=bank if side<0 else list(reversed(bank))
        loop=[local(side*x,r) for x,r in curve(bank[-1:]+bank+bank[:2],6)[6:-6]]
        shell(s,"understory",loop[:-1],.016,.323)
        sweep(s,"coping",loop,.239,.228,.456)
        loop2=[local(side*x,r) for x,r in ((5.7,65.2),(11.51,64.735),(18.715,63.132),
                                          (25.323,62.07),(30.602,65.89),(33.871,70.461))]
        sweep(s,"turf",[Vector(p) for p in curve(loop2,6)],1.634,.388,.167)
        # Wing walks and dark linear water channels.
        a=.643*side
        for r in (67.83,72.64,78.22):
            p=pos(a,r)
            oval(s,"understory",p+pt(0,0,.394),(1.557,1.478,.388),16,6)
        for radius in (66.73,68.74):
            path=arcpoints(radius,.166*side,.371*side,36)
            sweep(s,"ground",path,.434,.342,.269)
            sweep(s,"spa",path,.326,.471,.029)

def parterres(s,i):
    # The outer tips of the three concourses follow a ruled surface.
    # Keep the base of the planters attached to the changing grade.
    stream=[170+i]
    for side in (-1,1):
        controls=[(.714,.724,57.),(.685,.754,62.),(.68,.781,68.),
                  (.681,.823,74.),(.694,.872,79.),(.712,.914,83.),
                  (.771,.952,88.),(.85,.974,91.),(.913,.952,92.62)]
        rows=[]
        for a,b,r in curve(controls,5):
            row=[]
            for t in circle(a,b,15):
                p=pos(t*side,r,petal_grade(i,t*side,r))
                row.append(p)
            rows.append(row)
        for j,(l,r) in enumerate(zip(rows,rows[1:])):
            for k in range(15):
                h=.15 if k in (4,10) else .293
                key="lightstone" if k in (4,10) else "cedar" if k<5 else "understory" if k>9 else "turf"
                band=[l[k],r[k],r[k+1],l[k+1]]
                checker(s,key,[zed(p,h) for p in band[::side]])
                if k in (4,10):
                    for m in (k,k+1):
                        checker(s,"ground",[zed(l[m],h),zed(r[m],h),zed(r[m],.299),zed(l[m],.299)])
                if k in (1,3,6,8,9,12,14) and j%2==0:
                    p=centre(l[k],r[k+1])
                    w=sample(stream,.244,.597)
                    oval(s,"foliage"+str(round(sample(stream,.2,2 if k>10 else 4))),
                         zed(p,.536),(w,w*.94,sample(stream,.298,.489)),8,4,.157)
        border=[r[0] for r in rows]+rows[-1][1:]+[r[-1] for r in rows[-2::-1]]+rows[0][-2::-1]
        for p,q in zip(border,border[1:]):
            beam(s,"ground",zed(p,.193),zed(q,.193),.267,.38)
            beam(s,"coping",zed(p,.394),zed(q,.394),.283,.078)

def approaches(root):
    palette()
    cache={}
    lamps={}
    for i,(az,grade,h) in enumerate(GATES):
        s=skin()
        datum(s,i)
        finish(s,"court-grade",root,origin,az)
        s=skin()
        parterres(s,i)
        finish(s,"wing-gardens",root,origin,az)
        s=skin()
        if not cache:
            dropoff(s)
            plantings(s)
        stamp(cache,root,"main",s,"arrival-court",(0,0,grade),az)
        for t in (-.618,-.424,-.173,.173,.424,.618):
            s=skin()
            if not lamps:lamppost(s)
            stamp(lamps,root,1,s,"lamp",pos(az+t,66.399,grade),az+t)

# Assembly: planting
def date_palm(stream):
    s=skin()
    # Scale diamond-shaped leaf bases down the slightly leaning trunk.
    phase=sample(stream,0,tau)
    def stem(v):return pt(.247*sin(v*pi*.63),.088*v*v,6.03*v)
    rows=[]
    for j in range(58):
        u=j/57
        p=stem(u)
        r=.162+.079*(1-u)**6+.085*u**9
        rows.append(arcpoints(r,0,tau,14,p)[:-1])
        for i,a in enumerate(circle(j*2.39996,j*2.39996+tau,7)[:-1]):
            b=p+pos(a,r-.011)
            lip=p+pos(a,r+.038,.145)
            m=b+.045*pos(a,1)+.092*UP
            l,rp=b-.076*axis(a)+.05*UP,b+.076*axis(a)+.05*UP
            for v,w in ((b,rp),(rp,lip),(lip,l),(l,b)):solid(s,"cedar" if j%4 else "bark",[v,w,m])
    loft(s,"bark",rows,caps=True)
    for j in range(34):
        a=j*2.39996+phase
        h=3.16*(j/33)**1.188-1.29
        w=sample(stream,2.33,3.34)*(1-.689*(j/33)**3)
        start=stem(.924+.083*j/33)
        f=pos(a,1)
        side=axis(a)
        path=[]
        for t in circle(0,1,32):
            blade=start+f*(w*t)+UP*(h*t+(.68+1.99*w/3.)*t*(1-t))
            path.append(blade)
            if t<.13:continue
            for b in (-1,1):
                length=sample(stream,.46,.721)*(sin(pi*t*.976)**.417)
                q=blade+length*(f*.635+side*.829*b+UP*(.274-.777*t))
                n=blade+.059*f
                rib=lerp(blade,q,.485)+UP*.093+side*(.029*b)
                m=lerp(n,q,.488)+UP*.071+side*(.039*b)
                k="foliage"+str(min(5,j//10+(1 if b>0 else 0)))
                if b>0:
                    solid(s,k,[blade,n,m,rib])
                    solid(s,k,[rib,m,q])
                else:
                    solid(s,k,[n,blade,rib,m])
                    solid(s,k,[m,rib,q])
        taper(s,"foliage2",path,.046,.008,5)
    return s

def low_palm(stream):
    s=skin()
    oval(s,"foliage0",(0,0,.289),(.516,.49,.252),12,6,.16)
    for t in circle(0,tau,39)[:-1]:
        w=sample(stream,.379,.885)
        r=pos(t,w)
        h=sample(stream,.442,.97)
        p=pt(0,0,.174)
        u=axis(t)*.061
        tip=p+r+.665*h*UP
        m=p+r*.524+h*UP
        for i in (-1,1):
            a=m+u*i-.077*UP
            solid(s,"foliage"+str(round(sample(stream,1,4))),[p,m,a] if i<0 else [p,a,m])
            solid(s,"foliage2" if i<0 else "foliage4",[m,tip,a] if i<0 else [m,a,tip])
    return s

def planting(root):
    palette()
    cache={}
    trees=[]
    stream=[34057]
    for a,grade,_ in GATES:
        for side in (-1,1):
            for x,r in ((8.8,66.47),(15.39,65.35),(21.687,63.198),(27.8,64.01),(32.487,68.888)):
                s=skin()
                if "palm" not in cache:s=date_palm(stream)
                stamp(cache,root,"palm",s,"date-palm",local(side*x,r,grade+.285,a),
                      sample(stream,0,tau),sample(stream,.897,1.17))
            for d in (.573,.628):
                for radius in (58.24,62.82,68.12,73.13,77.341):
                    r=radius+sample(stream,-1,1)
                    p=pos(a+d*side,r,grade)
                    trees.append((p.x,p.y,p.z,sample(stream,4.2,6.48),sample(stream,0,tau),False))
            for x,r in ((11.9,67.12),(18.53,66.92),(23.74,66.9),(30.22,69.63),
                        (21.63,40.92),(23.94,43.58),(29.61,45.86)):
                for j in range(8):
                    s=skin()
                    if "fern" not in cache:s=low_palm(stream)
                    p=local((x+1.479*sin(j*2.4))*side,r+.775*cos(j*2.4),grade+(.308 if r>60 else 0),a)
                    stamp(cache,root,"fern",s,"cycad",p,sample(stream,0,tau),sample(stream,.645,1.193))
    grove(root,trees,3)
