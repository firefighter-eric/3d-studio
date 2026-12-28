"""Potala Palace. Red Hill, looking north. All stations and heights in metres.

The 50 m bar on the plan sets the scale of the court and the approach.
The upper parapet corners are registered to the southern and southeast views.
A building's XY stations refer to the top of its battered masonry, before
the projecting penbe band. The floor under the entrance is zero.
"""

finishes.update({
    "wash":("fffaf1",.01,.84), "new-wash":("fffffa",0,.78),
    "wine":("772f2a",0,.77), "haematite":("722a23",0,.79),
    "saffron":("cc8737",.02,.76), "willow":("4b211e",0,.91),
    "brushwood":("3b1c19",.02,.83), "redwood":("742f1d",.05,.53),
    "sill":("34201a",.06,.58), "taiga":("4f3021",.05,.66),
    "black":("251f20",.03,.71), "lattice":("482721",.06,.49),
    "shutter":("613228",.03,.68), "shade":("1d1616",0,.74),
    "oiled":("a75d2e",.08,.46), "robe":("c53e39",0,.86),
    "silk":("f6eee0",.03,.88), "wool":("cec3ac",.01,.86),
    "lapis":("183b59",.19,.52), "verdigris":("478278",.21,.52),
    "gilding":("efaa31",.77,.29), "goldleaf":("ffd165",.76,.28),
    "aged-copper":("b2702b",.67,.37), "glass-brown":("352a29",.47,.23),
    "rock0":("766659",.02,.95), "rock1":("897662",.01,.88),
    "rock2":("5d554e",.01,.91), "rock3":("a18d7a",.01,.93),
    "loess":("77664d",.01,.94), "grass":("8c8150",.01,.88),
    "scree":("beaa92",.02,.88), "arga":("baa58f",.02,.79),
    "step":("cfbcaa",.04,.74), "terra":("b58662",0,.84),
    "bronze":("b48a55",.66,.35),
})
# A cache per assembly keeps edit propagation within a family of buildings.
stock={}

def instance(group,name,detail,p,az=0,scale=1,rake=0):
    if name in stock:
        obj=repeat(stock[name],group,p,az,scale)
    else:
        s=skin()
        if detail=="banner": banner(s)
        elif detail=="door": door(s)
        elif detail[0]=="window": window(s,detail[1])
        elif detail[0]=="bay": bay(s,*detail[1:])
        elif detail[0]=="curtain": curtain(s,*detail[1:])
        elif detail[0]=="wheel": wheel(s,*detail[1:])
        elif detail[0]=="golden_roof": golden_roof(s,detail[1])
        elif detail[0]=="roughstone": roughstone(s,detail[1])
        else: raise ValueError(name)
        obj=finish(s,name,group,p,az)
        obj.scale=(scale,)*3 if isinstance(scale,(float,int)) else scale
        stock[name]=obj
    if rake:
        obj.rotation_euler.x=-atan2(rake,1)
    return obj

def wheel(s,x,y,z,r,deep=False):
    """Gold emblem on a vertical panel, with raised hub and eight spokes."""
    for a in range(8):
        t=a*pi/4
        p=(x+r*.81*cos(t),y,z+r*.81*sin(t))
        rod(s,"gilding",(x,y,z),p,r*.048,8)
        if deep:
            oval(s,"goldleaf",p,(r*.085,r*.065,r*.085),10,6)
    for rr,b in [(.24,.061),(.69,.048),(.88,.088)]:
        pipe(s,"goldleaf" if rr>.8 else "gilding",
             [(x+rr*r*cos(a),y,z+rr*r*sin(a)) for a in circle(0,tau,40)],b*r,8)
    rod(s,"gilding",(x,y+.04,z),(x,y-.09,z),r*.18,16)

