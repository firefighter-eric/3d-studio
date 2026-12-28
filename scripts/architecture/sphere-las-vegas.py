"""Sphere · Las Vegas, Nevada.

Metres above the arrival plaza. Axes follow the seating plan with the
viewer's back to Sands Avenue. +Y heads to the stage, +X to the bridge.
See the companion study for control dimensions and the limits of the
reconstruction. Screen artwork and material maps are entirely procedural.
"""
X,Y,Z=(Vector(p) for p in ((1,0,0),(0,1,0),(0,0,1)))
O=Vector(origin)
D=pi/180
Q=pi/2

def pt(x,y,z):
    return Vector((x,y,z))

def pol(a,r=1,z=0,x=0):
    return Vector(radial(a,r,z,x))

def ort(a):
    return pt(cos(a),sin(a),0)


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
    "7":"096920","8":"155566685919080615 1504011050616455","9":"10506268591908051464",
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


def slab_boxes(s,k,ext,holes,z,h=.24):
    xl,yl,xr,yr=ext
    xv=sorted(set([xl,xr]+[u for a,b,c,d in holes for u in (a,c) if xl<u<xr]))
    for x,q in zip(xv,xv[1:]):
        gaps=sorted((max(yl,b),min(yr,d)) for a,b,c,d in holes
                    if a<(x+q)/2<c and d>yl and b<yr)
        y=yl
        for a,b in gaps+[(yr,yr)]:
            if a-y>.003:rect(s,k,x,y,z-h,q,a,z)
            y=max(y,b)


def baluster(s,points,h=1.016,r=.026,base=.092):
    for a,b in zip(points,points[1:]):
        n=max(1,round((b-a).length/1.26))
        for j in range(n):
            l=a.lerp(b,(j+.0027)/n)
            u=a.lerp(b,(j+.9973)/n)
            pane(s,"guard",l+Z*(base-.009),u+Z*(base-.009),l+Z*h,u+Z*h,.016,.008)
            for c in (l,u):
                rod(s,"edge",c+Z*base,c+Z*h,.0019,6)
        if base>0:beam(s,"brushed",a+Z*(base/2),b+Z*(base/2),.041,base)
    tube(s,"silver",[p+h*Z for p in points],r,14)


FT=.3048
RADIUS=258*FT
HEIGHT=366*FT
EQ=HEIGHT-RADIUS
CENTER=Z*EQ
BAY=tau/32
SKIN=77.1
DOME=200*FT
TIE=220*FT
RING=14.82
TOP=285*FT
# The reported 90 ft includes the 3.501 m-deep springing assembly.
# Keep the 400 ft span and the 440 ft outside of the tie distinct.
PITCH=90*FT-3.501
SEAT=TOP-PITCH
TALL=240*FT
PODIUM=10.46
FOOT=asin((PODIUM-EQ)/RADIUS)
# Corresponding courses of the tube grid, measured on two construction
# views. The 32 ground bearings and 16-spoke crown are separate details.
LAT=[asin((.842-EQ)/SKIN)]+[a*D for a in (
    -17,-7.71,1.21,9.17,16.88,24.4,31.61,38.81,45.96,53.48,62.70,72.79,82.86)]

def normal(a,b):
    return pol(a,cos(b),sin(b))

def bulb(a,b,r=RADIUS):
    return CENTER+normal(a,b)*r

def latitude(j):
    return (0 if j<11 and j%2 else .5)*BAY

def joint(j,t=0):
    return bulb(latitude(j)+t*BAY,LAT[j],SKIN)

def palette():
    finishes.update({
        "membrane-a":("a69f92",.178,.539),"membrane-b":("b3afa9",.221,.488),
        "steel-cast":("66686b",.543,.336),"wear":("7d7f7c",.748,.372),
        "stainless":("b3b1aa",.823,.221),"brushed":("9e9a91",.726,.318),
        "bead":("3c424d",.527,.242),"gutta":("17181d",.302,.505),
        "bronze":("564e47",.683,.291),"bronze-fine":("6a6259",.479,.362),
        "rose-gold":("ab8d66",.587,.344),"silver":("ddddd4",.905,.226),
        "gutter":("252837",.43,.437),"underside":("403d39",.584,.354),
        "flint":("838282",.169,.455),"rain":("747677",.311,.37),
        "captive":("404444",.623,.315),"lintel":("343339",.34,.419),
        "shale":("59585a",.143,.489),"soft-grey":("b7b6b0",.131,.393),
        "mastic":("595653",.063,.743),"stone":("858384",.081,.593),
        "putty":("a39f97",.032,.647),"pave1":("92908f",.086,.567),
        "pave2":("9c9b98",.062,.581),"pave3":("908e8a",.083,.538),
        "pave4":("969595",.058,.631),"pave5":("8c8a88",.055,.601),
        "coal":("23232a",.227,.457),"ink":("141217",.182,.439),
        "linen":("e1ddd2",.081,.51),"umber":("433530",.262,.463),
        "grid":("42474b",.478,.329),"decks":("33383b",.451,.365),
        "service":("414549",.741,.279),"tubes":("55595e",.479,.312),
        "charcoal":("151923",.513,.397),"tray":("25272d",.611,.42),
        "pcb":("34313d",.74,.346),"puck":("202127",.393,.357),
        "baffle":("171822",.631,.261),"socket":("272431",.671,.285),
        "ribbed":("444549",.41,.452),"dark":("171922",.391,.551),
        "canvas":("c8c6be",.021,.66),"concrete":("a2958b",.048,.706),
        "soot":("0e0d15",.055,.651),"velvet":("151421",.017,.659),
        "armchair":("22202c",.069,.544),"piping":("443d50",.248,.344),
        "fog":("c5c2c2",.119,.384),"piano":("191724",.557,.108),
        "rug":("302d3b",.046,.776),"felt":("32303a",.053,.789),
        "polished":("252335",.709,.117),"obsidian":("14132a",.489,.101),
        "tinted":("201e30",.651,.23),"cream":("e8ddd6",.117,.398),
        "sandy":("b5a395",.031,.687),"dune":("b8a799",.048,.702),
        "lunar":("bcae9d",.049,.658),"clay":("b3a697",.042,.611),
        "limed":("d6c8b9",.074,.564),"sunset":("a67c56",.544,.232),
        "lapis":("232b46",.328,.358),"marine":("304065",.565,.245),
    })
    if "window" not in materials:
        paint("window","637998",.506,.099,.279)
        paint("reflective","334465",.529,.143,.639)
        paint("door","8795aa",.572,.124,.314)
        paint("edge","406565",.418,.211,.646)
        paint("guard","829caa",.387,.118,.145)
        paint("glow","ffca84",.06,.256,1,2.7)
        paint("diffuser","fff2d8",.053,.227,1,1.64)
        paint("signal","78f09d",.097,.249,1,.84)
        paint("stop","df5638",.11,.326,1,1.02)
        paint("ice","d7eaff",.079,.141,1,2.23)
        paint("azure","38bafa",.116,.246,1,1.93)
        paint("plasma","6756fe",.177,.33,1,1.57)
        paint("indigo","3d3dac",.207,.32,1,.619)
        paint("honey","e48836",.1,.238,1,1.58)
        paint("pulse","fd626f",.058,.369,1,2.064)
        paint("led-off","cacbe0",.246,.237,1,.26)


# Latitude bands for the horizontal LED tracks. Use a smaller repeat count
# near the pole so that rounding a band does not crowd the last few rows.
ROWS=720
STEP=(Q-FOOT)/ROWS
LED_PITCH=8*FT/12

def array_row(j):
    b=FOOT+(j+.5)*STEP
    m=ROWS-j
    copies=64 if m>=72 else 32 if m>=40 else 16 if m>=18 else 8 if m>=9 else 4 if m>=3 else 1
    pieces=round(tau*RADIUS*cos(b)/(LED_PITCH*copies))
    return b,copies,pieces,.25+.5*(j%2)

def lamps():
    # 48 emitters on an aluminium core board. Angles read from a frontal
    # detail rather than the oblique photograph of the assembly in situ.
    return [(.001398*h*cos(a),.001398*h*sin(a))
        for h,c in ((0,1),(4.81,5),(9.43,10),(14,14),(18.61,18))
        for a in [tau*(i+.15*h)/c for i in range(c)]]


# Two bearings per radial frame under the lightweight concrete cap.
FACADE=67.21
LEVELS=(0.,6.18,11.64,15.43,22.89,33.01,40.92,50.68,56.24,SEAT)
SPHERE_CURVATURE=(DOME**2+PITCH**2)/(2*PITCH)

def roof(r):
    return TOP-SPHERE_CURVATURE+sqrt(SPHERE_CURVATURE**2-r*r)

def girder(s,k,p,q,w=.24,h=.58,t=.024,up=Z):
    v=(q-p).normalized()
    n=(up-v*(v.dot(up))).normalized()
    beam(s,k,p,q,t,h-t,n)
    n*=.5*(h-t)
    for d in (n,-n):beam(s,k,p+d,q+d,w,t,n)


# The media plane has a separate centre. Preserve the 240 ft apex and
# fit the side trim to the public section and 160,000 sq ft active area.
# Its spherical area is 2*MEDIA times the integral of spread(z) in z.
MEDIA=58.56
DATUM=TALL-MEDIA
EDGE_Z=51.95
EDGE_ARC=.662
EDGE_POWER=2.1885736
FLOOR_ANGLE=asin(-DATUM/MEDIA)
LIP_ANGLE=asin((EDGE_Z-DATUM)/MEDIA)

def spread(z):
    t=max(0,min(1,z/EDGE_Z))
    return EDGE_ARC+(pi-EDGE_ARC)*(1-sqrt(max(0,1-t**EDGE_POWER)))

def media(a,b,d=0):
    return pt(0,0,DATUM)+normal(pi-a,b)*(MEDIA+d)

def latitude_at(z):
    return asin(max(-1,min(1,(z-DATUM)/MEDIA)))


# Distributed over the four seating levels in the extended configuration.
# Centre of curvature, Y of first riser, run, initial Z, rise, number of
# rows, number of audience sections, half-angle.
TIERS=((57.,21.,.879,.175,.175,37,10,51.55),
       (39.,7.65,.860,11.64,.515,21,11,77.),
       (31.,-3.08,.860,23.06,.553,18,11,77.9),
       (31.,-19.64,.864,33.594,.638,23,7,66.))
PASSAGE=1.125
PLACE=.496
SUITES=((1,13,6,7),(2,10,5,5))

def stadia(t,j):
    cy,y,p,z,h,n,K,ang=TIERS[t]
    r=cy-y+(j+.5)*p
    q=z+j*h
    lim=ang*D
    if t==3:
        # Clip only the outside of the upper block to the cylinder of
        # clearance. Keep radial aisle centrelines, not curved stairs.
        reach=sqrt(MEDIA**2-(q+2.08-DATUM)**2)-.77
        rr=r+p*.5
        lim=min(lim,acos((rr*rr+cy*cy-reach*reach)/(2*cy*rr))-.009)
    a=2*ang*D/K
    void=3.5 if t==1 and j<6 else 2.5 if t==2 and j<5 else 0
    return cy,r,q,p,h,K,a,lim,void

def bays(t,j):
    cy,r,z,p,h,K,a,lim,cut=stadia(t,j)
    blocks=[]
    for k in range(K):
        key=k+.5-K/2
        if abs(key)<cut:continue
        l=max(-lim,(key-.5)*a)
        b=min(lim,(key+.5)*a)
        available=(b-l)*r-PASSAGE
        count=floor(available/PLACE)
        if count<2:continue
        opening=4 if t==3 and abs(key)==2 and 12<=j<=14 else 0
        if t==0 and j>=34 and k in (2,7):opening=5
        if t==0 and j==36 and k in (4,5):opening=4
        blocks.append((k,(l+b)/2,available/r,count,opening))
    return blocks

def seating(s,loc,a,box_seat=False,detail=False):
    # Each row turns around a tier-specific centre. The seatback leans
    # out and narrows above the shoulders. +local Y looks towards the stage.
    u=ort(a)
    n=-pol(a)
    def c(x,y,z):return loc+u*x+n*y+Z*z
    def rounded(width,d,b,y,z):
        return [c(x,y+t,z) for x,t in (
            (-width+b,-d),(width-b,-d),(width,-d+b),(width,d-b),
            (width-b,d),(-width+b,d),(-width,d-b),(-width,-d+b))]
    fabric="piping" if box_seat else "armchair"
    loft(s,fabric,[rounded(w,d,b,y,z) for w,d,b,y,z in [
        (.187,.188,.039,.047,.339),(.201,.221,.041,.045,.397),
        (.195,.216,.042,.045,.49),(.158,.177,.033,.041,.505)]],smooth=True,caps=True)
    loft(s,fabric,[rounded(w,d,b,y,z) for w,d,b,y,z in [
        (.191,.038,.019,-.146,.427),(.207,.054,.034,-.162,.626),
        (.208,.052,.032,-.212,.899),(.182,.054,.041,-.228,1.011),(.133,.044,.028,-.237,1.04)
    ]],smooth=True,caps=True)
    # Cast pedestal, swing pivot and both arm rests.
    box(s,"soot",c(0,-.025,.039),(.279,.212,.078),a)
    box(s,"coal",c(0,-.031,.203),(.117,.143,.29),a)
    box(s,"soot",c(0,-.049,.335),(.468,.076,.065),a)
    for d in (-1,1):
        y=d*.225
        box(s,"soot",c(y,-.037,.489),(.033,.042,.32),a)
        box(s,"velvet",c(y,.033,.656),(.042,.358,.047),a)
        if detail or box_seat:
            rod(s,"tinted",c(y,-.106,.621),c(y,-.144,.369),.017,9)
            p=c(d*.187,.192,.656)
            annulus_cup(s,p)
            box(s,"sandy",c(y,-.038,.667),(.035,.044,.016),a,.006)
    if detail:
        # Local hero armchairs. Retain the cut seam, dual arm control,
        # hinge and transducer envelope where a camera approaches them.
        for d in (-1,1):
            rod(s,"wear",c(d*.225,-.038,.432),c(d*.241,-.038,.432),.026,11)
            rod(s,"tubes",c(d*.238,-.038,.432),c(d*.245,-.038,.432),.016,9)
            pipe(s,"piping",[c(d*w,y,z) for w,y,z in (
                (.181,-.125,.507),(.189,-.123,.63),(.186,-.175,.889),
                (.16,-.186,1.005),(.116,-.207,1.033),(0,-.207,1.034))],.0034,7)
        for h in (.024,.061,.108):
            drum(s,"glow",.007,.681,.683,8,c(-.222,h,0))
        path=rounded(.184,.207,.044,.045,.492)
        tube(s,"piping",path+[path[0]],.0024,6)
        box(s,"soot",c(0,.034,.316),(.244,.27,.081),a,.021)
        drum(s,"tinted",.094,.242,.288,18,c(0,.031,0),.008)
        for k in range(7):
            box(s,"seam",c(.037*(k-3),-.235,.877),(.012,.043,.023),a)

def annulus_cup(s,p):
    drum(s,"carbon",.039,-.064,0,11,p)
    drum(s,"shadow",.0346,.0001,.001,12,p)
    ring(s,"bead",.037,0,.0049,12,5,p)


# Control elevations for the public level diagrams. The escalator spans
# are inferred from that section, not fabrication lengths.
MAIN=6.18
HOUSE=(0.,MAIN,11.106,15.43,22.834,33.01,40.92)
SOFFIT=MAIN+80*FT
# Centreline X, start Y, step count. Each vertical well contains two
# adjacent clear tracks separated by a pair of glass return balustrades.
WELLS=((1,2,31.8,-49.53,34),(4,6,36.6,-45.395,96),(6,7,43.19,-44.735,43))
ATRIUM_WIDTH=23.766

def foyer_edge(x):
    # Cambered edges flatten along the two landing runs.
    w=ATRIUM_WIDTH
    r=5.927
    t=abs(x)/w
    b=r-sqrt(max(0,r*r-max(0,abs(x)+r-w)**2))
    return -53.48+2.336*t**2+b,-20.21+2.396*t**2-b

def return_edge(level,x):
    c,r=((57,71.291),(57,71.291),(57,71.291),(39,52.417),
         (39,53.318),(31,52.391),(31,64.799))[level-1]
    inner=c-sqrt(max(.04,r*r-x*x))
    if level>=4:inner=min(inner,-13.928+.0061*x*x)
    return min(inner,sqrt(max(.082,61.031**2-x*x))-1.33)


def backbar(s,N,base):
    for i in range(N):
        p=base+(i-(N-1)*.5)*.521*X
        box(s,"umber",p+pt(0,.129,1.976),(.518,.044,2.04))
        box(s,"sunset",p+pt(.258,0,1.976),(.017,.293,2.04))
        for level in range(3):
            c=p+(1.035+.659*level)*Z
            box(s,"bronze",c,(.51,.307,.049))
            box(s,"glow",c-pt(0,.159,.008),(.51,.014,.026))
            if level<2:
                wheel(s,"honey",c+Z*.294,X,.185,.201,-.101,-.051,20)
            for j in range(3):
                h=.242+.096*sin(17*i+3*j+45*level)**2
                v=c+pt(.115*(j-1),-.011,.026)
                k=("lapis","rose-gold","brushed","bronze-fine","marine")[(i+j+level)%5]
                turn(s,k,[(.047,0),(.047,h*.643),(.04,h*.71),(.019,.822*h),(.018,h)],9,v)
                drum(s,"silver",.02,h*.92,h,9,v)
                drum(s,"cream" if j%2 else "ink",.048,.065,h*.57,9,v)

# Sloped collar. The casting bearings are set inside this enclosure.
SILL=72.553
CORNICE=RADIUS*cos(FOOT)
EDGE=6.372
BRIDGE_AZ=6*BAY
ENTRIES=(-11,-10,-9,-8,-4,-3,-2,2,3,4)
PORTALS=(-15,-13,-6,0,9,11,13,15)
BRIDGE=(4,5,6,7,8)

def curb(z):
    return SILL+z/PODIUM*(CORNICE-SILL)

# The bridge has a separate support system. Work in a frame rotated 67.5
# degrees towards the hotel; positive transverse coordinate points south.
THROAT=pt(-16.68,-101.41,0)
JOIN=-.324
HALF=6.853
FAN=2.5*BAY
LINK=36.728
SWEEP=-.616

def flare(t,u,z=0):
    # Cubic segments leave the arrival hall tangent to the circular
    # apron and meet a constant-width enclosure normal to its centreline.
    p=pol(FAN*u,74.963)
    q=THROAT+ort(JOIN)*HALF*u
    v=(1-t)
    return (v**3*p+3*v*v*t*(p+pol(FAN*u,9.417))+
            3*v*t*t*(q-pol(JOIN,8.857))+t**3*q+z*Z)

def link(t,x=0,z=0):
    a=JOIN+SWEEP*t
    v=(ort(JOIN)-ort(a))*(LINK/SWEEP)
    return THROAT+v+ort(a)*x+Z*z

def cap(t):
    return 10.338+2.553*(3*t*t-2*t*t*t)


def ease_area(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)

def site_line(a):
    d=abs((a+pi)%tau-pi)
    # Shape of model crop around the Sands Avenue side and south plaza.
    north=ease_area((1.14-d)*2.12)
    bridge=ease_area((.498-abs((a-.969+pi)%tau-pi))*4.12)
    plaza=ease_area((.544-abs((a+1.975+pi)%tau-pi))*4.21)
    curbline=90.741+5.631*north+6.531*plaza
    outer=curbline+11.728+35.83*bridge+9.191*plaza
    return curbline,outer
# Assembly: geosphere
def neighbouring(j,k):
    # Neighbours in fraction-of-turn coordinates measured in the 32 bays.
    x=k+latitude(j)/BAY
    stride=1 if j<=10 else 2
    adjacent=[(j,k-stride),(j,k+stride)]
    for n in (j-1,j+1):
        if n<0 or n>13:continue
        if max(n,j)<=10:
            near=x-latitude(n)/BAY
            corners=(near-.5,near+.5)
        elif max(n,j)==11:
            corners=(k-1,k,k+1) if j==11 else (k,) if k%2==0 else (k-1,k+1)
        elif max(n,j)==12:
            corners=(k,k+2) if n>j else (k-2,k)
        else:
            corners=(k,)
        adjacent.extend((n,t) for t in corners)
    return adjacent

def pipe_r(j):
    return .224 if j<5 else .207 if j<=9 else .177 if j<=11 else .146

def nozzle(s,p,v,r,facets=16):
    # Both machined flanges, paired nuts and a short bell transition.
    w=v.normalized()
    u=w.orthogonal().normalized()
    n=w.cross(u)
    def at(t):return p+v*t
    tube(s,"steel-cast",[at(t) for t in (.14,.39,.69,.93,1)],[
        r*1.56,r*1.38,r*1.12,r*1.105,r*1.195],facets,False)
    rod(s,"grid",at(.906),at(.99),1.57*r,facets)
    rod(s,"grid",at(1),at(1.085),1.57*r,facets)
    rod(s,"seam",at(.981),at(1.015),1.43*r,facets)
    rod(s,"wear",at(1.081),at(1.103),r*1.058,facets)
    for a in circle(0,tau,16)[:-1]:
        d=(u*cos(a)+n*sin(a))*r*1.328
        rod(s,"wear",at(.862)+d,at(.913)+d,.116*r,6)
        rod(s,"wear",at(1.076)+d,at(1.131)+d,.113*r,6)

def knuckle(s,j,k):
    p=joint(j,k)
    r=pipe_r(j)
    oval(s,"steel-cast",p,(r*1.944,r*1.944,r*1.944),20,14)
    for n,t in neighbouring(j,k):
        d=joint(n,t)-p
        g=pipe_r(min(j,n))
        nozzle(s,p,d.normalized()*(g*4.63),g)

