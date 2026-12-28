"""Taj Mahal • riverfront mausoleum and the north arm of the charbagh.

Metres. North is +Y. All z ordinates in the mausoleum sections start at the
red terrace. The exposed north bank gives the scene its own lower origin.
Koch/Barraud dimensional survey, Balasubramaniam Table 2 and Rihal Fig 3.
The stone layout and every inlay here are original exterior reconstructions.
"""

finishes.update({
    "milk":("fff8e9",.029,.318),"ivory":("efe6d5",.029,.333),"honey":("e4d6be",.03,.365),
    "ivory2":("f1ecdf",.023,.352),"pearl":("f5efe7",.03,.317),"warm":("eae0d1",.03,.371),
    "fog":("d9d3cb",.03,.382),"sugar":("e8e5dd",.021,.342),"sand":("ccbb9f",.04,.409),
    "cream":("f9f2e2",.03,.325),"line":("a6947d",.04,.535),"mastic":("837869",.03,.497),
    "cut":("c6bca9",.021,.414),"cove":("ae9e86",.03,.431),"groove":("6a6154",.04,.545),
    "ochre":("d79e41",.116,.365),"nephrite":("335851",.055,.312),
    "carnelian":("9c4125",.067,.292),"jasper":("762e26",.037,.331),
    "onyx":("342f2c",.071,.34),"lapis":("273840",.059,.306),
    "bronze":("6e4929",.78,.413),"gilt":("b1894c",.796,.343),"fillet":("8a633e",.703,.345),
    "bolt":("3c3630",.694,.43),"silvered":("c7b39c",.47,.429),"teak":("665044",.067,.62),
    "lattice":("473932",.092,.725),"recess":("2d2622",.082,.701),
    "clay":("994b37",.019,.704),"red":("a05343",.02,.682),"rose":("ae6352",.028,.63),
    "oxide":("804132",.019,.711),"dusk":("8d4536",.027,.688),"rust":("67382e",.026,.766),
    "siena":("b97158",.023,.62),"buff":("d3a57d",.047,.588),"blush":("d79376",.018,.71),
    "sun":("edbc57",.023,.578),"saffron":("c67716",.029,.537),
    "patina":("698477",.417,.451),"charbagh-water":("648e86",.375,.141),
    "edge-water":("5f8276",.315,.229),"sod":("768649",.017,.91),
    "herb":("6d803f",.018,.89),"moss":("697646",.016,.89),"shaded":("505e36",.01,.91),
})
WHITE=("milk","ivory","ivory2","pearl","cream","warm","cream","sugar","ivory","pearl","ivory2","honey","fog")
RED=("rose","red","clay","dusk","rose","siena","red","clay")
BANK=8.70
FOOT=5.60
PAD=47.845
BASE=6.42
FACE=28.45
EDGE=21.466
FRAME=11.359
PORTAL=28.897
FENCE=28.563
DECK=27.397
PEAK=33.536
SPRING=40.77
RIM=64.27
TIP=73.57
SPIRE=47.009
CHHATRI=16.398
NORTH=55.945
BASIN=204.10
GRASS=7.17
BAY=(EDGE+FRAME)/2
CANT=(FACE-EDGE)/sqrt(2)
SQ=(FACE+EDGE)/sqrt(2)

def stone(seed,keys=WHITE):
    return keys[int(sample(seed)*len(keys))]

def court(root,label):
    return node(label,root,(0,0,BANK))

def quad4(s,title,parent,az=0,r=0,z=0,x=0):
    src=finish(s,title,parent,radial(az,r,z,x),az)
    for i in range(1,4):
        a=az+i*pi/2
        repeat(src,parent,radial(a,r,z,x),a)
    return src

def beside(s,title,parent,r=0,x=0,z=0):
    src=quad4(s,title,parent,0,r,z,x)
    for i in range(4):
        a=i*pi/2
        repeat(src,parent,radial(a,r,z,-x),a)
    return src

def panel(s,key,poly,y,deep=0):
    # Elevation in local X,Z. The outdoor face points along -Y.
    a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(poly,poly[1:]+poly[:1]))
    if a<0: poly=poly[::-1]
    if deep>0:
        loft(s,key,[[(x,t,z) for x,z in poly] for t in (y+deep,y)],smooth=False,caps=True)
    else:
        solid(s,key,[(x,y,z) for x,z in poly])

def stroke(s,key,xz,y,w,closed=False):
    # A cut ribbon in the facing stone. Rounded terminations on fine branches.
    rows=[]
    for i,(x,z) in enumerate(xz):
        p=xz[i-1] if closed or i else xz[0]
        q=xz[(i+1)%len(xz)] if closed or i+1<len(xz) else xz[-1]
        a=atan2(q[1]-p[1],q[0]-p[0])
        d=(w[i] if isinstance(w,list) else w)/2
        rows.append([(x-u*sin(a),y,z+u*cos(a)) for u in (d,-d)])
    loft(s,key,rows+([rows[0]] if closed else []),False,False)

def cartouche(s,key,x,y,z,w,h,b=.025,deep=0):
    for d in (-1,1):
        rect(s,key,x-w/2,y,z+d*h/2-b/2,x+w/2,y+deep,z+d*h/2+b/2) if deep else panel(s,key,[(x-w/2,z+d*h/2-b/2),(x+w/2,z+d*h/2-b/2),(x+w/2,z+d*h/2+b/2),(x-w/2,z+d*h/2+b/2)],y)
        if deep:
            box(s,key,(x+d*w/2,y+deep/2,z),(b,deep,h-b))
        else:
            panel(s,key,[(x+d*w/2+dx,z+dz) for dx,dz in ((-b/2,-h/2+b/2),(b/2,-h/2+b/2),(b/2,h/2-b/2),(-b/2,h/2-b/2))],y)

def ogee(cx,w,lo,hi,n=21):
    # Two smoothly joined arc families on each half, pointed at the crown.
    def half(t):
        return (w*(1-1.044*t*t+.044*t**3),lo+(hi-lo)*(1.51*t-.802*t*t+.292*t**3))
    half_pts=[half(j/n) for j in range(n+1)]
    return [(cx-x,z) for x,z in half_pts]+[(cx+x,z) for x,z in half_pts[-2::-1]]

def niche(s,key,x,y,z,w,h,clr="line"):
    path=ogee(x,w/2,z+.607*h,z+h,8)
    panel(s,key,[(x-w/2,z)]+path+[(x+w/2,z)],y)
    stroke(s,clr,[(x-w/2,z)]+path+[(x+w/2,z)],y-.009,.029*w)
    stroke(s,"milk",[(x-w*.45,z)]+ogee(x,.45*w,z+.6*h,z+.928*h,8)+[(x+w*.45,z)],y-.013,.036*w)

def shard(s,key,x,y,z,u,v,wide,bow=0):
    # Two-sided taper along a bent petal centre line.
    q=hypot(u,v)
    if q<.0001: return
    a,b=-v/q,u/q
    poly=[]
    for t,p in ((0,0),(.32,.88),(.63,.99),(.83,.62),(1,0),(.76,-.61),(.47,-.94),(.19,-.62)):
        off=p*wide+4*t*(1-t)*bow
        poly.append((x+u*t+a*off,z+v*t+b*off))
    panel(s,key,poly,y)

def medallion(s,x,y,z,r,n=8,key="jasper",az=0):
    for i in range(n):
        a=az+i*tau/n
        shard(s,key,x,y,z,r*cos(a),r*sin(a),r*.91*pi/(2*n),r*.032)
    panel(s,"ochre",[(x+.222*r*cos(t),z+.222*r*sin(t)) for t in circle(0,tau,n)[:-1]],y-.004)

def ashlar(s,x1,x2,y,z1,z2,w,h,stream,deep=.14,keys=WHITE,gap=.009):
    count=max(1,round((z2-z1)/h))
    zv=circle(z1,z2,count)
    for j in range(count):
        x=x1
        while x<x2-.0001:
            u=min(x2,x+w*sample(stream,.69,1.4)*(.55 if j%2 and x==x1 else 1))
            if x2-u<.46*w: u=x2
            rect(s,stone(stream,keys),x+gap/2,y+sample(stream,0,.005),zv[j]+gap/2,u-gap/2,y+deep,zv[j+1]-gap/2)
            x=u

def onion_radius(z):
    t=z-SPRING
    if t<=15.51:
        return .85+sqrt(13.44**2-(t-5.17)**2)
    # Tangent transition from the survey section to the lotus.
    dz=t-15.51
    return .85+sqrt(13.44**2-10.34**2)-1.204*dz+.005*dz**2

def blocks(s,seed,profile,z1,z2,rows,width,n,grout=.014,lean=0):
    def radius(z):
        if profile=="bulb": return onion_radius(z)
        if profile=="collar": return 13.26
        if profile=="shaft": return 2.825-(z-FOOT)*.027
        r,shift=profile
        return sqrt(max(.01,r**2-(z-shift)**2))
    # Blocks keep the analytic profile. A recessed bedding course closes the
    # narrow joints, even below an overhanging bulb. Optional diagonal lean.
    def p(a,z,r):
        x,y,_=radial(a,r,z)
        return x+lean*(z-FOOT),y-lean*(z-FOOT),z
    grid=circle(z1,z2,rows)
    for j,(a,b) in enumerate(zip(grid,grid[1:])):
        r=radius((a+b)/2)
        num=max(8,round(r*tau/width*sample(seed,.93,1.07)))
        step=tau/num
        phase=sample(seed,0,step)
        idx=[phase+step*(i+sample(seed,-.138,.138)) for i in range(num)]
        idx.append(idx[0]+tau)
        for k in range(num):
            u,v=idx[k]+grout*.5/r,idx[k+1]-grout*.5/r
            key=stone(seed)
            dr=sample(seed,0,.005)
            steps=6 if abs(radius(b)-radius(a))>.42*(b-a) else 3 if r>3 else 2
            zs=circle(a+grout*.5,b-grout*.5,steps)
            phis=circle(u,v,n)
            loft(s,key,[[p(t,z,radius(z)+dr) for t in phis] for z in zs],False)
        phis=circle(0,tau,max(96,n*num))[:-1]
        loft(s,"mastic",[[p(t,z,radius(z)-.0175) for t in phis] for z in circle(a,b,3)])

