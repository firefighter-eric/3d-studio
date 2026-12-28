"""Basílica de la Sagrada Família. Architectural reconstruction, September 2026.

Metres above the nave floor. Working +X toward Marina (Nativity), +Y toward
Provença (apse), origin at the crossing. The final site transform faces the
Nativity toward the street camera and raises the floor from estimated grade.
"""
X,Y,Z=(Vector(p) for p in ((1,0,0),(0,1,0),(0,0,1)))
O=Vector(origin)
GRADE=-2.3
PLANE_TREES=[(-63,-47,8.263),(-45,-57,10.213),(-61,-18,8.347),(-63,22,7.23),(-53,42,9.82),
             (61,-29,8.523),(56,-45,8.88),(39,-56,11.75),(62,35,9.177),(48,48,8.156)]
EV=11.25
MARY=23.5
AISLES=[-48.75,-41.25,-33.75,-26.25,-18.75]

def pt(x,y,z):
    return Vector((x,y,z))

def pol(a,r=1,z=0,x=0):
    return Vector(radial(a,r,z,x))

def ort(a):
    return pt(cos(a),sin(a),0)

def palette():
    for prefix,colours in {
        "honey":"bc9d7c b69878 c2a582 c9ab88 a78869 b6997e",
        "old":"967c61 8d7159 997c63 9e856c 846951 aa9075",
        "sillar":"c9b397 e0cbb1 dcc7b0 c0ad98 d1b9a6 e6d6be",
        "shell":"d4ccc1 bbb5ad e7e1d9 c9c0b4 b4a99e",
        "sillarw":"d0bc9d ccb59d d1baa0 c9b9a7 c4ae96 ceb89f",
        "blue":"8e9baa 738095 697887 8890ad a4b5c3",
    }.items():
        for i,h in enumerate(colours.split()): finishes[prefix+str(i)]=(h,.015,.78)
    for k,h in {
        "whiting":"ede7db","ragstone":"ab9478","joint":"7a6759",
        "joint-old":"544135","shade":"403328","cavity":"1e1a18",
        "porphyry":"966758","basalt":"6b6866","granodiorite":"b5aca2",
        "slatestone":"5b5860","travertine":"d2bba2","weathering":"716252",
        "satin":"efdfcb","wood":"7e4426","rust":"ad6545",
    }.items(): finishes[k]=(h,.03,.68)
    for k,h in {
        "mosaic":"fffcf5","yellow":"eab320","orange":"de742f","azur":"337293",
        "claret":"832638","ruby":"b42c28","green":"2b6140","rose":"da8286",
        "quartz":"d3edf1","cloud":"95bed8","obsidian":"352738","dove":"e3ded6",
    }.items(): finishes[k]=(h,.17,.27)
    for k,h in {"gilt":"deb05e","leaf":"ffda6e","oxide-bronze":"4c594e","inox":"bbcdd0",
                "blackened":"292a2d","leads":"414649","golden":"a57640"}.items():
        finishes[k]=(h,.74,.3)
    finishes["lancet"]=("27313a",.49,.19)
    finishes["cross-light"]=("789cae",.59,.14)
    if "lit" not in materials:
        paint("lit","ffe8aa",.09,.29,1,1.9)
        paint("opal","c1e8e8",.29,.15,1,.19)
        paint("frosted","def9f9",.32,.19,1,.23)
        for i,h in enumerate("1149b9 348bcc 49bcd9 117969 8bb741 6b4d98 882a4b e74519 d81124 f89520 f5c532 fbe598".split()):
            paint("vidre"+str(i),h,.18,.23,1,.48)

def tint(prefix,seed):
    return prefix+str(int(sample(seed)* (5 if prefix in ("blue","shell") else 6)))

def coord(p,u,v,x,y):
    return p+u*x+v*y

def loop(s,k,arr,w,n=8):
    tube(s,k,arr+[arr[0]],w,n,False)

