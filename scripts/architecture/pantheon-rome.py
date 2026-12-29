"""Pantheon • Santa Maria ad Martyres.

North portico at negative Y. Pavement datum z=0. All lengths in metres.
The 43.30 m nominal clear diameter at the revetment, the 44.54 m
column circle, the outer 56.12 m cylinder, and the curvature fitted
to the coffer ribs refer to different surfaces. The measured sphere
centre sits slightly below the top of the upper entablature.
"""

finishes.update({
    "tivoli":("d8c2a7",.013,.834),"ivory":("eee0c8",.015,.67),
    "fawn":("ba9c84",.018,.85),"shell":("d6c8b6",.031,.71),
    "shell2":("d0bca6",.019,.713),"patch":("ece2cf",.024,.775),
    "calx":("ded8cc",.012,.79),"pit":("70553e",.011,.836),
    "umber":("b39881",.015,.84),"brown-mortar":("907a69",.016,.837),
    "silt":("9d856f",.01,.883),"bruno":("79503f",.01,.88),
    "pozzolana":("905945",.015,.83),"laterizio":("ab7257",.01,.808),
    "rose":("b3977d",.01,.89),"ochre":("c4a98e",.015,.87),
    "caementa":("948377",.009,.889),"basalt":("656362",.021,.69),
    "slate":("737373",.018,.667),"basalt2":("898583",.02,.695),
    "lead":("a59988",.314,.617),"lead2":("928881",.362,.573),
    "lead3":("aba393",.365,.612),"lead4":("b8ad9e",.387,.55),
    "seam":("837969",.462,.548),"verdigris":("58655c",.46,.57),
    "grey":("bcb4aa",.076,.454),"grey2":("b4aaa0",.048,.417),
    "pink":("c19584",.073,.46),"pink2":("b99884",.051,.416),
    "bronze":("5c4832",.736,.362),"aeneus":("75603e",.658,.399),
    "nail":("a88150",.789,.326),"trim":("c7a469",.743,.345),
    "shadow":("211f1e",.013,.91),"imperial":("32271a",.652,.418),
    "truss":("594234",.023,.74),"boards":("705139",.01,.788),
    "groove":("3a332b",.23,.543),"rib":("4b4236",.276,.52),
    "breccia":("dac6a4",.048,.289),"pavonazzo":("c1b7b0",.099,.255),
    "giallo":("dda56c",.066,.237),"verde":("5a6065",.098,.224),
    "rosso":("7a3733",.11,.223),"porphyry":("864447",.081,.306),
    "antico":("877468",.084,.33),"cipollino":("b5ae99",.067,.28),
    "carrara":("ece8e4",.042,.291),"rosso2":("9d5447",.079,.244),
    "plaster":("d0c3af",.01,.823),"coffer":("d8cebe",.024,.711),"lining":("a99883",.019,.821),
    "acanthus":("e2d3bc",.019,.622),"imago":("583f31",.082,.351),
    "altar":("734630",.019,.392),"vitra":("bfa573",.206,.408),
})

FACADE=(-16.015,-11.506,-6.995,-2.482,2.482,6.995,11.506,16.015)
PRONAOS=-48.64
PITCH=4.84
TRANSIT=-33.71
CROWN=31.33
GRADE=.74
RO=28.06
RI=21.65
SPHERE=22.03
SPRING=22.03
ORIGIN=SPRING-.37
EYE=4.44
SECTOR=tau/28

def curve_wall(s,lo,a,r):
    """Local X follows the arch, Y is toward the centre."""
    for i in range(lo,len(s["v"])):
        x,y,z=s["v"][i]
        s["v"][i]=radial(a+x/r,r-y,z)

def relocate(s,lo,x,y,az=0):
    c,b=cos(az),sin(az)
    for i in range(lo,len(s["v"])):
        u,v,z=s["v"][i]
        s["v"][i]=(x+c*u-b*v,y+b*u+c*v,z)

def strips(s,m,base,rows):
    for a,b,z0,z1 in rows:
        rect(s,m,base[0],a,z0,base[1],b,z1)

def pick(r,keys):
    return keys[int(sample(r)*len(keys))]

SHELVES=((25.24,33.515),(24.186,34.251),(23.061,35.012),(21.813,35.802),
         (20.511,36.599),(19.296,37.412),(18.113,38.337))

def lead_z(r):
    return 44.981-26.56*(1-sqrt(1-(r/26.85)**2))

def portico_points():
    pts=[]
    for j in range(3):
        for i,x in enumerate(FACADE):
            if j and i not in (0,2,5,7):continue
            pts.append((i,j,x,PRONAOS+PITCH*j))
    return pts

def screens():
    return [(k*pi/4+i*.0754) for k in (1,2,3,5,6,7) for i in (-1,1)]+[pi-.221,pi+.221]

def shaft_rad(a):
    return 21.235 if abs(a-pi)<.238 else 22.27

def tympanum(s,key,x,y0,y1,z,half,rise):
    def plane(y):
        return [(x-half,y,z),(x,y,z+rise),(x+half,y,z)]
    loft(s,key,[plane(y0),plane(y1)],caps=True,smooth=False)

def arch_band(s,key,x,spring,ri,ro,y0,y1,a=0,b=pi,n=34):
    loft(s,key,[[(x+r*cos(t),y,spring+r*sin(t)) for r,y in
        ((ri,y0),(ro,y0),(ro,y1),(ri,y1))] for t in circle(a,b,n)],smooth=False,caps=True)

def pendentive(s,key,x,base,r,y0,y1,top,n=30):
    rows=[]
    for a in circle(pi,0,n):
        u=x+r*cos(a)
        z=base+r*sin(a)
        rows.append([(u,y0,z),(u,y1,z),(u,y1,top),(u,y0,top)])
    loft(s,key,rows,smooth=False,caps=True)

def edic_angle(k):
    return pi/8+k*pi/4

def turnbase(s,k,h=0):
    rect(s,k,-1.014,-1.014,h,1.014,1.014,h+.176,.018)
    turn(s,k,[(.973,h+.169),(.981,h+.193),(.994,h+.236),(.993,h+.281),
        (.984,h+.306),(.948,h+.341),(.927,h+.347),(.928,h+.379),
        (.871,h+.381),(.837,h+.412),(.817,h+.445),(.836,h+.466),
        (.857,h+.476),(.868,h+.511),(.869,h+.534),(.823,h+.546),
        (.809,h+.584),(.806,h+.601),(.821,h+.632),(.877,h+.647),
        (.899,h+.681),(.895,h+.717),(.849,h+.742),(.803,h+.747),
        (.807,h+.781),(.741,h+.781)],96)
    for z,r,d in ((.336,.947,.022),(.498,.857,.019),(.558,.814,.014)):
        ring(s,k,r,h+z,d,88,7)

def fluting(s,m,z1,z2,r0,r1,n=24):
    profile=[(0,.001),(.007,.249),(.016,.81),(.08,1),(.4,1),(.66,1),(.905,1),(.982,.861),(.994,.451),(1,.001)]
    rings=[]
    for h,b in profile:
        row=[]
        for i in range(n):
            for j in range(9):
                v=j/8
                d=sin(pi*v)**.72*b
                r=(r0+(r1-r0)*h+sin(h*pi)*.018*r0)*(1-.061*d)
                row.append(radial(tau*(i+.871*v)/n,r,z1+(z2-z1)*h))
        rings.append(row)
    loft(s,m,rings,smooth=True)

# Assembly: pavement
def pavement(root):
    r=[2007]
    w=19.853
    x=.149
    re=30.62
    y0=-55.62
    a=asin(w/re)
    y1=-sqrt(re*re-w*w)
    # A small slice of Piazza della Rotonda, cropped to the building.
    s=skin()
    xy=[(-w,y0),(w,y0)]+[radial(t,re,0)[:2] for t in circle(a,tau-a,432)]
    prism(s,"basalt",xy,-GRADE,-.472)
    front=PRONAOS-1.12
    for i in range(4):
        h=-.375+i*.125
        width=18.226-i*.363
        line=front-(3-i)*.386
        rect(s,"caementa",-width,line,h-.136,width,-21.397,h-.019)
        for j in range(29):
            m=pick(r,("ivory","shell","shell2","shell","fawn"))
            dx=2*width/29
            box(s,m,(dx*(j-14),line+.186,h-.057),(dx-.009,.407,.116),bevel=.013)
        for sign in (-1,1):
            for j in range(21):
                box(s,"shell2",(sign*(width-.177),line+.694+j*1.365,h-.063),
                    (.414,1.346,.123),bevel=.012)
    drum(s,"caementa",28.285,-.493,-.045,448)
    for j in range(191):
        a0=.655+(tau-1.31)*j/191
        annulus(s,pick(r,("tivoli","tivoli","shell2","shell","fawn")),27.881,28.431,-.451,.873,
                5,(a0,a0+(tau-1.31)/191-.0003))
    finish(s,"plinth",root)
    s=skin()
    # Discrete basalt setts, concentric on the flanks and staggered on
    # the piazza. Keep a small joint to avoid coincident coplanar edges.
    keys=("slate","slate","basalt","basalt2","basalt")
    for j in range(10):
        inner=28.387+j*.2194
        u=asin(17.94/inner)
        n=round((tau-2*u)*inner/.311)
        for i in range(n):
            t=u+(tau-2*u)*(i+.5)/n
            annulus(s,pick(r,keys),inner,inner+.216,-.486,sample(r,-.439,-.431),2,
                    (t-.492*(tau-2*u)/n,t+.492*(tau-2*u)/n))
    for side in (-1,1):
        for i in range(6):
            x=18.235+i*.268
            y=-sqrt(re*re-x*x)-.027
            for j in range(81):
                dy=(y-front+1.122)/81
                box(s,pick(r,keys),(x*side+.134*side,front-1.122+dy*(j+.5),-.455),
                    (.26,dy-.006,.062),bevel=.008)
    for i in range(32):
        x0=-w+i%2*.147
        for j in range(133):
            x=x0+.298*j+.148
            y=y0+.157*i+.08
            box(s,pick(r,keys),(x,y,-.46),(.293,.151,sample(r,.043,.055)),bevel=.005)
    finish(s,"setts",root)

# Assembly: rotunda
def rotunda(root):
    # A separate outer leaf permits the upper drum to be lifted off.
    # The cavity between it and the decorative inner order is represented
    # by a few dark ventilation reveals, rather than a habitable storey.
    s=skin()
    r=[781]
    thin=RO-.465
    annulus(s,"silt",26.87,RO,-.116,12.36,490,(.144,tau-.144))
    annulus(s,"bruno",28,28.186,.046,1.586,452,(.622,tau-.622))
    annulus(s,"caementa",27.926,28.258,1.513,1.786,452,(.616,tau-.616))
    # The lowest cornice does not run intact round the cylinder.
    for j in range(183):
        a=.649+(tau-1.293)*j/183
        k=sample(r,.044,.498)
        if 47<j<113 or j in (7,8,9,10,11,48,122,152,166,175): k=.056
        annulus(s,"fawn" if j%5 else "caementa",27.958,28.14+k,12.035,12.387,
                6,(a,a+.02734))
        annulus(s,"silt",27.872,28.202+k*.61,11.89,12.037,5,(a,a+.02728))
    finish(s,"drum-base",root)

    s=skin()
    annulus(s,"rose",26.614,RO-.119,12.346,21.95,512)
    annulus(s,"silt",27.28,thin,21.93,CROWN,512)
    annulus(s,"laterizio",23.298,27.465,22.01,CROWN,512)
    annulus(s,"silt",22.521,23.356,28.716,CROWN,512)
    # The two upper cornices and the bedding courses stepping down to
    # the visible ashlar brackets. Distinct stone profiles cast real shadows.
    for j,(h,rr) in enumerate(((22.03,27.941),(CROWN,27.689))):
        for key,y,w,b,t in (("silt",.008,.053,-1.199,-.976),("fawn",.007,.146,-.976,-.832),
                           ("tivoli",-.148,.358,-.842,-.717),("silt",-.113,.257,-.712,-.533),
                           ("caementa",-.724,.682,-.349,-.27),("tivoli",-.638,.806,-.27,-.106),
                           ("shell2",-.72,.929,-.102,.018),("lead2",-.83,.958,.018,.063)):
            annulus(s,key,rr+y,rr+w,h+b,h+t,512)
        if j:
            annulus(s,"caementa",21.174,28.643,h-.085,h+.085,512)
        for k in range(208):
            a=tau*k/208
            if j==0 and (k<22 or k>186 or k in (73,74,77,125,135,139,157)): continue
            if j and (k<22 or k>186): continue
            lo=len(s["v"])
            for z,o,t,w in ((-.976,.195,.082,.416),(-.934,.376,.115,.352),
                              (-.828,.481,.182,.32),(-.678,.617,.155,.335),
                              (-.547,.69,.165,.38),(-.411,.719,.108,.425)):
                box(s,pick(r,("tivoli","fawn","tivoli","shell2")),
                    (0,-rr-o*.5,h+z+t*.5),(w,o+.27,t),bevel=.024)
            relocate(s,lo,0,0,a)

    # Vent openings under the two bands of brick relieving arches.
    for i in range(16):
        a=i*tau/16
        w=.383 if i%2 else .477
        d=w/27.845
        v=pi/16
        annulus(s,"ochre",thin-.018,27.829,21.916,CROWN-.072,
                9,(a-v,a-d))
        annulus(s,"ochre",thin-.018,27.829,21.917,CROWN-.072,9,(a+d,a+v))
        lo=len(s["v"])
        rect(s,"ochre",-w-.008,-.284,21.917,w+.008,0,22.472)
        rect(s,"ochre",-w-.008,-.284,24.448,w+.008,0,31.102)
        rect(s,"shadow",-w-.007,-.036,22.427,w+.003,.041,24.456)
        for side in (-1,1):
            box(s,"shell2",(side*(w+.066),-.314,23.489),(.139,.107,1.854),bevel=.022)
        for z in (22.449,24.483):
            box(s,"shell2",(0,-.328,z),(2*w+.327,.159,.155),bevel=.017)
        for j in range(7):
            box(s,"groove",(w*(j-3)*.284,-.213,23.455),(.022,.034,2.003))
        for z in (22.874,23.672,24.192):
            box(s,"groove",(0,-.217,z),(w*2,.031,.031))
        curve_wall(s,lo,a,thin)
    finish(s,"drum-crown",root)