def lantern(s,z,t,r,key="bronze",moon=False):
    # Turned finial with piped joints and fluted lotus buds.
    h=t-z
    def curve_rz(rz):
        return [(r*a,z+h*b) for a,b in rz]
    turn(s,key,curve_rz([(0,.0),(.29,.0),(.061,.14),(.056,.52),(.046,.74),(.026,.946),(.022,.985),(0,1)]),52)
    seq=[(.088,.177,.28),(.318,.295,.338),(.632,.158,.241),(.852,.071,.107)] if moon else [(.083,.215,.322),(.339,.289,.295),(.622,.163,.198)]
    for j,(mid,q,m) in enumerate(seq):
        prof=[]
        for k in range(1,24):
            a=pi*k/24
            prof.append((r*m*(sin(a)**.965)*(1+.16*cos(a)),z+h*(mid-q*.5*cos(a))))
        loft(s,key,[[radial(a,d*(1+.012*cos(a*14)),b) for a in circle(0,tau,84)[:-1]] for d,b in prof])
        for direction in (-1,1):
            at=z+h*(mid+direction*q*.468)
            ring(s,"gilt",r*m*.37,at,min(.046,.017*r),62,7)
    if moon:
        for mid in (.185,.505,.748,.791,.926):
            turn(s,key,curve_rz([(.05,mid-.042),(.123,mid-.009),(.123,mid+.009),(.043,mid+.035)]),54)
        for d in (-1,1):
            path=[(d*1.12*sin(a),0,z+h*.78+1.00*(1-cos(a))) for a in circle(-.07,1.62,27)]
            tube(s,key,path,[.185*(1-(i/27)**2)+.012 for i in range(28)],17)
            taper(s,key,curve([(0,0,t-.67),(.134*d,0,t-.441),(.212*d,0,t-.489),(.229*d,0,t-.561)],4),.067,.013,9)
        turn(s,key,[(.069,t-.442),(.154,t-.339),(.112,t-.267),(0,t)],42)
    else:
        turn(s,key,curve_rz([(.021,.714),(.113,.749),(.094,.792),(.126,.801),(.01,.991),(0,1)]),32)

def scallop(s,key,n,ri,ro,z1,z2,p=0):
    angles=[p+j*tau/n for j in range(n)]
    loft(s,key,[[radial(a,r,z) for a in angles] for r,z in ((ri,z1),(ro,z2))],True,False,True)

def melon(s,r,z,h,n=24):
    for j in range(n):
        a=(j+.5)*tau/n
        rows=[]
        for u in circle(0,1,14):
            row=[]
            for c in circle(-1,1,10):
                b=a+pi/n*c*(1-.91*u**2)
                bloat=(1-c*c)**1.68
                y=z+h*(u-.078*bloat*(1-u)+.037*sin(pi*u)*bloat)
                d=r*(1-.798*u+.076*(1-u)*bloat)
                row.append(radial(b,d,y))
            rows.append(row)
        loft(s,"ivory2" if j%4 else "cream",rows,False)
        tube(s,"milk",[row[5] for row in rows],min(.037,r*.012),6)
    turn(s,"ivory",[(r*1.03,z-.091*h),(r,z),(r*.206,z+h),(0,z+h)],n*6)
    ring(s,"gilt",r*.229,z+h,.026*r,n*4,9)

def scalloped_umbrella(s,seed,r,z,eave,top,dome):
    # Open chhatri arcade. Each extruded arch spans two separate piers.
    # r is the sphere radius. The eight posts sit inside the octagonal eaves.
    a0=pi/8
    deck=r*.944
    w=deck*sin(a0)
    b=deck*cos(a0)
    width=w*.778
    start=eave-.485*r-width*.94
    crown=eave-.396*r
    spring=eave-.315*r
    unit=curve([(0,1),(.13,.852),(.276,.837),(.339,.719),(.52,.697),(.598,.568),(.746,.526),(.801,.371),(.915,.317),(.944,.145),(1,0)],6)
    xz=[(-d*width,start+h*(crown-start)) for d,h in unit[::-1]]+[(d*width,start+h*(crown-start)) for d,h in unit[1:]]
    def local(a,path,dist):
        return [radial(a,dist,zz,x) for x,zz in path]
    for i in range(8):
        a=tau*i/8
        side=a+a0
        p=radial(side,deck,0)
        # Octagonal capitals and distinct shoes.
        turn(s,"cream",[(r*u,z+v*r) for u,v in ((.154,0),(.156,.11),(.14,.124),(.14,.179),(.125,.202),(.107,.227),(.085,.31),(.074,.336))]+[(.07*r,start-r*.317),(.083*r,start-r*.251),(.112*r,start-r*.175),(.142*r,start-r*.117),(.145*r,start),(.148*r,spring)],16,p,smooth=False)
        for f,c in ((z+.167*r,"honey"),(start-.1*r,"line"),(start-.051*r,"milk")):
            ring(s,c,r*.145,f,r*.012,28,6,p)
        for j in range(8):
            a1=j*pi/4
            tip=(p[0]+.076*r*cos(a1),p[1]+.076*r*sin(a1))
            rod(s,"milk",(*tip,z+.298*r),(*tip,start-.222*r),.013*r,7)
        for d in (-1,1):
            # Continuous jamb from the spring to the base.
            if dome:
                box(s,"ivory2",radial(a,b,(start+z)/2,d*(width+.058*r)),(.108*r,.194*r,start-z),a)
                box(s,"warm",radial(a,b,(start+z)/2,d*(width+.011*r)),(.016*r,.202*r,start-z),a)
        cut=[(-w,start)]+xz+[(w,start),(w,spring),(-w,spring)]
        loft(s,"cream",[local(a,cut,t) for t in (b-.086*r,b+.09*r)],smooth=False,caps=True)
        for off,dist,t,tone in ((.028,.09,.011,"line"),(.057,.095,.016,"milk"),(.089,-.096,.012,"line")):
            tube(s,tone,local(a,[(u*(1+off),start+(h-start)*(1+off)) for u,h in xz],b+dist*r),r*t,6)
        for d in (-1,1):
            oval(s,"honey",radial(a,b+.094*r,crown-.038*r,d*w*.751),(r*.034,r*.034,r*.039),11,7)
        # Individual stepped brackets under the overhang.
        for u in circle(-.87,.87,6):
            x=w*u
            for j in range(4):
                q=b+r*(.149+.044*j)
                low=spring+r*(-.032+.052*j)
                beam(s,"warm" if j%2 else "ivory2",radial(a,b,low,x),radial(a,q,low+.021*r,x*q/b),r*(.041+.005*j),r*.052)
            oval(s,"sand",radial(a,b+r*.161,spring-.07*r,x*1.2),(r*.023,r*.023,r*.034),9,6)
    for j,(tone,t,h) in enumerate((("ivory2",1.039,-.341),("honey",1.056,-.273),("warm",1.047,-.21),("cut",1.303,-.141),("cream",1.303,-.092),("ivory",1.303,-.079))):
        scallop(s,tone,8,t*r,t*r if j!=5 else r*1.09,eave+r*h,eave+(-.26,-.205,-.121,-.084,-.059,.029)[j]*r,a0)
    for i in range(8):
        a=i*pi/4
        for u in (-.69,-.347,0,.347,.69):
            beam(s,"milk",radial(a,r*1.203,eave-r*.064,u*r*.492),radial(a,r*.987,eave+.031*r,u*r*.393),r*.018,r*.02)
    drum(s,"sand",r*1.028,eave-.029*r,eave+r*.126,116)
    ring(s,"ivory",1.031*r,eave+.073*r,.031*r,120,8)
    shift=eave+.18*r
    def shell(q):
        return sqrt(max(.01,r**2-(q-shift)**2))
    drum(s,"ivory",shell(shift+.936*r),shift+.898*r,shift+.934*r,72)
    blocks(s,seed,(r,shift),eave+.094*r,shift+.934*r,9 if dome else 7,r*.31,5,r*.0032)
    turn(s,"cream",[(shell(shift+.931*r),shift+.931*r),(.206*r,shift+.995*r),(.096*r,shift+1.02*r),(0,shift+1.02*r)],80)
    melon(s,r*.336,shift+.945*r,r*.155,16)
    for j in range(24):
        oval(s,"ivory",radial(j*tau/24,.345*r,shift+.953*r),(.036*r,.036*r,.041*r),12,6)
    lantern(s,shift+1.069*r,top,r*.262 if dome else r*.389,"bronze")

def octagon(half,span):
    return [(-span,-half),(span,-half),(half,-span),(half,span),(span,half),(-span,half),(-half,span),(-half,-span)]

def facing(s,title,parent):
    src=beside(s,title,parent,FACE,BAY)
    for i in range(4):
        a=pi/4+i*pi/2
        repeat(src,parent,radial(a,SQ,0),a,scale=(2*CANT/(EDGE-FRAME),1,1))
    return src

def inward(s,sign,x):
    # Place a carved panel on the cheeks of a recess.
    s["v"]=[(sign*(x+y),u*sign,z) for u,y,z in s["v"]]
    for f in s["f"]: f.reverse()

def extend(s,t):
    base=len(s["v"])
    s["v"].extend(t["v"])
    keys=list(t["keys"])
    for f,i,soft in zip(t["f"],t["slots"],t["smooth"]):
        face(s,keys[i],[v+base for v in f],soft)

