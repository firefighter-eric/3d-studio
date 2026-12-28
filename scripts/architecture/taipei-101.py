"""Taipei 101 · Xinyi. Public elevations and a study of the split-level public rooms.

ABRI planning (2003), figs 3.1–3.3, 6.1, 9.1 & 10.4. ABRI as-built
record (2004), spire erection elevation, pp. 152 and 168–170. Axes are
metres from the centre of the service core, south entrance on -Y. Level
numbers follow the physical drawings even where tenant numbering skips.
"""
X,Y,Z=(Vector(p) for p in ((1,0,0),(0,1,0),(0,0,1)))
O=Vector(origin)
D=pi/180
Q=pi/2
PITCH=33.6
FIRST=119.7
COIN=117.6
TMD=378.98
GRID=(-11.25,-5.25,5.25,11.25)

def el(n):
    if n<=7: return [0,0,4.2,12.6,18.9,25.2,31.5,37.8][n]
    if n<=91: return round(37.8+(n-7)*4.2,3)
    return [394.05,397.5,400.95,404.4,407.85,413.6,419.35,425.1,
            430.85,438,448][n-92]

def pt(x,y,z):
    return Vector((x,y,z))

def pol(a,r=1,z=0,x=0):
    return Vector(radial(a,r,z,x))

def ort(a):
    return pt(cos(a),sin(a),0)

def palette():
    finishes.update({
        "umber":("64483c",.246,.371),"copper":("876054",.409,.373),
        "pavilion":("336061",.48,.16),"haze":("abc2b7",.315,.206),
        "nickel":("979c93",.716,.285),"charcoal":("403339",.32,.269),
        "linen":("e6ded0",.118,.435),"porcelain":("ded7ce",.313,.317),
        "chestnut":("422927",.271,.327),"deepblue":("274553",.471,.154),
        "cocoa":("473b39",.341,.386),"rouge":("795047",.453,.336),
        "inviting":("c3aa84",.37,.326),"turquoise":("458f90",.465,.244),
        "concrete":("81837e",.056,.71), "aqua":("336569",.613,.213), "lagoon":("387684",.536,.18),
        "teal":("285d69",.563,.192), "jade":("266374",.55,.199),
        "aquamarine":("417e83",.574,.208), "shadow-box":("294e5a",.345,.283),
        "inset":("193540",.53,.24), "tinted":("143442",.52,.157),
        "transom":("6e8b8f",.442,.303), "satin":("99afb0",.504,.357),
        "sill":("6e8c90",.404,.335), "olive":("6f7063",.61,.355),
        "sole":("1a2325",.22,.543), "bronzed":("6d6856",.48,.365),
        "pearl":("d5d3bf",.61,.299), "ink":("1c2027",.39,.456),
        "anchor":("48676e",.53,.324), "casing":("415860",.42,.365),
        "tian":("5c9da0",.65,.16), "mast":("dcd9c9",.32,.283),
        "ss":("adac9e",.79,.294), "mill":("828379",.63,.334),
        "fence":("686d6a",.59,.39),"alabaster":("ede9df",.023,.54),
        "tmd-plate":("e6ab47",.678,.338),"mass-band":("dc9e36",.691,.287),
        "lacquer":("efbc54",.661,.403),"recess":("77431c",.382,.451),
        "alloy":("ccb781",.61,.352),"cable":("af8e4f",.72,.38),
        "sling":("b79956",.79,.306),"wire":("bba27b",.71,.46),
        "powder":("d0c58e",.334,.337),"ash":("464649",.3,.41),
        "cove":("5e4932",.189,.63),"mahogany":("3e2a22",.12,.376),
        "terrazzo":("d0bd9e",.064,.437),"basalt":("48413e",.041,.429),
        "oyster":("cdb88a",.234,.413),"night":("211e23",.047,.584),
        "slate":("5f676b",.093,.6), "joint":("797973",.054,.695),
        "marble":("ebe7df",.023,.388),"sand":("c4aa8c",.074,.572),
        "rose":("d66377",.02,.552),"peach":("ea9960",.05,.448),
        "garden":("448385",.02,.637),"blossom":("f2cfc0",.031,.515),
    })
    if "clear" not in materials:
        paint("clear","8ebabb",.373,.106,.37)
        paint("outer","407f8b",.393,.171,.505)
        paint("ice","88a4aa",.448,.153,.26)
        paint("silvered","a0b6b4",.831,.088)
        paint("smoke","4a6a75",.428,.149,.531)
        paint("skylight","52888f",.46,.187,.625)
        paint("shopfront","7f847d",.333,.14,.423)
        paint("ceiling","fff7df",.05,.269,1,1.84)
        paint("stripe","ffdda5",.171,.31,1,1.16)
        paint("stop","ea3b22",.07,.179,1,2.78)
        paint("lime","64d9a3",.06,.31,1,.79)

def radial_set(s,name,parent,count=4,at=origin,az=0):
    source=finish(s,name,parent,at,az)
    for j in range(1,count):
        repeat(source,parent,at,az+tau*j/count)
    return source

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
    "7":"096920","8":"15556468591908041504011050616455","9":"10506268591908051464",
    ".":"3031","_":""}

def lettering(s,k,word,p,u,v,height,weight=.069,aspect=1):
    u=u*(height/9*aspect)
    v=v*(height/9)
    start=p-u*((len(word)*8.6-2.6)*.5)-v*4.5
    for j,c in enumerate(word):
        for g in LETTER[c].split():
            tube(s,k,[start+u*(int(x)+j*8.6+(3 if c=="I" else 0))+v*int(y)
                      for x,y in zip(g[::2],g[1::2])],height*weight,6)


def pane(s,key,a,b,A,B,t=.034,shift=0):
    # Left to right as seen from the street, then upwards. Interpolate the
    # endpoints separately for trapezoidal units on the inclining walls.
    n=(b-a).cross(Z).normalized()
    lo,hi=n*(shift-t),n*shift
    loft(s,key,[[p+hi,q+hi,q+lo,p+lo] for p,q in ((a,b),(A,B))],smooth=False,caps=True)

def sheet(s,key,L,R,l,r,u,v,buffer,t,offset=0):
    a,b=L.lerp(l,u),R.lerp(r,u)
    c,d=L.lerp(l,v),R.lerp(r,v)
    if buffer:
        deltax=(b-a).normalized()*buffer
        a=a+deltax
        b=b-deltax
        c=c+deltax
        d=d-deltax
    pane(s,key,a,b,c,d,t,offset)

def stile(s,k,p,q,tan,out,w=.093,d=.146,lip=.048):
    loft(s,k,[[u+tan*i*w+out*(lip+d*j) for i,j in ((-.5,0),(.5,0),(.5,-1),(-.5,-1))]
              for u in (p,q)],smooth=False,caps=True)

def half(n):
    """Lower prism, following the 55.366 m slab at the ninth floor."""
    return 31.847-el(n)*.0711

def stepside(r,w):
    return [(-r+w,-r),(r-w,-r),(r-w,-r+w/2),(r-w/2,-r+w/2),(r-w/2,-r+w)]

def winding(r,w):
    return [tuple(pol(a*Q,-y,0,x)[:2]) for a in range(4) for x,y in stepside(r,w)]

def wide(z):
    return 23.453+(z-FIRST)%PITCH*(2.735/PITCH)

def glass_key(i,f,dark=False):
    if dark: return "inset"
    m=(i*1723+f*251+i*f*17+i*i*11)%227
    if m<5:return "tinted"
    if m<13:return "teal"
    if m<27:return "aquamarine"
    if m<44:return "lagoon"
    if m<79:return "jade"
    return "aqua"

def wheel(s,k,p,u,r0,r1,d0,d1,n=56):
    # Circular element in elevation. u and Z are its local horizontal / vertical.
    normal=u.cross(Z)
    ang=[j*tau/n for j in range(n)]
    rows=[([p+d*normal] if not r else [p+r*(u*cos(a)+Z*sin(a))+d*normal for a in ang])
        for r,d in ((r0,d0),(r1,d0),(r1,d1),(r0,d1))]
    for j in range(4):
        if r0 or j!=3:
            loft(s,k,[rows[j],rows[(j+1)%4]],smooth=j%2==1)

def stamp(s,k,p,u,contour,a,b,bevel=0):
    pts=[x*u+y*Z for x,y in contour]
    m=sum(pts,O.copy())/len(pts)
    N=u.cross(Z)
    w=min(bevel,(b-a)*.38)
    R=max((h-m).length for h in pts)
    profile=[(a,0),(b-w,0),(b,w/R)] if w else [(a,0),(b,0)]
    loft(s,k,[[p+N*z+h.lerp(m,c) for h in pts] for z,c in profile],smooth=False,caps=True)

def curl(s,k,p,u,r,sgn=1,scale=1):
    # A chased scroll follows the exposed face rather than a painted decal.
    path=[]
    for i in range(51):
        t=i/50
        a=pi*(.57-2.45*t)
        rad=r*(1-.88*t)
        path.append(p+u*(sgn*cos(a)*rad)+Z*(sin(a)*rad*scale))
    tube(s,k,path,[r*(.124-.047*i/50) for i in range(51)],10)
    oval(s,k,path[-1],(r*.104,)*3,12,7)

def ruyi(s,p,scale=1,pendant=True):
    # Three-lobed head, central gem, stepped shaft and a hanging roundel.
    h=scale
    side=curve([(0,1.646),(.647,1.594),(1.14,1.37),(1.43,1.054),(1.941,.811),
        (2.22,.462),(2.335,-.038),(2.181,-.629),(1.756,-1.123),(1.212,-1.373),
        (.785,-1.33),(.487,-1.18),(0,-1.025)],6)
    shape=[(-x*h,z*h) for x,z in side]+[(x*h,z*h) for x,z in reversed(side[1:-1])]
    stamp(s,"anchor",p,X,shape,-h*.94,h*.01,h*.103)
    stamp(s,"ss",p,X,[(x*.976,y*.976) for x,y in shape],.003*h,.134*h,.05*h)
    stamp(s,"pearl",p,X,[(x*.927,y*.925) for x,y in shape],.109*h,.21*h,.04*h)
    for j in (-1,1):
        v=curve([(.008,1.36),(.701,1.265),(1.087,.85),(1.196,.48),(1.102,.011),
                 (.757,-.112),(.561,.12),(.76,.303),(.863,.137)],6)
        w=curve([(1.091,.853),(1.76,.588),(2.008,.13),(1.929,-.485),
                 (1.581,-.835),(1.008,-.926),(.551,-.596),(.371,-.547)],7)
        for section_ in (v,w):
            pp=[p+h*pt(j*x,-.227,z) for x,z in section_]
            tube(s,"sole",pp,.069*h,10)
            tube(s,"mill",[q+h*pt(.011,-.032,.034) for q in pp],.024*h,9)
    for r,a,b,col in ((.629,.023,.316,"ash"),(.532,.276,.399,"ss"),(.421,.374,.492,"rim")):
        wheel(s,col,p-Z*(.966*h),X,0,h*r,a*h,b*h,56)
    if not pendant:return
    for key,width,offset in (("ash",1.135,.616),("ss",1.007,.331),("pearl",.72,.148)):
        box(s,key,p+h*pt(0,offset,-3.05),h*pt(width,.686,4.216),bevel=.061*h)
    for j in (-1,1):
        rod(s,"mill",p+h*pt(j*.433,-.093,-4.517),p+h*pt(j*.433,-.093,-1.109),.053*h,12)
    base=p-Z*(5.011*h)
    for r,a,b,col in ((.982,-.89,.115,"anchor"),(.91,.074,.237,"pearl"),
                      (.752,.217,.264,"ash"),(.668,.246,.349,"ss"),(.557,.331,.435,"rim")):
        wheel(s,col,base,X,0,h*r,h*a,h*b,60)


def round_cut(s,key,r,h,z,w,n=32):
    # Solid square collar with a real cylindrical well (no hidden closure).
    for j in range(4):
        ang=[Q*j+a for a in circle(-Q/2,Q/2,n)]
        for a,b in zip(ang,ang[1:]):
            loop=[pol(u,R) for u,R in ((a,h/cos(a-j*Q)),(b,h/cos(b-j*Q)),(b,r),(a,r))]
            prism(s,key,[(v.x,v.y) for v in loop],z,w)

def well_deck(s,key,outer,step,hole,z,t):
    r=hole+.823
    w=step/2
    round_cut(s,key,hole,r,z-t,z)
    for j in range(4):
        pts=[(r,-r),(-r,-r),(-outer+step,-outer),(outer-step,-outer),
             (outer-step,-outer+w),(outer-w,-outer+w),(outer-w,-outer+step),(outer,-outer+step)]
        # Four symmetrical quadrants meet along the diagonals.
        p=[(-r,-r),(-outer+w,-outer+w),(-outer+step,-outer+w)]+pts[2:6]+[(r,-r)]
        prism(s,key,[tuple(pol(Q*j,-y,0,x)[:2]) for x,y in p],z-t,z)

def circular_barrier(s,r,z,n=48,glass=True):
    for j in range(n):
        a=j*tau/n
        b=(j+1)*tau/n
        u=pol(a,r,z)
        v=pol(b,r,z)
        if glass:
            pane(s,"ice",u+.139*Z,v+.139*Z,u+1.053*Z,v+1.053*Z,.016)
        rod(s,"ss",u,u+Z*1.136,.027,16)
        drum(s,"mill",.077,0,.046,20,u,.006)
        for h in (.179,.891,1.111):
            rod(s,"steel",u+Z*h,v+Z*h,.017 if h<1 else .039,16)
            if h==1.111:oval(s,"steel",u+Z*h,(.039,)*3,12,6)

MW=1.7145
MR=40*MW
M0=pt(-46.64,46.64,0)
# The mall and the office have independent footprints at grade.
ML=M0.x-MR
ME=M0.x+MR
INNER=-(ML+48*MW)
EAST=-(ML+16*MW)
MC=-(ML+19*MW)
MS=-M0.x-24*MW
TOR=32.427

def mallpos(a,x=0,r=MR,z=0):
    return M0+pol(a,r,z,x)

def mall_pair(s,k,par):
    obj=finish(s,k,par,mallpos(0,-24*MW))
    repeat(obj,par,mallpos(Q,24*MW),Q)
    return obj

SOUTH=pt(-EAST,4.944,0)
ECOURT=pt(-4.944,EAST,0)
MCOURT=pt(-MC,MC,0)
GALLERY=((-EAST-6.419,20.116,-EAST+6.419,61.979),
         (-61.979,EAST-6.419,-20.116,EAST+6.419))
WELLS=((SOUTH,14.826,9.434,9.434),(ECOURT,14.826,9.434,9.434),
       (MCOURT,19.661,13.181,10.832))

def slab_boxes(s,k,ext,holes,z,h=.24):
    # A sweep along the podium keeps the real light wells, open galleries,
    # lift cut-outs and stepped return out of the slab triangulation.
    xl,yl,xr,yr=ext
    xv=sorted(set([xl,xr]+[u for a,b,c,d in holes for u in (a,c) if xl<u<xr]))
    for x,q in zip(xv,xv[1:]):
        gaps=sorted((max(yl,b),min(yr,d)) for a,b,c,d in holes
                    if a<(x+q)/2<c and d>yl and b<yr)
        y=yl
        for a,b in gaps+[(yr,yr)]:
            if a-y>.003:rect(s,k,x,y,z-h,q,a,z)
            y=max(y,b)

def courtpoint(p,a,u,v,z):
    x=u*sin(a)
    y=-v*cos(a)
    if u!=v:return p+pt((x+y)*.707106781,(y-x)*.707106781,z)
    return p+pt(x,y,z)

def balustrade(s,path,width=.031,h=1.181):
    for i,(p,q) in enumerate(zip(path,path[1:])):
        beam(s,"alloy",p+Z*.093,q+Z*.093,.154,.139)
        pane(s,"ice",p+.131*Z,q+.131*Z,p+(h-.06)*Z,q+(h-.06)*Z,.015)
        beam(s,"brass-trim",p+Z*h,q+Z*h,.119,.083)
        rod(s,"ss",p+Z*(h+.04),q+Z*(h+.04),width,10)
        if i%2==0:
            rod(s,"alloy",p,p+Z*h,.031,10)

def pair_of_wings(s,k,parent):
    item=finish(s,k,parent,SOUTH)
    repeat(item,parent,ECOURT,Q)
    return item

# Assembly: pagodas
def pagodas(root):
    palette()
    parent=node("eight-bamboo-joints",root)
    # Each corner of an eight-storey module has two returns. The horizontal
    # joints and all the rails follow the inclined facade right into the folds.
    typical=None
    for j in range(8):
        z0=FIRST+j*PITCH
        ref=node("tier",parent,(0,0,z0),tier=j+1)
        if 0<j<7:
            for a in range(4):repeat(typical,ref,az=a*Q)
            continue
        s=skin()
        for f in range(8):
            z=f*4.2
            A=stepside(23.453+f*2.735/8,4.675)
            B=stepside(23.453+(f+1)*2.735/8,4.675)
            for g,n in enumerate((27,2,2,2,2)):
                p=pt(*A[g],z)
                q=pt(*(A[g+1] if g<4 else (-A[0][1],A[0][0])),z)
                m=pt(*B[g],z+4.2)
                b=pt(*(B[g+1] if g<4 else (-B[0][1],B[0][0])),z+4.2)
                tan=(q-p).normalized()
                outward=tan.cross(Z)
                # For the last tier 88 and 89 are clear through the vision area.
                sight=j==7 and f in (5,6,7)
                for i in range(n):
                    l=p.lerp(q,i/n)
                    r=p.lerp(q,(i+1)/n)
                    L=m.lerp(b,i/n)
                    R=m.lerp(b,(i+1)/n)
                    stile(s,"anchor",l,L,tan,outward,.084,.205,.044)
                    stile(s,"satin",l,L,tan,outward,.061,.026,.068)
                    if not i:
                        for low in (0,.26,.51,.751):
                            t=l.lerp(L,low)
                            v=l.lerp(L,low+.248)
                            stile(s,"pearl",t,v,tan,outward,.155,.132,.15)
                            beam(s,"zinc",v-outward*.014,v+outward*.14,.176,.077)
                    key=glass_key(i+g*83,f)
                    if g and g<4:key="teal" if i else "jade"
                    if sight:
                        bands=((0,.333,"outer"),(.333,.501,"shadow-box"),(.501,.65,"shadow-box"),
                               (.65,1,"outer"))
                    else:
                        bands=((0,.337,key),(.337,.662,"jade" if i%3 else "teal"),(.662,1,key))
                    for u,v,k in bands:
                        sheet(s,k,l,r,L,R,u,v,.018,.034 if k!="outer" else .022)
                    if not sight:
                        # Variation behind the row of upper transoms.
                        if not g and (43*i+71*f+i*f)%97 in range(0,16):
                            for a in range(7):
                                sheet(s,"anchor",l,r,L,R,.11+.028*a,.114+.028*a,.052,.022,.027)
                    if not g and f==7 and 11<=i<=15:
                        sheet(s,"ss",l,r,L,R,.374,.492,.015,.203,.105)
                        for v in (.382,.481):
                            sheet(s,"pearl",l,r,L,R,v,v+.019,.003,.223,.17)
                for t in ([0,.333,.501,.65] if sight else [0,.337,.662]):
                    sheet(s,"anchor",p,q,m,b,t,t+.026,0,.167,.062)
                    sheet(s,"transom",p,q,m,b,t+.004,t+.019,0,.072,.089)
                    if t==0:
                        sheet(s,"gasket",p,q,m,b,t+.025,t+.033,0,.113,.022)
                if f==7:
                    # Recessed soffit at each reset, closed under the overhang.
                    sheet(s,"ss",p,q,m,b,.943,1,0,.281,.172)
                    sheet(s,"pearl",p,q,m,b,.966,.987,0,.13,.254)
                    low=stepside(23.453,4.675)
                    inner=pt(*low[g],z+4.2)
                    inner_b=pt(*(low[g+1] if g<4 else (-low[0][1],low[0][0])),z+4.2)
                    pane(s,"casing",m-.18*Z,b-.18*Z,m,b,.43)
                    solid(s,"sill",[m,b,inner_b,inner])
                    solid(s,"soffit",[m-.18*Z,inner-.18*Z,inner_b-.18*Z,b-.18*Z])
        typical=radial_set(s,"observation-glazing" if j else "inclined-curtain",ref)

# Assembly: plinth
def plinth(root):
    palette()
    ref=node("financial-centre",root)
    s=skin()
    # Flared entrance portal and the pair of bands of mechanical louvres.
    for n in range(1,26):
        z=el(n)
        h=el(n+1)-z
        p=pt(-half(n),-half(n),z)
        q=pt(half(n),-half(n),z)
        a=pt(-half(n+1),-half(n+1),z+h)
        b=pt(half(n+1),-half(n+1),z+h)
        large=n<=5
        for i in range(35):
            j=i-17
            l=p.lerp(q,i/35)
            r=p.lerp(q,(i+1)/35)
            L=a.lerp(b,i/35)
            R=a.lerp(b,(i+1)/35)
            if large and abs(j)<(6 if n<=3 else 4) and n<5:continue
            stile(s,"anchor",l,L,X,-Y,.106 if not large else .139,.269,.034)
            stile(s,"satin",l,L,X,-Y,.074 if not large else .091,.061,.072)
            if large and i==(11 if n<=3 else 13):
                stile(s,"satin",r,R,X,-Y,.154,.358,.07)
            centre=abs(j)<=6
            relief=n in (7,8,18,19) and (centre or abs(j) in (9,10))
            if relief:
                sheet(s,"ink",l,r,L,R,0,1,.018,.115,-.024)
                cuts=23
                for u in range(cuts):
                    d=u/cuts
                    k=l.lerp(L,d+.021)
                    h0=r.lerp(R,d+.021)
                    box(s,"olive" if j%8 else "mill",(k+h0)/2-X*.002,
                        ((h0-k).length-.046,.203,.065),tilt=-.417)
                sheet(s,"ss",l,r,L,R,.01,.03,.015,.153,.045)
                continue
            if large:
                levels=max(2,round(h/1.344))
                t=[i/levels for i in range(levels+1)]
            else:t=[0,.284,.612,1]
            for u,v in zip(t,t[1:]):
                key=glass_key(i,n)
                if n<3:key="outer"
                elif n>5 and u==0:key="jade"
                sheet(s,key,l,r,L,R,u,v,.016,.041)
                sheet(s,"casing",l,r,L,R,u,u+.124/h,0,.19,.057)
                sheet(s,"sill",l,r,L,R,u+.017/h,u+.088/h,0,.124,.096)
            if large and not i%2:
                stile(s,"silvered",l,L,X,-Y,.132,.219,.194)
            if n>6 and centre and n!=8 and n!=19:
                sheet(s,"mill",l,r,L,R,0,.198,.004,.22,.095)
                for v in (0,.131):
                    sheet(s,"mill",l,r,L,R,v,v+.056,.004,.23,.209)
            elif n in (8,19) and abs(j)>10:
                sheet(s,"ss",l,r,L,R,.011,.218,.001,.396,.369)
                sheet(s,"pearl",l,r,L,R,.048,.193,.009,.127,.419)
        if n==5:
            for u in range(5):
                x=u*.0341
                for g,k in ((0,14/35),(21/35,1)):
                    sheet(s,"mill",p.lerp(q,g),p.lerp(q,k),a.lerp(b,g),a.lerp(b,k),x+.002,x+.024,0,.22,.126)
        for j in range(round(h/1.4)):
            z1=j/round(h/1.4)
            c=p.lerp(a,z1)
            f=p.lerp(a,(j+1)/round(h/1.4))
            rod(s,"anchor",c,f,.178,14)
            rod(s,"satin",c+Z*.007,c+.19*Z,.211,16)
    s["v"]=[(x,y,max(0,z)) for x,y,z in s["v"]]
    radial_set(s,"lower-taper",ref)
    s=skin()
    for i in range(28):
        x=(i-13.5)*1.708
        for z in (el(25),el(26)):
            box(s,"sole",(x,-23.731,z+2.1),(1.706,.375,4.186))
            box(s,"ss",(x-.85,-23.946,z+2.1),(.095,.274,4.2))
            for j in range(23):
                box(s,"olive",(x,-23.971,z+(j+.5)*(4.2/23)),(1.639,.25,.056),tilt=-.442)
    for z in (el(25),el(26),el(27)):
        box(s,"pearl",(0,-23.931,z),(48.314,.49,.186))
    for j in (0,1):
        box(s,"mill",(-23.84,-23.864,COIN+(j-.5)*4.2),(.43,.469,4.13))
    radial_set(s,"coin-spandrel",ref)

