"""Empire State Building | Midtown, New York. Metres, current silhouette.

Local -Y is West 34th St, -X is Fifth Avenue. Entrance datum = 0.
The central block, the projecting paired wings and the cross-street
setbacks are indexed separately. The 1930 street elevation, 1931 sections,
the owner's as-built plans and oblique photographs constrain those stations.
Working dimensions below the quoted datums are fitted approximations.
No image planes. All lettering, ornament and grilles are modelled here.
"""

finishes.update({
    "bedford":("d1c4ae",.017,.659),"block":("cdbfab",.014,.647),
    "warm":("d4c7b3",.012,.63),"quoin":("c4b69e",.02,.65),
    "acid":("c6bca9",.026,.596),"ledge":("e1d7c1",.016,.54),
    "sawn":("b6a997",.028,.69),"backer":("867c6c",.024,.786),
    "pointing":("766f65",.027,.751),"coping-bed":("a48e79",.029,.678),
    "weather":("9f9284",.021,.723),"water":("917f6b",.035,.686),
    "seat":("cfbea3",.033,.731),"cloth":("ebe1cf",.004,.809),
    "seat-dark":("b09c80",.017,.839),"teak":("b27747",.066,.51),
    "aircraft-red":("ab3329",.243,.269),"safety":("a59675",.571,.339),
    "rod":("535252",.472,.451),"galv":("9a9a97",.604,.476),
    "horizontal":("6b7171",.583,.39),"rotor":("a39a8f",.618,.348),
    "greenhouse":("314145",.477,.246),"shadow-green":("354548",.422,.197),
    "rhythm":("333d42",.367,.216),"alloy":("bdc0c3",.633,.286),
    "cloud":("d9dcdf",.691,.244),"cloud-shadow":("aaafb3",.674,.32),
    "joint":("757579",.633,.316),"grain":("a1a0a4",.641,.371),
    "cream":("e9e2d9",.15,.461),"lift":("4f575a",.659,.323),
    "spider":("3f454d",.621,.306),"flake":("eedbae",.298,.265),
    "pewter":("797875",.687,.386),"dome":("c7c3bd",.159,.579),
    "iron-viewer":("252328",.478,.296),"step":("5d4230",.534,.479),
    "step-wear":("966c49",.558,.424),"scope":("c8c5c4",.67,.313),
    "scope-peel":("9e9a91",.61,.418),"lens":("1c2630",.494,.085),
    "mural-bronze":("674a2b",.579,.311),"darkplate":("372c1d",.34,.427),
    "tile1":("806762",.027,.632),"tile2":("8a6f67",.017,.702),
    "tile3":("927972",.025,.727),"tile4":("856e65",.012,.737),
    "heater":("ff9265",.107,.436),"rust":("852c18",.25,.382),
    "usa-blue":("273053",.015,.763),"usa-red":("9d2432",.032,.651),
    "usa-white":("e9e1d2",.016,.756),"halyard":("d3cbb6",.06,.796),
    "ringwood":("d3985b",.018,.569),"lawn":("557633",.006,.819),
    "paving1":("bba598",.013,.703),"paving2":("ad988b",.013,.706),
    "roof-tile":("856557",.037,.694),"tile":("91705e",.028,.664),
    "rubber":("434349",.068,.719),"deck":("aa907b",.034,.636),
    "rainstone":("c1b6a4",.058,.66),"foliate":("887b68",.102,.573),
    "runnel":("998e7c",.038,.654),"drip":("8e8474",.021,.735),
    "pier":("b8b0a3",.023,.704),"buff":("c4baa9",.024,.667),
    "column":("b9ad9f",.053,.642),"spire-glass":("788782",.401,.214),
    "bay":("444f50",.481,.22),"riegel":("64302b",.323,.309),
    "shop":("353637",.274,.236),"shadow-shop":("1c1b22",.031,.693),
    "showroom":("716b5e",.177,.491),"silk":("b4a895",.067,.568),
    "sky":("607886",.482,.19),"mist":("738897",.51,.208),
    "night":("293844",.392,.235),"light":("89989c",.43,.199),
    "office":("506273",.54,.185),"blind":("938981",.345,.267),
    "window":("713128",.271,.369),"oxide-sash":("91382b",.295,.313),
    "fibre":("371818",.173,.51),"stainless":("d2d6d5",.782,.265),
    "crease":("9a9fa1",.765,.294),"ridge":("e9e7e1",.79,.223),
    "casting":("736e68",.53,.483),"tarnish":("4e4b48",.498,.496),
    "fold":("97908a",.423,.441),"window-head":("aaa99f",.634,.353),
    "gilt":("e4b956",.751,.249),"yellow":("ffe191",.69,.24),
    "redoubt":("2a2424",.083,.623),"sb":("303330",.376,.381),
    "trade":("383d41",.33,.239),"deli":("434644",.357,.24),
    "slate-glass":("293139",.398,.23),"onyx":("18191d",.148,.264),
    "charcoal":("2c2b2b",.175,.32),"black-band":("29292b",.166,.293),
    "vault":("bc8b48",.417,.468),"sky-gold":("dbb96f",.48,.427),
    "luster":("f5ce7f",.558,.447),"parchment":("dabc7b",.471,.389),
    "bars":("94774c",.677,.419),"gilt-dark":("775532",.59,.375),
    "breccia":("665147",.121,.186),"lumachelle":("8b7261",.147,.195),
    "sienna":("957363",.073,.233),"levanto":("5e3938",.085,.168),
    "breche":("634d3f",.071,.191),"veined-black":("241e1a",.081,.194),
    "frieze":("84624d",.133,.26),"cockle":("ba9775",.055,.241),
    "riser-bronze":("806e52",.74,.294),"inset":("372d26",.176,.273),
    "alloy-relief":("d4cbbc",.668,.297),"celestial":("eac382",.625,.301),
    "statuario":("ddc7ae",.149,.197),"bell":("705e47",.731,.302),
    "empire-gold":("b48449",.487,.385),"pearl-grey":("bca998",.076,.194),
    "glint":("ecd5ab",.763,.304),"plate":("8f7563",.233,.322),
    "leather":("2f2925",.146,.421),"map":("ac865f",.161,.331),
    "waterway":("977754",.379,.31),"orchid":("faf1d3",.06,.486),
    "lobby-metal":("a69e90",.75,.297),"glaze":("626d68",.419,.198),
    "brushed":("afaead",.77,.296),"mat":("69665f",.51,.342),
    "ash":("afaaa0",.043,.78),"silver":("d1cabf",.709,.289),
    "basalt":("c2bbaf",.023,.724),"sidewalk":("ccc5b9",.017,.699),
    "grout":("978e82",.012,.828),"nickel":("c5c5be",.769,.255),
    "wire":("373c40",.538,.412),"radome":("e4e2d8",.133,.522),
    "weathered":("797874",.567,.418),"blackiron":("242525",.652,.348),
    "lightmetal":("bfc3c4",.704,.328),"mast":("aaaeb3",.698,.366),
    "rolled":("cac7bf",.692,.331),"lightwell":("576d70",.47,.251),
    "tube":("303638",.511,.319),"patina":("656045",.59,.458),
    "brasswire":("b2925c",.685,.344),"grey":("737473",.112,.762),
    "deco":("c1964d",.609,.31),"pale-gold":("efd188",.613,.297),
    "lamp":("fff3c5",.168,.363),"velvet":("752930",.1,.771),
    "gloss":("1b1c23",.182,.179),"walnut":("613921",.131,.354),
    "sand":("c7a885",.051,.367),"marron":("7c5038",.068,.321),
    "marble":("bc936e",.102,.256),"alabaster":("e3c398",.062,.257),
    "pearl":("dac6ae",.067,.223),"grey-brown":("726354",.131,.298),
    "red-marble":("895843",.07,.308),"jet":("242326",.076,.197),
    "vein":("ead7b6",.073,.289),"pyrite":("a88459",.37,.283),
    "ochre":("a48365",.103,.307),"amber":("f9de9b",.055,.431),
})

FT=.3048
TIP=1454*FT
CROWN=1250*FT
PLENUM=1092*FT
LOOKOUT=371.73
GLASS=8*FT
RM=5.313
XA,YA=13.785,9.568
LOWDISH,HIGHDISH=391.45,418.65
XP,YP=20.48,12.567
PROMENADE=1050*FT
XLOT=424.95*FT/2
YLOT=197.5*FT/2
SH=[22.57,79.348,94.183,112.316,264.617,297.282,313.145]
H6,H21,H25,H30,H72,H81,H85=SH
# Half widths of major wall planes. Plan of the 30th storey gives 135'10".
XT=28.743
YT=(135+10/12)*FT/2
XL=47.342
XW=35.923
YB=20.191
YW=24.917
XG=14.065
XH=8.666
YH=14.809
XS=35.171
YS=15.418
X72,Y72=26.522,17.836
X81,Y81=22.39,13.673
X85,Y85=20.48,12.567
# Arcades, Fifth Avenue pylons and recessed street fronts.
FIFTH=(7.274,10.643,13.018,16.528,18.964,22.376,24.701,27.939)
HSTORE=4.823
PARA=23.346
PORTAL=25.116
MOUTH=3.091
EAGLE=4.213
PILOT=5.517
OFFICES=((5.423,9.063),(10.671,13.361),(14.852,17.356),(19.117,21.468))
WIDTH=1.538
ALLEY=4.023
LOBBY=29.084
HALL=14.451
WALL=28.873
ENDCAP=11.241
SKYLINE=("sky","office","sky","mist","office","sky","mist","night","office",
         "light","sky","office","mist","office","sky","night","sky","light","blind")
DRESSED=("bedford","block","warm","bedford","block","bedford","warm","quoin","bedford","block")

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


def opposite(s,name,root,**kw):
    ob=finish(s,name,root,**kw)
    twin=repeat(ob,root,az=pi)
    if "display_layer" in kw:twin["display_layer"]=kw["display_layer"]
    return ob

def roundhouse(s,name,root,angles=(0,1,2,3),**kw):
    ob=finish(s,name,root,az=angles[0]*pi/2,**kw)
    for i in angles[1:]:repeat(ob,root,az=i*pi/2)
    return ob

def deco_rect(s,k,x,z,y,w,h,d,c=.013):
    # Flat front and back with a single plane on each vertical arris.
    l=min(c,.48*d,.48*w)
    panel(s,k,[(x-w/2,-y+d/2),(x-w/2,-y-d/2+l),(x-w/2+l,-y-d/2),
               (x+w/2-l,-y-d/2),(x+w/2,-y-d/2+l),(x+w/2,-y+d/2)],z-h/2,z+h/2)

def face_line(s,k,x1,z1,x2,z2,y,w,d):
    beam(s,k,(x1,-y,z1),(x2,-y,z2),w,d,up=(0,-1,0))

def chamfered(a,b,c):
    return [(a,b-c),(a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c),(-a+c,-b),(a-c,-b),(a,-b+c)]

def roof_band(s,k,a,b,c,w,z,h):
    outer=chamfered(a,b,c)
    inner=chamfered(a-w,b-w,max(.02,c-w*.586))
    for u,v in zip((outer,inner),(1,-1)):
        loft(s,k,[[(x,y,zz) for x,y in u[::v]] for zz in (z,z+h)],smooth=False)
    loft(s,k,[[(x,y,z+h) for x,y in q] for q in (outer,inner)],smooth=False)
    loft(s,k,[[(x,y,z) for x,y in q] for q in (inner,outer)],smooth=False)

def small_fillet(s,k,x,y,z,w,d,h,b=.019):
    prism(s,k,[(x+u,y+v) for u,v in chamfered(w/2,d/2,min(b,.47*w,.47*d))],z,z+h)

def slab(s,k,X,Y,xy,z,h,width=0.):
    loop=[(X+x,Y+y) for x,y in xy]
    panel(s,k,loop,z,z+h)
    if width:
        wire(s,"brushed",loop+[loop[0]],z+h,width,8)

def pairs(xs,n=2,pitch=2.049):
    return [(x,n,pitch) for x in xs]

def vertical_grid(i):
    # Each tuple is a plane: quadrant turn, left, right, outward distance,
    # window groups defined by centre, lights per group and mullion pitch.
    # Trace the 34th Street envelope from west and east terraces separately,
    # then a half turn gives 33rd Street and the opposite end elevation.
    reg=pairs([5.81*j for j in range(-3,4)])
    centre=pairs([-5.88,0,5.88])
    segments=[]
    if i<=1:
        segments.append((0,-XG,XG,YB,pairs([-11.62,11.62])+centre))
        wing=pairs([16.98,20.39,29.59,32.99],1)+pairs([24.99])
        for t in (-1,1):
            middle=t*(XW+XG)/2
            segments.append((0,middle-(XW-XG)/2,middle+(XW-XG)/2,YW,
                             [(t*x,n,p) for x,n,p in wing]))
            inside=-t*(YB+YW)/2
            segments.append((-t,inside-(YW-YB)/2,inside+(YW-YB)/2,-XG,
                             pairs([inside],1)))
        if i==0:
            segments.append((1,-YB,YB,XL,reg))
            for t in (-1,1):
                middle=t*(XL+XW)/2
                segments.append((0,middle-(XL-XW)/2,middle+(XL-XW)/2,YB,
                                 pairs([t*38.844,t*44.432],2,1.949)))
                outer=t*(YB+YW)/2
                segments.append((t,outer-(YW-YB)/2,outer+(YW-YB)/2,XW,pairs([outer],1)))
        else:
            segments.append((1,-YW,YW,XW,reg+pairs([-22.389,22.389],1)))
    if 2<=i<=4:
        a,b=(X72,Y72) if i==4 else (XT,YT)
        middle=YH if i>=3 else YT
        segments.append((0,-XH,XH,middle,centre))
        side=pairs([11.771,25.178])+pairs([18.456],3)
        if i==4:
            side=pairs([11.771,24.447],1)+pairs([18.456],3)
        for t in (-1,1):
            u=t*(a+XH)/2
            segments.append((0,u-(a-XH)/2,u+(a-XH)/2,b,[(t*x,n,p) for x,n,p in side]))
            if i>=3:
                v=-t*(middle+b)/2
                segments.append((-t,v-(b-middle)/2,v+(b-middle)/2,-XH,
                                 pairs([v],2 if i==3 else 1,1.992)))
        if i==2:
            for t in (-1,1):
                u=t*(XS+a)/2
                segments.append((0,u-(XS-a)/2,u+(XS-a)/2,YS,pairs([u])))
                v=t*(YS+b)/2
                segments.append((t,v-(b-YS)/2,v+(b-YS)/2,a,pairs([t*17.43])))
            segments.append((1,-YS,YS,XS,pairs([-11.62,-5.81,0,5.81,11.62])))
        if i==3:
            segments.append((1,-YT,YT,XT,reg))
        if i==4:
            segments.append((1,-Y72,Y72,X72,pairs([-11.62,-5.81,0,5.81,11.62])
                             +pairs([-15.622,15.622],1)))
    return segments

def plan(i):
    # Clockwise cross-street fronts are traced in increasing x at negative y.
    if i==0:
        section=[(0,YB),(XG,YB),(XG,YW),(XW,YW),(XW,YB),(XL,YB)]
    if i==1:section=[(0,YB),(XG,YB),(XG,YW),(XW,YW)]
    if i==2:section=[(0,YT),(XT,YT),(XT,YS),(XS,YS)]
    if i==3:section=[(0,YH),(XH,YH),(XH,YT),(XT,YT)]
    if i==4:section=[(0,YH),(XH,YH),(XH,Y72),(X72,Y72)]
    low=[(-x,-y) for x,y in section[:0:-1]]+[(x,-y) for x,y in section[1:]]
    return low+[(-x,-y) for x,y in low]

def level(n):
    if n>=86:return PROMENADE
    if n==85:return H85
    # The short executive and service storeys do not share the regular pitch.
    which=(6,21,25,30,72,81,85)
    for i in range(6):
        if which[i]<=n<which[i+1]:
            return SH[i]+(SH[i+1]-SH[i])*(n-which[i])/(which[i+1]-which[i])
    return 0

def bays(floor):
    return 0 if floor<21 else 1 if floor<25 else 2 if floor<30 else 3 if floor<72 else 4

def chequers(s,x1,x2,y,z0,z1,count,seed):
    # Staggered Indiana limestone with a recessed bed, not a line over glass.
    if x2-x1<.012:return
    nx=max(1,round((x2-x1)/.895))
    for j in range(count):
        nz=(z1-z0)/count
        for i in range(nx):
            w=(x2-x1)/nx
            t=(seed+i*5+j*31+j*j*2)%len(DRESSED)
            depth=.095+.002*((i*7+j*13+seed)%3)
            quad(s,DRESSED[t],x1+(i+.5)*w,z0+(j+.5)*nz,y+.088-depth/2,
                 w-.009,nz-.011,depth)

def cut_profile(s,key,p,y0,y1):
    # Embossed sheet with two facets at every vertical rib.
    for ((x,z),(u,v)) in zip(p,p[1:]):
        face_line(s,key,x,z,u,v,y0,.019,y1)

def lights_for(group):
    x,n,p=group
    return [x+(j-(n-1)/2)*p for j in range(n)]

def pressed_metal(s,x,y,z,h,w):
    # Cast-aluminium spandrel. Three crossed, stepped chevrons on each
    # side of a raised centre and a comb of radial fins at the corners.
    half=w/2
    quad(s,"casting",x,z+h/2,y+.057,w,h,.151)
    for d in (-1,1):
        def pt(u,v):
            return (x+half*u*d,z+v*h)
        for a,b in ((.215,.037),(.272,.017),(.379,.014)):
            deco_rect(s,"fold",x+d*a*half,z+h/2,y+.145,b,h-.016,.034,.009)
        pat=[(.909,.014),(.611,.255),(.842,.499),(.61,.749),(.9,.985)]
        for span in range(4):
            a,b=pat[span]
            c,e=pat[span+1]
            for dx,q in ((-.134,"tarnish"),(0,"fold"),(.105,"window-head")):
                f=pt(a+dx,b)
                g=pt(c+dx,e)
                face_line(s,q,f[0],f[1],g[0],g[1],y+.143+dx*.042,.047,.028)
            u,v=pt(a-.074,b)
            r,t=pt(c-.074,e)
            c0,d0=pt(.42 if span in (0,3) else .96,b)
            c1,d1=pt(.423 if span in (0,3) else .96,e)
            row=[(u,-y-.177,v),(r,-y-.177,t),(c1,-y-.136,d1),(c0,-y-.136,d0)]
            if (r-u)*(d1-v)<(t-v)*(c1-u):row.reverse()
            solid(s,"fold" if span in (0,3) else "casting",row)
        for corner in (0,1):
            a,b=pt(.466,abs(corner-.272))
            for j in range(6):
                c,e=pt(.444+.078*j,abs(corner-.006))
                face_line(s,"fold" if j%2 else "tarnish",a,b,c,e,y+.177,.018,.014)

def sash(s,x,y,z,h,w,phase,blinds=True):
    # Two independently glazed lights, red-painted sash and a meeting rail.
    q=SKYLINE[phase%len(SKYLINE)]
    t=SKYLINE[(phase+3)%len(SKYLINE)] if phase%4==1 else q
    quad(s,"fibre",x,z+h/2,y+.048,w,h,.16)
    quad(s,"window",x,z+h/2,y+.119,w-.026,h-.028,.074)
    quad(s,"gasket",x,z+h/2,y+.149,w-.114,h-.149,.038)
    quad(s,q,x,z+h*.267,y+.171,w-.151,h*.436,.026)
    quad(s,t,x,z+h*.737,y+.162,w-.151,h*.419,.044)
    for i in (-1,1):
        deco_rect(s,"oxide-sash",x+i*(w/2-.039),z+h/2,y+.172,.059,h-.062,.049,.008)
        qz=z+h/2+i*(h/2-.042)
        quad(s,"oxide-sash",x,qz,y+.177,w-.089,.061,.056)
    quad(s,"window",x,z+h*.505,y+.189,w-.077,.099,.055)
    quad(s,"oxide-sash",x,z+h*.525,y+.216,w-.094,.021,.018)
    quad(s,"crease",x,z+.014,y+.186,w+.022,.027,.121)
    if blinds and phase%15 in (1,4,6):
        n=1+(phase*7)%5
        for i in range(1,n+1):
            quad(s,"blind" if phase%3==1 else "night",x,z+h-.081-i*.089,
                 y+.186,w-.172,.07,.006)
        quad(s,"gasket",x,z+h-.126-n*.089,y+.192,w-.179,.014,.015)
    if blinds and phase%49==3:
        for i in range(5):
            quad(s,"sb",x,z+h-.167-i*.121,y+.21,w-.189,.085,.044)

def steel_surround(s,x,y,z,h,w,margin,phase):
    for d in (-1,1):
        a=x+d*(w/2+margin/2-.0075)
        deco_rect(s,"stainless",a,z+h/2,y+.089,margin-.014,h-.008,.245,.045)
        quad(s,"crease",a+d*.267*margin,z+h/2,y+.211,.017,h-.011,.022)
        quad(s,"ridge",a-d*.202*margin,z+h/2,y+.218,.016,h-.008,.019)
        box(s,"stainless",(a,-y-.107,z+h-.012),(margin+.004,.27,.023))
        if phase%2==0:
            for r in (.096,h-.112):
                quad(s,"crease",a,z+r,y+.214,.024,.024,.012)

def lintel(s,x,y,z,w,h,arched=False):
    # Winged caps at setback levels. Stylized arch over the middle three.
    if arched:
        for k in range(11):
            a,b=pi*k/11,pi*(k+1)/11
            p=[(x+t*w*.5*cos(g),z+t*h*sin(g)) for t,g in
               ((1,a),(.43,a),(.43,b),(1,b))]
            facade(s,("fold","nickel","fold")[k%3],p,y+.083,y+.137+k%2*.044)
    for t in (-1,1):
        for j in range(4):
            a=x+t*(.016+j*w*.112)
            b=x+t*(.015+(j+1)*w*.112)
            crown=h*(1.0-.184*j)
            p=[(a,z),(b,z),(b,z+crown*.59),(a,z+crown)]
            facade(s,"stainless" if j%2==0 else "window-head",p,y+.046,y+.173)
            face_line(s,"ridge",a,z,b,z+crown*.57,y+.191,.045,.033)
    deco_rect(s,"ridge",x,z+.475*h,y+.18,.068,h*1.07,.052)

def stop_line(i,axis,x,y):
    if i==0:return y>42 or (axis==0 and abs(x)>35.95)
    if i==1:return abs(y-YB)>.05
    if i==2:return (axis==0 and (abs(x)>28 or abs(x)<8.67)) or y>34
    if i in (3,4):return abs(y-YH)>.04
    return False

def starts_ribbon(i,a,x,y):
    if i==1:return y>XW-.02 and abs(x)<YB
    if i==2:return not (a==0 and abs(x)<XH)
    if i==3:return (a==0 and abs(x)<XH) or (a!=0 and (y<0 or abs(x)<YS))
    if i==4:return abs(y-YH)>.05
    return True