def bead(s,k,p,r,n=10):
    oval(s,k,p,(r,r,r),n,max(4,n//2))

def rosette(s,k,p,u,v,n,a,b,h=0):
    w=u.cross(v).normalized()*h
    pts=[p+(u*sin(j*pi/n)-v*cos(j*pi/n))*(a if j%2==0 else b) for j in range(n*2)]
    for j in range(len(pts)):
        solid(s,k,[pts[j-1],pts[j],p+w])

def scale_repeat(src,par,loc,a=0,sc=1):
    dup=linked(src,par,src["part"])
    dup.location=loc
    dup.rotation_euler.z=a
    dup.scale=(sc,)*3 if isinstance(sc,(int,float)) else sc
    return dup

def array(s,name,parent,n,offset=0):
    item=finish(s,name,parent,az=offset)
    for i in range(1,n): repeat(item,parent,az=offset+tau*i/n)
    return item

def rows3(s,k,p,u,v,outline,h):
    w=u.cross(v).normalized()
    loft(s,k,[[p+u*x+v*y+w*d for x,y in outline] for d in (-h,0)],smooth=False,caps=True)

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
    "X":"0069 0960","Y":"093469 3430","Z":"09690060","-":"0454","_":""}

def lettering(s,k,word,p,u,v,height,weight=.069,aspect=1):
    u=u*(height/9*aspect)
    v=v*(height/9)
    start=p-u*((len(word)*8.6-2.6)*.5)-v*4.5
    for j,c in enumerate(word):
        for g in LETTER[c].split():
            tube(s,k,[start+u*(int(x)+j*8.6+(3 if c=="I" else 0))+v*int(y)
                      for x,y in zip(g[::2],g[1::2])],height*weight,6)

def jewel_box(s,word,k,r0,r1,z0,z1,a,w,metal):
    # Tall letters on stacked projecting hexagonal shields.
    b=(z1-z0)/len(word)
    v=(pol(a,r1-r0,z1-z0)).normalized()
    u=ort(a)
    q=u.cross(v)
    for i,c in enumerate(word[::-1]):
        t=(i+.5)/len(word)
        p=pol(a,r0+(r1-r0)*t,z0+(z1-z0)*t)
        faceplate=[(w*sin(j*pi/3),-b*.6*cos(j*pi/3)) for j in range(6)]
        rows3(s,k,p,u,v,faceplate,.36)
        lettering(s,metal,c,p+q*.04,u,v,b*.624,.083,min(1,w*2/b))
        for d in (-1,1): bead(s,"golden",p+u*w*.71*d,.046,6)

def ico():
    # Polar axis through two opposite vertices. Also supplies the twelve
    # pentagonal bases of the morning star by duality.
    k=1/sqrt(5)
    points=[Z]+[pol((j+d*.5)*tau/5,2*k,(1-2*d)*k) for d in range(2) for j in range(5)]+[-Z]
    triangles=[]
    for i in range(12):
        for j in range(i):
            for t in range(j):
                if min(points[i].dot(points[j]),points[j].dot(points[t]),points[t].dot(points[i]))>.44:
                    keys=(i,j,t)
                    if points[i].cross(points[j]).dot(points[t])<0:
                        keys=(i,t,j)
                    triangles.append(keys)
    return points,triangles

# Working azimuth pi/2 is Marina. Apostles read from left to right when
# standing on the corresponding street. The outside pair stands back.
def bells():
    out=[]
    for j,(name,c) in enumerate([("BARNABAS","B"),("SIMON","S"),("JUDAS","J"),("MATTHIAS","M"),
                                  ("JACOBUS","J"),("BARTHOLOMAEUS","B"),("THOMAS","T"),("PHILIPPUS","P")]):
        west=j>=4
        a=-pi/2 if west else pi/2
        x=[-14.72,-7.15,7.15,14.72][j%4]
        outer=abs(x)>10
        y=32.89 if outer else 34.03
        if west: y=33.18 if outer else 34.97
        height=(107 if outer else 112) if west else (98.5 if outer else 107)
        out.append((j,west,outer,a,pol(a,y,0,x),height,name,c))
    return out

def bell_floors(west,outer):
    shoulder=(57.5 if west else 55.12)-(3.43 if outer else 0)
    return shoulder-13.6,shoulder-3.1,shoulder

def ab(a,z,w,west):
    # The flanks of adjacent base piers interlock at the square corners.
    lo=max(0,min(1,(41.32-z)/14.31))
    r=5.493/(abs(sin(a))+abs(cos(a)*(.774 if west else 1)))
    x=max(-3.94,min(3.94,sin(a)*r))
    xx=3.83 if not west else 3.63
    y=4.46 if west else 3.83
    return pt(x*lo+xx*sin(a)*(1-lo)+w*sin(a),
              -r*cos(a)*lo-y*cos(a)*(1-lo)-w*cos(a),z)

APSE=23.5
def axis_piers():
    # Coordinates digitised from plan in 7.5 m bays.
    entries=[]
    for d in (-1,1):
        for j in (-1,1):
            entries.append((12,d*7.5,j*7.5))
            entries.append((10,d*15,j*7.5))
            entries.append((10,d*7.5,j*15))
            entries.append((8,d*22.5,j*7.5))
            entries.append((6,d*15,j*15))
        for j in range(3,8):
            entries.append((8,7.5*d,-7.5*j))
            entries.append((6,15*d,-7.5*j))
        for j in (19.25,APSE):
            entries.append((8,d*8.267,j))
            entries.append((6,d*15,j))
    for i in range(1,7):
        for n,r in ((8,8.267),(6,15)):
            entries.append((n,r*cos(pi*i/7),APSE+r*sin(pi*i/7)))

    return entries

def well(root,cache,kind,p,halfwidth,depth,drop,az=0,rad=0,sweep=0):
    # Radial projection makes the same hyperboloid reach square, rectangular,
    # and annular sectors. Only the outer ring is cut at the bay boundary.
    key=(kind,halfwidth,depth,drop,rad,sweep)
    if key in cache:
        repeat(cache[key],root,p,az)
        return
    s=skin()
    n=96
    throat=.434 if kind in ("nave","apsidal","nave-side","clerestory") else .284 if kind=="choir" else .254
    def surface(x,y,z):
        if rad<0:
            c=max(abs(x),abs(y))/max(.0001,hypot(x,y))
            return pt(x*halfwidth*c,y*depth*c,z)
        if not rad: return pt(x*halfwidth,y*depth,z)
        r=rad-depth*y
        if rad>18:
            a=sweep*abs(x)
            edge=min(21.111/cos(a),22.831/(cos(a)+sin(a)))
            r=15+(edge-15)*(r-15)/(rad+depth-15)
        return pt(r*sin(sweep*x),rad-r*cos(sweep*x),z)
    def at(a,f,i):
        u,v=sin(a),-cos(a)
        limit=1/max(abs(u),abs(v))
        # Hyperboloid of revolution with an ogival, alternating outer cut.
        edge=limit if f==1 else .867+.041*cos(a*8)
        q=sqrt(throat*throat+(edge*edge-throat*throat)*f*f)
        fall=drop*f
        if f==1:
            fall=drop
        elif f>.68:
            fall+=drop*.091*((i%2)-.5)
            q+=.065*(1 if i%2 else -1)
        return surface(u*q,v*q,-fall)
    last=None
    warm=kind in ("nave","nave-side","crossing","central","altar")
    pat=["honey2","honey3","satin","sillar1"] if warm else ["whiting","shell2","satin","shell0"]
    for j,f in enumerate([0,.067,.147,.23,.322,.431,.552,.671,.726,.801,.891,1]):
        row=[at(tau*i/n,f,i) for i in range(n)]
        if last is not None:
            for i in range(n):
                c=(i//2+j%2)%4
                k=pat[c] if f<.931 else ("satin" if f<.93 else "whiting")
                if j>=10 and i%6 in (0,1): k="shell0"
                solid(s,k,[last[i-1],last[i],row[i]])
                solid(s,pat[(c+1)%4] if f<.91 else "shell2",[last[i-1],row[i],row[i-1]])
            if j==9: loop(s,"gilt" if warm else "satin",row,.012,5)
        else:
            loop(s,"golden" if warm else "joint",row,.033,6)
            disk=surface(0,0,-.024)
            for i in range(n):
                solid(s,"lit" if (i//12)%2 else "opal",[row[i],row[i-1],disk])
        last=row
    for j in range(12):
        a=tau*j/12
        x,y=throat*.983*sin(a),-throat*.983*cos(a)
        tube(s,"gilt" if warm else "inox",[surface(0,0,-.039),surface(.743*x,.743*y,-.042),
              surface(x,y,-.077)],.015,6)
    if kind in ("nave","central","altar","apsidal"):
        for i in range(2):
            star=[]
            for j in range(20):
                a=j*pi/10
                q=(1 if j%2 else .708)*throat*(1-.163*i)
                star.append(surface(q*sin(a),-q*cos(a),-.23+.139*i))
            loop(s,"gilt" if i else "whiting",star,.041,7)
        bead(s,"lit",surface(0,0,-.145),min(depth*.086,.172),12)
    # Deep triangular pockets give the outer facets their characteristic
    # serrated silhouette when looking directly up from the central aisle.
    for i in range(4):
        pts=[at(tau*i/4+t,f,0)-Z*.031 for t,f in [(-.291,1),(0,.615),(.291,1)]]
        P=sum(pts,O)/3
        tip=P+Z*.196
        for j in range(3):
            solid(s,"shell0" if j else "shell3",[pts[j-1],pts[j],tip])
        if warm: loop(s,"whiting",pts,.042)
    cache[key]=finish(s,"light-"+kind,root,p,az)

def place_sculpture(s,src,p,a,h):
    start=len(s["v"])
    u,v=ort(a),-pol(a)
    for x,y,z in src["v"]: s["v"].append(p+h*(u*x+v*y+Z*z))
    ks=list(src["keys"])
    for indices,slot,smooth in zip(src["f"],src["slots"],src["smooth"]):
        face(s,ks[slot],[i+start for i in indices],smooth)

def cristo(s,k,shade):
    # Terracotta or cut travertine at two very different scales.
    rows=[]
    profile=[(.438,.036,.074,.041),(.53,.015,.081,.068),(.633,0,.073,.063),
             (.724,.004,.116,.083),(.815,.006,.14,.069),(.846,.006,.109,.054),(.869,.004,.046,.039)]
    for z,y,r,d in profile:
        rows.append([pt(r*sin(a),y-d*cos(a),z) for a in [tau*i/17 for i in range(17)]])
    loft(s,k,rows,smooth=True,caps=True)
    rod(s,k,(0,0,.817),(.021,-.037,.921),.031,12)
    oval(s,k,(.023,-.053,.925),(.049,.066,.069),16,9)
    oval(s,shade,(.025,-.036,.954),(.052,.062,.047),15,8,.076)
    taper(s,k,[(.012,-.109,.943),(.017,-.13,.901)],.012,.008)
    taper(s,shade,[(.021,-.088,.894),(.024,-.083,.843)],.031,.007)
    for d in (-1,1):
        tube(s,k,[(.093*d,0,.808),(.151*d,.001,.816),(.261*d,.037,.85),(.315*d,.047,.862),
                  (.367*d,.054,.887),(.466*d,.058,.926)],[.047,.044,.035,.022,.025,.013],10)
        tube(s,k,[(.048*d,.028,.5),(.056*d,-.013,.396),(.067*d,-.088,.272),
                  (.061*d,-.041,.211),(.008*d,.022,.045)],[.054,.051,.033,.039,.018],12)
        oval(s,k,(.483*d,.059,.937),(.026,.011,.022),10,6)
        oval(s,k,(.007*d,.012,.034),(.025,.042,.033),10,6)
        for j in range(4):
            rod(s,k,(d*.488,.061,.934+j*.005),(d*.513,.062,.937+j*.007),.003,5)
        for j in range(4):
            q=.028+j*.024
            tube(s,k,[(.015*d,-.064,.772-q),(.071*d,-.058,.782-q),(.082*d,-.017,.783-q)],.006,6)
    skirt=[]
    for z,r,t in [(.397,.116,.073),(.467,.125,.084),(.529,.092,.079),(.549,.088,.073)]:
        skirt.append([pt(r*sin(a),.003-t*cos(a)+.008*sin(8*a),z+.018*sin(a+.94))
                     for a in [tau*k/32 for k in range(32)]])
    loft(s,"satin",skirt,smooth=False,caps=True)

# Face helper: the outer ring and reveal can be concave, so divide
# annuli explicitly. The last local axis here is the vertical.
def frame(s,k,p,outer,inner,depth):
    for a,b in zip((outer,inner),(inner,outer)):
        y=0 if a is outer else depth
        for j in range(len(a)):
            solid(s,k,[p+pt(x,y,z) for x,z in [a[j-1],a[j],b[j],b[j-1]]])
    for outline in [outer,inner]:
        loft(s,k,[[p+pt(x,y,z) for x,z in outline] for y in [0,depth]],smooth=False)

def oculus(s,P,w,h,k="lancet",m=28):
    hvec=[P+pt(w*cos(a),0,h*sin(a)) for a in [tau*j/m for j in range(m)]]
    solid(s,k,hvec)

def stained(s,P,w,h,warm,seed,clear=False):
    # Individual leaded shards within the aperture. P lies on the inside.
    n=16
    colors=(6,7,8,9,10,11) if warm else (0,1,2,3,4,5)
    last=None
    for k in range(3):
        r=[.352,.682,1][k]
        row=[]
        for i in range(n):
            j=tau*i/n
            q=r if k==2 else r+sample(seed,-.084,.084)
            row.append(P+pt(w*cos(j)*q,sample(seed,-.008,.008),h*sin(j)*q))
        for i in range(n):
            if clear: f="frosted" if (i+k)%3 else "opal"
            else: f="vidre"+str(colors[(i//4+k+int(sample(seed)*2))%6])
            if not last: solid(s,f,[P,row[i-1],row[i]])
            else:
                solid(s,f,[row[i-1],row[i],last[i],last[i-1]])
                if (i-k)%3==0:
                    beam(s,"leads",row[i]+.007*Y,last[i]+.007*Y,.018,.013)
        loop(s,"leads",[p+Y*.01 for p in row],.009 if k<2 else .018,5)
        last=row


def figure(pose,k,trim,angular=False,beard=False,hood=False):
    # Small relief figures. One local unit to the crown. Shoulder, elbow,
    # wrist and hem follow the gesture rather than a fixed metrical grid.
    s=skin()
    kneeling=pose in ("bow","adore","child")
    bend=.127 if kneeling else .042 if pose in ("book","mourn") else .012
    handsets={
        "book":((.069,-.154,.594),(.098,-.154,.677)),
        "bless":((.089,-.117,.571),(.207,-.073,.901)),
        "point":((.172,-.228,.61),(.364,-.191,.788)),
        "pray":((.014,-.168,.764),(.014,-.168,.764)),
        "mourn":((.054,-.173,.91),(.051,-.173,.891)),
        "bow":((.011,-.252,.731),(.011,-.252,.721)),
        "adore":((.193,-.278,.647),(.212,-.264,.682)),
        "child":((.129,-.239,.631),(.164,-.227,.645)),
        "angel":((.263,-.183,.936),(.262,-.176,.958)),
        "staff":((.125,-.141,.559),(.213,-.167,.717)),
        "horn":((.057,-.264,.937),(.109,-.31,.957)),
        "soldier":((.149,-.092,.482),(.157,-.172,.64)),
    }
    n=10 if angular else 32
    p=pt(0,-bend,0)
    rows=[]
    for z,width,depth in [(0,.162,.121),(.042,.179,.139),(.117,.167,.126),(.256,.138,.117),
                       (.485,.123,.094),(.568,.104,.085),(.668,.126,.099),(.769,.148,.089),
                       (.805,.133,.067),(.852,.053,.047)]:
        row=[]
        for i in range(n):
            t=tau*(i+.37*z)/n
            r=1+.08*sin(7*t+2*z)+.064*cos(4*t-z)
            y=.018-.966*bend*z*z
            if kneeling: y+=.143*max(0,1-4.1*z)
            row.append(pt(sin(t)*width*r,y-cos(t)*depth*r,z+.013*cos(t+.72)))
        rows.append(row)
    loft(s,k,rows,smooth=False,caps=True)
    if not angular:
        for j in range(7):
            t=j*.45-1.33
            tube(s,k,[pol(t+.163*z,r,z,0)+Y*(.018-bend*z*z) for z,r in
                      [(.015,.179),(.172,.158),(.31,.124),(.537,.105),(.673,.128)]],
                 [.015,.011,.019,.009,.003],7)
        for j in range(4):
            tube(s,trim,[p+pt(-.096,-.037,.781-j*.044),p+pt(-.049,-.089,.743-j*.036),
                         p+pt(.057,-.084,.722-j*.031),p+pt(.123,-.034,.749-j*.024)],.005,6)
        for j in range(19):
            t=j/18
            A=pt(-.061-.088*t,-bend-.035,.817-.253*t)
            B=pt(.111,-bend-.034,.769-.285*t)
            P=pt(.023,-bend-.098+.017*t,.704-.221*t)
            solid(s,k,[A,P,P-Z*.029,A-Z*.026])
            solid(s,k,[P,B,B-Z*.024,P-Z*.025])
    head=p+pt(.014,-.017,.917)
    rod(s,k,p+Z*.784,head,.041,8)
    oval(s,k,head,(.054,.065,.073),8 if angular else 20,6 if angular else 15,.041 if angular else .013)
    if hood:
        oval(s,trim,head+pt(0,.018,-.013),(.081,.072,.119),18,10,.044)
        tube(s,trim,[head+pt(.074*cos(t),-.047,.079*sin(t)) for t in circle(-.697,pi+.74,14)],.015,9)
        for d in (-1,1):
            rows3(s,trim,head-Y*.042,X,Z,[(d*x,z) for x,z in [(.07,.025),(.097,-.094),(.147,-.257),(.036,-.13)]],.059)
    else:
        oval(s,trim,head+pt(0,.015,.039),(.066,.068,.047),10,7,.224)
    if beard: taper(s,trim,[head+pt(0,-.032,-.041),head+pt(.006,-.058,-.124)],.046,.009,8)
    if pose=="soldier":
        drum(s,trim,.082,-.006,.046,7,head)
        taper(s,trim,[head+.045*Z,head+.099*Z],.081,.039,8)
    for d in [-1,1]:
        q=head+pt(.024*d,-.058,.016)
        beam(s,trim,q+X*.022*d,q-pt(.016*d,0,.006),.011,.014)
        bead(s,"joint-old",q-Z*.012,.005,6)
        bead(s,k,head+X*d*.053,.013,7)
        leg=pt(.072*d,-.123 if not kneeling else .111,.031)
        oval(s,k,leg,(.042,.074,.027),9,5,.05)
        shoulder=p+pt(.116*d,.013,.772)
        x,y,z=handsets[pose][int(d>0)]
        hand=pt(x*d,y,z)
        elbow=shoulder.lerp(hand,.497)+pt(d*.071,-.012,-.138 if pose!="soldier" else -.044)
        tube(s,k,[shoulder,elbow,hand],[.064,.052,.021],6 if angular else 10)
        oval(s,k,elbow,(.051,.052,.056),8,5,.1)
        sleeve=elbow.lerp(hand,.692)
        taper(s,k,[elbow,sleeve],.049,.056,8)
        oval(s,k,hand,(.026,.021,.038),8,5,.066)
        if not angular:
            for j in range(4):
                q=hand+pt((j-2)*.009,-.019,.012)
                rod(s,k,q-Z*.021,q+Z*.019,.004,5)
    taper(s,k,[head+pt(0,-.058,.029),head+pt(.004,-.08,-.019)],.011,.013,6)
    if not angular:
        A=head+pt(0,-.061,-.029)
        tube(s,trim,[A-X*.018,A-Z*.003,A+X*.018],.003,7)
        for d in [-1,1]:
            tube(s,k,[head+pt(.039*d,-.042,.013),head+pt(.028*d,-.053,.027),
                       head+pt(.004*d,-.062,.021)],.006,7)
    if pose=="book":
        box(s,trim,pt(0,-.141,.664),(.157,.044,.216),.083,.006)
        box(s,k,pt(0,-.151,.664),(.143,.039,.2),.083)
    if pose=="staff": rod(s,trim,(.213,-.167,0),(.213,-.167,1.093),.011,9)
    if pose=="horn":
        taper(s,trim,[head+pt(0,-.068,-.021),pt(0,-.533,1.021)],.009,.036)
        taper(s,trim,[pt(0,-.492,1.016),pt(0,-.671,1.07)],.022,.105)
    if pose in ("angel","horn"):
        for d in (-1,1):
            for j in range(7):
                t=j/6
                P=pt(.11*d,.039,.659+t*.142)
                A=pt((.43-.118*t)*d,.156,.719+.44*t)
                U=pt(-.051*d,0,.06)
                rows3(s,k,P,(A-P).normalized(),U.normalized(),
                      [(0,0),((A-P).length*.39,-.042),((A-P).length,0),(.15,.061)],.034)
    if kneeling:
        s["v"]=[pt(x,y,z*.717) for x,y,z in s["v"]]
    return s

# Assembly: lanterns
# A complete meridian of separate stone courses, with three oppositely
# pointed triangular voids in the matrix instead of an applied surface map.
def light_shell(parent,name,n,levels,radius,tip,bow,seed):
    s=skin()
    step=pi/n
    H=levels[-1]-levels[0]
    def R(z):
        f=(z-levels[0])/H
        return radius+(tip-radius)*f+bow*f*(1-f)
    def F(x,z,d=0):
        r=R(z)
        return pt(x*r*sin(step),-r*cos(step)+.078*(1-x*x)-d,z)
    def ashlar(x1,x2,X1,X2,z,Z1,k,d):
        loft(s,k,[[F(a,c,q),F(b,c,q),F(b,c,-.34),F(a,c,-.34)]
                  for a,b,c,q in [(x1,x2,z,d),(X1,X2,Z1,d)]],smooth=False,caps=True)
    for j,(bottom,top) in enumerate(zip(levels,levels[1:])):
        high=top-bottom
        swap=j%2==1
        edge=.049 if n==14 else .052
        half=.43 if n==12 else .48
        # The wide end of the central light alternates from top to bottom.
        def lines(v):
            f=1-v if swap else v
            a=half*(1-.272*f)
            b=half*(.32+.385*f)
            c=half*(.029+.295*f)
            return [-1,-a,-b,-c,c,b,a,1]
        zA=bottom+edge*high
        zB=top-edge*high
        l0,l1=lines(0),lines(1)
        ashlar(-1,1,-1,1,bottom,zA,"sillar0",.005)
        ashlar(-1,1,-1,1,zB,top,"sillar2",.006)
        courses=max(5,round(high/.405))
        for u in range(courses):
            v,w=u/courses,(u+1)/courses
            lo,hi=lines(v),lines(w)
            h=zA+(zB-zA)*v
            t=zA+(zB-zA)*w
            for m in (0,2,4,6):
                a,b,c,d=lo[m],lo[m+1],hi[m],hi[m+1]
                if m in (0,6) and u%3==1:
                    g=sample(seed,.39,.63)
                    aa=a+(b-a)*g
                    cc=c+(d-c)*g
                    ashlar(a,aa,c,cc,h,t,tint("sillar",seed),sample(seed,-.02,.026))
                    a,c=aa,cc
                ashlar(a,b,c,d,h,t,tint("sillar",seed),sample(seed,-.015,.023))
        for m in (1,3,5):
            corners=[(l0[m],zA),(l0[m+1],zA),(l1[m+1],zB),(l1[m],zB)]
            cx=sum(x for x,z in corners)/4
            cz=(zA+zB)/2
            rings=[[F(cx+(x-cx)*f,cz+(z-cz)*g,d) for x,z in corners]
                   for f,g,d in [(1.035,1.014,.033),(1,1,.019),(.88,.972,-.139),(.83,.96,-.165)]]
            # Rim winding runs from the outer boundary into the embrasure.
            for k,a,b in zip(["whiting","travertine","leads"],rings,rings[1:]):
                loft(s,k,[a,b],smooth=False)
            solid(s,"lancet",rings[-1])
            if n==12:
                inner=[p+.146*Y for p in rings[-1]]
                loft(s,"shell1",[rings[-1],inner],smooth=False)
                solid(s,"frosted",inner[::-1])
                p,q,r,t=[p+Y*.034 for p in inner]
                for v in (.334,.668):
                    beam(s,"inox",p.lerp(t,v),q.lerp(r,v),.019)
            for i in (1,2):
                p,q,r,t=rings[-1]
                v=i/3
                beam(s,"blackened",p.lerp(t,v),q.lerp(r,v),.022,.016)
        # Projecting blue arrises on Mary, grey ones on Christ. Terminate
        # each projecting rib at a distinct dressed corner stone.
        panels=max(4,round(high/.43))
        for i in range(panels):
            a,b=i/panels,(i+1)/panels
            rows=[]
            for f in (a,b):
                z=bottom+f*high
                r=R(z)
                w=.184+(.108 if n==12 else 0)+.019*f
                d=(.04+.31*f**1.65)*(1.58 if n==12 else 1)
                rows.append([pol(step,r+v,z,u) for u,v in
                             [(-w,-.21),(-w,d*.69),(-.48*w,d),(w*.48,d),(w,.69*d),(w,-.21)]])
            loft(s,tint("blue" if n==14 else "shell",seed),rows,smooth=False,caps=True)
        if n==12:
            # Horizontal pins and bronze stay heads.
            for d in (-1,1):
                p=F(.5*d,top-.18,.1)
                rod(s,"inox",p+.23*Y,p-.265*Y,.061,10)
                bead(s,"gilt",p-.27*Y,.08,8)
                beam(s,"shell1",F(.42*d,top-.375),F(.29*d,top-.189,.29),.13,.142)
        if n==8 and j==0:
            p=F(0,bottom+.47,.21)
            rows3(s,"sillar4",p,X,Z,[(0,-1.064),(.53,-.31),(.52,.53),(0,.96),(-.52,.53),(-.53,-.31)],.47)
            rosette(s,"ruby",p-.012*Y,X*.67,Z,4,.754,.153,.07)
            bead(s,"leaf",p-.093*Y,.07)
        if n==14 and j==2:
            p=F(0,(bottom+top)*.5,.23)
            rows3(s,"blue2",p,X,Z,[(-.57,-1.31),(.57,-1.31),(.7,1.31),(-.7,1.31)],.48)
            lettering(s,"quartz","M",p-Y*.03,X,Z,1.38,.049)
            for sign in (1,-1):
                rosette(s,"gilt",p-Y*.03+Z*sign*.96,X,Z,6,.19,.11,.063)
    return array(s,name,parent,n,pi/n if n==12 else 0)

def lanterns(root):
    palette()
    seed=[5750]
    # Published levels 5, 7, 8 and 10 and the inside platform constrain the profile.
    jesus=[85,90.6,96.05,101.42,106.64,111.7,116.66,121.5,125.85,130.46,135,139.25,143.5]
    light_shell(root,"christ-panel-stack",12,jesus,9.16,4.42,3.68,seed)
    mary=node("mary",root,(0,MARY,0))
    levels=[110.65-2.64*i-.029*i*i for i in range(18,-1,-1)]+[113]
    light_shell(mary,"marian-panel-stack",14,levels,9.12,3.84,4.42,seed)
    # The open eight-ribbed section climbs from the roof before the lantern.
    mark=node("evangelist",root,(-EV,EV,0),-3*pi/4)
    levels=[108.18-2.485*i-.029*i*i for i in range(11,-1,-1)]+[110.75]
    light_shell(mark,"gospel-panel-stack",8,levels,4.77,2.88,2.12,seed)
    s=skin()
    for j in range(70):
        l=levels[0]-30+j*30/70
        r=4.78+.079*(1+sin(j*pi/5))
        loft(s,tint("sillar",seed),[[pol(0,t,z,x) for x,t in
            [(-.67,3.55),(-.78,r-.42),(-.47,r),(.47,r),(.78,r-.42),(.67,3.55)]]
            for z in [l,l+30/70]],smooth=False,caps=True)
    for j in range(5):
        z=levels[0]-30+6*j
        a=pi/8
        p=pol(a,3.85,z)
        u=ort(a)
        q=pol(a)
        rows3(s,"lancet",p,u,Z,[(-1.64,0),(1.64,0),(1.64,6),(-1.64,6)],.14)
        for i in range(5):
            beam(s,"leads",p+u*(i-2)*.55,p+u*(i-2)*.55+6*Z,.041)
            beam(s,"leads",p-u*1.41+i*1.2*Z,p+u*1.41+i*1.2*Z,.043)
        for side in (-1,1):
            rows3(s,tint("sillar",seed),p+q*.44,u,Z,
                  [(x*side,t) for x,t in [(0,5.1),(1.36,3.78),(1.6,3.65),(1.6,6),(0,6)][::side]],.84)
        beam(s,"shell1",p+q*.04-u*1.55,p+q*.04+u*1.55,.43,.29)
    array(s,"vertical-sandstone",mark,8)
    # Linked repeats. Each animal, book and wing set is built separately.
    for a in (-pi/4,pi/4,pi*.75):
        scale_repeat(mark,root,pol(a,EV*sqrt(2)),a)
    s=skin()
    for i in range(4):
        a=pi/4+i*pi/2
        beam(s,"joint",pol(a,8.24,84.6),pol(a,11.95,84.6),1.97,.73)
        for sign in (-1,1):
            for h in (84.39,85,86.2):
                beam(s,"inox",pol(a,8.26,h,.97*sign),pol(a,12,h,.97*sign),.082,.07)
            for j in range(24):
                r=8.25+j*.155
                rod(s,"leads",pol(a,r,84.93,.97*sign),pol(a,r,86.21,.97*sign),.025,6)
    finish(s,"four-gallery-bridges",root)
    s=skin()
    for a,r,sign in [(pi/4,8.895,1),(pi/4,11.435,-1)]:
        u,q=ort(a)*sign,pol(a)*sign
        foot=pol(a,r,85)
        # Closed bronze doors behind a portal surround. Two small threshold
        # risers take the gallery onto the sill.
        for j in (0,1):
            p=foot+q*(.164+.164*j)+Z*(.082-.043*j)
            box(s,"sillar5",p,(1.74,.335,.17-.086*j),a,.017)
        diamond=[(-.88,0),(.88,0),(.88,2.3),(0,2.88),(-.88,2.3)]
        rows3(s,"sillar4",foot+q*.146,u,Z,diamond,.55)
        poly=[(-.675,.17),(.675,.17),(.675,2.23),(0,2.675),(-.675,2.23)]
        rows3(s,"oxide-bronze",foot+q*.167,u,Z,poly,.023)
        loop(s,"golden",[foot+q*.212+x*u+z*Z for x,z in poly],.061)
        beam(s,"golden",foot+q*.19+.17*Z,foot+q*.19+2.62*Z,.038)
        for d in (-1,1):
            for j in range(3):
                box(s,"lancet",foot+q*.178+u*d*.338+Z*(.531+.672*j),(.53,.025,.588),a)
            rod(s,"gilt",foot+q*.258+u*d*.087+.97*Z,foot+q*.258+u*d*.087+1.27*Z,.027)
    array(s,"bridge-doorways",root,4)
    # Connect upper shells to the roof and close the main viewing platform.
    s=skin()
    drum(s,"slatestone",8.74,84.54,85,72)
    for z in (85.22,143.5): ring(s,"whiting",8.61 if z<100 else 4.12,z,.134,72)
    finish(s,"tower-decks",root)

# Assembly: christ
def tile_arm(s,p,w,u,v,L,seed,lower=False):
    # Two interpenetrating squares rotating in opposite directions. At 22.5°
    # their intersection is the octagon at the core. At zero it is a square
    # with 4.5 m diagonals (the horizontal arm is 4.4 m along its own axis).
    # u cross v = w. Every quadrant carries a tapered opening and ceramic fins.
    u,v=(u+v)/sqrt(2),(v-u)/sqrt(2)
    ap=2.25/sqrt(2)
    end=[]
    for j in range(4):
        a=j*pi/2
        n=cos(a)*u+sin(a)*v
        b=-sin(a)*u+cos(a)*v
        def point(x,t,d=0):
            k=(1-t)*pi/8
            r0=ap/cos(k)
            r1=ap/cos(pi/4-k)/sqrt(2)
            bevel=0 if lower else .53*(1-abs(x))*t**3
            return p+w*(L*t-bevel)+n*(r0+(r1-r0)*abs(x)+d)+b*(x*r1)
        def edge(t):
            return .016+.72*t**1.19
        end.extend([point(-1,1),point(0,1)])
        # A mosaic of small enamel triangles on the twisting sides. The
        # windows are supported by inset dark gaskets and fine metal mullions.
        steps=23 if lower else 16
        for sign in (-1,1):
            for i in range(steps):
                lo=i/steps
                hi=(i+1)/steps
                for bay in range(5):
                    layers=[]
                    for t in [lo,hi]:
                        side=[]
                        for e in (bay/5,(bay+1)/5):
                            f=edge(t)+(1-edge(t))*e
                            side.append(point(sign*f,t,0))
                        layers.append(side)
                    A,B=layers[0]
                    D,C=layers[1]
                    k="mosaic" if sample(seed)<.86 else "dove"
                    solid(s,k,[A,B,D][::sign])
                    solid(s,"mosaic" if sample(seed)<.94 else "dove",[B,C,D][::sign])
                if i<steps-1:
                    # Alternate glazing triangles in the two halves of the V.
                    x0=sign*edge(lo)
                    x1=sign*edge(hi)
                    P=point(0,lo,-.041)
                    Q=point(x0,lo,-.041)
                    R=point(x1,hi,-.041)
                    S=point(0,hi,-.041)
                    solid(s,"cross-light",[P,Q,R,S][::sign])
                    solid(s,"blackened",[Q,point(x0,lo,.01),point(x1,hi,.01),R][::sign])
                    if i%4==2:
                        beam(s,"leads",S,R,.033,.04)
                        if lower:
                            beam(s,"inox",point(0,max(0,hi-4/steps),-.036),R,.018)
                else:
                    solid(s,"mosaic",[point(0,lo),point(sign*edge(lo),lo),
                                      point(sign*edge(hi),hi),point(0,hi)][::sign])
            tube(s,"inox",[point(sign*edge(t),t,.01) for t in circle(0,1-1/steps,steps-1)],.019,7)
            for i in range(4):
                for k in range(i+1):
                    t=.92-i*.027
                    x=sign*(.818+k*.038)
                    if x*sign<.996:
                        rosette(s,"leads",point(x,t,.005),b,w,3,.018,.011,.004)
        tube(s,"leads",[point(0,t,-.025) for t in circle(0,1-1/steps,steps-1)],.021,8)
        for t in (0,1-1/steps):
            beam(s,"inox",point(-edge(t),t),point(edge(t),t),.037,.038)
        pillar=point(-1,.916)
        pod=pillar+n*.087-b*.087
        rod(s,"inox",pillar,pod,.072)
        bead(s,"lit",pod,.057)
    for j in range(len(end)):
        a,b,c=end[j-1],end[j],p+w*L
        for i in range(11):
            f=i/11
            g=(i+1)/11
            for k in range(11-i):
                d=c+(a-c)*f+(b-c)*(k/11)
                e=c+(a-c)*g+(b-c)*(k/11)
                h=c+(a-c)*f+(b-c)*((k+1)/11)
                solid(s,"mosaic" if sample(seed)>.14 else "dove",[d,e,h])
                if k!=10-i:
                    solid(s,"mosaic" if sample(seed)>.18 else "dove",[h,e,e+(b-c)/11])

def christ(root):
    palette()
    s=skin()
    mid=165.255
    ctr=mid*Z
    # Close the four cross arms and the two vertical members against the
    # twenty-four bevels and eight ashlar facets of a truncated centre.
    axes=[X,Y,Z]
    half=[2.35,2.35,2.345]
    r=2.25/sqrt(2)/cos(pi/8)
    h=r/sqrt(2)
    for j in range(3):
        i=(j+1)%3
        l=(j+2)%3
        for p in (-1,1):
            for q in (-1,1):
                u,v,w=axes[j]*p,axes[i]*q,axes[l]
                for d in (-1,1):
                    pts=[ctr+u*x+v*y+w*z for x,y,z in ((half[j],r,0),(r,half[i],0),
                                                         (h,half[i],d*h),(half[j],h,d*h))]
                    solid(s,"mosaic",pts[::p*q*d])
    for a in (-1,1):
        for b in (-1,1):
            for c in (-1,1):
                pts=[ctr+pt(a*x,b*y,c*z) for x,y,z in
                     [(2.35,h,h),(h,2.35,h),(h,h,2.345)]]
                solid(s,"mosaic",pts[::a*b*c])
    finish(s,"cross-core",root)
    s=skin()
    tile_arm(s,ctr-2.345*Z,-Z,X,-Y,7.41,[263],True)
    finish(s,"cross-lower",root)
    s=skin()
    tile_arm(s,ctr+2.345*Z,Z,X,Y,4.9,[381])
    finish(s,"cross-upper",root)
    s=skin()
    tile_arm(s,ctr-2.35*Y,-Y,X,Z,4.4,[132])
    array(s,"horizontal-cross-arm",root,4)
    s=skin()
    seed=[2127]
    for i in range(12):
        a=tau*i/12
        for j in range(31):
            rows=[]
            for p in [j/31,(j+1)/31]:
                z=143.5+p*12.42
                r=4.34-2.307*p**1.46
                rows.append([pol(a+d,r+q,z) for d,q in
                             [(-pi/12,0),(0,-.097),(pi/12,0),(pi/12,-.47),(-pi/12,-.47)]])
            loft(s,tint("sillar",seed),rows,smooth=False,caps=True)
        jewel_box(s,["ALTISSIMUS","SANCTUS","DOMINUS"][i%3],"joint",4.534,2.65,145.3,155.53,a,.55,"mosaic")
        box(s,"joint",pol(a,4.135,144.313),(.426,.338,1.426),a,.018)
        for j,k in enumerate(["S","U","L","O","S","U","T"]):
            lettering(s,"whiting",k,pol(a,4.32,143.71+j*.204),ort(a),Z,.14)
        box(s,"joint",pol(a,2.429,155.534),(1.41,.528,.276),a,.019)
        lettering(s,"whiting","AMEN" if i%2==0 else "AL-LELUIA",pol(a,2.711,155.534),
                  ort(a),Z,.187,.063)
        for d in (-1,1):
            for j in range(19):
                z=144.32+.52*j
                r=4.34-2.307*((z-143.5)/12.42)**1.46
                b=a+pi/12
                for idx,k in enumerate(["green","claret","mosaic","gilt"]):
                    p=pol(b,r-.141,z+idx*.112)
                    q=pol(b,r-.087,z+idx*.112+.45,d*(r*.165))
                    beam(s,k,p,q,.121,.126)
    finish(s,"lauds",root)

# Assembly: morning
def morning(root):
    palette()
    P=Y*MARY
    seed=[151]
    crown=node("regina",root,P)
    s=skin()
    points,triangles=ico()
    center=Z*134.25
    for i,v in enumerate(points):
        tip=center+3.75*v
        # The glass star is supported on the lower facets, leaving the
        # bottom point visible between the three supporting arms.
        for tri in triangles:
            if i not in tri: continue
            a=tri.index(i)
            j=tri[(a+1)%3]
            k=tri[(a+2)%3]
            p=center+(v+points[j]+points[k]).normalized()*1.185
            q=center+(v+points[k]+points[next(h for h in range(12)
                   if h!=j and points[h].dot(v)>.44 and points[h].dot(points[k])>.44 and h not in (i,k))]).normalized()*1.185
            solid(s,"opal" if (i+j)%2 else "frosted",[p,q,tip])
            rod(s,"leads",p,tip-v*.051,.046,7)
            if i<k: rod(s,"leads",p,q,.052,8)
            a=p.lerp(tip,.099)
            b=q.lerp(tip,.099)
            rod(s,"inox",a,b,.011,6)
            bead(s,"blackened",a,.048,8)
    finish(s,"twelve-point-star",crown)
    s=skin()
    # Sculpted prongs. Blue & white ceramic fragments and vertical glazing.
    for j in range(3):
        a=j*tau/3+pi*.66
        taper(s,"cloud",[pol(a,r,z) for r,z in [(0,126),(.38,129),(.68,131),(.95,133.8)]],.48,.143,12)
        p=pol(a,.955,133.78)
        rod(s,"inox",p,p-pol(a,.49),.096)
    for i in range(12):
        a=tau*i/12
        board=[]
        for j in range(43):
            v=j/42
            z=116.2+12.15*v
            r=.654*sqrt(1+((v-1.05)*3.817)**2)
            board.append([pol(a+tau/12*(b/5-.5),r,z) for b in range(6)])
        for j in range(42):
            for b in range(5):
                for side in range(2):
                    k="mosaic"
                    if sample(seed)>j/59+.085:
                        k="azur" if sample(seed)<.39 else "cloud"
                    if sample(seed)<.032: k="leaf"
                    A,B=board[j][b:b+2]
                    D,C=board[j+1][b:b+2]
                    solid(s,k,[A,B,C] if side else [C,D,A])
        U=ort(a)
        V=(Z-.198*pol(a)).normalized()
        p=pol(a,2.824,116.22)
        rows3(s,"lancet",p,U,V,[(0,0),(.484,1.146),(0,6.23),(-.484,1.146)],.16)
        loop(s,"inox",[p+U*x+V*z for x,z in [(0,0),(.484,1.146),(0,6.23),(-.484,1.146)]],.042)
    finish(s,"trident-mosaic-shaft",crown)
    s=skin()
    for j in range(7):
        r=3.74-.031*j
        turn(s,tint("sillar",seed),[(r,113+j*.29),(r-.02,113.29+j*.29)],96,smooth=False)
    for j in range(12):
        a=tau*j/12
        p=pol(a,3.484,115)
        u=ort(a)
        v=Z-.124*pol(a)
        for sign in (-1,1):
            beam(s,"sillar5",p+sign*u*.84,p+v*3.84,.317,.46)
            beam(s,"sillar1",p+sign*u*.84+v*1.68,p-.17*sign*u,.30,.36)
            rows3(s,"sillar3",p+pol(a,.07),u,v,
                  [(0,0),(.79*sign,0),(sign*.45,1.49),(0,2.14)][::sign],.55)
        diamond=[p+u*x+v*h for x,h in [(0,1),(.228,1.76),(0,2.84),(-.228,1.76)]]
        solid(s,"lancet",[q+pol(a,.114) for q in diamond])
        loop(s,"travertine",[q+pol(a,.164) for q in diamond],.078)
        pt1=p+3.79*v
        pt2=p+5.04*v
        rod(s,"blackened",pt1,pt2,.062)
        bead(s,"gilt",p+4.46*v,.17)
        for k in range(2):
            axis=u if not k else pol(a)
            for m in range(8):
                b=tau*m/8
                tip=pt2+(.643 if m%2 else .812)*(sin(b)*axis+cos(b)*Z)
                left=pt2+.168*(sin(b-.49)*axis+cos(b-.49)*Z)
                right=pt2+.168*(sin(b+.49)*axis+cos(b+.49)*Z)
                tube(s,"blackened",[left,tip,right],.036,6)
        bead(s,"oxide-bronze",pt2,.14)
    finish(s,"twelve-iron-stars",crown)

# Assembly: tetramorph
def pierced(s):
    # Put two opposite faces of an icosahedron normal to the viewing axis.
    poles,tris=ico()
    a,b,c=[poles[j] for j in tris[0]]
    n=(a+b+c).normalized()
    u=(b-a).normalized()
    v=n.cross(u)
    h=123.82
    size=2.72
    pp=[pt(-p.dot(u),-p.dot(n),-p.dot(v))*size+Z*h for p in poles]
    seed=[153]
    for i,j,k in tris:
        p,q,r=pp[i],pp[j],pp[k]
        center=(p+q+r)/3
        normal=(center-Z*h).normalized()
        points=[]
        inner=[]
        for o,t in ((p,q),(q,r),(r,p)):
            for g in range(16):
                P=o.lerp(t,g/16)
                points.append(P)
                inner.append(center+(P-center).normalized()*.589)
        if abs(normal.y)>.999:
            loft(s,"gilt",[points,inner],smooth=False)
            loop(s,"leaf",inner,.05)
        else:
            for g in range(48):
                foil="leaf" if sample(seed)<.57 else "yellow"
                solid(s,"golden",[points[g-1],points[g],inner[g],inner[g-1]])
                solid(s,foil,[inner[g-1],inner[g],center])
        for a,b in [(i,j),(j,k),(k,i)]:
            if a<b: rod(s,"gilt",pp[a],pp[b],.049,6)
    y=abs((pp[tris[0][0]]).y)
    loft(s,"leads",[[pt(.59*sin(a),d,.59*cos(a)+h)
                     for a in [tau*i/48 for i in range(48)]] for d in (y,-y)])
    for j in range(8):
        a=j*pi/4
        for u in (-1,1):
            outline=[pol(a,1,118.66),pol(a,2.1,122.46),pol(a+u*.317,1.69,121.52)]
            solid(s,"whiting" if u>0 else "cloud",outline[::-u])
            loop(s,"inox" if u<0 else "obsidian",outline,.046,6)
    drum(s,"shell0",.85,125.34,127,32)

def seraph(s):
    # Two tapered ruled surfaces. The flare, saddle and serrated feather
    # edges are visible in silhouette even when viewed from the apse.
    for d in (-1,1):
        for i in range(10):
            def wing(t,u):
                f=(i+u)/10
                x=.46+2.04*f+(2.63+.95*f)*t-.973*f*t*t+.62*f*sin(t*pi)
                y=.17+f*.09+(.53*f-.23)*sin(pi*t)+(.49-1.91*f)*t
                z=126+(9-.022*i)*min(1,max(0,t+sin(t*pi)*f*.052+(.205-t*.643)*f))
                z=max(126,z+.226*u*t-.168*u*(1-t))
                return pt(d*x,y,z)
            rows=[]
            for j in range(16):
                t=j/15
                p=wing(t,0)
                q=wing(t,1)
                b=.146*(1-t)+.031
                rows.append([p-b*Y,(p+q)/2-1.3*b*Y,q-b*Y,q+b*Y,p+b*Y][::d])
            loft(s,"whiting" if i%2 else "mosaic",rows,smooth=False,caps=True)
        for j in range(3):
            taper(s,"whiting",[pt(d*.58,.02+j*.05,127),pt(d*(1.3+j*.45),-.023,128.72),
                  pt(d*(2.28+.5*j),0,130.83+j*.12)],.36,.022)
    for d in (-1,1):
        p=pt(0,-1.365,126.28)
        # Curved open leaves and tapered page edges.
        for j in range(7):
            y=.213-j*.041
            rows=[]
            for x in circle(0,1,15):
                r=.631*x*x+.082*sin(x*pi)
                rows.append([p+pt(d*x*(1.573+.686*m),r+y+.15*m+b,
                         3.83*m-.879*x+.204*sin(x*pi)+.092*(1-abs(y))) for m,b in
                         [(0,-.038),(0,.038),(1,.038),(1,-.038)]][::d])
            loft(s,"granite" if not j%2 else "whiting",rows,smooth=False,caps=True)
    rod(s,"whiting",(0,-1.394,126.25),(0,-1.251,130.3),.134,12)

def tetramorph(root):
    palette()
    m=node("winged",root,(-EV,EV,0),-pi*.75)
    s=skin()
    for i in range(8):
        a=pi*i/4
        for j in range(22):
            rows=[]
            for d in [j/22,(j+1)/22]:
                z=110.75+11*d
                r=2.844-2.9*d+1.253*d*d
                rows.append([pol(a,r+q,z,x*r) for x,q in
                       [(-.415,-.122),(0,.018),(.415,-.122),(.415,-.4),(-.415,-.4)]])
            loft(s,"shell"+str((j+i)%5),rows,smooth=False,caps=True)
        u=ort(a)
        p=pol(a,2.927,110.75)
        v=Z-.23*pol(a)
        outline=[p-.429*u,p+.43*u,p+v*2.05]
        solid(s,"lancet",outline)
        loop(s,"whiting",outline,.068)
        jewel_box(s,"AMEN" if i%2 else "ALLELUIA","ragstone",2.58,1.76,113.1,119.76,a,.54,"mosaic")
        for j in range(14):
            b=a+pi/8
            r=2.461-j*.076
            for d in (-1,1):
                z=113.46+j*.508
                for n,k in enumerate(["oxide-bronze","whiting","azur"]):
                    beam(s,k,pol(b,r,z+n*.147),pol(b,r-.027,z+n*.147+.302,(.311+.024*(13-j))*d),.132,.128)
    finish(s,"gospel-tambours",m)
    s=skin()
    pierced(s)
    finish(s,"open-icosahedron",m)
    s=skin()
    seraph(s)
    finish(s,"hyperboloid-wings-and-book",m)
    for a in (-pi/4,pi/4,pi*.75):
        scale_repeat(m,root,pol(a,EV*sqrt(2)),a)
    for a,code in [(-pi*.75,"MC"),(-pi/4,"MT"),(pi/4,"JN"),(pi*.75,"LC")]:
        s=skin()
        for i,c in enumerate(code):
            d=-1+2*i
            # The lettering follows the curvature of the marble surface.
            def glyph_point(x,z):
                f=.516+.091*(x-3)*d
                h=.518+.044*(z-4.5)
                return pt(d*f*(1.573+.686*h),-1.454+.631*f*f+.082*sin(f*pi)+.15*h,
                          126.369+3.83*h-.879*f+.204*sin(f*pi))
            for path in LETTER[c].split():
                pts=[]
                for j in range(2,len(path),2):
                    x0,y0,x1,y1=[int(t) for t in path[j-2:j+2]]
                    for t in range(5):
                        pts.append(glyph_point(x0+(x1-x0)*t/5,y0+(y1-y0)*t/5))
                if pts:
                    pts.append(glyph_point(x1,y1))
                    tube(s,"claret",pts,.139,9)
                    bead(s,"claret",pts[0],.139)
                    bead(s,"claret",pts[-1],.139)
        finish(s,"gospel-"+code,root,pol(a,EV*sqrt(2)),a)

# Assembly: likenesses
# Interpretive marble carving, not a scan of Medina-Campeny's sculptures.
def carving(s,table,k="whiting",n=40,rough=0):
    rows=[]
    for z,y,w,d in table:
        rows.append([pt(w*sin(a)*(1+rough*sin(a*7+z)),y-d*cos(a)*(1+rough*sin(a*12-z)),z)
                     for a in [tau*j/n for j in range(n)]])
    loft(s,k,rows,smooth=True,caps=True)

def eyes(s,w,y,z,r,angle=0):
    for d in (-1,1):
        p=pt(d*w,y,z)
        u=pt(d*cos(angle),sin(angle),.095)
        v=pt(d*sin(angle),-cos(angle),0)
        for sign in (-1,1):
            tube(s,"shell4" if sign<0 else "whiting",
                 [p+u*(t*r*1.24)+Z*(sign*(1-t*t)*.427*r)+v*(1-t*t)*r*.212
                  for t in circle(-1,1,16)],.112*r,8)
        oval(s,"granite",p+v*.08*r,(r*.67,r*.51,r*.43),20,10)
        bead(s,"shell4",p+v*r*.56,r*.22)
        taper(s,"whiting",[p+Z*r*.54+u*(r*t)-v*.08*r for t in [-1.6,-.6,.4,1.72]],.63*r,.28*r,12)

def ox(s):
    carving(s,[(127,.237,.57,.635),(128.4,.178,1.2,.985),(129.6,.022,1.35,1.35),
               (130.21,-.438,1.03,1.59),(131.1,-.69,1.05,1.35),
               (131.54,-.396,1.12,1.2),(132.15,-.328,.984,1.049),(132.3,-.14,.48,.62)],rough=.021)
    carving(s,[(129.99,-1.65,.33,.32),(130.18,-1.68,.685,.614),(130.78,-1.747,.798,.69),
               (131.01,-1.56,.66,.688),(131.33,-.8,.4,.66)],rough=.018)
    for d in (-1,1):
        path=curve([pt(d*x,y,z) for x,y,z in [(.66,-.29,131.75),(1.62,-.235,131.86),
                    (2.29,.072,132.21),(2.608,.237,132.841),(2.571,.145,133.782)]])
        taper(s,"mosaic",path,.302,.015,18)
        blade=[]
        for j in range(13):
            t=j/12
            shell=.06+.23*sin(t*pi)
            p=pt(d*(.875+1.21*t),.29*t-.15,130.9+.457*t**1.87)
            blade.append([p+pt(.04*d,-.475*shell,-shell),p-pt(0,shell*.061,0),
                          p+pt(0,-.641*shell,shell),p+Y*shell*.53][::-d])
        loft(s,"whiting",blade,smooth=True,caps=True)
        oval(s,"granite",(d*.493,-2.25,130.768),(.133,.089,.084))
        tube(s,"whiting",curve([(d*.732,-1.395,130.832),(d*.568,-1.997,131.042),
                                 (d*.441,-2.29,130.863)]),.093,9)
    eyes(s,.826,-1.34,131.578,.155,.629)
    tube(s,"shell4",[(.62*sin(a),-1.603-.679*cos(a),130.402-.051*cos(a)) for a in circle(-1.48,1.48,21)],.033)

def eagle(s):
    carving(s,[(126.7,.205,.532,.531),(128.92,.066,1.26,1.11),(129.9,-.112,1.02,1.008),
               (130.41,-.29,.871,1.106),(131.23,-.567,.892,1.25),(131.684,-.522,.754,1.2),
               (131.99,-.447,.527,.828),(132.128,-.285,.21,.273)],rough=.021)
    rows=[]
    for y,z,w,h in [(-1.098,131.061,.489,.512),(-1.692,131.067,.512,.49),(-2.118,131,.399,.466),
                    (-2.572,130.863,.226,.335),(-2.829,130.588,.12,.286),(-2.803,130.193,.018,.045)]:
        rows.append([pt(w*sin(t),y,z-h*cos(t)) for t in [tau*i/22 for i in range(22)]])
    loft(s,"mosaic",rows,smooth=True,caps=True)
    for d in (-1,1):
        for j in range(13):
            a=.65+j*.18
            taper(s,"whiting",[pol(d*a,.756,131)-Y*.464,pol(d*a,1.016,130.05)-Y*.151,
                              pol(d*a,1.29,128.9+.508*cos(j*2.412))],.238,.03,10)
        tube(s,"granite",[(d*.53,-1.632,130.87),(d*.337,-2.276,130.837),(d*.131,-2.69,130.659)],.043)
        oval(s,"granite",(d*.395,-2.103,131.251),(.08,.144,.087))
    eyes(s,.694,-1.198,131.336,.171,1)

def lion(s):
    carving(s,[(127,0,.738,.745),(128.13,.081,1.286,1.289),(130.34,.031,1.377,1.451),
               (131,-.276,1.382,1.433),(131.84,-.129,1.342,1.257),
               (132.433,.151,.963,1.014),(132.619,.058,.267,.3)],rough=.021)
    for j in range(32):
        a=j*tau/32
        for i in range(3):
            b=a+.12*i
            r=1.434
            if abs(cos(b*.5))>.914: continue
            pts=[pol(b-.181,1.092,132.3-i*.963),pol(b,1.535,132.17-i*1.032),
                 pol(b+.079,1.493,131.593-i*1.137),pol(b+.279,r+.257,131.021-i*1.098+.212*sin(b*3))]
            tube(s,"whiting" if j%2 else "shell2",curve(pts,5),[.299-.286*(k/15)**3 for k in range(16)],10)
    for d in (-1,1):
        oval(s,"whiting",(d*1.327,-.289,131.998),(.41,.28,.44))
        oval(s,"granite",(d*1.383,-.511,132.051),(.22,.084,.247))
        oval(s,"whiting",(d*.326,-1.71,130.755),(.489,.5,.371),24,12,.019)
        for j in range(3):
            tube(s,"whiting",curve([pt(d*(x+.125*j),y,z) for x,y,z in
                 [(.612,-1.605,131.343),(.901,-1.466,131.196),(1.113,-1.12,130.812)]]),.113)
    eyes(s,.553,-1.57,131.538,.185,.45)
    carving(s,[(130.76,-2.011,.06,.151),(131.06,-1.958,.485,.356),
               (131.171,-1.791,.391,.329),(131.541,-1.523,.276,.193)],"shell1")
    oval(s,"shell2",(0,-1.638,130.314),(.674,.474,.317))
    tube(s,"shell4",[(sin(a)*.592,-1.665-.442*cos(a),130.526-.076*cos(2*a)) for a in circle(-1.34,1.34,18)],.027)

def angel(s):
    carving(s,[(127.1,0,.796,.664),(128.8,.057,1.53,.899),(129.483,0,1.307,.628),
               (129.918,.051,.585,.618),(130.24,.02,.701,.737),(130.42,-.196,.796,.921),
               (131.187,-.119,.956,1.042),(131.75,-.07,.968,1.05),(132.039,0,.907,.98),
               (132.372,0,.662,.694),(132.493,0,.216,.192)])
    for j in range(35):
        a=j*tau/35
        w=.426+.518*(1-cos(a))
        taper(s,"shell2",curve([pol(a-.481,.36,132.32),pol(a,1,132.03),
                  pol(a+.321,1.101,132.07-.74*w),pol(a+.261,1.076,132.334-1.57*w)],6),.245,.025,12)
        if cos(a)<.47:
            taper(s,"whiting",curve([pol(a,1.002,132.032),pol(a,1.04,130.63),
                                     pol(a-.181,1.382,129.335-.223*sin(6*a))],6),.266,.032)
    for d in (-1,1): oval(s,"whiting",(d*.89,-.218,131.172),(.165,.297,.357))
    eyes(s,.377,-1.083,131.472,.164,.243)
    carving(s,[(130.898,-1.16,.111,.131),(131.01,-1.223,.202,.185),(131.614,-1.076,.087,.121)])
    for d in (-1,1):
        taper(s,"shell2",[(d*.013,-1.153,130.684),(d*.128,-1.133,130.679),(d*.307,-1.03,130.685)],.071,.017)
    oval(s,"whiting",(0,-1.107,130.55),(.246,.073,.076))

def likenesses(root):
    palette()
    for a,kind in [(-pi*.75,"lion"),(-pi/4,"angel"),(pi/4,"eagle"),(pi*.75,"ox")]:
        s=skin()
        if kind=="lion": lion(s)
        if kind=="angel": angel(s)
        if kind=="ox": ox(s)
        if kind=="eagle": eagle(s)
        finish(s,"thassos-"+kind,root,pol(a,EV*sqrt(2)),a)

# Assembly: apostles
def campanile_foot(parent,west,outer,seed):
    s=skin()
    tone="honey" if west else "old"
    k="joint" if west else "joint-old"
    base,top,shoulder=bell_floors(west,outer)
    # Shaped quarries. Keep shallow recesses for the tiny upper lancets.
    def block(a,b,z1,z2,d,h,key):
        loft(s,key,[[ab(a,z,d,west),ab(b,z,d,west),ab(b,z,h,west),ab(a,z,h,west)] for z in [z1,z2]],
             smooth=False,caps=True)
    for j in range(48):
        a=tau*j/48
        b=a+tau/48
        for z1,z2 in [(0,5.2),(5.2,18),(18,27),(27,31),(31,35),(35,base)]:
            block(a,b,z1,z2,-.186,-.747,k)
    for j in range(4):
        a=tau*j/4
        for n in range(2):
            b=a+n*pi/4
            count=ceil(base/.354)
            for l in range(count):
                z=base*l/count
                hi=base*(l+1)/count
                nstones=4 if l%4 else 5
                cuts=[b+(i+sample(seed,-.23,.23))*pi/(4*nstones) for i in range(1,nstones)]
                for j1,j2 in zip([b]+cuts,cuts+[b+pi/4]):
                    v=abs((j1+j2)*.5-a-pi/4)
                    w=0
                    if .43*base<z<.75*base and v<.16: w=-.11
                    if base-5.5<z<base-1.09 and v<.21: w=-.108
                    block(j1+.0012,j2-.0012,z+.008,hi-.008,sample(seed,-.031,.044)+w,-.253,tint(tone,seed))
        # Gothic lancet frames in the chamfers on either side of the statue.
        u=ort(a+pi/4)
        q=pol(a+pi/4)
        for side in (-1,1):
            for idx,(width,ht,z) in enumerate([(.332,3.5,base-5.48),(.515,8.03,base-19.33)]):
                P=ab(a+pi/4,z,.14 if west else .09,west)+side*width*.806*u
                pts=[P-u*width*.769,P-u*width*.769+Z*ht*.818,P-u*width*.503+Z*ht*.954,P+Z*ht,
                     P+u*width*.503+Z*ht*.954,P+u*width*.769+Z*ht*.818,P+u*width*.769]
                solid(s,"cavity",pts[::-1])
                pipe(s,tone+"4",pts,.096+idx*.032,9)
                pipe(s,tone+"3",[v+q*.034 for v in pts[1:6]],.08)
                for v in pts[1:-1]: bead(s,tone+"0",v,.113,8)
                if idx:
                    p=P+Z*ht
                    peak=p+Z*1.211
                    for n in range(4):
                        bead(s,tone+"0",peak-Z*n*.225,.091+.032*n)
                    for l in range(14):
                        beam(s,"blackened",P+.18*l*Z,P+.18*l*Z+u*width,.023)
    finish(s,"apostle-masonry",parent)
    s=skin()
    # A ring of open rounded stone lancets, below the spiral Sanctus.
    ribs=14 if west else 12
    for j in range(ribs):
        a=tau*j/ribs
        for i in range(24):
            z=base+(top-base)*i/24
            hi=z+(top-base)/24
            f=(i+.5)/24
            w=.118 if west else .139
            if f<.175: w+=.027
            if f>.861:
                w+=((f-.861)/.12)**3*(pi/ribs-w)
            w=min(pi/ribs,w)
            block(a-w,a+w,z,hi,sample(seed,-.018,.041),-1.161,tint(tone,seed))
            if i==20:
                for b in (-1,1):
                    bead(s,"sillar1" if west else "honey4",ab(a+b*w,z,.007,west),.156)
        b=a+pi/ribs
        u=ort(b)
        P=ab(b,top-.716,.073,west)
        for k in range(12):
            c=tau*k/24
            d=c+pi/12
            loft(s,tint(tone,seed),[[P+u*r*cos(t)+Z*r*sin(t)+pol(b,q) for r,q in
               [(.449,.179),(.699,.126),(.699,-.871),(.449,-.871)]] for t in (c,d)],smooth=False,caps=True)
        for l in range(11):
            z=top+(shoulder-top)*l/11
            hi=top+(shoulder-top)*(l+1)/11
            for m in range(3):
                d=tau/ribs/3
                t=a-pi/ribs+m*d
                block(t,t+d,z,hi,sample(seed,.005,.099) if l not in (0,4,10) else .114,-.757,tint(tone,seed))
    # One helical band, three inscriptions on each of three turns.
    cols=["yellow","ruby","orange"] if west else ["shell0","honey2","shell1"]
    for i in range(9):
        for j,c in enumerate("SANCTUS"):
            a=(i-4)*tau/3+.148*(j-3)+.407*((i//3)-1)
            z=shoulder-.645-(i*7+j)*.0328
            p=ab(a,z,.175,west)
            lettering(s,"joint-old",c,p,ort(a),Z,.577,.127,.8)
            lettering(s,cols[i//3],c,p+pol(a,.069),ort(a),Z,.577,.072,.8)
    finish(s,"rounded-belfry",parent)

def bell_ribs(parent,west,outer,H,seed):
    N=14 if west else 12
    shelf=H-23.18
    low=bell_floors(west,outer)[2]
    def rib(a,z,t,offset):
        f=(z-low)/(shelf-low)
        r=3.786+.013*(1-f)-1.466*f**1.89
        return pt((r+offset)*sin(a)+t*cos(a),-((r+offset)*cos(a)-t*sin(a))*(1.113 if west else 1),z)
    s=skin()
    tone="honey" if west else "old"
    for j in range(66):
        r=sample(seed,-.038,.051)
        rows=[]
        for t in [j/66,(j+1)/66]:
            w=(.409 if west else .451)-.119*t
            z=low+(shelf-low)*t
            rows.append([rib(0,z,x*w,q) for x,q in [(-.77,-.92),(-1,-.14),(-.86,.01+r),
                           (-.29,r),(.78,.031+r),(1,-.15),(.81,-.928)]])
        loft(s,tint(tone,seed),rows,smooth=False,caps=True)
    n=25 if west else 27
    for j in range(n):
        t=(j+1)/(n+1)
        z=low+(shelf-low)*t
        a=tau/N
        # Inclined abat-sons. The two halves meet in a raised central chevron.
        rows=[]
        for m in range(5):
            x=a*(.118+.764*m/4)
            v=(1-abs(m-2)/2)*.105
            rows.append([rib(x,z+v+h,0,d) for d,h in [(-.943,.428),(-.94,.625),(-.106,.125),
                          (-.083,-.03),(-.176,-.079)]])
        loft(s,tint(tone,seed),rows,smooth=False,caps=True)
    array(s,"passion-rib" if west else "nativity-rib",parent,N)
    s=skin()
    drum(s,"joint",.434,0,shelf,32)
    # Treads wrap a narrow helical core. A restrained internal value keeps
    # depth readable through the long sound slots.
    count=ceil(shelf/.185)
    for j in range(count):
        z=j*shelf/count
        t=max(0,(z-low)/(shelf-low))
        a=j*tau/25
        b=(j+1.08)*tau/25
        r=2.447-1.41*t**1.89
        prism(s,"weathering",[(v*sin(d),-v*cos(d)) for v,d in [(.36,a),(r,a),(r,b),(.36,b)]],
              z,z+.169)
    for h in (low-8,low-1.4):
        ring(s,"joint-old",2.79,h,.094,64)
    for j in range(9):
        a=tau*j/9
        r=2.777
        rod(s,"joint-old",pol(a,r,low-8),pol(a,r,low-1.4),.048)
    drum(s,"joint-old",2.399,shelf-.13,shelf+.263,48)
    finish(s,"helical-stair",parent)

def apostles(root):
    palette()
    seed=[272]
    items={}
    for j,west,outer,a,p,H,name,c in bells():
        key=(west,outer)
        if key not in items:
            b=node("bell-tower",root,p,a)
            items[key]=b
            campanile_foot(b,west,outer,seed)
            bell_ribs(b,west,outer,H,seed)
        else: scale_repeat(items[key],root,p,a)

# Assembly: mitres
# Local Z at the high point of each mitre. Jewel colours change on the
# later façade but the main iconography repeats on the eight belfries.
def crozier(s,west):
    a1="rose" if west else "yellow"
    a2="claret" if west else "ruby"
    # Scalloped mosaic cusps at the crown of each sound slot.
    for j in range(8):
        a=tau*j/8
        u=ort(a)
        q=pol(a)
        r=2.397
        p=q*r-Z*23.28
        rosette(s,"rose" if west else "honey3",p,u,Z,5,.748,.466,.231)
        rosette(s,"yellow",p+q*.186,u,Z,8,.391,.218,.127)
        bead(s,"quartz",p+q*.282,.142,8)
        for i in range(22):
            r1=2.313-i*.047
            z=-23.18+i*.374
            for sign in (-1,1):
                for l,k in enumerate(("joint","sillar1","ragstone")):
                    y=z+l*.112
                    beam(s,k,pol(a+pi/8,r1,y),pol(a+pi/8,r1-.065,y+.235,sign*(r1*.356)),.156,.159)
        jewel_box(s,"HOSANNA" if j%2==1 else "EXCELSIS","joint",2.594,1.728,-22.4,-15.611,a,.46,"mosaic")
        if j%2==0:
            rosette(s,"mosaic",pol(a,1.716,-15.208),u,Z,8,.421,.272,.154)
    turn(s,"joint",[(2.304,-23.21),(1.559,-18.57),(1.35,-14.71)],32)
    # Diamond glazing and coloured leaded tesserae on the flared stem.
    for z1,z2,r1,r2,scheme in [(-15.36,-10.02,1.375,.886,
                             [a2,"mosaic","obsidian","mosaic"]),
                             (-7.49,-4.395,.853,.577,
                             [a1,"mosaic",a1,"whiting"])]:
        for j in range(6):
            a=tau*j/6
            b=tau*(j+1)/6
            r=(r1+r2)*.5
            for i in range(2):
                p=(z2-z1)/2
                rlo=r1+(r2-r1)*i*.5
                rhi=rlo+(r2-r1)*.5
                z=z1+i*p
                pts=[pol(a,rlo,z),pol(b,rlo,z),pol(b,rhi,z+p),pol(a,rhi,z+p)]
                mid=pol((a+b)/2,(rlo+rhi)*.52,z+.5*p)
                for l in range(4):
                    k=scheme[(j+2*i+l)%4]
                    solid(s,k,[pts[l-1],pts[l],mid])
                    rod(s,"gilt",pts[l],mid,.019,5)
                rod(s,"golden",pts[0],pts[3],.024,5)
                for t in circle(.01,.908,6):
                    bead(s,"obsidian",pts[0].lerp(pts[3],t),.085,8)
    # The bishop's ring is open through the front face, with a crook on one side.
    for j in range(32):
        a=tau*j/32
        b=tau*(j+1)/32
        layers=[]
        for t in (a,b):
            r=1.494-.357*abs(sin(2*t))
            layers.append([pt(x*sin(t),y,-8.78-x*cos(t)) for x,y in
                        [(.417,-1.064),(r,-.352),(r*.953,.384),(.417,1.057)]])
        loft(s,a1 if j%4 else "gilt",layers,closed=False,smooth=False)
    loft(s,"leads",[[pt(.417*sin(a),y,-8.78-.417*cos(a)) for a in [tau*j/36 for j in range(36)]]
                    for y in [1.056,-1.062]])
    for sign in (-1,1):
        ring_points=[pt(.449*sin(a),sign*1.052,-8.78-.449*cos(a)) for a in [tau*i/40 for i in range(40)]]
        loop(s,"gilt",ring_points,.064)
    tube(s,a2,curve([(.454,-.492,-11.19),(.596,-.673,-9.62),(1.176,-.299,-8.63),
                       (.903,-.44,-8.128),(.656,-.64,-8.626)],7),.155,11)
    bead(s,"leaf",(.656,-.64,-8.626),.184,10)
    # Mosaic discoid, crossed on both sides and edged by white glass buds.
    o=pt(0,0,-1.998)
    ringpts=[o+pt(sin(t),0,-cos(t))*1.623 for t in [tau*i/56 for i in range(56)]]
    loft(s,"claret",[[p+Y*y for p in ringpts] for y in [.248,-.248]],smooth=False,caps=True)
    for d in (-1,1):
        P=o-Y*.265*d
        for j in range(4):
            a=j*pi/2
            u=X*cos(a)+Z*sin(a)
            v=-X*sin(a)+Z*cos(a)
            points=[(-.138,0),(.138,0),(.321,1.365),(0,1.478),(-.321,1.365)]
            rows3(s,"gilt",P-Y*.147*d,u*d,v,points,.201)
            rosette(s,"leaf",P-Y*.155*d+v*.835,u*d*.25,v,4,.538,.11,.086)
        bead(s,"golden",P-Y*.212*d,.239,10)
    for j in range(18):
        a=tau*j/18
        bead(s,"dove",o+pt(1.641*sin(a),0,1.641*cos(a)),.357 if j%3==0 else .281,12)
    oval(s,"ruby",(0,0,-3.817),(.764,.681,.91))
    ring(s,"gilt",.661,-4.022,.074,28)
    drum(s,"claret",.589,-4.599,-2.657,12)

def mitres(root):
    palette()
    tips={}
    for i,west,outer,a,p,H,name,c in bells():
        peak=p+Z*H
        if west in tips:
            repeat(tips[west],root,peak,a)
        else:
            s=skin()
            crozier(s,west)
            tips[west]=finish(s,"bishop-insignia",root,peak,a)
        s=skin()
        lettering(s,"leaf",c,pt(0,-.706,-3.947),X,Z,.639,.104)
        lettering(s,"leaf",c,pt(0,.706,-3.947),-X,Z,.639,.104)
        finish(s,"mitre-"+c,root,peak,a)
        s=skin()
        z=bell_floors(west,outer)[0]-6.067
        for k,t in enumerate(name):
            u=.1445*(k-(len(name)-1)/2)
            P=ab(u,z,.139,west)
            lettering(s,"sillar3" if west else "honey2",t,P,ort(u),Z,.409,.112)
        finish(s,"dedication-"+name,root,p,a)
    # Short covered galleries tie each side pair together; the upper
    # gallery over the central entrance frames the gable and cypress.
    for west in (False,True):
        a=-pi/2 if west else pi/2
        s=skin()
        r=34.82 if west else 33.75
        z=58.721 if west else 53.31
        for i in range(18):
            x=-4.4+i*8.8/18
            end=x+8.8/18
            h=z-(x*.234)**2
            t=z-(end*.234)**2
            loft(s,"honey3" if west else "old3",[[pt(v,-r+d,y+b) for d,b in
                          [(-1.25,0),(1.25,0),(1.25,1.279),(-1.25,1.279)]]
                         for v,y in [(x,h),(end,t)]],smooth=False,caps=True)
            for d in (-1,1):
                beam(s,"sillar1" if west else "honey3",pt(x,-r+d*1.197,h+1.23),pt(end,-r+d*1.197,t+1.23),.196,.261)
        for d in (-1,1):
            for t in (0,.585,1.19):
                beam(s,"leads",(-4.21,-r+d*1.15,z+1.34+t),(4.21,-r+d*1.15,z+1.34+t),.044)
            for i in range(45):
                x=-4.2+i*8.4/44
                beam(s,"leads",(x,-r+d*1.15,z+.245),(x,-r+d*1.15,z+2.54),.027)
        finish(s,"apostles-arch",root,az=a)

# Assembly: forest
def star_shaft(s,n,r,foot,key):
    # Polar intersection of two oppositely rotating concave polygons.
    # At each junction the new perimeter has twice as many ridges, so the
    # following phase needs half as much height and half the rotation.
    h=n
    m=n
    ri=r
    ro=ri*1.271
    z=foot
    count=n*16
    for phase in range(3):
        sector=pi/m
        peak=ro*ri*sin(sector)
        rows=[]
        def reach(a):
            t=abs((a+sector)%(2*sector)-sector)
            return peak/(ro*sin(t)+ri*sin(sector-t))
        for j in range(17):
            phi=sector*j/32
            row=[]
            for k in range(count):
                a=tau*k/count
                y=min(reach(a+phi),reach(a-phi))
                row.append(pol(a,y,z+j/16*h))
            rows.append(row)
        loft(s,key,rows,smooth=True)
        ro=reach(sector/2)
        z+=h
        h*=.5
        m*=2

def shaft(par,n):
    s=skin()
    k={12:"porphyry",10:"basalt",8:"granodiorite",6:"sillar2"}[n]
    foot=.1*n
    r=.0875*n
    top=n*2
    drum(s,k,r*1.433,0,foot*.183,n,bevel=.024)
    turn(s,k,[(r*1.294,foot*.134),(r*1.28,foot*.233),(r*1.218,foot*.67),
              (r*1.269,foot*.968),(r*1.27,foot)],n*4,smooth=False)
    ring(s,"golden",r*1.259,foot*.267,r*.012,n*6,6)
    drum(s,k,r*1.27,foot-.031,foot+.002,n*4)
    star_shaft(s,n,r,foot,k)
    # Polished, shallow joints on the turning shafts.
    for i in range(1,n):
        z=foot+n*1.75*i/n
        if i>n*.79: ring(s,"weathering",r*1.014,z,.006,n*8,4)
    neck=top-.684*r
    oval(s,k,(0,0,neck),(1.528*r,1.528*r,1.81*r),32,19,.006)
    for j in range(4):
        a=j*pi/2
        q=pol(a)
        u=ort(a)
        v=Z*.936+q*.35
        w=u.cross(v)
        p=Z*(neck-.681*r)+q*1.363*r
        for j1,(rr,b,k1) in enumerate([(.533,-.12,k),(.466,.021,"brass-trim"),
                                      (.423,.083,"satin"),(.382,.129,"golden")]):
            rod(s,k1,p+w*(b-.153)*r,p+w*(b+.008)*r,r*rr,32)
        rod(s,"lit",p+.124*r*w,p+.139*r*w,.365*r,36)
        for j1 in range(20):
            t=tau*j1/20
            ax=u*cos(t)+v*sin(t)
            rod(s,"gilt",p+.15*w*r+ax*.277*r,p+.15*r*w+ax*.351*r,.012*r,5)
        rosette(s,"golden",p+.148*r*w,u,v,8,.247*r,.168*r,.022*r)
        rosette(s,"lit",p+.179*r*w,u,v,5,.145*r,.053*r,.04*r)
        oval(s,k,p+w*(-.06*r)+Z*.981*r,(.304*r,.274*r,.483*r),16,8)
    return finish(s,"twist-"+str(n),par,points=n,shaft_m=n*1.75)

def limb(s,k,a,b,lo,hi,shape=10):
    # Facets follow the axis, with an expanded spring at the fork.
    v=b-a
    d=v.normalized()
    u=d.cross(Y if abs(d.y)<.964 else X).normalized()
    w=d.cross(u)
    rows=[]
    for t,q in [(0,lo*.94),(.086,lo),(.451,.545*lo+.419*hi),(.935,hi),(1,hi*1.16)]:
        p=a+t*v
        row=[]
        for j in range(shape*2):
            angle=j*pi/shape
            rf=q*(1 if j%2 else 1.146-.087*t)
            row.append(p+rf*(u*cos(angle)+w*sin(angle)))
        rows.append(row)
    loft(s,k,rows,smooth=False,caps=True)

def fork(s,n,x,y):
    p=pt(x,y,2*n-.3)
    k="shell2" if n==12 else "whiting"
    d=1 if x>0 else -1
    # Local u points away from the central axis. v follows the bay line.
    u=X*d
    v=Y
    if y>=APSE:
        u=pt(x,y-APSE,0).normalized()
        v=Z.cross(u)
    if n==12:
        u=X*d
        v=Y*(1 if y>0 else -1)
        for j in (-1,1):
            for l in (-1,1):
                g=p+u*j*1.257+v*l*1.257+Z*12.4
                x1=p+u*j*2.523+v*l*2.523
                canopy=59.62 if j==-1 and (l==-1 or y>0) else 44.72 if j*l==-1 else 29.61
                if canopy<32:
                    limb(s,k,p-Z*.731,pt(x1.x,x1.y,canopy),.646,.457)
                    continue
                limb(s,k,p-Z*.575,g,.749,.577)
                oval(s,k,g,(.684,.684,.884),16,8)
                for t in (-1,1):
                    leg=u*1.44*t-v*t*1.44
                    B=pt(x1.x,x1.y,canopy)+leg
                    limb(s,k,g-.296*Z,B,.439,.321)
                if j==l:
                    limb(s,k,g-.49*Z,pt(x,y,58.3),.603,.442)
    else:
        if abs(y)==7.5 and abs(x)>=15:
            u,v=Y*(1 if y>0 else -1),X*d
        # Each clerestory has a pair of great inclined ribs behind it.
        if n!=6:
            z=59.53 if y>=15 and abs(x)<12 else 44.58
            for sign in (-1,1):
                if y<-52 and sign<0: continue
                m=p+v*sign*1.985+u*.37+Z*(28-p.z)
                limb(s,k,p,m,.586 if n==10 else .494,.428,8)
                oval(s,k,m,(.52,.52,.683),16,8)
                for i in range(2):
                    a=pt(m.x,m.y,z)-u*(2.485 if i else .584)+v*sign*(1.29 if i else -1.07)
                    limb(s,k,m-Z*.23,a,.372,.283,8)
                if y>=15 and abs(x)<12:
                    limb(s,k,m,pt(m.x,m.y,59.41)-u*.736,.367,.422,9)
        for side in (-1,1):
            if n!=6 and side<0: continue
            for sign in (-1,1):
                if y<-52 and sign<0: continue
                m=p+u*side*1.444+v*sign*1.679+Z*(23.32-p.z)
                limb(s,"satin",p,m,.375,.281,8)
                for b in (-1,1):
                    a=m+u*(side*.799)+v*(1.54*b)+Z*6.368
                    limb(s,"satin",m-.227*Z,a,.252,.219,7)

def forest(root):
    palette()
    templates={}
    branches={}
    for n,x,y in axis_piers():
        f=pt(x,y,0)
        a=atan2(x,-y) if n in (10,12) else pi if y>=15 else 0
        if n not in templates:
            ob=shaft(root,n)
            templates[n]=ob
            ob.location=f
            ob.rotation_euler.z=a
        else:
            repeat(templates[n],root,f,a)
        # Instances with the same bay orientation share their upper branches.
        key=(n,x, "nave" if -51<y< -15 else y)
        if key in branches:
            ob=branches[key]
            repeat(ob,root,f)
        else:
            s=skin()
            fork(s,n,x,y)
            s["v"]=[Vector(p)-f for p in s["v"]]
            ob=finish(s,"vault-branches",root,f)
            branches[key]=ob

# Assembly: nave_roofs
def nave_roofs(root):
    palette()
    cache={}
    # Main vessel and transept, arranged in five strips. The narrower
    # border lights turn the vault into the tall clerestory.
    strips=[(-6.438,1.062),(-3.625,1.751),(0,1.875),(3.625,1.751),(6.438,1.062)]
    for i in range(12):
        for j,(x,w) in enumerate(strips):
            y=-50.625+3.75*i
            kind=["clerestory","nave-side","nave","nave-side","clerestory"][j]
            well(root,cache,kind,pt(x,y,45),w,1.875,2.032)
            q=(i//6)*2-1
            well(root,cache,kind,pt((9.375+3.75*(i%6))*q,x,45),w,1.875,2.032,-pi/2)
            if i<2: well(root,cache,"head",pt(x,9.375+3.75*i,60),w,1.875,5.7)
    for d in (-1,1):
        for i in range(6):
            y=-48.75+i*7.5
            for j in range(2):
                well(root,cache,"aisle",pt(d*(11.25+j*7.5),y,30),3.75,3.75,4.137)
                if i<5:
                    well(root,cache,"choir",pt(18.75*d,y-1.875+j*3.75,15),3.75,1.875,2.59)
            if i in (0,5):
                well(root,cache,"transept",pt(26.25*d,-9.375+3.75*i,15),3.75,1.875,2.452)
        for i in range(2):
            for q in (-1,1):
                well(root,cache,"aisle",pt(d*(18.75+i*7.5),q*11.25,30),3.75,3.75,4.137)
        well(root,cache,"aisle",pt(11.25*d,11.25,30),3.75,3.75,4.137)
    for i in range(6):
        well(root,cache,"rear-choir",pt((i-2.5)*5,-50.625,15),2.5,1.875,2.59)
    for i in range(5):
        for j in range(5):
            well(root,cache,"central" if i==j==2 else "crossing",
                 pt(3*(i-2),3*(j-2),60),1.5,1.5,5.7)
    s=skin()
    # Continuous radial gold rays on the soffit of the 25-light crossing.
    for i in range(24):
        a=tau*i/24
        edge=7.377/max(abs(sin(a)),abs(cos(a)))
        pts=[pol(a,.732,55.473),pol(a,3.18,54.487),pol(a,edge,54.13)]
        taper(s,"leaf",pts,.102,.027,7)
    finish(s,"crossing-rays",root)
    # Decks above the light wells. Outer walls and the clerestory below
    # the deck are separate to leave the stained-glass bands clear.
    s=skin()
    for d in (-1,1):
        rect(s,"travertine",d*18.75-3.75,-52.5,15.03,d*18.75+3.75,-15,15.358)
        for j in (-1,1):
            box(s,"sillar5",(d*26.25,j*9.375,15.194),(7.5,3.773,.328))
        for z in (15.19,15.379):
            rect(s,"gilt",d*15-.05,-52.5,z,d*15+.05,-15,z+.038)
    rect(s,"travertine",-15,-52.5,15.03,15,-48.75,15.358)
    finish(s,"choir-decks",root)

# Assembly: apsidal
def apsidal(root):
    palette()
    cache={}
    C=Y*APSE
    # Neogothic seven-chapel semicircle and its annular ambulatory.
    for d in (-1,1):
        for j in (0,1):
            for x in [11.25,18.75]:
                p=pt(d*x,17.125+j*4.25,30)
                well(root,cache,"walk",p,3.75,2.125,4.137)
                if x>15: well(root,cache,"chapel",p-Z*15,3.75,2.125,2.176)
    for i in range(7):
        a=pi+(i-3)*pi/7
        for j in (-1,1):
            b=a+j*pi/28
            well(root,cache,"walk",C+pol(b,11.6335,30),0,3.3665,4.137,b,11.6335,pi/28)
        for name,z,h in (("chapel",15,2.176),("gallery",30,4.137)):
            well(root,cache,name,C+pol(a,18.246, z),0,3.246,h,a,18.246,pi/14)
    well(root,cache,"altar",C+75*Z,2.86,2.86,7.5,0,-1)
    for i in range(14):
        a=(i+.5)*pi/7
        well(root,cache,"gold",C+pol(a,4.325,67.5),0,1.465,7.5,a,4.325,pi/14)
        if i%2: continue
        b=(i+1)*pi/7
        well(root,cache,"apsidal",C+pol(b,7.0285,60),0,1.2385,5.7,b,7.0285,pi/7)
    s=skin()
    for i in range(28):
        a=tau*i/28
        b=a+tau/28
        # Recessed bands close the edges of the three rising rings.
        for r,z1,z2 in [(2.848,60,67.53),(5.779,54.26,60.06)]:
            loft(s,"gilt" if i%2 else "honey2",[[pol(c,r,z) for c in (a,b)] for z in [z2,z1]],False,False)
        q=a+pi/28
        beam(s,"leaf",pol(q,8.268,54.378),pol(q,5.789,57.14),.073)
        beam(s,"brass",pol(q,5.789,57.14),pol(q,5.744,60),.082)
        beam(s,"leaf",pol(q,5.744,60),pol(q,2.832,64.11),.094)
        beam(s,"gilt",pol(q,2.832,64.11),pol(q,2.81,68.57),.106)
    for i in range(14):
        a=tau*i/14
        b=tau*(i+1)/14
        mid=(a+b)/2
        # Crown behind the apse oculi.
        for q in (a,mid):
            rows=[]
            for j in range(19):
                f=j/18
                z=54.253+f*14.016
                x=8.251-.982*f*f
                rows.append([pol(q,x+t,z,w) for w,t in
                             [(-.202,.148),(-.214,-.04),(0,-.376),(.214,-.04),(.202,.148)]])
            loft(s,"satin",rows,smooth=False,caps=True)
        for c in (a,b):
            beam(s,"gilt",pol(c,8.015,55.336),pol(mid,7.256,64.092),.053)
        turn(s,"vidre11",[(8.301,54.22),(7.51,68.6)],6,arc=(a,b))
    finish(s,"golden-conoid",root,C)
    s=skin()
    for j in range(7):
        a=pi+(j-3)*pi/7
        for d in (-1,1):
            b=a+d*pi/14
            p=pol(b,8.306,28.7)
            q=pol(b,8.325,55.559)
            taper(s,"shell2",[p,q],.596,.372,12)
            taper(s,"satin",[p+Z*4.76,pol(a+d*.134,8.374,46.2),q],.326,.179,10)
            taper(s,"shell0",[p+Z*1.23,pol(a+d*.106,8.11,38.014),
                             pol(a,8.206,40.434)],.283,.197,8)
        for side in range(14):
            b=a+(side-7)*pi/98
            for z,h in [(28.56,10.76),(39.32,15.06)]:
                for k in range(9):
                    z1=z+h*k/9
                    z2=z+h*(k+1)/9
                    glass="vidre"+str(9+(side+k)%3) if z2>40 else "shell1" if k in (0,8) else "opal"
                    solid(s,glass,[pol(c,8.49,t) for c,t in
                           [(b,z1),(b,z2),(b+pi/98,z2),(b+pi/98,z1)]])
            if side%3==1:
                beam(s,"satin",pol(b,8.415,30),pol(b,8.415,54.3),.194)
        for z in [31.4,42.02,51.46]:
            P=pol(a,8.031,z)
            rod(s,"gilt",P,P+pol(a,.15),.861,40)
            rod(s,"lit",P-pol(a,.09),P,.721,42)
            rosette(s,"leaf",P-pol(a,.152),-ort(a),Z,12,.623,.297,.046)
    for z in (30,41,54.31):
        annulus(s,"satin",7.653,8.435,z-.162,z+.072,84,(pi/2,pi*1.5))
    finish(s,"presbytery-lantern",root,C)
    # Close the quarter-spandrels between the 15 m square and the cylinder.
    s=skin()
    for d in (-1,1):
        for i in range(24):
            x1=8.267*i/24
            x2=8.267*(i+1)/24
            for z in [54.3,60]:
                poly=[pt(x*d,y,z) for x,y in [(x1,15),(x2,15),(x2,APSE-sqrt(8.267**2-x2*x2)),
                                                 (x1,APSE-sqrt(8.267**2-x1*x1))]]
                solid(s,"satin",poly[::d])
        for r in [7.91,8.267]:
            box(s,"shell1",(d*r,19.23,42.1),(.387,8.53,24.41))
            beam(s,"golden",(d*r,14.893,54.1),(d*r,23.56,54.1),.228)
        for i in range(7):
            p=pt(d*7.826,15.38+i*1.253,30.02)
            rod(s,"travertine",p,p+Z*24.45,.25,10)
    finish(s,"apse-spandrels",root)

# Assembly: nave
def bench():
    s=skin()
    x=2.418
    box(s,"oak",(0,-.132,.459),(2*x,.436,.053),bevel=.018)
    box(s,"wood",(0,-.159,.389),(2*x-.033,.13,.095),bevel=.018)
    box(s,"oak",(0,-.418,.723),(2*x,.054,.312),bevel=.021,tilt=.123)
    box(s,"oak",(0,-.439,.889),(2*x+.037,.083,.052),bevel=.015,tilt=.123)
    box(s,"wood",(0,-.487,.658),(2*x-.063,.096,.034),bevel=.01)
    for d in [-2.371,0,2.371]:
        box(s,"wood",(d,-.111,.043),(.074,.648,.086),bevel=.019)
        box(s,"oak",(d,-.321,.465),(.073,.174,.858),tilt=.132,bevel=.029)
        box(s,"oak",(d,.056,.219),(.077,.135,.413),tilt=-.07,bevel=.022)
        beam(s,"wood",(d,.049,.33),(d,-.343,.68),.068,.064)
        if d:
            box(s,"oak",(d,-.124,.608),(.078,.511,.056),bevel=.022)
            rod(s,"golden",(d-.042,-.382,.826),(d+.042,-.382,.826),.013,8)
    return s

def music(par):
    s=skin()
    for j in range(5):
        beam(s,"golden",(-3.75,.03,15.622+.121*j),(3.75,.03,15.622+j*.121),.025,.034)
    box(s,"oak",(0,0,16.445),(7.513,.14,.079),bevel=.022)
    for j in range(24):
        x=-3.75+7.5*j/24
        if j%6==0: box(s,"satin",(x,0,15.895),(.153,.153,1.125),bevel=.017)
        else: box(s,"oxide-bronze",(x,0,15.895),(.026,.028,1.125))
        if j%6 and j%7!=0:
            z=15.621+.121*([1,1.5,3,2,3.5,2.5,1.5,1,.5,2,2.5][j%11])
            box(s,"blackened",(x+.124,.045,z),(.098,.044,.087),tilt=.175)
            if j%3!=0:
                rod(s,"blackened",(x+.16,.045,z),(x+.16,.045,z+.189),.012)
    for j in range(5):
        x=-3+j*1.5
        beam(s,"satin",(x,-.12,14.95),(x,.21,14.79),.447,.375)
    return finish(s,"chant",par)

def nave(root):
    palette()
    finishes["jasper"]=("9d6757",.11,.341)
    finishes["flame"]=("bd8956",.14,.322)
    s=skin()
    rect(s,"limestone",-22.737,-54.116,-.52,22.737,APSE,0)
    for d in (-1,1):
        rect(s,"limestone",d*28.813-6.076,-18.8,-.52,d*28.813+6.076,18.8,0)
    prism(s,"limestone",[(22.737*cos(t),APSE+22.737*sin(t)) for t in circle(0,pi,84)],-.53,0)
    finish(s,"temple-datum",root)
    s=skin()
    for i in range(12):
        for j in range(20):
            x=-22.5+3.75*i
            y=-52.5+3.75*j
            rect(s,"satin" if (j+i*7)%13 else "limestone",x+.005,y+.005,0,x+3.745,y+3.745,.011)
    for d in (-1,1):
        for v in (0,1,2):
            x=d*(3.331+v*.358)
            w=[.476,.049,.101][v]
            for y,l in [(-29.61,44.94),(10.71,6.42)]:
                box(s,"jasper" if v!=1 else "flame",(x,y,.0134),(w,l,.007))
            box(s,"jasper" if v!=1 else "flame",(0,x,.0134),(55.24,w,.007))
        for x in (7.5,15):
            for i in range(9):
                y=-45+i*7.5
                for r in (1.218,1.291):
                    turn(s,"jasper",[(r,.016),(r-.022,.016)],36,(x*d,y,0))
    for r,k in [(2.897,"oxide-bronze"),(2.833,"gilt"),(2.523,"jasper"),(2.495,"gilt")]:
        turn(s,k,[(r,.019),(r-.064,.019)],112)
    drum(s,"shell2",2.467,0,.022,128)
    for j in range(36):
        a=j*pi/18
        q=pol(a,1.63,.027)
        rosette(s,"blue1" if j%2 else "jasper",q,ort(a),-pol(a),6,.198,.107,.001)
        bead(s,"gilt",q,.029,6)
    lettering(s,"claret","JMJ",Z*.031,X,Y,.722,.089)
    finish(s,"crossing-inlay",root)
    pew=finish(bench(),"oak-pew",root,(3.898,-7.093,.015))
    for d in (-1,1):
        for j in range(34):
            y=-7.093-j*1.018
            if y<-21: y-=1.92
            if not (j==0 and d==1): repeat(pew,root,(3.898*d,y,.015))
            if j>6: repeat(pew,root,(11.25*d,y,.015))
    chant=music(root)
    for d in (-1,1):
        for j in range(5):
            p=pt(15*d,-48.75+j*7.5,0)
            if d<0 and not j:
                chant.location=p
                chant.rotation_euler.z=pi/2
            else: repeat(chant,root,p,-d*pi/2)
        for j in (-1,1):
            repeat(chant,root,(26.25*d,j*7.5,0),name="transept-rail")
            repeat(chant,root,(22.521*d,j*9.375,0),d*pi/2,scale=(.5,1,1),name="side-rail")
        for j in range(2):
            repeat(chant,root,((3.75+j*7.5)*d,-48.75,0))
    # Tiered choir above the side aisles.
    s=skin()
    for i in range(5):
        x=16.414+i*1.055
        z=15.36+i*.283
        rect(s,"satin",x-.525,-52.5,15.22,x+.539,-15,z)
        for j in range(5):
            for d in (-1,1):
                m=-48.75+j*7.5+d*1.72
                box(s,"oak",(x,m,z+.449),(.472,3.297,.045),bevel=.014)
                box(s,"oak",(x+.213,m,z+.71),(.05,3.297,.305),bevel=.017)
                for l in (-1,1):
                    box(s,"wood",(x+.134,m+l*1.465,z+.417),(.15,.08,.836))
    side=finish(s,"side-choir",root)
    repeat(side,root,(0,-67.5,0),pi)

# Assembly: liturgy
def baldachin(parent):
    s=skin()
    # Seven gifts on the perimeter. Lamps and grape clusters hang free.
    for i,word in enumerate(["SAVIESA","ENTENIMENT","CONSELL","FORTALESA","CIENCIA","PIETAT","TEMOR_DE_DEU"]):
        a,b=(i-.5)*tau/7,(i+.5)*tau/7
        m=(a+b)/2
        P=pol(a,2.5,0)
        Q=pol(b,2.5,0)
        solid(s,"gilt",[P,Q,Z*.724])
        for j in range(14):
            u=P.lerp(Q,j/14)
            v=P.lerp(Q,(j+1)/14)
            solid(s,"leaf" if j%2 else "oak",[u-Z*.024,v-Z*.024,Z*.692])
            solid(s,"lit" if j%2 else "leaf",[u-.274*Z,v-.274*Z,v,u])
            for d in (-1,1):
                p=u+Z*.117
                grain=u+pol(m,.035*d,.332+.074*(j%3))
                taper(s,"whiting",[u,grain],.022,.011,6)
                for t in range(5):
                    pt1=p.lerp(grain,t*.17)
                    taper(s,"satin",[pt1,pt1+ort(m)*d*.026+Z*.069],.014,.004,6)
        lettering(s,"weathering",word,(P+Q)*.5-.141*Z+pol(m,.014),ort(m),Z,.144,.058)
        for z,w in [(0,.041),(-.281,.052)]: rod(s,"golden",P+Z*z,Q+Z*z,w)
        rod(s,"golden",P,Z*.724,.028,8)
        rod(s,"leads",P,pol(a,1.754,52.012),.011,6)
        for j in range(7):
            c=P.lerp(Q,(j+.5)/7)-.286*Z
            length=.187 if i!=0 else .264
            rod(s,"brass",c,c-length*Z,.009,6)
            p=c-Z*length
            turn(s,"golden",[(.071,-.03),(.048,.024),(.026,.039)],12,p)
            oval(s,"lit",p-.105*Z,(.066,.066,.118),14,9)
            ring(s,"golden",.058,-.141,.009,12,5,p)
        for j in range(3):
            p=P.lerp(Q,j/3)+pol(m,.074,-.233)
            seed=[i*7+j+7]
            for t in range(5):
                n=6-t
                for l in range(n):
                    q=p+pol(t*.617+tau*l/n,.014*(6-t),-.061*t)
                    bead(s,"claret" if (i+j)%3 else "green",q,sample(seed,.034,.058),7)
            for d in (-1,1):
                leaf=p+ort(m)*d*.132+pol(m,.091)
                rosette(s,"oxide-bronze",leaf,ort(m),Z,5,.147,.075,.033)
                rod(s,"copper",p,leaf+.024*Z,.015)
            rod(s,"oxide-bronze",p,p+Z*(.089+j*.026),.026)
    rod(s,"gilt",(.0,0,.61),(0,0,-.39),.022,12)
    oval(s,"lit",(0,0,-.47),(.114,.114,.175))
    finish(s,"fifty-lamps",parent,(0,15.83,8.269),lamps=50)
    s=skin()
    cristo(s,"rust","wood")
    figure=finish(s,"fajula-study",parent,(0,15.73,4.946))
    figure.scale=(2.21,)*3
    s=skin()
    for d in (-1,1):
        rod(s,"leads",(d*1.072,15.863,7.016),(d*1.072,15.871,8.559),.008)
    box(s,"oxide-bronze",(0,15.937,6.012),(.065,.042,2.389))
    box(s,"oxide-bronze",(0,15.93,7.018),(2.273,.046,.062))
    finish(s,"canopy-hangers",parent)

def principal(s,x,Y0,tall,r):
    # Mouth, foot, polished resonator, lip, and tuning slot.
    turn(s,"inox",[(.014,0),(r,.398),(r,tall),(r-.006,tall),(r-.006,tall-.243)],16,(x,Y0,0))
    ring(s,"chrome",r,.425,.0062,16,5,(x,Y0,0))
    rect(s,"blackened",x-.564*r,Y0-r-.005,.452,x+.564*r,Y0-r+.027,.455+r*.781)
    box(s,"inox",(x,Y0-.996*r,.448+r*.766),(r*1.223,.018,.027),tilt=.268)
    drum(s,"cavity",r-.007,tall-.087,tall-.078,16,(x,Y0,0))
    ring(s,"inox",r,tall-.062,.004,16,4,(x,Y0,0))

def liturgy(root):
    palette()
    s=skin()
    # Two metres above the main floor, with independent treads.
    for j in range(12):
        y=9.528+.349*j
        z=2/12*(j+1)
        x=7.016-.037*j
        rect(s,"satin",-x,y,0,x,y+.354,z)
        box(s,"sillar1",(0,y-.014,z-.025),(x*2,.05,.05),bevel=.01)
        if j<11:
            box(s,"golden",(0,y+.053,z+.004),(x*2,.018,.008))
    rect(s,"satin",-7.482,13.716,-.051,7.482,APSE,2)
    prism(s,"satin",[(7.482*cos(t),APSE+7.482*sin(t)) for t in circle(0,pi,80)],.018,2)
    for d in (-1,1):
        for j in range(6):
            for i in range(12):
                x=d*(7.486+.272*i)
                z=2/12*(12-i)
                box(s,"limestone",(x+.136*d,18.079+j*.502,z*.5),(.273,.502,z))
    finish(s,"presbytery",root)
    s=skin()
    box(s,"porphyry",(0,15.846,2.521),(2.72,1.191,1.042),bevel=.033)
    finish(s,"porphyry-altar",root)
    s=skin()
    box(s,"whiting",(0,15.842,3.059),(2.806,1.262,.039),bevel=.013)
    for d in (-1,1):
        for x in (1.022,1.16,1.292):
            p=pt(d*x,16.133,3.078)
            drum(s,"gilt",.045,0,.109,12,p)
            drum(s,"mosaic",.026,.1,.368,12,p)
            bead(s,"lit",p+.377*Z,.021)
    for d in (-1,1):
        for j in range(3):
            v=d*(3.93+1.01*j)
            z=2+.183*(j+1)
            rect(s,"limestone",v-.506,17.234,2,v+.506,24.18,z)
            for m in range(10):
                y=17.747+.635*m
                box(s,"oak",(v,y,z+.464),(.452,.587,.052),bevel=.014)
                box(s,"wood",(v+d*.188,y,z+.72),(.046,.572,.381),bevel=.019)
                for p in (-1,1):
                    box(s,"wood",(v,y+.253*p,z+.232),(.435,.039,.459))
    box(s,"wood",(0,22.377,2.364),(.792,.7,.702),bevel=.034)
    box(s,"oak",(0,22.729,2.976),(.794,.113,1.896),bevel=.045)
    box(s,"gilt",(0,22.675,3.456),(.038,.071,.384))
    box(s,"gilt",(0,22.675,3.532),(.219,.071,.038))
    box(s,"porphyry",(4.781,14.672,2.576),(.603,.528,1.128),bevel=.021)
    box(s,"oak",(4.781,14.64,3.187),(.637,.626,.079),bevel=.021,tilt=.259)
    finish(s,"throne-and-ambo",root)
    baldachin(root)
    s=skin()
    # Visible pipe fronts only. Do not invent the hidden ranks.
    box(s,"wood",(0,.494,1.008),(3.4,1.305,2.016),bevel=.05)
    box(s,"oak",(0,.834,3.214),(3.34,.284,5.278),bevel=.068)
    for d in (-1,1):
        for j in range(8):
            principal(s,d*(.884+j*.101),.289,.99+5.18-j*.302,.0461)
    for j in range(-5,6):
        principal(s,.149*j,-.076,7.02-abs(j)*.345,.071)
    for j in range(-13,14):
        principal(s,.116*j,.519,6.573-abs(j)*.32,.055)
    for j in range(2):
        for i in range(36):
            box(s,"ivory",((i-17.5)*.037,-.204,1.347+.067*j),(.035,.292,.034))
            if i%7 in (0,1,3,4,5):
                box(s,"blackened",((i-17)*.037,-.177,1.376+.067*j),(.018,.168,.031))
    organ=finish(s,"organ-case",root,(-3.742,28.019,2.02),.344)
    repeat(organ,root,(3.742,28.019,2.02),-.344)

# Assembly: rose_windows
def roundel(s,p,w,h,k,m="lancet",warming=True,seed=None):
    outer=[((w+.094)*cos(a),(h+.094)*sin(a)) for a in [tau*j/24 for j in range(24)]]
    inner=[(w*cos(a),h*sin(a)) for a in [tau*j/24 for j in range(24)]]
    frame(s,k,p,outer,inner,.618)
    oculus(s,p+.114*Y,w,h,m)
    if seed: stained(s,p+.577*Y,w,h,warming,seed)

def rose(s,p,west,seed):
    # Concentric stone arrises bearing twelve teardrop lights. The inner
    # glass faces appear through the choir, the darker faces on Marina.
    for i in range(12):
        a,b=tau*(i-.5)/12,tau*(i+.5)/12
        alpha=(a+b)/2
        u=pt(cos(alpha),0,sin(alpha))
        v=pt(-sin(alpha),0,cos(alpha))
        conch=[]
        pane=[]
        for j in range(24):
            t=j*pi/12
            r=1.136+.685*cos(t)
            w=(.074+.226*(r-.45)/1.373)
            c=p+u*r+v*(w*sin(t))
            pane.append(c)
            d=r+.086*cos(t)
            conch.append(p+d*u+(w+.071)*sin(t)*v)
        for j in range(24):
            solid(s,"sillar3",[pane[j],pane[j-1],conch[j-1],conch[j]])
        loft(s,"sillar0",[pane,[q+.803*Y for q in pane]],smooth=False)
        loop(s,"shell2",[q-Y*.052 for q in pane],.054,6)
        loop(s,"whiting",[q+Y*.768 for q in pane],.063,6)
        solid(s,"lancet",[q+Y*.265 for q in pane])
        for j in range(12):
            p0=pane[j]+Y*.691
            p1=pane[j+1]+Y*.691
            p2=pane[(-j-1)%24]+Y*.691
            p3=pane[-j%24]+Y*.691
            k="vidre"+str((j//2+i//4)%6+(6 if west else 0))
            m="vidre"+str((j//2+i//3+2)%6+(6 if west else 0))
            if j>0: solid(s,k,[p0,p1,p3])
            if j<11: solid(s,m,[p1,p2,p3])
            if j%2==1: rod(s,"leads",p0,p3,.013,5)
        # Avoid gaps between petals, with the same masonry web continued
        # inside behind the bevel. Cut the lite out of both skins.
        ra=pt(cos(a),0,sin(a))
        rb=pt(cos(b),0,sin(b))
        edge=[]
        for j in range(24):
            t=(j+3)%24
            ratio=t/6
            if t<6: r,f=2.108,ratio
            elif t<12: r,f=2.108-1.71*(ratio-1),1
            elif t<18: r,f=.398,3-ratio
            else: r,f=.398+1.71*(ratio-3),0
            edge.append(p+(ra*(1-f)+rb*f)*r)
        for j in range(24):
            solid(s,"satin",[edge[j-1],edge[j],conch[j],conch[j-1]])
            solid(s,"satin",[q+.783*Y for q in [edge[j-1],edge[j],pane[j],pane[j-1]]])
        # Fill the four squinches out to a square without closing the petals.
        for j in range(6):
            vecs=[edge[k%24]-p for k in [j-3,j-2]]
            A,B=[p+q*(2.256/max(abs(q.x),abs(q.z))) for q in vecs]
            for t in (.128,.788):
                solid(s,"sillar1",[q+Y*t for q in [A,B,p+vecs[1],p+vecs[0]]])
        for side in (-1,1):
            bead(s,"ragstone",p+u*2.155+v*side*.224,.118)
        rosette(s,"shell1",p+u*2.19-.127*Y,u,v,6,.208,.116,.146)
    for y in [-.134,.782]:
        loop(s,"sillar1",[p+pt(2.024*cos(a),y,2.024*sin(a)) for a in [tau*i/96 for i in range(96)]],.107)
    roundel(s,p-Y*.083,.387,.387,"satin","lancet",west,seed)

def wallbay(west):
    s=skin()
    seed=[735 if west else 475]
    # The stained glass runs from the visitor gallery to the rose.
    rect(s,"travertine",-3.75,.12,-.11,3.75,.92,3.838)
    for sign in (-1,1):
        rect(s,"sillar0",3.07*sign-.68,0,3.7,3.07*sign+.68,.75,23.27)
        p=3.403*sign
        box(s,"sillar2",(p,-.215,13.42),(.605,.556,17.448),bevel=.037)
        drum(s,"satin",.296,2.94,22.27,12,(p,-.487,0))
        for j in range(6):
            ring(s,"ragstone",.314,4.5+j*2.921,.056,12,6,(p,-.487,0))
    for sign in (-1,1):
        rect(s,"sillar1",sign*2.42-.213,.127,3.684,sign*2.42+.213,.696,22.51)
        # Twin triplets on each side of a slender mullion.
        for i in range(3):
            x=sign*(.691+i*.641)
            for j in range(6):
                z=3.768+j*1.802
                rect(s,"lancet",x-.237,.113,z,x+.237,.241,z+1.768)
                for q in range(3):
                    for t in range(8):
                        u=x-.237+q*.158
                        v=z+.221*t
                        k="vidre"+str((int(sample(seed)*3)+j//2+(2 if west else i))%6+(6 if west else 0))
                        solid(s,k,[pt(u,.55,v),pt(u+.158,.55,v),pt(u+.158,.55,v+.221),
                                   pt(u,.55,v+.221)])
                        if not t%2:
                            beam(s,"leads",pt(u,.553,v),pt(u+.179,.553,v+.217),.011)
                for q in range(4):
                    t=x-.237+q*.158
                    rod(s,"leads",(t,.553,z),(t,.553,z+1.787),.011,5)
                box(s,"leads",(x,.5,z),(.474,.321,.061))
            for d in [-1,1]:
                box(s,"satin",(x+.278*d,.372,9.214),(.111,.847,11.046))
                drum(s,"sillar2",.094,3.74,14.616,8,(x+d*.278,-.05,0))
            roundel(s,pt(x,0,14.722),.222,.244,"travertine","vision",west,seed)
            roundel(s,pt(x,.043,15.369),.213,.215,"sillar3","lancet",west,seed)
        for d in [-1,1]: roundel(s,pt(1.341*sign+.476*d,0,16.192),.386,.412,"satin","lancet",west,seed)
        roundel(s,pt(1.341*sign,0,17.067),.409,.417,"satin","lancet",west,seed)
        # Outer pointed hood. Rough ashlar and secondary inset orders.
        for j in range(33):
            t=j/33
            z=15.33+t*7.939
            x=sign*(2.817*(1-t**3.37))
            width=1-abs(x)/3.75
            left=(3.75+abs(x))*.5*sign
            if z>19:
                box(s,tint("sillar",seed),(left,.279,z),(.038+width*3.75,.758,.239))
        ctrl=[pt(sign*v,-.156,z) for v,z in [(2.718,3.57),(2.715,15.5),(2.653,19.71),(1.953,21.42),(0,23.1)]]
        tube(s,"satin",curve(ctrl),.121,9)
        tube(s,"sillar0",[Vector(v)-Y*.086 for v in curve(ctrl)],.059,8)
    # A recessed mortar web, interrupted at the glazing.
    rect(s,"sillar3",-2.96,.263,14.34,2.96,.411,17.55)
    rect(s,"sillar1",-3.42,.125,21.859,3.42,.634,23.313)
    for d in (-1,1):
        box(s,"sillar0",(2.535*d,.366,19.623),(.641,.522,4.86))
    box(s,"sillar2",(0,.275,9.149),(.836,.826,10.903))
    for i in (-1,1): drum(s,"satin",.111,3.74,15.902,10,(i*.281,-.176,0))
    rose(s,pt(0,-.034,19.612),west,seed)
    for z,w in [(3.834,.19),(14.331,.18),(22.784,.174),(23.339,.19)]:
        box(s,"travertine",(0,.256,z),(7.465,.978,w),bevel=.017)
    for j in range(8):
        rosette(s,"joint",pt((j-3.5)*.91,-.037,22.503),X,Z,6,.153,.104,.065)
    return s

def rose_windows(root):
    palette()
    for d in (-1,1):
        a=d*pi/2
        bay=finish(wallbay(d<0),"rose-warm" if d<0 else "rose-cool",root,pt(d*23.254,AISLES[0],0),a)
        for y in AISLES[1:]: repeat(bay,root,pt(d*23.254,y,0),a)
        # The short returns sit beyond the two rows of the crossing.
        for sign in (-1,1):
            repeat(bay,root,pt(d*26.25,sign*18.814,0),pi if sign>0 else 0)

# Assembly: gables
def bevel_arch(s,p,w,h,k,edge,b,eyebrow=False):
    # Faceted cut in the stone, with a recessed lancet or vesica piscis.
    outline=[]
    inside=[]
    for j in range(32):
        a=j*pi/16
        ww=.673+.327*abs(cos(a))
        d=cos(a)*ww
        outline.append((d*(w+edge),sin(a)*(h+edge)))
        inside.append((w*d,h*sin(a)))
    frame(s,k,p,outline,inside,b)
    for t,material in [(.123,"vision"),(b-.107,"frosted")]:
        solid(s,material,[p+pt(x,t,z) for x,z in inside])
        for sign in (-1,1):
            for j in range(1,3):
                u=h*sign*j/3
                v=w*sqrt(1-(u/h)**2)*.91
                box(s,"leads",p+pt(0,t,u),(v*2,.047,.029))
        box(s,"inox",p+Y*t,(.051,.052,h*2))
    if eyebrow:
        for i in range(12):
            a=i*pi/6
            u=sin(a)
            v=cos(a)
            for j in (-1,1):
                A=p+pt(u*(w+edge*.898),0,v*(h+edge*.898))
                B=p+pt(sin(a+.269*j)*(w+edge),0,cos(a+.269*j)*(h+edge))
                C=p+pt(u*(w+edge+.493),-.21,v*(h+edge+.601))
                solid(s,"shell2" if j<0 else "satin",[A,B,C][::j])
                solid(s,"shell3",[C,B+Y*.115,A+Y*.115])

def gable(wide):
    s=skin()
    lo=30.2 if wide else 23.278
    shoulder=45.061 if wide else 30.11
    high=59.91 if wide else 40.907
    own=.969 if wide else .739
    # Structural spandrels beside and between the clear upper lancets.
    rect(s,"sillar3",-3.76,.14,lo,3.76,.275,shoulder+.079)
    for sign in (-1,1):
        for i in range(2):
            x=sign*(1.02+1.239*i)
            top=38.45 if wide else 26.83
            P=pt(x,-.141,.5*(top+lo+.41))
            bevel_arch(s,P,.42 if wide else .29,.5*(top-lo-.41),"satin",.15,own)
        x=sign*3.622
        base=pt(x,.027,lo-.114)
        tip=pt(x,.056,shoulder+.09)
        for side in [-1,1]:
            A=base+X*side*.265
            B=tip+X*side*.243
            C=pt(x,-.818,.5*(lo+shoulder))
            solid(s,"travertine" if side<0 else "satin",[A,B,C])
        taper(s,"sillar1",[base,base-Y*.417+Z*.776,tip-Y*.268],.174,.117,8)
        v=pt(sign*2.233,-.133,shoulder-1.69)
        bevel_arch(s,v,.289,.329,"sillar2",.151,own)
        for n in range(2):
            p=pt(sign*(2.852+.293*n),-.22,shoulder-.51+n*1.312)
            beam(s,"satin",p,p+X*(-.582*sign)+Z*(.812+n*.291),.211,.389)
    p=pt(0,-.446,shoulder-1.302)
    bevel_arch(s,p,1.073 if wide else .76,1.581 if wide else 1.19,"whiting",.266,own+.231,True)
    if wide:
        # Upper clerestory as seen from the nave. The actual wall thickness
        # is greater than that of the lower glass, so raise the inner lining.
        for sign in (-1,1):
            for x in [1.02,2.259]:
                v=pt(sign*x,.581,34.437)
                tube(s,"golden",[v+pt(0,0,-3.362),v+pt(0,0,3.367)],.045)
        for j in range(16):
            a=(j+.5)*pi/8
            f=pt(1.59*sin(a),-.232,shoulder-1.261+2.035*cos(a))
            q=pt(2.43*sin(a),-.851,shoulder-1.262+2.836*cos(a))
            taper(s,"satin",[f,q],.296,.074,6)
    # Lower triangular ventilating window and white stone rake, behind the
    # radial stonework. Return two planar ridges to the roof ridge.
    width=3.751
    ridge=.30 if wide else .21
    L=pt(-width,.026,shoulder-.195)
    R=pt(width,.026,shoulder-.195)
    T=pt(0,.026,high)
    rows3(s,"sillar2",pt(0,.262,0),X,Z,[(-width,shoulder),(width,shoulder),(0,high)],.211)
    for d in (-1,1):
        corner=L if d<0 else R
        beam(s,"whiting",corner,T,.536 if wide else .357,.463,up=Y)
        beam(s,"ragstone",corner+Y*.38,T+Y*.38,.336,.47,up=Y)
        for j in range(24):
            start=j/24
            end=(j+1)/24
            A=corner.lerp(T,start)
            B=corner.lerp(T,end)
            if not wide:
                C=A+Y*4.09+Z*(2.471-3*start)
                D=B+Y*4.09+Z*(2.471-3*end)
            else:
                C=A+Y*3.54+Z*(5.476-6*start)
                D=B+Y*3.54+Z*(5.476-6*end)
            solid(s,"shell0" if j%3 else "sillar4",[A,B,D,C][::-d])
            beam(s,"ragstone",A,C,.045,.044)
            if wide:
                for t in range(4):
                    points=[]
                    for b,f in [(C,t/4),(D,t/4),(D,(t+1)/4),(C,(t+1)/4)]:
                        points.append(pt(b.x,b.y+(8.495-3.54-.026)*f,b.z+(56.44-b.z)*f+.37*sin(f*pi)))
                    solid(s,"shell3" if (j+t)%3 else "sillar0",points[::-d])
                    if j%3==1: beam(s,"joint",points[0],points[3],.034)
            else:
                top=pt(0,14.78,35.637)
                solid(s,"sillar4" if j%4 else "shell0",[C,D,pt(D.x,14.78,top.z),pt(C.x,14.78,top.z)][::-d])
            if j%3==0:
                bead(s,"sillar3",A-Y*.193,.219 if not wide else .095,9)
        # Serrated edges below the fruit finials.
        for j in range(7):
            t=.227+j*.102
            p=corner.lerp(T,t)
            rod(s,"shell1",p,p-Y*ridge,.095,8)
            if not wide:
                rosette(s,"satin",p-Y*.226,X,Z,5,.213,.145,.123)
    U=pt(0,-.024,0)
    h=high-shoulder
    pane=[(-1.918,shoulder+.38),(1.918,shoulder+.38),(0,shoulder+h*.675)]
    rows3(s,"vision",U,X,Z,pane,.045)
    loop(s,"whiting",[U+x*X+y*Z-Y*.09 for x,y in pane],.213 if wide else .14)
    for j in range(1,6):
        t=j/6
        z=shoulder+.38+t*(h*.675-.38)
        box(s,"inox",(0,-.101,z),(3.77*(1-t),.069,.051))
    box(s,"leads",(0,-.101,shoulder+h*.343),(.046,.066,.671*h))
    # Shelled finial socket, pierced with a quatrefoil.
    drum(s,"shell1",.477,high-.313,high+.19,8)
    ring(s,"satin",.461,high+.106,.069,16)
    for sign in (-1,1):
        P=pt(.473*sign,-.381,shoulder-3.01)
        taper(s,"shell2",[P+pt(-.12*sign,0,0),P+Z*.747,P+pt(-.445*sign,0,1.103)],.208,.049)
    return s

def bunch(s,j,a,x,y,z):
    P=pt(x,y,z)
    seed=[31+37*j]
    colors=["green","claret","yellow","ruby","orange","yellow","claret"]
    k=colors[j%len(colors)]
    for i in range(7):
        f=1-i/6
        r=.159+.457*sin(f*pi*.801)
        n=round(4+13*sin(f*pi*.801))
        for q in range(n):
            t=q*tau/n+i*.391
            p=P+pol(t,r,1.617*f+.137)
            oval(s,k if sample(seed)>.19 else "gilt",p,(.177,.171,.209),10,6,.027)
    drum(s,"oxide-bronze",.081,.31,1.829,10,P)
    for i in range(6):
        t=a+i*pi/3
        tip=P+pol(t,.792,.75)
        middle=P+pol(t,.634,1.598)
        solid(s,"green",[tip,middle-ort(t)*.179,P+1.804*Z,middle+ort(t)*.179])
        rod(s,"leaf",tip,middle,.033,6)

def gables(root):
    palette()
    for wide in [False,True]:
        x=8.495 if wide else 23.27
        z=59.982 if wide else 40.912
        g=gable(wide)
        first=None
        s=skin()
        for d in (-1,1):
            a=pi/2*d
            for i,y in enumerate(AISLES):
                p=pt(d*x,y,0)
                if not first: first=finish(g,"nave-gable" if wide else "fruit-gable",root,p,a)
                else: repeat(first,root,p,a)
                bunch(s,i+(4 if d<0 else 1)+(1 if wide else 0),a,p.x,p.y,z)
        finish(s,"fruit-mosaics",root)
    # Continuous ridges connect the folded returns of successive gables.
    s=skin()
    for d in (-1,1):
        rect(s,"sillar3",min(7.5*d,22.5*d),-52.5,30,max(7.5*d,22.5*d),-7.5,30.39)
        # Returns from the underside of the stepped shells to the window walls.
        for x,z,a in [(7.802,28.093,30.6),(7.703,42.735,45.28),(22.52,25.802,30.14)]:
            box(s,"shell0",(x*d,-33.75,.5*(z+a)),(.775,37.5,a-z))
        for i in range(6):
            y=-52.5+i*7.5
            for x,r,z,rise in [(8.49,3.54,45.13,5.47),(23.27,4.09,30.14,2.468)]:
                beam(s,"sillar2",pt(d*x,y,z),pt(d*(x-r),y,z+rise),.161)
    rect(s,"shell0",-8.57,-52.585,45.045,8.57,-7.5,45.451)
    for d in (-1,1):
        box(s,"sillar4",(18.75*d,0,45.161),(22.5,15,.305))
        for sign in (-1,1):
            box(s,"travertine",(26.25*d,sign*13.091,30.171),(7.526,11.161,.379))
        box(s,"limestone",(15*d,12.04,30.171),(15.1,9.098,.379))
        box(s,"limestone",(15*d,20.067,30.171),(15.1,7.019,.379))
    finish(s,"vault-junction",root)

# Assembly: crossing
def crossing(root):
    palette()
    seed=[41285]
    s=skin()
    # From the nave, the crossing vault springs 15 metres above the
    # clerestory on three sides. A taller continuation opens to the apse.
    for d in (-1,1):
        rect(s,"satin",d*7.713-.231,-7.532,42.755,d*7.713+.231,7.552,60.086)
        rect(s,"satin",d*7.713-.231,7.5,26.68,d*7.713+.231,15.128,60.037)
        rect(s,"sillar1",d*7.811-.35,-15.066,26.44,d*7.811+.35,-7.51,45.1)
        for q in (-1,1):
            box(s,"sillar2",(d*18.645,q*7.915,35.563),(22.673,.844,19.49))
        rect(s,"sillar1",15*d-.433,15.016,26.331,15*d+.433,23.537,30.21)
    rect(s,"satin",-7.61,-8.031,42.854,7.61,-7.498,60.061)
    # Roof over the upper light wells, openings in the lining below.
    rect(s,"shell0",-7.979,-7.966,60.004,7.979,15.061,60.283)
    for i in range(4):
        a=i*pi/2
        if i!=2:
            for j in range(5):
                p=pol(a,7.236,43.039,(j-2)*3)
                u=ort(a)
                q=pol(a)
                top=p+Z*10.94
                for d in (-1,1):
                    F=p+u*d*1.435
                    beam(s,"sillar2",F-Z*.12,F+9.147*Z,.586,.432)
                    tube(s,"whiting",[F,F+Z*7.274,F+Z*8.803-u*.4*d,top],.227,12)
                # A narrow milk-glass lancet, pulled into an elongated lozenge.
                ring1=pol(a,7.385,48.955,(j-2)*3)
                pts=[ring1+u*.72*sin(t)+Z*3.547*cos(t) for t in [m*pi/14 for m in range(28)]]
                solid(s,"opal",pts)
                loop(s,"shell1",pts,.209)
                rod(s,"gilt",ring1-.055*q-Z*3.5,ring1-.055*q+Z*3.5,.032,8)
                for k in range(1,10):
                    z=(k-5)*.71
                    b=.704*sqrt(1-(z/3.6)**2)
                    rod(s,"inox",ring1-.031*q-u*b+Z*z,ring1-.031*q+u*b+Z*z,.027,6)
                rosette(s,"leaf",top-.133*q,-u,Z,10,.656,.366,.199)
        for j in range(5):
            u=ort(a)
            p=pol(a,7.653,60,(j-2)*3)
            tip=pol(a,9.47,69.85,(j-2)*2.441)
            taper(s,"travertine",[p,p+Z*2.358,tip],.321,.152)
            for d in (-1,1):
                taper(s,"sillar0",[p,tip+u*1.41*d],.302,.091,9)
    finish(s,"crossing-wall",root)
    # The Sala Creuer is contained inside the stonework around the
    # immense opening. Two tiers of arched infill span flared ribs.
    s=skin()
    annulus(s,"sillar3",6.751,9.635,59.892,60.53,72)
    drum(s,"limestone",7.151,60.111,60.507,84)
    turn(s,"sillar1",[(7.15,60.03),(9.41,63.37),(9.775,65.031),(9.247,66.387),
                       (8.53,70.317),(8.31,77.231),(8.657,85)],48,smooth=False)
    for z,r in [(63.9,9.68),(65.03,9.77),(72.12,8.674),(83.5,9.03),(84.683,9.307)]:
        ring(s,"satin",r,z,.19,72)
        annulus(s,"sillar0",r-.83,r+.12,z-.376,z+.103,48)
    for i in range(12):
        a=tau*(i+.5)/12
        p=pol(a,9.283,64.941)
        u=ort(a)
        v=pol(a)
        for z,r,h in [(65.6,9.148,6.32),(72.21,8.891,10.891)]:
            path=[(-1.891,.25),(-1.789,.681*h),(-1.644,.801*h),(-.866,.926*h),(0,h),
                  (.866,.926*h),(1.644,.801*h),(1.789,.681*h),(1.891,.25)]
            pts=[pol(a,r,z+zz,x) for x,zz in path]
            solid(s,"lancet",pts[::-1])
            loop(s,"sillar1",pts,.216)
            for j in range(-3,4):
                beam(s,"anodised",pol(a,r+.021,z+.253,j*.459),pol(a,r+.021,z+h*(1-.053*abs(j)),j*.459),.077)
            for j in range(1,6):
                w=1.766 if j<5 else 1.375
                beam(s,"anodised",pol(a,r+.046,z+h*j/6,w),pol(a,r+.046,z+h*j/6,-w),.068)
        for j in (-1,1):
            tube(s,tint("sillar",seed),[p+j*u*2.297,p+j*u*2.11-v*.195+Z*6.739,
                 pol(a,8.664,78.06,j*2.19),pol(a,8.923,81.03,j*1.897),pol(a,9.057,84.37)],
                 [.639,.483,.466,.396,.22],10)
        rosette(s,"satin",pol(a,9.232,83.752),u,Z,8,.745,.44,.275)
    finish(s,"sala-creuer",root)
    # Conoid below the Virgin's lantern, tied into the apsidal spandrels.
    s=skin()
    turn(s,"travertine",[(13.181,29.967),(12.964,32.131),(10.625,41.245),
                        (9.025,49.017),(9.113,53.748),(8.48,54.19)],56,smooth=False)
    for i in range(14):
        a=tau*i/14
        path=[pol(a,r,z) for z,r in [(30.134,13.06),(36.524,11.831),(46.5,10.562),(53.96,9.233)]]
        taper(s,tint("sillar",seed),path,.596,.236,12)
        q=a+pi/14
        u=ort(q)
        A=pol(q,12.991,30.732)
        B=pol(q,9.611,51.434)
        for d in (-1,1):
            p=A+u*2.391*d
            r=B+u*2.086*d
            mid=p.lerp(r,.532)
            x=mid-u*1.012*d
            solid(s,"sillar5",[p,mid,x,A])
            solid(s,"sillar2",[mid,r,B,x])
            solid(s,"vision",[A,x,B])
            for t in range(5):
                beam(s,"flashing",A.lerp(B,t/5),A.lerp(B,t/5)+(x-mid)*(-1)*sin(t*pi/5),.067)
            tube(s,"satin",[p,x,B],.188)
        beam(s,"satin",A,B,.143)
    annulus(s,"sillar3",8.236,9.32,53.331,53.811,56)
    ring(s,"satin",9.225,53.714,.144,72)
    finish(s,"mary-transition",root,pt(0,MARY,0))
    s=skin()
    turn(s,"sillar3",[(5.254,30.027),(4.735,41.283),(4.257,47.661)],24,smooth=False)
    drum(s,"shell0",4.811,46.781,47.357,32)
    for j in range(8):
        a=tau*j/8
        u=ort(a)
        A=pol(a,5.323,30.2)
        B=pol(a,4.861,47.65)
        for f in range(30):
            p=A.lerp(B,f/30)
            v=A.lerp(B,(f+1)/30)
            rod(s,tint("sillar",seed),p,v,.423+.175*(1-f/30),8)
        for d in (-1,1):
            tip=pol(a+d*pi/8,4.268,46.482)
            tube(s,"satin",[A,A.lerp(B,.621),tip],.27,8)
        b=a+pi/8
        e=pol(b,5.102,32.783)
        f=pol(b,4.434,46.312)
        w=ort(b)
        outline=[e+w*1.202,e.lerp(f,.786)+w*1.02,f,e.lerp(f,.786)-w*1.02,e-w*1.202]
        solid(s,"vision",outline)
        loop(s,"sillar1",outline,.139)
        beam(s,"leads",e,f,.116)
        for k in range(1,9):
            p=e.lerp(f,k/10)
            beam(s,"leads",p-w*1.099,p+w*1.099,.056)
    a=finish(s,"evangelist-springing",root,pt(-EV,-EV,0))
    for d,e in [(-1,1),(1,1),(1,-1)]:
        repeat(a,root,pt(d*EV,e*EV,0))

# Assembly: chapels
def chapel_wall():
    seed=[4800]
    s=skin()
    # Three sides per chapel. Paired lower ogives with circular tracery,
    # paired clover-leaf lancets above, daylight from the ambulatory side.
    rect(s,"honey4",-1.815,.302,-.22,1.815,.506,29.6)
    for j in range(79):
        z=j*.371
        for d in (-1,1):
            x=d*(1.616+.025*cos(j*.721))
            box(s,tint("honey",seed),(x,.221,z+.19),(.336,.459,.366))
    for d in [-1,1]:
        x=d*1.641
        taper(s,"honey1",[(x,.112,0),(x,-.121,15),(x,.051,24.52)],.217,.143)
        for z in (2.417,13.348,14.621,15.273,19.693,20.002):
            ring(s,"honey3",.224,z,.059,10,6,(x,-.091,0))
    for z in (2.33,2.585,14.742,15.062,21.65):
        beam(s,"honey2",(-1.769,-.073,z),(1.769,-.073,z),.38,.213)
    for z,h,t in [(2.594,11.987,9.54),(15.16,6.481,4.534)]:
        arch=[]
        for i in range(27):
            x=(i-13)/13
            arch.append(pt(x*1.481,-.144,z+t+(h-t)*(1-abs(x))**.655))
        tube(s,"honey5",[pt(-1.481,-.144,z)]+arch+[pt(1.481,-.144,z)],.13,8)
        tube(s,"honey3",[p-pt(0,.054,-.125) for p in arch],.076,7)
        for d in (-1,1):
            x=.671*d
            z1=z+t-(2.33 if z<5 else .77)
            A=pt(x,.125,z+.142)
            B=pt(x,.125,z1)
            points=[A-X*.523,B-X*.523,B+pt(-.473,0,.758),B+Z*1.291,B+pt(.473,0,.758),B+X*.523,A+X*.523]
            solid(s,"vision",points[::-1])
            solid(s,"vidre3" if d>0 else "vidre2",[v+Y*.441 for v in points])
            for off,r in [(-.083,.101),(.034,.059),(.403,.091)]:
                loop(s,"honey2" if off<0 else "sillar3",[p+Y*off for p in points],r)
            for j in range(3):
                P=A+X*(j-1)*.249
                rod(s,"leads",P-.018*Y,P-.018*Y+Z*(z1-z+.621),.017,6)
            for j in range(ceil(z1-z)):
                beam(s,"inox",A-.52*X+Z*j,A+.52*X+Z*j,.021)
            if z<5:
                for k in (0,1):
                    p=pt(x,.124,z1+1.989+k*1.081)
                    oculus(s,p,.486,.511,"cross-light")
                    loop(s,"honey3",[p+pt(.531*cos(a),-.135,.536*sin(a)) for a in circle(0,tau,24)[:-1]],.081)
                    stained(s,p+.498*Y,.482,.471,False,seed)
        p=pt(0,.006,z+h-.681)
        r=.43 if z<5 else .253
        oculus(s,p,r,r,"lancet")
        loop(s,"honey2",[p+pt((r+.082)*cos(a),-.07,(r+.082)*sin(a)) for a in circle(0,tau,27)[:-1]],.084)
        stained(s,p+Y*.571,r,r,True,seed)
    # Slender triangular vents and the crockets on the upper hoods.
    for d in (-1,1):
        pts=[pt(1.451*d,-.297,20.096),pt(1.142*d,-.284,22.235),pt(.825*d,-.322,26.893),pt(0,-.354,31.214)]
        pts=[Vector(p) for p in curve(pts)]
        tube(s,"honey3",pts,.17)
        for p in pts[::2]:
            bead(s,"honey1",p-Y*.079,.203)
        box(s,"honey0",(.997*d,.114,25.771),(.452,.344,8.138))
    path=[pt(-.676,.061,21.436),pt(0,.061,29.62),pt(.676,.061,21.436),pt(0,.061,22.464)]
    for d in [-1,1]:
        sharp=pt(d*.675,.053,21.44)
        tip=pt(0,.053,29.404)
        panel=[sharp,sharp.lerp(tip,.53)-X*d*.146,tip,pt(d*.774,.035,21.42)]
        solid(s,"shade",panel[::d])
        tip=pt(.16*d,.029,27.2)
        tube(s,"honey3",[sharp,tip],.086)
    loop(s,"old5",path,.077,7)
    # Naturalistic rainwater spouts above the lower windows.
    p=pt(1.565,-.117,18.93)
    for j in range(13):
        t=j/12
        q=p+pt(.112*sin(t*2*pi),-t*1.48,1.14*t-.29*t*t)
        oval(s,tint("honey",seed),q,(.111+.131*t,.228,.178+.078*t),10,6,.072)
    for d in (-1,1):
        bead(s,"honey4",q+.211*X*d+Z*.099,.089)
        for h in (0,.397):
            rod(s,"honey2",q+Y*h,q+X*.359*d+Z*.121+Y*h,.061)
    rod(s,"cavity",q-.212*Y,q-.229*Y,.107,12)
    return s

def chapels(root):
    palette()
    seed=[6579]
    C=Y*APSE
    arch=node("radiating-chapel",root,C,pi)
    side=chapel_wall()
    front=21.346
    # A short central facet and two 45 degree returns. All shared geometry
    # is linked in the editable project. Eight piers delimit seven chapels.
    facet=finish(side,"apse-tracery",arch,pt(0,-front,0))
    for d in (-1,1):
        repeat(facet,arch,pt(d*2.971,-front+1.224,0),d*pi/4)
    s=skin()
    for d in (-1,1):
        for i in range(67):
            z=i*.428
            box(s,tint("old",seed),pt(d*1.785,-front,z+.206),(.433,.551,.421),d*pi/8)
        tube(s,"honey2",[pt(d*1.776,-front-.388,12.135),pt(d*1.776,-front-.301,24.553),
                           pt(d*1.421,-front-.117,32.347)],[.363,.321,.068],9)
    # Deck between the radial chapels and the two levels of groin vaults.
    for z in (15.014,30.011):
        for j in range(24):
            ends=[]
            for a in [(j-12)*pi/168,(j-11)*pi/168]:
                r=min(21.112/cos(a),22.84/(cos(a)+abs(sin(a))))
                ends.append([pol(a,b) for b in (14.991 if z<20 else 7.61,r)])
            prism(s,"travertine",[(q.x,q.y) for q in ends[0]+ends[1][::-1]],z,z+.198)
    for i in range(3):
        b=pi/4*(i-1)
        tip=pt((i-1)*2.661,-18.77,33.059)
        v=pol(b,.241)
        p=pt((i-1)*2.971,-front+abs(i-1)*1.224,29.321)+v
        for d in [-1,1]:
            out=p+ort(b)*d*1.777
            peak=p+Z*3.385
            solid(s,"honey5",[out,peak,tip][::-d])
            solid(s,"honey1",[out,peak,p][::d])
            beam(s,"honey3",out,peak,.208)
        ring(s,"honey5",.294,32.632,.08,8,6,(p.x,p.y,0))
        for j in range(6):
            oval(s,"honey3",p+pt(.191*sin(1.5*j),-.191*cos(1.5*j),3.308+j*.189),(.142,.21,.36),9,5,.043)
    # Sloping roofs lead from the pierced parapets to the modern cone.
    for j in range(24):
        a=(j-12)*pi/168
        b=a+pi/168
        A,B=[pol(t,min(21.15/cos(t),22.87/(cos(t)+abs(sin(t)))),30.15) for t in (a,b)]
        solid(s,"slatestone" if j%3 else "blue2",[A,B,pol(b,12,33.74),pol(a,12,33.74)])
        beam(s,"ragstone",A,pol(a,12,33.74),.072)
    # The white starbursts and triangular gables above the older stonework.
    for d in (-1,1):
        A=pt(d*3.831,-13.375,32.514)
        T=pt(0,-9.649,56.458)
        beam(s,"whiting",A,T,1.071,.873,up=Y)
        for j in range(7):
            x1=j/7
            x2=(j+1)/7
            Q=pt(.0,-14.036,33.282)
            a=A.lerp(T,x1)
            b=A.lerp(T,x2)
            pts=[a,b,Q.lerp(T,x1)] if j==6 else [a,b,Q.lerp(T,x2),Q.lerp(T,x1)]
            solid(s,tint("sillar",seed),pts[::d])
        P=A+Z*1.27
        beam(s,"travertine",P,pt(d*4.618,-14.551,30.236),.583)
    v=pt(0,.163,.987)
    p=pt(0,-12.598,41.175)
    for i in range(18):
        u=i*pi/9
        a=cos(u)*X+sin(u)*v
        b=-sin(u)*X+cos(u)*v
        t=2.421 if i%2 else 3.526
        for d in (-1,1):
            solid(s,"shell2" if d<0 else "shell0",[p+a*1.344,p+a*t+Y*.081,
                 p+a*1.807+b*.354*d-Y*.493][::d])
        rod(s,"inox",p,p+a*1.365,.024)
    loop(s,"satin",[p+(X*cos(t)+v*sin(t))*1.443 for t in circle(0,tau,32)[:-1]],.14,8)
    solid(s,"vision",[p+Y*.054+(X*cos(t)+v*sin(t))*1.432 for t in circle(0,tau,48)[:-1]])
    finish(s,"apse-attic",arch)
    for i in range(-3,4):
        if i: scale_repeat(arch,root,C,pi+i*pi/7)

# Assembly: buttresses
def buttress():
    s=skin()
    seed=[85283]
    for j in range(89):
        z=.416*j
        w=1.186 if j<=45 else 1.026 if j<=70 else .885
        r=2.418 if j<43 else 2.15 if j<=70 else 1.812
        for i in range(4):
            y=-r+.927*i
            box(s,tint("old" if i else "honey",seed),(0,y,z+.205),(2*w,.927,.408),bevel=.014)
    for d in (-1,1):
        for j in range(3):
            x=d*(.93-j*.099)
            z=[0,15.036,29.401,37][j]
            p=pt(x,-2.701+.244*j,z)
            rod(s,"honey5",p,p+Z*[15.1,14.456,7.63][j],.157,8)
        for j in range(74):
            z=15.037+j*.284
            t=pt(d,-1.976,z)
            box(s,tint("honey",seed),t,(.316,1.336,.278))
    for z in (11.368,14.788,24.97,36.061):
        f=1 if z<15 else .855 if z<28 else .786
        for i in range(3):
            W=1.37*f-.1*abs(i-1)
            box(s,"honey3" if i!=1 else "old2",(0,-.231,z+i*.107),(W*2,W*4.391,.124),bevel=.031)
        for i in range(12):
            x=(i-5.5)*W*.169
            t=pt(x,-.243-W*2.167,z-.13)
            box(s,"honey1",t,(.142,.217,.231))
            bead(s,"honey3",t-Y*.131,.083,7)
    # Recess with a saint beneath the cap of each pinnacle.
    p=pt(0,-2.362,29.166)
    arch=curve([p-X*.622,p-X*.587+Z*4.862,p+Z*5.821,p+X*.587+Z*4.862,p+X*.622])
    solid(s,"old4",arch[::-1])
    tube(s,"old5",arch,.147)
    for i in range(2):
        turn(s,"honey5",[(.238,-.831),(.682,-.243),(.764,-.154),(.761,0)],10,p if not i else p+Z*5.625)
    for j in range(13):
        a=tau*j/13
        tip=p+pol(a,.644+.054*sin(4*a),.229)
        q=p+pol(a,.388,3.173)
        nxt=p+pol(a+tau/13,.641,.124)
        solid(s,"satin" if j%3 else "shell0",[tip,nxt,p+pol(a+tau/13,.383,3.174),q])
    oval(s,"whiting",p+pt(0,.02,3.267),(.613,.413,.512),12,8,.059)
    for d in (-1,1):
        tube(s,"shell2",[p+pt(.421*d,-.114,3.261),p+pt(.539*d,-.448,2.659),p+pt(.133*d,-.571,2.962)],.14)
    bead(s,"satin",p+pt(0,-.108,3.954),.266)
    oval(s,"whiting",p+pt(0,-.052,4.057),(.271,.293,.252),12,7,.106)
    for j in range(9):
        tube(s,"satin",[p+pt(-.416+j*.103,-.475,.018),p+pt(-.168+j*.044,-.364,3.153)],.077,7)
    # Cross-shaped finial. Eight crochet leaves climb each arris.
    for i in range(19):
        z=36.256+.387*i
        r=1.956-i*.076
        turn(s,tint("honey",seed),[(r,z),(r-.079,z+.391)],8,(0,-.15,0),smooth=False)
        if i%2: continue
        for j in range(8):
            a=j*pi/4
            p=pol(a,r,z)-Y*.15
            tube(s,"old5",[p,p+pol(a,.227,.091),p+pol(a,.174,.426)],.12,7)
            oval(s,"honey3",p+pol(a,.261,.313),(.169,.153,.171),8,5,.14)
    turn(s,"honey2",[(.53,43.562),(.532,44.318),(.21,44.519),(.16,46.196),(.002,46.76)],8,smooth=False)
    for j in range(4):
        a=j*pi/2
        p=pt(0,0,44.499)
        taper(s,"honey1",[p,pol(a,.551,45.206),pol(a,.433,45.923)],.24,.09,9)
    return s

def buttresses(root):
    palette()
    C=pt(0,APSE,0)
    shoe=buttress()
    for j in range(8):
        a=pi*.5+pi*j/7
        p=C+pol(a,17.804)
        if j==0: src=finish(shoe,"apse-buttress",root,p,a)
        else: repeat(src,root,p,a)
    # Spiral stair cylinders at each end of the ambulatory. Rest the two
    # narrow spires against the returns at the sides of the transept.
    s=skin()
    seed=[1285]
    for j in range(83):
        n=24
        for i in range(n):
            a=i*tau/n
            b=a+tau/n
            z=.374*j
            r=3.471+sample(seed,-.013,.012)
            k=tint("honey",seed) if i%2 else "honey2"
            if j%11 in (2,3,4,5,6,7) and i%4==1:
                k="lancet"
                r-=.177
            loft(s,k,[[pol(t,v,h) for t,v in [(a,r),(b,r),(b,2.974),(a,2.974)]]
                  for h in [z,z+.372]],smooth=False,caps=True)
    for z in (9.065,14.391,20.907,26.543,30.718):
        ring(s,"honey5",3.487,z,.097,36)
    turn(s,"honey1",[(3.494,30.846),(2.643,31.969),(1.832,34.489),(.434,41.351),
                      (.439,42.021),(.116,42.31),(0,42.971)],12,smooth=False)
    for i in range(12):
        a=tau*i/12
        p=pol(a,3.443,30.794)
        tip=pol(a,.374,41.527)
        taper(s,"honey5",[p,pol(a,2.21,33.613),tip],.153,.062)
        for j in range(9):
            oval(s,"honey2",p.lerp(tip,(j+.13)/10),(.153,.143,.227),9,5,.109)
        if i%2==0:
            taper(s,"honey3",[pol(a,3.411,3.37),p,pol(a,3.38,36.113)],.314,.086,8)
    for sign in (-1,1):
        p=pt(sign*18.832,18.804,0)
        if sign<0: first=finish(s,"apse-stair",root,p)
        else: repeat(first,root,p)
        # Tie semicircular ends back to the transept floor.
        w=skin()
        box(w,"honey2",(sign*21.768,21.502,14.846),(1.664,5,30.174))
        box(w,"sillar2",(sign*18.817,18.653,30.169),(7.61,10.017,.313))
        for j in range(7): box(w,"honey0",(sign*22.554,21.714,4.431*j),(.431,4.486,.218))
        finish(w,"chapel-end",root)

# Assembly: glory_front
def sacrament(j,w,h):
    seed=[184+j*78]
    s=skin()
    # Shallow setbacks from the structural wall. Two leaves, cast lettering
    # in relief, and the projecting A and G grips on the main bronze door.
    for d in (-1,1):
        box(s,"oxide-bronze",(d*w*.25,.0,h*.5),(w*.5-.012,.129,h),bevel=.014)
        box(s,"blackened",(d*w*.25,.087,h*.5),(w*.5-.008,.042,h))
        for i in range(int(h*11)):
            x=.012
            z=i*.091
            while x<w*.5-.076:
                t=min(sample(seed,.016,.139),w*.5-.041-x)
                b=sample(seed,.024,.058)
                box(s,"leads" if sample(seed)<.417 else "oxide-bronze",(d*(x+t*.5),-.071,z+.062),(t,.026,b))
                x+=t+.014
    if j==0:
        for i,word in enumerate(["PARE","NOSTRE","QUE","ESTEU","EN","EL_CEL","SIGUI","SANTIFICAT","EL_VOSTRE_NOM",
                               "VINGUI_A_NOSALTRES","EL_VOSTRE_REGNE","FACIS_LA","VOSTRA","VOLUNTAT","AIXI_A_LA","TERRA","COM_ES_FA","AL_CEL"]):
            p=pt(.0,-.119,h-.176-i*.25)
            lettering(s,"oxide-bronze",word,p,X,Z,.171,.097,1.013)
        for d in (-1,1):
            p=pt(d*.36,-.23,.982)
            lettering(s,"golden","A" if d<0 else "G",p,X,Z,.247,.1)
            rod(s,"golden",p,p+.184*Y,.041)
    else:
        for d in (-1,1):
            p=pt(.107*d,-.162,1.115)
            tube(s,"brass-trim",[p+pt(0,.077,-.132),p-Z*.154,p+Z*.154,p+pt(0,.077,.156)],.021)
    for d in (-1,1):
        beam(s,"sillar1",pt(d*(w*.5+.183),-.023,0),pt(d*(w*.5+.183),-.023,h+.404),.353,.375)
    box(s,"sillar2",(0,.0,h+.296),(w+.728,.415,.596),bevel=.031)
    return s

def glory_front(root):
    palette()
    g=node("glory-front",root,(0,-53.821,0))
    s=skin()
    seed=[905]
    # Enclosure visible from Carrer de Mallorca. The future four spires,
    # grand entrance staircase and Gaudí's proposed narthex are not there.
    for d in (-1,1):
        box(s,"sillar2",(d*13.554,1.174,15.019),(18.74,.579,30.281))
        box(s,"sillar0",(d*6.507,1.177,37.66),(4.824,.623,15.412))
        for j in range(5):
            w=[4.012,3.174,4.014,3.678,3.839][j]
            x=[6.138,9.728,13.305,17.151,20.895][j]
            r=[3.41,1.68,3.157,2.082,1.294][j]
            t=53.418 if j==0 else (35.561 if j<3 else 30.78)
            if j==1: t=39.733
            for i in range(ceil(t/.528)):
                z=i*.528
                f=max(0,(z-t+4.963)/4.963)
                left=pt(d*(x-.5*w-.053),.931-r*(1-f)*(.447 if j%2 else .915),z)
                right=pt(d*(x+.5*w+.053),.931-r*(1-f)*(.923 if j%2 else .417),z)
                if not (z<5.6):
                    v=left.lerp(right,.436+.251*(i%3)/3)
                    for A,B in [(left,v),(v,right)]:
                        prism(s,tint("sillar",seed),[(p.x,p.y) for p in [A,B,B+Y*.603,A+Y*.603][::d]],z,z+.524)
                    for P in (left,right):
                        box(s,tint("sillar",seed),(P.x,(P.y+1.106)*.5,z+.261),(.137,1.106-P.y,.529))
                if i==ceil(t/.528)-1:
                    box(s,"soffit",(x*d,.613,z+.496),(w+.083,2.221,.22))
            for x1,z1 in [(6.039,27.611),(13.43,15.406),(20.233,16.126)]:
                if abs(x1-x)<1:
                    y=-1.369 if j<3 else -.236
                    p=pt(x*d,y,z1)
                    pts=[p-.532*X,p-.532*X+2.336*Z,p+Z*2.647,p+.532*X+2.336*Z,p+.532*X]
                    solid(s,"cavity",pts[::-1])
                    loop(s,"sillar3",pts,.126,7)
                    box(s,"sillar4",p+pt(0,-.091,1.067),(.734,.222,2.115))
        # Roof gussets where the last folded vault stops at the unfinished face.
        pts=[(7.49,29.811),(23.084,29.823),(18.98,32.786),(8.235,35.803)]
        rows3(s,"sillar2",pt(0,.941,0),X,Z,[(x*d,z) for x,z in pts[::d]],.538)
        pts=[(0,45.1),(8.481,45.1),(4.924,50.88),(0,56.461)]
        rows3(s,"sillar3",pt(0,1.04,0),X,Z,[(x*d,z) for x,z in pts[::d]],.273)
        for z,h in [(6.739,17.121),(23.611,29.91),(30.67,43.798)]:
            drum(s,"shell3",.47,z,h,24,(d*4.112,-.531,0))
            ring(s,"satin",.442,h,.116,24,8,(d*4.112,-.531,0))
    rect(s,"sillar2",-22.732,.451,-.153,22.732,1.46,6.812)
    # Turquoise glazing steps back at the splayed mullions. The white
    # lining is visible through the tall west-end opening behind the choir.
    for j,(z,t) in enumerate([(6.746,17.083),(17.344,29.541),(29.872,43.618)]):
        path=[(-4.294,.611),(-3.166,-.515),(3.166,-.515),(4.294,.611)]
        for i,((x1,y1),(x2,y2)) in enumerate(zip(path,path[1:])):
            nu=4 if i==1 else 1
            nv=[7,9,11][j]
            A=pt(x1,y1,z)
            B=pt(x2,y2,z)
            h=(t-z)
            for q in range(nu+1):
                P=A.lerp(B,q/nu)
                beam(s,"inox",P,P+Z*h,.094)
                beam(s,"inox",P+Y*.096,P+Y*.096+Z*h,.076)
                if q==nu: continue
                Q=A.lerp(B,(q+1)/nu)
                for r in range(nv):
                    U=P+Z*h*r/nv
                    V=Q+Z*h*r/nv
                    solid(s,"cross-light",[U,V,V+Z*h/nv,U+Z*h/nv])
                    solid(s,"frosted",[p+Y*.067 for p in [U,V,V+Z*h/nv,U+Z*h/nv]])
            for k in range(nv+1):
                p=Z*(k*h/nv)
                beam(s,"anodised",A+p,B+p,.087)
                beam(s,"anodised",A+p+Y*.096,B+p+Y*.096,.071)
            for p,k in [(A,B),(A+Z*h,B+Z*h)]: beam(s,"travertine",p,k,.341,.419)
        for d in (-1,1):
            p=pt(0,-.672,z)
            for v in range(7):
                A=p+X*d*v*.579
                B=p+X*d*(v+1)*.579
                H=Z*(.366+.671*(.5+.5*cos(v*pi/2)))
                solid(s,"sillar2",[A,B,B+H,A+H][::d])
                taper(s,"satin",[A+H,B+H],.058,.064)
        box(s,"shell1",(0,.42,t+.061),(8.392,2.313,.382))
    box(s,"travertine",(0,.494,44.832),(8.264,1.537,2.304))
    # Inner surfaces above the temporary choir.
    for d in (-1,1):
        for x in (5.219,7.752,11.378,15.023,18.783,22.162):
            r=pt(d*x,1.503,.012)
            z=42.96 if x<8 else 26.049
            taper(s,"shell2",[r,pt(x*d,1.553,z)],.382,.213)
    finish(s,"mallorca",g)
    for j in range(-3,4):
        x=(0,6.551,12.147,18.234)[abs(j)]*(-1 if j<0 else 1)
        w=5 if j==0 else (2.914 if abs(j)<3 else 2.343)
        door=finish(sacrament(j,w,4.7 if j==0 else 4.187),"eucharist" if not j else "sacrament",g,(x,.123,0))
        # Interior bronze face of the same pair, above the threshold.
        repeat(door,g,(x,1.562,0),pi,name="inside-leaf")
    s=skin()
    for j in range(16):
        z=j*.479
        drum(s,tint("sillar",seed),.928,z-.003,z+.469,48,bevel=.014)
    for i in range(32):
        a=i*pi/16
        p=pol(a,.826,7.616)
        rod(s,"rust",p,p+Z*2.296,.022,7)
    for i in range(13): ring(s,"rust",.831,7.681+i*.174,.014,32,6)
    for j,x in enumerate([-19.37,-14.81,-10.017,-4.537,4.537,10.017,14.81,19.37]):
        p=pt(x,-6.367,0)
        if not j: pier=finish(s,"beatitude",g,p)
        else: repeat(pier,g,p)
    s=skin()
    rect(s,"soffit",-22.515,-7.64,GRADE,22.515,.587,-.094)
    rect(s,"precast",-22.515,-7.64,-.11,22.515,.587,0)
    box(s,"soffit",(0,.03,53.967),(8.736,1.9,.197))
    finish(s,"narthex-base",g)

# Assembly: transepts
def apse_rose(s,p,r,warm,seed,n):
    for k in range(3):
        loop(s,"sillar3" if k==1 else "satin",[p+pt((r+.098*k)*cos(a),.044*k,(r+.098*k)*sin(a))
                        for a in circle(0,tau,64)[:-1]],.106,8)
    for i in range(n):
        a=tau*i/n
        q=pt(cos(a),0,sin(a))
        b=pt(-sin(a),0,cos(a))
        start=p+q*.233*r
        tip=p+q*.967*r
        path=[start,p+q*.594*r+b*r*.128,p+q*r*.834+b*.133*r,tip,
              p+q*r*.834-b*.133*r,p+q*.594*r-b*r*.128,start]
        loop(s,"whiting",[Vector(u) for u in curve(path,5)[:-1]],.038*r)
        for j in range(7):
            t=j/7
            fac=sin(t*pi)**.766
            center=start.lerp(tip,t)
            if j: beam(s,"leads",center-.103*fac*r*b,center+.103*fac*r*b,.014)
            lamp="vidre"+str((j+3*i)%6+(6 if warm else 0))
            if not j:
                bead(s,lamp,start,.061*r,6)
            else:
                f=center+q*r*.053
                solid(s,lamp,[center,f+.109*fac*r*b,center+q*r*.105,f-.109*fac*r*b])
        rod(s,"sillar2",p+q*.21*r,p+q*.863*r,.037)
    stained(s,p-.113*Y,r,r,warm,seed)
    oculus(s,p-.164*Y,r,r,"lancet")
    stained(s,p+Y*.055,.21*r,.21*r,warm,seed)
    rosette(s,"gilt",p+.124*Y,-X,Z,9,.191*r,.079*r,.054)

def transepts(root):
    palette()
    for west in [True,False]:
        az=-pi/2 if west else pi/2
        g=node("sardenya" if west else "marina",root,az=az)
        s=skin()
        seed=[56 if west else 169]
        # Vertical end walls. The belfry staircases live inside the
        # projecting piers, the stained-glass choir on the reverse face.
        rect(s,"shell1",-7.553,-31.627,0,7.553,-29.717,45.179)
        for d in (-1,1):
            box(s,"sillar3",(11.735*d,-31.037,14.982),(9.31,2.551,30.209))
            box(s,"honey0",(16.77*d,-30.509,14.161),(4.202,2.43,28.419))
            # Short thickened chamfered cheeks flanking the doors.
            for i in range(49):
                z=i*.546
                x=16.154*d
                box(s,tint("honey" if west else "old",seed),(x,-33.675,z+.268),(3.711,3.729,.541),d*.17)
            # Finish the narrow flank behind each return gable.
            box(s,"sillar3",(16.657*d,-26.34,15.116),(2.761,7.614,30.31))
            for j in range(4):
                p=pt((9.077+2.283*j)*d,-29.376,16.07)
                rod(s,"satin",p,p+Z*10.73,.215,10)
                for side in (-1,1):
                    tube(s,"satin",[p+Z*5.1,p+pt(.349*side,0,8.58),p+pt(1.12*side,0,9.811)],.112,8)
            # Rare clear bays at the transept ends.
            for j in range(3):
                p=pt(d*(10.218+2.283*j),-29.374,21.112)
                stained(s,p,.662,4.357,west,seed,True)
                loop(s,"whiting",[p+pt(.712*sin(a),0,4.392*cos(a)) for a in circle(0,tau,28)[:-1]],.097)
        for i in range(31):
            x=(i-15)*.508
            h=55.3 if west else 50.269
            y=h-(h-45.007)*abs(x/7.784)
            z=45.01
            r=34.46 if west else 33.47
            box(s,"honey1" if west else "old3",(x,-(29.6+r)*.5,(z+y)*.5),(.514,r-29.6,y-z))
            beam(s,"sillar2",(x,-29.556,y),(x,-r,y),.594,.179)
        if west:
            oculus(s,pt(0,-34.564,45),2.357,4.147,"vision")
            loop(s,"satin",[pt(2.377*cos(a),-34.663,45+4.235*sin(a)) for a in circle(0,tau,42)[:-1]],.223)
        for d in (-1,1):
            x=d*7.784
            h=55.3 if west else 50.269
            for r in (29.553,34.568 if west else 33.631):
                beam(s,"whiting",pt(x,-r,45.041),pt(0,-r,h),.644,.486,up=Y)
        # A pale central arcade. Limit the end of the choir to the
        # balcony itself, so both lower tiers can be seen from the floor.
        for d in (-1,1):
            x=d*6.77
            p=pt(x,-29.782,0)
            turn(s,"satin",[(1.722,0),(1.718,6.8),(2.306,7.581),(2.621,7.86),
                  (2.419,8.23),(2.113,8.73),(2.106,13.825),(2.47,14.214),(2.181,14.769),
                  (1.917,15.12),(1.836,21.337),(2.41,22.781),(2.418,23.614),(1.84,24.10),
                  (1.264,29.247),(1.244,36.395),(1.928,42.562)],24,p,smooth=False)
            for z,r in [(7.361,2.211),(7.697,2.47),(7.998,2.603),(14.282,2.444),(23.19,2.399)]:
                ring(s,"sillar0",r,z,.116,32,8,p)
                for j in range(-4,5):
                    a=pi+j*.24
                    taper(s,"satin",[p+pol(a,r-.566,z-1.03),p+pol(a,r+.072,z-.068)],.143,.173,7)
            for z,r in [(8.278,2.072),(14.889,1.889),(23.718,1.78)]:
                box(s,"shade",p+pt(0,r,z+.71),(.588,.238,1.393))
                for j in (-1,1):
                    box(s,"shell2",p+pt(.345*j,r,z+.713),(.097,.238,1.506))
                box(s,"travertine",p+pt(0,r,z+1.461),(.881,.27,.154))
        for d in (-1,1):
            p=pt(d*1.687,-29.617,0)
            box(s,"oxide-bronze",p+Z*3.127,(3.134,.201,6.323))
            for i in range(2):
                for j in range(4):
                    c=p+pt((i-.5)*1.51,.145,.713+j*1.464)
                    box(s,"warm-glass" if west else "opal",c,(1.468,.045,1.414))
            rod(s,"gilt",p+.227*Y+Z*.943,p+.227*Y+Z*1.62,.027)
            for j in (-1,1):
                box(s,"satin",p+pt(1.665*j,.027,3.655),(.211,.712,7.313))
            for i in range(6):
                c=p+pt((i-2.5)*.45,.119,6.472)
                bead(s,"sillar2",c,.257)
            for j in (-1,0,1):
                q=p+pt(.732*j,.057,10.453)
                stained(s,q,.302,1.334,west,seed)
                loop(s,"satin",[q+pt(.373*cos(a),0,1.413*sin(a)) for a in circle(0,tau,28)[:-1]],.094)
            apse_rose(s,p+pt(-.165*d,.168,12.994),.721,west,seed,8)
        apse_rose(s,pt(0,-29.462,15.9),1.559,west,seed,12)
        for z,w in [(7.38,3.981),(8.071,3.86),(11.758,3.457),(23.17,7.4)]:
            box(s,"satin",(0,-29.175,z),(2*w,1.283,.364))
            for i in range(11):
                p=pt((i-5)*w*.173,-28.565,z)
                beam(s,"sillar3",p,p+pt(0,-1.029,-1.021),.294)
        # Two upper windows, smaller rosettes and the large stained rose.
        for d in (-1,1):
            x=2.041*d
            for j in (-1,1):
                u=x+j*.929
                p=pt(u,-29.546,27.991)
                stained(s,p,.781,2.741,west,seed)
                loop(s,"satin",[p+pt(.836*cos(a),0,2.818*sin(a)) for a in circle(0,tau,40)[:-1]],.113)
            apse_rose(s,pt(x,-29.382,32.241),1.62,west,seed,10)
        apse_rose(s,pt(0,-29.297,38.079),3.026,west,seed,16)
        for j in range(10):
            x=(j-4.5)*1.048
            p=pt(x,-28.593,23.361)
            box(s,"satin",p+Z*.651,(.167,.53,1.321))
            beam(s,"travertine",p+Z*1.352,p+Z*1.352+X*1.048,.579,.264)
            if j<9: tube(s,"shell2",[p+.716*Z,p+.287*X+Z*1.277,p+X*.801+Z*1.277,p+X*1.048+Z*.716],.134,7)
        finish(s,"passion-lights" if west else "nativity-lights",g)

# Assembly: saddle_roofs
def saddle_roofs(root):
    palette()
    seed=[372]
    # Four transept gables return at right angles to the nave. Slate valley
    # channels follow the folds and do not cross the skylight apertures.
    s=skin()
    for i in range(42):
        t=i/42
        edge=pt(-3.737,0,29.984).lerp(pt(0,0,40.992),t)
        mid=pt(3.737,0,29.984).lerp(pt(0,0,40.992),t)
        for side,P in [(-1,edge),(1,mid)]:
            Q=P+pt(-side*3.737/42,0,11.008/42)
            solid(s,tint("sillar",seed),[P,Q,Q+Y*4.39,P+Y*4.39][::-side])
            beam(s,"sillar4",P,P+Y*4.44,.046)
        if i==41:
            solid(s,"sillar1",[edge,mid,pt(0,0,40.992)])
        else:
            solid(s,tint("sillar",seed),[edge,mid,mid+pt(-3.737/42,0,11.008/42),edge+pt(3.737/42,0,11.008/42)])
    box(s,"travertine",(0,.57,26.596),(7.5,1.14,7.154))
    for j in range(-2,3):
        p=pt(1.343*j,-.024,26.281)
        w=.543
        h=2.17
        pts=[p+pt(cos(a)*w,0,sin(a)*h) for a in circle(0,tau,32)[:-1]]
        solid(s,"lancet",pts)
        loop(s,"satin",pts,.142)
    points=[pt(-1.88,-.052,30.135),pt(1.88,-.052,30.135),pt(0,-.052,37.561)]
    solid(s,"vision",points)
    loop(s,"whiting",points,.177)
    for j in range(7):
        t=j/7
        beam(s,"inox",points[0].lerp(points[2],t),points[1].lerp(points[2],t),.079)
    for d in (-1,1):
        beam(s,"satin",pt(3.691*d,-.039,29.974),pt(0,-.039,40.963),.435,.395,up=Y)
        for j in range(15):
            p=pt(d*3.69,-.04,29.983).lerp(pt(0,-.121,40.992),j/15)
            bead(s,"sillar0",p-Y*.268,.136)
    turn(s,"travertine",[(.19,40.217),(.377,41.057),(.394,41.245),(.139,41.523),(.0,41.943)],12)
    oval(s,"orange",(0,0,41.816),(.395,.395,.654),14,10,.193)
    first=finish(s,"transept-gable",root,(26.25,-18.8,0))
    for d in (-1,1):
        if d>0: repeat(first,root,(-26.25,-18.8,0))
        repeat(first,root,(26.25*d,18.8,0),pi)
    # The high east and west roses are set between triangular, stone
    # ventilators. Hyperbolic folds are subdivided along both generators.
    s=skin()
    for d in (-1,1):
        for j in (0,1):
            v=Y
            u=X*d
            r=15.014+j*7.5
            hi=54.792 if j else 51.78
            P=u*(r+3.75)
            T=P+Z*hi
            for sign in (-1,1):
                W=T+sign*7.52*v
                A=P-3.756*u+v*7.525*sign+Z*45.06
                B=P+3.756*u+v*7.525*sign+Z*45.06
                solid(s,"sillar3",[A,B,W][::-sign*d])
                for vertex in (A,B):
                    beam(s,"satin",vertex,W,.434,.382)
                corner=W-Z*(hi-45.53)-u*1.789
                pts=[corner,corner+3.578*u,pt(W.x,W.y,hi-1.922)]
                solid(s,"vision",[p+v*sign*.051 for p in pts][::-sign*d])
                loop(s,"whiting",pts,.214)
                for k in range(12):
                    t=k/12
                    t1=(k+1)/12
                    for h in range(12):
                        points=[]
                        for x,y in [(t,h),(t1,h),(t1,h+1),(t,h+1)]:
                            p=A.lerp(B,x)
                            q=p.lerp(W,(1-abs(2*x-1)))
                            edge=q-v*sign*7.526*(y/12)
                            edge.z+=(1.06+4.592*abs(2*x-1))*y/12
                            points.append(edge)
                        solid(s,tint("shell",seed),points[::-sign*d])
                        if k%2==1: beam(s,"ragstone",points[0],points[3],.029)
                oval(s,"honey3",W,(.321,.334,.489),12,7,.14)
        # Clerestory rose and high openings seen in oblique views behind
        # the nave. Both sides receive a continuous inner lining.
        for sign in (-1,1):
            for j in (0,1):
                center=pt(d*(18.835+7.515*j),7.459*sign,35.31)
                p=center+Y*sign*.907
                for i in range(-2,3):
                    c=p+X*1.163*i
                    pts=[c+pt(.416*cos(t),0,3.892*sin(t)) for t in circle(0,tau,32)[:-1]]
                    solid(s,"vision",pts[::(-sign)])
                    loop(s,"satin",pts,.176)
                    pts=[pt(v.x,7.471*sign,v.z) for v in pts]
                    solid(s,"frosted",pts[::sign])
                    loop(s,"shell2",pts,.136)
                c=p+Z*6.837
                pts=[c+pt(1.043*cos(t),0,1.31*sin(t)) for t in circle(0,tau,32)[:-1]]
                solid(s,"vision",pts[::(-sign)])
                loop(s,"whiting",pts,.238)
                for i in range(12):
                    a=i*pi/6
                    A=c+pt(sin(a)*1.162,0,cos(a)*1.481)
                    B=c+pt(sin(a)*1.637,.184*sign,cos(a)*2.125)
                    taper(s,"satin",[A,B],.273,.066,6)
        # Two narrow valleys between the evangelists and the last nave gable.
        box(s,"sillar0",(d*11.073,-14.486,37.637),(6.848,1.233,15.211))
        box(s,"sillar1",(d*10.529,-11.203,45.213),(6.197,8.194,.727))
        box(s,"shell1",(d*3.75,-11.323,49.127),(7.525,7.673,7.461))
        for j in range(9):
            x=d*(j+.5)*.875
            h=56.75-j*.641
            z=52.778
            if h>z: box(s,"sillar3",(x,-11.447,.5*(h+z)),(.889,7.198,h-z))
        # Replace a bare gap at the South end below the clerestory.
        for j in range(6):
            p=pt(7.601*d,-14.391+1.254*j,34.013)
            pts=[p+pt(0,.379*cos(t),3.467*sin(t)) for t in circle(0,tau,25)[:-1]]
            solid(s,"opal",pts)
            loop(s,"shell2",pts,.097)
    finish(s,"crossing-folds",root)

# Assembly: portico
def portico(root):
    palette()
    g=node("lower-narthex",root,az=-pi/2)
    seed=[853063]
    s=skin()
    # Three doorways cut into the sloping recessed wall between the bells.
    # Local radial dimensions are measured towards Carrer de Sardenya.
    for d in (-1,1):
        side=[(0,36.1),(4.121,37.54),(6.918,41.416),(9.351,38.561),(11.374,35.164),
              (13.797,37.325),(15.112,39.482),(18.938,35.47)]
        for i in range(len(side)-1):
            x1,y1=side[i]
            x2,y2=side[i+1]
            def path(q,z,r=0):
                x=x1+(x2-x1)*q
                y=y1+(y2-y1)*q
                y+=(.98+1.345*cos(x*.7))*z/46
                return pt(x*d,-y-r,z)
            for j in range(63):
                lo=.486*j
                hi=(j+1)*.486
                lift=30.063-abs(x1)*.573
                if lo>lift+2: continue
                n=5 if i==0 else 4
                for k in range(n):
                    a,b=(k+(j%2)*.21)/n,(k+1+(j%2)*.21)/n
                    if k==0: a=0
                    if k==n-1: b=1
                    t=sample(seed,-.013,.021)
                    pts=[path(a,lo,t),path(b,lo,t),path(b,hi,t),path(a,hi,t)]
                    solid(s,tint("sillarw",seed),pts[::d])
                solid(s,"honey5",[path(0,lo,-.021),path(1,lo,-.021),path(1,hi,-.021),path(0,hi,-.021)][::d])
        # A ridged diaphragm underneath, joining the earlier wall.
        outline=[(x*d,-r+.056) for x,r in side]+[(18.86*d,-31.272),(0,-31.272)]
        prism(s,"honey3",outline[::d],-.073,18.921)
        prism(s,"honey4",[(x,y) for x,y in [(0,-36.1),(d*3.911,-37.538),(d*4.756,-31.178),(0,-31.178)]][::d],
              17.651,36.436)
    # Recessed cheek across the central crossing above the reliefs.
    rect(s,"sillarw1",-4.02,-38.043,22.353,4.023,-32.43,30.309)
    for i in range(9):
        z=22.513+i*.87
        box(s,"honey0",(0,-38.036,z),(7.718,.037,.031))
    # Above the central opening is the bare tracery around the Resurrection.
    oculus(s,pt(0,-36.467,36.839),2.9,6.94,"vision",48)
    loop(s,"sillar2",[pt(2.941*cos(a),-36.566,36.84+6.988*sin(a)) for a in circle(0,tau,48)[:-1]],.233)
    for i in range(8):
        x=(i-3.5)*.657
        box(s,"anodised",(x,-36.531,36.77),(.053,.09,9.99 if abs(x)>2 else 12.578))
    for j in range(19):
        z=36.819+(j-9)*.717
        w=2.831*sqrt(1-((z-36.819)/6.943)**2)
        box(s,"leads",(0,-36.558,z),(2*w,.053,.047))
    finish(s,"bare-stone",g)
    # Flared bases taper into six leaning, faceted piers. The outermost
    # springings on both sides are set back from the central pair.
    for d in (-1,1):
        for i,(x0,x2,L,R,r0,r1) in enumerate([
            (7.514,4.54,.0,7.012,48.12,44.6),
            (14.451,10.478,7.012,13.478,45.841,43.81),
            (20.756,16.182,13.478,20.013,43.648,42.06)]):
            s=skin()
            top=30.711-x2*.661
            def rib(z,w):
                t=z/top
                x=(x0*(1-t)+x2*t)
                r=r0*(1-t)+r1*t
                base=pt(x*d,-r,z)
                return [base+pt(u*w*d,v,0) for u,v in [(-1.12,.667),(-.649,-.538),
                 (-.091,-.881),(.194,-.812),(.69,-.505),(1.09,.699),(.45,2.39),(-.31,2.494)][::d]]
            for j in range(43):
                z=top*j*.77/43
                f=z/top
                t=(j+1)*.77/43
                def width(q):
                    return .697+.667*exp(-q*8)+.242*(q-.292)**2
                loft(s,tint("sillarw",seed),[rib(z,width(f)),rib(top*t,width(t))],
                     smooth=False,caps=j==0)
            tip=rib(top*.77,width(.77))
            end=[pt(x*d,-r,30.32-x*.665) for x,r in [(L,42.183),(L,44.388-i*.947),
                 (L+.45,45.487-i*.992),(R-.45,45.168-i*.989),(R,44.171-i*.983),
                 (R,42.789-i*.942),(R,36.8),(L,36.896)][::d]]
            for j in range(32):
                def at(k):
                    q=k/32
                    # Let the branch splay late and curve up under the arch.
                    row=[]
                    for p,t in zip(tip,end):
                        a=p.lerp(t,q)
                        a.x=p.x+(t.x-p.x)*q**1.844
                        a.y+=.334*sin(q*pi)
                        a.z+=1.138*sin(q*pi)
                        row.append(a)
                    return row
                loft(s,tint("sillarw",seed),[at(j),at(j+1)],smooth=False)
            # Extra arris over the spine between each leg and its fork.
            beam(s,"travertine",rib(0,1.096)[2 if d>0 else -3],tip[2 if d>0 else -3],.121)
            finish(s,"inclined-pier",g)
    # Raking bottom edge of the second narthex. The structure behind
    # the louvres is recessed by over three metres, not a painted frieze.
    s=skin()
    for d in (-1,1):
        def loc(x,r,z=0):
            return pt(x*d,-r+.14*x,z-.662*x)
        for j in range(40):
            a=j*.507
            b=a+.508
            rings=[[loc(x,r,z) for r,z in [(37.06,30.06),(44.49,30.06),(45.701,30.197),
                    (45.701,30.55),(45.432,30.914),(37.06,30.914)][::-d]] for x in (a,b)]
            loft(s,"shell3" if j%3==0 else "granodiorite",rings,smooth=False,caps=True)
            if j>=34: continue
            pts=[[loc(x,r,z) for r,z in [(35.121,30.236),(41.191,30.262),
                  (41.071,40.959-.266*x),(35.951,40.951-.266*x)][::-d]] for x in (a,b)]
            if a>2.448: loft(s,tint("sillar",seed),pts,smooth=False,caps=True)
        for j,text1 in enumerate(["ABRAHAM","MOISES","ELIES","ISAIAS","JEREMIES","DAVID","JOEL"]):
            x=4.91+(j%3)*3.38
            p=loc(x,41.266,32.273+(j//3)*1.075)
            lettering(s,"joint",text1,p,X,Z,.47,.039,.86)
    finish(s,"prophets-gallery",g)
    # The eighteen bone-like colonnette bases widen at each end.
    for d in (-1,1):
        for j in range(9):
            x=.953+j*2.047
            low=30.494-x*.662
            high=41.127-x*.902
            def bone(t,q):
                x1=x*(1-.064*t)
                h=low+(high-low)*t
                r=44.875-.144*x-.496*t
                return [pt((x1+q*1.169*sin(a))*d,-r-q*.982*cos(a),
                           h-(.665+.292*t)*q*1.169*sin(a)) for a in [i*tau/16 for i in range(16)]][::d]
            s=skin()
            rows=[]
            for i in range(43):
                t=i/42
                w=.259+.837*(1-t)**8+.813*t**7
                rows.append(bone(t,w))
            loft(s,"shell2",rows,smooth=True,caps=True)
            finish(s,"bone-colonnette",g)

# Assembly: pediment
def pediment(root):
    palette()
    g=node("pediment",root,az=-pi/2)
    s=skin()
    phrase="IESVSNAZARENVSREXIVDAEORVM"
    for d in (-1,1):
        # White stone blocks climb in half a helix around each carved prism.
        # A shallow curled return behind each cube gives the crest its teeth.
        for j in range(14):
            x=.628+j*1.248
            z=41.211-.948*x
            p=pt(d*x,-45.441+.147*x,z)
            c=(phrase[12-j] if d<0 else phrase[13+j]) if j<13 else "_"
            rows=[]
            for y,r in [(0,.892),(.136,.963),(.911,1.013),(1.783,.963)]:
                rows.append([p+pt(r*sin(a),y,r*cos(a)) for a in [i*pi/3 for i in range(6)]])
            loft(s,"shell3",rows,smooth=False,caps=True)
            loop(s,"shell2",rows[0],.104,7)
            for i in range(6): beam(s,"shell1",rows[0][i],rows[-1][i],.134)
            if j<13:
                lettering(s,"mosaic",c,p-Y*.172,X,Z,.911,.116)
                lettering(s,"whiting",c,p-Y*.116,X,Z,.911,.123)
            else:
                rosette(s,"satin",p-Y*.119,X,Z,8,.686,.287,.201)
            A=p+pt(.647*d,.14,.704)
            box(s,"shell2",A+pt(0,1.045,.109),(1.223,2.281,1.37),bevel=.032)
            for i in range(13):
                a=i/13
                b=(i+1)/13
                def curl(t,b):
                    return A+pt(d*(b-.5)*1.228,-.161+.61*b*t,.911-1.539*t+.427*b)
                solid(s,"whiting" if j%2 else "shell2",[curl(a,0),curl(a,1),curl(b,1),curl(b,0)][::-d],True)
            P=p+pt(-.565*d,1.123,1.553)
            Q=p+pt(.618*d,1.394,.441)
            beam(s,"shell0",P,Q,.321,1.773)
            beam(s,"shell1",p+pt(0,.844,0),p+pt(0,5.192,.475),1.17,.955)
        # Lion of Judah and sacrificial lamb at the two acroteria.
        P=pt(d*17.49,-41.983,25.542)
        box(s,"shell1",P,(2.813,2.61,.434),bevel=.04)
        oval(s,"shell3",P+Z*.788,(1.068,.468,.417),16,8,.139)
        for n in [-1,1]:
            for q in [-1,1]:
                Q=P+pt(.628*n,.24*q,.721)
                tube(s,"shell3",[Q,Q+pt(.157*n,-.054,.012),Q+pt(.238*n,-.11,-.452)],.164)
        H=P+pt(.831*d,-.184,1.344)
        rod(s,"shell0",P+Z*.821,H,.341,10)
        oval(s,"satin",H,(.478,.418,.451),11,9,.14)
        oval(s,"shell1",H+pt(.113*d,-.291,-.112),(.227,.187,.207),11,7,.07)
        for m in [-1,1]:
            p=H+pt(.183*m,-.369,.036)
            bead(s,"old4",p,.053)
            rod(s,"shell1",p+Y*.222,p+pt(.199*m,.26,.425),.092,8)
        if d<0:
            for i in range(21):
                a=i*tau/21
                q=H+pt(.457*cos(a),.05,.449*sin(a))
                oval(s,"shell0",q,(.208,.324,.268),9,6,.131)
            tube(s,"shell2",[P+Z*.571,P+pt(-d*1.124,0,.694),P+pt(-1.409*d,.09,1.151)],.117)
    finish(s,"inri",g)
    s=skin()
    p=pt(0,-44.105,43.07)
    for i in range(3):
        w=2.884-i*.293
        box(s,"shell0",p+Z*(-.845+.313*i),(w,2.034,.357),bevel=.037)
    for d in (-1,1):
        beam(s,"whiting",p+X*d*.622-Z*.826,p+X*d*1.726-Z*1.047,.699,1.763)
    finish(s,"cross-pedestal",g)
    s=skin()
    # 7.50 m by 4.25 m. Variable order and opposite rotations form a
    # double-twisted shaft and two horizontal arms without a bevel overrun.
    for q,u,v,lim,base in [(Z,X,Y,7.5,O),(X,Y,Z,4.25,pt(-2.125,0,5.199))]:
        rows=[]
        for j in range(73):
            t=j/72
            f=.39*sin(t*pi)
            k=.337+.091*(abs(2*t-1)**8)
            points=[]
            for i in range(32):
                a=tau*i/32
                r=k/max(abs(cos(a+f)),abs(sin(a+f)),abs(cos(a-f)),abs(sin(a-f)))
                points.append(base+q*(lim*t)+r*(u*cos(a)+v*sin(a)))
            rows.append(points)
        loft(s,"shell2",rows,smooth=False,caps=True)
    finish(s,"glory-cross",g,p)
    s=skin()
    for j in (-1,0,1):
        h=2.161-.204*abs(j)
        place_sculpture(s,figure("angel" if j else "pray","satin","shell0"),
                        p+pt(j*1.213,-.667,-.571),j*.278,h)
        rect(s,"satin",1.213*j-.404,-45.242,42.031,j*1.213+.405,-44.025,42.542,.027)
    finish(s,"angels-at-the-cross",g)

# Assembly: stations
def horse(s,P,scale):
    def m(x,y,z): return P+pt(x,y,z)*scale
    for d in (-1,1):
        for j in (-1,1):
            p=m(.44*d,.144*j,.83)
            q=m(.44*d+.24*j,.122*j,.497+.137*(d+j))
            r=m(.53*d-.087*j,.147*j,.029+.132*max(0,j+d))
            tube(s,"sillar0",[p,q,r],[.15*scale,.076*scale,.041*scale],7)
            oval(s,"joint",r,(.073*scale,.059*scale,.045*scale),7,5,.071)
    oval(s,"sillarw4",m(0,0,.796),(.669*scale,.293*scale,.304*scale),12,7,.063)
    tube(s,"sillar0",[m(.383,0,.915),m(.644,0,1.492),m(.986,0,1.188)],
                 [.228*scale,.164*scale,.122*scale],8)
    taper(s,"sillar3",[m(-.497,0,.912),m(-.805,.117,.663),m(-.821,.114,.341)],.127*scale,.045*scale,7)
    for d in (-1,1):
        taper(s,"sillar1",[m(.633,.076*d,1.488),m(.619,.09*d,1.727)],.071*scale,.019*scale,6)
        bead(s,"joint-old",m(.744,d*.127,1.434),.024*scale,6)
    place_sculpture(s,figure("soldier","sillar5","joint",True),m(.012,0,.854),.823,1.143*scale)

def stations(root):
    palette()
    seed=[592]
    g=node("stations",root,az=-pi/2)
    s=skin()
    # Gospel doors. Cast bronze tablets with raised rows, bronze trim
    # and the striped column between them.
    for center,r,w,h in [(-11.372,38.503,3.521,6.279),(0,38.034,7.317,7.472),(11.372,38.503,3.521,6.279)]:
        p=pt(center,-r,0)
        for d in (-1,1):
            x=center+w*.25*d
            box(s,"blackened",(x,-r,h*.5),(w*.499,.261,h))
            panel=w*.405
            box(s,"oxide-bronze",(x,-r-.153,h*.368),(panel,.058,h*.723),bevel=.023)
            for j in range(38 if not center else 31):
                z=.17+j*.134
                m=-panel*.48
                while m<panel*.461:
                    l=min(sample(seed,.051,.176),panel*.492-m)
                    k="golden" if sample(seed)<.013 else "leads" if sample(seed)>.6 else "oxide-bronze"
                    box(s,k,(x+m+.5*l,-r-.196,z),(l,.042,.085))
                    m+=l+.023
            box(s,"lancet",(x,-r-.158,h*.864),(w*.489,.119,.22*h))
            rod(s,"brass",p+pt(.204*d,-.309,1.04),p+pt(.204*d,-.309,1.716),.056,9)
            U=p+pt(w*.5*d,0,0)
            loft(s,"sillarw1",[[U+pt(a*d,b,z) for a,b in [(-.078,-.098),(.161,-.24),(.682,1.64),(-.21,1.891)][::d]]
                               for z in (-.018,h+.145)],smooth=False,caps=True)
        A=p+Z*h
        poly=[A+X*w*.52,A+pt(0,0,.662),A-X*.52*w]
        loft(s,"sillarw3",[poly,[q+Y*1.914 for q in poly]],smooth=False,caps=True)
    for i in range(13):
        z=7.306*i/13
        box(s,"honey0" if i%2 else "sillarw0",(0,-38.249,z+.276),(1.029,.774,.549),bevel=.026)
    box(s,"joint",(0,-38.224,7.399),(1.192,.943,.926))
    for j in [-1,1]: beam(s,"gilt",(-.454,-38.712,7.399-j*.392),(.454,-38.712,7.399+j*.392),.055)
    # The central suffering figure, on the freestanding scourging post.
    drum(s,"slatestone",.641,0,.227,8,(0,-40.885,0))
    drum(s,"sillar1",.281,.227,3.377,10,(0,-40.885,0))
    place_sculpture(s,figure("mourn","sillarw5","sillar3",True,True),pt(0,-41.318,.211),.122,2.271)
    finish(s,"gospel-doors",g)
    # The diagonal sequence climbs from the Last Supper/Soldiers via
    # Veronica towards the projecting Christ. The reliefs are studies of
    # silhouette and gesture. Their iconographic details are approximate.
    s=skin()
    def balcony(x,r,z,w,back=2.91):
        P=pt(x,-r,z)
        a=P-X*w*.5
        b=P+X*w*.5
        front=P-Y*.51
        rear=P+Y*back
        A=a+Y*back
        B=b+Y*back
        ledge=[a,front,b,B,A]
        prism(s,"sillarw4",[(q.x,q.y) for q in ledge],z-.127,z)
        for u,v in zip(ledge[-1:]+ledge[:-1],ledge):
            solid(s,"sillarw5" if u.x<x else "sillarw0",[u-Z*.127,rear-Z*1.512,v-Z*.127])
    # Ledges on the two outer wings and the inner main wall.
    for d in (-1,1):
        balcony(d*6.352,42.425,3.791,4.299,4.687)
        for j in range(3):
            x=d*6.308+(j-1)*.977
            a=.343*d-j*.162
            f=figure(["bless","point","soldier"][j],"sillarw1","sillarw4",True,j<2,j==0)
            place_sculpture(s,f,pt(x,-42.036-(j==1)*.224,3.837),a,2.55+.237*j)
        balcony(15.97*d,40.518,2.778,4.684,5.151)
        for j in range(5):
            p=pt((14.638+.697*j)*d,-40.101+.154*j,2.802)
            place_sculpture(s,figure("pray" if j%2 else "soldier","sillarw2","honey5",True,j==3),
                          p,-.36*d,2.614+.222*(j%3))
        balcony(10.772*d,40.746,9.071,4.281,5.735)
        if d<0: horse(s,pt(-10.89,-40.051,9.135),1.776)
        else:
            for j in range(3):
                place_sculpture(s,figure(["mourn","bow","point"][j],"sillar0","honey5",True,False,True),
                             pt(9.318+1.117*j,-40.115,9.085),.334-.49*j,2.858)
            beam(s,"honey5",(8.827,-40.699,11.743),(12.6,-40.699,9.081),.264)
        balcony(d*10.381,40.614,14.564,4.711,4.537)
        for j in range(3):
            p=pt((9.134+.985*j)*d,-40.068+.134*j,14.59)
            place_sculpture(s,figure(["adore","bow","staff"][j],"sillarw3","sillar3",True,j==1,j<2),
                           p,-.309*d,2.739)
    balcony(0,40.33,10.676,8.431,4.516)
    for j in range(-3,4):
        a=-.344*j
        p=pt(j*1.061,-40.172+.225*abs(j),10.699)
        pose=["adore","soldier","soldier","pray","staff","bow","point"][j+3]
        place_sculpture(s,figure(pose,"sillarw5","sillar3",True,j==1,j==0),p,a,3.021 if j else 3.437)
        if not j:
            box(s,"sillar1",p+pt(0,-.737,1.694),(1.081,.172,1.511),bevel=.083)
            oval(s,"sillarw2",p+pt(0,-.842,1.708),(.334,.142,.487),8,6,.093)
    beam(s,"honey5",(1.451,-40.89,14.671),(3.976,-40.823,10.892),.322,.351)
    beam(s,"honey2",(1.021,-40.973,12.91),(3.585,-40.815,14.503),.243,.29)
    balcony(0,40.721,16.271,7.79,4.503)
    for j in (-1,1):
        place_sculpture(s,figure("mourn" if j<0 else "pray","sillarw0","sillarw2",True,False,j<0),
                        pt(j*1.664,-39.629,16.298),-.23*j,3.482)
    place_sculpture(s,figure("bow","sillarw4","honey5",True,False,True),pt(-1.038,-40.293,16.292),1.027,2.466)
    finish(s,"passion-frieze",g)
    s=skin()
    statue=skin()
    cristo(statue,"sillar1","sillarw4")
    place_sculpture(s,statue,pt(0,-40.743,16.601),0,5.191)
    # Laminated horizontal steel cross behind the outstretched hands.
    for j in range(8):
        z=21.411+j*.092
        beam(s,"slatestone",(-2.92,-40.156,z),(2.92,-40.156,z),.772,.077)
        beam(s,"leads",(0,-40.029,z),(0,-36.114,z),.732,.088)
    beam(s,"joint",(0,-40.204,16.177),(0,-40.43,22.313),.417,.348)
    finish(s,"passion-crucifix",g)

# Assembly: niches
def niches(root):
    palette()
    seed=[438171]
    for j,west,outer,a,p,H,name,c in bells():
        g=node("apostle-"+name,root,p,a)
        s=skin()
        floor=bell_floors(west,outer)[0]-(3.49 if west else 6.592)
        K="sillar0" if west else "honey1"
        body="sillar2" if west else "honey3"
        r=-ab(0,floor,0,west).y
        t=pt(0,-r-.694,floor)
        turn(s,K,[(.069,-3.673),(.326,-2.017),(.811,-.719),(.963,-.603),(.821,-.467),
             (.966,-.289),(1.028,-.187),(1.029,0),(.0,.034)],9,t,smooth=False)
        for q in range(8):
            a0=q*pi/4
            b=t+pol(a0,.728,-.589)
            beam(s,"honey5" if not west else "shell1",t+pol(a0,.329,-2.34),b,.136)
            if not west: oval(s,"old3",b,(.216,.183,.252),9,5,.163)
        for sign in (-1,1):
            pts=[pt(sign*1.143,0,-.218),pt(sign*.962,.152,3.357),pt(sign*.729,.292,3.996),pt(0,.362,4.908)]
            if not west:
                path=[t+v for v in pts]
                for v in path[:3]: bead(s,K,v,.164,8)
                tube(s,K,path,.121,8)
                for n in range(12):
                    u=pts[0].lerp(pts[1],n/12)
                    p1=t+u+pt(.111*sign,-.02,.083)
                    q=p1+pt(.149*sign,-.165,.277)
                    taper(s,"honey1",[p1,q],.106,.052,6)
            else:
                beam(s,"sillar3",t+pts[1],t+pts[3],.21)
                t1=t+pts[1]+Y*.317
                beam(s,"sillar4",t1,t1-Z*2.323,.115)
        statue=figure(["staff","book","bless","point","staff","book","bless","book"][j],
                      body,K,west,j%4!=3,j==2)
        place_sculpture(s,statue,t-Y*.041,.079 if outer else -.094,3.377 if west else 3.61)
        # Reach the masonry despite the change from diamond to round pier.
        beam(s,"old3" if not west else "sillar3",t-.382*Z,t+Y*1.993-Z*.379,.69,.614)
        if not west:
            turn(s,"old5",[(.112,3.922),(1.173,4.03),(1.246,4.233),(.698,4.827),(.266,6.018),
                 (.258,6.538),(.018,6.842)],8,t,smooth=False)
            for m in range(8):
                b=m*pi/4
                taper(s,"honey1",[t+pol(b,1.207,4.172),t+pol(b,.188,6.281)],.116,.066)
        else:
            P=t+pt(0,-.19,4.571)
            rod(s,K,P,P+Y*1.28,.733,8)
            lettering(s,"golden",c,P-.038*Y,X,Z,.68,.107)
        finish(s,"apostle-statue",g)

# Assembly: caves
def cave(s,i,seed):
    # Separate local depth fields for the three recesses. Centreline returns
    # farther into the portal near the entrance, producing a walkable porch.
    cx=12.619*i
    w=5.298 if i else 7.324
    height=22.527 if i else 33.49
    behind=34.721 if i else 36.246
    radius=40.27 if i else 42.255
    def rim(t):
        return w*(1-.139*t-.861*t**2.28)
    def depth(x,t):
        return radius-2.117*t*t-.421*x*x-.361*t+.221*sin(5.629*x+12.1*t)*(1-t)
    def W(d,t,u):
        a=rim(t)*d
        x=a*(.638+.362*u)
        z=t*height-(1-u)*(t*4.35)
        y=behind+abs(x)*.166+u*(depth(d,t)-behind-abs(x)*.166)
        z+=.161*sin(t*22+u*14)*(1-t)*u
        y+=.184*sin(u*7.576+t*12.178)*u*t
        return pt(cx+x,-y,z)
    # Flank, bevel and drip edge of each vaulted leaf.
    for d in (-1,1):
        n=63
        tube(s,"honey1",[W(d,j/n,1) for j in range(n+1)],.457 if i else .509,12)
        for j in range(n):
            t=j/n
            b=(j+1)/n
            for f in range(16):
                p=f/16
                q=(f+1)/16
                P=[W(d,t,p),W(d,t,q),W(d,b,q),W(d,b,p)]
                for k in [1,2]:
                    solid(s,tint("honey" if j%4 else "old",seed),[P[0],P[k],P[k+1]][::-d])
            e=W(d,t,1)
            f=W(d,b,1)
            for u in range(4):
                w1=.256*u
                w2=w1+.256
                a,b1=(pt(.936*d*x,.218*(x-.14)**2,x*.794*t) for x in [w1,w2])
                solid(s,tint("honey",seed),[e+a,e+b1,f+b1,f+a][::d])
            # Broken calyxes and encrusted ridges. Above the springing
            # the dense stone fringe casts an irregular serrated shadow.
            for m in range(7 if i else 12):
                tt=sample(seed,t,(j+1)/n)
                uu=sample(seed,.149,1)
                if tt<.099: continue
                p1=W(d,tt,uu)
                r=sample(seed,.096,.349)
                oval(s,tint("old" if m%3==0 else "honey",seed),p1,
                     (r*.886,r,.61*r+sample(seed,.083,.322)),7,5,.297)
                if m%3==1:
                    q=p1+pt(-.254*d,-.113,-.519)
                    taper(s,"honey3",[p1,q],.172,.016,7)
                    oval(s,"honey2",q,(.091,.101,.143),6,4,.17)
            if t>=.735:
                A=e+pt(-.067*d,-.226,.326)
                length=sample(seed,.447,1.937)*(1 if i else 1.519)
                q=A+pt(-.236*d,-.305,-length)
                tube(s,tint("honey",seed),[A+Z*.341,A,A.lerp(q,.56),q],[.219,.51,.33,.061],9)
                for J in (-1,1):
                    tube(s,"honey3",[A+X*J*.101,q+X*.022*J],[.118,.021],7)
            if j%4==1:
                C=e+pt(.165*d,-.306,.123)
                for m in range(6):
                    a=tau*m/6
                    P=C+pt(.312*cos(a),-.103,.312*sin(a))
                    oval(s,tint("honey",seed),P,(.176,.163,.268),8,5,.14)
                bead(s,"old3",C-Y*.127,.283)
        # Deep masonry cheek centre is hidden by spiral door columns.
        for j in range(13):
            x=cx+d*w*.836
            z=.33+j*.566
            box(s,tint("honey",seed),pt(x,-behind-1.017,z),
                (w*.415,4.271,.56),d*.332,.017)
    # Rich frieze descends to a pointed arch above the recessed lights.
    def crown_z(x):
        return (13.513 if i else 20.799)-(6.012 if i else 10.37)*abs(x)**1.71
    def top_z(x):
        return height*(.78-.512*abs(x)**1.189)
    for j in range(25):
        for k in range(43):
            x=(k+sample(seed,.06,.971))*2/43-1
            z=crown_z(x)+(top_z(x)-crown_z(x))*(j+sample(seed))/25
            r=sample(seed,.089,.494)
            p=pt(cx+x*w*.807,-behind-(radius-behind)*(.447+.29*abs(x))-.776*sin(z*.829+x*.76),z)
            oval(s,tint("honey" if j%4 else "old",seed),p,(r,r*.945,r*1.24),7,5,.273)
            if k%4==3:
                a=sample(seed,0,tau)
                u=pt(cos(a),0,sin(a))
                A=p+u*.476-Y*.372
                tube(s,"honey3",[p,A,A+u*.133-Z*.234],[.14,.091,.047],7)
    for j in range(36):
        a,b=2*j/36-1,2*(j+1)/36-1
        def field(x,t):
            z=crown_z(x)+(top_z(x)-crown_z(x))*t
            return pt(cx+x*w*.806,-behind-(radius-behind)*(.446+.29*abs(x))-.776*sin(z*.829+x*.76)+.208,z)
        for m in range(12):
            P=[field(a,m/12),field(b,m/12),field(b,(m+1)/12),field(a,(m+1)/12)]
            solid(s,tint("old",seed),[P[0],P[1],P[2]])
            solid(s,tint("honey",seed),[P[2],P[3],P[0]])
        for top in (0,1):
            A=field(a,top)
            B=field(b,top)
            beam(s,"honey4",A,B,.329)
            solid(s,"old2",[A,B,B+Y*3.322,A+Y*3.322])
    # Rear skin and stepped foundation of each recess.
    for j in range(42):
        x=(j-20.5)*w/21
        hi=height+1.048-abs(x)*1.491
        box(s,tint("old",seed),(cx+x,-(31.33+behind)*.5,hi*.5),(w*.048,behind-31.33,hi))
        r=behind+.179-.095*(x/w)**2
        box(s,"honey5",(cx+x,-r,hi*.5),(w*.0477,.354,hi))
    # Restrained upper niche beyond the sprinkling of leaf-work.
    bottom=height*.756
    u=w*.264
    p=pt(cx,-behind-.44,bottom)
    pts=[p-X*u,p-X*u+Z*1.681,p+(height-bottom-1.766)*Z,p+X*u+Z*1.681,p+X*u]
    solid(s,"cavity",pts[::-1])
    tube(s,"old5",pts,.206)
    P=pt(cx,-radius+2.918,bottom)
    box(s,"honey4",P+Y*.821,(u*2.146,3.264,.244),bevel=.057)
    person=figure("pray" if i else "bless","honey3","sillar0",False,i<0,i>=0)
    place_sculpture(s,person,P,.161*i,2.631 if i else 3.113)
    for d in (-1,1):
        place_sculpture(s,figure("adore","honey2","old3"),P+pt(d*.792,0,.071),-1.051*d,1.852)

def caves(root):
    palette()
    g=node("nativity-narthex",root,az=pi/2)
    seed=[5555]
    for i in (0,-1,1):
        s=skin()
        cave(s,i,seed)
        finish(s,"charity" if not i else "hope" if i<0 else "faith",g)
    s=skin()
    for d in (-1,1):
        x=7.31*d
        # Each doorway returns to a half-open narrow tower at the corner.
        for i in range(3):
            z=1.518+i*.343
            box(s,"honey0",(x,-40.336,z),(1.637,3.231,.35),bevel=.067)
        x=17.859*d
        box(s,"old5",(x,-36.831,6.127),(1.535,6.398,12.346))
        for j in range(3):
            p=pt(x,-39.157,0)
            turn(s,"honey3" if j==1 else "honey0",[(1.225,10.639+j*.217),(1.236,10.84+j*.217)],12,p,smooth=False)
        for i in range(6):
            p=pt(x,-39.157,0)+pol(i*pi/3,.821)
            taper(s,"honey1",[p+Z*11.138,p+Z*14.687],.133,.086)
        turn(s,"old1",[(1.148,14.517),(.993,14.896),(.371,17.167),(.073,18.261),(.0,18.442)],
                  8,(x,-39.157,0),smooth=False)
        for j in range(17):
            z=14.552+j*.174
            r=1.137-.053*j
            ring(s,"honey0",r,z,.064,10,6,(x,-39.157,0))
        # Thin central return to the upper belfry gallery.
        vertices=[(2.819*d,32.206),(4.166*d,33.991),(2.006*d,44.911),(0,49.202),(0,33.562)]
        rows3(s,"old1",pt(0,-35.317,0),X,Z,vertices[::d],4.214)
    finish(s,"nativity-spandrel",g)

# Assembly: palms
def tortoise(s,P,sea):
    # Separate flippers, neck and low dome with individual scutes.
    L=.896 if sea else .746
    w=.638 if sea else .758
    body=P+Z*.389
    oval(s,"sillarw3",body,(w,L,.385),24,11,.084)
    for i in range(3):
        for j in range(10 if i else 1):
            a=tau*j/10+(i%2)*pi/10
            p=body+pt(w*.34*i*sin(a),-L*.34*i*cos(a),.395-.058*i*i*.5)
            outline=[]
            for k in range(6):
                v=pt(.157*cos(k*pi/3),.197*sin(k*pi/3),-.091)
                outline.append(p+v-.312*v.dot(pol(a))*Z)
            for k in range(6):
                solid(s,"honey5" if (j+i)%2 else "old3",[outline[k-1],outline[k],p])
    for sign in [-1,1]:
        for d in [-1,1]:
            p=P+pt(sign*w*.652,d*.387,.266)
            q=p+pt(sign*(.551 if sea else .247),d*(.468 if sea else .265),-.156)
            tube(s,"honey2",[p,q],[.194,.116 if sea else .182],10)
            oval(s,"sillarw1",q,(.173,.176,.081),10,6,.072)
            for k in (-1,0,1):
                rod(s,"honey3",q+X*.079*k,q+X*.079*k+Y*.17*d,.036)
    rod(s,"sillarw0",body,body-Y*(L+.163),.217,10)
    p=body+pt(0,-L-.235,.118)
    oval(s,"sillarw3",p,(.219,.296,.181),16,7,.056)
    tube(s,"joint",[p+pt(.152,-.221,-.017),p-Y*.296,p+pt(-.152,-.221,-.017)],.014,6)
    for d in (-1,1):
        bead(s,"honey4",p+pt(.154*d,-.102,.079),.076)
        bead(s,"joint-old",p+pt(.183*d,-.162,.089),.032)

def palms(root):
    palette()
    g=node("palms",root,az=pi/2)
    seed=[448]
    for d in [-1,1]:
        s=skin()
        box(s,"old3",(0,0,.102),(1.794,1.934,.203),bevel=.041)
        tortoise(s,Z*.196,d<0)
        turn(s,"old3",[(.415,.794),(.663,1.131),(.589,1.224),(.478,1.418),
                    (.408,8.411),(.784,9.825),(.988,10.172),(.0,10.173)],24,smooth=False)
        for i in range(16):
            a=i*pi/8
            points=[]
            for j in range(65):
                z=1.282+j*.11
                points.append(pol(a+j*.109,.462,z))
            tube(s,tint("honey",seed),points,.093,8)
            u=ort(a)
            path=[pol(a,.416,8.378),pol(a,.65,9.538),pol(a,1.041,9.975),pol(a,1.243,9.516)]
            taper(s,"honey1",curve(path,7),.132,.029,7)
            for m in range(7):
                q=path[0].lerp(path[2],m/7)
                for sign in (-1,1):
                    tip=q+pt(0,0,.294)+u*.294*sign
                    solid(s,"honey3",[q,q+pol(a,.186,.236),tip])
                    taper(s,"old5",[q,tip],.056,.033,6)
        # Stone ribbon winds under the angel.
        for j in range(51):
            a=j*.263
            b=(j+1)*.263
            z=1.416+j*.126
            q=pol(a,.589,z)
            t=pol(b,.589,z+.126)
            solid(s,"travertine",[q,t,t+Z*.331,q+Z*.331])
            rod(s,"honey0",q,t,.041)
            rod(s,"honey0",q+Z*.331,t+Z*.331,.038)
            if j%3==0:
                bead(s,"old3",q+Z*.264,.069)
        k="IOSEPH" if d<0 else "MARIA"
        for j,c in enumerate(k):
            a=(j-(len(k)-1)/2)*.37
            p=pol(a,.673,7.611)
            lettering(s,"honey3",c,p,ort(a),Z,.272,.129)
        place_sculpture(s,figure("horn","sillarw1","honey3"),Z*10.137,d*.361,2.882)
        # Slender canopy, hollow on the back so the column still reads
        # against the cave jamb.
        for m in range(6):
            a=m*pi/3
            p=pol(a,.898,10.193)
            q=pol(a,.763,13.778)
            if abs(p.x)>.66: rod(s,"honey4",p,q,.085)
            taper(s,"sillarw4",[q,pt(0,0,15.281)],.191,.061,7)
        ring(s,"honey1",.694,13.821,.129,8)
        turn(s,"honey4",[(.823,13.979),(.342,14.821),(.186,16.241),(.017,16.611)],8,smooth=False)
        finish(s,"sea-turtle" if d<0 else "land-tortoise",g,(7.491*d,-42.58,0))
    s=skin()
    # Two chameleons curl back towards the rail, an earthy counterpart
    # to the turtle and tortoise at the feet of the tree columns.
    for d in (-1,1):
        P=pt(17.014*d,-40.216,6.239)
        oval(s,"honey3",P,(.362,.367,.813),13,9,.13)
        head=P+pt(0,-.14,.768)
        oval(s,"honey1",head,(.474,.434,.337),12,6,.083)
        for u in (-1,1):
            bead(s,"old3",head+pt(u*.264,-.31,.042),.152)
            bead(s,"joint-old",head+pt(u*.276,-.424,.058),.087)
            for v in (-1,1):
                tip=P+pt(u*.575,-.053,v*.528)
                tube(s,"honey3",[P+Z*v*.266,tip-Z*.156,tip],.093,8)
                for j in range(3):
                    rod(s,"honey3",tip,tip+pt(.081*(j-1),-.02,.2*v),.035,6)
        points=[P-.531*Z]
        for j in range(37):
            a=j*pi/13
            r=.463-.011*j
            points.append(P-Z*1.214+pt(d*r*sin(a),-.112,r*cos(a)))
        taper(s,"honey2",points,.18,.044,9)
    finish(s,"chameleons",g)

# Assembly: charity_portal
def family(s,p):
    # The centrepiece is carved in the round, with a separate manger
    # and swaddling inside the recess. Child, Mary and Joseph are scaled
    # independently of the frieze of the Adoration.
    for i in range(9):
        a=i*tau/9
        q=p+pol(a,.811,-.287)
        oval(s,"sillarw4",q,(.436,.521,.396),10,7,.15)
    place_sculpture(s,figure("bless","honey3","sillarw1",False,True),p+pt(-.585,.03,-.058),.613,2.468)
    place_sculpture(s,figure("child","sillar2","honey3",False,False,True),p+pt(.254,-.396,.02),-.312,2.363)
    for d in [-1,1]:
        q=p+pt(1.211*d,.037,.428)
        muzzle=q+pt(0,-.677,-.151)
        for sign in (-1,1):
            bead(s,"old3",muzzle+pt(.087*sign,-.041,.032),.046,7)
            bead(s,"honey4",q+pt(.201*sign,-.524,.061),.042,8)
            oval(s,"honey1",q+pt(.273*sign,-.144,.159),(.127,.176,.082),11,8,.122)
        tube(s,"honey5",[muzzle+pt(.131,0,-.029),muzzle-Y*.041-Z*.073,muzzle+pt(-.131,0,-.029)],.017,7)
        oval(s,"honey1",q,(.371,.656,.394),11,8,.071)
        oval(s,"honey5",q+pt(0,-.516,-.087),(.248,.207,.204),9,7,.089)
        for j in [-1,1]:
            rod(s,"old5",q+pt(.171*j,-.406,.096),q+pt(.219*j,-.413,.152),.056)
            taper(s,"honey3",[q+pt(.232*j,0,.234),q+pt(.492*j,.186,.539)],.122,.032)
    cradle=p+pt(0,-.889,.199)
    oval(s,"sillarw2",cradle,(.513,.304,.236),23,10,.093)
    oval(s,"satin",cradle+Z*.16,(.381,.214,.165),18,8,.116)
    for d in (-1,1):
        U=p+pt(.247+.221*d,-.59,1.331)
        H=cradle+pt(.184+.167*d,.03,.386)
        tube(s,"sillar2",[U,U.lerp(H,.426)+X*d*.222,H],[.158,.144,.051],12)
        oval(s,"satin",H,(.086,.077,.126),11,7,.031)
    tube(s,"sillar2",[cradle+pt(-.322,0,.596),cradle+pt(0,-.148,.393),cradle+pt(.216,-.103,.27)],
             [.081,.129,.1],9)
    head=cradle+pt(-.291,-.069,.669)
    oval(s,"satin",head,(.132,.146,.161),20,14,.007)
    oval(s,"satin",head+pt(0,-.132,-.009),(.027,.028,.035),12,7)
    rod(s,"honey5",head+pt(.027,-.133,-.056),head+pt(-.027,-.133,-.056),.008)
    for i in range(12):
        a=i*pi/6
        oval(s,"honey3",head+pt(.128*sin(a),.137*cos(a),.087),(.044,.052,.053),8,5,.127)
    oval(s,"honey3",head+pt(0,.023,.106),(.126,.136,.092),13,7,.171)
    for d in (-1,1):
        bead(s,"honey4",head+pt(.044*d,-.127,.026),.013)
        tube(s,"satin",[head-.148*Z,head+pt(.114*d,-.211,-.196),head+pt(.186*d,-.244,-.07)],.032,8)
        oval(s,"satin",cradle+pt(.224,d*.08,.262),(.092,.061,.054),9,5)

def bronze(s,P,w,h,seed):
    for d in (-1,1):
        t=P+X*d*w/4
        box(s,"shade",t+Z*h*.5,(.494*w,.252,h))
        box(s,"oxide-bronze",t+Z*h*.419-Y*.148,(.481*w,.184,h*.802),bevel=.025)
        for i in range(9):
            x=(i-4)*w*.053
            beam(s,"oxide-bronze",
                 t+pt(x,-.243,.03),t+pt(x,-.243,h*.818),.023,.036)
        for j in range(16):
            p=t+pt(sample(seed,-w*.2,w*.2),-.248,0)
            stem=[p+pt(.134*sin(y*.82+j),-.021*sin(y*.743+j),h*y*.04) for y in range(20)]
            tube(s,"oxide-bronze",stem,.021,5)
            for k,p in enumerate(stem):
                a=sample(seed,0,tau)
                u=pt(cos(a),0,sin(a))
                v=pt(-u.z,0,u.x)
                r=sample(seed,.072,.186)
                m=p-Y*.066
                Q=p-u*r
                T=p+u*r
                for side in (-1,1):
                    k="oxide-bronze" if sample(seed)>.246 else "leads"
                    solid(s,k,[Q,p+v*side*r*.67,m])
                    solid(s,k,[T,m,p+v*side*r*.67])
        box(s,"lancet",t+pt(0,-.142,h*.918),(w*.487,.192,h*.169))
        box(s,"golden",P+pt(.162*d,-.315,1.288),(.056,.125,.668),bevel=.012)
    for d in (-1,1):
        beam(s,"honey2",P+X*(.5*w+.118)*d,P+pt(d*(w*.5+.129),0,h+.174),.392,.732)
    p=P+Z*h
    loop(s,"old4",[p+pt(.221*w*cos(a),0,.745*sin(a)) for a in circle(0,tau,32)[:-1]],.152)
    for i in range(26):
        a=i*pi/26
        q=p+pt(.522*w*cos(a),-.102,1.397*sin(a))
        oval(s,tint("honey",seed),q,(.245,.382,.341),8,5,.141)
        if i%2:
            taper(s,"sillarw3",[q,q+pt(.107,-.053,-.494)],.176,.047,8)
    box(s,"old4",p+Z*.19,(w,.26,.41))

def charity_portal(root):
    palette()
    seed=[8486]
    g=node("nativity-scenes",root,az=pi/2)
    for i in (-1,0,1):
        s=skin()
        x=i*12.619
        r=35.527 if i else 37.157
        w=3.627 if i else 6.143
        h=4.372 if i else 5.091
        p=pt(x,-r,0)
        bronze(s,p,w,h,seed)
        finish(s,"foliage-door",g)
        s=skin()
        # Cut stone balcony below each relief.
        z=5.078 if i else 6.731
        v=p+pt(0,-1.446,z)
        if not i:
            turn(s,"old2",[(.173,0),(.686,.016),(.645,.496),(.306,.631),(.249,4.766),
                 (.876,5.542),(.944,5.823),(1.217,6.423),(.982,6.589),(.161,6.631)],
                 12,v-Z*z,smooth=False)
            for j in range(6):
                a=tau*j/6
                q=v+pol(a,.278,-6.063)
                tube(s,"honey1",[q,q+Z*4.247,q+Z*4.585+pol(a,.668)],.087,7)
            for j in range(54):
                a=j*.206
                p1=v+pol(a,.326,-6.426+j*.081)
                p2=v+pol(a+.206,.326,-6.426+(j+1)*.081)
                rod(s,"honey3",p1,p2,.046,7)
            family(s,v)
        else:
            box(s,"old3",v+pt(0,.62,-.264),(2.699,1.903,.517),bevel=.071)
            for j in (-1,0,1):
                pose=("book" if i>0 else "adore") if j else "bless"
                place_sculpture(s,figure(pose,"honey2","sillarw0",False,j<0,j>0),
                               v+pt(.697*j,.137*abs(j),0),-.6*j,2.062 if j else 1.571)
        # The narrow paired lights behind the singing angels are built
        # up from round and pointed tracery rather than a single image.
        u=p+pt(0,-.16,z+1.013)
        sc=.633 if i else 1
        for d in (-1,1):
            q=u+pt(d*1.34*sc,0,.036)
            for j in range(3):
                for k in range(4):
                    t=q+pt(sc*(j-1)*.643,-.082,sc*(2.661+.609*k))
                    oculus(s,t,.259*sc,.262*sc,"vision")
                    loop(s,"honey2",[t+pt(.289*sc*cos(a),-.049,.294*sc*sin(a)) for a in circle(0,tau,12)[:-1]],.054)
            for j in (-1,1):
                A=q+pt(j*.436*sc,0,0)
                pts=[A+pt(.341*cos(a)*sc,-.046,1.211*sc*(1+sin(a))) for a in circle(0,tau,20)[:-1]]
                solid(s,"lancet",pts)
                loop(s,"honey3",pts,.077)
                for m in range(5):
                    L=A+pt(0,-.068,sc*(.423+.334*m))
                    rod(s,"old2",L-X*.338*sc,L+X*.338*sc,.027)
                taper(s,"honey1",[A-X*.421*sc,A-X*.421*sc+Z*2.314*sc],.101,.067)
            tip=q+pt(0,-.081,5.919*sc)
            tube(s,"honey1",[q-X*sc,q+pt(-1*sc,0,4.316*sc),tip,q+pt(sc,0,4.311*sc),q+X*sc],.17)
        for j in range([7,10,9][i+1]):
            n=[7,10,9][i+1]
            a=(j+.5)*pi/n
            q=u+pt(cos(a)*3.183*sc,-.55,sc*(2.97+4.217*sin(a)))
            bead(s,tint("honey",seed),q,.299*sc)
            rosette(s,"sillarw1",q-Y*.307*sc,X,Z,6,.251*sc,.116*sc,.119*sc)
        if i==0:
            rosette(s,"sillar1",u+pt(0,-.486,6.125),X,Z,11,1.535,.642,.717)
            bead(s,"honey2",u+pt(0,-1.021,6.125),.471)
            for j in range(4):
                offset=(j-1.5)*.879
                A=u+pt(offset,-.783,7.459)
                place_sculpture(s,figure("pray" if j%2 else "adore","honey2","sillarw1",False,j==2,j<2),
                              A,-offset*.387,2.229)
            oval(s,"honey1",u+pt(0,-.509,7.109),(1.973,1.623,.558),24,9,.136)
        for d in (-1,1):
            for j in range(2):
                x1=x+d*(3.138+1.011*j)*(.745 if i else 1.164)
                q=pt(x1,-r-1.674-j*1.412,2.117+j*.453)
                oval(s,"old5",q-Z*.252,(1.016,1.142,.418),16,9,.132)
                for k in range(9):
                    p2=q+pt(.841*cos(k*2.4),.977*sin(k*2.4),-.386)
                    oval(s,tint("honey",seed),p2,(.331,.421,.364),9,6,.168)
                tube(s,"honey0",[q-.238*Z,q+pt(.28*d,.131,-.571),pt(x1+.342*d,q.y+.427,0)],[.726,.523,.411],12)
                for u1 in (-1,1):
                    P=q+pt(.151*u1,-.413*u1,0)
                    statue=figure("adore" if j else "staff",tint("honey",seed),"sillarw0",False,u1<0,u1>0)
                    place_sculpture(s,statue,P,-d*1.174,2.786 if j else 2.232)
                if i: continue
                P=q+pt(-.246*d,-.123,5.44)
                taper(s,"honey2",[q,Y*.726+P],.331,.141)
                oval(s,"old3",P-Z*.163,(.634,.914,.346),10,6,.114)
                statue=figure("book" if j else "angel","sillarw1","honey3",False,False,j==0)
                place_sculpture(s,statue,P,-d*.797,2.603)
        finish(s,"incarnation" if not i else "recess-scenes",g)

# Assembly: cypress
def bird(s,p,a,t,sign):
    u=ort(a)*t
    v=pol(a)*t
    up=Z*t
    oval(s,"dove",p,(.129*t,.139*t,.11*t),11,6,.038)
    h=p+.128*v+.151*up
    taper(s,"mosaic",[p+v*.052,h],.103*t,.061*t)
    bead(s,"mosaic",h,.084*t)
    taper(s,"gilt",[h+.047*v,h+.131*v-.019*up],.032*t,.006*t,7)
    for d in (-1,1):
        bead(s,"leads",h+.025*v+u*.076*d,.011*t,6)
        for j in range(6):
            q=j/5
            k=p-.041*up+.086*u*d+.116*v
            A=p+.239*u*d+(.125-.132*q)*v+.164*up*sign
            tip=p+(.568-.101*q)*d*u+(.186-.368*q)*v+(.292-.176*q)*up*sign
            tube(s,"dove",[k-q*.201*v,A,tip],[.061*t,.051*t,.011*t],6)
        taper(s,"mosaic",[p,.162*up-.336*v+p+u*d*.064],.073*t,.015*t,8)

def cypress(root):
    palette()
    finishes["cypress"]=("384527",.075,.623)
    finishes["fir"]=("5c6636",.08,.571)
    finishes["needle"]=("78854c",.05,.547)
    g=node("cypress",root,(38.338,0,0),pi/2)
    seed=[15241]
    s=skin()
    # Shift out of the arch in the lower spandrel. The rippling band
    # above the canopy and twisted scrolls cradle the Pelican.
    rows=[]
    for i in range(45):
        t=i/44
        z=31.308+18.442*t
        r=1.248+1.11*sin(1.23*pi*t)+.271*sin(t*pi*6)
        row=[]
        for j in range(22):
            a=j*tau/22
            row.append(pol(a,r*(1+.073*sin(i*2.23+a*6)),z)+Y*1.293)
        rows.append(row)
    loft(s,"honey0",rows,smooth=False,caps=True)
    for d in (-1,1):
        q=pt(d*2.861,2.47,33.823)
        b=pt(d*.628,.133,50.627)
        tube(s,"old5",[q,pt(d*2.353,1.272,40.994),b],[.759,.716,.237],12)
        for i in range(5):
            p=pt(d*(i*.226+.137),.412,40.786)
            taper(s,"honey2",[p-q*.011,p+Z*7.913],.168,.087)
        for j in range(6):
            p=pt((1.121+.283*sin(j))*d,-.908,34.11+1.163*j)
            path=[]
            for n in range(27):
                a=n*.26
                r=1.412-n*.0428
                t=p+pt(d*r*cos(a),-r*.096,r*sin(a))
                path.append(t)
                if n%2==0:
                    oval(s,tint("honey",seed),t,(.166,.227,.179),8,5,.222)
            taper(s,tint("honey",seed),path,.161,.053,8)
    for j in range(188):
        z=sample(seed,33.136,42.9)
        a=sample(seed,-1.739,1.773)
        p=pt(a,-.682-.822*cos(a*.831),z)
        r=sample(seed,.106,.342)
        oval(s,tint("honey" if j%2 else "old",seed),p,(r,r*1.584,r*.973),8,5,.173)
    rosette(s,"honey3",pt(0,-1.714,39.485),X,Z,12,2.113,1.371,.586)
    rod(s,"old4",(0,-1.937,39.485),(0,-2.366,39.485),1.26,24)
    for i,v in enumerate("JHS"):
        lettering(s,"honey3",v,pt((i-1)*.682,-2.382,39.485),X,Z,.921,.089)
    bird(s,pt(0,-1.472,42.204),.05,3.667,1)
    beam(s,"honey1",pt(0,-1.535,41.854),pt(0,1.71,42),.842)
    # Cypress, flanked by descending doves in the glazed foliage.
    drum(s,"old4",.631,41.834,60.981,16)
    for j in range(16):
        a=j*pi/8
        rod(s,"honey3",pol(a,.771,42.835),pol(a,1.076,49.91),.108,8)
    for j in range(22):
        f=j/21
        q=1.863*(1-f)**.648+.092
        z=48.873+f*11.093
        n=round(16+15*(1-f))
        for i in range(n):
            a=tau*(i+j*.183)/n
            tip=pol(a,q*sample(seed,.925,1.144),z+sample(seed,-.19,.193))
            k=["fir","cypress","needle","cypress"][(i+j)%4]
            taper(s,k,[pt(0,0,z-.188),tip],.461,.246,8)
            for m in range(3):
                p=tip+pt(sample(seed,-.194,.194),sample(seed,-.181,.181),.292*m)
                oval(s,k,p,(.246,.221,.354),8,5,.207)
                A=p+pol(a,.121,.092)
                for t in (-1,1):
                    tube(s,"needle" if m%2 else "fir",[A,A+pt(.113*t,-.132,.246)],[.072,.009],5)
    for j in range(21):
        f=j/21
        a=j*2.397
        p=pol(a,.414+1.885*(1-f)**.657,49.03+f*10.468)
        bird(s,p,a+.548,1.268 if j%3 else 1.58,1 if j%2 else -1)
    rod(s,"claret",(0,0,59.367),(0,0,62.13),.194)
    rod(s,"ruby",(-1.112,0,61.87),(1.112,0,61.87),.183)
    for d in (-1,1):
        beam(s,"rose",(-.729*d,-.176,60.596),(.728*d,-.176,62.011),.162,.166)
    bird(s,Z*62.385,0,1.676,1)
    finish(s,"tree-of-life",g)

# Assembly: sacristy
def sacristy(root):
    palette()
    seed=[63253]
    g=node("west-sacristy",root,(-29.565,42.016,0))
    s=skin()
    r=18.55*.5
    # Square lower storeys. Four cut shoulders in the transfer zone.
    rect(s,"honey5",-r,-r,0,r,r,6.415)
    finish(s,"sacristy-foot",g)
    s=skin()
    for k in range(5):
        z=5.179+k*.44
        for j in range(4):
            a=j*pi/2
            box(s,tint("sillar",seed),pol(a,9.282,z),(18.58,.204,.447),a)
    drum(s,"sillar4",8.771,6.011,14.332,32)
    for i in range(16):
        a=i*pi/8
        for j in range(5):
            z=6.38+j*1.612
            r=9.212-.057*j
            rows3(s,"honey2" if (i+j)%3==0 else "sillar4",pol(a,r,z),ort(a),Z,
                  [(-1.88,0),(1.88,0),(1.881,1.651),(-1.881,1.651)],.435)
    for i in range(4):
        a=i*pi/2
        for j in (-1,0,1):
            b=a+j*.554
            U=ort(b)
            Q=pol(b)
            p=pol(b,9.445,10.332)
            w=1.836 if j else 2.176
            pts=[p+w*(U*cos(t)+Z*sin(t)) for t in circle(0,tau,44)[:-1]]
            solid(s,"vision",pts)
            rod(s,"sillar0",p-Q*1.017,p-Q*.037,w+.063,44)
            loop(s,"sillar1",pts,.173)
            P=p+Q*.095
            for k in range(9):
                a1=tau*k/9
                a2=a1+tau/9
                v1=U*cos(a1)+Z*sin(a1)
                v2=U*cos(a2)+Z*sin(a2)
                solid(s,"vision" if k%3 else "lancet",[P+v1*.544,P+v1*w,P+v2*w,P+v2*.544])
                beam(s,"inox",P+v1*.521,P+v1*w,.046)
            loop(s,"inox",[P+.544*(U*cos(t)+Z*sin(t)) for t in circle(0,tau,40)[:-1]],.056)
            # Paired tapered fins and raised gilt leaf-work below the cone.
            for side in (-1,1):
                A=p+U*side*2.413-3.413*Z
                B=pol(b,9.632,14.373,side*2.399)
                tip=pol(b,8.351,20.569)
                beam(s,"sillar0",A,B,.773,.688,up=U)
                beam(s,"travertine",B,tip,.807,.761,up=Q)
                solid(s,"sillar3",[B,tip,P+Z*2.159+1.938*U*side])
                for k in range(8):
                    bead(s,"honey3",B.lerp(tip,(k+.5)/8)+.387*Q,.115,7)
            lettering(s,"golden",["HONOR","LLOANCA","GLORIA","AMEN"][i],
                    p+Q*.277+Z*2.962,U,Z,.456,.061,.893)
        # Chamfered stone corners.
        q=pol(a+pi/4,11.747,5.771)
        taper(s,"sillar5",[q,pol(a+pi/4,9.536,14.41),pol(a+pi/4,8.291,18.413)],1.074,.311,8)
        for j in range(4):
            phi=a+pi/4+j*pi/2
            rod(s,"sillar1",q+pol(phi,.696),q+pol(phi,.443,4.946),.136)
    finish(s,"oculi-of-the-sacristy",g)
    s=skin()
    # Twelve parabolic panels. Each meridian has a narrower apex and
    # either a trio of triangular lights, or a lozenge framed by granite.
    steps=[12.604,16.338,20.074,23.809,27.337,30.577,33.405,35.721,37.513,39.044]
    def P(x,z,d=0):
        t=(z-12.604)/(39.044-12.604)
        r=9.432-1.89*t-5.97*t*t
        return pt(x*r*sin(pi/12),-r*cos(pi/12)-d+.365*(1-x*x)*(1-t),z)
    for j,(lo,hi) in enumerate(zip(steps,steps[1:])):
        for n in range(8):
            x=n/4-1
            for m in range(7):
                y=lo+(hi-lo)*m/7
                h=(hi-lo)/7
                A=P(x,y)
                B=P(x+.25,y)
                C=P(x+.25,y+h)
                D=P(x,y+h)
                solid(s,tint("sillar",seed),[A,B,C])
                solid(s,tint("sillar",seed),[C,D,A])
        if j<5:
            points=[[(-.496,.174),(.495,.174),(.0,.853)],
                    [(-.786,.837),(-.366,.837),(-.768,.236)],
                    [(.786,.837),(.366,.837),(.768,.236)]]
            for q in points:
                outline=[P(x,lo+(hi-lo)*(t if j%2 else 1-t),.106) for x,t in q]
                solid(s,"cavity",outline)
                loop(s,"satin",outline,.134)
                solid(s,"vision",[p-.024*Y for p in outline])
        else:
            pts=[P(x,lo+t*(hi-lo),.091) for x,t in [(0,.057),(.436,.474),(0,.917),(-.436,.474)]]
            solid(s,"lancet",pts)
            loop(s,"satin",pts,.118)
        for i in (-1,1):
            edge=[P(i,lo+(hi-lo)*k/12,.093) for k in range(13)]
            tube(s,"sillar4",edge,.196,7)
            tip=P(i,hi,.159)
            k=P(i,lo+.36*(hi-lo),.326)
            tube(s,"honey4",[k,tip,tip+Z*.42+Y*.12],[.136,.337,.119],8)
    array(s,"sacristy-conoids",g,12)
    s=skin()
    turn(s,"sillar5",[(1.693,38.862),(1.31,39.841),(.972,40.828),(.641,41)],12,smooth=False)
    for i in range(4):
        a=i*pi/2+pi/4
        U=ort(a)
        q=pol(a)
        P1=pol(a,1.592,39.66)
        rod(s,"sillar2",P1-q,P1,.971,10)
        rod(s,"claret" if i%2 else "azur",P1,P1+q*.061,.8,36)
        rosette(s,"leaf",P1+.174*q,U,Z,7,.652,.307,.184)
        outline=[P1+U*x+Z*z for x,z in [(-.946,-.97),(0,-1.637),(.946,-.97),(0,1.468)]]
        loop(s,"satin",outline,.191)
        beam(s,"satin",P1-P1.z*Z+Z*38.732,P1+q*.819+Z*1.31,.283)
    # Two metre bronze ornament is the 43 m datum.
    drum(s,"oxide-bronze",.136,41,43,24)
    for i in range(8):
        a=tau*i/8
        p=pol(a,.236,41.047)
        tube(s,"golden",[p,p+pol(a,.474,.69),p+pol(a,.09,1.764)],.067,8)
        bead(s,"golden",p+pol(a,.09,1.771),.126)
    finish(s,"sacristy-crown",g)

# Assembly: school
def school(root):
    palette()
    for i,h in enumerate("ba8566 b27959 9c6c51 c38963 ae815e ae7054 c49278".split()):
        finishes["totxo"+str(i)]=(h,.016,.789)
    seed=[8845]
    g=node("1909-school",root,(-54.599,-35.79,GRADE+.052),-pi/2)
    def mat(): return "totxo"+str(int(sample(seed)*7))
    # Ruled conoid. The centre beam remains horizontal and the two
    # longitudinal eaves undulate in antiphase. Dimensions exclude the trim.
    def wave(x): return cos(.3*pi*x)
    def H(x,y): return 3.862-.725*wave(x)*(y/5)
    def line(x,d,t):
        y=d*(4.782+.218*d*wave(x)*(1-(x/10)**12)*t)
        return pt(x,y,H(x,y)*t)
    s=skin()
    rect(s,"joint",-9.979,-4.78,0,9.979,4.78,.189)
    for d in (-1,1):
        for j in range(22):
            v=j/22
            w=(j+1)/22
            for i in range(74):
                x1=-10+i*20/74
                x2=x1+20/74
                a=line(x1,d,v)
                b=line(x2,d,v)
                c=line(x2,d,w)
                e=line(x1,d,w)
                solid(s,"joint",[a,b,c,e][::-d])
                n=Y*d*sample(seed,.003,.022)
                solid(s,mat(),[a+n,b+n,c+n-.008*Z,e+n-.008*Z][::-d])
            for i in range(37):
                y=-4.782+i*9.564/37
                h=y+9.564/37
                x=d*10
                points=[pt(x,q,t*H(x,q)) for q,t in [(y,v),(h,v),(h,w),(y,w)]]
                solid(s,mat(),points[::d])
        # End wall bends meet the overhang return.
        for b in range(30):
            y=-5.318+b*10.636/30
            v=y+10.636/30
            solid(s,"totxo3",[pt(u,r,H(u,r)) for u,r in [(10*d,y),(10.392*d,y),(10.392*d,v),(10*d,v)]])
        for c in (-1,1):
            beam(s,"old1",pt(9.942*d,4.711*c,0),pt(9.939*d,4.741*c,3.74),.141)
    finish(s,"schools-20x10",g)
    s=skin()
    for i in range(120):
        x=-10.392+i*.1732
        xx=x+.1732
        for j in range(32):
            y=-5.318+j*.332375
            yy=y+.332375
            pts=[pt(u,v,H(u,v)) for u,v in [(x,y),(xx,y),(xx,yy),(x,yy)]]
            solid(s,"joint",pts)
            solid(s,"totxo1" if j%7 else "totxo2",[p+Z*.142 for p in pts])
            if j%3==2:
                beam(s,"totxo2",pts[3]+Z*.145,pts[2]+Z*.145,.026,.024)
        for d in [-1,1]:
            y=d*5.318
            A=pt(x,y,H(x,y))
            B=pt(xx,y,H(xx,y))
            beam(s,"soffit",A+Z*.065,B+Z*.065,.163,.223)
            taper(s,"zinc",[A+Z*.173,B+Z*.173],.052,.051,6)
    for d in (-1,1):
        beam(s,"soffit",pt(10.392*d,-5.318,H(10.392,-5.318)+.044),pt(10.392*d,5.318,H(10.392,5.318)+.044),.162,.238)
    finish(s,"school-conoid",g)
    s=skin()
    for side in range(4):
        a=side*pi*.5
        u=ort(a)
        v=pol(a)
        entries=[(-7.675,1.688),(-4.585,1.797),(-1.48,1.867),(1.72,1.763),(4.884,1.722),(7.922,1.681)]
        if side%2: entries=[(-3.092,1.614),(.153,2.27),(3.315,1.611)]
        for j,(x,w) in enumerate(entries):
            door=(side==0 and j==2) or (side==1 and j==1)
            z=.01 if door else 1.032
            h=2.406-z
            P=pol(a,9.953 if side%2 else 4.81+.116*wave(x)*(-1 if side==0 else 1),z,x)
            box(s,"bark",P+Z*(h*.5)-v*.145,(w+.086,.686,h+.027),a)
            for k in (-1,1):
                Q=P+k*u*(w*.5+.039)+Z*h*.5
                box(s,"totxo0",Q-.179*v,(.142,.874,h+.081 if door else h+.157),a)
            for i in range(4):
                for k in range(3):
                    q=P+v*.222+u*((i-1.5)*w*.25)+Z*h*((k+.5)/3)
                    box(s,"warm-glass" if k==0 or door else "cross-light",q,(w*.25-.034,.038,h/3-.039),a)
            L=P-u*(w*.5+.237)+Z*h
            R=P+u*(w*.5+.237)+Z*h
            T=P+Z*(h+.714)
            loft(s,"totxo2",[[L+t*v,R+t*v,T+t*v] for t in (-.311,.315)],smooth=False,caps=True)
            for Q in [L,R]:
                beam(s,"joint",Q+v*.331,T+v*.331,.152,.269)
                for k in range(12):
                    beam(s,mat(),Q.lerp(T,k/12)-v*.089,Q.lerp(T,k/12)+v*.417,.095,.156)
            beam(s,"totxo3",L+v*.231,R+v*.231,.306,.163)
            if not door:
                beam(s,"joint",P-u*.552*w+v*.153,P+u*.552*w+v*.153,.539,.112)
            else:
                box(s,"bark",P+v*.271+Z*1.181,(.111,.09,2.37),a)
                for k in (-1,1):
                    p=P+k*.147*u+v*.36+Z*1.019
                    rod(s,"brass",p,p+Z*.276,.021)
    finish(s,"school-windows",g)

# Assembly: claustre
def cloister_module(modern):
    # One 4.6375 m bay in a local elevation. Each little light has an
    # independent splay, projecting cheek and recessed glass.
    seed=[8121 if modern else 4782]
    s=skin()
    w=18.55/8
    pal="sillar" if modern else "old"
    rect(s,"honey2",-w,-.085,GRADE,w,.491,6.672)
    for row in range(31):
        z=GRADE+.29*row
        for i in range(7):
            left=-w+(i-(row%2)*.5)*2*w/6
            x1=max(-w,left)
            x2=min(w,left+w/3)
            if x2-x1>.05:
                rect(s,tint(pal,seed),x1+.005,sample(seed,-.157,-.102),z+.005,x2-.005,.012,min(6.669,z+.281))
    # A narrow basement slit and two pairs of dark tall casements.
    p=pt(0,-.16,GRADE+.534)
    rows3(s,"joint-old",p,X,Z,[(-.199,0),(.199,0),(.199,1.046),(0,1.363),(-.199,1.046)],.233)
    for i in range(-2,3):
        beam(s,"blackened",p+X*i*.079-Y*.034,p+X*i*.079-Y*.034+Z*(1.36-.116*abs(i)),.024)
    for x in (-.981,.981):
        p=pt(x,-.179,1.021)
        arch=[(-.831,0),(.831,0),(.831,2.211),(.539,2.529),(0,2.635),(-.539,2.529),(-.831,2.211)]
        rows3(s,"lancet",p,X,Z,arch,.172)
        box(s,"cross-light",p+Z*.509-Y*.016,(1.612,.027,.982))
        loop(s,"sillar3" if modern else "ragstone",[p+X*u+Z*v for u,v in arch],.135,7)
        for i in (-.788,0,.788):
            box(s,"leads",p+Z*1.268+X*i-Y*.03,(.057,.061,2.48))
        for i in (.986,2.233):
            box(s,"leads",p+Z*i-Y*.03,(1.602,.067,.061))
        box(s,tint(pal,seed),p-Z*.086,(1.803,.541,.179),bevel=.02)
    for x in (0,-w+.165,w-.165):
        p=pt(x,-.107,.71)
        taper(s,tint(pal,seed),[p,p+.174*Z,p+2.677*Z,p+2.932*Z],.172,.207,8)
        for z in (.068,.266,2.629,2.748,2.887):
            drum(s,tint(pal,seed),.232,z,z+.102,8,p)
    for d in (-1,1):
        p=pt(d*(w-.097),-.223,GRADE)
        for i in range(21):
            z=i*.401
            box(s,tint(pal,seed),p+Z*(z+.201),(.212,.492,.392))
        q=p+Z*8.226
        for i in range(6):
            taper(s,tint(pal,seed),[q+Z*.565*i,q+Z*.565*(i+1)],.226-.02*i,.186-.017*i,7)
    # Roof over a six-metre passage. Stone rolls mask the brick gable.
    rows3(s,"honey5",O,X,Z,[(-w,6.401),(w,6.401),(0,10.784)],6.01)
    for d in (-1,1):
        A=pt(w*d,-.198,6.473)
        B=pt(0,-.198,10.92)
        for j in range(16):
            a=A.lerp(B,j/16)
            b=A.lerp(B,(j+1)/16)
            beam(s,tint(pal,seed),a,b,.331,.242)
            normal=pt(d*.891,0,.453)
            for c in range(4):
                q=a+Y*(.173+1.558*c)
                r=b+Y*(.173+1.558*c)
                solid(s,"soffit" if (c+j)%4 else "zinc",[q,r,r+1.561*Y,q+1.561*Y][::-d])
                if c==0:
                    beam(s,"coping",q-normal*.019,q+Y*6.23-normal*.019,.033,.067)
            for i in range(4):
                q=a.lerp(b,(i+.5)/4)
                box(s,tint(pal,seed),q-Y*.057,(.219,.279,.078),bevel=.018)
        tube(s,"honey3" if not modern else "satin",[A-.056*Y,B-.056*Y],.099)
    P=pt(0,-.19,10.742)
    taper(s,"sillar3",[P,P+Z*.366,P+Z*.747],.18,.04,7)
    bead(s,"satin",P+Z*.771,.093)
    if modern:
        locations=[((ix-(count-1)/2)*.956,4.436+j*1.363,.446,.793)
                   for j,count in enumerate((4,3,2,1)) for ix in range(count)]
    else:
        locations=[(x+u*.465,z+v*.443,.437,.454) for x,z in [(-1.008,4.833),
                   (1.008,4.833),(0,6.737)] for u,v in [(-1,-.73),(1,-.73),(0,.936)]]
    for x,z,rx,rz in locations:
        p=pt(x,-.258,z)
        if modern:
            path=[(0,-1),(.926,-.154),(.963,.132),(0,1),(-.963,.132),(-.926,-.154)]
        else:
            path=[(sin(t),-cos(t)) for t in circle(0,tau,16)[:-1]]
        rows3(s,"lancet",p+Y*.057,X,Z,[(x*rx*.958,y*rz*.917) for x,y in path],.021)
        front=[p+X*x*rx+Z*y*rz for x,y in path]
        back=[p+X*x*rx*.782+Z*y*rz*.769+Y*.068 for x,y in path]
        loft(s,tint(pal,seed),[back,front],smooth=False)
        loop(s,"honey3" if not modern else "satin",front,.066)
        if not modern:
            for j in range(4):
                a=pi*j/2
                loop(s,"ragstone",[p+X*(cos(a)*.194+cos(t)*.199)+Z*(sin(a)*.194+sin(t)*.199)
                            for t in circle(0,tau,12)[:-1]],.037,6)
    for z in (.811,3.591,3.744):
        beam(s,tint(pal,seed),pt(-w,-.11,z),pt(w,-.11,z),.449,.148)
    return s

def claustre(root):
    palette()
    w=18.55/4
    # The west sacristy has a square foot. Four bays on each side.
    base=pt(-29.565,42.016,0)
    locations=[[],[]]
    for i in range(4):
        a=i*pi/2
        for j in range(4):
            locations[1].append((base+pol(a,9.338,0,(j-1.5)*w),a))
    # Portions at each transept and alongside the Chapel of the Assumption.
    for d in (-1,1):
        for i in range(4):
            locations[0 if d>0 else 1].append((pt(d*39.068,-18.266-(i+.5)*w,0),d*pi/2))
        for i in range(3 if d<0 else 2):
            locations[0 if d>0 else 1].append((pt(d*38.903,18.822+(i+.5)*w,0),d*pi/2))
        for i in range(3):
            locations[1].append((pt(d*(5.714+w*(i+.5)),51.826,0),pi))
    for i,items in enumerate(locations):
        s=skin()
        for j,(p,a) in enumerate(items):
            if not j:
                src=finish(cloister_module(i),"diamond-tracery" if i else "cloister-foil",root,p,a)
            else: repeat(src,root,p,a)
            if i and j<16: continue
            box(s,"sillar0" if i else "old4",p-pol(a,3.084,-.929),(w,6.274,6.424),a)
            box(s,"shell1",p-pol(a,3.044,-5.195),(w,6.178,2.897),a)
            box(s,"lancet",p-pol(a,6.144,-2.344),(w*.846,.041,2.361),a)
            for x in (-.396,-.173,0,.173,.396):
                box(s,"honey3",p-pol(a,6.168,-2.085,w*x),(.171,.22,3.561),a)
        finish(s,"ambulatory" if i else "cloister",root)
    s=skin()
    for j in range(4):
        a=(j*.5+.25)*pi
        p=base+pol(a,13.147,0)
        for i in range(20):
            drum(s,"sillar"+str(i%6),.453-.007*i,GRADE+i*.591,GRADE+.591*(i+1),8,p,bevel=.018)
        turn(s,"sillar3",[(.31,9.375),(.651,10.049),(.212,10.95),(.711,11.751),(.38,12.02),(.098,14.742)],8,p,smooth=False)
        for i in range(8):
            A=p+pol(i*pi*.25,.406,10.062)
            taper(s,"sillar0",[A,A+pol(i*pi*.25,.271,1.646),p+Z*14.403],.149,.036,6)
    finish(s,"sacristy-corner-spindles",root)

# Assembly: assumption
def assumption(root):
    palette()
    s=skin()
    seed=[20676]
    # Provença. Estimate from the present-day 8 m gallery datum. No future
    # blue dome, suspended mantle, completed pediments or chapel interior.
    g=node("provenza",root,(0,52.886,GRADE+.04),pi)
    rect(s,"sillar3",-5.735,.479,0,5.735,7.271,7.588)
    for i in range(15):
        for j in range(10):
            x=(j-5)*1.151
            rect(s,tint("sillar",seed),x,.325,i*.511,x+1.139,.833,i*.511+.503)
    for x in (-3.592,0,3.592):
        # Three recessed arcades and panelled doors on the street.
        p=X*x
        path=[(-1.476,.027),(-1.476,3.762)]
        path.extend([(-cos(t)*1.476,3.766+2.048*sin(t)) for t in circle(0,pi,24)])
        path.append((1.476,.027))
        rows3(s,"cavity",p+.261*Y,X,Z,path[::-1],.363)
        for i in range(17):
            q=p+.161*Y+X*((i-8)*.165)+Z*1.912
            box(s,"oxide-bronze",q,(.163,.085,3.773))
            for j in range(6):
                box(s,"blackened",q+Z*((j-2.5)*.517)-Y*.053,(.133,.034,.481),bevel=.013)
        for d in (-1,1):
            q=p+X*.196*d+Z*1.221+Y*.027
            rod(s,"gilt",q,q+Z*.381,.026)
            beam(s,"leads",q+Y*.09,q+Z*.187,.037)
        for k in range(4):
            curvepts=[p+Y*(.238-.115*k)+X*u*(1+.049*k)+Z*v for u,v in path]
            tube(s,"sillar"+str(k),curvepts,.112,9)
        p1=p+Y*.172+Z*3.823
        for j in range(15):
            a=j*pi/15
            b=(j+1)*pi/15
            A=p1-X*cos(a)*1.371+Z*sin(a)*1.895
            B=p1-X*cos(b)*1.371+Z*sin(b)*1.895
            solid(s,"vision",[p1,B,A])
            beam(s,"inox",p1,A,.053)
            Q=A-Y*.252+Z*.105
            R=B-Y*.252+Z*.105
            m=Q.lerp(R,.5)
            T=m+Y*1.168+Z*(7.816-m.z)
            beam(s,tint("sillar",seed),m,T,.286,.397)
    for x in [-5.418,-1.796,1.796,5.418]:
        a=X*x
        turn(s,"honey3",[(.41,.01),(.403,.475),(.29,.622),(.292,3.638),(.351,3.811),
                         (.292,5.981),(.697,6.628),(.875,7.584)],10,a,smooth=False)
        for j in range(6):
            b=tau*j/6
            taper(s,"satin",[a+pol(b,.263,.495),a+pol(b+.336,.253,5.846),a+pol(b,.642,7.347)],.071,.147,7)
    # The parapet returns in a shallow curve. Wings, pinnae, baskets and
    # fruit are simplified. Number and poses are interpretive.
    slab=[(-5.826,6.774)]
    def nose(x): return -.933-.853*(1-(x/5.826)**2)
    for i in range(25):
        x=(i-12)*.4855
        slab.append((x,nose(x)))
        if not i: continue
        p=pt(x-.4855,nose(x-.4855),8)
        q=pt(x,nose(x),8)
        for z,w,h,k in [(-.273,.167,.278,"honey1"),(-.102,.228,.163,"satin"),(.034,.203,.067,"sillar2"),(1.11,.196,.179,"satin")]:
            beam(s,k,p+Z*z,q+Z*z,w,h)
        beam(s,"sillar1",p,q+Z*1.058,.144,.103)
        beam(s,"sillar3",q,p+Z*1.058,.144,.103)
        bead(s,"golden",p.lerp(q,.5)+.591*Z,.099)
    slab.append((5.826,6.774))
    prism(s,"travertine",slab,7.597,8)
    for d in (-1,1):
        q=pt(5.798*d,-.933,8)
        for j in range(14):
            beam(s,"sillar1",q+Y*.538*j,q+Y*.538*j+Z*1.106,.171)
        beam(s,"honey1",q+Z*1.119,q+Y*7.21+Z*1.119,.198)
    finish(s,"eight-metre-tribune",g)
    for j in range(12):
        x=(j-5.5)*.934
        p=pt(x,nose(x)-.176,8)
        rot=-.067*x
        if not j:
            s=skin()
            place_sculpture(s,figure("adore","satin","sillar3"),O,0,1.463)
            oval(s,"honey3",(0,-.398,.629),(.259,.189,.102),16,7)
            for side in (-1,1):
                for i in range(5):
                    r1=pt(.118*side,.036,.413+i*.039)
                    q=pt(side*(.421-.039*i),.227,.55+i*.139)
                    beam(s,"sillar5",r1,q,.09,.055)
                    bead(s,"sillar1",q,.042)
            for n in range(7):
                bead(s,"sillar4",pol(tau*n/7,.141,0)+pt(0,-.39,.693),.074)
            bead(s,"sillar2",pt(0,-.391,.795),.11)
            drum(s,"sillar0",.362,-.137,.018,16,bevel=.026)
            src=finish(s,"fruit-bearer",g,p,rot)
        else:
            repeat(src,g,p,rot)
    # Corner studs at the construction stop.
    s=skin()
    for x in (-4.957,4.957):
        for i in range(15):
            p=pol(i*tau/15,.402,8)+X*x+Y*5.769
            rod(s,"rust",p,p+Z*(1.034+.182*sin(7*i)),.021)
    finish(s,"chapel-starters",g)

# Assembly: approaches
def approaches(root):
    palette()
    for i,h in enumerate("898582 847f79 938e8c 928b81 a0998c 88827e".split()):
        finishes["bluestone"+str(i)]=(h,.024,.731)
    seed=[3577]
    s=skin()
    # A Barcelona block, clipped at the four typical Eixample chamfers.
    grade=GRADE+.04
    site=[(-53,-66),(53,-66),(72,-47),(72,39),(53,58),(-53,58),(-72,39),(-72,-47)]
    prism(s,"granite",site,GRADE,grade)
    def edge(z,inset):
        return [pt(x-(inset if x>0 else -inset)*(.41421356 if abs(x)==53 else 1),
                   y-(inset if y>0 else -inset)*(.41421356 if abs(x)==72 else 1),z) for x,y in site]
    for r,w in [(.065,.118),(.273,.044),(2.493,.149),(2.669,.025)]:
        a=edge(grade+.008,r)
        for p,q in zip(a,a[1:]+a[:1]):
            beam(s,"coping" if w>.1 else "drain",p,q,w,.012)
    a=edge(grade+.006,.094)
    b=edge(grade+.006,2.447)
    for j in range(8):
        d=(a[j-1]-a[j]).length
        for i in range(ceil(d/.623)):
            t=i/ceil(d/.623)
            beam(s,"soffit",a[j-1].lerp(a[j],t),b[j-1].lerp(b[j],t),.009,.007)
    finish(s,"eixample",root)
    s=skin()
    rect(s,"soffit",-22.737,-54.116,grade,22.737,APSE,-.52)
    prism(s,"ragstone",[(22.737*cos(t),APSE+22.737*sin(t)) for t in circle(0,pi,84)],grade,-.51)
    rect(s,"sillar1",-38.84,32.741,grade,-20.29,51.291,.022)
    # The crypt is below the nave datum. Indicate only its exposed wall.
    for j in range(40):
        t=pi*j/40
        a=t+pi/80+pi*.5
        p=Y*APSE+pol(a,22.785,grade)
        for i in range(5):
            box(s,tint("honey",seed),p+Z*(.214+i*.443),(1.837,.354,.435),a)
        if j%2:
            box(s,"blackened",p+Z*.946+pol(a,.173),(.89,.124,1.07),a)
            for x in range(-3,4):
                box(s,"oxide-bronze",p+pol(a,.242,.941,.12*x),(.019,.053,1.104),a)
    for d in (-1,1):
        for j in range(10):
            p=pt(22.798*d,-51.742+7.669*j,grade)
            for k in range(4):
                box(s,tint("old",seed),p+Z*(.267+k*.565),(.44,7.655,.553))
    finish(s,"foundation",root)
    # Work in an elevation facing the entrance. The built flight at
    # Marina fans out into the court. The opposite ramp rises between
    # retaining walls. No staircase crossing Mallorca is assumed.
    for west in (False,True):
        g=node("passion-steps" if west else "nativity-steps",root,az=-pi/2 if west else pi/2)
        depth=50.562 if west else 49.384
        spread=22.746 if west else 18.808
        s=skin()
        outline=[(-spread,-depth+.963),(-spread+2.236,-depth),(spread-2.236,-depth),
                 (spread,-depth+.963),(spread,-33.619),(18.773,-29.886),(-18.773,-29.886),(-spread,-33.619)]
        prism(s,"old5" if not west else "travertine",outline,grade,-.031)
        prism(s,"bluestone0",outline,-.048,0)
        rect(s,"soffit",-18.799,-31.18,grade,18.799,-22.728,-.474)
        for j in range(15):
            x=(j-7.5)*1.983
            for i in range(15):
                r=depth-i*.751
                rect(s,tint("bluestone",seed),x,-r,-.012,x+1.974,-r+.743,.007)
        if not west:
            # Paler inlaid cruciform axes.
            for x,w in [(-7.344,.116),(7.344,.116),(0,.442)]:
                box(s,"granite",(x,-43.255,.008),(w,12.212,.008))
            box(s,"granite",(0,-46.177,.009),(22.716,.21,.009))
        finish(s,"parvis",g)
        s=skin()
        inner=5.719 if west else 2.219
        run=5.443 if west else 5.721
        width=4.687 if west else 4.339
        count=2 if west else 3
        slope=18.641 if west else run
        nose=inner if west else inner*1.151
        # Central inclined plane and borders.
        A=pt(-inner,-depth,.003)
        B=pt(inner,-depth,.003)
        C=pt(nose,-depth-slope,grade+.014)
        D=pt(-nose,-depth-slope,grade+.014)
        solid(s,"soffit",[A,D,C,B])
        for j in range(31):
            a=A.lerp(D,j/31)
            b=B.lerp(C,j/31)
            c=B.lerp(C,(j+1)/31)
            h=A.lerp(D,(j+1)/31)
            solid(s,tint("bluestone",seed),[p+Z*.008 for p in [a,h,c,b]])
            beam(s,"joint",a+Z*.008,b+Z*.008,.018,.009)
        for p,q in ((A,D),(B,C)):
            solid(s,"old5",[p,q,pt(q.x,q.y,grade),pt(p.x,p.y,grade)])
            beam(s,"granite",p+Z*.164,q+Z*.164,.198,.344)
            if west:
                for i in range(17):
                    v=p.lerp(q,i/16)
                    rod(s,"blackened",v,v+Z*.931,.034)
                rod(s,"inox",p+Z*.913,q+Z*.913,.047)
        finish(s,"slope",g)
        s=skin()
        # Four and six fans, each with 14 risers and a trowelled nosing.
        for d in (-1,1):
            def at(q,t,z):
                return pt(d*(inner+q*width+t*(nose-inner+.46*q)),-depth-t*run,z)
            for i in range(count):
                for j in range(14):
                    z=grade*j/14
                    a=at(i,j/14,z)
                    b=at(i+1,j/14,z)
                    c=at(i+1,(j+1)/14,z)
                    e=at(i,(j+1)/14,z)
                    prism(s,"honey1" if j%5 else "honey5",[(p.x,p.y) for p in [a,e,c,b][::d]],grade,z)
                    beam(s,"coping",c-.012*Z,e-.012*Z,.1,.026)
                    for k in (.144,.175):
                        beam(s,"joint",c+.001*Z+Y*k,e+.001*Z+Y*k,.013,.005)
            for i in range(1,count+1):
                A=at(i,0,.39)
                B=at(i,1,grade+.39)
                beam(s,"honey3",A,B,.231,.553)
                beam(s,"sillar4",A+Z*.291,B+Z*.291,.254,.061)
                if i==count:
                    solid(s,"honey5",[A,B,B-Z*.39,A-Z*(.39-grade)])
                    for k in range(5):
                        p=A.lerp(B,k/4)
                        rod(s,"blackened",p,p+Z*.613,.031)
                    rod(s,"blackened",A+.603*Z,B+.603*Z,.042)
        finish(s,"street-flight",g)
        s=skin()
        for d in (-1,1):
            if not west:
                p=pt(d*15.328,-depth+.831,.015)
                turn(s,"oxide-bronze",[(.218,0),(.264,.273),(.148,.478),(.081,.691),
                     (.065,4.231),(.182,4.379),(.491,4.425),(.546,4.553),(.139,4.617)],24,p)
                drum(s,"opal",.437,4.363,4.425,24,p)
            for j in range(6):
                p=pt(d*(spread-.502),-depth+1.462+1.483*j,.246)
                box(s,"honey1",p,(1.276,1.495,.502),bevel=.039)
                for n in range(7):
                    q=p+pt(sample(seed,-.33,.33),sample(seed,-.557,.557),sample(seed,.223,.566))
                    oval(s,"foliage"+str(int(sample(seed,0,4))),q,(.478,.489,.347),9,6,.068)
        finish(s,"entry-edge",g)

# Assembly: block
def block(root):
    palette()
    seed=[46714]
    grade=GRADE+.04
    # Low, unfinished work yards. Local approximations at Glory and at
    # the second sacristy, not new towers or a completed perimeter.
    s=skin()
    for d in (-1,1):
        p=pt(29.775*d,-49.381,grade)
        box(s,"soffit",p-Z*grade/2,(14.67,22.934,-grade))
        box(s,"coping",p-Z*(grade+.064),(12.95,21.811,.151))
        turn(s,"precast",[(5.032,2.269),(5.034,2.895),(5.918,2.895),(5.913,2.263)],72,p)
        for j in range(18):
            a=tau*j/18
            b=p+pol(a,5.433,2.816)
            drum(s,"cladding",.246,0,.31,12,b,bevel=.013)
            for k in range(7):
                q=b+pol(tau*k/7,.16,.306)
                rod(s,"rust",q,q+Z*sample(seed,.79,1.283),.018,6)
        for i in range(9):
            y=-38.187-i*2.832
            h=sample(seed,.074,.181)
            box(s,"ragstone",(d*37.962,y,grade+1.472),(.764,2.843,2.942))
            box(s,"sillar1",(d*37.962,y,grade+2.933),(.953,2.843,h))
        rect(s,"honey2",d*30-8,-61.618,grade,d*30+8,-60.211,1.176)
    # Plinths on the eastern portion of Provença.
    rect(s,"precast",19.603,27.763,grade,39.055,51.836,.016)
    for j in range(6):
        box(s,"soffit",(29.359,30.783+j*3.457,.177),(18.535,3.409,.331))
    for j in range(7):
        p=pt(38.838,29.393+j*3.41,grade)
        box(s,"granite",p+Z*2.66,(.658,.528,5.311))
        box(s,"slatestone",p+Z*5.387,(.703,3.415,.133))
        beam(s,"soffit",p+Z*5.269,p-X*5.64+Z*5.601,.154,.269)
    rect(s,"soffit",33.106,27.836,2.983,39.077,51.636,3.105)
    rect(s,"honey1",38.924,27.856,grade,39.299,51.661,.201)
    rect(s,"honey5",19.471,51.448,grade,39.164,51.815,1.167)
    for j in range(16):
        p=pt(20.832+j*1.137,51.651,1.074)
        box(s,"coping",p,(1.102,.478,.373))
        box(s,"zinc",p+1.043*Z,(1.124,.119,1.927))
        beam(s,"inox",p-X*.562,p-X*.562+Z*2.195,.06)
    finish(s,"construction-fronts",root)
    # The visitor passages flank the base of the Nativity portico.
    s=skin()
    for d in (-1,1):
        p=pt(45.743,23.163*d,grade)
        box(s,"granite",p+.29*Z,(10.674,5.294,.587))
        for j in range(5):
            x=-5+j*2.051
            for i in [-1,1]:
                q=p+X*x+Y*(i*2.327)
                beam(s,"cladding",q,q+Z*3.696,.164)
                box(s,"warm-glass" if j%3 else "cladding",q+Z*1.912+X*.995,(1.972,.149,3.419))
            q=p+X*x+Z*3.827
            box(s,"zinc",q,(2.103,5.984,.143))
            beam(s,"soffit",q+X*.293-Y*3,q+X*.293+Y*3,.069,.189)
        for i in [-1,1]:
            q=p+X*(.032+5.012*i)
            box(s,"honey4",q+Z*1.961,(.134,4.791,3.493))
            box(s,"lancet",q+Z*1.242+X*.111,(.157,2.11,2.47))
            beam(s,"coping",q+Z*1.99+X*.203,q+Z*2.562+X*.203,.131,.068)
        for i in range(4):
            box(s,"coping",p+X*(5.434+i*.338)+Z*(.522-i*.151),(1.256,4.821,.099))
        for j in range(5):
            p=pt(53.832+j*1.553,19.36*d,grade)
            for i in range(6):
                q=p+Y*(i*d*1.444)
                rod(s,"inox",q,q+.94*Z,.046)
                drum(s,"blackened",.167,.007,.066,16,q)
                if j!=4:
                    A=q+.873*Z
                    B=A+1.553*X
                    tube(s,"oxide-bronze",[A.lerp(B,t)+Z*(.497*(t-.5)**2-.124) for t in (0,.2,.4,.6,.8,1)],.023,6)
                if j==4 and i%2:
                    rod(s,"blackened",q+.851*Z,q+.851*Z-Y*(1.444*d),.038)
    finish(s,"visitor-route",root)
    # Inclined pickets and woven upper rail around the school.
    s=skin()
    lines=[[(-64,-40),(-57.5,-50),(-46,-50),(-46,-22),(-60,-22),(-64,-26),(-64,-34.5)],
           [(-67,-20),(-67,-43),(-50,-60),(-42,-60)],
           [(-40,-63),(-32,-63),(-24,-63),(-22,-63)],
           [(22,-63),(40,-63),(50,-63),(68,-45),(68,-12)],
           [(68,12),(68,35),(49,54),(41,54)],
           [(-67,11),(-67,37),(-50,54),(-42,54)]]
    for j,line in enumerate(lines):
        h=1.313 if j==0 else 1.836
        for a,b in zip(line,line[1:]):
            p=pt(*a,grade)
            q=pt(*b,grade)
            n=ceil((p-q).length/.291)
            v=(q-p)/n
            beam(s,"slatestone",p+Z*.093,q+Z*.093,.097,.102)
            beam(s,"blackened",p+Z*h,q+Z*h,.057)
            for k in range(n):
                c=p+k*v
                beam(s,"blackened",c,c+Z*h,.044)
                if k+1<n:
                    beam(s,"leads",c,c+Z*h+v,.072,.048)
                    r=Z*h+c
                    tube(s,"blackened",[r+v*.5*(1-cos(t))+Z*.107*sin(t) for t in circle(0,pi,6)],.017,6)
            for k in range(0,n,7):
                c=p+v*k
                drum(s,"leads",.059,0,h+.025,8,c)
    finish(s,"iron-boundary",root)
    # Isolated tree pits. Keep the actual two entrance paths clear.
    s=skin()
    for j,(x,y,_) in enumerate(PLANE_TREES):
        p=pt(x,y,grade)
        box(s,"joint",p+Z*.019,(1.572,1.572,.039))
        for k in range(4):
            w=pi*k/2
            beam(s,"precast",p+pol(w,.813,.028,-.869),p+pol(w,.813,.028,.869),.137,.058)
        for i in range(3):
            b=tau*i/3+2.399*j
            beam(s,"bark",p+pol(b,.464,0),p+pol(b,.342,1.327),.058)
            beam(s,"blackened",p+pol(b,.352,1.219),p+Z*1.239,.028)
    finish(s,"plane-tree-grates",root)

# Assembly: stone_core
def stone_core(root):
    palette()
    seed=[7816]
    s=skin()
    # The platforms are surveyed in the construction reports. Use an
    # estimated seven turns of 48 rises. The core grows towards the tower
    # skin and meets the upper floor tangentially at the landing.
    n=336
    dz=(143.5-85)/n
    turn=48
    inner=1.912
    def polar(i,r,z=0):
        return pol(tau*i/turn,r,85+i*dz+z)
    def width(i):
        return 3.236+.684*(i/n)**1.61
    def rim(i,z=0):
        return polar(i,width(i),z)
    for i in range(n):
        a=tau*i/turn
        b=tau*(i+1)/turn
        z=85+dz*(i+1)
        w1=width(i)
        w2=width(i+1)
        foot=[pol(a,inner,z),pol(a,w1,z),pol(b,w2,z),pol(b,inner,z)]
        # Actual treads on a continuous load-bearing helical ribbon.
        lo=[p-Z*(.366 if j<2 else .366-dz) for j,p in enumerate(foot)]
        loft(s,tint("sillar",seed),[lo,foot],smooth=False,caps=True)
        for j in range(3):
            r=a+.0126*j
            beam(s,"joint",pol(r,inner+.121,z),pol(r,w1-.117,z),.008,.003)
        A=rim(i)
        B=rim(i+1)
        beam(s,"travertine",A-.096*Z,B-.096*Z,.15,.409)
        if i<turn:
            # Close the annular wall below the first turn so the lowest
            # flights land on masonry, including behind the access leaves.
            rows=[]
            for k in (i,i+1):
                rows.append([pol(tau*k/turn,r,h) for r,h in
                             [(1.511,84.946),(1.868,84.946),(1.868,85.108+dz*k),(1.511,85.108+dz*k)]])
            loft(s,tint("honey",seed),rows,smooth=False,caps=True)
        # Belts of masonry round the empty lift well, with narrow
        # openings on the side facing the inner walk.
        for j in range(9):
            p=polar(i,inner-.216,.29+j*.947)
            q=polar(i+1,inner-.216,.29+j*.947)
            if i+j*.947/dz>=n: continue
            if not (j in (1,2,3,4) and i%8 not in (0,1,7)):
                beam(s,tint("honey",seed),p,q,.357,1.218)
        if i%8 not in (0,1,7) and i<n-26:
            beam(s,"leads",polar(i,inner-.246,.422),polar(i,inner-.246,4.432),.034)
        if i%8==1:
            w=polar(i,inner+.097,.513)
            beam(s,"brass",w,w+Z*.48,.075,.113)
            beam(s,"lit",w+pol(a,.048),w+Z*.441+pol(a,.048),.054,.083)
        if i%2==0:
            rod(s,"leads",A+Z*.039,A+Z*1.211,.031)
            for j in range(2):
                a0=i+.57+j*.54
                rod(s,"leads",rim(a0,.107),rim(a0,1.07),.016,7)
        for z in (.217,1.051,1.201):
            rod(s,"oxide-bronze",A+z*Z,B+z*Z,.022 if z<1.2 else .053)
        rod(s,"inox",polar(i,inner+.115,1.119),polar(i+1,inner+.115,1.119),.046)
        if i%4==0:
            rod(s,"inox",polar(i,inner-.046,.94),polar(i,inner+.116,1.115),.025)
    p=Y*1.906+Z*85.016
    for x in (-.415,.415):
        P=p+X*x
        box(s,"blackened",P+Z*1.33,(.861,.135,2.66))
        box(s,"leads",P+Z*1.27+.075*Y,(.816,.042,2.51))
    box(s,"honey2",p+Z*2.703-Y*.188,(1.929,.631,.187))
    for d in (-1,1):
        box(s,"satin",p+X*.912*d+Z*1.365-Y*.16,(.216,.712,2.726))
    finish(s,"seven-turn-stair",root,risers=n)
    s=skin()
    # A half-ring aperture over the final twenty-four risers.
    annulus(s,"sillar2",1.854,4.249,142.931,143.5,96,(0,pi))
    annulus(s,"sillar0",3.96,4.258,142.937,143.5,96,(pi,tau))
    annulus(s,"sillar2",1.627,1.914,142.92,143.5)
    drum(s,"joint",1.746,143.16,143.5,64)
    for j in range(48):
        a=j*pi/48
        b=(j+1)*pi/48
        for r in (1.796,3.956):
            rod(s,"oxide-bronze",pol(a,r,143.51),pol(a,r,144.538),.032,8)
            rod(s,"brass",pol(a,r,144.538),pol(b,r,144.538),.042)
    for r in range(12):
        q=pol(pi,1.835+r*.189,143.5)
        rod(s,"leads",q,q+1.066*Z,.023,8)
    rod(s,"golden",pol(pi,1.782,144.561),pol(pi,3.973,144.561),.041)
    finish(s,"upper-platform",root)
    s=skin()
    # The circular wall at the 85 m entrance has four independent doors
    # and an archivolt below the outer stone panels.
    for j in range(4):
        a=pi/4+pi*j/2
        u=ort(a)
        d=pol(a)
        P=pol(a,8.448,85)
        rows3(s,"sillar3",P,-u,Z,[(-1.141,.019),(1.141,.019),(1.141,2.591),(0,3.325),(-1.141,2.591)],.347)
        p=P-.11*d
        for k in (-1,1):
            q=p+u*(.42*k)
            box(s,"oxide-bronze",q+Z*1.223,(.823,.095,2.432),a)
            box(s,"warm-glass",q+Z*1.365-.061*d,(.678,.05,1.849),a)
            rod(s,"brass",q-d*.168-u*(.344*k)+.7*Z,q-d*.168-u*(.344*k)+Z*1.528,.029)
            beam(s,"brass",q-.465*d+Z*2.945,q-.465*d+Z*3.126,.084)
        Q=p-.456*d+Z*2.843
        box(s,"lit",Q,(1.147,.106,.151),a,bevel=.018)
        box(s,"sillar2",Q+.142*d+.134*Z,(1.279,.473,.162),a)
    for r in (4.186,4.237,8.012,8.057):
        ring(s,"brass",r,84.99,.022,96)
    finish(s,"inner-portals",root)

# Assembly: plane_trees
def platanus(seed):
    s=skin()
    def r(a,b): return sample(seed,a,b)
    for i,h in enumerate("455635 586338 6e8041 89944e 939e57 748943 849554".split()):
        finishes["plat"+str(i)]=(h,.007,.827)
    z=.294
    taper(s,"bark",[pt(.0,0,.0),pt(.003,.006,.07),pt(-.008,-.003,.197),pt(0,.01,z)],.018,.013,12)
    # Tiered crotches. Each twig gets leaves on both sides. The leaves
    # are folded pairs of deltoids rather than camera-facing textures.
    for j in range(6):
        a=j*2.399
        P=pt(0,.01,z)
        v=pol(a)
        Q=P+.127*Z+v*.064
        R=pol(a+.212,r(.098,.148),r(.591,.71))
        taper(s,"bark",[P,Q,Q.lerp(R,.682)+Y*r(-.035,.036),R],.013,.007,8)
        for i in range(6):
            t=(i+.34)/6
            C=Q.lerp(R,t)
            d=a+(-1 if i%2 else 1)*r(.123,1.447)
            D=C+Z*r(.116,.287)+pol(d,r(.061,.144))*(1-t*.754)
            taper(s,"bark",[C,C.lerp(D,.458)+pol(d,.024),D],.0057,.0019,7)
            for k in range(5):
                az=k*2.399+i
                S=C.lerp(D,r(.28,.81))
                T=D+pol(az,r(.028,.102),r(-.053,.105))
                taper(s,"cedar",[S,T],.0023,.0011,5)
                for b in range(5):
                    node1=T+pol(az+b*2.399,r(.014,.056),r(-.024,.054))
                    tint=max(0,min(6,int(r(.0,4.27)+2*(T.z-.426)+r(0,1.19))))
                    if b<3:
                        taper(s,"cedar",[T,node1],.0016,.0006,4)
                    oval(s,"plat"+str(tint//2),node1,(.034,.036,.032),6,4,.16)
                    for f in range(9):
                        angle=az+f*2.399
                        v1=pol(angle,r(.022,.049),r(-.029,.045))
                        mid=node1+v1
                        V=ort(angle)*r(.008,.018)
                        W=pt(-V.y,V.x,r(-.012,.014))
                        A=mid-.825*W
                        B=mid+W
                        other=Z*r(-.009,.009)
                        k1="plat"+str(min(6,tint+(1 if f%3==1 else 0)))
                        solid(s,k1,[A,B,mid+V+other])
                        solid(s,k1,[A,mid-V+other,B])
    return s

def plane_trees(root):
    palette()
    for i,(x,y,h) in enumerate(PLANE_TREES):
        p=pt(x,y,GRADE+.04)
        a=2.399*i
        if i==0:
            src=finish(platanus([24267]),"street-tree",root,p,a)
            src.scale=(h,)*3
        else: repeat(src,root,p,a,(h*(.981+.116*sin(5*i)),h,h))

# Assembly: mineral
# Seamless stone made in the authoring scene. No external image files.
def aggregate(n):
    seed=[16688]
    # Independent periodic fields allow chips within veins within beds.
    level=[.0]*(n*n)
    for size,scale in [(6,.57),(15,.327),(38,.243),(87,.186),(180,.139)]:
        samples=[[sample(seed,-1,1) for x in range(size)] for y in range(size)]
        u=[]
        for x in range(n):
            f=x*size/n
            i=int(f)
            v=f-i
            u.append((i,(i+1)%size,v*v*(3-2*v)))
        for y,(a,b,v) in enumerate(u):
            for x,(c,d,t) in enumerate(u):
                lo=samples[a][c]*(1-t)+samples[a][d]*t
                hi=samples[b][c]*(1-t)+samples[b][d]*t
                level[y*n+x]+=(lo*(1-v)+hi*v)*scale
    pits=[.0]*(n*n)
    for j in range(n*n//16):
        a=int(sample(seed)*n)
        b=int(sample(seed)*n)
        r=sample(seed)
        radius=1 if r<.89 else 2 if r<.993 else 4
        for y in range(-radius,radius+1):
            for x in range(-radius,radius+1):
                k=((b+y)%n)*n+(a+x)%n
                pits[k]+=max(0,1-(x*x+y*y)/(radius*radius))*.241
    albedo=[]
    heights=[]
    for j,t in enumerate(level):
        grit=sample(seed,-.133,.141)
        c=min(1,max(.19,.905+.216*t+.744*grit-pits[j]*.783))
        albedo.extend([c,c,c,1])
        heights.append(2.6*t+grit*.86-pits[j]*1.23)
    normals=[]
    for j,h in enumerate(heights):
        x=(heights[j//n*n+(j-1)%n]-heights[j//n*n+(j+1)%n])*.92
        y=(heights[j-n]-heights[(j+n)%(n*n)])*.92
        k=.5/sqrt(1+x*x+y*y)
        normals.extend([.5+x*k,.5+y*k,.5+k,1])
    images=[]
    for name,data in [("Grains",albedo),("Relief",normals)]:
        img=bpy.data.images.new("Temple-"+name,n,n,alpha=False)
        images.append(img)
        if name=="Relief": img.colorspace_settings.name="Non-Color"
        img.pixels.foreach_set(data)
        img.update()
        img.pack()
    return images

def mineral(root):
    palette()
    grain,relief=aggregate(512)
    stone=set()
    for key,mat in materials.items():
        if not key.startswith(("honey","old","sillar","shell","blue","travertine","ragstone","joint","weathering")):
            continue
        stone.add(mat)
        nt=mat.node_tree
        bs=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
        tex=nt.nodes.new("ShaderNodeTexImage")
        tex.image=grain
        tex.location=(-895,324)
        mult=nt.nodes.new("ShaderNodeMix")
        mult.location=(-512,324)
        mult.data_type="RGBA"
        mult.blend_type="MULTIPLY"
        mult.inputs[0].default_value=1
        mult.inputs[6].default_value=bs.inputs["Base Color"].default_value
        nt.links.new(tex.outputs[0],mult.inputs[7])
        nt.links.new(mult.outputs[2],bs.inputs["Base Color"])
        normal=nt.nodes.new("ShaderNodeNormalMap")
        normal.location=(-512,-92)
        normal.inputs[0].default_value=.91 if key.startswith("old") else .61 if key.startswith("honey") else .274
        tex=nt.nodes.new("ShaderNodeTexImage")
        tex.image=relief
        tex.location=(-895,-92)
        nt.links.new(tex.outputs[0],normal.inputs[1])
        nt.links.new(normal.outputs[0],bs.inputs["Normal"])
    # Metre-scaled box projection per facet. Avoid generating unique
    # textures per object or splitting linked belfries into loose copies.
    meshes={o.data for o in workshop["scene"].objects if o.type=="MESH"}
    for mesh in meshes:
        slots=[mat in stone for mat in mesh.materials]
        if not any(slots): continue
        uv=mesh.uv_layers.new(name="Quarry")
        xyz=[tuple(v.co) for v in mesh.vertices]
        co=[.0]*(2*len(mesh.loops))
        for f in mesh.polygons:
            if not slots[f.material_index]: continue
            x,y,z=f.normal
            i=0 if abs(x)>max(abs(y),abs(z)) else 2 if abs(z)>abs(y) else 1
            a,b=(i+1)%3,(i+2)%3
            for k,j in enumerate(f.vertices):
                p=xyz[j]
                h=(f.loop_start+k)*2
                co[h]=p[a]*.7397
                co[h+1]=p[b]*.7397
        uv.data.foreach_set("uv",co)
        mesh.update()

# Assembly: ground_datum
def ground_datum(root):
    root.rotation_euler.z=-pi/2
    root.location.z=-GRADE