# Assembly: cash
def cash(root):
    palette()
    s=skin()
    c=pt(0,-28.579,COIN)
    # Three courses of brushed panels on a cantilevered cylinder. The square
    # is glazed, recessed from the ring and divided into three by three lights.
    wheel(s,"casing",c,X,0,6.912,-4.899,-.672,192)
    wheel(s,"ss",c,X,6.32,6.985,-.71,-.009,256)
    wheel(s,"rim",c,X,6.348,6.948,-.034,.043,256)
    wheel(s,"anodised",c,X,6.302,6.349,-.541,.01,256)
    for j in range(24):
        for d in range(3):
            edges=[j*tau/24+.0018,(j+1)*tau/24-.0018]
            lo=-4.906+1.532*d
            hi=lo+1.514
            rows=[]
            for t in range(9):
                a=edges[0]+(edges[1]-edges[0])*t/8
                n=X*cos(a)+Z*sin(a)
                rows.append([c+r*n-v*Y for r,v in ((6.873,lo),(6.968,lo),(6.968,hi),(6.873,hi))])
            # Rows circle the barrel in the positive X,Z section.
            loft(s,"mill" if (d+5*j)%19 else "ss",[row[::-1] for row in rows],smooth=False,caps=True)
    for z in (-5.97,-3.2,0,3.2,5.97):
        beam(s,"anchor",c+z*Z+6*Y,c+z*Z+4.47*Y,.79,.734)
    # Clip every individual pane to a circle in the plane of the coin.
    w=4.422/3
    for j in range(-4,5):
        for i in range(-7,8):
            x0=max(-6.333,(j-.5)*w+.024)
            x1=min(6.333,(j+.5)*w-.024)
            z0=(i-.5)*w*.6+.022
            z1=(i+.5)*w*.6-.022
            if abs(i)<=2 and abs(j)<=1:continue
            rows=[]
            for sub in range(13):
                x=x0+(x1-x0)*sub/12
                q=sqrt(6.337**2-x*x)
                a,b=max(z0,-q),min(z1,q)
                if b>a+.006:rows.append((x,a,b))
            if len(rows)>1:
                path=[(x,a) for x,a,b in rows]+[(x,b) for x,a,b in reversed(rows)]
                stamp(s,"balustrade" if i%6 else "satin",c,X,path,-.469,-.419)
    for j in range(-4,4):
        x=(j+.5)*w
        h=sqrt(6.323**2-x*x)
        if abs(x)<1.63:
            for d in (-1,1):box(s,"casing",c+pt(x,.4,d*(h+2.211)/2),(.089,.118,h-2.211))
        else:box(s,"casing",c+pt(x,.4,0),(.089,.118,2*h))
    wheel(s,"inset",c,X,0,6.325,-.53,-.482,144)
    for i in (-1,0,1):
        for j in (-1,0,1):box(s,"tian",c+pt(i*w,.405,j*w),(w-.067,.072,w-.067))
    for a in range(4):
        u=X*cos(a*Q)+Z*sin(a*Q)
        v=Z*cos(a*Q)-X*sin(a*Q)
        beam(s,"satin",c+u*2.357-v*2.52+.29*Y,c+u*2.357+v*2.52+.29*Y,.355,.319,(0,1,0))
        beam(s,"rim",c+u*2.39-v*2.486+.131*Y,c+u*2.39+v*2.486+.131*Y,.237,.033,(0,1,0))
        beam(s,"anchor",c+u*2.139-v*2.265+.31*Y,c+u*2.139+v*2.265+.31*Y,.075,.291,(0,1,0))
        beam(s,"casing",c+u*(.5*w)-v*2.14+.375*Y,c+u*(.5*w)+v*2.14+.375*Y,.064,.092,(0,1,0))
    radial_set(s,"square-holed-coin",root)

