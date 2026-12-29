"""Great Clock, Westminster | restored colours, 1:00, metres.

-Z points downwards. Local -Y faces roughly west, +X towards the
Palace. Z=0 is street level. The building stops at the southern
party wall. No image planes or external fonts. Elevation stations
fit to a set of overlapping photographs, not a measured section.
The Great Bell and the clock train are independent, static studies.
"""

finishes.update({
    "anston":("d7bb90",.028,.638),"dressed":("e4cfa7",.027,.602),
    "clipsham":("d4b78b",.027,.692),"retained":("cbb086",.032,.702),
    "worn":("c3a77e",.032,.687),"wash":("b79971",.02,.704),
    "soot":("867050",.022,.78),"shaded":("9c835f",.027,.732),
    "gargoyle":("bf9f74",.035,.676),"mortar":("a08762",.012,.831),
    "hopton":("b0a393",.02,.702),"pennant":("8b8175",.024,.8),
    "gate":("242c2b",.491,.389),"sash":("3d332d",.312,.51),
    "black":("18181b",.089,.671),"leaded":("233138",.487,.213),
    "toplight":("394444",.57,.26),"ash":("7e7974",.428,.337),
    "bronze":("65543a",.552,.378),"alloy":("9f8660",.56,.365),
    "aging":("666967",.438,.481),"lip":("ada079",.628,.313),
    "bridge":("3a3c3e",.659,.348),"web":("282827",.593,.414),
    "shackle":("595658",.68,.318),"handle":("462a1d",.027,.428),
    "brass":("bb893b",.725,.256),"rack":("bea060",.746,.254),
    "pewter":("74736f",.742,.277),"cap":("aaabad",.726,.241),
    "hoist":("736756",.515,.395),"cast":("292725",.64,.337),
    "iron":("43444b",.528,.424),"slate":("53535b",.396,.5),
    "pitch":("42434a",.413,.458),"flange":("33333b",.537,.418),
    "fold":("57565c",.424,.417),"dentil":("635e5e",.665,.358),
    "leaf":("ecba4d",.728,.235),"or":("ffd778",.627,.267),
    "gilt":("ce912c",.726,.283),"bob":("bd8032",.69,.25),
    "tarnish":("966829",.615,.382),"crown":("f3c85a",.77,.229),
    "prussian":("052c54",.438,.293),"enamel":("0c3962",.466,.234),
    "lapis":("164672",.432,.282),"navy":("082343",.391,.282),
    "pale":("a48166",.31,.386),"tin":("b1ac9a",.46,.389),
    "cross":("af2530",.32,.32),"argent":("f3f0e3",.27,.277),
    "trefoil":("1b614b",.345,.335),"reed":("4b8045",.302,.321),
    "azure":("1a456e",.39,.3),"violet":("7c4778",.309,.333),
    "glass":("3c444c",.455,.174),"amber":("ba6c34",.31,.23),
    "birch":("dfc384",.016,.551),"wall":("efe2c4",.02,.793),
    "clay":("a25d3c",.04,.717),"walnut":("6b4533",.043,.525),
    "tile":("824e3f",.021,.418),"timber":("b6894a",.058,.519),
    "linen":("eae5d4",.016,.651),"riser":("73675e",.076,.731),
    "bellmetal":("767778",.492,.448),"weld":("6b6a62",.577,.46),
    "frieze":("818582",.51,.388),"hollow":("696766",.528,.474),
    "whitewash":("978f82",.261,.492),"rust":("664333",.529,.412),
    "oakstage":("ac9479",.05,.669),"greywood":("aa998b",.03,.756),
    "stock":("83817c",.547,.322),"wheel":("573733",.404,.382),
    "nut":("936b4b",.403,.331),"spanner":("377059",.414,.395),
    "raw":("816251",.476,.371),"lampcase":("c5c1b4",.358,.375),
    "frost":("e6e6f0",.113,.318),"greenlight":("e1e5cc",.109,.322),
})

AXLE=55.
DIAL=6.467
SIDES=("west","south","east","north")
STATIONS=(0.,9.24,11.24,17.19,20.23,29.34,38.45,47.56)

# Assembly helpers

def panel(s,k,pts,z0,z1):
    # Closed profile, caller may use either winding. Work in XY then rotate.
    q=[]
    for p in pts:
        if not q or hypot(p[0]-q[-1][0],p[1]-q[-1][1])>.00001:q.append(p)
    if hypot(q[0][0]-q[-1][0],q[0][1]-q[-1][1])<.00001:q.pop()
    area=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))
    prism(s,k,q if area>0 else list(reversed(q)),z0,z1)

def facade(s,k,pts,near,far):
    # Extrude an XZ elevation outwards, towards -Y.
    n=len(s["v"])
    panel(s,k,pts,near,far)
    stand(s,n)

def stand(s,n=0):
    s["v"][n:]=[(x,-z,y) for x,y,z in s["v"][n:]]

def spin_at(s,n,a,x=0,y=0,h=0):
    c,d=cos(a),sin(a)
    s["v"][n:]=[(x+u*c-v*d,y+u*d+v*c,z+h) for u,v,z in s["v"][n:]]

def local(p,a,x=0,y=0):
    u,v=p
    return x+u*cos(a)-v*sin(a),y+v*cos(a)+u*sin(a)

def quarters(s,name,root,at=origin,axes=(0,1,2,3),**kw):
    first=None
    for i in axes:
        a=i*pi/2
        where=radial(a,-at[1],at[2],at[0])
        if first is None:
            first=finish(s,name,root,where,a,**kw)
            obj=first
        else:obj=repeat(first,root,where,a)
        if "display_layer" in kw:obj["display_layer"]=kw["display_layer"]+"-"+SIDES[i]
    return first

def clockset(s,name,root,**kw):
    stand(s)
    if "display_layer" not in kw:kw["display_layer"]="dial"
    return quarters(s,name,root,(0,-DIAL,AXLE),**kw)

def sq(z,t):
    return [(x*t,y*t,z) for x,y in ((1,1),(-1,1),(-1,-1),(1,-1))]

def square_lip(s,k,profile):
    for (r,h),(t,z) in zip(profile,profile[1:]+profile[:1]):
        loft(s,k,[sq(h,r),sq(z,t)],smooth=False)

def vpath(s,k,pts,y,r,n=8):
    tube(s,k,[(x,-y,z) for x,z in pts],r,n)

def wire(s,k,pts,z,r,n=8):
    tube(s,k,[(x,y,z) for x,y in pts],r,n)

def polar(r,a):
    return (r*cos(a),r*sin(a))

def quad(s,k,x,z,y,w,h,d,b=0):
    box(s,k,(x,-y,z),(w,d,h),bevel=b)

def gem(s,k,x,y,z,w,h,rise,n=4,start=0):
    row=[(x+w*cos(i*tau/n+start),y+h*sin(i*tau/n+start),z) for i in range(n)]
    loft(s,k,[row,[(x,y,z+rise)]],smooth=False)
    solid(s,k,row[::-1])

def collar(s,k,x,y,z,r,h,n=12):
    turn(s,k,[(r*.8,z-h/2),(r*.94,z-.47*h),(r,z-.22*h),(r,z+.21*h),
              (.96*r,z+.43*h),(.87*r,z+.5*h)],n,(x,y,0))

def hood(x,z,w,h,profile=0,small=False):
    # Glazed opening or a blind cusped head, from left spring to right.
    if profile==0:
        half=curve([(-1.,0.),(-.936,.29),(-.748,.57),(-.435,.807),(0.,1.)],2 if small else 4)
    elif profile==1:
        half=curve([(-1.,0.),(-.952,.244),(-.788,.385),(-.548,.411)],2 if small else 3)
        half+=curve([(-.548,.411),(-.595,.621),(-.452,.827),(-.211,.941),(0.,1.)],2 if small else 3)[1:]
    else:
        half=curve([(-1.,0.),(-.901,.159),(-.709,.22),(-.598,.183)],3)
        half+=curve([(-.598,.183),(-.744,.411),(-.61,.588),(-.442,.604),(-.32,.527)],3)[1:]
        half+=curve([(-.32,.527),(-.402,.764),(-.29,.906),(0.,1.)],3)[1:]
    return [(x+u*w/2,z+v*h) for u,v in half+[(-a,b) for a,b in half[-2::-1]]]

def relief(s,k,outer,inner,y0,y1):
    # Section follows both edges. Reverse orientation if the curves
    # run anticlockwise about the hollow they frame.
    if len(outer)!=len(inner):raise ValueError("Unequal moulding lengths")
    p,q,r=outer[0],outer[1],inner[0]
    flip=(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])>0
    rows=[]
    for (a,b),(u,v) in zip(outer,inner):
        row=[(a,-y0,b),(a,-y1,b),(u,-y1,v),(u,-y0,v)]
        rows.append(row[::-1] if flip else row)
    loft(s,k,rows,smooth=False,caps=True)

def tracery(s,x,y,z,w,h,kind=1,stone="dressed",size=.042,back=True):
    small=w<.49
    arch=hood(x,z,w,h,kind,small)
    high=hood(x,z,w+size*2,h+size*1.35,kind,small)
    if back:facade(s,"soot",[(x-w*.5,z-.038)]+arch+[(x+w*.5,z-.038)],y-.119,y-.067)
    relief(s,stone,high,arch,y-.103,y)
    vpath(s,"anston",high,y+.005,.37*size,5 if small else 7)

def lobes(s,x,y,z,r,k="dressed",n=4,fill="shaded",w=.013):
    start=len(s["v"])
    points=[((r-w)*(1+.214*cos(n*a))*cos(a),(r-w)*(1+.214*cos(n*a))*sin(a))
            for a in circle(0,tau,n*8)]
    if fill:panel(s,fill,points[:-1],-.061,-.011)
    wire(s,k,points,0,w,7)
    s["v"][start:]=[(x+u,-y-b,z+v) for u,v,b in s["v"][start:]]

def rose(s,x,y,z,r,k="anston",seed="dressed",n=5):
    # Individual petal lips and turned-over tips.
    start=len(s["v"])
    for j in range(n):
        a=j*tau/n
        path=[local((r*u,r*v),a) for u,v in ((.08,0),(.41,-.344),(.74,-.421),
              (.955,-.245),(1,0),(.92,.254),(.694,.43),(.387,.344))]
        loft(s,k,[[(u,v,0) for u,v in path],
                  [(u*.915,v*.915,.325*r) for u,v in path],
                  [(*local((r*.552,0),a),r*.176)]],smooth=True)
    oval(s,seed,(0,0,.36*r),(.377*r,.377*r,.295*r),10,6)
    s["v"][start:]=[(x+u,-y-b,z+v) for u,v,b in s["v"][start:]]

def niche(s,x,y,z,w,h,k="anston",trim="dressed",open_head=False):
    s0=z+h-.66*w
    for d in (-1,1):
        quad(s,k,x+d*w*.5,(s0+z)*.5,y-.046,.05,s0-z,.095)
        rod(s,trim,(x+d*w*.5,-y,z),(x+d*w*.5,-y,s0),.022,8)
    tracery(s,x,y,s0,w,.66*w,1,trim,min(.046,.133*w),not open_head)
    vpath(s,k,hood(x,s0,w*1.09,.75*w,0,w<.49),y-.006,.021,5 if w<.49 else 8)

def sequence(s,x,z,y,r,h,colour="anston"):
    pts=[(x-.913*r,z),(x,z+.5*h),(x+.913*r,z),(x,z-.5*h),(x-.913*r,z)]
    vpath(s,colour,pts,y,.024,8)
    lobes(s,x,y+.02,z,.66*r,"dressed",4,"wash",.021)

def blocks(s,x0,x1,y,lo,hi,d,stream,row=.49,length=1.27,gap=.009,bevel=False):
    r=max(1,round((hi-lo)/row))
    for j in range(r):
        v=x0
        z=lo+(hi-lo)*(j+.5)/r
        while v<x1-.005:
            span=length*(.56 if v==x0 and j%2 else sample(stream,.74,1.25))
            t=v+span
            if t>x1-.41*length:t=x1
            k=("anston","clipsham","retained","anston","anston","worn","clipsham",
               "dressed","clipsham","retained","anston")[int(sample(stream)*11)]
            quad(s,k,(v+t)*.5,z,y-d*.5+sample(stream,-.004,.006),t-v-gap,(hi-lo)/r-gap,d,.009 if bevel else 0)
            v=t

def ogee(s,k,x,span,y,z,h=.209,d=.157):
    for t,w,top,push in ((.08,.16,.74,0),(.252,.201,1,.02),(.461,.232,.793,-.023),
                         (.664,.191,.909,0),(.892,.229,1.03,.02)):
        quad(s,k,x,z+(t-.5)*h,y+d*(top-.64)*.59,span+push,w*h,top*d,.01)
    rod(s,"dressed",(x-span/2,-y-d*.456,z-.112*h),(x+span/2,-y-d*.456,z-.112*h),.11*h,9)

def shaft(s,x,y,z,h,r,k="anston",n=12):
    drum(s,k,r,z,z+h,n,(x,-y,0))
    for j in (0,1):
        p=1 if not j else -1
        o=z if not j else z+h
        profile=[(r*1.59,o),(r*1.59,o+.35*p*r),(r*1.27,o+.71*p*r),
                 (r*1.16,o+1.3*p*r),(r*1.42,o+1.46*p*r),(r*1.42,o+1.79*p*r),
                 (r*1.17,o+1.99*p*r),(r,o+2.24*p*r)]
        turn(s,"dressed",profile[::p],n,(x,-y,0),smooth=False)

def inscription(s,text,mid,total,height,y,shade,highlight):
    n0=len(s["v"])
    widths={"u":24,"D":48,"S":42,"R":39,"V":39,"m":36,"i":13,"l":15,"a":23,"c":14,
            "r":19,"o":24,"e":19,"p":24,"t":20,"n":24," ":19,"f":20,"v":25,
            "g":24,"s":23}
    scale=total/sum(widths[k] for k in text)
    x=mid-total/2
    for char in text:
        w=widths[char]

        def pen(pts,thick=5,round_tip=False):
            p=[(x+i*scale,height+(j-20)*.0074) for i,j in pts]
            if round_tip:p=curve(p,4)
            ribbon(s,shade,p,thick*scale,y,.062)
            if thick>=4:wire(s,highlight,p,y-.001,.0047,6)

        def bar(u,lo=0,hi=40):
            pen([(u,lo+3),(u,hi-3)],6.3)
            for z in (lo+5,hi-5):
                panel(s,shade,[(x+(u+i)*scale,height+(z-20+j)*.0074)
                                  for i,j in ((0,5),(-5.4,0),(0,-5),(5.4,0))],y-.063,y+.001)

        if char==" ":
            for offset in (-13,0,13):
                drum(s,highlight,.032,y-.067,y+.005,10,(x+.5*w*scale,height+offset*.0074,0),.005)
        elif char=="D":
            pen([(2,26),(8,35),(22,38),(34,35),(42,26),(43,15),
                 (34,5),(21,2),(9,8),(11,21),(20,25),(23,20),(20,17)],5,True)
            pen([(35,35),(40,29),(42,15),(39,10)],8,True)
        elif char=="V":
            pen([(4,37),(37,37),(20,2),(4,37)],3.3)
            pen([(5,36),(19,3)],6.2)
            pen([(4,2),(34,2)],3.4)
        elif char=="S":
            pen([(37,30),(32,36),(14,37),(5,32),(5,25),(13,20),(30,20),
                 (37,16),(36,7),(29,3),(13,3),(4,9)],5,True)
            pen([(9,20),(30,20)],8)
            pen([(38,38),(37,25)],3)
            pen([(4,1),(4,13)],3)
        elif char=="R":
            bar(9)
            pen([(1,36),(25,36),(33,31),(32,25),(24,21),(2,21)],4.4,True)
            pen([(18,21),(26,19),(31,11),(32,3)],5.8,True)
            pen([(27,3),(37,4)],3.6)
        elif char in ("m","n","o","a","v","g","p","u"):
            bar(5,-4 if char=="p" else 0)
            bar(w-6,-4 if char=="g" else 0)
            if char=="m":
                bar(17)
                for c in (5,17):pen([(c,36),(c+6,31),(c+12,36)],2.9)
            if char in ("o","a","n","g","p"):
                pen([(3,34),(12,38),(20,34)],3.8)
            if char in ("v","o","p","g","u"):
                pen([(3,5),(11,2),(20,6)],3.6)
            if char=="a":pen([(4,23),(17,19)],3.9)
            if char=="g":pen([(18,25),(13,17),(18,17)],3.1)
        elif char in ("l","i","c"):
            bar(6)
            if char=="c":pen([(6,38),(13,34)],4)
        elif char in ("f","t"):
            bar(9)
            pen([(1,27),(18,27)],3.8)
            if char=="t":pen([(16,28),(16,14),(19,16)],2.4)
            else:pen([(8,35),(17,35)],4)
        elif char=="s":
            pen([(18,33),(11,38),(5,35),(6,19),(17,19),(18,5),(9,2),(4,5)],5.4)
            pen([(2,1),(20,38)],3)
        elif char in ("e","r"):
            bar(6)
            pen([(5,35),(11,38),(16,32),(8,20)],3.2)
            pen([(7,18),(15,14)],3)
        x+=scale*w
    stand(s,n0)

def pennon(s,k,x,z,y,w,h,t=.048):
    path=[(x+w*u,z+h*v) for u,v in [(-.5,.5),(-.49,-.057),(-.45,-.174),
          (-.36,-.279),(-.221,-.376),(0,-.5),(.221,-.376),(.36,-.279),
          (.45,-.174),(.49,-.057),(.5,.5)]]
    facade(s,k,path,y-t,y)

def cross_shield(s,x,z,y,w,h,painted=True):
    k="argent" if painted else "anston"
    cross="cross" if painted else "dressed"
    pennon(s,k,x,z,y,w,h,.062)
    quad(s,cross,x,z+.057*h,y+.009,.975*w,.201*h,.024,.005)
    facade(s,cross,[(x+u*w,z+v*h) for u,v in [(-.102,.499),(.102,.499),(.102,-.447),
           (0,-.502),(-.102,-.447)]],y+.006,y+.033)

def bud(s,x,y,z,r,h,k="leaf"):
    turn(s,k,[(r*.437,z),(r*.773,z+.092*h),(r,z+.267*h),(r*.793,z+.393*h),
              (.49*r,z+.509*h),(.276*r,z+.589*h),(.438*r,z+.679*h),
              (.168*r,z+.908*h),(0,z+h)],12,(x,-y,0))
    for i in range(4):
        a=i*pi/2
        path=[(x+t*cos(a),-y+t*sin(a),z+v*h)
              for t,v in ((0,.443),(.86*r,.515),(r,.675),(.89*r,.735),(.73*r,.696))]
        tube(s,k,path,[r*.201,r*.17,r*.175,r*.197,r*.16],7)

def crownlet(s,x,y,z,r):
    turn(s,"leaf",[(.73*r,z),(.797*r,z+.118*r),(.87*r,z+.13*r),
               (.989*r,z+.278*r),(.986*r,z+.355*r),(.894*r,z+.377*r)],
               40,(x,-y,0))
    for i in range(8):
        a=i*pi/4
        arc=curve([(x+u*r*cos(a),-y+u*r*sin(a),z+h*r) for u,h in
             ((.969,.34),(1.07,.651),(.896,.879),(.393,1.139),(.104,1.42))],4)
        tube(s,"leaf",arc,.065*r,8)
        for t in (.231,.462,.694):
            m=a+t
            oval(s,"or",(x+r*cos(m),-y+r*sin(m),z+r*.287),(.071*r,)*3,8,5)
        path=[(x+r*1.018*cos(a+t),-y+r*1.018*sin(a+t),z+h*r) for t,h in
             ((0,.774),(.393,.396),(.786,.774))]
        tube(s,"or",path,r*.056,7)
        oval(s,"leaf",(x+1.067*r*cos(a),-y+1.067*r*sin(a),z+r*.735),(.099*r,.099*r,.165*r),10,7)
    bud(s,x,y,z+1.214*r,r*.199,.625*r)

def device(s,letter,x,y,z,r):
    # Small heraldic repoussé devices on the iron entablatures.
    w=.792*r
    h=.989*r
    field="trefoil" if letter in ("leek","thistle","shamrock","union") else "bridge"
    pennon(s,"leaf",x,z,y,w,h,.121*r)
    pennon(s,field,x,z+.009*r,y+.012*r,w*.9,h*.879,.021*r)
    d=y+.03*r
    n=len(s["v"])
    if letter=="portcullis":
        for k in range(-2,3):
            quad(s,"leaf",k*.111,.052,.018,.049,.555,.052)
            quad(s,"leaf",0,k*.107+.052,.034,.534,.044,.048)
            for j in range(-2,3):oval(s,"or",(k*.111,-.061,j*.107+.052),(.025,.015,.025),7,5)
            facade(s,"gilt",[(k*.111-.044,-.214),(k*.111+.044,-.214),(k*.111,-.32)],.01,.048)
    if letter in ("rose","union"):
        for count,size,c,rise in ((5,.296,"cross",.013),(5,.157,"argent",.103)):
            rose(s,0,rise,.065,size,c,"leaf",count)
        for j in range(5):
            a=j*tau/5+pi/5
            oval(s,"trefoil",(.211*cos(a),-.026,.065+.211*sin(a)),(.068,.034,.066),9,5)
    if letter=="lily":
        for t in (-1,1):
            vpath(s,"gilt",curve([(.021*t,-.084),(.11*t,.14),(.206*t,.166),(.249*t,.078),
                         (.202*t,.031),(.161*t,.083)],4),.046,.043,8)
            vpath(s,"or",[(.009*t,-.062),(.046*t,-.16),(.137*t,-.121)],.069,.029,8)
        facade(s,"leaf",[(0,.359),(.093,.19),(.032,.008),(.042,-.063),
                         (0,-.228),(-.041,-.063),(-.031,.01),(-.093,.19)],.006,.076)
        quad(s,"or",0,-.062,.09,.246,.057,.041,.011)
    if letter=="shamrock":
        for j in range(3):
            angle=j*tau/3+pi/2
            for f in (-1,1):
                a=angle+f*.365
                x1=.188*cos(a)
                z1=.06+.188*sin(a)
                oval(s,"reed",(x1,-.057,z1),(.102,.06,.098),11,7)
                rod(s,"reed",(0,-.043,.045),(x1,-.061,z1),.073,8)
                rod(s,"leaf",(0,-.114,.045),(x1,-.119,z1),.008,6)
        vpath(s,"reed",curve([(.01,.109),(0,-.031),(.031,-.169),(.112,-.291)],4),.079,.021)
    if letter in ("leek","union","thistle"):
        for t in (-1,1):
            for i in range(2):
                p=curve([(.021*t,-.209),(.047*t,-.104),(.107*t,.015),
                         (.228*t,.097+i*.122),(.268*t,.212+i*.104)],4)
                q=[(u,-.054,v-(.183 if letter=="thistle" else 0)) for u,v in p]
                taper(s,"reed",q,.037,.012,8)
                for u,yy,b in q[4:-2:4]:
                    oval(s,"trefoil",(u,yy,b),(.071,.035,.074),10,6)
        if letter=="thistle":
            oval(s,"violet",(0,-.067,.205),(.138,.064,.097),18,10)
            oval(s,"reed",(0,-.094,.104),(.141,.062,.089),14,9)
            for j in range(7):
                rod(s,"violet",((j-3)*.038,-.082,.176),((j-3)*.046,-.109,.333-.029*abs(j-3)),.017,6)
            rod(s,"leaf",(0,-.069,-.18),(0,-.086,.057),.031,7)
        if letter=="leek":
            oval(s,"argent",(0,-.082,-.157),(.057,.038,.119),13,9)
            for j in range(4):
                u=.04*(j-1.5)
                rod(s,"reed",(u,-.082,-.085),(u*1.345,-.077,.337-.027*j),.027,9)
    s["v"][n:]=[(x+u*r,-d+v*r,z+t*r) for u,v,t in s["v"][n:]]