def ribbon_floor(s,i,z,h,first,last,seed):
    # Horizontal reveal along each floor is kept under 12 mm.
    total=0
    for j,(a,l,r,y,groups) in enumerate(vertical_grid(i)):
        start=len(s["v"])
        mark=l
        for m,(x,n,pitch) in enumerate(sorted(groups)):
            margin=.189 if pitch>=2.023 else .152
            w=pitch-2*margin
            left=x-pitch*n/2
            right=x+pitch*n/2
            chequers(s,mark,left,y,z,z+h,4,j*3+seed+int(abs(x)*24))
            mark=right
            cap=last and stop_line(i,a,x,y)
            foot=first and starts_ribbon(i,a,x,y)
            terrace=foot and i==1 and a!=0 and abs(x)<YB
            sill=1.029 if terrace else 1.493 if not foot else 1.46
            for k,u in enumerate(lights_for((x,n,pitch))):
                token=seed*263+j*23+m*11+k*7
                total+=1
                if foot:
                    chequers(s,u-pitch/2,u+pitch/2,y,z,z+.856 if terrace else z+.763,1,token)
                    if terrace:quad(s,"coping",u,z+.911,y+.063,pitch,.186,.215)
                    else:pressed_metal(s,u,y,z+.758,sill-.758,w)
                else:pressed_metal(s,u,y,z,sill,w)
                sash(s,u,y,z+sill,h-sill,w,token)
                steel_surround(s,u,y,z+.751*foot,h-.751*foot,w,margin,token)
                if cap:lintel(s,u,y,z+h,pitch*.96,.616)
            if cap and i==2 and a==0 and abs(x)<8.67:
                lintel(s,x,y,z+h-.032,n*pitch,1.014,True)
        chequers(s,mark,r,y,z,z+h,4,seed*11+j)
        if a:spin_at(s,start,a*pi/2)
    return total

def ribbon_level(root,n,count=1,phase=0):
    i=bays(n)
    first=n in (6,21,25,30,72)
    last=n in (20,24,29,71,80)
    s=skin()
    h=level(n+1)-level(n)
    windows=ribbon_floor(s,i,0,h,first,last,n+phase*297)
    name="storey-"+str(n)
    loc=(0,0,level(n)-.807)
    ob=finish(s,name,root,loc,windows=windows,datum=n)
    for k in range(count):
        for angle in (0,pi):
            if not k and not angle:continue
            z=loc[2]+h*k
            twin=repeat(ob,root,(0,0,z),angle)
            twin["windows"]=windows
            twin["datum"]=n+k

def roof_line(s,i,z):
    # A coping occurs only when the level above actually recedes.
    # Continuous ribbons (especially the six central lights) run through.
    for axis,x1,x2,y,groups in vertical_grid(i):
        if not stop_line(i,axis,(x1+x2)/2,y):continue
        w=x2-x1
        n=max(1,round(w/1.2))
        mark=len(s["v"])
        for j in range(n):
            m=x1+(j+.5)*w/n
            quad(s,"acid" if j%5!=3 else "quoin",m,z-.442,y-.077,w/n-.01,.743,.326)
            quad(s,"ledge",m,z-.04,y-.05,w/n-.008,.078,.362,.008)
        spin_at(s,mark,axis*pi/2)

def railing(s,x0,x1,y,z,a,high=1.26,dense=False):
    m=len(s["v"])
    n=max(1,round((x1-x0)/1.602))
    length=(x1-x0)/n
    for j in range(n+1):
        x=x0+j*length
        quad(s,"flashing",x,z+high*.5,y,.046,high,.053)
        quad(s,"brushed",x,z+.479,y,.072,.092,.092)
        quad(s,"mast",x,z+.075,y,.115,.13,.138)
        if j==n:continue
        if dense:
            for k in range(13):
                u=x+(k+.5)*length/13
                quad(s,"silver",u,z+.638,y,.014,1.17,.023)
            for q in (.158,.955):
                quad(s,"rolled",x+.5*length,z+q,y,length,.02,.021)
        for sign in (-1,1):
            u=high/1.26
            face_line(s,"rolled",x,z+(.755+sign*.446)*u,x+length,z+(.755-sign*.446)*u,y+.012,.011,.011)
    for d,h in ((.027,high),(.019,.53)):
        rod(s,"stainless",(x0,-y,z+h),(x1,-y,z+h),d,8)
    spin_at(s,m,a)

def pads(s,key,x0,x1,y0,y1,z,nx,ny,joint=.012):
    w=(x1-x0)/nx
    d=(y1-y0)/ny
    for i in range(nx):
        for j in range(ny):
            c=key[(i*13+j*7+i*j*5+j*j)%len(key)]
            box(s,c,(x0+(i+.5)*w,y0+(j+.5)*d,z-.034),(w-joint,d-joint,.068))

def lounge(s,x,y,z,n,a):
    i0=len(s["v"])
    wi=.623*n+.258
    box(s,"seat-dark",(0,0,.193),(wi,.791,.296),bevel=.021)
    box(s,"seat",(0,.371,.481),(wi,.137,.624),bevel=.026)
    for j in (-1,1):
        box(s,"seat",(j*(wi/2-.068),-.043,.336),(.146,.786,.633),bevel=.019)
        for t in (-1,1):
            box(s,"redoubt",(j*(wi/2-.063),.294*t,.033),(.082,.079,.065))
        for k in range(25):
            box(s,"seat-dark",(j*(wi/2+.006),-.05,.054+k*.024),(.008,.741,.009))
    for j in range(n):
        u=(j-(n-1)*.5)*.621
        box(s,"cloth",(u,-.049,.396),(.62,.685,.151),bevel=.052)
        box(s,"cloth",(u,.186,.656),(.626,.254,.417),bevel=.076,tilt=-.184)
        box(s,"seat",(u,-.389,.39),(.558,.015,.014))
    spin_at(s,i0,a,x,y,z)

def slats(s,x,y,z,d,w,h=0.756):
    n=max(4,round(w/.12))
    for j in range(n):
        box(s,"teak" if j%4 else "ringwood",(x-w/2+(j+.5)*w/n,y,z+h),(w/n-.009,d,.047),bevel=.004)
    for sig in (-1,1):
        a=x+sig*(w/2-.089)
        box(s,"blackiron",(a,y,z+h-.067),(.049,d-.096,.092))
        for t in (-1,1):
            box(s,"blackiron",(a,y+t*(d/2-.067),z+.48*h),(.043,.041,h*.957))

def chair(s,x,y,z,a):
    m=len(s["v"])
    for j in range(5):
        box(s,"teak",(0,-.196+j*.093,.447),(.454,.085,.022),bevel=.003)
    for j in range(3):
        box(s,"teak",(0,.236+j*.016,.598+j*.099),(.454,.029,.093),bevel=.003,tilt=-.14)
    for t in (-1,1):
        u=t*.213
        for y0 in (-.183,.197):
            beam(s,"blackiron",(u,y0*1.19,0),(u,y0,.439),.023,.027)
        beam(s,"blackiron",(u,-.241,.417),(u,.22,.417),.026,.036)
        beam(s,"blackiron",(u,.199,.436),(u,.287,.852),.025,.025)
    spin_at(s,m,a,x,y,z)

def spear_fin(s,x,y,z,w,h):
    # Aluminium fountain, a tall pointed blade between two scalloped tiers.
    for i in range(-5,6):
        t=abs(i)
        q=x+i*w*.086
        a=z+h*(.11 if t<3 else .004)
        b=z+h*(1-.064*t if t<3 else .606-.091*(t-3))
        m=w*.043
        k=["stainless","ridge","nickel","stainless","silver","ridge"][t]
        p=[(q-m,a),(q+m,a),(q+m,b-h*.12),(q,b),(q-m,b-h*.12)]
        facade(s,k,p,y+.022,y+.265-.021*t)
        for sign in (-1,1):
            face_line(s,"crease",q+sign*m*.86,a,q+sign*m*.86,b-h*.112,y+.277-t*.022,.029,.049)
            face_line(s,"ridge",q+sign*m,b-h*.121,q,b,y+.278-t*.022,.045,.057)
        if t<3:
            a-=h*.102
            deco_rect(s,k,q,a+.055*h,y+.162,m*1.9,.119*h,.175)
    for sign in (-1,1):
        for i in range(5):
            a=x+sign*w*(.093+i*.086)
            b=x+sign*w*(.177+i*.06)
            t=z+h*(.367-.042*i)
            facade(s,"nickel",[(a,z),(b,z),(b,t-.19),(a,t)],y+.258,y+.361-.011*i)
            face_line(s,"ridge",a,z+.043,a,t,y+.365-.011*i,.046,.029)
            face_line(s,"stainless",a,t,b,t-.175,y+.365-.011*i,.044,.038)
    deco_rect(s,"ridge",x,z+.451*h,y+.312,.108,h*.903,.119,.044)

def keystone(s,x,y,z,w,h):
    # Dressed stone: splayed head and three nested, faceted shafts.
    for i in range(3):
        d=y+.034+.124*i
        width=w-i*w*.21
        delta=.841-.248*i
        deco_rect(s,"bedford" if i==0 else "warm",x,z+h/2,d,width,h,.214,.071)
        for sign in (-1,1):
            row=[(x,-d-.17,z+delta),(x,-d-.17,z+h),
                 (x+sign*width*.488,-d-.112,z+h),(x+sign*width*.488,-d-.112,z+.027)]
            solid(s,"warm" if sign<0 else "block",row[::(-sign)])
            solid(s,"quoin",[(x,-d-.17,z+delta),(x+sign*width*.488,-d-.112,z+.027),
                              (x,-d-.111,z+.013)][::(-sign)])
            for j in range(1,7):
                v=z+h*j/7
                if v<z+delta:continue
                r=x+sign*width*.5
                face_line(s,"coping-bed",r,v,x,v,d+.116,.011,.024)
        quad(s,"ledge",x,z+h-.042,d,width+.026,.092,.302)

def stepped_columns(s,x,y,b,t):
    for i in range(4):
        d=.094+.089*i
        w=1.44-.26*i
        deco_rect(s,"bedford" if i%3 else "warm",x,(t+b)/2,y+d,w,t-b,.192,.057)
        for j in range(1,8):
            quad(s,"quoin",x,b+(t-b)*j/8,y+d+.095,w,.015,.019)
        quad(s,"ledge",x,t-.043,y+d,w+.019,.086,.245)
    quad(s,"acid",x,(t+b)/2,y+.491,.162,t-b,.06)

def upper_wall(s,xs,l,r,y,front,dh):
    base=H81-.807
    top=H85-.316
    h=(dh-base)/3
    total=0
    mark=l
    for idx,(x,n,pitch) in enumerate(xs):
        left=x-n*pitch/2
        right=x+n*pitch/2
        chequers(s,mark,left,y,base,top,18,idx+51)
        mark=right
        central=front and abs(x)<XH
        if central:
            for j in range(5):
                q=x+(j-2)*pitch*.386
                face_line(s,"ledge",q,top-.52,q-.213,top-.094,y+.142,.103,.089)
        else:keystone(s,x,y,dh,n*pitch*.957,top-dh)
        chequers(s,left,right,y,dh,top,7,idx+27)
        for k,u in enumerate(lights_for((x,n,pitch))):
            for j in range(3):
                yy=base+h*j
                d=0 if central or j else .79
                if d:chequers(s,u-.5*pitch,u+.5*pitch,y,yy,yy+d,1,k)
                pressed_metal(s,u,y,yy+d,1.21-d,pitch-.378)
                sash(s,u,y,yy+1.21,h-1.21,pitch-.378,91*k+31*j+idx+66,False)
                steel_surround(s,u,y,yy+d,h-d,pitch-.378,.189,j)
                if (k+idx+j)%5==1 or j==2 and idx%3==2:
                    # Louvered vents also occupy sash openings at the crown.
                    for b in range(17):
                        quad(s,"window",u,yy+1.278+b*(h-1.31)/17,y+.217,pitch-.512,.081,.028)
                total+=1
        if central:spear_fin(s,x,y,dh,n*pitch,5.145)
    chequers(s,mark,r,y,base,top,18,41)
    quad(s,"acid",(l+r)*.5,top+.114,y-.133,r-l,.228,.475)
    quad(s,"ledge",(l+r)*.5,top+.268,y-.166,r-l+.072,.105,.588,.016)
    return total

def viewer(s):
    # Viewer body pivots between two trunnions in a cast yoke.
    turn(s,"iron-viewer",[(0,.02),(.252,.02),(.252,.071),(.197,.1),(.142,.127),
                           (.112,.151),(.088,.189),(.055,.24),(.049,.335),
                           (.049,1.054),(.06,1.064),(.06,1.142),(.047,1.159),(0,1.177)],48)
    drum(s,"step",.297,.0,.069,56,bevel=.006)
    for a in range(4):
        u=a*pi/2+.168
        rod(s,"step",radial(u,.217,.057),radial(u,.217,.289),.012,8)
        x,y,h=radial(u,.217,.287)
        drum(s,"step-wear",.013,h,h+.011,7,(x,y,0))
    for h in (.149,.27):
        annulus(s,"step",.199,.254,h,h+.019,48)
        ring(s,"step-wear",.237,h+.018,.004,56,6)
        for j in range(36):
            a=j*tau/36
            box(s,"step-wear",radial(a,.219,h+.0195),(.008,.029,.005),az=a+.47)
    drum(s,"scope-peel",.055,.329,.367,32)
    ring(s,"nickel",.052,.37,.006,28,8)
    rod(s,"silver",(.0,.035,.356),(0,.509,.344),.013)
    drum(s,"scope",.101,1.024,1.035,34)
    drum(s,"blackiron",.059,1.036,1.115,32)
    for k in range(24):
        a=k*tau/24
        drum(s,"iron-viewer",.004,1.035,1.04,6,radial(a,.088,0))
    # Slanted information card with rivets and typeset rows.
    m=len(s["v"])
    quad(s,"stainless",0,0,0,.113,.142,.019,.004)
    quad(s,"iron-viewer",0,0,.01,.084,.116,.003)
    quad(s,"radome",0,0,.012,.079,.109,.002)
    for k in range(8):
        quad(s,"grey",0,.039-.011*k,.013,.068-.019*(k%3),.002,.002)
    for v in (-1,1):
        for u in (-1,1):quad(s,"iron-viewer",u*.047,v*.062,.012,.005,.005,.003)
    for j in range(m,len(s["v"])):
        x,y,z=s["v"][j]
        s["v"][j]=(x,y*.849+z*.528-.094,z*.849-y*.528+.888)
    for sign in (-1,1):
        path=[(.0,1.115),(.069,1.164),(.152,1.277),(.181,1.363),(.185,1.427)]
        vpath(s,"iron-viewer",[(sign*u,h) for u,h in path],0,.021,10)
        rod(s,"nickel",(sign*.146,0,1.414),(sign*.217,0,1.414),.026,18)
        rod(s,"scope",(sign*.202,0,1.414),(sign*.222,0,1.414),.038,18)
    # Chamfered teardrop casting with a raised knurled bezel.
    rings=[]
    for y,r in ((.129,.796),(.111,.963),(.086,1),(-.084,1),(-.106,.928),(-.115,.862)):
        rings.append([(.15*r*cos(a)*(1+.279*sin(a)),y,1.368+.208*r*sin(a))
                      for a in [-j*tau/44 for j in range(44)]])
    loft(s,"scope",rings[::-1],smooth=True,caps=True)
    m=len(s["v"])
    drum(s,"scope-peel",.137,.104,.126,48)
    drum(s,"scope",.091,.127,.146,38)
    ring(s,"stainless",.134,.129,.005,48,8)
    for a in (0,pi):
        u=.034*cos(a)
        for r,d,h,k in ((.031,.144,.031,"brushed"),(.027,.175,.017,"stainless"),
                        (.023,.19,.014,"scope"),(.018,.204,.007,"iron-viewer"),
                        (.012,.211,.002,"lens")):
            drum(s,k,r,d,d+h,20,(u,.041,0))
        ring(s,"nickel",.026,.191,.004,26,6,(u,.041,0))
        drum(s,"blackiron",.045,-.161,-.11,24,(u*1.801,.014,0))
        drum(s,"lens",.036,-.163,-.161,24,(u*1.801,.014,0))
    for j in range(37):
        a=j*tau/37
        box(s,"brushed",radial(a,.089,.137),(.005,.008,.018),a)
    drum(s,"red",.012,.144,.15,24,(0,.081,0))
    stand(s,m)
    spin_at(s,m,0,0,0,1.429)
    quad(s,"scope-peel",0,1.368,.149,.094,.13,.026,.008)
    for i in range(3):
        quad(s,"nickel",0,1.404-.023*i,.162,.067,.019,.005,.001)
        quad(s,"iron-viewer",0,1.404-.023*i,.166,.057,.006,.008)
    for t in (-1,1):
        quad(s,"stainless",t*.034,1.319,.164,.007,.007,.008)
    quad(s,"joint",0,1.33,.165,.044,.033,.007,.002)
    for z in (1.407,1.427):
        quad(s,"iron-viewer",-.094,z,.134,.053,.016,.012)
        quad(s,"seam",-.094,z,.141,.043,.004,.005)

def cage_panels(s,w,d,h,span,short=False):
    pitch=w/span
    for i in range(span+1):
        x=-w/2+i*pitch
        if i<span:
            for b in (.411,.816):
                for t in (-1,1):
                    face_line(s,"silver",x,b+t*.199+h,x+pitch,b-t*.199+h,d+t*.004,.007,.007)
        u=x-(.042 if i==span else 0)
        box(s,"rolled",(u,-d,h+.533),(.037,.055,.998))
        tube(s,"stainless",[(u,-d-.13,h+.021),(u,-d-.112,h+.15),
                             (u,-d+.194,h+.167),(u,-d+.221,h+.136),
                             (u,-d+.221,h-.071)],.014,9)
        rod(s,"silver",(u,-d+.221,h-.062),(u,-d+.236,h-.062),.019,9)
        for k in (0,1):
            box(s,"silver",(u,-d,h+.174+k*.869),(.069,.086,.045))
    n=span*(5 if not short else 4)
    for i in range(n):
        x=-w/2+(i+.5)*w/n
        p=[(x,-d,h+1.035),(x,-d,h+1.591)]
        for j in range(13):
            f=j*pi/24
            p.append((x,-d+.512*(1-cos(f)),h+1.741+.449*sin(f)))
        p.extend([(x,-d+.638,h+2.154),(x,-d+.749,h+2.049)])
        tube(s,"stainless",[(u*(1-(v+d)*.828428/w),v,z) for u,v,z in p],.0125,7)
    for dy,dz,r in ((0,.159,.013),(0,.614,.009),(0,1.039,.027),(.513,2.183,.029)):
        u=w/2-dy*.414214
        rod(s,"brushed",(-u,-d+dy,h+dz),(u,-d+dy,h+dz),r,10)

def terrace_heater(s):
    for t in (-1,1):
        x=t*.368
        beam(s,"iron-viewer",(x,-.019,3.425),(x,-.419,3.027),.043,.046)
        beam(s,"nickel",(x,-.411,3.001),(x,-.722,3.062),.049,.047)
        quad(s,"rolled",x,3.402,.036,.085,.187,.048,.011)
    for i in range(2):
        u=.455+i*.199
        box(s,"iron-viewer",(0,-u,2.999),(.854,.167,.089),bevel=.033)
        for j in range(7):
            box(s,"crease",(0,-u-.077+.025*j,3.043),(.813,.006,.034))
        for x in (-.269,0,.269):
            box(s,"rust",(x,-u,2.954),(.257,.144,.015))
            for j in range(3):
                v=-u+(j-1)*.039
                rod(s,"heater",(x-.118,v,2.941),(x+.118,v,2.941),.011,9)
            for j in range(10):
                box(s,"nickel",(x-.117+j*.026,-u,2.925),(.005,.149,.005))

