"""Apple Park main building / Cupertino. Floor_Plan1_Submittal7.pdf sheets
2, 6, 13–15. The -Y elevation looks west from the east side of the ring.
This is an exterior study, not a construction or campus security plan.
"""

FT=.3048
RI=(580+11/12)*FT
RO=(760+7/12)*FT
MID=(RI+RO)/2
F=13.5*FT
EAVE=57*FT
HIGH=75*FT
BAY=tau/104
HALF=BAY/2
ENTRY=pi/4
TERRACE=RO+10*FT

def palette():
    finishes.update({
        "frit":("f8f7f3",.19,.23), "frit-tip":("f6f7fc",.64,.18),
        "frit-under":("989a9f",.73,.23), "gill":("3b4148",.69,.31),
        "edge":("a79f94",.74,.3), "recess":("20272a",.24,.41),
        "screen":("857869",.31,.52), "stainless":("c6c2bd",.83,.18),
        "pv-a":("263047",.46,.32), "pv-b":("36405a",.45,.31),
        "pv-c":("29374c",.48,.31), "cell":("53607a",.48,.25),
        "busbar":("637082",.54,.4), "sky":("658198",.57,.24),
        "service":("3a404b",.61,.36), "maple":("c39973",.04,.47),
        "wood-shadow":("5f493a",.02,.64), "light-wood":("e5bd93",.05,.44),
        "grass":("658537",.02,.87), "mulch":("655840",.0,.93),
        "chaparral":("4e5338",0,.88), "stone":("beb69f",.05,.74),
        "natural-pond":("496261",.37,.19), "vent":("171e27",.29,.38),
    })
    for i,c in enumerate(["1b261f","323b27","455134","51593a","656e49","536657"]):
        finishes["foliage"+str(i)]=(c,0,.85)
    for i,c in enumerate(("375160","425963","445864","4e5d61")):
        paint("arc-glass"+str(i),c,.65,.152,.65)
    paint("storefront","6d8896",.51,.13,.38)
    paint("light-strip","ffdfa5",.28,.44,light=1.35)

def ribs(s,r,d,z0,z1,start,end,step,key="anodised"):
    for a in circle(start,end,step)[:-1]:
        box(s,key,radial(a,r-.037*d,(z0+z1)/2),(.036,.11,z1-z0),a)
        box(s,"gasket",radial(a,r+.023*d,(z0+z1)/2),(.011,.014,z1-z0),a)

def glass(s,key,r,d,z0,z1,arc,n=6):
    # Thin curved IGUs with a single viewing surface, correct winding inside too.
    turn(s,key,[(r,z0),(r,z1)][::d],n,arc=arc)

def brise(s,r,d,z,arc):
    # Cantilevered white glass blades. Circular return, shadow gap, narrow
    # specular cap, sloping weathering face and mirrored underside.
    def blade(keys,rh):
        if d<0:
            rh=[rh[0]]+rh[:0:-1]
            keys=keys[::-1]
        section(s,keys,[(r+d*a,z+b) for a,b in rh],8,arc)
    blade(["frit-under","frit-tip","frit-tip","frit","frit","gill"],
          [(.035,-1.023),(3.026,-1.022),(3.048,-.994),(3.036,-.969),(.68,-.19),(.035,-.123)])
    blade(["gill","stainless","frit-under","recess"],
          [(-.084,-.988),(.169,-.975),(.31,-.708),(-.084,-.65)])
    blade(["recess","frit","frit","gill"],
          [(-.086,-.304),(.257,-.26),(.11,-.011),(-.086,-.011)])
    for a in circle(*arc,3)[:-1]:
        beam(s,"edge",radial(a,r+.69*d,z-.189),radial(a,r+d*3.03,z-.966),.021,.01)
    for j in range(5):
        glass(s,"gasket",r+d*.05,d,z-.642+j*.065,z-.613+j*.065,arc)
    glass(s,"stainless",r+d*.042,d,z-1.045,z-1.011,arc)
    glass(s,"edge",r+d*.012,d,z-.014,z+.038,arc)