def crest(s,x,y,z,step,h):
    # Patterned cast-iron parapet, with a gilt fleuron and gilt tabs.
    rod(s,"iron",(x,-y,z),(x,-y,z+h*.861),.019,8)
    for f in (-1,1):
        ctrl=curve([(x,z+.06*h),(x+.41*step*f,z+h*.282),(x+.375*step*f,z+.37*h),
                    (x+.115*step*f,z+.413*h),(x,z+.342*h)],4)
        vpath(s,"flange",ctrl,y,.017,7)
        ctrl=curve([(x,z+.527*h),(x+.33*step*f,z+.606*h),
                    (x+.317*step*f,z+.711*h),(x+.107*step*f,z+.75*h)],4)
        vpath(s,"iron",ctrl,y,.019,7)
        oval(s,"leaf",(x+.304*step*f,-y-.026,z+h*.622),(.041,.019,.061),9,6)
    for u in (.214,.768):
        n=len(s["v"])
        gem(s,"leaf",x,z+h*u,y+.013,.063,.077,.039)
        stand(s,n)
    bud(s,x,y,z+.802*h,.044*h,.196*h,"leaf")

def crocket(s,p,az,r,k="gilt"):
    x,y,z=p
    a,b=sin(az),-cos(az)
    c,d=cos(az),sin(az)
    for shift in (-1,1):
        u=shift*.43
        path=curve([(x+r*(i*a+j*c),y+r*(i*b+j*d),z+r*h) for i,j,h in
             ((0,0,0),(.58,.39*u,.53),(.92,u,1.08),(.731,.8*u,1.409),
              (.457,u,1.286),(.558,.93*u,1.005))],3)
        tube(s,k,path,.103*r,7)
        oval(s,k,path[-1],(.176*r,.17*r,.233*r),9,6)
    rod(s,k,p,(x+.301*r*a,y+.301*r*b,z+1.442*r),.069*r,8)
    oval(s,"leaf",(x+.312*r*a,y+.312*r*b,z+1.49*r),(.107*r,.127*r,.196*r),9,6)

def iron_spike(s,x,y,z,t,bottom):
    for r,h0,h1,k in ((.053,z,z+.47*t,"iron"),(.028,z+.47*t,z+t,"gilt")):
        drum(s,k,r,h0,h1,12,(x,-y,0))
    for frac in (.056,.392,.503,.894):
        collar(s,"leaf" if frac>.45 else "dentil",x,-y,z+t*frac,.076,.126,12)
    for a in (0,pi/2,pi,3*pi/2):
        for j in range(1 if bottom else 2):
            p=.682 if not j else .573
            pts=curve([(x+m*cos(a),-y+m*sin(a),z+t*(p+v)) for m,v in
                       ((0,-.107),(.051,-.046),(.159,-.01),(.291,.014),(.344,-.01))],5)
            taper(s,"leaf",pts,.036,.023,9)
            if bottom:
                for f in (-1,1):
                    oval(s,"leaf",(x+.331*cos(a),-y+.331*sin(a),z+t*p+f*.083),(.088,.083,.097),12,7)
            else:oval(s,"gilt",pts[-1],(.055,.055,.067),10,7)
        rod(s,"leaf",(x,-y,z+t*.866),(x+.157*cos(a),-y+.157*sin(a),z+t*.866),.017,9)
    oval(s,"leaf",(x,-y,z+t-.056),(.034,.034,.056),15,8)

def roof_width(z,upper):
    if upper:
        t=min(1,max(0,(91.363-z)/13.89))
        return .155+.556*t+2.071*t*t
    t=min(1,max(0,(72.042-z)/7.16))
    return 2.854+1.393*t+1.229*t*t

def iron_course(s,z,b,upper,stream):
    step=.429 if upper else .604
    w=roof_width(z,upper)
    t=roof_width(b,upper)
    key="pitch" if upper else "slate"
    a=max(1,ceil(w/step))
    for j in range(-a,a):
        x1=max(j*step,-w)
        x2=min((j+1)*step,w)
        if x2-x1<.001:continue
        lo=max(-t,min(x1,t))
        hi=min(t,max(x2,-t))
        if lo==hi:
            k=j*step if j>0 else (j+1)*step
            c,d=z,b
            for q in range(12):
                u=(c+d)/2
                if roof_width(u,upper)<abs(k):d=u
                else:c=u
            if c-z>.001:
                solid(s,key,[(x1,-w,z),(x2,-w,z),(k,-abs(k),c)])
            continue
        tone=(key,key,"fold","slate","slate","pitch")[int(sample(stream)*6)]
        # Each course has a shallow scalloped, overlapping foot.
        a1=-t-.003
        foot=[]
        rim=[]
        for i in range(13):
            v=i/12
            drop=.091*sin(pi*v) if z>65.001 else 0
            q=roof_width(z-drop,upper)
            foot.append((x1+v*(x2-x1),-q-.018,z-drop))
            rim.append((lo+v*(hi-lo),a1,b))
        loft(s,tone,[foot,rim],closed=False,smooth=False)
        loft(s,"flange",[[(x,y+.022,h+.004) for x,y,h in foot],foot],closed=False,smooth=False)
        tube(s,"iron",foot,.007,6)
    for j in range(-a+1,a):
        x=j*step
        if abs(x)>w-.014:continue
        u=b
        if abs(x)>t:
            c,d=z,b
            for i in range(12):
                v=(c+d)/2
                if roof_width(v,upper)<abs(x):d=v
                else:c=v
            u=c
        if u-z>.011:
            p=[(x,-roof_width(h,upper)-.031,h) for h in circle(z,u,3)]
            tube(s,"flange",p,.026 if not upper else .021,8)
            tube(s,"fold",[(r,y-.014,h) for r,y,h in p],.016,7)
            if u-z>.27:
                x1,y1,z1=p[1]
                quad(s,"dentil",x1,z1,-y1+.009,.077,.048,.056,.007)
    # Continuous backing closes all the mitres on the unlit interior.
    solid(s,"iron",[(w-.021,-w+.022,z+.01),(-w+.021,-w+.022,z+.01),
                    (-t+.021,-t+.022,b+.013),(t-.021,-t+.022,b+.013)])

def lucarne(s,x,z,upper=False):
    y=roof_width(z,upper)+.118
    w=.401 if upper else .536
    h=.012 if upper else .914
    rise=.386 if upper else .611
    d=y-roof_width(z+h+rise,upper)+.126
    if not upper:
        quad(s,"flange",x,z+h*.5,y-.036,w,h+.19,.038)
        for f in (-1,1):
            quad(s,"iron",x+f*w/2,z+h*.5,y-d*.5,.054,h+.071,d,.009)
            rod(s,"leaf",(x+f*w/2,-y,z-.056),(x+f*w/2,-y,z+h),.024,8)
            rod(s,"fold",(x+f*w*.39,-y-.009,z),(x+f*w*.39,-y-.009,z+h),.024,8)
        quad(s,"dentil",x,z,y-.076,w+.11,.073,.18,.007)
        quad(s,"iron",x,z+.065,y-.037,w+.123,.093,.087)
        quad(s,"black",x,z+.496,y+.005,w-.071,h-.073,.029)
        quad(s,"gilt",x,z+h,y-.028,w+.068,.033,.146)
    a=z+h
    facade(s,"flange",[(x-w*.571,a),(x+w*.571,a),(x,a+rise)],y-d,y)
    facade(s,"black",[(x-w*.415,a-.01),(x+w*.415,a-.01),(x,a+.818*rise)],y,y+.013)
    for f in (-1,1):
        p=(x+.648*w*f,-y,a-.031)
        q=(x,-y,a+rise)
        beam(s,"pitch",(p[0],-y+d*.5,p[2]),(x,-y+d*.5,a+rise),.061,d,up=(0,1,0))
        rod(s,"leaf",p,q,.027,9)
        for j in range(1,4):
            t=.256*j
            pos=(x+.655*w*f*t,-y-.009,a+rise*(1-t))
            bud(s,pos[0],-pos[1],pos[2],.034,.154 if not upper else .094)
    if not upper:
        for t in (0,pi*2/3,pi*4/3):
            u,v=polar(.079,t+pi/2)
            eye=[(x+u+.058*cos(k),a+.148+v+.061*sin(k)) for k in circle(0,tau,16)]
            vpath(s,"ash",eye,y+.032,.016,7)
    beam(s,"gilt",(x,-y,a+rise),(x,-y+d,a+rise),.057)
    for j in range(1,6):
        bud(s,x,y-d*j/6,a+rise,.018,.106)
    bud(s,x,y,a+rise-.047,.048,.272 if not upper else .184)

def deck(s,k,r,z,holes=(),thick=.14,gap=.0):
    # Exact cuts for the stair and the falling weights, without boolean
    # operations on a mesh shared with another floor.
    xs=sorted(set([-r,r]+[v for a,b,c,d in holes for v in (a,c)]))
    ys=sorted(set([-r,r]+[v for a,b,c,d in holes for v in (b,d)]))
    for x,t in zip(xs,xs[1:]):
        for y,b in zip(ys,ys[1:]):
            if (t-x)*(b-y)<.0001:continue
            if not any(a<=(x+t)*.5<=c and q<=(y+b)*.5<=d for a,q,c,d in holes):
                rect(s,k,x+gap,y+gap,z-thick,t-gap,b-gap,z)

def spiral(root,key,centre,inside,outside,stages,start=0,rail="gate",stone="hopton",metal=False):
    x,y=centre
    steps,guard=skin(),skin()
    tally=0
    for a,b,n,pace in stages:
        size=(b-a)/n
        turn_step=tau/pace
        for j in range(n):
            z=a+(j+1)*size
            t=start+j*turn_step
            params=circle(t,t+turn_step+.007,5)
            path=[polar(outside,p) for p in params]+[polar(inside,p) for p in params[::-1]]
            panel(steps,stone,path,z-(.044 if metal else size+.003),z)
            path=[polar(outside+.008,p) for p in (t-.007,t+.035)]+[polar(inside,p) for p in (t+.035,t-.007)]
            panel(steps,"ash" if metal else "pennant",path,z-.028,z+.004)
            if metal:
                for v in range(3):
                    angle=t+turn_step*(v+1)/4
                    beam(steps,"cap",(*polar(inside+.071,angle),z),(*polar(outside-.046,angle),z),.014,.005)
                beam(steps,rail,(*polar(inside,t+.07),z-.118),(*polar(outside-.04,t+.07),z-.042),.034,.038)
            u,v=polar(inside+.036,t+.056)
            head=z+(.896 if not metal else .786)
            rod(guard,rail,(u,v,z),(u,v,head),.017,9)
            for h in (z+.041,head-.036):
                collar(guard,rail,u,v,h,.034,.064,8)
            p=[(*polar(inside+.036,t+.056+i*turn_step/4),head+i*size/4) for i in range(5)]
            tube(guard,rail,p,.029,9)
            if not metal:
                tube(guard,"walnut",[(u,v,w+.021) for u,v,w in p],.03,10)
                if j>=n-1 or j<1:continue
                rod(guard,rail,(*polar(outside-.02,t),z-.181),(*polar(outside-.02,t),z+.894),.022,8)
                tube(guard,rail,[(*polar(outside-.02,t+j*turn_step/4),head+j*size/4) for j in range(5)],.029,8)
        start+=turn_step*n
        tally+=n
    finish(steps,key,root,(x,y,0),treads=tally)
    finish(guard,key+"-rail",root,(x,y,0))

def great_bell(s,rise=1,large=False):
    # The sound bow, bead spacing and the crook follow the old
    # Whitechapel sketch. Keep the mouth hollow, without a clapper.
    nr=184 if large else 96
    shell=[(1.119,.043),(1.311,0),(1.344,.003),(1.35,.021),
           (1.343,.102),(1.324,.186),(1.288,.275),(1.234,.349),
           (1.165,.407),(1.081,.469),(.991,.546),(.925,.625),
           (.868,.717),(.825,.814),(.792,.921),(.775,1.046),
           (.759,1.184),(.746,1.377),(.743,1.548),(.742,1.732),
           (.735,1.878),(.717,1.945),(.673,2.001),(.603,2.051),
           (.474,2.103),(.296,2.161),(.177,2.19),(.06,2.2),(0,2.2)]
    inside=[(0,2.055),(.194,2.031),(.377,1.99),(.5,1.948),
           (.585,1.889),(.616,1.829),(.628,1.73),(.642,1.403),(.657,1.218),
           (.677,1.042),(.71,.883),(.754,.737),(.82,.595),(.904,.468),
           (.991,.35),(1.061,.233),(1.101,.134),(1.119,.043)]
    if large:
        # Preserve the old saw kerf, upper stop hole and the uncut beads
        # between them. Dimensions estimated from the Parliament tour.
        low,high=.242,.337
        slots=((shell[:5]+[(1.335,.137)],[(1.099,.137)]+inside[-2:],.012),
               ([(1.335,.137),shell[5],(1.302,low)],[(1.055,low),inside[-3],(1.099,.137)],0),
               ([(1.302,low),shell[6],(1.243,high)],[(1.001,high),(1.055,low)],.039))
        for rim,lining,gap in slots:
            arc=(gap,tau-gap) if gap else None
            turn(s,"bellmetal",rim,nr,arc=arc)
            turn(s,"hollow",lining,nr,arc=arc)
            if arc:
                for a,f in zip(arc,(1,-1)):
                    solid(s,"weld",[radial(a,r,z) for r,z in (rim+lining)[::f]])
        for a,b,r,t,z in ((0,.012,1.335,1.099,.137),(0,.039,1.055,1.302,low),
                          (0,.039,1.243,1.001,high)):
            turn(s,"weld",[(r,z),(t,z)],4,arc=(-b,b))
        turn(s,"bellmetal",[(1.243,high)]+shell[7:],nr)
        turn(s,"hollow",inside[:-3]+[(1.001,high)],nr)
        tube(s,"cast",[radial(.001,1.336,.136),radial(-.001,1.328,.16),
                       radial(.0005,1.32,.196),radial(.001,1.305,.244)],.0022,5)
    else:
        turn(s,"bellmetal",shell,nr)
        turn(s,"hollow",inside,nr)
    for j,(r,z,t) in enumerate(((1.339,.122,.009),(1.326,.166,.008),(1.309,.208,.006),
          (1.133,.429,.009),(1.093,.463,.013),(1.046,.504,.009),(1.018,.528,.007),
          (.744,1.563,.009),(.743,1.603,.011),(.742,1.737,.009),(.74,1.808,.006),
          (.738,1.834,.011),(.523,2.081,.012),(.407,2.129,.012),(.311,2.157,.008))):
        ring(s,"frieze" if j%3 else "weld",r,z,t,nr if large else 72,6 if large else 4,arc=(.012,tau-.012) if large and not j else None)
    count=84 if large else 60
    for j in range(count):
        a=tau*j/count
        c=pi/count
        if large:
            for t in (-1,1):
                wire_path=[radial(a-c,.743,1.67),radial(a,.743,1.67+t*.047),
                           radial(a+c,.743,1.67)]
                tube(s,"frieze",wire_path,.005,5)
        oval(s,"frieze",radial(a,.744,1.67),(.011,.011,.019),6,4)
    if large:
        for i in range(8):
            a=i*pi/4
            start=len(s["v"])
            pennon(s,"frieze",0,1.314,.758,.169,.209,.025)
            pennon(s,"bellmetal",0,1.316,.764,.145,.18,.009)
            if i%2:rose(s,0,.77,1.32,.063,"frieze","frieze",5)
            else:
                for j in range(-2,3):
                    quad(s,"frieze",j*.023,1.331,.767,.009,.113,.012)
                    quad(s,"frieze",0,1.337+j*.019,.769,.109,.009,.013)
            spin_at(s,start,a)
    if rise!=1:s["v"][:]=[(x*rise,y*rise,z*rise) for x,y,z in s["v"]]

def mallet(s,ratio):
    # External striking mechanism. No internal clapper.
    arm=[(-1.207,2.416),(.204,2.343),(.486,2.324),(.698,2.263),(.859,2.14),
         (.946,1.968),(1.011,1.65),(1.093,1.358),(1.23,1.062),(1.475,.616),
         (1.677,.317),(1.596,.258),(1.382,.552),(1.094,1.027),(.951,1.339),
         (.872,1.629),(.781,1.939),(.715,2.017),(.581,2.089),(.385,2.118),
         (-1.207,2.244)]
    arm=[(x,z+max(0,1-abs(x)/.704)*.06) for x,z in arm]
    # Offset to the side of the casting near the shoulder.
    for f in (-1,1):
        facade(s,"whitewash",arm,f*.236-.087,f*.236+.048)
        for x,z in ((.204,2.238),(.94,1.678),(1.095,1.159),(-1.094,2.323),(-1.023,2.316),
                    (-.941,2.312),(1.449,.534),(1.502,.442)):
            rod(s,"pewter",(x,f*.191,z),(x,f*.289,z),.024,6)
    y=.51
    rod(s,"rust",(.211,-y,2.237),(.211,y,2.237),.064,24)
    for f in (-1,1):
        rod(s,"stock",(.211,f*.283,2.237),(.211,f*.35,2.237),.098,28)
        rod(s,"cap",(.211,f*.347,2.237),(.211,f*.374,2.237),.049,8)
        beam(s,"whitewash",(1.094,f*.236,1.034),(1.967,f*.186,1.509),.126,.189)
        for j in range(3):
            u=1.46+j*.083
            h=1.234+j*.046
            rod(s,"pewter",(u,f*.122,h),(u,f*.29,h),.021,6)
    box(s,"whitewash",(-1.49,0,2.355),(.601,.281,.132),tilt=.006)
    box(s,"whitewash",(-1.139,0,2.321),(.157,.431,.101),bevel=.01)
    rod(s,"stock",(-1.719,-.176,2.366),(-1.719,.176,2.366),.029,12)
    rod(s,"whitewash",(1.948,-.222,1.5),(1.948,.222,1.5),.047,12)
    rod(s,"shackle",(1.936,0,1.5),(2.268,0,1.68),.028,14)
    rod(s,"cap",(2.26,-.068,1.674),(2.26,.068,1.674),.039,12)
    def tip(t):return (1.526+.889*t,0,.496+.458*t)
    rod(s,"rust",tip(-.297),tip(.296),.152,38)
    rod(s,"stock",tip(-.126),tip(.12),.163,38)
    rod(s,"hoist",tip(-.298),tip(-.27),.137,40)
    for f in (-1,1):
        for a,b in ((.212,2.238),(1.491,.489)):
            rod(s,"shackle",(a,.246*f,b),(a,.151*f,b),.072,16)
    rod(s,"cast",(-1.718,0,2.362),(-1.718,0,-.463),.0095,8)
    for z in (-.184,.24,1.741):
        collar(s,"ash",-1.718,0,z,.021,.121,12)
    for j in range(6):
        h=.413+j*.013
        rod(s,"whitewash",(-1.487,.187,h+1.912),(-1.487,-.187,h+1.912),.0225,10)
    for col in (1.32,2.09):
        rod(s,"stock",(col,0,2.784),(col,0,.583+.481*col),.017,10)
    if ratio!=1:s["v"][:]=[(x*ratio,y*ratio,z*ratio) for x,y,z in s["v"]]

def dialwork(root):
    # Local coordinates face the gear train with the strike on the left.
    return node("movement-frame",root,(0,0,48.31),pi,display_layer="movement")

def trainwheel(s,x,z,d,r,tooth,spokes=5,k="wheel",metal="pewter",depth=.042,
               phase=0,flat=False):
    # Separate turned hubs, rim shoulders, radial arms and cut teeth.
    n=len(s["v"])
    spokes=int(spokes)
    res=max(32,min(180,tooth))
    rim=.114*r if r<.24 else .089*r
    bore=r*.18 if r>.14 else r*.231
    side=.5*depth
    for a,b,c,h in ((r-rim,.985*r,k,side),(r-.33*rim,r,metal,.963*side)):
        annulus(s,c,a,b,-h,h,res)
    if tooth:
        sx=pi/tooth
        ht=3.15*r/tooth
        for j in range(tooth):
            angle=tau*j/tooth+phase
            p=[polar(R,angle+q*sx) for R,q in
               ((r-.131*rim,-.597),(r+ht,-.308),(r+ht,.308),(r-.131*rim,.597))]
            panel(s,metal,p,-side*.85,side*.85)
    drum(s,k,bore,-depth,depth,max(21,spokes*6),bevel=.032*r)
    drum(s,"cap",bore*.72,depth*.792,depth+.012,18,bevel=.002)
    drum(s,"nut",bore*.486,depth+.008,depth+.027,8,bevel=.0015)
    for j in range(spokes):
        ang=phase+tau*j/spokes
        if flat:
            p=[local((r*t,r*h),ang) for t,h in ((.09,-.134),(.827,-.092),(.927,-.113),
                         (.939,.095),(.835,.079),(.09,.134))]
            panel(s,k,p,-side*.69,side*.69)
        else:
            taper(s,k,[(*polar(t*r,ang),0) for t in (.092,.561,.959)],.083*r,.047*r,10)
            for f in (.194,.907):
                u,v=polar(f*r,ang)
                drum(s,"nut",.026*r,.016*r,.081*r,7,(u,v,0))
    s["v"][n:]=[(x+u,-d-w,z+v) for u,v,w in s["v"][n:]]

def pin(s,x,z,d,r,k="stock"):
    for key,scale,l,h,n in (("bridge",1.33,-.091,0,17),(k,1.17,0,.383,21),("nut",.924,.359,1.07,6),
                            ("cap",.58,.931,1.393,11)):
        rod(s,key,(x,-d-l*r,z),(x,-d-h*r,z),scale*r,n)