def vault(s,seed,W,w,z,lo,top,high,depth,big):
    # Each iwan has two deep reveals, an inner wall, the profiled pishtaq
    # face and a double-curved, coffered soffit. No dark aperture decals.
    nx=24 if big else 16
    ny=9 if big else 6
    lip=.428 if big else .236
    for d in (-1,1):
        x0,x1=sorted((d*w,d*W))
        rect(s,"warm",x0+.028,.061,z,x1-.028,min(depth,.61),lo+.05)
        ashlar(s,x0,x1,0,z,lo,1.282,.735,seed,.16)
        # A recessed cheek with colour coursing and rectangular niches.
        side=skin()
        u0,u1=sorted((lip*d,depth*d))
        rect(side,"ivory",u0,.022,z,u1,.23,lo)
        ashlar(side,u0,u1,0,z,lo,1.47,.811,seed,.068)
        m,n=(4,6) if big else (2,3)
        for j in range(m):
            u=u0+(j+.5)*(u1-u0)/m
            W1=(u1-u0)/m
            low=z+.19*w
            h=(lo-low)/n
            for k in range(n):
                x=low+k*h
                cartouche(side,"cove",u,-.019,x+h/2,.902*W1,.904*h,.03)
                cartouche(side,"milk",u,-.026,x+h/2,.814*W1,.836*h,.047,.056)
                if k%2:
                    niche(side,"warm",u,-.029,x+.16*h,.643*W1,.68*h,"sand")
                else:
                    cartouche(side,"sand",u,-.029,x+h/2,.608*W1,.642*h,.019)
                    medallion(side,u,-.033,x+.517*h,min(h,W1)*.196,6,"honey")
        rect(side,"milk",u0,-.089,z,u1,.043,z+.19*w)
        cartouche(side,"line",(u0+u1)/2,-.092,z+.099*w,u1-u0-.15,.137*w,.037)
        inward(side,d,w)
        extend(s,side)
    # Pointed arch and moulding, carried round the architrave.
    rim=ogee(0,w,lo,top,nx*2)
    loft(s,"ivory",[[(x,y,h) for x,h in rim] for y in (lip,0)],False)
    for a in (-1,1):
        rect(s,"cream",min(a*w,a*(w+.108)),0,z,max(a*w,a*(w+.108)),lip+.008,lo)
    loft(s,"ivory2",[[(x,y,b if not layer else high) for x,b in rim] for layer,y in enumerate((.008,.008))],False,False)
    loft(s,"honey",[[(x,lip,b) for x,b in rim],[(x,lip,high) for x,b in rim]],False)
    for d in (-1,1):
        rect(s,"ivory2",min(d*w,d*W),0,lo,max(d*w,d*W),.52,high)
    # The infill above closes the top of the vault below the accessible roof.
    rect(s,"ivory", -W,.126,top+.081,W,depth+.01,min(DECK+.005,high-.027))
    for q,col,y,rad in ((.013,"onyx",-.019,.004),(.021,"sand",-.026,.0061),(.037,"milk",-.042,.011),(.055,"line",-.021,.0037)):
        arc=[(-w*(1+q),z)]+ogee(0,w*(1+q),lo,top+q*w,nx*2)+[(w*(1+q),z)]
        tube(s,col,[(x,y,b) for x,b in arc],rad*w,8)
    # A pointed profile morphs in depth into the truncated rear lunette.
    def pos(u,v,offset):
        a=abs(u)
        x=w*(1-1.044*(1-a)**2+.044*(1-a)**3)*(-1 if u<0 else 1)
        b=1-a
        h=lo+(top-lo)*(1.51*b-.802*b*b+.292*b**3)
        angle=1.4*v
        y=lip+(depth-lip)*sin(angle)/sin(1.4)
        fall=(.707 if big else .894)*(1-cos(angle))
        return x,y-offset*sin(angle),lo+(h-lo)*(1-fall)-offset*cos(angle)
    # The real depth of the joints appears as the viewer looks upward.
    us,vs=circle(-1,1,2*nx),circle(0,1,ny)
    for j in range(ny):
        v,t=vs[j],vs[j+1]
        for k in range(2*nx):
            u,b=us[k],us[k+1]
            pts=[pos(x,y,0) for x,y in ((u,v),(u,t),(b,t),(b,v))]
            checker(s,stone(seed),pts)
            m=(v+t)/2
            a=(u+b)/2
            face0=[(u,m),(a,t),(b,m),(a,v)]
            for f,c,delta in ((1,"cut",.027),(.868,"cream",.048),(.739,"ivory",.019)):
                row=[pos(a+f*(x-a),m+f*(y-m),delta) for x,y in face0]
                if f<1:
                    loft(s,c,[before,row],True,False)
                before=row
            if big:
                center=pos(a,m,.063)
                for idx,(x,y) in enumerate(face0):
                    mid=pos(a+.59*(x-a),m+.59*(y-m),.067)
                    rod(s,"ivory2",center,mid,.018,5)
    rect(s,"warm",-w,depth,z,w,depth+.254,top+.034)
    rect(s,"cream",-w,.055,z-.117,w,depth+.1,z)
    for d in (-1,1):
        j=d*(w-.125)
        rect(s,"cream",j-.109,depth-.132,z,j+.109,depth+.027,lo+.091)

def grille(s,x,y,z,w,h,pointed=True,dense=False):
    # Cut the bars and the jali diamonds against the two halves of the arch.
    m=h-min(.881*w,h*.356) if pointed else h
    shape=ogee(x,w,z+m,z+h,24) if pointed else [(x-w,z+h),(x+w,z+h)]
    panel(s,"recess",[(x-w,z)]+shape+[(x+w,z)],y,.094)
    path=[(x-w,z)]+shape+[(x+w,z)]
    tube(s,"milk",[(u,y-.045,v) for u,v in path],w*.041,8)
    if pointed:
        tube(s,"honey",[(u,y-.014,v) for u,v in ogee(x,w*1.073,z+m,z+h+w*.084)],w*.041,8)
        tube(s,"line",[(u,y-.011,v) for u,v in ogee(x,w*1.133,z+m,z+h+w*.162)],w*.018,6)
    def span(v):
        if v<=z+m or not pointed: return w
        for p,q in zip(shape,shape[1:]):
            if p[1]<=v<=q[1]:
                return x-p[0]-(q[0]-p[0])*(v-p[1])/(q[1]-p[1])
        return .002
    def height(u):
        if not pointed: return h
        for p,q in zip(shape,shape[1:]):
            if p[0]<=u<=q[0]:
                return p[1]-z+(q[1]-p[1])*(u-p[0])/(q[0]-p[0])
        return m
    n=7 if dense else 4
    for j in range(-n+1,n):
        u=x+w*j/n
        d=w*(.058 if j%3==0 else .027)
        box(s,"pearl",(u,y-.032,z+height(u)/2),(d,.071,height(u)))
    count=round(h/(w/n*1.29))
    for j in range(1,count):
        v=z+j*h/count
        box(s,"ivory2",(x,y-.041,v),(2*span(v),.073,w*(.069 if j%4==0 else .03)))
    if dense:
        for d in (-1,1):
            # Clip a family of diagonal ivory strips in XZ to the pointed void.
            for j in range(-23,26+round(h*17/w)):
                def diff(t):
                    return z+j*w/17+d*t
                pts=[]
                for k in range(-36,37):
                    u=w*k/36
                    v=diff(u)
                    if z<=v<=z+height(x+u): pts.append((x+u,v))
                if len(pts)>1: stroke(s,"cove",[pts[0],pts[-1]],y-.009,.012*w)
    else:
        for j in range(-n*3+1,n*3):
            u=x+w*j/(n*3)
            box(s,"line",(u,y-.019,z+height(u)/2),(.017,.021,height(u)))

# Assembly: onion
def onion(root):
    parent=court(root,"Rihal exterior • twenty three and a half metres")
    s=skin()
    seed=[3984]
    blocks(s,seed,"bulb",SPRING,60.64,28,1.51,6,.019)
    ring(s,"line",13.268,SPRING,.063,320,10)
    turn(s,"ivory",[(onion_radius(60.61)-.03,60.60),(3.32,61.68),(1.14,63.78),(.62,RIM),(0,RIM)],320)
    # Weathered bronze conductors and flush iron tie loops at the masonry bands.
    for k in range(8):
        a=tau*(k+.297)/8
        pipe(s,"line",[radial(a,onion_radius(z)+.019,z) for z in circle(SPRING+.12,60.61,74)],.021,7)
        for z in circle(41.4,60.25,9):
            ring(s,"bolt",.122,z,.018,16,5,at=radial(a,onion_radius(z)+.013,0))
    finish(s,"Twenty eight radial courses • outer dome",parent)

# Assembly: lotus
def lotus(root):
    parent=court(root,"Guldasta and kalash")
    s=skin()
    ring(s,"mastic",4.893,60.386,.109,260,9)
    ring(s,"ivory",4.773,60.486,.142,260,10)
    turn(s,"line",[(4.782,60.44),(4.732,60.769),(3.6,61.43)],212)
    melon(s,4.613,60.799,2.818,32)
    for i in range(64):
        a=tau*i/64
        oval(s,"warm" if i%2 else "cream",radial(a,4.686,60.581),(.235,.235,.193 if i%2 else .26),18,9)
        if i%2:
            ring(s,"bronze",.123,60.873,.024,17,6,at=radial(a,4.637,0))
    turn(s,"ivory",[(1.27,63.51),(1.26,63.782),(1.05,63.941),(.65,RIM),(0,RIM)],150)
    ring(s,"bronze",1.18,63.86,.097,190,12)
    ring(s,"gilt",1.08,63.96,.052,190,10)
    finish(s,"Lotus • thirty two high ribs and calyx beads",parent)
    s=skin()
    lantern(s,RIM-.09,TIP,3.128,"bronze",True)
    finish(s,"Crescent and bronze kalash",parent)

# Assembly: collar
def collar(root):
    parent=court(root,"Double dome • collar and transition")
    s=skin()
    seed=[7408]
    drum(s,"warm",13.231,DECK-.22,SPRING,336)
    blocks(s,seed,"collar",DECK,35.789,10,1.794,5,.021)
    turn(s,"ivory2",[(13.23,35.37),(13.289,35.49),(13.281,37.312),(13.302,37.645),(13.291,40.774)],360)
    for z,r,d,col in ((35.531,13.288,.046,"cove"),(35.642,13.29,.078,"milk"),(36.209,13.305,.043,"line"),(36.309,13.321,.073,"ivory"),(36.52,13.441,.193,"warm"),(36.89,13.581,.228,"cream"),(37.116,13.713,.075,"sand"),(37.332,13.444,.097,"line"),(37.49,13.411,.136,"cream"),(39.533,13.335,.10,"honey"),(39.651,13.352,.041,"onyx"),(40.546,13.344,.034,"onyx"),(40.657,13.319,.088,"warm")):
        ring(s,col,r,z,d,344,10)
    for j in range(248):
        a=j*tau/248
        for sign in (-1,1):
            pipe(s,"onyx",[radial(a-.007+abs(u)*.009,13.597+.227*cos(1.5*u),36.883+sign*.216*sin(1.5*u)) for u in circle(0,1,6)],.041,6)
        path=[radial(a+t*.013,13.335,35.85+.152*cos(pi*t/2)) for t in circle(-1,1,6)]
        tube(s,"nephrite",path,.019,5)
        oval(s,"jasper",radial(a,13.348,35.893),(.057,.057,.089),9,5)
    finish(s,"Marble drum • braided torus",parent)
    s=skin()
    # Stencilled open petals wrapping the cylinder. Elevation paths are laid
    # on the true radius, rather than tangent planes.
    count=104
    w=13.301*pi/count
    for i in range(count):
        a=tau*i/count
        for z,b in ((37.54,38.92),(38.639,39.491)):
            h=z+.521*(b-z)
            path=[(-w,z)]+ogee(0,w,h,b,8)+[(w,z)]
            arc=a if z<38 else a+pi/count
            tube(s,"lapis",[radial(arc+x/13.299,13.321,u) for x,u in path],.037,6)
            tube(s,"honey",[radial(arc+.768*x/13.299,13.334,z+.82*(u-z)) for x,u in path],.024,5)
        oval(s,"jasper",radial(a,13.338,39.09),(.081,.081,.157),12,8)
        for d in (-1,1):
            path=[radial(a+d*t/13.29,13.349,40.104+.278*sin(pi*(t/w))) for t in circle(0,w,11)]
            tube(s,"nephrite",path,.031,7)
            tube(s,"onyx",[radial(a+d*t/13.29,13.349,40.104-.278*sin(pi*(t/w))) for t in circle(0,w,11)],.03,6)
            oval(s,"carnelian",radial(a+d*.015,13.354,40.102),(.115,.115,.108),11,6)
    finish(s,"Drum • cusped arcade and climbing inlay",parent)