def geosphere(root):
    palette()
    parent=node("geosphere",root,display_layer="lattice",bearings=32,latitude_rings=14)
    sockets=node("castings",parent)
    members=skin()
    feet=skin()
    # A two-bay repeat preserves the different diagonals at the crown.
    for j in range(14):
        for k in range(2 if j<=10 else 1):
            p=joint(j,k)
            if j>0:
                s=skin()
                knuckle(s,j,k)
                src=radial_set(s,"cast-node",sockets,16)
                src["course"]=j
            for n,t in neighbouring(j,k):
                if n==j and t<k or n<j:continue
                q=joint(n,t)
                d=(q-p).normalized()
                r=pipe_r(j)
                rod(members,"tubes",p+d*(r*4.58),q-d*(r*4.58),r,20)
            if j==13:
                rod(members,"tubes",p,CENTER+Z*SKIN,.167,16)
            if j==0:
                a=latitude(j)+k*BAY
                box(feet,"concrete",p-.25*Z,(2.67,2.13,1.184),a,.063)
                box(feet,"captive",p+.411*Z,(2.416,1.96,.145),a,.032)
                for dx in (-1.036,-.719,.719,1.036):
                    for dy in (-.778,.778):
                        u=p+ort(a)*dx+pol(a,dy)
                        rod(feet,"stainless",u+.41*Z,u+.627*Z,.063,6)
                        rod(feet,"captive",u+.622*Z,u+.678*Z,.044,10)
                for n,t in neighbouring(j,k):
                    q=joint(n,t)
                    rod(feet,"steel-cast",p,(q-p).normalized()*1.16+p,.289,18)
    radial_set(members,"hollow-sections",parent,16)
    radial_set(feet,"ground-pair",parent,16)
    s=skin()
    p=EQ+SKIN
    drum(s,"grid",.887,p-.228,p+.20,64,bevel=.054)
    ring(s,"wear",.689,p+.243,.056,64)
    finish(s,"oculus-hub",parent)

# Assembly: catwalks
def catwalks(root):
    palette()
    group=node("access-steel",root,display_layer="lattice")
    truss=skin()
    grate=skin()
    apron=skin()
    for j in range(1,14):
        b=LAT[j]
        a=latitude(j)
        width=BAY*(2 if j>10 else 1)
        r=SKIN*cos(b)
        z=EQ+SKIN*sin(b)
        for seg in range(1 if j>10 else 2):
            u=a+seg*width
            q=u+width
            p=pol(u,r,z)
            end=pol(q,r,z)
            y=pol((u+q)*.5)
            # Walkways run behind the straight chords, with space to
            # traverse past their wider node flanges.
            def w(k,d=0,h=0):
                return p.lerp(end,k)-y*(.83+d)+Z*(-.185+h)
            def run(s,k,d,h,W,H):
                beam(s,k,w(0,d,h),w(1,d,h),W,H)
            run(grate,"decks",.617,-.053,1.264,.106)
            for d in (0,1.232):
                run(grate,"service",d,.029,.069,.214)
                for h in (.543,1.115):
                    run(grate,"steel-cast",d,h,.033,.047)
            for line in range(1,10):
                run(grate,"tray",.123*line,.003,.042,.006)
            slots=6 if j<=8 else 4 if j<12 else 3
            for i in range(slots):
                t=(i+.5)/slots
                for d in (0,1.232):
                    beam(grate,"grid",w(t,d,-.086),w(t,d,1.147),.04,.04)
                beam(grate,"service",w(t,-.831,-.149),w(t,1.326,-.149),.12,.136)
                rod(grate,"grid",w(t,-.72,0),w(t,1.196,-.185),.052,8)
                beam(grate,"service",w(t,1.225,-.116),w(t,1.225,-.788),.074,.09)
                beam(grate,"service",w(t,1.225,-.755),w(t-.34/slots,1.225,-.165),.058,.067)
                if i%3==0:
                    box(grate,"glow",w(t,1.231,.984),(.261,.071,.069),u+.5*width)
            # Spacers swivel between the straight member and curved trellis.
            count=4 if j<10 else 3
            for i in range(count):
                t=(i+.44)/count
                g=u+width*t
                v=normal(g,b)
                base=p.lerp(end,t)
                head=bulb(g,b,RADIUS-.195)
                rod(truss,"grid",base,head,.083,10)
                rod(truss,"wear",base+v*.121,base+v*.264,.174,12)
                rod(truss,"service",head-v*.33,head,.146,12)
                rod(truss,"wear",head-v*.106,head,.224,13)
                beam(truss,"tubes",p.lerp(end,max(0,t-.072)),head-v*.237,.068,.091)
                beam(truss,"tubes",p.lerp(end,min(1,t+.072)),head-v*.237,.068,.091)
            # Service trunk inside the handrail carries power and data.
            for d in (1.382,1.52):
                rod(grate,"tray",w(0,d,.045),w(1,d,.045),.061,7)
            for d in (0,1.17):
                corner=pol(q,1)
                beam(grate,"decks",w(1,d,-.059),end-corner*(d+.83)-Z*.244,.167,.1)
    # Upper oculus, service grating and terminal mast.
    for r in (1.46,4.42,7.63):
        z=EQ+SKIN-r*r/(2*SKIN)
        ring(apron,"steel-cast",r,z,.107,144,10)
    annulus(apron,"service",.678,4.516,EQ+SKIN-.235,EQ+SKIN-.119)
    for j in range(16):
        a=j*tau/16+latitude(13)
        for r in (1.04,4.3):
            rod(apron,"grid",pol(a,r,109.75),pol(a,r,110.72),.034,9)
    for r in (1.04,4.3):
        for z in (110.24,110.71):
            ring(apron,"grid",r,z,.028,128,7)
    finish(apron,"upper-hatch",group)
    radial_set(grate,"maintenance-decks",group,16)
    radial_set(truss,"screen-standoffs",group,16)

# Assembly: carriers
def carriers(root):
    palette()
    parent=node("exterior-trellis",root,display_layer="trellis")
    # Curved aluminium rails on stand-offs. The near faces of the rails
    # sit 33 mm behind the lens plane. Leave the voids between rows open.
    tracks={}
    braces=skin()
    for j in range(ROWS):
        b,count,n,phase=array_row(j)
        key=count
        r=RADIUS-.056
        s=tracks.setdefault(key,skin())
        steps=max(4,ceil(cos(b)*384/count))
        xz=[((r+h)*cos(b)-t*sin(b),EQ+(r+h)*sin(b)+t*cos(b)) for h,t in
            ((-.024,-.023),(.023,-.023),(.023,.023),(-.024,.023))]
        for k,u in enumerate(xz):
            turn(s,"tray",[u,xz[(k+1)%4]],steps,arc=(0,tau/count))
    for k,s in tracks.items():
        radial_set(s,"led-tracks",parent,k)
    for j in range(1,14):
        # A pair of gores spans each longitude bay. Hollow subframes
        # extend back to the short offset struts on each structural ring.
        low=FOOT if j==1 else LAT[j]
        high=LAT[j+1] if j<13 else Q
        div=4 if j<10 else 3 if j==10 else 2 if j<13 else 1
        for idx in range(div):
            a=BAY*(idx+.44)/div+latitude(j)
            g=BAY*(idx+.44)/div+latitude(min(13,j+1))
            if j<10:g=a
            points=[bulb(a+(g-a)*t,low+(high-low)*t,RADIUS-.132) for t in circle(0,1,10)]
            for p,q in zip(points,points[1:]):
                beam(braces,"grid",p,q,.075,.106,pol(a))
            if not idx:
                tube(braces,"tray",[p-.063*ort(a) for p in points],.021,6,False)
        for b in (low,(low+high)/2):
            ring(braces,"grid",(RADIUS-.181)*cos(b),EQ+(RADIUS-.181)*sin(b),.049,12,7,arc=(0,BAY))
    radial_set(braces,"mega-panel-frames",parent,32)

# Assembly: diodes
def remote_disc(s,p,u,v,d):
    # Individual disc plus returns onto the rail. The service window
    # replaces the general section with 121 fully wired modules.
    hull=[p+u*x+v*z for x,z in ((-.016,-.039),(.016,-.039),(.039,-.016),(.039,.016),
         (.016,.039),(-.016,.039),(-.039,.016),(-.039,-.016))]
    start=len(s["v"])
    s["v"].extend(hull)
    s["v"].extend((p-.042*d-.026*u,p-.042*d+.026*u))
    face(s,"puck",list(range(start,start+8)))
    for a,b,c in ((1,0,8),(8,9,1),(4,9,5),(8,5,9)):
        face(s,"puck",[start+a,start+b,start+c])

def breadboard(s):
    # Local light direction +Z. The connector and fork clamp around
    # the aluminium rail, seven fins rise alongside the controller box.
    drum(s,"baffle",.0396,-.033,-.0072,48,bevel=.0027)
    drum(s,"pcb",.0335,-.008,-.005,48,bevel=.0006)
    ring(s,"socket",.0361,-.0049,.0032,48,9)
    ring(s,"wear",.0319,-.00448,.00061,48,7)
    for x,y in lamps():
        rod(s,"wear",(x,y,-.005),(x,y,-.00381),.00248,10)
        rod(s,"led-off",(x,y,-.00381),(x,y,-.00314),.00185,12)
    for a in circle(0,tau,6)[:-1]:
        p=pol(a,.036)
        drum(s,"wear",.0014,-.0036,-.00141,8,p)
        box(s,"ink",p-Z*.0014,(.00044,.00198,.00013),a)
    for k in (-1,1):
        box(s,"tubes",(.0402*k,0,-.018),(.005,.048,.024),bevel=.0018)
        rod(s,"grid",pt(.034*k,0,-.022),pt(.045*k,0,-.022),.0079,12)
        rod(s,"wear",pt(.045*k,0,-.022),pt(.047*k,0,-.022),.0045,6)
        box(s,"service",(0,.0253*k,-.055),(.063,.0041,.047),bevel=.00063)
        box(s,"socket",(0,.0253*k,-.084),(.063,.0092,.012))
    for k in range(-3,4):
        box(s,"service",(.008*k,0,-.031),(.003,.068,.016))
    box(s,"baffle",(0,0,-.087),(.058,.043,.015),bevel=.003)
    tube(s,"gutta",[(0,.013,-.091),(.032,.023,-.101),(.063,.031,-.095),
         (.086,.034,-.086),(.126,.029,-.094),(.157,.028,-.101),(.183,.015,-.095)],.0017,8)
    box(s,"wear",(.026,.016,-.096),(.014,.009,.008),bevel=.001)

def diodes(root):
    palette()
    parent=node("led-pucks",root,display_layer="trellis")
    src=None
    total=1
    batches={}
    for j in range(ROWS):
        b,g,n,phase=array_row(j)
        total+=g*n
        near=17<=j<=27
        s=batches.setdefault((g,near),skin())
        if near:detail=batches.setdefault((0,True),skin())
        for i in range(n):
            a=tau*(i+phase)/(n*g)
            w=normal(a,b)
            p=CENTER+RADIUS*w
            u=ort(a)
            v=w.cross(u)
            remote_disc(s,p-w*.009,u,v,w)
            if near:
                if 2<=i<=12:
                    if src is None:
                        board=skin()
                        breadboard(board)
                        src=finish(board,"48-diode-module",parent,p,a)
                        obj=src
                    else:
                        obj=repeat(src,parent,p,a)
                    obj.rotation_euler.x=Q-b
                else:remote_disc(detail,p-w*.009,u,v,w)
    for (g,spare),s in batches.items():
        if not g:
            finish(s,"service-surround",parent)
        elif spare:
            src=finish(s,"lower-field",parent,az=tau/g)
            for k in range(2,g):repeat(src,parent,az=k*tau/g)
        else:
            radial_set(s,"puck-array",parent,g)
    cap=skin()
    breadboard(cap)
    finish(cap,"pole-module",parent,(0,0,HEIGHT))
    parent["pucks"]=total

# Assembly: optical_surface
def optical_surface(root):
    palette()
    # Two texture coordinates on a separate light field. The first
    # parameterizes a single image across *all* the mega-panels. The
    # second describes the exact local, staggered emitter grid including
    # its changing repeat count near the pole. Normal texture filtering
    # integrates the subpixel emitters when seen from the Strip.
    paint("light-field","090a0d",0,.86,.97,1.512).use_backface_culling=True
    s=skin()
    tex=[]
    rows=[]
    for j in range(ROWS):
        b,g,n,phase=array_row(j)
        # Each sector of the linked rail repeats g times around this row.
        lamps_per_turn=g*n
        sectors=384 if not 17<=j<=27 else 768
        low=FOOT+j*STEP
        high=FOOT+(j+1)*STEP
        width=2*pi/sectors
        first=len(s["v"])
        for k in range(sectors):
            a=k*width
            s["v"].extend((bulb(a,low),bulb(a,high)))
        for k in range(sectors):
            l=first+k*2
            r=first+((k+1)%sectors)*2
            f=(k*lamps_per_turn/sectors+.5-phase)%1
            t=f+lamps_per_turn/sectors
            u=k/sectors
            v=(k+1)/sectors
            h=j/ROWS
            w=(j+1)/ROWS
            if j==ROWS-1:
                face(s,"light-field",[l,r,l+1],True)
                tex.extend((u,h,v,h,(u+v)/2,w))
                rows.extend((f,0,t,0,(f+t)/2,1))
            else:
                face(s,"light-field",[l,r,r+1,l+1],True)
                tex.extend((u,h,v,h,v,w,u,w))
                rows.extend((f,0,t,0,t,1,f,1))
    obj=finish(s,"exosphere-phosphor",root,display_layer="light")
    mesh=obj.data
    for key,data in (("Vista",tex),("Array",rows)):
        layer=mesh.uv_layers.new(name=key)
        layer.data.foreach_set("uv",data)
    mesh.update()

# Assembly: aperture
def aperture(root):
    # At street distance each pixel integrates many emitters. Let the
    # glow cover the gaps to keep the trusses from silhouetting on the
    # lit screen. Up close the front plate still separates all 48 LEDs.
    m=materials["light-field"]
    # Power-of-two mip levels preserve the mean when each puck is
    # subpixel. A 3x3 -> 1x1 hardware blit can sample just the centre
    # of the dark plate and make the whole exosphere see-through.
    n=512
    data=[]
    points=lamps()
    for j in range(n):
        v=((j+.5)/n-.5)*LED_PITCH
        for i in range(n):
            u=((i+.5)/n-.5)*LED_PITCH
            r2=u*u+v*v
            alpha=.992+.008*exp(-r2*175)
            if r2<.001317:
                d=min((x-u)**2+(y-v)**2 for x,y in points)
                blend_weight=min(1,(.001317-r2)*4757)
                bright=min(1,.221+.187*exp(-d*17650)+.893*exp(-d*247000))
                alpha+=(bright-alpha)*blend_weight
            data.extend((.036,.043,.059,alpha))
    img=bpy.data.images.new("48 LED aperture",n,n,alpha=True)
    img.pixels.foreach_set(data)
    img.update()
    img.pack()
    nt=m.node_tree
    bs=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
    uv=nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map="Array"
    uv.location=(-804,-54)
    tex=nt.nodes.new("ShaderNodeTexImage")
    tex.image=img
    tex.location=(-531,-52)
    nt.links.new(uv.outputs[0],tex.inputs[0])
    nt.links.new(tex.outputs[1],bs.inputs["Alpha"])

# Assembly: corona
from mathutils import noise

def ease(x):
    k=max(0.,min(1.,x))
    return k*k*(3.-2.*k)

def blend(a,b,t):
    return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t)

def iris(x,y,r,haze):
    # Polar fibre bundles of several lengths emerge from the collarette.
    c=x/max(.000001,r)
    s=y/max(.000001,r)
    a=atan2(y,x)
    t=r/.459
    F=noise.fractal((17*c,17*s,5*t),.67,2.1,5)
    groove=noise.noise((13*c,13*s,t))
    edge=.356+.025*groove
    storm=.57+.053*F+.031*sin(a*13+.5)+.082*groove
    warp=.44*noise.noise((c*17,t*6,s*17))+.96*F+.24*sin(14*a-.84)
    threads=noise.fractal((75*c+warp,75*s+warp,11*t),.71,2.309,4)
    shadow=min(1,1.07-y*.61)
    lum=max(.034,min(1.26,.615+.291*threads+.236*F+.19*haze))
    light=ease((1.01-t-.023*F)/.23)*(.816+.23*cos(t*28+F*1.7))
    centre=ease((t-edge)*23)
    inner=ease((t-.417)*18)*ease((.621-t+F*.037)*18)
    veins=abs(t-storm+.028*threads)
    lace=exp(-veins*75)*.43+.34*exp(-veins*20)
    colour=blend((.044,.223,.414),(.212,.813,.814),ease(.43+.338*F-.194*threads))
    colour=blend(colour,(1.,.612,.173),ease((.538-t+F*.059-threads*.042)*14))
    col=tuple((.033+.04*i+lum*light*(1.46-.22*abs(F))*k+lace*(.87,.639,.31)[i]+
        .056*threads+.082*inner)*shadow for i,k in enumerate(colour))
    pupil=(.006+.019*abs(haze),.009+.021*abs(haze),.017+.026*abs(haze))
    return blend(pupil,col,centre)

def night(x,y,z,h):
    # An original, contiguous auroral counter-hemisphere. Evaluating the
    # noise on the unit sphere avoids a stitching seam around longitude 0.
    u=z-.12-.35*sin(y*3+1.67*x)-.08*h
    veils=noise.fractal((4*x,6*y,9*z+.13*h),.71,2.17,6)
    light=.105+.811*exp(-7*u*u)
    fold=sin(11*u+1.8*h+1.35*veils)
    f=light*max(.022,.47+.38*veils+.38*fold)
    dust=.237*max(0,h+veils+.29)**2
    glint=noise.noise((x*221,y*221,z*221))
    star=ease((glint-.585)*5.63)**2
    return (.013+.38*f+.88*dust+star,.036+1.19*f+.49*dust+star,
            .092+1.03*f+.86*dust+.093*h+star)

def chroma(x,y,z):
    # Original light study. The pupil faces the approach from Sands.
    h=noise.fractal((4*x+1,4*y,4*z),.727,2.14,6)
    if z<=.08:return night(x,y,z,h)
    r=sqrt(x*x+y*y)
    if r>.435:
        cold=.812+min(0.,.071-.317*y)-.124*x+.044*h
        sclera=(cold+.043,cold+.077,cold+.119)
        a=atan2(y,x)
        branch=noise.fractal((9.1*x,9.1*y,9.1*z+49),.662,2.324,5)
        distance=abs(sin(a*39+.87*branch+3.2*h+.62*sin(a*17+2*z)))
        red=ease((r-.5)*2.87)*exp(-distance*12)*.18
        sclera=blend(sclera,(.863,.201,.167),red)
        limb=ease((.873-z+.033*h)*1.927)
        sclera=blend(sclera,(.137,.227,.368),limb*.896)
        colour=blend(sclera,night(x,y,z,h),ease((.511-z+.041*h)*2.45)) if z<.61 else sclera
    if r<.479:
        shade=iris(x,y,r,h)
        colour=shade if r<=.435 else blend(shade,colour,ease((r-.444+.003*h)/.022))
    # Glints on the convex surface and a bank of distant reflected lights.
    if z>.80:
        m=x*.837-y*.547+.254
        n=x*.547+y*.837-.102
        spot=exp(-129*(m*m+2.52*n*n))
        bright=ease((.076-abs(m))*152)*ease((.023-abs(n+.21*m*m))*244)
        bright*=.32+.68*ease((abs(sin(64*m+.32))-.041)*47)
        bright+=ease((.016-hypot(m-.124,n+.026))*199)
        glow=exp(-241*((x-.251)**2+(y+.273)**2))*.33
        colour=blend(colour,(1,1,1),min(1,bright+spot*.43+glow))
    return colour

def corona(root):
    w,h=2432,720
    data=[]
    a0=-38*D
    b0=16.21*D
    ca,sa=cos(b0),sin(b0)
    angles=[(sin((i+.5)*tau/w-a0),cos((i+.5)*tau/w-a0)) for i in range(w)]
    for j in range(h):
        b=FOOT+(Q-FOOT)*(j+.5)/h
        c,s=cos(b),sin(b)
        for u,v in angles:
            x,y,z=c*u,s*ca-c*v*sa,c*v*ca+s*sa
            r,g,bv=chroma(x,y,z)
            data.extend((r,g,bv,1))
    img=bpy.data.images.new("Eye over the valley",w,h,alpha=False)
    img.pixels.foreach_set(data)
    img.update()
    img.pack()
    nt=materials["light-field"].node_tree
    bs=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
    tex=nt.nodes.new("ShaderNodeTexImage")
    tex.image=img
    tex.location=(-532,330)
    uv=nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map="Vista"
    uv.location=(-804,334)
    nt.links.new(uv.outputs[0],tex.inputs[0])
    nt.links.new(tex.outputs[0],bs.inputs["Emission Color"])