# Assembly: relievers
def relievers(root):
    # Traces of the double brick relieving arches in the exposed drum.
    s=skin()
    r=[71209]
    for level,spans,radius,rr,z in ((0,8,27.945,6.578,12.53),(1,16,27.947,5.478,14.922),
                                     (2,16,27.835,5.258,23.857)):
        for k in range(spans):
            a=tau*(k+(0 if level==0 else .5))/spans
            if a<.656 or a>tau-.656:continue
            lo=len(s["v"])
            ri=rr if level!=1 else rr*.863
            h=z+sample(r,-.13,.115)
            if level==1 and k%2: continue
            t0=(.006,.704,.381)[level]
            n=int(ri*(pi-2*t0)*8.61)
            for j in range(n):
                b=t0+(pi-2*t0)*j/n
                e=t0+(pi-2*t0)*(j+1)/n
                z0=h+ri*sin(b)
                # Faint arcs next to areas where the mortar has worn off.
                pick_tone=cos(4.5*b+.845*k)+.546*cos(b*12.41+.91*k)+sample(r,-.9,.6)
                if pick_tone<-.881 or z0+1.2>30.234: continue
                key=pick(r,("fawn","shell2","silt","ochre","ochre","fawn"))
                if level==1:key=pick(r,("silt","ochre","fawn"))
                if level==0 and pick_tone<.43:key="ochre"
                if level and pick_tone>.672:
                    key=pick(r,("tivoli","shell2","tivoli","fawn"))
                count=3 if not level else 2
                for course in range(count):
                    d=ri+course*.421
                    arch_band(s,key if course!=1 or j%3 else "silt",0,h,
                              d,d+.402,sample(r,-.036,-.017),.107,b,e-.0017,1)
            curve_wall(s,lo,a,radius)
    finish(s,"blind-arches",root)

    s=skin()
    # Individual eroded joints, batches of holes and patch bonding.
    for i in range(372):
        a=sample(r,.682,tau-.682)
        z=sample(r,.922,29.616)
        radius=28.063 if z<12 else 27.941 if z<22 else 27.831
        lo=len(s["v"])
        m="bruno" if i%3 else "fawn"
        n=int(sample(r,4,20))
        for j in range(n):
            dz=z+.092*(j-n/2)
            x=sample(r,-.682,.615)*sin(pi*j/n)
            if 11.67<dz<12.429 or 20.807<dz<22.456 or dz<1.87:continue
            if z>22 and abs(a*16/tau-round(a*16/tau))<.134:continue
            if sample(r)<.129:continue
            if sample(r)<.069:
                box(s,"pit",(x,-.018,dz),(.133,.033,.098))
            elif sample(r)<.439:
                box(s,m,(x,-.018,dz),(sample(r,.119,.558),.065,.037))
            else:
                box(s,"silt",(x,-.019,dz),(sample(r,.11,.476),.081,.074))
        curve_wall(s,lo,a,radius)
    for j in range(12):
        a=j*pi/6
        if not j: continue
        for i in range(9):
            z=2.366+2.179*i
            a1=a+.018*sin(i*1.122+j)
            box(s,"bruno",radial(a1,28.065 if z<12 else 27.943,z),(.124,.024,.122),a1)
    # Scraps of surviving render and long mineral stains interrupt
    # the abrupt boundary between the masonry lifts. Keep these
    # extremely close to, and embedded in, the curved brick surface.
    for i in range(463):
        a=sample(r,.701,tau-.702)
        lev=i%3
        radius=(28.06,27.941,27.829)[lev]
        z0,z1=((1.794,11.88),(12.341,20.722),(22.223,29.971))[lev]
        if lev==2 and abs(a*16/tau-round(a*16/tau))<.182:continue
        z=sample(r,z0+.179,z1-.031)
        length=min(sample(r,.47,3.977),z-z0+.001)
        if i%6==0:
            length=sample(r,1.601,4.876)
            z=z1
        if lev==1 and z>16.72: length*=.603
        m=pick(r,(("silt","brown-mortar","umber","brown-mortar"),
                  ("umber","silt","rose","ochre"),("umber","rose","rose","ochre"))[lev])
        w=sample(r,.067,.704)
        if i%13==0:w*=2.039
        if lev==2:w*=.63
        lo=len(s["v"])
        dx=0
        rows=[]
        for v in circle(0,1,16):
            dx+=sample(r,-.051,.051)
            h=z-length*v
            half=(sin(pi*v)**.297+.026)*w
            left=dx-half*sample(r,.64,1.216)
            right=dx+half*sample(r,.643,1.173)
            rows.append([(u,d,h) for u,d in ((left,.034),(right,.034),(right,-.008),(left,-.008))])
        loft(s,m,rows,caps=True,smooth=False)
        curve_wall(s,lo,a,radius+sample(r,-.0018,.0036))
    finish(s,"patches",root)

# Assembly: cella
def cella(root):
    a0=asin(4.67/RI)
    r=[2015]
    s=skin()
    for i in range(8):
        a=i*pi/4
        a1=a+a0
        a2=a+pi/4-a0
        annulus(s,"cipollino",RI,27.025,-.019,12.391,38,(a1,a2))
        # The eight large piers are separated by the portal and seven
        # true chapels. The four on the diagonal have splayed jambs.
        if i:
            lo=len(s["v"])
            x=4.67
            d=21.14
            if i%2:
                rect(s,"breccia",-5.422,-26.96,.001,5.422,-25.767,10.621)
                for j in (-1,1):
                    poly=[(j*u,-v) for u,v in ((4.65,d-.066),(6.601,d+.74),
                                 (6.619,26.739),(2.918,26.232))]
                    prism(s,"pavonazzo",poly[::(-j)],-.012,10.632)
                    for k in range(3):
                        depth=d+.824+k*1.501
                        u=x-.337*(depth-d)
                        box(s,"breccia" if k%2 else "antico",(j*u,-depth,4.491),
                             (.149,1.474,8.833),-j*.325,bevel=.017)
            else:
                def banding(key,ri,ro,b,t,n=66):
                    loft(s,key,[[(ra*cos(a),-d-ra*sin(a),z)
                        for ra,z in ((ri,b),(ro,b),(ro,t),(ri,t))]
                        for a in circle(0,pi,n)],smooth=False,caps=True)
                banding("breccia",x,5.626,-.019,13.079 if i==4 else 10.74)
                for v,h,w,m in ((.192,.216,.228,"antico"),(.422,.133,.156,"giallo"),
                        (2.322,.072,.101,"tivoli"),(7.236,.076,.045,"antico"),
                        (9.687,.214,.161,"giallo"),(10.046,.132,.182,"shell"),
                        (10.522,.144,.298,"carrara")):
                    banding(m,x-w,x+.164,v,v+h)
                for j in range(10):
                    b=.066+(pi-.132)*j/9
                    m="pavonazzo" if i==4 else "antico"
                    x0,z=(x-.092)*cos(b),(x-.092)*sin(b)
                    box(s,m,(x0,-d-z,5.133),(.346,.156,8.912),pi/2-b,bevel=.028)
                    for side in (-1,1):
                        box(s,"verde",(x0+side*.191*sin(b),-d-z+side*.191*cos(b),4.994),
                            (.039,.137,8.96),pi/2-b)
            if i!=4:
                rect(s,"shell2",-4.813,-26.977,10.631,4.813,-21.131,12.531)
                # Small, high reredos in the side chapels.
                width=2.881
                y=-25.713 if i%2 else -25.548
                rect(s,"verde",-width,y-.39,.247,width,y,8.93)
                rect(s,"imago",-2.107,y,.499,2.107,y+.135,7.953)
                for j in (-1,1):
                    box(s,"giallo",(j*2.364,y+.216,4.326),(.337,.31,7.57),bevel=.061)
                    box(s,"trim",(j*2.011,y+.2,4.606),(.044,.082,6.61))
                for z,w,t,m in ((.805,5.76,.625,"breccia"),(1.162,5.919,.168,"carrara"),
                              (1.359,5.71,.078,"rosso"),(7.946,5.921,.188,"tivoli"),
                              (8.198,6.029,.256,"giallo"),(8.389,6.026,.104,"shell")):
                    box(s,m,(0,y+.286,z),(w,.864,t),bevel=.021)
                for u in (-1.599,1.599):
                    drum(s,"trim",.135,1.344,2.464,20,(u,y+.446,0),.039)
                    drum(s,"ivory",.087,2.46,3.127,16,(u,y+.446,0))
                box(s,"trim",(0,y+.164,5.41),(.124,.106,3.39))
                box(s,"trim",(0,y+.162,6.128),(1.904,.15,.147))
            relocate(s,lo,0,0,a)
        else:
            # Deep rectangular vestibule opening onto the circular hall.
            for j in (-1,1):
                x=j*4.664
                box(s,"breccia",(x,-24.212,5.563),(.286,6.051,11.202))
                for k in range(3):
                    for l in range(2):
                        m="pavonazzo" if l%2 else "giallo"
                        box(s,m,(x-.17*j,-21.944-2.046*k,2.879+4.438*l),
                            (.167,1.942,4.272),bevel=.042)
                box(s,"carrara",(x,-23.929,11.642),(.823,5.939,1.221))
                box(s,"ivory",(x,-23.948,12.637),(1.17,6.086,.871))
    finish(s,"rotunda-piers",root)

    # Main wall revetments. The high frieze above the lower order keeps
    # the portal and apse open all the way up to their arch rings.
    s=skin()
    for k in range(8):
        a=k*pi/4
        b=a+pi/8
        for x in range(11):
            u,v=a+a0+x*.031582,a+a0+(x+1)*.031582
            for j,(lo,hi) in enumerate(((.146,.995),(1.042,2.263),(2.31,6.148),
                                         (6.19,8.24),(8.289,10.638))):
                key=pick(r,("breccia","breccia","cipollino","pavonazzo"))
                annulus(s,key,RI-.036,RI+.093,lo,hi,4,(u+.00021,v-.00021))
        for z,h,w,m in ((.093,.092,.17,"verde"),(.226,.236,.164,"antico"),
                  (1.007,.085,.065,"rosso"),(2.276,.066,.076,"giallo"),
                  (6.16,.129,.102,"antico"),(8.28,.131,.144,"giallo"),
                  (8.525,.094,.129,"verde"),(10.289,.249,.156,"pavonazzo")):
            annulus(s,m,RI-w-.032,RI+.06,z,z+h,40,(a+a0,a+pi/4-a0))
        for i in (-1,1):
            ang=b+.153*i
            lo=len(s["v"])
            box(s,"breccia",(0,-21.47,5.489),(.981,.376,10.246))
            for j in range(7):
                x=(j-3)*.13
                box(s,"giallo",(x,-21.272,4.979),(.073,.063,8.581),bevel=.026)
                box(s,"antico",(x+.063,-21.281,4.979),(.048,.011,8.546))
            for z,w,h in ((.167,1.36,.292),(.403,1.207,.233),(.594,1.171,.145),
                          (9.316,1.218,.177),(10.374,1.496,.319)):
                box(s,"carrara",(0,-21.413,z),(w,.731,h),bevel=.038)
            relocate(s,lo,0,0,ang)
    finish(s,"revetment",root)

# Assembly: transition
def transition(root):
    # The high connector recedes behind the pediment. A narrower upper
    # facade bears a second, shallower rake on the exposed brickwork.
    s=skin()
    r=[267]
    front=-30.502
    edge=15.367
    y0=-23.317
    rect(s,"silt",-edge,front,18.583,edge,y0,31.842)
    for level,(z,w,m) in enumerate(((21.233,.116,"silt"),(21.465,.403,"tivoli"),
                                     (22.013,.683,"shell2"),(22.191,.631,"lead"),
                                     (30.882,.111,"bruno"),(31.201,.281,"silt"),
                                     (31.797,.522,"laterizio"),(32.09,.576,"lead2"))):
        high=(21.47,21.687,22.19,22.286,31.196,31.299,32.099,32.23)[level]
        rect(s,m,-edge-w,front-w,z,edge+w,-23.142,high)
    for sign in (-1,1):
        side=sign*edge
        for y in (-29.04,-25.671):
            for z in (18.805,22.954):
                rect(s,"shadow",side-.041,y-.481,z,side+.041,y+.488,z+1.632)
                for k in range(7):
                    rect(s,"groove",side-.063,y-.406+k*.132,z,
                         side+.063,y-.376+k*.132,z+1.627)
                for v in (z-.094,z+1.639):
                    box(s,"shell2",(side,y,v),(.37,1.13,.181),bevel=.023)
                for v in (-.519,.519):
                    box(s,"shell2",(side,y+v,z+.813),(.266,.117,1.827),bevel=.021)
        for j in range(13):
            y=front+.042+j*.677
            for z,m in ((21.595,"tivoli"),(31.232,"fawn")):
                box(s,m,(side+.227*sign,y,z+.19),(.645,.268,.412),bevel=.048)
                box(s,"tivoli",(side+.253*sign,y,z+.452),(.792,.289,.112),bevel=.027)
    for j in range(45):
        x=(j-22)*.694
        box(s,"fawn",(x,front-.167,31.528),(.254,.661,.452),bevel=.037)
        box(s,"tivoli",(x,front-.219,31.739),(.309,.782,.133),bevel=.026)
    for side in (-1,1):
        for i in range(21):
            a=(20-i)*pi/21
            arch_band(s,"rose" if i%3 else "laterizio",side*11.767,21.811,2.413,2.91,
                      front-.052,front+.155,a,a+pi/21-.007,3)
        for z,depth,h,m in ((21.497,.022,.451,"bruno"),(21.913,.14,.251,"tivoli"),
                            (22.11,.268,.123,"lead")):
            beam(s,m,(0,front-depth,6.39+z),(15.872*side,front-depth,z),.84,h)
        for j in range(22):
            x=side*(.398+j*.712)
            z=27.686-abs(x)*.402
            box(s,"fawn",(x,front-.223,z),(.301,.698,.382),bevel=.039)
    # Apply flat lead sheets only to the portion outside the circular wall.
    for i in range(37):
        x=(i-18)*.825
        y=-sqrt(27.9**2-x*x)+.243
        rect(s,"lead" if i%4 else "lead2",x-.41,front+.161,31.938,x+.409,y,32.16)
        rect(s,"seam",x-.424,front+.128,32.13,x-.403,y,32.219)
    finish(s,"intermediate",root)

    s=skin()
    # Pockets at the ends of the aisles have actual curved backs.
    # The southern wall of this block is buried in the rotunda.
    for side in (-1,1):
        for a,b in ((5.786,8.523),(14.503,16.996)):
            x1,x2=sorted((a*side,b*side))
            rect(s,"shell2",x1,TRANSIT,-.038,x2,-22.256,14.263)
        x=side*11.511
        rect(s,"fawn",x-3.067,TRANSIT+2.986,-.084,x+3.067,-24.615,14.235)
        # Four side surfaces behind and flanking the bronze door.
        x1,x2=sorted((4.117*side,5.855*side))
        rect(s,"shell",x1,-29.196,-.047,x2,-22.065,13.684)
        pendentive(s,"shell",x,9.857,3.013,TRANSIT,TRANSIT+3.149,14.519)
        annulus0=[[(x+t*cos(a),TRANSIT+t*sin(a),z) for t,z in
                   ((3.003,-.009),(3.276,-.009),(3.276,9.996),(3.003,9.996))]
                   for a in circle(pi,0,64)]
        loft(s,"fawn",annulus0,smooth=False,caps=True)
        for j in range(8):
            a=pi*j/8
            path=[(x+2.986*cos(t),TRANSIT+2.986*sin(t),9.945) for t in circle(a,a+pi/8,9)]
            taper(s,"tivoli",path,.113,.114,8)
        rows=[]
        for t in circle(.003,pi/2-.0001,33):
            rows.append([(x+3.033*cos(a)*cos(t),TRANSIT+3.033*sin(a)*cos(t),
                          9.802+3.036*sin(t)) for a in circle(pi,0,64)])
        loft(s,"shell2",rows,closed=False)
        for ri,ro in ((3.005,3.176),(3.192,3.326)):
            arch_band(s,"ivory",x,9.851,ri,ro,TRANSIT-.13,TRANSIT+.513,n=60)
        for sign in (-1,1):
            box(s,"shell",(x+sign*3.121,TRANSIT-.035,4.942),(.316,.183,9.923),bevel=.028)
        for i in range(10):
            y=TRANSIT+.524+1.134*i
            x=side*16.998
            for j in range(6):
                if j==0 or j==5 or i in (0,9):
                    box(s,pick(r,("ivory","shell2","shell","fawn")),(x,y,1.219+2.351*j),
                        (.079,1.117,2.33),bevel=.021)
                elif sample(r)<.289:
                    rect(s,"silt",x-.057,y-.419,1.209+2.351*j,x+.057,y+.536,1.609+2.351*j)
        for y in (-33.349,-28.801,-23.766):
            rect(s,"tivoli",side*17.017-.176,y-.701,.009,side*17.017+.174,y+.701,14.352)
            for j in range(8):
                if y==-28.801 and side<0 and j>2: continue
                x=side*17.198
                rod(s,"shell",(x,y+(j-3.5)*.168,1.441),
                              (x,y+(j-3.5)*.168,12.73),.043,10)
            for z,h in ((.035,.821),(1,.263),(12.63,1.34),(14,.211)):
                box(s,"ivory",(17.263*side,y,z+h*.5),(.338,1.714,h),bevel=.041)
        for x in (6.995*side,16.015*side):
            rect(s,"shell",x-.824,TRANSIT-.612,.018,x+.824,TRANSIT+.58,12.82)
            for j in range(9):
                dx=(j-4)*.172
                rod(s,"ivory",(x+dx,TRANSIT-.63,.768),(x+dx,TRANSIT-.63,12.551),.045,11)
            for z,w,h in ((.077,2.067,.41),(.48,1.819,.271),(12.43,1.74,.121)):
                box(s,"tivoli",(x,TRANSIT,z),(w,1.85,h),bevel=.027)
    finish(s,"porch-wall",root)