def girder(s,x1,x2,d,z,h,w,k="iron",fasteners=0):
    m=(x1+x2)*.5
    quad(s,k,m,z,d,x2-x1,h*.949,w*.237)
    for f in (-1,1):
        quad(s,k,m,z+f*h*.445,d,x2-x1,h*.113,w,.003)
        for j in range(fasteners):
            x=x1+(x2-x1)*(j+.5)/fasteners
            rod(s,"shackle",(x,-d-.241*w,z+f*.281*h),(x,-d+.241*w,z+f*.281*h),.095*h,7)

def barline(s,pts,d,thick,depth,k="wheel",stud=True):
    for j,(u,v) in enumerate(pts):
        if j:
            x,z=pts[j-1]
            beam(s,k,(x,-d,z),(u,-d,v),depth,thick)
        if stud:
            rod(s,k,(u,-d-.54*depth,v),(u,-d+.54*depth,v),thick*.925,16)
            pin(s,u,v,d+.493*depth,.453*thick)

def cast_label(s,text,x,z,d,w,h):
    # Monoline lettering on the machine bed. Each stroke is an extrusion.
    letters={"A":"002840 1343","B":"00083847453303 3342403000","C":"4738180701103041",
             "D":"00082847412000","E":"48080040 0444","F":"000848 0444","G":"47381807011030414424",
             "H":"0008 4840 4404","I":"0828 1810 0020","K":"0008 480441","L":"080040",
             "M":"0008244840","N":"00084048","O":"103041473818070110","P":"00083847443303",
             "Q":"103041473818070110 2240","R":"00083847443303 2340","S":"473818070514344341301001",
             "T":"0848 2820","U":"080110304148","W":"0810253048","X":"0840 0048","Y":"082448 2420",
             "2":"0718384746030040","3":"0838474534243443413000","4":"4840 380242","7":"084810",
             "1":"162820 1040","8":"1030414334140507183847453414030110","5":"480804344341301001",
             "9":"1030414738180705143445","6":"4838080010404404","0":"103041473818070110"}
    start=len(s["v"])
    a=w/(6*len(text))
    x-=w*.5
    for letter in text:
        for path in letters.get(letter,"").split():
            pts=[(x+int(path[j])*a,z+(int(path[j+1])*.125-.5)*h) for j in range(0,len(path),2)]
            ribbon(s,"or",pts,.137*h,d,.0026)
        x+=6*a
    stand(s,start)

def stair_enclosure(root,zs,cuts):
    s=skin()
    a=pi*.39
    door=.445
    for i,(z,b) in enumerate(zip(zs,zs[1:]+[50.74])):
        n=len(s["v"])
        start=door
        end=tau-door
        annulus(s,"wall",1.277,1.413,z,b,40,(start,end))
        annulus(s,"birch",1.273,1.411,z+.106,z+.918,40,(start,end))
        annulus(s,"anston",1.271,1.432,z+2.32,b,11,(end,start+tau))
        # Depressed Tudor arch. The metal jambs stop clear of the treads.
        w=1.111
        lo=z+2.098
        curve1=hood(0,lo,w,.244)
        facade(s,"clipsham",curve1+[(w/2,z+2.442),(-w/2,z+2.442)],1.154,1.292)
        for f in (-1,1):
            quad(s,"worn",f*.546,z+1.071,1.217,.091,2.145,.129)
            vpath(s,"pewter",[(f*.526,z+.081),(f*.526,z+2.097)],1.131,.018)
        vpath(s,"worn",curve1,1.166,.046)
        annulus(s,"hopton",1.264,1.53,z-.093,z+.003,16,(end-.17,start+tau+.17))
        if i>0:quad(s,"iron",0,z+2.563,1.424,.368,.173,.054,.011)
        if i>0:cast_label(s,str(cuts[i]),0,z+2.565,1.452,.251,.105)
        for u in (-.578,.578):
            quad(s,"gate",u,z+1.973,1.304,.098,.224,.082,.011)
            quad(s,"lamp",u,z+1.964,1.365,.081,.17,.079,.012)
        for h in (2.54,b-z-.279):
            turn(s,"worn",[(1.269,z+h+.059),(1.245,z+h+.017),
                    (1.243,z+h-.02),(1.282,z+h-.064)],46,arc=(start,end))
        # Rotate the opening and its threshold to the end of the run.
        spin_at(s,n,a+pi/2,-3.22,-3.22)
        # Infill the spandrels up to the circular stair opening.
        for j in range(4):
            arc=circle(pi*.5*j-pi*.25,pi*.5*j+pi*.25,19)
            rim=[polar(1.266,t) for t in arc]
            corners=[polar(1.302*sqrt(2),t) for t in (arc[-1],arc[0])]
            panel(s,"hopton",[(x-3.22,y-3.22) for x,y in rim+corners],z-.113,z-.001)
    finish(s,"stone-stair-enclosure",root,display_layer="stairwall")

# Assembly: opal
def opal(root):
    # 12 sectors. Each includes 9 pieces in the sunburst, then
    # 2, 5, 3, 5 and 3 panes in the concentric registers.
    for k,c,e in (("opal","f0f0ec",.45),("pot","efece9",.44),("milk","eceeed",.432)):
        paint(k,c,.039,.202,1,e)
    paint("porcelain","f8edce",.047,.266,1,.19)
    paint("lamp","fff1cb",.148,.23,1,1.18)
    paint("lampglass","fff2c6",.027,.187,.26,.22)
    glass,frame=skin(),skin()
    rng=[2512]
    count=[0]

    def glaze(path):
        # Slight bedding allowance on the cut edges.
        cx=sum(x for x,y in path)/len(path)
        cy=sum(y for x,y in path)/len(path)
        pts=[(x+(cx-x)*.003,y+(cy-y)*.003) for x,y in path]
        k=("opal","pot","milk")[int(3*sample(rng))]
        panel(glass,k,pts,-.015,.001)
        count[0]+=1

    def seam(path):
        wire(frame,"leaf",path,.008,.0128,8)
        wire(frame,"pale",path,-.028,.017,7)

    def rotpath(points,t):
        return [local(p,t) for p in points]

    R=1.884
    a=pi/12
    r=.234*R
    cx,cy=r*cos(a),r*sin(a)
    bottom=[(cx+cy*cos(t),cy+cy*sin(t)) for t in circle(-pi/2,-.45,8)]
    nose=curve([bottom[-1],(.355*R,.074*R),(.412*R,.052*R),(.461*R,0)],5)
    feather=curve([nose[-1],(.52*R,.057*R),(.584*R,.089*R),
                   (.631*R,.141*R),polar(.69*R,a)],5)
    front=bottom+nose[1:]
    side=[local((x,-y),a*2) for x,y in front]
    stems=[(.461*R,0),(.724*R,0)]
    inner=[polar(R*(.69 if j%2 else .724),a*j) for j in range(24)]
    tips=[polar(R,a*j) for j in range(24)]
    joints=[]
    for j in range(24):
        # The two straight lines of the star meet at a leaded joint.
        ax,ay=inner[j]
        bx,by=inner[(j+1)%24]
        vx,vy=tips[(j+1)%24]
        ux,uy=tips[j]
        num=(bx-ax)*(uy-by)-(by-ay)*(ux-bx)
        den=(vx-ax)*(uy-by)-(vy-ay)*(ux-bx)
        joints.append((ax+(vx-ax)*num/den,ay+(vy-ay)*num/den))
    for i in range(12):
        t=2*i*a
        p=rotpath(front,t)
        q=rotpath(side,t)
        ball=[local((cx+cy*cos(b),cy+cy*sin(b)),t) for b in circle(0,tau,40)]
        glaze(ball[:-1])
        seam(ball)
        seam(rotpath(nose,t))
        seam(rotpath(feather,t))
        rear=rotpath([(x,-y) for x,y in front],t)
        glaze(p+rear[-2:0:-1])
        other=rotpath([local((x,-y),2*a) for x,y in feather],t)
        seam(other)
        seam(rotpath([local((x,-y),2*a) for x,y in nose],t))
        petal=rotpath(feather,t)
        arc=[local((cx+cy*cos(b),cy+cy*sin(b)),t) for b in circle(-.45,2*a+.45,10)]
        glaze(arc+q[len(bottom):]+other[1:]+petal[-2:0:-1]+p[-1:len(bottom)-1:-1])
        spoke=rotpath(stems,t)
        nxt=rotpath(stems,t+2*a)
        seam(spoke)
        glaze([spoke[1],joints[2*i]]+petal[::-1])
        glaze([nxt[1],joints[2*i+1]]+other[::-1])
    for i in range(24):
        glaze([tips[i],joints[i],inner[i],joints[i-1]])
        outer=[polar(R,b) for b in circle(i*a,(i+1)*a,7)]
        glaze([joints[i]]+outer)
        seam([inner[i],joints[i],tips[(i+1)%24]])
        seam([inner[i],joints[i-1],tips[i-1]])
    ring(frame,"or",R,.006,.021,288)
    ring(frame,"pale",R,-.04,.021,288)
    for lo,hi,m,offset in ((R,2.048,24,.5),(2.048,2.724,60,.5),
                            (2.724,2.946,36,.5),(2.946,3.319,60,0),(3.319,3.5,36,.5)):
        for i in range(m):
            p=tau*(i+offset)/m
            ts=circle(p,p+tau/m,7 if m<48 else 5)
            glaze([polar(lo,b) for b in ts]+[polar(hi,b) for b in ts[::-1]])
            wire(frame,"pale",[polar(lo,p),polar(hi,p)],-.039,.021 if m==60 else .015,8)
            if lo!=2.946:
                wire(frame,"tin",[polar(lo,p),polar(hi,p)],.002,.0062,6)
    assert count[0]==324
    clockset(glass,"pot-opal",root,panes=count[0])
    clockset(frame,"petalled-leading",root)

# Assembly: minute_rail
def minute_rail(root):
    s=skin()
    for r,w,z in ((1.920,.055,.053),(2.048,.045,.043),(2.724,.063,.052),
                  (2.946,.065,.063),(3.319,.065,.063),(3.5,.049,.033)):
        annulus(s,"pale",r-w/2,r+w/2,-.082,-.019,240)
        annulus(s,"prussian",r-w/2,r+w/2,-.019,z,240)
        ring(s,"enamel",r,z,w*.5,240,8)
        ring(s,"pale",r,-.079,.016,240,7)
    for i in range(60):
        a=i*tau/60
        n=len(s["v"])
        if i%5:
            box(s,"prussian",(0,3.13,.027),(.057,.451,.07),bevel=.014)
            rod(s,"enamel",(0,2.906,.062),(0,3.365,.062),.029,10)
            for y in (2.908,3.362):
                oval(s,"enamel",(0,y,.062),(.031,.035,.031),10,6)
        else:
            # Concave shoulders between the arms of the hour cross.
            pts=[]
            for j in range(4):
                for p in [(0,.235),(-.061,.174),(-.038,.146),(-.039,.114),
                          (-.049,.084),(-.063,.065),(-.084,.048),(-.111,.039),
                          (-.146,.038),(-.174,.061)]:
                    pts.append(local(p,j*pi/2,0,3.13))
            panel(s,"prussian",pts,.014,.098)
            rod(s,"lapis",(0,3.,.053),(0,3.26,.053),.052,12)
            for r,d in ((3.421,.095),(2.837,.086),(1.982,.052)):
                panel(s,"prussian",[(d,r),(0,r+d),(-d,r),(0,r-d)],0,.089)
                gem(s,"enamel",0,r,.089,d,d,.025)
            for r in (1.983,2.831,3.42):
                drum(s,"tin",.03,-.114,-.015,8,(0,r,0))
                drum(s,"pale",.022,-.137,-.104,6,(0,r,0))
        spin_at(s,n,a)
    clockset(s,"minute-track",root,indices=60,finials=12)

# Assembly: hours
def hours(root):
    s=skin()

    def blackletter(k,x,y):
        def letter(pts):
            panel(s,"prussian",[(x+u,y+v) for u,v in pts],.005,.076)
        def ridge(pts,r=.010):
            wire(s,"lapis",[(x+u,y+v) for u,v in pts],.075,r,7)
        if k=="I":
            top=[(-.042,.212),(-.061,.232),(0,.30),(.061,.232),(.042,.212)]
            letter(top+[(u,-v) for u,v in top[::-1]])
            ridge([(0,-.285),(0,.285)],.016)
            for f in (-1,1):
                for g in (-1,1):
                    ridge([(f*.036,g*.218),(0,g*.26)])
        if k=="V":
            letter([(-.129,.241),(-.072,.30),(-.012,.248),(-.036,.225),(-.026,-.179),
                    (.052,-.227),(.117,-.214),(.021,-.30),(-.114,-.201),(-.104,.205)])
            letter([(.009,.242),(.073,.30),(.127,.251),(.102,.221),(.101,-.235),
                    (.031,-.248),(.045,.208)])
            ridge([(-.07,.284),(-.063,-.19),(.012,-.281),(.068,-.231),(.073,.278)],.014)
        if k=="X":
            letter([(-.15,.239),(-.081,.30),(.002,.256),(.081,.3),(.143,.24),(.109,.21),
                    (.075,.243),(.046,.213),(.046,-.154),(.132,-.226),(.078,-.30),(.015,-.248),
                    (-.024,-.29),(-.091,-.299),(-.152,-.246),(-.096,-.242),(-.064,-.221),
                    (-.044,-.173),(-.044,.211),(-.08,.243),(-.126,.216)])
            letter([(-.148,-.015),(-.102,.065),(.107,.065),(.147,.091),(.107,-.015)])
            ridge([(-.127,.234),(-.076,.272),(0,.225),(.085,.274),(.134,.23)])
            ridge([(.0,.219),(0,-.176),(.094,-.263)],.014)
            ridge([(-.12,-.264),(-.065,-.258),(-.025,-.222),(0,-.165)])
            ridge([(-.127,.016),(.109,.032)])
            tube(s,"enamel",curve([(x+.109,y+.023,.056),(x+.104,y-.011,.048),
                                  (x+.085,y-.036,.045),(x+.105,y-.062,.05)],4),.009,7)
            oval(s,"enamel",(x+.106,y-.059,.052),(.014,.013,.017),8,6)
    for i,word in enumerate(("XII","I","II","III","IV","V","VI","VII","VIII","IX","X","XI")):
        n=len(s["v"])
        widths=[.265 if k=="X" else .224 if k=="V" else .107 for k in word]
        dx=-sum(widths)/2
        for k,w in zip(word,widths):
            blackletter(k,dx+w/2,2.387)
            dx+=w
        spin_at(s,n,-tau*i/12)
    clockset(s,"roman-hours",root,figure_height=.6)

# Assembly: pointer_work
def pointer_work(root):
    # The rear paddles set the overall lengths. The restored hand
    # at the hour hides a little of the cross above the XII.
    s=skin()
    drum(s,"navy",.219,-.381,.135,72,bevel=.012)
    drum(s,"leaf",.193,.108,.133,72,bevel=.006)
    ring(s,"gilt",.267,.061,.031,96)
    hour=[(0,1.972),(.054,1.864),(.106,1.777),(.212,1.656),(.275,1.584),
          (.297,1.516),(.281,1.428),(.248,1.379),(.184,1.344),(.118,1.335),
          (.09,1.347),(.087,.864),(.109,.718),(.148,.615),(.212,.536),(.292,.479),
          (.211,.463),(.156,.426),(.124,.371),(.101,.27),(.105,.18),
          (.203,-.114),(.245,-.236),(.243,-.377),(.202,-.476),(.127,-.564),
          (.061,-.61),(0,-.728)]
    panel(s,"navy",hour+[(-x,y) for x,y in hour[-2:0:-1]],.136,.214)
    narrow=[(x*.912,y*.995) for x,y in hour]
    panel(s,"enamel",narrow+[(-x,y) for x,y in narrow[-2:0:-1]],.214,.227)
    for f in (-1,1):
        # Raised arabesques on the arrowhead and the balance paddle.
        for pts in [[(.073,1.384),(.143,1.365),(.23,1.406),(.254,1.509),(.19,1.561),
                    (.135,1.528),(.156,1.492),(.179,1.493)],
                    [(.052,1.783),(.109,1.682),(.149,1.631),(.187,1.623),(.17,1.653)],
                    [(.079,1.425),(.117,1.452),(.094,1.497),(.08,1.548),(.119,1.626)],
                    [(.043,-.137),(.023,-.241),(.103,-.306),(.161,-.284),(.162,-.224),(.118,-.233)],
                    [(0,-.514),(.1,-.497),(.169,-.425),(.163,-.357),(.094,-.358),(.051,-.424)],
                    [(0,-.317),(.064,-.359),(.06,-.449),(0,-.58)]]:
            wire(s,"lapis",curve([(u*f,v) for u,v in pts],5),.235,.012,8)
        for i in range(4):
            x=f*(.222-i*.045)
            y=1.66+i*.055
            wire(s,"enamel",[(x-.013*f,y-.021),(x+.045*f,y),(x+.02*f,y+.019)],.19,.014)
            oval(s,"enamel",(x+.053*f,y,.19),(.015,.015,.018),10,7)
        wire(s,"navy",[(f*.073,.356),(f*.068,1.435),(0,1.929)],.228,.014)
        oval(s,"enamel",(.102*f,.856,.166),(.062,.066,.033),18,10)
    gem(s,"lapis",0,.475,.218,.205,.255,.088)
    loft(s,"prussian",[[(f*w,y,z) for f,z in ((-1,.222),(1,.222),(1,h),(-1,h))]
          for w,y,h in ((.065,1.801,.23),(.068,1.472,.268),(.078,.718,.247),
                         (.038,.541,.232))],smooth=False,caps=True)
    spin_at(s,0,-pi/6)
    clockset(s,"hour-hand",root,length=2.7)

    m=skin()
    drum(m,"prussian",.211,.23,.328,72,bevel=.021)
    minute=[(0,3.366),(.033,3.349),(.046,3.313),(.069,1.844),(.117,.558),(.133,.053),
            (.131,-.328),(.163,-.521),(.23,-.677),(.312,-.791),(.182,-.772),(.108,-.779),(0,-.834)]
    panel(m,"prussian",minute+[(-u,v) for u,v in minute[-2:0:-1]],.322,.392)
    loft(m,"enamel",[[(-w,y,.386),(-w*.52,y,.413),(0,y,.422),(w*.52,y,.413),(w,y,.386)]
              for y,w in ((-.41,.125),(.45,.114),(1.31,.087),(2.3,.062),(3.308,.041),(3.362,.003))],
              closed=False,smooth=True)
    for f in (-1,1):
        wire(m,"navy",[(f*x,y) for x,y in minute[2:9]],.389,.009)
        wire(m,"lapis",[(0,-.754),(.096*f,-.707),(.21*f,-.694)],.394,.014)
    drum(m,"enamel",.181,.389,.432,80,bevel=.018)
    ring(m,"lapis",.151,.426,.012,72,10)
    drum(m,"navy",.089,.419,.474,48,bevel=.016)
    oval(m,"prussian",(0,0,.469),(.068,.068,.058),36,14)
    clockset(m,"minute-hand",root,length=4.2)

# Assembly: dials
def dials(root):
    # Round, deep reveal within a square of masonry. Narrow brass beads
    # and separately recessed painted grounds behind the quatrefoils.
    s=skin()
    for j in range(4):
        n=len(s["v"])
        for i in range(32):
            a,b=pi*(.25+i/64),pi*(.25+(i+1)/64)
            outline=[polar(3.554,t) for t in circle(a,b,4)]
            outline.extend([(4.22*cos(b)/sin(b),4.22),(4.22*cos(a)/sin(a),4.22)])
            panel(s,"anston",outline,-.642,.132)
            panel(s,"shaded",outline,.132,.178)
        for q,w,d,h,k in [(4.203,.114,.291,.076,"dressed"),(4.094,.127,.197,.05,"worn"),
                          (3.986,.149,.228,.029,"soot"),(3.86,.083,.216,.082,"leaf"),
                          (3.784,.047,.164,.016,"shaded"),(3.735,.029,.141,.021,"or")]:
            box(s,k,(0,q,h+.252-d/2),(q*2+w,w,d),bevel=.013)
        spin_at(s,n,j*pi/2)
    # Layers from actual glass diameter through the pair of gold rails.
    for lo,hi,a,b,k in [(3.5,3.616,-.61,-.142,"wall"),(3.5,3.548,-.188,.168,"navy"),
                 (3.543,3.585,-.098,.249,"tarnish"),(3.577,3.687,-.016,.31,"leaf"),
                 (3.68,3.735,.102,.277,"gilt"),(3.723,3.786,.096,.211,"soot")]:
        annulus(s,k,lo,hi,a,b,384)
    for r,z,w,k in [(3.504,.014,.024,"prussian"),(3.545,.184,.019,"tarnish"),
                     (3.578,.309,.015,"or"),(3.687,.296,.019,"crown"),
                     (3.753,.235,.016,"or"),(3.517,-.61,.029,"linen")]:
        ring(s,k,r,z,w,384,9)
    clockset(s,"clock-bezels",root,display_layer="bezels")

# Assembly: foils
def foils(root):
    s=skin()
    for sx in (-1,1):
        for sy in (-1,1):
            cx,cy=3.146*sx,3.146*sy
            drum(s,"shaded",.594,-.124,-.068,96,(cx,cy,0))
            ring(s,"gilt",.604,-.029,.034,96,10,(cx,cy,0))
            ring(s,"or",.564,-.051,.018,96,8,(cx,cy,0))
            for i in range(4):
                a=i*pi/2
                x,y=local((.332,0),a,cx,cy)
                drum(s,"azure",.207,-.067,-.055,48,(x,y,0))
                f=[local((.32+.239*cos(t),.239*sin(t)),a,cx,cy) for t in circle(-1.883,1.883,31)]
                g=[local((.344+.172*cos(t),.172*sin(t)),a,cx,cy) for t in circle(-1.74,1.74,25)]
                wire(s,"leaf",f,-.009,.017,9)
                wire(s,"or",g,-.022,.01,8)
                gem(s,"gilt",x,y,-.049,.058,.06,.092)
            # A pair of different volutes climbs each side of a shield.
            for j in range(2):
                u,v=(2.191,3.559) if not j else (3.559,2.191)
                a=j*pi/2
                pts=[]
                for t in circle(0,tau,48):
                    scale=1+.123*cos(4*t)
                    X,Y=local((.34*cos(t)*scale,.181*sin(t)*scale),a,u,v)
                    pts.append((sx*X,sy*Y))
                panel(s,"azure",pts,-.118,-.092)
                wire(s,"leaf",pts,-.06,.014)
                for f in (-1,1):
                    scroll=curve([(-.127,-.052),(-.19,-.015),(-.17,.044),
                                  (-.091,.05),(.043,0),(.18,-.033),(.236,.042)],5)
                    pts=[local((x*f,y*f),a,u,v) for x,y in scroll]
                    wire(s,"or",[(sx*x,sy*y) for x,y in pts],-.027,.018,8)
    spin_at(s,0,0,h=.276)
    clockset(s,"corner-quatrefoils",root,display_layer="bezels")