# Assembly: dome_roof
def dome_roof(root):
    palette()
    frame=node("venue-dome",root,display_layer="dome")
    shell=node("membrane",frame,display_layer="skin")
    shell_courses=skin()
    rails=skin()
    cage=skin()
    pressure=skin()
    # Thin concrete on corrugated decking. Annular waterproofing strips.
    for j in range(24):
        v,w=DOME*j/24,DOME*(j+1)/24
        profile=[(u,roof(u)) for u in circle(w,v,3)]
        turn(shell_courses,"membrane-a" if j%3 else "membrane-b",profile,12,arc=(0,BAY))
        if j>0:
            ring(shell_courses,"seam",v,roof(v),.028,12,6,arc=(0,BAY))
    section(shell_courses,["dark","ribbed","charcoal"],
       [(DOME,SEAT-.324),(DOME+.159,SEAT-.162),(DOME,SEAT)],16,(0,BAY))
    for j in range(6):
        a=j*BAY/6
        pts=[pol(a,u,roof(u)+.014) for u in circle(2.70,DOME,24)]
        tube(shell_courses,"flint",pts,.019,6)
    # Separate underside for the composite slab.
    turn(shell_courses,"ribbed",[(r,roof(r)-.254) for r in circle(0,DOME,40)],12,arc=(0,BAY))
    annulus(shell_courses,"grid",DOME,FACADE+.028,SEAT-.81,SEAT,14,(0,BAY))
    annulus(shell_courses,"tray",FACADE-.22,FACADE+.071,SEAT,SEAT+.68,14,(0,BAY))
    for i in range(11):
        v=DOME+.325+i*.531
        ring(shell_courses,"service",v,SEAT+.039,.033,14,5,arc=(0,BAY))
    radial_set(shell_courses,"concrete-roof",shell,32,az=BAY*.5)
    # The inner compression assembly joins the segment tips. Radial
    # purlins and diaphragms brace the infill above the upper ring.
    for r,h in ((RING,3.239),(RING-1.107,3.111)):
        z=roof(r)-.30
        section(pressure,["grid","tubes","grid","tubes"],
            [(r-.163,z-h),(r+.163,z-h),(r+.163,z),(r-.163,z)],8,(0,BAY))
        for k in (z-h,z):
            annulus(pressure,"steel-cast",r-.326,r+.326,k-.036,k+.034,8,(0,BAY))
    for a in (0,BAY*.5):
        for h in (.613,3.261):
            girder(pressure,"tubes",pol(a,RING-1.22,roof(RING)-h+.147),
                pol(a,RING+.18,roof(RING)-h),.229,.42,.023)
    for r in (2.317,5.957,10.352):
        ring(pressure,"grid",r,roof(r)-.547,.129,6,9,arc=(0,BAY))
    for u,v in zip((.04,2.317,5.957,10.352),(2.317,5.957,10.352,RING-1.107)):
        girder(pressure,"service",pol(0,u,roof(u)-.56),pol(0,v,roof(v)-.56),.225,.513,.023)
        rod(pressure,"grid",pol(BAY,u,roof(u)-.63),pol(0,v,roof(v)-.63),.072,8)
    radial_set(pressure,"crown-compression-ring",frame,32,az=BAY*.5)
    # Radial trusses and K diaphragms. The two chords do not coincide.
    stations=[RING+(DOME-RING)*t/12 for t in range(13)]
    def pt_at(j,a=0,lo=False):
        r=stations[j]
        return pol(a,r,roof(r)-.679-(2.502+.948*sin(j*pi/12) if lo else 0))
    for j in range(13):
        p,q=pt_at(j),pt_at(j,0,True)
        p1,q1=pt_at(j,BAY),pt_at(j,BAY,True)
        girder(cage,"tubes",p,q,.243,.304,.025,ort(0))
        girder(cage,"service",p,p1,.288,.533,.025)
        if not j%2:
            girder(cage,"grid",q,q1,.241,.439)
            for a,b in ((p,q1),(q,p1)):rod(cage,"tubes",a,b,.078,9)
        for f in (p,q):
            box(cage,"grid",f,(.48,.833,.628),bevel=.016)
            for sign in (-1,1):
                box(cage,"tubes",f+sign*.256*X,(.049,.862,.593))
                for y in (-.349,-.215,.215,.349):
                    for z in (-.22,.22):
                        g=f+Y*y+Z*z+sign*.245*X
                        rod(cage,"wear",g,g+.085*sign*X,.0395,6)
        if j>=12:continue
        pn,qn=pt_at(j+1),pt_at(j+1,0,True)
        girder(cage,"tubes",p,pn,.481,.686,.038)
        girder(cage,"tubes",q,qn,.398,.447,.031)
        girder(cage,"grid",p if j%2 else q,qn if j%2 else pn,.221,.277,.025)
        rod(cage,"grid",p if j%2 else p1,pt_at(j+1,BAY if j%2 else 0),.096,10)
        for u in range(1,5):
            f=u/5
            girder(cage,"service",p.lerp(p1,f),pn.lerp(pt_at(j+1,BAY),f),.127,.238,.013)
    radial_set(cage,"roof-truss",frame,32,az=BAY*.5)
    for h in (SEAT-3.42,SEAT-.758):
        annulus(rails,"steel-cast",DOME-.647,DOME+.61,h-.081,h+.081,384)
    annulus(rails,"tubes",DOME-.077,DOME+.077,SEAT-3.42,SEAT-.758,384)
    ring(rails,"service",DOME-.865,SEAT-2.28,.148,384)
    finish(rails,"springing-ring",frame)
    # The outside flange is at the 440 ft line. Short knee frames tie
    # each arch to the second set of columns and the peripheral box.
    banding=skin()
    outer=TIE
    inner=TIE-1.632
    for h in (SEAT-3.42,SEAT-.758):
        annulus(banding,"steel-cast",inner,outer,h-.081,h+.081,512)
    for r in (inner+.171,outer-.174):
        annulus(banding,"tubes",r-.057,r+.057,SEAT-3.42,SEAT-.758,512)
    finish(banding,"tension-ring",frame)
    bent=skin()
    for i in range(4):
        a=BAY*i/4
        u=SEAT-3.395
        v=SEAT-.805
        for r in (inner+.054,outer-.051):
            p=pol(a,r,u)
            beam(bent,"grid",p,pol(a,r,v),.075,.166,ort(a))
        for h in (u,v):
            girder(bent,"grid",pol(a,DOME+.06,h),pol(a,TIE-.85,h),.334,.481,.031)
        if i%2==0:
            girder(bent,"tubes",pol(a,DOME+.25,v),pol(a,inner+.178,u),.226,.344,.027)
            girder(bent,"tubes",pol(a,DOME+.25,u),pol(a,inner+.178,v),.226,.344,.027)
        for y in (u+.315,v-.315):
            box(bent,"steel-cast",pol(a,outer-.073,y),(.402,.124,.413),a,.016)
            for dx in (-.117,.117):
                for dh in (-.119,.119):
                    rod(bent,"wear",pol(a,outer-.044,y+dh,dx),pol(a,outer+.034,y+dh,dx),.037,6)
    radial_set(bent,"ring-link",frame,32,az=BAY*.5)

# Assembly: chassis
def chassis(root):
    palette()
    frame=node("perimeter-frame",root)
    shell=node("venue-facade",frame,display_layer="skin")
    cladding=skin()
    columns=skin()
    threshold=skin()
    gallery=skin()
    # Pairs of perimeter columns behind the acoustic envelope.
    for r in (DOME,66.26):
        for k,(lo,hi) in enumerate(zip(LEVELS,LEVELS[1:])):
            if k<=4:
                box(columns,"flint",(0,-r,(lo+hi)/2),(1.128,1.128,hi-lo),bevel=.059)
                box(columns,"concrete",(0,-r,hi-.512),(1.64,1.47,.591),bevel=.045)
            else:
                girder(columns,"grid",pol(0,r,lo),pol(0,r,hi),.67,.67,.065,Y)
                for z in (lo+.543,hi-.546):
                    box(columns,"tubes",(0,-r,z),(.769,.755,.276))
            if k in (0,4,5,6,7,8):
                girder(columns,"grid",pol(0,r,hi-.784),pol(BAY,r,hi-.784),.475,.834,.057)
        for side in (-.538,.538):
            for i in range(4):
                h=SEAT-4.23+i*.28
                rod(columns,"wear",pol(0,r-.412,h,side*.55),pol(0,r+.412,h,side*.55),.054,6)
    for a in (0,BAY*.5):
        for z in LEVELS[1:]:
            girder(columns,"tubes",pol(a,DOME,z-.741),pol(a,66.21,z-.741),.413,.823,.046)
    for k in range(5,9):
        lo,hi=LEVELS[k:k+2]
        for a,b in ((0,BAY),(BAY,0)):
            beam(columns,"service",pol(a,66.3,lo-.567),pol(b,66.3,hi-.65),.259,.259)
    radial_set(columns,"paired-columns",frame,32,az=BAY/2)
    for i in range(6):
        a=pi+(i-2.5)*BAY
        r=DOME
        box(threshold,"tubes",pol(a,r,SEAT-4.4),(1.54,1.52,1.78),a,.036)
    for rr in (DOME-.663,DOME+1.145):
        z=SEAT-5.59
        # Segmented transfer assemblies over the back-of-stage service portal.
        for j in range(7):
            p=pol((12.5+j)*BAY,rr,z)
            q=pol((13.5+j)*BAY,rr,z)
            beam(threshold,"grid",p,q,.667,18*FT)
            for k in (-1,1):beam(threshold,"tubes",p+k*2.68*Z,q+k*2.68*Z,.969,.159)
    finish(threshold,"composite-transfer",frame)
    # The metal envelope is set back behind the LED grid. Service
    # passages and the bridge/ground portals remain open on arrival.
    f=FACADE
    n=32
    z0=10.39
    band(cladding,"dark",f,(SEAT+z0)/2,SEAT-z0,n,(0,BAY))
    for j in range(n):
        a=BAY*j/n
        b=BAY*(j+1)/n
        # Standing seams folded away from the weather face.
        for k in range(4):
            start=(0,.29,.40,.78,1)[k]
            stop=(0,.29,.40,.78,1)[k+1]
            r=(0.,0.,.088,.088,0.)
            p=pol(a+(b-a)*start,f+.027+r[k])
            q=pol(a+(b-a)*stop,f+.027+r[k+1])
            pane(cladding,"ribbed",p+z0*Z,q+z0*Z,p+SEAT*Z,q+SEAT*Z,.009)
        if j%8==0:
            rod(cladding,"grid",pol(a,f+.134,z0),pol(a,f+.134,SEAT+.186),.063,9)
    for z in LEVELS[2:]:
        ring(cladding,"bead",f+.056,z,.079,32,8,arc=(0,BAY))
    radial_set(cladding,"standing-seam-wall",shell,32)
    for i in range(32):
        u=(i if i<16 else i-32)
        a=(u-.5)*BAY
        b=(u+.5)*BAY
        if abs(u) not in (2,3,4) and u not in (-8,-9,-10,-11):
            annulus(gallery,"concrete",f-.294,f,0,6.18,16,(a,b))
        if 4<=u<=8 or u in (-2,-3,-4):
            continue
        annulus(gallery,"ribbed",f-.22,f,6.18,z0,16,(a,b))
    finish(gallery,"service-belt",frame)

