"""United States Capitol | principal massing and the Rotunda, in metres.

Local X runs south and Y east. Z measures from the foot of the western
plinth. E marks the contemporary East Front datum. The early Glenn Brown
tables refer to the building before its eastward extension. Current AOC
figures control the total and heights. Local wall returns, the terrace
cut line and the profiles between fixed levels are photographic fits.
The galleries, cupola and lantern are hollow. Ornament, relief and the
interior artwork are independent, approximate studies in geometry.
"""

finishes.update({
    "dome-white":("eeeae2",.107,.417),"rib":("f1ede7",.126,.457),
    "iron-cream":("e6e1d9",.142,.484),"iron-grey":("cbc6bb",.165,.519),
    "iron-lip":("efece5",.14,.484),"bracket":("dfd8ca",.114,.509),
    "iron-belly":("b7afa2",.123,.557),"plate-lap":("c3b9ac",.117,.468),
    "ore":("91877e",.22,.471),"soffit":("bcb5a7",.046,.682),
    "georgia":("e4e1da",.02,.601),"white":("e9e6df",.018,.594),
    "rock":("dcdad5",.015,.615),"bled":("e1dcd1",.018,.609),
    "wash":("d8d5ce",.016,.619),"block":("d2cec5",.024,.644),
    "groove":("ada8a1",.022,.717),"drip":("bab4aa",.044,.671),
    "fillet":("eceae2",.024,.573),"egg":("e5e1d8",.021,.566),
    "shadow-stone":("b8b3a8",.021,.68),"column":("e2dfd9",.03,.562),
    "acanthus":("e3ddd3",.038,.612),"calyx":("ccc7bf",.028,.581),
    "relief":("ded9d1",.012,.612),"under":("d6d0c8",.013,.639),
    "recess":("857e72",.019,.672),"jamb":("cecbc4",.03,.617),
    "glass":("30414a",.423,.237),"sky":("516372",.441,.276),
    "unlit":("27313a",.401,.212),"venetian":("78766b",.185,.463),
    "blind":("9c9687",.075,.661),"fanlight":("24303b",.374,.231),
    "sash":("ddd7c7",.131,.411),"oak":("6d4832",.156,.359),
    "glass-bronze":("5b554e",.53,.433),"burgundy":("5d3325",.146,.416),
    "bronze":("494745",.552,.494),"oiled":("373636",.562,.459),
    "laurel":("796f64",.536,.456),"gold":("dea953",.655,.275),
    "gilt":("f5d289",.672,.252),"guard":("302f2a",.531,.366),
    "graphite":("232529",.57,.422),"cord":("665d50",.157,.662),
    "copper":("8cb5ab",.321,.545),"standing":("76a198",.363,.542),
    "verdigris":("9fbbb1",.338,.598),"teal":("8ea9a1",.304,.561),
    "lead":("73797a",.424,.483),"grey-lead":("a3a6a2",.381,.538),
    "tar":("696a65",.083,.782),"roof":("868682",.234,.626),
    "pennant":("e7dfce",.018,.716),"red":("a12b39",.011,.687),
    "union":("252f4c",.014,.697),"embroidered":("f2ebd1",.014,.591),
    "slate":("686969",.026,.723),"sill":("c1bdb3",.014,.715),
    "terrace":("d4d1c8",.019,.743),"deck":("c2bfb7",.017,.731),
    "street":("b4b0a9",.014,.739),"stone":("d5d2cb",.016,.671),
    "flag":("cdc7bd",.011,.691),"tile":("c7c2b9",.012,.735),
    "run":("c7c3b9",.026,.649),"tread":("bcb9af",.025,.665),
    "peach":("bda69b",.006,.702),"porphyry":("92796c",.036,.69),
    "grout":("a6a098",.017,.782),"grass":("708042",.01,.843),
    "grass-sun":("7b8a47",.017,.843),"water":("50747a",.312,.166),
    "limestone":("cbbeaa",.027,.687),"plinth":("b3a795",.023,.743),
    "hill":("a89c89",.02,.779),"border":("efefea",.02,.661),
    "moss":("6d705d",.517,.515),"fasces":("676953",.543,.517),
    "patina":("485441",.531,.437),"inscription":("50513e",.638,.431),
    "bronze-wreath":("5e664b",.563,.416),"band":("80806a",.529,.402),
    "greystone":("918d87",.033,.781),"granite":("83807a",.018,.779),
    "worn":("83817e",.033,.761),"shade":("7b7977",.021,.787),
    "grotto":("484238",.019,.788),"bronze-water":("b69a6f",.448,.351),
    "spray":("e1eef1",.247,.197),"froth":("9cb9bb",.221,.196),
    "jet":("c2d3cf",.168,.167),"pool":("516e73",.262,.156),
    "black-marble":("444343",.109,.37),"rossa":("784f46",.119,.357),
    "honey":("dbc493",.044,.472),"sunstone":("d3b588",.041,.433),
    "topiary":("425331",.009,.834),"hedge":("56662d",.011,.833),
    "juniper":("32482b",.014,.807),"sprout":("71883c",.011,.811),
    "vermillion":("a7283f",.013,.593),"wine":("722240",.013,.649),
    "tulip":("f6bb35",.029,.532),"saffron":("e57824",.019,.641),
    "rust":("903d26",.012,.667),"loam":("594834",.021,.801),
    "foliage0":("263929",0,.87),"foliage1":("374c30",0,.85),
    "foliage2":("546532",0,.86),"foliage3":("566631",0,.892),
    "foliage4":("61783f",0,.849),"foliage5":("7e8847",0,.806),
    "crown":("4d4c43",.542,.391),"garment":("454c40",.534,.448),
    "robe":("555649",.568,.419),"warp":("545244",.575,.386),
    "liberty":("535342",.533,.456),"hand":("585a4e",.602,.417),
    "edge":("625f4d",.57,.413),"tassel":("413e36",.571,.442),
    "plume":("493f35",.542,.407),"boot":("343833",.541,.465),
    "pupil":("272925",.492,.367),"star":("d3be89",.737,.288),
    "buckle":("796844",.682,.383),"blade":("5c5944",.602,.366),
    "bay-leaf":("414934",.529,.457),"battle":("555643",.536,.422),
    "hair":("302d2a",.463,.389),"eye":("93835b",.603,.356),
})

FT=.3048
E=14.39
TIP=E+288*FT
FREEDOM=TIP-19.5*FT
GLOBE=FREEDOM-18.5*FT
BALCONY=E+210*FT
SKIRT=FREEDOM-199*FT
R=48*FT
SIDE=135*FT/2
END=(751+4/12)*FT/2
SEAT=6.86
FIRST=E+SEAT
APEX=FIRST+180*FT
HIST=FIRST+58*FT
BELT=HIST+(8+4/12)*FT
GALLERY=FIRST+85*FT
EYE=FIRST+149*FT
LENS=6.65
SPRING=55.886
WALL_R=13.756
ORDER=FIRST+.163
CAP=ORDER+(30+5/12)*FT
FASCIA=CAP+(7+3.5/12)*FT
CREST=FASCIA+(6+6.5/12)*FT
BACK=E+27.32
UP=BACK+(27+.5/12)*FT
DECK=UP+(6+8.5/12)*FT
CROWN=E+47.58
SHELL=E+52.687
LB=E+68.917
LT=LB+(15+1/12)*FT

# Wall stations referred to the Rotunda. Recessed links on either side.
OX=53.6067
LINK=44.08*FT
WALL=OX+LINK
WX=(142+10/12)*FT/2
WY=(239+7/12)*FT/2
X=WALL+WX
EAST=28.454
WEST=18.593
OLD=26.029
WFACE=37.49
WCOL=40.473
EPORCH=32.95
ECOL=35.778
WINGCOL=WY+2.611
WINGOUT=WY+5.758
RC=18.584
AX=38.805
TERRACE=(849+7.5/12)*FT/2
APRON=55.188
ESPLANADE=72.537
MID=89.142
MALL=104.938
LAND=E-28*FT
FRONT=1.117
EASTFOOT=350*FT-41.48
ACROSS=19.31
TWIN=21.689
EDGE=37.512
LOWER=110.731
LIP=113.77
AXWEST=5.116
ARCD=92.638
BOWL=95.871
CHORD=12.173
SUNK=6.233
NECK=14.651
TRAVERTINE=("white","georgia","white","rock","bled","white","wash","georgia","white","rock")
PANES=("glass","sky","unlit","glass","glass","venetian","sky","unlit","glass","sky","glass")

# Axes and clear spaces read independently at each front.
FIVE=(-10.47,-4.51,0,4.51,10.47)
COUPLED=(-14.46,-12.68,-8.25,-6.46,-2.24,2.24,6.46,8.25,12.68,14.46)
PORCH=tuple((j-3.5)*3.29 for j in range(8))
EASTERN=tuple((j-7.5)*3.122 for j in range(16))
RANK=tuple((j-6.5)*3.14 for j in range(14))
FACE=tuple((j-3.5)*3.15 for j in range(8))
JURY=tuple((j-4.5)*(11+1.5/12)*FT for j in range(10))
ENDCOL=tuple((j-4.5)*(12+10.5/12)*FT for j in range(10))
WEND=END-.982
BRIDGE=(OX+WALL)/2
ARCADE=tuple((i-1.5)*3.12 for i in range(4))
SIDEWALL=23.011
ARM=20.701
BLOCK=15.594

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

def vpath(s,k,pts,y,r,n=8):
    tube(s,k,[(x,-y,z) for x,z in pts],r,n)

def wire(s,k,pts,z,r,n=8):
    tube(s,k,[(x,y,z) for x,y in pts],r,n)

def polar(r,a):
    return (r*cos(a),r*sin(a))

def quad(s,k,x,z,y,w,h,d,b=0):
    box(s,k,(x,-y,z),(w,d,h),bevel=b)

def face_line(s,k,x1,z1,x2,z2,y,w,d):
    beam(s,k,(x1,-y,z1),(x2,-y,z2),w,d,up=(0,-1,0))

def mirror(s,n):
    # A second occurrence must be a genuine mirror, including winding.
    s["v"][n:]=[(-x,y,z) for x,y,z in s["v"][n:]]
    for f in reversed(s["f"]):
        if f[0]<n:break
        f.reverse()

def pair_mesh(root,s,name,x=0,y=0,z=0,rot=0,**kw):
    ob=finish(s,name,root,(x,y,z),rot,**kw)
    other=repeat(ob,root,(-x,y,z),-rot,(-1,1,1))
    if "display_layer" in kw:other["display_layer"]=kw["display_layer"]
    return ob

def cyclic(root,s,name,count,offset=0,layer=None):
    ob=finish(s,name,root,az=offset)
    if layer:ob["display_layer"]=layer
    for j in range(1,count):
        q=repeat(ob,root,az=offset+tau*j/count)
        if layer:q["display_layer"]=layer
    return ob

def both_ends(root,s,name):
    ob=finish(s,name,root)
    repeat(ob,root,az=pi)
    return ob

def spiral(s,k,x,z,y,r,hand,t=.019):
    chain=[]
    for a in circle(0,2.625*pi,21):
        w=r*(1-.103*a)
        chain.append((x+hand*w*sin(a),-y,z-w*cos(a)))
    tube(s,k,chain,t,7)
    oval(s,k,chain[-1],(1.58*t,.85*t,1.56*t),7,4)

def drop_leaf(s,k,a,r,z,h,b,tip,bend=0,spine=False):
    # Flared leaf with alternating teeth, ridged midrib and rolled lip.
    sections=[(0,0,.26),(.18,.066,.58),(.33,.14,.91),(.395,.149,.66),
              (.56,.208,1),(.635,.224,.69),(.77,.36,.94),(.801,.407,.64),
              (.93,.596,.75),(.981,.853,.47),(.938,1,.13)]
    rows=[]
    for i,(v,bulge,span) in enumerate(sections):
        pts=[]
        for f in (-1,-.52,0,.52,1):
            notch=(.091-.034*abs(f)) if i in (2,4,6) else 0
            p=radial(a,r+tip*(bulge+(.075 if not f else -.048 if abs(f)<1 else .11)),
                     z+h*(v+abs(f)*notch),b*span*f+bend*v)
            pts.append(p)
        rows.append(pts)
    loft(s,k,rows,False,True)
    if spine:
        tube(s,k,[q[2] for q in rows[:-1]],.031*h,6)
    last=rows[-4:]
    loft(s,"calyx",[[(x-.009*sin(a),y+.009*cos(a),t-.009) for x,y,t in row[::-1]] for row in last],False,True)

def petal(s,k,x,d,z,r,n=6,pip=False):
    # Shallow quatrefoils and flowers, normal to the facade.
    for a in circle(0,tau,n)[:-1]:
        p=[(x+r*u*cos(a),-d-r*v,z+r*u*sin(a)) for u,v in
           [(.07,.05),(.52,.175),(.893,.038),(1,.077)]]
        tube(s,k,p,[.083*r,r*1.49/n,r*.868/n,.055*r],6)
    if pip:oval(s,k,(x,-d-.16*r,z),(.251*r,.171*r,.251*r),8,4)

def cap_square(s,k,r,b,z,h,n=8):
    prof=[]
    for j in range(4):
        for t in circle(-1,1,n)[:-1]:
            p=radial(j*pi/2,r-b*(1-t*t),z,r*t)
            prof.append(p[:2])
    panel(s,k,prof,z,z+h)

def leaves(s,k):
    for j in range(8):
        a=j*pi/4
        drop_leaf(s,k,a,.408,-.991,.465,.154,.233,0,True)
        drop_leaf(s,k,a+pi/8,.391,-.905,.615,.194,.278,0,True)
        # Shadowed neck and curl of a cauliculus.
        chain=[radial(a,r,h) for r,h in ((.443,-.698),(.496,-.521),(.568,-.373),(.588,-.314))]
        tube(s,"calyx",chain,[.044,.068,.051,.083],7)
    for j in range(4):
        n=len(s["v"])
        for d in (-1,1):
            # Corner and inner scrolls spring from the leaves.
            vpath(s,k,[(d*x,z) for x,z in ((.247,-.537),(.343,-.371),(.437,-.232),(.555,-.132),(.685,-.121))],.552,.036,7)
            spiral(s,k,d*.626,-.204,.648,.119,d,.028)
            spiral(s,k,d*.169,-.246,.553,.081,-d,.022)
            oval(s,k,(d*.626,-.611,-.204),(.093,.084,.097),10,5)
        vpath(s,k,[(0,-.574),(.037,-.45),(.015,-.307),(0,-.103)],.491,.021,7)
        petal(s,k,0,.58,-.083,.102,7,True)
        spin_at(s,n,j*pi/2)

def classical(s,head,dome=False,fluted=True):
    # Nominal 30'5" order. The curve of the shaft is sampled at the
    # necking, entasis, lower third and the terminations of the flutes.
    k,w,r=("dome-white","iron-cream",.462) if dome else ("column","georgia",.47)
    quad(s,w,0,.075,0,1.371,.15,1.371,.014)
    prof=[(.656,.139),(.659,.164),(.626,.18),(.638,.189),(.642,.223),
          (.626,.251),(.584,.278),(.588,.298),(.527,.32),(.515,.34),
          (.551,.369),(.554,.391),(.532,.424),(.541,.449),(.542,.482),
          (.521,.506),(.486,.518),(.49,.542),(.475,.551),(r,.646)]
    turn(s,w,prof,64)
    top=head-1.093
    sections=[(.58,1,0),(.722,1,1),(2.737,.987,1),(5.632,.943,1),
              (top-.414,.891,1),(top-.121,.879,1),(top,.878,0)]
    rows=[]
    for h,q,t in sections:
        row=[]
        for j in range(24):
            for u,f in ((-.49,0),(-.433,0),(-.315,.66),(0,1),(.315,.66),(.433,0)):
                if not fluted and u not in (-.49,0):continue
                a=(j+.5+u)*tau/24
                row.append(radial(a,(r-.031*f*t*int(fluted))*q,h-.057*f if h==.722 else h+.043*f if h==top-.121 else h))
        rows.append(row)
    loft(s,k,rows)
    turn(s,w,[(.412,top-.02),(.427,top+.017),(.454,top+.026),(.456,top+.054),
              (.452,top+.074),(.426,top+.082),(.414,top+.099),(.406,top+.142),
              (.411,top+.337),(.429,top+.582),(.467,top+.721),(.533,top+.91),
              (.56,top+1.015)],58)
    start=len(s["v"])
    leaves(s,"dome-white" if dome else "acanthus")
    for rr,bb,z,h in ((.729,.171,-.148,.041),(.698,.142,-.108,.061),(.768,.184,-.052,.052)):
        cap_square(s,k,rr,bb,z,h)
    spin_at(s,start,0,h=head)

def distribute(root,s,name,instances):
    ob=None
    for x,y,z,a,scale in instances:
        if ob is None:
            ob=finish(s,name,root,(x,y,z),a)
            ob.scale=(scale,)*3 if isinstance(scale,(float,int)) else scale
        else:
            repeat(ob,root,(x,y,z),a,scale)
    return ob

def station(x,y,z=ORDER,a=0,q=1):
    return (x,y,z,a,q)

def pedestal(s,x,y,b=1.481,h=1.375):
    q=.917*h
    for w,z,t,k in ((1.08,-.19,.256,"white"),(1.048,.052,.084,"fillet"),
                    (1,.133,.08,"georgia"),(.96,.197,q-.184,"rock"),
                    (1.046,q,.125,"georgia"),(1.071,q+.12,.061,"white")):
        box(s,k,(x,y,FIRST+z+t/2),(b*w,b*w,t),bevel=.016)
    for j in range(4):
        n=len(s["v"])
        quad(s,"jamb",0,.11+q/2,b*.478,b*.733,q-.512,.045)
        quad(s,"white",0,.11+q/2,b*.494,b*.666,q-.608,.033,.012)
        spin_at(s,n,j*pi/2,x,y)

def corner_ring(s,k,p,ri,ro,z,t,n=144):
    # Continuous circular opening through a polygonal transition.
    sections=[]
    for i in range(n):
        a=tau*i/n
        r=ro/cos((a+pi/p)%(tau/p)-pi/p)
        sections.append([radial(a,x,h) for x,h in ((ri,z),(r,z),(r,z+t),(ri,z+t))])
    # Local direction is +tangent. Run upwards on the outside first.
    loft(s,k,[row[::-1] for row in sections]+[sections[0][::-1]],smooth=False)

def ogee(s,k,r,z,h,w,n=144):
    profile=[(r+w*u,z+h*v) for u,v in
             ((0,0),(.34,.114),(.386,.23),(.413,.414),(.622,.674),
              (.783,.731),(.833,.809),(.992,.843),(1,1))]
    turn(s,k,profile,n)

def ledge(s,k,r,z,h,w,inner=None,n=144):
    section(s,[k],[(inner if inner else r-.56,z),(r,z),(r+w*.08,z+h*.086),
                   (r+w*.114,z+h*.316),(r+w*.768,z+h*.488),
                   (r+w*.79,z+h*.659),(r+w,z+h*.685),(r+w,z+h),
                   (inner if inner else r-.56,z+h)],n)

def rcap(z):
    # Rounded shoulder below the plate crown. The balcony masks the cut.
    return 13.841*sqrt(max(.006,1-((z-SHELL+2.123)/14.64)**2))

def wrap(s,n,rad):
    s["v"][n:]=[radial(x/rad,-y,z) for x,y,z in s["v"][n:]]

def bank(s,n):
    # Map the radii of a flat detail in (arc, offset, height) onto the shell.
    s["v"][n:]=[radial(x/13.3,rcap(z)-y,z) for x,y,z in s["v"][n:]]

def cornice_plan():
    # x1, x2, western plane, eastern plane, drop. West and east are
    # distances from the origin. Local normals are resolved at each return.
    parts=[(-OLD,OLD,WFACE,EAST,0),(-BLOCK,BLOCK,WCOL+.631,-WFACE+.47,0),
           (-24.807,24.807,-EAST+.623,EPORCH+.636,0),
           (-12.118,12.118,-EPORCH+.428,ECOL+.713,0)]
    for d in (-1,1):
        x=d*X
        parts+= [(min(d*(OLD-.672),d*OX),max(d*(OLD-.672),d*OX),WEST,EAST,0),
                 (d*BRIDGE-LINK/2-.37,d*BRIDGE+LINK/2+.37,11.824,21.93,.915),
                 (x-WX,x+WX,WY,WINGCOL+.65,0),(x-16.127,x+16.127,WINGCOL+.65,-WY+.36,0),
                 (x-11.891,x+11.891,-WINGCOL+.22,WINGOUT+.672,0),
                 (min(d*(WEND+.603),d*(WALL+2*WX-.291)),max(d*(WEND+.603),d*(WALL+2*WX-.291)),18.458,18.458,0)]
    return parts

def front_gables():
    return [(0,ECOL+.713,12.118,4.317),(-X,WINGOUT+.672,11.891,3.546),(X,WINGOUT+.672,11.891,3.546)]

def arch_top(x,z,r,n=24):
    return [(x+r*cos(a),z+r*sin(a)) for a in circle(0,pi,n)]

def arch_panel(s,k,x,y,z,r,h,depth,n=24):
    facade(s,k,[(x-r,z),(x+r,z)]+arch_top(x,z+h,r,n),y-depth,y)

def vault(s,k,x,y,z,r,w,d,n=24):
    # Continuous, splayed return across the intrados. Use the same
    # angular subdivision for both visible concentric mouldings.
    rows=[[(x+t*cos(a),-p,z+t*sin(a)) for t,p in
           ((r,y),(r+w,y),(r+w,y-d),(r,y-d))] for a in circle(0,pi,n)]
    loft(s,k,rows,smooth=True,caps=True)

def lunette(s,k,x,z,y,r,h,w,n=22):
    q=[(x+r,z)]+arch_top(x,z+h,r,n)+[(x-r,z)]
    vpath(s,k,q,y,w,7)

def arched_light(s,x,y,z,r,h,k="unlit",m="sash",bars=3,pitch=.658,t=.037):
    arch_panel(s,k,x,y,z,r,h,.058)
    y+=.028
    lunette(s,m,x,z,y,r,h,t)
    quad(s,m,x,z,y,2*r+.016,t*1.8,t*2)
    count=max(3,round(h/pitch))
    for j in range(1,count+1):
        d=t*(2.061 if j in (count,count//2) else 1.013)
        quad(s,m,x,z+j*h/count,y,2*r,d,t*1.73)
    for j in range(1,bars):
        u=2*r*j/bars-r
        quad(s,m,x+u,z+h/2,y+.008,t,h+.01,t*1.35)
    q=.41*r
    vpath(s,m,arch_top(x,z+h,q,12),y+.009,t*.594,6)
    for j in range(1,5):
        a=j*pi/5
        face_line(s,m,x+q*cos(a),z+h+q*sin(a),x+r*cos(a),z+h+r*sin(a),y+.004,t,t)

def arch_trim(s,k,x,y,z,r,h,depth):
    for u in (-r-.133,r+.133):
        quad(s,k,x+u,z+h/2,y-depth/2,.266,h,depth)
        quad(s,"fillet",x+u,z+h-.063,y+.015,.312,.121,.08)
    vault(s,k,x,y,z+h,r,.267,depth)
    lunette(s,"fillet",x,z,y,r+.036,h,.036)
    lunette(s,"fillet",x,z,y,r+.21,h,.047)
    # Voussoirs flaring towards a carved keystone.
    facade(s,k,[(x-.091,z+h+r-.028),(x+.091,z+h+r-.028),
                (x+.194,z+h+r+.324),(x-.194,z+h+r+.324)],y-.066,y+.148)
    petal(s,"fillet",x,y+.151,z+h+r+.154,.104,6,True)

def spindle(s,k,x,y,z,h,b,n=12):
    turn(s,k,[(r*b,z+t*h) for r,t in
         ((.883,0),(.886,.085),(.67,.134),(.631,.23),(.908,.318),(.999,.442),
          (.903,.562),(.642,.659),(.419,.763),(.421,.83),(.756,.875),
          (.783,.93),(.93,.942),(.931,1))],n,(x,y,0))

def face_console(s,k,x,y,z,b,h,d,scroll=True):
    # S-shaped profile repeated around both cornices.
    p=[(0,-1),(.381,-.991),(.616,-.857),(.504,-.638),
       (.374,-.617),(.401,-.483),(.758,-.452),(1,-.219),(.988,0),(0,0)]
    n=len(s["v"])
    facade(s,k,[(-u*d,z+v*h) for u,v in p],-b*.5,b*.5)
    if scroll:
        for j in (-1,1):
            spiral(s,k,-.734*d,z-.241*h,b*j*.499,.187*h,-1,.049*h)
            spiral(s,k,-.346*d,z-.804*h,b*j*.504,.14*h,1,.044*h)
    spin_at(s,n,pi/2,x,-y)
    quad(s,"fillet",x,z+.016,y+d*.42,b+.082,.083,d*1.116)
    if scroll:
        petal(s,"egg",x,y+d*1.002,z-.172*h,b*.289,6,True)

def acorn(s,x,d,z,sign):
    # Turned tip and a scalloped collar. Scale from AOC's side by side
    # view of the casting and a basketball.
    n=len(s["v"])
    turn(s,"rib",[(r,h*sign) for r,h in
        [(0,-.013),(.153,-.01),(.157,.024),(.116,.074),(.124,.113),(.134,.165),
         (.117,.208),(.095,.233),(.027,.277),(.011,.322),(0,.332)][::sign]],18)
    for j in range(15):
        a=tau*j/15
        q=len(s["v"])
        oval(s,"dome-white",(0,-.145,sign*.031),(.036,.064,.061),7,4)
        spin_at(s,q,a)
    spin_at(s,n,0,x,-d,z)

def bolt_frame(s,k,p,z,d,t,r):
    vpath(s,k,[(x*t,z+y*t) for x,y in p+[p[0]]],d,r,7)

def cap_glass(s):
    z=SHELL+2.087
    arch=[(.426,-.592),(.422,.558),(.357,.592),(.174,.851),(-.175,.851),
          (-.357,.592),(-.422,.558),(-.426,-.592),(-.306,-.628),
          (-.174,-.841),(.171,-.841),(.319,-.628)]
    for k,d,w in (("iron-grey",.139,1.324),("rib",.221,1.202),("fanlight",.246,1)):
        facade(s,k,[(x*w,z+y*w) for x,y in arch],d-.103,d)
    bolt_frame(s,"iron-lip",arch,z,.253,1.143,.056)
    bolt_frame(s,"iron-grey",arch,z,.275,1.023,.034)
    for j in (-1,1):
        quad(s,"iron-cream",j*.544,z,.205,.085,1.172,.113)
        for d in (-1,1):
            spiral(s,"dome-white",j*.328,z+d*.896,.237,.124,j*d,.036)
    for sign in (-1,1):
        t=z+sign*1.292
        petal(s,"rib",0,.236,t,.221,7,True)
        for f in (-1,1):
            for j in range(3):
                path=[(f*u,.231,h*sign+t) for u,h in ((.062,0),(.243,.139+j*.061),
                         (.33+.064*j,.159+.11*j),(.471+.089*j,.134+.154*j))]
                tube(s,"rib",[(x,-y,h) for x,y,h in path],[.031,.067,.09,.014],7)
    bank(s,0)
    # The cast tips remain vertical rather than following the pane slope.
    acorn(s,0,rcap(z+1.651)+.211,z+1.631,1)
    acorn(s,0,rcap(z-1.649)+.211,z-1.638,-1)

def bal_drum(s,k,r,z,h,piers,w=.221):
    for f,t,u in ((0,.104,1.14),(.099,.157,.91),(.824,.898,.969),(.903,1,1.08)):
        annulus(s,k,r-u*w,r+u*w,z+h*f,z+h*t,144)
    for j in range(piers):
        a=(j+.5)*tau/piers
        plate(s,k,a,r,z+.485*h,.611*h,.849*h,w*2.075,.018)
        plate(s,"iron-grey",a,r+1.033*w,z+.496*h,.478*h,.558*h,.024)
        plate(s,k,a,r+1.056*w,z+.503*h,.395*h,.473*h,.029)
        plate(s,"iron-lip",a,r,z+.93*h,.738*h,.151*h,w*2.55,.015)

def small_letter(s,title,x,y,z,w,h,k="inscription"):
    # Fine incised text, including building number and visitor entrance.
    alphabet={"3":["197988866535","5583817010"],"5":["8919156584827010"],
        "A":["105990","2474"],"B":["101979886515","1565837010"],
        "C":["89192918211080"],"D":["10196987827010"],"E":["89191080","1585"],
        "F":["101989","1585"],"G":["891929182110808545"],"H":["1019","8980","1585"],
        "I":["1989","1080","5950"],"J":["891959511830"],"L":["191080"],"M":["1019548980"],"N":["10198089"],
        "O":["182979888170201118"],"P":["10196988756515"],"R":["10196988756515","5580"],
        "S":["89291816358381702010"],"T":["0999","5950"],"U":["191120708189"],
        "V":["194089"],"W":["1920547089"],"Y":["195589","5550"],"K":["1910","891580"]}
    alphabet["0"]=alphabet["O"]
    pitch=w/len(title)
    r=.105*h
    for j,ch in enumerate(title):
        a=x+pitch*(j-(len(title)-1)/2)
        for chain in alphabet.get(ch,[]):
            p=[(a+pitch*(int(u)-5)*.086,z+int(v)*h/9) for u,v in zip(chain[::2],chain[1::2])]
            for (u,v),(q,t) in zip(p,p[1:]):
                face_line(s,k,u,v,q,t,y,r,r*.67)
            for u,v in p:quad(s,k,u,v,y,r*.864,r*.858,r*.68)

def spear_leaf(s,k,a,b,r,n=8,w=.54):
    v=Vector(b)-Vector(a)
    c=Vector(a)
    t=v.normalized()
    p=t.orthogonal().normalized()
    q=t.cross(p)
    loft(s,k,[[tuple(c+v*f+(p*sin(h)+q*w*cos(h))*(d*r)) for h in
              [i*tau/n for i in range(n)][::-1]] for f,d in ((0,.076),(.31,.851),(.57,1),(.89,.419),(1,.051))],caps=True)

def laurel(s,k,x,y,z,r,n,w):
    path=[(x+r*cos(a),-y,z+r*sin(a)) for a in circle(0,tau,32)]
    tube(s,k,path,w*.387,6)
    for j in range(n):
        a=j*tau/n
        for m in (-1,1):
            p=a+tau/n*1.664
            t=r+m*w*1.058
            spear_leaf(s,k,(x+r*cos(a),-y,z+r*sin(a)),(x+t*cos(p),-y-w*.71,z+t*sin(p)),w*.44,6,.767)
            if not j%2 and m==1:
                oval(s,k,(x+r*cos(a),-y-w*.89,z+r*sin(a)),(w*.325,w*.27,w*.31),6,4)

def five(s,k,x,y,z,r,phase=0):
    p=[(x+t*sin(phase+j*pi/5),z+t*cos(phase+j*pi/5)) for j in range(10)
       for t in [r*(.411 if j%2 else 1)]]
    facade(s,k,p,y,y+r*.209)

def shrink(s,n,sx,sy,sz,x=0,y=0,z=0):
    s["v"][n:]=[(x+u*sx,y+v*sy,z+t*sz) for u,v,t in s["v"][n:]]

def contours(s,k,plans,n=64,steps=4):
    rows=[[(x+a*sin(t),y-b*cos(t),z) for t in circle(0,tau,n)[:-1]]
          for z,x,y,a,b in curve(plans,steps)]
    loft(s,k,rows,caps=True)

def ripple(a):
    return sin(a)*.761+.213*sin(a*2-.6)+.116*sin(a*3+1.37)

def classical_face(s,k,e,rich):
    # Modelled in a local 0.59 metre module at the base of the chin.
    # The profile of the cheeks is full across the eyes, flat below them.
    plans=[(.007,0,-.163,.048,.063),(.027,0,-.12,.112,.121),
           (.069,0,-.076,.15,.161),(.126,0,-.031,.176,.221),
           (.207,0,-.01,.194,.238),(.246,0,-.007,.199,.229),
           (.292,0,-.003,.196,.219),(.336,0,0,.196,.239),
           (.405,0,0,.191,.222),(.477,0,.01,.176,.191),
           (.539,0,.026,.124,.141),(.578,0,.02,.041,.044)]
    rows=[]
    for z,x,y,b,d in curve(plans,4 if rich else 2):
        row=[]
        for a in circle(-pi,pi,80 if rich else 38)[:-1]:
            t=x+b*sin(a)
            # Orbits, mouth corners and malar planes.
            yy=y-d*cos(a)
            if cos(a)>0:
                f=abs(t)
                yy+=.018*exp(-((f-.086)/.061)**2-((z-.258)/.032)**2)
                yy-=.019*exp(-((f-.126)/.057)**2-((z-.199)/.061)**2)
                yy-=.017*exp(-((f-.071)/.076)**2-((z-.312)/.041)**2)
                yy+=.011*exp(-((f-.057)/.011)**2-((z-.113)/.018)**2)
            row.append((t,yy,z))
        rows.append(row)
    loft(s,k,rows,caps=True)
    contours(s,k,[(.147,0,-.238,.023,.021),(.165,0,-.258,.041,.044),
                  (.179,0,-.265,.034,.04),(.248,0,-.241,.024,.034),(.308,0,-.222,.027,.031),
                  (.337,0,-.207,.046,.022)],20 if rich else 10,3)
    for d in (-1,1):
        oval(s,k,(.037*d,-.244,.164),(.024,.023,.019),12,6)
        oval(s,e,(.028*d,-.27,.157),(.009,.004,.005),8,4)
        oval(s,k,(.087*d,-.202,.258),(.05,.025,.029),16,9)
        if rich:
            oval(s,e,(.087*d,-.227,.258),(.012,.004,.013),16,10)
            oval(s,k,(.085*d,-.232,.265),(.004,.003,.003),8,5)
        for t in (-1,1):
            tube(s,k,[(d*(.039+.097*a),-.232+.036*a,.258+.011*(a-.51)+t*.021*sin(pi*a)) for a in circle(0,1,11 if rich else 6)],.008 if t<0 else .011,8)
        tube(s,k,curve([(d*.026,-.246,.302),(d*.093,-.227,.315),(d*.147,-.191,.297)],5),.012,7)
        oval(s,k,(.195*d,.021,.216),(.038,.037,.076),14,8)
        vpath(s,k,[(d*.214,.165),(d*.228,.211),(d*.223,.262)],.009,.011,7)
    for a,b,r in ((.112,.009,.011),(.089,.012,.014)):
        pts=[(u*.065,-.248+.011*u*u,a+b*(.85-abs(u))+.0015*cos(u*6)) for u in circle(-1,1,16)]
        tube(s,k,pts,[.003+r*max(0,1-u*u) for u in circle(-1,1,16)],8)
    tube(s,e,[(u*.058,-.252+.014*u*u,.105-.0014*cos(u*3)) for u in circle(-1,1,10)],.003,6)

def folded_robe(s,k,levels,cycles,turning,n=124):
    rows=[]
    for v,(z,x,y,w,b,f,skew) in enumerate(levels):
        row=[]
        for a in circle(-pi,pi,n)[:-1]:
            phase=cycles*a+turning*v/len(levels)+.67*sin(2*a+v*.087)
            q=f*(ripple(phase)+.156*cos(5*a))
            row.append((x+sin(a)*(w+q),y-cos(a)*(b+.881*q),z+sin(a)*skew))
        rows.append(row)
    loft(s,k,rows,caps=True)

def fringe(s,k,path,w,gap,under=True):
    tube(s,k,path,w*.183,7)
    step=0
    for j,(a,b) in enumerate(zip(path,path[1:])):
        v=Vector(b)-Vector(a)
        step+=v.length
        if step>=gap:
            step-=gap
            oval(s,"edge",a,(w*.238,w*.238,w*.259),9,5)
            if under:
                x,y,z=a
                for i in (-1,0,1):
                    d=i*w*.203
                    tube(s,"tassel",[(x,y,z),(x+d*.57,y,z-w*.57),
                         (x+d,y-.017,z-w*(1.111+.177*cos(j)))],[.019,w*.193,w*.21],7)

def sleeve(s,k,levels):
    rows=[]
    for i,(x,y,z,r) in enumerate(curve(levels,7)):
        row=[]
        for a in circle(0,tau,60)[:-1]:
            rr=r+.023*ripple(a*12+i*.123)+.013*ripple(a*4+i*.467)
            row.append((x+rr*sin(a),y-rr*cos(a),z+rr*.213*cos(a)))
        rows.append(row)
    loft(s,k,rows,caps=True)
    return rows[0]

def brass_hand(s,k,x,y,z,d):
    oval(s,k,(x,y,z),(.111,.086,.167),18,9)
    for j in range(4):
        u=x+d*(j-1.57)*.051
        h=(.171,.207,.194,.155)[j]
        t=(u+.007*d,y-.095,z-h)
        tube(s,k,curve([(u,y-.011,z-.031),(u+d*.004,y-.065,z-.104),t,(u-d*.023,y-.071,z-h-.044)],4),
             [.032]*9+[.03,.027,.022,.018],9)
        oval(s,k,(u-d*.022,y-.07,z-h-.043),(.018,.02,.018),8,4)
    tube(s,k,curve([(x-.014*d,y-.032,z+.086),(x-.099*d,y-.107,z+.016),
                     (x-.12*d,y-.143,z-.077)],4),.04,9)

def walk_edges():
    # Clockwise as seen from underneath. Width, world centre, azimuth,
    # drop of the two colonnaded links, omitted balustrade on raking work.
    out=[]
    def edge(a,b,c,d,z=0,r=False):
        w=hypot(c-a,d-b)
        if w>.01:out.append((w,(a+c)/2,(b+d)/2,atan2(d-b,c-a),z,r))
    # Western elevation and the eastern extension.
    def line(a,b,y,z=0,r=False):
        edge(a,y,b,y,z,r) if y<0 else edge(b,y,a,y,z,r)
    line(-BLOCK,BLOCK,-WCOL-.631)
    line(-12.118,12.118,ECOL+.713,0,True)
    for sign in (-1,1):
        def wide(a,b,y,z=0,r=False):
            line(min(sign*a,sign*b),max(sign*a,sign*b),y,z,r)
        def ret(x,a,b,z=0,r=False):
            if sign<0:a,b=b,a
            edge(sign*x,a,sign*x,b,z,r)
        wide(BLOCK,OLD,-WFACE)
        wide(OLD,OX,-WEST)
        ret(BLOCK,-WCOL-.631,-WFACE)
        ret(OLD,-WFACE,-WEST)
        ret(OX,-WEST,-11.789)
        ret(OX,21.91,EAST)
        wide(12.118,24.807,EPORCH+.636)
        wide(24.807,OX,EAST)
        ret(24.807,EAST,EPORCH+.636)
        ret(12.118,EPORCH+.636,ECOL+.713)
        wide(OX,WALL,-11.824,.915)
        wide(OX,WALL,21.93,.915)
        # Both Walter wings.
        ret(WALL,-11.824,-WY)
        ret(WALL,WINGCOL+.65,21.93)
        wide(WALL,X-16.127,-WY)
        ret(X-16.127,-WY,-WINGCOL-.65)
        wide(X-16.127,X+16.127,-WINGCOL-.65)
        ret(X+16.127,-WINGCOL-.65,-WY)
        wide(X+16.127,X+WX,-WY)
        ret(X+WX,-WY,-18.458)
        wide(X+WX,WEND+.603,-18.458)
        ret(WEND+.603,-18.458,18.458)
        wide(X+WX,WEND+.603,18.458)
        ret(X+WX,18.458,WINGCOL+.65)
        wide(X+11.891,X+WX,WINGCOL+.65)
        wide(X-11.891,X+11.891,WINGOUT+.672,0,True)
        wide(WALL,X-11.891,WINGCOL+.65)
        ret(X-11.891,WINGOUT+.672,WINGCOL+.65)
        ret(X+11.891,WINGCOL+.65,WINGOUT+.672)
    return out

def frieze_rail(s,w,z,d,scale,piers=0):
    # Height scale applied at the end. Short piers separate the turned
    # marble balusters. Pier thickness is independent of bay width.
    n=len(s["v"])
    num=max(1,round(w/5.178)) if not piers else piers
    dist=w/num
    k=min(1.462,dist*.318)
    for low,h,b,type_ in ((0,.212,.611,"rock"),(.205,.283,.534,"georgia"),
                           (.478,.103,.589,"white"),(1.605,.134,.532,"georgia"),
                           (1.73,.148,.617,"fillet"),(1.873,.086,.654,"white")):
        quad(s,type_,0,h/2+low,0,w,h,b)
    for j in range(num+1):
        x=-w/2+j*dist
        u=k*.5 if j in (0,num) else k
        x+=u/2 if j==0 else -u/2 if j==num else 0
        quad(s,"rock",x,.991,.005,u,1.63,.716)
        quad(s,"fillet",x,1.68,.011,u+.062,.17,.763)
        quad(s,"white",x,1.889,.003,u+.109,.234,.792)
        if j in (0,num) or u<.69:continue
        quad(s,"shadow-stone",x,1.094,.356,u-.262,.73,.042)
        quad(s,"white",x,1.094,.388,u-.324,.648,.046)
    count=max(3,round((dist-k)/.459))
    for j in range(num):
        for i in range(count):
            x=-w/2+j*dist+k/2+(dist-k)*(i+.5)/count
            spindle(s,"georgia",x,0,.55,1.069,.148,9)
            quad(s,"georgia",x,.591,0,.344,.124,.346)
    shrink(s,n,1,1,scale,0,-d,z)

def linear_course(s,b,w,d,start,dentils=True):
    z=FASCIA-start
    for t,h,y,k in ((0,.083,.098,"fillet"),(.081,.172,.031,"georgia"),(.248,.181,.013,"rock"),
                 (.426,.109,.117,"white"),(.531,.102,.154,"fillet"),(.615,.82,.071,"bled"),
                 (1.39,.108,.168,"georgia"),(1.483,.087,.235,"white"),(1.53,.077,.282,"fillet"),
                 (1.607,.221,.115,"rock"),(1.79,.18,.335,"white"),(1.946,.102,.31,"georgia"),
                 (2.032,.132,.369,"fillet"),(2.14,.084,.379,"white")):
        quad(s,k,0,CAP-start+t+h/2,d+(y-.132)/2,w+2*y,h,y+.132)
    if not dentils:return
    u=max(1,round(w/.351))
    for j in range(u):
        x=(.5+j)*w/u-.5*w
        quad(b,"fillet",x,z-.519,d+.237,.162,.222,.221)
        quad(b,"fillet",x,z-.664,d+.119,.091,.083,.127)
    u=round(w/.773)
    for j in range(u):
        x=(j+.5)*w/u-.5*w
        quad(b,"bracket",x,z-.91,d+.042,.172,.199,.142)

def local_wall(s,kit,fn):
    for w,x,y,a,z,r in kit:
        n=len(s["v"])
        fn(s,w,z,r)
        spin_at(s,n,a,x,y)

def elevations():
    # Local X runs right, negative Y faces out, elevation starts at z=E.
    # Each wall has its own list of occupied bays and pilaster axes.
    # The positive side will be mirrored after the masonry is built.
    w=[]
    def wall(name,x,y,a,b,bays,pilasters=(),drop=0):
        w.append((name,x,y,a,b,bays,pilasters,drop))
    def blanks(u):return [(v,"normal") for v in u]
    for d,r in ((-1,WEST),(1,EAST)):
        a=0 if d<0 else pi
        inner=OLD if d<0 else 24.807
        centre= (inner+OX)*.5
        h=(OX-inner)*.5
        wall("bulfinch",centre,d*r,a,2*h,[
            (-9.752,"segment"),(-5.245,"segment"),(0,"palladian"),(5.245,"segment"),(9.752,"segment")],
            [-h+1.248,-7.481,-2.903,2.903,7.481,h-1.248])
        # The two short, inward-looking faces behind the colonnades.
        x=X-WX
        for side,x in ((1,OX),(-1,x)):
            p,q=((-r if side==1 else -WY),-7.512) if d<0 else (17.41,(r if side==1 else WY))
            count=max(2,round((q-p)/4.219))
            step=(q-p)/count
            wall("court",x,(p+q)*.5,side*pi/2,q-p,
                 [(step*(j+.5-count/2),"pediment") for j in range(count)],
                 [(step*(j-count/2)) for j in range(1,count)])
    wall("projecting",OLD,-(WEST+WFACE)*.5,pi/2,WFACE-WEST,
         [(i*4.326,"pediment") for i in (-1.5,-.5,.5,1.5)],
         [i*4.326 for i in range(-2,3)])
    wall("northwest",.5*(BLOCK+OLD),-WFACE,0,OLD-BLOCK,[(0,"pediment")],
         [-4.101,-2.658,2.658,4.101])
    # Main wing elevations cut through the full-depth wall cladding.
    wall("garden",X,-WY,0,WX*2,
         [(-18.337,"pediment")]+blanks([i*(11+1.5/12)*FT for i in range(-4,5)])+[(18.337,"pediment")],
         [-20.583,-16.197,16.197,20.583])
    wall("congress",X,WY,pi,WX*2,[(i*3.14,"door" if not i else "pediment") for i in range(-6,7)],
         [i*3.14 for i in (-6.5,-5.5,-4.5,-3.5,-2.5,-1.5,1.5,2.5,3.5,4.5,5.5,6.5)])
    pitch=(12+10.5/12)*FT
    wall("end",X+WX,0,pi/2,WY*2,
         [(i*pitch,"pediment" if abs(i)>4 else "normal") for i in range(-8,9)],
         [j*pitch for j in (-8.9,-7.5,-6.5,-5.5,-4.5,4.5,5.5,6.5,7.5,8.9)])
    for d,y in ((0,-8.014),(pi,18.114)):
        wall("link",BRIDGE,y,d,LINK,[(u,"normal") for u in (-3.12,0,3.12)],ARCADE,.915)
    return w

def centre_elevations():
    return [("recessed",0,-WFACE,0,2*BLOCK,
            [(x,"doors" if not x else "round") for x in FIVE],COUPLED,0),
            ("projection",0,-WCOL-.553,0,2*BLOCK,[(x,"portal" if not x else "normal") for x in FIVE],(),0),
            ("centre",0,EAST,pi,49.614,[(i*4.389,"doors" if not i else "niche" if abs(i)==2 else "round" if abs(i)<3 else "normal")
             for i in range(-5,6)],[-23.224,-18.91,-14.376,-10.901,-6.492,-2.244,2.244,
                                      6.492,10.901,14.376,18.91,23.224],0)]

def apertures(bays,base):
    a=[]
    for x,type_ in bays:
        tall=type_ in ("round","palladian","niche")
        wide=type_ in ("door","doors","portal")
        if base:
            if type_=="portal":
                a.append((x,E+.016,2.31,4.641,"west-door"))
            elif type_=="palladian":
                a.append((x,E+.787,1.923,3.811,"west-grand"))
            else:
                a.append((x,E+1.372,4.75*FT,9.75*FT,"basement"))
        elif type_=="doors":
            a.append((x,FIRST+.016,3.179,5.489,"entry"))
            a.append((x,FIRST+6.501,1.827,1.466,"relief"))
        else:
            if wide:a.append((x,FIRST+.006,2.327,4.513,"bronze-door"))
            elif tall:a.append((x,FIRST+.844,1.862,4.156,"niche" if type_=="niche" else "venetian"))
            else:a.append((x,FIRST+.923,4.75*FT,10*FT,type_))
            a.append((x,FIRST+6.237,4.75*FT,4.75*FT,
                      "oculus" if type_=="palladian" else "square"))
    return a

def stone_courses(s,name,width,bays,drop):
    for base in (True,False):
        if (name=="projection" and not base) or (name=="recessed" and base):continue
        start,top=(E-.075,FIRST) if base else (FIRST,CAP+.031-drop)
        # Cut horizontal courses around the openings. Each pier retains
        # a side and a return instead of a dark panel over a solid wall.
        gaps=apertures(bays,base)
        count=12 if base else 10
        seq=[start+(top-start)*t/count for t in range(count+1)]
        seq=sorted(set(seq+[q for x,z,w,h,k in gaps for q in (z,z+h) if start<q<top]))
        third=0
        for a,b in zip(seq,seq[1:]):
            if b-a<.001:continue
            h=b-a
            last=-width*.5
            lo=a
            indent=.034 if base else .006
            if any(abs(a-start-(top-start)*t/count)<.0001 for t in range(count)):
                lo+=min(indent,h*.144)
                third+=1
            pieces=[]
            for x,z,w,height,k in gaps:
                if z<=(a+b)/2<z+height and x-w/2>last:
                    pieces.append((last,x-w/2))
                    last=x+w/2
            if width*.5>last+.007:pieces.append((last,width*.5))
            for j,(l,r) in enumerate(pieces):
                count2=max(1,round((r-l)/(3.181 if base else 4.187)))
                for t in range(count2):
                    k=TRAVERTINE[(j*3+t*13+third*4)%len(TRAVERTINE)]
                    step=(r-l)/count2
                    x=l+(t+.5)*step
                    quad(s,k,x,(b+lo)/2,.019-.266,step-.005,b-lo,.532)
                    if base and lo>a:
                        quad(s,"block",x,(a+lo)/2,-.181,step-.005,lo-a,.326)
        if base:
            for z,b,y,h,k in ((.093,.191,.18,.41,"stone"),(.508,.733,.123,.251,"georgia"),
                      (.897,.16,.143,.277,"rock"),(5.139,.198,.182,.471,"white"),
                      (5.441,.442,.107,.337,"bled"),(5.795,.13,.273,.549,"fillet"),
                      (6.161,.619,.177,.551,"georgia"),(6.553,.194,.319,.688,"white"),
                      (6.766,.198,.271,.724,"stone")):
                if name=="projection" and z<5.05:
                    for d in (-1,1):
                        quad(s,k,d*(width+2.59)/4,E+z,y-h*.5,(width-2.59)/2+.189,b,h)
                else:quad(s,k,0,E+z,y-h*.5,width+.15,b,h)

def rustication(s,x,y,z,w,h,d,b=.044):
    layers=[(1,0),(1,.051),(1,.745),(1,.914),(.954,1)]
    corners=[]
    for f,t in layers:
        b1=b if t in (0,1) else 0
        corners.append([(x+u*(w*.5-b1),-y-v*(d*.5-b1),z+h*t) for u,v in
                       ((1,-1),(-1,-1),(-1,1),(1,1))])
    loft(s,"georgia",corners,smooth=False,caps=True)

def sash(s,w,h,kind):
    # A normal sash is three lights wide. Preserve small variations in
    # the opening and mouldings between upper and ground floors.
    k="sash"
    d=-.153
    z=.031
    n=3 if h<1.6 else 6
    m=4 if w>1.7 else 3
    for i in range(1,m):
        quad(s,k,w*(i/m-.5),.5*h,d,.032,h,.047)
    for i in range(1,n):
        quad(s,k,0,h*i/n,d-.002,w,.066 if i*2==n else .032,.054)
    for f in (-1,1):
        quad(s,k,f*(w/2-.041),.5*h,d+.012,.093,h,.112)
        quad(s,"jamb",f*(w/2-.012),.5*h,d+.046,.025,h,.153)
        quad(s,"rock",0,.5*h+f*(h/2-z),d+.016,w,.084,.092)
    quad(s,"georgia",0,-.088,.036,w+.53,.15,.547)
    quad(s,"white",0,-.146,.017,w+.423,.113,.473)
    quad(s,"white",0,.003,.035,w+.512,.066,.529)

def window_case(s,w,h,style):
    r=w/2
    simple=style in ("normal","basement","square")
    t=.193 if simple else .214
    for d in (-1,1):
        for u,c,f,y in ((.5,1,.287,-.029),(.238,.236,.122,.093),(.919,.296,.092,.161)):
            quad(s,"white" if u!=.5 else "georgia",d*(r+t*u),h/2+t/2,y,t*c,h+t,f)
    for f,q,d in ((1,h+t*.5,.107),(.293,h+.056,.154),(.302,h+.157,.192)):
        quad(s,"georgia",0,q,d-.147,w+2*t,.191*f,.309)
    if simple:
        n=6 if style=="square" else 7
        for d in (-1,1):
            for j in range(n):
                quad(s,"fillet",d*(r+t*.63),h+.028+.029*j,.18,.285-.026*j,.029,.093)
        if style=="basement":
            facade(s,"fillet",[(-.162,h+.061),(.162,h+.061),(.238,h+.339),
                   (-.238,h+.339)],.12,.283)
        return
    for d in (-1,1):
        face_console(s,"georgia",d*(r+.312),.039,h+.401,.231,.683,.371)
        quad(s,"fillet",d*(r+.254),.018,.079,.386,.188,.285)
        quad(s,"rock",d*(r+.268),h*.5,.087,.197,h,.241)
    for y,t,b,v in ((.117,.27,w+.76,.346),(.329,.072,w+.89,.429),
                       (.448,.185,w+.937,.54),(.551,.098,w+1.08,.654)):
        quad(s,"white",0,h+y,v*.41,b,t,v)
    u=r+.54
    if style=="segment":
        radius=(u*u+.491**2)/.982
        theta=asin(u/radius)
        z=h+1.026-radius
        pts=[(radius*sin(a),z+radius*cos(a)) for a in circle(-theta,theta,22)]
        facade(s,"bled",pts,.074,.236)
        for q,b,y in ((0,.059,.421),(.084,.073,.518),(.181,.043,.591)):
            vpath(s,"fillet",[((radius+q)*sin(a),z+(radius+q)*cos(a))
                    for a in circle(-theta,theta,18)],y,b,7)
        facade(s,"rock",pts,.228,.439)
    else:
        facade(s,"rock",[(-u,h+.57),(u,h+.57),(0,h+1.146)],.087,.292)
        for d in (-1,1):
            for l,w1,y in ((0,.087,.233),(.097,.137,.357),(.19,.048,.438)):
                face_line(s,"fillet",d*u,h+.582+l,0,h+1.147+l,y,w1,.334)

def round_sash(s,oculus=False):
    w,h=1.862,4.156
    z=h-w/2
    r=w/2
    arched_light(s,0,-.129,0,r,z,"sky","sash",3,.572,.036)
    arch_trim(s,"white",0,.156,0,r,z,.241)
    quad(s,"georgia",0,-.091,.102,2.531,.191,.452,.021)
    # Solid shoulders beyond the curved glazed head.
    for d in (-1,1):
        pts=[(r*cos(a),z+r*sin(a)) for a in circle(0,pi/2,14)]
        facade(s,"rock",[(d*x,y) for x,y in pts+[(r,h)]],-.218,.029)
        for u in (.278,.34):
            quad(s,"fillet",d*(r+u),z*.45,.182,.136,z*.99,.177)
        face_console(s,"white",d*(r+.29),.135,z+.053,.19,.563,.218)
    if oculus:
        vault(s,"georgia",0,.149,5.899,2.457,.205,.246)
        vpath(s,"white",arch_top(0,5.899,2.641),.219,.063,8)
        for d in (-1,1):
            quad(s,"fillet",d*2.521,5.833,.097,.441,.139,.418)
            quad(s,"rock",d*2.519,2.832,.075,.269,5.76,.231)

def roundel(s,w):
    r=w/2
    n=len(s["v"])
    drum(s,"fanlight",r,-.202,-.103,36)
    for u,d,b in ((.972,-.093,.023),(1.024,-.041,.053),(1.114,.031,.056),(1.226,.091,.087),
                  (1.301,.053,.026)):
        ring(s,"sash" if d<0 else "white",r*u,d,b,42,8)
    ring(s,"sash",r*.381,-.079,.026,26,6)
    for a in circle(0,tau,10)[:-1]:
        rod(s,"sash",radial(a,r*.378,-.074),radial(a,r,-.074),.018,6)
    stand(s,n)
    for j in range(4):
        p=[(r*cos(a),r*sin(a)) for a in circle(0,pi/2,12)]
        n=len(s["v"])
        panel(s,"georgia",p+[(r,r)],-.214,.029)
        spin_at(s,n,j*pi/2)
        stand(s,n)
    # Centre on the attic course.
    s["v"]=[(x,y,z+r) for x,y,z in s["v"]]

def shutters(s,w,h,j):
    k=PANES[j%len(PANES)]
    quad(s,k,0,h/2,-.194,w-.019,h-.016,.036)
    if j%13 in (0,3,5,8,11):
        count=(13,6,15,17,18,3,2,2,27,3,3,19,3)[j%13]
        for u in range(count):
            if h-.06-u*.083<.236:break
            quad(s,"blind",0,h-.062-u*.083,-.173,w-.117,.074,.019)
    if j%11==0:
        for d in (-1,1):
            quad(s,"venetian",d*(w/2-.115),h*.477,-.175,.188,h*.894,.027)

def anta(s,h):
    # Shallow engaged pilasters preserve the lateral reveals. The flutes
    # return to the flat arris before the necking and at the base.
    for t,z,w,d,k in ((0,.228,1.304,.476,"stone"),(.211,.127,1.24,.392,"white"),
               (.338,.049,1.145,.355,"fillet"),(.377,.107,1.116,.322,"georgia"),
               (.477,.058,1.131,.301,"white"),(.531,.109,1.054,.273,"georgia"),
               (.633,.093,1.017,.244,"fillet"),(h-1.037,.079,1.005,.281,"white"),
               (h-.973,.836,1.003,.232,"acanthus"),(h-.19,.086,1.218,.371,"white"),
               (h-.114,.084,1.291,.402,"georgia"),(h-.036,.042,1.397,.463,"white")):
        quad(s,k,0,t+z/2,(d-.052)*.5,w,z,d+.052)
    outline=[(-.468,.01),(.468,.01),(.468,-.213)]
    for i in range(5):
        x=.34-i*.17
        for t in circle(0,pi,9):
            outline.append((x+.067*cos(t),-.212+.042*sin(t)))
    panel(s,"column",outline+[(-.468,-.213)],.703,h-1.03)
    for j in range(7):
        n=len(s["v"])
        x,r,b=(j-3)*.147,.212,.402
        z=h-.916
        if j%2:
            z+=.107
            b=.504
        drop_leaf(s,"acanthus",-pi/2,r,z,b,.103,.164)
        spin_at(s,n,0,x,0,0)
    for d in (-1,1):
        spiral(s,"acanthus",d*.498,h-.237,.314,.121,d,.023)
        vpath(s,"acanthus",[(d*.181,h-.564),(d*.348,h-.329),(d*.391,h-.237)],.273,.043)
        spiral(s,"acanthus",d*.168,h-.336,.289,.079,-d,.019)
    petal(s,"fillet",0,.412,h-.119,.101,6,True)

def one_bay(s,pitch,depth=.873,ratio=.547):
    # Pier halves, stepped rustication and full soffits. X=0 at key.
    t=pitch/2
    r=min(pitch*ratio/2,1.248)
    z=4.86-r
    y=depth*.5
    for d in (-1,1):
        x=d*(t+r)*.5
        for j in range(7):
            u=z*j/7
            rustication(s,x,-y,u-.013,t-r-.001,z/7-.007,depth+.019)
            quad(s,"rock",x,u+z/14,-y+.012,t-r-.035,z/7+.031,depth-.113)
        for a,h,w,c in ((-.036,.224,.221,.1),(.18,.37,.107,.081),(.527,.163,.169,.123),
                          (z-.208,.119,.031,.054),(z-.096,.133,.157,.113)):
            quad(s,"georgia",x-d*w*.5,a+h/2,-y+c*.5,t-r+w-.002,h,depth+c)
    # Projective arch stones follow radial lines to a horizontal bed.
    for j in range(11):
        p,q=j*pi/11,(j+1)*pi/11
        q-=.0033
        p+=.0033
        cap=[]
        for a in (p,q):
            f=min(t/max(abs(cos(a)),.001),(r+.494)/max(abs(sin(a)),.001))
            cap.append((f*cos(a),z+f*sin(a)))
        for a in (atan2(r+.494,t),pi-atan2(r+.494,t)):
            if p<a<q:
                cap.insert(1,(t*(1 if a<pi/2 else -1),4.86+.494))
        pts=[(r*cos(a),z+r*sin(a)) for a in circle(q,p,3)]
        facade(s,"rock" if j in (1,4,8) else "georgia",pts+cap,-depth,.027 if j!=5 else .088)
    for lo,h,y,k in ((5.32,.101,.04,"fillet"),(5.414,.324,.017,"stone"),(5.732,.138,.184,"fillet"),
                     (5.831,.574,.07,"white"),(6.387,.095,.122,"fillet"),(6.467,.157,.215,"georgia"),
                     (6.611,.088,.267,"white"),(6.685,SEAT-6.685,.166,"stone")):
        quad(s,k,0,lo+h/2,(y-depth)/2,pitch-.003,h,depth+y)
    for i in range(3):
        quad(s,"fillet",(i-1)*pitch*.295,5.563,.036,pitch*.261,.211,.052)

def arch_axes():
    return [
        ("south",X,0,-WINGCOL-.647,JURY,0),
        ("circumference",0,WEND+.59,0,ENDCOL,pi/2),
        ("service",X,0,WINGCOL+.639,RANK,pi),
        ("west-court",BRIDGE,0,-11.804,ARCADE,0),
        ("east-court",BRIDGE,0,21.916,ARCADE,pi),
        ("east-porch",0,0,EPORCH+.627,EASTERN,pi)]

def soffit(s,trim,x,y,z,w,b):
    for d in (-1,1):
        for f,t,a,k in ((.079,.133,.086,"rock"),(.175,.089,.156,"fillet"),(.296,.043,.065,"white")):
            quad(s,k,x+d*(w/2-f),z-a/2,y,t,a,b-.026)
            quad(s,k,x,z-a/2+.002,y+d*(b/2-f),w-.054,a+.001,t)
    n=len(trim["v"])
    petal(trim,"egg",0,.012,0,.321,8,True)
    trim["v"][n:]=[(x+a,b-y,z+c) for a,c,b in trim["v"][n:]]

def drapery(s,k,rows,count=8):
    # Sectioned folds with one seam indicated along the falling side.
    folded_robe(s,k,curve(rows,2),count,-1.02,36)

def carved_limb(s,k,a,b,c,r,w,low=False):
    def along(p,q,t):
        return [i+(j-i)*t for i,j in zip(p,q)]
    pts=[a,along(a,b,.282),along(a,b,.71),b,along(b,c,.279),along(b,c,.64),c]
    tube(s,k,pts,[r*.829,r,r*.776,r*.69,r*.787,r*.622,w],9 if low else 13)
    oval(s,k,b,(r*.772,r*.769,r*.731),8,5)
    oval(s,k,c,(1.27*w,1.23*w,1.63*w),7,5)

def model_head(s,k,x,y,z,r=.124,a=0,cap=0):
    start=len(s["v"])
    # Chin, cheeks, brow, nose and hair rendered in shallow relief.
    contours(s,k,[(-1,0,-.27,.23,.32),(-.69,0,-.149,.59,.613),(-.29,0,-.051,.683,.735),
              (.104,0,.008,.714,.803),(.521,0,.05,.691,.8),(.871,0,.076,.527,.556),
              (.973,0,.081,.183,.216)],13,2)
    contours(s,k,[(-.461,0,-.811,.081,.078),(-.314,0,-.841,.128,.121),(.014,0,-.726,.104,.105)],8,1)
    oval(s,k,(0,.222,.508),(.808,.804,.594),11,7)
    for d in (-1,1):
        oval(s,k,(d*.703,.054,-.235),(.11,.19,.208),6,3)
        vpath(s,k,[(d*.14,-.002),(d*.31,.041),(d*.524,-.058)],.743,.061,5)
        vpath(s,k,[(d*.136,-.103),(d*.24,-.147),(d*.483,-.099)],.695,.032,5)
        for j in range(4):
            v=.219+j*.352
            p=sin(v)*.707
            tube(s,k,[(d*p*.812,-.462,.818),(d*p,-.746*cos(v),.559),
                 (d*p*1.054,-.826*cos(v),.317-j*.144)],[.181,.213,.136],7)
    tube(s,k,[(-.231,-.754,-.542),(0,-.797,-.597),(.231,-.753,-.539)],.047,6)
    if cap==1:
        contours(s,k,[(.13,0,.08,.822,.9),(.46,0,.085,.91,.981),(.861,0,.087,.695,.809),
                        (1.071,0,.147,.482,.601)],14,2)
    elif cap==2:
        contours(s,k,[(.398,0,.063,.784,1.097),(.541,0,.1,.932,.891),(.918,0,.146,.546,.633),
                        (1.343,0,.173,.144,.189)],14,2)
        vpath(s,k,[(-.73,.495),(0,1.312),(.733,.495)],.493,.12,6)
    elif cap==3:
        oval(s,k,(0,.685,-.13),(.671,.622,.817),10,6)
        for d in (-1,1):
            for i in range(3):
                x0=d*(.576+.09*i)
                tube(s,k,[(x0,-.202,.353),(x0,.054,-.462),(x0*1.046,.207,-1.34),
                              (x0*.794,.317,-1.81)],[.183,.14,.131,.086],7)
    shrink(s,start,r,r,r)
    spin_at(s,start,a,x,y,z)

def carving(s,k,x,y,z,h,posture,arms,lean=.0,turn=0,hat=0,stance=.138,rich=False):
    # Sculpture module in a two metre local box. Sitting and kneeling
    # poses change the hip, foot placement and line of the torso.
    start=len(s["v"])
    seated=posture in ("seat","recline")
    dress=posture in ("dress","coat","recline")
    hip=.496 if seated else .612 if posture=="kneel" else 1.005
    r=.141
    for d in (-1,1):
        p=(d*.101,0,hip)
        if seated:
            side=1 if turn>=0 else -1
            b=(d*.096+side*(.261+.086*d),-.341,.538+.11*d)
            c=(b[0]+side*(.181+.131*d),-.346,.091)
        elif posture=="kneel" and d<0:
            b=(-.277,-.053,.111)
            c=(-.658,.06,.105)
        elif posture=="kneel":
            b=(.379,-.213,.472)
            c=(.328,-.071,.121)
        else:
            b=(d*(.124+.373*(stance-.12)),d*.149,.568)
            c=(d*stance,-d*.026,.094)
        if not dress or d<0 or seated:
            carved_limb(s,k,p,b,c,.119,.052)
        oval(s,k,(c[0],c[1]-.083,.057),(.081,.167,.062),11,6)
        if not dress:
            tube(s,k,[c,(c[0],c[1],.17),tuple(.46*u+.54*v for u,v in zip(b,c))],[.069,.083,.093],9)
    def center(t):return (lean*(t-.016),-.021-.048*abs(lean)*t,t+hip)
    levels=[]
    for q,w,d,f in ((-.187,.197,.156,.009),(-.011,.22,.154,.014),(.158,.169,.154,.021),
                  (.32,.22,.158,.018),(.478,.254,.173,.023),(.577,.241,.132,.016),(.654,.121,.094,.009)):
        u,v,t=center(q)
        levels.append((t,u,v,w,d,f,lean*.057))
    drapery(s,k,levels,9)
    if dress:
        if not seated:
            rows=[(.021,-.023,.041,.344,.214,.038,0),(.103,-.02,.019,.323,.201,.033,.052),
                  (.279,-.023,.018,.269,.154,.032,.079),(.518,-.004,-.013,.231,.18,.031,.078),
                  (.746,.044,-.008,.231,.154,.037,.106),(.972,0,-.013,.211,.176,.029,.025),
                  (1.195,lean*.176,-.014,.176,.158,.018,-.032)]
            drapery(s,k,rows,11)
            # Gather at the waist, over the knee and toward the ankle.
            for j in range(9):
                a=(j-4)*.236
                u=.273*sin(a)
                w=-cos(a)
                tube(s,k,curve([(u*1.209-.036,w*.216,.061),(u-.041,w*.17,.298+j*.013),
                       (u*.77-.018,w*.182,.611+j*.014),(u*.878+.03,w*.193,.816+j*.022),
                       (u*.638,w*.173,1.178)],3),.016,6)
            for j in range(2):
                tube(s,k,[(.184*cos(a)+lean*.171,.177*sin(a),1.143+.038*j-.043*cos(a))
                           for a in circle(0,tau,20)],.022,6)
        else:
            drapery(s,k,[(.107,side*.228,-.177,.33,.14,.031,.066),(.35,side*.29,-.22,.316,.209,.026,.097),
                        (.546,side*.182,-.178,.376,.285,.019,-.057),(.667,.016,-.019,.185,.162,.017,-.068)])
        for j in range(4):
            tube(s,k,curve([(-.169,-.103,hip+.176+j*.033),(.074,-.186,hip+.247+j*.038),
               (.142+lean*.393,-.184,hip+.421+j*.039),(.211+lean*.56,-.104,hip+.559+j*.037)],3),.024,6)
    if posture in ("coat","dress"):
        # Broad mantle behind the shoulders attaches at its lowest fold.
        drapery(s,k,[(.087,-.094,.089,.343,.211,.027,.047),(.346,-.123,.102,.281,.167,.038,-.096),
            (hip-.071,-.152,.167,.216,.161,.026,-.211),
            (hip+.395,lean*.409-.064,.128,.302,.181,.033,.103),
            (hip+.597,lean*.573,.098,.328,.131,.024,.04)],8)
    u,v,t=center(.657)
    rod(s,k,(u,v,hip+.57),(u+lean*.071,v,hip+.841),.088,11)
    if not rich:model_head(s,k,u+lean*.117,v-.044,hip+.832,.141,turn,hat)
    for d,(a,b,c,f) in zip((-1,1),arms):
        p=(lean*.535+d*.214,-.013,hip+.548)
        elbow=(a,-.106,hip+b)
        end=(c,-.288,hip+f)
        carved_limb(s,k,p,elbow,end,.093,.043)
        tube(s,k,[p,tuple(.79*i+.21*j for i,j in zip(p,elbow)),tuple(.586*i+.414*j for i,j in zip(p,elbow))],
                     [.098,.108,.11],10)
        if h>1.64:
            for i in range(4):
                v0=c+(i-1.489)*.022
                rod(s,k,(v0,-.318,hip+f-.007),(v0+.019*d,-.307,hip+f-.077),.014,6)
    if h>.785:
        for j in range(4):
            t=hip+.081*j
            v=-.141-.01*sin(j*3)
            tube(s,k,curve([(-.184,v+.031,t-.089),(-.071,v-.041,t-.013),
                             (.079,v-.039,t+.057),(.193+lean*.215,v+.017,t+.063)],3),.012,6)
    q=h/(hip+.986)
    shrink(s,start,q,q*.669,q,x,-y,z)
    return (x+(u+lean*.117)*q,-y-.06*q,z+(hip+.825)*q,q)

def pose(kind):
    return {
        "scales":[(-.329,.211,-.514,-.157),(.397,.405,.633,.702)],
        "arms":[(-.344,.332,-.57,.409),(.353,.341,.224,.173)],
        "sword":[(-.344,.308,-.531,.174),(.177,.422,-.419,.266)],
        "point":[(-.465,.277,-.738,.206),(.278,.385,.081,-.016)],
        "anchor":[(-.41,.517,-.523,.831),(.334,.267,.428,.171)],
        "teach":[(-.327,.267,-.154,.047),(.346,.196,.439,.582)],
        "gun":[(-.448,.343,-.186,.432),(.141,.277,-.107,.174)],
        "axe":[(-.431,.392,-.436,.561),(.219,.349,-.231,.337)],
        "reach":[(-.219,.149,.181,.208),(.451,.149,.602,.265)],
        "down":[(-.32,.163,-.332,-.156),(.283,.207,.337,-.128)],
        "rest":[(-.437,.223,-.452,-.11),(.378,.411,.162,.11)],
        "carry":[(-.399,.313,-.216,.137),(.382,.251,-.078,.004)],
        "youth":[(-.315,.315,-.53,.656),(.331,.293,.541,.511)]
        }[kind]

def gable_groups(which):
    if which==0:
        return [(-1.971,.022,2.299,"dress","scales",.099,.29,3),
                (-.046,.579,2.465,"coat","sword",.051,-.128,3),
                (1.997,.041,2.293,"dress","anchor",-.133,-.429,3)]
    if which==1:
        return [(-5.795,.008,.713,"seat","rest",.46,-.48,0),
                (-4.502,.024,.976,"seat","teach",-.317,.46,0),(-4.968,.004,.791,"stand","reach",.128,.821,0),
                (-3.936,0,1.116,"stand","rest",.056,.318,0),(-3.546,0,1.35,"stand","youth",-.057,.339,0),
                (-2.252,0,1.481,"seat","arms",-.119,-.443,0),(-1.494,.008,1.892,"stand","gun",-.16,.191,2),
                (-.014,.033,2.121,"coat","down",-.017,-.171,2),
                (1.411,.012,1.914,"stand","axe",.172,-.61,0),(2.222,.101,1.307,"stand","youth",-.22,.38,1),
                (3.547,.007,1.212,"stand","teach",-.16,-.318,2),(4.585,0,1.149,"seat","point",.104,-.67,0),
                (5.851,0,.711,"recline","carry",-.522,-.522,3),(5.424,.151,.341,"seat","arms",.115,-.291,0)]
    return [(-6.348,0,.62,"seat","point",-.313,-.727,0),(-5.433,.02,.866,"recline","carry",-.159,-.327,3),
            (-4.136,.017,1.12,"kneel","carry",.451,.612,1),(-3.629,.007,1.804,"coat","reach",.247,.716,1),
            (-2.872,.091,1.529,"seat","rest",-.201,-.219,0),(-2.437,.011,2.257,"stand","reach",.397,.694,0),
            (-1.673,.216,1.703,"recline","rest",-.029,.13,1),
            (-.037,.13,2.539,"coat","point",.031,-.054,3),(-.517,.08,1.118,"recline","anchor",.073,-.491,0),
            (1.624,.096,1.826,"stand","rest",.027,-.18,0),(2.232,.016,2.242,"stand","arms",-.104,-.47,0),
            (3.233,.011,1.801,"stand","rest",.214,.481,1),
            (4.108,0,1.113,"kneel","point",.254,-.207,3),(4.949,.021,.934,"seat","carry",.177,.428,0),
            (5.44,.004,.596,"seat","rest",.032,-.784,0),(5.86,.005,.671,"recline","rest",.282,-.181,0)]

def group_stone(s,i):
    # The taller foreground figures receive separately modelled faces.
    for j,(x,z,h,p,gesture,lean,yaw,hat) in enumerate(gable_groups(i)):
        k="relief" if j%4==0 else "fillet" if h>2 else "white"
        y=.701 if h>1.61 else .542 if h>1 else .483
        if i==2 and j in (4,6,9):y=.301
        if i==2 and j==8:y=.868
        carving(s,k,x,y,z+.134,h,p,pose(gesture),lean,yaw,hat,.232 if p=="stand" else .131,h>2)
        # Backfill carved in receding bands between figure and tympanum.
        oval(s,"under",(x,-.27,z+.134+h*.427),(.067*h,.233,.201*h),10,6)
    for t in range(-7,8):
        if i==0 and abs(t)>2:continue
        quad(s,"rock",t*.963,.117,.488,.966,.131,.817)

def eagle(s,k,x,y,z,q):
    n=len(s["v"])
    contours(s,k,[(0,.054,0,.13,.091),(.236,.022,.041,.195,.126),(.553,.06,.029,.185,.174),
         (.759,.054,0,.092,.099),(.867,-.011,0,.085,.091)],14,2)
    for d in (-1,1):
        for j in range(8):
            u=d*(.095+.133*j/7)
            end=d*(.11+.251*j/7)
            spear_leaf(s,k,(u,-.028,.643-j*.011),(end,-.122,.017+.223*j/7),.053,8,.61)
            spear_leaf(s,k,(u,-.072,.663-j*.009),(end*.977,-.157,.3+j*.004),.049,8,.54)
        rod(s,k,(d*.082,0,.328),(d*.109,-.128,.039),.049,7)
        for j in range(3):
            rod(s,k,(d*.107,-.128,.043),(d*.101+(j-1)*.043,-.267,.016),.016,6)
    oval(s,k,(-.037,-.037,.86),(.133,.107,.122),16,8)
    oval(s,"bracket",(-.091,-.141,.883),(.018,.007,.019),7,4)
    tube(s,k,[(-.096,-.094,.841),(-.213,-.11,.823),(-.221,-.109,.747)],[.067,.043,.012],9)
    shrink(s,n,q,q,q,x,-y,z)

def ship_anchor(s,k,x,y,z,w,d):
    n=len(s["v"])
    vpath(s,k,[(-.05,.041),(-.038,.587),(0,.937)],0,.047,8)
    vpath(s,k,[(-.317,.655),(.256,.697)],.011,.051,7)
    p=arch_top(0,.431,.418,16)
    vpath(s,k,[(u,.81-v) for u,v in p],.035,.067,8)
    for t in (-1,1):
        facade(s,k,[(t*u,v) for u,v in ((.238,.205),(.479,.381),(.471,.116))],-.054,.124)
    vpath(s,k,[(.096*sin(a),.92+.096*cos(a)) for a in circle(0,tau,15)],0,.027,7)
    shrink(s,n,w,w,w)
    s["v"][n:]=[(x+u*cos(d)-v*sin(d),b-y,z+u*sin(d)+v*cos(d)) for u,b,v in s["v"][n:]]

def harvest(s,k,x,y,z,h):
    for j in range(9):
        a=(j-4)*.081
        p=(x+h*a,-y-.021*sin(j),z+h*(1-.154*abs(sin(10*a))))
        b=(x+a*h*.536,-y-.092,z+h*.529)
        tube(s,k,[(x+a*h*.349,-y,z),b,p],.013*h,6)
        spear_leaf(s,k,b,p,.05*h,6)
        spear_leaf(s,k,b,(p[0]+.114*h*(1 if j%2 else -1),p[1],z+.692*h),.041*h,6)

def tiers(s,x,y,z,w,h,k,b,t):
    for d in (-1,1):
        quad(s,k,x+d*(w-b)/2,z,y,b,h,t)
        quad(s,k,x,z+d*(h-b)/2,y,w-2*b,b,t)

def silhouettes(s,x,y,z,w,h,j,base="glass-bronze",lights="laurel"):
    # Small reliefs. Alternating horizons and character groupings are
    # generalized studies, not reproductions of the historical panels.
    vpath(s,base,[(x+w*(i*.2-.5),z+h*(.18+.15*sin(6*i+.63*j))) for i in range(6)],y,.026,6)
    for i in range(4+(j%2)):
        t=x+(i-1.55-(j%2)*.5)*.158*w
        v=z-.319*h
        u=w*.061
        q=h*(.317+.325*abs(cos(i*4.114+j)))
        ey=y+.029-.022*(i%2)
        k=base if i%2 else lights
        oval(s,k,(t,-ey,v+q*.93),(u,.04,u*1.32),8,5)
        a=sin(j+i)*u*.726
        tube(s,k,[(t-a,-ey,v+q*.771),(t,-ey-.01,v+q*.43),(t+a,-ey,v+.116*q)],
             [u*1.22,u*.869,u*1.67],8)
        for d in (-1,1):
            vpath(s,k,[(t+d*u,v+q*.68),(t+d*u*2,v+q*(.396+.411*sin(i+d*j)))],ey,.018,5)
    vpath(s,lights,[(x-.398*w,z-.338*h),(x-.038*w,z-.311*h),
                     (x+.421*w,z-.378*h)],y+.079,.022,6)

def outer_door(s,w,h,style):
    arch=style in (0,2)
    r=w*.5
    a=h-r if arch else h
    frame="bronze" if style!=1 else "oiled"
    if arch:
        arch_panel(s,"oiled",0,-.164,0,r,a,.117)
        arch_trim(s,"white",0,.162,0,r,a,.353)
        vault(s,"laurel",0,-.081,a,r-.192,.159,.113)
        vault(s,"glass-bronze",0,-.013,a,r-.226,.052,.153)
        silhouettes(s,0,-.104,a+.433,w*.551,.74,11)
        for j in range(13):
            ph=pi*(j+.5)/13
            oval(s,"glass-bronze",((r-.104)*cos(ph),.069,a+(r-.104)*sin(ph)),(.044,.032,.046),8,5)
        for d in (-1,1):
            facade(s,"georgia",[(d*r,h)]+[(d*u,v) for u,v in arch_top(0,a,r,24)[:13]],-.191,.007)
        quad(s,"laurel",0,a-.012,-.041,w,.12,.23)
    else:
        quad(s,"oiled",0,h*.5,-.212,w,h,.128)
        window_case(s,w,h,"pediment")
    for d in (-1,1):
        quad(s,frame,d*(r-.082),a/2,-.057,.164,a,.181)
        quad(s,"glass-bronze",d*(r-.117),a/2,.053,.05,a,.058)
        quad(s,"bronze",d*.041,a/2,-.033,.082,a,.211)
        for i in range(4):
            t=r*.5*d
            q=(i+.5)*(a-.136)*.25
            xh=(a-.136)/4-.106
            width=r-.223
            quad(s,"bronze",t,q,-.086,r-.096,a/4-.013,.087)
            quad(s,"oiled",t,q,-.037,width,xh,.038)
            for u,b,k in ((0,.078,"glass-bronze"),(.097,.022,"laurel"),(.157,.017,"bronze")):
                tiers(s,t,-.002+u*.188,q,width-u,xh-u,k,b,.103)
            if style in (0,1,2):
                silhouettes(s,t,-.039,q,width-.168,xh-.046,i+d*7+style*16)
            else:
                quad(s,"glass",t,q,.004,width-.197,xh-.207,.09)
            for sign in (-1,1):
                for z in (-1,1):
                    oval(s,"laurel",(t+sign*(width*.5-.104),-.082,q+z*(xh*.5-.101)),(.035,.023,.035),7,4)
            petal(s,"laurel",d*r*.084,.13,a*.25*i+.351,.064,5)
        vpath(s,"laurel",[(d*.167,1.05),(d*.159,1.113),(d*.159,1.517),(d*.167,1.601)],.179,.024)
        for z in (1.05,1.601):
            rod(s,"bronze",(d*.167,.031,z),(d*.167,-.179,z),.039,8)
            oval(s,"gold",(d*.161,-.21,z),(.04,.036,.042),9,6)
    quad(s,"rock",0,.016,.166,w+.27,.123,.825,.019)

def tympanum_frame(s,w,h):
    quad(s,"bracket",0,h/2,-.089,w,h,.129)
    quad(s,"soffit",0,h*.478,-.012,w-.217,h*.829,.067)
    for a in range(3):
        tiers(s,0,.099+.064*a,h*.5,w+.47-a*.239,h+.422-a*.218,"white",.132-a*.022,.291-a*.043)
    silhouettes(s,0,.046,h*.482,w-.029,h*.71,3,"white","georgia")

def coin(s,k,x,y,z,r,t=.034,w=.012,m=20):
    n=len(s["v"])
    drum(s,k,r,y-t,y,m)
    if w:ring(s,"glass-bronze",r*.993,y,w,m,6)
    stand(s,n)
    spin_at(s,n,0,x,0,z)

def cameo(s,k,x,y,z,q,a=0,skirt=False):
    # Modelled for an area as small as 70 x 180 mm. Retain eye line,
    # head, knee, movement of the skirt and contrasting left and right arms.
    n=len(s["v"])
    u=.056*cos(a)
    b=.068*sin(a*1.31)
    for d in (-1,1):
        p=d*.081+b
        j=(p,-.021,.494)
        m=(d*.094+d*.011*cos(a)-b,-.033*d,.271)
        t=(d*.093+u*.884,0,.055)
        tube(s,k,[j,m,t],[.058,.042,.029],6)
        oval(s,k,(t[0],-.038,.04),(.04,.074,.041),6,3)
        p=(u+d*.098,0,.777)
        m=(u*1.1+d*.181,-.052,.547+.14*sin(a+d*3.3))
        t=(d*(.084+.124*cos(a+d)),-.137,.62+.201*cos(a*4.444+d))
        tube(s,k,[p,m,t],[.051,.036,.029],6)
        oval(s,k,t,(.035,.032,.042),5,3)
    v=.165 if skirt else .107
    levels=[(.106 if skirt else .387,b*.61,-.004,v,.118 if skirt else .059),
               (.555,b,0,.099,.073),(.746,u,0,.128,.097),(.816,u,0,.104,.071),(.846,u,0,.048,.046)]
    contours(s,k,levels,8,1)
    tube(s,k,[(u+.114,-.044,.762),(.01,-.108,.656),(b-.09,-.066,.472)],.027,6)
    vpath(s,k,[(u+.058,.925),(u+.029,.891),(u-.072,.85)],.082,.016,5)
    oval(s,k,(u,-.013,.907),(.073,.079,.098),8,4)
    oval(s,"glass-bronze",(u,-.01,.96),(.076,.089,.061),8,4)
    vpath(s,k,[(u+.01,.948),(u-.016,.899),(u+.011,.866)],.101,.018,5)
    if skirt:vpath(s,k,[(u+.097,.799),(b-.081,.492),(b+.019,.123)],.109,.027,5)
    shrink(s,n,q,.47*q,q,x,-y,z)

def medallion(s,x,y,z,r,seed):
    coin(s,"oiled",x,y,z,r,.054,.021,36)
    coin(s,"bronze",x,y+.012,z,r*.872,.03,.007,32)
    for j in range(3):
        u=(j-1)*r*.421
        q=r*(1.33-.213*(j%2))
        cameo(s,"glass-bronze",x+u,y+.034,z-q*.477,q,(seed+j)*2.483,j!=1)
    for d in (-1,1):
        for j in range(5):
            a=d*(.706+.143*j)
            oval(s,"glass-bronze",(x+r*.927*sin(a),-y-.018,z+r*.932*cos(a)),(.014,.013,.019),6,4)

def parable(s,x,y,z,w,h,seed):
    # Layered relief, background landscape, figures and attributes.
    quad(s,"oiled",x,z,y-.011,w,h,.039)
    for j,k in enumerate(("bronze","glass-bronze","bronze")):
        tiers(s,x,y+.032+j*.005,z,w-j*.044,h-j*.044,k,.021,.054)
    for j in range(-2,3):
        u=x+j*w*.125
        v=z+h*(.038+.043*cos(j+seed))
        if seed%4==2:
            quad(s,"bronze",u,v,y+.018,w*.117,.539*h,.022)
            vpath(s,"glass-bronze",arch_top(u,v+h*.106,w*.041,7),y+.031,.005,5)
        elif seed%4==1:
            vpath(s,"bronze",[(u,z-h*.16),(u+.021,v),(u-.026,v+.211*h)],y+.012,.012,5)
            for t in range(4):
                oval(s,"bronze",(u+.028*(t-1.5),-y-.024,v+h*(.163+.123*cos(t*7.462))),
                        (.045,.029,.044),6,3)
        else:
            vpath(s,"bronze",[(u-.062,v),(u,v+h*.117),(u+.061,v+.051*h)],y+.019,.011,5)
    n=6+seed%3
    for j in range(n):
        u=x+(j-(n-1)*.5)*w*.738/(n-1)
        t=h*(.336+.291*cos(seed+4.12*j)**2)
        b=z-h*(.257+.063*sin(j*3.599+seed))
        cameo(s,"glass-bronze" if j%2 else "bronze",u,y+.057-.017*(j%2),b,t,seed*.47+j*2.173,(j+seed)%5==0)
    vpath(s,"laurel",[(x-w*.364,z-h*.354),(x-.014,z-h*.328),(x+w*.368,z-h*.381)],y+.045,.008,6)

def block_d(s,k,x,a,b,z,t,w,bevel=0):
    quad(s,k,x,(t+z)/2,(a+b)/2,w,t-z,b-a,bevel)

def flight(s,x,a,b,z,t,n,w,g,low=None,stripe=False,base="run"):
    # Caps project 26 mm at each tread. Split at broken joints,
    # independently model the returns at the foot of each stair.
    pad=(z-t)/n
    lo=t-.085 if low is None else low
    length=(b-a)/n
    for i in range(n):
        u=a+length*i
        h=z-i*pad
        f=w+(g-w)*(i+.5)/n
        j=max(2,round(f/3.118))
        block_d(s,base,x,u-.001,u+length+.001,lo,h-.054,f)
        # Thin stone nosing visible in grazing light.
        edge=[-f/2]+[f*((k+.33*(i%2))/j-.5) for k in range(1,j)]+[f/2]
        for k,(p,q) in enumerate(zip(edge,edge[1:])):
            m=(("flag","sill","stone","tile","flag","deck") if not stripe else
               ("greystone","worn","granite","greystone","worn","shade"))[(i*23+k*29)%6]
            block_d(s,m,x+(p+q)/2,u+.014,u+length+.026,h-.059,h,q-p-.006,.008)
        if g>w+.001:
            for d in (-1,1):
                r=x+f*d/2
                block_d(s,"stone",r,u+.021,u+length+.022,h-.101,h-.006,.068)
    return pad

def chain_rail(s,x,w,d,z,n):
    for j in range(n+1):
        u=x+w*(j/n-.5)
        turn(s,"bronze",[(.089,0),(.087,.127),(.046,.166),(.034,1.007),(.073,1.044),(.071,1.128),
                        (.043,1.173)],13,(u,-d,z))
        oval(s,"glass-bronze",(u,-d,z+1.184),(.063,.063,.066),11,6)
        if j<n:
            wire0=[(u+w*t/n,-d,z+1.082-.238*sin(pi*t)) for t in circle(0,1,19)]
            tube(s,"guard",wire0,.013,5)
            for t in range(4,19,4):
                p=wire0[t]
                oval(s,"bronze",p,(.017,.021,.027),6,4)

def panels(s,x,d,z,w,h,t):
    for a,b,k in ((.036,.099,"fillet"),(.217,.063,"white"),(.293,.041,"fillet")):
        tiers(s,x,d+.013+a*.716,z,w-a*2,h-a*2,k,b,t*.196)
    quad(s,"jamb",x,z,d+.027,w-.202,h-.204,t*.035)
    quad(s,"rock",x,z,d+.136,w-.392,h-.401,t*.091)
    quad(s,"fillet",x,z,d+.209,w-.634,h-.613,t*.048)

def iron_balustrade(s,w,d,z,rich=False):
    for h,b,t in ((.061,.044,.043),(.776,.023,.057),(.893,.037,.039),(.948,.044,.063)):
        quad(s,"guard",0,z+h,d,w,b,t)
    j=max(2,round(w/.218))
    for i in range(j+1):
        x=(i/j-.5)*w
        b=.041 if i in (0,j) or i%8==0 else .026
        quad(s,"guard",x,z+.497,d,b,.936,b)
        if i in (0,j) or i%8==0 or rich:
            turn(s,"guard",[(.038,.846),(.057,.888),(.031,.934),(.031,1.02),(.056,1.038),(.006,1.171)],
                 7,(x,-d,z))
        else:
            quad(s,"guard",x,z+1.003,d,.027,.126,.027)
        if rich:
            for f in (-1,1):
                vpath(s,"guard",[(x,z+.415),(x+f*.081,z+.532),(x+f*.079,z+.683),
                      (x+f*.046,z+.711),(x+f*.029,z+.628)],d,.016,5)
                vpath(s,"guard",[(x,z+.44),(x+f*.108,z+.274),(x,z+.084)],d,.014,5)

def rail_rect(s,x,left,right,top,w,rich=False):
    n=len(s["v"])
    iron_balustrade(s,w,right,top,rich)
    spin_at(s,n,0,x)
    for d in (-1,1):
        n=len(s["v"])
        iron_balustrade(s,right-left,0,top,False)
        spin_at(s,n,d*pi/2,x+d*w/2,-(left+right)*.5)

def stair_stations(wing):
    # Depth/level breakpoints read off each stepped plinth. Only the
    # outside envelope is fixed by the 350 foot dimension.
    if wing:
        a=WINGOUT+.853
        return a,a+6.16,a+7.342,a+13.435,a+15.07,EASTFOOT,FIRST-2.418,E+2.322,7.604,11.774
    a=ECOL+.853
    return a,a+5.698,a+6.429,a+11.819,a+12.793,52.993,FIRST-2.827,E+1.371,7.316,11.972

def approach(s,wing):
    a,b,c,d,e,f,h,u,r,w=stair_stations(wing)
    # Three independent runs separated by a narrow landing.
    block_d(s,"block",0,a-3.811,a+.037,E-.083,FIRST-.041,r*2+.11)
    flight(s,0,a,b,FIRST,h,16,2*r,2*r,E-.187)
    block_d(s,"tile",0,b,c,E-.091,h,2*r)
    flight(s,0,c,d,h,u,15,2*r,2*r,E-.207)
    block_d(s,"flag",0,d,e,E-.104,u,2*r)
    if wing:
        flight(s,0,e,f-2.311,u,E+.731,11,2*r,2*w,E-.159)
        block_d(s,"sill",0,f-2.311,f-1.991,E-.109,E+.731,2*w)
        flight(s,0,f-1.991,f,E+.731,E,5,2*w,2*w+4.291,E-.096)
    else:flight(s,0,e,f,u,E,8,2*r,2*w-2.173,E-.108)
    for v in (-1,1):
        x=(r+w)*.5*v
        # The first outer piers extend back under the extra rank of
        # columns. Narrower lower wings carry free-standing standards.
        length=b-a+3.667
        block_d(s,"block",x,a-3.664,b-.056,E-.112,FIRST+.241,w-r-.061)
        block_d(s,"block",x-v*.215,b+.059,e-.057,E-.089,h+.037,w-r-.522)
        for j in range(11):
            top=FIRST+.034
            low=E+j*(top-E)/11
            block_d(s,"rock" if j%4==1 else "georgia",x,a-3.696,b,low,low+(top-E)/11-.016,w-r)
        for j in range(6):
            low=E+j*(h-E)*.166667
            block_d(s,"rock" if j%3 else "georgia",x-v*.211,b,e,low,low+(h-E)/6-.012,w-r-.419)
        for p,q,z,xi,width in ((a-3.754,b,FIRST,x,w-r),(b,e,h,x-v*.209,w-r-.414)):
            for diff,z1,height,key in ((.159,-.521,.153,"white"),(.228,-.166,.29,"georgia"),
                         (.345,.094,.13,"white"),(.426,.214,.139,"georgia"),(.516,.349,.083,"fillet")):
                block_d(s,key,xi,p-diff*.414,q+diff*.5,z+z1,z+z1+height,width+diff)
            for u1 in range(13):
                coin(s,"white",xi+(u1-6)*width/13,q+.165,z-.265,.087,.049,0,11)
        if not wing:panels(s,x-v*.207,e,h-1.681,w-r-1.138,h-E-.753,1.14)

def victorian(s,globe=True):
    k="graphite"
    turn(s,k,[(0,-.116),(.086,-.11),(.089,-.063),(.064,-.038),(.096,.031),(.141,.073),(.138,.099),
            (.186,.119),(.19,.149),(.152,.174),(.09,.172)],19)
    if globe:
        oval(s,"opal",(0,0,.361),(.24,.24,.233),18,10)
        for i in range(4):
            a=pi*i/2
            tube(s,k,[radial(a,.251*sin(t),.361-.253*cos(t)) for t in circle(.404,pi-.269,16)],.015,6)
        ring(s,k,.243,.364,.018,23)
        ring(s,k,.227,.434,.011,23,5)
        z=.578
    else:
        turn(s,"opal",[(.148,.156),(.236,.652),(.247,.695)],8,smooth=False)
        for i in range(8):
            a=tau*i/8
            rod(s,k,radial(a,.167,.134),radial(a,.258,.691),.018,6)
        turn(s,k,[(.189,.641),(.259,.669),(.287,.671),(.283,.717),(.251,.733),
                 (.191,.772),(.083,.829),(.078,.867)],8,smooth=False)
        z=.825
    turn(s,k,[(.102,z-.012),(.119,z+.018),(.062,z+.043),(.04,z+.111),(.012,z+.166)],16)

def street_lamp(s,branches=0):
    k="graphite"
    for a,b,t in ((.413,.042,.083),(.344,.197,.246),(.281,.381,.137)):
        box(s,k,(0,0,b),(a,a,t),bevel=.017)
    turn(s,k,[(.175,.404),(.174,.476),(.143,.534),(.147,.571),(.124,.628),(.073,.741),
          (.082,.794),(.087,.851),(.071,1.12),(.057,1.974),(.077,2.064),(.101,2.162),
          (.081,2.241),(.138,2.377),(.139,2.426),(.088,2.467),(.061,2.604),(.098,2.648),
          (.094,2.702),(.044,2.753),(.061,2.894)],16)
    for i in range(8):
        a=tau*i/8
        tube(s,k,[radial(a,b,z) for b,z in ((.078,.916),(.073,1.123),(.056,1.843),(.069,2.064))],.012,5)
        if branches:
            spear_leaf(s,k,radial(a,.067,2.111),radial(a,.169,2.424),.046,6)
    n=len(s["v"])
    victorian(s,False)
    spin_at(s,n,0,0,0,2.874)
    for i in range(branches):
        n=len(s["v"])
        vpath(s,k,[(.068,2.22),(.176,2.286),(.224,2.413),(.351,2.421),(.533,2.583)],0,.039,7)
        spiral(s,k,.246,2.529,.012,.132,1,.022)
        spiral(s,k,.446,2.324,.009,.086,-1,.016)
        vpath(s,k,[(.073,2.652),(.212,2.604),(.356,2.526),(.46,2.498),(.533,2.53)],0,.022,6)
        p=len(s["v"])
        victorian(s)
        spin_at(s,p,0,.552,0,2.561)
        spin_at(s,n,tau*i/branches)

def pendant(s):
    k="graphite"
    n=len(s["v"])
    victorian(s,False)
    shrink(s,n,2.066,2.066,2.283,0,0,-4.612)
    for q in (-1,1):
        path=[(q*(.217+1.346*j),0,-2.839+.386*j+.768*j*j) for j in circle(0,1,25)]
        tube(s,k,path,.022,7)
        rod(s,k,path[-1],(q*1.563,0,.026),.019,6)
        oval(s,k,path[-1],(.044,.041,.061),7,5)
        ring(s,k,.061,-2.714,.016,13,6,(q*.25,0,0))
    turn(s,k,[(.038,-2.638),(.074,-2.592),(.057,-2.471),(.036,-2.437),(.029,-.213),
               (.07,-.183),(.168,-.109),(.232,-.092),(.247,.011)],14)

def halyard(s,h,flag=True):
    turn(s,"iron-cream",[(.41,0),(.428,.117),(.278,.436),(.249,.71),(.22,.767),(.174,.946),
             (.167,1.26),(.137,1.937),(.109,h*.501),(.081,h-.071),(.126,h-.037),(.106,h+.055)],16)
    for z in (.879,1.293,3.95,h-.052):
        ring(s,"iron-grey",.19 if z<3 else .124,z,.016,17,6)
    oval(s,"laurel",(0,0,h+.177),(.121,.121,.129),11,6)
    for a in (.0,pi):
        rod(s,"cord",radial(a,.231,1.443),radial(a,.121,h-.038),.014,6)
    for j in range(3):
        a=tau*j/3+.638
        rod(s,"iron-grey",radial(a,.09,2.317),radial(a,1.052,0),.057,7)
    if not flag:return
    def wave(u,v,f=0):
        a=.213*sin(13*u+3.93*v)+.066*cos(19*u-7.29*v)
        return (-.146-u*(2.347-.447*v+.102*a),u*(1.551+.181*v)+a*sqrt(u)+f,
                 h-.887-v*1.775-u*1.179+.19*sin(u*6.213+v*.579)*u)
    for j in range(26):
        for i in range(40):
            k="union" if j<14 and i<16 else "red" if j//2%2==0 else "pennant"
            for d in (-1,1):
                solid(s,k,[wave((i+t)/40,(j+r)/26,d*.005)
                   for t,r in ((0,0),(1,0),(1,1),(0,1))[::d]],True)
    for j in range(9):
        for i in range(6-j%2):
            u=(i+.539+.5*(j%2))*.065
            v=.033+j*.058
            for d in (-1,1):
                centre=wave(u,v,d*.016)
                p=[wave(u+r*sin(a),v-.016*(r/.012)*cos(a),d*.016)
                        for a,r in [(t*pi/5,.012 if not t%2 else .005) for t in range(10)]]
                for m in range(10):
                    solid(s,"embroidered",[centre,p[m],p[(m+1)%10]][::d])
    for j in (0,1):
        tube(s,"pennant",[wave(i/33,j) for i in range(34)],.011,6)
    rod(s,"pennant",wave(0,0),wave(0,1),.024,7)
    for v in (.018,.99):
        rod(s,"bronze",wave(0,v),(0,0,wave(0,v)[2]),.016,6)

def western_risers():
    h=(LAND+E)/2
    b=(FRONT+LAND)*.5
    return [(ESPLANADE-.061,80.027,E,h,25),(80.692,MID-.661,h,LAND,25),
          (MID+.626,96.777,LAND,b,15),(97.658,MALL,b,FRONT,15)]

def grade(d):
    for (a,b),(u,v) in zip([(APRON,8.14),(ESPLANADE,4.29),(MID,2.066),(LOWER,FRONT)],
                 [(ESPLANADE,4.29),(MID,2.066),(LOWER,FRONT),(114.52,.203)]):
        if d<=u:return b+(v-b)*(d-a)/(u-a)
    return .203

def stair_wall(s,x,width,a,b,h,t):
    n=len(s["v"])
    facade(s,"block",[(-a,0),(-b,0),(-b,t+.096),(-a,h+.096)],x-width/2,x+width/2)
    for d,u,k in ((.101,.183,"rock"),(.277,.099,"white"),(.352,.133,"georgia"),
                  (.461,.106,"fillet")):
        f=(u+.19)*.471
        facade(s,k,[(-a,h+d),(-b,t+d),(-b,t+d+u),(-a,h+d+u)],
                 x-width/2-f,x+width/2+f)
    spin_at(s,n,pi/2)
    nr=round((b-a)/1.448)
    for j in range(1,nr):
        v=j/nr
        y=a+(b-a)*v
        z=h+(t-h)*v
        quad(s,"sill",x,z+.568,y,width+.298,.009,.018)

def stair_post(s,x,d,z,w,high=False):
    for h,t,b,k in ((-.41,.35,1.17,"white"),(-.085,.21,1.293,"georgia"),(.113,.109,1.146,"white"),
          (.21,.845,1,"stone"),(1.034,.143,1.109,"fillet"),(1.169,.061,1.158,"white"),
          (1.221,.344,1.271,"georgia"),(1.55,.08,1.336,"fillet")):
        quad(s,k,x,z+h+t*.5,d,w*b,t,w*b,.021)
    if high:
        quad(s,"stone",x,z+1.717,d,w*1.1,.245,w*1.1)
        quad(s,"white",x,z+1.918,d,w*1.17,.158,w*1.17)

def cap_rail(s,x,a,b,z,t,n):
    def height(f):return z+(t-z)*f
    count=max(2,round((b-a)/1.218))
    for j in range(count+1):
        f=j/count
        y=a+f*(b-a)
        q=height(f)
        rod(s,"guard",(x,-y,max(.002,q-.113)),(x,-y,q+1.116),.037,8)
        if j in (0,count):
            turn(s,"bronze",[(.071,.004),(.093,.027),(.091,.099),(.065,.177),(.059,.19),
                      (.041,.267),(.042,.897),(.067,.923),(.063,.956),(.05,1.145)],11,(x,-y,q))
        if n>0:quad(s,"guard",x,q+.191,y,.079,.067,.078)
    for k,h,r in (("guard",1.098,.047),("guard",.811,.024),("guard",.247,.029)):
        rod(s,k,(x,-a,z+h),(x,-b,t+h),r,8)
    if n<=0:
        count=round((b-a)/.186)
        for j in range(count):
            u=(j+.5)/count
            quad(s,"guard",x,height(u)+.524,a+u*(b-a),.024,.638,.024)

def urn(s,k="moss"):
    turn(s,k,[(.192,0),(.252,.027),(.249,.079),(.167,.115),(.099,.155),
         (.118,.208),(.223,.245),(.352,.315),(.445,.431),(.469,.514),
         (.441,.553),(.494,.572),(.479,.621),(.412,.635),(.383,.524),
         (.292,.329),(0,.22)],20)
    for j in range(8):
        a=tau*j/8
        tube(s,k,[radial(a,r,z) for r,z in ((.181,.228),(.357,.314),(.474,.501))],.024,5)
    ring(s,"laurel",.477,.585,.018,20,5)

def terrace_pier(s,h):
    for z,b,w,d,k in ((0,.163,1.519,.673,"rock"),(.149,.369,1.432,.58,"georgia"),
            (.503,.205,1.341,.539,"white"),(.686,.138,1.247,.467,"white"),
            (.801,h-1.37,1.186,.366,"rock"),(h-.674,.159,1.243,.421,"white"),
            (h-.52,.274,1.386,.495,"rock"),(h-.271,.276,1.499,.611,"fillet")):
        quad(s,k,0,z+b/2,d*.287,w,b,d)
    for d in (-1,1):
        quad(s,"white",d*.537,h/2,.307,.049,h-1.372,.063)
    for t in (-1,1):
        face_console(s,"georgia",t*.316,.487,h+.516,.342,.931,.666)
    petal(s,"white",0,.428,h-.169,.169,7,True)

def bay_window(s,w,h,spring,y,door=False):
    r=w*.5
    a=h-spring-r
    t=h-a
    if door:
        arch_panel(s,"graphite",0,y,a,r,spring,.119)
        vault(s,"guard",0,y+.041,a+spring,r-.126,.133,.091)
        for v in (-1,1):
            quad(s,"bronze",v*r*.491,a+spring*.451,y+.016,.953*r,.847*spring,.131)
            tiers(s,v*r*.491,y+.093,a+spring*.455,r*.882,spring*.781,"guard",.086,.098)
    else:
        arch_panel(s,"fanlight",0,y,a,r,spring,.106)
        for j in range(4):
            z=a+spring*min(j*.395,1)
            b=.189 if j in (0,3) else .108
            quad(s,"sash",0,z,y+.089,w,b,.194)
        for d in (-1,1):
            quad(s,"sash",d*r*.215,a+spring*.5,y+.056,.121,spring,.161)
            quad(s,"white",d*r*.889,a+spring*.5,y+.083,.173,spring,.204)
            quad(s,"sash",d*r*.432,a+spring*.5,y+.069,.136,spring,.187)
            for j in range(3):
                quad(s,"venetian",d*r*.675,a+spring*.175+j*.241,y+.022,.286,.039,.033)
        vault(s,"white",0,y+.106,a+spring,r-.133,.113,.154)
        vpath(s,"sash",arch_top(0,a+spring,r*.319,14),y+.107,.042)
        for a0 in circle(0,pi,5):
            face_line(s,"sash",r*.32*cos(a0),a+spring+r*.32*sin(a0),
                      r*cos(a0),a+spring+r*sin(a0),y+.068,.041,.068)
    quad(s,"white",0,a*.5,-.21,w+.173,max(.06,a),.877)
    quad(s,"fillet",0,a-.071,.056,w+.381,.179,.582)
    for d in (-1,1):
        quad(s,"georgia",d*(w/2+.076),(t-r)/2,.101,.164,spring+a,.222)
    vault(s,"white",0,.224,a+spring,r,.183,.289)
    vpath(s,"georgia",arch_top(0,a+spring,r+.21,24),.164,.041,6)

def arch_opening(s,w,h,r,spring):
    # Pier and crown are cut to fit, so the wall has a real reveal.
    for d in (-1,1):
        block_d(s,"stone",d*(w+2*r)/4,-1.191,.032,0,h,w*.5-r+.009)
        pts=[(d*r*cos(a),spring+r*sin(a)) for a in circle(0,pi/2,18)]
        facade(s,"rock",pts+[(0,h),(d*r,h)],-1.188,.034)

def niche_axes():
    rr=15.88
    delta=asin(CHORD/rr)/3.5
    pivot=ARCD+sqrt(rr*rr-CHORD**2)
    return rr,delta,pivot

def olms_ashlar(s,w,h,z=E):
    count=max(1,round(w/6.288))
    t=w/count
    n=max(1,int((h-1.681)/.548))
    for j in range(count):
        u=-w/2+t*j
        for m in range(n):
            b=(h-1.688)/n
            lo=z-h+b*m
            q=[0,.267,.592,1] if m%2 else [0,.493,1]
            for r,(a,f) in enumerate(zip(q,q[1:])):
                k=TRAVERTINE[(m*7+r*5+j*12)%len(TRAVERTINE)]
                quad(s,k,u+t*(f+a)/2,lo+.5*b,.027,(f-a)*t-.018,b-.021,.26)
        for a,b,c,h1,k in ((-h,.112,.741,h-1.66,"georgia"),(-1.914,.126,.824,.241,"white"),
                 (-1.682,.151,.913,.164,"georgia"),(-1.511,.208,.999,.126,"fillet")):
            quad(s,k,u,z+a+h1*.5,b,c,h1,.328)
    for b,h1,d,k in ((-1.733,.147,.301,"white"),(-1.602,.163,.316,"rock"),(-1.464,.379,.241,"stone"),
           (-1.181,.104,.277,"white"),(-1.072,.119,.325,"georgia"),(-.969,.124,.398,"white"),
           (-.872,.216,.33,"rock"),(-.671,.217,.576,"white"),(-.474,.388,.557,"georgia"),
           (-.13,.139,.724,"fillet")):
        quad(s,k,0,z+b+h1/2,d/2-.078,w+.113,h1,d+.148)
    for j in range(4*count+1):
        quad(s,"white",(j-2*count)*w/(4*count),z-.781,.399,.412,.225,.237)
    for j in range(count+1):
        quad(s,"fillet",(j-.5*count)*t,z-1.211,.379,.251,.409,.248)
        quad(s,"white",(j-.5*count)*t,z-.986,.414,.303,.117,.319)

def ground_bands(s,w,h):
    for a,b,d,k in ((.063,.121,.157,"limestone"),(.171,.109,.133,"plinth"),(.227,.136,.111,"rock"),
                (.288,.093,.079,"sill"),(h-.762,.373,.062,"peach"),(h-.438,.105,.118,"flag"),
                (h-.312,.233,.146,"georgia"),(h-.147,.067,.166,"rock"),(h-.055,.061,.192,"fillet")):
        quad(s,k,0,a,d*.5-.104,w,b,d+.198)
    for j in range(6):
        h0=.426+(h-1.414)*(j+.5)/6
        k=("hill","limestone","limestone","hill","plinth","limestone")[j]
        quad(s,k,0,h0,-.074,w,(h-1.414)/6-.054,.166)

def wall_segments():
    return [((TERRACE-.628+60.224)/2,-APRON,0,TERRACE-60.224-.628,6.342,12),
            ((EDGE+60.224)/2,-ESPLANADE,0,60.224-EDGE,10.316,4),
            (60.255,-(ESPLANADE+APRON)*.5,pi/2,ESPLANADE-APRON,10.328,3)]

def front_bed(s):
    # Quarter circle returns leave a clear sight-line along the pool.
    pts=[(7.842,-93.214),(7.842,-100.426),(6.795,-101.431),(6.785,-102.202)]
    pts+=[(6.741+5.682*sin(t),-107.884+5.682*cos(t)) for t in circle(.071,pi/2,23)]
    pts+=[(20.368,-107.884),(20.368,-93.214)]
    panel(s,"loam",pts,FRONT+.094,FRONT+.334)
    for i,((x,y),(u,v)) in enumerate(zip(pts,pts[1:]+pts[:1])):
        n=max(1,round(hypot(u-x,v-y)/1.431))
        for j in range(n):
            def f(t,h):return (x+(u-x)*t,y+(v-y)*t,FRONT+h)
            for k,t,w,b in (("groove",.146,.531,.32),("stone",.292,.602,.136),
                      ("grout",.351,.576,.059),("tile",.384,.607,.046),("flag",.434,.624,.108)):
                beam(s,k,f((j-.008)/n,t),f((j+1.008)/n,t),w,b)
    for i,(x,y) in enumerate(pts):
        if i>3 and i<26:continue
        drum(s,"flag",.308,FRONT+.091,FRONT+.481,16,(x,y,0))

def topiary(s,seed):
    stream=[seed]
    turn(s,"bark",[(.159,0),(.136,.186),(.091,.289),(.075,1.753),(.064,2.411)],10)
    for j in range(13):
        a=tau*j/13
        taper(s,"bark",[(0,0,1.311),radial(a,.236,1.621),radial(a,.514,2.301)],.048,.022,6)
    # Close-clipped, with a dense underside and the outer branch tips
    # and separate leaves following an upright rounded box profile.
    turn(s,"juniper",[(0,1.486),(.971,1.512),(1.198,1.576),(1.212,2.246),
               (1.149,2.694),(.923,3.048),(.707,3.219),(.349,3.307),(0,3.351)],29)
    for j in range(84):
        a=j*2.39996
        t=(j+.5)/84
        z=1.621+t*1.624
        r=1.049 if t<.351 else 1.058*sqrt(1-((t-.351)*1.483)**2)
        p=radial(a,r,z)
        crown(s,p,(.271,.285,.281),min(4,int(t*3)),stream)
    for j in range(1322):
        a=j*2.39996+sample(stream,-.049,.049)
        t=(j+.5)/1322
        z=1.538+t*1.923
        r=1.293*(1 if t<.386 else sqrt(1-((t-.386)/.615)**2))
        r+=sample(stream,-.063,.043)
        k=("topiary","hedge","juniper","topiary","hedge","sprout")[j%6]
        p=radial(a,r,z)
        for d in (-1,1):
            solid(s,k,[p,radial(a,r+.053,z+.083,d*.046),
                       radial(a,r+.112,z+.121,d*.123),radial(a,r+.067,z+.012,d*.073)][::d])

def flowers(s,seed,tulips=False):
    # A linked 1.25 m clump. Slight variations in the open corollas,
    # offsets of the leaves and height allow the heads to overlap.
    stream=[seed]
    for i in range(27):
        a=i*2.39996
        r=sample(stream,.189,.723)
        x,y=polar(r,a)
        for t in range(3):
            u=a+t*tau/3
            k=("topiary","hedge","juniper","sprout")[(i+t)%4]
            n=len(s["v"])
            p=[(0,0,.012),(.081,.044,.124),(.093,.01,.23),(.21,.022,.369),(.102,-.019,.191),(.067,-.061,.1)]
            solid(s,k,p)
            solid(s,k,[(x,y-.004,z) for x,y,z in p][::-1])
            spin_at(s,n,u,x,y)
        b=tulips and i%2==0
        h=sample(stream,.431,.616) if b else sample(stream,.197,.331)
        rod(s,"hedge",(x,y,0),(x,y,h),.011,5)
        if b:
            k="saffron" if i%8 else "vermillion"
            for j in range(6):
                m=j*tau/6+a
                u=radial(m,.056,h+.12,.011)
                for d in (-1,1):
                    p=[(x+xx,y+yy,z) for xx,yy,z in (radial(m,.008,h),radial(m,.059,h+.041,.026),
                         radial(m,.081,h+.132,.031),u,radial(m,.072,h+.079,-.019))]
                    solid(s,k if j%3==1 else "tulip",p[::d])
        else:
            oval(s,"wine" if i%4 else "vermillion",(x,y,h),(.101,.097,.074),7,4)

def elm(seed):
    s=skin()
    stream=[1576+seed]
    def sprigs(x,y,z,w,j):
        # Loose, overlapping fans at three levels of the bough, each
        # clump a lobed envelope with small sprays breaking its edge.
        tint=2+int(j%3==2)
        n=11
        rows=[]
        for i,t in enumerate(circle(-1.508,1.516,7)):
            ring_=[]
            for a in circle(0,tau,n)[:-1]:
                b=a+.073*i
                r=w*cos(t)*sample(stream,.84,1.143)
                ring_.append((x+r*cos(b),y+r*sin(b),z+(sin(t)+.119*cos(3*b+t))*w))
            rows.append(ring_)
            if i:
                k="foliage"+str(min(5,tint-2+i//3))
                loft(s,k,rows[-2:],smooth=True)
        for m in range(47):
            t=(m-23)/24*1.322
            a=m*2.39996+seed*.12
            p=Vector((x,y,z))+Vector(radial(a,w*cos(t),w*sin(t)))
            e=Vector(radial(a,.537*w*cos(t),.589*w*sin(t)))
            b=Vector(radial(a+pi/2,.286*w,0))
            c=Vector(radial(a,.199*w*sin(t),-.21*w*cos(t)))
            q=p+e*.244
            # Foliage cluster with independent ridges and tonal shifts.
            k="foliage"+str(min(5,max(0,tint+int(sample(stream,-1.7,2.015)))))
            pts=[tuple(p+b*cos(u)+c*sin(u)) for u in circle(0,tau,5)]
            for r0,r1 in zip(pts,pts[1:]):
                solid(s,k,[r0,r1,tuple(q+e*(.094+.103*sin(m)))])
            if not m%2:
                for d in (-1,1):
                    solid(s,"hedge" if m%4 else "topiary",
                       [tuple(p-b*.44),tuple(q+c*.81),tuple(q+e*.457+b*.549)][::d])
    h=.47
    taper(s,"bark",[(0,0,-.018),(.009,.001,.054),(0,.016,.174),
                (-.013,.003,.232),(.029,-.012,h),(-.077,.044,.697)],.028,.008,11)
    for j in range(15):
        a=j*2.39996+seed*.813
        v=.337+j*.0315+sample(stream,-.057,.077)
        f=sample(stream,.749,1.197)
        r=f*(.265-.107*v)
        u,b=polar(r,a)
        taper(s,"bark",[(.004,-.003,max(.179,v-.353)),(.023+.493*u,b*.374,v-.185),
                        (.771*u,.829*b,v-.103),(u,b,v+.05)],.011,.003,6)
        for i in range(4):
            ax=a+i*1.715
            x,y=polar(.105,ax)
            z=v+.038+.073*sin(i*7.74)
            w=sample(stream,.089,.128)
            taper(s,"cedar",[(u*.797,b*.81,v-.103),(u+x*.481,b+y*.414,z-.048),(u+x,b+y,z)],.005,.0014,5)
            sprigs(u+x,b+y,z,w,j+i)
    sprigs(.018,.031,.907,.139,1)
    return s

def wrap_inside(s,n,r=R):
    # x grows toward the left in plan. Local front is the inner face.
    s["v"][n:]=[radial(pi-x/r,y,z) for x,y,z in s["v"][n:]]

def veneer(s,k,r,z,w,h):
    annulus(s,k,r,r+w,FIRST+z,FIRST+z+h,216)

def cavetto(s,k,r,z,w,h):
    section(s,[k],[(r,FIRST+z+h*v+.001) if u==0 else (r-u*w,FIRST+z+h*v)
        for u,v in ((0,0),(.05,0),(.09,.114),(.245,.26),(.636,.376),
                    (.84,.573),(.922,.836),(1,.871),(1,1),(0,1))][::-1],216)

def frames(s,k,x,y,z,w,h,t,d):
    for side in (-1,1):
        quad(s,k,x+side*(w+t)/2,z,y,t,h+2*t,d,.006)
        quad(s,k,x,z+side*(h+t)/2,y,w,t,d,.006)

def tablet(s,x,y,z,w,h):
    quad(s,"creek",x,z,y,w,h,.154)
    for k,t,d in (("sill",.071,.062),("georgia",.053,.092),("plinth",.083,.06)):
        frames(s,k,x,y+d,z,w,h,t,.124)
        w+=2*t
        h+=2*t

def hall_leaves(s,k,x,y,z,r,n=21):
    # Rounded bay leaves against a circular stem. Each pair overlaps the next.
    vpath(s,k,[(x+r*cos(t),z+r*sin(t)) for t in circle(0,tau,n)],y,r*.059,5)
    for d in (-1,1):
        for i in range(n//2):
            a=-pi/2+d*pi*(i+.195)/(n//2)
            for j in (-1,1):
                pts=[(x+r*b*cos(a+d*t),z+r*b*sin(a+d*t)) for b,t in
                     ((1,0),(1+j*.082,.103),(1+j*.138,.19),(1+j*.162,.255))]
                vpath(s,k,pts,y+.025,[.013*r,.088*r,.071*r,.018*r],5)

def intrados(q,d=0):
    # Meridional ellipse constrained by the five apparent coffer widths.
    # q=0 at the springing, q=1 at the running scroll around the opening.
    a=.88865*q
    u,v=12.717,13.141
    h=u*sin(a)
    k=v*cos(a)
    f=d/hypot(h,k)
    return u*cos(a)+f*k,SPRING+v*sin(a)+f*h

def celestial(s,n,r):
    def polarpoint(x,y,t):
        a,h=intrados(t/11.57,y)
        return radial(pi-x/r,a,h)
    s["v"][n:]=[polarpoint(*p) for p in s["v"][n:]]

def coffer_well(s,r,d,z,k,sy=1):
    # Recessed octagonal cup with separately mitred mouldings.
    profile=[(.401,.004),(.419,.018),(.446,.15),(.491,.216),
             (.552,.192),(.616,.117),(.681,.083),(.764,.13),
             (.803,.169),(.833,.183),(.881,.097),(.918,.073),
             (.967,.109),(1,.027)]
    def path(j,w,t):
        a=pi/8+j*pi/4
        return r*w*cos(a),-d-r*t,z+r*w*sy*sin(a)
    for j in range(8):
        for i in range(len(profile)-1):
            rows=[[path(t,w,h) for t in (j,j+1)] for w,h in profile[i:i+2]]
            loft(s,k if i in (0,2,3,5,6,8,10,12) else "ivory-shade",rows[::-1],closed=False,smooth=False)
        a=j*pi/4
        x,t=.586*r*cos(a),.586*r*sin(a)*sy
        oval(s,"plaster",(x,-d-r*.147,z+t),(.081*r,.104*r,.084*r*sy),6,3)
    facade(s,"russet",[(r*.416*cos(pi/8+j*pi/4),z+r*.416*sy*sin(pi/8+j*pi/4))
                       for j in range(8)],d-.045,d+.013)
    for j in range(8):
        a=pi/8+pi*j/4
        q=[(w*r*cos(a),z+w*r*sin(a)*sy) for w in (.12,.276,.357)]
        vpath(s,"buff-gold",q,d+.029,[.01,.023,.006],5)

def canvas(w,h,colour,seed):
    return [w,h,[[colour]*w for _ in range(h)],[seed]]

def tint(a,b,t):
    return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t)

def pigment(p,q):
    return (p[0]*q,p[1]*q,p[2]*q)

def dabs(im,j,l,r,k,f):
    l=max(0,round(l))
    r=min(im[0],round(r))
    if j<0 or j>=im[1] or r<=l:return
    row=im[2][j]
    if f>=.994:
        row[l:r]=[k]*(r-l)
    else:
        row[l:r]=[tint(a,k,f) for a in row[l:r]]

def brush(im,k,x,y,w,h,alpha=1,skew=0):
    if h<=0:return
    for j in range(max(0,round(y-h)),min(im[1],round(y+h))):
        v=(j+.5-y)/h
        b=w*sqrt(max(0,1-v*v))
        u=x+skew*v
        dabs(im,j,u-b,u+b,k,alpha)

def fill_colour(im,k,pts,alpha=1):
    edges=[(x,y,tx,ty) for (x,y),(tx,ty) in zip(pts,pts[1:]+pts[:1]) if abs(ty-y)>1e-6]
    for j in range(max(0,round(min(y for x,y in pts))),min(im[1],round(max(y for x,y in pts)))):
        v=j+.5
        spans=sorted(x+(v-y)*(tx-x)/(ty-y) for x,y,tx,ty in edges if y<=v<ty or ty<=v<y)
        for u,r in zip(spans[::2],spans[1::2]):dabs(im,j,u,r,k,alpha)

def stroke(im,k,pts,r,alpha=1):
    # Tapered brush strokes, widths supplied at the knots.
    for j,((x,y),(u,v)) in enumerate(zip(pts,pts[1:])):
        a,b=(r[j],r[j+1]) if isinstance(r,(list,tuple)) else (r,r)
        d=max(.01,hypot(x-u,y-v))
        c,e=(y-v)/d,(u-x)/d
        fill_colour(im,k,[(x+a*c,y+a*e),(x-a*c,y-a*e),(u-b*c,v-b*e),(u+b*c,v+b*e)],alpha)
        if j:brush(im,k,x,y,a,a,alpha)

def varnish(im,key,noise=5.6):
    # All marks are original studies. Sunlight, the coloured glazes and
    # the brush grain are built here, without a photographic texture.
    w,h,rows,stream=im
    data=[]
    # Break up hard edges with paint drawn along the nearest brush fibre.
    for i in range(w*h//13):
        x=int(sample(stream,2,w-3))
        y=int(sample(stream,2,h-3))
        k=pigment(rows[y][x],sample(stream,.856,1.17))
        brush(im,k,x+.5,y+.5,sample(stream,.76,2.84),sample(stream,.97,3.81),
              sample(stream,.083,.381),sample(stream,-2.7,1.67))
    val=[(i/255)**1.171 for i in range(256)]
    for j,row in enumerate(rows):
        f=sample(stream,-.4,.4)
        for i,(r,g,b) in enumerate(row):
            grain=noise*sample(stream,-1,1)+f
            data.extend((val[min(255,max(0,round(r+grain)))],val[min(255,max(0,round(g+grain)))],
                         val[min(255,max(0,round(b+grain)))],1.))
    img=bpy.data.images.new(MODEL+" "+key,w,h,alpha=False)
    img.pixels.foreach_set(data)
    img.update()
    img.pack()
    nt=paint(key,"ffffff",.018,.628).node_tree
    tex=nt.nodes.new("ShaderNodeTexImage")
    tex.image=img
    tex.location=(-392,276)
    nt.links.new(tex.outputs[0],next(t for t in nt.nodes if t.type=="BSDF_PRINCIPLED").inputs["Base Color"])

def uv_paint(ob,st):
    uv=ob.data.uv_layers.new(name="Canvas")
    uv.data.foreach_set("uv",[t for loop in ob.data.loops for t in st[loop.vertex_index]])

def scumble(im,cx,cy,w,h,count,palette,dry=1):
    stream=im[3]
    for i in range(count):
        a=sample(stream,0,tau)
        u=sample(stream)
        x,y=cx+w*u*cos(a),cy+h*u*sin(a)
        f=sample(stream,.045,.224)
        k=pigment(palette[i%len(palette)],sample(stream,.856,1.108))
        brush(im,k,x,y,w*f,h*f*sample(stream,.25,.92),dry*sample(stream,.09,.333),
              sample(stream,-.6,.6)*w*f)

def sitter(im,x,y,h,a,robe,n,kind=0,gray=False,flip=1):
    # Moving local coordinates for small painted figures. Feet or the
    # drapery hem form the origin. The central allegories sit on clouds.
    c,d=h*cos(a)*flip,h*sin(a)*flip
    def pt(u,v):
        return x+u*c-v*d*flip,y+u*d+v*c*flip
    def path(pts):
        return [pt(u,v) for u,v in pts]
    def mark(k,p,w,t=1):
        stroke(im,k,path(p),[b*h for b in w],t)
    def splash(k,u,v,w,b,f=1):
        brush(im,k,*pt(u,v),w*h,b*h,f)
    shadow=pigment(robe,.573)
    light=tint(robe,(251,234,217),.378)
    pearl=(229,221,205) if gray else (241,208,154)
    brown=(134,129,116) if gray else ((168,116,84) if n%7 else (121,79,54))
    flesh=(195,184,169) if gray else tint(brown,(254,219,173),.682)
    hair=(82,75,67) if gray else ((93,65,41) if n%3 else (51,36,32))
    edge=(35,31,34) if not gray else (78,71,66)
    # The supporting leg, flexed knee and moving foot.
    seat=kind in (1,3)
    skirt=kind!=0
    if seat:
        waist=.381
        s=.734
        head=.891
    else:
        waist=.479
        s=.786
        head=.921
    lean=sin(2.319*n)*.071
    side=(1 if n%2 else -1)
    for i in (-1,1):
        p=i*(.095+.081*cos(n+i))
        t=side*.221 if seat else i*.087+lean*.25
        u=p+(.214 if seat else 0)
        mark(shadow if skirt else edge,[(i*.053,waist),(t,.284),(u,.055)],[.088,.066,.032])
        mark(pigment(light,.77),[(t-.017,.259),(u-.009,.046)],[.033,.017],.729)
        mark(brown if skirt else edge,[(u,.048),(u+i*.09,.029)],[.034,.023])
    pl=lean*.81
    outline=[(pl-.109,s+.041),(pl-.162,s-.008),(-.129,waist+.071),
        (-.086,waist-.043),(-.153,waist-.177),(.126,waist-.141),
        (.168,waist+.044),(pl+.164,s-.024),(pl+.082,s+.039)]
    fill_colour(im,shadow,path(outline))
    mark(robe,[(pl,s-.024),(-.017,waist+.172),(.006,waist+.014)],[.141,.138,.103])
    mark(light,[(pl-.103,s+.016),(pl-.011,s-.052),(.087,waist+.135),(-.064,waist+.016)],
        [.019,.034,.019,.008],.87)
    mark(shadow,[(pl+.106,s-.047),(.033,waist+.072),(-.112,waist+.009)],[.029,.022,.012],.64)
    if skirt:
        hem=.034+.024*sin(n)
        b=.401 if seat else .216
        outline=[(-.105,waist+.05),(-b*.528,waist-.041),(-b*.773,.208),(-b,hem+.017),
                 (-b*.491,hem-.016),(b*.246,hem+.02),(b*.641,.127),(b,.049),
                 (b*.767,.236),(.121,waist+.036)]
        fill_colour(im,robe,path(outline))
        for i in range(9):
            v=(i-4)/4
            m=b*(.746*v+.136*sin(n+v))
            k=light if i%2 else shadow
            mark(k,[(v*.116,waist+.009),(m*.794-.031+.041*cos(i+n),.267),
                   (m*.984,.173),(v*b*.893,.093+.034*sin(i+n))],
                   [.009,.033,.016,.005],.644)
            mark(k,[(v*.12,waist-.023),(m*.603+.021*sin(v*4),.239),(v*b*.854,.099)],
                   [.005,.013,.005],.422)
        mark(light,[(-b*.913,.057),(-b*.381,.089),(.082,.214),(.174,.278)],
             [.016,.022,.011,.002],.844)
    else:
        mark(pearl,[(pl-.077,s+.016),(pl-.036,s-.035),(.003,waist+.016)],
             [.035,.016,.036])
        mark(shadow,[(.018,waist-.09),(.006,waist+.073),(pl+.066,s+.024)],[.032,.012,.017])
        for i in range(5):splash(pearl,.031+.004*i,waist+.038+i*.041,.007,.009)
    # Arms can reach a banner, a neighbour or the waist.
    for side0 in (-1,1):
        u=side0
        p=((n+u)+3)%6
        el=(u*(.208+.034*sin(n*1.38+u)),s-.133+.108*sin(n+u*.471))
        hand=((.363,s+.052),(.319,s+.173),(.168,waist-.129),
              (.226,s+.271),(.047,waist+.082),(-.079,waist+.133))[p]
        end=(u*hand[0],hand[1])
        sh=(pl+u*.107,s-.028)
        mark(shadow,[sh,el,end],[.057,.046,.023])
        mark(robe,[sh,el],[.061,.038])
        mark(brown if kind in (1,2) else robe,[el,end],[.038,.019])
        mark(flesh if kind in (1,2) else light,
             [(el[0]-.008,el[1]+.014),(end[0]-.004,end[1]+.005)],[.021,.013])
        splash(flesh,*end,.028,.024)
        mark(pearl,[(end[0],end[1]),(end[0]+u*.049,end[1]+.018)],[.012,.003],.91)
    # Heads, neck, face in three-quarter view, reflected light at the temple.
    l=lean+.019*sin(n)
    mark(brown,[(pl,s),(l,head-.042)],[.038,.041])
    mark(flesh,[(pl-.018,s+.01),(l-.008,head-.046)],[.024,.026])
    splash(hair,l+.004,head+.013,.076,.09)
    if kind in (1,2,3):
        for j in range(6):splash(hair,l+.063+.018*sin(j*2),head+(.038-j*.035),.035,.039)
    splash(brown,l-.017,head-.008,.071,.084)
    splash(flesh,l-.034,head+.004,.053,.064)
    splash(pearl,l-.044,head+.026,.034,.029,.71)
    mark(flesh,[(l-.053,head+.024),(l-.094,head-.009),(l-.067,head-.019)],[.013,.006,.011])
    mark(edge,[(l-.07,head+.014),(l-.038,head+.009)],[.006,.004])
    mark(hair,[(l-.069,head-.037),(l-.041,head-.04)],[.005,.003],.78)
    for j in range(6):
        splash(tint(hair,pearl,j*.08),l+.058-.021*j,head+.074+.014*cos(j-3),.021,.019)
    mark(hair,[(l+.046,head+.059),(l+.026,head+.001),(l+.06,head-.064)],[.017,.018,.013],.704)
    splash(brown,l+.038,head-.003,.013,.017)
    splash(pearl,l+.032,head+.001,.008,.013)
    mark(tint(brown,pearl,.684),[(l-.05,head-.023),(l-.012,head-.052)],[.01,.022],.544)
    mark(edge,[(l-.042,head-.077),(l-.016,head-.076),(l+.016,head-.056)],[.003,.013,.004],.722)
    if kind==3 or n%7==3:
        mark(edge,[(l-.144,head+.063),(l,head+.073),(l+.133,head+.084)],[.005,.023,.007])
        mark(hair,[(l-.058,head+.096),(l+.052,head+.103)],[.024,.032])
        mark(pearl,[(l-.061,head+.137),(l+.071,head+.126)],[.008,.003],.874)

def painted_hall(im,j):
    # A warm interior in perspective, light from a tall door at one side.
    w,h,rows,stream=im
    dark=(47,32,29)
    stone=(156,124,84) if j==0 else (116,107,90)
    for b in range(118,h):
        k=tint(dark,stone,min(1,(b-98)/263))
        dabs(im,b,0,w,k,1)
    for i in range(121):
        x=sample(stream,0,w)
        t=sample(stream,149,338)
        brush(im,pigment(stone,sample(stream,.41,1.12)),x,t,61,13,.063,-15)
    for d in (-1,1):
        a=int(300+d*171)
        for i in range(3):
            x=a+i*53*d
            y=129-17*i
            t=266+32*i
            fill_colour(im,dark,[(x-26,y),(x+24,y-4*d),(x+24,t+13*d),(x-26,t-12*d)])
            stroke(im,pigment(stone,1.39),[(x-22,y),(x-22,t-12*d),(x+23,t+12*d)],[2,4,1])
            if (i+j+d)%2:
                for b in range(y+9,t-6):
                    dabs(im,b,x-15,x+9,pigment(stone,1.64),.627)
            for b in range(4):
                u=x+d*(13+4*b)
                stroke(im,pigment(stone,.441+.187*b),[(u,63-17*i),(u,t+33)],[4,4])
        stroke(im,pigment(stone,.47),[(290,314),(a,312),(300+313*d,396)],[2,5,7])
        stroke(im,pigment(stone,1.5),[(290,303),(a,301),(300+313*d,397)],[1,2,1])
    if j==7:
        for a in circle(-1.2,1.2,6):
            x,y=311+123*sin(a),195+112*cos(a)
            stroke(im,(197,171,102),[(310,165),(x,y)],[3,1])
            k=(145,51,39) if a<0 else (44,53,67)
            fill_colour(im,k,[(x,y),(x+33,y-41),(x-8,y-56),(311,165)],.846)
        brush(im,(165,139,82),303,213,27,21)
    if j==0:
        fill_colour(im,(224,207,165),[(0,27),(149,58),(132,113),(86,147),(0,139)])
        for i in range(4):
            stroke(im,pigment(stone,.869),[(2,46+22*i),(151-17*i,69+21*i)],[4,4])
    scumble(im,249,212,310,190,600,[(63,46,39),stone],.54)

def painted_lawn(im,j):
    w,h,rows,stream=im
    low=(87,89,67) if j in (2,3) else (98,75,55)
    ochre=(205,173,120)
    blue=(77,91,102) if j in (2,3,6) else (63,67,69)
    for b in range(h):
        k=tint(ochre,blue,(b-126)/252) if b>126 else tint((52,33,30),low,b/125)
        dabs(im,b,0,w,k,1)
    for i in range(19):
        x=sample(stream,0,w)
        y=sample(stream,188,h)
        scumble(im,x,y,sample(stream,45,175),sample(stream,11,61),
                 88,[pigment(ochre,.931),blue,(187,168,140)],.76)
    for i in range(3):
        ridge=[(0,68)]+[(t*25,159-14*i+14*sin(t*.71+j)+sample(stream,-5,14)) for t in range(25)]+[(600,68)]
        fill_colour(im,tint((106,106,91),(48,49,40),i*.38),ridge)
    for d in (-1,1):
        x=291+d*285
        k=(46,53,35)
        if (d+j)%3 or d>0:
            stroke(im,(57,39,27),[(x,61),(x-d*26,153),(x+d*17,330)],[19,12,4])
            for a in range(26):
                u=x+sample(stream,-81,80)-d*31
                b=sample(stream,189,307+17*j)
                stroke(im,(52,45,29),[(x,142),(u,b)],[2.7,.831])
                scumble(im,u,b,77,57,101,[k,pigment(low,1.159),
                            (28,34,24),pigment(low,.832)],1.321)
        else:
            for i in range(3):
                u=x-d*i*42
                stroke(im,(76,60,47),[(u,136),(u-7,239-24*i)],[2,.69])
                fill_colour(im,(232,219,174),[(u,161),(u-25,162),(u-8,231-20*i)],.887)
    pole=131 if j in (3,5) else 438
    stroke(im,ochre,[(pole-39,74),(pole+5,329)],[3,1])
    fill_colour(im,(182,59,36),[(pole+5,328),(pole-37,308),(pole-86,311),(pole-56,287),
                                (pole-7,264)])
    for i in range(3):
        stroke(im,(236,215,177),[(pole-i*2,320-17*i),(pole-39,307-8*i),(pole-68,305-6*i)],[3,2,1])

def fresco_sky(im):
    # Six groups emerge from a lavender cloud bank, leaving a warm sky in
    # the middle. A broad cool arc marks the pale rainbow behind the throne.
    w,h,rows,stream=im
    rim=(148,148,166)
    gold=(241,218,162)
    pearl=(242,227,201)
    rose=(196,170,174)
    blue=(153,162,184)
    for i in range(149,-1,-1):
        v=i/149
        k=tint(blue,gold,1-v)
        brush(im,k,640,640,329+v*487,236+v*489)
    for i in range(53):
        a=tau*i/53+.3
        r=sample(stream,279,594)
        x=640+r*cos(a)
        y=640+r*sin(a)
        scumble(im,x,y,sample(stream,137,236),sample(stream,67,159),429,[rim,rose,pearl,blue],.914)
    for j in range(12):
        for i in range(23):
            a=tau*(i+.334*j)/23
            r=sample(stream,201,685)
            x=640+cos(a)*r
            y=640+sin(a)*r
            k=tint(blue,rose,.43)
            b=sample(stream,51,164)
            t=sample(stream,18,104)
            brush(im,k,x,y,b,t,.162,sample(stream,-58,41))
            scumble(im,x,y,b*1.371,t*1.292,76,[blue,rose,pearl,rim],.687)
    for i,k in enumerate(((129,139,178),(76,140,146),(245,219,167),(193,124,101))):
        stroke(im,k,[(640+(736+4*i)*sin(a),-297+(736+4*i)*cos(a))
                          for a in circle(-.675,.675,57)],2.85,.401)
    for i in range(28):
        a=tau*i/28
        r=sample(stream,124,248)
        scumble(im,640+r*sin(a),652+r*cos(a),162,83,132,[gold,pearl,(213,174,133)],.631)
    for i in range(9):
        brush(im,pearl,640,641,153+6*i,99+8*i,.108)
    for i in range(37):
        a=sample(stream,0,tau)
        stroke(im,(241,214,159),[(640+sin(a)*113,640+cos(a)*113),
                       (640+sin(a)*sample(stream,158,271),640+cos(a)*218)],[2.7,.351],.247)
    scumble(im,619,614,179,136,231,[pearl,gold],.737)

def allegory(im):
    # The thirteen dancers and three seated allegories. The central blue
    # coat, light pink lap cloth and gold headband are drawn separately.
    ruby=(153,59,64)
    saffron=(197,143,66)
    smoke=(129,96,123)
    aqua=(104,129,121)
    celeste=(113,129,171)
    ivory=(218,193,150)
    sky=(159,163,190)
    steel=(92,96,130)
    pale=(212,166,153)
    shades=(pale,smoke,ruby,aqua,saffron,smoke,(182,122,112),celeste,ivory,
            aqua,saffron,smoke,steel)
    for j in range(13):
        a=1.041+(tau-2.082)*j/12
        r=274+14*sin(j*2.347)
        x=640+r*sin(a)
        y=640-r*cos(a)
        k=shades[j]
        scumble(im,x,y,65,58,117,[sky,(214,198,203),smoke])
        sitter(im,x,y,109+.448*r*.146+10*sin(j*3.109),a+.276*sin(j*2.486),
               k,j*13+8,1 if j%3 else 2,False,1 if j<7 else -1)
    stroke(im,(236,230,218),[(640+134*sin(a),811-73*cos(a)) for a in circle(-1.4,1.4,24)],
           8,.762)
    for j in range(24):
        a=-1.22+2.44*j/23
        x=640+134*sin(a)
        y=811-73*cos(a)
        stroke(im,(177,136,74),[(x-1,y-4),(x+1,y+3)],[1.33,1.06],.667)
    scumble(im,641,462,286,69,817,[(241,221,195),sky,(214,202,203)],.882)
    sitter(im,531,455,108,-.156,(83,94,172),8,1)
    sitter(im,752,449,121,.159,(105,126,73),15,1,False,-1)
    stroke(im,(105,77,41),[(715,505),(715,581)],[3.64,2.92])
    for i in range(6):
        for d in (-1,1):
            x,y=716,539+8*i
            stroke(im,(129,147,80),[(x,y),(x+11*d,y+5),(x+15*d,y+14)],[1,4,1])
    stroke(im,(170,127,66),[(485,545),(505,588)],[4.01,3.21])
    fill_colour(im,ruby,[(498,581),(491,601),(503,598),(521,611),(519,587)])
    sitter(im,640,456,121,-.012,(53,64,112),5,1)
    brush(im,(162,138,128),642,567,10.4,10.7,.611)
    stroke(im,(243,217,161),[(628,574),(639,578),(650,574)],[1.48,3.28,1.6])
    cloth=(190,134,132)
    fill_colour(im,cloth,[(603,517),(663,518),(678,488),(696,474),(669,453),
                           (604,452),(582,465),(599,483)])
    for j in range(12):
        x=594+j*6
        k=smoke if j%2 else pale
        stroke(im,k,[(x,464),(x+18,481),(x+8,510)],[1,5,1],.816)
    stroke(im,ivory,[(601,514),(637,516),(663,511)],[2.6,3.7,1.7])
    stroke(im,steel,[(624,549),(588,545),(545,537)],[8,7,3.8])
    stroke(im,ivory,[(546,537),(535,540)],[5,3])
    stroke(im,steel,[(653,544),(674,526),(690,565)],[8,6,3.6])
    stroke(im,ivory,[(682,534),(684,582)],[3,2.2])
    scumble(im,646,439,218,43,322,[(181,170,175),(233,209,197),sky],.79)

def procession(im):
    # Radial narratives: War, Science, Marine, Commerce, Mechanics,
    # Agriculture. Tones and silhouettes suggest their principal objects.
    stream=im[3]
    ink=(49,39,42)
    wine=(114,46,41)
    metal=(103,104,96)
    storm=(78,76,89)
    gold=(187,139,74)
    wheat=(198,163,105)
    skin_tone=(198,148,102)
    red=(131,48,34)
    indigo=(40,40,68)
    for i in range(6):
        a=tau*i/6
        u,v=cos(a),sin(a)
        def p(x,y):
            return (640+x*u-y*v,640+x*v+y*u)
        def line(k,xy,sizes,t=1):
            stroke(im,k,[p(x,y) for x,y in xy],sizes,t)
        def area(k,xy,t=1):
            fill_colour(im,k,[p(x,y) for x,y in xy],t)
        def spot(k,x,y,b,h,t=1):
            brush(im,k,*p(x,y),b,h,t)
        for j in range(8):
            x=(j-3.5)*47
            y=sample(stream,-509,-432)
            scumble(im,*p(x,y),133,83,174,[storm,ink,metal,skin_tone],.981)
            sitter(im,*p(x,y-23),sample(stream,97,164),a+.331*cos(j*2.211+i),
                   (wine,storm,ink,wheat,red,indigo,metal,ink)[(i*3+j)%8],
                   j+i*8,2 if not (j+i)%3 else 0,False,1 if j>3 else -1)
        if i==0:
            # Spread eagle, windswept mantle, barred shield and sword.
            for d in (-1,1):
                for j in range(9):
                    line(pigment((91,66,49),.617+.086*j),[(13*d,-411),(74*d,-416+j*4),
                           (d*(182-j*5),-364-j*9)],[3,10,1])
            spot((83,62,42),46,-419,29,26)
            line(wheat,[(56,-413),(88,-401),(103,-417)],[16,11,2])
            area(red,[(-22,-324),(-61,-319),(-100,-328),(-137,-313),(-112,-371),
                       (-65,-377),(-7,-357)])
            sitter(im,*p(-8,-424),152,a-.124,ink,4,2)
            area(gold,[(-41,-384),(29,-378),(44,-416),(68,-431),(4,-445),(-53,-432)])
            area(indigo,[(17,-332),(72,-313),(79,-367),(62,-398),(30,-379)])
            for j in range(5):
                line(wine if j%2 else (220,195,157),[(31+9*j,-351+3*j),(43+8*j,-373),
                        (58,-395)],[4,4,1.04])
            line(skin_tone,[(-18,-310),(-64,-302),(-77,-267)],[9,7.9,5])
            line(ink,[(-85,-278),(-69,-261)],[2.6,2.7])
            line(metal,[(-74,-271),(-122,-211)],[4,1.2])
            line(ink,[(-78,-275),(-121,-212)],[1,1])
            for j in range(10):
                spot(wheat,-2+j*2.9,-274+4.37*sin(j*.61),1.67,2.1)
        if i==1:
            for j in range(3):
                spot(ink,-54,-387,51-j*4,50-j*4)
                spot((107,111,119),-54,-387,49-j*4,48-j*4)
            for j in range(6):
                b=j*pi/6
                line(wheat,[(-54+44*cos(b),-387+44*sin(b)),
                            (-54-44*cos(b),-387-44*sin(b))],[1.34,1.31])
        if i==2:
            for j in range(3):
                line(gold,[(-128,-414),(-96,-278),(-111+j*18,-258)],[3.2,3.1,1.2])
            for j in range(13):
                u0=-142+j*18
                line(metal,[(u0,-419),(u0+11,-432),(u0+25,-411)],[4,6,3])
        if i==3:
            line(gold,[(-94,-405),(-82,-251)],[4.3,3.1])
            for j in (-1,1):
                line(metal,[(-84,-266),(-84+j*26,-254),(-84+j*35,-239)],[4,6,1])
                line(wheat,[(-86,-351),(-86+j*14,-319),(-86-j*14,-298),
                            (-84+j*17,-276)],[2,3,2,1])
        if i==4:
            line(ink,[(-91,-397),(-108,-296)],[4,2])
            line(metal,[(-126,-289),(-82,-296)],[9,7])
            area(storm,[(-62,-429),(-93,-389),(-147,-375),(-153,-403),(-117,-451)])
        if i==5:
            for j in range(21):
                line(gold,[(-97,-432),(-91+22*sin(j),-332+13*cos(j))],[1.38,.864])
                spot(wheat,-93+23*sin(j),-328+13*cos(j),3.3,8)
        if i:
            k=(red,wheat,(91,126,102),wine,(78,82,106),red)[i]
            sitter(im,*p(6,-459),193+14*cos(i*2),a+.165*sin(i),k,i*7+4,2,False,-1)
            for j in (-1,1):
                sitter(im,*p(j*98,-465),91+54*sin(j*4+i)**2,a+j*.194,
                       (metal,storm,skin_tone,indigo)[(i+j)%4],i*3+j,1,False,j)
    for j in range(63):
        a=tau*j/63
        scumble(im,640+540*cos(a),640+527*sin(a),106,92,125,[storm,metal,gold],.697)

def stone_wash(key,weight):
    # Gentle albedo modulation on pale, regularly cleaned surfaces.
    colour=next(k.image for k in materials[key].node_tree.nodes
                if k.type=="TEX_IMAGE" and k.image.colorspace_settings.name!="Non-Color")
    n=colour.size[0]
    data=[0.]*(4*n*n)
    colour.pixels.foreach_get(data)
    colour.pixels.foreach_set([1-(1-x)*weight for x in data])
    colour.update()
    colour.pack()

# Each study uses its own proportions, pose, support and base. Placement
# around the ring is illustrative. The public collection changes over time.
# Angle from east, sculpture and plinth heights, frame, lean, head yaw,
# and orientation, then left/right ankle positions and elbow/wrist joints.
def museum_cases():
    return (
        ("houdon",'gunmetal','white',-0.135,2.19,1.078,1.413,-0.064,-0.029,0.16,-0.122,
         [0.097,0.012,-0.03,0.306],
         [[-0.303,0.021,1.312,-0.482,-0.084,1.142],[0.289,0.074,1.462,0.353,-0.124,1.532]]),
        ("lincoln",'georgia','white',0.134,2.274,1.183,0.967,0.031,-0.032,-0.253,-0.031,
         [0.099,-0.053,-0.078,0.292],
         [[-0.313,-0.056,1.278,-0.337,-0.355,1.08],[0.282,-0.068,1.414,0.257,-0.209,1.185]]),
        ("eisenhower",'verdigris-figure','black-marble',0.6493982,2.176,0.913,0.848,0.106,-0.021,-0.218,0.077,
         [0.154,-0.114,0.011,0.217],
         [[-0.359,-0.069,1.325,-0.119,-0.312,1.359],[0.439,0.018,1.266,0.298,-0.158,1.074]]),
        ("ford",'gunmetal','black-marble',0.9213982,2.217,1.089,0.964,-0.109,-0.047,-0.029,-0.161,
         [0.127,-0.079,0.047,0.227],
         [[-0.302,-0.085,1.201,-0.113,-0.254,1.254],[0.294,-0.034,1.293,0.302,-0.061,0.979]]),
        ("garfield",'georgia','white',-0.9213982,2.226,1.14,0.968,-0.068,-0.014,0.234,0.068,
         [0.154,-0.033,0.021,0.226],
         [[-0.332,-0.064,1.239,-0.137,-0.251,1.267],[0.281,0.017,1.255,0.263,-0.093,1.036]]),
        ("grant",'rock','georgia',-0.6493982,2.217,1.298,1.011,-0.019,-0.046,0.209,0.082,
         [0.148,0.009,-0.085,0.114],
         [[-0.297,-0.061,1.245,-0.306,-0.113,0.943],[0.331,-0.001,1.261,0.367,-0.194,1.115]]),
        ("jackson",'gunmetal','cream',1.4357963,2.261,1.381,1.02,-0.059,-0.023,-0.228,-0.032,
         [0.137,0.051,-0.077,0.191],
         [[-0.331,0.023,1.199,-0.206,-0.109,1.11],[0.326,0.036,1.336,0.33,-0.117,1.082]]),
        ("jefferson",'gunmetal','rock',1.7057963,2.255,1.586,1.157,-0.12,-0.116,0.193,0.051,
         [0.214,0.034,-0.084,0.166],
         [[-0.277,-0.272,1.344,0.067,-0.281,1.409],[0.263,0.022,1.301,0.368,-0.159,1.019]]),
        ("reagan",'gunmetal','sandstone',3.0065927,2.239,1.091,0.922,-0.086,-0.016,0.128,0.021,
         [0.094,-0.082,0.085,0.248],
         [[-0.368,-0.014,1.232,-0.331,-0.114,0.95],[0.191,0.012,1.221,0.213,-0.161,1.066]]),
        ("truman",'gunmetal','black-marble',3.2765927,2.1978,1.155,1.008,-0.033,-0.032,0.021,-0.046,
         [0.091,-0.235,0.144,0.122],
         [[-0.296,0.016,1.218,-0.245,-0.15,0.961],[0.282,-0.007,1.245,0.307,0.047,0.914]]),
        ("king",'gunmetal','black-marble',2.2211945,0.9144,1.6764,1,0,0,0,0,
         [],
         []),
        ("portraits",'white','georgia',-2.2211945,1.643,0.307,1,0,0,0,0,
         [],
         []),
    )

def coat_offset(j,q):
    return museum_cases()[j][7]*q, museum_cases()[j][8]*q

def torso_frame(j,z):
    t=(z-1.04)/.594
    x,y=coat_offset(j,t)
    return (x,y,z)

def detail_rows(s,k,sections,n=32,strength=0,turn=0):
    # Horizontal profiles with a soft depth variation for tailored folds.
    rows=[]
    for z,x,y,w,d in curve(sections,4):
        rows.append([(x+(w+strength*ripple(a*11+z*11))*sin(a+turn),
            y-(d+strength*ripple(a*9+z*13))*cos(a+turn),z)
            for a in circle(0,tau,n)[:-1]])
    loft(s,k,rows,caps=True)

def swing(s,n,angle):
    s["v"][n:]=[(x,y*cos(angle)-z*sin(angle),y*sin(angle)+z*cos(angle)) for x,y,z in s["v"][n:]]

def carved_bust(s,k,j,x,y,z,angle):
    at=len(s["v"])
    plain=j in (1,4,5,11,12,13)
    dark=k if plain else "dark-ore"
    classical_face(s,k,dark,True)
    # Widen the jaw or narrow the cheeks and add hair across the part.
    sw=(.011,-.064,.117,.06,.073,.05,-.031,-.017,-.038,.041,.085,.024,.085,.026)[j]
    s["v"][at:]=[(u*(1+sw+.108*exp(-((h-.101)/.091)**2)),v+.018*sin(h*6),h) for u,v,h in s["v"][at:]]
    mop=j in (0,6,7,11,12,13)
    if j not in (2,10):
        oval(s,k,(0,.061,.382),(.214+.092*sw,.232,.207),24,10)
        for side in (-1,1):
            for i in range(10):
                a=side*(i+.171*sin(j+i))*.151
                reach=.116 if j in (4,9,12) else .295 if mop else .206
                skew=.071*cos(j+.931*side)
                path=curve([(.174*sin(a*.93)+skew,-.188*cos(a),.409+.021*cos(7*a+j)),
                    (.209*sin(a)+skew*.747,-.176*cos(a)+.043,.479+.057*cos(a)),
                    (.206*sin(a*1.03),.026,.571-.139*sin(a)**2),
                    (.203*sin(a),.143,.51-.129*sin(a)**2),
                    (.196*sin(a),.205+.012*sin(6*a),.362-.142*abs(sin(a)))],4)
                if j==9:path=[(u,v+.128-.09*abs(sin(a)),h-.02) for u,v,h in path]
                taper(s,k,path,.032,.039 if mop else .026,8)
                if i>=6:
                    u,v,h=path[-1]
                    pts=curve([(u,v,h),(u+side*.025,.161,h-.071),
                       (u+side*.009,.189,h-reach+.019),(u-.041*side,.143,h-reach-.043)],4)
                    taper(s,k,pts,.048,.014,8)
            for i in range(4):
                r=.189+sw*.113+.008*cos(i)
                m=.026*i
                path=curve([(side*(r-.089),-.134,.448+m*.49),
                     (side*r,-.078+.031*i,.417+m),
                     (side*(r+.015),.011+m,.318),
                     (side*(r+.017),.065+m,.237),
                     (side*(r-.002),.089+m,.181 if not mop else .058+.049*cos(i+j))],5)
                tube(s,k,path,[.013+(.029 if mop else .021)*sin(t*pi) for t in circle(0,1,21)],8)
        if j in (11,12,13):
            oval(s,k,(.006,.226,.268),(.198,.167,.186),19,9)
        if j in (0,7):
            for i in (-1,0,1):
                tube(s,k,[(.07*i,.191,.299),(.068*i,.235,.114),(.089*i,.219,.037),
                         (.028*i,.205,-.113)],[.062,.067,.064,.045],9)
            tube(s,k,[(-.11,.208,-.067),(0,.193,-.059),(.111,.19,-.043)],.031,8)
    if j in (1,4,5):
        chin=.09 if j==1 else .153 if j==4 else .117
        for i in range(25):
            a=(i-12)/12
            h=abs(a)
            p=curve([(.197*a,-.243+.161*h*h,.097+.167*h*h),
              (.192*a,-.233+.12*h*h,.045+.081*h*h),(.172*a,-.23+.103*h*h,.002+.091*h*h),
              (.147*a-.017,-.206+.076*h*h,-chin*(1-h*h)+.006*cos(7*i))],5)
            if j==1 and abs(i-12)<=4:p=p[5:]
            tube(s,k,p,[.021+.033*sin(t*pi) for t in circle(0,1,len(p))],8)
    if j in (4,5,10):
        for side in (-1,1):
            for i in range(4):
                taper(s,k,curve([(side*.003,-.26,.128+.004*i),(side*.037,-.274,.134-.007*i),
                              (side*.079,-.25,.12-.008*i),(side*.096,-.199,.079-.01*i)],4),.011,.004,7)
    if j in (9,13):
        for d in (-1,1):
            tube(s,k,[(d*.094+.079*sin(a),-.269+.062*abs(.694*d+.349*sin(a)),.25+.065*cos(a)) for a in circle(0,tau,28)],.009,7)
            tube(s,k,[(d*.171,-.207,.247),(d*.214,-.131,.249),(d*.231,.048,.261)],.009,6)
        rod(s,k,(-.021,-.227,.259),(.021,-.227,.259),.009,6)
    if j==2:
        oval(s,k,(0,-.204,.367),(.244,.184,.047),23,9)
        contours(s,k,[(.339,0,0,.208,.243),(.409,0,0,.226,.254),(.459,0,0,.219,.238),
            (.53,0,-.006,.311,.349),(.569,0,-.049,.329,.324),(.616,0,-.041,.273,.311),
            (.675,0,-.011,.144,.218)],32,4)
        for dz in (0,.039):
            tube(s,k,[(.224*sin(a),-.269*cos(a),.417+dz+.018*cos(2*a)) for a in circle(-1.37,1.37,28)],.016,7)
        oval(s,k,(0,-.338,.547),(.061,.021,.068),11,6)
        for u in (-1,1):
            oval(s,k,(u*.072,-.346,.553),(.071,.016,.024),10,6)
    if j==10:
        oval(s,k,(0,.058,.384),(.207,.219,.187),24,13)
        for i in range(13):
            a=.133+i*.144
            for b in circle(0,tau,32):
                p=(.203*sin(a)*sin(b),.058-.227*sin(a)*cos(b),.406+.192*cos(a))
                if p[1]>-.074 or p[2]>.413:oval(s,k,p,(.024,.021,.019),6,4)
    shrink(s,at,.451,.439,.441 if j==2 else .465)
    swing(s,at,(.147,.267,.144,.11,.115,.102,-.029,.121,.107,.076,.199,.065,.061,.066)[j])
    spin_at(s,at,angle,x,y,z)

def rotunda_boot(s,k,j,d):
    span,fore,back,step=museum_cases()[j][-2]
    x=d*span
    y=fore if d<0 else back
    twist=d*step*(.687 if d<0 else 1)
    n=len(s["v"])
    # Broad instep, sole and welt. One heel is lifted on the walking figure.
    detail_rows(s,k,[(.003,0,-.054,.076,.155),(.027,0,-.058,.081,.163),
         (.033,0,-.063,.078,.162),(.052,0,-.06,.074,.157),
         (.071,0,-.058,.067,.151),(.101,0,-.024,.065,.096),
         (.142,0,.003,.052,.072)],24)
    tube(s,k,[(.079*sin(a),-.058-.161*cos(a),.029+.006*cos(2*a))
              for a in circle(0,tau,31)],.004,6)
    box(s,k,(0,.04,.027),(.121,.114,.054),bevel=.016)
    if j in (0,7):
        quad(s,k,0,.084,.137,.085,.028,.046,.008)
        for t in (-1,1):
            quad(s,k,.037*t,.088,.148,.007,.032,.034)
    elif j not in (5,6):
        for i in range(4):
            t=.075+i*.009
            tube(s,k,[(-.047,-.146+i*.018,t),(-.013,-.164+i*.022,t+.01),(.053,-.139+i*.021,t)],.004,6)
    if j==9 and d>0:
        swing(s,n,-.338)
        shrink(s,n,1,1,1,0,0,.058)
    spin_at(s,n,twist,x,y)
    boot=j in (5,6)
    civil=j in (0,7)
    bend=.086 if j==9 or j==1 or j==7 else .022
    knee_y=.683*y-.039-d*bend
    knee_x=x*.842+.006*j-.029
    h=.624 if j==5 else .571 if boot else .139 if civil else .094
    if boot or civil:
        p=[(.078,x,y,.061,.083),(.155,x,y,.063,.071),(.214,x,y,.067,.069),
           (.342,.772*x+.228*knee_x,y*.641+knee_y*.36,.079,.083),
           (.432,.38*x+.62*knee_x,knee_y+.022,.076,.092),
           (.536,knee_x,knee_y,.071,.076),(.671,knee_x,knee_y+.021,.087,.093)]
        if boot:
            p=p[:-1]+[(h-.015,knee_x,knee_y,.094,.089),(h+.008,knee_x,knee_y,.103,.098),
                 (h+.023,knee_x,knee_y,.093,.099)]
            for z in (.208,.242,h):
                u,v=(knee_x,knee_y) if z==h else (x,y)
                tube(s,k,[(u+(.101 if z==h else .073)*sin(a),v-(.097 if z==h else .078)*cos(a),
                           z+.009*cos(2*a)) for a in circle(0,tau,27)],.009,6)
        detail_rows(s,k,p,22,.003)
    if not boot and not civil:
        trousers=[(.079+(.05 if j==9 and d>0 else 0),x,y-.02,.089,.108),
                 (.151+(.039 if j==9 and d>0 else 0),x,y,.096,.109),
                 (.179+.034*step,x,y+.012,.09,.1),(.234,x,y-.017,.091,.106),
                 (.48,knee_x,.76*knee_y+.24*y,.097,.113)]
    else:
        trousers=[(.573 if civil else h-.022,knee_x,knee_y,.074,.082),
                  (.601 if civil else h+.039,knee_x,knee_y,.091,.104)]
    trousers.extend([(.658,knee_x,knee_y,.094,.111),(.799,knee_x*.873,knee_y*.567,.105,.127),
         (.91,d*.094,-.006,.113,.142),(1.087,d*.085,.01,.115,.132)])
    detail_rows(s,k,trousers,23,.004)
    if not boot and not civil:
        tube(s,k,[(u,v-b,z+.012) for z,u,v,a,b in curve(trousers,4)],.004,6)
        for l in (0,1):
            tube(s,k,[(x+.088*sin(a),y-.117*cos(a),.132+.051*l+.035*sin(a+.89*l))
                      for a in circle(-1.33,1.28,17)],[.003+.012*sin(t) for t in circle(0,pi,17)],7)
    if j==5:
        for v in range(5):
            tube(s,k,[(x+.069*sin(a),y-.08*cos(a),.125+v*.063+.02*cos(a+v))
                      for a in circle(-1.41,1.34,17)],.012,7)

def tailored_limb(s,k,j,d):
    part=museum_cases()[j]
    start=torso_frame(j,1.562)
    a=(start[0]+.227*d,start[1],1.569)
    q=part[-1][(d+1)//2]
    b=tuple(q[:3])
    c=tuple(q[3:])
    def blend(x,y,r):
        return tuple(u*(1-r)+v*r for u,v in zip(x,y))
    path=curve([a,blend(a,b,.219),blend(a,b,.768),b,blend(b,c,.17),blend(b,c,.59),blend(b,c,.983)],4)
    r=[p[0] for p in curve([(.084,),(.092,),(.081,),(.078,),(.075,),(.069,),(.054,)],4)]
    # Round the sleeve end into the pad before folding it into the chest.
    armcap=blend(a,b,.052)
    oval(s,k,armcap,(.086,.09,.091),21,10)
    oval(s,k,blend((start[0],start[1],1.613),armcap,.717),(.102,.091,.062),18,9)
    for i in range(5):
        u=.023*(i-2)
        p=curve([(start[0]+.096*d,start[1]-.058+u,1.613),
             (a[0]-.072*d,a[1]-.056+u,1.622+.219*u),
             (a[0],a[1]-.059+u*.676,1.614+.341*u),
             (a[0]+.054*d,a[1]-.051+u*.532,1.551+.213*u)],4)
        tube(s,k,p,.009,7)
    tube(s,k,path,r,17)
    for u,v in ((.217,.068),(.69,.066),(.891,.059),(.91,.056)):
        tube(s,k,[blend(b,c,u),blend(b,c,u+.04)],v+.008,15)
    for i in range(4):
        t=i*.036+.619
        p=blend(b,c,t)
        oval(s,k,(p[0]+.055*d,p[1]-.029,p[2]),(.012,.011,.012),9,5)
    for i in range(3):
        f=.179+.131*i
        p=blend(b,a,f)
        tube(s,k,[(p[0]+.077*sin(t),p[1]-.075*cos(t),p[2]+.019*cos(t+1.8*i)) for t in circle(-1.001,1.547,11)],
               [.004+.006*sin(t) for t in circle(0,pi,11)],7)
    end=Vector(c)
    t=(end-Vector(b)).normalized()
    # The palms can turn independently of the slope of the forearm.
    if j in (5,0,8) and d==1:t=Vector((-.146,-.786,-.383)).normalized()
    if j==0 and d<0:t=Vector((-.511,-.199,-.825)).normalized()
    p=t.cross(Vector((0,-1,.04))).normalized()
    w=p.cross(t)
    m=end+t*.039
    tube(s,k,[end-t*.027,m,m+t*.049],[.044,.053,.044],13)
    for i in range(4):
        v=m+(i-1.5)*.022*p
        r=(.079,.09,.087,.068)[i]
        length=.606 if j in (1,5,8,0,7) else .911
        a=v+t*(r+.04)
        t2=a-w*.033+t*.023*length
        tube(s,k,[v+t*.014,v+t*(.046+.009*i),a-.014*w,t2,t2-w*.022+t*.004],
             [.015,.014,.013,.011,.009],8)
        oval(s,k,t2-w*.022+t*.004,(.009,.009,.011),8,5)
    tube(s,k,[m-t*.017,m-p*d*.044-w*.017,m-p*d*.059-w*.05+t*.041,m-p*d*.043-w*.058+t*.076],
         [.03,.023,.018,.013],9)
    return (m,t)

def tailored_coat(s,k,j):
    dx,dy=coat_offset(j,1)
    def level(z,w,d):
        x,y,_=torso_frame(j,max(1.04,z))
        return (z,x,y,w,d)
    historic=j in (0,6,7)
    longskirt=j in (1,4,5)
    skirt=(.925,.621,1.089,.877,.666,.671,1.021,.908,.88,.896)[j]
    q=(.948,.868,1.036,1.043,1.058,1.082,.949,.91,1,1.146)[j]
    profiles=[level(skirt,.231,.165),level(skirt+.028,.23,.167)]
    if longskirt:profiles+=[level(.913,.223,.156)]
    if j!=2:profiles+=[level(1.09,.217,.149)]
    profiles.extend([level(1.147,.186*q,.145),level(1.267,.19*q,.148),
                   level(1.391,.219*q,.164),level(1.522,.246*q,.154),
                   level(1.567,.249*q,.121),level(1.604,.207*q,.11),
                   level(1.653,.089,.084)])
    detail_rows(s,k,profiles,44,.0068)
    if j in (0,1,7):
        for side in (-1,1):
            rows=[]
            for a in circle(0,1,17):
                z=.63+.563*a
                x,y,_=torso_frame(j,max(1.045,z))
                rows.append([(x+side*.238*cos(t)*(1.143-.295*a)+.003*cos(t*13),
                    y+.188*sin(t)+.013*sin(t*19),z+.032*cos(2*t)) for t in circle(-1.017*a,1.534,23)])
            loft(s,k,[v[::side] for v in rows],False)
            loft(s,k,[[(x*.982,y-.016,z) for x,y,z in v[::-side]] for v in rows],False)
            tube(s,k,[p[0] for p in rows],.009,6)
    if j in (1,4,5,6):
        for u in (-1,1):
            for i in range(4):
                tube(s,k,[(u*(.038+.045*i),-.167+.014*i+.011*sin(t*16+i),t)
                          for t in circle(skirt,1.007,13)],.007,6)
    for side in (-1,1):
        # Notched lapel, folded collar, vent and pocket.
        pts=[(-.012,1.225,.169),(.136,1.469,.137),(.102,1.484,.147),(.154,1.506,.121),
             (.077,1.643,.089),(.062,1.586,.138),(.012,1.342,.177)]
        strip=[]
        for u,z,d in pts:
            x,y,h=torso_frame(j,z)
            strip.append((x+u*side,y-d-.007,h))
        m=tuple(sum(a)/len(a) for a in zip(*strip))
        for a,b in zip(strip,strip[1:]+strip[:1]):
            solid(s,k,[m,a,b][::side])
            rod(s,k,a,b,.009,7)
        p=torso_frame(j,1.172)
        if not historic and not longskirt:
            tube(s,k,[(p[0]+side*u,p[1]-.172+u*.469,p[2]-.05-.17*u) for u in (.099,.164,.191,.218)],.011,7)
        tube(s,k,curve([(dx+side*.019,dy-.136,1.563),(dx+side*.063,dy-.127,1.62),
                (dx+side*.096,dy-.064,1.68),(dx+side*.084,dy+.044,1.674),
                (dx+side*.011,dy+.117,1.609)],3),.018,8)
    if j in (1,4,5,6,7,0):
        for d in (-1,1):
            oval(s,k,(dx+d*.046,dy-.122,1.611),(.051,.028,.037),11,7)
        oval(s,k,(dx,dy-.139,1.61),(.024,.036,.031),12,7)
    else:
        cx,cy,_=torso_frame(j,1.297)
        oval(s,k,(dx,dy-.135,1.609),(.026,.029,.031),12,8)
        tube(s,k,[(dx,dy-.14,1.604),(dx,dy-.163,1.545),((cx+dx)/2,(cy+dy)/2-.181,1.427),
                   (cx,cy-.17,1.301)],[.015,.018,.027,.006],9)
    placket=[]
    for i in range(9):
        z=1.491-.058*i
        x,y,_=torso_frame(j,z)
        r=1 if j not in (0,5,6,9) else 2
        for d in range(r):
            b=(d*2-1)*.063 if r>1 else -.001
            y0=y-(.167 if z>1.239 else .157)+.011*(r-1)
            if z>skirt and (i>=3 or historic or j==5):
                oval(s,k,(x+b,y0,z),(.013,.018,.013),9,5)
            if j==6 and i<7:
                for a in (-1,1):
                    tube(s,k,[(x,y0,z),(x+a*.068,y0+.008,z-.006),(x+a*.136,y0+.042,z+.001)],.009,7)
        placket.append((x,y-.157,z))
    if j!=2:tube(s,k,placket[3:],.006,7)
    if j in (2,5,6,0):
        for z in (1.136,1.184):
            x,y,_=torso_frame(j,z)
            tube(s,k,[(x+.209*q*sin(t),y-.163*cos(t),z-.01*cos(t+.981)) for t in circle(0,tau,31)],.012,8)
        quad(s,k,0,1.157,.168,.072,.061,.014,.004)
    if j in (2,0,6,5):
        for d in (-1,1):
            x=dx+.205*d
            box(s,k,(x,dy,1.621),(.144,.137,.025),bevel=.01)
            for p in range(5):
                five(s,k,dx+d*(.201+(p-2)*.02),.074-dy,1.623,.009)
        if j==2:
            for i in range(3):
                quad(s,k,.109+dx,1.473+.023*i,.167-dy,.096,.017,.016)
                quad(s,k,-.109+dx,1.423+.023*i,.154-dy,.119,.015,.008)
    for d in (-1,1):
        for i in range(3):
            s0=1.154+i*.056+.034*sin(j+1.254*i+d)
            dx0,dy0,_=torso_frame(j,s0)
            track=[(dx0+d*(.048+.14*q),dy0-.142+.071*q**2,
                s0+.021*sin(q*3.141+i*.741)+.024*q) for q in circle(0,1,14)]
            tube(s,k,track,[.001+.006*sin(t) for t in circle(0,pi,14)],7)
    # Coat collar and neck remain one continuous stone surface.
    rod(s,k,(dx,dy,1.549),(dx,dy-.016,1.803),.088,18)
    carved_bust(s,k,j,dx,dy-.023,1.721,museum_cases()[j][9])

def greatcoat(s,k,j,x,y,z,w,h,b):
    # Gathered cape hanging on the outside of an elbow.
    profile=[]
    for t in circle(0,1,31):
        u=x+w*.106*sin(t*pi)
        v=y+.107*sin(4*t)+.063*sin(6*t)
        radius=w*(1+.077*cos(4*t)-.417*t**7)
        profile.append((z+t*h,u,v,radius,radius*.711,.047*b,.083*b))
    folded_robe(s,k,profile,7,1.557,59)
    for j0 in range(7):
        pts=[]
        for t in circle(0,1,23):
            a=-1.252+j0*.442+.293*sin(t*4+2*j0)
            radius=w*(1+.077*cos(4*t)-.417*t**7)
            u=x+radius*sin(a)+w*.106*sin(t*pi)
            p=y+.107*sin(4*t)+.063*sin(6*t)-radius*.756*cos(a)
            pts.append((u,p,z+h*t))
        tube(s,k,pts,[.006+.018*sin(t) for t in circle(0,pi,23)],7)

def folded_paper(s,k,at,w,h,a):
    n=len(s["v"])
    for i in range(4):
        box(s,k,(.006*i,.006*i,-h/2), (w,.008,h),bevel=.002)
    rod(s,k,(w/2,0,-h),(w/2,.003,.004),.015,12)
    for i in range(14):
        quad(s,k,0,-.036-.018*i,.005,w*(.64+.144*cos(i)),.003,.005)
    swing(s,n,a)
    spin_at(s,n,-.033,*at)

def exhibit_props(s,k,j):
    if j==0:
        # Thirteen rods under the left arm. A walking stick and plough.
        for i in range(13):
            x=.403+.137*sin(tau*i/13)
            y=.039+.137*cos(tau*i/13)
            rod(s,k,(x,y,.036),(x,y,1.367),.032,9)
        for h in (.126,.256,1.039,1.267):ring(s,k,.166,h,.014,38,7,(.403,.039,0))
        rod(s,k,(.487,.113,.048),(.665,.12,1.19),.042,9)
        tube(s,k,curve([(.574,.156,1.097),(.701,.14,1.183),(.557,.129,1.212)],8),.018,9)
        rod(s,k,(-.52,-.107,1.139),(-.368,-.037,.008),.017,11)
        oval(s,k,(-.514,-.118,1.091),(.042,.034,.047),15,9)
        greatcoat(s,k,j,.412,.011,1.072,.159,.47,.49)
        tube(s,k,curve([(-.31,.169,.146),(-.161,.101,.14),(.241,.188,.101),
                      (.397,.249,.477)],7),.051,9)
        beam(s,k,(-.338,.077,.041),(-.281,.203,.244),.133,.088)
        for i in range(7):
            t=i*.051
            tube(s,k,[(-.131,-.142,1.114+t),(0,-.176,1.079+t),(.109,-.15,1.131+t)],.011,7)
    elif j==1:
        greatcoat(s,k,j,.319,-.097,.082,.117,1.162,.661)
        greatcoat(s,k,j,-.352,-.121,.616,.118,.573,.531)
        for i in range(7):
            p=curve([(-.194+.021*i,.049,1.594),(-.334-.01*i,.065,1.43),
                  (-.347-.008*i,-.128,1.228),(-.348-.007*i,-.301,1.103),
                  (-.319-.007*i,-.267,.712-.041*i)],5)
            tube(s,k,p,.033,8)
        rolled=Vector((-.389,-.404,1.049))
        end=rolled+Vector((-.089,-.036,-.32))
        tube(s,k,[rolled,end],[.041,.036],20)
        for x in (.069,.887):
            a=rolled.lerp(end,x)
            b=rolled.lerp(end,x+.061)
            tube(s,k,[a,b],.043,18)
        folded_paper(s,k,(-.432,-.422,1.021),.111,.271,-.232)
    elif j==3:
        n=len(s["v"])
        folded_paper(s,k,(0,0,0),.21,.295,.091)
        spin_at(s,n,1.269,.347,-.14,1.144)
    elif j==4:
        for t,w in ((.036,.271),(.087,.227),(.941,.239),(.983,.264)):
            box(s,k,(.372,.022,t),(w,w*.875,.054),bevel=.011)
        box(s,k,(.372,.022,.496),(.201,.163,.927),bevel=.028)
        folded_paper(s,k,(.406,-.133,.973),.229,.179,-.721)
        folded_paper(s,k,(.361,.012,1.008),.204,.243,1.493)
        rod(s,k,(.451,.109,.041),(.451,.117,.937),.076,12)
    elif j==5:
        greatcoat(s,k,j,.338,.059,.414,.126,.859,.683)
        rod(s,k,(.327,.056,.127),(.387,-.192,1.142),.027,12)
        ring(s,k,.076,1.081,.014,19,7,(.369,-.178,0))
        tube(s,k,[(.334,-.248,1.091),(.361,-.285,1.171),(.379,-.24,1.276),
                  (.386,-.179,1.108)],.016,9)
        contours(s,k,[(.009,-.23,.154,.121,.118),(.13,-.229,.154,.093,.108),
               (.379,-.206,.13,.069,.091),(.571,-.266,.119,.068,.076)],16,4)
        rod(s,k,(-.194,.12,.217),(-.074,.093,.447),.046,8)
    elif j==6:
        rows=[]
        for t in circle(0,1,36):
            span=1.729+t*.687
            row=[]
            for a in circle(-span,span,51):
                r=.515-.182*t+.033*ripple(13*a+2*t)
                row.append((r*sin(a)-.015*t,.076+r*.682*cos(a),
                      .263+1.355*t+.057*sin(3*a)+.016*sin(9*a)))
            rows.append(row)
        loft(s,k,[r[::-1] for r in rows],False)
        loft(s,k,[[(x,y-.019,z-.019) for x,y,z in r] for r in rows],False)
        for p in (rows[0],rows[-1],[q[0] for q in rows],[q[-1] for q in rows]):tube(s,k,p,.018,8)
        for side in (-1,1):
            rod(s,k,(.23*side,.063,1.28),(.211*side,.128,1.595),.089,13)
    elif j==7:
        for i in range(2):
            box(s,k,(.122*i,.13,.066+.074*i),(.312,.171,.079),az=.18-.294*i,bevel=.013)
        tube(s,k,[(.137,-.283,1.481),(.182,-.351,1.443),(.214,-.329,1.418)],.007,9)
        spear_leaf(s,k,(.171,-.336,1.474),(.048,-.34,1.677),.023,9)
        rows=[]
        for row in circle(0,1,33):
            a=1.067+.063*sin(row*7)
            v=.282+.112*row
            rows.append([(v+(p-.5)*.319,-.227+.104*sin(row*8-.941)+.073*p,
                      a-row*.899+.053*cos(p*4.621)) for p in circle(0,1,12)])
        loft(s,k,[q[::-1] for q in rows],False)
        loft(s,k,[[(u,v+.028,h) for u,v,h in p] for p in rows],False)
        for i in range(25):
            x=rows[i+1][2:9]
            tube(s,k,[(u,v-.003,z) for u,v,z in x],.005,6)
        for p in (rows[0],rows[-1]):tube(s,k,p,.024,9)
        tube(s,k,[(.331,-.178,1.043),(.403,-.246,.983),(.433,-.276,.924)],.052,12)
    elif j==8:
        base=len(s["v"])
        for h,w,b in ((.041,.262,.082),(.133,.239,.097),(.542,.193,.781),(.934,.216,.073),
                     (.986,.254,.036)):
            box(s,k,(.351,-.121,h),(w,w,b),bevel=.01)
        vpath(s,k,[(.361,.373),(.352,.603),(.34,.743)],.224,.013,9)
        for i in range(7):
            a=1.081*i
            taper(s,k,[(.351,-.231,.719),(.366+.036*sin(a),-.236,.786),
                       (.351+.059*sin(a),-.237,.814+.047*cos(a))],.016,.002,7)
        shrink(s,base,1,1,1,-.114,0,0)

def exhibit_base(s,j):
    name,k,c,a,h,top,w,dx,dy,turn,skew,feet,arms=museum_cases()[j]
    depth=.771 if j!=0 else .924
    # Profiles and stone courses vary by exhibit.
    if j==7 or j==1:
        plan=((0,.144,1.119,"rossa" if j==1 else "black-marble"),
            (.144,.228,1.096,"granite"),(.228,.387,1.064,"georgia"),(.387,.44,1.041,"white"),
            (.44,.494,.934,"tan"),(.494,.714,.91,"white"),(.714,.754,.947,"rock"),
            (.754,.832,1.014,"white"),(.832,.859,1.067,"rock"),(.859,1,.841,k))
    elif j in (2,3,9):
        plan=((0,.076,1.036,"oiled"),(.076,.112,.976,c),(.112,.87,.931,c),
            (.87,.903,.854,k),(.903,1,.71,k))
    elif j==0:
        plan=((0,.069,1.15,"rock"),(.069,.091,1.076,"white"),(.091,.873,.972,c),
            (.873,.889,.984,c),(.889,1,.923,k))
    else:
        plan=((0,.089,1.119,c),(.089,.16,1.05,c),(.16,.207,1.047,"rock"),
            (.207,.259,.948,c),(.259,.721,.864,c),(.721,.791,.949,c),
            (.791,.809,1.039,"white"),(.809,.882,1.069,c),(.882,1,.846,k))
    for low,up,d,g in plan:
        box(s,g,(0,0,top*(low+up)/2),(d*w,d*depth,(up-low)*top),bevel=.011 if g!=k else .006)
    y=.5*next(d*depth for low,up,d,g in plan if low<.573<up)
    letter="applique" if j in (2,3,9) else "granite" if j!=5 else "bronze"
    h0=top*.552
    if j==5:
        quad(s,"gunmetal",0,h0,y+.009,.312,.487,.026,.007)
        for sign in (-1,1):
            for d in (-1,1):
                path=[(sign*(.084+.297*t),-y-.032,h0+d*(.078+.244*t-.113*t*(1-t))) for t in circle(0,1,15)]
                tube(s,"gunmetal",path,.011,7)
                for i,p in enumerate(path[:-1]):
                    if i<3 or i%2==0:continue
                    x0,y0,z0=p
                    for u in (-1,1):
                        spear_leaf(s,"gunmetal",p,(x0+.046*sign*(1-u*.9),y0-.013,z0+d*.046*(1+u*.9)),.017,6)
        small_letter(s,"GRANT",0,y+.037,h0,.214,.05,"applique")
    else:
        if j in (2,3,8,9,1,7):
            q=.33*w
            t=.198*top
            chain=[(-q+.043,-t),(q-.043,-t),(q,-t+.051),(q,t-.051),
                (q-.043,t),(-q+.043,t),(-q,t-.051),(-q,-t+.051),(-q+.043,-t)]
            if j in (1,7):chain=[(p,v*.549) for p,v in chain]
            vpath(s,letter,[(p,h0+v) for p,v in chain],y+.002,.005,6)
        text=("WASHINGTON","LINCOLN","KANSAS","GERALD R FORD","GARFIELD",
              "GRANT","ANDREW JACKSON","JEFFERSON","REAGAN","TRUMAN")[j]
        small_letter(s,text,0,y+.004,h0+.041 if j not in (1,7) else h0+.002,
              min(.553*w,.066*len(text)),.041 if len(text)>10 else .052,letter)
        for i in range(4 if j not in (1,7) else 2):
            for p in range(3):
                quad(s,letter,(p-1)*.095,h0-.031-.022*i,y+.002,.074+.012*cos(i+4.*p),.007,.005)

def bronze_bust(s):
    # 36 inch bronze on a 66 inch tapered Belgian marble support.
    top=66*FT/12
    for low,up,r,b in ((0,.091,.546,.546),(.091,top,.528,.399)):
        loft(s,"black-marble",[[ (i*d,l*d*.787,z) for i,l in ((-1,-1),(1,-1),(1,1),(-1,1))]
             for z,d in ((low,r),(up,b))],smooth=False,caps=True)
    small_letter(s,"MARTIN LUTHER KING JR",0,.354,1.156,.731,.036,"applique")
    n=len(s["v"])
    detail_rows(s,"gunmetal",[(0,0,0,.388,.253),(.107,0,0,.374,.216),
        (.351,0,.003,.337,.182),(.43,0,.011,.306,.162),(.493,0,.021,.192,.138),
        (.547,0,.014,.094,.111),(.657,0,.007,.11,.106)],39,.004)
    for side in (-1,1):
        vpath(s,"gunmetal",[(0,.036),(.192*side,.333),(.124*side,.364),(.199*side,.384),
            (.073*side,.518)],.159,.014,8)
    oval(s,"gunmetal",(0,-.154,.443),(.031,.033,.039),13,6)
    tube(s,"gunmetal",[(0,-.164,.45),(0,-.192,.333),(0,-.214,.245),(0,-.22,.142)],
            [.016,.024,.036,.01],9)
    center=len(s["v"])
    carved_bust(s,"gunmetal",10,0,0,0,.009)
    shrink(s,center,1.344,1.33,1.308,0,-.021,.55)
    high=max(t for u,v,t in s["v"][n:])
    shrink(s,n,1,1,36*FT/12/high,0,0,top)

def suffrage(s):
    # Contrasting rough block, finished rail and three individually turned busts.
    box(s,"georgia",(0,0,.116),(1.887,1.231,.231),bevel=.017)
    box(s,"rock",(0,0,.27),(1.773,1.151,.092),bevel=.011)
    strata=[]
    for j in range(16):
        p=[]
        for i in range(44):
            a=i*tau/44
            x=sin(a)
            y=-cos(a)
            w=.776-.036*cos(.355*j)+.062*cos(81.54*j+41.343*i)
            h=.282+j*.068+.099*min(j/6,1)*sin(4*a+j*.286)+.324*max(0,y)**2*(j/15)**3
            p.append((w*x/max(.021,abs(x))**.612,.63*w*y/max(.021,abs(y))**.673,h))
        strata.append(p)
    loft(s,"rock",strata,smooth=False,caps=True)
    box(s,"white",(0,-.451,1.187),(1.349,.139,.239),bevel=.027)
    patch=[]
    for r in range(11):
        row=[]
        for t in range(26):
            x=-.697+t*.055
            spread=abs(x)
            l=sin(13.87*r+71.141*t)
            v=cos(27.737*r+t*72.41)
            q=r/10
            row.append((x+.018*v,-.429+.703*q+.034*l,
                1.223+.104*q+.094*spread+.036*v+.087*l*spread))
        patch.append(row)
    loft(s,"rock",patch,False,False)
    for i,(x,y,z,r,a) in enumerate(((-.433,-.126,1.629,1.077,.537),(.027,-.038,1.712,1.043,.949),(.468,-.167,1.529,1.021,.197))):
        n=len(s["v"])
        detail_rows(s,"white",[(-.378,0,-.038,.308,.191),(-.134,0,.019,.241,.132),
                    (-.037,0,.024,.132,.102),(.067,0,.026,.107,.081)],24,.005)
        carved_bust(s,"white",11+i,0,0,0,.121*i)
        for j in range(4):
            vpath(s,"white",[(-.142,-.077-.047*j),(.008,-.127-.046*j),(.121,-.074-.036*j)],.134,.016,8)
        shrink(s,n,r,r,r)
        spin_at(s,n,a,x,y,z)
    # Unfinished rough stone behind Mott. The exhibition label stands
    # ahead of the monument, clear of the letters in the stone rail.
    contours(s,"rock",[(1.27,-.456,.139,.363,.36),(1.58,-.441,.214,.277,.247),
                   (1.771,-.489,.256,.181,.173),(1.962,-.417,.239,.117,.126),
                   (2.02,-.424,.211,.047,.054)],17,3)
    shrink(s,0,.791,.833,1)
    box(s,"mahogany",(0,-.609,.45),(.463,.045,.321),bevel=.021)
    box(s,"sign",(0,-.632,.45),(.431,.01,.294))
    for i in range(7):
        quad(s,"tan",0,.523-i*.023,.641,.351-.053*sin(i),.011,.005)

def portrait_figure(study,j):
    name,k,c,a,h,top,w,dx,dy,turn,skew,feet,arms=museum_cases()[j]
    s=skin()
    for d in (-1,1):
        rotunda_boot(s,k,j,d)
        tailored_limb(s,k,j,d)
    tailored_coat(s,k,j)
    unit=h/max(p[2] for p in s["v"])
    spin_at(s,0,skew)
    shrink(s,0,unit,unit,unit,0,R-.984,FIRST+top)
    finish(s,"rotunda-"+name,study,az=a,scale_module=unit)

def attributes_and_base(study,j):
    name,k,c,a,h,top,w,dx,dy,turn,skew,feet,arms=museum_cases()[j]
    unit=next(o["scale_module"] for o in study.children if o["part"]=="rotunda-"+name)
    s=skin()
    exhibit_base(s,j)
    n=len(s["v"])
    exhibit_props(s,k,j)
    spin_at(s,n,skew)
    shrink(s,n,unit,unit,unit,0,0,top)
    spin_at(s,0,0,0,R-.984,FIRST)
    finish(s,"pedestal-"+name,study,az=a)

def portrait_group(study,j):
    s=skin()
    if j==10:bronze_bust(s)
    else:suffrage(s)
    spin_at(s,0,0,0,R-(1.716 if j==11 else 1.153),FIRST)
    finish(s,"rotunda-"+museum_cases()[j][0],study,az=museum_cases()[j][3])

# Assembly: massing
def massing(root):
    # The ring wall is open to daylight. Four solid blocks surround the
    # cylinder. No cabin or hidden office floor can cross the Rotunda.
    s=skin()
    rect(s,"block",-OX+.24,-WEST+.27,E-.13,OX-.24,EAST-.31,FIRST-.23)
    rect(s,"block",-OLD+.23,-WFACE+.34,E-.13,OLD-.23,-WEST+1,FIRST-.23)
    rect(s,"rock",-ARM,-WEST+.32,FIRST-.23,ARM,-BLOCK,FASCIA-.12)
    rect(s,"rock",-ARM,BLOCK,FIRST-.23,ARM,EAST-.395,FASCIA-.12)
    annulus(s,"jamb",R+.345,16.04,FIRST-.31,FASCIA+.02,216)
    # Fill external corners of the square around the Rotunda.
    for j in range(4):
        a,b=-pi/4+j*pi/2,pi/4+j*pi/2
        pts=[radial(t,R+.39,0)[:2] for t in circle(a,b,54)]
        frame=[radial(t,(BLOCK+.32)/cos(t-j*pi/2),0)[:2] for t in (a,b)]
        panel(s,"rock",frame+pts[::-1],FIRST-.08,FASCIA)
    finish(s,"centre-block",root)
    s=skin()
    rect(s,"rock",BLOCK,-WEST+.42,FIRST-.24,OX-.43,EAST-.44,FASCIA-.29)
    rect(s,"rock",OLD-.251,-WEST+.41,E+.111,OX-.42,EAST-.43,FIRST+.1)
    rect(s,"block",OX-.42,-7.72,E-.13,WALL+.32,17.67,FASCIA-.916)
    pair_mesh(root,s,"old-wings")
    s=skin()
    rect(s,"wash",-OLD+.401,-WFACE+.382,FIRST-.23,OLD-.401,-WEST+.49,FASCIA-.231)
    rect(s,"block",-15.49,-WCOL-.24,E-.161,15.49,-WFACE+.38,FIRST-.13)
    finish(s,"west-projection",root)
    s=skin()
    rect(s,"block",-WX+.34,-WY+.35,E-.175,WX-.34,WY-.35,FASCIA-.21)
    pair_mesh(root,s,"walter-extension",X)
    s=skin()
    for dx,dy,w,d in ((0,WCOL-1.449,2*BLOCK,4.512),(0,-EPORCH+1.884,49.48,5.312),
                         (0,-ECOL+1.36,24.25,4.598)):
        quad(s,"terrace",dx,FIRST-.124,dy,w,.248,d,.03)
    finish(s,"central-portico-floors",root)
    s=skin()
    for dx,dy,w,d in ((0,WINGCOL-1.265,32.258,4.393),(0,-WINGCOL+1.224,2*WX-.05,4.293),
                      (0,-WINGOUT+1.596,23.694,5.022),((WX+WEND-X)*.5,0,WEND-X-WX+1.862,37.027)):
        quad(s,"terrace",dx,FIRST-.117,dy,w,.234,d,.033)
    for y in (9.75,-19.589):
        quad(s,"terrace",BRIDGE-X,FIRST-.154,y,LINK+.224, .308,4.914)
    pair_mesh(root,s,"marble-portico-floors",X)

# Assembly: podium
def podium(root):
    # Sectioned display base follows the site. Its western fringe slopes
    # from the terrace corners towards the fountain court.
    s=skin()
    rect(s,"hill",-TERRACE+.295,-APRON,0,TERRACE-.295,78.244,E-.43)
    rect(s,"street",-TERRACE+.256,-APRON,E-.43,TERRACE-.256,78.25,E-.144)
    rect(s,"flag",-TERRACE,-APRON,E-.144,TERRACE,78.54,E-.023)
    rect(s,"block",-60.255,-ESPLANADE+1.006,0,60.255,-APRON+.44,E-.145)
    rect(s,"deck",-60.255,-ESPLANADE,E-.145,60.255,-APRON+.44,E-.012)
    rect(s,"drip",-TWIN,-MID+6.33,0,TWIN,-ESPLANADE+1.219,LAND-.211)
    rect(s,"hill",-EDGE-.28,-LOWER,0,EDGE+.28,-MID+7.014,FRONT-.128)
    rect(s,"terrace",-EDGE-.28,-LOWER,FRONT-.128,EDGE+.28,-MID+7.014,FRONT)
    rect(s,"flag",-EDGE-.28,-114.52,0,EDGE+.28,-LIP+.13,.042)
    for d in (-1,1):
        rect(s,"stone",min(d*TWIN,d*60.255),-ESPLANADE,0,
             max(d*TWIN,d*60.255),-ESPLANADE+1.243,E-.144)
    finish(s,"plaza-section",root,display_layer="ground")
    s=skin()
    for j in range(2):
        lo,hi=(EDGE+.28,60.255) if not j else (60.255,TERRACE)
        seq=[(ESPLANADE,4.29),(MID,2.066),(LOWER,FRONT),(114.52,.203)]
        if j:seq.insert(0,(APRON,8.14))
        for (a,b),(u,v) in zip(seq,seq[1:]):
            loop=[(-u,0),(-a,0),(-a,b-.145),(-u,v-.145)]
            n=len(s["v"])
            facade(s,"hill",loop,lo,hi)
            facade(s,"grass",loop[2:]+[(-u,v),(-a,b)],lo,hi)
            spin_at(s,n,pi/2)
    pair_mesh(root,s,"terrace-bank",display_layer="ground")

# Assembly: orders
def orders(root):
    h=CAP-ORDER
    m=skin()
    classical(m,h)
    u=skin()
    classical(u,h,fluted=False)
    # The central portico has two banks of eight and four columns on
    # each flank. Each extension carries fourteen plus eight.
    blocks=skin()
    front=[]
    wings=[]
    west=[]
    ends=[]
    links=[]
    for y,L in ((ECOL,PORCH),(EPORCH,EASTERN)):
        for x in L:
            pedestal(blocks,x,y)
            front.append(station(x,y,FIRST+1.441,0,(1,1,(CAP-FIRST-1.441)/h)))
    for d in (-1,1):
        for y,L in ((WINGOUT,FACE),(WINGCOL,RANK)):
            for x in L:
                pedestal(blocks,d*X+x,y)
                wings.append(station(d*X+x,y,FIRST+1.441,0,(1,1,(CAP-FIRST-1.441)/h)))
        for x in JURY:west.append(station(d*X+x,-WINGCOL))
        for y in ENDCOL:ends.append(station(d*WEND,y,ORDER,pi/2))
        for x in ARCADE:
            for y in (-11.134,21.279):
                links.append(station(d*BRIDGE+x,y,ORDER,0,(1,1,(h-.914)/h)))
    # West colonnade and return porches stand on the continuous blocking.
    distribute(root,m,"central-order",front)
    distribute(root,m,"east-wing-columns",wings)
    distribute(root,m,"west-wing-columns",west)
    distribute(root,m,"end-order",ends)
    distribute(root,u,"recessed-links",links)
    distribute(root,u,"coupled-order",[station(x,-WCOL) for x in COUPLED])
    finish(blocks,"pedestals",root)

# Assembly: peristyle
def peristyle(root):
    s=skin()
    classical(s,(UP-BACK)/.902,True)
    distribute(root,s,"cast-iron-order",[station(*radial((j+.5)*tau/36,RC,BACK),
               (j+.5)*tau/36,(.916,.916,.902)) for j in range(36)])
    s=skin()
    classical(s,(LT-LB)/.483,True)
    distribute(root,s,"tholos-order",[station(*radial((j+.5)*tau/12,3.029,LB),
               (j+.5)*tau/12,(.521,.521,.483)) for j in range(12)])

# Assembly: rotunda_base
def rotunda_base(root):
    s=skin()
    corner_ring(s,"rock",8,R+.21,SIDE-.346,FASCIA-.331,SKIRT-FASCIA+.83)
    for r,z,h,k in ((SIDE-.344,.16,1.882,"georgia"),(SIDE-.183,1.954,.211,"fillet"),
                    (SIDE-.04,2.108,.198,"bled"),(SIDE+.118,2.301,.154,"white"),
                    (SIDE+.332,2.442,.241,"fillet"),(SIDE-.193,2.636,.144,"georgia")):
        corner_ring(s,k,8,R+.21,r,SKIRT+z,h)
    finish(s,"dome-octagon",root,display_layer="cast")
    s=skin()
    annulus(s,"iron-cream",R+.113,SIDE-.381,SKIRT+2.743,BACK-.18)
    for z,r,w,t,k in ((2.757,SIDE-.26,.182,.301,"iron-lip"),(3.235,SIDE-.342,.118,.154,"rib"),
                       (4.101,SIDE-.51,.103,.137,"dome-white"),(5.248,SIDE-.391,.078,.234,"iron-cream")):
        ledge(s,k,r,SKIRT+z,t,w)
    ledge(s,"iron-cream",SIDE-.492,BACK-1.06,.781,.403)
    annulus(s,"dome-white",R+.108,SIDE-.544,BACK-.37,BACK)
    annulus(s,"iron-grey",R+.091,16.389,BACK-.02,UP+.039)
    finish(s,"boilerplates",root,display_layer="cast")
    s=skin()
    annulus(s,"bracket",R+.072,19.212,UP,DECK)
    for r,z,t,w,k in ((19.213,0,.19,.239,"iron-lip"),(19.261,.176,.258,.211,"iron-cream"),
                       (19.267,.402,.231,.304,"iron-lip"),(19.244,.615,.508,.097,"rib"),
                       (19.323,1.154,.231,.275,"iron-cream"),(19.348,1.564,.253,.508,"rib"),
                       (19.413,1.787,.247,.637,"iron-cream")):
        ledge(s,k,r,UP+z,t,w)
    annulus(s,"dome-white",R+.17,20.068,DECK-.092,DECK)
    finish(s,"great-cornice",root,display_layer="cast")
    s=skin()
    annulus(s,"iron-cream",R+.052,15.004,DECK-.015,CROWN-.36,216)
    for z,r,w,h in ((0,15.68,.187,.138),(.138,15.473,.33,.193),
                    (.868,15.381,.282,.239),(1.066,15.414,.189,.108),
                    (6.578,15.335,.431,.134),(6.704,15.424,.263,.249),
                    (7.007,15.453,.638,.231),(7.795,15.56,.775,.491),
                    (8.253,15.633,.98,.337)):
        ledge(s,"iron-lip",r,DECK+z,h,w)
    annulus(s,"iron-grey",14.031,15.236,DECK+8.44,CROWN)
    ledge(s,"dome-white",15.389,DECK+8.508,.226,.91,14.028)
    ogee(s,"rib",15.359,CROWN-.902,.499,1.003)
    ledge(s,"iron-lip",15.728,CROWN-.424,.42,.917,14.053)
    annulus(s,"dome-white",13.817,16.572,CROWN-.087,CROWN+.075)
    finish(s,"clerestory",root,display_layer="cast")
    s=skin()
    # Smaller ledges above the second-storey corbels, behind the acorns.
    annulus(s,"iron-cream",13.452,14.384,CROWN+.04,SHELL-.06,216)
    for r,z,h,w in ((15.29,.046,.45,.238),(14.675,.365,.832,.208),
                    (14.253,1.158,.38,.504),(14.355,2.705,.314,.617),
                    (14.291,2.984,.376,.494),(14.212,3.311,.63,.216),
                    (14.171,3.904,.25,.456),(13.753,4.118,.921,.337)):
        ledge(s,"rib",r,CROWN+z,h,w,13.473)
    annulus(s,"iron-lip",13.479,14.087,SHELL-.112,SHELL+.193)
    finish(s,"acorn-belt",root,display_layer="cast")

# Assembly: cupola
def cupola(root):
    s=skin()
    for i in range(14):
        a,b=[SHELL+(BALCONY-SHELL)*t/14 for t in (i,i+1)]
        p=[(rcap(z)+.029*(b-z)/(b-a),z) for z in circle(a,b,6)]
        turn(s,"dome-white",p,288)
        turn(s,"plate-lap",[(p[0][0]-.05,a),(p[0][0],a),(p[0][0],a+.014)],288)
    turn(s,"iron-belly",[(rcap(z)-.14,z) for z in circle(BALCONY,SHELL,64)],216)
    finish(s,"iron-cupola",root,display_layer="cupola")
    s=skin()
    rows=[]
    for z in circle(SHELL,BALCONY,68):
        q=(z-SHELL)/(BALCONY-SHELL)
        w=.227-.118*q
        rows.append([radial(x*w/rcap(z),rcap(z)+b*(1-.362*q),z) for x,b in
                     ((-1,-.03),(-1,.131),(-.688,.186),(-.639,.255),(-.481,.29),
                      (.481,.29),(.639,.255),(.688,.186),(1,.131),(1,-.03))])
    loft(s,"rib",[row[::-1] for row in rows],caps=True)
    spin_at(s,0,pi/36)
    cyclic(root,s,"iron-ribs",36,layer="cupola")
    s=skin()
    ledge(s,"dome-white",4.71,BALCONY-.351,.381,.652,2.711)
    annulus(s,"iron-cream",2.731,3.09,BALCONY,LB-.59)
    prof=[(4.283,0),(4.277,.532),(4.148,.612),(4.051,.646),(3.967,.72),
          (3.967,.874),(4.08,.919),(4.092,1.002),(4.032,1.049),(3.621,1.317),
          (3.365,1.741),(3.246,2.039),(3.164,2.551),(3.196,2.708),(3.258,2.813),
          (3.45,2.823),(3.47,2.931),(3.55,3.011),(3.603,3.158),(3.728,3.195),
          (3.758,3.292),(3.931,3.338),(3.952,3.467),(3.878,3.539),(3.782,3.605),
          (3.634,3.722),(3.607,4.101),(3.669,4.263),(3.729,4.311),(3.718,4.473)]
    turn(s,"dome-white",[(r,BALCONY+q) for r,q in prof],144)
    ledge(s,"iron-lip",3.517,LB-.748,.29,.195,2.353)
    annulus(s,"iron-grey",1.671,3.66,LB-.67,LB+.037)
    annulus(s,"iron-belly",1.45,1.777,LB-.02,LT+.451)
    finish(s,"tholos-base",root,display_layer="lantern")
    s=skin()
    for r,z,h,w in ((3.331,0,.221,.284),(3.417,.209,.427,.108),
                    (3.444,.626,.296,.27),(3.577,.935,.278,.241)):
        ledge(s,"rib",r,LT+z,h,w,1.434)
    turn(s,"dome-white",[(3.766,LT+1.188),(3.707,LT+1.317),(3.254,LT+1.596),
                          (2.704,LT+1.781),(2.036,LT+2.101),(1.572,GLOBE),(0,GLOBE)],144)
    finish(s,"lantern-roof",root,display_layer="lantern")

# Assembly: lids
def lids(root):
    # Low-pitched copper hips with narrower returns above the front porch.
    s=skin()
    a,b=WX-.778,WY-.693
    z=FASCIA+.516
    rect(s,"lead",-a,-b,FASCIA-.482,a,b,z-.018)
    for d in (-1,1):
        solid(s,"copper",[(d*a,-d*b,z),(d*a,d*b,z),(0,d*(b-a),z+2.214),(0,-d*(b-a),z+2.214)])
        solid(s,"copper",[(d*a,d*b,z),(-d*a,d*b,z),(0,d*(b-a),z+2.214)])
        for m in (-1,1):
            rod(s,"standing",(m*a,d*b,z),(0,d*(b-a),z+2.214),.077,9)
    rod(s,"standing",(0,-(b-a),z+2.214),(0,b-a,z+2.214),.091,9)
    for i in range(1,72):
        v=i/72*a
        w=2.214*v/a
        for d in (-1,1):
            box(s,"standing",(d*(a-v),0,z+w),(.034,2*(b-v),.056))
            if i%4==1:
                box(s,"teal",(d*(a-v-.121),0,z+w+.015),(.195,2*(b-v-.21),.012))
    for i in range(-34,35):
        v=i/35*a
        for d in (-1,1):
            beam(s,"standing",(v,d*b,z),(v,d*(b-a+abs(v)),z+2.214*(a-abs(v))/a),.038,.061)
    pair_mesh(root,s,"wing-roof",X)
    s=skin()
    rect(s,"grey-lead",OLD-.402,-WEST+.35,FASCIA-.481,OX-.364,EAST-.28,FASCIA+.114)
    rect(s,"lead",OX-.35,-11.361,FASCIA-1.281,WALL+.47,21.344,FASCIA-.728)
    pair_mesh(root,s,"lead-roofs")
    s=skin()
    for j in range(4):
        n=len(s["v"])
        if j%2==0:
            d=WFACE if not j else EAST
            rect(s,"grey-lead",-OLD+.213,-d+.377,FASCIA-.429,OLD-.213,-ARM+.64,FASCIA+.069)
        rect(s,"lead",-ARM+.125,-ARM+.12,FASCIA-.336,ARM-.19,-BLOCK+.181,FASCIA+.141)
        spin_at(s,n,j*pi/2)
    finish(s,"cross-roofs",root)
    s=skin()
    # Cupola of Statuary Hall and that of the former Senate Chamber.
    drum(s,"lead",10.071,FASCIA-.137,FASCIA+.789,120)
    turn(s,"copper",[(10.097,FASCIA+.612),(10.238,FASCIA+.692),(10.263,FASCIA+.805)]
        +[(9.88*cos(t),FASCIA+.809+2.293*sin(t)) for t in circle(0,pi/2,20)],144)
    for j in range(48):
        tube(s,"standing",[radial(j*tau/48,9.886*cos(t),FASCIA+.815+2.293*sin(t))
             for t in circle(0,1.289,14)],.022,5)
    drum(s,"iron-cream",3.079,FASCIA+2.954,FASCIA+3.181,64)
    drum(s,"wash",2.799,FASCIA+3.162,FASCIA+5.341,64)
    for j in range(16):
        a=j*tau/16
        plate(s,"unlit",a,2.816,FASCIA+4.215,.762,1.613,.072)
        plate(s,"sash",a,2.862,FASCIA+4.215,.044,1.652,.038)
        for u in (-.428,0,.428):
            plate(s,"sash",a,2.861,FASCIA+4.215+u,.831,.055,.05)
        plate(s,"white",a+pi/16,2.773,FASCIA+4.215,.224,2.037,.351)
    ledge(s,"white",2.957,FASCIA+5.208,.38,.248,2.25,64)
    turn(s,"copper",[(3.204,FASCIA+5.559),(3.047,FASCIA+5.638),(.413,FASCIA+5.936),(0,FASCIA+6.159)],72)
    pair_mesh(root,s,"roof-lantern",AX,0)

# Assembly: beams
def beams(root):
    s=skin()
    for j,(x1,x2,w,e,drop) in enumerate(cornice_plan()):
        z=CAP-drop
        t=FASCIA-drop
        if j==0:
            for a,b,c,d in ((x1,-w,-ARM,e),(ARM,-w,x2,e),(-ARM,-w,ARM,-ARM),(-ARM,ARM,ARM,e)):
                rect(s,"rock",a+.053,b+.052,z,c-.057,d-.053,t)
        else:
            rect(s,"rock",x1+.051,-w+.055,z+.002*j,x2-.051,e-.055,t-.001*j)
    finish(s,"entablature",root)

# Assembly: tympana
def tympana(root):
    s=skin()
    for x,d,r,h in front_gables():
        z=FASCIA
        facade(s,"bled",[(x-r,z-.199),(x+r,z-.199),(x,z+h)],d-1.439,d+.187)
        for sign in (-1,1):
            v=x+sign*r
            q=x+sign*(r-1.912)
            beam(s,"white",(x,-d-.326,z+h),(v,-d-.326,z),.534,.497,up=(0,-1,0))
            # Copper gable over the colonnade, hipped end at the outer roof.
            length=d-(WY-2.12 if x else EAST-.954)
            p=[(x,-d-.317,z+h+.17),(v,-d-.317,z+.207),(v,length-d,z+.174),(x,length-d,z+h+.17)]
            solid(s,"copper",p[::sign])
            solid(s,"standing",[(x,-d+length,z+h+.173),(v,-d+length,z+.171),(x,-d+length,z+.156)][::-sign])
    spin_at(s,0,pi)
    finish(s,"pediments",root)

# Assembly: dome_fenestration
def dome_fenestration(root):
    for j,(floor,rad,top,r,sill,h,name) in enumerate((
        (BACK,16.677,UP,.727,.419,5.671,"peristyle-light"),
        (DECK,15.293,CROWN-1.346,.708,1.182,4.147,"upper-light"),
        (LB,1.998,LT,.291,.186,3.861,"lantern-light"))):
        s=skin()
        z=floor+sill
        out=rad+.081
        # Recess through the peripheral shell to the frame with
        # continuous reveals following the curvature of the drum.
        count=36 if j<2 else 12
        w=rad*pi/count
        for sign in (-1,1):
            quad(s,"iron-cream",sign*(r+w)/2,(floor+top)/2,rad-.161,w-r+.012,top-floor,.322)
        quad(s,"iron-cream",0,floor+.5*sill,rad-.16,2*r+.04,sill,.32)
        p=arch_top(0,z+h,r)
        for a,b in zip(p,p[1:]):
            facade(s,"iron-cream",[a,b,(b[0],top),(a[0],top)],rad-.325,rad)
        arched_light(s,0,rad-.158,z,r,h,"unlit" if j!=1 else "glass","sash",3 if j<2 else 2,.58,.033)
        if j<2:
            arch_trim(s,"rib",0,out,z,r,h,.166)
            quad(s,"iron-lip",0,z-.095,rad+.008,2*r+.46,.179,.378,.026)
            petal(s,"dome-white",0,rad+.112,z+h+r+.594,.163,7,True)
            # Splayed and recessed pilaster on the opposite half-pitch.
            p=skin()
            f=top-.151
            a=floor+(.627 if not j else 1.139)
            b=.64 if not j else .589
            quad(p,"rib",0,(a+f)*.5,rad+.096,b,f-a,.312)
            for l,v,q,rk in ((a-.34,.49,1.32,"iron-lip"),(a+.061,.19,1.21,"iron-cream"),
                (f-.083,.189,1.32,"rib"),(f-.306,.234,1.179,"bracket"),(f-.514,.092,1.214,"rib")):
                quad(p,rk,0,l,rad+.099,b*q,v,.472,.012)
            for t in (-1,1):
                quad(p,"iron-lip",t*b*.39,(a+f)/2-.142,rad+.262,b*.096,f-a-.74,.086)
            if j==0:
                for n in range(-2,3):
                    quad(p,"iron-lip",n*.083,(a+f)/2-.142,rad+.261,.028,f-a-.746,.048)
            else:
                petal(p,"iron-lip",0,rad+.264,f-.257,.124,6,True)
                quad(p,"iron-grey",0,a+(f-a)/2,rad+.255,.248,f-a-1.24,.033)
            cyclic(root,p,name+"-pier",count,pi/count,layer="cast")
        else:
            lunette(s,"rib",0,z,rad+.012,r+.073,h,.055)
            quad(s,"dome-white",0,z-.071,rad,.838,.131,.198)
        wrap(s,0,rad)
        cyclic(root,s,name,count,layer="cast" if j<2 else "lantern")

# Assembly: grape
def grape(root):
    s=skin()
    y,z=15.569,DECK+3.217
    # Pendant grape clusters with a pair of cap leaves.
    tube(s,"iron-cream",[(0,-y,z+1.311),(.013,-y-.164,z+.747),(0,-y-.105,z-.731)],.039,7)
    for j in range(6):
        count=6-j//2
        for i in range(count):
            a=-1.364+i*2.728/(count-1)
            r=.211-j*.03
            oval(s,"rib",(r*sin(a),-y-.118-r*cos(a),z+.517-j*.188),
                 (.092,.084,.114),8,5)
    for sign in (-1,1):
        for j in range(3):
            drop_leaf(s,"iron-lip",0,y+.14,z+.132+j*.324,.51,.117,.177,sign*.333)
            vpath(s,"iron-lip",[(sign*x,z+t) for x,t in ((0,1.36),(.113,1.314),(.274,1.192),(.289,1.012),(.241,.923))],y+.154,.044,7)
    petal(s,"rib",0,y+.217,z+1.261,.18,7,True)
    cyclic(root,s,"grape-cluster",36,pi/36,layer="cast")

# Assembly: cupola_windows
def cupola_windows(root):
    s=skin()
    cap_glass(s)
    cyclic(root,s,"cupola-light",36,layer="cupola")
    s=skin()
    q=SHELL+.111
    # Acanthus blossoms at the feet of the standing seams.
    for a in (-1,1):
        spiral(s,"rib",.551*a,q+.127,13.996,.164,a,.048)
        vpath(s,"iron-cream",[(a*x,q+y) for x,y in
              ((.36,.192),(.571,.406),(.81,.228),(1.098,.158))],13.927,.057,7)
        drop_leaf(s,"rib",0,13.813,q-.051,.597,.174,.286,a*.269)
    petal(s,"rib",0,14.142,q+.277,.286,8,True)
    wrap(s,0,13.873)
    cyclic(root,s,"rib-foot",36,pi/36,layer="cupola")

# Assembly: cornice_brackets
def cornice_brackets(root):
    for name,r,z,n,h,w,d in (("great-modillion",19.135,UP+1.584,216,.312,.215,.61),
          ("blossom-corbel",15.33,DECK+7.862,144,.715,.336,.67),
          ("lantern-modillion",3.227,LT+.898,24,.787,.314,.585)):
        s=skin()
        face_console(s,"rib",0,r,z,w,h,d,n<200)
        cyclic(root,s,name,n,layer="cast" if n>=100 else "lantern")
    s=skin()
    z=CROWN+1.616
    for i in (-1,1):
        spiral(s,"dome-white",i*.199,z+.784,14.926,.214,i,.086)
        oval(s,"iron-cream",(i*.151,-14.694,z+.521),(.225,.244,.302),10,6)
        drop_leaf(s,"rib",0,14.735,z,.882,.18,.284,i*.308)
    petal(s,"rib",0,14.98,z+.507,.149,8,True)
    for v,b,h in ((0,.762,.174),(.167,.625,.124),(.931,.683,.181),(1.058,.861,.171)):
        quad(s,"iron-lip",0,z+v,14.523,b,h,.768,.029)
    cyclic(root,s,"lotus-block",36,pi/36,layer="cupola")

# Assembly: balustrades
def balustrades(root):
    s=skin()
    bal_drum(s,"dome-white",19.312,DECK,1.272,36)
    bal_drum(s,"rib",5.068,BALCONY+.025,1.179,12,.165)
    finish(s,"cast-rails",root,display_layer="cast")
    # Linked placements conserve the detachment and leave the cast
    # spindles individually replaceable. Eight between each pair of piers.
    for name,k,r,z,h,n,num,b in (("boilerplate-baluster","dome-white",19.312,DECK,1.272,36,8,.121),
                        ("tholos-baluster","rib",5.068,BALCONY+.025,1.179,12,6,.102)):
        s=skin()
        spindle(s,k,0,0,0,h*.704,b,12)
        distribute(root,s,name,[station(*radial((j+f*.795)*tau/n,r,z+.143*h))
             for j in range(n) for f in [(u+.5)/num-.5 for u in range(num)]])

# Assembly: support
def support(root):
    z=GLOBE
    s=skin()
    # Globe, curved support and the raised letters around its equator.
    turn(s,"moss",[(r,z+t) for r,t in ((2.413,-.103),(2.412,.168),(2.292,.18),
        (2.257,.217),(2.257,.549),(2.224,.57),(2.167,.571),(2.108,.741),
        (1.826,.942),(1.604,1.195),(1.303,1.576),(1.087,1.978),(.96,2.601),
        (.934,2.999),(.948,3.525))],144)
    drum(s,"moss",2.398,z-.479,z+.012,96,bevel=.031)
    ring(s,"band",2.212,z+.588,.036,144)
    oval(s,"moss",(0,0,z+4.299),(1.221,1.221,1.145),96,48)
    drum(s,"band",1.299,z+4.036,z+4.446,144,bevel=.026)
    turn(s,"fasces",[(r,z+t) for r,t in ((.837,5.072),(.846,5.157),(.789,5.189),(.739,5.28),
         (.731,5.42),(.754,5.452),(.773,5.474),(.773,5.548),(.748,5.583),(.738,5.646),(0,5.646))],96)
    n=len(s["v"])
    small_letter(s,"E PLURIBUS UNUM",0,1.312,z+4.078,4.276,.331)
    wrap(s,n,1.299)
    spin_at(s,n,pi)
    finish(s,"pluribus",root,display_layer="freedom")
    s=skin()
    # 12 bound rods alternating with the wreaths at their foot.
    laurel(s,"bronze-wreath",0,2.093,z+1.004,.278,16,.091)
    s["v"]=[(x,y+.64*(t-z-1.004),t) for x,y,t in s["v"]]
    rod(s,"band",(0,-1.916,z+1.179),(0,-1.745,z+1.414),.067,8)
    for j in range(-1,2):
        p=[(j*.114,-r,z+t) for r,t in ((1.745,1.361),(1.653,1.49),
               (1.304,1.916),(1.173,2.348),(1.141,2.683),(1.149,2.945))]
        tube(s,"fasces",curve(p,4),.067,9)
    for r,t in ((1.764,1.396),(1.203,2.531),(1.192,2.879)):
        oval(s,"band",(0,-r,z+t),(.226,.097,.088),12,6)
    for u in (-1,1):
        vpath(s,"patina",[(u*.175,z+2.509),(-u*.146,z+2.911)],1.227,.042,7)
    turn(s,"fasces",[(.084,2.896),(.049,3.177),(.148,3.237),(.102,3.369),(.013,3.591)],12,(0,-1.136,z))
    cyclic(root,s,"wreath-fasces",12,pi/12,layer="freedom")
    # Four in-session lamps inside the lantern.
    s=skin()
    paint("opal","f6ecd9",.026,.363,light=.484)
    for j in range(4):
        p=radial(j*pi/2,.894,LB+.711)
        drum(s,"bronze",.147,0,1.029,18,p)
        oval(s,"opal",(p[0],p[1],p[2]+1.116),(.162,.162,.237),18,10)
    finish(s,"session-light",root,display_layer="lantern")

# Assembly: chiton
def chiton(root):
    s=skin()
    drum(s,"edge",.746,.001,.086,84,bevel=.018)
    for x,y,az in ((.253,-.137,.226),(-.327,-.212,-.337)):
        n=len(s["v"])
        oval(s,"boot",(0,-.095,.151),(.134,.278,.077),24,8)
        oval(s,"garment",(0,-.012,.23),(.141,.23,.146),22,8)
        for j in (-1,1):
            pipe(s,"boot",curve([(j*.109,-.121,.188),(j*.112,-.193,.205),
                  (0,-.313,.211),(-j*.078,-.272,.196)],5),.012,7)
        spin_at(s,n,az,x,y)
    # Pleated inner dress and the diagonally gathered mantle.
    base=curve([(.091,.018,.015,.579,.543,.099,.009),
                (.194,0,.008,.517,.521,.107,.004),(.409,.045,.031,.485,.436,.093,.007),
                (1.271,.098,.045,.47,.438,.067,-.067),(2.176,.035,.068,.493,.43,.058,.073),
                (2.782,.01,.001,.548,.467,.039,.046),(3.223,-.036,.023,.423,.341,.046,.021)],9)
    folded_robe(s,"garment",base,17,1.01,191)
    # Profile follows the advanced knee on her left.
    outer=curve([(.93,.006,.003,.546,.531,.043,-.138),(1.177,.032,.004,.568,.589,.069,-.16),
        (1.486,.056,-.062,.549,.635,.107,.177),(1.957,.074,-.064,.546,.565,.091,.387),
        (2.474,.016,.01,.575,.537,.086,.314),(2.813,.007,.063,.568,.487,.08,.254),
        (3.068,-.027,.036,.504,.401,.088,.196),(3.305,-.021,.032,.439,.361,.058,.144),
        (3.449,-.042,.024,.439,.364,.031,.119)],10)
    folded_robe(s,"robe",outer,7,-4.321,184)
    def hem(a):
        r=.569+.041*ripple(7*a+.119)
        return (.023+sin(a)*r,-.013-cos(a)*(r+.031),.943-.171*sin(a)+.186*cos(2*a)+.059*sin(5*a+.73))
    fringe(s,"warp",[hem(a) for a in circle(-pi,pi,136)],.159,.123)
    # The advanced knee presses the outer layer forward.
    contours(s,"robe",[(1.143,.164,-.425,.121,.115),(1.346,.165,-.523,.172,.116),
        (1.587,.209,-.553,.205,.172),(1.853,.238,-.545,.218,.184),
        (2.193,.186,-.487,.217,.166),(2.434,.186,-.41,.211,.137),
        (2.671,.139,-.383,.198,.156),(2.941,.123,-.321,.149,.125)],38,7)
    # Fold ridges sweeping from the lower right hem to the hip.
    for j in range(7):
        pts=[]
        for v in circle(0,1,18):
            a=-1.63+j*.279+.716*v+.071*v*v
            z=.782+.108*j+(2.322-.091*j)*v-.054*sin(a)
            r=.559+.091*sin(pi*v)-.071*v**6+.035*cos(j)
            pts.append((.02+sin(a)*r,-cos(a)*r+.014,z))
        tube(s,"robe",pts,[.013+.041*sin(t) for t in circle(0,pi,18)],8)
    bodice=curve([(2.937,0,.018,.499,.349,.041,.161),
                  (3.301,-.041,.007,.462,.368,.065,.129),
                  (3.751,-.046,.007,.484,.379,.054,.029),
                  (3.999,-.038,-.046,.543,.446,.042,-.03),
                  (4.311,-.048,-.033,.553,.347,.032,.025),
                  (4.488,-.053,.037,.552,.278,.046,.077),
                  (4.616,-.065,.036,.364,.216,.037,.043),
                  (4.673,-.069,.014,.222,.196,.017,.01)],9)
    folded_robe(s,"liberty",bodice,12,1.631,132)
    for j in range(20):
        a=tau*j/20
        tube(s,"garment",[(u*cos(a)*.37-.193,-.495-.057*sin(pi*u)+.169*u*u,
             3.981+u*sin(a)*.456) for u in circle(0,1,15)],
             [.006+.021*sin(t) for t in circle(0,pi,15)],8)
    n=len(s["v"])
    drum(s,"edge",.127,.469,.552,38,(-.193,3.981,0),.012)
    ring(s,"battle",.126,.553,.011,40,7,(-.193,3.981,0))
    stand(s,n)
    small_letter(s,"US",-.193,.569,3.931,.168,.112,"crown")
    # The cloak over the shield is cut to a descending fringe.
    rows=[]
    for v in circle(0,1,56):
        row=[]
        for u in circle(0,1,72):
            x=-.178+.907*u+v*(.354-.378*u)+.097*sin(pi*u)
            y=-.666+.318*u**2+.214*v-.067*sin(pi*v)+.311*v**8+.018*sin(6.14*v)
            z=3.496-1.24*u+v*(1.022+1.147*u)+.146*sin(pi*u)-.066*sin(5.91*u)*(1-v)+.137*sin(2*pi*v)
            y+=.059*ripple(2*pi*((4.18-.89*v)*u+.43*v+.14*sin(4.1*u+3*v)))
            row.append((x,y,z))
        rows.append(row)
    loft(s,"garment",rows,False)
    loft(s,"garment",[[(x,y+.025,z-.034) for x,y,z in row[::-1]] for row in rows],False)
    fringe(s,"edge",rows[0],.157,.083)
    tube(s,"garment",[(x,y+.016,z-.06) for x,y,z in rows[0]],.077,9)
    for q in (.273,.443,.651,.872):
        path=curve([(-.511,.177,3.281-q*.216),(-.558,-.159,3.12-q*.403),
             (-.407,-.411,3.2-q*.473),(-.142,-.594,3.348-q*.411),
             (.166,-.366,3.262-q*.247)],11)
        taper(s,"robe",path,.087,.041,11)
    for a in (rows[0],rows[-1],[r[0] for r in rows],[r[-1] for r in rows]):
        tube(s,"warp",a,.046,9)
    for i in (1,5,12):
        tube(s,"robe",[(x,y-.014,z+.048) for x,y,z in rows[i]],.014,8)
    for p in (rows[0],[hem(a) for a in circle(-pi,pi,108)]):
        for j,(x,y,z) in enumerate(p):
            for i in range(2):
                t=.224+.066*sin(17*j+7*i)
                v=i*.036
                tube(s,"robe",[(x+v,y,z),(x+v+.012,y-.03,z-.074),
                     (x+v-.007,y-.046-.073*sin(j*.663),z-t*.731),(x+v+.034*cos(2.87*j),y-.074+.034*sin(j),z-t-.026*cos(4*j))],
                     [.041,.046,.056,.039],7)
    for j in range(3):
        pipe(s,"garment",curve([(-.091+j*.076,-.676,3.437-j*.128),
            (.057+j*.071,-.516,4.198),(.191+j*.097,-.259,4.608),
            (.412+j*.067,-.004,4.649-j*.065),(.431,.281,4.433-j*.021)],7),.068,9)
    for j in range(16):
        q=j/15
        path=curve([(-.371+.294*q,-.074,4.54),(-.456+.744*q,.335,4.36+.191*q),
              (-.53+1.177*q,.403+.078*sin(q*18),3.14+.26*q),
              (-.474+1.13*q,.543+.099*sin(q*18),2.396+.291*q),
              (-.447+.941*q,.396+.13*sin(q*18),1.48+.695*q)],9)
        tube(s,"garment",path,[.062+.045*sin(t) for t in circle(0,pi,36)],10)
    # The return of the cloak curves back across the hip. The folds
    # end at different heights as they emerge below the bent elbow.
    for i in range(7):
        q=i/6
        path=curve([(-.543,-.216,1.139+q*.871),(-.641-.036*sin(q*6),.009,1.264+.973*q),
                    (-.559,.459,1.606+.878*q),(-.349,.602,1.944+.863*q),
                    (.326,.521,2.122+.952*q),(.543,.289,2.389+.888*q)],7)
        tube(s,"garment",path,[.032+.053*sin(pi*u) for u in circle(0,1,35)],9)
    for j in range(2):
        p=curve([(-.596+.007*j,.222,1.433+j*.216),(-.589,.411,1.574+j*.193),
              (-.344,.598,1.871+j*.182),(.204,.566,2.076+j*.171),(.552,.33,2.35+j*.159)],9)
        fringe(s,"edge",p,.144,.088,True)
    for d in (-1,1):
        end=-.943 if d<0 else .812
        y=-.311 if d<0 else -.239
        hand=2.694 if d<0 else 2.448
        arm=[(end*.948,y,hand+(.337 if d<0 else .673)),(d*.785,y+.111,3.266),(d*.681,.006,3.704),
             (d*.562,.039,4.174),(d*.409,.025,4.403)]
        cloth=sleeve(s,"garment",[(*p,w) for p,w in zip(arm,(.218,.212,.194,.193,.201))])
        fringe(s,"edge",cloth,.171,.073,d>0)
        if d<0:
            for j in range(4):
                pts=[(-.882+.055*j+.199*sin(a),-.293+j*.083-.201*cos(a),
                     3.124+j*.149+.058*sin(a+.246)) for a in circle(0,tau,35)]
                tube(s,"garment",pts,.049,9)
        arm=curve([(end*.941,y,hand+(.407 if d<0 else .696)),(end,y-.091,hand+.291),(end*1.081,y-.144,hand+.063)],6)
        taper(s,"hand",arm,.155,.086,18)
        brass_hand(s,"hand",end*1.081,y-.152,hand,d)
    finish(s,"freedom-chiton",root,(0,0,FREEDOM),pi,display_layer="freedom")

# Assembly: helmet
def helmet(root):
    s=skin()
    contours(s,"liberty",[(4.401,-.077,.014,.267,.223),(4.612,-.067,.014,.194,.18),
          (4.758,-.064,.019,.151,.154),(4.951,-.063,.027,.163,.157)],34,5)
    n=len(s["v"])
    classical_face(s,"hand","pupil",True)
    for d in (-1,1):
        tube(s,"hair",curve([(d*.122,-.18,.428),(d*.187,-.134,.388),(d*.197,-.089,.314),
              (d*.221,-.069,.153),(d*.258,-.049,.057),(d*.258,-.083,.041)],5),
              [.043-.015*u for u in circle(0,1,25)],9)
        for i in range(5):
            q=.798+i*.337
            pts=[]
            for t in circle(0,1,23):
                r=.18+.108*t+.035*cos(3.124*t)+.028*sin(13*t+i)
                a=q+.177*sin(5*t+.271*i)
                pts.append((d*r*sin(a),r*cos(a),.428-t*(.599-.046*i)))
            tube(s,"hair",pts,[.038+.025*sin(pi*t) for t in circle(0,1,23)],10)
    shrink(s,n,1.096,1.141,1.187)
    spin_at(s,n,.283,-.008,-.087,4.672)
    finish(s,"freedom-face",root,(0,0,FREEDOM),pi,display_layer="freedom")
    s=skin()
    # Stars at the rim, eagle's eyes, hooked bill and swept feather fan.
    turn(s,"plume",[(.264,5.156),(.283,5.225),(.272,5.289),(.235,5.344),(.189,5.419),
              (.124,5.47),(0,5.49)],64)
    for j in range(11):
        a=j*tau/11
        n=len(s["v"])
        five(s,"star",0,.306,5.103+.176*max(-.128,cos(a*1.111)),.079)
        spin_at(s,n,a)
    for a in circle(-1.64,1.64,26):
        tube(s,"edge",[radial(a,r,h) for r,h in
            ((.276,5.152+.139*cos(a)),(.241,5.321),(.19,5.419),(.123,5.452))],.009,7)
    n=len(s["v"])
    oval(s,"warp",(0,-.133,5.299),(.145,.209,.146),25,14)
    for d in (-1,1):
        oval(s,"pupil",(d*.132,-.212,5.312),(.023,.038,.033),13,8)
        oval(s,"eye",(d*.152,-.218,5.312),(.016,.022,.021),18,11)
        oval(s,"pupil",(d*.167,-.221,5.313),(.004,.01,.011),12,8)
        tube(s,"warp",[(d*(.149+.004*sin(a)),-.216+.046*cos(a),5.312+.034*sin(a))
                      for a in circle(0,tau,28)],.006,8)
        tube(s,"edge",[(d*.141,-.156,5.379),(d*.154,-.198,5.35),(d*.095,-.307,5.32)],.019,8)
    taper(s,"edge",curve([(0,-.263,5.293),(0,-.382,5.277),(0,-.452,5.241),
                          (0,-.455,5.191)],5),.078,.007,16)
    # Lower mandible and waxy bridge between the hooked bill and the orbit.
    taper(s,"warp",[(0,-.218,5.227),(0,-.341,5.214),(0,-.415,5.219)],.056,.021,16)
    for d in (-1,1):
        tape=curve([(d*.141,-.107,5.222),(d*.145,-.18,5.254),
                     (d*.109,-.259,5.251),(d*.082,-.298,5.247),
                     (d*.041,-.388,5.234),(d*.016,-.438,5.219)],5)
        tube(s,"hair",tape,[.008*(1-.721*i/25) for i in range(26)],7)
        tube(s,"warp",[(x,y,z+.014) for x,y,z in tape],.0093,8)
        tube(s,"edge",[(d*.135,-.264,5.351),(d*.161,-.198,5.352),
                       (d*.147,-.16,5.349),(d*.146,-.125,5.329)],[.012,.016,.014,.003],9)
        for j in range(4):
            start=-.155+j*.029
            tape=curve([(d*.147,start,5.303),(d*.161,start-.023,5.244),
                       (d*.171,start+.014,5.201),(d*.195,start-.005,5.171)],4)
            tube(s,"warp",tape,[.002+.015*sin(pi*a) for a in circle(0,1,12)],9)
        # Split barbs in the two short wings swept back over the temples.
        for j,(end,drop) in enumerate(((.326,.053),(.208,-.062),(.169,-.11),(.109,-.16))):
            x=.133+.028*j
            path=curve([(d*.089,-.201,5.397),(d*(x-.018),-.033,5.457-.025*j),
                    (d*x,end*.509,5.429+drop*.767),(d*x,end,5.291+drop),
                    (d*(x-.009),end-.061,5.268+drop)],6)
            tube(s,"plume",path,[.011+(.048-.003*j)*sin(t*pi)**.71 for t in circle(0,1,24)],12)
            for side in (-1,1):
                strand=[]
                for i,(u,v,z) in enumerate(path):
                    q=sin(i*pi/24)
                    strand.append((u+d*(.014+.039*q),v+side*.012*q,z+side*.017*q))
                tube(s,"warp",strand,.006,6)
            for i in range(3,21,2):
                u,v,t=path[i]
                m=.042*sin(i*pi/24)
                tube(s,"warp",[(u+d*m,v-.023,t+.019),(u+d*(m+.012),v,t),
                           (u+d*m*.81,v+.023,t-.024)],[.001,.008,.002],6)
    spin_at(s,n,0,0,-.01,.261)
    # Raised throat behind the central star and the eagle's neck.
    contours(s,"warp",[(5.235,0,-.133,.171,.144),(5.349,0,-.141,.14,.124),
              (5.41,0,-.159,.122,.145),(5.473,0,-.165,.104,.123),
              (5.563,0,-.119,.119,.116)],24,4)
    for j in range(17):
        a=j*.217-.217*8
        tube(s,"warp",[(r*sin(a+.064*sin(j+h*24)),-.142-r*cos(a),h)
                  for r,h in ((.157,5.326),(.138,5.369),(.112,5.416),(.111,5.516))],
                    [.013,.012,.018,.009],7)
    # Feathers sweep backwards. Ten short copper points terminate the fan.
    for j in range(10):
        a=j*tau/10
        b=.297-.036*cos(2*a)
        h=5.746+.054*cos(a)+.071*sin(5.634*a+.697)
        if j==0:h=5.857
        t=sin(a)*b
        end=.132-.264*cos(a)
        pts=curve([(0,.011,5.528),(t*.274,.062,5.682),
                  (t*.729,.127-.121*cos(a),h+.022),(t,end,h)],6)
        tube(s,"plume",pts,[.019+.047*sin(pi*u) for u in circle(0,1,18)],11)
        for side in (-1,1):
            thread=[(x+side*.044*sin(i*pi/18),y-.023-.034*sin(i*pi/18),t+.011)
                    for i,(x,y,t) in enumerate(pts)]
            tube(s,"plume",thread,.01,7)
        taper(s,"edge",pts[-3:]+[(t*1.076,end-.024*cos(a),5.943 if not j else h+.054)],.023,0.003,8)
    for j in range(17):
        k=(j-8)/8
        pts=curve([(0,.011,5.637),(.148*k,.21,5.537+.081*k),
            (.204*k,.399,5.346+.115*k),(.136*k,.624-.03*sin(5*j),5.128+.194*k+.054*sin(2.41*j)),
            (.105*k,.873-.105*k+.038*cos(4.622*j),4.966+.239*k+.043*cos(3.371*j))],6)
        tube(s,"plume",pts,[.007+(.034+.019*cos(7.581*j))*sin(pi*q) for q in circle(0,1,24)],9)
        tube(s,"warp",[(x,y+.021,z+.034) for x,y,z in pts],.009,6)
    shrink(s,0,1.098,1.083,1)
    spin_at(s,0,.201,-.029,-.064)
    finish(s,"eagle-helmet",root,(0,0,FREEDOM),pi,display_layer="freedom")

# Assembly: attributes
def attributes(root):
    s=skin()
    # The right hand rests on a sheathed sword with a ribbon knot.
    p=Vector((-1.124,-.562,2.324))
    direction=Vector((.561,.138,-2.183))
    end=p+direction
    taper(s,"blade",[tuple(p),tuple(end)],.086,.047,14)
    for v in (0,.019,.69,.976):
        a=p+v*direction
        rod(s,"buckle",a,a+direction*.016,.097-.032*v,14)
    vpath(s,"edge",[(-1.303,2.23),(-1.284,2.291),(-1.136,2.353),
         (-.951,2.367),(-.921,2.33)],.556,.041,9)
    tube(s,"battle",curve([(-1.123,-.547,2.314),(-1.196,-.523,2.435),
         (-1.13,-.545,2.598),(-1.043,-.55,2.586),(-.994,-.535,2.439),(-1.071,-.539,2.363)],7),.036,9)
    for j in range(5):
        tube(s,"warp",[(p.x+.063+j*.018+.106*sin(a),p.y+.039-.103*cos(a),
            2.162-.052*j+.067*sin(2*a)) for a in circle(0,tau,21)],.016,6)
    for j in (-1,1):
        tube(s,"blade",[(-1.014,-.549,2.066),(-1.029,-.529,1.889),
              (-1.038+j*.074,-.497,1.709),(-1.024+j*.092,-.488,1.426+j*.076)],
              [.048,.033,.025,.041],8)
    rod(s,"oiled",(-1.136,-.548,2.306),(-1.036,-.528,2.679),.048,14)
    for j in (-1,1):
        for v in range(11):
            a=v*tau/11
            p=(-1.024+j*.091+.044*sin(a),-.48+.039*cos(a),1.5+j*.076)
            tube(s,"tassel",[(-1.025+j*.092,-.488,1.533+j*.076),p,
                 (p[0]+.013*sin(a),p[1]+.017*cos(a),p[2]-.156+.008*cos(a*7))],.018,7)
    s["v"]=[(x+.062+.019*(2.57-z),y+.087,z+.011) for x,y,z in s["v"]]
    finish(s,"sword",root,(0,0,FREEDOM),pi,display_layer="freedom")
    s=skin()
    p=[(-.55,2.156),(0,2.497),(.578,2.155),(.498,1.733),
       (.341,1.06),(.192,.558),(0,.346),(-.193,.532),(-.368,1.074),(-.508,1.673)]
    facade(s,"battle",p,-.094,.041)
    vpath(s,"edge",p+[p[0]],.053,.023)
    for j in range(-6,7):
        x=j*.071
        low=.367+1.002*abs(j)/6+.091*(j/6)**2
        quad(s,"warp" if j%2 else "patina",x,(1.85+low)/2,.052,.063,1.85-low,.039)
    quad(s,"edge",0,1.864,.061,1.039,.045,.061)
    for j in range(-2,3):
        five(s,"edge",j*.179,.074,2.068+.063*(j%2),.093)
    s["v"]=[(x+.161*(z-.38),y+.271*x*x,z-.118) for x,y,z in s["v"]]
    spin_at(s,0,1.321,.562,-.101)
    # The laurel rests forward of the shield.
    n=len(s["v"])
    laurel(s,"bay-leaf",0,0,1.944,.303,34,.134)
    spin_at(s,n,1.328,.969,-.502)
    tube(s,"bay-leaf",[(.941,-.494,2.186),(.876,-.504,2.339),(.858,-.437,2.401)],.068,8)
    finish(s,"shield-and-laurel",root,(0,0,FREEDOM),pi,display_layer="freedom")

# Assembly: running_trim
def running_trim(root):
    for centre in (True,False):
        s=skin()
        b=skin()
        r=skin()
        for length,x,y,a,z,skip in walk_edges():
            if x<-.01 or centre!=(abs(x)<.01):continue
            u,v,w=len(s["v"]),len(b["v"]),len(r["v"])
            linear_course(s,b,length,0,z)
            if not skip:frieze_rail(r,length,FASCIA-z,-.094,1)
            for k,i in ((s,u),(b,v),(r,w)):
                spin_at(k,i,a,x,y)
        for k,name in ((s,"marble-cornice"),(b,"dentils"),(r,"roof-balustrade")):
            if centre:finish(k,"central-"+name,root)
            else:pair_mesh(root,k,name)

# Assembly: limestone_faces
def limestone_faces(root):
    for m,walls in enumerate((centre_elevations(),elevations())):
        s=skin()
        q=skin()
        cuts={}
        seq=0
        for name,x,y,angle,width,bays,piers,drop in walls:
            n=len(s["v"])
            stone_courses(s,name,width,bays,drop)
            spin_at(s,n,angle,x,y)
            for base in (True,False):
                if (name=="projection" and not base) or (name=="recessed" and base):continue
                for dx,z,w,h,k in apertures(bays,base):
                    if k in ("entry","bronze-door","west-door","relief","niche"):continue
                    px,py=local((dx,0),angle,x,y)
                    if k=="venetian" and name=="bulfinch":k="diocletian"
                    cuts.setdefault((w,h,k),[]).append(station(px,py,z,angle))
                    seq+=1
                    if k in ("oculus","venetian","diocletian"):continue
                    n=len(q["v"])
                    shutters(q,w,h,seq+7*m)
                    spin_at(q,n,angle,px,py,z)
        for k,title in ((s,"dressed-courses"),(q,"blinds")):
            if m==0:finish(k,title,root)
            else:pair_mesh(root,k,title)
        for (w,h,k),items in cuts.items():
            s=skin()
            if k=="oculus":roundel(s,w)
            elif k in ("venetian","diocletian"):round_sash(s,k=="diocletian")
            else:
                sash(s,w,h,k)
                window_case(s,w,h,k)
            if m:
                items+=[station(-x,y,z,-a,(-1,1,1)) for x,y,z,a,q in items]
            distribute(root,s,k+"-sash",items)

# Assembly: stone_orders
def stone_orders(root):
    order=[[],[]]
    s=skin()
    for m,walls in enumerate((centre_elevations(),elevations())):
        for name,x,y,a,w,bays,axes,drop in walls:
            for v in axes:
                if min([abs(p-v) for p,type_ in bays])<1.286:continue
                px,py=local((v,0),a,x,y)
                order[int(drop>0)].append(station(px,py,FIRST,a))
                if m:
                    order[int(drop>0)].append(station(-px,py,FIRST,-a))
    for i,L in enumerate(order):
        s=skin()
        anta(s,CAP-FIRST-.915*i)
        distribute(root,s,"engaged-order" if not i else "connector-order",L)
    s=skin()
    for x,y,w,depth in ((0,-WCOL,2*BLOCK,.924*2),(X,-WINGCOL,32.263,1.798),
        (BRIDGE,-11.134,LINK,1.801),(BRIDGE,21.279,LINK,1.801)):
        for d in ((-1,1) if x else (1,)):
            box(s,"georgia",(d*x,y,FIRST+.075),(w,depth,.176))
    for d in (-1,1):
        box(s,"georgia",(d*WEND,0,FIRST+.076),(1.849,37.008,.174))
    finish(s,"continuous-bases",root)

# Assembly: arcades
def arcades(root):
    for name,x0,x,y,L,a in arch_axes():
        pitch=L[1]-L[0]
        s=skin()
        one_bay(s,pitch)
        spans=[]
        for t in L[:-1]:
            u,v=local((t+pitch/2,0),a,x+x0,y)
            spans.append(station(u,v,E,a))
            if name!="east-porch":
                spans.append(station(-u,v,E,-a,(-1,1,1)))
        distribute(root,s,name+"-rustication",spans)
    # Masonry returns and impost courses at each corner.
    s=skin()
    for name,x0,x,y,L,a in arch_axes():
        half=L[-1]
        for d in (-1,1):
            width={"south":.881,"circumference":.817,"east-porch":1.35,"service":1.332}.get(name,2.004)
            depth={"east-porch":5.178,"service":3.408,"circumference":3.294,
                   "south":3.484,"east-court":4.114}.get(name,4.117)
            n=len(s["v"])
            for j in range(12):
                u=d*(half+width*.5)
                z=SEAT*j/12
                b=.138 if j in (0,8,11) else 0
                quad(s,"rock",u,z+SEAT/24,-depth*.5,width+b+.028,SEAT/12-.021,depth+2*b)
                quad(s,"jamb",u,z+SEAT/24,-depth*.5,width-.049,SEAT/12,depth-.082)
            spin_at(s,n,a,x+x0,y,E)
            if name=="east-porch":break
    pair_mesh(root,s,"portico-returns")
    s=skin()
    for sign in (-1,1):
        for x,y,w,d in ((BRIDGE,10.227,LINK,4.031),(BRIDGE,-20.067,LINK,3.916),
              (X,WY+1.439,32.144,3.386),(X,-WY-1.521,2*WX,3.312),
              (X,-WINGOUT+1.513,23.15,3.994),((WEND+X+WX)/2,0,WEND-X-WX+1.276,36.818)):
            quad(s,"stone",sign*x,FIRST-.432,y,w,.483,d)
    quad(s,"stone",0,FIRST-.424,-30.844,49.441,.454,5.142)
    quad(s,"stone",0,FIRST-.431,-34.231,24.141,.467,4.061)
    finish(s,"vault-ceilings",root)

# Assembly: rakes
def rakes(root):
    s=skin()
    teeth=skin()
    for x,d,r,h in front_gables():
        z=FASCIA
        # A small binding block closes the paired sloping courses.
        for a,b,c in ((-.102,.808,.234),(-.438,.563,.144),(-.705,.434,.11)):
            quad(s,"white",x,z+h+a,d+c+.341,.168,b,.777)
        quad(s,"rock",x,z-.628,d+.139,2*r,.639,.604)
        # The backing continues under the standing-seam roof.
        length=d-(WY-2.12 if x else EAST-.954)
        facade(s,"bled",[(x-r,z-.12),(x+r,z-.12),(x,z+h+.065)],d-length+.031,d-1.344)
        quad(s,"georgia",x,z+.061,d+.338,2*r+.183,.142,1.397)
        quad(s,"fillet",x,z-.047,d+.332,2*r+.271,.074,1.519)
        quad(s,"rock",x,z-.17,d+.224,2*r+.177,.173,1.116)
        for sign in (-1,1):
            v=x+sign*r
            # Each line is measured from the sloping top of the original
            # triangle to the soffit below the sculptural field.
            for drop,w,y,b,k in ((-.202,.163,.616,.817,"white"),(-.081,.097,.553,.873,"georgia"),
                         (-.017,.056,.508,.924,"fillet"),(.155,.281,.413,.787,"rock"),
                         (.314,.074,.39,.821,"white"),(.388,.049,.403,.789,"fillet"),
                         (.461,.092,.352,.721,"egg"),(.517,.063,.308,.679,"white"),
                         (.684,.204,.218,.492,"georgia"),(.799,.069,.232,.519,"fillet"),
                         (.851,.042,.243,.421,"white"),(.923,.102,.129,.383,"rock")):
                t=drop/h if drop>0 else 0
                face_line(s,k,x,z+h-drop,v-sign*r*t,z-min(drop,0),d+y,w,b)
            for i in range(17):
                t=(i+.5)/18
                b=x+sign*t*r
                y=d+.991
                m=z+(1-t)*h-.048
                face_console(teeth,"white",b,d+.611,m,.281,.293,.379,False)
                quad(teeth,"fillet",b,m-.173,y-.04,.195,.123,.072)
                for j in (-1,0,1):
                    quad(teeth,"egg",b+j*.059,m-.173,y,.043,.133,.038)
                petal(teeth,"white",b,y+.022,m-.207,.075,5,True)
            for i in range(59):
                t=(i+.5)/72
                a=x+sign*t*r
                q=z+(1-t)*h-.675
                quad(teeth,"fillet",a,q,d+.564,.105,.214,.257)
            for i in range(1,20):
                t=i/20
                a=x+sign*t*r
                q=z+(1-t)*h+.194
                quad(s,"standing",a,q,d-length*.5,.034,.047,length+.368)
        quad(s,"standing",x,z+h+.16,d-length*.5,.229,.152,length+.228)
        for j in range(36):
            p=x+r*(2*(j+.5)/36-1)
            face_console(teeth,"white",p,d+.714,z-.077,.321,.309,.333,False)
            for i in (-1,0,1):
                quad(teeth,"fillet",p+i*.062,z-.231,d+1.021,.041,.119,.062)
            petal(teeth,"white",p,d+1.072,z-.283,.082,6,True)
        for j in range(144):
            p=x+r*(2*(j+.5)/144-1)
            quad(teeth,"fillet",p,z-.574,d+.734,.103,.171,.291)
        quad(s,"stone",x,z-.488,d+.493,2*r,.462,.544)
        quad(s,"fillet",x,z-.801,d+.418,2*r+.086,.087,.952)
        quad(s,"georgia",x,z-.729,d+.452,2*r+.007,.106,.78)
    spin_at(s,0,pi)
    spin_at(teeth,0,pi)
    finish(s,"raking-cornices",root)
    finish(teeth,"gable-mutules",root)

# Assembly: portico_soffits
def portico_soffits(root):
    s=skin()
    trim=skin()
    for x,y,w,h,angle,n,m,t in [(0,WFACE,2*BLOCK,WCOL-WFACE+.057,0,7,1,0),
            (0,EAST,49.352,EPORCH-EAST,pi,15,2,0),(0,EPORCH,24.1,ECOL-EPORCH,pi,7,1,0)]:
        for i in range(n):
            for j in range(m):
                a,b=len(s["v"]),len(trim["v"])
                soffit(s,trim,(i+.5-n/2)*w/n,y+h*(j+.5)/m,CAP-t,w/n,h/m)
                spin_at(s,a,angle,x,0,0)
                spin_at(trim,b,angle,x,0,0)
    finish(s,"soffit-frames",root)
    finish(trim,"soffit-tiles",root)
    s=skin()
    trim=skin()
    for x,y,w,h,angle,n,m,t in [(X,WY,31.954,WINGCOL-WY,0,9,1,0),
            (X,WY,43.211,WINGCOL-WY,pi,13,1,0),(X,WINGCOL,23.541,WINGOUT-WINGCOL,pi,7,1,0),
            (X+WX,0,36.817,WEND-X-WX,pi/2,9,1,0),
            (BRIDGE,8.14,LINK,3.11,0,4,1,.915),(BRIDGE,18.323,LINK,3.139,pi,4,1,.915)]:
        for i in range(n):
            for j in range(m):
                a,b=len(s["v"]),len(trim["v"])
                soffit(s,trim,(i+.5-n/2)*w/n,y+h*(j+.5)/m,CAP-t,w/n,h/m)
                spin_at(s,a,angle,x,0,0)
                spin_at(trim,b,angle,x,0,0)
    pair_mesh(root,s,"wing-soffit-frames")
    pair_mesh(root,trim,"wing-rosettes")

# Assembly: marble_groups
def marble_groups(root):
    # Local X increases to the right in the east elevation. The east
    # entrance of the House is south of the Rotunda, the Senate north.
    for i,name in enumerate(("genius-of-america","civilization","democracy")):
        x,d,r,h=front_gables()[(0,2,1)[i]]
        s=skin()
        group_stone(s,i)
        finish(s,name,root,(-x,d,FASCIA),pi)

# Assembly: allegories
def allegories(root):
    s=skin()
    for i in range(3):
        ox,d,r,total=front_gables()[(0,2,1)[i]]
        for x,z,h,p,gesture,lean,yaw,hat in gable_groups(i):
            if h<=2:continue
            n=len(s["v"])
            classical_face(s,"fillet","bracket",False)
            oval(s,"egg",(0,.089,.421),(.227,.253,.216),17,9)
            for t in (-1,1):
                for j in range(7):
                    a=j*.381
                    u=t*.204*sin(a)
                    y=-.229*cos(a)
                    tube(s,"white",[(.2*u,.026,.609),(u*.791,.813*y,.549),
                            (u,y,.428),(u*1.01,y+.063,.401-.048*j)],
                            [.021,.038,.058,.036],7)
                oval(s,"white",(t*.092,.229,.301),(.131,.188,.153),11,7)
            if hat==2:
                turn(s,"georgia",[(.208,.411),(.232,.446),(.229,.481),(.177,.548),(.073,.651)],20)
                vpath(s,"white",[(-.208,.443),(0,.683),(.208,.441)],.132,.023,8)
            else:
                tube(s,"white",[(.219*sin(a),-.237*cos(a),.481+.026*cos(3*a))
                    for a in circle(-pi,pi,30)],.017,7)
            q=h/1.991
            shrink(s,n,q*.503,q*.485,q*.503)
            spin_at(s,n,yaw,ox+x+lean*.758*q,-d-.701-.043*q,FASCIA+z+.134+q*1.699)
    spin_at(s,0,pi)
    finish(s,"carved-faces",root)

# Assembly: justice
def justice(root):
    s=skin()
    x,d,r,h=front_gables()[0]
    k="fillet"
    quad(s,"relief",.033,.432,.502,2.831,.599,1.176,.037)
    quad(s,k,.041,.691,.515,2.891,.079,1.147)
    quad(s,"egg",-.03,.164,.458,2.957,.113,1.192)
    vpath(s,k,[(-.303,1.673),(-.528,2.928),(-.593,3.233)],.801,.032)
    spear_leaf(s,k,(-.571,-.799,2.884),(-.665,-.801,3.22),.061,8)
    # The radiating shield and the fine lettering on its face.
    oval(s,"white",(-.633,-.773,1.793),(.383,.094,.473),32,14)
    for a in circle(.32,tau-.27,22):
        vpath(s,"fillet",[(-.628+.197*cos(a),1.792+.146*sin(a)),
               (-.628+.332*cos(a),1.802+.424*sin(a))],.845,.008,6)
    small_letter(s,"USA",-.634,.878,1.764,.271,.103,"groove")
    laurel(s,k,-.694,.604,1.219,.194,19,.047)
    eagle(s,"white",.744,.722,.709,1.204)
    # Scales on the left. A ribbon is folded around the right anchor.
    vpath(s,k,[(-1.633,2.367),(-1.289,2.334),(-.911,2.292)],.911,.023)
    for x in (-1.612,-.973):
        for t in (-1,1):
            vpath(s,k,[(x,2.322),(x+t*.179,1.715)],.916,.013,6)
        oval(s,k,(x,-.916,1.694),(.209,.152,.049),15,6)
    vpath(s,k,[(-1.249,1.926),(-1.294,2.506)],.913,.026)
    facade(s,"egg",[(-3.235,.144),(-2.835,.193),(-2.667,.56),(-2.384,1.411),
               (-2.74,1.472),(-2.947,.59)],.571,.794)
    vpath(s,k,[(-3.213,.179),(-2.937,.626),(-2.741,1.439)],.792,.021)
    ship_anchor(s,"white",2.301,.731,.187,1.344,.235)
    quad(s,k,2.437,1.395,.532,.195,1.01,.142)
    vpath(s,k,[(1.551,2.271),(1.676,2.334),(1.638,2.391),(1.604,2.317)],.929,.016)
    for i in range(5):
        a=i*pi/4
        vpath(s,k,[(1.629+.123*cos(a),2.321+.124*sin(a)),(1.623+.237*cos(a),2.324+.25*sin(a))],.726,.014)
    finish(s,"scales-shield-anchor",root,(0,d,FASCIA),pi)

# Assembly: eastern_scenes
def eastern_scenes(root):
    s=skin()
    x,d,r,h=front_gables()[2]
    k="white"
    # Senate, visible from the east. The sun, staff, axe and wheat
    # make the two halves read differently even from across the plaza.
    eagle(s,k,.529,.767,.152,1.136)
    for j in range(16):
        a=pi*(j+2)/19
        p=(-.746+.845*cos(a),.143+.812*sin(a))
        face_line(s,k,-.746,.128,p[0],p[1],.593,.05,.061)
    rod(s,k,(-1.877,-.896,1.712),(-1.235,-.912,.149),.029,8)
    rod(s,k,(.889,-.913,1.891),(1.633,-.852,1.168),.027,8)
    facade(s,k,[(.946,1.816),(.831,1.991),(.717,1.716),(.878,1.703)],.78,.951)
    quad(s,k,2.227,.183,.621,.529,.178,.412)
    vpath(s,k,[(2.627,.143),(2.621,.589),(2.881,1.338)],.601,.048)
    harvest(s,k,2.924,.548,.144,1.183)
    harvest(s,k,-7.291,.47,.142,.329)
    ship_anchor(s,k,-6.263,.651,.327,.662,1.379)
    for a,z,w in ((-2.183,.207,.751),(-2.969,.275,.333),(-4.6,.236,.802),
                 (4.699,.241,.397),(5.843,.193,.781),(7.225,.182,1.324)):
        quad(s,"rock",a,.113+z*.5,.524,w,z,.548,.038)
    oval(s,k,(-2.783,-.669,.566),(.269,.224,.257),15,9)
    for i in range(7):
        spear_leaf(s,k,(4.302,-.616,.882),(3.742+.141*i,-.724,1.221+.062*cos(i*3)),.064,7)
    finish(s,"east-progress-relief",root,(-x,d,FASCIA),pi)
    s=skin()
    x,d,r,h=front_gables()[1]
    # House. Winged Genius, olive branch, bull, wheel and press.
    for j in range(3):
        quad(s,"stone",0,.159+.071*j,.516,1.718-.181*j,.093,1.093)
    rod(s,k,(-.774,-1.024,.431),(-.924,-1.026,.983),.033,10)
    for i in range(4):
        spear_leaf(s,k,(-.926,-1,.96),(-1.018+.059*i,-1.02,1.121+.091*sin(i*8)),.047,7)
    for j in range(7):
        spear_leaf(s,k,(-.613,-.83,.699),(-.822-.061*j,-.749,.881+.1*sin(j*.529)),.06,7)
    quad(s,"rock",.49,.733,.457,.406,1.167,.538)
    oval(s,k,(.433,-.769,1.297),(.241,.163,.403),15,8)
    for j in range(7):
        u=.616+j*.075
        y=.462+.049*sin(2*j)
        v=1.981+.158*sin(3*j)
        tube(s,"relief",[(.462,-.501,.91),(.657,-.46,1.601),(u,-y,v)],[.049,.036,.016],7)
        for m in range(4):
            spear_leaf(s,k,(u,-y,v-.172+.041*m),(u+.179*cos(m*pi+j*.3),-y-.102,v-.02+.051*m),.062,7)
    for a in (-2.192,-1.822,1.489):
        vpath(s,k,[(a+.248,.139),(a,1.534)],.823,.033,7)
    oval(s,k,(3.944,-.578,.617),(.572,.302,.429),17,8)
    oval(s,k,(3.345,-.791,.685),(.196,.241,.31),14,8)
    for t in (-1,1):
        tube(s,k,[(3.347+t*.139,-.813,.852),(3.341+t*.257,-.797,.939),
                   (3.341+t*.297,-.74,1.117)],[.069,.053,.012],8)
        rod(s,k,(3.901+t*.288,-.76,.633),(3.735+t*.374,-.74,.142),.088,8)
        oval(s,"groove",(3.341+.097*t,-.996,.722),(.039,.026,.044),8,4)
    oval(s,k,(3.301,-1.01,.525),(.174,.137,.101),12,6)
    vpath(s,k,[(-5.01+.343*cos(a),.517+.343*sin(a)) for a in circle(0,tau,32)],.786,.034)
    for i in range(12):
        face_line(s,k,-5.01,.517,-5.01+.342*cos(i*pi/6),.517+.342*sin(i*pi/6),.782,.022,.038)
    quad(s,"rock",-1.366,.34,.604,.659,.394,.462)
    for j in range(7):
        quad(s,k,-1.332+.043*sin(j),.587+j*.047,.733,.45,.046,.389)
    harvest(s,k,4.433,.421,.154,.733)
    for j in range(4):
        oval(s,k,(6.577+j*.169,-.568,.267+.129*sin(j)),(.304,.231,.179),11,6)
    finish(s,"olive-and-harvest",root,(-x,d,FASCIA),pi)

# Assembly: door_leaves
def door_leaves(root):
    for w,h,name,dy,dz,style in ((3.179,5.489,"president-doors",-WFACE,FIRST,2),
                            (2.31,4.641,"lower-entrance",-WCOL-.553,E,3)):
        s=skin()
        outer_door(s,w,h,style)
        finish(s,name,root,(0,dy,dz+.016))
    s=skin()
    tympanum_frame(s,1.827,1.466)
    obj=finish(s,"east-cameo",root,(0,EAST,FIRST+6.501),pi)
    repeat(obj,root,(0,-WFACE,FIRST+6.501))
    # West projection closes at the corner of the paired columns.
    s=skin()
    for j in range(12):
        quad(s,"stone",0,E+SEAT*(j+.5)/12,BLOCK-.191,WCOL-WFACE+.554,SEAT/12-.02,.468)
    spin_at(s,0,pi/2,0,-(WCOL+.553+WFACE)/2)
    pair_mesh(root,s,"side-walls")

# Assembly: entrance_niches
def entrance_niches(root):
    for j in (0,1):
        s=skin()
        x=(1-2*j)*8.778
        k="white"
        w,h=1.862,4.156
        z=h-w/2
        r=w/2
        arch_panel(s,"drip",0,-.277,0,r,z,.153)
        quad(s,k,0,-.077,.104,2.531,.191,.452,.021)
        for d in (-1,1):
            p=[(d*r*cos(a),z+r*sin(a)) for a in circle(0,pi/2,14)]
            facade(s,"rock",p+[(d*r,h)],-.19,.032)
        quad(s,"georgia",0,.18,.018,1.178,.353,.883,.024)
        quad(s,"fillet",0,.388,.087,1.307,.149,.998)
        carving(s,k,0,.112,.449,2.763,"coat" if j else "stand",pose("rest" if j else "arms"),
               -.064 if j else .059,-.304 if j else .237,0 if j else 2,.201)
        if j:
            for t in (-1,1):
                spear_leaf(s,k,(.227,-.374,1.816),(.351+.127*t,-.476,2.35),.061,7)
        else:
            rod(s,k,(-.648,-.478,.419),(-.704,-.417,3.194),.029,8)
            oval(s,k,(.442,-.41,1.135),(.371,.119,.678),16,10)
        finish(s,"peace" if j else "war",root,(x,EAST,FIRST+.844),pi)
    s=skin()
    arch_trim(s,"white",0,.16,0,r,z,.432)
    pair_mesh(root,s,"war-peace-surround",8.778,EAST,FIRST+.844,pi)

# Assembly: columbus
def columbus(root):
    # The pair of bronze valves recedes into a curved reveal. A second
    # gilded arch is set back from the outer arch and the round bust.
    s=skin()
    w,h=3.179,5.489
    r=w/2
    t=h-r
    arch_panel(s,"oiled",0,-.319,0,r,t,.059)
    for d in (-1,1):
        p=[(d*u,v) for u,v in arch_top(0,t,r,32)[:17]]
        facade(s,"georgia",p+[(d*r,h)],-.21,.029)
    arch_trim(s,"white",0,.109,0,r,t,.463)
    for b,u,y,v,k in ((r,.323,.052,.312,"bronze"),(r,.063,.093,.294,"glass-bronze"),
           (r-.262,.044,.079,.317,"glass-bronze"),(1.117,.182,-.161,.143,"bronze"),
           (1.097,.038,-.131,.196,"glass-bronze"),(.917,.041,-.174,.142,"glass-bronze")):
        vault(s,k,0,y,t,b-u,u,v,44)
        for d in (-1,1):
            quad(s,k,d*(b-u/2),t/2,y-v*.5,u,t,v)
    for j in range(19):
        a=(j+.5)*pi/19
        petal(s,"glass-bronze",1.426*cos(a),.081,t+1.426*sin(a),.076,5,True)
        coin(s,"bronze",1.426*cos(a),.064,t+1.426*sin(a),.079,.037,.011,14)
        vpath(s,"laurel",[(p*cos(u),t+p*sin(u)) for p,u in
             ((1.378,a-.081),(1.49,a-.015),(1.401,a+.08))],.087,.008,6)
    for d in (-1,1):
        x=d*1.422
        for j in range(9):
            petal(s,"glass-bronze",x,.066,1.158+j*.209,.103,5,True)
        for z in (.202,2.983):
            cameo(s,"glass-bronze",x,.111,z,.669,x+z,z<1)
            quad(s,"glass-bronze",x,z,.057,.203,.074,.173)
        quad(s,"bronze",x,.099,.016,.424,.198,.201)
    # Colonnade and attendants in the lunette.
    arch_panel(s,"bronze",0,-.284,t,.88,.006,.026,32)
    for i in range(11):
        u=(i-5)*.144
        q=.201+.37*(1-abs(u))
        cameo(s,"glass-bronze",u,-.207,t+.083,q,i*.641,i==0 or i==8)
    quad(s,"glass-bronze",0,t-.037,-.217,2.14,.077,.104)
    oval(s,"bronze",(0,-.127,h-.134),(.196,.123,.224),14,9)
    oval(s,"glass-bronze",(0,-.239,h-.048),(.087,.082,.093),12,7)
    petal(s,"glass-bronze",0,.223,h-.253,.141,8)
    finish(s,"discoveries-arch",root,(0,EAST,FIRST+.016),pi)
    s=skin()
    for d in (-1,1):
        x=.525*d
        quad(s,"bronze",x,t/2,-.141,1.039,t,.137)
        tiers(s,x,-.031,t/2,1.029,t-.027,"glass-bronze",.043,.093)
        quad(s,"glass-bronze",x,.122,-.023,.954,.141,.116)
        for i in range(4):
            z=.778+.826*i
            parable(s,x,-.022,z,.667,.677,i+4*(d>0))
            for u in (-1,1):
                a=x+.406*u
                arch_panel(s,"oiled",a,.012,z-.191,.068,.326,.057,8)
                cameo(s,"glass-bronze",a,.042,z-.183,.323,i*u*.922,(i+u)%2==0)
                coin(s,"glass-bronze",a,.047,z+.386,.048,.023,.007,13)
        for i in range(5):
            z=.369+i*.823
            coin(s,"oiled",x,.035,z,.069,.062,.012)
            oval(s,"glass-bronze",(x,-.066,z),(.031,.034,.049),9,5)
            for side in (-1,1):
                for j in range(3):
                    u=x+side*(.123+.075*j)
                    petal(s,"glass-bronze",u,.033,z,.043,4)
        for i in range(6):
            coin(s,"laurel",x+.121*(i-2.5),.058,.126,.019,.022,.008,9)
    s["v"]=[(a,b+.222-.089*a*a,z) for a,b,z in s["v"]]
    finish(s,"columbus-valves",root,(0,EAST,FIRST+.016),pi)

# Assembly: wing_valves
def wing_valves(root):
    # Three rectangular panels, a circular medallion and a star grille
    # on each valve. Independent subjects and poses for the two doors.
    for m in range(2):
        s=skin()
        w,h=2.327,4.513
        quad(s,"oiled",0,h/2,-.204,w,h,.118)
        tiers(s,0,-.085,h/2,w-.011,h,"bronze",.129,.178)
        tiers(s,0,-.019,h/2,w-.118,h-.096,"oiled",.034,.071)
        for d in (-1,1):
            x=d*.511
            a=x*.987
            n=(d+1)*2+16*m
            quad(s,"bronze",x,h*.488,-.114,.996,h*.954,.143)
            tiers(s,x,-.019,h*.491,.996,h*.949,"glass-bronze",.021,.074)
            for i in range(3):
                z=1.658+i*.812
                parable(s,x,-.051,z,.858,.672,n+i+1)
                for j in range(5):
                    coin(s,"glass-bronze",x+(j-2)*.187,.017,z-.391,
                           .017 if j!=2 else .026,.016,.005,8)
            medallion(s,x,-.006,.619,.384,n+5)
            for t in (-1,1):
                cameo(s,"glass-bronze",x+t*.293,-.002,.941,.236,t*n,True)
            vpath(s,"glass-bronze",[(x+.209*cos(q),4.019+.209*sin(q)) for q in circle(0,tau,29)],.016,.014)
            quad(s,"oiled",a,4.019,-.019,.77,.43,.051)
            five(s,"glass-bronze",x,.038,4.019,.159)
            for side in (-1,1):
                vpath(s,"glass-bronze",[(x+.223*side,3.824),(x+.323*side,4.196)],.026,.009,6)
                for j in range(4):
                    vpath(s,"laurel",[(x+.271*side,3.94+.047*j),(x+(.333+.014*j)*side,3.999+.048*j)],.011,.01,5)
        finish(s,"house-doors" if m else "senate-doors",root,(X if m else -X,WY,FIRST+.016),pi)
    s=skin()
    window_case(s,w,h,"pediment")
    for t in (-1,1):
        a=t*(w*.5+.279)
        quad(s,"white",a,.382,.152,.512,.728,.673)
        quad(s,"fillet",a,.717,.201,.663,.139,.751)
        quad(s,"rock",a,2.344,.212,.42,3.103,.312)
        tiers(s,a,.361,2.225,.289,2.644,"white",.038,.044)
        for j in range(20):
            z=.974+j*.124
            for d in (-1,1):
                spear_leaf(s,"white",(a,-.368,z),(a+.082*d,-.421,z+.114),.048,7)
            oval(s,"egg",(a,-.405,z),(.044,.041,.036),7,4)
        face_console(s,"white",a,.359,4.294,.347,.995,.256)
    pair_mesh(root,s,"door-jambs",X,WY,FIRST+.016,pi)

# Assembly: east_stairs
def east_stairs(root):
    for m in (0,1):
        s=skin()
        approach(s,m)
        if m:pair_mesh(root,s,"congress-steps",X,rot=pi)
        else:finish(s,"eastern-steps",root,az=pi)

# Assembly: east_rails
def east_rails(root):
    for m in (0,1):
        s=skin()
        a,b,c,d,e,f,h,u,r,w=stair_stations(m)
        chain_rail(s,0,2*r-.438,d+.079,u,6)
        for sign in (-1,1):
            x=(r+w)*.5*sign
            rail_rect(s,x-.203*sign,b+.386,e-.164,h+.428,w-r-.912,m==1)
            if m:
                n=len(s["v"])
                frieze_rail(s,w-r-.146,FIRST+.434,b-.122,.62,1)
                spin_at(s,n,0,x)
                for t in (-1,1):
                    n=len(s["v"])
                    frieze_rail(s,b-a+.225,FIRST+.437,0,.62,1)
                    spin_at(s,n,pi/2,x+t*(w-r-.419)*.5,-(a+b)*.5)
            else:
                rail_rect(s,x,a-.159,b-.091,FIRST+.429,w-r-.414,True)
            p=RANK if m else EASTERN
            s1=WINGCOL if m else EPORCH
            start=11.768 if m else 12.338
            for l,v in zip(p,p[1:]):
                if l<start-.49:continue
                n=len(s["v"])
                iron_balustrade(s,v-l-1.498,s1,FIRST,True)
                spin_at(s,n,0,sign*(v+l)/2)
                n=len(s["v"])
                for t in (1.038,1.266):
                    quad(s,"guard",0,FIRST+t,s1,v-l-1.396,.043,.047)
                spin_at(s,n,0,sign*(v+l)/2)
        if m:pair_mesh(root,s,"wing-railings",X,rot=pi)
        else:finish(s,"portico-rails",root,az=pi)

# Assembly: side_entrances
def side_entrances(root):
    for m in (0,1):
        s=skin()
        a,b,c,d,e,f,h,u,r,w=stair_stations(m)
        k="glass"
        for side in (-1,1):
            n=len(s["v"])
            # Recessed side opening, with a projecting stone surround.
            arch_panel(s,k,0,.071,E,1.589,2.674,.052)
            arch_trim(s,"rock",0,.236,E,1.589,2.674,.261)
            vault(s,"graphite",0,.13,E+2.674,1.433,.159,.12)
            for z in (1.902,2.64):
                quad(s,"guard",0,E+z,.128,3.054,.083,.127)
            for j in range(-2,3):
                q=j*.586
                z=2.665+sqrt(1.486**2-q*q)
                quad(s,"guard",q,E+z/2,.132,.087,z,.141)
            for j in (-1,1):
                quad(s,"bronze",j*.138,E+.991,.226,.046,.617,.062)
                for t in (.791,1.209):
                    quad(s,"bronze",j*.138,E+t,.161,.055,.064,.186)
                quad(s,"guard",j*1.525,E+1.331,.149,.112,2.683,.17)
                quad(s,"rock",j*2.095,E+1.948,.059,.246,3.899,.117)
            quad(s,"stone",0,E+.021,.157,4.161,.091,.583)
            spin_at(s,n,side*pi/2,w*side,-(a+b)*.5+1.533)
        if m:pair_mesh(root,s,"wing-posterns",X,rot=pi)
        else:finish(s,"side-entrances",root,az=pi)

# Assembly: gaslight
def gaslight(root):
    s=skin()
    lamps=[]
    for m in (0,1):
        a,b,c,d,e,f,h,u,r,w=stair_stations(m)
        for x in ((-X,X) if m else (0,)):
            for sign in (-1,1):
                lamps.append(station(x+sign*((r+w)*.5-.208),e-1.312,h+.431,0,1.107 if m else 1))
    street_lamp(s,4)
    distribute(root,s,"cast-iron-standards",lamps)
    s=skin()
    pendant(s)
    distribute(root,s,"hanging-lanterns",[station(0,34.192,CAP),station(17.204,32.767,CAP),
        station(-17.204,32.767,CAP),station(X,40.198,CAP),station(-X,40.198,CAP),
        station(0,-39.437,CAP),station(-X,-38.427,CAP),station(X,-38.427,CAP)])
    s=skin()
    street_lamp(s,0)
    items=[]
    for d in (-1,1):
        items.extend([station(d*x,y,E) for x in (26.164,35.499,48.67) for y in (31.049,)])
        items.extend([station(d*x,-y,E) for x,y in
            ((11.372,48.906),(17.846,66.363),(38.177,39.969),(49.956,27.417),
             (86.911,46.96),(77.926,46.96),(99.673,46.96),(119.694,39.732))])
        items.extend([station(d*x,-y,z,0,q) for x,y,z,q in
           ((13.818,110.327,FRONT,1.217),(37.171,110.34,FRONT,1.194),
            (21.364,96.611,FRONT,.924),(17.212,79.223,LAND,.941))])
    distribute(root,s,"porch-lights",items)

# Assembly: stair_carving
def stair_carving(root):
    for m in range(2):
        s=skin()
        a,b,c,d,e,f,h,u,r,w=stair_stations(m)
        for sign in (-1,1):
            for j in range(13):
                for p,q,t,shift in ((b,FIRST,w-r,0),(e,h,w-r-.414,.209)):
                    x=((r+w)/2-shift)*sign+(j-6)*t/13
                    n=len(s["v"])
                    ring(s,"fillet",.113,.182,.024,13,6)
                    ring(s,"white",.051,.195,.018,11,5)
                    stand(s,n)
                    spin_at(s,n,0,x,-p,q-.264)
        if m:pair_mesh(root,s,"wing-roundels",X,rot=pi)
        else:finish(s,"entry-roundels",root,az=pi)

# Assembly: colours
def colours(root):
    # Some poles fly the national flag only when the chamber is in
    # session. Show one as a furled halyard at the unoccupied station.
    for j,(x,y,z,h,f) in enumerate(((0,-39.186,FASCIA+.074,10.178,True),
                         (0,34.066,FASCIA+3.841,12.904,True),
                         (-X,-34.081,FASCIA+.513,14.538,True),
                         (X,-34.081,FASCIA+.513,14.538,False))):
        s=skin()
        halyard(s,h,f)
        quad(s,"iron-cream",0,-.202,0,1.447,.419,1.459)
        finish(s,("west-flag","east-flag","senate-flag","house-flagstaff")[j],root,(x,y,z))

# Assembly: upper_walks
def upper_walks(root):
    s=skin()
    z=FASCIA
    for x,d,w,h,b in ((AX,-23.543,25.542,6.762,z+.154),(BRIDGE,-18.247,12.518,5.317,z-.577),
                     (BRIDGE,8.388,12.947,4.458,z-.68),(AX,15.768,24.227,4.299,z+.166)):
        block_d(s,"roof",x,d-h/2,d+h/2,b-.433,b,w)
        for t in (-1,1):
            solid(s,"verdigris" if d<0 else "grey-lead",[(x+v*w,d* -1+u*t*h,b+.06+f) for v,u,f in
                 [(-.5,0,.921),(.5,0,.921),(.5,.5,0),(-.5,.5,0)][::t]])
            for j in range(21):
                a=x+w*(j/20-.5)
                beam(s,"lead",(a,-d,b+.987),(a,-d+t*h/2,b+.027),.044,.064)
            block_d(s,"lead",x,d+t*h/2-.167,d+t*h/2+.169,b-.139,b+.114,w+.12)
            k=x+t*w/2
            n=len(s["v"])
            facade(s,"copper",[(-h/2,0),(h/2,0),(0,.972)],-.094,.094)
            spin_at(s,n,pi/2,k,-d,b)
        block_d(s,"lead",x,d-.112,d+.112,b+.864,b+1.007,w+.114)
    pair_mesh(root,s,"skylight-seams")
    s=skin()
    # End ridges, green copper over each projection and walkway
    # behind the parapet. Added gutters have real corners and returns.
    block_d(s,"grey-lead",X,-WINGCOL-.461,WINGCOL+.469,FASCIA-.188,FASCIA+.129,32.149)
    block_d(s,"grey-lead",X,-WINGCOL-.483,-WY+1.366,FASCIA-.211,FASCIA+.122,43.237)
    block_d(s,"lead",WEND-1.156,-18.351,18.351,FASCIA-.194,FASCIA+.114,3.214)
    for j in (-1,1):
        x=X+j*(WX-.642)
        rod(s,"grey-lead",(x,-WY+.792,FASCIA+.749),(x,WY-.792,FASCIA+.749),.107,7)
        rect(s,"iron-grey",X+WX-3.157,j*23.104-1.713,z+.458,
             X+WX-.549,j*23.104+1.713,z+1.569)
        box(s,"lead",(X+WX-1.802,j*23.104,z+1.614),(2.868,3.629,.143))
        for i in range(7):
            block_d(s,"roof",X+WX-1.958+(i-3)*.264,j*23.104-1.552,j*23.104+1.551,
                    z+1.621,z+1.792,.102)
    pair_mesh(root,s,"wing-returns")

# Assembly: mall_stair
def mall_stair(root):
    s=skin()
    rails=skin()
    walls=skin()
    r=western_risers()
    m=(TWIN+EDGE)*.5
    for i,(a,b,z,t,n) in enumerate(r):
        w=EDGE-TWIN-.973
        flight(s,m,a,b,z,t,n,w,w,0,True,"granite")
        cap_rail(rails,m,a,b,z+.023,t+.031,n)
        for x in (TWIN,EDGE):
            stair_wall(walls,x,.981,a,b,z,t)
        if i<3:
            c=r[i+1][0]
            block_d(s,"flag",m,b,c,0,t,w)
            cap_rail(rails,m,b,c,t+.031,t+.023,1)
            for x in (TWIN,EDGE):
                stair_wall(walls,x,.981,b,c,t,t)
                if i==1:stair_post(walls,x,(b+c)/2,t-.173,1.512)
    for x in (TWIN,EDGE):
        for d,z,w in ((ESPLANADE+.219,E,1.403),(MALL-.231,FRONT,1.527)):
            stair_post(walls,x,d,z-.106,w)
    for d,t in ((ESPLANADE-.054,E),(MALL,FRONT)):
        cap_rail(rails,m,d-.622,d+.368,t,t,1)
    for x in (TWIN-.509,EDGE+.509):
        for i,(a,b,z,t,n) in enumerate(r):
            for j in range(6):
                q=(j+.5)/6
                h=z+(t-z)*q
                for k in range(1,int(h/.71)):
                    quad(walls,"stone",x,k*.711,a+(b-a)*q,.023,.688,(b-a)/6-.024)
    pair_mesh(root,s,"twin-west-flights")
    pair_mesh(root,rails,"centre-rails")
    pair_mesh(root,walls,"stepped-balustrades")
    s=skin()
    flight(s,0,LOWER,LIP,FRONT,.043,8,2*EDGE+.56,2*EDGE+.56,0,False,"sill")
    finish(s,"mall-steps",root)
    s=skin()
    for x in (13.798,EDGE-.134):
        cap_rail(s,x,LOWER-.156,LIP,FRONT,.044,0)
    pair_mesh(root,s,"lower-rails")

# Assembly: olmsted_terrace
def olmsted_terrace(root):
    # Seven openings in the upper wall, one central doorway.
    w=AXWEST
    h=E-LAND-.463
    r=1.314
    for t in (0,1):
        s=skin()
        arch_opening(s,w,h,r,4.489)
        bay_window(s,2*r,4.489+r,4.489-.376*t,-.482,not t)
        stations=[station(i*w,-ESPLANADE,LAND) for i in range(-3,4) if bool(t)==bool(i)]
        distribute(root,s,"west-french-windows" if t else "terrace-door",stations)
    s=skin()
    terrace_pier(s,h-.462)
    distribute(root,s,"upper-wall-pilasters",[station(w*(i-3.5),-ESPLANADE,LAND) for i in range(8)])
    s=skin()
    for d in (-1,1):
        width=TWIN-3.5*w
        block_d(s,"block",d*(TWIN+3.5*w)*.5,ESPLANADE-1.249,ESPLANADE+.063,LAND-.224,E-.104,width)
        for j in range(10):
            h1=LAND+j*(E-LAND)*.1
            quad(s,"rock",d*(TWIN+3.5*w)*.5,h1+.409,ESPLANADE+.079,width,.798,.102)
    for a,b,y,k in ((-.853,.418,.464,"rock"),(-.45,.181,.714,"white"),(-.278,.184,.806,"fillet"),
                 (-.103,.103,.949,"white"),(.0,.141,1.073,"georgia")):
        quad(s,k,0,E+a+b/2,ESPLANADE+y*.354,2*TWIN,b,y)
    for j in range(127):
        quad(s,"georgia",(j-63)*.333,E-.604,ESPLANADE+.445,.171,.211,.346)
    finish(s,"west-terrace-brow",root)
    s=skin()
    frieze_rail(s,TWIN*2,E+.072,ESPLANADE-.103,.647,8)
    finish(s,"overlook",root)

# Assembly: exedra
def exedra(root):
    rr,delta,pivot=niche_axes()
    w=2*rr*sin(delta/2)/cos(delta/2)
    h=LAND-FRONT
    s=skin()
    arch_opening(s,w,h-.262,1.519,2.605)
    arch_panel(s,"grotto",0,-.692,0,1.535,2.606,.191)
    for i in range(14):
        for j in range(11):
            u=(j-5)*.319+.081*(i%2)
            z=i*.229+.118
            if abs(u)>1.391:continue
            if z>2.44 and hypot(z-2.441,u)>1.31:continue
            quad(s,"ore" if (i+j)%3 else "roof",u,z,-.646,.31,.218,.123)
    vault(s,"groove",0,-.299,2.605,1.457,.089,.29)
    vault(s,"georgia",0,.183,2.605,1.515,.266,.338)
    for j in range(1,10):
        a=j*pi/10
        face_line(s,"white",1.525*cos(a),2.605+1.525*sin(a),
                  1.785*cos(a),2.605+1.785*sin(a),.189,.033,.021)
    for b,t,d,k in ((.51,.139,.182,"white"),(.392,.162,.293,"rock"),
            (.239,.16,.421,"white"),(.097,.187,.479,"fillet")):
        quad(s,k,0,h-b+t/2,d*.183,w+d*.119,t,d*1.391)
    places=[]
    posts=[]
    for i in range(7):
        a=(i-3)*delta
        places.append(station(rr*sin(a),rr*cos(a)-pivot,FRONT,-a))
    distribute(root,s,"garden-recesses",places)
    s=skin()
    terrace_pier(s,h-.814)
    for j in range(8):
        a=(j-3.5)*delta
        posts.append(station(rr*sin(a),rr*cos(a)-pivot,FRONT,-a,(.647,.674,1)))
    distribute(root,s,"exedra-piers",posts)
    s=skin()
    arc=[((rr-.16)*sin(t),(rr-.16)*cos(t)-pivot) for t in circle(-3.5*delta,3.5*delta,7)]
    p=[(-TWIN,-ARCD)]+arc+[(TWIN,-ARCD),(TWIN,-ESPLANADE+1.039),(-TWIN,-ESPLANADE+1.039)]
    panel(s,"block",p,LAND-.264,LAND-.146)
    panel(s,"flag",p,LAND-.151,LAND)
    p=[((rr+1.045)*sin(t),(rr+1.045)*cos(t)-pivot) for t in circle(-3.5*delta,3.5*delta,7)]
    panel(s,"block",[(-TWIN,-ARCD)]+p+[(TWIN,-ARCD),(TWIN,-MID+7.373),(-TWIN,-MID+7.373)],0,LAND-.26)
    finish(s,"semicircular-gallery",root)
    s=skin()
    b=(TWIN+CHORD)*.5
    u=TWIN-CHORD
    for j in range(7):
        t=(LAND-FRONT)/7
        block_d(s,"georgia" if j%3 else "rock",b,MID-1.783,ARCD,FRONT+t*j,FRONT+t*(j+1)-.011,u)
    for x in (12.865,16.884,20.881):
        quad(s,"white",x,(LAND+FRONT)*.5,ARCD+.137,.293,LAND-FRONT,.409)
    for z,h,k in ((FRONT,.326,"georgia"),(LAND-.612,.18,"white"),(LAND-.368,.108,"fillet"),(LAND-.134,.161,"white")):
        quad(s,k,b,z,ARCD+.146,u+.173,h,.719)
    pair_mesh(root,s,"west-returns")
    s=skin()
    frieze_rail(s,u,LAND,ARCD+.033,.539,2)
    pair_mesh(root,s,"lateral-parapet",b)
    s=skin()
    frieze_rail(s,w,0,0,.537,1)
    distribute(root,s,"exedra-guard",[(x,y,LAND,a,1) for x,y,z,a,q in places])
    s=skin()
    urn(s)
    distribute(root,s,"copper-planters",[(x,y,LAND+1.072,a,1) for x,y,z,a,q in posts]
                +[station(d*t,-ARCD,LAND+1.08) for d in (-1,1) for t in (17.109,20.453)])

# Assembly: retaining_walls
def retaining_walls(root):
    s=skin()
    bal=skin()
    for x,y,a,w,h,n in wall_segments():
        b,c=len(s["v"]),len(bal["v"])
        olms_ashlar(s,w,h)
        frieze_rail(bal,w-.412,E,-.248,.597,n)
        spin_at(s,b,a,x,y)
        spin_at(bal,c,a,x,y)
    pair_mesh(root,s,"marble-revetment")
    pair_mesh(root,bal,"west-parapets")
    s=skin()
    x=TERRACE-.51
    a,b=-APRON-.088,42.054
    frieze_rail(s,b-a,E,0,.639,16)
    spin_at(s,0,pi/2,x,(a+b)*.5)
    for q in (a,-24.137,0,24.14,b):
        quad(s,"georgia",x,E+.618,-q,1.013,1.421,1.319)
        quad(s,"fillet",x,E+1.388,-q,1.017,.172,1.455)
    pair_mesh(root,s,"end-parapets")
    # Banded section plinth. The slice marking the project limit has
    # a different finish from the historic marble terrace above it.
    s=skin()
    ground_bands(s,2*TERRACE-.512,E)
    spin_at(s,0,pi,0,78.327)
    finish(s,"east-section",root,display_layer="ground")
    s=skin()
    a,b=-APRON+.034,78.515
    ground_bands(s,b-a,E)
    spin_at(s,0,pi/2,TERRACE-.212,(a+b)*.5)
    pair_mesh(root,s,"cut-ground",display_layer="ground")

# Assembly: paving
def paving(root):
    s=skin()
    # West entrance. Maintain a free walkway across the portico and
    # a contrasting strip around each change of level.
    for d in (-1,1):
        for j in range(3):
            a=d*(j*6.852+3.426)
            block_d(s,"deck",a,41.729,71.77,E-.034,E+.004,6.774)
        for x,w in ((28.571,11.722),(55.372,6.337),(86.245,41.138),(116.471,8.151)):
            for y in (47.263,48.872,50.155):
                quad(s,"sill",d*x,E-.015,y,w,.081,.081)
        for a in (7.416,14.691,23.826,45.981,60.698,111.642,118.312):
            block_d(s,"grout",d*a,41.661,55.078,E-.028,E+.034,.062)
        for u in (31.127,52.16,86.11,112.91):
            quad(s,"peach",d*u,E-.016,52.669,23.322,.042,1.36)
    for i in range(27):
        v=42.041+i*1.087
        quad(s,"grout",0,E-.021,v,42.67 if v>54 else 48.867,.061,.029)
    for i in range(-18,19):
        quad(s,"sill",i*1.115,E-.017,57.126,.022,.063,29.811)
    for j in range(14):
        z=LAND+.006
        d=ESPLANADE+.872+j*.861
        quad(s,"grout",0,z,d,41.613,.013,.024)
    for j in range(-16,17):
        block_d(s,"sill",j*1.211,ESPLANADE+.272,MID-4.382,LAND-.027,LAND+.017,.017)
    finish(s,"west-paving",root)
    s=skin()
    # A banded brick plaza with a limestone border.
    for d in (-1,1):
        for x,w,q in ((19.94,4.608,31.154),(65.485,5.242,37.116),(115.71,6.68,37.632)):
            block_d(s,"street",x*d,-78.233,-q,E-.052,E+.021,w*2)
            for b in (-1,1):
                block_d(s,"fillet",x*d+w*b,-78.319,-q,E-.034,E+.038,.217)
    for n,a,b,y,d in ((5,0,6.037,56.81,5),(19,0,6.452,68.56,2)):
        for i in range(n):
            x=a+(i-n/2+.5)*b
            for m in range(d):
                t=(67.244-y)/5 if n==5 else 4.632
                q=y+(m+.5)*t
                k=("porphyry","peach","porphyry","porphyry")[(m*13+5*i)%4]
                quad(s,k,x,E,-q,b-.112,.082,t-.087)
                for j in range(max(1,int(t/.273))):
                    v=y+m*t+.144+j*.273
                    quad(s,"grout",x,E+.034,-v,b-.126,.017,.014)
    for j in range(14):
        v=37.74+j*2.917
        for d in (-1,1):
            quad(s,"stone",d*73.244,E-.007,-v,110.313,.051,.118)
    for d in (-1,1):
        for z in (30.45,60.594,78.091):
            quad(s,"rock",43.984*d,E+.006,-z,36.816,.036,.268)
    finish(s,"brick-court",root)

# Assembly: visitor_lights
def visitor_lights(root):
    s=skin()
    a,b=26.153,59.891
    p,q=37.722,58.978
    panel(s,"street",[(a-.415,p+2.661),(a+2.181,p-.463),(b+.437,p-.463),
                        (b+.437,q+.391),(a-.415,q+.391)],E-.091,E+.041)
    panel(s,"grass",[(a,p+2.697),(a+2.208,p),(b,p),(b,q),(a,q)],E+.036,E+.193)
    for a1,b1 in (((a,p+2.696),(a+2.208,p)),((a+2.208,p),(b,p)),((b,p),(b,q)),
              ((b,q),(a,q)),((a,q),(a,p+2.696))):
        beam(s,"rock",(*a1,E+.15),(*b1,E+.15),.299,.317)
    for i in range(2):
        for j in range(4):
            block_d(s,"fillet",30.885+i*13.336+2.775*j,-32.376,-31.412,E-.092,E+.673,2.753)
            block_d(s,"stone",30.885+i*13.336+2.775*j,-32.471,-31.33,E+.642,E+.793,2.79)
    pair_mesh(root,s,"east-green")
    s=skin()
    quad(s,"porphyry",0,.196,0,8.704,.291,8.764)
    quad(s,"graphite",0,.325,0,6.893,.326,6.896)
    quad(s,"lead",0,.439,0,6.584,.191,6.581)
    for i in range(6):
        for j in range(6):
            quad(s,"copper" if (i+j)%4 else "verdigris",(i-2.5)*1.06,.511,(j-2.5)*1.06,1.039,.076,1.039)
    for d in (-1,1):
        for i in range(13):
            quad(s,"plinth",d*3.974,.297,(i-6)*.63,.043,.147,.605)
            quad(s,"plinth",(i-6)*.63,.296,d*3.974,.607,.148,.045)
    distribute(root,s,"plaza-glass",[station(d*t,49.176,E) for d in (-1,1) for t in (31.684,54.642)])

# Assembly: fountain_basins
def fountain_basins(root):
    # In the open west court, the lower pan rests on small, dark red
    # columns. The surrounding basin has a separate circular coping.
    s=skin()
    h=FRONT
    drum(s,"stone",6.557,h-.082,h+.164,144)
    turn(s,"limestone",[(6.472,h+.136),(6.486,h+.396),(6.512,h+.452),(6.531,h+.532),
           (6.521,h+.579),(6.488,h+.631),(6.345,h+.664),(6.121,h+.675),(6.096,h+.616),
           (6.094,h+.581),(6.147,h+.504),(6.197,h+.497),(6.197,h+.136),(6.472,h+.136)],144)
    ring(s,"groove",6.479,h+.183,.012,144,6)
    for i in range(32):
        a=tau*i/32
        tube(s,"sill",[radial(a,r,h+z) for r,z in ((6.498,.427),(6.526,.569),
                    (6.466,.636),(6.342,.664),(6.103,.676))],.011,5)
    drum(s,"pool",6.196,h+.139,h+.536,144)
    for j in range(74):
        a=j*.41
        z=h+.534+.003*sin(j)
        r=2.53+3.621*abs(sin(j*2.025))
        ring(s,"water" if j%5 else "froth",r,z,.007,12,4,arc=(a,a+.107+.14*cos(j)**2))
    finish(s,"fountain-pool",root,(0,-BOWL,0))
    s=skin()
    turn(s,"black-marble",[(1.911,1.433),(1.918,1.762),(1.881,1.791),(1.887,1.974),
              (1.837,2.036),(1.799,2.088),(1.719,2.112),(0,2.113)],12,smooth=False)
    turn(s,"honey",[(0,2.917),(1.364,2.917),(1.407,2.964),(1.611,2.987),
             (1.858,3.056),(2.051,3.117),(2.118,3.153),(2.112,3.208),(2.087,3.222),
             (2.107,3.254),(2.153,3.303),(2.146,3.351),(2.121,3.387),(2.068,3.411),
             (1.989,3.382),(1.951,3.239),(1.692,3.186),(.501,3.184),(0,3.083)],12,smooth=False)
    drum(s,"pool",1.993,3.202,3.345,24)
    drum(s,"black-marble",.618,1.912,3.001,38)
    for j in range(10):
        a=j*tau/10+.247
        x,y=polar(1.323,a)
        drum(s,"black-marble",.223,2.084,2.227,16,(x,y,0))
        turn(s,"rossa",[(.186,2.213),(.16,2.292),(.166,2.668),(.185,2.739)],19,(x,y,0))
        turn(s,"honey",[(.181,2.719),(.188,2.743),(.219,2.77),(.189,2.794),
            (.238,2.867),(.278,2.884),(.282,2.937)],19,(x,y,0))
        for i in range(7):
            t=i*tau/7
            oval(s,"sunstone",(x+.21*cos(t),y+.21*sin(t),2.824),(.039,.037,.062),6,4)
    turn(s,"sunstone",[(.526,3.143),(.541,3.407),(.534,3.441),(.501,3.472),(.476,3.498),
            (.442,3.579),(.414,3.591),(.409,3.78),(.457,3.811),(.462,3.893),
            (.437,3.938),(.466,3.996),(.624,4.031),(.738,4.091),(.789,4.166),
            (.793,4.206),(.773,4.253),(.716,4.244),(.691,4.166),(.372,4.093),(0,4.061)],58)
    ring(s,"honey",.753,4.245,.031,48)
    ring(s,"honey",.474,3.477,.041,46)
    drum(s,"water",.708,4.097,4.226,42)
    drum(s,"moss",.068,4.033,4.331,27)
    finish(s,"paired-trays",root,(0,-BOWL,0))

# Assembly: water_study
def water_study(root):
    # Centre jet and ballistic drops model one still instant. Bulb
    # size and curvature are deliberately varied to break up reflections.
    s=skin()
    stream=[1873]
    tube(s,"jet",[(.02*cos(t*18),.024*sin(t*15),4.247+1.978*t)
        for t in circle(0,1,17)],[.029+.018*(i/17) for i in range(18)],9)
    for i in range(49):
        a=i*2.399963
        q=sample(stream,.137,.698)
        height=sample(stream,1.47,2.241)
        k=("jet","spray","froth","spray")[i%4]
        pts=[radial(a,.031+t*q*.228,4.241+height*t*(2-t)) for t in circle(0,.879,9)]
        if i%3==0:tube(s,k,pts,.012,5)
        for j in range(24):
            t=.671+.047*j+sample(stream,-.021,.023)
            r=.026+t*q*.234+sample(stream,-.037,.022)*t
            z=4.263+height*t*(2-t)+sample(stream,-.052,.047)
            u,v=polar(r,a)
            b=sample(stream,.007,.024)
            oval(s,k,(u,v,z),(b,b,b*(1+(t-1)**2*4)),5,3)
    for j in range(12):
        a=j*tau/12
        for i in range(4):
            u=a+sample(stream,-.017,.019)
            for q in range(14):
                t=(q+sample(stream,.1,.89))/14
                p=radial(u,2.146+t*.21,3.328-t*t*1.691)
                oval(s,"jet" if q%3 else "spray",p,(.011,.014,.052*t+.009),5,3)
        ring(s,"froth",.217,1.663,.011,17,5,radial(a,2.364,0))
    finish(s,"west-spray",root,(0,-BOWL,0))

# Assembly: sheared
def sheared(root):
    s=skin()
    front_bed(s)
    pair_mesh(root,s,"stone-flowerbeds")
    rr,delta,pivot=niche_axes()
    s=skin()
    topiary(s,1856)
    places=[]
    for i in range(7):
        a=(i-3)*delta
        places.append(station((rr-.956)*sin(a),(rr-.956)*cos(a)-pivot,FRONT,
             .217+1.872*i,1+.039*cos(i*13.21)))
    distribute(root,s,"clipped-trees",places)
    s=skin()
    for j in range(9):
        a=(j-4)*delta*.864
        n=len(s["v"])
        quad(s,"loam",0,.063,0,3.278,.144,2.723)
        quad(s,"run",0,.142,1.447,3.197,.239,.236,.019)
        spin_at(s,n,-a,(rr-1.101)*sin(a),(rr-1.101)*cos(a)-pivot,FRONT)
    finish(s,"tree-beds",root)

# Assembly: flower_gardens
def flower_gardens(root):
    for variant in range(2):
        s=skin()
        flowers(s,145+137*variant,not variant)
        items=[]
        for d in (-1,1):
            for j in range(10):
                x=8.938+j*1.14
                for i in range(12):
                    y=94.067+i*1.208
                    if y>=102.201 and x<7.346+sqrt(max(0,5.9**2-(107.884-y)**2)):continue
                    if variant==(i*j+i+j+1)%2:
                        items.append(station(d*x,-y,FRONT+.303,i*2.111+j*1.771,1.027+.058*cos(j*i+3)))
        distribute(root,s,"tulips" if not variant else "violet-bed",items)

# Assembly: hill_grove
def hill_grove(root):
    # The two sides of the terrace have different groups of trees.
    positions=[(46.838,83.469,15.72),(51.863,93.601,18.238),(66.511,75.099,14.977),
               (73.179,83.772,19.559),(89.221,61.851,7.173),(113.111,71.84,10.122),
               (-43.937,94.612,17.011),(-62.258,86.178,12.244),(-69.481,83.151,18.446),
               (-103.64,73.861,11.652),(-112.51,68.023,14.155)]
    for j in range(2):
        s=elm(477+j*123)
        places=[station(x,-d,grade(d)-.072,i*.729,(h*1.121,h*1.059,h))
                  for i,(x,d,h) in enumerate(positions) if i%2==j]
        distribute(root,s,"terrace-elms" if not j else "terrace-grove",places)
    s=skin()
    for j in range(16):
        x=64.143+j*3.563
        d=58.161+1.143*cos(j*.477)
        z=grade(d)
        stream=[4366+j*117]
        for t in (-1,0,1):
            crown(s,(x+t,-d,z+.461),(1.462,.947,1.084),j%3,stream)
    pair_mesh(root,s,"terrace-shrubs")

# Assembly: rotunda_paving
def rotunda_paving(root):
    # The centre marker and circular bands are separate from the structure.
    s=skin()
    stones=("sandstone","buff","clay","tan","cream")
    for k,c in zip(stones,("c7b69e","cfbea5","baa894","c4b3a2","d8cab7")):
        paint(k,c,.012,.676)
    paint("creek","726453",.017,.697)
    paint("wax","665549",.093,.249)
    paint("seneca","725643",.072,.307)
    paint("sepia","765f4e",.082,.272)
    paint("umber","5c4739",.064,.276)
    paint("brown","705443",.063,.345)
    paint("stone-marker","efead6",.084,.301)
    drum(s,"creek",R+.24,FIRST-.246,FIRST-.011,192)
    drum(s,"stone-marker",.293,FIRST-.074,FIRST,80,bevel=.003)
    annulus(s,"gold",.292,.307,FIRST-.05,FIRST,80)
    for i in range(23):
        r=.309+i*.627
        n=4*max(2,round(tau*(r+.3)/3.902))
        for j in range(n):
            a=tau*(j+.5*(i%2))/n
            k=("wax","sepia","seneca","umber","brown","sepia","wax")[(i*i+71*j+i*j+3*i)%7]
            annulus(s,k,r,r+.6225,FIRST-.03,FIRST,2+round(140/n),
                    (a+.0026/r,a+tau/n-.0026/r))
    finish(s,"sandstone-floor",root)
    s=skin()
    # Joint staggering, not a uniform grid. Door jambs cover the internal
    # returns. Eight paired piers carry a continuous circular cornice.
    for i in range(20):
        z=FIRST+.29+i*.5094
        n=(53,46,51,48,50)[i%5]
        for j in range(n):
            a=tau*(j+.359*i)/n
            k=stones[(j*j+2*i+3*i*i+2*j*i+j)%5]
            annulus(s,k,R+.12,R+.214,z,z+.502,4,(a,a+tau/n-.00051))
    veneer(s,"creek",R+.17,.271,.346,10.215)
    veneer(s,"clay",R+.041,0,.48,.308)
    veneer(s,"buff",R-.007,.307,.416,.072)
    veneer(s,"sandstone",R+.026,10.421,.462,.202)
    veneer(s,"cream",R-.108,10.592,.514,.145)
    finish(s,"aquia-courses",root)
    s=skin()
    # Flutes run from a cavetto over the plinth to the square abacus.
    for x0 in (-1,1):
        n=len(s["v"])
        for z,t,w,d,k in ((0,.202,1.181,.385,"clay"),(.199,.161,1.109,.378,"buff"),
                    (.359,.038,1.084,.33,"cream"),(.396,.224,.984,.293,"tan"),
                    (.613,.084,1.044,.319,"sandstone"),(.691,9.011,.916,.203,"sandstone"),
                    (9.686,.067,.994,.278,"cream"),(9.748,.269,.943,.242,"buff"),
                    (10.013,.041,1,.269,"cream"),(10.049,.066,1.049,.318,"buff"),
                    (10.111,.117,1.148,.369,"cream"),(10.221,.214,1.211,.41,"tan"),
                    (10.429,.048,1.266,.442,"cream")):
            quad(s,k,0,FIRST+z+t/2,-R+d/2-.203,w,t,d+.117,.009)
        for i in range(7):
            x=(i-3)*.121
            rows=[]
            for j in range(10):
                v=j*pi/9
                q=x+.046*cos(v)
                r=R-.126+.028*sin(v)
                rows.append([(q,r,FIRST+.704),(q,r,FIRST+9.694)])
            loft(s,"buff",rows,closed=False)
            if i<6:quad(s,"cream",x+.0605,FIRST+5.197,-R+.091,.028,8.986,.071)
        for side in (-1,1):
            quad(s,"tan",side*.436,FIRST+5.194,-R+.079,.045,8.989,.096)
        spin_at(s,n,x0*.13742)
    cyclic(root,s,"doric-sandstone",8)

# Assembly: rotunda_doors
def rotunda_doors(root):
    # North/south through doors alternate with the lower corner entrances.
    # Only the visible threshold and a lit inner leaf are depicted.
    paint("doorlight","f1bf78",.035,.363,light=.847)
    paint("mahogany","532d24",.114,.394)
    paint("lockwood","332325",.086,.265)
    paint("applique","ad8644",.554,.347)
    for j in range(2):
        s=skin()
        w,h=(2.013,4.061) if j==0 else (1.799,3.697)
        z=FIRST+h/2
        y=-R+.012
        quad(s,"lockwood",0,z,y-.057,w+.097,h,.109)
        for k,a,t,d in (("mahogany",.064,.069,.105),("cream",.078,.135,.117),
                        ("buff",.091,.183,.218),("clay",.035,.247,.172)):
            for side in (-1,1):quad(s,k,(w+a)/2*side,z,y+t,a,h,d,.007)
            quad(s,k,0,FIRST+h+a/2,y+t,w+2*a,a,d,.01)
            w+=2*a
            h+=a
            z+=a/2
        for dz,dw,depth,k in ((.14,.13,.395,"tan"),(.129,.17,.53,"buff"),
                         (.073,.26,.65,"cream"),(.13,.29,.68,"tan")):
            quad(s,k,0,FIRST+h+dz/2,y+.232,w+dw,dz,depth,.016)
            h+=dz
        p=skin()
        o=skin()
        u=1.991 if j==0 else 1.778
        v=4.01 if j==0 else 3.645
        for a in (-1,1):
            x=a*u*.25
            for surf in (o,p):
                quad(surf,"mahogany",x,FIRST+v-.387,y+.023,u*.499,.771,.061,.024)
                frames(surf,"oak",x,y+.062,FIRST+v-.368,u*.349,.524,.041,.063)
                if a==1:quad(surf,"mahogany",0,FIRST+v-.779,y+.021,u,.103,.098)
            quad(o,"oak",x,FIRST+v*.5-.394,y+.012,u*.499,v-.774,.042)
            for dx in (-1,1):
                for z0,b in ((.456,.582),(1.337,.823),(2.364,.824)):
                    frames(o,"mahogany",x+dx*u*.112,y+.046,FIRST+z0,u*.15,b,.052,.061)
                    quad(o,"mahogany",x+dx*u*.112,FIRST+z0,y+.032,u*.127,b-.067,.054,.007)
            oval(o,"applique",(a*.098,-y-.141,FIRST+1.135),(.064,.071,.064),12,7)
            quad(p,"applique",a*(u/2-.109),FIRST+(v-.731)/2,y+.039,.159,v-.758,.054)
            quad(p,"honey",a*(u/2-.142),FIRST+(v-.748)/2,y+.078,.094,v-.753,.057)
            frames(p,"applique",x,y+.021,FIRST+1.24,u*.285,2.36,.033,.035)
        quad(p,"doorlight",0,FIRST+(v-.667)/2,y+.012,u-.176,v-.66,.067)
        for a in (-1,1):
            for i in range(4):
                x=a*(.065+.093*i)
                oval(p,"gilt",(x,-y-.086,FIRST+v-1.034+.041*i),(.041,.036,.117),8,6)
        for side in (-1,1):
            for i in range(3):
                u0=side*(u/2-.259-i*.108)
                t=FIRST+v-.809
                low=FIRST+.033+i*.127
                quad(p,"bracket" if i==0 else "honey",u0,(low+t)/2,y+.093,.068,t-low,.038)
                quad(p,"gold",u0,(low+t)/2,y+.112,.016,t-low,.016)
                for k0,a0 in ((low,.075),(low+.083,.048),(t-.184,.13),(t-.088,.083)):
                    quad(p,"applique",u0,k0,y+.114,.102,a0,.024)
        for i in range(5):
            quad(p,"gilt",0,FIRST+.061*i,y+.136,.912,.036,.024)
        # Reuse the door surrounds while alternating open and closed leaves.
        # A common high bas relief or a tall narrow sculptural plaque.
        b=-R+.155
        if j:
            tablet(s,0,b,FIRST+7.512,1.524,3.832)
            for a in (-1,1):
                vpath(s,"clay",[(a*.542,FIRST+5.611),(a*.381,FIRST+6.812),
                      (a*.557,FIRST+8.359),(a*.322,FIRST+9.284)],b+.103,[.166,.082,.063,.028])
                for i in range(3):
                    vpath(s,"tan",[(a*.54,FIRST+8+i*.353),(-a*.08,FIRST+8.518+i*.32)],
                          b+.119,[.088,.033],6)
        else:
            tablet(s,0,b,FIRST+7.916,1.881,2.296)
            hall_leaves(s,"plinth",0,b+.168,FIRST+5.713,.302,19)
            oval(s,"creek",(0,-b-.218,FIRST+5.707),(.2,.047,.318),18,8)
            for a in (-1,1):
                spiral(s,"clay",a*.441,FIRST+5.374,b+.122,.133,a,.044)
        cyclic(root,s,"main-reveal" if j==0 else "corner-reveal",4,pi*j/4)
        # Bright portals alternate with dark panels opposite the visitor.
        for leaf,label,offset in ((p,"through",0),(o,"casement",pi/2)):
            cyclic(root,leaf,("main-" if j==0 else "corner-")+label,2,j*pi/4+offset)

# Assembly: rotunda_sculpture
def rotunda_sculpture(root):
    paint("sign","ebddbe",.011,.512)
    paint("dark-ore","343534",.474,.417)
    paint("gunmetal","655241",.654,.429)
    paint("verdigris-figure","627059",.58,.496)
    for j in range(10):portrait_figure(root,j)

# Assembly: later_presidents
def later_presidents(root):
    for j in range(10):attributes_and_base(root,j)

# Assembly: bronze_and_marble
def bronze_and_marble(root):
    for j in range(10,12):portrait_group(root,j)

# Assembly: doorway_reliefs
def doorway_reliefs(root):
    for j in range(4):
        s=skin()
        y=-R+.254
        h=FIRST+6.811
        for i in range(3):
            n=len(s["v"])
            carving(s,("buff","cream","tan")[i],(i-1)*.547,0,h+.113*(i%2),
                    (1.761,1.942,1.454)[i],"dress" if (i+j)%2==1 else "stand",
                    pose(("reach","point","rest","teach")[(i+j)%4]),(1-i)*.245,(1-i)*.456,i)
            shrink(s,n,1,.257,1,0,-y-.054)
        finish(s,"landing-relief-"+str(j+1),root,az=j*pi/2)
    for j in range(2):
        s=skin()
        n=len(s["v"])
        y=-R+.293
        carving(s,"tan",-.196,0,FIRST+5.634,2.676,"dress" if j else "coat",
                pose("point" if j else "teach"),.131,-.215,2 if j else 0)
        carving(s,"cream",.309,0,FIRST+5.638,1.968,"kneel",pose("anchor"),-.169,.172,0)
        shrink(s,n,.866,.308,1,0,-y-.068)
        cyclic(root,s,"portrait-relief-"+str(j+1),2,pi/4+j*pi/2)

# Assembly: rotunda_furniture
def rotunda_furniture(root):
    paint("tuft","572331",.126,.349)
    paint("leather","441c25",.089,.313)
    s=skin()
    for side in (-1,1):
        x=side*1.354
        y=-R+1.017
        for d in (-1,1):
            for j in (-1,1):
                u=x+j*.875
                q=y+d*.28
                quad(s,"mahogany",u,FIRST+.192,q,.069,.395,.072,.011)
                spindle(s,"mahogany",u,-q,FIRST+.02,.251,.046,8)
            quad(s,"mahogany",x+d*.912,FIRST+.671,y-.272,.082,.69,.091,.012)
            oval(s,"applique",(x+d*.914,-y+.271,FIRST+1.015),(.032,.036,.036),8,6)
        quad(s,"mahogany",x,FIRST+.346,y,1.892,.149,.732,.026)
        quad(s,"leather",x,FIRST+.456,y,1.813,.162,.713,.069)
        box(s,"tuft",(x,-y+.234,FIRST+.72),(1.792,.169,.59),bevel=.082,tilt=-.084)
        quad(s,"mahogany",x,FIRST+1.018,y-.257,1.925,.039,.191,.015)
        for i in range(12):
            for j in range(3):
                q=x+(i-5.689)*.147+.059*(j%2)
                t=FIRST+.639+j*.129
                oval(s,"leather",(q,-y+.159+j*.009,t),(.098,.039,.087),8,4)
                oval(s,"mahogany",(q-.068,-y+.134+j*.009,t-.058),(.016,.01,.016),6,4)
        for i in range(25):oval(s,"bracket",(x+(i-12)*.074,-y-.364,FIRST+.374),(.011,.007,.011),6,4)
    y=-R+1.223
    quad(s,"mahogany",0,FIRST+.144,y,.622,.287,.58,.021)
    for k,d,w,h,y0,b in (("lockwood",.12,.669,1.061,0,0),
                           ("gilt",.039,.622,1.022,-.064,0),
                           ("sign",.019,.593,.977,-.08,.007)):
        box(s,k,(0,-y+y0,FIRST+.782+b),(w,d,h),tilt=-.158)
    for i in range(12):
        quad(s,"tan",0,FIRST+1.079-i*.043,y+.044+.007*i,.367+.069*sin(i+4),.01,.015)
    cyclic(root,s,"leather-benches",8,pi/8)
    s=skin()
    for i in range(6):
        x=6.553+i*1.277
        y=.98
        turn(s,"applique",[(.153,0),(.149,.019),(.115,.044),(.059,.065),(.038,.123),
                           (.019,.163),(.014,.918),(.04,.949),(.038,.973)],16,(x,y,FIRST))
        oval(s,"gilt",(x,y,FIRST+1.022),(.054,.053,.066),10,7)
        if i<5:
            tube(s,"tuft",[(x+1.277*t,y,FIRST+.924-.323*4*t*(1-t)) for t in circle(0,1,15)],.023,7)
    cyclic(root,s,"rope-barrier",4)

# Assembly: painting_cases
def painting_cases(root):
    # Eight large canvases, 18 by 12 feet, individually stretched flat
    # over chords of the circular sandstone wall.
    s=skin()
    x,y,z=0,-R+.336,FIRST+3.741
    w,h=18*FT,12*FT
    quad(s,"mahogany",x,z,y-.054,w+.501,h+.468,.197,.062)
    r=0
    for k,t,d,dep in (("gilt",.022,.114,.035),("applique",.031,.121,.046),
                    ("gold",.041,.162,.049),("applique",.072,.158,.104),
                    ("gilt",.047,.204,.039),("gold",.023,.182,.038),
                    ("applique",.053,.128,.14)):
        frames(s,k,x,y+d,z,w+2*r,h+2*r,t,dep)
        r+=t
    for a in (-1,1):
        for v in (-1,1):
            petal(s,"gilt",a*(w/2+.123),y+.228,z+v*(h/2+.123),.121,8,True)
        for j in range(34):
            x0=(j-16.5)*.162
            t=z+a*(h/2+.133)
            vpath(s,"gilt",[(x0-.062,t-.032),(x0,t+.017),(x0+.031,t+.039)],y+.221,[.018,.032,.014],6)
            oval(s,"gilt",(x0+.053,-y-.221,t-.024),(.017,.013,.016),7,3)
        x0=a*(w/2+.133)
        rod(s,"gilt",(x0,-y-.193,z-h*.45),(x0,-y-.193,z+h*.45),.081,18)
        tube(s,"applique",[(x0+.081*cos(t),-y-.193+.081*sin(t),z+(t/(tau*4)-.5)*h*.879)
               for t in circle(0,tau*4,77)],.018,6)
        for v in (-1,1):
            for k in range(3):
                ring(s,"gilt",.087,z+v*(h*.445+.035*k),.017,16,6,(x0,-y-.193,0))
    cyclic(root,s,"fluted-gilding",8,pi/8)

# Assembly: carved_cartouches
def carved_cartouches(root):
    for j in range(2):
        s=skin()
        z=FIRST+7.995
        y=-R+.014
        # Curved plaques, built in short segments to respect the inner wall.
        for i in range(26):
            x=(i-12.5)*.202
            quad(s,"creek",x,z,y,.206,1.577,.129)
            for a in (-1,1):
                for k,b,t,d in (("clay",.773,.098,.064),("cream",.852,.067,.129),("tan",.954,.168,.072)):
                    quad(s,k,x,z+a*b,y+d,.205,t,.106)
        for a in (-1,1):
            for k,b,t,d in (("clay",2.641,.093,.064),("cream",2.705,.067,.129),("tan",2.786,.168,.072)):
                quad(s,k,a*b,z,y+d,t,2.023,.108)
        if j==0:
            for a in (-1,1):
                for v in (-1,1):
                    for i in range(3):
                        x=a*(.699+i*.749)
                        spiral(s,"tan",x,z+.368*v,y+.108,.318,a*v,.058)
                        petal(s,"cream",x,y+.141,z+.312*v,.166,7,True)
                    q=curve([(a*.171,z+.546*v),(a*.454,z-.51*v),(a*.817,z-.495*v),
                             (a*1.086,z+.476*v),(a*1.524,z+.561*v),(a*1.947,z-.412*v),
                             (a*2.281,z-.565*v),(a*2.484,z-.432*v)],5)
                    vpath(s,"buff",q,y+.143,.058,6)
            for i in range(-1,2):petal(s,"cream",i*1.864,y+.201,z,.327,9,True)
        else:
            for i in range(-1,2):
                x=i*1.803
                hall_leaves(s,"buff",x,y+.144,z,.546)
                if i:spiral(s,"clay",x,z,y+.134,.397,i,.051)
                else:
                    oval(s,"cream",(0,-y-.122,z),(.44,.078,.47),32,12)
                    n=len(s["v"])
                    model_head(s,"rock",0,0,z,.29,1.412)
                    shrink(s,n,1,.374,1,0,-y-.234)
            for a in (-1,1):
                for j0 in range(7):
                    r=j0*.19
                    xa=a*(.647+.081*cos(j0))
                    vpath(s,"buff",[(a*.664,z-.58),(xa+.16*a,z-.371+r*.47),
                                    (a*(.971+.217*cos(2*r)),z-.467+r*.974)],
                                    y+.189,[.058,.102,.018],6)
        wrap_inside(s,0)
        cyclic(root,s,"sandstone-scrolls" if j==0 else "bust-garlands",4,pi/8+pi*j/4)

# Assembly: frieze_mouldings
def frieze_mouldings(root):
    paint("caisson","d7bb91",.069,.56)
    paint("ivory-lime","eadbbf",.046,.581)
    paint("rose","a36858",.085,.619)
    paint("russet","856759",.031,.717)
    paint("buff-gold","c39758",.365,.523)
    paint("plaster","e8e2d6",.026,.608)
    paint("ivory-shade","c6b79e",.036,.62)
    s=skin()
    # Above Bulfinch's lower 48 feet, a graduated ring of wreaths,
    # recessed red inlays, the history belt, and the visitors' gallery.
    for k,r,z,h in (("clay",14.582,10.714,.414),("cream",14.448,11.105,.159),
                      ("buff",14.312,11.24,.102),("sandstone",14.438,11.339,1.371),
                      ("clay",14.318,12.668,.142),("cream",14.142,12.797,.161),
                      ("tan",13.984,12.923,.187),("clay",13.993,13.074,.576),
                      ("buff",13.804,13.646,.358),("cream",13.718,13.997,.25),
                      ("tan",13.596,14.243,.173),("sandstone",13.457,14.414,.217),
                      ("plaster",14.261,14.628,2.416),("plaster",14.017,16.935,.159),
                      ("ivory-shade",13.954,17.118,.287),("plaster",13.951,17.396,.291),
                      ("plaster",14.184,20.205,.218),("ivory-lime",14.037,20.401,.472),
                      ("ivory-shade",14.111,20.852,3.315),("plaster",13.941,23.853,.313),
                      ("plaster",13.789,24.134,.324),("ivory-shade",13.707,24.432,.657),
                      ("ivory-lime",13.491,25.044,.332),("plaster",13.193,25.33,.32),
                      ("ivory-lime",13.031,25.646,.262)):
        veneer(s,k,r,z,14.89-r,h)
    for k,r,z,h,w in (("sandstone",14.56,10.945,.187,.275),
                 ("cream",14.291,12.774,.417,.377),("buff",13.867,13.55,.287,.329),
                 ("cream",13.609,14.178,.277,.237),("plaster",14.285,16.803,.287,.436),
                 ("plaster",14.003,17.342,.229,.216),("ivory-lime",14.157,20.337,.433,.29),
                 ("plaster",14.187,23.41,.569,.308),("plaster",13.868,24.099,.274,.197),
                 ("plaster",13.653,24.974,.47,.309),("ivory-lime",13.437,25.335,.398,.428)):
        cavetto(s,k,r,z,w,h)
    for r,z,t,k in ((14.411,11.115,.074,"cream"),(14.299,12.681,.062,"cream"),
               (13.764,14.127,.082,"tan"),(14.204,14.713,.064,"ivory-lime"),
               (14.152,16.67,.06,"ivory-shade"),(13.989,17.267,.053,"ivory-lime"),
               (13.922,20.643,.063,"ivory-lime"),(14.101,20.993,.066,"plaster"),
               (14.016,23.473,.091,"plaster"),(13.627,24.317,.067,"ivory-lime"),
               (13.411,25.196,.088,"ivory-lime"),(13.068,25.658,.061,"plaster")):
        ring(s,k,r,FIRST+z,t,216,8)
    finish(s,"inner-cornice",root)
    s=skin()
    hall_leaves(s,"clay",0,-14.424,FIRST+11.991,.458,23)
    for j in range(-1,2):
        x=j*.612
        for d in (-1,1):
            for i in range(5):
                t=i*.261
                petal(s,"cream",x+.173*d*sin(t),-14.412,FIRST+11.55+.52*t,.058,5)
    cyclic(root,s,"wreaths",36)
    s=skin()
    for i in range(2):
        x=-.912+i*.612
        for j in range(2):
            a=x+j*1.224
            quad(s,"cream",a,FIRST+13.194,-13.907,.237,.283,.267)
            quad(s,"tan",a,FIRST+13.338,-13.866,.292,.102,.381)
    cyclic(root,s,"lower-dentils",36)
    s=skin()
    for j in range(4):
        a=(j-1.5)*.043633
        plate(s,"plaster",a,13.488,GALLERY-1.221,.287,.41,.56,.013)
        plate(s,"ivory-lime",a,13.427,GALLERY-1.404,.314,.067,.722)
        for b in (-.16,.16):
            plate(s,"ivory-lime",a+b*.123,13.489,GALLERY-1.061,.133,.334,.397)
    cyclic(root,s,"gallery-modillions",36)

# Assembly: frieze_inlays
def frieze_inlays(root):
    # Paired tesseræ are set deeply into the surround, with separate noses
    # at the bottom of the reveal.
    s=skin()
    z=FIRST+15.755
    y=-14.143
    for k,w,b,d,t in (("ivory-shade",.834,.086,.06,.114),("creek",.679,.123,.05,.09),
                    ("plaster",.518,.082,.116,.094),("cream",.389,.053,.081,.107)):
        frames(s,k,0,y+d,z,w,w,b,t)
    quad(s,"rose",0,z,y+.082,.411,.422,.109)
    for side in (-1,1):
        for i in range(4):
            x=(i-1.5)*.181
            for q,t in ((x,side*.389),(side*.389,x)):
                face_line(s,"clay",q-.052,z+t-.037,q+.047,z+t+.049,y+.111,.067,.059)
        for j in range(4):
            u=side*.431
            x=(j-1.5)*.224
            quad(s,"ivory-lime",x,z+u,y+.125,.096,.076,.048)
            quad(s,"ivory-lime",u,z+x,y+.125,.067,.073,.048)
    cyclic(root,s,"rose-insets",72)
    s=skin()
    for j in range(6):
        x=(j-2.5)*.404
        for r,z,t,k in ((13.819,17.221,.129,"ivory-lime"),(13.766,24.522,.137,"plaster"),
                       (13.82,20.633,.124,"ivory-lime"),(14.071,23.074,.087,"plaster")):
            oval(s,k,(x,r,FIRST+z),(.951*t,.661*t,1.169*t),8,4)
    wrap_inside(s,0)
    cyclic(root,s,"egg-and-dart",36)

# Assembly: first_gallery
def first_gallery(root):
    s=skin()
    annulus(s,"clay",13.083,14.737,GALLERY-.044,GALLERY+.004)
    annulus(s,"plaster",13.131,13.605,GALLERY,GALLERY+.164)
    annulus(s,"ivory-lime",13.127,13.641,GALLERY+.158,GALLERY+.196)
    for k,r,z,t,w in (("plaster",13.14,.981,.092,.427),("plaster",13.088,1.069,.083,.509),
                       ("ivory-lime",13.043,1.145,.111,.583),("plaster",13.126,1.245,.061,.434)):
        annulus(s,k,r,r+w,GALLERY+z,GALLERY+z+t,216)
    finish(s,"tour-gallery",root)
    s=skin()
    for i in range(5):
        a=(i-2)*.02134
        spindle(s,"plaster",13.33*sin(a),13.33*cos(a),GALLERY+.182,.822,.119,10)
    cyclic(root,s,"triforium-balusters",36)
    s=skin()
    z=GALLERY+.587
    y=-13.069
    quad(s,"plaster",0,z,y-.296,.918,1.169,.554,.014)
    quad(s,"ivory-lime",0,z+.58,y-.247,1.003,.198,.698,.013)
    quad(s,"plaster",0,z+.693,y-.224,1.072,.119,.739,.012)
    quad(s,"ivory-shade",0,z,y+.013,.614,.599,.063)
    frames(s,"clay",0,y+.04,z,.524,.492,.056,.071)
    frames(s,"plaster",0,y+.081,z,.441,.372,.053,.11)
    quad(s,"rose",0,z,y+.068,.463,.374,.047)
    for i in range(5):
        x=(i-2)*.117
        for side in (-1,1):
            quad(s,"ivory-lime",x,z+side*.283,y+.087,.043,.082,.094)
    cyclic(root,s,"balcony-panel",36,pi/36)

# Assembly: luminous_drum
def luminous_drum(root):
    paint("daylight","d8f0ff",.074,.334,light=1.028)
    paint("sunlight","fff2d3",.052,.322,light=2.523)
    paint("pale-blue","adcee0",.232,.288)
    s=skin()
    annulus(s,"ivory-lime",14.366,R+.096,GALLERY-.047,SPRING)
    for k,r,z,t,w in (("ivory-lime",13.871,-.02,.493,.646),("plaster",13.626,.412,.113,.892),
                    ("ivory-lime",13.594,6.919,.229,.937),("plaster",13.497,7.104,.391,.939),
                    ("ivory-lime",13.255,7.455,.296,1.132),("plaster",13.086,7.718,.226,1.051),
                    ("cream",12.977,7.927,.395,1.43),("plaster",12.684,8.277,.489,1.332)):
        annulus(s,k,r,r+w,GALLERY+z,GALLERY+z+t,216)
    for r,z,t in ((13.796,.392,.093),(13.496,7.043,.088),(13.376,7.46,.131),
                  (13.18,7.661,.065),(12.931,7.888,.104),(12.777,8.427,.082)):
        ring(s,"ivory-lime",r,GALLERY+z,t,216,8)
    finish(s,"clerestory-fascia",root)
    s=skin()
    z=GALLERY+.544
    v=z+4.662
    r=.704
    arched_light(s,0,-14.261,z,r,4.662,"daylight","sill",4,.769,.028)
    for k,t,y,w in (("plaster",.051,-14.151,.144),("ivory-lime",.056,-13.757,.476),
                     ("plaster",.038,-13.605,.183)):
        vault(s,k,0,y,v,r,t,w)
        for d in (-1,1):
            quad(s,k,d*(r+t/2),z+2.331,y-w/2,t,4.668,w)
        r+=t
    # Upper spandrels and deep window seats within each sector.
    for d in (-1,1):
        u=d*.994
        quad(s,"plaster",u,z+2.35,-14.013,.509,4.732,.782)
        pts=arch_top(0,v,.752,24)[:13]
        facade(s,"ivory-lime",[(d*x,h) for x,h in pts+[(0,v+1.814),(1.251,v+1.814),(1.251,v)]],
                -14.463,-13.668)
    quad(s,"plaster",0,z-.101,-13.949,1.711,.227,.971)
    quad(s,"cream",0,z-.036,-13.86,1.799,.113,1.042,.027)
    lunette(s,"plaster",0,z,-13.619,r-.041,4.661,.052,26)
    lunette(s,"ivory-shade",0,z,-13.597,r+.078,4.661,.037,26)
    facade(s,"plaster",[(-.108,v+r-.093),(.108,v+r-.093),(.209,v+r+.307),(-.209,v+r+.307)],
           -13.759,-13.424)
    petal(s,"ivory-lime",0,-13.411,v+r+.124,.15,7,True)
    cyclic(root,s,"rotunda-lights",36)
    s=skin()
    for k,w,b,z,t in (("plaster",.773,.499,0,.301),("cream",.719,.495,.29,.221),
                     ("plaster",.633,.455,.496,5.812),("ivory-lime",.73,.533,6.304,.109),
                     ("ivory-lime",.82,.537,6.481,.414),("cream",.936,.651,6.867,.173)):
        quad(s,k,0,GALLERY+z+t/2,-13.68,w,t,b,.011)
    for j in range(3):
        x=(j-1)*.225
        q=GALLERY+6.308
        vpath(s,"ivory-lime",[(x,q),(x+.032*j,q+.121),(x*.946,q+.329),
                              (x*1.257,q+.491)],-13.345,[.072,.138,.107,.061],8)
        spiral(s,"plaster",x*1.248,q+.433,-13.268,.126,1 if j>0 else -1,.032)
    petal(s,"plaster",0,-13.299,GALLERY+6.643,.17,7,True)
    cyclic(root,s,"rotunda-capitals",36,pi/36)
    s=skin()
    for i in range(4):
        x=(i-1.5)*.558
        r=-12.846
        z=GALLERY+8.094
        oval(s,"russet",(x,-r,z),(.126,.082,.143),10,6)
        petal(s,"ivory-lime",x,r+.054,z,.142,6,True)
        oval(s,"plaster",(x+.234,-r-.031,z),(.051,.086,.059),8,5)
        vpath(s,"cream",[(x-.275,z-.16),(x-.036,z-.103),(x+.132,z+.124),
                         (x+.28,z+.154)],r+.033,.045,6)
    wrap_inside(s,0,12.861)
    cyclic(root,s,"inner-stars",36)

# Assembly: inner_dome
def inner_dome(root):
    s=skin()
    turn(s,"caisson",[intrados(j/100,.004) for j in range(100,-1,-1)],288)
    turn(s,"iron-belly",[intrados(j/100,.181) for j in range(101)],216)
    # Edge ring below the fresco, accessible from the second gallery.
    section(s,["ivory-lime"],[(LENS,EYE-.142),(LENS+.231,EYE-.29),(7.144,EYE-.348),
                (7.305,EYE-.29),(7.944,EYE-.734),(8.213,EYE-.463),
                (8.266,EYE+.124),(LENS,EYE+.124)],216)
    for r,d,t,k in ((6.65,-.077,.042,"ivory-shade"),(6.688,-.207,.074,"plaster"),
                     (7.281,-.364,.09,"plaster"),(7.442,-.418,.061,"ivory-shade"),
                     (7.532,-.518,.051,"plaster"),(7.936,-.739,.063,"ivory-lime")):
        ring(s,k,r,EYE+d,t,288,8)
    annulus(s,"iron-grey",7.077,9.962,EYE+.038,EYE+.101,216)
    annulus(s,"iron-belly",9.821,9.982,EYE+.081,APEX-20*FT+.142,216)
    finish(s,"painted-dome",root,display_layer="canopy")
    s=skin()
    for i in range(5):
        q=(i+.5)/5
        r,z=intrados(q)
        w=r*pi/36
        t=q*11.57
        n=len(s["v"])
        coffer_well(s,w*.713,-.004,t,"ivory-lime",.961+.231*q)
        # Raised binders intersect at a round flower with opposed scrolls
        # running up each meridian.
        for b,k,v in ((0,"plaster",.047),(.053,"ivory-shade",.024),
                      (-.053,"ivory-shade",.024)):
            vpath(s,k,[(w+b,t+j*.1933) for j in range(-6,7)],.066,v,6)
        for j in range(5):
            a=t+(j-2)*.437
            for d in (-1,1):
                x=w+.011*d
                vpath(s,"ivory-lime",[(x,a-.192),(x+d*.113,a-.023),(x+d*.081,a+.131),
                     (x,a+.208)],.038,[.031,.059,.046,.018],5)
        for j in range(4):
            x=w
            a=t+(j-1.5)*.435
            quad(s,"cream",x,a,.108,.181,.059,.05)
        celestial(s,n,r)
    cyclic(root,s,"sunken-octagons",36,layer="canopy")

# Assembly: coffer_rails
def coffer_rails(root):
    s=skin()
    for i in range(6):
        q=i/5
        r,h=intrados(q)
        w=r*pi/36
        z=q*11.57
        n=len(s["v"])
        for v,d,k in ((0,.049,"ivory-lime"),(-.076,.027,"clay"),(.076,.027,"clay")):
            vpath(s,k,[(w*j/5,z+v) for j in range(-5,6)],.102,d,6)
        petal(s,"plaster",w,.116,z,.22,8,True)
        for d in (-1,1):
            for j in range(3):
                x=d*w*(.168+.287*j)
                for b in (-1,1):
                    vpath(s,"ivory-lime",[(x-w*.143,z),(x-w*.084,z+b*.071),
                              (x+w*.064,z+b*.095),(x+w*.145,z)],
                              .083,[.012,.039,.046,.027],5)
            for b in (-1,1):
                spiral(s,"plaster",d*w*.824,z+b*.19,.053,.101,d*b,.031)
        celestial(s,n,r)
    cyclic(root,s,"coffer-knots",36,layer="canopy")
    s=skin()
    for d in (-1,1):
        x=.323*d
        spiral(s,"applique",x,.01,.033,.196,d,.061)
        spiral(s,"cream",x,.01,.107,.141,d,.033)
    petal(s,"ivory-lime",0,.092,0,.2,6,True)
    # Fold the fillet onto the conical face.
    s["v"]=[radial(pi-x/7.726,7.726+.393*y-.918*z,EYE-.596+.918*y+.393*z) for x,y,z in s["v"]]
    cyclic(root,s,"oculus-scrolls",36,layer="canopy")
    s=skin()
    ring(s,"russet",.235,.014,.058,20,7)
    drum(s,"ivory-shade",.228,-.016,.021,24)
    for j in range(9):
        a=j*tau/9
        tube(s,"ivory-lime",[radial(a,u,h) for u,h in ((.039,.062),(.12,.089),(.195,.052))],
                [.027,.056,.023],6)
    oval(s,"gilt",(0,0,.088),(.058,.056,.053),8,5)
    s["v"]=[(x,6.983-y,EYE-.333-z-.25*y) for x,y,z in s["v"]]
    cyclic(root,s,"oculus-roses",72,pi/72,layer="canopy")

# Assembly: frieze
def frieze(root):
    # Nineteen episodes in a continuous grisaille. Alternation of groups,
    # foliage and light/dark drapery is a visual interpretation at scale.
    w,h=3990,114
    im=canvas(w,h,(72,66,62),1859)
    stream=im[3]
    for j in range(19):
        n=210*j
        stone=(165,155,143)
        silver=(198,187,172)
        umber=(84,78,71)
        shadow=(52,49,46)
        pearl=(234,231,214)
        scumble(im,n+105,58,119,79,410,[stone,umber,shadow,umber])
        for i in range(66):
            x=n+sample(stream,0,210)
            z=sample(stream,0,13)
            brush(im,pigment(stone,sample(stream,.34,1.11)),x,z,
                  sample(stream,6,31),sample(stream,.5,4),.659)
        if j%3!=1:
            for i in range(3):
                x=n+9+i*4
                pt=[(x,3),(x+7,49),(x-9,92),(x+4,114)]
                stroke(im,stone,pt,[4,4.3,2,1],.81)
                for v in range(29):
                    a=sample(stream,-1.2,1.2)
                    p=sample(stream,0,33)
                    brush(im,pigment(stone,sample(stream,.45,1)),x+p*sin(a),85+p*cos(a),
                          sample(stream,2,11),sample(stream,1,6),.694)
        else:
            x=n+171
            stroke(im,pearl,[(x,11),(x-26,113)],[1.02,.511],.92)
            fill_colour(im,stone,[(x-25,109),(x+2,104),(x+29,89),(x+4,81),(x-19,85)])
            for v in range(4):
                stroke(im,silver,[(x-21,87+5*v),(x+2,83+5*v),(x+17,89+v)],[1.4,1,.53])
        for i in range(9):
            x=n+12+24*i
            y=sample(stream,14,28)
            sitter(im,x,y,sample(stream,46,74),sample(stream,-.226,.172),
                   pigment(stone,sample(stream,.687,1)),i+2*j,2 if i%2 else 0,True)
        for i in range(6):
            x=n+24+33*i+6*sin(i*3+j*.91)
            r=(j+i*3)%11
            k=(stone,pearl,silver,stone,silver,pearl)[(i+j)%6]
            style=1 if r in (2,5,6) else 2 if r in (0,7) else 0
            z=sample(stream,3,13)
            brush(im,shadow,x,z-1,23,2)
            sitter(im,x,z,sample(stream,47,61) if style==1 else sample(stream,79,98),
                   .131*sin(2.89*i+j),k,7*j+i,style,True,1 if i<3 else -1)
            if i==j%6 and j<14:
                stroke(im,pearl,[(x-12,8),(x+8,103)],[1.4,.89])
                stroke(im,silver,[(x-4,92),(x+14,89)],[1.6,1.64])
    varnish(im,"history",6.)
    s=skin()
    rows=[]
    uv=[]
    for z,v in ((HIST,0),(BELT,1)):
        rows.append([radial(pi-a,14.281,z) for a in circle(0,tau,456)])
        uv.extend([(i/456,v) for i in range(457)])
    loft(s,"history",rows,closed=False)
    uv_paint(finish(s,"brumidi-frieze",root),uv)

# Assembly: rotunda_canvases
def rotunda_canvases(root):
    # The eight history paintings are small original colour compositions.
    # Scenes share framing dimensions but not a single repeated bitmap.
    w,h=600,400
    suits=((42,44,51),(79,43,38),(39,47,58),(47,32,29),(118,92,61),
           (68,58,48),(45,32,29),(65,55,56),(132,60,42),(56,63,58))
    for j in range(8):
        im=canvas(w,h,(72,53,42),1819+j*173)
        stream=im[3]
        if j in (0,1,7):painted_hall(im,j)
        else:painted_lawn(im,j)
        # Figures diminish in the middle distance. Preserve a bright aisle
        # and direct the nearest group towards the centre of the action.
        for i in range(183):
            x=sample(stream,0,600)
            y=sample(stream,12,118)
            brush(im,pigment((102,75,49),sample(stream,.511,1.223)),x,y,
                  sample(stream,3,53),sample(stream,2,9),.4,-4)
        for row in range(2):
            for i in range(26):
                if row==0 and j in (1,7) and i%2==0:continue
                x=8+23*i+7*sin(i+j)
                if row==1 and abs(x-304)<102:continue
                y=103-row*41+sample(stream,-4,8)
                k=pigment(suits[(j*2+i)%10],1.31-.296*row)
                b=sample(stream,66,106)+34*row
                brush(im,(34,30,28),x+13,y-2,37,4)
                sitter(im,x,y,b,.129*sin(i*4+j),k,i+j,row if i%3==0 else 0,
                       False,1 if x>300 else -1)
        if j==7:
            for i in range(3):
                x=276+99*i
                stroke(im,(38,32,27),[(x,22),(x,94)],[8,7])
            fill_colour(im,(44,66,53),[(267,51),(258,103),(444,106),(494,91),(493,42)])
            stroke(im,(191,160,95),[(267,63),(496,51)],[4,3])
            fill_colour(im,(217,192,145),[(283,88),(392,97),(376,104),(312,112)])
        for i in range(5):
            x=181+i*59+13*cos(i+j*.614)
            y=51+18*sin(i*1.78+j*.541)
            k=suits[(i*7+j*3+1)%10]
            if i==(1 if j%2==0 else 2):k=(212,193,156) if j!=7 else (123,88,63)
            kind=2 if j<3 and i in (0,2) else 1 if j==0 and i==1 else 0
            b=sample(stream,152,181) if kind!=1 else 112
            brush(im,(34,24,22),x-7,y,54,9,.664)
            sitter(im,x,y,b,.092*sin(j+8*i),k,7*j+i,kind,False,-1 if i<2 else 1)
        for i in range(4):
            x=(53,112,505,561)[i]
            k=suits[(i+j*4)%10]
            sitter(im,x,sample(stream,4,26),sample(stream,162,224),
                   .077*sin(i+j),k,6*j+i,2 if i==2 and j in (1,3) else 0,
                   False,1 if i>1 else -1)
        for t in range(42):
            b=1-(t/42)**.5
            for x in (t,w-1-t):
                for a in range(h):
                    im[2][a][x]=pigment(im[2][a][x],1-.46*b)
            for y in (t,h-1-t):dabs(im,y,0,w,(31,21,18),.306*b)
        key="oil-"+str(j+1)
        varnish(im,key,7.1)
        s=skin()
        a,b=9*FT,6*FT
        v=R-.429
        z=FIRST+3.741
        s["v"].extend([(-a,v,z-b),(a,v,z-b),(a,v,z+b),(-a,v,z+b)])
        face(s,key,[0,1,2,3])
        ob=finish(s,"trumbull-hall-"+str(j+1),root,az=3*pi/8+j*pi/4)
        uv_paint(ob,[(0,0),(1,0),(1,1),(0,1)])

# Assembly: canopy_canvas
def canopy_canvas(root):
    im=canvas(1280,1280,(151,149,156),1865)
    fresco_sky(im)
    procession(im)
    allegory(im)
    varnish(im,"apotheosis",6.43)
    r,h=32.5*FT,20*FT
    rho=(r*r+h*h)/(2*h)
    s=skin()
    # Polar projection from eye level. The area of the historical fresco
    # and this spherical reconstruction need not agree exactly.
    turn(s,"apotheosis",[(rho*sin(a),APEX-rho*(1-cos(a))) for a in
         circle(0,asin(r/rho),65)],216)
    uv=[(.5-.5*y/r*(APEX-h-FIRST-1.66)/(z-FIRST-1.66),
         .5-.5*x/r*(APEX-h-FIRST-1.66)/(z-FIRST-1.66)) for x,y,z in s["v"]]
    ob=finish(s,"apotheosis",root,display_layer="canopy")
    uv_paint(ob,uv)

# Assembly: pediment_details
def pediment_details(root):
    k="white"
    for g in range(2):
        s=skin()
        x,d,r,h=front_gables()[g]
        # The curved darts and eggs sit between the consoles and dentils.
        for sign in (-1,1):
            for i in range(55):
                u=sign*r*(i+.5)/65
                z=h*(1-abs(u)/r)-.464
                oval(s,"egg",(u,-.758,z),(.064,.043,.081),8,4)
                vpath(s,"fillet",[(u-.073,z+.036),(u-.039,z-.084),
                         (u+.041,z-.086),(u+.076,z+.042)],.791,.01,5)
            for j in range(67):
                u=sign*r*(j+.5)/67
                oval(s,"egg",(u,-.865,-.439),(.052,.043,.059),8,4)
                vpath(s,"fillet",[(u-.076,-.393),(u-.042,-.49),(u+.027,-.504),(u+.082,-.396)],
                      .882,.01,5)
        ob=finish(s,"central-cyma" if not g else "flank-cyma",root,(x,d,FASCIA),pi)
        if g:repeat(ob,root,(-x,d,FASCIA),pi)
    x,d,r,h=front_gables()[2]
    s=skin()
    # The apron, separated folds, casting pot, books, the sword hilt,
    # crook and the ox's muzzle distinguish the artisans in close-up.
    drapery(s,"relief",[(.621,-2.429,-.853,.357,.114,.037,.26),
            (.792,-2.434,-.871,.286,.094,.039,.211),
            (1.027,-2.454,-.852,.237,.106,.026,.153),
            (1.337,-2.391,-.822,.187,.086,.012,.041)],8)
    for j in range(9):
        vpath(s,"fillet",[(-2.612+.044*j,1.27),(-2.708+.051*j,.879),
               (-2.741+.052*j,.728+.032*cos(j*.68))],.976,[.006,.019,.011],6)
    drapery(s,"white",[(.198,-.236,-.832,.388,.123,.033,.014),
            (.491,-.169,-.912,.277,.146,.034,.127),
            (1.013,.129,-.952,.237,.115,.019,.381),
            (1.387,.056,-.913,.192,.081,.022,.256),
            (1.535,-.066,-.818,.163,.063,.016,-.132)],9)
    for j in range(8):
        q=curve([(-.614+.071*j,.214),(-.342+.068*j,.352),
                (-.191+.073*j,.916),(.014+.046*j,1.117),
                (-.167+.036*j,1.534)],3)
        vpath(s,"fillet",q,1.052+.026*sin(j),.011,6)
    for j in range(2):
        x0=-2.886+.196*j
        turn(s,"white",[(r0,v) for r0,v in ((.108,.171),(.147,.282),
            (.149,.389),(.12,.433),(.154,.464),(.114,.483),(.093,.455),(.072,.301))],16,(x0,-.922,0))
        ring(s,"fillet",.143,.41,.017,16,6,(x0,-.922,0))
    vpath(s,"relief",[(-3.114,.852),(-2.806,.724),(-2.973,.483)],.897,[.141,.146,.011],9)
    rod(s,"fillet",(-2.194,-.976,.161),(-1.898,-.992,1.703),.039,10)
    vpath(s,"fillet",[(-1.953,1.691),(-1.833,1.703),(-1.779,1.68)],.99,.063,7)
    for t in (-1,1):
        oval(s,"shadow-stone",(3.292+.076*t,-1.122,.557),(.032,.018,.024),9,5)
        oval(s,"relief",(3.335+.181*t,-.782,.784),(.096,.147,.071),10,7)
        tube(s,"white",[(3.332+.116*t,-.911,.747),(3.368+.096*t,-.938,.713),
                       (3.392+.083*t,-.942,.651)],[.041,.036,.011],7)
    vpath(s,"fillet",[(3.166,.502),(3.234,.484),(3.318,.486),(3.431,.512)],1.116,.017,6)
    finish(s,"forge-and-flock",root,(x,d,FASCIA),pi)

# Assembly: stone_polish
def stone_polish(root):
    masonry_surface("Aquia sandstone",{"sandstone":.152,"buff":.106,"tan":.116,"clay":.117,
                   "cream":.091,"ivory-lime":.034,"plaster":.031,"caisson":.052},"ashlar",2.237,384,1824)
    stone_wash("sandstone",.386)
    masonry_surface("White marble",{"white":.136,"georgia":.111,"bled":.143,"calyx":.117,"column":.104,
             "fillet":.093,"acanthus":.126,"rock":.113,"wash":.092,"egg":.072,"relief":.116,
             "under":.119,"shadow-stone":.083,"sill":.094,"jamb":.14},"polished",3.638,512,1862)
    stone_wash("white",.359)
    masonry_surface("Western terrace",{"tile":.181,"stone":.191,"flag":.184,"plinth":.151,
             "limestone":.177,"terrace":.125,"deck":.156,"tread":.124,"run":.158,
             "street":.14,"granite":.267,"greystone":.311,"worn":.252,"shade":.218},
             "ashlar",2.356,384,1881)
    stone_wash("tile",.496)
    masonry_surface("Dome and ribs",{"dome-white":.061,"rib":.044,"bracket":.067,"iron-cream":.062,
                   "iron-grey":.049,"iron-belly":.047,"iron-lip":.05,"ore":.082,
                   "verdigris":.136,"teal":.117,"copper":.116},"ashlar",2.155,288,1865)
    stone_wash("rib",.204)
    masonry_surface("Dark bronze",{"bronze":.149,"oiled":.123,"laurel":.162,
              "glass-bronze":.119,"crown":.118,"garment":.102,"plume":.09,"boot":.117,
              "liberty":.147,"robe":.156,"buckle":.107,"shield":.138,
              "blade":.092,"bay-leaf":.13,"tassel":.091,"warp":.076,
              "gunmetal":.211,"verdigris-figure":.322,"fasces":.092,"moss":.132,"band":.079,"patina":.127},"ashlar",.971,256,1864)
    stone_wash("bronze",.452)
    masonry_surface("Grass and earth",{"grass":.347,"grass-sun":.346,"loam":.419},"rock",4.8,384,1814)
    stone_wash("grass",.716)