# Assembly: supporters
def supporters(root):
    # Four little couchant reliefs. The differences in the curls, ears,
    # manes and wings are visible, the fine tooling is conjectural.
    s=skin()
    for k,(sx,sy) in enumerate(((-1,1),(1,1),(-1,-1),(1,-1))):
        n=len(s["v"])
        d=-sx
        panel(s,"tarnish",[(-.311,-.204),(.304,-.206),(.301,.126),
                           (.201,.197),(-.224,.167),(-.292,.083)],-.071,-.018)
        box(s,"gilt",(0,-.203,.019),(.59,.041,.137),bevel=.017)
        for x in (-.263,.25):
            box(s,"leaf",(x,-.204,.105),(.055,.051,.05),bevel=.017)
        oval(s,"gilt",(-d*.076,-.056,.049),(.215,.118,.096),20,12)
        oval(s,"leaf",(-d*.18,-.107,.091),(.12,.092,.066),16,10)
        oval(s,"leaf",(d*.111,-.027,.091),(.126,.154,.095),21,13)
        neck=curve([(.096*d,-.065,.073),(.155*d,.094,.078),(.177*d,.142,.109)],4)
        taper(s,"leaf",neck,.107,.058,12)
        oval(s,"leaf",(.187*d,.136,.131),(.098,.075,.059),16,10)
        oval(s,"or",(.264*d,.14,.146),(.073,.036,.044),14,8)
        oval(s,"tarnish",(.217*d,.151,.18),(.018,.014,.012),12,6)
        oval(s,"crown",(.214*d,.151,.192),(.009,.008,.009),10,5)
        for i in range(3):
            for a,b in ((.131,.282),(-.087,-.176)):
                pts=[(d*x,y+i*.014,.09+i*.018) for x,y in
                    [(a,-.091),(a-.031,-.136),(b-.039,-.17),(b,-.17)]]
                wire(s,"or" if i==2 else "gilt",[(x,y) for x,y,z in pts],pts[0][2],.019,8)
        for a in (-.091,-.038):
            taper(s,"or",[(d*.181,.174,.124),(d*(.18+a/2),.216,.149),
                          (d*(.179+a),.248,.133)],.032,.002,9)
        if k==0:
            path=curve([(-.06,-.115,.147),(-.104,-.155,.169),(-.23,-.13,.169),
                        (-.279,-.04,.142),(-.211,.032,.131),(-.118,-.022,.148),
                        (-.077,-.095,.166),(-.119,-.116,.183)],5)
            taper(s,"leaf",path,.043,.013,10)
            for i in range(4):
                a=.048*i
                arc=curve([(.057,.029,.11),(.025,.101+a*.6,.13),
                           (-.043,.123+a*.62,.12),(-.188,.081+a,.126),(-.253-a*.17,.087+a,.116)],5)
                taper(s,"or",arc,.035,.005,11)
                for x,y,z in arc[4:-1:3]:oval(s,"gilt",(x,y,z+.016),(.02,.011,.015),8,5)
        elif k==1:
            for i in range(3):
                path=curve([(-.156,.186,.071),(-.041,.256-i*.051,.086),
                            (.145,.229-i*.043,.089),(.217,.18-i*.054,.073)],4)
                taper(s,"leaf",path,.019,.01,9)
        else:
            for j in range(5 if k==2 else 2):
                u=.067+j*.044
                arc=curve([(d*.166,.219,.128),(d*(u-.05),.125,.129),
                           (d*u,.078,.151),(d*(u-.042),.018,.147)],5)
                taper(s,"or",arc,.024,.011,9)
            tail=curve([(d*x,y,.105) for x,y in ((-.209,-.116),(-.291,-.022),(-.24,.04),
                        (-.085,.052),(-.065,.149),(-.238,.13),(-.291,.181),(-.192,.2))],4)
            tube(s,"leaf",tail,.021,10)
            oval(s,"or",tail[-1],(.05,.029,.028),14,7)
        spin_at(s,n,0,sx*3.146,sy*3.146,.273)
    clockset(s,"couchant-beasts",root,display_layer="bezels")

# Assembly: legend
def legend(root):
    text="Domine Salvam fac Reginam nostram Victoriam primam"
    s=skin()
    quad(s,"shaded",0,50.505,6.474,8.50,.597,.376,.018)
    for z,w,h,k in ((50.803,6.742,.071,"gilt"),(50.731,6.69,.031,"leaf"),
                    (50.285,6.707,.029,"gilt"),(50.206,6.737,.114,"dressed")):
        quad(s,k,0,z,w-.106,8.465,h,.212,.011)
    inscription(s,text,0.,8.208,50.505,6.714,"leaf","or")
    for f in (-1,1):
        quad(s,"worn",f*5.225,50.512,6.228,2.011,.536,.342,.011)
        for z in (50.291,50.746):ogee(s,"anston",f*5.225,2.017,6.347,z,.093,.206)
        inscription(s,"laus Deo",f*5.293,1.54,50.512,6.443,"anston","dressed")
    quarters(s,"domine-salvam",root,inscription=text,display_layer="bezels")

# Assembly: tower_shell
def tower_shell(root):
    stream=[1769]
    # Dressed masonry sits behind the applied ribs and pinnacles. Four
    # slim lights flank the blind middle panel in each band of seven.
    s=skin()
    for j,(z0,z1) in enumerate(((.86,9.24),(11.24,17.19),(20.23,27.57),
                                (29.34,36.68),(38.45,47.56))):
        a=z0+.322
        b=z1-(1.853 if j==4 else 1.063 if j>=2 else 1.027)
        for i in range(-3,4):
            x=i*1.184
            lit=abs(i) in (1,2)
            if lit:
                for f in (-1,1):
                    quad(s,"shaded",x+f*.384,(b+a)/2,5.356,.416,b-a,.831)
                for z,t in ((z0,a),(b,z1)):
                    quad(s,"anston",x,(z+t)/2,5.352,1.184,t-z,.821)
                quad(s,"gasket",x,(b+a)/2,5.356,.374,b-a,.036)
                for t in (-1,1):
                    quad(s,"leaded",x,(b+a)/2,5.528+.16*t,.348,b-a,.021)
                    for n in range(1,15):
                        z=a+(b-a)*n/15
                        quad(s,"sash",x,z,5.57+.16*t,.35,.018,.028)
                    for n in (-1,1):
                        quad(s,"sash",x+n*.086,(a+b)*.5,5.565+.16*t,.014,b-a,.025)
                quad(s,"dressed",x,(b+a)/2,5.493,.439,.158,1.001,.018)
                for tx in (-.158,.158):
                    quad(s,"worn",x+tx,(b+a)/2,5.81,.038,b-a,.29,.006)
                for t in (a,b):
                    quad(s,"anston",x,t,5.886,.503,.095,.216,.011)
            else:
                quad(s,"mortar",x,(z1+z0)/2,5.292,1.184,z1-z0,.719)
                blocks(s,x-.59,x+.59,5.761,z0,z1,.153,stream,length=1.23)
        for f in (-1,1):
            quad(s,"mortar",f*5.058,(z0+z1)/2,5.307,1.83,z1-z0,.801)
            blocks(s,f*5.027-.877,f*5.027+.877,5.802,z0,z1,.113,stream,length=1.28)
    for a,b in ((9.24,11.24),(17.19,20.23),(27.57,29.34),(36.68,38.45)):
        quad(s,"shaded",0,(a+b)*.5,5.276,11.81,b-a,.731)
        blocks(s,-5.885,5.885,5.798,a,b,.174,stream)
    quarters(s,"lower-masonry",root,display_layer="shaft")

# Assembly: stiles
def stiles(root):
    s=skin()
    for i in range(-3,5):
        x=(i-.5)*1.184
        # The ribs are polygonal, not round applied rods. Their wider
        # rear splays cover the bedding of the dressed wall panels.
        outline=[(-.27,-5.705),(-.205,-5.806),(-.165,-5.826),(-.13,-5.98),
                 (-.061,-6.0),(.061,-6.0),(.13,-5.98),(.165,-5.826),(.205,-5.806),(.27,-5.705)]
        prism(s,"clipsham",[(x+u,v) for u,v in outline],.75,47.013)
        for d in (-1,1):
            quad(s,"dressed",x+d*.19,23.97,5.849,.043,46.19,.136,.007)
            rod(s,"worn",(x+d*.142,-5.94,.746),(x+d*.142,-5.94,47.438),.035,8)
        rng=[1892+7*i]
        rows=90
        for j in range(rows):
            k=("clipsham","anston","retained","dressed","clipsham","anston","worn")[int(sample(rng)*7)]
            z=.73+46.465*j/rows
            prism(s,k,[(x+u,v) for u,v in ((-.137,-5.96),(-.071,-6.025),
                 (.071,-6.025),(.137,-5.96),(.137,-5.928),(-.137,-5.928))],z,z+46.465/rows-.012)
        for z in (9.24,11.24,17.19,20.23,27.57,29.34,36.68,38.45):
            ogee(s,"anston",x,.412,5.955,z,.236,.215)
            quad(s,"dressed",x,z-.179,5.97,.201,.167,.167,.019)
            quad(s,"anston",x,z+.177,5.98,.211,.208,.21,.015)
            rose(s,x,6.019,z-.219,.083)
    quarters(s,"vertical-fins",root,display_layer="shaft")

# Assembly: lancets
def lancets(root):
    s=skin()
    for j,(z0,z1) in enumerate(((.86,9.24),(11.24,17.19),(20.23,27.57),
                                (29.34,36.68),(38.45,47.56))):
        a=z0+.322
        b=z1-(1.853 if j==4 else 1.063 if j>=2 else 1.027)
        for i in range(-3,4):
            x=i*1.184
            lit=abs(i) in (1,2)
            for f in (-1,1):
                quad(s,"anston",x+f*.291,(z0+z1)/2,5.784,.205,z1-z0-.05,.308)
                for u,y,r,k in ((.192,5.903,.028,"dressed"),(.239,5.946,.026,"anston"),
                                (.302,5.959,.02,"dressed"),(.369,5.958,.029,"anston")):
                    rod(s,k,(x+u*f,-y,z0+.089),(x+u*f,-y,z1-.19),r,7)
                quad(s,"worn",x+f*.252,(b+a)/2,5.936,.035,b-a,.069,.008)
            for p,q in ((a,(a+b)/2-.08),((a+b)/2+.08,b)):
                head=hood(x,q-.28,.36,.28)
                if lit:
                    facade(s,"leaded",head,5.683,5.702)
                    quad(s,"worn",x,q+.014,5.847,.43,.04,.131)
                    for f in (-1,1):
                        half=head[:17] if f<0 else head[16:]
                        corner=[(x,q+.032),(x+f*.193,q+.032),(x+f*.193,q-.281)]
                        facade(s,"anston",half+corner if f<0 else half+corner[::-1],5.746,5.921)
                vpath(s,"dressed",head,5.917,.028,7)
                vpath(s,"anston",hood(x,q-.289,.441,.344),5.978,.028,7)
                quad(s,"anston",x,p,5.884,.51,.077,.197,.016)
                if not lit:
                    for d in (-1,1):
                        niche(s,x+.177*d,5.853,p+.115,.26,(q-p)-.199,
                              "retained","anston")
            z=b+.115
            if lit:
                eye=[(x+.136*sin(t),z+.223-.268*cos(t)) for t in circle(0,tau,24)]
                facade(s,"leaded",eye[:-1],5.766,5.803)
                vpath(s,"clipsham",eye,5.872,.04)
            else:sequence(s,x,z+.265,5.878,.25,.654)
            for f in (-1,1):
                vpath(s,"dressed",[(x+f*.348,b-.051),(x+f*.332,z+.109),
                              (x+f*.165,z+.546),(x,z+.68)],5.925,.031,8)
            if j==4:
                # One carved boss and a cusped head under each corbel.
                rose(s,x,5.882,z+.857,.167,"worn","anston",6)
                tracery(s,x,5.966,z+.819,.82,.638,2)
                vpath(s,"anston",hood(x,z+.82,.959,.709),5.922,.047,8)
            else:
                quad(s,"dressed",x,z+.744,5.849,.83,.089,.23)
    quarters(s,"stepped-lancets",root,display_layer="shaft",lit=20)

# Assembly: buttresses
def buttresses(root):
    s=skin()
    rng=[1941]
    shaft_range=((.865,9.24),(11.24,17.19),(20.23,27.57),(29.34,36.68),(38.45,47.552))
    # The main square extends to 12 m. The clustered shafts and
    # crocketed gablets at the base stand forward of it.
    for f in (-1,1):
        for k in range(4):
            x=f*(4.425+k*.427)
            quad(s,"anston",x,23.97,5.855,.446,46.69,.236)
            for a,b in shaft_range:
                d=6.053 if b>17.19 else 6.194
                buttress=d-5.827
                blocks(s,x-.212,x+.212,d-.057,a+.04,b-.045,buttress,rng,.475,.558)
                u=x+.213*f
                shaft(s,u,d-.019,a+.063,b-a-.11,.061,"clipsham",8)
                rod(s,"dressed",(u-.049,-d,a),(u-.049,-d,b),.029,7)
                rod(s,"dressed",(u+.049,-d,a),(u+.049,-d,b),.029,7)
                m=.5*(a+b)
                for h,t in ((a+.184,m-.145),(m-.034,b-.125)):
                    niche(s,x,d,h,.291,t-h,"worn","anston")
                if b>20:
                    for n in (0,1):
                        rose(s,x,d+.032,b-.605-n*.217,.086)
                quad(s,"clipsham",x,m-.089,d-.061,.433,.152,.138,.021)
            for a,b in ((9.24,11.24),(17.19,20.23),(27.57,29.34),(36.68,38.45)):
                quad(s,"anston",x,(a+b)/2,5.913,.428,b-a,.266)
                niche(s,x,6.072,a+.15,.342,b-a-.239)
                if b>20:rose(s,x,6.054,b-.605,.113)
            for z in (9.24,11.24,17.19,20.23,27.57,29.34,36.68,38.45):
                ogee(s,"anston",x,.428,6.041 if z>17.19 else 6.121,z,.184,.153)
        quad(s,"clipsham",f*5.91,23.966,5.914,.375,46.611,.347,.021)
        for u in (.32,.19,.094):
            x=f*(6.078-u*.5)
            y=6.083-u*.5
            shaft(s,x,y,.711,46.723,.52*u,"anston",8)
            for z in STATIONS[1:-1]+(27.57,36.68):
                collar(s,"dressed",x,-y,z,u*.742,.28,8)
        for x in (4.51,5.963):
            u=x*f
            quad(s,"anston",u,8.919,6.135,.585,16.636,.261,.018)
            for v in (-.211,.211):
                shaft(s,u+v,6.278,1.04,16.192,.072,"dressed",8)
            for a,b in ((1.222,9.24),(9.24,11.24),(11.24,17.19)):
                for v in (-.109,.109):niche(s,u+v,6.294,a+.082,.18,b-a-.19)
                ogee(s,"dressed",u,.721,6.248,b,.232,.317)
            facade(s,"anston",[(u-.367,17.26),(u+.367,17.26),(u,18.223)],5.948,6.34)
            vpath(s,"dressed",[(u-.411,17.259),(u,18.23),(u+.411,17.259)],6.369,.065)
            lobes(s,u,6.359,17.597,.176,"dressed",4,"shaded",.023)
            for m in (-1,1):
                for j in range(3):
                    rose(s,u+m*(.319-.11*j),6.376,17.535+.247*j,.079)
            turn(s,"clipsham",[(.093,18.12),(.122,18.245),(.058,18.376),(.16,18.446),
                         (.038,18.55),(.054,18.678),(.006,18.82)],10,(u,-6.19,0),smooth=False)
    quarters(s,"corner-buttresses",root,display_layer="shaft")

# Assembly: stringcourses
def stringcourses(root):
    s=skin()
    for j,(z0,z1) in enumerate(((9.24,11.24),(17.19,20.23),(27.57,29.34),(36.68,38.45))):
        for z in (z0,z1):
            ogee(s,"anston",0,8.552,5.943,z,.213,.192)
        for i in range(-3,4):
            x=i*1.184
            h=z1-z0
            a=(z1+z0)/2
            quad(s,"clipsham",x,a,5.806,.791,h-.083,.124)
            for f in (-1,1):
                quad(s,"anston",x+f*.337,a,5.928,.12,h-.091,.204,.019)
                rod(s,"dressed",(x+f*.277,-5.969,z0),(x+f*.277,-5.969,z1),.029,7)
            if j==1:
                # Alternating lozenge panels and diagonal, leafy bands.
                for f in (-1,1):niche(s,x+.167*f,5.921,z0+.121,.292,h-.265)
                for p in range(3):
                    u=z0+.722+p*.692
                    vpath(s,"dressed",[(x-.32,u-.287),(x+.32,u+.269)],5.974,.059,7)
                    vpath(s,"anston",[(x-.329,u-.201),(x+.33,u+.359)],5.998,.033,7)
                    for f in (-1,1):
                        for d in (-1,1):
                            rose(s,x+.153*d,5.969,u+.147*d+.196*f,.082)
                lobes(s,x,5.978,z1-.39,.155,"anston",5,"soot",.024)
            else:
                vpath(s,"dressed",[(x-.302,a),(x,z0+.202),(x+.302,a),(x,z1-.198),(x-.302,a)],5.949,.035,8)
                sequence(s,x,a+.007,5.912,.307,.75)
                rose(s,x,5.972,a,.119,"clipsham","dressed",5)
                for f in (-1,1):
                    for t in (z0+.164,z1-.485):
                        niche(s,x+f*.161,5.919,t,.211,.344)
    quarters(s,"band-tracery",root,display_layer="shaft")

# Assembly: footing
def footing(root):
    s=skin()
    box(s,"hopton",(0,0,.449),(12,12,.826),bevel=.012)
    finish(s,"tower-footprint",root)
    s=skin()
    square_lip(s,"retained",[(5.94,.08),(6.428,.08),(6.428,.297),(6.363,.39),
                (6.363,.478),(6.339,.526),(6.31,.55),(6.259,.74),(6.203,.789),(5.94,.802)])
    for z,h,c in ((.299,.078,6.409),(.64,.121,6.274),(.823,.144,6.235)):
        square_lip(s,"clipsham",[(5.932,z-h/2),(c,z-h/2),(c+.018,z),(c-.016,z+h/2),(5.932,z+h/2)])
    for i in range(4):
        start=len(s["v"])
        for f in (-1,1):
            for x in (4.51,5.961):
                quad(s,"anston",f*x,.548,6.173,.794,.924,.533,.021)
                ogee(s,"dressed",f*x,.879,6.374,1.01,.22,.223)
            quad(s,"retained",f*6.066,.477,6.107,.726,.79,.568,.018)
        for j in range(8):
            quad(s,"dressed",(j-3.5)*1.184,.854,6.105,.39,.23,.256,.026)
        spin_at(s,start,i*pi/2)
    finish(s,"chamfer-plinth",root)
    s=skin()
    box(s,"pennant",(0,0,.025),(18,18,.05))
    rng=[1940]
    for j in range(30):
        y=-8.7+j*.6
        u=-9.
        while u<8.992:
            v=min(u+1.125*(.5 if j%2 and u==-9 else 1.),9.)
            if max(abs(u),abs(v),abs(y)+.3)>6.:
                k=("hopton","hopton","granite","pennant","hopton","hopton")[int(sample(rng)*6)]
                box(s,k,((u+v)/2,y,.067),(v-u-.008,.592,.042),bevel=.005)
            u=v
    finish(s,"scale-apron",root)

# Assembly: corbel_table
def corbel_table(root):
    s=skin()
    # Outward transition from the ordinary shaft to the large dial surrounds.
    quad(s,"anston",0,47.407,5.503,11.84,.367,1.103,.019)
    for i in range(8):
        x=(i-3.5)*1.184
        for j in range(5):
            z=46.517+.141*j
            y=5.938+j*.039
            quad(s,"retained" if j%2 else "anston",x,z,y,.273+.046*j,.18,.268+.035*j,.024)
            quad(s,"dressed",x,z+.032,y+.011,.311+.045*j,.035,.317+.044*j,.01)
        quad(s,"dressed",x,47.171,6.128,.436,.335,.327,.025)
        rose(s,x,6.296,47.157,.162,"anston","dressed",7)
        for f in (-1,1):
            quad(s,"dressed",x+.139*f,46.895,6.112,.092,.451,.168,.027)
            taper(s,"anston",[(x+.172*f,-6.09,47.23),(x+.194*f,-6.223,47.352),
                            (x+.236*f,-6.241,47.483)],.064,.126,8)
    for i in range(-3,4):
        x=i*1.184
        vpath(s,"dressed",hood(x,46.416,.942,.661),6.011,.067,9)
        tracery(s,x,6.031,46.394,.821,.616,2,"anston",.047)
        rose(s,x,6.036,47.129,.075,"clipsham","dressed",5)
        for p in (-1,1):
            u=x+.412*p
            quad(s,"retained",u,46.842,6.024,.126,.657,.142,.012)
            sequence(s,u,46.898,6.097,.074,.369)
    for j in range(17):
        x=(j-8)*.714
        rose(s,x,6.219,47.378,.126,"worn","anston",7)
        for d in (-1,1):
            vpath(s,"anston",curve([(x,47.374),(x+d*.16,47.43),(x+d*.223,47.359),
                      (x+d*.319,47.391),(x+d*.256,47.441)],4),6.257,.026,7)
    quad(s,"clipsham",0,47.357,6.021,12.413,.288,.391)
    ogee(s,"dressed",0,12.557,6.13,47.233,.13,.221)
    ogee(s,"dressed",0,12.79,6.278,47.609,.215,.281)
    for f in (-1,1):
        for j in range(4):
            x=f*(4.521+.41*j)
            shaft(s,x,6.035,46.4,1.027,.109,"clipsham",9)
            rose(s,x,6.212,47.006,.092,"anston","clipsham",6)
            quad(s,"dressed",x,47.182,6.062,.461,.119,.307,.016)
        # Quarter returns at the stepped corner.
        for j in range(5):
            h=46.623+.211*j
            d=6.006+.074*j
            quad(s,"anston",f*(d-.289),h,d-.192,.585,.244,.434,.031)
    quarters(s,"carved-corbel-table",root,display_layer="shaft")

