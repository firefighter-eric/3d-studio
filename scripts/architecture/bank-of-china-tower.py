"""Bank of China Tower. Local -Y looks out over the low (arched) entrance.

Metres. One square and four prisms. Use one datum for the glass, folds of
the roof and aluminium diagonals, even on the two recessed 45 degree faces.
The antennae stand on the cut edge of the upper pyramid, not on its apex.
"""

finishes.update({
    "silver":("e0e2e0",.51,.287), "silver-edge":("b6c0c2",.61,.309),
    "reflector":("eff1ef",.66,.244), "batten":("8c9da4",.61,.29),
    "silicone":("23303a",.26,.42), "reglet":("4b565e",.47,.438),
    "intake":("13212c",.41,.41), "louvre":("425362",.54,.31),
    "pale-granite":("afaead",.084,.538), "mortar":("676866",.03,.68),
    "mica":("5a5859",.1,.39), "marble":("ece4d4",.18,.232),
    "porphyry":("373433",.26,.328), "bronze":("8a7964",.69,.355),
    "lobby":("46525b",.68,.174), "amber":("9e7349",.48,.219),
    "vermilion":("b40924",.41,.242), "dark-script":("211e1c",.59,.278),
    "opal":("dae3d6",.21,.215), "quartz":("babbba",.093,.502),
    "lamp":("fff1c6",.15,.31), "graphite":("484c4f",.056,.34),
    "schist":("6b6f6d",.08,.43), "stream":("3a5859",.48,.162),
    "foam":("c8d8d3",.22,.285), "bubbles":("869f9e",.39,.206),
    "wet":("444943",.18,.277), "olive":("627139",.045,.69),
    "leaf":("3b4d27",.023,.78), "sealant":("242c34",.19,.375),
})
for i,c in enumerate(("72919d","7393a0","7795a1","70909d","74919f","7291a0")):
    finishes["mirror"+str(i)]=(c,.712+.005*(i%3),.118+.006*(i%4))
for i,c in enumerate(("aaacae","b1b1b0","b2b3b4","aeaead","acacae")):
    finishes["block"+str(i)]=(c,.064,.491)

BAY=52
MODULE=BAY/39
RAD=26
H=29
DIAG=RAD*sqrt(2)
CUT=26/3
CAP=315
DECK=CAP-CUT
END=367.4

def vec(x,y,z=0):return Vector((x,y,z))
def point(a,x,y,z):return vec(x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),z)
def ramp(p,q,t):return p+(q-p)*t

def trim(loop,rules):
    # Intersection of convex half planes in local panel coordinates.
    for a,b,c in rules:
        if not loop:break
        last=loop[-1]
        u=a*last[0]+b*last[1]+c
        pts=[]
        for p in loop:
            t=a*p[0]+b*p[1]+c
            if (t>=0)!=(u>=0):
                k=u/(u-t)
                if .000001<k<.999999:pts.append((ramp(last[0],p[0],k),ramp(last[1],p[1],k)))
            if t>=0:pts.append(p)
            u,last=t,p
        loop=pts
    return loop

def planar(s,plane,poly,key,d0,d1,b=0):
    # Extrude along the outward normal. Mitred returns on the glass cassettes.
    if len(poly)<3:return
    cx=sum(x for x,y in poly)/len(poly)
    cy=sum(y for x,y in poly)/len(poly)
    area=sum((p[0]-cx)*(q[1]-cy)-(q[0]-cx)*(p[1]-cy) for p,q in zip(poly,poly[1:]+poly[:1]))
    if abs(area)<.0001:return
    if area<0:poly=poly[::-1]
    if d0==d1:
        solid(s,key,[on_plane(plane,x,y,d1) for x,y in poly])
        return
    rows=[(d0,0),(d1-.006,b*.31),(d1,b)] if b else [(d0,0),(d1,0)]
    loft(s,key,[[on_plane(plane,ramp(x,cx,k),ramp(y,cy,k),d) for x,y in poly] for d,k in rows],smooth=False,caps=True)

def frame(o,u,v):
    n=u.cross(v)
    return (o,u,v,n)

def on_plane(basis,x,y,d=0):
    o,u,v,n=basis
    return o+x*u+y*v+d*n