# Assembly: portal
def portal(root):
    s=skin()
    y=-28.658
    r=[234]
    rect(s,"fawn",-5.982,y-.357,11.76,5.982,y+2.046,19.19)
    for side in (-1,1):
        x0,x1=sorted((3.099*side,6.064*side))
        rect(s,"shell",x0,y-.419,.007,x1,y+1.531,12.706)
        # Antique frame and a smaller bronze portal set into it.
        for i,(x,d,b,m) in enumerate(((3.146,.052,.644,"bronze"),(3.211,.077,.544,"shell2"),
                (3.337,.176,.583,"ivory"),(3.476,.111,.646,"shell"),(3.59,.116,.721,"ivory"),
                (3.684,.047,.738,"shell2"),(3.756,.108,.806,"ivory"))):
            box(s,m,(side*x,y-b+.298,5.708),(d,.639,11.415+i*.129),bevel=.014)
        for z,h,w in ((.056,.793,1.855),(1.143,.96,1.507),(3.492,2.893,1.611),
                      (6.998,3.726,1.653),(9.703,1.288,1.437),(11.264,1.361,1.816)):
            x=4.816*side
            for n in range(3):
                key="tivoli" if n!=1 else "calx"
                box(s,key,(x,y-.442-n*.03,z),(w-.117*n,.182,h-.113*n),bevel=.05)
            if h<1.6 and z>2:
                for i in range(13):
                    t=i*tau/13
                    oval(s,"shell",(x+.469*sin(t),y-.575,z+.363*cos(t)),(.091,.112,.085),10,6)
        # Fluted bronze jambs flank the clear opening.
        x=2.692*side
        box(s,"bronze",(x,y,3.766),(.927,1.124,7.533),bevel=.033)
        for j in range(8):
            d=(j-3.5)*.104
            box(s,"aeneus",(x+d,y-.572,3.736),(.031,.044,6.473),bevel=.013)
        for z,w,h in ((.118,.972,.224),(.247,1.06,.143),(.368,.964,.081),(.43,.914,.071),
                     (7.018,.947,.093),(7.162,.965,.199),(7.321,1.082,.133),(7.435,1.148,.091)):
            box(s,"bronze",(x,y,z),(w,1.286,h),bevel=.027)
    for z,w,d,h,m in ((7.718,6.361,1.246,.373,"bronze"),(7.952,6.433,1.406,.111,"aeneus"),
                      (8.126,6.339,1.208,.391,"bronze"),(8.38,6.424,1.339,.137,"aeneus"),
                      (8.509,6.345,1.191,.127,"bronze"),(11.299,6.32,1.374,.17,"bronze"),
                      (11.488,6.601,1.519,.205,"shell2"),(11.659,6.916,1.622,.146,"ivory"),
                      (11.88,7.352,1.644,.286,"shell"),(12.096,7.734,1.707,.163,"ivory"),
                      (12.37,7.944,1.793,.203,"shell2"),(12.557,8.256,1.93,.175,"tivoli"),
                      (12.734,8.362,2.161,.225,"shell")):
        box(s,m,(0,y,z),(w,d,h),bevel=.025)
    for i in range(31):
        box(s,"tivoli",((i-15)*.251,y-.934,12.22),(.157,.205,.159),bevel=.016)
    # Six pierced panels. Rods stop at the vertical transoms.
    for i in range(7):
        box(s,"verdigris",((i-3)*.849,y-.157,9.881),(.16,.31,2.73),bevel=.027)
    for j in range(6):
        x=(j-2.5)*.849
        for side in (-1,1):
            for i in range(31):
                z=7.812+i*.132
                a,b=max(0,8.552-z),min(.699,11.231-z)
                if b-a<.029:continue
                p,q=[(x+side*(-.35+u),y-.016*side,z+u) for u in (a,b)]
                rod(s,"verdigris",p,q,.024,7)
        for i in range(6):
            for l in range(17):
                x0=x-.286+i*.116
                z=8.691+l*.132
                oval(s,"nail",(x0,y-.031,z),(.019,.022,.019),6,3)
    # The bronze grille is set behind a deeper rectangular fascia.
    for j in (-1,1):
        box(s,"bronze",(j*2.891,y-.104,9.882),(.444,.852,2.792),bevel=.031)
        for i in range(4):
            x=j*(2.613+.119*i)
            box(s,"aeneus",(x,y-.471-.034*i,9.881),(.087,.23,2.691),bevel=.022)
    for i in range(4):
        z=11.051+.087*i
        box(s,"bronze" if i%2 else "aeneus",(0,y-.267,z),(5.624,.291+.085*i,.111),bevel=.019)
    box(s,"bronze",(0,y-.066,10.999),(5.447,.437,.156),bevel=.019)
    for i,(x0,y0,z0) in enumerate(s["v"]):
        # Surveyed leaf height stays fixed. The levels above come from
        # fitting the mitres, fascia, dentils and top drip to the portal.
        u=min(1,max(0,(z0-7.53)/1.03))
        v=min(1,max(0,(z0-11.36)/1.49))
        s["v"][i]=(x0,y0,z0+.347*u+.757*v)
    finish(s,"bronze-grille",root)
    for side in (-1,1):
        s=skin()
        # Hinges remain separate editable origins so the door leaves
        # can be swung in the source scene.
        w=2.225
        box(s,"bronze",(w/2,0,3.765),(w,.123,7.53),bevel=.043)
        for x in (.095,w-.094):
            box(s,"aeneus",(x,0,3.781),(.182,.211,7.413),bevel=.022)
        for z in (.153,3.809,7.391):
            box(s,"bronze",(w/2,0,z),(w,.25,.229),bevel=.039)
        for face in (-1,1):
            for j in (0,1):
                z=1.988+3.611*j
                for i,m in enumerate(("aeneus","bronze","aeneus","bronze","aeneus")):
                    box(s,m,(w/2,face*(.05+.023*i),z),(1.843-.155*i,.089,3.455-.153*i),bevel=.026)
                for i in range(13):
                    for x in (.276,w-.277):
                        oval(s,"nail",(x,face*.127,z-1.529+i*.253),(.032,.047,.031),8,4)
            x=w-.51
            oval(s,"bronze",(x,face*.219,2.388),(.177,.16,.188),10,7)
            taper(s,"nail",[(x+.197*cos(t),face*.364,2.269+.201*sin(t)) for t in circle(0,tau,42)],.027,.027,10)
        finish(s,"bronze-door",root,(side*2.225,y+.133,.001),pi/2+.173*side)

# Assembly: festoons
def festoons(root):
    # Pilaster scrolls, inset panels and swags at the sides of the
    # bronze door. Small secondary lettering is not transcribed.
    s=skin()
    for j in (-1,1):
        x=4.827*j
        y=-29.259
        for z,w,h in ((1.946,1.817,2.504),(4.853,1.668,1.883),(7.793,1.523,2.725),
                       (9.683,1.761,.853),(11.063,1.719,.646)):
            for l in range(3):
                a=w-.081*l
                b=h-.102*l
                k="tivoli" if l==1 else "shell"
                for sign in (-1,1):
                    box(s,k,(x+sign*a*.5,y-.024*l,z),(.061,.196,.02+b),bevel=.009)
                    box(s,k,(x,y-.024*l,z+sign*b*.5),(a+.081,.192,.069),bevel=.009)
            rect(s,"shell2",x-w/2+.135,y-.091,z-h/2+.146,x+w/2-.135,y-.076,z+h/2-.148)
        for side in (-1,1):
            for z,sign in ((6.677,1),(8.477,-1)):
                pts=[]
                for t in circle(-pi*.57,pi*2.63,49):
                    f=.194-.019*t
                    pts.append((x+side*(.539+f*sin(t)),y-.146,z+sign*f*cos(t)))
                taper(s,"ivory",pts,.037,.011,9)
            taper(s,"tivoli",[(x+.525*side,y-.134,6.686),(x+.536*side,y-.129,8.433)],.041,.033,9)
        for z in (3.437,5.991,9.537,10.679):
            y0=y-.143
            path=[(x+.633*t,y0,z+.308*t*t) for t in circle(-1,1,24)]
            taper(s,"ivory",path,.051,.057,8)
            for i,(x0,yy,h) in enumerate(path):
                d=.068+.046*sin(i*pi/24)
                oval(s,"breccia",(x0,yy-.048,h),(.052,.076,d),8,6)
                oval(s,"tivoli",(x0,yy-.095,h+.061),(.036,.043,.045),8,4)
        for z,w in ((.178,1.852),(.306,1.821),(.482,1.808),(.626,1.748),
                    (3.312,1.809),(6.279,1.723),(9.178,1.734),(10.153,1.778)):
            box(s,"tivoli",(x,y-.1,z),(w,.292,.091),bevel=.017)
        for z in (5.718,8.912):
            oval(s,"fawn",(x,y-.245,z),(.163,.121,.251),21,11)
            for i in range(16):
                a=tau*i/16
                oval(s,"tivoli",(x+.192*cos(a),y-.217,z+.239*sin(a)),
                    (.039,.064,.063),8,5)
    for i,(x,y0,z) in enumerate(s["v"]):
        s["v"][i]=(x,y0,z*(1+.129*min(1.,(12.4-z)/2.)))
    finish(s,"portal-carving",root)

# Assembly: niches
def niches(root):
    # Restrained, low-relief studies of the draped silhouettes. Hands
    # and faces, particularly, are suggestions at architectural scale.
    # In the side frames retain a simple ornament and plain background.
    for variant in (0,1):
        s=skin()
        y=-20.827
        m="ivory"
        def p(x,t,z):
            return (x,y+t,z)
        sign=1 if variant else -1
        for j in (-1,1):
            oval(s,"shell",p(.276*j,.071,2.241),(.131,.219,.099),13,7)
        profile=[(2.219,.006,.488,.271),(2.284,-.081,.52,.289),(2.611,-.028,.479,.284),
             (3.076,.132,.445,.316),(3.559,.091,.46,.37),(4.012,-.033,.427,.306),
             (4.309,-.087,.367,.312),(4.471,-.092,.402,.324),
             (4.882,-.053,.517,.299),(5.141,-.069,.553,.282),
             (5.325,-.038,.336,.247),(5.431,.019,.205,.172)]
        rows=[]
        for h,x,w,d in curve(profile,5):
            row=[]
            for i in range(104):
                a=tau*i/104
                dr=.034*sin(15*a+.87*h+1.31*cos(h*2+a))+.013*cos(a*27+3*h)
                row.append(p(x*sign+(w+dr)*cos(a),.066+(d+dr)*sin(a),h))
            rows.append(row)
        loft(s,m,rows,caps=True)
        # Diagonal folds of a stola or mantle.
        for j in range(6):
            path=[]
            for i in range(20):
                t=i/19
                path.append(p((-.41+.763*t-.115*cos(pi*.94*t))*sign,
                            .101+.263*sin(t*pi),3.976+.188*j+.453*t-.362*sin(pi*t)))
            taper(s,"shell",path,.075,.029,9)
        taper(s,m,[p(.027,.064,5.275),p(.021,.036,5.709)],.174,.166,18)
        oval(s,m,p(.038,.107,5.662),(.213,.204,.281),32,18,.02)
        oval(s,"shell",p(.025,.034,5.799),(.246,.203,.229),24,13,.073)
        for j in range(22):
            a=tau*j/22
            oval(s,"breccia",p(.021+.211*cos(a),.046+.146*sin(a),
                 5.774+.075*sin(3*a)+.052*sin(a)),(.061,.078,.074),9,6,.16)
        oval(s,m,p(.083*sign,.279,5.634),(.036,.039,.059),9,6)
        for j in (-1,1):
            oval(s,"shell",p(sign*.069+j*.069,.278,5.699),(.061,.019,.021),9,5)
        for j in (-1,1):
            if j==1 and variant:
                path=[p(.403,.047,5.113),p(.681,.212,4.981),
                      p(.862,.307,5.118),p(.97,.302,5.442)]
            elif j==sign:
                path=[p(.414*j,.093,5.089),p(.551*j,.183,4.695),
                      p(.643*j,.267,4.502),p(.409*j,.452,4.269)]
            else:
                path=[p(j*.429,.026,5.108),p(j*.596,.114,4.765),
                      p(j*.533,.232,4.446),p(j*.128,.383,4.697)]
            taper(s,"shell",curve(path,5),.198,.09,15)
            oval(s,m,path[-1],(.089,.086,.163),14,9,.023)
        src=None
        for i in ((0,4) if not variant else (3,7)):
            a=edic_angle(i)
            if src is None:src=finish(s,"drapery",root,origin,a)
            else:repeat(src,root,origin,a)

    s=skin()
    for j in range(3):
        path=[((.771-.059*j)*cos(t),-21.119,4.671+(1.723-.127*j)*sin(t))
              for t in circle(0,tau,76)]
        taper(s,"nail" if j==1 else "trim",path,.036,.042,7)
    for i in range(33):
        a=tau*i/33
        oval(s,"trim",(.722*cos(a),-21.077,4.671+1.621*sin(a)),
             (.046,.051,.046),8,4)
    box(s,"trim",(0,-21.095,4.54),(.087,.072,2.068),bevel=.01)
    box(s,"trim",(0,-21.095,4.873),(.922,.068,.086),bevel=.012)
    for i in (1,2,5,6):
        a=edic_angle(i)
        if i==1:src=finish(s,"frame-ornament",root,origin,a)
        else:repeat(src,root,origin,a)

# Assembly: antechamber
def antechamber(root):
    s=skin()
    # Five coffered soffits, just before the opening in the drum.
    rect(s,"shell2",-6.228,TRANSIT-.081,14.482,6.228,-27.21,19.79)
    for i in range(5):
        x=(i-2)*2.293
        y=-31.425
        for step in range(3):
            a=1.113-.186*step
            b=2.191-.232*step
            z=14.112+.119*step
            for sign in (-1,1):
                box(s,"tivoli",(x+sign*a,y,z),(.167,2*b+.105,.163),bevel=.02)
                box(s,"ivory",(x,y+sign*b,z), (2*a+.077,.171,.132),bevel=.021)
        box(s,"shell",(x,y,14.512),(2.225,4.39,.126))
    rect(s,"tivoli",-15.36,-30.672,17.416,15.36,-27.29,19.017)
    for side in (-1,1):
        x=side*5.801
        for z,h,m in ((.277,.506,"shell"),(1.43,1.771,"shell2"),
                      (3.331,1.926,"ivory"),(5.142,1.681,"shell2"),
                      (7.056,2.083,"shell"),(9.283,2.282,"ivory"),
                      (11.46,2.024,"shell2"),(13,1.053,"shell")):
            box(s,m,(x,-31.464,z),(.184,4.504,h),bevel=.031)
            for j in range(3):
                box(s,"tivoli" if j!=1 else "shell",(x-side*(.092+j*.01),-31.459,z),
                     (.062,3.935-.247*j,max(.1,h-.183-.136*j)),bevel=.021)
        for z,h,d in ((.193,.342,.469),(2.28,.116,.295),(8.193,.179,.247),
                      (12.47,.302,.318),(13.013,.465,.354),(13.796,.413,.677)):
            box(s,"tivoli",(x-side*.123,-31.497,z),(d,4.523,h),bevel=.032)
    finish(s,"anteroom",root)

