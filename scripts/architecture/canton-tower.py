"""Canton Tower, built form. Metres. X east, Y north, Z up.
The site origin is the core axis. Rotation, eccentricity and tube sizes are
kept separate so that survey-grade intermediate rings can be fitted later.
"""
HEIGHT=600
AERIAL=454
WAIST=278.8
END=450
GRID=24
STEP=tau/GRID
SLOPE=radians(15.5)
AZ=radians(-44)
MAST_ANGLE=radians(18)
OFFSET=radians(1.7)
AREAS=[('A',[.1,6.8,12,17.2,22.4,27.6,32.8]),
       ('B',[84.8,90,95.2,100.4,105.6,110.8,116,121.2]),
       ('C',[147.2,152.4,157.6,162.8,168]),
       ('D',[334.4,339.6,344.8,350,355.2]),
       ('E',[376,381.2,386.4,391.6,396.8,402,407.2,412.4,417.6,422.8,
             428,433.2,438.4,443.6])]
K=[81189]
UP=Vector((0,0,1))
def palette():
    finishes.update({
        "chalk":("f1efeb",.379,.303),"milk":("e9e6de",.366,.284),
        "shell":("ebe7df",.44,.254),"stone-white":("edede7",.209,.462),
        "pipe":("d9d7d1",.334,.335),"weld":("bdbdbc",.53,.348),
        "scallop":("ced1d0",.493,.278),"plate":("c1c3c2",.531,.303),
        "bridge":("858a8a",.661,.319),"gunmetal":("535a5c",.634,.277),
        "wiper":("242e39",.429,.31),"rib":("a0a29f",.697,.382),
        "slate":("515861",.624,.274),"slab":("9e9d96",.321,.403),
        "access":("85867f",.224,.421),"vault":("787e81",.33,.431),
        "case":("c3c4be",.179,.507),"rail":("b3b5ad",.799,.285),
        "niche":("24323d",.417,.349),"cable":("3f4446",.563,.315),
        "sealed":("5d6565",.548,.273),"glaze":("587580",.59,.156),
        "core-vent":("484643",.268,.56),"track-bed":("5e5956",.51,.447),
        "signal":("d24935",.35,.25),"watch":("ac3e32",.473,.252),
        "matt-white":("f3f1ee",.323,.401),"glass-ring":("96b8c3",.419,.169),
        "gum":("10151c",.09,.531),"walk":("adaba5",.121,.695),
        "core":("c6c1b9",.108,.61),"keel":("3c4646",.538,.344),
        "styrene":("ddd8cb",.324,.322),"carbon-glass":("25313c",.51,.133),
        "fairing":("d9d4c9",.238,.358),"entry":("406170",.484,.132),
        "round-seat":("59555b",.27,.39),"turnstile":("acafac",.659,.352),
        "podium":("d2ccc3",.122,.534),"reflector":("ccdbdc",.372,.241),
        "screen":("434e53",.37,.294),"blackout":("363b3c",.492,.421),
        "stipple":("575959",.33,.576),"rust":("ad5128",.333,.268),
    })
    for i,key in enumerate(["3b545d","435f67","48636f","4f6b71","59757d","718892"]):
        paint("night"+str(i),key,.636,.165)
    for i,key in enumerate(["a4a09a","999891","94908a","a09e98"]):
        paint("ash"+str(i),key,.232,.524)
    paint("beacon","fc3318",.2,.305,light=1.24)
    paint("opal","fff1d7",.134,.212,light=.704)
    paint("highlight","fff4e5",.157,.3,light=1.448)
    paint("wayfinding","ffd782",.33,.277,light=.33)
    paint("tram-window","89b2c4",.429,.112,.453)
    paint("handrail-glass","90acba",.586,.108,.329)
    paint("display","758f97",.465,.123,.413)

def hr(pt,z):
    return Vector((pt[0],pt[1],z))

def flat(p):return hr(p,0)
def xy(x,y,z=0):return Vector((x,y,z))
def dir2(a):return xy(cos(a),sin(a))
def out(p):return flat(p).normalized()
def rot(p,theta):
    x,y,z=p
    return xy(cos(theta)*x-sin(theta)*y,sin(theta)*x+cos(theta)*y,z)
def between(p,q,t):return Vector(p).lerp(Vector(q),t)
def slope(z):return min(1,max(0,(z+10)/460))
def interp(values,z):
    for (a,x),(b,y) in zip(values,values[1:]):
        if z<b:return x+(y-x)*max(0,(z-a)/(b-a))
    return values[-1][1]

# A ruled interpolation of just the two end ellipses would miss the
# published 27.5 x 20.65 m throat. Fit both radii through all three
# control sections, giving the tangent zero slope at the waist.
def section_at(z):
    t=(z-WAIST)/((WAIST+10) if z<=WAIST else (END-WAIST))
    w,h=(40,30) if t<=0 else (27,20.25)
    a=sqrt(13.75**2+(w*w-13.75**2)*t*t)
    b=sqrt(10.325**2+(h*h-10.325**2)*t*t)
    base=acos(13.75/40)
    angle=base+atan2(t*sqrt(w*w-13.75**2),13.75)
    theta=angle+(radians(135)-base-acos(13.75/27))*slope(z)
    return a,b,AZ-theta/3

def ecc(z):
    # Eccentric lower floors taper into the tighter space around the stairs.
    t=(WAIST-z)/(WAIST+10)
    k=t*(.32+.68*abs(t))
    return xy(6.374*k,-7.91*k)

def frame(z,a,inside=0):
    w,h,alpha=section_at(z)
    # The end ellipse is unoriented: +135 and -45 degrees span
    # the same major axis. Follow the visible columns separately, preserving
    # the handedness of the pipework when seen looking up from the south.
    a+=2*(alpha-AZ)
    return rot(xy((w-inside)*cos(a),(h-inside)*sin(a),z),alpha)+ecc(z)

def cwall(z,a,r=0):
    return rot(xy((8.5+r)*cos(a),(7+r)*sin(a),z),pi/2+MAST_ANGLE)

def oval_at(z,phi,inset=0):
    w,h,a=section_at(z)
    u=phi-a
    r=1/sqrt((cos(u)/(w-inset))**2+(sin(u)/(h-inset))**2)
    return xy(r*cos(phi),r*sin(phi),z)+ecc(z)

def rise(p):
    return (p.x*.479-p.y*.87781)*sin(SLOPE)/cos(SLOPE)

def hit(z,a):
    # Intersect the individual column centreline with the inclined plane.
    alt=z
    c=ecc(z)
    for j in range(5):
        p=frame(alt,a)
        alt=z+rise(p-c)
    return frame(alt,a)

def node_row():
    weights=[8.16+4.53*((i-27.3)/27.3)**2 for i in range(46)]
    return [450*sum(weights[:i])/sum(weights) for i in range(1,47)]