def office(s,slot,door):
    arc=(-HALF/2,HALF/2)
    for r,d in ((RO,1),(RI,-1)):
        w=HALF*r
        for level in range(4):
            z=F*level
            high=z+F
            brise(s,r,d,high,arc)
            opening=door and level==0
            glasskey="storefront" if opening else "arc-glass"+str((3*level+slot+(d+1)//2)%4)
            glass(s,glasskey,r,d,z+.028,high-.02,arc,10)
            ribs(s,r,d,z,high-1.024,*arc,4 if opening else 1)
            if opening:
                for a in [-.012,-.001,.001,.012]:
                    rod(s,"chrome",radial(a,r+d*.084,.76),radial(a,r+d*.084,2.13),.024,10)
                glass(s,"gill",r+.008*d,d,z,z+.112,arc)
                glass(s,"anodised",r+.008*d,d,z+2.805,z+2.877,arc)
                for t in (-1,1):
                    drum(s,"stainless",.109,.01,.985,16,at=radial(t*.011,r+d*1.44,0),bevel=.023)
            # Visible zone behind the curtain wall. Keep only what the elevation needs.
            h0=high-1.014
            rin=r-5.7*d
            lo,hi=sorted((r-.028*d,rin))
            annulus(s,"soffit",lo,hi,h0,high,6,arc)
            glass(s,"wood-shadow" if (level+slot)%5==2 else "recess",rin,d,z,h0,arc)
            for t in (-1,1):
                rr=r-d*(2.54 if door else 3.54)
                radius=rr*HALF
                if not opening:
                    box(s,"screen" if (level+slot)%3 else "maple",
                        (t*radius*.245,-rin-.11*d,z+1.47),(radius*.33,.066,2.94),.0)
                for off in (1.125,3.79):
                    box(s,"light-strip",(t*radius*.218,-r+off*d,h0-.011),(w*.36,.045,.025))
            if not opening:
                drum(s,"precast",.218,z,h0,16,at=radial(-HALF/2,r-2.52*d,0))
                box(s,"oak",(0,-r+3.62*d,z+.753),(w*.76,1.18,.068))
                for t in (-.27,.27):
                    box(s,"soffit",(t*w,-r+3.62*d,z+.35),(.09,.69,.7))
                    box(s,"seal",(t*w,-r+3.70*d,z+1.079),(.63,.073,.394))
            glass(s,"reveal",r-.008*d,d,z,z+.055,arc)
    annulus(s,"recess",RI+5.69,RO-5.69,0,F*4,5,arc)

def cafe(s,opening):
    arc=(-HALF/2,HALF/2)
    w=HALF*MID
    for r,d in ((RI,-1),(RO,1)):
        brise(s,r,d,F*4,arc)
        # Fixed facade on the apron. The moving assembly follows a separate rail.
        if not opening or d==1:
            glass(s,"storefront",r-.11*d,d,.055,15.427,arc,10)
            ribs(s,r-.11*d,d,.01,15.43,*arc,1,"stainless")
        for x in ([] if opening and d<0 else [-.29,.29]):
            box(s,"stainless",(x,-r+.30*d,7.67),(.028,.39,15.34))
        for z in [.045,15.361]:
            glass(s,"stainless",r-.015*d,d,z,z+.086,arc)
        drum(s,"coping",.37,0,15.434,32,radial(-HALF/2,r-12.4*d,0))
    annulus(s,"paving",RI+.06,RO-.06,.002,.041,8,arc)
    annulus(s,"maple",RI+.045,RO-.045,15.436,16.446,10,arc)
    for i in range(24):
        r=RI+1.1+2.255*i
        box(s,"wood-shadow",(0,-r,15.427),(r*HALF,.042,.024))
        for t in [-1,1]:
            drum(s,"light-strip",.105,15.386,15.423,10,at=radial(t*HALF*.244,r,0))
    for i in range(9):
        r=RI+3.77+5.56*i
        for d in (-1,1):
            x=d*w*.238
            box(s,"light-wood",(x,-r,.784),(1.08,3.35,.09))
            for j in (-1,1):
                box(s,"maple",(x,-r+j*1.35,.39),(.77,.093,.737))
                box(s,"oak",(x+.83*j,-r,.46),(.4,2.99,.108))
                for k in (-1,1):
                    box(s,"wood-shadow",(x+.83*j,-r+k*1.16,.26),(.38,.11,.41))

def cafe_doors(parent):
    for d in (-1,1):
        s=skin()
        r=RI-.415
        a=28/r
        arc=(0,a) if d>0 else (-a,0)
        # Two 28 m wide, 16 m high moving leaves incl. roller housing.
        for i in range(5):
            b=arc[0]+i*a/5
            box(s,"chrome",radial(b,r,8),(.084,.184,16),b)
            box(s,"gasket",radial(b,r-.097,8),(.043,.022,16),b)
            for j in [-1,1]:
                box(s,"balustrade",radial(b,r+.244,8,j*.085),(.024,.533,15.8),b)
            for z in [1.2,4.37,8.2,12.47,15.27]:
                box(s,"stainless",radial(b,r+.13,z),(.176,.357,.103),b)
        for z,h in ((0,.135),(15.34,.66)):
            annulus(s,"chrome",r-.129,r+.285,z,z+h,36,arc)
        glass(s,"storefront",r,-1,.134,15.34,arc,38)
        finish(s,"caffe-macs-door-"+("left" if d<0 else "right"),parent,az=ENTRY,width=28,height=16)
    s=skin()
    for r in [RI-.58,RI-.36]:
        annulus(s,"gill",r-.045,r+.045,.011,.026,84,(ENTRY-.34,ENTRY+.34))
    finish(s,"door-rails",parent)

def roof(s,kind):
    # Two oppositely inclined solar fields flanking the clerestory.
    arc=(-HALF/2,HALF/2)
    annulus(s,"reveal",RI+.021,RO-.021,4*F-.008,EAVE-.27,8,arc)
    for r,d in ((RI,-1),(RO,1)):
        def rev(keys,points):
            if d<0:
                points=[points[0]]+points[:0:-1]
                keys=keys[::-1]
            section(s,keys,points,8,arc)
        rev(["reveal","frit","frit","flashing","gill","seal","gasket"],
            [(r-.81*d,4*F),(r+.015*d,4*F),(r+.015*d,EAVE-.048),
             (r-.115*d,EAVE),(r-.172*d,EAVE),(r-.23*d,EAVE-.164),(r-.81*d,EAVE-.164)])
        start=r-d*1.09
        stop=MID+d*5.026
        ztop=70*FT
        rev(["zinc","anodised","vent","service"],[(start,EAVE),(start,EAVE-.32),(stop,EAVE-.32),(stop,ztop)])
        def rz(u,t):
            return (start+(stop-start)*u,EAVE+(ztop-EAVE)*u+t)
        for a in [-HALF/2+.00014,HALF/2-.00014]:
            beam(s,"flashing",radial(a,*rz(0,.035)),radial(a,*rz(1,.035)),.04,.06)
        if kind=="light":
            # Transverse rooflights line up with the centre of the atria.
            for j in range(7):
                v=j/7
                r1,z1=rz(v,.041)
                r2,z2=rz((j+1)/7,.041)
                turn(s,"sky",[(r1,z1),(r2,z2)][::d],6,arc=arc)
                band(s,"anodised",r1,z1,.144,8,arc)
                turn(s,"flashing",[(r1,z1+.04),rz(v+.006,.081)][::d],8,arc=arc)
        else:
            # Individual module gaps and two silver cell busbars per panel.
            cols=7 if d>0 else 5
            for u in range(12):
                for j in range(cols):
                    a=arc[0]+j*HALF/cols
                    b=a+HALF/cols
                    p1=rz((u+.019)/12,.032)
                    p2=rz((u+.979)/12,.032)
                    key=["pv-a","pv-c","pv-b","pv-c","pv-a"][(j*13+u*17+kind)%5]
                    turn(s,key,[p1,p2][::d],2,arc=(a+.00009,b-.00009))
                    for k in [.333,.667]:
                        q=a+(b-a)*k
                        turn(s,"cell",[rz((u+.02)/12,.036),rz((u+.977)/12,.036)][::d],1,
                             arc=(q-.000019,q+.000019),smooth=False)
                turn(s,"busbar",[rz(u/12,.036),rz((u+.016)/12,.04)][::d],8,arc=arc)
            for j in range(cols):
                a=arc[0]+j*HALF/cols
                turn(s,"flashing",[rz(0,.042),rz(1,.042)][::d],1,arc=(a,a+.000128))
        # Dark ventilation slots run under the projecting central cap.
        r=MID+3.001*d
        glass(s,"vent",r,d,17.07,HIGH-.29,arc)
        for z in range(14):
            turn(s,"service",[(r,19.39+.206*z),(r+d*.128,19.47+.206*z)][::-d],6,arc=arc)
        for t in [-.5,0]:
            box(s,"zinc",radial(t*HALF,r+.18*d,20.18),(.126,.103,4.57),t*HALF)
    annulus(s,"zinc",MID-4.17,MID+4.17,HIGH-.343,HIGH-.115,8,arc)
    for d in [-1,1]:
        annulus(s,"coping",MID+d*4.136-.057,MID+d*4.136+.057,HIGH-.183,HIGH,8,arc)
    if kind==1:
        annulus(s,"vent",MID-3.66,MID+3.66,HIGH-.114,HIGH-.04,6,arc)
        for j in range(29):
            rr=MID-3.48+j*.247
            turn(s,"zinc",[(rr,HIGH-.035),(rr+.125,HIGH-.009)],5,arc=arc)
    else:
        turn(s,"sky",[(MID+3.8,HIGH-.082),(MID-3.8,HIGH-.082)],8,arc=arc)
        for j in range(5):
            a=arc[0]+j*HALF/5
            box(s,"anodised",radial(a,MID,HIGH-.058),(.039,7.728,.094),a)
        for j in range(4):
            r=MID-3.78+j*1.89
            turn(s,"flashing",[(r+.048,HIGH-.023),(r,HIGH-.023)],8,arc=arc)

def garden(root):
    parent=node("central-park",root)
    # Local v points from the orchard to the dining terrace, u crosses the lawn.
    cx,cy=-32,-9
    phi=-.491
    C,S=cos(phi),sin(phi)
    def local(v,u):
        return (cx+v*C-u*S,cy+v*S+u*C)
    def uv(x,y):
        return ((x-cx)*C+(y-cy)*S,(y-cy)*C-(x-cx)*S)
    s=skin()
    drum(s,"chaparral",RI+.04,0,.011,640)
    annulus(s,"granite",RI-.012,TERRACE,0,.013,832)
    annulus(s,"paving",RI-6.1,RI,.012,.024,640)
    for rr in [RI-5.25,RI-4.22,RI-3.21,RI-2.1,RI-.96,RO+.85,RO+2.01,RO+2.88]:
        turn(s,"soffit",[(rr+.026,.028),(rr,.028)],640)
    for k in range(8):
        a=k*pi/4
        for t in range(-8,9):
            drum(s,"anodised",.078,.014,.947,10,at=radial(a,RO+2.76,0,t*1.49),bevel=.014)
            drum(s,"led",.079,.83,.887,12,at=radial(a,RO+2.76,0,t*1.49))
        for d in [-1,1]:
            for q in range(16):
                az=a+d*(.031+q*.001)
                box(s,"drain",radial(az,RO+1.42,.026),(.037,2.46,.013),az)
    for i in range(520):
        a=i*tau/520
        beam(s,"soffit",radial(a,RO,.018),radial(a,TERRACE,.018),.011,.012)
        beam(s,"soffit",radial(a,RI-6.1,.028),radial(a,RI,.028),.015,.007)
    for r in [147,148]:
        annulus(s,"stone",r-1.61,r+1.61,.012,.04,420)
    finish(s,"park-and-promenades",parent)
    s=skin()
    # The round pond is near the north-west quadrant of the approved plan.
    pond=(54.5,62,0)
    drum(s,"mulch",32.52,.013,.078,176,pond)
    drum(s,"stone",30.61,.072,.129,176,pond,.047)
    drum(s,"natural-pond",28.26,.129,.167,176,pond)
    ring(s,"limestone",28.49,.216,.155,224,8,pond)
    for i in range(12):
        r=29+i*.243
        ring(s,"granite",r,.134,.039,160,6,pond)
    for i in range(72):
        a=i*tau/72
        box(s,"soffit",(pond[0]+30.2*cos(a),pond[1]+30.2*sin(a),.151),(.041,3.13,.032),a+pi/2)
    finish(s,"circular-pond",parent)
    s=skin()
    lawn=[(-12,-23),(18,-35),(112,-36),(138,-27),(146,-13),(146,9),(139,30),(117,38),(59,39),(2,34),(-12,26)]
    lawn=curve([lawn[-1]]+lawn+[lawn[0],lawn[1]],8)[8:-9]
    prism(s,"grass",[local(*p) for p in lawn],.016,.035)
    paths=[]
    def path(points,w,key="stone",curved=True):
        pts=curve(points) if curved else points
        ribbon(s,key,pts,w,.074+.001*len(paths))
        paths.append((pts,w))
    for i in range(8):
        a=i*pi/4
        path([radial(a,j,0)[:2] for j in [147,171.1]],4.88,"paving",False)
    path([(-152,0),(-120,1),(-88,-19),(-76,-30),(-63,-46),(-54,-88),(0,-147)],3.7)
    path([(-120,1),(-97,43),(-74,89),(-36,100),(11,81),(22,49),(49,25),(98,21),(147,0)],3.25)
    path([(-104,-104),(-99,-74),(-76,-30),(-46,23),(-30,66),(-15,96),(0,147)],3.18)
    path([(-104,104),(-73,77),(-45,80),(-12,116),(47,113),(100,72),(104,30),(92,-23),(114,-62),(145,-48)],2.75)
    path([(104,104),(94,75),(93,49),(72,22),(25,20),(-31,43),(-72,35),(-86,15)],2.71)
    path([(-54,-88),(-3,-77),(35,-86),(69,-106),(100,-104)],2.63)
    path([(-35,39),(-13,23),(22,7),(76,-18),(103,-53),(88,-86),(69,-106)],3.76,"paving")
    path([(103,-53),(139,-96)],4.38,"paving")
    path([(-61,-56),(-49,-30),(-56,-14),(-69,-9),(-79,5)],1.77)
    path([(-128,-74),(-109,-49),(-88,-19),(-86,15),(-74,32)],3.47)
    # Broad restaurant apron with table rows and groves framing the entrance.
    annulus(s,"paving",131,RI-.07,.026,.158,100,(.506,1.062))
    for a in circle(.524,1.043,37):
        beam(s,"granite",radial(a,131,.164),radial(a,RI,.164),.04,.008)
    for j in range(11):
        r=131+j*4
        turn(s,"granite",[(r+.037,.165),(r,.165)],112,arc=(.506,1.062))
    for j in range(5):
        r=143+j*5.45
        for k in range(13):
            if k in [3,8] or (j==4 and k in [5,6,7]): continue
            a=.552+k*.0386
            box(s,"maple",radial(a,r,1),(4.3,.99,.095),a)
            for m in [-1,1]:
                box(s,"oak",radial(a,r+m*.865,.61),(4.25,.415,.11),a)
                for t in [-1.41,1.41]:
                    box(s,"soffit",radial(a,r+m*.743,.349,t),(.071,.39,.455),a)
                box(s,"soffit",radial(a,r,.531,m*1.56),(.14,.94,.814),a)
    finish(s,"courtyard-paths-lawn-and-tables",parent)
    pavilions=[(-52,-78,.27),(-32,76,-.02),(133,-54,-.29)]
    s=skin()
    for x,y,a in pavilions:
        for u in [-12,11]:
            for v in [-7,7]:
                p=(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),0)
                drum(s,"anodised",.22,.018,6.07,20,p)
        box(s,"vision",(x,y,2.984),(26.62,16.22,5.932),a)
        for k in range(15):
            box(s,"granite",(x+2*k*cos(a)-14*cos(a),y+2*k*sin(a)-14*sin(a),6.38),(.03,21,.02),a)
        box(s,"flashing",(x,y,6.396),(5.3,3.32,.17),a)
        box(s,"spandrel",(x,y,6.495),(4.85,2.94,.09),a)
        for z,w,h,mat in [(5.92,0,.15,"maple"),(6.154,1.46,.352,"coping"),(6.348,.85,.063,"ceramic-white")]:
            box(s,mat,(x,y,z),(30+w,21+w,h),a,.033)
        for j in range(-7,8):
            for d in [-1,1]:
                box(s,"anodised",(x+1.89*j*cos(a)-d*8.139*sin(a),y+1.89*j*sin(a)+d*8.139*cos(a),2.96),(.06,.094,5.87),a)
    finish(s,"garden-pavilions",parent)
    # Six curved ribbon vaults running in parallel across the stage.
    s=skin()
    drum(s,"reveal",14.4,.037,.58,108,bevel=.051)
    for j,c in enumerate(["6eae4a","f6cc2e","eb782d","d93940","9d4796","268ec7"]):
        mat="rainbow"+str(j)
        paint(mat,c,.08,.38)
        x=-4.8+1.65*j
        rings=[]
        for theta in circle(0,pi,76):
            rings.append([(x+u,r*cos(theta),.587+r*sin(theta)) for u,r in [(-.81,10.25),(.81,10.25),(.81,11.32),(-.81,11.32)]])
        loft(s,mat,rings,smooth=False,caps=True)
    finish(s,"rainbow-stage",parent,(cx,cy,0),phi)
    # Orchard rows follow the stage. Other clusters avoid the path network.
    stream=[512]
    def rand(lo=0,hi=1): return sample(stream,lo,hi)
    trees=[]
    def near(x,y):
        return min((x-a)**2+(y-b)**2 for a,b,_,_,_,_ in trees)<16 if trees else False
    for j in range(10):
        radius=23+j*8.1
        for a in circle(-1.07,.975,round(radius*.29)):
            x,y=local(-radius*cos(a),radius*sin(a))
            if hypot(x,y)>142 or a<-.68 and j>3: continue
            if any(hypot(x-p,y-q)<w*.6+1.7 for line,w in paths for p,q in line):continue
            trees.append((x,y,.03,rand(4.58,6.54),rand(0,tau),False))
    for i in range(5600):
        a=rand(0,tau)
        r=165*sqrt(rand())
        x,y=r*cos(a),r*sin(a)
        v,u=uv(x,y)
        if -17<v<145 and -32<u<32 or x<cx and x>-119 and -50<y<63:continue
        if hypot(x-54.5,y-62)<33.84 or abs(r-147.5)<3.45 or r>125 and -.07<atan2(y,x)+.94<.51:continue
        if any(abs(x-p)<15 and abs(y-q)<10.5 for p,q,_ in pavilions):continue
        if any(abs(x-p)<w+1 and hypot(x-p,y-q)<w*.5+1.28 for line,w in paths for p,q in line) or near(x,y):continue
        trees.append((x,y,.032,rand(3.71,11.45) if r>151 else rand(5.05,16.4),rand(0,tau),rand()<.149))
        if len(trees)>=930: break
    grove(node("orchards-and-groves",parent),trees)
    print("GARDEN",len(trees))

def build(root):
    palette()
    root["innerRadius"]=RI
    root["outerRadius"]=RO
    root["eaveHeight"]=EAVE
    root["storeyPitch"]=F
    root["clerestoryHeight"]=HIGH
    shell=node("continuous-curtain-wall",root)
    canopy=node("solar-fields-and-rooflights",root)
    hall=node("caffe-macs",root)
    # 104 structural arcs split into two glazing modules each.
    parts={}
    for j in range(208):
        a=(j+.5)*HALF
        atrium=abs(j+0.5-26)<8
        door=abs((j+.5+13)%26-13)<2 or abs(j+.5-26) in [8.5,9.5]
        opening=abs(j+.5-26)<5
        kind=("doorway" if opening else "cafe") if atrium else "lobby" if door else j%4
        parent=hall if atrium else shell
        if kind not in parts:
            s=skin()
            if atrium: cafe(s,opening)
            else: office(s,j%4,door)
            parts[kind]=finish(s,"dining-hall" if atrium else "entrance" if door else "office-module",parent,az=a)
        else:
            repeat(parts[kind],parent,az=a)
        sky="light" if j%26 in [0,25] else 1 if j%3==0 else 2
        key="PV"+str(sky)
        if key not in parts:
            s=skin()
            roof(s,sky)
            parts[key]=finish(s,"skylight" if sky=="light" else "photovoltaic-bays",canopy,az=a)
        else: repeat(parts[key],canopy,az=a)
    cafe_doors(hall)
    garden(root)