# Assembly: main_arch
def main_arch(root):
    s=skin()
    a0=asin(4.67/RI)
    for i in (0,1):
        arc=(i*pi+a0,(i+1)*pi-a0)
        for z,h,w,m in ((10.617,.192,.514,"shell"),(10.804,.329,.39,"pavonazzo"),
                (11.13,.163,.461,"ivory"),(11.291,.087,.577,"breccia"),
                (11.365,.713,.322,"antico"),(12.073,.083,.491,"verde"),
                (12.152,.176,.549,"giallo"),(12.327,.361,.422,"shell2"),
                (12.685,.175,.789,"ivory"),(12.852,.181,.99,"carrara"),
                (13.026,.073,1.134,"breccia")):
            annulus(s,m,RI-w,RI+.563,z,z+h,256,arc)
        annulus(s,"pavonazzo",RI+.013,26.79,12.332,13.131,256,arc)
        for j in range(155):
            a=i*pi+a0+(pi-2*a0)*(j+.5)/155
            box(s,"carrara",radial(a,21.041,12.553),(.202,.496,.287),a,.017)
        for j in range(115):
            a=i*pi+a0+(pi-2*a0)*(j+.5)/115
            annulus(s,"rosso" if j%7 else "pavonazzo",21.297,21.381,11.417,12.021,
                    3,(a-.01143,a+.01143))
        for side in (-1,1):
            a=i*pi+a0 if side<0 else (i+1)*pi-a0
            for z,x,w,h,m in ((10.723,1.726,1.733,.198,"giallo"),
                         (11.005,1.627,1.583,.397,"pavonazzo"),
                         (11.699,1.444,1.37,.904,"antico"),
                         (12.301,1.521,1.416,.292,"ivory"),
                         (12.698,1.777,1.821,.136,"giallo"),
                         (12.954,1.99,2.12,.412,"carrara")):
                p=radial(a,21.394,z,-side*.116)
                box(s,m,p,(x,w,h),a,.029)
    finish(s,"main-order",root)

    s=skin()
    # Tall axial bays are open to the spring of the apse and portal arches.
    for i in (0,1):
        a=i*pi
        lo=len(s["v"])
        pendentive(s,"breccia",0,13.047,4.665,-27.247,-21.086,22.024,68)
        for side in (-1,1):
            box(s,"giallo",(side*5.318,-24.338,17.523),(1.361,5.677,9.038))
        for key,r1,r2,y0,y1 in (("carrara",4.507,4.739,-21.589,-20.73),
                                  ("giallo",4.713,4.911,-21.476,-20.858),
                                  ("pavonazzo",4.894,5.078,-21.408,-20.94),
                                  ("verde",5.069,5.191,-21.387,-21.011)):
            arch_band(s,key,0,13.039,r1,r2,y0,y1,n=80)
        for j in range(37):
            b=j*pi/37
            arch_band(s,"breccia" if j%6 else "giallo",0,13.039,4.614,4.892,
                      -21.036,-20.699,b,b+pi/37-.002,5)
        if not i:
            for j in range(10):
                t=pi*(j+.5)/10
                x=4.594*cos(t)
                z=13.047+4.594*sin(t)
                for y in (-21.821,-23.546,-25.268,-26.754):
                    beam(s,"shell",(x-.593*sin(t),y,z+.593*cos(t)),
                             (x+.593*sin(t),y,z-.593*cos(t)),1.419,.162)
        relocate(s,lo,0,0,a)
    finish(s,"portal-arches",root)

    s=skin()
    # Recessed conch with octagonal gilded compartments. A local pair of
    # tangents lays each medallion flat against the curved intrados.
    def shell(a,t,r=4.664):
        return (r*cos(t)*cos(a),-21.139-r*cos(t)*sin(a),13.027+r*sin(t))
    rows=[[shell(a,t) for a in circle(0,pi,96)] for t in circle(0,pi/2-.0002,41)]
    loft(s,"giallo",rows,False,True)
    for j in range(5):
        for i in range((9,8,7,5,3)[j]):
            n=(9,8,7,5,3)[j]
            a=(i+.5)*pi/n
            t=(.197,.473,.763,1.04,1.319)[j]
            def motif(u,v,inset):
                return shell(a+u/(4.66*cos(t)),t+v/4.66,4.658-inset)
            for radius,w,key in ((.631,.013,"trim"),(.527,.054,"verde"),
                                  (.443,.041,"antico"),(.274,.034,"trim")):
                pts=[motif(radius*cos(b),radius*sin(b),.036) for b in circle(pi/8,pi/8+tau,8)]
                taper(s,key,pts,w,w,7)
            for b in range(6):
                phi=b*pi/3
                q=motif(.205*cos(phi),.204*sin(phi),.053)
                oval(s,"breccia",q,(.064,.067,.064),7,4)
            oval(s,"trim",motif(0,0,.032),(.139,.136,.131),12,6)
    oval(s,"trim",shell(pi/2,pi/2),(.589,.566,.119),28,6)
    for z,h,w,key in ((10.635,.53,.402,"pavonazzo"),(11.222,.204,.325,"carrara"),
                   (11.439,.698,.26,"rosso"),(12.16,.225,.436,"tivoli"),
                   (12.396,.178,.564,"breccia"),(12.613,.438,.74,"carrara")):
        rows=[[(r*cos(a),-21.139-r*sin(a),t) for r,t in
                ((4.67-w,z),(4.764,z),(4.764,z+h),(4.67-w,z+h))] for a in circle(0,pi,96)]
        loft(s,key,rows,smooth=False,caps=True)
    finish(s,"conch",root,origin,pi)

# Assembly: coffers
def coffers(root):
    # Radial cells. Each reveals four ledges receding into the concrete.
    # The last course has a shorter reveal. Thin bevels catch skylight
    # at the corners. The backing follows a shallower curve than the ribs.
    s=skin()
    grids=(.0419,.2581,.466,.656,.834,.998)
    def shell(a,t,d=0):
        r=SPHERE+d
        return radial(a,r*cos(t),ORIGIN+r*sin(t))
    def patch(s,m,a,b,c,d,w,h,depth=0):
        rows=[]
        for t in circle(c,d,h):
            rows.append([shell(q,t,depth) for q in circle(b,a,w)])
        loft(s,m,rows,False,True)

    for i in range(5):
        m="coffer" if i in (1,2,4) else "plaster"
        c,d=grids[i],grids[i+1]
        a,b=-SECTOR/2,SECTOR/2
        n=12
        dy=(d-c)*(.079+.002*i)
        x=b*(.835-.016*i)
        low,high=c+dy,d-dy
        patch(s,m,a,-x,c,d,3,14)
        patch(s,m,x,b,c,d,3,14)
        patch(s,m,-x,x,c,low,n,3)
        patch(s,m,-x,x,high,d,n,3)
        def edge(x,lo,hi,depth):
            points=[shell(q,lo,depth) for q in circle(x,-x,n)[:-1]]
            points.extend(shell(-x,j,depth) for j in circle(lo,hi,n)[:-1])
            points.extend(shell(q,hi,depth) for q in circle(-x,x,n)[:-1])
            points.extend(shell(x,j,depth) for j in circle(hi,lo,n)[:-1])
            return points
        rr=edge(x,low,high,0)
        depth=0
        span=high-low
        width=x
        count=3 if i==4 else 4
        for j in range(count):
            for waist,side,top,recess in ((.012,.004,.004,.008),(.027,.006,.001,.17),
                                           (.01,.008,.002,.012),(.079,.069,.025,.002)):
                x-=waist*width
                low+=side*span
                high-=top*span
                depth+=recess*(1.09-.093*i)
                nxt=edge(x,low,high,depth)
                loft(s,"lining" if recess>.1 else m,[rr,nxt],True,False)
                rr=nxt
        patch(s,"lining",-x,x,low,high,n,n,depth)
    patch(s,"plaster",-.5*SECTOR,.5*SECTOR,asin((SPRING-.04-ORIGIN)/SPHERE),grids[0],24,4)
    src=finish(s,"coffers",root)
    for j in range(1,28):
        repeat(src,root,origin,j*SECTOR)

    s=skin()
    # Above the coffers a small depression develops north and south.
    # This is a smooth approximation to the surveyed departure, not point data.
    rows=[]
    for t in circle(grids[-1],acos(EYE/SPHERE),64):
        row=[]
        for i in range(448):
            a=-i*tau/448
            x,y,z=shell(a,t)
            sag=(.172-.035*cos(a))*cos(a)**4*abs(sin(pi*(t-grids[-1])/(acos(EYE/SPHERE)-grids[-1])))**1.1
            row.append((x,y,z-sag))
        rows.append(row)
    loft(s,"plaster",rows,smooth=True)
    end=ORIGIN+sqrt(SPHERE**2-EYE**2)
    # Thick oculus, circular bronze rebate and the lead return on the roof.
    turn(s,"lining",[(EYE,44.618),(EYE,end)],448)
    for z,w,h,key in ((end,.084,.128,"ivory"),(end+.132,.118,.149,"shell"),
                      (end+.31,.071,.107,"shell2"),(44.041,.078,.127,"shell2"),
                      (44.177,.086,.097,"bronze"),(44.426,.091,.177,"verdigris")):
        annulus(s,key,EYE,EYE+w,z,z+h,448)
    annulus(s,"verdigris",EYE,4.836,44.598,44.72,448)
    for j in range(84):
        a=j*tau/84
        annulus(s,"aeneus" if j%4==0 else "bronze",4.426,4.779,
                44.634,44.768,6,(a+.0009,a+.0739))
        p=radial(a+.037,4.601,0)
        drum(s,"nail",.022,44.762,44.792,10,p)
    for z,w in ((44.620,.02),(44.69,.029),(44.742,.026)):
        ring(s,"bronze",4.439,z,w,448,7)
    finish(s,"oculus",root)

# Assembly: roof
def roof(root):
    s=skin()
    # Closed shell behind joints in the stepped cladding.
    turn(s,"seam",[(25.011,31.21),(25.011,33.329),(17.854,38.121)]+
         [(r,lead_z(r)-.118) for r in circle(17.442,4.54,60)],336)
    annulus(s,"laterizio",21.312,25.208,31.21,33.414,336)
    for z,r,h,key in ((31.43,25.344,.212,"bruno"),(33.124,25.327,.101,"silt"),
                      (33.227,25.452,.139,"tivoli"),(33.362,25.536,.083,"lead2")):
        annulus(s,key,r-.592,r,z,z+h,336)
    finish(s,"upper-knee",root)

    # A sector of six upstands and seven runs. Seams catch light across the
    # curved riser. Drainage folds and angles are softened at the transitions.
    r=[2277]
    for group in range(4):
        s=skin()
        sector=tau/112
        for j,(out,z) in enumerate(SHELVES):
            inner,high=SHELVES[j+1] if j<6 else (16.892,lead_z(16.892))
            prof=[(out+.013,z-.082),(out+.004,z-.026),(out-.037,z),
                  (inner+.147,high-.696),(inner+.048,high-.621),
                  (inner+.017,high-.569),(inner+.008,high-.122),
                  (inner-.017,high-.056),(inner-.072,high)]
            m=pick(r,("lead","lead2","lead3","lead3","lead4"))
            turn(s,m,prof,5,arc=(0,sector))
            taper(s,"seam",[radial(.0004+j*.00018,x,y+.011) for x,y in prof],.017,.018,7)
            for i in (1,2,3):
                a=sector*i/4
                p=radial(a,inner+.032,high-.534)
                q=radial(a,inner+.033,high-.104)
                rod(s,"lead3",p,q,.007,5)
            rim=[radial(a,inner-.043,high-.011) for a in circle(0,sector,6)]
            taper(s,"lead3",rim,.031,.031,7)
        # Weatherproof lead courses taper in plan towards the collar.
        for j in range(10):
            r0,r1=16.981-1.233*j,16.969-1.233*(j+1)
            m=pick(r,("lead","lead","lead3","lead3","lead4","lead2","lead"))
            rows=[(r0,lead_z(r0)-.026),(r0+.008,lead_z(r0)-.009)]
            rows.extend((rr,lead_z(rr)) for rr in circle(r0,r1,6))
            turn(s,m,rows,6,arc=(0,sector))
            points=[radial(0,x,z+.01) for x,z in rows[1:]]
            taper(s,"seam",points,.024,.022,8)
            for k in (0,1):
                z=lead_z(r1+.12)
                oval(s,"lead4",radial(sector*(.09+.82*k),r1+.12,z+.002),
                     (.024,.028,.017),9,5)
            if j<5:
                taper(s,"lead2",[radial(sector*.5,x,z+.004) for x,z in rows[2:]],
                    .01,.012,6)
        src=finish(s,"lead-skin",root,origin,group*sector)
        for j in range(1,28):
            repeat(src,root,origin,sector*(group+4*j))
    s=skin()
    annulus(s,"lead3",4.49,4.816,44.447,44.592,448)
    for mark in range(64):
        a=tau*mark/64
        box(s,"bronze",radial(a,4.693,44.601),(.14,.499,.088),a)
    finish(s,"cap-flashing",root)

# Assembly: stairs
def stairs(root):
    # Two sets of access stairs meet each quadrant. Some have a close
    # iron safety rail from the top of the stepped rings to the oculus.
    s=skin()
    for i in range(4):
        a=pi/4+i*pi/2
        lo=len(s["v"])
        points=[]
        w=.81
        for j,(r,z) in enumerate(SHELVES):
            b,h=SHELVES[j+1] if j<6 else (16.886,lead_z(16.886))
            mid=b+.364
            for x,y,t in ((r,mid,z+.229),(mid,b-.073,h+.069)):
                if x<y: continue
                rect(s,"lead2",-w*.5,-x,t-.384,w*.5,-y+.01,t,.018)
                rect(s,"lead3",-w*.5,-x-.006,t-.049,w*.5,-y,t+.008,.013)
                points.append((-.403,-x,t))
        for j in range(30):
            outer=16.986-j*.405
            z=lead_z(outer-.405)+.074
            rect(s,"lead3" if j%4 else "lead4",-.405,-outer,z-.315,.405,-outer+.421,z,.016)
            rect(s,"lead2",-.406,-outer-.004,z-.029,.404,-outer+.418,z+.02,.011)
            for side in (-1,1):
                rect(s,"seam",.4*side-.026,-outer,z-.364,.4*side+.026,-outer+.436,z+.053)
            if not j%3 or j==29:
                points.append((-.414,-outer+.17,z))
        if i%2==1:
            top=[]
            for x,y,z in points[14:]:
                rod(s,"groove",(x,y,z-.212),(x,y,z+.788),.016,9)
                box(s,"seam",(x,y,z-.066),(.118,.153,.08),bevel=.012)
                top.append((x,y,z+.787))
            taper(s,"groove",top,.019,.019,9)
        relocate(s,lo,0,0,a)
    finish(s,"cupola-stair",root)

