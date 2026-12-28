"""Pyramide du Louvre · Cour Napoléon, Paris.

Metres. +Y towards Pavillon Sully, +X towards Denon. The visitor arrives
from the Carrousel on the negative Y axis. World Z=0 is the underside of
the exposed hall floor. G is the datum of the paved court, not the lowest
mesh in the study. Architectural controls and image sources are in JSON.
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


G=9.1
HALL=.1
APEX=21.64
BASE=17.71
KERB=.482
RAKE=BASE/APEX
HALF=(BASE-KERB*RAKE)/18
RISE=(APEX-KERB)/18
RUN=hypot(HALF,RISE)
UP=pt(0,HALF,RISE)/RUN
OUT=X.cross(UP)
EAST=46.52
SISTER=5.028
SILL=.532
CORNER=38.51
WIDE=1.964
SLOPE=atan2(UP.z,UP.y)

def palette():
    finishes.update({
        "steel-cast":("a3a39c",.724,.341),"wear":("596068",.748,.372),
        "strand":("777877",.784,.264),"stainless":("b3b1aa",.823,.221),
        "brushed":("9e9a91",.726,.318),"patina":("746a5a",.652,.356),
        "bead":("3c424d",.527,.242),"gutta":("17181d",.302,.505),
        "bronze":("564e47",.683,.291),"bronze-fine":("6a6259",.479,.362),
        "rose-gold":("ab8d66",.587,.344),"silver":("ddddd4",.905,.226),
        "gutter":("252837",.43,.437),"underside":("403d39",.584,.354),
        "flint":("838282",.169,.455),"rain":("747677",.311,.37),
        "captive":("404444",.623,.315),"lintel":("343339",.34,.419),
        "shale":("59585a",.143,.489),"soft-grey":("b7b6b0",.131,.393),
        "mastic":("595653",.063,.743),"cobble":("858384",.081,.593),
        "putty":("a39f97",.032,.647),"pave1":("92908f",.086,.567),
        "pave2":("9c9b98",.062,.581),"pave3":("908e8a",.083,.538),
        "pave4":("969595",.058,.631),"pave5":("8c8a88",.055,.601),
        "basin":("3c434b",.568,.221),"dressed":("686869",.197,.379),
        "lagoon":("5b7779",.778,.126),"jet":("b9d0d0",.275,.153),
        "ripples":("71908c",.726,.182),"wet":("576463",.521,.245),
        "travertine":("dbcab2",.042,.462),"rivoli":("d3bf9f",.041,.493),
        "ville":("ddc9ac",.029,.494),"beaune":("e3ceb3",.027,.514),
        "tile":("d4bfa1",.063,.346),"tile2":("dfccad",.067,.313),
        "tile3":("e5d1b4",.058,.32),"tile4":("d7c2a5",.042,.367),
        "tile5":("e0caad",.049,.381),"sill":("a79176",.045,.403),
        "chaux":("c0af98",.041,.568),"loire":("efe1cd",.066,.543),
        "coal":("25232a",.227,.457),"ink":("141217",.182,.439),
        "linen":("e1ddd2",.081,.51),"umber":("433530",.262,.463),
        "mahogany":("553b31",.223,.386),"maple":("b4815b",.138,.413),
        "almond":("ead3ab",.133,.482),"wine":("782b36",.115,.371),
    })
    if "optical" not in materials:
        paint("optical","91b1c9",.509,.102,.189)
        paint("lamina","a2bdcd",.341,.134,.057)
        paint("interlayer","56817e",.41,.243,.68)
        paint("edge","406565",.418,.211,.646)
        paint("matte","9ab2c2",.448,.187,.332)
        paint("door","8eabad",.483,.12,.197)
        paint("guard","829c9b",.377,.115,.132)
        paint("well","8e9ca0",.51,.148,.313)
        paint("splash","e2eeeb",.309,.224,.663)
        paint("spray","e0efef",.246,.183,.454)
        paint("glow","ffe3ae",.05,.294,1,2.7)
        paint("diffuser","fff3dd",.053,.227,1,1.02)
        paint("signal","7ddaa6",.11,.284,1,.67)
        paint("stop","df5638",.11,.326,1,1.02)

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


def tile(j,k):
    return ("tile","tile2","tile3","tile4","tile5")[(23*j+11*k+j*k*13+j*j*41)%71%5]

def pane_pt(i,j,n=18):
    # The converging diagonals are addressed by row, then by the left
    # vertex within that row. A diamond joins adjacent node pairs.
    g=HALF if n==18 else SISTER*sqrt(.5)/4
    b=KERB if n==18 else SILL
    return pt((2*i+j-n)*g,(j-n)*g,G+b+(RISE*j if n==18 else g*j/RAKE))

def in_opening(i,j):
    return j<2 and 6<i and i+j<12

def joint(i,j,d=.197,n=18):
    # Ridge chords belong to two faces. Their centres meet exactly, even
    # at the unequal glazing depths of crown, floor and diagonal lattice.
    p=pane_pt(i,j,n)
    if j==n:return p-Z*(d/OUT.z)
    a=1 if i==0 else -1 if i+j==n else 0
    return p-d*OUT-X*(a*OUT.y*d)

def fixings(s,k,a,b,r,ends=True):
    v=(b-a).normalized()
    rod(s,k,a,b,r,9)
    for p,d in ((a,v),(b,-v)) if ends else ((a,v),):
        rod(s,"steel-cast",p,p+d*.128,r*2.37,11)
        rod(s,"stainless",p+.095*d,p+.172*d,r*1.77,11)
        rod(s,"wear",p+.125*d,p+.151*d,r*2.86,6)

def at_grade(x,y):return pt(x,y,G)


# --- Hall Napoléon -----------------------------------------------------
# Perspective study of the free-spanning stair. Local U runs diagonally
# away from the central pier, V towards the entrance belvedere.
ARM=10.415
GAP=4.34
AZ=-Q*.5
CENTER=pol(AZ,ARM)-ort(AZ)*GAP
TREADS=60
DH=(G-HALL)/TREADS
TURN=9*D
LANDING=-12*D
INNER=2.21
OUTER=4.478
END_U=OUTER*cos(LANDING-AZ)
END_V=OUTER*sin(LANDING-AZ)
LIP=1.50
BAY=16.91
MID=HALL+4.32

def baluster(s,points,h=1.016,r=.026,base=.092):
    # Laminated return panels set into a recessed shoe. No fictitious
    # posts below a cantilever or through uninterrupted panels.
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

# Assembly: glazing
def glazing(root):
    palette()
    root["courtyard_grade_m"]=G
    root["hall_floor_m"]=HALL
    root["pyramid_above_grade_m"]=APEX
    root["plan_edge_m"]=2*BASE
    root["display_state"]="Lift extended, bridge at the belvedere"
    def leaf(n,half):
        s=skin()
        origin_pt=pane_pt(0,0,n)
        p=pane_pt(1,0,n)-origin_pt
        u=pane_pt(0,1,n)-origin_pt
        sheet=[O,p,u] if half else [O,p-u,p,u]
        center=p*.5
        mask=[v.lerp(center,.039) for v in sheet]
        if half:
            mask[0]+=UP*.026+X*.018
            mask[1]+=UP*.026-X*.018
        # Two ten-millimetre leaves and an edge-visible 1.52 mm interlayer.
        # Only the outer optical interfaces are active over the broad faces.
        def lam(k,depth):solid(s,k,[v-OUT*depth for v in mask])
        lam("optical" if n==18 else "matte",.003)
        solid(s,"lamina",[v-OUT*.02452 for v in reversed(mask)])
        for lo,hi,k in ((.003,.013,"edge"),(.013,.01452,"interlayer"),(.01452,.02452,"edge")):
            loft(s,k,[[v-OUT*d for v in mask] for d in (hi,lo)],smooth=False)
        return s
    bank={}
    def place(name,par,n,i,j,half):
        p=pane_pt(i,j,n)
        if name in bank:repeat(bank[name],par,p)
        else:bank[name]=finish(leaf(n,half),name,par,p)
    def skin_one(par,n,door):
        label="main-" if n==18 else "small-"
        for j in range(n):
            for i in range(n-j):
                if door and (j==0 and 6<=i<12 or j==1 and 6<=i<11):continue
                # Four triangular panes reappear at the transom. Without
                # this cut the western face would have six bottom halves
                # and nine extra lozenges crossing the public entrance.
                half=j==0 or (door and j==2 and 6<=i<10)
                place(label+("triangle" if half else "diamond"),par,n,i,j,half)
    for k in range(4):
        par=node("grand-vitrage",root,az=k*Q)
        skin_one(par,18,k==0)
    for k in (1,2,3):
        par=node("sister-skylight",root,pol(k*Q,EAST))
        for a in range(4):
            skin_one(node("small-vitrage",par,az=(a+.5)*Q),4,False)

# Assembly: muntins
def muntins(root):
    palette()
    def rail(s,a,b,edge=False):
        u=(b-a).normalized()
        v=OUT
        tangent=u.cross(v).normalized()
        a+=u*(.001 if edge else .009)
        b-=u*(.191 if b.z>=G+APEX-.001 else .001 if edge else .009)
        def strip(k,l,r,z,h):
            beam(s,k,a+tangent*l-v*z,b+tangent*l-v*z,r,h,v)
        strip("gutta",0,.096 if edge else .078,.031,.014)
        strip("bead",0,.076 if edge else .053,.064,.059)
        strip("gutter",0,.034,.015,.030)
        strip("wear",0,.023,.004,.006)
        for side in (-1,1):
            strip("steel-cast",.024*side,.005,.083,.021)
            strip("bronze-fine",.034*side,.004,.027,.008)
        if edge:
            # Cap is split along the ridge, one dark folded leg each side.
            axis=1 if (a+b).x<0 else -1
            strip("bead",axis*.041,.078,.022,.031)
            strip("gutta",axis*.084,.011,.018,.017)
            strip("wear",axis*.076,.004,.008,.004)
    def framing(s,n,door):
        for j in range(n):
            for i in range(n-j):
                u=pane_pt(i,j+1,n)
                for a in (i,i+1):
                    if door and (in_opening(a,j) or in_opening(i,j+1)):continue
                    e=(i==0 and a==i or i+j==n-1 and a==i+1)
                    rail(s,pane_pt(a,j,n),u,e)
                if (j==0 and not(door and 6<=i<12)) or (door and j==2 and 6<=i<10):
                    p=pane_pt(i,j,n)
                    q=pane_pt(i+1,j,n)
                    rail(s,p,q)
                    beam(s,"bead",p-.071*OUT,q-.071*OUT,.129,.091,OUT)
        # Small caps and silicone grommets between intersecting beads.
        for j in range(1,n-1):
            for i in range(1,n-j):
                if door and in_opening(i,j):continue
                p=pane_pt(i,j,n)
                rod(s,"gutta",p-.076*OUT,p-.003*OUT,.035,18)
                rod(s,"titanium",p-.009*OUT,p,.018,14)
                rod(s,"seal",p-.002*OUT,p+.0006*OUT,.009,6)
    for k in range(2):
        s=skin()
        framing(s,18,k==0)
        src=finish(s,"main-mullion",root,az=k*Q)
        if k:
            for j in (2,3):repeat(src,root,az=j*Q)
    s=skin()
    framing(s,4,False)
    src=None
    for k in (1,2,3):
        a=pol(k*Q,EAST)
        for j in range(4):
            if src: repeat(src,root,a,(j+.5)*Q)
            else:src=finish(s,"small-mullion",root,a,(j+.5)*Q)

# Assembly: feet
def feet(root):
    palette()
    def shoe(n):
        s=skin()
        p=pane_pt(0,0,n)
        x=p.x
        v=(pane_pt(1,0,n)-p).x
        h=p.z-G
        front=-p.y+h*RAKE
        for a,b,k in ((0,.144,"flint"),(.147,h-.112,"rain"),
                (h-.112,h-.081,"gutta"),(h-.08,h-.025,"bead"),
                (h-.024,h,"gutter")):
            for j in range(n):
                # Ashlar, recess and a two-fold metal flashing.
                rows=[]
                for z in (a,b):
                    r=front-z*RAKE
                    l=(j*2/n-1)*r+.002
                    u=((j+1)*2/n-1)*r-.002
                    bore=front-h*RAKE-.047
                    rows.append([pt(l,-r,G+z),pt(u,-r,G+z),
                        pt(u*bore/r,-bore,G+z),pt(l*bore/r,-bore,G+z)])
                loft(s,k,rows,smooth=False,caps=True)
        rect(s,"gutter",x,-front+.48,G,-x,-front+.824,G+.045)
        beam(s,"brushed",(-x,-front+.802,G+.048),(x,-front+.802,G+.048),.039,.055)
        for j in range(n):
            m=p+X*(j+.5)*v
            # Recessed vents just inside the metal sill.
            for a in range(3):
                c=m+X*((a-1)*v*.26)-UP*.058
                box(s,"coal",c,(.073,.014,.007),tilt=SLOPE)
            if n==18:
                q=m+pt(0,.25,-.381)
                box(s,"wear",q,(1.012,.252,.123),bevel=.013)
                box(s,"gasket",q+.062*Z,(.996,.235,.009),bevel=.004)
                for a in range(4):
                    d=q+pt((a-1.5)*.234,0,.067)
                    drum(s,"brushed",.101,0,.039,20,d,.003)
                    drum(s,"captive",.091,.036,.047,20,d)
                    drum(s,"diffuser",.076,.048,.052,20,d)
        return s
    # Open the entire west apron for the recessed entrance. The granite
    # plinth is continuous on the other three sides.
    s=shoe(18)
    orig=finish(s,"stone-base",root,az=Q)
    for a in (2,3):repeat(orig,root,az=a*Q)
    s=shoe(4)
    for n in range(1,4):
        p=pol(n*Q,EAST)
        for j in range(4):
            if n==1 and not j:src=finish(s,"sister-base",root,p,Q/2)
            else: repeat(src,root,p,Q*(j+.5))
    # Two west returns share the same coping, with a level lobby door.
    s=skin()
    for k in (-1,1):
        for j in range(6):
            for a,b,c in ((0,.139,"flint"),(.142,.397,"rain"),(.401,KERB,"bead")):
                rows=[]
                for z in (a,b):
                    r=BASE-z*RAKE
                    l,u=sorted([k*q*r/9 for q in (j+3,j+4)])
                    rows.append([pt(l+.002,-r,G+z),pt(u-.002,-r,G+z),
                                 pt((u-.002)*17.27/r,-17.27,G+z),
                                 pt((l+.002)*17.27/r,-17.27,G+z)])
                loft(s,c,rows,smooth=False,caps=True)
    finish(s,"entrance-sill",root)

# Assembly: hips
def hips(root):
    palette()
    def pinnacle(s,n):
        p=pane_pt(0,n,n)
        h=.143
        r=h*RAKE+.006
        loft(s,"wear",[[p+pt(i*r,j*r,-h) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],[p]],smooth=False,caps=False)
        drum(s,"captive",.116,-.418,-.219,48,p,.011)
        drum(s,"brushed",.156,-.415,-.336,48,p,.012)
        drum(s,"chrome",.063,-.427,-.408,40,p,.006)
        for j in range(8):
            drum(s,"steel-cast",.015,-.428,-.411,6,p+pol(j*Q/2,.113))
    def ridge(s,n):
        u=pane_pt(0,0,n)
        end=pane_pt(0,n,n)
        v=(end-u).normalized()
        N=pt(-1,-1,RAKE*2).normalized()
        beam(s,"gutta",u-N*.019,end-N*.019-v*.229,.067,.023,N)
        # Paired roof pressing, with an uninterrupted spine below every butt.
        beam(s,"bead",u-N*.007,end-N*.007-v*.21,.054,.013,N)
        rod(s,"titanium",u-N*.007,end-N*.007-v*.225,.007,10)
        for j in range(n):
            p=joint(0,j,.197,n)
            q=joint(0,j+1,.197,n)
            rod(s,"stainless",p,q,.064 if n==18 else .043,28)
            for f in (.086,.914):
                a=p.lerp(q,f)
                rod(s,"wear",a-v*.017,a+v*.017,.075 if n==18 else .055,20)
            if j:
                c=pane_pt(0,j,n)
                rod(s,"brushed",c-.011*N,p,.035,20)
                oval(s,"steel-cast",p,(.099,)*3,18,10)
                for a in (-1,1):
                    b=c+pt(a*.041,-a*.041,0)-N*.064
                    beam(s,"seal",b-.023*v,b+.023*v,.066,.039,N)
                if j<n-1:
                    h=joint(0,j,.974,n)
                    rod(s,"wear",p,h,.035,21)
                    oval(s,"steel-cast",h,(.088,)*3,20,11)
                    if n==18:
                        b=joint(0,j+1,.974,n) if j<n-2 else q
                        fixings(s,"strand",h,b,.013)
                        fixings(s,"steel-cast",p,b,.0085)
                        fixings(s,"steel-cast",q,h,.0085)
                    if j==1:
                        fixings(s,"strand",joint(0,0,.197,n),h,.011)
        a=joint(0,0,.197,n)
        box(s,"wear",a-Z*.103,(.244,.244,.137),bevel=.016)
        box(s,"stainless",a-Z*.061,(.21,.21,.094),bevel=.006)
    s=skin()
    pinnacle(s,18)
    finish(s,"pinnacle",root)
    s=skin()
    ridge(s,18)
    radial_set(s,"main-hip",root)
    for k in (1,2,3):
        p=pol(k*Q,EAST)
        if k==1:
            s=skin()
            pinnacle(s,4)
            src=finish(s,"sister-apex",root,p)
            s=skin()
            ridge(s,4)
            bank=radial_set(s,"sister-hip",root,4,p,Q/2)
        else:
            repeat(src,root,p)
            for j in range(4):repeat(bank,root,p,(j+.5)*Q)

# Assembly: trusses
def trusses(root):
    palette()
    # Run from the perimeter shoes to a hip. Sixteen depths in plan
    # in both diagonal families. The shortest edge stub is part of the shoe.
    def panel(s,begin,end,n=18):
        a,h=begin
        b,j=end
        p=joint(a,h,.197,n)
        q=joint(b,j,.197,n)
        if n==18:
            R=.045 if h<=5 else .033 if h>=13 else .041
        else:R=.032
        axis=(q-p).normalized()
        rod(s,"stainless",p,q,R,18)
        for v,u in ((p,axis),(q,-axis)):
            rod(s,"steel-cast",v+.036*u,v+.103*u,R+.009,16)
            rod(s,"wear",v+.096*u,v+.107*u,R+.012,16)
        # Under each compression tube are a prestressed under-chord and a
        # pair of web ties landing on the opposite fork of the next casting.
        P=joint(a,h,.974,n)
        Q1=joint(b,j,.974,n)
        if h==0 or h==n-1:P=p
        if j>=n-1:Q1=q
        if h==0 and j>=n-1:return
        if h<=n-2:
            fixings(s,"strand",P,Q1,.0125 if n==18 else .0065)
            if h>0:
                fixings(s,"steel-cast",p,Q1,.0068)
                if j<n-1:fixings(s,"steel-cast",P,q,.0068)
    bank={}
    def face_trusses(parent,n,door):
        for side in (-1,1):
            for i in range(1,n):
                key=(n,i,side,door and 6<i<12)
                if key in bank:
                    repeat(bank[key],parent)
                    continue
                s=skin()
                for h in range(n-i):
                    a=i if side==1 else n-i-h
                    b=a if side==1 else a-1
                    if door and (in_opening(a,h) or in_opening(b,h+1)):continue
                    panel(s,(a,h),(b,h+1),n)
                if n!=18:label="petite-diagonal"
                elif i<n-1:label="diagonal-truss"
                else:label="heel-chord"
                if s["v"]:bank[key]=finish(s,label,parent)
    for k in range(4):
        par=node("tension-face",root,az=k*Q)
        face_trusses(par,18,k==0)
    # Smaller rooflights have their own shorter oblique chords.
    for k in (1,2,3):
        for j in range(4):
            par=node("sister-struts",root,pol(k*Q,EAST),(j+.5)*Q)
            face_trusses(par,4,False)

# Assembly: castings
def castings(root):
    palette()
    # A local X, UP, OUT coordinate system for the pierced fork and its pins.
    # One edit at a hub propagates to every instance, including the sisters.
    def hub():
        s=skin()
        for u,v,r,k in ((.07,.131,.066,"steel-cast"),(.119,.273,.048,"stainless"),
                        (.158,.229,.071,"brushed"),(.253,.847,.029,"steel-cast"),
                        (.821,.943,.041,"wear"),(.922,1.025,.056,"brushed"),
                        (.469,.533,.047,"brushed"),(1.018,1.034,.049,"steel-cast")):
            rod(s,k,-u*OUT,-v*OUT,r,24)
        for d in (.274,.818,.902,.927,.527):
            rod(s,"wear",-OUT*d,-OUT*(d+.006),.046,20)
        for a in (1,-1):
            axis=(X*HALF+UP*(RUN*a)).normalized()
            p=-OUT*.197
            rod(s,"steel-cast",p-axis*.107,p+axis*.107,.051,20)
        # Through clevis at the chord and a split saddle at the horizontal belt.
        for h in (.114,.226):
            beam(s,"wear",-.076*X-OUT*h,.076*X-OUT*h,.134,.023,OUT)
            for i in (-1,1):
                for j in (-1,1):
                    q=pt(i*.056,0,0)+UP*(j*.047)-OUT*h
                    rod(s,"chrome",q-.021*OUT,q+.02*OUT,.009,6)
        q=-.5*OUT
        rod(s,"chrome",q-X*.096,q+X*.096,.024,16)
        for i in (-1,1):
            p=q+X*(i*.066)
            rod(s,"steel-cast",p-X*.009,p+X*.009,.034,16)
            rod(s,"wear",p-UP*.043,p+UP*.043,.011,10)
        # Flattened steel cheeks and eight forked seats. The shoulders are
        # wider at the mating surface, narrow at the heads of the web ties.
        for z,w,t in ((.934,.091,.014),(1.012,.09,.014)):
            c=-OUT*z
            beam(s,"brushed",c-X*w,c+X*w,.166,t,OUT)
            for i in (-1,1):
                for j in (-1,1):
                    v=c+i*.066*X+j*.059*UP
                    rod(s,"wear",v-OUT*.017,v+OUT*.018,.013,6)
                    rod(s,"steel",v-.019*OUT,v-.013*OUT,.015,12)
        for i in (-1,1):
            for j in (-1,1):
                axis=(X*(i*HALF)+UP*(j*RUN)).normalized()
                normal=axis.cross(OUT)
                c=axis*.093-OUT*.974
                for side in (-1,1):
                    d=c+side*.021*normal
                    beam(s,"steel-cast",d-axis*.057,d+axis*.031,.016,.073,OUT)
                    rod(s,"brushed",d-normal*.008+axis*.03,d+normal*.008+axis*.03,.036,15)
                p=c+axis*.029
                rod(s,"chrome",p-.039*normal,p+.039*normal,.014,14)
                rod(s,"wear",p-.046*normal,p-.033*normal,.021,6)
                rod(s,"wear",p+.033*normal,p+.046*normal,.021,6)
        return s
    def baseplate():
        s=skin()
        box(s,"steel-cast",(0,0,-.469),(.295,.431,.042),bevel=.009)
        box(s,"brushed",(0,0,-.422),(.262,.363,.099),bevel=.016)
        for i in (-1,1):
            for j in (-1,1):
                p=pt(i*.092,j*.128,-.394)
                drum(s,"titanium",.026,0,.023,16,p)
                drum(s,"chrome",.021,.023,.046,6,p)
            pts=[(-.132,-.4),(.163,-.4),(.093,-.133),(.062,-.075),
                 (0,-.057),(-.071,-.081),(-.09,-.136)]
            stamp(s,"steel-cast",O,Y,pts,i*.058-.012,i*.058+.012,.004)
        rod(s,"brushed",-.109*X-.125*Z,.109*X-.125*Z,.038,24)
        rod(s,"wear",-.09*X-.125*Z,.09*X-.125*Z,.051,16)
        rod(s,"stainless",-OUT*.197-.153*Y,-OUT*.024-.153*Y,.044,20)
        return s
    src=None
    for k in range(4):
        par=node("crossings",root,az=Q*k)
        for j in range(1,17):
            for i in range(1,18-j):
                if not k and in_opening(i,j):continue
                p=pane_pt(i,j)
                if src:repeat(src,par,p)
                else:src=finish(hub(),"stainless-node",par,p)
        for i in range(1,18):
            if not k and in_opening(i,0):continue
            p=pane_pt(i,0)+.153*Y
            if k==0 and i==1:shoe=finish(baseplate(),"base-pin",par,p)
            else:repeat(shoe,par,p)
    for k in (1,2,3):
        for j in range(4):
            par=node("sister-hubs",root,pol(k*Q,EAST),(j+.5)*Q)
            for h in (1,2):
                for i in range(1,4-h):
                    repeat(src,par,pane_pt(i,h,4),name="sister-pin")
            for i in (1,2,3):repeat(shoe,par,pane_pt(i,0,4)+.153*Y)

# Assembly: hoops
def hoops(root):
    palette()
    # Sixteen square belts. Where the first belt meets the doorway the
    # ends rise to the transfer at the lintel rather than spanning the void.
    for j in range(1,17):
        s=skin()
        d=.5
        c=joint(0,j,d)
        r=-c.y
        for k in range(4):
            a=Q*k
            for i in range(18-j):
                m=joint(i,j,d)
                n=joint(i+1,j,d)
                if k==0 and j==1:
                    if i==6:n=joint(6,2,d)
                    elif i==10:m=joint(10,2,d)
                    elif 6<i<10:continue
                p=pol(a,-m.y,m.z,m.x)
                q=pol(a,-n.y,n.z,n.x)
                fixings(s,"strand",p,q,.0095)
            p=pol(a,r,c.z,-r)
            oval(s,"steel-cast",p,(.074,)*3,17,10)
            for axis in (ort(a),pol(a)*-1):
                rod(s,"brushed",p,p+axis*.171,.022,16)
                rod(s,"wear",p+axis*.166,p+axis*.219,.024,6)
        finish(s,"tension-belt",root,belt=j)
    s=skin()
    for j in range(1,3):
        for i in range(4-j):
            fixings(s,"strand",joint(i,j,.5,4),joint(i+1,j,.5,4),.006)
    for k in (1,2,3):
        p=pol(k*Q,EAST)
        if k==1:src=radial_set(s,"sister-ties",root,4,p,.5*Q)
        else:
            for j in range(4):repeat(src,root,p,(j+.5)*Q)

# Assembly: terrace
def terrace(root):
    palette()
    # Narrow granite joints are aligned across the entire parvis. Openings
    # are genuine cuts through the podium, also under each diagonal lantern.
    r=55.1
    a=16.91
    lamp=5.62
    lights=[(0,EAST),(-EAST,0),(EAST,0)]
    holes=[(-a,-a,a,a)]+[(x-lamp,y-lamp,x+lamp,y+lamp) for x,y in lights]
    s=skin()
    slab_boxes(s,"travertine",(-r,-44,r,r),holes,G-.088,.656)
    slab_boxes(s,"mastic",(-r,-44,r,r),holes,G-.032,.061)
    for x,y in lights:
        for k in range(4):
            def line(u,b):
                p=pol(k*Q,b,0,u)
                return (p.x+x,p.y+y)
            verts=[line(.0,lamp),line(lamp,lamp),line(lamp,0)]
            prism(s,"travertine",verts,G-.744,G-.032)
    finish(s,"court-slab",root)
    # Individual large-format flags in the two public approaches. Retain
    # the rotated corners of the three skylight openings when clipping.
    def clip(v,x,y):
        b=lamp
        for k in range(4):
            def cut(p):
                X1=p[0]-x
                Y1=p[1]-y
                return X1*(1 if k<=1 else -1)+Y1*(1 if k%2 else -1)-b
            if all(cut(p)>=0 for p in v):return [v]
        result=[]
        for k in range(4):
            if not v:break
            def f(p):
                return (p[0]-x)*(1 if k<=1 else -1)+(p[1]-y)*(1 if k%2 else -1)-b
            inner=[]
            outer=[]
            for p,q in zip(v,v[1:]+v[:1]):
                z,w=f(p),f(q)
                if (z>0)!=(w>0):
                    t=z/(z-w)
                    m=(p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]))
                    inner.append(m)
                    outer.append(m)
                if w<=0:inner.append(q)
                else:outer.append(q)
            if len(outer)>2:result.append(outer)
            v=inner
        return result
    s=skin()
    tile_keys=("pave1","pave2","pave3","pave4","pave5")
    ordinate=sorted([1.45*i for i in range(-38,39)]+[-a,a])
    northing=[-44]+[p for p in ordinate if p>-44]
    for i,(l0,u0) in enumerate(zip(ordinate,ordinate[1:])):
        l,u=l0+.0028,u0-.0028
        for j,(d0,b0) in enumerate(zip(northing,northing[1:])):
            d,b=d0+.0028,b0-.0028
            if abs(l+u)<2*a and abs(d+b)<2*a:continue
            outline=[(l,d),(u,d),(u,b),(l,b)]
            pieces=[outline]
            for x,y in lights:
                if abs(x-l)<7.5 and abs(y-d)<7.5:pieces=clip(outline,x,y)
            pick=(j*1277+i*511+i*j*339+i*i*13)%377
            for pts in pieces:
                if len(pts)>2:
                    prism(s,tile_keys[pick%5] if pick%233!=1 else "putty",pts,G-.041,G)
    finish(s,"flagstones",root)

# Assembly: pools
def pools(root):
    palette()
    # The three inner triangles run right up to the pyramid. Two smaller
    # west pools flank the approach. The largest pair is on the Sully side.
    def inset(curve_,d):
        out=[]
        for a,b,c in zip(curve_[-1:]+curve_[:-1],curve_,curve_[1:]+curve_[:1]):
            u=(a-b).normalized()
            v=(c-b).normalized()
            w=(u+v).normalized()
            out.append(b+w*(d/(w.cross(v).length)))
        return out
    def edge(s,outer,inner,z1,z2,k):
        for j in range(3):
            p,q=outer[j-1],outer[j]
            a,b=inner[j-1],inner[j]
            solid(s,k,[p+z1*Z,q+z1*Z,b+z2*Z,a+z2*Z])
    def pan(tri,c,samples):
        out=[at_grade(x,y) for x,y in tri]
        s=skin()
        trough=inset(out,.014)
        prism(s,"mastic",[(p.x,p.y) for p in trough],G-.002,G+.122)
        for a,b,z,h,k in ((.054,.054,.058,.219,"shale"),(.054,0,.219,.244,"flint"),
                         (0,0,.244,.341,"dressed"),(0,.015,.341,.363,"granite"),
                         (.015,.454,.363,.372,"rain"),(.454,.464,.372,.338,"shale"),
                         (.464,.464,.338,.135,"gutter"),(.464,.578,.135,.135,"gutter"),
                         (.578,.578,.135,.377,"basin"),(.578,.607,.377,.386,"zinc")):
            edge(s,inset(out,a),inset(out,b),z,h,k)
        # Drain slot and narrow mitred granite strips.
        for i in range(3):
            a,b=out[i-1],out[i]
            r,t=inset(out,.447)[i-1],inset(out,.447)[i]
            count=round((b-a).length/1.36)
            axis=(b-a).normalized()
            for j in range(1,count):
                p=a.lerp(b,j/count)
                q=r.lerp(t,j/count)
                beam(s,"shale",p+.362*Z,q+.372*Z,.005,.003)
            for j in range(count):
                p=a.lerp(b,(j+.3)/count)+.291*Z
                beam(s,"gasket",p-.086*axis,p+.086*axis,.014,.046)
                beam(s,"glow",p-.071*axis,p+.071*axis,.016,.032)
        a,b,d=inset(out,.6)
        # Triangular barycentric mesh. Decreasing amplitude with radius and
        # two reflected wave fronts give a light breeze across the water.
        last=None
        m=samples
        for j in range(m+1):
            current=[]
            for i in range(m+1-j):
                p=a+(b-a)*(i/m)+(d-a)*(j/m)
                x=p.x-c[0]
                y=p.y-c[1]
                r=hypot(x,y)
                v=.00179*sin(4.38*x-3.867*y+.74*sin(2*x))+.0013*sin(x+7.116*y)
                v+=.014*sin(12.33*r+.4*sin(8.83*x+2.3*y))*exp(-.241*r)
                v+=.0066*sin(5.731*r-1.09*x)*exp(-.134*r)
                z=.391+v
                current.append(len(s["v"]))
                s["v"].append((p.x,p.y,G+z))
            if j:
                for i in range(len(current)):
                    face(s,"lagoon",[last[i],last[i+1],current[i]],True)
                    if i+1<len(current):
                        face(s,"lagoon",[last[i+1],current[i+1],current[i]],True)
            last=current
        return s
    r=BASE+.035
    s=pan([(-r,-r),(0,-2*r),(r,-r)],(0,-23.04),152)
    src=finish(s,"inner-basin",root,az=Q)
    repeat(src,root,az=2*Q)
    repeat(src,root,az=3*Q)
    o=CORNER
    d=1.641
    u=(o+d)*.5
    s=pan([(d,-o),(o,-o),(u,-u)],(u,-33.17),158)
    src=finish(s,"carrousel-basin",root)
    repeat(src,root,(-u*2,0,0))
    s=pan([(o,d),(o,o),(d,o)],(27.72,27.72),214)
    src=finish(s,"sully-basin",root)
    repeat(src,root,az=Q)

# Assembly: fountains
def fountains(root):
    palette()
    stream=[8671]
    def unit():
        stream[0]=(stream[0]*16807)%2147483647
        return stream[0]/2147483647
    def fan(s,x,y,height,r,lane,hull=False):
        p=pt(x,y,0)
        q=pol(lane,r*.47)
        drum(s,"wear",r*1.69,-.115,.037,14,p)
        drum(s,"chrome",r*1.25,.017,.068,16,p)
        drum(s,"brass",r*1.14,.064,.098,16,p,.003)
        # Gravity parabola. The leading breakup is tapered, the returning
        # sheet resolves to fine elliptical drops above the impact ring.
        def path(t):
            z=height*t*(2-t)
            return p+pt(.046*height*t*t+.05*sin(lane)*t,.064*height*t*t, z)+q*(t*3)
        for i in range(3 if hull else 2):
            offset=lane+tau*i/3
            v=pol(offset,1)
            w=ort(offset)
            pts=[]
            rs=[]
            for j in range(29):
                t=(1.025+.344*i)*j/28
                noise=r*(.246+1.44*t*t)*(unit()-.5)
                pts.append(path(t)+w*noise+v*(noise*.86+r*.65*sin(t*9+offset)))
                rs.append(r*(.49 if i else 1.19)*(1-.317*t)*(.78+.75*unit()))
            tube(s,("splash","spray","spray")[i],pts,rs,8)
        for j in range(146 if hull else 250):
            t=.28+1.72*unit()
            d=r*(1+t*3.3)*unit()
            a=tau*unit()
            p1=path(t)+pol(a,d,r*2*(unit()-.5))
            v=r*(.097+.403*unit()**2)
            if p1.z>0:
                oval(s,"splash" if j%3 else "spray",p1,(v,v,v*(1+abs(t-1)*3)),5,3)
        c=path(2)
        for j in range(38 if hull else 85):
            v=.009+.042*unit()
            t=unit()
            a=c+pol(unit()*tau,t*r*9,.117*unit()*(1-t))
            oval(s,"splash",a,(v*1.24,v,.041+v),6,3)
    def waves(s,x,y,r):
        for n in range(9):
            a=tau*unit()
            u=r+.2*n
            angles=circle(a,a+2.5+unit()*3.58,96)
            path=[pt(x,y,.003)+pol(j,u+.031*sin(9*j+n),.0074*sin(j*12+.47*n)) for j in angles]
            tube(s,"ripples",path,[.002+.0038*sin(k*pi/96) for k in range(97)],5)
    def single():
        s=skin()
        drum(s,"basin",.244,-.072,.005,72)
        ring(s,"titanium",.191,.018,.026,72,10)
        for j in range(12):
            a=tau*j/12
            drum(s,"wear",.015,0,.024,6,pol(a,.139))
        fan(s,0,0,3.835,.051,Q/3)
        for j in range(6):
            p=pol(j*tau/6,.092)
            fan(s,p.x,p.y,3.31+.404*unit(),.019,j*tau/6)
        waves(s,0,0,.51)
        return s
    water=G+.389
    src=finish(single(),"central-spray",root,(23.04,0,water))
    for j in (2,3):
        repeat(src,root,pol(j*Q,23.04,water),az=(j-1)*.38)
    for k in (-1,1):
        repeat(src,root,(k*20.075,-33.17,water),az=k*.321)
    s=skin()
    for j in range(60):
        a=tau*j/60
        p=pol(a,2.932)
        drum(s,"wear",.033,-.152,.133,12,p)
        drum(s,"brushed",.049,.093,.151,12,p,.007)
        drum(s,"bronze",.027,.145,.196,12,p)
        if j%4==0:
            w=pol(a,2.609)
            drum(s,"captive",.089,-.108,.014,16,w)
            drum(s,"led",.074,.012,.029,16,w)
    ring(s,"zinc",2.932,-.018,.051,144,10)
    for m,r,h,t in ((1,0,5.64,.073),(7,.263,5.31,.066),(12,.613,4.883,.063),
                    (18,1.043,4.273,.07),(24,1.444,3.583,.071),(29,1.823,1.094,.051)):
        if r:ring(s,"steel-cast",r,-.035,.041,max(48,m*3),9)
        for j in range(m):
            a=tau*j/m+.181*r
            p=pol(a,r)
            fan(s,p.x,p.y,h*(.926+.164*unit()),t,a,True)
    for j in range(3):
        p=pol(j*tau/3+pi,4.356)
        drum(s,"titanium",.234,-.106,.029,20,p)
        drum(s,"steel-cast",.089,.026,.15,16,p)
        drum(s,"brass",.047,.14,.279,18,p)
    waves(s,0,0,2.134)
    src=finish(s,"grand-spray",root,(27.72,27.72,water))
    repeat(src,root,(-27.72,27.72,water),az=.179)

# Assembly: helicoid
def helicoid(root):
    palette()
    # The edge of each stone is concentric with the axis of the hydraulic
    # platform. Each nosing and riser pair has a linked instance.
    def theta(i):return LANDING+(i-TREADS)*TURN
    def height(i):return HALL+DH*i
    stair=node("vis-helicoidale",root,CENTER)
    s=skin()
    turn(s,"tile",[(INNER+.043,-.056),(OUTER-.095,-.056),(OUTER-.095,-.031),
        (OUTER-.052,-.031),(OUTER-.052,-.004),(OUTER-.056,0),(INNER+.054,0),
        (INNER+.05,-.004),(INNER+.05,-.037),(INNER+.043,-.037),(INNER+.043,-.056)],14,
        arc=(.0002,TURN-.0002),smooth=False)
    for a in (.0032,.0049):
        turn(s,"patina",[(INNER+.056,.0004),(OUTER-.057,.0004)],1,arc=(a,a+.00067))
    for a,z,za,k in ((0,-.15,-.031,"rivoli"),(-.00032,-.033,-.008,"loire"),
                      (.00018,-.046,-.034,"sill"),(-.00012,-.009,-.002,"beaune")):
        solid(s,k,[pol(a,INNER+.05,z),pol(a,OUTER-.052,z),
                   pol(a,OUTER-.052,za),pol(a,INNER+.05,za)])
    solid(s,"loire",[pol(0,INNER+.05,-.002),pol(0,OUTER-.052,-.002),
                     pol(.0002,OUTER-.056,0),pol(.0002,INNER+.054,0)])
    for t in (INNER+.05,OUTER-.052):
        for j in range(10):
            p=TURN*j/10
            q=TURN*(j+1)/10
            solid(s,"sill",[pol(p,t,p*DH/TURN-.17),pol(q,t,q*DH/TURN-.17),
                            pol(q,t,-.025),pol(p,t,-.025)])
    unit=finish(s,"spiral-step",stair,(0,0,height(1)),theta(1))
    for i in range(2,TREADS):
        repeat(unit,stair,(0,0,height(i)),theta(i))
    # A twisted triangular box, very thin at the outside, deep on the
    # inside. Sweep the underside with a slight camber and folded returns.
    # Two radial members carry the ends. No central supporting column.
    s=skin()
    def strip(j,t):
        a=theta(j)
        # A soft run-out into the bearing plate at ground level.
        d=min(1,j/1.75)
        z=max(HALL+.002,height(j)-.253-d*.816*(1-t)**1.122)
        return pol(a,INNER+(OUTER-INNER)*t,z)
    for i in range(1,TREADS):
        pts=circle(i,i+1,12)
        folds=[[strip(v,t/7) for t in range(8)] for v in pts]
        # Reversed rows on the soffit face the floor.
        loft(s,"brushed",folds[::-1],False)
        tube(s,"wear",folds[0],.00235,6)
        for t,r,direction in ((0,INNER,-1),(1,OUTER,1)):
            def profile(j):
                z=height(j)
                a=theta(j)
                u=r+direction*.019
                w=r-direction*.045
                f=strip(j,t)
                return [f,pol(a,u,f.z+.014),pol(a,u,z-.117),pol(a,r,z-.098),
                    pol(a,w,z-.098),pol(a,w,max(HALL+.003,z-.179))]
            for m,k in enumerate(("silver","anodised","stainless","silver","wear")):
                loft(s,k,[profile(v)[m:m+2] for v in pts[::direction]],False)
            tube(s,"wear",profile(i)[1:3],.0023,6)
            # Steel backing between the stone lip and the rolled trim.
            loft(s,"steel-cast",[[pol(theta(j),r+direction*q,max(HALL+.008,height(j)+z))
                for q,z in ((-.041,-.204),(-.041,-.137),(-.115,-.137),(-.115,-.204))]
                for j in pts[::direction]],smooth=False,caps=True)
        if i in (1,TREADS-1):
            j=1 if i==1 else TREADS
            cap=[strip(j,t/8) for t in range(9)]
            cap+=[pol(theta(j),r,height(j)-.107) for r in (OUTER,INNER)]
            solid(s,"brushed",cap[::1 if j==1 else -1])
    for t in (0,1):
        tube(s,"stainless",[strip(i,t) for i in circle(1,TREADS,708)],.009,9)
    for j,z,k in ((1,HALL,"brushed"),(TREADS,G-DH,"ville")):
        solid(s,k,[pol(theta(j),INNER,z),pol(theta(j),OUTER,z),
                   pol(theta(j),OUTER,z+DH),pol(theta(j),INNER,z+DH)])
    annulus(s,"stainless",INNER-.027,OUTER+.027,HALL,HALL+.014,16,(theta(1)-.012,theta(1)+.067))
    finish(s,"spiral-tapered-soffit",stair)
    s=skin()
    for r in (INNER,OUTER):
        m=3 if r==INNER else 2
        for i in range(1,TREADS,m):
            b=min(TREADS,i+m)
            arc=circle(i+.008,b-.008,9*(b-i))
            for d,dr in ((-.008,-1),(.008,1)):
                loft(s,"guard",[[pol(theta(j),r+d,height(j)+z) for z in (.983,-.156)]
                             for j in arc[::dr]],False)
            for j in (arc[0],arc[-1]):
                a,z=theta(j),height(j)
                rod(s,"edge",pol(a,r,z-.11),pol(a,r,z+.988),.0024,7)
                for h in (-.077,-.014):
                    for dr in (-1,1):
                        p=pol(a+dr*.061/r,r,z+h+dr*.061*DH/(TURN*r))
                        rod(s,"stainless",p-.013*pol(a),p+.013*pol(a),.014,12)
                        rod(s,"chrome",p-.015*pol(a),p+.015*pol(a),.007,8)
        path=[pol(theta(j),r,height(j)+1.016) for j in circle(1,TREADS,1062)]
        tube(s,"silver",path,.029,16)
        tube(s,"stainless",[p-.029*Z for p in path],.013,9)
        oval(s,"chrome",path[0],(.029,.029,.029),16,10)
    finish(s,"spiral-curved-glass",stair)

# Assembly: passerelle
def passerelle(root):
    palette()
    # Local XY = U,V. A folded landing accepts both final nosing and
    # telescoping bridge at the raised position of the lift.
    deck=node("belvedere-passerelle",root,CENTER,AZ-Q)
    s=skin()
    u=INNER*cos(LANDING-AZ)
    v=INNER*sin(LANDING-AZ)
    path=[(END_U,END_V),(END_U,GAP),(-2.197,GAP),(-2.197,2.353),(-1.344,LIP),
          (1.308,LIP),(1.511,v),(u,v)]
    # Split the slab into convex fills so the small re-entrant corner
    # above the lift door doesn't produce an unsupported triangle fan.
    sub=[[path[i] for i in group] for group in ((0,1,2,3,4,5,7),(5,6,7))]
    for poly in sub:
        prism(s,"brushed",poly,G-.846,G-.036)
        prism(s,"tile2",poly,G-.036,G)
    for i in (0,2,3,4,5,6):
        p,q=(pt(a,b,G) for a,b in (path[i],path[i+1]))
        n=(q-p).normalized().cross(Z)
        for h,w,k in ((-.827,.038,"silver"),(-.024,.048,"brushed"),(-.095,.104,"stainless")):
            beam(s,k,p+h*Z+.009*n,q+h*Z+.009*n,.019,w)
        ndiv=ceil((q-p).length/1.61)
        for j in range(1,ndiv):
            a=p.lerp(q,j/ndiv)
            rod(s,"wear",a-.811*Z,a-.045*Z,.003,6)
    baluster(s,[pt(*path[i],G) for i in (1,0)])
    baluster(s,[pt(*path[i],G) for i in (2,3,4)]+[pt(-.873,LIP,G)])
    baluster(s,[pt(.873,LIP,G)]+[pt(*path[i],G) for i in (5,6,7)])
    finish(s,"docking-platform",deck)
    # Retractable Schindler cylinder. Nested skirts below the open
    # passenger platform are separate from the free-spanning stair.
    s=skin()
    radius=1.239
    for j in range(5):
        z=HALL+j*1.734
        r=radius-.019*j
        drum(s,"anodised",r,z-.007,z+1.73,240,bevel=.008)
        for i in range(12):
            a=i*tau/12
            rod(s,"soffit",pol(a,r,z+.017),pol(a,r,z+1.716),.002,5)
        drum(s,"wear",r-.013,z+1.726,z+1.736,240)
        ring(s,"silver",r-.01,z+.013,.01,224,8)
    drum(s,"wear",1.323,HALL,HALL+.008,200,bevel=.002)
    ring(s,"brushed",1.306,HALL+.008,.006,200,7)
    finish(s,"telescoping-casing",deck)
    s=skin()
    for k,r,h,t in (("brushed",1.204,-.363,-.323),("chrome",1.248,-.331,-.26),
                    ("anodised",1.259,-.272,-.024),("stainless",1.268,-.03,0),
                    ("flint",1.237,-.01,.003),("granite",1.206,-.005,.004)):
        drum(s,k,r,h,t,224,bevel=.003)
    for j in range(9):
        ring(s,"rain",.201+.113*j,.004,.00175,180,6)
    alpha=138*D
    for j in range(12):
        a=(j/6-1)*alpha
        b=(j/6+1/6-1)*alpha
        annulus(s,"well",1.217,1.232,.071,1.071,16,(a+.001,b-.001))
        rod(s,"silver",pol(a,1.23,.043),pol(a,1.23,1.089),.011,10)
        for t in (.03,1.046):
            for f in (.15,.85):
                v=a+(b-a)*f
                rod(s,"brushed",pol(v,1.204,t),pol(v,1.253,t),.022,12)
    for h,r,k in ((.036,.054,"brushed"),(1.079,.041,"silver"),(.823,.021,"stainless")):
        ring(s,k,1.179 if h==.823 else 1.222,h,r,208,13,arc=(-alpha,alpha))
    rod(s,"stainless",pol(alpha,1.23,.043),pol(alpha,1.23,1.091),.014,12)
    for j in range(8):
        a=(j-3.5)*.562
        rod(s,"silver",pol(a,1.161,.823),pol(a,1.232,.822),.014,10)
    for side in (-1,1):
        rect(s,"brushed",side*.838-.038,.913,-.027,side*.838+.038,LIP,1.089,.014)
        box(s,"silver",(side*.838,1.204,1.094),(.086,.605,.031),bevel=.009)
        box(s,"coal",(side*.794,1.14,.86),(.028,.31,.162),bevel=.012)
        for j in (-1,0,1):
            p=pt(side*.778,1.14+j*.081,.866)
            rod(s,"chrome",p-side*.012*X,p,.029,18)
            rod(s,"signal" if j==0 else "diffuser",p-side*.016*X,p-side*.011*X,.014,18)
    finish(s,"lift-cab",deck,(0,0,G))
    s=skin()
    rect(s,"stainless",-.82,.919,-.046,.82,LIP,-.009,.005)
    loft(s,"soft-grey",[[pt(x,sqrt(1.25**2-x*x),0),pt(x,LIP,0)] for x in circle(-.819,.819,92)],False,False)
    for j in range(-40,41):
        x=j*.0198
        beam(s,"rain",(x,sqrt(1.253**2-x*x),.001),(x,LIP,.001),.0012,.001)
    finish(s,"lift-slide",deck,(0,0,G))

# Assembly: vestibule
def vestibule(root):
    palette()
    # Triangular belvedere, set flush with the court. Finish panels
    # are intersected with the exact diagonal edges of its outline.
    s=skin()
    a=BAY
    prism(s,"ville",[(-a,-a),(a,-a),(0,0)],G-.744,G-.031)
    for row in range(18):
        for j in range(-1-row,row+1):
            p=.0024
            f=a/18
            lo,hi=j*f+p,(j+1)*f-p
            r=row*f
            if j==-row-1:
                q=[(lo+p,-r-f+p),(hi,-r-f+p),(hi,-r-p*2)]
            elif j==row:
                q=[(lo,-r-f+p),(hi-p,-r-f+p),(lo,-r-p*2)]
            else:
                q=[(lo,-r-f+p),(hi,-r-f+p),(hi,-r-p),(lo,-r-p)]
            prism(s,tile(row,j),q,G-.031,G)
    finish(s,"belvedere",root)
    # The solid edge bands sit on a diagonal pier at the centre of
    # the court. The rail does not cross the entrances to either stair.
    s=skin()
    box(s,"travertine",(0,0,(G+HALL)/2),(1.39,1.39,G-HALL),Q/2,.003)
    for i in range(4):
        q=Q*(i+.5)
        for j in range(9):
            box(s,"ville" if j%3 else "beaune",pol(q,.699,HALL+.5+j),
                    (1.395,.009,.9985),q)
    for sign in (-1,1):
        U=pol(sign*Q/2)
        V=ort(sign*Q/2)*(-sign)
        length=sqrt(2)*a
        start=.695
        for i in range(14):
            p=start+(length-start)*i/14
            q=start+(length-start)*(i+1)/14
            beam(s,"ville",U*p+V*.268+Z*(G-1.01),U*q+V*.268+Z*(G-1.01),.536,2.018)
            beam(s,"travertine",U*(p+.002)+Z*(G-1.01),U*(q-.002)+Z*(G-1.01),.034,2.02)
        gap=(ARM-2.197,ARM+END_U) if sign==-1 else (3.16,6.708)
        for l,r in ((.666,gap[0]),(gap[1],length-3.24)):
            baluster(s,[U*l+V*.019+Z*G,U*r+V*.019+Z*G])
        beam(s,"brushed",U*(length-3.24)+V*.019+Z*(G+.49),U*(length-3.24)+
                V*.019+Z*G,.038,.044)
    finish(s,"central-pier",root)
    # Granite reveals down to the spring line of the coffer grid.
    s=skin()
    for i in range(18):
        p=-a+2*a*i/18
        q=-a+2*a*(i+1)/18
        rect(s,"beaune",p+.0018,-a-.43,G-2.023,q-.0018,-a+.002,G-.05)
        rect(s,"travertine",p,-a-.535,G-2.02,q,-a-.029,G-.744)
        rect(s,"sill",p+.003,-a-.056,G-.109,q-.003,-a+.007,G-.009)
    for j in range(1,4):
        if j==1:src=finish(s,"coffer-carrier",root,az=Q)
        else:repeat(src,root,az=Q*j)
    # Repeated fluted piers below the four intersections of beams.
    s=skin()
    box(s,"chaux",(0,0,(G-.744+HALL)/2),(1.434,1.434,G-.744-HALL),bevel=.012)
    for i in range(4):
        for h in range(8):
            dz=(G-.744-HALL)/8
            z=HALL+dz*(.5+h)
            ang=i*Q
            box(s,"ville",pol(ang,.805,z),(.851,.176,dz-.002),ang,.003)
            for t in (-1,1):
                box(s,"travertine",pol(ang,.766,z,t*.592),(.173,.102,dz-.002),ang,.003)
                box(s,"beaune",pol(ang,.716,z,t*.752),(.203,.199,dz-.002),ang+Q/2,.003)
    for i in range(4):
        p=pol(Q*(.5+i),WIDE*10*sqrt(2))
        if i==0:src=finish(s,"fluted-crossing",root,p)
        else:repeat(src,root,p)

# Assembly: lower_pavement
def lower_pavement(root):
    palette()
    # Cut-away through the public routes, terminating in the three
    # lantern vestibules and the opening towards the Carrousel.
    s=skin()
    h=WIDE*15
    u=WIDE*5
    rect(s,"chaux",-h,-h,0,h,h,HALL-.024)
    for v in (-1,1):
        lo,hi=sorted([v*h,v*55.1])
        rect(s,"chaux",lo,-u,0,hi,u,HALL-.024)
    rect(s,"chaux",-u,-44,0,u,-h,HALL-.024)
    rect(s,"chaux",-u,h,0,u,55.1,HALL-.024)
    finish(s,"hall-foundation",root)
    s=skin()
    n=0
    for j in range(-45,57):
        y=max(-44,j*WIDE*.5)
        if y>=55.1:continue
        for i in range(-57,57):
            x=max(-55.1,i*WIDE*.5)
            w,u=min(55.1,(i+1)*WIDE*.5),min(55.1,(j+1)*WIDE*.5)
            m=max(abs((w+x)*.5),abs((y+u)*.5))
            b=min(abs((w+x)*.5),abs((y+u)*.5))
            if m>h and b>WIDE*5:continue
            rect(s,tile(i,j),x+.0016,y+.0016,HALL-.025,w-.0016,u-.0016,HALL,.0017)
            n+=1
    finish(s,"hall-dalles",root,flagstones=n)

# Assembly: caissons
def caissons(root):
    palette()
    # Recessed concrete canopies. Cutting before insetting retains full-
    # depth diagonal edges along the belvedere, piers and lanterns.
    b=WIDE
    a=BAY
    def trim(poly,x,y,t):
        dest=[]
        for p,q in zip(poly,poly[1:]+poly[:1]):
            u=p.x*x+p.y*y-t
            v=q.x*x+q.y*y-t
            if u<=.0001:dest.append(p)
            if (u<-.0001 and v>.0001) or (v<-.0001 and u>.0001):dest.append(p.lerp(q,u/(u-v)))
        return dest
    def opening(poly):
        # Clip the upper annexe ceiling around the daylight aperture.
        return [trim(trim(trim(poly,-i,0,0),0,-j,-j*EAST),-i,-j,-j*EAST-5.817)
                for i in (-1,1) for j in (-1,1)]
    def bin_foot(s,poly,h,k):
        if len(poly)<3:return
        area=sum(p.x*q.y-p.y*q.x for p,q in zip(poly,poly[1:]+poly[:1]))
        if area<.004:return
        c=sum(poly,O.copy())/len(poly)
        z=G-2.022 if h==0 else G-1.447
        dz=.745 if not h else .476
        m=min((p-c).length for p in poly)
        depth=min(1,sqrt(area/5),m*2.7)
        rows=[]
        for t,h0 in ((0,.0),(.055,.0),(.067,.013),(.465,dz*depth),(.478,dz*depth+.011)):
            rows.append([p.lerp(c,t)+Z*(z+h0) for p in poly])
        for i in range(len(poly)):
            for j in range(4):
                solid(s,("beaune","loire","ville","rivoli")[j],
                  [rows[j][i-1],rows[j+1][i-1],rows[j+1][i],rows[j][i]])
            solid(s,"travertine",[rows[0][i-1],rows[0][i],poly[i]+(G-.744)*Z,
                             poly[i-1]+(G-.744)*Z])
        solid(s,"travertine",rows[-1][::-1])
        if k and area>5:
            L=c+Z*(z+dz*depth)
            for d,m_,z_,l in ((.498,"rose-gold",-.006,.032),(.448,"bronze",-.026,.018),
                            (.375,"glow",-.036,.007)):
                box(s,m_,L+Z*z_,(d,d,l),bevel=.003)
            for j in (-1,0,1):
                beam(s,"patina",L+pt(j*.085,-.222,-.044),L+pt(j*.085,.222,-.044),.009,.017)
    # West retains the entrance triangle. Revolve the other three bays.
    for west in (True,False):
        s=skin()
        for i in range(-15,16):
            for j in range(0,29):
                if abs(i)>j:continue
                x,y=i*b,(-j if west else j)*b
                p=[pt(x+b*dx/2,y+b*dy/2,0) for dx,dy in ((-1,-1),(1,-1),(1,1),(-1,1))]
                sign=-1 if west else 1
                p=trim(trim(p,1,-sign,0),-1,-sign,0)
                p=trim(trim(p,1,0,15*b),-1,0,15*b)
                if not west:p=trim(p,0,-1,-a-.43)
                if not p:continue
                for cap in (0,1):
                    parts=[]
                    if not cap:
                        parts.append(trim(p,0,sign,15*b))
                    else:
                        o=trim(trim(trim(trim(p,0,-sign,-15*b),0,sign,44 if west else 55.1),
                                    1,0,b*5),-1,0,b*5)
                        if not o:continue
                        parts=opening(o) if not west and abs(x)<7 and abs(y-EAST)<7 else [o]
                    for cell in parts:
                        bin_foot(s,cell,cap,(i+j*2)%7==2 or (cap and (i+j)%3==2))
        if west:finish(s,"coffered-belvedere",root)
        else:
            first=finish(s,"coffered-gallery",root)
            for a_ in (Q,-Q):repeat(first,root,az=a_)

# Assembly: escalators
def escalators(root):
    palette()
    # Local +Y climbs. Straight flights have two level comb plates and
    # equal-height cleated steps with rolled transparent return cheeks.
    def flight(parent,start,az,total,deep=False):
        d=.18
        half=.819
        run=.312
        foot=1.188
        head=foot+total*run
        end=head+1.314
        rise=total*d
        s=skin()
        # Side elevation depth at the inclined trunk and the two pits.
        def base(y,z):
            return max(-.074,z-.856) if not deep else z-.856
        stops=[(0,0),(foot,0),(foot+run*4,d*4),(head,rise),(end,rise)]
        if not deep:stops.insert(3,(foot+.782*run/d,.782))
        rows=[]
        for y,z in stops:
            low=base(y,z)
            floor=max(low+.018,z-.033)
            rows.append([pt(x,y,q) for x,q in ((-half,low),(-half,floor),(half,floor),(half,low))])
        loft(s,"brushed",rows,smooth=False,caps=True)
        for i in range(total):
            y=foot+i*run
            z=d*(i+1)
            rect(s,"bead",-.514,y,z-.21,.514,y+run-.002,z-.006,.002)
            rect(s,"rose-gold",-.492,y+.002,z-.006,.492,y+.016,z-.001)
            for k in range(-43,44):
                x=k*.01165
                solid(s,"steel-cast",[pt(x-.003,y+.016,z),pt(x+.003,y+.016,z),
                            pt(x+.003,y+run-.002,z),pt(x-.003,y+run-.002,z)])
                solid(s,"zinc",[pt(x-.002,y-.001,z-.178),pt(x+.002,y-.001,z-.178),
                            pt(x+.002,y-.001,z-.008),pt(x-.002,y-.001,z-.008)])
            for side in (-1,1):
                x=side*.49
                rect(s,"rose-gold",x-.008,y+.014,z-.006,x+.008,y+run-.003,z-.001)
        for y1,y2,h in ((0,foot,0),(head,end,rise)):
            rect(s,"brushed",-.809,y1,h-.062,.809,y2,h,.002)
            for j in range(-42,43):
                x=.012*j
                beam(s,"zinc",(x,y1+.004,h+.0006),(x,y2-.004,h+.0006),.004,.001)
            for j in range(1,3):
                y=y1+j*(y2-y1)/3
                beam(s,"wear",(-.51,y,h+.001),(.51,y,h+.001),.004,.001)
        for side in (-1,1):
            x=side*.612
            for i in range(total//3+1):
                y=foot+run*i*3
                z=3*i*d
                rod(s,"wear",pt(half*side,y,z-.027),
                    pt(half*side,y,base(y,z)+.001),.0032,6)
            for y1,y2,z1,z2,count in ((.463,foot,0,0,1),
                                      (foot,head,0,rise,total//3),
                                      (head,end-.463,rise,rise,1)):
                for dx,a,b,k,w in ((.04,-.052,.173,"anodised",.257),(.04,.171,.194,"chrome",.267),
                                  (.115,.188,.212,"brushed",.114),(-.079,.026,.067,"gasket",.013)):
                    u=x+side*dx
                    loft(s,k,[[pt(u+p,y,z+q) for p,q in ((-w/2,a),(-w/2,b),(w/2,b),(w/2,a))]
                        for y,z in ((y1,z1),(y2,z2))],smooth=False,caps=True)
                p=pt(x,y1,z1)
                q=pt(x,y2,z2)
                for j in range(count):
                    l=p.lerp(q,(j+.0016)/count)
                    r=p.lerp(q,(j+.9984)/count)
                    pane(s,"well",l+.163*Z,r+.163*Z,l+.968*Z,r+.968*Z,.016,.008)
                    rod(s,"edge",l+.17*Z,l+.97*Z,.0026,6)
                beam(s,"glow",p+.164*Z-side*.106*X,q+.164*Z-side*.106*X,.012,.009)
                if y1==foot:
                    for v in circle(0,1,count):
                        l=p.lerp(q,v)
                        rod(s,"chrome",l+.175*Z-side*.119*X,l+.175*Z+side*.172*X,.013,10)
            def arc(y,z,sigma):
                return [pt(x,y+sigma*.374*sin(a),z+.605-.374*cos(a)) for a in circle(0,pi,40)]
            A=arc(.463,0,-1)
            B=arc(end-.463,rise,1)
            path=A+[pt(x,foot,.979),pt(x,head,rise+.979)]+B[::-1]
            tube(s,"gutta",path,.044,12)
            for p in (A,B):
                for j in range(len(p)-1):
                    solid(s,"well",[p[j],p[j+1],p[0].lerp(p[-1],.5)])
                box(s,"anodised",p[0]-.071*Z,(.249,.215,.22),bevel=.03)
                box(s,"signal" if side<0 else "stop",p[0]-.06*Z+
                    (.107 if p[0].y>5 else -.107)*Y,(.075,.007,.061),bevel=.003)
        return finish(s,"moving-stair",parent,start,az,steps=total)
    top=node("retour-escaliers",root,az=-Q/2)
    # U,V in this frame point respectively away from the pier and into
    # the void. The two runs reverse at a rounded common gallery.
    J=2.054
    L=1.188+26*.312+1.314+J
    B=L-1.188-24*.312-1.314
    foot=flight(top,(.601,B,HALL),0,24)
    repeat(foot,top,(2.282,B,HALL))
    head=flight(top,(4.103,L,MID),pi,26,True)
    repeat(head,top,(5.79,L,MID),pi)
    s=skin()
    rect(s,"brushed",3.16,0,G-.828,6.708,J,G-.051,.022)
    rect(s,"tile",3.16,0,G-.051,6.708,J,G,.005)
    for x in (3.18,6.688):baluster(s,[pt(x,0,G),pt(x,J+.12,G)])
    # Chamfer the two corners of the landing out of the inclined glazing.
    a,b=-.259,6.708
    ramp=[pt(a,L,0),pt(b,L,0)]
    for x,t in ((b-1.17,0),(a+1.17,Q)):
        for f in circle(t,t+Q,25):
            ramp.append(pt(x+1.17*cos(f),L+1.704+1.17*sin(f),0))
    poly=[(p.x,p.y) for p in ramp]
    prism(s,"brushed",poly,MID-.425,MID-.044)
    prism(s,"granite",poly,MID-.044,MID)
    baluster(s,[p+MID*Z for p in ramp[1:]+ramp[:1]])
    for j in range(10):
        y=L+(j+.3)*.164
        beam(s,"rain",(a,y,MID+.0003),(b,y,MID+.0003),.007,.0007)
    rect(s,"wear",-.205,L-1.767,HALL,6.42,L+1.99,MID-.421)
    # Enclosed wedge under the ascending pair, open headroom beneath
    # the high flight leading up to the court.
    for y in range(6):
        for k in (-1,1):
            x=-.21 if k<0 else 3.099
            p=pt(x,B+1.188+y*1.248,HALL)
            q=p+1.249*Y
            za=HALL+max(.001,.72*y-.062)
            zb=HALL+.72*(y+1)-.062
            pane(s,"brushed",p,q,p+(za-HALL)*Z,q+(zb-HALL)*Z,.033,.015)
    finish(s,"return-gallery",top)
    # Each of the three wing approaches is flanked by two escalators.
    length=L-B
    start=33.392-length
    for j in range(1,4):
        for x in (-3.37,3.37):
            repeat(foot,root,pol(Q*j,start,HALL,x),Q*j+pi)

# Assembly: mezzanines
def mezzanines(root):
    palette()
    s=skin()
    # The principal stone flight sits between two narrow moving stairs.
    # Give each tread its own lip, reveals and anti-slip inserts.
    top=33.392
    end=top-1.156
    start=end-24*.326
    side=4.24
    for i in range(24):
        z=HALL+.18*(i+1)
        y=start+i*.326
        rect(s,"travertine",-2.397,y,HALL,2.397,y+.326,z-.05)
        rect(s,"tile2",-2.41,y-.014,z-.051,2.41,y+.326,z,.004)
        for d in (.012,.021,.033):
            beam(s,"sill",(-2.386,y+d,z+.0001),(2.386,y+d,z+.0001),.0055,.0006)
        for j in (-1.183,0,1.183):
            beam(s,"sill",(j,y-.013,z),(j,y+.326,z),.003,.001)
    rect(s,"travertine",-2.401,end,HALL,2.401,top,MID)
    for j in range(3):
        tx=1.061*(j-1)
        beam(s,"sill",(tx,end,MID),(tx,top,MID),.001,.001)
    for sign in (-1,1):
        pos=sign*2.458
        for i in range(24):
            y=start+i*.326
            z=HALL+.18*(i+1)
            rect(s,"beaune",pos-.061,y,HALL,pos+.061,y+.326,z+.059)
        for j in range(8):
            p=pt(pos,start+(.4+j*3.24)*.326,HALL+(.4+j*3.24)*.18)
            rod(s,"stainless",p,p+Z*1.089,.026,12)
            drum(s,"brushed",.056,.17,.196,16,p)
        tube(s,"stainless",[pt(pos,start-.281,HALL+1.089),
               pt(pos,start,HALL+1.089),pt(pos,end,MID+1.089),
               pt(pos,end+.312,MID+1.089)],.035,15)
        for y,z in ((start,HALL),(end,MID)):
            x=pos+.086*sign
            box(s,"rose-gold",(x,y-.084,z+.198),(.058,.235,.19),bevel=.014)
        # Cut the flanking mezzanines back on the diagonal. The return
        # galleries rest on the ribs surrounding the central crossings.
        ext=WIDE*5
        # The Richelieu landing is set back clear of the diagonal view
        # to the helix from the gallery corner.
        for front in (23.638,26.98):
            deck=skin()
            arch=[(side,front),(9.822,front),(15.511,27.185),
                  (23.7,27.185),(23.7,29.46),(ext,29.46),(ext,top),(side,top)]
            poly=[(sign*x,y) for x,y in arch[::sign]]
            prism(deck,"ville",poly,MID-.498,MID-.048)
            prism(deck,"tile3",poly,MID-.048,MID)
            baluster(deck,[pt(sign*x,y,MID) for x,y in arch[:4]])
            baluster(deck,[pt(sign*side,front,MID),pt(sign*side,top,MID)])
            x=sign*4.221
            rect(deck,"sill",x-.038,front+.004,HALL,x+.038,top,MID-.062)
            for i in range(8 if front<24 else 4):
                y=front+i*.621
                p=pt(x,y,HALL+1.48)
                box(deck,"travertine",p,(.079,.62,2.96),bevel=.005)
            for y in (front+.921,29.482,32.68):
                box(deck,"travertine",(sign*8.832,y,(MID-.498+HALL)/2),(1.128,1.157,MID-.498-HALL),bevel=.012)
            for u in (6.58,17.722):
                x=sign*u
                y=front if u<10 else 27.185
                for j in (-1,0,1):
                    drum(deck,"bronze-fine",.143,-.054,0,24,(x+j*1.413,y+.772,MID-.498))
                    drum(deck,"glow",.12,-.059,-.054,24,(x+j*1.413,y+.772,MID-.498))
            if front<24:
                normal=finish(deck,"wing-platform",root)
                repeat(normal,root,az=-Q)
            else:finish(deck,"wing-platform",root,az=Q)
    # Lantern balconies open to the sky. Preserve a view into each
    # diffusing well from both sides of the roof.
    rect(s,"ville",-9.82,top,MID-.521,9.82,55.1,MID-.035)
    for i in range(-10,10):
        for j in range(22):
            y=top+j*.987
            rect(s,tile(i,j),i*.982+.002,y+.002,MID-.037,(i+1)*.982-.002,min(55.1,y+.985),MID,.002)
    for sign in (-1,1):
        x=sign*9.623
        rect(s,"chaux",x-.19,29.46,HALL,x+.19,55.1,G-1.445)
        for j in range(13):
            y=29.46+j*WIDE+WIDE/2
            for i in range(7):
                box(s,("travertine","ville","beaune")[(i+j*7)%3],
                    (x-sign*.19,y,HALL+(i+.5)*1.079),(.038,WIDE-.004,1.075),bevel=.002)
            if j%2==1:
                p=pt(8.994*sign,y,(G-1.445+HALL)/2)
                box(s,"beaune",p,(.76,.967,G-1.445-HALL),bevel=.012)
                for z in (MID-.025,MID+.121,G-1.622):
                    box(s,"sill",(p.x,y,z),(.775,.989,.033))
        # Recessed metal air slots at both circulation levels.
        for h in (HALL+2.773,MID+2.581):
            box(s,"bronze-fine",(sign*9.404,42.26,h),(.061,25.44,.235))
            for i in range(4):
                box(s,"rose-gold",(sign*9.371,42.26,h+(i-1.5)*.057),(.028,25.382,.012))
        for y in (36.683,40.669,46.52,51.663):
            box(s,"travertine",(sign*5.8,y,(MID+HALL-.503)/2),(.693,.69,MID-HALL-.504),bevel=.024)
    for l in (-1,1):
        for i in range(3):
            x=l*(.762+i*1.433)
            rect(s,"bronze-fine",x-.159,37.526,MID,x+.159,38.885,MID+.899,.052)
            rect(s,"brushed",x-.174,37.511,MID+.895,x+.174,38.911,MID+.931,.012)
            box(s,"ink",(x,37.79,MID+.941),(.282,.458,.058),bevel=.013)
            box(s,"signal",(x,37.79,MID+.974),(.113,.271,.027),bevel=.004)
            box(s,"guard",(x+l*.384,38.59,MID+.585),(.434,.018,.774),bevel=.008)
        for h in (MID+.315,MID+1.022):
            beam(s,"stainless",(l*3.676,38.605,h),(l*9.42,38.605,h),.051,.043)
        for i in range(5):
            x=l*(3.784+1.329*i)
            rod(s,"stainless",(x,38.605,MID),(x,38.605,MID+1.021),.034,12)
    for j in range(4):
        a=j*Q+Q/2
        h=G-1.445
        p=pol(a,4.065,(h+G)/2)+EAST*Y
        box(s,"beaune",p,(8.108,.152,G-h),a,.007)
        for z in (h+.016,G-.278,G-.034):
            box(s,"sill",p+Z*(z-p.z),(8.113,.167,.028),a)
    piece=finish(s,"mezzanine",root)
    for a in (-Q,Q):repeat(piece,root,az=a)
    for i,name in enumerate(("RICHELIEU","SULLY","DENON")):
        s=skin()
        a=(1-i)*Q
        box(s,"bronze",(0,36.314,G-1.83),(6.542,.246,.764),bevel=.021)
        lettering(s,"diffuser",name,pt(0,36.181,G-1.86),X,Z,.341,.049,1.211)
        for x in (-2.26,2.26):
            rod(s,"bronze",(x,36.315,G-1.466),(x,36.315,G-.744),.027,10)
        for sign in (-1,1):
            shift=3.342 if i==0 else 0
            x=sign*6.827
            box(s,"loire",(x,23.591+shift,MID-.228),(5.23,.177,.573),bevel=.012)
            lettering(s,"coal","EXPOSITIONS",pt(x,23.493+shift,MID-.212),X,Z,.264,.066,.786)
            p=pt(x+sign*1.528,23.491+shift,MID-.246)
            u=X*sign
            tube(s,"coal",[p-.145*u+Z*.11,p+.123*u-Z*.106,p+.117*u+Z*.047],.019,10)
            tube(s,"coal",[p+.124*u-.106*Z,p-.048*u-.126*Z],.019,10)
        finish(s,"direction-"+name,root,az=a)

# Assembly: entresol
def entresol(root):
    palette()
    # Section through the back of the public concourse. Joint breaks in
    # the facing stone align with the square coffer centres overhead.
    s=skin()
    b=WIDE
    h=G-2.019
    for side in (-1,1):
        x0=side*10*b
        box(s,"chaux",(x0,29.238,(h+HALL)/2),(10*b,.431,h-HALL))
        for i in range(10):
            x=side*b*(5.5+i)
            for j in range(7):
                k=("beaune","ville","travertine")[(i*13+j*7)%3]
                box(s,k,(x,28.988,HALL+(.5+j)*.997),(b-.003,.073,.994),bevel=.002)
            p=pt(x,28.945,6.228)
            wheel(s,"brass-trim",p,X,.142,.169,.001,.024,28)
            wheel(s,"ink",p,X,0,.143,0,.011,22)
            for j in range(-4,5):
                a=sqrt(.142**2-(j*.032)**2)
                beam(s,"bronze",p+pt(-a,-.015,j*.032),p+pt(a,-.015,j*.032),.011,.008)
        # Recessed air-handling grilles and the outer jamb.
        x=side*17.682
        box(s,"bronze",(x,28.926,4.953),(13.77,.084,.483))
        for j in range(9):
            box(s,"stainless",(x,28.875,4.957+j*.051-.204),(13.784,.035,.016))
        for t in (-1,1):
            box(s,"loire",(x+6.93*t,28.87,4.948),(.134,.31,.634))
        for z in (4.668,5.231):
            box(s,"loire",(x,28.87,z),(13.92,.31,.122))
        box(s,"beaune",(side*9.734,29.126,(h+HALL)/2),(.57,.666,h-HALL),bevel=.013)
        for z in (HALL+.124,MID-.274,h-.196):
            box(s,"travertine",(side*9.717,29.112,z),(.642,.716,.284),bevel=.009)
        # Ashlar at the corners. Leave actual through openings between
        # posts and clear the sight line to the five-rib crossing.
        for q in (12.62,23.477):
            x=side*q
            box(s,"ville",(x,27.848,(MID+HALL-.429)/2),(.65,.715,MID-HALL-.429),bevel=.012)
        box(s,"rose-gold",(x0,28.903,HALL+.079),(10*b,.071,.158),bevel=.003)
    radial_set(s,"stone-walls",root)
    # West opening to the Carrousel. Finish this study at the parvis
    # section line instead of inventing rooms outside the pyramid group.
    s=skin()
    for side in (-1,1):
        x=9.58*side
        box(s,"ville",(x,-36.73,(HALL+G-1.447)/2),(.48,14.54,G-1.447-HALL))
        for j in range(6):
            y=-30.94-2.329*j
            box(s,"beaune",(x-side*.274,y,(HALL+G-1.447)/2),(.113,.29,G-1.447-HALL))
            for z in (.195,3.609,6.914):
                box(s,"bronze-fine",(x-side*.234,y,z),(.081,2.325,.087))
        # Paired dark bronze service desks.
        x=side*6.34
        rect(s,"bronze",x-2.57,-30.392,HALL,x+2.57,-29.34,HALL+1.023,.018)
        rect(s,"brushed",x-2.599,-30.459,HALL+1.019,x+2.599,-29.294,HALL+1.085,.016)
        for j in range(4):
            box(s,"mahogany",(x-1.91+1.277*j,-29.326,HALL+.539),(1.261,.044,.911),bevel=.0025)
            box(s,"gutta",(x-1.91+1.277*j,-30.058,HALL+1.222),(.367,.213,.284),bevel=.02)
        box(s,"bronze",(x,-29.643,5.88),(5.35,.29,.827),bevel=.012)
        for j in (-1,1):
            rod(s,"stainless",(x+j*1.9,-29.643,6.294),(x+j*1.9,-29.643,8.369),.019)
        lettering(s,"diffuser","INFORMATION" if side==-1 else "BILLETTERIE",pt(x,-29.487,5.895),-X,Z,.266,.06,1.234)
        for q in range(2):
            x=side*(15.91+q*9.44)
            y=-28.66
            box(s,"umber",(x,y,2.041),(6.814,.573,3.866),bevel=.017)
            for i in range(6):
                p=pt(x+(i-2.5)*1.129,y+.289,2.039)
                box(s,"mahogany",p,(1.109,.03,3.786),bevel=.003)
                for z in (.438,1.091,1.802):
                    beam(s,"rose-gold",p+pt(-.541,.023,z),p+pt(.541,.023,z),.011,.011)
            box(s,"loire",(x,y+.13,4.219),(7.231,.791,.612),bevel=.007)
            lettering(s,"ink","MUSEE_DU_LOUVRE",pt(x,y+.533,4.194),-X,Z,.291,.05,1.132)
    finish(s,"carrousel-access",root)
    s=skin()
    for i in range(5):
        y=-31.293-i*2.666
        for x in (-4.396,0,4.396):
            drum(s,"bronze",.303,-.053,0,36,(x,y,G-1.443))
            drum(s,"glow",.257,-.064,-.053,36,(x,y,G-1.443))
    finish(s,"lobby-spotlights",root)

# Assembly: hall_details
def hall_details(root):
    palette()
    s=skin()
    for z,d,w,k in ((0,.123,1.209,"bronze"),(.107,.265,1.163,"brushed"),
                    (.254,.343,1.071,"wear"),(.327,.45,1.084,"mahogany")):
        rect(s,k,-2.729,-w*.35,z,2.729,w*.35,d,.012)
    for i in range(9):
        box(s,"maple" if i%3==1 else "oak",(0,(i-4)*.084,.45),(5.438,.079,.021),bevel=.003)
    for j in range(1,4):
        for side in (-1,1):
            at=pol(j*Q,27.986,HALL,side*17.447)
            if j==1 and side==-1:bench=finish(s,"gallery-seating",root,at)
            else:repeat(bench,root,at,j*Q)
    # Cylindrical programme columns use our own neutral typographic
    # inserts. No copies of the exhibition banners or works on view.
    s=skin()
    section(s,["bronze-fine","brushed","rose-gold","bronze-fine","bronze","bronze",
               "chrome","bronze-fine","brushed","bronze"],[
        (.681,0),(.792,0),(.792,.085),(.738,.157),(.738,.36),(.704,.391),
        (.704,3.526),(.823,3.561),(.836,3.629),(.892,4.118),(.779,4.191),(.681,4.174)],116)
    drum(s,"coal",.761,4.107,4.148,110)
    for j in range(4):
        a=j*Q
        r=.72
        turn(s,"linen" if not j%2 else "ink",[(r,.483),(r,3.448)],26,
             arc=(a-.777,a+.777))
        rod(s,"brushed",pol(a-Q/2,r,.377),pol(a-Q/2,r,3.518),.019,10)
        def type_line(word,z,h):
            for i,c in enumerate(word):
                ang=a+h*1.062*(i-(len(word)-1)/2)/r
                lettering(s,"ink" if not j%2 else "linen",c,pol(ang,r+.005,z),ort(ang),Z,h,.068)
        type_line("LOUVRE",3.129,.138)
        type_line("PARIS",2.903,.076)
        type_line("EXPOSITIONS",2.491,.071)
        type_line("NAPOLEON",.786,.113)
        for k in range(9):
            # A small, original lozenge study on each placard.
            x=(k%3-1)*.22
            z=1.72+.328*(k//3-1)
            ang=a+x/r
            u=ort(ang)
            p=pol(ang,r+.011,z)
            solid(s,("wine","rose-gold","bronze-fine")[(j+k*7+k//3)%3],
                         [p-.193*Z,p+.1*u,p+.193*Z,p-.1*u])
    for j in range(1,4):
        for k in (-1,1):
            p=pol(j*Q,20.92,HALL,(14.287 if j==3 else 10.446)*k)
            if j==1 and k<0:src=finish(s,"programme-column",root,p,j*Q)
            else:repeat(src,root,p,j*Q)
    s=skin()
    for sign in (-1,1):
        # Suspended contemporary banners flanking the gallery opening.
        x=sign*7.989
        panel="wine" if sign==1 else "bronze-fine"
        rect(s,panel,x-2.132,24.156,MID+.25,x+2.132,24.188,6.935,.006)
        for z in (MID+.25,6.936):
            rod(s,"bronze",(x-2.173,24.172,z),(x+2.173,24.172,z),.034,12)
        for d in (-1.864,1.864):
            rod(s,"strand",(x+d,24.17,6.93),(x+d,24.17,G-.74),.007)
        for i in range(3):
            p=pt(x-1.124+1.132*i,24.154,MID+1.498)
            wheel(s,"maple",p,X,.36,.484,.001,.008,68)
            wheel(s,"rose-gold",p,X,.527,.546,.003,.01,68)
            for j in range(8):
                a=j*Q/2
                t=X*cos(a)+Z*sin(a)
                rod(s,"almond",p-.014*Y+t*.204,p-.014*Y+t*.441,.017,8)
        lettering(s,"linen","LOUVRE",pt(x,24.142,MID+2.215),X,Z,.182,.048,1.367)
        lettering(s,"linen","LES_COLLECTIONS",pt(x,24.142,MID+.699),X,Z,.172,.049,1.153)
    finish(s,"hanging-banners",root)
    s=skin()
    for side in (-1,1):
        # Fixed display cases on either side of the wall openings.
        for x0 in (11.599,24.67):
            x=x0*side
            box(s,"bronze",(x,28.803,HALL+1.733),(1.383,.273,2.351),bevel=.017)
            box(s,"diffuser",(x,28.661,HALL+1.739),(1.217,.029,2.14),bevel=.007)
            lettering(s,"coal","LOUVRE",pt(x,28.638,HALL+2.523),X,Z,.128,.055,1.14)
            for i in range(19):
                box(s,"bronze-fine" if i%4 else "wine",(x,28.641,HALL+2.271-.078*i),
                    (.763 if i%4 else .541,.003,.01 if i%4 else .027))
            box(s,"door",(x,28.624,HALL+1.739),(1.259,.012,2.198))
    radial_set(s,"poster-cabinets",root)

# Assembly: sections
def sections(root):
    palette()
    # Recessed, neutral section planes, behind the public openings.
    # Do not let a patch of open sky appear at the end of a below-grade
    # sightline, or infer private rooms beyond these cuts.
    for west in (True,False):
        s=skin()
        y=44 if west else 55.1
        top=G-.744
        rect(s,"coal",-9.823,y-.084,HALL,9.823,y,top)
        for j in range(-4,5):
            p=pt(j*1.964,y-.127,(top+HALL)/2)
            box(s,"bronze-fine",p,(.064,.179,top-HALL))
        for j in range(10):
            x=(j-4.5)*WIDE
            for h in (HALL+.216,MID-.179,top-.672):
                box(s,"bronze-fine",(x,y-.145,h),(1.917,.126,.284))
                box(s,"patina",(x,y-.19,h-.151),(1.926,.073,.019))
            for z in (HALL+1.862,MID+1.31):
                box(s,"well",(x,y-.156,z),(1.89,.016,2.379))
                box(s,"bronze-fine",(x,y-.209,z),(1.91,.042,.062))
            for h in (MID-.517,top-.896):
                box(s,"glow",(x,y-.208,h),(1.924,.024,.019))
        for y0 in (y-1.73,y-4.412):
            rect(s,"beaune",-9.47,y0-.23,top-.95,9.47,y0+.23,top-.336)
            for j in (-1,1):
                x=7.577*j
                box(s,"travertine",(x,y0,(top+HALL)/2),(.74,.623,top-HALL),bevel=.012)
        if west:finish(s,"west-section",root,az=pi)
        else:
            piece=finish(s,"east-section",root)
            for a in (Q,-Q):repeat(piece,root,az=a)

# Assembly: inscription
def inscription(root):
    palette()
    # Original roman capitals with cut serifs. Cast each stroke rather
    # than applying a decal to a glass polygon.
    s=skin()
    word="MUSEE_DU_LOUVRE"
    h=.242
    pos=pt(0,-16*HALF-.132,G+2.514)
    for i,c in enumerate(word):
        if c=="_":continue
        o=pos+X*((i-7)*.35-.4*h)-Z*h*.5
        def wedge(x,y,w,a,b,q):
            # tapered strip between two centres, in the plane of the sign
            u=b-y
            v=x-a
            t=h/(2*hypot(u,v))
            poly=[(x*h-w*t*u,y*h-w*t*v),(x*h+w*t*u,y*h+w*t*v),
                  (a*h+q*t*u,b*h+q*t*v),(a*h-q*t*u,b*h-q*t*v)]
            stamp(s,"diffuser",o,X,poly,.001,.022)
        def vertical(x,w=.114):
            wedge(x,.018,w,x,.984,w)
            for y in (.015,.985):
                wedge(x-.151,y,.029,x+.151,y,.029)
        def cross(y,u):
            wedge(.097,y,.041,u,y,.041)
            if y>.75 or y<.16:
                wedge(u,y,.055,u+.015,.851 if y>.75 else .149,.015)
            else:wedge(u,y-.093,.031,u,y+.091,.031)
        def curvepart(cx,cy,rx,ry,t0,t1):
            for a,b in zip(circle(t0,t1,28),circle(t0,t1,28)[1:]):
                wedge(cx+rx*cos(a),cy+ry*sin(a),.043+.071*cos(a)**2,
                      cx+rx*cos(b),cy+ry*sin(b),.043+.071*cos(b)**2)
        if c in "ELRD":vertical(.107)
        if c in "EL":cross(.026,.762)
        if c=="E":
            cross(.975,.751)
            cross(.506,.662)
        if c=="M":
            vertical(.078,.038)
            vertical(.717)
            wedge(.106,.981,.109,.423,.047,.087)
            wedge(.405,.047,.043,.713,.981,.045)
        if c=="U":
            for x,w in ((.082,.121),(.724,.041)):
                wedge(x,.981,w,x,.324,w)
                wedge(x-.107,.983,.034,x+.109,.983,.034)
            curvepart(.403,.327,.321,.314,pi,2*pi)
        if c=="D":
            curvepart(.364,.5,.43,.47,-Q,Q)
            for y in (.028,.974):
                wedge(.107,y,.042,.367,y,.042)
        if c=="R":
            curvepart(.353,.746,.345,.225,-Q,Q)
            for y in (.522,.972):
                wedge(.107,y,.041,.365,y,.041)
            wedge(.327,.533,.122,.692,.049,.102)
            wedge(.692,.049,.105,.833,.019,.028)
        if c=="V":
            wedge(.066,.977,.126,.423,.011,.068)
            wedge(.769,.978,.046,.418,.011,.037)
            for x in (.067,.772):wedge(x-.109,.987,.029,x+.109,.987,.029)
        if c=="O":curvepart(.399,.497,.408,.489,0,tau)
        if c=="S":
            curvepart(.4,.753,.298,.234,.337,pi+.059)
            curvepart(.384,.275,.316,.262,pi+.239,2*pi-.087)
            wedge(.111,.747,.103,.211,.62,.127)
            wedge(.211,.62,.127,.584,.414,.128)
            wedge(.584,.414,.128,.699,.259,.106)
            wedge(.701,.969,.026,.706,.733,.037)
            wedge(.076,.031,.027,.072,.255,.031)
        if i==3:wedge(.341,1.071,.035,.55,1.264,.117)
    finish(s,"cast-courtyard-letters",root)

# Assembly: portal
def portal(root):
    palette()
    s=skin()
    a=HALF*4
    y=-16*HALF
    h=KERB+RISE*2
    rect(s,"bronze",-a,y-.131,G+2.274,a,y+.809,G+h-.014,.019)
    rect(s,"ink",-a+.017,y-.132,G+2.288,a-.017,y-.089,G+h-.031,.009)
    for j in (2.268,h-.013):
        rect(s,"stainless",-a,y-.138,G+j-.009,a,y+.813,G+j+.009,.004)
    for x in (-a,0,a):
        q=pt(x,y+.103,G)
        box(s,"bronze",q+.5*h*Z,(.133,.349,h),bevel=.013)
        box(s,"brushed",q-.166*Y+.5*h*Z,(.087,.056,h),bevel=.007)
        for z in (.036,.199,1.911,2.163):
            box(s,"stainless",q+Z*z,(.151,.368,.042),bevel=.004)
    for sign in (-1,1):
        q=pt(sign*a,y,G)
        r=pt(sign*(a+HALF*2),y-HALF*2,G)
        w=pt(sign*(a+HALF*2+.138),-BASE,G)
        # Cheek returns from the inclined glass plane to the vertical
        # recessed lobby. Carry the opening across, under the cable nodes.
        A=q+h*Z
        B=r+KERB*Z
        C=q+2.274*Z
        for i in (0,1):
            u=q.lerp(r,.496*i+.01)
            v=q.lerp(r,.496*(i+1)-.01)
            m=A.lerp(B,.496*i+.01)
            n=A.lerp(B,.496*(i+1)-.01)
            pane(s,"door",u,v,m,n,.022,.011)
        beam(s,"brushed",q+.059*Z,r+.059*Z,.092,.119)
        beam(s,"bronze",A,B,.157,.149)
        beam(s,"bead",B,w,.143,.088)
        beam(s,"stainless",q.lerp(r,.497),A.lerp(B,.497),.082,.071)
        beam(s,"bronze",r,B,.138,.162)
        beam(s,"bronze",r,w,.134,.082)
        for p,t in ((A,2),(B,1)):
            oval(s,"stainless",p,(.097,.098,.093),20,10)
            for j in range(t):
                rod(s,"titanium",p-OUT*.052+X*j*.043,p+OUT*.106+X*j*.043,.018,10)
        beam(s,"brushed",C+Y*.169,C+Y*.727,.177,.113)
        # Two paired automatic glass lobbies. Separate inner and outer
        # tracks, stops, frost markings, detector and drained threshold.
        x=sign*a/2
        p=pt(x,y,G)
        box(s,"ink",p+pt(0,-.114,2.313),(.284,.117,.097),bevel=.022)
        box(s,"captive",p+pt(0,-.183,2.31),(.157,.023,.048),bevel=.009)
        for j in (-1,0,1):
            wheel(s,"signal" if j==0 else "silver",p+pt(j*.053,-.2,2.313),X,0,.009,-.004,.001,10)
        for b in (-1,1):
            px=x+b*1.371
            for slide in (0,1):
                r=pt(px+.035*b*slide,y+.011+.086*slide,G)
                u=r-.437*X
                v=r+.437*X
                pane(s,"door",u,v,u+Z*2.244,v+Z*2.244,.013,.0065)
                for m in (-1,1):
                    box(s,"bronze-fine",r+X*.443*m+Z*1.111,(.027,.051,2.222),bevel=.004)
                for z,t,k in ((.056,.112,"brushed"),(2.213,.072,"bronze"),
                              (1.486,.024,"linen"),(.913,.018,"linen")):
                    box(s,k,r+z*Z,(.87,.043 if t>.03 else .019,t),bevel=.003)
                for j in range(9):
                    wheel(s,"linen",r+X*(j-4)*.094+Z*1.423,X,0,.017,.006,.009,12)
            rect(s,"brushed",px-.47,y-.152,G,px+.47,y+.173,G+.009,.003)
            for v in (-.043,.064):
                beam(s,"gutta",(px-.456,y+v,G+.009),(px+.456,y+v,G+.009),.013,.002)
        box(s,"stainless",p+pt(0,.043,2.251),(3.773,.242,.093),bevel=.009)
        for k in (-1,1):
            u=p+pt(k*.962,.618,2.266)
            drum(s,"ink",.089,-.023,.014,36,u)
            drum(s,"diffuser",.066,-.03,-.023,36,u)
        # Interior wind lobby, clear doors and inspection gates.
        for dx in (-1.833,1.833):
            px=x+dx
            A=pt(px,y+.141,G)
            B=pt(px,y+2.518,G)
            pane(s,"guard",A,B,A+Z*2.257,B+Z*2.257,.015,.009)
            for h0 in (.082,1.434,2.228):
                beam(s,"brushed",A+h0*Z,B+h0*Z,.08,.082 if h0!=1.434 else .015)
            box(s,"bronze-fine",B+1.111*Z,(.099,.106,2.222),bevel=.007)
        box(s,"door",p+pt(0,1.689,2.261),(3.674,1.704,.024),bevel=.009)
        box(s,"bronze-fine",p+pt(0,2.52,2.229),(3.741,.143,.116),bevel=.008)
        for k in (-1,1):
            r=p+pt(1.375*k,2.514,1.109)
            box(s,"door",r,(.881,.015,2.219),bevel=.004)
            for d in (-.446,.446):
                box(s,"bronze",r+d*X,(.033,.048,2.221),bevel=.003)
            box(s,"linen",r+Z*.32,(.887,.019,.028))
    # Narrow slots set at the edge of the exterior flagstones.
    for side in (-1,1):
        y=-18.202+.37*side
        for i in range(-2,3):
            x=i*1.733
            rect(s,"gutter",x-.863,y-.065,G,x+.863,y+.065,G+.001,.001)
            for j in range(69):
                u=x-.852+j*.025
                box(s,"stainless",(u,y,G+.001),(.008,.129,.0016),bevel=.0005)
    finish(s,"museum-entrances",root)

# Assembly: belvedere_details
def belvedere_details(root):
    palette()
    s=skin()
    for k in (-1,1):
        # Public portal casings, rubber belts, return rollers and trays.
        x=k*2*HALF
        y=-10.597
        for t in (-1,1):
            p=pt(x+.661*t,y,G)
            box(s,"brushed",p+Z*1.136,(.113,.413,2.274),bevel=.017)
            box(s,"ink",p+pt(0,-.211,1.136),(.074,.035,2.232),bevel=.005)
            for j in range(12):
                box(s,"signal",p+pt(0,-.229,.269+.157*j),(.024,.004,.117),bevel=.002)
            box(s,"coal",p+.091*Z,(.138,.446,.182),bevel=.008)
        box(s,"brushed",(x,y,G+2.27),(1.492,.441,.131),bevel=.013)
        box(s,"coal",(x,y-.236,G+2.269),(1.103,.044,.096),bevel=.007)
        box(s,"signal",(x,y-.263,G+2.269),(.121,.011,.047),bevel=.003)
        p=pt(x+1.352*k,y,G)
        box(s,"soft-grey",p+Z*.413,(1.039,1.631,.802),bevel=.059)
        box(s,"soft-grey",p+Z*1.173,(1.113,1.702,.963),bevel=.047)
        for t in (-1,1):
            u=p+t*.86*Y
            box(s,"coal",u+1.174*Z,(.873,.021,.639),bevel=.01)
            for l in range(11):
                box(s,"gutta",u+pt((l-5)*.078,t*.019,1.157),(.073,.021,.56),bevel=.003)
            for r in (-1,1):
                w=p+t*1.563*Y+r*.469*X
                box(s,"brushed",w+.434*Z,(.061,.059,.868),bevel=.007)
                box(s,"brushed",w+.832*Z-t*.323*Y,(.073,.936,.108),bevel=.007)
                drum(s,"coal",.064,0,.039,18,w)
            for j in range(14):
                c=u+Y*t*(.034+j*.067)+Z*.814
                rod(s,"stainless",c-.45*X,c+.45*X,.029,12)
        rect(s,"bronze-fine",k*.046-.04,-13.127,G,k*.046+.04,-8.124,G+.842,.019)
        rect(s,"matte",k*.046-.009,-13.122,G+.838,k*.046+.009,-8.117,G+1.232,.006)
    finish(s,"lobby-counters",root)
    s=skin()
    drum(s,"flint",.537,0,.096,72,bevel=.012)
    drum(s,"bronze",.124,.09,.193,42,bevel=.004)
    drum(s,"brass-trim",.038,.143,3.141,24)
    for z in (2.006,2.071,2.733,3.095):
        drum(s,"brushed",.072,z,z+.049,24,bevel=.009)
    for i in range(8):
        a=i*Q/2
        # Slight sag between independent spokes of the fabric shade.
        prev=None
        for j in range(13):
            u=j/12
            t=[pol(a,1,0,-.414).lerp(pol(a,1,0,.414),v/11) for v in range(12)]
            row=[]
            for l,q in enumerate(t):
                r=.052+u*1.52
                z=3.12-u*.538-.065*sin(pi*u)-.056*sin(pi*l/11)*u
                row.append(q*r+z*Z)
            if prev:
                loft(s,"almond" if i%3 else "loire",[prev,row],False)
            prev=row
        tube(s,"bronze-fine",[pol(a,1,0,-.414)*(.052+u*1.52)+Z*
            (3.102-u*.538-.065*sin(pi*u)) for u in circle(0,1,12)],.012,8)
        rod(s,"patina",pt(0,0,2.02),pol(a,.915,2.712,-.378),.014,10)
        tube(s,"almond",prev,.008,6)
    src=finish(s,"sunshade",root,(-5.486,-8.326,G))
    repeat(src,root,(5.486,-8.326,G),.183)

# Assembly: forecourt
def forecourt(root):
    palette()
    s=skin()
    # Removable post and belt queues. The two central lanes stay clear
    # of the viewing position and both open entrances.
    section(s,["wear","steel-cast","brushed","stainless","wear","chrome"],
        [(.031,.001),(.181,.001),(.181,.008),(.172,.012),(.068,.037),(.034,.04)],36)
    drum(s,"stainless",.03,.027,1.018,20,bevel=.002)
    drum(s,"bead",.039,.838,1.011,20,bevel=.003)
    for z in (.039,.844,1.006):
        drum(s,"brushed",.041,z,z+.018,30,bevel=.003)
    for j in range(4):
        a=j*Q
        box(s,"chrome",pol(a,.04,.926),(.022,.012,.118),a,.002)
    src=finish(s,"stanchion",root,(0,-17.174,G))
    s=skin()
    def rope(p,q,first=True,last=True):
        spans=ceil((p-q).length/2.27)
        for i in range(0 if first else 1,spans+1):
            b=p.lerp(q,i/spans)
            if last or i!=spans:repeat(src,root,b)
            if not i:continue
            a=p.lerp(q,(i-1)/spans)
            prev=None
            for u in circle(.017,.983,18):
                z=.926-.071*sin(pi*u)
                m=a.lerp(b,u)+Z*z
                if prev is not None:
                    beam(s,"wear",prev,m,.005,.049)
                prev=m
    rope(at_grade(0,-17.174),at_grade(0,-31.48),False)
    for sign in (-1,1):
        for i in range(7):
            y=-19.84-i*1.842
            a=at_grade(sign*3.863,y)
            b=at_grade(sign*(39.387+y),y)
            rope(a,b)
            if i==6:break
            if i%2:
                rope(a,at_grade(a.x,y-1.842),False,False)
            else:
                rope(b,at_grade(b.x-sign*1.842,y-1.842),False,False)
        for i in range(4):
            x=sign*(6.616+i*2.561)
            p=at_grade(x,-18.725)
            drum(s,"stainless",.087,0,.864,38,p,.004)
            for z in (.072,.725,.803):
                ring(s,"bronze",.087,z,.004,33,7,p)
        # Information blades and pedestal signs.
        p=at_grade(8.176*sign,-20.516)
        box(s,"wear",p+.018*Z,(1.232,.714,.036),bevel=.013)
        box(s,"bronze-fine",p+Z*1.381,(.136,.121,2.717),bevel=.02)
        box(s,"brushed",p+Z*2.436,(.57,.183,2.178),bevel=.024)
        box(s,"linen",p+Z*2.439,(.533,.196,2.127),bevel=.016)
        for j,c in enumerate("LOUVRE"):
            lettering(s,"ink",c,p+pt(0,-.103,3.192-.25*j),X,Z,.156,.048,1.234)
        m=p+Z*1.655-.107*Y
        u=-X*sign
        tube(s,"wine",[m-.172*u,m+.149*u,m+.023*u+.12*Z],.019,9)
        rod(s,"wine",m+.149*u,m+.023*u-.12*Z,.019,9)
        p=at_grade(3.139*sign,-18.298)
        drum(s,"flint",.33,0,.034,52,p,.007)
        drum(s,"chrome",.053,.021,1.43,20,p)
        box(s,"ink",p+Z*1.448,(.666,.058,.816),bevel=.019)
        box(s,"linen",p+Z*1.455,(.596,.064,.741),bevel=.008)
        lettering(s,"ink","ENTREE" if sign==1 else "SORTIE",p+pt(0,-.035,1.539),X,Z,.077,.073)
        for j in range(3):
            box(s,"bronze",p+pt(0,-.034,1.371-.035*j),(.333,.002,.009))
        for j in range(3):
            x=(2.89+j*1.973)*sign
            p=at_grade(x,-32.797)
            drum(s,"brushed",.092,0,.876,30,p,.007)
            ring(s,"wear",.087,.801,.008,28,7,p)
    finish(s,"parvis-queues",root)