LEVELS=node_row()
def pillar(z):return 1-.4*slope(z)
def strut(z):return .425-.075*slope(z)
def decknode(z,a):
    p=hit(z,a)
    return p-out(p-ecc(p.z))*(pillar(p.z)+.686)

# Assembly: exoskeleton
def exoskeleton(root):
    palette()
    root["height"]=HEIGHT
    root["ellipses"]=[-10,80,60,WAIST,27.5,20.65,450,54,40.5]
    root["levels"]=LEVELS
    root["core_axes"]=[17,14]
    root["columns"]=GRID
    root["hoops"]=len(LEVELS)
    cage=node("oblique-exoskeleton",root)
    columns,rings,struts,seats,lights,cables,fillets,feet=[skin() for _ in range(8)]
    # A run of circular tubes through every measured section, with separate
    # splice beads. Ring planes slope down to the river and do not coincide
    # with the horizontal levels of the observation rooms.
    angles=[OFFSET+j*STEP for j in range(GRID)]
    nodes=[[hit(z,a) for a in angles] for z in LEVELS]
    for j,a in enumerate(angles):
        base=frame(.341,a)
        pts=[base]
        drum(feet,"slab",1.493,.042,.291,40,flat(base),.034)
        drum(feet,"plate",1.336,.263,.417,44,flat(base),.036)
        drum(feet,"chalk",1.121,.361,.817,44,flat(base),.053)
        for l in range(16):
            p=flat(base)+dir2(l*tau/16)*1.213
            drum(feet,"weld",.084,.402,.479,8,p)
            drum(feet,"steel",.058,.469,.536,6,p)
        for row in nodes:
            last=pts[-1].z
            h=row[j].z
            pts.extend([frame(last+(h-last)*t,a) for t in (1/3,2/3)])
            pts.append(row[j])
        tip=frame(pts[-1].z+.581,a)
        pts.append(tip)
        tube(columns,"chalk",pts,[pillar(p.z) for p in pts],44)
        oval(columns,"shell",tip,(.602,.602,.313),32,8)
        for k in range(1,len(pts)-1):
            p=pts[k]
            r=pillar(p.z)
            d=(pts[k+1]-pts[k-1]).normalized()
            rod(fillets,"weld",p-d*.015,p+d*.015,r+.012,32)
            if k%3==0:
                rod(fillets,"pipe",p-d*.512,p-d*.394,r+.013,36)
                rod(fillets,"pipe",p+d*.444,p+d*.517,r+.014,36)
        for k,level in enumerate(LEVELS):
            p=nodes[k][j]
            u=out(p-ecc(p.z))
            v=xy(-u.y,u.x)
            t=pillar(p.z)
            q=p-u*(t+.686)
            # The ring sits inboard on a short corbel. A web and flange
            # meet the shell. The diagonal lands directly on the column.
            beam(seats,"shell",p-u*(t-.134),q,.771,.428)
            beam(seats,"weld",p-u*(t-.01)+UP*.215,q+UP*.215,.824,.073)
            beam(seats,"pipe",q-UP*.112,p-u*(t-.097)-UP*.769,.198,.268)
            rod(seats,"scallop",q-v*.31,q+v*.31,.429,16)
            if k>0:
                prev=nodes[k-1][j-1]
            else:
                prev=frame(.608,angles[j-1])
            span=(p-prev).length
            axis=(p-prev)/span
            r=strut(p.z)
            rod(struts,"milk",prev,p,r,23)
            for sign in (-1,1):
                anchor=prev if sign==1 else p
                start=anchor+axis*sign*min(.281*span,t*1.439+.168)
                rod(fillets,"weld",start-axis*.029,start+axis*.029,r+.017,20)
            # Gasketed uplights and service trays sit on the inside of
            # each node and leave the outer column silhouette continuous.
            if k%2==0 or k>39:
                mount=q-u*(.223 if 219<p.z<325 else .536)
                beam(lights,"gunmetal",q,mount,.121,.135)
                beam(lights,"gunmetal",mount-v*.484,mount+v*.484,.354,.291)
                beam(lights,"opal",mount-v*.415+UP*.128,mount+v*.415+UP*.128,.214,.06)
                for sign in (-1,1):
                    pos=mount+v*sign*.457
                    rod(lights,"plate",pos-u*.14,pos-u*.228,.071,8)
            if k and j%3==0 and (p.z<216 or p.z>327):
                old=nodes[k-1][j]
                o=out(old-ecc(old.z))
                rod(cables,"bridge",q-u*.486,old-o*(pillar(old.z)+1.172),.042,8)
        if j%3==0:
            pos=tip+UP*.336
            drum(lights,"weld",.193,-.257,.072,12,pos)
            drum(lights,"beacon",.126,.039,.259,12,pos,.042)
    for k,z in enumerate(LEVELS):
        path=[]
        for j,a in enumerate(angles):
            for l in range(5):
                path.append(decknode(z,a+STEP*l/5))
        tube(rings,"pipe",path+[path[0]],.4,24,False)
        for j,q in enumerate(path[::5]):
            if j%3:continue
            v=(path[(j*5+1)%len(path)]-path[j*5-1]).normalized()
            rod(fillets,"weld",q+v*.667,q+v*.717,.412,21)
    for s,name in [(columns,"twenty-four-tapered-tubes"),(rings,"forty-six-inclined-rings"),
                (struts,"diagonal-tube-lattice"),(seats,"cantilever-ring-seats"),
                (lights,"cove-lights"),(fillets,"splices-and-collars"),
                (cables,"inboard-cabling"),(feet,"anchor-bolt-cages")]:
        finish(s,name,cage)

