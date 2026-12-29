"""Neuschwanstein, Bavarian Alps. Model dimensions in metres.

+X follows the eastward axis from the Palas towards the Torbau, -Y
faces the Pöllat gorge. Z=0 is the paving of the upper courtyard.
The survey plan has its north arrow rotated relative to these axes.
The west wing alone turns by 10.8 degrees where it meets the two
staircase towers. No plans, photographs or wall paintings are mapped
onto the model. The ornament, figures and material maps are studies.
"""

finishes.update({
    "foliage0":("24381d",.01,.85),"foliage1":("314d27",.01,.88),
    "foliage2":("466132",.01,.82),"foliage3":("537236",.01,.82),
    "foliage4":("6c8143",.01,.79),"foliage5":("788d4a",.01,.78),
    "schwangau":("e1dfd5",.023,.71),"sunlit":("ece8dc",.017,.682),
    "tufa":("cccabe",.035,.739),"shelf":("d9d2bd",.025,.68),
    "inside":("d7c9ad",.031,.612),"grey":("b8b6ad",.025,.735),
    "doorframe":("d8cfb9",.031,.593),"sand":("dec290",.016,.77),
    "honey":("cfab79",.027,.694),"quarry":("938e82",.012,.862),
    "crust":("716e61",.035,.789),"split":("afa999",.021,.816),
    "quartz":("b3afa4",.036,.763),"shale":("5c5851",.018,.793),
    "gorge":("77736c",.025,.82),"damp":("494c43",.017,.893),
    "lichen":("797c50",.03,.781),"gravel":("c5bfb2",.013,.728),
    "grout":("958b7b",.02,.819),"brick":("b15b4c",.021,.756),
    "brick2":("ba6251",.018,.709),"brick3":("ad5444",.022,.691),
    "clay":("c76c5b",.022,.718),"slate":("424856",.528,.431),
    "verdigris":("57665f",.511,.421),"tin":("585e66",.568,.417),
    "pitch":("272733",.348,.419),"fold":("4d5360",.524,.451),
    "spout":("6a7079",.534,.401),"wire":("413e39",.678,.349),
    "flue":("333234",.43,.583),"iron":("2d2b29",.497,.363),
    "bronze":("625338",.622,.416),"cast":("594833",.537,.427),
    "statue":("485853",.537,.393),"onyx":("252328",.119,.475),
    "pane":("27252a",.49,.167),"vault":("141215",.04,.793),
    "blue-pane":("35424d",.514,.233),"pewter":("a79c8a",.521,.419),
    "fruitwood":("8c4a25",.044,.517),"chestnut":("572c19",.023,.459),
    "oak":("9f6537",.018,.546),"pitchpine":("c28649",.028,.462),
    "burr":("74432a",.024,.53),"walnut":("452519",.012,.51),
    "ormolu":("ad7121",.738,.267),"gilt":("cd973c",.772,.302),
    "darkgold":("976027",.654,.369),"leaf":("e9bb55",.703,.238),
    "gesso":("e5d6b2",.018,.523),"ivory":("efe1c4",.026,.389),
    "carrara":("e9deca",.041,.267),"siena":("bc8a67",.023,.392),
    "porphyry":("723c34",.068,.231),"lapis":("244281",.054,.261),
    "velvet":("941e32",.015,.838),"rose":("ae4c47",.012,.678),
    "russet":("873b2c",.019,.579),"bavaria":("3a729d",.04,.394),
    "cobalt":("283c60",.035,.412),"vitreous":("417967",.051,.335),
    "malachite":("3d5d4d",.056,.259),"umber":("563823",.03,.567),
    "crimson":("80271a",.014,.641),"sea":("4b7779",.016,.54),
    "tessera":("c5b290",.06,.348),"pine":("293f31",.016,.759),
    "spruce":("466446",.013,.819),"fir":("64773c",.016,.853),
    "floor":("b47e4e",.084,.381),"plank":("bd8656",.082,.411),
    "parquet":("a36e42",.057,.306),"herring":("c49767",.091,.439),
    "minstrel":("b75239",.032,.601),"ochre":("c78942",.059,.49),
    "alpine":("719285",.016,.717),"forest":("23524a",.042,.77),
    "mist":("b4c1a0",.052,.62),"schwan":("f2e6cd",.076,.431),
    "starlight":("b7b1a2",.209,.457),"opal":("69acc7",.393,.174),
    "emerald":("165648",.438,.184),"ruby":("921827",.295,.191),
    "vault-blue":("285368",.083,.506),"crown":("bf9034",.596,.367),
    "carpet":("aa9878",.043,.288),"cartouche":("af9869",.027,.361),
    "moss":("686d40",.02,.851),"almond":("dfaa7e",.019,.635),
})

# Drawing registration. The scale bar spans 145.5 pixels in a 300 dpi
# extraction of the UNESCO nomination, p. 56. Values below are rounded
# after registering the two marked stair axes on pp. 58 and 62.
A=(-49.07,13.54)
B=(-42.34,-7.90)
SQ=(36.01,13.68)
K=(11.89,19.18)
GT=(63.18,.515)
GATE_R=16.945
BOWER=(.782,-13.424)
ORIEL=[(-2.21,-15.628),(-2.209,-19.089),(-.636,-20.662),(2.196,-20.662),(3.784,-19.074),(3.784,-18.366)]
SEAT=(-10.429,-15.672)
CANT=radians(-13.79)
W=(-67.01,-2.47)
BEND=radians(10.8)
LAT=2.40
NORTH=10.32
SOUTH=-5.52
END=-12.71
PIN=-12.90
AXIS=0.48
SINGER_START=-40.988
SINGER_END=-13.988
THRONE_X=7.112
H1=4.87
H2=9.93
H3=15.02
H4=20.28
EAVE=25.95
RIDGE=38.78
LOW=-7.93
BASE=22.
SIDES=(-1,1)
N=pi
E=pi/2
Z=0.
STAIR=65.
QUAD=45.

ROOM=-2.648
WIDTH=4.788
APSE=6.116
ALTAR=1.506

# Assembly helpers
def moved(p,u,v,a=0):
    c,b=cos(a),sin(a)
    return (p[0]+c*u-b*v,p[1]+b*u+c*v)

def west(u,v):
    return moved(W,u,v,BEND)

def place(s,lo,x,y,az=0,dz=0):
    c,b=cos(az),sin(az)
    for i in range(lo,len(s["v"])):
        u,v,z=s["v"][i]
        s["v"][i]=(x+c*u-b*v,y+b*u+c*v,z+dz)

def station(s,lo,p,r,narrow=False):
    # Fit an ornament drawn against a flat south plane to the drum.
    for i in range(lo,len(s["v"])):
        x,y,z=s["v"][i]
        a=p+x/r
        R=r-y
        s["v"][i]=(sin(a)*R,-cos(a)*R,z)

def poly(n,r,x=0,y=0,a=0):
    return [(x+r*sin(j*tau/n+a),y-r*cos(j*tau/n+a)) for j in range(n)]

def strip(s,k,x0,x1,y,z,h,d,b=0):
    box(s,k,((x0+x1)/2,y,z),(x1-x0,d,h),bevel=b)

def profile(s,k,x,y,outline,depth):
    # XZ outline in counterclockwise order, normal pointing to -Y.
    loft(s,k,[[(x+i,y+j,z) for i,z in outline] for j in (depth,0)],smooth=False,caps=True)

def string(s,x0,x1,y,z,span=.22,d=.235,k="sunlit"):
    strip(s,k,x0,x1,y-d*.37,z,span*.52,d*1.29,.013)
    strip(s,"shelf",x0+.011,x1-.011,y-d*.28,z-span*.433,span*.375,d*1.06,.019)
    strip(s,"tin",x0-.023,x1+.023,y-d*.492,z+span*.287,.036,d*1.41,.009)

def arch(s,k,x,y,z,ri,ro,depth,m=16,interior=False,stretch=1.):
    rows=[]
    for a in circle(0,pi,m):
        rows.append([(x+r*cos(a),y+j,z+stretch*r*sin(a)) for r,j in
            ((ri,0),(ro,0),(ro,depth),(ri,depth))])
    loft(s,k,rows,smooth=False,caps=True)

def arched(s,k,x,y,z,w,h,d,m=16,stretch=1.):
    r=w*.5
    sill=z+h-stretch*r
    pts=[(-r,z),(r,z)]+[(r*cos(a),sill+r*stretch*sin(a)) for a in circle(0,pi,m)]
    profile(s,k,x,y,pts,d)

def astragal(s,k,x,y,z,r,t,m=14,stretch=1.):
    tube(s,k,[(x+r*cos(a),y,z+r*stretch*sin(a)) for a in circle(0,pi,m)],t,7)

def spring(s,k,x,y,z,top,w,d,m=18,stretch=1.):
    # Stone spandrel cut on a semicircle. Open below the impost.
    r=w*.5
    for a,b in zip(circle(0,pi,m),circle(0,pi,m)[1:]):
        i,j=r*cos(a),r*cos(b)
        v,u=z+r*stretch*sin(a),z+r*stretch*sin(b)
        profile(s,k,x,y,[(j,u),(i,v),(i,top),(j,top)],d)

def pier(s,k,x,y,z,h,r,n=12,cap="sunlit",rich=False):
    sc=min(.67*h,3.48*r)
    turn(s,k,[(r*1.08,sc*.491),(r*1.03,.31*h),(r*.92,.725*h),(r*.907,h-sc*.604)],n,(x,y,z))
    turn(s,cap,[(1.59*r,0),(1.59*r,.17*sc),(1.29*r,.216*sc),(1.19*r,.343*sc),
                 (1.07*r,.378*sc),(1.07*r,.499*sc)],n,(x,y,z))
    turn(s,cap,[(.92*r,h-sc*.69),(1.14*r,h-.622*sc),(1.07*r,h-.554*sc),
                 (1.58*r,h-.23*sc),(1.61*r,h-.135*sc)],n,(x,y,z))
    box(s,cap,(x,y,z+h-.081*sc),(3.514*r,3.514*r,.177*sc),bevel=.028*r)
    if rich:
        for v,f in ((.342,1.27),(.53,1.11),(.597,1.14)):
            ring(s,cap,r*f,z+(v*sc if v<.51 else h-v*sc),r*.11,n,6,(x,y,0))
        for i in range(8):
            a=tau*i/8
            u,v,_=radial(a,1.26*r,0)
            oval(s,cap,(x+u,y+v,z+h-.365*sc),(.43*r,.425*r,.227*sc),7,5)


def lancet(s,x,y,z,w,h,lights=1,kind=1,k="schwangau",frame="sunlit",d=.49):
    # One common hood surrounds independent lights with limestone
    # shafts, inset timber frames, lead cames and an angled sill.
    k0=d*.77
    r=w/2
    curve_h=min(r,h*.47)
    under=h-curve_h
    crown=z+under
    if kind==-1:
        arched(s,k,x,y+.1,z,w,h,d-.1)
        arch(s,frame,x,y-.04,crown,r-.032,r+.072,.16)
        for f in SIDES:
            box(s,frame,(x+f*(r+.02),y+.042,z+under/2),(.105,.155,under))
        return
    if kind==0:
        arched(s,"vault",x,y+k0-.01,z,w,h,.089)
        arch(s,frame,x,y-.035,crown,r-.018,r+min(.183,r*.397),.139,14)
        for f in SIDES:
            box(s,frame,(x+f*(r+.041),y+.061,z+under/2),(.128,.178,under),bevel=.012)
            box(s,"fruitwood",(x+f*.89*r,y+k0-.035,z+under/2),(.038,.093,under))
        box(s,"doorframe",(x,y+.04,z-.048),(w+.186,.331,.096),bevel=.009)
        return
    jamb=min(.113,r*.154)
    if kind==3:
        arched(s,"tufa",x,y+.051,z,w,h,d-.09)
    else:
        arched(s,"tufa",x,y+.264,z,w,h,d-.29)
    arch(s,frame,x,y-.058,crown,r-.042,r+.135,.238,24,stretch=curve_h/r)
    if kind>=2:
        astragal(s,"shelf",x,y-.064,crown,r+.132,.039,23,curve_h/r)
        astragal(s,"sunlit",x,y-.055,crown,r-.046,.029,19,curve_h/r)
        for i in range(1,10):
            a=i*pi/10
            beam(s,"grey",(x+cos(a)*(r-.033),y-.062,crown+sin(a)*(curve_h-.033)),
                          (x+cos(a)*(r+.122),y-.062,crown+sin(a)*(curve_h+.122)),.011,.007)
    inner=len(s['v'])
    inside=w-2*jamb
    bite=min(.175,.067*w)
    width=(inside-(lights-1)*bite)/lights
    top=crown+min(.282*r,.212)
    if lights==1:top=crown
    if kind>=2 and lights>1:top=crown-.066
    if kind==3:top+=.11
    r1=width/2
    for t in range(lights):
        left=x-inside/2+t*(width+bite)
        X=left+width/2
        cap=z+under+curve_h-jamb if lights==1 else top+r1
        cap=min(cap,z+h-.067)
        bottom=z+.035
        head=cap-r1
        H=head-bottom
        g="pane" if kind<4 else "blue-pane"
        arched(s,g,X,y+.006,bottom,width,H+r1,.081,18)
        arch(s,"chestnut",X,y-.043,head,r1-.037,r1+.032,.093,16)
        arch(s,frame,X,y-.099,head,r1+.033,r1+.112,.193,16)
        box(s,"fruitwood",(X,y-.029,head-.051),(width,.057,.084))
        for side in SIDES:
            box(s,"chestnut",(X+side*(r1-.016),y-.01,bottom+H/2),(.063,.083,H))
        if width>.43:
            box(s,"iron",(X,y-.026,bottom+H/2),(.027,.027,H))
            for j in range(1,4):
                box(s,"wire",(X,y-.024,bottom+H*.245*j),(width-.058,.027,.014))
        if t:
            pier(s,"sunlit",left-bite/2,y-.079,bottom-.023,H+.07,bite*.451,12,"doorframe",kind>=2)
    place(s,inner,0,.139 if kind!=3 else .031)
    for f in SIDES:
        box(s,frame,(x+f*(r+jamb*.25),y+.051,z+under/2),(.164,.225,under),bevel=.009)
        if kind>=2:
            pier(s,"schwangau",x+f*(r-jamb*.62),y-.069,z+.017,head-z,.075,12,"sunlit",True)
            box(s,"shelf",(x+f*r,y-.064,head),(.423,.307,.134),bevel=.017)
    strip(s,"doorframe",x-r-.193,x+r+.193,y-.028,z-.057,.161,.473,.017)
    if kind>=2:
        strip(s,"shelf",x-r-.159,x+r+.159,y+.014,z-.172,.079,.352,.013)
        if lights>1:
            for j in range(lights-1):
                u=x+(j+1-lights/2)*(width+bite)
                zz=top+r1+.084
                if zz<z+h-.193 and abs(u)<.67*r:
                    spoke=min(.116,abs(z+h-.17-zz)*.41)
                    rod(s,"grey",(u,y-.021,zz),(u,y+.12,zz),spoke,16)
                    tube(s,"sunlit",[(u+cos(t)*spoke*1.12,y-.03,zz+sin(t)*spoke*1.12) for t in circle(0,tau,18)],.026,7)

def wall(s,x0,x1,y,lo,hi,windows=(),k="schwangau",d=.52,frame="sunlit"):
    # A plan cut is spanned by its own arch, two masonry piers and
    # reveals. Every band may have a different window rhythm.
    left=x0
    for x,z,w,h,m,t in sorted(windows):
        r=w/2
        e=x-r
        if e<left-.002 or x+r>x1+.002 or z<lo-.002 or z+h>hi+.002:
            raise ValueError(("Window outside wall",x0,x1,y,lo,hi,x,z,w,h))
        if e>left+.001:rect(s,k,left,y,lo,e,y+d,hi)
        if z>lo+.001:rect(s,k,e,y,lo,x+r,y+d,z)
        ch=min(r,h*.47)
        spring(s,k,x,y,z+h-ch,hi,w,d,16,ch/r)
        if m:
            lancet(s,x,y,z,w,h,m,t,k,frame,d)
        left=x+r
    if x1>left+.001:rect(s,k,left,y,lo,x1,y+d,hi)

def frieze(s,x0,x1,y,z,h,d=.255,n=0,k="sunlit",lobe=.372):
    n=n or max(1,round((x1-x0)/(.84*h)))
    w=(x1-x0)/n
    r=min(h*.726,w*.444)
    for i in range(n):
        x=x0+(i+.5)*w
        spring(s,k,x,y-d,z+.021,z+h,r*2,d+.023,8)
        box(s,k,(x-r-(w-2*r)/2,y-d*.493,z+.381*h),(w-2*r,d+.024,1.238*h))
        if lobe:
            box(s,"shelf",(x-w/2,y-d*.51,z-.212*h),(w*lobe,d*1.07,.173*h),bevel=.018)
    strip(s,k,x0,x1,y-d/2,z+h,.118,d+.106,.011)

def wall_head(s,x0,x1,y,z,h,k="tufa",count=None):
    # Open and closed merlons share a sloped weather cap.
    count=count or max(2,round((x1-x0)/(1.49*h)))
    pitch=(x1-x0)/count
    strip(s,k,x0,x1,y+.177,z+.23,.46,.385)
    for i in range(count):
        x=x0+(i+.5)*pitch
        strip(s,k,x-pitch*.285,x+pitch*.285,y+.193,z+.225+.5*h,h-.448,.402,.017)
        strip(s,"tin",x-pitch*.304,x+pitch*.304,y+.193,z+h,.057,.51,.012)
        strip(s,"tin",x-pitch*.5,x-pitch*.285,y+.171,z+.47,.045,.464,.007)
        strip(s,"tin",x+pitch*.285,x+pitch*.5,y+.171,z+.47,.045,.464,.007)

def anchor(s,x,y,z,w=.29):
    for a in (0,pi*.5):
        rod(s,"iron",(x-w*cos(a),y-.043,z-w*sin(a)),(x+w*cos(a),y-.043,z+w*sin(a)),.029,8)
        for b in (-1,1):
            u=x+b*w*cos(a)
            v=z+b*w*sin(a)
            tube(s,"iron",[(u+w*.192*cos(t),y-.05,v+w*.192*sin(t)) for t in circle(0,tau,12)],.021,6)
    rod(s,"iron",(x,y-.112,z),(x,y,z),w*.33,10)

def lampshaft(s,x,y,z,h,r,metal="gilt"):
    turn(s,metal,[(r*1.66,0),(r*1.66,h*.117),(r*1.11,h*.178),(r*.91,h*.74),
                  (r*1.36,h*.842),(r*1.92,h*.867),(r*1.39,h*.977),(0,h)],14,(x,y,z))


def tent(s,x0,x1,y0,y1,h,z,k="slate",hip=.5,ridge=None,spacing=.52,soffit=True):
    # Four planes terminated by folded end joints. Hip length can
    # be distinct at each end or zero for a gable roof.
    c=(y0+y1)/2 if ridge is None else ridge
    u,v=hip if isinstance(hip,tuple) else (hip,hip)
    a,b=x0+u,x1-v
    e=(a,c,z)
    f=(b,c,z)
    outer=[(x0,y0,h),(x1,y0,h),(x1,y1,h),(x0,y1,h)]
    top=[e,f,f,e]
    for i in range(4):
        j=(i+1)%4
        A=outer[i]
        B=outer[j]
        l=top[i]
        r=top[j]
        if (i==1 and v==0) or (i==3 and u==0):continue
        solid(s,k,(A,B,r,l) if r!=l else (A,B,r))
        count=max(2,round(hypot(B[0]-A[0],B[1]-A[1])/spacing))
        for step in range(count):
            t0=step/count
            p=(A[0]+(B[0]-A[0])*t0,A[1]+(B[1]-A[1])*t0,h)
            d=(l[0]+(r[0]-l[0])*t0,l[1]+(r[1]-l[1])*t0,z)
            bead(s,p,d,.028,"fold")
        beam(s,"tin",A,B,.132,.126)
        bead(s,A,l,.058,"tin")
    if b>a+.001:bead(s,e,f,.09,"tin")
    if soffit:box(s,"pitch",((x0+x1)/2,(y0+y1)/2,h-.087),(x1-x0,y1-y0,.129))

def bead(s,p,q,r,k="fold"):
    if abs(p[0]-q[0])+abs(p[1]-q[1])+abs(p[2]-q[2])>.002:
        rod(s,k,p,q,r,7)

def helm(s,x,y,r,h,z,n=12,k="slate",ogee=0,az=0):
    # Bell-cast eave and raised standing seams, no pole fan of quads.
    path=[(r*1.012,h-.058),(r*1.023,h),(r,h+.046*(z-h))]
    if ogee:
        path.extend([(r*(1-f)*(1-ogee*f*(1-f)),h+(z-h)*f) for f in (.13,.26,.39,.52,.68,.82,.948)])
    else:path.extend([(r*.91,h+.089*(z-h)),(.053,z)])
    path.append((.023,z+.018))
    lo=len(s["v"])
    turn(s,k,path,n,smooth=n>24)
    turn(s,"spout",[(0,h-.094),(r*1.012,h-.089),(r*1.031,h-.039),(r*1.031,h+.026)],n,smooth=n>24)
    for i in range(n):
        tube(s,"tin",[radial(i*tau/n,a,b) for a,b in path[1:]],.022 if r>1.1 else .014,6)
    place(s,lo,x,y,az)

def stone_gable(s,x,y,w,z,h,d,k="schwangau",steps=0,faceband="tufa"):
    rect(s,k,x-w/2,y,z-.112,x+w/2,y+d,z+.066)
    if steps:
        gap=w/(steps*2+1)
        lift=h/(steps+1)
        for t in range(steps+1):
            a=x-w/2+t*gap
            b=x+w/2-t*gap
            H=z+lift*t
            strip(s,k,a,b,y+d/2,H+lift/2,lift,d)
            for f in SIDES:
                u=(a+gap*.5) if f<0 else (b-gap*.5)
                if t==steps and f>0:continue
                strip(s,"tin",u-gap*.54,u+gap*.54,y+d/2,H+lift,.085,d+.205,.007)
                strip(s,faceband,u-gap*.51,u+gap*.51,y+.004,H+lift*.5,lift,.117)
    else:
        profile(s,k,x,y,[(-w/2,z),(w/2,z),(0,z+h)],d)
        for f in SIDES:
            beam(s,faceband,(x+f*(w/2+.061),y+d/2,z),(x,y+d/2,z+h+.042),d+.205,.338)
            beam(s,"tin",(x+f*(w/2+.135),y+d/2,z+.16),(x,y+d/2,z+h+.239),d+.275,.072)

def cubes(s,k,x0,x1,y,z,h,d,n,ratio=.55):
    gap=(x1-x0)/n
    for i in range(n):
        box(s,k,(x0+(i+.5)*gap,y,z),(gap*ratio,d,h),bevel=min(.009,h*.091))

def cone_merlons(s,r,z,h,n=18,k="sunlit",d=.36,ncap=True):
    a=tau/n
    for j in range(n):
        arc=(j*a-a*.244,j*a+a*.244)
        turn(s,k,[(r-d,z),(r,z),(r-.018,z+h),(r-d,z+h),(r-d,z)],4,arc=arc)
        for u,sign in zip(arc,(-1,1)):
            row=[radial(u,t,H) for t,H in ((r-d,z),(r,z),(r-.018,z+h),(r-d,z+h))]
            solid(s,k,row[:: -sign])
        if ncap:
            turn(s,"tin",[(r+.021,z+h-.035),(r+.021,z+h+.041),(r-d-.016,z+h+.047)],4,arc=arc)

def battlement(s,r,z,h,n,k="sunlit",d=.45):
    # Curved machicolations under a continuous projecting parapet.
    a=tau/n
    w=r*a
    for j in range(n):
        lo=len(s["v"])
        spring(s,k,0,0,z+h*.55,z+h,w*.359,d,12,min(1.19,h*.379/(w*.359)))
        for f in SIDES:
            profile(s,k,0,.002,
                [(f*x*w,z+t*h) for x,t in ((.359,.551),(.386,.223),(.418,.021),(.5,0),(.5,1),(.359,1))][::f],d)
        # The lower half of each radial fin sweeps inward, not
        # straight down, preserving the depth of its arched shadow.
        box(s,"shelf",(w*.5,.198,z+.071*h),(.232*w,d*.632,.156*h),bevel=.019)
        for q in range(lo,len(s["v"])):
            x,y,t=s["v"][q]
            factor=max(0.,1.-(t-z)/(.573*h))
            s["v"][q]=(x,y+.557*d*factor**1.52,t)
        station(s,lo,j*a,r)
    turn(s,k,[(r-d*1.4,z-.054),(r-d*.713,z-.021),(r-d*.708,z+.251*h),(r-d*.78,z+h),
              (r+.058,z+h),(r+.058,z+h+.112),(r-.63,z+h+.112)],n*5)

def timber(s,x,y,z,w,h,arch_top=True,panel="fruitwood",knocker=False):
    bh=h-w/2 if arch_top else h
    if arch_top:arched(s,"walnut",x,y+.029,z,w,h,.26,32)
    else:box(s,"walnut",(x,y+.13,z+h/2),(w,.251,h))
    n=max(6,round(w/.15))
    for j in range(n):
        u=w*((j+.5)/n-.5)
        r=w*.5
        cut=sqrt(max(0,r*r-(abs(u)+.429*w/n)**2)) if arch_top else 0
        box(s,panel,(x+u,y+.014,z+(bh+cut)/2),(.96*w/n,.067,bh+cut),bevel=.005)
    for t in (.14,.5,.852):
        zz=z+bh*t
        box(s,"iron",(x,y-.051,zz),(.96*w,.078,.082))
        for j in range(0,n,2):
            rod(s,"bronze",(x+((j+.5)/n-.5)*w,y-.079,zz),(x+((j+.5)/n-.5)*w,y-.132,zz),.026,8)
    if knocker:
        tube(s,"bronze",[(x+w*.27+.094*cos(a),y-.13,z+1.11+.094*sin(a)) for a in circle(0,tau,25)],.022,8)

def balcony_rail(s,x0,x1,y,z,h=1.,d=.094,k="wire"):
    strip(s,k,x0,x1,y,z+h,.057,d,.007)
    strip(s,k,x0,x1,y,z+.153,.041,d*.75)
    n=max(2,round((x1-x0)/.13))
    for i in range(n+1):
        x=x0+(x1-x0)*i/n
        p=.039 if i%8==0 or i==n else .019
        rod(s,k,(x,y,z+.136 if p<.03 else z),(x,y,z+h),p,7)


# Additional helpers for the two courtyard levels and the retaining walls.
def battered(s,x0,x1,y,z0,z1,depth,flare,k="tufa",side=0):
    loft(s,k,[[(x0-side,y-flare,z0),(x1+side,y-flare,z0),(x1+side,y+depth,z0),(x0-side,y+depth,z0)],
              [(x0,y,z1),(x1,y,z1),(x1,y+depth,z1),(x0,y+depth,z1)]],smooth=False,caps=True)

def blockface(s,x0,x1,y,z0,z1,rng,flare=0,course=.55,joint=.035,scale=1.,bricks=False):
    N=max(1,round((z1-z0)/course))
    colours=("brick","brick2","brick3","brick","clay") if bricks else (
        "quarry","split","quartz","grey","quarry","split","quarry","split")
    for j in range(N):
        z=z0+(j+.5)*(z1-z0)/N
        back=y-flare*(z1-z)/(z1-z0)
        m=x0
        width=scale*course*sample(rng,1.453,2.481)
        while m<x1-.035:
            d=width*(.49 if j%2 and m==x0 else sample(rng,.69,1.156))
            n=m+d
            if x1-n<scale*course*.574:n=x1
            k=colours[int(len(colours)*sample(rng))]
            reach=joint*sample(rng,.38,1.81)
            t=(z1-z0)/N-joint*sample(rng,.66,1.16)
            # Chipped corners on the dressed side, back edge embedded.
            w=n-m-joint
            g=min(t*.18,w*.136,sample(rng,.7,2.09)*joint)
            if w>.021:
                a=back+joint*2.58
                b=back-reach
                x=m+joint*.5
                loft(s,k,[[(x+v,b+u,z+q*t) for v,u in ((g,0),(w-.8*g,0),(w,g),(w,a-b),(0,a-b),(0,g))]
                          for q in (-.5,.5)],smooth=False,caps=True)
            m=n

def flight(s,x,y,a,w,run,base,ht,n,bal=True,k="grey"):
    # Draw up in +Y, turn the finished flight in plan.
    p=len(s["v"])
    d=run/n
    h=ht/n
    for j in range(n):
        z=base+(j+1)*h
        box(s,k,(0,(j+.5)*d,(base+z)/2-.152),(w,d+.0007,z-base+.304))
        box(s,"tufa",(0,j*d+.428*d,z-.027),(w+.032,d+.073,.057),bevel=.012)
    if bal:
        for sign in SIDES:
            u=sign*(w/2+.154)
            for j in range(n):
                box(s,"schwangau",(u,(j+.5)*d,base+.35+(j+1)*h/2),(.317,d+.0007,(j+1)*h+1.16))
            for j in range(max(1,n//3)):
                ax=run*j/(n//3)
                bx=run*(j+1)/(n//3)
                beam(s,"shelf",(u,ax,base+1.041+ht*ax/run),(u,bx,base+1.041+ht*bx/run),.403,.147)
            for Y,Z in ((0,base),(run,base+ht)):
                box(s,"sunlit",(u,Y,Z+.516),(.483,.459,1.251),bevel=.018)
                box(s,"shelf",(u,Y,Z+1.139),(.539,.521,.13),bevel=.019)
    place(s,p,x,y,a)

def pathcap(s,pts,z,h,w=.412,k="schwangau",posts=True):
    for (x,y),(u,v) in zip(pts,pts[1:]):
        n=max(1,round(hypot(x-u,y-v)/3.15))
        beam(s,k,(x,y,z+h*.48),(u,v,z+h*.48),w,h+.053)
        beam(s,"shelf",(x,y,z+h),(u,v,z+h),w+.12,.112)
        if posts:
            for i in range(n):
                X=x+(u-x)*i/n
                Y=y+(v-y)*i/n
                az=atan2(v-y,u-x)
                box(s,k,(X,Y,z+h*.52),(.516,w+.089,h*1.13),az,.014)
                box(s,"tufa",(X,Y,z+h*1.115),(.568,w+.146,.167),az,.021)
                for f in SIDES:
                    a,b=moved((X,Y),0,(w+.113)*f*.5,az)
                    box(s,"inside",(a,b,z+h*.744),(.226,.024,.089),az,.009)

def socle(s,x0,x1,y,lo,hi,delta=.5):
    battered(s,x0,x1,y,lo,hi,1.2,delta,"tufa",.031)
    strip(s,"sunlit",x0-.056,x1+.056,y-.022,hi-.136,.226,.312,.014)
    strip(s,"grey",x0-.029,x1+.029,y-.035,hi-.346,.14,.19,.012)

def statue_base(s,x,y,z,r):
    drum(s,"tufa",r,z,z+.125,16,(x,y,0),.018)
    turn(s,"shelf",[(r,.11),(r,.195),(.76*r,.274),(.68*r,.563),(.85*r,.681),(r,.7),(r,.772),(0,.772)],
         12,(x,y,z),smooth=False)

def cliff_line():
    return [(-71.,-13.2,-8.1),(-65.2,-15.2,-8.7),(-54.8,-11.2,-6.1),(-46.1,-11.32,-7.6),
        (-39.6,-11.47,-9.4),(-32.6,-8.3,-5.7),(-22.8,-9.6,-7.2),(-17.2,-9.3,-6.1),
        (-13.34,-18.56,-13.61),(-7.1,-19.06,-14.6),(-3.1,-20.3,-13.25),(4.4,-22.,-14.8),
        (7.21,-19.3,-4.6),(11.81,-20.1,-.42),(18.,-17.28,-.713),(26.45,-18.94,-.293),
        (30.73,-19.3,-1.21),(32.,-23.2,-5.6),(36.5,-25.8,-7.77),(42.84,-25.26,-8.7),
        (54.4,-25.1,-9.36),(60.62,-25.,-11.2),(66.61,-18.53,-13.19),(65.341,-11.6,-14.9),
        (76.5,-8.14,-17.9),(78.4,-3.,-18.04),(77.98,6.4,-17.22),(74.44,14.54,-16.72),
        (67.77,20.,-17.01),(55.2,23.77,-16.8),(45.66,24.83,-16.08),(28.4,21.4,-13.75),
        (22.67,19.99,-11.8),(18.03,19.67,-9.32),(15.02,24.9,-9.56),(9.78,23.93,-10.72),
        (-.4,25.2,-12.91),(-8.61,21.34,-10.26),(-17.,16.47,-5.4),(-25.32,18.96,-6.18),
        (-31.74,12.65,-3.1),(-38.23,13.4,-4.8),(-44.3,14.4,-7.31),(-47.8,19.62,-10.6),
        (-51.91,18.97,-10.83),(-55.61,13.2,-9.65),(-62.35,12.96,-9.9),(-71.94,10.21,-11.76),
        (-74.54,2.,-13.76),(-72.4,-4.5,-10.81),(-74.21,-8.02,-10.56)]


def wedge_arch(s,x,y,z,ri,ro,d,n=19,stretch=1.,tones=("sunlit","shelf","doorframe","tufa")):
    for i in range(n):
        rows=[]
        for t in circle((i+.013)*pi/n,(i+.987)*pi/n,3):
            rows.append([(x+r*cos(t),y+j,z+r*sin(t)*stretch) for r,j in
                          ((ri,.014),(ri+.014,0),(ro-.012,0),(ro,.014),(ro,d),(ri,d))])
        loft(s,tones[(i+i//3*5)%len(tones)],rows,smooth=False,caps=True)

def spike(s,x,y,z,t,r=.028,metal="iron",ball="bronze",crossbar=False):
    h=t-z
    rod(s,metal,(x,y,z-.13),(x,y,t-h*.21),r,12)
    turn(s,metal,[(2.1*r,.04*h),(2.1*r,.09*h),(1.2*r,.13*h),(1.2*r,h*.72),(r*1.8,h*.756),
                  (.93*r,.871*h),(.46*r,.934*h),(.008,h)],16,(x,y,z))
    oval(s,ball,(x,y,z+h*.238),(.088*h,.088*h,.106*h),20,12)
    ring(s,metal,h*.089,z+h*.236,r*.371,24,6,(x,y,0))
    if crossbar:
        H=z+.682*h
        rod(s,metal,(x-h*.213,y,H),(x+h*.213,y,H),r*.837,9)
        for f in SIDES:
            oval(s,ball,(x+f*h*.213,y,H),(r*1.442,)*3,10,6)

def arrow(s,x,y,z,w,h,border="shelf",bars=True):
    box(s,"vault",(x,y-.009,z+h/2),(w+.022,.064,h+.024))
    for f in SIDES:
        box(s,border,(x+f*(w/2+.056),y-.043,z+h/2),(.126,.227,h+.013),bevel=.008)
        box(s,border,(x,y-.052,z+h/2+f*(h/2+.065)),(w+.333,.241,.161),bevel=.013)
        box(s,"fruitwood",(x+f*(w/2-.027),y-.053,z+h/2),(.052,.061,h))
    if bars:
        for j in range(1,4):
            box(s,"iron",(x,y-.069,z+h*j/4),(w,.043,.034))
        box(s,"wire",(x,y-.073,z+h/2),(.037,.051,h))

def cap_band(s,k,r,h,width=.137,thick=.108,n=48):
    turn(s,k,[(r-width,h-thick*.55),(r-.044,h-thick*.37),(r,h-thick*.11),
              (r,h+thick*.433),(r-.016,h+thick*.557),(r-width,h+thick*.557)],n)

def console(s,x,y,z,d,w,h,k="shelf"):
    # Broad scrolled corbel under the balconies and canted bays.
    p=len(s["v"])
    path=[(-.023,.016),(-.127,.034),(-.149,.082),(-.149,.138),
          (-.269,.164),(-.275,.264),(-.261,.388),(-.472,.389),
          (-.544,.482),(-.559,.582),(-.567,.622),(-.763,.633),
          (-.83,.702),(-.839,.804),(-.913,.813),(-.978,.864),
          (-.959,.926),(-1.,.955),(-1.,1.001),(.055,1.001),(.092,0.)]
    profile(s,k,0,0,[(u*d,v*h) for u,v in path[::-1]],w)
    for t,r,f in ((.312,.113,.162),(.524,.101,.427),(.799,.113,.717)):
        R=min(r*d,r*h)
        rod(s,k,(-t*d,-.016,f*h),(-t*d,w+.016,f*h),R,17)
        for v in (-.028,w+.028):
            tube(s,"sunlit",[(-t*d+.677*R*cos(a),v,f*h+.677*R*sin(a)) for a in circle(0,tau,14)],R*.154,6)
    place(s,p,x+w/2,y,E,z-h)

def parapet(s,x0,x1,y,z,h=.883,n=11):
    strip(s,"shelf",x0,x1,y+.163,z+h/2,h,.327,.017)
    strip(s,"tufa",x0+.03,x1-.021,y-.009,z+h*.55,h*.673,.039)
    strip(s,"sunlit",x0-.036,x1+.036,y+.099,z+h,.129,.556,.012)
    strip(s,"doorframe",x0-.058,x1+.058,y+.099,z+.117,.162,.489,.019)
    frieze(s,x0+.068,x1-.068,y-.014,z+.496*h,.393*h,.069,n,"sunlit",0)
    for i in range(n//4+1):
        x=x0+.094+(x1-x0-.188)*i/(n//4)
        strip(s,"schwangau",x-.093,x+.093,y+.081,z+.467*h,.833*h,.307,.013)

def towerhead(s,x,y,z,w,d=.703):
    strip(s,"tufa",x-w/2,x+w/2,y,z+.118,.569,d,.034)
    rod(s,"shelf",(x,y-d/2,z+.394),(x,y+d/2,z+.394),w*.495,21)
    strip(s,"sunlit",x-w*.567,x+w*.567,y,z+.023,.119,d+.132,.011)

def casing(s,x,y,z,w,h,porch=False):
    r=w/2
    t=z+h-r
    k="sunlit" if porch else "shelf"
    wedge_arch(s,x,y-.104,t,r-.013,r+.372,.274,19)
    arch(s,k,x,y-.212,t,r-.077,r+.069,.24,27)
    for i in range(2):
        astragal(s,k,x,y-.213+i*.139,t,r+.066+i*.239,.046,29)
    for f in SIDES:
        pier(s,"doorframe",x+f*(r+.074),y-.115,z,t-z,.154,18,"sunlit",True)
        strip(s,k,x+f*r-.353,x+f*r+.334,y-.113,t,.144,.548,.011)
        if porch:
            pier(s,"sunlit",x+f*(r+.381),y-.119,z,t-z,.119,14,"shelf",True)

def arched_shaft(s,x,y,z,w,h,lights=2,frame="sunlit",sill=True,recess=.192,
                  background="vault",inset="tufa",shelf="doorframe",rich=True):
    # Romanesque openwork group in a shallow tympanum. Neither
    # the capital nor the treatment of the tympanum is baked in.
    r=w*.5
    ch=min(.471*h,r)
    centre=z+h-ch
    arched(s,inset,x,y+recess+.242,z,w,h,.117,25,stretch=ch/r)
    wedge_arch(s,x,y-.039,centre,r-.006,r+.273,.194,19,ch/r)
    arch(s,frame,x,y-.048,centre,r-.041,r+.056,.241,25,stretch=ch/r)
    if rich:astragal(s,shelf,x,y-.061,centre,r+.197,.026,31,ch/r)
    pillar=min(.157,w*.079)
    span=(w-.067)/lights
    t=min(h-r+.297*r,h-.509*span-.132)
    for j in range(lights):
        u=x+(j+.5-lights/2)*span
        rr=(span-1.308*pillar)/2
        arch(s,shelf,u,y+recess-.06,z+t,rr,rr+.159,.22,18)
        astragal(s,"sunlit",u,y+recess-.088,z+t,rr+.041,.031,17)
        arched(s,background,u,y+recess+.087,z,2*rr+.057,t+rr,.145)
        if background!="vault":
            for f in SIDES:
                box(s,"chestnut",(u+f*(rr-.012),y+recess+.048,z+t*.5),(.056,.099,t))
            box(s,"walnut",(u,y+recess+.039,z+t-.061),(2*rr,.111,.099))
            for i in range(1,4):
                box(s,"wire",(u,y+recess+.071,z+t*i/4),(2*rr,.062,.019))
    for i in range(lights+1):
        u=x+(i-lights/2)*span
        pier(s,"schwangau",u,y+recess-.128,z-.03,t+.042,pillar,16,frame,rich)
    if sill:
        strip(s,"tin",x-r-.113,x+r+.113,y+.076,z-.024,.083,.524,.012)
        strip(s,shelf,x-r-.129,x+r+.129,y+.057,z-.133,.169,.435,.026)

def open_rail(s,x0,x1,y,z,n,h=.997,group=3):
    strip(s,"shelf",x0,x1,y+.157,z+.092,.182,.432,.012)
    strip(s,"sunlit",x0-.038,x1+.038,y+.148,z+h,.164,.507,.015)
    w=(x1-x0)/n
    for i in range(n):
        x=x0+w*(i+.5)
        a=z+h-w*.512-.12
        spring(s,"shelf",x,y,a,z+h-.039,.732*w,.284,11)
        for f in SIDES:
            x1=x+f*(w*.419)
            box(s,"shelf",(x1,y+.131,z+.496*h),(.174*w,.296,.732*h))
        if i%group==0 or i==n-1:
            u=x-w/2 if i%group==0 else x+w/2
            strip(s,"shelf",u-.086,u+.086,y+.121,z+.461*h,h,.43,.016)

def overhang(s,x0,x1,y,z,n,balcony=True):
    # The cliff-side wall walk has a series of stone consoles below it.
    w=(x1-x0)/n
    for i in range(n):
        console(s,x0+(i+.5)*w,y+.091,z-.23,1.391,.327,.877,"tufa")
    strip(s,"shelf",x0,x1,y-.529,z-.133,.302,1.553,.026)
    if balcony:parapet(s,x0,x1,y-1.212,z,.937,n*3)

def paired_came(s,x,y,z,w,h):
    for f in SIDES:
        u=x+f*w*.25
        lancet(s,u,y,z,.342*w,h,1,1,"tufa","sunlit")
        for j in range(8):
            box(s,"wire",(u,y+.024,z+.169+j*(h-.435)/8),(.308*w,.045,.018))
        for j in (-1,0,1):
            box(s,"iron",(u+j*w*.081,y+.037,z+.46*h),(.022,.063,h*.861))

def trace(s,k,pts,d,w=.019,steps=4):
    lines=curve([(x,d,z) for x,z in pts],steps)
    tube(s,k,lines,w,6)

def fresco(s,k,d,pts):
    # No image plane, separate colour shapes on the wall.
    area=sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(pts,pts[1:]+pts[:1]))
    solid(s,k,[(x,d,z) for x,z in pts[::1 if area>0 else -1]])

def medallion(s,x,z,d,r,edge="gilt",fill="darkgold"):
    rod(s,fill,(x,d+.022,z),(x,d,z),r,28)
    tube(s,edge,[(x+r*cos(a),d-.011,z+r*sin(a)) for a in circle(0,tau,28)],r*.076,7)

def panel_figure(s,X,D,H,h,k="velvet",wing=0,staff=0,robe="bavaria",halo=True):
    # A gestural figure in a robe, with shaded drapery, sleeves,
    # gilded hem, hair and nimbus. For ornament only.
    j=len(s["v"])
    if halo:medallion(s,0,.915,.016,.119,"leaf","ormolu")
    if wing:
        for f in SIDES:
            for i in range(9):
                x=f*(.393-.018*i)
                z=.972-.046*i
                fresco(s,("leaf","gesso","siena","tessera")[i%4],.014-.001*i,
                    [(f*.063,.536),(f*.158,.756-i*.023),(x,z),(x*.836,z-.117),(f*.104,.451)])
                trace(s,"umber",[(x,z),(.71*x,z-.091),(.113*f,.532)],.013-.001*i,.004)
    fresco(s,k,0,[(-.087,.849),(-.151,.779),(-.143,.549),(-.108,.429),(-.214,.077),
                  (-.259,.04),(-.175,.026),(.031,.049),(.203,.006),(.245,.037),
                  (.157,.151),(.127,.513),(.166,.773),(.063,.856)])
    fresco(s,robe,-.007,[(-.072,.819),(.069,.832),(.109,.492),(.079,.264),(.106,.096),
           (.029,.047),(-.085,.071),(-.116,.297),(-.118,.533)])
    for i in (-1,0,1):
        trace(s,"tessera" if i==0 else "umber",[(.064*i,.653),(.068*i-.03,.383),
                (.071*i,.239),(.061*i+.016,.092)],-.014,.007)
    for f in SIDES:
        x=.117*f
        trace(s,"leaf",[(x,.78),(x*.941,.62),(x*.83,.522),(.169*f,.067),(.219*f,.045)],-.02,.007)
        a=f*(.302 if f==staff else .223)
        z=.704 if f==staff else .561
        trace(s,k,[(x,.764),(f*.168,.653),(a,z)],-.029,.046)
        trace(s,"darkgold",[(x,.75),(f*.168,.633),(a,z-.025)],-.074,.007)
        oval(s,"almond",(a,-.044,z+.026),(.029,.02,.04),9,6)
        if staff==f:
            trace(s,"ormolu",[(a,.127),(a,1.038)],-.079,.008)
            medallion(s,a,1.048,-.082,.022)
    oval(s,"umber",(0,-.052,.892),(.074,.031,.092),15,8)
    oval(s,"almond",(-.011,-.073,.903),(.049,.027,.059),13,8)
    for sign in SIDES:
        for n in range(6):
            t=.08+n*.119
            x=sign*(.107+.067*(1.-t)**3)
            trace(s,"darkgold",[(x,t),(x-.03*sign,t+.03),
                     (x-.034*sign,t+.078)],-.038,.004,3)
        trace(s,"umber",[(-.017+sign*.012,.924),(-.016+sign*.028,.929),
                          (-.017+sign*.04,.922)],-.101,.003)
        trace(s,"siena",[(-.017+sign*.013,.889),(-.016+sign*.041,.912)],-.094,.004)
    trace(s,"walnut",[(-.066,.918),(-.048,.96),(-.009,.957),(.043,.937),(.057,.884)],-.097,.008)
    for f in SIDES:
        oval(s,"walnut",(-.013+f*.02,-.101,.908),(.007,.004,.004),7,4)
    trace(s,"russet",[(-.019,.88),(.003,.879)],-.1,.004)
    for i in range(j,len(s["v"])):
        x,y,z=s["v"][i]
        s["v"][i]=(X+x*h,D+y*min(.519,h),H+z*h)

def dorm(s,x,y,z,width,depth,h,az=0,rich=True,k="oak",roundel=False):
    # Tiny casement projects through its own folded hood.
    p=len(s["v"])
    r=width*.5
    k0="pitchpine" if k=="oak" else "pewter"
    rect(s,"pitch",-r,.051,z,r,depth,z+h)
    stone_gable(s,0,.023,width,z+h,r*1.184,depth,k,0,k)
    arched(s,"pane",0,-.076,z+.044,width*.753,h+.073,.127,17)
    if roundel:
        rod(s,"vault",(0,-.151,z+h*.613),(0,-.008,z+h*.613),r*.697,24)
        medallion(s,0,z+h*.611,-.16,r*.591,"wire","blue-pane")
    arch(s,k0,0,-.086,z+h+.065-r*.747,r*.744,r*.912,.128,19)
    for f in SIDES:
        strip(s,k,f*r*.858-r*.114,f*r*.858+r*.114,-.041,z+.51*h,h+.081,.173,.017)
        beam(s,k,(0,-.114,z+h+r*1.24),(f*(r+.119),-.114,z+h-.111),.167,.147)
        beam(s,k0,(0,-.207,z+h+r*1.274),(f*(r+.137),-.207,z+h-.078),.051,.061)
        solid(s,"slate",[(f*(r+.137),-.243,z+h-.061),(f*(r+.137),depth,z+h-.061),
             (0,depth,z+h+r*1.298),(0,-.243,z+h+r*1.298)][::f])
    strip(s,k0,-r*1.114,r*1.114,-.056,z+.01,.128,.299,.013)
    if rich:
        for f in SIDES:
            for i in range(-2,4):
                keep=[]
                for j in range(35):
                    u=(j/17-1)*r*.712
                    d=h*.5+i*.223+f*u*1.001
                    top=h+.04-.73*r+sqrt(max(0.,(.73*r)**2-u*u))
                    if .089<d<top:keep.append((u,-.112,z+d))
                if len(keep)>1:bead(s,keep[0],keep[-1],.017,"pewter")
    place(s,p,x,y,az)

def garland(s,r,z,number=12,k="shelf"):
    for i in range(number):
        p=len(s["v"])
        arc=tau*r/number
        w=arc*.521
        profile(s,k,0,0,[(-w*.5,z),(w*.5,z),(w*.5,z+.774),(0,z+1.024),(-w*.5,z+.774)],.416)
        profile(s,"grey",0,-.032,[(-w*.466,z+.629),(w*.466,z+.629),(w*.466,z+.776),
                                     (0,z+1.036),(-w*.466,z+.776)],.481)
        station(s,p,i*tau/number,r)

def drum_lights(s,r,lo,hi,n,z,w,h,k="tufa",az=0):
    # Curved reveal cut to the glass. The backing stair cylinder is
    # recessed so nothing occludes the casements or the ring stones.
    step=tau*r/n
    for i in range(n):
        p=len(s["v"])
        wall(s,-w/2,w/2,0,lo,hi,[(0,z,w,h,1,1)],k,.472,"shelf")
        station(s,p,az+tau*i/n,r)
        a=az+tau*i/n+w/2/r
        b=az+tau*(i+1)/n-w/2/r
        turn(s,k,[(r-.475,lo),(r,lo),(r,hi),(r-.475,hi)],8,arc=(a,b))
    drum(s,"inside",r-.429,lo,hi,max(42,n*8))

def gilt_border(s,x,y,z,w,h,k="gilt",a=.042):
    for f in SIDES:
        strip(s,k,x-w/2-.5*a,x+w/2+.5*a,y,z+.5*h*f,a,a*.86,.009)
        strip(s,k,x+.5*w*f-.5*a,x+.5*w*f+.5*a,y,z,a+h,a*.83,.008)

def florets(s,x,y,z,r,k="ormolu",back="malachite",n=8,points=8):
    if back:
        rod(s,back,(x,y+.017,z),(x,y,z),r*1.123,points*2)
    q=[]
    for i in range(n*2):
        u=i*pi/n
        R=r if i%2==0 else r*.349
        q.append((x+R*cos(u),z+R*sin(u)))
    fresco(s,k,y-.011,q)
    rod(s,"leaf",(x,y-.008,z),(x,y-.033,z),r*.209,8)

def diamonds(s,x0,x1,y,z,h,n=8,k="gilt",alt="russet",thick=.007):
    w=(x1-x0)/n
    for i in range(n):
        x=x0+w*(i+.5)
        q=[(x-.476*w,z),(x,z-.471*h),(x+.476*w,z),(x,z+.471*h)]
        fresco(s,k,y,q)
        t=.668 if i%2 else .684
        fresco(s,alt,y-.004,[(x+(u-x)*t,z+(v-z)*t) for u,v in q])
        if thick:
            for j in range(4):
                u,v=q[j]
                a,b=q[(j+1)%4]
                bead(s,(u,y-.007,v),(a,y-.007,b),thick,"darkgold")

def band(s,x0,x1,y,z,h=.197,n=0,k="malachite",detail=True):
    strip(s,k,x0,x1,y+.014,z,h,.057)
    n=n or max(1,round((x1-x0)/(.89*h)))
    for f in SIDES:
        strip(s,"leaf",x0,x1,y-.033,z+f*.507*h,.124*h,.067,.004)
    w=(x1-x0)/n
    for i in range(n):
        x=x0+w*(i+.5)
        if i%2 or not detail:
            fresco(s,"gilt",y-.022,[(x-w*.392,z),(x,z-.387*h),(x+w*.392,z),(x,z+.387*h)])
            fresco(s,"velvet",y-.029,[(x-w*.177,z),(x,z-.211*h),(x+w*.177,z),(x,z+.211*h)])
        else:florets(s,x,y-.021,z,h*.392,"leaf",None,6)

def capitals(s,x,y,z,r,n=12,trim="gilt"):
    turn(s,trim,[(r*.887,-2.31*r),(1.208*r,-2.202*r),(1.273*r,-2.007*r),(1.147*r,-1.872*r),
                (1.311*r,-1.011*r),(1.831*r,-.614*r),(1.881*r,-.384*r),(0,-.398*r)],n*2,(x,y,z))
    for j in range(n):
        a=tau*j/n
        q=len(s["v"])
        peak=-.54 if j%2 else -.796
        path=[]
        for t,u,v in ((-.001,1.083,.066),(.349,1.291,.216),(.66,1.419,.299),
                       (.847,1.78,.197),(1.,2.027,.037)):
            Z=(-1.904*(1.-t)+peak*t)*r
            path.append([(r*v*ds,-r*(u+k),Z) for ds,k in ((-1,.01),(0,.178),(1,.01),(0,-.072))])
        loft(s,"leaf" if j%2 else trim,path,smooth=True,caps=True)
        oval(s,trim,(0,-1.911*r,-.609*r),(.281*r,.21*r,.28*r),8,5)
        place(s,q,x,y,a,z)
    box(s,trim,(x,y,z-.199*r),(3.991*r,3.991*r,.403*r),bevel=.069*r)

def marble_pier(s,x,y,z,h,r,k="porphyry",cap="gilt",out="siena",n=24):
    box(s,out,(x,y,z+.482*r),(3.741*r,3.741*r,.955*r),bevel=.053*r)
    turn(s,out,[(1.883*r,.882*r),(1.844*r,1.117*r),(1.387*r,1.963*r),(1.462*r,2.091*r),
                (1.464*r,2.35*r),(1.091*r,2.442*r)],n,(x,y,z))
    turn(s,k,[(0,2.212*r),(r*1.069,2.218*r),(r*1.069,2.839*r),(r*1.024,h*.444),
              (.942*r,h*.794),(.915*r,h-2.082*r),(0,h-2.082*r)],n,(x,y,z))
    for t,a in ((1.292,1.621),(2.336,1.321),(2.63,1.123),(-2.329,1.08),(-2.504,1.028)):
        ring(s,cap,r*a,z+t*r+(h if t<0 else 0),.106*r if a<1.22 else .153*r,n,7,(x,y,0))
    capitals(s,x,y,z+h,r,12,cap)

def jewelled_arch(s,x,y,z,r,bandwidth,depth,n=14,k="tessera",field="malachite"):
    arch(s,k,x,y,z,r,r+bandwidth,depth,n*2)
    for t,u in ((r,.123),(r+.097*bandwidth,.061),(r+.928*bandwidth,.071),(r+bandwidth,.093)):
        astragal(s,"gilt",x,y-.003,z,t,u*bandwidth,n*3)
    for i in range(n):
        a=(i+.5)*pi/n
        cx=x+(r+.494*bandwidth)*cos(a)
        cz=z+(r+.494*bandwidth)*sin(a)
        florets(s,cx,y-.014,cz,.337*bandwidth,"leaf" if i%2 else "gesso",field,6)

def guilloche(s,x,y,z,w,h,n=4,k="leaf",field="crimson",accent="gilt"):
    strip(s,field,x-w/2,x+w/2,y+.027,z,h,.062)
    gilt_border(s,x,y-.013,z,w,h,k,.033)
    dx=w/n
    # Two intertwined sinusoids with elliptical centres.
    for f in SIDES:
        tube(s,k,[(x-w/2+t*w,y-.017,z+f*.357*h*sin(t*pi*n)) for t in
                   [j/(n*10) for j in range(n*10+1)]],.017,6)
    for i in range(n):
        florets(s,x-w/2+(i+.5)*dx,y-.028,z,min(h,dx)*.237,accent,None,7)


def taper_socket(s,x,y,z,h,scale=1.,broad=False):
    # Drip cup, sleeve, wax and light are separate solids.
    q=scale
    b=.049*q
    turn(s,"gilt",[(.493*b,-.017*q),(.583*b,.012*q),(b,.031*q),(1.054*b,.057*q),
         (.603*b,.049*q),(.59*b,.098*q),(.486*b,.107*q),(.284*b,.106*q)],12,(x,y,z))
    rod(s,"candle",(x,y,z+.09*q),(x,y,z+h),.018*q,9)
    if broad:ring(s,"ormolu",.0247*q,z+.103*q,.0056*q,13,5,(x,y,0))
    turn(s,"lit-flame",[(.001,-.003*q),(.019*q,.017*q),(.016*q,.042*q),(0,.093*q)],
         9,(x,y,z+h))

def necklace(s,a,r0,z0,r1,z1,links,k="leaf",width=.008):
    p0=Vector(radial(a,r0,z0))
    p1=Vector(radial(a,r1,z1))
    step=(p1-p0)/links
    length=step.length
    u=Vector(radial(a,0,0,1))
    v=u.cross(step).normalized()
    for j in range(links):
        p=p0+step*(j+.5)
        off=(u if j%2 else v)*length*.298
        tube(s,k,[tuple(p+step*(.672*sin(t))+off*cos(t)) for t in circle(0,tau,9)],width,5,False)

def gold_arc(s,az,R,r,lo,hi,z,n=9,lights=True):
    # Hinged crown made from three narrow rails, open scrolls,
    # individual cabochons, spires and suspended drops.
    ii=len(s["v"])
    for height,w,k in ((.016,.023,"gilt"),(.059,.012,"leaf"),(.199,.023,"ormolu"),
                       (.239,.011,"leaf"),(.379,.022,"gilt")):
        ring(s,k,r,z+height,w,n*6,7,(0,-R,0),(lo,hi))
    for t in range(n):
        a=lo+(hi-lo)*t/n
        x,y,h=radial(a,r,z)
        y-=R
        rod(s,"leaf",(x,y,z-.031),(x,y,z+.391),.016,8)
        if lights:taper_socket(s,x,y,z+.381,.424-(t%3)*.038)
        if t%2:
            oval(s,"gilt",(x,y,z-.073),(.044,.044,.082),9,6)
            oval(s,"leaf",(x,y,z-.174),(.017,.017,.026),7,5)
        s0=len(s["v"])
        a0=a+.5*(hi-lo)/n
        w=.416*(hi-lo)*r/n
        u,v,h=radial(a0,r,z)
        oval(s,("lapis","ruby","emerald","lapis")[t%4],(0,0,.127),(.753*w,.032,.061),9,6)
        tube(s,"gilt",[(w*cos(g),-.014,.123+.067*sin(g)) for g in circle(0,tau,13)],.013,6,False)
        profile(s,"leaf",0,-.024,[(0,.223),(w,.292),(0,.357),(-w,.292)],.043)
        for f in SIDES:
            tube(s,"leaf",[(w*f*sin(g),.005,.292+cos(g)*.09) for g in circle(0,pi,7)],.011,6)
        place(s,s0,u,v-R,a0,z)
    place(s,ii,0,0,az)

# Each drawing in the following three functions lies in the XY plane.
# Relief height is kept to millimetres, no texture or historical image.
def stone_inlay(s,k,pts,z):
    A=sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(pts,pts[1:]+pts[:1]))
    solid(s,k,[(x,y,z) for x,y in pts[::1 if A>0 else -1]])

def marble_line(s,k,pts,z,w=.012):
    ribbon(s,k,[(x,y,z) for x,y in pts],w,z,.001)

def palm_spray(s,x,y,r,h,a,n=8,k="fir"):
    u=len(s["v"])
    marble_line(s,"umber",[(0,0),(-.012,h*.286),(.017,h*.593),(.002,h*.921)],.012,.022)
    for sign in SIDES:
        for j in range(n):
            v=(j+.79)/n
            Y=h*(.079+.693*v)
            X=sign*r*(.37+.611*sin(v*pi))
            d=h*(.19+.061*v)
            stone_inlay(s,k if j%2 else "spruce",[(0,Y),(X*.15,Y+.48*d),(X*.417,Y+.716*d),
                         (X,Y+d),(X*.487,Y+d*.307),(X*.17,Y+.132*d)],.013)
            marble_line(s,"malachite",[(0,Y),(X*.32,Y+.383*d),(X*.932,Y+.945*d)],.014,.008)
            if j%2:
                stone_inlay(s,"ochre",poly(8,.031,X*.413,Y+d*.18),.015)
    stone_inlay(s,"leaf",[(0,h*1.033),(-.048,.893*h),(0,.827*h),(.048,.893*h)],.014)
    place(s,u,x,y,a)

def medallion_animal(s,variant):
    # Species silhouettes follow the layout of Hofmann's circular carpet.
    # A bird, horse, lion, antelope, elephant, leopard, hound and stag.
    k=("alpine","siena","ochre","siena","grey","ochre","siena","burr")[variant]
    long=variant in (1,3,7)
    if variant==0:
        stone_inlay(s,"forest",[(.19,.189),(.066,.334),(-.092,.348),(-.21,.251),(-.431,.049),
            (-.377,.004),(-.103,.144),(.02,.082),(.203,.083)],.012)
        stone_inlay(s,"alpine",[(.147,.183),(.192,.376),(.259,.422),(.343,.376),(.282,.317),
            (.261,.176),(.18,.094),(.049,.059),(-.082,.102)],.014)
        marble_line(s,"umber",[(.112,.151),(.077,.024),(.136,.016)],.015,.017)
        marble_line(s,"gilt",[(.294,.384),(.406,.368)],.016,.026)
        for j in range(4):
            marble_line(s,"mist",[(.05,.235),(-.097,.23+j*.029),(-.28+j*.023,.08+j*.029)],.017,.013)
        stone_inlay(s,"walnut",poly(9,.021,.269,.386),.017)
        return
    height=.219 if variant==4 else .197
    # Tapered legs with bent hocks and separate hooves.
    for j in range(4):
        X=(-.232,-.149,.134,.192)[j]
        a=(-.127,.105,-.063,.142)[j]
        stone_inlay(s,k if j%2 else "umber",[(X-.048,height+.112),(X+.024,height+.118),
             (X+a*.54+.026,.143),(X+a+.016,.019),(X+a-.027,.017),
             (X+a*.48-.031,.119)],.011)
        stone_inlay(s,"umber",[(X+a-.023,.039),(X+a+.021,.043),(X+a+.079,.006),
                      (X+a-.022,.002)],.012)
    stone_inlay(s,k,[(-.319,.275),(-.283,.382),(-.179,.427),(.106,.389),(.196,.413),
                      (.251,.349),(.171,.178),(.087,.163),(-.089,.191),(-.256,.164)],.013)
    if variant==4:
        stone_inlay(s,k,[(.11,.37),(.216,.472),(.317,.478),(.396,.371),(.409,.188),
                          (.452,.133),(.49,.172),(.47,.093),(.414,.074),(.362,.119),
                          (.313,.266),(.157,.217)],.014)
        stone_inlay(s,"quarry",[(.236,.317),(.201,.185),(.092,.269),(.084,.367),(.174,.439),(.248,.41)],.015)
        marble_line(s,"gesso",[(.283,.271),(.381,.228),(.466,.234)],.016,.029)
    else:
        q=.154 if long else 0
        stone_inlay(s,k,[(.096,.378),(.208,.435+q),(.279,.465+q),(.341,.41+q),
                    (.441,.327+q),(.388,.263+q),(.255,.303+q),(.2,.221),(.151,.161)],.014)
        stone_inlay(s,"walnut",[(.208,.424+q),(.165,.534+q),(.283,.455+q)],.015)
        if long:
            marble_line(s,"chestnut",[(.193,.473+q),(.109,.417),(.033,.321)],.016,.041)
            if variant!=1:
                for j in range(2):
                    marble_line(s,"umber",[(.214+.048*j,.421+q),(.11+.057*j,.623),(.054+.028*j,.689),
                              (.141*j,.739)],.017,.017)
                    if variant==7:
                        marble_line(s,"umber",[(.118+.041*j,.635),(.055+.048*j,.731)],.016,.016)
        if variant==2:
            stone_inlay(s,"burr",[(.233,.496),(.193,.256),(.078,.219),(.089,.354),(.16,.451)],.015)
        if variant==5:
            for j in range(11):
                stone_inlay(s,"umber",poly(6,.013,-.243+j*.038,.249+.065*(j%2)),.016)
        stone_inlay(s,"walnut",poly(8,.024,.409,.313+q),.017)
    stone_inlay(s,"walnut",poly(9,.015,.304,.38+(.154 if long else 0)),.017)
    marble_line(s,"umber",[(-.228,.39),(-.338,.373),(-.395,.241),(-.45,.182)],.016,.018)
    stone_inlay(s,k,[(-.431,.22),(-.411,.133),(-.476,.098),(-.475,.16)],.017)

def throne_finish(s,k,root,layer=""):
    if layer:
        return finish(s,k,root,(*west(THRONE_X,0),H3),BEND,display_layer=layer)
    return finish(s,k,root,(*west(THRONE_X,0),H3),BEND)

def twining(s,x,y,z,w,h,k="vault-blue",p=8):
    # Alternating fleurons on a blue and gold ground.
    strip(s,k,x-w*.5,x+w*.5,y+.019,z,h,.071)
    dx=w/p
    for j in range(p):
        t=x+(j+.5)*dx-w*.5
        x0=t-.5*dx
        n=1 if j%2 else -1
        trace(s,"leaf",[(x0,z),(t-.334*dx,z+.259*h*n),(t,z+.379*h*n),
                         (t+.334*dx,z+.266*h*n),(t+.5*dx,z)],y-.027,.014,3)
        for f in SIDES:
            fresco(s,"gesso",y-.03,[(t,z-.29*h*n),(t+f*.078*dx,z-.012*h*n),
                    (t+f*.23*dx,z+.178*h*n),(t+f*.326*dx,z+.081*h*n),(t+f*.25*dx,z-.077*h*n)])
        florets(s,t,y-.036,z-.279*n*h,min(h,dx)*.102,"gilt",None,5)

def mosaic_arch(s,x,y,z,r,w,th,n=17,k="tessera",fill="gesso"):
    # Wide damask bands around the heads of the windows and arcades.
    arch(s,k,x,y,z,r,r+w,th,n*2)
    for rf,wd,m in ((0,.059,"leaf"),(.113,.027,"gesso"),(.853,.024,"siena"),(.96,.069,"gilt")):
        astragal(s,m,x,y-.019,z,r+w*rf,w*wd,n*3)
    for j in range(n):
        t=(j+.5)*pi/n
        p=len(s["v"])
        dx=(r+w*.49)*pi/n
        h=w*.686
        k1="russet" if j%2 else "lapis"
        fresco(s,k1,-.023,[(-.473*dx,.32*h),(0,-.509*h),(.478*dx,.32*h),(0,-.266*h)])
        fresco(s,fill,-.029,[(0,.433*h),(-.201*dx,.164*h),(0,-.136*h),(.201*dx,.164*h)])
        for i in range(p,len(s["v"])):
            a,b,c=s["v"][i]
            R=r+w*.478+c
            s["v"][i]=(x+R*cos(t)+a*sin(t),y+b,z+R*sin(t)-a*cos(t))

def parapet_panel(s,x,y,z,w,n):
    strip(s,"siena",x-w/2,x+w/2,y+.093,z+.371,.756,.196)
    for f in SIDES:
        strip(s,"leaf",x-w/2-.026,x+w/2+.026,y-.04,z+.371+f*.334,.064,.142,.009)
    for i in range(n):
        t=x-w/2+(i+.5)*w/n
        dx=w*.433/n
        strip(s,"cobalt",t-dx,t+dx,y-.042,z+.372,.521,.043)
        for d,m,k in ((.934,-.068,"gilt"),(.863,-.072,"siena"),(.752,-.077,"tessera")):
            fresco(s,k,y+m,[(t-d*dx,z+.363),(t,z+.373-.27*d),(t+d*dx,z+.363),(t,z+.364+.251*d)])
        gilt_border(s,t,y-.077,z+.381,2*dx,.557,"siena",.037)

def palace_light(s,x,y,z,w,h,n=2):
    for i in range(n):
        U=x+(i+.5-n/2)*w/n
        r=w/n*.413
        arched(s,"glowing-window",U,y+.037,z,2*r,h-.108,.054)
        arch(s,"siena",U,y-.046,z+h-r-.108,r-.02,r+.089,.149,18)
        box(s,"pewter",(U,y+.016,z+h*.431),(.027,.048,h*.851))
        for j in range(6):
            box(s,"pewter",(U,y+.014,z+.123+j*(h-r-.177)/6),(2*r-.031,.046,.018))
    for j in range(n+1):
        u=x+w*(j/n-.5)
        pier(s,"porphyry" if n<3 else "tessera",u,y-.009,z,h-w/n*.421-.079,.071,13,"gilt",True)
    mosaic_arch(s,x,y-.117,z+h-w/(2*n)-.039,w/2-.011,.155,.104,22,"siena","ivory")
    strip(s,"carrara",x-.5*w-.082,x+.5*w+.082,y-.038,z-.049,.097,.426,.017)

def fir_shape(seed):
    s=skin()
    rng=[seed]
    # A slightly bowed spruce axis, asymmetric branches in whorls
    # around it. Each tuft is made of several drooping sprays.
    taper(s,"bark",[(0,0,0),(.003,.01,.38),(.016,.01,.633),(.007,.016,.998)],.022,.002,7)
    for j in range(13):
        z=.194+j*.061
        r=.184*(1.-z)**.741
        for i in range(6):
            a=(i+j*.287)*tau/6+sample(rng,-.257,.268)
            h=sample(rng,-.018,.012)+z
            b=r*sample(rng,.681,1.543)
            p=len(s["v"])
            v=sample(rng,.49,.91)*r
            taper(s,"bark",[(0.,0,h),(.702*b,0,h-v*.68),(b,0,h-v*.561)],.0047,.001,4)
            for m in range(4):
                x=b*(m*.17+.347)
                q=h-v*x/b*.637
                w=(1.-m*.127)*.419*r
                k=("pine","spruce","forest","pine","spruce","fir")[int(sample(rng,0,4 if z<.62 else 6))]
                for f in SIDES:
                    # Uneven, overlapping scales give a lacy silhouette.
                    leaf0=[(x-.32*r,0,q+.033),(x+.189*r,-.071*w*f,q-.019),
                        (x+.283*r,.419*w*f,q-.033),(x+.143*r,1.213*w*f,q-r*.467),
                        (x-.027*r,w*.627*f,q),(.82*x,.211*w*f,q+.007)]
                    T=(x+.043*r,.314*w*f,q+r*.109)
                    for t in range(6):
                        solid(s,k,[leaf0[t],leaf0[(t+1)%6],T][::f])
            place(s,p,.019*z,.007*z,a)
    return s

def alpine_beech(seed):
    # Low branches and fragmented leaf clusters. Retain a darker,
    # broken core to stop the faces behind from showing through.
    s=skin()
    rng=[seed+222]
    taper(s,"bark",[(0,0,0),(.006,.001,.274),(.023,.018,.512),(.061,.01,.827)],.026,.004,9)
    for j in range(21):
        a=j*2.413
        X=.18+.061*sin(1.92*j)-.081*(j/21)**4
        Z=.378+j*.024
        x=X*cos(a)
        y=X*sin(a)
        t=(x*.55+.033,y*.55,Z-.136)
        taper(s,"bark",[(.021,.009,Z-.218),t,(x,y,Z)],.011,.003,6)
        for m in range(5):
            u=m*tau/5+.623*j
            x0=x+.079*cos(u)
            y0=y+.078*sin(u)
            z=Z+sample(rng,.009,.091)
            r=sample(rng,.051,.082)
            taper(s,"cedar",[t,(x0,y0,z)],.007,.002,5)
            k=int(sample(rng,0,3))+(Z>.723)
            crown(s,(x0,y0,z),(r,r*1.073,r*1.101),k,rng)
            for i in range(23):
                q=i*2.41
                d=sample(rng,-1.,1.)
                g=sqrt(1-d*d)
                X0=x0+1.043*r*g*cos(q)
                Y0=y0+1.063*r*g*sin(q)
                Z0=z+r*d
                w=sample(rng,.007,.016)
                solid(s,"foliage"+str(k+1),[(X0,Y0,Z0-w),(X0+w*cos(q),Y0+w*sin(q),Z0),
                        (X0-.292*w,Y0+.337*w,Z0+w*.92),(X0-w*sin(q),Y0+w*cos(q),Z0)])
    return s

def mountain_scrub(root,ledges):
    p=node("alpine-growth",root,display_layer="vegetation")
    rng=[59281]
    trees={}
    for h,(X,Y,Z,j) in enumerate(ledges):
        # Trunks start within the corresponding outcrop, not on an
        # interpolated bounding box or an invisible lower ground plane.
        if j in (7,8,9,10,12,13,14,15,16,24,25,26,27,30,31,32,33,34,35):continue
        western=X<-58.
        if not western and sample(rng)>.689:continue
        conifer=(sample(rng)<.53 and not western) or (western and sample(rng)<.493)
        size=sample(rng,6.566,12.188) if western else sample(rng,3.018,8.137)
        if j in (3,4,5,6,40,41,43,44):size*=1.478
        if j in (0,1,45,46,49):size*=1.101
        if Y>19:size*=.677
        c=int(sample(rng,0,4))
        variant=(c,conifer)
        loc=(X,Y,max(-BASE+.03,Z-.459))
        a=sample(rng,-pi,pi)
        scale=(size*sample(rng,.814,1.212),size*sample(rng,.871,1.186),size)
        if variant not in trees:
            s=fir_shape(8771+117*c) if conifer else alpine_beech(c+941)
            src=finish(s,"mountain-fir" if conifer else "alpine-beech",p,loc,a)
            src.scale=scale
            trees[variant]=src
        else:repeat(trees[variant],p,loc,a,scale)

# Assembly: crag
def crag(root):
    s=skin()
    path=cliff_line()
    rng=[734]
    core=[]
    for j,(x,y,z) in enumerate(path):
        X,Y,Z=path[(j+1)%len(path)]
        d=hypot(X-x,Y-y)
        n=max(4,round(d/.42))
        for i in range(n):
            r=(i+.166*sample(rng,-1,1) if i else i)/n
            u=x+r*(X-x)
            v=y+r*(Y-y)
            c=(Y-y)/d
            b=(x-X)/d
            cut=sin(u*.92+v*.44)
            h=z*(1-r)+Z*r+min(-.092,sample(rng,-.521,.42)+.337*cut)
            core.append((u,v,h,c,b,sample(rng,-.182,.218)))
    rows=[]
    for j in range(29):
        t=j/28
        row=[]
        for i,(x,y,z,c,b,g) in enumerate(core):
            r=1-t
            cleft=sin(.72*(x-1.41*r)+.44*y)*cos(y*.551-1.84*r)
            vein=sin(1.7*x+y*.837+.83*r)
            f=.601+2.517*r+g+.675*cleft+.168*vein+.311*sin(x*.3+z*.78+4.62*t)
            f+=sample(rng,-.193,.225)
            h=z*t-BASE*r+(.0 if j in (0,28) else sample(rng,-.167,.097))
            row.append((x+c*f+.27*r,y+b*f,max(-BASE,h)))
        rows.append(row)
    strata=("shale","gorge","gorge","gorge","gorge","quarry","damp")
    for j in range(28):
        lower=rows[j]
        upper=rows[j+1]
        for i,(x,y,z) in enumerate(lower):
            m=(i+1)%len(lower)
            t=sin(2.16*z+.49*x+.648*y)+.66*sin(x*.78+y*.341)+sample(rng,-.885,.919)
            k=strata[max(0,min(6,round(2.68+1.27*t)))]
            checker(s,k,(lower[i],lower[m],upper[m],upper[i]))
    # Section cut under the ridge. Triangular fan above runs below
    # the upper and lower courtyards, never through the paving.
    for i,(x,y,z) in enumerate(rows[0]):
        j=(i+1)%len(core)
        solid(s,"shale",(rows[0][j],rows[0][i],(0,0,-BASE)))
        solid(s,"gorge",(rows[-1][i],rows[-1][j],(0,0,-11.92)))
    finish(s,"pollat-outcrop",root)


# Assembly: outcrops
def outcrops(root):
    s=skin()
    rng=[1056]
    pts=cliff_line()
    ledges=[]
    # Jointed limestone dipping to the east with discontinuous
    # bands and setbacks along the Pöllat gorge.
    for j,(x,y,z) in enumerate(pts):
        X,Y,Z=pts[(j+1)%len(pts)]
        d=hypot(X-x,Y-y)
        c,b=(Y-y)/d,(x-X)/d
        n=max(2,round(d/1.77))
        for i in range(n):
            t=(i+sample(rng,.111,.879))/n
            u=x+(X-x)*t
            v=y+(Y-y)*t
            h=z+(Z-z)*t
            height=BASE+h
            step=d/n*sample(rng,.389,.911)
            lean=sample(rng,.11,.39)
            lip=sample(rng,.33,1.163)
            top=h-sample(rng,.29,2.13)
            segments=max(2,round(height/1.91))
            rows=[]
            for m in range(segments+1):
                l=m/segments
                t=1-l
                row=[]
                dx=u+(.715+2.44*t)*c+t*height*lean*.671
                dy=v+(.715+2.44*t)*b
                H=-BASE+.089+l*(BASE+top-.089)
                for k in range(9):
                    a=tau*k/9
                    r=sample(rng,.77,1.237)*(1-.226*l)
                    D=r*lip*cos(a)
                    F=r*step*sin(a)
                    row.append((dx+c*D-b*F,dy+b*D+c*F,max(-BASE,H+(.0 if m==0 else sample(rng,-.452,.437)+.16*D))))
                rows.append(row)
            ledges.append((dx,dy,min(v[2] for v in rows[-1]),j))
            k=("shale","gorge","gorge","crust","quarry","gorge")[int(sample(rng)*6)]
            loft(s,k,rows,smooth=False,caps=True)
            for it in range(3):
                band=int(sample(rng,0,segments))
                r=rows[band]
                for ii in range(2):
                    q=rows[band+1]
                    a,b0=(ii+7)%9,(ii+8)%9
                    P,Q,R=r[a],r[b0],q[b0]
                    V=tuple((P[k]+Q[k]+R[k])/3 for k in range(3))
                    T=(V[0]+c*.37,V[1]+b*.37,V[2]+.08)
                    for A,B in ((P,Q),(Q,R),(R,P)):
                        solid(s,"crust" if it else "damp",(A,B,T))
    finish(s,"dolomite-strata",root)
    mountain_scrub(root,ledges)

# Assembly: felsensockel
def felsensockel(root):
    s=skin()
    rng=[1859]
    # Canted foot below the west Söller. The exposed foundation
    # blockwork continues around both lower corners of the Palas.
    for x,y,a,t,h in ((0,0,-E,11.047,-14.716),(8.817,-11.065,0,8.879,-11.114),
                        (8.823,11.067,pi,8.862,-12.087)):
        p=len(s["v"])
        battered(s,-t,t,0,h,-.144,1.057,.714,"quarry",.339)
        blockface(s,-t,t,-.035,h,-.398,rng,.714,.466,.023,1.323)
        string(s,-t-.111,t+.12,-.071,-.273,.291,.283,"shelf")
        for i in range(round(t/2.284)):
            u=(i+.5)*2*t/round(t/2.284)-t
            arrow(s,u,-.24,-2.204,.251,.478,"quarry",False)
        place(s,p,x,y,a)
    finish(s,"west-castle-foot",root,(*W,0),BEND)
    s=skin()
    for u,v in ((-16.951,-6.922),(7.085,16.947)):
        blockface(s,u,v,.014,-16.001,LOW-1.021,rng,.041,.449,.021,1.186)
    finish(s,"gate-bedding",root,(*GT,0),E)

# Assembly: terrace_beds
def terrace_beds(root):
    s=skin()
    # The upper apron is narrow at the Palas and widens to the
    # south of the chapel trace. The opposing edge is not centred.
    east=[(35.91,9.157),(35.91,7.58),(39.43,4.05),(39.43,-1.15),(35.91,-4.68),(35.91,-8.77)]
    west=[(-18,-8.65),(-13.42,-8.65),(-13.42,-12.166),(-7.54,-12.166),(-2.03,-12.166),(2.,-12.166),
          (2.,-16.426),(21.01,-16.426),(22.36,-17.86),(31.56,-17.86),(31.56,-8.77)]
    outline=west+east[::-1]+[(35.91,12.12),(-18.,12.12)]
    prism(s,"tufa",outline,-11.44,-.168)
    # Lower gate court and road landing at the turn of the rock.
    q=[(31.01,-23.91),(39.74,-23.91),(44.19,-24.08),(55.33,-24.08)]
    q+=[(55.33+4.63*cos(a),-19.45+4.63*sin(a)) for a in circle(-pi*.5,0,13)[1:]]
    q+=[(59.96,13.26),(30.02,13.26)]
    prism(s,"grey",q,-16.436,LOW-.146)
    finish(s,"castle-terraces",root)
    s=skin()
    # Under the bridge approach and behind the stepped south wall.
    rect(s,"quarry",33.1,-22.566,-17.82,54.51,17.477,LOW-.252)
    rect(s,"tufa",-39,-5.252,-11.62,-11.08,10.386,-.661)
    rect(s,"quarry",-32.5,-3.456,-12.875,-9.75,10.16,-2.319)
    rect(s,"quarry",-.091,12.,-14.87,13.,21.16,-3.37)
    rect(s,"quarry",-7,-6.2,-14.31,32,11.33,-6.03)
    finish(s,"bedrock-bearing",root)
    s=skin()
    rng=[1872]
    for x,y,X,Y,z in ((12.673,-16.41,20.97,-16.41,-6.1),(20.97,-16.41,22.31,-17.85,-5.71),
                      (22.31,-17.85,31.56,-17.85,-5.26),(45.6,-24.13,55.36,-24.13,-13.56)):
        d=hypot(X-x,Y-y)
        a=atan2(Y-y,X-x)
        lo=len(s["v"])
        top=LOW if x>40 else 0
        battered(s,0,d,.02,z,top,.933,.642,"quarry")
        blockface(s,0,d,0,z,top-.097,rng,.642)
        place(s,lo,x,y,a)
    finish(s,"south-aprons",root)


# Assembly: courtyard
def courtyard(root):
    s=skin()
    rng=[1868]
    # A compact, fine-grained dressing over the structural plinth.
    # The bower narrows the upper court, giving way to the parterre.
    outline=[(-15.,-8.65),(1.98,-8.65),(1.98,-16.426),(21.01,-16.426),
        (22.36,-17.86),(31.56,-17.86),(31.56,-8.77),(35.91,-8.77),
        (35.91,-4.68),(39.43,-1.15),(39.43,4.05),(35.91,7.58),
        (35.91,9.157),(-15.,9.157)]
    prism(s,"gravel",outline,-.231,-.014)
    for j in range(52):
        y=-8.111+j*.325
        x=-12.721
        while x<35.814:
            w=sample(rng,.469,.946)
            if x+w>35.741:w=35.881-x
            k=("paving","gravel","gravel","tufa","gravel","split","gravel")[int(sample(rng)*7)]
            box(s,k,(x+w*.5,y,-.053),(w-.01,.316,.105))
            x+=w
    # Slightly recessed flag margins and narrow slot drains.
    for v in (-8.134,8.599):
        for i in range(49):
            x=-12.54+i
            box(s,"tufa",(x,v,.006),(.994,.423,.036),bevel=.004)
            box(s,"grout",(x,v-.284,.003),(.996,.132,.02))
    for i in range(21):
        u=sample(rng,-10,30.)
        v=sample(rng,-7.91,8.11)
        if 0<u<4 or 16<u<35:continue
        box(s,"wire",(u,v,.006),(.3,.58,.02),bevel=.003)
        for j in range(10):
            box(s,"pewter",(u,v+(j-4.5)*.053,.018),(.29,.021,.012))
    finish(s,"upper-courtyard",root)
    s=skin()
    # Rectangular grass plot and viewing rail.
    rect(s,"shelf",15.49,-14.11,-.029,27.38,-9.938,.147,.031)
    rect(s,"turf",15.73,-13.911,.13,27.17,-10.13,.166)
    pathcap(s,[(12.64,-16.119),(20.92,-16.119),(22.39,-17.569),(31.345,-17.569)],-.021,1.04)
    for x in (17.,19.34,23.6,26.2):
        for y in (-9.48,-14.56):
            box(s,"tufa",(x,y,.219),(1.91,.35,.445),bevel=.038)
            for f in SIDES:
                box(s,"oak",(x,y+f*.097,.476),(2.06,.182,.066),bevel=.014)
    finish(s,"courtyard-parterre",root)

# Assembly: kapelle
def kapelle(root):
    # The footprint in the upper court marks the unexecuted chapel.
    # Do not extrude a conjectural medieval keep or a chapel roof.
    s=skin()
    line=[(18.41,-4.68),(35.91,-4.68),(39.43,-1.15),(39.43,4.05),
          (35.91,7.58),(18.41,7.58)]
    for i,(a,b) in enumerate(zip(line,line[1:]+line[:1])):
        u,v=a
        X,Y=b
        n=1 if i in (1,2,3) else 4
        if i==5:
            for c,d in ((-4.68,-.68),(3.55,7.58)):
                beam(s,"quartz",(u,c,.009),(u,d,.009),1.04,.062)
            continue
        beam(s,"tufa",(u,v,.001),(X,Y,.001),1.014,.075)
        for j in range(n+1):
            x=u+(X-u)*j/n
            y=v+(Y-v)*j/n
            box(s,"quartz",(x,y,.003),(1.381,1.553,.076),atan2(Y-v,X-u))
        if i not in (2,):
            for j in range(n*3):
                x=u+(X-u)*(j+.5)/(n*3)
                y=v+(Y-v)*(j+.5)/(n*3)
                box(s,"inside",(x,y,.038),(.93,.09,.015),atan2(Y-v,X-u))
    for x in (22.41,25.84,29.29):
        for y in (-.29,3.04):
            box(s,"quartz",(x,y,.029),(.813,.808,.071),bevel=.014)
            box(s,"shelf",(x,y,.048),(.648,.643,.041),bevel=.008)
    box(s,"quartz",(36.96,1.49,.026),(.642,1.217,.071),bevel=.011)
    finish(s,"chapel-trace",root)
    s=skin()
    pts=[(35.91,-8.79),(35.91,-4.68),(39.43,-1.15),(39.43,4.05),(35.91,7.58),(35.91,9.17)]
    rng=[1869]
    for (x,y),(u,v) in zip(pts,pts[1:]):
        lo=len(s["v"])
        a=atan2(v-y,u-x)
        w=hypot(x-u,y-v)
        battered(s,0,w,0,LOW-.281,-.131,1.22,.401,"grey")
        blockface(s,0,w,-.038,LOW-.152,-.261,rng,.37,.494,.023,1.211)
        strip(s,"tufa",0,w,-.099,-.136,.386,.561,.013)
        strip(s,"schwangau",0,w,.18,.56,1.129,.56,.015)
        strip(s,"shelf",0,w,.141,1.127,.115,.73,.019)
        strip(s,"tin",0,w,.153,1.189,.039,.807,.011)
        n=max(1,round(w/1.62))
        for j in range(n):
            X=(j+.5)*w/n
            box(s,"doorframe",(X,-.109,.64),(w/n-.165,.078,.65),bevel=.019)
            box(s,"schwangau",(X,-.153,.64),(w/n-.269,.041,.563),bevel=.01)
            for f in SIDES:
                U=X+w/n*.266*f
                arched(s,"grey",U,-.181,.721,.164,.188,.079,8)
                arched(s,"shelf",U,-.189,.723,.123,.145,.071,8)
        place(s,lo,x,y,a)
    for j,(x,y) in enumerate(pts):
        a=(0,-pi/8,-pi/8,pi/8,pi/8,0)[j]
        lo=len(s["v"])
        for h,w,d,k in ((LOW-.34,1.24,1.04,"grey"),(-1.36,1.16,.94,"tufa")):
            box(s,k,(0,-.129,h+(.633 if h>-2 else (-1.26-h)/2)),(w,d,1.341 if h>-2 else -1.25-h),bevel=.034)
        box(s,"schwangau",(0,.028,.815),(.917,.871,1.77),bevel=.025)
        for h,w in ((.061,1.06),(1.477,.997),(1.683,1.067)):
            box(s,"doorframe",(0,.024,h),(w,w,.143),bevel=.019)
        loft(s,"shelf",[[(f*r,g*r,h) for f,g in ((1,-1),(1,1),(-1,1),(-1,-1))]
                        for r,h in ((.535,1.756),(.067,1.99))],smooth=False,caps=True)
        place(s,lo,x,y,a+pi/2)
    lo=len(s["v"])
    for j in range(6):
        box(s,"shelf",(0,-.097*j,-1.61+.207*j),(.533+j*.195,.388+.11*j,.224),bevel=.021)
    place(s,lo,39.44,1.45,E)
    finish(s,"apsidal-terrace",root)

# Assembly: lower_yard
def lower_yard(root):
    s=skin()
    q=[(31.01,-23.91),(39.74,-23.91),(44.19,-24.08),(55.33,-24.08)]
    q+=[(55.33+4.63*cos(a),-19.45+4.63*sin(a)) for a in circle(-pi/2,0,13)[1:]]
    q+=[(59.96,13.26),(30.02,13.26)]
    prism(s,"gravel",q,LOW-.214,LOW-.024)
    for j in range(37):
        y=-20.+j*.849
        for i in range(19):
            x=40.74+i*.84+(.21 if j%2 else 0)
            box(s,("paving","grey","tufa","gravel","gravel")[(i*7+j*13+i*j)%5],
                (x,y,LOW-.058),(.821,.833,.116),bevel=.006)
    for j in range(19):
        x=40.74+j*.84
        for y in (-20.87,11.4):
            box(s,"quartz",(x,y,LOW-.04),(.827,.737,.101),bevel=.006)
    finish(s,"lower-courtyard",root)
    s=skin()
    # The dog-leg path turns west then north. Both turns have
    # landings. The separate north stair reaches the gate gallery.
    mid=LOW*.47
    flight(s,47.78,-21.807,E,3.912,9.327,LOW,mid-LOW,24)
    rect(s,"gravel",31.34,-23.957,LOW-.195,38.46,-19.49,mid)
    pathcap(s,[(31.56,-22.411),(31.56,-23.738),(38.32,-23.738)],mid,1.003)
    flight(s,33.77,-19.517,0,3.998,10.807,mid,-mid,27)
    pathcap(s,[(35.932,-19.534),(38.377,-19.534)],mid,.963)
    rect(s,"tufa",31.572,-19.801,LOW-.098,36.,-8.66,mid-.014)
    for x in (32.61,34.98):
        box(s,"quartz",(x,-21.77,mid-.022),(2.321,3.44,.064))
    flight(s,42.62,10.767,-E,2.318,11.38,LOW,LOW*-1-2.286,34)
    rect(s,"gravel",53.965,9.281,LOW+3.236,56.653,12.531,-2.286)
    rect(s,"quarry",53.965,10.641,LOW-.149,56.653,12.531,LOW+3.298)
    for a,b in ((53.965,54.323),(55.617,56.653)):
        rect(s,"tufa",a,9.28,LOW-.149,b,10.673,LOW+3.262)
    spring(s,"tufa",54.97,9.28,LOW+2.507,LOW+3.461,1.302,1.529,18)
    pathcap(s,[(54.,9.454),(56.697,9.454)],-2.286,.978)
    pathcap(s,q[2:17],LOW-.024,1.036)
    finish(s,"dogleg-stairs",root)

# Assembly: approach
def approach(root):
    s=skin()
    # Retaining wall around the return of the carriage road.
    X,Y,R=68.62,10.991,10.476
    left,right=R-2.19,R+2.19
    arc=(0.,pi)
    arc0=65.8
    turn(s,"quarry",[(right+.138,-20.81),(right+.074,LOW-1.034),(right+.027,LOW-.549),
                      (right,LOW-.233),(right,LOW-.093),(left,LOW-.093),(0,LOW-.101)],
                      64,(X,Y,0),arc)
    turn(s,"tarmac",[(right,LOW-.129),(right,LOW),(left,LOW),(left,LOW-.112)],96,(X,Y,0),arc)
    turn(s,"gravel",[(left-.01,LOW-.16),(left-.01,LOW-.014),(0,LOW-.014)],64,(X,Y,0),arc)
    for r,h,d,k in ((right+.04,-.971,.385,"quartz"),(right+.079,-.56,.246,"tufa"),
                    (right+.17,-.337,.224,"quartz"),(right+.221,-.137,.167,"grey"),(right+.11,.067,.312,"shelf"),
                    (right+.036,.453,.507,"tufa"),(right+.094,.784,.156,"sunlit"),(left+.076,.03,.124,"grey")):
        turn(s,k,[(r-.508,h-d/2),(r,h-d/2),(r,h+d/2),(r-.508,h+d/2),(r-.508,h-d/2)],
            64,(X,Y,LOW),arc)
    rng=[1892]
    for j in range(14):
        a=(j+.5)*pi/14
        lo=len(s["v"])
        battered(s,-.223,.223,-right-.342,-20.59,LOW-1.143,.49,.137,"crust",.062)
        box(s,"quartz",(0,-right-.141,LOW-1.172),(.662,.697,.187),bevel=.021)
        box(s,"tufa",(0,-right+.127,LOW+.323),(.511,.494,.97),bevel=.017)
        box(s,"shelf",(0,-right+.127,LOW+.867),(.543,.539,.119),bevel=.012)
        place(s,lo,X,Y,a)
    for j in range(4):
        a,b=j*pi/4,(j+1)*pi/4
        lo=len(s["v"])
        blockface(s,0,right*(b-a),-.084,-19.87,LOW-1.25,rng,.048,.559,.032,1.246)
        station(s,lo,a,right)
        place(s,lo,X,Y)
    rect(s,"gravel",62.216,-1.68,-19.43,X,22.921,LOW-.036)
    rect(s,"quarry",56.747,15.959,-16.1,X,23.141,LOW-.071)
    rect(s,"quarry",64.446,-2.541,-19.151,X,3.556,LOW-.077)
    rect(s,"tarmac",arc0,-2.366,LOW-.156,X,3.362,LOW)
    finish(s,"arrival-curve",root)
    s=skin()
    rect(s,"tarmac",56.1,-1.369,LOW-.119,66.55,2.403,LOW-.011)
    for f in SIDES:
        y=.515+f*2.445
        end=.515+f*2.792
        pathcap(s,[(X,10.99-f*.03-10.476+f*1.975),(X,end)],LOW-.014,.858,.467,"tufa")
        beam(s,"grey",(64.92,y,LOW+.067),(X,end,LOW+.067),.494,1.41)
        for j in range(5):
            u,v=j/5+.0015,(j+1)/5-.0015
            beam(s,"shelf",(64.92+3.7*u,y+(end-y)*u,LOW+.823),
                 (64.92+3.7*v,y+(end-y)*v,LOW+.823),.61,.142)
    finish(s,"approach-bridge",root)

# Assembly: winding_road
def winding_road(root):
    s=skin()
    # The retaining wall returns down the north slope; truncate
    # before the road disappears into the wooded hillside.
    stations=[(68.62,21.467,LOW),(64.2,21.938,LOW-.116),(59.,21.89,LOW-.276),
        (50.,21.16,LOW-.594),(42.,21.02,LOW-.788),(36.,21.53,LOW-.91),
        (30.3,21.791,LOW-1.213),(24.51,21.83,LOW-1.831),(19.02,22.405,LOW-2.26),
        (15.33,24.368,LOW-2.72),(10.61,26.974,LOW-3.081),(5.076,27.247,LOW-3.464),
        (-1.19,27.02,LOW-4.019),(-7.14,25.712,LOW-4.541)]
    rng=[1961]
    for j,((x,y,z),(u,v,t)) in enumerate(zip(stations,stations[1:])):
        d=hypot(u-x,v-y)
        N=max(1,round(d/3.3))
        pts=[(x,y-2.18,z),(x,y+2.19,z+.0001),(u,v+2.19,t),(u,v-2.18,t)]
        loft(s,"tarmac",[[(X,Y,H-.179) for X,Y,H in pts],pts],smooth=False,caps=True)
        xy=[(x,y-3.56),(x,y+2.172),(u,v+2.172),(u,v-3.56)]
        loft(s,"quarry",[[(X,Y,-19.91) for X,Y in xy],
            [(X,Y,z-.141 if i<2 else t-.141) for i,(X,Y) in enumerate(xy)]],smooth=False,caps=True)
        for p in range(N):
            g=p/N
            f=(p+1)/N
            U=x+g*(u-x)
            V=y+g*(v-y)
            H=z+g*(t-z)
            L=x+f*(u-x)
            M=y+f*(v-y)
            Z=z+f*(t-z)
            a=atan2(v-y,u-x)
            dy=2.079
            beam(s,"quartz",(U,V+dy,H-.134),(L,M+dy,Z-.134),.435,.41)
            beam(s,"tufa",(U,V+dy,H+.372),(L,M+dy,Z+.372),.353,.708)
            beam(s,"sunlit",(U,V+dy,H+.756),(L,M+dy,Z+.756),.469,.105)
            box(s,"shelf",(U,V+dy,H+.434),(.506,.493,.947),a,.018)
            if p%2==0:
                box(s,"quarry",(U,V+2.066,H-2.51),(.588,.545,4.61),a,.019)
        lo=len(s["v"])
        blockface(s,0,d,-.127,-19.416,min(t,z)-.38,rng,.061,.731,.037,1.28)
        place(s,lo,x,y+2.155,a)
    finish(s,"carriage-way",root)
    s=skin()
    rect(s,"grey",37.861,16.239,-13.6,62.684,19.335,LOW-.192)
    rect(s,"gravel",37.847,16.647,LOW-.231,62.741,19.282,LOW-.136)
    rect(s,"grey",60.074,-16.634,-17.3,63.175,17.71,LOW-.224)
    rect(s,"gravel",60.068,-16.634,LOW-.246,63.168,17.753,LOW-.143)
    rect(s,"gravel",63.131,3.06,LOW-.063,68.74,18.611,LOW-.022)
    p=len(s["v"])
    battered(s,-14.044,-1.824,0,-17.128,LOW-.153,.498,.381,"quarry")
    blockface(s,-14.044,-1.824,-.032,-16.738,LOW-.203,rng,.387,.613,.031,1.28)
    place(s,p,63.246,0,E)
    finish(s,"north-interstices",root)

# Assembly: torbau
def torbau(root):
    # Local X follows the gate from south to north. Red brick
    # faces the arrival road. The inner return uses yellow stone.
    holder=node("gateway-building",root,(*GT,0),E)
    s=skin()
    rng=[1319]
    for f in SIDES:
        a,b=sorted((f*6.84,f*16.97))
        socle(s,a,b,.03,LOW-1.037,LOW+1.487,.216)
        for x in (9.053,12.463):
            if f<0:
                box(s,"vault",(f*x,-.112,LOW+.886),(.185,.169,1.034),bevel=.017)
        wall(s,a,b,0,LOW+1.48,-.621,[(f*x,-4.576,1.077,1.812,1,1) for x in (9.053,12.463)],
             "brick",.61,"shelf")
        wall(s,a,b,0,-.621,3.657,[(f*x,-.023,2.304,2.625,2,2) for x in (9.053,12.463)],
             "brick",.61,"shelf")
        # Course ends stop at the jambs, not on the glazing.
        for left,right,h,t in ((6.91,14.62,-2.569,-.278),(6.91,14.62,-6.421,-4.781),
                               (6.91,14.62,2.791,3.451),(6.91,8.319,-4.78,-2.572),
                               (9.769,11.741,-4.78,-2.572),(13.178,14.62,-4.78,-2.572),
                               (7.,7.761,-.277,2.784),(10.352,11.129,-.277,2.784),(13.765,14.62,-.277,2.784)):
            u,v=sorted((left*f,right*f))
            blockface(s,u,v,-.003,h,t,rng,course=.129,joint=.009,scale=1.29,bricks=True)
        for j in range(4):
            x=f*(7.918+1.742*j)
            anchor(s,x,-.024,-1.45,.381)
            for sign in SIDES:
                tube(s,"iron",[(x+sign*.134*(1+cos(t)),-.08,-1.411+.112*sin(t))
                    for t in circle(-pi,pi*.65,12)],.029,7)
        frieze(s,a,b,0,3.075,.591,.142,11,"tufa",.171)
        string(s,a,b,0,3.727,.366,.213,"shelf")
        wall_head(s,a,b,0,3.795,1.106,"tufa",7)
        # Return of the wing, flat sheeted catwalk behind the merlons.
        rect(s,"tufa",a,.58,LOW-1.558,b,7.079,LOW-.042)
        rect(s,"inside",a,.509,LOW-.12,b,6.612,3.366)
        rect(s,"slate",a,.437,3.35,b,6.971,3.498)
        for j in range(14):
            box(s,"fold",(a+(b-a)*(j+.5)/14,3.631,3.517),(.047,6.376,.052))
        m,n=-b,-a
        lo=len(s["v"])
        # The south wing contains three pairs, the north has two
        # and a round-headed door beside the external staircase.
        wlist=[(f*-i,-6.81,.97,2.076,1,1) for i in (8.323,11.45,14.552)]
        if f>0:wlist=[(-8.067,LOW+.01,1.544,3.583,0,1)]
        wall(s,m,n,0,LOW-.178,-2.32,wlist,"tufa",.625,"inside")
        if f>0:
            timber(s,-8.067,.105,LOW+.013,1.522,3.543,True,"chestnut",True)
            wedge_arch(s,-8.067,-.064,LOW+2.821,.769,.994,.232)
            strip(s,"shelf",-8.936,-7.186,-.067,LOW+2.727,.127,.207,.009)
            arched(s,"grey",-8.067,.003,LOW+2.769,1.383,.714,.113,18)
            for l in range(4):
                a=l*pi/4
                rod(s,"shelf",(-8.067,-.034,LOW+2.778),
                    (-8.067+.642*cos(a),-.034,LOW+2.778+.642*sin(a)),.029,8)
        line=[(f*-i,-1.38,2.211,2.681,2,1) for i in (8.323,11.45,14.552)]
        if f>0:line=[(-7.968,-1.38,1.967,2.691,2,1),(-10.312,-2.262,1.584,3.687,0,1)]
        wall(s,m,n,0,-2.325,3.51,line,"sand",.631,"honey")
        string(s,m,n,0,-2.26,.214,.179,"shelf")
        if f>0:
            timber(s,-10.312,.121,-2.254,1.505,3.641,True,"burr",True)
            for side in SIDES:
                pier(s,"tufa",-10.312+side*.809,-.051,-2.282,2.939,.103,16,"shelf",True)
            wedge_arch(s,-10.312,-.197,.649,.714,1.123,.287,14,1.,("honey","sand"))
            frieze(s,-8.846,-7.126,-.024,-1.912,.254,.097,8,"honey",.121)
        for j in range(3):
            x=-f*(8.323+3.127*j) if f<0 else -7.968-2.347*j
            if f>0 and j==1:continue
            rod(s,"honey",(x,-.041,1.927),(x,.032,1.927),.28,24)
            rod(s,"shelf",(x,-.064,1.927),(x,-.04,1.927),.182,20)
            if f<0:
                frieze(s,x-1.079,x+1.079,0,-1.946,.319,.083,5,"honey",0)
            box(s,"honey",(x+f*1.539,-.028,.612),(.229,.183,5.72),bevel=.017)
        frieze(s,m,n,0,2.982,.485,.151,15,"honey",.117)
        string(s,m,n,0,3.488,.237,.211,"honey")
        place(s,lo,0,7.213,pi)
        rect(s,"brick",f*6.838-.241,-.675,LOW+1.47,f*6.838+.241,7.257,9.461)
        rect(s,"tufa",f*6.838-.227,-.709,LOW-1.82,f*6.838+.227,7.319,LOW+1.47)
        # Two cut stone quoin stacks bracket the central projection.
        for j in range(36):
            H=LOW+1.501+j*.437
            box(s,"shelf",(f*6.768,-.634,H+.19),(.499 if j%2 else .761,.274,.422),bevel=.014)
            box(s,"shelf",(f*7.044,-.359,H+.184),(.141,.771 if j%2 else .49,.418),bevel=.015)
        strip(s,"doorframe",a,b,.128,-6.343,.127,.531,.013)
    finish(s,"red-gate-wings",holder)
    s=skin()
    # Body of the risalit and open passage.
    for f in SIDES:
        a,b=sorted((2.13*f,6.863*f))
        rect(s,"tufa",a,-.616,LOW-.208,b,7.747,LOW+1.415)
        rect(s,"brick",a,-.609,LOW+1.413,b,7.437,9.38)
        u,v=sorted((2.08*f,4.16*f))
        rect(s,"doorframe",u,-1.669,LOW-.196,v,-.578,4.731)
        rect(s,"tufa",u,-1.862,LOW-.314,v,-1.397,-.991)
        # Three dark slits through each flanking red reveal.
        for L,R in ((4.192,4.688),(5.872,6.734)):
            l,r=sorted((L*f,R*f))
            blockface(s,l,r,-.61,LOW+1.488,9.216,rng,course=.128,joint=.008,scale=1.28,bricks=True)
        for L,R in ((-6.433,-4.935),(-2.924,-.351),(1.659,5.976),(7.866,9.217)):
            l,r=sorted((4.656*f,5.901*f))
            blockface(s,l,r,-.61,L,R,rng,course=.127,joint=.008,scale=1.251,bricks=True)
        for z in (-4.768,-.227,6.032):
            strip(s,"shelf",5.215*f-.513,5.215*f+.513,-.684,z+.868,1.866,.245,.015)
            strip(s,"vault",5.215*f-.312,5.215*f+.312,-.816,z+.894,1.601,.059,.007)
            strip(s,"chestnut",5.215*f-.021,5.215*f+.021,-.852,z+.893,1.59,.028)
            strip(s,"shelf",5.215*f-.546,5.215*f+.546,-.838,z-.041,.118,.341,.012)
    spring(s,"doorframe",0,-1.671,LOW+4.21,4.789,4.16,10.49,38)
    rect(s,"brick",-6.81,-.611,4.708,6.81,7.487,9.407)
    spring(s,"tufa",0,-1.861,LOW+4.21,-.994,4.16,.464,36)
    # Keep the central opening clear. The blocks alongside the
    # voussoirs are split at the springing.
    finish(s,"torbau-risalit",holder)

# Assembly: staffelgiebel
def staffelgiebel(root):
    s=skin()
    for back in (False,True):
        lo=len(s["v"])
        k="sand" if back else "brick2"
        border="honey" if back else "shelf"
        if back:
            # Yellow inner face. The lowest order around the gate is white.
            for f in SIDES:
                a,b=sorted((2.085*f,6.813*f))
                rect(s,"tufa",a,0,LOW-.106,b,1.58,-2.236)
                rect(s,"sand",a,0,-2.241,b,1.58,-1.511)
                strip(s,"doorframe",a,b,-.104,-2.196,.177,.45,.017)
                strip(s,"doorframe",a,b,-.019,-2.04,.108,.279,.016)
                x=f*5.057
                lancet(s,x,-.316,LOW+.731,.956,2.467,1,1,"tufa","inside")
                for z in (-1.294,4.226):
                    lancet(s,x,-.318,z,1.123,2.546,1,2,"sand","honey")
                box(s,"honey",(f*6.715,-.034,3.554),(.231,.242,11.625),bevel=.017)
            wall(s,-6.81,6.81,0,-1.539,9.394,(),"sand",1.683)
            string(s,-6.877,6.877,0,3.007,.174,.128,"honey")
            for f in SIDES:
                a,b=sorted((3.54*f,6.76*f))
                frieze(s,a,b,0,8.506,.61,.125,7,"honey",.145)
            strip(s,"sand",-3.552,3.552,-.428,3.933,10.832,1.057)
            wall(s,-2.327,2.327,-1.201,-1.606,3.58,
                 [(i*1.337,-1.312,1.108,2.723,1,2) for i in (-1,0,1)],"sand",.319,"honey")
            for i in (-1,0,1):anchor(s,1.243*i,-1.278,1.843,.201)
            # A three-opening loggia set on four stepped consoles.
            for j in range(4):
                x=(j-1.5)*1.362
                for l in range(5):
                    d=.592+l*.289
                    strip(s,"doorframe",x-.197,x+.197,-.958-d*.5,2.18+l*.246,.276,d,.026)
                pier(s,"schwangau",x,-2.674,3.644,2.871,.164,16,"shelf",True)
                if not j%3:
                    pier(s,"sand",x,-1.462,3.694,2.809,.163,16,"honey",True)
            strip(s,"shelf",-2.443,2.443,-1.956,3.537,.352,2.328,.034)
            strip(s,"honey",-2.341,2.341,-2.856,4.197,.989,.266,.013)
            for f in SIDES:
                box(s,"sand",(2.27*f,-1.937,4.164),(.243,1.889,.94),bevel=.013)
            strip(s,"shelf",-2.467,2.467,-2.869,4.731,.158,.463,.016)
            for j in range(3):
                x=(j-1)*1.362
                spring(s,"honey",x,-2.929,6.47,7.623,1.362,.526,18)
                arch(s,"shelf",x,-2.997,6.47,.592,.791,.211,20)
                for a in (0.,pi):
                    ang=-1 if a==0 else 1
                    pier(s,"tufa",x+ang*.542,-2.931,4.782,1.694,.079,10,"shelf",True)
                cubes(s,"shelf",x-.507,x+.507,-3.015,4.377,.28,.073,4)
                arched(s,"pane",x,-.978,3.831,1.081,3.286,.174)
            tent(s,-2.667,2.667,-3.194,-.644,7.711,8.365,hip=.264)
            spring(s,"doorframe",0,-.421,LOW+4.21,-1.338,4.16,.782,36)
            arch(s,"shelf",0,-.483,LOW+4.21,2.041,2.489,.636,32)
        else:
            strip(s,"brick",-3.363,3.363,-1.096,7.038,4.957,1.146)
            for x in (-1.282,1.282):
                lancet(s,x,-1.856,5.287,1.476,2.438,1,1,"brick2","shelf")
            for f in SIDES:
                strip(s,"tufa",f*3.259-.365,f*3.259+.365,-1.69,7.14,4.988,.403,.013)
            anchor(s,0,-1.717,8.368,.597)
            rod(s,"iron",(0,-1.852,7.397),(0,-1.852,9.002),.057,10)
            for f in SIDES:
                tube(s,"iron",[(0,-1.852,7.536),(.263*f,-1.852,7.757),(.392*f,-1.852,8.009)],.047,9)
                tube(s,"wire",[(0,-1.758,8.3),(.43*f,-1.758,8.934),(.646*f,-1.754,8.979)],
                     [.047,.047,.089],8)
        for f in SIDES:
            a,b=sorted((3.267*f,6.97*f))
            string(s,a,b,0 if back else -.647,9.28,.303,.3,border)
            wall_head(s,a,b,0 if back else -.647,9.358,1.217,border,3)
        g0=9.348
        width=7.583
        steps=7
        lift=(16.262-g0)/(steps+1)
        step=width/(steps*2+1)
        d=-.781 if back else -1.547
        stone_gable(s,0,d,width,g0,16.262-g0,.783,k,steps,border)
        for j in range(-5,6):
            n=abs(j)
            z=14.298-lift*n
            x=j*step
            h=.846 if j else 1.466
            arched(s,"quarry",x,d-.088,z-h,step*.82,h,.194,10)
            arch(s,border,x,d-.174,z-.204,.214,.301,.248,12)
            for f in SIDES:
                box(s,border,(x+f*.263,d-.099,z-.189-h*.448),(.082,.11,h*.93))
        if back:
            for r,off,mat in ((.806,.132,"honey"),(.69,.192,"tufa"),(.574,.227,"inside"),(.494,.25,"gesso")):
                rod(s,mat,(0,d-.081,10.915),(0,d-off,10.915),r,48)
            for i in range(12):
                a=tau*i/12
                x=.389*sin(a)
                z=10.915+.389*cos(a)
                oval(s,"cobalt",(x,d-.258,z),(.027,.025,.064),8,5)
            for a,r in ((.378,.304),(2.153,.428)):
                beam(s,"cobalt",(0,d-.279,10.915),(r*sin(a),d-.279,10.915+r*cos(a)),.037,.044)
            rod(s,"gilt",(0,d-.249,10.915),(0,d-.32,10.915),.064,18)
            place(s,lo,0,8.866,pi)
        else:
            strip(s,"shelf",-.423,.423,d-.046,10.918,1.453,.214,.027)
            strip(s,"pane",-.278,.278,d-.168,10.917,1.191,.113,.011)
            place(s,lo,0,0)
    finish(s,"crowstep-gables",root,(*GT,0),E)
    s=skin()
    tent(s,-6.771,6.771,-.214,7.193,9.48,10.011,"verdigris",2.571)
    i=len(s["v"])
    tent(s,-9.253,.922,-3.47,3.47,9.677,15.347,"slate",0.)
    place(s,i,0,0,-E)
    rect(s,"brick",-3.28,1.002,9.24,-3.118,8.903,10.011)
    rect(s,"brick",3.117,.681,9.24,3.28,8.962,10.01)
    for f in SIDES:
        y=f*6.82
        rect(s,"shelf",y-.219,.13,9.417,y+.219,7.488,9.799)
    finish(s,"gate-ridge",root,(*GT,0),E,display_layer="copper")


# Assembly: gate_passage
def gate_passage(root):
    s=skin()
    h=LOW+4.21
    w=2.08
    # Flared reveals leading into a barrel vaulted tunnel.
    wedge_arch(s,0,-2.062,h,2.007,2.736,.587,27)
    astragal(s,"shelf",0,-2.062,h,2.024,.046,40)
    for f in SIDES:
        u,v=sorted((f*2.007,f*2.736))
        for i in range(8):
            z=LOW+.263+i*.526
            strip(s,("shelf","tufa","doorframe")[i%3],u,v,-1.844,z,.516,.431,.012)
        for l in range(4):
            x=f*(3.666-l*.516)
            box(s,"shelf",(x,-1.862,-.992+(l>=2)*.344),(.53,.308,.099),bevel=.017)
        # Each spur splays out from the jamb in plan. Individual dressed
        # stones turn the corner under a lead cap that falls to the road.
        p=len(s["v"])
        for j in range(11):
            u=LOW-.331+j*.583
            box(s,("quartz","tufa","doorframe","grey")[j%4],
                (.986,0,u+.286),(2.087,.788,.575),bevel=.011)
        profile(s,"tufa",0,-.387,[(-.05,-1.859),(2.026,-1.859),(2.026,-1.785),(-.05,-1.079)],.774)
        for j in range(5):
            a=(j+.5)*.431-.058
            z=-1.003-.34*a
            beam(s,"tin",(a-.216,0,z+.073),(a+.216,0,z-.073),.879,.133)
            beam(s,"iron",(a+.213,-.441,z-.019),(a+.213,.441,z-.019),.023,.053)
        place(s,p,f*3.669,-1.502,-pi/2+f*.805)
        arrow(s,2.393*f,-1.714,.278,.289,1.211,"doorframe",False)
        arrow(s,2.409*f,-1.89,-1.784,.134,.476,"doorframe",False)
        box(s,"tufa",(f*2.189,3.49,LOW+1.979),(.316,10.032,4.37))
        for k in range(5):
            y=-1.064+2.252*k
            box(s,"shelf",(f*1.981,y,LOW+2.098),(.261,.342,4.251),bevel=.013)
            box(s,"sunlit",(f*1.985,y,h),(.48,.472,.182),bevel=.016)
        j=len(s["v"])
        timber(s,0,-.082,LOW,1.935,4.147,False,"chestnut")
        place(s,j,f*1.952,1.024,-E*f)
    for i in range(5):
        y=-1.22+i*2.252
        arch(s,"shelf",0,y,h,1.849,2.142,.31,36)
    # Raised oak portcullis. Long bevel-ended palings, cross rails,
    # riveted straps and separate pyramid tips.
    bottom=LOW+4.01
    for i in range(10):
        x=(i-4.5)*.394
        z=h+sqrt(w*w-x*x)
        box(s,"fruitwood",(x,-.846,(z+bottom)*.5),(.387,.136,z-bottom),bevel=.012)
        for f in SIDES:
            box(s,"chestnut",(x+f*.147,-.92,(z+bottom)*.5),(.007,.016,z-bottom))
    for i in range(9):
        x=(i-4)*.393
        z=h+sqrt(w*w-x*x)
        box(s,"oak",(x,-.989,(z+bottom)*.5),(.123,.187,z-bottom),bevel=.012)
        box(s,"iron",(x,-.994,bottom+.111),(.134,.199,.23),bevel=.006)
        loft(s,"iron",[[(x+u,-.994+v,bottom) for u,v in ((.066,.099),(-.066,.099),(-.066,-.099),(.066,-.099))],
                        [(x,-.994,bottom-.184)]],smooth=False)
    for i in range(5):
        z=bottom+.263+i*.43
        width=2*sqrt(w*w-(z-h)**2)
        box(s,"burr",(0,-1.061,z),(width,.139,.131),bevel=.009)
        for j in range(-4,5):
            x=j*.393
            if abs(x)>width/2-.012:continue
            box(s,"iron",(x,-1.131,z),(.143,.036,.142),bevel=.007)
            rod(s,"wire",(x,-1.161,z),(x,-1.206,z),.035,9)
    for i in (2.112,6.597):
        rod(s,"wire",(0,i,h+2.049),(0,i,h+1.583),.029,9)
        drum(s,"bronze",.216,h+1.069,h+1.596,6,(0,i,0))
        drum(s,"ivory",.225,h+1.111,h+1.517,6,(0,i,0))
        for j in range(6):
            x,y,_=radial(j*tau/6,.221,0)
            rod(s,"iron",(x,i+y,h+1.09),(x,i+y,h+1.58),.023,8)
    finish(s,"oak-portcullis",root,(*GT,0),E)
    s=skin()
    for f in SIDES:
        u,v=sorted((f*3.162,f*4.063))
        strip(s,"doorframe",u,v,-1.22,5.24,2.517,.891)
        strip(s,"shelf",u,v,-1.481,6.448,.087,.501,.01)
        p=len(s["v"])
        turn(s,"doorframe",[(0,1.671),(.644,2.245),(.75,2.329),(.774,3.124),(1.063,3.155),
                            (1.064,4.521),(1.273,4.594),(1.273,4.978),(0,4.978)],40)
        battlement(s,1.176,2.228,1.133,9,"doorframe",.535)
        cap_band(s,"grey",1.236,4.314,.21,.193)
        cap_band(s,"shelf",1.284,4.545,.265,.14)
        cone_merlons(s,1.267,4.96,.91,8,"doorframe",.32)
        place(s,p,f*4.106,-1.802)
    strip(s,"doorframe",-4.203,4.203,-1.351,4.807,.775,.681)
    strip(s,"shelf",-4.183,4.183,-1.713,4.141,.141,.224,.014)
    wall_head(s,-3.212,3.212,-2.059,4.772,1.239,"doorframe",6)
    strip(s,"doorframe",-1.318,1.318,-1.864,4.342,2.633,.435,.019)
    strip(s,"shelf",-1.425,1.425,-1.942,5.134,.161,.467,.016)
    wall_head(s,-1.382,1.382,-2.122,5.172,1.436,"doorframe",3)
    for f in SIDES:
        x=f*1.122
        for j in range(4):
            strip(s,"shelf",x-.242,x+.242,-1.872+.052*j,3.072-.161*j,.169,.631,.012)
    for i in range(2):
        tube(s,"shelf",[(1.91*cos(a),-2.003+i*.069,1.11+1.91*sin(a)+.107*i)
                            for a in circle(.294*pi,.706*pi,27)],.104,9)
    strip(s,"grey",-1.304,1.304,-1.859,-.605,.148,.621,.013)
    finish(s,"small-gate-bartizans",root,(*GT,0),E)

# Assembly: portal_arms
def portal_arms(root):
    # Reduced heraldry. Relief modelled against the ashlar plaque.
    s=skin()
    strip(s,"doorframe",-1.211,1.211,-1.728,-.697,2.274,.241,.014)
    strip(s,"grey",-1.176,1.176,-1.871,.461,.152,.423,.011)
    strip(s,"quartz",-1.096,1.096,-1.878,-.889,1.773,.076,.016)
    p=[(-.451,-.776),(-.426,-1.084),(-.359,-1.313),(-.182,-1.541),
       (0,-1.653),(.19,-1.531),(.364,-1.33),(.457,-1.076),(.452,-.776)]
    profile(s,"tufa",0,-1.987,p,.147)
    tube(s,"sunlit",[(x,-1.991,z) for x,z in p+[p[0]]],.018,7)
    rod(s,"shelf",(0,-2.,-1.629),(0,-2.,-.748),.013,7)
    box(s,"shelf",(0,-1.995,-1.067),(.863,.022,.024))
    for j in range(2):
        f=j*2-1
        p0=curve([(f*.347,-2.,-.936+j*-.378),(f*.312,-2.007,-.879+j*-.367),
                  (f*.218,-2.022,-.934+j*-.387),(f*.168,-2.029,-.869+j*-.362)],6)
        tube(s,"sunlit",p0,.021,7)
    q=[(-.221,-.931),(-.211,-1.108),(-.174,-1.188),(-.091,-1.271),(0,-1.302),
       (.086,-1.275),(.169,-1.205),(.214,-1.101),(.22,-.931)]
    profile(s,"shelf",0,-2.078,q,.11)
    tube(s,"sunlit",[(x,-2.075,z) for x,z in q+[q[0]]],.013,7)
    for i in range(4):
        for j in range(3):
            x=-.169+i*.111-.021*j
            z=-.972-.111*j
            if abs(x)>.185-.031*j:continue
            profile(s,"sunlit" if (i+j)%2 else "tufa",x,-2.094,
                    [(-.042,z+.053),(-.043,z-.01),(.034,z-.057),(.043,z+.009)],.016)
    for f in SIDES:
        # Griffin-like scrolls above the two outward facing lions.
        tube(s,"shelf",curve([(f*x,-2.01,z) for x,z in
             ((.097,-.612),(.327,-.568),(.487,-.495),(.492,-.331),(.378,-.291),(.353,-.404))],6),.035,8)
        path=[(.995,-1.594),(.721,-1.196),(.621,-1.061),(.694,-.807),(.759,-.68)]
        tube(s,"shelf",[(f*x,-1.973,z) for x,z in path],[.041,.131,.148,.187,.109],16)
        tube(s,"shelf",curve([(f*x,-1.941,z) for x,z in
             ((.785,-1.402),(1.021,-1.318),(.882,-.876),(1.052,-.726),(1.017,-.649),(.94,-.652))],5),.046,9)
        for j in range(3):
            u=j*.059
            tube(s,"sunlit",curve([(f*x,-1.963,z) for x,z in
                 ((.995,-1.161-u),(.998,-1.023-u),(1.037,-.926-u),(1.068,-.918-u))],5),.018,7)
        for pts in (((.657,-.797),(.464,-.737),(.373,-.736),(.292,-.691)),((.689,-1.161),(.561,-1.414),(.572,-1.543),(.358,-1.609)),
                    ((.681,-1.121),(.893,-1.414),(.986,-1.542),(.811,-1.658))):
            tube(s,"sunlit",curve([(f*x,-2.038,z) for x,z in pts],6),.054,10)
            for j in range(3):
                x,z=pts[-1]
                oval(s,"shelf",(f*(x+.047*j),-2.079,z-.035),(.033,.035,.044),10,6)
        oval(s,"shelf",(f*.725,-2.03,-.697),(.159,.118,.191),18,10,.05)
        oval(s,"sunlit",(f*.647,-2.063,-.597),(.143,.089,.106),18,11)
        oval(s,"shelf",(f*.559,-2.144,-.578),(.081,.057,.066),12,7)
        oval(s,"shelf",(f*.811,-2.037,-.537),(.063,.059,.062),12,8)
        oval(s,"grey",(f*.667,-2.162,-.565),(.027,.018,.023),10,7)
        tube(s,"grey",[(f*.519,-2.178,-.617),(f*.566,-2.188,-.615),(f*.615,-2.159,-.624)],.009,6)
        oval(s,"grey",(f*.501,-2.178,-.553),(.027,.017,.021),10,6)
        for j in range(4):
            for i in range(6-j):
                x=.665+.038*i+.018*j
                z=-.64-.059*j-.039*sin(i*.68)
                tube(s,"sunlit",[(f*(x+.019*cos(a)),-2.147,z+.024*sin(a)-.01*a)
                    for a in circle(0.,1.9*pi,10)],.009,6)
        for k in range(3):
            tube(s,"sunlit",curve([(0,-1.947,-.545),(.123*f,-1.955,-.395),
                 (f*(.046+.072*k),-1.963,-.264),(.026*f,-1.972,-.186)],5),.02,7)
    oval(s,"shelf",(0,-2.011,-.562),(.19,.138,.201),22,13)
    box(s,"sunlit",(0,-2.028,-.438),(.363,.176,.073),bevel=.02)
    for f in SIDES:
        box(s,"quarry",(.089*f,-2.14,-.569),(.068,.026,.017),f*.099)
    for i in range(7):
        oval(s,"shelf",((i-3)*.063,-2.127,-.393),(.027,.033,.029),10,8)
    finish(s,"bavarian-lions",root,(*GT,1.29),E)

# Assembly: flank_towers
def flank_towers(root):
    for f in SIDES:
        s=skin()
        lo=-15.613 if f<0 else -14.41
        turn(s,"grey",[(0,lo),(3.096,lo),(2.857,LOW-1.721),(2.612,LOW+1.38),(2.382,LOW+1.437)],60)
        for j in range(9):
            z=LOW+1.355-j*.557
            cap_band(s,"quartz",2.62+.044*j,z,.11,.079)
        turn(s,"tufa",[(2.483,LOW+1.292),(2.483,8.675),(2.475,9.884),(0,9.884)],72)
        cap_band(s,"shelf",2.68,LOW+1.49,.39,.213)
        # Spiral of narrow, recessed openings around the two stairwells.
        # The narrow slits do not line up at the same height on
        # opposite sides of the stair. The front flight climbs inwards
        # on the north and outwards on the south.
        north=((-4.848,.722),(.416,.722),(5.868,.722),
               (-5.413,-.636),(-.526,-.636),(5.063,-.636))
        south=((-5.476,-.779),(-.062,-.779),(5.119,-.779),
               (-3.105,.772),(2.373,.772),(7.406,.772))
        for z,a in (north if f>0 else south):
            p=len(s["v"])
            arrow(s,0,-.011,z,.438,1.491,"sunlit",False)
            station(s,p,f*a,2.483)
        for z,a in ((-4.703,1.993),(.144,1.993),(5.183,1.993),(-5.704,.063)):
            p=len(s["v"])
            arrow(s,0,-.009,z,.499 if a>1 else .193,1.237 if a>1 else .674)
            station(s,p,f*a,2.482)
        p=len(s["v"])
        lancet(s,0,-.173,4.417,.956,2.226,1,1,"tufa","shelf")
        station(s,p,pi+f*.722,2.482)
        battlement(s,2.916,8.623,1.462,15,"shelf",.62)
        drum(s,"schwangau",2.89,10.11,10.884,60)
        cap_band(s,"tufa",2.951,10.291,.154,.204)
        cone_merlons(s,2.884,10.866,1.052,14,"shelf",.512)
        finish(s,"outer-north-drum" if f>0 else "outer-south-drum",root,(63.18,.515+f*GATE_R,0),E)
        s=skin()
        drum(s,"pitch",2.316,10.681,10.973,30)
        helm(s,0,0,2.406,10.921,14.382,16,"slate")
        spike(s,0,0,14.341,16.406,.028,"tin","tin")
        finish(s,"gatehat-north" if f>0 else "gatehat-south",root,
               (63.18,.515+f*GATE_R,0),E,display_layer="copper")

# Assembly: north_return
def north_return(root):
    s=skin()
    # Three deeply set biphora pairs overlook the lower yard.
    # The outer face is defensive and only has low lights.
    a,b=40.237,55.982
    pitch=(b-a)/5
    rect(s,"quarry",a,12.24,-15.242,63.268,17.51,LOW-.12)
    rect(s,"tufa",a,12.149,LOW-.214,b,17.379,-2.289)
    rect(s,"inside",a,12.913,-2.516,b,16.864,3.28)
    for i in range(5):
        l=a+pitch*i
        x=l+pitch/2
        wall(s,l,l+pitch,12.178,-2.294,3.421,[(x,-1.243,2.302,3.443,2,2)],"schwangau",.788,"shelf")
        box(s,"schwangau",(l+.016,12.161,.637),(.329,.297,5.795),bevel=.018)
        frieze(s,l+.173,l+pitch-.159,12.164,2.613,.414,.119,7,"sunlit",0)
        for f in SIDES:
            x0=x+f*.63
            strip(s,"tufa",x0-.496,x0+.496,12.172,-1.761,.413,.152,.01)
            strip(s,"schwangau",x0-.44,x0+.44,12.093,-1.752,.327,.089,.011)
    string(s,a,b,12.14,-2.286,.264,.243,"tufa")
    string(s,a,b,12.121,3.34,.293,.301,"shelf")
    p=len(s["v"])
    a,b=-61.42,-40.217
    pitch=(b-a)/3
    rect(s,"grey",a,.516,LOW-.3,b,1.31,3.221)
    for i in range(3):
        l=a+i*pitch
        x=l+pitch/2
        wall(s,l,l+pitch,0,LOW-.126,3.429,[(x+f*1.402,-5.947,.774,1.659,1,1)
                for f in SIDES],"tufa",.684,"doorframe")
        box(s,"schwangau",(l+.029,-.031,-2.427),(.371,.283,11.714),bevel=.014)
        frieze(s,l+.164,l+pitch-.167,0,2.466,.619,.131,11,"shelf",.117)
        if i!=1:anchor(s,x,-.021,-2.23,.392)
        if i>0:
            battered(s,l-.377,l+.377,-.074,-15.292,LOW+.413,.64,1.701,"grey")
            strip(s,"tufa",l-.42,l+.42,-.157,LOW+.463,.143,.578,.026)
    string(s,a,b,0,3.324,.276,.281,"tufa")
    place(s,p,0,17.513,pi)
    string(s,40.359,55.769,12.178,-6.99,.166,.144,"grey")
    for j in range(3):
        x=47.39+j*2.875
        arrow(s,x,12.144,-4.538,.32,.621)
    finish(s,"north-gate-gallery",root)
    s=skin()
    # A doorway in the landing cheek, limestone finials and raking blind arcading.
    timber(s,54.971,9.627,LOW+.04,1.279,3.128,True,"walnut",True)
    wedge_arch(s,54.971,9.069,LOW+2.507,.647,.974,.29,13)
    for f in SIDES:
        strip(s,"shelf",54.971+f*.822-.142,54.971+f*.822+.141,9.164,LOW+1.244,2.523,.312,.01)
    for j in range(25):
        x=42.854+j*.453
        z=LOW+(x-42.62)*5.644/11.38+.708
        arched(s,"grey",x,9.144,z-.19,.149,.334,.124,10)
        arched(s,"quarry",x,9.129,z-.166,.092,.273,.068,9)
        if j%5==0:
            box(s,"doorframe",(x,9.229,z-.138),(.132,.15,.597),bevel=.009)
    for j in range(11):
        x0=42.638+j*1.018
        z=LOW+(x0-42.62)*5.644/11.38
        for f in (0,.128):
            beam(s,"doorframe",(x0,9.258,z+.078+f),(x0+1.021,9.258,z+.581+f),.193,.064)
    for j in range(2):
        x=49.142+j*3.083
        box(s,"walnut",(x,8.753,LOW+.477),(2.534,.528,.103),bevel=.017)
        for f in SIDES:
            box(s,"quarry",(x+.887*f,8.749,LOW+.214),(.23,.413,.465),bevel=.017)
        for i in range(3):
            box(s,"chestnut",(x,8.561+.188*i,LOW+.533),(2.57,.167,.037),bevel=.006)
    for f in SIDES:
        rod(s,"spout",(40.752,14.84+f*2.97,LOW),(40.752,14.84+f*2.97,3.513),.084,10)
    finish(s,"lower-landing",root)
    s=skin()
    tent(s,39.894,61.517,11.931,17.795,3.535,4.847,hip=(0,1.688))
    tent(s,56.318,62.812,7.151,14.896,3.636,4.849,"verdigris",2.444)
    tent(s,56.207,62.973,-16.64,-6.115,3.653,4.747,"verdigris",2.551)
    finish(s,"return-roofs",root,display_layer="copper")
    s=skin()
    # South end face, visible from the gorge.
    socle(s,55.978,63.291,-16.474,LOW-5.636,LOW+1.483,.673)
    rect(s,"brick",55.968,-16.517,LOW+1.429,62.068,-16.066,3.541)
    for x in (57.489,59.778):
        arrow(s,x,-16.539,-4.346,.437,1.38)
        lancet(s,x,-16.851,-.102,1.139,2.248,1,1,"brick","doorframe")
        anchor(s,x,-16.567,-1.494,.232)
    for i in range(22):
        box(s,"shelf",(56.169,-16.533,-6.193+i*.436),(.397+(i%2)*.259,.182,.429),bevel=.011)
    frieze(s,55.947,62.,-16.519,2.833,.586,.136,9,"shelf",.184)
    string(s,55.92,62.126,-16.5,3.467,.293,.294,"sunlit")
    finish(s,"torbau-south",root)

# Assembly: viereckturm
def viereckturm(root):
    # Square tower shell, with different opening patterns on each return.
    s=skin()
    r=4.381
    rng=[1883]
    p=[ # south, east, north, west
        [[(.457,1.343,1.408,2.617,2)],[(-1.86,5.981,.716,1.826,1),(2.088,5.972,.682,1.803,1)],
          [(-1.944,10.876,.466,1.188,1)],[(-1.956,15.581,.484,1.293,1),(1.807,15.616,.488,1.291,1)],
          [(.28,20.372,.49,1.31,1)],[(.26,24.55,.456,1.263,1)]],
        [[(-.063,.712,1.433,2.541,2)],[(-.162,5.774,1.441,2.537,2)],
          [(-1.89,10.911,.739,1.611,1),(1.694,11.076,.577,1.491,1)],
          [(1.773,15.411,.531,1.38,1)],[(-1.147,19.929,.541,1.344,1),(1.748,19.931,.521,1.361,1)],
          [(.414,24.244,.537,1.441,1),(2.883,22.431,.422,1.34,1)]],
        [[(-2.175,.656,.607,1.487,1)],[(-2.187,5.362,.563,1.449,1),(.947,5.336,.672,1.601,1)],
          [(-2.154,9.633,.483,1.135,1),(.883,10.813,1.429,1.711,2)],
          [(-2.147,12.899,.485,1.362,1),(.388,15.497,.435,1.407,1),(1.166,15.497,.443,1.407,1)],
          [(-2.119,17.483,.483,1.399,1),(.388,19.842,.435,1.448,1),(1.166,19.842,.454,1.45,1)],
          [(-1.482,23.028,.477,1.476,1),(.312,25.114,.426,.783,1)]],
        [[(1.739,.873,.638,1.438,1)],[(1.72,5.67,.637,1.471,1)],[(-2.167,10.584,.529,1.408,1)],
          [(1.74,15.13,.497,1.471,1)],[(-1.828,19.961,.513,1.433,1)],[(1.792,23.245,.526,1.34,1)]]]
    for j in range(4):
        first=len(s["v"])
        q=[]
        if j==1:q=[(.534,LOW+.018,1.566,3.501,0,1),(.554,-2.148,1.09,1.894,1,1)]
        if j==2:q=[(-1.991,-7.561,1.638,2.463,2,1),(-2.002,-2.855,1.571,2.478,2,1),(.975,-2.768,.663,1.341,1,1)]
        wall(s,-r,r,0,LOW-.681,-3.686,[w0 for w0 in q if w0[1]<-3.69],"tufa",.796,"shelf")
        wall(s,-r,r,0,-3.686,.011,[w0 for w0 in q if w0[1]>-3.69],"tufa",.796,"shelf")
        if j==1:timber(s,.534,.124,LOW,1.445,3.459,True,"oak",True)
        for i,entries in enumerate(p[j]):
            if j==2:
                limits=(0,4.89,9.502,12.764,17.268,22.212,28.749)
            else:
                limits=(0,4.89,9.77,14.54,19.317,22.212,28.749)
            lo,hi=limits[i:i+2]
            k=("shelf","schwangau","schwangau","tufa","tufa","tufa")[i]
            wall(s,-r,r,0,lo,hi,[(x,z,w,h,l,2 if w>1 else 1) for x,z,w,h,l in entries],k,.81,"sunlit")
            # Upper courses are quarry-faced. Stop every stone at the
            # reveals, including the paired north windows on the stair.
            rows=round((hi-lo)/(.367 if 1<i<5 else .456))
            pitch=(hi-lo)/rows
            for row in range(rows):
                Z=lo+(row+.5)*pitch
                x0=-r
                gaps=[]
                for x,z,w,h,l in sorted(entries):
                    if Z+pitch/2<z-.161 or Z-pitch/2>z+h+.173:continue
                    left=x-w*.5-.139
                    if x0<left:gaps.append((x0,left))
                    x0=x+w*.5+.139
                if x0<r:gaps.append((x0,r))
                for lft,last in gaps:
                    x=lft
                    while x<last-.062:
                        w=sample(rng,.533,1.019)*(.58 if x==lft and row%2 else 1.)
                        if last-x<w+.221:w=last-x
                        y=-.016 if 1<i<5 else -.006
                        y+=sample(rng,-.009,.004)
                        mat=("tufa","tufa","grey","doorframe","schwangau")[int(sample(rng,0,4.997))]
                        if not 1<i<5:mat=("schwangau","tufa","sunlit")[int(sample(rng,0,2.998))]
                        rect(s,mat,x+.009,y,Z-pitch*.478,x+w-.009,.081,Z+pitch*.478,
                             min(.022,w*.138) if 1<i<5 else .009)
                        x+=w
        string(s,-r-.068,r+.068,0,9.393 if j==2 else 9.774,.153,.135,"shelf")
        if j==2:
            socle(s,-r,r,0,-14.682,LOW-.557,.914)
            for x in (-2.849,2.784):
                battered(s,x-.51,x+.51,-.112,-14.133,.218,.42,.817,"quartz",.272)
                strip(s,"shelf",x-.558,x+.558,-.157,.232,.176,.754,.026)
        place(s,first,0,0,j*E)
        # Offset the openings onto the exterior after the local work.
        place(s,first,*moved((0,0),0,-r,j*E))
    rect(s,"quarry",-r,-r,-15.223,r,r,LOW-.667)
    rect(s,"inside",-3.69,-3.69,LOW-.68,3.69,3.69,28.133)
    finish(s,"square-tower-shaft",root,(*SQ,0))
    s=skin()
    # Twelve deep pointed openings. In plan, each tapered projection
    # meets the next on the diagonal and carries a walkable ledge.
    a=5.303
    step=2*a/3
    for i in range(4):
        first=len(s["v"])
        for j in (-1,0,1):
            x=j*step
            for f in SIDES:
                x0=x+f*1.227
                x1=x+f*step*.5
                bevel=len(s["v"])
                u,v=sorted((x0,x1))
                rect(s,"tufa",u,-a,22.808,v,-r+.14,25.948)
                rect(s,"tufa",u,-a,25.944,v,-r+.14,29.057)
                for n in range(bevel,len(s["v"])):
                    X,Y,T=s["v"][n]
                    if T<23.68:
                        X=X*r/a
                        Y+=a-r+.023 if Y<-r else .053
                    s["v"][n]=(X,Y,T)
                # Two-centre arch generated by eccentric circular arcs.
                rise=1.672
                radius=(rise*rise+1.227**2)/(2*1.227)
                gap=radius-1.227
                angles=circle(0,acos(gap/radius),18)
                for p,q in zip(angles,angles[1:]):
                    X=x+f*(radius*cos(p)-gap)
                    U=x+f*(radius*cos(q)-gap)
                    z=25.921+radius*sin(p)
                    t=25.921+radius*sin(q)
                    profile(s,"doorframe",0,-a,[(X,z),(X,29.048),(U,29.048),(U,t)][::f],a-r+.078)
                    profile(s,"shelf",0,-a-.043,[(X,z),(x+f*((radius+.21)*cos(p)-gap),z+.21*sin(p)),
                            (x+f*((radius+.21)*cos(q)-gap),t+.21*sin(q)),(U,t)][::f],.137)
        # A splayed corner block closes the return of the arch recess
        # at the diagonal. The straight barrel terminates before it.
        loft(s,"tufa",[[(u,-v,h) for u,v in ((4.301,4.301),(4.301,t),(t,t),(t,4.301))]
            for h,t in ((22.796,4.377),(25.918,5.006),(28.868,5.006))],smooth=False,caps=True)
        strip(s,"schwangau",-a,a,-a+.251,29.118,.834,.533)
        string(s,-a-.141,a+.141,-a,29.486,.223,.177,"sunlit")
        strip(s,"tin",-a-.246,a+.246,-a+.137,29.622,.083,.893,.013)
        place(s,first,0,0,i*E)
    rect(s,"pitch",-a+.14,-a+.14,28.57,a-.138,a-.138,28.845)
    # Short weathered projecting waterspouts.
    for sign in SIDES:
        for f in SIDES:
            x=sign*5.017
            beam(s,"grey",(x,5.111*f,28.446),(x,6.298*f,28.334),.276,.214)
            box(s,"shelf",(x,f*6.301,28.309),(.337,.341,.341),bevel=.067)
    finish(s,"twelve-pointed-machicolations",root,(*SQ,0))

# Assembly: square_lantern
def square_lantern(root):
    s=skin()
    # The crenellations of this turret are covered by the conical
    # cap. Slots under the eaves remain open to the shadowed roof.
    drum(s,"tufa",3.621,28.659,35.118,80)
    for i in range(15):
        cap_band(s,"grey",3.631,29.014+.408*i,.041,.024,80)
    for i in range(9):
        j=len(s["v"])
        lancet(s,0,-.168,29.369,.759,1.713,1,1,"tufa","shelf")
        arrow(s,0,-.028,32.564,.744,.439,"tufa",False)
        station(s,j,(i+.067)*tau/9,3.62)
    cap_band(s,"shelf",3.821,34.04,.269,.183,80)
    cap_band(s,"grey",3.997,34.253,.457,.3,80)
    battlement(s,4.253,34.147,1.941,18,"schwangau",.734)
    drum(s,"shelf",4.242,36.074,37.227,90)
    cap_band(s,"tufa",4.296,36.472,.244,.183,72)
    drum(s,"vault",3.522,37.036,39.392,64)
    for i in range(18):
        a=(i+.153)*tau/18
        b=(i+.847)*tau/18
        turn(s,"tufa",[(3.427,37.192),(4.239,37.192),(4.239,39.459),(3.427,39.459)],7,arc=(a,b))
        for c,f in ((a,-1),(b,1)):
            solid(s,"schwangau",[radial(c,r,z) for r,z in
                 [(3.427,37.192),(4.239,37.192),(4.239,39.459),(3.427,39.459)][::f]])
    finish(s,"lookout-above-square",root,(*SQ,0))
    s=skin()
    helm(s,0,0,4.464,39.361,44.035,18,"slate",ogee=.652)
    for z,r in ((39.678,4.347),(40.063,3.532)):
        ring(s,"fold",r,z,.041,18,7)
    turn(s,"tin",[(.151,43.717),(.152,44.296),(.083,44.448),(.069,44.673)],18)
    oval(s,"wire",(0,0,44.727),(.269,.269,QUAD-44.727),24,16)
    finish(s,"square-tower-bellcast",root,(*SQ,0),display_layer="copper")

# Assembly: rittersaal_gang
def rittersaal_gang(root):
    s=skin()
    a,b=-12.843,31.896
    # North gallery, two unequal floors recessed into the upper ward.
    # Buttresses and low windows are aligned to the palace grid.
    rect(s,"grey",a,9.392,LOW-3.078,b,13.14,-.124)
    rect(s,"inside",a,9.863,-.137,b,13.107,4.64)
    slots=[(u,.873,.947,2.338,1,1) for u in (-10.16,-6.92,-3.34,3.385,6.826,13.742,17.241,20.622,24.064,27.524,30.681)]
    slots.extend([(10.212,.027,1.523,3.483,0,1)])
    wall(s,a,b,9.318,-.172,H1-.029,slots,"tufa",.653,"sunlit")
    for x in (10.212,):timber(s,x,9.507,.043,1.476,3.276,True,"walnut",True)
    for j in range(9):
        x=4.991+3.482*j
        battered(s,x-.258,x+.258,9.064,-.062,2.861,.57,.393,"tufa",.124)
        strip(s,"shelf",x-.311,x+.311,9.096,2.831,.186,.682,.018)
        beam(s,"sunlit",(x,8.757,2.886),(x,9.336,3.141),.603,.128)
        strip(s,"quartz",x-.361,x+.361,8.851,.419,.187,.493,.017)
    string(s,a,b,9.316,.272,.202,.17,"tufa")
    string(s,a,b,9.282,H1-.167,.354,.358,"shelf")
    rect(s,"gravel",a,9.354,H1-.321,b,13.721,H1-.061)
    for i in range(65):
        x=a+(i+.5)*(b-a)/65
        rect(s,"grey" if i%3 else "shelf",x-.339,9.549,H1-.112,x+.338,13.231,H1+.011)
    finish(s,"gallery-buttresses",root)
    s=skin()
    # High paired lights: each semicircular opening has a pair of
    # smaller arches, a central marble shaft, separate cill and caps.
    N=13
    w=(b-a)/N
    for i in range(N):
        l=a+i*w
        x=l+w/2
        t=H1+1.068
        z=8.034
        r=1.284
        if i==1:
            spring(s,"schwangau",x,9.306,8.014,9.799,r*2,.59,26)
            for f in SIDES:
                L,R=sorted((x+f*r,x+f*w*.5))
                rect(s,"schwangau",L,9.302,H1-.021,R,9.891,9.773)
                pier(s,"tufa",x+f*1.248,9.318,H1,3.162,.148,16,"shelf",True)
            arch(s,"shelf",x,9.178,8.014,r-.062,r+.235,.233,23)
            continue
        rect(s,"schwangau",l,9.306,H1-.126,l+w,9.891,t)
        for f in SIDES:
            l0,l1=sorted((x+f*r,x+f*w/2))
            rect(s,"schwangau",l0,9.302,t,l1,9.89,9.801)
            X=x+f*.631
            pier(s,"tufa",x+f*1.205,9.518,t,z-t-.12,.113,14,"sunlit",True)
            spring(s,"shelf",X,9.479,z-.187,8.702,1.269,.241,14)
            arch(s,"doorframe",X,9.384,z-.187,.575,.733,.373,19)
            astragal(s,"sunlit",X,9.345,z-.187,.582,.041,20)
        arched(s,"shelf",x,9.481,8.686,2.247,.692,.267,20,.586)
        rod(s,"tufa",(x,9.437,8.938),(x,9.592,8.938),.226,16)
        rod(s,"grey",(x,9.399,8.938),(x,9.602,8.938),.146,16)
        spring(s,"schwangau",x,9.301,z,9.804,2*r,.589,26)
        arch(s,"sunlit",x,9.235,z,r-.056,r+.16,.23,24)
        wedge_arch(s,x,9.208,z,r+.032,r+.183,.111,16)
        pier(s,"schwangau",x,9.546,t-.017,z-t-.156,.129,16,"sunlit",True)
        strip(s,"shelf",x-r-.173,x+r+.173,9.377,t-.013,.145,.899,.009)
        for j in range(7):
            u=x+(j-3)*.348
            arched(s,"inside",u,9.268,t-.679,.27,.429,.153,10)
            arch(s,"sunlit",u,9.224,t-.396,.133,.198,.161,10)
        box(s,"schwangau",(l,9.382,7.581),(.234,.367,4.341),bevel=.021)
        for side in SIDES:
            pier(s,"doorframe",l+.032,11.51+side*1.389,H1,3.577,.127,14,"sunlit",False)
        q=len(s["v"])
        arch(s,"shelf",0,-.087,8.407,1.383,1.607,.247,23)
        place(s,q,l,11.51,E)
    string(s,a,b,9.319,9.748,.221,.286)
    rect(s,"inside",a,9.493,9.788,b,13.934,10.027)
    finish(s,"upper-bifora",root)
    s=skin()
    # Flight to the service doorway. The upper landing also reaches
    # the gallery through an opening in its low rail.
    flight(s,4.178,7.559,E,2.856,9.447,0,H1,29)
    rect(s,"tufa",-12.747,5.883,-.161,-5.256,9.441,H1-.018)
    for i in range(10):
        rect(s,"grey",-12.705+i*.742,5.959,H1-.118,-11.972+i*.742,9.29,H1+.016)
    pathcap(s,[(-12.74,6.032),(-5.215,6.032)],H1-.014,.862,.375)
    for i in range(4):
        x=-11.781+i*1.84
        box(s,"doorframe",(x,5.842,H1+.417),(1.696,.106,.583),bevel=.013)
        for j in range(5):
            arched(s,"tufa",x+(j-2)*.298,5.783,H1+.221,.267,.418,.087,8)
    for i in range(3):
        x=-11.536+i*2.949
        pil=-11.814+i*3.007
        battered(s,pil-.248,pil+.248,5.607,-.062,3.739,.421,.113,"tufa",.05)
        strip(s,"sunlit",pil-.387,pil+.387,5.713,3.756,.144,.669,.017)
    for x in (-10.731,-7.339):
        lancet(s,x,5.571,.629,1.266,2.386,1,2,"tufa","shelf")
    # The thin cantilever projects from an iron bracket over the landing.
    for y in (5.241,8.638):
        beam(s,"iron",(-12.677,y,9.229),(-10.463,y,9.229),.088,.107)
        beam(s,"iron",(-12.659,y,8.249),(-10.848,y,9.235),.061,.057)
        beam(s,"wire",(-12.659,y,8.249),(-11.68,y,9.229),.056,.052)
    box(s,"tin",(-11.714,7.113,9.357),(2.454,4.64,.111),bevel=.013)
    finish(s,"upper-court-steps",root)
    s=skin()
    tent(s,15.668,32.584,9.041,14.125,9.981,11.712,"slate",(.124,.082))
    tent(s,-13.233,-5.212,9.007,14.154,10.024,11.798,"slate",.082)
    finish(s,"gallery-roofs",root,display_layer="copper")

# Assembly: ritterhaus
def ritterhaus(root):
    s=skin()
    # Outer return of the corridor. The centre is hidden behind
    # the transverse wing, its rooms and the two staircases.
    p=len(s["v"])
    a,b=-31.893,12.844
    for x,u in ((a,-16.918),(7.391,b)):
        n=4 if u<0 else 2
        w=(u-x)/n
        wall(s,x,u,0,LOW-.311,-.014,[(x+(i+.43)*w,-5.014,.699,1.881,1,1)
                       for i in range(n)],"grey",.746,"shelf")
        wall(s,x,u,0,-.014,H1,[(x+(i+.45)*w,1.016,.736,2.203,1,1)
                       for i in range(n)],"tufa",.759,"shelf")
        wall(s,x,u,0,H1,9.927,[(x+(i+.5)*w,H1+.652,1.734 if i==1 else .834,2.511,2 if i==1 else 1,2)
                       for i in range(n)],"schwangau",.792,"shelf")
        frieze(s,x,u,0,9.148,.674,.162,n*5,"shelf",.092)
        string(s,x,u,0,9.814,.247,.272)
        for i in range(n-1):
            anchor(s,x+(i+1)*w,-.062,4.523,.318)
        strip(s,"shelf",x,u,.027,-.104,.228,.44,.012)
        strip(s,"grey",x,u,.129,LOW-2.793,5.046,.844)
    r=-26.142
    strip(s,"shelf",r-1.01,r+1.01,-.256,5.447,.141,.872,.014)
    for j in range(5):
        strip(s,"shelf",r-.888+j*.399,r-.736+j*.399,-.246,5.247,.431,.597,.023)
    rect(s,"inside",-16.936,-.21,-12.411,7.404,.646,11.384)
    place(s,p,0,13.899,pi)
    # Two lower lean-to roofs. One sits against the base of the square tower.
    for x,u,d,y in ((24.538,31.731,13.815,18.237),(-14.751,-9.415,13.754,17.773)):
        p=len(s["v"])
        h=.974 if x>0 else -2.273
        w=u-x
        socle(s,-w,0,0,-12.98,h-6.519,.574)
        rect(s,"tufa",-w,.534,-10.443,0,y-d,h)
        for t0,t1 in ((h-6.582,h-3.297),(h-3.297,h-.019)):
            wall(s,-w,0,0,t0,t1,[(w*-.221,t0+.591,.471,1.294,1,1),
                      (w*-.636,t0+.594,1.075 if t0>h-4 else .432,1.433,2 if t0>h-4 else 1,1)],"tufa",.615)
        string(s,-w,0,0,h,.192,.167,"shelf")
        place(s,p,x,y,pi)
        tent(s,x-.153,u+.167,d-.151,y+.178,h+.08,h+2.812,hip=(w*.42,.15),ridge=d-.079)
    finish(s,"northern-lower-blocks",root)
    s=skin()
    # The sightline between the square tower and the main north wing.
    for x,u,y,z in ((-9.492,-3.447,18.,10.827),(-3.45,.615,21.936,13.187),(10.923,13.135,18.977,14.129),
                    (13.135,17.095,18.386,13.209)):
        p=len(s["v"])
        n=u-x
        battered(s,-n,.0,0,-14.867,-2.961,y-13.039,.753,"quartz")
        rect(s,"tufa",-n,.712,-3.291,0,y-13.131,z-.131)
        if x<-8:
            wall(s,-n,0,-.036,-3.024,1.816,[(-n*.78,-2.041,1.764,1.756,3,1),
                       (-n*.242,-1.768,.509,1.401,1,1)],"grey",.814)
            wall(s,-n,0,0,1.816,5.674,[(-n*.5,2.376,2.478,2.202,3,1)],"tufa",.733)
            wall(s,-n,0,0,5.674,z,[(-n*.5,6.854,2.591,2.863,3,2)],"schwangau",.766)
            anchor(s,-n*.52,-.038,5.483,.388)
        else:
            for height,h in ((-3.014,1.83),(1.83,6.121),(6.121,10.172),(10.172,z)):
                wall(s,-n,0,0,height,h,[(-n*.5,height+.71,.736 if n>3 else .424,
                    min(h-height-.894,1.971),1,1)],"schwangau" if h>2 else "grey",.768,"sunlit")
            string(s,-n,0,0,10.119,.256,.246,"shelf")
        string(s,-n,0,0,z,.247,.318,"sunlit")
        wall_head(s,-n-.142,.151,-.089,z+.067,1.049,"shelf",max(3,round(n/.97)))
        for f in SIDES:
            l=-n if f<0 else 0
            box(s,"schwangau",(l,.367,(z-3)*.5),(.224,.957,z+3.017))
            if x>0 or f<0:
                box(s,"grey",(l,.27,-4.993),(.174,1.126,4.141))
        place(s,p,x,y,pi)
        box(s,"tin",((u+x)/2,(y+10.173)/2,z-.063),(u-x,y-10.11,.143))
    finish(s,"knight-returns",root)
    s=skin()
    # North gable with two canting buttresses extending down the crag.
    x=.495
    u=10.937
    y=22.798
    width=u-x
    p=len(s["v"])
    r=width/2
    socle(s,-r,r,0,-14.913,-8.078,.887)
    wall(s,-r,r,0,-8.081,-3.527,[(i*2.589,-6.221,.614,1.352,1,1) for i in (-1,0,1)],"grey",.923,"shelf")
    wall(s,-r,r,0,-3.527,-.015,[(-2.447,-2.937,.525,1.213,1,1),(.229,-2.861,.517,1.192,1,1),
                 (2.396,-2.872,1.055,1.248,2,1)],"grey",.929,"shelf")
    string(s,-r,r,0,-.03,.263,.211,"tufa")
    wall(s,-r,r,0,0.,4.139,[(i*2.619,1.011,.746,1.837,1,1) for i in (-1,0,1)],"tufa",.911,"shelf")
    wall(s,-r,r,0,4.139,10.221,[(0,5.928,2.347,2.802,2,2)]+
            [(f*2.613,5.877,.729,2.247,1,1) for f in SIDES],"schwangau",.888,"sunlit")
    wall(s,-r,r,0,10.221,16.158,[(i*2.617,10.689,1.815,2.63,2,2) for i in (-1,0,1)],
            "schwangau",.866,"sunlit")
    for f in SIDES:
        anchor(s,f*2.613,-.041,4.923,.388)
        z=f*(r-.373)
        battered(s,z-.318,z+.318,-.137,-14.936,6.376,.511,1.424,"tufa",.419)
        strip(s,"tufa",z-.321,z+.32,-.139,6.448,.221,.475,.021)
        strip(s,"sunlit",z-.384,z+.38,-.138,6.573,.131,.535,.019)
    frieze(s,-1.377,1.377,0,5.359,.314,.121,7)
    string(s,-r,r,0,10.335,.286,.392,"shelf")
    string(s,-r,r,0,16.061,.273,.328,"shelf")
    stone_gable(s,0,-.036,width+.307,16.141,5.848,.717,"schwangau")
    for R,k,Y in ((.53,"shelf",-.086),(.411,"grey",-.146),(.346,"vault",-.161)):
        rod(s,k,(0,Y,18.111),(0,.016,18.111),R,36)
    for i in range(6):
        a=i*pi/6
        rod(s,"wire",(.34*cos(a),-.185,18.111+.34*sin(a)),(-.34*cos(a),-.185,18.111-.34*sin(a)),.019,6)
    place(s,p,(u+x)/2,y,pi)
    rect(s,"tufa",x+.174,9.823,-12.267,u-.154,y-.791,H1)
    rect(s,"inside",x+.247,13.121,H1-.094,u-.259,y-.773,15.948)
    for f in SIDES:
        q=len(s["v"])
        wall(s,-4.768,4.768,0,-11.,.437,(), "grey",.527)
        for z in (.431,5.328,10.279):
            wall(s,-4.768,4.768,0,z,16.153 if z>10 else z+5.021,[(a,z+.982,.971,2.363,1,1)
                 for a in (-3.243,.147,3.174)],"tufa",.547,"shelf")
        string(s,-5.558,5.558,0,10.314,.241,.221)
        place(s,q,x if f<0 else u,y-4.768,E*f)
    finish(s,"rittersaal-north",root)

# Assembly: ritterdach
def ritterdach(root):
    s=skin()
    x=5.716
    # The small gable faces the court above the two-storey arcade.
    wall(s,.529,10.914,9.618,9.873,16.165,
         [(x+2.739*i,11.391,1.782,2.872,2,2) for i in (-1,0,1)],"schwangau",.87,"sunlit")
    string(s,.443,10.998,9.561,10.451,.286,.235,"shelf")
    stone_gable(s,x,9.555,10.652,16.149,5.849,.703)
    for i in range(-3,4):
        h=20.551-abs(i)*.978
        if abs(i)<2:
            arched(s,"grey",x+i*.93,9.483,16.969,.812,h-16.969,.176,12)
            arch(s,"shelf",x+i*.93,9.416,h-.405,.401,.517,.199,14)
    rect(s,"schwangau",-.282,10.11,9.913,11.74,12.567,15.918)
    wall(s,-5.503,.476,9.663,9.981,13.045,[(-2.917,10.41,2.082,2.096,2,1)],"shelf",.666,"sunlit")
    wall(s,10.868,16.241,9.663,9.953,13.061,[(13.138,10.211,2.227,2.327,2,1)],"shelf",.668,"sunlit")
    for x0,x1 in ((-5.564,.596),(10.73,16.371)):
        wall_head(s,x0,x1,9.544,13.014,.862,"sunlit",6)
        string(s,x0,x1,9.553,13.01,.199,.152)
    finish(s,"ritter-inner-gable",root)
    s=skin()
    p=len(s["v"])
    tent(s,-22.773,-9.702,-5.462,5.462,16.194,21.958,hip=0.)
    place(s,p,x,0,-E)
    tent(s,-3.998,.914,9.836,21.893,13.332,16.907,hip=(2.13,0.))
    tent(s,10.571,16.956,9.814,18.587,13.453,16.976,hip=(0.,2.554))
    tent(s,-9.564,-3.193,10.24,17.724,10.868,12.117,hip=2.013)
    for y in (9.837,22.499):
        box(s,"shelf",(x,y,22.239),(.719,.667,.539),bevel=.036)
        rod(s,"tufa",(x,y-.321,22.427),(x,y+.321,22.427),.342,24)
        for f in SIDES:
            u=x+f*5.351
            box(s,"shelf",(u,y,16.423),(.691,.785,.711),bevel=.028)
            rod(s,"sunlit",(u,y-.38,16.748),(u,y+.38,16.748),.343,24)
    finish(s,"knights-ridge",root,display_layer="copper")

# Assembly: ritterstiege
def ritterstiege(root):
    s=skin()
    # Circular subsidiary stair winding beside the north bay.
    turn(s,"grey",[(0,-14.538),(2.763,-14.538),(2.163,-2.877),(2.111,0),(0,0)],52)
    drum(s,"schwangau",2.066,-.021,21.886,54)
    for i in range(17):
        a=(.871*i+2.616)%tau
        if a>4.174 or a<.795:continue
        p=len(s["v"])
        z=-7.038+1.664*i
        if z<0:
            arrow(s,0,-.014,z,.35,1.012)
        else:
            lancet(s,0,-.167,z,.492,1.516,1,1,"schwangau","shelf")
        station(s,p,a,2.363 if z<0 else 2.066)
    cap_band(s,"shelf",2.176,10.386,.202,.149)
    cap_band(s,"grey",2.139,20.957,.16,.144)
    battlement(s,2.484,20.961,1.338,15,"tufa",.569)
    drum(s,"shelf",2.451,22.341,23.076,54)
    drum(s,"vault",1.819,22.688,24.256,48)
    for j in range(14):
        a=(j-.352)*tau/14
        b=(j+.352)*tau/14
        turn(s,"schwangau",[(1.717,23.051),(2.454,23.051),(2.448,24.242),(1.717,24.242)],4,arc=(a,b))
        for i in (a,b):
            solid(s,"shelf",[radial(i,t,h) for t,h in
              [(1.717,23.051),(2.454,23.051),(2.448,24.242),(1.717,24.242)][::1 if i==b else -1]])
    finish(s,"ritter-stair",root,(*K,0))
    s=skin()
    helm(s,0,0,2.614,24.201,27.668,16,"slate",ogee=.792)
    spike(s,0,0,27.574,28.453,.029,"wire","tin")
    oval(s,"tin",(0,0,28.201),(.131,.131,.152),16,9)
    finish(s,"ritter-spire",root,(*K,0),display_layer="copper")

# Assembly: kemenate
def kemenate(root):
    s=skin()
    # North elevation. Draw with the observer facing south so the
    # left (east) side steps in at the corner of the Kemenate.
    x=.782
    for j in range(-2,3):
        u=-x+j*4.467
        a,b=u-2.234,u+2.234
        y=-.921 if j==0 else 0
        if j==0:
            wall(s,a,b,y,-.282,5.027,[(u,.504,1.644,3.524,0,1)],"tufa",1.829)
            casing(s,u,y,.531,1.644,3.563,True)
            timber(s,u,y+.159,.522,1.611,3.475,True,"chestnut",True)
            for f in SIDES:
                for h in (1.082,2.277,3.066):
                    tube(s,"iron",[(u+f*(.523+.188*cos(t)),y+.03,h+.129*sin(t))
                                     for t in circle(-.2,pi*1.683,18)],.024,6)
            for i in range(3):
                box(s,"grey",(u,y-.873+i*.364,.086+i*.165),(3.661-i*.351,1.031,.176),bevel=.013)
        else:
            wall(s,a,b,y,-.217,5.023,[(u,1.785,.984,2.197,1,1)],"tufa",.811)
        for f in SIDES:
            X=u+f*1.934
            strip(s,"sunlit",X-.053,X+.053,y,7.493,4.751,.254,.009)
        strip(s,"shelf",a,b,y,1.388 if j else 4.916,.139,.317,.016)
        j0=5.927 if j else 5.091
        wall(s,a,b,y,5.022,10.099,[(u,j0,2.303,2.764 if j else 3.669,2,2)],
              "schwangau",1.829 if not j else .791,"shelf")
        if j:
            for f in SIDES:
                X=u+.668*f
                pier(s,"sunlit",X,y-.024,10.925,1.689,.076,12,"shelf",True)
                q=u+f*.664
                for h in (5.421,8.914):
                    frieze(s,q-.618,q+.618,y-.026,h,.388,.112,4,"sunlit",0)
                    for t in SIDES:
                        strip(s,"sunlit",q+t*.621-.039,q+t*.621+.039,y,h-.094,.544,.163)
            string(s,a,b,y,5.009,.233,.239,"shelf")
        string(s,a,b,y,10.027,.261,.269,"shelf")
        wall(s,a,b,y,10.096,14.513,[(u,10.986,1.422 if j else 2.597,2.351 if j else 2.756,
                  1 if j else 2,2)],"schwangau",1.892 if not j else .752,"sunlit")
        string(s,a,b,y,10.873,.133,.194)
        if j:
            string(s,a,b,y,14.375,.229,.25,"sunlit")
            strip(s,"tufa",a,b,y+.108,14.738,.493,.239)
            cubes(s,"shelf",a,b,y-.074,14.749,.469,.271,6)
            strip(s,"tin",a-.085,b+.085,y,15.004,.092,.549,.013)
    for i in range(6):
        m=-x+(i-2.5)*4.467
        y=-.941 if i in (2,3) else -.016
        box(s,"schwangau",(m,.497+y*.447,7.344),(.729,1.431-y,15.109),bevel=.014)
        battered(s,m-.366,m+.366,y-.182,-.133,1.913,.539,.137,"tufa",.119)
        for z in (1.448,5.012,9.991,10.911,14.414):
            strip(s,"shelf",m-.413,m+.413,y-.156,z,.231,.427,.019)
        towerhead(s,m,y+.075,14.765,.781,.97)
    stone_gable(s,-x,-.956,4.987,14.414,3.978,.996,"schwangau",faceband="shelf")
    for i in range(-4,5):
        a=-x+i*.456
        z=17.116-.563*abs(i)
        arched(s,"tufa",a,-1.013,z-.522,.414,.602,.078,10)
        arch(s,"sunlit",a,-1.073,z-.081,.171,.248,.149,13)
        for f in SIDES:
            box(s,"sunlit",(a+.194*f,-1.022,z-.301),(.083,.127,.413))
    towerhead(s,-x,-.431,18.153,.548,.628)
    finish(s,"kemenate-courtyard",root,(0,-8.413,0),pi)
    s=skin()
    # Twin arches on a shallow balcony; the side arches look along
    # the gallery. The consoles diminish towards the masonry.
    for i in range(3):
        if i!=1:console(s,(i-1)*1.402,-.909,4.939,1.161,.289,1.048)
    box(s,"shelf",(0,-1.642,5.031),(3.997,1.712,.281),bevel=.036)
    strip(s,"tufa",-2.048,2.048,-2.454,5.121,.165,.251,.027)
    parapet(s,-1.889,1.889,-2.521,5.168,.808,12)
    for f in SIDES:
        j=len(s["v"])
        parapet(s,-.643,.643,0,5.167,.808,5)
        place(s,j,1.901*f,-1.629,E*f)
        pier(s,"tufa",f*1.811,-1.107,6.014,1.638,.102,17,"sunlit",True)
        j=len(s["v"])
        spring(s,"schwangau",0,0,7.637,8.836,1.227,.303,18)
        arch(s,"shelf",0,-.081,7.637,.527,.694,.232,21)
        place(s,j,1.917*f,-1.727,E*f)
    for i in range(3):
        pier(s,"schwangau",(i-1)*1.708,-2.317,5.996,1.686,.106,18,"sunlit",True)
    for i in (-1,1):
        x0=i*.856
        spring(s,"schwangau",x0,-2.487,7.639,8.897,1.715,.413,23)
        arch(s,"doorframe",x0,-2.554,7.639,.765,.959,.193,24)
        astragal(s,"sunlit",x0,-2.564,7.645,.777,.037,21)
        astragal(s,"sunlit",x0,-2.532,7.645,.951,.029,23)
    tent(s,-2.064,2.064,-2.632,-.789,8.977,9.574,"slate",hip=0.,ridge=-.817)
    finish(s,"bogenbalkon",root,(x,-8.413,0),pi)

# Assembly: east_bower
def east_bower(root):
    s=skin()
    # Projecting central two-light pair, with the narrow light in
    # the recessed northern return visible only on an oblique view.
    t=-13.619
    a,b=-4.739,4.978
    for i,(l,r,y) in enumerate(((a,-2.683,.932),(-2.683,2.627,0.),(2.627,b,.91))):
        for lo,hi in ((-.137,5.032),(5.032,10.07),(10.07,14.535)):
            z=lo+(1.54 if lo<1 else .931)
            w=2.463 if i==1 else .794
            h=2.727 if i==1 else 2.221
            entry=[((r+l)*.5,z,w,h,2 if i==1 else 1,2)]
            wall(s,l,r,y,lo,hi,entry if i==1 else [],"schwangau" if lo>0 else "tufa",1.138,"sunlit")
            if i==1 and lo>1:
                for f in SIDES:
                    x=f*.586
                    frieze(s,x-.494,x+.494,y,z-.401,.308,.093,5,"sunlit",0)
                    if lo<7:frieze(s,x-.494,x+.494,y,z+2.752,.296,.097,5,"sunlit",0)
            string(s,l,r,y,hi,.282,.226,"shelf")
        strip(s,"shelf",l,r,y,.757,.163,.421,.014)
        if i!=1:
            cubes(s,"shelf",l,r,y-.03,14.776,.339,.231,5)
            strip(s,"tin",l,r,y,14.996,.129,.417,.014)
    for u,y in ((a,.922),(-2.642,0.),(2.628,0.),(b,.896)):
        strip(s,"schwangau",u-.277,u+.277,y+.434,7.247,14.674,1.058,.019)
        towerhead(s,u,y+.029,14.839,.713,.877)
        for z in (1.026,5.051,10.029,14.52):
            strip(s,"sunlit",u-.381,u+.381,y+.001,z,.248,.717,.014)
    stone_gable(s,0,-.053,5.741,14.424,3.946,.824,"schwangau")
    for i in range(-4,5):
        u=i*.542
        z=17.28-.577*abs(i)
        arched(s,"tufa",u,-.107,z-.52,.523,.621,.149,10)
        arch(s,"sunlit",u,-.179,z-.127,.203,.271,.263,12)
    towerhead(s,0,.337,18.101,.571,.76)
    socle(s,a,b,.624,-8.853,.274,.775)
    finish(s,"kemenate-east",root,(12.809,t,0),E)
    s=skin()
    rect(s,"inside",-7.476,-14.894,-.101,11.293,-9.163,14.41)
    rect(s,"inside",3.225,-17.581,-1.444,11.311,-12.443,14.426)
    rect(s,"inside",-2.106,-19.032,-.264,3.659,-12.89,14.423)
    wall(s,-7.919,-2.236,-15.825,-.247,5.035,[(x,1.221,.793,2.336,1,1) for x in (-6.29,-3.894)],"tufa",.984)
    wall(s,-7.919,-2.236,-15.825,5.028,10.057,[(x,6.196,.833,2.39,1,1) for x in (-6.29,-3.894)],"schwangau",.984)
    wall(s,-7.919,-2.236,-15.825,10.041,14.531,[(x,10.916,.897,2.56,1,1) for x in (-6.29,-3.894)],"schwangau",.984)
    for i,(lo,hi) in enumerate(((-.12,5.023),(5.023,10.057),(10.057,14.562))):
        w=2.047 if i==2 else .866
        base=lo+(.982 if i==2 else 1.721)
        wall(s,3.735,11.964,-18.362,lo,hi,[(x,base,w,2.343,2 if i==2 else 1,2 if i==2 else 1) for x in (6.402,9.467)],
             "tufa" if i==0 else "schwangau",.89)
        string(s,3.738,11.96,-18.36,hi,.289,.259,"shelf")
        string(s,-7.833,-2.172,-15.823,hi,.279,.259,"shelf")
    # Three facets, two of them blank on the lower floors.
    for j,((x,y),(X,Y)) in enumerate(zip(ORIEL,ORIEL[1:])):
        p=len(s["v"])
        a=atan2(Y-y,X-x)
        w=hypot(X-x,Y-y)
        for i,(lo,hi) in enumerate(((-.11,5.026),(5.024,10.049),(10.049,14.526))):
            q=2.217 if w>2.6 else 1.711
            lights=[(w/2,lo+(1.241 if i==0 else .98),q,2.491,2,-1 if j==3 and i<2 else 2)]
            wall(s,0,w,0,lo,hi,lights if 0<j<4 else [],"schwangau" if i else "tufa",.937,"sunlit")
            string(s,-.071,w+.068,.027,hi,.268,.231,"doorframe")
        place(s,p,x,y,a)
    finish(s,"south-facing-bays",root)
    s=skin()
    rng=[1889]
    # The battered base of the polygonal projection and the arched
    # void towards the return follow the lower profile of the crag.
    for j,((x,y),(X,Y)) in enumerate(zip(ORIEL,ORIEL[1:])):
        p=len(s["v"])
        a=atan2(Y-y,X-x)
        w=hypot(X-x,Y-y)
        battered(s,0,w,0,-20.993,-.012,1.653,.738,"quarry",.343)
        blockface(s,0,w,-.046,-19.67,-.121,rng,.714,.466,.041,1.135)
        strip(s,"grey",-.049,w+.052,-.088,-.198,.246,.433,.015)
        strip(s,"tufa",-.063,w+.061,-.123,-.539,.114,.527,.011)
        if j==2:
            battered(s,.991,1.837,-.268,-20.631,-6.546,.665,.893,"quartz",.378)
            strip(s,"tufa",.932,1.879,-.267,-6.516,.185,.849,.027)
        place(s,p,x,y,a)
    rect(s,"grey",-2.067,-19.338,-19.964,3.712,-15.21,-.018)
    rect(s,"grey",3.643,-18.306,-15.661,12.186,-15.06,-.096)
    blockface(s,3.789,11.913,-18.391,-14.572,-.121,rng,.371,.491,.047)
    spring(s,"quartz",-4.864,-15.928,-6.449,-.008,4.004,2.828,26)
    wedge_arch(s,-4.864,-16.043,-6.445,1.965,2.483,.552)
    blockface(s,-7.111,-2.326,-15.973,-3.947,-.121,rng,.061,.489,.038)
    for x in (-7.204,-2.519):battered(s,x-.334,x+.338,-15.96,-19.114,-.047,2.771,.224,"quartz")
    rect(s,"damp",-6.898,-14.753,-13.813,-2.831,-12.59,-4.221)
    finish(s,"kemenate-foundations",root)

# Assembly: kemenate_return
def kemenate_return(root):
    s=skin()
    rng=[1867]
    # The oblique turret is square in its own local axes.
    for j in range(4):
        p=len(s["v"])
        a=-2.85
        b=2.85
        battered(s,a,b,-2.877,-20.102,-.111,1.006,.807,"quartz",.301)
        if j<3:
            blockface(s,a,b,-2.917,-19.372,-.163,rng,.792,.438,.036,1.17)
            for z in (-8.223,-3.182):
                arrow(s,0,-2.978+.042*z,z,.314,1.114,"grey",False)
        strip(s,"shelf",a-.178,b+.178,-2.78,-.083,.224,.762,.023)
        for i,(l,h) in enumerate(((-.107,5.032),(5.016,10.052),(10.041,17.848))):
            wall(s,a,b,-2.872,l,h,[(.229,l+1.354,.814,2.219,1,1)],"schwangau" if i else "tufa",.826,"sunlit")
            string(s,a-.233,b+.233,-2.87,h,.273,.243,"shelf")
        place(s,p,0,0,j*E)
    rect(s,"shelf",-2.023,-2.033,-18.366,2.023,2.033,17.911)
    finish(s,"canted-turret",root,(*SEAT,0),CANT)
    s=skin()
    # Lower two-storey wing at the base of the east gable.
    p=len(s["v"])
    wall(s,-4.541,4.841,0,-.181,4.992,[(-2.274,.061,1.424,3.241,0,1),(1.276,.791,1.171,2.431,1,1)],"tufa",.807)
    wall(s,-4.541,4.841,0,4.974,9.962,[(-2.061,5.924,1.964,2.647,2,1),(1.333,5.952,2.273,2.533,2,1)],
         "schwangau",.745)
    timber(s,-2.274,.134,.051,1.417,3.227,True,"walnut")
    string(s,-4.731,4.979,0,5.004,.284,.295,"shelf")
    string(s,-4.711,4.893,0,9.776,.244,.334,"shelf")
    place(s,p,-13.788,-8.425,pi)
    rect(s,"tufa",-18.652,-12.552,-8.689,-9.273,-9.067,9.812)
    # Small stair and doorway at the edge of the courtyard.
    flight(s,-5.821,-6.854,E,2.138,6.283,0,3.134,19)
    for i in range(19):
        x=-5.849-(i+.42)*.331
        z=(i+1)*3.134/19
        for j in range(3):
            t=z*(j+.5)/3
            box(s,"shelf",(x,-5.609,t),(.313,.157,z/3-.009),bevel=.009)
        box(s,"tufa",(x,-5.529,z+.442),(.299,.224,.621),bevel=.009)
    rect(s,"grey",-14.168,-8.286,-.137,-12.068,-5.264,3.151)
    p=len(s["v"])
    wall(s,-1.628,1.628,0,3.129,9.639,[(0,3.141,1.586,3.068,0,1)],"tufa",.741)
    timber(s,0,.114,3.181,1.537,3.011,True,"chestnut",True)
    wedge_arch(s,0,-.07,5.426,.791,1.063,.414)
    string(s,-1.719,1.719,0,9.589,.336,.272)
    place(s,p,-13.547,-6.901,E)
    rect(s,"tufa",-19.261,-8.521,-12.79,-14.141,-5.038,9.838)
    for z in (5.003,9.832):
        string(s,-18.891,-9.277,-12.584,z,.264,.27)
    for i,(p,q) in enumerate((((-18.768,-8.882),(-18.763,-11.011)),
                     ((-18.763,-11.011),(-17.044,-12.902)),((-17.044,-12.902),(-13.959,-12.902)),
                     ((-13.959,-12.902),(-12.34,-11.823)))):
        X,Y=p
        angle=atan2(q[1]-Y,q[0]-X)
        w=hypot(q[0]-X,q[1]-Y)
        lo=len(s["v"])
        battered(s,0,w,0,-15.633,.059,.716,.773,"quartz",.268)
        blockface(s,0,w,-.051,-14.915,-.134,rng,.726,.467,.042)
        for j,z in enumerate((0.,5.036)):
            if i==2:
                lancet(s,w/2,-.329,z+1.164,2.377,2.569,3,2,"schwangau","shelf")
            rect(s,"schwangau",-.06,0,z-.086,w+.06,.742,z+4.962)
            string(s,-.121,w+.11,0,z+4.936,.225,.262,"shelf")
        place(s,lo,X,Y,angle)
    finish(s,"west-of-kemenate",root)

# Assembly: kemenate_roofs
def kemenate_roofs(root):
    s=skin()
    helm(s,*SEAT,4.658,17.987,21.384,4,"slate",.973,pi*.25+CANT)
    spike(s,*SEAT,21.241,22.627,.029,"tin","bronze")
    tent(s,-18.952,-8.912,-13.057,-8.119,9.964,11.928,hip=2.447)
    tent(s,-8.467,12.584,-18.614,-8.382,14.763,18.128,hip=(3.024,.021),spacing=.512)
    p=len(s["v"])
    tent(s,-4.718,.002,-3.015,3.015,14.875,18.427,hip=(2.42,0))
    place(s,p,12.544,-13.651,0)
    # End the cross gable under the wall's sloped coping.
    p=len(s["v"])
    tent(s,7.872,14.34,-2.596,2.596,14.851,18.346,hip=(0.,.414))
    place(s,p,.781,0,-E)
    # The south-facing oriel has a faceted skirt and an off-centre peak.
    crown=(.795,-17.87,18.54)
    rim=[(-2.39,-15.721),(-2.384,-19.183),(-.68,-20.882),(2.276,-20.882),(3.961,-19.141),(3.958,-16.011)]
    for i,(a,b) in enumerate(zip(rim,rim[1:]+rim[:1])):
        solid(s,"slate",((*a,14.748),(*b,14.748),crown))
        n=round(hypot(b[0]-a[0],b[1]-a[1])/.526)
        for j in range(n):
            f=j/n
            X=a[0]+(b[0]-a[0])*f
            Y=a[1]+(b[1]-a[1])*f
            rod(s,"tin",(X,Y,14.748),crown,.039 if j==0 else .019,7)
        rod(s,"spout",(*a,14.746),(*b,14.746),.064,9)
    spike(s,.795,-17.87,18.447,19.017,.021,"wire","wire")
    for x,y,z in ((-5.38,-13.92,19.023),(8.639,-13.364,18.794)):
        box(s,"shelf",(x,y,z-1.142),(.887,.946,2.357),bevel=.022)
        for f in SIDES:
            for i in (-1,1):
                box(s,"grey",(x+.286*f,y+i*.296,z+.261),(.227,.216,.559),bevel=.012)
        box(s,"tufa",(x,y,z+.573),(1.063,1.095,.191),bevel=.032)
        tent(s,x-.611,x+.611,y-.619,y+.619,z+.711,z+1.147,hip=.58)
    finish(s,"kemenate-hips",root,display_layer="copper")

# Assembly: saalbau
def saalbau(root):
    s=skin()
    # Service cores terminate below the singers' hall. The two main
    # rooms are hollow from the outset, not volumes inside closed blocks.
    rect(s,"tufa",-45.31,SOUTH+.644,-8.993,END-.692,NORTH-.635,H4-.196)
    rect(s,"grey",-47.071,-3.672,-11.882,-27.778,9.847,-1.183)
    rect(s,"inside",-48.63,-4.736,H4-.243,-44.191,9.782,EAVE-.043)
    rect(s,"inside",-44.338,6.404,H4-.333,-13.377,9.631,H4-.026)
    rect(s,"shelf",-44.667,-4.842,H4-.346,-13.359,6.69,H4-.011)
    # A high service seam and stone dressings along the two elevations.
    for j in SIDES:
        p=len(s["v"])
        a,b=sorted((END*-j,44.615*j))
        for z in (H3,H4):
            strip(s,"doorframe",a,b,-.021,z-.079,.199,.307,.013)
            strip(s,"tin",a-.021,b+.021,-.087,z+.027,.077,.372,.009)
        frieze(s,a,b,0,24.874,.629,.227,42,"sunlit",.211)
        string(s,a,b,0,25.684,.257,.339,"doorframe")
        strip(s,"sunlit",a,b,-.063,25.911,.246,.547,.016)
        place(s,p,0,NORTH if j>0 else SOUTH,pi if j>0 else 0.)
    finish(s,"main-wall-core",root)
    s=skin()
    # The south cliff terrace is offset under the projecting wing.
    battered(s,-41.745,-26.682,-5.543,-10.238,.026,1.973,.713,"grey")
    battered(s,-26.706,END,-8.182,-12.171,.061,2.873,.71,"tufa")
    rng=[1879]
    for a,b,y,z in ((-41.732,-26.677,-5.557,-10.301),(-26.694,-13.413,-8.21,-12.241)):
        overhang(s,a,b,y,-.129,round((b-a)/1.261))
        blockface(s,a,b,y-.033,z,-.963,rng,.652,.452,.021,1.397)
        for x in (a+2.33,(a+b)/2,b-2.044):
            arrow(s,x,y-.332,-3.824,.273,.59,"quartz",False)
            arrow(s,x,y-.561,-6.535,.226,.418,"grey",False)
    p=len(s["v"])
    overhang(s,-1.284,2.913,0,-.129,4)
    place(s,p,-26.699,-7.011,-E)
    finish(s,"palas-wall-walk",root)

# Assembly: nordfassade
def nordfassade(root):
    s=skin()
    # The central projecting stair divides the eastern glazed winter
    # garden from the service corridor. Draw facing the north wind.
    a,b=12.772,45.901
    wall(s,a,b,0,-.049,H1,[(x,1.119,1.763,2.218,2,1) for x in
         (16.741,20.873,29.733,33.164,36.594,40.174)],"tufa",.879)
    for j,(lo,hi,h) in enumerate(((H1,H2,2.501),(H2,H3,2.853),(H3,H4,2.875))):
        slots=[(x,lo+.913-(.513 if j==2 else 0),1.971,h,2,2) for x in
               (16.742,20.861,29.734,33.168,36.593,40.17)]
        if j==2:slots[3]=(34.435,H3+.002,1.269,3.378,0,1)
        wall(s,a,b,0,lo,hi,slots,"schwangau",.817,"shelf")
        if j==2:timber(s,34.435,.19,H3+.019,1.227,3.316,True,"walnut")
    slots=[(x,21.729,4.104 if i!=3 else 3.88,2.697,0,1)
           for i,x in enumerate((18.889,31.598,38.593,43.632))]
    wall(s,a,b,0,H4,EAVE,slots,"schwangau",.803,"shelf")
    for x,z,w,h,l,k in slots:
        rect(s,"tufa",x-w/2,.369,z,x+w/2,.741,z+h)
        strip(s,"tin",x-w/2-.213,x+w/2+.213,-.118,z-.062,.105,.293,.011)
        for i in range(4):
            X=x+(i-1.5)*w/4
            arched(s,"pane",X,.195,z,.734,2.263,.16,17)
            arch(s,"shelf",X,.083,z+1.861,.394,.489,.169,18)
            box(s,"fruitwood",(X,.179,z+1.848),(.69,.071,.084))
        for j in range(5):
            pier(s,"schwangau",x+(j-2)*w/4,.013,z,1.913,.132,16,"shelf",True)
    rect(s,"grey",26.881,-.077,-11.638,45.987,1.046,-.016)
    for x in (28.832,32.281,35.637,39.119,42.533):
        h=5.324 if x==35.637 else 2.191
        battered(s,x-.412,x+.412,-.308,-8.517,h,.694,.394,"tufa",.2)
        beam(s,"spout",(x,-.551,h-.076),(x,.194,h+.315),.987,.097)
    string(s,a,b,0,-.044,.238,.158,"shelf")
    string(s,a,b,0,H1,.128,.129)
    for x in (32.832,34.147,35.422):
        console(s,x,-.019,H3-.112,.984,.232,.782)
    strip(s,"tufa",32.324,35.964,-.437,H3-.017,.181,1.258,.023)
    open_rail(s,32.276,35.976,-1.048,H3+.102,10,.831)
    for x in (32.361,35.885):
        box(s,"sunlit",(x,-.438,H3+.543),(.273,1.073,.831),bevel=.012)
    finish(s,"north-palas",root,(0,NORTH,0),pi)
    s=skin()
    # Tall projecting tower left of the octagonal stair as seen from the valley.
    x=-25.159
    w=4.729
    y=15.975
    a=x-w/2
    b=x+w/2
    rect(s,"grey",a+.42,NORTH,-10.884,b-.432,y-.699,25.563)
    for j,(l,u,Y,X,az) in enumerate(((-w/2,w/2,y,x,pi),(-2.857,2.857,13.129,a,-E),
                                     (-2.857,2.857,13.129,b,E))):
        p=len(s["v"])
        socle(s,l,u,0,-12.524,1.241,.886)
        for i,(lo,hi) in enumerate(((1.211,H1),(H1,H2),(H2,H3),(H3,H4),(H4,25.719))):
            q=1.757 if i==3 else 1.016
            entries=[(0,lo+.74,q,1.922 if not i else 2.29,2 if i==3 else 1,2)]
            if j==2 and i==3:entries=[]
            wall(s,l,u,0,lo,hi,entries,"schwangau",.772)
            if i>1:
                string(s,l-.066,u+.071,0,hi,.216,.268,"shelf")
        frieze(s,l,u,0,24.859,.56,.237,8,"shelf")
        place(s,p,X,Y,az)
    for f in SIDES:
        p=len(s["v"])
        battered(s,-.443,.443,-.318,-12.163,5.029,1.029,.963,"tufa",.216)
        battered(s,-.371,.371,-.442,5.014,7.554,1.123,.111,"sunlit")
        tent(s,-.526,.526,-.569,.712,7.575,8.076,hip=.481)
        place(s,p,x+f*w*.5,y,-f*pi*.748)
    helm(s,x,13.347,3.986,26.068,32.947,4,"slate",.256,pi*.25)
    spike(s,x,13.347,32.767,33.798,.021,"wire","bronze")
    # Tiny north-facing balcony at the stair head.
    for i in range(4):
        x0=x+(i-1.5)*.641
        box(s,"tufa",(x0,16.112,20.901),(.246,.528,.407),bevel=.018)
    box(s,"shelf",(x,16.211,21.191),(3.017,.847,.18),bevel=.026)
    finish(s,"north-auxiliary-stair",root)
    s=skin()
    # The central divider on the east is glass above the projecting
    # bay. Individual panes reflect at slightly varying angles.
    y=13.712
    p=len(s["v"])
    rect(s,"tufa",13.107,.644,-8.919,22.854,3.65,14.939)
    for i,(lo,hi) in enumerate(((-.287,H1),(H1,H2),(H2,H3))):
        wall(s,13.107,22.869,0,lo,hi,
             [(x,lo+1.273,1.875 if i else .927,2.254,2 if i else 1,2 if i else 1)
               for x in (14.938,18.026,21.222)],"schwangau",.767)
        string(s,13.078,22.963,0,hi,.173,.226)
    rect(s,"grey",13.108,-.081,-13.251,22.866,.71,-.19)
    for x in (15.614,18.877,21.589):
        arrow(s,x,-.116,-2.037,.318,1.128)
    wall(s,13.107,22.859,0,H3,19.634,[(x,15.733,1.948,2.736,2,2) for x in (15.906,20.293)],"schwangau",.737)
    rect(s,"tufa",13.171,.668,H3-.03,22.739,3.668,19.791)
    string(s,13.031,22.96,0,19.796,.257,.268,"shelf")
    for i in range(6):
        box(s,"sunlit",(13.943+i*1.611,-.018,19.57),(.305,.424,.321),bevel=.016)
    place(s,p,0,y,pi)
    rect(s,"tufa",-22.718,10.176,19.688,-13.498,y+.072,20.462)
    for X,Y,angle,l,n in ((-22.783,13.66,-E,3.323,3),(-13.461,10.298,E,3.37,3),
                            (-13.461,13.702,pi,9.288,8)):
        p=len(s["v"])
        for i in range(n):
            t=(i+.5)*l/n
            box(s,"blue-pane" if i%3==0 else "vision",(t,.079,21.957),(l/n-.059,.098,2.988),.007*(i%2))
            box(s,"gilt" if i%2 else "pewter",(i*l/n,0,21.981),(.074,.127,3.059),bevel=.006)
            box(s,"gilt",(t,.006,22.942),(l/n,.127,.068))
        strip(s,"doorframe",-.121,l+.135,0,20.494,.178,.361,.013)
        strip(s,"tin",-.17,l+.127,.006,23.45,.173,.354,.016)
        place(s,p,X,Y,angle)
    tent(s,-23.024,-13.171,10.063,14.173,23.491,24.662,hip=.076,ridge=10.191)
    finish(s,"winter-garden-panes",root)

# Assembly: suedfassade
def suedfassade(root):
    s=skin()
    # Four storeys on the gorge. Southern part of Ludwig's private
    # suite projects 2.66 m beyond the line of the upper storey.
    a,b=-44.922,-26.692
    y=SOUTH
    wall(s,a,b,y,-.156,H1,[(-37.775,1.024,1.423,2.369,1,1),(-34.15,.069,1.754,3.33,0,1),
           (-30.415,1.042,1.352,2.317,1,1)],"tufa",.896,"doorframe")
    timber(s,-34.15,y+.128,.043,1.683,3.364,True,"chestnut",True)
    casing(s,-34.15,y,.094,1.754,3.347)
    for x in (-37.775,-30.415):
        for j in range(8):
            box(s,"wire",(x,y+.024,1.226+j*.228),(1.147,.092,.032))
        for j in range(4):
            box(s,"wire",(x+(j-1.5)*.233,y+.014,2.181),(.027,.066,1.946))
    for x in (-39.578,-32.153):
        battered(s,x-.328,x+.328,y-.279,-.174,2.738,.762,.087,"shelf")
        beam(s,"grey",(x,y-.489,2.713),(x,y+.03,3.164),.781,.128)
    wall(s,a,b,y,H1,9.938,[(x,6.059,.817,2.198,1,1) for x in (-37.773,-34.138,-30.412,-27.721)],
         "schwangau",.934,"shelf")
    string(s,a,b,y,H1,.19,.164,"shelf")
    slots=[(-39.007,10.713,2.941,3.281,3,0),(-34.169,10.718,2.139,3.086,2,0),
             (-30.463,10.716,2.156,3.109,2,0)]
    wall(s,a,b,y,H2,H3,[(x,z,w,h,0,1) for x,z,w,h,l,m in slots],"schwangau",.943)
    for x,z,w,h,l,m in slots:
        arched_shaft(s,x,y,z,w,h,l,background="pane")
    slots=[(x,15.307,2.04,2.949,2,0) for x in (-38.128,-34.17,-30.434,-27.972)]
    wall(s,a,b,y,H3,H4,[(x,z,w,h,0,1) for x,z,w,h,l,m in slots],"sunlit",.886)
    for x,z,w,h,l,m in slots:
        arched_shaft(s,x,y,z,w,h,l,background="pane")
    # South high windows of the singers' hall are grouped in threes.
    line=[(-38.673,21.537,2.91,2.846,0,1),(-33.581,21.537,2.923,2.846,0,1),
          (-28.631,21.537,2.91,2.846,0,1),(-23.371,21.537,2.944,2.846,0,1),
          (-18.182,21.537,2.934,2.846,0,1)]
    wall(s,-44.922,-12.837,SOUTH,H4,EAVE,line,"schwangau",.733,"sunlit")
    for x,z,w,h,l,m in line:
        # Independent round heads under the eaves, no common hood.
        rect(s,"tufa",x-w/2,y+.474,z,x+w/2,y+.699,z+h)
        for i in range(3):
            u=x+(i-1)*.971
            arched(s,"pane",u,y+.187,z,.737,2.191,.113,19)
            arch(s,"sunlit",u,y-.087,z+1.798,.362,.508,.411,21)
            box(s,"chestnut",(u,y+.172,z+1.774),(.692,.053,.077))
            box(s,"wire",(u,y+.16,z+.867),(.032,.064,1.727))
        for i in range(4):
            pier(s,"schwangau",x+(i-1.5)*.967,y+.051,z,1.816,.127,16,"sunlit",True)
        strip(s,"tin",x-w/2-.118,x+w/2+.118,y+.034,z-.037,.104,.492,.016)
    finish(s,"gorge-lights",root)
    s=skin()
    a,b=-26.713,-12.718
    y=-8.188
    rect(s,"inside",a+.564,-7.371,-.103,b-.637,-4.318,H4-.033)
    wall(s,a,b,y,-.19,H1,[(x,1.062,1.229,2.476,1,1) for x in (-24.277,-20.773,-17.392)],"tufa",.869)
    wall(s,a,b,y,H1,H2,[(x,5.887,2.007,2.53,2,2) for x in (-24.267,-20.769,-17.402)],"tufa",.894)
    wall(s,a,b,y,H2,H3,[(-22.763,10.778,4.311,3.094,4,2),(-17.352,10.761,2.08,2.931,2,2)],"schwangau",.897)
    wall(s,a,b,y,H3,19.673,[(-24.382,15.358,2.004,2.858,2,2),(-21.219,15.142,2.111,2.945,2,1),
             (-17.642,15.312,2.121,2.954,2,2)],"sunlit",.883)
    for x,f in ((a,-1),(b,1)):
        j=len(s["v"])
        wall(s,-1.428,1.426,0,-.13,10.342,[(0,.914,.42,.951,1,1)],"tufa",.826,"shelf")
        wall(s,-1.428,1.426,0,10.316,15.133,(),"schwangau",.803)
        wall(s,-1.428,1.426,0,15.119,19.684,[(0,15.471,1.492,2.702,1,2)],"schwangau",.828)
        for z in (4.937,15.,19.597):
            string(s,-1.566,1.493,0,z,.191,.226)
        place(s,j,x,-6.792,E*f)
    for z in (H1,H3,19.619):
        string(s,a,b,y,z,.282,.276)
    for x in (-24.346,-17.641):
        frieze(s,x-1.218,x+1.218,y,18.802,.349,.152,7)
    # An oriel framed by a pierced stone balcony and scrolled corbels.
    for i in range(4):
        console(s,-24.989+i*1.076,y,H3-.207,1.214,.366,1.092)
    strip(s,"shelf",-25.467,-20.611,y-.55,H3-.124,.284,1.499,.033)
    open_rail(s,-25.439,-21.502,y-1.263,H3+.022,10,.781)
    pts=[(-22.199,y),(-22.199,y-.849),(-21.528,y-1.618),(-20.021,y-1.618),(-19.32,y-.847),(-19.32,y)]
    for i,((u,v),(U,V)) in enumerate(zip(pts,pts[1:])):
        w=hypot(U-u,V-v)
        p=len(s["v"])
        strip(s,"shelf",-.127,w+.127,.21,H3-.224,.322,.823,.023)
        frieze(s,-.053,w+.053,.062,H3-.809,.454,.163,3)
        wall(s,0,w,0,H3-.13,19.083,[(w/2,15.221,.799,2.393,1,1)] if i in (1,2,3) else [],"shelf",.465)
        string(s,-.076,w+.076,0,19.089,.172,.167)
        place(s,p,u,v,atan2(V-v,U-u))
        solid(s,"slate",((u,v,19.221),(U,V,19.221),(-20.773,-8.69,20.369)))
        bead(s,(u,v,19.221),(-20.773,-8.69,20.369),.031)
    rect(s,"tufa",-21.942,-9.299,H3-.316,-19.633,-8.115,19.054)
    tent(s,-26.996,END,-8.503,-5.225,19.773,20.448,hip=2.366,ridge=-6.199)
    spike(s,-20.773,-8.69,20.347,20.893,.016,"wire","bronze")
    finish(s,"oriel-and-balcony",root)

# Assembly: ostgiebel
def ostgiebel(root):
    s=skin()
    # Entrance gable. Floor bars correspond to the court. The wall
    # opposite the chapel faces down the long axis of the ridge.
    a,b=SOUTH-LAT,NORTH-LAT
    p=[(-3.922,.979,1.894,2.143,0,1),(1.044,1.002,1.887,2.201,0,1)]
    wall(s,a,b,0,-1.141,H1,p,"tufa",.943)
    for u,z,w,h,l,k in p:
        paired_came(s,u,0,z,w,h)
        strip(s,"tufa",u-w/2,u+w/2,.387,z+h/2,h+.127,.156)
    battered(s,-1.94,-1.297,-.519,-.082,3.138,.982,.16,"shelf")
    beam(s,"grey",(-1.626,-.802,2.981),(-1.626,.059,3.37),.874,.153)
    p=[(-3.859,5.446,.835,2.17,1,1),(-2.693,5.455,.854,2.171,1,1),
       (.04,5.456,2.141,2.724,2,2),(2.956,5.466,.823,2.193,1,1),(5.311,H1+.003,1.633,3.042,0,1)]
    wall(s,a,b,0,H1,H2,p,"tufa",.872,"sunlit")
    for j in range(5):
        box(s,"iron",(2.956,.046,5.717+j*.331),(.683,.085,.043))
    string(s,a,b,0,H1-.128,.296,.186,"sunlit")
    string(s,a,b,0,H3,.199,.242,"doorframe")
    string(s,a,b,0,H4,.274,.276,"shelf")
    # Service entrance in its own sandstone surround.
    timber(s,5.311,.248,H1+.035,1.614,3.017,True,"walnut",True)
    casing(s,5.311,-.069,H1+.012,1.671,3.097,True)
    for f in SIDES:
        X=5.311+f*1.243
        strip(s,"doorframe",X-.206,X+.206,-.058,7.175,4.569,.437,.019)
        strip(s,"shelf",X-.251,X+.251,-.112,6.29,.144,.509,.018)
    frieze(s,4.107,6.504,-.027,8.711,.367,.212,7,"shelf",.076)
    for z,top in ((H2,H3),(H3,H4)):
        slots=[(i*3.173,z+.327,3.025 if i else 2.293,3.346 if i else 2.922,0,1) for i in (-1,0,1)]
        if z==H2:slots=[(x,x0+.284,w,h,u,v) for x,x0,w,h,u,v in slots]
        wall(s,a,b,0,z,top,slots,"schwangau" if z==H2 else "sunlit",.944)
        for x,h,w,t,u,v in slots:
            arched_shaft(s,x,0,h,w,t,3 if x else 2,background="pane")
    # The eastern stage wall spans all the way to the singers' ceiling.
    wall(s,a,b,0,H4,EAVE,[(-.013,20.544,4.078,3.702,0,1)],"schwangau",1.127)
    arched_shaft(s,-.013,0,20.542,4.078,3.702,3,background="vault")
    strip(s,"tin",-3.079,3.079,0,EAVE-.022,.119,.321)
    stone_gable(s,0,-.016,16.107,EAVE-.139,12.937,1.117,"schwangau")
    for x in (-1.644,1.644):
        arched_shaft(s,x,-.534,26.046,2.639,3.062,2,background="pane")
    for r,d,k in ((.696,.027,"tufa"),(.57,.067,"shelf"),(.47,.109,"quarry"),(.406,.141,"vault")):
        rod(s,k,(0,-.051,30.994),(0,-.086-d,30.994),r,43)
    for i in range(8):
        a0=i*pi/8
        rod(s,"wire",(-.4*sin(a0),-.259,30.994-.4*cos(a0)),(.4*sin(a0),-.259,30.994+.4*cos(a0)),.017,7)
    # Recessed stepped arcading. The arched motif stops above the
    # mural rather than running through the flanking openings.
    for i in range(-5,6):
        x=i*1.038
        z=35.572-(0 if abs(i)<=1 else (2.892 if abs(i)<=3 else 5.521))
        h=3.408 if abs(i)<=1 else (2.59 if abs(i)<=3 else 1.111)
        arched(s,"tufa",x,-.061,z-h,.959,h,.148,12)
        arch(s,"sunlit",x,-.142,z-.486,.461,.597,.225,17)
        for f in SIDES:
            strip(s,"shelf",x+.519*f-.052,x+.519*f+.052,-.07,z-h*.5-.174,h-.293,.111)
    for x,z in ((0,36.889),(-2.738,33.658),(2.738,33.658),(-4.927,30.982),(4.927,30.982)):
        rod(s,"shelf",(x,-.087,z),(x,.083,z),.368,26)
        rod(s,"grey",(x,-.096,z),(x,-.013,z),.256,24)
    finish(s,"palas-east",root,(END,LAT,0),E)
    s=skin()
    # The little gallery beneath the mural stands on four individual brackets.
    for x in (-1.97,-.66,.667,1.983):
        console(s,x,0,20.168,1.527,.345,1.223,"shelf")
        box(s,"sunlit",(x,-1.343,20.016),(.394,.37,.233),bevel=.027)
    strip(s,"tufa",-2.203,2.226,-.814,20.221,.246,1.814,.02)
    parapet(s,-2.135,2.167,-1.699,20.31,.779,12)
    for f in SIDES:
        p=len(s["v"])
        parapet(s,-.764,.737,0,20.317,.771,5)
        place(s,p,2.157*f,-.723,f*E)
    finish(s,"saenger-ost-balkon",root,(END,LAT,0),E)

# Assembly: eastern_tourelles
def eastern_tourelles(root):
    # Pair of small octagonal turrets springing off the east wall,
    # each with two ranks of columned lights.
    for f in SIDES:
        u=LAT+f*7.665
        s=skin()
        turn(s,"sunlit",[(0,11.521),(.191,11.527),(.271,11.672),(.283,11.832),
                          (.373,11.974),(.477,12.371),(.694,12.818),(1.131,13.403),
                          (1.526,13.697),(1.545,13.881),(1.733,13.917),(1.741,14.014),
                          (1.478,14.153),(1.478,26.441),(0,26.441)],8,smooth=False)
        for i,z in enumerate((14.043,14.317,15.021,19.347,19.681,20.286,24.882,25.622,26.007)):
            r=(1.719,1.823,1.649,1.635,1.771,1.624,1.716,1.776,1.927)[i]
            cap_band(s,"doorframe",r,z,r-1.11,.231 if i in (1,4,8) else .169,8)
        for i in range(8):
            p=len(s["v"])
            az=(i+.5)*tau/8
            if i not in (5,6):
                for z in (15.197,20.523):
                    arched(s,"vault",0,-1.384,z,.689,1.996,.158,16)
                    arch(s,"tufa",0,-1.471,z+1.653,.323,.463,.266,15)
                    box(s,"wire",(0,-1.421,z+.883),(.039,.093,1.778))
                    for side in SIDES:
                        pier(s,"schwangau",.344*side,-1.459,z,1.639,.093,14,"sunlit",True)
                    strip(s,"tin",-.576,.576,-1.414,z-.041,.092,.418,.013)
            for z in (14.485,19.869):frieze(s,-.558,.558,-1.414,z,.257,.095,4,"shelf",.029)
            frieze(s,-.598,.598,-1.385,23.736,.785,.219,1,"shelf",.244)
            box(s,"tufa",(0,-1.527,24.629),(1.24,.289,.439))
            place(s,p,0,0,az)
        cone_merlons(s,1.718,26.073,.671,13,"sunlit",.318)
        finish(s,"east-pin-north" if f>0 else "east-pin-south",root,(PIN,u,0),pi/8)
        s=skin()
        helm(s,0,0,1.589,26.276,33.281,8,"slate",.198,pi/8)
        spike(s,0,0,33.116,34.953,.039,"wire","bronze",True)
        for g in SIDES:
            tube(s,"tin",[(.113*g*(1+cos(a)),0,34.531+.11*sin(a)) for a in circle(0,tau,15)],.019,7)
        finish(s,"east-caps-north" if f>0 else "east-caps-south",root,(PIN,u,0),display_layer="copper")

# Assembly: giebelfresko
def giebelfresko(root):
    s=skin()
    # East gable, two compositions in polychrome. These are new
    # miniature studies after the silhouettes, not reproductions.
    for f in SIDES:
        for i in range(13):
            x=f*(2.846+.169*i)
            z=21.633+.061*i+.271*sin(1.441*i)
            oval(s,("quartz","tufa","inside","shelf","grey")[i%5],(x,-.059,z),
                (.501,.042,.123+.152*abs(cos(i*.709))),13,6,.114)
    panel_figure(s,4.061,-.132,24.469,3.181,"russet",0,-1,"gesso")
    panel_figure(s,2.978,-.171,22.476,2.177,"burr",1,0,"grey")
    panel_figure(s,4.834,-.163,22.508,2.313,"velvet",1,0,"crimson")
    # Crown, sash, child and palm frond.
    for i in range(-2,3):
        trace(s,"ormolu",[(4.059+.078*i,27.391),(4.062+.104*i,27.641-.037*abs(i))],-.217,.029)
    trace(s,"tessera",[(3.386,26.722),(3.604,26.482),(4.035,26.055),(4.23,25.912)],-.216,.068)
    panel_figure(s,4.431,-.256,26.026,1.254,"gesso",0,0,"siena")
    trace(s,"umber",[(2.887,24.141),(2.493,24.877),(2.314,25.244)],-.184,.022)
    for i in range(11):
        x=2.867-.044*i
        z=24.206+.089*i
        trace(s,"malachite" if i%2 else "tessera",[(x,z),(x-.103,z-.036),
                 (x-.226,z+.057)],-.187,.043)
    # Serpent and lance of the mounted guardian.
    horse=[(-5.222,23.911),(-5.408,24.944),(-5.218,25.274),(-4.706,25.468),
           (-4.104,25.472),(-3.885,26.692),(-3.492,27.211),(-3.117,27.346),
           (-2.87,27.561),(-2.92,27.202),(-2.842,26.862),(-2.556,26.407),
           (-2.673,26.168),(-3.167,26.384),(-3.002,25.973),(-3.167,25.368),
           (-3.472,24.934),(-4.058,24.662),(-4.743,24.726),(-4.969,23.974)]
    horse_first=len(s["v"])
    fresco(s,"burr",-.094,horse)
    for i in range(5):
        k=("russet","oak","siena","umber","burr")[i]
        trace(s,k,[(-3.537-.07*i,26.989),(-3.927-.049*i,26.667),
              (-4.169-.096*i,26.334),(-4.276-.049*i,25.949)],-.109-.004*i,.046)
    # Place the head below and to the left of the grouped lights.
    for i in range(horse_first,len(s["v"])):
        x,y,z=s["v"][i]
        v=max(0,min(1,(z-25.286)/1.532))
        s["v"][i]=(x-.765*v,y,z-.947*v)
    for f in SIDES:
        trace(s,"umber",[(-3.626,25.058),(-2.863+f*.179,25.471),
             (-2.474+f*.206,25.031),(-2.339+f*.136,24.578)],-.147,.092)
        trace(s,"oak",[(-4.909+f*.118,25.042),(-5.104+f*.141,24.105),(-4.764+f*.25,23.475),
             (-4.816+f*.183,23.107)],-.156,.113)
    trace(s,"leaf",[(-3.946,25.927),(-3.488,25.687),(-3.269,25.735)],-.152,.033)
    medallion(s,-3.729,25.927,-.181,.059,"tessera","onyx")
    wing=[(-5.482,24.661),(-5.822,25.198),(-5.624,25.179),(-5.6,25.7),(-5.109,25.597),
          (-5.283,26.237),(-4.85,26.147),(-4.963,26.513),(-4.656,26.241),(-4.487,25.602),(-4.87,25.371)]
    fresco(s,"crimson",-.117,wing)
    panel_figure(s,-4.704,-.159,24.928,2.812,"russet",0,0,"grey")
    trace(s,"chestnut",[(-5.594,28.146),(-4.697,26.028),(-3.484,23.311)],-.267,.048)
    trace(s,"leaf",[(-5.613,28.171),(-4.718,26.011),(-3.511,23.317)],-.284,.012)
    # Tapered spiral tail over the clouds.
    path=curve([(-5.409,-.167,23.522),(-4.931,-.167,22.887),(-3.826,-.169,22.495),
                (-3.312,-.179,22.962),(-4.15,-.183,23.481),(-3.052,-.176,23.913),
                (-2.665,-.177,24.586),(-3.134,-.18,24.732),(-3.315,-.178,24.319),(-3.033,-.177,24.214)],6)
    taper(s,"cast",path,.274,.035,13)
    for i in range(4,48,3):
        x,y,z=path[i]
        oval(s,"siena",(x,-.375+.0041*i,z+.143),(.064,.031,.074),9,6)
    fresco(s,"darkgold",-.236,[(-5.439,23.33),(-5.747,23.959),(-5.444,23.878),(-5.294,24.179),
          (-5.089,23.692),(-4.653,23.719),(-4.716,23.472),(-5.093,23.341)])
    finish(s,"east-fresco-study",root,(END,LAT,0),E)

# Assembly: westbau
def westbau(root):
    s=skin()
    # The ground under the western wing drops below the palace.
    # Beyond the stair seam the long walls turn by 10.8 degrees.
    r=11.069
    rect(s,"quartz",.081,-10.992,-13.712,17.981,10.99,-.112)
    rect(s,"inside",.787,-10.237,-.198,18.706,10.211,H3-.125)
    rect(s,"shelf",.774,-10.402,H3-.211,14.129,10.441,H3-.013)
    rect(s,"inside",13.418,-10.222,H3-.152,17.577,10.337,25.872)
    rect(s,"inside",17.226,-9.75,LOW-.481,20.377,9.512,25.595)
    for f in SIDES:
        north=f>0
        p=len(s["v"])
        # Three separated rhythm changes at the service stair.
        a,b=(-18.038,.049) if north else (-.026,17.744)
        cells=(4.132,10.091,14.583,17.081) if north else (4.168,9.428,14.121,16.655)
        X,U,V,T=[-f*x for x in cells]
        lo=H1
        for i in range(5):
            z=(0,H1,H2,H3,H4)[i]
            H=(H1,H2,H3,H4,EAVE)[i]
            if i<2:
                line=[(x,z+1.143,1.691,2.314,2,1) for x in (X,U,V)]
                if not i:
                    line.append((T,z+.931,.693,1.74,1,1))
            elif i==2:
                line=[(X,z+.741,2.793,3.183,3,2),(U,z+.741,2.808,3.183,3,2),
                      (V,z+.844,1.92,2.955,2,2)]
                if not north:
                    line.extend([(T,z+.869,1.781,2.899,2,2)])
            elif i==3:
                line=[(X,z+.552,2.316,3.237,2,2),(U,z+.551,2.233,3.237,2,2),
                      (V,z+.613,1.892,3.071,2,2),(T,z+.768,.839,2.416,1,1)]
            else:
                line=[(X,z+1.462,2.891,2.798,3,2),(U,z+1.462,2.908,2.793,3,2),
                      (V,z+1.462,1.872,2.699,2,1),(T,z+1.466,.843,2.389,1,1)]
            wall(s,a,b,0,z-.106,H,line,"tufa" if i<2 else "schwangau",.978,"sunlit")
        for x in (X-f*1.673,U-f*1.621):
            anchor(s,x,-.071,14.068,.491)
            for side in SIDES:
                trace(s,"iron",[(x,-0.+14.068),(x+side*.317,14.313),(x+side*.438,14.284),
                      (x+side*.399,14.179)],-.091,.044)
        for u,z in zip((X+f*1.268,U+f*2.396,V+f*1.267),(9.989,5.119,9.74)):
            battered(s,u-.468,u+.468,-.421,-12.646,z,.751,.769,"tufa",.344)
            beam(s,"shelf",(u,-.671,z-.242),(u,.111,z+.171),1.021,.171)
        for z in (-.059,H1,H3):
            string(s,a-.054,b+.064,0,z,.198,.249)
        frieze(s,a,b,0,24.945,.684,.214,25,"sunlit",.171)
        string(s,a-.14,b+.132,0,25.801,.281,.296,"shelf")
        # An exterior rainwater stack with distinct wall collars.
        x=-f*12.301
        rod(s,"spout",(x,-.113,-1.679),(x,-.113,EAVE-.717),.072,17)
        for i in range(8):ring(s,"wire",.074,1.211+i*3.206,.017,11,6,(x,-.113,0))
        place(s,p,0,r*f,pi if north else 0)
    finish(s,"bent-trakt",root,(*W,0),BEND)
    s=skin()
    # The stair joint and the inclined return beside the south turret.
    rect(s,"tufa",17.412,-10.627,-12.245,22.677,8.719,25.982)
    wall(s,17.685,22.874,-10.894,-.273,H1,[(20.19,1.12,1.667,2.278,2,1)],"tufa",.692)
    for i in range(4):
        z=(H1,H2,H3,H4)[i]
        h=(H2,H3,H4,EAVE)[i]
        wall(s,17.669,22.849,-10.893,z,h,[(20.056,z+.714,2.709,3.139,3,2)],"schwangau",.741)
    string(s,17.453,22.915,-10.894,H3,.201,.263,"shelf")
    frieze(s,17.711,22.971,-10.894,24.953,.687,.232,7)
    rect(s,"quarry",17.585,-10.895,-13.471,22.707,-9.89,-.12)
    finish(s,"palas-junction",root,(*W,0),BEND)
    s=skin()
    rect(s,"shelf",-50.485,-5.662,-11.129,-44.091,10.374,25.902)
    rect(s,"tufa",-46.179,9.987,-12.874,-40.488,12.537,EAVE-.1)
    p=len(s["v"])
    q=5.781
    for i in range(5):
        z=(-.198,H1,H2,H3,H4)[i]
        h=(H1,H2,H3,H4,EAVE)[i]
        wall(s,0,q,0,z,h,[(2.711,z+.773,1.973 if i==4 else .952,2.368,2 if i==4 else 1,2)],"schwangau",.755)
    string(s,-.046,q+.054,0,H3,.283,.298,"tufa")
    place(s,p,-40.433,12.983,pi)
    tent(s,-46.742,-40.087,9.924,13.287,25.962,30.591,hip=(2.268,2.716),ridge=10.276)
    finish(s,"high-service-joint",root)

# Assembly: westfront
def westfront(root):
    s=skin()
    r=11.058
    # West wall faces -X. Local X is geographic south in this drawing.
    p=[(-8.238,1.162,2.041,2.46,2,1),(-4.362,1.299,1.761,2.18,2,1),
       (-.399,1.262,1.843,2.362,2,1),(3.362,.742,1.881,3.339,1,2),(8.093,1.23,1.731,2.291,2,1)]
    wall(s,-r,r,0,-.24,H1,p,"tufa",.94)
    wall(s,-r,r,0,H1,H2,[(x,5.495,.932,2.379,1,1)
         for x in (-8.334,-4.671,0.,4.661,8.233)],"tufa",.913)
    string(s,-r,r,0,H1,.207,.236)
    for i in range(3):
        z=(H2,H3,H4)[i]
        hi=(H3,H4,EAVE)[i]
        if i==2:
            slots=[(x,z+1.18,2.881,2.767,0,1) for x in (-6.439,0.,6.433)]
        else:
            slots=[(x,z+.423,2.264,2.977,0,1) for x in (-8.126,8.126)]
            slots.extend([(x,z+.522,2.819,3.107,0,1) for x in (-4.219,0.,4.216)])
        wall(s,-r,r,0,z,hi,slots,"schwangau",.962)
        for x,t,w,h,j,q in slots:
            arched_shaft(s,x,0,t,w,h,3 if w>2.6 else 2,background="pane",rich=i!=2)
    for f in SIDES:
        for x in (f*6.220,f*10.461):
            battered(s,x-.426,x+.426,-.448,-14.164,2.936,.751,.894,"tufa",.327)
            strip(s,"doorframe",x-.557,x+.557,-.239,2.893,.204,.913,.018)
        anchor(s,f*8.291,-.041,14.166,.534)
        for a in range(4):
            u=a*pi/2
            trace(s,"wire",[(8.291*f+t*cos(u)-k*sin(u),14.166+t*sin(u)+k*cos(u)) for t,k in
                 ((0,0),(.359,-.212),(.693,-.153),(.687,.076),(.544,.103))],-.093,.033)
        # Broad vertical corner dressed blocks.
        for j in range(38):
            box(s,"shelf",(f*(r-.151),-.084,4.846+j*.554),(.636 if j%2 else .393,.267,.537),bevel=.012)
    string(s,-r-.076,r+.076,0,H3,.253,.207)
    frieze(s,-r,r,0,24.758,.711,.256,25,"sunlit",.218)
    string(s,-r-.167,r+.167,0,25.821,.291,.372,"sunlit")
    stone_gable(s,0,0,22.239,25.898,13.935,.937,"schwangau")
    for i in range(4):
        for f in SIDES:
            X=f*(i+.5)*2.093
            H=35.88-2.601*i
            arched(s,"tufa",X,-.067,26.139,2.061,H-26.139,.141,19)
            arch(s,"sunlit",X,-.142,H-1.023,.992,1.138,.251,23)
            u=X+f*1.048
            strip(s,"shelf",u-.061,u+.061,-.079,26.144+(H-27.14)/2,H-27.124,.173)
    arched_shaft(s,0,-.632,26.661,3.079,2.731,3)
    finish(s,"west-gable",root,(*W,0),BEND-E)

# Assembly: aussicht
def aussicht(root):
    # A two-storey western loggia built proud of the throne room.
    # There are five arched bays, six stepped vault consoles and
    # paired narrow supports along the return below the roof.
    s=skin()
    r=5.892
    step=2*r/5
    y=-2.634
    for j in range(6):
        x=(j-2.5)*step
        console(s,x,0,9.573,2.696,.916,4.362,"shelf")
        for z,w,d in ((5.233,.773,.371),(5.644,.852,.469),(6.47,.968,.868)):
            strip(s,"tufa",x-w/2,x+w/2,-d/2+.081,z,.168,d+.191,.016)
        box(s,"shelf",(x,-2.289,9.16),(1.173,.841,.718),bevel=.039)
        if j<5:
            X=x+step/2
            wedge_arch(s,X,y-.015,8.41,.71,1.186,.817,17)
            spring(s,"tufa",X,y+.061,8.41,9.644,1.461,1.451,21)
            strip(s,"tufa",X-.699,X+.699,y-.109,9.438,.316,.413)
            tube(s,"grey",[(X+.633*cos(a),y+.193,8.284+.616*sin(a)) for a in circle(.138,pi-.138,18)],.074,8)
        for side in SIDES:
            rod(s,"doorframe",(x+.454*side,-1.249,7.966),(x+.481*side,-1.249,7.966),.384,19)
    for z in (H2,H3,H4):
        rect(s,"doorframe",-r-.483,y-.312,z-.373,r+.483,.188,z+.028,.032)
        string(s,-r-.487,r+.482,y-.307,z-.197,.229,.217,"shelf")
    finish(s,"west-supports",root,(*W,0),BEND-E)
    s=skin()
    for i,z in enumerate((H2,H3)):
        t=(H3,H4)[i]
        h=t-1.676
        for j in range(6):
            x=(j-2.5)*step
            for d in (-.228,.226):
                pier(s,"schwangau",x,y+d,z+.083,h-z-.071,.159,18,"sunlit",True)
            if j%5==0:
                pier(s,"schwangau",x,-.308,z+.089,h-z-.066,.172,18,"sunlit",True)
                u=len(s["v"])
                spring(s,"schwangau",0,-.37,h,t,2.312,.817,24)
                arch(s,"shelf",0,-.39,h,.914,1.247,.361,22)
                astragal(s,"sunlit",0,-.419,h,.981,.047,23)
                parapet(s,-1.23,1.252,-.343,z,.777,7)
                place(s,u,x,-1.344,E*(1 if j else -1))
            if j==5:continue
            X=x+step/2
            spring(s,"schwangau",X,y-.294,h,t,step+.003,.675,26)
            wedge_arch(s,X,y-.314,h,.994,1.236,.673,19)
            astragal(s,"sunlit",X,y-.328,h,1.016,.043,22)
            for d in (-.137,.241):
                arch(s,"doorframe",X,y+d,h,.994,1.192,.104,23)
            if i==0:parapet(s,x-.013,x+step+.013,y-.247,z+.007,.768,6)
            else:
                strip(s,"tufa",x,x+step,y-.103,z+.284,.468,.331)
                strip(s,"shelf",x-.034,x+step+.039,y-.086,z+.568,.121,.463,.017)
        frieze(s,-6.143,6.143,y-.331,t-.584,.273,.099,32,"sunlit",.113)
    for side in SIDES:
        u=side*6.184
        for lo,hi in ((9.786,13.592),(14.751,18.564)):
            strip(s,"tufa",u-.181,u+.181,y+.063,(hi+lo)*.5,hi-lo,.531,.016)
    tent(s,-6.548,6.548,-3.343,.081,20.401,21.823,"slate",hip=1.628,ridge=-.373)
    finish(s,"five-bay-loggias",root,(*W,0),BEND-E)

# Assembly: westliche_erker
def westliche_erker(root):
    for f in SIDES:
        s=skin()
        # Slender square tourelle at the end of each wall plate.
        z=22.429
        g=10.389*f
        loft(s,"shelf",[[(x*r,y*r,z+h) for x,y in ((1,-1),(1,1),(-1,1),(-1,-1))]
               for r,h in ((.211,0),(.256,.272),(.414,.384),(.516,.814),(.861,1.344),(1.147,1.688),(1.171,2.111))],
               smooth=False,caps=True)
        for h,r,d,k in ((24.288,1.143,.257,"shelf"),(24.876,1.223,.812,"sunlit"),(25.373,1.27,.211,"shelf"),
                     (25.611,1.236,.346,"doorframe"),(25.838,1.271,.093,"tin"),(29.537,1.179,.181,"shelf")):
            box(s,k,(0,0,h),(2*r,2*r,d),bevel=.018)
        rect(s,"inside",-.72,-.72,25.782,.72,.72,29.778)
        for j in range(4):
            i=len(s["v"])
            wall(s,-1.059,1.059,-1.073,25.805,29.534,[(0,26.171,.707,1.629,1,2)],"schwangau",.539)
            frieze(s,-1.073,1.073,-1.061,28.534,.687,.169,4,"sunlit",.243)
            frieze(s,-1.079,1.079,-1.198,24.636,.419,.098,6,"tufa",0)
            for x in (-.88,.88):
                box(s,"sunlit",(x,-1.068,27.135),(.144,.128,2.514))
            place(s,i,0,0,E*j)
        helm(s,0,0,1.903,29.674,33.822,4,"slate",.164,pi/4)
        spike(s,0,0,33.696,34.758,.033,"bronze","statue",True)
        X,Y=west(.163,g)
        finish(s,"west-turret-north" if f>0 else "west-turret-south",root,(X,Y,0),BEND)

# Assembly: treppenturm
def treppenturm(root):
    s=skin()
    # Faceted stair to the north. The top of the shaft changes to a
    # circular stair only above the first octagonal viewing platform.
    skew=BEND
    r=4.081
    d=r*cos(pi/8)
    turn(s,"grey",[(0,-15.047),(4.715,-15.047),(4.196,-.3),(r,.57),(0,.57)],8,smooth=False)
    turn(s,"tufa",[(0,.29),(r,.29),(r,14.939),(r+.069,15.188),(r+.069,31.134),
                  (r-.142,31.348),(r-.135,40.926),(0,40.926)],8,smooth=False)
    for i,(z,k) in enumerate(((.17,"sunlit"),(15.202,"tin"),(31.18,"shelf"),(31.415,"doorframe"),(31.823,"tin"))):
        cap_band(s,k,r+(.089 if i<2 else .279),z,.622,.137 if i<2 else .247,8)
    for i in range(8):
        p=len(s["v"])
        az=(i+.5)*tau/8
        if i in (1,2,3,4,5,6):
            for j in range(4):
                z=(-1.027,4.746,10.456,15.632)[j]+.41*(i%2)
                lancet(s,0,-d-(.247 if j==3 else .172),z,.739,1.893,1,1,"tufa","sunlit")
            if i in (2,3,5,6):
                arched_shaft(s,0,-d-.384,20.676,1.882,2.576,2,background="pane")
            if i in (1,3,5):
                lancet(s,0,-d-.052,33.418,.623,2.111,1,1,"schwangau","sunlit")
            if i in (2,4):
                battered(s,-.361,.361,-d-.581,-12.506,4.353,1.235,1.011,"tufa",.229)
                tent(s,-.589,.589,-d-.688,-d+.716,4.381,4.853,hip=.562)
        # Stepped mouldings on each facet, with an independent bank
        # of tapered arches under the pierced stone rail.
        frieze(s,-1.58,1.58,-d-.002,30.625,.418,.129,5,"shelf",.193)
        h=40.183
        pitch=1.182
        for j in (-1,0,1):
            x=j*pitch
            spring(s,"shelf",x,-4.404,h-.848,h+.074,.833,.896,15)
            for f in SIDES:
                box(s,"tufa",(x+f*.51,-3.958,h-.416),(.202,.846,.935))
                lo=len(s["v"])
                rect(s,"schwangau",x+.514*f-.121,-4.409,37.821,x+.514*f+.121,-3.38,h-.844)
                for t in range(lo,len(s["v"])):
                    u,v,z=s["v"][t]
                    if z<38.01:
                        u*=.818
                        if v<-3.62:v=-3.577
                        s["v"][t]=(u,v,z)
        strip(s,"tufa",-1.874,1.874,-4.139,40.334,.38,.757,.024)
        strip(s,"tin",-1.914,1.914,-4.163,40.548,.068,.889,.013)
        strip(s,"sunlit",-1.87,1.87,-4.319,41.467,.153,.377,.011)
        for j in range(4):
            x=(j-2)*.874
            for f in SIDES:
                beam(s,"schwangau",(x+.437+f*.41,-4.317,40.562),(x+.437,-4.317,41.379),.174,.159)
        strip(s,"shelf",1.656,1.886,-4.242,40.982,.976,.461,.023)
        place(s,p,0,0,az)
    drum(s,"shelf",4.724,40.093,40.463,8)
    drum(s,"grey",4.733,40.435,40.573,8)
    finish(s,"octagonal-north-shaft",root,(*A,0),skew-pi*.125)
    s=skin()
    # Pale stone relief of a mounted rider on the valley side.
    y=0
    oval(s,"sunlit",(0,-.11,19.44),(.972,.166,.337),22,11,.124)
    for g in SIDES:
        path=[(g*.6,-.151,19.42),(g*1.102,-.151,19.144+.113*g),(g*1.203,-.146,18.734),
              (g*1.555,-.148,18.546+.071*g)]
        tube(s,"shelf",path,[.168,.103,.073,.089],10)
        trace(s,"schwangau",[(g*.496,19.392),(g*1.303,19.404),(g*1.264,19.142),
                        (g*1.534,19.241)],-.207,.088)
    tube(s,"sunlit",[(-.686,-.124,19.322),(-.673,-.124,19.731),(-1.022,-.119,20.013),
                   (-1.435,-.167,19.813)],[.31,.234,.189,.128],14)
    oval(s,"doorframe",(-1.158,-.192,20.072),(.287,.113,.144),14,9)
    trace(s,"shelf",[(.631,19.521),(1.182,19.607),(1.346,19.224),(1.664,19.311)],-.111,.083)
    trace(s,"shelf",[(.064,19.678),(.239,20.358),(.068,20.491)],-.198,.209)
    oval(s,"sunlit",(.111,-.204,20.829),(.217,.144,.219),14,9)
    trace(s,"sunlit",[(.128,20.441),(-.338,20.227),(-.785,20.419)],-.286,.103)
    trace(s,"shelf",[(-1.382,19.053),(.139,20.229),(1.512,21.691)],-.334,.051)
    trace(s,"sunlit",[(.234,19.732),(-.434,19.511),(-.211,18.871)],-.366,.127)
    px,py=moved(A,0,-3.84,pi+BEND)
    finish(s,"north-relief",root,(px,py,0),pi+BEND)

# Assembly: suedtreppe
def suedtreppe(root):
    s=skin()
    # The stair on the gorge side is cylindrical throughout. The
    # balcony begins at the high eaves, well below the opposite one.
    r=2.932
    turn(s,"quartz",[(0,-13.087),(3.479,-13.087),(3.293,-8.19),(2.993,-.562),(0,-.562)],66)
    turn(s,"tufa",[(0,-.771),(r,-.771),(r,26.628),(3.103,27.189),(3.272,27.342),
                  (3.289,27.608),(3.489,27.667),(3.489,27.894),(3.706,27.952),(3.724,28.141),
                  (3.935,28.206),(3.935,28.398),(0,28.398)],80)
    for j in range(29):
        a=.858*j-.147
        z=-3.476+j*1.007
        if cos(a)<.136 or (abs(z-16.231)<2.001 and cos(a)>.41) or cos(a-.436)>.63:continue
        p=len(s["v"])
        lancet(s,0,-.178,z,.721,1.69,1,1,"tufa","shelf")
        station(s,p,a,r+.003)
    for z in (1.331,6.009,10.549,21.876):
        p=len(s["v"])
        lancet(s,0,-.167,z,.673,1.741,1,1,"tufa","doorframe")
        station(s,p,.447,r)
    p=len(s["v"])
    arched_shaft(s,0,-.314,16.179,1.638,2.136,2)
    strip(s,"shelf",-.927,.927,-.387,16.046,.118,.615,.014)
    strip(s,"tufa",-.863,.863,-.142,15.369,1.203,.408,.013)
    station(s,p,.418,r)
    cap_band(s,"shelf",3.051,14.871,.251,.148,72)
    cap_band(s,"tin",3.032,15.008,.244,.072,72)
    cap_band(s,"doorframe",4.066,28.468,.644,.178,72)
    drum(s,"shelf",3.954,28.486,28.969,84)
    for j in range(10):
        p=len(s["v"])
        open_rail(s,-1.246,1.246,.012,28.919,6,.829)
        station(s,p,j*tau/10,3.962)
    drum_lights(s,2.763,28.591,32.234,9,29.754,.684,1.836,"tufa")
    drum(s,"tufa",2.763,32.201,36.396,70)
    battlement(s,3.24,31.851,1.276,14,"schwangau",.617)
    drum(s,"shelf",3.181,33.11,36.539,84)
    cap_band(s,"doorframe",3.346,36.317,.441,.166,72)
    cap_band(s,"tin",3.426,36.569,.436,.119,72)
    drum(s,"tufa",3.319,36.521,37.114,72)
    garland(s,3.353,37.031,18,"schwangau")
    finish(s,"south-cylindrical-shaft",root,(*B,0))
    s=skin()
    # Cantilevered stone cantle wrapping the lower gallery.
    turn(s,"shelf",[(0,25.608),(.239,25.664),(.461,26.274),(.69,26.478),
                     (.751,26.754),(.967,26.945),(.988,27.228),(1.096,27.343),
                     (1.084,28.982),(0,29.006)],36)
    arch(s,"grey",0,-1.087,26.482,.467,.668,.261,19)
    arched(s,"quarry",0,-1.009,26.251,.899,.621,.189)
    finish(s,"south-bartizan",root,(B[0]+1.322,B[1]-2.811,0),.441)
    s=skin()
    helm(s,0,0,3.061,37.248,47.922,20,"slate",.262)
    for j in range(5):
        a=.19+j*tau/5
        x,y,_=radial(a,2.091,0)
        dorm(s,x,y,41.479,.793,1.528,.859,a,True,"oak",False)
    spike(s,0,0,47.749,51.43,.067,"statue","bronze",True)
    for z,r in ((47.934,.293),(48.216,.189),(49.248,.341),(49.814,.214)):
        cap_band(s,"bronze",r,z,.117,.126,22)
    finish(s,"south-spire",root,(*B,0),display_layer="copper")

# Assembly: nordspritze
def nordspritze(root):
    s=skin()
    # Round upper stair with spiral head windows and two quatrefoils.
    drum(s,"schwangau",3.223,40.281,48.81,72)
    for a in (.374,2.47,4.983):
        p=len(s["v"])
        lancet(s,0,-.17,40.557,.943,2.152,1,1,"schwangau","doorframe")
        station(s,p,a,3.232)
    for a in (.049,pi+.122):
        p=len(s["v"])
        for r,d,k in ((.722,.079,"shelf"),(.641,.107,"tufa"),(.488,.138,"grey"),(.406,.178,"vault")):
            rod(s,k,(0,-d,44.197),(0,.117,44.197),r,33)
        for i in range(4):
            x=.221*cos(i*E)
            z=44.197+.221*sin(i*E)
            rod(s,"vault",(x,-.193,z),(x,.12,z),.187,20)
            trace(s,"sunlit",[(x+.19*cos(t),z+.19*sin(t)) for t in circle(-E+i*E,E+i*E,12)],-.209,.034,2)
        station(s,p,a,3.236)
    battlement(s,3.866,46.701,2.089,23,"shelf",.877)
    for z,r in ((48.551,3.981),(48.759,3.983),(48.974,4.078),(49.437,3.966)):
        cap_band(s,"doorframe",r,z,.464,.216,72)
    drum(s,"tufa",3.932,48.873,49.981,84)
    garland(s,3.934,49.969,22,"grey")
    drum_lights(s,2.99,49.791,53.401,10,50.281,.744,1.887,"sunlit")
    for j in range(6):
        p=len(s["v"])
        box(s,"grey",(0,-3.987,49.016),(.343,.752,.31),bevel=.049)
        beam(s,"tufa",(0,-3.919,48.997),(0,-4.524,48.812),.171,.133)
        place(s,p,0,0,j*tau/6)
    cap_band(s,"shelf",3.132,53.101,.33,.217,80)
    cap_band(s,"sunlit",3.171,53.362,.38,.163,80)
    finish(s,"upper-round-stair",root,(*A,0))
    s=skin()
    # Outriding subsidiary stair on diminishing courses.
    x=-1.978
    y=-2.429
    turn(s,"shelf",[(0,45.616),(.266,45.836),(.359,46.121),(.528,46.169),
                  (.539,46.471),(.677,46.526),(.714,46.811),(.79,46.899),(.808,47.113),
                  (.896,47.12),(.91,47.449),(1.068,47.517),(1.08,47.923),(1.239,48.061),
                  (1.31,48.154),(1.374,48.592),(1.347,48.884),(1.471,49.113),(1.489,49.367),
                  (1.214,49.413),(1.212,55.174),(1.354,55.317),(1.353,55.467),(0,55.467)],42)
    for i in (-2,-1,0,1):
        p=len(s["v"])
        lancet(s,0,-.168,51.455,.519,1.657,1,1,"schwangau","shelf")
        station(s,p,i*1.47,1.214)
    helm(s,0,0,1.433,55.411,58.751,16,"slate",.377)
    spike(s,0,0,58.72,59.551,.031,"wire","bronze")
    finish(s,"turret-of-stair",root,(A[0]+x,A[1]+y,0))
    s=skin()
    # 65 m reference taken at the end of the measured roof outline;
    # boss, spindle and pennant are modelled above it.
    helm(s,0,0,3.174,53.454,STAIR,28,"verdigris",.132)
    ring(s,"fold",1.512,59.247,.045,56,8)
    for i in range(5):
        a=(i+.07)*tau/5
        x,y,_=radial(a,2.53,0)
        dorm(s,x,y,56.634,.847,1.176,1.034,a,True,"oak",True)
    finish(s,"65m-roof",root,(*A,0),display_layer="copper")
    s=skin()
    turn(s,"statue",[(.376,63.375),(.381,63.817),(.294,64.194),(.434,64.225),(.474,64.321),
         (.421,64.455),(.209,64.536),(.152,65.177),(.386,65.282),(.39,65.383),(.26,65.477),
         (.218,66.051),(.129,66.321),(.211,66.433),(.146,66.599),(.084,67.629),(.051,69.91),(.017,70.293)],27)
    oval(s,"statue",(0,0,65.901),(.341,.341,.366),25,14)
    for z,r in ((64.381,.434),(65.381,.383),(65.939,.332),(66.458,.193),(68.103,.114),(68.892,.151)):
        ring(s,"bronze",r,z,.044,24,8)
    beam(s,"wire",(-1.239,0,68.874),(1.359,0,68.874),.052,.068)
    beam(s,"wire",(-.835,0,68.836),(.009,0,68.167),.048)
    for i in range(15):
        p=i/15
        q=(i+1)/15
        solid(s,"statue",[(.046+1.168*f,.163*sin(f*5.62),68.864-h*(.782-.288*f+.11*sin(f*5.621)))
              for f,h in ((p,1),(q,1),(q,0),(p,0))])
    for x,z,d in ((-1.173,68.87,-1),(1.232,68.84,1),(.914,68.281,1),(0,69.81,-1)):
        oval(s,"wire",(x,0,z),(.066,.061,.07),10,6)
        for f in SIDES:
            trace(s,"statue",[(x,z),(x+d*.09,z+f*.141),(x+d*.162,z+.084*f),
                          (x+d*.092,z+.053*f)],0,.022)
    finish(s,"vane-above-roof",root,(*A,0),.561,display_layer="copper")

# Assembly: schornsteine
def schornsteine(root):
    # Dressed chimney stacks with a projecting course, metal guards,
    # vent openings, multiple flues and independent ceramic terminals.
    for west_side in (False,True):
        s=skin()
        stacks=[(6.717,-1,0),(7.08,1,1),(16.359,1,2),(19.244,-1,3)] if west_side else [
               (-36.068,-1,0),(-30.837,-1,2),(-16.133,-1,1),(-37.208,1,1),(-30.372,1,2),
               (-27.302,1,0),(-23.048,1,1),(-14.793,1,3)]
        for q,(x,f,t) in enumerate(stacks):
            p=len(s["v"])
            h=(29.423,30.145,29.279,31.171)[t]+(.172 if west_side else 0)
            a=.954
            b=1.978
            # Corbel at the outer face carries the flue beyond the gutter.
            if t==2:
                profile(s,"shelf",0,0,[(-a*.44,23.872),(a*.44,23.872),(a*.574,24.438),
                   (a,24.914),(a,25.834),(-a,25.834),(-a,24.914),(-a*.574,24.438)],1.067)
                for j in range(3):
                    strip(s,"sunlit",-a*.83-j*.108,a*.83+j*.108,-.026,24.817+j*.197,.163,.244)
            elif t in (0,1):
                for j in range(5):
                    X=(j-2)*.378
                    console(s,X,.37,25.832,.604,.232,.547 if j%2 else .821,"sunlit")
            rect(s,"tufa",-a,0,25.391,a,1.093,27.32)
            rect(s,"tufa",-a,0,27.279,a,b,h)
            strip(s,"shelf",-1.022,1.022,.413,25.814,.332,1.301,.023)
            strip(s,"tin",-1.028,1.028,.411,26.069,.172,1.304,.018)
            for angle in range(4):
                j=len(s["v"])
                strip(s,"grey",-1.009,1.009,.041,h-.191,.107,.216,.01)
                if t!=3:
                    for z in ((h-1.113,h-1.887) if t in (0,1) else (h-1.111,)):
                        strip(s,"wire",-a,a,-.017,z,.073,.09)
                        for x0 in (-.683,0,.683):
                            box(s,"wire",(x0,-.086,z),(.132,.087,.173),bevel=.021)
                            tube(s,"wire",[(x0+.146*cos(t0),-.103,z+.129*sin(t0)) for t0 in circle(0,tau,13)],.023,6)
                else:
                    for x0 in (-.629,0.,.629):
                        arrow(s,x0,-.032,h-.795,.379,.598,"schwangau",False)
                u,v=moved((0,.972),0,-.97,angle*E)
                place(s,j,u,v,angle*E)
            for j in range(2):
                box(s,"sunlit",(0,.97,h-.069+j*.141),(2.07+j*.148,2.113+j*.137,.167),bevel=.023)
            if t in (2,3):
                cubes(s,"tufa",-1.09,1.09,-.018,h+.349,.407,.269,6)
                box(s,"pitch",(0,1.001,h+.22),(2.097,1.891,.167))
            else:
                tent(s,-1.208,1.208,-.248,2.206,h+.273,h+1.044,"slate",.389,spacing=.283)
            for i in range(3 if t!=2 else 2):
                X=(i-1)*.479 if t!=2 else (i-.5)*.581
                H=h+(.617 if t in (2,3) else 1.028)+(.998 if i!=1 else 1.506)
                rod(s,"pewter",(X,.987,h+.063),(X,.987,H),.153,14)
                for Z in (H-.462,H-.159,H-.056):
                    ring(s,"wire",.164,Z,.034,16,6,(X,.987,0))
                turn(s,"grey",[(.187,-.11),(.187,-.027),(.25,-.011),(.218,.078),(.1,.155),(0,.155)],
                     14,(X,.987,H))
            y=11.175 if west_side else 8.178
            place(s,p,x,f*y+(0 if west_side else LAT),pi if f>0 else 0)
        if west_side:finish(s,"west-chimney-flues",root,(*W,0),BEND,display_layer="copper")
        else:finish(s,"east-chimney-flues",root,display_layer="copper")

# Assembly: saalbau_dach
def saalbau_dach(root):
    s=skin()
    # Two pitches and axes. The wider western span has a short
    # exposed return at the step in the ridge.
    tent(s,-44.785,END-.131,-5.872,10.647,26.176,RIDGE,"slate",0.,spacing=.571,soffit=False)
    for f in SIDES:
        y=LAT+8.081*f
        rod(s,"spout",(-44.866,y,25.991),(-12.988,y,25.991),.123,15)
        for j in range(34):
            box(s,"wire",(-44.537+.923*j,y,26.047),(.061,.273,.168))
        for z in (30.135,32.973,34.592):
            y0=LAT+f*8.259*(RIDGE-z)/(RIDGE-26.176)
            bead(s,(-44.081,y0,z),(-13.044,y0,z),.032,"fold")
    for i in range(15):
        x=-44.537+2.017*i
        box(s,"tin",(x,LAT,RIDGE+.037),(1.997,.183,.178),bevel=.044)
    for x in (-34.521,-21.686):
        rod(s,"wire",(x,LAT,RIDGE),(x,LAT,41.162),.019,8)
        oval(s,"tin",(x,LAT,41.062),(.046,.046,.119),9,7)
    finish(s,"saalbau-standing-seams",root,display_layer="copper")
    s=skin()
    tent(s,.139,24.446,-11.369,11.369,26.098,39.776,"slate",0.,spacing=.541,soffit=False)
    i=len(s["v"])
    profile(s,"slate",0,0,[(-11.324,25.964),(11.324,25.964),(0,39.778)],.563)
    for f in SIDES:
        beam(s,"tin",(0,-.009,39.868),(11.351*f,-.009,26.037),.226,.137)
    place(s,i,24.412,0,E)
    for f in SIDES:
        for z in (29.412,33.159,35.496):
            y=f*11.369*(39.776-z)/(39.776-26.098)
            bead(s,(.376,y,z),(24.493,y,z),.031)
        rod(s,"spout",(.317,11.236*f,25.998),(24.511,11.236*f,25.998),.142,13)
        # Opaque lining at the sides, outside the vault of the throne room.
        strip(s,"inside",.618,23.794,10.732*f,25.938,.287,1.013)
    finish(s,"west-trakt-standing-seams",root,(*W,0),BEND,display_layer="copper")

# Assembly: dachfiguren
def dachfiguren(root):
    # Western guardian, bronze lance and shield at the apex.
    s=skin()
    box(s,"tufa",(0,.019,39.963),(1.924,1.692,1.562),bevel=.049)
    box(s,"shelf",(0,.021,40.738),(2.156,1.905,.214),bevel=.056)
    box(s,"statue",(0,0,40.878),(1.231,1.063,.141),bevel=.032)
    for f in SIDES:
        v=.216*f
        oval(s,"statue",(v,-.088,41.087),(.148,.346,.17),15,9)
        tube(s,"statue",[(v,.033,41.1),(v+.051,.018,41.421),(v,-.016,41.822),
               (v*.677,.037,42.461)],[.126,.167,.136,.211],12)
        oval(s,"bronze",(v,-.126,41.767),(.157,.119,.177),13,7)
    turn(s,"statue",[(.471,42.141),(.379,42.454),(.34,42.609),(.398,43.044),(.468,43.225),
                     (.277,43.419),(.132,43.502),(.158,43.711)],21)
    for j in range(17):
        a=tau*j/17
        tube(s,"statue",[radial(a,.454,42.046),radial(a,.428,42.309),radial(a,.366,42.555)],.052,7)
    ring(s,"bronze",.377,42.582,.053,24,7)
    for f in SIDES:
        oval(s,"statue",(f*.404,.037,43.176),(.18,.211,.2),16,8)
        tube(s,"statue",[(f*.423,.016,43.157),(f*.532,.039,42.733),
             (f*.595,-.196,43.117 if f<0 else 42.234)],[.152,.117,.104],12)
        oval(s,"statue",(f*.595,-.202,43.117 if f<0 else 42.234),(.109,.123,.128),13,8)
    oval(s,"statue",(0,-.006,43.749),(.228,.236,.348),24,15)
    oval(s,"bronze",(0,-.217,43.722),(.177,.107,.201),18,10)
    tube(s,"statue",[(-.083,-.267,43.732),(0,-.328,43.783),(.092,-.277,43.746)],.047,9)
    turn(s,"statue",[(.284,43.787),(.252,43.972),(.182,44.118),(.064,44.213),(0,44.343)],18)
    ring(s,"bronze",.271,43.818,.048,20,7)
    rod(s,"statue",(-.577,-.083,40.918),(-.604,-.219,44.453),.033,12)
    turn(s,"statue",[(0,44.331),(.109,44.46),(.074,44.651),(.011,44.957)],12,(-.604,-.219,0))
    q=[(-.407,42.758),(-.357,41.997),(0,41.569),(.338,41.997),(.416,42.758)]
    profile(s,"statue",.601,-.472,q,.169)
    tube(s,"bronze",[(.601+x,-.509,z) for x,z in q+[q[0]]],.039,8)
    for f in SIDES:
        rod(s,"bronze",(.601,-.503,41.767),(.601+f*.269,-.503,42.473),.041,9)
    oval(s,"bronze",(.601,-.519,42.292),(.128,.077,.176),13,9)
    finish(s,"western-sentinel",root,(*W,0),BEND-E,display_layer="copper")
    s=skin()
    # Reduced animal terminal on the east ridge. The underside of the
    # crest is not resolved in the long views.
    box(s,"tufa",(0,.032,38.994),(1.373,1.659,.958),bevel=.034)
    box(s,"shelf",(0,.017,39.542),(1.455,1.798,.194),bevel=.019)
    box(s,"wire",(0,.023,39.712),(1.031,1.497,.157),bevel=.037)
    oval(s,"statue",(0,.182,40.555),(.483,.491,.841),21,12,.091)
    oval(s,"statue",(0,-.242,41.231),(.557,.427,.654),23,14,.071)
    oval(s,"bronze",(0,-.379,41.419),(.336,.326,.369),18,12)
    oval(s,"statue",(0,-.67,41.316),(.217,.178,.164),14,9)
    for f in SIDES:
        for j in range(7):
            x=f*(.344+.103*cos(.81*j))
            z=41.826-.116*j
            trace(s,"statue",[(x,z),(x+f*.083,z-.086),(x+f*.047,z-.194)],-.558,.074)
        oval(s,"statue",(f*.336,-.409,41.749),(.163,.11,.183),13,7)
        oval(s,"statue",(f*.13,-.711,41.429),(.037,.029,.033),11,7)
        tube(s,"statue",[(f*.298,-.375,41.16),(f*.277,-.413,40.489),(f*.279,-.611,39.939)],
             [.178,.232,.157],14)
        oval(s,"statue",(f*.261,-.623,39.908),(.175,.268,.145),15,8)
        oval(s,"statue",(f*.383,.346,40.139),(.197,.433,.364),18,12)
        for j in range(3):
            rod(s,"bronze",(f*(.153+j*.096),-.227,41.682),(f*(.123+j*.058),-.253,41.993),.032,9)
    spike(s,0,-.21,41.776,42.134,.019,"bronze","statue")
    finish(s,"eastern-terminal",root,(END,LAT,0),E,display_layer="copper")

# Assembly: speichern
def speichern(root):
    s=skin()
    # Gabled dormers in two sizes. The front of each dormer is set
    # slightly below the plane so that the cheek enters the roof.
    for f in SIDES:
        r=0 if f<0 else pi
        for x in ((-38.777,-33.608,-28.496,-23.312,-18.264) if f<0 else (-38.259,-33.145,-28.11,-20.937,-15.981)):
            dorm(s,x,LAT+f*5.224,31.114,1.267,2.013,1.392,r)
        for x in (-37.81,-23.026):
            if f<0:continue
            dorm(s,x,LAT+f*2.987,34.411,.883,1.911,.861,r,True,"oak",True)
    finish(s,"eastern-roof-lights",root,display_layer="copper")
    s=skin()
    for f in SIDES:
        for x in (3.988,9.313,14.972,20.316):
            if x>17 and f>0:continue
            dorm(s,x,6.669*f,31.816,1.304,2.53,1.482,0 if f<0 else pi)
        for x in (5.792,10.804,19.409):
            if x>14 and f>0:continue
            dorm(s,x,3.919*f,35.177,.901,1.874,.727,0 if f<0 else pi,True,"oak",True)
    for x in (17.455,18.433):
        dorm(s,x,-10.056,27.571,.856,2.855,1.156,0,True,"tin")
    finish(s,"west-attic-hoods",root,(*W,0),BEND,display_layer="copper")

# Assembly: saengerboden
def saengerboden(root):
    s=skin()
    # Clear central floor, 27 by 10 m from the stage to the opposite
    # short wall. The musicians' recess is an additional 3.1 m deep.
    paint("glowing-window","f8e8c7",.035,.317,light=.94)
    paint("candle","fff4c4",.021,.502,light=.341)
    paint("lit-flame","ffbd5e",.053,.334,light=2.91)
    paint("daylight","bfdbf3",.061,.238,light=1.32)
    for j in range(25):
        for i in range(54):
            x=(i+.5)*.5
            y=(j-12)*.4
            colour=("herring","floor","parquet","plank")[(i*89+j*83+i*j*7)%4]
            box(s,colour,(x,y,-.027),(.497,.397,.054),bevel=.002)
            if j%5==0 and i%3==0:
                box(s,"oak",(x,y,.002),(.242,.242,.003),pi/4)
    strip(s,"parquet",0,27,0,.003,.005,3.241)
    for f in SIDES:
        for i,(dy,k) in enumerate(((1.693,"walnut"),(1.746,"oak"),(4.733,"chestnut"),(4.8,"walnut"))):
            strip(s,k,0,27,f*dy,.006,.009,.031)
        for i in range(96):
            x=(i+.5)*27/96
            box(s,"plank",(x,1.719*f,.011),(.133,.133,.008),pi/4)
    for j in range(3):
        w=7.848-j*.15
        strip(s,"siena",-1.002,1.116-j*.353,.0,.081+.184*j,.184,w,.004)
        rect(s,"gesso",.805-.354*j,-w/2-.057,.126+.184*j,1.163-.354*j,w/2+.057,.187+.184*j,.014)
        strip(s,"gilt",1.112-j*.353,1.152-j*.353,.0,.106+.184*j,.048,w+.022)
    rect(s,"floor",-3.089,-4.91,.217,.122,4.932,.551)
    for j in range(20):
        box(s,"plank",(-1.516,-4.603+j*.482,.557),(2.969,.471,.02))
    rect(s,"walnut",-.158,4.998,-.159,26.987,9.017,-.003)
    for i in range(27):strip(s,"plank",i+.004,i+.996,7.014,.003,.018,3.933)
    finish(s,"saenger-parquet",root,(SINGER_START,AXIS,H4))
    s=skin()
    # Narrow eastern end and tall carved double door.
    p=len(s["v"])
    wall(s,-5.068,5.071,0,-.066,5.767,[(0,.026,2.286,4.108,0,1)],"ochre",.281)
    timber(s,0,.023,.034,2.238,4.006,True,"burr",True)
    jewelled_arch(s,0,-.182,2.992,1.132,.346,.219,21,"leaf","velvet")
    for f in SIDES:
        x=f*1.432
        marble_pier(s,x,-.126,.037,2.981,.139,"porphyry","gilt","ivory",18)
        x=f*3.199
        strip(s,"tessera",x-1.224,x+1.224,-.019,2.806,3.794,.133)
        gilt_border(s,x,-.1,2.799,2.454,3.796,"gilt",.096)
        panel_figure(s,x,-.138,1.121,3.253,"russet" if f<0 else "bavaria",0,f,"gesso")
        guilloche(s,x,-.097,.582,2.211,.472,6)
        band(s,x-1.374,x+1.374,-.097,4.927,.191,11)
    strip(s,"walnut",-.056,.056,-.122,1.669,3.263,.116,.016)
    for i in range(5):
        for f in SIDES:
            florets(s,.562*f,-.143,.571+i*.598,.177,"gilt","chestnut")
    profile(s,"burr",0,.003,[(-5.025,5.631),(5.022,5.631),(2.292,8.406),(-2.292,8.406)],.267)
    guilloche(s,0,-.053,5.537,10.137,.332,21,"leaf","malachite")
    for i in range(-2,3):
        x=i*1.336
        panel_figure(s,x,-.123,5.851,1.892-.351*abs(i),("cobalt","velvet","tessera")[(i+3)%3],
                     0,1,"oak")
    place(s,p,27.,0,-E)
    finish(s,"saenger-east",root,(SINGER_START,AXIS,H4))
    s=skin()
    # Lateral doors on the level behind the chancel-like stage.
    for f in SIDES:
        p=len(s["v"])
        strip(s,"oak",-1.61,1.61,.073,2.71,5.46,.143)
        timber(s,0,-.13,.569,1.276,2.463,True,"oak",True)
        band(s,-1.56,1.56,-.139,3.487,.223,13,"emerald")
        guilloche(s,0,-.097,4.44,2.809,.736,6,"leaf","velvet")
        place(s,p,-1.612,f*4.958,0 if f>0 else pi)
    finish(s,"saenger-wings",root,(SINGER_START,AXIS,H4))

# Assembly: saengerlaube
def saengerlaube(root):
    s=skin()
    # Western wall, looking with the backs of the windows to the
    # left. The forest scene is more than 3 metres behind the piers.
    pitch=2.031
    z=3.567
    for j in range(4):
        x=(j-1.5)*pitch
        marble_pier(s,x,0,.557,z-.557,.135,"porphyry","gilt","carrara")
        for k in range(3):
            box(s,"ivory",(x,0,.599+.101*k),(.551-.053*k,.544-.051*k,.11),bevel=.018)
        box(s,"leaf",(x,0,z+.044),(.517,.521,.134),bevel=.016)
    for j in range(3):
        x=(j-1)*pitch
        spring(s,"siena",x,-.164,z,5.807,pitch,.392,25)
        jewelled_arch(s,x,-.247,z,.872,.277,.513,19,"crimson","malachite")
        for f in SIDES:
            # The flanking arcs wind around gilded animal medallions.
            u=x+f*.837
            medallion(s,u,4.517,-.268,.211,"gilt","malachite")
            florets(s,u,-.291,4.517,.167,"leaf",None,7)
        band(s,x-.991,x+.991,-.216,5.277,.194,9,"walnut")
        diamonds(s,x-.968,x+.971,-.216,5.578,.292,7,"gilt","velvet")
    for f in SIDES:
        x=3.937*f
        strip(s,"fruitwood",x-.871,x+.88,.013,2.887,5.78,.477)
        timber(s,x,-.258,.081,1.074,2.595,True,"chestnut",True)
        jewelled_arch(s,x,-.381,2.124,.518,.225,.246,14,"leaf","velvet")
        for t in SIDES:
            a=x+t*.664
            strip(s,"darkgold",a-.083,a+.083,-.312,1.765,3.527,.203,.013)
            for j in range(10):
                florets(s,a,-.424,.187+.328*j,.099,"gesso","emerald",6)
        band(s,x-.827,x+.835,-.296,3.223,.224,8,"lapis")
        for j in range(5):
            diamonds(s,x-.725,x+.731,-.267,3.547+j*.392,.407,4,"gilt","malachite",.006)
        gilt_border(s,x,-.342,4.327,1.55,1.927,"gilt",.063)
    for f in SIDES:
        x=f*2.441
        medallion(s,x,4.831,-.204,.311,"gilt","crimson")
        panel_figure(s,x,-.227,4.541,.546,"tessera",0,1,"siena")
    strip(s,"burr",-5.12,5.12,-.269,5.761,.184,.802,.011)
    guilloche(s,0,-.658,5.746,9.971,.197,31,"leaf","oak","ivory")
    finish(s,"triple-stage-arcade",root,(SINGER_START,AXIS,H4),E)
    s=skin()
    # The recessed five-bay tribune continues just above the stage.
    strip(s,"pitch",-2.484,2.484,1.373,6.926,2.501,.214)
    strip(s,"chestnut",-2.406,2.406,-.13,5.936,.401,.472)
    for j in range(6):
        u=(j-2.5)*.887
        marble_pier(s,u,-.026,6.124,1.471,.078,"walnut","gilt","oak",14)
    for j in range(5):
        u=(j-2)*.887
        spring(s,"walnut",u,-.194,7.58,8.326,.887,.471,14)
        jewelled_arch(s,u,-.211,7.58,.344,.147,.206,12,"chestnut","velvet")
        florets(s,u,-.377,5.927,.118,"leaf","crimson")
    for f in SIDES:
        pts=[(2.107,5.751),(4.986,5.751),(2.232,8.26),(2.107,8.26)]
        profile(s,"ochre",0,-.157,[(f*x,z) for x,z in pts][::f],.497)
        panel_figure(s,f*2.863,-.191,5.888,1.376,"bavaria",0,-f,"gesso")
        panel_figure(s,f*3.613,-.192,5.909,.723,"velvet",0,0,"shelf")
        trace(s,"leaf",[(f*2.437,7.873),(f*2.431,6.009),(f*4.351,6.014),(f*2.437,7.873)],-.228,.028)
    finish(s,"minstrels-tribune",root,(SINGER_START,AXIS,H4),E)

# Assembly: gralswald
def gralswald(root):
    s=skin()
    rng=[1884]
    # Fictional landscape behind the stage. Layered colour shapes
    # and individual leaves, not an image copied from the room.
    strip(s,"mist",-5.109,5.109,.088,2.839,5.652,.131)
    for i,k in enumerate(("alpine","spruce","fir","moss")):
        pts=[(-5.061,.26),(5.062,.26)]
        for j in range(40,-1,-1):
            x=j*.253-5.06
            h=3.129-.475*i+.183*abs(x)+.244*sin(x*1.803+i)+sample(rng,-.114,.163)
            pts.append((x,h))
        fresco(s,k,-i*.014,pts)
    for i in range(78):
        x=sample(rng,-4.85,4.813)
        z=sample(rng,1.864,3.449)+abs(x)*.107
        h=sample(rng,.443,1.32)
        w=h*sample(rng,.112,.257)
        D=-.061-i*.00015
        k=("forest","pine","spruce","malachite","fir")[i%5]
        pts=[(x-w,z),(x+w,z)]
        for j in range(5):
            pts.extend([(x+w*(.44-.068*j),z+h*(.096+j*.156)),(x+w*(.936-.158*j),z+h*(.173+j*.156))])
        pts.append((x,z+h))
        for j in range(4,-1,-1):
            pts.extend([(x-w*(.936-.158*j),z+h*(.173+j*.156)),(x-w*(.443-.068*j),z+h*(.096+j*.156))])
        fresco(s,k,D,pts)
    # Meadow and a path narrowing behind the first grove.
    q=[(-5.063,.034),(5.063,.034),(5.063,1.275)]
    for i in range(60,-1,-1):
        x=i*.166-4.991
        q.append((x,1.623+.182*cos(x*2.582)+.107*sin(x*1.144)+sample(rng,-.032,.064)))
    fresco(s,"lichen",-.082,q)
    pts=curve([(.932,.236),(.683,.713),(.214,.912),(-.174,1.202),(.177,1.397),(.075,1.789)],9)
    fresco(s,"tessera",-.088,[(x+f*.431*(1-i/len(pts)),z) for f in SIDES for i,(x,z) in
                   list(enumerate(pts))[:: -f]])
    for f in SIDES:
        for j in range(7):
            x=f*sample(rng,1.219,3.996)
            z=sample(rng,.67,1.664)
            D=-.091-j*.005
            w=sample(rng,.321,.736)
            for i in range(23):
                u=x+sample(rng,-1.91*w,1.913*w)
                a=sample(rng,.101,.319)
                h=z+.21*sin(u*2.)+sample(rng,-.319,.209)
                fresco(s,("grey","tufa","siena","quarry","crust")[i%5],D-.0002*i,
                       [(u-a,h-.19*a),(u+a,h-.311*a),(u+.679*a,h+.601*a),(u-.41*a,h+.358*a)])
    for j,x in enumerate((-3.173,3.218,1.563,-1.842,2.564,-2.62)):
        D=-.152-.029*j
        sign=-1 if x>0 else 1
        height=4.412
        z=.717+.03*j
        u=x+.176*sign
        trace(s,"walnut",[(x,z),(u,2.196),(x,2.879),(x+.486*sign,4.732)],D,.151)
        for i in range(5):
            xx=x+sample(rng,-.631,.642)
            trace(s,"bark",[(x,z+.981),(x+.303*(xx-x),z+.126),(xx,z-.141)],D-.09,.042)
        trace(s,"oak",[(x+.112,z),(u+.089,2.233),(x+.104,2.888),(x+.453*sign,4.621)],D-.151,.029)
        for i in range(12):
            xx=x+sample(rng,-1.781,1.722)
            zz=sample(rng,2.167,4.757)
            h=sample(rng,.449,.914)
            a=xx+(x-xx)*.441
            trace(s,"bark",[(x,zz-.602),(a,zz+.183),(xx,zz+h)],D-.007,.038)
            k=("forest","spruce","pine","fir","moss","lichen")
            for m in range(46):
                X=xx+sample(rng,-.631,.597)
                T=zz+h-.413*(X-xx)**2+sample(rng,-.183,.37)
                if not .52<T<5.611 or abs(X)>4.816:continue
                R=sample(rng,.027,.159)
                fresco(s,k[int(sample(rng,0,6))],D-.031-m*.00041,[(X-R,T),(X,T-.526*R),
                                  (X+.803*R,T-.257*R),(X+R,T+.413*R),(X+.143*R,T+.923*R)])
    for i in range(736):
        x=sample(rng,-3.493,3.473)
        z=sample(rng,.556,1.117+.182*abs(x))
        if abs(x-.733)<.533:continue
        k=("fir","spruce","forest","lichen","moss","ochre","pine")[i%7]
        w=sample(rng,.023,.117)
        fresco(s,k,-.527-i*.000018,[(x-w,z),(x+w,z),(x+.381*w,z+.495*w),(x-w*.643,z+.914*w)])
    finish(s,"painted-forest",root,(-44.135,AXIS,H4),E)

# Assembly: fensterwand
def fensterwand(root):
    # Six mural fields alternate with the five high south window groups.
    s=skin()
    xs=tuple(27.-u for u in (2.314,7.407,12.357,17.617,22.805))
    width=2.813
    wall(s,-.211,27.082,0,-.096,5.757,[(x,.979,width,3.064,0,1) for x in xs],"tessera",.206)
    for i,x in enumerate(xs):
        for j in range(3):
            u=x+(j-1)*.927
            arched(s,"daylight",u,.208,.991,.867,2.731,.094,23)
            arch(s,"leaf",u,.016,3.279,.404,.536,.176,18)
            box(s,"pewter",(u,.154,2.131),(.026,.056,2.192))
            for m in range(6):
                box(s,"pewter",(u,.148,1.126+m*.384),(.812,.061,.018))
            if j:
                marble_pier(s,u-.459,.031,.997,2.271,.087,"cobalt","gilt","ivory",14)
        jewelled_arch(s,x,-.097,2.636,1.388,.246,.283,27,"malachite","russet")
        arched(s,"alpine",x,.312,.922,width,3.178,.117,23)
        for j in range(3):
            u=x+(j-1)*.924
            medallion(s,u,4.663,-.113,.34,"leaf","malachite")
            panel_figure(s,u,-.187,4.311,.631,("velvet","bavaria","ivory")[j],0,0,"gesso")
        guilloche(s,x,-.097,.412,3.148,.487,8,"leaf","velvet")
        strip(s,"gilt",x-1.504,x+1.508,-.039,.914,.143,.387,.026)
        band(s,x-1.761,x+1.763,-.077,5.311,.18,18,"malachite")
    fields=[(.402,.794),(4.856,1.397),(9.887,1.246),(14.979,1.411),(20.263,1.482),(25.599,1.973)]
    for i,(x,w) in enumerate(fields):
        x=27.-x
        strip(s,"oak",x-w*.548,x+w*.548,-.083,2.63,5.229,.257,.012)
        strip(s,"alpine" if i%2 else "bavaria",x-w*.5,x+w*.5,-.237,2.514,3.055,.045)
        for f in SIDES:
            u=x+f*.453*w
            for j in range(11):
                florets(s,u,-.284,1.163+j*.279,.075,"leaf","malachite",5)
        # An attendant and a larger figure on a hillside.
        fresco(s,"moss",-.269,[(x-w*.423,1.009),(x+w*.432,1.009),(x+w*.415,1.631),
                        (x+.014,1.978),(x-w*.418,1.803)])
        panel_figure(s,x,-.324,1.292,1.229 if i==0 else 2.039,
            ("gesso","russet","cobalt","siena","crimson","malachite")[i],0,1,"gesso" if i%2 else "ochre")
        gilt_border(s,x,-.317,2.531,w,3.284,"gilt",.073)
        guilloche(s,x,-.193,.649,w,.313,4,"leaf","malachite")
        guilloche(s,x,-.191,4.513,w,.472,3,"gilt","velvet")
        # Oak corbels under the ceiling beams, ending in gilded fans.
        console(s,x,-.044,5.678,.891,w*.456,1.202,"fruitwood")
        for j in range(3):
            strip(s,("oak","leaf","walnut")[j],x-w*.369,x+w*.369,-.418,5.177+j*.186,
              .168,.867+j*.174,.023)
        for u in (-.213,0,.213):
            florets(s,x+w*u,-.921,5.277,.116,"leaf","crimson")
    for j,(z,d,k) in enumerate(((.174,.261,"burr"),(.283,.199,"ormolu"),(5.123,.254,"chestnut"),
                                   (5.415,.331,"oak"),(5.589,.434,"darkgold"))):
        strip(s,k,0,27,-.038,z,.115+j*.018,d,.016)
    finish(s,"singers-southern-lights",root,(SINGER_END,AXIS-5.,H4),pi)

# Assembly: kassettendecke
def kassettendecke(root):
    s=skin()
    # Construct entire coffer panels flat and fold the slopes about
    # the long axis. The ceiling has a flat centre and two raking sides.
    edges=[(-5.123,5.686),(-2.116,8.224),(2.112,8.224),(5.097,5.691)]
    for j,((y,h),(v,t)) in enumerate(zip(edges,edges[1:])):
        dy=hypot(v-y,t-h)
        c=(v-y)/dy
        g=(t-h)/dy
        p=len(s["v"])
        for i in range(12):
            X=(i+.5)*2.25
            for k in range(3):
                q=i*3+k
                w=dy/3
                Y=(k+.5)*w
                box(s,"chestnut",(X,Y,.123),(2.254,w+.007,.263))
                box(s,"oak",(X,Y,-.021),(2.096,w-.124,.053),bevel=.012)
                box(s,"burr",(X,Y,-.056),(1.817,w-.307,.034))
                box(s,("siena","minstrel","tessera","ochre")[(i+j+k)%4],(X,Y,-.078),(1.701,w-.39,.032))
                for f in SIDES:
                    strip(s,"gilt",X-.929,X+.929,Y+f*(w/2-.163),-.107,.058,.044,.007)
                    strip(s,"fruitwood",X-1.126,X+1.126,Y+f*(w/2-.031),-.123,.212,.097,.013)
                    box(s,"leaf",(X+f*.891,Y,-.096),(.043,w-.264,.073))
                # Polychrome centre fields and gold star points.
                box(s,"alpine" if k==1 else "malachite",(X,Y,-.098),(1.072,.543,.022),bevel=.012)
                for a in (0.,pi/4):box(s,"gilt",(X,Y,-.116),(.321,.321,.018),a,.011)
                drum(s,"crimson",.101,-.159,-.111,12,(X,Y,0))
                for m in range(8):
                    a=m*pi*.25
                    x=X+.336*cos(a)
                    y0=Y+.183*sin(a)
                    oval(s,"leaf",(x,y0,-.135),(.058,.028,.019),8,5)
                for f in SIDES:
                    for l in (-1,1):
                        box(s,"gesso",(X+.679*f,Y+.208*l,-.12),(.112,.112,.031),.785)
                for m in range(15):
                    for f in SIDES:
                        box(s,"gilt",(X+(m-7)*.128,Y+(w/2-.113)*f,-.083),(.04,.048,.042))
        for i in range(13):
            x=i*2.249
            box(s,"burr",(x,dy/2,-.071),(.192,dy,.31),bevel=.023)
            box(s,"gilt",(x,dy/2,-.223),(.046,dy,.037))
            if i%2==0:
                box(s,"walnut",(x,dy/2,-.23),(.218,dy,.243),bevel=.023)
                for f in SIDES:
                    box(s,"oak",(x+f*.094,dy/2,-.342),(.067,dy,.064))
                for m in range(11):
                    box(s,"darkgold",(x,dy*(m+.5)/11,-.376),(.093,.093,.045),pi*.25)
        for i in range(p,len(s["v"])):
            X,U,Z=s["v"][i]
            s["v"][i]=(X,y+c*U-g*Z,h+g*U+c*Z)
    for i in range(6):
        x=i*4.5+2.26
        rod(s,"wire",(x,-4.843,5.629),(x,4.859,5.629),.023,8)
        for f in SIDES:
            u=4.401*f
            box(s,"gilt",(x,u,5.671),(.111,.611,.104))
            for k in range(3):
                rod(s,"cast",(x,f*(4.928-k*.138),5.541),(x,f*(4.847-k*.138),5.927),.017,7)
    finish(s,"oak-coffers",root,(SINGER_START,AXIS,H4),display_layer="minstrels")

# Assembly: saengergalerie
def saengergalerie(root):
    s=skin()
    # The aisle runs on the north side behind a screen of decorated
    # piers. Low seats below the paired arches, small arcade above.
    for i in range(5):
        x=2.71+5.39*i
        for f in SIDES:
            u=x+.864*f
            spring(s,"tessera",u,-.074,2.691,3.931,1.733,.317,21)
            jewelled_arch(s,u,-.151,2.691,.774,.323,.39,17,"tessera","crimson")
        marble_pier(s,x,.047,.817,1.889,.102,"siena","gilt","ivory",16)
        strip(s,"velvet",x-1.918,x+1.918,.046,.39,.817,.404)
        band(s,x-1.891,x+1.891,-.17,.542,.178,17,"emerald")
        strip(s,"gilt",x-1.944,x+1.944,.024,.818,.087,.534,.014)
        guilloche(s,x,-.133,3.904,3.716,.323,9,"leaf","walnut","gilt")
        strip(s,"chestnut",x-1.974,x+1.974,.018,4.119,.206,.541,.009)
        for j in range(8):
            u=x+(j-3.5)*.454
            spring(s,"oak",u,-.127,4.964,5.723,.462,.349,13)
            arch(s,"gilt",u,-.147,4.964,.168,.267,.174,14)
            pier(s,"porphyry",u-.224,.024,4.218,.773,.061,12,"leaf",True)
        strip(s,"gilt",x-1.909,x+1.909,-.041,5.373,.117,.378)
        for j in range(14):
            florets(s,x+(j-6.5)*.236,-.149,5.584,.079,"leaf","malachite")
    for i in range(6):
        x=i*5.389+.013
        strip(s,"oak",x-.948,x+.948,.114,2.889,5.849,.517)
        if i in (1,3):
            timber(s,x,-.21,.016,1.349,2.866,True,"oak",True)
            jewelled_arch(s,x,-.314,2.201,.634,.257,.362,15,"gilt","malachite")
            for f in SIDES:
                marble_pier(s,x+.776*f,-.217,0,2.2,.092,"porphyry","gilt","ivory",16)
            guilloche(s,x,-.28,3.294,1.523,.383,4,"gilt","crimson")
        else:
            strip(s,"alpine",x-.738,x+.738,-.196,2.781,3.417,.128)
            gilt_border(s,x,-.274,2.793,1.652,3.652,"leaf",.068)
            fresco(s,"moss",-.282,[(x-.718,1.093),(x+.721,1.093),(x+.721,1.942),
                                    (x+.164,2.313),(x-.71,2.248)])
            panel_figure(s,x,-.309,1.268,2.439,"siena" if i==2 else "crimson",0,-1,"bavaria",False)
            guilloche(s,x,-.233,.606,1.653,.473,4,"leaf","velvet")
        for f in SIDES:
            u=x+f*.857
            strip(s,"gilt",u-.038,u+.038,-.232,2.74,5.48,.096,.007)
            for m in range(17):florets(s,u,-.296,.359+.295*m,.076,"leaf","crimson",7)
        panel_figure(s,x,-.309,4.749,.891,"malachite",0,0,"oak")
        console(s,x,-.093,5.763,.721,.551,.576,"oak")
    # Gallery face of the pierced screen.
    u=len(s["v"])
    for i in range(6):
        x=i*5.389+.013
        strip(s,"burr",x-.853,x+.853,-.404,2.817,5.48,.094)
        guilloche(s,x,-.479,4.71,1.532,.481,4,"leaf","velvet")
        guilloche(s,x,-.478,.553,1.56,.472,4,"gilt","cobalt")
        strip(s,"alpine",x-.589,x+.589,-.462,2.701,3.162,.044)
        panel_figure(s,x,-.512,1.318,2.449,"siena" if i%2 else "cobalt",0,1,"ivory")
        gilt_border(s,x,-.507,2.662,1.394,3.48,"gilt",.086)
        if i<5:
            a=x+2.698
            for f in SIDES:
                arch(s,"burr",a+.864*f,-.281,2.691,.792,1.052,.16,25)
                astragal(s,"gilt",a+.864*f,-.29,2.691,.816,.033,23)
            band(s,a-1.868,a+1.868,-.207,3.884,.233,18,"cobalt")
            band(s,a-1.868,a+1.868,-.273,.496,.269,15,"malachite")
    place(s,u,27.,0,pi)
    strip(s,"gilt",-.277,27.114,-.073,5.744,.211,.527,.018)
    finish(s,"singers-north-screen",root,(SINGER_START,AXIS+5,H4))
    s=skin()
    # Smaller coloured coffers over the passage, extending to two
    # high marble entrances in the transverse service lobby.
    for i in range(17):
        x=i*1.591+.798
        for j in range(3):
            y=5.693+1.315*j
            box(s,"burr",(x,y,5.528),(1.606,1.327,.196))
            box(s,"cobalt" if (j+i)%2 else "malachite",(x,y,5.424),(1.487,1.217,.068))
            box(s,"ochre",(x,y,5.353),(1.023,1.027,.091),pi/4)
            drum(s,"darkgold",.291,5.222,5.362,12,(x,y,0))
            for sign in SIDES:
                strip(s,"gilt",x-.779,x+.779,y+sign*.587,5.352,.087,.093)
                box(s,"gilt",(x+sign*.732,y,5.357),(.087,1.273,.083))
    for i in range(2):
        j=len(s["v"])
        strip(s,"ochre",-2.019,2.019,.147,2.769,5.887,.36)
        timber(s,0,-.117,.029,1.724,3.274,True,"burr",True)
        casing(s,0,-.213,.067,1.724,3.283,True)
        place(s,j,0. if i==0 else 27.,7.021,E if i==0 else -E)
    # Internal frames on the thermal wall behind the singers' passage.
    for x0 in (-38.593,-31.598,-18.889):
        x=x0-SINGER_START
        for i in range(4):
            u=x+(i-1.5)*.981
            arched(s,"daylight",u,8.719,1.323,.749,2.436,.071)
            arch(s,"gesso",u,8.646,3.397,.37,.494,.161,16)
            for f in SIDES:
                strip(s,"oak",u+.42*f-.051,u+.42*f+.051,8.693,2.321,2.186,.114)
            box(s,"wire",(u,8.651,2.482),(.031,.058,2.229))
            for j in range(6):
                box(s,"pewter",(u,8.651,1.511+j*.311),(.765,.039,.019))
        strip(s,"siena",x-2.04,x+2.04,8.762,1.256,.143,.324,.022)
        band(s,x-2.066,x+2.066,8.731,4.097,.208,23)
    for x in (4.678,12.512,16.671,26.006):
        strip(s,"ochre",x-.821,x+.821,8.934,2.803,5.661,.224)
        guilloche(s,x,8.751,.576,1.431,.366,4,"leaf","malachite")
        panel_figure(s,x,8.764,1.257,2.761,"gesso",0,1,"velvet")
        gilt_border(s,x,8.772,2.683,1.42,3.49,"gilt",.094)
    for z,k in ((.228,"burr"),(.886,"gesso"),(4.67,"ochre"),(5.021,"oak")):
        strip(s,k,-.124,27.101,8.913,z,.163,.236,.017)
    finish(s,"minstrels-corridor",root,(SINGER_START,AXIS,H4),display_layer="minstrels")

# Assembly: thronmosaik
def thronmosaik(root):
    s=skin()
    rect(s,"porphyry",-6.066,-10.143,-.187,6.106,10.063,-.012)
    rect(s,"carpet",-5.958,-9.96,-.043,5.963,6.298,-.002)
    # 1884 drawing: rectangular outer vine, dark band and the
    # elliptical plant-and-animal field at the foot of the stair.
    P=len(s["v"])
    for i in range(4):
        p=len(s["v"])
        side=i%2==0
        x=3.818 if side else 4.029
        y=-4.083 if side else -4.517
        strip(s,"walnut",-x-.361,x+.361,y,.001,.005,.621)
        for t,k,w in ((.309,"siena",.061),(.226,"gesso",.037),(.337,"umber",.024)):
            for f in SIDES:strip(s,k,-x-.331,x+.331,y+t*f,.004,.005,w)
        dx=x/7.5
        for j in range(15):
            X=(j-7)*dx
            a=pi*.49+j*pi
            for f in SIDES:
                pts=[(X+cos(t+a)*(.032+t*.035)*f,y+sin(t+a)*(.032+t*.031)*f)
                     for t in circle(0,1.97*pi,18)]
                marble_line(s,"gesso",pts,.009,.021)
                pts=[(X+.12*f,y),(X+.22*f,y+.021*f),(X+.26*f,y+.129*f),(X+.131*f,y+.073*f)]
                stone_inlay(s,"tessera",pts,.01)
            stone_inlay(s,"siena",poly(9,.049,X,y),.012)
        place(s,p,0,0,i*E)
    for f in SIDES:
        for g in SIDES:
            x,y=f*3.012,g*3.621
            for r,k,z in ((.801,"umber",.008),(.773,"carrara",.009),(.731,"porphyry",.01),(.71,"gesso",.011)):
                stone_inlay(s,k,poly(53,r,x,y),z)
            m=len(s["v"])
            for j in range(9):
                u=len(s["v"])
                stone_inlay(s,"umber",[(.059,0),(.319,-.116),(.541,-.076),(.69,.006),(.32,.119)],.012)
                place(s,u,0,0,j*tau/9)
            for r,k,t in ((.483,"siena",.015),(.466,"gesso",.016),(.39,"burr",.017)):
                stone_inlay(s,k,poly(17,r),t)
            for j in range(8):
                t=len(s["v"])
                stone_inlay(s,"gilt",[(0,-.368),(.076,-.157),(0,.026),(-.104,-.161)],.018)
                place(s,t,0,0,tau*j/8)
            place(s,m,x,y)
    q=len(s["v"])
    for v,(r,k) in enumerate(((3.508,"umber"),(3.467,"gilt"),(3.412,"malachite"),
                         (3.368,"porphyry"),(3.287,"ivory"),(3.266,"tessera"),(3.228,"carpet"))):
        stone_inlay(s,k,poly(228,r),.002+.001*v)
    for j in range(504):
        a=tau*j/504
        x,y,t=radial(a,3.435,.012)
        box(s,"ivory" if j%2 else "ochre",(x,y,t),(.033,.046,.006),a)
    for i in range(16):
        a=tau*(i+.5)/16
        p=len(s["v"])
        t=len(s["v"])
        n=(4,1,0,3,6,5,7,2)
        medallion_animal(s,n[i if i<8 else 15-i])
        if i>=8:
            for j in range(t,len(s["v"])):
                x,y,z=s["v"][j]
                s["v"][j]=(-x,y,z)
            # Reverse the mirrored figures to keep upward-facing normals.
            for j in range(len(s["f"])-1,-1,-1):
                if s["f"][j][0]<t:break
                s["f"][j]=s["f"][j][::-1]
        place(s,t,0,-3.166)
        if i%2==0:
            palm_spray(s,0,-2.559,.294,1.27,0,8,"alpine")
        else:
            for f in SIDES:
                palm_spray(s,f*.236,-2.286,.129,1.068,.121*f,6,"forest")
        for j in range(8):
            u=-2.859+j*.264
            x=.192*abs(u)
            stone_inlay(s,"siena",poly(7,.041,x,u),.014)
        marble_line(s,"ochre",[(.632,-3.169),(.196,-.983)],.011,.016)
        if i%2==0:
            u=len(s["v"])
            medallion_animal(s,(i//2+2)%8)
            for j in range(u,len(s["v"])):
                x,y,z=s["v"][j]
                s["v"][j]=(x*.43,y*.43-1.239,z+.006)
        place(s,p,0,0,a)
    # Deliberately squash the mosaic, not the hall or its columns.
    for j in range(q,len(s["v"])):
        x,y,t=s["v"][j]
        s["v"][j]=(.942*x,1.161*y,t)
    place(s,P,0,ROOM)
    finish(s,"hofmann-animal-carpet",root,(*west(THRONE_X,0),H3),BEND)
    s=skin()
    # Constant-width aisles, borders and marble plates under the columns.
    for i in range(3):
        p=len(s["v"])
        n=37 if i!=1 else 31
        a,b,y=(-5.386,5.386,-9.236) if i==1 else (-7.103,7.103,-5.516)
        for m,(u,w,k) in enumerate(((0,.737,"cobalt"),(0,.694,"gesso"),(-.251,.071,"siena"),(.283,.042,"malachite"))):
            strip(s,k,a,b,y+u,.001+m*.00165,.004,w)
        for j in range(n):
            x=a+(j+.5)*(b-a)/n
            box(s,"umber",(x,y,.009),(.234,.237,.005),pi/4)
            box(s,"ivory" if j%2 else "leaf",(x,y,.013),(.19,.19,.004),pi/4)
            stone_inlay(s,"porphyry",poly(6,.039,x,y),.018)
            for f in SIDES:stone_inlay(s,"forest",poly(4,.063,x,y+.226*f),.016)
        place(s,p,0,-1.679 if i!=1 else 0.,(i-1)*E)
    for f in SIDES:
        for j in range(6):
            y=-7.218+j*1.828
            box(s,"ochre",(WIDTH*f,y,.011),(.541,.543,.021),bevel=.007)
            box(s,"gilt",(WIDTH*f,y,.021),(.503,.505,.013),bevel=.007)
        for x in (1.387,3.19):
            box(s,"gilt",(f*x,-8.22,.013),(.502,.512,.018),bevel=.005)
    finish(s,"thronsaal-borders",root,(*west(THRONE_X,0),H3),BEND)

# Assembly: thronsaalgaenge
def thronsaalgaenge(root):
    s=skin()
    for f in SIDES:
        # Apse to south, two superposed runs of five richly inlaid arches.
        p=len(s["v"])
        for j in range(6):
            x=-4.57+1.828*j
            marble_pier(s,x,0,.024,3.403,.196,"porphyry","gilt","siena",28)
            marble_pier(s,x,0,6.04,2.236,.143,"lapis","leaf","siena",24)
            strip(s,"carrara",x-.247,x+.247,.022,5.662,.83,.708,.013)
            strip(s,"tessera",x-.226,x+.226,-.306,5.661,.56,.087,.036)
            strip(s,"gilt",x-.294,x+.294,.031,6.057,.142,.776,.022)
            strip(s,"gilt",x-.364,x+.364,.008,3.475,.091,.798,.012)
            for t in (3.487,8.292):
                dx=.313 if t<6 else .218
                strip(s,"gilt",x-dx,x+dx,-.344,t,.146,.138,.012)
                for n in range(6):
                    u=x+(n-2.5)*dx/3.17
                    florets(s,u,-.414,t,.04,"gilt","ruby",4)
        for j in range(5):
            u=(j-2)*1.828
            for i in range(2):
                z,r,y=(3.524,.702,-.314) if i==0 else (8.328,.748,-.238)
                spring(s,"vault-blue" if not i else "ochre",u,y,z,5.253 if not i else 9.678,
                       1.828,.682 if not i else .547,18)
                arch(s,"siena",u,y+.046,z,r,.921,.613,25)
                mosaic_arch(s,u,y-.019,z,r,.317 if not i else .286,.111,17,
                            "tessera" if not i else "gilt","gesso")
                # Painted soffits and stars in the spandrels.
                for m in range(17):
                    a=(m+.5)*pi/17
                    x=u+(r-.014)*cos(a)
                    h=z+(r-.014)*sin(a)
                    for Y in (.009,.179):
                        oval(s,"leaf",(x,Y,h),(.042,.042,.039),6,4)
                for d in SIDES:
                    p0=u+d*.855
                    X=p0-.073*d
                    florets(s,X,y-.035,z+.894,.126,"leaf","lapis" if i else "tessera")
                    for m in range(6):
                        t=u+d*(.354+m*.089)
                        Z=z+sqrt(max(0,1.09**2-(t-u)**2))+.076
                        trace(s,"leaf",[(t,Z),(t+d*.013,Z+.053),(t-.085*d,Z+.264)],y-.028,.012,3)
            twining(s,u,-.306,4.934,1.836,.464,"vault-blue",5)
            parapet_panel(s,u,-.179,5.299,1.493,2)
            band(s,u-.919,u+.92,-.346,5.133,.192,12,"malachite")
            band(s,u-.911,u+.911,-.279,9.503,.193,12,"lapis")
        for z,d,h,k in ((5.265,.924,.178,"siena"),(5.353,.814,.048,"gilt"),
                 (6.088,.721,.059,"ormolu"),(9.658,.66,.214,"tessera")):
            strip(s,k,-4.905,4.905,.026,z,h,d,.018)
        # Angle drums and gold panels in the deep southern corners.
        for f1 in SIDES:
            x=f1*4.783
            strip(s,"porphyry",x-.213,x+.213,.376,2.569,5.231,.522)
            strip(s,"ochre",x-.231,x+.231,.36,7.475,4.479,.544)
        place(s,p,WIDTH*f,ROOM,-E*f)
    finish(s,"thronsaal-arcades",root,(*west(THRONE_X,0),H3),BEND)
    s=skin()
    # Narrow ambulatory and gallery behind the two arcades. The
    # eastern aisle connects to the great stair, the western to the Söller.
    for f in SIDES:
        p=len(s["v"])
        strip(s,"ochre",-5.761,5.739,.098,5.173,10.479,.218)
        strip(s,"tessera",-5.761,5.739,-.631,5.162,.212,1.519)
        strip(s,"umber",-5.756,5.758,-.644,9.591,.181,1.529)
        for i in range(2):
            z=i*5.261
            strip(s,"siena",-5.74,5.76,-.017,z+.613,1.168,.108)
            band(s,-5.721,5.741,-.046,z+1.143,.187,62,"malachite")
            band(s,-5.743,5.742,-.042,z+4.01,.216,71,"velvet")
            for j in range(5):
                u=(j-2)*1.994
                if f<0 and j%2==0:
                    if j==0 and not i:
                        timber(s,u,-.164,.053,1.569,3.297,True,"chestnut",True)
                        mosaic_arch(s,u,-.178,2.569,.784,.177,.117,18)
                    else:
                        palace_light(s,u,-.154,z+1.116,1.76,2.448,2 if i==0 else 3)
                elif f>0 and j==0:
                    timber(s,u,-.183,z+.022,1.706,3.352,True,"walnut",True)
                    mosaic_arch(s,u,-.202,z+2.542,.844,.169,.139,21)
                else:
                    strip(s,"bavaria",u-.885,u+.885,-.117,z+2.528,2.561,.072)
                    gilt_border(s,u,-.166,z+2.533,1.812,2.587,"gilt",.074)
                    panel_figure(s,u+.241,-.181,z+1.389,2.191,"crimson" if j%2 else "gesso",
                          0,f,"emerald" if j%2==0 else "bavaria")
                    panel_figure(s,u-.457,-.213,z+1.371,1.357,"burr",0,0,"ochre")
        place(s,p,6.*f,ROOM-.954,-E*f)
    throne_finish(s,"thronsaal-aisles",root)

# Assembly: thronapsis
def thronapsis(root):
    s=skin()
    R=3.879
    z0=7.788
    # Cylindrical lower wall. Its radial front normal points INWARD.
    turn(s,"crown",[(R,z0+.014),(R,1.451)],94,(0,APSE,0),arc=(E,3*E))
    for h,r,k in ((1.667,.104,"ormolu"),(1.776,.043,"gilt"),(4.602,.049,"leaf"),
                (4.693,.067,"malachite"),(4.796,.093,"gilt"),(7.749,.034,"ochre")):
        ring(s,k,R-.069,h,r,87,7,(0,APSE,0),(E,3*E))
    s0=len(s["v"])
    # Embossed golden palms on the lower wall.
    for m in range(19):
        X=(m-9)*pi*R/19.
        for j in range(5):
            T=1.906+j*.546
            x=X+(.061 if j%2 else -.061)
            for f in SIDES:
                trace(s,"leaf",[(x,T),(x+f*.182,T+.217),(x+f*.12,T+.46),
                    (x,T+.512)],-.02,.015,5)
                for N in range(5):
                    u=x+f*(.133+.018*N)
                    h=T+.081+.053*N
                    fresco(s,"gilt",-.039,[(u,h),(u-f*.094,h+.096),(u+f*.063,h+.068),
                                     (u+f*.104,h+.009)])
                trace(s,"ormolu",[(x,T),(x+f*.194,T+.106),(x+f*.203,T+.339),
                        (x+f*.1,T+.358),(x+f*.076,T+.299)],-.031,.019,4)
            florets(s,x,-.044,T+.178,.097,"leaf",None,6)
            florets(s,x,-.032,T+.434,.039,"gilt","darkgold",6)
    # Six crowned saints between seven trees on the upper drum.
    for m in range(7):
        x=(m-3)*1.676
        trace(s,"burr",[(x,4.841),(x+.018,5.693),(x-.011,6.585),(x,7.114)],-.019,.046,4)
        for q in range(15):
            h=4.947+q*.136
            fresco(s,"siena",-.077,[(x-.059,h),(x,h+.061),(x+.057,h),(x,h-.052)])
        for f in SIDES:
            for n in range(6):
                W=.743-.112*n
                H=6.869+.143*n
                fresco(s,"spruce" if n%2 else "forest",-.078,[(x,7.059),(x+W*.173*f,H+.067),
                       (x+.553*W*f,H+.113),(x+W*f,H-.067),(x+W*.693*f,H+.019),(x,6.956)])
                trace(s,"mist",[(x,6.994),(x+.47*W*f,H+.081),(x+W*f,H-.061)],-.084,.007,3)
        if m==6:continue
        x+=.838
        garment=("velvet","gesso","lapis","siena","malachite","russet")[m]
        panel_figure(s,x,-.072,4.889,2.061,garment,0,1 if m%2 else -1,"ivory")
        diamonds(s,x-.19,x+.19,-.125,6.852,.176,5,"gilt","velvet",.003)
        strip(s,"gilt",x-.182,x+.182,-.127,6.804,.046,.028,.003)
    # Bend the horizontal painting to the wall. The controls are
    # arc lengths along the wall, preserving the width of the figures.
    for j in range(s0,len(s["v"])):
        u,v,h=s["v"][j]
        a=u/R
        s["v"][j]=((R+v)*sin(a),APSE+(R+v)*cos(a),h)
    throne_finish(s,"apse-six-kings",root)
    s=skin()
    for f in SIDES:
        p=len(s["v"])
        W=4.238
        strip(s,"ochre",-W*.5,W*.5,.137,4.158,8.449,.279)
        strip(s,"crown",-W*.5,W*.5,.088,2.249,4.582,.231)
        for j in range(6):
            x=(j-2.5)*.68
            X=x-.342
            pier(s,("porphyry","emerald","lapis")[j%3],X,-.059,3.572,.886,.067,15,"ivory",True)
            arch(s,"leaf",x,-.115,4.416,.316,.399,.159,17)
            panel_figure(s,x,-.113,1.609,2.166-.121*(j%2),
             ("gesso","bavaria","russet","emerald","porphyry","gesso")[j],0,0,("velvet","ochre","lapis")[j%3])
        for j in range(3):
            h=4.822+j*.082
            strip(s,("siena","gilt","carrara")[j],-W*.5,W*.5,-.091,h,.095,.314,.011)
        twining(s,0,-.07,5.417,4.164,.627,"lapis",8)
        for x in (-1.342,1.342):gilt_border(s,x,-.142,5.429,1.208,.684,"gilt",.061)
        palace_light(s,0,-.159,6.009,2.893,2.262,3)
        band(s,-2.004,2.004,-.013,5.877,.181,17,"malachite")
        place(s,p,f*R,4.033,-E*f)
        # Broad piers flanking the stair at the termination of both aisles.
        x=f*4.921
        strip(s,"siena",x-1.084,x+1.084,2.437,5.222,10.658,1.032)
        strip(s,"crown",x-1.054,x+1.054,1.921,2.664,5.243,.089)
        for j in range(3):
            u=x+.646*(j-1)
            strip(s,"lapis" if j==1 else "vault-blue",u-.293,u+.293,1.837,2.722,3.586,.105)
            for t in range(13):
                h=1.084+.246*t
                florets(s,u,1.751,h,.1,"leaf","malachite" if t%2 else "velvet",7)
                for side in SIDES:
                    x0=u+.142*side
                    trace(s,"gilt",[(x0,h-.147),(u+.216*side,h),(x0,h+.123)],1.752,.012,4)
            gilt_border(s,u,1.778,2.624,.582,3.388,"leaf",.045)
            arch(s,"ivory",u,1.797,4.36,.268,.388,.134,16)
            pier(s,("malachite","porphyry","lapis")[j],u-.337,1.827,3.503,.826,.088,14,"ivory",True)
        for z in (.767,4.996,5.189):
            band(s,x-.983,x+.983,1.824,z,.214,12,"malachite")
        parapet_panel(s,x,1.92,5.313,1.926,2)
        for j in range(12):
            diamonds(s,x-.913,x+.913,1.835,6.292+j*.239,.242,8,"gesso","siena",0)
        gilt_border(s,x,1.822,7.628,1.924,3.092,"gilt",.081)
    throne_finish(s,"apostles-and-north-gallery",root)
    s=skin()
    # Semidome and barrel, with a starry dark edging.
    turn(s,"crown",[(R*cos(t),z0+R*sin(t)) for t in circle(E,0,47)],89,
         (0,APSE,0),arc=(E,E*3))
    arch(s,"ochre",0,2.,z0,R,R+.166,APSE-1.976,83)
    for Y in (2.076,2.497,3.668,4.839,5.878,6.098):
        astragal(s,"leaf",0,Y,z0,R-.053,.067,61)
        astragal(s,"malachite",0,Y+.128,z0,R-.027,.045,68)
    for i in range(21):
        a=(i+.5)*pi/21
        X=R*cos(a)
        h=z0+R*sin(a)
        for Y in (3.046,4.236,5.396):
            p=len(s["v"])
            florets(s,0,-.042,0,.21,"russet" if Y<3.5 else "leaf","tessera",6)
            for j in range(p,len(s["v"])):
                u,v,q=s["v"][j]
                s["v"][j]=(X+v*cos(a)+u*sin(a),Y+q,h+v*sin(a)-u*cos(a))
    # Paint the central group on the hemisphere, directly above the
    # capitals. Project the robe outlines at constant horizontal height.
    p=len(s["v"])
    for f in SIDES:
        panel_figure(s,1.444*f,-.057,8.016,1.923,"lapis" if f<0 else "velvet",0,f,"siena")
        panel_figure(s,2.487*f,-.061,8.791,1.176,"ivory",1,0,"gesso")
    for j in range(12):
        a=tau*j/12
        u=1.119*cos(a)
        h=9.413+1.276*sin(a)
        medallion(s,u,h,-.043,.168,"ivory","siena")
        oval(s,"almond",(u,-.067,h),(.071,.026,.105),10,6)
        for f in SIDES:
            fresco(s,"gesso",-.054,[(u+.063*f,h),(u+.286*f,h+.196),(u+.242*f,h-.011),(u+.098*f,h-.087)])
    panel_figure(s,0,-.136,8.341,2.187,"gesso",0,1,"ivory")
    for j in range(p,len(s["v"])):
        x,y,z=s["v"][j]
        s["v"][j]=(x,APSE+y+sqrt(max(.003,R*R-x*x-(z-z0)**2)),z)
    spring(s,"gilt",0,1.844,z0,12.911,R*2,.244,72)
    mosaic_arch(s,0,1.691,z0,R-.013,.463,.318,61,"ochre","gesso")
    throne_finish(s,"christ-and-angels",root,"throne")

# Assembly: sternkuppel
def sternkuppel(root):
    s=skin()
    ha,hb,R=9.507,12.727,4.584
    pivot=.5*(ha+hb-R*R/(hb-ha))
    RR=R*R+(hb-pivot)**2
    # Spherical pendentives span from the corners to a circular rim.
    # The lunette heads are real arches against the lateral vaults.
    for j in range(4):
        p=len(s["v"])
        for sign in SIDES:
            rows=[]
            for a in circle(0,pi*.25,35):
                u=R*sin(a)*sign/cos(a)
                x0=R*sin(a)*sign
                y0=R*cos(a)
                ring1=[]
                for t in circle(0,1,18):
                    x=x0+(u-x0)*t
                    y=y0+(R-y0)*t
                    h=pivot+sqrt(max(.001,RR-x*x-y*y))
                    ring1.append((x,y,h))
                rows.append(ring1)
            loft(s,"crown",rows[::sign],closed=False,smooth=True)
        for r,wd,k in ((R,.047,"leaf"),(R-.113,.047,"lapis"),(R-.184,.025,"gesso"),
                        (R-.269,.066,"cobalt"),(R-.347,.028,"leaf")):
            pts=[(r*cos(a),R-.063,pivot+sqrt(max(.001,RR-R*R-r*r*cos(a)**2))-(R-r))
                       for a in circle(0,pi,67)]
            tube(s,k,pts,wd,7)
        # Monumental semi-circular painted fields over three sides.
        if j:
            X=[R*cos(a) for a in circle(0,pi,68)]
            path=[(x,pivot+sqrt(max(.001,RR-R*R-x*x))) for x in X]
            profile(s,"ochre",0,R-.014,[(-R,ha-.115),(R,ha-.115)]+path,.346)
            for f in SIDES:
                fresco(s,"siena",R-.063,[(f*4.343,9.688),(f*3.068,10.637),
                     (f*2.411,10.744),(f*.134,10.063),(f*.024,9.638)])
            for i in range(-9,10):
                x=i*.429
                z=9.694+.047*cos(i*2.74)
                h=2.309-.142*abs(i)+.135*sin(1.73*i+j)
                if i%3==0:h-=.147
                if not i:h+=.158
                panel_figure(s,x,R-.077-(9-abs(i))*.074,z,h,
                    ("cobalt","velvet","siena","ivory","malachite","burr")[(i+j+10)%6],
                    0,1 if i>0 else -1,("ochre","bavaria","russet","gesso")[(i+12)%4],not i%2)
            strip(s,"gilt",-R,R,R-.169,ha+.057,.152,.254,.019)
            if j==2:
                for x,w in ((-2.269,1.868),(2.269,1.868),(0,2.672)):
                    mosaic_arch(s,x,R-.073,8.441,w/2-.201,.333,1.163,23,"siena","leaf")
                    arch(s,"ochre",x,R-.013,8.441,w/2+.093,w/2+.352,.337,29)
        place(s,p,0,0,j*E)
    for i in range(4):
        # Angels span the diagonals on the four spherical corners.
        start=len(s["v"])
        panel_figure(s,0,0,0,1.512,"velvet" if i%2 else "bavaria",1,1,"ivory")
        for j in range(start,len(s["v"])):
            x,y,t=s["v"][j]
            r=6.135-t
            h=pivot+sqrt(max(.001,RR-r*r-x*x))
            s["v"][j]=(x,r+y-.059,h+y-.141)
        place(s,start,0,0,pi*.25+i*E)
    for r,z,w,k in ((R,hb,.102,"ormolu"),(4.513,12.756,.08,"leaf"),(4.449,12.833,.059,"lapis"),
                       (4.398,12.893,.052,"gilt")):
        ring(s,k,r,z,w,156,8)
    for i in range(157):
        a=i*tau/157
        x,y,t=radial(a,4.479,12.669)
        oval(s,"leaf" if i%2 else "gilt",(x,y,t),(.052,.049,.052),8,5)
    place(s,0,0,ROOM)
    throne_finish(s,"pendentives-and-lunettes",root,"throne")
    s=skin()
    # The blue cap rises only 1.20 m above the central rim. Sample
    # the sphere along its shallow arc; embed the rays and gilded stars
    # on the concave face, preserving a 14 m clear height at centre.
    R=4.561
    g=1.217
    r0=(R*R+g*g)/(2*g)
    phi=asin(R/r0)
    turn(s,"vault-blue",[(r0*sin(a),14-r0+r0*cos(a)) for a in circle(0,phi,43)],128)
    for i in range(15):
        r=.461+i*.269
        n=round(r*tau/.309)
        for j in range(n):
            a=tau*(j+.483*(i%2))/n
            x,y,t=radial(a,r,0)
            z=13.979-r0+sqrt(r0*r0-r*r)
            p=len(s["v"])
            for k in range(10):
                b=tau*k/10
                c=.05 if k%2==0 else .018
                X=x+c*cos(b)
                Y=y+c*sin(b)
                s["v"].append((X,Y,13.984-r0+sqrt(r0*r0-X*X-Y*Y)))
            face(s,"leaf",list(range(p,p+10))[::-1])
    for i in range(92):
        a=tau*i/92
        R=2.697+1.548*(i%2)
        tube(s,"gilt",[(r*sin(a+.013*sin(8*r)),-r*cos(a+.013*sin(8*r)),
                 13.971-r0+sqrt(r0*r0-r*r)) for r in circle(.111,R,33)],
             [.026-.019*j/33 for j in range(34)],6)
    turn(s,"leaf",[(0,13.749),(.184,13.804),(.161,13.874),(.437,13.962),(.347,13.99),(0,14.)],44)
    for j in range(16):
        x,y,z=radial(j*tau/16,.262,13.888)
        oval(s,"gilt",(x,y,z),(.063,.064,.053),9,5)
    place(s,0,0,ROOM)
    throne_finish(s,"sky-with-gilt-stars",root,"throne")

# Assembly: thron_sued
def thron_sued(root):
    s=skin()
    # South return towards the two groups of paired lights.
    for i in range(2):
        a,b,z=(.024,3.423,3.514) if not i else (6.147,8.289,8.341)
        for index,x in enumerate((-3.19,-1.387,1.387,3.19)):
            r=(.171 if i else .187) if index in (1,2) else (.14 if i else .169)
            marble_pier(s,x,0,a,b-a,r,"lapis" if i else "porphyry","gilt","siena",25)
            strip(s,"leaf",x-1.926*r,x+1.926*r,.03,b+.032,.139,r*4.11,.017)
            if not i:
                strip(s,"siena",x-.226,x+.226,0,5.658,.864,.524,.018)
                strip(s,"tessera",x-.164,x+.164,-.262,5.705,.619,.039,.019)
                strip(s,"gilt",x-.302,x+.302,0,6.118,.113,.539,.013)
        for j,(x,w) in enumerate(((-2.2885,1.803),(0,2.774),(2.2885,1.803))):
            r=w/2-.204
            y=-.23
            spring(s,"tessera" if i else "cobalt",x,y,z,10.149 if i else 5.198,w,.568,26)
            arch(s,"siena",x,y+.041,z,r,w/2+.011,.47,27)
            mosaic_arch(s,x,y-.06,z,r,.283,.183,22,"leaf" if not i else "siena","ivory")
            if not i:parapet_panel(s,x,-.195,5.298,w-.21,3 if j==1 else 2)
            for f in SIDES:
                X=x+f*w*.333
                florets(s,X,-.28,z+(r+.349)*.84,.137,"gesso","tessera" if not i else "russet",7)
                if not j==1:
                    trace(s,"leaf",[(x+.21*f,z+1.022),(x+f*.367,z+1.314),
                         (x+f*.55,z+1.339),(x+f*.693,z+1.227),(x+f*.506,z+1.196)],-.284,.026)
            if j!=1:
                twining(s,x,-.227,z+1.472,w,.307,"cobalt" if not i else "tessera",6)
        for f in SIDES:
            x=f*3.935
            strip(s,"siena" if not i else "ochre",x-.752,x+.752,.111,z-.834,
                  5.181 if not i else 5.227,.594)
            if not i:
                strip(s,"porphyry",x-.619,x+.621,-.171,1.829,3.556,.133)
                strip(s,"cobalt",x-.646,x+.633,-.216,4.388,1.471,.082)
                twining(s,x,-.253,4.377,1.298,.841,"cobalt",3)
                twining(s,x,-.254,4.923,1.253,.3,"cobalt",4)
                band(s,x-.681,x+.681,-.247,3.57,.231,9,"malachite")
                parapet_panel(s,x,-.194,5.292,1.372,1)
            else:
                for m in range(13):diamonds(s,x-.536,x+.536,-.219,6.314+m*.225,.232,6,"gesso","siena",0)
                gilt_border(s,x,-.247,7.694,1.112,3.116,"gilt",.105)
    strip(s,"siena",-4.919,4.919,.221,5.241,.193,1.306,.022)
    strip(s,"gilt",-4.873,4.873,.031,6.141,.111,.554,.016)
    band(s,-4.771,4.771,-.311,5.107,.131,74,"malachite",False)
    # Twin lower pairs, triple upper lights beside St George and St Michael.
    rect(s,"ochre",-6.077,1.766,-.024,6.063,1.897,10.982)
    for i in range(2):
        z=5.258*i
        strip(s,"siena",-5.907,5.906,1.674,z+.479,.814,.197)
        band(s,-5.946,5.938,1.516,z+.882,.209,56,"lapis")
        for f in SIDES:
            palace_light(s,f*2.434,1.456,z+1.086,2.058,2.149 if not i else 2.612,2+i)
            x=4.687*f
            strip(s,"tessera",x-.861,x+.861,1.618,z+2.534,2.743,.152)
            panel_figure(s,x,1.521,z+1.304,2.265,"malachite",1,0,"siena")
            gilt_border(s,x,1.454,z+2.529,1.826,2.891,"gilt",.071)
        strip(s,"tessera",-1.178,1.178,1.639,z+2.836,3.733,.317)
        gilt_border(s,0,1.392,z+2.822,2.374,3.749,"gilt",.103)
        panel_figure(s,0,1.363,z+1.236,3.187,"lapis" if i else "velvet",1,1,"ivory")
    strip(s,"umber",-5.954,5.912,1.04,5.129,.267,1.669)
    strip(s,"ochre",-5.967,5.975,1.029,9.882,.278,1.892)
    place(s,0,0,-8.215,pi)
    throne_finish(s,"south-wall-lights",root)

# Assembly: altarstufen
def altarstufen(root):
    s=skin()
    A=1.84
    B=5.77
    step=(B-A)/9
    rise=ALTAR/9
    for i in range(9):
        y=A+step*i
        h=rise*(i+1)
        rect(s,"carrara",-3.241,y,-.069,3.241,y+step+.001,h-.039)
        box(s,"ivory",(0,y+.047,h-.047),(5.764,.139,.088),bevel=.018)
        for j in range(4):
            x=(j-1.5)*1.39
            box(s,"carrara",(x,y+.462*step,h-.021),(1.386,step+.019,.044),bevel=.004)
    for f in SIDES:
        x=f*2.89
        for j in range(8):
            y=A+.247+j*.445
            z=(y-A)*rise/step
            turn(s,"tessera",[(.056,-.026),(.086,.094),(.071,.169),(.051,.224),
                   (.052,.439),(.064,.451),(.071,.497),(.063,.568)],14,(x,y,z))
            capitals(s,x,y,z+.61,.068,9,"ormolu")
            for t in (.249,.492):
                ring(s,"gilt",.063,t+z,.009,14,6,(x,y,0))
        # Ramp built from short pierced blocks, its railing follows
        # the incline while the balusters remain vertical.
        p=len(s["v"])
        for j in range(9):
            X=.029+(j+.5)*.445
            spring(s,"carrara",X,0,.578,1.052,.449,.261,14)
            arch(s,"carrara",X,-.025,.578,.166,.228,.302,17)
            astragal(s,"siena",X,-.022,.578,.176,.012,18)
        strip(s,"carrara",-.148,B-A+.241,.119,1.045,.077,.41,.016)
        strip(s,"ivory",-.126,B-A+.218,.114,.959,.071,.328,.014)
        for j in range(p,len(s["v"])):
            u,v,t=s["v"][j]
            s["v"][j]=(u,v,t+u*rise/step)
        place(s,p,x+.122,A,E)
        for t in (0,1):
            y=B if t else A
            z=ALTAR*t
            box(s,"carrara",(x,y,z+.531),(.444,.479,1.137),bevel=.018)
            box(s,"ivory",(x,y,z+1.109),(.543,.579,.101),bevel=.018)
            box(s,"tessera",(x,y,z+1.158),(.357,.428,.032),bevel=.008)
            strip(s,"carrara",x-.302,x+.302,y,z+.115,.222,.622,.016)
            gilt_border(s,x,y-.246,z+.592,.353,.811,"ivory",.029)
        # Tilework running up the narrow margins outside the rails.
        for i in range(9):
            y=A+step*i
            z=(i+1)*rise
            for j in range(3):
                X=f*(3.266+.224*j)
                box(s,"umber",(X,y+step*.5,z-.034),(.238,step+.004,.081))
                for m in range(2):
                    U=y+step*(.25+.5*m)
                    box(s,"gesso",(X,U,z+.009),(.127,.137,.008),pi/4)
                    stone_inlay(s,"burr",poly(5,.047,X,U),z+.014)
    rect(s,"carrara",-3.992,B-.086,.012,3.997,APSE+.177,ALTAR)
    # The planned throne was never erected. Keep the upper platform
    # deliberately empty, with its cream square in the patterned pavement.
    arc=[(3.929*cos(a),APSE+3.929*sin(a)) for a in circle(0,pi,78)]
    prism(s,"tessera",arc,.181,ALTAR)
    for j in range(20):
        Y=B+.101+.206*j
        for i in range(-19,20):
            X=i*.2
            if hypot(X,max(0,Y-APSE))>3.816:continue
            box(s,"gesso",(X,Y,ALTAR+.004),(.196,.201,.009))
            stone_inlay(s,"alpine" if (j+i)%2 else "tessera",poly(8,.089,X,Y),ALTAR+.01)
            box(s,"siena",(X+.1,Y+.098,ALTAR+.009),(.049,.049,.009),.785)
    for i in range(4):
        for j in range(4):
            box(s,"carrara",((i-1.5)*.713,7.729+(j-1.5)*.698,ALTAR+.018),
                      (.708,.694,.028),bevel=.002)
    for f in SIDES:
        for y in (6.473,8.794):
            box(s,"gilt",(1.199*f,y,ALTAR+.032),(.49,.481,.007))
            stone_inlay(s,"porphyry",poly(24,.14,1.199*f,y),ALTAR+.038)
    throne_finish(s,"apse-marble-stairs",root)

# Assembly: saengerleuchter
def saengerleuchter(root):
    holder=node("saal-kronleuchter",root,(0,AXIS,H4),display_layer="furnishing")
    s=skin()
    R=.882
    z=3.982
    for j in range(6):
        az=tau*j/6
        gold_arc(s,az,R,.5*R,-tau/3,tau/3,z,9)
        necklace(s,az,R*1.49,z+.391,.11,7.421,28,"gilt",.0087)
        bead(s,radial(az,.12,7.32),radial(az,R*1.45,z+.396),.007,"darkgold")
        a=az+pi/6
        necklace(s,a,R*.863,z+.379,.058,6.122,17,"leaf")
        bead(s,radial(a,.021,z+.174),radial(a,R*.869,z+.174),.024,"gilt")
        x,y,h=radial(a,R*.866,z+.156)
        turn(s,"leaf",[(.001,-.356),(.046,-.27),(.061,-.201),(.043,-.161),(.046,.296),
             (.108,.378),(.065,.45),(.054,.589),(.089,.604),(0,.806)],13,(x,y,h))
        for t in (.098,.411):
            ring(s,"gilt",.092,h+t,.016,13,6,(x,y,0))
    ring(s,"leaf",.295,z+.173,.021,34,7)
    turn(s,"ormolu",[(.001,z-.452),(.038,z-.329),(.143,z-.22),(.08,z-.117),(.109,z+.042),
          (.313,z+.137),(.294,z+.217),(.111,z+.349),(.046,z+.383),(.043,6.001),(.13,6.128),
          (.087,6.208),(.039,6.281),(.031,7.099),(.136,7.33),(.176,7.508),(.041,7.632),
          (.031,7.816),(.189,7.933),(.214,8.197)],32)
    for zz,r in ((z+.271,.191),(z+.603,.081),(6.058,.133),(7.336,.174),(7.505,.196),(7.911,.211)):
        ring(s,"leaf",r,zz,.022,22,8)
    for i in range(9):
        a=i*tau/9
        x,y,t=radial(a,.196,7.421)
        oval(s,"ruby" if i%2==0 else "lapis",(x,y,t),(.042,.042,.061),8,6)
        taper_socket(s,x,y,t+.051,.309)
    src=finish(s,"saal-cluster",holder,(-35.600,0,0))
    for x in (-27.133,-20.313):repeat(src,holder,(x,0,0))
    # Gilded free-standing branched candelabra on dark square plinths.
    s=skin()
    box(s,"onyx",(0,0,.048),(.642,.642,.081),bevel=.012)
    box(s,"ormolu",(0,0,.082),(.599,.599,.04),bevel=.012)
    for j in range(4):
        i=len(s["v"])
        beam(s,"gilt",(0,-.036,.314),(0,-.372,.111),.11,.127)
        oval(s,"leaf",(0,-.328,.162),(.071,.089,.082),11,7)
        place(s,i,0,0,(j+.5)*pi*.5)
    turn(s,"gilt",[(.265,.137),(.299,.203),(.138,.297),(.136,.456),(.148,.498),(.084,.542),
         (.047,1.928),(.116,1.99),(.119,2.061),(.086,2.102),(.11,2.176),(.037,2.264),
         (.029,2.542),(.096,2.611),(.033,2.682)],23)
    for t,r in ((.272,.239),(.484,.162),(.676,.091),(1.74,.073),(1.962,.137),(2.278,.092)):
        ring(s,"leaf",r,t,.022,19,6)
    for l,(n,D,h) in enumerate(((10,.487,2.111),(6,.261,2.463))):
        ring(s,"darkgold",D,h-.141,.017,39,6)
        for j in range(n):
            a=(j+l*.37)*tau/n
            x,y,z=radial(a,D,h)
            tube(s,"gilt",curve([radial(a,r,h+t) for r,t in ((.022,-.304),(.249,-.286),
                     (D*.889,-.298),(D,-.158),(D,0))],4),.021,7)
            oval(s,"leaf",(x,y,z-.149),(.034,.034,.062),8,5)
            taper_socket(s,x,y,z,.323,1.19)
            if not l:
                a+=pi/n
                x,y,z=radial(a,D,h-.139)
                taper_socket(s,x,y,z,.365,.965)
                oval(s,"gilt",(x,y,z-.058),(.043,.043,.071),8,6)
    taper_socket(s,0,0,2.69,.344,1.379)
    for h,(x,y,z) in enumerate(s["v"]):s["v"][h]=(x,y,z*1.114)
    src=finish(s,"stehender-leuchter",holder,(-35.032,-3.43,.012))
    for x in (-28.426,-23.002,-17.239):
        repeat(src,holder,(x,-3.43,.012))
    for x in (-34.721,-28.391,-22.862,-17.194):
        repeat(src,holder,(x,3.43,.012),pi)

# Assembly: saengerbaenke
def saengerbaenke(root):
    seat=node("saal-baenke",root,(0,AXIS,H4),display_layer="furnishing")
    for row in range(2):
        s=skin()
        # Fitted timber frame and three individually piped brocade backs.
        stain="oak" if row==0 else "chestnut"
        cloth="velvet" if row==0 else "siena"
        box(s,stain,(0,.183,.787),(2.837,.118,.783),bevel=.032)
        box(s,"walnut",(0,-.093,.361),(2.923,.701,.102),bevel=.026)
        for z,u,k in ((.363,-.452,"gilt"),(.441,-.453,stain),(1.167,.111,"gilt"),(1.206,.136,stain)):
            strip(s,k,-1.466,1.466,u,z,.056,.073,.014)
        for j in range(3):
            x=(j-1)*.937
            box(s,cloth,(x,-.099,.476),(.929,.681,.108),bevel=.052)
            box(s,cloth,(x,.079,.848),(.905,.103,.591),bevel=.046)
            box(s,"tessera",(x,.017,.846),(.753,.036,.422),bevel=.017)
            gilt_border(s,x,-.013,.846,.771,.444,"leaf",.016)
            for f in SIDES:
                for i in range(12):
                    u=x+(i-5.5)*.061
                    florets(s,u,-.017,.846+f*.173,.029,"leaf",None,5)
                for i in range(7):
                    u=x+f*.361
                    florets(s,u,-.016,.846+(i-3)*.042,.017,"velvet",None,4)
                florets(s,x+f*.191,-.021,.846,.071,"gilt","forest",6)
            florets(s,x,-.023,.846,.122,"leaf","velvet",8)
            for i in range(9):
                oval(s,"leaf",(x+(i-4)*.09,-.463,.381),(.012,.012,.013),7,4)
        for j in range(4):
            x=(j-1.5)*.935
            for y in (-.387,.169):
                turn(s,stain,[(.042,0),(.063,.039),(.04,.086),(.029,.177),(.068,.239),(.057,.283),
                                 (.063,.339)],11,(x,y,0))
                for t,r in ((.049,.06),(.227,.068),(.288,.05)):
                    ring(s,"gilt",r,t,.009,10,5,(x,y,0))
            if j in (0,3):
                box(s,stain,(x,.102,.856),(.093,.114,.763),bevel=.017)
                oval(s,"gilt",(x,.112,1.273),(.039,.034,.063),10,6)
                tube(s,stain,curve([(x,.091,.979),(x,-.106,.87),(x,-.427,.756),
                                  (x,-.459,.627),(x,-.382,.524)],7),.055,9)
                oval(s,"leaf",(x,-.414,.729),(.071,.081,.064),10,8)
                for i in range(4):
                    tube(s,"ormolu",[(x,-.39+.097*i,.518),(x,-.279+.097*i,.757+.053*i)],.016,6)
        xs=(-38.673,-33.581,-28.631,-23.371,-18.182) if not row else (
            -38.278,-32.888,-27.498,-22.108,-16.718)
        y=4.468 if row else -4.556
        a=0 if row else pi
        src=finish(s,"brokat-bank",seat,(xs[0],y,.011),a)
        for x in xs[1:]:repeat(src,seat,(x,y,.011),a)

# Assembly: byzantinische_krone
def byzantinische_krone(root):
    # Four metres from the underside of the boss to the crown tip,
    # independent suspension chain. 8 x (3+4+3+2) = 96 wax lights.
    holder=node("byzantinische-krone",root,(*west(THRONE_X,ROOM),H3+2.798),BEND,display_layer="crown")
    s=skin()
    # Main lower rail and open-work middle drum.
    for j,(r,z,h) in enumerate(((1.492,.416,.318),(.914,1.942,.233),(.473,2.783,.172))):
        for x,w,k in ((0,.043,"ormolu"),(.175,.021,"leaf"),(.823,.018,"leaf"),(1,.041,"ormolu")):
            ring(s,k,r,z+x*h,w,142-j*21,8)
        for d in (-.041,.038):
            ring(s,"gilt",r+d,z+.218*h,.018,116,7)
        n=(96,64,32)[j]
        if j:
            annulus(s,"darkgold",r-.028,r+.022,z+.038,z+h-.048,n*2)
        for m in range(n):
            a=m*tau/n
            x,y,v=radial(a,r,z)
            turn(s,"gilt",[(.027,.031),(.044,.063),(.026,h*.39),(.021,h*.492),
                           (.032,.703*h),(.031,h-.017)],9,(x,y,v))
            if j or m%3==0:
                x,y,v=radial(a,r+.032,z+h*.51)
                oval(s,("ruby","lapis","emerald")[(m+j)%3],(x,y,v),(.039,.037,.051),9,6)
                q=len(s["v"])
                tube(s,"leaf",[(.053*cos(t),-.043,h*.516+.069*sin(t))
                      for t in circle(0,tau,13)],.011,6,False)
                place(s,q,x,y,a,z)
            if j==0:
                u,v,H=radial(a+.017,r,z-.05)
                oval(s,"leaf",(u,v,H),(.019,.021,.039),8,5)
                tube(s,"gilt",[radial(a+t*tau/n,r+.008,z-.009-.074*sin(pi*t))
                                 for t in circle(0,1,7)],.012,6)
    # Pelmet and star medallion under the centre, continuous hanging shaft.
    turn(s,"ormolu",[(0,0),(.071,.032),(.059,.178),(.141,.22),(.064,.321),(.272,.422),(.233,.543),
                (.284,.609),(.351,.642),(.253,.719),(.148,.897),(.104,1.079),(.078,1.137),
                (.069,1.693),(.138,1.721),(.099,1.839),(.107,2.147),(.241,2.21),(.112,2.373),
                (.037,2.411),(.086,2.759),(.36,2.936),(.455,2.967),(.407,3.019)],48)
    for z,r in ((.329,.105),(.48,.293),(.672,.334),(.932,.151),(1.106,.097),(1.747,.132),
                (1.834,.113),(2.187,.191),(2.362,.121),(2.796,.174),(2.943,.462)):
        ring(s,"leaf",r,z,.022,29,8)
    # Repoussé cap finished by an openwork little orb.
    turn(s,"gilt",[(.426,2.903),(.476,2.975),(.489,3.144),(.47,3.279),(.376,3.454),
                   (.216,3.596),(.084,3.641),(.078,3.724),(.042,3.794)],65)
    for z,r in ((2.989,.492),(3.092,.493),(3.208,.498),(3.613,.186),(3.712,.12)):
        ring(s,"leaf",r,z,.029,44,8)
    for i in range(16):
        a=i*tau/16
        tube(s,"ormolu",[radial(a,r,z) for r,z in ((.505,3.117),(.512,3.24),(.44,3.396),
                                        (.34,3.508),(.17,3.634))],.017,7)
        x,y,z=radial(a,.481,3.302)
        oval(s,"leaf",(x,y,z),(.042,.047,.072),9,6)
    oval(s,"gilt",(0,0,3.833),(.143,.143,.139),21,12)
    ring(s,"ormolu",.141,3.84,.017,24,6)
    turn(s,"gilt",[(.082,3.899),(.08,3.972),(.053,4.),(0,4.)],16)
    finish(s,"crown-four-metres",holder)
    s=skin()
    # One eighth of the crown. Lattice arms between the hollow rings
    # leave the view up to the cap open, even directly from underneath.
    for f in SIDES:
        rod(s,"gilt",(.068*f,-.144,.573),(.068*f,-1.494,.573),.017,8)
        rod(s,"ormolu",(.057*f,-.131,2.116),(.057*f,-.891,2.116),.017,8)
    for m in range(14):
        y=.166+m*.093
        for f in SIDES:
            bead(s,(.057*f,-y,.572),(-.057*f,-y-.093,.572),.011,"gilt")
        if m<8:
            bead(s,(.05,-y,2.119),(-.05,-y-.099,2.119),.013,"gilt")
    for m in range(6):
        y=.274+m*.202
        box(s,"darkgold",(0,-y,.582),(.137,.048,.062),bevel=.009)
    necklace(s,0,1.478,.853,.921,1.981,11,"ormolu",.015)
    necklace(s,0,.906,2.082,.409,2.934,8,"gilt",.014)
    # Projecting lanterns with a vaulted tabernacle and three flames.
    u=len(s["v"])
    box(s,"ormolu",(0,0,.579),(.305,.234,.423),bevel=.032)
    box(s,"leaf",(0,-.123,.612),(.24,.053,.336),bevel=.012)
    turn(s,"gilt",[(0,.056),(.076,.098),(.081,.176),(.151,.229),(.167,.331),(.15,.389)],17)
    for h,r in ((.214,.128),(.405,.178),(.771,.164),(.827,.143)):
        ring(s,"ormolu",r,h,.019,18,7)
    for f in SIDES:
        turn(s,"gilt",[(.036,.288),(.054,.389),(.031,.514),(.028,.767),(.063,.843),(.014,.991)],
              11,(.146*f,-.113,0))
        tube(s,"gilt",curve([(f*.094,-.012,.814),(f*.135,-.049,.929),
                (f*.203,-.031,1.062),(f*.217,0,1.238)],4),.027,9)
        taper_socket(s,f*.217,0,1.22,.398,1.291,True)
    arch(s,"ormolu",0,-.187,.839,.112,.186,.221,18)
    medallion(s,0,.843,-.167,.111,"gilt","lapis")
    florets(s,0,-.211,.839,.086,"leaf",None,8)
    for m in range(4):
        for f in SIDES:
            oval(s,"ruby" if m%2 else "lapis",(.097*f,-.16,.471+.08*m),(.019,.021,.023),7,6)
    taper_socket(s,0,-.027,.991,.462,1.416,True)
    place(s,u,0,-1.492)
    for i in range(4):
        a=(i+.921)*pi/20
        x,y,z=radial(a,1.486,.75)
        turn(s,"gilt",[(.021,0),(.066,.041),(.053,.067),(.063,.084),(.029,.115)],11,(x,y,z))
        taper_socket(s,x,y,z+.098,.367+(.106 if i in (1,2) else 0.),1.024,True)
    # Smaller rounded tabernacles alternate above the main level.
    q=len(s["v"])
    arch(s,"gilt",0,-.117,.283,.115,.179,.17,22)
    astragal(s,"leaf",0,-.154,.283,.168,.017,18)
    for f in SIDES:
        box(s,"gilt",(.148*f,-.029,.181),(.061,.156,.246),bevel=.011)
        taper_socket(s,.182*f,-.016,.321,.363,1.108,True)
    medallion(s,0,.434,-.108,.067,"gilt","ruby")
    taper_socket(s,0,-.033,.469,.412,1.113,True)
    place(s,q,0,-.921,0,2.045)
    for a in (.156,.616):
        x,y,z=radial(a,.482,2.943)
        taper_socket(s,x,y,z,.389,1.131,True)
    src=finish(s,"eight-crown-arches",holder)
    for j in range(1,8):repeat(src,holder,origin,tau*j/8)
    s=skin()
    necklace(s,0,0,3.946,0,10.962,56,"ormolu",.018)
    bead(s,(0,0,3.971),(0,0,10.972),.017,"darkgold")
    finish(s,"hanging-crown-chain",holder)

# Assembly: standleuchter
def standleuchter(root):
    s=skin()
    for j in range(3):
        p=len(s["v"])
        tube(s,"gilt",curve([(0,-.035,.371),(0,-.103,.252),(0,-.313,.136),
                                (0,-.333,.079)],4),.046,8)
        oval(s,"ormolu",(0,-.349,.083),(.066,.077,.079),9,6)
        tube(s,"gilt",curve([(0,-.089,.356),(0,-.213,.238),(0,-.337,.249),
                               (0,-.328,.302)],3),.013,7)
        place(s,p,0,0,tau*j/3)
    turn(s,"ormolu",[(.067,.221),(.127,.28),(.053,.358),(.062,.904),
              (.107,1.019),(.057,1.089),(.034,1.424),(.097,1.467),
              (.111,1.589),(.066,1.619),(.037,2.195),(.084,2.261),(.043,2.336)],19)
    for h,r in ((.317,.103),(.823,.076),(1.108,.062),(1.496,.103),(1.564,.124),(2.239,.083)):
        ring(s,"leaf",r,h,.014,16,6)
    for m,(n,d,h) in enumerate(((11,.397,1.874),(7,.246,2.087))):
        ring(s,"ormolu",d,h-.114,.013,n*5,5)
        for j in range(n):
            a=tau*(j+.47*m)/n
            tube(s,"gilt",curve([radial(a,r,z) for r,z in ((.034,h-.389),(.132,h-.366),
                       (d*.849,h-.209),(d,h-.179),(d,h))],4),.018,8)
            x,y,z=radial(a,d,h)
            oval(s,"gilt",(x,y,z-.119),(.037,.037,.052),9,5)
            taper_socket(s,x,y,z,.379,1.161)
    taper_socket(s,0,0,2.336,.403,1.339,True)
    h=node("thronsaal-candelabra",root,(*west(THRONE_X,0),H3))
    src=finish(s,"three-legged-candelabrum",h,(-3.934,1.268,.018))
    for x,y in ((3.934,1.268),(-3.492,-7.371),(3.492,-7.371)):
        repeat(src,h,(x,y,.018),pi if x<0 else 0.)

# Assembly: obergestein
def obergestein(root):
    masonry_surface("Schwangau limestone",{"schwangau":.377,"tufa":.356,"doorframe":.268,
                    "sunlit":.246,"shelf":.271,"inside":.243,"honey":.245,"sand":.271},
                    "lime",7.559,512,1886)
    masonry_surface("Gatehouse brick",{"brick":.268,"brick2":.27,"brick3":.331,"clay":.24,
                    "grout":.414,"gravel":.313,"grey":.198},"ashlar",2.224,288,1873)
    masonry_surface("Weathered limestone",{"quartz":.286,"split":.398,"quarry":.393,
                    "crust":.49,"gorge":.601,"damp":.57,"shale":.614},"rock",4.513,384,1876)
    masonry_surface("Patinated metal",{"slate":.153,"tin":.139,"verdigris":.192,"fold":.196,
                    "pitch":.117,"cast":.176},"ashlar",3.872,256,1892)
    masonry_surface("Palas oak",{"oak":.214,"walnut":.195,"fruitwood":.156,"burr":.278,
                    "chestnut":.246,"floor":.113,"plank":.123,"parquet":.108,"herring":.111},
                    "timber",1.572,288,1883)
    masonry_surface("Throne marble",{"carpet":.094,"carrara":.081,"porphyry":.114,
                    "ivory":.093,"siena":.08,"lapis":.097,"crown":.089},"polished",1.943,256,1884)

# Assembly: elevate
def elevate(root):
    root.location.z=BASE
