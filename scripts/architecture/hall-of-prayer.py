"""Hall of Prayer for Good Harvests and the Qigu altar.
The column circle, lip of the lower roof, three marble terraces and
altitude of the gilded finial are controlled independently. Metres.
The vertical axis is centred on the dragon and phoenix stone. +Y north.
"""
RADII=(45.15,39.65,34.10)
RISE=(0,1.798,3.498,5.2)
FLOOR=5.696
EAVE=12.10
GOLDEN=9.293
WELL=3.247
UP=Vector((0,0,1))
DEG=pi/180
SEED=[271205]
# Direction (0 = south), full stair width. In plan the northern two
# shoulders sit much closer to the main stair than the southern pair.
STAIRS=((0,6.48),(30,5.15),(90,5.36),(168,5.03),(180,6.48),(192,5.03),(270,5.36),(330,5.15))
# Barrel count, lip radius, wall radius, eave level, upper tile tangent.
EAVES=((336,16.300,10.837,12.625,14.948),(288,13.836,7.306,18.984,21.678),
       (216,10.421,1.148,26.576,33.548))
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

def local(t,r,z,a=0):return pos(a,r,z)+point(t*cos(a),t*sin(a))
def mould(s,key,profile,n=144):turn(s,key,profile,n)
def banded(s,k,v0,v1,z1,z2,a,b,n=6):
    annulus(s,k,v0,v1,z1,z2,n,(a,b))
def courbe(s,k,r,z0,z1,a,b,depth=.036,n=7):
    banded(s,k,r-depth*.5,r+depth*.5,z0,z1,a,b,n)
def block(s,k,x,y,z,w,d,h):box(s,k,(x,y,z),(w,d,h))
def rhythm(s,k,r,a,z,ext,count,sides=7):
    p=pos(a,r,z)
    line=[]
    for t in circle(.01,tau,count):
        q=ext*(.813+.187*cos(t*sides))
        line.append(p+point(q*cos(t)*cos(a),q*cos(t)*sin(a),q*sin(t)))
    tube(s,k,line,ext*.076,5)
def palette():
    for i,c in enumerate(("202545","1c2746","1b2b50","293352","1c2544","1c2447","232844","1b233c")):
        paint("blue"+str(i),c,.226,.185+i*.008)
    for i,c in enumerate(("beb6ab","cac2b3","e1d6c3","d0c4b4","d7cbbd","d9d2c3")):
        paint("marble"+str(i),c,.008,.657)
    for i,c in enumerate(("93918b","9b9991","a19e97","99948c","ada69a","b9b4a8")):
        paint("tile"+str(i),c,.025,.703)
    for i,c in enumerate(("4f4c48","544e49","544f4d","595551","535150","565454")):
        paint("polished"+str(i),c,.115,.315+i*.007)
    for i,c in enumerate(("847971","8b817a","887e75","857e76","837974","90867d")):
        paint("black-brick"+str(i),c,.042,.596)
    for k,c,m,r,l in [
        ("stone","e4ddce",.035,.58,0),("recess","9a907e",.014,.72,0),
        ("dragon-stone","a99f8e",.017,.655,0),("slate","433f3a",.046,.497,0),
        ("night","181d30",.223,.383,0),("mortar","151932",.021,.597,0),
        ("bronze","3a322d",.71,.398,0),("patina","4c5750",.649,.44,0),
        ("oxidation","61655d",.522,.487,0),("warm-stone","dbcebb",.014,.541,0),
        ("navy-glaze","202f52",.291,.212,0),("lapis","283c68",.25,.223,0),
        ("barrel","1d2746",.316,.289,0),("end-disc","344361",.269,.291,0),
        ("iron","38373b",.56,.395,0),("brass-pin","b68741",.605,.337,0),
        ("rosewood","762520",.14,.411,.022),("lacquer","9b2e22",.122,.327,.02),
        ("vermilion","b52e1e",.097,.331,.033),("mahogany","571e1d",.098,.427,.031),
        ("shaded","2c1917",.078,.516,.023),("pattern-green","26817c",.068,.483,.099),
        ("lake","62a9a0",.074,.47,.056),("ting","49909c",.076,.466,.057),
        ("cloud","9cbcaf",.139,.44,.053),("jade","134445",.078,.478,.046),
        ("beam","152842",.146,.429,.044),("indigo","1e3f74",.14,.447,.061),
        ("ultra","192f91",.135,.404,.091),("cobalt","0d29a0",.152,.327,.073),
        ("yellow","e0b459",.412,.361,.098),("gold","e4ae52",.646,.313,.129),
        ("gilt","f6ce74",.669,.302,.131),("bronze-gilt","aa7027",.652,.373,.055),
        ("pale-gilt","fce4a7",.611,.329,.076),("outer-gold","ecaf36",.76,.231,0),
        ("wine","681f1e",.043,.517,.032),("carpet","82261f",.034,.754,.038),
        ("off-white","dccdac",.04,.638,.037),("censer","42635f",.472,.35,.044)]:
        paint(k,c,m,r,light=l)
def tone(key,n=6):return key+str(int(sample(SEED,0,n)))

def slope_at(i,t):
    count,R,r,z,b=EAVES[i]
    a,v,k=[(.378,1.032,-.41),(.989,-.166,.177),(.746,-.334,.161)][i]
    return mix(R,r,t),mix(z,b,t*(a+t*(v+t*(k+t*(1-a-v-k)))))

def painted(kind):
    # Brush paths in a local rectangle. Each starts at full pressure
    # and ends at the indicated fraction of that width. Points run from
    # -1 to 1 in both axes so they can follow a curved architrave too.
    if kind=="phoenix":
        strokes=[
            ([(-.58,.37),(-.639,.034),(-.348,-.564),(.017,-.481),(.469,-.19),(.825,-.389)],1,.21),
            ([(-.489,-.261),(-.349,.268),(.018,.59),(.187,.382),(.044,.111),(-.208,.016),(-.138,.175)],.58,.21),
            ([(-.72,.252),(-.598,.514),(-.451,.499),(-.364,.227),(-.625,.165),(-.804,.234),(-.936,.106)],.74,.19),
            ([(-.573,.484),(-.216,.826),(.116,.82),(.344,.591)],.56,.16),
            ([(-.477,-.389),(-.768,-.352),(-.611,-.751),(-.348,-.892),(-.461,-.64)],.49,.22)]
        for j in range(4):
            q=j*.238
            strokes.append(([(-.114,-.381),(.179,.081-q*.287),(.423,.57-q*.757),(.697,.782-q),
                (.944,.62-q),(.783,.421-q*.82),(.638,.512-q*.81)],.571,.18))
        for j in range(3):
            q=j*.146
            strokes.append(([(-.324,-.397),(.162,-.708+q),(.447,-.79+q),(.79,-.617+q),(.912,-.757+q)],.386,.116))
    else:
        strokes=[
            ([(-.651,.273),(-.497,.653),(-.191,.423),(-.296,-.307),(.052,-.555),(.447,.097),
               (.273,.657),(.096,.462),(.371,-.067),(.743,.143),(.921,.548)],1.097,.426),
            ([(-.62,.221),(-.745,.216),(-.856,.032),(-.809,-.118),(-.578,.003),(-.504,.264)],.936,.48),
            ([(-.744,-.044),(-.819,-.224),(-.417,-.147),(-.226,.023)],.78,.373),
            ([(-.604,.302),(-.679,.571),(-.524,.841),(-.332,.826)],.729,.214),
            ([(-.704,.099),(-.92,.169),(-.909,.469),(-.754,.5)],.558,.159),
            ([(-.662,-.147),(-.763,-.417),(-.572,-.688),(-.593,-.437)],.494,.199),
            ([(-.349,.025),(-.011,.163),(-.068,.611),(-.197,.762)],.737,.296),
            ([(-.222,-.35),(-.426,-.439),(-.382,-.716),(-.129,-.766)],.742,.314),
            ([(.241,-.388),(.521,-.476),(.607,-.73),(.85,-.616),(.712,-.452)],.764,.293),
            ([(.353,.438),(.643,.482),(.691,.781),(.889,.819)],.701,.238),
            ([(.491,-.09),(.758,-.212),(.893,-.071),(.864,.232)],.626,.198)]
        for j in range(5):
            strokes.append(([(.326+.075*j,-.021+.044*j),(.52+.074*j,-.351+.096*j)],.389,.083))
    return strokes

def paths(kind,detail):
    data=[([(x,y,.002*(j%3)) for x,y in curve(outline,detail)],u,v)
          for j,(outline,u,v) in enumerate(painted(kind))]
    x,y=(-.563,.347) if kind=="phoenix" else (-.673,.222)
    data.append(([(x,y,.015)],0,0))
    return data

def crest(s,lines,scale):
    for j,(ps,u,v) in enumerate(lines[:-1]):
        taper(s,("gilt","yellow","gold","pale-gilt")[j%4],ps,max(.0013,u*scale),max(.0009,v*scale),6)
    oval(s,"pale-gilt",lines[-1][0][0],(scale*.889,)*3,8,5)