# Assembly: hoods
def hoods(root):
    parent=court(root,"Octagonal pavilions")
    s=skin()
    scallop(s,"ivory",8,4.55,4.55,DECK-.115,28.639,pi/8)
    scallop(s,"milk",8,4.644,4.644,28.48,28.726,pi/8)
    scalloped_umbrella(s,[9307],4.246,28.693,35.327,43.811,True)
    quad4(s,"Chhatri • open scalloped drum",parent,0,CHHATRI,0,CHHATRI)

# Assembly: minarets
def minarets(root):
    parent=court(root,"Four minarets • cant away from the crypt")
    s=skin()
    seed=[38923]
    def r(z):
        return 2.825-(z-FOOT)*.027
    drum(s,"milk",2.864,FOOT,5.814,168,bevel=.039)
    turn(s,"warm",[(2.834,5.75),(2.841,5.891),(2.826,6.01),(2.808,6.111)],198)
    ring(s,"honey",2.802,6.028,.058,174,8)
    for stage,(start,z) in enumerate(zip((6.055,16.373,27.19),(16.388,27.204,39.534))):
        end=z-1.46
        blocks(s,seed,"shaft",start,end,round((end-start)/.365),.762,8,.018)
        # The shaft ends in a band of floral inlay and a canted corbel course.
        core=r(end)
        rad=core+.71
        turn(s,"ivory",[(core-.07,end-.052),(core+.018,end-.037),(core+.024,end+.231),(core+.085,end+.376),(core+.099,end+.571),(core+.091,end+.791),(core+.169,end+.973),(core+.413,z-.306),(rad-.061,z-.143),(rad-.061,z-.04)],174)
        drum(s,"warm",rad-.019,z-.14,z,168,bevel=.027)
        for j,(h,u,d,col) in enumerate(((-1.411,.034,.028,"onyx"),(-1.109,.069,.039,"line"),(-.99,.101,.094,"cream"),(-.875,.143,.036,"cove"),(-.798,.12,.056,"ivory"),(-.213,.643,.035,"honey"),(-.139,.711,.04,"cream"))):
            ring(s,col,core+u,z+h,d,160,7)
        count=round(24*core)
        for i in range(count):
            a=tau*i/count
            tube(s,"nephrite",[radial(a+t*pi/count,core+.034,end+.075+.207*(1-t*t)**.71) for t in circle(-1,1,7)],.015,5)
            oval(s,"jasper",radial(a,core+.031,end+.167),(.042,.042,.057),9,5)
        for i in range(100):
            a=i*tau/100
            tube(s,"onyx",[radial(a+.017*max(0,1-abs(t)),core+.102+.099*cos(t*pi/2),z-.999+.082*sin(t*pi/2)) for t in circle(-1,1,6)],.016,5)
        for i in range(32):
            a=tau*i/32
            for j in range(4):
                dz=z-.752+.131*j
                q=core+.193+j*.143
                beam(s,"cut" if j%2 else "warm",radial(a,core+.023,dz),radial(a,q,dz+.037),.129+.016*j,.138)
                oval(s,"cream",radial(a,q,dz+.009),(.075+.014*j,.075+.014*j,.068),11,6)
            oval(s,"honey",radial(a,core+.413,z-.56),(.074,.074,.098),11,8)
            for j in (-1,1):
                tube(s,"cream",[radial(a+u*.078*j,core+.431+.187*u,z-.476+.251*sin(u*pi/2)) for u in circle(0,1,9)],.042,6)
            for j in range(4):
                oval(s,"milk",radial(a+j*tau/128,rad-.024,z-.202),(.061,.061,.063),8,5)
        rails=24
        for i in range(rails):
            a=tau*i/rails
            q=rad-.124
            w=2*q*sin(pi/rails)
            b=q*cos(pi/rails)
            plate(s,"ivory2",a,b,z+.31,w,.622,.165,.022)
            for j in (-1,1):
                plate(s,"line",a,b+.085,z+.306+.219*j,w-.149,.019,.016)
                plate(s,"line",a,b+.085,z+.306,.019,.451,.016,dx=(w/2-.077)*j)
                plate(s,"milk",a,b+.094,z+.308+.162*j,w-.223,.029,.026)
            a+=pi/rails
            plate(s,"ivory",a,q,z+.343,.104,.682,.186,.014)
            if i%2==0:
                oval(s,"milk",radial(a,q,z+.686),(.068,.068,.119),11,8)
        # Bolted access doors on the inner side of each balcony.
        if stage<2:
            a=pi*1.25
            q=r(z)
            plate(s,"warm",a,q+.015,z+.942,1.122,1.874,.187,.034)
            plate(s,"lattice",a,q+.111,z+.897,.893,1.795,.03)
            for d in (-1,1):
                plate(s,"silvered",a,q+.143,z+.893,.424,1.769,.059,.016,dx=d*.216)
                for j in range(5):
                    plate(s,"fillet",a,q+.175,z+.144+j*.35,.301,.048,.024,dx=d*.245)
                    for k in range(3):
                        oval(s,"bolt",radial(a,q+.199,z+.144+j*.35,d*(.118+.114*k)),(.014,.014,.014),6,4)
    for i,(x,y,z) in enumerate(s["v"]):
        off=.0037*(z-FOOT)
        s["v"][i]=(x+off,y-off,z)
    quad4(s,"Minar shaft and three corbelled balconies",parent,0,SPIRE,0,SPIRE)

# Assembly: beacons
def beacons(root):
    parent=court(root,"Minaret canopy")
    s=skin()
    scalloped_umbrella(s,[17377],1.707,39.534,43.254,48.62,False)
    for i,(x,y,z) in enumerate(s["v"]):
        off=.0037*(z-FOOT)
        s["v"][i]=(x+off,y-off,z)
    quad4(s,"Minar • eight pierced bays and bronze finial",parent,0,SPIRE,0,SPIRE)

# Assembly: course
def course(root):
    parent=court(root,"Raised floor and chamfered plan")
    s=skin()
    for h,span,key,z,t in ((.378,.173,"ivory",5.606,5.842),(.48,.22,"milk",5.842,5.967),(.383,.169,"ivory",5.967,6.299),(.451,.191,"honey",6.297,6.342),(.516,.231,"cream",6.342,BASE)):
        prism(s,key,octagon(FACE+h,EDGE+span),z,t)
        for j in range(4):
            a=j*pi/2
            plate(s,key,a,PORTAL+h-.652,(z+t)/2,2*(FRAME+h),t-z,1.304)
    prism(s,"ivory2",octagon(21.10,17.803),BASE,DECK-.15)
    prism(s,"warm",octagon(FACE-.036,EDGE-.026),DECK-.29,DECK)
    finish(s,"Mausoleum • 56.90 m chamfered plan",parent)
    s=skin()
    for x in (-1,1):
        for j in range(4):
            w=4.233-.277*j
            rect(s,"warm",x*7.63-w/2,-1.673+.367*j,FOOT,x*7.63+w/2,-.156,FOOT+.201*(j+1),.031)
    quad4(s,"Pishtaq step flights",parent,0,PORTAL)


# Assembly: pishtaq
def pishtaq(root):
    parent=court(root,"Four axial portals")
    s=skin()
    seed=[7411]
    D=7.398
    vault(s,seed,FRAME,6.455,BASE,19.315,25.65,32.523,D,True)
    for d in (-1,1):
        rect(s,"ivory2",FRAME*d-.135,.501,BASE,FRAME*d+.135,1.104,DECK)
        rect(s,"warm",FRAME*d-.138,.501,DECK-.047,FRAME*d+.136,1.324,32.602)
        for j in range(8):
            u=d*(FRAME+.142)
            z=DECK+.21+j*.623
            box(s,"honey",(u,.861,z),(.019,1.106,.028))
    # Return wall behind the projecting screen, with a level coping.
    rect(s,"warm",-FRAME,.458,DECK-.022,FRAME,1.19,32.628)
    rect(s,"ivory",-FRAME,1.174,DECK-.031,FRAME,1.208,32.612)
    for j in range(7):
        cartouche(s,"line",(j-3)*3.12,1.221,29.901,2.826,4.028,.054)
    quad4(s,"Pishtaq • 12.91 m vault and coffered intrados",parent,0,PORTAL)

# Assembly: jali
def jali(root):
    parent=court(root,"Marble fretwork")
    s=skin()
    seed=[734]
    y=7.398
    ashlar(s,-6.244,6.244,y-.066,BASE,21.757,1.527,.79,seed,.14)
    for j in (-1,1):
        for k in range(2):
            u=j*(4.061+1.371*k)
            for m in range(4):
                b=8.161+2.182*m
                cartouche(s,"cove",u,y-.094,b+1.052,1.241,2.012,.022)
                cartouche(s,"milk",u,y-.127,b+1.052,1.099,1.861,.054,.086)
                niche(s,"ivory",u,y-.112,b+.145,.801,1.302,"sand")
                cartouche(s,"sand",u,y-.137,b+1.687,.904,.418,.026)
        for k in range(3):
            u=j*(2.47+1.171*k)
            b=17.339
            h=3.461-.472*k
            niche(s,"ivory",u,y-.087,b,.962,h)
            for f in range(2):
                niche(s,"warm",u,y-.122,b+.052+f*h*.409,.692,h*.378,"sand")
            cartouche(s,"milk",u,y-.149,b+.451*h,.984,.896*h,.054,.103)
    for v,m,c,b in ((16.959,.186,"line",.047),(17.045,.265,"milk",.121),(17.156,.224,"ivory2",.105),(17.241,.242,"cove",.038),(17.297,.289,"cream",.078)):
        rect(s,c,-6.449,y-m,v-b/2,6.449,y+.028,v+b/2,.014)
    grille(s,0,y-.125,17.334,1.771,4.081,True,True)
    grille(s,0,y-.122,BASE+.025,1.916,6.637,True,True)
    for w,t,d,c in ((6.879,15.981,.046,"cove"),(6.761,15.944,.035,"milk"),(5.401,15.291,.044,"onyx"),(4.396,13.871,.03,"line"),(4.281,13.799,.023,"onyx")):
        cartouche(s,c,0,y-.127,(t+BASE)/2,w,t-BASE,d)
    cartouche(s,"honey",0,y-.138,14.508,4.238,.984,.065,.099)
    for d in (-1,1):
        rect(s,"pearl",min(d*2.045,d*6.455),y-.216,BASE,max(d*2.045,d*6.455),y+.013,8.401)
        for q,t,c in ((0,.03,"line"),(-.12,.04,"jasper"),(-.31,.033,"honey")):
            cartouche(s,c,d*4.252,y-.239,7.443,4.19+q,1.711+q,t)
        for j in range(5):
            u=d*(2.825+.688*j)
            for k in range(3):
                t=(k-1)*.162
                tube(s,"ivory2",[(u+t*a*a,y-.259,6.902+a*(.932-abs(t))) for a in circle(0,1,9)],.021,6)
                medallion(s,u+t,y-.269,7.836-abs(t),.122,7,"milk")
    quad4(s,"Two registers of pierced screens",parent,0,PORTAL)
    s=skin()
    # A small door below the main grating distinguishes the south entrance.
    rect(s,"recess",-.704,y-.276,BASE,.704,y-.208,8.73)
    for j in (-1,1):
        rect(s,"teak",j*.344-.337,y-.314,BASE,j*.344+.337,y-.216,8.692)
        for k in range(8):
            box(s,"bronze",(j*.344,y-.321,6.545+.281*k),(.669,.033,.043))
            for i in range(4):
                oval(s,"gilt",(j*(.089+.149*i),y-.347,6.545+.281*k),(.019,.019,.019),8,6)
        cartouche(s,"silvered",j*.345,y-.359,7.536,.594,2.151,.032,.057)
    finish(s,"South entry leaves",parent,(0,-PORTAL,0))