# Assembly: movement_windows
def movement_windows(root):
    s=skin()
    for i in range(-3,4):
        x=i*1.217
        quad(s,"wall",x,48.912,5.243,1.216,2.416,.19)
        # Recessed dark twin lights on alternating bays, stone between.
        for m in (-1,1):
            u=x+m*.184
            j=6.168
            value="shaded" if i%2==0 else "leaded"
            face=hood(u,49.31,.328,.284,1)
            pts=[(u-.164,47.97)]+face+[(u+.164,47.97)]
            facade(s,value,pts,j-.028,j)
            if i%2!=0:
                for z in (48.21,48.66,49.11):
                    quad(s,"gate",u,z,6.185,.331,.029,.051,.003)
                for t in (-1,1):
                    quad(s,"sash",u+t*.054,48.675,6.193,.011,1.432,.033)
            else:
                quad(s,"worn",u,48.692,6.098,.314,.922,.11)
            niche(s,u,6.219,47.977,.316,1.622,"clipsham","dressed")
            quad(s,"anston",x+.453*m,48.924,5.649,.233,2.36,1.118)
        quad(s,"clipsham",x,48.832,6.082,.071,1.821,.314,.012)
        quad(s,"anston",x,47.838,5.587,1.219,.24,1.101,.013)
        quad(s,"anston",x,49.79,5.523,1.219,.648,.861,.021)
        for m in (-1,1):
            quad(s,"dressed",x+.446*m,49.77,6.282,.161,.577,.494,.013)
            facade(s,"anston",[(x+.458*m,49.71),(x+.292*m,49.929),
                   (x+.057*m,50.041),(x+.454*m,50.05)],6.15,6.591)
        tracery(s,x,6.541,49.424,1.043,.533,2,"dressed",.074,False)
        vpath(s,"anston",hood(x,49.393,1.106,.596),6.558,.048,8)
        quad(s,"retained",x,50.036,6.235,1.218,.175,.628,.019)
        rose(s,x,6.613,50.065,.08)
    for i in range(8):
        x=(i-3.5)*1.217
        quad(s,"anston",x,48.932,6.212,.22,2.441,.667,.022)
        # Two shoulders and a carved die underneath the arcade.
        shape=[(47.711,.475,6.667),(47.874,.416,6.706),(47.95,.337,6.665),
               (48.05,.298,6.559),(48.409,.298,6.559),(48.502,.349,6.59),
               (48.698,.171,6.378),(48.917,.158,6.378),(49.162,.219,6.568),
               (49.803,.219,6.568),(49.937,.257,6.667),(50.138,.329,6.671)]
        loft(s,"clipsham",[[(x-w/2,-y,z),(x+w/2,-y,z),(x+w/2,-6.085,z),(x-w/2,-6.085,z)]
                               for z,w,y in shape],smooth=False,caps=True)
        for m in (-1,1):
            rod(s,"dressed",(x+.081*m,-6.557,49.145),(x+.081*m,-6.557,49.91),.031,7)
            for k in range(4):
                for n in range(3):
                    quad(s,"soot",x+.149*m,48.108+k*.074,6.182+n*.124,.018,.056,.057)
        rose(s,x,6.561,49.789,.105,"anston","dressed",5)
        lobes(s,x,6.588,48.248,.112,"anston",4,"shaded",.019)
        rose(s,x,6.609,48.246,.082,"retained","anston",4)
        for k in (-1,1):
            quad(s,"dressed",x,48.231+k*.201,6.527,.349,.071,.216,.011)
        quad(s,"dressed",x,47.799,6.551,.499,.118,.277,.016)
    ogee(s,"anston",0,8.693,6.494,47.765,.197,.277)
    ogee(s,"clipsham",0,8.745,6.49,50.139,.161,.241)
    quarters(s,"movement-arcades",root,display_layer="works")

# Assembly: casements
def casements(root):
    s=skin()
    rng=[2017]
    for f in (-1,1):
        a=5.244*f
        quad(s,"anston",a,48.951,5.62,2.036,2.534,1.223)
        blocks(s,a-.912,a+.912,6.28,47.871,50.137,.107,rng)
        for j in (-1,1):
            x=a+j*.398
            for d in (-1,1):
                niche(s,x+d*.159,6.361,48.406,.275,1.282,"worn","anston")
                quad(s,"worn",x+d*.16,48.965,6.306,.273,.957,.117)
            tracery(s,x,6.371,49.539,.701,.47,0)
            sequence(s,x,49.741,6.389,.153,.405)
            quad(s,"anston",x,48.176,6.346,.732,.428,.221,.02)
            lobes(s,x,6.467,48.217,.153,"dressed",4,"shaded",.019)
            rose(s,x,6.497,48.211,.12)
            ogee(s,"anston",x,.763,6.343,47.956)
        for u in (a-.818,a,a+.818):shaft(s,u,6.343,47.947,2.152,.055)
        ogee(s,"clipsham",a,2.025,6.338,50.145,.117,.21)
        quad(s,"retained",f*6.142,49.007,6.141,.358,2.537,.369,.05)
        shaft(s,f*6.251,6.238,47.691,2.762,.129,"dressed",8)
    quarters(s,"shoulder-lights",root,display_layer="works")

# Assembly: royal_return
def royal_return(root):
    s=skin()
    rng=[1952]
    for f in (-1,1):
        # 2 x 2 blind lights, with the stone VR initials in the
        # bottom lozenges and flower bosses in the upper row.
        a=f*5.224
        quad(s,"anston",a,54.967,5.946,2.039,8.566,.741)
        blocks(s,a-.993,a+.993,6.341,50.801,59.326,.12,rng,.527,1.486)
        for j in (-1,1):
            u=a+.417*j
            for d in (-1,1):
                x=u+.188*d
                for h,t in ((50.962,53.448),(54.202,56.041),(56.825,59.035)):
                    niche(s,x,6.412,h,.287,t-h,"clipsham","dressed")
                    quad(s,"retained",x,h+.345*(t-h),6.332,.237,.677*(t-h),.081,.006)
                    for w in (-1,1):rod(s,"anston",(x+w*.11,-6.393,h),(x+w*.11,-6.393,t-.26),.021,7)
            for z in (53.89,56.456):
                for d in (-1,1):
                    vpath(s,"anston",[(u-.383,z+.625*d),(u+.36,z-.347*d)],6.412,.032,8)
                    vpath(s,"dressed",[(u+.383,z+.625*d),(u-.36,z-.347*d)],6.432,.032,8)
                    shaft(s,u+d*.348,6.431,z-.543,1.086,.028)
                lobes(s,u,6.423,z,.266,"anston",4,"worn",.022)
            rose(s,u,6.46,56.456,.193,"clipsham","dressed",9)
            inscription(s,"V" if j<0 else "R",u,.291,53.891,6.519,"anston","dressed")
            vpath(s,"dressed",hood(u,58.82,.703,.357),6.417,.031)
            for d in (-1,1):
                for r in (.099,.284):shaft(s,u+d*r,6.366,50.844,.213,.036,"anston",8)
        for d in (-1,0,1):
            u=a+d*.828
            shaft(s,u,6.388,50.771,8.392,.058)
            for i in range(8):collar(s,"clipsham",u,-6.39,51.579+i*.983,.065,.035)
        quad(s,"anston",6.168*f,54.993,6.188,.374,8.457,.36,.041)
        for j in range(16):
            k=("anston","dressed","clipsham","worn","anston")[int(sample(rng)*5)]
            quad(s,k,6.197*f,51.006+.521*j,6.195,.402,.513,.391,.038)
        for z in (50.874,59.228):
            ogee(s,"dressed",a,2.163,6.376,z,.184,.218)
    quarters(s,"royal-lozenges",root,display_layer="bezels")

# Assembly: chequers
def chequers(root):
    s=skin()
    for f in (-1,1):
        x=4.276*f
        y=6.625
        r=.213
        drum(s,"worn",r,50.027,61.814,8,(x,-y,0))
        for z in (50.169,50.84,54.91,59.135,59.949,61.068,61.767):
            shape=[(.177,-.207),(.192,-.151),(.24,-.12),(.264,-.062),
                   (.273,.022),(.266,.057),(.217,.092),(.188,.128),(.187,.18)]
            turn(s,"anston",[(u,z+t) for u,t in shape],8,(x,-y,0),smooth=False)
            collar(s,"gilt",x,-y,z+.032,.277,.059,8)
            collar(s,"or",x,-y,z-.096,.251,.033,8)
        for a in (-3*pi/8,-pi/8,pi/8,3*pi/8):
            xx=x+.197*sin(a)
            yy=-y-.197*cos(a)
            for i in range(59):
                z=50.256+.1926*i
                if any(abs(z-k)<.156 for k in (50.169,50.84,54.91,59.135,59.949,61.068,61.767)):continue
                j=int((a+3*pi/8)*4/pi)
                if (i+j)%2==0:
                    box(s,"leaf",(xx,yy,z),(.158,.016,.149),a,.003)
                    for f0 in (-1,1):
                        for g in (-1,1):
                            u,v=local((.054*f0,-.009),a,xx,yy)
                            oval(s,"tarnish",(u,v,z+.052*g),(.012,.012,.014),6,4)
                else:
                    box(s,"gilt",(xx,yy,z),(.039,.021,.039),a+pi*.25,.004)
        turn(s,"gilt",[(0,49.908),(.135,49.975),(.172,50.054),(.181,50.101)],12,(x,-y,0))
        crownlet(s,x,y,61.749,.358)
    quarters(s,"gilded-crown-staves",root,display_layer="bezels")

# Assembly: saint_george
def saint_george(root):
    s=skin()
    # The red-on-white shields sit below the open arcade, not in
    # the two rows of national emblems on the iron roof.
    quad(s,"shaded",0,59.598,6.04,8.542,.748,1.041,.008)
    ogee(s,"anston",0,8.638,6.509,59.247,.18,.163)
    ogee(s,"dressed",0,8.638,6.544,59.953,.203,.213)
    for z in (59.31,59.907):
        quad(s,"leaf",0,z,6.579,8.597,.042,.054,.005)
    for i in range(-3,4):
        x=i*1.184
        facade(s,"leaf",[(x-.193,59.442),(x+.123,59.442),(x+.268,59.775),(x-.047,59.775)],
               6.55,6.609)
        for f in (-1,1):
            lobes(s,x+.25*f-.036,6.58,59.612,.137,"anston",4,"worn",.019)
            for v in (-1,1):
                pts=curve([(x+f*.088,59.57+v*.189),(x+f*.208,59.57+v*.149),
                           (x+f*.281,59.57+v*.031),(x+f*.33,59.57+v*.028)],5)
                vpath(s,"dressed",pts,6.596,.023,7)
    for j in range(6):
        x=(j-2.5)*1.184
        cross_shield(s,x,59.618,6.679,.534,.571)
    quarters(s,"george-crosses",root,display_layer="bezels",shields=6)

# Assembly: dial_balcony
def dial_balcony(root):
    s=skin()
    quad(s,"anston",0,59.968,6.103,8.536,.18,1.173,.021)
    for i in range(-3,4):
        x=i*1.184
        for m in (-1,0,1):
            u=x+m*.239
            z=60.493
            vpath(s,"dressed",[(u-.109,60.1),(u-.109,z),(u,z+.159),
                    (u+.109,z),(u+.109,60.1)],6.508,.037,8)
            vpath(s,"leaf",[(u-.111,60.08),(u-.111,z),(u,z+.156),
                    (u+.111,z),(u+.111,60.08)],6.553,.012,7)
    for i in range(6):
        x=(i-2.5)*1.184
        p=[(x-.425,60.45),(x,60.964),(x+.425,60.45),(x,59.987),(x-.425,60.45)]
        vpath(s,"anston",p,6.536,.052,8)
        vpath(s,"leaf",p,6.595,.023,8)
        for k in range(4):
            pts=[local((u,v),k*pi*.5,x,60.449) for u,v in
                ((0,0),(-.041,.12),(-.087,.135),(-.101,.199),(-.062,.231),(-.027,.198))]
            vpath(s,"leaf",curve(pts,4),6.543,.035)
            u,v=local((0,.209),k*pi/2,x,60.45)
            rose(s,u,6.559,v,.071,"leaf","or",4)
        rose(s,x,6.58,60.454,.068,"or","gilt",6)
        turn(s,"anston",[(.158,61.123),(.118,61.197),(.072,61.312),(.082,61.396),
                          (.102,61.428)],8,(x,-6.469,0),smooth=False)
        bud(s,x,6.47,61.4,.106,.388)
    p=[(-4.309,60.714)]
    for j in range(6):
        x=(j-2.5)*1.184
        p.extend([(x-.346,60.714),(x,61.091),(x+.346,60.714)])
    p.append((4.309,60.714))
    for a,b in zip(p,p[1:]):
        for t,d,w,k in ((-.054,.189,.122,"anston"),(.039,.208,.105,"dressed"),
                         (.119,.228,.071,"anston"),(.167,.237,.042,"leaf")):
            beam(s,k,(a[0],-6.435,a[1]+t),(b[0],-6.435,b[1]+t),w,d,up=(0,1,0))
    # Stone returns continue around the corner, with an ungilded shield.
    for f in (-1,1):
        x=5.316*f
        quad(s,"anston",x,59.658,6.022,2.12,.797,.648)
        ogee(s,"clipsham",x,2.197,6.327,59.407,.223,.189)
        ogee(s,"anston",x,2.204,6.337,60.012,.221,.222)
        cross_shield(s,x,59.712,6.458,.48,.49,False)
        for i in range(8):
            u=x+(i-3.5)*.235
            niche(s,u,6.367,60.079,.176,.569,"anston","dressed",True)
        ogee(s,"clipsham",x,2.242,6.296,60.719,.176,.214)
    quarters(s,"dials-parapet",root,display_layer="belfry")

# Assembly: water_spouts
def water_spouts(root):
    # Winged stone beasts point along the diagonal. Shorter figures
    # at the feet of the dials hold escutcheons.
    s=skin()
    for z,reach,m in ((59.875,1.091,1.),(50.407,.414,.732),(47.335,.377,.716)):
        n=len(s["v"])
        d=reach-.191
        quad(s,"gargoyle",0,z-.165,.014,.392,.448,.561,.042)
        curve1=curve([(0,-.067,z-.478*m),(0,-.231,z-.297*m),
                      (0,-.412*reach,z-.082*m),(0,-d,z+.066*m)],5)
        tube(s,"anston",curve1,[.192*m+.023*cos(k*pi/4) for k in range(len(curve1))],12)
        for f in (-1,1):
            pts=[(.085,0,.046),(.633,-.037,.202),(.567,-.104,.047),
                 (.512,-.095,-.082),(.338,-.252,-.066),(.31,-.25,-.189),(.154,-.201,-.329)]
            for i in range(len(pts)-1):
                t=[(u*f*m,v*m-.118,z+w*m) for u,v,w in (pts[i],pts[i+1],(.162,-.49*reach,-.107))]
                a,b,c=[Vector(p) for p in t]
                if (b-a).cross(c-a).y>0:t=t[::-1]
                loft(s,"retained",[[tuple(Vector(u)+Vector((0,.036,0))) for u in t],t],smooth=False,caps=True)
                tube(s,"anston",t,.029*m,7)
            taper(s,"dressed",[(f*.096*m,-.12,z-.26*m),(f*.189*m,-.327,z-.231*m),
                  (f*.125*m,-d-.084,z-.119*m)],.052*m,.034*m,10)
            for j in range(3):
                oval(s,"clipsham",(f*(.11+.033*j)*m,-d-.136,z-.144*m),(.023*m,.057*m,.026*m),9,6)
        oval(s,"gargoyle",(0,-d,z+.051*m),(.201*m,.185*m,.19*m),20,11,.032)
        oval(s,"anston",(0,-d-.135*m,z+.016*m),(.143*m,.106*m,.096*m),16,9)
        oval(s,"soot",(0,-d-.222*m,z-.021*m),(.081*m,.028*m,.051*m),12,7)
        oval(s,"retained",(0,-d-.163*m,z-.073*m),(.115*m,.065*m,.034*m),13,6)
        for f in (-1,1):
            taper(s,"anston",[(f*.108*m,-d,z+.161*m),(f*.131*m,-d+.051*m,z+.213*m),
                  (f*.179*m,-d+.101*m,z+.289*m)],.071*m,.013*m,8)
            oval(s,"worn",(f*.088*m,-d-.151*m,z+.099*m),(.041*m,.037*m,.037*m),12,7)
            oval(s,"soot",(f*.088*m,-d-.18*m,z+.102*m),(.019*m,.015*m,.02*m),10,6)
            vpath(s,"dressed",[(f*x*m,z+t*m) for x,t in ((.023,.146),(.083,.134),(.155,.172))],d+.16*m,.024*m)
            for j in range(3):
                taper(s,"anston",[(f*.151*m,-d+.061*j*m,z+.098*m),
                    (f*.197*m,-d+.011+.066*j*m,z+.026*m),(f*.209*m,-d+.101*j*m,z-.049*m)],.044*m,.016*m,7)
        if m<1:cross_shield(s,0,z-.326*m,d+.206,.325*m,.434*m,False)
        spin_at(s,n,-pi/4,-6.246,-6.246)
    quarters(s,"drain-beasts",root,display_layer="bezels")

# Assembly: bell_arcade
def bell_arcade(root):
    s=skin()
    for j in range(-3,4):
        x=j*1.184
        # Pugin's seven pierced lancets. The cusps are moulded on
        # both sides of the opening, with separate splayed soffits.
        def head(v):
            p=[]
            for curve_points in (((-.398,0),(-.396,.079),(-.362,.159),(-.289,.185),(-.234,.155)),
                     ((-.234,.155),(-.306,.271),(-.268,.399),(-.193,.457),(-.126,.421)),
                     ((-.126,.421),(-.169,.531),(-.123,.633),(-.054,.709),(0,.789))):
                path=curve(curve_points,4)
                p.extend(path[1:] if p else path)
            return [(x+a*(1+v),62.523+b*(1+.527*v)) for a,b in p+[(-u,v0) for u,v0 in p[-2::-1]]]
        inner=head(0)
        for delta,k,t in ((.096,"anston",5.273),(.195,"dressed",5.336),(.268,"clipsham",5.274)):
            edge=head(delta)
            relief(s,k,edge,inner,4.536,t)
            vpath(s,"dressed",edge,t,.022,7)
            inner=edge
        for f in (-1,1):
            # The branching pair of ogees meet the central cusp.
            p=curve([(x+.473*f,62.494),(x+.439*f,62.973),(x+.353*f,63.189),
                     (x+.179*f,63.372),(x+.047*f,63.55),(x,64.05)],6)
            for y,r in ((5.347,.047),(5.398,.015),(4.509,.041)):
                vpath(s,"dressed",p,y,r,8)
            for u in (.301,.426):
                vpath(s,"anston",curve([(x+.074*f,63.845),(x+.131*f,63.596),
                    (x+.269*f,63.465),(x+u*f,63.371)],4),5.351,.026,7)
            lobes(s,x+f*.218,5.371,63.636,.08,"dressed",3,"shaded",.014)
        for y,w,h in ((4.476,.906,1.26),(5.326,.891,1.278),(5.361,.983,1.352),
                       (5.342,1.103,1.404)):
            arc=hood(x,62.649,w,h)
            vpath(s,"dressed",arc,y,.026 if w<1 else .032,9)
            for f in (-1,1):
                rod(s,"dressed",(x+f*w*.5,-y,60.09),(x+f*w*.5,-y,62.664),.028,8)
        for f in (-1,1):
            # Fill over the apex and leave the narrow blind recess.
            q=hood(x,62.649,1.147,1.43)
            r=q[:17] if f<0 else q[16:]
            t=[(x,64.282),(x+.595*f,64.282),(x+.595*f,62.62)]
            facade(s,"anston",r+t if f<0 else r+t[::-1],4.662,5.227)
            # Side quatrefoils sit between the shoulders of the arch.
            u=x+.441*f
            vpath(s,"anston",[(u,63.139),(x+.397*f,63.436),(x+.285*f,63.672),
                                (x+.156*f,63.883)],5.341,.051)
            lobes(s,u,5.322,63.933,.086,"dressed",4,"worn",.016)
    for j in range(8):
        x=(j-3.5)*1.184
        quad(s,"anston",x,61.992,4.884,.235,3.947,.786,.024)
        for u,d in ((-.073,5.28),(.073,5.28),(0,5.346),(-.073,4.475),(.073,4.475)):
            shaft(s,x+u,d,60.09,2.621,.058,"dressed",10)
        for f in (-1,1):
            vpath(s,"dressed",[(x+f*.06,62.591),(x+f*.065,63.067),
                               (x+f*.136,63.423)],5.395,.047)
        quad(s,"clipsham",x,63.371,5.101,.161,1.507,.533,.021)
        rose(s,x,5.351,64.082,.073)
    for f in (-1,1):
        x=4.815*f
        quad(s,"anston",x,62.066,4.771,1.124,4.18,1.103,.013)
        for u in (-.365,0,.365):
            for z0,z1 in ((60.188,61.232),(61.232,63.767)):
                niche(s,x+u,5.379,z0,.296,z1-z0,"anston","dressed")
            for z in (60.29,61.251,63.841):
                rose(s,x+u,5.414,z,.09,"anston","clipsham",5)
        for t in (-.527,.527):shaft(s,x+t,5.36,60.089,4.083,.077,"dressed",8)
        ogee(s,"anston",x,1.088,5.33,61.112,.124,.189)
    quad(s,"dressed",0,64.211,4.96,10.791,.257,.943,.016)
    ogee(s,"anston",0,10.953,5.388,64.198,.151,.237)
    quarters(s,"belfry-openings",root,display_layer="belfry")

# Assembly: wirework
def wirework(root):
    s=skin()
    for j in range(7):
        x=(j-3)*1.184
        quad(s,"ash",x,62.006,4.446,1.091,.037,.079)
        for i in range(-12,13):
            u=x+i*.04
            quad(s,"flange",u,62.027,4.57,.015,3.915,.013)
        for i in range(98):
            z=60.061+i*.04
            quad(s,"flange",x,z,4.576,1.026,.016,.013)
    for f in (-1,1):
        x=6.187*f
        shaft(s,x,6.172,60.118,2.215,.124,"anston",8)
        collar(s,"clipsham",x,-6.172,62.368,.162,.206,8)
        turn(s,"anston",[(.131,62.387),(.119,62.557),(.113,62.669),(.083,62.923),(.046,63.061),
                   (.086,63.127),(.044,63.26),(.01,63.369)],8,(x,-6.172,0),smooth=False)
        for j in range(4):
            for i in range(4):
                a=i*pi/2
                u=(.14-.018*j)*sin(a)
                v=(.14-.018*j)*cos(a)
                p=(x+u,-6.172-v,62.556+j*.17)
                taper(s,"dressed",[p,(p[0]+u*.262,p[1]-v*.262,p[2]+.069),
                       (p[0]+u*.03,p[1]-v*.03,p[2]+.122)],.052-.006*j,.028,8)
        path=curve([(x,-6.172,61.316),(6.09*f,-6.026,61.66),(5.942*f,-5.87,61.894),
                    (5.587*f,-5.566,62.237),(5.188*f,-5.266,62.592)],6)
        for h,r in ((0,.132),(.149,.053),(-.131,.06)):
            tube(s,"anston",[(u,v,z+h) for u,v,z in path],r,8)
    quarters(s,"belfry-screens",root,display_layer="belfry")

