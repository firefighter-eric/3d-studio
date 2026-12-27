"""Shanghai Tower, clockwise laminated curtain wall and built retail podium.
Local -Y looks out of the ground-level V (50 degrees west of south).
See the adjacent study for photographs and dimensional references.
"""
H=632.
CROWN=580.
N=144
O=47.565
R=88.38
A=radians(23.3)
B=pi/3-A
D=O*sin(A)/sin(B)
RC=R-hypot(O+D*.5,D*sqrt(3)*.5)
TG=radians(47.5)
ROOT=D+RC*2/3
LIP=sqrt(RC**2-(RC*2*sin(TG)/3)**2)-RC*2*cos(TG)/3
TX=asin(LIP*sin(TG)/RC)
# Bottom of the two-storey stiffening belts (SHM, figs. 1b and 6).
BELTS=[33.45,99.,173.7,239.4,314.1,393.3,465.4,542.]
TOPS=[43.3,109.,183.7,249.4,324.1,403.1,475.4,552.4]
RADII=[41.1,37.59,34.66,32.193,29.885,27.24,25.31,23.25,21.17]
# Zone 2-8: typical floor pitch and count before the transition slab.
COUNTS=[12,14,12,14,15,14,15]
BREAK=7.163

def colours():
    finishes.update({
        "ring-section":("677984",.485,.411),"structural-grey":("8f9ba1",.394,.324),
        "mullion":("39464e",.546,.23),"reflector":("c9d2d9",.742,.239),
        "frit":("9faeba",.553,.296),"stainless":("d9dbd8",.698,.195),
        "gutter":("1f303b",.321,.407),"open":("0b151b",.138,.554),
        "deck":("566572",.216,.413),"beam":("4a5c69",.432,.381),
        "louver":("5a6871",.52,.281),"spacer":("202c30",.22,.498),
        "pier":("bfbab3",.112,.511),"canopy":("e3e2d8",.294,.334),
        "plinth":("969393",.091,.549),"panel":("d1cbc2",.111,.535),
        "cladding-joint":("927445",.511,.352),"flute":("c9a86e",.704,.264),
        "black-panel":("182128",.328,.432),"vent":("263742",.32,.314),
        "terrace":("9c8b73",.074,.702),"turbine":("b8c6ce",.421,.264),
        "matte":("353737",.226,.418),"sky-garden":("617254",.122,.632),
        "blue-louvre":("566575",.604,.216),"backing":("1c2d38",.317,.381),
    })
    for j,t in enumerate(["95a9b7","9aacbb","91a4b2","93a6b4","96abb7"]):
        paint("shell"+str(j),t,.64,.103,.379)
    for j,t in enumerate(["1b2b39","283b4d","243545","30495c","425665","465969","5a6971"]):
        paint("occupant"+str(j),t,.341,.208)
    for j,t in enumerate(["b08b53","b98f55","b68f58","b99157","b68d50"]):
        paint("honey"+str(j),t,.541,.326)
    paint("rail-glass","b7c9cb",.491,.178,.431)
    paint("low-e","8caabc",.582,.137,.387)
    paint("clear-glass","abc0cb",.381,.136,.266)
    paint("silver-glass","94aabe",.654,.18,.722)
    paint("ninth-skin","96a2b0",.626,.154,.761)
    paint("desk-light","ffebc7",.135,.364,light=.711)
    paint("edge-light","d2eeec",.247,.294,light=.608)
    paint("warning","d54129",.187,.342,light=.453)

def profile():
    # 45 m datum. Three 46.6-degree arcs and their three exactly tangent
    # returns. A pair of 47.5 degree cuts replaces part of one return.
    pts=[]
    for j in range(4):
        pts.append((LIP*sin(TG)*j/4,-ROOT-LIP*cos(TG)*j/4))
    for i in range(7):
        outer=i%2
        start=TX if i==0 else -A if outer else -B
        end=-TX if i==6 else A if outer else B
        count=34 if outer else 4 if i in [0,6] else 13
        a=i*pi/3
        off,r=(-O,R) if outer else (D,RC)
        for j in range(count):
            t=a+start+(end-start)*j/count
            pts.append((off*sin(a)+r*sin(t),-off*cos(a)-r*cos(t)))
    for j in range(4,0,-1):
        pts.append((-LIP*sin(TG)*j/4,-ROOT-LIP*cos(TG)*j/4))
    return pts
PLAN=profile()

def shrink(z):
    return exp((z-45)/560*-.58772)

def twist(z):
    return -tau*z/(3*605)

def xyAt(z,inset=0):
    scale=shrink(z)
    a=twist(z)
    st,ct=sin(a),cos(a)
    points=[]
    for x,y in PLAN:
        r=scale-inset/hypot(x,y)
        points.append(((x*ct-y*st)*r,(x*st+y*ct)*r))
    return points

def move(p,z):
    return (p[0],p[1],z)

def adjust(p,dx=0,dy=0):
    return (p[0]+dx,p[1]+dy)

def between(p,q,t):
    return (p[0]*(1-t)+q[0]*t,p[1]*(1-t)+q[1]*t)

def inside(p,gap):
    m=1-gap/hypot(*p)
    return (p[0]*m,p[1]*m)

def segment(s,key,p,q,z,t):
    solid(s,key,[move(p,z),move(q,z),move(q,t),move(p,t)])

def shell_row(s,key,path,z,t):
    loft(s,key,[[move(q,h) for q in path] for h in [z,t]],smooth=False)

def along(s,key,p,q,z,w,h):
    beam(s,key,move(p,z),move(q,z),w,h)

def junction(s,key,path,nextpath,z):
    loft(s,key,[[move(p,z) for p in path],[move(p,z-.041) for p in nextpath]],smooth=False)