# Assembly: shafts
def shafts(root):
    r=[33]
    stone=skin()
    turnbase(stone,"shell")
    base=None
    for i,j,x,y in portico_points():
        at=(x,y,.002)
        if base is None:
            base=finish(stone,"attic-base",root,at)
        else:
            repeat(base,root,at,i*pi*.5)
        m=pick(r,("grey","grey2")) if j==0 and i>0 else pick(r,("pink","pink2"))
        bot=.733+sample(r,-.008,.009)
        top=.638+sample(r,-.006,.012)
        # Slight swelling of the Egyptian monolith. Separate fillets
        # and necking leave its entire eleven-metre body uninterrupted.
        path=[(.799,.773),(.799,.816),(.789,.842),(.764,.858),(.746,.899)]
        bulge=sample(r,.0181,.0265)
        for k in range(44):
            t=k/43
            path.append((bot+(top-bot)*t+bulge*sin(t*pi),.974+11.382*t))
        path.extend(((top+.011,12.422),(top+.035,12.464),(top+.041,12.486),(top+.041,12.531)))
        s=skin()
        turn(s,m,path,112)
        turn(s,m,[(.702,12.491),(.707,12.508),(.708,12.527),(.681,12.557)],112)
        # Repairs of the shafts, traced as irregular mineral seams.
        if j==0 and i in (0,1,3,4,5,6,7):
            zz=(7.341,9.553,7.89,4.674,8.41,9.08,3.27,8.39)[i]
            q=sample(r,-.46,.38)
            pts=[]
            for k in range(33):
                a=q+(k-16)*.09
                z=zz+sin(3*a+i)*.451+sample(r,-.045,.057)
                t=(z-.974)/11.382
                ra=bot+(top-bot)*t+bulge*sin(pi*t)
                pts.append(radial(a,ra-.009,z))
            taper(s,"shell2",pts,.023,.014,7)
        if i==0 and j==2:
            for z in (4.688,5.827):
                band(s,"bronze",.739,z,.078,88)
        finish(s,"monolith",root,(x,y,0))
    for i,key in enumerate(("giallo","pavonazzo")):
        s=skin()
        turnbase(s,"shell")
        fluting(s,key,.781,12.522,.734,.646)
        ring(s,"ivory",.65,12.448,.037,96,8)
        src=None
        for a in screens():
            if (1-round(4*a/pi)%2)!=i: continue
            at=radial(a,shaft_rad(a),.013)
            if src is None:
                src=finish(s,"chapel-shaft",root,at,a)
                src.scale=(.746,.746,.75)
            else:
                repeat(src,root,at,a,(.746,.746,.75))

# Assembly: capitals
def capitals(root):
    # Corinthian capital, in two whorls of eight, with independent curls,
    # stems, abacus flower, and corner horns. Also used at reduced scales
    # on the fluted order of the exedrae and the little paired aedicules.
    s=skin()
    k="acanthus"
    turn(s,k,[(.686,-.029),(.709,-.016),(.722,.021),(.697,.049),
         (.636,.064),(.623,.226),(.619,.543),(.636,.795),(.665,.953),
         (.721,1.157),(.811,1.372),(.842,1.411),(.852,1.448)],96)
    ring(s,"ivory",.661,.012,.032,96,9)
    for i in range(40):
        a=tau*i/40
        oval(s,k,radial(a,.689,-.036),(.049,.056,.096),8,5)
    r=[3343]

    def leaf(a,short):
        # The midrib bends back over itself. The four pairs of lobes
        # rise along it and taper to narrower, outturned leaflets.
        h=sample(r,.953,1.046)*(.553 if short else .923)
        bottom=.05 if short else .083
        width=.177 if short else .231
        def point(t,u,inset=0):
            tip=t**7
            spread=.322+.736*sin(.976*pi*t)**.64
            radius=.646+.072*t+.198*tip+(.123*t*t if not short else 0)
            z=bottom+h*(1.249*t-.416*tip-.048*u*u)
            radius+=.022*cos(3*pi*u)+.017*(1-abs(u))-.077*u*u
            return radial(a,radius+inset,z,u*width*spread)
        rows=[]
        for j in range(19):
            t=j/18
            row=[point(t,u/5) for u in range(-5,6)]
            row.extend(point(t,u/5,-.025) for u in (5,2,0,-2,-5))
            rows.append(row)
        loft(s,k,rows,smooth=True,caps=True)
        taper(s,"ivory",[point(j/18,0,.003) for j in range(19)],.027,.009,7)
        for side in (-1,1):
            for j in range(4):
                # A divided acanthus blade, with one deep central flute.
                rows=[]
                for v in range(8):
                    t=v/7
                    row=[]
                    for i in range(9):
                        u=i/8
                        length=.895+.105*cos(pi*6*u)
                        q=.006+j*.167+(.209+.103*u)*t*length+.059*u+.036*t*t*t
                        dx=(.018+.303*u+t*(.701+.39*u))*side
                        ridge=.068+.041*sin(3*pi*u)*t+.009*t
                        row.append(point(q,dx,ridge))
                    row+= [(x-.049*sin(a),y+.049*cos(a),z-.019) for x,y,z in row[::-4]]
                    rows.append(row)
                loft(s,k,rows,smooth=True,caps=True)

    for i in range(8):
        leaf(i*pi/4+pi/8,True)
        leaf(i*pi/4,False)
        a=i*pi/4+pi/8
        pts=[radial(a,.742+.118*t,.564+.345*t) for t in circle(0,1,7)]
        taper(s,k,pts,.06,.084,12)
        for n in range(6):
            x=(n-2.5)*.026
            p=radial(a,.792,.645,x*.57)
            q=radial(a,.946,.902,x)
            rod(s,"shell",p,q,.013,6)
        x,y,z=pts[-1]
        ring(s,"ivory",.092,z-.015,.018,24,6,(x,y,0))
        for side in (-1,1):
            pts=[]
            for t in circle(0,1,13):
                pts.append(radial(a,.866+.111*t,.881+.253*t,.14*side*t**1.4))
            taper(s,k,pts,.046,.017,7)

    for j in range(4):
        a=j*pi/2
        for side in (-1,1):
            # Lower paired helices and larger, diagonal volutes.
            for scale,x,z in ((.095,.167,1.312),(.143,.878,1.364)):
                hand=side if scale<.1 else -side
                y=.842 if scale<.1 else 1.045
                rootpt=radial(a,.798,.887,side*.321)
                vert=radial(a,.889,1.094,side*(.281 if scale<.1 else .506))
                heart=side*x
                ext=heart+scale*hand
                path=curve([rootpt,vert,radial(a,y-.027,z-.091,ext-hand*.023),
                            radial(a,y,z,ext)],5)
                taper(s,k,path,.051,.046,9)
                path=[]
                for t in circle(0,1,44):
                    b=t*pi*3.182
                    rr=scale*(1-.925*t)
                    path.append(radial(a,y+.046*t,z+rr*sin(b),heart+rr*cos(b)*hand))
                taper(s,"ivory",path,.037,.019,9)
                oval(s,"shell",path[-1],(.031,.033,.034),9,5)
            for i in range(6):
                t=i/5
                pts=[radial(a,.514,.672,.293*side),
                     radial(a,.768+.121*t,.846,(.444+.119*t)*side),
                     radial(a,.806+.186*t,1.103,(.543+.246*t)*side),
                     radial(a,.853+.181*t,1.181+.095*t,(.721+.206*t)*side)]
                taper(s,k,curve(pts,5),.042,.019,7)
        # The abacus is concave in plan, not a cuboid.
        for z0,z1,e in ((1.401,1.465,.01),(1.462,1.499,.04),
                          (1.491,1.566,.018),(1.56,1.613,.069)):
            v=1+e
            path=[]
            for t in circle(-1,1,25):
                radius=.826+.174*t*t+e
                path.append([radial(a,x,z,v*t) for x,z in
                      ((.548,z0),(.548,z1),(radius,z1),(radius,z0))])
            loft(s,k,path,smooth=False,caps=True)
        for j0 in range(9):
            b=tau*j0/9
            p=radial(a,.941,1.482)
            q=radial(a,.972,1.482+.104*cos(b),.104*sin(b))
            taper(s,"ivory",[p,q],.036,.031,9)
            oval(s,k,q,(.037,.04,.034),7,4)
        oval(s,"shell",radial(a,.997,1.48),(.058,.056,.054),12,7)
        taper(s,k,[radial(a,.792+.161*t,1.006+t*.404,.055*sin(t*pi*2))
                    for t in circle(0,1,16)],.02,.036,8)
    drum(s,k,.884,1.399,1.615,96)
    src=None
    for i,j,x,y in portico_points():
        at=(x,y,12.533)
        if src is None:
            src=finish(s,"corinthian",root,at)
        else: repeat(src,root,at,j*pi/2)
    for a in screens():
        at=radial(a,shaft_rad(a),.013+12.533*.75)
        repeat(src,root,at,a,(.746,.746,.75),"chapel-capital")
    for i in range(8):
        a=edic_angle(i)
        for sign in (-1,1):
            p=radial(a,20.422,6.576,sign*1.641)
            repeat(src,root,p,a,.464,"aedicule-capital")
    for x in (-16.015,-6.995,6.995,16.015):
        repeat(src,root,(x,TRANSIT+.044,12.533),0,1,"pilaster-capital")

# Assembly: pediment
def pediment(root):
    s=skin()
    r=[1120]
    y0=PRONAOS
    apex=25.016
    slope=(apex-17.514)/18.021
    # Stepped architrave, frieze and projecting drip. The centre of the
    # inscription follows the measured axial elevation of this panel.
    profile=((.702,14.146,14.249),(.756,14.241,14.51),(.805,14.506,14.716),
             (.834,14.718,14.809),(.927,14.809,14.887),(.949,14.887,15.011),
             (.759,15.011,16.013),(.831,16.013,16.111),(.982,16.106,16.143),
             (1.043,16.149,16.228),(1.128,16.272,16.519),(1.228,16.512,16.609),
             (1.274,16.593,17.011),(1.687,17.007,17.152),(1.742,17.15,17.243),
             (1.813,17.242,17.384))
    for j,(d,z,h) in enumerate(profile):
        m="shell" if j%4 else "ivory"
        if j==6:m="calx"
        w=d+16.015
        for i in range(8):
            dx0=-w+i*w/4
            dx1=dx0+w/4
            rect(s,m,dx0+.004,y0-d,z,dx1-.004,y0+.784,h,.009)
        for side in (-1,1):
            for i in range(7):
                line=y0+.788+i*3.583
                x0,x1=sorted(((16.015-.814)*side,(16.015+d)*side))
                rect(s,m,x0,line,z,x1,line+3.579,h,.01)
    for side in (-1,1):
        dx=16.015*side
        rect(s,"tivoli",dx-.693,y0+.046,14.149,dx+.68,-22.284,17.499)
        for x in (16.015,6.995):
            for dd,z,d in ((.696,14.156,.353),(.786,14.509,.282),(.868,14.782,.144)):
                rect(s,"ivory",side*x-dd,y0, z,side*x+dd,TRANSIT+.112,z+d,.014)
        x1,x2=sorted((6.107*side,17.126*side))
        rect(s,"shell2",x1,TRANSIT,14.171,x2,-22.213,17.406)
        rect(s,"silt",x1,-30.581,17.34,x2,-22.725,18.808)
    rect(s,"fawn",-16.757,y0-.603,14.286,16.752,y0+.782,17.493)
    # Tympanum. Mortar joints stop at the rake rather than sticking
    # through the sloped outside face.
    tympanum(s,"fawn",0,y0-.759,y0+.232,17.292,17.748,7.302)
    for j in range(6):
        z=17.307+1.112*j
        n=17.533-(z-17.303)/slope
        if n<=.211: continue
        top=z+1.104
        w=max(.016,n-1.104/slope)
        poly=[(-n,z),(-w,top),(w,top),(n,z)]
        m=pick(r,("shell2","calx","shell","shell"))
        loft(s,m,[[(x,y,z) for x,z in poly] for y in (y0-.949,y0-.72)],smooth=False,caps=True)
        for i in range(-5,6):
            x=i*3.416+sample(r,-.263,.252)
            if abs(x)+.082<w:
                box(s,"fawn",(x,y0-.958,z+.544),(.018,.018,1.057))
    # Pin holes and the rows of lost bronze-fastener recesses.
    for i in range(921):
        x=sample(r,-16.303,16.303)
        z=sample(r,17.426,24.243-slope*abs(x))
        if z>23.925-slope*abs(x): continue
        rad=sample(r,.012,.054)
        oval(s,"pit" if i%3 else "fawn",(x,y0-.951,z),(rad,.013,rad*1.22),7,4,.161)
    for j in range(5):
        z=17.317+1.112*j
        w=17.533-(z-17.303)/slope
        box(s,"fawn",(0,y0-.949,z),(2*w,.013,.018))
    for x,z,w,h in ((-.13,22.699,.148,.412),(-.34,22.318,.41,.13),(.231,21.842,.16,.384),
                     (.028,21.071,.473,.13),(-2.911,19.692,.291,.216),(-7.886,18.117,.282,.201)):
        box(s,"pit",(x,y0-.952,z),(w,.019,h),bevel=.008)
        box(s,"fawn",(x,y0-.961,z-h*.094),(w-.059,.012,h*.721))
    for j in range(51):
        x=(j-25)*.531
        for z in (17.728,23.215-slope*abs(x)):
            if z>17.551:
                box(s,"pit",(x,y0-.953,z),(.078,.021,.063),bevel=.006)
    for side in (-1,1):
        for i,(d,w,h) in enumerate(((.836,1.088,.22),(.947,.979,.136),(1.067,.874,.086),
               (1.205,.712,.178),(1.351,.619,.103),(1.423,.461,.17),
               (1.74,.347,.202),(1.794,.161,.166),(1.815,.059,.107))):
            x=side*18.021
            beam(s,"ivory" if i%2 else "shell",(0,y0-d+.377,apex-w),
                 (x,y0-d+.377,17.514-w),.737,h)
    finish(s,"tympanum",root)

    # Repeated console blocks beneath the two rakes and the level bed.
    # There is a cut egg-and-dart leaf below each carved dentil.
    s=skin()
    for a,w,z,h in ((.107,.164,.01,.36),(.24,.177,.129,.262),(.361,.19,.194,.204),
                      (.49,.221,.282,.146),(.558,.265,.381,.069)):
        box(s,"shell2",(0,-a,z+h*.5),(w,.21,h),bevel=.03)
    for sign in (-1,1):
        p=[(sign*.096,-.012,.112),(sign*.092,-.179,.095),
           (sign*.091,-.391,.233),(sign*.084,-.474,.254)]
        taper(s,"ivory",curve(p,4),.023,.031,6)
    for i in range(3):
        x=(i-1)*.203
        oval(s,"ivory",(x,.024,-.311),(.085,.111,.133),10,6)
        box(s,"shell",(x+.101,.031,-.32),(.028,.167,.24),bevel=.01)
    for j in range(6):
        box(s,"tivoli",((j-2.5)*.102,.137,-.157),(.054,.164,.1))
    src=finish(s,"modillion",root,(-17.08,y0-1.107,16.591))
    def place(at,az,scale,slope=0):
        o=repeat(src,root,at,az)
        o.scale.x=scale
        o.rotation_euler.y=-slope
    for i in range(1,57):
        place(((i-28)*.61,y0-1.107,16.591),0,1)
    for side in (-1,1):
        for i in range(29):
            x=side*(i+.5)*.6063
            place((x,y0-1.094,apex-.83-abs(x)*slope),0,1.061,-side*atan2(slope,1))
        for i in range(44):
            place((side*17.128,y0-.775+.613*i,16.593),side*pi/2,1)