# Assembly: shields
def shields(root):
    for upper in (False,True):
        s=skin()
        width=3.097 if upper else 5.73
        center=77.145 if upper else 64.59
        shape=(
            (width-.46,center-.361),(width-.221,center-.361),(width-.165,center-.321),
            (width-.116,center-.103),(width-.046,center+.143),(width,center+.169),
            (width,center+.334),(width-.464,center+.334))
        # Use shallow trapezoids to mitre the castings at the arrises.
        for (x,z),(u,t) in zip(shape,shape[1:]+shape[:1]):
            solid(s,"flange",[(-x,-x,z),(x,-x,z),(u,-u,t),(-u,-u,t)])
        panels=("thistle","shamrock","lily","portcullis","leek") if upper else (
               "union","thistle","shamrock","rose","lily","portcullis","leek","union")
        gap=(width-.287)*2/(len(panels)+1)
        for j,k in enumerate(panels):
            x=(j-.5*(len(panels)-1))*gap
            device(s,k,x,width+.012,center,.672 if upper else .711)
            for i in range(5):
                u=x-.223+i*.111
                beam(s,"dentil",(u,-width+.297,center-.321),(u,-width-.003,center+.163),.055,.043)
        for j in range(len(panels)+1):
            u=(j-.5*len(panels))*gap
            rose(s,u,width-.073,center,.176,"gilt","leaf",6)
            for f in (-1,1):
                p=curve([(u,center),(u+f*.102,center+.123),(u+f*.201,center+.114),
                         (u+f*.239,center-.045),(u+f*.142,center-.032)],4)
                vpath(s,"leaf",p,width-.046,.024,7)
                rose(s,u+.229*f,width-.064,center-.046,.075,"gilt","or",5)
        for r,z,w,k in ((width-.251,center-.324,.035,"iron"),(width-.197,center-.261,.021,"gilt"),
                        (width-.032,center+.183,.03,"fold"),(width-.022,center+.251,.042,"iron"),
                        (width+.014,center+.352,.064,"fold")):
            rod(s,k,(-r,-r,z),(r,-r,z),w,10)
        n=len(s["v"])
        rose(s,0,width*sqrt(2)-.068,center+.067,.202,"cross","leaf",5)
        rose(s,0,width*sqrt(2)+.004,center+.067,.106,"argent","gilt",5)
        spin_at(s,n,-pi/4)
        quarters(s,"ayrton-emblems" if upper else "national-emblems",root,
                 shields=len(panels),display_layer="spire" if upper else "hood")

# Assembly: gilded_balusters
def gilded_balusters(root):
    for upper in (False,True):
        s=skin()
        width=3.097 if upper else 5.73
        z=77.501 if upper else 64.946
        h=.852 if upper else 1.241
        count=18 if upper else 28
        for j in range(count):
            crest(s,width*2*(j+.5)/count-width,width-.041,z,2*width/count,h)
        for v in (.08,.489,.784):
            rod(s,"flange",(-width,.045-width,z+h*v),(width,.045-width,z+h*v),.022,9)
        a=width-.251
        iron_spike(s,a,a,z,4.69 if upper else 5.048,not upper)
        for f in (-1,1):
            u=width-.061 if f>0 else a-.152
            y=width-.061 if f<0 else a-.152
            bud(s,u,y,z+h*.714,.081,.447)
            rod(s,"iron",(u,-y,z),(u,-y,z+h*.979),.042,9)
            rod(s,"flange",(u,-y,z+h*.976),(a,-a,z+h*1.224),.019,7)
        rod(s,"iron",(a,-a,z+1.8),(a*.745,-a*.745,z+1.591),.034,9)
        quarters(s,"upper-fretwork" if upper else "lower-fretwork",root,
                 display_layer="spire" if upper else "hood")

# Assembly: cast_roofs
def cast_roofs(root):
    rng=[1859]
    for high in (False,True):
        s=skin()
        a,b,N=(77.473,91.363,22) if high else (64.882,72.042,11)
        for j in range(N):
            iron_course(s,a+(b-a)*j/N,a+(b-a)*(j+1)/N,high,rng)
        part="spire" if high else "hood"
        path=[(roof_width(z,high),-roof_width(z,high),z) for z in circle(a,b,3*N)]
        tube(s,"flange",path,.054,9)
        for f in (-1,1):
            tube(s,"fold",[(x+f*.049,y+f*.049,z) for x,y,z in path],.027,8)
        for j in range(N-1):
            z=a+(b-a)*(j+.575)/N
            w=roof_width(z,high)
            crocket(s,(w,-w,z),pi*.25,.222 if high else .284,"iron")
            oval(s,"gilt",(w+.103,-w-.103,z+.19),(.03,.033,.046),9,6)
        quarters(s,"spire-courses" if high else "belfry-courses",root,display_layer=part)
        s=skin()
        if high:
            for h,xs in ((79.479,(-1.314,0,1.314)),(82.233,(-.676,.676)),(85.218,(0,)),(88.016,(0,))):
                for x in xs:lucarne(s,x,h,True)
        else:
            for j in (-3,-1,1,3):lucarne(s,j*1.069,65.754)
            for j in (-1,0,1):lucarne(s,j*2.093,68.49)
        quarters(s,"spire-vents" if high else "roof-lights",root,display_layer=part)

# Assembly: lantern_arcades
def lantern_arcades(root):
    s=skin()
    for j in range(5):
        x=(j-2)*.956
        z=75.473
        for k in range(13):
            quad(s,"flange",x+(k-6)*.062,74.48,2.477,.009,4.437,.009)
        for k in range(70):
            quad(s,"flange",x,72.253+k*.063,2.48,.87,.011,.011)
        for f in (-1,1):
            u=x+f*.203
            vpath(s,"leaf",hood(u,76.328,.414,.327),2.701,.032,8)
            for i in range(3):
                q=x+f*.203+i*.085*f
                vpath(s,"or",[(q,76.455),(q+.032*f,76.532),(q+.053*f,76.579)],2.748,.014,7)
        # Openwork verticals split at the springing of the main arch.
        vpath(s,"leaf",hood(x,z-.286,.812,.401),2.743,.047,10)
        rod(s,"gilt",(x,-2.739,z+.097),(x,-2.739,76.688),.044,10)
        for m in range(3):
            h=z+.312+m*.349
            for f in (-1,1):
                p=curve([(x,2.751,h-.096),(x+.122*f,2.746,h+.011),
                        (x+.138*f,2.731,h+.084),(x+.211*f,2.744,h+.091)],4)
                taper(s,"leaf",[(u,-v,t) for u,v,t in p],.046,.032,9)
                oval(s,"or",(x+.217*f,-2.741,h+.079),(.038,.053,.06),9,7)
        for f in (-1,1):
            for i in range(3):
                u=.157+.089*i
                rose(s,x+u*f,2.771,z+.169-i*.125,.061,"or","leaf",4)
        bud(s,x,2.738,76.562,.069,.291)
    for i in range(6):
        x=(i-2.5)*.956
        quad(s,"ash",x,74.486,2.584,.167,4.749,.24,.013)
        for f in (-1,1):
            shaft(s,x+.066*f,2.701,72.213,4.656,.031,"leaf",9)
        quad(s,"dentil",x,74.619,2.722,.042,4.204,.069,.011)
        for z in (72.344,73.118,75.119,76.491,76.779):
            collar(s,"leaf",x,-2.712,z,.108,.151,8)
        for j in range(6):
            h=76.089+.136*j
            bud(s,x,2.731,h,.051,.16)
    for f in (-1,1):
        u=2.627*f
        quad(s,"fold",u,74.529,2.598,.323,4.612,.256,.009)
        shaft(s,u,2.713,72.179,4.631,.078,"leaf")
        for j in range(4):
            quad(s,"leaf",u,75.374+.353*j,2.782,.306,.033,.054,.011)
        quad(s,"ash",2.744*f,74.396,2.708,.113,4.33,.149,.019)
        for z in (72.377,75.137,76.668):collar(s,"leaf",2.708*f,-2.704,z,.169,.117,8)
    quad(s,"iron",0,76.764,2.488,5.63,.197,.664,.016)
    quarters(s,"lantern-arcades",root,display_layer="lantern")

# Assembly: iron_walk
def iron_walk(root):
    s=skin()
    for i in range(16):
        x=(i-7.5)*.424
        p=curve([(x,-2.906,71.546),(x,-3.191,71.673),(x,-3.376,71.786),
                 (x,-3.326,71.974),(x,-3.188,71.964),(x,-3.139,71.881),
                 (x,-3.217,71.834)],5)
        tube(s,"iron",p,.033,7)
        oval(s,"leaf",p[-1],(.051,.052,.054),10,6)
        rod(s,"flange",(x-.159,-3.345,72.04),(x,-3.335,72.186),.026,8)
        rod(s,"iron",(x+.159,-3.345,72.04),(x,-3.335,72.186),.026,8)
        bud(s,x,3.278,72.277,.057,.183)
    for j in range(9):
        x=(j-4)*.839
        rod(s,"flange",(x,-3.303,72.072),(x,-3.303,73.124),.027,9)
        for h in (72.05,72.489,72.984,73.124):
            oval(s,"leaf",(x,-3.303,h),(.052,.052,.058),11,6)
    for z in (72.09,72.496,73.006):
        rod(s,"iron",(-3.38,-3.307,z),(3.38,-3.307,z),.029,10)
    quad(s,"iron",0,72.079,3.113,6.777,.121,.565,.008)
    quad(s,"flange",0,72.106,3.362,6.742,.037,.067)
    for j in range(39):
        quad(s,"dentil",(j-19)*.171,72.154,3.066,.024,.026,.525)
    quarters(s,"ayrton-gallery",root,display_layer="lantern")

# Assembly: oriel
def oriel(root):
    s=skin()
    window=skin()
    # Open grating with the companionway in the right front corner.
    for j in range(61):
        v=(j-30)*.094
        lower= -1.196 if 1.18<v<2.612 else -2.826
        right=1.194 if -2.612<v< -1.18 else 2.828
        rect(s,"ash",v-.012,lower,72.066,v+.012,2.822,72.129)
        rect(s,"iron",-2.822,v-.009,72.057,right,v+.009,72.123)
        if 1.18<v<2.612:rect(s,"ash",v-.012,-2.831,72.066,v+.012,-2.621,72.129)
        if -2.612<v< -1.18:rect(s,"iron",2.624,v-.009,72.057,2.827,v+.009,72.123)
    for x in (1.192,2.644):
        quad(s,"iron",x,72.026,1.926,.085,.215,1.523)
        for y in (-1.199,-2.62):
            rod(s,"ash",(x,y,72.084),(x,y,73.017),.023,10)
        rod(s,"ash",(x,-1.203,73.012),(x,-2.62,73.012),.026,10)
    for y in (-1.15,-2.671):quad(s,"iron",1.917,72.01,-y,1.579,.118,.086)
    drum(s,"iron",1.074,72.024,72.138,8)
    drum(s,"ash",.98,72.071,73.675,8)
    for j in range(8):
        n=len(s["v"])
        quad(s,"ash",0,73.879,1.312,1.113,.272,.378,.026)
        for f in (-1,1):
            p=curve([(f*.281,-.853,72.381),(f*.301,-.921,73.193),
                     (f*.331,-1.037,73.498),(f*.36,-1.403,73.773)],7)
            tube(s,"ash",p,.062,8)
        for k in range(7):
            bolt(s,"cap",0,1.499,73.87,.028,.034,(k-3)*.141,8)
        quad(s,"tin",0,74.009,1.417,1.199,.067,.19,.018)
        cage=window if j<2 else s
        mark=len(cage["v"])
        quad(cage,"lampglass",0,75.145,1.49,1.229,2.178,.012)
        for f in (-1,1):
            beam(cage,"ash",(f*.587,-1.501,74.08),(-f*.587,-1.501,76.221),.022,.031)
        quad(cage,"ash",.614,75.109,1.481,.07,2.262,.081,.009)
        quad(cage,"ash",0,76.261,1.454,1.246,.102,.109,.013)
        if j<2:spin_at(cage,mark,j*pi/4)
        spin_at(s,n,j*pi/4)
    for z in (74.011,76.319):
        drum(s,"tin",1.62,z-.051,z+.041,8)
        annulus(s,"cap",.24,.515,z-.079,z+.105,32)
    # Stacked LED rings, supported by the original octagonal gallery.
    drum(s,"iron",.213,73.1,74.35,48)
    drum(s,"tin",.158,74.31,76.022,48)
    drum(s,"cap",.26,74.284,74.329,48,bevel=.006)
    drum(s,"tin",.192,74.315,74.442,48,bevel=.012)
    ring(s,"pewter",.195,74.361,.005,64,6)
    for j in range(8):
        a=j*tau/8
        beam(s,"ash",radial(a,1.288,74.097),radial(a,.172,74.329),.072,.085)
        plate(s,"cap",a,.193,74.331,.069,.077,.048,.006)
        bolt(s,"pewter",a,.229,74.337,.028,.027)
        x,y=polar(.215,a)
        drum(s,"ash",.016,74.334,74.372,7,(x,y,0))
    for j in range(9):
        h=74.42+j*.173
        drum(s,"frost",.196,h,h+.169,64,bevel=.007)
        for dz in (.017,.049,.068,.087):
            ring(s,"pewter",.198,h+dz,.0058,64,6)
        annulus(s,"lamp",.189,.2,h+.092,h+.162,64)
    for j in range(8):
        a=j*tau/8
        plate(s,"ash",a,.276,74.233,.127,.134,.086,.016)
        for z in (74.193,74.269):bolt(s,"pewter",a,.316,z,.022,.026)
        rod(s,"cap",radial(a,.38,74.228,-.067),radial(a,.38,74.228,.067),.024,9)
        for u in (-1,1):
            rod(s,"tin",radial(a,1.026,74.152,u*.036),radial(a,.332,74.311,u*.036),.009,8)
        x,y=polar(1.147,a)
        drum(s,"ash",.031,74.077,74.149,8,(x,y,0))
    drum(s,"tin",.201,75.973,76.038,64,bevel=.011)
    pipe(s,"pewter",[(0,0,74.291),(.028,.006,74.147),(.059,.082,74.063),(.207,.09,74.069)],.014,10)
    for i in range(8):
        cage=window if i<2 else s
        n=len(cage["v"])
        for j in range(21):
            quad(cage,"iron",0,74.088+j*.104,1.502,1.196,.007,.007)
        for j in range(-6,7):
            quad(cage,"iron",j*.092,75.128,1.507,.007,2.09,.007)
        spin_at(cage,n,pi*i/4)
    quad(s,"pale",0,72.856,.933,.571,1.292,.08,.03)
    for z in (72.357,73.292):quad(s,"ash",.251,z,.997,.156,.051,.085,.009)
    pipe(s,"pewter",[(-.202,-.986,73.1),(-.202,-1.069,73.1),
                     (-.202,-1.069,72.808),(-.202,-.986,72.808)],.017)
    finish(s,"ayrton-light",root)
    finish(window,"lantern-pane",root,display_layer="lantern-glass")

# Assembly: orb_cross
def orb_cross(root):
    s=skin()
    square_lip(s,"iron",[(.056,91.326),(.217,91.326),(.303,91.629),(.335,91.736),
                          (.449,91.849),(.483,92.055),(.456,92.103),(.056,92.103)])
    for j in range(4):
        n=len(s["v"])
        quad(s,"leaf",0,91.791,.331,.782,.13,.073,.024)
        for i in range(-2,3):
            rose(s,i*.174,.464,91.947,.064,"leaf","gilt",5)
            bud(s,i*.181,.434,92.052,.039,.178)
        rod(s,"or",(-.401,-.428,92.09),(.401,-.428,92.09),.019,10)
        spin_at(s,n,j*pi/2)
    drum(s,"gilt",.095,91.642,93.659,20)
    drum(s,"leaf",.047,93.581,96.051,16)
    for j in range(4):
        n=len(s["v"])
        for z,r,w in ((92.819,.804,.664),(93.457,.523,.489)):
            tube(s,"gilt",curve([(0,0,z),(.192,0,z+.253),(.367,0,z+.289),
                 (r,0,z+.218),(r+.053,0,z+.055)],6),.031,9)
            collar(s,"leaf",r+.053,0,z+.042,.067,.133,10)
            oval(s,"leaf",(r+.053,0,z-.046),(.109,.109,.123),20,11)
            ring(s,"or",.107,z-.046,.013,24,7,(r+.053,0,0))
            if w>.5:
                tube(s,"or",curve([(.019,.0,z+.033),(.197,.0,z+.124),
                        (.313,.0,z+.029),(.247,.0,z-.069)],5),.026,9)
        path=curve([(.05,0,93.172),(.097,0,93.84),(.165,0,94.076),
                    (.318,0,94.219),(.437,0,94.241)],4)
        tube(s,"leaf",path,.037,10)
        bud(s,.437,0,94.175,.088,.331)
        spin_at(s,n,j*pi/2)
    for h in (92.171,92.467,92.855,93.363,93.755,94.095,94.576,94.978,95.621):
        collar(s,"leaf",0,0,h,.142 if h<94.17 else .084,.111,16)
    oval(s,"leaf",(0,0,95.276),(.232,.232,.254),40,20)
    ring(s,"or",.228,95.276,.023,40,9)
    for j in range(8):
        p=[radial(j*pi/4,.242*sin(t),95.276-.256*cos(t)) for t in circle(.01,pi-.01,22)]
        tube(s,"or",p,.013,8)
    # The top of the cross, not an invisible datum object, closes at 96.30 m.
    drum(s,"or",.034,95.539,96.267,16)
    for j in range(4):
        a=j*pi/2
        rod(s,"or",(0,0,95.958),radial(a,.197,95.958),.023,10)
        oval(s,"leaf",radial(a,.197,95.958),(.038,.038,.047),12,7)
    oval(s,"or",(0,0,96.258),(.039,.039,.042),16,8)
    finish(s,"orb-and-cross",root,display_layer="cap")

# Assembly: spiral_stair
def spiral_stair(root):
    # Landings and clearances of the study. The counts, not the layout,
    # come from Parliament (281, 334, 399).
    x,y=-3.22,-3.22
    hole=(-4.512,-4.512,-1.928,-1.928)
    well=(-1.734,-.799,1.734,.904)
    floors=skin()
    cuts=[0,47,81,114,150,182,211,261]
    zs=[.862+(47.57-.862)*j/261 for j in cuts]
    stages=[]
    for i,z in enumerate(zs[1:]):
        n=cuts[i+1]-cuts[i]
        stages.append((zs[i],z,n,n/max(1,round(n/17))))
        deck(floors,"tile" if i==len(cuts)-2 else "hopton",4.989,z,(hole,well),.157)
        for f in (-1,1):
            quad(floors,"cast",0,z-.178,.881*f,3.615,.146,.069)
            quad(floors,"bridge",0,z-.213,.881*f,3.742,.037,.138)
    stair_enclosure(root,zs,cuts)
    # Three separate falls pass through all the intermediate landings.
    for f in (-1,1):
        quad(floors,"clay",0,23.607,1.016*f,3.925,46.222,.205)
        quad(floors,"clay",1.83*f,23.607,0,.174,46.222,2.174)
    for z in zs:
        for u in (-1.736,1.736):
            quad(floors,"iron",u,z+.026,0,.047,.069,1.966)
    finish(floors,"stair-landings",root,display_layer="floors")
    stages.append((47.57,50.963,20,20))
    spiral(root,"to-the-dials",(x,y),.327,1.267,stages,pi*.39)
    spiral(root,"to-the-bells",(x,y),.144,.997,[(50.963,60.047,53,53/3)],pi*.39)
    spiral(root,"roof-stair-foot",(3.452,-3.452),.086,.778,[(60.047,64.311,23,15)],
           pi*.753,"bridge","ash",True)
    spiral(root,"roof-stair-head",(1.918,-1.918),.071,.652,[(64.311,72.13,42,14)],
           -pi*.296,"flange","ash",True)
    s=skin()
    for a,b,lo,hi in ((3.452,-3.452,60.047,64.311),(1.918,-1.918,64.311,72.13)):
        drum(s,"iron",.114,lo,hi+.117,14,(a,b,0))
        for j in range(5):collar(s,"ash",a,b,lo+j*(hi-lo)/4,.148,.068)
    drum(s,"gate",.149,50.963,60.116,14,(x,y,0))
    finish(s,"stair-newels",root)

# Assembly: decks
def decks(root):
    s=skin()
    deck(s,"hopton",6.139,50.963,((-4.51,-4.51,-1.93,-1.93),),.228)
    for j in range(4):
        start=len(s["v"])
        for i in range(-5,6):
            quad(s,"riser",i*.727,50.981,5.019,.719,.037,1.778,.007)
        spin_at(s,start,j*pi*.5)
    finish(s,"dial-gallery",root,display_layer="dial-floor")
    s=skin()
    deck(s,"hopton",5.939,60.047,((-4.259,-4.259,-2.181,-2.181),),.239)
    for i in range(4):
        n=len(s["v"])
        quad(s,"hopton",0,60.018,5.964,12.486,.198,.817,.02)
        for x in (-3.97,-1.991,0,1.991,3.97):
            quad(s,"pennant",x,60.122,5.966,1.975,.019,.751)
        for f in (-1,1):
            quad(s,"clipsham",f*5.274,59.669,5.214,2.09,.608,1.921,.04)
        spin_at(s,n,pi*i/2)
    finish(s,"bell-deck",root,display_layer="bell-floor")
    s=skin()
    deck(s,"ash",5.197,64.311,((2.633,-4.271,4.271,-2.633),),.117)
    for j in range(14):
        y=(j-6.5)*.686
        x=2.364 if -4.33<y<-2.609 else 4.591
        rect(s,"iron",-4.61,y-.079,64.052,x,y+.079,64.196)
    finish(s,"roof-deck",root,display_layer="roof-floor")