def floors(index):
    if index==0:return [0,BREAK,12.472,17.521,22.22,27.842,33.45,38.497,43.3]
    z=TOPS[index-1]
    if index==8:return [z,556.7,561.,565.3,569.6,573.9,CROWN]
    h=4.5 if index<=5 else 4.3
    return [z+j*h for j in range(COUNTS[index-1])]+[BELTS[index],(BELTS[index]+TOPS[index])*.5,TOPS[index]]

def tower_glass(parent,index,lines):
    glass,metal,seals=skin(),skin(),skin()
    for k,(lo,hi) in enumerate(zip(lines,lines[1:])):
        if index==0 and k==0:continue
        # Each panel is a vertical rectangle. The metal sill closes the
        # independent XY offsets at the stepped joints between storeys.
        z=(lo+hi)*.5
        outline=xyAt(z)
        base=xyAt(lo,-.086)
        nextedge=xyAt(hi,-.086)
        mech=index<8 and lo>=BELTS[index]
        start=lo+(.27 if mech else .191)
        end=hi-(.25 if mech else .139)
        for i,p in enumerate(outline):
            q=outline[(i+1)%N]
            u=between(p,q,.012)
            v=between(p,q,.988)
            if mech:
                key="blue-louvre" if i%39 not in [18,19] else "occupant2"
                for dx in [.25,.5,.75]:
                    a=between(p,q,dx)
                    beam(seals,"louver",move(a,start),move(a,end),.036,.079)
            else:
                key="shell"+str((i//4+i//12*7+k//4)%5)
            if i<4 or i>=140:key="clear-glass"
            segment(glass,key,u,v,start,end)
            segment(seals,"mullion",p,u,start,end)
            segment(seals,"mullion",v,q,start,end)
            if i%3==0 or i<5 or i>=140:
                v1=inside(p,.113)
                beam(seals,"mullion",move(v1,start),move(v1,end),.061,.108)
            if i<4 or i>=140:
                along(metal,"gutter",p,q,lo+.118,.18,.295)
            if i in [4,140]:
                beam(metal,"reflector",move(p,start-.083),move(p,end+.073),.183,.191)
        junction(metal,"ring-section",outline,base,lo+.087)
        junction(metal,"frit",nextedge,outline,hi-.018)
        shell_row(metal,"louver" if mech else "frit",outline,lo+.029,start)
        shell_row(metal,"gutter" if mech else "ring-section",outline,end,hi-.012)
        if mech:
            shell_row(metal,"open",xyAt(lo,-.142),lo-.316,lo+.354)
            shell_row(metal,"spacer",xyAt(lo,-.149),lo+.354,lo+.447)
        else:
            shell_row(metal,"reflector",base,lo-.009,lo+.112)
        # Each direction of the seam has a recessed maintenance spine.
        if index!=8:
            for i in [0,4,140]:
                u,v=inside(outline[i],.423),inside(outline[i],.68)
                beam(metal,"structural-grey",move(u,lo),move(v,hi),.218,.222)
            for i in [4,140]:
                beam(metal,"beam",move(inside(outline[i],.457),lo+.209),move(inside(outline[0],.58),hi-.249),.109,.161)
    finish(glass,"vertical-glass-units",parent,bays=N)
    finish(metal,"stepped-sills-and-v-strike",parent)
    finish(seals,"panel-joints",parent)

def inner(parent,index,lines):
    s=skin()
    c=skin()
    r=RADII[index]
    seeds=[61173+index*477]
    # Inner facade follows circular slabs. Colours of the blinds behind
    # the glass are deliberately correlated across neighbouring windows.
    count=round(tau*r/1.586/8)*8
    for k,(lo,hi) in enumerate(zip(lines,lines[1:])):
        mech=index<8 and lo>=BELTS[index]
        if mech:continue
        if index==0 and k==0:continue
        start=lo+.056
        top=hi-.824
        drum(s,"deck",r-.052,hi-.626,hi-.069,count)
        ringpoints=[radial(a,r,0) for a in circle(0,tau,count)]
        key="occupant3"
        for i in range(count):
            if sample(seeds)<.339:key="occupant"+str(int(sample(seeds,0,7)))
            p,q=ringpoints[i],ringpoints[i+1]
            segment(s,"occupant2" if index==8 else key,p,q,start,top)
            segment(s,"spandrel",p,q,top,hi-.417)
            segment(s,"frit",p,q,hi-.417,hi+.058)
            segment(s,"beam",p,between(p,q,.083),start,top)
            if i%3==0:
                along(s,"stainless",p,q,lo+.331,.077,.058)
        for a in circle(0,tau,8)[:-1]:
            x,y,q=radial(a,r+.143,lo)
            box(c,"structural-grey",(x,y,(lo+hi)*.5),(.882,.447,hi-lo),a)
        if k==0:
            deck=xyAt(lo,.189)
            prism(c,"precast",deck,lo-.439,lo+.046)
            for j in range(3):
                # Sky lobby garden islands below each of the curved returns.
                a=twist(lo)+tau*j/3
                pos=radial(a,r+.942,lo+.25)
                box(c,"limestone",pos,(6.181,1.522,.54),a,.133)
                box(c,"sky-garden",radial(a,r+.942,lo+.613),(5.781,1.196,.257),a,.115)
                for m in [-1,0,1]:
                    x,y,h=radial(a,r+.952,lo+.562,m*1.859)
                    crown(c,(x,y,h+.75),(.749,.648,.719+sample(seeds,0,.492)),j+1,seeds)
    finish(s,"circular-inner-wall",parent,radius=r)
    if c["v"]:finish(c,"sky-lobby-and-piers",parent)

def supports(parent,index,lines):
    s=skin()
    r=RADII[index]
    # The outer wall hangs off 356 mm ring beams. Paired hangers, radial
    # arms and slip brackets stop individually at each stiffening zone.
    for k,z in enumerate(lines):
        if z<BREAK or (index<8 and z>BELTS[index]):continue
        path=xyAt(z,.432)
        tube(s,"ring-section",[move(q,z-.293) for q in path+[path[0]]],.178,8,False)
        for j,p in enumerate(path):
            if j%2==0:
                insidept=inside(p,-.317)
                along(s,"structural-grey",p,insidept,z-.244,.132,.14)
        if k>=len(lines)-1:continue
        top=lines[k+1]
        nextwall=xyAt(top,.432)
        for i in range(0,N,5 if index>=6 else 6):
            q=path[i]
            # The atrium spans vary with the rotated, tapering outer skin.
            a=atan2(q[0],-q[1])
            p=radial(a,r-.164,0)
            if hypot(*q)-r>.218:
                rod(s,"structural-grey",move(p,z-.308),move(q,z-.29),.1095,8)
                box(s,"ring-section",radial(a,r+.072,z-.287),(.405,.708,.283),a)
                if i%12==0:
                    p=radial(a+.143,r,z-.332)
                    rod(s,"beam",p,move(q,z-.29),.074,7)
            if index!=8 and z>=BELTS[index]:continue
            for dx in [-.197,.197]:
                offset=(dx*cos(a),dx*sin(a))
                rod(s,"structural-grey",move(adjust(q,*offset),z-.322),move(adjust(nextwall[i],*offset),top-.337),.037,7)
                box(s,"mullion",move(adjust(q,*offset),z-.284),(.143,.126,.666),a)
        for j in [4,44,52,85,100,140]:
            q=path[j]
            u=nextwall[(j+4)%N]
            rod(s,"structural-grey",move(q,z-.211),move(u,top-.321),.061,7)
    finish(s,"hanging-rings-and-struts",parent)
    if index==8:return
    s=skin()
    z=BELTS[index]
    t=TOPS[index]
    r0=r-2.165
    r1=r-.464
    drum(s,"open",r0-.221,z-.16,t,96)
    for level in [z+.108,(z+t)*.5,t-.416]:
        deck=xyAt(level,.389)
        prism(s,"beam",deck,level-.416,level+.036)
        ring(s,"structural-grey",r0,level,.139,96,8)
        ring(s,"structural-grey",r1,level,.141,96,8)
        for j in range(4):
            path=xyAt(level,.327)
            shell_row(s,"louver" if j%2==0 else "gutter",path,level+.045+j*.141,level+.12+j*.141)
    for i in range(32):
        a=i*pi/16
        for rr in (r0,r1):
            p=radial(a,rr,z)
            q=radial(a+pi/16,rr,t)
            beam(s,"structural-grey",p,radial(a,rr,t),.265,.351)
            beam(s,"beam",p,q,.327,.301)
            beam(s,"gutter",radial(a+pi/16,rr,z),radial(a,rr,t),.248,.349)
        if i%4==0:
            p=radial(a,r0+.866,(t+z)*.5)
            box(s,"structural-grey",p,(2.436,2.594,t-z),a)
    for j,p in enumerate(xyAt(t,.634)):
        if j%3:continue
        a=atan2(p[0],-p[1])
        for h in [t-.824,z+.751]:
            p0=radial(a,r1,h)
            p1=move(p,h)
            beam(s,"structural-grey",p0,p1,.217,.467)
            beam(s,"beam",p0,move(p,t+z-h),.271,.244)
    finish(s,"belt-truss-and-refuge-decks",parent)

def rise(parent):
    for i in range(9):
        floorsZ=floors(i)
        group=node("sky-zone-"+str(i+1),parent,start=floorsZ[0],end=floorsZ[-1])
        tower_glass(group,i,floorsZ)
        inner(group,i,floorsZ)
        supports(group,i,floorsZ)

def rotor():
    s=skin()
    # Vertical-axis cylindrical modules in three open bands. The helical
    # vanes and bearing hardware are schematic at this distance.
    for a in circle(0,tau,3)[:-1]:
        rows=[]
        for t in circle(0,1,9):
            r=a+1.025*t
            z=(t-.5)*1.944
            blade=[radial(r+q,x,z) for x,q in [(.398,-.177),(.482,0),(.497,.27),(.462,.49)]]
            rows.append(blade)
            if t==0 or t==1:
                rod(s,"turbine",(0,0,z),blade[1],.025,7)
        loft(s,"turbine",rows,closed=False)
    for z in [-1.037,1.037]:
        drum(s,"ring-section",.137,z-.089,z+.089,12)
        ring(s,"turbine",.491,z,.023,18,6)
    drum(s,"steel",.043,-1.151,1.151,8)
    return s

def turbine_windows(parent):
    # Three steel racks of 30 x 3 machines per the owner's site account.
    winds=node("three-wind-banks",parent,turbines=270)
    s=skin()
    first=None
    count=0
    for offset in [24,72,120]:
        for j in range(3):
            z=581.592+j*2.484
            wall=xyAt(z,1.194)
            for i in range(30):
                p,q=wall[offset-15+i],wall[offset-14+i]
                u=between(p,q,.5)
                if not first:
                    first=finish(rotor(),"vertical-axis-500w",winds,move(u,z))
                else:repeat(first,winds,move(u,z),i*1.019+j*.36)
                count+=1
                for d in [-1,1]:
                    along(s,"mullion",p,q,z+d*1.171,.492,.149)
                if i%3==0 or i==29:
                    beam(s,"ring-section",move(p,z-1.373),move(p,z+1.264),.164,.182)
            for i in range(-15,15,5):
                for k in (0,1):
                    rod(s,"structural-grey",move(inside(wall[offset+i],.991),z-1.138+2.276*k),
                        move(inside(wall[offset+i+5],.991),z+1.138-2.276*k),.071,7)
    if count!=270:raise ValueError("Wind bank count")
    finish(s,"wind-turbine-racks",winds)

def rooftop(parent):
    crownroot=node("asymmetric-crown",parent,(0,0,0),tip=H)
    s=skin()
    # The high lip of the V is at the start of the long arc. The steel
    # crown spirals down to a lower, exposed lip on the opposite side.
    def cap(i):
        t=max(0,min(1,(i-4)/136))
        return H-26.236*(t-.065*sin(tau*t))
    def at(i,z,inset=0):
        s=shrink(z)
        p=PLAN[i%N]
        a=twist(z)
        r=s-inset/hypot(*p)
        return ((p[0]*cos(a)-p[1]*sin(a))*r,(p[0]*sin(a)+p[1]*cos(a))*r,z)
    for i in range(N):
        # Cut through all outer layers where the rotor racks meet the air.
        vent=any(-15<=i-r<15 for r in [24,72,120])
        for j in range(3):
            z=CROWN+j*2.65+.082
            t=z+2.65
            a=at(i,z)
            b=at(i+1,z)
            if not vent:segment(s,"ninth-skin",a,b,z,t)
            along(s,"ring-section",a,b,z,.28,.245)
            beam(s,"ring-section",a,at(i,t),.083,.092)
        if i<4 or i>=140:
            for h in [588.,591.35,596.,600.5,605.3]:
                beam(s,"gutter",at(i,h),at(i+1,h),.175,.27)
                if h<605.25:
                    solid(s,"silver-glass",[at(i,h),at(i+1,h),at(i+1,min(h+4.673,605.25)),at(i,min(h+4.673,605.25))])
            beam(s,"ring-section",at(i,588),at(i,605.2),.143,.219)
            continue
        for j in range(5):
            z=588+j*3.415
            t=z+3.415
            p=at(i,z+.741)
            q=at(i+1,z+.741)
            # Perforated blue-grey mechanical intake panels above the rotors.
            if 1<=j<=3 and i%3==1:
                a=between(p,q,.161)
                b=between(p,q,.836)
                segment(s,"silver-glass",p,a,z,t)
                segment(s,"silver-glass",b,q,z,t)
                segment(s,"frit",a,b,z,z+.406)
                segment(s,"louver",a,b,t-.459,t)
                for k in range(11):
                    along(s,"beam",a,b,z+.468+k*.203,.14,.082)
            else:
                segment(s,"silver-glass",p,q,z,t)
            along(s,"frit",p,q,z,.211,.152)
            beam(s,"ring-section",move(p,z),move(p,t),.075,.087)
        for j in range(7):
            u,v=j/7,(j+1)/7
            x=605.075
            a0=x+(cap(i)-.323-x)*u
            b0=x+(cap(i+1)-.323-x)*u
            a1=x+(cap(i)-.323-x)*v
            b1=x+(cap(i+1)-.323-x)*v
            p,q,r,t=at(i,a0),at(i+1,b0),at(i+1,b1),at(i,a1)
            solid(s,"ninth-skin",[p,q,r,t])
            beam(s,"reflector",p,q,.139,.128)
            beam(s,"structural-grey",p,t,.069,.072)
            if i%6==4:
                beam(s,"beam",at(i,a0,.577),at(i,a1,.577),.31,.244)
        a=at(i,cap(i)-.216)
        b=at(i+1,cap(i+1)-.216)
        beam(s,"stainless",a,b,.449,.42)
        if i%4==0:
            beam(s,"structural-grey",at(i,580.,1.147),at(i,cap(i)-.471,.605),.428,.357)
            high=at(i,cap(i)-.671,.684)
            low=at(i,581.,9.876)
            beam(s,"beam",high,low,.471,.369)
            for j in range(6):
                p=Vector(high).lerp(Vector(low),(j+1)/6)
                z=high[2]+(low[2]-high[2])*j/6
                beam(s,"ring-section",at(i,z,.731),p,.159,.174)
        if i in (4,139):
            m=i if i==4 else i+1
            beam(s,"stainless",at(m,604.812,.017),at(m,cap(m)-.132,.017),.387,.376)
    for j in range(4):
        z=579.837+5.026*j
        annulus(s,"structural-grey",4.35,12.43,z,z+.478,96)
        ring(s,"ring-section",12.51,z+.29,.251,96,10)
    # Roof well and rain collector behind the crown.
    drum(s,"louver",12.079,579.716,595.134,96)
    drum(s,"gutter",22.059,579.62,580.167,144)
    turn(s,"structural-grey",[(11.72,595.196),(12.163,595.148),(12.163,596.694),(3.174,590.698)],96)
    ring(s,"stainless",12.161,596.715,.121,96,8)
    for j in range(36):
        a=j*tau/36
        beam(s,"ring-section",radial(a,4,591.483),radial(a,12.1,596.736),.138,.183)
        beam(s,"structural-grey",radial(a,12.271,580.03),radial(a,12.271,595.811),.221,.307)
    x,y,z=at(4,H-.211)
    box(s,"stainless",(x,y,H-.095),(.38,.385,.19))
    finish(s,"crown-fins-intakes-and-rain-collector",crownroot)
    turbine_windows(crownroot)

def arcade(parent):
    group=node("stone-lobby",parent)
    s=skin()
    marble=skin()
    shadow=skin()
    lines=xyAt(BREAK,.01)
    # A continuous rounded eave bridges the cut in the curtain wall.
    for i in range(-4,5):
        lines[i]=between(lines[139],lines[5],(i+5)*.1)
    prism(s,"canopy",lines,6.864,7.214)
    drum(s,"open",38.88,6.511,6.948,192)
    for i,p in enumerate(lines):
        q=lines[(i+1)%N]
        along(s,"stainless",p,q,6.782,.102,.226)
        along(s,"ring-section",p,q,6.648,.098,.046)
        for k in range(2):
            a=between(p,q,.5*k)
            b=between(p,q,.5*k+.46)
            c=between(p,q,.5*k+.5)
            lo=inside(a,hypot(*a)-38.83)
            hi=inside(b,hypot(*b)-38.83)
            end=inside(c,hypot(*c)-38.83)
            solid(s,"canopy",[move(lo,6.651),move(hi,6.651),move(b,6.651),move(a,6.651)])
            solid(s,"gasket",[move(hi,6.73),move(end,6.73),move(c,6.73),move(b,6.73)])
            along(s,"spacer",b,hi,6.695,.021,.096)
            along(s,"spacer",c,end,6.695,.021,.096)
            if k==0:
                along(s,"flashing",between(a,b,.452),between(lo,hi,.452),6.658,.022,.018)
            for m in [.267,.816]:
                x,y=between(b,hi,m)
                drum(s,"stainless",.083,6.61,6.76,12,(x,y,0))
                drum(s,"desk-light",.064,6.598,6.618,12,(x,y,0))
    finish(s,"radial-soffit-and-inset-lights",group)
    s=skin()
    drum(shadow,"warm-glass",35.621,.107,6.701,128)
    drum(shadow,"granite",40.246,0,.1,192)
    annulus(shadow,"paving",40.235,47.812,0,.089,256)
    annulus(shadow,"plinth",47.812,50.172,0,.069,256)
    for r in [41.52,42.78,44.04,45.3,46.56,47.8,49.181]:
        ring(shadow,"plinth",r,.088,.006,256,4)
    for r in [36.1,37.83,38.33]:
        ring(shadow,"desk-light",r,6.348,.096,144,8)
    # Window bites alternate with tall stone posts. The entry bay is
    # recessed and contains three individual revolving doors.
    for i in range(36):
        a=tau*i/36
        if i not in [0,1,35]:
            if i%4==2:
                plate(marble,"pier",a,39.654,3.367,2.228,6.55,1.541,.057)
                for j in range(5):
                    plate(marble,"panel",a,40.431,.747+j*1.309,2.193,1.29,.082,.01)
            else:
                plate(marble,"pier",a,39.691,3.367,1.147,6.537,1.341,.034)
            for j in range(4):
                b=a+j*tau/144
                p,q=radial(b,39.818,0),radial(b+tau/144,39.818,0)
                segment(s,"low-e",p,q,.106,6.583)
                for z in [.152,2.023,3.984,6.528]:
                    along(s,"stainless",p,q,z,.08,.086)
                for z in [1.04,1.153]:along(s,"frit",p,q,z,.032,.031)
                plate(s,"anodised",b,39.78,3.312,.062,6.49,.146)
                plate(shadow,"oak",b,36.693,3.321,.222,6.46,.286)
                if j==3:
                    plate(shadow,"desk-light",b,36.905,1.132,1.549,.148,.133)
        for j in range(5):
            b=a+tau*j/180
            beam(shadow,"plinth",radial(b,40.25,.088),radial(b,47.82,.088),.011,.006)
            if j==0 and i in [0,9,18,27]:continue
            p=radial(b,46.944,0)
            drum(s,"beam",.143,.092,1.08,18,p,.013)
            drum(s,"stainless",.144,.926,.951,18,p)
            drum(s,"matte",.213,.087,.121,18,p,.009)
    for sign in [-1,1]:
        p=(sign*10.621,-39.722)
        q=radial(sign*tau/18,39.824,0)
        segment(s,"low-e",p,q,.092,6.689)
        for h in [.146,1.003,1.101,2.085,3.881,6.512]:along(s,"stainless",p,q,h,.112,.077)
        beam(s,"anodised",move(between(p,q,.5),.083),move(between(p,q,.5),6.611),.081,.091)
        x=sign*7.05
        box(marble,"pier",(x,-39.68,3.37),(7.351,2.014,6.572),bevel=.03)
        for row in range(5):
            for j in range(5):
                box(marble,"panel" if (row+j)%7 else "precast",(x+(j-2)*1.464,-40.721,.757+1.314*row),(1.457,.121,1.305),bevel=.006)
        for dx in [-2.48,-.53,1.844,3.407]:
            rod(marble,"stainless",(x+dx,-40.869,.109),(x+dx,-40.869,.546),.065,12)
        # Interleaved three-fold metal outline at the jamb.
        for j in range(3):
            phi=tau*j/3
            path=[]
            for k in range(17):
                u=phi+k/16*2.224
                r=.411+.076*cos(3*u+.31)
                path.append((x-sign*2.291+r*cos(u),-40.811,3.36+r*sin(u)))
            tube(marble,"matte",path,.041,8)
        for k in range(5):
            w=[1.89,1.657,1.374,.729,.502][k]
            box(marble,"brass-trim",(x-sign*.22,-40.793,3.61-k*.12),(w,.037,.048))
    for sign in [-1,1]:
        box(s,"stainless",(sign*3.41,-39.55,3.335),(.111,2.115,6.516),bevel=.02)
    rect(s,"pier",-3.556,-40.643,3.531,3.556,-38.497,6.63,.039)
    rect(s,"anodised",-3.475,-40.51,3.34,3.475,-38.271,3.571,.013)
    for i in range(5):
        x=(i-2)*1.373
        box(s,"panel",(x,-40.692,5.087),(1.361,.108,3.061),bevel=.018)
        box(s,"desk-light",(x,-40.212,3.332),(.957,.06,.034))
    finish(shadow,"paving-and-interior-light",group)
    finish(marble,"stone-pilasters-and-mark",group)
    finish(s,"lobby-glass-and-bollards",group)
    s=skin()
    drum(s,"flashing",1.073,.095,.122,48)
    drum(s,"gasket",1.042,.122,.139,48)
    drum(s,"stainless",1.068,3.078,3.34,48,bevel=.019)
    drum(s,"anodised",.049,.106,3.11,12)
    for start in [pi*.5,pi*1.5]:
        a,b=start-.847,start+.847
        turn(s,"clear-glass",[(1.018,.155),(1.018,3.111)],22,arc=(a,b))
        for t in [a,b]:plate(s,"stainless",t,1.018,1.598,.037,2.965,.061,.008)
        for h in [.174,1.283,3.043]:
            ring(s,"stainless",1.017,h,.017,22,7,arc=(a,b))
    for a in circle(.164,tau+.164,4)[:-1]:
        plate(s,"rail-glass",a,.507,1.607,.019,2.889,.954)
        for h in [.193,1.263,3.027]:
            plate(s,"chrome",a,.509,h,.058,.044,.979)
        plate(s,"anodised",a,.99,1.633,.036,2.897,.043)
        for d in [-1,1]:
            tube(s,"chrome",[radial(a,r,z,x*d) for r,z,x in [(.8,.634,0),(.8,.686,.081),(.8,1.637,.081),(.8,1.702,0)]],.018,10)
    door=finish(s,"revolving-door",group,(0,-38.967,0))
    for sign in [-1,1]:repeat(door,group,(sign*2.25,-38.967,0),sign*.171)

def retail(parent):
    anchor=node("retail-conference-podium",parent)
    s=skin()
    dark=skin()
    seams=skin()
    back=skin()
    base=skin()
    glass=skin()
    roof=skin()
    garden=skin()
    seed=[147583]
    def front(x):
        return -34.211-.752*(x+70.)
    def rear(x):
        return 52.832-.033*max(0,x+43)**2
    def envelope(x,z,t):
        a=front(x)
        return (x,a+(rear(x)-a)*t,z*(1-.213*t)+t*1.672)
    def strip(index,path,top=False):
        # Longitudinal strips over the curved section with recessed metal
        # joints, a folded terminal bead and a charcoal return.
        for i,((x,z),(u,h)) in enumerate(zip(path,path[1:])):
            t0=.214 if top else .0
            if top:
                t0=min(1,21.614/(rear(x)-front(x)))
            b0=min(1,21.614/(rear(u)-front(u))) if top else 0
            a=envelope(x,z,t0)
            b=envelope(u,h,b0)
            e=envelope(x,z,1)
            f=envelope(u,h,1)
            steps=64
            for k in range(steps):
                c,d=k/steps,(k+1)/steps
                # The northwest display window occupies the lower wall.
                if index==0 and z<22.637 and c>.48 and c<.914:continue
                def at(p,q,T):
                    return tuple(p[j]+T*(q[j]-p[j]) for j in range(3))
                p,q,r,v=at(a,e,c),at(b,f,c),at(b,f,d),at(a,e,d)
                key="honey"+str(int(sample(seed,0,5)))
                if not top and z<10.46:key="cladding-joint"
                checker(s,key,[p,q,r,v])
                if i%3==0 or k%7==0:
                    beam(seams,"cladding-joint",p,v,.027,.023)
                if k%4==0:
                    beam(seams,"cladding-joint",p,q,.024,.026)
                if x<-67 and k%2==0:
                    beam(seams,"flute",p,q,.027,.036)
            beam(dark,"stainless",a,b,.146,.134)
            beam(dark,"anodised",e,f,.193,.228)
            for p,q in [(a,b),(e,f)]:
                sign=1 if p==a else -1
                offset=Vector((0,sign*.711,0))
                checker(dark,"matte",[p,Vector(p)+offset,Vector(q)+offset,q])
                beam(dark,"zinc",Vector(p)+offset,Vector(q)+offset,.153,.176)
    # The U-shaped metal return passes under the cantilever without
    # blocking the entrance below it. The upper vault starts further back.
    left=curve([(-69.155,33.152),(-71.721,26.684),(-72.315,18.417),(-70.832,12.569),
                (-66.145,9.161),(-60.861,8.21)],9)
    bottom=curve([(-60.861,8.21),(-50.,8.023),(-37.832,8.053),(-31.562,8.205)],7)
    right=curve([(-31.562,8.205),(-24.54,8.47),(-19.21,11.723),(-16.788,17.77),
                 (-16.885,26.394),(-18.371,33.156)],9)
    arch=curve([(-18.371,33.156),(-21.531,37.812),(-27.958,39.714),(-42.6,40.031),
                (-57.993,39.84),(-65.31,37.437),(-69.155,33.152)],8)
    strip(0,left)
    strip(1,bottom)
    strip(2,right)
    strip(3,arch,True)
    def fg(x,offset,z):
        return (x,front(x)+offset,z)
    # End glazing is trimmed to the actual U, including the curved corners.
    for isFront in [True,False]:
        for path in [left,right,arch]:
            for j,((x,z),(u,h)) in enumerate(zip(path,path[1:])):
                def edge(x,z):
                    if not isFront:return envelope(x,z,1)
                    return fg(x,21.648 if path==arch else .816,z)
                p=edge(x,z)
                q=edge(u,h)
                end=-61 if path==left else -31
                if path==arch:
                    v=edge(x,29.131)
                    w=edge(u,29.131)
                else:
                    v=edge(end,z)
                    w=edge(end,h)
                if path!=arch and z>29.131 and isFront:
                    v=fg(-67.85 if path==left else -19.844,.816,z)
                    w=fg(-67.85 if path==left else -19.844,.816,h)
                checker(dark,"occupant2" if j%11 else "occupant3",[p,q,w,v])
                if j%4==0:beam(dark,"mullion",p,v,.119,.136)
                if path!=arch:
                    for m in range(1,12):
                        def midpt(v,p,m):
                            return Vector(v).lerp(Vector(p),m/12)
                        beam(dark,"mullion",midpt(v,p,m),midpt(w,q,m),.052,.116)
        if not isFront:
            for i in range(19):
                x=-61+i*30/19
                u=x+30/19
                p=envelope(x,8.157,1)
                q=envelope(u,8.157,1)
                segment(glass,"occupant1",p,q,6.09,24.63)
                beam(dark,"stainless",move(p,6.27),move(p,24.74),.099,.178)
                for z in (6.33,11.34,16.31,21.4,24.66):along(dark,"ring-section",p,q,z,.485,.387)
    # The hall above the sunken drive has dark screened glass in the
    # completed building. A mullioned clerestory overlooks the terrace.
    for x0,x1,lo,hi,v,count in [(-61.,-31.,8.15,29.131,.815,26),(-67.3,-20.8,29.131,35.371,21.657,39)]:
        for i in range(count):
            x=x0+(x1-x0)*i/count
            u=x+(x1-x0)/count
            p=fg(x,v,lo)
            q=fg(u,v,lo)
            segment(glass,"low-e",p,q,lo,hi)
            segment(back,"occupant"+str(i//4%4),fg(x,v+2.5,lo),fg(u,v+2.5,lo),lo,hi)
            beam(dark,"anodised",p,move(p,hi),.068,.101)
            for j in range(7 if hi<31 else 3):
                z=lo+(hi-lo)*j/(7 if hi<31 else 3)
                along(dark,"mullion",p,q,z,.098,.091)
                if i%5==0:
                    beam(dark,"flashing",move(p,z),move(q,min(z+3.,hi)),.077,.083)
    for x1,x2,z1,z2,v in [(-66.41,-22.736,17.815,26.674,.373),(-67.4,-21.8,26.82,28.974,.667),(-61,-31,8.061,8.884,.641)]:
        p=fg(x1,v,z1)
        q=fg(x2,v,z1)
        segment(dark,"black-panel" if z1<25 else "gutter",p,q,z1,z2)
        for z in (z1,z2):along(dark,"zinc",p,q,z,.151,.134)
        for a in (p,q):beam(dark,"anodised",a,move(a,z2),.145,.144)
        for j in range(36):
            t=between(p,q,j/36)
            beam(dark,"vent",move(t,z1),move(t,z2),.018,.027)
    # A steel-edged glass rail and planted strips surround the roof garden.
    for x in [-68.372,-18.925]:
        beam(roof,"ring-section",fg(x,.905,29.24),fg(x,21.641,29.24),.238,1.126)
    def deck(x,u,v,w,z,key,surface):
        points=[fg(x,v,z),fg(u,v,z),fg(u,w,z),fg(x,w,z)]
        prism(surface,key,[p[:2] for p in points],max(0,z-.317),z)
    deck(-68.764,-18.671,.82,22.27,29.227,"terrace",roof)
    for v in circle(.86,21.697,31):
        beam(roof,"brass-trim",fg(-68.742,v,29.227),fg(-18.733,v,29.227),.018,.019)
    p=fg(-68.22,.833,29.224)
    q=fg(-19.27,.833,29.224)
    segment(roof,"rail-glass",p,q,29.227,30.465)
    along(roof,"stainless",p,q,30.469,.071,.076)
    for i in range(46):
        a=between(p,q,i/45)
        beam(roof,"flashing",move(a,29.234),move(a,30.489),.041,.039)
    for x,v in [(-65,5.4),(-50,16.362),(-37.5,5.431)]:
        deck(x,x+12.09,v-1.294,v+1.294,29.542,"plinth",garden)
        for j in range(17):
            h=sample(seed,.58,1.079)
            crown(garden,fg(x+.62+j*.677,v,29.568),(.812,.827,h),j%4+1,seed)
    # Ground arcade, deep reveals, column shoes and diagonal braces.
    for i in range(24):
        x=-64.744+i*1.686
        p=fg(x,7.643,.042)
        q=fg(x+1.686,7.643,.042)
        segment(glass,"vision",p,q,.054,8.231)
        beam(base,"anodised",p,move(p,8.21),.109,.203)
        for z in [.091,3.671,7.267]:
            along(base,"zinc",p,q,z,.133,.121)
        if i%6==1:
            for d in [-1,1]:
                rod(base,"pier",fg(x,4.47,.31),fg(x+3.652*d,4.47,8.57),.639,32)
            drum(base,"plinth",1.158,0,.854,24,move(fg(x,4.47,0),0),.104)
    # The pavement turns the corner and meets the circular court.
    apron=[(-73.221,-33.872),(-19.746,-74.824),(-15.393,-73.271),(-14.731,-37.364),
           (-32.635,5.734),(-34.042,53.297),(-73.941,54.721)]
    prism(base,"paving",apron,0,.052)
    for x in circle(-63.9,-21.6,24):
        beam(base,"plinth",fg(x,-1.671,.052),fg(x,18.257,.052),.021,.011)
    outline=[(-69.395,9.546),(-68.814,-14.415),(-62.811,-26.781),(-54.75,-33.064),
             (-41.38,-38.193),(-32.406,-42.104),(-22.439,-48.722),(-18.961,-59.28)]
    for sign in [0,1]:
        path=outline if not sign else [(-32.83,52.441),(-24.145,44.84),(-22.93,40.761),(-22.18,26.662)]
        curve1=curve(path,9)
        for i,(p,q) in enumerate(zip(curve1,curve1[1:])):
            segment(glass,"occupant"+str((i//4)%4),p,q,.051,9.461)
            beam(dark,"flashing",move(p,.055),move(p,9.406),.109,.173)
            for z in [.211,1.119,3.765,6.861,8.141]:
                along(dark,"stainless" if z<6 else "gutter",p,q,z,.115,.129 if z<6 else .411)
            if i%6==0:
                drum(base,"pier",.592,.052,10.019,18,move(p,0))
                drum(base,"zinc",.623,.05,.341,18,move(p,0),.044)
    for x,y,w,d in [(-41,-47,31,10),(-49,-31,21,23),(-54,-17,17,24),(-58,19,20,53)]:
        box(back,"deck",(x,y,7.821),(w,d,.552))
    for x,y in [(-49.158,-37.311),(-61.617,-29.256),(-65.911,-14.537),(-25.39,-57.835)]:
        drum(base,"pier",.981,.043,8.882,30,(x,y,0))
        drum(base,"gasket",1.021,6.912,7.086,26,(x,y,0))
    for i in range(9):
        p=(-71.921,-1.687-1.352*i)
        q=(p[0]+.029,p[1]-1.352)
        segment(glass,"vision",p,q,.045,9.144)
        beam(dark,"stainless",move(p,.077),move(p,9.042),.117,.117)
        for z in [.411,1.112,3.442,6.401]:along(dark,"zinc",p,q,z,.115,.151)
    for x in [-72.51,-70.6]:
        for y in [49.415,-1.707]:
            box(base,"plinth",(x,y,4.91),(1.01,1.139,9.82))
    for y in [53.144,5.541]:
        box(base,"pier",(-71.234,y,11.29),(4.14,.194,22.58))
    # Northwest gallery. A limestone reveal surrounds a large glass bay.
    for i in range(28):
        y=-1.686+1.857*i
        for j in range(5):
            z=.137+j*4.37
            t=z+4.37
            p=(-71.925,y,z)
            q=(-71.925,y+1.857,z)
            segment(glass,"low-e",q,p,z,t)
            segment(back,"occupant"+str((i//3+j)%4),(-69.5,y+1.857,z),(-69.5,y,z),z,t)
            for h in [z,z+2.19]:
                along(dark,"anodised",p,q,h,.158,.132)
            beam(dark,"mullion",p,move(p,t),.101,.093)
            if i%4==0:
                rod(back,"stainless",(-71.71,y,z),(-70.23,y,t),.088,10)
                rod(back,"stainless",(-70.23,y,z),(-71.71,y,t),.088,10)
                box(back,"beam",(-70.598,y+3.71,t-.241),(1.774,7.44,.528))
    for i in range(41):
        y=5.426+i*1.204
        top=29.379-4.412*i/41
        for j in range(19):
            z=.093+j*top/19
            if 7<=i<=33 and j<14:continue
            if (i==1 or i==4 or i==37) and j==11:
                rect(dark,"vent",-73.791,y,z,-72.628,y+1.193,z+top/19-.016)
            else:
                rect(base,"panel" if (i+j)%13 else "precast",-73.852,y,z,-72.628,y+1.193,z+top/19-.016,.018)
        if 7<=i<=33:
            rect(dark,"gasket",-73.786,y,top*14/19-.437,-71.062,y+1.206,top*14/19+.04)
    for y in [13.813,46.368]:
        box(dark,"reveal",(-72.341,y,10.192),(3.193,.263,20.384))
    for i in range(17):
        y=5.423+i*2.754
        for z in ([1.624,2.43,5.313,5.823,21.672] if i<=2 or i>14 else [21.672]):
            box(dark,"gasket",(-73.847,y+1.328,z),( .086,2.689,.064))
        z=29.484-4.447*i/17
        box(base,"coping",(-72.281,y+1.39,z),(3.199,2.786,.418))
    # Circular ramp wrapping the northeast corner and the return to the tower.
    for j in range(62):
        a=tau*j/68
        b=a+tau/68
        x,y,z=radial(a,9.367,0)
        u,v,t=radial(b,9.367,0)
        p=(-32.83+x,43.05+y)
        q=(-32.83+u,43.05+v)
        segment(base,"pier",p,q,0,25.412)
        along(base,"coping",p,q,25.42,.231,.258)
        beam(base,"panel",move(p,.057),move(p,25.331),.131,.089)
        for k in range(1,13):
            along(base,"soffit",p,q,k*2.077,.026,.031)
    drum(base,"plinth",9.374,25.28,25.413,72,(-32.83,43.05,0))
    for y1,y2,z in [(-8.437,52.652,6.395),(-13.311,50.811,12.493),(-17.17,47.239,18.042),(-9.17,46.659,23.633)]:
        rect(back,"deck",-69.612,y1,z,-28.731,y2,z+.564)
    for j in range(20):
        x=-71.467+2.41*j
        p=(x,rear(x)-.813)
        q=(x+2.41,rear(x+2.41)-.814)
        segment(back,"vision",q,p,0,8.481)
        beam(dark,"zinc",move(p,0),move(p,8.64),.149,.231)
    # Ground planters on either side of the hall's drop-off.
    for x,y in [(-68.932,-21.318),(-23.579,-50.642)]:
        drum(base,"granite",3.211,.043,.673,48,(x,y,0),.079)
        drum(base,"understory",2.948,.649,.718,48,(x,y,0))
        for j in range(24):
            a=tau*j/24
            crown(garden,(x+2.436*cos(a),y+2.436*sin(a),.861),(.633,.583,.333),2+j%3,seed)
    for mesh,name in [(s,"curved-anodised-sheets"),(seams,"ribs-and-returns"),(dark,"screen-and-trim"),
                      (base,"hall-gallery-and-ramp"),(glass,"retail-glazing"),(back,"gallery-posts-and-slabs"),
                      (roof,"garden-deck"),(garden,"planters")]:
        finish(mesh,name,anchor)

def base(parent):
    arcade(parent)
    retail(parent)

def build(root):
    colours()
    root["height"]=H
    root["referenceZ"]=45.
    root["clockwiseAt605"]=120.
    root["notchAngle"]=95.
    root["arcRadii"]=[R,RC]
    root["tipRotation"]=degrees(twist(H))
    root["gradeOrientation"]=-50.
    rise(root)
    rooftop(root)
    base(root)