def panelgrid(s,plane,x0,x1,y0,y1,n,m,rules,vents=()):
    # Individual plates, black seals and brushed reglets, clipped to the roof.
    def quad(x,y,w,h):return trim([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],rules)
    planar(s,plane,quad(x0,y0,x1-x0,y1-y0),"silicone",-.14,-.075)
    a=(x1-x0)/n
    b=(y1-y0)/m
    for i in range(n):
        x=x0+i*a
        for j in range(m):
            y=y0+j*b
            r=quad(x+.018,y+.018,a-.036,b-.036)
            if len(r)<3:continue
            if any(l<=i<h and j==row for l,h,row in vents):
                planar(s,plane,r,"intake",-.085,-.031)
                for t in range(13):
                    planar(s,plane,quad(x+.046,y+.051+t*b/13,a-.092,.038),"louvre",-.033,.012)
                continue
            key=(29*i+11*j+7*i*j+i//3+j//4)%6
            # The regular glass field remains continuous in the long reflections.
            planar(s,plane,r,"reglet",-.083,-.016,.022)
            planar(s,plane,quad(x+.042,y+.042,a-.084,b-.084),"mirror"+str(key),-.021,0,.011)
    for i in range(1,n):
        planar(s,plane,quad(x0+i*a-.012,y0,.024,y1-y0),"batten",-.081,.022)
    for i in range(1,m):
        planar(s,plane,quad(x0,y0+i*b-.012,x1-x0,.024),"batten",-.055,.018)

def strip(s,plane,p,q,w,depth,rules,steps=0):
    # A black inset either side of the main aluminium face, with expansion joints.
    x,y=p
    a,b=q[0]-x,q[1]-y
    L=hypot(a,b)
    a,b=a/L,b/L
    def pt(t,k):return (x+a*t-b*k,y+b*t+a*k)
    def panel(t,u,r,h,key,d,f,bev=0):
        planar(s,plane,trim([pt(t,r),pt(u,r),pt(u,h),pt(t,h)],rules),key,d,f,bev)
    e=w/2
    panel(0,L,-e,e,"silver-edge",-.115,depth-.04)
    panel(0,L,.061-e,e-.061,"reglet",depth-.043,depth-.022)
    for sign in (-1,1):
        mid=sign*(e-.041)
        panel(0,L,mid-.035,mid+.035,"reflector",depth-.049,depth-.005)
    steps=steps or max(1,round(L/3.76))
    for j in range(steps):
        t=L*j/steps
        u=L*(j+1)/steps
        panel(t+.006,u-.006,.102-e,e-.102,"silver",depth-.032,depth,.006)

def slabs(s,x0,x1,z0,z1,y,pitch=.82,w=1.78,alternate=False):
    # Running bond in courses over a darker recessed backing.
    count=max(1,round((z1-z0)/pitch))
    pitch=(z1-z0)/count
    rect(s,"mortar",x0,y+.12,z0,x1,y+.39,z1)
    for j in range(count):
        z=z0+(j+.5)*pitch
        a=x0-w*.5*(j%2)
        i=0
        while a<x1-.025:
            b=min(x1,a+w)
            left=max(a,x0)
            key="mica" if alternate and j%3==0 else "block"+str((i*43+j*19+j*i)%5)
            if b-left>.025:
                box(s,key,((b+left)*.5,y+.077,z),(b-left-.01,.154,pitch-.011),bevel=.0075)
            i+=1
            a=b

def trimbox(s,x,y,z,w,h,t,d,key="batten"):
    for side in (-1,1):
        box(s,key,(x+side*(w-t)/2,y,z),(t,d,h),bevel=min(.013,t*.1))
        box(s,key,(x,y,z+side*(h-t)/2),(w-2*t,d,t),bevel=min(.013,t*.1))

def light(s,p,sz=.122):
    drum(s,"porphyry",sz*1.22,-.046,.018,24,p,.012)
    drum(s,"lamp",sz,-.061,-.045,24,p,.006)

def signage(parent,at,tower,scale=1):
    # Original stroke paths. Labels remain legible in silhouette even without UVs.
    s=skin()
    o=vec(0,0)
    for a,b in zip(circle(0,tau,112),circle(0,tau,112)[1:]):
        plane=frame(o,vec(1,0),vec(0,0,1))
        planar(s,plane,[(r*cos(t),r*sin(t)) for r,t in ((.74,a),(.74,b),(.95,b),(.95,a))],"vermilion",-.025,.102)
    trimbox(s,0,-.047,0,.81,.791,.175,.136,"vermilion")
    for t in (-1,1):
        box(s,"vermilion",(0,-.04,t*.552),(.184,.143,.439),bevel=.011)
    # Pair coordinates, from lower left of each glyph.
    glyphs={
        "中":"1713 17878313 5950",
        "銀":"0739 3957 1646 0444 3621 1302 4331 0042 5950 59999454 5797 5071 6490 9473",
        "大":"0787 5955433210 5590",
        "廈":"5988 1888 181302 2787 5746 3633 36868333 3585 3484 2333 328231 2280",
        "国":"1910 19999010 2777 3575 5752 2272 7364",
        "银":"0639 1747 1444 363142 5950 59999454 5797 5071 6490 9473",
        "行":"1639 0336 2420 4989 4686 767060",
        "B":"00097998967505 057594917000", "A":"004990 2373", "N":"00099099",
        "K":"0009 0499 3690", "O":"200207297997927020",
        "F":"000989 0575", "C":"982907022091", "H":"0009 9099 0595",
        "I":"0979 4049 0070", "T":"0999 4940", "W":"0920477099",
        "E":"99090090 0575", "R":"00097998967505 4590",
    }
    def draw(words,z,step,w,h,r):
        for j,ch in enumerate(words):
            if ch==" ":continue
            for seg in glyphs[ch].split():
                pts=[vec((j+.5-.5*len(words))*step+(int(seg[n])/9-.5)*w,-.054,
                         z+(int(seg[n+1])/9-.5)*h) for n in range(0,len(seg),2)]
                for p,q in zip(pts,pts[1:]):
                    if (p-q).length<.0001:continue
                    beam(s,"dark-script",p,q,r,r*1.4,up=(0,1,0))
                    for v in (p,q):rod(s,"dark-script",v+vec(0,-.7*r),v+vec(0,.7*r),r*.5,8)
    draw("中銀大廈" if tower else "中国银行",-2.36,1.084,.867,.968,.084)
    draw("BANK OF CHINA TOWER" if tower else "BANK OF CHINA",-3.58,.343,.244,.418,.052)
    obj=finish(s,"tower-script" if tower else "bank-script",parent,at)
    obj.scale=(scale,)*3
    return obj

# Assembly: diamonds
def diamonds(root):
    regular={}
    for idx,levels in enumerate((1,2,5,3)):
        block=node("quadrant-"+str(levels),root,az=idx*pi/2,squares=levels)
        for j in range(levels):
            # Outside face. Hide the horizontal truss chords behind the glass.
            at=(0,-RAD,H+j*BAY)
            vents=[]
            if (levels,j) in ((2,0),(3,0),(3,1),(5,0),(5,1),(5,2),(5,3)):
                vents=[(13,26,35 if j==0 else 36)]
            key=tuple(vents)
            if key in regular:repeat(regular[key],block,at)
            else:
                s=skin()
                plane=frame(vec(0,.139),vec(1,0),vec(0,0,1))
                panelgrid(s,plane,-26,26,0,52,39,39,[],vents)
                regular[key]=finish(s,"mirror-wall",block,at,grid="39 × 39")
            if "x" in regular:repeat(regular["x"],block,at)
            else:
                s=skin()
                plane=frame(vec(0,.139),vec(1,0),vec(0,0,1))
                rules=[(1,0,25.4),(-1,0,25.4),(0,1,0),(0,-1,52)]
                strip(s,plane,(-27,-1),(27,53),1.73,.129,rules)
                # Keep the crossing mitred. No pairs of coplanar covers.
                for sign in (-1,1):
                    strip(s,plane,(-27,53),(27,-1),1.73,.129,rules+[(sign,-sign,26*sign-1.191)])
                regular["x"]=finish(s,"silver-saltire",block,at)
        # The sloping triangles are aligned to the matching square below.
        s=skin()
        z=H+52*levels
        m=18 if levels==5 else 27
        offset=vec(0,-26,z)
        plane=frame(vec(0,.125,-.125),vec(1,0),vec(0,1,1).normalized())
        rules=[(1,-1/sqrt(2),26),(-1,-1/sqrt(2),26),(0,1,0),(0,-1,m*DIAG/27)]
        panelgrid(s,plane,-26,26,0,m*DIAG/27,39,m,rules)
        for sign in (-1,1):
            strip(s,plane,(sign*27,-sqrt(2)),(0,DIAG),1.72,.164,rules)
        strip(s,plane,(-26,0),(26,0),1.64,.17,rules)
        if levels in (1,2):
            strip(s,plane,(0,0),(0,DIAG),.82,.162,rules)
        if levels==5:strip(s,plane,(-CUT,DIAG*2/3),(CUT,DIAG*2/3),.77,.166,rules)
        finish(s,"inclined-skylight",block,offset)
        # Flashing at the turn of the roof.
        s=skin()
        upright=frame(vec(0,.139),vec(1,0),vec(0,0,1))
        strip(s,upright,(-25.75,0),(25.75,0),1.54,.137,[(0,-1,0)])
        for i in range(-19,20):
            x=i*MODULE
            box(s,"silver-edge",(x,.075,-.01),(MODULE-.012,.145,.134),bevel=.015)
            if i%3==0:
                for k in (-1,1):
                    rod(s,"chrome",(x+k*.095,.247,-.084),(x+k*.095,.247,.227),.038)
                box(s,"sealant",(x,.239,.25),(.312,.203,.117),bevel=.023)
                box(s,"led",(x,.126,.25),(.263,.032,.088),bevel=.01)
        finish(s,"ridge-drain",block,offset)

# Assembly: facets
def facets(root):
    # A neighbouring pair exposes a parallelogram, not a rectangle. Its lowest
    # edge follows the previous skylight. The fitted cap truncates the last pair.
    for label,start,az,side,bottom,top in (
        ("L",(-26,-26),pi/4,1,1,3), ("U",(0,0),-pi/4,-1,1,2),
        ("B",(-26,26),-pi/4,1,3,5), ("R",(0,0),pi/4,-1,2,5)):
        parent=node("diagonal-"+label,root,(*start,H+52*bottom),az)
        plane=frame(vec(0,.139),vec(1,0),vec(0,0,1))
        z0=0 if side>0 else 26
        slope=side/sqrt(2)
        for j in range(top-bottom):
            end=j==top-bottom-1
            crown=end and top==5
            # The two upper faces roll away from the open frame at the crown.
            rules=[(0,1,0),(0,-1,78),(1,0,0),(-1,0,DIAG),(-slope,1,-z0),(slope,-1,z0+52)]
            if crown:rules.append((-slope,-1,104-2*CUT-z0))
            s=skin()
            vents=[(1,12,44)] if crown and side<0 else []
            if crown and side>0:vents=[(8,19,44)]
            panelgrid(s,plane,0,DIAG,0,80,20,60,rules,vents)
            at=(0,0,52*j)
            finish(s,"angled-mirror",parent,at)
            s=skin()
            # Share no boundary skin between adjacent storeys.
            for k in range(2):
                a,b=(0,DIAG) if (k==0)==(side>0) else (DIAG,0)
                if j or k:
                    strip(s,plane,(a,26*k),(b,26*k+26),1.66,.131,rules)
            if j==0 or end:
                for hi in ([0,1] if j==0 and end else [0 if not j else 1]):
                    strip(s,plane,(0,z0+52*hi),(DIAG,26-z0+52*hi),2.6,.137,rules)
            if crown:
                a,b=(0,DIAG) if side>0 else (DIAG,0)
                strip(s,plane,(ramp(a,b,2/3),78-CUT),(b,78-2*CUT),1.33,.138,rules)
            finish(s,"zigzag-cover",parent,at)
    s=skin()
    for j,levels in enumerate((1,2,5,3)):
        a=j*pi/2
        z=H+52*max(levels,(1,2,5,3)[j-1])
        drop=H+52*min(levels,(1,2,5,3)[j-1])
        for k in range(2):
            # Corner return along each occupied face. The second panel folds
            # onto the diagonal where the neighbouring quadrant drops away.
            ang=a-k*pi/2
            right=(k==1)
            z1=H+52*(levels if k==0 else (1,2,5,3)[j-1])
            u=vec(cos(ang),sin(ang))
            plane=frame(point(ang,0,-25.861,0),u,vec(0,0,1))
            side=1 if right else -1
            x=side*24.861
            strip(s,plane,(x,.28),(x,z1),2.271,.139,[],round(z1/4))
            # Core behind the narrow joints.
            for t in (0,1):
                beam(s,"silver-edge",point(ang,x+side*(.16+.72*t),-25.77,.3),
                     point(ang,x+side*(.16+.72*t),-25.77,z1-.056),.319,.279,up=u)
        # Join the plumb arris on the taller wedge to the diagonal return.
        e=1 if levels>(1,2,5,3)[j-1] else -1
        x,y=-26,-26
        c=point(a,x,y,0)
        inset=point(a,1.34,1.34,0)
        pts=[c, c+point(a,1.92,0,0) if e>0 else c+point(a,0,1.92,0),c+inset]
        if e<0:pts.reverse()
        prism(s,"silver",[(p.x,p.y) for p in pts],drop-.22,z)
        for k in range(round((z-drop)/4)):
            t=drop+4*k
            beam(s,"batten",c+vec(0,0,t),c+inset+vec(0,0,t),.021,.017)
    finish(s,"corner-wraps",root)
    s=skin()
    # Two pairs of half-columns in diagonal coordinates; never fill the
    # missing prisms with a protruding square.
    for a,lo,hi,sign in ((pi/4,107,211,1),(-pi/4,107,159,-1),
                         (-pi/4,211,CAP-2*CUT+.81,1),(pi/4,159,CAP-2*CUT+.81,-1)):
        plane=frame(point(a,0,.139,0),point(a,1,0,0),vec(0,0,1))
        strip(s,plane,(-sign*.843,lo),(-sign*.843,hi),1.7,.139,[],round((hi-lo)/4))
    finish(s,"spine",root)

# Assembly: lantern
def lantern(root):
    c=node("open-lantern",root)
    s=skin()
    z=CAP-2*CUT
    plane=frame(vec(0,0,z),vec(1,0),vec(0,1,1).normalized())
    rules=[(1,1/sqrt(2),0),(-1,1/sqrt(2),0),(0,-1,CUT*sqrt(2)),(0,1,0)]
    panelgrid(s,plane,-CUT,CUT,0,CUT*sqrt(2),13,9,rules)
    for side in (-1,1):
        strip(s,plane,(0,0),(side*CUT,CUT*sqrt(2)),1.26,.086,rules)
    bridge=vec(0,.78,CAP-.79)
    for sign in (-1,1):
        a=vec(sign*CUT,CUT,DECK)
        b=vec(sign*CUT,CUT,CAP-.96)
        for off,key,w in ((-.339,"reglet",.22),(.335,"silver-edge",.22),(0,"silver",.581)):
            n=vec(-sign,1).normalized()*off
            beam(s,key,bridge+n,a+n,w,1.105)
        beam(s,"silver",bridge,b,.974,.737)
        for forward in (-1,1):
            beam(s,"reflector",bridge+vec(0,0,.34*forward),b+vec(0,0,.34*forward),1.006,.102)
        rod(s,"batten",a,bridge+vec(0,0,-1.45),.075,14)
        for k in range(9):
            m=ramp(bridge,a,(k+.5)/9)
            box(s,"silver-edge",m,(.07,1.05,1.12),sign*pi/4)
        beam(s,"reglet",vec(0,.349,z),a,.629,.419)
        for j in range(7):
            u=ramp(vec(0,.45,z+.26),a,(j+.43)/7)
            rod(s,"steel",u,u+vec(0,0,.66),.041)
            box(s,"titanium",u+vec(0,0,.81),(.53,.42,.34),sign*pi/4,.04)
            box(s,"opal",u+vec(0,0,.984),(.451,.331,.038),sign*pi/4,.009)
    box(s,"silver",(0,.8,(z+CAP)*.5),(1.51,1.49,CAP-z),pi/4,.065)
    for k in range(6):
        box(s,"batten",(0,.8,z+1.63+2.79*k),(1.523,1.505,.053),pi/4)
    beam(s,"silver-edge",(-CUT,CUT,DECK),(CUT,CUT,DECK),.652,.613)
    beam(s,"silver",(-CUT,CUT,CAP-.96),(CUT,CUT,CAP-.96),.979,.989)
    finish(s,"triangular-ties",c)
    s=skin()
    h=END-DECK
    for a,b,r,t in ((-.59,2.52,.723,.721),(2.52,10.19,.663,.591),
                    (10.19,23.92,.569,.497),(23.92,37.61,.492,.422),
                    (37.61,48.93,.394,.338),(48.93,h-1.06,.32,.243)):
        turn(s,"silver",[(0,a),(r-.012,a),(r,a+.025),(t,b-.024),(t-.014,b),(0,b)],72)
        for dz in (0,.14):
            ring(s,"silver-edge",r,a+dz,.038,72,10)
        drum(s,"reflector",r+.092,a-.068,a+.078,72,bevel=.016)
        for i in range(14):
            x,y,_=radial(tau*i/14,r+.054,0)
            drum(s,"zinc",.02,a+.07,a+.12,6,(x,y,0))
        for j in range(round((b-a)/2.12)):
            u=(j+.43)/round((b-a)/2.12)
            ring(s,"silver-edge",ramp(r,t,u),ramp(a,b,u),.012,56,8)
    drum(s,"chrome",.058,h-1.33,h,32,bevel=.014)
    ring(s,"red",.203,h-.881,.063)
    drum(s,"opal",.147,h-.872,h-.578,48,bevel=.031)
    for j in (12.24,24.12,37.95,49.23,h-1.62):
        for sign in (-1,1):
            beam(s,"batten",(0,.2,j),(.83*sign,.49,j),.132,.144)
            drum(s,"oxide",.119,j+.048,j+.151,28,(.824*sign,.49,0))
            drum(s,"opal",.095,j+.15,j+.343,24,(.824*sign,.49,0),.031)
    for j in range(16):
        p=radial(tau*j/16,.981,0)
        rod(s,"steel",p,radial(tau*j/16,.644,2.51),.072)
    mast=finish(s,"silver-mast",c,(CUT,CUT,DECK))
    repeat(mast,c,(-CUT,CUT,DECK),pi)

# Assembly: services
def services(root):
    # One movable window-washing basket; cables follow the X-side facade.
    s=skin()
    box(s,"titanium",(0,0,.138),(4.85,1.044,.276),bevel=.051)
    for i in range(47):
        x=(i-23)*.1
        box(s,"zinc",(x,0,.278),(.063,.94,.026))
    for sign in (-1,1):
        for i in range(9):
            x=-2.4+.6*i
            rod(s,"steel",(x,sign*.51,.16),(x,sign*.51,1.42),.028)
        for h in (.345,.57,.96,1.4):
            rod(s,"batten",(-2.41,.51*sign,h),(2.41,.51*sign,h),.032)
            rod(s,"steel",(2.395*sign,-.51,h),(2.395*sign,.51,h),.034)
        x=sign*2.265
        box(s,"graphite",(x,0,.78),(.386,.77,.956),bevel=.047)
        box(s,"bronze",(x,-.396,.79),(.257,.038,.62),bevel=.012)
        rod(s,"reglet",(x,0,1.12),(x,0,37.98),.026)
        rod(s,"chrome",(x,.21,1.12),(x,.21,37.98),.014)
        box(s,"titanium",(x,.52,37.99),(.376,1.46,.297),bevel=.041)
        rod(s,"zinc",(x-.27,0,37.88),(x+.27,0,37.88),.178)
        for k in range(7):
            box(s,"intake",(x,-.419,.71+.049*k),(.193,.017,.022))
    finish(s,"cradle",root,(26.79,-13.7,95.12),pi/2)
    s=skin()
    for levels,az in ((1,0),(2,pi/2),(5,pi),(3,-pi/2)):
        z=H+52*levels+.16
        for x in (-23,21.7):
            u=point(az,1,0,0)
            for t in (-.51,.51):
                p=point(az,x+t,-25.927,z)
                q=point(az,x+t,-25.6,z+.949)
                rod(s,"titanium",p,q,.041)
                rod(s,"batten",point(az,x+t,-24.82,z+.806),q,.033)
            p=point(az,x,-25.6,z+.949)
            rod(s,"silver-edge",p-.74*u,p+.74*u,.063)
            for t in (-.62,.03,.62):
                box(s,"reglet",p+t*u,(.41,.46,.263),az,.034)
                box(s,"opal",p+t*u+point(az,0,-.236,0),(.34,.025,.181),az,.011)
    finish(s,"roof-floodlights",root)

# Assembly: entablature
def entablature(root):
    p=node("lower-screen",root)
    s=skin()
    # Seven square grilles per side, with paired dark screen and bright lattice.
    box(s,"intake",(0,.39,0),(6.22,.15,6.196))
    for size,thick,depth,d,key in ((6.84,.238,0,.358,"silver"),(6.39,.094,.073,.244,"reglet"),
                                   (6.245,.167,.115,.312,"silver-edge"),(5.958,.059,.165,.253,"reflector")):
        trimbox(s,0,depth,0,size,size,thick,d,key)
    for j in range(25):
        u=(j-12)*.244
        size=.064 if j%6==0 else .022
        key="silver-edge" if j%6==0 else "batten"
        box(s,key,(u,.148,0),(size,.184,5.859))
        box(s,key,(0,.176,u),(5.85,.155,size))
        if j%3==0:
            for k in range(8):
                x=(k-3.5)*.732
                rod(s,"chrome",(x,.066,u),(x,.045,u),.016,8)
    for j in range(49):
        box(s,"louvre",(0,.334,(j-24)*.119),(5.918,.114,.06),tilt=.51)
    grille=None
    for i in range(4):
        a=i*pi/2
        facegroup=node("lintel",p,az=a)
        for j in range(-3,4):
            at=(j*6.85,-25.82,24.56)
            if grille:repeat(grille,facegroup,at)
            else:grille=finish(s,"square-grille",facegroup,at)
    s=skin()
    rect(s,"sealant",-25.262,-25.262,20.197,25.262,25.262,29)
    rect(s,"silver-edge",-25.92,-25.92,19.937,25.92,25.92,20.254)
    rect(s,"gasket",-24.93,-24.93,19.96,24.93,24.93,20.448)
    for i in range(4):
        a=i*pi/2
        for z,h in ((20.245,.598),(20.847,.537),(28.316,.639),(28.989,.648)):
            box(s,"reglet",point(a,0,-25.885,z),(47.83,.14,h),a)
            for j in range(14):
                box(s,"silver",point(a,(j-6.5)*3.425,-25.93,z),(3.413,.133,h-.029),a,.012)
        for j in range(30):
            for y in (22.82,24.86):light(s,point(a,(j-14.5)*1.546,-y,19.94),.067)
        box(s,"silver-edge",point(a,-24.73,-24.73,10.12),(2.411,2.41,19.782),a,.02)
        box(s,"pale-granite",point(a,-24.12,-24.12,5.74),(3.689,3.68,11.002),a,.041)
    finish(s,"plinth-return",p)
    s=skin()
    for x in (-1,1):
        box(s,"mica",(x*1.98,.033,0),(.33,.73,7.61),bevel=.027)
        box(s,"marble",(x*1.913,-.347,0),(.393,.054,7.025),bevel=.011)
    trimbox(s,0,.156,0,3.65,6.34,.122,.21,"silver-edge")
    trimbox(s,0,.198,0,3.408,6.128,.049,.136,"reglet")
    box(s,"lobby",(0,.34,0),(3.337,.104,6.068),bevel=.042)
    box(s,"porphyry",(0,.17,3.426),(3.428,.445,.533),bevel=.023)
    for sign in (-1,1):
        box(s,"mica",(sign*1.982,-.027,3.459),(.348,.554,.826),bevel=.019)
        box(s,"marble",(sign*1.982,-.284,3.444),(.34,.146,.667),bevel=.016)
    box(s,"pale-granite",(0,.022,-3.538),(3.52,.639,.783),bevel=.026)
    for j in range(19):
        box(s,"batten",((j-9)*.171,.147,3.803),(.037,.208,.163))
    panel=None
    for i in (0,1,3):
        group=node("arcade",p,az=i*pi/2)
        u=skin()
        box(u,"gasket",(0,-22.816,15.358),(48.13,.413,9.175))
        for j in range(-4,5):
            pos=(j*4.32,-24.94,14.78)
            if panel:repeat(panel,group,pos)
            else:panel=finish(s,"arcade-window",group,pos)
        for j in range(10):
            x=(j-4.5)*4.32
            box(u,"mica",(x,-25.112,14.834),(.396,.493,7.568),bevel=.018)
            box(u,"porphyry",(x,-25.079,18.239),(1.249,.576,1.226),bevel=.043)
            # A true diamond, perpendicular to the facade.
            diamond=[(x-.431,18.239),(x,17.808),(x+.431,18.239),(x,18.67)]
            planar(u,frame(vec(0,-25.37),vec(1,0),vec(0,0,1)),diamond,"marble",-.071,.043)
            box(u,"mica",(x,-25.054,11.244),(1.205,.606,.797),bevel=.02)
        for x in (-21.55,21.55):
            box(u,"lobby",(x,-23.67,15.24),(4.255,.22,9.47))
        for j in range(-9,10):
            box(u,"lobby",(j*2.5,-23.644,19.351),(2.478,.147,1.11))
        finish(u,"diamond-pilasters",group)

# Assembly: portal
def portal(root):
    base=node("queensway",root)
    s=skin()
    y=-27.38
    h=3.865
    r=10.046
    half=9.239
    cy=h-sqrt(r*r-half*half)
    spring=asin((h-cy)/r)
    def arch(x):
        return (x,cy+sqrt(max(0,r*r-x*x)))
    for side in (-1,1):
        x0,x1=sorted((side*(half+.48),side*26))
        slabs(s,x0,x1,.277,10.939,y,.82,1.604)
        box(s,"porphyry",(side*(26+half+.48)/2,y+.03,.603),(26-half-.48,.206,.691),bevel=.021)
        rect(s,"mica",x0,y+.324,.269,x1,-22,10.901)
        rect(s,"pale-granite",x0,y-.051,10.928,x1,-22,11.088,.024)
        # Deep return behind the spring.
        box(s,"mica",(side*(half+.245),y+3.412,2.057),(.495,6.84,3.641),bevel=.024)
    plane=frame(vec(0,y),vec(1,0),vec(0,0,1))
    # Cut the wall above each intrados segment at the running joints.
    for i in range(32):
        x=-half+2*half*i/32
        q=-half+2*half*(i+1)/32
        p1,p2=arch(x),arch(q)
        planar(s,plane,[(x,p1[1]+.145),(q,p2[1]+.145),(q,11.076),(x,11.076)],"mortar",-5.75,-.112)
        planar(s,plane,[p1,p2,(q,p2[1]+.227),(x,p1[1]+.227)],"porphyry",-5.74,-.08)
        for j in range(4,13):
            lo=.277+j*.82
            hi=min(11.081,lo+.82)
            if hi<=min(p1[1],p2[1]):continue
            poly=trim([(x,p1[1]+.089),(q,p2[1]+.089),(q,11.08),(x,11.08)],[(0,1,-lo-.005),(0,-1,hi-.005)])
            planar(s,plane,poly,"pale-granite",-.131,0)
    for j in range(33):
        a,b=[spring+(pi-2*spring)*(j+k)/33 for k in (.004,.996)]
        poly=[(rr*cos(t),cy+rr*sin(t)) for t,rr in ((a,r-.012),(a,r+.471),(b,r+.471),(b,r-.012))]
        planar(s,plane,poly,"mica" if j!=16 else "porphyry",-.27,.168)
    for sign in (-1,1):
        rect(s,"pale-granite",min(half*sign,(half+.51)*sign),y-.016,h+.21,
             max(half*sign,(half+.51)*sign),y+.124,11.056)
        for j in range(4):
            box(s,"mica",(sign*(half+.243),y-.032,.719+.9*j),(.476,.372,.893),bevel=.013)
        rect(s,"porphyry",min(half*sign,(half+1.59)*sign),y-.183,h-.28,
             max(half*sign,(half+1.59)*sign),y+.186,h+.274,.022)
    box(s,"mica",(0,y,10.195),(1.005,.342,.664),bevel=.029)
    finish(s,"granite-arch",base)
    logo=signage(base,(17.65,y-.051,4.19),True,.69)
    repeat(logo,base,(-17.65,y-.051,4.19),0,.69)
    s=skin()
    # Bronze and glass behind the deep arch. Recess lights run into the lobby.
    rect(s,"gasket",-10,-21.9,.269,10,-20,11.55)
    box(s,"porphyry",(0,-23.29,4.22),(18.45,4.764,.482),bevel=.057)
    for j in range(-31,32):
        box(s,"lamp",(j*.283,-23.334,3.971),(.119,4.47,.056),bevel=.016)
    for j in range(-7,8):
        x=j*1.252
        box(s,"lobby",(x,-22.015,7.352),(1.224,.14,5.871),bevel=.026)
        box(s,"bronze",(x+.608,-22.105,7.36),(.069,.173,5.856),bevel=.012)
        box(s,"amber",(x,-22.102,1.969),(1.232,.175,3.314))
        trimbox(s,x,-22.221,1.97,1.246,3.406,.076,.173,"bronze")
        if j<7:
            x+=.591 if j%2==0 else -.591
            rod(s,"brass",(x,-22.387,1.112),(x,-22.387,2.245),.036)
            for z in (1.2,2.13):rod(s,"brass",(x,-22.382,z),(x,-22.25,z),.022)
    for sign in (-1,1):
        x=sign*4.876
        turn(s,"bronze",[(0,3.704),(1.852,3.704),(1.875,3.726),(1.875,3.924),(0,3.924)],84,(x,-23.37,0))
        drum(s,"chrome",.137,.352,3.778,36,(x,-23.37,0))
        for i in range(4):
            a=i*pi*.5+.55
            box(s,"lobby",vec(x,-23.37,1.998)+point(a,.918,0,0),(1.711,.069,3.367),a,.017)
            rod(s,"silver-edge",vec(x,-23.37,.355)+point(a,1.77,0,0),vec(x,-23.37,3.746)+point(a,1.77,0,0),.053)
    finish(s,"bronze-vestibule",base)
    s=skin()
    for w,z,h,key in ((1.11,.1,.2,"mica"),(.798,1.27,2.21,"batten"),(1.216,2.564,.399,"graphite"),
                       (.899,3.715,.756,"opal"),(1.038,4.137,.103,"porphyry")):
        box(s,key,(0,0,z),(w,w,h),bevel=.037)
    rings=[[(x*w,y*w,z) for x,y in ((1,1),(-1,1),(-1,-1),(1,-1))] for z,w in ((2.748,.596),(3.437,.442),(4.091,.445))]
    loft(s,"opal",rings[:2],smooth=False,caps=True)
    for j,a in enumerate(rings):
        for i,p in enumerate(a):
            rod(s,"porphyry",p,a[i-1],.036)
            if j:
                rod(s,"porphyry",p,rings[j-1][i],.046)
                if j==1:rod(s,"porphyry",p,rings[j-1][i-1],.029)
    for j in range(5):box(s,"silver-edge",(0,-.407,.743+j*.159),(.577,.033,.049),bevel=.01)
    lamp=finish(s,"opal-lantern",base,(-11.72,-29.527,.299))
    lamp.scale=(1.057,1.057,1.186)
    repeat(lamp,base,(11.72,-29.527,.299),0,(1.057,1.057,1.186))

# Assembly: dropoff
def dropoff(root):
    parent=node("south",root,az=pi)
    s=skin()
    # The drop-off is one storey uphill from the arched entrance.
    for side in (-1,1):
        x0,x1=sorted((11.42*side,23.98*side))
        slabs(s,x0,x1,6.11,20.126,-23.831,.816,1.643,True)
        rect(s,"mica",x0,-23.651,6.11,x1,-18,20.127)
        box(s,"mica",(side*17.697,-23.866,6.471),(12.531,.187,.701))
        signage(parent,(side*16.541,-23.917,11.928),False,.797)
        box(s,"bronze",(side*11.47,-22.77,13.617),(.213,2.19,12.637),bevel=.043)
    finish(s,"striped-wings",parent)
    s=skin()
    rect(s,"porphyry",-18,-17.754,5.98,18,-16,20.02)
    for i in range(15):
        x=(i-7)*1.523
        for a,b,y,v,key in ((14.23,20,-23.307,-23.307,"amber"),(11.158,14.23,-21.177,-23.307,"batten"),
                             (6.204,11.158,-21.177,-21.177,"lobby")):
            d=vec(0,v-y,b-a)
            plane=frame(vec(x,y,a),vec(1,0),d.normalized())
            planar(s,plane,[(-.741,0),(.741,0),(.741,d.length),(-.741,d.length)],key,-.092,.01,.014)
            for k in range(3):
                beam(s,"silver-edge",on_plane(plane,-.746,d.length*k/3,.022),on_plane(plane,.746,d.length*k/3,.022),.037,.049)
            beam(s,"silver-edge",on_plane(plane,-.76,0,.164),on_plane(plane,-.76,d.length,.164),.34,.114)
            if a<7:
                trimbox(s,x,-21.352,8.436,1.498,4.346,.093,.162,"bronze")
                rod(s,"chrome",(x+.458,-21.542,7.303),(x+.458,-21.542,8.296),.048,14)
                for t in (7.368,8.231):
                    rod(s,"bronze",(x+.458,-21.542,t),(x+.458,-21.36,t),.041)
    finish(s,"canted-entry",parent)
    s=skin()
    for i in range(17):
        x=(i-8)*1.257
        box(s,"silver-edge",(x,-27.373,11.111),(.141,12.803,.522),bevel=.025)
        box(s,"mica",(x,-27.373,10.842),(.06,12.807,.043))
        if i<16:
            box(s,"lobby",(x+.628,-27.373,11.27),(1.146,12.731,.115))
            for j in range(8):
                y=-21.839-1.59*j
                box(s,"batten",(x+.628,y,11.144),(1.129,.098,.282),bevel=.015)
                light(s,(x+.628,y,10.992),.093)
    for j in range(9):
        box(s,"silver",(0,-21.08-j*1.582,11.338),(20.283,.129,.116),bevel=.019)
    box(s,"silver",(0,-33.804,11.09),(20.409,.211,.721),bevel=.041)
    box(s,"reglet",(0,-33.922,11.047),(20.22,.049,.138))
    for sign in (-1,1):
        x=sign*8.806
        box(s,"graphite",(x,-31.808,8.563),(.672,.737,4.787),bevel=.079)
        for t in (-1,1):
            box(s,"silver-edge",(x+.322*t,-31.808,8.58),(.065,.748,4.801),bevel=.014)
        box(s,"silver",(x,-31.85,10.75),(.79,3.967,.301),bevel=.036)
        for j in range(9):
            y=-25.2
            x=sign*(11.84+j*1.064)
            drum(s,"steel",.126,6.16,6.966,24,(x,y,0),.027)
            ring(s,"graphite",.125,6.829,.016,24,8,(x,y,0))
    finish(s,"dropoff-canopy",parent)

# Assembly: terraces
def terraces(root):
    s=skin()
    # The public street sections stop at the two triangular side gardens.
    front=[(-35,-40),(35,-40),(48,-26),(31.5,26),(24,42),(-24,42),(-31.5,26),(-48,-26)]
    prism(s,"mica",front,0,.238)
    prism(s,"graphite",front,.238,.277)
    rect(s,"porphyry",-23.83,-21.165,.274,23.83,20.498,19.948)
    rect(s,"mica",-25.904,-20.86,.272,25.904,25.96,6.082)
    for side in (-1,1):
        box(s,"mica",(side*17.864,-23.349,3.177),(16.08,5.207,5.81))
    rear=[(-30.74,25),(30.74,25),(23.502,41.881),(-23.502,41.881)]
    prism(s,"mica",rear,.248,6.125)
    prism(s,"tarmac",rear,6.125,6.146)
    rect(s,"tarmac",-24,18,6.081,24,26.358,6.146)
    rect(s,"granite",-23.765,20.294,6.146,23.765,26.961,6.189)
    for j in range(-12,13):
        x=j*1.704
        for i in range(4):
            box(s,"quartz",(x,21.169+1.623*i,6.187),(1.694,1.614,.027))
    for j in range(-6,7):
        for y in (28.447,34.376,38.731):
            box(s,"marble",(3.42*j,y,6.15),(1.862,.073,.008))
    for x in (-19.13,19.13):
        for j in range(13):
            box(s,"marble",(x,27.678+j*.506,6.151),(2.32,.278,.009))
    for j in range(-22,23):
        x=j*1.633
        for i in range(14):
            y=-39.481+i*1.014
            if abs(x)+.833>35+(y+39.89)*.921:continue
            box(s,"block"+str((j*7+i*11)%5),(x,y,.284),(1.623,1.004,.029),bevel=.006)
    for j in range(-9,10):
        box(s,"granite",(j*1.124,-24.09,.302),(1.113,7.569,.041),bevel=.009)
    for j in range(-77,78):
        box(s,"bronze",(j*.103,-28.094,.303),(.069,.295,.023))
    finish(s,"garden-site",root)
    for side in (-1,1):
        a=side*pi/2
        group=node("pool-front",root,az=a)
        s=skin()
        # Deep-set square lights beneath the pilasters.
        slabs(s,-24,24,.31,4.718,-26,.815,1.552)
        slabs(s,-24,24,7.627,10.897,-26,.817,1.552)
        for i in range(10):
            x=(i-4.5)*4.32
            slabs(s,x-1.043,x+1.043,4.71,7.639,-26,.734,1.042)
        for i in range(9):
            x=(i-4)*4.32
            box(s,"lobby",(x,-25.927,6.159),(2.262,.099,2.97))
            trimbox(s,x,-26.043,6.159,2.263,2.966,.198,.237,"mica")
            trimbox(s,x,-26.173,6.159,1.933,2.638,.052,.128,"bronze")
            box(s,"granite",(x,-26.123,4.781),(2.33,.647,.164),bevel=.017)
        for x in (-22.814,22.814):
            box(s,"pale-granite",(x,-25.88,6.159),(2.187,.227,2.939))
        for i in range(28):
            box(s,"quartz",((i-13.5)*1.718,-25.124,10.953),(1.708,1.929,.152),bevel=.015)
        finish(s,"recessed-windows",group)

# Assembly: pools
def pools(root):
    trees=[]
    for sign in (-1,1):
        p=node("water-garden",root)
        s=skin()
        def width(y):return 47.92-(y+26)*16.5/52
        def terrace(x,y,x2,y2,z,h,key):
            poly=[(sign*x,y),(sign*width(y),y),(sign*width(y2),y2),(sign*x2,y2)]
            prism(s,key,poly[::sign],z,h)
        terrace(26,-26,26,25,.237,.308,"graphite")
        terrace(29.6,-24,29.6,-14,.301,.387,"stream")
        for i in range(8):
            y=-14+4.875*i
            z=.387+.706*(i+1)
            terrace(29.623,y,29.623,y+4.879,.285,z,"wet")
            terrace(29.633,y+.012,29.633,y+4.857,z,z+.046,"stream")
            # A sequence of narrow intermediate spillways, aligned with the
            # longer return wall. The weir leaves a gap for a planted island.
            for j in range(5):
                x1=29.78
                x2=width(y)-.64
                Y=y-1.024+.206*j
                t=z+.05-.141*(4-j)
                box(s,"graphite",(sign*(x1+x2)/2,Y,t-.139),(x2-x1,.241,.296),bevel=.017)
                box(s,"stream",(sign*(x1+x2)/2,Y-.024,t+.036),(x2-x1-.05,.238,.042),bevel=.008)
                for a in range(2):
                    x=x1+.336+a*(x2-x1-.69)
                    box(s,"schist",(sign*x,Y,t+.007),(.643,.289,.318),bevel=.032)
            for j in range(4):
                T=y+j*1.218
                beam(s,"quartz",(sign*(width(T)-.206),T,z+.146),
                     (sign*(width(T+1.214)-.206),T+1.214,z+.146),.412,.368)
        box(s,"graphite",(sign*27.887,-21.14,.327),(3.648,9.637,.095),bevel=.014)
        for j in range(36):
            y=-16.36+j*1.157
            z=.37+(6.184-.37)*(j+1)/36
            box(s,"mica",(sign*27.886,y+.575,(.29+z)/2),(3.583,1.159,z-.299),bevel=.021)
            for i in range(3):
                box(s,"block"+str((i+j)%5),(sign*(26.691+1.192*i),y+.573,z),(1.181,1.142,.076),bevel=.012)
            for k in range(3):box(s,"batten",(sign*27.883,y+.066+k*.043,z+.04),(3.512,.017,.007))
            box(s,"mica",(sign*29.499,y+.558,z+.312),(.329,1.251,.77),bevel=.037)
            if j%2==0:rod(s,"porphyry",(sign*29.49,y+.236,z+.64),(sign*29.49,y+.236,z+1.018),.029)
        rod(s,"steel",(sign*29.49,-16.628,1.494),(sign*29.49,25.186,7.329),.042,20)
        for j in range(26):
            y=-26+j*2
            x=width(y)
            z=1.33+6.136*(j/25)**1.112
            a=vec(sign*(x-.21),y,z)
            b=vec(sign*(width(y+1.989)-.21),y+1.989,z)
            beam(s,"pale-granite",a,b,.396,.225)
            beam(s,"mica",a-vec(0,0,z/2-.132),b-vec(0,0,z/2-.132),.387,z-.244)
        for i in range(3):
            x,y,r,z=[(38.68,-20.511,3.197,.391),(35.43,-9.88,2.673,1.15),(34.16,.7,1.85,3.262)][i]
            at=(sign*x,y,0)
            drum(s,"graphite",r,z-.133,z+.592,64,at,.074)
            drum(s,"olive",r-.151,z+.511,z+.626,64,at,.026)
            ring(s,"schist",r-.073,z+.56,.087,64,8,at)
            trees.append((sign*x,y,z+.6,7.72-i*1.36,sign*i+.3,False))
        finish(s,"spillway-steps",p)
        s=skin()
        source=[sign+541]
        for i in range(8):
            y=-14+4.875*i
            z=.387+.706*(i+1)
            for j in range(5):
                Y=y-1.024+.206*j
                t=z+.05-.141*(4-j)
                count=round((width(y)-32.006)*4.9)
                x0=30.456
                x1=width(y)-1.309
                span=(x1-x0)/count
                for k in range(count):
                    x=sign*(x0+span*(k+.5))
                    # Bent curtain of water, broken lip line and individual foam trails.
                    d=sample(source,0,.044)
                    w=span*.504
                    path=[(Y-.061,t+.056),(Y-.116,t+.049),(Y-.156,t+.023),
                          (Y-.187-d*.2,t-.026),(Y-.221-d,t-.105)]
                    key="bubbles" if sample(source)<.5 else "stream"
                    rows=[[(x+u,v,h) for u in (w,-w)] for v,h in path]
                    loft(s,key,rows,closed=False,smooth=True)
                    if sample(source)<.386:
                        pipe(s,"foam",[(x,v,h+.006) for v,h in path],.009,5)
                    oval(s,"bubbles" if k%3 else "foam",(x,Y-.231,t-.081),
                         (w*1.126,.114,.033+sample(source)*.05),7,4,.308)
            for k in range(14):
                x=sign*sample(source,30.12,width(y)-1)
                yy=y+sample(source,.15,3.128)
                if abs(x)>width(yy)-.61:continue
                t=sample(source,.14,.397)
                pipe(s,"bubbles",[(x+cos(j*.13)*t,yy+sin(j*.13)*t,z+.049) for j in range(19)],.0042,5)
        finish(s,"cascades",p)
        s=skin()
        # Sculpted, perforated garden rocks. Vary the ring thickness over both
        # principal directions to keep the shadow openings irregular.
        for i in range(29):
            x,y,z=((31.48,-23.82,.365),(33.5,-15.705,.373),(41.02,-13.11,1.118),
                   (37.169,-4.277,2.536),(32.288,-1.289,2.553),(32.81,7.354,3.957))[i%6]
            x=sign*(x+sample(source,-.92,.92))
            y+=sample(source,-.6,.6)
            size=sample(source,.319,1.024)
            a=sample(source,-1.486,1.48)
            rows=[]
            for j in range(44):
                angle=tau*j/44
                core=size*(.658+.14*sin(3*angle+a)+.052*sin(7*angle-a))
                row=[]
                for k in range(18):
                    b=tau*k/18
                    r=size*(.328+.119*cos(5*angle+a)+.074*sin(7*angle+2*b)+sample(source,-.056,.056))
                    u=(core+r*cos(b))*cos(angle)
                    v=r*sin(b)+size*.16*sin(3*angle)
                    h=1.196*(core+r*cos(b))*sin(angle)
                    row.append((x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),max(.3,z+.36*size+h)))
                rows.append(row)
            loft(s,("granite","quartz","schist","pale-granite")[i%4],rows+[rows[0]],smooth=False)
        finish(s,"scholar-rocks",p)
    # Broadleaf canopy, with the branching rhythm and broken edge of a
    # clipped tree. Shared mesh, varied crown direction and scale on site.
    seeds=[49]
    def rnd(a,b):return sample(seeds,a,b)
    def fan(s,c,r,seed):
        rx,ry,rz=r,r*.95,r*.759
        crown(s,c,(rx*.84,ry*.79,rz*.85),seed,seeds)
        for i in range(39):
            a=i*2.4+.63
            t=rnd(-.91,1)
            d=sqrt(1-t*t)
            loc=c+vec(cos(a)*rx*d,sin(a)*ry*d,rz*t)*rnd(.734,1.13)
            key="foliage"+str(max(0,min(5,seed+(i%3-1))))
            for j in range(5):
                b=a+j*1.32
                u=vec(cos(b),sin(b),rnd(-.43,.95))*rnd(.009,.021)
                v=vec(-sin(b),cos(b),rnd(.11,.38))*.006
                k=loc+.56*u-vec(0,0,.00091)
                solid(s,key,[loc,k-v,loc+u*1.16,k+v])
    samples=[]
    for idx,(x,y,z,h,a,_) in enumerate(trees):
        if idx>=2:
            repeat(samples[idx%2],root,(x,y,z),a,h)
            continue
        s=skin()
        taper(s,"bark",[vec(0,0),vec(-.009,0,.197),vec(.012,.02,.312),vec(-.013,.02,.518)],.036,.013,11)
        for i in range(13):
            t=i*2.4
            c=vec(-.008,0,.194+.023*i)
            f=rnd(.14,.321)*(1-i*.036)
            q=vec(cos(t)*f,sin(t)*f,.587+.022*i)
            taper(s,"bark",[c,ramp(c,q,.43)+vec(0,0,-.045),q],.018,.006,8)
            for j in range(6):
                u=t+j*2.4
                k=q+vec(cos(u)*.104,sin(u)*.104,rnd(-.056,.104))
                taper(s,"cedar",[ramp(c,q,.74),k],.006,.002,6)
                fan(s,k,rnd(.104,.155),min(4,1+int(rnd(0,2.4))+i//7))
        obj=finish(s,"garden-tree",root,(x,y,z),a)
        obj.scale=(h,h,h)
        samples.append(obj)

# Assembly: forecourt
def forecourt(root):
    s=skin()
    # A low barrier and a pair of banks of planting leave the arch unobstructed.
    for sign in (-1,1):
        for j in range(13):
            x=sign*(10.118+2.069*j)
            box(s,"silver-edge",(x,-38.772,.869),(.097,.122,1.182),bevel=.017)
            box(s,"titanium",(x,-38.772,.363),(.247,.209,.127),bevel=.017)
            if j<12:
                for k in range(8):
                    y=-38.75
                    z=.44+k*.133
                    rod(s,"brass" if k==5 else "steel",(x,y,z),(x+sign*2.068,y,z),.024 if k!=5 else .041)
                box(s,"silver-edge",(x+sign*1.034,-38.771,1.479),(2.069,.16,.072),bevel=.023)
        for x,y,w in ((19.48,-29.056,12.7),(22.046,-36.818,17.94)):
            box(s,"mica",(sign*x,y,.596),(w,1.673,.604),bevel=.029)
            box(s,"turf",(sign*x,y,.904),(w-.159,1.534,.053),bevel=.023)
            for side in (-1,1):
                box(s,"granite",(sign*x,y+side*.793,.904),(w,.157,.131),bevel=.022)
        for i in range(6):
            x=sign*(8.78+i*2.671)
            drum(s,"steel",.114,.291,1.152,24,(x,-32.34,0),.027)
            ring(s,"graphite",.112,1.028,.018,20,8,(x,-32.34,0))
        for x in range(3):
            p=(sign*(28.271+x*1.109),-30.114,0)
            turn(s,"steel",[(.328,.31),(.32,.649),(.179,.895),(.131,1.211),(.064,11.772),(.031,11.833)],28,p)
            oval(s,"chrome",(p[0],p[1],11.881),(.121,.121,.121),16,9)
    finish(s,"forecourt-rails",root)
    s=skin()
    source=[63]
    for j in range(66):
        a=j*2.399
        z=(j+.5)/66
        r=.392*sqrt(1-z*z)
        p=(cos(a)*r,sin(a)*r,z*1.053)
        crown(s,p,(.135,.153,.167),int(sample(source,1,5)),source)
    for i in range(1439):
        a=i*2.3999
        z=sample(source,.063,1.1)
        d=.438*sqrt(1-min(1,z/1.1)**2)
        p=vec(d*cos(a),d*sin(a),z)
        q=p+vec(cos(a)*.09,sin(a)*.09,sample(source,-.027,.151))
        u=vec(-sin(a),cos(a),.42)*.032
        solid(s,"foliage"+str(i%5),[p,(p+q)*.5-u,q,(p+q)*.5+u])
    bush=None
    for side in (-1,1):
        for x,y,n,k in ((13.978,-29.064,8,1.573),(13.833,-36.82,16,1.081)):
            for j in range(n):
                p=(side*(x+k*j),y,.924)
                if bush:repeat(bush,root,p,j*.496,(.566 if y>-32 else .778)+sample(source,-.1,.139))
                else:bush=finish(s,"trimmed-shrub",root,p)
        for x,y,z,r in ((38.68,-20.511,.981,2.48),(35.43,-9.88,1.728,1.88),(34.16,.7,3.832,1.184)):
            for j in range(11):
                p=(side*(x+cos(tau*j/11)*r),y+sin(tau*j/11)*r,z)
                repeat(bush,root,p,side*j*.384,.392+sample(source,-.079,.17))
    grain={"block"+str(i):.145 for i in range(5)}
    grain.update({"granite":.233,"pale-granite":.152,"mica":.112,"quartz":.183,"schist":.252})
    masonry_surface("Garden Road granite",grain,"ashlar",1.54,384,17)