def lower_gallery(s,w,y,count):
    pitch=w*2/count
    quad(s,"iron-viewer",0,.069,y,w*2,.12,.149)
    for i in range(count):
        x=-w+(i+.5)*pitch
        if i==count//2 and count%2==1:
            quad(s,"gloss",x,1.191,y,pitch,2.392,.154)
            for t in (-1,1):
                u=x+t*pitch*.24
                quad(s,"brushed",u,1.191,y+.047,pitch*.462,2.335,.138)
                quad(s,"vision",u,1.326,y+.091,pitch*.391,1.865,.094)
                quad(s,"rolled",u,1.077,y+.201,pitch*.37,.041,.086,.011)
            quad(s,"stainless",x,2.439,y,pitch,.119,.189)
        else:
            quad(s,"charcoal",x,.526,y,pitch-.011,1.023,.168,.009)
            for j in range(5):
                for u in (-.48,.477):
                    quad(s,"iron-viewer",x+u*pitch,.079+.208*j,y+.088,.023,.026,.022)
            quad(s,"balustrade" if i%8 else "lightwell",x,1.718,y+.024,pitch,1.476,.089)
        quad(s,"slate-glass",x,3.038,y,pitch,1.169,.079)
        for d in (-1,1):
            u=x+d*(pitch*.5-.027)
            deco_rect(s,"crease",u,2.344,y+.066,.054,2.653,.158,.012)
            for j in range(14):
                quad(s,"stainless",u,1.107+j*.186,y+.149,.017,.018,.017)
        quad(s,"silver",x,2.477,y+.073,pitch,.075,.162)
        quad(s,"stainless",x,3.572,y+.067,pitch,.092,.182)
        if not (i==count//2 and count%2==1):
            quad(s,"chrome",x,1.03,y+.081,pitch,.077,.169)
            for j in range(11):
                u=x+pitch*(j-5)/11
                quad(s,"mat",u,.983,y+.148,.019,.021,.021)
    quad(s,"rolled",0,3.747,y,w*2,.31,.314)

def tier_panel(s,w,y,z,h):
    # Sheet-metal courses with folded lower edge and vertical grille.
    n=round(w*2/.817)
    d=w*2/n
    quad(s,"brushed",0,z+.049,y,2*w,.088,.186)
    for i in range(n):
        x=-w+d*(i+.5)
        quad(s,"lightmetal",x,z+h*.228,y-.015,d-.009,h*.433,.159)
        quad(s,"nickel",x,z+h*.953,y,d-.004,h*.086,.205)
        quad(s,"spider",x,z+h*.665,y-.033,d-.017,h*.49,.105)
        for j in range(7):
            quad(s,"fold" if j else "lightmetal",x+d*(j-3.39)/7,z+h*.662,y+.017,.029,h*.504,.117)
    for dz in (.437,.9,.975):
        quad(s,"stainless",0,z+h*dz,y+.069,2*w,.039,.127)

def banner(s,x,y,z,az):
    # Cloth drape and streamlines across each stitched stripe.
    m=len(s["v"])
    drum(s,"silver",.018,z,z+3.449,13)
    oval(s,"nickel",(0,0,z+3.459),(.047,.047,.063),12,7)
    def wave(u,t):
        return (u*(.917-.13*t),.131*sin(u*9+1.2*t)*u+.237*u,.036*sin(5*u-2*t)+z+3.41-.533*t-.569*u)
    for j in range(13):
        for i in range(26):
            k="usa-blue" if j<7 and i<11 else "usa-white" if j%2 else "usa-red"
            pts=[wave((i+a)/26,(j+b)/13) for a,b in ((0,0),(0,1),(1,1),(1,0))]
            checker(s,k,pts)
            checker(s,k,[(u,v+.002,h) for u,v,h in pts[::-1]])
    for j in range(9):
        n=6-j%2
        for i in range(n):
            p=wave((i+1-j%2*.5)*.063,.048+.055*j)
            oval(s,"usa-white",p,(.009,.006,.009),6,3)
    for z0 in (1.641,2.115):
        box(s,"brushed",(0,.118,z+z0),(.086,.332,.058))
    spin_at(s,m,az,x,y)

def opal_window(s,x,depth,z,w,h):
    # Opal and dark green glazed strips are staggered at thirds.
    for i in range(3):
        u=x+w*(i-1)/3
        width=w/3
        q=z
        pitch=h/19
        for j in range(20):
            t=min(z+h,z+pitch*(j+.51*(i!=1)+.992*(i==1)))
            if t-q<.062:break
            quad(s,("greenhouse","shadow-green","greenhouse","rhythm")[(i+j*7)%4],
                 u,(q+t)/2,depth,width-.025,t-q,.084)
            quad(s,"silver",u,q,depth+.065,width,.044,.065)
            q=t
        for p in (-1,1):
            deco_rect(s,"stainless",u+p*(width/2-.016),z+h/2,depth+.084,.031,h,.182,.009)
            for j in range(13):
                quad(s,"brushed",u+p*(width/2-.016),z+h*(j+.5)/13,depth+.168,.038,.025,.029)

def shell_blade(s):
    # Four bronze-backed aluminium wings stand on the diagonals. In
    # axial photographs two flanks frame a strip of three lights. The
    # restored polished nose faces the camera in the diagonal view.
    z=PLENUM
    stations=[(10.703,z-.061),(10.29,338.338),(10.071,338.847),
              (9.374,338.847),(8.939,344.949),(8.637,345.457),
              (8.107,345.457),(7.657,352.211),(7.481,352.793),
              (6.779,352.793),(6.541,365.113),(6.167,367.351),
              (5.771,368.273),(5.673,370.661),(5.478,371.294)]
    back=4.367
    # One continuous cap wraps the steps. The seams and reverse folds
    # use the same section, so the radial rails meet the raked edges.
    def nose(h):
        for (u,a),(v,b) in zip(stations,stations[1:]):
            if b>a and h<=b:return u+(v-u)*(h-a)/(b-a)
        return stations[-1][0]
    def width(r):
        return 1.676-.0631*(r-5.417)
    def profile(r,h):
        a=width(r)
        return [(-1.977,-back,h),(-a-.081,-r+.343,h),(-a,-r+.061,h),
                (-a*.833,-r-.053,h),(-a*.552,-r-.104,h),(-a*.341,-r-.139,h),
                (0,-r-.171,h),(a*.341,-r-.139,h),(a*.552,-r-.104,h),
                (a*.833,-r-.053,h),(a,-r+.061,h),(a+.081,-r+.343,h),(1.977,-back,h)]
    # The horizontal middle faces have their own normals at every ledge.
    for j,((r,h),(q,t)) in enumerate(zip(stations,stations[1:])):
        lo=profile(r,h)
        hi=profile(q,t)
        if abs(t-h)>.07:
            for k in range(13):
                e=(k+1)%13
                colour=["alloy","cloud-shadow","alloy","ridge","alloy","cloud",
                        "cloud","alloy","ridge","rolled","cloud-shadow","alloy","grain"][k]
                solid(s,colour,[lo[k],lo[e],hi[e],hi[k]])
            for k in (2,3,4,5,7,8,9,10):
                rod(s,"rolled" if k%2 else "silver",lo[k],hi[k],.023,6)
        else:
            p=lo[1:-1]+hi[-2:0:-1]
            solid(s,"rolled",p)
        if t-h>3:
            count=round((t-h)/2.117)
            for i in range(1,count):
                u=h+(t-h)*i/count
                m=profile(nose(u),u)
                for k in (1,2,3,8,9,10):rod(s,"grain",m[k],m[k+1],.008,5)
    solid(s,"cloud",profile(*stations[-1]))
    solid(s,"grain",profile(*stations[0])[::-1])
    for j in range(4):
        a=1.64-.258*j
        h=371.055-.358*j
        for t in (-1,1):
            u=t*a
            m=h-.488
            k=0 if j==0 else .31
            ridge=(u,-nose(h)-.211,h)
            toe=(u,-nose(m)-.223,m)
            head=(0,-nose(h)-.212,h)
            q=(0,-nose(m)-.228,m)
            solid(s,"cloud" if j%2 else "rolled",[q,toe,ridge,head][::t])
            rod(s,"joint" if j==0 else "alloy",head,ridge,.044,8)
            face_line(s,"silver",u,h,u-t*(.278+k*.164),h-.369,nose(h)+.232,.036,.042)
    for h in (366.083,362.989,359.215,353.175):
        r=nose(h)
        rod(s,"joint",(0,-r-.143,h),(0,-r-.188,h),.076,11)
        rod(s,"wire",(0,-r-.181,h),(0,-r-.207,h),.063,12)

    # Paired fan-shaped webs and change in relief across the three steps.
    for sign in (-1,1):
        n=len(s["v"])
        idx=len(s["f"])
        for j,(r,h) in enumerate(((10.161,337.724),(9.338,339.194),
                (8.966,341.876),(8.527,344.955),(7.949,345.865),
                (7.786,348.582),(7.473,352.286),(6.699,354.374))):
            x=5.234
            a=z+.089
            v=1.994+.024*j
            d=min(.597,.25*(r-x))
            pts=[(x,a),(r,h-.105),(r-d,h+.049),(x,a+(h-a)*.164)]
            facade(s,("alloy","cloud-shadow","alloy","cloud")[j%4],pts,v-.069,v+.013)
            face_line(s,"cloud",x,a,r,h-.095,v+.035,.071,.072)
            face_line(s,"joint",x+.015,a,r,h-.211,v+.039,.021,.062)
        for j,(r,h,u,q) in enumerate(((9.72,z+.013,9.114,338.857),
                 (8.441,z+.008,7.977,345.47),(7.39,z+.009,6.821,352.789),
                 (6.349,z,6.089,365.08))):
            face_line(s,"stainless",r,h,u,q,1.937,.073,.181)
            face_line(s,"joint",r+.071,h,u+.083,q,1.963,.036,.141)
        # Local X is radial reach. Map each flange to the tapered wall
        # and reverse the winding of the reflected half.
        q=[]
        for u,y,h in s["v"][n:]:
            r=nose(h)
            f=min(1,max(0,(u-back)/max(.482,r-.343-back)))
            x=1.977+f*(width(r)+.081-1.977)
            q.append((sign*(x+(-y-1.942)*.493),-min(u,r-.317),h))
        s["v"][n:]=q
        if sign>0:s["f"][idx:]=[p[::-1] for p in s["f"][idx:]]

def brace(s):
    # Painted double flange Y-bents with bolted upper flanges.
    d=3.353
    quad(s,"spider",0,1.273,d,.312,2.548,.269,.009)
    for t in (-1,1):
        quad(s,"lift",t*.182,1.259,d,.066,2.519,.324,.007)
        quad(s,"pewter",t*.128,.909,d+.163,.11,1.819,.024,.005)
        quad(s,"joint",t*.128,.909,d-.163,.152,1.819,.027,.006)
        u=t*.628
        for k,w,r,v in (("spider",.75,.114,0),("lift",.755,.14,.089),("grain",.776,.141,-.091)):
            face_line(s,k,t*.106,.463,u,2.588,d+v,r,.134 if not v else .025)
        for b in (.492,.571,.906,1.591,2.112):
            q=t*(.106+.522*(b-.463)/2.125)
            rod(s,"joint",(q,-d-.129,b),(q,-d+.134,b),.017,9)
        quad(s,"wire",t*.631,2.548,d,.26,.061,.362,.006)
        quad(s,"wire",t*.115,.018,d,.201,.037,.374,.004)

def inlay(s):
    # Polished black terrazzo with inlaid setbacks and stepped crowns.
    for k,(x,w,y,t) in enumerate(((.761,.166,2.671,3.134),(.512,.189,2.427,3.471),
                                  (.232,.243,1.793,3.758),(-.125,.347,1.719,4.19),
                                  (-.457,.216,1.851,3.281),(-.724,.204,2.465,3.039))):
        for a in (-1,1):
            u=x+w*.398*a
            panel(s,"nickel" if k%3 else "stainless",[(u-.022,-y),(u+.022,-y),
                  (u+.022,-t-.043*a),(u-.022,-t+.052*a)],0,.006)
        if k%2==0:
            rect(s,"rolled",x-.017,-t-.131,.0,x+.016,-y,.007)
            for j in range(3):
                v=t-.122-j*.236
                p=[(x-w*.414,-v),(x,-v-.066),(x+w*.412,-v),(x+w*.416,-v+.047),
                   (x,-v+.023),(x-w*.412,-v+.054)]
                panel(s,"silver",p,0,.006)
        if k in (1,3,4):
            q=w*.219
            z=t+.143
            for a in (-1,1):
                rect(s,"ridge",x+q*a-.014,-z,.0,x+q*a+.015,-y,.005)
            rect(s,"rolled",x-.016,-z-.105,.0,x+.016,-y,.006)
            if k==3:
                rect(s,"rolled",x-.081,-z-.076,.0,x+.081,-z+.101,.008)
                rect(s,"rolled",x-.007,-z-.309,.0,x+.007,-z,.009)

def mast_frame(s,n,r0,r1,lo,hi,divisions,az,bar,rad,loops=False):
    # Tapered bays with crossed lattice, angle iron, gussets, and a service ladder.
    for j in range(n):
        a=az+j*tau/n
        b=a+tau/n
        x=radial(a,r0,lo)
        y=radial(a,r1,hi)
        rod(s,"galv",x,y,bar,10)
        for i in range(divisions):
            f0=i/divisions
            f1=(i+1)/divisions
            z=lo+f0*(hi-lo)
            h=lo+f1*(hi-lo)
            u=r0+(r1-r0)*f0
            v=r0+(r1-r0)*f1
            p=radial(a,u,z)
            q=radial(b,u,z)
            t=radial(a,v,h)
            e=radial(b,v,h)
            rod(s,"horizontal",p,q,rad,8)
            beam(s,"galv" if i%3 else "rod",p,e,rad*1.37,rad*1.18)
            beam(s,"horizontal",q,t,rad*1.446,rad*1.019)
            rod(s,"pewter",radial(a,u,z-rad*1.63),radial(a,u,z+rad*1.63),bar*1.5,10)
            if i==divisions-1:rod(s,"horizontal",t,e,rad,8)
            if loops:
                v0=a+pi/n
                d=(r0+r1)*.5*cos(pi/n)
                aa=radial(v0,d,z)
                bb=radial(v0,d+.839,z)
                cc=radial(v0,d+.839,h)
                dd=radial(v0,d,h)
                tube(s,"joint",[p,bb,cc,t],.019,8)
                rod(s,"galv",aa,bb,.031,8)
                beam(s,"galv",bb,dd,.03,.03)

def channels(s,al,hi,r,theta,n,span,clr):
    u=theta
    rod(s,"rod",radial(u,r,al),radial(u,r,hi),.029,9)
    for j in range(n):
        f=(j+.5)/n
        z=al+(hi-al)*f
        rod(s,"horizontal",radial(u,r-.474,z),radial(u,r+.267,z),.014,7)
        for t in (-1,1):
            pts=[radial(u,r+.204,z,t*span*.381),radial(u,r+.11,z,t*span*.789),
                 radial(u,r+.026,z,t*span*.903),radial(u,r-.09,z,t*span*.735),
                 radial(u,r-.01,z,t*.087)]
            tube(s,clr,[radial(u,r+.223,z,t*.02)]+pts,.013,6)

def climbs(s,al,hi,r,a,loops):
    # External maintenance ladder, hoops, stays, intermediate cross beams.
    t=ceil((hi-al)/.305)
    for k in (-1,1):
        rod(s,"rotor",radial(a,r,al,k*.236),radial(a,r,hi,k*.236),.024,9)
    for j in range(t):
        z=al+(j+.5)*(hi-al)/t
        rod(s,"brushed",radial(a,r,z,.236),radial(a,r,z,-.236),.015,8)
        if j%5==1:
            for v in (-1,1):
                rod(s,"horizontal",radial(a,r,z,v*.236),radial(a,r-.57,z,v*.236),.029,7)
        if j%4==3 and loops:
            row=[radial(a,r+.135+.456*cos(b),z,.411*sin(b)) for b in circle(-1.967,1.967,14)]
            tube(s,"rod",row,.014,6)
    if loops:
        for t in (-1.3,-.622,0,.622,1.3):
            rod(s,"joint",radial(a,r+.135+.456*cos(t),al,.411*sin(t)),
                radial(a,r+.135+.456*cos(t),hi,.411*sin(t)),.013,6)

def perch(s,r0,r1,h,n,az):
    annulus(s,"rod",r0,r1,h-.227,h-.093,n)
    annulus(s,"horizontal",r0,r1,h-.094,h,n)
    for j in range(n):
        a=j*tau/n+az
        beam(s,"galv",radial(a,r0*.9,h-1.012),radial(a,r1-.019,h-.198),.087,.103)
        beam(s,"joint",radial(a,r0*.887,h-.24),radial(a,r1,h-.24),.076,.089)
        rod(s,"horizontal",radial(a,r1-.069,h-.139),radial(a,r1-.069,h+1.032),.023,8)
        for k in range(2):
            z=h+.529+.514*k
            rod(s,"rod",radial(a,r1-.069,z),radial(a+tau/n,r1-.069,z),.019,8)
        if j%4==0:
            drum(s,"aircraft-red",.069,h+1.056,h+1.231,12,radial(a,r1-.066,0),.029)

def relay(s,x,y,z,r,az,wall=False):
    n=len(s["v"])
    if wall:
        for a in (-1,1):
            for t in (-1,1):
                beam(s,"pewter",(x+a*r*.608,y+.392,z+r*t*.637),
                     (x,y-.503,z),.081,.093)
        y-=.585
    else:
        drum(s,"horizontal",.139,0,z*.96,14,(x,y,0))
        box(s,"flashing",(x,y,.077),(.653,.716,.154),bevel=.018)
        for t in (-1,1):
            beam(s,"joint",(x+t*.354,y,.137),(x,y,z*.554),.055,.062)
    # Axial shell and opaque weather cover.
    n=len(s["v"])
    turn(s,"pewter",[(.0,-r*.12),(r*.228,-r*.085),(r*.564,.037),(r*.943,.151),
                     (r,.294),(r,.661)],32)
    drum(s,"dome",r,.623,.714,40,bevel=.034)
    for h in (.191,.491,.614):ring(s,"joint",r-.009,h,.015,36,7)
    for i in range(14):
        a=i*tau/14
        rod(s,"mast",radial(a,r*.994,.26),radial(a,r,.618),.011,6)
        drum(s,"galv",.015,.714,.728,6,radial(a,r*.965,0))
    stand(s,n)
    spin_at(s,n,az,x,y,z)

def rooftop_units(s,x,y,w,d,z,n):
    box(s,"galv",(x,y,z+.491),(w,d,.964),bevel=.052)
    for t in (-1,1):
        for i in range(12):
            box(s,"rod",(x,y+t*d*.497,z+.148+i*.056),(w-.142,.031,.031))
    for i in range(n):
        p=x+(i-(n-1)/2)*w/n
        r=min(w/n*.414,d*.431)
        drum(s,"wire",r,z+.969,z+.986,24,(p,y,0))
        for j in range(6):
            a=j*tau/6
            b=a+.523
            prism(s,"galv",[(p+u*cos(v),y+u*sin(v)) for u,v in
                             ((.087,a),(r*.976,a+.397),(r*.934,b+.606),(.094,b))],z+.984,z+1.009)
            rod(s,"brushed",(p,y,z+1.047),(p+r*cos(a),y+r*sin(a),z+1.014),.009,6)
        for j in (2,4,6,8):
            ring(s,"grain",r*j/8,z+1.027,.009,28,6,(p,y,0))
        drum(s,"mast",.115,z+1.014,z+1.096,16,(p,y,0))

def projectors(s,x,y,z,az,count):
    m=len(s["v"])
    length=count*.464
    box(s,"joint",(0,0,.391),(length,.068,.077))
    for t in (-1,1):
        u=t*length*.383
        box(s,"galv",(u,0,.189),(.064,.081,.378))
        box(s,"mat",(u,0,.026),(.112,.261,.053))
    for i in range(count):
        a=(i-(count-1)/2)*.464
        box(s,"wire",(a,0,.516),(.407,.329,.195),bevel=.013,tilt=.276)
        for j in range(3):
            v=(j-1)*.098
            for k in range(4):
                u=a+(k-1.5)*.093
                box(s,"lamp",(u,v,.619+v*.284),(.067,.065,.015),bevel=.005,tilt=.276)
    spin_at(s,m,az,x,y,z)

def dressed(s,x0,x1,y,z,h,bands,key="pier"):
    if x1-x0<=.015:return
    w=x1-x0
    n=max(1,round(w/.867))
    for i in range(n):
        for j in range(bands):
            a=x0+(i+.5)*w/n
            k=key if (i+j)%6 and j%5 else "column" if i%3 else "buff"
            quad(s,k,a,z+h*(j+.5)/bands,y-.068,w/n-.007,h/bands-.009,.205)
            if (i*3+j*7)%5==1:
                quad(s,"runnel",a,z+h*(j+.057)/bands,y+.034,.006,h/bands*.114,.006)

def grooved(s,x,y,w,z,t,thick=True):
    # Vertical fluting and the inverted chevrons of the stone mullions.
    n=7 if thick else 5
    nr=max(1,round((t-z)/1.34))
    for i in range(n):
        f=(i+.5)/n*2-1
        u=x+f*w*.5
        p=(.127 if thick else .059)*(1-f*f)
        v=.121*abs(f)
        for j in range(nr):
            high=z+(j+1)*(t-z)/nr
            lo=z+j*(t-z)/nr
            if j==nr-1:high+=.293-v*2 if thick else .19-v
            deco_rect(s,"buff" if i%3==1 else "pier",u,(lo+high)/2,y+p-.044,
                      w/n-.004,high-lo-.008,.261,min(.071,w/n*.198))
    if thick:
        for j in range(5):
            hi=t+.013-j*.256
            q=.158-.015*j
            for d in (-1,1):
                face_line(s,"runnel",x,hi,x+d*.052,hi-q,y+.237,.029,.078)
                face_line(s,"drip",x,hi-.013,x+d*.025,hi-q*.73,y+.276,.011,.006)
        for d in (-1,1):
            u=x+d*w*.257
            p=[(u-.077,z+.01),(u+.077,z+.01),(u+.043,z+5.116),(u,z+8.698),(u-.034,z+6.761)]
            facade(s,"runnel",p,y+.163,y+.175)

def street_sash(s,x,y,z,h,w,floor_number,index):
    # Dark red trim and the four-part ground mezzanine pane.
    quad(s,"pointing",x,z+h/2,y-.102,w+.027,h+.016,.127)
    if floor_number!=2:
        sash(s,x,y-.231,z,h,w,index,False)
    else:
        quad(s,"riegel",x,z+h/2,y-.106,w,h,.122)
        q=(0,.148,.515,.832,1)
        for j in range(4):
            m=z+(q[j]+q[j+1])*h*.5
            k=("glaze","spire-glass","bay","night")[j]
            quad(s,k,x,m,y-.043,w-.108,(q[j+1]-q[j])*h-.082,.044)
            quad(s,"riegel",x,z+h*q[j]+.016,y-.007,w,.073,.059)
    for d in (-1,1):
        quad(s,"window",x+d*(w/2-.033),z+h/2,y-.017,.068,h,.053)
        quad(s,"pier",x+d*(w/2+.019),z+h/2,y-.044,.053,h,.182)
    if index%23==5 and floor_number in (3,4):
        for j in range(12):
            quad(s,"riegel",x,z+.541*h+j*.037*h,y+.003,w-.11,.069,.032)
    quad(s,"flashing" if floor_number==5 else "water",x,z-.014,y,w+.032,.036,.126)
    if floor_number in (4,5):
        for j in range(3):
            quad(s,"buff" if j%2==0 else "drip",x,z+h+.057+j*.079,y+.041,w+.014,.072,.053)
    if floor_number in (2,3):
        for sign in (-1,1):
            for i in range(4):
                d=x+sign*(.37+.071*i)
                t=z+h+.019
                h0=.85+.518*sin(x*17+sign*1.14+i*2.176)**2
                facade(s,"runnel" if i else "drip",[(d-.034,t),(d+.034,t),
                       (d+.026,t+h0*.47),(d,t+h0),(d-.021,t+h0*.386)],y+.031,y+.037)

def ground_bays(s,x0,x1,y,xs,portal=False,west=False):
    mark=x0
    z=HSTORE
    n=0
    for i,x in enumerate(xs):
        w=WIDTH if not portal else 1.493
        l=x-w/2
        r=x+w/2
        u=(mark+l)/2
        dressed(s,mark,l,y,z,PARA-z,14)
        if not portal and not west:
            if l-mark>1.04:
                grooved(s,u,y,min(1.639,l-mark-.058),z+.593,17.64)
            elif l-mark>.448:
                grooved(s,u,y,min(.798,l-mark-.019),z+.594,17.529,False)
        t=z
        for j,(a,b) in enumerate(OFFICES):
            dressed(s,l,r,y,t,a-t,1)
            street_sash(s,x,y,a,b-a,w,2+j,i+int(abs(x)*231)+12*j)
            t=b
            n+=1
        dressed(s,l,r,y,t,PARA-t,2)
        mark=r
    dressed(s,mark,x1,y,z,PARA-z,14)
    if not portal and not west and x1-mark>.441:
        grooved(s,(mark+x1)/2,y,min(1.465,x1-mark-.042),z+.59,17.641)
    w=x1-x0
    x=(x0+x1)/2
    for h,r,d,q in ((18.893,.055,.046,"runnel"),(21.694,.172,.17,"buff"),
                    (21.849,.098,.252,"runnel"),(21.978,.139,.264,"buff"),
                    (23.167,.146,.104,"buff"),(23.318,.078,.146,"ledge")):
        quad(s,q,x,h,y+.027,w,r,d)
    if portal:
        for d in (-1,1):
            u=x+d*(w*.5-.753)
            grooved(s,u,y,1.298,z,23.378)
            quad(s,"pier",u,23.492,y-.446,1.327,.382,1.227)
        for j in range(3):
            quad(s,"pier" if j%2==0 else "buff",x,23.461+j*.198,y-.45,w+.121-j*.974,.236,1.113)
    return n

def gshape(ch):
    # Recut, fluted inscription modeled with the chamfered strokes seen
    # above the eagles. Each counter is outlined by separate returns.
    if ch=="I":return .356,[[(0,0),(.356,0),(.323,.089),(.323,.911),(.356,1),(0,1),(.026,.911),(.026,.089)]]
    if ch=="E":return .923,[[(0,0),(.92,0),(.951,.316),(.69,.166),(.499,.109),(.312,.096),
                        (.312,.465),(.417,.465),(.621,.376),(.621,.67),(.421,.571),(.312,.566),
                        (.312,.923),(.48,.902),(.744,.836),(.921,.71),(.885,1),(0,1),(.033,.927),(.033,.068)]]
    if ch=="M":return 1.163,[[(0,0),(.185,0),(.201,.625),(.535,.017),(.953,.671),(.92,0),(1.21,0),
                           (1.144,.931),(1.186,1),(.989,1),(.628,.433),(.216,1),(.018,1),(.057,.936)]]
    if ch in "PR":
        path=[(0,0),(.323,0),(.315,.913),(.422,.911),(.537,.86),(.59,.771),(.601,.61),
              (.555,.549),(.471,.493),(.335,.472),(.335,.434),(.495,.412),(.708,.441),
              (.831,.504),(.904,.619),(.899,.782),(.827,.888),(.714,.963),(.498,1),(0,1),(.029,.916),(.029,.062)]
        return .98,[path]+([[(.391,.445),(.618,0),(.998,0),(.548,.445)]] if ch=="R" else [])
    if ch=="T":return 1.041,[[(.335,0),(.687,0),(.68,.923),(.795,.899),(.908,.852),(1.063,.71),
                         (1.007,1),(.035,1),(-.019,.715),(.126,.842),(.249,.909),(.358,.923)]]
    if ch=="A":return 1.089,[[(0,0),(.178,0),(.427,.543),(.731,0),(1.103,0),(.52,1.017)],
                              [(.154,.224),(.764,.224),(.717,.312),(.205,.312)]]
    if ch=="S":return .869,[[(.029,.316),(.108,.194),(.211,.119),(.372,.076),(.501,.092),
               (.567,.165),(.559,.267),(.456,.352),(.168,.493),(.066,.582),(.008,.729),(.058,.884),
               (.181,.973),(.443,1.014),(.751,.968),(.78,.722),(.676,.844),(.537,.913),(.359,.92),
               (.287,.849),(.308,.755),(.37,.708),(.691,.549),(.813,.452),(.858,.352),(.841,.209),
               (.768,.105),(.661,.043),(.473,.002),(.242,.019),(.069,.076)]]
    return .472,[]

def inscription(s,title,x,y,z,width,height,colour,grooves=True):
    outlines=[gshape(ch) for ch in title]
    step=.139
    scale=width/(sum(w for w,p in outlines)+step*(len(title)-1))
    left=x-.5*width
    for w,sections in outlines:
        for contour in sections:
            q=[(left+u*scale,z+v*height) for u,v in contour]
            facade(s,colour,q,y,y+.038)
            if not grooves:continue
            # Work in the outline itself; inverted crossings cut out counters.
            for j in range(16):
                a=left+(j+.5)*scale/16
                h=[]
                for (x0,z0),(x1,z1) in zip(q,q[1:]+q[:1]):
                    if min(x0,x1)<=a<max(x0,x1):
                        h.append(z0+(z1-z0)*(a-x0)/(x1-x0))
                h.sort()
                for lo,hi in zip(h[::2],h[1::2]):
                    if hi-lo>.015:
                        deco_rect(s,"yellow",a,(lo+hi)/2,y+.043,.044*scale,hi-lo-.007,.014,.006)
        left+=(w+step)*scale

def small_letter(s,title,x,y,z,w,h,k="silver"):
    # Fine incised text, including building number and visitor entrance.
    alphabet={"3":["197988866535","5583817010"],"5":["8919156584827010"],
        "A":["105990","2474"],"B":["101979886515","1565837010"],
        "C":["89192918211080"],"D":["10196987827010"],"E":["89191080","1585"],
        "F":["101989","1585"],"G":["891929182110808545"],"H":["1019","8980","1585"],
        "I":["1989","1080","5950"],"L":["191080"],"M":["1019548980"],"N":["10198089"],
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

def shaft(s,x,y,k,z,h,r,flutes,span=pi):
    # Tangent scallops cycled around the stone and black-granite drums.
    for j in range(flutes):
        q=[]
        for t in range(9):
            a=span*((j+t/8)/flutes-.5)
            ri=r-(.041 if h>1 else .018)*sin(pi*t/8)
            q.append((x+ri*sin(a),-y-ri*cos(a)))
        p=[(x+(r-.209)*sin(a),-y-(r-.209)*cos(a)) for a in
            (span*((j+1)/flutes-.5),span*(j/flutes-.5))]
        panel(s,k,q+p,z,z+h)
    panel(s,k,[(x,-y+.06)]+[(x+(r-.109)*sin(a),-y-(r-.109)*cos(a))
            for a in circle(-span/2,span/2,flutes*2)],z+.012,z+h-.011)

def eagle(s):
    # Faceted breast, separated folded wings, hooked beak and the
    # angular fan of relief feathers rising from the fluted stone pier.
    for d in (-1,1):
        parts=[(.254,22.071),(.398,22.784),(.62,22.703),(.809,22.525),
              (.965,22.226),(1.074,21.881),(1.123,21.443),(1.121,20.891),
              (1.094,20.292),(1.053,19.687),(1.018,19.198),(.961,18.874)]
        for j in range(len(parts)-1):
            a,b=parts[j]
            c,h=parts[j+1]
            q=(.26,21.598-j*.201)
            pts=[q,(a,b),(c,h),(.31,21.387-j*.201)]
            pts=[(u*d,v) for u,v in pts]
            dep=.463+.021*j
            facade(s,"buff" if j%3 else "column",pts,.273,dep)
            face_line(s,"drip",d*.319,21.583-j*.201,a*d,b,dep+.003,.018,.029)
        outer=[(.307,21.735),(.783,21.624),(.832,20.857),(.717,19.387),(.532,19.628),
               (.511,20.256),(.33,20.872)]
        facade(s,"column",[(d*u,v) for u,v in outer],.424,.795)
        for j in range(4):
            u=d*(.501+.087*j)
            a=21.386-j*.095
            b=19.304-.062*j
            facade(s,"pier",[(u,a),(u+d*.127,a-.092),(u+d*.104,b),(u,b+.13)],.511,.872-.032*j)
            face_line(s,"runnel",u,a,u,b+.162,.876-.032*j,.032,.034)
        pts=[(d*.205,18.499),(d*.444,18.404),(d*.531,19.975),(d*.341,20.438),
             (d*.231,20.392),(d*.198,19.638)]
        facade(s,"buff",pts,.471,.949)
        for k in range(3):
            u=d*(.251+k*.077)
            face_line(s,"pier",u,20.181,u+d*.022,18.619,.947,.052,.063)
    rows=[]
    for z,rx,d,ry in ((19.907,.252,.728,.224),(20.328,.433,.689,.346),
                     (21.14,.582,.719,.593),(21.266,.539,.713,.585),
                     (21.31,.334,.656,.312),(21.704,.271,.711,.328),(21.871,.176,.784,.251)):
        rows.append([(rx*sin(a),-d-ry*cos(a),z) for a in [j*tau/12 for j in range(12)]])
    loft(s,"pier",rows,smooth=False,caps=True)
    oval(s,"buff",(0,-.771,21.771),(.268,.348,.356),10,6)
    rows=[]
    for h,x,y,r in ((21.596,.055,1.228,.023),(21.855,.221,1.075,.179),
                     (22.021,.137,.993,.208),(22.046,.067,.987,.095)):
        rows.append([(x*sin(a),-y-r*cos(a),h) for a in [i*tau/6 for i in range(6)]])
    loft(s,"column",rows,smooth=False,caps=True)
    for t in (-1,1):
        face_line(s,"drip",t*.042,21.914,t*.244,21.847,1.043,.036,.105)
        oval(s,"pointing",(t*.197,-.979,21.846),(.042,.052,.033),8,4)
        face_line(s,"buff",t*.096,21.607,t*.402,21.117,1.056,.123,.079)
    deco_rect(s,"buff",0,18.251,.648,1.048,.388,.436,.111)

def leaf_door(s,x,y,w,h,k="clear-door",colour="brushed",decorated=False):
    rect(s,k,x-w/2+.035,y-.016,.187,x+w/2-.035,y+.016,h-.048)
    for t in (-1,1):
        u=x+t*(w/2-.042)
        box(s,colour,(u,y,h/2+.029),(.079,.087,h-.047),bevel=.006)
        box(s,"nickel",(u+t*.035,y-.05,h/2+.061),(.014,.011,h-.158))
    for z,a in ((.184,.283),(h-.064,.106)):
        box(s,colour,(x,y,z),(w-.106,.093,a),bevel=.005)
    for z in (1.039,1.132):
        for t in (-1,1):
            rod(s,"stainless",(x-w/2+.062,y+t*.084,z),(x+w/2-.062,y+t*.084,z),.015,10)
            for d in (-1,1):
                u=x+d*(w/2-.086)
                rod(s,"nickel",(u,y,z),(u,y+t*.083,z),.014,9)
    for z in (.674,1.952):
        box(s,"joint",(x-w/2+.033,y-.044,z),(.027,.012,.103))
    if decorated:
        for i in range(14):
            u=x-w*.371+i*.742*w/13
            box(s,"joint",(u,y-.051,.165),(.007,.005,.201))
        for d in (-1,1):
            u=x+d*(w/2-.098)
            box(s,"brass-trim",(u,y-.046,h/2+.118),(.036,.046,h-.513))
        for z in (.337,h-.118):
            box(s,"deco",(x,y-.046,z),(w-.147,.049,.034))
        box(s,"spider",(x,y-.019,1.651),(.206,.006,.163))
        m=len(s["v"])
        ring(s,"nickel",.051,.031,.005,28,5)
        stand(s,m)
        spin_at(s,m,0,x,y,1.656)

def carousel(s,x,y,r,h,angle):
    # Curved sidelights and four glazed leaves share an independent pivot.
    n=len(s["v"])
    drum(s,"silver",r+.031,.022,.052,48)
    drum(s,"mat",r-.062,.051,.064,48)
    rod(s,"silver",(0,0,.06),(0,0,h),.047,14)
    for j in range(4):
        m=len(s["v"])
        leaf_door(s,r/2,0,r-.05,h-.068)
        spin_at(s,m,j*pi/2+angle)
    for j in range(2):
        a=j*pi+pi/2
        arc=(a-.793,a+.793)
        annulus(s,"clear-door",r-.015,r,.086,h-.115,20,arc)
        for z in (.065,1.029,h-.156):
            annulus(s,"nickel",r-.044,r+.023,z,z+.064,20,arc)
        for f in (a,arc[0],arc[1]):
            box(s,"silver",radial(f,r,h/2+.017),(.042,.086,h-.082),az=f,bevel=.009)
    drum(s,"brushed",r+.033,h-.129,h,48,bevel=.019)
    drum(s,"lamp",r*.47,h-.142,h-.118,32)
    spin_at(s,n,0,x,y)

def header(s,x,w,y,z,h,sharp=False):
    quad(s,"brushed",x,z+h/2,y,w,h,.189,.021)
    for i in range(5):
        quad(s,"joint",x,z+h*(i+1)/6,y+.097,w-.043,.008,.013)
    for t in (-1,1):
        a=x+t*(w/2+.006)
        for i in range(5):
            u=a+t*(.036*i-.073)
            quad(s,"silver" if i%2==0 else "steel",u,(z+h)/2,y+.019, .032,z+h,.176-.021*i)
    for k in range(3):
        quad(s,"stainless" if k%2 else "nickel",x,z+h-.042*k,y+.125,w+.106,.027,.033)

def stiles(s,x,w,y,h):
    quad(s,"slate-glass",x,h*.5,y,w,h,.125)
    for i in range(3):
        quad(s,"brushed",x+(i-1)*.046,h*.5,y+.035,.037,h,.151)
    for j in range(4):
        quad(s,"joint",x,h*(j+1)/5,y+.108,.143,.009,.029)
    for a in (1.197,1.327):
        quad(s,"wire",x,a,y+.103,.141,.141,.052,.006)

def night_display(s,x,y,w,i):
    # A shallow retail display behind the glazing. Lease-specific brands
    # and the tenancies beyond this depth aren't part of the study.
    quad(s,"showroom" if i%3==0 else "shadow-shop",x,2.167,y-1.351,w,4.262,.103)
    quad(s,"pier",x,.572,y-.688,w,.094,1.281)
    quad(s,"mat",x,3.846,y-.775,w,.139,1.539)
    for t in (-1,1):
        quad(s,"shadow-shop",x+t*(w/2-.036),2.123,y-.797,.083,4.04,1.84)
    for j in range(9):
        u=x+(.5+j-4.5)*w/9
        quad(s,"joint",u,3.756,y-.613,.041,.134,.081)
        quad(s,"lamp",u,3.674,y-.613,.089,.036,.087)
    if i%2:
        for j in range(3):
            z=.667+.476*j
            quad(s,"showroom",x,z,y-.669,w-.563,.071,.714)
            for n in range(12):
                u=x+(n-5.5)*(w-.831)/12
                h=.158+.131*(1+sin(3*n+3*i+j))*.5
                k=["silk","mat","marron","spider","radome"][(j+i+n*7)%5]
                quad(s,k,u,z+.041+h/2,y-.649,(w-.999)*.071,h,.347)
    else:
        quad(s,"teak",x,.891,y-.779,w*.78,.666,.656)
        for j in range(4):
            u=x+(j-1.5)*w*.171
            rod(s,"iron-viewer",(u,.932-y,1.2),(u,.932-y,1.85),.028,7)
            box(s,"mat",(u,.962-y,1.814),(.371,.084,.226),tilt=.171)
            box(s,"brushed",(u,.914-y,1.814),(.342,.013,.197),tilt=.171)

def cornice(s,x,y,w):
    quad(s,"onyx",x,4.365,y-.216,w,.911,.748)
    for t in (-1,1):
        for j in range(3):
            z=4.363+t*(.296+j*.057)
            quad(s,"chrome" if j%2 else "silver",x,z,y+.173,w,.037,.078)
    quad(s,"silver",x,4.814,y-.222,w,.046,.831)

def retail(s,u,v,y,count,venue,doors):
    # Black granite entablature and tripled aluminium string course.
    w=(v-u)/count
    for j in range(count):
        x=u+(j+.5)*w
        pier=j==doors or venue and j==count-1
        if not pier:night_display(s,x,y,w,j+count)
        if venue and pier:
            # Public Observatory entrance, separate from 350 Fifth. The
            # shallow display is lit beyond the recessed bank of doors.
            d=y-.922
            quad(s,"showroom",x,2.081,y-2.029,w,4.074,.116)
            quad(s,"jet",x,3.886,d,w,.164,2.146)
            quad(s,"basalt",x,.043,d-.128,w,.036,2.742)
            quad(s,"nickel",x,2.53,d+.271,4.797,.115,.462)
            for t in (-1,1):
                axis=x+1.571*t
                carousel(s,axis,-d+.134,.731,2.521,.926-.246*t)
                leaf_door(s,x+t*.408,-d,.789,2.496,"clear-door","brushed")
                quad(s,"stainless",x+.811*t,1.291,d+.143,.097,2.494,.548,.011)
                quad(s,"onyx",x+(w*.5-.353)*t,2.041,d+.026,.718,4.044,1.753)
                quad(s,"brushed",x+2.325*t,1.285,d+.421,.115,2.527,.225)
                quad(s,"gold-glass",axis,3.147,d,1.499,1.195,.027)
                quad(s,"nickel",x+.811*t,3.188,d+.056,.089,1.227,.085)
            quad(s,"gold-glass",x,3.147,d,1.567,1.211,.031)
            for i in range(19):
                axis=x+(i-9)*.246
                quad(s,"deco",axis,3.261,d-.472,.129,.405+.313*cos(i),.164)
                quad(s,"lamp",axis,3.014,d-.48,.109,.091,.126)
                quad(s,"lobby-metal",axis,3.797,d-.011,.036,.04,1.669)
            for i in range(4):
                axis=x+(i-1.5)*1.299
                drum(s,"nickel",.136,3.754,3.824,21,(axis,-y+.189,0))
                drum(s,"lamp",.116,3.746,3.768,21,(axis,-y+.189,0))
        elif pier:
            quad(s,"shop",x,2.036,y-1.532,w,4.058,.13)
            quad(s,"shadow-shop",x,3.839,y-.621,w,.097,1.628)
            quad(s,"basalt",x,.042,y-.706,w,.033,1.951)
            for t in (-1,1):
                a=x+t*w*.49
                quad(s,"jet",a,2.019,y-.638,.121,3.969,1.769)
                for k in range(3):
                    u0=x+t*w*(k+.5)/6
                    if k<2:leaf_door(s,u0,.031-y,w/6-.013,2.547,"shop-glass","lightmetal",k==0)
                    else:
                        quad(s,"shop-glass",u0,1.317,y,w/6-.105,2.336,.034)
                        quad(s,"brushed",u0,2.511,y,w/6,.116,.171)
                        quad(s,"brushed",u0,.111,y,w/6,.136,.179)
                quad(s,"nickel",x+t*w/3,1.283,y,.099,2.55,.21)
            quad(s,"silver",x,2.538,y,w,.074,.29)
            quad(s,"shop-glass",x,3.243,y,w-.044,1.297,.055)
        else:
            quad(s,"shop-glass",x,2.274,y-.012,w,3.36,.052)
            quad(s,"black-band",x,.316,y,w,.602,.224)
            for z in (.597,.644,3.039,3.099):
                quad(s,"silver",x,z,y+.043,w,.031,.161)
            if not venue:
                quad(s,"chrome",x,2.271,y+.033,.052,3.351,.097)
            else:
                for t in (-1,1):
                    quad(s,"brushed",x+t*w/6,2.271,y+.033,.114,3.351,.097,.007)
                    quad(s,"silver",x+t*w/6,2.271,y+.09,.051,3.351,.037)
                # Circular Siamese connection and caps on the black base.
                m=len(s["v"])
                for r,d1,d2,k in ((.222,0,.113,"brushed"),(.184,.106,.232,"chrome")):
                    drum(s,k,r,d1,d2,20)
                for t in (-1,1):
                    drum(s,"silver",.104,.213,.326,12,(t*.134,.134,0))
                    drum(s,"red",.078,.326,.364,12,(t*.134,.134,0))
                stand(s,m)
                spin_at(s,m,0,x+2.174,-y-.077,.292)
        cornice(s,x,y,w)
        if venue:
            small_letter(s,"OBSERVATORY",x,y+.219,4.273,1.98,.206,"lamp")
    for j in range(count+1):
        x=u+j*w
        if j==count or not j:
            quad(s,"onyx",x,2.393,y-.088,.125,4.723,.415)
        quad(s,"brushed",x,2.439,y+.091,.172,4.795,.217)
        for k in range(3):
            quad(s,"rolled" if k%2 else "stainless",x+(k-1)*.066,2.431,y+.214,.041,4.783,.046)
        rod(s,"chrome",(x-.133,-y-.113,4.885),(x+.133,-y-.113,4.885),.124,14)
    quad(s,"grey",.5*(u+v),4.81,y-.611,v-u,.043,1.177)

def transverse_gate(s,x,y,front):
    # Recessed flanks carry the returns at West 33rd; at the northern pair
    # the similar canopy sits above the broader bank of revolving doors.
    depth=.541 if front else 1.479
    v=y-depth
    quad(s,"shadow-shop",x,2.038,v-.493,9.783,4.054,.089)
    quad(s,"basalt",x,.029,y-.366,9.818,.033,2.671)
    for t in (-1,1):
        u=x+t*4.178
        quad(s,"onyx",u,2.412,y-.513,1.375,4.767,2.644)
        for j in range(5):
            quad(s,"black-band",u+(j-2)*.218,2.428,y+.814,.218,4.806,.108)
        carousel(s,x+t*1.929,-v,.984,2.696,.668+t*.373)
        leaf_door(s,x+t*.429,.086-v,.839,2.643,"shop-glass")
        quad(s,"brushed",x+t*3.23,1.356,v+.311,.514,2.641,.131)
        quad(s,"stainless",x+t*3.051,1.351,v+.313,.031,2.676,.224)
        if not front:
            m=len(s["v"])
            for d in (-1,1):leaf_door(s,d*.463,.012,.914,2.593)
            spin_at(s,m,-t*pi/2,x+t*3.473,.19-y)
    quad(s,"warm-glass",x,3.307,v-.019,7.224,1.279,.078)
    for j in range(15):quad(s,"nickel",x+(j-7)*.461,3.312,v+.037,.045,1.334,.087)
    quad(s,"brushed",x,2.689,v,7.153,.087,.669)
    quad(s,"joint",x,3.977,y+.024,7.854,.306,4.276,.056)
    for j in range(18):
        quad(s,"stainless",x+(j-8.5)*.391,3.816,y+.023,.037,.022,4.151)
    drum(s,"nickel",.513,3.711,3.911,36,(x,-y-.85,0))
    drum(s,"lamp",.442,3.673,3.756,36,(x,-y-.85,0))
    cornice(s,x,y+2.142,7.597)
    for t in (-1,1):
        quad(s,"onyx",x+t*3.756,4.341,y+1.409,.107,.883,1.668)
        for j in range(6):
            quad(s,"silver",x+t*3.817,4.348+(j-2.5)*.152,y+1.454,.037,.024,1.662)
        for j in range(3):
            rod(s,"galv",(x+t*(2.859+.094*j),-y-.273,5.461),(x+t*2.865,-y-1.966,4.802),.014,7)

def curb_block(s,x,y,z,a):
    rows=[]
    for h,w,d in ((.0,.663,.691),(.147,.657,.686),(.889,.519,.55),(.937,.477,.515)):
        rows.append([(u,v,h) for u,v in chamfered(w/2,d/2,.033)])
    m=len(s["v"])
    loft(s,"basalt",rows,smooth=False,caps=True)
    prism(s,"paving1",chamfered(.239,.257,.015),.931,.95)
    spin_at(s,m,a,x,y,z)

def streetlamp(s):
    # Twin luminaires on a fluted cast-metal standard.
    turn(s,"iron-viewer",[(.275,.0),(.27,.061),(.24,.068),(.182,.138),(.164,.71),
                (.152,.762),(.137,.79),(.12,.81),(.092,1.273),(.071,5.113),
                (.082,5.136),(.083,5.484),(.048,5.678)],32)
    for z,r in ((.121,.187),(.743,.161),(.774,.15),(1.333,.102),(4.127,.088),
                (4.221,.089),(5.198,.111),(5.553,.079)):
        ring(s,"rod",r,z,.017,20,8)
    for j in range(12):
        a=j*tau/12
        rod(s,"joint",radial(a,.092,1.33),radial(a,.072,4.125),.011,6)
    for t in (-1,1):
        pts=[(.045*t,0,4.299),(.23*t,0,4.902),(.429*t,0,5.315),
             (.704*t,0,5.524),(.968*t,0,5.451),(1.007*t,0,5.194)]
        tube(s,"iron-viewer",curve(pts,5),.045,10)
        rod(s,"iron-viewer",(.022*t,0,5.508),(.881*t,0,5.493),.027,9)
        u=t*1.007
        turn(s,"iron-viewer",[(.244,4.837),(.259,4.892),(.218,4.926),(.188,5.038),
                 (.11,5.121),(.091,5.196),(.025,5.241)],24,(u,0,0))
        oval(s,"radome",(u,0,4.788),(.197,.197,.198),22,10)
        for j in range(7):
            a=j*tau/7
            tube(s,"rod",[(u+.207*sin(a),.207*cos(a),4.862),(u+.181*sin(a),.181*cos(a),4.694),
                    (u+.09*sin(a),.09*cos(a),4.61),(u,0,4.567)],.011,6)
        for h,r in ((4.886,.247),(4.84,.236),(4.651,.155)):
            ring(s,"joint",r,h,.016,20,7,(u,0,0))
    drum(s,"rod",.031,5.44,5.727,14)
    oval(s,"iron-viewer",(0,0,5.811),(.103,.103,.137),14,7)

def fissure(s,u,v,w,h,y,seed,vert=False):
    r=[seed*31+126]
    steps=19
    for t in range(4):
        a=sample(r,0,tau)
        x0=sample(r,.028,.836)
        z0=sample(r,.041,.867)
        center=[]
        for j in range(steps+1):
            f=j/steps
            x=x0+.671*f*cos(a)+.017*sin(a*27+f*33)+sample(r,-.029,.029)
            z=z0+.771*f*sin(a)+.024*cos(f*19+a)+sample(r,-.011,.011)
            if x<0 or z<0 or x>1 or z>1:break
            center.append((u+x*w,v+z*h))
        k=("pyrite","red-marble","vein","frieze","vein")[(t+seed)%5]
        for i,((x1,z1),(x2,z2)) in enumerate(zip(center,center[1:])):
            n=sample(r,.002,.018)*(.32+.658*sin(pi*i/steps))
            if vert:face_line(s,k,x1,z1,x2,z2,y,n,.0019)
            else:beam(s,k,(x1,z1,y),(x2,z2,y),n,.001)

def medallion(s,x,y,z,d,clock):
    m=len(s["v"])
    for k,q,h in (("spider",1,.031),("nickel",.968,.046),("riser-bronze",.87,.071),
                  ("alloy-relief",.82,.091),("glint",.774,.095),("silver",.62,.104)):
        drum(s,k,q*d,0,h,52)
    for r in (.837,.742,.496):
        ring(s,"brasswire",r*d,.104,.012,48,7)
    for i in range(60):
        a=i*tau/60
        t=1.151 if i%5 else 1.437
        p=[polar(.903*d,a-.056),polar(.909*d,a+.056),polar(t*d,a)]
        panel(s,"silver" if i%2 else "lobby-metal",p,.004,.046)
        if clock:
            box(s,"iron-viewer",radial(a,d*.581,.113),(.008,.043 if i%5==0 else .017,.009),a)
            if i%5==0:
                for j in range(i//5%3+1):
                    box(s,"spider",radial(a,d*.418,.117,(j-(i//5%3)*.5)*.012),(.006,.038,.012),a)
    if clock:
        for r,a in ((.619,2.366),(.376,4.663)):
            rod(s,"iron-viewer",(0,0,.134),radial(a,d*r,.138),.007,8)
            box(s,"wire",radial(a,.334*d*r,.136),(.021,.536*r*d,.012),a)
        drum(s,"gilt",.021,.127,.155,18)
    else:
        for j in range(13):
            x0=d*(j-6)*.069
            beam(s,"brass",(x0,0,.111),(x0*.67,d*.39,.111),.012,.014)
    stand(s,m)
    spin_at(s,m,0,x,-y,z)

def rotunda_floor(s):
    h=.056
    for j in range(24):
        w=(WALL-.97)/24
        y=j*w+.968
        for t in (-1,1):
            # Mirror the marble veins across the middle brass strip.
            for k in range(2):
                z=y+k*w/2
                p=[(t*.004,z),(t*1.104,z+.238),(t*1.104,z+w/2+.231),(t*.004,z+w/2-.007)]
                panel(s,("lumachelle","breccia","sienna","pearl-grey")[(k+3*j)%4],p,.032,h)
                beam(s,"stainless",(t*.004,z,h),(t*1.104,z+.238,h),.006,.005)
            rect(s,"veined-black",1.109*t if t>0 else -1.473,y,.035,
                 1.473 if t>0 else -1.109,y+w-.003,h)
            for k in range(3):
                x1,x2=sorted((t*(1.475+.845*k),t*(2.314+.845*k)))
                rect(s,("levanto","breccia","sienna","breche")[(j+k)%4],x1,y,.034,x2,y+w-.005,h)
                if k==0 or j%3==2:fissure(s,x1,y,x2-x1,w,h+.0006,j+11*k)
            for a in (1.107,1.474,3.878):
                box(s,"brasswire",(t*a,y+w*.5,h),(.006,w,.003))
    box(s,"stainless",(0,(WALL+.96)/2,h),(.007,WALL-.977,.005))

def wall_bay(s,x,d,w,index):
    # All details face into the alley. The actual marble veining is unique;
    # these book-matched panels use a deterministic network of fine seams.
    quad(s,"veined-black",x,.312,d,w,.611,.141)
    for i in range(7):
        z=4.77+i*(HALL-4.77)/7
        h=(HALL-4.77)/7
        for k in (-1,1):
            a=x+k*w*.25
            key=("sienna","lumachelle","sienna","breche","marble")[(i*6+index*31)%5]
            quad(s,key,a,z+h*.5,d,w*.5-.006,h-.004,.149)
            if i%2==0:fissure(s,a-w*.249,z,w*.497,h,d+.075,index*137+i*31+881,True)
    for v in (4.114,4.175,4.234,4.277):
        quad(s,"bell",x,v,d+.093,w,.027,.083)
    for j in range(24):
        u=x+(j+.5)*w/24-w/2
        quad(s,"brass-trim",u,4.011,d+.094,.019,.26,.032)
    quad(s,"breccia",x,3.949,d,w,1.639,.141)
    if index in (2,4):
        quad(s,"warm-glass",x,1.846,d,w-.12,2.538,.112)
        for a in range(5):
            quad(s,"nickel",x,.704+.084*a,d+.099,w-.082,.034,.131)
        for a in range(3):
            u=x+(a-1)*w*.297
            quad(s,"shadow-shop",u,2.112,d+.057,w*.287,1.931,.023)
            q=[(u,1.251),(u+w*.128,2.091),(u,2.973),(u-w*.128,2.091),(u,1.251)]
            vpath(s,"deco",q,d+.087,.014)
            quad(s,"bars",u,2.097,d+.074,.052,1.756,.015)
            quad(s,"gilt-dark",u,2.094,d+.076,w*.261,.037,.022)
    else:
        for j in range(3):
            v=.599+j*.85
            quad(s,"levanto" if index%3==0 else "breche",x,v+.424,d,w-.021,.849,.133)
            fissure(s,x-w*.5,v,w,.846,d+.068,123+index*34+j,True)
    for t in (-1,1):
        quad(s,"veined-black",x+t*(w/2-.071),1.815,d+.036,.162,3.51,.154)
        for j in range(3):
            quad(s,"bell",x+t*(w/2+.058*j-.148),1.865,d+.082,.049,3.492,.135-j*.036,.019)

def cartouche(s):
    # Dimensions below use a rectified, 300 x 650 working grid. The
    # translation into lobby metres is made before this mesh is finished.
    def pt(x,v):
        return (x-320,725-v)
    def rectf(k,x0,y0,x1,y1,d,dep):
        quad(s,k,(x0+x1)*.5-320,725-(y0+y1)*.5,d,(x1-x0),(y1-y0),dep)
    def linef(k,points,depth,t,dep):
        for a,b in zip(points,points[1:]):
            x,z=pt(a[0],a[1])
            u,v=pt(b[0],b[1])
            face_line(s,k,x,z,u,v,depth,t,dep)
    def panel2(k,pts,a,b):
        facade(s,k,[pt(x,z) for x,z in pts],a,b)
    rectf("map",170,75,470,725,-3.5,7.)
    for i in range(10):
        for j in range(9):
            x=170+i*30
            y=75+j*72.21
            key=("alabaster","marble","cockle","alabaster")[(i+j*3)%4] if j<4 else (
                 "plate","map","cockle","map","map")[(i*2+j)%5]
            rectf(key,x+.099,y+.077,x+29.974,y+72.18,-.363,.991)
    for j in range(49):
        a=pi*(j+.386)/48.772
        x=cos(a)
        y=sin(a)
        r=min(148/max(.001,abs(x)),258+21*sin(2.18*j))
        for u,w,k in ((-2.017,.627,"alloy-relief"),(.631,1.599,"nickel"),(2.443,.468,"veined-black")):
            p=[(320+d*x+u*y,93+d*y-u*x) for d in (6,r)]
            linef(k,p,.894,w,.96)
        if j%3==0:
            for i in range(7):
                d=r*(i+.811)/7
                p=[(320+(d+f)*x+4*y,93+(d+f)*y-4*x) for f in (0,7.95)]
                linef("riser-bronze",p,1.088,2.349,1.429)
    for t in (-1,1):
        for j in range(5):
            a=14+j*6
            linef("alloy-relief",[(320+t*a,103),(320+t*(117+j*5),272-j*12),
                                   (320+t*(119+j*5),261-j*12)],1.323,1.77,1.061)
        for j in range(5):
            a=pi*.223+.071*j
            u=138*cos(a)+63
            v=138*sin(a)+42
            linef("gilt",[(320+t*u*.48,93+v),(320+t*min(u,136),93+v*1.823)],1.22,1.384,1.274)
    # The setback cascade, transom and the mast without the later antenna.
    outline=[(249,437),(249,416),(269,416),(269,356),(281,356),(281,339),
             (288,339),(288,166),(295,166),(295,154),(299,154),(299,144),
             (305,144),(305,136),(311,136),(317,96),(320,91)]
    shape=outline+[(640-x,y) for x,y in outline[-2::-1]]
    panel2("alloy-relief",shape,1.434,4.577)
    for j in range(-16,17):
        x=320+2.982*j
        n=abs(j)
        h=143 if n<=3 else 155 if n<=7 else 168 if n<=10 else 342 if n<=12 else 357
        if n%4!=0:
            rectf("veined-black",x-1.211,h,x+1.211,416,4.927,1.237)
            rectf("brushed",x-.189,h,x+.213,416,5.612,.841)
        else:
            rectf("stainless",x-1.156,h,x+1.174,416,5.528,1.899)
    for i in range(42):
        u=251+i*3.352
        rectf("inset",u,420,u+2.319,433,4.772,1.213)
    for v,w in ((165,55),(144,42),(338,62),(417,145),(434,143)):
        rectf("nickel",320-w/2,v,320+w/2,v+2.795,5.807,1.662)
    for j in (112,119,125,131,137):
        rectf("bell",315,j,325,j+.767,5.066,1.682)
    rectf("silver",170,439,470,443,1.803,2.871)
    rectf("inset",170,444,470,446,1.831,2.827)
    # Simplified Northeast coast and radiating city links.
    segments=[[(175,427),(185,420),(193,421),(205,418),(228,418),(241,417)],
              [(174,478),(271,484),(346,489),(353,497),(366,497),(379,507),(381,543),(384,560)],
              [(391,479),(389,491),(395,502),(397,537),(392,552),(413,547),
               (423,541),(446,534),(457,527),(468,525)],
              [(385,567),(394,566),(400,563),(422,563),(437,556),(452,550),(464,543),(442,556),(409,563)],
              [(383,565),(366,555),(361,543),(357,538),(349,547),(358,561),(352,571),
               (348,595),(337,608),(321,625),(326,649),(309,676),(303,702)],
              [(378,575),(378,607),(364,624),(369,639),(354,649),(338,646),(336,639)],
              [(235,523),(237,482)],[(392,510),(423,502),(462,495)]]
    for pts in segments:
        linef("silver",pts,.767,1.13,.76)
        linef("bell",[(x,y+1.136) for x,y in pts],.79,.607,.71)
    for u,v in ((246,565),(384,561)):
        for j in range(18):
            a=j*pi/9+.077
            r=min((466-u)/(cos(a)+.00005) if cos(a)>0 else (174-u)/cos(a),
                  (713-v)/(sin(a)+.00005) if sin(a)>0 else (452-v)/sin(a))
            linef("riser-bronze",[(u,v),(u+r*cos(a),v+r*sin(a))],.899,.458,.608)
    # Commemorative plaque and compass.
    rectf("bell",195,568,292,651,1.241,2.079)
    rectf("breche",201,573,286,643,2.651,1.063)
    for i in range(11):
        w=36+34*abs(sin(i*3.411))
        rectf("silver",242-w*.5,597+3.731*i,242+w*.5,598+3.731*i,3.679,1.136)
    for t in (-1,1):
        j=243+t*44
        for k in range(16):
            rectf("lobby-metal",j-2.441,573+4*k,j+2.441,576+4*k,2.145,3.301)
        linef("silver",[(424,379),(425+t*6,392),(425,411),(425+t*3,469),(425,504)],
              2.737,3.439,2.018)
        linef("nickel",[(j,644),(j+t*3,651)],1.937,2.132,1.989)
    for j in (427,431,435):
        linef("nickel",[(j,384),(j+3,400)],2.813,1.191,1.667)
    rectf("nickel",193,647,295,652,2.779,3.009)
    rectf("silver",194,565,292,569,2.367,2.897)

def cut_gems(s,x,v,n,r,depth):
    points=[(x+(r if j%2==0 else r*.372)*cos(j*pi/n),
             v+(r if j%2==0 else r*.372)*sin(j*pi/n)) for j in range(n*2)]
    for j,(a,b) in enumerate(zip(points,points[1:]+points[:1])):
        solid(s,"gilt" if j%2 else "pale-gold",[(a[0],a[1],depth),(b[0],b[1],depth),
              (x,v,depth-.041)][::-1])

def zodiac(s,x,y,z,R,n,t):
    start=len(s["v"])
    def foil(k,ri,ro,bias):
        annulus(s,k,ri*R,ro*R,z-bias,z+.008,56)
    foil("luster",.014,.894,.004)
    foil("sky-gold",.06,.544,.0091)
    foil("vault",.788,.835,.009)
    foil("bars",.609,.632,.009)
    foil("gilt-dark",.858,.916,.008)
    if t==0:
        # Double borders, diagonal hatch and four pinheads.
        for i in range(-5,6):
            u=i*.083*R
            v=sqrt((R*.491)**2-u*u)
            a=tau*.108
            beam(s,"bars",(*local((u,-v),a),z-.009),(*local((u,v),a),z-.009),R*.018,.011)
    if t==1:
        foil("vault",.402,.441,.0136)
        foil("empire-gold",.241,.262,.015)
    if t==2:
        foil("bars",.211,.322,.0141)
        for i in range(5):
            a=tau*i/5
            drum(s,"bars",R*.054,z-.018,z-.003,18,(*polar(.442*R,a),0))
    for j in range(n):
        a=j*tau/n
        if t==1 or n==6:
            r=1.143 if j%3 else 1.478
            w=R*(.043 if j%3 else .059)
            beam(s,"gilt-dark",(*polar(.956*R,a),z-.006),(*polar(r*R,a),z-.006),w,.015)
        elif t==0:
            tip=1.21 if j%2 else 1.349
            prism(s,"bars",[polar(.893*R,a-.119),polar(R*tip,a),polar(.893*R,a+.119)],z-.012,z+.003)
        else:
            drum(s,"vault",.045*R,z-.01,z+.001,9,(*polar(1.168*R,a),0))
    spin_at(s,start,.131*t,x,y)

def pendant(s,x,y,h):
    m=len(s["v"])
    drum(s,"gilt-dark",.191,.221,.329,32)
    ring(s,"luster",.224,.267,.025,36)
    # Three concentric, stepped, ten-pointed lanterns.
    for j in range(3):
        r=.482-.098*j
        z=.262-.158*j
        rings=[]
        for d,q in ((-.184,r-.059),(.012,r)):
            points=[(*polar(q*(.72 if i%2 else 1),tau*i/20),z+d) for i in range(20)]
            tube(s,"gilt",points+points[:1],.012,7)
            rings.append(points)
        loft(s,"lamp",rings,smooth=False)
        for i,(a,b) in enumerate(zip(*rings)):
            rod(s,"mural-bronze",a,b,.009,7)
            if not i%2:
                t=tau*i/20
                u=radial(t+pi/2,r-.016,z-.047)
                w=radial(t+pi/2,r-.003,z-.043)
                rod(s,"gilt",u,w,.019,12)
    cut_gems(s,0,0,10,.26,-.213)
    spin_at(s,m,pi/10,x,y,h)

def indoor_flag(s,x,y,t):
    m=len(s["v"])
    turn(s,"gilt",[(0,.056),(.123,.056),(.158,.078),(.165,.109),(.148,.148),(.131,.171),
                   (.111,.178),(.084,.178),(.047,.191),(.041,.224),(.021,.237)],36)
    for z,r in ((.109,.163),(.144,.157),(.19,.079),(.223,.041),(2.848,.021)):
        ring(s,"glint",r,z,.009,31)
    drum(s,"gilt-dark",.017,.227,2.916,16)
    turn(s,"glint",[(.013,2.886),(.036,2.921),(.025,2.963),(.043,3.023),(.006,3.118),(0,3.134)],24)
    oval(s,"luster",(0,0,3.14),(.014,.014,.018),11,5)
    def drape(u,v):
        d=u*(.201+.029*cos(2.51*v))+.043*sin(18*u+4*v)
        f=sin(u*17+v*3.6)
        return (d*(1-.555*v),.131*f*sqrt(u)+.021+.088*u+.061*v,
                2.919-.96*v-1.21*u+.091*sin(3.003*u+v)*u)
    for j in range(13):
        for i in range(27):
            k=("usa-blue" if j<7 and i<11 else "usa-white" if j%2 else "usa-red") if t<0 else "usa-blue"
            pts=[drape((i+a)/27,(j+b)/13) for a,b in ((0,0),(0,1),(1,1),(1,0))]
            checker(s,k,pts)
            checker(s,k,[(u,v+.0012,h) for u,v,h in pts[::-1]])
    for j in (0,1):
        tube(s,"sky-gold",[drape(i/27,j) for i in range(28)],.007,6)
    tube(s,"gilt",[drape(1,j/22) for j in range(23)],.012,7)
    if t<0:
        for j in range(9):
            for i in range(6-j%2):
                pos=drape((i+.46*(j%2+1))*.068,.036+.056*j)
                oval(s,"usa-white",pos,(.009,.009,.011),7,4)
    else:
        for i in range(4):
            u=.353+.048*i
            tube(s,"gilt",[drape(u,.203+.037*j) for j in range(15)],.005,6)
    spin_at(s,m,-.29 if t<0 else pi-.427,x,y)

def arrangement(s,x,y,z):
    m=len(s["v"])
    turn(s,"chrome",[(0,.002),(.115,.002),(.12,.019),(.143,.371),(.155,.379),
                     (.141,.387),(.135,.375),(.111,.043),(0,.041)],36)
    drum(s,"leather",.135,.347,.351,36)
    for j in range(32):
        a=tau*j/32
        rod(s,"steel",radial(a,.119,.022),radial(a,.144,.371),.0035,6)
    for i in range(11):
        u=tau*i/11
        a=radial(u,.033,.348)
        b=radial(u,.309+.11*cos(i*7),.553+.167*sin(i*7))
        rows=[]
        for k in range(11):
            q=k*.1
            c=tuple((1-q)*a[j]+q*b[j] for j in (0,1,2))
            h=.115*sin(q*pi*.94)
            r=.041*sqrt(sin(q*pi*.977))
            rows.append([(c[0]+t*r*cos(u),c[1]+t*r*sin(u),c[2]+h+l) for t,l in
                         ((-1,0),(0,.019),(1,0),(0,.014))])
        loft(s,"lawn",rows)
    for j in range(4):
        a=j*pi*.594
        pts=[radial(a,.042,.342),radial(a,.097,.577),radial(a,.212,.894+.05*sin(a)),
             radial(a,.367,.979+.06*cos(a)),radial(a+.177,.415,.862)]
        path=curve(pts,7)
        tube(s,"patina",path,.005,6)
        for i in range(14,29,3):
            u,v,h=path[i]
            for k in range(5):
                b=tau*k/5+i*.647
                oval(s,"orchid",(u+.034*cos(b),v-.015,h+.034*sin(b)),(.034,.009,.029),17,9,.166)
            oval(s,"yellow",(u,v-.027,h),(.016,.016,.019),14,8)
    spin_at(s,m,0,x,y,z)

def souvenir(s,x,y,h):
    m=len(s["v"])
    s0=.003053
    for j,(a,b,z,v) in enumerate(((64,29,0,H6),(47,23,H6,H21),(36,22,H21,H25),
                                 (31,21,H25,H30),(28,20,H30,H72),(26,17,H72,H81),
                                 (21,13,H81,PROMENADE),(14,9,PROMENADE,PLENUM))):
        box(s,"brushed",(0,0,(v+z)/2),(a*2,b*2,v-z))
        for t in (-1,1):
            for i in range(-int(a/4)+1,int(a/4)):
                quad(s,"fold",4*i,(v+z)/2,b*t,2.866,v-z-1.829,.91)
                quad(s,"silver",4*i+1.784,(v+z)/2,(b+.13)*t,.74,v-z+.2,1.01)
        small_fillet(s,"stainless",0,0,v-.85,2*a+1.653,2*b+1.653,1.001,.271)
    turn(s,"cloud",[(0,PLENUM),(11,PLENUM),(6,356),(6,373),(4,380),(0,381)],24)
    drum(s,"chrome",1.1,379,443,10)
    s["v"][m:]=[(u*s0*2.45,v*s0*2.45,h+w*s0*1.417) for u,v,w in s["v"][m:]]
    spin_at(s,m,.188,x,y)

def marquetry(typ,base,n,seed):
    # Retain the packed relief and UV projection of masonry_surface. Vary
    # the albedo independently with seamless bands, erosion and inclusions.
    colour=next(k.image for k in materials[base].node_tree.nodes
                if k.type=="TEX_IMAGE" and k.image.colorspace_settings.name!="Non-Color")
    stream=[seed]
    def strata(a,b):
        mat=[[sample(stream,-1,1) for i in range(a)] for j in range(b)]
        x0=[int(x*a/n) for x in range(n)]
        l=[(x+1)%a for x in x0]
        t=[(i*a/n-x)**2*(3-2*(i*a/n-x)) for i,x in enumerate(x0)]
        q=[]
        for y in range(n):
            v=y*b/n
            j=int(v)
            w=(v-j)**2*(3-2*(v-j))
            r=[p+w*(h-p) for p,h in zip(mat[j],mat[(j+1)%b])]
            q.extend(r[i]+z*(r[k]-r[i]) for i,k,z in zip(x0,l,t))
        return q
    d=[]
    if typ=="breccia":
        a=strata(4,5)
        b=strata(9,7)
        c=strata(28,22)
        g=strata(77,54)
        f=strata(211,189)
        for i in range(n*n):
            y=(i//n)/n
            x=(i%n)/n
            v=.87*a[i]+.428*b[i]+.179*c[i]+.091*g[i]+.053*f[i]
            u=abs(sin(tau*(v*.55+x-2*y)))
            z=abs(sin(tau*(x+y+.738*v+.142*a[i])))
            pale=exp(-78*u*u)+.859*exp(-258*z*z)
            h=v+.389*b[i]+.126*f[i]
            vein=exp(-346*h*h)
            tint=.637+.262*v+.095*f[i]+.116*g[i]+.091*sin(53*v)
            tint+=.269*pale-.263*vein
            d.extend((min(1.,max(.132,tint)),min(1.,max(.141,tint-.011+vein*.179)),
                      min(1.,max(.093,tint-.045+vein*.217)),1.))
    else:
        a=strata(104,3)
        b=strata(53,2)
        c=strata(169,237)
        f=strata(9,8)
        for i in range(n*n):
            deposit=max(0,a[i]*.7+.518*b[i]+.411*f[i])
            v=min(1.,.904-.255*deposit+.089*c[i]+.069*f[i])
            d.extend((v,v-.013,v-.027,1.))
    colour.pixels.foreach_set(d)
    colour.update()
    colour.pack()

# Assembly: profile
def profile(root):
    for i in range(5):
        a,b=SH[i],SH[i+1]
        p=plan(i)
        core=skin()
        prism(core,"backer",p,a-.851,b-.523)
        prism(core,"roof-tile",p,b-.523,b-.463)
        finish(core,"setback-"+str(i+1),root)
        cap=skin()
        roof_line(cap,i,b)
        opposite(cap,"coping-"+str(i+1),root)

# Assembly: sashes_6
def sashes_6(root):
    ribbon_level(root,6,1,0)

# Assembly: sashes_7
def sashes_7(root):
    ribbon_level(root,7,5,1)

# Assembly: sashes_12
def sashes_12(root):
    ribbon_level(root,12,5,2)

# Assembly: sashes_17
def sashes_17(root):
    ribbon_level(root,17,3,0)

# Assembly: sashes_20
def sashes_20(root):
    ribbon_level(root,20,1,1)

# Assembly: sashes_21
def sashes_21(root):
    ribbon_level(root,21,1,2)

# Assembly: sashes_22
def sashes_22(root):
    ribbon_level(root,22,2,0)

# Assembly: sashes_24
def sashes_24(root):
    ribbon_level(root,24,1,1)

# Assembly: sashes_25
def sashes_25(root):
    ribbon_level(root,25,1,2)

# Assembly: sashes_26
def sashes_26(root):
    ribbon_level(root,26,3,0)

# Assembly: sashes_29
def sashes_29(root):
    ribbon_level(root,29,1,1)

# Assembly: sashes_30
def sashes_30(root):
    ribbon_level(root,30,1,2)

# Assembly: sashes_31
def sashes_31(root):
    ribbon_level(root,31,6,0)

# Assembly: sashes_37
def sashes_37(root):
    ribbon_level(root,37,8,1)

# Assembly: sashes_45
def sashes_45(root):
    ribbon_level(root,45,7,2)

# Assembly: sashes_52
def sashes_52(root):
    ribbon_level(root,52,5,0)

# Assembly: sashes_57
def sashes_57(root):
    ribbon_level(root,57,7,1)

# Assembly: sashes_64
def sashes_64(root):
    ribbon_level(root,64,7,2)

# Assembly: sashes_71
def sashes_71(root):
    ribbon_level(root,71,1,0)

# Assembly: sashes_72
def sashes_72(root):
    ribbon_level(root,72,1,1)

# Assembly: sashes_73
def sashes_73(root):
    ribbon_level(root,73,7,2)

# Assembly: sashes_80
def sashes_80(root):
    ribbon_level(root,80,1,0)

# Assembly: gardens
def gardens(root):
    # The two 21st-floor roof gardens. Moveable furniture is a study
    # of the marketing plan. No attempt to map today's occupiers.
    z=H21-.116
    parent=node("sky-gardens",root)
    s=skin()
    rect(s,"pointing",XW+.19,-YB+.26,z-.395,XL-.26,YB-.26,z-.051)
    pads(s,["paving2","deck","paving1","paving2","paving1","paving1","deck"],
         XW+.19,XL-.26,-YB+.26,YB-.26,z,13,47)
    railing(s,-YB+.13,YB-.13,XL-.169,z,pi/2,1.237,True)
    for d in (-1,1):
        x=d*(XL+XW)/2
        railing(s,x-(XL-XW)/2+.125,x+(XL-XW)/2-.125,YB-.171,z,(1-d)*pi/2,1.237,True)
        for a,b,l in ((45.214,10.501,17.578),(41.075,14.145,10.34)):
            box(s,"lawn",(a,b*d,z+.014),(3.42,l,.055))
            for t in (-1,1):
                box(s,"patina",(a+t*1.709,b*d,z+.022),(.025,l,.042))
    for y in (-12.935,-6.882,-.809,6.811,13.28):
        slats(s,37.615,y,z,3.226,.987)
        for k in range(4):
            for t in (-1,1):
                chair(s,37.615+t*.801,y+(k-1.5)*.776-.042*t,z,-t*pi/2+.047*k)
    for k in (-1,1):
        for v in (-1.099,11.91):
            cx=41.125
            if v>10:cx=44.636
            off=.611 if v<0 else v
            if v>0:
                box(s,"ash",(cx,k*off,z+.014),(3.85,4.18,.084))
            h=z+(.056 if v>0 else 0)
            if v<0 and k==-1:continue
            for t in (-1,1):
                lounge(s,cx+t*1.344,k*off,h,1,-t*1.42*k if k>0 else -t*1.69)
            lounge(s,cx,k*(off+1.314),h,3,(1-k)*pi/2)
            slats(s,cx,k*off,h,.666,1.288,.385)
    opposite(s,"chelsea-pavers",parent)
    s=skin()
    q=[726272]
    for x,y in ((44.811,.152),(39.39,7.723),(39.39,-7.423),(41.976,17.839),(41.976,-17.839)):
        box(s,"sand",(x,y,z+.332),(1.321,1.321,.666),bevel=.024)
        box(s,"marron",(x,y,z+.664),(1.246,1.246,.039))
        taper(s,"bark",[(x,y,z+.676),(x+.06,y-.021,z+1.186),(x-.014,y-.047,z+1.676)],.068,.033,11)
        for j in range(13):
            a=j*2.407
            end=(x+(.663 if j<8 else .268)*cos(a),y+(.663 if j<8 else .268)*sin(a),z+2.285+sample(q,-.543,.533))
            tube(s,"bark",[(x,y,z+1.428),(x+.384*cos(a),y+.386*sin(a),z+1.797),end],[.027,.017,.008],7)
            for k in range(144):
                b=sample(q,0,tau)
                r=sample(q,.013,.512)
                u=end[0]+r*cos(b)
                v=end[1]+r*sin(b)
                h=end[2]+sample(q,-.243,.36)
                f=sample(q,0,tau)
                shade="foliage"+str(min(4,int(sample(q,.05,4.66))))
                checker(s,shade,[(u-.124*cos(f),v-.124*sin(f),h-.047),(u+.046*sin(f),v-.046*cos(f),h+.054),
                                  (u+.138*cos(f),v+.138*sin(f),h+.08),(u-.043*sin(f),v+.043*cos(f),h-.02)])
    opposite(s,"planter-grove",parent)

# Assembly: executives
def executives(root):
    # Executive floors. The recessed spine of storeys 30-80 continues
    # to the three fountains, now proud of the receding wings.
    z=H81-.817
    a,b=X81,Y81
    p=[(-a,-b),(-XH,-b),(-XH,-YH),(XH,-YH),(XH,-b),
       (a,-b),(a,b),(XH,b),(XH,YH),(-XH,YH),(-XH,b),(-a,b)]
    s=skin()
    panel(s,"backer",p,z,H85-.518)
    panel(s,"roof-tile",p,H85-.519,H85-.382)
    finish(s,"executive-levels",root,datum=81)
    s=skin()
    dh=305.831
    n=upper_wall(s,pairs([-5.88,0,5.88]),-XH,XH,YH,True,dh)
    for t in (-1,1):
        m=t*(XH+a)*.5
        n+=upper_wall(s,sorted(pairs([t*12.464])+pairs([t*19.009],1)),
                      m-(a-XH)/2,m+(a-XH)/2,b,True,dh)
        start=len(s["v"])
        v=-t*(b+YH)*.5
        chequers(s,v-(YH-b)/2,v+(YH-b)/2,-XH,z,H85,17,25)
        spin_at(s,start,-t*pi/2)
        stepped_columns(s,t*(XH-.184),YH,dh+.19,H85-.007)
        stepped_columns(s,t*(a-.634),b,dh-1.172,H85-.377)
    for t in (-1,1):
        stepped_columns(s,t*2.926,YH,dh-.42,H85-.071)
    m=len(s["v"])
    n+=upper_wall(s,pairs([-11.36],1)+pairs([-5.82,0,5.82])+pairs([11.36],1),
                  -b,b,a,False,dh)
    for t in (-1,1):
        stepped_columns(s,t*8.908,a,dh-.031,H85-.213)
    spin_at(s,m,pi/2)
    ob=finish(s,"fountains",root,windows=n,datum=81)
    twin=repeat(ob,root,az=pi)
    twin["windows"]=n
    twin["datum"]=81

# Assembly: gallery_base
def gallery_base(root):
    a,b,c=X85,Y85,1.4
    z=H85-.382
    h=PROMENADE
    s=skin()
    panel(s,"backer",chamfered(a,b,c),z,h-.172)
    panel(s,"acid",chamfered(a+.1,b+.1,c+.055),h-.186,h-.109)
    finish(s,"observatory-base",root)
    s=skin()
    n=0
    for index in range(2):
        y,w=(b,a-c) if index==0 else (a,b-c)
        xs=[j*5.31 for j in range(-3,4)] if index==0 else [j*4.468 for j in range(-2,3)]
        m=len(s["v"])
        u=-w
        for j,x in enumerate(xs):
            chequers(s,u,x-.985,y,z,h-.126,8,j)
            chequers(s,x-.985,x+.985,y,z,H85+.207,1,j)
            p=H85+.207
            sash(s,x,y,p,1.923,1.581,j*11+2,False)
            steel_surround(s,x,y,p,1.923,1.581,.194,j*11+3)
            if (j+index)%3==0:
                for k in range(16):
                    quad(s,"window",x,p+.129+.11*k,y+.218,1.481,.084,.038)
            n+=1
            keystone(s,x,y,p+1.916,2.44,h-p-2.014)
            chequers(s,x-.985,x+.985,y,p+1.923,h-.126,6,j+23)
            for t in (-1,1):
                deco_rect(s,"block",x+t*1.159,p+2.632,y+.112,.455,5.899,.277,.053)
            u=x+.985
            if j<len(xs)-1:
                stepped_columns(s,.5*(x+xs[j+1]),y,z,h+.189)
        chequers(s,u,w,y,z,h-.127,8,71)
        for d in (-1,1):
            stepped_columns(s,d*(w-1.035),y,z,h+.043)
        spin_at(s,m,index*pi/2)
        m=len(s["v"])
        diag=c*.70710678
        chequers(s,-diag,diag,0,z,h-.086,8,6)
        for t in (-1,1):stepped_columns(s,t*.794,0,z,h-.124)
        spin_at(s,m,(index+.5)*pi/2,a-c*.5,(2*index-1)*(b-c*.5))
    ob=finish(s,"service-sashes",root,windows=n,datum=85)
    twin=repeat(ob,root,az=pi)
    twin["windows"]=n
    twin["datum"]=85

# Assembly: promenade
def promenade(root):
    a,b,c=XP,YP,1.4
    h=PROMENADE
    deck=node("deck-86",root,(0,0,h))
    s=skin()
    panel(s,"grey-brown",chamfered(a,b,c),-.133,-.037)
    roof_band(s,"water",a+.056,b+.056,c+.04,.341,-.105,.277)
    roof_band(s,"pointing",a+.021,b+.021,c+.012,.314,.282,.739)
    roof_band(s,"block",a+.082,b+.082,c+.055,.423,.156,.168)
    finish(s,"deck-slab",deck)
    s=skin()
    # Running-bond pavers stop at the sloping arris of each clipped corner.
    for j in range(91):
        d=(b-.303)/91
        y=(j+.5)*d
        xx=min(a-.306,a+b-c-.529-y)
        base=0 if y>YA-.076 else XA-.092
        n=round((xx-base)/.293)
        width=(xx-base)/n
        for d0 in (-1,1):
            u=base
            for i in range(n+(j%2)):
                v=min(xx,base+(i+1-.5*(j%2))*width)
                if v-u>.01:
                    k=["tile1","tile2","tile2","tile4","tile3","tile1","tile2"][(i*13+j*3+j*i)%7]
                    box(s,k,(d0*(u+v)/2,y,-.024),(v-u-.005,d-.005,.048))
                u=v
    opposite(s,"brick-promenade",deck)
    s=skin()
    cage=skin()
    plate=skin()
    for index in range(2):
        y,t,n=(b,a-c,35) if not index else (a,b-c,20)
        for quadwall in (0,1):
            az=index*pi/2+quadwall*pi/4
            span=n if not quadwall else 3
            w=t*2 if not quadwall else c*sqrt(2)
            x0,y0=local((0,-y),az) if not quadwall else (a-c/2,(2*index-1)*(b-c/2))
            m=len(s["v"])
            pitch=w/span
            for j in range(span):
                x=(j+.5)*pitch-w/2
                h2=1.112 if not quadwall and j%5==2 else 1.003
                deco_rect(s,DRESSED[(j+index)%8],x,(h2+.319)/2,-.109,pitch-.008,h2-.318,.418,.062)
                quad(s,"acid",x,h2-.044,-.118,pitch-.006,.094,.444,.008)
                if h2>1.1:
                    for t1 in range(6):
                        m1=(t1-2.5)*pitch/6
                        rod(s,"acid",(x+m1,.01,1.089),(x+m1,.321,1.089),.074,9)
            spin_at(s,m,az,x0,y0)
            m=len(cage["v"])
            cage_panels(cage,w,-.131,.844,span,quadwall)
            spin_at(cage,m,az,x0,y0)
            if not quadwall and index:
                m=len(plate["v"])
                quad(plate,"darkplate",0,.688,-.346,.627,.282,.041,.012)
                for j in range(6):
                    quad(plate,"mural-bronze",0,.753-.023*j,-.371,.48-(j%3)*.064,.008,.011)
                for x in (-.291,.291):
                    for h1 in (.591,.787):
                        quad(plate,"brass",x,h1,-.368,.016,.016,.013)
                end=w/2-.574
                spin_at(plate,m,az,x0+end*cos(az),y0+end*sin(az))
    opposite(s,"limestone-parapet",deck)
    opposite(cage,"inward-cage",deck)
    opposite(plate,"corner-plate",deck)
    # Low rail between the open walk and the two end bays.
    rail=skin()
    for x in (-1.121,-.071,.071,1.121):
        drum(rail,"silver",.046,.0,.02,16,(x,0,0))
        drum(rail,"brushed",.013,.0,1.1,13,(x,0,0))
    for z,r in ((1.095,.034),(1.016,.016)):
        rod(rail,"stainless",(-1.138,0,z),(1.138,0,z),r,18)
    for j in range(7):
        rod(rail,"silver",(-1.131,0,.153+j*.122),(1.131,0,.153+j*.122),.003,6)
    ob=finish(rail,"corner-rail",deck,(16.118,8.509,0),-.757)
    repeat(ob,deck,(-16.118,-8.509,0),pi-.757)
    glass=skin()
    viewer(glass)
    first=None
    for i in range(4):
        ys=(YP if i%2==0 else XP)-.883
        seq=(-17.396,-9.578,0,9.578,17.396) if i%2==0 else (-9.507,-3.519,3.519,9.507)
        for j,x in enumerate(seq):
            u,v=local((x,-ys),i*pi/2)
            az=i*pi/2+pi+(.031*((i+3*j)%7-3))
            if first is None:first=finish(glass,"tower-viewer",deck,(u,v,0),az)
            else:repeat(first,deck,(u,v,0),az)

# Assembly: cabin
def cabin(root):
    p=node("waiting-room",root,(0,0,PROMENADE))
    s=skin()
    rect(s,"wire",-XA,-YA,0,XA,YA,3.951)
    box(s,"mat",(0,0,2.928),(33.678,12.942,5.838))
    finish(s,"waiting-hall",p)
    s=skin()
    heat=skin()
    flag=skin()
    terrace_heater(heat)
    first=None
    for i in range(2):
        w,y,n=(XA,YA,21) if not i else (YA,XA,15)
        # End pavilions carry broadcasting apparatus above the glass.
        m=len(s["v"])
        if not i:lower_gallery(s,w,y,n)
        else:
            for t in (-1,1):
                q=len(s["v"])
                lower_gallery(s,1.573,y,3)
                spin_at(s,q,0,t*8.021,0)
                q=len(s["v"])
                lower_gallery(s,1.528,0,2)
                spin_at(s,q,t*pi/2,6.47*t,-15.309)
            lower_gallery(s,6.475,16.839,11)
            tier_panel(s,6.47,16.861,3.866,1.846)
            for t in (-1,1):
                j=len(s["v"])
                tier_panel(s,1.527,0,3.937,1.791)
                spin_at(s,j,t*pi/2,t*6.475,-15.312)
            railing(s,-6.282,6.282,16.618,5.847,0,1.107)
            for t in (-1,1):
                a1,a2=sorted((-t*12.059,-t*16.575))
                railing(s,a1,a2,6.281,5.847,t*pi/2,1.107)
        spin_at(s,m,i*pi/2)
        for side in (0,pi):
            for j in range(n):
                if i and j>=2 and j<n-2:continue
                a=i*pi/2+side
                x=(2*j+1-n)*w/n
                u,v=local((x,-y-.103),a)
                if first is None:first=finish(heat,"electric-heater",p,(u,v,.366),a)
                else:repeat(first,p,(u,v,.366),a)
    opposite(s,"observation-lounge",p)
    sign=skin()
    for d in (0,1):
        m=len(sign["v"])
        for t in (-1,1):
            quad(sign,"rolled",t*.21,3.049,0,.023,.269,.078)
        quad(sign,"brushed",0,3.049,0,.467,.289,.062,.009)
        quad(sign,"radome",0,3.049,.045,.454,.259,.033)
        small_letter(sign,"SOUTH" if d else "NORTH",0,.068,3.006,.396,.091,"wire")
        spin_at(sign,m,pi/2+d*pi,3.276 if not d else -3.276,(-1 if not d else 1)*(YA+.349))
        for h in (2.936,3.167):
            rod(sign,"stainless",((1-2*d)*3.283,(2*d-1)*(YA+.06),h),
                ((1-2*d)*3.283,(2*d-1)*(YA+.531),h),.014)
    finish(sign,"cardinal-direction",p)
    for a in (0,pi):
        for t in (-1,1):
            u,v=local((t*4.191,-17.033),a+pi/2)
            banner(flag,u,v,1.31,a+pi/2)
    finish(flag,"banners",p)

# Assembly: plenum
def plenum(root):
    s=skin()
    v=skin()
    # Progressively recess the four grilles. The last one reaches
    # the 1,092-foot level of the historic mast.
    q=(323.908,326.07,328.374,330.673,PLENUM)
    for j,(w,d) in enumerate(((13.82,9.594),(12.761,9.308),(11.423,9.055),(9.60,8.626))):
        z=q[j]
        h=q[j+1]-z
        rect(s,"mast",-w,-d,z,w,d,z+h)
        rect(s,"rubber",-w+.017,-d+.017,z+h-.023,w-.017,d-.017,z+h+.011)
        for i in range(2):
            m=len(v["v"])
            a,b=(w,d) if not i else (d,w)
            tier_panel(v,a,b,z,h)
            spin_at(v,m,i*pi/2)
    finish(s,"plenum",root)
    opposite(v,"mast-grilles",root)

# Assembly: duralumin
def duralumin(root):
    s=skin()
    z=PLENUM
    h=LOOKOUT-z-.44
    drum(s,"spider",RM-.099,z-.106,z+h,72)
    drum(s,"alloy",RM+.129,z+h-.239,z+h+.158,72)
    finish(s,"mooring-mast",root)
    s=skin()
    opal_window(s,0,5.311,z-.039,4.073,h-.087)
    for t in (-1,1):
        deco_rect(s,"rolled",2.049*t,z+h*.5,5.328,.095,h,.181)
        for j in range(2):
            quad(s,"grain",t*(2.126+.081*j),z+h*.5,5.198-.014*j,.083,h,.134)
    roundhouse(s,"glazed-mast",root)
    s=skin()
    shell_blade(s)
    roundhouse(s,"sculptural-wing",root,(.5,1.5,2.5,3.5))

# Assembly: panoramic
def panoramic(root):
    paint("panorama","7a99a9",.307,.134,.308)
    paint("shaft-glass","646f79",.386,.124,.452)
    paint("spot","f8f3da",.052,.253,1,1.25)
    paint("heater","ff633a",.21,.275,1,2.787)
    p=node("panorama-102",root,(0,0,LOOKOUT))
    s=skin()
    drum(s,"stainless",RM+.212,-.651,-.128,120,bevel=.042)
    for h,r,d in ((-.601,RM+.216,.016),(-.556,RM+.216,.021),(-.129,RM+.191,.039)):
        ring(s,"joint",r,h,d,120,6)
    drum(s,"alloy",RM+.068,-.18,-.032,96,bevel=.019)
    drum(s,"gloss",RM,-.039,0,120)
    finish(s,"lookout-floor",p)
    s=skin()
    glass=skin()
    for i in range(24):
        a=(i+.5)*tau/24
        b=a+pi/24
        w=2*RM*sin(pi/24)
        d=RM*cos(pi/24)
        n=len(glass["v"])
        # 24 individual 8 ft lites, sitting on a low stainless shoe.
        quad(glass,"panorama",0,.034+GLASS/2,d,w-.064,GLASS,.022)
        spin_at(glass,n,b)
        n=len(s["v"])
        quad(s,"stainless",0,GLASS/2+.034,RM,.075,GLASS+.127,.125,.007)
        quad(s,"joint",0,GLASS/2+.034,RM+.061,.018,GLASS+.063,.014)
        quad(s,"silver",0,GLASS/2+.034,RM-.088,.085,GLASS+.071,.099,.015)
        for z in (.051,GLASS+.036):
            quad(s,"steel",0,z,RM,.163,.073,.195,.008)
        spin_at(s,n,a)
        n=len(s["v"])
        for z in (.019,GLASS+.074):
            quad(s,"alloy",0,z,d,w,.109,.228,.008)
            quad(s,"gasket",0,z+.053*(1 if z<1 else -1),d,w,.018,.087)
        spin_at(s,n,b)
    finish(s,"panorama-mullions",p)
    finish(glass,"panorama-lites",p,lights=24)
    s=skin()
    for i in range(8):
        k=len(s["v"])
        brace(s)
        spin_at(s,k,(i+.5)*pi/4)
        k=len(s["v"])
        inlay(s)
        s["v"][k:]=[(u*1.027-.132,v+.078,h) for u,v,h in s["v"][k:]]
        spin_at(s,k,i*pi/4)
    for j in range(24):
        a=j*tau/24
        for r in (2.05,3.944,4.851):
            box(s,"jet",radial(a,r,.001),(.007,1.561,.003),a)
        if j%2==0:ring(s,"jet",1.837+j*.144,.003,.002,96,4)
    finish(s,"y-braces-and-inlay",p)
    s=skin()
    drum(s,"cream",RM+.123,2.531,2.68,144,bevel=.026)
    ring(s,"gasket",4.818,2.536,.017,144,8)
    ring(s,"brushed",5.047,2.537,.021,144,8)
    ring(s,"rolled",1.878,2.535,.012,96,6)
    for i in range(16):
        a=i*pi/8
        r=3.661 if i%2==0 else 2.26
        box(s,"wire",radial(a,r,2.521),(.102,.096,.025),a)
        box(s,"spot",radial(a,r,2.507),(.064,.058,.012),a)
    finish(s,"panorama-ceiling",p,display_layer="crown-roof")
    s=skin()
    for i in range(8):
        m=len(s["v"])
        if i in (1,2,3,5,6,7):
            quad(s,"shaft-glass",0,1.272,1.294,1.068,2.522,.019)
        else:
            for t in (-1,1):
                quad(s,"shaft-glass",t*.247,1.217,1.309,.455,2.41,.031)
                quad(s,"wire",t*.019,1.213,1.322,.038,2.426,.068)
            quad(s,"nickel",0,2.426,1.308,1.077,.174,.143)
            for j in range(2):
                quad(s,"chrome",0,.116+j*1.861,1.327,1.102,.085,.057)
        quad(s,"lift",-.532,1.266,1.298,.075,2.532,.119,.011)
        quad(s,"silver",0,.048,1.303,1.084,.089,.139)
        spin_at(s,m,i*pi/4)
    for i in (-1,1):
        box(s,"spider",(i*.889,0,1.263),(.067,.116,2.526))
        for t in (-1,1):
            rod(s,"silver",(i*.791,t*.075,0),(i*.791,t*.075,2.518),.009)
    finish(s,"glazed-lift",p,display_layer="lift-doors")

# Assembly: dome
def dome(root):
    s=skin()
    h=LOOKOUT
    # Short cylindrical storey and the historic upper catwalk under
    # the later broadcast tower. 1,250 feet marks the architectural top.
    drum(s,"spider",RM-.111,h+2.63,CROWN-.592,120)
    for x,y,r in ((2.591,3.296,5.658),(3.343,3.932,5.522),(3.994,4.578,5.418),
                  (4.644,4.961,5.169),(6.189,6.668,4.846),(6.899,7.141,4.953)):
        drum(s,"alloy" if y<5 else "cloud-shadow",r,h+x,h+y,144,bevel=.049)
    for i in range(48):
        a=i*tau/48
        n=len(s["v"])
        quad(s,"alloy" if i%6 else "iron-viewer",0,h+5.539,5.228,.664,1.209,.081)
        for v in (-1,1):
            quad(s,"grain",v*.329,h+5.549,5.299,.055,1.271,.128)
        if i%6==0:quad(s,"spider",0,h+5.668,5.294,.521,.592,.054,.02)
        spin_at(s,n,a)
    drum(s,"cloud",5.349,CROWN-.462,CROWN,128,bevel=.052)
    drum(s,"wire",5.289,CROWN-.579,CROWN-.428,128)
    ring(s,"joint",5.339,CROWN-.332,.024,120,8)
    drum(s,"rubber",5.134,CROWN-.08,CROWN+.025,128)
    for j in range(24):
        a=j*tau/24
        beam(s,"pewter",radial(a,4.755,CROWN-1.557),radial(a,5.251,CROWN-.482),.103,.169)
        box(s,"brushed",radial(a,5.181,CROWN-.576),(.318,.329,.32),a)
        rod(s,"wire",radial(a,5.118,CROWN),radial(a,5.118,CROWN+1.155),.019,8)
    for j in range(3):
        ring(s,"spider",5.114,CROWN+.47+.333*j,.029,128,7)
    finish(s,"crown-drum",root,display_layer="crown-roof")

# Assembly: broadcast
def broadcast(root):
    r=node("antenna",root,display_layer="broadcast")
    s=skin()
    z=LOWDISH
    turn(s,"galv",[(3.474,CROWN+.024),(2.917,CROWN+.236),(2.359,CROWN+.619),
                    (1.953,CROWN+1.248)],48)
    drum(s,"galv",1.685,CROWN+.861,z-.616,36)
    mast_frame(s,4,2.309,2.301,CROWN+.506,z,4,pi/4,.109,.085)
    for i in range(4):
        a=i*pi/2
        b=a+.15
        channels(s,CROWN+1,z-.244,3.111,a,15,1.804,"horizontal")
        for d in (-1,1):
            rod(s,"galv",radial(a,2.262,CROWN+.515,d*.977),radial(a,2.262,z-.056,d*.977),.066)
        for j in range(5):
            h=CROWN+1.439+j*1.839
            for d in (-1,1):
                rod(s,"horizontal",radial(a,2.217,h,d*.971),radial(a,3.114,h),.046)
    climbs(s,CROWN+.061,z+.853,2.368,pi/4,False)
    perch(s,1.841,3.886,z,8,pi/8)
    finish(s,"lower-array",r)
    s=skin()
    drum(s,"spider",.486,z-.127,HIGHDISH,32)
    mast_frame(s,3,1.969,1.871,z-.304,z+9.408,5,.69,.115,.072)
    mast_frame(s,3,1.871,1.393,z+9.408,HIGHDISH,10,.69,.112,.065)
    climbs(s,z+.082,HIGHDISH,1.767,-2.481,True)
    for i in range(3):
        a=.69+(2*i+1)*pi/3
        rod(s,"galv",radial(a,1.349,z),radial(a,1.349,HIGHDISH),.076,8)
        channels(s,z+10,HIGHDISH-.865,2.205,a,29,1.647,"horizontal")
        for j in range(10):
            h=z+10+j*1.709
            rod(s,"joint",radial(a,.792,h),radial(a,2.207,h),.048,8)
            if j%2==0:
                rod(s,"galv",radial(a,.682,h+1.124),radial(a,2.204,h),.037,8)
        for j in range(4):
            m1=z+j*2.228
            m2=m1+2.061
            x=radial(a,1.902,m1)
            y=radial(a,1.902,m2)
            rod(s,"joint",x,y,.056,10)
            for d in (-1,1):
                for q in (m1,m2):
                    for t in (-1,1):
                        rod(s,"galv",radial(a,1.773,q,d*.194),radial(a,2.112,q+.457*t,d*1.051),.044,8)
                    box(s,"mast",radial(a,1.989,q,d*1.051),(.225,.172,1.045),a)
    a=1.188
    for j in range(6):
        h=z+1.38+j*1.794
        for t in (-1,1):
            rod(s,"pewter",radial(a,1.051,h,t*.492),radial(a,2.104,h),.068,9)
    drum(s,"radome",.456,z+.981,z+10.689,28,radial(a,2.388,0),.081)
    drum(s,"galv",.524,z+10.501,z+10.71,28,radial(a,2.388,0),.049)
    for i in range(5):ring(s,"alloy",.454,z+1.028+i*2.286,.015,28,6,radial(a,2.388,0))
    perch(s,.982,2.556,HIGHDISH,12,0)
    finish(s,"laced-tower",r)

# Assembly: finial
def finial(root):
    z=HIGHDISH
    s=skin()
    drum(s,"radome",.422,z-.204,z+15.291,24)
    for j in range(5):
        v=z+j*3.76
        drum(s,"horizontal",.603,v-.132,v+.104,21)
    for j in range(3):
        a=pi*2*j/3+.539
        rod(s,"joint",radial(a,.493,z),radial(a,.493,z+15.079),.056,8)
        for i in range(23):
            h=z+i*.659
            rod(s,"pewter",radial(a,.476,h+.19,.253),radial(a,.469,h-.22,-.253),.023,8)
    a=-.873
    for j in range(3):
        h=z+7.113+2.961*j
        beam(s,"joint",radial(a,.314,h),radial(a,1.647,h),.109,.071)
        if j<2:rod(s,"alloy",radial(a,.447,h+1.182),radial(a,1.609,h),.023)
    rod(s,"galv",radial(a,1.61,z+6.721),radial(a,1.61,z+14.892),.052,12)
    ring(s,"rod",1.049,z+15.13,.081,24,7)
    annulus(s,"joint",.204,1.104,z+15.198,z+15.278,24)
    mast_frame(s,3,.458,.266,z+15.168,z+21.441,7,.771,.045,.025)
    drum(s,"galv",.171,z+15.01,z+21.932,20)
    for j in range(3):
        a=j*tau/3+.771
        for i in range(8):
            h=z+15.65+i*.725
            for t in (-1,1):
                tube(s,"joint",[radial(a,.23,h),radial(a,.36,h-.135,t*.22),
                      radial(a,.677,h,t*.31),radial(a,.74,h+.316,t*.272),radial(a,.271,h+.541)],.025,7)
    drum(s,"spider",.211,z+21.229,z+21.682,16)
    drum(s,"galv",.112,z+21.692,TIP-.863,16)
    drum(s,"alloy",.051,TIP-.881,TIP,12)
    drum(s,"aircraft-red",.188,TIP-1.839,TIP-1.52,16,bevel=.059)
    for i in range(6):
        rod(s,"galv",radial(i*pi/3,.196,TIP-1.758),(0,0,TIP-.898),.011,7)
    finish(s,"aerial-tip",root,display_layer="broadcast")

# Assembly: rooftop
def rooftop(root):
    # Indicative roof equipment and lighting bars on the service terraces.
    s=skin()
    for z,x0,x1,y0,y1 in ((H25,14.28,35.712,20.926,24.621),
                          (H30,29.006,34.872,-15.146,15.146),
                          (H30,-8.612,8.578,15.155,20.391),
                          (H72,8.827,28.488,18.11,20.397),
                          (H72,26.763,28.451,-17.862,17.862),
                          (H81,9.031,26.208,14.018,17.581),
                          (H81,22.591,26.213,-14.008,14.008)):
        nx=max(1,round((x1-x0)/1.025))
        ny=max(1,round((y1-y0)/1.025))
        for t in ((1,-1) if x0>0 and y0>0 else (1,)):
            u=(x1+x0)*t*.5
            w=x1-x0
            pads(s,["tile","roof-tile","roof-tile","roof-tile"],u-w/2,u+w/2,-y1,-y0,z-.409,nx,ny)
            for v in (y0+.18,y1-.18):
                box(s,"weather",(u,-v,z-.387),(w-.324,.061,.051))
    for t in (-1,1):
        x=t*32.91
        rooftop_units(s,x,-22.094,2.874,1.413,H25-.407,2)
        rooftop_units(s,30.12,t*11.946,1.636,2.114,H30-.404,1)
        tube(s,"galv",[(x,-22.77,H25+.09),(x,-23.58,H25+.09),(x,-23.829,H25-.151),
                       (t*15.114,-23.829,H25-.151),(t*15.019,-23.829,H25-.463)],.071,10)
        projectors(s,18.203*t,-19.787,H72-.407,0,9)
        projectors(s,27.718,t*11.072,H72-.407,pi/2,5)
        projectors(s,18.761*t,-16.518,H81-.407,0,6)
        projectors(s,25.206,t*6.639,H81-.407,pi/2,4)
    opposite(s,"roof-appliances",root)
    s=skin()
    for t in (-1,1):
        for x,y,r,h,az in ((14.492,-15.418,.601,1.478,.317),(16.317,-15.261,.381,1.675,-.157),
                  (22.983,-15.919,.819,1.371,.352),(23.729,-11.483,.546,1.737,1.472),
                  (23.852,-2.881,.843,1.173,1.408),(23.829,-1.054,.623,1.012,1.211)):
            if x>23.6 and t==-1:continue
            relay(s,t*x,y,h,r,t*az)
        x=t*24.396
        for cx in (x,x-t*.423):
            drum(s,"brushed",.047,.0,3.415,9,(cx,-14.116,0))
            drum(s,"radome",.098,1.394,2.947,12,(cx,-14.116,0))
    ob=finish(s,"microwave-links",root,(0,0,H81-.401))
    repeat(ob,root,(0,0,H81-.401),pi)
    s=skin()
    for t in (-1,1):
        j0=len(s["v"])
        relay(s,6.622*t,-X85-.137,H85+1.063,.873,t*.446,True)
        spin_at(s,j0,pi/2)
        drum(s,"wire",.372,H85-.389,H85+.268,32,(17.695*t,-13.123,0))
        drum(s,"dome",.534,H85+.255,H85+1.245,28,(17.695*t,-13.123,0),.171)
        x,y=16.069,t*4.456
        drum(s,"wire",.069,325.843,329.562,14,(x,y,0))
        drum(s,"alloy",.027,329.516,330.837,12,(x,y,0))
        drum(s,"radome",.509,326.413,327.546,22,(15.551,y*.514,0),.141)
        drum(s,"wire",.284,325.82,326.477,20,(15.551,y*.514,0))
        projectors(s,t*7.946,-7.302,PLENUM+.011,0,4)
    # Vertical receivers on the clipped corners of the executive storeys.
    x,y=21.691,-14.382
    drum(s,"alloy",.341,H81+5.629,H85+1.703,20,(x,y,0),.059)
    for j in range(5):
        z=H81+5.813+2.474*j
        for t in (-1,1):
            rod(s,"horizontal",(x,y,z),(x+t*.638,y+1.031,z),.066,9)
        ring(s,"joint",.364,z,.036,20,7,(x,y,0))
    opposite(s,"corner-receivers",root)

# Assembly: gantries
def gantries(root):
    s=skin()
    z=PLENUM+.589
    box(s,"horizontal",(0,-7.307,z),(3.417,3.291,.16))
    for t in (-1,1):
        box(s,"wire",(1.656*t,-7.311,z-.302),(.114,3.222,.503))
        a,b=sorted((-8.875*t,-5.757*t))
        railing(s,a,b,1.652,z+.078,t*pi/2,1.166)
        beam(s,"horizontal",(t*1.61,-8.874,z+.019),(t*1.63,-5.229,z+1.738),.061,.073)
        rod(s,"galv",(t*1.625,-8.907,z),(t*1.625,-8.907,z+2.364),.031,8)
        beam(s,"wire",(t*1.577,-8.901,z-.089),(t*1.477,-7.618,PLENUM-.02),.065,.082)
        projectors(s,t*.583,-7.021,z+.089,0,2)
    railing(s,-1.667,1.667,8.897,z+.08,0,1.169)
    for j in range(36):
        x=(j-17.5)*.087
        box(s,"joint",(x,-7.312,z+.08),(.046,3.162,.04))
    for t in (-1,1):
        for g in (.611,1.281):
            rod(s,"iron-viewer",(t*1.683,-8.969,z+g),(t*1.683,-6.712,z+g),.035,7)
        rod(s,"iron-viewer",(t*1.687,-8.971,z+.093),(t*1.686,-8.971,z+3.433),.041,7)
        beam(s,"wire",(t*1.685,-8.962,z+3.365),(t*1.68,-4.038,z+.536),.059,.071)
        beam(s,"joint",(t*1.435,-8.828,z-.11),(t*1.435,-6.842,z-1.791),.111,.125)
        beam(s,"lift",(t*1.454,-6.814,z-.071),(t*1.451,-6.814,z-2.647),.161,.123)
        box(s,"iron-viewer",(t*1.452,-6.988,z-2.236),(.344,.482,.441))
    # The grilles of the top plenum project farther along the long axis.
    ob=finish(s,"service-gantry",root,(0,-1.611,0))
    repeat(ob,root,(0,1.611,0),pi)
    repeat(ob,root,(2.585,0,0),pi/2)
    repeat(ob,root,(-2.585,0,0),-pi/2)

# Assembly: podium
def podium(root):
    s=skin()
    # The historic block is kept at the lot-line dimensions. Joints in
    # the reveals sit on a recessed bed behind the projecting stone.
    rect(s,"pointing",-XLOT,-YLOT,.012,XLOT,YLOT,.034)
    finish(s,"lot-line",root)
    s=skin()
    for t in (-1,1):
        a,b=sorted((t*ALLEY,t*(YLOT-.175)))
        rect(s,"pointing",-XLOT+.172,a,8.126,-XLOT+LOBBY+.013,b,H6-.124)
        for lo,hi,c in ((.172,23.241,ALLEY),(23.241,27.315,9.817),(27.315,LOBBY+.013,ALLEY)):
            a,b=sorted((t*c,t*(YLOT-.175)))
            rect(s,"pointing",-XLOT+lo,a,HSTORE-.014,-XLOT+hi,b,8.126)
            a,b=sorted((t*c,t*(YLOT-2.091)))
            rect(s,"shadow-shop",-XLOT+max(lo,1.643),a,.018,-XLOT+hi,b,HSTORE)
    rect(s,"pointing",-XLOT+LOBBY,-YLOT+.175,HSTORE-.02,XLOT-.155,YLOT-.175,H6-.128)
    rect(s,"shadow-shop",-XLOT+LOBBY,-YLOT+2.093,.018,XLOT-.133,YLOT-2.093,HSTORE)
    rect(s,"pointing",-XLOT+.132,-YLOT+.13,17.78,-XLOT+LOBBY+.143,YLOT-.13,H6-.158)
    rect(s,"roof-tile",-XLOT+.157,-YLOT+.161,H6-.218,XLOT-.158,YLOT-.168,H6-.097)
    # All sides of the parapet close above the red quarry tiles.
    for t in (-1,1):
        box(s,"pointing",(0,t*(YLOT-.241),H6+.224),(XLOT*2,.323,1.041))
        box(s,"backer",(t*(XLOT-.239),0,H6+.225),(.327,2*YLOT-.32,1.032))
        box(s,"acid",(0,t*(YLOT-.181),PARA-.055),(XLOT*2+.064,.391,.105))
        box(s,"acid",(t*(XLOT-.181),0,PARA-.055),(.391,2*YLOT-.32,.105))
    finish(s,"five-storey-base",root)

# Assembly: cross_streets
def cross_streets(root):
    s=skin()
    n=0
    p=PORTAL
    # Two three-light entrances frame seven paired window bays.
    # Six paired bays to each end. Mirror the set at the opposite street.
    m=20.227
    k=30.089
    xs=[5.804*i+t*1.144 for i in range(-3,4) for t in (-1,1)]
    n+=ground_bays(s,-m,m,YLOT,xs)
    for t in (-1,1):
        x0,x1=sorted((t*m,t*k))
        c=sorted([p*t+i*2.09 for i in (-1,0,1)])
        n+=ground_bays(s,x0,x1,YLOT+.259,c,True)
        for v in (x0,x1):
            quad(s,"pier",v,14.195,YLOT+.073,.375,18.824,.511)
        xs=sorted([t*(33.03+i*5.737+d*1.144) for i in range(6) for d in (-1,1)])
        x0,x1=sorted((t*k,t*XLOT))
        n+=ground_bays(s,x0,x1,YLOT,xs)
    ob=finish(s,"thirty-fourth-street",root,windows=n)
    twin=repeat(ob,root,az=pi,name="thirty-third-street")
    twin["windows"]=n

# Assembly: end_walls
def end_walls(root):
    s=skin()
    n=0
    for t in (-1,1):
        x0,x1=sorted((PILOT*t,YLOT*t))
        n+=ground_bays(s,x0,x1,XLOT,sorted([t*u for u in FIFTH]))
    finish(s,"fifth-avenue",root,az=-pi/2,windows=n)
    # The partially hidden west service elevation is an interpretation.
    # Its neighbour and the loading annex are outside this footprint.
    s=skin()
    xs=[(i-4.5)*5.751+t*1.14 for i in range(10) for t in (-1,1)]
    n=ground_bays(s,-YLOT,YLOT,XLOT,xs,west=True)
    quad(s,"pointing",0,HSTORE/2,XLOT-.162,2*YLOT,HSTORE,.284)
    for j in range(10):
        u=(j-4.5)*5.751
        dressed(s,u-2.864,u+2.864,XLOT,.033,HSTORE-.031,5,"column")
        quad(s,"wire",u,2.089,XLOT+.065,3.812,4.111,.126)
        quad(s,"mat",u,2.051,XLOT+.124,3.561,4.039,.046)
        for i in range(39):
            quad(s,"horizontal",u,.131+i*.099,XLOT+.15,3.547,.019,.034)
        quad(s,"galv",u,4.193,XLOT+.192,3.921,.245,.381,.032)
    finish(s,"service-front",root,az=pi/2,windows=n)

# Assembly: low_roof
def low_roof(root):
    s=skin()
    z=H6-.052
    for x0,x1,y0,y1 in ((-64.574,64.574,25.122,29.678),(-13.931,13.931,20.403,25.121),
                      (-64.569,-36.146,20.366,25.116),(36.146,64.569,20.366,25.116),
                      (47.568,64.569,-20.362,20.358)):
        p=["roof-tile","roof-tile","tile","roof-tile","roof-tile","roof-tile"]
        pads(s,p,x0,x1,y0,y1,z,round((x1-x0)/1.147),round((y1-y0)/1.168))
    for x1,x2,y in ((-61.1,61.1,27.939),(-12.46,12.34,22.854)):
        box(s,"coping-bed",((x1+x2)/2,y,z+.037),(x2-x1,.137,.092))
    for i in range(12):
        x=(i-5.5)*10.963
        box(s,"drain",(x,28.421,z+.026),(.617,.433,.056))
        for j in range(13):
            box(s,"mat",(x+(j-6)*.044,28.421,z+.062),(.018,.421,.024))
    for v in (-1,1):
        rooftop_units(s,53.442,v*16,3.725,1.783,z,3)
        box(s,"flashing",(49.579,v*16,z+.272),(4.18,.791,.552),bevel=.044)
        projectors(s,57.336,14.963*v,z,pi/2,6)
        projectors(s,v*25,28.819,z,pi,6)
        projectors(s,5.519*v,25.389,z,pi,4)
        box(s,"weather",(59.111,11.675*v,z+.035),(.152,23.311,.033))
    opposite(s,"quarry-tiles",root)

# Assembly: pylons
def pylons(root):
    p=node("fifth-portico",root,(-XLOT,0,0),-pi/2)
    s=skin()
    for t in (-1,1):
        x=t*EAGLE
        w=PILOT-MOUTH
        v=(PILOT+MOUTH)/2*t
        quad(s,"onyx",v,2.428,-.636,w,4.793,1.875)
        quad(s,"pointing",v,11.739,-.499,w,13.87,1.608)
        for j in range(2):
            key="onyx" if j else "jet"
            shaft(s,x,-.429,key,.018+j*.614 if j else .018,4.183 if j else .603,1.31,13)
        for j in range(8):
            z=HSTORE+j*1.678
            shaft(s,x,-.429,"pier" if j%3 else "column",z,1.668,1.31,13)
        shaft(s,x,-.429,"buff",18.248,.734,1.269,13)
        for j in range(8):
            quad(s,"rainstone",v,18.782+j*.763,-.304,w-.009,.752,1.461)
        quad(s,"rainstone",t*3.636,24.542,-.299,1.081,.268,1.451)
        # Shoulder connecting the narrow crown to the main parapet.
        facade(s,"pier",[(t*PILOT,PARA-.009),(t*(PILOT+2.332),PARA-.009),(t*PILOT,23.946)],-.301,.155)
    finish(s,"scalloped-piers",p)
    s=skin()
    eagle(s)
    # Transition from the fluted pier to the tall fan: the lower two
    # returns are foreshortened in outline, the crown remains full width.
    s["v"]=[(u*.934,v,21.154+(z-21.154)*(.726 if z<21.154 else .974)-.117) for u,v,z in s["v"]]
    ob=finish(s,"stone-eagle",p,(EAGLE,0,0))
    repeat(ob,p,(-EAGLE,0,0))
    s=skin()
    # Square lintel, geometric underside and the two attic lights.
    quad(s,"pointing",0,20.889,-.771,6.193,7.676,1.932)
    quad(s,"column",0,18.013,-.346,6.233,2.076,1.653)
    for j in range(5):
        u=(j-2)*1.241
        quad(s,"pier",u,18.233,.463,1.235,1.615,.117)
        quad(s,"buff",u,17.222,.457,1.235,.378,.174)
    for j in range(11):
        u=(j-5)*.553
        for t in (-1,1):
            face_line(s,"runnel",u,17.229,u+t*.272,17.345,.548,.031,.015)
            face_line(s,"buff",u,17.192,u+t*.272,17.067,.554,.046,.019)
    for t in (-1,1):
        x=1.461*t
        street_sash(s,x,.412,19.043,2.465,1.538,5,31)
        quad(s,"pier",t*2.668,20.255,.389,.859,2.521,.243)
    quad(s,"buff",0,20.268,.396,1.376,2.516,.229)
    for j in range(5):
        hi=24.882-.193*(1 if j in (0,4) else 0)
        quad(s,"rainstone",(j-2)*1.237,(hi+21.51)/2,.012,
             1.232,hi-21.51,1.003)
    quad(s,"rainstone",0,24.779,.009,5.566,.192,.999)
    finish(s,"attic-windows",p,windows=2)
    s=skin()
    inscription(s,"EMPIRE STATE",0,.521,22.271,6.024,.611,"gilt")
    finish(s,"gold-leaf-letters",p)

# Assembly: transom
def transom(root):
    p=node("clerestory",root,(-XLOT,0,0),-pi/2)
    paint("lobby-opal","96a1ab",.283,.202,.884,.117)
    paint("clear-door","566976",.463,.193,.414)
    s=skin()
    quad(s,"onyx",0,3.845,-.439,6.153,1.966,1.404)
    for j in range(14):
        u=(j-6.5)*.428
        quad(s,"black-band",u,3.714,.26,.424,1.666,.045)
    for u in range(88):
        a=(u-43.5)*.068
        quad(s,"charcoal",a,4.564,.269,.036,.251,.047)
    for z in (4.284,4.727):quad(s,"jet",0,z,.278,6.275,.037,.102)
    finish(s,"entrance-spandrel",p)
    s=skin()
    for i in (-1,0,1):
        x=i*2.013
        h=4.727
        w=1.749
        top=16.638
        q=14.816
        quad(s,"lobby-opal",x,(h+q)*.5,-.728,w,q-h,.034)
        quad(s,"slate-glass",x,(q+top)*.5,-.729,w,top-q,.041)
        # Close the soffit just above the end of the translucent glass.
        quad(s,"lightmetal",x,q-.27,-.81,w,.801,.062)
        for t in (-1,1):
            quad(s,"onyx",x+t*.957,(h+top)*.5,-.684,.145,top-h,.347,.041)
            quad(s,"brushed",x+t*.841,(h+top)*.5,-.623,.035,top-h-.024,.217)
            for a in (.446,.576,.711):
                quad(s,"brushed",x+t*a,(h+q)*.5,-.673,.028,q-h-.012,.111)
            # The lower V and the four X-shaped panels share the upright stiles.
            for j in range(4):
                z=5.665+j*2.207
                face_line(s,"stainless",x+t*.836,z+.807,x-t*.836,z+2.381,-.564,.047,.068)
                face_line(s,"wire",x+t*.836,z+.77,x-t*.836,z+2.357,-.603,.074,.061)
            face_line(s,"rolled",x,5.058,x+t*.824,5.851,-.563,.042,.072)
            for b in (q,top-.066):
                face_line(s,"brushed",x,b,x+t*.812,b-.216,-.597,.039,.095)
        for j in range(3):
            quad(s,"brushed",x+(j-1)*.424,(top+q)*.5,-.656,.029,top-q,.093)
            quad(s,"blackiron",x+(j-1)*.435,(h+q)*.5,-.775,.023,q-h-.003,.042)
        for t in (-1,1):
            for j in range(4):
                z=5.665+j*2.207
                face_line(s,"spider",x+t*.836,z+.807,x-t*.836,z+2.381,-.777,.033,.059)
            face_line(s,"spider",x,5.058,x+t*.824,5.851,-.778,.031,.069)
        for a in (4.763,5.068,16.534):
            quad(s,"nickel",x,a,-.643,w-.068,.038,.138)
    for j in (-1,1):
        drum(s,"onyx",.125,4.772,16.469,22,(j*1.008,.589,0))
        quad(s,"buff",j*(MOUTH+.11),10.817,-.552,.323,12.233,1.475)
    quad(s,"blackiron",0,16.847,-.636,6.216,.347,.376)
    finish(s,"three-bay-screen",p)

# Assembly: revolving
def revolving(root):
    p=node("350-fifth",root,(-XLOT,0,0),-pi/2)
    s=skin()
    header(s,0,6.152,.193,2.433,.531,True)
    small_letter(s,"350",0,.349,2.546,.518,.166,"stainless")
    quad(s,"rolled",0,2.386,.234,2.313,.139,.201)
    for i in (-1,1):
        u=i*2.136
        carousel(s,u,.463,.932,2.436,.682*i)
        quad(s,"silver",i*1.062,1.242,.072,.411,2.408,.294,.025)
        quad(s,"brushed",i*3.032,1.242,.076,.189,2.404,.277,.016)
        quad(s,"stainless",i*1.122,2.444,.234,.083,.17,.169)
        leaf_door(s,i*.412,-.12,.815,2.354,"clear-door","brushed",True)
        quad(s,"iron-viewer",i*1.077,1.495,.224,.094,.144,.036)
        quad(s,"silver",i*1.077,1.508,.246,.069,.093,.031)
        quad(s,"black-band",i*3.671,1.514,.832,.433,.607,.088,.011)
        quad(s,"joint",i*3.671,1.543,.881,.406,.511,.013)
        for j in range(6):
            quad(s,"silver",i*3.671,1.718-j*.045,.893,.328-(j%3)*.051,.007,.007)
    quad(s,"silver",0,.052,.043,1.895,.054,.869,.017)
    finish(s,"revolving-doors",p)

# Assembly: vitrines
def vitrines(root):
    paint("gold-glass","ac8b67",.181,.139,.314,.098)
    paint("shop-glass","60727b",.472,.139,.367)
    paint("lamp","fff2d0",.166,.31,1,1.113)
    s=skin()
    for t in (-1,1):
        u,v=sorted((PILOT*t,(YLOT+.696)*t))
        retail(s,u,v,XLOT+.699,4,False,2 if t<0 else 0)
    finish(s,"fifth-avenue-retail",root,az=-pi/2)

# Assembly: arcades
def arcades(root):
    for i in (0,1):
        s=skin()
        d=YLOT+.694
        retail(s,-20.218,20.218,d,7,False,3)
        if i:
            retail(s,-XLOT,-30.054,d,6,False,2)
            retail(s,30.04,XLOT+.694,d,6,False,3)
        else:
            retail(s,-XLOT-.694,-30.054,d,6,False,3)
            retail(s,30.04,52.386,d,4,False,2)
            retail(s,52.386,XLOT,d,2,True,1)
        for t in (-1,1):transverse_gate(s,t*PORTAL,YLOT,i==0)
        finish(s,"west-34" if not i else "west-33",root,az=i*pi)

# Assembly: approach
def approach(root):
    s=skin()
    rect(s,"grout",-72,-37,0,72,37,.008)
    for i in range(2):
        x,y,yy=(72,37,YLOT) if not i else (YLOT,72,XLOT)
        for t in (-1,1):
            n=len(s["v"])
            ny=5
            nx=84 if not i else 36
            for j in range(ny):
                for k in range(nx):
                    w=2*x/nx
                    u=-x+w*(k+.5)
                    d=(y-yy-.187)/ny
                    box(s,["sidewalk","ash","basalt","sidewalk","sidewalk"][(j*3+k*7+k*j)%5],
                        (u,yy+(j+.5)*d,.019),(w-.013,d-.013,.03))
            for j in range(nx):
                box(s,"grout",((j+.5)*2*x/nx-x,y-.089,.015),(2*x/nx-.003,.178,.03))
            spin_at(s,n,i*pi/2+(0 if t>0 else pi))
    finish(s,"street-apron",root)
    s=skin()
    for j in range(10):
        curb_block(s,-70.572,(j-4.5)*1.972,.034,pi/2)
    for t in (-1,1):
        for d in (-1,1):
            for q in (-2,-1,0,1,2):
                curb_block(s,d*PORTAL+q*2.274,t*35.336,.034,0)
    for i in range(3):
        x=-68.054
        y=(i-1)*20.516
        drum(s,"wire",.494,.034,.043,36,(x,y,0))
        drum(s,"mat",.466,.034,.047,36,(x,y,0))
        for j in range(16):
            a=j*pi/8
            box(s,"wire",(x+.274*cos(a),y+.274*sin(a),.046),(.181,.014,.012),a)
    finish(s,"stone-bollards",root)
    l=skin()
    streetlamp(l)
    o=finish(l,"twin-arm-light",root,(-69.521,-29.359,.034),pi*.5)
    repeat(o,root,(-69.521,29.315,.034),pi*.5)
    for j in (-1,1):
        repeat(o,root,(-9.139,j*35.929,.034))
        repeat(o,root,(53.186,j*35.929,.034))

# Assembly: vestibule
def vestibule(root):
    p=node("fifth-concourse",root,(-XLOT,0,0),-pi/2)
    s=skin()
    rotunda_floor(s)
    finish(s,"book-matched-pavement",p)
    s=skin()
    for t in (-1,1):
        m=len(s["v"])
        quad(s,"inset",t*12.053,HALL/2,-ALLEY,22.516,HALL,.131)
        # The tall reveals turn towards the cross street elevator hall.
        stations=(1.062,4.117,7.049,10.137,14.028,16.466,18.351,20.917,23.272)
        for j,(a,b) in enumerate(zip(stations,stations[1:])):
            wall_bay(s,t*(a+b)/2,-3.916,b-a-.005,j)
            if j in (1,3,5,7):
                u=t*(b-.029)
                quad(s,"breccia",u,7.153,-3.694,.468,14.243,.453)
                for d in (-1,1):
                    rod(s,"bell",(u+d*.246,3.432,.096),(u+d*.246,3.432,14.313),.042,9)
        quad(s,"marble",t*26.083,11.211,-3.921,5.777,6.489,.152)
        quad(s,"riser-bronze",t*25.332,7.952,-3.61,4.229,.089,.531)
        for v in (23.326,27.23):
            u=t*v
            deco_rect(s,"levanto",u,4.012,-3.619,.194,7.948,.667,.062)
            quad(s,"brushed",u+t*.111,3.99,-3.326,.014,7.841,.029)
        quad(s,"sienna",t*28.117,4.037,-3.819,1.664,8.016,.361)
        spin_at(s,m,t*pi/2)
    finish(s,"levanto-panels",p)
    s=skin()
    for t in (-1,1):
        m=len(s["v"])
        for i in range(3):
            x=t*(23.918+.852*i)
            quad(s,"nickel",x,.557,-3.147,.223,.994,1.033,.084)
            quad(s,"levanto",x,1.023,-3.147,.227,.052,1.124,.022)
            quad(s,"glaze",x,1.054,-2.818,.167,.033,.217)
            for d in (-1,1):
                u=x+.133*d
                for j in range(3):
                    rod(s,"silver",(u,2.766,.538),(u+d*.239,2.766,.538+j*.116),.016,9)
                rod(s,"steel",(u,2.657,.545),(u,2.813,.545),.138,28)
                rod(s,"chrome",(u,2.633,.545),(u,2.667,.545),.084,28)
        spin_at(s,m,t*pi/2)
    finish(s,"turnstiles",p)
    s=skin()
    for t in (-1,1):
        quad(s,"breccia",t*3.524,HALL*.5,-1.476,.948,HALL,.329)
        quad(s,"veined-black",t*3.507,.383,-1.248,.944,.713,.316)
        quad(s,"sienna",t*3.111,8.038,-1.093,.326,12.655,.884)
        for j in range(3):
            quad(s,"gilt-dark",t*(3.094+j*.096),8.272,-1.619,.081,11.816,.138)
    quad(s,"riser-bronze",0,3.567,-1.441,6.821,2.218,.32)
    for j in range(111):
        quad(s,"bell",(j-55)*.059,4.519,-1.602,.031,.323,.032)
    for i in (-1,0,1):
        m=len(s["v"])
        medallion(s,0,.032,3.571,.359,False)
        spin_at(s,m,pi,i*2.023,1.586)
    quad(s,"riser-bronze",0,13.654,-1.338,6.337,1.28,1.027)
    for k in range(5):
        quad(s,"nickel",0,13.011+k*.106,-1.879,6.289,.049,.076)
    for j in range(68):
        quad(s,"gilt-dark",(j-33.5)*.091,13.827,-1.862,.051,.619,.041)
    finish(s,"inner-entrance",p)

# Assembly: relief
def relief(root):
    p=node("mural",root,(-XLOT+WALL,0,0),-pi/2)
    s=skin()
    cartouche(s)
    s["v"]=[(x*.01497,y*.015,z*.015719+.583+max(0,z-295)*.001282) for x,y,z in s["v"]]
    finish(s,"new-york-relief",p)
    s=skin()
    inscription(s,"EMPIRE STATE",-.279,.028,4.598,2.77,.283,"alloy-relief",False)
    small_letter(s,"NEW YORK",.56,.031,3.186,.501,.058)
    small_letter(s,"PENNSYLVANIA",-1.028,.033,4.101,1.326,.072)
    small_letter(s,"ATLANTIC",1.593,.029,2.619,.517,.066)
    small_letter(s,"OCEAN",1.658,.029,2.421,.383,.064)
    small_letter(s,"N",1.548,.063,5.816,.134,.169)
    small_letter(s,"VERMONT",1.738,.029,5.612,.576,.068)
    small_letter(s,"CONNECTICUT",1.576,.033,3.753,.851,.052)
    medallion(s,1.552,.066,5.036,.424,True)
    medallion(s,-1.118,.073,3.084,.251,False)
    medallion(s,.958,.035,3.159,.083,True)
    finish(s,"map-and-clock",p)
    s=skin()
    quad(s,"breche",0,HALL*.5,-.238,2*ALLEY,HALL,.245)
    for t in (-1,1):
        u=t*2.274
        quad(s,"veined-black",u,5.917,.061,.128,11.256,.277)
        quad(s,"nickel",u-t*.041,5.981,.202,.024,11.074,.031)
        for k in range(7):
            h=.418+k*1.916
            quad(s,"breche" if k%2 else "lumachelle",t*2.857,h+.957,.069,1.028,1.914,.371)
            fissure(s,t*2.857-.511,h,1.026,1.912,.257,101+k*17,True)
            quad(s,"sienna",t*3.587,h+.955,.614,.617,1.905,1.963)
            fissure(s,t*3.587-.306,h,.609,1.912,1.599,446+k*31,True)
        quad(s,"veined-black",t*3.039,.323,.534,1.901,.523,1.94)
    quad(s,"veined-black",0,11.447,.042,4.689,.271,.254)
    quad(s,"veined-black",0,.313,.064,4.773,.535,.299)
    for k in range(51):
        u=(k-25)*.093
        quad(s,"frieze",u,(HALL+11.549)*.5,.013,.091,HALL-11.539,.271,.032)
        quad(s,"brass",u-.033,(HALL+11.549)*.5,.145,.015,HALL-11.539,.051)
    finish(s,"bronze-reveal",p)

# Assembly: celestial_ceiling
def celestial_ceiling(root):
    p=node("celestial",root,(-XLOT,0,0),-pi/2)
    s=skin()
    a,b=1.664,WALL-.312
    k=(a+b)/2
    w=b-a
    z=HALL-.016
    paint("sheen","f2cb7b",.435,.416,1,.186)
    paint("cove","ffe5a8",.082,.364,1,2.791)
    rect(s,"vault",-4,.981,z+.011,4,WALL+.271,z+.231)
    rect(s,"sheen",-2.944,a,z,2.944,b,z+.042)
    for t in (-1,1):
        for h,u,v,mat in ((.199,3.417,1.184,"vault"),(.325,3.587,.862,"luster"),
                          (.254,3.111,.189,"bars"),(.189,2.816,.041,"gilt"),
                          (.016,2.726,.178,"cove"),(.231,3.983,.133,"parchment")):
            box(s,mat,(t*u,k,z-h*.5+.003),(v,w+.056,h+.042),bevel=min(.011,h/4))
        for j in range(8):
            x=(.186+j*.289)*t
            box(s,"parchment",(x,k,z),( .008,w,.005))
        v=a if t<0 else b
        box(s,"gilt",(0,v+t*.384,z-.117),(7.923,.921,.314))
        box(s,"cove",(0,v-t*.123,z-.067),(5.923,.134,.052))
        for u in (.107,.196,.211,.296,.824):
            box(s,"vault",(t*u,k,z-.002),(.021,w,.012))
    for j in range(1,91):
        y=a+j*w/91
        box(s,"parchment",(0,y,z-.0015),(5.589,.009,.004))
    finish(s,"illuminated-coves",p)

    s=skin()
    # Stylised planets and industrial gears along the two gold-leaf rails.
    for j in range(16):
        y=a+.968+j*1.571
        for t in (-1,1):
            h=j+(t+1)*2
            u=t*(.626+.114*sin(h*2.397))
            r=(.409,.223,.314,.379,.227,.431,.234,.291)[h%8]
            zodiac(s,u,y+.314*t,z,r,(17,21,9,20,14,18)[h%6],h%3)
            zodiac(s,t*.422,y-.374*t,z,.108,6,(h+2)%3)
            zodiac(s,t*1.246,y-.281*t,z,.174,9,h%3)
            for v in (.481,.537):
                box(s,"bars",(t*.596,y-v*t,z-.003),(1.222,.014,.008))
            for u in (.058,.134):
                drum(s,"gilt",.039,z-.014,z+.004,9,(1.382*t,y+.32*t+u,0))
    finish(s,"sunbursts",p)
    s=skin()
    for t in (-1,1):
        pendant(s,4.651*t,25.321,7.606)
        quad(s,"bars",4.651*t,7.914,-25.321,.048,.311,.048)
        box(s,"gilt-dark",(3.741*t,25.328,8.058),(.931,3.996,.187),bevel=.036)
    finish(s,"star-light",p)

# Assembly: reception
def reception(root):
    p=node("welcome",root,(-XLOT,0,0),-pi/2)
    s=skin()
    x,y=0,26.966
    for z,h,w,d,k in ((.056,.217,2.403,.938,"veined-black"),(.252,.804,2.339,.857,"breche"),
                      (1.024,.044,2.399,.926,"jet"),(1.061,.046,2.385,.911,"brushed"),
                      (1.102,.035,2.354,.89,"veined-black"),(1.136,.027,2.385,.919,"silver")):
        small_fillet(s,k,x,y,z,w,d,h,.076)
    for t in (-1,1):
        for j in range(4):
            u=t*(1.083+.021*j)
            rod(s,"lobby-metal",(u,y-.431,.248),(u,y-.431,1.139),.009,9)
        for j in range(9):
            quad(s,"brushed",1.161*t,.657,-y+(j-4)*.057,.026,.778,.022)
    fissure(s,-1.013,.261,2.017,.748,-y+.431,14,True)
    finish(s,"desk",p)
    s=skin()
    arrangement(s,-.761,y+.019,1.164)
    finish(s,"orchids",p)
    s=skin()
    for t in (-1,1):
        indoor_flag(s,1.951*t,27.844,t)
    finish(s,"standards",p)
    s=skin()
    paint("case-glass","bcd3de",.185,.118,.103)
    x,y=-2.774,26.939
    small_fillet(s,"veined-black",x,y,.056,1.179,.816,.724,.036)
    small_fillet(s,"nickel",x,y,.775,1.177,.815,.022,.006)
    small_fillet(s,"lamp",x,y,.795,1.17,.778,.019,.007)
    for t in (-1,1):
        for u in (-1,1):
            rod(s,"brushed",(x+t*.581,y+u*.396,.783),(x+t*.581,y+u*.396,3.541),.005,6)
    souvenir(s,x,y,.813)
    finish(s,"silver-miniature",p)
    s=skin()
    box(s,"case-glass",(x,y,2.179),(1.167,.808,2.752))
    finish(s,"miniature-cover",p)
    s=skin()
    for i in range(6):
        x,y=-1.597,16.893+i*1.44
        turn(s,"chrome",[(0,.057),(.141,.057),(.167,.075),(.147,.091),
             (.074,.108),(.037,.166),(.022,.211),(.02,.938),(.044,.946),
             (.042,.987),(.018,1.015)],24,(x,y,0))
        oval(s,"nickel",(x,y,1.05),(.061,.061,.067),14,8)
        if i<5:
            tube(s,"velvet",[(x,y+j*.072,.971-.209*sin(pi*j/20)) for j in range(21)],.022,9)
        for t in (-1,1):
            if t<0 and i==0 or t>0 and i==5:continue
            rod(s,"gilt",(x,y+t*.036,.972),(x,y+t*.118,.916),.028,11)
    finish(s,"queue",p)

# Assembly: pennant
def pennant(root):
    s=skin()
    r=24.865
    a=(0,0,r)
    b=(0,-1.644,r+7.459)
    for t in (-1,1):
        quad(s,"brushed",0,r+.437+t*.506,.379,.446,.416,.314,.018)
        rod(s,"lightmetal",(0,-.361,r+.453+t*.508),(0,-.361,r+1.875),.048,10)
    rod(s,"rolled",a,b,.063,16)
    rod(s,"halyard",(.046,-.202,r+.111),(.078,-1.677,r+7.39),.011,6)
    oval(s,"gilt",b,(.105,.105,.104),14,8)
    def wave(u,v):
        return (.183*sin(13*v+2*u)*u+.559*u*u,-1.624+.374*v-.806*u,
                r+7.281-1.693*v-2.588*u+.124*sin(17*u+v)*u)
    for i in range(38):
        for j in range(13):
            k="usa-blue" if i<15 and j<7 else "usa-red" if j%2==0 else "usa-white"
            q=[wave((i+u)/38,(j+v)/13) for u,v in ((0,0),(1,0),(1,1),(0,1))]
            checker(s,k,q)
            checker(s,k,[(x+.004,y,z) for x,y,z in q[::-1]])
    for j in range(9):
        for i in range(6-j%2):
            q=wave((i+.43+.5*(j%2))*.065,.047+j*.055)
            oval(s,"usa-white",q,(.012,.014,.021),7,4)
    finish(s,"fifth-avenue-flag",root,(-XLOT,0,0),-pi/2)

# Assembly: passage
def passage(root):
    # The first return bay at each side of the lobby. The rear doors
    # mark the limit of this short study of the public concourse.
    p=node("cross-passages",root,(-XLOT+25.279,0,0),-pi/2)
    for t in (-1,1):
        s=skin()
        # +Y down the cross hall. Lay a new threshold, herringbone stone
        # and twin borders with a thin nickel inlay.
        for i in range(8):
            y=3.97+i*.731
            for d in (-1,1):
                for j in range(2):
                    z=y+.365*j
                    panel(s,"breche" if i%2==j else "lumachelle",[(.003*d,z),(.861*d,z+.151),
                              (.861*d,z+.514),(.003*d,z+.361)],.03,.055)
                for x,w,k in ((.998,.26,"veined-black"),(1.231,.194,"marble"),(1.654,.641,"levanto")):
                    box(s,k,(d*x,y+.364,.043),(w,.728,.024))
        quad(s,"veined-black",0,4.064,-9.819,4.039,8.07,.233)
        for j in (-1,0,1):
            u=j*1.057
            for i in (-1,1):leaf_door(s,u+i*.252,9.686,.511,2.633,"shadow-shop","riser-bronze")
            quad(s,"frieze",u,5.272,-9.65,1.049,5.138,.131)
            for h in range(11):
                quad(s,"bars",u+(h-5)*.089,4.106,-9.541,.021,2.714,.072)
        for d in (-1,1):
            for i in range(5):
                u=4.499+1.181*i
                quad(s,"veined-black",d*1.961,.289,-u,.132,.531,1.176)
                for j in range(5):
                    quad(s,"sienna" if i%3 else "breche",d*1.979,1.286+j*1.461,-u,.158,1.458,1.179)
                quad(s,"silver",d*1.885,4.039,-(u-.582),.056,7.968,.021)
            for h in (.564,3.692,3.727,3.782,7.815):
                quad(s,"bell",d*1.881,h,-6.863,.136,.031,5.869)
            quad(s,"vault",d*1.693,7.952,-6.821,.565,.154,6.047)
            quad(s,"cove",d*1.407,7.968,-6.819,.048,.048,6.043)
            quad(s,"parchment",d*.139,7.997,-6.864,.019,.009,5.819)
        quad(s,"sheen",0,8.069,-6.856,4.057,.138,5.986)
        for j in range(5):
            zodiac(s,.495 if j%2 else -.495,4.929+.996*j,7.999,.321,17,j%3)
            zodiac(s,-.317 if j%2 else .317,4.953+.996*j,8.001,.181,7,(j+1)%3)
        pendant(s,0,8.11,7.699)
        spin_at(s,0,-t*pi/2)
        finish(s,"elevator-hall-return",p)

# Assembly: restoration
def restoration(root):
    masonry_surface("Veined panels",{"sienna":.119,"lumachelle":.094,"breccia":.089,
        "levanto":.085,"breche":.134,"veined-black":.087,"cockle":.124,"marble":.152,
        "frieze":.192,"plate":.14,"map":.093,"pearl-grey":.121,"alabaster":.097},
        "polished",2.631,640,1931)
    marquetry("breccia","sienna",640,1931)
    masonry_surface("Entrance ashlar",{"rainstone":.301,"pier":.196,"column":.157,
        "buff":.215,"foliate":.342,"groove":.226},"ashlar",2.485,384,1930)
    marquetry("rainfall","rainstone",384,1930)
    masonry_surface("Bedford limestone",{"bedford":.187,"block":.21,"warm":.199,"quoin":.227,
        "acid":.282,"ledge":.132,"sawn":.282,"coping-bed":.202,
        "weather":.291,"water":.121,"seat":.141},"ashlar",3.587,384,1932)
    masonry_surface("Cast aluminium",{"casting":.129,"tarnish":.177,"fold":.101,
        "alloy":.058,"cloud":.061,"grain":.092,"cloud-shadow":.079,
        "window-head":.107,"galv":.155,"ridge":.056},"ashlar",1.317,288,1934)
    masonry_surface("Terrazzo and stone",{"tile1":.244,"tile2":.237,"tile3":.246,
        "tile4":.214,"paving1":.331,"paving2":.322,"sidewalk":.24,
        "basalt":.317,"dome":.194,"cream":.202},"ashlar",1.597,320,1935)
    masonry_surface("Outdoor wood",{"step":.197,"step-wear":.223,
        "teak":.218,"ringwood":.172},"timber",1.13,256,1936)