# Assembly: arcades
def arcades(root):
    parent=court(root,"Paired side openings")
    s=skin()
    seed=[76541]
    D=3.642
    for j,(z,lo,top,h) in enumerate(((BASE,11.284,14.343,16.19),(16.19,21.172,24.207,27.452))):
        vault(s,seed,(EDGE-FRAME)/2,3.161,z,lo,top,h,D,False)
        rect(s,"ivory",-3.148,D-.107,z,3.148,D+.012,lo+.015)
        for d in (-1,1):
            u=1.87*d
            for k in range(2):
                cartouche(s,"line",u,D-.137,z+.962+1.552*k,1.609,1.329,.023)
                cartouche(s,"milk",u,D-.149,z+.967+1.552*k,1.458,1.186,.046,.076)
                niche(s,"ivory",u,D-.139,z+.481+1.552*k,.928,.927)
            for k in range(3):
                niche(s,"ivory",d*(.498+.954*k),D-.12,z+3.666,.762,1.107-.104*k)
        box(s,"cream",(0,D-.099,z+3.494),(6.259,.32,.137),bevel=.031)
        cartouche(s,"line",0,D-.141,z+1.579,1.794,3.132,.036)
        grille(s,0,D-.15,z+.012,.734,2.673,False)
        for r,b,c in ((4.581,.044,"line"),(4.472,.121,"cream"),(4.344,.058,"honey"),(3.953,.058,"line"),(3.787,.028,"onyx")):
            t=top+(r-3.161)*1.156+.34
            bottom=z+.17+(4.6-r)*.437
            cartouche(s,c,0,-(.032+r*.004),(t+bottom)/2,r*2,t-bottom,b,b*1.17)
        for h1,tone,q,b in ((z+.084,"ivory",.088,.078),(z+.19,"cream",.139,.103),(z+.279,"honey",.114,.033)):
            rect(s,tone,-3.277,-q,h1-b/2,3.277,.19,h1+b/2,.012)
        if j==0:
            for d in (-1,1):
                rect(s,"cream",3.941*d-.692,-.134,z,3.941*d+.692,.038,z+1.843)
                cartouche(s,"line",d*3.941,-.153,z+.921,1.158,1.652,.027)
                cartouche(s,"honey",d*3.941,-.167,z+.921,1.042,1.522,.044)
            for i in range(7):
                x=i*.916-2.748
                rod(s,"bronze",(x,.097,z+.286),(x,.097,z+1.114),.027,9)
            for v in (.477,.782,1.098):
                rod(s,"fillet",(-3.161,.097,z+v),(3.161,.097,z+v),.027,10)
    facing(s,"Two-storey recessed iwan • side and corner",parent)

# Assembly: pietra
def arabesque(s,w,z,depth):
    # One hand-drawn spandrel, reflected round a central flame. Coordinates
    # are local to the 12.91 m arch. Smaller vaults share this cutting pattern.
    f=w/6.455
    start=len(s["v"])
    def v(x,y):
        x=x*(1+.082*max(0,1-(x/7.144)**2))
        return x*f,z+(y+.134*max(0,1.224-y))*f
    def stalk(path,key="nephrite",b=.072,p=0):
        seq=curve(path,5)
        stroke(s,key,[v(x,y) for x,y in seq],depth-p,[f*b*(1.118-.816*i/len(seq)) for i in range(len(seq))])
    def bud(x,y,a,r,key="jasper"):
        u,t=v(x,y)
        for sign in (-1,0,1):
            b=a+.409*sign
            q=r*f*(1-.23*abs(sign))
            shard(s,key,u,depth-.023-.005*sign,t,cos(b)*q,sin(b)*q,.176*f*r,.046*f*r*sign)
        shard(s,"ochre",u,depth-.034,t,.41*f*r*cos(a),.41*f*r*sin(a),.066*f*r)
    def stems(path):
        stalk(path)
        for j in range(1,len(path)-1,2):
            x,y=path[j]
            a=atan2(path[j+1][1]-y,path[j+1][0]-x)
            for d in (-1,1):
                b=a+d*.85
                u,t=v(x,y)
                shard(s,"lapis" if d>0 else "nephrite",u,depth-.017,t,.238*f*cos(b),.238*f*sin(b),.063*f,.066*f*d)
    for sign in (-1,1):
        for p,key,b in ((0,"onyx",.039),(.084,"ochre",.038),(.132,"nephrite",.058)):
            stroke(s,key,[v(0,1.224-p),v(sign*(7.136-p),1.224-p),v(sign*(7.136-p),-4.32)],depth-.006,f*b)
        def twig(p):
            stems([(x*sign,y) for x,y in p])
        twig([(.516,.214),(.916,.706),(1.387,.877),(1.817,.677),(1.894,.288),(1.623,.067),(1.316,.164),(1.316,.388)])
        twig([(.763,-.091),(1.46,-.326),(2.201,.019),(2.479,.679),(3.206,.846),(3.827,.647),(4.028,.027),(3.636,-.544),(3.073,-.663),(2.717,-.368),(2.846,-.073)])
        twig([(2.334,.368),(2.156,-.595),(2.533,-1.122),(3.278,-1.234),(3.827,-.777),(4.158,.338),(4.707,.849),(5.366,.756),(5.488,.397),(5.177,.241),(5.009,.476)])
        twig([(3.864,.389),(4.192,-.286),(4.992,-.666),(5.961,-.364),(6.571,.318),(6.368,.84),(5.951,.778),(5.943,.484),(6.156,.433)])
        twig([(4.099,-.231),(3.925,-1.119),(4.487,-1.653),(5.311,-1.689),(5.666,-1.383),(5.492,-1.036),(5.168,-.988),(5.133,-1.206)])
        twig([(4.148,-1.476),(4.721,-1.958),(5.357,-1.968),(5.994,-1.384),(6.067,-.793),(6.558,-.468),(6.737,-.778),(6.493,-.909)])
        twig([(4.796,-1.983),(5.131,-2.444),(5.856,-2.548),(6.584,-2.137),(6.433,-1.648),(6.112,-1.818)])
        twig([(5.816,-2.537),(6.383,-2.849),(6.729,-3.357),(6.757,-3.956)])
        for x,y,a,h in ((1.83,.366,-.49,.324),(1.762,-.284,-1.293,.383),(2.766,-1.104,2.01,.403),(3.093,.872,-1.609,.363),(4.317,.575,-.852,.476),(4.587,-.622,-1.015,.476),(5.577,-.462,-2.313,.378),(6.337,.461,-2.236,.503),(6.679,.745,-.622,.258),(6.645,-1.06,-2.192,.414),(5.473,-1.965,-1.04,.343),(5.929,-2.423,-.773,.449),(6.679,-2.13,-1.818,.469),(6.336,-2.883,-1.364,.368)):
            bud(sign*x,y,a if sign>0 else pi-a,h)
        for x,y,r in ((1.173,.353,.122),(3.282,-.013,.179),(5.762,.152,.157),(4.511,-1.328,.161),(2.026,.749,.118),(6.398,-1.372,.144),(6.417,-2.418,.117),(6.707,-3.409,.109)):
            medallion(s,sign*x*f,depth-.019,z+y*f,r*f,6,"jasper")
        for p,key,b in ((0,"onyx",.034),(.079,"carnelian",.032),(.147,"nephrite",.049)):
            stalk([(0,.316),(sign*(.432-p),.373),(sign*(.51-p),.602),(sign*.341,.824),(0,1.159)],key,b,.031)
    bud(0,.429,pi/2,.523,"carnelian")
    for j in range(start,len(s["v"])):
        x,y,t=s["v"][j]
        s["v"][j]=(x,depth+(y-depth)*.118,t)

def trellis(s,x,y,z,u,v,n,w,gild=False):
    # Abstract borders mark the space of the monumental inscription, without
    # transcribing or synthesising historic lettering. Interlaced dark stone.
    start=len(s["v"])
    unit=hypot(u,v)
    a,b=u/unit,v/unit
    def p(t,h):
        return x+t*a-b*h,z+t*b+a*h
    for d in (-1,1):
        for k,key in ((.479,"onyx"),(.528,"sand")):
            stroke(s,key,[p(0,d*k*w),p(unit,d*k*w)],y,w*.029)
    for i in range(n):
        t=(i+.5)*unit/n
        h=unit/n
        for d in (-1,1):
            path=[p(t+h*o,q*w*d) for o,q in ((-.501,.28),(-.302,.263),(-.37,.066),(-.321,-.16),(-.181,-.183),(-.04,.035),(.256,.406),(.36,.241),(.24,-.082),(.104,.066),(.336,.27),(.506,.28))]
            stroke(s,"onyx",curve(path,3),y-.008,w*.038)
            stroke(s,"lapis",[p(t-h*.434,-.349*w*d),p(t+h*.235,-.399*w*d),p(t+h*.392,.275*w*d)],y-.017,w*.022)
            mu,mv=p(t-.21*h,w*.311*d)
            medallion(s,mu,y-.021,mv,w*.071,4,"ochre" if gild else "onyx")
        q,r=p(t,0)
        shard(s,"onyx",q,y-.029,r,.263*h*b,.263*h*-a,.034*w)
        shard(s,"onyx",q,y-.029,r,-.263*h*b,.263*h*a,.034*w)
    for j in range(start,len(s["v"])):
        fx,fy,fz=s["v"][j]
        s["v"][j]=(fx,y+(fy-y)*.207,fz)