# Assembly: westminster_chimes
def westminster_chimes(root):
    # The arrangement of quarter bells and their stages are inferred.
    # Separate meshes allow physical extents to be checked independent
    # of the steel frames and heads.
    bells=[("big-ben",2.7,0,0,60.89,0),("g-sharp",1.1,-2.999,.741,62.047,pi/2),
           ("f-sharp",1.2,-.556,-3.014,61.951,0),("quarter-e",1.4,.116,3.016,61.86,pi),
           ("quarter-b",1.8,3.037,.331,61.535,pi/2)]
    for i,(key,d,x,y,z,a) in enumerate(bells):
        layer="bell-"+str(i)
        r=d/2.7
        p=node(key+"-hang",root,(x,y,z),a,display_layer=layer)
        s=skin()
        great_bell(s,r,not i)
        finish(s,key,p,diameter=d)
        s=skin()
        mallet(s,r)
        finish(s,key+"-hammer",p)
        s=skin()
        h=63.846-z
        cap=2.165*r
        # Hanger from the pair of deep girders, with fork bearings
        # descending outside the crown and counterweight.
        drum(s,"shackle",.169*r,cap,h,32)
        collar(s,"pewter",0,0,cap+.03*r,.227*r,.094*r,16)
        collar(s,"cap",0,0,h-.114*r,.314*r,.143*r,12)
        for v in (-1,1):
            y1=.449*r*v
            box(s,"ash",(.211*r,y1,.5*(h+2.233*r)),(.128*r,.088*r,h-2.193*r),bevel=.012)
            box(s,"iron",(.052*r,y1,h-.089),(.829*r,.254*r,.081),bevel=.012)
            rod(s,"rust",(.211*r,.483*r*v,2.237*r),(.211*r,.519*r*v,2.237*r),.077*r,8)
            for u in (-.214,.331):
                collar(s,"cap",u*r,y1,h-.145,.036,.047,6)
        for u in (1.32,2.09):
            if 2.784*r<h:rod(s,"ash",(u*r,0,2.771*r),(u*r,0,h),.021*r,10)
        box(s,"bridge",(1.683*r,0,h),(.971*r,.15,.09),bevel=.013)
        box(s,"iron",(.932*r,0,h+.055),(2.688*r,.138,.091))
        rod(s,"hoist",(-1.718*r,0,-.452*r),(-1.718*r,0,60.009-z),.008,10)
        collar(s,"cast",-1.718*r,0,60.189-z,.052,.303,15)
        collar(s,"shackle",-1.718*r,0,60.326-z,.071,.049,15)
        finish(s,key+"-shoe",p)

# Assembly: bridgework
def bridgework(root):
    s=skin()
    for v in (-3.034,-.459,.459,3.034):
        for f in (-1,1):
            x=.141*f
            quad(s,"pewter",x,63.832,v,9.032,.031,.256)
            quad(s,"ash",x,64.036,v,9.041,.029,.259)
        quad(s,"bridge",0,63.929,v,9.327,.211,.065)
        for j in range(-26,27):
            for z in (63.982,63.875):
                rod(s,"stock",(j*.164,v-.051,z),(j*.164,v+.051,z),.021,8)
    for f in (-1,1):
        for x in (3.034*f,.46*f):
            quad(s,"bridge",x,63.909,0,.066,.226,9.23)
            for z in (63.803,64.025):
                quad(s,"ash",x,z,0,.217,.033,9.355)
        for x in (.741,-.741):
            beam(s,"ash",(x,4.416*f,63.762),(x+1.216,3.03*f,63.763),.112,.113)
        for j in range(2):
            n=len(s["v"])
            r=3.998
            u=f*r
            for k in (-.115,.115):quad(s,"iron",u+k,61.971,4.132,.029,3.882,.242)
            quad(s,"bridge",u,61.971,4.132,.249,3.882,.065)
            quad(s,"pewter",u,60.164,4.132,.394,.238,.496,.024)
            # Braced corners, two curved flanges with a field of rivets.
            p=curve([(u,61.482),(u*.93,62.213),(u*.797,62.863),
                     (u*.566,63.395),(u*.232,63.823)],8)
            q=[(x+.36*f,h+.31) for x,h in p]
            relief(s,"iron",q,p,4.094,4.159)
            for arr in (q,p):
                for a,b in zip(arr,arr[1:]):beam(s,"ash",(a[0],-4.1,a[1]),(b[0],-4.1,b[1]),.174,.036)
            for x,h in p:
                for t in (.163,.827):
                    rod(s,"ash",(x+.36*f*t,-4.071,h+.31*t),(x+.36*f*t,-4.183,h+.31*t),.024,8)
            spin_at(s,n,pi*j)
    finish(s,"bridge-girders",root,display_layer="bell-bridge")

# Assembly: bell_dais
def bell_dais(root):
    s=skin()
    for j in range(-10,11):
        t=.184*j
        quad(s,("greywood","oakstage","greywood","greywood","oakstage")[j%5],0,60.557,t,3.979,.091,.148,.014)
        for x in (-1.892,-.63,.63,1.892):
            drum(s,"pewter",.0145,60.602,60.61,8,(x,-t,0))
    for f in (-1,1):
        quad(s,"iron",0,60.402,1.929*f,4.204,.184,.1)
        for t in (.63,1.965):
            quad(s,"bridge",t*f,60.401,0,.04,.198,3.864)
            for z in (60.311,60.493):quad(s,"iron",t*f,z,0,.164,.038,3.979)
            for u in (-1.78,1.78):
                quad(s,"ash",t*f,60.196,u,.102,.301,.131)
    for f in (-1,1):
        x=2.638*f
        for i in range(4):
            z=60.148+i*.131
            quad(s,"ash",x,z,1.024+i*.273,.944,.113,.284,.012)
            for j in range(-2,3):
                quad(s,"pewter",x,z+.057,1.024+i*.273+j*.049,.884,.004,.017)
        for u in (2.16*f,3.111*f):
            vpath(s,"pewter",[(u,60.091),(u,61.129)],.961,.029)
            pipe(s,"cap",[(u,-.961,61.114),(u,-2.01,61.569),(u,-2.365,61.569),(u,-2.365,60.074)],.028)
        rect(s,"iron",x-.468,-2.711,60.408,x+.469,-2.014,60.53)
        beam(s,"bridge",(x,-2.671,60.435),(f*1.871,-1.716,60.371),.114,.145)
    finish(s,"oak-belfry-stage",root,display_layer="bell-stage")
    s=skin()
    for i in range(4):
        base=len(s["v"])
        for u in range(5):
            x=(u-2)*.999
            rod(s,"pewter",(x,-1.998,60.384),(x,-1.998,61.816),.022,10)
            for h in (60.477,61.572):collar(s,"cap",x,-1.998,h,.032,.089,10)
        rod(s,"cap",(-1.996,-1.998,61.816),(1.997,-1.998,61.816),.027,12)
        for j in range(4):
            a=(j-2)*.999+.035
            b=(j-1)*.999-.035
            for p in (a,b):rod(s,"cap",(p,-1.998,60.631),(p,-1.998,61.656),.011,9)
            for h in (60.631,61.656):rod(s,"cap",(a,-1.998,h),(b,-1.998,h),.011,9)
            for c in range(-6,18):
                for f in (-1,1):
                    u=max(0,(c*.094-1.025)/.568)
                    v=min(b-a,c*.094/.568)
                    if v-.001>u:
                        def knot(t):
                            return (a+t,-1.998,60.631+(c*.094-.568*t if f==1 else 1.025-c*.094+.568*t))
                        rod(s,"cap",knot(u),knot(v),.0021,4)
            for f in (-1,1):
                box(s,"ash",(b-.036,-2.003,61.309+.219*f),(.084,.032,.094),bevel=.009)
        spin_at(s,base,i*pi/2)
    finish(s,"stainless-net",root,display_layer="bell-net")
    s=skin()
    for f in (-1,1):
        x=f*1.808
        y=f*1.981
        pipe(s,"cast",[(x,y,60.352),(x,y,62.78),(x*.837,y*.826,62.79)],.022,12)
        rod(s,"gate",(x*.674,y*.646,62.636),(x*.903,y*.88,62.882),.037,18)
        oval(s,"black",(x*.671,y*.644,62.634),(.086,.082,.096),14,11)
        pipe(s,"black",[(x+.032,y,60.34),(x+.032,y,62.708),(x*.891,y*.867,62.88)],.008,7)
    finish(s,"broadcast-pair",root,display_layer="bell-net")

# Assembly: dent_frame
def dent_frame(root):
    p=dialwork(root)
    s=skin()
    # Frame outside dimensions 4.70 x 1.40. Raised legend on
    # the front rail and a separate plaque below the bed.
    for f in (-1,1):
        d=.627*f
        girder(s,-2.35,2.35,d,.056,.112,.146)
        girder(s,-2.35,2.35,d,.448,.059,.146)
        for u in (-2.298,-.769,.764,2.298):
            quad(s,"iron",u,.248,d,.083,.43,.106,.005)
            for x in (-.029,.029):
                quad(s,"iron",u+x,.242,d,.012,.41,.137)
        for x in (-2.31,-1.724,-.768,.768,1.724,2.31):
            for z in (.046,.446):
                rod(s,"pewter",(x,-d-.071,z),(x,-d+.071,z),.014,6)
        for a in (-1,1):
            barline(s,[(.768*a,.135),(1.25*a,.449),(1.74*a,.135)],d,.05,.056,"iron",False)
            n=(1.789*a,-d,.443)
            beam(s,"iron",n,(2.305*a,-d,.081),.049,.051)
        for x in (-2.298,-.769,.764,2.298):quad(s,"iron",x,.422,d,.104,.1,.144,.003)
    for u in (-2.298,-.769,.764,2.298):
        for z in (.056,.435):
            box(s,"iron",(u,0,z),(.083,1.376,.074),bevel=.007)
    finish(s,"great-clock-bed",p)
    s=skin()
    quad(s,"bridge",0,.059,.677,4.646,.064,.021)
    cast_label(s,"THIS CLOCK WAS MADE IN THE YEAR OF OUR LORD 1854 BY FREDERICK DENT OF THE STRAND AND THE ROYAL EXCHANGE CLOCKMAKER TO THE QUEEN FROM THE DESIGNS OF EDMUND BECKETT DENISON",0,.059,.69,4.493,.03)
    oval(s,"iron",(0,-.677,-.056),(.219,.016,.078),32,8)
    cast_label(s,"FIXED HERE",0,-.028,.694,.257,.028)
    cast_label(s,"1859",0,-.079,.696,.145,.039)
    for u in (-.176,.176):pin(s,u,-.054,.689,.009,"brass")
    girder(s,-2.192,2.192,.554,-.024,.099,.166)
    girder(s,-2.192,2.192,-.554,-.024,.099,.166)
    for f in (-1,1):
        x=1.948*f
        quad(s,"hopton",x,-.406,0,.443,.668,1.693,.012)
        for z in (-.701,-.107):
            quad(s,"wall",x,z,0,.486,.06,1.76,.009)
            for n in (-1,1):
                quad(s,"bridge",x+.061*n,-.066,.642,.123,.052,.369,.008)
        for v in (-.604,.604):
            quad(s,"spanner",x,-.535,v,.511,.061,.044)
            for j in (-1,1):pin(s,x+j*.176,-.535,v+.021,.017)
            quad(s,"spanner",0,-.676,v,3.47,.13,.142,.006)
            for j in range(-5,6):
                pin(s,.301*j,-.676,v+.074,.017,"nut")
    for i in range(24):
        x=(i-11.5)*.194
        for f in (-1,1):
            quad(s,"walnut" if i%5 else "riser",x,-.737,1.641*f,.19,.032,1.445,.006)
    finish(s,"clockmakers-legend",p)

# Assembly: gear_trains
def gear_trains(root):
    p=dialwork(root)
    # Three large winding barrels. Hubs and annuli are split at
    # sharp shoulders so normal interpolation cannot round off the teeth.
    for i,x in enumerate((-1.291,0,1.275)):
        s=skin()
        z=.513
        radius=(.244,.139,.239)[i]
        r=(.483,.313,.479)[i]
        rod(s,"pewter",(x,-.803,z),(x,.742,z),.038,20)
        n=len(s["v"])
        drum(s,"wheel",radius,-.423,.421,72,(x,z,0),.021)
        for j in range(65):
            h=-.379+j*.01184
            ring(s,"pewter",radius+.004,h,.0067,56,5,(x,z,0))
        for f in (-1,1):
            drum(s,"wheel",radius+.037,.415*f-.018,.415*f+.018,72,(x,z,0),.009)
            for j in range(8):
                a=j*pi/4
                drum(s,"stock",.014,.415*f-.031,.415*f+.031,6,(x+.863*radius*cos(a),z+.863*radius*sin(a),0))
            drum(s,"wheel",.076,.626*f-.064,.626*f+.059,32,(x,z,0),.01)
        stand(s,n)
        for d in (-.58,.584):quad(s,"iron",x,.461,d,.286,.062,.195,.009)
        for j,(d,t) in enumerate(((.512,(144,120,180)[i]),(-.519,(140,120,150)[i]))):
            trainwheel(s,x,z,d,r,t,5 if i==1 else 6,phase=.21+.259*j)
        if i!=1:
            f=i-1
            outer=x+f*(.63 if not i else .614)
            rod(s,"shackle",(outer,.709,z),(outer,-.683,z),.024,16)
            trainwheel(s,outer,z,.576,.435 if not i else .397,160 if not i else 100,4,
                       depth=.032,phase=.202)
            trainwheel(s,outer,z,.493,.127 if not i else .118,34,5,"rack","brass",.044)
            trainwheel(s,outer,z,-.383,.197,72,5,phase=-.166)
            n=len(s["v"])
            motionwheel=10 if not i else 16
            points=[]
            for j in range(motionwheel):
                a=j*tau/motionwheel
                for offset,t in ((.002,.433),(.12,.409),(.32,.35),(.48,.336),(.99,.338)):
                    points.append(polar(t,a+tau*offset/motionwheel))
            for k,pt in enumerate(points):
                nxt=points[(k+1)%len(points)]
                panel(s,"wheel",[pt,nxt,polar(.26,atan2(nxt[1],nxt[0])),
                      polar(.26,atan2(pt[1],pt[0]))],-.483,-.453)
            for j in range(5):
                box(s,"wheel",(*polar(.169,j*tau/5),-.467),(.255,.045,.027),j*tau/5)
            s["v"][n:]=[(x+u,-b,z+v) for u,v,b in s["v"][n:]]
            trainwheel(s,.831*f,.251,.358,.205,80,5,"wheel","pewter",.039)
            trainwheel(s,.831*f,.251,.72,.122,80,4,"rack","brass",.039)
            trainwheel(s,.831*f,.519,.73,.128,34,4,depth=.027)
            rod(s,"cap",(.831*f,-.798,.251),(.831*f,.527,.251),.027,14)
            rod(s,"shackle",(.831*f,-.749,.519),(.831*f,.594,.519),.033,14)
            # Front stepped release cam with a sequence of stops.
            n=len(s["v"])
            for j in range(12):
                a=j*pi/6
                arc=(a+.012,a+pi/6-.012)
                annulus(s,"wheel",.144,.198+.004*j,.751,.792,6,arc)
                drum(s,"rack",.007,.789,.801,8,radial(a+.093,.169,0))
            for j in range(5):
                box(s,"wheel",(*polar(.102,j*tau/5),.761),(.147,.027,.022),j*tau/5)
            camx,camz=(1.257,.518) if i else (-1.224,.425)
            s["v"][n:]=[(camx+u,-b,camz+v) for u,v,b in s["v"][n:]]
            rod(s,"wheel",(camx,-.817,camz),(camx,-.704,camz),.057,20)
            pin(s,camx,camz,.814,.034,"rack")
        else:
            for f in (-1,1):
                rod(s,"cap",(f*.416,.54,.337),(f*.416,-.743,.337),.021,14)
                trainwheel(s,f*.416,.337,.509,.118,51,5,"brass","rack",.029)
            trainwheel(s,0,.513,.378,.146,72,5)
            trainwheel(s,0,.513,-.333,.196,68,5)
        finish(s,("strike-train","going-train","chiming-train")[i],p)

# Assembly: escapement
def escapement(root):
    p=dialwork(root)
    s=skin()
    for f in (-1,1):
        # Release levers. Front and back rows are offset in depth.
        barline(s,[(2.263*f,.562),(1.519*f,.562),(1.267*f,.533),
                   (.858*f,.501),(.326*f,.48)],.823,.039,.043)
        barline(s,[(.896*f,-.033),(.84*f,.414),(.84*f,.55),(.916*f,.691)],.866,.046,.041)
        barline(s,[(2.195*f,.246),(1.884*f,.517),(1.809*f,.23)],.74,.032,.029)
        barline(s,[(1.292*f,.544),(1.56*f,.607),(1.549*f,.731)],.868,.035,.039)
        for x in (1.391,1.083,1.913):
            quad(s,"bridge",x*f,.449,.64,.144,.088,.107,.009)
            pin(s,f*x,.443,.685,.018)
        rod(s,"nut",(1.555*f,-.87,.695),(1.555*f,-.87,1.319),.011,10)
        collar(s,"pewter",1.555*f,-.87,1.182,.026,.139,10)
        rod(s,"pewter",(1.555*f,-.87,1.256),(1.555*f,-.87,2.437),.008,9)
    # Principal and secondary brass scales.
    for f in (-1,1):
        n=len(s["v"])
        annulus(s,"rack",.083,.131,.776,.796,68)
        annulus(s,"brass",.121,.136,.784,.799,68)
        for j in range(48):
            a=tau*j/48
            box(s,"cast",(*polar(.109,a),.797),(.026 if not j%4 else .012,.003,.0026),a)
        for j in range(4):
            a=j*pi/2+.33
            box(s,"wheel",(*polar(.062,a),.781),(.078,.021,.008),a)
        barline_xy=[(-.011,-.076),(.011,-.076),(.008,.084),(0,.124),(-.008,.084)]
        panel(s,"web",[local(q,f*.931) for q in barline_xy],.804,.813)
        drum(s,"pewter",.037,.764,.827,22,bevel=.006)
        drum(s,"nut",.019,.827,.848,8,bevel=.003)
        s["v"][n:]=[(x+(.011 if f>0 else -.462),-b,.293+v) for x,v,b in s["v"][n:]]
    barline(s,[(-.462,.293),(.014,.49),(.273,.487)],.852,.031,.027)
    # Two three-arm gravity wheels and their offset stop pins.
    x=-.54
    z=.542
    quad(s,"iron",x,.383,0,.096,.693,.102,.011)
    rod(s,"brass",(x,-.323,z),(x,.63,z),.017,14)
    for j in range(2):
        d=.258-j*.112
        for k in range(3):
            a=k*tau/3+j*pi/3
            arm=[(x+dx,z+dz) for dx,dz in (local(q,a) for q in
                    ((.011,-.019),(.176,-.008),(.192,.011),(.178,.025),(.137,.008),(.011,.024)))]
            facade(s,"rack",arm,d-.008,d+.008)
            pin(s,x+.18*cos(a),z+.18*sin(a),d,.009)
        trainwheel(s,x,z,d-.033,.059,18,4,depth=.023)
    for f in (-1,1):
        barline(s,[(x-.155*f,.378),(x-.201*f,.628),(x-.094*f,.871),
                   (x-.056*f,1.037)],.016*f,.029,.021,"brass")
        quad(s,"rack",x-.129*f,.446,.084*f,.126,.024,.125,.002)
        beam(s,"iron",(x+f*.262,.456,.429),(x+f*.041,.456,1.019),.048,.056)
    quad(s,"bridge",x,1.024,-.45,.197,.091,.333,.012)
    quad(s,"stock",x,1.048,-.617,.254,.103,.077,.008)
    for f in (-1,1):pin(s,x+.067*f,1.033,-.536,.021)
    finish(s,"escapement-and-detents",p)

# Assembly: clock_weights
def clock_weights(root):
    p=dialwork(root)
    # Total pendulum drop 4.4 m. The bob is shown with external
    # nested bands, with a narrow adjusting tray on the rod.
    x,y=-.54,.414
    s=skin()
    drum(s,"pewter",.043,-3.031,1.012,28,(x,y,0))
    quad(s,"ash",x,.863,-y,.103,.289,.055,.005)
    collar(s,"shackle",x,y,.726,.069,.093,20)
    for j in range(7):
        lo=-3.276+.11*j
        drum(s,"cap" if j%2 else "ash",.156-j*.002,lo,lo+.109,28,(x,y,0),.005)
        ring(s,"shackle",.147-j*.002,lo,.012,28,6,(x,y,0))
    collar(s,"rust",x,y,-3.289,.144,.049,24)
    drum(s,"nut",.085,-3.388,-3.302,12,(x,y,0),.01)
    collar(s,"rack",x,y,-2.484,.091,.081,20)
    collar(s,"brass",x,y,-.569,.067,.084,24)
    drum(s,"brass",.058,-.54,-.527,28,(x,y,0),.001)
    drum(s,"brass",.139,-.571,-.557,36,(x,y,0),.003)
    for j,num in enumerate((2,4,1,2,3)):
        for m in range(num):
            h=-.556+.0022*m
            a=j*tau/11-2.82
            drum(s,"nut",.01537,h,h+.0021,22,(x+.11*cos(a),y+.11*sin(a),0),.0003)
    finish(s,"pendulum",p)
    s=skin()
    for i,x in enumerate((-1.253,.019,1.271)):
        z=-.378 if i==1 else -.431
        r=.298 if i==1 else .376
        d=.121
        bottom=(-17.96,-21.264,-25.313)[i]
        n=len(s["v"])
        annulus(s,"spanner",r-.033,r,-.047,.054,64)
        for j in range(3):
            beam(s,"spanner",(0,0,0),(*polar(r-.024,j*tau/3-pi*.5),0),.063,.044)
        ring(s,"pewter",r,.063,.015,72,7)
        ring(s,"pewter",r,-.053,.015,72,7)
        ring(s,"hoist",r+.008,.009,.013,72,7,arc=(pi/2,3*pi/2))
        drum(s,"nut",.055,-.088,.094,20)
        s["v"][n:]=[(u+x,-d-w,z+v) for u,v,w in s["v"][n:]]
        rod(s,"shackle",(x,.604,z),(x,-.698,z),.0345,14)
        pin(s,x,z,.678,.063)
        for f in (-1,1):
            rod(s,"iron",(x,.542*f,z),(x+.098,.542*f,-.102),.037,14)
            u=x+f*(r+.008)
            rod(s,"hoist",(u,-d-.009,z),(u,-d-.009,bottom+.617),.013,8)
            beam(s,"shackle",(u,-d-.009,bottom+.615),(x,-d-.009,bottom+.211),.049,.043)
        for j in range(5):
            h=bottom-.929+j*.231
            radius=.15 if i==1 else .224
            drum(s,"iron",radius,h,h+.231,18,(x,-d-.01,0),.012)
            ring(s,"ash",radius-.002,h+.069,.011,18,6,(x,-d-.01,0))
        collar(s,"cast",x,-d-.01,bottom+.207,.15,.066,18)
    finish(s,"pulleys-and-falls",p,display_layer="falling-weights")

