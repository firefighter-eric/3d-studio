"""Khufu's pyramid at Giza | extant monument and measured internal spaces.

Local x east, y north, z above the casing pavement, metres. The local
meridian follows the mean layout azimuth (~3'54" west of north).
Orientation in the viewer puts the ancient and present entrances in
front. The root translation leaves room for a cut through the bedrock.

Field observations, the interpretation of missing masonry, and the
visible wear patterns are distinct. See the bibliography and scope note
in great-pyramid-giza.json. No scanned maps or photographs are embedded.
"""
INCH=.0254
GRADE=41.60
# AERAgram 16-2, Tables 1 & 2. Side lengths in order N,E,S,W:
# 230.329 230.334 230.384 230.407 and 231.214 231.215 231.174 231.204.
# Pp.12-13 corner plots (GPMP grid, published precision .001 m).
# Use the intersection of the casing diagonals as datum:
# E 499999.987218, N 100000.023293, map axes rotated -3'54".
# Rounding the grid coordinates accounts for a discrepancy of up to
# 1.1 mm against the side tables. The actual survey errors are larger.
CASING=((-115.211581,115.218485),
      (115.117461,115.124185),
      (115.202156,-115.20906),
      (-115.181969,-115.188697))
PAVEMENT=((-115.630114,115.62996),
      (115.583961,115.564656),
      (115.649655,-115.650568),
      (-115.525406,-115.573308))
SOCKET=((-115.951757,115.945325),
      (115.962367,115.922227),
      (116.055197,-116.055028),
      (-115.70553,-115.683103))
# C6, section 22, independently levelled in the four rock cuttings.
SOCKET_Z=tuple(-d*INCH for d in (32.8,28.5,39.9,23.0))
# AERAgram 19-1, pp.18 & 20. Coordinates of the staff and control mark.
MAST,E1=((-0.363949,0.23712),
      (-2.071883,-1.466943))
# Petrie, Gizeh, sections 20 & 25. Tangents at pavement level and
# surviving summit face planes at course 201 (different surveys).
BODY=((-114.383696,114.292517),
      (114.274517,114.331586),
      (114.37627,-114.259533),
      (-114.267091,-114.364571))
TOP=tuple((x*INCH,y*INCH) for x,y in ((-217.6,224.5),(214.1,224.5),
                                     (214.1,-215.),(-217.6,-215.)))
# Reduced from the corrected tables to plate VIII. Units 1/10 inch.
# Corner course thicknesses at NE and SW minus NE *levels*. The two
# partial courses above the summit platform have only NE readings.
RISE=(
    586,491,482,440,402,380,392,378,364,360,337,297,298,294,293,289,
    280,311,381,235,238,345,330,324,323,308,297,292,281,282,278,263,
    263,262,498,411,382,363,339,319,309,280,333,411,379,273,356,355,
    312,280,266,263,256,257,253,248,225,286,287,281,262,244,260,256,
    262,237,350,306,324,278,288,258,253,304,290,236,255,237,231,241,
    232,233,226,278,229,263,219,231,227,385,343,331,294,261,256,230,
    260,375,383,356,335,274,293,263,264,250,248,293,266,232,229,241,
    232,230,221,271,224,356,318,298,291,260,264,243,248,230,226,228,
    221,266,249,232,215,228,212,237,223,257,255,217,210,231,209,311,
    242,239,221,219,217,266,244,230,222,218,205,213,212,216,206,215,
    207,238,221,258,214,212,206,200,205,208,197,212,208,197,203,205,
    203,201,206,265,247,233,225,222,207,211,197,209,205,204,212,201,
    206,207,198,239,235,221,216,228,222,225,214,
)
DIFF=(0,
    -10,24,-5,0,-13,3,52,23,1,18,7,50,9,7,-4,-12,
    -9,-9,1,7,-6,0,1,0,1,5,4,4,3,-1,4,1,
    0,1,-5,2,0,0,-1,-2,-4,10,-2,-2,0,9,2,-2,
    0,1,0,2,2,-2,-4,-4,21,-9,0,-4,-2,4,6,11,
    4,10,0,11,-1,2,-5,-2,4,5,8,20,4,1,5,5,
    8,6,7,7,6,3,11,4,9,6,18,6,5,6,3,12,
    -21,13,20,7,-4,15,11,13,15,10,10,11,11,12,19,8,
    15,6,12,4,12,5,10,5,7,9,17,8,0,0,3,3,
    16,13,12,11,17,8,14,1,15,22,13,19,24,13,23,1,
    21,13,20,18,23,18,23,27,31,25,33,28,30,24,31,28,
    31,27,36,27,32,29,26,32,30,23,33,25,21,28,26,26,
    21,29,21,19,26,21,25,24,31,20,31,25,26,23,16,21,
    21,18,28,25,17,16,14,11,13,
    0,0)
NE=[0.]
for thickness in RISE:
    NE.append(NE[-1]+thickness*.00254)
MEAN=[level+.00127*delta for level,delta in zip(NE,DIFF)]
PLATFORM=MEAN[201]

# Petrie section 64. Passage centre lines vary slightly in plan.
DOOR=287*INCH
CUT=286*INCH
N_START=4010*INCH
Z_START=668.2*INCH
N_JOIN=3016.3*INCH
# Section 64 prints +179.9 inches. Use the traverse in section 39:
# 852.6 - 679.7 = 172.9, also consistent with the measured descent.
Z_JOIN=172.9*INCH
N_FOOT=306*INCH
Z_FOOT=-1181*INCH
UNDER=(N_JOIN*Z_FOOT-N_FOOT*Z_JOIN)/(Z_FOOT-Z_JOIN)
WELL_OPEN=N_START-3840.5*INCH*.8946
PASSAGE=41.3*INCH
DESC_H=1.334
RISE_H=1.331
UP_START=N_JOIN-59.8*INCH*.89748
BYPASS=69.601
GALLERY=1626.8*INCH
Z_GALLERY=852.6*INCH
GREAT_STEP=-.4*INCH
ANTE=284.4*INCH
KING=1692.8*INCH
QUEEN=834.4*INCH
# Opening stations, metres. Widths refer to clear faces.
GSTEP=1694.1*INCH
G_END=-61.7*INCH
G_CUT=GALLERY-(GALLERY-G_END)*223.7/1883.6
# Grand Gallery. Side wall offsets in a vertical section through
# the axis. The last course is measured square to the sloping roof.
G_HEIGHTS=tuple(h*INCH for h in (0.,99.35,132.6,166.2,199.8,233.5,266.5,300.5,333.4))
G_NORTH=tuple(GALLERY-h*INCH for h in (0.,.4,4.7,7.5,10.7,13.7,16.7,19.55))
G_SOUTH=tuple(G_END+h*INCH for h in (0.,3.16,6.34,9.47,12.53,15.73,18.64,21.54))
G_DAV=G_SOUTH[-1]+26.25*INCH
G_DAVX=ANTE+.523
G_BEAM_W=.526
G_BENCH=.582
QSTEP=319.8*INCH
QN=102.*INCH
QS=QN-205.85*INCH
QE=308*INCH
QW=QE-226.47*INCH
QCOURSE=tuple(QUEEN+i*INCH for i in (0,34.13,67.44,99.13,127.13,156.07,184.47))
QRIDGE=1078.7*INCH
AN=-113.7*INCH
AS=-229.8*INCH
AROOF=1841.8*INCH
ANOSE=-137*INCH
ABACK=-153.5*INCH
A_FRONT=ANOSE+.008
A_REAR=ABACK
ASTONE=1692.6*INCH
ALINTEL=ASTONE+1.106
PORTH=1.084
KNE=305*INCH
KN=-330.6*INCH
KS=KN-206.16*INCH
KW=KNE-412.41*INCH
KROOF=1922.65*INCH
KC=tuple(KROOF-(5-i)*47.04*INCH for i in range(6))
K_LINTEL=ASTONE+PORTH
K_CY=(KN+KS)*.5
K_CX=(KW+KNE)*.5
C_X=KW+56.54*INCH
C_Y=KS+67.62*INCH
C_AZ=.0359372149
C_Z=KING-.014
# Undersides of the five lintel courses and the ridge of the gable.
# Intermediate levels scaled from Tavole 7 and 8. Top dimension 64.13.
BEAM_Z=(KROOF,51.866,54.612,57.371,60.174,64.13)
RELIEF=("davison","wellington","nelson","arbuthnot","campbell")
TIER_NS=(5.229,5.191,5.03,5.007,6.274)
TIER_EW=(11.767,11.98,12.083,12.04,11.875)
SOUTH_SEAL=63.6
PIT_TOP=-1056*INCH
PIT_BASE=-1254*INCH
WELL_TOP=GALLERY-35.37*INCH
WELL_X=DOOR-2.27
GROTTO=36.987
GROTTO_BASE=3.407
PIT_N=-40*INCH
PIT_S=-366*INCH
PIT_E=302.9*INCH
PIT_E2=299.6*INCH
PIT_W=-250.6*INCH
PIT_W2=-254.5*INCH
# Four fitted corners (N, W, S, E) of the rounded, skew excavation.
PIT_RING=((4.611,-4.45),(3.149,-5.623),(4.636,-7.004),(6.122,-5.529))
PIT_LOW=-1321*INCH
PIT_STEP=PIT_LOW-40*INCH
PERRING=PIT_BASE-30*.3048
# Position from the plotted scale (Tavola 2, figs 8-10) and measured
# angles/lengths in section 34. SP-NFC is local to the extant face.
GABLE=91.02
APEX=25.52
CORRIDOR=APEX-5.32+.30
NFC_FACE=GABLE-.85
NFC_END=NFC_FACE-9.06
LIP=GABLE+2.05
# The smooth band at the north foot is a remnant of the first course.
TURA_W=-15.569
TURA_E=.612
BREACH=-2.107
MAMUN_FLOOR=MEAN[5]

# Limestone lots, palettes chosen for the exposed core and Tura stone.
LIMES=("c7af90","c8b198","cebaa0","d6c3a4","cbb498","c0a383","ba9d81",
       "d5b990","baa284","b19b87","b4a390","d1baa1","bfac98","b39577",
        )
GAB=("dec199","d5b58d","d1b696","c6aa8c")
PALE=("eadbc2","ded1b9","e6d9c2","c8b69d","e6d1af","d6bea0","cebca6","dfc9ad")
REDS=("826960","745d55","80685e","927b70","7c635b","957568","644c46","766050")
BED=("b29a7f","ae906e","b69979","c5ad90","c0a58c","c6af95","ac9380","b4987d")
FROST=("e6d9c8","e2d9cb","f0e7dc","e0ceb5","e7d7c6","dcd1bf","ebdac5","dacdb7")
for prefix,swatches,rough in (("gable",GAB,.751),("salt",FROST,.757),("core",LIMES,.836),("tura",PALE,.689),
                              ("aswan",REDS,.523),("bed",BED,.895)):
    for i,col in enumerate(swatches):
        finishes[prefix+str(i)]=(col,.006,rough+(i%4-1)*.021)
finishes.update({
    "joint":("86705f",.01,.903),"crumb":("a1896a",.01,.91),
    "deep":("625042",.01,.882),"ochre":("94683e",.024,.811),
    "shadow":("45362c",0,.942),"sand":("dfc497",0,.931),
    "dust":("ddc7a6",0,.902),"edge":("efdcb9",0,.808),
    "talus":("c8ac80",.009,.885),"chalk":("f7eedc",.012,.714),
    "fill":("d6c0a0",0,.932),"trace":("b9a17f",0,.877),
    "iron":("594839",.547,.463),"rust":("884d32",.313,.59),
    "aged":("9f835f",.022,.782),"copper":("8c6a48",.61,.402),
    "rail":("6d3820",.021,.416),"beech":("cfb597",.009,.519),
    "walk":("c1ad94",0,.73),"oak":("d1bfa8",.014,.51),
    "shoes":("4f4840",.63,.405),"wire":("7e7773",.632,.432),
    "cable":("2b231d",.138,.735),"white":("ebdfc4",.218,.496),
    "bronze":("836245",.623,.392),"ivory":("e4d4b6",0,.581),
    "seam":("4f3830",.019,.61),"block":("a99983",.012,.85),
    "slab":("897057",0.,.93),"gypsum":("8a735d",0.,.96),
    "cutrock":("6a5646",0.,.97),"hatch":("967a61",0.,.94),
})
# Assembly helpers

def mix(a,b,q):
    return a+(b-a)*q

def limit(t,a=0.,b=1.):
    return max(a,min(t,b))

def pick(r,seq):
    return seq[int(sample(r,0,len(seq)))]

def hue(r,prefix,n=8):
    return prefix+str(int(sample(r,0,n)))

def edges(a,b,typical,r,spread=.33):
    # Irregular joints, keeping both ends and a sane minimum bond.
    n=max(1,round((b-a)/typical))
    spans=[sample(r,1-spread,1+spread) for i in range(n)]
    factor=(b-a)/sum(spans)
    u=[a]
    for d in spans[:-1]: u.append(u[-1]+d*factor)
    u.append(b)
    return u

def courses(i,x=0,y=0):
    radius=max(5.5,114.3-108.8*MEAN[i]/PLATFORM)
    t=limit(.5-(x+y)/(4*radius))
    return NE[i]+.00254*DIFF[i]*t

def down(y):
    if y<N_JOIN:return mix(Z_FOOT,Z_JOIN,(y-N_FOOT)/(N_JOIN-N_FOOT))
    return mix(Z_JOIN,Z_START,(y-N_JOIN)/(N_START-N_JOIN))

def lower_axis(y):
    return mix(286.4*INCH,DOOR,(y-N_FOOT)/(N_START-N_FOOT))

def up(y):
    return mix(Z_GALLERY,Z_JOIN,(y-GALLERY)/(N_JOIN-GALLERY))

def rising_axis(y):
    return mix(DOOR,286.6*INCH,(y-GALLERY)/(N_JOIN-GALLERY))

def aisle(y):
    return mix(1689*INCH,Z_GALLERY,(y+61.7*INCH)/(GALLERY+61.7*INCH))

def axis(y):
    return mix(ANTE,DOOR,(y-GREAT_STEP)/(GALLERY-GREAT_STEP))

def face_frame(k,x,y):
    return ((x,y),(y,-x),(-x,-y),(-y,x))[k]

def side(k,pt):
    return face_frame((-k)%4,*pt)

def vertical(s,key,poly,a,b):
    # outline CCW in XZ. Extrude northwards.
    loft(s,key,[[(x,y,z) for x,z in poly[::-1]] for y in (a,b)],smooth=False,caps=True)

def profile(s,key,poly,a,b):
    # outline CCW in YZ. Extrude eastwards.
    loft(s,key,[[(x,y,z) for y,z in poly] for x in (a,b)],smooth=False,caps=True)

def quad(s,key,pts):
    i=len(s["v"])
    s["v"].extend(pts)
    face(s,key,[i,i+1,i+2])
    face(s,key,[i+2,i+3,i])

def layer(root,name,tag):
    return node(name,root,display_layer=tag)

def camera_side(k,u):
    x,y=face_frame(k,u,105)
    return "front-east" if x>CUT else "back-west"

def knuckle(s,lot,r,x0,x1,y,z0,z1,depth,worn=1.,grade=0,batter=0.):
    """Broken block with discontinuous spalls at the arrises and a
    shallow boss in the face. Front is +Y, positive batter retreats.
    Sand erosion rounds some corners and leaves sharp cleavage on others.
    """
    w=x1-x0
    h=z1-z0
    size=min(h,w,depth)
    if size<.001: return
    scars=[sample(r)**2 for i in range(4)]
    flake=sample(r,-.95,1.26)
    scraped=sample(r)<.34
    pattern=sample(r)
    # Rim stations, clockwise in XZ. Each corner can break independently.
    n=3+2*grade
    corners=((0,0),(0,1),(1,1),(1,0))
    boss=(x0+sample(r,.37,.62)*w,y+worn*size*sample(r,.002,.04),
          z0+sample(r,.39,.64)*h)
    boss=(boss[0],boss[1]-batter*(boss[2]-z0)/h,boss[2])
    cloud=[]
    for i,(u,v) in enumerate(corners):
        a,b=corners[(i+1)%4]
        k=h if i%2==0 else w
        start=limit((.055+.171*scars[i])*size*worn/k,.007,.269)
        end=limit((.052+.204*scars[(i+1)%4])*size*worn/k,.009,.272)
        for j in range(n+1):
            f=j/n if j==0 or j==n else (j+sample(r,-.26,.26))/n
            t=mix(start,1-end,f)
            # Chipped and pitted joints. Small breaks continue into
            # the top surface even when a face has receded far inwards.
            p=mix(u,a,t)
            q=mix(v,b,t)
            lip=min(f,1-f)
            m=scars[i if f<.5 else (i+1)%4]*(1-2*lip)**2
            cut=sample(r)**5
            base=(.0008+.031*cut+.010*m)*size*worn
            rim=(.015+.052*sample(r)**2+.086*m+.054*cut)*size*worn
            if i==1: rim*=1.2
            if q>.95 and sample(r)<.145: rim*=1.64
            x=x0+p*w
            z=z0+q*h
            toe=y-batter*q
            step=size*worn*(.071+.092*sample(r)+.04*cut+.27*m)
            # Infrequent oblique flake rather than a regular pillow.
            split=max(0.,p-.47-.18*q) if flake>0 else max(0.,.51-p-.47*q)
            loss=max(0.,abs(flake)-.67)*split*.8+max(0.,q-.64)*pattern*.11
            valley=sample(r,-.015,.016)-loss-.06*m
            front=toe+size*worn*valley
            # Keep all four outlines on corresponding rays from the
            # boss. Adjacent knuckles cannot flip through each other.
            a0=limit(1.85*base/size,0.,.095)
            b0=limit(1.81*rim/size,a0+.008,.537)
            bx=mix(x,boss[0],a0)
            bz=mix(z,boss[2],a0)
            back=(bx,y-depth,bz)
            arris=(bx,front-min(depth*.59,step),bz)
            edge=(mix(x,boss[0],b0),front-size*worn*(.019+.046*cut),
                  mix(z,boss[2],b0))
            cloud.append((back,arris,edge,p,q,front))
    # Coherent relief across the chipped face. Structure the fan with
    # uneven concentric ridges rather than displacing a planar decal.
    rows=[[v[j] for v in cloud] for j in range(3)]
    for level in range(grade+1):
        row=[]
        for _,_,edge,p,q,front in cloud:
            f=(level+sample(r,.44,.84))/(grade+1.04)
            x=mix(edge[0],boss[0],f)
            z=mix(edge[2],boss[2],f)
            lip=sample(r,-.026,.022)+.018*sin(q*7+pattern*6+p*2)
            if scraped: lip*=.45
            row.append((x,mix(front,boss[1],f)+size*worn*lip,z))
        rows.append(row)
    # Harden the back and the chipped edge. Keep the face smoother in
    # intact stone. A single material per stone limits the draw count.
    first=len(s["v"])
    m=len(cloud)
    for j,row in enumerate(rows):
        s["v"].extend(row)
        a=first+j*m
        if j==0:
            face(s,lot,list(range(first,first+m))[::-1])
        else:
            for l in range(m):
                b=a+l
                c=a+(l+1)%m
                face(s,lot,[b-m,c-m,c,b],j>=3 and (scraped or grade>0))
    tip=len(s["v"])
    s["v"].append(boss)
    for j in range(m):
        face(s,lot,[tip-m+j,tip-m+(j+1)%m,tip],True)

def local_block(s,k,key,r,x0,x1,y,z0,z1,depth,worn,grade=0):
    start=len(s["v"])
    knuckle(s,key,r,x0,x1,y,z0,z1,depth,worn,grade)
    if k:
        for i in range(start,len(s["v"])):
            x,y,z=s["v"][i]
            a,b=face_frame(k,x,y)
            s["v"][i]=(a,b,z)

def lot_palette(r,num=5):
    tier=pick(r,((0,1,2,3,4,11,7,5),(1,4,2,8,12,7,13,5),
                  (1,8,9,0,4,11,5,6),(0,2,3,5,10,6,12,13)))
    return ["core"+str(pick(r,tier)) for i in range(num)]

def quarry_strip(index):
    # Several adjacent stones per linked strip. New random width, lot,
    # edge damage, streaks, recesses and splitting for each prototype.
    r=[12217+index*3989]
    s=skin()
    units=5+(index*13%5)
    span=8.60
    marks=edges(0,span,span/units,r,.396)
    palette=lot_palette(r)
    loss=sample(r,.56,1.43)
    breach=sample(r)<.138
    for j,(a,b) in enumerate(zip(marks,marks[1:])):
        gap=sample(r,.005,.023)
        shift=sample(r,-.095,.055)-.252*sample(r)**2
        if breach and j==units//2: shift-=.47
        if j and a>.9 and sample(r)<.033:
            cut=sample(r,.243,.429)
            knuckle(s,pick(r,palette),r,a+gap,b-gap,shift+.017,.004,cut-.008,1.41,loss)
            knuckle(s,pick(r,palette),r,a+gap,b-gap,shift-.032,cut,.674,1.34,loss)
        else:
            knuckle(s,pick(r,palette),r,a+gap,b-gap,shift,sample(r,.001,.014),sample(r,.657,.681),1.49,loss)
    return s

def tangent(k,i):
    a=MEAN[i]/PLATFORM
    q=tuple(mix(b,t,a) for b,t in zip(BODY[k],TOP[k]))
    return q

def wall_limits(k,i):
    l=side(k,tangent(k,i))
    h=side(k,tangent((k+1)%4,i))
    return (l[0],h[0])

def hollow(k,i,u):
    # The tangent of a side does not touch the centre of the core.
    # Model both the gentle dishing and the more local central trough.
    a=side(k,tangent(k,i))
    b=side(k,tangent((k+1)%4,i))
    f=limit((u-a[0])/(b[0]-a[0]))
    d=abs(2*f-1)
    r=(.63*(1-d*d)+.37*exp(-((d/.118)**2)))*(.940,.742,.836,.693)[k]
    return mix(a[1],b[1],f)-r*(1-MEAN[i]/PLATFORM)**.801

def strip_bounds(k,i,x0,x1):
    # Central north bay is hand-laid around both entrances. Six irregular
    # bands surround the shaft mouths. Other runs stop at the section cut.
    intervals=[(x0,x1)]
    if k==0 and i<35: intervals=[(x0,-17.),(27.,x1)]
    elif k!=0 and i<2: intervals=[(x0,-23.),(23.,x1)]
    if k in (0,2) and 96<=i<105: intervals=[(x0,-12.),(12.,x1)]
    if k==2 and 12<=i<37: intervals=[(x0,-CUT),(6.82,x1)]
    out=[]
    for a,b in intervals:
        part=CUT if k==0 else -CUT
        if k%2==0 and a<part<b:
            out.extend(((a,part),(part,b)))
        else:
            out.append((a,b))
    return out

def lay_course(root,k,i,r,skins,stones):
    # Vary the end joint of each return. Each two-sided quoin is
    # built separately to take the sloping arris through the turn.
    l,h=wall_limits(k,i)
    h0=MEAN[i+1]-MEAN[i]
    bond=1.784+.094*(-1)**(i+k)
    lo=l+bond+sample(r,.015,.192)
    hi=h-bond-sample(r,.015,.192)
    for a,b in strip_bounds(k,i,lo,hi):
        tag=camera_side(k,(a+b)*.5)
        fill=skins[tag]
        az=-k*pi/2
        subdivisions=edges(a,b,8.54+1.83*(h0-.69),r,.19)
        for x0,x1 in zip(subdivisions,subdivisions[1:]):
            u=.5*(x0+x1)
            sx,sy=face_frame(k,u,hollow(k,i,u))
            z0=courses(i,sx,sy)
            z1=courses(i+1,sx,sy)
            yt=hollow(k,i,x0)
            yf=hollow(k,i,x1)
            retreat=sample(r,-.02,.143)+.17*sample(r)**5
            yt-=retreat
            yf-=retreat
            # Bed behind the fractured arrises. Variable setback and
            # thickness keep the seams recessed even under steep views.
            x,y=face_frame(k,x0,yt)
            alpha=atan2(yf-yt,x1-x0)+az
            length=hypot(yf-yt,x1-x0)
            key="joint" if i%9 else "crumb"
            # Very short runs at the top are laid individually.
            if length<4.46 or i>=190:
                marks=edges(x0,x1,1.18,r,.395)
                for p,q in zip(marks,marks[1:]):
                    local_block(fill,k,hue(r,"core",14),r,p+.009,q-.009,
                                mix(yt,yf,(.5*(p+q)-x0)/(x1-x0))-.07*sample(r),
                                z0+.004,z1-.006,1.53,sample(r,.45,1.15))
            else:
                idx=int(sample(r,0,144))
                src=stones.get(idx)
                at=(x,y,z0)
                scale=(length/8.6,1.013+.19*(h0-.5),(z1-z0)/.68)
                if src is None:
                    # Build the prototype on its first real placement.
                    obj=finish(quarry_strip(idx),"bonded-run",root,at,alpha,lot=idx,
                               display_layer=tag)
                    obj.scale=scale
                    stones[idx]=obj
                else:
                    obj=repeat(src,root,at,alpha,scale)
                    obj["display_layer"]=tag
                    obj["lot"]=idx
                obj["course"]=i+1
                obj["face"]="NESW"[k]
            start=len(fill["v"])
            # A thinner front edge at the top than at the bed.
            xl=max(x0,l+1.14)
            xh=min(x1,h-1.14)
            if xl>=xh: continue
            loft(fill,key,[[(x,y,z) for x,y in (
                (xl,y0-2.55),(xh,y1-2.55),(xh,y1-d),(xl,y0-d))]
                for y0,y1,z,d in ((yt,yf,z0-.024,.731),(yt,yf,z1-(.284 if i==200 else -.012),1.064))],
                smooth=False,caps=True)
            if k:
                for n in range(start,len(fill["v"])):
                    p,q,z=fill["v"][n]
                    fill["v"][n]=(*face_frame(k,p,q),z)

def cladding(root,first,last):
    stones={}
    for o in workshop["scene"].objects:
        if o.get("part")=="bonded-run":
            stones[o["lot"]]=o
    skins={"front-east":skin(),"back-west":skin()}
    for i in range(first,last):
        for k in range(4):
            lay_course(root,k,i,[6521+7537*i+173*k],skins,stones)
    for tag,s in skins.items():
        if s["v"]:
            finish(s,"bond-"+str(first+1)+"-"+str(last)+"-"+tag,root,display_layer=tag)

def crystal(r,n,w,h):
    # Band-limited, seamless noise on the stone surface. Different
    # frequency ratios describe sediment beds, runoff and granular pits.
    g=[[sample(r,-1.58,1.58) for i in range(w)] for j in range(h)]
    weights=[]
    for i in range(n):
        u=i*w/n
        x=int(u)
        f=u-x
        weights.append((x,(x+1)%w,f*f*(3-2*f)))
    data=[]
    for j in range(n):
        v=j*h/n
        y=int(v)
        t=v-y
        t=t*t*(3-2*t)
        row=[a+(b-a)*t for a,b in zip(g[y],g[(y+1)%h])]
        data.extend(row[x]+(row[u]-row[x])*k for x,u,k in weights)
    return data

def sediment(n):
    r=[3403]
    stone=crystal(r,n,8,5)
    grains=crystal(r,n,n,n)
    grains2=crystal(r,n,n//2,n//2)
    karst=crystal(r,n,154,182)
    veins=crystal(r,n,27,24)
    runs=crystal(r,n,56,5)
    rills=crystal(r,n,191,9)
    strata=crystal(r,n,9,56)
    color=[]
    depth=[]
    for i in range(n*n):
        a,b,c=grains[i],grains2[i],karst[i]
        d,e,f=veins[i],strata[i],stone[i]
        j=i//n*n+(i+int(1.47*f+.79*d+.27*c))%n
        wet=runs[j]+.48*rills[j]
        drag=limit((wet-1.12)*2.87+c*.47+f*.92+.72*d)
        pitting=limit((-a-b-.844*c-.43*d-1.31)*.94)
        seam=exp(-26*(e+.16*f+.29*c)**2)*limit(f-.34*d)
        relief=.173*a+.264*b+.449*c+1.58*d+2.87*f+.432*e
        relief-=.79*seam+.78*pitting-.29*drag
        tone=.788+.077*f+.047*d+.023*e+.058*c+.042*b+.031*a
        tone=limit(tone-.16*pitting-.107*seam,.26,.958)
        color.extend((mix(tone,.995,.78*drag),mix(tone,.997,.857*drag),
                      mix(tone,.995,.908*drag),1.))
        depth.append(relief)
    normals=[]
    for i in range(n*n):
        row=i//n*n
        u=depth[row+(i-1)%n]-depth[row+(i+1)%n]
        v=depth[i-n]-depth[(i+n)%(n*n)]
        g=.5/sqrt(1+u*u+v*v)
        normals.extend((.5+u*g,.5+v*g,.5+g,1.))
    return color,normals

def local_maps(n,names,pixels,prefix,count,factor,period):
    maps=[]
    for name,data in zip(names,pixels):
        tex=bpy.data.images.new(name,n,n,alpha=False)
        if len(maps): tex.colorspace_settings.name="Non-Color"
        tex.pixels.foreach_set(data)
        tex.update()
        tex.pack()
        maps.append(tex)
    active=set()
    for i in range(count):
        key=prefix+str(i)
        if key not in materials: continue
        mat=materials[key]
        active.add(mat)
        graph=mat.node_tree
        shader=next(node for node in graph.nodes if node.type=="BSDF_PRINCIPLED")
        # Multiplication blends only original fields made in this study.
        color=graph.nodes.new("ShaderNodeMix")
        color.data_type="RGBA"
        color.blend_type="MULTIPLY"
        color.inputs[0].default_value=1.
        color.inputs[6].default_value=shader.inputs["Base Color"].default_value
        color.location=(-476,369)
        normal=graph.nodes.new("ShaderNodeNormalMap")
        normal.inputs["Strength"].default_value=factor
        normal.location=(-476,-78)
        graph.links.new(color.outputs[2],shader.inputs["Base Color"])
        graph.links.new(normal.outputs[0],shader.inputs["Normal"])
        for j,dest in enumerate((color.inputs[7],normal.inputs[1])):
            uv=graph.nodes.new("ShaderNodeTexImage")
            uv.image=maps[j]
            uv.location=(-842,378-j*489)
            graph.links.new(uv.outputs[0],dest)
    # Planar projection along each dominant normal. A deterministic phase
    # shift per linked group prevents a pattern across neighbouring runs.
    used=set()
    seed=[314267]
    for item in workshop["scene"].objects:
        if item.type!="MESH" or item.data in used: continue
        mesh=item.data
        used.add(mesh)
        slots=[m in active for m in mesh.materials]
        if not any(slots): continue
        uv=mesh.uv_layers.get("Masonry") or mesh.uv_layers.new(name="Masonry")
        st=[0.]*(2*len(mesh.loops))
        uv.data.foreach_get("uv",st)
        offset=[sample(seed) for j in range(3)]
        coords=[tuple(t/period+off for t,off in zip(v.co,offset)) for v in mesh.vertices]
        for f in mesh.polygons:
            if not slots[f.material_index]: continue
            x,y,z=map(abs,f.normal)
            u=1 if x>max(y,z) else 0
            v=1 if z>max(x,y) else 2
            for j,k in enumerate(f.vertices):
                start=2*(f.loop_start+j)
                st[start]=coords[k][u]
                st[start+1]=coords[k][v]
        uv.data.foreach_set("uv",st)
        mesh.update()

def fragment(s,key,r,x0,x1,y0,y1,z0,z1,loss=.58,grade=1,offset=(0.,0.)):
    # Natural damage around multiple exposed sides of a quoin, paving
    # slab or a stone in a retaining wall. Offset is measured at the top.
    w=x1-x0
    h=z1-z0
    d=y1-y0
    size=min(w,d,h)
    if size<.0007:return
    u=(x0+x1)*.5
    v=(y0+y1)*.5
    n=2+grade
    corners=((x0,y0),(x1,y0),(x1,y1),(x0,y1))
    wear=[sample(r,.088,.331)*loss*size for j in range(4)]
    shell=[[] for j in range(4)]
    for i,(a,b) in enumerate(corners):
        c,e=corners[(i+1)%4]
        m=hypot(c-a,e-b)
        lo=max(.004,min(.337,wear[i]/m))
        hi=min(.996,max(.663,1-wear[(i+1)%4]/m))
        for j in range(n+1):
            f=j/n
            if j and j<n:f+=sample(r,-.27,.27)/n
            x=mix(a,c,mix(lo,hi,f))
            y=mix(b,e,mix(lo,hi,f))
            # The same silhouette is sampled at each height.
            erosion=(.034+.186*sample(r)**2)*loss
            slit=limit(sample(r,-.38,1.1)**4,0,1)*.115
            for h0,(q,t) in enumerate(((.004*sample(r),.092),(.172,.024),(.777,0.),(1.,.086))):
                height=limit(q+sample(r,-.09,.09)*(.18 if h0 in (0,3) else 1))
                weather=limit((erosion+slit+t)*sample(r,.37,.97),.0008,.5)
                x2=x+(u-x)*weather*size/w+offset[0]*height
                y2=y+(v-y)*weather*size/d+offset[1]*height
                shell[h0].append((x2,y2,mix(z0,z1,height)))
    loft(s,key,shell,smooth=False,caps=True)

def corners_at(root,first,last):
    stones={"front-east":skin(),"back-west":skin()}
    for i in range(first,last):
        for k in range(4):
            x,y=tangent(k,i)
            sign=1 if x<0 else -1
            side_y=1 if y<0 else -1
            r=[2374+559*i+83*k]
            w=1.938+sample(r,-.18,.24)
            d=1.929+sample(r,-.22,.22)
            a=x+sign*sample(r,.014,.357)
            b=y+side_y*sample(r,.046,.376)
            z0=courses(i,x,y)
            z1=courses(i+1,x,y)
            s=stones["front-east" if x>CUT else "back-west"]
            fragment(s,hue(r,"core",14),r,min(a,x+sign*w),max(a,x+sign*w),
                     min(b,y+side_y*d),max(b,y+side_y*d),z0+.003,z1-.004,
                     sample(r,.54,1.21),2, (sign*sample(r,.031,.206),side_y*sample(r,.02,.21)))
    for tag,s in stones.items():
        if s["v"]:finish(s,"quoin-"+str(first+1)+"-"+tag,root,display_layer=tag)

def line_n(k,marks,u):
    p=side(k,marks[k])
    q=side(k,marks[(k+1)%4])
    return mix(p[1],q[1],(u-p[0])/(q[0]-p[0]))

def stone_sheet(s,key,r,a,b,y0,y1,low,top,tilt=0,bevel=.018):
    # Pavement flag with corners knocked off. Preserve the three
    # load-bearing planes and edge direction, including its survey skew.
    depth=y1-y0
    w=b-a
    k=min(bevel,min(depth,w,top-low)*.137)
    pts=((a+k,y0),(b-k,y0),(b,y0+k),(b,y1-k),(b-k,y1),
         (a+k,y1),(a,y1-k),(a,y0+k))
    rows=[]
    for z,q in ((low,.45),(low+k,0),(top-k,0),(top,1.)):
        row=[]
        for x,y in pts:
            u=mix(x,(a+b)*.5,q*k/(w*.524))
            v=mix(y,(y0+y1)*.5,q*k/(depth*.504))
            row.append((u,v+(u-a)*tilt,z))
        rows.append(row)
    loft(s,key,rows,smooth=False,caps=True)

def podium_piece(root,k,a,b,tag):
    r=[11267+int(113+k*4019+a)]
    flag=skin()
    cut=skin()
    angle=-k*pi/2
    marks=edges(a,b,1.726,r,.416)
    tilt=(line_n(k,PAVEMENT,b)-line_n(k,PAVEMENT,a))/(b-a)
    for j,(x,u) in enumerate(zip(marks,marks[1:])):
        mid=(x+u)/2
        y=line_n(k,PAVEMENT,x)
        c=line_n(k,CASING,x)
        intact=k==0 and -20<mid<28
        missing=not intact and abs(mid)>25 and sample(r)<.243
        top=0 if intact or abs(mid)<25 else sample(r,-.067,.001)
        if missing:
            fragment(flag,hue(r,"bed"),r,x+.018,u-.017,111.79,y-sample(r,.03,.81),
                     -.479,sample(r,-.217,-.079),.76,1)
        else:
            stone_sheet(flag,hue(r,"tura"),r,x+.004,u-.004,111.83,y,-.463,top,
                        tilt,sample(r,.009,.062))
            if k==0 and (mid>TURA_E+.82 or mid<TURA_W-.5):
                if sample(r)<.42:
                    # Interrupted weather line left by removed casing.
                    beam(flag,"trace",(x+.074,c,top+.001),(u-.041,line_n(k,CASING,u),
                         top+.001),.016,.0025)
        rect(cut,"bed3",x,110.4,-.626,u,y+.01,-.344)
    # A strip of the neighbouring court. A service path is level with
    # the N platform on the approach, with the edge exposed farther west.
    limit_y=(122.518,119.638,119.197,119.924)[k]
    paving=edges(a,b,2.274,r,.487)
    if k==0 and b==CUT:
        paving=[x for x in paving if x<-6.26]+[-5.562,-3.28,-1.36,.038,1.522,3.615,5.441,CUT]
    for x,u in zip(paving,paving[1:]):
        mid=(x+u)/2
        y=line_n(k,PAVEMENT,x)
        path=k==0 and 5.441<mid<26.1
        height=0 if path else sample(r,-.412,-.296)
        missing=not path and sample(r)<.304
        end=min(limit_y-.44,y+sample(r,1.8,3.618))
        if k==0 and -5.56<mid<5.441:
            # The court is one worn step lower than the platform. A few
            # projecting broken slabs remain in front of the polished band.
            stone_sheet(flag,hue(r,"bed"),r,x+.007,u-.007,y+.003,end,
                        -.716,-.467+sample(r,-.033,.008),tilt,.029)
            if mid<.038:
                d=(1.236 if u>.01 else sample(r,.71,1.231))
                fragment(flag,hue(r,"bed"),r,x+.015,u-.011,y+.013,y+d,-.452,
                         sample(r,-.065,-.013),.536,3,(.05,-.034))
            else:
                for j in range(16):
                    xx=sample(r,x+.012,u-.012)
                    yy=sample(r,y+.021,end)
                    if abs(xx-1.81)<.079 or abs(xx-3.25)<.079:continue
                    small_fall(flag,r,xx,yy,-.452,sample(r,.017,.099),"sand")
        elif missing:
            fragment(flag,hue(r,"bed"),r,x+.01,u-.01,y+.02,end,
                     -.762,height-.053,sample(r,.38,1.29),1)
        else:
            stone_sheet(flag,"tura"+str(pick(r,(0,1,2,4,7))) if path else hue(r,"bed"),
                        r,x+.009,u-.009,y+.012,end,-.761,height,tilt,.012 if path else .036)
        # A small discontinuity at the end of each slab is worn by sand.
        fragment(cut,pick(r,("sand","sand","talus","bed3")),r,x,u,end-.084,limit_y,
                 -.894,min(height-.017,-.311),.34,2)
        if path:
            stone_sheet(flag,"dust",r,x+.009,u-.009,end+.006,limit_y-.006,-.386,0,0,.011)
        elif k==0 and mid<TURA_W+.1:
            if sample(r)<.816:
                fragment(cut,pick(r,("sand","dust","bed5")),r,x+.017,u-.024,y+.029,end-.012,
                         height-.06,sample(r,height+.101,-.065),.91,1)
    # Geological section just below the dressed platform and court.
    rect(cut,"crumb",a,110.36,-1.256,b,limit_y,-.751)
    rect(cut,"bed2",a,110.36,-.76,b,limit_y-.08,-.549)
    for y,z,n in ((limit_y,-1.145,11),(limit_y,-.986,9),(limit_y,-.787,8),
                  (limit_y,-.637,10)):
        xs=edges(a,b,n,r,.43)
        for x,u in zip(xs,xs[1:]):
            fragment(cut,hue(r,"bed"),r,x,u,y-.34,y+sample(r,.011,.094),
                     z-.126,z+.137,.814,2)
    parent=layer(root,"platform-strip",tag)
    finish(flag,"pavement-"+"NESW"[k],parent,origin,angle,display_layer="plateau")
    finish(cut,"court-"+"NESW"[k],parent,origin,angle,display_layer="plateau")

def corner_socket(root,k):
    x,y=SOCKET[k]
    z=SOCKET_Z[k]
    r=[1872+k*1731]
    s=skin()
    f=1 if x>0 else -1
    g=1 if y>0 else -1
    ux=119.638 if f>0 else 119.924
    uy=122.518 if g>0 else 119.197
    a=abs(x)
    b=abs(y)
    # Section through the corner rock cut. Keep the levelled floor
    # continuous. The roughness is confined to the surround.
    rect(s,"bed2",112.,112.,-1.256,ux,uy,z-.081)
    rect(s,"bed4",112.,112.,z-.09,a,b,z,.004)
    rect(s,"bed5",a,112.,z-.096,ux,b,-.277,.022)
    rect(s,"bed1",112.,b,z-.094,ux,uy,-.311,.046)
    for group in (0,1):
        start=112.
        end=a if group else b
        xs=edges(start,end,1.147,r)
        for i,j in zip(xs,xs[1:]):
            lo=(i,b) if group else (a,i)
            hi=(j,uy) if group else (ux,j)
            fragment(s,hue(r,"bed"),r,lo[0],hi[0],lo[1],hi[1],
                     -.411,sample(r,-.248,-.059),.711,2)
    # A few surviving teeth on the inside of the quarry cut.
    for j in range(4):
        w=sample(r,.46,1.28)
        d=sample(r,.51,1.36)
        xx=112+1.212*(j%2)
        yy=112+1.22*(j//2)
        fragment(s,hue(r,"core",14),r,xx,xx+w,yy,yy+d,z-.04,sample(r,-.223,.132),1.22,3)
    s["v"]=[(f*i,g*j,q) for i,j,q in s["v"]]
    if f*g<0:s["f"]=[face0[::-1] for face0 in s["f"]]
    finish(s,"socket-"+("nw","ne","se","sw")[k],root,display_layer=(
            "front-east" if f>0 else "back-west"),below_pavement=-z)

def enamel(root,label,k,x,y,z,w,h,res,ink,ground,letters,tag):
    # The board faces out. Each line is local lettering rendered for this
    # model and stored as (start, length) ink spans per row, top down.
    # It does not require external typefaces, images or linked assets.
    width,height=res
    r=[4563]
    data=[]
    for i in range(width*height):
        wear=sample(r,.853,1.025)
        data.extend((ground[0]*wear,ground[1]*wear,ground[2]*wear,1.))
    for x0,y0,rows in letters:
        for j,line in enumerate(rows.split("|")):
            for interval in line.split():
                start,n=interval.split(",")
                a=(height-1-y0-j)*width+x0+int(start)
                data[4*a:4*(a+int(n))]=list(ink)*int(n)
    img=bpy.data.images.new(label,width,height,alpha=False)
    img.pixels.foreach_set(data)
    img.update()
    img.pack()
    mat=paint(label,"ffffff",.135,.588)
    nt=mat.node_tree
    bs=next(node for node in nt.nodes if node.type=="BSDF_PRINCIPLED")
    tex=nt.nodes.new("ShaderNodeTexImage")
    tex.image=img
    tex.location=(-417,315)
    nt.links.new(tex.outputs[0],bs.inputs["Base Color"])
    surface=skin()
    solid(surface,label,[(x+w*.5,y,z-h*.5),(x-w*.5,y,z-h*.5),
                         (x-w*.5,y,z+h*.5),(x+w*.5,y,z+h*.5)])
    mesh=finish(surface,label,root,origin,-k*pi/2,display_layer=tag).data
    mesh.uv_layers.new(name="Masonry").data.foreach_set("uv",[0.,0.,1.,0.,1.,1.,0.,1.])
    mesh.update()

def board(root,key,k,x,y,z,w,h,tag,posts):
    s=skin()
    gauge=.034 if posts else .008
    box(s,"brass-trim" if posts else "aged",(x,y-gauge/2,z),(w+.053,gauge,h+.045),
        bevel=.003)
    if posts:
        box(s,"cable",(x,y+.002,z),(w+.017,.006,h+.021),bevel=.002)
        for r in (-1,1):
            a=x+r*(w/2+.041)
            box(s,"anodised",(a,y-.017,(z+h*.5-.491)/2),
                (.038,.051,z+h*.5+.511),bevel=.004)
            box(s,"shoes",(a,y-.021,-.461),(.127,.163,.059),bevel=.006)
            for d in (-1,1):
                rod(s,"wire",(a-.027,y-.017,z+d*h*.414),
                    (a+.027,y-.017,z+d*h*.414),.006,6)
    for p in (-1,1):
        for q in (-1,1):
            a=x+p*(w*.5-.009)
            b=z+q*(h*.5-.01)
            rod(s,"iron",(a,y-.006,b),(a,y+.008,b),.004,9)
    finish(s,key,root,origin,-k*pi/2,display_layer=tag)

def dressing(s,r,k,a,b,key,worn,height,rear_depth):
    # Each dressed block has its own worn arris, narrow bed joint
    # and surviving face. On the north the projected run is 1.173 m
    # for 1.496 m rise (Cole), in line with the mean face angle.
    retreat=height*1.173/1.496
    w=b-a
    m=9
    grid=[i/m for i in range(m+1)]
    broken=sample(r,.047,.438)*worn
    chip=pick(r,(-1,1))
    stone=[]
    for q in (0,.014,.25,.61,.903,.986,1.):
        row=[]
        for t in grid:
            x=mix(a,b,t)
            amount=1. if chip<0 else -1.
            v=1-t if chip>0 else t
            flake=broken*(max(0.,.274-v)/.274)**1.36*q*q
            edge=abs(2*t-1)**4
            d=sample(r,.001,.006)*worn+edge*sample(r,.021,.086)*worn
            y=line_n(k,CASING,x)
            if q in (0,1.):d+=sample(r,.012,.071)*worn
            row.append((x+amount*flake*.142,y-retreat*q-d-flake-sample(r,0,.007),
                        height*q-.141*flake))
        stone.append(row)
    for row,upper in zip(stone,stone[1:]):
        for j in range(m):
            quad(s,key,[row[j+1],row[j],upper[j],upper[j+1]])
    for i,f in ((0,1),(-1,-1)):
        x=(a,b)[i]
        y=line_n(k,CASING,x)-rear_depth
        # X negative at the first side looking from outside the monument.
        for lower,upper in zip(stone,stone[1:]):
            color="bed2" if k==0 and i==-1 and b>TURA_E-.04 else key
            quad(s,color,[lower[i],(x,y,lower[i][2]),(x,y,upper[i][2]),upper[i]][::f])
    for i,f in ((0,-1),(-1,1)):
        row=stone[i]
        for j in range(m):
            p=row[j]
            q=row[j+1]
            quad(s,key,[p,(p[0],line_n(k,CASING,p[0])-rear_depth,p[2]),
                        (q[0],line_n(k,CASING,q[0])-rear_depth,q[2]),q][::f])
    solid(s,key,[(x,line_n(k,CASING,x)-rear_depth,z)
                 for x,z in ((a,0),(b,0),(b,height),(a,height))])

def backing(s,r,k,a,b,i,typical=1.55,gap=.01,push=0,rough=1.,detail=1):
    if b-a<.058:return
    marks=edges(a,b,typical,r,.356)
    for j,(l,h) in enumerate(zip(marks,marks[1:])):
        x=(l+h)*.5
        y=hollow(k,i,x)-push-sample(r,-.08,.171)
        xx,yy=face_frame(k,x,y)
        z0=courses(i,xx,yy)
        z1=courses(i+1,xx,yy)
        worn=sample(r,.406,1.182)*rough
        knuckle(s,hue(r,"core",14),r,l+gap,h-gap,y,z0+.005,
                z1-.004,1.831,worn,detail,sample(r,-.061,.142))
        rect(s,"joint",l,y-2.82,z0-.035,h,y-1.16,z1-.163)

def other_remnants(root,k):
    r=[13477+524*k]
    # Concentrate the remnants where the survey reports a surviving
    # edge. Worn limits interpolate between observations, chiefly W.
    ranges=(((0,0),),((-7.1,-3.018),(5.3,8.42)),((-7.4,-3.1),(.05,2.64)),
            ((-22.42,-17.61),(-15.72,-5.4),(-4.55,-1.67),(5.69,8.23),(14.749,17.54)))
    dividers=[-23,23]
    if k==2:dividers.insert(1,-CUT)
    for begin,end in zip(dividers,dividers[1:]):
        s=skin()
        last=begin
        for a,b in ranges[k]:
            x=max(a,begin)
            u=min(b,end)
            if x>=u:continue
            backing(s,r,k,last,x,0,1.71,.012,.12)
            backing(s,r,k,x,u,0,1.615,.009,.907,.735)
            marks=edges(x,u,1.776,r,.374)
            for l,h in zip(marks,marks[1:]):
                if h-l<.154:continue
                height=sample(r,.15,1.183)
                if k==3 and l<-7:height=sample(r,.603,1.32)
                dressing(s,r,k,l+.007,h-.006,hue(r,"tura"),sample(r,1.173,2.11),
                         height,2.633)
                if height<.96:
                    y=line_n(k,CASING,l)
                    fragment(s,hue(r,"core",14),r,l+.02,h-.02,y-2.45,y-1.782,
                             height-.05,sample(r,1.1,1.432),1.154,2)
            last=u
        backing(s,r,k,last,end,0,1.694,.012,.108)
        backing(s,r,k,begin,end,1,1.837,.011,.011)
        finish(s,"casing-remnant-"+"NESW"[k],root,origin,-pi*k/2,
               display_layer=camera_side(k,.5*(begin+end)))

def low_wall(s,r,a,b,i,front,coursed=.581,lots=None,spacing=1.711):
    if b-a<.043:return
    marks=edges(a,b,spacing,r,.376)
    for j,(x,u) in enumerate(zip(marks,marks[1:])):
        z0=MEAN[i]
        top=MEAN[i+1]
        y=front+sample(r,-.127,.059)*coursed
        key=pick(r,lots) if lots else hue(r,"core",14)
        knuckle(s,key,r,x+.004,u-.005,y,z0+.001,
                top-.003,1.991,sample(r,.33,.99)*coursed,2,sample(r,-.02,.145)*coursed)
        # Support behind the front arris, including the landing.
        rect(s,"crumb",x,y-3.127,z0-.016,u,y-.842,top-.043)
        if coursed<.6 or (sample(r)<.16 and i<6):
            n=sample(r,.811,1.148)
            stone_sheet(s,hue(r,"core",14),r,x+.003,u-.005,y-2.967,y-n,top-.109,top,0,.014)

def ascending_flight(s,r,start,end,y0,y1,i,sign):
    # The two staggered access stairs are modern insertions. Short
    # risers have square nosings against the much larger backing blocks.
    bottom=MEAN[i]
    h=MEAN[i+1]-bottom
    n=round(h/.179)
    span=abs(start-end)
    step=span/n
    depth=(1.581,1.54,1.4,1.33,1.41)[i]
    for j in range(n):
        u=start+sign*step*j
        v=u+sign*step
        a,b=min(u,v),max(u,v)
        top=bottom+(j+1)*h/n
        y=mix(y0,y1,j/(n-1))
        size=top-bottom
        key=pick(r,("tura0","tura4","tura1","tura7"))
        stone_sheet(s,key,r,a+.002,b-.002,y-depth,y,bottom-.008,top,0,.009)
        if i and j<3:
            # A bearing patch where the stair touches the eroded arris.
            stone_sheet(s,"core3",r,a+.002,b-.002,y-depth,y-.036,bottom-.279,bottom,0,.012)
        if j in (n-1,0) or sample(r)<.33:
            beam(s,"trace",(u+.003*sign,y-.118,top-.031),
                 (u+.003*sign,y-.877,top-.031),.001,.002)
        # A slightly battered backing stone under the next course.
        knuckle(s,hue(r,"core",14),r,a+.001,b-.001,y-depth-.006,bottom-.013,
                bottom+h-.004,2.886,.4,1)
        if j==n-1:
            stone_sheet(s,"tura3",r,a+.002,b-.002,y-depth-1.75,y-depth+.012,
                        top-.065,top,0,.012)
    return (min(start,end),max(start,end))

def footing(root,sign):
    r=[1984+988*sign]
    east=sign<0
    edge=(CUT,27.) if east else (-17.,CUT)
    flights=(((25.191,22.983,115.13,113.974),(22.36,20.382,113.982,112.96),
              (20.017,18.049,112.877,111.978),(17.447,15.581,111.903,111.097),
              (15.072,13.309,111.041,110.485)) if east else
             ((-17.,-15.601,115.18,114.34),(-15.489,-13.407,113.974,113.131),
              (-13.11,-11.135,112.928,112.143),(-10.417,-8.61,111.942,111.159),
              (-8.241,-6.596,111.017,110.461)))
    tag="front-east" if east else "back-west"
    s=skin()
    steps=skin()
    for i,(a,b,y0,y1) in enumerate(flights):
        l,u=ascending_flight(steps,r,a,b,y0,y1,i,sign)
        front=(114.171,113.017,111.994,111.169,110.637)[i]
        x0,x1=edge
        if i==0:
            if east:
                low_wall(s,r,x0,l,0,front,.367)
            else:
                low_wall(s,r,u,TURA_W,0,front,.337)
                low_wall(s,r,TURA_W,TURA_E,0,112.377,.374)
                low_wall(s,r,TURA_E+.021,3.184,0,112.413,.485)
                low_wall(s,r,3.184,5.466,0,112.434,.506)
                low_wall(s,r,5.466,x1,0,112.712,.752)
        elif east:
            low_wall(s,r,x0,l,i,front,.401)
        else:
            low_wall(s,r,u,x1,i,front,.35 if i==4 else .598)
        if east:
            if i==2:
                low_wall(s,r,u,24.932,i,111.698,.781)
                low_wall(s,r,26.52,x1,i,111.619,.856)
                knuckle(s,"core1",r,24.937,26.512,111.501,MEAN[i]+.008,MEAN[i+1]-.005,
                        2.843,.461,3,.058)
                rect(s,"core1",25.317,111.21,3.19,26.136,111.544,3.571,.008)
            else:
                low_wall(s,r,u,x1,i,front-.133,.961)
        else:
            low_wall(s,r,x0,l,i,front-.083,.934)
    if not east:
        rect(s,"crumb",.008,111.496,-.011,5.842,112.148,.341)
    finish(s,"entry-platform-"+tag,root,display_layer=tag)
    finish(steps,"visitor-stairs-"+tag,root,display_layer=tag)

def riven(s,key,r,outline,back,front,wear=.1,n=5,pivot=None,lean=0.,rough=1.):
    # Convex hewn stone in elevation. Carve transverse spalls around
    # the perimeter. Vary the relief on a denser field inside the rim.
    area=sum(x*b-z*a for (x,z),(a,b) in zip(outline,outline[1:]+outline[:1]))
    if area>0:outline=outline[::-1]
    m=len(outline)
    if pivot is None:
        pivot=(sum(pt[0] for pt in outline)/m,sum(pt[1] for pt in outline)/m)
    cx,cz=pivot
    rim=[]
    for j,(x,z) in enumerate(outline):
        a,b=outline[(j+1)%m]
        num=max(4,round(n*hypot(a-x,b-z)))
        d=sample(r,.56,.98)
        crack=sample(r,.15,.89)
        for i in range(num):
            t=0 if i==0 else (i+sample(r,-.294,.294))/num
            h=(.06+.55*sample(r)**3+.319*d*(1-t)**4)
            if abs(t-crack)<.044:h+=.52*rough
            rim.append((mix(x,a,t),mix(z,b,t),wear*h))
    rows=[]
    for l,u,v in ((-1,0.,.05),(0,0.,.12),(1,.35,.32),(2,.81,.96)):
        row=[]
        for x,z,t in rim:
            f=min(.32,v*t/max(.31,hypot(x-cx,z-cz)))
            a=mix(x,cx,f)
            b=mix(z,cz,f)
            y=back if l==-1 else front-(1.18-u)*t+lean*(b-cz)
            row.append((a,y,b))
        rows.append(row)
    for j in range(1,10):
        row=[]
        for (x,z,d),(a,y,b) in zip(rim,rows[3]):
            f=(j+sample(r,-.295,.295))/10
            u=mix(a,cx,f)
            q=mix(b,cz,f)
            wobble=.053*sin(6*u+2*q)*cos(8.4*q-3*u)+.043*cos(7.92*u-12*q)
            bump=sample(r,-.113,.114)+wobble-.28*sample(r)**10
            depth=front+lean*(q-cz)+wear*rough*bump-.262*d*(1-f)**8
            row.append((u,depth,q))
        rows.append(row)
    loft(s,key,rows,smooth=True)
    n0=len(s["v"])-len(rows)*len(rim)
    face(s,key,list(range(n0,n0+len(rim)))[::-1])
    apex=len(s["v"])
    s["v"].append((cx,front,cz))
    for i in range(len(rim)):
        face(s,key,[apex-len(rim)+i,apex-len(rim)+(i+1)%len(rim),apex],True)

def middle_tier(s,r,x0,x1,base,side):
    east=side>0
    # Sawn facing on repaired stones and recesses cut into the large
    # steps, particularly the double-height ledge above the ticket path.
    stairs=(12.19,11.611,11.177,14.817,17.18,17.623,21.117,22.754)
    for i in range(5,16):
        y=hollow(0,i,DOOR)
        a=x0
        b=x1
        if i<=7 and not east:
            w,e=((-4.041,-.473),(-4.041,-.473),(-4.041,-.473))[i-5]
            low_wall(s,r,x0,w,i,y+.021,.964)
            a=e
        if i<=6:
            outer=10.098 if east else 5.02
            lo,hi=(CUT,outer) if east else (outer,CUT)
            if i==5:
                if east:low_wall(s,r,hi,b,i,108.694,.672)
                else:low_wall(s,r,a,lo,i,108.846,.501)
                knuckle(s,"core1" if east else "core3",r,lo+.003,hi-.005,
                        109.902,base+.002,7.768,2.774,.186,3,.024)
                rect(s,"joint",lo,105.777,base,hi,108.57,7.378)
                stone_sheet(s,hue(r,"tura"),r,lo+.012,hi-.009,106.449,109.826,
                            7.652,7.787,0,.013)
            else:
                if east:low_wall(s,r,hi,b,i,107.658,1.)
                else:low_wall(s,r,a,lo,i,107.614,.914)
                low_wall(s,r,lo,hi,i,106.954,.891)
            continue
        gap=1.394 if i<=8 else 1.119
        y-=.743 if i==7 else (.106 if i<14 else .027)
        if not east:
            low_wall(s,r,a,b,i,y,sample(r,.762,1.169))
        else:
            if i<13:
                mid=stairs[i-5]
                lo=mid-.53
                hi=mid+.53
                low_wall(s,r,a,lo,i,y,.88)
                low_wall(s,r,hi,b,i,y,.924)
                low_wall(s,r,lo,hi,i,y-gap,.454,("core2","core7","core4"))
                count=5 if i<9 else 4
                for t in range(count):
                    z=mix(MEAN[i],MEAN[i+1],(t+1)/count)
                    stone_sheet(s,"tura3",r,lo+.008,hi-.006,
                                y-.28*t-.276,y-.28*t,MEAN[i]-.003,z,0,.008)
            else:
                low_wall(s,r,a,b,i,y,sample(r,.88,1.17))
    # The flat bed at the bottom of the ancient entrance bay.
    lo,hi=(CUT,11.012) if east else (3.487,CUT)
    xx=edges(lo,hi,1.512,r)
    for u,v in zip(xx,xx[1:]):
        knuckle(s,hue(r,"core",14),r,u+.003,v-.003,102.308,
                14.718,15.396,2.326,.411,2)
        stone_sheet(s,hue(r,"core",14),r,u+.006,v-.007,99.675,102.24,
                    15.166,15.448,0,.041)

def mantle(i,sign):
    widths=((4.093,4.451),(4.07,4.336),(4.095,4.517),(4.63,4.798),
            (4.353,4.467),(4.514,4.558),(4.21,4.319),(4.097,4.312),
            (4.196,4.05),(4.381,4.124),(4.375,4.49),(4.205,4.209),
            (4.231,4.156),(4.232,4.741),(4.12,4.296),(3.981,4.167),
            (3.777,4.031),(3.33,3.63),(2.503,2.114))
    return DOOR+sign*widths[i-16][int(sign>0)]

def return_walls(root,sign):
    r=[16463+577*sign]
    tag="front-east" if sign>0 else "back-west"
    wall=skin()
    inner=skin()
    for i in range(16,35):
        joint=mantle(i,sign)
        a,b=(joint,27.) if sign>0 else (-17.,joint)
        backing(wall,r,0,a,b,i,1.473,.007,sample(r,-.006,.202),
                sample(r,.758,1.292),1)
        # The stonework turns well into the hollow at either side.
        front=hollow(0,i,joint)-.077
        outer=joint+sign*1.571
        inner_edge=joint-sign*sample(r,.006,.21)
        z0=MEAN[i]
        z1=MEAN[i+1]
        stop=GABLE-1.23
        marks=edges(stop,front,1.521,r,.441)
        for j,(p,q) in enumerate(zip(marks,marks[1:])):
            cut=sample(r,-.037,.53)
            # Recess at the back to clear the outer chevron bearings.
            if p<GABLE+.31:cut=max(.096,cut*.136)
            toe=inner_edge-sign*cut
            u,v=sorted((toe,outer))
            top=sample(r,.043,.22)
            fragment(inner,hue(r,"core",14),r,u,v,p+.008,q-.009,z0+.006,z1-.005,
                     sample(r,.53,1.207),3,(sign*top,-sample(r,.001,.093)))
            x=outer+.23*sign
            low,high=sorted((x,toe+.372*sign))
            rect(inner,"joint",low,p-.03,z0-.016,high,q-.247,z1-.068)
        # Stagger individual remnants of retaining stones.
        if 18<=i<25:
            n=sample(r,.31,1.357)
            x,y=sorted((joint-sign*n,outer-.83*sign))
            a=sample(r,GABLE+1.557,GABLE+3.295)
            fragment(inner,hue(r,"core",14),r,x,y,a-1.113,a+.267,z0-.012,z1-.021,
                     sample(r,.872,1.528),3,(.14*sign,-.08))
        if i>=28:
            # Horizontal beds behind the broken crown.
            a,b=sorted((CUT,outer))
            y=min(GABLE+.447,front-.194)
            if i==28 or i==29:y=GABLE-.212
            if i==30:y=GABLE+.081
            if sign>0 and i==31:y=GABLE+.05
            low_wall(inner,r,a,b,i,y,.56,("core1","core2","core3","core11","core7"),
                     1.299)
        if 20<=i<28:
            w=(1.287 if i<27 else .177)
            a,b=sorted((DOOR+w*sign,outer))
            low_wall(inner,r,a,b,i,GABLE-.576,.374,
                     ("core1","core3","core7","core2","core11"),1.713)
    finish(wall,"north-court-"+tag,root,display_layer=tag)
    finish(inner,"ancient-entry-return-"+tag,root,display_layer=tag)

def arch_face(s,r,sign,xz,lot,front,depth,damage=.051,n=6,skew=0.):
    outline=[(DOOR+sign*x,z) for x,z in xz]
    riven(s,lot,r,outline,front-depth,front,damage,n,None,skew,.56)

def great_bearings(root,sign):
    # Four giant gable blocks X,Y,W,Z. The front pair are each only
    # 33 inches thick. End cuts and joint angles vary by quadrant.
    east=sign>0
    r=[558+170*sign]
    s=skin()
    tag="front-east" if east else "back-west"
    side="east" if east else "west"
    x,y,t,q=(3.679,22.508,2.323,20.753) if east else (3.773,22.357,2.374,20.719)
    a,b,c,d=(3.174,20.023,2.029,18.283) if east else (3.289,19.943,2.103,18.235)
    arch_face(s,r,sign,[(.011,22.686),(t,q+.02),(x,y),(.014,APEX)],
              "gable0" if east else "gable1",GABLE,33*INCH,.098,9,-.018 if east else -.039)
    arch_face(s,r,sign,[(.012,19.962),(c,d),(a,b),(t-.034,q-.011),(.014,22.652)],
              "gable2" if east else "gable3",GABLE+.048,33*INCH,.083,9,.0075*sign)
    # Small remnants of mortar along the descending lower joint.
    for j in range(12):
        n=sample(r,.127,2.214)
        z=22.67-.822*n
        w=sample(r,.02,.247)
        arch_face(s,r,sign,[(n,z-.022),(n+w,z-.821*w-.039),
                  (n+w+.018,z-.806*w+.014),(n+.017,z+sample(r,.025,.102))],
                  pick(r,("crumb","trace","core7","dust")),GABLE+.082,.095,.023,5)
    # Missing cheek stones leave the sloping shoulders exposed.
    arch_face(s,r,sign,[(t+.026,q),(x+.01,y-.01),(4.815,21.493),
              (3.664,19.715)],"core4",GABLE+.052,.933,.133,6)
    arch_face(s,r,sign,[(x+.004,y+.011),(4.631,21.695),(4.714,23.993),
              (2.737,24.0)],"core1",GABLE-.137,1.13,.124,6)
    arch_face(s,r,sign,[(c+.034,d-.023),(a+.032,b),(4.878,18.738),
              (4.431,17.708),(2.396,17.599)],"core5",GABLE+.061,.86,.142)
    arch_face(s,r,sign,[(2.431,23.558),(2.856,23.178),(3.625,24.567),
              (3.831,25.52),(1.664,25.481)],"core3",GABLE+.58,1.165,.206,5,-.073)
    arch_face(s,r,sign,[(.126,25.54),(1.617,25.581),(2.395,23.576)],
              "core7",GABLE-.058,.931,.09,8)
    if not east:
        arch_face(s,r,sign,[(2.793,23.311),(3.771,23.382),(3.913,24.353),
                  (3.123,24.466)],"core7",GABLE+1.253,1.633,.157)
    else:
        arch_face(s,r,sign,[(2.171,23.851),(2.701,23.279),(3.317,24.244),
                  (2.423,24.935)],"core3",GABLE+.669,1.131,.163)
    # Incomplete earlier pairs on the two sides of the opening.
    arch_face(s,r,sign,[(1.998,18.164),(2.634,17.924),(3.447,19.254),
              (3.217,20.026),(2.471,19.147)],
              "core5" if east else "core8",GABLE+1.37,1.489,.168,6,-.117)
    if east:
        arch_face(s,r,sign,[(2.512,18.077),(3.689,17.843),(3.705,19.085),
                  (2.962,19.721)],"core8",GABLE+2.284,1.361,.187,6,-.134)
    finish(s,"gable-"+side,root,display_layer=tag,inches_thick=33,
           upper_length=hypot(x,APEX-y),base_angle=degrees(atan2(19.962-d,c)))

def jamb_stones(root,sign):
    r=[1104+89*sign]
    s=skin()
    tag="front-east" if sign>0 else "back-west"
    # Almost all the projecting entrance stones have been removed.
    # Inward offsets follow the plan on Maragioglio & Rinaldi, tav. 2.
    for i,(a,b,base,width,count) in enumerate((
        (90.21,93.36,2.206,4.998,5),(93.36,94.976,2.483,4.738,4),
        (94.976,96.579,2.089,4.611,4),(96.579,98.664,2.82,4.753,3),
        (98.664,100.686,3.063,4.582,2),(100.686,101.71,3.628,4.379,1))):
        for j in range(count):
            z=MEAN[16+j]
            top=MEAN[17+j]
            x=base+sample(r,-.142,.212)
            l,h=sorted((DOOR+sign*x,DOOR+sign*width))
            key=hue(r,"tura") if j<2 else hue(r,"core",14)
            fragment(s,key,r,l,h,a+.007,b-.009,z-.004,top-.006,
                     .387+.19*j,3,(.032*sign,-.071))
            left,right=sorted((DOOR+sign*(x+.227),DOOR+sign*width))
            rect(s,"crumb",left,a-.2,z-.064,right,b-.221,top-.223)
        if i<=3:
            l,h=sorted((DOOR+1.297*sign,DOOR+(base+.131)*sign))
            fragment(s,hue(r,"core",14),r,l,h,a,b,13.759,15.523,.447,3)
        if i>2:
            l,h=sorted((DOOR+sign*(1.736 if i!=5 else .706),DOOR+sign*(base+.21)))
            fragment(s,hue(r,"core",14),r,l,h,a,b,14.309,15.59,.381,3)
    p,q=sorted((DOOR+.536*sign,DOOR+2.091*sign))
    for j,(u,v) in enumerate(((94.614,95.89),(95.89,97.319),(97.319,98.659),(98.659,99.26))):
        h=down(v)+.112
        for t in range(2):
            z1=down(u)+.687*t
            z2=down(v)+.687*(t+1)
            key="tura3" if t else "tura6"
            if t and j>1:continue
            profile(s,key,[(u+.011,z1),(v-.005,down(v)+.687*t),
                   (v-.005,z2-.007),(u+.011,z1+.675)],p,q)
        # The remains of the V and U breastwork butt the entrance.
        if j<2:
            l,h=sorted((DOOR+1.182*sign,DOOR+2.206*sign))
            fragment(s,hue(r,"core",14),r,l,h,u+.01,v-.008,15.331,
                     16.714 if j==0 else 15.971,.534,3)
    finish(s,"mouth-jamb-"+tag,root,display_layer=tag)

def hood_infill(root,sign):
    r=[3814+51*sign]
    tag="front-east" if sign>0 else "back-west"
    s=skin()
    # Section through R, the horizontal block S above R, and the set-
    # back triangular area below the lowest pair. Keep a genuine opening
    # beneath the sloping lintel. North end joins the descending passage.
    left,right=sorted((CUT,DOOR+1.824*sign))
    u,v=92.459,95.481
    g=down(v)+1.334
    profile(s,"core1",[(u,down(u)+1.334),(v,g),(94.411,17.086),(94.13,17.364),(u,16.745)],
            left,right)
    profile(s,"core8",[(88.806,down(88.806)+1.334),(u-.006,down(u)+1.334),
            (u-.006,16.739),(94.116,17.357),(88.806,17.374)],left,right)
    # Facing clear of the lintel. S is a single slab, split only at
    # the display plane so that the interior profile can be read.
    u,v=sorted((CUT,DOOR+1.669*sign))
    profile(s,"tura2",[(90.352,17.383),(93.433,17.381),(LIP,18.229),
               (90.352,18.229)],u,v)
    rect(s,"core4",left,89.731,17.385,right,90.349,18.237)
    # Recess behind the arch. The nib visible in the central recess
    # sits on a stone face behind the gable surface.
    rect(s,"core4",left,89.716,18.232,right,90.112,20.472)
    arch_face(s,r,sign,[(.001,18.245),(1.762,18.245),(1.307,18.828),
              (.004,19.963)],"core5",90.451,.354,.037,7)
    arch_face(s,r,sign,[(.001,18.249),(1.559,18.251),(.914,18.882),
              (.392,18.879),(.251,18.548),(.009,18.479)],"core6",90.561,.199,.037,6)
    # Chipped arrises on both sides of S.
    arch_face(s,r,sign,[(1.431,17.385),(1.737,17.38),(1.623,18.204),
              (1.465,18.261)],"tura3",93.341,.89,.192,9,-.42)
    # Broken yellowish shoulder and nib below the centre joint.
    arch_face(s,r,sign,[(.002,18.524),(.187,18.574),(.218,19.071),
              (.003,19.187)],"ochre",90.683,.398,.074,8)
    arch_face(s,r,sign,[(.228,18.873),(.487,18.946),(.401,19.233),
              (.214,19.086)],"bed1",90.619,.314,.057,8)
    for j in range(9):
        x=sample(r,1.581,1.882)
        z=sample(r,15.23,17.16)
        y=95.451-(z-g)*.507
        a,b=sorted((DOOR+x*sign,DOOR+sign*(x+.195)))
        fragment(s,hue(r,"core",14),r,a,b,y-.637,y+.045,z,z+.212,.94,3,(-.026*sign,-.099))
    # Two exposed blocks just inside the edge of the ancient floor.
    p,q=sorted((CUT,DOOR+1.721*sign))
    stone_sheet(s,hue(r,"tura"),r,p,q,99.047,100.061,14.947,15.58,0,.023)
    stone_sheet(s,hue(r,"core",14),r,p,q,100.068,100.843,15.11,15.543,0,.031)
    finish(s,"lintel-rs-"+tag,root,display_layer=tag)

def cut_tag(sign):
    # Interior surfaces can be seen independently of the nearest wall
    # of masonry. Tags accumulate from child to parent in the viewer.
    return "east-section" if sign>0 else "west-section"

def split_limits(center,w,sign):
    if sign<0:return (center-w,center)
    return (center,center+w)

def sliced_block(s,key,r,x,u,y,v,z,t,b=.014):
    if u-x<.0003 or v-y<.0003 or t-z<.0003:return
    stone_sheet(s,key,r,x,u,y,v,z,t,sample(r,-.002,.002),b)

def small_fall(s,r,x,y,z,rad,key=None):
    # A loose angular flake, bevelled by loss from the top and sides.
    if key is None:key=hue(r,"core",14)
    f=sample(r,.31,.727)
    d=sample(r,.546,.961)
    ang=sample(r,0,pi)
    n=pick(r,(4,5,6,7))
    pts=[]
    for j in range(n):
        a=tau*(j+sample(r,-.202,.202))/n
        i=rad*sample(r,.797,1.15)
        p=i*cos(a)
        q=i*d*sin(a)
        pts.append((p*cos(ang)-q*sin(ang),p*sin(ang)+q*cos(ang)))
    rows=[]
    for h,scale in ((-.19,.86),(.18,1.),(1.,sample(r,.17,.78))):
        rows.append([(x+p*scale+q*h*.129,y+q*scale,
                      z+h*f*rad*sample(r,.621,1.07)) for p,q in pts])
    loft(s,key,rows,smooth=False,caps=True)

def sp_corridor(root,sign):
    # GPR cross-section (2025, fig. 10) in the frame at the Chevron,
    # width/length tied to the 2023 high-sensitivity muon traverse.
    # Wall joints, shallow debris and the roof stone divisions inferred.
    s=skin()
    r=[672+238*sign]
    a,b=NFC_END,NFC_FACE
    z=CORRIDOR
    top=z+1.546
    peak=z+2.39
    x=DOOR+.084
    side=x+1.01*sign
    lo,hi=sorted((side,side+.668*sign))
    i,j=split_limits(x,1.68,sign)
    marks=edges(a,b,1.677,r)
    for u,v in zip(marks,marks[1:]):
        sliced_block(s,hue(r,"core",14),r,i,j,u+.004,v-.003,z-.715,z,.022)
        for h in range(13):
            width=sample(r,.008,.064)
            small_fall(s,r,x+sample(r,.02,.972)*sign,sample(r,u,v),z-.002,width)
    for w in range(2):
        marks=edges(a,b,1.77,r)
        for u,v in zip(marks,marks[1:]):
            iz=mix(z,top,w/2)
            bz=mix(z,top,(w+1)/2)
            fragment(s,hue(r,"core",14),r,lo,hi,u+.002,v-.001,
                     iz-.011,bz+.007,.306,3)
            l,h=sorted((side+.098*sign,side+.71*sign))
            rect(s,"crumb",l,u-.013,iz-.042,h,v+.013,bz+.027)
    # Stone pitches meet over the long direction of the cavity.
    marks=(a,a+1.185,a+2.174,a+3.416,a+4.488,a+5.941,a+7.047,a+8.172,b)
    for k,(u,v) in enumerate(zip(marks,marks[1:])):
        # Sequence is CCW in XZ for the east half.
        poly=[(x,peak),(side,top),(hi if sign>0 else lo,top-.011),
              (side+.37*sign,top+.495),(x,peak+.801)]
        vertical(s,hue(r,"core",14),poly[::sign],u+.004,v-.004)
        vertical(s,"joint",[(xx,zz+.142) for xx,zz in poly[::sign]],u,v)
    # Both ends closed, no invented route to any other void.
    marks=(z,z+.84,top,peak+.23)
    for p,q in zip(marks,marks[1:]):
        sliced_block(s,hue(r,"core",14),r,i,j,a-.823,a,p-.006,q,.013)
    # Joint bed behind the narrow seam between the pairs.
    rect(s,"crumb",i,b-.005,z-.03,j,b+.033,peak+.156)
    for k in range(96):
        xx=x+sample(r,.071,.99)*sign
        yy=sample(r,a+.05,a+.761)
        small_fall(s,r,xx,yy,z-.001,sample(r,.017,.143))
    finish(s,"north-face-corridor-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           chamber_length=b-a,chamber_width=2.02,ridge=peak)

def vent_opening(pair,sign):
    # Centrelines at the chamber face, clear width, height at the wall.
    if pair=="king":
        if sign>0:return (KNE-2.548,KN,KC[1]-.22,.2286,.22)
        return (KNE-2.536,KS,KC[1]-.223,.216,.223)
    if sign>0:return ((QE+QW)/2-.009,QN,QUEEN+1.492,.205,.217)
    return ((QE+QW)/2+.012,QS,QUEEN+1.484,.206,.223)

def vent_end(sign):
    k=0 if sign>0 else 2
    x=2.406 if k==0 else 5.33
    y=hollow(k,101,x*sign)
    return (x,sign*y,MEAN[101]-(.096 if k==0 else .221))

def vent_points(pair,sign):
    x,y,z,w,h=vent_opening(pair,sign)
    p=[(x,y,z)]
    if pair=="king":
        if sign>0:
            px,py,pz=vent_end(sign)
            # Offset to the west towards the back of the gallery.
            p.extend([(x,y+2.63,z),(x-.112,-4.826,z+.558),
                      (3.595,-1.174,z+2.685),(2.34,2.024,z+4.849),
                      (2.207,6.522,z+7.486),
                      (px-.044,py-8.038,pz-4.796),(px-.019,py-3.931,pz-2.431),
                      (px,py,pz)])
        else:
            px,py,pz=vent_end(sign)
            p.extend([(x,y-1.72,z),(x+.011,y-4.65,z+2.128),
                      (x+.14,y-11.362,z+8.257),(px-.148,py+15.173,pz-15.271),
                      (px-.069,py+4.641,pz-4.697),(px,py,pz)])
    elif sign>0:
        p.extend([(x,y+76*INCH,z),(x-.011,5.639,z+.865),
                  (x-.117,17.025,z+10.073),(x-.582,18.421,z+11.238),
                  (x-2.248,20.862,z+13.373),(x-2.591,23.542,z+15.721),
                  (x-2.596,51.277,z+38.662)])
    else:
        level=80*INCH
        p.append((x,y-level,z))
        a=radians(38+28/60)
        p.append((x,y-level-1.153*cos(a),z+1.153*sin(a)))
        remain=SOUTH_SEAL-level-1.153
        k=radians(39+17/60)
        p.append((x,p[-1][1]-remain*cos(k),p[-1][2]+remain*sin(k)))
    return p

def duct_piece(s,key,p,q,x0,x1,h0,h1):
    # Joints are cut in vertical planes. Height above a sloping floor
    # is increased to give the specified dimension normal to the run.
    x,y,z=p
    a,b,c=q
    j=hypot(b-y,c-z)/abs(b-y)
    if b<y:
        x,y,z,a,b,c=a,b,c,x,y,z
    rows=[]
    for t in (h0,h1):
        rows.append([(x+x0,y,z+j*t),(x+x1,y,z+j*t),
                     (a+x1,b,c+j*t),(a+x0,b,c+j*t)])
    loft(s,key,rows,smooth=False,caps=True)

def shaft_lining(root,pair,sign):
    r=[4467+sign*717+int(pair=="king")*9101]
    path=vent_points(pair,sign)
    north=sign>0
    key=pair+("-north" if north else "-south")
    x,y,z,width,height=vent_opening(pair,sign)
    w=.5*width
    normal=.221 if pair=="king" else .212
    s=skin()
    cover=skin()
    length=0.
    for i,(p,q) in enumerate(zip(path,path[1:])):
        d=(Vector(q)-Vector(p)).length
        length+=d
        h=height if not i else normal
        marks=edges(0,d,1.471 if i else .94,r,.302)
        for j,(lo,hi) in enumerate(zip(marks,marks[1:])):
            a=[mix(u,v,lo/d) for u,v in zip(p,q)]
            b=[mix(u,v,hi/d) for u,v in zip(p,q)]
            # The upper mouths are cut in the first granite bed.
            granite=pair=="king" and not i and j==0
            mat1=hue(r,"aswan") if granite else hue(r,"tura")
            mat2=hue(r,"aswan") if granite else hue(r,"tura")
            dep=sample(r,.153,.222)
            ext=w+sample(r,.109,.193)
            if i==0:
                # The first stones already form the four internal faces
                # of the shaft as it passes through the chamber wall.
                # Continue the lining only beyond the rear of the block.
                start=.9 if pair=="king" else .763
                if hi<=start:continue
                if lo<start:
                    a[1]=p[1]+sign*start
                    if pair=="queen":
                        mat1="salt5"
                        mat2="salt2"
                ext=w+.123
                dep=.108
            duct_piece(s,mat1,a,b,-ext,ext,-dep,0)
            duct_piece(s,mat2,a,b,-ext,-w,.0001,h)
            duct_piece(cover,mat2,a,b,w,ext,.0001,h)
            duct_piece(cover,mat2,a,b,-ext,ext,h,h+dep)
            if lo:
                edge=[mix(u,v,.005/d) for u,v in zip(a,q)]
                duct_piece(s,"joint",a,edge,-w,w,.00005,.00083)
                duct_piece(cover,"joint",a,edge,-w,w,h-.00083,h+.002)
    if pair=="queen" and sign<0 and abs(length-SOUTH_SEAL)>.001:
        raise RuntimeError("Southern blocking stone station")
    finish(s,key+"-duct",root,display_layer="west-section",
           width=width,opening_height=height,run=length)
    finish(cover,key+"-cover",root,display_layer="east-section")

def end_plate(root,sign):
    # North and south stoppers. South plate thickness and position
    # from the Djedi survey. Paired copper details are interpretive.
    x,y,z=vent_points("queen",sign)[-1]
    s=skin()
    x0,y0,z0=0.,0.,.113
    d=.06 if sign<0 else .081
    if sign<0:
        # A true bore (not a disc decal) surrounded by the blocking plate.
        c=.116
        def square(a,t):
            f=.121/max(abs(cos(a)),abs(sin(a)))
            return (f*cos(a),t,c+f*sin(a))
        def bore(a,t):
            return (.009*cos(a),t,c+.009*sin(a))
        n=64
        for i in range(n):
            a=tau*i/n
            b=tau*(i+1)/n
            pa,pb,pc,pd=square(a,0),square(b,0),square(b,d),square(a,d)
            e,f,g,j=bore(a,0),bore(b,0),bore(b,d),bore(a,d)
            quad(s,"tura5",[pa,pb,f,e])
            quad(s,"tura1",[pd,j,g,pc])
            quad(s,"tura3",[pa,pd,pc,pb])
            quad(s,"crumb",[e,f,g,j])
        rect(s,"tura0",-.122,-.001,c+.121,.122,d,.298,.002)
        # A short void that ends at a second obstruction.
        for q in (-1,1):
            rect(s,"tura6",q*.139-.032,d,-.021,q*.139+.032,.259,.31,.002)
        rect(s,"tura3",-.157,d,-.056,.154,.298,.002,.006)
        rect(s,"tura2",-.163,d,.272,.164,.332,.366,.005)
        rect(s,"tura3",-.155,.269,-.04,.155,.371,.328,.006)
    else:
        rect(s,"tura5",-.123,0,-.016,.123,d,.297,.003)
    for j in (-1,1):
        xx=.053*j
        h=.176
        path=[(xx,d+.003,h+.029),(xx,-.014,h+.029),(xx,-.022,h+.016),
              (xx,-.021,h-.019),(xx+.002,-.011,h-.023),(xx+.002,d+.004,h-.023)]
        if j<0 and sign<0:path=path[:3]+[(xx+.016,-.024,h-.006)]
        tube(s,"copper",path,.00315,10)
        if sign<0:
            pipe(s,"copper",[(xx,d-.004,h+.029),(xx,d+.016,h+.029),
                 (xx,d+.033,h+.013),(xx,d+.032,h-.008),(xx,d+.011,h-.024),
                 (xx,d-.002,h-.023)],.00335,10)
    s["v"]=[(x+a,y+sign*b,z+c) for a,b,c in s["v"]]
    if sign<0:s["f"]=[face0[::-1] for face0 in s["f"]]
    finish(s,"blocking-stone-"+("north" if sign>0 else "south"),root,
           display_layer="west-section",plate_thickness=d)

def outside_duct(root,sign):
    k=0 if sign>0 else 2
    x,y,z=vent_end(sign)
    x,y=x*sign,y*sign
    r=[53116+709*sign]
    joint=CUT*sign
    for left,right in ((-12.,joint),(joint,12.)):
        tag=camera_side(k,(left+right)*.5)
        s=skin()
        for i in range(96,105):
            if left<x<right and 98<=i<=101:
                half=.643 if k==0 else .502
                backing(s,r,k,left,x-half,i,1.236,.013,.013,.918,2)
                backing(s,r,k,x+half,right,i,1.367,.009,.054,1.018,2)
                y0=hollow(k,i,x)
                # Cut the front bed around the rising trough to avoid
                # burying it behind one of the thick backing blocks.
                d=(.616 if sign>0 else 1.012)
                level=MEAN[i]
                top=MEAN[i+1]
                a=y0-2.67
                b=y0-.048
                c=max(a,min(b-.008,y+(top-z+.136)/d))
                if i<100:
                    knuckle(s,hue(r,"core",14),r,x-half+.006,x+half-.004,b,
                            level+.008,top-.008,b-c,.61,2)
                    poly=[(a,level-.028),(c,level-.028),(c,top-.011)]
                    if z+(a-y)*d-.14>level:
                        poly.append((a,z+(a-y)*d-.14))
                    else:
                        poly[0]=(y+(level-z+.118)/d,level-.028)
                    if poly[0][0]<c:profile(s,"core4",poly,x-half,x+half)
                if i==100:
                    profile(s,"core3",[(y-1.256,level-.125),(b,level-.125),
                        (b,top-.031),(y+.038,z-.015)],x-half,x+half)
                    # Bed has a chip extending to the hewn aperture.
                    for side1 in (-1,1):
                        l,h=sorted((x+side1*(.172 if k==0 else .115),x+side1*half))
                        knuckle(s,hue(r,"core",14),r,l+.005,h-.006,y+.076,
                                level-.114,top-.011,1.854,.59,3)
                if i==101:
                    w=.324 if k==0 else .143
                    for p,q in ((x-half,x-w),(x+w,x+half)):
                        knuckle(s,hue(r,"core",14),r,p+.006,q-.006,b-.036,
                                level+.005,top,2.228,.718,3)
                    a,b=(z+.396,y-.417) if k==0 else (z+.289,y-.168)
                    knuckle(s,hue(r,"core",14),r,x-w,x+w,b,
                            max(level+.006,a),top-.005,1.728,.81,3)
                if i>=99:
                    # Flat overburden tucked behind the opening.
                    m=min(y-.67,y+(top-.78-z)/d)
                    if m>y-2.91:
                        profile(s,"joint",[(y-2.92,z+.48-2.92*d),
                           (m,z+.48+(m-y)*d),(m,top-.04),(y-2.92,top-.04)],x-half,x+half)
            else:
                backing(s,r,k,left,right,i,1.348,.011,sample(r,.008,.166),1.,1)
        finish(s,"outlet-"+"NESW"[k]+"-"+tag,root,origin,-pi*k/2,display_layer=tag)

def hewn(s,key,r,corners,thick,wear=.01,spacing=.19,natural=False,layers=0):
    # Front ordered CCW. Bilinear patch with salt loss and local spalls,
    # backed by an inset solid. A vertical bed can also follow a slope.
    a,b,c,d=[Vector(v) for v in corners]
    n=(b-a).cross(d-a)
    if n.length<.0000001:return
    n.normalize()
    w=((a-b).length+(d-c).length)*.5
    h=((a-d).length+(b-c).length)*.5
    sx=max(2,min(86,round(w/spacing)))
    sy=max(2,min(86,round(h/spacing)))
    x0=sample(r,0,tau)
    x1=sample(r,0,tau)
    x2=sample(r,0,tau)
    i0=len(s["v"])
    loss=sample(r,.436,.977)
    smooth=not natural or sample(r)<.4
    for j in range(sy+1):
        for i in range(sx+1):
            u=i/sx
            v=j/sy
            if 0<i<sx:u+=sample(r,-.216,.216)/sx
            if 0<j<sy:v+=sample(r,-.216,.216)/sy
            p=a.lerp(b,u).lerp(d.lerp(c,u),v)
            x=w*u
            y=h*v
            t=sin(x*8.34+y*2.13+x0)
            band=sin(y*11.03+x1+.35*t)
            pit=sqrt((u-.36-.24*cos(x2))**2+(v-.5-.29*sin(x1))**2)
            bump=sample(r,-.267,.268)+.354*t*band-.516*sample(r)**7
            bump+=.33*sin(y*4.51+x*3.73+x2)-loss*exp(-31*pit*pit)
            if natural:
                bump+=.43*sin(x*3.23+y*.75+x1)+.481*band
            elif j==0 or j==sy or i==0 or i==sx:
                bump-=.607+.772*sample(r)**4
            if layers:
                bump+=.135*sin(23*y+2.27*x+x1)+.379*sin(6*y+.76*x)
            p+=n*max(-thick*.44,wear*bump)
            k=len(s["v"])
            s["v"].append(tuple(p))
            if i and j:
                q=k-sx-2
                if (i+j)%3==0:
                    face(s,key,[q,q+1,k-1],smooth)
                    face(s,key,[k,k-1,q+1],smooth)
                else:
                    face(s,key,[q,q+1,k],smooth)
                    face(s,key,[q,k,k-1],smooth)
    # A separate backing face and returns, without fan triangulating
    # a long, uneven perimeter in the renderer.
    m=sx+1
    run=[(0,1,sx),(sx,m,sy),(sy*m+sx,-1,sx),(sy*m,-m,sy)]
    base=len(s["v"])
    s["v"].extend(tuple(p-n*thick) for p in (a,b,c,d))
    face(s,key,[base+3,base+2,base+1,base])
    for edge,(j,step,num) in enumerate(run):
        u=base+edge
        v=base+(edge+1)%4
        for i in range(num):
            t=i0+j+i*step
            # build a strip, inserting backing points on each straight edge
            e=v if i==num-1 else len(s["v"])
            if i!=num-1:
                s["v"].append(tuple(Vector(s["v"][base+edge]).lerp(
                        Vector(s["v"][v]),(i+1)/num)))
            face(s,key,[t,u,e,t+step])
            u=e

def wedge(s,key,x0,x1,y0,y1,z0,z1,t0,t1):
    profile(s,key,[(y0,z0),(y1,z1),(y1,t1),(y0,t0)],x0,x1)

def upright(s,key,r,sign,x0,x1,y0,y1,z0,z1,t0,t1,
            depth=.38,wear=.016,spacing=.173,natural=False):
    # sign is the side of the interior, negative to the west.
    p=[(x0,y0,z0),(x1,y1,z1),(x1,y1,t1),(x0,y0,t0)]
    hewn(s,key,r,p[::-sign],depth,wear,spacing,natural,1)

def flag_course(s,key,r,u0,u1,v0,v1,a,b,z0,z1,roof=False,depth=.25,
                wear=.009,spacing=.17,raw=False):
    pts=[(u0,a,z0),(v0,a,z0),(v1,b,z1),(u1,b,z1)]
    hewn(s,key,r,pts[::-1] if roof else pts,depth,wear,spacing,raw)

def backed_face(s,key,r,direction,x0,x1,y,z0,z1,d=.28,wear=.015,spacing=.137,natural=False):
    p=[(x1,y,z0),(x0,y,z0),(x0,y,z1),(x1,y,z1)]
    hewn(s,key,r,p[::direction],d,wear,spacing,natural,1)

def wall_stations(r,ascending,part):
    # Principal joint stations in inches along the slope (Petrie,
    # sections 35 and 38). Supplement missing faces with smaller pieces.
    if ascending:
        if part==0:
            runs=(59.8,74.2,169.1,252.7,298.2,374.9,431.,496.6,552.3,604.4,
                  716.3,749,799.1,854.2,922.4,955,1008,1080.3,1130.,1161.5,
                  1202.4,1255.4,1337.9,1368.6,1427.1,1488.7,1546.8)
        elif part==1:
            runs=(0,74.2,137.2,210.4,298.2,333.6,374.9,496.6,552.3,593.3,637.9,690.3,
                  716.1,748.9,812.1,848.1,922.2,955.3,1006.9,1044.9,1095,1129.9,
                  1161.5,1214.2,1273.2,1337.9,1377.7,1515.5,1546.8)
        else:
            runs=(0,63.,122.,204.,250.,298.2,333.6,374.9,450.7,496.6,552.3,
                  606.7,663.1,716.1,799.1,848.1,922.2,955.3,1006.9,1044.9,1095,
                  1161.5,1214.2,1273.2,1337.9,1377.7,1462.7,1515.5,1546.8)
        return [mix(N_JOIN,GALLERY,t/1546.8) for t in runs]
    if part==0:
        runs=(124.2,178.75,226.46,285.29,340.56,406.04,465.46,531.67,
              584.15,700.28,736.28,776.39,827.16,878.58,915.09,963.61,
              1003.69,1028.59,1063.82,1110.64,1127.71,1174.22,1232.1,
              1318.5,1347.5,1555,1595)
    elif part==1:
        runs=(178.75,276.63,331.79,414.21,474.02,481.59,516.26,551.66,
              606.87,651.91,686.98,763.7,806.14,865.32,891.79,926.69,967.14,
              996.27,1056.78,1106.13,1136.06,1177.14,1232.1,1318.5,
              1340.1,1569,1595,1629,3086,3116)
    else:
        runs=(284.,348.1,414.21,474.02,551.66,606.87,686.98,763.7,806.14,
              865.32,926.69,996.27,1056.78,1110.9,1177.7,1232.1,1318.5,
              1350.7,1569,1595,1629)
    return [N_START-t*INCH*.89462 for t in runs]

def through_line(r,ascending,part,lo,hi,sign):
    raw=wall_stations(r,ascending,part)
    pts=[lo,hi]
    for y in raw:
        if lo+.068<y<hi-.068: pts.append(y)
    if not ascending:
        pts.extend(t for t in (N_JOIN,UP_START,UNDER,WELL_OPEN-.392,
                   WELL_OPEN+.392,75.886,33.82) if lo+.073<t<hi-.073)
    elif sign<0:
        pts.extend(t for t in (BYPASS,UP_START) if lo+.096<t<hi-.079)
    pts.sort()
    basis=[lo]
    for y in pts[1:]:
        a=basis[-1]
        if y-a<.052 and y!=hi:continue
        if y-a>3.9:
            basis.extend(edges(a,y,2.862,r,.39)[1:-1])
        basis.append(y)
    return basis

def slope_body(root,ascending,lo,hi,sign,suffix):
    # Section surfaces meet on the true axis, which is not perfectly
    # parallel to the monument. The western face contains two openings.
    s=skin()
    r=[4471+int(hi)*376+sign*665]
    raw=hi<=UNDER and not ascending
    h=RISE_H if ascending else DESC_H
    w=PASSAGE/2
    for part in range(3):
        stations=through_line(r,ascending,part,lo,hi,sign)
        for a,b in zip(stations,stations[1:]):
            y=.5*(a+b)
            if not ascending:
                if part==1 and y>94.614:continue
                if part==2 and y>88.806:continue
                if part==2 and UP_START<y<N_JOIN:continue
                if part==1 and sign<0 and abs(y-WELL_OPEN)<.392:continue
                if part==1 and sign<0 and 75.886<y<N_JOIN:continue
            elif (part==0 and y>UP_START) or (part==1 and sign<0 and y>BYPASS):
                continue
            x=rising_axis(a) if ascending else lower_axis(a)
            u=rising_axis(b) if ascending else lower_axis(b)
            za=up(a) if ascending else down(a)
            zb=up(b) if ascending else down(b)
            natural=raw and y<64.796
            key=hue(r,"bed" if natural else "tura")
            if raw and 64.796<y<66.53:key=pick(r,("tura3","tura1","tura7"))
            spacer=.0007 if natural else .0021
            d=sample(r,.031,.085) if natural else sample(r,.0055,.0184)
            if part==0:
                if not ascending and y>94.656:
                    key=hue(r,"tura")
                    d=.013
                if not ascending and 75.76<y<77.33:d=.022
            if part==1:
                # Walls are continuous from the floor to the soffit.
                x0=x+sign*w
                x1=u+sign*w
                upright(s,key,r,sign,x0,x1,a+spacer,b-spacer,za-.015,zb-.015,
                        za+h+.018,zb+h+.018,.386,d,.143,natural)
                c,v=sorted((x+sign*(w+.162),x+sign*(w+.391)))
                # Rock continues past the chipped visible edge. The
                # bearing below the flags and above the cap overlaps
                # the backing, leaving the shaft and turn unobstructed.
                toe=.209 if natural or ascending else .033
                top=.201 if natural or ascending else .019
                wedge(s,"joint" if not raw else "deep",c,v,a-.013,b+.013,za-toe,
                      zb-toe,za+h+top,zb+h+top)
                # The shoulder of a girdle block is broader and reads
                # as a collar around the ascending section.
                if ascending and any(abs(y-k)<.61 for k in (68.71,64.,59.33,54.58,49.85)):
                    p,t=sorted((x+sign*.901,x+sign*1.203))
                    wedge(s,hue(r,"tura"),p,t,a+.005,b-.003,za-.298,zb-.298,
                          za+h+.313,zb+h+.313)
                continue
            roof=part==2
            if roof:
                za+=h
                zb+=h
            spread=w+(.047 if not natural else .076)
            c,e=split_limits(x,spread,sign)
            f,g=split_limits(u,spread,sign)
            flag_course(s,key,r,c,f,e,g,a+spacer,b-spacer,za,zb,roof,.252,
                        .63*d,.153,natural)
            m,n=(.122,.226) if roof else (-.233,-.143)
            if natural or ascending:
                c,e=sorted((x-sign*.006,x+sign*(w+.248)))
            wedge(s,"joint" if not raw else "deep",c,e,a-.021,b+.015,za+m,zb+m,
                  za+n,zb+n)
    if ascending and sign>0:
        # Heel of the cap where both inclined roofs meet. This only
        # closes the eastern reveal. The western bypass stays open.
        rect(s,"joint",7.93,75.371,5.571,8.148,76.549,6.816)
    if not ascending and not raw:
        # Narrow return between the last surveyed joint and the
        # surviving jamb. Keep its west and east halves independent.
        a,b=94.263,94.719
        c,e=sorted((DOOR+sign*(w+.012),DOOR+sign*(w+.281)))
        wedge(s,"tura4",c,e,a,b,down(a)-.118,down(b)-.118,
              down(a)+h+.066,down(b)+h+.066)
    tag=cut_tag(sign)
    label=("ascending-" if ascending else "descending-")+suffix+"-"+tag
    finish(s,label,root,display_layer=tag,passage_width=PASSAGE,
           passage_height=h,from_north=hi,to_north=lo)

def board_x(route,y,offset):
    if route=="rise":return rising_axis(y)
    if route=="descent":return lower_axis(y)
    if route=="rock":return lower_width(y)
    return axis(y)+offset

def board_z(route,y):
    if route=="rise":return up(y)
    if route=="descent":return down(y)
    if route=="rock":return lower_floor(y)
    if route=="bench":return over_bench(y)
    return aisle(y)

def plank_run(s,r,route,a,b,w,centres=.346,battens=True,offset=0.):
    # Three narrow longitudinal boards, individually joined battens
    # and countersunk fasteners. board_z gives the underlying sloping stone.
    d=hypot(b-a,board_z(route,b)-board_z(route,a))
    tilt=atan2(board_z(route,b)-board_z(route,a),b-a)
    pieces=3 if w>.561 else 2
    for i in range(pieces):
        off=(i-(pieces-1)*.5)*w/pieces
        marks=edges(a,b,1.975,r,.298)
        for u,v in zip(marks,marks[1:]):
            k=pick(r,("walk","oak","walk","beech"))
            beam(s,k,(board_x(route,u,offset)+off,u+.002,board_z(route,u)+.031),
                 (board_x(route,v,offset)+off,v-.002,board_z(route,v)+.031),w/pieces-.003,.045)
    if not battens:return
    count=max(2,round(d/centres))
    for j in range(count):
        y=mix(a,b,(j+.5)/count)
        x=board_x(route,y,offset)
        z=board_z(route,y)+.079
        width=w+.012 if j%9 else min(.998,w+.196)
        if w>.76:width=w-.018
        box(s,pick(r,("beech","oak","walk")),(x,y,z),
            (width,.064,.049),bevel=.006,tilt=tilt)
        for t in (-1,1):
            p=x+t*w*.343
            rod(s,"shoes",(p,y-.017*sin(tilt),z+.017*cos(tilt)),
                (p,y-.026*sin(tilt),z+.026*cos(tilt)),.005,7)

def passage_trim(s,r,a,b,ascending=False):
    route="rise" if ascending else "descent"
    offset=0.
    wide=.566 if ascending else .408
    plank_run(s,r,route,a,b,wide,.357 if ascending else .368)
    post=.474 if not ascending else .371
    for sign in (-1,1):
        level=.824 if ascending else .921
        rad=.032 if ascending else .012
        name="rail" if ascending else "aged"
        marks=edges(a,b,1.591 if ascending else 2.697,r,.148)
        for j,(u,v) in enumerate(zip(marks,marks[1:])):
            x=board_x(route,u,offset)+sign*post
            y=board_x(route,v,offset)+sign*post
            z=board_z(route,u)+level
            t=board_z(route,v)+level
            rod(s,name,(x,u,z),(y,v,t),rad,16)
            if ascending:
                # Brackets rise from the painted wall buttons.
                rod(s,"shoes",(x-.006*sign,u,z+.023),(y-.006*sign,v,t+.023),.012,10)
                wall=board_x(route,u,offset)+sign*.533
                pipe(s,"ivory",[(wall,u,z-.121),(x,u,z-.121),(x,u,z-.017)],.012,10)
                rod(s,"white",(wall,u,z-.121),(wall-.029*sign,u,z-.121),.046,14)
                rod(s,"iron",(x-.024,u,z-.023),(x+.024,u,z-.023),.011,8)
            else:
                rod(s,"white",(x,u,z),(x+sign*.085,u,z),.016,11)
                rod(s,"brass-trim",(x,u-.016,z),(x,u+.014,z),rad+.005,16)
        # Cable in a metal sleeve near the wall.
        p=.488*sign
        rod(s,"ivory" if ascending else "cable",(board_x(route,a,offset)+p,a,board_z(route,a)+.125),
            (board_x(route,b,offset)+p,b,board_z(route,b)+.125),.012,9)
    n=max(1,round((b-a)/4.33))
    for j in range(n):
        y=mix(a,b,(j+.574)/n)
        sign=-1 if j%2 and abs(y-WELL_OPEN)>.72 else 1
        x=board_x(route,y,offset)+sign*.442
        z=board_z(route,y)+.188
        box(s,"iron",(x,y,z),(.081,.143,.105),bevel=.016)
        box(s,"fixture",(x-.043*sign,y,z+.003),(.009,.119,.068),bevel=.003)
        for side1 in (-1,1):
            box(s,"shoes",(x-.048*sign,y+.043*side1,z+.003),(.004,.008,.068))

def feldspar(n):
    # Fine Aswan pink granite, with coarse salmon feldspar, clusters
    # of dark mica and irregular, pale quartz inclusions. No photo bake.
    r=[438071]
    band=crystal(r,n,11,16)
    fine=crystal(r,n,213,232)
    kfeld=crystal(r,n,67,81)
    grey=crystal(r,n,114,151)
    noise=crystal(r,n,n,n)
    macro=crystal(r,n,4,4)
    pigment=[]
    relief=[]
    for i in range(n*n):
        u=grey[i]
        v=fine[i]
        f=kfeld[i]
        m=noise[i]
        h=band[i]
        quartz=limit((f-.483*u-.121*v-.111*h+.086*m-.65)*4.18)
        mica=limit((u-.31*v-.33*h+.139*m-.51)*3.517)
        albite=limit((v+.52*h+.288*m+.292*f-.883)*5.762)
        light=.846+.074*f+.017*u+.048*v+.076*m+.047*macro[i]
        light*=1-.677*mica
        col=(light+.046*f,light-.086*f-.012,light-.085*f-.015)
        for j,c in enumerate(col):
            color=mix(limit(c,.052,.904),.975+.013*m,(.82-.063*j)*quartz)
            pigment.append(mix(color,.977+.02*m,.844*albite))
        pigment.append(1.)
        relief.append(.08*u+.137*v+.067*h+.051*f+.124*m+.04*quartz-.23*mica)
    normals=[]
    for i in range(n*n):
        row=i//n*n
        u=relief[row+(i-1)%n]-relief[row+(i+1)%n]
        v=relief[i-n]-relief[(i+n)%(n*n)]
        g=.5/sqrt(1+u*u+v*v)
        normals.extend((.5+u*g,.5+v*g,.5+g,1.))
    return pigment,normals

def passage_rings(r,path,spacing=.174,coarse=1.):
    # Survey knots in x,y, floor elevation, full width and height.
    # Flatten the bottom of the excavation, chamfer the shoulders
    # irregularly, and sweep through the bend without a change of axis.
    stations=[]
    t=0.
    for a,b in zip(path,path[1:]):
        d=(Vector(a[:3])-Vector(b[:3])).length
        count=max(1,round(d/spacing))
        for i in range(count):
            q=0 if not i else (i+sample(r,-.128,.128))/count
            stations.append((t+d*q,)+tuple(mix(u,v,q) for u,v in zip(a,b)))
        t+=d
    stations.append((t,)+tuple(path[-1]))
    keys=((-1.,.17),(-.859,.018),(-.337,.006),(.369,.006),(.874,.03),
          (1.,.169),(.981,.576),(.936,.807),(.751,.944),(.291,1.),
          (-.269,1.),(-.697,.959),(-.947,.846),(-.985,.749),(-1.,.537),(-.976,.341))
    rings=[]
    for j,(t,x,y,z,w,h) in enumerate(stations):
        a=stations[max(0,j-3)]
        b=stations[min(len(stations)-1,j+3)]
        u=Vector((a[2]-b[2],b[1]-a[1],0)).normalized()
        inward=[]
        outward=[]
        for k,((p,q),(m,n)) in enumerate(zip(keys,keys[1:]+keys[:1])):
            for l in range(3):
                f=(l+sample(r,-.138,.138))/3 if l else 0.
                s=mix(p,m,f)
                v=mix(q,n,f)
                part=cos(k*3.281+f*3.013+sin(t*3.23))
                lip=cos(2.17*k+2.1*f+t*.667)
                size=coarse*(.04*sin(2.314*t+3*q)+.034*lip+.02*part)
                if k in (1,2,3):size*=.12
                w0=.5*w+size+sample(r,-.024,.023)*coarse
                tangent=sample(r,-.028,.027)*coarse if j and j<len(stations)-1 else 0.
                move=(sample(r,-.022,.029)*coarse+size)*(.18 if v<.127 else 1.)
                if v>.934:move+=.042*sin(4.41*t+.35*s)*coarse
                a0=x+s*w0*u.x-tangent*u.y
                b0=y+s*w0*u.y+tangent*u.x
                c0=z+h*v+move
                inward.append((a0,b0,c0))
                outward.append((a0+s*.193*u.x,b0+s*.193*u.y,c0+(v-.5)*.4))
        rings.append((inward,outward))
    return rings

def tube_sector(s,key,a,b,l,h,begin,finish_piece):
    n=len(a[0])
    i=len(s["v"])
    for row in (a[0],b[0],b[1],a[1]):
        s["v"].extend(row[p%n] for p in range(l,h+1))
    m=h-l+1
    for k in range(m-1):
        j=i+k
        # Reverse the near wall normal on the inside, and keep the
        # backing face outward. All section edges have a real return.
        face(s,key,[j,j+m,j+m+1,j+1],True)
        face(s,key,[j+2*m,j+3*m,j+3*m+1,j+2*m+1])
        if begin:face(s,key,[j,j+1,j+3*m+1,j+3*m])
        if finish_piece:face(s,key,[j+m,j+2*m,j+2*m+1,j+m+1])
    for p,sg in ((i,1),(i+m-1,-1)):
        face(s,key,[p,p+3*m,p+2*m,p+m][::sg])

def rough_passage(root,path,name,r,spacing=.151,weather=1.,bed=False,end=False):
    rings=passage_rings(r,path,spacing,weather)
    for l,h,suffix in ((39,66,"path"),(18,39,"crown")):
        s=skin()
        for j,(a,b) in enumerate(zip(rings,rings[1:])):
            if not j or sample(r)<.069:
                key=hue(r,"bed") if bed else hue(r,"core",14)
                if not bed and l==39:key=pick(r,("bed1","bed2","bed4","bed5","bed7"))
            tube_sector(s,key,a,b,l,h,j==0,j==len(rings)-2)
        if end and l==39:solid(s,"bed1",rings[-1][0][::-1])
        finish(s,name+"-"+suffix,root,display_layer="tunnel-"+suffix)

def bypass_floor(y):
    return 5.872 if y>74.957 else mix(7.623,5.872,limit((y-70.847)/4.11))

def bypass_shell(root,sign):
    s=skin()
    r=[54311+411*sign]
    west=sign<0
    span=[69.534,70.881,71.756,72.974,74.185,75.436,76.125,77.581,77.978]
    # Rock at the turn. The top of the inclined casing is removed
    # on one side of all three plug blocks, allowing a side view.
    for j,(a,b) in enumerate(zip(span,span[1:])):
        z=bypass_floor(a)
        h=bypass_floor(b)
        if west:
            if j==6:continue
            u=4.881+sample(r,-.186,.132)
            v=4.822+sample(r,-.134,.093)
            upright(s,hue(r,"bed"),r,-1,u,v,a-.022,b+.046,z-.397,h-.372,
                    z+2.481,h+2.537,.641,.179,.135,True)
            upright(s,"deep",r,-1,4.537,4.491,a-.052,b+.071,z-.536,h-.534,
                    z+2.269,h+2.229,.35,.039,.273,True)
        else:
            if j==0:continue
            if j>=5:
                if j==6:
                    # The side of a protected pit above the descent.
                    upright(s,"core4",r,1,6.728,6.77,a-.103,b+.031,
                            6.723,6.441,z+2.717,h+2.312,.431,.161,.133,True)
                    continue
                upright(s,"core1",r,1,6.784,6.76,a-.016,b+.018,z-.11,h-.143,
                        z+2.437,h+2.522,.341,.137,.124,True)
                continue
            w=6.798
            bottom0=up(a)
            bottom1=up(b)
            if j<5:
                upright(s,hue(r,"core",14),r,1,w,w+.037,a-.019,b+.031,
                        bottom0+1.252,bottom1+1.223,z+2.654,h+2.56,.418,.127,.131,True)
                if a<72.9:
                    upright(s,"bed3",r,1,6.762,6.754,a,b,z-.556,h-.525,
                            bottom0+.077,bottom1+.107,.341,.158,.141,True)
    if west:
        backed_face(s,"core8",r,1,4.337,6.923,69.522,7.279,10.075,.648,.131,.122,True)
        backed_face(s,"core0",r,-1,4.452,7.151,77.964,5.067,8.31,.673,.119,.136,True)
    finish(s,"mamun-cavity-"+("outer" if west else "inner"),root,
           display_layer="tunnel-side" if west else "tunnel-invert")

def fault_gap(root):
    r=[6522]
    s=skin()
    # The two breaches communicate vertically beside the plugs.
    # The landing and vertical rail sit over the western side, leaving
    # the short drop through to the descending passage free of infill.
    flag_course(s,"bed1",r,4.606,4.589,5.966,5.949,74.714,78.126,5.867,5.863,False,.481,.029,.121)
    for a,b in ((74.727,75.6),(76.961,78.043)):
        flag_course(s,"bed3",r,5.823,5.808,6.876,6.827,a,b,5.866,5.873,
                    False,.509,.03,.147)
        backed_face(s,"bed7",r,1 if a<75 else -1,5.692,6.896,b if a<75 else a,3.942,
                    5.861,.319,.097,.118,True)
    upright(s,"bed6",r,-1,5.926,5.894,75.483,77.011,4.046,4.313,5.905,5.901,
            .36,.086,.102,True)
    # The turn is cut into the west shoulder of the first plug. Close
    # only the wedge between the ascending sole and the descending roof.
    profile(s,"joint",[(73.816,4.073),(75.672,4.757),(75.672,5.155),
            (73.816,5.749)],6.133,6.71)
    rect(s,"bed0",6.113,74.486,4.701,6.685,75.49,5.682)
    flag_course(s,"bed4",r,5.632,5.682,6.867,6.891,75.423,77.06,3.801,4.623,False,.293,.048,.093,True)
    flag_course(s,"bed6",r,4.759,4.805,6.813,6.804,69.462,70.924,7.643,7.576,False,.481,.018)
    for j in range(11):
        y=mix(75.023,70.903,j/11)
        z=mix(5.865,7.596,(j+1)/11)
        x=4.887-.12*sample(r)
        v=6.57+sample(r,.015,.186)
        # Stone steps cut below the protection rail.
        stone_sheet(s,hue(r,"bed"),r,x,v,y-.371,y,z-.722,z,0,.017)
        fragment(s,hue(r,"core",14),r,x-.112,x+.249,y-.471,y+.077,
                 z-.548,z+.247,.895,2)
    finish(s,"turning-stairs",root,display_layer="tunnel-path")
    s=skin()
    rows=edges(69.393,78.144,1.086,r,.34)
    for u,v in zip(rows,rows[1:]):
        a=bypass_floor(u)+2.264
        b=bypass_floor(v)+2.288
        flag_course(s,hue(r,"core",14),r,4.418,4.442,7.097,7.04,u-.049,v+.024,
                    a,b,True,.448,.146,.112,True)
    finish(s,"mamun-roof",root,display_layer="tunnel-crown")

def hold_bars(root):
    s=skin()
    for sign in (-1,1):
        x=5.712+sign*.562
        for j in range(5):
            y=74.948-j*1.054
            z=bypass_floor(y)
            rod(s,"ivory",(x,y,z-.109),(x,y,z+.798),.017,11)
            drum(s,"shoes",.058,z+.036,z+.097,12,(x,y,0),.003)
        for h in (.337,.769):
            rod(s,"ivory",(x,74.948,5.872+h),(x,70.728,7.623+h),.015,12)
        rod(s,"rail",(x,74.963,6.694),(x,70.727,8.439),.029,18)
    for y in (75.395,76.019,76.838,77.516):
        rod(s,"ivory",(5.852,y,5.766),(5.852,y,6.814),.018,12)
    for h in (.346,.674,.888):
        rod(s,"ivory",(5.852,75.395,5.872+h),(5.852,77.516,5.872+h),.016,12)
    for y in (75.395,77.516):
        rod(s,"ivory",(5.852,y,6.761),(6.714,y,6.761),.015,11)
        rod(s,"ivory",(6.714,y,5.73),(6.714,y,6.807),.015,11)
    pipe(s,"cable",[(4.958,77.691,6.041),(4.933,74.648,6.227),
         (5.136,70.531,7.853),(6.579,69.922,7.922)],.019,11)
    for y in (76.8,73.936,70.118):
        z=bypass_floor(y)+1.957
        box(s,"iron",(5.711,y,z),(.421,.093,.074),bevel=.017)
        box(s,"fixture",(5.711,y,z-.04),(.397,.066,.023),bevel=.009)
    finish(s,"safety-rail",root,display_layer="tools")

def lower_floor(y):
    return mix(-1178*INCH,Z_FOOT,(y-PIT_N)/(N_FOOT-PIT_N))

def lower_width(y):
    return 286.3*INCH+sin(y*1.314)*.019

def low_tunnel(root):
    r=[35114]
    for sign in (-1,1):
        s=skin()
        left=15*INCH
        right=88*INCH
        levels=(PIT_N,left,right,4.359,5.596,N_FOOT)
        for a,b in zip(levels,levels[1:]):
            x=lower_width(a)
            u=lower_width(b)
            w=.418+sample(r,-.011,.012)
            z=lower_floor(a)
            t=lower_floor(b)
            side=a==left
            h=1.107 if side else .955+sample(r,-.016,.034)
            # Very small recess on the west, shown enlarged in tavola 4.
            extra=.004
            if side and sign==-1:extra=.974
            m,n=sorted((x,x+sign*(w+extra)))
            p,q=sorted((u,u+sign*(w+extra)))
            x0=x+sign*(w+extra)
            x1=u+sign*(w+extra)
            upright(s,hue(r,"bed"),r,sign,x0,x1,a-.047,b+.036,
                    z-.073,t-.092,z+h+.084,t+h+.103,.423,.076,.13,True)
            for roof in (False,True):
                flag_course(s,hue(r,"bed"),r,m-.036,p-.045,n+.073,q+.074,
                    a-.037,b+.019,z+h*roof,t+h*roof,roof,.381,.071 if roof else .026,.13,True)
            if side:
                if sign<0:
                    rect(s,"bed6",x0-.423,a-.291,z-.211,x0-.181,b+.367,z+1.31)
                    for t0,t1 in ((a-.193,a+.157),(b-.157,b+.219)):
                        rect(s,"bed0",x0-.159,t0,z-.217,x0+.19,t1,z+1.364)
                    for y,d in ((a,1),(b,-1)):
                        backed_face(s,hue(r,"bed"),r,d,x0-.072,x-w+.027,y,z-.059,z+h+.087,
                                .348,.096,.107,True)
                    for k in range(126):
                        xx=sample(r,x0+.045,x-w-.07)
                        yy=sample(r,a+.063,b-.036)
                        small_fall(s,r,xx,yy,z+.02,sample(r,.038,.176),hue(r,"bed"))
                    for j in range(5):
                        fragment(s,hue(r,"bed"),r,x0+.022,x0+sample(r,.381,.726),
                                 a+j*.362,a+(j+1)*.362,z-.141,z+sample(r,.103,.427),
                                 1.178,3,(sample(r,-.137,.06),sample(r,-.161,.144)))
                for y,d in ((a,1),(b,-1)):
                    backed_face(s,"bed1",r,d,m-.026,n+.028,y,z+.94,z+1.194,.278,.062,.109,True)
        # Narrower bore in the blind vertical face at the foot.
        l,h=sorted((lower_axis(N_FOOT)+.412*sign,lower_axis(N_FOOT)+.712*sign))
        backed_face(s,"bed1",r,1,l,h,N_FOOT,Z_FOOT-.18,Z_FOOT+1.545,.462,.036,.122)
        l,h=split_limits(lower_axis(N_FOOT),.669,sign)
        backed_face(s,"bed3",r,1,l,h,N_FOOT,Z_FOOT+.981,Z_FOOT+1.558,.348,.045,.097)
        finish(s,"northern-low-"+cut_tag(sign),root,display_layer=cut_tag(sign))
    s=skin()
    # Carved footings and modern partial wooden overlay.
    plank_run(s,r,"rock",-.964,7.766,.465,.47,False)
    for y in (-.636,2.468,4.533,7.336):
        x=lower_width(y)
        z=lower_floor(y)
        rect(s,"iron",x+.304,y-.076,z+.063,x+.395,y+.055,z+.214,.012)
        box(s,"fixture",(x+.295,y,z+.141),(.017,.102,.089),bevel=.004)
    pipe(s,"cable",[(lower_width(y)+.33,y,lower_floor(y)+.081) for y in levels],.012,8)
    finish(s,"bedrock-planks",root,display_layer="tools")

def unfinished_drift(root):
    # Blind drift beyond the south wall. The line meanders and narrows.
    r=[678]
    p=[]
    for m,x,w,h,z in ((366,284.9,29.5,31,-1219),(454,284.6,29.6,27,-1217),
                   (525,281.1,27,28,-1216),(594,287.2,26.7,27.6,-1214),
                   (666,285.2,28.1,28.6,-1214),(734,280.1,27.1,27,-1214),
                   (808,279,30.1,29.5,-1212),(874,283.5,29.4,29.1,-1213),
                   (947,277.9,28.2,29,-1211),(1012,277.1,26,29.3,-1213)):
        p.append((x*INCH,-m*INCH,z*INCH,w*INCH,h*INCH))
    rough_passage(root,p,"southern-blind",r,.092,.617,True,True)

def pit_rows(points,divs):
    row=[]
    for j,(x,y) in enumerate(points):
        u,v=points[(j+1)%len(points)]
        row.extend((mix(x,u,t/divs),mix(y,v,t/divs)) for t in range(divs))
    return row

def east_floor(x,y):
    # The rock was left highest in the north and around the western ledge.
    n=limit((y+5.044)/4.014)
    dx=abs(x-4.615)
    dy=abs(y+5.678)
    df=limit((dx+1.135*dy-1.664)/1.978)
    step=limit((3.27-x)/1.502)
    south=limit((-y-6.934)/2.08)
    h=.424*df+.57*n+.89*n**3+.711*step+.036*sin(x*5.125+2.701*y)
    h+=.45*south*limit((x-5.69)/1.833)
    return PIT_BASE+h

def pit_terrace(root):
    r=[9772]
    s=skin()
    inside=pit_rows(PIT_RING,28)
    outside=pit_rows(((4.572,PIT_N+.126),(1.319,PIT_N+.126),
                 (1.319,-5.679),(1.319,PIT_S-.124),
                 (4.625,PIT_S-.124),(PIT_E2+.097,PIT_S-.124),
                 (7.73,-5.546),(PIT_E+.112,PIT_N+.126)),14)
    rows=[]
    for j in range(37,-1,-1):
        ring0=[]
        for (x,y),(u,v) in zip(inside,outside):
            t=j/37
            t+=sample(r,-.316,.316)/37 if 0<j<37 else 0.
            i=mix(x,u,t)
            k=mix(y,v,t)
            rock=sample(r,-.058,.058)+.128*sin(4.582*i+cos(1.51*k))*sin(4.297*k)
            rock-=.19*limit(1-12*abs(i-6.692+.034*sin(k*4)))
            ring0.append((i,k,east_floor(i,k)+rock*limit(t*3)))
        rows.append(ring0)
    loft(s,"bed5",rows,smooth=True)
    for k in range(131):
        x,y,z=pick(r,pick(r,rows[3:-9]))
        small_fall(s,r,x,y,z-.013,sample(r,.053,.182))
    # The well has a non-orthogonal square opening, two ledges and a
    # round shaft dug in the 19th century. It is not a bored cylinder
    # running all the way to the original floor.
    lower=pit_rows(((4.611,-4.45),(3.534,-5.337),(4.624,-6.291),(5.794,-5.232)),28)
    top=rows[-1]
    for k,(a,b,low,high,count,rough) in enumerate((
            (inside,inside,PIT_BASE,PIT_LOW,18,.057),
            (inside,lower,PIT_LOW,PIT_LOW-.01,7,.019),
            (lower,lower,PIT_LOW-.01,PIT_STEP,11,.047))):
        rows=[top]
        for j in range(1,count+1):
            t=j/count
            row=[]
            for (x,y),(u,v) in zip(a,b):
                n=rough*(.293 if j==count else 1.)
                q=mix(x,u,t)+sample(r,-n,n)
                w=mix(y,v,t)+sample(r,-n,n)
                row.append((q,w,mix(low,high,t)+sample(r,-n,n)*.76))
            rows.append(row)
        loft(s,("bed0","bed2","bed7")[k],rows,smooth=True)
        top=rows[-1]
    rows=[top]
    x,y=4.643,-5.311
    steps=59
    for j in range(steps+1):
        row=[]
        for i in range(len(top)):
            t=i*tau/len(top)+pi/2
            z=mix(PIT_STEP-.06,PERRING,j/steps)
            rough=.017*cos(13*t+sin(.7*z))+.037*cos(4*t+3*z)+sample(r,-.021,.018)
            radius=.632+rough-.041*j/steps
            row.append((x+cos(t)*radius,y+sin(t)*radius,z+(.019*sin(7*t) if j<steps else 0)))
        rows.append(row)
    loft(s,"bed1",rows,smooth=True)
    solid(s,"deep",rows[-1])
    # Small external collar at the lowest level of the study.
    drum(s,"bed1",.697,-GRADE,PERRING-.0007,73,(x,y,0),.026)
    finish(s,"square-pit-and-perring-shaft",root,display_layer="pit-floor",
           old_ledge=PIT_LOW,deep_ledge=PIT_STEP,lower_floor=PERRING)

def quarry_row_height(x,y):
    west=limit((1.975-x)/8.396)
    # Island of undressed bedrock with a broad transverse cut and
    # subsidiary trenches almost to the general level of the floor.
    gully=limit(1.71-3.971*abs(y+5.512+.113*sin(x*1.326)))
    trench=limit(1.46-4.313*abs(x+3.313+.179*sin(y*2.432)))
    edge=limit((1.754-x+.174*sin(y*4.783))/.448)
    knob=exp(-.414*(x+4.676)**2)*(.826+.144*sin(y*1.548))
    shelf=1.546+.596*cos(2.25*y+sin(x*.923))+.537*west+1.016*knob
    shelf-=1.25*gully+trench*.671
    shelf+=.17*cos(y*6.328+x*.576)+.11*sin(y*2.461+x*4.131)
    return min(PIT_TOP-.31,PIT_BASE+1.11+edge*max(.44,shelf))

def remaining_rock(root):
    # Chisel grooves and a transverse central quarry cut, distinct from
    # the four exposed sides of the chamber. The rubble is local only.
    r=[4651]
    s=skin()
    nx=101
    ny=98
    for j in range(ny+1):
        for i in range(nx+1):
            x=mix(PIT_W2-.135,1.776,i/nx)+sample(r,-.019,.019)
            y=mix(PIT_S-.128,PIT_N+.115,j/ny)+sample(r,-.014,.014)
            z=quarry_row_height(x,y)+sample(r,-.074,.07)
            s["v"].append((x,y,z))
            if j and i:
                n=len(s["v"])-1
                a=n-nx-2
                key="bed6" if i<26 or 42<j<48 else "bed0"
                face(s,key,[a,a+1,n],True)
                face(s,key,[a,n,n-1],True)
    line=[s["v"][j*(nx+1)+nx] for j in range(ny+1)]
    base=[(x+.053,y,PIT_BASE-.307) for x,y,z in line]
    loft(s,"bed1",[base,line],closed=False)
    # Fallen pieces of limestone on and between the rock ridges.
    for i in range(731):
        x,y,z=s["v"][int(sample(r,3,ny-2))*(nx+1)+int(sample(r,4,nx-3))]
        size=sample(r,.039,.216) if i%5 else sample(r,.128,.462)
        if z>PIT_TOP-.673:continue
        small_fall(s,r,x,y,z-size*.094,size,hue(r,"bed"))
    finish(s,"western-quarry",root,display_layer="pit-floor")

def lower_surround(root):
    # The two doorways are right against the east end of the chamber.
    r=[47211]
    s=skin()
    for north in (True,False):
        x=PIT_E if north else PIT_E2
        lo=PIT_W if north else PIT_W2
        y=PIT_N if north else PIT_S
        d=-1 if north else 1
        u=6.851 if north else 6.856
        z=-1178*INCH if north else -1219*INCH
        height=.923 if north else .791
        for a,b,c,e in ((lo-.2,u,PIT_BASE-.724,PIT_TOP+.144),
                        (u-.044,x+.239,PIT_BASE-.629,z+.009),
                        (u-.064,x+.328,z+height,PIT_TOP+.269)):
            backed_face(s,hue(r,"bed"),r,d,a,b,y,c,e,.581,.064,.133,True)
        # Stone is not perfectly plumb, particularly above the door.
        for j in range(33):
            x0=sample(r,lo+.167,6.627)
            z0=sample(r,-30.319,-27.142)
            w=sample(r,.064,.46)
            h=sample(r,.049,.233)
            fragment(s,hue(r,"bed"),r,x0,x0+w,y-.099,y+.101,z0,z0+h,1.36,2)
    upright(s,"bed3",r,-1,PIT_W2,PIT_W,PIT_S-.237,PIT_N+.226,PIT_BASE-.529,
            PIT_BASE-.578,PIT_TOP+.247,PIT_TOP+.161,.626,.089,.127,True)
    finish(s,"pit-western-and-end-walls",root,display_layer="west-section")
    s=skin()
    upright(s,"bed2",r,1,PIT_E2,PIT_E,PIT_S-.173,PIT_N+.23,
            PIT_BASE-.643,PIT_BASE-.486,PIT_TOP+.206,PIT_TOP+.201,.518,.083,.103,True)
    finish(s,"pit-east-wall",root,display_layer="east-section")
    s=skin()
    flag_course(s,"bed4",r,PIT_W2-.318,PIT_W-.254,PIT_E2+.294,PIT_E+.242,
                PIT_S-.245,PIT_N+.174,PIT_TOP,PIT_TOP-.028,True,.557,.081,.238,True)
    finish(s,"pit-ceiling",root,display_layer="cutaway")

def pit_rail(root):
    s=skin()
    r=[27385]
    # Service rail on the lower approach, separable from the excavation.
    x0,x1=6.585,7.513
    y0,y1=PIT_N+.061,-3.324
    z=-1178*INCH-.131
    for j in range(5):
        top=z-j*.209
        u=y0-(j+1)*.365
        stone_sheet(s,hue(r,"bed"),r,x0,x1,u,u+.362,top-1.05,top,0,.014)
    for x in (6.622,7.487):
        for j in range(3):
            y=y0-(2*j+.255)*.365
            top=z-j*.418
            rod(s,"iron",(x,y,top-.148),(x,y,top+.913),.017,12)
        for level in (.395,.894):
            rod(s,"iron",(x,y0-.093,z+level),(x,y0-1.556,z-.836+level),.018,12)
    # Later protection seen in photographs. Rounded-off corners and
    # closely set vertical iron bars, with the pit open between them.
    arr=((4.61,-4.079),(2.724,-5.616),(4.632,-7.454),(6.436,-5.501))
    edges0=[]
    for j,(a,b) in enumerate(arr):
        for u,v in (arr[j-1],arr[(j+1)%4]):
            edges0.append((mix(a,u,.161),mix(b,v,.161)))
    elevation=PIT_BASE+.266
    for (a,b),(c,d) in zip(edges0,edges0[1:]+edges0[:1]):
        beam(s,"iron",(a,b,elevation),(c,d,elevation),.036,.041)
        rod(s,"iron",(a,b,PIT_BASE-.159),(a,b,elevation+.891),.023,12)
        rod(s,"ivory",(a,b,elevation+.892),(c,d,elevation+.892),.022,14)
        count=max(3,round(hypot(c-a,d-b)/.123))
        for j in range(1,count):
            x,y=mix(a,c,j/count),mix(b,d,j/count)
            rod(s,"iron",(x,y,elevation-.149),(x,y,elevation+.888),.009,8)
    finish(s,"quarry-protection",root,display_layer="tools")

def crooked_shaft(r,path):
    # Centre and width control in the gallery datum. Orientation follows
    # the local tangent, including the second sharp change in inclination.
    stations=[]
    for a,b in zip(path,path[1:]):
        count=max(1,round((Vector(a[:3])-Vector(b[:3])).length/.116))
        for i in range(count):
            q=i/count
            stations.append(tuple(mix(u,v,q) for u,v in zip(a,b)))
    stations.append(path[-1])
    rings=[]
    old=Vector((-1.,0.,0.))
    for j,(x,y,z,w) in enumerate(stations):
        p=Vector((x,y,z))
        a=Vector(stations[max(0,j-3)][:3])
        b=Vector(stations[min(len(stations)-1,j+3)][:3])
        tangent=(b-a).normalized()
        across=(old-tangent*old.dot(tangent)).normalized()
        vertical=tangent.cross(across)
        old=across
        inside=[]
        outside=[]
        for i in range(40):
            ang=tau*i/40
            u=cos(ang)
            v=sin(ang)
            h=(abs(u)**6+abs(v)**6)**(-1/6)
            size=.5*w*h
            if j and j<len(stations)-1:
                size+=.037*sin(j*.352+ang*3)+sample(r,-.029,.037)
            r0=across*u+vertical*v
            inside.append(tuple(p+r0*size))
            outside.append(tuple(p+r0*(size+.173)))
        rings.append((inside,outside))
    return rings

def shaft_half(root,stations,sequence,name,sign):
    s=skin()
    r=[4187+sign*491+len(stations)]
    l,h=(30,50) if sign<0 else (10,30)
    for j,(a,b) in enumerate(zip(stations,stations[1:])):
        if j%24==0:key=pick(r,sequence)
        tube_sector(s,key,a,b,l,h,j==0,j==len(stations)-2)
    finish(s,name+"-"+cut_tag(sign),root,display_layer=cut_tag(sign))

def well_mouth(root):
    r=[8328]
    s=skin()
    x,y=WELL_X,WELL_TOP
    # West opening between 21.8 and 49 inches from the northern wall.
    l=GALLERY-49*INCH
    h=GALLERY-21.8*INCH
    z=21.041
    a=x-.355
    b=x+.355
    for q,d in ((l,1),(h,-1)):
        backed_face(s,"tura6",r,d,a-.049,6.823,q,z-.146,z+1.32,
                    .297,.046,.071)
    flag_course(s,"core1",r,b-.02,b-.01,6.819,6.81,l-.044,h+.054,z,z,False,.335,.023)
    flag_course(s,"tura6",r,a-.037,a-.037,6.812,6.796,l-.04,h+.04,z+1.243,z+1.248,True,.374,.067)
    upright(s,"core3",r,-1,a,a,l,h,z-.073,z-.071,z+1.306,z+1.277,.347,.086,.114,True)
    for v in (l-.14,h+.14):
        rect(s,"tura6",a-.209,v-.028,z-.212,6.737,v+.028,z+1.551)
    rect(s,"bed6",a-.23,l-.269,z-.233,a-.128,h+.275,z+1.484)
    rect(s,"joint",a-.119,l-.142,z+1.397,6.812,h+.13,z+1.512)
    rect(s,"deep",b+.011,l-.139,z-.15,6.819,h+.142,z-.087)
    rect(s,"bed6",b+.113,h+.092,z-.149,6.842,GALLERY+.174,z+.693)
    finish(s,"well-gallery-link",root,display_layer="west-section")
    for sign in (-1,1):
        s=skin()
        left,right=split_limits(x,.355,sign)
        levels=(13.688,14.564,15.482,16.367,17.235,18.124,19.276,20.559,21.046)
        for j,(bottom,top) in enumerate(zip(levels,levels[1:])):
            for q,d in ((l,1),(h,-1)):
                backed_face(s,hue(r,"core",14),r,d,left-.002,right+.003,q,bottom-.012,
                            top+.005,.303,.043,.109)
            u=x+.355*sign
            upright(s,hue(r,"core",14),r,sign,u,u,l-.036,h+.037,bottom-.014,
                    bottom-.014,top+.008,top+.009,.339,.034,.113)
        # Bonded backing in the corners, including beveled bed ends.
        for v in (l-.246,h+.246):
            rect(s,"joint",left-.171,v-.168,13.536,right+.171,v+.168,21.302)
        u=x+sign*.586
        rect(s,"crumb",u-.149,l-.24,13.498,u+.149,h+.24,21.032)
        finish(s,"well-dressed-"+cut_tag(sign),root,display_layer=cut_tag(sign))

def well_run(root):
    r=[63871]
    high=[(WELL_X,WELL_TOP,13.789,.721),(WELL_X,WELL_TOP,13.56,.711),
          (4.955,39.791,12.128,.701),(5.172,38.358,9.217,.699),
          (4.96,37.204,7.112,.781),(5.037,GROTTO,6.649,.761),
          (5.037,GROTTO,5.187,.691)]
    low=[(5.037,GROTTO,3.483,.689),(5.037,GROTTO,1.709,.73),
         (5.068,36.789,1.312,.749),(5.061,35.48,0.,.712)]
    rock=[low[-1],(4.986,32.519,-2.791,.73),(5.05,29.643,-5.846,.689),
          (5.18,26.878,-8.61,.769),(5.206,24.214,-11.223,.684),
          (5.191,21.736,-13.889,.632),(5.137,18.92,-16.551,.741),
          (5.14,18.352,-17.357,.784),(5.149,17.493,-20.377,.789),
          (5.198,16.69,-23.471,.707),(5.207,16.497,-25.661,.742),
          (5.243,16.322,-26.078,.722),(5.356,15.701,-26.101,.796),
          (5.654,15.049,-26.139,.731),(6.277,14.609,-26.149,.82),
          (6.961,WELL_OPEN,-26.156,.84)]
    base=layer(root,"low-well","underground")
    for stations,parent,name in ((high,root,"upper-dogleg"),(low,root,"gravel-fissure"),
                                (rock,base,"lower-dogleg")):
        path=crooked_shaft(r,stations)
        keys=("bed1","bed7","bed4","bed3","bed6") if parent==base else (
              "core0","core2","core1","core8","core11")
        for sign in (-1,1):shaft_half(parent,path,keys,name,sign)

def shaft_stones(root):
    r=[35791]
    # Ten masonry lifts in the fissure, measured 7.25–8 inches.
    # Broken east stones open into the irregular recess.
    z=GROTTO_BASE
    x=5.037
    y=GROTTO
    for sign in (-1,1):
        s=skin()
        rows=(7.5,7.75,7.25,7.5,7.75,7.75,7.75,7.5,8.,7.5)
        h=z
        for i,rise in enumerate(rows):
            top=h+rise*INCH
            ends=(0.,.237,.524) if i%2 else (0.,.363,.524)
            for d in (-1,1):
                for a,b in zip(ends,ends[1:]):
                    u,v=sorted((x+sign*a,x+sign*b))
                    m,n=sorted((y+d*.34,y+d*.632))
                    knuckle(s,hue(r,"core",14),r,u+.002,v-.002,n-.002,
                            h+.0015,top-.002,n-m,.266,1,.009)
            if sign<0 or i>6 or i==0:
                # Alternate through stones with staggered head joints.
                u,v=sorted((x+.348*sign,x+.582*sign))
                span=edges(y-.36,y+.36,.341 if i%2 else .29,r,.121)
                for a,b in zip(span,span[1:]):
                    fragment(s,hue(r,"core",14),r,u,v,a+.001,b-.001,h+.002,top,
                             .303,2)
            h=top
        finish(s,"grotto-masonry-"+cut_tag(sign),root,display_layer=cut_tag(sign),
               lifts=len(rows))

def gravel_room(root):
    s=skin()
    r=[125184]
    # "Grotto", tav. 5 figs 1 & 4. The mass of rubble, wedge-shaped
    # granite block and T-shaped side pocket are approximate.
    walk=((3.502,34.87),(3.416,37.103),(3.694,38.189),(4.257,38.442),
          (5.664,38.292),(5.901,37.647),(6.646,37.94),(6.862,37.346),
          (6.935,35.106),(6.337,33.934),(5.938,32.641),(5.508,32.393),
          (5.259,34.527),(4.113,34.628))
    # This outline is clockwise. Inner normals point into the grotto.
    for j,((x,y),(u,v)) in enumerate(zip(walk,walk[1:]+walk[:1])):
        top=4.867+sample(r,-.061,.217)
        low=3.218 if j not in (8,9) else 1.38
        hewn(s,pick(r,("bed0","bed2","bed4","bed6")),r,
            [(x,y,low),(u,v,low),(u,v,top),(x,y,top)],
            .409,.177,.116,True)
    for i,(a,b,c,d) in enumerate(((3.299,4.507,34.12,38.437),
                                    (4.451,5.604,37.48,38.606),
                                    (4.423,5.687,34.06,36.513),
                                    (5.532,7.08,36.336,38.434),
                                    (5.324,7.145,32.15,34.291))):
        z=3.414
        flag_course(s,hue(r,"bed"),r,a,a,b,b,c,d,z,z,False,.627,.082,.123,True)
        flag_course(s,hue(r,"bed"),r,a,a,b,b,c,d,4.886,4.879,True,.448,.111,.141,True)
    flag_course(s,"bed2",r,5.474,5.463,6.982,6.957,34.294,36.371,
                1.78,1.721,False,.414,.134,.111,True)
    flag_course(s,"bed3",r,5.611,5.611,7.292,7.122,33.502,36.679,
                4.834,4.87,True,.428,.094,.15,True)
    for side1 in (-1,1):
        u=6.19+side1*.684
        upright(s,hue(r,"bed"),r,side1,u,u,34.219,36.619,1.49,1.51,3.443,3.41,.373,
                .096,.114,True)
    for y,sgn in ((34.285,1),(36.451,-1)):
        backed_face(s,hue(r,"bed"),r,sgn,5.315,7.11,y,1.53,3.413,.354,.09,.116,True)
    rect(s,"bed4",5.135,33.698,1.192,7.558,36.901,1.548)
    for u in (33.984,36.744):
        rect(s,"bed4",5.286,u-.123,1.322,7.413,u+.12,3.27)
    for v in (5.283,7.097):
        rect(s,"bed1",v-.112,33.693,1.23,v+.113,36.991,3.421)
    rect(s,"bed2",5.249,31.835,2.621,6.112,32.328,5.191)
    rect(s,"bed6",5.678,31.899,5.147,7.208,36.741,5.368)
    fragment(s,"aswan2",r,5.641,6.487,35.062,35.721,3.291,3.991,.632,2,(-.124,.142))
    for j in range(296):
        x=sample(r,3.804,6.638)
        y=sample(r,34.89,38.038)
        if abs(x-5.037)<.61 and abs(y-GROTTO)<.622:continue
        z=3.383 if x<5.558 or y>36.362 else 1.723
        small_fall(s,r,x,y,z,sample(r,.073,.213),hue(r,"bed"))
    rect(s,"bed4",5.368,GROTTO-.388,2.864,5.859,GROTTO+.363,3.451)
    finish(s,"grotto-limestone",root,display_layer="grotto")

def qlevel(y):
    n=(GALLERY-y)/INCH
    if n<=52:return (852.6+5.8*n/52)*INCH
    if n<=312:return mix(858.4,857.4,(n-52)/260)*INCH
    if n<=623:return mix(857.4,856.1,(n-312)/311)*INCH
    if n<=1000:return mix(856.1,856.2,(n-623)/377)*INCH
    if n<1307:return mix(856.2,854.6,(n-1000)/307)*INCH
    return (834.9-.5*(n-1307)/220)*INCH

def straight_slot(root,sign):
    r=[14583+sign*722]
    s=skin()
    # The cut in the gallery ramp exposes the start of the passage.
    # Measured floor joints No. 8/16/21/25 and the drop to the last run.
    knots=(0,52,312,623,870.2,1000,1177.7,1307.,1524.8)
    counts=(1,7,8,5,1,3,3,5)
    for k,(u,v) in enumerate(zip(knots,knots[1:])):
        floor_marks=edges(GALLERY-v*INCH,GALLERY-u*INCH,
                          (v-u)*INCH/counts[k],r,.201)
        for a,b in zip(floor_marks,floor_marks[1:]):
            p,q=split_limits(DOOR,.614,sign)
            z=qlevel(a+.0002)
            t=qlevel(b-.0002)
            flag_course(s,hue(r,"tura"),r,p,p,q,q,a+.001,b-.001,
                        z,t,False,.283,.007,.134)
            wedge(s,"crumb",p,q,a-.015,b+.015,z-.446,t-.446,z-.164,t-.164)
    p,q=split_limits(DOOR,.575,sign)
    rect(s,"tura2",p,QSTEP,QUEEN-.185,q,QSTEP+1.142,854.6*INCH-.063,.014)
    # Lower horizontal passage, variable joints to the side walls.
    for begin,end in ((QN,QSTEP),(QSTEP,G_CUT)):
        xx=DOOR+.524*sign
        marks=edges(begin,end,1.213,r,.377)
        for a,b in zip(marks,marks[1:]):
            z=qlevel(a+.001)
            h=qlevel(b-.001)
            top=qlevel(max(a,QSTEP+.007))+1.169
            roof=qlevel(max(b,QSTEP+.007))+1.169
            divide=(a>QSTEP and b<25.3) or a<QSTEP
            pieces=2 if divide else 1
            for j in range(pieces):
                upright(s,hue(r,"tura"),r,sign,xx,xx,a+.001,b-.001,
                        mix(z-.018,top+.053,j/pieces)+.002,mix(h-.018,roof+.053,j/pieces)+.002,
                        mix(z-.018,top+.053,(j+1)/pieces),mix(h-.018,roof+.053,(j+1)/pieces),
                        .489,.006,.159)
            l,h0=sorted((xx+.263*sign,xx+.518*sign))
            wedge(s,"joint",l,h0,a-.019,b+.02,z-.141,h-.144,top+.052,roof+.049)
        marks=edges(begin,end,1.607,r,.276)
        for a,b in zip(marks,marks[1:]):
            z=qlevel(max(a,QSTEP+.004))+1.167
            h=qlevel(max(b,QSTEP+.004))+1.167
            flag_course(s,hue(r,"tura"),r,p,p,q,q,a+.001,b-.001,z,h,True,.408,.012,.139)
            wedge(s,"crumb",p,q,a-.006,b+.006,z+.199,h+.199,z+.434,h+.434)
    finish(s,"queen-walk-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           floor_drop=(854.6-834.9)*INCH,step_north=QSTEP)

def q_rails(root):
    # Modern iron grille at the entrance below the ascending walkway.
    s=skin()
    x,y,z=DOOR,G_CUT-.128,qlevel(G_CUT-.128)
    for j in range(14):
        a=x+mix(-.486,.486,j/13)
        rod(s,"iron",(a,y,z+.014),(a,y,z+1.141),.009,10)
        if j in (0,13,6,7):
            rect(s,"iron",a-.013,y-.016,z-.019,a+.014,y+.012,z+1.17,.003)
    for t in (.026,.481,1.121):
        beam(s,"iron",(x-.498,y,z+t),(x+.5,y,z+t),.03,.02)
    rect(s,"shoes",x-.071,y-.032,z+.461,x+.066,y+.031,z+.616,.006)
    for j in range(4):
        a=x-.469
        k=7.295+7.887*j
        z=qlevel(k)
        rod(s,"wire",(a,k,z+.014),(a,k,z+.511),.008,8)
        box(s,"iron",(a,k,z+.551),(.069,.076,.129),bevel=.008)
        box(s,"fixture",(a+.035,k,z+.551),(.009,.054,.085),bevel=.002)
    finish(s,"horizontal-grille",root,display_layer="tools")

def efflorescence(n):
    # Broad accretions interrupted by rough stone and vertical drips.
    # Distribution illustrative; the published photographs span several
    # cleaning campaigns, with markedly different amounts of staining.
    r=[3926]
    broad=crystal(r,n,5,4)
    clouds=crystal(r,n,13,15)
    beds=crystal(r,n,41,52)
    pocks=crystal(r,n,123,174)
    speck=crystal(r,n,n,n)
    grain=crystal(r,n,n//2,n//2)
    runs=crystal(r,n,114,8)
    color=[]
    depth=[]
    for i in range(n*n):
        a,b,c,d,e,f=broad[i],clouds[i],beds[i],pocks[i],speck[i],grain[i]
        stream=runs[i//n*n+(i+int(a+.98*b+.71*c+.404*d))%n]
        mass=a+.699*b+.393*c+.277*d+.194*f+.088*e
        salt=limit(2.56*(mass-.982)+.316*d+.287*e+.334*f+.167*stream)
        dark=limit(-.662*mass+.107*stream-.177)
        drip=limit(.177*mass+.793*stream+.171*c-.701)
        pits=limit((-e-.71*f-.589*d+.262*c-1.26)*1.32)
        v=.718+.023*a+.028*b+.029*c+.023*d+.022*e+.029*f
        v=limit(v-.066*dark-.083*pits+.097*drip,.354,.857)
        coat=.915+.053*e
        color.extend((mix(v+.017,coat,.975*salt),mix(v,coat,salt),
                      mix(v-.003,coat+.036,salt),1.))
        depth.append(.062*e+.099*f+.138*d+.298*c+.869*b+1.17*a+
                     .156*salt-.26*pits+.116*drip)
    normals=[]
    for i in range(n*n):
        row=i//n*n
        u=depth[row+(i-1)%n]-depth[row+(i+1)%n]
        v=depth[i-n]-depth[(i+n)%(n*n)]
        g=.5/sqrt(1+u*u+v*v)
        normals.extend((.5+u*g,.5+v*g,.5+g,1.))
    return color,normals

def chamber_front(s,r,key,sign,y,x1,x2,z1,z2,d=.6,wear=.009,spacing=.104,bore=False):
    # Looking from inside, positive y is north. Overlap the back
    # joints slightly to retain a continuous bed in the darkness.
    if min(x2-x1,z2-z1)<.002:return
    pts=[(x1,y,z1),(x2,y,z1),(x2,y,z2),(x1,y,z2)]
    hewn(s,key,r,pts[::sign],d,wear,spacing)
    p,q=sorted((y+sign*d*.46,y+sign*d*.95))
    edge=.011 if bore else -.004
    rect(s,"joint",x1+edge,p,z1+edge,x2-edge,q,z2-edge)

def chamber_side(s,r,key,sign,x,y1,y2,z1,z2,d=.6,wear=.009,spacing=.099):
    if min(y2-y1,z2-z1)<.002:return
    upright(s,key,r,sign,x,x,y1,y2,z1,z1,z2,z2,d,wear,spacing)
    p,q=sorted((x+sign*d*.55,x+sign*d*.94))
    rect(s,"joint",p,y1-.004,z1-.004,q,y2+.004,z2+.004)

def chamber_end(s,r,pair,sign,half,band,z1,z2):
    u,y,z,w,h=vent_opening(pair,sign)
    red=pair=="king"
    a,center,b=(KW,ANTE,KNE) if red else (QW,DOOR,QE)
    door=.5224 if red else .524
    if sign>0 and band<(1 if red else 2):
        if half>0:return
        b=center-door
    elif half>0:a=center
    else:b=center
    # Keep the surveyed vent mouths open in their respective courses.
    cuts=[(a,b)]
    active=z<z2-.007 and z+h>z1+.007 and a<u<b
    if active:cuts=[(a,u-w/2),(u+w/2,b)]
    slot=hue(r,"aswan" if red else "salt")
    wear=.0048 if red else .013
    for x1,x2 in cuts:
        marks=edges(x1,x2,3.622 if red else 6.,r,.37)
        for p,q in zip(marks,marks[1:]):
            chamber_front(s,r,slot,sign,y,p+.0006,q-.0006,z1+.0008,z2,.764,wear,bore=active)
    if active:
        chamber_front(s,r,slot,sign,y,u-w/2,u+w/2,z1+.0006,min(z,z2),.763,wear,bore=True)
        chamber_front(s,r,slot,sign,y,u-w/2,u+w/2,max(z+h,z1),z2,.763,wear,bore=True)

def middle_chamber(root,half):
    r=[38917+half*675]
    s=skin()
    a,b=(QW,DOOR) if half<0 else (DOOR,QE)
    z=QUEEN
    for i,(u,v) in enumerate(zip(QCOURSE,QCOURSE[1:])):
        for k in (-1,1):
            chamber_end(s,r,"queen",k,half,i,u,v)
        if half<0:
            chamber_side(s,r,hue(r,"salt"),-1,QW,QS-.073,QN+.071,u+.001,v,.67,.013)
    # A single shallow projection remains at the west door jamb.
    if half<0:
        x=DOOR-.524
        rect(s,"salt3",x-.145,QN-.0356,z,x,QN+.041,z+.836,.009)
        rect(s,"salt5",x-.124,QN-.023,z+.836,x+.025,QN+.046,z+1.483,.012)
    # Continuous perimeter behind the rough lower bed.
    rect(s,"joint",a-.096,QS-.158,z-.426,b+.084,QN+.076,z-.052)
    for u in (QS-.146,QN+.146):
        rect(s,"joint",a-.068,u-.075,z-.155,b+.079,u+.075,z+.055)
    if half<0:
        rect(s,"joint",a-.156,QS-.224,z-.154,a-.061,QN+.201,z+.074)
    # The floor is the rough bed, without a finished covering pavement.
    marks=edges(QS,QN,1.51,r,.26)
    for n,m in zip(marks,marks[1:]):
        span=edges(a,b,1.763,r,.398)
        for u,v in zip(span,span[1:]):
            flag_course(s,hue(r,"tura"),r,u,u,v,v,n,m,z,z,False,.662,.021,.111,True)
    rect(s,"crumb",a,QS-.063,z-.672,b,QN+.074,z-.118)
    top=QCOURSE[-1]
    ridge=.3*INCH
    # Triangular closing slabs sit under the two slopes.
    p,q=sorted((a if half<0 else b,QW-.629 if half<0 else QE+.668))
    for k in (-1,1):
        y=QN if k>0 else QS
        y0,y1=sorted((y,ridge))
        low=QRIDGE-.799
        t=mix(ridge,y,(QRIDGE-low)/(QRIDGE-top))
        u,v=sorted((t,ridge))
        poly=[(y0,top),(y1,top),(v,low),(u,low)]
        profile(s,hue(r,"salt"),poly,p,q)
    profile(s,"salt1",[(mix(ridge,QS,.526),QRIDGE-.802),
                       (mix(ridge,QN,.526),QRIDGE-.802),(ridge,QRIDGE+.01)],p,q)
    # Six beams on each plane; the roof courses are independent
    # of the east and west return walls.
    for k in (-1,1):
        y=QN if k>0 else QS
        y0,y1=sorted((y,ridge))
        z0,z1=(QRIDGE,top) if k>0 else (top,QRIDGE)
        breaks=(0,.126,.313,.511,.703,.902,1.) if k>0 else (0,.148,.336,.536,.718,.872,1.)
        for l,h in zip(breaks,breaks[1:]):
            u=max(a,mix(QW,QE,l))
            v=min(b,mix(QW,QE,h))
            if v-u<.004:continue
            flag_course(s,hue(r,"salt"),r,u+.001,u+.001,v,v,y0,y1,z0,z1,True,.917,.009,.101)
            wedge(s,"tura2",u-.002,v+.002,y0,y1,z0+.193,z1+.193,z0+.779,z1+.779)
    tag=cut_tag(half)
    finish(s,"queens-chamber-"+tag,root,display_layer=tag,
           room_width=QE-QW,north_south=QN-QS,floor_level=QUEEN,
           apex_elevation=QRIDGE,roof_stones_each_slope=6)

def middle_niche(root):
    s=skin()
    r=[59407]
    levels=(0,67.14,98.93,127.16,156.10,183.80)
    widths=(61.74,52.74,41.83,30.43,20.30)
    centres=(25.31,25.16,25.28,25.21,25.08)
    depths=(41.10,41.05,41.20,41.06,40.72)
    center=(.3-centres[0])*INCH
    for j,d in enumerate(depths):
        a=QUEEN+levels[j]*INCH
        b=QUEEN+levels[j+1]*INCH
        x=QE+d*INCH
        y=(.3-centres[j])*INCH
        w=widths[j]*INCH*.5
        zs=[a,b] if j else [a,QCOURSE[1],b]
        for z0,z1 in zip(zs,zs[1:]):
            for k in (-1,1):
                u,v=(QS-.034,y-w) if k<0 else (y+w,QN+.034)
                key=pick(r,("salt3","salt1","salt5","salt0","salt7"))
                chamber_side(s,r,key,1,QE,u,v,z0+.0007,z1,.845,.016,.072)
                chamber_front(s,r,key,k,y+k*w,QE+.052,x,z0+.0007,z1,.317,.019,.065)
            if j>1 or z1<=QCOURSE[1]:
                chamber_side(s,r,hue(r,"salt"),1,x,y-w,y+w,z0+.0004,z1,.465,.021,.051)
            elif not j:
                for k in (-1,1):
                    u,v=(y-w,y-.519) if k<0 else (y+.519,y+w)
                    chamber_side(s,r,hue(r,"salt"),1,x,u,v,z0,z1,.306,.033,.049)
        if j:
            py=(.3-centres[j-1])*INCH
            pw=widths[j-1]*INCH*.5
            for u,v in ((py-pw-.027,y-w),(y+w,py+pw+.027)):
                if v>u+.002:
                    flag_course(s,hue(r,"salt"),r,QE,QE,x+.025,x+.025,u,v,a,a,True,.235,.014,.053)
    flag_course(s,"tura6",r,QE-.001,QE-.001,x,x,y-w-.03,y+w+.03,b,b,True,.442,.008,.042)
    x=QE+depths[0]*INCH
    # Dark joint beds behind the upper courses. End clear of the
    # measured penetration and the two shaft mouths on N and S.
    rect(s,"joint",x+.108,center-1.207,QUEEN+2.57,
         x+.379,center+1.207,QCOURSE[-1]+.14)
    for sig in (-1,1):
        u,v=sorted((center+.73*sig,center+1.203*sig))
        rect(s,"joint",QE+.132,u,QUEEN+1.971,x+.268,v,QCOURSE[-1]+.163)
    ground=QUEEN+.904
    flag_course(s,"salt1",r,QE-.026,QE-.026,x+.011,x+.011,center-.795,
                center+.795,QUEEN,QUEEN,False,.309,.023,.064,True)
    flag_course(s,"salt3",r,x-.031,x-.031,x+.186,x+.186,center-.824,
                center+.842,ground,ground,False,.193,.019,.063,True)
    rect(s,"joint",QE-.097,QS-.067,QUEEN-.255,x+.138,QN+.036,QUEEN-.063)
    rect(s,"joint",x+.074,center-.914,QUEEN-.182,x+.188,center+.921,ground-.044)
    for sig in (-1,1):
        v=center+sig*.865
        rect(s,"salt5",QE+.023,v-.037,QUEEN-.151,x+.212,v+.037,ground-.013)
        rect(s,"salt6",x-.102,v-.046,QUEEN-.067,x+.104,v+.047,ground+.812)
        l,u=(QS-.15,center-.865) if sig<0 else (center+.865,QN+.163)
        rect(s,"joint",QE+.082,l,QUEEN-.151,QE+.206,u,QUEEN+.091)
    # Cut back edge of the second tier: rounded scar of the adit.
    for k in (-1,1):
        for i in range(9):
            u=i/9
            v=(i+1)/9
            l=center+k*.53*cos(u*pi/2)
            m=center+k*.53*cos(v*pi/2)
            p=ground+.802+.713*sin(u*pi/2)
            q=ground+.802+.713*sin(v*pi/2)
            a=QUEEN+98.93*INCH
            edge=center+k*.676
            if i==8:m=center
            pts=[(x,l,p),(x,m,q),(x,m,a),(x,l,a)]
            hewn(s,hue(r,"salt"),r,pts[::k],.246,.048,.036,True)
        v0,v1=sorted((center+k*.523,edge))
        chamber_side(s,r,hue(r,"salt"),1,x,v0,v1,ground+.802,a,.249,.029,.044)
    finish(s,"five-tier-niche",root,display_layer="east-section",
           tier_count=5,clear_widths=[t*INCH for t in widths],depths=[t*INCH for t in depths])
    # Wrought iron bars and the lattice crest seen in the chamber.
    s=skin()
    x+=.072
    for i in range(12):
        u=center+mix(-.494,.494,i/11)
        rod(s,"iron",(x,u,ground-.024),(x,u,ground+.738),.0095,10)
        if i in (0,5,6,11):
            box(s,"iron",(x,u,ground+.368),(.026,.031,.764),bevel=.004)
        if i%3==0:
            pipe(s,"iron",[(x,u,ground+.723),(x,u+.133,ground+.836),
                           (x,u+.245,ground+.719)],.0068,9)
    for t in (.048,.683,.724):
        rod(s,"iron",(x,center-.533,ground+t),(x,center+.526,ground+t),.011,10)
    finish(s,"niche-bars",root,display_layer="tools")

def niche_excavation(root):
    # Later excavation beyond the niche. Stations scaled from Tav. 6;
    # the rough profile and the broken pocket at the far end inferred.
    r=[72484]
    y=(.3-25.31)*INCH
    x=QE+41.1*INCH
    z=QUEEN+.904
    path=[(x+l,y+p,z+h,w,m) for l,p,h,w,m in
          ((-.024,0,0,1.048,1.564),(.336,0,0,1.092,1.522),
           (1.062,.013,0,1.066,1.467),(1.422,.019,0,1.055,1.317),
           (1.58,.006,-.005,1.041,.857),(2.82,.015,-.019,1.056,.837),
           (3.92,.049,-.036,1.16,.846),(5.57,.041,-.063,1.156,.846),
           (6.1,.002,-.073,1.106,.87),(7.05,-.035,-.093,1.02,.878),
           (8.604,-.057,-.116,.889,.838),(9.784,.117,-.139,.745,.833),
           (10.253,.178,-.148,.784,.831),(11.07,-.091,-.159,1.406,1.301),
           (11.668,.045,-.164,1.241,1.566),(12.397,.292,-.18,1.04,1.442),
           (13.256,.487,-.186,.862,.847),(14.151,.721,-.198,.715,.699),
           (14.651,.897,-.2,.908,.778),(15.03,.919,-.201,.591,.571))]
    parent=layer(root,"niche-penetration","east-section")
    rough_passage(parent,path,"niche-adit",r,.087,.674,True,True)
    s=skin()
    chamber_side(s,r,"bed4",1,x+15.043,y+.311,y+1.779,z-.364,z+.736,.193,.062,.042)
    finish(s,"adit-end",parent,display_layer="tunnel-path")

def between(x,a,b):
    return min(a,b)<=x<=max(a,b)

def ceiling_line(y):
    # Range of heights in Tav. 6. The ratchet adds to this at the
    # upstream edge of each beam.
    return aisle(y)+G_HEIGHTS[-1]+mix(.192,.015,(y-G_END)/(GALLERY-G_END))

def over_bench(y):
    return aisle(y)+G_BENCH

def gallery_face(y,k,sign):
    w=INCH*.5*mix(41.3,40.9,(y-G_END)/(GALLERY-G_END))
    lap=(20.5 if sign>0 else 20.4)*INCH
    return axis(y)+sign*(w+lap*(1.-k/7))

def main_end(root,sign):
    s=skin()
    r=[171263+847*sign]
    for i,(bottom,top) in enumerate(zip(G_HEIGHTS,G_HEIGHTS[1:])):
        for d in (-1,1):
            y=G_NORTH[i] if d>0 else G_SOUTH[i]
            a=axis(y)
            b=gallery_face(y,i,sign)
            if sign>0:a,b=min(a,b),max(a,b)+.049
            else:a,b=min(a,b)-.049,max(a,b)
            z=aisle(y)+bottom
            h=aisle(y)+top if i!=7 else ceiling_line(y)+.127
            if i==0:
                sill=qlevel(GALLERY) if d>0 else 1693.2*INCH
                t=sill+(RISE_H if d>0 else 1.082)
                p=axis(y)+sign*(.5*PASSAGE if d>0 else .5218)
                edge=b if sign>0 else a
                chamber_front(s,r,hue(r,"salt"),d,y,min(edge,p),max(edge,p),
                              sill-.121,t,.402,.018,.083)
                z=t
            if i==7 and d>0:
                # Top of the north wall broken away by Vyse.
                edge=axis(y)+sign*.408
                outside=b if sign>0 else a
                chamber_front(s,r,"salt5",d,y,min(edge,outside),max(edge,outside),
                              z,h,.413,.028,.078)
                chamber_front(s,r,"core10",d,y+.975,a,b,z-.118,h+.176,.497,.086,.083)
                lo,hi=sorted((edge,edge+sign*.256))
                chamber_side(s,r,"bed4",sign,edge,y,y+1.071,z-.063,h+.13,.324,.068,.081)
                flag_course(s,"bed5",r,a,a,b,b,y-.04,y+1.039,z,z+.217,False,.335,.059,.092,True)
                flag_course(s,"bed3",r,a,a,b,b,y-.06,y+1.047,h-.115,h-.204,True,.347,.077,.101,True)
                continue
            chamber_front(s,r,hue(r,"salt"),d,y,a,b,z+.0002,h,.427,.017,.091)
    finish(s,"gallery-returns-"+cut_tag(sign),root,display_layer=cut_tag(sign))

def gallery_stations():
    # Petrie 45, 46 and Tav. 6. Stations of individual slots between
    # survey ties interpolated. No claim as to their original purpose.
    return [mix(GALLERY-.278,GREAT_STEP+1.014,i/26) for i in range(27)]

def margin(y,side):
    return axis(y)+side*mix(.536,.529,(y-G_END)/(GALLERY-G_END))

def floor_stone(s,r,sign,a,b,center):
    key=hue(r,"tura")
    p=axis(a)
    q=axis(b)
    x=margin(a,sign)
    t=margin(b,sign)
    u,v=sorted((p,x+sign*.097))
    l,h=sorted((q,t+sign*.097))
    flag_course(s,key,r,u,l,v,h,a+.00046,b-.00046,aisle(a),aisle(b),
                False,.342,.013,.104)
    wedge(s,"crumb",min(u,l),max(v,h),a-.002,b+.002,
          aisle(a)-.444,aisle(b)-.444,aisle(a)-.126,aisle(b)-.126)
    if center:
        y=G_CUT
        m,n=sorted((p,margin(y,sign)))
        chamber_front(s,r,"tura5",-1,y,m,n,qlevel(y)+1.166,aisle(y)-.047,
                      .398,.019,.114)

def bench_segment(s,r,sign,a,b,slot=False):
    if b-a<.003:return
    y=(a+b)*.5
    x=margin(a,sign)
    v=margin(b,sign)
    u=over_bench(a)
    t=over_bench(b)
    p=gallery_face(a,0,sign)
    q=gallery_face(b,0,sign)
    ha=p-sign*(.14 if slot else -.083)
    hb=q-sign*(.14 if slot else -.083)
    m,n=sorted((x,ha))
    l,h=sorted((v,hb))
    key=hue(r,"tura")
    well=sign<0 and GALLERY-49*INCH<y<GALLERY-21.8*INCH
    base=qlevel(a-.001) if a>=G_CUT and b>G_CUT else aisle(a)
    foot=qlevel(b-.001) if b>G_CUT else aisle(b)
    if well:base=foot=22.284
    z0=max(base-.012,u-.577)
    z1=max(foot-.012,t-.577)
    if well:z0=z1=22.284
    # Tools cut the notch from above; retain the edge return and the
    # tapered northern end rather than a flat mark on the bench surface.
    low=.166 if not well else .112
    flag_course(s,key,r,m,l,n,h,a+.0006,b-.0006,u,t,False,low,.007,.073)
    if slot:
        g,j=sorted((ha,p+.078*sign))
        k,f=sorted((hb,q+.078*sign))
        flag_course(s,hue(r,"salt"),r,g,k,j,f,a,b-.075,u-.191,t-.148,
                    False,.119,.016,.055,True)
        wedge(s,"salt3",min(g,k),max(f,j),b-.083,b+.002,
              t-.266,t-.266,t-.153,t+.001)
        upright(s,key,r,-sign,ha,hb,a,b,u-.22,t-.22,u-.009,t-.006,.109,.007,.057)
    # Face inward alongside the gallery pavement.
    upright(s,key,r,sign,x,v,a+.0007,b-.0007,z0,z1,u-.032,t-.03,
            .322,.009,.098)
    g,j=sorted((x+.116*sign,p+.174*sign))
    wedge(s,"joint",g,j,a-.001,b+.001,z0-.005,z1-.006,u-.222,t-.222)
    if not well and abs(a-G_CUT)<.0001:
        # Back the junction between the lowered front of the bench
        # and the abutment above the level path into the queen's room.
        g0,g1=sorted((margin(G_CUT,sign)+.105*sign,margin(G_CUT,sign)+.329*sign))
        rect(s,"joint",g0,G_CUT-.972,qlevel(G_CUT)+.714,g1,G_CUT+.091,
             over_bench(G_CUT)-.232)
    if not well and y>G_CUT:
        q0=qlevel(a+.001)
        q1=qlevel(b-.001)
        # Five sockets evident on each side of the opening in the
        # ramp pavement. Recess the actual face at these stations.
        cuts=(1.292,2.411,3.193,3.708,4.202) if sign<0 else (1.572,2.608,3.311,3.912,4.513)
        arr=[a,b]
        for i,delta in enumerate(cuts):
            w=.187 if i==1 else .101
            for stop in (GALLERY-delta-w,GALLERY-delta+w):
                if a<stop<b:arr.append(stop)
        arr.sort()
        for c,d in zip(arr,arr[1:]):
            if d-c<.002:continue
            t0=over_bench(c)-.573
            t1=over_bench(d)-.573
            f=qlevel(c)
            k=qlevel(d)
            if min(t0-f,t1-k)<.018:continue
            for i,dist in enumerate(cuts):
                if abs((c+d)/2-GALLERY+dist)<(.187 if i==1 else .101):
                    u=.291 if i in (1,4) else .212
                    upright(s,"deep",r,sign,margin(c,sign)+.114*sign,
                            margin(d,sign)+.114*sign,c,d,t0-u-.041,t1-u-.041,t0,t1,
                            .137,.014,.05)
                    t0-=u
                    t1-=u
            upright(s,key,r,sign,margin(c,sign),margin(d,sign),c,d,f-.037,k-.037,t0,t1,
                    .241,.007,.111)
        if min(z0-q0,z1-q1)>.01:
            wedge(s,"joint",g,j,a,b,q0-.105,q1-.105,z0+.049,z1+.049)

def great_pavement(root,sign):
    r=[7258+sign*2911]
    s=skin()
    ties=(223.7,263.8,912.4,1087.,1186.5,1454.6,1815.5)
    marks=[mix(GALLERY,G_END,t/1883.6) for t in ties]
    marks[-1]=GREAT_STEP
    for u,v in zip(marks,marks[1:]):
        cuts=edges(v,u,2.10,r,.259)
        for a,b in zip(cuts,cuts[1:]):
            floor_stone(s,r,sign,a,b,b==G_CUT)
    # Small corner of the great step projects through the ramp beds.
    stops=[GREAT_STEP+(.008 if sign==1 else .011),G_CUT,GALLERY-49*INCH,
           GALLERY-21.8*INCH,GALLERY]
    slots=[]
    for i,y in enumerate(gallery_stations()):
        w=(23.32 if i%2==0 else 20.51)*INCH*.448
        stops.extend((y-w,y+w))
        slots.append((y-w,y+w))
    stops.sort()
    for a,b in zip(stops,stops[1:]):
        y=(a+b)*.5
        bench_segment(s,r,sign,a,b,any(l<y<h for l,h in slots))
    finish(s,"grand-bench-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           ramp_slots=len(slots),ramp_width=.518,slot_width=.14,slot_depth=.18)

def gallery_stone(s,r,key,sign,i,a,b,left,right,offset=0.,wear=.014,spacing=.119):
    # Inclination of each face follows the gallery, retaining the
    # angular break at the third lap and its separate rough groove.
    p=gallery_face(a,i,sign)+sign*offset
    q=gallery_face(b,i,sign)+sign*offset
    z0=aisle(a)+left
    z1=aisle(b)+left
    t0=aisle(a)+right
    t1=aisle(b)+right
    if i==7:
        t0=ceiling_line(a)+.084
        t1=ceiling_line(b)+.084
    upright(s,key,r,sign,p,q,a+.0005,b-.0005,z0+.0005,z1+.0005,t0,t1,.528,
            wear,spacing)
    l,h=sorted((p+sign*.324,q+sign*.641))
    wedge(s,"crumb",l,h,a-.019,b+.011,z0-.009,z1-.011,t0+.012,t1+.01)

def ramp_chiseled(s,r,sign,y,number):
    # Vertical plugs, distinct from the longer sloping cuts. Signed
    # depth is applied to the front only, leaving a full solid behind.
    a=y-.329
    b=y+.329
    z=over_bench(y)
    material=hue(r,"salt")
    left=y-.164
    right=y+.159
    low=z-.089
    high=z+.511
    for j,(u,v) in enumerate(((a,left),(left,right),(right,b))):
        x=gallery_face(u,0,sign)
        q=gallery_face(v,0,sign)
        if j==1:
            # Inserted limestone, sometimes set back from the wall.
            bottom=low
            upper=high
            key=pick(r,("tura4","salt5","salt4","tura6","salt6","salt7"))
            inset=sample(r,.002,.016)
            if number in (6,15,22):inset=.048
            upright(s,material,r,sign,x,q,u,v,high,high,
                    aisle(u)+1.457,aisle(v)+1.457,.539,.009,.069)
            upright(s,"joint",r,sign,x+.143*sign,q+.143*sign,u-.008,v+.008,
                    z-.396,z-.396,high+.195,high+.195,.368,.015,.062)
        else:
            key=material
            inset=.0
            bottom=None
            upper=None
        first=len(s["v"])
        upright(s,key,r,sign,x+sign*inset,q+sign*inset,u+.001,v-.001,
                bottom if j==1 else over_bench(u)-.227,
                bottom if j==1 else over_bench(v)-.227,
                upper if j==1 else aisle(u)+1.457,
                upper if j==1 else aisle(v)+1.457,.521,.013,.024)
        # Rough trapezoidal cut across the infill, following the slope.
        for k in range(first,len(s["v"])):
            m,t,h=s["v"][k]
            if abs(m-x)>.134:continue
            delta=h-over_bench(t)
            rate=limit((delta-.066)*7.6)
            width=.322-.065*rate
            hollow1=limit((width-abs(t-y)+.006*sin(h*71.7))/.039)
            hollow1*=limit(min(delta-.051,.246-delta)/.046)
            depth=.036+.014*cos(114*t+2*h)+.011*sin(96*h+37*t)
            s["v"][k]=(m+sign*depth*hollow1,t,h)
    p=gallery_face(y,0,sign)
    m,t=sorted((p+.249*sign,p+.663*sign))
    wedge(s,"crumb",m,t,a-.041,b+.049,over_bench(a)-.124,
          over_bench(b)-.133,aisle(a)+1.543,aisle(b)+1.542)

def gallery_patches(root,sign):
    r=[98141+9487*sign]
    s=skin()
    a=G_SOUTH[0]-.055
    b=G_NORTH[0]+.067
    stations=gallery_stations()[2:][::-1]
    last=a
    for j,y in enumerate(stations):
        edge=y-.329
        gallery_stone(s,r,hue(r,"salt"),sign,0,last,edge,G_BENCH-.154,1.457,0.,.009,.103)
        ramp_chiseled(s,r,sign,y,27-j)
        last=y+.329
    for e in (GALLERY-49*INCH,GALLERY-21.8*INCH,b):
        well=sign<0 and e==GALLERY-21.8*INCH
        gallery_stone(s,r,hue(r,"salt"),sign,0,last,e,G_BENCH-.169 if not well else .37,
                      1.457,0.,.009,.107)
        last=e
    # Continue down to the Great Step, clear the two ramps.
    gallery_stone(s,r,hue(r,"salt"),sign,0,a,GREAT_STEP+.017,-.222,G_BENCH-.149)
    marks=edges(a,b,3.607,r,.431)
    for u,v in zip(marks,marks[1:]):
        gallery_stone(s,r,hue(r,"salt"),sign,0,u,v,1.457,G_HEIGHTS[1],0.,.012)
    finish(s,"gallery-recesses-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           infill_count=25,first_niche=3,last_niche=27)

def gallery_laps(root,sign):
    r=[8219+371*sign]
    s=skin()
    for i in range(1,8):
        a=G_SOUTH[i]-.009
        b=G_NORTH[i]+.014
        if i==7 and sign==1:
            a=G_DAV
        marks=edges(a,b,2.996,r,.491)
        low=G_HEIGHTS[i]
        top=G_HEIGHTS[i+1]
        for u,v in zip(marks,marks[1:]):
            key=hue(r,"salt")
            if i==3:
                # 172.1 to 179 inches above floor, measured vertically.
                x=172.1*INCH
                y=179.*INCH
                depth=.8*INCH if sign<0 else .6*INCH
                gallery_stone(s,r,key,sign,i,u,v,low,x,0.,.009,.087)
                gallery_stone(s,r,"salt7",sign,i,u,v,x,y,depth,.011,.043)
                gallery_stone(s,r,key,sign,i,u,v,y,top,0.,.012)
            else:
                gallery_stone(s,r,key,sign,i,u,v,low,top,0.,.012)
            # Preserve continuous stone backing across each angle
            # and at the intersection with the end corbels.
            p=gallery_face(u,i,sign)
            q=gallery_face(v,i,sign)
            g,j=sorted((p+.159*sign,q+.317*sign))
            wedge(s,"joint",g,j,u-.037,v+.037,aisle(u)+low-.021,
                  aisle(v)+low-.021,aisle(u)+top+.019,aisle(v)+top+.019)
    finish(s,"seven-overlaps-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           overlaps=7,third_lap=166.2*INCH,lower_slot=172.1*INCH,upper_slot=179*INCH)

def cap_beams(root,sign):
    s=skin()
    r=[54272]
    start=G_SOUTH[7]
    end=G_NORTH[7]
    # The first joint is only 14.5 inches from the south end.
    # Further joint stations, beyond the first two, are approximate.
    ang=28.18333*pi/180.
    tilt=sin(ang)/cos(ang)
    points=[start,start+14.5*INCH,start+(14.5+47.4)*INCH]
    points.extend(edges(points[-1],end,52.2*.896*INCH,r,.177)[1:])
    for i,(a,b) in enumerate(zip(points,points[1:])):
        x=axis(a)
        t=axis(b)
        l,h=sorted((x,x+sign*1.193))
        u,v=sorted((t,t+sign*1.193))
        f=ceiling_line(b)
        e=f+tilt*(b-a)
        key=hue(r,"salt")
        flag_course(s,key,r,l,u,h,v,a+.00073,b-.00073,e,f,True,.591,.011,.097)
        wedge(s,"crumb",min(l,u),max(h,v),a-.004,b+.004,e+.14,f+.14,e+.714,f+.714)
    finish(s,"gallery-ratchet-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           measured_angle=28.18333,roof_plates=len(points)-1)

def step_level(x,y):
    return mix(GSTEP,1693.2*INCH,limit(y/G_END))-.0123*(x-ANTE)

def upper_step(root,sign):
    r=[7524]
    s=skin()
    x=axis(GREAT_STEP)
    delta=sign*1.052
    # No. 28 is on the horizontal step adjacent to the south wall.
    spans=((0.,.894),( .894,1.041),(1.041,1.172))
    for n,(g,h) in enumerate(spans):
        lo,hi=sorted((x+sign*g,x+sign*h))
        bounds=[G_END,G_END+.535,GREAT_STEP] if n==1 else [G_END,GREAT_STEP]
        for a,b in zip(bounds,bounds[1:]):
            drop=.178 if n==1 and a==G_END else 0.
            pts=[(u,v,step_level(u,v)-drop) for u,v in ((lo,a),(hi,a),(hi,b),(lo,b))]
            start=len(s["v"])
            hewn(s,"tura6",r,pts,.452,.009,.042)
            for k in range(start,len(s["v"])):
                p,q,t=s["v"][k]
                # Wear and a discoloured repair at the lip of the step.
                depth=exp(-48*q*q-4.26*(p-x)**2)
                if q>-.21 and t>GSTEP-.15:
                    s["v"][k]=(p,q-.038*depth,t-.048*depth)
    lo,hi=sorted((x,x+delta))
    z=aisle(GREAT_STEP)
    wedge(s,"crumb",lo,hi,G_END-.013,GREAT_STEP-.116,
          z-.462,z-.46,GSTEP-.262,GSTEP-.218)
    chamber_front(s,r,"salt4",-1,GREAT_STEP,lo,hi,z-.076,GSTEP-.104,.351,.02,.052)
    finish(s,"great-step-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           step_north=GREAT_STEP,step_top=GSTEP,step_face=GSTEP-z,upper_slots=1)

def traveller_step(s,r,sign):
    # Museum access, a separate layer from the stonework.
    plank_run(s,r,"bench",G_CUT-1.028,GALLERY-.037,.44,.306,offset=sign*.791)
    # Two lower rises lead to the bench along the flanks of the open run.
    for i in range(2):
        y=GALLERY-.173-.214*i
        x=axis(y)+sign*.407
        z=qlevel(y)+.196*(i+1)
        box(s,"oak",(x,y,z),(.246,.229,.047),bevel=.008)
        for d in (-1,1):
            box(s,"walk",(x+d*.094,y,z-.082-.099*i),(.03,.211,.169+.201*i),bevel=.004)
    for high in (False,True):
        if high:
            a=1.202
            b=G_CUT-.812
            pos=sign*.401
        else:
            a=G_CUT-.556
            b=GALLERY-.423
            pos=sign*.515
        # Bronzed clips anchor painted steel posts and a turned rail.
        marks=edges(a,b,1.453 if high else 1.218,r,.092)
        for i,y in enumerate(marks):
            x=axis(y)+pos
            z=(aisle(y) if high else over_bench(y))+(.879 if high else .851)
            f=(aisle(y) if high else over_bench(y))-(.069 if high else .123)
            if i:
                t=marks[i-1]
                v=(aisle(t) if high else over_bench(t))+(.879 if high else .851)
                start=axis(t)+pos
                rod(s,"rail",(start,t,v),(x,y,z),.035,16)
                rod(s,"bronze",(start,t,v-.034),(x,y,z-.034),.012,9)
                rod(s,"bronze",(x,y-.016,z+.0079),(x,y+.016,z-.0079),.036,14)
            rod(s,"white",(x,y,f),(x,y,z-.021),.016,11)
            j=(aisle(y) if high else over_bench(y))+(.218 if high else -.115)
            if high:
                rod(s,"white",(x,y,j),(x+sign*.177,y,j),.014,10)
                rod(s,"ivory",(x+sign*.117,y,j),(x+sign*.16,y,j),.032,12)
            else:
                rod(s,"white",(x,y,f),(x+sign*.088,y,f),.017,10)
                rod(s,"ivory",(x+sign*.027,y,f),(x+sign*.061,y,f),.033,12)
            box(s,"brass-trim",(x,y,z-.033),(.038,.076,.013),bevel=.004)
            if not high and i in (0,len(marks)-1):
                pipe(s,"rail",[(x,y,z),(x+sign*.085,y,z+.077),(x+sign*.483,y,z+.077)],.019,12)
                rod(s,"iron",(x+sign*.458,y,z+.077),(x+sign*.546,y,z+.077),.038,10)
            if not high and i in (1,3):
                pipe(s,"iron",[(x,y-.286,f-.107),(x-sign*.143,y-.286,f-.107),
                               (x-sign*.143,y-.031,f-.107),(x,y-.031,f-.107)],.011,9)
    # Return to the end of the passage beside the great step.
    x=ANTE+sign*.423
    rail=[(axis(1.204)+sign*.398,1.204,aisle(1.204)+.879),
          (x,.018,GSTEP+.866),(x,-.457,GSTEP+.887),(x,-1.219,GSTEP+.728),
          (x,-1.432,GSTEP+.647)]
    pipe(s,"rail",rail,.036,16)
    for x,y,z in rail[1:]:
        rod(s,"white",(x,y,GSTEP-.047),(x,y,z-.022),.018,12)
        rod(s,"bronze",(x,y,GSTEP-.019),(x,y,GSTEP+.017),.048,12)

def gallery_boardwalk(root):
    s=skin()
    r=[88371]
    plank_run(s,r,"aisle",1.168,G_CUT-.729,.644,.298)
    for sign in (-1,1):traveller_step(s,r,sign)
    # The viewing route leaves both inclined benches at the top of
    # the large interruption in the paving. Modern steps at both ends.
    for i in range(8):
        y=1.164-.152*i
        x=axis(y)
        z=mix(aisle(1.206)+.06,GSTEP,(i+1)/8)
        box(s,"walk",(x,y,z-.028),(.733,.177,.057),bevel=.006)
        box(s,"beech",(x,y+.078,z-.102),(.739,.025,.188),bevel=.005)
        box(s,"bronze",(x,y+.073,z-.004),(.699,.011,.01))
        for k in (-1,1):
            rod(s,"shoes",(x+k*.27,y,z-.012),(x+k*.27,y,z+.0014),.007,9)
    # Dressed stepping stone at the top of the open trench, flanked
    # by two runs of boards. Keep a clear view down the horizontal way.
    y=G_CUT
    for i in (-1,1):
        x=axis(y)+i*.525
        rod(s,"white",(x,y-.507,over_bench(y-.507)-.071),(x,y-.507,over_bench(y-.507)+.811),.014,12)
        rod(s,"rail",(x,y-.507,over_bench(y-.507)+.813),
                     (x,y-.031,over_bench(y-.031)+.872),.031,12)
    # Low uplights along the ramps, independent of review lights.
    for i in range(11):
        y=3.213+2.962*i
        sign=1 if i%2 else -1
        x=axis(y)+sign*.733
        z=over_bench(y)
        for u in (-.296,.296):
            h=over_bench(y+u)
            box(s,"ivory",(x,y+u,h+.059),(.091,.07,.103),bevel=.007,tilt=-.459)
        rod(s,"fixture",(x,y-.316,z+.236),(x,y+.316,z-.078),.032,14)
        beam(s,"ivory",(x,y-.332,z+.201),(x,y+.332,z-.127),.098,.029)
    y=GALLERY-.183
    box(s,"iron",(DOOR,y,25.05),(1.453,.132,.173),bevel=.014)
    box(s,"fixture",(DOOR,y-.031,24.96),(1.399,.066,.017),bevel=.007)
    finish(s,"grand-gallery-handrails",root,display_layer="tools")

def port_floor(y):
    points=((KN,1692.),(-260.1*INCH,1691.9),(AS,1691.88),(-173.8*INCH,1692.3),
            (-126.6*INCH,1692.65),(AN,1692.71),(G_END,1693.2))
    for (a,v),(b,w) in zip(points,points[1:]):
        if y<=b:return mix(v,w,(y-a)/(b-a))*INCH
    return 1693.2*INCH

def vestibule(root,sign):
    s=skin()
    r=[16443+873*sign]
    x0,x1=split_limits(ANTE,.689,sign)
    # Pavement is independent of the wall blocks. The first and last
    # granite thresholds do not align with the joints above them.
    ties=(KN,-260.1*INCH,-173.8*INCH,-126.6*INCH,G_END)
    for i,(a,b) in enumerate(zip(ties,ties[1:])):
        stone=hue(r,"aswan" if i<3 else "tura")
        u,v=port_floor(a),port_floor(b)
        flag_course(s,stone,r,x0,x0,x1,x1,a+.001,b-.001,u,v,False,.549,.004,.072)
        wedge(s,"joint",x0,x1,a-.016,b+.012,u-.644,v-.644,u-.214,v-.214)
    for a,b,name,n in ((KN,AS,"aswan",2),(AN,G_END,"salt",2)):
        marks=edges(a,b,(b-a)/n,r,.143)
        for i,(u,v) in enumerate(zip(marks,marks[1:])):
            p,q=port_floor(u),port_floor(v)
            high=ALINTEL if a==AN else ASTONE+PORTH
            xx=ANTE+sign*.52
            wear=.012 if a==AN else .006
            chamber_side(s,r,hue(r,name),sign,xx,u+.001,v-.001,min(p,q)-.064,
                         high+.023,.831,wear,.086)
        l=a+.038 if a==AN else a-.014
        h=b-.131 if b==AS else b-.039
        flag_course(s,hue(r,name),r,x0,x0,x1,x1,l,h,high,high,True,.683,wear,.081)
        wedge(s,hue(r,name),x0,x1,l+.016,h-.012,high+.131,high+.129,high+.727,high+.725)
    # Manually worked northern face above the low opening.
    lo,hi=split_limits(ANTE,.854,sign)
    for h,t in ((ALINTEL,ASTONE+2.481),(ASTONE+2.481,AROOF+.092)):
        chamber_front(s,r,hue(r,"salt"),1,AN,lo,hi,h,t,.491,.014,.069)
    # The ceiling has a small step on the centre slab.
    for i,(u,v,z) in enumerate(((AS,AS+1.142,1841.96), (AS+1.142,AS+2.168,1841.63),
                                (AS+2.168,AN,1841.98))):
        flag_course(s,hue(r,"tura"),r,lo,lo,hi,hi,u+.0008,v-.0006,z*INCH,z*INCH,
                    True,.543,.006,.093)
        rect(s,"joint",lo,u-.032,z*INCH+.19,hi,v+.005,z*INCH+.562)
    finish(s,"ante-pavement-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           length=AN-AS,upper_width=65*INCH,upper_elevation=AROOF)

def gate_panel(s,r,sign):
    # Individual on-site joints in the vertical granite panelling
    # combine with the three missing leaf positions scaled from Tav. 7.
    outer=ANTE+sign*.8255
    inner=ANTE+sign*.523
    slot=ANTE+sign*.612
    top=ASTONE+(2.849 if sign<0 else 2.617)
    material=pick(r,("aswan0","aswan4","aswan2"))
    lines=(AS,AS+.546,AS+.697,AS+1.239,AS+1.386,AS+1.934,
           A_REAR,A_FRONT,AN)
    for i,(a,b) in enumerate(zip(lines,lines[1:])):
        if i in (0,2,4):
            x=slot
        else:x=inner
        if i==7:
            chamber_side(s,r,"tura2",sign,x,a,b,ASTONE-.042,top,.592,.012,.07)
            continue
        if i==6:
            chamber_side(s,r,material,sign,x,a,b,ASTONE-.038,ALINTEL,
                         .433,.006,.062)
            x=ANTE+sign*.619
            low=ALINTEL
        else:
            low=ASTONE-.081
        if sign==1:
            chamber_side(s,r,material,sign,x,a,b,low,top,.472,.006,.083)
        else:
            p,q=sorted((x,outer))
            # Separate half-round sockets open into the west shelf.
            stations=edges(a,b,.112,r,.041)
            if i in (0,2,4):
                y=(a+b)*.5+.014
                stations=[a]+[y+.216*sin(j*pi/44) for j in range(-22,23)]+[b]
            for j,(u,v) in enumerate(zip(stations,stations[1:])):
                t0=top
                t1=top
                if i in (0,2,4):
                    t0-=sqrt(max(0,.216**2-(u-y)**2))
                    t1-=sqrt(max(0,.216**2-(v-y)**2))
                wedge(s,material,p-.148,q,u,v,low,low,t0,t1)
        if i in (1,3,5):
            for end,d in ((a,1),(b,-1)):
                p,q=sorted((x,x+sign*.098))
                chamber_front(s,r,material,d,end,p+.001,q-.001,
                              ASTONE-.061,top-.002,.048,.004,.073)
        a0,b0=sorted((outer,outer+.583*sign))
        rect(s,"aswan6",a0-.002,a-.002,low,b0+.001,b+.003,top-.223)
        if sign<0:
            chamber_side(s,r,"aswan7",sign,outer-.023,a,b,top-.326,top+.016,
                         .268,.012,.065)
    for i,(u,v) in enumerate(((AS,AS+1.09),(AS+1.09,AS+2.147),(AS+2.147,AN))):
        k="tura3" if i==2 else hue(r,"aswan")
        chamber_side(s,r,k,sign,outer,u+.0008,v,top,AROOF+.065,.473,.006,.088)
        if sign<0 and i==1:
            # Untrimmed edges left on the block above the three hollows.
            rect(s,"aswan1",outer-.034,u,top,outer+.029,u+.052,AROOF,.003)
            rect(s,"aswan1",outer-.033,u,top,outer+.011,v,top+.103,.002)
    if sign==1:
        for n in range(2):
            t=AS+.093+.055*n
            beam(s,"seam",(slot-.001,t,ASTONE+1.327),
                 (slot-.001,t+.023,ASTONE+2.222),.008,.009,(1,0,0))

def descending_grooves(s,r,sign):
    # Four true, semi-round vertical grooves. Their cuts get shallow
    # over the passage soffit (Petrie 49). Splay and chipped corners
    # are interpolated between the surviving measurements.
    mid=(.132,.399)
    zs=(0.,.021,.058,.091,.127,.153,.178,.205,.254,.404,
        .603,.844,1.144,1.398,1.587,1.744,1.94,2.141,2.393,2.571,2.761)
    z=ASTONE+PORTH
    xx=[0.]
    for x in mid:
        xx.extend(x+.061*sin(i*pi/52) for i in range(-26,27))
    xx.extend((.524,.6,.738,.828,.905))
    xx=sorted(ANTE+q*sign for q in xx)
    polys=[]
    for h in zs:
        edge=[]
        for u in xx:
            dx=min(abs(abs(u-ANTE)-cx) for cx in mid)
            amp=sqrt(max(0,1.-(dx/.061)**2))
            fade=limit((h-.06)/.155)
            taper=fade*fade*(3-2*fade)
            knock=.027*exp(-h*12)*amp
            y=AS-.071*taper*amp+.0023*cos(41*u+4*h)-knock
            hh=h+.015*amp*exp(-12*h)+sample(r,-.0018,.0018)
            edge.append((u,y,z+hh))
        polys.append(edge)
    key=hue(r,"aswan")
    for i,(a,b) in enumerate(zip(polys,polys[1:])):
        base=len(s["v"])
        s["v"].extend(a)
        s["v"].extend(b)
        k=len(a)
        for j in range(k-1):
            u=base+j
            face(s,key,[u,u+k,u+k+1,u+1],True)
        for end,d in ((0,-1),(-1,1)):
            p,q=a[end],b[end]
            solid(s,key,[p,q,(q[0],AS-.336,q[2]),(p[0],AS-.336,p[2])][::-d])
    for row,d in ((polys[0],-1),(polys[-1],1)):
        for p,q in zip(row,row[1:]):
            solid(s,key,[p,q,(q[0],AS-.336,q[2]),(p[0],AS-.336,p[2])][::-d])
    rect(s,"aswan2",xx[0],AS-.664,z+.036,xx[-1],AS-.174,AROOF+.124)

def granite_leaf(root,sign):
    s=skin()
    r=[4843+sign*27]
    # Rough two-piece cross wall. The central face is dressed away
    # from the side ledges, leaving a shallow boss on the north face.
    a,b=split_limits(ANTE,.608,sign)
    front=ANOSE-.016
    z=ALINTEL
    seam=ASTONE+1.731
    h=ASTONE+2.382
    for j,(l,t) in enumerate(((z,seam),(seam+.001,h))):
        key="aswan0" if j else "aswan4"
        # A full set of transverse profiles retains the irregular upper
        # face on both edges, including the fall into the two grooves.
        rows=[]
        for i in range(44):
            x=mix(a,b,i/43)
            offset=abs(x-ANTE)
            ledge=limit((offset-.511)/.016)
            f=front+.025*ledge+.0039*sin(18*x)
            h1=.041*sin(6*x)+.011*cos(27*x)-.094*ledge+sample(r,-.012,.012) if j else 0.
            row=[(x,ABACK+.009,l+.001),(x,f-.008,l+.001),(x,f,l+.014)]
            for m in range(1,17):
                v=m/17
                u=f+.0022*cos(17*x+4*v)+sample(r,-.0014,.0015)
                row.append((x,u,mix(l,t+h1,v)))
            for m in range(17):
                y=mix(f-.006,ABACK+.009,m/16)
                top=t+h1
                if j:top+=.026*sin(3*y+5*x)+sample(r,-.008,.007)
                row.append((x,y,top))
            row.extend(((x,ABACK,t+h1-.048),(x,ABACK,l+.013)))
            rows.append(row)
        loft(s,key,rows,smooth=True,caps=True)
    rect(s,"aswan6",a,ABACK+.066,seam-.05,b,ANOSE-.064,seam+.045)
    if sign<0:
        # Asymmetric lifting lug, around five inches across the face.
        x=ANTE-.022
        z=ASTONE+1.927
        rows=[]
        for dx,w,h in ((-.016,.098,.076),(.011,.08,.059),(.026,.064,.043),(.027,.051,.037)):
            pts=[]
            for j in range(36):
                t=tau*j/36
                f=sample(r,.939,1.063)
                pts.append((x+w*f*cos(t),front+dx+sample(r,-.002,.002),z-h*f*sin(t)))
            rows.append(pts)
        loft(s,"aswan0",rows,smooth=True,caps=True)
    finish(s,"granite-leaf-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           depth=front-ABACK,underside=ALINTEL)

def petrie_offsets():
    # Section 59. Offsets from the mean planes in .01 inch. Letters
    # ordered south to north, west to east. Surviving vertical readings
    # run down from the last unbroken level. Missing values use the
    # nearest surviving contour. Worn arrises modelled separately.
    return (
        # West outside
        ((10,12,14,17,20,21),
         (8,7,8,10,10,10),
         (8,14,12,10,9,9),
         (4,5,9,9,9,0),
         (2,3,1,1,6,2,-6),
         (-4,-1,-7,-2,-4,-8),
         (1,-5,-13,-8,-9,-9),
         (1,-6,-14,-11,-10,-8),
         (0,-8,-16,-13,-14,-6),
         (-1,-10,-14,-13,-12,-2),
         (-3,-12,-15,-13,-11,2),
         (-1,-1,-8,-12,-10,-7,10),
         (-3,0,-5,-8,-6,0,17),
         (1,3,1,0,8,26),
         (-1,5,1,3,12,31)),
        # East outside
        ((-13,-12,-12,-9),
         (-11,-11,-12,-9),
         (-8,-7,-8,-8,-7),
         (-7,-6,-5,-7,-7,-4),
         (-5,-5,-4,-5,-4,0),
         (-4,-3,-3,-3,-4,1),
         (-3,-2,0,-2,-1,1),
         (0,0,1,1,1,2),
         (1,0,1,1,1,3),
         (2,2,3,2,2,4),
         (5,4,2,2,2,3,5),
         (8,7,5,5,6,7,8),
         (9,7,5,5,6,7,8),
         (9,7,4,5,5,7,5),
         (9,7,8,8,8,6)),
        # North outside
        ((35,16,13,5,-3,-6),
         (39,31,9,-2,2,-3,-12),
         (35,29,3,-14,-10,-3,-20),
         (21,-2,-21,-17,-9,-36),
         (21,1,-15,-9,-8,-27),
         (21,20,7,-6,-2,-4,-4),
         (18,13,2,3,2,13)),
        # South outside
        ((-12,-12,-21,-25,-27,-22),
         (-7,-12,-24,-27,-30,-32),
         (1,-9,-16,-21,-10,-16),
         (2,-4,-11,-15,-14,-13),
         (7,3,-2,1,-4,-2),
         (24,22,22,22,26,29),
         (34,34,37,40,47,54)),
        # West inside
        ((3,-1,1,-1,4,19),
         (5,1,-1,-2,-1,14),
         (1,-3,0,-2,-3,8),
         (5,3,1,0,-2,-5),
         (10,4,3,-1,-11,-19),
         (11,4,0,-11,-22,-27),
         (12,3,-5,-17,-28,-33),
         (14,5,-5,-16,-27,-34),
         (16,10,-1,-12,-18,-24),
         (15,12,8,-2,-7,-7),
         (13,10,-1,-4,-7,-8),
         (12,9,10,10,-10,7),
         (12,8,12,7,4,6)),
        # East inside
        ((-5,-5,-4,-6,-6,0),
         (1,1,2,1,1,3),
         (2,2,4,3,1,2),
         (7,4,4,3,2,1),
         (7,6,3,5,6,5),
         (7,7,-1,1,10,10),
         (4,2,-6,-7,-2,-2),
         (2,4,-5,-11,-12,-10),
         (2,4,-4,-11,-16,-8),
         (3,4,1,-3,-9,3),
         (-12,2,0,-3,-5,6),
         (-1,-1,0,-1,-2,5),
         (1,-1,-2,0,-1,4)),
        # North inside
        ((0,0,0,-3,1,20),
         (-7,-8,-2,-3,1,16),
         (1,-3,0,-1,-1,18),
         (2,-6,-1,1,-1,10),
         (4,-8,-5,-1,2,0)),
        # South inside
        ((3,-5,-4,1,-5,11),
         (0,-5,-3,0,1,13),
         (-1,-4,-1,2,4,24),
         (-2,-5,-1,2,4,23),
         (-10,-9,-5,-4,2,17)),
        # Inner floor (G at zeta transcribed as +19, queried in print)
        ((-1,-8,-5,12,2),
         (-3,-5,-6,-9,5),
         (5,-3,-4,9,3),
         (0,-18,-1,-6,2),
         (-4,-5,2,6,5),
         (1,0,2,-13,19),
         (8,-2,2,-2,2),
         (5,1,0,-1,1),
         (1,-5,-2,-2,11),
         (10,-2,0,1,-4),
         (9,5,1,0,1),
         (11,1,-2,-15,-5),
         (4,0,7,-12,0)),
        # Underside (C-N, complete rows)
        ((15,20,22,17,17,7,8),
         (15,15,22,21,12,12,5),
         (17,16,19,17,9,4,4),
         (13,9,8,3,1,-2,-7),
         (12,14,8,-3,-8,-6,-5),
         (16,4,-2,-4,-1,-7,-8),
         (11,6,1,-6,-11,-12,-13),
         (5,-1,-4,-11,-13,-8,-12),
         (1,-11,-9,-16,-25,-17,-10),
         (-7,-3,-18,-15,-12,-12,-14),
         (9,4,-4,-9,-10,-20,-15)),
    )

def coffer_weight(knots,h):
    # Return a pair of bounding samples and the fractional distance.
    for i,(a,b) in enumerate(zip(knots,knots[1:])):
        if h<=b:return i,limit((h-a)/(b-a))
    return len(knots)-2,1.

def coffer_grid():
    x=(2.91,6.82,12.82,18.82,24.82,30.82,35.565)
    y=(2.945,)+tuple(8.89+6*i for i in range(13))+(86.785,)
    z=(4.89,10.89,16.89,22.89,28.89,34.89,40.89)
    inside=(7.89,10.89,16.89,22.89,28.89,34.89)
    k=petrie_offsets()
    knots=[]
    for i,patch in enumerate(k):
        if i==8:p,q=y[1:-1],x[1:-1]
        elif i==9:p,q=y[2:-2],x
        else:
            p=y if i%4<2 else x
            q=z
            if i>3:
                p=p[1:-1]
                q=inside
        knots.append((p,q,patch if i>=8 else [v[::-1] for v in patch]))
    return knots

def plane_loss(knots,i,u,v):
    p,q,table=knots[i]
    j,t=coffer_weight(p,u)
    k,f=coffer_weight(q,v)
    left=table[j]
    right=table[j+1]
    a=mix(left[min(k,len(left)-1)],left[min(k+1,len(left)-1)],f)
    b=mix(right[min(k,len(right)-1)],right[min(k+1,len(right)-1)],f)
    return .01*mix(a,b,t)

def coffer_cap(u,v):
    # Damage contour at the east face, viewed from the doorway.
    # Independent of the sub-centimetre errors in the mean planes.
    t=limit((u-22.7)/13.2)
    t=t*t*(3-2*t)
    east=((0.,6.782),(2.8,5.676),(4.17,6.28),(5.38,11.06),
          (6.16,13.32),(7.25,12.19),(8.32,11.44),(12.,9.14),
          (15.68,8.24),(19.,6.41),(21.4,5.79),(23.84,5.99),
          (29.,5.01),(33.32,4.58),(39.19,3.08),(45.39,2.92),
          (53.,1.58),(58.93,1.001),(67.,.84),(74.7,.551),
          (82.4,.247),(87.,.19),(89.62,.761))
    loss=0.
    for (a,g),(b,k) in zip(east,east[1:]):
        if v<=b:
            loss=mix(g,k,limit((v-a)/(b-a)))
            break
    d=limit(min(v-3.381,86.224-v)*4.6)*limit((9.31-u)*3.5)
    lost=.27+.26*cos(.304*u+.5*v)+.129*sin(2.84*v+u*1.7)
    return t*loss+(1-t)*(.237+lost)+d*(1.7-lost-.237)

def surface_point(fields,r,x,y,z,interior,erosion,edge):
    # Keep mean-plane offsets distinct from local weathering and the
    # actual 13 minute skew of the end faces in plan.
    w=0 if not interior else 4
    a=plane_loss(fields,w if x<19.25 else w+1,y,z)
    b=plane_loss(fields,w+3 if y<44.81 else w+2,x,z)
    sx=-1 if x<19.25 else 1
    sy=-1 if y<44.81 else 1
    sign=-1 if interior else 1
    side=38.50 if sx>0 else 0.
    end=89.62 if sy>0 else 0.
    d=abs(x-side)
    e=abs(y-end)
    xd=abs(d-(5.87 if sx>0 else 5.82)) if interior else d
    yd=abs(e-(5.67 if sy>0 else 5.89)) if interior else e
    fx=limit(1-xd/(.613 if interior else 1.231))
    fy=limit(1-yd/(.612 if interior else 1.231))
    rim=(.338+.147*sin(1.431*z)+.238*cos(z*2.313)+.064*sin(3.84*z))
    if not interior and sx==1 and sy<0:
        rim+=.633+.56*sin(z*.53)
        rim+=limit((8.-z)*.47)*limit(z*.412)*.691
        rim=mix(.749,rim,limit(z*.729))
    fx2=limit(1-xd/1.38)
    fy2=limit(1-yd/1.38)
    scale=.013+.077*edge+.069*erosion
    loss=sample(r,-scale,scale)
    a1=sign*sx*(a*fx-rim*fx2*fy2+loss*(.124+.878*fx))
    b1=sign*sy*(b*fy-rim*fx2*fy2+loss*(.116+.884*fy))
    # Faint north saw runout and the surviving tubular cut, east inside.
    if not interior and sy>0 and sx<0:
        b1-=.094*exp(-.311*(x-4.81)**2-4.2*(z-23.16)**2)*fy
    if interior and sx>0:
        s=limit((1.48-abs(y-37.66))*4.68)
        a1+=.103*s*exp(-2.89*(z-32.57+.119*(y-37.66))**2)*fx
    h=sample(r,-.61,.427)*scale
    return ((x+a1)*INCH,(y+b1+.003782*x)*INCH,(z+h)*INCH)

def trace_ring(nx,ny):
    ring=[]
    for i in range(nx):ring.append((i/nx,0.))
    for i in range(ny):ring.append((1.,i/ny))
    for i in range(nx):ring.append((1.-i/nx,1.))
    for i in range(ny):ring.append((0.,1.-i/ny))
    return ring

def coffer_rings(fields,r,nx,ny):
    ring=trace_ring(nx,ny)
    rows=[]
    wear=((0.,.474,.008),(.278,.177,.007),(.739,.086,.016),(1.224,.023,.028))
    # Several parallel, longitudinal profiles join the broken top edge
    # to the original rebate and the deep inner walls.
    for i in range(44):
        row=[]
        for u,v in ring:
            t=i/43
            x=38.50*u
            y=89.62*v
            damage=coffer_cap(x,y)
            top=41.31-damage
            z=mix(1.22,top-1.18,t)
            offset=.0
            if i<4:z,offset,unused=wear[i]
            elif i<43:z=mix(1.22,top-1.18,(i-3)/40)
            if i>39:offset=.037*(i-39)
            z+=sample(r,-.128,.128) if 3<i<42 else 0.
            x=mix(offset,38.5-offset,u)
            y=mix(offset,89.62-offset,v)
            row.append(surface_point(fields,r,x,y,z,False,t**9*min(1,damage*.36),
                                     max(0,1-i/4)))
        rows.append(row)
    # Rebate along north, east and south. The west ledge is lower.
    # The open parts of the groove are sparse on the damaged east lip.
    cap=((.042,.089,1.1),(.101,.045,.87),(.239,.015,.79),
         (.62,.008,.72),(.686,.043,.49),(.686,.162,.43),
         (.626,.259,.37),(.619,.956,.27),(.667,1.0,.16),
         (.943,1.,.17),(.995,1.081,.19))
    for i,(t,loss,edge) in enumerate(cap):
        row=[]
        for u,v in ring:
            xi=mix(5.82,32.63,u)
            yi=mix(5.89,83.95,v)
            damage=coffer_cap(38.5*u,89.62*v)
            left=limit((.47-u)*5)
            end=limit(min(v-.0394,.9606-v)*163)
            rebate=(1-left*end)*limit((2.06-damage)*.846)
            # Missing lip: vary the profile continuously to a full
            # chamfer where the rebate itself has broken away.
            clean=(.062,.121,.226,.379,.484,.573,.642,.732,.827,.933,.985)[i]
            tf=mix(clean,t,rebate)
            a=mix(u*38.50,xi,tf)
            b=mix(v*89.62,yi,tf)
            # The western pin seat is a single level perforated strip.
            if u==0 and end>.999:
                t1=(.055,.111,.208,.676,.766,.806,.823,.836,.867,.954,.994)[i]
                a=mix(a,5.82*t1,limit((min(v,1.-v)-.056)*14.3))
                w=limit((min(v,1.-v)-.062)*12.7)
                b=mix(b,mix(89.62*v,yi,limit((i-8)*.5)),w)
                damage=1.701+.072*sin(4.31*v)
            notch=1.7*loss*rebate
            if damage>1.42:notch+=min(1,loss)*.1
            z=41.31-damage-notch
            if i<2:z-=.452 if i==0 else .123
            if i==10:z-=.133
            row.append(surface_point(fields,r,a,b,z,i>4,min(1.,damage*.189),edge))
        rows.append(row)
    for i in range(38):
        row=[]
        t=i/37
        for u,v in ring:
            inside=.312*max(0.,(i-34)/3.)**2
            x=mix(5.82+inside,32.63-inside,u)
            y=mix(5.89+inside,83.95-inside,v)
            damage=coffer_cap(38.5*u,89.62*v)
            top=41.31-damage-1.7*limit((2.06-damage)*.846)-.734
            z=mix(top,6.89+plane_loss(fields,8,y,x),t)
            if 2<i<35:z+=sample(r,-.14,.14)
            row.append(surface_point(fields,r,x,y,z,True,(1-t)**12*.171,0.))
        rows.append(row)
    return rows

def coffer_floor(s,key,fields,ring,nx,ny,inside):
    indices=[]
    for j in range(ny+1):
        for i in range(nx+1):
            if i==0:k=ring+((2*nx+2*ny-j)%(2*nx+2*ny))
            elif i==nx:k=ring+nx+j
            elif j==0:k=ring+i
            elif j==ny:k=ring+2*nx+ny-i
            else:
                k=len(s["v"])
                if inside:
                    a=mix(6.132,32.318,i/nx)
                    b=mix(6.202,83.638,j/ny)
                    z=6.89+plane_loss(fields,8,b,a)
                else:
                    a=mix(.474,38.026,i/nx)
                    b=mix(.474,89.146,j/ny)
                    w=limit(min(i,nx-i,j,ny-j)*.291)
                    z=-w*plane_loss(fields,9,b,a)
                s["v"].append((a*INCH,(b+.003782*a)*INCH,z*INCH))
            if i and j:
                poly=[indices[-nx-2],indices[-nx-1],k,indices[-1]]
                face(s,key,poly if inside else poly[::-1],True)
            indices.append(k)

def pin_drilling(s,key,start,n,index):
    # Pin seat: cut all the way through the ledge mesh and turn the
    # opening down to a real bottom. Smyth reports diameter .84 in
    # and depth 1.2 in. Centres estimated; two damaged lips enlarged.
    rim=list(range(start,start+10))+list(range(start+n+9,start+n-1,-1))
    middle=sum((Vector(s["v"][j]) for j in rim),Vector())/len(rim)
    x,y,z=middle
    hole=[]
    for offset,radius in ((.012,.485 if index==2 else .659),(.126,.433),
                          (1.052,.416),(1.182,.381),(1.2,.291)):
        ids=[]
        for j,k in enumerate(rim):
            a,b,h=s["v"][k]
            angle=atan2(b-y,a-x)
            r=radius*INCH
            if offset<.1:r*=1+.088*cos(7*angle+index)
            ids.append(len(s["v"]))
            s["v"].append((x+cos(angle)*r,y+sin(angle)*r,z-offset*INCH))
        for i,(a,b) in enumerate(zip(rim,rim[1:]+rim[:1])):
            face(s,key,[a,b,ids[(i+1)%len(ids)],ids[i]],offset>.013)
        rim=ids
    face(s,key,rim)

def sarcophagus(root):
    s=skin()
    fields=coffer_grid()
    r=[47391]
    nx,ny=72,198
    n=2*(nx+ny)
    rows=coffer_rings(fields,r,nx,ny)
    key="aswan7"
    for row in rows:s["v"].extend(row)
    # Three complete openings in the west ledge, without a lid.
    places=[2*nx+ny+round(ny*t)-4 for t in (.161,.495,.837)]
    for i in range(len(rows)-1):
        for j in range(n):
            if i==46 and any(k<=j<k+9 for k in places):continue
            u=i*n+j
            v=i*n+(j+1)%n
            face(s,key,[u,v,v+n,u+n],i not in (0,47,48,49,52,53))
    for k,j in enumerate(places):
        pin_drilling(s,key,46*n+j,n,k)
    coffer_floor(s,key,fields,0,nx,ny,False)
    coffer_floor(s,key,fields,(len(rows)-1)*n,nx,ny,True)
    finish(s,"khufu-coffer",root,(C_X,C_Y,C_Z),C_AZ,display_layer="coffer",
           outer_mean=[89.62*INCH,38.50*INCH,41.31*INCH],
           clear_mean=[78.06*INCH,26.81*INCH,34.42*INCH],
           ledge_depth=1.70*INCH,pin_diameter=.84*INCH,
           pin_depth=1.2*INCH,measured_offsets=sum(len(column) for field in fields
                                                 for column in field[2]))

def king_bond(side,i):
    # Changes at the top are from Petrie 52. Intermediate bed plans
    # are independent, scaled on Tav. 8, with x increasing eastward.
    north=((.131,.357,.513,.648,.901),(.082,.253,.393,.523,.658,.802),
           (.19,.332,.462,.57,.73,.932),(.11,.257,.449,.571,.773,.92),
           (1.-248.8/412.41,1.-62.1/412.41))
    south=((.082,.195,.338,.419,.608,.719,.86,.944),
           (.098,.228,.416,.705,.862),(.099,.158,.362,.477,.675,.778,.873),
           (.117,.293,.45,.608,.753,.896),(1.-189.2/412.41,))
    return [KW]+[mix(KW,KNE,t) for t in (north if side>0 else south)[i]]+[KNE]

def king_backstone(s,r,side,sign):
    x,y,z,w,h=vent_opening("king",side)
    for i,(a,b) in enumerate(zip(KC,KC[1:])):
        span=king_bond(side,i)
        for j,(p,q) in enumerate(zip(span,span[1:])):
            u,v=(p,min(q,ANTE)) if sign<0 else (max(p,ANTE),q)
            if side>0 and not i:v=min(v,ANTE-.52)
            if u>=v-.01:continue
            l=a+.0007
            t=b-.0006
            if i==1 and side>0 and v>ANTE-.519:l=max(l,K_LINTEL)
            key=pick(r,("aswan0","aswan1","aswan2","aswan3","aswan4","aswan5"))
            cuts=[(u+.0007,v-.0007,l)]
            punched=i==0 and u<x<v
            if punched:
                cuts=[(u+.0004,x-w/2,l),(x+w/2,v-.0004,l)]
                chamber_front(s,r,key,side,y,x-w/2,x+w/2,l,z,.9,.003,.054,bore=True)
            for m,n,h0 in cuts:
                if n-m<.001:continue
                start=len(s["v"])
                chamber_front(s,r,key,side,y,m,n,h0,t,.9,.0036,.074,bore=punched or i==1)
                # Shallow drafted diagonal on the lintel, and traces
                # from removal of handling lugs on the lowest course.
                if not i or (i==1 and side>0 and u>3.85):
                    for k in range(start,len(s["v"])):
                        a1,b1,z1=s["v"][k]
                        if abs(b1-y)>.044:continue
                        if i==1:
                            d=abs(z1-(KC[2]-(a1-5.671)*.502))
                            b1+=side*.0039*exp(-793*d*d)
                        else:
                            f=limit((.373-abs(z1-KING+.017))*14)
                            g=limit((.166-abs(a1-.5*(m+n)))*22)
                            b1-=side*.0048*f*g
                        s["v"][k]=(a1,b1,z1)
    if sign<0:duct_arises(s,r,side,x,y,z,w,h)
    # Cement repairs and the irregular seam at the south soffit.
    if side<0:
        l,m=(KW,ANTE) if sign<0 else (ANTE,KNE)
        for i in range(44):
            x=mix(l,m,(i+.5)/44)
            if x<5.97 and sample(r)<.835:continue
            w=(m-l)/44*.61
            t=KROOF+.033
            a=sample(r,.012,.086)
            quad(s,"block",[(x-w,KS+.009,t-a),(x-w,KS+.009,t),
                             (x+w,KS+.009,t),(x+w,KS+.009,t-a*.52)])

def king_returns(root,sign):
    s=skin()
    r=[8284+617*sign]
    west=((.164,.318,.456,.652,.812),(.242,.41,.737),(.217,.537,.783),(.244,.495),())
    east=((.083,.256,.471,.757),(.344,.627),(.257,.465,.737),(.211,.389,.625,.792),())
    x=KW if sign<0 else KNE
    for i,(a,b) in enumerate(zip(KC,KC[1:])):
        lines=[KS]+[mix(KS,KN,f) for f in (west if sign<0 else east)[i]]+[KN]
        for j,(c,d) in enumerate(zip(lines,lines[1:])):
            chamber_side(s,r,hue(r,"aswan",6),sign,x,c+.0007,d-.0007,a+.001,b,1.307,.006,.081)
    # Dark packing behind the mitre, with no incursion into the
    # entrance at the east end of the northern passage.
    l,h=sorted((x+sign*.089,x+sign*1.177))
    for y in (KS,KN):
        rect(s,"seam",l,y-.21,KC[0]-.066,h,y+.233,KROOF+.055)
    rect(s,"seam",l,KS-.199,KC[0]-.062,h,KN+.195,KROOF+.026)
    if sign<0:
        for z in KC[1:-1]:calcite(s,KW,KS,KW,KN,z)
    finish(s,"king-flank-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           courses=5,mean_course_height=47.04*INCH)
    for side in (-1,1):
        s=skin()
        king_backstone(s,r,side,sign)
        name="king-north" if side>0 else "king-south"
        parent=layer(root,name+"-interior-"+str(sign),name+"-facing")
        finish(s,name+"-"+cut_tag(sign),parent,display_layer=cut_tag(sign),
               door_height=K_LINTEL-KING,lower_level=KC[0],upper_level=KROOF)

def granite_grade(x,y):
    # Seated around the coffer, then rising again to the western wall.
    if x<-.162 and x>-1.494 and -12.121<y<-9.446:return C_Z
    dx=(x-KW)/(KNE-KW)
    dy=(y-KS)/(KN-KS)
    return KING+INCH*limit(-.76+.561*dx+.366*dy+.273*sin(x*1.932-y)+
                           .409*cos(x*.778+y*1.435),-1.4,.881)

def granite_pavement(root,sign):
    r=[71893]
    s=skin()
    ties=(KW,-1.675,-.122,1.455,3.112,4.357,5.841,KNE)
    for i,(a,b) in enumerate(zip(ties,ties[1:])):
        l,h=(a,min(b,ANTE)) if sign<0 else (max(a,ANTE),b)
        if h<=l:continue
        marks=edges(KS,KN,1.418 if i%2 else 1.672,r,.384)
        for u,v in zip(marks,marks[1:]):
            start=len(s["v"])
            flag_course(s,hue(r,"aswan",6),r,l+.0006,l+.0006,h-.0006,h-.0006,
                        u+.0006,v-.0007,KING,KING,False,.464,.003,.063)
            for j in range(start,len(s["v"])):
                p,q,z=s["v"][j]
                z+=granite_grade(p,q)-KING
                s["v"][j]=(p,q,z)
            if u>KS+.014:calcite(s,l,u,h,u)
        if l!=ANTE:calcite(s,l,KS,l,KN)
        if h==KNE:calcite(s,h,KS,h,KN)
        rect(s,"block",l-.012,KS-.103,KING-.549,h+.009,KN+.092,KING-.077)
    finish(s,"king-pavement-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           door_level=KING,low=1691.4*INCH,high=1693.7*INCH)

def girder_data(k):
    # Widths and depth profiles of all five courses, in order W to E.
    # Course 1 is registered at both ends using the exposed widths in
    # Petrie 53. Upper courses scaled separately on Tav. 8, AA and HH.
    if not k:
        north=[KW-.633]+[KNE-t*INCH for t in
                         (389.,326.3,268.2,223.4,169.5,120.4,67.9,22.4)]+[KNE+.634]
        south=[KW-.713]+[KNE-t*INCH for t in
                         (388.9,328.1,268.8,223.,167.6,116.6,63.6,17.8)]+[KNE+.613]
        tn=(2.185,2.064,2.191,2.208,2.033,1.973,2.081,2.17,2.239)
        ts=(2.124,2.167,2.207,2.167,2.048,1.961,2.115,2.225,2.235)
        return north,south,tn,ts
    drawings=(
       ((104,187,263,331,427,506,579,655,738),(107,197,275,350,436,533,607,682,774),
        (1.704,1.668,1.76,1.735,1.818,2.083,1.945,1.719),
        (1.645,1.61,1.703,1.762,1.808,2.044,1.986,1.763),11.901,11.98),
       ((99,174,262,324,376,436,496,578,665,737),(114,189,276,364,432,492,544,606,696,786),
        (1.669,1.698,1.335,1.944,1.849,1.799,1.403,1.452,2.117),
        (1.594,1.591,1.343,1.981,1.824,1.882,1.386,1.518,2.081),12.17,11.99),
       ((114,188,257,322,406,460,539,594,662,743),(112,194,270,338,415,479,562,630,703,789),
        (1.331,1.627,1.564,2.014,2.427,1.736,1.466,1.36,1.881),
        (1.276,1.588,1.645,1.94,2.426,1.68,1.558,1.645,1.996),12.22,11.86),
       ((101,196,249,342,441,509,559,639,747),(114,204,298,356,424,526,625,679,771),
        (1.849,1.997,1.41,1.173,2.118,1.748,.911,1.628),
        (1.206,1.356,1.258,1.112,2.071,1.486,1.296,1.569),11.88,11.90))
    xn,xs,tn,ts,nlen,slen=drawings[k-1]
    north=[K_CX+((t-xn[0])/(xn[-1]-xn[0])-.5)*nlen for t in xn]
    south=[K_CX+(.5-(t-xs[0])/(xs[-1]-xs[0]))*slen for t in xs[::-1]]
    return north,south,tn,ts

def relief_lower(k,x,y):
    # Mild skew on the N joint of the nine granite ceiling stones.
    if not k:
        return BEAM_Z[0]+.021*(x-KW)/(KNE-KW)+.021*(y-KN)/(KN-KS)
    return BEAM_Z[k]

def girder_shape(k,j,u,v,t,depth,length,x,y):
    rad=.042+.066*k
    wobble=.049*sin(3.71*x+1.78*y+k)*cos(7.11*y+1.73*j)
    wobble+=.024*cos(9.473*x+y*2.11)
    roundoff=-rad*(max(0.,1.-min(u,1-u)*6.3)**2+.89*max(0.,1.-min(v,1.-v)*14)**2)
    if not k:roundoff*=.319
    if k==3:
        # One longitudinal relief and a transverse series of sockets.
        spacing=.583+.033*cos(2.2*j)
        t0=(y+13.)%spacing
        wobble-=.039*exp(-((min(t0,spacing-t0))/.06)**2)*limit(1.65-1.63*u)
        wobble-=.046*exp(-361*(u-.117)**2)
    if k==4:
        # Worked depressions by the feet of the inclined slabs.
        notch=limit((.291-abs(u-.399))/.091)
        wobble-=.185*notch*limit((.215-abs(abs(y-K_CY)-2.064))/.084)
    return depth+roundoff+wobble*(.603 if not k else 1.)

def granite_girder(s,key,r,k,j,sign,xs,xn,ts,tn):
    start=len(s["v"])
    m=21
    n=69
    a=KS-(1.65,1.303,1.527,1.148,.935)[k]
    b=KN+(1.676,1.352,1.231,.931,.977)[k]
    for v0 in range(n+1):
        v=v0/n
        y=mix(a,b,v)
        t=(y-KS)/(KN-KS)
        x1=mix(xs[j],xn[j],t)+.0013
        x2=mix(xs[j+1],xn[j+1],t)-.0013
        depth=mix(ts[j],tn[j],limit(t))
        l,h=(max(ANTE,x1),x2) if sign>0 else (x1,min(x2,ANTE))
        if k in (0,2):l,h=x1,x2
        if h<=l+.005:raise RuntimeError("Girder clipping station")
        for i in range(m+1):
            x=mix(l,h,i/m)
            u=(x-x1)/(x2-x1)
            q=y
            if 0<i<m and 0<v0<n:
                x+=sample(r,-.138,.138)*(h-l)/m
                q+=sample(r,-.034,.034)
            z=relief_lower(k,x,q)
            f=sample(r,-1.,1.)
            low=z+f*(.0037 if not k else .009)
            if not i or i==m:low+=.006
            loss=sample(r,-.048,.036)
            t0=BEAM_Z[k]+girder_shape(k,j,u,v,t,depth,b-a,x,q)+loss
            k0=len(s["v"])
            s["v"].append((x,q,low))
            s["v"].append((x,q,t0))
            if i and v0:
                p=k0-2*(m+1)
                face(s,key,[k0,k0-2,p-2,p][::-1],True)
                face(s,key,[p-1,p+1,k0+1,k0-1],True)
            if v0 and i in (0,m):
                d=k0-2*(m+1)
                face(s,key,[d,k0,k0+1,d+1][::1 if i else -1])
            if i and v0 in (0,n):
                face(s,key,[k0-2,k0,k0+1,k0-1][::-1 if v0 else 1])
    if not k:
        # Hairline breaks across the south end of the ceiling beams.
        y=KS+.296+.075*sin(2.71*j)
        l=xs[j]+.013
        h=xs[j+1]-.015
        if sign>0:l=max(l,ANTE)
        else:h=min(h,ANTE)
        if h>l:
            for i in range(27):
                x=mix(l,h,i/26)
                p=y+.046*cos(6*x+1.546*j)+sample(r,-.018,.018)
                z=relief_lower(k,x,p)-.0041
                if i:beam(s,"seam",last,(x,p,z),.005,.003)
                last=(x,p,z)

def granite_tier(root,k,sign):
    s=skin()
    r=[54097+sign*311+1753*k]
    xn,xs,tn,ts=girder_data(k)
    count=0
    for j in range(len(tn)):
        if k in (0,2):
            if (sign>0)!=(j==len(tn)-1):continue
        elif sign>0 and (xs[j+1]+xn[j+1])*.5<=ANTE:continue
        elif sign<0 and (xs[j]+xn[j])*.5>=ANTE:continue
        granite_girder(s,hue(r,"aswan",6),r,k,j,sign,xs,xn,ts,tn)
        count+=1
    c,d=(min(xn[0],xs[0])+.116,ANTE) if sign<0 else (ANTE,min(xn[-1],xs[-1])-.087)
    rect(s,"aswan6",c,KS-.411,BEAM_Z[k]+.177,d,KN+.412,BEAM_Z[k]+.317)
    tag=cut_tag(sign)
    p=layer(root,"soffit-"+str(k+1)+"-"+tag,"roof-deck-"+str(k+1))
    finish(s,"relieving-beams-"+str(k+1)+"-"+tag,p,display_layer=tag,
           outside_course=k+1,total_beams=len(tn),visible_parts=count,spring_z=BEAM_Z[k])

def overhead_walls(root,k,sign):
    # Blocked-up ends at each stage. South/north supports change from
    # granite to limestone. East and west are separate masonry walls.
    r=[78391+521*k+1167*sign]
    west=K_CX-.5*TIER_EW[k]
    east=K_CX+.5*TIER_EW[k]
    x=east if sign>0 else west
    north=K_CY+TIER_NS[k]*.5
    south=K_CY-TIER_NS[k]*.5
    z=BEAM_Z[k]
    t=BEAM_Z[k+1]
    name=RELIEF[k]
    s=skin()
    # There are no hypothetical chambers beyond the measured gable.
    if k==4:
        t0=t-2.052
        lines=(z,z+1.143,t0+.06)
        for i,(u,v) in enumerate(zip(lines,lines[1:])):
            marks=edges(south-.086,north+.092,1.674,r,.341)
            for a,b in zip(marks,marks[1:]):
                chamber_side(s,r,hue(r,"core",14),sign,x,a,b,u,v,.691,.033,.127)
        for i in range(3):
            za=mix(t0,t+.031,i/3)
            zb=mix(t0,t+.031,(i+1)/3)
            w=.5*TIER_NS[k]-.014
            a=w*(1.-i/3)
            b=max(.008,w*(1.-(i+1)/3))
            l,h=sorted((x,x+sign*.673))
            for d in (-1,1):
                poly=[(K_CY,za),(K_CY+d*a,za),(K_CY+d*b,zb),(K_CY,zb)]
                profile(s,hue(r,"core",14),poly[::d],l,h)
    else:
        for i,(a,b) in enumerate(zip((z,z+1.111,t-.908),(z+1.111,t-.908,t+.019))):
            marks=edges(south-.128,north+.089,1.997,r,.292)
            for u,v in zip(marks,marks[1:]):
                chamber_side(s,r,hue(r,"tura"),sign,x,u,v,a,b,.622,.036,.119)
    if k==4:
        # Bedding outside the triangular wall, up behind the two slopes.
        u,v=sorted((x+sign*.124,x+sign*.542))
        profile(s,"joint",[(south-.31,z+.683),(north+.31,z+.683),
                (north+.31,t0+.684),(K_CY,t+.478),(south-.31,t0+.684)],u,v)
    finish(s,name+"-end-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           approx_width=TIER_EW[k],approx_depth=TIER_NS[k])
    for d in (-1,1):
        s=skin()
        y=north if d>0 else south
        parent=layer(root,name+"-diaphragm-"+str(sign)+"-"+str(d),
                     "tier-front" if d>0 else "tier-back")
        high=t if k<4 else t-1.998
        low=z+.741 if k<4 else z+.36
        # NE shoulder openings and the later excavations above the
        # ancient passage have separate roughed-out returns.
        l,h=(west-.12,ANTE) if sign<0 else (ANTE,east+.109)
        if d>0 and sign>0:
            h=east-(.647,.707,.784,.731,.686)[k]
        cuts=edges(l,h,1.846,r,.423)
        for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
            mat=hue(r,"aswan") if k<3 else hue(r,"core",14)
            joint=low
            if k==2:
                joint=z+1.849+sample(r,-.244,.147)
                chamber_front(s,r,hue(r,"tura"),d,y,a,b,low,joint,.887,.034,.091)
            if k==3:
                joint=t-.482+sample(r,-.021,.048)
                chamber_front(s,r,hue(r,"core",14),d,y,a,b,low,joint,.877,.042,.101)
            chamber_front(s,r,mat,d,y,a+.001,b-.001,joint,high+.002,.931,.017 if k<3 else .043,.09)
            masons_marks(s,r,k,d,west,east,a,b,low,high,y)
            if k in (1,2) and i==1 and (k==1 or d<0):
                # A few surviving lifting lugs. Locations indicative.
                box(s,mat,((a+b)*.5,y-.024*d,t-.427),(.219,.085,.132),bevel=.029)
        tag=cut_tag(sign)
        finish(s,name+"-seat-"+str(d)+"-"+tag,parent,display_layer=tag)

def relieving_roof(root,sign):
    s=skin()
    r=[7531+sign*6243]
    a,b=K_CX-5.965,K_CX+5.965
    for d in (-1,1):
        # Twelve inclined blocks per pitch, scaled from the elevation.
        marks=edges(a,b,(b-a)/12,r,.178)
        for j,(p,q) in enumerate(zip(marks,marks[1:])):
            if sign>0:p=max(p,ANTE)
            else:q=min(q,ANTE)
            if q-p<.002:continue
            ridge=BEAM_Z[-1]
            y0=K_CY+d*mix(.5,.775,(p-a)/(b-a))*INCH
            y1=K_CY+d*5.728
            z0=ridge+sample(r,-.019,.023)
            z1=z0-3.719
            u,v=sorted((y0,y1))
            z,h=(z0,z1) if d>0 else (z1,z0)
            flag_course(s,hue(r,"tura"),r,p+.002,p+.002,q-.002,q-.002,
                        u,v,z,h,True,1.809,.03,.137)
            wedge(s,"joint",p,q,u,v,z+.156,h+.156,z+1.816,h+1.816)
    lo,hi=(a,ANTE) if sign<0 else (ANTE,b)
    rect(s,"deep",lo,K_CY-.136,BEAM_Z[-1]+.303,hi,K_CY+.136,BEAM_Z[-1]+1.731)
    finish(s,"campbell-gable-"+cut_tag(sign),root,display_layer=cut_tag(sign),
           eave_width=6.274,ridge_height=BEAM_Z[-1])

def davison_approach(root):
    r=[389241]
    s=skin()
    a=G_SOUTH[-1]
    b=G_DAV
    x=G_DAVX
    u=7.739
    v=8.463
    z=aisle(a)+G_HEIGHTS[7]
    t=aisle(b)+G_HEIGHTS[7]
    # East return at the south end of the topmost lap. The horizontal
    # and vertical clearances of this opening were measured separately.
    flag_course(s,"salt4",r,x-.017,x-.017,v,v,a,b,z,t,False,.336,.016,.063)
    flag_course(s,"core12",r,x+.214,x+.214,v,v,a,b,ceiling_line(a),ceiling_line(b),
                True,.466,.022,.063)
    backed_face(s,"core11",r,-1,x-.027,v+.14,b,t-.173,ceiling_line(b)+.147,
                .365,.036,.081)
    chamber_side(s,r,"core4",1,v,a-.013,b+.039,t-.092,ceiling_line(a)+.17,.53,.039,.087)
    # Bedding at the turn and under the short runs of worn capstone.
    rect(s,"joint",u-.031,a-.172,z-.316,v+.136,b-.068,z-.092)
    marks=(-8.577,-7.863,-7.091,-5.732,-4.722,-3.26,-2.13,a)
    for i,(l,h) in enumerate(zip(marks,marks[1:])):
        m=limit((a-l)/6.78)
        n=limit((a-h)/6.78)
        f=mix(z,51.094,m)
        g=mix(z,51.094,n)
        wedge(s,"joint",u-.056,v+.071,l-.026,h+.016,f-.181,g-.181,f-.067,g-.067)
        if i>1:
            flag_course(s,hue(r,"core",14),r,u,u,v,v,l,h,f,g,False,.388,.038,.083,True)
        else:
            # Finish the gap over the wider first roofing course.
            flag_course(s,hue(r,"core",14),r,u,u,v,v,l,h,f-.036,g-.038,False,.19,.014,.081)
        if i:
            flag_course(s,hue(r,"core",14),r,u-.042,u-.042,v+.117,v+.117,l,h,
                        f+.804,g+.804,True,.376,.025,.077)
            upright(s,hue(r,"core",14),r,-1,u,u,l,h,f-.044,g-.01,f+.857,g+.859,.463,.027,.081)
        if i!=1:
            upright(s,hue(r,"core",14),r,1,v,v,l,h,f-.074,g-.067,f+.857,g+.896,.419,.054,.081,True)
    finish(s,"davison-passage",root,display_layer="east-section",
           at_opening=(b-a),perpendicular_height=29.4*INCH)

def vyse_passage(root):
    # The 19th-century openings have no surveyed rectilinear profile.
    # A narrow dogleg and four separate rough breaks to the NE corners.
    r=[44104]
    s=skin()
    lo,hi=-7.863,-7.091
    above=62.164
    left=8.874
    right=9.622
    foot=50.967
    pockets=((50.967,51.822),(53.609,54.597),(56.476,57.345),
             (59.257,60.139),(61.491,62.164))
    for y,d in ((lo,1),(hi,-1)):
        marks=edges(foot,above,1.319,r,.411)
        for a,b in zip(marks,marks[1:]):
            backed_face(s,hue(r,"core",14),r,d,left-.059,right+.123,y,a-.022,b+.019,
                        .399,.077,.079,True)
        rect(s,"deep",left-.277,y-.178*d-.089,foot-.161,right+.156,
             y-.178*d+.089,above+.173)
    upright(s,"core7",r,1,right,right,lo-.162,hi+.092,foot-.124,foot-.15,
            above+.19,above+.131,.477,.098,.113,True)
    for i,(a,b) in enumerate(pockets):
        west=8.127 if not i else K_CX+TIER_EW[i]*.5-.665
        east=west+.677 if i else 8.466
        for y,d in ((lo,1),(hi,-1)):
            x=8.452 if not i or d==1 else west-.082
            backed_face(s,hue(r,"core",14),r,d,x,left+.021,y,a-.142,b+.197,
                        .377,.061,.081,True)
        for roof in (False,True):
            z=b if roof else a
            x0=east if not i else west
            x1=right+.065 if (i==0 and not roof) or (i==4 and roof) else left+.013
            flag_course(s,hue(r,"core",14),r,x0,x0,x1,x1,lo-.063,hi+.097,z,z,roof,
                        .417,.079,.081,True)
        if i:
            y=K_CY+TIER_NS[i]*.5
            upright(s,hue(r,"core",14),r,-1,west,west,y-.053,lo+.038,a-.131,a-.111,
                    b+.069,b+.084,.276,.065,.076,True)
            upright(s,hue(r,"core",14),r,1,east,east,y-.053,lo+.072,a-.136,a-.138,
                    b+.082,b+.092,.35,.049,.079,True)
            for roof in (False,True):
                z=b if roof else a
                flag_course(s,hue(r,"core",14),r,west,west,east,east,y-.029,lo+.105,
                            z,z,roof,.382,.049,.088,True)
        if i<4:
            next_z=pockets[i+1][0]
            upright(s,hue(r,"core",14),r,-1,left,left,lo-.101,hi+.068,b,b,
                    next_z,next_z,.287,.046,.088,True)
    finish(s,"vyse-ascent",root,display_layer="east-section",
           interpretation="approximate section, no surveyed cross profiles")

def masons_marks(s,r,k,d,west,east,a,b,u,v,y):
    # The measured setting-out lines are guides to placement. No
    # transcription of damaged inscriptions or modern graffiti.
    if k==1 and d<0:lines=[west+i*INCH for i in (22.3,70.5,435.8)]
    elif k==2 and d>0:lines=[west+i*INCH for i in (10.,260.)]
    elif k==3:
        marks=(37.8,58.5,450.6) if d>0 else (32.6,384.7,446.5)
        lines=[east-i*INCH for i in marks]
    elif k==4 and d<0:lines=[west+29.3*INCH]
    else:lines=[]
    # Variation in stroke width and surviving patches is illustrative.
    for x in lines:
        if not a+.007<x<b-.006:continue
        h=min(v-u-.014,1.411)
        z=v-h-.009
        n=max(4,round(h/.033))
        last=None
        for j in range(n+1):
            base=z+h*j/n
            dx=.0028*sin(23.76*base)+sample(r,-.0031,.0032)
            w=sample(r,.004,.0137)
            p=(x+dx-w,y-.019*d,base)
            q=(x+dx+w,y-.019*d,base)
            if j and sample(r)<.951:
                quad(s,"rust",[last[0],last[1],q,p][::d])
            last=(p,q)
    if k==3:
        h=BEAM_Z[k+1]-.518
        if not u<h<v:return
        n=max(4,round((b-a)/.073))
        last=None
        for j in range(n+1):
            x=mix(a,b,j/n)
            t=h+.005*cos(1.44*x)+sample(r,-.002,.002)
            w=sample(r,.0042,.012)
            p=(x,y-.018*d,t-w)
            q=(x,y-.018*d,t+w)
            if j and sample(r)<.979:quad(s,"rust",[last[0],p,q,last[1]][::d])
            last=(p,q)

def plane_residue(poly,cut):
    # Half-plane intersections on the longitudinal drawing plane.
    # Subtract the convex opening while emitting only convex remainders.
    inside=poly
    result=[]
    for j,q in enumerate(cut):
        a,b=cut[j-1]
        u,v=q
        if not inside:break
        facing=[]
        outside=[]
        for i,point in enumerate(inside):
            x,y=inside[i-1]
            z,t=point
            d=(u-a)*(t-b)-(v-b)*(z-a)
            h=(u-a)*(y-b)-(v-b)*(x-a)
            if d*h<0:
                k=h/(h-d)
                m=(mix(x,z,k),mix(y,t,k))
                facing.append(m)
                outside.append(m)
            if d>=0:facing.append(point)
            if d<=0:outside.append(point)
        if len(outside)>=3:result.append(outside)
        inside=facing
    return result

def positive_border(p):
    return sum(p[i-1][0]*z-p[i-1][1]*y for i,(y,z) in enumerate(p))

def study_openings():
    # Negative masks on the section only, never used for room dimensions.
    # Leave a small rim so floors, roof beams and dressed reveals read
    # on the drawing. Profiles reach the nearest masonry face.
    voids=[]
    for a,b,route,d,h in ((N_FOOT-.038,N_JOIN,"descent",.042,DESC_H+.055),
                          (N_JOIN,100.11,"descent",.042,DESC_H+.055),
                          (GALLERY-.035,N_JOIN,"rise",.04,RISE_H+.071),
                          (G_END-.042,GALLERY+.072,"aisle",.055,G_HEIGHTS[-1]+.174)):
        za,zb=board_z(route,a),board_z(route,b)
        voids.append([(a,za-d),(b,zb-d),(b,zb+h),(a,za+h)])
    for a,b,z,t in ((QN-.08,QSTEP,QUEEN-.046,22.952),
                    (QSTEP,GALLERY+.15,21.609,22.995),
                    (KN-.026,G_END+.32,ASTONE-.076,ALINTEL+.058),
                    (AS-.121,AN+.077,ASTONE-.002,AROOF+.061),
                    (KS-.152,KN+.127,KING-.108,KROOF+.213),
                    (K_CY-3.268,K_CY+3.268,KROOF-.02,62.132),
                    (NFC_END-.095,NFC_FACE+.07,CORRIDOR-.062,CORRIDOR+2.476),
                    (PIT_S-.05,PIT_N+.055,PIT_BASE+.318,PIT_TOP+.082),
                    (PIT_N-.069,N_FOOT+.077,-30.106,-28.861),
                    (-25.772,PIT_S+.093,-31.011,-29.995),
                    (90.314,118.1,15.58,25.542),
                    (94.216,118.1,14.82,15.619),
                    (99.065,118.1,13.402,15.624)):
        voids.append([(a,z),(b,z),(b,t),(a,t)])
    voids.append([(QS-.121,QUEEN-.086),(QN+.095,QUEEN-.086),
                  (QN+.095,QCOURSE[-1]+.018),(.008,QRIDGE+.147),
                  (QS-.121,QCOURSE[-1]+.018)])
    voids.append([(K_CY-3.283,62.128),(K_CY+3.283,62.128),
                  (K_CY,BEAM_Z[-1]+.13)])
    masks=[]
    for p in voids:
        if positive_border(p)<.001:raise ValueError("Profile winding")
        masks.append((min(y for y,z in p),max(y for y,z in p),
                      min(z for y,z in p),max(z for y,z in p),p))
    return masks

def exposed_section(s,key,shape,masks,x=CUT):
    a=min(y for y,z in shape)
    b=max(y for y,z in shape)
    c=min(z for y,z in shape)
    d=max(z for y,z in shape)
    parts=[shape]
    for u,v,h,t,mask in masks:
        if u>b or v<a or h>d or t<c:continue
        pending=[]
        for f in parts:
            if all(z>t for y,z in f) or all(z<h for y,z in f):
                pending.append(f)
                continue
            if all(y>v for y,z in f) or all(y<u for y,z in f):
                pending.append(f)
                continue
            pending.extend(plane_residue(f,mask))
        parts=pending
    for f in parts:
        q=[]
        for y,z in f:
            if q and hypot(q[-1][0]-y,q[-1][1]-z)<.003:continue
            q.append((y,z))
        if len(q)>2 and hypot(q[-1][0]-q[0][0],q[-1][1]-q[0][1])<.003:
            q.pop()
        if len(q)>2 and positive_border(q)>.00013:
            profile(s,key,q,x-.026,x)

def edge_stains(s):
    # Mineral runs limited to the exposed side, broken up on the way
    # down as in the side photographs. The polished face stays clear.
    r=[11733]
    x=TURA_E+.0012
    for j in range(71):
        y=pick(r,(112.611,112.841,113.062,113.367,113.902))
        y+=sample(r,-.101,.101)
        lo=sample(r,.016,1.282) if j%4 else sample(r,.83,1.427)
        z=1.476
        w=sample(r,.0015,.0153)
        tint=pick(r,("core1","tura6","trace","tura4","core4","core3"))
        p=None
        for i in range(13):
            a=y+sample(r,-.006,.006)+.019*sin(y+2.1*i/13)
            b=mix(lo,z,i/12)
            d=w*max(.101,sample(r,.35,1.)*i/10)
            m=x+.00042*(j%4)
            if p and sample(r)>.13:
                quad(s,tint,[(m,a-d,b),(m,*p[0]),(m,*p[1]),(m,a+d,b)])
            p=((a-d,b),(a+d,b))
    for j in range(26):
        y=sample(r,113.803,114.862)
        d=sample(r,.014,.106)
        z=(115.11-y-d)*1.26
        if z<.061:continue
        m=sample(r,.017,min(z,.193))
        solid(s,pick(r,("core1","tura4","tura5","tura6")),
              [(x+.003,y-d,z-m*.4),(x+.002,y+.68*d,z-m),
               (x+.003,y+d,z-.07*m),(x+.002,y-.12*d,z)])

def water_stains(n):
    # The pale vertical runs on the entrance chevrons have a much
    # longer wavelength than the veins in the rubble of the core.
    r=[125136]
    flow=crystal(r,n,73,2)
    veins=crystal(r,n,256,3)
    tint=crystal(r,n,8,7)
    drag=crystal(r,n,32,29)
    speck=crystal(r,n,n,n)
    grit=crystal(r,n,n//2,n//2)
    color=[]
    depth=[]
    for i in range(n*n):
        a,b,c,d,e=tint[i],drag[i],flow[i],grit[i],speck[i]
        j=i//n*n+(i+int(.4*a+.21*b+.09*d))%n
        wash=veins[j]
        patina=limit(.85*c+.411*wash+.197*b+.213*a+.081*d+.129*e-.562)
        chalk=limit(patina+.335*wash-.319)
        pits=limit(-.82*e-.613*d-.283*b-.201*a-1.159)
        tone=.832+.036*a+.025*b+.018*d+.027*e+.012*c+.013*wash
        tone=limit(tone-.176*pits+.094*patina)
        color.extend((tone,limit(tone+.025*patina+.068*chalk),
                      limit(tone-.026+.147*patina+.133*chalk),1.))
        depth.append(.148*e+.178*d+.486*b+1.922*a+.162*patina-.88*pits)
    normals=[]
    for i in range(n*n):
        row=i//n*n
        u=depth[row+(i-1)%n]-depth[row+(i+1)%n]
        v=depth[i-n]-depth[(i+n)%(n*n)]
        g=.5/sqrt(1+u*u+v*v)
        normals.extend((.5+u*g,.5+v*g,.5+g,1.))
    return color,normals

def calcite(s,x1,y1,x2,y2,z=None):
    # Discontinuous pale deposits at a few visible joints in the granite.
    # Coplanar with the dressed face to within the worn lip of each slab.
    r=[34565+round(47*x1-527*y1+74*x2+(z or 0)*56)]
    m=max(2,round(hypot(x2-x1,y2-y1)/.061))
    last=None
    for i in range(m+1):
        x=mix(x1,x2,i/m)
        y=mix(y1,y2,i/m)
        w=sample(r,.0006,.0038)+.007*sample(r)**9
        if z is not None:
            a,b=(x+.003,y,z-w),(x+.003,y,z+w)
        else:
            dx=0 if y1==y2 else w
            dy=0 if x1==x2 else w
            level=granite_grade(x,y)+.0021
            a,b=(x-dx,y-dy,level),(x+dx,y+dy,level)
        if i and sample(r)>.112:
            key=pick(r,("chalk","dust","white","block"))
            path=[last[0],a,b,last[1]]
            quad(s,key,path[::-1] if x1==x2 and z is None else path)
        last=(a,b)

def duct_arises(s,r,side,x,y,z,w,h):
    # Small broken lip and granular material at the opening. Keep
    # the full measured width and the duct bore clear behind the rim.
    for sign in (-1,1):
        for i in range(8):
            cx=x+sign*(w*.5+sample(r,.007,.022))
            cz=z+sample(r,.006,h-.006)
            if sample(r)<.47:continue
            node_color=pick(r,("aswan6","aswan1","aswan7","aswan3"))
            oval(s,node_color,(cx,y-.0003*side,cz),
                 (sample(r,.006,.021),sample(r,.0021,.005),sample(r,.011,.034)),8,4,.232)
    for k in range(23):
        size=sample(r,.001,.0045)
        small_fall(s,r,x+sample(r,-.434,.434)*w,y+side*sample(r,.02,.49),
                   z+.0007,size,pick(r,("aswan3","aswan7","deep","iron")))

# Assembly: datum
def datum(root):
    root.rotation_euler.z=pi
    root.location.z=GRADE
    root["reference"]="Giza, Khufu | N at viewer front"
    root["pavement"]=GRADE
    root["base_NESW"]=[230.329,230.334,230.384,230.407]
    root["summit_level"]=PLATFORM
    root["original_height"]=146.5
    root["course_levels_ne"]=NE
    root["course_levels_sw"]=[NE[i]+.00254*DIFF[i] for i in range(202)]
    if abs(PLATFORM-137.37717)>.00001 or abs(NE[203]-138.47572)>.00001:
        raise RuntimeError("Recheck corner sequence")
    for points,distances in ((CASING,(230.329,230.334,230.384,230.407)),
                             (PAVEMENT,(231.214,231.215,231.174,231.204))):
        for k,dist in enumerate(distances):
            x,y=points[k]
            a,b=points[(k+1)%4]
            if abs(hypot(a-x,b-y)-dist)>.0012:
                raise RuntimeError("Recheck horizontal control")
    paint("fixture","ffe1ab",.018,.516,1.,1.85)

# Assembly: rows_1_7
def rows_1_7(root):
    cladding(root,0,7)

# Assembly: rows_8_17
def rows_8_17(root):
    cladding(root,7,17)

# Assembly: rows_18_27
def rows_18_27(root):
    cladding(root,17,27)

# Assembly: rows_28_37
def rows_28_37(root):
    cladding(root,27,37)

# Assembly: rows_38_48
def rows_38_48(root):
    cladding(root,37,48)

# Assembly: rows_49_60
def rows_49_60(root):
    cladding(root,48,60)

# Assembly: rows_61_73
def rows_61_73(root):
    cladding(root,60,73)

# Assembly: rows_74_87
def rows_74_87(root):
    cladding(root,73,87)

# Assembly: rows_88_102
def rows_88_102(root):
    cladding(root,87,102)

# Assembly: rows_103_119
def rows_103_119(root):
    cladding(root,102,119)

# Assembly: rows_120_137
def rows_120_137(root):
    cladding(root,119,137)

# Assembly: rows_138_156
def rows_138_156(root):
    cladding(root,137,156)

# Assembly: rows_157_174
def rows_157_174(root):
    cladding(root,156,174)

# Assembly: rows_175_190
def rows_175_190(root):
    cladding(root,174,190)

# Assembly: rows_191_201
def rows_191_201(root):
    cladding(root,190,201)

# Assembly: corner_erosion
def corner_erosion(root):
    corners_at(root,0,201)

# Assembly: summit_terrace
def summit_terrace(root):
    r=[187509]
    s=skin()
    # About ten metres square on the platform, interrupting the rise of
    # the four faces. Fill the 201st bed between the perimeter returns.
    z=PLATFORM
    rect(s,"joint",-4.81,-4.77,z-.782,4.84,4.96,z-.175)
    beds=[]
    ys=[-4.779,-4.02,-3.09,-2.126,-.841,.512,1.594,2.884,3.79,4.887]
    for row,(a,b) in enumerate(zip(ys,ys[1:])):
        xs=edges(-4.822,4.81,1.172,r,.39)
        if row==3:xs=[-4.822,-3.696,-2.774,-1.406,.022,1.693,3.387,4.81]
        for i,(x,u) in enumerate(zip(xs,xs[1:])):
            y=(a+b)*.5
            high=courses(201,(x+u)*.5,y)
            high+=sample(r,-.044,.018)
            if x<E1[0]<u and a<E1[1]<b: high=PLATFORM-.014
            if x<MAST[0]<u and a<MAST[1]<b: high=PLATFORM
            beds.append((x,u,a,b,high))
            fragment(s,hue(r,"core",14),r,x+.012,u-.012,a+.012,b-.012,
                     z-.565,high,sample(r,.34,1.1),2)
    finish(s,"summit-201",root,display_layer="back-west")
    # The two extra NE elevations survive only in a small area. The
    # surviving block positions interpolate between the old summit
    # sketch (Rinaldi, pl.1) and the 2018 photographs.
    s=skin()
    for a,b,l,h in ((.761,1.83,.27,3.491),(1.83,2.99,.94,4.44),(2.99,3.94,1.441,4.253),
                    (3.94,4.73,2.003,4.023)):
        xs=edges(l,h,1.25,r,.225)
        for x,u in zip(xs,xs[1:]):
            fragment(s,hue(r,"core",14),r,x+.013,u-.012,a+.012,b-.012,
                     z-.035,NE[202]+sample(r,-.133,0),sample(r,.545,1.119),3)
    for a,b,x,u in ((2.604,3.636,2.948,4.017),(2.577,3.494,1.741,2.947),
                    (3.649,4.56,3.077,3.896)):
        fragment(s,hue(r,"core",14),r,x+.02,u-.014,a+.015,b-.016,
                 NE[202]-.15,NE[203],.824,3)
    finish(s,"remains-202-203",root,display_layer="back-west")
    # Windblown deposits in joints and small chips along the summit.
    s=skin()
    for j in range(307):
        a=sample(r,0,tau)
        d=sample(r,.19,4.24)
        x=d*cos(a)
        y=d*sin(a)
        if hypot(x-MAST[0],y-MAST[1])<.22 or hypot(x-E1[0],y-E1[1])<.219:continue
        m=sample(r,.012,.079)
        for x0,x1,y0,y1,high in beds:
            if x0+.146<x<x1-.146 and y0+.145<y<y1-.145:
                oval(s,pick(r,("dust","talus","core0","core3")),(x,y,high-.20*m),
                     (m*1.53,m,.85*m),7,4,.245)
    finish(s,"summit-detritus",root,display_layer="back-west")

# Assembly: summit_mast
def summit_mast(root):
    x,y=MAST
    h=PLATFORM
    # The reference fixes the pole base in plan. The height and brace
    # lengths are scaled from the two people in the AERA photograph.
    s=skin()
    box(s,"aged",(x,y,h+2.164),(.109,.116,4.422),.162,.005)
    box(s,"rust",(x,y,h+.008),(.173,.194,.039),.162,.003)
    for side in (-1,1):
        box(s,"iron",(x+side*.073,y,h+.096),(.014,.197,.115),.162,.003)
    for angle in (.037,2.56,4.546):
        a=cos(angle)
        b=sin(angle)
        d=3.349 if angle!=4.546 else 3.011
        ex,ey=x+d*a,y+d*b
        p=(ex,ey,h+.004)
        q=(x+.088*a,y+.088*b,h+3.265)
        beam(s,"aged",p,q,.09,.113)
        box(s,"iron",p,(.24,.153,.067),angle,.004)
        box(s,"rust",(q[0],q[1],q[2]+.027),(.112,.119,.066),angle,.004)
        for end in (p,q):
            xx,yy,zz=end
            for j in (-1,1):
                rod(s,"iron",(xx-.064*b,yy+.064*a,zz+.024*j),
                    (xx+.064*b,yy-.064*a,zz+.024*j),.008,12)
                rod(s,"rust",(xx-.081*b,yy+.081*a,zz+.024*j),
                    (xx-.06*b,yy+.06*a,zz+.024*j),.013,6)
    for j in (-1,1):
        rod(s,"iron",(x-.109,y+j*.058,h+.097),(x+.104,y+j*.058,h+.097),.006,12)
    for i in range(3):
        box(s,"iron",(x,y,h+3.134+.118*i),(.115,.122,.014),.162,.001)
    finish(s,"gill-survey-mast",root,display_layer="back-west")
    x,y=E1
    h-=.008
    s=skin()
    # A broken patch of sandy infill in the depression, partly
    # covering the copper plug and flush at the perimeter.
    rr=[932771]
    for i in range(4):
        ring0=[]
        for j in range(69):
            a=tau*j/69
            w=(.037,.083,.138,.198)[i]*sample(rr,.936,1.088)
            z=h-(.0005,.001,.004,.016)[i]+sample(rr,-.0019,.0019)
            ring0.append((x+w*cos(a),y+.73*w*sin(a),z))
        if i:loft(s,"sand",[ring0,before],smooth=True)
        before=ring0
    drum(s,"rust",.043,h-.102,h+.007,64,(x,y,0),.003)
    for j in range(177):
        a=sample(rr,0,tau)
        w=sample(rr,.075,.19)
        z=h-.004-.061*(w-.09)+sample(rr,-.007,.001)
        d=sample(rr,.002,.009)
        oval(s,pick(rr,("sand","talus","core0")),(x+w*cos(a),y+.73*w*sin(a),z),
             (d,d*1.62,d),7,4,.195)
    drum(s,"copper",.048,h+.001,h+.015,60,(x,y,0),.003)
    drum(s,"bronze",.018,h+.015,h+.017,44,(x,y,0),.001)
    for j in (0,pi/2):
        box(s,"deep",(x,y,h+.01705),(.032,.0013,.00036),j)
    ring(s,"iron",.039,h+.0149,.0011,60,6,(x,y,0))
    finish(s,"gpmp-e1",root,display_layer="back-west")
    if abs(hypot(x-MAST[0],y-MAST[1])-2.413)>.001:
        raise RuntimeError("Recheck GPMP vector")

# Assembly: surveyed_court
def surveyed_court(root):
    for k in range(4):
        if k==0 or k==2:
            t=CUT if k==0 else -CUT
            for a,b in ((-112,t),(t,112)):
                podium_piece(root,k,a,b,camera_side(k,(a+b)*.5))
        else:
            podium_piece(root,k,-112,112,camera_side(k,0))
        corner_socket(root,k)

# Assembly: court_notice
def court_notice(root):
    # Reworded bilingual visitor information. The steel board is placed
    # just east of the surviving smooth stones. Its position varies by year.
    spans=[
        # Do not climb
        (23,33,
         "112,4 120,5 154,4|0,11 79,4 112,4 120,5 153,5|0,13 79,4 112,4 120,5 153,5|0,15 79,4 112,4 120,5 153,5|0,15 79,4 112,4 153,5|"
         "0,5 10,6 24,5 52,3 66,5 78,6 102,5 112,4 136,2 144,3 153,5 161,3|0,5 11,6 22,9 44,5 50,7 64,9 77,11 100,9 112,4 120,5 128,5 134,6 143,6 153,5 159,7|"
         "0,5 11,6 21,11 44,14 63,11 77,11 98,12 112,4 120,5 128,22 153,14|0,5 12,5 20,13 44,14 62,13 77,11 98,12 112,4 120,5 128,22 153,14|"
         "0,5 12,5 19,6 28,6 44,7 52,6 61,6 70,5 78,6 97,6 107,3 112,4 120,5 128,6 135,8 144,6 153,6 162,6|"
         "0,5 12,5 19,5 29,5 44,5 53,6 61,5 71,5 79,4 97,5 112,4 120,5 128,5 136,6 145,5 153,5 163,5|0,5 12,5 19,5 29,5 44,5 54,5 61,5 71,5 79,4 96,5 112,4 120,5 128,5 137,5 145,5 153,5 163,5|"
         "0,5 12,5 19,5 29,5 44,5 54,5 61,5 71,5 79,4 96,5 112,4 120,5 128,5 137,5 145,5 153,5 163,5|0,5 12,5 19,5 29,5 44,5 54,5 61,5 71,5 79,4 96,5 112,4 120,5 128,5 137,5 145,5 153,5 163,5|"
         "0,5 11,6 19,5 29,5 44,5 54,5 61,5 71,5 79,4 96,5 112,4 120,5 128,5 137,5 145,5 153,5 163,5|0,5 10,6 19,5 29,5 44,5 54,5 61,5 71,5 79,4 96,6 112,4 120,5 128,5 137,5 145,5 153,5 163,5|"
         "0,5 9,7 19,5 29,5 44,5 54,5 61,5 70,6 79,5 97,5 108,2 112,4 120,5 128,5 137,5 145,5 153,5 162,6|"
         "0,15 20,6 27,6 44,5 54,5 62,6 69,6 79,6 86,2 97,7 106,4 112,4 120,5 128,5 137,5 145,5 153,14|0,14 20,13 44,5 54,5 62,13 79,9 98,12 112,4 120,5 128,5 137,5 145,5 153,14|"
         "0,13 21,11 44,5 54,5 63,11 80,8 99,11 112,4 120,5 128,5 137,5 145,5 153,13|0,9 23,7 45,4 54,4 65,7 81,7 101,7 112,4 120,4 128,4 137,4 146,4 154,4 159,5"),
        # ممنوع التسلق
        (372,20,
         "30,4 82,3 90,3|30,4 82,3 89,4|15,1 19,1 30,4 82,3 89,4|15,2 18,2 30,4 82,3 89,4|15,2 19,1 30,4 82,3 89,4 110,6|30,4 82,3 89,4 108,8|"
         "30,4 70,2 73,3 82,3 89,4 107,9 141,2|30,4 70,2 73,2 82,3 89,4 106,10 141,2|16,5 30,4 82,3 89,4 106,10 126,6 153,5 171,5|"
         "15,8 30,4 61,4 82,3 89,4 106,4 125,8 152,8 170,7|14,9 30,4 61,4 82,3 89,4 106,4 124,10 151,10 169,9|"
         "14,10 30,4 44,4 52,4 61,4 71,4 82,3 89,4 106,4 114,4 124,10 141,3 151,10 168,11|13,4 20,4 30,4 44,4 52,4 61,4 71,4 82,3 89,4 106,12 124,4 130,5 140,4 150,5 157,5 168,4 175,4|"
         "13,4 20,4 30,4 44,4 52,4 61,4 71,4 81,4 89,4 107,11 124,4 131,4 140,4 150,4 158,5 168,4 176,4|1,3 13,5 21,4 30,5 44,4 52,5 60,5 71,5 81,4 89,4 107,10 124,4 131,4 140,5 150,4 158,5 168,4 176,4|"
         "0,4 14,11 28,8 43,6 51,7 59,7 69,8 80,5 89,4 106,7 124,11 139,7 149,6 158,7 167,6 175,5|0,4 14,71 89,4 105,5 124,56|"
         "0,4 15,69 89,4 105,4 125,54|0,4 16,68 89,4 105,4 127,52|0,5 19,12 33,12 47,7 55,7 63,9 74,9 89,4 105,4 129,13 143,9 153,7 163,15|"
         "0,6 17,7 25,4 35,8 49,3 57,3 65,5 76,5 90,3 105,5 128,12 145,5 155,3 164,4 172,4|1,23 105,15 122,12|1,22 106,14 122,11|2,20 107,13 122,10|"
         "3,17 108,12 122,8|6,12 110,9 122,5"),
        # No indoor photography
        (23,74,
         "0,4 9,3 33,4 59,4 117,4 209,4|0,5 9,4 33,4 59,4 117,4 142,4 209,4|0,6 9,4 34,3 59,4 117,4 142,4 209,4|0,6 9,4 59,4 117,4 142,4 209,4|"
         "0,7 9,4 17,7 33,4 40,3 44,5 54,9 67,6 79,7 90,3 95,2 104,4 109,5 117,4 122,4 131,7 141,8 152,7 164,9 176,3 181,2 185,7 196,4 201,5 209,4 214,4 221,3 228,4|"
         "0,7 9,4 16,9 33,4 39,11 53,10 66,9 78,9 90,7 104,10 117,10 130,9 141,8 151,9 163,10 176,7 184,9 196,10 209,10 221,4 228,4|"
         "0,3 4,4 9,4 15,4 21,4 33,4 39,11 52,11 65,4 71,4 77,5 83,5 90,7 104,11 117,10 130,4 136,4 142,7 150,5 156,5 163,5 169,4 176,7 184,3 189,5 196,11 209,10 221,4 228,3|"
         "0,3 5,8 15,4 22,4 33,4 39,4 46,4 52,4 59,4 64,4 72,4 77,4 84,4 90,4 104,4 111,4 117,4 124,4 129,4 136,4 142,4 150,4 157,4 162,4 170,3 176,4 190,4 196,4 203,4 209,4 216,3 222,3 227,4|"
         "0,4 5,8 14,4 22,4 33,4 39,4 46,4 52,3 59,4 64,4 72,4 77,3 84,4 90,3 104,4 112,3 117,4 124,4 129,4 137,4 142,4 150,4 158,3 162,4 169,4 176,3 186,8 196,4 203,4 209,4 216,3 222,4 227,4|"
         "0,4 6,7 14,4 22,4 33,4 39,4 46,4 52,3 59,4 64,4 72,4 77,3 84,4 90,3 104,4 112,3 117,4 124,4 129,4 137,4 142,4 150,4 158,3 162,4 169,4 176,3 184,10 196,4 204,3 209,4 216,3 222,4 227,3|"
         "0,4 6,7 14,4 22,4 33,4 39,4 46,4 52,3 59,4 64,4 72,4 77,3 84,4 90,3 104,4 112,3 117,4 124,4 129,4 137,4 142,4 150,4 158,3 162,4 170,3 176,3 184,4 190,4 196,4 203,4 209,4 216,3 223,7|"
         "0,4 7,6 15,3 22,4 33,4 39,4 46,4 52,4 59,4 64,4 72,4 77,4 84,4 90,3 104,4 111,4 117,4 124,4 129,4 137,3 142,4 150,4 157,4 162,4 169,4 176,3 183,4 190,4 196,4 203,4 209,4 216,3 223,7|"
         "0,4 7,6 15,4 21,4 33,4 39,4 46,4 52,5 58,5 65,4 71,4 77,4 83,5 90,3 104,4 110,5 117,4 124,4 130,4 136,4 142,5 150,4 157,4 163,10 176,3 183,5 190,4 196,4 202,5 209,4 216,3 224,5|"
         "0,4 8,5 16,9 33,4 39,4 46,4 52,11 65,10 78,9 90,3 104,10 117,4 124,4 130,9 143,6 151,9 163,10 176,3 184,10 196,10 209,4 216,3 224,5|"
         "0,4 9,4 17,7 33,4 39,4 46,4 53,10 66,8 79,7 90,3 104,9 117,4 124,4 131,7 143,6 152,7 164,9 176,3 184,10 196,9 209,4 216,3 224,4|"
         "19,2 55,1 69,2 81,3 104,4 134,2 154,3 169,4 186,2 196,4 224,4|104,4 163,3 168,5 196,4 224,4|104,4 163,9 196,4 223,4|"
         "104,4 163,8 196,4 223,4"),
        # ممنوع التصوير بالداخل
        (306,61,
         "12,3 38,3 60,4 67,4 158,4 165,4|12,3 38,3 60,4 67,4 158,4 165,4|12,3 38,3 60,4 67,4 158,4 165,4|12,3 27,2 38,3 60,4 67,4 158,4 165,4|"
         "12,3 27,2 38,3 60,4 67,4 158,4 165,4 183,6|12,3 38,3 48,4 60,4 67,4 148,2 151,2 158,4 165,4 181,9 212,2|"
         "12,3 20,2 38,3 49,4 60,4 67,4 136,4 148,2 151,2 158,4 165,4 181,9 212,2|12,3 19,8 38,3 49,4 60,4 67,4 113,5 134,8 158,4 165,4 180,9 198,5 222,5 238,5|"
         "12,3 19,10 34,1 38,3 49,4 60,4 67,4 76,4 104,3 112,7 132,11 158,4 165,4 180,4 197,7 221,7 237,7|"
         "12,3 19,12 32,3 38,3 50,4 60,4 67,4 76,4 104,3 111,8 131,12 158,4 165,4 180,4 189,1 197,8 220,9 236,9|"
         "12,3 24,11 38,3 50,4 60,4 67,4 76,4 94,3 104,3 111,9 131,5 139,4 149,4 158,4 165,4 180,4 186,5 196,4 201,5 211,4 220,10 236,10|"
         "12,3 28,7 38,3 50,4 60,4 67,4 76,4 94,4 104,3 110,4 116,4 125,2 130,4 140,4 149,4 158,4 165,4 181,10 196,3 202,4 211,4 220,3 226,4 235,4 242,4|"
         "12,4 27,6 38,3 51,4 60,4 67,4 76,4 94,4 104,3 110,4 117,3 125,3 129,4 140,4 149,4 158,4 165,4 181,9 196,4 202,4 211,4 220,3 227,4 235,4 243,3|"
         "0,4 12,4 24,7 38,3 50,5 59,4 67,5 75,5 95,4 103,4 111,10 124,8 138,6 148,6 157,5 165,4 180,7 196,10 210,6 219,5 227,5 235,5 242,4|"
         "0,4 12,18 38,3 45,18 68,11 95,12 111,50 165,4 180,4 197,49|0,3 12,16 38,3 45,18 68,11 95,11 112,49 165,4 179,4 197,49|"
         "0,3 12,14 38,3 45,17 69,9 95,11 113,47 165,4 179,4 199,30 230,15|0,4 11,13 38,3 45,6 53,8 70,7 94,11 115,24 142,8 152,7 165,4 179,4 201,11 214,7 222,6 231,6 238,6|"
         "0,5 10,5 91,7 113,7 180,5 191,2 199,6 225,1|0,15 89,8 109,10 180,13 195,10|1,13 75,2 89,7 101,2 104,2 109,9 181,12 194,10|"
         "1,12 75,2 89,6 101,1 104,1 109,8 181,12 194,8|3,9 89,4 109,5 183,9 194,6"),
        # No smoking
        (23,113,
         "81,4 94,4|0,6 10,4 81,4 94,4|0,6 10,4 81,4 94,4|0,7 10,4 81,4|0,7 10,4 20,4 39,5 53,3 60,3 71,5 81,4 107,3 117,4|"
         "0,8 10,4 18,8 37,8 47,10 59,6 69,9 81,4 88,5 94,4 101,10 116,10|0,8 10,4 17,10 36,9 47,18 68,10 81,4 87,5 94,4 101,11 115,11|"
         "0,4 5,4 10,4 16,5 23,5 36,4 43,2 47,18 68,4 75,4 81,4 86,5 94,4 101,11 114,5 121,5|0,4 5,9 16,4 24,4 35,5 47,4 54,4 61,5 67,5 75,4 81,9 94,4 101,4 108,4 114,4 122,4|"
         "0,4 6,8 16,4 24,4 36,7 47,4 54,4 61,5 67,4 76,4 81,8 94,4 101,4 108,4 114,4 122,4|0,4 6,8 16,4 24,4 36,9 47,4 54,4 62,4 67,4 76,4 81,8 94,4 101,4 108,4 114,4 122,4|"
         "0,4 7,7 16,4 24,4 37,9 47,4 54,4 62,4 67,4 76,4 81,9 94,4 101,4 108,4 114,4 122,4|0,4 7,7 16,4 24,4 41,5 47,4 54,4 62,4 67,4 75,4 81,4 86,5 94,4 101,4 108,4 114,4 122,4|"
         "0,4 8,6 16,5 23,5 35,2 42,4 47,4 54,4 62,4 68,4 75,4 81,4 87,4 94,4 101,4 108,4 114,12|0,4 9,5 17,10 35,10 47,4 54,4 62,3 68,11 81,4 87,5 94,4 101,4 108,4 115,11|"
         "0,4 9,5 18,8 35,10 47,4 54,4 61,5 69,9 81,4 88,5 94,4 101,4 108,4 116,10|0,4 10,3 19,6 37,6 48,3 55,3 62,3 71,5 82,3 89,4 95,3 101,4 109,3 118,1 122,4|"
         "121,4|115,10|115,9|115,8"),
        # ممنوع التدخين
        (373,100,
         "81,3 89,3|81,4 89,3|81,4 89,3|81,4 89,3|42,2 81,4 89,3 110,5|42,2 57,4 81,4 89,3 107,9|57,5 69,2 72,3 81,4 89,3 106,9 140,3|"
         "33,4 58,4 69,2 73,2 81,4 89,3 106,10 140,3|8,2 33,8 58,4 81,4 89,3 105,10 125,6 152,5 170,5|8,2 33,10 58,5 81,4 89,3 105,4 124,8 151,8 169,7|"
         "33,12 48,2 58,5 81,4 89,3 105,4 123,10 150,10 168,9|24,4 33,17 59,4 70,4 81,4 89,3 105,4 113,4 123,10 140,3 150,10 167,11|"
         "24,4 41,9 59,4 70,4 81,4 89,3 105,12 123,4 129,5 140,4 149,5 156,5 167,5 174,4|0,4 14,4 24,4 42,7 59,5 70,4 81,3 89,3 106,11 123,4 130,4 139,5 149,4 157,5 167,4 175,4|"
         "0,4 14,4 24,5 40,8 60,4 70,5 80,4 89,3 106,10 123,4 130,4 139,5 149,4 157,5 167,4 175,4|0,4 14,5 23,7 37,9 59,6 69,7 79,5 89,3 105,7 123,12 138,7 148,6 157,7 166,6 174,5|"
         "0,4 14,30 53,31 89,3 104,5 124,55|0,4 14,28 53,30 89,3 104,4 124,54|0,4 14,27 53,30 89,3 104,4 126,52|"
         "0,4 13,13 27,11 53,8 62,9 73,9 89,3 104,4 128,13 142,9 152,7 162,15|0,6 12,12 29,7 53,6 63,7 75,5 89,3 104,5 118,1 127,7 135,4 144,5 154,4 163,4 171,4|"
         "1,16 105,14 121,12|1,16 23,1 26,2 105,14 121,11|2,14 22,3 26,2 106,13 121,10|3,12 23,1 107,12 121,8|"
         "5,8 109,9 121,5"),
        # Excavations closed
        (23,154,
         "97,5 169,5 228,4|0,12 87,5 97,5 169,5 228,4|0,12 87,5 97,5 169,5 228,4|0,12 87,5 169,5 228,4|0,5 87,5 169,5 228,4|"
         "0,5 14,5 23,5 33,7 43,10 56,5 66,5 73,9 86,10 97,5 107,8 120,4 126,5 138,8 159,8 169,5 179,8 194,8 207,8 222,10|"
         "0,5 14,5 22,6 31,10 43,11 57,4 66,4 72,11 86,10 97,5 106,10 120,12 136,10 157,10 169,5 178,10 192,10 206,10 220,12|"
         "0,12 15,5 22,5 30,11 43,12 57,5 66,4 72,12 86,10 97,5 105,12 120,13 136,10 156,11 169,5 177,12 192,10 205,12 220,12|"
         "0,12 16,10 30,5 39,2 43,2 50,5 57,5 65,5 72,2 79,5 87,5 97,5 104,5 112,5 120,6 127,6 135,5 144,2 156,5 165,2 169,5 176,5 184,5 191,5 200,2 204,5 213,4 219,6 227,5|"
         "0,12 16,9 29,5 40,1 50,5 58,4 65,4 80,4 87,5 97,5 104,5 113,5 120,5 128,5 135,5 155,5 169,5 176,5 185,5 191,5 204,4 213,4 219,5 228,4|"
         "0,12 17,8 29,5 45,10 58,5 65,4 74,10 87,5 97,5 104,5 113,5 120,5 129,4 135,9 155,5 169,5 176,4 185,5 191,8 204,13 219,4 228,4|"
         "0,5 18,6 29,5 43,12 58,5 64,5 73,11 87,5 97,5 104,4 113,5 120,5 129,4 136,10 155,5 169,5 176,4 185,5 192,10 204,13 219,4 228,4|"
         "0,5 18,6 29,5 43,12 59,4 64,4 72,12 87,5 97,5 104,4 113,5 120,5 129,4 137,9 155,5 169,5 176,4 185,5 193,9 204,13 219,4 228,4|"
         "0,5 17,8 29,5 42,5 50,5 59,9 71,5 80,4 87,5 97,5 104,5 113,5 120,5 129,4 139,8 155,5 169,5 176,4 185,5 194,9 204,4 219,4 228,4|"
         "0,5 16,9 29,5 42,5 50,5 60,8 71,5 80,4 87,5 97,5 104,5 113,5 120,5 129,4 142,5 155,5 169,5 176,5 185,5 198,5 204,5 219,4 228,4|"
         "0,12 16,10 30,5 39,2 42,5 50,5 60,7 71,5 79,5 87,5 97,5 104,5 112,5 120,5 129,4 135,2 142,5 156,5 165,2 169,5 176,5 184,5 191,2 198,5 204,6 215,2 219,5 227,5|"
         "0,12 15,5 22,5 30,11 42,13 60,7 71,13 88,8 97,5 105,12 120,5 129,4 135,11 156,11 169,5 177,12 191,11 205,12 219,13|"
         "0,12 14,5 22,6 31,10 43,12 61,5 72,12 88,8 97,5 106,10 120,5 129,4 135,11 157,10 169,5 178,10 191,11 206,11 220,12|"
         "0,12 14,5 23,5 33,8 44,5 51,4 61,5 73,5 80,4 89,7 97,5 107,8 120,5 129,4 136,8 159,8 169,5 179,8 192,8 208,8 221,5 228,4"),
        # ممنوع دخول الحفائر
        (306,140,
         "25,3 70,4 78,4 107,4|17,3 25,4 70,4 78,4 107,4|16,4 25,4 38,2 70,4 78,4 107,4|16,1 25,4 38,2 70,4 78,4 107,4|"
         "16,4 25,4 70,4 78,4 107,4 138,2 177,5|16,4 25,4 70,4 78,4 107,4 138,2 175,8|25,4 70,4 78,4 107,4 152,1 174,9 208,2|"
         "25,4 37,5 49,3 70,4 78,4 107,4 130,3 152,3 173,10 208,2|25,4 35,8 48,9 70,4 78,4 107,4 117,5 129,8 152,4 173,10 193,5 220,5 237,5|"
         "17,4 25,4 35,9 48,11 70,4 78,4 94,4 107,4 116,7 129,11 152,6 172,5 192,7 218,8 236,8|17,4 25,4 34,11 48,13 63,3 70,4 78,4 94,4 107,4 115,9 129,13 144,3 152,7 172,4 191,9 218,9 235,10|"
         "6,3 17,4 25,4 34,4 40,5 48,18 70,4 78,4 94,4 107,4 115,10 129,18 154,6 173,3 180,4 191,10 207,4 217,11 235,10|"
         "6,4 17,4 25,4 34,4 41,4 56,10 70,4 78,4 94,3 107,4 114,4 121,4 137,10 156,4 173,11 190,4 197,4 207,4 217,4 223,5 234,5 241,5|"
         "6,4 17,4 25,4 34,5 40,5 58,7 70,4 78,4 94,3 107,4 114,4 121,4 139,7 157,4 174,10 190,4 197,4 207,4 217,4 224,5 234,4 242,4|"
         "7,4 16,5 25,4 35,9 55,8 70,4 78,4 94,4 106,5 114,5 121,5 136,8 157,4 173,10 190,5 197,5 207,4 216,5 225,5 234,4 242,4|"
         "7,5 15,5 25,5 35,9 52,10 69,5 78,4 94,6 104,7 115,11 133,9 156,5 172,7 191,11 205,8 216,6 224,7 233,6 242,4|"
         "7,13 25,49 78,4 94,16 115,25 149,12 172,5 191,55|7,13 26,47 78,4 94,16 116,23 149,12 172,4 192,54|"
         "7,12 26,30 59,14 78,4 95,14 117,20 149,11 171,4 193,52|6,12 27,11 41,13 60,12 78,4 96,11 120,15 149,10 172,4 196,12 210,17 229,7 237,7|"
         "4,6 11,5 29,6 44,7 62,7 78,4 100,3 119,6 126,6 149,7 172,5 185,1 195,6 202,4 212,4 221,4 231,3 239,3|0,9 113,11 172,14 189,11|"
         "0,9 113,10 173,13 189,10|0,8 113,9 173,13 189,9|0,6 113,7 174,12 189,7|0,4 113,5 176,9 189,5"),
        # Keep the site clean
        (23,193,
         "69,4 113,4 160,3|0,4 8,5 61,3 69,4 113,5 120,4 159,4|0,4 7,5 60,4 69,4 113,4 120,4 159,4|0,4 7,5 60,4 69,4 120,4 159,4|"
         "0,4 6,5 18,4 31,4 46,3 60,5 69,4 75,3 86,5 105,5 120,5 132,5 152,4 159,4 169,5 181,5 198,3|0,4 5,5 16,8 29,8 40,11 59,9 69,11 84,9 103,8 113,4 119,9 130,9 150,8 159,4 167,9 179,9 192,10|"
         "0,4 5,4 15,10 28,10 40,11 59,9 69,11 83,10 102,9 113,4 119,9 129,10 149,9 160,3 166,10 179,10 192,11|"
         "0,8 14,4 21,4 27,4 34,4 40,5 47,5 60,5 69,11 83,4 90,4 102,4 110,1 113,4 120,4 129,4 136,4 148,5 156,2 160,3 166,4 173,4 179,2 185,4 192,11|"
         "0,8 14,4 22,4 27,4 35,4 40,4 48,4 60,4 69,4 76,5 82,4 90,4 102,4 113,4 120,4 128,4 136,4 148,4 160,3 165,4 173,4 185,4 192,4 199,4|"
         "0,9 14,12 27,12 40,4 48,4 60,4 69,4 77,4 82,12 102,8 113,4 120,4 128,12 147,4 159,4 165,12 180,9 192,4 199,4|"
         "0,10 14,12 27,12 40,4 48,4 60,4 69,4 77,4 82,12 102,9 113,4 120,4 128,12 147,4 159,4 165,12 179,10 192,4 199,4|"
         "0,4 5,5 14,4 27,4 40,4 48,4 60,4 69,4 77,4 82,5 103,9 113,4 120,4 128,4 147,4 159,4 165,5 178,5 185,4 192,4 199,4|"
         "0,4 6,5 14,4 27,4 40,4 48,4 60,4 69,4 77,4 82,4 107,5 113,4 120,4 128,4 147,5 159,4 165,4 178,4 185,4 192,4 199,4|"
         "0,4 7,5 14,5 24,2 27,5 37,1 40,4 47,5 60,5 69,4 77,4 83,4 92,2 101,2 108,4 113,4 120,4 129,4 138,2 148,4 156,2 160,3 166,4 175,2 178,4 185,4 192,4 199,4|"
         "0,4 7,5 15,11 28,10 40,11 61,7 69,4 77,4 83,11 102,10 113,4 120,8 129,11 148,10 160,3 166,11 178,11 192,4 199,4|"
         "0,4 8,5 16,10 29,9 40,10 61,7 69,4 77,4 84,10 102,9 113,4 121,7 130,10 149,9 159,4 167,10 179,10 192,4 199,4|"
         "0,4 9,4 18,6 30,7 40,4 45,4 63,5 70,3 77,3 86,7 103,6 114,3 122,5 132,7 151,6 160,3 169,7 180,4 186,3 192,4 200,3|40,4|40,4|40,4|"
         "40,4"),
        # حافظ على النظافة
        (325,180,
         "21,2 189,3|21,2 189,3|4,2 7,2 32,4 43,3 76,4 83,4 129,4 165,4 201,4|4,1 7,2 32,4 43,3 76,4 83,4 129,4 165,4 201,4|"
         "32,4 43,3 76,4 83,4 129,4 165,4 201,4|20,5 32,4 43,3 49,2 76,4 83,4 129,4 165,4 171,3 189,4 201,4|"
         "10,3 19,7 32,4 43,3 49,2 76,4 83,4 129,4 165,4 172,1 188,7 201,4|4,9 18,9 32,4 43,3 66,2 76,4 83,4 129,4 144,4 165,4 187,9 201,4|"
         "2,11 18,10 32,4 43,3 52,3 66,2 76,4 83,4 129,4 141,10 165,4 175,2 187,9 201,4|1,12 18,4 24,4 32,4 43,3 49,8 76,4 83,4 129,4 140,11 165,4 172,8 186,5 192,5 201,4 209,8|"
         "1,12 18,4 25,4 32,4 43,3 48,10 76,4 83,4 114,5 129,4 139,12 165,4 171,10 186,4 193,4 201,4 209,10|"
         "0,5 9,4 18,4 25,4 32,4 43,16 76,4 83,4 112,8 129,4 139,12 165,16 186,5 193,5 201,4 209,12 225,2|"
         "0,4 9,4 18,11 32,4 43,16 66,3 76,4 83,4 111,10 129,4 139,4 165,17 187,11 201,4 209,18|0,4 9,4 19,10 32,4 43,8 55,4 65,4 76,4 83,4 111,11 129,4 139,3 165,8 178,4 187,11 201,4 216,11|"
         "0,13 20,9 32,4 43,6 56,3 65,4 76,3 83,4 111,4 118,4 129,4 139,3 165,7 178,4 188,10 201,4 219,7|0,13 24,5 32,5 43,5 55,4 65,5 75,4 83,4 99,4 111,4 119,4 129,5 139,4 150,3 165,6 178,4 193,5 201,4 217,8|"
         "1,13 23,6 33,4 42,5 53,6 64,6 75,4 83,4 99,4 112,5 120,4 128,6 139,5 145,8 165,5 176,6 192,5 201,5 215,8|"
         "2,7 10,18 33,46 83,4 99,4 113,5 120,33 161,36 202,19|10,17 33,46 83,4 99,4 114,5 121,32 161,35 202,17|"
         "11,15 34,44 83,4 99,4 115,4 122,31 161,34 203,15|11,14 35,21 57,10 68,9 83,4 99,4 114,5 123,8 132,17 161,17 180,14 203,13|"
         "13,10 36,17 59,6 69,7 83,4 99,20 124,5 133,12 161,15 181,11 205,8|99,19|100,17|101,15|103,10"),
        # Do not touch
        (23,233,
         "157,5|0,12 80,3 99,3 157,5|0,14 79,5 98,5 157,5|0,15 79,5 98,5 157,5|0,16 79,5 98,5 157,5|0,5 10,6 24,5 53,3 66,5 79,5 98,5 113,5 148,4 157,5 165,3|"
         "0,5 11,6 22,9 45,5 51,6 64,9 77,11 96,11 111,9 125,5 135,4 145,10 157,5 163,7|0,5 12,5 21,12 45,13 63,11 77,11 96,11 110,11 125,5 135,4 144,11 157,13|"
         "0,5 12,6 20,13 45,13 62,13 77,11 96,11 109,13 125,5 135,4 143,12 157,14|0,5 12,6 20,5 29,5 45,6 53,6 62,5 70,6 79,5 98,5 108,6 117,6 125,5 135,4 142,6 153,2 157,6 165,6|"
         "0,5 12,6 19,6 29,5 45,5 54,5 61,5 71,5 79,5 98,5 108,5 118,5 125,5 135,4 142,5 154,1 157,5 166,5|"
         "0,5 12,6 19,5 29,5 45,5 54,5 61,5 71,5 79,5 98,5 108,5 118,5 125,5 135,4 142,5 157,5 166,5|0,5 12,6 19,5 30,5 45,5 54,5 61,5 71,5 79,5 98,5 108,5 118,5 125,5 135,4 142,5 157,5 166,5|"
         "0,5 12,5 19,5 30,5 45,5 54,5 61,5 71,5 79,5 98,5 108,5 118,5 125,5 135,4 142,5 157,5 166,5|0,5 12,5 19,5 30,5 45,5 54,5 61,5 71,5 79,5 98,5 108,5 118,5 125,5 135,4 142,5 157,5 166,5|"
         "0,5 11,6 19,5 29,5 45,5 54,5 61,5 71,5 79,5 98,5 108,5 118,5 125,5 135,4 142,5 157,5 166,5|0,5 9,7 20,5 29,5 45,5 54,5 61,6 71,5 79,5 98,5 108,5 118,5 125,6 134,5 142,6 153,2 157,5 166,5|"
         "0,15 20,6 28,6 45,5 54,5 62,6 69,6 79,6 86,2 98,6 105,2 109,6 116,6 126,13 143,7 151,4 157,5 166,5|"
         "0,14 21,12 45,5 54,5 62,13 79,9 98,9 109,13 126,13 143,12 157,5 166,5|0,13 22,10 45,5 54,5 63,11 80,8 99,8 110,11 127,12 144,11 157,5 166,5|"
         "0,10 23,7 45,4 54,5 65,7 81,7 100,7 112,7 128,5 135,4 146,8 157,5 166,5"),
        # لا تلمس الأحجار
        (388,220,
         "53,3|53,1|53,1|52,4|12,3 62,3 69,2 131,2 161,3|12,3 53,3 62,3 68,4 130,4 152,3 161,3|12,3 53,4 62,3 68,4 130,4 152,4 161,3|"
         "12,3 54,3 62,3 68,4 130,4 137,2 140,2 153,3 161,3|12,3 54,3 62,3 68,4 130,4 137,2 140,2 153,4 161,3|12,3 54,4 62,3 68,4 130,4 154,3 161,3|"
         "12,3 19,3 36,3 55,3 62,3 68,4 130,4 154,3 161,3|12,3 19,7 36,7 55,4 62,3 68,4 108,1 117,5 130,4 140,2 154,4 161,3|"
         "12,3 19,9 32,2 36,9 49,1 56,3 62,3 68,4 107,3 116,7 130,4 139,3 155,3 161,3|12,3 19,15 36,15 56,3 62,3 68,4 93,3 101,2 107,3 116,8 130,4 139,3 155,4 161,3|"
         "5,3 12,3 25,9 42,9 56,4 62,3 68,4 93,3 100,3 107,3 115,10 130,4 139,3 156,3 161,3|5,4 12,3 27,6 44,6 57,3 62,3 68,4 82,3 93,3 100,3 107,3 115,3 122,3 130,4 139,3 156,3 161,3|"
         "5,4 12,4 25,6 42,6 57,8 68,4 82,3 93,4 100,4 107,4 115,4 122,4 130,4 139,3 156,8|6,3 12,34 53,12 68,4 81,4 93,27 121,21 153,11|"
         "6,3 13,32 53,11 68,4 81,4 93,49 152,11|5,4 13,13 28,15 53,10 68,4 81,4 93,48 152,11|5,4 14,10 28,13 53,9 68,4 82,3 92,9 102,6 109,15 125,7 133,7 152,9|"
         "3,5 16,5 31,7 54,5 69,2 82,5 91,5 98,1 104,2 111,3 119,3 127,2 135,3 153,5|0,8 82,13|0,7 24,2 83,12|0,6 24,2 84,10|"
         "0,3 85,7"),
        # No writing on walls
        (23,273,
         "65,4 80,4 186,4 193,4|0,5 10,4 65,4 72,3 80,4 186,4 193,4|0,6 10,4 65,4 71,4 80,4 186,4 193,4|0,7 10,4 71,4 186,4 193,4|"
         "0,7 10,4 19,5 62,1 71,5 93,3 103,3 124,4 140,3 175,6 186,4 193,4 202,5|0,8 10,4 18,8 35,4 42,4 50,4 55,4 60,3 65,4 70,9 80,4 87,10 102,10 122,8 134,10 153,4 161,4 168,4 173,10 186,4 193,4 200,8|"
         "0,8 10,4 17,10 35,4 42,5 49,4 55,8 65,4 70,9 80,4 87,11 101,11 121,10 134,11 153,4 160,5 168,3 173,10 186,4 193,4 199,9|"
         "0,4 5,4 10,4 16,5 23,4 36,4 42,5 49,4 55,8 65,4 71,5 80,4 87,11 100,5 107,5 120,5 127,5 134,11 154,4 160,5 167,4 174,1 179,5 186,4 193,4 199,4 207,1|"
         "0,4 5,4 10,4 16,4 24,4 36,4 42,5 49,4 55,5 65,4 71,4 80,4 87,4 94,4 100,4 108,4 120,4 128,4 134,4 141,4 154,4 160,5 167,4 180,4 186,4 193,4 199,4|"
         "0,4 6,8 16,4 24,4 36,4 41,7 49,4 55,4 65,4 71,4 80,4 87,4 94,4 100,4 108,4 120,4 128,4 134,4 141,4 154,4 159,7 167,4 175,9 186,4 193,4 199,8|"
         "0,4 6,8 15,5 24,4 36,4 41,3 45,3 49,3 55,4 65,4 71,4 80,4 87,4 94,4 100,4 108,4 120,4 128,4 134,4 141,4 154,4 159,3 163,3 167,3 173,11 186,4 193,4 199,9|"
         "0,4 7,7 16,4 24,4 37,7 45,7 55,4 65,4 71,4 80,4 87,4 94,4 100,4 108,4 120,4 128,4 134,4 141,4 155,7 163,7 173,5 180,4 186,4 193,4 201,8|"
         "0,4 7,7 16,4 24,4 37,7 45,7 55,4 65,4 71,4 80,4 87,4 94,4 100,4 108,4 120,4 128,4 134,4 141,4 155,7 163,7 172,5 180,4 186,4 193,4 204,5|"
         "0,4 8,6 16,4 23,5 37,6 45,6 55,4 65,4 71,5 80,4 87,4 94,4 100,12 120,4 127,5 134,4 141,4 155,6 164,5 172,5 180,4 186,4 193,4 198,2 205,4|"
         "0,4 8,6 17,10 38,5 46,5 55,4 65,4 72,7 80,4 87,4 94,4 101,11 121,10 134,4 141,4 156,5 164,5 173,11 186,4 193,4 199,10|"
         "0,4 9,5 17,9 38,5 46,5 55,4 65,4 72,7 80,4 87,4 94,4 102,10 122,8 134,4 141,4 156,5 164,5 173,11 186,4 193,4 199,9|"
         "0,3 10,3 19,6 38,4 47,3 56,3 65,3 73,6 80,4 87,3 94,4 104,1 108,3 123,6 134,4 142,3 156,4 165,3 174,4 180,3 187,3 193,3 200,6|101,1 107,4|"
         "101,10|101,9|101,8"),
        # ممنوع الكتابة على الجدران
        (306,263,
         "16,3 59,2 64,3 99,3 128,1 130,2 146,2 166,3 173,3 179,3|16,3 59,3 64,3 99,3 128,1 146,2 164,5 173,3 179,3|"
         "6,1 16,3 59,3 64,3 99,3 146,2 161,8 173,3 179,3|6,1 16,3 59,3 64,3 99,3 133,1 146,2 160,7 173,3 179,3 193,6|"
         "16,3 34,3 59,3 64,3 99,3 109,5 128,7 146,2 152,2 155,2 159,4 173,3 179,3 192,7 217,2|0,3 10,3 16,3 34,3 42,4 59,3 64,3 99,3 108,8 126,9 146,2 152,2 155,1 159,4 173,3 179,3 191,8 208,1 218,1|"
         "0,3 10,3 16,3 34,4 42,7 59,3 64,3 87,4 99,3 107,9 125,10 140,2 146,2 160,4 173,3 179,3 191,4 206,5 226,5 239,5|"
         "0,3 10,3 16,3 35,3 42,9 53,2 59,3 64,3 86,6 99,3 106,5 112,4 125,4 132,3 140,3 146,2 161,5 173,3 179,3 191,3 205,7 225,7 238,7|"
         "0,3 10,3 16,3 25,3 35,3 43,12 59,3 64,3 85,8 99,3 106,3 125,3 132,3 140,3 146,2 153,3 163,4 173,3 179,3 191,3 196,4 205,7 217,3 224,9 238,8|"
         "0,3 10,3 16,3 25,3 35,4 49,6 59,2 64,3 85,3 90,4 99,3 106,3 125,10 140,3 146,3 153,3 164,4 173,3 179,3 192,8 204,3 209,4 217,3 224,3 230,3 237,3 243,3|"
         "0,4 9,4 16,3 25,3 36,3 48,5 58,3 64,3 76,3 85,4 91,4 99,3 106,4 114,3 125,10 139,4 146,3 153,4 165,3 173,3 179,3 192,7 204,4 210,3 217,3 224,3 230,4 237,3 243,3|"
         "0,13 16,3 26,3 31,22 54,7 64,3 76,3 86,4 92,25 126,16 146,30 179,3 191,5 205,23 229,12 242,4|1,11 16,3 26,3 30,31 64,3 76,3 88,3 93,24 128,2 132,10 146,29 179,3 190,4 205,41|"
         "2,9 16,3 25,4 30,18 50,10 64,3 76,3 88,4 94,23 133,8 147,28 179,3 190,3 206,39|3,7 16,3 25,3 31,5 37,9 51,8 64,3 76,5 86,5 95,5 101,12 134,6 148,6 155,19 179,3 190,4 208,10 219,6 226,5 233,11|"
         "21,7 76,15 191,5 198,4 206,6|20,7 47,1 77,13 139,1 191,11 203,8|20,6 47,1 78,10 139,1 192,10 203,7|"
         "20,4 193,8 203,5"),
        # No drinks inside
        (23,313,
         "54,4 73,5 99,5 137,5 176,5 193,5|0,6 12,5 54,5 73,5 99,5 137,5 176,5 193,5|0,7 12,5 54,5 73,5 99,5 137,5 176,5 193,5|"
         "0,8 12,5 54,5 73,5 99,5 137,5 176,5 193,5|0,8 12,5 54,5 99,5 193,5|0,9 12,5 25,4 49,3 54,5 89,3 99,5 119,5 153,3 166,5 188,3 193,5 206,4|"
         "0,9 12,5 22,10 47,12 62,5 68,4 73,5 82,4 88,6 99,5 107,6 116,10 137,5 145,5 151,7 164,9 176,5 186,12 203,10|"
         "0,10 12,5 21,12 46,13 62,10 73,5 82,13 99,5 107,5 115,11 137,5 145,13 162,12 176,5 185,13 202,12|"
         "0,10 12,5 20,14 45,14 62,10 73,5 82,13 99,5 106,5 115,11 137,5 145,14 162,12 176,5 184,14 201,6 208,6|"
         "0,5 6,5 12,5 20,5 29,5 44,6 54,5 62,10 73,5 82,6 90,6 99,5 105,6 114,5 124,2 137,5 145,6 153,6 161,5 172,2 176,5 184,6 193,5 201,5 210,5|"
         "0,5 6,5 12,5 20,5 29,5 44,5 54,5 62,6 73,5 82,4 91,5 99,11 114,5 137,5 145,5 154,5 161,6 176,5 184,5 193,5 200,5 210,5|"
         "0,5 7,10 19,5 30,5 44,5 54,5 62,5 73,5 82,4 91,5 99,10 114,9 137,5 145,5 154,5 161,9 176,5 183,5 193,5 200,15|"
         "0,5 7,10 19,5 30,5 44,5 54,5 62,5 73,5 82,4 91,5 99,10 115,10 137,5 145,5 154,5 162,10 176,5 183,5 193,5 200,15|"
         "0,5 8,9 19,5 30,5 44,5 54,5 62,5 73,5 82,4 91,5 99,10 115,11 137,5 145,5 154,5 163,10 176,5 183,5 193,5 200,15|"
         "0,5 9,8 19,5 30,5 44,5 54,5 62,5 73,5 82,4 91,5 99,11 117,10 137,5 145,5 154,5 164,10 176,5 183,5 193,5 200,5|"
         "0,5 9,8 20,5 30,5 44,5 54,5 62,5 73,5 82,4 91,5 99,5 105,6 121,6 137,5 145,5 154,5 168,6 176,5 183,5 193,5 200,5|"
         "0,5 10,7 20,5 29,5 44,6 53,6 62,5 73,5 82,4 91,5 99,5 106,5 114,2 122,5 137,5 145,5 154,5 161,2 169,5 176,5 184,5 193,5 201,5 213,2|"
         "0,5 10,7 20,6 28,6 45,14 62,5 73,5 82,4 91,5 99,5 106,6 114,4 121,6 137,5 145,5 154,5 161,4 168,6 176,5 184,14 201,8 210,5|"
         "0,5 11,6 21,12 45,14 62,5 73,5 82,4 91,5 99,5 107,6 114,12 137,5 145,5 154,5 161,12 176,5 184,14 202,13|"
         "0,5 11,6 22,10 46,13 62,5 73,5 82,4 91,5 99,5 107,6 114,11 137,5 145,5 154,5 161,11 176,5 185,13 203,12|"
         "0,4 12,5 23,8 47,5 54,4 62,4 74,4 82,4 91,4 99,4 108,5 116,7 137,4 145,5 154,5 163,8 176,5 186,5 193,5 205,8"),
        # ممنوع إدخال المشروبات
        (306,302,
         "21,3 99,3 106,3 129,4 136,3 172,3|21,3 99,4 106,3 129,4 136,3 172,3|21,3 70,1 99,4 106,3 129,4 136,3 172,3|"
         "21,3 70,2 99,4 106,3 129,4 136,3 150,2 172,3 189,4|6,2 9,2 21,3 99,4 106,3 129,4 136,3 151,1 172,3 187,7|"
         "7,1 10,1 21,3 68,2 71,2 99,4 106,3 129,4 136,3 161,2 172,3 186,8 214,2|21,3 38,3 87,3 99,4 106,3 129,4 136,3 143,6 161,4 172,3 186,8 203,3 225,3 240,2|"
         "0,3 15,2 21,3 29,3 36,7 76,3 86,6 99,4 106,3 119,3 129,4 136,3 143,8 161,5 172,3 185,4 201,7 223,7 238,6|"
         "0,3 14,4 21,3 29,4 36,7 76,3 85,8 99,4 106,3 119,3 129,4 136,3 143,10 155,2 162,5 172,3 185,4 201,7 223,7 237,8|"
         "0,3 15,3 21,3 29,4 35,9 50,4 63,3 69,4 76,3 84,9 99,4 106,3 119,3 129,4 136,3 145,12 164,4 172,3 186,3 191,4 200,9 214,3 222,9 237,9|"
         "0,3 15,3 21,3 29,4 35,3 41,3 51,3 63,3 69,4 76,3 84,4 90,4 99,4 106,3 118,4 129,4 136,3 151,6 165,4 172,3 186,9 200,3 205,4 214,3 222,3 228,4 236,4 242,4|"
         "0,4 14,4 21,3 29,3 35,4 41,3 51,4 62,4 69,4 76,4 84,3 91,4 99,3 106,3 118,4 129,4 136,3 149,6 166,3 172,3 186,9 200,4 206,3 214,3 222,3 228,4 236,4 243,3|"
         "0,6 12,6 21,4 28,4 35,10 51,5 61,6 68,6 75,6 83,5 90,6 98,4 106,3 119,4 127,6 136,4 146,8 165,4 172,3 185,6 200,10 213,5 221,5 228,6 236,4 242,4|"
         "1,16 21,11 36,9 52,50 106,3 119,13 136,16 159,10 172,3 185,4 201,45|2,14 22,10 37,8 51,50 106,3 119,13 137,13 159,10 172,3 185,3 202,44|"
         "3,12 23,8 40,4 51,42 94,7 106,3 120,10 138,10 159,9 172,3 185,3 203,27 232,13|5,8 24,5 40,4 49,14 66,3 72,4 79,6 87,4 95,4 106,3 122,6 139,7 159,7 172,3 185,4 204,10 217,5 225,4 233,4 239,4|"
         "34,10 46,8 173,2 185,12 199,9|28,2 34,9 46,7 172,3 186,11 199,8|28,2 34,8 46,6 172,1 186,11 199,7|"
         "34,5 46,4 172,3 188,9 199,5"),
    ]
    x,y,z=0.,0.,.644
    signage=node("north-interpretation",root,(2.511,116.355,0),.204,display_layer="plaque")
    board(signage,"north-posts",0,x,y,z,1.447,.916,"back-west",True)
    enamel(signage,"court-board",0,x,y+.0054,z,1.447,.916,(575,354),
           (.012,.011,.009,1.),(.672,.569,.452),spans,"back-west")

# Assembly: wall_notice
def wall_notice(root):
    spans=[
        # No Climbing
        (18,125,
         "174,13 196,14 290,12 336,13|174,13 196,14 290,12 336,14|144,10 174,13 196,14 289,14 336,14|0,17 34,13 139,20 174,13 196,14 289,14 336,14|"
         "0,18 34,13 137,25 174,13 196,14 289,14 336,14|0,19 34,13 135,29 174,13 196,14 289,14 336,14|0,19 34,13 133,33 174,13 196,14 289,14 336,14|"
         "0,20 34,13 132,35 174,13 196,14 289,14 336,14|0,20 34,13 130,37 174,13 196,14 289,14 336,14|0,21 34,13 129,38 174,13 196,14 289,14 336,14|"
         "0,21 34,13 128,39 174,13 196,14 289,14 336,13|0,22 34,13 128,39 174,13 289,14|0,23 34,13 127,40 174,13 289,14|"
         "0,23 34,13 126,20 155,12 174,13 289,14|0,24 34,13 126,17 158,9 174,13 289,14|0,24 34,13 71,8 125,17 160,7 174,13 242,4 266,4 289,14 312,5 382,4 418,5|"
         "0,25 34,13 67,17 125,16 161,6 174,13 197,11 220,11 238,11 263,10 289,14 309,11 337,11 360,11 378,12 414,13 432,10|"
         "0,25 34,13 64,22 124,16 163,4 174,13 196,13 219,13 236,15 261,14 289,14 307,15 336,13 359,13 376,16 412,17 430,13|"
         "0,26 34,13 63,25 124,15 164,3 174,13 196,13 219,13 235,17 259,18 289,14 305,19 336,13 359,13 375,18 411,32|"
         "0,27 34,13 61,28 124,15 165,2 174,13 196,13 219,13 233,20 258,19 289,14 304,21 336,13 359,13 373,21 409,34|"
         "0,27 34,13 60,30 123,15 174,13 196,13 219,35 257,21 289,36 336,13 359,35 408,35|0,28 34,13 59,32 123,15 174,13 196,13 219,35 255,24 289,37 336,13 359,36 408,35|"
         "0,13 15,13 34,13 58,34 123,14 174,13 196,13 219,60 289,38 336,13 359,37 407,36|0,13 15,14 34,13 57,36 123,14 174,13 196,13 219,61 289,38 336,13 359,37 406,37|"
         "0,13 16,13 34,13 57,36 122,15 174,13 196,13 219,61 289,39 336,13 359,37 406,37|0,13 16,14 34,13 56,16 79,15 122,15 174,13 196,13 219,61 289,39 336,13 359,38 405,18 428,15|"
         "0,13 17,13 34,13 56,14 80,14 122,15 174,13 196,13 219,17 240,20 264,16 289,16 313,15 336,13 359,17 380,17 405,16 430,13|"
         "0,13 17,14 34,13 56,13 81,14 122,14 174,13 196,13 219,15 241,17 266,14 289,14 314,15 336,13 359,14 382,15 404,15 430,13|"
         "0,13 18,13 34,13 55,14 81,14 122,14 174,13 196,13 219,13 242,14 267,13 289,13 315,14 336,13 359,13 383,14 404,14 430,13|"
         "0,13 18,14 34,13 55,13 82,13 122,14 174,13 196,13 219,13 243,13 267,13 289,14 315,14 336,13 359,13 383,14 404,14 430,13|"
         "0,13 19,14 34,13 55,13 82,14 122,14 174,13 196,13 219,13 243,13 267,13 289,14 316,13 336,13 359,13 383,14 404,13 430,13|"
         "0,13 19,14 34,13 55,13 82,14 122,14 174,13 196,13 219,13 243,13 267,13 289,14 316,13 336,13 359,13 384,13 403,14 430,13|"
         "0,13 20,27 54,14 83,13 122,14 174,13 196,13 219,13 243,13 267,13 289,14 316,13 336,13 359,13 384,13 403,14 430,13|"
         "0,13 20,27 54,13 83,13 122,14 174,13 196,13 219,13 243,13 267,13 289,14 316,13 336,13 359,13 384,13 403,14 430,13|"
         "0,13 21,26 54,13 83,13 122,15 174,13 196,13 219,13 243,13 267,13 289,14 316,14 336,13 359,13 384,13 403,14 430,13|"
         "0,13 22,25 54,13 83,13 122,15 174,13 196,13 219,13 243,13 267,13 289,14 316,14 336,13 359,13 384,13 403,13 430,13|"
         "0,13 22,25 54,13 83,13 122,15 174,13 196,13 219,13 243,13 267,13 289,14 316,14 336,13 359,13 384,13 403,13 430,13|"
         "0,13 23,24 54,13 83,13 123,14 174,13 196,13 219,13 243,13 267,13 289,14 316,14 336,13 359,13 384,13 403,13 430,13|"
         "0,13 23,24 54,13 83,13 123,15 174,13 196,13 219,13 243,13 267,13 289,14 316,14 336,13 359,13 384,13 403,14 430,13|"
         "0,13 24,23 54,13 83,13 123,15 174,13 196,13 219,13 243,13 267,13 289,14 316,13 336,13 359,13 384,13 403,14 430,13|"
         "0,13 24,23 54,13 83,13 123,15 174,13 196,13 219,13 243,13 267,13 289,14 316,13 336,13 359,13 384,13 403,14 430,13|"
         "0,13 25,22 54,14 83,13 124,15 165,2 174,13 196,13 219,13 243,13 267,13 289,14 316,13 336,13 359,13 384,13 404,13 430,13|"
         "0,13 25,22 55,13 82,14 124,16 164,3 174,13 196,13 219,13 243,13 267,13 289,14 316,13 336,13 359,13 384,13 404,13 430,13|"
         "0,13 26,21 55,13 82,14 124,16 162,5 174,13 196,13 219,13 243,13 267,13 289,14 315,14 336,13 359,13 384,13 404,14 430,13|"
         "0,13 27,20 55,13 82,13 125,16 161,6 174,13 196,13 219,13 243,13 267,13 289,14 315,14 336,13 359,13 384,13 404,15 430,13|"
         "0,13 27,20 55,14 81,14 125,18 159,8 174,13 196,13 219,13 243,13 267,13 289,14 314,14 336,13 359,13 384,13 404,16 428,15|"
         "0,13 28,19 56,13 81,14 126,19 157,10 174,13 196,13 219,13 243,13 267,13 289,13 313,15 336,13 359,13 384,13 405,38|"
         "0,13 28,19 56,14 80,14 126,22 154,13 174,13 196,13 219,13 243,13 267,13 289,14 312,16 336,13 359,13 384,13 405,38|"
         "0,13 29,18 57,15 78,16 127,40 174,13 196,13 219,13 243,13 267,13 289,38 336,13 359,13 384,13 406,37|"
         "0,13 29,18 57,36 128,39 174,13 196,13 219,13 243,13 267,13 289,38 336,13 359,13 384,13 406,37|0,13 30,17 58,35 129,38 174,13 196,13 219,13 243,13 267,13 289,37 336,13 359,13 384,13 407,36|"
         "0,13 30,17 58,34 129,38 174,13 196,13 219,13 243,13 267,13 289,36 336,13 359,13 384,13 407,36|0,13 31,16 59,32 131,36 174,13 196,13 219,13 243,13 267,13 289,35 336,13 359,13 384,13 408,35|"
         "0,13 32,15 60,30 132,35 174,13 196,13 219,13 243,13 267,13 289,34 336,13 359,13 384,13 409,20 430,13|"
         "0,13 32,15 62,27 133,32 174,13 196,13 219,13 243,13 267,13 289,33 336,13 359,13 384,13 411,17 430,13|"
         "0,13 33,14 63,24 135,28 174,13 196,13 219,13 243,13 267,13 289,32 336,13 359,13 384,13 413,13 430,13|"
         "0,13 33,14 65,21 138,22 174,13 196,13 219,13 243,13 267,14 289,13 305,14 336,13 358,14 384,13 417,5 430,13|68,15 141,15 307,10 430,13|"
         "73,4 430,13|429,14|408,1 428,14|407,5 427,15|407,9 425,17|407,34|407,34|407,33|407,32|407,31|407,30|407,29|408,26|"
         "410,21"),
        # ممنوع التسلق
        (16,28,
         "75,9 203,9 223,8|75,9 203,9 222,10|75,9 203,9 222,10|75,9 203,9 222,10|75,9 203,9 222,10|75,9 203,9 222,10|37,4 46,4 75,9 203,9 222,10|"
         "36,5 45,5 75,9 203,9 222,10|36,5 45,5 75,9 203,9 222,10|36,5 45,5 75,9 203,9 222,10|36,5 45,5 75,9 203,9 222,10|"
         "37,4 46,4 75,9 203,9 222,10 275,13|75,9 203,9 222,10 271,18|75,9 203,9 222,10 270,19|75,9 203,9 222,10 268,21|"
         "75,9 173,6 182,5 203,9 222,10 267,22 351,5|75,9 173,6 182,5 203,9 222,10 266,23 351,5|75,9 173,6 182,5 203,9 222,10 265,24 351,5|"
         "75,9 173,6 182,5 203,9 222,10 265,24 351,5|43,6 75,9 174,4 182,5 203,9 222,10 264,25 318,5 351,5|"
         "41,10 75,9 203,9 222,10 264,25 315,11 384,6 428,5|39,14 75,9 203,9 222,10 264,25 313,15 381,12 425,12|"
         "38,16 75,9 151,9 203,9 222,10 263,13 312,17 379,16 423,16|37,18 75,9 151,9 203,9 222,10 263,11 311,19 378,18 422,18|"
         "36,20 75,9 151,9 203,9 222,10 263,10 310,21 377,21 421,20|35,22 75,9 151,9 203,9 222,10 263,10 310,21 376,22 420,22|"
         "35,23 75,9 151,9 203,9 222,10 263,10 309,23 375,24 419,24|34,24 75,9 151,9 178,1 203,9 222,10 263,9 288,4 309,24 375,25 419,25|"
         "34,25 75,9 110,9 130,9 151,9 177,9 203,9 222,10 263,10 284,8 308,25 349,10 374,27 418,26|33,12 47,12 75,9 110,9 130,9 151,9 177,9 203,9 222,10 264,9 280,12 308,11 321,12 349,10 374,27 418,27|"
         "33,10 48,11 75,9 110,9 130,9 151,9 177,9 203,9 222,10 264,10 276,16 308,10 323,11 349,10 374,12 388,14 418,12 432,13|"
         "33,10 49,11 75,9 110,9 130,9 151,9 177,9 203,9 222,10 265,27 308,9 324,10 349,10 374,10 391,11 418,10 435,11|"
         "33,9 50,10 75,9 110,9 130,9 151,9 177,9 203,9 222,10 265,27 307,10 324,10 349,10 373,10 392,11 417,10 436,10|"
         "33,9 50,10 75,9 110,9 130,9 151,9 177,9 202,10 222,10 266,26 307,10 325,10 349,10 373,10 393,11 417,10 437,9|"
         "33,9 51,10 74,11 110,9 130,10 150,11 176,10 202,10 222,10 266,26 307,10 325,10 349,10 373,10 393,11 417,10 437,9|"
         "33,10 51,10 74,11 109,11 129,11 150,11 176,11 202,10 222,10 265,27 307,10 325,10 349,10 373,10 393,12 417,10 437,10|"
         "1,9 33,11 51,10 74,11 109,11 129,11 149,12 175,12 201,11 222,10 264,24 308,11 325,10 348,12 373,10 393,13 417,10 437,10|"
         "1,9 33,13 51,10 73,13 108,13 128,13 149,13 175,13 200,11 222,10 264,20 308,13 326,9 347,14 372,12 393,14 416,11 437,10|"
         "1,9 33,28 71,17 107,15 127,15 147,17 173,17 199,12 222,10 263,17 308,28 346,16 372,13 392,16 416,13 436,10|"
         "0,10 34,177 222,10 262,14 308,79 391,40 434,12|0,10 34,177 222,10 262,12 309,137|0,9 35,175 222,10 262,10 310,136|"
         "0,9 36,174 222,10 261,11 310,136|0,9 37,173 222,10 261,10 311,134|0,9 38,171 222,10 261,10 312,133|0,9 39,169 222,10 261,9 314,130|"
         "0,9 41,167 222,10 261,9 315,85 402,42|0,10 43,36 80,34 115,19 135,20 156,25 182,25 222,10 261,9 318,35 355,44 403,40|"
         "0,10 47,31 81,32 116,17 136,18 157,23 183,23 222,10 261,10 321,31 356,22 380,18 404,18 424,18|0,11 48,28 83,28 117,15 138,14 158,20 185,19 222,10 261,10 323,28 357,20 381,16 405,16 425,15|"
         "0,13 45,29 85,24 119,10 140,10 161,15 187,15 222,10 261,11 321,28 359,15 383,12 407,11 427,12|1,14 42,17 261,13 295,3 318,16 387,5 430,6|"
         "1,19 35,24 262,15 290,8 314,19|1,57 262,36 305,27|2,55 263,35 303,29|3,54 263,35 303,28|3,53 264,34 303,27|4,51 264,34 303,26|"
         "5,49 265,33 303,24|6,47 266,32 303,23|7,44 267,31 303,21|9,40 269,29 303,19|11,36 270,27 303,16|14,30 273,22 303,13|"
         "18,21 276,15 303,8"),
    ]
    x,y,z=25.731,111.55,3.382
    board(root,"notice-frame",0,x,y,z,.729,.342,"front-east",False)
    enamel(root,"climbing-notice",0,x,y+.0011,z,.729,.342,(480,224),
           (.021,.019,.014,1.),(.684,.421,.241),spans,"front-east")

# Assembly: casing_stones
def casing_stones(root):
    r=[1907]
    s=skin()
    # The north observations include both surviving edges and traces on
    # pavement. Dress the main run. Block joints inferred from the photographs.
    marks=(TURA_W,-14.653,-13.189,-11.719,-10.531,-9.112,-7.915,
           -6.675,-5.145,-3.505,-1.766,TURA_E)
    for i,(x,u) in enumerate(zip(marks,marks[1:])):
        dressing(s,r,0,x+.002,u-.002,"tura"+str((1,4,2,7,1,2,0,1,2,0,1)[i]),
                 .763 if i in (0,len(marks)-2) else .206,
                 mix(1.486,1.499,sample(r)),2.749)
    edge_stains(s)
    finish(s,"tura-north",root,display_layer="back-west")
    for k in (1,2,3):other_remnants(root,k)

# Assembly: raised_pavement
def raised_pavement(root):
    footing(root,1)
    footing(root,-1)

# Assembly: mamun_breach
def mamun_breach(root):
    r=[12544]
    for sign in (-1,1):
        wall=skin()
        a,b=(-17.,CUT) if sign<0 else (CUT,27.)
        middle_tier(wall,r,a,b,MAMUN_FLOOR,sign)
        tag="front-east" if sign>0 else "back-west"
        if sign>0:
            rect(wall,"crumb",11.206,103.789,7.618,13.019,104.786,8.644)
        finish(wall,"repaired-ledges-"+tag,root,display_layer=tag)
    s=skin()
    # Fracture at the crown, wider shoulders and recessed thresholds.
    stones=(
        ("core1",108.63,[(-4.04,6.093),(-3.842,6.093),(-3.713,6.967),(-4.004,7.092)]),
        ("core2",108.444,[(-4.037,7.095),(-3.649,6.94),(-3.281,7.51),(-3.175,8.256),(-3.624,9.04),(-4.037,9.04)]),
        ("core4",108.349,[(-3.619,9.04),(-3.174,8.264),(-3.294,7.497),(-2.81,7.902),(-2.456,8.08),(-2.174,8.806),(-2.275,9.04)]),
        ("core1",107.888,[(-2.27,9.038),(-2.179,8.851),(-2.003,8.407),(-1.901,8.255),(-1.142,8.131),(-.481,8.157),(-.482,9.044)]),
        ("core3",108.287,[(-1.675,8.09),(-1.133,7.844),(-.805,7.612),(-.764,7.025),(-.484,7.063),(-.479,8.121)]),
        ("core12",108.797,[(-.903,6.093),(-.485,6.09),(-.485,7.05),(-.813,7.009)]))
    for key,y,poly in stones:riven(s,key,r,poly,106.148,y,.159,6)
    # Shallow infills on both sides of the retreating splay.
    for west in (True,False):
        p=1 if west else -1
        a=-4.108 if west else -.364
        b=-3.319 if west else -1.044
        fragment(s,hue(r,"core",14),r,min(a,b),max(a,b),104.97,107.669,6.09,7.283,.723,2,(.192*p,0))
        c=b+.44*p
        fragment(s,hue(r,"core",14),r,min(a,c),max(a,c),105.18,107.444,7.21,8.58,.631,2,(.27*p,0))
    for j in range(4):
        a=-4.152+j*.965
        stone_sheet(s,"core3",r,a+.004,a+.961,105.369,108.91,5.701,MAMUN_FLOOR,0,.014)
        knuckle(s,hue(r,"core",14),r,a,a+.969,106.54,8.427,9.164,1.882,1.039,3)
    finish(s,"breached-entry",root,display_layer="back-west",threshold=MAMUN_FLOOR)

# Assembly: ancient_recess
def ancient_recess(root):
    return_walls(root,1)
    return_walls(root,-1)

# Assembly: split_beams
def split_beams(root):
    great_bearings(root,1)
    great_bearings(root,-1)

# Assembly: jamb_recess
def jamb_recess(root):
    for sign in (-1,1):
        jamb_stones(root,sign)
        hood_infill(root,sign)

# Assembly: threshold
def threshold(root):
    s=skin()
    r=[73131]
    # Iron protection and narrow handrails, approximated from the verticals
    # in the recess. Keep them independently hideable with the visitor fitout.
    for sign in (-1,1):
        x=DOOR+.495*sign
        for y in (96.142,97.755,99.243):
            z=down(y)+.041
            rod(s,"aged",(x,y,z-.133),(x,y,z+.984),.022,14)
            drum(s,"iron",.057,z-.012,z+.039,12,(x,y,0),.004)
        a,b=96.142,99.243
        rod(s,"aged",(x,a,down(a)+1.025),(x,b,down(b)+1.025),.024,18)
        rod(s,"iron",(x,a,down(a)+.151),(x,b,down(b)+.151),.013,10)
    for j in range(10):
        x=DOOR-.458+j*.1013
        rod(s,"iron",(x,95.516,down(95.516)),(x,95.516,15.14),.011,12)
    for z in (down(95.516)+.04,15.116):
        rect(s,"iron",DOOR-.526,95.481,z-.018,DOOR+.526,95.548,z+.018,.005)
    finish(s,"entrance-barrier",root,display_layer="tools")

# Assembly: north_face_cavity
def north_face_cavity(root):
    sp_corridor(root,-1)
    sp_corridor(root,1)

# Assembly: chamber_ducts
def chamber_ducts(root):
    for pair in ("king","queen"):
        for sign in (-1,1):
            shaft_lining(root,pair,sign)

# Assembly: inner_barriers
def inner_barriers(root):
    for sign in (1,-1):end_plate(root,sign)

# Assembly: open_shafts
def open_shafts(root):
    outside_duct(root,1)
    outside_duct(root,-1)

# Assembly: sloping_passages
def sloping_passages(root):
    lower=layer(root,"bedrock-descent","underground")
    for sign in (-1,1):
        slope_body(root,False,UNDER,99.047,sign,"masonry")
        slope_body(lower,False,N_FOOT,UNDER,sign,"rock")
        slope_body(root,True,GALLERY,N_JOIN,sign,"incline")

# Assembly: wedged_granite
def wedged_granite(root):
    r=[42941]
    stations=(74.19,139.561,199.174,252.70)
    for i,(p,q) in enumerate(zip(stations,stations[1:])):
        s=skin()
        key=("aswan1","aswan3","aswan5")[i]
        # Distance along the incline from the theoretical intersection.
        y0=mix(N_JOIN,GALLERY,(p+.114)/1546.8)
        y1=mix(N_JOIN,GALLERY,(q-.072)/1546.8)
        x=rising_axis(.5*(y0+y1))
        width=PASSAGE*.5-.014
        h=1.17
        d=hypot(y0-y1,up(y0)-up(y1))
        tilt=atan2(up(y0)-up(y1),y0-y1)
        key2=("aswan4","aswan7","aswan2")[i]
        faces=((-width,.0),(-width,.95*h),(-width+.074,h),
               (width-.047,h),(width,.941*h),(width,.053*h),(width-.062,.0))
        marks=(0,.033,.209,.504,.773,.964,1.)
        rows=[]
        for j,t in enumerate(marks):
            row=[]
            for k,(a,b) in enumerate(faces):
                bite=0.
                if i==2 and k in (1,2):bite=.303*(1-t)**2
                if i==0 and k==0:bite=.054*t
                v=(t-1)*d+bite
                lost=max(0.,bite*.21)
                row.append((a+(1 if k<3 else -1)*(lost+sample(r,.001,.009)),
                            v,b+sample(r,.002,.007)))
            rows.append(row)
        loft(s,key,rows,smooth=False)
        for end,cut in ((0,-1),(-1,1)):
            solid(s,key,rows[end][::cut])
        # Worn contact at the foot and broken arris at the exposed west end.
        if not i:
            backed_face(s,key2,r,1,-width+.011,width-.011,.013,.027,1.135,.086,.027,.086)
        if i==2:
            upright(s,key2,r,-1,-width-.012,-width-.007,-d+.334,-.011,.042,.047,
                    1.052,1.087,.093,.049,.093)
            backed_face(s,"aswan4",r,-1,-width+.115,width-.064,-d-.006,.048,1.097,.174,.049,.085)
        s["v"]=[(x+u,y0+v*cos(tilt)-t*sin(tilt),up(y0)+v*sin(tilt)+t*cos(tilt))
                for u,v,t in s["v"]]
        finish(s,"granite-plug-"+str(i+1),root,display_layer="plugs",
               base_station_inches=p,end_station_inches=q)

# Assembly: footboards
def footboards(root):
    r=[12942]
    for j,(a,b) in enumerate(((N_FOOT,UNDER),(UNDER,95.382),(GALLERY,BYPASS))):
        s=skin()
        parent=layer(root,"descent-trim","underground") if j==0 else root
        passage_trim(s,r,a,b,j==2)
        finish(s,("rock-fittings","upper-descent-fittings","ascent-fittings")[j],
               parent,display_layer="tools")

# Assembly: mamun_tunnel
def mamun_tunnel(root):
    r=[19315]
    p=[(BREACH,106.28,MAMUN_FLOOR,2.383,2.467),
       (-2.123,104.936,6.079,1.642,2.109),(-2.12,103.028,6.075,1.408,2.248),
       (-2.168,101.702,6.031,1.617,2.),(-2.224,100.008,6.012,1.421,1.927),
       (-2.312,97.797,5.949,1.364,2.162),(-2.262,94.963,5.908,1.231,2.041),
       (-2.228,93.1,5.874,1.519,2.107),(-2.322,91.118,5.843,1.249,1.908),
       (-2.319,90.344,5.801,1.6,2.086),(-2.236,88.24,5.779,1.251,2.184),
       (-2.211,86.607,5.721,1.479,1.975),(-2.146,83.345,5.683,1.4,1.997),
       (-2.041,81.421,5.656,1.611,2.219),(-1.711,80.316,5.634,1.558,2.083),
       (-.705,79.413,5.663,1.538,2.025),(.242,78.836,5.712,1.472,1.97),
       (1.639,77.91,5.723,1.646,2.17),(2.85,77.141,5.791,1.602,2.088),
       (3.66,76.848,5.818,1.261,1.978),(4.838,76.816,5.875,1.317,2.157)]
    parent=layer(root,"mamun-route","bypass")
    rough_passage(parent,p,"mamun",r,.131,1.078)
    s=skin()
    for j in (2,5,8,11,13,16,18):
        x,y,z,w,h=p[j]
        for i in range(8):
            sign=1 if sample(r)>.5 else -1
            small_fall(s,r,x+sign*w*sample(r,.33,.447),y+sample(r,-.214,.197),
                       z+.017,sample(r,.022,.073))
        if j<13:
            beam(s,"cable",(x-.323*w,y,z+h-.134),(x+.323*w,y,z+h-.134),.026)
            box(s,"iron",(x,y,z+h-.161),(.186,.091,.041),bevel=.006)
            box(s,"fixture",(x,y,z+h-.19),(.153,.076,.022),bevel=.004)
    for u in (3.381,3.959):
        box(s,"shoes",(u,76.836,7.567),(.084,1.633,.11),bevel=.008)
        box(s,"aged",(u,76.836,7.631),(.176,1.658,.044),bevel=.005)
    for side in (-1,1):
        pipe(s,"cable",[(x+side*.345*w,y,z+h-.095) for x,y,z,w,h in p],.012,9)
    finish(s,"mamun-fitout",parent,display_layer="tools")
    # Broken threshold infill at the transition to the tunnel.
    s=skin()
    for side1 in (-1,1):
        x=BREACH+side1*1.391
        fragment(s,hue(r,"bed"),r,x-.255,x+.259,104.916,106.47,6.019,7.07,
                 .61,3,(-.081*side1,0))
        fragment(s,hue(r,"core",14),r,x-.227,x+.263,104.967,106.685,6.994,8.244,
                 .75,3,(-.428*side1,0))
        fragment(s,hue(r,"core",14),r,x-.741,x+.739,104.287,106.22,8.113,9.015,
                 .852,3,(-.331*side1,0))
    finish(s,"breach-returns",parent,display_layer="tunnel-crown")

# Assembly: granite_bypass
def granite_bypass(root):
    p=layer(root,"bypass-fault","bypass")
    for sign in (-1,1):
        bypass_shell(p,sign)
    fault_gap(p)
    hold_bars(p)

# Assembly: subterranean_passages
def subterranean_passages(root):
    base=layer(root,"low-passages","underground")
    low_tunnel(base)
    unfinished_drift(base)

# Assembly: unfinished_quarry
def unfinished_quarry(root):
    p=layer(root,"lower-shaft","underground")
    pit_terrace(p)
    remaining_rock(p)

# Assembly: lower_chamber
def lower_chamber(root):
    p=layer(root,"underground-chamber","underground")
    lower_surround(p)
    pit_rail(p)

# Assembly: maintenance_shaft
def maintenance_shaft(root):
    well_mouth(root)
    well_run(root)

# Assembly: dressed_wall
def dressed_wall(root):
    shaft_stones(root)
    gravel_room(root)

# Assembly: horizontal_passage
def horizontal_passage(root):
    straight_slot(root,1)
    straight_slot(root,-1)
    q_rails(root)

# Assembly: queens_chamber
def queens_chamber(root):
    middle_chamber(root,-1)
    middle_chamber(root,1)

# Assembly: niche_and_breach
def niche_and_breach(root):
    middle_niche(root)
    niche_excavation(root)

# Assembly: grand_gallery_benches
def grand_gallery_benches(root):
    great_pavement(root,-1)
    great_pavement(root,1)

# Assembly: grand_gallery_ends
def grand_gallery_ends(root):
    main_end(root,-1)
    main_end(root,1)

# Assembly: gallery_notches
def gallery_notches(root):
    gallery_patches(root,-1)
    gallery_patches(root,1)

# Assembly: gallery_corbel_laps
def gallery_corbel_laps(root):
    gallery_laps(root,-1)
    gallery_laps(root,1)

# Assembly: roof_and_great_step
def roof_and_great_step(root):
    for sign in (-1,1):
        cap_beams(root,sign)
        upper_step(root,sign)

# Assembly: public_ascent
def public_ascent(root):
    gallery_boardwalk(root)

# Assembly: portcullis_approach
def portcullis_approach(root):
    for sign in (-1,1):
        vestibule(root,sign)
        granite_leaf(root,sign)

# Assembly: ante_paneling
def ante_paneling(root):
    for sign in (-1,1):
        s=skin()
        r=[39184+sign*719]
        gate_panel(s,r,sign)
        descending_grooves(s,r,sign)
        finish(s,"portcullis-"+cut_tag(sign),root,display_layer=cut_tag(sign),
               wainscot_height=2.849 if sign<0 else 2.617,sockets=3 if sign<0 else 0)

# Assembly: threshold_fittings
def threshold_fittings(root):
    s=skin()
    r=[17281]
    for i in range(2):
        path=[]
        for a in (KN,-7.463,-6.07,AS,AS+.2,-4.631,A_REAR,AN,-2.444,-1.825,G_END):
            x=ANTE+.494-.014*i+sample(r,-.009,.009)
            path.append((x,a,port_floor(a)+.016+.012*i))
        pipe(s,"wire" if i else "cable",path,.008 if i else .011,10)
    for sign in (-1,1):
        u=ANTE+sign*.493
        for z in (43.182,43.709):
            box(s,"iron",(u,G_END-.186,z),(.036,.388,.061),bevel=.006)
            for y in (G_END-.072,G_END-.277):
                rod(s,"wire",(u,y,z),(u-.029*sign,y,z),.009,8)
        if sign>0:
            pipe(s,"cable",[(u,-1.279,43.019),(u,-1.697,43.039),
                           (u,-1.947,43.069),(u,-1.981,43.266),
                           (u,-2.552,43.962),(u,-2.894,44.041),
                           (u,-3.377,44.061)],.011,9)
    finish(s,"modern-cable-run",root,display_layer="tools")

# Assembly: khufu_sarcophagus
def khufu_sarcophagus(root):
    sarcophagus(root)

# Assembly: granite_chamber
def granite_chamber(root):
    for sign in (-1,1):
        king_returns(root,sign)
        granite_pavement(root,sign)

# Assembly: king_granite_beams
def king_granite_beams(root):
    for sign in (-1,1):granite_tier(root,0,sign)

# Assembly: chambers_of_construction
def chambers_of_construction(root):
    for k in range(1,5):
        for sign in (-1,1):granite_tier(root,k,sign)

# Assembly: chamber_accessories
def chamber_accessories(root):
    s=skin()
    for i in range(3):
        a=KW+.958+i*2.526
        y=KS+.073
        z=KING+2.902
        box(s,"iron",(a,y,z),(1.147,.078,.069),bevel=.009)
        rod(s,"fixture",(a-.531,y+.044,z-.03),(a+.531,y+.044,z-.03),.017,16)
        for sign in (-1,1):
            box(s,"ivory",(a+sign*.54,y+.014,z-.026),(.034,.117,.076),bevel=.007)
        rod(s,"cable",(KW+.028 if not i else a-2.526,y,z+.005),(a,y,z+.005),.006,8)
    rod(s,"iron",(KW+.065,KS+.078,KING-.016),(KW+.065,KS+.078,KING+3.465),.017,12)
    for t in (.139,.977,1.867,2.993,3.381):
        box(s,"ivory",(KW+.064,KS+.067,KING+t),(.054,.04,.026),bevel=.003)
    box(s,"white",(KW+.097,KS+.092,KING+1.747),(.081,.089,.141),bevel=.011)
    rod(s,"wire",(KW+.047,KS+.069,KING+3.34),(KW+.173,KS+.179,KING+3.409),.019,11)
    rod(s,"white",(KW+.153,KS+.144,KING+3.468),(KW+.264,KS+.211,KING+3.414),.062,16)
    rod(s,"cable",(KW+.251,KS+.206,KING+3.421),(KW+.269,KS+.213,KING+3.413),.047,14)
    finish(s,"king-conduit",root,display_layer="tools")

# Assembly: sides_of_relief_chambers
def sides_of_relief_chambers(root):
    for sign in (-1,1):
        for k in range(5):overhead_walls(root,k,sign)
        relieving_roof(root,sign)

# Assembly: raised_access
def raised_access(root):
    davison_approach(root)
    vyse_passage(root)

# Assembly: longitudinal_section
def longitudinal_section(root):
    # Interpreted diagram through the passage system, a thin removable
    # section plane, with the recorded bed heights, not invented courses
    # of internal joints or a solid volume estimate for the hidden core.
    masks=study_openings()
    s=skin()
    r=[48367]
    for i in range(201):
        if tangent(1,i)[0]<CUT:break
        a=-hollow(2,i,-CUT)+1.073
        b=hollow(0,i,CUT)-1.067
        c=-hollow(2,i+1,-CUT)+1.03
        d=hollow(0,i+1,CUT)-1.046
        p=[(a,courses(i,CUT,a)),(b,courses(i,CUT,b)),
           (d,courses(i+1,CUT,d)),(c,courses(i+1,CUT,c))]
        exposed_section(s,pick(r,("slab","gypsum","slab","gypsum","hatch")),p,masks)
        aa,bb=p[:2]
        exposed_section(s,"shadow",[aa,bb,(bb[0]-.014,bb[1]+.017),
                        (aa[0]+.014,aa[1]+.017)],masks,CUT+.008)
    finish(s,"longitudinal-study-plane",root,display_layer="section-wall")
    s=skin()
    # Truncated plateau and bedrock, shown only in section views.
    for i in range(9):
        z=-GRADE+(GRADE-.008)*i/9
        h=-GRADE+(GRADE-.008)*(i+1)/9
        a,b=-115.594,115.597
        exposed_section(s,"cutrock",[(a,z),(b,z),(b,h),(a,h)],masks)
    # Section hatch at the interface between ledge and rock-cut room.
    for j in range(55):
        y=mix(PIT_S,PIT_N,(j+.5)/55)
        top=east_floor(CUT,y)-.016
        rect(s,"cutrock",CUT-.038,y-.078,PIT_BASE+.064,CUT+.017,y+.078,top)
    finish(s,"limestone-ground-section",root,display_layer="earth")

# Assembly: southern_scar
def southern_scar(root):
    # Gaps on the south face are legible on two independent SW views.
    # Fit the silhouette in courses, with a recessed, closed rocky back.
    # No hidden tunnel is inferred from a shadow on the outer surface.
    s=skin()
    r=[55379]
    spread=(.71,1.05,1.272,1.437,1.541,1.333,1.482,1.577,1.615,
            1.491,1.274,1.551,1.658,1.471,1.394,1.86,2.04,2.311,
            2.102,2.36,2.431,1.837,1.408,.822,.561)
    depths=(.15,.23,.37,.753,.979,1.49,2.34,2.895,2.66,2.518,2.94,
            2.919,2.415,2.265,2.117,1.858,1.619,1.743,1.27,1.401,
            .838,.572,.461,.234,.08)
    for j,h in enumerate(spread):
        i=j+12
        xc=mix(-1.296,.737,j/24)+sample(r,-.251,.22)
        l=xc-h*sample(r,.793,1.188)
        m=xc+h*sample(r,.881,1.182)
        for k,(a,b) in enumerate(((-CUT,l),(l,m),(m,6.82))):
            marks=edges(a,b,sample(r,1.112,1.664),r,.282)
            for p,q in zip(marks,marks[1:]):
                x=.5*(p+q)
                y=hollow(2,i,x)
                z=courses(i,-x,-y)
                t=courses(i+1,-x,-y)
                lost=k==1
                erosion=.643+sample(r,.07,.638)
                retreat=sample(r,.021,.376)
                if lost:
                    retreat+=depths[j]*sample(r,.774,1.087)
                    erosion+=.17
                elif p==m or q==l:
                    retreat+=sample(r,.178,.571)
                end=y-retreat
                color=hue(r,"core",14)
                if lost and j<14:color=pick(r,("core9","core5","bed2","core10"))
                knuckle(s,color,r,p+.014,q-.009,end,z+.004,t-.008,4.95-retreat,
                        erosion,2,sample(r,-.023,.143))
                rect(s,"joint",p-.035,y-5.8,z-.036,q+.028,end-1.094,t+.024)
    finish(s,"south-face-recess",root,origin,pi,display_layer="back-west")

# Assembly: gable_faces
def gable_faces(root):
    local_maps(768,("North gable | water runs","North gable | erosion"),
               water_stains(768),"gable",len(GAB),.543,3.953)

# Assembly: mineral_deposits
def mineral_deposits(root):
    local_maps(768,("Chamber limestone","Salt pits"),efflorescence(768),
               "salt",len(FROST),.498,5.116)

# Assembly: pink_granite
def pink_granite(root):
    local_maps(704,("Aswan felsic grains","Aswan crystals"),feldspar(704),
               "aswan",len(REDS),.473,.545)

# Assembly: fossil_limestone
def fossil_limestone(root):
    local_maps(768,("Giza nummulitic beds","Giza relief"),sediment(768),
               "core",len(LIMES),.461,2.126)

# Assembly: final_stonework
def final_stonework(root):
    keys={"crumb":.415,"joint":.252,"dust":.273,"chalk":.201,"edge":.231,
          "fill":.29,"ivory":.204,"trace":.234,"block":.381}
    for i in range(8):keys["tura"+str(i)]=.233
    masonry_surface("Dressed Mokattam",keys,"ashlar",1.197,512,1773)
    keys={"bed"+str(i):.56 for i in range(8)}
    keys.update({"sand":.315,"talus":.471,"deep":.418,"ochre":.327,"shadow":.225})
    masonry_surface("Giza outcrop",keys,"rock",2.155,512,7513)
    masonry_surface("Tripod",{"aged":.23,"walk":.128,"rail":.091,"beech":.104,"oak":.143},
                    "timber",.941,384,213)