def pietra(root):
    parent=court(root,"Parchin kari • hardstone cutting")
    s=skin()
    arabesque(s,6.455,25.65,-.006)
    arabesque(s,1.916,13.082,7.317)
    for d in (-1,1):
        for j,(w,high,col,t,b) in enumerate(((10.713,31.627,"cream",.164,.206),(10.514,31.441,"line",.084,.055),(9.716,30.647,"onyx",.041,.039),(8.007,28.828,"onyx",.041,.039),(7.693,28.393,"honey",.063,.077),(7.451,27.323,"line",.047,.052))):
            rect(s,col,d*w-b/2,-t,8.108,d*w+b/2,.056,high,.009)
            rect(s,col,0 if d>0 else -w,-t,high,w if d>0 else 0,.056,high+b)
        trellis(s,8.845*d,-.009,8.487,0,20.396,14,1.521)
        trellis(s,3.039*d,7.308,8.432,0,6.802,11,.519)
    trellis(s,-9.65,-.009,29.752,19.3,0,13,1.532)
    trellis(s,-3.346,7.308,15.636,6.692,0,11,.533)
    quad4(s,"Jasper vines and vegetal border • great portal",parent,0,PORTAL)
    s=skin()
    for z in (14.343,24.207):
        arabesque(s,3.161,z,-.006)
    facing(s,"Stacked spandrels • climbing floral scrolls",parent)

# Assembly: dado
def dado(root):
    parent=court(root,"Mughal dados")
    s=skin()
    for d in (-1,1):
        x=d*8.957
        rect(s,"ivory2",x-2.083,-.148,BASE,x+2.083,.119,8.412)
        rect(s,"cream",x-2.161,-.194,8.419,x+2.161,.094,8.507,.021)
        for j,(k,key) in enumerate(((0,"onyx"),(.059,"ochre"),(.081,"nephrite"),(.297,"jasper"),(.327,"line"))):
            cartouche(s,key,x,-.16,7.42,3.983-k,1.859-k,.017)
        for i in range(19):
            u=x-1.835+.204*i
            for t in (-1,1):
                z=7.42+t*.831
                for m in (-1,1):
                    stroke(s,"nephrite",[(u+.106*c,-.071*sin(pi*c)*m+z) for c in circle(-1,1,9)],-.179,.014)
                    shard(s,"carnelian",u,-.185,z,.085*m,0,.024)
        # Low relief • central tulips, paired lilies and recurved blades.
        for i in range(5):
            u=x+(i-2)*.636
            for j in (-1,0,1):
                h=7.858-.163*abs(j)
                tube(s,"cream",[(u+j*.202*t*t,-.149-.023*sin(t*pi/2),6.868+(h-6.868)*t) for t in circle(0,1,13)],.018,7)
                for k in range(-2,3):
                    a=.34*k+j*.373
                    path=[(u+j*.202+sin(a)*t*.177,-.172-t*.017,h+.151*t*cos(a)) for t in circle(0,1,6)]
                    tube(s,"milk",path,[.011+.028*sin(t*pi) for t in circle(0,1,6)],7)
            for j in (-1,1):
                for a in range(3):
                    rows=[]
                    for t in circle(0,1,12):
                        l=.123+.062*a
                        leaf_x=u+j*(l*t+.022*a*sin(pi*t))
                        v=6.857+.072*a+(.297+.042*a)*t
                        edge=.002+.041*sin(pi*t)**.91
                        y=-.179-.024*a-.012*t
                        rows.append([(leaf_x+edge*cos(b),y+.018*sin(b),v-.32*edge*j*cos(b)) for b in circle(0,tau,10)[:-1]])
                    loft(s,"cream",rows,True,True,True)
                    tube(s,"ivory",[(x[7][0],x[7][1],x[7][2]) for x in rows],.0034,6)
    quad4(s,"Tulip relief and jasper fillet",parent,0,PORTAL)

# Assembly: shafts
def shafts(root):
    parent=court(root,"Pishtaq border shafts")
    for k,(tip,shoulder) in enumerate(((38.392,PEAK),(33.722,FENCE))):
        s=skin()
        n=8
        # Corner colonnettes, alternating chevrons on the facets.
        for v in (0,.478,1.719):
            scallop(s,"honey",n,.531,.531,BASE+v,BASE+v+.079)
        scallop(s,"ivory",n,.477,.477,BASE,8.33)
        scallop(s,"cream",n,.414,.414,8.342,shoulder)
        scallop(s,"ivory",n,.266,.266,shoulder-.031,tip-1.416)
        for i in range(n):
            a=i*tau/n
            for r,z,b,q in ((.429,8.32,shoulder,.298),(.28,shoulder,tip-1.521,.245)):
                for j in range(round((b-z)/q)):
                    h=z+.064+j*q
                    for m,key in ((0,"mastic"),(.085,"sand")):
                        if j%6==0 and not m: key="onyx"
                        for d in (-1,1):
                            p=radial(a,r,h+m+.102)
                            u=radial(a+d*pi/8,r*cos(pi/8),h+m)
                            loft(s,key,[[t,(t[0],t[1],t[2]+.041)] for t in ((p,u) if d<0 else (u,p))],False,False)
            for j in range(6):
                box(s,"ivory",radial(a,.301+.041*j,tip-1.756+.079*j),(.146,.149,.088),a)
        for h,r,c,q in ((8.174,.468,"warm",.079),(8.342,.429,"honey",.05),(shoulder-.167,.416,"cream",.056),(shoulder,.431,"ivory",.091),(tip-1.779,.291,"sand",.052),(tip-1.318,.489,"cream",.039),(tip-1.222,.482,"line",.047)):
            ring(s,c,r,h,q,40,7)
        turn(s,"milk",[(.474,tip-1.223),(.435,tip-1.016),(.37,tip-.919),(.171,tip-.829),(.015,tip-.791)],52)
        for i in range(16):
            oval(s,"ivory",radial(i*tau/16,.226,tip-.928),(.059,.062,.114),9,6)
        lantern(s,tip-.858,tip,.363,"bronze")
        if k==0:
            beside(s,"Tall chevron shaft",parent,PORTAL,FRAME)
        else:
            obj=quad4(s,"Chamfer chevron shaft",parent,0,FACE,0,EDGE)
            for i in range(4):
                a=i*pi/2
                repeat(obj,parent,radial(a,FACE,0,-EDGE),a)

# Assembly: parapets
def parapets(root):
    parent=court(root,"Roof terraces")
    def frill(s,w,h):
        rect(s,"ivory2",-w,-.064,h-1.313,w,.514,h-.016)
        for z,tone,d,b in ((-.047,"cream",.196,.094),(-.148,"cove",.131,.025),(-.897,"line",.14,.037),(-.993,"ivory",.222,.151),(-1.159,"cream",.237,.124),(-1.294,"honey",.16,.062)):
            rect(s,tone,-w,-d,h+z-b/2,w,.561,h+z+b/2,.012)
        count=round(2*w/.641)
        for j in range(count):
            x=(j+.5)*2*w/count-w
            for sign in (-1,1):
                stroke(s,"nephrite",curve([(x+sign*u,h-b) for u,b in ((.043,.827),(.18,.756),(.141,.564),(.032,.444),(.095,.291),(.222,.347),(.194,.461),(.147,.412))],4),-.103,.049)
                shard(s,"onyx",x,-.118,h-.539,.209*sign,-.17,.047,.042*sign)
            medallion(s,x,-.123,h-.301,.085,6)
            shard(s,"carnelian",x,-.106,h-.414,0,-.337,.054)
        for i in range(count*4):
            x=(i+.5)*w/(2*count)-w
            box(s,"warm",(x,-.162,h-1.217),(.088,.117,.14))
    s=skin()
    frill(s,FRAME,PEAK)
    rect(s,"warm",-FRAME,-.045,PEAK-1.213,FRAME,1.286,PEAK-.094)
    rect(s,"cream",-FRAME,.473,PEAK-.116,FRAME,1.372,PEAK,.021)
    quad4(s,"Pishtaq crest • inlaid lilies",parent,0,PORTAL)
    s=skin()
    frill(s,(EDGE-FRAME)/2,FENCE)
    facing(s,"Roof crest • inlaid lilies",parent)
    s=skin()
    # Exposed roof, inspection paths and drains. Open internal volumes omitted.
    for j in range(35):
        x=(j-17)*1.573
        h=min(FACE-.478,FACE+EDGE-abs(x)-.969)
        box(s,"sand",(x,0,DECK+.006),(.023,2*h,.016))
        box(s,"honey",(0,x,DECK+.007),(2*h,.018,.016))
    for i in range(4):
        a=(i+.5)*pi/2
        for k in range(7):
            plate(s,"ivory",a,28.219+k*.416,DECK+.103+k*.083,1.614,.206+.166*k,.432,.018)
    finish(s,"Chamfered roof paving",parent)
    s=skin()
    for x in (-8,8):
        box(s,"ivory",(x,1.721,30.044),(3.291,1.356,5.356))
        rect(s,"cream",x-1.736,.974,32.604,x+1.736,2.491,32.768,.028)
        box(s,"teak",(x,2.402,28.494),(1.12,.039,2.182))
        for k in range(9):
            box(s,"bronze",(x,2.432,27.498+.228*k),(1.137,.024,.023))
    quad4(s,"Roof access bays",parent,0,PORTAL)