# Assembly: terraces
def terraces(root):
    palette()
    g=node("qigu-altar",root)
    # Start with the exact terrace diameters. Cut the ring into individual
    # stone courses, breaking joints vertically and returning each moulding.
    for i,r in enumerate(RADII):
        lo,z=RISE[i:i+2]
        h=z-lo
        s=skin()
        drum(s,"recess",r-.199,lo,z-.037,384)
        profile=[(0,.016),(.09,0),(.125,.043),(.146,.081),(.37,.105),(.568,.105),
            (.597,.072),(.683,.023),(.735,.069),(.793,.071),(.827,.031),(.854,.046),(.883,.021),(1,0)]
        for j,((b,p),(c,q)) in enumerate(zip(profile,profile[1:])):
            n=round(r*tau/(1.437 if j in [2,3,4,5,6,9,12] else 1.847))
            for k in range(n):
                u=tau*(k+.5*(j%2))/n
                v=u+tau/n
                key=tone("marble")
                section(s,[key],[(r-.231,lo+h*b),(r-p,lo+h*b),(r-q,lo+h*c),(r-.231,lo+h*c)],4,
                    (u+.003/r,v-.003/r))
        finish(s,"marble-drum-"+str(i+1),g)
        s=skin()
        # Lay the paving as individual square slabs, clipping the edge
        # squares to the circular boundary. Only the southern part of the
        # top terrace preserves the darker kiln-fired brick pavement.
        def clip(square,ax,ay,d):
            pts=[]
            prev=square[-1]
            h0=prev[0]*ax+prev[1]*ay-d
            for p in square:
                h1=p[0]*ax+p[1]*ay-d
                if h0*h1<0:
                    m=h0/(h0-h1)
                    pts.append((mix(prev[0],p[0],m),mix(prev[1],p[1],m)))
                if h1<=0:pts.append(p)
                prev=p
                h0=h1
            return pts
        inner=RADII[i+1]-.42 if i<2 else 12.288
        edge=r-.39
        step=.659 if i==2 else .641
        n=ceil(r/step)
        for v in range(-n,n):
            y=(v+.5)*step
            for u in range(-n,n):
                x=(u+.5)*step
                rho=hypot(x,y)
                if rho<inner-.478 or rho>edge+.478:continue
                dx=.5*step-.0055
                poly=[(x+k*dx,y+j*dx) for k,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                if rho>edge-.478:
                    angle0=atan2(y,x)
                    poly=clip(poly,cos(angle0),sin(angle0),edge)
                if len(poly)<3:continue
                key=tone("black-brick") if i==2 and y<0 and abs(x)>1.143 else tone("tile")
                prism(s,key,poly,z-.053,z-.001)
        # Stone imperial road, with a subtle crown above the surrounding paving.
        if i==2:
            for sign in [-1,1]:
                for y in places(14.026,r-.309,18):
                    for x,key in [(-.858,"marble2"),(0,"marble0"),(.858,"marble3")]:
                        w=1.285 if not x else .413
                        box(s,key,(x,y*sign,z-.001),(w,1.087,.029))
        finish(s,"court-paving",g)
    s=skin()
    for j in range(3):
        r=13.839-.402*j
        drum(s,"marble3",r,5.196+j*.166,5.361+j*.166,320,bevel=.022)
        for a in circle(0,tau,91)[:-1]:
            trim(s,"marble0",pos(a,r-.406,5.359+j*.166),pos(a,r,5.359+j*.166),.006,5)
    drum(s,"recess",12.427,5.58,FLOOR-.046,292)
    # Concentric bonds inside the hall, interrupted only by the central
    # dragon-and-phoenix flagstone and the altars above it.
    for i in range(18):
        r=.682+i*.639
        n=round((r+.3195)*tau/.789)
        for u in range(n):
            a=tau*(u+.5*(i%2))/n
            banded(s,tone("polished"),r+.003,r+.636,FLOOR-.052,FLOOR,a+.003/r,a+tau/n-.003/r,6)
    drum(s,"polished4",.681,FLOOR-.052,FLOOR+.002,72,bevel=.007)
    for r in [.549,.594,.654]:
        ring(s,"dragon-stone",r,FLOOR+.002,.006,48,6)
    for j in [-1,1]:
        line=[point(j*(.262+.191*cos(a*11))*cos(pi*a),j*(.262+.191*cos(a*11))*sin(pi*a),
              FLOOR+.003) for a in circle(.06,.957,64)]
        tube(s,"recess",line,.008,5)
    finish(s,"round-dais",g)

# Assembly: balustrades
def balustrades(root):
    palette()
    g=node("three-carved-balustrades",root)
    library={}
    for i,r in enumerate(RADII):
        z=RISE[i+1]
        post=skin()
        # Square shaft with recessed frame and a sculpted post head.
        square(post,"marble3",[(.342,.342,0),(.338,.338,.104),(.273,.273,.143),
            (.268,.268,1.054),(.297,.297,1.106),(.286,.286,1.169),(.221,.221,1.184)])
        for a in [0,pi/2,pi,1.5*pi]:
            for x in [-.102,.102]:
                beam(post,"stone",local(x,.137,.195,a),local(x,.137,1.019,a),.012,.013)
            for v in [.188,1.032]:
                box(post,"stone",local(0,.137,v,a),(.213,.013,.017),a)
        turn(post,"stone",[(.112,1.156),(.149,1.196),(.147,1.452),(.138,1.526),(.081,1.572),(0,1.58)],17)
        ring(post,"marble3",.138,1.204,.024,15,6)
        if i==0:
            for a in circle(0,tau,5)[:-1]:
                tube(post,"marble2",[pos(a+.528*t*cos(t)/10,.148,1.368+.0121*t*sin(t)) for t in circle(0,9,18)],.026,5)
        elif i==1:
            for a in [0,pi]:
                oval(post,"marble2",pos(a,.137,1.382),(.066,.052,.112),9,5)
                for j in [-1,1]:
                    for k in range(3):
                        taper(post,"stone",[pos(a+j*t,.164,1.433-.031*k-.086*sin(t*3))
                                          for t in circle(.136,1.328,6)],.024,.013,5)
                oval(post,"marble1",pos(a,.155,1.497),(.037,.039,.038),9,6)
        else:
            taper(post,"marble2",[pos(a,.139+.008*cos(11*a),1.246+.0197*a) for a in circle(0,4.32*pi,39)],.019,.038,6)
            for a in circle(0,tau,4)[:-1]:
                for j in [-1,1]:
                    trace(post,"stone",[pos(a,.145,1.355),pos(a+.391*j,.168,1.399),pos(a+.798*j,.159,1.312)],.019,5,3)
            oval(post,"stone",pos(.69,.142,1.505),(.071,.071,.053),9,5)
        s=skin()
        # The outlet and crown change together, bottom to top.
        square(s,"marble4",[(.271,.55,-.25),(.279,.55,-.036)],(0,-.386,0))
        loft(s,"marble2",[[point(x,y,b) for x,b in [(-.127,-.276),(-.142,-.028),(.142,-.028),(.127,-.276)]]
            for y in [-.869,-.566]],smooth=True,caps=True)
        if i==0:
            for a in circle(0,tau,6)[:-1]:
                oval(s,"marble3",(.081*cos(a),-.858,.074*sin(a)-.157),(.078,.137,.094),9,6)
        elif i==1:
            oval(s,"stone",(0,-.769,-.141),(.156,.17,.137),11,7)
            taper(s,"marble3",curve([(0,-.887,-.108),(0,-1.027,-.146),(0,-1.014,-.253)],5),.082,.006,9)
            for k in [-1,1]:
                trace(s,"marble2",[(k*.044,-.881,-.079),(k*.072,-.75,-.026),(k*.113,-.541,-.097)],.032)
                oval(s,"marble1",(k*.113,-.853,-.111),(.041,.036,.044),9,5)
        else:
            oval(s,"stone",(0,-.934,-.161),(.142,.116,.108),12,7)
            for k in [-1,1]:
                oval(s,"stone",(k*.099,-.84,-.105),(.068,.088,.079),11,7)
                oval(s,"marble0",(k*.123,-.902,-.102),(.033,.034,.034),7,5)
                trace(s,"stone",[(k*.084,-.949,-.069),(k*.087,-.816,-.012),(k*.127,-.612,-.058),(k*.103,-.461,-.035)],.033,6,4)
                for u in range(3):
                    trace(s,"stone",[(k*.144,-.88+u*.107,-.168),(k*.162,-.787+u*.102,-.215),
                                   (k*.131,-.612+u*.095,-.139)],.023,5,2)
        rad=[.957,.951,1.047][i]
        trim(s,"reveal",(0,-rad+.05,-.162),(0,-rad-.004,-.162),.039,10)
        roll(s,"marble3",(0,-rad,-.162),0,.057,.051,.014,10)
        # The two horizontal traverses are separated by punched openings.
        p=skin()
        for h,b,th,k in [(.061,.122,.269,2),(.129,.054,.208,3),(.376,.468,.141,3),
                        (.624,.076,.213,2),(.944,.113,.191,3),(1.023,.063,.235,2)]:
            box(p,"marble"+str(k),(0,0,h),(1,th,b))
        for j in [-1,1]:
            box(p,"marble2",(0,j*.073,.38),(.809,.016,.364),bevel=.007)
            for h in (.206,.561):
                box(p,"stone",(0,j*.082,h),(.804,.021,.024))
            for u in (-.382,.384):
                box(p,"stone",(u,j*.083,.379),(.014,.014,.358))
        for u in [-.416,-.145,.145,.416]:
            square(p,"marble3",[(.123,.176,.638),(.089,.117,.703),(.052,.121,.792),(.064,.137,.843),
                (.113,.155,.883),(.128,.171,.905)],(u,0,0))
        for k,(heading,width) in enumerate(STAIRS):
            a=heading*DEG+asin(width*.5/(r-.192))
            ndeg,d=STAIRS[(k+1)%len(STAIRS)]
            b=(ndeg or 360)*DEG-asin(d*.5/(r-.192))
            n=max(1,round((b-a)*(r-.192)/1.931))
            da=(b-a)/n
            assert da>0
            for j in range(n+1):
                loc=pos(a+da*j,r-.192,z)
                stamp(library,g,2*i,post,["cloud-finial","phoenix-finial","dragon-finial"][i],loc,a+da*j)
                stamp(library,g,2*i+1,s,["cloud-spout","phoenix-spout","dragon-spout"][i],loc,a+da*j)
                if j<n:
                    ang=a+da*(j+.5)
                    w=2*(r-.192)*sin(da/2)
                    stamp(library,g,6,p,"pierced-railing",pos(ang,(r-.192)*cos(da/2),z),ang,(w-.17,1,1))

# Assembly: staircases
def staircases(root):
    palette()
    g=node("eight-approaches",root)
    arrivals={}
    for i,r in enumerate(RADII):
        z,h=RISE[i:i+2]
        height=h-z
        dy=3.285
        tread=dy/9
        rise=height/9
        low=(r+dy)
        slope=atan2(height,dy)
        for heading,width in STAIRS:
            tag=(i,width)
            if tag in arrivals:
                obj=linked(arrivals[tag],g,"flight")
                obj.rotation_euler.z=heading*DEG
                continue
            face=node("flight",g,az=heading*DEG)
            arrivals[tag]=face
            s=skin()
            spine=heading in (0,180)
            k=.938 if spine else 0
            w=width*.5
            # The nine treads end flush at the upper landing. A skirt below
            # them masks the chord between the stair and circular masonry.
            for j in range(9):
                top=z+rise*(j+1)
                Y=-low+j*tread
                for sign in [-1,1]:
                    key=tone("marble")
                    x=sign*(w+k)/2
                    block(s,key,x,Y+tread*.5,(top+z)/2,w-k-.003,tread+.003,top-z)
                    box(s,"stone",(x,Y+.009,top-.018),(w-k,.058,.036),bevel=.008)
                    if j==8:
                        block(s,key,x,-r+.124,(top+z)/2-.004,w-k,.27,top-z-.008)
            for sign in [-1,1]:
                x=w*sign
                loft(s,"marble1",[[(x-.147,y,z),(x-.147,y,top),(x+.147,y,top),(x+.147,y,z)]
                    for y,top in ((-low,z+.175),(-r+.215,h+.157))],smooth=False,caps=True)
                for j in range(3):
                    u=-low+j*dy/3
                    a=z+j*height/3+.157
                    square(s,"stone",[(.311,.326,a-.067),(.261,.279,a+1.131),
                        (.278,.298,a+1.192),(.239,.273,a+1.249)],(x,u,0))
                    oval(s,"marble2",(x,u,a+1.306),(.131,.129,.188),10,6)
                    for b,d,t in [(.044,.203,.114),(.438,.126,.593),(.743,.189,.082),(1.031,.194,.14)]:
                        beam(s,"marble2",(x,u,a+b),(x,u+dy/3,a+height/3+b),d,t)
                    for j1 in (-1,1):
                        m=u+dy*(.5+.218*j1)/3
                        level=a+height*(.5+.218*j1)/3
                        square(s,"stone",[(.119,.143,level+.763),(.094,.079,level+.862),(.113,.118,level+.998)],(x,m,0))
                if spine:
                    beam(s,"stone",(k*sign,-low,z+.082),(k*sign,-r,h+.084),.119,.152)
            finish(s,"nine-step-marble",face)
            if not spine:continue
            s=skin()
            length=hypot(height,dy)
            loft(s,"marble1",[[point(x,v,t) for x,t in [(-.946,b),(-.946,.046),(.946,.046),(.946,b)]]
                for v,b in [(0,-.051),(.29,-.156),(length,-.156)]],smooth=False,caps=True)
            for side in [-1,1]:
                box(s,"marble3",(.852*side,length*.5,.057),(.066,length,.041),bevel=.006)
                box(s,"marble3",(0,length*(.5+.482*side),.06),(1.721,.051,.032))
                for j in range(11):
                    a=.223+j*(length-.44)/10
                    tube(s,"stone",[(side*(.689+.0095*t*cos(t)),a+.0129*t*sin(t),.066) for t in circle(.4,10,24)],.021,6)
            # The three relief stones share the rocky wave border only.
            for u in [-1,1]:
                for j in range(7):
                    y=.151+j*.086
                    trace(s,"stone",[(x,y+.063*sin(16*x+j*.4),.079) for x in circle(.001,.652*u,14)],.024,6,2)
            for j in range(9):
                x=.429*sin(j*3.58)
                y=.882+j*.283
                tube(s,"marble2",[(x+.015*a*sin(a),y+.019*a*cos(a),.073) for a in circle(.2,12,24)],.038,6)
                trace(s,"stone",[(x,y,.084),(.363*x,y+.085,.096),(-x*.638,y-.057,.088)],.024)
            if i==1:
                for sign in [-1,1]:
                    oval(s,"marble3",(.317*sign,1.871,.146),(.165,.371,.092),17,9)
                    trace(s,"stone",[(.317*sign,1.841,.163),(.163*sign,2.249,.148),
                        (.211*sign,2.438,.156),(.097*sign,2.455,.121)],.065)
                    for k2 in range(9):
                        h2=.17*k2
                        taper(s,"stone",curve([(.263*sign,1.962,.129),(.461*sign,2.111,.164),
                            ((.547+.022*k2)*sign,2.339+.386*cos(h2),.119),(.403*sign,3.161-.117*k2,.134)],4),.047,.012,6)
                    for j in range(6):
                        trace(s,"marble3",[(.31*sign,1.692,.16),((.096+.08*j)*sign,1.211,.139),
                               ((.116+.048*j)*sign,.821,.164)],.028,6,5)
            if i==2:
                for sign in [-1,1]:
                    def coiled(t):
                        return point(sign*(.323+.171*sin(t*13.2)),.662+2.264*t,.125+.027*sin(34*t))
                    taper(s,"marble3",[coiled(t) for t in circle(0,1,47)],.047,.115,10)
                    for j in range(9):
                        m=coiled(.18+.079*j)
                        ring(s,"stone",.066,m.z+.043,.019,12,5,(m.x,m.y,0))
                    end=coiled(1)
                    oval(s,"stone",end,(.142,.133,.117),15,10)
                    for b in [-1,1]:
                        trace(s,"marble2",[end,end+point(b*.129,.096,.077),end+point(b*.066,.177,.042)],.031)
                        for v in [.279,.633]:
                            p=coiled(v)
                            trace(s,"marble3",[p,p+point(b*.135,.114,.015),p+point(b*.168,-.036,.034)],.031)
            mat=finish(s,["clouds-and-waves","twin-phoenixes","twin-dragons"][i],face,(0,-low,z+.052))
            mat.rotation_euler.x=slope
    # Cast vessels at the feet of the axial staircases.
    s=skin()
    square(s,"marble2",[(1.34,1.34,0),(1.34,1.34,.163),(1.191,1.191,.216),
        (1.045,1.045,.296),(1.079,1.079,.389),(1.212,1.212,.443)])
    for a in circle(0,tau,3)[:-1]:
        taper(s,"bronze",[pos(a,.311,.442),pos(a,.284,.672),pos(a,.222,.922)],.084,.124,12)
        oval(s,"bronze",pos(a,.326,.499),(.101,.119,.06),11,6)
    turn(s,"bronze",[(0,.702),(.223,.717),(.421,.781),(.486,.916),(.473,1.037),(.408,1.131),(.424,1.248),
        (.372,1.299),(.344,1.339),(.419,1.383),(.394,1.422),(.31,1.487),(.067,1.524),(.089,1.61),(0,1.629)],32)
    for z,r in [(.889,.489),(1.13,.415),(1.242,.417),(1.387,.419)]:
        ring(s,"oxidation",r,z,.018,26,6)
    for j in [-1,1]:
        trace(s,"bronze",[(.378*j,0,.916),(.684*j,0,1.088),(.702*j,0,1.394),
            (.759*j,0,1.51),(.866*j,0,1.465),(.818*j,0,1.437)],.062,9)
    cache={}
    for sign in (-1,1):
        for x in [-1,1]:
            for j,(r,z,b) in enumerate([(47.426,0,5.635),(41.312,1.798,5.345),(35.968,3.498,5.126)]):
                stamp(cache,g,0,s,"bronze-tripod",(x*b,sign*r,z),0,1 if not j else .869)

# Assembly: colonnades
def colonnades(root):
    palette()
    g=node("twenty-eight-nanmu-pillars",root)
    library={}
    for ring_no,(r,n,b,h) in enumerate(((EAVE,12,.331,5.872),(GOLDEN,12,.417,11.941),
                 (WELL*sqrt(2),4,.60,19.2))):
        s=skin()
        turn(s,"stone",[(0,-.006),(b+.137,-.006),(b+.131,.043),(b+.067,.104),
             (b+.039,.151),(b+.023,.164),(0,.164)],48)
        ring(s,"marble0",b+.075,.097,.013,45,5)
        shaft=skin()
        drum(shaft,"lacquer" if not ring_no else "vermilion",b,.159,.159+h,144 if ring_no==2 else 56,bevel=.019)
        if not ring_no:
            for j in range(2):
                z=4.288+j*.986
                drum(s,"pattern-green",b+.009,z,z+.983,48)
                for a in circle(0,tau,4)[:-1]:
                    rhythm(s,"yellow",b+.016,a,z+.497,.217,25)
                    for v in (-1,1):
                        line=[pos(a+v*.515*cos(t),b+.023,z+.484+.362*sin(t)) for t in circle(0,tau,24)]
                        tube(s,"lake",line,.012,5,False)
                for z1 in [z+.027,z+.934]:
                    ring(s,"gold",b+.016,z1,.018,32,5)
        if ring_no==1:
            for a in circle(0,tau,8)[:-1]:
                for d in [-.016,.016]:
                    trim(s,"gold",pos(a+d,b,.218),pos(a+d,b,10.583),.0051,5)
            for z in [.214,.254,4.215,4.241,5.32,5.348,9.071,9.098,10.383,10.407,11.446,11.47]:
                ring(s,"yellow",b+.001,z,.009,38,6)
            for z in [.355,5.467,9.246]:
                for a in circle(0,tau,8)[:-1]:
                    rhythm(s,"yellow",b+.004,a,z,.073,23,5)
        if ring_no==2:
            # Painted baoxianghua. Each flower has a central boss, two
            # interleaved petal tiers and tendrils following the column.
            for j in range(16):
                z=.804+1.081*j
                for a in circle(pi*(j%2)/4,tau+pi*(j%2)/4,4)[:-1]:
                    def on(x,u,dr=.0016):
                        return pos(a+x/b,b+dr,z+u)
                    def brush(key,spine,sz,depth):
                        rows=[]
                        for idx,(x,y,width) in enumerate(spine):
                            u,v,_=spine[max(0,idx-1)]
                            p,q,_=spine[min(len(spine)-1,idx+1)]
                            m=sz*width/max(.00001,hypot(p-u,q-v))
                            dx,dy=(q-v)*m,(u-p)*m
                            rows.append([on(x+dx*t,y+dy*t,depth+h) for t,h in
                                 [(-1,-.0013),(0,.0011),(1,-.0013)]])
                        loft(s,key,rows,False)
                    for k,(sz,dy) in enumerate([(.351,.329),(.279,.241),(.166,.164),(.109,.103)]):
                        line=[]
                        for t in circle(0,tau,112):
                            f=.878+(.111 if k<3 else .034)*cos(t*8+k*pi)
                            line.append((sz*cos(t)*f,dy*sin(t)*f,1+.242*cos(t*8-k*pi)))
                        brush(["gold","gilt","yellow","gilt"][k],line,.017 if k!=2 else .025,.004)
                    for t in circle(0,tau,8)[:-1]:
                        def petal(u,v,w):
                            return (u*cos(t)-v*sin(t),u*sin(t)+v*cos(t),w)
                        for d in [-1,1]:
                            line=[petal(u,d*v,wt) for u,v,wt in curve([(.067,.014,.23),
                                 (.182,.026,.617),(.248,.082,1),(.318,.062,.67),(.336,.008,.031)],4)]
                            brush("gold",line,.023,.0033)
                        line=[petal(x,.014*sin(i),.77+.41*cos(i)) for i,x in enumerate([.014,.028,.044,.068,.078])]
                        brush("gilt",line,.018,.0031)
                    for d in [-1,1]:
                        for k in [-1,1]:
                            path=curve([(.312,-.041,.15),(.438,.183,.914),(.367,.398,1),
                                (.16,.484,.84),(.113,.398,.591),(.207,.347,.497),(.248,.396,.21),(.195,.405,.099)],6)
                            brush("yellow",[(x*d,y*k,v) for x,y,v in path],.016,.0032)
                            for t in [6,11,16,21,26]:
                                x,y,_=path[t]
                                u,v,_=path[t+1]
                                angle0=atan2(v-y,u-x)
                                for side in [-1,1]:
                                    line=[((x+dx*cos(angle0)-dy*sin(angle0)*side)*d,
                                           (y+dx*sin(angle0)+dy*cos(angle0)*side)*k,w)
                                          for dx,dy,w in curve([(0,0,.03),(.027,.042,.88),(.082,.054,1.118),
                                              (.124,.037,.613),(.147,.009,.029)],3)]
                                    brush("gold",line,.024,.0027)
                            brush("gold",[(x*d,y*k,w) for x,y,w in curve([(.097,.083,.068),(.223,.176,.87),
                                (.299,.229,.914),(.271,.304,.842),(.228,.267,.22),(.257,.254,.067)],4)],.017,.0031)
            for z in [.214,.262,17.572,17.63,18.533,18.58,19.015]:
                ring(s,"gilt",b+.008,z,.014,48,6)
            for a in circle(0,tau,18)[:-1]:
                for z in [.314,17.492,17.751,18.423]:
                    rhythm(s,"yellow",b+.002,a,z,.066,18,6)
        for j in range(n):
            a=(j+.5)*tau/n
            base=pos(a,r,FLOOR)
            stamp(library,g,ring_no,shaft,["outer-post","golden-post","well-post"][ring_no],base,a)
            stamp(library,g,3+ring_no,s,["outer-capital","gold-threads","baoxianghua"][ring_no],base,a)
    # Two rows of short posts pick up the upper roof belts.
    for j,(r,z,h) in enumerate([(10.531,12.221,5.021),(7.011,18.529,5.694)]):
        s=skin()
        drum(s,"lacquer",.245,0,h,24)
        sill=(15.784 if j==0 else 22.318)-z
        for y0,r1,key in [(-.108,.311,"ultra"),(-.169,.31,"pattern-green")]:
            drum(s,key,r1,sill,h,40,(0,y0,0))
        for h1 in [sill+.016,h-.074]:
            ring(s,"cloud",.314,h1,.027,32,5,(0,-.169,0))
        for t in [-1,1]:
            box(s,"indigo",(.272*t,-.318,(sill+h)*.5),(.105,.186,h-sill))
            block(s,"lake",.272*t,-.414,(sill+h)*.5,.031,.019,h-sill)
        def mark(x,y,ink):
            return pos(x*.79,.313+ink,(sill+h-.076)*.5+y*(h-sill)*.312)+point(0,-.169)
        crest(s,[([mark(px,py,pz) for px,py,pz in ps],w0,w1)
            for ps,w0,w1 in paths("dragon",3)],.022)
        tube(s,"yellow",[mark(1.153*cos(t),1.268*sin(t),.006) for t in circle(0,tau,47)],.019,6,False)
        for a in circle(pi/12,tau+pi/12,12)[:-1]:
            stamp(library,g,6+j,s,"short-post",pos(a,r,z),a)

# Assembly: joinery
def joinery(root):
    palette()
    g=node("twelve-bay-enclosure",root)
    cache={}
    clear_angle=pi/6-.057
    step=clear_angle/4
    w=2*(EAVE-.009)*sin(step*.5)
    outer=EAVE-.009
    def cross(s,width,a,b):
        # Three intersecting courses of lattice rails, clipped against
        # all four sides of the opening, with a boss at each joint.
        h=b-a
        n=round(width/.157)
        dx=width/n
        dy=.527*dx
        for j in range(n+1):
            x=j*dx-width/2
            block(s,"rosewood",x,0,(a+b)/2,.026,.048,b-a+.026)
            for k in range(j%2,int(h/dy)+1,2):
                z=a+k*dy
                for d in [-1,1]:
                    trim(s,"brass-pin",(x,d*.021,z),(x,d*.034,z),.011,6)
                    oval(s,"gold",(x,d*.034,z),(.011,.009,.011),7,4)
                for v in [-1,1]:
                    if x+v*.033>width/2 or x+v*.033<-width/2:continue
                    for f in [-1,1]:
                        if not a<z+f*.03<b:continue
                        taper(s,"rosewood",[(x+v*.013,0,z+f*.056),(x+v*.022,0,z+f*.029),
                            (x+v*.056,0,z+f*.03)],.011,.013,6)
        # All three sets of struts pass through the same pegged joints.
        for t in (1,-1):
            for k in range(-2*n-2,n+int(h/dy)+3,2):
                z=a+k*dy
                p=-width*.5
                q=width*.5
                m=t*dy/dx
                x1=p+(a-z)/m
                x2=p+(b-z)/m
                u=max(p,min(x1,x2))
                v=min(q,max(x1,x2))
                if v-u<.01:continue
                beam(s,"rosewood",(u,0,z+(u-p)*m),(v,0,z+(v-p)*m),.05,.024)
    def gild(s,width,a,b):
        for d in [-1,1]:
            y=d*.067
            for z in [a,b]:
                block(s,"gold",0,y,z,width,.015,.031)
                for sign in [-1,1]:
                    x=sign*(width/2-.029)
                    u=.144 if z==a else -.144
                    block(s,"gilt",x-sign*.082,y+d*.009,z+u*.195,.227,.01,.086)
                    block(s,"gold",x,y+d*.008,z+u*.539,.083,.011,.19)
                    for v in range(3):
                        trim(s,"bronze-gilt",(x-sign*.067*v,y,z+u*.204),
                             (x-sign*.067*v,d*.089,z+u*.204),.014,7)
            for x in [-width*.5,width*.5]:
                block(s,"gilt",x,y,(a+b)*.5,.036,.014,b-a)
    def apron(s,width,a,b):
        block(s,"lacquer",0,0,(a+b)*.5,width,.073,b-a)
        for sign in [-1,1]:
            for y in [-.05,.05]:
                x=sign*(width*.5-.055)
                block(s,"rosewood",x,y,(a+b)*.5,.053,.033,b-a-.041)
                for m in [-1,1]:
                    z=(b+a)/2+m*((b-a)/2-.046)
                    if sign==1:block(s,"rosewood",0,y,z,width-.132,.036,.052)
                for m in [-1,1]:
                    pts=[(sign*width*t,y*1.19,(b+a)/2+m*(b-a)*u) for t,u in
                        [(.016,.014),(.031,.203),(.132,.344),(.301,.33),(.356,.193),
                         (.316,.071),(.183,.089),(.158,.189),(.227,.201)]]
                    trace(s,"gold",pts,.014,6,3)
        gild(s,width+.026,a+.024,b-.024)
    for j in range(12):
        a=j*pi/6
        main=j in [0,1,11]
        k=0 if main else 1
        shell=skin()
        if (1,k) not in cache:
            if not main:
                banded(shell,"mortar",11.822,12.275,5.691,6.454,-pi/12,pi/12,26)
                for i in range(6):
                    z=5.7+.122*i
                    for u in range(11):
                        p=-.24+.045*u+.0225*(i%2)
                        q=min(p+.0446,.241)
                        if p>=q:continue
                        banded(shell,tone("blue",7),11.81,12.292,z,z+.116,p,q,4)
                for z,r in [(5.714,12.318),(6.417,12.334)]:
                    banded(shell,"navy-glaze",11.76,r,z,z+.075,-pi/12,pi/12,28)
            for z,b,d in [(6.492 if not main else 5.751,.156,.377),(8.861,.181,.283),(9.913,.163,.339)]:
                banded(shell,"rosewood",EAVE-d*.5,EAVE+d*.5,z-b*.5,z+b*.5,-pi/12,pi/12,44)
            for i in [-1,1]:
                box(shell,"vermilion",pos(i*clear_angle/6,outer-.027,9.377),
                    (.145,.208,.967),i*clear_angle/6)
                box(shell,"vermilion",pos(i*clear_angle*.5,outer-.027,8.327),
                    (.17,.241,3.281),i*clear_angle*.5)
        stamp(cache,g,(1,k),shell,"curved-lintel" if main else "blue-sill",origin,a)
        for b in places(-clear_angle*.5,clear_angle*.5,4):
            door=skin()
            if (2,k) not in cache:
                bottom=5.821 if main else 6.564
                top=8.764
                for x in [-1,1]:
                    block(door,"lacquer",x*(w/2-.079),0,(top+bottom)/2,.153,.135,top-bottom)
                    y=x*(w/2-.096)
                    box(door,"gold",(y,-.071,7.798),(.092,.023,.552),bevel=.01)
                    for d in [-1,1]:
                        oval(door,"gold",(y,-.071,7.798+d*.27),(.046,.011,.042),13,6)
                        trim(door,"bronze-gilt",(y+.035*d,-.081,7.558),(y+.035*d,-.081,8.059),.004,5)
                    for j in range(7):roll(door,"yellow",(y,-.082,7.558+j*.078),0,.023,.036,.004,11)
                # Five rails in the front twelve leaves, three in the
                # thirty-six windows around the sides and back.
                for z in ([5.89,6.24] if main else [])+[6.631,6.976,8.697]:
                    block(door,"lacquer",0,0,z,w-.246,.13,.134)
                cross(door,w-.294,7.031,8.643)
                gild(door,w-.294,7.021,8.645)
                apron(door,w-.294,6.663,6.936)
                if main:
                    for lo,hi in [(5.947,6.211),(6.271,6.594)]:
                        apron(door,w-.294,lo,hi)
                    oval(door,"gold",(.53,-.073,6.814),(.086,.039,.086),13,8)
                    roll(door,"gilt",(.53,-.116,6.763),0,.061,.078,.014)
            stamp(cache,g,(2,k),door,"five-rail-leaf" if main else "three-rail-sash",
                 pos(a+b,outer*cos(step/2)),a+b)
        for b in places(-clear_angle*.5,clear_angle*.5,3):
            s=skin()
            if 3 not in cache:
                v=2*outer*sin(clear_angle/6)-.195
                for z in [9.025,9.75]:
                    block(s,"vermilion",0,0,z,v+.062,.119,.148)
                for sign in [-1,1]:
                    block(s,"lacquer",sign*(v-.091)/2,0,9.39,.129,.158,.841)
                cross(s,v-.17,9.071,9.687)
                gild(s,v-.17,9.075,9.692)
            stamp(cache,g,3,s,"pierced-transom",pos(a+b,outer*cos(clear_angle/6)),a+b)

# Assembly: polychromy
def polychromy(root):
    palette()
    g=node("hexicaihua",root)
    cache={}
    # The two faces of a curved architrave use the same full-scale
    # design, but the inside register follows the shorter inner circumference.
    for layer,(R,b,h,d) in enumerate([(12.229,9.968,.673,.423),(12.227,10.938,.903,.413),
            (10.84,15.784,1.319,.517),(7.345,22.318,1.869,.492)]):
        half=pi/12
        for j in range(12):
            a=j*pi/6
            k=layer*2+j%2
            if k in cache:
                stamp(cache,g,k,None,"painted-frieze",origin,a)
                continue
            s=skin()
            reverse=(j+layer+1)%2
            ink,jade=("indigo","pattern-green") if reverse else ("pattern-green","ultra")
            bright,warm=("ting","pale-gilt") if reverse else ("lake","gilt")
            banded(s,ink,R-d,R,b,b+h,-half,half,38)
            if not layer:
                banded(s,"lacquer",R-d+.02,R-.021,b+h,b+h+.305,-half,half,28)
                for u in range(8):
                    m=(u-3.5)*.061
                    for t in [-1,1]:
                        path=[pos(m+t*v/R,R-.007,b+h+.154+.095*z) for v,z in
                            [(.32,0),(.201,.47),(.079,.96),(-.01,.58),(.075,.059),(.139,.194)]]
                        taper(s,"gold",path,.011,.024,5)
                        trim(s,"gilt",pos(m+t*.135/R,R-.009,b+h+.13),pos(m+t*.261/R,R-.009,b+h+.071),.018,5)
            for r,f in [(R,1),(R-d,-1)]:
                w=(r*half-.215)
                center=b+h*.5
                def P(x,y,t=.011):
                    return pos(x*w/r,r+t*f,center+y*h)
                def stroke(k,pts,depth,sz,steps=1):
                    line=pts if steps==1 else curve(pts,steps)
                    tube(s,k,[P(x,y,depth) for x,y in line],sz,5)
                def panel(key,outline,depth):
                    for u,v in zip(outline,outline[1:]):
                        points=[P(x,y,depth) for x,y in
                            [(u[0],u[1]),(v[0],v[1]),(v[0],-v[1]),(u[0],-u[1])]]
                        if u[1]==0:points.pop()
                        if v[1]==0:points.pop(1)
                        solid(s,key,points[::f])
                # Each field bends with the lintel. Keep the distance
                # between paints greater than the chord error in a facet.
                p=[(-.329,-.19),(-.276,-.409),(-.14,-.409),(0,-.409),(.14,-.409),
                   (.276,-.409),(.329,-.19),(.307,0)]
                p=[(-.347,0)]+p[:-1]+[(.347,0)]
                for i,key in enumerate(["cloud","beam",jade]):
                    panel(key,[(x*(1-.055*i),y*(1-.089*i)) for x,y in p],.009+i*.009)
                for y in [-.485,.485]:
                    stroke("gold",[(u,y) for u in circle(-1,1,18)],.012,.014)
                for sign in (-1,1):
                    for off,key in [(0,"cloud"),(.044,"indigo"),(.096,bright)]:
                        stroke(key,[(sign*(x+off),v) for x,v in
                            [(.589,-.472),(.632,-.204),(.603,0),(.632,.199),(.589,.467)]],.021,.024)
                    for x,v in [(.455,0),(.883,0)]:
                        d0=.114 if x<.5 else .091
                        stroke("cloud",[(sign*(x+d0*cos(t)),.381*sin(t)) for t in circle(0,tau,30)],.018,.015)
                        def dancer(u,v,depth):
                            return P(sign*(x+v*d0*.803),u*.328,.034+depth)
                        crest(s,[([dancer(px,py,pz) for px,py,pz in ps],w0,w1)
                            for ps,w0,w1 in paths("dragon" if x<.5 else "phoenix",2)],min(.023,h*.024))
                    for y in [-.32,.001,.32]:
                        stroke("yellow",[(sign*v,y+u) for v,u in
                            [(.708,0),(.725,.054),(.761,.014),(.757,-.066),(.709,0)]],.027,.019)
                    def pair(u,v,depth):
                        return P(sign*(.146+u*.118),v*.267,.043+depth)
                    crest(s,[([pair(px,py,pz) for px,py,pz in ps],w0,w1)
                        for ps,w0,w1 in paths("dragon" if reverse else "phoenix",3)],min(.038,h*.041))
                    for dx in [-.227,.222]:
                        for dz in [-1,1]:
                            stroke("pale-gilt",[(dx+sign*t,.266*dz+.0117*sin(t*222)) for t in
                                circle(-.034,.034,9)],.038,.008)
                    for y0 in [-.333,.331]:
                        for x0 in [.381,.521,.816,.967]:
                            oval(s,"gold",P(sign*x0,y0,.026),(.026,.028,.023),7,4)
                rhythm(s,"gilt",r+.052*f,0,center,h*.087,20,6)
            stamp(cache,g,k,s,"painted-frieze",origin,a)
    # Staggered, convex blue glazed bricks under the middle and upper
    # belts. Their profile absorbs the top edge of the tiles below.
    for i,(r,z,top) in enumerate([(10.837,14.759,15.784),(7.306,21.132,22.318)]):
        s=skin()
        banded(s,"night",r-.465,r-.039,z,top,-pi/12,pi/12,26)
        for h,q in [(z+.028,.129),(z+.146,.059),(top-.139,.063),(top-.065,.043)]:
            banded(s,"navy-glaze",r-.101,r+q,h-.034,h+.045,-pi/12,pi/12,29)
        for j in range(3):
            for k in range(12 if i==0 else 9):
                u=(k+(j%2)*.5)*pi/(72 if i==0 else 54)
                step=pi/(72 if i==0 else 54)
                v=z+.191+j*(top-z-.367)/3
                banded(s,tone("blue"),r-.068,r+.018,v,v+(top-z-.367)/3-.008,u,u+step-.00087,6)
        for j in range(12):stamp(cache,g,8+i,s,"glazed-spandrel",origin,j*pi/6)

# Assembly: tiles
def tiles(root):
    palette()
    g=node("three-circular-hipped-roofs",root)
    cache={}
    for i,(count,R,r,z,b) in enumerate(EAVES):
        # Measure along the curve before setting out the tile courses.
        path=[slope_at(i,t) for t in circle(0,1,256)]
        distances=[0]
        for (x,v),(y,u) in zip(path,path[1:]):
            distances.append(distances[-1]+hypot(x-y,v-u))
        n=round(distances[-1]/.379)
        ts=[0]
        j=0
        for d in circle(0,distances[-1],n)[1:]:
            while j<255 and distances[j+1]<d:j+=1
            ts.append((j+clamp((d-distances[j])/(distances[j+1]-distances[j])))/256)
        full=skin()
        turn(full,"mortar",[(x,v-.023) for x,v in path[::8]],336)
        turn(full,"lacquer",[(x,v-.239) for x,v in path[::8]][::-1],240)
        turn(full,"vermilion",[(R-.019,z-.24),(R-.013,z-.019)],260)
        turn(full,"beam",[(r,b-.019),(r,b-.241)],210)
        annulus(full,"rosewood",R-.576,R-.041,z-.331,z-.189,240)
        for h,wire,key in [(-.318,.024,"gold"),(-.263,.025,"rosewood"),(-.141,.037,"beam")]:
            ring(full,key,R-.061,z+h,wire,288,7)
        # The air terminal follows the whole circumference just above
        # each lip, supported on regular slender bronze pins.
        ring(full,"iron",R-.074,z+.226,.008,360,6)
        for a in circle(0,tau,count//4)[:-1]:
            trim(full,"bronze",pos(a,R-.074,z+.079),pos(a,R-.074,z+.227),.012,6)
        finish(full,"curved-sheathing",g)
        # Make individual cover tiles with a darker recessed pan under
        # each overlap. Both shrink toward the crown without gaps.
        da=tau/count
        for m in range(24):
            if (i,1) in cache:
                stamp(cache,g,(i,1),None,"glazed-courses",origin,m*pi/12)
                stamp(cache,g,(i,2),None,"eave-discs-"+str(i+1),origin,m*pi/12)
                stamp(cache,g,(i,3),None,"pointed-drips",origin,m*pi/12)
                continue
            s,ends,drips=skin(),skin(),skin()
            for k in range(count//24):
                a=k*da
                tone0=tone("blue",5)
                for row,(t,u) in enumerate(zip(ts,ts[1:])):
                    key=tone0 if sample(SEED)<.712 else tone("blue",7)
                    tile=[]
                    pan=[]
                    for p,dr in ((t,-.005),(mix(t,u,.032),.009),(mix(t,u,.198),.005),(u,-.007)):
                        q,h=slope_at(i,p)
                        half=.288*q*da
                        tile.append([pos(a+half*cos(v)/q,q,h+(half+.004+dr)*sin(v)-.001)
                            for v in circle(pi,0,10)])
                        pan.append([pos(a+v*da,q,h-.011+.045*(2*v-1)**2*q/R+dr*.60)
                            for v in circle(.117,.883,5)])
                    loft(s,key,tile,False)
                    loft(s,tone("blue",6),pan,False)
                    # Shadow line in the transverse bed joint.
                    loft(s,"barrel",[[pos(a+v*da,q,h+diff+.045*(2*v-1)**2*q/R) for v in circle(.114,.886,5)]
                         for diff in (-.015,-.027)],False)
                    if row in [1,8,16,24]:
                        oval(s,"brass-pin",pos(a,q,h+half-.002),(.011,.016,.013),7,4)
                # Projecting ridge end, a raised ring with a tiny scroll
                # medallion, and a pointed drip below each gap.
                trim(ends,"barrel",pos(a,R-.057,z-.013),pos(a,R+.028,z-.013),.112,24)
                trim(ends,"end-disc",pos(a,R+.025,z-.013),pos(a,R+.043,z-.013),.099,22)
                roll(ends,"lapis",pos(a,R+.045,z-.013),a,.094,.094,.013,21)
                roll(ends,"cloud",pos(a,R+.048,z-.013),a,.077,.077,.005,19)
                rhythm(ends,"end-disc",R+.052,a,z-.013,.061,28,5)
                tube(ends,"lapis",[local(t*.0036*sin(t),R+.052,z-.013+t*.0045*cos(t),a)
                       for t in circle(.011,10.283,21)],.008,5)
                c=a+da*.5
                width=R*da*.48
                prof=[(-1,-.019),(-.911,-.084),(-.36,-.142),(0,-.201),(.36,-.142),(.911,-.084),(1,-.019),(.06,-.031)]
                loft(drips,"barrel",[[local(x*width,R+v,z+h,c) for x,h in prof]
                     for v in (-.099,.027)],smooth=False,caps=True)
                tube(drips,"lapis",[local(x*width*.72,R+.034,z+h*.826,c) for x,h in prof[:-1]],.011,6)
                rhythm(drips,"end-disc",R+.033,c,z-.087,.055,23,6)
            stamp(cache,g,(i,1),s,"glazed-courses")
            stamp(cache,g,(i,2),ends,"eave-discs-"+str(i+1))
            stamp(cache,g,(i,3),drips,"pointed-drips")

# Assembly: brackets
def brackets(root):
    palette()
    g=node("circular-dougong",root)
    library={}
    for m,(count,R,r,z,b) in enumerate(EAVES):
        radius=[12.18,10.791,7.319][m]
        start=[11.829,17.09,24.174][m]
        n=[84,72,60][m]
        reach=[1.526,1.601,1.72][m]
        t=(R-radius-reach)/(R-r)
        top=slope_at(m,t)[1]-.473
        j=m+2
        height=(top-start)/(1.173+j)
        s=skin()
        annulus(s,"indigo",radius-.476,radius+.237,start-.031,start+.088,240)
        annulus(s,"pattern-green",radius-.418,radius+.208,start+.084,start+.141,240)
        for r0 in [radius+reach,radius+.29,radius-.763]:
            u=(R-r0)/(R-r)
            if u>=1:continue
            hi=slope_at(m,u)[1]-.283
            ring(s,"lacquer",r0,hi-.054,.137,240,12)
            annulus(s,"jade",r0-.139,r0+.139,hi-.289,hi-.12,212)
            ring(s,"cloud",r0+.144,hi-.254,.016,192,5)
        finish(s,"painted-purlins",g)
        for i in range(n):
            a=pi/12+i*tau/n
            cap=i%(n//12)==0
            key=(m,cap)
            name=["five-cai","seven-cai","nine-cai"][m]
            if key in library:
                stamp(library,g,key,None,name,pos(a,radius,start),a)
                continue
            s=skin()
            w=(1.16 if cap else 1)*.144
            square(s,"jade",[(.331,.363,.132),(.431,.47,height*.562),(.443,.478,height*.866)])
            square(s,"lake",[(.455,.485,height*.718),(.455,.485,height*.773)])
            def bracket(cx,cy,h,d,arm,depth,key):
                # Curved lower outline to the arm. Six straight segments
                # approximate the cut end of a timber, with a light edge.
                path=[(-1,.495),(-.88,.286),(-.792,.154),(-.602,-.082),
                    (-.298,-.13),(0,-.13),(.298,-.13),(.602,-.082),(.792,.154),(.88,.286),(1,.495)]
                def localpt(l,v,u):
                    return point(cx+arm*l*cos(d)-v*sin(d),cy+arm*l*sin(d)+v*cos(d),h+height*u)
                for v in [-depth*.5,depth*.5]:
                    line=[localpt(l,v,t) for l,t in path]+\
                    [localpt(1,v,.611),localpt(-1,v,.611)]
                    solid(s,key,line if v<0 else line[::-1])
                loft(s,key,[[localpt(l,-depth*.5,t),localpt(l,depth*.5,t)] for l,t in
                             path+[(1,.611),(-1,.611),(-1,.495)]],False,False)
                for sign in [-1,1]:
                    if d and not cap and sign<0:continue
                    v=depth*sign*.503
                    tube(s,"cloud",[localpt(l,v,t+.021) for l,t in path],.011,5)
                    trim(s,"lake",localpt(-.992,v,.542),localpt(.992,v,.542),.013,5)
                for direction in [-1,1]:
                    x,y,_=localpt(.839*direction,0,0)
                    square(s,"jade",[(w*.712,w*.811,.547*height),(w*1.229,w*1.283,.756*height),
                            (w*1.229,w*1.283,.971*height)],(x,y,h))
                    square(s,"yellow",[(w*1.245,w*1.294,.791*height),(w*1.245,w*1.294,.821*height)],(x,y,h))
            # One central row and mirrored pairs above each projection.
            # More projections and a taller seat at each successive eave.
            for step in range(j+1):
                h=height*(.953+step)
                arm=.322+.058*step
                for v in range(-step,step+1):
                    if abs(v)<step-1 and step<j:continue
                    bracket(0,-reach*v/j,h,0,arm,w,"indigo" if (v+step)%2==0 else "pattern-green")
                if step==j:continue
                run=reach*(step+1)/j+.125
                bracket(0,0,h+.007,pi/2,run,w*1.048,"pattern-green" if not step%2 else "indigo")
                if cap or step+1==j:
                    end=h+height*.249
                    beam(s,"jade",(0,-run+.252,end+.107),(0,-run-.206,end-.027),w*1.527,height*.539)
                    for t in [-1,1]:
                        trim(s,"cloud",(t*w*.77,-run+.22,end-.011),(t*w*.77,-run-.21,end-.113),.014,6)
                    trim(s,"gold",(0,-run-.19,end-.029),(0,-run-.223,end-.029),.027,7)
            stamp(library,g,key,s,name,pos(a,radius,start),a)
        for j0 in range(12):
            if (3,m) in library:
                stamp(library,g,(3,m),None,"flying-rafters",origin,j0*pi/6)
                continue
            s=skin()
            for q in range(count//12):
                a=q*tau/count
                t1=(R-radius-reach+.072)/(R-r)
                p1=pos(a,R-.275,z-.385)
                p2=pos(a,R-(R-r)*t1,slope_at(m,t1)[1]-.343)
                trim(s,"pattern-green",p1,p2,.093,12)
                trim(s,"indigo",pos(a,R-.289,z-.385),pos(a,R-.262,z-.385),.082,12)
                rhythm(s,"yellow",R-.257,a,z-.385,.052,19,5)
                tip=pos(a,R-.091,z-.256)
                beam(s,"rosewood",pos(a,R-1.14,slope_at(m,1.14/(R-r))[1]-.241),tip,.176,.163)
                box(s,"indigo",pos(a,R-.079,z-.258),(.174,.044,.176),a)
                stroke=[(-1,0),(-.32,0),(-.32,.574),(.468,.574),(.468,-.426),(0,-.426),(0,.216)]
                tube(s,"yellow",[local(u*.064,R-.047,z-.258+v*.074,a) for u,v in stroke],.008,5)
                for t in [-1,1]:
                    for i0 in (-1,1):
                        trim(s,"yellow",local(t*.069,R-.047,z-.258+i0*.072,a),
                             local(t*.069,R-.047,z-.258,a),.009,5)
                        trim(s,"gold",local(t*.072,R-.047,z-.258+i0*.069,a),
                             local(0,R-.047,z-.258+i0*.069,a),.009,5)
            stamp(library,g,(3,m),s,"flying-rafters")

# Assembly: finial
def finial(root):
    palette()
    g=node("jewel-and-sumeru",root)
    s=skin()
    turn(s,"navy-glaze",[(0,33.197),(1.192,33.167),(1.362,33.174),(1.436,33.256),(1.423,33.398),
        (1.307,33.449),(1.293,33.729),(1.246,34.005),(1.158,34.102),
        (1.114,34.225),(.973,34.318),(.893,34.463),(.799,34.698),(0,34.698)],128)
    for j,(rad,z,w) in enumerate([(1.393,33.239,.071),(1.401,33.382,.077),(1.311,33.506,.043),
            (1.256,33.953,.043),(1.168,34.146,.061),(.972,34.331,.047),(.927,34.424,.025)]):
        ring(s,"lapis" if j%3 else "barrel",rad,z,w,117,12)
    for a in circle(0,tau,32)[:-1]:
        line=[pos(a+.066*sin(u),1.311-.044*cos(u),33.732+.165*cos(u)) for u in circle(0,tau,32)]
        tube(s,"lapis",line,.023,8,False)
        tube(s,"navy-glaze",[pos(a+t*.0053*cos(t),1.306-.026*sin(t),33.731+t*.014*sin(t)) for t in circle(0,7.54,24)],.016,6)
        oval(s,"barrel",pos(a,1.111,34.231),(.092,.09,.103),12,7)
    finish(s,"ceramic-neck",g)
    s=skin()
    turn(s,"outer-gold",[(0,34.382),(.866,34.382),(.923,34.469),(.905,34.63),(.875,34.68),
         (.741,34.736),(.637,34.812),(.626,35.274),(.713,35.371),(.846,35.486),
         (.789,35.618),(.637,35.669),(.662,35.808),(.746,35.94)],128)
    for r,z,u in [(.883,34.504,.063),(.899,34.648,.048),(.661,34.795,.053),(.622,35.216,.036),
          (.779,35.479,.062),(.795,35.552,.052),(.682,35.756,.049)]:
        ring(s,"outer-gold",r,z,u,111,12)
    for a in circle(0,tau,18)[:-1]:
        rhythm(s,"gilt",.623,a,35.024,.121,34,7)
        oval(s,"outer-gold",pos(a,.628,35.039),(.047,.047,.051),13,8)
    turn(s,"outer-gold",curve([(.669,35.709),(.764,35.953),(.898,36.317),(.989,36.691),
         (1.014,36.988),(.981,37.313),(.897,37.632),(.731,37.909),(.476,38.101),
         (.217,38.177),(0,38.2)],6),144)
    finish(s,"golden-finial",g)

# Assembly: inscription
def inscription(root):
    palette()
    g=node("qi-nian-dian",root,(0,-9.448,23.812))
    g.rotation_euler.x=.108
    s=skin()
    box(s,"mahogany",(0,.079,0),(2.457,.327,3.71),bevel=.068)
    box(s,"cobalt",(0,-.112,0),(2.123,.146,3.456),bevel=.062)
    for sign in [-1,1]:
        x=sign*1.076
        box(s,"outer-gold",(x,-.195,0),(.072,.133,3.519),bevel=.02)
        box(s,"gilt",(0,-.196,sign*1.719),(2.227,.113,.072),bevel=.021)
        for z in [-1.388,1.373]:
            box(s,"rosewood",(x*.749,1.297,z),(.173,2.537,.161),bevel=.026)
        for h in [-1,1]:
            trace(s,"bronze",[(x*.721,.246,h*1.001),(x*.738,.793,h*1.349),
                    (x*.716,1.702,h*1.376)],.053,8)
    # Pierced border of scrolling tendrils. Nine dragon heads are
    # modelled separately from the four boards and the calligraphy.
    for i in range(4):
        a=i*pi/2
        w,d=(1.776,1.085) if i%2 else (1.102,1.725)
        def P(t,y,v):
            x=t*(w+.39*abs(t)**7)
            z=d+v
            return point(x*cos(a)-z*sin(a),y,x*sin(a)+z*cos(a))
        outline=[]
        for t in circle(-1,1,116):
            o=.402+.096*cos(t*13*pi)+.051*sin(t*25*pi)+.097*t**8
            outline.append([P(t,.025,.027),P(t,-.124,-.065),P(t,-.263,.032),
                   P(t,-.416,o-.087),P(t,-.303,o),P(t,-.056,o*.718)])
        loft(s,"bronze-gilt",outline,smooth=True,caps=True)
        for v in range(3):
            tube(s,"outer-gold",[P(t,-.397-.037*v,.177+.083*v+.087*cos(t*pi*9+v*1.98))
                 for t in circle(-1,1,113)],.041,8)
        for j in range(-8,9):
            path=[P(j*.112+.0048*t*cos(t),-.487,.231+.018*t*sin(t)) for t in circle(0,10.482,31)]
            taper(s,"gilt",path,.019,.032,6)
        for x in ([-.791,-.05,.791] if i==0 else [-.658,.658]):
            head=node("frame-dragon",g,P(x,-.459,.327))
            head.rotation_euler.y=-a
            f=skin()
            def shape(u):
                return point(.133*sin(u*8),-.023+.063*cos(21*u),.145*sin(u*5)-.128*u)
            taper(f,"outer-gold",[shape(u) for u in circle(.011,1,44)],.105,.027,12)
            oval(f,"gold",(0,-.058,0),(.133,.147,.162),21,14)
            oval(f,"gilt",(0,-.174,-.039),(.111,.113,.074),15,11)
            for sign in [-1,1]:
                for t in [-1,1]:
                    trace(f,"gold",[(.071*sign,-.081,.072*t),(.151*sign,-.026,.216*t),
                          (.227*sign,.044,.196*t),(.218*sign,-.044,.128*t)],.036,8)
                oval(f,"gilt",(.078*sign,-.18,.031),(.039,.029,.042),13,10)
                oval(f,"bronze",(.081*sign,-.211,.033),(.016,.013,.016),10,7)
                taper(f,"gilt",curve([(.048*sign,-.249,-.013),(.161*sign,-.289,-.107),
                    (.243*sign,-.123,-.048),(.18*sign,-.09,.012)],6),.015,.005,6)
            finish(f,"carved-frame",head)
    finish(s,"openwork-clouds",g)
    # Stroke centres in a 100-unit em. The width varies with brush pressure.
    paths=[
        [[(16,13,2),(21,15,5),(27,23,6),(26,28,1)],[(5,39,1),(18,37,5),(34,32,5),(37,35,3),
            (23,51,6),(4,66,.9)],[(23,49,4),(22,66,5),(21,91,5),(17,84,1)],
            [(26,52,3),(34,58,5),(39,62,.9)],[(79,8,4),(67,16,5),(47,23,3)],
            [(45,21,3),(49,34,5),(45,61,6),(38,78,4),(30,85,.6)],
            [(46,45,4),(61,43,4),(83,38,6),(93,40,2)],[(69,45,4),(69,63,5),(68,92,5),(63,87,.5)]],
        [[(29,6,5),(24,18,6),(8,34,.6)],[(25,22,2),(46,19,5),(74,14,5),(82,16,.6)],
            [(24,42,2),(47,39,5),(72,35,6),(78,37,1)],[(28,45,4),(27,60,5)],
            [(6,67,.9),(19,65,5),(56,60,6),(84,57,5),(95,59,.7)],
            [(52,23,5),(53,42,6),(53,84,6),(51,94,2)]],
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
                v=point((x-50)*.00743,-.202-j*.0029,.982*(1-i)+(50-z)*.00752)
                u=point(cos(a),0,sin(a))*max(.005,r*.0072)
                rows.append([v+u*b+point(0,h,0) for b,h in [(-1,.022),(1,.022),(1,-.011),(.717,-.022),(-.75,-.022),(-1,-.011)]])
            loft(s,"gilt",rows,smooth=False,caps=True)
        finish(s,"inscription-"+str(i),g)

# Assembly: beams
def beams(root):
    palette()
    g=node("drum-frames",root)
    for m,(r1,r2,b,h) in enumerate([(9.228,12.22,11.352,.539),
                    (6.889,9.318,16.497,.687),(4.312,7.203,23.263,.88)]):
        # Curved ties, tangent panelwork and radial beams form three
        # narrowing drums. Only the inner square bears the lantern.
        s=skin()
        for z,depth,key in [(b,.751,"ultra"),(b+.453,.706,"jade")]:
            banded(s,key,r1-.327,r1+.117,z,z+.406,-pi/12,pi/12,23)
            for v in [.016,.342]:
                banded(s,"cloud",r1-.345,r1-.307,z+v,z+v+.029,-pi/12,pi/12,24)
            for a in places(-pi/12,pi/12,5):
                for q0 in [-1,1]:
                    def scroll(u,v,d):
                        return pos(a+q0*(.026+.021*u),r1-.361-d,z+.196+.118*v)
                    crest(s,[([scroll(px,py,pz) for px,py,pz in ps],w0,w1)
                        for ps,w0,w1 in paths("dragon" if q0==1 else "phoenix",2)],.012)
                rhythm(s,"yellow",r1-.366,a,z+.219,.026,26,7)
        for a in [pi/12]:
            loc=pos(a,(r1+r2)/2,b+.181)
            box(s,"rosewood",loc,(.376,r2-r1+.302,h),a,bevel=.016)
            box(s,"pattern-green",pos(a,(r1+r2)*.5,b+.181-h/2),(.323,r2-r1+.16,.033),a)
            for t in [-1,1]:
                trim(s,"yellow",local(.137*t,r1,b+.163-h/2,a),local(.137*t,r2,b+.163-h/2,a),.019,6)
            for q in range(3):
                c=pos(a,r1+.322+.762*q,b+.148-h*.5)
                ring(s,"gilt",.103,0,.014,14,5,c)
        cache={}
        for a in circle(0,tau,12)[:-1]:
            stamp(cache,g,0,s,"radial-frames",origin,a)
    s=skin()
    for m,(r,z0,z1) in enumerate([(9.26,11.91,16.535),(6.912,17.308,23.334)]):
        # Painted vertical panels between the ceiling rings.
        banded(s,"mahogany",r-.194,r+.173,z0,z1,-pi/12,pi/12,24)
        pitch=(z1-z0)/(4+m)
        for k in range(4+m):
            z=z0+k*pitch
            banded(s,"lacquer",r-.324,r+.021,z,z+.165,-pi/12,pi/12,18)
            banded(s,"gilt",r-.336,r-.296,z+.026,z+.056,-pi/12,pi/12,18)
            banded(s,"cloud",r-.221,r-.192,z+.193,z+pitch-.029,-pi/12,pi/12,18)
            for j in range(3):
                a=(j-1)*pi/18
                banded(s,["indigo","pattern-green"][(k+j)%2],r-.257,r-.206,z+.224,
                    z+pitch-.073,a-.082,a+.082,13)
                def spot(x,y):
                    return pos(a+pi*x/18,r-.268,z+.213+(.505+y)*(pitch-.295))
                for direction in [-1,1]:
                    line=[spot(direction*x,y) for x,y in
                        [(.283,-.467),(.218,-.268),(.341,-.062),(.279,.112),(.367,.299),(.236,.48)]]
                    tube(s,"cloud",line,.024,5)
                for sign in [-1,1]:
                    def scroll(x,y,d):return spot(sign*(.135+.117*x),.321*y)-pos(a,d)
                    crest(s,[([scroll(px,py,pz) for px,py,pz in ps],w0,w1)
                        for ps,w0,w1 in paths("dragon" if (j+k)%2 else "phoenix",2)],.024)
                    stroke=[spot(sign*(.153+.138*t),.384+.017*cos(11*t)) for t in circle(-1,1,15)]
                    tube(s,"yellow",stroke,.01,5)
    cache={}
    for j in range(12):stamp(cache,g,0,s,"upper-wainscot",origin,pi*j/6)
    for j in range(4):
        a=j*pi/2
        s=skin()
        if not j:
            box(s,"indigo",(0,-WELL,23.523),(2*WELL+.518,.852,1.157),bevel=.019)
            box(s,"lacquer",(0,-WELL,24.473),(2*WELL+.438,.816,.767),bevel=.021)
            for sign in [-1,1]:
                for x in [0,1.921*sign]:
                    if not x and sign==1:continue
                    w=2.249 if not x else 1.358
                    block(s,"cloud",x,-WELL,22.946,w,.679,.059)
                    block(s,"jade" if x else "pattern-green",x,-WELL,22.919,w-.167,.525,.043)
                    for side in [-1,1]:
                        block(s,"cloud",x,-WELL+.434*side,23.478,w,.045,.975)
                        block(s,"pattern-green" if not x else "ultra",x,-WELL+.461*side,23.48,w-.167,.062,.829)
                        pitch=w/2-.144
                        for t in [-1,1]:
                            def side_face(u,v,d):
                                return point(x+pitch*t*(.493+.464*u),-WELL+(.496+d)*side,23.472+.347*v)
                            crest(s,[([side_face(px,py,pz) for px,py,pz in ps],w0,w1)
                                for ps,w0,w1 in paths("dragon" if x else "phoenix",3)],.032)
                    for t in [-1,1]:
                        def below(u,v,d):
                            return point(x+pitch*t*(.493+.463*u),-WELL+.225*v,22.891-d)
                        crest(s,[([below(px,py,pz) for px,py,pz in ps],w0,w1)
                            for ps,w0,w1 in paths("dragon",3)],.025)
                    for r in [.035,.074]:
                        ring(s,"gold",r,0,.012,19,6,(x,-WELL,22.887))
                    for d in [-1,1]:
                        for y in [-.179,.179]:
                            ring(s,"gold",.038,0,.009,15,5,(x+w*.397*d,-WELL+y,22.872))
                        path=[(x+d*(w/2-.154+.056*sin(21*t)),-WELL+t,22.89) for t in circle(-.281,.281,24)]
                        tube(s,"cloud",path,.024,5)
                for z in [23.064,23.961,24.192,24.608]:
                    block(s,"yellow",0,-WELL+sign*.432,z,2*WELL,.042,.039)
            beam(s,"pattern-green",(-2.674,-3.291,24.559),(-3.423,-2.736,24.559),.982,.769)
            beam(s,"jade",(-2.739,-3.254,24.172),(-3.378,-2.786,24.172),.935,.095)
        stamp(cache,g,1,s,"square-lantern-frame",origin,a)
    s=skin()
    # Purlin rings, tapered ridge rafters and the central pendant above
    # the decorated ceiling. Retained when the tile meshes are hidden.
    for t in [.195,.378,.663,.837,.979]:
        r,z=slope_at(2,t)
        ring(s,"mahogany",r,z-.448,.121,135,12)
    drum(s,"rosewood",.399,27.63,33.492,48,bevel=.033)
    for a in circle(0,tau,36)[:-1]:
        for t,u in zip([.149,.379,.665,.837],[.379,.665,.837,1]):
            p,h=slope_at(2,t)
            r,z=slope_at(2,u)
            beam(s,"rosewood",pos(a,p,h-.279),pos(a,r,z-.274),.134,.152)
        if round(18*a/pi)%3==0:
            beam(s,"rosewood",pos(a,3.19,25.038),pos(a,2.993,30.214),.339,.391)
            beam(s,"lacquer",pos(a,3.328,30.078),pos(a,.149,30.234),.499,.51)
            beam(s,"mahogany",pos(a,3.249,29.937),pos(a,.195,32.286),.193,.271)
    finish(s,"ridge-post-and-rafters",g)

# Assembly: ceilings
def ceilings(root):
    palette()
    g=node("coffered-ceilings",root)
    lib={}
    def medallion(s,r,z,rad,key):
        center=point(0,-r,z)
        drum(s,key,rad,-.021,.008,24,center)
        ring(s,"yellow",rad,0,.013,24,5,center)
        line=[]
        for a in circle(0,tau,60):
            t=rad*(.72+.141*cos(7*a))
            line.append(center+pos(a,t,-.021))
        tube(s,"gold",line,.013,5,False)
        for a in circle(0,tau,7)[:-1]:
            taper(s,"gilt",[center+pos(a,rad*.292,-.023),center+pos(a+.143,rad*.613,-.026)],.018,.006,5)
        oval(s,"gold",center+point(0,0,-.024),(.047,.047,.022),8,5)
    # Five panels across and two deep in each bay at the middle level.
    for layer,(lo,hi,z,n,k) in enumerate([(9.211,12.103,11.786,84,2),
                  (6.795,9.332,17.183,60,2),(2.786,6.942,24.487,48,4)]):
        ss=skin()
        annulus(ss,"rosewood",lo-.036,hi+.044,z+.039,z+.163,240)
        if layer==2:
            annulus(ss,"lacquer",2.893,4.477,23.942,24.499,177)
            for q in [3.082,3.644,4.114]:
                ring(ss,"indigo",q,23.923,.036,144,7)
                ring(ss,"gilt",q+.111,23.934,.023,144,6)
            for q in [2.82,3.201]:
                annulus(ss,"jade",q-.113,q+.244,23.899,24.014,180)
                ring(ss,"lake",q-.071,23.896,.019,170,6)
            for a in circle(0,tau,36)[:-1]:
                def surface(u,v,d):return pos(a+u*.079,2.982+v*.247,23.893-d)
                crest(ss,[([surface(px,py,pz) for px,py,pz in ps],w0,w1)
                    for ps,w0,w1 in paths("phoenix",3)],.023)
                rail=[pos(a-.077,2.568,23.884),pos(a-.082,2.822,23.884),pos(a-.077,3.261,23.884)]
                tube(ss,"cloud",rail,.029,7)
        for rad in circle(lo,hi,k):
            annulus(ss,"jade",rad-.056,rad+.055,z-.076,z+.076,204)
            ring(ss,"lake",rad,z-.081,.021,192,6)
        finish(ss,"circular-beam",g)
        for j in range(k):
            r0=mix(lo,hi,j/k)
            r1=mix(lo,hi,(j+1)/k)
            r=(r0+r1)*.5
            s=skin()
            m=pi/n
            pad=min((r1-r0),2*r0*m)*.24
            for depth,p,key in [(0,.032,"cloud"),(.009,.093,"indigo"),(.018,.121,"lake")]:
                banded(s,key,r0+p,r1-p,z-depth,z+.061-depth,-m+p/r,m-p/r,6)
            beam(s,"beam",pos(-m,r0,z),pos(-m,r1,z),.089,.147)
            trim(s,"gilt",pos(-m,r0,z-.077),pos(-m,r1,z-.077),.013)
            medallion(s,r,z-.021,pad,"lacquer" if not layer else "ultra")
            for u in range(n):
                a=(u+.5)*tau/n
                stamp(lib,g,(layer,j),s,["outer-coffer","middle-coffer","inner-coffer"][layer],origin,a)
    # Twelve posts and brackets on the square girders support the lantern.
    for j in range(12):
        s=skin()
        if not j:
            x=2.529
            block(s,"indigo",0,-2.978,23.972,.376,1.083,.286)
            box(s,"cloud",(0,-2.71,23.826),(.422,.448,.095),bevel=.021)
            block(s,"jade",0,-2.696,23.778,.236,.343,.03)
            drum(s,"vermilion",.172,23.922,25.479,36,(0,-x,0))
            for z in [23.946,24.005,25.246,25.38]:
                ring(s,"gold",.175,z,.014,24,5,(0,-x,0))
            for a in circle(0,tau,5)[:-1]:
                for z in [24.131,24.432,24.747,25.063]:
                    line=[pos(a+u*.431,.176,z+.103*sin(4.9*u))+point(0,-x) for u in circle(-1,1,15)]
                    tube(s,"gilt",line,.014,6)
            square(s,"jade",[(.26,.27,25.341),(.45,.508,25.463),(.427,.496,25.509)],(0,-x,0))
            for k in range(3):
                z=25.514+.169*k
                r=x-.122*k
                block(s,"cloud",0,-r,z,.212,1.295,.152)
                block(s,"indigo",0,-r,z-.068,.117,1.141,.038)
                for sign in [-1,1]:
                    beam(s,"pattern-green",(0,-r,z),(.394*sign,-r,z+.122),.125,.098)
                    block(s,"gold",.319*sign,-r,z+.167,.134,.139,.073)
            for t in [-1,1]:
                for k in range(4):
                    q=t*.102
                    r=x-.123*k
                    z=25.525+k*.164
                    trim(s,"gilt",(q,-r+.609,z-.062),(q,-r-.241,z-.062),.016)
        stamp(lib,g,"seat",s,"lantern-post",origin,(j+.5)*pi/6)
    for z,r,k in [(23.974,2.817,"lacquer"),(24.207,2.796,"indigo"),
                   (25.343,2.817,"lacquer"),(25.46,2.607,"ultra"),(25.883,2.223,"rosewood")]:
        s=skin()
        annulus(s,k,r-.123,r+.216,z-.06,z+.052,129)
        ring(s,"gold",r-.106,z+.05,.023,122,6)
        finish(s,"lantern-ring",g)
    s=skin()
    for rad,z in [(2.774,24.239),(2.775,24.869),(2.774,25.534),(2.484,25.71),(2.171,25.938)]:
        annulus(s,"lacquer",rad-.029,rad+.063,z-.056,z+.071,108)
        ring(s,"gold",rad-.036,z-.035,.012,112,5)
    annulus(s,"indigo",2.897,3.426,24.083,25.472,102)
    annulus(s,"wine",2.712,3.042,25.445,25.862,137)
    annulus(s,"rosewood",.978,2.828,26.025,26.168,129)
    finish(s,"lantern-back",g)
    for u in range(36):
        s=skin()
        if not u:
            block(s,"jade",0,-2.794,24.884,.096,.251,1.316)
            block(s,"yellow",0,-2.655,24.884,.044,.021,1.309)
            for z in [24.531,25.201]:
                block(s,"pattern-green",0,-2.844,z,.436,.097,.511)
                rhythm(s,"yellow",2.785,0,z,.182,28,7)
                trim(s,"gold",(-.224,-2.799,z-.211),(.212,-2.799,z+.211),.012)
            for k in range(3):
                r=2.596-.123*k
                z=25.439+.148*k
                p=pos(0,r,z)
                q=pos(0,r-.298,z+.054)
                beam(s,"indigo",p,q,.082,.095)
                trim(s,"cloud",p-UP*.049,q-UP*.052,.012)
                for d in [-1,1]:
                    l=pos(d*.075,r-.304,z+.102)
                    beam(s,"rosewood",q,l,.109,.097)
                    trim(s,"gold",q-UP*.051,l-UP*.05,.009,6)
                    square(s,"cloud",[(.079,.073,0),(.107,.116,.048),(.104,.118,.131)],l)
        stamp(lib,g,"inner",s,"lantern-rails",origin,u*pi/18)
    # Four concentric courses of painted, tapering cells surround the
    # inner blue dragon border. Ornaments face down into the hall.
    for j,(r0,r1,n) in enumerate([(1.013,1.296,24),(1.296,1.625,24),(1.625,1.978,28),(1.978,2.374,32)]):
        for u in range(n):
            s=skin()
            if not u:
                z=26.054-j*.017
                m=pi/n
                r=(r0+r1)*.5
                banded(s,"jade",r0,r1,z-.057,z+.069,-m,m,4)
                banded(s,"cloud",r0+.014,r1-.014,z-.071,z-.036,-m+.013,m-.013,4)
                medallion(s,r,z-.071,.337*(r1-r0),"lacquer")
                for a in [-m*.711,m*.711]:
                    trim(s,"gold",pos(a,r0+.046,z-.073),pos(a,r1-.031,z-.073),.009,5)
            stamp(lib,g,(5,j),s,"floral-cell",origin,(u+.5)*tau/n)

# Assembly: dragons
def dragons(root):
    palette()
    g=node("dragon-and-phoenix-caisson",root)
    s=skin()
    annulus(s,"ultra",.764,1.064,25.904,26.162,127)
    annulus(s,"wine",.873,.983,26.139,26.844,125)
    annulus(s,"lake",.66,.964,26.747,26.869,119)
    for r,z in [(.767,25.885),(1.043,25.89),(.736,26.297),(.647,26.723)]:
        ring(s,"gold",r,z,.019,112,8)
    for j in range(16):
        a=j*pi/8
        def cloud(u,v,d):
            return pos(a+.159*u,.91+.106*v,25.892-d)
        crest(s,[([cloud(px,py,pz) for px,py,pz in ps],w0,w1)
            for ps,w0,w1 in paths("dragon" if j%2 else "phoenix",2)],.016)
        oval(s,"gilt",pos(a-.176,.898,25.884),(.019,.026,.027),11,7)
        for d in [-1,1]:
            for k in range(3):
                x=.732-.061*k
                z=26.197+k*.182
                p,q=pos(a,x+.182,z),pos(a,x-.091,z+.071)
                if d==1:
                    beam(s,"cloud",p,q,.081,.107)
                    trim(s,"gold",p-UP*.05,q-UP*.051,.013,6)
                beam(s,"jade",q,pos(a+d*.128,x,z+.134),.077,.066)
                square(s,"gilt",[(.061,.063,0),(.08,.085,.055),(.076,.085,.067)],pos(a+d*.128,x,z+.148))
    finish(s,"three-cai",g)
    s=skin()
    drum(s,"bronze-gilt",.724,26.689,26.851,144,bevel=.062)
    for a in circle(0,tau,24)[:-1]:
        line=[pos(a+.093*sin(t),.554+.088*cos(t),26.683) for t in circle(0,tau,27)]
        tube(s,"gilt",line,.019,7,False)
        oval(s,"outer-gold",pos(a,.566,26.653),(.031,.048,.045),12,9)
    # Dragon scales, two pairs of paws and a horned head in relief.
    def chain(t):
        return pos(.672+t*4.99,.343+.124*sin(10*t),26.647-.209*t**3)
    taper(s,"gold",[chain(t) for t in circle(0,1,159)],.029,.133,18)
    for t in circle(.021,.939,59):
        a=angle(chain(t+.001)-chain(t-.001))
        p=chain(t)
        v=point(-sin(a),cos(a))
        r=.029+.098*t
        tube(s,"gilt",[p+(v*cos(h)+UP*sin(h))*r for h in circle(pi,2*pi,13)],.009,6)
    for t in [.304,.783]:
        for d in [-1,1]:
            p=chain(t)
            q=p+point(.076*d,.141*d,-.089)
            taper(s,"gold",curve([p,p+point(-.079*d,.095*d,-.047),q],8),.043,.028,8)
            for k in [-1,0,1]:
                taper(s,"gilt",curve([q,q+point(k*.042,d*.048,-.037),q+point(.012+k*.062,.08*d,-.021)],6),.017,.006,7)
    p=chain(1)
    oval(s,"gold",p,(.154,.142,.098),24,17)
    oval(s,"gilt",p+point(0,-.123,-.036),(.108,.079,.067),19,11)
    for d in [-1,1]:
        trace(s,"gold",[p+point(d*.066,.013,-.062),p+point(d*.093,.141,-.117),
                         p+point(d*.114,.188,-.083),p+point(d*.079,.246,-.044)],.021,9)
        oval(s,"ultra",p+point(d*.062,-.062,-.088),(.036,.026,.021),14,9)
        trace(s,"gilt",[p+point(d*.023,-.183,-.076),p+point(d*.122,-.161,-.104),
              p+point(d*.191,-.113,-.094),p+point(d*.224,-.164,-.027)],.009)
    # Fan of individually tapered feathers behind the phoenix.
    p=point(.145,.215,26.542)
    oval(s,"outer-gold",p,(.083,.125,.051),23,15)
    trace(s,"gold",[p,p+point(-.049,-.095,-.051),p+point(-.096,-.152,-.016)],.031)
    for d in [-1,1]:
        for j in range(9):
            v=(j-4)*.023
            taper(s,"gilt",curve([p,p+point(d*.139,.052,-.031),p+point(d*(.142+v),.147+v,.051),
                 p+point(d*(.163+v),.236+v,.096)],4),.019,.005,7)
    oval(s,"pale-gilt",(0,0,26.493),(.099,.099,.099),32,18)
    for j in range(18):
        a=tau*j/18
        q=point(0,0,26.645)
        path=[q+pos(a+.117*sin(t),.476+.034*t*cos(t),.007*t) for t in circle(0,4.654,22)]
        taper(s,"gilt",path,.017,.006,6)
    for j in range(6):
        q=chain(.137*j+.172)
        a=1.71+j*pi*.172
        line=[q+pos(a+sin(v*3),.082*v,-.026*sin(v*pi)) for v in circle(0,1,28)]
        taper(s,"yellow",line,.017,.006,6)
    finish(s,"dragon-phoenix-relief",g)

# Assembly: altar
def altar(root):
    palette()
    g=node("ritual-furnishings",root,(0,0,FLOOR))
    s=skin()
    square(s,"marble0",[(5.719,4.298,-.004),(5.719,4.298,.098),(5.579,4.221,.162),
         (5.526,4.162,.695),(5.701,4.285,.764),(5.728,4.298,.838)],(0,3.233,0))
    for j in range(4):
        for k in range(-2,3):
            box(s,"tile4",(k*1.116,1.091-(4-j)*.346+.169,.104*(j+1)),(1.113,.357,.208*(j+1)),bevel=.009)
    for x in [-2.744,-1.413,-.889,.889,1.413,2.744]:
        for y,z in [(-.304,.021),(1.113,.838)]:
            box(s,"lacquer",(x,y,z+.382),(.105,.105,.764),bevel=.012)
            box(s,"gold",(x,y,z+.126),(.113,.113,.249))
            square(s,"gold",[(.11,.11,.701),(.145,.145,.757),(.119,.119,.796)],(x,y,z))
            oval(s,"gilt",(x,y,z+.847),(.067,.067,.081),13,8)
        for z in [.236,.677]:
            beam(s,"rosewood",(x,-.304,z),(x,1.113,z+.838),.068,.107)
        if abs(x)==2.744:
            for h in [1.024,1.473]:
                block(s,"lacquer",x,3.133,h,.084,4.056,.091)
            for k in range(1,11):
                block(s,"rosewood",x,1.11+.397*k,1.248,.073,.071,.479)
    for x in [-1,1]:
        block(s,"vermilion",x*1.149,1.112,1.395,.519,.12,.214)
        block(s,"gold",x*1.149,1.041,1.442,.366,.014,.028)
        block(s,"vermilion",x*1.149,-.308,.612,.513,.108,.187)
        box(s,"rosewood",(x*1.15,1.879,.85),(.099,1.464,.096))
    finish(s,"stone-altar-steps",g)
    s=skin()
    # Recessed, elevated tablet enclosure, carved panels and dark canopy.
    square(s,"mahogany",[(2.778,1.454,.804),(2.877,1.509,.931),(2.519,1.315,1.342),
        (2.64,1.49,1.446)],(0,4.121,0))
    block(s,"shaded",0,4.727,2.473,2.678,.159,3.163)
    for d in [-1,1]:
        for x in [.543,1.068,1.262]:
            block(s,"rosewood",d*x,4.606,2.626,.087,.105,2.688)
            block(s,"gold",d*x,4.541,2.626,.017,.021,2.686)
        for r in [3.479,4.681]:
            drum(s,"mahogany",.087,1.334,3.872,18,(d*1.261,r,0))
            for z in [1.429,1.522,3.578,3.699]:
                ring(s,"gold",.086,z,.011,16,6,(d*1.261,r,0))
        block(s,"rosewood",1.253*d,4.192,2.542,.124,1.009,2.349)
        for j in range(4):
            block(s,"gold",d*1.221,3.514+j*.322,3.587,.287,.036,.337)
        for j in range(10):
            x=.541*d+.522*d*sin(j)
            oval(s,"bronze-gilt",(x,3.292,3.762),(.111,.073,.057),11,8)
    for j in range(4):
        w=3.104-j*.152
        square(s,"mahogany",[(w,1.782,3.737+.088*j),(w,1.785,3.789+.088*j),
                 (w-.051,1.722,3.839+.088*j)],(0,4.08,0))
        rect(s,"bronze-gilt",-w*.5,3.179,3.739+.088*j,w*.5,3.201,3.772+.088*j)
    for x in places(-1.343,1.343,9):
        tube(s,"gold",[(x+.083*cos(a),3.169,3.851+.076*sin(a)) for a in circle(0,tau,23)],.016,5)
    box(s,"indigo",(0,4.213,2.234),(.434,.141,1.494),bevel=.041)
    for d in [-1,1]:
        block(s,"gold",.199*d,4.132,2.234,.018,.038,1.421)
        block(s,"gold",0,4.133,2.235+.692*d,.409,.026,.027)
    for d in [-1,1]:
        for x in [.794*d,1.192*d]:
            for h in places(1.637,3.626,5):
                def motif(u,v,depth):return point(x+.113*u,4.595-depth,h+.179*v)
                crest(s,[([motif(px,py,pz) for px,py,pz in ps],p,q)
                     for ps,p,q in paths("phoenix",2)],.012)
        for q in [.068,.112]:
            trim(s,"gold",(1.269*d,3.382,1.572+q),(1.267*d,3.38,3.522-q),.005,5)
        for h in places(1.762,3.539,8):
            roll(s,"bronze-gilt",(1.262*d,3.39,h),0,.046,.114,.008)
        for j in range(9):
            x=d*(.14+.139*j)
            z=3.694+.061*cos(j*.742)
            trace(s,"gold",[(x-d*.117,3.263,z),(x-d*.052,3.202,z-.084),(x,3.201,z),
                            (x+d*.039,3.236,z+.013)],.016,6,4)
    # Censer and candlesticks remain independent from the tablet screen.
    finish(s,"tablet-canopy",g)
    cache={}
    def set_piece(parent,at,az,scale):
        s=skin()
        if not cache:
            for k in [-1,1]:
                for t in [-1,1]:
                    x=k*.911
                    y=t*.314
                    square(s,"patina",[(.126,.131,0),(.074,.109,.083),(.083,.109,.642),(.148,.164,.753)],(x,y,0))
                    for h in [.122,.689]:
                        box(s,"gold",(x,y,h),(.096,.123,.022))
                block(s,"bronze",k*.913,0,.167,.074,.728,.066)
                block(s,"bronze",0,k*.311,.682,1.862,.084,.103)
            for x in [-1,1]:
                turn(s,"bronze-gilt",[(.081,.817),(.092,.86),(.036,.917),(.029,1.358),
                     (.105,1.379),(.113,1.422),(.061,1.451),(.022,1.537),(0,1.577)],18,(x*.501,-.099,0))
                for h in [.946,1.204,1.333]:
                    ring(s,"censer",.037,h,.011,18,6,(x*.501,-.099,0))
                for y in [-1,1]:
                    trace(s,"gold",[(x*.886,y*.363,.432),(x*.826,y*.361,.602),(x*.609,y*.365,.682)],.019)
                    roll(s,"gold",(x*.777,y*.367,.565),0,.032,.042,.011,15)
            for x in places(-.884,.884,15):
                tube(s,"brass-pin",[(x+.044*cos(a),-.371,.657+.037*sin(a)) for a in circle(0,tau,23)],.01,6)
            box(s,"bronze",(0,0,.772),(2.193,.893,.109),bevel=.022)
            block(s,"gold",0,-.446,.772,2.182,.013,.021)
            turn(s,"censer",[(0,.824),(.133,.828),(.108,.894),(.219,.965),(.226,1.031),
                 (.182,1.107),(.211,1.131),(.174,1.163),(.142,1.202),(.038,1.237),(0,1.271)],32)
            for z,r in [(1.043,.214),(1.125,.215),(1.224,.049)]:
                ring(s,"gold",r,z,.009,28,6)
            for d in [-1,1]:
                trace(s,"gold",[(d*.21,0,.949),(d*.317,0,1.054),(d*.258,0,1.166),(d*.207,0,1.071)],.018)
                turn(s,"ultra",[(0,.826),(.097,.829),(.111,.944),(.117,1.124),(.089,1.286),
                    (.055,1.332),(.065,1.383),(.095,1.412),(0,1.43)],19,(d*.744,.022,0))
                for h,r in [(.938,.114),(1.266,.093),(1.427,.058)]:
                    ring(s,"gold",r,h,.013,16,6,(d*.744,.022,0))
        stamp(cache,parent,0,s,"ritual-vessels",at,az,scale)
    set_piece(g,(0,2.628,.842),0,1.061)
    for d in [-1,1]:
        for j in range(3):
            a=d*(pi*.491+j*.145*pi)
            set_piece(g,pos(a,7.203,.004),a+pi,.996)