def valance(s,w,z,y,h,red=False):
    """Pleated shamthab with woven red, blue and ochre selvedges."""
    m=max(24,round(w*6)*4)
    def pleat(a,k):
        t=(a-.5)*w
        c=cos(a*m*pi*.5)
        return (t,y-(.046+.047*k)*c-k*.07,z-h*k*(1+.033*c+.045*cos(t*4)))
    strips=[(0,.075,"silk"),(.075,.185,"lapis" if red else "wool"),
            (.185,.255,"saffron"),(.255,.91,"robe" if red else "silk"),
            (.91,1,"silk" if red else "wool")]
    for a,b,key in strips:
        loft(s,key,[[pleat(i/m,k) for i in range(m+1)] for k in (b,a)],False,True)
    if red:
        for i in range(1,m//4,2):
            x,y0,z0=pleat(4*i/m,.55)
            box(s,"wool",(x,y0-.009,z0),(.026,.028,h*.51))

def window(s,kind):
    # One deep-set Tibetan opening. Wide black trapezoidal painted margins,
    # timber sill, offset leaf, transoms, stop beads and hood under the lintel.
    if kind=="vent":
        box(s,"black",(0,-.022,0),(.38,.06,.62))
        for z in (-.31,.31):
            box(s,"oiled",(0,-.09,z),(.5,.18,.063))
        box(s,"sill",(0,-.14,.39),(.92,.36,.095))
        return
    white=kind in ("white","large","veil")
    sash=kind in ("white","red","veil","large","court")
    border="black" if white or kind=="court" else "haematite"
    loft(s,border,[[(-w,.13,z),(-w,-.04,z),(w,-.04,z),(w,.13,z)]
                   for z,w in ((-1.66,1.045),(1.58,.79))],smooth=False,caps=True)
    box(s,"shade",(0,-.062,0),(1.41,.106,2.9))
    box(s,"silk" if kind=="veil" else "glass-brown",(0,-.122,0),(1.164,.023,2.65))
    for i in (-1,1):
        box(s,"lattice",(i*.632,-.144,0),(.122,.154,2.89),bevel=.009)
        box(s,"taiga",(0,-.164,i*1.38),(1.48,.179,.094),bevel=.012)
    if sash:
        for x in (-.382,-.188,0,.188,.382):
            box(s,"oiled" if x==0 else "shutter",(x,-.154,0),(.068 if x==0 else .025,.04,2.66))
        for j in range(-6,7):
            box(s,"lattice",(0,-.162,j*.199),(1.19,.055,.028 if j not in (-3,3) else .074))
        for a in (-1,1):
            for z in (-.8,.84):
                box(s,"bronze",(a*.551,-.223,z),(.125,.04,.079))
                rod(s,"goldleaf",(a*.52,-.225,z),(a*.52,-.25,z),.02,8)
    if kind=="large":
        for x in (-.809,.809):
            box(s,"sill",(x,-.28,0),(.18,.3,3.21),bevel=.021)
            for z in (-1.44,1.48):
                box(s,"aged-copper",(x,-.28,z),(.203,.322,.09))
        for z,key,w in [(1.695,"saffron",2.43),(1.79,"robe",2.56),(1.9,"black",2.72)]:
            box(s,key,(0,-.355,z),(w,1,.094))
    for z,d,w,h,key in [(-1.56,.17,1.61,.12,"sill"),(-1.46,.262,1.82,.103,"taiga"),
                         (1.45,.251,1.908,.11,"taiga"),(1.536,.342,2.117,.1,"redwood"),
                         (1.625,.39,2.31,.096,"sill")]:
        box(s,key,(0,-d+.052,z),(w,2*d,h),bevel=.011)
    for x in (-.62,-.31,0,.31,.62):
        box(s,"redwood",(x,-.24,1.318),(.112,.402,.172))
        box(s,"oiled",(x,-.34,1.384),(.152,.431,.072))
    if kind in ("veil","large","court"):
        valance(s,2.19,1.56,-.75,.38)

def tower(s,r,h,key="wash"):
    turn(s,key,[(0,0),(r+.055*h,0),(r,h-1),(r,h),(0,h)],80)
    for z,k,t,b in [(h-1.24,"sill",.15,.16),(h-1.08,"brushwood",.18,.93),
                    (h-.16,"redwood",.27,.12),(h-.04,"new-wash",.29,.08)]:
        drum(s,k,r+t,z,z+b,80)

def hall(group,tag,x1,x2,y1,y2,z0,z,key="wash",rake=.048,band=1.6,walk=False):
    """Tapered mass with four projecting friezes and a recessed flat roof.
    Return an indexed wall coordinate frame for the joinery.
    """
    w,d=x2-x1,y2-y1
    g=node(tag,group)
    s=skin()
    def outline(h):
        a=(z-h)*rake
        return [(x1-a,y1-a,h),(x2+a,y1-a,h),(x2+a,y2+a,h),(x1-a,y2+a,h)]
    ridge=z-.88 if not walk else z
    loft(s,key,[outline(z0),outline(ridge)],smooth=False,caps=True)
    rect(s,"arga" if not walk else "paving",x1,y1,ridge-.04,x2,y2,ridge+.027)
    if band:
        for h0,h1,a,k in [(-band-.19,-band,.36,"sill"),(-band,-band+.18,.43,"redwood"),
                          (-band+.18,-.26,.22,"willow"),(-.26,-.18,.32,"new-wash"),
                          (-.18,-.06,.443,"sill"),(-.06,0,.48,"terra")]:
            b=a+rake*max(0,-h0)
            for i in (-1,1):
                box(s,k,((x1+x2)/2,(y1+y2)/2+i*(d/2+b/2-.31),z+(h0+h1)/2),
                    (w+2*b,b+.62,h1-h0))
                box(s,k,((x1+x2)/2+i*(w/2+b/2-.31),(y1+y2)/2,z+(h0+h1)/2),
                    (b+.62,d-1.24,h1-h0))
    if z0>=9 and not tag.startswith(("sky-light","west-attic","lower-chapel","portico","gate-roof","western-clerestory")):
        # A solid toe continues below the lowest exposed corner. At the
        # edge of a steep ridge the terrain can fall below the corner.
        toe=outline(z0)
        bottom=1.31 if tag.startswith(("west-lodging","east-retainers","ridge","northern-stairhouse","east-rampart","high-east","east-shelter","east-roundhouse")) else max(.31,z0-29.62)
        loft(s,"rock0",[[ (a,b,bottom) for a,b,c in toe],toe],smooth=False,caps=True)
    finish(s,tag+"-walls",g)
    return g,(g,outline(z),z,rake)

def length_of(wall,i):
    low=wall[1]
    xa,ya,_=low[i]
    xb,yb,_=low[(i+1)%4]
    return hypot(xa-xb,ya-yb)

def wall_pt(wall,i,t,h,f=0):
    _,low,z,rake=wall
    xa,ya,_=low[i]
    a=i*pi*.5
    return (xa+t*cos(a)+((z-h)*rake+f)*sin(a),
            ya+t*sin(a)-((z-h)*rake+f)*cos(a),h)

def openings(wall,side,first,last,n,levels,kind="white",sc=1,skip=()):
    g,_,_,rake=wall
    for j in range(n):
        t=first+(last-first)*(j+.5)/n
        for i,h in enumerate(levels):
            if j in skip or (j,i) in skip: continue
            asset="veil" if kind=="mix" and (j+int(t*2.6)+i)%6==0 else "white" if kind=="mix" else kind
            instance(g,asset+"-window",("window",asset),wall_pt(wall,side,t,h,.012),side*pi/2,sc,rake)


def cornice(g,wall,side,top,ht=1.6,spacing=3.3):
    length=length_of(wall,side)
    s=skin()
    n=max(2,round(length/spacing))
    for i in range(1,n):
        t=i*length/n
        for v in (.35,.68):
            x,y,z=wall_pt(wall,side,t,top-ht*v,.24)
            a=pi*side*.5
            box(s,"aged-copper",(x,y,z),(.27,.07,.159),a)
            rod(s,"goldleaf",(x,y,z),(x+.081*sin(a),y-.081*cos(a),z),.059,8)
    finish(s,"copper-plaques",g)

def banner(s):
    # Victory banner with a turned finial, hanging tassels and hoops.
    def body(key,profile):
        turn(s,key,profile,28)
    body("gilding",[(0,0),(.24,0),(.24,.16),(.14,.2),(.122,.57),(.42,.69)])
    drum(s,"black",.393,.65,2.35,32)
    for z in (.67,.91,2.24,2.39):
        drum(s,"gilding",.461,z,z+.077,32,bevel=.018)
    body("goldleaf",[(.47,2.46),(.44,2.539),(.22,2.63),(.16,2.74),
                     (.28,2.89),(.26,3.1),(.1,3.22),(.135,3.26),(0,3.71)])
    for i in range(12):
        a=i*tau/12
        r=.396
        rod(s,"saffron" if i%3 else "silk",radial(a,r,.72),radial(a,r,2.3),.023,6)
        rod(s,"robe",radial(a,.45,2.38),radial(a+.28,.45,1.95),.022,6)

def banners(g,x1,x2,y,z,n=6,k=1):
    for i in range(n):
        x=x1+(x2-x1)*i/(n-1)
        instance(g,"victory-banner","banner",(x,y,z),0,k*(.85 if i%3==1 else 1))

def bay(s,w,h,cols,fold=True):
    box(s,"sill",(0,-.35,0),(w,1.,h))
    box(s,"saffron",(0,-.88,0),(w-.24,.14,h-.18))
    for j in range(cols):
        pitch=(w-.34)/cols
        x=-(w-.34)/2+(j+.5)*pitch
        box(s,"oiled",(x,-.995,0),(pitch-.13,.109,h-.34))
        for i in range(1,6):
            box(s,"aged-copper",(x,-1.067,-h/2+.08+i*(h-.2)/6),(pitch-.12,.079,.064))
        for i in range(-2,3):
            box(s,"brass-trim",(x+pitch*i*.171,-1.066,0),(.038,.068,h-.31))
    for j in range(cols+1):
        x=(j/cols-.5)*(w-.34)
        box(s,"redwood",(x,-1,0),(.146,.31,h))
        for zz in (-1,1):
            box(s,"gilding",(x,-1,zz*(h/2-.29)),(.18,.345,.114))
            box(s,"lapis",(x,-1,zz*(h/2-.127)),(.247,.373,.12))
    for i,color in enumerate(["sill","lapis","saffron","redwood","sill"]):
        box(s,color,(0,-.64,h*.5+i*.099),(w+.1+i*.17,1.34+i*.21,.103))
    for i in range(cols*3):
        x=(w+.22)*((i+.5)/(cols*3)-.5)
        box(s,"verdigris",(x,-.92,h*.5-.17),(.133,.943,.125))
    if fold: valance(s,w+.735,h*.5+.223,-1.835,.86,True)

def bay_stack(g,wall,mid,width,levels,cols):
    for h in levels:
        instance(g,"silk-canopy-"+str(cols),("bay",width,3.147,cols),wall_pt(wall,0,mid,h,.02),0,1,.038)

def knot(s,cx,y,cz,w):
    """Offset white braid crossings on the black festival hangings."""
    a=w/6.62
    for u in (-1,0,1):
        for v in (-1,0,1):
            x=cx+(u-v)*a
            z=cz+(u+v)*a
            for sign in (-1,1):
                for side in (-1,1):
                    p=(x+sign*a,y,z)
                    q=(x,y-.007*sign*side,z+side*a)
                    if (sign==1 and (u==1 if side==1 else v==-1)) or sign==-1:
                        beam(s,"silk",p,q,.025,a*.414)
            if u==v or u==-v:
                box(s,"robe",(x,y-.028,z),(a*.23,.022,a*.23))

def curtain(s,w,h,cols=3,entrance=False):
    for i in range(cols):
        a=w/cols
        x=(i-(cols-1)/2)*a
        base=.7 if entrance and i==1 else -h*.46
        def seam(t,j):
            return (x+(t-.5)*a,-.797-.072*cos(8*pi*t)-.067*sin(pi*j),
                    base+j*(.5*h-base)-.127*(1-j)*sin(t*pi))
        loft(s,"black",[[seam(k/36,j/8) for k in range(37)] for j in range(9)],False,True)
        loft(s,"wool",[[seam(k/36,v) for k in range(37)] for v in (0,-.023)],False,True)
        for t in (-.498,.498):
            box(s,"silk",(x+t*a,-.882,(base+.5*h)/2),(.072,.102,.5*h-base))
        if entrance and i==1:
            wheel(s,x,-.97,2.37,1.024,True)
        elif entrance:
            for z in (-1.13,2.525): knot(s,x,-.978,z,1.84)
            box(s,"wool",(x,-.929,.36),(a,.13,.108))
        else:
            knot(s,x,-.97,0,min(a*.767,h*.84))
    valance(s,w,.5*h+.13,-.991,.23)

def door(s):
    loft(s,"black",[[(-w,.216,z),(-w,-.123,z),(w,-.123,z),(w,.216,z)]
         for z,w in [(0,2.02),(4.214,1.669)]],smooth=False,caps=True)
    box(s,"shade",(0,-.22,2.08),(2.53,.25,4.16))
    for u in (-1,1):
        x=.54*u
        box(s,"redwood",(x,-.364,1.999),(1.061,.13,3.839),bevel=.017)
        for j in range(7):
            box(s,"shutter",(x+(j-3)*.141,-.442,2.035),(.127,.039,3.79))
        for j in range(4):
            box(s,"sill",(x,-.48,.26+1.132*j),(1.06,.072,.134))
            for k in range(5):
                rod(s,"gilding",(x+(k-2)*.201,-.49,.281+1.132*j),
                    (x+(k-2)*.201,-.566,.281+1.132*j),.034,10)
        wheel(s,u*.292,-.57,1.985,.209)
    for i in range(6):
        box(s,["lapis","oiled","verdigris","redwood","taiga","gilding"][i],
            (0,-.4,4.168+.128*i),(3.758+.317*i,1.21+i*.294,.13))
    valance(s,5.269,4.782,-1.82,.379)


def golden_roof(s,six=False):
    """Separate upper gables, swept lower hips, rolled copper seams and ridge."""
    sides=6 if six else 4
    R=5.78
    outer=[radial((j-.5)*tau/6,R,0)[:2] for j in range(6)] if six else \
          [(-7.37,-5.71),(7.37,-5.71),(7.37,5.71),(-7.37,5.71)]
    def surface(j,f,t):
        x,y=outer[j]
        u,v=outer[(j+1)%sides]
        x,y=x*(1-f)+u*f,y*(1-f)+v*f
        b=(2*f-1)**4
        z=.463+.542*t+3.762*t*t+.634*b*(1-t)**3
        if six:
            return x*(1-.85*t),y*(1-.85*t),z
        # The lower end planes die under the two vertical bargeboards.
        a=1-.603*min(1,t/.674) if j%2 else 1-.603*min(1,t/.674)+.057*max(0,(t-.674)/.326)
        return x*a,y*(1-t),z
    for j in range(sides):
        count=26 if six else 48 if not j%2 else 36
        end=.674 if not six and j%2 else 1
        def row(t,dz=0):
            return [(x,y,z+dz) for x,y,z in (surface(j,k/count,t) for k in range(count+1))]
        levels=circle(0,end,24)
        if not six and end==1: levels=sorted(levels+[.674])
        loft(s,"gilding",[row(t) for t in levels],False,True)
        loft(s,"aged-copper",[row(t,-.233) for t in levels[::-1]],False,True)
        loft(s,"goldleaf",[row(0,-.234),row(0)],False,False)
        for m in range(count):
            t=(m+.5)/count
            ribs=[surface(j,t,h) for h in levels]
            taper(s,"goldleaf",ribs,.068,.034 if six else .056,7)
            x,y,z=ribs[0]
            a=atan2(y,x)
            rod(s,"gilding",(x,y,z),(x+.071*cos(a),y+.071*sin(a),z),.098)
            if m in (1,count//2,count-2):
                rod(s,"bronze",(x,y,z-.53),(x,y,z-.129),.022,7)
                turn(s,"goldleaf",[(0,0),(.17,0),(.105,.203),(.096,.281),(0,.301)],14,(x,y,z-.761))
        # Underside of each hip with a dark purlin and exposed gold ends.
        for k in range(5):
            line=row(.044+.019*k,-.26-.091*k)
            pipe(s,"redwood" if k%2==0 else "aged-copper",line,.061,6)
        for m in range(count//2):
            u=(m+.5)/(count//2)
            x,y,z=surface(j,u,.094)
            x1,y1,z1=surface(j,u,.33)
            beam(s,"taiga",(x,y,z-.567),(x1,y1,z1-1.027),.151,.197)
            oval(s,"goldleaf",(x,y,z-.57),(.107,.101,.11),8,5)
        hip=[surface(j,0,t) for t in circle(0,.997 if six else .674,25)]
        x,y,z=hip[0]
        a=atan2(y,x)
        hip=[(x+r*cos(a),y+r*sin(a),z+h) for r,h in ((.345,.705),(.31,.477),(.19,.248))]+hip
        pipe(s,"goldleaf",hip,.145,10)
        for r,h in ((.28,.48),(.32,.676)):
            oval(s,"gilding",(x+r*cos(a),y+r*sin(a),z+h),(.215,.185,.173),12,8)
    if not six:
        for sign in (-1,1):
            edge=[surface(0,(sign+1)/2,t) for t in circle(.674,1,14)]
            edge+=[(x,-y,z) for x,y,z in edge[-2::-1]]
            solid(s,"redwood",edge[::sign])
            pipe(s,"goldleaf",edge,.158,10)
            for t in range(-3,4):
                box(s,"gilding",(2.93*sign,t*.37,2.73),(.18,.125,3.18-abs(t)*.693))
        for i in range(3):
            pipe(s,"goldleaf" if i%2 else "gilding",
                 [(j*.184,0,4.787+.119*i+.333*(j/18)**6) for j in range(-18,19)],.147,12)
    else:
        drum(s,"aged-copper",.942,4.626,4.888,48)
        turn(s,"goldleaf",[(1,4.66),(.951,4.94),(.597,5.087),(0,5.22)],48)
    for x,k in ([(0,1)] if six else [(-2.721,.735),(0,1),(2.721,.735)]):
        body=[(r*k,(z-5)*k) for r,z in [
            (0,4.96),(.527,4.96),(.53,5.092),(.407,5.15),(.512,5.224),(.616,5.451),
            (.596,5.636),(.454,5.775),(.279,5.862),(.194,6.101),(.386,6.206),(.442,6.414),
            (.441,6.592),(.304,6.749),(.172,6.865),(.154,7.226),(.243,7.341),(.236,7.503),
            (.123,7.652),(.1,8.019),(.149,8.117),(.134,8.294),(.05,8.383),(0,8.8)]]
        turn(s,"gilding",body,48,(x,0,5.))
        for z,r in [(5.044,.554),(5.939,.261),(6.065,.29),(6.918,.256),(7.056,.207),(7.144,.193),(7.759,.132)]:
            ring(s,"goldleaf",r*k,5+(z-5)*k,.051*k,40,7,(x,0,0))
        for a in range(16):
            t=a*tau/16
            oval(s,"goldleaf",(x+.554*k*cos(t),.554*k*sin(t),5+.432*k),(.096*k,.096*k,.18*k),8,5)


def flights(group,tag,points,width=6.1,rise=.175,maxsteps=7,cap=True):
    """Follow the hillside. Explicit landings leave room for a switchback."""
    g=node(tag,group)
    rad=width*.5
    for j,(x,y,h) in enumerate(points):
        s=skin()
        drum(s,"wash",rad+.386,.15,h-.09,32)
        drum(s,"step",rad+.386,h-.09,h,32,bevel=.019)
        finish(s,"turning-platform",g,(x,y,0))
    for j,((x,y,h),(u,v,z)) in enumerate(zip(points,points[1:])):
        L=hypot(u-x,v-y)
        az=atan2(v-y,u-x)
        if z<h or L<width: raise ValueError(tag)
        s=skin()
        if z==h:
            rect(s,"wash",0,-rad-.211,.121,L,rad+.211,h-.129)
            rect(s,"step",0,-rad-.211,h-.129,L,rad+.211,h-.003)
            assert len(s["v"])==16 and len(s["f"])==12
            finish(s,"level-connector",g,(x,y,0),az,span=L)
            continue
        start=rad+.43
        if tag in ("western-zigzag","eastern-zigzag") and j==0: start=5.938
        stop=L-rad-.43
        for a,b,t in [(0,start,h),(stop,L,z)]:
            rect(s,"wash",a,-rad+.172,.118,b,rad-.172,t-.129)
            rect(s,"step",a,-rad+.172,t-.129,b,rad-.172,t-.008)
        n=round((z-h)/rise)
        stages=max(1,round(n/maxsteps))
        # For the gently sloping outer approach distribute steps in small
        # flights, with a wider tread at each bend of the parapet.
        unit=(stop-start)/(n+(stages-1)*1.48)
        a=start
        for i in range(stages):
            ia=round(i*n/stages)
            ib=round((i+1)*n/stages)
            b=a+(ib-ia+(1.48 if i<stages-1 else 0))*unit
            za=h+(z-h)*ia/n
            zb=h+(z-h)*ib/n
            foundation=max(.085,za-.73)
            rect(s,"wash",a,-rad-.211,foundation,b,rad+.211,za+.015)
            if foundation>.1:
                rect(s,"wash",a,-rad-.21,.091,b,rad+.21,foundation)
            for m in range(ib-ia):
                ht=h+(z-h)*(ia+m+1)/n
                right=b if ia+m==ib-1 else a+unit*(m+1)
                rect(s,"step",a+unit*m,-rad+.11,za-.04,right,rad-.11,ht)
                box(s,"paving",(a+unit*m+.018,0,ht-.032),(.043,width-.18,.065),bevel=.006)
                if cap and width>4:
                    for side in (-1,1):
                        box(s,"arga",(a+unit*(m+.5),side*rad*.69,ht+.004),(unit-.01,.302,.014))
            for side in (-1,1):
                for key,base,top,wd in [("wash",max(.033,za-.407),zb+.756,.619),("brushwood",zb+.756,zb+1.076,.686),
                                         ("redwood",zb+1.076,zb+1.219,.769),("terra",zb+1.219,zb+1.301,.864)]:
                    if not cap and key=="brushwood": key="wash"
                    box(s,key,((a+b)*.5,side*(rad-.098),(base+top)*.5),(b-a+.009,wd,top-base))
            a=b
        for side in (-1,1):
            for x0,x1,t in [(0,start,h),(stop,L,z)]:
                if (x0 and j+2<len(points)) or (not x0 and j>0) or tag in ("western-zigzag","eastern-zigzag","east-landing"): continue
                rect(s,"wash",x0,-.272+side*(rad-.1),.1,x1,.272+side*(rad-.1),t+.82)
                rect(s,"redwood",x0,-.34+side*(rad-.1),t+.82,x1,.34+side*(rad-.1),t+1.05)
        finish(s,"wall-stair-flight",g,(x,y,0),az,risers=n,profile=(x,y,h,u,v,z,rad))
    return g

def bastion(group,name,x1,x2,y1,y2,h,levels,m,base=17):
    g,w=hall(group,name,x1,x2,y1,y2,base,h,"new-wash",.065,1.26)
    for i in range(4):
        L=length_of(w,i)
        cols=max(1,round(L/3.51)) if i%2 else m
        openings(w,i,.58,L-.58,cols,levels,"mix",(.811,1,.789))
    return g


def cut(x,y,routes):
    level=1e4
    for a,b,c,d,e,f,r in routes:
        if x<min(a,d)-r-5 or x>max(a,d)+r+5 or y<min(b,e)-r-5 or y>max(b,e)+r+5: continue
        u,v=d-a,e-b
        w=max(0,min(1,((x-a)*u+(y-b)*v)/(u*u+v*v)))
        dist=hypot(x-a-u*w,y-b-v*w)-r
        if dist<5:
            level=min(level,c+(f-c)*w-3.6+max(0,dist-.23)*2.37)
    return level

def ground(x,y):
    # Piecewise profiles from the front, oblique and lake views. Interpolate
    # the west terrace separately: the rock reaches the western windows.
    def mix(a,b,f):
        return a+(b-a)*max(0,min(1,f))
    def cross(coords):
        for (a,z),(b,w) in zip(coords,coords[1:]):
            if y<=b: return mix(z,w,(y-a)/(b-a))
        return .13
    west=cross([(-96,.13),(-84,.32),(-70,5.1),(-53,22.8),(-40,40),
                (-34,53),(-22,61),(-4,62),(8,58),(19,41.3),(40,16),(65,.2)])
    central=cross([(-86,.13),(-72,.14),(-65,4.1),(-55,13.8),(-40,26.7),
                   (-31,35),(-21,44.3),(-10,52),(26,55),(50,46),(62,37),
                   (73,28),(86,22),(101,4),(109,.17)])
    east=cross([(-79,.13),(-55,1),(-45,10),(-32,13),(-23,19),(-13,25.74),
                (4,42),(11,47),(24,45),(36,37),(58,7),(71,.15)])
    z=mix(central,west,(-x-64)/60) if x<0 else mix(central,east,(x-54)/69)
    z=mix(z,z*.793,max(0,(abs(x)-146)/30))
    # Infill the west end of the main wall and the north lookout.
    z+=7*exp(-((x+72)/29)**2-((y+31)/8)**2)
    z+=18*exp(-((x+58)/22)**2-((y-85)/13)**2)
    z+=11*exp(-((x-75)/19)**2-((y-54)/17)**2)
    z+=5*exp(-((x+126)/21)**2-((y+36)/12)**2)
    z+=6*exp(-((x+160)/14)**2-((y+25)/12)**2)
    z*=max(0,min(1,(185-abs(x))/4.82))
    d=.82*sin(.081*x-.243*y)+.81*sin(x*.324+.207*y)+1.04*sin(x*.132+.547*y)
    d+=.74*sin(x*.862+.883*y)+.53*sin(x*1.057-1.29*y)+.44*sin(x*2.16-y*1.412)
    z+=d*max(0,min(1,(z-.8)*.23))
    return max(.133,z)

def roughstone(s,j):
    r=[13799+114*j]
    a=sample(r,-.51,.51)
    rows=[]
    for k in range(5):
        row=[]
        for i in range(10):
            t=(i+sample(r,-.274,.274))*tau/10
            f=sample(r,.79,1.13)*[.84,1,.96,.731,.39][k]
            row.append((cos(t)*f+.041*k,sin(t)*f-.052*k,
                        -.781+k*.386+sample(r,-.102,.102)+f*a*cos(t)))
        rows.append(row)
    for m in range(4):
        loft(s,"rock"+str((j+(m==3 and j%4<2))%4),rows[m:m+2],smooth=False)
    solid(s,"rock"+str(j%4),rows[-1])
    solid(s,"rock2",rows[0][::-1])


# Assembly: red_palace
def red_palace(root):
    pal=node("potrang-marpo",root)
    g,w=hall(pal,"central-red-sanctuary",-72,-22.5,-3,8.8,46,109,"wine",.038,7.64)
    # Three paired openings to either side of the golden galleries.
    for i,x in enumerate((3.12,8.,13.1,36.5,41.69,46.43)):
        for j in (-1,1):
            c=x+j*1.141
            for k,h in enumerate([85.12,89.45,93.78,98.11]):
                kind="red" if k<3 or i in (1,4) else "veil"
                instance(g,kind+"-window",("window",kind),wall_pt(w,0,c,h,.018),0,(.833,1,.817),.038)
    bay_stack(g,w,24.75,9.29,[85.55+4.11*i for i in range(6)],8)
    for t in (11.73,37.83):
        bay_stack(g,w,t,3.67,[99.08,103.52],3)
    s=skin()
    # Crenellated crest, returning pilaster boxes and gold medallions.
    for a,b in [(0,9.68),(13.56,20.095),(29.405,35.995),(39.775,49.5)]:
        x0,x1=a-72,b-72
        rect(s,"brushwood",x0,-4.108,101.55,x1,-3.2,108.978)
        for zh,k in [(101.67,"new-wash"),(102.37,"redwood"),(108.15,"oiled"),
                     (108.34,"silk"),(108.65,"sill"),(108.87,"terra")]:
            h=.69 if zh<102 else .171
            box(s,k,((x0+x1)/2,-3.88,zh+h/2),(x1-x0+.39,1.69,h))
        if a in (13.56,29.405):
            for x in (x0+1.72,x1-1.72): wheel(s,x,-4.257,105.658,1.337,True)
        else:
            for x in (x0+2,x1-2):
                box(s,"shade",(x,-4.2,104.12),(2.06,.39,2.32))
                for xx in (-.61,0,.61):
                    box(s,"saffron",(x+xx,-4.414,104.695),(.527,.088,.335))
            for x in (x0+1.14,(x0+x1)/2,x1-1.14):
                box(s,"gilding",(x,-4.18,105.987),(.282,.23,.282))
        for x in (x0+.93,x1-.93):
            instance(g,"victory-banner","banner",(x,-3.61,109),0,.852)
    rect(s,"new-wash",-51.82,-4.36,79,-42.68,-3.732,82.546)
    for x in (-50.27,-47.25,-44.23):
        box(s,"black",(x,-4.55,80.701),(2.874,.484,3.047))
        wheel(s,x,-4.908,80.701,1.01,True)
    for x in (-71.31,-23.08):
        for j in range(4):
            rod(s,"bronze",(x+(-1)**j*.31,-1.55+2.54*j,108.13),
                (x+(-1)**j*.61,-1.48+2.54*j,111.67),.047)
    finish(s,"sun-and-moon-emblems",g)
    openings(w,2,1.3,48.2,13,[97.19,100.074],"red",.707)
    cornice(g,w,2,109,7.64,2.41)
    for k in (1,3):
        openings(w,k,1,10,3,[83,87.1,91.2,95.3,99.4],"red",.78)
        cornice(g,w,k,109,7.64)
    # West flank and the lower saffron enclosure.
    g,w=hall(pal,"western-chapel",-98,-72.05,6,31,43,106.98,"haematite",.045,5.73)
    bay_stack(g,w,10.9,6.94,[87.73,93.04,98.35,103.66],6)
    for a,b,count in [(1.84,6.44,1),(14.907,25.05,2)]:
        openings(w,0,a,b,count,[88.83,94.22,99.262],"veil",.872)
        openings(w,0,a,b,count,[103.613],"large",.726)
    for side in (2,3):
        openings(w,side,1.23,23.91,6,[78.33,82.47,86.61,90.75,94.89,99.03],"red",.77)
        cornice(g,w,side,106.98,5.5)
    banners(g,-96,-73.8,6.85,106.98,5,.78)
    g,w=hall(pal,"west-ochre-link",-114,-98.075,6.65,25.93,45,99.053,"saffron",.049,1.383)
    openings(w,0,.77,15.38,4,[90.08,94.73],"red",.87)
    # West and east wings form the cloister surrounding the Great West Hall.
    for i,(x1,x2,z) in enumerate([(-72,-57.1,105.35),(-31.96,-14,104.13)]):
        g,w=hall(pal,"reliquary-"+str(i),x1,x2,8.8,47,40,z,("haematite","wine")[i],.037,4.91)
        for side in (1,3):
            openings(w,side,1.53,36,9,[76.23+4.26*k for k in range(6)],"red",.833)
            cornice(g,w,side,z,4.93)
        openings(w,2,1.26,x2-x1-1.26,4,[z-7.46,z-12,z-17,z-21.44,z-25.882],"red",.83)
        banners(g,x1+1,x2-1,46,z,4,.904)
    g,w=hall(pal,"western-assembly-hall",-57.07,-31.98,8.86,33.46,43,94.25,"wine",.039,1.17)
    g,w=hall(pal,"western-clerestory",-53.56,-35.49,13.99,28.96,94,98.1,"saffron",.03,1.19)
    for k in range(4):
        openings(w,k,.7,length_of(w,k)-.7,[7,6][k%2],[95.65],"court",.653)
    g,w=hall(pal,"north-red-palace",-57.1,-32,33.46,49.28,44,105.156,"wine",.039,5.15)
    openings(w,2,.88,24.22,7,[77.15+4.03*k for k in range(6)],"red",.81)
    cornice(g,w,2,105.16,5.07)
    banners(g,-56,-33,48.65,105.15,5,.81)
    for i,(a,b,z) in enumerate([(-22.41,-13.58,105.147),(-13.52,3.95,97.98)]):
        g,w=hall(pal,"east-connector-"+str(i),a,b,1.64,12.19,45,z,"wine" if not i else "saffron",.037,4.98 if not i else 1.89)
        openings(w,0,.83,b-a-.83,1 if i==0 else 3,[91.99,96.715] if not i else [93.258],"large" if i else "red",(1.5,1,.89))
        openings(w,1,.85,9.85,3,[86.115,90.159],"red",.795)

# Assembly: fortress
def fortress(root):
    pal=node("south-front",root)
    g,w=hall(pal,"sunlit-base",-74,-24.04,-17,-3.5,29,79,"wash",.057,1.96)
    openings(w,0,2.08,49.279,11,[70.67,75.06],"mix",(.998,1,.901))
    openings(w,0,2.08,49.279,11,[62.814,67.114],"vent")
    cornice(g,w,0,79)
    # A high, deeply set entrance on the east return, dark striped apron below.
    g,w=hall(pal,"west-gate",-24,4.5,-18,-.55,24,88.26,"new-wash",.055,2.14)
    openings(w,0,1.47,27.1,9,[70.62,75.128,79.79,84.16],"mix",(.959,1,.951),skip=(1,5,(4,3),(6,3)))
    openings(w,0,1.47,27.1,9,[62.512,66.92],"vent")
    openings(w,1,.78,16.791,5,[84.317],"mix",.889)
    for side in (0,1):
        cornice(g,w,side,88.26,2)
    g2,w2=hall(g,"portico",-11.14,-4.1,-19.24,-5.3,85.831,90.31,"new-wash",.041,1.1)
    for a in (0,1,3):
        openings(w2,a,.362,length_of(w2,a)-.362,3 if a==0 else 6,[87.67],"large",.578)
    s=skin()
    for i in range(3):
        z=70.68+4.488*i
        y=wall_pt(w,0,0,z,.46)[1]
        box(s,"black",(-6.86,y,z),(2.96,1.22,4.61))
        box(s,"glass-brown",(-6.86,y-.682,z),(2.59,.22,3.6))
        for j in (-1,0,1):
            box(s,"sill",(-6.86+j*1.29,y-.981,z),(.14,.468,4.5))
            for k in (-1,1):
                box(s,"wool",(-6.86+j*1.29,y-1.03,z+1.72*k),(.18,.558,.109))
        for j in range(-5,6):
            box(s,"oiled",(-6.86+.238*j,y-.891,z),(.032,.245,3.416))
        for j in range(-6,7):
            box(s,"lattice",(-6.86,y-.9,z+.253*j),(2.63,.252,.032))
        box(s,"silk",(-6.86,y-1.216,z-1.6),(2.21,.082,.405))
        box(s,"shade",(-6.86,y-.96,z-2.18),(3.37,1.43,.21))
    for i in range(7):
        z=66.551+i*2.395
        x=wall_pt(w,1,0,z,.119)[0]
        box(s,"black",(x,-10.93,z),(.346,14.17,2.4))
        box(s,"wash",(x+.22,-10.93,z+1.053),(.15,14.34,.307))
    # Three sacred emblems under the upper bands, on a painted field.
    for i in range(3):
        z=63.27
        x,y,_=wall_pt(w,1,2.12+4.731*i,z,.111)
        box(s,"black",(x,y,z),(.461,4.314,4.99))
        for a in range(8):
            t=a*pi/4
            oval(s,"silk",(x+.25,y+.792*sin(t),z+.792*cos(t)),(.108,.28,.258),10,5)
        rod(s,"gilding",(x+.19,y,z),(x+.35,y,z),.391,20)
    finish(s,"striped-east-return",g)
    # The inner approach continues into Deyang Shar.
    g,w=hall(pal,"east-rampart",5,39,-10,1.176,29.13,79,"wash",.059,2.)
    openings(w,0,.87,33.576,10,[70.73,75.089],"mix",(.865,1,.91))
    openings(w,0,.87,33.576,10,[62.539,66.739],"vent")
    openings(w,2,.731,33.4,10,[70.71,75.029],"court",.842)
    cornice(g,w,0,79)
    g,w=hall(pal,"east-gallery",39,72,-10,1.19,28,86.86,"wash",.058,1.91)
    openings(w,0,1.16,32.24,10,[70.76,75.079,80.49,83.58],"mix",(.811,1,.759))
    openings(w,0,1.16,32.24,10,[62.552,66.737],"vent")
    openings(w,2,.793,32.27,10,[70.55,75.65,80.791,83.69],"court",.687)
    cornice(g,w,0,86.86)
    g,w=hall(pal,"east-gate",72,90.6,-13,-3.903,16,80.98,"new-wash",.056,1.877)
    openings(w,0,.9,17.78,5,[70.606,74.038,77.54],"mix",(.888,1,.777))
    openings(w,0,.9,17.78,5,[59.166,63.263,67.45],"vent")
    for a in (1,3):
        openings(w,a,.62,8.23,3,[70.665,74.19,77.57],"white",.705)
    g,w=hall(pal,"gate-roof",70.4,89.26,-8,8.7,40,86.98,"wash",.037,1.347)
    for a in range(4):
        openings(w,a,.583,length_of(w,a)-.584,5,[80.95,84.055],"white",.754)
    # A small irregular stepped vestibule rather than a mirrored copy of the west.
    g,w=hall(pal,"east-roundhouse",90.7,101,-6.473,18,25,85.974,"wash",.047,1.633)
    openings(w,0,1.6,9.25,1,[78.221,82.591],"large",(1.46,1,.991))
    openings(w,1,1.4,23.758,7,[71.817,76.417,81.017],"mix",.92)
    s=skin()
    tower(s,6.7,45.3)
    finish(s,"east-drum",g,(97.06,-3.04,29.718))
    # Alternating runs, closer centres and a high unfenestrated basement.
    for i,(a,b,y,top,n) in enumerate([(-178,-149,-22,82,6),(-149,-120,-23.65,82.41,7),
                                       (-120,-108,-20.18,82.124,3),(-108,-83.99,-12,86.88,7),
                                       (-84,-74,-11.22,86.92,3)]):
        g,w=hall(pal,"west-lodging-"+str(i),a,b,y,y+18.68,33,top,"wash",.051,1.67)
        openings(w,0,1.033,b-a-1.076,n,[top-4.21,top-8.55],"mix",1)
        if i>=3:
            openings(w,0,1.033,b-a-1.076,n,[top-12.89,top-17.26],"mix",.895,(0,) if i==3 else ())
        openings(w,0,1.03,b-a-1.076,n,[top-21.4] if i>=3 else [top-12.89],"vent")
        cornice(g,w,0,top,1.61)
        if i in (0,3):
            for m in (1,3):
                openings(w,m,.83,17.853,4,[top-4.236,top-8.66],"mix",.91)
        if i<=2:
            g,w=hall(pal,"west-attic-"+str(i),a+2,b-1.28,y+5,y+13.346,81,85.31,"wash",.019,1)
            openings(w,0,.5,length_of(w,0)-.5,n+1,[83.157],"court",.529)
    g,w=hall(pal,"west-white-house",-135,-110,0,21.1,36,101,"wash",.049,1.248)
    for i in range(4):
        openings(w,i,.881,length_of(w,i)-.897,6 if i%2==0 else 5,[87.451,91.851,96.251],"mix",.952,skip=(2,))
    s=skin()
    tower(s,5.257,46.51)
    finish(s,"west-drum",pal,(-143.413,5.3,54.2))
    g,w=hall(pal,"west-return",-168,-135,-4.38,4.085,36,86,"wash",.047,1.37)
    openings(w,2,.78,32.183,9,[76.45,80.24,83.49],"mix",.71)

# Assembly: white_palace
def white_palace(root):
    palace=node("potrang-karpo",root)
    # The east wall addresses an open performance court. Its stair axis
    # is offset from the centre of the entire compound, not from this facade.
    g,w=hall(palace,"eastern-audience-wing",7,36,12,45.5,42,104,"new-wash",.066,8.461)
    for a in (0,2,3):
        cols=[6,0,7,8][a]
        length=length_of(w,a)
        openings(w,a,1.06,length-1.08,cols,[78.8,83.272,87.744,92.216],"mix",1,skip=(1,4))
        openings(w,a,1.06,length-1.08,cols,[97.689,101.245],"large",(.899,1,.823))
        cornice(g,w,a,104,8.07)
    for a,t in [(0,8.63),(0,25.272),(2,9.47),(3,16.09)]:
        for h in [98.133,102.04]:
            instance(g,"side-golden-bay",("bay",6.048,3.175,5,False),wall_pt(w,a,t,h,.21),a*pi/2,1,.066)
    banners(g,8.523,35.231,12.91,104,5,.911)
    banners(g,8.841,35.305,44.4,104,5,.903)
    a=pi/2
    half=16.75
    for j in (5.275,28.225):
        for i,h in enumerate((74.62,79.374,84.138,88.862,93.35,97.6,101.58)):
            if i<4:
                instance(g,"large-window",("window","large"),wall_pt(w,1,j,h,.098),a,
                         ((1.124,.743,1.695,1.648)[i],1,(1.108,.814,1.067,1.062)[i]),.066)
            else:
                instance(g,"east-amber-window",("bay",4.596,3.216,4,False),wall_pt(w,1,j,h,.1),a,1,.066)
        instance(g,"side-door","door",wall_pt(w,1,j,65.411,.276),a,1,.066)
    for i,h in enumerate([83.93,88.86,93.426,97.798,101.902]):
        instance(g,"audience-gallery",("bay",8.813,3.603,6,False),wall_pt(w,1,half,h,.09),a,1,.066)
        if i in (0,1,2):
            instance(g,"silk-lambrequin",("curtain",9.1,1.363,5),wall_pt(w,1,half,h+1.36,1.29),a)
    for j in (9.592,23.911):
        instance(g,"dharmachakra",("wheel",0,0,0,1.566,True),wall_pt(w,1,j,98.816,.534),a)
    for h in (95.66,101.9,103.36):
        s=skin()
        for i in range(54):
            j=.335+32.81*i/53
            if abs(j-half)<5.095 or abs(abs(j-half)-11.48)<2.4: continue
            oval(s,"silk",wall_pt(w,1,j,h,.309),(.121,.159,.159),10,6)
        finish(s,"penbe-studs",g)
    gate=node("white-palace-entry",palace,(37.856,28.75,65.401),a)
    s=skin()
    box(s,"taiga",(0,-.47,11.812),(9.264,1.354,7.882))
    box(s,"shade",(0,-1.29,10.03),(3.84,.36,4.94))
    for k in range(4):
        box(s,("sill","redwood","verdigris","saffron")[k],(0,-.57,15.672+k*.096),(9.514+k*.224,1.936+.44*k,.106))
    for side in (-1,1):
        for j in range(7):
            x=side*(2.052+.393*j)
            for k in range(4):
                box(s,("redwood","oiled","lapis","sill")[k],(x,-1.017,7.17+.165*k),
                    (.245+k*.034,1.087+.35*k,.187))
            rod(s,"silk",(x,-1.56,7.169),(x,-1.67,7.169),.086,12)
        box(s,"terra",(side*3.268,-1.282,7.904),(3.077,2.66,.199))
    finish(s,"entrance-corbel-heads",gate)
    s=skin()
    curtain(s,9.32,7.81,3,True)
    finish(s,"endless-knot-portiere",gate,(0,-1.715,11.704))
    s=skin()
    # Wide stone plinth and the two steep inset flights.
    for j in range(14):
        box(s,"step",(0,-11.628+.389*j,.1025+j*.205),(17.23-j*.481,.423,.216),bevel=.019)
        if j>0:
            box(s,"step",(0,-11.612+.389*j,.099*j),(17.191-j*.481,.421,.205*j+.055))
        box(s,"paving",(0,-11.831+.389*j,.164+j*.205),(17.231-j*.481,.075,.075),bevel=.014)
    rect(s,"wash",-8.616,-11.791,-.484,8.616,-.762,.048)
    rect(s,"step",-5.45,-6.413,0,5.45,-1.335,2.871)
    # Individual stair risers are supported by continuous inclined masonry.
    beam(s,"step",(0,-11.612,-.531),(0,-6.302,2.233),11.06,1.073)
    for u in (-1,1):
        for k in range(22):
            box(s,"redwood",(u*1.216,-6.287+.196*k,2.988+k*.222),(1.416,.215,.183),bevel=.021)
            box(s,"aged-copper",(u*1.216,-6.384+.196*k,3.055+k*.222),(1.416,.031,.043))
        beam(s,"taiga",(u*1.216,-6.287,2.835),(u*1.216,-2.034,7.603),1.419,.176)
        for j in (.52,1.913):
            for b,th in ((-.05,.315),(.877,.123)):
                beam(s,"sill",(u*j,-6.433,2.848+b),(u*j,-2.058,7.853+b),.153,th)
            for k in range(12):
                x,y,z=u*j,-6.344+.385*k,2.94+.44*k
                box(s,"oiled",(x,y,z+.384),(.118,.113,.922),bevel=.021)
                box(s,"gilding",(x,y,z+.742),(.131,.135,.063))
    box(s,"black",(0,-1.713,7.772),(4.15,1.38,.207))
    finish(s,"audience-stair",gate)
    for i,(x,y,z) in enumerate([(-2.35,-6.721,2.665),(2.35,-6.721,2.665),(0,-7.499,2.253)]):
        s=skin()
        turn(s,"terra",[(0,0),(.245,0),(.43,.517),(.451,.626),(.411,.666),(0,.666)],28)
        rod(s,"bark",(0,0,.624),(0,0,1.157),.049)
        for j in range(7):
            crown(s,(.269*cos(j),.274*sin(j),1.006+.066*j),(.363,.334,.295),1+j%4,[29+i*131+j])
        finish(s,"court-planter",gate,(x,y,z))
    # South-facing clerestories around the link to the Red Palace.
    g,w=hall(palace,"white-palace-link",-14,7.61,12.22,48.3,39,100.541,"new-wash",.052,3.381)
    for side in (0,2):
        openings(w,side,1.11,20.6,5,[75.1+4.221*i for i in range(6)],"large",(.961,1,.841))
    for h in (91.794,96.13):
        instance(g,"connector-windows",("bay",12.089,3.802,9),wall_pt(w,0,10.816,h,.07),0,1,.052)
    # Inner court pavement and two-storey yellow side galleries.
    s=skin()
    rect(s,"arga",38.5,1,64.98,76,41,65.4)
    finish(s,"east-court",palace)
    s=skin()
    rect(s,"wash",3.677,-.631,34.965,76.5,44,64.98)
    rect(s,"arga",3.71,-.573,64.964,38.501,41,65.4)
    rect(s,"arga",37.62,40.994,64.966,77.6,44,65.391)
    for k in range(23):
        box(s,"step",(39.392+k*1.643,28.75,65.404),(1.603,4.87,.014))
    finish(s,"court-batter",palace)
    for side,x,y,az,length in [("north",38,41,0,37.93),("east",76,41,-pi/2,40),
                               ("south",76,1,pi,36.985)]:
        h=node("court-"+side,palace,(x,y,65.389),az)
        s=skin()
        rect(s,"saffron",0,2.478,-.019,length,6.711,8.205)
        for z in (3.806,7.876):
            for i,col in enumerate(("oiled","sill","silk","terra")):
                rect(s,col,-.087,-.233-.163*i,z+.128*i,length+.064,6.783,z+.128*(i+1))
            valance(s,length,z+.221,-.873,.386)
        count=10
        for j in range(count+1):
            x=j*length/count
            for z in (0,4.176):
                box(s,"sill",(x,.241,z+1.872),(.274,.346,3.789),bevel=.024)
                for k,key in enumerate(["redwood","oiled","verdigris","taiga"]):
                    box(s,key,(x,.241,z+3.396+k*.106),(.412+.367*k,.483+.165*k,.107))
                box(s,"step",(x,.241,z+.246),(.42,.462,.452),bevel=.024)
            if j<count:
                box(s,"sill",(x+length*.05,.255,5.116),(length*.101,.13,.156))
                box(s,"wool",(x+length*.05,.255,4.675),(length*.101,.127,.672))
                instance(h,"gallery-window",("window","court"),(x+length*.05,2.477,6.137),0,(1.34,1,.892))
                if j%4==2:
                    instance(h,"court-door","door",(x+length*.05,2.466,0),0,.733)
        finish(s,"gallery-beams",h)

# Assembly: golden_tops
def golden_tops(root):
    g=node("seven-gilded-roofs",root)
    for j,(x,y,lo,h,k,six,az) in enumerate([
        (-64.09,34.91,104.46,106.903,1,False,pi/2),
        (-85.95,17.189,106,106.817,.862,False,0),
        (-44.309,41.59,104.27,106.483,.931,False,0),
        (-22.655,35.284,103.24,106.563,.951,False,pi/2),
        (-44.5,21.885,97.21,101.7,.937,False,0),
        (-64.38,15.346,104.456,106.999,.811,True,0),
        (-22.08,16.847,103.242,106.955,.828,True,0)]):
        p=node("chapel-roof-"+str(j+1),g,(x,y,0),az)
        s=skin()
        n=6 if six else 4
        if six:
            plan=[radial((i-.5)*tau/6,4.57*k,0)[:2] for i in range(6)]
        else:
            plan=[(u*k,v*k) for u,v in [(-5.921,-4.1),(5.921,-4.1),(5.921,4.1),(-5.921,4.1)]]
        prism(s,"saffron" if j%3==0 else "wine",plan,lo,h+.092)
        for i,col in enumerate(["sill","redwood","lapis","gilding"]):
            prism(s,col,[(a*(1+i*.036),b*(1+i*.036)) for a,b in plan],h-.476+.138*i,h-.332+.138*i)
        finish(s,"shrine-drum",p)
        if h-lo>1.8:
            for i in range(n):
                a,b=plan[i]
                c,d=plan[(i+1)%n]
                theta=atan2(d-b,c-a)
                length=hypot(c-a,d-b)
                instance(p,"shrine-textile",("curtain",7,2.017,4),((a+c)/2,(b+d)/2,h-1.508),
                         theta,(length/7,.456,min(1,(h-lo-.601)/2.152)))
        instance(p,"hexagonal-canopy" if six else "hip-gable",("golden_roof",six),(0,0,h),0,k)
    # Banners, smoke pots and slender copper finials punctuate the parapets.
    s=skin()
    for x,y,h in [(-97.135,30,106.1),(-48,1.816,108.13),(-15.44,45.58,103.25),
                  (33.55,15.42,103.1),(-73.52,8.16,106.06)]:
        drum(s,"oiled",.087,0,5.361,14,(x,y,h))
        oval(s,"goldleaf",(x,y,h+5.517),(.145,.145,.211))
        loft(s,"robe",
                 [[(x+u*2.463,y+sin(u*8)*.264,h+5.25-v-.446*u)
                   for u in circle(0,1,26)] for v in (1.13,.13)],False,True)
    finish(s,"courtyard-standards",g)

# Assembly: procession
def procession(root):
    south=node("red-hill-approach",root)
    # The central stair branches at the lower landing. East path passes
    # through two projecting lodges, west path traverses the opposite slope.
    joint=(38,-69,10.18)
    flights(south,"south-stair",[(38,-101,.34),joint],8.64,.161,8)
    flights(south,"western-zigzag",[joint,(-96,-41,48.51),(-104,-30.91,51.33),(-84.18,-25.03,56.39),
                                    (-70.27,-22.3,63.19)],5.53,.17,8,False)
    flights(south,"eastern-zigzag",[joint,(105.45,-54,30.38),(105.45,-46.9,30.38),
                                   (42,-41.7,46.39),(42,-34.7,46.39),
                                   (78.33,-30.25,56.713),(78.33,-23.27,56.713),
                                   (8.438,-21.762,63.207)],5.78,.17,8)
    flights(south,"east-landing",[(8.438,-21.762,63.207),(8.438,-12.371,65.41)],3.32,.17,5)
    s=skin()
    rect(s,"wash",32.354,-73.676,.02,43.646,-62.88,10.08)
    rect(s,"step",32.105,-73.685,10.08,43.895,-62.731,10.18)
    for x in (33.43,42.57):
        rect(s,"step",x-.55,-102.56,.132,x+.55,-100.259,.568,.063)
        rect(s,"new-wash",x-.413,-102.39,.555,x+.413,-100.33,1.641,.021)
        rect(s,"sill",x-.577,-102.496,1.641,x+.577,-100.218,1.796,.022)
        rect(s,"terra",x-.583,-102.583,1.796,x+.583,-100.132,1.919,.026)
    finish(s,"fork-plaza",south)
    # The white triangular infill ends one course below each stair coping.
    s=skin()
    for x1,x2,h1,h2,y1,y2 in [
        (38,105.51,9.87,29.19,-66.15,-51.11),(42,105.38,45.63,29.09,-38.845,-43.978),
        (42,78.31,45.78,56.013,-31.912,-27.486),(8.335,78.23,62.31,56.042,-18.831,-20.465),
        (-96,38,47.459,8.876,-38.31,-66.239)]:
        def row(x,h,y):
            return [(x,y,.163),(x,.27,.163),(x,.27,h),(x,y,h)]
        loft(s,"wash",[row(x1,h1,y1),row(x2,h2,y2)],smooth=False,caps=True)
    finish(s,"terrace-revetments",south)
    # Off-axis bastions beside the flights.
    bastion(south,"lower-east-lodge",93.599,109.76,-38.1,-23.47,47.229,[36.53,40.441,44.352],5,9.377)
    bastion(south,"lower-west-lodge",-139,-113.22,-36,-24.37,64.144,[61.221],9,23.67)
    bastion(south,"west-slope-attic",-112.3,-90.9,-21.011,-15.81,62.109,[59.246],7,33)
    g,w=hall(south,"saffron-lodge",-4.85,20.11,-53.11,-43.08,5,29.689,"saffron",.034,1.52)
    openings(w,0,1.1,23.793,7,[21.847,26.174],"mix",.913)
    openings(w,2,1.2,23.7,7,[26.211],"white",.788)
    instance(south,"ramp-portal","door",(8.438,-10.819,65.41),0,.971,.059)
    # The two smaller snow-city outbuildings in the foreground establish scale.
    g,w=hall(south,"western-foot-house",-134,-87.47,-86,-69.47,.2,18.818,"wash",.041,1.62)
    for i in range(4):
        n=10 if i%2==0 else 4
        openings(w,i,.616,length_of(w,i)-.616,n,[3.21,8.079,13.893],"large",(1.25,1,1.),skip=(4,5) if i==0 else ())
    for j in range(3):
        instance(g,"porch-gallery",("bay",7.012,4.44,5,True),wall_pt(w,0,22.86,3.175+5.353*j,.272),0,1,.041)
    g,w=hall(south,"lower-store",-43.55,-11.3,-83.34,-69.78,.135,11.664,"saffron",.049,1.38)
    openings(w,0,1,31.7,7,[6.96],"mix",.956)
    g,w=hall(south,"lower-chapel",-38.11,-17.366,-82.214,-69.89,10.77,15.987,"saffron",.084,1.251)
    openings(w,0,.671,19.98,5,[13.408],"court",.588)
    bastion(south,"east-shelter",112,135.81,-78.88,-67.64,12.413,[4.21,8.38],6,.164)
    # Secondary switchbacks and the lower defensive walk on the far east spur.
    flights(south,"east-spur",[(119.14,-61.497,.58),(161.32,-49.48,16.08),(161.32,-43,16.08),
                               (144.42,-37.87,22.159),(144.42,-31.78,22.159),
                               (165.233,-20.095,32.954),(165.233,-14.095,32.954),
                               (131.937,-10.1,39.72),(131.937,-4.1,39.72),
                               (149.91,4.1,50.509),(149.91,9.59,50.509),
                               (130.11,14.75,55.581),(103.901,17.805,66.932)],3.412,.176,7)
    bastion(south,"high-east-lodge",149.31,171.318,11.458,23.526,62.993,[52.961,57.06,60.369],6,16)
    s=skin()
    tower(s,4.361,38.24)
    finish(s,"eastern-spur-sentry",south,(173.53,11.526,12))
    flights(south,"western-perimeter",[(-165,-91.4,.326),(-157.487,-54.035,23.876),
                           (-148.637,-40,39.96),(-149,-26.62,51.383)],3.312,.174,7,False)
    flights(south,"western-wall",[(-178.487,-73.112,4.621),(-163.21,-41.17,33.76),
                                 (-158,-28.6,47.37)],2.758,.175,8,False)

# Assembly: north
def north(root):
    p=node("northern-spur",root)
    # The long northern wall runs in three flights with unequal heights.
    for j,(x1,x2,y,z,m) in enumerate([(-103,-76,34.671,91.76,7),(-76,-55,46.89,94.782,6),
                                     (-54.89,-30.65,49.91,91.264,6),(-30.65,-16,49.069,87.835,4),
                                     (-16,5.34,58.536,97.614,6),(5.34,38.393,65.68,99.25,8),
                                     (38.393,74.677,68.629,89.585,9),(74.677,89.72,64.791,88.74,4)]):
        hh="wine" if j in (1,2,3) else "wash"
        g,w=hall(p,"north-rampart-"+str(j),x1,x2,y-(17.53 if j>3 else 13.27),y,19,z,hh,.077,4.881)
        levels=[z-7.553,z-11.961,z-16.471,z-21.097,z-25.331]
        openings(w,2,1,x2-x1-1,m,levels,"mix" if hh=="wash" else "red",(.919,1,.917),
                skip=[(k,l) for k in range(m) for l in (2,3,4) if (k+3*j+l)%5 in [1,2] or l==4 and k%3])
        openings(w,2,1,x2-x1-1,m,[z-30.539,z-35.179],"vent")
        if j in (6,7):
            openings(w,1,1.33,16,4,levels[:3],"mix",.833)
            openings(w,0,1.13,x2-x1-1,m,[z-8.439,z-13.06,z-17.7],"court",.84)
        cornice(g,w,2,z,4.806,2.391)
        banners(g,x1+1,x2-1,y-.721,z,max(2,round((x2-x1)/8)),.735)
    # Eastern courtyard wall, narrow link and servants' residences.
    for i,(x1,x2,y,wid,h) in enumerate([(76.867,94,8.6,28.74,79.151),(94,113.226,23,15.43,74.846),
                                       (113.226,149,25,9.718,69.167),(149,169.54,23.53,12.61,67.39)]):
        g,w=hall(p,"east-retainers-"+str(i),x1,x2,y,y+wid,23.86,h,"wash",.061,1.394)
        for k in (0,2,1):
            n=round(length_of(w,k)/3.712)
            openings(w,k,1.196,length_of(w,k)-1.11,n,[h-3.831,h-8.087],"mix",.887)
            openings(w,k,1.196,length_of(w,k)-1.11,n,[h-12.197,h-16.311],"vent")
    # Western ridge steps down towards the return wall.
    for j,(x,y,z,wt) in enumerate([(-171,-.99,74.33,18),(-154,4,81.183,18.781),(-134.9,18,92.397,25.42),
                                  (-110.24,19.504,89.769,15.7),(-91.11,31.91,90.813,15.36)]):
        bastion(p,"ridge-"+str(j),x,x+wt,y,y+9.339,z,[z-4.309,z-8.423],round(wt/3.758),15.8)
    # The narrow stack of rear houses ends in a rounded retaining nose.
    for j,(y,x,z,k) in enumerate([(47.48,-56,93.907,18),(56.48,-60,86.053,17.93),
                                 (66.714,-64.36,77.88,17.68),(76.25,-65.86,69.109,15.939)]):
        bastion(p,"northern-stairhouse-"+str(j),x,x+k,y,y+10.337,z,[z-3.731,z-8.287],4,15)
    s=skin()
    tower(s,10.271,40.68)
    finish(s,"rounded-retaining-nose",p,(-58.288,85.735,12))
    flights(p,"north-traverse",[(-161.5,46.3,4.271),(-118,60.058,24.98),(-96.71,65.485,32.1),
                                 (-87,76.21,40.321),(-70.8,86.25,50.536)],4.148,.187,8)
    flights(p,"north-return",[(111.85,71,9.508),(61,86,24.874),(-2.51,83.2,36.35),
                               (-48.16,85.25,45.491)],4.12,.169,8,False)

# Assembly: hillside
def hillside(root):
    g=node("marpo-ri",root)
    s=skin()
    r=[382]
    routes=[list(o["profile"]) for o in workshop["scene"].objects if "profile" in o]
    nx,ny=282,172
    def lane(i,j):
        u=i/nx*2-1
        v=j/ny*2-1
        left=max(0,-u)
        right=max(0,u)
        # Ground apron runs only to the base of the stair. The rocky
        # outcrop at the northern foot has a longer profile on the west.
        y1=-109+min(49,8*left**2+max(0,right-.35)**2*84+left**14*28)
        y2=109-min(81,max(0,-u-.32)**2*142+max(0,u+.24)**2*39)
        y=y1+(y2-y1)*j/ny
        x=185*u
        if 0<i<nx: x+=sample(r,-.38,.38)
        if 0<j<ny: y+=sample(r,-.233,.233)
        z=max(.129,min(ground(x,y),cut(x,y,routes)))
        if i in (0,nx) or j in (0,ny): z=.13
        return (x,y,z)
    s["v"]=[lane(i,j) for j in range(ny+1) for i in range(nx+1)]
    for j in range(ny):
        for i in range(nx):
            a=j*(nx+1)+i
            x,y,z=s["v"][a]
            b=a+nx+1
            if z<.52: key="arga"
            elif y>37 or sin(x*.071+y*.19)+.47*sin(.21*x-y*.087)>.75: key="grass"
            elif z>21 and sample(r)>.71: key="rock1"
            else: key="loess"
            face(s,key,[a,a+1,b+1])
            face(s,key,[a,b+1,b])
    edge=list(range(nx))+[nx+(nx+1)*j for j in range(ny)]
    edge+=[ny*(nx+1)+k for k in range(nx,0,-1)]+[(nx+1)*j for j in range(ny,0,-1)]
    rim=[s["v"][k] for k in edge]
    low=[(x,y,0) for x,y,z in rim]
    loft(s,"scree",[low,rim],smooth=False)
    solid(s,"scree",low[::-1])
    # Seed each plant from the triangulated surface, excluding the open
    # footprint beyond the cut at the northwest and northeast corners.
    from mathutils.bvhtree import BVHTree
    land=BVHTree.FromPolygons(s["v"][:(nx+1)*(ny+1)],s["f"][:2*nx*ny],all_triangles=True)
    def level(x,y):
        pt,_,_,_=land.ray_cast(Vector((x,y,140)),Vector((0,0,-1)))
        return pt.z if pt else -1.
    finish(s,"hill-cut",g)
    # Small exposed blocks. Linked meshes preserve the chipped edges
    # without re-exporting thousands of copies of the same stone.
    for i in range(3490):
        x=sample(r,-181.3,180.56)
        y=sample(r,-79,102)
        z=level(x,y)
        if cut(x,y,routes)<5000: continue
        if z<2.6 or (-104<x<97 and -8<y<42) or (-75<x<110 and -52<y<2): continue
        if abs(x+161)<6 and -80<y<-30: continue
        j=i%13
        f=sample(r,.27,1.91) if z>16 else sample(r,.16,.83)
        instance(g,"stone-"+str(j),("roughstone",j),(x,y,z-.13*f),sample(r,0,tau),
                 (f,f*sample(r,.46,1.54),f*sample(r,.73,1.83)))
    entries=[]
    for i in range(754):
        x=sample(r,-175,174)
        y=sample(r,58,95) if i%3==0 else sample(r,-79,-20)
        if y>0 and -82<x<-42: continue
        if y<0 and not ((-147<x<-114 and -63<y<-39) or (-81<x<-25 and -45<y<-29) or
                        (112<x<145 and -40<y<-13) or (x<-159 and y>-47)): continue
        z=ground(x,y)
        if cut(x,y,routes)<5000: continue
        if z<=2 or z>56: continue
        h=sample(r,2.7,7.31) if y>0 else sample(r,1.816,4.916)
        entries.append((x,y,z-.47,h,sample(r,0,tau),i%5==0))
    for j in range(27):
        x=sample(r,-154,-140) if j<13 else sample(r,72,98)
        y=sample(r,-86,-75)
        entries.append((x,y,ground(x,y)-.061,sample(r,4.74,9.91),sample(r,0,tau),j%2==0))
    # The line of small clipped trees follows the base of the white walls.
    for j in range(28):
        x=-68+j*2.654
        y=-27.287-1.068*sin(x*.287)
        z=ground(x,y)
        if cut(x,y,routes)>9999:
            entries.append((x,y,z-.451,sample(r,4.91,6.76),sample(r,0,tau),True))
    for j in range(167):
        x=sample(r,-118,136)
        y=sample(r,-72,-46)
        if y<-57 and (-50<x<24 or x<-84 or x>107): continue
        if abs(x-38)<7 or cut(x,y,routes)<9999 or (-13<x<25 and y>-58): continue
        entries.append((x,y,ground(x,y)-.131,sample(r,3.1,6.37),sample(r,0,tau),j%2==0))
    grove(g,[(x,y,max(.038,level(x,y)-.24*h),h*1.133,t,m) for x,y,z,h,t,m in entries
             if level(x,y)>.013],5)
    # Gravel apron and a path leading to the base of the split staircase.
    s=skin()
    for j in range(8):
        for i in range(17):
            box(s,"step" if (i+2*j)%7 else "paving",(30.47+i*.943,-108.53+.887*j,.19),(.934,.874,.127))
    for u in (-1,1):
        for i in range(6):
            box(s,"scree",(38+u*8.316,-108.323+i*1.218,.288),(.391,1.205,.229),bevel=.034)
    finish(s,"entrance-paving",g)
    g=node("roof-courts",root)
    # Small clerestories and links interlock with the gold roofs.
    for i,(x1,x2,y1,y2,z,h) in enumerate([(-70.93,-57.416,.41,6,108.105,110.21),
            (-35.873,-24.461,.16,6,108.105,110.09),(-55.364,-35.44,30.992,37.839,104.264,106.413),
            (-6.96,4.62,14.76,24.37,99.657,102.454),(13.2,27,18.41,29,103.112,105.491),
            (-132.96,-118.836,8.077,15.72,100.109,102.099)]):
        q,f=hall(g,"sky-light-"+str(i),x1,x2,y1,y2,z,h,"saffron" if i in (2,3) else "wash",.017,1.019)
        for d in range(4):
            openings(f,d,.347,length_of(f,d)-.347,round(length_of(f,d)/1.82),[h-1.486],"court",(.695,1,.309))
    s=skin()
    for x,y,z,w,d in [(-134,1.311,100.155,22.996,16.6),(-11.633,12.852,99.689,15.625,29.58),
                      (8.131,13.092,103.166,26.217,30.499),(-55.86,10.76,93.416,22.513,21.021)]:
        for i in range(1,round(w)):
            box(s,"scree",(x+i,y+d*.5,z),(.033,d,.056))
        for i in range(1,round(d)):
            box(s,"scree",(x+w*.5,y+i,z),(w,.033,.053))
    finish(s,"roof-drainage-joints",g)

# Assembly: texture
def texture(root):
    masonry_surface("Lime wash",{"wash":.83,"new-wash":.86,"wine":.69,"haematite":.68,
                    "saffron":.58,"arga":.41,"step":.32,"terra":.48},period=6.7,seed=701)
    masonry_surface("Red Hill",{"rock0":.86,"rock1":.76,"rock2":.92,"rock3":.84,"loess":.58,
                    "scree":.46,"grass":.59},"rock",4.56,384,79)