# Assembly: auditorium_screen
def auditorium_screen(root):
    palette()
    board=node("immersive-surface",root)
    # Parameterization of the tapered screen. At the last rows the
    # edge becomes tangent. Sample those rows quadratically in Z.
    m=paint("inner-film","030406",0,.763,1,1.77)
    m.use_backface_culling=True
    bs=next(n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
    bs.inputs["Specular IOR Level"].default_value=.022
    s=skin()
    rows=[latitude_at(EDGE_Z*(2*t-t*t)) for t in circle(0,1,179)]
    rows.extend(circle(LIP_ANGLE,Q,94)[1:])
    uvs=[]
    sides=384
    for j,b in enumerate(rows):
        angle=spread(DATUM+MEDIA*sin(b))
        cols=1 if j==len(rows)-1 else sides+1
        p=len(s["v"])
        v=(b-FLOOR_ANGLE)/(Q-FLOOR_ANGLE)
        for i in range(cols):
            a=(2*i/sides-1)*angle
            s["v"].append(media(a,b))
        if not j:continue
        lo=rows[j-1]
        edge=spread(DATUM+MEDIA*sin(lo))
        h=(lo-FLOOR_ANGLE)/(Q-FLOOR_ANGLE)
        for i in range(sides):
            a=(2*i/sides-1)/tau
            l=p-(sides+1)+i
            uvs.extend((.5+a*edge,h,.5+(a+2/(tau*sides))*edge,h))
            if cols==1:
                face(s,"inner-film",[l,l+1,p],True)
                uvs.extend((.5+a*angle,v))
            else:
                face(s,"inner-film",[l,l+1,p+i+1,p+i],True)
                uvs.extend((.5+(a+2/(tau*sides))*angle,v,.5+a*angle,v))
    screen=finish(s,"immersive-led",board,pixel_pitch_mm=9)
    mesh=screen.data
    mesh.uv_layers.new(name="Vault").data.foreach_set("uv",uvs)
    mesh.update()
    # Turned-down black perimeter and expansion gasket.
    s=skin()
    for d in (-1,1):
        for dep,wire,key in ((.28,.342,"soot"),(.078,.104,"tray"),(.58,.35,"charcoal")):
            tube(s,key,[media(d*spread(DATUM+MEDIA*sin(b)),b,dep)
                for b in rows[1:180]],wire,10)
    finish(s,"acoustic-border",board)

# Assembly: suspension
def suspension(root):
    palette()
    parent=node("media-suspension",root)
    panels=skin()
    rails=skin()
    frames=skin()
    speakers=skin()
    hanger=skin()
    # Independent backs at ~1.15 m pitch with a steel adjusting rail.
    # Chords are kept outside the smooth front surface, including the
    # rapidly curving upper corners. The first course meets a curb.
    for j in range(92):
        v=FLOOR_ANGLE+(Q-FLOOR_ANGLE)*j/92
        w=FLOOR_ANGLE+(Q-FLOOR_ANGLE)*(j+1)/92
        lo=max(v,latitude_at(.188))
        hi=w-.00036
        h=(lo+hi)*.5
        left=spread(DATUM+MEDIA*sin(lo))
        right=spread(DATUM+MEDIA*sin(hi))
        count=max(6,round(2*left*cos(h)*MEDIA/1.152))
        for i in range(count):
            a=left*(2*i/count-1)
            b=left*(2*(i+1)/count-1)
            u=media(a+.000116,lo,.094)
            t=media(b-.000116,lo,.094)
            A=media(a+.000116,hi,.094)
            B=media(b-.000116,hi,.094)
            if j<91:
                g=normal(pi-(a+b)/2,h)*.109
                loft(panels,"baffle",[[p,q,q+g,p+g] for p,q in ((u,t),(A,B))],smooth=False,caps=True)
            else:solid(panels,"baffle",[u,t,A])
            if j<91 and i%2==0:
                p=media(a,h,.24)
                n=normal(pi-a,h)
                rod(rails,"grid",p-n*.085,p+n*.174,.049,7)
                if i%8==0:
                    rod(rails,"wear",p+n*.088,p+n*.143,.089,7)
        curve_count=max(12,round(left*cos(h)*67))
        tube(rails,"service",[media(k,h,.354) for k in circle(-left,left,curve_count)],.071,7)
        if right-left>.001:
            for d in (-1,1):
                p,q=media(d*left,hi,.147),media(d*left,lo,.147)
                for e in circle(left,right,12)[1:]:
                    edge=media(d*e,hi,.147)
                    solid(panels,"baffle",[p,q,edge] if d==1 else [edge,q,p])
                    p=edge
    finish(panels,"video-cabinets",parent)
    finish(rails,"leveling-racks",parent)
    # Main vertical trusses on the back of the screen and hanging
    # steelwork. Upper ties continue to the underside of the roof.
    for i in range(-32,32):
        a=tau*i/64
        lo=latitude_at(.448)
        if abs(a)>EDGE_ARC:
            k=(abs(a)-EDGE_ARC)/(pi-EDGE_ARC)
            lo=latitude_at(EDGE_Z*(2*k-k*k)**(1/EDGE_POWER))
        count=max(5,round((Q-lo)/.073))
        levels=circle(lo,Q-.059,count)
        for j,(a0,a1) in enumerate(zip(levels,levels[1:])):
            for d in (.467,1.331):
                rod(frames,"grid",media(a,a0,d),media(a,a1,d),.092,9)
            p=media(a,a0,.466)
            q=media(a,a1,1.33)
            beam(frames,"service",p,q,.103,.11)
            beam(frames,"grid",p,media(a,a0,1.33),.094,.132)
            if not i%2 and j%3==0 and a0<.8 and DATUM+sin(a0)*MEDIA>1.26:
                for d in (-.013,.013):
                    box(speakers,"soot",media(a+d,a0,1.125),(1.04,.59,1.569),-a,.043,a0)
                    for dz in (-.52,0,.52):
                        c=media(a+d,a0,.856)+normal(pi-a-d,a0+Q)*dz
                        v=normal(pi-a-d,a0)
                        rod(speakers,"baffle",c-v*.13,c+v*.129,.24,16)
        if i%2:continue
        for b in (.137,.273,.416,.543,.698,.827,.95,1.147,1.297,1.432,1.516):
            if b<lo:continue
            if (b>=1.38 and i%4) or (b>1.5 and i%8):continue
            p=media(a,b,1.33)
            end=roof(hypot(p.x,p.y))-3.14
            if p.z>end-.43:continue
            v=p+Z*(end-p.z)
            rod(hanger,"tubes",p,v,.052,10)
            rod(hanger,"wear",p,p+Z*.39,.082,11)
            rod(hanger,"service",p+Z*.24,p+Z*.337,.136,13)
            # Land the cap in the 254 mm concrete shell. The short
            # neck follows the actual roof normal at this pick point.
            beam(hanger,"bead",v,v+Z*2.939,.201,.226)
            axis=normal(pi-a,acos(hypot(p.x,p.y)/SPHERE_CURVATURE))
            point=v+Z*2.886
            rod(hanger,"steel-cast",point-axis*.161,point+axis*.085,.241,12)
            rod(hanger,"grid",point-axis*.254,point-axis*.151,.154,10)
            if b<=.94:
                girder(hanger,"tubes",v,pt(v.x,v.y,end-.53)+ort(-a)*.43,.159,.174,.016)
    for z in (73.46,74.365):
        ring(frames,"tubes",3.49,z,.109,96,10)
    finish(frames,"primary-grillage",parent)
    finish(hanger,"pancake-jacks",parent,display_layer="dome")
    finish(speakers,"speaker-banks",parent)

# Assembly: sidereal
from mathutils import noise

def afterglow(x,y,z,cx,cz):
    # Procedural, perspective-continuous panorama. Oblique aurora across
    # the rear, stars and a small tilted planet over a dark desert ridge.
    u=x*.879-y*.311+z*.362
    v=z-.681*x+.038*y
    dust=noise.fractal((4*x,4*y,4*z),.78,2.03,6)
    haze=noise.fractal((11*v+.83*dust,7*u,8*y),.621,2.217,5)
    knot=noise.fractal((36*x+11,36*y,36*z),.79,2.1,4)
    arc=.45+v-.491*y+.164*dust+.119*haze
    veils=(.55+.267*haze+.188*knot+.42*dust)*exp(-5.73*arc*arc)
    gold=.46*exp(-18*abs(arc+.159*haze))*(1.18+.29*haze)
    a=max(.021,.37+.39*haze+.32*dust+.22*knot)*exp(-28*(v-.55-.39*y+.104*dust)**2)
    cyan=max(.001,.652*veils)
    seed=noise.noise((x*309,y*309,z*309))
    star=max(0,(abs(seed)-.565)*3.25)**3
    r=.014+cyan*.27+gold+.47*a+star
    g=.031+cyan*.717+gold*.68+.18*a+star
    b=.106+.102*dust+.752*cyan+gold*.412+.625*a+star
    if y>0 and z<.822:
        Xp=x-cx
        Vp=z-cz
        d=hypot(Xp,Vp)
        radius=.274
        atm=exp(-27*abs(d-radius))
        r+=.598*atm
        g+=.309*atm
        b+=.084*atm
        if d<radius:
            nx=Xp/radius
            nz=Vp/radius
            ny=sqrt(max(0,1-nx*nx-nz*nz))
            crag=noise.fractal((nx*4,ny*4,nz*4),.754,2.35,6)
            ly=.634*nz+.636*nx+.205*ny
            line=.895*exp(-149*(d-radius)**2)
            glow=1/(.631+ny)
            k=(.641+.424*crag+.153*knot)*max(.019,ly)
            r=.022+.055*ny+glow*k+.19*line
            g=.028+.108*ny+glow*k*.64+.093*line
            b=.107+.144*ny+glow*k*.379+.056*line
        # Ring segments behind, then in front of, the limb.
        dx=.929*Xp+.37*Vp
        dz=-.37*Xp+.929*Vp
        rho=hypot(dx,dz*5.83)
        if .307<rho<.526 and (d>=radius or dz<0):
            l=.82-.13*cos(756*rho)-.23*cos(375*rho)-.28*sin(86*rho)
            t=max(0,min(1,((rho-.307)*6.8)**.5))*min(1,(.526-rho)*19)
            h=t*(.129 if .422<rho<.431 or .364<rho<.367 else .83)
            r=r*(1-h)+l*h
            g=g*(1-h)+l*.772*h
            b=b*(1-h)+l*.552*h
        f=exp(-10*abs(z+.075))*max(0,.82+.26*x+.33*dust)
        r+=f
        g+=.408*f
        b+=.187*f
        for i in range(3):
            q=5+4*i
            m=noise.fractal((x*q,13.23*i,.87*y),.636,2.209,6)
            if z<.046*m+.036*cos(x*9+3*i)-.042-i*.062:
                r=.243-.106*i+.039*m
                g=.128-.041*i+.022*m
                b=.227-.052*i+.037*m
    return r,g,b

def sidereal(root):
    w,h=2912,880
    data=[]
    u=[(sin(a),cos(a)) for a in [tau*((i+.5)/w-.5) for i in range(w)]]
    for j in range(h):
        b=FLOOR_ANGLE+(Q-FLOOR_ANGLE)*(j+.5)/h
        z=sin(b)
        width=spread(DATUM+z*MEDIA)/tau
        for i,(p,q) in enumerate(u):
            if abs((i+.5)/w-.5)>width+.022:
                data.extend((.021,.019,.04,1))
                continue
            r,g,t=afterglow(p*cos(b),q*cos(b),z,-.062,.329)
            data.extend((r,g,t,1))
    img=bpy.data.images.new("High desert orbit",w,h,alpha=False)
    img.pixels.foreach_set(data)
    img.update()
    img.pack()
    nt=materials["inner-film"].node_tree
    bs=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
    tex=nt.nodes.new("ShaderNodeTexImage")
    tex.image=img
    tex.extension="EXTEND"
    tex.location=(-441,177)
    nt.links.new(tex.outputs[0],bs.inputs["Emission Color"])

# Assembly: bowl
def bowl(root):
    palette()
    for t,(cy,y,p,z,h,n,K,angle) in enumerate(TIERS):
        level=node("tier-"+str(t+1),root,(0,cy,0),rows=n,aisles=K-1)
        rake=skin()
        steps=skin()
        risers=skin()
        truss=skin()
        for j in range(n):
            offset,r,top,run,rise,k,sector,span,cut=stadia(t,j)
            inner=r-p*.5
            outer=inner+p
            gaps=[(-span,span)] if not cut else [(-span,-cut*sector),(cut*sector,span)]
            for arc in gaps:
                a,b=arc
                pieces=max(4,ceil((b-a)*r/.93))
                tag="tray" if not t and j<11 else "bead"
                section(rake,["charcoal",tag,"rug","velvet"],[
                    (inner,max(0,top-.314-rise)),(outer,max(0,top-.314)),(outer,top),(inner,top)
                ],pieces,arc)
                if j>0:
                    ring(rake,"tinted",inner-.011,top-.031,.024,pieces,5,arc=arc)
                if j==0 or cut==0 and ((j==6 and t==1) or (j==5 and t==2)):
                    if t:
                        left,right=arc
                        if j:
                            m=3.5 if t==1 else 2.5
                            left,right=-m*sector,m*sector
                        fascia=.682 if j else 1.11
                        annulus(rake,"soot",inner-.253,inner,top-fascia,top,pieces,(left,right))
                        ring(rake,"glow",inner-.265,top-fascia+.099,.027,pieces,6,arc=(left,right))
                        ring(rake,"tinted",inner-.289,top-.167,.06,pieces,7,arc=(left,right))
                        annulus(rake,"guard",inner-.155,inner-.134,top,top+.836,pieces,(left,right))
                        ring(rake,"brushed",inner-.144,top+.834,.027,pieces,7,arc=(left,right))
                        if not j:
                            for ang in circle(left,right,max(2,ceil((right-left)*inner/1.43))):
                                rod(risers,"grid",pol(ang,inner-.13,top),pol(ang,inner-.13,top+.84),.023,7)
                for ang in arc:
                    beam(risers,"bead",pol(ang,inner,max(.064,top-rise)),pol(ang,outer,top),.063,.118)
                    if j%2==0:
                        rod(risers,"tray",pol(ang,inner,top),pol(ang,inner,top+.856),.028,8)
                if t:
                    for side in (a,b):
                        if abs(side)>.01:
                            rod(risers,"service",pol(side,inner,top+.86-rise*.5),pol(side,outer,top+.86+rise*.5),.024,8)
            # Walkable aisle, separate from the row pitch. Three or four
            # smaller rises fit within each seat row in the steep sections.
            for i in range(1,K):
                ang=sector*(i-K/2)
                if abs(ang)>span-.47/r or cut and abs(ang)<cut*sector+.001:continue
                if j<n-1 and abs(ang)>.001+stadia(t,j+1)[7]-.49/r:continue
                arc=(ang-.51/r,ang+.51/r)
                if j<n-1:
                    divisions=(1,3,3,4)[t]
                    for k in range(1,divisions):
                        x=inner+k*p/divisions
                        ht=top+k*h/divisions
                        annulus(steps,"charcoal",x,x+p/divisions,top,ht,2,arc)
                        annulus(steps,"shale",x-.004,x+.038,ht-.027,ht+.0005,2,arc)
                    annulus(steps,"shale",inner,inner+.043,top-.027,top+.0005,2,arc)
                    if t and j%3==1 and j<=n-3 and abs(ang)<stadia(t,j+2)[7]-.53/r:
                        path=[]
                        for u in (.183,1.546):
                            c=pol(ang,inner+u*p,top+(u-.103)*h+.884)
                            path.append(c)
                            rod(steps,"grid",c-Z*1.024,c,.033,10)
                        rod(steps,"steel-cast",path[0],path[1],.033,10)
                for d in (-.443,.443):
                    beam(steps,"glow",pol(ang,inner-.01,top-.061,d-.048),pol(ang,inner-.01,top-.061,d+.048),.014,.021)
        for i in range(2*K+1):
            a=angle*D*(i/K-1)
            first=6 if t==1 and abs(a)<3.5*sector else 5 if t==2 and abs(a)<2.5*sector else 0
            last=max(j for j in range(n) if abs(a)<=stadia(t,j)[7]+.0001)
            l=pol(a,cy-y+first*p,z+(first-1)*h-(.099 if t==0 else .512))
            u=pol(a,cy-y+(last+1)*p,z+last*h-(.143 if t==0 else .512))
            if not t:
                l=pol(a,cy-y+p*4,.226)
                for j in (6,10,14,18,22,26,30,34):
                    q=pol(a,cy-y+j*p,z+(j-.93)*h-.359)
                    beam(truss,"grid",q,pt(q.x,q.y,0),.18,.18)
            girder(truss,"grid",l,u,.286,.452,.028)
            if t and last==n-1:
                # Rear transfer into the public circulation belt.
                point=pol(a,cy-y+(last+1)*p+1.611,z+last*h-.789)
                beam(truss,"tubes",u,point,.334,.595)
        finish(rake,"precast-stadia",level)
        finish(risers,"wing-guards",level)
        finish(steps,"aisle-lights",level)
        finish(truss,"rakers",level)

# Assembly: audience
def audience(root):
    palette()
    total=0
    for t,(cy,y,p,z,h,n,K,angle) in enumerate(TIERS):
        parent=node("seating-"+str(t+1),root,(0,cy,0))
        placed=0
        for j in range(n):
            r=cy-y+(j+.5)*p
            seen={}
            for k,mid,width,count,entry in bays(t,j):
                manual=k==K//2 and j in ((20,21),(10,11),(9,10),(3,4))[t]
                key=(round(width,7),count,entry,manual)
                if key not in seen:
                    s=skin()
                    for q in range(count):
                        if (count-entry)//2<=q<(count-entry)//2+entry:continue
                        a=((q+.5)/count-.5)*width
                        seating(s,pol(a,r,z+j*h),a,False,manual)
                    copy=finish(s,"audience-bank",parent,az=mid)
                    seen[key]=copy
                else:copy=repeat(seen[key],parent,az=mid)
                copy["chairs"]=count-entry
                copy["section"]=(t+1)*100+k+(3 if t==3 else 1)
                copy["row"]=j+1
                placed+=count-entry
        parent["places"]=placed
        total+=placed
    if total!=17186:raise ValueError("Check auditorium layout")

# Assembly: suites
def suites(root):
    palette()
    parent=node("boxes",root,levels=2)
    for t,rooms,leading,sections in SUITES:
        cy,y,run,z,h,n,K,A=TIERS[t]
        a=A*D*sections/K
        w=a/rooms
        r=cy-y
        depth=leading*run
        lo=10.104 if t==1 else 21.58
        step=.334 if t==1 else .418
        lid=z+h*leading-.502
        edge=12.676 if t==1 else 23.89
        rear=lo+step*3
        bay=skin()
        seats=skin()
        shell=node("suite-deck",parent,(0,cy,0))
        for j in range(3):
            ra=r+j*.987
            q=lo+j*step
            re=ra+.987
            annulus(bay,"rug",ra,re,q-.203,q,9,(-w,w))
            annulus(bay,"velvet",re-.03,re,q-.175,q+step,9,(-w,w))
            if j<2:
                annulus(bay,"glow",re-.012,re+.002,q+.05,q+.072,9,(-w,w))
            for k in range(6):
                a0=(k-2.5)*.562/(ra+.5)
                seating(seats,pol(a0,ra+.5,q),a0,True)
        annulus(bay,"rug",r+.987*3,r+depth,rear-.205,rear,9,(-w,w))
        annulus(bay,"soot",r-.185,r,lo-.68,lo,9,(-w,w))
        annulus(bay,"rose-gold",r-.199,r-.16,lo-.58,lo-.53,9,(-w,w))
        annulus(bay,"glow",r-.194,r-.177,lo-.089,lo-.053,9,(-w,w))
        guard=.873 if t==1 else .923
        annulus(bay,"guard",r-.076,r-.054,lo,lo+guard-.005,9,(-w,w))
        for b in (-w,0):
            rod(bay,"brushed",pol(b,r-.065,lo),pol(b,r-.065,lo+guard+.007),.027,9)
        ring(bay,"brushed",r-.065,lo+guard,.021,10,8,arc=(-w,w))
        section(bay,["soot","bead","soot","bronze"],[
            (r-.18,edge),(r+depth,lid),(r+depth,lid+.174),(r-.18,edge+.174)
        ],16,(-w,w))
        annulus(bay,"bronze",r-.23,r-.18,edge-.142,edge+.19,9,(-w,w))
        ring(bay,"glow",r-.247,edge-.115,.019,10,7,arc=(-w,w))
        for rr in (r+.516,r+depth-1.181):
            level=edge+(lid-edge)*(rr-r+.18)/(depth+.18)
            for k in (-.64,.64):drum(bay,"glow",.086,level-.064,level+.056,13,pol(k*w,rr))
        for side in (-1,1):
            b=w*side
            p=pol(b,r-.047,lo)
            u=pol(b,r+depth,rear)
            beam(bay,"tinted",p+Z*.56,u+Z*.56,.04,1.123)
            P=p+Z*(edge-lo)
            U=u+Z*(lid-rear)
            if side==1:pane(bay,"window",p+1.11*Z,u+1.11*Z,P,U,.014)
            for q,f in ((p,P),(u,U)):
                rod(bay,"sunset",q,f,.033,9)
            beam(bay,"honey",P-.075*Z,U-.075*Z,.027,.052)
        re=r+depth-.074
        # Back wall with a flush door and a small refreshment ledge.
        z0=rear
        ww=re*sin(w)
        rect(bay,"bronze",-ww,-re-.045,z0,ww,-re+.04,lid)
        rect(bay,"ink",.77,-re+.041,z0,1.833,-re+.063,z0+1.978)
        for x in (.72,1.87):
            box(bay,"sunset",(x,-re+.081,z0+.996),(.073,.077,1.987))
        if z0+2.048<lid:
            box(bay,"glow",(1.296,-re+.081,z0+2.038),(1.217,.075,.031))
        box(bay,"umber",(-.796,-re+.293,z0+.427),(1.876,.441,.834),bevel=.012)
        box(bay,"cream",(-.796,-re+.298,z0+.867),(1.934,.507,.063),bevel=.015)
        for j in range(4):
            for k in (0,1):
                p=pt(-1.35+.133*j,-re+.204+.142*k,z0+.899)
                drum(bay,"silver",.034,0,.098,11,p)
                ring(bay,"honey",.034,.093,.002,11,5,p)
        box(bay,"indigo",(-.708,-re+.081,z0+1.522),(1.473,.056,.684),bevel=.013)
        for j in range(8):
            h=.167+.29*(.5+.5*sin(2.74*j))
            box(bay,"azure",(-1.293+j*.167,-re+.114,z0+1.52),(.071,.013,h))
        for j in range(rooms):
            theta=(2*j+1-rooms)*w
            if j==0:
                enclosure=finish(bay,"suite",shell,az=theta)
                bank=finish(seats,"suite-seating",shell,az=theta)
                obj=bank
            else:
                repeat(enclosure,shell,az=theta)
                obj=repeat(bank,shell,az=theta)
            obj["suite"]=j+1+(13 if t==2 else 0)
            obj["chairs"]=18

# Assembly: show_floor
def show_floor(root):
    palette()
    event=node("event-level",root)
    stage=skin()
    floor_mesh=skin()
    # A generic concert configuration with a demountable stage. Keep
    # the event surface flush with the grade datum at the base of the LED.
    turn(floor_mesh,"rug",[(56.724,0),(0,0)],384)
    for j in range(10):
        r=22.43+3.42*j
        annulus(floor_mesh,"coal",r,r+.037,.00014,.004,256,(Q,3*Q))
    finish(floor_mesh,"event-floor",event)
    # Back of stage starts beneath the wraparound display. Split side
    # ladders, low performer monitors and movable lights face the bowl.
    floor=1.28
    arc=(pi-.426,pi+.426)
    annulus(stage,"soot",32.68,48.86,0,floor,64,arc)
    annulus(stage,"velvet",32.713,48.829,floor,floor+.008,64,arc)
    for column in range(25):
        a=pi+(column-12)*.03475
        top=pol(a,32.671,.709)
        rod(stage,"bead",top-.614*Z,top+.573*Z,.018,8)
        for r in (33.96,40.11,45.28):
            box(stage,"tray",pol(a,r,1.289),(1.14,.013,.008),a)
        if column%2==0 and 0<column<24:
            box(stage,"soot",pol(a,34.19,1.537),(.97,.696,.43),a,.051,.23)
            box(stage,"bead",pol(a,34.011,1.694),(.873,.161,.169),a,.023,.23)
    for r,z,w in ((32.601,.216,.017),(32.607,1.242,.016),(32.636,.516,.013)):
        ring(stage,"indigo",r,z,w,128,7,arc=arc)
    for j in range(12):
        r=35.127+1.071*j
        ring(stage,"seam",r,1.293,.007,54,5,arc=arc)
    for k in (-1,1):
        a=pi+k*.426
        p=pol(a,40.36)
        n=ort(a)*k
        for j in range(8):
            h=(8-j)*.161
            box(stage,"coal",p+n*((j+.5)*.295)+Z*(h*.5),( .295,1.64,h),a)
            box(stage,"shale",p+n*((j+.915)*.295)+Z*(h-.018),(.054,1.623,.036),a)
        for sign in (-1,1):
            q=p+pol(a,.803*sign)
            rod(stage,"steel-cast",q,q+2.19*Z,.031,9)
            end=q+n*2.304
            rod(stage,"steel-cast",end,end+1.08*Z,.031,9)
            rod(stage,"steel-cast",end+1.08*Z,q+2.19*Z,.031,9)
        # Paired sub stacks, recessed handles and two independent grilles.
        for j in range(4):
            q=pol(a,34.44+1.287*(j//2),.34+.674*(j%2))+n*.919
            box(stage,"soot",q,(1.54,1.07,.661),a,.047)
            for d in (-1,1):
                c=q+n*(.361*d)
                rod(stage,"tray",c-pol(a,.51),c-pol(a,.577),.291,20)
                rod(stage,"coal",c-pol(a,.562),c-pol(a,.584),.128,18)
                box(stage,"bead",q+n*.771*d,(.043,.443,.172),a,.017)
        for j in range(6):
            d=pi+k*(.468+j*.051)
            v=pol(d,45.17)
            box(stage,"soot",v+.544*Z,(1.894,1.231,1.07),d,.136)
            box(stage,"tinted",v+1.077*Z,(1.923,1.273,.056),d,.016)
    finish(stage,"concert-stage",event)
    s=skin()
    drum(s,"soot",.292,0,.096,32,bevel=.027)
    drum(s,"tray",.236,.093,.192,24,bevel=.018)
    for d in (-1,1):
        box(s,"ink",(d*.272,0,.405),(.064,.182,.47),bevel=.021)
        rod(s,"coal",pt(.205*d,0,.581),pt(.334*d,0,.581),.093,16)
    v=pt(0,-.519,.855)
    for k,h,r in (("tray",.314,.221),("soot",.345,.206),("plasma",.352,.175),("ice",.357,.145)):
        rod(s,k,.584*Z-.21*v,.584*Z+v*h,r,24)
    for i in range(23):
        a=pi+(i-11)*.0375
        p=pol(a,48.29 if i%2 else 46.67,floor+.008)
        if not i:source=finish(s,"moving-head",event,p,a+pi)
        else:repeat(source,event,p,a+pi)
    rail=skin()
    for k in range(21):
        a=pi+(k-10)*.042
        p=pol(a,28.84)
        for d in (-.569,.569):
            q=p+ort(a)*d
            box(rail,"bead",q+Z*.019,(.075,.541,.038),a)
            rod(rail,"tray",q,q+Z*1.09,.028,8)
        for h in (.18,1.09):
            rod(rail,"charcoal",p+Z*h-.579*ort(a),p+Z*h+.579*ort(a),.031,9)
        for t in range(8):
            q=p+(t-3.5)*.13*ort(a)
            rod(rail,"charcoal",q+Z*.157,q+Z*1.09,.012,7)
    finish(rail,"stage-pit",event)

# Assembly: linings
def linings(root):
    palette()
    house=node("inner-room",root)
    # Dark fitted acoustic liners at the uncovered edges of the media
    # surface. Each edge follows its actual return at the same elevation.
    s=skin()
    for side in (-1,1):
        def point(z,t,d=0):
            a=spread(z)
            end=min(pi,2.077+max(0,z-27.31)*.12)
            r=sqrt(MEDIA**2-(z-DATUM)**2)
            angle=a+(end-a)*t
            # The soft liner steps inwards behind the upper gallery. Do
            # not run the skin through the two vertical circulation shafts.
            lift=max(0,min(1,(z-32.7)/4,(48.74-z)/4))
            trim=max(0,min(1,(angle-1.961)/.155,(2.578-angle)/.175))
            return pol(pi-side*angle,r+d-2.81*lift*trim,z)
        zz=[EDGE_Z*(2*b-b*b) for b in circle(0,1,99)]
        for j,(z,q) in enumerate(zip(zz,zz[1:])):
            for i in range(132):
                a=i/132
                b=(i+1)/132
                d=.056+.061*(i%2)
                e=.117-.061*(i%2)
                pts=[point(z,a,d),point(z,b,e),point(q,b,e),point(q,a,d)]
                solid(s,"velvet" if i%6==0 else "soot",pts[::side])
        for i in range(0,132,6):
            tube(s,"coal",[point(max(.051,z),i/132,.028) for z in zz[:-2]],.039,6)
    finish(s,"acoustic-liner",house)
    for t,(cy,y,run,z,h,n,K,deg) in enumerate(TIERS[:2]):
        rake=skin()
        portals=skin()
        sideframe=skin()
        r=cy-y+run*n
        level=z+h*(n-1)
        span=deg*D
        parent=node("cross-corridor",house,(0,cy,0))
        rr=r+1.927
        top=12.543 if not t else 26.317
        annulus(rake,"rug",r-.012,rr+.289,level-.284,level,232,(-span,span))
        cap=level+3.49
        arc=(-span,span)
        annulus(rake,"soot",rr,rr+.294,level+2.448,top,214,arc)
        annulus(rake,"soot",r-.153,rr+.316,cap-.197,cap,218,arc)
        ring(rake,"glow",rr-.104,cap-.308,.023,216,6,arc=arc)
        for i in range(135):
            a=(2*i/135-1)*span
            box(rake,"velvet",pol(a,rr-.024,(top+cap)/2),(.451,.144,top-cap),a,.021)
        # Recessed entry doors line up with the radial aisles. A maximum
        # of two levels is visible before the next overhang takes over.
        start=-span
        pitch=span*2/K
        for i in range(1,K):
            a=(i-K/2)*pitch
            w=1.186/rr
            annulus(rake,"felt",rr,rr+.241,level,level+2.45,16,(start,a-w))
            start=a+w
            u=ort(a)
            p=pol(a,rr,level)
            for k in (-1,1):
                c=p+u*(k*1.164)
                box(portals,"gutta",c+pol(a,1.13,1.225),(.096,2.393,2.45),a)
                box(portals,"bronze",c+pol(a,-.095,1.261),(.141,.143,2.537),a,.023)
                box(portals,"azure",c+pol(a,-.159,1.264),(.052,.027,2.43),a,.008)
                panel=p+u*(k*.578)+pol(a,2.27,1.22)
                box(portals,"coal",panel,(1.148,.164,2.44),a)
                box(portals,"brushed",panel+pol(a,-.138,-.06),(.862,.09,.088),a,.019)
            box(portals,"tinted",p+pol(a,1.102,2.447),(2.387,2.556,.194),a)
            box(portals,"rug",p+pol(a,1.139,-.113),(2.383,2.575,.226),a)
            box(portals,"ink",p+pol(a,-.074,2.842),(2.384,.096,.446),a,.039)
            lettering(portals,"ice",str((t+1)*100+i)+"-"+str((t+1)*100+i+1),
                p+pol(a,-.133,2.839),-u,Z,.214,.048,.934)
            box(portals,"signal",p+pol(a,1.922,2.181),(.389,.096,.147),a)
            lettering(portals,"ink","EXIT",p+pol(a,1.865,2.181),-u,Z,.071,.057)
        annulus(rake,"felt",rr,rr+.241,level,level+2.45,16,(start,span))
        if not t:
            for j in range(169):
                # Closed return to the underside of the level above. Both
                # levels are arcs about different acoustic centres.
                a=(j/169*2-1)*span
                b=((j+1)/169*2-1)*span
                def end(q):
                    d=18*sin(q)
                    r=18*cos(q)+sqrt(49.16**2-d*d)
                    return pol(q,r,21.174)
                solid(rake,"soot",[pol(a,rr,top),end(a),end(b),pol(b,rr,top)])
                if j%3==1:beam(rake,"velvet",pol(a,rr,top),end(a),.093,.253)
        else:
            for j in range(154):
                a=(j/154*2-1)*span
                b=((j+1)/154*2-1)*span
                def end2(q):
                    d=hypot(sin(q)*rr,cos(q)*rr-8)
                    ztop=22.243+.553*min(17.9,(d-34.08)/.86)
                    return pol(q,rr,ztop)
                solid(rake,"soot",[pol(a,rr,top),end2(a),end2(b),pol(b,rr,top)])
        for d in (-1,1):
            a=d*span
            # Infill curtains on the wings. Keep the side rail clear.
            r0=cy-y
            for j in range(n):
                q=r0+j*run
                top1=z+h*j
                c=pol(a,q+run*.5,top1*.5,d*.126)
                box(sideframe,"soot",c,(.211,run,top1),a)
                box(sideframe,"ink",c+Z*(top1*.5+.196),(.208,run,.396),a)
            box(sideframe,"soot",pol(a,r+.96,level*.5,d*.114),(.19,2.22,level),a)
        finish(rake,"rear-wall",parent)
        finish(portals,"cross-aisle-doors",parent)
        finish(sideframe,"angular-closures",parent)
    for t,(cy,y,run,z,h,n,K,deg) in enumerate(TIERS[1:],1):
        s=skin()
        # Sloping black soffits above the lower galleries. The distance
        # to the underside of the fascia is held at the front row.
        for j in range(n):
            off,r,top,p,H,k,sector,span,cut=stadia(t,j)
            inside=r-.5*run
            arcs=[(-span,span)] if not cut else [(-span,-cut*sector),(cut*sector,span)]
            for a,b in arcs:
                lo=top-h-.698
                turn(s,"soot",[(inside,lo),(inside+run,lo+h)],ceil(r*(b-a)/1.276),arc=(a,b))
                if j%3==0:
                    ring(s,"velvet",inside,lo,.086,96,6,arc=(a,b))
                if j%5==0:
                    N=round((b-a)*inside/4.1)
                    for m in range(N):
                        v=pol(a+(b-a)*(m+.5)/N,inside+.22,lo+.078)
                        drum(s,"bead",.135,-.051,.203,12,v)
                        drum(s,"honey",.074,-.063,-.043,12,v)
        finish(s,"audience-soffits",house,(0,cy,0))
    # Close the leading edge of level four back to the last row below.
    s=skin()
    for a in (-66*D,66*D):
        q=pol(a,50.099,32.461)
        box(s,"coal",q+Z*.494,(.21,.997,.989),a)
    annulus(s,"rug",49.554,50.641,32.219,32.461,232,(-77.9*D,77.9*D))
    annulus(s,"soot",50.58,50.684,32.46,33.597,202,(-66*D,66*D))
    for side in (-1,1):
        arc=(66*D,77.9*D) if side>0 else (-77.9*D,-66*D)
        baluster(s,[pol(a,50.49,32.461) for a in circle(*arc,11)])
    finish(s,"upper-transfer",house,(0,31,0))

# Assembly: concourses
def concourses(root):
    palette()
    levels=node("front-of-house",root)
    w=ATRIUM_WIDTH
    for level,z in enumerate(HOUSE,1):
        s=skin()
        accents=skin()
        ceiling=skin()
        balcony=skin()
        posts=skin()
        edges=[]
        wells=[]
        deck=node("public-level",levels,(0,0,z),level_code="E" if level==1 else str(level))
        if level>1:
            for a,b,xx,y,n in WELLS:
                length=(HOUSE[b-1]-HOUSE[a-1])*sqrt(3)
                if not a<level<=b:continue
                low=max(y-.16,y+(z-HOUSE[a-1]-3.429)*sqrt(3))
                high=min(y+length+.019,y+(z-HOUSE[a-1]+1.51)*sqrt(3))
                for f in (-1,1):
                    x=xx*f
                    wells.append((x-1.877,low,x+1.877,high))
                    path=[pt(x-1.894,high,0),pt(x-1.894,low,0),pt(x+1.894,low,0),pt(x+1.894,high,0)]
                    if b!=level:path.append(path[0])
                    baluster(accents,path,1.092,.029)
                    for p,q in zip(path,path[1:]):beam(accents,"bronze",p-.368*Z,q-.368*Z,.083,.735)
        if level==1:
            # The field itself is a separate surface. Continue to the
            # outside doors without duplicating it underneath the bowl.
            turn(s,"obsidian",[(67.143,0),(56.701,0)],384)
            finish(s,"entry-rotunda",deck)
            continue
        if level in (3,4,5):
            mid=circle(-w+5.927,w-5.927,48)
            wing=[w-5.927+5.927*sin(j*Q/16) for j in range(1,17)]
            edges=[-x for x in wing[::-1]]+mid+wing
        extent=(57.56 if level<=3 else 51.16 if level<6 else 49.67)
        xx=circle(-extent,extent,130)
        xlist=sorted(set([x for x in xx if abs(x)>w or not edges]+edges+[x for a,b,c,d in wells for x in (a,c)]))
        def well_start(hole):
            return hole[1]
        ordered_wells=sorted(wells,key=well_start)
        def interval(x):
            return -sqrt(67.048**2-x*x),return_edge(level,x)
        def strip(x0,x1,lower,upper):
            p=pt(x0,lower[0],0)
            q=pt(x1,lower[1],0)
            b=pt(x1,upper[1],0)
            a=pt(x0,upper[0],0)
            key="obsidian" if level in (2,4) else "polished"
            solid(s,key,[p,q,b,a])
            dep=Z*(.844 if level==6 else .721)
            solid(ceiling,"cream" if level<6 else "soot",[p-dep,a-dep,b-dep,q-dep])
            for u,v in ((p,q),(b,a)):
                solid(s,"tinted",[u-dep,v-dep,v,u])
        for x0,x1 in zip(xlist,xlist[1:]):
            x=(x0+x1)*.5
            (a,c),(b,d)=interval(x0),interval(x1)
            if edges and abs(x)<w:
                (a1,c1),(b1,d1)=foyer_edge(x0),foyer_edge(x1)
                strip(x0,x1,(a,b),(a1,b1))
                strip(x0,x1,(c1,d1),(c,d))
            else:
                low=(a,b)
                for u,v,r,t in ordered_wells:
                    if u<x<r:
                        strip(x0,x1,low,(v,v))
                        low=(t,t)
                strip(x0,x1,low,(c,d))
            if level==2:
                # Tapered two-step transition from the main deck to the
                # 100 cross aisle follows its own circular datum.
                for i in (0,1):
                    top=(i+1)*.1475*Z
                    p,q=pt(x0,c+.431*i,0),pt(x1,d+.431*i,0)
                    solid(s,"gutta",[p,q,q+top,p+top])
                    solid(s,"rug",[p+top,q+top,q+top+.432*Y,p+top+.432*Y])
                    if abs(x)<52 and abs(x0-x1)>.053:
                        beam(s,"glow",p+top-.051*Z,q+top-.051*Z,.012,.018)
        if edges:
            # Closed walking edge with a continuous curved fascia and
            # luminous linear reveals. Leave an opening to the newel landing.
            rim=[pt(x,foyer_edge(x)[0],0) for x in edges]
            end=len(rim)
            rim.extend(pt(x,foyer_edge(x)[1],0) for x in edges[::-1])
            rim.append(rim[0])
            contour=[]
            for i,(u,p,v) in enumerate(zip([rim[-2]]+rim[:-2],rim,rim[1:])):
                n=(v-p).normalized()+(p-u).normalized()
                n=Z.cross(n).normalized()
                contour.append((p,n))
            contour.append(contour[0])
            for j,((p,u),(q,v)) in enumerate(zip(contour,contour[1:])):
                if level==4 and j<end-1 and abs(p.x+q.x)<5.834:continue
                hp=.944 if level==3 else 1.11
                profile=[(-.751,-.006),(-.813,.059),(-.832,.163),(-.822,.263),(-.759,.391),
                    (-.641,.455),(-.539,.459),(-.528,.398),(-.413,.404),(-.398,.46),
                    (hp-.104,.451),(hp-.034,.413),(hp,.292),(hp,.11),(hp-.058,.035),(.002,.014)]
                for k,((z1,d1),(z2,d2)) in enumerate(zip(profile,profile[1:])):
                    key="azure" if k in (6,7,11) else "marine" if k in (5,8) else "cream" if k in (0,1,2,3,12,13,14) else "lapis"
                    solid(balcony,key,[p+u*d1+z1*Z,p+u*d2+z2*Z,q+v*d2+z2*Z,q+v*d1+z1*Z],True)
                if (q-p).length>1.502:
                    for i in range(1,6):
                        k=p.lerp(q,i/6)
                        drum(posts,"ice",.043,-.861,-.808,9,k+u*.223)
            if level==4:
                rect(s,"polished",-2.821,-54.12,-.646,2.821,-44.997,0)
                baluster(accents,[pt(-2.82,-45,0),pt(2.82,-45,0)],1.086)
                for f in (-1,1):
                    baluster(accents,[pt(f*2.82,-53.51,0),pt(f*2.82,-50.51,0)],1.086)
            finish(balcony,"luminous-balcony",deck)
            finish(posts,"edge-lighting",deck)
        for f in (-1,1):
            y=-sqrt(67.048**2-extent**2)
            x=extent*f
            beam(s,"soot",pt(x,y,-.36),pt(x,return_edge(level,x),-.36),.119,.72)
            # Continue to the public wing in the outer annular band.
            r=60.271 if level==7 else 57.74
            a=asin(extent/67.048)
            b=1.692
            arc=(a,b) if f==1 else (-b,-a)
            if level!=2:
                annulus(s,"tray",r,67.019,-.658,-.003,48,arc)
            else:
                # Flush bridge walk. Clip the return strip where the
                # rectangular deck meets the fan of the outer corridor.
                angles=circle(a,b,80)
                for a0,a1 in zip(angles,angles[1:]):
                    p0=pol(f*a0,67.058)
                    p1=pol(f*a1,67.058)
                    r0=max(extent/sin(a0),r)
                    r1=max(extent/sin(a1),r)
                    q0=pol(f*a0,r0)
                    q1=pol(f*a1,r1)
                    verts=[p0,p1,q1,q0][::f]
                    solid(s,"obsidian",verts)
                    solid(s,"tray",[v-.701*Z for v in verts[::-1]])
                    solid(s,"tray",[q0,q1,q1-Z*.701,q0-Z*.701][::f])
        finish(s,"concourse-slab",deck)
        finish(ceiling,"concourse-ceiling",deck)
        if accents["v"]:finish(accents,"well-guards",deck)

# Assembly: escalators
def escalators(root):
    palette()
    bank=node("ascending-routes",root)
    arrangements=[(a,b,count,[]) for a,b,x,y,count in WELLS]
    for j,(a,b,x,y,count) in enumerate(WELLS):
        for f in (-1,1):
            for i in (-1,1):
                arrangements[j][3].append((x*f+.824*i,y,0))
    length=(HOUSE[3]-MAIN)*sqrt(3)
    arrangements.append((2,4,50,[
        (f*(2.799+length),-48.415+.824*i,Q*f)
        for f in (-1,1) for i in (-1,1)
    ]))
    for a,b,n,sites in arrangements:
        z=HOUSE[a-1]
        h=HOUSE[b-1]-z
        run=h*sqrt(3)
        step=h/n
        pitch=run/n
        case=skin()
        treads=skin()
        side=skin()
        # All physical treads and recessed risers, yellow end markers.
        for j in range(n):
            hi=(j+1)*step
            y=j*pitch
            y1=y+pitch
            rect(treads,"charcoal",-.533,y,max(0,hi-step-.046),.533,y1,hi)
            rect(treads,"wear",-.529,y+.0019,hi-.017,.529,y1-.001,hi-.0003)
            rect(treads,"sunset",-.533,y,hi-.006,.533,y+.021,hi+.001)
            for x in (-.51,.51):
                rect(treads,"sunset",x-.017,y+.02,hi-.0012,x+.017,y1,hi+.001)
            for k in range(25 if a==2 else 8):
                width=.966/(25 if a==2 else 8)
                x=(k+.5)*width-.483
                rect(treads,"bead",x-.006,y+.029,hi-.001,x+.006,y1-.018,hi+.0004)
        # Truss encased in brushed aluminium. Ground level terminates on
        # grade instead of carrying the inclined casing below the model.
        y0=1.305*sqrt(3) if a==1 else 0
        for j in range(9):
            p=y0+(run-y0)*j/9
            q=y0+(run-y0)*(j+1)/9
            dep=1.102
            def cross(y):
                zz=y/sqrt(3)
                return [pt(x,y,zz+d) for x,d in (
                    (-.722,0),(.722,0),(.722,-.754),(.631,-.992),
                    (.499,-dep),(-.499,-dep),(-.631,-.992),(-.722,-.754))]
            loft(case,"silver" if j%3 else "brushed",[cross(p),cross(q)],smooth=False,caps=True)
        for end,ht in ((0,0),(run,h)):
            x=1 if end else -1
            y=end+x*1.133
            box(case,"steel-cast",(0,y,ht+.003),(1.536,2.267,.006))
            box(case,"silver",(0,end+x*.133,ht+.009),(1.039,.267,.006))
            for i in range(24):
                box(case,"bead",((i-11.5)*.042,end+x*.124,ht+.013),(.011,.246,.003))
            for i in (-1,1):
                box(case,"tinted",(i*.634,end+x*.757,ht+.147),(.207,1.509,.294),bevel=.047)
                q=pt(i*.634,end+x*1.512,ht+.138)
                rod(case,"stop" if i*x>0 else "signal",q,q+.017*x*Y,.047,13)
        for f in (-1,1):
            # Transparent glass, rail with rolled return at both ends.
            def v(y,z):return pt(.631*f,y,z)
            line=[v(-1.114,0),v(-.128,0),v(.128,.128/sqrt(3)),
                  v(run-.128,h-.128/sqrt(3)),v(run+.128,h),v(run+1.104,h)]
            for p,q in zip(line,line[1:]):
                count=max(1,round((q-p).length/1.28))
                beam(side,"stainless",p+.156*Z,q+.156*Z,.198,.263)
                beam(side,"bronze-fine",p+.266*Z,q+.266*Z,.204,.069)
                for i in range(count):
                    l=p.lerp(q,(i+.002)/count)
                    u=p.lerp(q,(i+.998)/count)
                    pane(side,"guard",l+.281*Z,u+.281*Z,l+Z,u+Z,.018,.009)
                    rod(side,"edge",l+.292*Z,l+Z,.003,6)
            path=[v(-1.114-.407*sin(t),.615+.407*cos(t)) for t in circle(pi,0,18)[:-1]]
            path.extend(p+1.022*Z for p in line)
            path.extend(v(run+1.104+.407*sin(t),h+.615+.407*cos(t)) for t in circle(0,pi,18)[1:])
            tube(side,"coal",path,.048,12)
            tube(side,"azure",[p-.053*Z for p in path],.018,8)
            for end,k,ht in ((-1.114,-1,0),(run+1.104,1,h)):
                points=[v(end+.397*k*sin(t),ht+.615+.397*cos(t)) for t in circle(0,pi,24)]
                p=v(end,ht+.615)
                for i in range(24):solid(side,"guard",[p,points[i],points[i+1]])
            p=v(.146,.16)
            q=v(run,h+.079)
            rod(side,"glow",p-.112*f*X,q-.112*f*X,.015,9)
            for i in range(int(h/1.21)):
                y=.921+i*2.103
                rod(side,"brushed",v(y,y/sqrt(3)+.156)+X*.076,v(y,y/sqrt(3)+.156)+X*.115,.04,9)
        for j,(x,y,az) in enumerate(sites):
            place=node("escalator",bank,(x,y,z),az,steps=n,rise=h,run=run,from_level=a,to_level=b)
            if j==0:
                made=[finish(treads,"moving-stair",place),
                      finish(case,"incline-housing",place),finish(side,"handrail",place)]
            else:
                for obj in made:repeat(obj,place)

# Assembly: atrium
def atrium(root):
    palette()
    public=node("atrium",root,atrium_height_ft=80)
    ceiling=skin()
    grid=skin()
    hardware=skin()
    piers=skin()
    # Acoustic lid suspended above the wells. The regular background
    # of dark bars and point sources is visible through every gallery.
    rect(ceiling,"soot",-27.802,-56.623,SOFFIT,27.802,-17.452,SOFFIT+.219)
    rect(ceiling,"ink",-27.812,-56.624,SOFFIT,27.812,-56.373,32.42)
    rect(ceiling,"coal",-27.813,-20.524,SOFFIT,27.813,-20.193,32.42)
    for f in (-1,1):
        box(ceiling,"coal",(f*27.732,-38.381,(SOFFIT+32.387)/2),(.204,36.476,32.387-SOFFIT))
    # Slots, cable channels, downlights and star field.
    for i in range(134):
        x=(i-66.5)*.409
        box(grid,"velvet",(x,-38.288,SOFFIT-.091),(.073,36.292,.176))
    for j in range(13):
        y=-20.58-j*2.938
        for z in (SOFFIT-.581,SOFFIT-.226):
            rod(grid,"bead",pt(-27.777,y,z),pt(27.777,y,z),.042,8)
        for i in range(76):
            x=(i-38)*.731
            p=pt(x,y,SOFFIT-(.581 if i%2 else .226))
            q=pt(x+.731,y,SOFFIT-(.226 if i%2 else .581))
            rod(grid,"grid",p,q,.018,6)
        for i in range(17):
            x=(i-8)*3.198
            p=pt(x,y+.092,SOFFIT)
            drum(hardware,"tray",.144,-.815,-.416,13,p)
            drum(hardware,"glow" if (i+j)%3 else "ice",.087,-.827,-.811,16,p)
            for k in range(5):
                q=pt(x+1.375*sin(i*13+j*23+k*4.59),y-.891+1.596*cos(k*3.32+4*i-j*11),SOFFIT)
                drum(hardware,"ice" if k%2 else "plasma",.018+.012*(k%3),-.224,-.136,8,q)
    finish(ceiling,"atrium-ceiling",public)
    finish(grid,"lighting-rails",public)
    finish(hardware,"pin-lights",public)
    # Tapered flares beneath luminous capitals and rebated floor trim.
    inner=[(10.119,-20.368),(22.829,-30.14),(21.021,-44.53),(10.89,-54.382)]
    for i,(x,y) in enumerate(inner):
        for f in (-1,1):
            p=pt(x*f,y,MAIN)
            h=SOFFIT-MAIN
            r=.647 if i!=2 else .68
            turn(piers,"cream",[(r+.049,.15),(r,.32),(r,h-1.66),(r+.018,h-1.225),
                (r+.063,h-.884),(r+.119,h-.626),(r+.199,h-.548)],64,p)
            drum(piers,"stainless",r+.075,0,.196,56,p,.01)
            ring(piers,"tinted",r+.075,.135,.018,48,7,p)
            drum(piers,"azure",r+.218,h-.559,h-.445,64,p)
            drum(piers,"cream",r+.269,h-.432,h-.092,64,p,.062)
            ring(piers,"ice",r+.245,h-.45,.052,56,10,p)
            for z in HOUSE[2:5]:
                level=z-MAIN
                ring(piers,"silver",r+.061,level-.891,.042,48,11,p)
                ring(piers,"ice",r+.107,level-.925,.047,48,11,p)
    finish(piers,"atrium-columns",public)
    # Small inset fixtures on the underside of each public balcony.
    soffit=skin()
    for level in (3,4,5):
        z=HOUSE[level-1]-.721
        for k in range(-12,13):
            x=k*2.526
            for i in range(17):
                y=-17.548-2.554*i
                if abs(x)<ATRIUM_WIDTH:
                    a,b=foyer_edge(x)
                    if a-.229<y<b+.23:continue
                if y>return_edge(level,x)-.13 or hypot(x,y)>66.641:continue
                p=pt(x,y,z)
                drum(soffit,"tinted",.096,-.023,.004,10,p)
                drum(soffit,"diffuser",.047,-.034,-.019,10,p)
                if not k%4 and i%4==1 and abs(x)>22:
                    box(soffit,"bead",p+.69*X,(.442,.736,.016))
                    for j in range(8):box(soffit,"brushed",p+pt(.69,.077*(j-3.5),-.012),(.411,.037,.014))
    finish(soffit,"ceiling-inserts",public)
    # Ribbed dark backdrop and concealed cove behind each balcony.
    panels=skin()
    for f in (-1,1):
        for i in range(28):
            x=f*(.44+i*.934)
            d=16.704-.0042*x*x
            box(panels,"tinted",(x,-d,20.339),(.941,.17,18.533))
            box(panels,"marine",(x,-d-.122,20.339),(.062,.17,18.533),bevel=.017)
            if i%5==0:box(panels,"indigo",(x,-d-.196,20.339),(.029,.067,18.51))
        for i in range(5):
            a=BAY*f*i
            p=pol(a,58.084)
            q=pol(a+BAY*f,58.084)
            for z,t in ((6.18,11.106),(11.106,15.43),(15.43,22.834),(22.834,30.564)):
                if i in (0,1,2) and z==6.18:continue
                for j in range(22):
                    u=p.lerp(q,j/22)
                    v=p.lerp(q,(j+1)/22)
                    beam(panels,"marine" if not j%7 else "lapis",u+Z*((z+t)/2),v+Z*((z+t)/2),.095,t-z)
                    beam(panels,"tinted",u+Z*z,u+Z*t,.091,.153)
                    if j%7==0:beam(panels,"azure",u+Z*(z+.146),v+Z*(z+.146),.139,.035)
    finish(panels,"curtain-walls",public)

# Assembly: installation
def installation(root):
    palette()
    # A static study of the suspended hoops in the atrium. The wave is
    # an original arrangement, not a sampled performance or motion path.
    work=node("kinetic-atrium",root)
    s=skin()
    hangers=skin()
    wheel(s,"marine",O,X,.557,.764,-.079,.079,80)
    wheel(s,"pulse",O,X,.533,.556,-.063,.063,80)
    wheel(s,"brushed",O,X,.536,.566,.063,.087,80)
    wheel(s,"lapis",O,X,.738,.772,-.066,.064,80)
    for j in range(14):
        a=tau*j/14
        c=.709*(X*sin(a)+Z*cos(a))
        rod(s,"brushed",c-Y*.074,c-Y*.086,.0086,6)
    for k,(n,x,y) in enumerate(((42,17.67,-32.048),(32,14.203,-40.618))):
        for i in range(n):
            t=2*i/(n-1)-1
            a=1.39*t+.928+k*.467
            elev=15.66+4.573*cos(t*5.03+k*3.162)+1.873*sin(t*8.67+k*2.21)
            p=pt(x*t,y+2.711*sin(t*5.171+1.84*k),elev)
            if k==0 and i==0:
                original=finish(s,"kinetic-hoop",work,p,a)
            else:repeat(original,work,p,a)
            for side in (-1,1):
                c=p+side*.265*ort(a)+.714*Z
                end=pt(c.x,c.y,SOFFIT-.163)
                rod(hangers,"tubes",c,end,.004,5)
                rod(hangers,"service",c-.056*Z,c+.099*Z,.014,6)
                drum(hangers,"tray",.072,-.293,.111,12,end)
    finish(hangers,"hoist-lines",work)
    # Circular media frame akin to a clock at the end of the atrium.
    dial=skin()
    m=pt(0,-21.253,17.991)
    wheel(dial,"stainless",m,X,4.276,4.743,-1.013,.065,128)
    wheel(dial,"honey",m,X,4.163,4.284,.009,.132,128)
    wheel(dial,"lapis",m,X,0,4.175,-.953,-.044,128)
    for r,k in ((4.083,"glow"),(3.51,"ice"),(2.783,"azure"),(1.792,"ice"),(1.184,"plasma"),(.73,"glow")):
        wheel(dial,k,m,X,r-.051,r,.002,.054,104)
    for j in range(72):
        a=tau*j/72
        u=cos(a)*X+sin(a)*Z
        for radius,hi in ((3.832,.17 if j%3 else .237),(1.472,.118)):
            p=m+u*radius-.026*Y
            rod(dial,"diffuser" if j%6==0 else "azure",p-u*hi,p+u*hi,.023 if j%6 else .056,8)
        p=m+u*(2.25+.31*sin(a*9))-.09*Y
        rod(dial,"glow",p-u*.113,p+u*.113,.055,7)
    for x in (-1.84,1.84):
        box(dial,"tubes",m+pt(x,2.631,0),(.613,4.363,6.514))
    for f in (-1,1):
        for radius in (1.013,.792,.452):
            path=[m+pt(radius*cos(t),-.199,.86*radius*sin(t)+f*.248*cos(t)) for t in circle(0,tau,96)]
            tube(dial,"ice" if f==1 else "azure",path,.012,6)
    finish(dial,"atrium-medallion",work)

# Assembly: radius_bar
def radius_bar(root):
    palette()
    # Pair of recessed Terrace bars. Vertical blades frame a wave of
    # warm light, repeated on opposite walls of each seating pocket.
    s=skin()
    counter=skin()
    cove=skin()
    back=skin()
    blades=skin()
    rect(s,"polished",-5.402,-1.104,-.037,5.402,7.016,.004)
    rect(s,"tinted",-5.072,6.97,0,5.072,7.272,4.586)
    rect(s,"bronze",-5.092,-.061,3.986,5.092,7.104,4.263)
    for f in (-1,1):
        x=f*4.892
        box(s,"tinted",(x,3.556,2.067),(.238,7.121,4.134))
        for i in range(72):
            y=.116+i*.094
            q=.79+.369*cos(.191*i+.26)+.317*sin(i*.111)
            m=1.979+.461*sin(3*i/16)
            box(blades,"sunset",(x-.154*f,y,2.021),(.216,.037,3.974))
            if i in (17,18,31,39,60,61):continue
            box(blades,"honey" if i%4 else "glow",(x-.278*f,y,m),(.076,.025,q*2),bevel=.01)
            if i%3==1:box(blades,"glow",(x-.285*f,y-.037,m),(.017,.027,q*1.762))
    # Arched mouth with a tapering blue-lit reveal.
    outline=[(-4.75,0),(-4.75,2.404)]
    outline.extend((-3.56-1.19*cos(t),2.404+1.308*sin(t)) for t in circle(0,1.39,24)[1:])
    outline.extend((3.779*k,3.921-.228*k*k) for k in circle(-1,1,40))
    outline.extend([(-x,z) for x,z in outline[:25][::-1]])
    for i,((x,z),(a,h)) in enumerate(zip(outline,outline[1:])):
        p=pt(x,-.029,z)
        q=pt(a,-.029,h)
        n=pt(x- a,0,z-h).cross(Y).normalized()
        # Close out the wedge between the crown and square outer shell.
        if i>2 and i<len(outline)-4:
            solid(cove,"bronze",[p,q,pt(a,-.029,4.39),pt(x,-.029,4.39)])
        solid(cove,"gutta",[p,p+.438*Y,q+.438*Y,q],True)
        solid(cove,"marine",[p,p-.232*n,q-.232*n,q],True)
    tube(cove,"indigo",[pt(x*1.052,-.108,z*1.061) for x,z in outline],.067,10)
    tube(cove,"brushed",[pt(x,-.089,z) for x,z in outline],.027,8)
    box(cove,"tinted",(0,-.129,3.532),(3.362,.454,.468),bevel=.192)
    lettering(cove,"diffuser","RADIUS_BAR",pt(0,-.36,3.524),X,Z,.243,.052,1.006)
    for j in range(-3,4):
        x=j*1.206
        path=[pt(x,.246,3.94),pt(x,5.453,3.94)]
        path.extend(pt(x,5.453+.588*sin(t),3.352+.588*cos(t)) for t in circle(0,Q,16)[1:])
        path.append(pt(x,6.041,1.13))
        tube(s,"sunset",path,.057,9)
        tube(s,"glow",[v-.046*Y-.028*Z for v in path],.025,9)
        for i in range(3):drum(s,"gutta",.119,3.952,3.994,24,pt(x-.439,1.34+2.213*i,0))
    # Solid surface top, glass shelves and a small tapping station.
    backbar(back,15,pt(0,6.707,0))
    box(counter,"sunset",(0,4.29,.078),(8.36,.946,.146),bevel=.023)
    box(counter,"shale",(0,4.297,.536),(8.36,.972,.816),bevel=.061)
    box(counter,"bronze",(0,4.294,.954),(8.503,1.137,.073),bevel=.023)
    box(counter,"piano",(0,4.293,1.03),(8.567,1.161,.086),bevel=.019)
    for f in (-1,1):
        x=f*.779
        drum(counter,"brass-trim",.062,1.072,1.682,24,pt(x,4.294,0))
        box(counter,"ink",(f*2.997,4.072,1.241),(.414,.062,.251),bevel=.013,tilt=-.215)
        drum(counter,"bronze",.038,1.067,1.24,13,pt(f*2.997,4.099,0))
    rod(counter,"sunset",pt(-.841,4.291,1.634),pt(.841,4.291,1.634),.062,18)
    for j in range(8):
        p=pt(.173*(j-3.5),4.289,1.634)
        tube(counter,"silver",[p,p-.159*Y,p-.173*Y-.083*Z],.023,10)
        rod(counter,"rose-gold",p-.112*Y,p-.121*Y+.133*Z,.022,9)
    for f in (-1,1):
        a=f*.535
        v=pt(0,39,HOUSE[3])+pol(a,60.753)
        b=node("terrace-bar",root,v,a)
        if f<0:
            made=[finish(obj,name,b) for obj,name in ((s,"bar-lined-bay"),(blades,"bar-wave"),
                 (cove,"bar-arch"),(back,"spirits"),(counter,"taps"))]
        else:
            for obj in made:repeat(obj,b)

# Assembly: concessions
def concessions(root):
    palette()
    lobbies=node("lobbies",root)
    # Event-level circular gateway. A short ribbed cross passage beyond
    # the opening leads into a horizontal brass-lined serving counter.
    arc=node("arc-bar",lobbies,(0,-14.471,0),pi)
    bar=skin()
    frame=skin()
    shelves=skin()
    lamps=skin()
    for i in range(88):
        a,b=pi*i/88,pi*(i+1)/88
        x0,x1=3.674*cos(a),3.674*cos(b)
        p=pt(x0,0,3.674*sin(a))
        q=pt(x1,0,3.674*sin(b))
        solid(frame,"ink",[p,pt(x0,0,4.916),pt(x1,0,4.916),q])
        solid(frame,"bronze",[p,q,q+Y*.764,p+Y*.764],True)
    for size,r,key,y in ((3.251,.044,"glow",-.069),(3.452,.216,"bronze",0),
                       (3.773,.041,"sunset",-.101),(3.252,.109,"bronze-fine",.314)):
        tube(frame,key,[pt(size*cos(t),y,size*sin(t)+.011) for t in circle(0,pi,96)],r,12)
    for d in (-1,1):
        box(frame,"ink",(d*8.036,.333,2.463),(8.774,.679,4.926))
        box(bar,"tinted",(d*11.957,6.453,2.77),(.471,11.913,5.54))
        box(lamps,"bronze",(d*7.989,-.041,2.188),(8.006,.112,.998),bevel=.02)
        for j in range(45):
            for k in range(5):
                p=pt(d*(4.078+.177*j),-.103,1.818+.181*k)
                rod(lamps,"sunset",p,p-.047*Y,.083,9)
                rod(lamps,"glow",p-.059*Y,p-.032*Y,.053,10)
    rect(bar,"soot",-12.47,12.394,0,12.47,12.767,5.433)
    rect(bar,"soot",-12.448,.023,4.784,12.448,12.49,5.207)
    rect(bar,"obsidian",-12.434,-4.02,.0004,12.433,12.425,.007)
    for i in range(-48,49):
        x=i*.243
        box(bar,"brushed",(x,6.502,4.639),(.069,11.894,.261))
        if not i%7:box(bar,"glow",(x,6.506,4.502),(.047,11.824,.018))
    for d in (-1,1):
        for j,y in enumerate((9.203,11.584)):
            p=pt(4.379*d,y,.549)
            box(bar,"umber",p,(8.673,1.058,1.089),bevel=.058)
            box(bar,"piano",p+Z*.561,(8.731,1.178,.084),bevel=.016)
            if j:
                backbar(shelves,16,pt(4.379*d,y+.468,.163))
                continue
            for i in range(7):
                x=4.379*d
                box(bar,"bronze",(x,y-.551,.135+i*.127),(8.692,.053,.061))
            box(bar,"glow",(4.379*d,y-.545,1.033),(8.643,.017,.019))
            for i in range(10):
                x=4.379*d+(i-4.5)*.836
                drum(bar,"brushed",.079,1.149,1.286,12,pt(x,y,0))
                drum(bar,"lapis",.071,1.286,1.298,12,pt(x,y,0))
    lettering(bar,"glow","ARC_BAR",pt(0,11.844,3.927),X,Z,.442,.044)
    finish(bar,"event-counter",arc)
    finish(lamps,"event-wall-lights",arc)
    finish(frame,"arc-portal",arc)
    finish(shelves,"bottles",arc)
    # Main level counter follows the outer wall, facing into the Atrium.
    serve=node("atrium-kitchen",lobbies,(0,0,MAIN))
    s=skin()
    radius=56.096
    width=.43
    for ri,ro,z,h,k in (
        (radius-.11,radius+.932,.012,1.062,"umber"),
        (radius-.165,radius+.986,1.061,1.137,"piano"),
        (radius-.13,radius-.097,1.008,1.027,"honey"),
        (radius+2.418,radius+2.877,.009,3.912,"bronze"),
        (radius+1.928,radius+2.69,.082,.94,"ink"),
        (radius+1.899,radius+2.7,.94,1.005,"limed"),
        (radius-.867,radius+2.892,3.724,4.146,"ink"),
        (radius-.915,radius-.861,3.775,3.832,"honey")):
        annulus(s,k,ri,ro,z,h,80,(-width,width))
    for i in range(153):
        a=(i/76-1)*.4296
        box(s,"bronze-fine",pol(a,radius-.128,.504),(.243,.087,.935),a,.008)
    for i in range(24):
        a=(i-11.5)*.03539
        v=pol(a,radius+2.383,2.181)
        if 9<=i<15:
            box(s,"ink",v,(2.056,.107,1.517),a,.025)
            for m in range(6):
                box(s,"glow",v-pol(a,.063)+Z*(m-2.5)*.174,(1.512,.021,.016),a)
        else:
            box(s,"lapis",v,(1.998,.116,1.896),a,.095)
            box(s,"honey",v-pol(a,.084),(1.836,.067,1.778),a,.029)
        p=pol(a,radius-.477,3.72)
        path=[p+.286*Z]
        path.extend(p+pol(a,.511*(1-cos(t)),.253-.661*sin(t)) for t in circle(0,Q,14))
        path.extend(p+pol(a,1.996+.623*sin(t),-.408-.617*(1-cos(t))) for t in circle(0,Q,14))
        path.append(p+pol(a,2.619,-2.661))
        tube(s,"bronze",path,.079,10)
        tube(s,"glow",[v-pol(a,.038,.068) for v in path],.021,8)
        if i%2==1:
            h=pol(a,radius+.171,2.732)
            oval(s,"glow",h,(.192,.192,.192),16,10)
            rod(s,"brass-trim",h,h+.976*Z,.009,8)
            for m in range(14):
                v=ort(a+tau*m/14)
                tube(s,"bronze",[h+v*(.243*cos(t))+.245*sin(t)*Z for t in circle(-Q,Q,11)],.006,5)
            for m in (-.192,-.103,0,.103,.192):ring(s,"bronze",sqrt(.244**2-m*m),m,.005,18,5,h)
        if i%2:
            # Small tills and vitrine shelving.
            box(s,"tinted",pol(a,radius+.071,1.377),(.488,.067,.258),a,.022,.176)
            drum(s,"bronze",.039,1.106,1.323,10,pol(a,radius+.041))
        else:
            for k in range(6):
                p=pol(a,radius+.584,1.241,(k-2.5)*.127)
                drum(s,"brushed",.054,-.102,.098,11,p)
                ring(s,"silver",.054,.092,.004,11,6,p)
    for d in (-1,1):
        a=d*.283
        p=pol(a,55.139,3.319)
        box(s,"bronze",p,(5.002,.121,.697),a,.071)
        lettering(s,"diffuser","ATRIUM_KITCHEN",p-pol(a,.067),-ort(a),Z,.261,.051)
    finish(s,"atrium-counter",serve)
    # Lower Gallery service bay opening onto the 300 / 400 transfer.
    s=skin()
    box(s,"tinted",(0,-25.573,2.056),(10.449,.251,4.112))
    for i,h in enumerate((.158,1.046,1.1)):
        box(s,("shale","bronze","ink")[i],(0,-28.271,(h+.011)/2),((10.128,10.23,10.296)[i],1.037+i*.031,h-.011))
    for i in range(33):
        box(s,"sunset",((i-16)*.311,-28.868,.527),(.082,.049,.919))
    box(s,"marine",(0,-28.11,4.07),(10.518,5.982,.191),bevel=.059)
    for i in range(-7,8):
        box(s,"glow",(i*.681,-28.16,3.949),(.046,5.845,.081))
    box(s,"glow",(0,-28.851,1.004),(10.264,.044,.032))
    box(s,"ink",(0,-30.661,3.479),(4.363,.224,.604),bevel=.121)
    for x in (-1.811,1.811):
        rod(s,"bronze",pt(x,-30.666,3.651),pt(x,-30.666,4.007),.021,9)
    lettering(s,"ice","CENTER_BAR",pt(0,-30.792,3.487),X,Z,.249,.056)
    backbar(s,17,pt(0,-26.081,.073))
    finish(s,"center-bar",lobbies,(0,0,HOUSE[5]))

# Assembly: pendants
def pendants(root):
    palette()
    # Lantern lattice above the gallery. Two interleaved helical paths
    # form triangles around each light diffuser.
    s=skin()
    string=skin()
    r=.723
    oval(s,"honey",O,(.512,.512,.512),32,20)
    def place(i,j):
        lat=(i-5)*pi/10
        return normal(tau*(j+.5*(i%2))/14,lat)*r
    for i in range(10):
        for j in range(14):
            a,b=place(i,j),place(i+1,j)
            if i!=0:rod(s,"sunset",a,place(i,j+1),.009,6)
            rod(s,"sunset",a,b,.012,6)
            if i not in (0,9):rod(s,"bronze-fine",a,place(i+1,j+(1 if i%2 else -1)),.009,6)
    drum(s,"bronze",.087,r-.053,r+.151,16,bevel=.015)
    for d in (-1,1):
        for j in range(7):
            p=pt((19.92+j*3.314)*d,-41.068-.959*cos(j*1.48),38.617-.41*cos(j*2.294))
            if d<0 and j==0:src=finish(s,"geodesic-lantern",root,p)
            else:repeat(src,root,p)
            q=pt(p.x,p.y,40.199)
            rod(string,"tray",p+Z*r,q,.016,8)
            drum(string,"tray",.138,-.112,.024,12,q)
    finish(string,"ball-pendants",root)

# Assembly: collar
def collar(root):
    palette()
    surround=node("inclined-podium",root)
    wall=skin()
    joints=skin()
    openings=skin()
    reveals=skin()
    # 12 faceted panels per radial bay, with continuous backing and
    # pronounced horizontal shadow groove above the doorway headers.
    for i in range(-16,16):
        a=i*BAY
        angles=(a-BAY*.5,a+BAY*.5)
        span=12
        door=i in ENTRIES
        service=i in PORTALS
        bridge=i in BRIDGE
        if not door:
            annulus(reveals,"lintel",66.754,72.965,5.936,6.182,20,angles)
        levels=[(0.,2.78),(2.78,EDGE-.018),(EDGE+.019,PODIUM-.137)]
        for j,(lo,hi) in enumerate(levels):
            if (j<2 and door) or (j==2 and bridge):continue
            start=lo if j==0 else lo+.003
            if j==1 and bridge:hi=5.911
            if j==2:
                if not bridge:ring(joints,"steel-cast",curb(start)-.017,EDGE,.04,18,7,arc=angles)
            for k in range(span):
                if not j and service and k in (5,6):continue
                b=a+(k/12-.5)*BAY
                c=a+((k+1)/12-.5)*BAY
                ro,rt=curb(start),curb(hi)
                p,q=pol(b,ro,start),pol(c,ro,start)
                u,v=pol(b,rt,hi),pol(c,rt,hi)
                pane(joints,"mastic",p,q,u,v,.204,-.032)
                w=.0053 if k%4 else .008
                n=ort((b+c)*.5)
                key=("sandy","clay","sandy","lunar","dune")[(k+i*3)%5]
                # Few full-height expansion joints. Keep the front flush
                # between joined panels below the continuous horizontal band.
                hi_edge=.00025 if j==0 else .0027
                pane(wall,key,p+w*n,q-.004*n,u+w*n-Z*hi_edge,v-.004*n-Z*hi_edge,.089,.002)
                if not j:
                    beam(joints,"bronze",p+Z*.091,q+Z*.091,.096,.181)
                if j==2:
                    beam(joints,"brushed",u,v,.151,.052)
        if service:
            w=sin(BAY/12)*SILL
            for f in (-1,1):
                p=pol(a,SILL-.424,1.393,f*w*.5)
                box(openings,"lintel",p,(w-.009,.127,2.773),a,.004)
                box(openings,"gutter",p+pol(a,.078,-.171),(w-.118,.042,2.148),a,.011)
                x=f*.126
                tube(openings,"brushed",[pol(a,SILL+t,z,x) for t,z in ((-.346,1.286),(-.224,1.286),(-.224,.961),(-.346,.961))],.016,9)
                for dz in (.32,1.27,2.174):
                    rod(openings,"brushed",pol(a,SILL-.356,dz,f*(w-.051)),pol(a,SILL-.356,dz+.112,f*(w-.051)),.022,10)
                pane(reveals,"umber",pol(a,SILL-.598,0,f*w),pol(a,SILL,0,f*w),
                    pol(a,SILL-.598,2.78,f*w),pol(a,curb(2.78),2.78,f*w),.081)
            box(openings,"bronze",pol(a,SILL,2.692),(2*w,.958,.178),a)
            box(openings,"glow",pol(a,SILL+.209,2.583),(.789,.182,.041),a)
            box(openings,"linen",pol(a,curb(3.153)+.053,3.153),(.617,.053,.187),a)
            lettering(openings,"ink","E"+str(i+17),pol(a,curb(3.153)+.104,3.152),ort(a),Z,.093,.064)
        if not bridge:
            # Vertical returns of the panel to the top reveal.
            if door:
                annulus(reveals,"bronze",72.33,curb(EDGE)-.038,EDGE-.052,EDGE+.064,20,angles)
                ring(reveals,"brushed",curb(EDGE)-.02,EDGE,.041,16,8,arc=angles)
            for f in (-1,1):
                b=a+.5*BAY*f
                if door and i+f not in ENTRIES:
                    pane(reveals,"shale",pol(b,67.084,0),pol(b,SILL,0),pol(b,67.084,EDGE),pol(b,curb(EDGE),EDGE),.21)
                if i+f in BRIDGE:
                    pane(reveals,"bronze",pol(b,67.051,6.18),pol(b,curb(6.18),6.18),
                        pol(b,67.051,PODIUM),pol(b,CORNICE,PODIUM),.182)
    for r,z,w in ((CORNICE-.082,PODIUM-.041,.063),(CORNICE-.067,PODIUM-.128,.04)):
        ring(joints,"stainless",r,z,w,640,10)
    annulus(joints,"tray",CORNICE-.452,CORNICE-.028,PODIUM-.128,PODIUM-.052,512)
    finish(wall,"sloping-eifs",surround)
    finish(joints,"wall-liners",surround)
    finish(openings,"utility-doors",surround)
    finish(reveals,"architraves",surround)
    lum=skin()
    box(lum,"gutta",(0,-.041,.014),(.241,.126,.463),bevel=.029,tilt=.253)
    box(lum,"coal",(0,-.189,.043),(.413,.412,.195),bevel=.038,tilt=.581)
    for f in (-1,1):
        box(lum,"lintel",(.218*f,-.211,.018),(.035,.313,.086),bevel=.007,tilt=.481)
        rod(lum,"brushed",pt(.214*f,-.26,-.036),pt(.252*f,-.26,-.036),.039,6)
    box(lum,"led-off",(0,-.149,-.037),(.333,.294,.032),bevel=.011,tilt=.581)
    for k in range(7):
        q=k*.043-.129
        box(lum,"ribbed",(0,-.247+q,.14+.66*q),(.337,.015,.06),tilt=.581)
    for i in range(-16,16):
        if i in BRIDGE:continue
        for j in range(3):
            a=(i+(j-1)/3)*BAY
            z=7.663 if i in ENTRIES else 5.184
            p=pol(a,curb(z),z)
            if i==-16 and j==0:src=finish(lum,"exterior-light",surround,p,a)
            else:repeat(src,surround,p,a)

# Assembly: portals
def portals(root):
    palette()
    lobby=node("ground-arrivals",root)
    leaf=skin()
    # A pair of doors on a single threshold. Panic hardware, hinge pins,
    # face plates and two-sided glazing belong to the same linked bay.
    for d in (-1,1):
        x=.47*d
        for t in (-1,1):
            box(leaf,"silver",(x+t*.417,0,1.243),(.092,.061,2.456),bevel=.004)
            box(leaf,"gasket",(x+t*.367,0,1.254),(.016,.046,2.29))
        for z,h in ((.139,.249),(2.391,.158)):
            box(leaf,"silver",(x,0,z),(.764,.061,h))
        box(leaf,"door",(x,-.002,1.281),(.729,.017,2.099))
        box(leaf,"gutta",(x,.043,1.114),(.872,.056,.068),bevel=.006)
        box(leaf,"brushed",(x,.081,1.112),(.718,.067,.072),bevel=.012)
        for z in (1.087,1.597):
            q=pt(d*.111,-.033,z)
            rod(leaf,"stainless",q+Y*.009,q-Y*.083,.013,9)
            rod(leaf,"wear",q+Y*.009,q-Y*.014,.031,10)
        rod(leaf,"brushed",pt(d*.111,-.11,1.056),pt(d*.111,-.11,1.627),.016,12)
        for z in (.273,1.284,2.139):
            p=pt(.934*d,-.027,z)
            rod(leaf,"silver",p,p+.122*Z,.013,9)
        box(leaf,"brushed",(x,.051,2.348),(.386,.118,.087),bevel=.017)
        p=pt(.088*d,-.036,1.008)
        rod(leaf,"tinted",p,p-.014*Y,.023,12)
    box(leaf,"stainless",(0,0,.006),(1.886,.241,.012))
    box(leaf,"brushed",(0,0,2.519),(1.881,.129,.098))
    box(leaf,"carbon",(.951,0,1.282),(.054,.141,2.564))
    width=1.917
    doors=skin()
    s=skin()
    board=skin()
    monitor=skin()
    angle=BAY*.5
    radius=72.509
    for i in range(10):
        k=(i-4.5)*width*.5/radius
        if not i%2:
            q=pol(k,radius+.027,1.398)
            rod(doors,"honey",q,q+pol(k,.014),.096,20)
            lettering(doors,"ink","AUTO",q+pol(k,.017),ort(k),Z,.027,.062)
    for f in (-1,1):
        a=width*2.5/radius
        annulus(doors,"ink",72.357,72.534,0,2.564,11,(a,angle) if f==1 else (-angle,-a))
        for j in range(2):
            p=pol(f*(a+.009+j*.0147),72.548,1.311)
            box(doors,"reflective",p,(.987,.023,2.412),f*(a+.009+j*.0147))
        box(doors,"silver",pol(f*a,72.513,1.283),(.082,.166,2.566),f*a)
    annulus(s,"ink",72.434,72.582,2.561,4.029,44,(-angle,angle))
    for i in range(11):
        a=(i-5.5)*BAY/11
        b=a+BAY/11
        p,q=pol(a,radius,4.027),pol(b,radius,4.027)
        pane(s,"reflective",p,q,p+2.321*Z,q+2.321*Z,.042,.025)
        box(s,"brushed",pol(a,radius,5.162),(.043,.087,2.386),a)
        if not i%3:box(s,"brushed",pol(a,radius,5.162),(.078,.154,2.386),a)
    for z,h in ((2.751,.276),(3.601,.264),(4.023,.086),(6.186,.06)):
        annulus(s,"lintel" if h>.16 else "bronze",72.459,72.834,z-h/2,z+h/2,30,(-angle,angle))
    box(monitor,"charcoal",(0,-.029,0),(1.327,.136,.828),bevel=.032)
    box(monitor,"lapis",(0,-.107,0),(1.259,.026,.717),bevel=.012)
    box(monitor,"marine",(0,-.124,-.298),(1.24,.009,.107))
    lettering(monitor,"ice","SPHERE",pt(0,-.134,.106),X,Z,.106,.048)
    lettering(monitor,"azure","LAS_VEGAS",pt(0,-.135,-.083),X,Z,.052,.054)
    for j in range(21):
        r=.015+.028*(sin(j*.477)+cos(j*1.325)+2)
        box(monitor,"indigo",((j-10)*.054,-.131,-.256),(.021,.006,r))
    for i in range(-3,4):
        a=i*1.879/radius
        t=pol(a,72.923,3.194)
        box(board,"gutter",t+pol(a,-.218),(.774,.32,.511),a)
    annulus(board,"charcoal",72.711,73.01,3.856,4.617,17,(-.059,.059))
    for f in (-1,1):
        box(board,"seam",pol(f*.049,72.631,4.158),(.172,.51,.218),f*.049)
    for j,i in enumerate(ENTRIES):
        parent=node("door-set",lobby,az=i*BAY)
        if not j:
            made=[finish(o,k,parent) for o,k in ((doors,"side-lights"),(s,"door-header"),(board,"sign-back"))]
        else:
            for obj in made:repeat(obj,parent)
        for k in range(-2,3):
            a=k*width/radius
            p=pol(a,radius)
            if not j and k==-2:pair=finish(leaf,"door-pair",parent,p,a)
            else:repeat(pair,parent,p,a)
        for k in range(-3,4):
            a=k*1.879/radius
            t=pol(a,72.923,3.194)
            if not j and k==-3:copy=finish(monitor,"wayfinding",parent,t,a)
            else:repeat(copy,parent,t,a)
        key="PLAZA_ENTRY" if i<-5 else "EAST_ENTRY" if i<0 else "WEST_ENTRY"
        label=skin()
        lettering(label,"diffuser",key,pt(0,-73.027,4.246),X,Z,.428,.048,.927)
        finish(label,"entry-sign",parent)
    # Weather soffit. Upper bridge landing above the west entrance.
    for i in ENTRIES:
        a=i*BAY
        s=skin()
        annulus(s,"tray",66.913,72.546,5.809,6.177,16,(a-BAY/2,a+BAY/2))
        for k in range(9):
            q=a+(k-4)*BAY/10
            rod(s,"diffuser",pol(q,67.339,5.785),pol(q,71.716,5.785),.024,7)
        finish(s,"entry-soffit",lobby)

# Assembly: bridge
def bridge(root):
    palette()
    assembly=node("bridge-arrival",root,az=BRIDGE_AZ)
    apron=skin()
    deck=skin()
    roofdeck=skin()
    elevation=skin()
    ties=skin()
    # Expansion joint around the collar. Keep the access steel inside
    # the circular first band and the bridge support piers outside it.
    annulus(apron,"gutter",66.822,74.963,5.661,MAIN-.057,160,(-FAN,FAN))
    annulus(apron,"obsidian",66.887,74.965,MAIN-.057,MAIN,160,(-FAN,FAN))
    for radius in (73.182,73.228,74.911):
        ring(apron,"bead",radius,MAIN-.025,.025,128,8,arc=(-FAN,FAN))
    annulus(apron,"tray",66.918,74.967,10.053,10.354,160,(-FAN,FAN))
    finish(apron,"movement-joint",assembly)
    def fascia(t):
        # Ease the raised cap into the collar below the first LED rail.
        return cap(t)-.347*(1-ease_area(t/.125))
    for j in range(40):
        t=j/40
        w=(j+1)/40
        for k in range(48):
            a,b=k/24-1,(k+1)/24-1
            for m,key,h,q,winding in ((deck,"obsidian",MAIN,MAIN,1),(deck,"soffit",5.292,5.292,-1),
                     (roofdeck,"cladding",cap(t),cap(w),1),(roofdeck,"ink",cap(t)-.346,cap(w)-.346,-1)):
                solid(m,key,[flare(t,a,h),flare(w,a,q),flare(w,b,q),flare(t,b,h)][::winding],True)
        for sg in (-1,1):
            p,q=flare(t,sg),flare(w,sg)
            for z0,z1,k in ((5.284,5.423,"gutta"),(5.424,6.551,"zinc"),(6.551,6.619,"brushed")):
                beam(elevation,k,p+Z*((z0+z1)/2),q+Z*((z0+z1)/2),.217,z1-z0)
            pane(elevation,"reflective" if sg==1 else "zinc",
                p+Z*6.595,q+Z*6.595,p+Z*(cap(t)-.693),q+Z*(cap(w)-.693),.146,.068)
            beam(elevation,"anodised",p+Z*(fascia(t)-.218),q+Z*(fascia(w)-.218),.256,1.065)
            beam(elevation,"cladding",p+Z*(fascia(t)+.311),q+Z*(fascia(w)+.311),.337,.083)
            if j%2==0:
                beam(elevation,"bronze-fine",p+Z*6.344,p+Z*(cap(t)-.644),.147,.122)
                beam(elevation,"coping",p+Z*5.41,p+Z*6.481,.217,.106)
        if j%4==0:
            tube(roofdeck,"zinc",[flare(t,u,cap(t)+.018) for u in circle(-1,1,32)],.062,9)
    for k in range(24):
        u=(k-11.5)/12
        tube(roofdeck,"flashing",[flare(t,u,cap(t)+.012) for t in circle(0,1,46)],.025,8)
    for t,row in ((.156,(-.876,-.41,0,.4,.851)),(.51,(-.847,-.162,.43,.855)),(.995,(-.731,.708))):
        for u in row:
            p=flare(t,u)
            drum(ties,"cladding",.671,0,5.536,36,p)
            drum(ties,"precast",.879,0,.254,36,p,.047)
            drum(ties,"steel-cast",.732,4.742,5.046,32,p,.043)
            drum(ties,"concrete",.941,5.046,5.486,32,p,.047)
        for a,b in zip(row,row[1:]):
            girder(ties,"grid",flare(t,a,5.006),flare(t,b,5.006),.501,.73,.039)
    finish(deck,"arrival-apron",assembly)
    finish(roofdeck,"entry-flare",assembly)
    finish(elevation,"bridge-curtain",assembly)
    finish(ties,"bridge-bearings",assembly)
    # Arcing on-site length of enclosed pedestrian bridge, terminated
    # on an expansion joint. Its continuation and hotel are off-site.
    s=skin()
    glass=skin()
    frame=skin()
    posts=skin()
    h=cap(1)
    for j in range(60):
        t,w=j/60,(j+1)/60
        for z,mat,d in ((5.282,"zinc",-1),(MAIN,"obsidian",1),(h,"cladding",1),(h-.666,"tinted",-1)):
            solid(s,mat,[link(t,-HALF,z),link(w,-HALF,z),link(w,HALF,z),link(t,HALF,z)][::d])
        for sign in (-1,1):
            x=sign*HALF
            v=link(t,x)
            u=link(w,x)
            pane(glass,"reflective",v+6.426*Z,u+6.426*Z,v+(h-.837)*Z,u+(h-.837)*Z,.084,.053)
            for z,k,d,m in ((5.913,"zinc",.229,1.271),(6.513,"brushed",.269,.087),
                           (10.428,"bronze",.139,.069),(h-.357,"zinc",.23,1.844),
                           (h+.545,"cladding",.295,.091)):
                beam(frame,k,v+z*Z,u+z*Z,d,m)
            if not j%3:
                box(frame,"anodised",v+Z*9.362,(.151,.084,5.756),JOIN+t*SWEEP)
        if not j%3:
            a=JOIN+SWEEP*t
            box(frame,"seam",link(t,0,h+.041),(2*HALF,.048,.108),a)
            box(frame,"brushed",link(t,0,h-.723),(HALF*1.946,.295,.144),a)
            box(frame,"ice",link(t,0,h-.821),(HALF*1.91,.132,.071),a)
        if not j%5:
            a=JOIN+t*SWEEP
            girder(frame,"service",link(t,-HALF,5.616),link(t,HALF,5.616),.321,.764,.028)
            for sign in (-1,1):
                x=sign*(HALF-.312)
                box(frame,"brushed",link(t,x,9.318),(.219,.288,6.445),a)
                p=link(t,x,6.429 if j%10 else 11.916)
                q=link(t+5/60,x,11.916 if j%10 else 6.429)
                beam(frame,"silver",p,q,.139,.179)
    for j in (0,1):
        a=JOIN+SWEEP*j
        for sign in (-1,1):
            box(frame,"silver",link(j,sign*HALF,9.381),(.379,.279,7.826),a)
        for z,d,hgt in ((5.73175,.308,.8965),(h-.23,.283,1.19)):
            box(frame,"steel-cast",link(j,0,z),(2*HALF,d,hgt),a)
    for t in (.307,.901):
        a=JOIN+t*SWEEP
        p=link(t)
        drum(posts,"precast",.86,0,4.752,56,p)
        drum(posts,"brushed",.938,0,.341,56,p,.027)
        for sign in (-1,1):
            beam(posts,"cladding",p+Z*2.402,link(t,sign*4.622,5.132),.619,.553)
            box(posts,"steel-cast",link(t,sign*4.622,5.174),(1.212,.88,.269),a,.037)
        box(posts,"anodised",link(t,0,4.864),(10.04,.746,.712),a,.077)
    finish(glass,"bridge-glass",assembly)
    finish(s,"bridge-deck",assembly)
    finish(frame,"bridge-stringers",assembly)
    finish(posts,"bridge-piers",assembly)

# Assembly: spines
def spines(root):
    palette()
    bridge=node("bridge-lobby",root,az=BRIDGE_AZ)
    backing=skin()
    desk=skin()
    # Twenty-nine distinct profiles. The light strip turns tangentially
    # onto the soffit and stops at the dark face of the ceiling.
    for i in range(29):
        s=skin()
        t=.048+.923*i/28
        a=flare(t,-1,MAIN)
        tangent=(flare(t+.003,-1)-flare(t-.003,-1)).normalized()
        u=Z.cross(tangent)
        height=cap(t)-MAIN-.505
        width=4.628+2.164*sin(pi*t)**2+.573*t
        def profile(d):
            r=1.104+.211*(1-t)-d
            return [(d,0),(d,height-r-d)]+[
                (r+d-r*cos(v),height-r-d+r*sin(v)) for v in circle(0,Q,28)[1:]
            ]+[(width,height-d)]
        def corner(x,z,y=0):
            return a+u*x+Z*z+tangent*y
        for j,(d,offset,depth,k) in enumerate((
                (.064,-.104,.238,"cream"),(.271,-.126,.168,"fog"),(.231,.184,.064,"azure"),
                (.272,.214,.061,"ice"),(.283,-.144,.116,"marine"))):
            pts=[corner(x,z,offset) for x,z in profile(d)]
            pts2=[corner(x,z,offset+depth) for x,z in profile(d)]
            for v in range(len(pts)-1):
                solid(s,k,[pts[v],pts2[v],pts2[v+1],pts[v+1]],True)
            if j in (0,1):
                rows=[]
                for (x,z),(X0,Z0) in zip(profile(d),profile(d+.208)):
                    rows.append([corner(x,z,offset),corner(X0,Z0,offset),
                        corner(X0,Z0,offset+depth),corner(x,z,offset+depth)])
                loft(s,k,rows,smooth=True,caps=True)
        c=corner(width-.116,height-.221)
        beam(s,"brushed",c+.163*tangent,c-.159*tangent,.206,.286)
        if i%4==0:
            v=corner(.177,1.761,.69)
            beam(s,"tinted",v-.426*tangent,v+.426*tangent,.104,.596)
            for j in range(5):
                m=v+.053*u+(j-2)*.078*Z
                beam(s,"ice",m-.339*tangent,m+tangent*(.235+.016*j),.015,.01)
        finish(s,"bridge-spine",bridge,order=i+1)
        if i==0:continue
        q=t-.923/28
        pv=flare(q,-1,MAIN)
        high=cap(q)-MAIN-.505
        prev=Z.cross((flare(q+.003,-1)-flare(q-.003,-1)).normalized())
        w=4.628+2.164*sin(pi*q)**2+.573*q
        solid(backing,"cream",[pv,a,a+height*Z,pv+high*Z])
        p,q=corner(0,height),pv+high*Z
        solid(backing,"fog",[p,q,q+prev*w,p+u*width])
        solid(backing,"tray",[p+u*width,q+prev*w,q+prev*w+.347*Z,p+u*width+.347*Z])
    finish(backing,"cove-liner",bridge)
    # Reception desk and black ceiling grid.
    p=flare(.591,-.63,MAIN)
    u=(flare(.594,-.63)-flare(.588,-.63)).normalized()
    v=Z.cross(u)
    for j in range(28):
        def deskpt(t,h):
            return p+u*(t*4.68)+v*(1.082-.978*t*t)+h*Z
        a=j/14-1
        b=(j+1)/14-1
        pane(desk,"cream",deskpt(a,.107),deskpt(b,.107),deskpt(a,1.141),deskpt(b,1.141),.062)
        for h,k,w,d in ((1.148,"silver",.518,.053),(.073,"bronze",.161,.142),(.184,"azure",.076,.021)):
            beam(desk,k,deskpt(a,h),deskpt(b,h),w,d)
    for i in range(14):
        t=.019+i*.067
        v=cap(t)-.628
        for j in range(28):
            a=-.388+.048*j
            p=flare(t,a,v)
            q=flare(t,a+.048,v)
            beam(desk,"tray",p,q,.092,.164)
            if not j%4:
                drum(desk,"ink",.085,-.183,-.063,11,p)
                drum(desk,"glow",.059,-.201,-.181,10,p)
    finish(desk,"bridge-reception",bridge)
    gate=skin()
    a=flare(.712,.297,MAIN+3.825)
    b=flare(.712,.625,MAIN+3.825)
    u=(b-a).normalized()
    beam(gate,"tray",a,b,.225,.634)
    lettering(gate,"ice","BRIDGE_ENTRY",(a+b)*.5-u.cross(Z)*.129,-u,Z,.21,.049)
    for p in (a,b):
        rod(gate,"bronze",p,p+1.657*Z,.027,9)
    finish(gate,"bridge-sign",bridge)

# Assembly: math_portals
def math_portals(root):
    palette()
    lobby=node("math-lobby",root,az=BRIDGE_AZ)
    # Three sculptural islands open to the full width master reveal.
    for j in range(3):
        a=(j-1)*.302
        t=.241-.064*abs(j-1)
        p=flare(t,a,MAIN)
        u=(flare(t,a+.01)-flare(t,a-.01)).normalized()
        angle=atan2(u.y,u.x)+.437*(j-1)
        height=cap(t)-MAIN-.591
        s=skin()
        def shape(signed):
            path=[pt(signed*(1.621+.079*(1-h)),0,h) for h in circle(0,1.707,8)]
            path.extend(pt(signed*1.565*cos(b),0,1.71+1.516*sin(b)) for b in circle(0,Q,26)[1:])
            return path
        for d in (-1,1):
            path=shape(d)
            for i in range(34):
                q,r=path[i:i+2]
                if i==33:r.x=0.
                rim1=pt(d*(3.171-.337*sin(q.z*.857)),0,q.z)
                rim2=pt(d*(3.171-.337*sin(r.z*.857)),0,r.z)
                for k in (-1,1):
                    c=.526*k
                    solid(s,"marine",[q+c*Y,r+c*Y,rim2+c*Y,rim1+c*Y][::d*k],True)
                for k,material in enumerate(("brushed","azure","ice","plasma","brushed")):
                    if j==1 and k in (1,3):material="pulse"
                    y1,y2=(-.53,-.47,-.387,.387,.47,.53)[k:k+2]
                    solid(s,material,[q+y1*Y,r+y1*Y,r+y2*Y,q+y2*Y][::d],True)
                for t1,t2 in zip(circle(-Q,Q,16),circle(-Q,Q,16)[1:]):
                    def turnpt(m,tv):
                        return m+pt(.398*d*cos(tv),.526*sin(tv),0)
                    solid(s,"lapis",[turnpt(rim1,t1),turnpt(rim1,t2),turnpt(rim2,t2),turnpt(rim2,t1)][::d],True)
            for j0 in (0,1):
                disp=.027+j0*.028
                path=[v+pt(d*.021,0,.017) for v in path]
                tube(s,"ice" if not j0 else "azure",[v+Y*(.46-disp) for v in path],.024,8)
            x=d*2.997
            box(s,"lapis",pt(x,0,(height+3.216)/2),(.865,1.051,height-3.216),bevel=.115)
        z=height
        box(s,"marine",(0,0,(z+3.245)*.5),(6.634,1.05,z-3.229),bevel=.133)
        box(s,"ice",(0,0,z-.043),(6.982,1.231,.092),bevel=.044)
        finish(s,"individual-portal",lobby,p,angle)
    large=skin()
    for x in (-1,1):
        r=76.195
        a=x*.356
        v=pol(a,r,MAIN)
        box(large,"marine",v+1.759*Z,(.717,1.226,3.519),a,.244)
        path=[v+ort(a)*x*(-.277)+.012*Z,v+ort(a)*x*(-.277)+2.332*Z]
        path.extend(v+ort(a)*x*(-.277-1.071*(1-cos(t)))+Z*(2.332+1.003*sin(t))
                    for t in circle(0,Q,24)[1:])
        tube(large,"azure",path,.031,9)
    for k,r,h,w,H in (("marine",76.19,3.584,1.228,.432),("azure",76.205,3.358,.491,.029),
                    ("tinted",76.126,3.889,1.081,.259)):
        annulus(large,k,r-w*.5,r+w*.5,MAIN+h-H/2,MAIN+h+H/2,94,(-.357,.357))
    finish(large,"spanning-portal",lobby)

# Assembly: light_passage
def light_passage(root):
    palette()
    upper=node("arrival-return",root,az=BRIDGE_AZ)
    frame=skin()
    # Smooth cove around each central passage where the V shoes of the
    # lattice approach the level-two lobby. Conceal the raking steel.
    for sign in (-1,1):
        outline=[(7.303,0),(7.303,3.859),(0,3.859),(0,2.781)]
        path=[(0,2.781),(.682,2.775)]
        path.extend((.682+.614*sin(a),2.164+.611*cos(a)) for a in circle(0,Q,16)[1:])
        path.extend([(1.419,1.711),(1.721,.745),(1.949,0)])
        outline+=path[1:]
        band=[(x*sign,z) for x,z in outline][::sign]
        stamp(frame,"marine",pt(0,-73.914,MAIN),X,band,-3.691,.053)
        for y in (0,.586,1.189,1.792,2.396,3.001,3.682):
            pts=[pt(sign*max(0,x-.032),-73.914+y,MAIN+max(.041,z-.03)) for x,z in path]
            tube(frame,"cream",pts,.036,9)
            tube(frame,"azure",[v-.032*Y-.023*sign*X-.011*Z for v in pts],.015,9)
        for y in (-73.972,-70.146):
            box(frame,"ice",(sign*3.474,y,MAIN+1.848),(.042,.029,2.815))
            box(frame,"indigo",(sign*3.788,y,MAIN+1.848),(.014,.029,2.806))
        for j in range(12):
            x=sign*(4.176+.244*j)
            box(frame,"lapis",(x,-73.979,MAIN+1.94),(.059,.078,3.841))
    entry=finish(frame,"lined-passage",upper)
    for a in (-2*BAY,-BAY,BAY,2*BAY):
        # Translate the same liner to the adjacent bays.
        repeat(entry,upper,az=a)
    # East entry with coves against the black wall. Handed one-sided
    # portals leave the centre of the path unobstructed.
    s=skin()
    p=pt(-3.65,0,0)
    path=[p,p+2.647*Z]+[p+pt(1.284*(1-cos(a)),0,2.647+1.338*sin(a)) for a in circle(0,Q,28)[1:]]
    path.append(pt(3.417,0,3.985))
    for j in range(6):
        q=pt(0,1.239*j,0)
        pts=[v+q for v in path]
        for a,b in zip(pts,pts[1:]):
            beam(s,"cream",a,b,.29,.188,Y)
        pts=[v+q-.119*Y+.066*X for v in path]
        tube(s,"plasma",pts,.067,9)
    rect(s,"ink",3.28,-1.041,0,3.606,7.41,4.351)
    for i in range(76):
        u=i*.096
        box(s,"lapis",(3.262,u,1.97),(.058,.026,3.824))
    rect(s,"obsidian",-3.66,-.621,.001,3.285,7.414,.005)
    rect(s,"marine",-3.808,-.673,4.09,3.534,7.396,4.288)
    finish(s,"east-light-tunnel",root,(-22.188,-52.019,0),-.391)

# Assembly: forecourt
def forecourt(root):
    palette()
    site=node("arrival-site",root)
    walk=skin()
    drive=skin()
    trim=skin()
    trench=skin()
    lane=skin()
    # Flush annular perimeter and a plan diagram crop. The off-site
    # parking lots and streets are intentionally outside this study.
    cover=67.096
    def edge(a,r=0,h=0):return pol(a,site_line(a)[0]+r,h)
    def rim(a,r=0,h=0):return pol(a,site_line(a)[1]+r,h)
    for i in range(512):
        a=(i-256)*tau/512
        b=(i-255)*tau/512
        entry=any(abs(a-k*BAY)<.131 for k in ENTRIES)
        for j in range(10):
            p=pol(a,cover).lerp(edge(a),j/10)
            q=pol(b,cover).lerp(edge(b),j/10)
            u=pol(a,cover).lerp(edge(a),(j+1)/10)
            v=pol(b,cover).lerp(edge(b),(j+1)/10)
            k="pave"+str(1+(j*7+i//2+i*j//12)%5)
            solid(walk,k,[p,u,v,q])
            if j>1 and i%2==1:
                beam(trim,"stone",p+Z*.0008,u+Z*.0008,.012,.0012)
            if j%2==1 and j>1:
                beam(trim,"stone",u+Z*.0008,v+Z*.0008,.012,.0012)
        solid(drive,"tarmac",[edge(a),edge(a,8.24),edge(b,8.24),edge(b)])
        solid(drive,"concrete",[edge(a,8.24),rim(a),rim(b),edge(b,8.24)])
        if not entry:
            beam(trim,"limed",edge(a,.106,.073),edge(b,.106,.073),.237,.146)
        else:
            beam(trim,"limed",edge(a,.106,.011),edge(b,.106,.011),.226,.022)
        beam(trim,"limed",edge(a,8.188,.073),edge(b,8.188,.073),.231,.146)
        if i%8<3 and not entry:
            beam(lane,"linen",edge(a,4.119,.003),edge(b,4.119,.003),.131,.006)
        if not entry:
            for r in (.386,7.953):beam(lane,"linen",edge(a,r,.003),edge(b,r,.003),.114,.006)
            if i%32==3:
                pts=[(-1.66,-.106),(.527,-.106),(.439,-.506),
                     (1.764,0),(.439,.506),(.527,.106),(-1.66,.106)]
                for f in (-1,1):
                    p=edge(a,4.11+f*2.021,.006)
                    solid(lane,"linen",[p+pol(a,-y*f,0,x*f) for x,y in pts])
        if i%2==0:
            p=edge(a,-1.18,.003)
            q=edge(b,-1.18,.003)
            beam(trench,"drain",p,q,.216,.006)
            for j in range(22):
                h=p.lerp(q,(j+.5)/22)+Z*.003
                box(trench,"rain",h,(.018,.189,.006),a)
    # Flat crossings at the public gates with paired stop bars.
    for i in (-10,-3,3):
        for k in range(-5,6):
            a=i*BAY+.0096*k
            beam(lane,"linen",edge(a,.534,.005),edge(a,7.739,.005),.497,.008)
        for side in (-1,1):
            a=i*BAY+side*.077
            p=edge(a,4.247,.006)
            q=edge(a,4.127+side*3.428,.006)
            beam(lane,"linen",p,q,.425,.009)
            for j in range(14):
                x=(j-6.5)*.171
                for y in range(3):
                    c=pol(i*BAY+x/93,site_line(i*BAY)[0]-.561+.148*y,.009,side*3.254)
                    drum(lane,"bronze-fine",.033,-.009,.006,7,c)
    finish(walk,"arrival-paving",site)
    finish(drive,"arrival-drive",site)
    finish(trim,"curbs",site)
    finish(trench,"surface-drains",site)
    finish(lane,"striping",site)
    # Sculpted double-sided freestanding information pylons. Contents
    # are specific to this gallery, with no commercial show artwork.
    body=skin()
    screen=skin()
    drum(body,"stone",.841,0,.127,36,bevel=.028)
    box(body,"ink",(0,0,3.339),(1.46,.402,6.531),bevel=.076)
    for f in (-1,1):
        box(body,"marine",(0,-.207*f,3.824),(1.298,.036,5.236),bevel=.017)
        box(screen,"lapis",(0,-.23*f,3.828),(1.261,.029,5.189),bevel=.013)
        for x in (-.611,.611):
            box(screen,"azure",(x,-.249*f,3.843),(.014,.007,5.114))
        for z in (1.287,6.392):
            box(screen,"azure",(0,-.249*f,z),(1.221,.007,.014))
        for k,z,h,word in (("ice",5.734,.149,"SPHERE"),("ice",5.452,.089,"LAS_VEGAS"),
                        ("azure",3.034,.146,"ORBIT"),("ice",2.759,.079,"AN_IMMERSIVE"),
                        ("ice",2.594,.079,"EXPERIENCE"),("honey",1.546,.092,"MAIN_LEVEL"),
                        ("ice",.883,.096,"P_PARKING")):
            lettering(screen,k,word,pt(0,-.26*f,z),f*X,Z,h,.046)
        for j in range(21):
            r=.487*cos((j-10)*.116)
            p=pt(0,-.256*f,4.06+.49*sin((j-10)*.116))
            rod(screen,"plasma" if j%2 else "azure",p-X*r,p+X*r,.011,6)
        for j in range(4):
            p=pt(-.456+cos(j*2.858)*.036,-.253*f,2.294-.127*j)
            rod(screen,"indigo",p,p+(.864+.095*sin(5.037*j))*X,.017,6)
    for j,i in enumerate((-13.26,-11.648,-7.418,-4.787,-1.417,1.491,3.787,8.918)):
        a=i*BAY
        p=pol(a,80.472)
        if not j:
            one=finish(body,"wayfinding-totem",site,p,a)
            two=finish(screen,"pylon-poster",site,p,a)
        else:
            repeat(one,site,p,a)
            repeat(two,site,p,a)

# Assembly: furniture
def furniture(root):
    palette()
    group=node("forecourt-fitting",root)
    bar=skin()
    # Interlocking pedestrian barriers with flat removable feet.
    # Gap centres remain on the joint between successive door pairs.
    path=[pt(-1.081,0,.046),pt(-1.081,0,.956)]
    path.extend(pt(-.959-.122*cos(t),0,.956+.121*sin(t)) for t in circle(0,Q,12)[1:])
    path.extend(pt(.959+.122*sin(t),0,.956+.121*cos(t)) for t in circle(0,Q,12)[1:])
    path.append(pt(1.081,0,.046))
    tube(bar,"stainless",path,.019,10)
    rod(bar,"brushed",pt(-1.08,0,.206),pt(1.08,0,.206),.018,10)
    for i in range(16):
        x=(i-7.5)*.128
        rod(bar,"brushed",pt(x,0,.206),pt(x,0,1.077),.011,7)
    for d in (-1,1):
        p=pt(d*1.081,0,.021)
        box(bar,"bead",p,(.109,.561,.042),bevel=.012)
        drum(bar,"stainless",.033,.04,.126,12,p)
        for z in (.29,.837):
            p=pt(d*1.081,0,z)
            tube(bar,"silver",[p,p+X*d*.063,p+X*d*.063-Z*.061],.012,7)
    count=0
    for i in ENTRIES:
        for j in (-2.5,-1.5,1.5,2.5):
            a=i*BAY+j*1.917/72.509
            for r in (75.174,77.471,79.768):
                if i==4 and r>76.41 and j<0:continue
                p=pol(a,r)
                if not count:source=finish(bar,"queue-rail",group,p,a+Q)
                else:repeat(source,group,p,a+Q)
                count+=1
    # Bollards at the curb. Open the ends of the marked crossings.
    post=skin()
    turn(post,"brushed",[(.137,0),(.137,.054),(.116,.061),(.116,.115),
        (.106,.134),(.106,.979),(.104,.993),(.092,1.014),(.053,1.022),(0,1.024)],18)
    for z in (.078,.777,.878,.926):
        drum(post,"lintel",.109,z,z+.022,18)
    drum(post,"limed",.11,.799,.876,18)
    count=0
    for j in range(288):
        a=(j-144)*tau/288
        r=site_line(a)[0]-1.733
        if abs(a)>.819 and not -2.429<a<-1.213:continue
        if min(abs(a-i*BAY) for i in (-10,3,-3))<.061:continue
        p=pol(a,r)
        if not count:src=finish(post,"curb-bollard",group,p,a)
        else:repeat(src,group,p,a)
        count+=1
    # Traffic dividers and a few waste containers.
    base=skin()
    for x in (-1.093,1.093):
        contour=[pt(x,y,z) for y,z in
            ((-.317,0),(-.317,.102),(-.134,.471),(-.103,.736),(-.083,.804),
             (.083,.804),(.103,.736),(.134,.471),(.317,.102),(.317,0))]
        if x<0:left=contour
        else:right=contour
    loft(base,"soft-grey",[left[::-1],right[::-1]],smooth=False,caps=True)
    for d in (-1,1):
        box(base,"honey",(d*.879,-.117,.654),(.184,.041,.106),bevel=.008)
    for j in range(24):
        a=(-58+j)*.0418
        p=pol(a,site_line(a)[0]+8.816)
        if not j:src=finish(base,"concrete-barrier",group,p,a)
        else:repeat(src,group,p,a)
    bin_mesh=skin()
    drum(bin_mesh,"charcoal",.317,0,.929,24,bevel=.04)
    for j in range(29):
        a=tau*j/29
        box(bin_mesh,"bead",pol(a,.312,.469),(.051,.049,.838),a,.011)
    for h in (.06,.866,.939):
        ring(bin_mesh,"brushed",.334,h,.024,24,7)
    annulus(bin_mesh,"tinted",.218,.336,.913,.974,28)
    for j,i in enumerate((-11.47,-7.36,-4.538,-1.449,1.39,3.491)):
        a=i*BAY
        p=pol(a,77.872)
        if not j:src=finish(bin_mesh,"refuse",group,p,a)
        else:repeat(src,group,p,a)
    # Wayfinding pylons and high-mast lights are kept in separate meshes.
    mast=skin()
    drum(mast,"paving",.323,0,.36,24,bevel=.024)
    drum(mast,"bronze",.219,.36,.536,18)
    turn(mast,"steel-cast",[(.158,.516),(.087,8.52),(.069,8.546),(0,8.546)],16)
    box(mast,"bronze",(0,-.306,8.276),(.101,.619,.145),bevel=.021)
    box(mast,"tray",(0,-.769,8.311),(.522,.769,.129),bevel=.061)
    box(mast,"diffuser",(0,-.783,8.245),(.466,.645,.027),bevel=.009)
    for j in range(8):
        a=tau*j/8
        drum(mast,"silver",.026,.514,.589,6,pol(a,.193))
    for i in range(37):
        a=(i-18)*tau/37
        if .709<a<1.487:continue
        p=pol(a,site_line(a)[0]+9.946)
        if not i:src=finish(mast,"area-light",group,p,a+pi)
        else:repeat(src,group,p,a+pi)

# Assembly: xeriscape
def xeriscape(root):
    palette()
    beds=node("desert-gardens",root)
    # Narrow islands of rock mulch outside the public apron.
    # Alternate low rosettes and sparse spreading desert trees, leaving
    # the curb crossings, pedestrian channels and pier bases unobstructed.
    def seed(k):
        v=139.133*sin(k*1.779)+3521.329*cos(k*.1143)
        return v-floor(v)
    def bed(s,n):
        turn_profile=[]
        for z,r in ((0,1.729),(.114,1.729),(.167,1.696),(.167,1.493),(.117,1.493)):
            pts=[pt(3.859*d+r*sin(t)*d,-r*cos(t)*d,z)
                 for d in (1,-1) for t in circle(0,pi,21)]
            turn_profile.append(pts)
        loft(s,"paving",turn_profile,smooth=False)
        solid(s,"sandy",turn_profile[-1])
        for j in range(293):
            q=(j+1)*.489+n*87
            p=pt((seed(q)-.5)*9.471,(seed(q+1)-.5)*2.734,.108)
            size=.036+seed(q+11)**3*.099
            if hypot(max(abs(p.x)-3.859,0),p.y)>1.306:continue
            oval(s,("concrete","limed","stone","rain","sandy")[j%5],
                     p,(size*1.52,size,.568*size),6,3)
        for j in range(6):
            p=pt((seed(12+j+42*n)-.5)*7.551,(seed(9-j*1.337)-.5)*1.967,.341)
            size=.281+.286*seed(78+5*j)
            oval(s,("concrete","putty","limestone")[j%3],p,(1.298*size,size,size*.577),9,6)
    def rosette(s,p,n,w):
        for m in range(37):
            a=m*2.39996+n
            u=ort(a)
            v=pol(a)
            g=m/36
            r=(.159+.766*g**.586)*w
            h=(1.341-1.164*g)*w
            path=[]
            for b in (0,.254,.547,.83,1):
                c=p+v*r*(.067+.922*b**1.321)+Z*(h*b+r*sin(pi*b)*.19)
                t=w*(.066+.076*sin(b*pi))*(1-b**3.23)
                path.append([c-t*u,c+Z*t*.322,c+t*u])
            for t,mx in zip(path,path[1:]):
                for k in (0,1):
                    poly=[t[k],mx[k],mx[k+1],t[k+1]]
                    if (mx[k+1]-mx[k]).length<.0001:poly.pop(2)
                    solid(s,"foliage"+str((m+k+n)%4),poly,True)
    def oak(s,p,k):
        a=k*.639
        stem=[p+pol(a,.074*b*b,1.073*b) for b in (0,.51,1.18,1.671)]
        taper(s,"bark",stem,.137,.091,10)
        for i in range(8):
            y=i*2.39996+k
            m=seed(91+i*22+k)
            q=p+pol(y,.931+.481*m,2.782+.917*m)
            branch=stem[-1-i%2].lerp(q,.689)+pol(y,.147,-.188)
            taper(s,"bark",[stem[-1-i%2],branch,q],.066,.029,7)
            for j in range(5):
                c=q+pol(y+j*2.19,.936*seed(77.4*j+i+k),.417+.585*seed(9*i+j))
                taper(s,"bark",[branch.lerp(q,.77),c],.031,.009,6)
                v=.27+seed(j+k+i)*.408
                # Broken leaf clusters and individually folded outer leaves.
                for z in range(8):
                    p0=c+pol(z*2.33,.427*v,.178*v*cos(z*1.76))
                    oval(s,"foliage"+str((z+i+2)%4),p0,(v*.66,.57*v,.497*v),6,4)
                for l in range(53):
                    g=l*2.39996
                    f=1-2*(l+.5)/53
                    o=c+normal(g,asin(f))*v*1.084
                    n=pol(g,.109,.051)
                    b=ort(g)*.054
                    key="foliage"+str((i+j+l)%6)
                    solid(s,key,[o-n,o-b,o+.047*Z])
                    solid(s,key,[o+b,o-n,o+.047*Z])
                    solid(s,key,[o+n,o+b,o+.047*Z])
                    solid(s,key,[o-b,o+n,o+.047*Z])
    layouts=[(-15.081,0),(-13.61,1),(-12.18,0),(-6.581,2),(-5.484,1),
             (-.603,2),(.583,0),(8.636,1),(9.84,2),(11.07,1),(12.57,0),(13.643,2),(15.16,1)]
    for n in range(3):
        s=skin()
        low=skin()
        tree=skin()
        bed(s,n)
        for i in range(9):
            p=pt((i-4)*1.038,.687*(1 if i%2 else -1),.118)
            rosette(low,p,n*4+i,.385+.713*seed(i*2+7*n))
        if n>0:oak(tree,pt(1.615 if n==1 else -1.244,.174,.119),n*4)
        meshes=[]
        for i,k in layouts:
            if k!=n:continue
            a=i*BAY
            p=pol(a,site_line(a)[0]-6.352)
            if not meshes:
                meshes=[finish(s,"rock-bed",beds,p,a),finish(low,"rosettes",beds,p,a)]
                if n:meshes.append(finish(tree,"desert-tree",beds,p,a))
            else:
                for obj in meshes:repeat(obj,beds,p,a)

# Assembly: service_walks
def service_walks(root):
    palette()
    # Three representative service walks above the media plane. Set them
    # between adjacent rows of jacks and just below the dome trusses.
    access=node("media-access",root,display_layer="dome")
    for n,(r,z,pickets) in enumerate(((11.74,75.66,2),(28.56,69.98,4),(43.52,59.64,6))):
        s=skin()
        deck=skin()
        divisions=pickets*4
        width=1.432
        arc=(0,BAY)
        annulus(deck,"tray",r-.673,r+.673,z-.086,z,divisions,arc)
        for u in (-.5,.5):
            rr=r+u*width
            annulus(deck,"steel-cast",rr-.054,rr+.054,z-.197,z+.054,divisions,arc)
            annulus(deck,"wear",rr-.021,rr+.021,z+.008,z+.181,divisions,arc)
            for h in (.563,1.104):
                ring(deck,"grid",rr,z+h,.029,divisions,8,arc=arc)
        for k in range(pickets):
            a=BAY*k/pickets
            for u in (-.5,.5):
                rr=r+u*width
                rod(s,"tubes",pol(a,rr,z-.116),pol(a,rr,z+1.101),.032,8)
                if k:continue
                rr+=.339*u
                p=pol(a,rr,z-.277)
                top=roof(rr)
                beam(s,"grid",p,pol(a,rr,top-.184),.109,.145,ort(a))
                box(s,"steel-cast",pol(a,rr,top-.298),(.284,.384,.236),a)
                rod(s,"bead",p,p+Z*.746,.129,9)
                beam(s,"service",p+.265*Z,pol(a,r+.412*u,z-.391),.078,.085)
            for j in range(13):
                angle=a+BAY*j/(13*pickets)
                beam(deck,"service",pol(angle,r-.678,z+.005),pol(angle,r+.678,z+.005),.023,.015)
        for t in (-.301,-.199,.376):
            ring(deck,"service",r+t,z-.141,.043,divisions,7,arc=arc)
        girder(s,"tubes",pol(0,r-1.039,z-.314),pol(0,r+1.039,z-.314),.318,.277,.031)
        box(s,"tray",pol(0,r-.993,z+.447),(.414,.245,.693),bevel=.025)
        box(s,"signal",pol(0,r-.858,z+.739),(.124,.039,.033))
        box(s,"rain",pol(0,r+1.079,z+1.417),(.637,.414,.172),bevel=.03)
        box(s,"glow",pol(0,r+1.079,z+1.323),(.586,.37,.024),bevel=.007)
        radial_set(deck,"media-grating",access,32,az=BAY*.5)
        radial_set(s,"media-hanger",access,32,az=BAY*.5)