# Assembly: motion_work
def motion_work(root):
    p=dialwork(root)
    s=skin()
    for f in (-1,1):
        n=len(s["v"])
        girder(s,-.579,4.71,.747*f,1.491,.233,.196,"bridge",24)
        spin_at(s,n,pi/2)
        for j in range(-3,1):
            quad(s,"bridge",.743*f,1.511,j*1.31,.236,.263,.014)
            pin(s,.743*f,1.459,j*1.31+.008,.024)
        barline(s,[(.694*f,1.331),(.586*f,1.487),(.451*f,1.592),(.038*f,1.61)],
                .103,.056,.081,"bridge")
        pin(s,.654*f,1.533,.139,.033)
        girder(s,-.783,.783,.231*f,1.661,.097,.089,"shackle",6)
        quad(s,"iron",.047,1.783,f*.249,.163,.267,.091,.017)
    rod(s,"cap",(-4.66,.855,1.896),(4.66,.855,1.896),.022,10)
    for n in range(3):
        d=.3+n*.157
        trainwheel(s,.061,1.932,-d,.196-.026*n,56,5,depth=.037)
    rod(s,"iron",(.061,4.62,1.932),(.061,-4.612,1.932),.034,12)
    for f in (-1,1):
        collar(s,"ash",0,0,2.18+.033*f,.143,.046,14)
        quad(s,"bridge",0,2.155,f*.084,.163,.142,.069,.011)
    rod(s,"pewter",(0,0,1.851),(0,0,6.737),.039,20)
    for h in (2.257,2.594,4.416,5.093,6.441):collar(s,"shackle",0,0,h,.069,.163,10)
    # Sloping dial rod and the pair of crown gears.
    p1,p2=(.516,-.308,.496),(.049,.336,1.983)
    rod(s,"wheel",p1,p2,.028,16)
    for t,r,tooth in ((.161,.254,92),(.895,.203,77)):
        a=Vector(p1).lerp(Vector(p2),t)
        st=len(s["v"])
        trainwheel(s,0,0,0,r,tooth,5,"wheel","pewter",.029)
        h=(Vector(p2)-Vector(p1)).to_track_quat("Y","Z")
        s["v"][st:]=[tuple(a+h@Vector(u)) for u in s["v"][st:]]
    for h,r in ((2.053,.219),(6.691,.38)):
        n=len(s["v"])
        trainwheel(s,0,0,0,r,96,6,"wheel","rack",.051)
        s["v"][n:]=[(u,v,h-w) for u,w,v in s["v"][n:]]
    finish(s,"crown-gears-and-arbour",p)
    s=skin()
    # Four arbors from the central bevel to the hand shafts.
    rod(s,"iron",(0,-6.47,55),(0,-.073,55),.055,24)
    for d,r in ((.389,.091),(1.13,.079),(2.716,.086),(4.402,.123),
                (4.817,.124),(5.79,.119),(6.297,.179)):
        rod(s,"shackle" if d<3 else "raw",(0,-d-.092,55),(0,-d+.089,55),r,28)
        for f in (-1,1):rod(s,"hoist",(0,-d+f*.071,55),(0,-d+f*.049,55),r*1.1,28)
    trainwheel(s,0,55,.378,.244,50,6,"wheel","brass",.044)
    for x in (-.064,.064):
        quad(s,"iron",x,54.491,1.393,.029,1.003,.098,.003)
        pin(s,x,54.121,1.446,.026)
    quad(s,"iron",0,54.987,1.393,.236,.221,.171,.009)
    for x in (-.087,.087):pin(s,x,55.041,1.481,.024)
    girder(s,-1.454,1.453,1.416,53.999,.141,.118,"iron",16)
    quad(s,"iron",1.391,52.514,1.412,.154,3.081,.157,.012)
    quad(s,"cap",1.391,51.017,1.412,.341,.109,.346,.017)
    for f in (-1,1):
        beam(s,"shackle",(f*.79,-1.417,53.928),(f*1.395,-1.417,53.163),.079)
        pin(s,f*1.159,53.998,1.478,.023)
    quarters(s,"radial-transmission",root,display_layer="arbour")

# Assembly: clock_housing
def clock_housing(root):
    p=dialwork(root)
    s=skin()
    for f in (-1,1):
        wall=skin()
        quad(wall,"wall",0,.852,4.858*f,9.857,3.215,.171)
        quad(wall,"ash",0,-.657,4.747*f,9.614,.165,.057)
        finish(wall,"mechanism-end-wall",p,display_layer="plaster-west" if f<0 else "plaster-east")
        quad(s,"wall",4.859*f,.852,0,.17,3.217,9.534)
        quad(s,"ash",4.727*f,-.657,0,.061,.165,9.554)
        for j in range(-2,3):
            x=j*1.856
            quad(s,"dressed",4.71*f,1.65,x,.19,1.614,1.069)
            quad(s,"porcelain",4.579*f,1.68,x,.084,1.219,.866)
            for z in (1.097,1.674,2.269):quad(s,"sash",4.514*f,z,x,.031,.044,.901)
            for t in (-.408,0,.408):quad(s,"sash",4.523*f,1.695,x+t,.037,1.116,.047)
        # Weight and timekeeping rods terminate at a chain of wall blocks.
        for j in (-.14,0,.14):
            rod(s,"stock",(-4.737,1.796+j,1.694),(4.737,1.796+j,1.694),.009,8)
    finish(s,"movement-room",p,display_layer="plaster")
    s=skin()
    for x in (-2.161,.286,2.829):
        a=hood(x,1.225,1.053,.187)
        facade(s,"handle",[(x-.526,-.737)]+a+[(x+.526,-.737)],-4.804,-4.621)
        for i in range(-4,5):
            h=1.363-.01*i*i
            quad(s,"walnut",x+.107*i,(h-.732)/2,-4.598,.104,h+.732,.054,.004)
        for i in (-.336,.867):
            quad(s,"gate",x-.149,i,-4.567,.657,.037,.022)
            for z in (-.068,.068):
                beam(s,"gate",(x-.102,4.562,i),(x+.19,4.562,i+z),.031,.013)
        oval(s,"brass",(x+.343,4.516,.202),(.058,.053,.056))
        vpath(s,"anston",[(x-.526,-.734)]+a+[(x+.526,-.734)],-4.616,.065,8)
    for x in (-1.16,1.668):
        rod(s,"ash",(x,4.645,-.728),(x,4.645,1.661),.016,10)
        box(s,"bridge",(x,4.501,1.197),(.338,.187,.522),bevel=.03)
        facade(s,"lamp",[(x-.134,1.444),(x+.134,1.444),(x+.094,.973),(x-.094,.973)],-4.429,-4.395)
        for j in range(-3,4):
            rod(s,"gate",(x+j*.046,4.464,1.458),(x+j*.046,4.464,1.524),.008,7)
            oval(s,"brass",(x+j*.046,4.464,1.524),(.015,.013,.021),8,5)
    finish(s,"movement-doors",p,display_layer="plaster-west")
    s=skin()
    for j in range(-4,5):
        quad(s,"wall",0,2.386,j*1.064,9.547,.079,1.057,.008)
    finish(s,"movement-ceiling",p,display_layer="plaster")

# Assembly: winding
def winding(root):
    p=dialwork(root)
    s=skin()
    # Supplementary winding unit below, and bearing pads over the axles.
    for i,x in enumerate((-1.905,-1.291,-.831,0,.831,1.275,1.889)):
        f=.513
        width=.146 if i%2 else .097
        quad(s,"shackle",x,.478,.625,2*width,.063,.146,.006)
        quad(s,"rust",x,.501,.611,width,.127,.11,.019)
        rod(s,"wheel",(x,-.802,f),(x,-.663,f),.061,18)
        rod(s,"nut",(x,-.826,f),(x,-.794,f),.037,12)
        for a in (-1,1):pin(s,x+.79*width*a,.485,.698,.014)
        if i%2:
            shaft_shape=[(x-.146,.495),(x-.069,.515),(x-.054,.575),(x+.054,.575),
                         (x+.086,.513),(x+.139,.49)]
            facade(s,"wheel",shaft_shape,.621,.679)
    for f in (-1,1):
        u=.657*f
        quad(s,"spanner",u,-.632,.069,.104,.082,1.306,.006)
        quad(s,"ash",u,-.356,.512,.083,.567,.093,.008)
        quad(s,"bridge",.416*f,-.326,.789,.031,.613,.043,.006)
        pin(s,.416*f,-.016,.809,.012)
        quad(s,"spanner",.198*f,-.582,.871,.043,.27,.584,.006)
        quad(s,"iron",.198*f,-.421,.851,.077,.073,.728,.009)
        for j in range(8):
            pin(s,.18*f,-.418,.713+j*.065,.014)
    for j in range(2):
        rod(s,"stock",(-.306,-.89-j*.191,-.438),(.303,-.89-j*.191,-.438),.021,13)
    for i in range(5):
        n=len(s["v"])
        trainwheel(s,0,0,0,.149-.04*(i%2),52,5,"spanner" if not i%2 else "brass","pewter",.028)
        s["v"][n:]=[(w+(i-2)*.068,v-.906,-.436+u) for u,w,v in s["v"][n:]]
    for x in (-.21,.21):
        for a in (-1,1):
            barline(s,[(x,-.12),(x,-.266),(x+a*.064,-.337)],.876,.018,.029,"shackle")
        rod(s,"cast",(x,-.888,-.13),(x,-.522,-.13),.016,12)
    girder(s,-.231,.231,.984,-.284,.043,.114,"iron",8)
    for j in range(7):
        ring(s,"stock",.019,1.157+j*.024,.007,14,6,(.863,-.064,0))
    rod(s,"shackle",(.863,-.064,.583),(.863,-.064,1.424),.009,10)
    trainwheel(s,0,1.868,.251,.154,36,4,"wheel","ash",.039)
    trainwheel(s,.194,1.802,.234,.041,12,5,"rack","pewter",.026)
    for f in (-1,1):
        x=.191*f
        barline(s,[(x*1.43,1.705),(x*.614,1.956),(.064*f,2.146)],.038,.049,.063,"iron")
        beam(s,"iron",(x*1.43,-.073,1.724),(x*1.43,.752,1.724),.109,.139)
        pin(s,x*1.43,1.724,.082,.027)
    for v in (-1,1):
        x=v*2.304
        beam(s,"iron",(x,.583,.413),(x,-.597,.071),.048,.054)
        beam(s,"iron",(x,.583,.071),(x,-.597,.413),.048,.054)
        for z in (.086,.423):
            for sign in (-1,1):
                rod(s,"stock",(x,.549*sign,z),(x+.068*v,.549*sign,z),.024,7)
        rod(s,"pewter",(x,.61,.727),(x+.096*v,.61,.727),.033,12)
        barline(s,[(1.734*v,.123),(1.909*v,.491),(2.156*v,.545)],.801,.022,.029,"wheel")
        pin(s,1.879*v,.518,.866,.026)
        rod(s,"ash",(x,.602,.443),(x,.607,.728),.036,14)
        rod(s,"gate",(x,.605,.727),(1.311*v,.605,.727),.022,11)
        quad(s,"spanner",v*.179,-.427,1.181,.042,.384,.059,.006)
        quad(s,"bridge",v*.176,-.46,1.097,.091,.073,.246,.014)
        rod(s,"stock",(v*.163,-1.124,-.399),(v*.163,-1.124,-.597),.017,10)
        collar(s,"brass",v*.163,-1.124,-.598,.027,.087,12)
    for h in (-.57,-.411,-.234):
        girder(s,-.194,.194,1.173,h,.04,.068,"spanner",6)
    for d in (1.141,1.031,.99):
        trainwheel(s,0,-.401,d,.128,58,6,"iron","shackle",.033)
    pin(s,0,-.401,1.198,.029)
    # Suspended rod over the dial bevel and three slotted roller guides.
    for j in (-1,0,1):
        x=.162*j
        quad(s,"shackle",x,-.618,1.009,.025,.076,.545,.008)
        rod(s,"stock",(x,-1.219,-.606),(x,-1.219,-.671),.018,8)
        pin(s,x,-.601,1.208,.014)
    finish(s,"winding-jack-and-brackets",p)
    s=skin()
    for f in (-1,1):
        x=f*2.66
        rod(s,"pewter",(x,-1.384,.037),(x,1.351,.037),.02,16)
        for u in (1.358,-.64,.628,-1.402):
            rod(s,"shackle",(x,u,-.746),(x,u,.048),.021,14)
            collar(s,"stock",x,u,.031,.037,.065,14)
            collar(s,"stock",x,u,-.701,.059,.067,14)
            drum(s,"stock",.074,-.746,-.719,14,(x,u,0))
        for t in (.47,1.7):
            rod(s,"shackle",(f*t,-1.391,-.746),(f*t,-1.391,.046),.022,14)
            collar(s,"stock",f*t,-1.391,.029,.037,.082,14)
        rod(s,"pewter",(x,-1.391,.037),(f*.47,-1.391,.037),.019,16)
    finish(s,"movement-guard",p,display_layer="inspection-rail")

# Assembly: illumination
def illumination(root):
    # Four equal banks of 57. The total is published by the
    # manufacturer. Ring radii and switching order are inferred.
    s=skin()
    count=0
    for i,(r,qty,angle) in enumerate(((.886,7,.731),(1.926,18,.224),(3.089,32,.044))):
        for j in range(qty):
            count+=1
            a=tau*j/qty+angle
            x,z=polar(r,a)
            k="greenlight" if j%2 else "frost"
            # White casing, triplet of screws and diffuser.
            turn(s,"lampcase",[(.211,.002),(.242,.011),(.253,.019),(.253,.061),(.246,.071)],
                 28,(x,z,0))
            turn(s,k,[(.239,.058),(.26,.081),(.257,.098),(.217,.144),
                      (.168,.172),(.096,.197),(.047,.203),(0,.204)],28,(x,z,0))
            for m in range(3):
                h=a+m*tau/3
                rod(s,"tin",(x+.235*cos(h),z+.235*sin(h),.04),
                    (x+.26*cos(h),z+.26*sin(h),.04),.012,6)
            # Insulated leads pass through independent grommets.
            t=a+tau/qty
            q=0.252/r
            arc=[polar(r,b) for b in circle(a+q,t-q,7)]
            wire(s,"linen",arc,.028,.0091,6)
            for side in (-1,1):
                u,v=polar(r,a+q*side)
                u2,v2=polar(r,a+q*1.108*side)
                rod(s,"lampcase",(u,v,.032),(u2,v2,.031),.021,8)
            if j%3==0 and i>0:
                n=len(s["v"])
                pipe(s,"pewter",[(-.093,0,0),(-.093,0,.15),(.093,0,.15),(.093,0,0)],.011,8)
                u,v=polar(r-.414,a)
                spin_at(s,n,a+pi/2,u,v)
    assert count==57
    for j in range(-3,4):
        y=j*.935
        wire(s,"lampcase",[(-3.633,y),(3.634,y)],-.023,.007,6)
    stand(s)
    quarters(s,"dial-led-array",root,(0,-4.439,55),display_layer="lightbank",luminaires=count)
    s=skin()
    box(s,"wall",(0,-4.362,55.301),(8.578,.145,8.681),bevel=.007)
    for f in (-1,1):
        x=f*3.958
        rod(s,"pewter",(x,-4.453,51.093),(x,-4.453,59.638),.022,12)
        for j in range(8):
            collar(s,"ash",x,-4.453,51.33+1.095*j,.032,.048)
        for z in (51.47,51.81):
            quad(s,"iron",x,z,4.481,.121,.168,.083,.009)
    quad(s,"iron",0,51.067,4.446,8.557,.149,.029)
    quarters(s,"lamp-gallery",root,display_layer="lightbank")
    s=skin()
    # Rolled steel brackets below the shaft through the clock.
    for k in (-.122,.122):
        p=curve([(0,53.694),(.044,54.203),(.232,54.581),(.604,54.794),
                 (1.08,54.843),(1.517,54.874)],4)
        for a,b in zip(p,p[1:]):
            beam(s,"raw",(k,-4.442-a[0],a[1]),(k,-4.442-b[0],b[1]),.034,.045)
        quad(s,"raw",k,54.851,5.223,.057,.056,1.614,.007)
        quad(s,"raw",k,54.312,4.466,.054,1.248,.054,.004)
    quad(s,"iron",0,54.916,5.492,.294,.049,1.858,.012)
    for d in (4.619,5.776):
        rod(s,"shackle",(0,-d-.077,55),(0,-d+.079,55),.149,28)
        for x in (-.104,.104):quad(s,"iron",x,54.947,d,.021,.14,.137)
    quarters(s,"motion-brackets",root,display_layer="arbour")

# Assembly: dial_corridors
def dial_corridors(root):
    s=skin()
    for d,r,h in ((6.372,1.884,.031),(6.38,2.048,.027),(6.38,2.725,.028),
                  (6.379,2.948,.028),(6.372,3.319,.039),(6.323,3.5,.051)):
        annulus(s,"raw",r-h/2,r+h/2,d-DIAL,-.017,192)
    for i in range(6):
        a=i*tau/6+pi/12
        box(s,"raw",(*polar(2.69,a),-.083),(1.683,.05,.097),a)
        for r in (1.897,2.067,2.718,2.929,3.332):
            box(s,"pale",(*polar(r,a),-.124),(.144,.188,.027),a,bevel=.009)
            for f in (-1,1):
                x,z=local((r,.056*f),a)
                drum(s,"rust",.017,-.163,-.123,7,(x,z,0))
        for j in range(8):
            b=a+j*tau/48
            x,z=polar(3.467,b)
            drum(s,"raw",.061,-.184,-.044,12,(x,z,0))
            drum(s,"hoist",.023,-.214,-.177,7,(x,z,0))
    clockset(s,"cast-sections",root,sections=6)
    s=skin()
    for f in (-1,1):
        n=len(s["v"])
        d=4.048
        q=hood(0,53.342,1.029,.237)
        facade(s,"anston",[(-.919,53.342)]+q+[(.919,53.342),(.919,59.812),(-.919,59.812)],d-.109,d+.104)
        vpath(s,"dressed",[(-.515,50.999)]+q+[(.515,50.999)],d-.102,.059)
        for sign in (-1,1):
            quad(s,"anston",sign*.713,52.154,d,.398,2.399,.205)
            quad(s,"wall",sign*.713,51.428,d-.011,.397,.927,.232)
        spin_at(s,n,f*pi*.5,0,-5.185)
        x=f*5.059
        quad(s,"hopton",x,53.008,5.903,2.023,4.259,.227)
        quad(s,"anston",x,57.471,5.903,2.023,4.673,.227)
        quad(s,"wall",x,51.421,5.785,2.067,.956,.046)
    for x in (-3.781,3.781):
        quad(s,"linen",x,59.356,5.026,.066,.317,1.734)
    for j in range(-9,10):
        x=j*.467
        quad(s,"wall",x,59.712,5.06,.465,.214,1.671)
    quad(s,"riser",0,50.999,5.994,8.484,.016,.285)
    quarters(s,"gallery-doors",root,display_layer="lightbank")

# Assembly: roof_structure
def roof_structure(root):
    s=skin()
    stations=(64.422,66.413,68.284,70.102,71.951)
    for j,h in enumerate(stations):
        w=roof_width(h,False)-.247
        girder(s,-w,w,w,h,.204,.119,"iron",19)
        if not j:continue
        lo=stations[j-1]
        r=roof_width(lo,False)-.247
        for i in range(4):
            a,b=(i-2)*.5,(i-1)*.5
            for x,t in ((r*a,w*b),(r*b,w*a)):
                beam(s,"shackle",(x,-r,lo),(t,-w,h),.034,.072)
        for i in range(-2,2):
            f=.5*i
            beam(s,"bridge",(r*f,-r,lo),(w*f,-w,h),.105,.148)
            for d in (-1,1):
                beam(s,"ash",(r*f+d*.062,-r,lo),(w*f+d*.062,-w,h),.027,.166)
            for y,g in ((r,lo+.13),(w,h-.125)):
                quad(s,"iron",y*f,g,y-.104,.236,.264,.037)
                for t in (-1,1):
                    rod(s,"stock",(y*f+.061*t,-y+.117,g),(y*f+.061*t,-y+.138,g),.018,8)
    for i in range(-2,2):
        u=(i+.5)*.518
        beam(s,"iron",(u,-4.34,64.311),(u,-4.34,64.991),.087)
        quad(s,"pewter",u,64.34,4.34,.183,.047,.146,.009)
    rod(s,"ash",(-.789,-4.34,64.991),(.789,-4.34,64.991),.041,10)
    quarters(s,"lower-roof-trusses",root,display_layer="trusses")
    s=skin()
    for j in range(4):
        n=len(s["v"])
        quad(s,"ash",-1.33,68.127,1.33,.132,7.807,.154,.011)
        for t in range(5):
            z=64.397+1.865*t
            girder(s,-1.33,1.33,1.33,z,.158,.112,"flange",12)
            if t<4:
                for f in (-1,1):
                    beam(s,"bridge",(-1.33*f,-1.33,z),(1.33*f,-1.33,z+1.865),.082,.049)
        spin_at(s,n,pi/2*j)
    finish(s,"ayrton-foundation",root,display_layer="trusses")

# Assembly: conservation
def conservation(root):
    masonry_surface("Clipsham and Anston",{"anston":.231,"clipsham":.279,"dressed":.19,
                     "retained":.327,"shaded":.211,"worn":.338,"gargoyle":.266,
                     "wash":.293,"mortar":.311,"soot":.355},"ashlar",2.177,448,1859)
    masonry_surface("London paving",{"hopton":.272,"pennant":.306,"clay":.262,
                     "wall":.177,"birch":.14,"riser":.11,"tile":.163},"lime",6.376,384,1863)
    masonry_surface("Patinated gunmetal",{"bellmetal":.257,"hollow":.17,"weld":.248,"frieze":.146,
                     "whitewash":.207,"bronze":.134,"aging":.177,"alloy":.155},"rock",1.612,448,1858)
    masonry_surface("Iron roof",{"slate":.127,"flange":.163,"pitch":.131,
                     "bridge":.104,"iron":.146,"fold":.109,"cast":.147,
                     "shackle":.109,"pale":.085,"raw":.112},"ashlar",3.219,288,1885)
    masonry_surface("Bell chamber oak",{"oakstage":.224,"greywood":.251,"walnut":.19,
                     "timber":.148,"handle":.134},"timber",1.641,288,1855)