# Assembly: plinth
def plinth(root):
    parent=court(root,"White platform")
    s=skin()
    seed=[63077]
    step=PAD*2/39
    paths=[-PAD,-5.5*step,-4.5*step,4.5*step,5.5*step,PAD]
    # Keep the ascending stair slots open through the top pavement.
    limit=-PAD+9.938
    rect(s,"warm",-PAD+.112,limit,-.039,PAD-.112,PAD-.112,FOOT-.045)
    for i,(a,b) in enumerate(zip(paths,paths[1:])):
        if i%2==0:
            rect(s,"ivory",a+(.112 if not i else 0),-PAD+.108,-.019,b-(.112 if i==4 else 0),limit,FOOT-.045)
            continue
        flights=30
        m=(a+b)/2
        run=9.938/flights
        for k in range(flights):
            h=(k+1)*FOOT/flights
            y=-PAD+k*run
            rect(s,stone(seed),a,y-.017,-.021,b,y+run,h,.01)
            rect(s,"cream",a,y-.039,h-.057,b,y+.031,h+.009,.011)
        for d in (-1,1):
            u=m+d*(step/2-.109)
            rect(s,"cream",u-.1,-PAD,-.043,u+.1,limit,FOOT,.012)
            cartouche(s,"honey",u,-PAD-.012,2.69,.132,5.139,.016)
            for p in range(6):
                v=-PAD+1.85*p
                z=p*1.85*FOOT/9.938
                rod(s,"fillet",(u-.12*d,v,z+.161),(u-.12*d,v,z+1.069),.029,9)
            rod(s,"fillet",(u-.12*d,-PAD,1.069),(u-.12*d,limit,FOOT+1.069),.042,9)
    for i in range(39):
        a=(i-19.5)*step
        b=a+step
        y=limit if abs(i-19)==5 else -PAD
        for j in range(69):
            t=-PAD+j*2*PAD/69
            u=t+2*PAD/69
            if u<=y or (abs((a+b)/2)<19 and abs(t)<19): continue
            start=max(t,y)
            for k in range(2):
                x=a+(b-a)*.5*k
                rect(s,stone(seed),x+.004,start+.004,FOOT-.064,x+step/2-.004,u-.004,FOOT)
    finish(s,"Plinth • 95.69 m square with two stair slots",parent)
    s=skin()
    for key,r,z,t in (("warm",3.468,0,4.808),("cut",3.489,4.795,4.871),("ivory",3.541,4.869,5.216),("honey",3.571,5.216,5.292),("cream",3.567,5.291,5.475),("milk",3.625,5.469,FOOT-.003)):
        scallop(s,key,8,r,r,z,t,pi/8)
    for i in range(8):
        a=tau*i/8
        for j in (-1,1):
            plate(s,"cream",a,3.211,2.303,.117,4.604,.117,.017,1.241*j)
        for z,q in ((1.627,3.016),(3.898,1.209)):
            for d in (-1,1):
                plate(s,"line",a,3.224,z+d*q/2,2.262,.054,.049)
                plate(s,"line",a,3.224,z,.054,q,.049,dx=1.111*d)
    quad4(s,"Octagonal minaret platform",parent,0,SPIRE,0,SPIRE)

# Assembly: consoles
def consoles(root):
    parent=court(root,"Marble terrace dado")
    step=2*PAD/39
    for faceidx in range(4):
        s=skin()
        seed=[119+faceidx]
        for i in range(-18,19):
            u=step*i
            if faceidx==0 and abs(i)==5: continue
            x0,x1=u-step/2,u+step/2
            ashlar(s,x0,x1,0,0,4.778,1.162,.69,seed,.16)
            rect(s,"warm",x0,.044,4.566,x1,.183,FOOT-.013)
            for z,h,d,key in ((.096,.181,.172,"warm"),(.212,.081,.139,"cream"),(3.176,.112,.069,"honey"),(3.278,.092,.088,"ivory"),(4.693,.133,.066,"cream"),(4.936,.39,.09,"warm"),(5.19,.137,.133,"cream"),(5.291,.092,.206,"honey"),(5.383,.127,.249,"milk"),(5.493,.094,.103,"warm"),(5.561,.072,.186,"cream")):
                rect(s,key,x0,-d,z-h/2,x1,.162,z+h/2,.015)
            for z,h in ((1.672,2.699),(3.935,1.128)):
                for b,d,key,q in ((.211,.012,"line",.025),(.293,.029,"milk",.058),(.433,.013,"sand",.031)):
                    cartouche(s,key,u,-d,z,step-b,h-b+.215,q,.038)
            niche(s,"ivory",u,-.022,.237,1.597,2.5,"line")
            rect(s,"warm",x0+.011,-.086,.166,x0+.089,.152,4.712)
            for d in (-1,1):
                u1=u+.518*d
                niche(s,"ivory2",u1,-.046,.239,.406,.832,"sand")
            if faceidx!=0 and abs(i)<2:
                grille(s,u,-.053,.221,.684,2.077,True,True)
            if abs(i)==3 and faceidx!=0:
                rect(s,"sand",u-.48,-.058,.261,u+.48,.129,2.057)
                cartouche(s,"mastic",u,-.072,1.123,.824,1.743,.033,.044)
                for j in range(4):
                    box(s,"line",(u-.286+j*.192,-.078,1.136),(.032,.036,1.623))
            # Low outer edge visible against the paving.
            rect(s,"cream",x0,-.035,FOOT-.017,x1,.173,FOOT+.088)
            rect(s,"warm",x0-.021,-.049,FOOT+.044,x0+.124,.199,FOOT+.231,.014)
        finish(s,"Plinth panelling "+str(faceidx),parent,radial(faceidx*pi/2,PAD,0),faceidx*pi/2)

# Assembly: riverfront
def riverfront(root):
    s=skin()
    seed=[9141]
    half=75.21
    # Section of the riverfront terrace directly beneath the white platform.
    rect(s,"oxide",-half,-NORTH,0,half,NORTH-.296,BANK-.117)
    for j in range(16):
        z=.05+j*.433
        box(s,"rust" if j%3 else "dusk",(0,0,z),(half*2+.025,2*NORTH-.567,.097),bevel=.011)
    for j in range(25):
        a,b=-half+j*half*.08,-half+(j+1)*half*.08
        rect(s,"dusk",a,NORTH-.416,.184,b,NORTH-.139,7.815)
    for k,c,d,t,w in ((0,"rust",.114,.49,.23),(.49,"oxide",.184,.172,.43),(.668,"siena",.209,.146,.38),(7.51,"clay",.067,.392,.42),(7.902,"oxide",.125,.212,.52),(8.121,"buff",.146,.099,.54),(8.223,"dusk",.189,.214,.61),(8.445,"rose",.219,.129,.63),(8.58,"red",.294,.12,.73)):
        rect(s,c,-half,NORTH+d-w,k,half,NORTH+d,k+t,.015)
    finish(s,"Yamuna retaining wall • 8.70 m datum",root)
    s=skin()
    # Blocked arches at the river level. The stone insets are profiled in depth.
    w=half/25
    for d in (-1,1):
        rect(s,"clay",d*2.644-.389,-.011,.726,d*2.644+.389,.247,7.694)
        for z in (1.034,4.687,7.261):
            box(s,"rust",(d*2.641,-.019,z),(.733,.034,.128))
    rect(s,"red",-w,-.004,6.77,w,.238,7.658)
    arch=ogee(0,2.279,4.449,6.723,31)
    for k in range(2):
        a=[(x,0,z) for x,z in arch]
        b=[(x,0,6.78) for x,z in arch] if k else [(x,.163,z) for x,z in arch]
        loft(s,"clay" if k else "rust",[a,b],False)
    for i,c in enumerate(("cream","oxide","buff")):
        q=2.346+.077*i
        path=[(-q,.769)]+ogee(0,q,4.459,6.797+.082*i,28)+[(q,.769)]
        tube(s,c,[(x,-.021,z) for x,z in path],.046 if i!=1 else .031,7)
    for j in range(3):
        x=(j-1)*1.264
        h=6.312-.796*abs(j-1)
        for k in range(2):
            hh=(4.301-.746)/2
            rect(s,stone(seed,RED),x-.558,.084,.867+k*hh,x+.558,.19,.867+(k+1)*hh-.128)
            cartouche(s,"buff",x,.063,1.673+k*hh,1.127,1.639,.052,.084)
        niche(s,"red",x,.078,4.399,.987,h-4.399,"buff")
    for d in (-1,1):
        medallion(s,d*2.116,-.022,6.635,.268,12,"cream")
        for j in range(14):
            x=d*(w-.128)
            z=.929+j*.48
            panel(s,"ivory",[(x-.153,z),(x,z-.249),(x+.153,z),(x,z+.249)],-.059)
            panel(s,"onyx",[(x-.105,z),(x,z-.164),(x+.105,z),(x,z+.164)],-.071)
    for i in range(12):
        x=-w+(i+.5)*w/6
        for j in (-1,1):
            stroke(s,"ivory",[(x-w/12,-j*.101+7.928),(x,j*.101+7.928),(x+w/12,-j*.101+7.928)],-.138,.053)
    src=finish(s,"Blocked Yamuna arch",root,(0,NORTH,0),pi)
    for i in range(1,13):
        for d in (-1,1):
            repeat(src,root,(d*i*2*w,NORTH,0),pi)

# Assembly: pavement
def pavement(root):
    s=skin()
    seed=[29456]
    rect(s,"rust",-75.21,-NORTH,BANK-.136,75.21,NORTH,BANK-.027)
    # Interlocking red stars and white lozenges on the upper terrace.
    unit=75.21/52
    k=NORTH/39
    for i in range(-52,52):
        for j in range(-39,39):
            x=(i+.5)*unit
            y=(j+.5)*k
            if max(abs(x),abs(y))<PAD-.8: continue
            z=BANK-.009
            rect(s,stone(seed,RED),x-unit*.499,y-k*.499,z-.049,x+unit*.499,y+k*.499,z)
            for d in (-1,1):
                for u in (-1,1):
                    solid(s,"warm" if (i+j)%3 else "ivory",[(x+d*r*unit,y+u*t*k,BANK) for r,t in ((.011,.011),(.133,.356),(.497,.497),(.356,.133))][::(-u*d)])
    finish(s,"Charbagh terrace • lozenges and eight point stars",root)
    s=skin()
    # Perforated red sandstone guard rail with pointed caps.
    pitch=75.21/32
    box(s,"rose",(0,0,.112),(pitch,.304,.224))
    box(s,"red",(0,0,.872),(pitch,.284,.133),bevel=.016)
    box(s,"siena",(0,0,.954),(pitch,.327,.052))
    rect(s,"clay",-pitch/2-.138,-.172,0,-pitch/2+.138,.172,1.101,.022)
    turn(s,"siena",[(.142,1.064),(.146,1.107),(.091,1.183),(.019,1.224),(0,1.234)],12,(-pitch/2,0,0))
    span=pitch/2-.082
    for j in range(7):
        x=(j-3)*span/3.5
        for u in (-1,1):
            for m in range(2):
                z=.222+m*.291
                beam(s,"red",(x,0,z),(x+.152*u,0,z+.146),.098,.066)
                beam(s,"dusk",(x+.152*u,0,z+.146),(x,0,z+.292),.098,.066)
                oval(s,"clay",(x+.152*u,0,z+.146),(.057,.062,.057),7,5)
    obj=finish(s,"Red lattice balustrade",root,(pitch*.5,NORTH-.148,BANK))
    for j in range(-32,32):
        x=(j+.5)*pitch
        if j: repeat(obj,root,(x,NORTH-.148,BANK))
        if abs(x)>pitch*4: repeat(obj,root,(x,-NORTH+.192,BANK))
    s=skin()
    # The stairs are on either side of the raised terrace projection.
    rect(s,"oxide",-9.4,-NORTH-5.434,0,9.4,-NORTH,BANK-.097)
    for j in range(3):
        rect(s,"red",-9.4,-NORTH-5.434+j*1.813,BANK-.127,9.4,-NORTH-3.635+j*1.813,BANK)
    for i in range(-4,4):
        repeat(obj,root,((i+.5)*pitch,-NORTH-5.256,BANK))
    for d in (-1,1):
        for j in range(9):
            t=GRASS+(j+1)*(BANK-GRASS)/9
            a,b=sorted((d*(12.439-.338*j),d*(12.439-.338*(j+1))))
            rect(s,"clay",a,-NORTH-5.418,GRASS-.29,b,-NORTH,t)
            rect(s,"rose",a-.013,-NORTH-5.449,t-.039,b+.013,-NORTH,t,.011)
        beam(s,"clay",(d*12.889,-NORTH-5.409,GRASS+.116),(d*9.433,-NORTH-5.409,BANK+.115),.267,.308)
    finish(s,"Charbagh landing and step returns",root)