# Assembly: finials
def finials(root):
    palette()
    s=skin()
    ruyi(s,pt(0,-26.965,-2.264))
    # Folded eyebrow. Bottom edge drops into the centre of the crown.
    for f in (-1,1):
        c=[]
        for j in range(46):
            u=j/45
            x=3.37+18.13*u
            z=-.03-2.277*(1-u)**2.87
            c.append(pt(x*f,-26.453+.153*(1-u),z))
        if f<0:c.reverse()
        for j,(p,q) in enumerate(zip(c,c[1:])):
            pane(s,"pearl" if j%13 else "ss",p-.143*Z,q-.143*Z,
                pt(p.x,-26.457,.036),pt(q.x,-26.457,.036),.392)
            beam(s,"rim",p-Y*.078,q-Y*.078,.122,.13)
            beam(s,"mill",p+.01*Y-Z*.105,q+.01*Y-Z*.105,.605,.112)
        x=f*3.345
        box(s,"ss",(x,-26.223,-2.61),(.454,.702,2.368),bevel=.062)
        box(s,"pearl",(f*2.481,-26.157,-3.643),(1.8,.79,.399),bevel=.078)
    box(s,"ss",(0,-26.211,-1.764),(6.768,.463,3.52))
    box(s,"rim",(0,-26.345,-.018),(43.027,.395,.111))
    for j in range(-22,23):
        x=j*.967
        h=.852*(1-abs(j)/35)
        box(s,"flashing",(x,-26.237,.012),(.022,.112,.066*h))
    item=finish(s,"ruyi-pendant",root,(0,0,FIRST+PITCH))
    for j in range(1,32):
        repeat(item,root,(0,0,FIRST+PITCH*(j//4+1)),(j%4)*Q)
    s=skin()
    # Corner volute. Tangent along the diagonal faces the street.
    e=ort(Q*.5)
    n=e.cross(Z)
    p=n*34.133-Z*3.221
    contour=[(-1.478,-2.071),(-1.47,2.918),(1.854,2.918),(1.854,2.56),(1.095,1.818)]
    contour+=curve([(1.052,1.776),(1.968,.77),(2.086,-.063),(1.881,-.665),
                     (1.433,-.922),(.917,-.823),(.56,-.506),(.863,-2.066)],10)
    for sign in (-1,1):
        center=p+e*.558*sign
        N=-n*sign
        stamp(s,"mill",center,N,[(-sign*u,v) for u,v in contour[::sign]],-.62,.047,.091)
        stamp(s,"pearl",center,N,[(-.947*sign*u,.969*v) for u,v in contour[::sign]],.042,.135,.052)
        curl(s,"olive",center+e*.148*sign+n*1.282-Z*.239,N,.555,-sign,.976)
        for j in range(3):
            beam(s,"ss",p+e*.672*sign+n*.94+Z*(2.719-j*.177),
                   p+e*.672*sign+n*(1.811-j*.113)+Z*(2.719-j*.177),.25,.066)
    for h in (-1.216,.869,2.241):
        beam(s,"casing",p-n*2.93+Z*h,p+n*.158+Z*h,.842,.337)
    for j in range(2):
        box(s,"pearl",p+Z*(2.758+j*.213), (1.702,3.934,.176),Q*.5,.032)
    item=finish(s,"corner-scroll",root,(0,0,FIRST+PITCH))
    for j in range(1,32):
        repeat(item,root,(0,0,FIRST+PITCH*(j//4+1)),(j%4)*Q)
    for i in range(4):
        repeat(item,root,(0,0,120.813),Q*i,scale=(.982,.982,.98),name="corner-over-coin")

# Assembly: cloudcaps
def cloudcaps(root):
    palette()
    ref=node("plant-room-insignia",root)
    s=skin()
    for h,z in ((29.195,42),(26.212,84)):
        r=h+.121
        for side in (-1,1):
            side_normal=-Y if side==-1 else X
            # An embossed cloud wraps each of the two lower mechanical storeys.
            axis=pt(r,-r,z)+side_normal*.207
            tangent=X if side<0 else Y
            ci=[(0,-2.36),(1.481,-2.53),(2.161,-2.252),(2.47,-1.25),
                (2.39,-.802),(2.48,-.044),(2.108,.85),(1.16,2.271),(0,2.617)]
            path=[(x*side,v) for x,v in ci[::side]]
            stamp(s,"anchor",axis,tangent,path,-.583,.099,.061)
            stamp(s,"pearl",axis,tangent,[(x*.967,v*.967) for x,v in path],.094,.232,.044)
            for dy in (1.036,-1.454):
                curl(s,"sole",axis+.237*side_normal+side*tangent*1.059+Z*dy,tangent,.961,side,.759)
            path=curve([(0,.206),(1,.061),(1.715,-.054),(2.093,-.312),(2.317,-.787)],7)
            tube(s,"anchor",[axis+side*x*tangent+side_normal*.221+y*Z for x,y in path],.074,9)
        rod(s,"ss",pt(r+.229,-r-.229,z-2.33),pt(r+.229,-r-.229,z+2.542),.051,14)
    radial_set(s,"folded-cloud",ref)

# Assembly: portico
def portico(root):
    palette()
    s=skin()
    # This tall glass screen belongs to the office building. The shopping
    # arcades have a different stone surround and a deeper folded canopy.
    for i in (-1,1):
        box(s,"casing",(i*8.28,-28.782,9.453),(3.63,.36,18.926))
        for j in range(4):
            x=i*(6.51+(j+.5)*.882)
            box(s,"smoke",(x,-29.001,9.476),(.862,.076,18.889))
        for z in (3.489,6.137,10.06,14.54,18.8):
            box(s,"satin",(i*8.31,-29.11,z),(3.58,.231,.097))
        box(s,"sill",(i*8.19,-29.822,18.9),(3.3,2.213,.173))
        pane(s,"satin",pt(9.971*i,-31.86,.014),pt(9.971*i,-28.76,.014),
             pt(9.556*i,-30.57,18.832),pt(9.556*i,-28.76,18.832),.109)
        for j in range(11):
            box(s,"satin",(i*5.616,-31.916,1.278+j*2.533),
                (1.603,1.393,2.516),bevel=.018)
            box(s,"transom",(i*6.331,-30.147,1.278+j*2.533),
                (.119,2.211,2.52))
        for j in range(3):
            for k in range(7):
                box(s,"alabaster",(i*(4.936+j*.571),-32.63,.688+k*.923),(.565,.161,.917))
    for layer in range(4):
        for j in range(8):
            box(s,"satin",((j-3.5)*1.611,-32.158,21.736+1.751*layer),
                (1.596,.924,1.738),bevel=.009)
    # Inverted camber of the stainless crown.
    for side in (-1,1):
        for j in range(36):
            u=j/36
            v=(j+1)/36
            x=side*(1.645+4.863*u)
            x1=side*(1.645+4.863*v)
            a=pt(x,-32.707,24.742+1.427*(2*u-u*u))
            b=pt(x1,-32.707,24.742+1.427*(2*v-v*v))
            beam(s,"pearl",a,b,.323,.219)
            beam(s,"ash",a-.14*Z,b-.14*Z,.252,.073)
    s1=skin()
    ruyi(s1,pt(0,-32.954,24.548),.517)
    radial_set(s1,"office-emblem",root)
    for j in range(9):
        x=(j-4)*1.443
        box(s,"satin",(x,-31.545,28.127),(1.428,3.475,.379),bevel=.017)
        box(s,"pearl",(x,-33.296,28.145),(1.432,.115,.299),bevel=.011)
        box(s,"sill",(x,-31.19,27.747),(1.419,2.506,.293),bevel=.05)
    for j in range(6):
        x=(j-2.5)*1.604
        for k in range(7):
            z=3.476+(k+.5)*2.482
            box(s,"outer",(x,-32.287,z),(1.589,.061,2.468))
            box(s,"satin",(x,-32.349,z+1.241),(1.608,.154,.077))
    for j in range(7):
        x=(j-3)*1.604
        box(s,"satin",(x,-32.281,12.156),(.103,.292,17.46))
        box(s,"rim",(x,-32.461,12.156),(.053,.08,17.46))
        rod(s,"ss",(x,-31.468,3.479),(x,-31.468,20.886),.04,10)
        for k in range(7):
            z=3.476+k*2.482
            rod(s,"ss",(x,-31.418,z),(x,-32.226,z),.026,10)
            for i in (-1,1):
                rod(s,"ss",(x,-31.506,z),(x,-32.237,z+i*.591),.019,10)
    s["v"]=[(x,y,max(0,z)) for x,y,z in s["v"]]
    radial_set(s,"office-front",root)

# Assembly: entrance
def entrance(root):
    palette()
    s=skin()
    # Leave a pair of sliding doors open on each axis.
    for i in (-1,1):
        for j in range(3):
            x=i*(1.227+(j+.5)*1.193)
            box(s,"clear",(x,-32.32,1.565),(1.144,.064,2.936))
            for k in (0,1):
                box(s,"steel",(x+i*(.596 if k else -.566),-32.327,1.563),(.055,.122,2.984))
            if not j:
                box(s,"ice",(x,-32.17,1.565),(1.154,.064,2.936))
                for k in (-1,1):
                    box(s,"anodised",(x+i*.567*k,-32.17,1.563),(.059,.112,2.984))
                for z in (.139,2.961):
                    box(s,"satin",(x,-32.17,z),(1.211,.139,.136))
                box(s,"sole",(x,-32.148,3.17),(1.314,.231,.345))
            for z in (.135,2.944):
                box(s,"anodised",(x,-32.32,z),(1.214,.146,.138))
            box(s,"transom",(x,-32.38,.954),(1.178,.034,.068))
            rod(s,"rim",(x-i*.387,-32.465,.724),(x-i*.387,-32.465,1.232),.022,16)
    box(s,"satin",(0,-32.261,3.211),(9.828,.419,.537),bevel=.038)
    box(s,"ink",(0,-32.415,3.007),(.265,.173,.07),bevel=.014)
    box(s,"lime",(0,-32.515,3.009),(.139,.052,.028))
    box(s,"smoke",(0,-29.261,3.474),(9.647,6.259,.119))
    for z in (3.626,5.06,6.6):
        beam(s,"ss",(-5.219,-32.17,z),(5.219,-32.17,z),.179,.166)
    radial_set(s,"entry-doors",root)
    s=skin()
    for j in range(-5,6):
        x=j*1.892
        beam(s,"satin",(x,-30.653,6.839),(x,-40.106,7.638),.138,.359)
        beam(s,"pearl",(x,-31.803,5.96),(x,-38.174,7.418),.061,.112)
        if j in (-3,-1,1,3):
            rod(s,"ss",(x,-37.047,7.416),(x,-32.091,9.671),.059,12)
        for y in (33.7,36.31,38.97):
            z=6.839+(y-30.653)*.08455
            drum(s,"satin",.147,z-.258,z-.134,16,(x,-y,0),.021)
            drum(s,"ceiling",.119,z-.268,z-.253,20,(x,-y,0))
    for j in range(10):
        for k in range(4):
            x=(j-4.5)*1.892
            r=32.236+(k+.5)*1.908
            z=6.839+(r-30.653)*.08455
            box(s,"smoke",(x,-r,z+.195),(1.814,1.866,.096),tilt=-.08437)
            box(s,"steel",(x,-r-.954,z+.257),(1.836,.064,.175),tilt=-.08437)
    box(s,"ss",(0,-40.041,7.623),(19.478,.477,.844),bevel=.073)
    box(s,"sill",(0,-40.299,7.621),(18.997,.055,.67),bevel=.019)
    lettering(s,"ceiling","TAIPEI_101",pt(0,-40.361,7.624),X,Z,.36,.053,.862)
    item=finish(s,"cantilever-canopy",root)
    repeat(item,root,az=Q)
    # The other two entrances are inside the lower podium passage.
    s=skin()
    for i in (-1,1):
        box(s,"marble",(i*3.46,-35.671,3.497),(.442,6.17,.15))
    for z in (3.46,4.646):
        box(s,"anodised",(0,-36.463,z),(7.378,8.343,.147))
    for j in range(8):
        box(s,"ceiling",((j-3.5)*.857,-36.512,3.36),(.097,7.985,.067))
    item=finish(s,"indoor-connection",root,az=pi)
    repeat(item,root,az=3*Q)

# Assembly: lobby
def lobby(root):
    palette()
    ref=node("travertine-atrium",root)
    s=skin()
    # Lobby floor is continuous across the turning gates and to the street.
    box(s,"ash",(0,0,.03385),(64.854,64.854,.0677))
    for i in range(40):
        for j in range(40):
            k="marble" if (i+2*j)%9==0 else "alabaster"
            if i in (5,34) or j in (5,34):k="terrazzo"
            box(s,k,((i-19.5)*1.62133,(j-19.5)*1.62133,.056),(1.618,1.618,.026))
    for i in range(4):
        a=i*Q
        box(s,"transom",pol(a,21.664,18.49),(25.19,18.128,.179),a)
        for j in range(26):
            box(s,"alabaster",pol(a,21.64,18.32,(j-12.5)*.965),(.949,18.354,.23),a)
        for j in range(18):
            box(s,"alabaster",pol(a,21.574,18.302,13.014+j*.994),(.982,17.913,.218),a)
        for x in (-10.2,10.2):
            box(s,"alabaster",pol(a,21.969,17.866,x),(.761,19.917,.891),a)
            for k in (0,1):
                box(s,"ceiling",pol(a,21.953,17.409,x+(k-.5)*.302),(.062,19.68,.042),a)
        for x in (-7,0,7):
            for y in range(5):
                drum(s,"ss",.14,18.016,18.237,20,pol(a,13.9+3.391*y,0,x))
                drum(s,"ceiling",.097,17.999,18.031,18,pol(a,13.9+3.391*y,0,x))
    finish(s,"office-stone",ref)
    s=skin()
    # The four portal walls and a two-level reveal ahead of the lift hall.
    for j in range(-7,7):
        x=(j+.5)*1.608
        for i in range(19):
            z=.552+.966*i
            if abs(j+.5)<2 and i<13:continue
            box(s,"marble",(x,-12.759,z),(1.596,.602,.957))
        if abs(j+.5)>2:
            box(s,"terrazzo",(x,-13.102,.261),(1.601,.109,.382))
    for i in (-1,1):
        for x in (4.142,8.17):
            for j in range(4):
                box(s,"terrazzo",(i*(x+j*.193),-13.159,7.881),(.054,.213,8.345),bevel=.015)
        for x in (4.035,4.91,8.087,8.946):
            for z in (3.341,12.451):
                box(s,"alabaster",(i*x,-13.17,z),(.266,.319,.297),bevel=.036)
        for j in range(3):
            x=i*(3.205+.204*j)
            box(s,"terrazzo",(x,-13.179+j*.05,6.364+j*.061),(.211,.376,12.612+j*.295))
            box(s,"alabaster",(x-i*.082,-13.194+j*.05,6.364+j*.061),(.073,.466,12.688+j*.295))
        for k in (0,1):
            box(s,"alabaster",(i*(2.154+.586*k),-12.384,1.83),(.612,1.846,3.597),bevel=.027)
        box(s,"satin",(i*3.107,-11.352,6.17),(.186,3.334,12.403))
        for j in range(12):
            box(s,"alabaster",(i*2.031,-12.879+.234*j,3.99),(.342,.19,.638))
    for j in range(3):
        box(s,"alabaster",(0,-13.15+.05*j,12.634+j*.19),(6.23+.41*j,.526,.166),bevel=.016)
    for z in (4.24,10.372,12.163):
        box(s,"alabaster",(0,-11.64,z),(6.386,2.992,.717))
        for x in (-2.19,0,2.19):
            box(s,"ceiling",(x,-12.169,z-.368),(.194,1.231,.05))
    box(s,"terrazzo",(0,-12.882,4.719),(6.31,.346,1.931))
    for k in range(6):
        x=(k-2.5)*1.04
        box(s,"marble",(x,-13.056,4.765),(1.031,.077,1.807))
        box(s,"clear",(x,-12.58,6.313),(1.039,.018,1.381))
        box(s,"ss",(x-.522,-12.61,6.384),(.037,.107,1.379))
    lettering(s,"ash","SKY_LOBBY",pt(0,-13.133,4.831),X,Z,.244,.046,.855)
    box(s,"steel",(0,-12.583,7.051),(6.285,.139,.076),bevel=.026)
    box(s,"alabaster",(0,-10.47,8.175),(6.234,.18,5.846))
    box(s,"casing",(0,-10.65,8.174),(5.75,.196,4.672),bevel=.053)
    box(s,"night",(0,-10.869,8.184),(5.466,.254,4.396),bevel=.124)
    # Shallow flutes around the head of the lift opening.
    ruyi(s,pt(0,-13.171,16.361),.749,False)
    for k in (-1,1):
        p=[pt(k*(2+9.25*j/24),-13.288,16.341+1.22*(1-(1-j/24)**2)) for j in range(25)]
        for v,w in zip(p,p[1:]):beam(s,"ss",v,w,.409,.183)
        box(s,"alabaster",(k*6.672,-11.351,1.927),(6.896,2.518,3.836))
    s["v"]=[(x,y,max(0,z)) for x,y,z in s["v"]]
    radial_set(s,"atrium-portal",ref)

# Assembly: hall
def hall(root):
    palette()
    par=node("hall",root)
    s=skin()
    for i in (-1,1):
        for j in range(3):
            x=(2.093+.355*j)*i
            for v in (-.303,.303):
                box(s,"terrazzo",(x+v*.413,-9.584,1.507),(.164,1.415,2.99))
        for j in range(6):
            x=2.19*i
            y=-1.732-1.462*j
            box(s,"marble",(x,y,1.816),(.301,1.446,3.561),bevel=.018)
        for j in range(2):
            y=-4.171-j*3.319
            box(s,"sole",(1.991*i,y,1.459),(.195,2.277,2.851),bevel=.035)
            for f in (-1,1):
                box(s,"steel",(1.864*i,y+f*.484,1.409),(.091,.954,2.676))
                box(s,"ss",(1.807*i,y+f*1.085,1.424),(.266,.197,2.791),bevel=.041)
            box(s,"satin",(1.804*i,y,2.793),(.266,2.361,.203))
            box(s,"ink",(1.801*i,y,3.154),(.268,.476,.321))
            lettering(s,"stripe","01",pt(1.654*i,y,3.151),-Y*i,Z,.14,.052,.803)
            box(s,"transom",(1.959*i,y-1.371,1.132),(.216,.211,.554),bevel=.018)
            for h in (1.034,1.172):
                rod(s,"led",(1.883*i,y-1.371,h),(1.831*i,y-1.371,h),.033,20)
    box(s,"cove",(0,-6.27,3.459),(4.081,8.32,.074))
    for j in range(14):
        y=-2.71-j*.555
        box(s,"bronzed",(0,y,3.377),(4.048,.063,.112))
        for i in (-1,1):box(s,"stripe",(i*1.472,y,3.302),(.33,.083,.04))
    for i in range(5):
        box(s,"bronzed",((i-2)*.751,-2.442,1.753),(.732,.22,3.424))
    lettering(s,"pearl","101",pt(0,-2.576,1.766),X,Z,.99,.044,.826)
    radial_set(s,"lift-cars",par)
    s=skin()
    # Stainless barriers with a wider opening through the middle.
    for z,b,h in ((.112,.076,.113),(.581,.101,.916),(.991,.109,.172)):
        d=.484
        for v in (-d,d):
            drum(s,"steel",b,z-.5*h,z+.5*h,24,(0,v,0),.012)
        box(s,"steel",(0,0,z),(b*2,d*2,h),bevel=.023)
    for end in (-1,1):
        box(s,"sole",(0,end*.361,1.091),(.185,.298,.034),bevel=.014)
        box(s,"lime",(0,end*.425,1.113),(.121,.036,.011))
        box(s,"casing",(0,end*.131,1.086),(.188,.09,.021))
    box(s,"satin",(0,0,.171),(.226,.964,.049))
    item=None
    for side in range(4):
        a=side*Q
        for h in (-1,1):
            for j in range(5):
                t=pol(a,14.911,.069,h*(.809+j*1.18))
                if not item:item=finish(s,"speed-gate",par,t,a)
                else:repeat(item,par,t,a)
    s=skin()
    for u in (-1,1):
        for j in range(5):
            x=u*(.818+j*1.18)
            if j<4:
                box(s,"clear",(x+u*.59,-14.915,.617),(.919,.032,.827))
                box(s,"steel",(x+u*.59,-14.914,1.044),(.954,.052,.047))
        box(s,"clear",(u*8.829,-14.942,.573),(6.59,.041,.982))
        for j in range(5):box(s,"mill",(u*(5.812+1.303*j),-14.919,.609),(.058,.084,1.167))
        box(s,"satin",(u*8.829,-14.938,1.143),(6.578,.088,.078),bevel=.024)
    radial_set(s,"glass-gates",par)
    s=skin()
    # Bronze inlay in the polished floor.
    for j in range(18):
        for h in range(9):
            box(s,"bronzed" if (j+h)%5 else "olive",((j-8.5)*.38,-20+(h-4)*.38,.0657),(.375,.375,.0076))
    p=pt(0,-20,.0699)
    flat=skin()
    for r in (1.372,1.421,1.593):ring(flat,"alloy",r,0,.014,128,8,p)
    for j in range(16):
        a=j*tau/16
        v=[p+pol(a-.072,.59),p+pol(a-.091,.843),p+pol(a,1.348),p+pol(a+.091,.843),p+pol(a+.072,.59)]
        tube(flat,"alloy",v,.016,8)
    for j in (-1,1):
        box(flat,"alloy",(j*.331,-20,.081),(.035,.694,.019))
        box(flat,"alloy",(0,-20+j*.331,.081),(.684,.035,.019))
    # Keep the bronze flush within a millimetre of the marble.
    flat["v"]=[(x,y,.0699+(z-.0699)*.029) for x,y,z in flat["v"]]
    radial_set(flat,"inlaid-brass",par)
    radial_set(s,"bronze-inlay",par)
    s=skin()
    for r,z,h,col in ((1.92,.068,.163,"ss"),(1.895,.185,.128,"stripe"),
                      (1.889,.31,.762,"brass-trim"),(2.011,1.071,.067,"marble")):
        section(s,[col]*4,[(r-.216,z),(r,z),(r,z+h),(r-.216,z+h)],54,(-1.734,1.734))
    for a in circle(-1.716,1.716,46):
        box(flat,"alloy",pol(a,1.897,.691),(.027,.023,.737),a)
    for i in (-1,1):
        box(s,"ash",(i*.622,-1.21,1.251),(.579,.064,.322),-.343*i,.024)
        box(s,"ss",(i*.624,-1.201,.93),(.061,.145,.564))
        drum(s,"basalt",.277,.651,.728,48,(i*.633,-1.22,0),.017)
    for a in (0,Q,pi,3*Q):
        if not a:item=finish(s,"welcome-desk",par,pol(a,23.475,.071,7.185),a-1.278)
        else:repeat(item,par,pol(a,23.475,.071,7.185),a-1.278)

# Assembly: columns
def columns(root):
    palette()
    parent=node("composite-frame",root)
    # Separate concrete infill and a hollow steel box. Dimension changes
    # take place over one storey, including the exterior sloping column.
    def column(s,p,q,sx,sy,tx,ty,th,fill):
        rows=[]
        for P,w,d in ((p,sx,sy),(q,tx,ty)):
            rows.append([[P+pt(i*(w/2-t),j*(d/2-t),0)
                         for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))] for t in (0,th)])
        loft(s,"slate",[rows[0][0],rows[1][0]],smooth=False)
        loft(s,"joint",[rows[1][1],rows[0][1]],smooth=False)
        loft(s,"zinc",rows[1],smooth=False)
        loft(s,"zinc",rows[0][::-1],smooth=False)
        if fill:loft(s,"concrete",[rows[0][1],rows[1][1]],smooth=False,caps=True)
    # In plan the 6.0, 10.5 and 6.0 m bays align with the primary perimeter piers.
    big=skin()
    rear=skin()
    core=skin()
    def radius(f):
        return 21.25+8.4*max(0,1-el(f)/el(25))
    def dims(f):
        return (2.4-.2*sum(f>v for v in (25,41,57,73)),
                3-.2*sum(f>v for v in (17,33,49,65,81)))
    for f in range(1,95):
        z,w=el(f),el(f+1)
        d=max(.05,.07-.005*sum(f>v for v in (21,39,57,77)))
        r,t=radius(f),radius(f+1)
        if f<90:
            column(big,pt(11.25,-r,z),pt(11.25,-t,w),*dims(f),*dims(f+1),d,f<62)
            if f<4:
                w0,h0=dims(f)
                for j in range(4):
                    p=pt(11.25,-r,z).lerp(pt(11.25,-t,w),j*.25)
                    q=pt(11.25,-r,z).lerp(pt(11.25,-t,w),(j+1)*.25-.001)
                    for k in (-1,1):
                        dirx=X*k
                        stile(big,"alabaster",p+dirx*1.278,q+dirx*1.278,Y,dirx,3.22,.122,.035)
                        stile(big,"marble",p+Y*(k*1.59),q+Y*(k*1.59),X,Y*k,2.63,.113,.05)
                        stile(big,"bronzed",p+X*(k*.967)+Y*1.639,q+X*(k*.967)+Y*1.639,X,Y,.061,.071,.023)
        if f<25:
            # The lower corners lean in on both axes.
            for x,y,a,b in ((r+.366,-r-.366,t+.366,-t-.366),(5.25,-r-.28,5.25,-t-.28)):
                if x==5.25 and f<4:continue
                column(rear,pt(x,y,z),pt(a,b,w),1.32,1.256,1.32,1.256,d,f<24)
                if x>6 and f<4:
                    beam(rear,"terrazzo",pt(x,y,z),pt(a,b,w),1.972,1.972,(0,1,0))
        u=1.194-.168*sum(f>v for v in (20,41,65))
        for x,y in ((-11.25,-11.25),(-5.25,-11.25),(5.25,-11.25),(-5.25,-5.25)):
            column(core,pt(x,y,z),pt(x,y,w),u,u,u,u,d,f<62)
        if f<87 and f>=4:
            for y in (-11.25,-5.25):
                for sign in (-1,1):
                    a,b=(w,z) if f%2 else (z,w)
                    p=pt(sign*5.25,y,a-.28)
                    q=pt(0,y,b-.28)
                    beam(core,"slate",p,q,.361,.35)
                    for h in (-.202,.202):
                        beam(core,"zinc",p+Y*h,q+Y*h,.063,.412)
                    for x in (5.25,11.25):
                        beam(core,"steel",pt(x*sign,y,z-.29),pt((16.5-x)*sign,y,w-.29),.154,.26)
        if f>=87 and f<94:
            for k in (-1,1):
                p=pt(k*5.25,-11.25,z-.19)
                q=pt(k*11.25,-11.25,w-.19)
                beam(core,"slate",p,q,.289,.416)
    radial_set(core,"core-boxes",parent)
    obj=radial_set(big,"super-column",parent)
    # The column cross-section is symmetric. Shift its centre to the other grid axis.
    for j in range(4):
        a=Q*j
        repeat(obj,parent,-22.5*ort(a),a)
    rear["v"]=[(x,y,max(0,z)) for x,y,z in rear["v"]]
    radial_set(rear,"lower-secondary-piers",parent)
    s=skin()
    # Additional pair of C2 members at the street corners of the core bays.
    for f in range(4,25):
        column(s,pt(-5.25,-radius(f)-.28,el(f)),pt(-5.25,-radius(f+1)-.28,el(f+1)),
            1.32,1.256,1.32,1.256,.061,True)
    radial_set(s,"secondary-infill",parent)

# Assembly: decking
def decking(root):
    palette()
    slabs=skin()
    floorbeams=skin()
    wings=skin()
    def girder(s,p,q,h,w,web=.034):
        p,q=Vector(p),Vector(q)
        beam(s,"slate",p,q,web,h)
        n=(q-p).normalized()
        v=n.cross(Z).normalized().cross(n)
        for k in (-1,1):
            off=v*(k*h*.486)
            beam(s,"zinc",p+off,q+off,w,web*1.13)
    for f in range(4,87):
        z=el(f)
        mech=f in (7,8,9,17,18,19,25,26,27) or f>=33 and f%8 in (1,2,3)
        h=.2 if mech else .135
        if f<=26:
            r=half(f)-.398
            edge=r-.114
            box(slabs,"joint",(0,0,z-h/2),(r*2,r*2,h))
        else:
            r=wide(z)-.352
            edge=22.75
            prism(slabs,"joint",winding(r,4.675),z-h,z)
        z1=z-h-.306
        bset=floorbeams
        for x in GRID:
            girder(bset,(x,-5.25,z1),(x,-edge,z1),.585 if abs(x)>7 else .478,.267)
        for y in (5.25,11.25,edge):
            girder(bset,(-11.25,-y,z1),(11.25,-y,z1),.525,.304)
        for x in (0,2.625,-2.625,-8.25,8.25):
            girder(bset,(x,-11.25,z1),(x,-r+.416,z1),.371,.152)
        if f<=26:
            girder(bset,(11.25,-edge,z1),(edge,-edge,z1),.516,.218)
            girder(bset,(edge,-edge,z1),(edge,-11.25,z1),.516,.218)
            corners=round((edge-11.25)/3.27)
            for j in range(1,corners):
                x=11.25+(edge-11.25)*j/corners
                girder(bset,(x,-edge,z1),(x,-11.25,z1),.37,.184)
        else:
            girder(bset,(11.25,-edge,z1),(edge,-11.25,z1),.496,.242)
            girder(bset,(11.25,-11.25,z1),(r-2.54,-r+2.54,z1),.496,.28)
            for j in (-1,1):
                girder(bset,(11.25*j,-edge,z1),((r-4.71)*j,-edge,z1),.436,.21)
                girder(bset,(11.25*j,-edge,z1),((r-4.75)*j,-r+.211,z1),.325,.246)
    # Eight bamboo joints and three transfer trusses in the taper.
    for n in [7,17,25]+[33+8*i for i in range(8)]:
        z=el(n)-.38
        w=el(n+1)-.38
        r=21.25+8.4*max(0,1-el(n)/el(25))
        t=21.25+8.4*max(0,1-el(n+1)/el(25))
        for i in (-1,1):
            x=i*11.25
            a,b=pt(x,-11.25,z),pt(x,-11.25,w)
            p,q=pt(x,-r,z),pt(x,-t,w)
            girder(wings,a,p,.672,.452,.061)
            girder(wings,b,q,.672,.452,.061)
            girder(wings,b,p,.64,.411,.054)
            if n<26:girder(wings,a,q,.64,.411,.054)
            for u in (a,b,p,q):
                for k in (-1,1):
                    box(wings,"mill",u+X*(k*.231),(.061,1.52,.655))
                    for j in (-1,0,1):
                        for l in (-1,1):
                            v=u+X*(k*.249)+Y*(j*.51)+Z*(l*.232)
                            rod(wings,"steel",v,v+X*(k*.042),.044,6)
            for start,end in ((0,5.25),(5.25,11.25)):
                y,j=(z,w) if start else (w,z)
                girder(wings,pt(i*start,-r,y),pt(i*end,-t,j),.53,.28,.044)
                girder(wings,pt(i*start,-r,z),pt(i*end,-r,z),.476,.31,.044)
        if n>25:
            girder(wings,pt(11.25,-r,z),pt(17.25,-17.25,w),.515,.378)
            girder(wings,pt(17.25,-17.25,w),pt(r,-11.25,z),.515,.378)
    finish(slabs,"office-deck",root)
    radial_set(floorbeams,"steel-floor-beams",root)
    radial_set(wings,"outriggers",root)

# Assembly: pendulum
def pendulum(root):
    palette()
    par=node("wind-pendulum",root,(0,0,TMD),diameter=5.5,tonnes=660)
    # Construction record, fig. 9.1. Discrete 125 mm lifts, including
    # the two truncated end plates. Diameters estimated from the envelope.
    for i in range(-20,21):
        disk=skin()
        r=sqrt(2.75**2-((abs(i)+.467)*.125 if i else 0)**2)
        drum(disk,"tmd-plate" if i%9 else "lacquer",r,-.0625,.0625,224,origin,.0045)
        finish(disk,"welded-plate",par,(0,0,i*.125),plate_index=i+21)
    s=skin()
    section(s,["mass-band","lacquer","lacquer","recess"],
        [(2.682,-.511),(2.879,-.511),(2.879,.107),(2.716,.107)],240)
    for r,z in ((2.876,-.508),(2.877,.104),(2.749,.111)):
        ring(s,"lacquer",r,z,.005,224,8)
    # Socket on the underside of the cross saddle. Its spindle floats
    # concentrically inside the snubber ring in the resting pose.
    for r,z,w,k in ((.762,-3.221,-2.539,"sling"),(.461,-3.329,-3.191,"steel"),
        (.354,-4.319,-3.302,"satin"),(.424,-4.338,-4.105,"ss"),(.411,-4.128,-3.431,"mill")):
        drum(s,k,r,z,w,80,origin,.018)
    for j in range(24):
        p=pol(j*tau/24,.629,0)
        drum(s,"mill",.043,-3.245,-3.208,6,p,.007)
    finish(s,"equatorial-belt",par)
    # Crossed cradle: inner and outer flanges are individually swept around
    # the underside of the mass. Bolted splice plates are tangent to the ribs.
    s=skin()
    for r,d,t,k in ((2.733,.499,.063,"mass-band"),(2.868,.119,.246,"cable"),
                    (2.99,.433,.122,"mass-band"),(3.112,.487,.045,"lacquer")):
        rad=circle(.068,1.427,72)
        loft(s,k,[[pt(x,-R*cos(a),-R*sin(a)) for x,R in ((-d/2,r+t/2),(d/2,r+t/2),
            (d/2,r-t/2),(-d/2,r-t/2))] for a in reversed(rad)],smooth=False,caps=True)
    for a in (.288,.891,1.287):
        p=pt(0,-3.153*cos(a),-3.153*sin(a))
        v=pt(0,sin(a),-cos(a))
        w=pt(0,-cos(a),-sin(a))
        beam(s,"lacquer",p-v*.203,p+v*.203,.534,.061,w)
        for i in range(4):
            for j in (-1,1):
                base=p+X*((i-1.5)*.117)+v*(j*.126)
                rod(s,"alloy",base,base+w*.05,.032,6)
    box(s,"mass-band",(0,-3.006,-.085),(.598,.347,.451),bevel=.012)
    for x in (-.211,.211):
        for j in range(7):
            p=pt(x,-3.164,.092-j*.059)
            rod(s,"lacquer",p,p-Y*.041,.018,6)
    radial_set(s,"mass-cradle",par,4,origin,Q/2)
    # Four cable runs on each axis, continuous in the saddle. The internal
    # channel and end allowances are approximations, not a rigging schedule.
    for j in range(2):
        a=Q*(j+.5)
        for h in range(4):
            s=skin()
            x=(h-1.5)*.107
            v=.5 if h%2 else -.5
            offset=x*1.94
            r=2.976
            b=2.969+.159*j
            P=[pol(a,r*cos(t),-b*sin(t),x) for t in circle(0,pi,112)]
            distance=sum((q-p).length for p,q in zip(P,P[1:]))
            low=el(91)-TMD
            port=[pol(a,r*i,low,x) for i in (1,-1)]
            heads=[pol(a,i*(r+v*.124),15.1,offset) for i in (1,-1)]
            tail=(42-distance)*.5-low-(heads[0]-port[0]).length
            p=[heads[0]+Z*tail,heads[0],port[0]]+P+[port[1],heads[1],heads[1]+Z*tail]
            tube(s,"sling",p,.039,16)
            # The visible spiral lay is wound over the cable, not represented
            # by a flat diagonal texture. Strand count is reduced for the web.
            for i in (1,-1):
                for k in range(7):
                    pts=[]
                    for m in range(241):
                        z=.123+low*m/241
                        t=k*tau/7+z*tau/.569
                        pts.append(pol(a,i*r+.0347*cos(t),z,x+.0347*sin(t)))
                    tube(s,"wire" if k%3 else "cable",pts,.0103,6)
            finish(s,"suspension-cable",par,length_m=42,axis=j,lane=h)

# Assembly: actuators
def actuators(root):
    palette()
    par=node("hydraulics",root,(0,0,TMD))
    # The primary and snubber cylinders have separate rod ends and clevises.
    def unit(s,p,q,f):
        n=(q-p).normalized()
        t=n.cross(Y if abs(n.y)<.95 else X).normalized()
        u=t.cross(n).normalized()
        for a,b,r,k in ((0,.03,.224,"ss"),(.019,.082,.16,"ash"),
                (.078,.106,.219,"mill"),(.105,.137,.2,"steel"),(.14,.593,.088,"silvered"),
                (.387,.412,.18,"ss"),(.411,.46,.165,"mill"),(.46,.858,.167,"mill"),
                (.453,.468,.171,"ss"),(.85,.874,.184,"ss"),(.87,.918,.15,"steel"),
                (.91,.971,.113,"mill")):
            rod(s,k,p.lerp(q,a),p.lerp(q,b),r*f,40)
        for a in (.104,.405):
            h=p.lerp(q,a)
            for j in range(12):
                k=j*tau/12
                v=h+(u*cos(k)+t*sin(k))*(f*(.191 if a<.2 else .147))
                rod(s,"steel",v-.024*f*n,v+.027*f*n,.0176*f,6)
        for a,b in ((.135,.14),(.417,.426),(.857,.867)):
            rod(s,"ash",p.lerp(q,a),p.lerp(q,b),(.166 if a>.2 else .136)*f,28)
        v=p.lerp(q,.962)
        rod(s,"ss",v-X*(.219*f),v+X*(.219*f),.081*f,24)
        for i in (-1,1):
            a=v+X*(i*.164*f)
            b=q+X*(i*.164*f)
            rod(s,"mill",a-.046*f*X,a+.046*f*X,.133*f,24)
            beam(s,"ss",a,b+.037*f*n,.095*f,.212*f)
            rod(s,"ash",v+X*(i*.219*f),v+X*(i*.237*f),.057*f,8)
        tube(s,"sole",[p.lerp(q,h)+t*(f*d) for h,d in ((.49,.15),(.512,.204),
                     (.551,.209),(.761,.208),(.803,.198),(.821,.148))],.013*f,9)
    s=skin()
    p=pt(.321,-2.684,-.706)
    q=pt(.937,-4.165,-4.177)
    unit(s,p,q,1)
    box(s,"mill",(.322,-2.632,-.666),(.562,.529,.284),bevel=.021)
    box(s,"steel",(.943,-4.19,-4.238),(.716,.869,.136),bevel=.032)
    for i in (-1,1):
        for j in (-1,1):
            h=q+X*(i*.277)+Y*(j*.334)
            rod(s,"ash",h-.081*Z,h+.064*Z,.031,6)
    for j in range(4):
        if j==0:item=finish(s,"inclined-damper",par)
        else:repeat(item,par,az=j*Q)
    # Build the second unit without using a mirrored instance.
    s=skin()
    p=pt(-.321,-2.684,-.706)
    q=pt(-.937,-4.165,-4.177)
    unit(s,p,q,1)
    box(s,"mill",(-.322,-2.632,-.666),(.562,.529,.284),bevel=.021)
    box(s,"steel",(-.943,-4.19,-4.238),(.716,.869,.136),bevel=.032)
    for i in (-1,1):
        for j in (-1,1):
            h=q+X*(i*.277)+Y*(j*.334)
            rod(s,"ash",h-.081*Z,h+.064*Z,.031,6)
    radial_set(s,"inclined-damper",par)
    s=skin()
    # Receiver ring: 1 m free stroke from the central striking pin.
    section(s,["ash","ss","mill","ss","steel","steel","mill","ash"],
        [(1.411,-4.329),(1.829,-4.329),(1.829,-4.238),(1.777,-4.238),
         (1.777,-3.612),(1.823,-3.612),(1.823,-3.484),(1.411,-3.484)],144)
    for j in range(48):
        a=tau*j/48
        p=pol(a,1.615,-3.491)
        rod(s,"satin",p,p+.026*Z,.041,6)
    for z in (-4.114,-3.753):
        ring(s,"ink",1.414,z,.013,144)
    finish(s,"bumper-ring",par)
    s=skin()
    for i in (-1,1):
        p=pt(.502*i,-1.681,-3.891)
        q=pt(.503*i,-4.414,-3.891)
        unit(s,p,q,.629)
        box(s,"mill",(.511*i,-4.51,-4.103),(.427,.301,.862),bevel=.032)
    radial_set(s,"horizontal-pair",par,4,origin,Q/2)
    s=skin()
    drum(s,"slate",4.936,-4.732,-4.306,168,origin,.039)
    for i in range(4):
        a=Q*i+Q/2
        beam(s,"zinc",pol(a,1.671,-4.651),pol(a,7.423,-5.57),.719,.429)
        for k in (-.206,.206):
            beam(s,"steel",pol(a,1.67,-4.65+k),pol(a,7.423,-5.57+k),.778,.068)
    for j in range(24):
        a=j*tau/24
        p=pol(a,2.681,-4.265)
        box(s,"brass-trim",p,(.312,.315,.129),a,.022)
        drum(s,"stripe",.121,-4.201,-4.171,28,(p.x,p.y,0))
    finish(s,"reaction-deck",par)

# Assembly: tuning
def tuning(root):
    palette()
    def flange(s,p,q,w,h):
        for k in (-1,1):
            beam(s,"ss",p+Z*h*k/2,q+Z*h*k/2,w,.061)
            beam(s,"mill",p+X*w*k*.33,q+X*w*k*.33,.053,h)
    # FL91 tuning yokes gather the strands below the FL92 anchorage.
    s=skin()
    for z in (el(91),el(92)):
        for r,x,w,h in ((5.25,0,.46,.797),(1.47,0,.292,.554)):
            p=pt(-5.25,-r,z)
            q=pt(5.25,-r,z)
            for a in (-1,1):
                beam(s,"steel",p+Z*(a*h/2),q+Z*(a*h/2),w,.067)
            beam(s,"mill",p,q,.108,h)
        p=pt(1.47,-3.842,z)
        q=pt(3.842,-1.47,z)
        beam(s,"ss",p,q,.442,.578)
    for i in (-1,1):
        p=pt(1.47*i,-3.842,el(91)+.09)
        q=pt(.18*i,-1.47,el(92)-.09)
        beam(s,"steel",p,q,.317,.355)
    radial_set(s,"tuning-grid",root)
    s=skin()
    for i in (-1,1):
        a=pt(i*.462,-2.976,el(91))
        for z in (-.179,.179):
            beam(s,"steel",a+Z*z,pt(i*1.62,-2.976,el(91)+z),.369,.061)
        box(s,"satin",a,(.81,.461,.321))
        p=a+Y*(i*.119)
        q=pt(i*.918,-2.976+i*.193,el(92))
        beam(s,"zinc",p,q,.168,.15)
        for j in (-1,1):
            p=pt(i*.312,-2.976+.189*j,el(91))
            drum(s,"ss",.064,-.249,.26,8,p)
            drum(s,"zinc",.038,.251,.299,6,p)
        for z in (el(92)+.499,el(92)+.809):
            u=pt(0,-2.976+i*.351,z)
            flange(s,u-.984*X,u+.984*X,.27,.301)
            box(s,"satin",u,(2.089,.259,.211))
        for x in (-.839,.839):
            box(s,"mill",(x,-2.976+i*.351,el(92)+.34),(.189,.201,1.44))
    for j in range(4):
        p=pt((j-1.5)*.107*1.94,-2.976-(.062 if j%2 else -.062),el(92))
        for r,z,w,c in ((.084,-.296,.73,"steel"),(.09,.593,.939,"ss"),(.104,.936,1.024,"ash"),
                        (.096,1.022,1.202,"mill"),(.084,1.172,1.259,"satin")):
            drum(s,c,r,z,w,24,p,.009)
        drum(s,"steel",.062,1.232,1.363,6,p,.003)
        for i in range(7):
            ring(s,"slate",.061,1.257+i*.015,.004,24,6,p)
        # Torque collar and weather cap
        drum(s,"mill",.073,1.338,1.393,12,p,.011)
    radial_set(s,"anchor-yoke",root,4,origin,Q/2)

# Assembly: observatory
def observatory(root):
    palette()
    ref=node("observatory",root)
    s=skin()
    for n,r in ((87,5.03),(88,4.576),(89,4.589),(90,4.583),(91,4.754),(92,4.69)):
        z=el(n)
        size=wide(z)-.287 if n<91 else 22.447 if n==91 else 11.673
        if n<92:
            well_deck(s,"night" if n<=88 else "ash",size,4.675,r,z,.2 if n!=89 else .135)
        else:round_cut(s,"zinc",r,size,z-.2,z)
        if n in (88,89):
            annulus(s,"brass-trim",r-.021,r+.077,z-.301,z+.0017,144)
            annulus(s,"cove",r+.028,r+.107,z-.766,z-.292,144)
            annulus(s,"ceiling",r+.031,r+.135,z-.762,z-.688,144)
            # Dark stone rounds and a viewing balustrade around the central opening.
            annulus(s,"joint",r+.076,6.811,z,z+.001,200)
            for j in range(50):
                a=j*tau/50+.001
                b=(j+1)*tau/50-.001
                section(s,["basalt"],[(r+.076,z),(6.814,z),(6.814,z+.0017),(r+.076,z+.0017)],4,(a,b))
            ring(s,"ss",r+.427,z-.013,.0149,144)
            circular_barrier(s,r+.19,z+.0017)
    annulus(s,"steel",4.63,4.84,385.87,386.314,144)
    for r,k,w in ((4.63,"stripe",.1),(4.78,"mill",.16),(5.34,"ceiling",.139)):
        annulus(s,k,r,r+w,385.823,385.988,144)
    finish(s,"observation-floors",ref)
    s=skin()
    for i in (-1,1):
        for z in (el(88),el(89)):
            for j in range(4):
                a=i*(2.732+j*.813)
                b=a+i*.798
                d=11.451
                box(s,"night",((a+b)/2,-d,z+1.984),(.798,.121,3.95))
                box(s,"alloy",(a,-d-.087,z+1.924),(.024,.115,3.842))
            for y in range(4):
                box(s,"mahogany",(i*2.646,-6.932-y*1.271,z+1.937),(.156,1.256,3.832))
                box(s,"alloy",(i*2.549,-6.315-y*1.271,z+1.957),(.097,.023,3.872))
            if i==1:box(s,"ash",(0,-9.102,z+3.62),(5.424,5.303,.302))
            for x in (-.44,.437):
                box(s,"stripe",(i*(1.512+x),-8.95,z+3.451),(.036,5.086,.066))
            box(s,"cove",(i*2.683,-11.458,z+1.883),(.455,.331,3.812))
            box(s,"alloy",(i*2.698,-11.606,z+1.925),(.102,.091,3.839))
    # Mirror facets stop on both sides of the four gallery openings.
    for j in range(-5,5):
        a=Q*.5+j*D*4.714
        b=a+D*4.69
        for z,w in ((374.1,377.911),(378.035,381.744),(382.21,385.838)):
            p=pol(a,6.481,z)
            q=pol(b,6.481,z)
            u=pol(a,6.881,w)
            v=pol(b,6.881,w)
            pane(s,"night",p,q,u,v,.064)
            pane(s,"cove",p,q,u,v,.02,-.064)
            v0=p+pol(a,-.087)
            v1=u+pol(a,-.087)
            rod(s,"mill",v0,v1,.021,8)
            for f in (.02,.972):
                beam(s,"ss",v0.lerp(v1,f),q.lerp(v,f)-pol(b,.087),.065,.042)
    for k in (88,89):
        z=el(k)
        box(s,"cove",(0,-11.498,z+3.611),(5.541,.51,.777))
        box(s,"night",(0,-11.707,z+3.579),(5.271,.241,.579))
        lettering(s,"stripe","WIND_DAMPER",pt(0,-11.861,z+3.594),X,Z,.237,.057,.901)
        for i in (-1,1):
            for x in (6.932,8.366,9.8):
                box(s,"cove",(i*x,-11.47,z+1.997),(1.413,.717,3.965))
                box(s,"bronzed",(i*x,-11.84,z+1.986),(1.317,.173,3.855))
    radial_set(s,"damper-gallery",ref)

# Assembly: panorama
def panorama(root):
    palette()
    ref=node("sky-gallery",root,(0,0,el(89)))
    s=skin()
    # Return-window rooms at two opposite stepped corners. The inner mosaic
    # is polished to pick up the uninterrupted verticals reflected downwards.
    for i in range(6):
        for j in range(6):
            x=17.816+j*1.026
            y=-17.816-i*1.026
            if (i==5 or j==5) and i+j>8:continue
            box(s,"silvered",(x,y,.009),(1.022,1.022,.018))
            box(s,"ice",(x,y,.025),(1.021,1.021,.013))
    for j in range(8):
        p=pt(17.301+j*1.026,-20.164,-.029)
        box(s,"satin",p,(.022,5.725,.118))
    item=finish(s,"mirrored-corner",ref)
    repeat(item,ref,az=pi)
    s=skin()
    # Downlit ceiling and the parapet rail set inboard of the sloping glass.
    for j in range(8):
        x=(j-3.5)*3.826
        end=25.237 if abs(x)<20 else 20.281
        box(s,"ash",(x,-(end+11.57)*.5,3.723),(3.812,end-11.57,.286))
        for k in range(5):
            r=12.551+k*2.841
            box(s,"satin",(x,-r,3.564),(2.033,.24,.057))
            box(s,"ceiling",(x,-r,3.531),(1.888,.155,.019))
            for i in (-1,1):
                x1=x+i*1.538
                drum(s,"mill",.105,3.468,3.612,20,(x1,-r,0))
                drum(s,"ceiling",.079,3.446,3.492,20,(x1,-r,0))
    for i in (-1,1):
        box(s,"silvered",(i*19.089,-17.207,3.797),(7.514,11.426,.283))
        box(s,"silvered",(i*17.802,-24.075,3.797),(5.137,2.32,.284))
        box(s,"ss",(i*11.25,-21.249,1.823),(1.759,2.125,3.644),bevel=.091)
        for k in range(7):
            box(s,"pearl",(i*11.25,-20.181,.272+.509*k),(1.613,.035,.493))
        box(s,"mill",(i*11.25,-21.25,.132),(1.788,2.142,.266),bevel=.056)
        for x in (-.586,.586):
            box(s,"ceiling",(i*11.25+x,-20.145,2.011),(.021,.066,3.164))
    A=stepside(wide(el(89)),4.675)
    for g,n in enumerate((27,2,2,2,2)):
        p=pt(*A[g],0)
        q=pt(*(A[g+1] if g<4 else (-A[0][1],A[0][0])),0)
        t=(q-p).normalized()
        out=t.cross(Z)
        for i in range(n):
            a=p.lerp(q,i/n)
            b=p.lerp(q,(i+1)/n)
            v=a-out*.179
            w=b-out*.179
            stile(s,"satin",v,v+.304*out+3.81*Z,t,out,.121,.139,.029)
            u=(a+b)/2
            beam(s,"pearl",v,w,.347,.127)
            beam(s,"satin",v+Z*.917,w+Z*.917,.21,.14)
            beam(s,"ss",v+Z*.981,w+Z*.981,.16,.029)
            if not g and i in (3,6,14,23):
                for side in (-1,1):
                    box(s,"mill",u+X*(.361*side)+Z*.995-.301*out,(.031,.119,.176))
                box(s,"sole",u+.948*Z-.334*out,(.923,.207,.047))
                box(s,"ink",u+1.073*Z-.338*out,(.871,.282,.055),tilt=.441)
                for k in range(5):
                    box(s,"transom",u+X*(k-2)*.164+1.107*Z-.345*out,(.122,.189,.012),tilt=.441)
    radial_set(s,"window-rail",ref)
    s=skin()
    # Pair of observation lifts. Metallic door leaf joints and status display.
    for i in (-1,1):
        p=pt(7.861+i*1.675,-12.197,1.464)
        box(s,"bronzed",p,(1.892,.498,2.961))
        for k in (-1,1):
            box(s,"ss",p+X*(.348*k)-.297*Y,(.681,.118,2.919))
            box(s,"mill",p+X*(.789*k)-.288*Y,(.156,.267,2.988))
        box(s,"terrazzo",p+Z*1.706,(2.182,.421,.508))
        for j in range(3):
            box(s,"sand",(7.868+i*(.746+j*1.196),-11.868,3.516),(.445,.829,.194))
    for j in range(9):
        box(s,"terrazzo",(7.861,-12.199,.197+j*.39),(1.402,.628,.377))
    box(s,"sole",(7.861,-12.549,2.28),(.836,.115,.412),bevel=.029)
    lettering(s,"stripe","89",pt(7.861,-12.629,2.292),X,Z,.18)
    for i in (-1,1):
        p=pt(7.861+i*.459,-12.741,1.334)
        wheel(s,"ash",p,X,0,.157,-.273,.021)
        wheel(s,"ss",p,X,0,.078,.013,.056)
        wheel(s,"lime",p,X,.057,.064,.045,.063)
    item=finish(s,"observatory-lifts",ref)
    repeat(item,ref,az=pi)
    s=skin()
    for j in range(2):
        for k in range(13):
            x=(k-6)*1.398
            box(s,"ash",(x,-16.553-j*1.023,-.006),(1.39,1.018,.015))
    for i in (-1,1):
        for j in range(2):
            x=i*6.325
            r=18.235-j*3.673
            for sgn in (-1,1):
                box(s,"bronzed",(x+sgn*1.285,-r,.253),(.162,1.147,.462),bevel=.058)
            for k in range(7):
                box(s,"mahogany",(x,-r+(k-3)*.157,.474),(3.071,.145,.103),bevel=.029)
    radial_set(s,"gallery-benches",ref)

# Assembly: terrace
def terrace(root):
    palette()
    par=node("outdoor-deck",root)
    s=skin()
    # Shoulder between levels 90 and 91. Inset infill behind the large return.
    for k in range(4):
        a=Q*k
        z=388.481
        box(s,"tinted",pol(a,22.389,z),(35.597,.182,4.182),a)
        corners=stepside(22.389,4.675)+[(22.389,-17.714)]
        for (x,y),(u,v) in zip(corners[1:],corners[2:]):
            p=pol(a,-y,z,x)
            q=pol(a,-v,z,u)
            pane(s,"tinted",p-2.091*Z,q-2.091*Z,p+2.091*Z,q+2.091*Z,.132)
            rod(s,"ss",p-Z*2.095,p+Z*2.09,.081,14)
        for j in range(27):
            x=(j-13)*1.32
            box(s,"mill",pol(a,22.574,z,x),(.104,.261,4.177),a)
            for h in (z+.922,z+1.921):
                box(s,"ss",pol(a,22.541,h,x), (1.317,.308,.179),a)
        for i in range(17):
            x=(i-8)*2.116
            box(s,"transom",pol(a,24.261,388.571,x),(2.113,3.649,.163),a)
            beam(s,"slate",pol(a,25.161,z,x),pol(a,22.271,z+2.24,x),.168,.268)
    finish(s,"deck-shoulder",par)
    s=skin()
    # The outdoor fence follows the two offsets at each corner.
    z=el(91)
    for k in range(4):
        a=Q*k
        p=stepside(22.331,4.675)
        for j in range(5):
            x,y=p[j]
            w,t=p[j+1] if j<4 else (-p[0][1],p[0][0])
            l=pol(a,-y,z,x)
            r=pol(a,-t,z,w)
            n=31 if not j else 2
            for g in range(n):
                h=l.lerp(r,g/n)
                v=l.lerp(r,(g+1)/n)
                rod(s,"satin",h,h+Z*2.817,.046,16)
                drum(s,"mill",.102,0,.109,18,h,.019)
                for d in (.122,.632,.931,1.13,2.439,2.801):
                    rod(s,"ss",h+Z*d,v+Z*d,.024 if d!=1.13 else .046,12)
                for u in range(1,7):
                    f=h.lerp(v,u/7)
                    rod(s,"fence",f+.127*Z,f+2.791*Z,.006,7)
                beam(s,"transom",h+.01*Z,v+.01*Z,.22,.196)
        for j in range(24):
            x=(j-11.5)*1.406
            for g in range(7):
                box(s,"slate" if (j+g)%7 else "joint",pol(a,14.892+g*1.072,z-.008,x),
                    (1.401,1.068,.019),a)
    finish(s,"observation-fence",par)
    s=skin()
    for k in range(8):
        x=(k-3.5)*3.333
        p=pt(x,-20.892,z)
        drum(s,"mill",.231,.003,.051,36,p,.016)
        drum(s,"ss",.097,.031,1.307,18,p,.018)
        for i in (-1,1):
            q=p+X*(i*.086)+1.347*Z
            rod(s,"slate",q-.134*Y,q+.123*Y,.074,28)
            rod(s,"zinc",q-.199*Y,q-.134*Y,.083,28)
            rod(s,"tinted",q-.204*Y,q-.195*Y,.064,24)
            rod(s,"sole",q+.119*Y,q+.165*Y,.043,24)
        box(s,"ss",p+Z*1.267,(.422,.185,.183),bevel=.069)
    obj=finish(s,"telescopes",par)
    repeat(obj,par,az=pi)
    # Ring around the service core above the drum and two opposing access doors.
    s=skin()
    for f in (91,92,93,94):
        z=el(f)
        w=el(f+1)
        for i in range(18):
            x=(i-8.5)*1.327
            if f==91 and abs(x)<1.32:continue
            box(s,"inset",(x,-11.848,(z+w)/2),(1.317,.126,w-z-.024))
            box(s,"ss",(x-.659,-11.913,(z+w)/2),(.065,.235,w-z))
            for j in range(16):
                h=z+(j+.5)*(w-z)/16
                box(s,"fence" if i%6 else "mill",(x,-11.998,h),(1.285,.155,.059),tilt=.337)
        for v in (-1,1) if f!=94 else ():
            for k in range(5):
                x=v*(6.193+k*1.383)
                m=12.318+(w-el(91))*.051
                a=pt(x-.687,-m+.174,z)
                b=pt(x+.687,-m+.174,z)
                c=pt(x-.687,-m,w)
                d=pt(x+.687,-m,w)
                for h in range(3):
                    sheet(s,"jade" if h else "teal",a,b,c,d,h/3,(h+1)/3,.015,.043)
                    sheet(s,"satin",a,b,c,d,h/3,h/3+.022,0,.128,.042)
                stile(s,"ss",a,c,X,-Y,.081,.126,.033)
            x=v*5.565
            box(s,"lagoon",(x,-10.372,(z+w)/2),(.092,5.529,w-z-.028))
        if f>=92:
            box(s,"transom",(5.9437,-5.9437,w-.132),(11.8874,11.8874,.246))
    z=el(91)
    for i in (-1,1):
        box(s,"smoke",(i*1.885,-11.929,z+1.501),(1.277,.042,2.967))
        for v in (-.641,.641):
            box(s,"satin",(i*(1.873+v),-11.962,z+1.501),(.068,.129,2.997))
    box(s,"sole",(0,-11.936,z+3.131),(3.816,.319,.506))
    lettering(s,"stripe","91",pt(0,-12.117,z+3.124),X,Z,.226)
    # The floor is kept clear of through-slabs behind this opening.
    box(s,"slate",(0,-8.698,z+3.144),(4.37,6.427,.307))
    for v in (-1,1):
        box(s,"ash",(v*2.163,-8.784,z+1.612),(.161,6.261,3.226))
    box(s,"mill",(0,-5.929,z+1.642),(4.416,.118,3.289))
    radial_set(s,"mechanical-crown",par)

# Assembly: rooftop
def rooftop(root):
    palette()
    root=node("pinnacle-frame",root)
    s=skin()
    # Vertical X aerials on the corner service structures.
    z=el(94)+.783
    for i in (-1,1):
        x=i*8.81
        for j in range(3):
            box(s,"mill",(x,-12.927,z-.259-j*.627),(8.132,1.345,.135))
            box(s,"pearl",(x,-13.677,z-.296-j*.627),(8.132,.399,.074))
        for j in range(6):
            x0=x+(j-2.5)*1.306
            box(s,"tian",(x0,-12.946,z+.737),(1.298,.083,1.396))
            box(s,"satin",(x0,-12.913,z+1.836),(1.298,.097,.781))
            box(s,"ss",(x0-.65,-12.967,z+1.057),(.081,.164,2.182))
        box(s,"mill",(x,-12.244,z+2.239),(7.879,1.644,.241))
    box(s,"steel",(0,-11.95,z+1.391),(10.998,.406,.427))
    for j in range(2):
        box(s,"sill",(0,-11.904,z-.291-j*.242),(10.218,.322,.177))
    for i in (-1,1):
        box(s,"sill",(8.811*i,-9.426,z+2.171),(7.882,5.014,.152))
    radial_set(s,"lantern-cornice",root)
    s=skin()
    for i in range(4):
        a=i*Q
        p=pol(a,9.89,el(95)-.811,9.89)
        # Individual ring frames, junction boxes and standoff clamps.
        for j in range(2):
            t=a+j*Q
            h=ort(t)
            n=pol(t)
            for k in range(4):
                b=p+n*1.818+h*(k-1.5)*1.236
                rod(s,"sole",b,b+6.142*Z,.09,17)
                for z in (1.613,3.811,6.096):
                    d=b+Z*z
                    rod(s,"zinc",d-h*.992,d+h*.992,.077,16)
                    box(s,"mill",d,(.268,.292,.266),t,.022)
                    for u in (-.181,.181):
                        rod(s,"steel",d+u*h,d+u*h+.242*n,.055,14)
                        rod(s,"ink",d+u*h+.227*n,d+u*h+.284*n,.1,14)
            for k in (-1,1):
                v=p+n*1.818+h*(k*1.854)
                beam(s,"mill",v+5.844*Z,v-n*.956+1.194*Z,.064,.081)
                for x in (-.328,0,.328):
                    rod(s,"satin",v+h*x+2.217*Z,v+h*x+5.234*Z,.013,8)
    finish(s,"corner-aerials",root)
    s=skin()
    for j in (-1,1):
        p=pt(j*5.25,-11.25,404.4)
        q=pt(j*5.25,-5.25,413.6)
        beam(s,"zinc",p,q,.817,.955)
        for h in (-1,1):
            beam(s,"ss",p+X*(h*.385),q+X*(h*.385),.115,1.024)
        for k in range(6):
            h=p.lerp(q,(k+.5)/6)
            box(s,"mill",h,(.983,1.149,.047))
        for a,b in ((95,97),(97,98),(98,99),(99,100),(100,101),(101,102)):
            z=el(a)
            w=el(b)
            r=5.25 if a<101 else 4.831
            t=5.25 if b<101 else 4.831
            p=pt(j*r,-r,z)
            q=pt(j*t,-t,w)
            beam(s,"slate",p,q,.781,.676,Y)
            h=pt(0,-t,w-.46 if b==101 else w)
            if a in (97,99):beam(s,"steel",pt(0,-r,z),q,.442,.509)
            elif a<101:beam(s,"steel",p,h,.442,.509)
            if a<101:
                beam(s,"mill",p,pt(0,-r,z),.504,.57)
    radial_set(s,"spire-outriggers",root)

# Assembly: lantern
def lantern(root):
    palette()
    par=node("upper-lantern",root)
    s=skin()
    # The exterior ribbons are cladding courses. Their spacing does not
    # follow the occupied floor datums inside this section of the tower.
    levels=[404.4,407.85,411.173,414.494,417.821,421.149,424.477,427.807,431.13,434.45]
    for n,(z,w) in enumerate(zip(levels,levels[1:])):
        r=6.942+.247*n
        t=r+.247
        for j in range(13):
            x=(j-6.5)*r/6.5
            a=pt(x,-r,z)
            b=pt(x+r/6.5,-r,z)
            p=pt((j-6.5)*t/6.5,-t,w)
            q=p+X*t/6.5
            for h,k in enumerate(("tinted",glass_key(j,n),"teal")):
                sheet(s,k,a,b,p,q,h/3,(h+1)/3,.028,.053)
                sheet(s,"pearl" if h==1 else "satin",a,b,p,q,h/3,h/3+.021,0,.114,.048)
            if j!=6 and n>1:
                for k in range(6):
                    h=.124+k*.136
                    sheet(s,"anchor",a,b,p,q,h,h+.016,.085,.071,.036)
            stile(s,"satin",a,p,X,-Y,.091,.141,.051)
            if not j:
                for i in range(3):
                    beam(s,"steel",a.lerp(p,i/3),a.lerp(p,(i+1)/3-.006),.206,.219)
        for i in (-1,1):
            gap=1.367 if n>2 and n<8 else 0
            for k in range(3):
                f=k*.209
                depth=.249+f*.69
                box(s,"bronzed",(i*((t+gap)/2),-t-depth/2,w-.841+f),(t-gap,depth+.071,.193))
                box(s,"pearl",(i*((t+gap)/2),-t-depth,w-.778+f),(t-gap+.142,.106,.044))
            if n in (1,2):
                box(s,"sole",(i*4.389,-t,w-.518),(1.446,.233,1.918))
                for j in range(8):
                    box(s,"ss",(i*4.389,-t-.169,w-.988+j*.169),(1.409,.207,.048))
    for u in (-1,1):
        for k in range(10):
            p=[]
            for j in range(24):
                t=j/23
                x=1.317+7.927*t
                a=-1.388+1.311*(1-(1-t)**2.27)
                z=434.45+a-(k+.5)*(.207+.036*(1-t))
                p.append(pt(x*u,-9.406+(k*.009),z))
            for a,b in zip(p,p[1:]):
                beam(s,"mill",a,b,.276,.191)
                beam(s,"pearl",a-.134*Y+.071*Z,b-.134*Y+.071*Z,.071,.057)
        pane(s,"bronzed",pt(min(u*1.14,u*9.254),-9.244,430.955),pt(max(u*1.14,u*9.254),-9.244,430.955),
            pt(min(u*1.14,u*9.254),-9.244,432.866 if u>0 else 434.273),
            pt(max(u*1.14,u*9.254),-9.244,434.273 if u>0 else 432.866),.372)
        box(s,"mill",(u*1.01,-9.19,431.893),(.804,.686,3.491))
    ruyi(s,pt(0,-9.728,432.217),.718)
    item=finish(s,"lantern-ruyi",par)
    repeat(item,par,az=pi)
    for k in (-1,1):repeat(item,par,az=k*Q)
    ribs=skin()
    for n,w in enumerate(levels[4:9]):
        t=6.942+.247*(n+4)
        for k in range(3):
            f=k*.209
            depth=.249+f*.69
            box(ribs,"bronzed",(0,-t-depth/2,w-.841+f),(2.738,depth+.066,.192))
            box(ribs,"pearl",(0,-t-depth,w-.778+f),(2.737,.106,.044))
    obj=finish(ribs,"lantern-rib-closures",par)
    repeat(obj,par,az=pi)
    s=skin()
    e=ort(Q*.5)
    n=e.cross(Z)
    p=n*13.463-Z*3.24
    contour=[(-.976,-2.071),(-.912,2.918),(1.593,2.918),(1.593,2.56),(1.095,1.818)]
    contour+=curve([(1.052,1.776),(1.968,.77),(2.086,-.063),(1.881,-.665),
                     (1.433,-.922),(.917,-.823),(.56,-.506),(1.173,-2.066)],10)
    for sign in (-1,1):
        center=p+e*.558*sign
        N=-n*sign
        stamp(s,"mill",center,N,[(-sign*u,v) for u,v in contour[::sign]],-.62,.047,.091)
        stamp(s,"pearl",center,N,[(-.947*sign*u,.969*v) for u,v in contour[::sign]],.042,.135,.052)
        curl(s,"olive",center+e*.148*sign+n*1.282-Z*.239,N,.555,-sign,.976)
        for j in range(3):
            beam(s,"ss",p+e*.672*sign+n*.94+Z*(2.719-j*.177),
                   p+e*.672*sign+n*(1.811-j*.113)+Z*(2.719-j*.177),.25,.066)
    for h in (-1.216,.869,2.241):
        beam(s,"casing",p-n*2.93+Z*h,p+n*.158+Z*h,.842,.337)
    for j in range(2):
        box(s,"pearl",p+Z*(2.758+j*.213), (1.702,3.934,.176),Q*.5,.032)

    radial_set(s,"lantern-scroll",par,4,(0,0,434.45))
    s=skin()
    for z,w,r,t in ((431.23,434.45,8.251,8.529),(434.45,438,8.528,8.928),
                     (438,442,8.928,9.344),(442,445.2,9.344,9.641)):
        for j in range(13):
            a=pt((j-6.5)*r/6.5,-r,z)
            b=a+X*r/6.5
            p=pt((j-6.5)*t/6.5,-t,w)
            q=p+X*t/6.5
            if w==438 and j in (2,3,5,6,7):
                sheet(s,"ink",a,b,p,q,0,1,0,.091)
                for k in range(16):
                    sheet(s,"ss",a,b,p,q,k/16,k/16+.018,.016,.119,.075)
            else:
                key="outer" if w==442 else "tian" if j%5!=4 else "lagoon"
                sheet(s,key,a,b,p,q,0,.198,.011,.038)
                sheet(s,key,a,b,p,q,.198,1,.011,.038)
                sheet(s,"satin",a,b,p,q,.178,.199,.005,.086,.024)
            stile(s,"ss",a,p,X,-Y,.087,.114,.072)
            if j==12:stile(s,"ss",b,q,X,-Y,.092,.114,.073)
        if w==434.45:continue
        for j in range(3):
            y=t+.175+.206*j
            h=w-1.36+.469*j
            box(s,"olive",(0,-y+.191,h),(2*y,.813,.458))
            box(s,"mill",(0,-y-.059,h+.122),(2*y+.141,.586,.153))
            box(s,"pearl",(0,-y-.368,h+.171),(2*y+.81,.126,.069))
    radial_set(s,"three-visor-bands",par)
    s=skin()
    for f in (96,97,98,99,100,101):
        z=el(f)
        r=min(8.847,6.867+.086*max(0,z-404.4))
        box(s,"bronzed" if f==101 else "slate",(0,0,z-.132),(r*2,r*2,.264))
    box(s,"fence",(0,0,445.074),(19.698,19.698,.252))
    finish(s,"tower-top-decks",par)

# Assembly: garden
def garden(root):
    palette()
    # Upper garden plan: an offset lift lobby, flanking service rooms,
    # perimeter seating and a small dais beside the south window.
    par=node("secret-garden",root,(0,0,438))
    s=skin()
    for k in range(2):
        x=5.537*(-1 if k else 1)
        box(s,"marble",(x,1.393,1.533),(3.137,10.631,3.022))
        box(s,"terrazzo",(x,-4.026,1.549),(3.139,.273,3.051),bevel=.072)
        box(s,"alloy",(x,-4.217,.222),(3.18,.187,.391))
        for j in range(19):
            box(s,"bronzed",(x+(j-9)*.161,-4.198,1.578),(.041,.087,2.799))
        box(s,"ss",(x,-4.221,2.904),(3.261,.164,.178))
        for a in (-1,1):
            box(s,"ceiling",(x+a*1.315,-4.242,1.661),(.034,.094,2.299))
    box(s,"alabaster",(0,4.935,1.514),(8.946,3.371,3.015))
    box(s,"basalt",(0,-.473,1.65),(4.297,6.827,3.275))
    for j in range(6):
        box(s,"alloy",((j-2.5)*.693,-3.939,1.474),(.676,.173,2.97))
    for j in (-1,1):
        box(s,"smoke",(j*.629,-4.161,1.321),(1.25,.187,2.611))
        box(s,"bronzed",(j*.598,-4.039,1.323),(1.166,.068,2.544))
        for i in (-1,1):box(s,"ss",(j*.629+i*.623,-4.173,1.321),(.052,.297,2.666))
        box(s,"mill",(j*1.681,-4.083,1.262),(.156,.141,.466),bevel=.028)
    box(s,"mahogany",(0,-4.149,2.921),(2.593,.328,.486))
    lettering(s,"alloy","101",pt(0,-4.343,2.932),X,Z,.182,.05)
    for j in range(24):
        y=(j-11.5)*.731
        for i in (-1,1):
            box(s,"sand" if (j+5*i)%9 else "terrazzo",(i*4.381,y,.008),(8.751,.727,.016))
    box(s,"alabaster",(0,0,3.191),(17.902,17.902,.184))
    for j in range(4):
        a=j*Q
        box(s,"stripe",pol(a,8.31,3.062),(16.617,.121,.096),a)
        for k in range(9):
            p=pol(a,7.728,3.023,(k-4)*1.786)
            drum(s,"ss",.126,0,.089,20,p)
            drum(s,"ceiling",.089,-.009,.003,24,p)
    for r,h,k in ((1.446,.104,"mill"),(1.377,.145,"alloy"),(1.355,.154,"terrazzo")):
        drum(s,k,r,.012,h,96,(0,-7.499,0),.014)
    lettering(s,"alloy","TAIPEI_101",pt(0,-8.815,1.793),-X,Z,.138,.052)
    lettering(s,"alloy","508_M",pt(0,-8.816,1.515),-X,Z,.091,.051)
    finish(s,"secret-garden-foyer",par)
    s=skin()
    for i in (-1,1):
        for j in (-1,1):
            p=pt(i*.417,j*.344,0)
            box(s,"sand",p+Z*.354,(.046,.046,.71),bevel=.008)
            q=pt(i*.994,0,.0)
            for k in (-1,1):
                rod(s,"bronzed",q+pt(k*.241,j*.222,.016),q+pt(k*.17,j*.196,.424),.015,10)
        box(s,"garden",(i*.994,0,.466),(.456,.515,.119),bevel=.048)
        for k in range(9):
            x=.212+.037*sin(pi*(k+.5)/9)
            p=pt(i*(.994+x),(k-4)*.055,.474)
            beam(s,"garden",p,p+pt(i*.038,0,.365),.054,.06)
        box(s,"garden",(i*1.274,0,.827),(.064,.518,.074),bevel=.028)
    box(s,"terrazzo",(0,0,.732),(.931,.771,.056),bevel=.016)
    drum(s,"pearl",.107,.765,.917,36,origin,.014)
    turn(s,"ss",[(.109,.765),(.12,.886),(.091,.942),(.082,.942),(.08,.904)],32)
    # Radial sprays with staggered petals, leaves and a recessed corolla.
    for i in range(29):
        a=2.39996*i
        r=.046*sqrt(i)
        p=pol(a,r,1.18-.009*i+.033*sin(i*7))
        q=pol(a,.034,.834)
        rod(s,"foliage3",q,p,.004,7)
        for j in range(2):
            u=p.lerp(q,.16+.285*j)
            v=u+pol(a+j*1.89,.103,.014)
            h=ort(a+j*1.89)*.032
            solid(s,"foliage4",[u,u.lerp(v,.47)+h,v,u.lerp(v,.47)-h])
        key=("rose","peach","alabaster","blossom")[i%4]
        for j in range(6):
            b=a+tau*j/6
            c=p+pol(b,.028,.013)
            u=ort(b)
            v=pol(b,.024,.029)
            # Double-sided petals with a folded midrib.
            wing=c-u*.022
            d=c+u*.022
            for l in (-1,1):
                h=c+Z*(.003*l)
                for g in ((p,wing,h),(wing,c+v,h),(c+v,d,h),(d,p,h)):
                    solid(s,key,list(g[::l]))
        oval(s,"oyster",p+.028*Z,(.018,.019,.016),10,5)
    item=finish(s,"flower-table",par,(0,-7.423,.154))
    for k in (-1,1):
        for j in (-1,1):
            repeat(item,par,(k*4.183,j*7.418,.016),k*.133)
    s=skin()
    entries=[]
    for j in range(4):
        for k in (-1,1):
            p=pol(j*Q,7.69,.016,k*6.364)
            drum(s,"bronzed",.359,0,.498,36,p,.046)
            drum(s,"basalt",.32,.479,.505,32,p)
            ring(s,"brass-trim",.348,.426,.014,32,6,p)
            entries.append((p.x,p.y,.517,2.063,j+k,True))
    finish(s,"garden-planters",par)
    grove(par,entries,3)

# Assembly: skywalk
def skywalk(root):
    palette()
    par=node("sky-walk",root)
    s=skin()
    for k in range(4):
        a=k*Q
        for j in range(15):
            z=445.774+.798*j
            r=4.533-.018*j
            for i in range(8):
                p=pol(a,r,z-.391,(i-3.5)*r/4)
                box(s,"mill" if j%6 else "ss",p,(r/4-.009,.14,.799),a)
            box(s,"fence",pol(a,r+.227,z),(2*r+1.098,.74,.068),a)
            box(s,"pearl",pol(a,r+.589,z),(2*r+1.216,.085,.055),a)
        for j in range(10):
            z=449.132+.227*j
            box(s,"sole",pol(a,4.829,z),(4.716,.395,.228),a)
            box(s,"satin",pol(a,5.089,z),(4.86,.519,.05),a,tilt=.408)
        for i in (-1,1):
            box(s,"steel",pol(a,4.957,450.143,i*2.281),(.071,.599,2.27),a)
        for j in range(3):
            p=pol(a,8.327,445.314+j*.284)
            rod(s,"mill",p-8.316*ort(a),p+8.316*ort(a),.027,12)
        for j in range(13):
            p=pol(a,8.327,445.2,(j-6)*1.387)
            rod(s,"ss",p,p+.966*Z,.036,12)
            if j%3==1:
                box(s,"sole",p+Z*.251,(.349,.288,.371),a,.058)
                rod(s,"steel",p-.103*Z+.311*Z,p+Z*.571,.105,16)
                drum(s,"stop",.097,.569,.728,20,p,.026)
        p=pol(a,3.753,457.751,3.753)
        box(s,"mill",p,(1.128,1.125,4.113),a)
        for j in range(7):
            box(s,"ss",p+Z*(j*.427-1.587),(1.331,1.331,.081),a)
    finish(s,"louvred-penthouse",par)
    s=skin()
    # Walkway at the nominal 460 m level. The eight stepped rings cover
    # only the underside. The interior deck remains open to the sky.
    drum(s,"slate",3.957,456.913,459.867,112)
    for j in range(8):
        r=3.849+3.373*sqrt(j/7)
        z=457.206+.379*j
        section(s,["ink","mill","pearl","silvered","satin","ash"],
            [(3.419,z-.207),(r-.082,z-.207),(r,z-.124),(r,z-.037),(r-.064,z),(3.419,z)],144)
    deck=skin()
    annulus(deck,"fence",2.117,7.215,459.848,460,192)
    finish(deck,"deck-at-460",par,az=.00271)
    for j in range(120):
        a=j*tau/120
        b=(j+1)*tau/120
        for k in range(4):
            r=2.172+k*1.207
            section(s,["satin" if j%9 else "mill"],[(r,459.992),(r+1.199,459.992),
                     (r+1.199,460.0014),(r,460.0014)],2,(a+.0007,b-.0007))
        if j%3==0:
            p=pol(a,7.122,460)
            rod(s,"ss",p,p+Z*1.221,.032,16)
            drum(s,"steel",.122,0,.072,18,p,.016)
        if j%2==0:
            beam(s,"mill",pol(a,4.38,456.49),pol(a,7.019,459.898),.082,.176)
    for h in (0,.177,.367,.558,.731,.985,1.199):
        ring(s,"ss",7.122,460+h,.059 if h==1.199 else .024,192)
    for j in range(4):
        a=j*Q
        for i in range(5):
            p=pol(a,6.249,460.101,(i-2)*.372)
            box(s,"ash",p,(.333,.392,.243),a,.039)
            rod(s,"mill",p,p+Z*.217,.072,16)
    # Wind instrument at the dish rim
    p=pol(Q,6.842,460)
    rod(s,"ss",p,p+Z*4.251,.027,10)
    for j in range(3):
        t=p+Z*4.181
        q=t+pol(j*tau/3,.339)
        rod(s,"steel",t,q,.023,10)
        oval(s,"ink",q,(.12,.09,.115),16,9)
        rod(s,"mill",p+2.608*Z,p+pol(j*tau/3,.717),.014,8)
    finish(s,"saucer",par)
    s=skin()
    # Enclose the plinth of the square mast up to the start of the taper.
    for i in (-1,1):
        box(s,"tinted",(i*1.589,-2.179,461.52),(1.191,.193,3.079))
        box(s,"smoke",(i*1.422,-2.281,461.151),(.961,.082,2.266))
        for h in (-1,1):
            box(s,"satin",(i*1.412+h*.49,-2.334,461.177),(.069,.118,2.333))
        box(s,"steel",(i*.933,-.342,461.159),(.112,3.917,2.319))
    box(s,"mill",(0,-2.186,462.731),(2.049,.182,.784))
    box(s,"fence",(0,0,463.021),(4.326,4.327,.227))
    finish(s,"sky-walk-door",par)
    s=skin()
    for k in (1,2,3):
        a=k*Q
        box(s,"mill",pol(a,2.117,461.477),(4.307,.113,3.118),a)
        for j in range(6):
            box(s,"pearl",pol(a,2.187,461.477,(j-2.5)*.698),(.686,.083,3.118),a)
    finish(s,"mast-base",par)

# Assembly: aerial
def aerial(root):
    palette()
    par=node("roof-needle",root)
    s=skin()
    # Square pin, four posts and diagonal bracing. The lower web is partly
    # concealed in the louvred enclosure, and is editable independently.
    levels=[445.2,448,451.111,454.143,457.129,460,463.032]+[463.032+i*2.4758 for i in range(1,11)]
    levels.extend([487.79+1.737*j for j in range(1,10)]+[505.13])
    def mast_r(z):
        return 1.311 if z>=487.79 else 1.968+.0265*(463.032-max(463.032,z))
    for i,(z,w) in enumerate(zip(levels,levels[1:])):
        r,t=mast_r(z)-.222,mast_r(w)-.222
        a=pt(-r,-r,z)
        b=pt(r,-r,z)
        p=pt(-t,-t,w)
        q=pt(t,-t,w)
        beam(s,"mill",a,p,.271,.264,Y)
        for d in (-.121,.121):
            beam(s,"ss",a+Y*d,p+Y*d,.306,.045,Y)
        beam(s,"fence",a,b,.221,.245)
        if i%2:beam(s,"steel",a,q,.161,.147)
        else:beam(s,"steel",b,p,.161,.147)
    radial_set(s,"pinnacle-steel",par)
    s=skin()
    # Two auxiliary TMDs. Their size and supports are illustrative; the
    # construction record gives the masses but does not show the casings.
    for z in (-1.25,1.23):
        box(s,"mill",(0,0,z),(1.851,1.853,.17))
    for i in (-1,1):
        for j in (-1,1):
            p=pt(.674*i,.674*j,0)
            rod(s,"sling",p-.44*Z,p+1.211*Z,.037,15)
            beam(s,"ss",p-.852*Z,p-.375*Z,.082,.118)
    for k in range(6):
        drum(s,"bronzed",.741,-.623+.088*k,-.537+.088*k,48,origin,.009)
    for k in range(4):
        a=Q*k
        p=pol(a,.941,-1.182)
        q=pol(a,.623,-.622)
        rod(s,"satin",p,q,.052,16)
        rod(s,"sling",p,p.lerp(q,.676),.093,18)
    item=finish(s,"pinnacle-damper",par,(0,0,483.014),tonnes=6)
    repeat(item,par,(0,0,496.391))
    s=skin()
    for i in range(19):
        z=463.032+i*24.758/19
        w=z+24.758/19
        r,t=mast_r(z),mast_r(w)
        a=pt(-r,-r,z)
        b=pt(r,-r,z)
        p=pt(-t,-t,w)
        q=pt(t,-t,w)
        for j in range(2):
            u=a.lerp(b,j/2)
            v=p.lerp(q,j/2)
            sheet(s,"mast",u,a.lerp(b,(j+1)/2),v,p.lerp(q,(j+1)/2),0,1,.012,.067)
            stile(s,"fence",u,v,X,-Y,.052,.172,.067)
            if not j:stile(s,"mill",u,v,X,-Y,.073,.221,.094)
        sheet(s,"fence",a,b,p,q,0,.032,0,.157,.089)
    for k in range(9):
        z=487.79+k*1.737
        for j in (-1,1):
            box(s,"mast",(j*.654,-1.26,z+.914),(1.287,.121,1.753))
            box(s,"fence",(j*1.287,-1.314,z+.914),(.073,.123,1.754))
        box(s,"mill",(0,-1.346,z+.914),(.071,.11,1.75))
        for j in range(4):
            x=(j-1.5)*.683
            p=pt(x,-1.661,z+.191)
            beam(s,"fence",p,p+.273*Z,.093,.096)
            v=p+.237*Z
            w=v+pt(0,-.194,.161)
            rod(s,"mill",v,w,.117,16)
            rod(s,"clear",w,w+pt(0,-.028,.029),.096,20)
            box(s,"steel",p+Z*.501,(.652,.164,.079))
    radial_set(s,"needle-skins",par)
    s=skin()
    for i in range(9):
        z=487.79+i*1.737
        section(s,["ink","mill","pearl","ss"],[(1.108,z-.258),(2.062,z-.258),
             (2.062,z+.172),(1.108,z+.172)],96)
        ring(s,"ss",2.06,z+.143,.032,96)
        for j in (-1,1):
            for k in (-1,1):
                p=pt(.372*j,-1.562*k,z+.229)
                rod(s,"steel",p,p+Z*1.421,.035,12)
    for k in (-1,1):
        p=pt(k*1.657,-.196,487.706)
        for j in (-1,1):
            q=p+Y*(j*.313)
            rod(s,"fence",q,q+Z*17.333,.031,14)
        for j in range(57):
            q=p+Z*(.164+j*.303)
            rod(s,"mill",q-.318*Y,q+.318*Y,.029,14)
    finish(s,"service-rings",par)
    s=skin()
    for j in range(4):
        a=Q*j
        box(s,"mast",pol(a,1.316,504.179),(2.694,.139,1.983),a)
        for t in (-1,1):
            box(s,"sole",pol(a,1.401,504.315,.61*t),(.977,.146,.706),a)
            for g in range(8):
                box(s,"ss",pol(a,1.515,504.019+.081*g,.61*t),(.983,.129,.029),a,tilt=.364)
        box(s,"satin",pol(a,1.344,505.198),(2.959,.31,.106),a)
    box(s,"mill",(0,0,505.261),(2.748,2.748,.18))
    for r,z,w,k in ((1.072,505.234,505.641,"fence"),(1.143,505.627,505.831,"mill"),
                    (.919,505.749,506.233,"ss"),(.848,506.193,506.553,"silvered"),
                    (.478,506.47,506.708,"stop"),(.022,506.632,508,"steel")):
        drum(s,k,r,z,w,56,origin,.036 if r>.13 else 0)
    for j in range(8):
        p=pol(j*Q/2,1.051,505.754)
        q=pol(j*Q/2,1.576,505.914)
        rod(s,"mill",p,q,.089,16)
        rod(s,"ss",q,p.lerp(q,1.073),.166,20)
        rod(s,"stop",p.lerp(q,1.071),p.lerp(q,1.112),.121,20)
    finish(s,"beacon",par)

# Assembly: podium
def podium(root):
    palette()
    par=node("shopping-centre",root)
    # Six levels enclosed by a two-scale window grid. The setback of the
    # shopping centre from the tower is retained on the connecting floors.
    for index in range(2):
        size=48 if index==0 else 80
        s=skin()
        for j in range(size):
            x=(j-39.5)*MW
            portal=not index and 6<=j<26
            accent=not index and 10<=j<22
            for n in range(41):
                z=.069+.895*n
                if n==33 and not portal:continue
                if n<21:continue
                if accent and n<31:continue
                c=glass_key(j,2*n)
                if n>33:c="pavilion" if (j+2*n)%5 else c
                box(s,c,(x,.104,z+.445),(MW-.037,.053,.884))
                box(s,"ss",(x,.035,z),(MW,.123,.094))
                for i in range(2):
                    if not i and j:continue
                    box(s,"ss",(x+(i-.5)*MW,.036,z+.44),(.102,.155,.902))
            if not portal:
                # Brown granite, a lower display window and a taller inset.
                for z,w,k in ((.069,2.733,"shopfront"),(2.744,3.344,"nickel"),
                     (3.349,5.231,"pavilion"),(5.234,6.219,"linen"),(6.228,7.429,"porcelain"),
                     (7.44,13.049,"teal"),(13.051,14.267,"porcelain"),
                     (14.286,18.854,"pavilion")):
                    # Leave gallery entrances along the two long sides open.
                    if index and abs(x)<7.04 and z<3:continue
                    if index and abs(x)<3.43 and 6.21<z<10:z=9.579
                    if z>=w:continue
                    if index and abs(x+41.148)<5.05 and z<3:continue
                    d=.151 if k in ("porcelain","linen","nickel") else .062
                    box(s,k,(x,.149-d/2,(z+w)/2),(MW-.014,d,w-z))
                for h in (.083,2.71,3.41,4.314,5.23,7.502,8.36,9.222,10.172,11.112,12.061,13.026,
                          14.211,15.156,16.173,17.065,18.019,18.841):
                    if index and min(abs(x),abs(x+41.148))<7.1 and h<3:continue
                    if index and abs(x)<3.43 and 6.23<h<9.61:continue
                    box(s,"satin",(x,.029,h),(MW,.191,.076))
                for z,w in ((.113,5.332),(7.347,13.256),(14.121,18.731)):
                    if index and min(abs(x),abs(x+41.148))<7.1 and z<3:z=3.29
                    if index and abs(x)<3.43 and 7.1<z<8:z=9.591
                    box(s,"mill",(x-MW/2,.043,(z+w)/2),(.081,.197,w-z))
                for h in range(4):
                    box(s,"pearl",(x,-.106,5.546+h*.208),(MW,.268,.131))
            for z in ((18.868,) if portal else (18.868,29.615,30.442)):
                box(s,"pearl",(x,-.066,z),(MW,.313,.114))
            for k in range(0 if portal else 5):
                box(s,"satin",(x,-.109,29.686+k*.174),(MW,.209,.119))
            box(s,"nickel",(x,.032,37.671),(MW-.016,.423,1.861))
            for k in range(10):
                box(s,"ss",(x,-.207,36.882+k*.178),(MW,.183,.086),tilt=.247)
            box(s,"porcelain",(x,.102,39.364),(MW-.033,.561,1.514))
            box(s,"mill",(x,-.246,39.43),(MW-.189,.128,1.113))
            box(s,"pearl",(x,-.321,39.43),(MW-.282,.074,1.049))
            for z in (38.548,39.964,40.371):
                box(s,"pearl",(x,-.271,z),(MW,.362,.097))
            box(s,"fence",(x,.09,42.018),(MW-.01,.467,3.764))
            for i in range(8):
                box(s,"mill",(x+(i-3.5)*MW/8,-.197,40.975),(.072,.241,1.278))
        r=MW*size/2
        for j in range(3):
            box(s,"pearl" if j==2 else "mill",(-MR+r,-.09,43.664+j*.226),
                (r*2+.503,.799+.338*j,.169))
        if index:
            obj=finish(s,"long-mall-face",par,mallpos(pi),pi)
            repeat(obj,par,mallpos(3*Q),3*Q)
        else:
            obj=finish(s,"short-mall-face",par,mallpos(0))
            # On the east the ornament and the door occupy the other end.
            flipped=skin()
            flipped["v"]=[(-x,y,z) for x,y,z in s["v"]]
            flipped["f"]=[ids[::-1] for ids in s["f"]]
            for key in ("keys","smooth","slots"):flipped[key]=s[key]
            finish(flipped,"short-east-face",par,mallpos(Q),Q)
    s=skin()
    for a in (0,Q,pi):
        q=mallpos(a,-MR if a==0 else MR)
        rod(s,"pearl",q,q+Z*44.128,.213,20)
    finish(s,"mall-corner-posts",par)

# Assembly: entrance_wings
def entrance_wings(root):
    palette()
    parent=node("mall-entries",root)
    s=skin()
    # In the south and east end bays a glazed recess sits between
    # four deep, progressively set back portals.
    for i in (-1,1):
        for j in range(13):
            z=5.271+(j+.5)*1.746
            for k in range(3):
                x=i*((5.5+k)*MW)
                if k and j>=8:continue
                box(s,"porcelain",(x,-.329 if k else -1.615,z),(MW-.018,.491 if k else .865,1.736))
        for j in range(6):
            x=i*(j+.5)*MW
            for k in range(3):
                z=21.015+(k+.5)*1.746
                box(s,"porcelain",(x,-1.632,z),(MW-.014,.841,1.734))
        for j in range(6):
            x=i*j*MW
            x1=i*(j+1)*MW
            z=26.08+1.403*(1-(1-j/6)**1.818)
            z1=26.08+1.403*(1-(1-(j+1)/6)**1.818)
            p=pt(x,-2.047,z)
            q=pt(x1,-2.047,z1)
            a,b=(p,q) if i>0 else (q,p)
            pane(s,"porcelain",pt(a.x,-2.047,26.048),pt(b.x,-2.047,26.048),a,b,.87)
            beam(s,"mill",p,q,.996,.176)
            beam(s,"ss",p-.091*Y+.131*Z,q-.091*Y+.131*Z,1.243,.121)
            beam(s,"pearl",p-.652*Y+.127*Z,q-.652*Y+.127*Z,.125,.175)
        for j in range(6):
            for k in range(3):
                box(s,"umber" if (j+k)%4 else "rouge",
                    (i*(5*MW+(k+.5)*MW),-1.729 if k==0 else -.386,.49+j*.89),
                    (MW-.014,.664 if k==0 else .498,.879))
        box(s,"nickel",(i*8.565,-1.254,13.038),(.172,1.678,15.739))
        for j in range(3):
            box(s,"mill",(i*(6.5+j)*MW,-.425,18.842),(MW,.872,.211))
        box(s,"copper",(i*15.392,.107,2.71),(3.446,.316,5.341))
        box(s,"porcelain",(i*15.392,.107,12.111),(3.446,.316,13.527))
        box(s,"nickel",(i*15.392,-.089,18.911),(3.456,.704,.261))
        box(s,"copper",(i*8.469,-.592,2.711),(.32,2.116,5.372))
        box(s,"bronzed",(i*8.309,-.635,2.624),(.091,1.997,5.131))
        for j in range(3):
            box(s,"satin",(i*(8.615+j*.77),-1.049,5.84),(.729,1.955,1.037))
    # Three reveals in the green inner screen.
    for j in range(4):
        r=8.57-1.674*j
        high=21.031-2.948*j
        off=-1.39+j*.771
        for i in (-1,1):
            for g in range(12-2*j):
                z=5.345+(g+.5)*(high-5.344)/(12-2*j)
                box(s,"haze",(i*(r-.839),off,z),(1.664,.217,(high-5.355)/(12-2*j)-.016))
                for k in (-.668,.668):
                    rod(s,"ss",(i*(r-.841)+k,off-.102,z),(i*(r-.841)+k,off-.149,z),.023,10)
            box(s,"casing",(i*(r-1.662),off+.39,(high+5.333)/2),(.059,.751,high-5.326))
        n=8-2*j
        for k in range(n):
            x=(k-(n-1)/2)*(r-1.668)*2/n
            for f in range(2):
                box(s,"haze",(x,off,high-.722-f*1.467),((r-1.668)*2/n-.008,.207,1.447))
        box(s,"ss",(0,off+.324,high-2.946),(2*r-3.297,.871,.099))
    box(s,"pavilion",(0,1.668,7.09),(3.812,.242,4.118))
    ruyi(s,pt(0,-2.534,25.838),.556)
    box(s,"mill",(0,-1.121,21.023),(17.244,1.847,.112))
    mall_pair(s,"mall-portal",parent)
    s=skin()
    # Sliding glass sets and fixed central panes at eye level.
    for j in range(16):
        x=(j-7.5)*1.038
        if abs(x)<1.018:continue
        rail="bronzed" if j not in (6,9) else "ss"
        box(s,"shopfront",(x,.164,1.393),(1.029,.039,2.631))
        box(s,rail,(x,-.008,2.641),(1.042,.129,.092))
        box(s,"mill",(x,.018,.125),(1.042,.145,.108))
        for h in (-.5,.5):
            box(s,rail,(x+h,.014,1.398),(.038,.211,2.661))
        if j in (6,9,2,13):
            rod(s,"brass-trim",(x+.227,-.126,.81),(x+.227,-.126,1.389),.031,16)
    box(s,"umber",(0,-.584,4.259),(17.07,1.187,1.487))
    for j in range(10):
        x=(j-4.5)*MW
        box(s,"alloy",(x,.073,3.068),(MW-.014,.318,.676))
        for h in (3.758,4.591):
            box(s,"chestnut" if j%3 else "umber",(x,-1.292,h),(MW-.014,.429,.831))
        box(s,"mill",(x,-1.562,5.214),(MW-.009,.431,.497))
        for k in range(8):
            box(s,"mill",(x,-1.611,5.366+k*.11),(MW,.329,.081))
    box(s,"satin",(0,-.213,2.74),(17.145,.117,.139))
    lettering(s,"ceiling","TAIPEI_101",pt(0,-1.547,3.811),X,Z,.335,.051,.862)
    for i in (-1,1):
        wheel(s,"turquoise",pt(.638*i,-1.545,4.69),X,.173,.467,0,.163,64)
    wheel(s,"alloy",pt(0,-1.603,4.69),X,.204,.468,0,.179,64)
    box(s,"alloy",(0,-1.712,4.69),(.073,.243,.545))
    mall_pair(s,"mall-door",parent)

# Assembly: canopy
def canopy(root):
    palette()
    s=skin()
    # Steel brackets fork below a curved sheet soffit. The four paired
    # ties meet the glazed steps just below the third recessed lintel.
    for j in range(10):
        x=(j-4.5)*1.925
        p=pt(x,-.063,6.743)
        q=pt(x,-7.347,8.163)
        beam(s,"mill",p,q,.412,.616)
        for k in (-1,1):
            u=p+X*(k*.251)
            v=q+X*(k*.251)
            beam(s,"silvered",u,v,.106,.734)
            for h in range(12):
                d=u.lerp(v,h/12+.025)
                rod(s,"mill",d,d+X*(k*.075),.05,6)
        for k in range(6):
            d=p.lerp(q,(k+.3)/6)
            drum(s,"ss",.162,-.392,-.327,20,d)
            drum(s,"ceiling",.119,-.398,-.376,20,d)
        if j in (0,3,6,9):
            a=pt(x,-6.89,8.842)
            b=pt(x*.839,-1.547,11.451)
            rod(s,"ss",a,b,.127,22)
            for i in (0,.913):
                rod(s,"pearl",a.lerp(b,i),a.lerp(b,i+.09),.167,24)
            rod(s,"mill",a-.24*X,a+.24*X,.243,24)
            box(s,"satin",b+Y*.461,(.537,1.395,.563),bevel=.048)
    for j in range(9):
        x=(j-4)*1.925
        for h in range(12):
            a=-1.135+h*2.27/12
            b=-1.135+(h+1)*2.27/12
            p=pt(x+.861*sin(a),0,7.486+.686*cos(a))
            q=pt(x+.861*sin(b),0,7.486+.686*cos(b))
            v=pt(0,-7.577,.917)
            loft(s,"ss" if h not in (0,11) else "mill",[[p,q,q+v,p+v],
                 [p-Z*.061,q-Z*.061,q+v-Z*.061,p+v-Z*.061]],smooth=False,caps=True)
        for k in range(4):
            box(s,"smoke",(x,-1.418-1.699*k,8.783),(1.899,1.693,.109))
            box(s,"mill",(x,-1.419-1.699*k,8.861),(.084,1.704,.105))
    for k in range(4):
        box(s,"ss",(0,-.671-1.766*k,8.722),(18.078,.166,.238))
    box(s,"pearl",(0,-7.673,8.829),(18.674,.53,.416),bevel=.094)
    for i in (-1,1):
        p=pt(i*8.928,-1.333,7.503)
        q=pt(i*8.928,-7.607,8.447)
        beam(s,"porcelain",p,q,.427,.747)
        box(s,"pearl",(i*9.187,-4.031,8.812),(.203,7.483,.468),bevel=.064)
    mall_pair(s,"nine-vault-awning",root)
    s=skin()
    # Repeated granite mullions have their own stacked lanterns, paired
    # cloud roundels and folded cap. No campaign art is baked into the panes.
    for i in (-1,1):
        for j in range(3):
            x=i*(.694+.166*j)
            box(s,"umber" if j==0 else "rouge",(x,-.586-j*.09,3.819),
                (.208,.724-j*.125,7.494-.591*j))
            box(s,"ss",(x+i*.1,-.954-j*.028,3.671),(.023,.032,7.056-.62*j))
    box(s,"copper",(0,-.819,4.165),(1.506,.863,8.193))
    box(s,"chestnut",(0,-1.268,2.748),(.851,.13,5.403))
    box(s,"satin",(0,-1.364,3.181),(.066,.183,5.477))
    for h in (5.723,7.658):
        wheel(s,"ss",pt(0,-1.314,h),X,0,.518,0,.134,40)
        wheel(s,"olive",pt(0,-1.314,h),X,.445,.473,.138,.159,48)
    ruyi(s,pt(0,-1.479,7.732),.183,False)
    box(s,"porcelain",(0,-.365,13.446),(2.144,.719,10.828))
    for j in range(19):
        z=8.268+j*.425
        box(s,"haze",(0,-.99,z),(1.327,.609,.418))
        box(s,"ss",(0,-1.303,z-.137),(1.588,.731,.081))
        box(s,"pearl",(0,-1.608,z-.142),(1.664,.137,.098))
    box(s,"satin",(0,-1.342,12.081),(.094,.066,7.934))
    loft(s,"mill",[[pt(i*w,-.913+j*d,z) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
           for z,w,d in ((16.091,.691,.432),(17.098,1.193,1.101),(17.221,1.204,1.146))],
           smooth=False,caps=True)
    box(s,"pearl",(0,-.921,17.269),(2.543,2.382,.118),bevel=.029)
    item=None
    for i in range(4):
        a=i*Q
        if i<2:
            xs=[-32,-16,-10,-4,2] if not i else [32,16,10,4,-2]
        else:xs=[k for k in range(-39,40,6) if min(abs(k),abs(k+24))>=3]
        for g in xs:
            p=mallpos(a,g*MW)
            if not item:item=finish(s,"podium-lantern",root,p,a)
            else:repeat(item,root,p,a)

# Assembly: crest
def crest(root):
    palette()
    # Raised brow and the fan grilles between the cassettes under each coping.
    par=node("mall-coping",root)
    s=skin()
    for i in (-1,1):
        p=pt(0,-.638,43.041)
        q=pt(i*1.268,-.638,43.361)
        for j in range(8):
            a=j/8
            t=(j+1)/8
            m=p.lerp(q,a)+Z*(.327*(a-a*a))
            n=p.lerp(q,t)+Z*(.327*(t-t*t))
            beam(s,"pearl",m,n,.687,.201)
            beam(s,"ss",m-.124*Z,n-.124*Z,.398,.065)
    box(s,"ss",(0,-.484,42.454),(.069,.471,1.126))
    rod(s,"mill",(0,-.382,41.847),(0,-.972,41.847),.106,18)
    rod(s,"ink",(0,-.977,41.847),(0,-1.072,41.847),.078,18)
    for j in range(16):
        box(s,"mill",(MW,-.496,40.39+j*.185),(.713,.441,.062),tilt=.184)
    for i in (-1,1):
        box(s,"nickel",(MW+i*.37,-.406,41.836),(.086,.458,3.008))
    # Pack a row of four continuous pairs as an instance for web rendering.
    unit=skin()
    unit["keys"]=s["keys"]
    for i in range(4):
        n=len(unit["v"])
        unit["v"].extend([(x+MW*(2*i+1),y,z) for x,y,z in s["v"]])
        unit["f"].extend([[j+n for j in g] for g in s["f"]])
        unit["slots"].extend(s["slots"])
        unit["smooth"].extend(s["smooth"])
    item=None
    for i in range(4):
        a=i*Q
        for j in range(6 if i<2 else 10):
            x=(-8 if i==1 else -40)+j*8
            p=mallpos(a,x*MW)
            if item is None:item=finish(unit,"coping-fans",par,p,a)
            else:repeat(item,par,p,a)

# Assembly: courts
def courts(root):
    palette()
    par=node("mall-courts",root)
    outline=(ML,-ME,ME,-ML)
    notch=(-TOR,-ME-.01,ME+.01,TOR)
    s=skin()
    # Plaza and mall share a flush threshold with the office foyer.
    slab_boxes(s,"alabaster",outline,[notch],.069,.069)
    for n in range(78):
        a=ML+(n+1)*MW
        rect(s,"terrazzo",a-.009,-ME if a<-TOR else TOR,.066,a+.009,-ML,.0701)
        b=-a
        rect(s,"terrazzo",ML,b-.009,.066,ME if b>TOR else -TOR,b+.009,.0701)
    for p,rad,u,v in WELLS:
        for i in range(5):
            a=u+.331*(i-2)
            b=v+.331*(i-2)
            path=[courtpoint(p,t,a,b,.0706) for t in circle(0,tau,144)]
            ribbon(s,"alloy" if i%2 else "sand",path,.172,.0706)
    finish(s,"podium-floor",par)
    for j in range(3):
        z=el(j+2) if j else 6.3
        s=skin()
        cut=[notch]+list(GALLERY)
        for p,h,u,v in WELLS:
            cut.append((p.x-h,p.y-h,p.x+h,p.y+h))
            for i in range(96):
                a=i*tau/96
                b=(i+1)*tau/96
                # Connect a subdivided rectangular edge to the exact curve,
                # preserving the square corners at a multiple of pi/4.
                q=courtpoint(p,a,u,v,0)
                r=courtpoint(p,b,u,v,0)
                t=a-Q/2 if u!=v else a
                w=b-Q/2 if u!=v else b
                l=p+pol(t,h/max(abs(cos(t)),abs(sin(t))))
                m=p+pol(w,h/max(abs(cos(w)),abs(sin(w))))
                prism(s,"marble",[tuple(pt1[:2]) for pt1 in (l,m,r,q)],z-.538,z)
        slab_boxes(s,"marble",outline,cut,z,.538)
        # Straight galleries which span the spaces between the three courts.
        for x1,y1,x2,y2 in GALLERY:
            for n in range(1+(1 if j==2 else 0)):
                f=.495 if j==2 else .502
                if j==2:f=.328+.364*n
                a,b=(x1+x2)*.5,(y1+y2)*.5
                if y2-y1>x2-x1:
                    b=y1+(y2-y1)*f
                    rect(s,"marble",x1,b-2.132,z-.538,x2,b+2.132,z)
                else:
                    a=x1+(x2-x1)*f
                    rect(s,"marble",a-2.132,y1,z-.538,a+2.132,y2,z)
        finish(s,"arcade-floor",par,level=j+2)
    s=skin()
    # The fifth-floor concourse wraps around the daylit central volume.
    cut=[notch,(-100.24,-8.913,-73.16,99.76),(-73.16,73.16,8.913,100.24),
          (-73.16,49.11,-43.533,73.16),(-73.16,37.181,-55.611,49.11)]
    slab_boxes(s,"terrazzo",outline,cut,25.2,.602)
    # Fifth-floor bridge reaches the western landing of the opposing pair.
    rect(s,"porcelain",-100.24,40.977,24.597,-73.16,47.39,25.2)
    def guard(a,b):
        start,end=pt(*a,25.2),pt(*b,25.2)
        n=max(2,round((end-start).length/1.149))
        balustrade(s,[start.lerp(end,j/n) for j in range(n+1)])
        beam(s,"brass-trim",start-.511*Z,end-.511*Z,.188,.164)
    outline=[(-100.24,40.977),(-100.24,-8.913),(-73.16,-8.913),
        (-73.16,37.181),(-55.611,37.181),(-55.611,42.09)]
    upper=[(-55.611,46.301),(-55.611,49.11),(-43.533,49.11),(-43.533,73.16),
           (8.913,73.16),(8.913,100.24),(-73.16,100.24),(-73.16,99.76),(-100.24,99.76),
           (-100.24,47.39),(-73.16,47.39),(-73.16,46.301)]
    for chain in (outline,upper,[(-73.16,42.09),(-73.16,40.977),(-100.24,40.977)]):
        for a,b in zip(chain,chain[1:]):guard(a,b)
    finish(s,"upper-concourse",par)
    s=skin()
    for p,h,u,v in WELLS:
        path=[courtpoint(p,t,u+.071,v+.071,0) for t in circle(0,tau,96)]
        for k,(a,b) in enumerate(zip(path,path[1:])):
            if u==v:
                station=(k+(24 if p.x>-40 else 0))%48
                if station in (6,7,8,9,38,39,40,41):continue
            balustrade(s,[a,b])
            for z,w,k in ((-.547,.039,"brass-trim"),(-.427,.05,"stripe"),
                      (-.331,.125,"porcelain"),(-.217,.049,"alloy"),(-.113,.225,"alabaster")):
                beam(s,k,a+Z*z,b+Z*z,.168,w)
    item=finish(s,"elliptic-balconies",par,(0,0,6.3))
    for z in (12.6,18.9):repeat(item,par,(0,0,z))
    for j in range(2):
        s=skin()
        for x1,y1,x2,y2 in GALLERY:
            def edge(r,t):
                if x2-x1<y2-y1:return pt(x1+r*(x2-x1),y1+t,0)
                return pt(x1+t,y1+r*(y2-y1),0)
            d=max(x2-x1,y2-y1)
            a=[0]
            for f in ([.502] if not j else [.328,.692]):a.extend([f*d-2.132,f*d+2.132])
            a.append(d)
            for u,v in zip(a[::2],a[1::2]):
                corners=[edge(0,u),edge(1,u),edge(1,v),edge(0,v),edge(0,u)]
                for p,q in zip(corners,corners[1:]):
                    count=max(2,round((q-p).length/.94))
                    balustrade(s,[p.lerp(q,n/count) for n in range(count+1)])
                    beam(s,"alloy",p-Z*.469,q-Z*.469,.141,.123)
                    beam(s,"stripe",p-Z*.391,q-Z*.391,.108,.046)
        item=finish(s,"arcade-bridges",par,(0,0,6.3 if not j else 18.9))
        if not j:repeat(item,par,(0,0,12.6))

# Assembly: atrium_roof
def atrium_roof(root):
    palette()
    par=node("podium-roof",root)
    # The wide glazed barrel runs from the corner above the central oval
    # towards the tower on the diagonal. Local +Y points northwest.
    V=pol(Q/2,-1)
    o=pt(-68.75,68.75,0)
    radius=21.728
    g=36.384
    s=skin()
    # A large stepped light well leads up from the city square. The top
    # opening is trimmed with a mitred rectangle exactly under the barrel.
    A=68.75-g/sqrt(2)
    B=68.75+g/sqrt(2)
    r=radius/sqrt(2)
    p=[(-A+r,A+r),(-B+r,B+r),(-B-r,B-r),(-A-r,A-r)]
    outline=(ML,-ME,ME,-ML)
    notch=(-TOR,-ME-.01,ME+.01,TOR)
    lo=A-r
    hi=B+r
    # Outside the rotated window and the square notch from the office.
    for z in (31.5,43.127):
        slab_boxes(s,"slate",outline,[notch,(-hi,lo,-lo,hi)],z,.411)
        polys=[ [(-hi,lo),(-A-r,lo),(-hi,B-r)],
             [(-hi,hi),(-hi,B-r),(-B+r,hi)],
             [(-lo,hi),(-B+r,hi),(-lo,A+r)],
             [(-A-r,lo),(-TOR,lo),(-TOR,TOR),(-lo,TOR),(-lo,A+r)] ]
        for pts in polys:
            prism(s,"slate",pts,z-.411,z)
    for i in range(4):
        u=pt(*p[i],43.164)
        v=pt(*p[(i+1)%4],43.164)
        beam(s,"ss",u,v,.619,.321)
    finish(s,"roof-with-skylight-well",par)
    s=skin()
    def arch(t):
        return 44.411+7.015*(1-(t/radius)**2)
    def cap(u,v):
        over=3.963+4.327*(1-(u/radius)**2)+.923*cos(3*pi*u/radius)
        return pt(u,v*(g+over),arch(u))
    for i in (-1,1):
        for j in range(6):
            x=i*(radius+2.1+j*1.731)
            z=44.945-.321*j
            y=11.61+2.588*(6-j)
            box(s,"mill",(x,0,z-1.217),(1.981,2*y,2.434))
            for k in range(13):
                box(s,"satin" if k%4 else "nickel",(x,2*y*(k-6)/13,z),
                    (1.949,2*y/13-.032,.093))
        box(s,"pearl",(i*radius,0,43.981),(.756,2*g,.218))
        for k in range(23):
            box(s,"mill",(i*radius,(k-11)*g/11,43.597),(.546,.479,1.97))
    for j in range(42):
        u=-radius+j*2*radius/42
        v=-radius+(j+1)*2*radius/42
        for i in (-1,1):
            P,Q1=cap(u,i),cap(v,i)
            a=pt(u,i*g,P.z)
            b=pt(v,i*g,Q1.z)
            r,t=(a,b) if i<0 else (b,a)
            pane(s,"skylight",pt(r.x,r.y,42.951),pt(t.x,t.y,42.951),
                r-.513*Z,t-.513*Z,.097)
            beam(s,"satin",a,b,.341,.283)
            beam(s,"satin",pt(u,i*g,43.181),a,.142,.15)
            beam(s,"mill",P,Q1,.4,.721)
            beam(s,"pearl",P+.372*Z,Q1+.372*Z,.441,.118)
            beam(s,"mill",P,a,.171,.413)
            row=[a,b,Q1,P] if i>0 else [b,a,P,Q1]
            loft(s,"ss",[[q-Z*h for q in row] for h in (.367,.061)],smooth=False,caps=True)
        for k in range(36):
            d=-g+2*g*k/36
            e=-g+2*g*(k+1)/36
            outline=[pt(x,y,arch(x)) for x,y in ((u+.018,d+.021),(v-.018,d+.021),
                    (v-.018,e-.021),(u+.018,e-.021))]
            loft(s,"skylight",[[q+Z*h for q in outline] for h in (.03,.104)],smooth=False,caps=True)
            beam(s,"satin",pt(u,d,arch(u)),pt(v,d,arch(v)),.073,.167)
        beam(s,"ss",pt(u,-g,arch(u)),pt(u,g,arch(u)),.09,.284)
    finish(s,"vault-glass",par,o,Q/2)
    # Tied, latticed ribs behind the glass with alternating compression struts.
    s=skin()
    for i in range(44):
        x=radius*(i/22-1)
        u=radius*((i+1)/22-1)
        p=pt(x,0,arch(x)-.269)
        q=pt(u,0,arch(u)-.269)
        for h in (0,1.194):
            beam(s,"pearl",p-Z*h,q-Z*h,.241,.286)
        rod(s,"satin",p,p-Z*1.194,.063,12)
        rod(s,"satin",p-Z*(1.194 if i%2 else 0),q-Z*(0 if i%2 else 1.194),.059,12)
    for i in (-1,1):
        p=pt(radius*i,0,43.28)
        q=pt((radius-1.71)*i,0,45.078)
        beam(s,"ss",p,q,.247,.364)
        box(s,"porcelain",(i*radius,0,42.702),(.644,.799,1.692))
    rod(s,"steel",(-radius,0,43.152),(radius,0,43.152),.124,16)
    for j in range(9):
        c=o+V*((j-4)*g/4)
        if j:repeat(item,par,c,Q/2)
        else:item=finish(s,"barrel-rib",par,c,Q/2)

# Assembly: colonnade
def colonnade(root):
    palette()
    par=node("retail-interior",root)
    s=skin()
    # The two wings of galleries meet the central oval under the diagonal vault.
    # A paired set of lamps marks the ends of each cross-bridge.
    for i in (-1,1):
        for k in range(5):
            y=15.812+k*10.211
            p=pt(i*7.345,y,0)
            for j in range(3):
                z=6.3*j
                box(s,"porcelain",p+Z*(z+3.168),(1.038,1.138,6.288))
                box(s,"terrazzo",p+Z*(z+.28),(1.178,1.282,.513),bevel=.042)
                for v in (-1,1):
                    box(s,"alloy",p+pt((-.536)*i,v*.516,z+3.161),(.034,.056,6.228))
                for h,w in ((4.836,1.202),(5.076,1.291),(5.404,1.399),(5.693,1.536)):
                    box(s,"linen",p+Z*(z+h),(w,w,.302),bevel=.052)
                if k%2==1:
                    box(s,"brass-trim",p+pt(-.581*i,0,z+3.13),(.512,.779,3.246),bevel=.056)
                    for h in range(9):
                        box(s,"ceiling",p+pt(-.697*i,0,z+1.776+h*.334),(.489,.647,.318),bevel=.043)
            drum(s,"bronzed",.554,18.94,19.399,12,p,.05)
            drum(s,"porcelain",.416,19.313,21.41,12,p,.039)
            for h in range(5):
                drum(s,"alloy",.43+.059*h,21.009+.136*h,21.149+.136*h,8,p,.014)
            drum(s,"ceiling",.627,21.601,24.134,8,p)
            for a in circle(0,tau,8)[:-1]:
                u=p+pol(a,.657)
                v=p+pol(a+Q/2,.657)
                rod(s,"brass-trim",u+21.49*Z,u+24.239*Z,.035,8)
                for j in range(8):
                    z=21.526+j*.351
                    rod(s,"alloy",u+z*Z,v+(z+.173)*Z,.038,8)
            for z in (21.643,24.162):
                drum(s,"alloy",.683,z-.091,z+.059,8,p,.036)
    pair_of_wings(s,"lantern-gallery",par)
    s=skin()
    # Circular column screens of the two smaller courts.
    for i in range(12):
        a=i*pi/6+D*15
        p=pol(a,12.249,.069)
        drum(s,"linen",.492,0,24.812,16,p)
        for z in (0,6.3,12.6,18.9):
            for h,r,d,col in ((.0,.612,.394,"terrazzo"),(.41,.58,.064,"alloy"),
                             (4.827,.533,.16,"oyster"),(5.06,.655,.521,"alabaster"),
                             (5.473,.808,.239,"porcelain")):
                drum(s,col,r,z+h,z+h+d,20,p,.027)
            for j in (-1,1):
                box(s,"mill",p+pol(a,-.442,z+2.581,.17*j),(.042,.07,2.449),a)
                box(s,"stripe",p+pol(a,-.481,z+2.63,.17*j),(.034,.037,2.338),a)
        if i%3==0:
            for k in range(4):
                z=6.3*k+.419
                p0=p+Z*z
                bar=pol(a,-.358,1.918)
                box(s,"mahogany",p0+bar,(1.029,.436,2.233),a,.028)
                box(s,"bronzed",p0+bar+pol(a,-.228),(.989,.072,2.133),a,.014)
                box(s,"ink",p0+bar+pol(a,-.286),(.871,.093,2.026),a)
                for n in range(5):
                    box(s,"turquoise",p0+bar+pol(a,-.346,.443-.213*n),(.682-.077*n,.026,.026),a)
                lettering(s,"ceiling",str(k+1)+"F",p0+bar+pol(a,-.356,.709),-ort(a),Z,.247)
    pair_of_wings(s,"inner-portico",par)
    s=skin()
    # Fluted columns in the upper chamber with custom scrolled capitals.
    for h in range(8):
        a=h*tau/8+.222
        p=courtpoint(MCOURT,a,15.316,13.472,0)
        drum(s,"porcelain",.671,.084,39.26,44,p,.067)
        for j in range(16):
            t=j*tau/16
            u=p+pol(t,.662)
            rod(s,"satin",u+.17*Z,u+38.996*Z,.041,8)
        for z in (0,6.3,12.6,18.9):
            for r,w,d in ((.902,.074,.233),(.789,.293,.103),(.744,.376,.159),
                          (.719,5.1,.193),(.926,5.284,.187),(.978,5.438,.121)):
                drum(s,"terrazzo",r,z+w,z+w+d,30,p,.025)
        for j in range(9):
            r=.74+j*.048
            drum(s,"ss",r,37.631+j*.277,37.863+j*.277,32,p,.034)
        for j in (-1,1):
            q=p+X*(j*1.187)+Z*40.382
            beam(s,"pearl",p+38.076*Z,q,.835,.974)
            curl(s,"mill",q-.513*Y,X,.802,j)
            beam(s,"alabaster",q,p+Z*42.728+X*j*3.713,1.139,.957)
        box(s,"satin",p+Z*42.629,(7.994,2.445,.611))
        # Each cap is tied back to the nearest purlin of the barrel.
        u=ort(Q/2)
        d=(p-pt(-68.75,68.75,0)).dot(u)
        w=44.411+7.015*(1-(d/21.728)**2)
        beam(s,"ss",p+42.636*Z,p+(w-.252)*Z,.649,.719)
        beam(s,"pearl",p+42.47*Z,p-u*d+43.177*Z,.428,.381)
    finish(s,"capital-grove",par)

# Assembly: shopping
def shopping(root):
    palette()
    par=node("retail-arcades",root)
    # Neutral shopfronts replace changeable artwork. Window displays sit
    # behind the glass, with independent counter, back-wall and spots.
    s=skin()
    for f in range(3):
        z=f*6.3
        for j in range(4):
            x=(j-1.5)*9.52
            a=("mill","terrazzo","mahogany","brass-trim")[(j+f)%4]
            box(s,"linen",(x,4.872,z+2.861),(9.528,.257,5.834))
            box(s,"cove",(x,2.481,z+5.316),(9.483,5.459,.827))
            box(s,a,(x,-.383,z+4.569),(9.527,.491,1.916))
            for i in (-1,1):
                h=x+i*3.069
                box(s,"shopfront",(h,-.073,z+1.873),(3.281,.044,3.621))
                for k in range(3):
                    box(s,a,(h+(k-1)*1.631,-.071,z+1.853),(.089,.211,3.716))
                box(s,"linen",(h,.88,z+.261),(3.583,1.897,.443))
                box(s,"brass-trim",(h,.028,z+.451),(3.302,.216,.119))
                for k in range(3):
                    q=pt(h+(k-1)*.914,.769,z+.444)
                    r=(k+j+f)%4
                    drum(s,"oyster",.379,.001,.123+r*.237,16,q,.015)
                    drum(s,"porcelain",.283,.137+r*.237,.189+r*.237,16,q,.018)
                    box(s,("chestnut","peach","ash","garden")[r],q+Z*(.343+r*.237),(.471,.272,.293),bevel=.053)
                    tube(s,"alloy",[q+pt(.122*cos(t),0,.44+.237*r+.17*sin(t)) for t in circle(0,pi,10)],.017,8)
                    drum(s,"stripe",.123,3.583,3.613,18,(q.x,.743,z))
                for k in (-1,1):
                    box(s,"alloy",(h+k*1.592,-.124,z+1.996),(.022,.078,3.694))
                box(s,"marble",(x+i*4.659,2.491,z+2.898),(.218,5.525,5.71))
            box(s,"inviting",(x,3.331,z+.486),(4.43,.862,.967),bevel=.05)
            box(s,"porcelain",(x,3.306,z+.941),(4.591,.975,.166),bevel=.043)
            box(s,"ceiling",(x,-.488,z+3.68),(9.245,.329,.076))
            box(s,"porcelain",(x,-.21,z+5.43),(9.521,.832,.536))
            for k in range(3):
                drum(s,"ceiling",.14,5.094,5.201,20,(x+(k-1)*3.348,-.399,z))
            lettering(s,"stripe",("SALON","ATELIER","CAFE","GALLERY")[(j+f)%4],pt(x,-.634,z+4.346),X,Z,.393,.043,.831)
    s["v"]=[(x,y,max(z,.023)) for x,y,z in s["v"]]
    item=finish(s,"display-windows",par,(-99.919,41.144,.025),Q)
    repeat(item,par,(-75.177,41.144,.025),-Q)
    repeat(item,par,(-41.144,99.919,.025))
    repeat(item,par,(-41.144,75.177,.025),pi)
    # End-court shops line the passage on either side up to the lift lobby.
    s=skin()
    for n in range(4):
        z=n*6.3
        for j in range(4):
            x=(j-1.5)*8.447
            if not n and j in (1,2):
                box(s,"linen",(x,.466,4.846),(8.447,2.22,1.77))
                continue
            box(s,"cove",(x,1.744,z+2.824),(8.451,.249,5.658))
            box(s,"porcelain",(x,-.044,z+4.865),(8.441,.442,1.655))
            for i in range(6):
                q=x+(i-2.5)*1.36
                box(s,"shopfront",(q,0,z+2.066),(1.346,.046,4.026))
                box(s,"alloy",(q+.681,-.085,z+2.09),(.048,.124,4.311))
                box(s,"linen",(q,.877,z+.355),(1.378,1.619,.713))
                box(s,"ceiling",(q,.46,z+4.107),(1.052,.414,.195))
                for h in range(4):
                    box(s,"sand",(q,1.119,z+1.013+h*.541),(1.391,.737,.086))
                    box(s,"stripe",(q,.86,z+1.048+h*.541),(1.36,.146,.045))
            box(s,"mahogany",(x-4.12,-.022,z+2.713),(.366,1.252,5.431))
            box(s,"linen",(x,-.268,z+5.382),(8.45,.729,.452))
            lettering(s,"bronzed",str(n+1)+"F",pt(x,-.325,z+4.601),X,Z,.459,.053)
    s["v"]=[(x,y,max(z,.018)) for x,y,z in s["v"]]
    item=finish(s,"arcade-windows",par,(-104.891,-.51,0),Q)
    repeat(item,par,(-70.537,-.51,0),-Q)
    repeat(item,par,(.51,104.891,0))
    repeat(item,par,(.51,70.537,0),pi)
    s=skin()
    # Connected indoor street from the office doors.
    for k in (-1,1):
        for j in range(7):
            r=35.176+4.378*j
            x=k*6.94
            box(s,"alabaster",(x,r,2.944),(.788,4.355,5.887))
            box(s,"sand",(x-.306*k,r,.387),(.324,4.365,.734))
            box(s,"bronzed",(x-.396*k,r,3.109),(.327,3.976,4.311))
            for h in range(5):
                box(s,"linen",(x-.559*k,r+(h-2)*.715,3.109),(.083,.69,3.778))
            for h in (-1,1):
                box(s,"stripe",(x-.552*k,r+h*1.9,3.108),(.096,.067,4.085))
            box(s,"satin",(x-.497*k,r,5.184),(.391,4.378,.173))
        box(s,"ceiling",(k*4.321,47.673,5.71),(.12,30.527,.13))
    for j in range(31):
        r=33.21+j*.983
        box(s,"bronzed",(0,r,5.793),(13.25,.189,.245))
    for j in (-1,1):
        box(s,"ash",(j*5.282,38.841,3.314),(.347,.512,1.714),bevel=.077)
    box(s,"night",(0,38.862,4.455),(10.956,.729,.736),bevel=.043)
    lettering(s,"stripe","TOWER_101",pt(0,39.25,4.431),-X,Z,.324,.053,.925)
    lettering(s,"stripe","SHOPPING",pt(0,38.471,4.422),X,Z,.324,.053,.925)
    item=finish(s,"tower-link",par)
    repeat(item,par,az=Q)

# Assembly: escalators
def escalators(root):
    palette()
    par=node("vertical-circulation",root)
    # Two opposite runs at each circular court; the upper transfer pair
    # leads from City Square to the fifth-floor concourse.
    def run(s,h):
        rise=h/35
        for j in range(35):
            r=(j+.5)*.314-5.495
            z=(j+1)*rise
            box(s,"steel",(0,r,z-rise/2),(1.118,.314,rise))
            for k in range(22):
                box(s,"zinc",((k-10.5)*.045,r,z-.008),(.024,.304,.018))
            box(s,"alloy",(0,r-.144,z-.004),(1.114,.028,.01))
            for k in (-1,1):
                box(s,"alloy",(k*.514,r,z-.003),(.033,.314,.009))
        for i in (-1,1):
            p=pt(.582*i,-5.495,0)
            q=pt(.582*i,5.495,h)
            beam(s,"ash",p-.029*Z,q-.029*Z,.147,.352)
            pane(s,"ice",p,q,p+1.039*Z,q+1.039*Z,.041)
            for k in (0,1):
                v=p if not k else q
                end=v+Y*(1 if k else -1)
                pane(s,"ice",v,end,v+1.039*Z,end+1.039*Z,.039)
                d=1 if k else -1
                tube(s,"night",[v+Z*1.072,end+Z*1.072]+[
                    end+Z*(.794+.278*cos(a))+Y*(d*.278*sin(a)) for a in circle(.21,pi,18)]+[v+.516*Z],.041,10)
                for n in range(2):
                    a=end+Y*d*n*.977
                    b=a+.977*Y*d
                    beam(s,"ss",a+Z*.117,b+Z*.117,.144,.292)
                    pane(s,"ice",a,b,a+Z*1.093,b+Z*1.093,.036)
                    beam(s,"ss",a+Z*1.104,b+Z*1.104,.095,.074)
            tube(s,"night",[p+1.072*Z,q+1.072*Z],.045,12)
            beam(s,"satin",p+.228*Z,q+.228*Z,.066,.133)
            beam(s,"stripe",p+.193*Z,q+.193*Z,.074,.047)
            beam(s,"nickel",p-.438*Z,q-.438*Z,.187,.536)
        beam(s,"satin",(0,-5.495,-.425),(0,5.495,h-.425),1.325,.327)
        for i in (-1,1):
            z=0 if i<0 else h
            box(s,"mill",(0,7.39*i,z-.1615),(1.334,3.79,.324))
            box(s,"fence",(0,6.031*i,z-.008),(1.143,1.056,.019))
            for j in range(26):
                box(s,"satin",((j-12.5)*.042,6.093*i,z-.005),(.023,1.096,.013))
    for j in range(2):
        s=skin()
        run(s,6.3 if j else 6.231)
        if not j:
            # Terminate the buried landing pan within the ground slab.
            s["v"]=[(x,y,z if z>=-.051 else -.051+.018*(z+.051)) for x,y,z in s["v"]]
        for n in ((1,2) if j else (0,)):
            z=6.3*n if n else .069
            for i in (0,1):
                for k in (-1,1):
                    a=Q*i+(pi if (k>0 and i==0) or (k<0 and i==1) else 0)
                    p=(SOUTH if i==0 else ECOURT)+ort(Q*i)*(k*4.721)+Z*z
                    if n==j and not i and k==-1:
                        item=finish(s,"court-escalator",par,p,a)
                    else:repeat(item,par,p,a)
        if j:
            for k in (-1,1):
                repeat(item,par,(-64.39,44.186+k*1.189,18.9),Q*k,name="transfer-escalator")

# Assembly: dining
def dining(root):
    palette()
    # Stalls and the offset tables beside the fourth-floor gathering space.
    s=skin()
    for i in range(5):
        x=(i-2)*8.683
        box(s,"mahogany",(x,-.147,2.138),(8.681,.387,4.382))
        box(s,"sand",(x,.991,2.128),(8.652,.392,4.223))
        box(s,"bronzed",(x,-.384,.509),(8.647,.718,1.014))
        box(s,"brass-trim",(x,-1.169,1.053),(8.679,1.414,.197))
        box(s,"ceiling",(x,-1.922,1.02),(8.614,.109,.052))
        for k in range(5):
            u=x+(k-2)*1.622
            box(s,"slate",(u,-.349,2.644),(1.543,.254,.978))
            for n in range(4):
                box(s,"stripe",(u,-.481,2.405+n*.143),(.714+.133*n,.043,.026))
            box(s,"satin",(u,-1.169,1.313),(1.365,.531,.32),bevel=.043)
            for h in (-.434,0,.434):drum(s,"porcelain",.143,1.429,1.503,20,(u+h,-1.111,0),.019)
        box(s,"linen",(x,-.422,3.754),(8.626,.542,1.041))
        lettering(s,"mahogany",("TEA","CAFE","JUICE","BREAD","GARDEN")[i],pt(x,-.718,3.764),X,Z,.326,.051)
    item=finish(s,"food-stalls",root,(-42.123,100.574,18.907))
    repeat(item,root,(-100.574,42.123,18.907),Q)
    s=skin()
    drum(s,"porcelain",.666,.708,.796,40,origin,.021)
    drum(s,"brass-trim",.291,0,.066,22,origin,.023)
    drum(s,"bronzed",.065,.022,.735,18)
    for i in range(4):
        a=i*Q
        p=pol(a,.995,.431)
        box(s,"mahogany",p,(.49,.45,.078),a,.027)
        for k in (-1,1):
            for h in (-1,1):
                rod(s,"brass-trim",p+pol(a,h*.201,-.426,k*.231),p+pol(a,h*.157,0,k*.182),.016,9)
            rod(s,"brass-trim",p+pol(a,.185,0,k*.19),p+pol(a,.231,.446,k*.218),.019,9)
        box(s,"garden",p+pol(a,.236,.315),(.459,.085,.282),a,.028)
        drum(s,"porcelain",.146,.797,.813,18,pol(a,.41))
        drum(s,"ss",.082,.797,.922,12,pol(a,.35,0,.211),.019)
    for j in range(5):
        for i in range(4):
            p=pt(-69.863+3.476*i,(36.071,39.62,48.927,52.413,55.98)[j],18.9)
            if j+i==0:item=finish(s,"cafe-set",root,p)
            else:repeat(item,root,p,sin(j*3+i)*.158)
    s=skin()
    for j in range(6):
        y=19.92+j*7.461
        for i in (-1,1):
            p=pt(i*4.094,y,.069)
            for k in range(6):
                box(s,"copper",p+pt((k-2.5)*.092,0,.467),(.082,2.96,.105),bevel=.017)
            for v in (-1,1):
                box(s,"ss",p+Y*(v*1.021)+.201*Z,(.516,.194,.421),bevel=.053)
                q=p+Y*(v*1.934)
                drum(s,"terrazzo",.349,0,.576,20,q,.053)
                ring(s,"alloy",.314,.489,.038,22,8,q)
                for n in range(14):
                    a=n*2.399965
                    u=q+pol(a,.127,.539)
                    d=q+pol(a,.366,.972+.161*sin(n*3))
                    rod(s,"foliage3",u,d,.008,6)
                    t=u.lerp(d,.641)
                    solid(s,"foliage4",[u,t+.138*ort(a),d+.193*Z,t-.138*ort(a)])
    pair_of_wings(s,"mall-benches",root)

# Assembly: plant
def plant(root):
    palette()
    par=node("roof-services",root)
    # Recessed parapet with the plant set back behind the cornice.
    s=skin()
    for i in range(4):
        a=i*Q
        n=48 if i<2 else 80
        r=MW*n/2
        x=(MR-r)*(1 if i==1 else -1)
        p=mallpos(a,x,MR-1.34,43.218)
        box(s,"ash",p,(2*r-2.19,1.697,.196),a)
        box(s,"mill",p+Z*.376,(2*r-1.061,.385,.829),a)
        for j in range(n//2):
            u=mallpos(a,x+(j-(n/2-1)/2)*MW*2,MR-.822,43.77)
            beam(s,"satin",u-.574*Z,u+pol(a,-1.61,-.369),.081,.099)
    # Closing faces over the indoor connection to the office curtain wall.
    for a in (0,Q):
        sign=1 if not a else -1
        p=pol(a,-TOR,0)
        for j in range(32):
            x=(-TOR+(j+.5)*(TOR+ME)/32)*sign
            for n in range(6):
                z=6.3*n+6.3
                if n==0 and abs(x)<7.98:continue
                w=6.283 if n<5 else 11.638
                box(s,"teal" if n>2 else "casing",p+pol(a,.019,z-3.133+.5*(w-6.28),x),
                   ((TOR+ME)/32-.031,.217,w),a)
                box(s,"mill",p+pol(a,.113,z-3.131+.5*(w-6.28),x-sign*.847),(.052,.097,w),a)
                for t in (z-3.213,z-.056):
                    box(s,"ss",p+pol(a,.162,t,x),(1.7,.099,.094),a)
        for n in range(6):
            z=(n+1)*6.3
            r=31.847-z*.0711
            box(s,"slate",p+pol(a,(TOR-r)/2,z-.159,-.5*sign*(TOR-ME)),(TOR+ME,TOR-r+.166,.304),a)
    finish(s,"podium-return",par)
    s=skin()
    for i in range(8):
        for j in range(2):
            r=-1.744+j*3.487
            x=(i-3.5)*4.37
            p=pt(x,r,0)
            box(s,"ash",p+Z*.206,(4.195,3.371,.392),bevel=.054)
            box(s,"satin",p+Z*1.671,(4.076,3.173,2.717),bevel=.124)
            for v in (-1,1):
                for k in range(16):
                    box(s,"fence",p+pt(0,v*1.568,.591+.136*k),(3.632,.204,.051),tilt=-.41*v)
                for h in (-1,1):
                    box(s,"mill",p+pt(h*1.844,v*1.544,1.567),(.115,.305,2.338))
            drum(s,"mill",1.422,2.941,3.279,48,p,.038)
            drum(s,"ink",1.345,3.266,3.289,48,p)
            for k in range(8):
                a=tau*k/8
                path=[p+pol(a+t,r,3.373) for r,t in
                      ((.162,-.351),(1.194,-.106),(1.256,.265),(.916,.446),(.168,.137))]
                solid(s,"fence",path)
                rod(s,"mill",p+Z*3.429,p+pol(a,1.314,3.429),.017,9)
            drum(s,"ss",.262,3.38,3.512,20,p,.031)
            for k in range(6):ring(s,"satin",.357+.191*k,3.445,.016,36,6,p)
    for i in (-1,1):
        for k in range(3):
            y=i*(4.021+k*.523)
            rod(s,"mill",(-16.672,y,.658),(16.673,y,.658),.178,14)
            for j in range(9):
                p=pt(-15.618+j*3.899,y,.638)
                rod(s,"ss",p-.044*X,p+.044*X,.227,18)
                if k==1:
                    box(s,"joint",(p.x,p.y,.203),(.326,1.8,.389))
    item=finish(s,"condenser-bank",par,(-16.316,105.174,43.127))
    repeat(item,par,(-105.174,16.316,43.127),Q)
    repeat(item,par,(9.673,58.415,43.127),Q)
    repeat(item,par,(-58.415,-9.673,43.127))
    s=skin()
    for i in range(3):
        p=pt((i-1)*6.752,0,0)
        box(s,"mill",p+Z*1.068,(6.369,4.282,2.131),bevel=.038)
        for j in range(6):
            x=(j-2.5)*1.047
            box(s,"pearl",p+pt(x,0,2.119),(1.039,4.104,.097))
            for h in (-1,1):
                box(s,"satin",p+pt(x,h*2.134,1.087),(.92,.128,1.731))
                box(s,"ash",p+pt(x+.162,h*2.207,.956),(.041,.054,.283))
    obj=finish(s,"air-handlers",par,(-58.371,105.61,43.131))
    repeat(obj,par,(-105.61,58.371,43.131),Q)

# Assembly: flyovers
def flyovers(root):
    palette()
    par=node("pedestrian-network",root)
    s=skin()
    # The bridges stop at the study boundary. Expansion joints and a glazed
    # wing are visible from the forecourt and from the walkway itself.
    box(s,"joint",(0,-11.73,6.261),(6.132,23.46,.075))
    for n in range(5):
        y=-2.346-n*4.692
        box(s,"mill",(0,y,5.903),(6.237,4.681,.682))
        for i in range(6):
            for j in range(5):
                box(s,"sand" if i in (1,4) else "slate",
                    ((i-2.5)*1.017,y+(j-2)*.938,6.269),(1.013,.933,.062))
        box(s,"charcoal",(0,y,5.681),(4.514,4.699,.568))
        for i in (-1,1):
            p=pt(i*2.956,y,6.307)
            for j in (-1,1):
                u=p+Y*(j*1.278)
                box(s,"smoke",u+.627*Z,(.039,2.034,1.161))
                for z in (6.501,6.719,6.998,7.273,7.543):
                    rod(s,"ss",pt(u.x,u.y-1.122,z),pt(u.x,u.y+1.122,z),.026,12)
            for j in (-1.103,1.103):
                box(s,"ss",p+Y*j+Z*.583,(.092,.079,1.304))
            rod(s,"steel",p+pt(0,-2.346,1.311),p+pt(0,2.346,1.311),.058,18)
            rod(s,"mill",p-2.324*Y,p-2.324*Y+3.559*Z,.103,18)
            beam(s,"bronzed",p-2.324*Y+2.824*Z,p-2.324*Y+3.712*Z-X*i*.911,.132,.174)
        for j in range(7):
            x=(j-3)*.93
            box(s,"smoke",(x,y,10.288-.031*x*x),(.916,4.648,.038),tilt=0)
            box(s,"mill",(x-.464,y,10.24-.031*x*x),(.11,4.693,.192))
        for k in (-1,1):
            beam(s,"brass-trim",(k*3.286,y-2.342,9.886),(0,y-2.342,10.293),.302,.284)
            box(s,"olive",(k*3.28,y,9.943),(.221,4.693,.388))
            box(s,"ceiling",(k*2.46,y,9.748),(.093,4.537,.072))
    for y in (-5.163,-18.827):
        p=pt(0,y,.069)
        drum(s,"terrazzo",.659,0,.475,28,p,.042)
        drum(s,"steel",.485,.361,5.534,32,p)
        for j in (-1,1):
            beam(s,"satin",p+3.741*Z,p+X*(j*2.719)+Z*5.687,.367,.558)
    item=finish(s,"skybridge",par,mallpos(pi,0),pi)
    repeat(item,par,mallpos(3*Q,0),3*Q)
    s=skin()
    # Recessed side doors behind each bridge and a glazed second-storey link.
    for i in (-1,1):
        for j in range(4):
            x=i*(1.448+j*1.344)
            box(s,"shopfront",(x,-.124,1.695),(1.313,.061,3.205))
            for h in (-1,1):
                box(s,"ss",(x+.667*h,-.181,1.696),(.067,.129,3.245))
            box(s,"mill",(x,-.192,1.104),(1.346,.116,.091))
        box(s,"charcoal",(i*3.919,-.289,3.266),(7.828,.707,.563))
        box(s,"silvered",(i*3.819,-.559,3.678),(7.718,.847,.218))
        for j in range(3):
            p=pt(i*(.851+1.226*j),-.476,4.328)
            box(s,"mill",p,(1.206,.681,1.279))
            for k in range(7):
                box(s,"ss",p+pt(0,-.361,.113*(k-3)),(1.178,.138,.067))
    lettering(s,"stripe","101_MALL",pt(0,-.679,3.294),X,Z,.312,.052,.828)
    for i in range(2):
        a=pi+Q*i
        if not i:item=finish(s,"arcade-door",par,mallpos(a),a)
        else:repeat(item,par,mallpos(a),a)
        repeat(item,par,mallpos(a,-41.148),a)
    s=skin()
    for i in (-1,1):
        box(s,"mill",(i*2.476,-.381,8.192),(1.984,.536,3.818))
        box(s,"ice",(i*2.167,-.701,7.822),(1.338,.067,3.014))
        for v in (-.667,.667):
            box(s,"satin",(i*2.167+v,-.714,7.854),(.073,.173,3.145))
    box(s,"mill",(0,-.515,9.669),(3.029,.629,.887))
    lettering(s,"stripe","2F",pt(0,-.856,9.674),X,Z,.439)
    item=finish(s,"link-door",par,mallpos(pi),pi)
    repeat(item,par,mallpos(3*Q),3*Q)

# Assembly: streets
def streets(root):
    palette()
    par=node("xinyi-paving",root)
    s=skin()
    # Street crop, levelled at the office datum. Maintain a shallow
    # pedestrian kerb while leaving the lobby and both linking axes flush.
    a,b=-140,59.5
    holes=[(-TOR,-TOR,TOR,TOR),(ML,-ME,ME,-ML)]
    slab_boxes(s,"ash",(a,-b,b,-a),holes,.016,.016)
    slab_boxes(s,"joint",(-124.8,-46.44,46.44,124.8),holes,.066,.049)
    for i in range(96):
        x=-124.8+i*1.784
        for j in range(96):
            y=46.44-j*1.784
            l=max(-124.8,y-1.784)
            if x>=46.44:continue
            x1=min(x+1.784,46.44)
            k="joint" if (i+j)%39==0 else "terrazzo" if (i-j)%12==7 else "slate"
            k="joint" if i%11==0 and j%9==0 else k
            if x>ML and x1<ME and -l<-ML and -y>-ME:continue
            if x>-TOR and x1<TOR and -l<TOR and -y>-TOR:continue
            rect(s,k,x+.005,-y+.005,.059,x1-.005,-l-.005,.068)
    for i in (0,Q):
        for j in range(2):
            y=46.549 if not j else -124.86
            box(s,"joint",pol(i,y,.049,(-39.15 if i==0 else 39.15)),(171.451,.211,.063),i)
            for k in range(3):
                for n in range(23):
                    x=-120.624+n*7.198
                    r=(49.694+k*3.45) if not j else -128.081-k*3.601
                    box(s,"porcelain",pol(i,r,.018,x if not i else -x),(3.206,.127,.004),i)
        for r in (46.884,-125.174):
            p=pol(i,r,.018,-39.173 if not i else 39.173)
            box(s,"alabaster",p,(171.578,.139,.003),i)
        for k in range(12):
            for r,d in ((47.197,.984),(-125.797,-1.173)):
                p=pol(i,r+k*d,.018,36.29 if not i else -36.29)
                box(s,"alabaster",p,(6.115,.475,.004),i)
    finish(s,"site",par)
    s=skin()
    # Line of low planters, flanking the two mall entrances.
    for k in (-1,1):
        x=14.906*k
        box(s,"joint",(x,-9.099,.317),(7.619,8.622,.511),bevel=.126)
        box(s,"sand",(x,-9.099,.614),(7.867,8.666,.147),bevel=.047)
        box(s,"foliage1",(x,-9.099,.829),(7.222,8.194,.358),bevel=.123)
        for j in range(2):
            for l in range(8):
                p=pt(x+k*(1.673+j*.989),-5.674-.99*l,.926)
                crown(s,p,(.713,.738,.479),2,[101+l+j])
        for j in range(3):
            p=pt(k*(6.195+j*1.843),-12.386,.069)
            box(s,"linen",p+Z*.442,(1.381,1.331,.868),bevel=.072)
            for u in range(6):
                box(s,"satin",p+Z*(.111+u*.133),(1.397,1.343,.045),bevel=.012)
            for u in range(3):
                crown(s,p+pol(u*2.1,.225,.991),(.578,.541,.519),3,[36+j+u])
    # Side rails between the seating walls.
    for k in (-1,1):
        for j in range(5):
            y=-6.683-j*1.506
            p=pt(k*10.616,y,.069)
            rod(s,"mill",p,p+Z*.914,.027,12)
        for z in (.724,1.002):
            rod(s,"ss",(k*10.616,-6.728,z),(k*10.616,-12.844,z),.038,16)
    mall_pair(s,"entry-planters",par)

# Assembly: planting
def planting(root):
    palette()
    par=node("streetscape",root)
    # A row of street trees on the two retail frontages, with gaps for
    # both covered pedestrian links, service entrances and corner sidewalks.
    s=skin()
    pots=[]
    for i in (0,Q,pi,3*Q):
        if i in (0,Q):
            xs=[-36.206,-28.161,-20.076,-12.39,13.711,21.363,28.247,36.009,43.963]
            if i==Q:xs=[-x for x in xs]
            xs.extend([(-1 if not i else 1)*v for v in (48.55,57.778,66.407,73.771,102.065,110.343)])
            r=43.991
        else:
            xs=[j*7.43+(1 if i==pi else -1)*44.914 for j in range(-10,9)]
            xs=[t for t in xs if abs(t)>6.236 and abs(t+41.148)>6.713 and -115<(-t if i==pi else t)<37]
            r=122.089
        for j,x in enumerate(xs):
            p=pol(i,r,.069,x)
            if abs(p.x+46.64)<4.373 and p.y>112:continue
            if abs(p.y-46.64)<4.373 and p.x<-112:continue
            box(s,"joint",p+Z*.113,(2.201,2.249,.204),i,.038)
            box(s,"basalt",p+Z*.229,(1.936,1.978,.061),i,.019)
            for k in range(5):
                ring(s,"fence",.369+.113*k,.266,.022,28,6,p)
            for k in range(12):
                a=k*tau/12
                rod(s,"fence",p+pol(a,.323,.267),p+pol(a,.933,.267),.017,6)
            pots.append((p.x,p.y,.246,5.24+2.701*abs(sin(31*j+4*i)),i+j*.371,j%4==0))
    finish(s,"tree-grates",par)
    grove(par,pots,6)
    s=skin()
    for j in (-1,1):
        for k in range(5):
            x=(j*10.4 if k<2 else j*(12.97+(k-2)*1.618))
            y=34.818+(k if k<2 else 1)*3.136
            p=pt(x,-y,.068)
            drum(s,"mill",.187,.001,.307,20,p,.027)
            drum(s,"steel",.133,.281,1.014,26,p,.055)
            ring(s,"ceiling",.13,.919,.019,28,6,p)
    item=finish(s,"bollards",par)
    repeat(item,par,az=Q)
    s=skin()
    for j in (0,1):
        for i in range(14):
            a=j*Q
            x=-115.383+i*11.953
            if min(abs(x),abs(x+87.788))<8.34:continue
            p=pol(a,45.827,.069,x if not j else -x)
            drum(s,"mill",.178,0,.369,14,p,.014)
            drum(s,"fence",.076,.251,5.144,16,p)
            h=p+5.118*Z
            for k in (-1,1):
                u=h+ort(a)*.023
                v=h+ort(a)*(.681*k)-Z*.102
                beam(s,"ash",u,v,.082,.102)
                q=v+ort(a)*(.327*k)
                box(s,"fence",q,(.873,.351,.159),a,.068)
                box(s,"ceiling",q-.079*Z,(.827,.266,.042),a,.019)
    finish(s,"street-lights",par)
    s=skin()
    # Fabric panels are discretised across the folds.
    for i in (-1,1):
        for j in range(3):
            x=i*(15.637+j*4.021)
            p=pt(x,-33.745,.069)
            drum(s,"ss",.168,0,.881,28,p,.027)
            drum(s,"steel",.081,.53,15.681,20,p)
            oval(s,"brass-trim",p+15.749*Z,(.125,.125,.162),18,10)
            col=("turquoise","porcelain","deepblue")[j]
            for k in range(28):
                u=k/28
                v=(k+1)/28
                def cloth(t,f):
                    return p+pt(2.892*t,.47*t*sin(9*t+j+.47*f),
                           14.945-1.898*f-.466*t+.168*t*sin(7*t+i+.3*f))
                for h in range(9):
                    a,b=h/9,(h+1)/9
                    row=[cloth(u,b),cloth(v,b),cloth(v,a),cloth(u,a)]
                    loft(s,col,[[p0+.012*Y for p0 in row],row],smooth=False,caps=True)
    item=finish(s,"entrance-pennants",par)
    repeat(item,par,az=Q)