# Assembly: inscription
def inscription(root):
    # Draw the Roman capitals in relief. Widths, stems and serifs
    # are in local cap-height units; the raised interpuncts are triangular.
    s=skin()
    text="M·AGRIPPA·L·F·COS·TERTIVM·FECIT"
    widths={"M":1.19,"·":.109,"A":.993,"G":.954,"R":.955,"I":.367,"P":.779,
             "L":.711,"F":.692,"C":.912,"O":1.046,"S":.659,"T":.894,"E":.769,"V":1.02}
    tracking=.098
    total=sum(widths[c]+tracking for c in text)-tracking
    scale=20.76/total
    y=PRONAOS-.756
    h=.843
    def mark(path):
        loft(s,"imperial",[[(x+u*scale,d,15.118+h*v) for u,v in path] for d in (y-.041,y+.004)],
             caps=True,smooth=False)
    def stroke(a,b,width):
        dx,dz=b[0]-a[0],b[1]-a[1]
        length=hypot(dx,dz)
        if length<.0001:return
        rx,rz=-dz*width*.5/length,dx*width*.5/length
        mark([(p[0]+sign*rx,p[1]+sign*rz) for p,sign in ((a,1),(b,1),(b,-1),(a,-1))])
    def leg(u,wide=.092):
        stroke((u,.01),(u,.986),wide)
        for v,top in ((.016,.077),(.98,.92)):
            stroke((u-.151,v),(u+.149,v),.034)
            stroke((u-.072,v),(u-.026,top),.044)
            stroke((u+.072,v),(u+.026,top),.044)
    def bar(a,v,b,w=.041):
        stroke((a,v),(b,v),w)
    x=-10.38
    for c in text:
        w=widths[c]
        if c=="·":
            mark([(-.017,.603),(.05,.756),(.121,.631)])
        elif c=="M":
            stroke((.127,.006),(.202,1.021),.054)
            stroke((.204,.994),(.612,.172),.111)
            stroke((.573,.149),(w-.199,1.026),.058)
            stroke((w-.19,1.021),(w-.132,.006),.114)
            bar(0,.017,.282)
            bar(w-.303,.017,w)
        elif c in ("A","V"):
            v=1 if c=="V" else 0
            stroke((.081,v),(w*.517,1-v),.054 if not v else .106)
            stroke((w*.517,1-v),(w-.091,v),.107 if not v else .054)
            if not v:bar(.237,.386,w-.247,.053)
            bar(.009,v*.958+.02,.253)
            bar(w-.25,v*.958+.02,w)
        elif c in ("O","C","G"):
            a=.706 if c!="O" else 0
            points=circle(a,tau-a,64)
            for b,d in zip(points,points[1:]):
                p,q=[(w*.528+(.5*w-.05)*cos(t),.496+.481*sin(t)) for t in (b,d)]
                stroke(p,q,.047+.075*abs(cos(b)))
            if c!="O":stroke((w-.098,.837),(w-.078,.943),.055)
            if c=="G":
                stroke((w-.127,.058),(w-.127,.48),.116)
                bar(w-.313,.493,w)
            if c=="C":stroke((w-.103,.131),(w-.048,.264),.042)
        elif c=="S":
            a=curve([(.603,.804),(.547,.955),(.304,.993),(.094,.845),(.142,.664),
                     (.511,.382),(.586,.213),(.483,.058),(.211,.002),(.052,.079),(.033,.203)],6)
            for i,(p,q) in enumerate(zip(a,a[1:])):
                stroke(p,q,.041+.084*exp(-((i-26)/13)**2))
        elif c=="I":leg(.182,.112)
        elif c in ("R","P"):
            leg(.159,.125)
            a=curve([(.145,.98),(.486,.977),(.67,.897),(.725,.752),
                     (.633,.557),(.393,.482),(.174,.481)],7)
            for j,(p,q) in enumerate(zip(a,a[1:])):
                stroke(p,q,.042+.08*exp(-((j-21)/7)**2))
            if c=="R":
                a=curve([(.418,.489),(.543,.382),(.789,.061),(.958,-.024)],8)
                for i,(p,q) in enumerate(zip(a,a[1:])):
                    stroke(p,q,.114-i*.002)
        elif c=="T":
            leg(.447,.119)
            bar(.024,.962,w-.022,.061)
            stroke((.047,.998),(.012,.809),.038)
            stroke((w-.036,1.012),(w-.072,.833),.04)
        else:
            leg(.16,.118)
            if c!="L":
                bar(.154,.965,w-.023,.057)
                stroke((w-.029,.995),(w-.054,.828),.041)
                bar(.164,.512,w-.11,.05)
                stroke((w-.115,.594),(w-.121,.433),.041)
            if c!="F":
                bar(.156,.033,w-.05,.054)
                stroke((w-.048,.005),(w-.011,.182),.054)
        x+=scale*(w+tracking)
    finish(s,"agrippa",root)

# Assembly: timber
def timber(root):
    s=skin()
    r=[267]
    slope=(25.016-17.514)/18.021
    def crown(x):
        return 24.697-abs(x)*slope
    for i in range(3):
        y=PRONAOS+PITCH*(i+.5)
        for side in (-1,1):
            x=side*6.995
            lo=len(s["v"])
            pendentive(s,"fawn",0,16.695,1.751,-.553,.553,20.2)
            for sign in (-1,1):
                x0=(PITCH*.5+1.748)*.5*sign
                box(s,"fawn",(x0,0,17.534),(.676,1.107,5.317))
                box(s,"shell",(x0,0,16.645),(.799,1.268,.234),bevel=.017)
            for j in range(17):
                a=j*pi/17+.007
                arch_band(s,"shell2" if j%3 else "tivoli",0,16.695,1.745,2.149,
                          -.604,.604,a,a+pi/17-.009,4)
            box(s,"tivoli",(0,0,15.13),(PITCH,1.542,.453),bevel=.019)
            relocate(s,lo,x,y,pi/2)

    for side in (-1,1):
        for k in range(21):
            x=side*(.244+k*.854)
            y1=-22.561 if k>=18 else -30.416
            depth=y1-PRONAOS
            m=pick(r,("truss","boards","boards"))
            box(s,m,(x,y1-depth*.5,crown(x)-.482),(.148,depth,.234),bevel=.011)
        for i in range(9):
            y=PRONAOS+1.022+2.051*i
            x=side*17.462
            beam(s,"truss",(0,y,crown(0)-.574),(x,y,crown(x)-.574),.326,.396)
            beam(s,"boards",(0,y,crown(0)-.761),(x,y,crown(x)-.761),.363,.098)
        for i in range(7):
            y=PRONAOS+2.06+i*2.414
            if side==1:
                rect(s,"truss",-7.523,y-.203,19.394,7.523,y+.206,19.927,.021)
            beam(s,"boards",(0,y,19.731),(side*4.968,y,crown(4.968)-.685),.275,.299)
            beam(s,"truss",(side*13.336,y,crown(13.336)-.674),(side*7.224,y,16.803),.255,.279)
            rect(s,"groove",side*5.422-.141,y-.231,19.36,side*5.422+.151,y+.239,19.972,.016)
            for k in range(3):
                x=side*(6.789+k*.146)
                rod(s,"nail",(x,y-.257,19.623),(x,y+.258,19.623),.044,10)
    for i in range(7):
        y=PRONAOS+2.06+i*2.414
        box(s,"truss",(0,y,21.741),(.318,.367,4.473),bevel=.013)
    for side in (-1,1):
        for j in range(12):
            line=PRONAOS-.483+1.63*j
            w=17.788
            beam(s,"boards",(0,line,24.384),(w*side,line,crown(w)-.311),1.618,.127)
            for i in range(7):
                y=line-.704+i*.237
                beam(s,"truss",(0,y,24.305),(side*w,y,crown(w)-.393),.052,.056)
    finish(s,"timber",root)

    s=skin()
    # Overlapping channels laid over a continuous weathering layer.
    y0=PRONAOS-.898
    for side in (-1,1):
        beam(s,"boards",(0,y0+9.674,24.618),(side*17.738,y0+9.674,17.236),19.355,.161)
        beam(s,"boards",(side*15.23,-26.39,crown(15.23)-.082),
             (side*17.738,-26.39,crown(17.738)-.082),8.32,.161)
    finish(s,"roof-underlay",root)
    for j in range(3):
        s=skin()
        for i in range(39):
            x0=.008+i*.452
            x1=x0+.486
            m=pick(r,("laterizio","rose","silt","laterizio","ochre"))
            rows=[]
            for x,dz,rad in ((x0,0,.089),(x1-.04,.025,.101),(x1,.026,.106)):
                z=crown(x)+dz
                pts=[(x,-.177,z-.038),(x,-.177,z+.012)]
                pts.extend((x,rad*cos(a),z+.014+rad*sin(a)) for a in circle(pi,0,7))
                pts.extend(((x,.176,z+.011),(x,.176,z-.039)))
                rows.append(list(reversed(pts)))
            loft(s,m,rows,smooth=False,caps=True)
        at=(0,y0+.179+.345*j,0)
        tile=finish(s,"pronaos-tiles",root,at)
        for i in range(j,56,3):
            y=y0+.179+.345*i
            if i!=j:repeat(tile,root,(0,y,0))
            repeat(tile,root,(0,y,0),pi)
    s=skin()
    for j in range(35):
        y=y0+.556*j
        rod(s,"silt",(.01,y,24.756),(.01,y+.587,24.756),.164,14)
    for sign in (-1,1):
        for j in range(24):
            y=-30.485+.173+.34*j
            beam(s,"silt",(15.313*sign,y,crown(15.313)+.04),
                 (17.753*sign,y,crown(17.753)+.04),.33,.132)
    finish(s,"ridge",root)