# Assembly: rooms
def tower_core(parent):
    s,vent,glazing,lintels,joints=[skin() for i in range(5)]
    # Continuous 17 by 14 m reinforced core set at 18 degrees west of
    # north. Twin observation lifts face north. Glazing is inset between
    # the upstands at each end of the concrete lift shaft.
    for j in range(80):
        a,b=tau*j/80,tau*(j+1)/80
        lift=j in (0,1,2,77,78,79,38,39,40,41)
        if lift:
            lo,hi=cwall(.092,a,-.136),cwall(449.312,a,-.136)
            beam(lintels,"wiper",lo,hi,.143,.16)
            beam(lintels,"reflector",cwall(.1,a,.009),cwall(449.488,a,.009),.074,.071)
        for k in range(88):
            h=max(.1,1.6+5.2*(k-1))
            t=min(449.52,1.6+5.2*k)
            if h>t:continue
            if lift:
                key="night"+str((j+k)%3)
                p,q=cwall(h,a,-.08),cwall(h,b,-.08)
                v,w=cwall(t,a,-.08),cwall(t,b,-.08)
                beam(lintels,"slate",p,q,.211,.105)
            else:
                key="ash"+str((5*j+k//3)%4)
                p,q,v,w=cwall(h,a),cwall(h,b),cwall(t,a),cwall(t,b)
            solid(glazing if lift else s,key,[p,q,w,v],True)
            if j in [4,5,15,24,25,45,56,66,67] and k%2:
                x,y=cwall(h+1.432,a,.021),cwall(h+1.432,b,.021)
                u,r=cwall(h+3.289,a,.019),cwall(h+3.289,b,.019)
                checker(vent,"core-vent",[x,y,r,u])
                for n in range(7):
                    beam(vent,"keel",between(x,u,n/7),between(y,r,n/7),.071,.042)
            if not lift and j%5==0 and k<86:
                beam(joints,"access",p,v,.026,.029)
            if not lift and (t<=166 or t>=334):
                beam(joints,"access",p,q,.032,.051)
        if j in (3,38,42,77):
            beam(lintels,"case",cwall(.139,a),cwall(449.593,a),.26,.342)
    solid(s,"vault",[cwall(449.38,a) for a in circle(0,tau,80)[:-1]])
    for m,name in [(s,"offset-elliptical-core"),(glazing,"panoramic-lift-slots"),
                 (vent,"ventilation-grilles"),(joints,"formwork-joints"),(lintels,"shaft-guides")]:
        finish(m,name,parent)

def floors(group,code,elevations):
    s,panes,frames,braces,rays,slabs,edge,signs=[skin() for i in range(8)]
    def pane(z,a,inset=0):
        # Estimate the setback behind the ring. The upper two floors of
        # each zone receive a slightly different depth for the terrace.
        d=interp([(0,4.629),(84,3.998),(147,3.413),(166,3.126),
                  (334.4,2.383),(355,2.562),(377,2.706),(443.6,2.913)],z)
        return oval_at(z,a,d+inset)
    bays={"A":72,"B":56,"C":48,"D":36,"E":48}[code]
    for band,(bottom,top) in enumerate(zip(elevations,elevations[1:])):
        name="night"+str(int(sample(K,0,5)))
        cap=1.488 if code in "AB" else 1.169
        if code=="E" and bottom>=422:cap=.939
        if code=="A" and band==0:cap=.838
        if top==121.2 or top==173.2:cap=2.334
        solid(slabs,"vault",[pane(bottom,STEP*i/4,-.18) for i in range(96)][::-1])
        solid(slabs,"slab",[pane(bottom+.318,STEP*i/4,-.23) for i in range(96)])
        for j in range(bays):
            a,b=j*tau/bays,(j+1)*tau/bays
            start=bottom+cap
            mid=(a+b)*.5
            p,q=pane(start,a),pane(start,b)
            v,w=pane(top,a),pane(top,b)
            band_key="night"+str(int(sample(K,0,6))) if j%4!=1 else name
            if code=="A" and band==0:band_key="display"
            if top in (162.8,173.2,121.2,381.2,386.4):band_key="night1"
            for lo,hi in [(a,mid),(mid,b)]:
                x,y=pane(start,lo),pane(start,hi)
                t,u=pane(top,lo),pane(top,hi)
                checker(panes,band_key,[x,y,u,t])
                beam(frames,"wiper",x,t,.066,.087)
            # A zigzag facade behind the white lattice. Small drips and
            # concealed gasket bands separate the spandrels from the glass.
            for h,t,key,d in [(bottom,bottom+.278,"slate",-.119),
                (bottom+.278,start-.086,"case",-.125),(start-.086,start,"wiper",-.107)]:
                a0,b0,a1,b1=pane(h,a,d),pane(h,b,d),pane(t,a,d),pane(t,b,d)
                checker(s,key,[a0,b0,b1,a1])
                if key=="case":
                    beam(frames,"gunmetal",a0,a1,.024,.036)
                    beam(frames,"seam",between(a0,b0,.5),between(a1,b1,.5),.019,.018)
                if key=="slate":
                    beam(edge,"plate",a0,b0,.155,.107)
            m=pane(start,mid,-.065)
            for t in [pane(top,a,-.08),pane(top,b,-.08)]:
                beam(braces,"rib",m,t,.124,.163)
                rod(frames,"steel",m+out(m)*.09,t+out(t)*.09,.029,6)
            if j%3==1:
                rod(frames,"rail",p,q,.053,8)
            if code=="A" and band==0:
                beam(signs,"gunmetal",pane(.118,a),pane(.118,a)+UP*6.569,.212,.277)
                for z in (3.125,5.781):
                    beam(signs,"cable",pane(z,a),pane(z,b),.181,.128)
                if j%4==2:
                    beam(signs,"opal",pane(3.924,a,.419),pane(3.924,b,.419),.137,.15)
                x,y=pane(.201,a,2.53),pane(.201,b,2.53)
                checker(signs,"entry",[x,y,y+UP*6.932,x+UP*6.932])
        if bottom<1:continue
        for j in range(GRID):
            a=OFFSET+j*STEP
            p=frame(bottom+.138,a)
            q=cwall(bottom+.138,atan2(p.y,p.x)-pi/2-MAST_ANGLE)
            end=p-out(p-ecc(bottom))*pillar(bottom)*.63
            for h,w,key in [(0,.411,"bridge"),(-.276,.377,"plate"),(.281,.373,"case")]:
                beam(rays,key,end+UP*h,q+UP*h,w,.504 if h==0 else .086)
            rod(rays,"rail",end+UP*.345,end-UP*.342,.135,10)
            if band==0:
                beam(rays,"slate",end-UP*.49,q-UP*.49,.471,.991)
                beam(rays,"plate",end-UP*.991,q-UP*.991,.677,.094)
                d=frame(bottom,a+STEP)
                beam(rays,"gunmetal",p,d,.327,.415)
    h=elevations[-1]
    solid(slabs,"access",[pane(h,tau*i/bays,-.323) for i in range(bays)])
    for j in range(bays):
        a,b=tau*j/bays,tau*(j+1)/bays
        p,q=pane(h,a,-.319),pane(h,b,-.319)
        beam(edge,"slab",p,q,.685,.489)
        beam(edge,"scallop",p+UP*.289,q+UP*.289,.761,.123)
        beam(frames,"plate",p,p+UP*1.312,.068,.082)
        beam(frames,"steel",p+UP*1.347,q+UP*1.347,.066,.068)
        for n in range(3):
            z=UP*(.471+n*.28)
            rod(frames,"rail",p+z,q+z,.021,6)
    if code=="E":
        # Cantilevered glass boxes project beyond the facade on F107/F108.
        for angle in (pi/2-.426,pi/2+.468,pi+.296,-1.54):
            a=dir2(angle)
            v=dir2(angle+pi*.5)
            p=pane(428.123,angle,-1.302)
            q=p+a*4.584
            for z in (-.085,3.035):
                box(edge,"gunmetal",p+a*1.067+UP*z,(7.046,3.659,.27),angle,bevel=.091)
                box(panes,"glass-ring",p+a*1.622+UP*(z+.187),(5.856,3.177,.121),angle,bevel=.097)
            for t in [-1,1]:
                r=q+v*1.749*t
                beam(frames,"steel",r,r+UP*3.023,.181,.184)
                beam(frames,"bridge",r-UP*.13,p-a*1.93+v*(1.749*t)-UP*2.832,.219,.273)
                checker(panes,"tram-window",[r,r+UP*3.038,r+UP*3.038-a*5.802,r-a*5.802])
            checker(panes,"tram-window",[q-v*1.75,q+v*1.75,q+v*1.75+UP*3.027,q-v*1.75+UP*3.027])
    for part,key in [(s,"fascia"),(panes,"insulated-panels"),(frames,"glazing-bars"),
                  (braces,"inverted-triangle-mullions"),(rays,"radial-girders"),
                  (slabs,"floor-decks"),(edge,"balcony-edges"),(signs,"foyer")]:
        if part["f"]:finish(part,"zone-"+code+"-"+key,group)

def rooms(root):
    palette()
    K[0]=34189
    tower_core(root)
    for code,zones in AREAS:
        family=node("functional-floors-"+code,root,levels=zones)
        floors(family,code,zones)

# Assembly: skywalk
def skywalk(root):
    palette()
    tread,rail,below,bracing,mesh,links=[skin() for i in range(6)]
    # 32 rises of 5.2 m, each split into two 17-step flights and curved
    # landings around the concrete core. The exact landing angles are
    # interpolated. The 1,088 individual treads rise a total of 166.4 m.
    step=5.2/34
    sector=tau*18/64
    pitch=.04478
    group=node("spiral-skywalk",root,steps=1088,entry=168,exit=334.4)
    def path(a,h,d):
        p=cwall(h,a)
        return p+out(p)*d
    def gallery(a,b,h,t,steps,i):
        p,q=path(a,h,.08),path(a,h,1.167)
        u,v=path(b,t,.08),path(b,t,1.167)
        y=UP*(t-h)
        if steps:
            # Inner stanchion, steel nosing and transparent centre panel.
            q0=q+UP*.025
            beam(tread,"rail",p,q,.074,.064)
            beam(tread,"stipple",u-y,v-y,.071,.054)
            beam(tread,"rib",q,v-y,.117,.083)
            beam(below,"slab",q0,q0-UP*(step+.069),.118,.075)
            checker(mesh,"handrail-glass",[p,q,v-y,u-y])
            beam(tread,"weld",p+.026*UP,q+.026*UP,.031,.027)
        else:
            checker(tread,"plate",[p,q,v,u])
            beam(tread,"rail",p,q,.034,.029)
        for x,z in [(p,u),(q,v)]:
            beam(below,"bridge",x-UP*.11,z-UP*.11,.127,.226)
            if i%3==0 or steps and i==16:
                beam(rail,"steel",x-UP*.144,x+UP*1.175,.056,.049)
            rod(rail,"rail",x+UP*1.178,z+UP*1.178,.048,8)
        for dz in [.293,.73]:
            rod(rail,"rib",q+UP*dz,v+UP*dz,.017,6)
        if i%4==0:
            beam(below,"gunmetal",q-UP*.107,p-UP*.91,.097,.086)
            beam(links,"weld",p-.16*out(p),p+UP*.041,.151,.122)
        checker(mesh,"handrail-glass",[q,v,v+UP*1.096,q+UP*1.096])
    for k in range(64):
        base=.206+k*sector
        h=168+2.6*k
        for i in range(17):
            a=base+pitch*i
            gallery(a,a+pitch,h+i*step,h+(i+1)*step,True,i)
        for i in range(14):
            a=base+17*pitch
            d=(sector-17*pitch)/14
            gallery(a+d*i,a+d*(i+1),h+2.6,h+2.6,False,i)
    for h in [204.4,230.4,272.,303.2]:
        # Radial trusses are interrupted at the stair opening. Their inside
        # flanges follow the core, with an annular service path above.
        az=.206+(h-168)/2.6*sector
        for j in range(24):
            a=OFFSET+j*STEP
            end=frame(h,a)
            end-=out(end-ecc(h))*(pillar(h)+.219)
            p=atan2(end.y,end.x)-pi/2-MAST_ANGLE
            start=cwall(h,p,.061)
            trim=1.329 if cos(p-az+1.51)>.039 else 0
            start+=out(start)*trim
            if (start-end).length<.581:continue
            beam(bracing,"plate",start,end,.28,.254)
            beam(bracing,"bridge",start-.733*UP,end-.733*UP,.2,.173)
            beam(bracing,"bridge",start,end-.719*UP,.154,.161)
            beam(bracing,"rib",end,start-.719*UP,.141,.151)
    for k in range(128):
        a,b=k*tau/128,(k+1)*tau/128
        for h in [168,334.4]:
            p,q=path(a,h,.164),path(a,h,1.26)
            r,v=path(b,h,1.26),path(b,h,.164)
            if h==334.4 and abs(a-.206)<.212:continue
            checker(below,"plate",[p,q,r,v])
            beam(links,"slate",q,r,.194,.18)
    for s,name in [(tread,"individual-sky-stairs"),(rail,"wrapped-handrails"),(below,"stair-carriages"),
               (bracing,"radial-link-trusses"),(mesh,"glass-step-inserts"),(links,"landing-brackets")]:
        finish(s,name,group)

# Assembly: roof_deck
def bubble():
    s=skin()
    # One linked 3.2 m gondola, level even above an inclined rail. The
    # tangent frame at each bogie is independent of the passenger cabin.
    def lat(a,d=1.6):return (d*cos(a),d*sin(a))
    for a,b,key in [(-.971,-.76,"signal"),(-.76,.548,"tram-window"),
                    (.548,.638,"red"),(.638,.799,"signal"),(.799,1.207,"matt-white")]:
        turn(s,key,[lat(p) for p in circle(a,b,13)],52)
    drum(s,"red",.951,-1.346,-1.214,40,bevel=.057)
    drum(s,"bridge",.682,-1.463,-1.331,36,bevel=.026)
    drum(s,"track-bed",.512,-1.548,-1.448,28)
    drum(s,"matt-white",.588,1.429,1.503,40,bevel=.026)
    drum(s,"sealed",.496,1.497,1.542,40,bevel=.019)
    for i in range(-4,5):
        beam(s,"bridge",(-.29,.076*i,1.552),(.29,.076*i,1.552),.055,.027)
    for a,key,r in [(-.76,"steel",.036),(-.681,"slate",.027),(-.423,"signal",.034),
                    (.473,"slate",.033),(.604,"steel",.034),(.802,"opal",.029),
                    (.993,"weld",.027)]:
        radius,z=lat(a)
        ring(s,key,radius,z,r,52,8)
    for j in range(10):
        a=j*tau/10
        path=[radial(a,*lat(p,1.594)) for p in circle(-.797,.653,16)]
        tube(s,"red" if j in [0,4,5,6] else "rib",path,.046 if j%5==0 else .033,9)
    drum(s,"track-bed",1.037,-1.171,-1.083,36,bevel=.036)
    for k in (0,pi):
        for j in range(2):
            u=dir2(k)
            v=dir2(k+pi/2)
            p=u*(.312-.623*j)+v*.847
            box(s,"gum",p-UP*.882,(.527,.387,.559),k,.051)
            box(s,"round-seat",p-UP*.58,(.556,.578,.157),k,.059)
            box(s,"round-seat",p+v*.239-UP*.302,(.556,.143,.641),k,.06)
        for i in (-1,1):
            a=k+.462*i
            tube(s,"signal",[radial(a,*lat(t,1.603)) for t in circle(-.763,.74,16)],.039,9)
        rod(s,"steel",radial(k,1.582,-.254,-.176),radial(k,1.582,-.254,.176),.033,9)
    return s

def roof_deck(root):
    palette()
    roof=node("outdoor-theatre",root,incline=15.5,capsules=16,diameter=3.2)
    ties,track,bogie,props,steps,plaza,rail,grate,access=[skin() for _ in range(9)]
    def road(a,d=0,h=0):
        q=decknode(450,a)
        return q+out(q-ecc(450))*d+UP*h
    def base(p,z,d=0):
        return hr(cwall(z,atan2(p.y,p.x)-pi/2-MAST_ANGLE,d),z)
    for i in range(192):
        a,b=OFFSET+i*tau/192,OFFSET+(i+1)*tau/192
        p,q=road(a,-2.19),road(b,-2.19)
        r,t=road(a,.728),road(b,.728)
        # Stringers on the two sides, perforated deck and two tubular rails.
        for d in [-2.103,-.632,.636]:
            beam(track,"bridge",road(a,d,.408),road(b,d,.408),.253,.462)
            beam(track,"weld",road(a,d,.622),road(b,d,.622),.285,.051)
            if d<-1:continue
            rod(track,"rail",road(a,d,.817),road(b,d,.817),.084,12)
        for side in [-1.139,1.094]:
            beam(track,"track-bed",road(a,side,.552),road(b,side,.552),.101,.194)
        for c in circle(a,b,4)[:-1]:
            beam(ties,"rail",road(c,-.963,.697),road(c,.917,.697),.083,.1)
            beam(grate,"slate",road(c,-2.14,.695),road(c,-1.132,.695),.229,.115)
        # Narrow service balcony with cabled guard on the outside.
        beam(ties,"screen",p+UP*.443,r+UP*.443,.164,.164)
        z=UP*.662
        checker(grate,"track-bed",[p+z,r+z,t+z,q+z])
        x,y=road(a,1.86,.739),road(b,1.86,.739)
        checker(grate,"slate",[road(a,1,.739),x,y,road(b,1,.739)])
        beam(rail,"gunmetal",x,y,.126,.234)
        if i%2==0:
            rod(rail,"rail",x,x+UP*1.054,.051,8)
            beam(ties,"plate",p+UP*.12,x-UP*.169,.16,.174)
        for dz in (.471,.748,1.065):
            rod(rail,"rail",x+UP*dz,y+UP*dz,.028,6)
        if i%4==0:
            rod(rail,"rail",x,x+UP*2.432+out(x)*.442,.034,8)
        # V supports bridge the variable gap to the horizontal roof slab.
        y=road(a,-1.76)
        if i%8==4 and y.z>445.66:
            for sign in (-1,1):
                rod(props,"shell",hr(y,443.614),road(a+sign*.113,-1.81,.31),.285,16)
                rod(props,"weld",hr(y,443.58),hr(y,443.851),.454,16)
        # Stadium stairs ascend in concentric tiers on the high side only.
        # Flat landings provide a route to the low point of the track.
        def tier(ang,u,z):
            o=road(ang,-3.91)
            inner=base(o,z,1.6)
            return between(inner,hr(o,z),u)
        high=rise(p-ecc(450))
        count=min(11,max(0,round((high+3.717)*2.083)))
        m,n=tier(a,0,443.941),tier(b,0,443.941)
        outer,last=tier(a,1,443.941),tier(b,1,443.941)
        checker(plaza,"podium",[m,outer,last,n])
        beam(plaza,"slab",outer,last,.424,.896)
        if i%12==0:
            beam(access,"access",m,outer,.032,.025)
        for j in range(count):
            # Fabricated treads, fascia lighting and aisle handholds.
            h=443.942+.221*j
            c,d=(11-count+j)/11,(12-count+j)/11
            o,v=tier(a,c,h),tier(b,c,h)
            s,t=tier(a,d,h+.221),tier(b,d,h+.221)
            x,y=o+UP*.221,v+UP*.221
            checker(steps,"access",[v,o,x,y])
            checker(steps,"walk" if i%24 not in range(6) else "case",[x,s,t,y])
            beam(steps,"opal" if i%24 in range(6) else "plate",x,y,.077,.048)
            if i%24 in (0,6) and j%4==0:
                beam(rail,"rail",x,x+UP*.812,.046,.046)
                rod(rail,"rail",x+UP*.812,s+UP*1.033,.033,8)
            elif i%24 in (0,6):
                rod(rail,"rail",x+UP*.812,s+UP*1.033,.033,8)
            if i%2==1:
                checker(steps,"access",[hr(o,443.941),hr(s,443.941),s,x])
                checker(steps,"access",[hr(t,443.941),hr(v,443.941),y,t])
        z=443.944+count*.221
        x,y=hr(outer,z),hr(last,z)
        if count:checker(steps,"access",[outer,last,y,x])
        if i%2==0:beam(rail,"rail",x,x+UP*1.287,.055,.059)
        rod(rail,"steel",x+UP*1.281,y+UP*1.281,.053,9)
        checker(rail,"handrail-glass",[x,y,y+UP*1.203,x+UP*1.203])
        if i%8==0:beam(rail,"plate",x,x+UP*1.36,.089,.102)
        if high<-5.507:
            checker(access,"walk",[x,p+UP*.761,q+UP*.761,y])
            if i%4==0:
                beam(access,"wiper",x,x+UP*1.112,.112,.093)
    for k in range(16):
        a=OFFSET+(k+.244)*tau/16
        pos=road(a,0,2.73)
        d=out(pos-ecc(450))
        az=atan2(d.y,d.x)+pi/2
        if k==0:cabin=finish(bubble(),"level-glass-bubble",roof,pos,az)
        else:repeat(cabin,roof,pos,az)
        for t in (-.024,.024):
            b=a+t
            x,y=road(b,-.642,1.037),road(b,.642,1.037)
            rod(bogie,"cable",x,y,.077,10)
            for side in [-1,1]:
                start=road(b,.532*side,1.037)
                end=road(b,.724*side,1.037)
                rod(bogie,"gum",start,end,.164,12)
                rod(bogie,"plate",end,end+side*d*.091,.119,12)
            rod(bogie,"plate",road(b,0,1.048),pos-UP*1.482,.142,12)
    # Penthouse below the launch rails of the drop ride.
    for j in range(80):
        a,b=j*tau/80,(j+1)*tau/80
        p,q=cwall(443.91,a,1.609),cwall(443.91,b,1.609)
        x,y=cwall(446.901,a,1.511),cwall(446.901,b,1.511)
        checker(plaza,"night4" if j%20 in (1,2,3,4) else "stone-white",[p,q,y,x])
        beam(plaza,"case",x,y,.279,.299)
        beam(plaza,"opal",p,q,.117,.138)
        if j%3==0:beam(rail,"plate",x,x+UP*1.201,.066,.092)
        beam(rail,"steel",x+UP*1.201,y+UP*1.201,.072,.064)
        checker(rail,"handrail-glass",[x,y,y+UP*1.147,x+UP*1.147])
    solid(plaza,"podium",[cwall(447.023,i*tau/80,1.562) for i in range(80)])
    for s,name in [(ties,"railway-sleepers"),(track,"inclined-twin-rails"),
               (bogie,"levelling-bogies"),(props,"upper-track-forks"),(steps,"open-air-theatre"),
               (plaza,"sky-roof"),(rail,"wind-barriers"),(grate,"tram-catwalk"),
               (access,"embarkation")]:
        finish(s,name,roof)

# Assembly: mast
def mast(root):
    palette()
    group=node("broadcast-tower",root)
    octagon,inside,rails,ride,terrace,aerial,rail,feed,signals=[skin() for i in range(9)]
    def r(z):return interp([(443.6,6.46),(488,5.026),(504,4.81),(505,3.843),
                           (531.4,3.352),(538.3,2.319)],z)
    def leg(z,k,inset=0):
        return dir2(pi/8+k*pi/4)*(r(z)-inset)+UP*z
    stages=[443.6,450,456.36,461.48,466.6,471.72,476.84,481.96,488,492.6,
            496.4,500.2,504.7,505.68,510.88,516.08,521.28,526.48,531.68,538.3]
    drum(inside,"screen",2.13,446.921,538.26,24)
    for k in range(8):
        d,v=dir2((k+1)*pi/4),dir2((k+3)*pi/4)
        for z,t in zip(stages,stages[1:]):
            p,q=leg(z,k),leg(z,k+1)
            x,y=leg(t,k),leg(t,k+1)
            size=.409 if z<488 else (.3 if z<505 else .214)
            rod(octagon,"shell",p,x,size,24)
            rod(octagon,"milk",p,q,size*.533,16)
            f=(x-p).normalized()
            rod(octagon,"plate",p-f*.046,p+f*.072,size+.036,24)
            if z<488:
                points=[leg(z,k,.412),leg(z,k+1,.412),leg(t,k+1,.412),leg(t,k,.412)]
                lo,ro,rt,lt=points
                checker(inside,"sealed" if k%2 else "night5",points)
                for j in [1/3,2/3]:
                    rod(inside,"bridge",between(lo,lt,j),between(ro,rt,j),.028,6)
                    rod(inside,"cable",between(lo,ro,j),between(lt,rt,j),.024,6)
                for a,b in ((lo,rt),(ro,lt)):
                    rod(inside,"bridge",a+d*.058,b+d*.058,.024,6)
            if z>=488 or k%2:
                rod(octagon,"chalk",p,y,size*.485,14)
                rod(octagon,"chalk",q,x,size*.485,14)
            else:
                rod(octagon,"chalk",p if int(z)%2 else q,y if int(z)%2 else x,size*.549,14)
            if z in (456.36,476.84,492.6,521.28):
                a=leg(z,k,-.489)
                rod(feed,"plate",p,a,.197,12)
                box(feed,"bridge",a,(.425,.379,.272),k*pi/4+pi/8,.053)
                box(feed,"opal",a+out(a)*.196,(.094,.253,.217),k*pi/4+pi/8,.037)
            if z>488 and k%2==0:
                for j in (-1,1):
                    rod(inside,"pipe",leg(z,k,1.123)+v*.433*j,leg(t,k,1.123)+v*.433*j,.096,10)
        if k not in (1,3,5):continue
        # Independent guide rails and carriages. Seats at rest just
        # above the base terrace. The free fall is not animated.
        for j in [-1,1]:
            o=d*6.37+v*j*.694
            box(rails,"cable",o+UP*467.43,(.391,.314,40.1),k*pi/4+pi/4)
            rod(rails,"steel",hr(o,447.38)+d*.203,hr(o,487.36)+d*.203,.101,12)
            rod(rails,"cable",hr(o,449)+d*.419,hr(o,487)+d*.419,.024,8)
            for z in range(449,488,2):
                beam(rails,"bridge",hr(o,z),hr(o,z)-d*(6.444-r(z)*.922),.233,.218)
                beam(rails,"access",hr(o,z),hr(o,z)-v*j*.712,.141,.188)
        box(ride,"rust",d*6.988+UP*449.062,(.534,2.125,3.446),k*pi/4+pi/4,.134)
        box(ride,"slate",d*7.484+UP*447.323,(1.739,3.117,.345),k*pi/4+pi/4,.081)
        for j in range(4):
            pos=d*7.491+v*(j-1.5)*.646+UP*447.931
            box(ride,"rust",pos,(.61,.554,.183),k*pi/4+pi/4,.064)
            box(ride,"watch",pos-d*.223+UP*.626,(.212,.594,1.209),k*pi/4+pi/4,.061)
            box(ride,"gum",pos-d*.097+UP*.829,(.132,.358,.542),k*pi/4+pi/4,.049)
            for side in (-1,1):
                x=pos+v*.209*side
                pipe(ride,"gunmetal",[x-d*.22+UP*.936,x+d*.194+UP*1.04,
                          x+d*.348+UP*.654,x+d*.226+UP*.324,x-d*.13+UP*.289],.062,9)
        box(ride,"rust",d*6.12+UP*486.965,(1.981,2.34,.872),k*pi/4+pi/4,.082)
    for level,radius,thick,sides,key in [(488,9.168,1.431,8,"pipe"),(492.35,6.873,.67,8,"shell"),
                              (504.962,6.58,.794,8,"shell"),(531.732,5.13,.687,8,"pipe"),
                              (538.327,2.84,.272,8,"signal"),(566.3,3.429,.578,12,"red"),
                              (582.713,3.017,.399,12,"shell"),(592.722,2.669,.443,12,"signal")]:
        def rim(k,h,inset=0):
            return dir2((k+.5)*tau/sides)*(radius-inset)+UP*h
        lo=level-thick
        solid(terrace,"walk",[rim(k,level) for k in range(sides)])
        solid(terrace,"slab",[rim(k,lo) for k in range(sides)][::-1])
        for k in range(sides):
            a,b=rim(k,level),rim(k+1,level)
            u,w=rim(k,lo),rim(k+1,lo)
            d=out(a)
            checker(terrace,key,[u,w,b,a])
            beam(terrace,"rail",a,b,.155,.12)
            beam(terrace,"bridge",u,w,.127,.145)
            beam(terrace,"bridge",u,d*(radius*.37)+UP*(lo-.119),.204,.229)
            for n in range(6):
                p=between(a,b,n/6)
                rod(rail,"rail",p,p+UP*1.148,.034,8)
                if level==488:
                    beam(terrace,"plate",p,p-UP*thick,.086,.119)
            for z in (.279,.57,.857,1.166):
                rod(rail,"steel",a+UP*z,b+UP*z,.032,8)
            if level==488:
                checker(rail,"handrail-glass",[a,b,b+UP*1.14,a+UP*1.14])
                q=between(a,b,.5)
                beam(terrace,"opal",a-UP*.149,b-UP*.149,.142,.09)
                beam(terrace,"bridge",a-UP*.616,b-UP*.616,.148,.147)
                checker(terrace,"glass-ring",[u+UP*.134,w+UP*.134,b-UP*.229,a-UP*.229])
                checker(inside,"glaze",[.619*flat(a)+UP*level,.619*flat(b)+UP*level,
                         .619*flat(b)+UP*491.981,.619*flat(a)+UP*491.981])
                rod(rail,"plate",a,a+d*1.713+UP*1.8,.061,10)
            elif level==504.962 or level==531.732:
                rod(rail,"plate",a,a+d*1.032+UP*1.399,.047,10)
            if k%2==0:
                p=a+UP*1.163
                drum(signals,"bridge",.127,0,.151,10,p)
                drum(signals,"beacon",.116,.128,.315,10,p,.046)
    profile=[(538.3,1.782),(543.332,1.771),(549.09,1.735),(554.44,1.723),
             (560.49,1.681),(566.3,1.632),(570.24,1.123),(576.39,1.103),
             (582.71,1.089),(590.171,.778),(592.722,.772),(598.531,.351)]
    for i,((z,r1),(t,r2)) in enumerate(zip(profile,profile[1:])):
        key="signal" if i%2==0 else "matt-white"
        if z>=566.3:key="signal" if 576<=z<582 or z>589 else "matt-white"
        turn(aerial,key,[(r1,z),(r2,t)],44)
        ring(aerial,key,r1,z,.039,44,8)
        for k in range(12):
            a=tau*k/12
            rod(aerial,key,dir2(a)*r1+UP*z,dir2(a)*r2+UP*t,.029,7)
        for j in range(3):
            h=(j+1)/4
            ring(aerial,key,r1*(1-h)+r2*h,z*(1-h)+t*h,.019,44,6)
    for j in (-1,1):
        beam(feed,"plate",(j*.197,1.875,538.29),(j*.197,1.812,566.3),.065,.082)
    for i in range(87):
        h=538.521+.313*i
        beam(feed,"rail",(-.204,1.846,h),(.204,1.846,h),.043,.032)
    drum(signals,"signal",.352,598.48,598.819,24)
    drum(signals,"beacon",.204,598.773,599.156,20,bevel=.092)
    drum(signals,"bridge",.049,599.132,600,12)
    for s,name in [(octagon,"octagonal-aerial-truss"),(inside,"mast-casings"),
                (rails,"drop-guide-rails"),(ride,"freefall-seats"),(terrace,"cloud-488"),
                (aerial,"striped-antenna"),(rail,"signal-platform-rails"),
                (feed,"aerial-ladder"),(signals,"aviation-lights")]:
        finish(s,name,group)

# Assembly: plaza
def pavilion():
    s=skin()
    def arch(u,v,dr=0):
        a=pi*u
        k=1-.223*v
        return xy((11.844+dr)*cos(a)*k-.917*v*v,16*v-4.411,(8.374+dr)*sin(a)*k+.143)
    for j in range(13):
        t=j/13
        u=(j+1)/13
        for v in [t]:
            tube(s,"plate",[arch(i/40,v) for i in range(41)],.142 if j==0 else .086,10)
        for k in range(32):
            a,b=k/32,(k+1)/32
            p,q=arch(a,t),arch(b,t)
            x,y=arch(a,u),arch(b,u)
            checker(s,"night5" if 3<k<28 and k%3 else "pipe",[q,p,x,y])
            rod(s,"weld",p,x,.052,7)
    for d in (0,1):
        for k in range(40):
            a,b=k/40,(k+1)/40
            p,q=arch(a,d),arch(b,d)
            lo,hi=hr(p,.124),hr(q,.124)
            if lo.x-hi.x<.038:continue
            checker(s,"night1" if k%3 else "night2",[lo,p,q,hi])
            beam(s,"bridge",lo,p,.063,.069)
            beam(s,"case",p,q,.183,.243)
            if k in (0,39):continue
            if p.z>3.6 and q.z>3.6:beam(s,"plate",hr(p,3.57),hr(q,3.57),.191,.168)
            if p.z>6.16 and q.z>6.16:beam(s,"bridge",hr(p,6.15),hr(q,6.15),.124,.16)
    for x in [-8.8,-5.88,-2.94,0,2.94,5.88,8.8]:
        rect(s,"glaze",x-1.422,-4.643,.118,x+1.422,-4.518,3.438)
        for k in (-1,0,1):
            t=x+1.43*k
            rect(s,"rail",t-.049,-4.752,.133,t+.049,-4.637,3.471)
            if k==0:
                for d in (-.108,.108):
                    rod(s,"steel",(x+d,-4.947,.961),(x+d,-4.947,1.832),.031,8)
        beam(s,"plate",(x-1.44,-4.696,.261),(x+1.44,-4.696,.261),.118,.189)
    rect(s,"case",-6.37,-5.15,3.418,6.37,-4.342,4.267,.119)
    rect(s,"wiper",-4.614,-5.164,3.549,4.614,-4.841,4.079,.074)
    for i in range(-4,5):
        box(s,"opal",(.681*i,-5.171,3.82),(.427,.019,.187))
    return s

def plaza(root):
    palette()
    K[0]=6756
    group=node("riverfront-forecourt",root)
    deck,stone,beds,poles,benches,gates,canopy=[skin() for i in range(7)]
    # A cropped site. The two entrance centres were back-projected from the
    # elevated photograph, and a sweeping canopy faces the Pearl River.
    corners=[]
    for x,y,k,r in [(81,47,0,24),(-46,45,1,26),(-39,-91,2,33),(72,-91,3,33)]:
        for angle in circle(k*pi/2,(k+1)*pi/2,24):
            corners.append((x+r*cos(angle),y+r*sin(angle)))
    prism(deck,"access",corners,0,.074)
    prism(deck,"paving",[(x*.996,y*.996) for x,y in corners],.071,.112)
    center=xy(6.187,-7.502)
    def arc(a,r):return center+xy((r+4.31)*cos(a),(r-4.17)*sin(a),.124)
    for k in range(62):
        r=35.66+k*.623
        shade="granite" if k in (6,7,15,24,37,38,43,44,51,54) else "podium"
        step=120 if k%3==0 else 80
        for j in range(step):
            a,b=tau*(j+(k%2)*.5)/step,tau*(j+1+(k%2)*.5)/step
            p,q=arc(a,r),arc(b-.001,r)
            x,y=arc(a,r+.592),arc(b-.001,r+.592)
            if min(q.x,p.x)<-63:continue
            checker(stone,shade,[p,x,y,q])
    for i in range(100):
        x=1.244*i-47
        beam(deck,"case",(x,-117,.115),(x,-76,.115),.043,.006)
    for i in range(32):
        y=-118+i*1.24
        beam(deck,"case",(-47,y,.115),(76,y,.115),.038,.005)
    entry=finish(pavilion(),"arched-concourse",group,(-6.172,-78.45,0),.055)
    repeat(entry,group,(77.2,-7.907,0),-.094)
    def petal(u,v):
        a=(u-.514)*1.517
        e=21.9+24.3*v+6.822*(1-u)
        k=6.87*(1-v)-4.731*v
        return xy(-5.4+k+e*sin(a),10+e*cos(a),.579+13.212*(1-v)**.741+1.398*sin(a*1.4)*(1-v))
    for i in range(56):
        a,b=i/56,(i+1)/56
        for j in range(18):
            v,t=j/18,(j+1)/18
            p,q,x,y=petal(a,v),petal(b,v),petal(a,t),petal(b,t)
            checker(canopy,"shell" if (i+j)%6 else "plate",[p,q,y,x])
            beam(canopy,"weld",p,q,.029,.026)
            beam(canopy,"plate",p,x,.061,.055)
            if i%7==0:
                beam(canopy,"milk",p-UP*.251,x-UP*.251,.369,.469)
            if j==0:
                beam(canopy,"pipe",p,q,.354,.339)
                checker(canopy,"night4",[hr(p,.142),hr(q,.142),q,p])
                beam(canopy,"weld",hr(p,.142),p,.154,.173)
            if i in (0,55):
                c,d=(p,x) if i==0 else (q,y)
                checker(canopy,"entry",[hr(c,.139),hr(d,.139),d,c])
                beam(canopy,"weld",hr(c,.139),c,.142,.137)
    finish(canopy,"river-visor",group)
    for x,y in [(-19.45,-105.16),(-32.308,-58.2),(66.551,-52.54),(65.044,-94.979),
                (-47.838,2.64),(55.41,14.261),(-27.674,24.779),(34.716,34.673)]:
        o=xy(x,y,.121)
        h=sample(K,11.925,13.786)
        bend=xy(sample(K,-.6,.6),sample(K,-.6,.6))
        taper(poles,"shell",[o,o+UP*1.682,o+.66*bend+UP*h*.624,o+bend+UP*h],.346,.132,16)
        drum(poles,"case",.487,0,.161,14,o,.024)
        for j in range(5):
            a=tau*j/5
            p=o+bend+UP*(h-1.073)
            q=p+dir2(a)*.63+UP*1.174
            rod(poles,"plate",p,q,.067,8)
            box(poles,"case",q,(.507,.376,.196),a,.063)
            box(poles,"opal",q-UP*.078,(.437,.309,.102),a,.044)
        for k in range(11):
            v=dir2(k*tau/11)
            drum(poles,"bridge",.046,.136,.204,6,o+v*.395)
    # Queuing rails under the steel legs. A separate path from the
    # south is left clear for the person-height viewpoint.
    for j in [0,1,2,3,4,9,12,15,16,18,20,21,22]:
        a=OFFSET+j*STEP
        d=out(frame(0,a)-ecc(0))
        v=xy(-d.y,d.x)
        p=hr(frame(0,a)+d*2.32,.132)
        for k in range(4):
            anchor=p+v*(k*.923-1.433)
            end=anchor+d*3.872
            for x in (anchor,anchor+d*1.931,end):
                rod(gates,"rail",x,x+UP*.951,.054,8)
                drum(gates,"weld",.169,0,.06,10,x)
            for z in [.3,.646,.959]:
                rod(gates,"rail",anchor+UP*z,end+UP*z,.032,7)
        if j%2==0:
            box(gates,"bridge",p+v*1.219+UP*1.385,(.984,.169,2.716),a,.048)
            box(gates,"night1",p+v*1.219+UP*1.812,(.858,.217,1.386),a,.036)
    def garden(x,y,rx,ry,n=56):
        points=[xy(x+rx*cos(a),y+ry*sin(a),.182) for a in circle(0,tau,n)[:-1]]
        for i,p in enumerate(points):
            q=points[i-1]
            checker(beds,"access",[hr(q,.112),hr(p,.112),hr(p,.526),hr(q,.526)])
            beam(benches,"case",hr(p,.529),hr(q,.529),.401,.133)
        solid(beds,"understory",[hr(p,.478) for p in points])
        for j in range(int(2.31*(rx+ry))):
            a=sample(K,0,tau)
            u=sample(K,.2,.92)
            r=sample(K,.392,.754)
            oval(beds,"foliage"+str(j%4),(x+u*(rx-.476)*cos(a),y+u*(ry-.476)*sin(a),.635),
                 (1.492*r,r,.741*r),7,4,.32)
    trees=[]
    for i in range(3):garden(13.638+11.834*i,-109.134,5.663,4.512)
    for x,y,rx,ry,count in [(-38,-77,12.76,25.472,11),(-57.27,-23.96,8.43,21.88,6),
                 (-48,25.942,11.25,25.1,7),(63.315,-63.39,9.561,5.263,1),
                 (88.7,-67.8,10.478,33.571,9),(86.524,33.543,9.637,16.65,4),
                 (49.473,52.832,19.312,8.246,4),(-12.477,62.143,23.67,5.982,4)]:
        garden(x,y,rx,ry,80)
        for j in range(count):
            a=j*2.398
            d=.749*sqrt((j+1)/count)
            trees.append((x+d*rx*cos(a),y+d*ry*sin(a),.452,sample(K,5.28,9.11),a,False))
    grove(group,trees,6)
    for s,name in [(deck,"forecourt-paving"),(stone,"concentric-granite"),
                (beds,"garden-terraces"),(poles,"flower-standards"),(benches,"coped-seating"),
                (gates,"queue-rails")]:
        finish(s,name,group)