# Assembly: rill
def rill(root):
    s=skin()
    seed=[49831]
    # Only the north arm of the charbagh. The basin centre is half of the
    # published garden dimension south of the terrace.
    edge=BASIN+13.4
    floor=GRASS
    a,b=-192.1,-63.769
    rect(s,"oxide",-61.3,-edge,0,61.3,-NORTH,GRASS-.262)
    for d in (-1,1):
        for i in range(7):
            z=i*1.
            box(s,"dusk",(d*61.271,-(edge+NORTH)*.5,z+.481),(.082,edge-NORTH,.216))
            if d>0: box(s,"dusk",(0,-edge,z+.481),(122.62,.062,.216))
        for j in range(40):
            y0=-edge+j*(edge-NORTH)/40
            y1=y0+(edge-NORTH)/40
            for k in range(6):
                x=19.3+7*k
                rect(s,stone(seed,("herb","sod","sod","moss","herb")),min(x*d,(x+7)*d),y0,GRASS-.271,max(x*d,(x+7)*d),y1,GRASS-.096)
            for m in range(3):
                u=14.8+m*1.505
                x0,x1=sorted((u*d,(u+1.499)*d))
                for j1 in range(2):
                    rect(s,stone(seed,RED),x0,y0+j1*(y1-y0)/2,GRASS-.281,x1,y0+(j1+1)*(y1-y0)/2-.007,GRASS)
        for u in (14.812,19.289):
            box(s,"sand",(d*u,-(edge+NORTH)/2,GRASS-.039),(.138,edge-NORTH,.122))
        for j in range(21):
            y=a+j*(b-a)/21
            v=y+(b-a)/21
            x0,x1=sorted((4.491*d,14.8*d))
            rect(s,stone(seed,("sod","herb","moss")),x0,y,GRASS-.276,x1,v,GRASS-.041)
            for i in range(3):
                u=y+i*(v-y)/3
                for t in range(2):
                    x=2.781+t*.86
                    rect(s,stone(seed,RED),min(x*d,(x+.854)*d),u,GRASS-.265,max(x*d,(x+.854)*d),u+(v-y)/3-.008,GRASS+.027)
            center=(y+v)/2
            for sign in (-1,1):
                ribbon(s,"buff",[(x*d,center+r*sign) for x,r in ((4.548,1.246),(5.946,1.246),(7.58,2.689),(9.844,2.689),(11.792,1.249),(14.782,1.249))],.257,GRASS+.026,.065)
            box(s,"buff",(d*8.694,center,GRASS-.014),(.207,v-y,.052))
        for x,w,h,c in ((2.699,.189,.0,"ivory"),(2.577,.099,-.033,"sand"),(4.506,.11,.046,"rose")):
            box(s,c,(d*x,(a+b)/2,GRASS+h-.141),(w,b-a,.285))
        rect(s,"clay",min(d*12.222,d*14.801),-edge,GRASS-.275,max(d*12.222,d*14.801),a,GRASS-.041)
    rect(s,"rose",-14.8,b,GRASS-.27,14.8,-NORTH,GRASS)
    rect(s,"edge-water",-2.543,a,GRASS-.278,2.543,b,GRASS-.118)
    for v in (a,b):
        box(s,"warm",(0,v,GRASS-.139),(5.507,.213,.28))
    rect(s,"clay",-12.311,-edge,GRASS-.284,12.311,a,GRASS+.022)
    # The central raised tank at the garden cross-axis is a separate water level.
    for j in range(4):
        u=11.424-j*.41
        rect(s,("rose","cream","ivory","warm")[j],-u,-BASIN-u,GRASS+.021+j*.137,u,-BASIN+u,GRASS+.159+j*.137)
    rect(s,"edge-water",-8.816,-BASIN-8.816,GRASS+.564,8.816,-BASIN+8.816,GRASS+.627)
    for k in range(4):
        a1=pi/2*k
        x,y,z=radial(a1,8.948,GRASS+.636)
        box(s,"cream",(x,y-BASIN,z),(18.222,.292,.17),a1,.026)
    finish(s,"North garden • cross paths and raised tank",root)
    s=skin()
    rows=[]
    for j in range(464):
        y=a+(b-a)*j/463
        row=[]
        for k in range(33):
            x=(k-16)*.159
            amp=.00123*sin(9*y+1.79*x)+.00086*sin(7.1*x+10.201*y)+.000179*sin(29*y+19*x)
            row.append((x,y,GRASS-.094+amp))
        rows.append(row)
    loft(s,"charbagh-water",rows,False,True)
    finish(s,"Reflecting channel • rippled water",root)
    s=skin()
    turn(s,"patina",[(.204,-.113),(.204,.045),(.126,.067),(.104,.104),(.082,.188),(.05,.239),(.049,.472),(.086,.537),(.084,.583),(.031,.598),(.028,.701),(0,.703)],26)
    for z,r in ((.108,.105),(.319,.072),(.487,.063),(.566,.092)):
        ring(s,"fillet",r,z,.016,24,6)
    for j in range(8):
        a1=j*pi/4
        tube(s,"patina",[radial(a1,r,z) for r,z in ((.164,.064),(.124,.141),(.076,.188),(.054,.284))],.015,6)
    obj=finish(s,"Copper fountain",root,(0,a+4.029,GRASS-.094))
    for i in range(1,16):
        repeat(obj,root,(0,a+4.029+i*(b-a-8.058)/15,GRASS-.094))
    for i in (-1,0,1):
        for j in (-1,0,1):
            repeat(obj,root,(5.587*i,-BASIN+5.587*j,GRASS+.627),scale=1.18)

# Assembly: cypresses
def cypresses(root):
    parent=node("Cypress walks",root)
    sources=[]
    seed=[2331]
    for i in range(5):
        s=skin()
        rod(s,"bark",(0,0,-.093),(0,0,.919),.071,9)
        def radius(h):
            return .498*(1-.077*(h-.35))*min(1,sqrt(max(.003,(h-.265)/.109)),max(.003,(3.657-h)/.271)**.333)
        rows=[]
        for j in range(42):
            h=.269+j*.0826
            row=[]
            for m in range(32):
                a=m*tau/32
                r=radius(h)*sample(seed,.867,1.043)
                row.append(radial(a,r,h+sample(seed,-.019,.018)))
            rows.append(row)
        loft(s,"shaded",rows+[[radial(a,.093,3.652) for a in circle(0,tau,32)[:-1]],[(0,0,3.664)]])
        # Short upright branchlets break the clipped cypress silhouette.
        for k in range(2616):
            a=k*2.39996
            z=sample(seed,.336,3.61)
            r=radius(z)
            h=sample(seed,.057,.137)
            b=sample(seed,.038,.086)
            q=sample(seed,.982,1.121)
            col=stone(seed,("shaded","shaded","foliage0","foliage1","foliage0","foliage5","moss"))
            p=radial(a,r*.868,z-h*.74)
            tip=radial(a,r*q,min(3.686,z+h),b*.175)
            for j in (-1,1):
                u=radial(a,r*q-.01,z+h*.18,j*b*.81)
                solid(s,col,[p,u,tip][::j])
                solid(s,col,[p,radial(a,r*.918,z,j*b),u][::j])
        for j in range(33):
            a=2.3987*j
            x,y,t=radial(a,.496+sample(seed,0,.226),.08)
            oval(s,"herb",(x,y,t),(.153,.126,.149),6,4,.11)
            for q in range(2):
                oval(s,"sun" if j%3 else "saffron",(x+.085*q,y,t+.118),(.063,.073,.057),6,4)
        sources.append(s)
    trees={}
    for d in (-1,1):
        for j in range(21):
            i=(j+(1 if d<0 else 0))%5
            x=d*8.694
            y=-192.1+(j+.5)*128.331/21
            az=sample(seed,0,tau)
            scale=sample(seed,.871,1.161)
            if i not in trees:
                obj=finish(sources[i],"Cypress "+str(i),parent,(x,y,GRASS),az)
                obj.scale=(scale,)*3
                trees[i]=obj
            else:
                repeat(trees[i],parent,(x,y,GRASS),az,scale)
    # Group the clipped specimen trees clear of the oblique sightlines.
    stock={}
    for d in (-1,1):
        for j in range(14):
            if j<7:
                x=d*(54+sample(seed,-3.126,3.126))
                y=-141+j*11.624
                height=sample(seed,4.102,7.55)
                width=sample(seed,.928,1.462)
            else:
                x=d*(21+(j-7)*4.416)
                y=-64+sample(seed,-2,1.891)
                height=sample(seed,2.53,4.14)
                width=sample(seed,1.106,1.52)
            u=j%4
            if u not in stock:
                s=skin()
                taper(s,"bark",[(0,0,-.064),(.011,.012,.317),(0,0,.703)],.032,.012,7)
                for k in range(23):
                    a=2.3999*k
                    r=.069+.269*sqrt(1-k/23)
                    h=.526+.403*k/23+sample(seed,-.05,.049)
                    t=radial(a,r,h)
                    rod(s,"bark",(0,0,.289+.009*k),t,.0111,6)
                    key="foliage"+str(1+(k%3))
                    oval(s,key,t,(.147,.147,.147),9,6,.213)
                    for m in range(32):
                        phi=sample(seed,0,tau)
                        b=sample(seed,-.41,1.53)
                        p=(t[0]+.137*cos(phi)*cos(b),t[1]+.137*sin(phi)*cos(b),h+.137*sin(b))
                        oval(s,stone(seed,("foliage0","foliage1",key,key,"foliage3")),p,(.041,.046,.053),5,3,.347)
                src=finish(s,"Garden grove "+str(u),parent,(x,y,GRASS-.069),j*.877)
                stock[u]=src
                src.scale=(height*width,height*width,height)
            else:
                repeat(stock[u],parent,(x,y,GRASS-.069),j*.877,(height*width,height*width,height))

# Assembly: surfacing
def surfacing(root):
    # Original veining and mineral coarseness, generated in true metric space.
    masonry_surface("Makrana",dict.fromkeys(WHITE+("cut","cove","sand"),.136),"polished",4.715,448,476)
    masonry_surface("Red sandstone",dict.fromkeys(RED+("oxide","rust","buff","blush"),.329),"ashlar",3.973,320,913)