# Assembly: opus
def opus(root):
    # Ten Roman feet framed by bands of three. Four sectors meet at
    # each roundel. The pavement rises gently in an annular crown then
    # drains again at the core. The camber and joints are approximate.
    s=skin()
    foot=.296
    span=foot*13
    side=foot*5
    r=[449]
    drum(s,"pavonazzo",26.86,-.049,-.009,360)
    rect(s,"shell",-17.095,-49.467,-.026,17.095,-26.47,-.012)
    for i in range(23):
        x=(i-11)*1.469
        for j in range(14):
            y=-48.687+j*1.526
            box(s,pick(r,("shell","pavonazzo","tivoli","ivory")),(x,y,-.0075),
                     (1.464,1.519,.014),bevel=.002)
    # Grey granite discs in the central aisle of the portico.
    for j in range(5):
        y=-47.111+3.801*j
        for i in range(-3,4):
            x=i*4.727
            w=3.271
            box(s,"cipollino" if i else "shell2",(x,y,-.003),(w,w,.009))
            if i%2==0:
                drum(s,"basalt2" if not i else "grey",1.218,-.001,.004,76,(x,y,0),.003)
            else:
                box(s,"grey2",(x,y,.001),(2.407,2.407,.006))
    rect(s,"tivoli",-3.221,-29.342,.001,3.221,-27.064,.054,.02)
    finish(s,"pronaos-pavement",root)

    s=skin()
    def level(x,y):
        a=hypot(x-.981,y+.779)
        v=max(0,1-(a/18.8)**1.68)
        return .234*v*(1-.632*exp(-(a*.355)**2))
    def panel(m,points):
        solid(s,m,[(x,y,level(x,y)) for x,y in points])
    def square(x,y,d):
        return [(x-d,y-d),(x+d,y-d),(x+d,y+d),(x-d,y+d)]
    def quad(m,x0,y0,x1,y1,n=1):
        for i in range(n):
            for j in range(n):
                dx,dy=(x1-x0)/n,(y1-y0)/n
                x,y=x0+i*dx,y0+j*dy
                panel(m,((x,y),(x+dx,y),(x+dx,y+dy),(x,y+dy)))
    def wheel(m,x,y,d,size=.0,n=96):
        # Radial annular facets have a square outer edge and round inner edge.
        def xy(t,r,outer):
            f=r/max(abs(cos(t)),abs(sin(t))) if outer else r
            return (x+f*cos(t),y+f*sin(t))
        for j in range(n):
            a,b=tau*j/n,tau*(j+1)/n
            if size:
                panel(m,[xy(a,size,True),xy(b,size,True),xy(b,d,False),xy(a,d,False)])
            else:
                panel(m,[(x,y),xy(a,d,False),xy(b,d,False)])
    def drain(x,y,d):
        wheel("carrara",x,y,.0274,d,32)
        z=level(x,y)
        at=(x,y,0)
        turn(s,"antico",[(.0264,z+.0006),(.019,z-.011),(.017,z-.045)],32,at)
        drum(s,"shadow",.021,z-.051,z-.04,32,at)

    # Four groups in the central squares, six secondary outlets. The
    # positions indicate the system, not a measured subsurface layout.
    for i in range(-6,7):
        for j in range(-6,7):
            x,y=i*span,j*span
            if hypot(x,y)>23.641:continue
            for k in range(4):
                a=k*pi/2
                b=span/2
                poly=[(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
                       for u,v in ((-b+.002,-b+.002),(b-.002,-b+.002),
                               (side,-side-.002),(-side,-side-.002))]
                for t in range(3):
                    def lerp(u,v,t):
                        return tuple(p+(q-p)*t/3 for p,q in zip(u,v))
                    panel("carrara" if sample(r)>.24 else "cipollino",
                         [lerp(poly[0],poly[1],t),lerp(poly[0],poly[1],t+1),
                          lerp(poly[3],poly[2],t+1),lerp(poly[3],poly[2],t)])
            if (i+j)%2==0:
                m="porphyry" if i%2 else "verde"
                wheel("giallo",x,y,1.118,side)
                wheel(m,x,y,1.117)
            else:
                inner=1.033
                va,vb=square(x,y,side),square(x,y,inner)
                for k in range(4):
                    h=(k+1)%4
                    panel("porphyry",(va[k],va[h],vb[h],vb[k]))
                if abs(i)+abs(j)==1:
                    for dx in (-1,1):
                        for dy in (-1,1):
                            dis=.089
                            x0,x1=sorted((x+dx*.178,x+dx*inner))
                            y0,y1=sorted((y+dy*.178,y+dy*inner))
                            quad("carrara",x0,y0,x1,y1,2)
                            a,b=sorted((x,x+.178*dx))
                            c,d=sorted((y,y+.178*dy))
                            quad("carrara",a,y0,b,y1)
                            quad("carrara",x0,c,x1,d)
                            drain(x+dx*dis,y+dy*dis,dis)
                elif (i,j) in ((3,0),(-3,0),(0,3),(0,-3),(-2,-1),(2,-1)):
                    drain(x,y,inner)
                else:
                    quad("carrara",x-inner,y-inner,x+inner,y+inner,3)
    finish(s,"opus-sectile",root)

# Assembly: shrines
def shrines(root):
    # The four lighter aedicules at the portal and apse have triangular
    # pediments. Those on the sides have a richer palette and segmental
    # rakes. Only the architectural surrounds of the images are modelled.
    for variant in (0,1):
        s=skin()
        red="verde" if variant else "rosso"
        pale="antico" if variant else "breccia"
        body="porphyry" if variant else "giallo"
        y=-20.422
        for m,w,z,h,depth in (("carrara",4.584,.015,.176,1.865),
                     ("pavonazzo",4.386,.183,.141,1.719),("antico",4.201,.307,.916,1.561),
                     ("giallo",4.319,1.219,.073,1.706),("carrara",4.38,1.274,.119,1.738),
                     ("shell",4.189,1.391,.063,1.679)):
            box(s,m,(0,y-.381,z+.5*h),(w,depth,h),bevel=.021)
        for j in range(5):
            x=(j-2)*.773
            box(s,"carrara",(x,y+.409,.781),(.763,.077,.767),bevel=.02)
            box(s,"pavonazzo",(x,y+.452,.781),(.682,.033,.69))
            for t in range(4):
                a=t*pi/2
                beam(s,"carrara",(x+.294*cos(a),y+.464,.781+.294*sin(a)),
                     (x-.294*sin(a),y+.464,.781+.294*cos(a)),.043,.047)
            oval(s,red,(x,y+.476,.781),(.141,.017,.144),32,5)
        for j in (-1,1):
            x=1.641*j
            at=(x,y,0)
            box(s,"ivory",(x,y,1.492),(.929,.882,.099),bevel=.018)
            turn(s,"carrara",[(.449,1.531),(.457,1.568),(.452,1.604),(.408,1.647),
                    (.398,1.669),(.379,1.721),(.382,1.741),(.411,1.754),(.396,1.803),
                    (.355,1.816),(.355,1.835)],56,at)
            turn(s,body,[(.357,1.798),(.347,1.87),(.335,2.86),(.329,3.581),
                         (.321,4.238),(.297,6.47),(.302,6.553),(.322,6.589)],56,at)
            for z,w in ((1.634,.417),(1.766,.387),(1.856,.346),(6.498,.311),(6.562,.326)):
                ring(s,"breccia",w,z,.017,52,6,at)
            box(s,pale,(x,-21.299,4.394),(.793,.638,5.923),bevel=.057)
            for k in range(4):
                box(s,"cipollino",(x+j*(k-1.5)*.165,-20.962,4.173),(.065,.056,4.853),bevel=.022)
            for w,d,h,t,z in ((.817,.214,.60,.3,1.76),(.745,.176,.484,3.01,4.18),
                               (.765,.162,.554,1.431,6.648)):
                x0=2.507*j
                box(s,"verde",(x0,-21.412,z),(w,d,t))
                box(s,"carrara",(x0,-21.357,z),(w-.106,d,t-.094))
                box(s,pale if t<1 else "pavonazzo",(x0,-21.332,z),(h,d,t-.17))
        box(s,red,(0,-21.49,4.427),(2.674,.216,5.968),bevel=.013)
        box(s,pale,(0,-21.367,4.522),(2.482,.261,5.141))
        box(s,"imago",(0,-21.221,4.554),(2.135,.103,4.653))
        for j in (-1,1):
            box(s,"trim",(j*1.063,-21.171,4.554),(.041,.066,4.668))
            box(s,"trim",(0,-21.171,4.554+j*2.314),(2.146,.066,.061))
        drum(s,"cipollino",.765,1.432,1.978,40,(0,-20.921,0),.068)
        drum(s,"carrara",.811,1.947,2.111,48,(0,-20.921,0),.049)
        for m,w,d,b,h in (("pavonazzo",4.231,1.499,7.294,.176),
                            ("carrara",4.318,1.57,7.462,.141),
                            ("verde",4.15,1.448,7.595,.443),
                            ("giallo",4.337,1.552,8.021,.086),
                            ("carrara",4.503,1.664,8.105,.143)):
            box(s,m,(0,y-.255,b+h*.5),(w,d,h),bevel=.019)
        for i in range(33):
            box(s,"breccia",((i-16)*.133,y+.519,8.021),(.088,.091,.101),bevel=.009)
        if variant:
            a=asin(2.2/2.882)
            path=circle(pi/2-a,pi/2+a,68)
            rows=[]
            for t in path:
                x=2.882*cos(t)
                z=6.383+2.882*sin(t)
                rows.append([(x,b,c) for b,c in ((-21.61,8.211),(-21.61,z),(-20.126,z),(-20.126,8.211))])
            loft(s,"verde",rows,caps=True)
            for m,r,d,t in (("antico",2.739,-20.016,.048),("ivory",2.795,-19.935,.101),
                         ("pavonazzo",2.886,-19.884,.091),("carrara",2.972,-19.772,.119)):
                arch_band(s,m,0,6.383,r,r+t,-21.613,d,pi/2-a,pi/2+a,73)
        else:
            tympanum(s,"pavonazzo",0,-21.634,-20.064,8.196,2.201,1.092)
            tympanum(s,"verde",0,-20.133,-20.01,8.222,1.861,.892)
            for j in (-1,1):
                for z,w,h,key in ((9.053,1.76,.079,"carrara"),(9.173,1.881,.157,"ivory"),
                                   (9.273,2.173,.097,"pavonazzo"),(9.384,2.227,.119,"carrara")):
                    beam(s,key,(0,-20.686,z),(j*w,-20.686,8.202),w*.756,h)
        # Inlaid upper wall: roundels and framed rectangular breccia.
        for j in range(5):
            x=(j-2)*1.132
            v=-21.506+.031*x*x
            box(s,"carrara",(x,v,9.918),(1.106,.181,1.039))
            if j!=2:
                oval(s,"antico",(x,v+.089,9.918),(.467,.071,.46),28,7)
                oval(s,"pavonazzo",(x,v+.113,9.918),(.362,.064,.361),28,7)
                for l in range(12):
                    t=tau*l/12
                    oval(s,"ivory",(x+.371*cos(t),v+.168,9.918+.371*sin(t)),
                         (.049,.036,.052),7,4)
            else:
                box(s,pale,(x,v+.075,9.928),(.963,.133,.829))
        src=None
        for i in ((0,3,4,7) if not variant else (1,2,5,6)):
            a=edic_angle(i)
            if src is None:src=finish(s,"aedicule",root,origin,a)
            else:repeat(src,root,origin,a)

    s=skin()
    # A shallow carved capital to the fluted wall pilasters.
    for z,w,d,h in ((9.759,1.033,.217,.83),(9.967,1.156,.327,.242),(10.105,1.298,.411,.193),(10.181,1.407,.558,.176)):
        box(s,"breccia",(0,-.179,z),(w,d,h),bevel=.039)
    for j in range(2):
        for k in range(6-j):
            x=(k-2.5+.5*j)*.194
            rows=[]
            for t in circle(0,1,9):
                w=.079*sin(t*pi)**.71+.016
                yy=-.203+.116*(1-j)+.119*t+.115*t**4
                z=9.359+j*.226+.478*t-.089*t**6
                rows.append([(x-u*w,yy+t0,z) for u,t0 in
                    ((-1,.012),(-.61,.082),(0,.038),(.66,.082),(1,.012),(0,-.018))])
            loft(s,"acanthus",rows,caps=True)
    for j in (-1,1):
        a=circle(-pi/2,pi*2.36,29)
        pts=[(j*(.458+(.185-.013*t)*cos(t)),.209,10.022+(.177-.014*t)*sin(t)) for t in a]
        taper(s,"ivory",pts,.064,.029,10)
        oval(s,"carrara",(.169*j,.216,10.103),(.143,.099,.174),14,7)
    src=None
    for i in range(8):
        for j in (-1,1):
            a=edic_angle(i)+j*.153
            at=radial(a,21.071,0)
            if src is None:src=finish(s,"pier-capital",root,at,a)
            else:repeat(src,root,at,a)

# Assembly: clerestory
def clerestory(root):
    s=skin()
    d=pi/8
    a0=asin(4.67/RI)
    # Unbroken zone at the impost. The two main arches occupy the
    # openings below this course. Their spandrels fill the crowns.
    annulus(s,"breccia",RI,26.91,17.729,22.039,512)
    for i in (0,1):
        arc=(i*pi+a0,(i+1)*pi-a0)
        annulus(s,"breccia",RI,26.917,13.08,17.731,232,arc)
        for m,h,deep,w in (("carrara",13.131,.498,.126),("cipollino",13.242,.228,.391),
                      ("pavonazzo",13.655,.26,.23),("antico",13.88,.308,.151),
                      ("carrara",14.012,.437,.131),("giallo",14.16,.333,.087)):
            annulus(s,m,RI-deep,RI+.087,h,h+w,221,arc)
    for m,h,deep,w in (("antico",20.341,.178,.145),("giallo",20.466,.245,.111),
                     ("ivory",20.554,.401,.151),("verde",20.686,.261,.121),
                     ("breccia",20.803,.248,.327),("carrara",21.113,.391,.176),
                     ("shell",21.271,.422,.206),("giallo",21.453,.564,.081),
                     ("carrara",21.529,.674,.254),("antico",21.741,.721,.156),
                     ("calx",21.882,.832,.149)):
        annulus(s,m,RI-deep,23.383,h,h+w,448)
    for i in range(263):
        a=tau*i/263
        box(s,"ivory",radial(a,21.267,21.368),(.139,.446,.241),a,.017)
    for i in (0,1):
        lo=len(s["v"])
        rect(s,"pavonazzo",-4.769,-21.664,18.204,4.769,-21.043,20.239)
        rect(s,"giallo",-4.578,-21.462,18.505,4.578,-21.018,20.095)
        for j in (-1,1):
            x=j*5.406
            for w,y,key in ((1.227,.137,"verde"),(.977,.174,"carrara"),(.758,.221,"antico")):
                rect(s,key,x-w*.5,-21.27,13.637,x+w*.5,-20.655+y,20.293)
            for z in (14.046,19.894):
                oval(s,"breccia",(x,-20.41,z),(.315,.033,.297),24,4)
        for z,h,y,w,m in ((18.168,.155,-20.858,9.681,"carrara"),
                    (18.45,.137,-20.983,9.331,"verde"),(20.031,.076,-20.956,9.41,"verde"),
                    (20.175,.196,-20.838,10.228,"ivory")):
            box(s,m,(0,y,z),(w,.373,h),bevel=.012)
        relocate(s,lo,0,0,i*pi)
    finish(s,"attic-band",root)

    s=skin()
    # Alternating framed panels and windows, with a restored portion
    # of the ancient inlaid order on the right when entering.
    for i in range(16):
        if i in (0,8):continue
        lo=len(s["v"])
        def stone(x,y,w,t,b,z,m):
            box(s,m,(x,y,(z+b)/2),(w,t,z-b),bevel=.011)
        restored=i in (6,7)
        if restored:
            stone(0,.053,3.04,.115,14.072,20.24,"pavonazzo")
            for j in range(3):
                x=(j-1)*.992
                stone(x,.145,.886,.154,19.071,20.215,"carrara")
                stone(x,.221,.755,.095,19.118,20.116,"porphyry")
                oval(s,"breccia",(x,.282,19.622),(.316,.042,.375),22,6)
            stone(0,.148,2.995,.196,14.123,18.864,"shadow")
            for j in (-1,0,1):
                stone(j*1.44,.258,.202,.406,14.198,18.854,"giallo")
            for j in range(11):
                for sign in (-1,1):
                    z=14.349+.43*j
                    for k in range(6):
                        x=(k-2.5)*.421
                        beam(s,"ivory",(x-.2,.312,z-.205*sign),(x+.2,.312,z+.205*sign),.083,.091)
            for j in (-1,1):
                for x in (1.825,2.192):
                    stone(j*x,.281,.261,.378,14.131,20.218,"carrara")
            stone(0,.268,3.32,.42,18.989,19.092,"ivory")
        else:
            stone(0,.031,2.464,.112,14.368,18.724,"shadow" if i%2 else "pavonazzo")
            stone(0,.082,2.274,.078,14.424,18.711,"antico" if i%3 else "caementa")
            stone(0,.138,2.295,.422,18.414,18.921,"groove")
            for j in (-1,1):
                for m,x,w,t in (("shell",1.184,.144,.39),("ivory",1.309,.169,.497),
                                ("breccia",1.458,.165,.572),("verde",1.586,.096,.498),
                                ("carrara",1.637,.063,.466)):
                    stone(j*x,t*.45,w,t,14.224,18.876,m)
            for m,w,t,b,h in (("giallo",3.319,.51,14.201,.162),
                         ("ivory",3.418,.572,14.342,.119),("carrara",3.397,.401,18.467,.269),
                         ("antico",3.59,.511,18.71,.141),("verde",3.707,.668,18.846,.232),
                         ("ivory",3.84,.842,19.074,.189)):
                stone(0,t*.421,w,t,b,b+h,m)
            if i%2:
                tympanum(s,"antico",0,-.035,.553,19.232,1.866,.852)
                for j in (-1,1):
                    for y,w,z,m in ((.459,.551,19.266,"carrara"),(.532,.566,19.409,"ivory"),
                                  (.473,.277,19.147,"verde")):
                        beam(s,m,(0,y,z+.848),(1.877*j,y,z),w,.116)
            else:
                stone(0,.216,3.468,.572,19.259,19.874,"pavonazzo")
                stone(0,.247,3.702,.678,19.87,20.055,"carrara")
        curve_wall(s,lo,i*d,RI)
        if i in (7,15):continue
        lo=len(s["v"])
        if i==6:
            for j in range(3):
                x=1.436*(j-1)
                stone(x,.113,1.366,.322,14.219,20.268,"carrara")
                for b,t in ((14.309,15.343),(15.439,19.143),(19.234,20.169)):
                    stone(x,.232,1.201,.133,b,t,"rosso")
                    stone(x,.282,1.044,.092,b+.089,t-.089,"breccia")
                    stone(x,.331,.934,.04,b+.164,t-.164,"porphyry")
        else:
            for w,z0,z1,y,m in ((4.232,14.194,20.287,.113,"antico"),
                    (4.137,14.326,20.207,.142,"verde"),(3.849,14.476,20.059,.168,"carrara"),
                    (3.553,14.649,19.915,.203,"pavonazzo"),(3.285,14.846,19.769,.238,"verde"),
                    (3.192,14.941,19.696,.269,"carrara"),(2.988,15.073,19.581,.291,"antico"),
                    (2.824,15.142,19.514,.324,"breccia")):
                stone(0,y,w,.159,z0,z1,m)
        curve_wall(s,lo,(i+.5)*d,RI)
    finish(s,"attic-windows",root)

# Assembly: chancel
def chancel(root):
    s=skin()
    # A marble dais and faceted wood choir follow the semicircular
    # recess. Furniture is interpreted at the scale of the photographs.
    for i in range(3):
        w=4.923-i*.228
        y0=16.887+i*.287
        b=.137*i+.036
        z=b+.139
        rect(s,"pavonazzo",-w,y0,b-.087,w,21.383,z,.019)
        xy=[(w*cos(t),21.307+w*sin(t)) for t in circle(0,pi,56)]
        prism(s,"breccia",xy,b-.072,z-.001)
        box(s,"giallo",(0,y0,z-.045),(2*w+.041,.071,.069),bevel=.014)
    for i in range(16):
        a=(i+.5)*pi/16
        lo=len(s["v"])
        box(s,"altar",(0,-4.209,1.744),(.832,.368,2.696),bevel=.029)
        box(s,"imago",(0,-4.014,2.063),(.612,.134,1.673),bevel=.022)
        box(s,"truss",(0,-3.765,.622),(.815,.84,.372),bevel=.039)
        box(s,"altar",(0,-3.806,.877),(.856,.995,.156),bevel=.037)
        box(s,"imago",(0,-4.084,3.076),(.858,.595,.178),bevel=.041)
        tympanum(s,"truss",0,-4.312,-3.863,3.162,.377,.491)
        for side in (-1,1):
            x=side*.351
            box(s,"truss",(x,-3.732,.944),(.074,1.114,.756),bevel=.019)
            box(s,"altar",(x,-3.756,1.338),(.088,1.142,.111),bevel=.023)
            rod(s,"imago",(x,-3.926,1.294),(x,-3.926,2.986),.048,10)
        turn(s,"groove",[(.043,3.636),(.06,3.683),(.004,3.763)],9,(0,-4.075,0))
        relocate(s,lo,0,21.14,pi/2+a)
    # Frame and gilded surround of the image, with a stepped reveal.
    for i,(w,h,d,k) in enumerate(((1.553,1.876,25.558,"antico"),(1.396,1.732,25.495,"pavonazzo"),
                              (1.129,1.466,25.412,"trim"),(.964,1.314,25.37,"nail"),
                              (.793,1.106,25.331,"trim"),(.619,.932,25.285,"aeneus"))):
        box(s,k,(0,d,5.991),(w,.128,h),bevel=.018)
    for x,z,b in ((-.045,6.117,.192),(.136,5.953,.11)):
        oval(s,"trim",(x,25.187,z),(b,.043,b),30,8)
        oval(s,"imago",(x,25.153,z-.041),(b*.657,.049,b*.86),26,9)
    for m,b,h,w in (("carrara",.447,.181,4.252),("giallo",.619,.143,4.088),
               ("rosso",.733,.782,3.916),("carrara",1.495,.161,4.196),
               ("breccia",1.647,.134,4.239)):
        box(s,m,(0,21.991,b+h*.5),(w,1.109,h),bevel=.019)
    for i in range(3):
        box(s,"trim",((i-1)*1.739,21.424,1.142),(.05,.077,.711))
    for z in (.776,1.464):
        box(s,"trim",(0,21.436,z),(3.719,.081,.063))
    oval(s,"aeneus",(0,21.424,1.123),(.477,.071,.313),28,9)
    oval(s,"bronze",(0,21.371,1.123),(.429,.041,.268),28,9)
    for k in range(7):
        x=(k-3)*.552
        y=22.041
        for j in range(3):
            w=.429-.087*j
            box(s,("cipollino","trim","pavonazzo")[j],
                (x,y,1.83+j*.086),(w,w,.097),bevel=.016)
        turn(s,"trim",[(.139,2.033),(.154,2.088),(.11,2.128),(.088,2.271),
            (.159,2.343),(.153,2.419),(.092,2.454),(.047,2.619),(.09,2.688),
            (.067,2.75),(.051,3.024),(.123,3.123),(.097,3.184),(.051,3.219),
            (.06,3.394),(.141,3.503),(.146,3.543),(.033,3.57)],24,(x,y,0))
        for z,w in ((2.283,.12),(2.471,.102),(2.682,.094),(3.079,.116),(3.488,.138)):
            ring(s,"nail",w,z,.029,20,6,(x,y,0))
        if k!=3:
            drum(s,"ivory",.036,3.494,3.991,14,(x,y,0),.009)
    box(s,"trim",(0,22.041,3.832),(.053,.056,1.425))
    box(s,"trim",(0,22.041,4.173),(.809,.058,.061))
    for x,z in ((-.388,4.173),(.388,4.173),(0,4.531)):
        oval(s,"trim",(x,22.041,z),(.061,.037,.068),16,7)
    for side in (-1,1):
        for j in range(3):
            x=side*(2.34+j*.709)
            box(s,"rosso",(x,21.743,1.003),(.664,.688,1.127),bevel=.022)
            box(s,"carrara",(x,21.743,1.57),(.702,.741,.147),bevel=.019)
            for k in range(8):
                a=tau*k/8
                taper(s,"trim",[(x,21.748,1.647),(x+.099*cos(a),21.748+.09*sin(a),1.898),
                       (x+.118*cos(a),21.748+.107*sin(a),2.286)],.028,.013,8)
                oval(s,"trim",(x+.115*cos(a),21.743+.099*sin(a),2.32+.116*sin(5*a)),(.057,.054,.149),9,4)
    for z,w,h,m in ((.493,2.419,.161,"giallo"),(1.006,1.916,.862,"rosso"),
                    (1.396,2.427,.113,"carrara"),(1.472,2.544,.081,"ivory")):
        box(s,m,(0,18.977,z),(w,.986,h),bevel=.024)
    for x in (-.981,.974):
        for z,w,h,k in ((1.594,.079,.206,"nail"),(1.821,.038,.289,"ivory")):
            drum(s,k,w,z-h/2,z+h/2,20,(x,18.872,0),.012)
    finish(s,"high-altar",root)

    s=skin()
    for i in range(3):
        box(s,"altar",(0,.148-i*.166,.454),(3.273,.156,.059),bevel=.011)
        box(s,"boards",(0,.192,.654+.108*i),(3.271,.053,.098),bevel=.013)
        box(s,"truss",(0,-.25,.136),(3.274,.145,.072),bevel=.013)
    box(s,"altar",(0,.19,.971),(3.31,.123,.071),bevel=.023)
    for x in (-1.573,0,1.573):
        box(s,"truss",(x,-.022,.097),(.132,.712,.133),bevel=.019)
        box(s,"altar",(x,.181,.518),(.113,.127,.919),bevel=.028)
        box(s,"altar",(x,-.161,.283),(.095,.121,.389),bevel=.021)
        box(s,"boards",(x,-.016,.462),(.108,.523,.173),bevel=.031)
    src=None
    for i in range(5):
        y=11.788+i*1.012
        for j in (-1,1):
            at=(j*3.561,y,.223*max(0,1-(y/19.8)**1.68))
            if src is None:src=finish(s,"pew",root,at,pi)
            else:repeat(src,root,at,pi)

# Assembly: travertino
def travertino(root):
    material_field("Egyptian granite",{"grey":.244,"grey2":.223,"pink":.232,"pink2":.247,
                  "basalt":.297,"basalt2":.362,"slate":.341},.769,388,167,"granite")
    material_field("Breccia",{"breccia":.137,"pavonazzo":.151,"cipollino":.143,
                    "carrara":.107,"antico":.155,"giallo":.154},3.497,640,772,"vein")
    material_field("Porphyry",{"rosso":.135,"rosso2":.129,"porphyry":.117,
                      "verde":.109},1.731,332,415,"porphyry")
    material_field("Roman wall",{"silt":.537,"pozzolana":.484,"ochre":.467,
                       "laterizio":.612,"bruno":.458,"rose":.527,"umber":.563,"brown-mortar":.444},2.652,536,484,"brick")
    material_field("Travertine",{"tivoli":.281,"shell":.266,"shell2":.31,
                   "fawn":.358,"caementa":.412,"ivory":.239,"acanthus":.175,
                   "calx":.159},4.097,504,356,"stone")
    material_field("Vault plaster",{"coffer":.142,"lining":.164,"plaster":.158},
                   5.606,346,318,"plaster")

def material_field(name,selected,period,n,seed,kind):
    # Packed PBR colour and tangent relief, registered in metres.
    # No photographic textures. The marble breccia combines several
    # warped vein systems with mineral flecks and uneven dark seams.
    brick=kind=="brick"
    stream=[seed]
    def field(w,h):
        # Periodic value noise with different scales for brush, stone and grit.
        grid=[[sample(stream,-1.63,1.63) for _ in range(w)] for _ in range(h)]
        result=[]
        weights=[]
        for i in range(n):
            x=i*w/n
            t=x-int(x)
            weights.append((int(x),(int(x)+1)%w,t*t*(3-2*t)))
        for j in range(n):
            y=j*h/n
            f=y-int(y)
            f=f*f*(3-2*f)
            a,b=grid[int(y)],grid[(int(y)+1)%h]
            row=[c+(d-c)*f for c,d in zip(a,b)]
            result.extend(row[x]+(row[u]-row[x])*k for x,u,k in weights)
        return result


    grain=field(n,n)
    fleck=field(173,173)
    pores=field(182,113 if not brick else 122)
    broad=field(13,10)
    small=field(46,39)
    soot=field(93,6)
    drips=field(24,5)
    erosion=field(31,68)
    count=28 if brick else 8
    ht=period/count
    seams=[(int(sample(stream,9,13) if brick else sample(stream,4,7)),sample(stream)) for _ in range(count)]
    colours=[[sample(stream,-1,1) for _ in range(15)] for _ in range(count)]
    colour=[]
    heights=[]
    ripple=field(5,6)
    fissures=field(37,36)
    for i in range(n*n):
        u=(i%n)/n
        v=(i//n)/n
        a,b,c=grain[i],fleck[i],pores[i]
        f,g,r,d=small[i],broad[i],ripple[i],soot[i]
        t=.88+.047*a+.065*b+.041*c+.077*f+.061*g
        h=.206*a+.311*b+.106*c+.333*f+.282*g
        hue=.036*g+.042*b
        if kind=="vein":
            x=u*2+v*3+.303*r+.117*g+.029*f+.012*b
            z=u*3-v*1-.112*g+.136*r+.051*fissures[i]
            e=sin(tau*x)+.239*c+.371*g+.142*d
            e1=cos(tau*z)+.214*f+.217*c+.529*fissures[i]
            dark=exp(-17*e**2)+.246*exp(-45*e1**2)
            soft=exp(-2.8*e**2)+.732*exp(-5*e1**2)
            vein=min(1,(.317*dark+.338*soft)*max(.063,.714+.564*r+.211*f+.267*c))
            t=.911+.021*a+.035*b+.061*c+.049*f+.014*d+.026*r-.64*vein
            hue=-vein*.176+.053*r+.046*g
            h=.049*a+.016*c+.102*f-.126*dark
        elif kind=="granite":
            black=max(0,-.667*a-.387*b-.651*c-.553)
            white=max(0,a*.436+.719*b+.379*c-.454)
            t=.747+.041*g+.062*f+.044*d-.69*black+.44*white+.078*b+.073*a
            h=.151*a+.172*c+.188*b+.141*f-.317*black
            hue=.036*a+.022*d+.095*g
        elif kind=="porphyry":
            crystals=max(0,.521*a+.641*b-.557*c-.616)
            t=.703+.078*a+.041*b+.043*f+.095*g+.028*r+.492*crystals
            hue=.046*a+.167*f+.044*r
            h=.106*a+.161*b+.133*c+.057*f
        elif kind=="plaster":
            t=.946+.034*a+.048*b+.033*g+.032*f-.055*max(c,0)-.082*max(d,0)
            h=.18*c+.243*a+.421*f+.381*r+.044*d
            hue=.023*c+.012*g
        elif brick:
            y=(v*count+.014*small[i]+.012*b+.009*erosion[i])%count
            row=int(y)
            s,t=seams[row]
            xx=(u*s+t+.018*small[i]+.012*c)%s
            tint=colours[row][int(xx)]
            joint=min(min(y-row,1-y+row)*ht,min(xx-int(xx),1-xx+int(xx))*period/s)
            line=exp(-((joint/(.0126))**2))
            edge=exp(-((joint/(.025))**2))
            rind=max(0,-.63-erosion[i]*.45-c*.468+.34*small[i]-.189*b)
            cavity=max(0,-1.115-.66*a-.31*b-.64*c)
            dirt=max(0,-.28+.58*drips[i]-.366*soot[i]-.46*broad[i]+.25*small[i])
            tone=.859+.039*a+.048*b+.036*c+.08*small[i]+.084*broad[i]+.087*tint
            tone-=.24*cavity+.243*rind+.16*dirt+.072*edge
            tone=.896+(tone-.854)*.84
            warm=tint*.044+.024*c-.054*dirt
            t=.872+(tone-.868)*.608+.081*line+.033*r
            hue=warm*1.269-.045*line
            h+=.252*tint-1.086*cavity-1.69*rind-1.256*line-.892*edge
        else:
            # Veils of grey lime and oxides weather the pale stone.
            grime=max(0,-.419+.53*d+.566*drips[i]+.317*f-.446*g)
            pock=max(0,-.724*a-.612*c-.461*b-.882)
            t=.902+.034*a+.038*b+.03*c+.042*f+.048*g-.136*grime-.186*pock
            h+=.44*c-.832*pock+.261*r+.122*d
            hue=.043*r+.054*c+.082*g
        colour.extend([min(1,max(.061,t+q*hue)) for q in (.271,-.103,-.607)]+[1.])
        heights.append(h)
    normals=[]
    for i in range(n*n):
        j=i//n*n
        x=heights[j+(i-1)%n]-heights[j+(i+1)%n]
        y=heights[i-n]-heights[(i+n)%(n*n)]
        den=.5/sqrt(1+x*x+y*y)
        normals.extend((.5+x*den,.5+y*den,.5+den,1.))
    maps=[]
    for label,data in [("grain",colour),("relief",normals)]:
        img=bpy.data.images.new(name+" "+label,n,n,alpha=False)
        if label=="relief":
            img.colorspace_settings.name="Non-Color"
        img.pixels.foreach_set(data)
        img.update()
        img.pack()
        maps.append(img)

    active=set()
    for key,weight in selected.items():
        if key not in materials: continue
        mat=materials[key]
        active.add(mat)
        nt=mat.node_tree
        bs=next(t for t in nt.nodes if t.type=="BSDF_PRINCIPLED")
        mul=nt.nodes.new("ShaderNodeMix")
        mul.data_type="RGBA"
        mul.blend_type="MULTIPLY"
        mul.inputs[0].default_value=1.
        mul.inputs[6].default_value=bs.inputs["Base Color"].default_value
        mul.location=(-490,390)
        nt.links.new(mul.outputs[2],bs.inputs["Base Color"])
        normal=nt.nodes.new("ShaderNodeNormalMap")
        normal.location=(-490,-40)
        normal.inputs[0].default_value=weight
        nt.links.new(normal.outputs[0],bs.inputs["Normal"])
        for i,dest in enumerate([mul.inputs[7],normal.inputs[1]]):
            tex=nt.nodes.new("ShaderNodeTexImage")
            tex.image=maps[i]
            tex.location=(-862,390-i*430)
            nt.links.new(tex.outputs[0],dest)

    for mesh in {o.data for o in workshop["scene"].objects if o.type=="MESH"}:
        slots=[mat in active for mat in mesh.materials]
        if not any(slots): continue
        uv=mesh.uv_layers.get("Masonry") or mesh.uv_layers.new(name="Masonry")
        st=[0.]*(len(mesh.loops)*2)
        uv.data.foreach_get("uv",st)
        xyz=[tuple(v.co) for v in mesh.vertices]
        for f in mesh.polygons:
            if not slots[f.material_index]: continue
            x,y,z=map(abs,f.normal)
            u=1 if x>max(y,z) else 0
            v=1 if z>max(x,y) else 2
            first=f.loop_start
            for k,j in enumerate(f.vertices):
                st[2*(first+k)]=xyz[j][u]/period
                st[2*(first+k)+1]=xyz[j][v]/period
        uv.data.foreach_set("uv",st)
        mesh.update()

# Assembly: wood
def wood(root):
    masonry_surface("Antique timber",{"truss":.223,"altar":.156,"boards":.213,"imago":.13},
                      "timber",2.343,336,419)
    masonry_surface("Weathered lead",{"lead":.126,"lead2":.153,"lead3":.141,"lead4":.164,
                     "bronze":.139,"aeneus":.128,"seam":.174},"ashlar",1.804,299,863)

# Assembly: present
def present(root):
    root.location.z=GRADE
    for o in workshop["scene"].objects:
        p=o.get("part")
        if p in ("coffers","oculus","lead-skin","cap-flashing","upper-knee","cupola-stair"):
            o["display_layer"]="dome"
        elif p in ("drum-crown","portal-arches","attic-band","attic-windows","blind-arches","patches","conch"):o["display_layer"]="attic"
        elif p in ("tympanum","modillion","agrippa","timber","roof-underlay","pronaos-tiles","ridge"):
            o["display_layer"]="cover"
        elif p in ("intermediate","anteroom"):
            o["display_layer"]="transition"
