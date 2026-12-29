"""Notre-Dame de Paris • Île de la Cité. Model dimensions in metres.

The crossing is at (0,0), the west portals face -Y, the Seine is on
the +X side. The cathedral floor is z=0 before raising the assembly
onto the presentation plinth. Y is a local liturgical east, not north.
The nave, choir and radial bays are set out from separate station grids.
"""

finishes.update({
    "lutece":("d6c6ac",.014,.773),"chalk":("e6dac4",.016,.681),
    "liais":("e3d4ba",.012,.767),"gris":("bfb196",.018,.792),
    "ombre":("8d7c64",.012,.826),"soot":("746653",.01,.858),
    "creil":("d4c5ad",.013,.79),"lambourde":("eadfc8",.013,.743),
    "joint":("a9957b",.013,.781),"trumeau":("dbc9ae",.011,.719),
    "marne":("ccbea9",.015,.761),"mortar":("bea789",.013,.79),
    "tuff":("ded0ba",.013,.735),"tarnish":("b1a18b",.016,.836),
    "lead":("90969e",.447,.519),"lead2":("9da0a4",.42,.538),
    "lead3":("888d95",.496,.538),"zinc":("717480",.45,.55),
    "solder":("b0afac",.534,.47),"spire":("515660",.508,.475),
    "spire2":("61666c",.533,.512),"gunmetal":("3e4146",.565,.434),
    "sole":("948e85",.161,.792),"flags":("b8b0a2",.068,.723),
    "black":("3c3937",.112,.44),"pelage":("43414a",.364,.38),
    "lapis":("202633",.341,.223),"night":("101216",.095,.605),
    "chene":("554334",.013,.651),"walnut":("6e4930",.03,.545),
    "new-oak":("a6754b",.014,.516),"wine":("65282a",.045,.557),
    "charcoal":("2d2a26",.223,.431),"iron":("292725",.475,.412),
    "electrum":("eab960",.731,.249),"brass":("b68a51",.705,.326),
    "apostle":("50453d",.592,.507),"patina":("6a5849",.524,.464),
    "pewter":("abb0ae",.727,.329),"creme":("f2e5c8",.021,.345),
    "marbre":("e5dcd3",.078,.259),"portor":("41403e",.128,.294),
    "rouge":("905347",.066,.403),"granito":("a7a098",.05,.356),
    "blonde":("c49b6d",.017,.455),"liturgical-bronze":("716150",.517,.363),
    "mineral-green":("476f69",.114,.523),"tempera":("537085",.048,.486),
    "spray":("7f7361",.025,.798),"gold":("fbcc58",.774,.252),
})

GRADE=.56
WEST=-67.35
EAST=59.65
APSE=33.86
PIERS=(-19.86,-7.14,7.14,19.29)
TOWERS=((-12.99,13.48),(12.74,12.78))
NAOS=[-7.53-(9-i)*5.32 for i in range(10)]
CHOEUR=circle(7.53,APSE,5)
XING=7.53
CLERE=7.74
EAVES=35.54
RIDGE=46.05
SUMMIT=96.
BELL=-64.39
REAR=-51.99
RAIL=21.71
SILL=21.95
ROYAL=15.84
LID=34.83
FLANK=27.34
GLASS=("azure","berry","opal","ciel","or","plum","aqua","indigo")
SIDES=(-1,1)

def relocate(s,lo,x,y,az=0):
    c,b=cos(az),sin(az)
    for i in range(lo,len(s["v"])):
        u,v,z=s["v"][i]
        s["v"][i]=(x+c*u-b*v,y+b*u+c*v,z)

def span(r,h,n=12):
    # Two arcs meet at a common crown, tangents vertical at the imposts.
    off=(h*h-r*r)/(2*r)
    a=atan2(h,off)
    curve=[(off-(r+off)*cos(t),(r+off)*sin(t)) for t in circle(0,a,n)]
    return curve+[(-u,v) for u,v in curve[-2::-1]]

def ogee(s,k,x,y,z,r,h,w,d,n=11):
    loft(s,k,[[(x+a,y-d/2,z+b),(x+a,y+d/2,z+b),(x+c,y+d/2,z+l),(x+c,y-d/2,z+l)]
        for (a,b),(c,l) in zip(span(r,h,n),span(r+w,h+w,n))],smooth=False,caps=True)

def lunette(s,k,x,y,z,r,h,d,top=0,n=12):
    rows=[]
    for a,b in span(r,h,n):
        u=x+a
        z0=z+b if top else z
        z1=top if top else z+b
        rows.append([(u,y-d/2,z0),(u,y+d/2,z0),(u,y+d/2,z1),(u,y-d/2,z1)])
    loft(s,k,rows,smooth=False,caps=True)

def rose(s,k,x,y,z,r,w,d,n=36):
    loft(s,k,[[(x+q*cos(t),y+a,z+q*sin(t)) for q,a in
        ((r,-d/2),(r+w,-d/2),(r+w,d/2),(r,d/2))] for t in circle(0,tau,n)],smooth=False)

def bull(s,k,x,y,z,r,d,n=36):
    loft(s,k,[[(x+r*sin(t),b,z+r*cos(t)) for t in circle(0,tau,n)[:-1]]
              for b in (y-d/2,y+d/2)],smooth=False,caps=True)

def peak(s,k,x,y,z,r,h,d):
    loft(s,k,[[(x-r,b,z),(x,b,z+h),(x+r,b,z)] for b in (y-d/2,y+d/2)],smooth=False,caps=True)

def cap(s,k,x,y,z,r,h,n=10):
    turn(s,k,[(a*r,z+b*h) for a,b in ((.68,0),(.69,.1),(.8,.12),(.83,.27),(.78,.39),
            (.98,.82),(1,.84),(1,.97),(.99,1))],n,(x,y,0))

def lamprey(s,k,x,y,z,h,r):
    drum(s,k,r,z,z+h,10,(x,y,0))
    cap(s,k,x,y,z+h-.14*r,1.59*r,2.25*r)
    drum(s,k,1.29*r,z,z+1.91*r,10,(x,y,0))

def blossom(s,k,x,y,z,r,n=4):
    for i in range(n):
        a=tau*i/n
        rose(s,k,x+.51*r*sin(a),y,z+.51*r*cos(a),.35*r,.138*r,.43*r,12)

def shaft(s,k,x,y,z0,z1,r,n=8):
    turn(s,k,[(r*1.41,z0),(1.52*r,z0+r*.83),(r,z0+r*1.49),(r,z1-r*1.77),
              (r*1.54,z1-r*.68),(1.58*r,z1)],n,(x,y,0))

def lancets(s,x,y,z,r,a,h,lite=False,key="lapis"):
    # Low-reflectance outer glass, lead saddle bars. The inner face has
    # separately coloured cut panes so the nave reads against daylight.
    box(s,key,(x,y,z+a/2),(2*r,.07,a))
    lunette(s,key,x,y,z+a,r,h,.069,0,12)
    for b,q in ((-.101,1),(.09,.71)):
        for f in SIDES:
            shaft(s,"liais",x+f*(r+.051),y+b,z,z+a,.083*q)
        ogee(s,"liais",x,y+b,z+a,r,h,.119*q,.193*q)
    n=max(2,int(a/.416))
    for j in range(1,n):
        box(s,"gunmetal",(x,y,z+j*a/n),(2*r,.134,.037))
    for k in (-1,0,1):
        box(s,"gunmetal",(x+.51*r*k,y,z+a/2),(.023,.113,a))
    for j in range(n):
        for k in range(4):
            m=("opal" if (j+k)%4==0 else "opalescence") if lite else ("indigo" if k%3 else "deepblue")
            v=z+a*(.5+j)/n
            box(s,m,(x+(k-1.5)*r*.5,y+.057,v),(.489*r,.023,a/n-.041))
    lunette(s,"opal" if lite else "midnight",x,y+.049,z+a,r-.029,h-.037,.027)
    if not lite:
        # Narrow borders, vignettes and lead cames. These synthetic
        # panels reproduce the divisions, not the historical subjects.
        pat=int(abs(x*103+y*71))
        def pane(m,pts,d):
            solid(s,m,[(x+r*u,y+d,z+t) for u,t in pts[::-1]])
        def ovalpane(m,u,v,w,b,d):
            pane(m,[(u+w*cos(ang),v+b*sin(ang)) for ang in circle(0,tau,10)[:-1]],d)
        count=max(4,int(a/.31))
        for k in SIDES:
            u=k*.839
            for j in range(count):
                h0=(j+.5)*a/count
                m=("opal","berry","aqua","or")[(j+pat)%4]
                pane(m,[(u-.092,h0),(u,h0-.131),(u+.092,h0),(u,h0+.131)],.076)
            for l in (.736,.938):
                box(s,"iron",(x+k*r*l,y+.075,z+a/2),(.014,.031,a))
        K=max(2,int(a/(1.969*r)))
        pitch=a/K
        for j in range(K):
            t=(j+.5)*pitch
            muted=("plum","azure","berry","aqua")[(pat+j)%4]
            light=("opal","opalescence","aqua")[j%3]
            def gem(m,u,v,w,b,d):
                ovalpane(m,u,t+v*pitch,w,b*pitch,d)
            gem("berry" if j%2 else "aqua",0,0,.716,.467,.077)
            gem("gunmetal",0,0,.623,.443,.082)
            gem("azure" if j%2 else "plum",0,0,.561,.419,.087)
            # Nimbus and drapery, set into a field of small coloured fragments.
            gem("or",0,.207,.255,.121,.093)
            gem("indigo",0,.202,.194,.085,.097)
            gem("opal",0,.18,.127,.081,.101)
            pane(light,[(-.402,t-.327*pitch),(.372,t-.327*pitch),
                        (.213,t+.068*pitch),(-.184,t+.068*pitch)],.097)
            pane(muted,[(-.372,t-.302*pitch),(.144,t-.197*pitch),
                         (.182,t+.076*pitch),(-.139,t+.082*pitch)],.102)
            for f in SIDES:
                gem("or",.206*f,-.359,.113,.021,.103)
                gem("opal",.288*f,-.076,.074,.045,.104)
                gem(light,.413*f,.202,.078,.042,.094)
                for t0 in (-.409,.391):
                    gem(light,.513*f,t0,.093,.058,.087)
            box(s,"gunmetal",(x,y+.113,z+t-.477*pitch),(r*1.68,.024,.022))
        for i in range(7):
            u=i*tau/7
            ovalpane(("berry","aqua","opal")[i%3],.411*cos(u),a+.28*h+.237*r*sin(u),.16,r*.171,.081)
        ovalpane("or",0,a+h*.28,.189,.179*r,.085)

def foil(s,k,x,y,z,r,t,n=4,steps=10):
    # Interpenetrating lobes, open negative space.
    delta=pi/n
    rr=r/(1+sin(delta))
    for i in range(n):
        a=tau*i/n
        b=rr*sin(delta)
        arc=circle(a-delta-pi/2,a+delta+pi/2,steps)
        tube(s,k,[(x+rr*cos(a)+b*cos(u),y,z+rr*sin(a)+b*sin(u)) for u in arc],t,6)

def fork(s,x,y,z,w,h,plain=False):
    half=w/2
    clear=half*.412
    rise=clear*1.821
    # A pair of lancets with a common circumscribed oculus.
    H=h-half*1.207
    for side in SIDES:
        u=x+side*half*.506
        lancets(s,u,y,z,clear,H-rise,rise,plain)
    R=half*.709
    v=z+H+R-.093
    bull(s,"lapis",x,y,v,R,.105)
    rose(s,"chalk",x,y,v,R-.036,.122,.302)
    bull(s,"opal" if plain else "azure",x,y+.067,v,R-.03,.018)
    if plain:
        for j in (-2,-1,0,1,2):
            b=j*.318*R
            d=sqrt(R*R-b*b)
            box(s,"gunmetal",(x,y,v+b),(2*d,.163,.034))
            box(s,"gunmetal",(x+b,y,v),(.036,.15,2*d))
    else:
        for j in range(8):
            b=tau*j/8
            u=x+R*.647*sin(b)
            l=v+R*.647*cos(b)
            bull(s,GLASS[j],u,y+.084,l,R*.233,.023,9)
            rose(s,"gunmetal",u,y+.07,l,R*.217,.035,.085,11)
        foil(s,"tuff",x,y-.046,v,R*.915,R*.056,5,9)
    ogee(s,"liais",x,y-.061,v-.46*half,.963*half,1.37*half,.131,.227)
    for q in SIDES:
        shaft(s,"chalk",x+q*half*.992,y-.142,z,v-.46*half,.1)

def fleuron(s,k,x,y,z,r,h,stages=5,tips=4):
    turn(s,k,[(r,z),(.14*r,z+h*.951),(.222*r,z+h*.968),(.154*r,z+h*.984),(0,z+h)],8,(x,y,0),smooth=False)
    for j in range(stages):
        q=(j+.66)/(stages+1.4)
        v=z+q*h
        d=r*(1-.878*q)
        for i in range(tips):
            a=tau*(i+.5)/tips
            rows=[]
            for u,b,w in ((.747,-.19,.097),(1.126,.096,.135),(1.212,.167,.105),(1.059,.298,.027)):
                rows.append([(x+dx,y+dy,vv) for dx,dy,vv in
                    [radial(a,d*u+c*r*.526,v+b*r,t*r*(1-.59*q)) for t,c in ((-w,0),(0,.16),(w,0),(0,-.14))]])
            loft(s,k,rows,smooth=False,caps=True)

def gargoyle(s,k,x,y,z,r=1):
    # Carved drain outlet, lower jaw, open throat and lateral horns.
    loft(s,k,[[(x+r*a,y-r*q,z+r*(v+t)) for a,t in
        ((-.139,-.12),(.139,-.12),(.151,.102),(.05,.173),(-.08,.164),(-.156,.117))]
        for q,v in ((0,0),(.66,.04),(1.09,.161),(1.39,.272))],caps=True)
    oval(s,k,(x,y-1.326*r,z+.274*r),(.219*r,.24*r,.239*r),8,6)
    for side in SIDES:
        taper(s,k,[(x+.18*r*side,y-1.235*r,z+.325*r),(x+.276*r*side,y-1*r,z+.614*r)],.089*r,.007*r,6)
        oval(s,"ombre",(x+.119*side*r,y-1.502*r,z+.351*r),(.057*r,.042*r,.058*r),6,4)
    for j in SIDES:
        beam(s,k,(x,y-1.372*r,z+.201*r),(x,y-1.687*r,z+(.22+j*.123)*r),.219*r,.106*r)

def bore(s,k,r,border,at0,at1,n=96):
    sections=[]
    for a in circle(pi/4,2*pi+pi/4,n):
        v=border/max(abs(sin(a)),abs(cos(a)))
        sections.append([(d*cos(a),y,d*sin(a)) for d,y in
                        ((r,at0),(v,at0),(v,at1),(r,at1))])
    loft(s,k,sections,smooth=False)

def effigy(s,k,x,y,z,h,pose=0,crowned=False,cut=False):
    # A draped figure, feet at z. Height includes crown. Separate
    # attributes for the portals, niches, royal gallery and copper groups.
    lo=len(s["v"])
    q=-1 if pose%2 else 1
    n=10 if cut else 37
    outline=[]
    for l,v,dx,dy in ((.041,.131,0,.011),(.129,.128,0,.01),(.351,.117,.007,.017),
                 (.512,.082,.014,.016),(.608,.096,.016,0),(.748,.127,.019,0),
                 (.787,.105,.018,.002),(.828,.044,.019,.001),(.861,.034,.019,.002)):
        row=[]
        for j in range(n):
            a=j*tau/n
            d=v*(1+.138*sin(9*a+l*6+pose)+.074*cos(15*a-2*l)+.022*sin(3*a+pose))
            row.append((dx*q+d*cos(a),dy+.78*d*sin(a),l))
        outline.append(row)
    loft(s,k,outline,smooth=True,caps=True)
    ox,oy=.019*q,-.023
    for f in SIDES:
        elbow=(.139*f,.008-.031*(1+q*f),.553+.034*sin(f*pose))
        hand=((.047+.039*cos(pose))*f,-.109,.603+.11*sin(f*(.72*pose+.61)))
        tube(s,k,[(.095*f,-.004,.752),elbow,hand],[.068,.06,.037],9)
        if not cut:
            oval(s,k,hand,(.032,.024,.046),8,5)
            oval(s,k,(.066*f,-.031,.034),(.045,.091,.029),9,5)
            for j in range(3):
                t=.041*j-.044
                tube(s,k,[(t*f+.061*f,-.045,.623),(.081*f,-.075,.616),(.091*f,-.065,.422),
                    (.113*f,-.043,.107)],[.021,.019,.013,.011],5)
        if pose%3==1 and f==q and not cut:
            rod(s,k,(.152*f,-.092,.033),(.099*f,-.131,.844),.012,7)
            oval(s,k,(.098*f,-.129,.844),(.025,.024,.041),7,4)
    oval(s,k,(ox,oy,.889),(.064,.07,.089),8 if cut else 14,5 if cut else 9)
    if not cut:
        oval(s,k,(ox,.009,.904),(.072,.067,.083),11,6,.043)
        oval(s,k,(ox,oy-.073,.883),(.011,.018,.025),8,5)
        for f in SIDES:
            oval(s,k,(ox+f*.063,oy+.017,.862),(.022,.042,.078),8,5)
            rod(s,k,(ox+f*.012,-.091,.917),(ox+f*.047,-.083,.914),.006,5)
        if pose%3:
            taper(s,k,[(ox,oy-.049,.872),(ox,oy-.052,.821),(ox,oy-.058,.781)],.044,.008,9)
        if crowned:
            drum(s,k,.077,.931,.977,15,(ox,oy,0))
            for i in range(7):
                a=tau*i/7
                oval(s,k,(ox+.076*sin(a),oy+.076*cos(a),.978),(.014,.014,.021),7,4)
        elif pose%4==0:drum(s,k,.12,.889,.907,20,(ox,oy,0))
        # Deeply cut eyelids, lips and turned curls remain legible beneath the hoods.
        shadow="ombre" if k!="apostle" else "gunmetal"
        for f in SIDES:
            oval(s,shadow,(ox+.025*f,-.089,.899),(.017,.006,.0054),8,4)
            tube(s,k,[(ox+u*f,v,t) for u,v,t in ((.008,-.093,.901),(.025,-.096,.906),(.045,-.086,.901))],.0045,5)
            taper(s,k,[(ox+.011*f,-.088,.878),(ox+.037*f,-.085,.863),(ox+.044*f,-.074,.835)],.009,.004,5)
            if h>2.32:
                for j in range(5):
                    v=.033+.012*j
                    tube(s,k,[(ox+f*(v+.006*cos(1.34*u)),-.074+j*.009+.009*sin(u),.935-u*.0145)
                            for u in range(8)],.011,6)
                for j in range(4):
                    x0=(j+.328)*.0121
                    if pose%3:
                        taper(s,k,[(ox+f*x0,-.079,.863),(ox+f*x0,-.089,.836),
                               (ox+f*x0*.81,-.083,.813),(ox+x0*f*.49,-.082,.769+.013*j)],.012,.0031,5)
        rod(s,shadow,(ox-.017,-.089,.856),(ox+.017,-.089,.856),.003,7)
        # Folds pulled across one shoulder and a deeply scalloped mantle edge.
        for j in range(4):
            tube(s,k,[(q*t*.128,-.107+.028*t*t,.726+.095*t*t+.033*t-.032*j)
                    for t in circle(-.89,.802,10)],.018-j*.0011,7)
        for j in range(8):
            u=-.118+j*.033
            pts=[]
            for t in circle(0,1,6):
                pts.append((u*(1-t*.32)+.02*q*t+.011*sin(4.6*t+pose),
                        -.093+u*u*3.2+.019*t+.007*cos(j+pose*t),.046+.511*t+.022*sin(j)))
            tube(s,k,pts,.0144+.004*cos(j+.6),6)
        oval(s,k,(-q*.063,-.121,.73),(.026,.017,.029),9,5)
        if h>1.56 and pose%3==2:
            box(s,k,(.087*q,-.132,.591),(.115,.053,.17),.116,.005,.193)
            box(s,shadow,(.087*q,-.164,.591),(.084,.007,.129),.116,.001,.193)
            beam(s,k,(.087*q,-.176,.542),(.087*q,-.181,.645),.016)
            beam(s,k,(.062*q,-.176,.606),(.114*q,-.181,.606),.016)
    for i in range(lo,len(s["v"])):
        a,b,c=s["v"][i]
        s["v"][i]=(x+a*h,y+b*h,z+c*h)

def cusp(s,k,x,y,z,w,h,steps=9):
    for f in SIDES:
        beam(s,k,(x+f*w,y,z),(x,y,z+h),.134,.153)
        for j in range(steps):
            t=(j+.42)/steps
            v=x+f*w*(1-t)
            b=z+t*h
            taper(s,k,[(v,y,b),(v+.164*f,y-.071,b+.114),(v+.134*f,y-.09,b+.276)],.087,.056,6)
    fleuron(s,k,x,y,z+h-.273,.129,1.029,4)

PORTALS=((-12.991,2.226,4.875,5.398,7.976,5),(0,2.436,5.892,6.062,9.122,6),
         (12.738,2.146,4.864,6.03,8.183,5))
def portal_radius(i,k):
    x,ri,ro,z,h,n=PORTALS[i]
    q=k/n
    return (ri+(ro-ri)*q,h-4.652*(1-q),-62.714-4.431*q)


def fleche_skin(s):
    # Full 7 x 7 m timber footprint inside the roof. The illuminated
    # stages step inward above the mortises in the lower truss.
    for i,(x,y,z) in enumerate(s["v"]):
        k=.804+.196*max(0,min(1,(40.317-z)/3.773))
        s["v"][i]=(x*k,y*k,z-.474*max(0,min(1,(z-44)*.342,(61-z)*.33)))
    return s

# Assembly: island
def island(root):
    for i,c in enumerate(("294cb1","a22d42","c2d9de","6196b5","e29231","784271","268590","283576")):
        paint(GLASS[i],c,.124,.307,1,.928)
    paint("deepblue","182979",.174,.257,1,.679)
    paint("midnight","181834",.144,.277,1,.431)
    paint("opalescence","c8d7dd",.173,.25,1,.48)
    paint("fire","ffce77",.02,.315,1,2.94)
    # Last half-metre consists of replaceable pavement, not foundations.
    s=skin()
    rect(s,"sole",-25.66,-72.36,-GRADE,25.68,APSE,-.204,.068)
    rect(s,"sole",22.41,4.65,-GRADE,53.91,38.91,-.205,.071)
    lo=len(s["v"])
    annulus(s,"sole",.051,EAST-APSE+1.46,-GRADE,-.205,98,(pi/2,pi*1.5))
    relocate(s,lo,0,APSE)
    rect(s,"flags",-25.56,-72.3,-.218,25.57,APSE,-.061,.039)
    rect(s,"flags",22.5,4.72,-.216,53.85,38.8,-.063,.036)
    lo=len(s["v"])
    annulus(s,"flags",.049,EAST-APSE+1.37,-.223,-.064,98,(pi/2,pi*1.5))
    relocate(s,lo,0,APSE)
    for i in range(2):
        z=-.031*(1-i)
        rect(s,"creil",-21.97+i*.24,-68.29+i*.385,z-.033,21.5-i*.24,-62.61,z,.016)
    for side in SIDES:
        for i in range(4):
            x=(23.19+.59*i)*side
            box(s,"sole",(x,-16.82,-.06),(.019,101.24,.009))
        for i in range(42):
            box(s,"sole",(side*24.24,-66+i*2.4,-.061),(2.38,.023,.014))
    for i in range(39):
        box(s,"sole",((i-19)*1.288,-70.25,-.063),(.015,3.9,.013))
    finish(s,"parvis",root)
    s=skin()
    rect(s,"joint",-22.87,-62.75,-.16,22.87,APSE,-.017)
    rect(s,"joint",-21.734,WEST,-.161,21.669,-62.736,-.044)
    lo=len(s["v"])
    annulus(s,"joint",.03,EAST-APSE,-.17,-.017,90,(pi/2,pi*1.5))
    for i in range(lo,len(s["v"])):
        x,y,z=s["v"][i]
        s["v"][i]=(x*22.87/(EAST-APSE),y,z)
    relocate(s,lo,0,APSE)
    finish(s,"pavement-bed",root)
    s=skin()
    rect(s,"creil",-24,-6.952,-.146,24,6.952,-.022)
    for f in SIDES:
        box(s,"liais",(f*23.489,0,-.017),(.988,6.355,.037),bevel=.012)
    finish(s,"transept-sills",root)

# Assembly: grandes_arcades
def grandes_arcades(root):
    def pier(fluted):
        s=skin()
        z0=6.93
        r=.748 if fluted else .684
        drum(s,"gris",1.07,.006,.331,8,bevel=.026)
        turn(s,"lambourde",[(1.03,.315),(.992,.413),(.879,.486),(.865,.539),(.897,.57),(.899,.668),
             (.837,.718),(.801,.72),(.763,.764),(.754,.805),(.791,.815),(.793,.903),
             (r,.959),(r,z0-.1),(.733,z0-.086),(.765,z0-.027),(.742,z0+.04)],40)
        for i in range(14):
            ring(s,"mortar",r-.009,1.12+i*.411,.012,36,5)
        if fluted:
            for j in range(8):
                a=j*tau/8
                x,y,_=radial(a,.693,0)
                shaft(s,"liais",x,y,.408,z0,.137,11)
        turn(s,"tuff",[(.742,z0),(.775,z0+.351),(.898,z0+.73),(.946,z0+.857),
                        (.949,z0+.92),(1.055,z0+1.052)],32)
        # Foliate bell with paired rows, alternating the leaves at the corners.
        for j in range(2):
            for i in range(12):
                a=tau*(i+j*.5)/12
                z=z0+.05+j*.32
                R=.798+j*.091
                rows=[]
                for h,t,w in ((0,-.051,.024),(.132,.003,.125),(.326,.054,.083),(.475,.124,.133),
                              (.519,.194,.102),(.446,.239,.063),(.391,.214,.015)):
                    rows.append([radial(a,R+t+d,z+h,b) for b,d in
                        ((-w,0),(0,.049),(w,0),(0,-.064))])
                loft(s,"chalk",rows,caps=True)
                for q in SIDES:
                    oval(s,"tuff",radial(a,R+.077,z+.238,q*.106),(.065,.067,.131),7,4)
        for w,z,h in ((2.03,7.89,.107),(2.18,7.996,.136),(2.09,8.13,.09)):
            box(s,"lambourde",(0,0,z+h/2),(w,w,h),bevel=.019)
        return s

    def upper(r,heights):
        s=skin()
        # Pier shafts picking up the ribs of the sexpartite vaults.
        for i in range(-heights,heights+1):
            a=i*.637
            x,y=.695*sin(a),.695*cos(a)
            shaft(s,"lambourde",x,y,8.105,22.606,.122 if i else .159,14)
            for h in (8.27,8.481,12.538,13.02,19.66,22.25):
                drum(s,"liais",.209,h,h+.108,16,(x,y,0))
        rect(s,"tuff",-.72,-.5,8.18,.72,.62,9.09,.028)
        return s

    def arcade(width):
        s=skin()
        r=width/2-.625
        for x in SIDES:
            box(s,"lambourde",(x*(r+.314),0,9.46),(.628,1.22,2.56))
        lunette(s,"lambourde",0,0,8.186,r,2.76,1.22,12.25,21)
        for y in SIDES:
            for k,(w,d,v) in enumerate(((.255,1.32,.04),(.217,1.41,.26),(.093,1.52,.468))):
                if y==1:continue
                ogee(s,("liais","lambourde","chalk")[k],0,0,8.2,r+v,2.69+v,w,d,23)
            tube(s,"liais",[(x,y*.687,8.19+z) for x,z in span(r+.17,2.87,23)],.085,8)
        rect(s,"liais",-width/2,-.651,10.61,-r,.651,12.287)
        rect(s,"liais",r,-.651,10.61,width/2,.651,12.287)
        for w,z,h in ((1.323,11.88,.12),(1.481,12.04,.142),(1.57,12.194,.105)):
            box(s,"tuff",(0,0,z),(width,w,h))
        return s

    def tribune(width):
        s=skin()
        r=width/2-.492
        for q in SIDES:
            box(s,"lambourde",(q*(r+.246),0,16.03),(.492,1.04,7.57))
            shaft(s,"liais",q*r,.498,12.31,15.498,.129)
        lunette(s,"lambourde",0,0,15.52,r,2.87,1.04,20.11,18)
        ogee(s,"liais",0,0,15.524,r-.058,2.76,.28,1.282,19)
        ogee(s,"chalk",0,0,15.524,r+.24,3.058,.098,1.364,19)
        pitch=(2*r-.12)/3
        for j in (-1,1):
            x=j*pitch*.5
            shaft(s,"lambourde",x,.065,12.25,15.492,.127,16)
            cap(s,"chalk",x,.065,15.277,.231,.283)
        for j in (-1,0,1):
            x=j*pitch
            lunette(s,"tuff",x,.065,15.496,pitch*.447,1.084,.302,17.458 if j else 17.839)
            ogee(s,"chalk",x,.065,15.48,pitch*.436,1.062,.127,.477,13)
        rose(s,"lambourde",0,.081,17.318,.384,.124,.464)
        for j in range(-2,3):
            x=j*(width-.923)/4
            shaft(s,"iron",x,.479,12.462,13.351,.031)
            if j<2:
                d=(width-.923)/8
                for g in SIDES:
                    tube(s,"apostle",[(x+d+g*d*(.513+.447*cos(t)),.495,12.741+.177*sin(t))
                             for t in circle(.198,1.969*pi,13)],.018,6)
        box(s,"brass",(0,.498,13.347),(width-.799,.063,.071))
        box(s,"iron",(0,.497,12.632),(width-.799,.053,.066))
        for z,h,d in ((12.41,.366,1.04),(19.846,.124,1.22),(19.968,.149,1.35),(20.117,.172,1.57)):
            box(s,"liais",(0,0,z),(width,d,h))
        return s

    for n in range(2):
        proto={}
        for side in SIDES:
            for bays in (NAOS,CHOEUR):
                for j,y in enumerate(bays):
                    if abs(y)!=XING and (j%2)==n:
                        at=(side*(7.18 if y<0 else 6.98),y,0)
                        for name in ("nave-pier","vault-respond"):
                            if name in proto:
                                repeat(proto[name],root,at,side*pi/2)
                            else:
                                s=pier(n) if name=="nave-pier" else upper(1,n+1)
                                proto[name]=finish(s,name,root,at,side*pi/2)
    for bays in (NAOS,CHOEUR):
        w=bays[1]-bays[0]
        for name,s in (("great-arch",arcade(w)),("tribune",tribune(w))):
            model=None
            for side in SIDES:
                for i,y in enumerate(bays[:-1]):
                    at=(side*(7.18 if y<0 else 6.98),y+w/2,0)
                    if model:repeat(model,root,at,side*pi/2)
                    else:model=finish(s,name,root,at,side*pi/2)

    models={}
    for j in range(5):
        a=pi/2+j*pi/5
        if j:
            x,y,z=radial(a,6.98,0)
            repeat(proto["nave-pier"],root,(x,y+APSE,0),a)
            repeat(proto["vault-respond"],root,(x,y+APSE,0),a)
        b=a+pi/10
        x,y,z=radial(b,6.98*cos(pi/10),0)
        chord=13.96*sin(pi/10)
        for name in ("round-arch","round-tribune"):
            if j:repeat(models[name],root,(x,y+APSE,0),b)
            else:
                s=arcade(chord) if name=="round-arch" else tribune(chord)
                models[name]=finish(s,name,root,(x,y+APSE,0),b)

# Assembly: cross_piers
def cross_piers(root):
    s=skin()
    for z,r,h in ((0,1.657,.453),(.453,1.52,.338),(.78,1.246,7.72),(8.5,1.05,14.18)):
        drum(s,"creil",r,z,z+h,16,bevel=.017)
    for j in range(16):
        a=j*tau/16
        r=(.291,.137,.192,.137)[j%4]
        x,y,_=radial(a,1.214,0)
        h=22.35 if j%4!=2 else 8.13
        shaft(s,"lambourde",x,y,.709,h,r,14)
        cap(s,"chalk",x,y,h-.46,r*1.567,.568,12)
        for z in (.816,7.721,8.079,12.17,19.91,21.712):
            if z<h:drum(s,"liais",r*1.21,z,z+.129,12,(x,y,0))
    specimen=None
    for a in range(4):
        u=(a+.5)*pi/2
        at=radial(u,XING*sqrt(2),0)
        if specimen:repeat(specimen,root,at,u-pi/4)
        else:specimen=finish(s,"crossing-pier",root,at,u-pi/4)
    # Second register: smaller shafts, outer engaged responds and side arcades.
    stations=[(side*pi/2,y,0) for side in SIDES for y in NAOS+CHOEUR]
    stations+=[(pi/2+j*pi/10,APSE,0) for j in range(1,10)]
    for j in range(2):
        s=skin()
        drum(s,"tuff",.89,0,.344,8,bevel=.019)
        turn(s,"lambourde",[(.832,.32),(.813,.436),(.762,.54),(.769,.627),(.643,.688),(.642,.739),
             (.687,.794),(.598,.884),(.598,6.938),(.644,6.955),(.645,7.093),(.609,7.139),
             (.7,7.67),(.821,7.969),(.925,8.041),(.922,8.176)],28)
        for a in circle(0,tau,12)[:-1]:
            x,y,_=radial(a,.63,0)
            if j:
                shaft(s,"creil",x,y,.488,7.369,.091)
            tube(s,"liais",[radial(a,r,h) for r,h in ((.593,7.129),(.703,7.528),(.831,7.79),(.785,7.973))],.094,8)
        drum(s,"tuff",.993,8.12,8.221,8)
        model=None
        for i,(a,y,z) in enumerate(stations):
            if i%2!=j:continue
            x,v,_=radial(a,12.582,0)
            at=(x,v+y,0)
            if model:repeat(model,root,at,a)
            else:model=finish(s,"aisle-pier",root,at,a)
    # Three successive transverse bays along each arm.
    for section in (7.5,12.79,17.974):
        for side in SIDES:
            s=skin()
            w=5.392 if section<17 else 4.86
            for f in SIDES:
                o=len(s["v"])
                u=section+w/2
                for m in (-1,1):
                    x=m*(w/2-.369)
                    rect(s,"liais",x-.369,-.616,8.069,x+.369,.62,20.255)
                    shaft(s,"chalk",x,.682,8,20.146,.142)
                lunette(s,"creil",0,0,8.094,w/2-.698,2.633,1.179,12.486)
                ogee(s,"lambourde",0,0,8.116,w/2-.729,2.491,.284,1.381)
                rect(s,"liais",-w/2,-.664,12.08,w/2,.683,12.574)
                rect(s,"creil",-w/2,-.572,12.59,w/2,.576,20.29)
                for i in range(3):
                    x=(i-1)*1.21
                    box(s,"ombre",(x,.569,14.522),(1.093,.102,3.838))
                    lunette(s,"ombre",x,.569,16.41,.545,1.154,.106)
                    ogee(s,"tuff",x,.613,16.43,.528,1.144,.109,.276)
                    shaft(s,"lambourde",x-.564,.63,12.655,16.44,.1)
                box(s,"liais",(0,0,20.18),(w,1.483,.264))
                relocate(s,o,side*u,f*XING,pi if f<0 else 0)
            finish(s,"cross-aisle",root)

# Assembly: clerestory
def clerestory(root):
    def flying_wall(w,plain):
        s=skin()
        r=w/2
        rect(s,"creil",-r,-.595,20.16,r,.59,22.139)
        for side in SIDES:
            x=r-.344
            box(s,"lutece",(side*x,0,28.099),(.698,1.161,12.019))
            shaft(s,"liais",side*(r-.59),-.591,22.16,29.41,.123)
        t=30.15
        lunette(s,"lutece",0,.056,t,r-.686,2.91,1.061,34.831,16)
        ogee(s,"tuff",0,0,t,r-.716,2.96,.232,1.313,16)
        fork(s,0,-.147,22.55,w-1.47,8.77,plain)
        rect(s,"lambourde",-r,-.337,22.07,r,.613,22.635,.021)
        # Recessed backing between the stone archivolts and glass returns.
        box(s,"ombre",(0,-.147,26.172),(w-1.303,.024,7.961))
        lunette(s,"ombre",0,-.147,30.15,r-.622,2.903,.021)
        for z,h,d in ((21.944,.131,1.297),(22.27,.133,1.486),(33.841,.135,1.273),
                      (34.139,.349,1.522),(34.485,.168,1.689),(34.609,.139,1.791)):
            box(s,"tuff",(0,-.041,z),(w,d,h))
        for j in range(12):
            x=w*((j+.5)/12-.5)
            box(s,"liais",(x,-.743,34.18),(.265,.274,.362),tilt=.247,bevel=.022)
        rect(s,"tuff",-r,-.822,34.82,r,-.661,35.003)
        rect(s,"chalk",-r,-.847,35.419,r,-.606,EAVES,.019)
        for j in range(7):
            x=w*((j+.5)/7-.5)
            blossom(s,"tuff",x,-.726,35.19,w/14.4)
        box(s,"lead",(0,.326,34.815),(w,1.825,.235))
        return s

    def segments(grid,r,model,s):
        w=grid[1]-grid[0]
        for side in SIDES:
            for y1,y2 in zip(grid,grid[1:]):
                at=side*r,(y1+y2)/2,0
                if model:repeat(model,root,at,side*pi/2)
                else:model=finish(s,"nave-window",root,at,side*pi/2)
        return model
    for grid in (NAOS,CHOEUR):
        segments(grid,CLERE-.594,None,flying_wall(grid[1]-grid[0],True))
    # Reverse transept faces have single lancets and a circular opening.
    for side in SIDES:
        for j,x in enumerate((10.112,15.455,20.329)):
            w=(5.385,5.314,4.533)[j]
            s=skin()
            for f in SIDES:
                box(s,"lutece",(f*(w/2-.392),0,27.31),(.811,1.14,14.82))
                shaft(s,"chalk",f*(w/2-.701),-.62,21.413,29.71,.113)
            rect(s,"creil",-w/2,-.581,20.101,w/2,.573,22.465)
            rect(s,"ombre",-.5*w,-.119,22.419,w/2,-.103,32.457)
            if j<2:
                bull(s,"lapis",0,-.42,24.302,1.28,.095)
                rose(s,"tuff",0,-.491,24.302,1.29,.136,.269)
                rose(s,"liais",0,.005,24.302,1.217,.188,.317)
                foil(s,"liais",0,.126,24.302,1.098,.119,6,11)
                bull(s,"night",0,-.055,24.302,1.233,.087)
                for k in range(8):
                    a=tau*k/8
                    shaft(s,"liais",k*.419-1.447,.263,26.216,29.699,.03)
                    rod(s,"creil",(.311*sin(a),.139,24.302+.311*cos(a)),(1.127*sin(a),.139,24.302+1.127*cos(a)),.05,7)
                rose(s,"tuff",0,.189,24.302,.342,.107,.196)
                lancets(s,0,-.135,26.252,1.269,3.242,1.55,True)
                rect(s,"midnight",-1.301,.162,26.211,1.301,.232,29.435)
                lunette(s,"midnight",0,.199,29.427,1.31,1.614,.038)
                for k in range(11):
                    box(s,"iron",(0,.257,26.298+k*.312),(2.631,.041,.031))
                    if side>0:
                        for u in range(8):
                            g=GLASS[(k*3+u)%8] if u in (2,5) or k in (3,8) else ("midnight" if (k+u)%2 else "indigo")
                            box(s,g,((u-3.5)*.289,.256,26.415+k*.29),(.265,.023,.272))
                if side>0:
                    for k in range(3):
                        t=26.917+k*1.037
                        bull(s,GLASS[1+3*k],0,.285,t,.404,.042,24)
                        rose(s,"gold",0,.312,t,.367,.027,.034,22)
                        for l in range(8):
                            a=l*pi/4
                            bull(s,"opal",.327*cos(a),.338,t+.327*sin(a),.039,.017,7)
                        bull(s,"or",0,.347,t+.12,.106,.02,11)
                        peak(s,"azure",0,.349,t-.241,.163,.312,.024)
                for k in range(3):
                    ogee(s,"liais",0,.378,29.416,1.231+.127*k,1.501+.146*k,.143,.337)
            else:
                rect(s,"creil",-1.648,-.21,22.234,1.648,.379,30.491)
                lunette(s,"creil",0,.076,29.685,1.491,2.227,.606)
                ogee(s,"liais",0,.358,29.615,1.399,2.081,.164,.284,19)
                for f in (-1,0,1):
                    shaft(s,"liais",1.364*f,.379,22.382,29.714,.098,11)
                lancets(s,0,-.418,22.508,1.393,6.931,2.02,True)
            lunette(s,"lutece",0,0,29.741,w/2-.79,2.762,1.167,34.556)
            ogee(s,"liais",0,0,29.741,w/2-.803,2.851,.263,1.367)
            for z,h,d in ((21.985,.183,1.374),(22.34,.153,1.47),(33.941,.236,1.296),
                          (34.177,.174,1.52),(34.562,.611,1.743),(35.46,.151,1.634)):
                box(s,"liais",(0,0,z),(w,d,h))
            for i in range(7):
                blossom(s,"tuff",w*((i+.5)/7-.5),-.656,35.134,w/14.35)
            piece=finish(s,"transept-bay",root,(side*x,-XING,0))
            repeat(piece,root,(side*x,XING,0),pi)

    model=None
    for j in range(5):
        a=pi/2+(j+.5)*pi/5
        r=7.13*cos(pi/10)
        x,y,z=radial(a,r,0)
        at=(x,y+APSE,0)
        if model:repeat(model,root,at,a)
        else:model=finish(flying_wall(14.26*sin(pi/10),False),"chevet-bay",root,at,a)

# Assembly: side_aisles
def side_aisles(root):
    def passage(w,blind=False):
        s=skin()
        r=w/2
        for side in SIDES:
            x=side*(r-.38)
            box(s,"creil",(x,0,5.931),(.798,1.282,11.92))
            shaft(s,"liais",x,.713,.03,8.024,.376,16)
        ogee(s,"liais",0,.08,7.994,r-.764,2.379,.302,1.615)
        lunette(s,"lambourde",0,0,7.994,r-.721,2.479,1.36,12.873)
        if blind:rect(s,"creil",-r,-.156,0,r,.164,10.768)
        for z,h,d in ((11.942,.164,1.59),(12.25,.198,1.726)):
            box(s,"liais",(0,0,z),(w,d,h))
        return s
    def upper(w,big):
        r=w/2
        s=skin()
        # The upper walk has its own roof and parapet below the flyers.
        rect(s,"liais",-r,-.558,12.731,r,.555,13.809)
        for side in SIDES:
            box(s,"lutece",(side*(r-.441),0,16.707),(.891,1.033,7.642))
            shaft(s,"tuff",side*(r-.731),-.553,13.138,18.093,.113)
        rect(s,"ombre",-r,-.057,13.747,r,-.024,19.92)
        if big:
            fork(s,0,-.04,13.681,min(w-1.224,3.37),4.828)
        else:lancets(s,0,-.04,13.803,1.632,3.849,2.159,True)
        lunette(s,"lutece",0,0,17.754,r-.87,2.204,1.052,20.562)
        ogee(s,"liais",0,0,17.754,r-.882,2.258,.24,1.29)
        for z,d,h in ((13.73,1.35,.18),(19.997,1.27,.191),(20.309,1.452,.43),
                      (20.65,1.728,.255),(21.584,1.431,.156)):
            box(s,"tuff",(0,0,z),(w,d,h))
        for i in range(8):
            x=w*((i+.5)/8-.5)
            box(s,"liais",(x,-.737,20.204),(.259,.373,.392),tilt=.29)
            blossom(s,"tuff",x,-.604,21.146,.391)
        return s

    for grid in (NAOS,CHOEUR):
        w=grid[1]-grid[0]
        specimens={}
        for side in SIDES:
            for j,(y1,y2) in enumerate(zip(grid,grid[1:])):
                y=(y1+y2)/2
                for r,sid in ((17.64,"side-arch"),(12.86,"gallery-roof")):
                    a=side*pi/2
                    at=(r*side,y,0)
                    if sid in specimens:repeat(specimens[sid],root,at,a)
                    else:
                        s=passage(w) if r>14 else upper(w,y>0)
                        specimens[sid]=finish(s,sid,root,at,a)
                if y<-50:continue
                if "aisle-cover" in specimens:repeat(specimens["aisle-cover"],root,(0,y,0),a)
                else:
                    s=skin()
                    rect(s,"lambourde",-w/2,-17.9,10.574,w/2,-7.63,11.83)
                    rect(s,"marne",-w/2,-13.37,11.817,w/2,-7.666,12.182)
                    rect(s,"lead3",-w/2,-12.89,20.17,w/2,-7.45,20.544)
                    for i in range(6):
                        x=w*((i+.5)/6-.5)
                        box(s,("lead","lead3","lead2","lead","lead2","lead")[i],(x,-10.189,21.05),
                            (w/6,5.279,.157),tilt=.278)
                        beam(s,"solder",(x-w/12,-12.748,20.429),(x-w/12,-7.68,21.883),.049,.095)
                        box(s,("lead","lead3","lead2")[i%3],(x,-17.806,12.684),
                            (w/6,9.143,.131),tilt=.165)
                        beam(s,"solder",(x-w/12,-22.291,12.038),(x-w/12,-13.292,13.542),.065,.073)
                    rect(s,"lead3",-w*.5,-23.064,11.68,w*.5,-22.21,12.064)
                    specimens["aisle-cover"]=finish(s,"aisle-cover",root,(0,y,0),a)
    # Five glazed bays of the tribune turn independently from the
    # ten secondary arcade supports and fifteen outer radial cells.
    for n,r,name in ((15,17.59,"apse-gallery"),(15,17.612,"apse-arch")):
        w=2*r*sin(pi/(2*n))
        piece=None
        for j in range(n):
            a=pi/2+(j+.5)*pi/n
            x,y,z=radial(a,r*cos(pi/(2*n)),0)
            if piece:repeat(piece,root,(x,y+APSE,0),a)
            else:piece=finish(upper(w,True) if name=="apse-gallery" else passage(w),name,root,(x,y+APSE,0),a)
    s=skin()
    for ri,ro,z,h,sl in ((7,17.64,10.651,1.187,0),(7,17.59,11.778,.423,0),
                        (17.821,24.89,13.238,.164,-.157),(7.07,17.69,21.773,.136,-.134)):
        k="lead" if sl else "creil"
        m=15 if ro>14 else 5
        for j in range(m):
            aa=circle(pi/2+pi*j/m,pi/2+pi*(j+1)/m,5)
            rows=[]
            for u,a in enumerate(aa):
                b=pi/2+pi*(j+.5)/m
                pts=[]
                for x,t in ((ri,0),(ro,0),(ro,h),(ri,h)):
                    d=x*cos(pi/(m*2))/cos(a-b)
                    pts.append(radial(a,d,z+t+(x-ri)*sl))
                rows.append(pts)
                if sl:beam(s,"solder",pts[2],pts[3],.069,.103)
            loft(s,k,rows,caps=True,smooth=False)
    finish(s,"ambulatory-decks",root,(0,APSE,0))

# Assembly: arcs_boutants
def arcs_boutants(root):
    def arc(s,r0,r1,z0,z1,t,drop,deep):
        # The gutter is straight. The soffit is a separate curved intrados
        # with a steep tangent at the outer support, not a diagonal strut.
        def station(a):
            x=1-(1-a)**1.735
            r=r0+x*(r1-r0)
            h=z0+(z1-z0)*x
            edge=h-.559-deep*(1-x)**5-drop*a**3.96
            return (r,h,edge)
        for j in range(23):
            rows=[]
            m=("creil","lutece","marne","creil","creil","liais")[j%6]
            for a in circle((j+.002)/23,(j+.999)/23,3):
                r,h,v=station(a)
                rows.append([(u,-r,z) for u,z in ((-t,v),(t,v),(t,h),(-t,h))])
            loft(s,m,rows,smooth=False,caps=True)
        for side in SIDES:
            x=side*(t-.054)
            beam(s,"tuff",(x,-r0,z0+.087),(x,-r1,z1+.087),.17,.176)
            tube(s,"liais",[(x,-r,u+.084) for r,h,u in [station(a) for a in circle(0,1,41)]],.107,7)
        beam(s,"tarnish",(0,-r0,z0),(0,-r1,z1),2*t-.217,.097)

    def straight(nave):
        s=skin()
        r=21.26 if nave else 22.38
        h=22.39 if nave else 17.439
        arc(s,7.63,r,31.167 if nave else 30.41,h,.376 if nave else .39,5.812,2.22)
        arc(s,13.098,r,20.07,15.583,.297,2.31,.52)
        if not nave:arc(s,7.65,r,27.889,15.28,.302,2.1,.684)
        rect(s,"liais",-.423,-8.254,20.142,.421,-7.49,34.63)
        shaft(s,"creil",0,-8.21,21.989,33.85,.144)
        if not nave:
            rect(s,"creil",-.47,-13.662,12.85,.47,-12.85,20.65)
        for side in SIDES:
            shaft(s,"liais",side*.345,-7.85,21.664,33.904,.132)
        # Buttress bodies pass through the roof line to partition each chapel.
        rect(s,"creil",-.513,-23.71,0,.513,-17.156,12.185)
        rect(s,"gris",-.775,-23.99,0,.775,-17.01,.98,.053)
        rect(s,"liais",-.748,-23.871,.972,.748,-17.15,1.243,.046)
        rect(s,"creil",-.768,-(r+1.04),11.89,.768,-r+1.91,h+.652)
        for side in SIDES:
            shaft(s,"liais",side*.597,-(r+.949),12.324,h+.716,.137)
        for z,w,d in ((11.9,1.92,3.327),(12.286,1.77,3.03),(h,1.68,3.102),(h+.452,1.743,3.146)):
            box(s,"liais",(0,-r+.469,z),(w,d,.237),bevel=.035)
        for i in range(3):
            x=(i-1)*.528
            box(s,"tuff",(x,-r-.949,h+.218),(.35,.528,.32),tilt=.342)
        rect(s,"creil",-.393,-r-.53,h+.38,.393,-r+.83,h+2.523)
        for i in range(4):
            l=len(s["v"])
            peak(s,"liais",0,-.486,h+2.231,.53,1.159,.195)
            lunette(s,"ombre",0,-.591,h+2.018,.239,.714,.023)
            rect(s,"ombre",-.22,-.571,h+.651,.22,-.541,h+2.09)
            ogee(s,"chalk",0,-.543,h+2.018,.228,.697,.108,.11,8)
            for side in SIDES:
                shaft(s,"liais",side*.36,-.45,h+.549,h+2.291,.077)
                beam(s,"chalk",(side*.465,-.586,h+2.231),(0,-.586,h+3.435),.127,.122)
            relocate(s,l,0,-r,pi*i/2)
        if nave:
            fleuron(s,"tuff",0,-r,h+2.373,.492,1.566,3)
            gargoyle(s,"tarnish",0,-r-.962,h+.336,.982)
        else:
            fleuron(s,"tuff",0,-r,h+2.694,.492,4.383,7)
            for side in SIDES:fleuron(s,"creil",side*.554,-r-.719,h+.481,.196,2.363,3)
        return s
    for stations,nave in ((NAOS[2:-1],True),(CHOEUR[1:-1],False)):
        s=straight(nave)
        model=None
        for side in SIDES:
            for y in stations:
                if model:repeat(model,root,(0,y,0),side*pi/2)
                else:model=finish(s,"flying-buttress" if nave else "choir-buttress",root,(0,y,0),side*pi/2)

    proto=None
    for j in range(6):
        a=pi/2+j*pi/5
        b=(.19,.637,1.241,1.901,2.505,2.951)[j]+pi/2
        x0,y0,_=radial(a,7.322,0)
        x1,y1,_=radial(b,24.17,0)
        dist=hypot(x1-x0,y1-y0)
        u=atan2(x1-x0,y0-y1)
        s=skin()
        arc(s,0,dist,30.72,21.034,.462,6.721,2.11)
        arc(s,0,dist,28.277,15.768,.353,2.619,.913)
        arc(s,9.753,dist-.91,19.395,16.17,.272,2.498,1.261)
        rect(s,"liais",-.397,-.991,20.239,.397,.451,34.62)
        finish(s,"radiating-flyer",root,(x0,y0+APSE,0),u)
        if j:
            repeat(proto,root,(x1,y1+APSE,0),b)
            continue
        s=skin()
        rect(s,"creil",-.794,-1.19,0,.794,4.872,12.429)
        rect(s,"lutece",-.914,-.884,12.117,.914,2.791,19.953)
        rect(s,"lutece",-.79,-.644,19.673,.79,2.028,21.228)
        for z,h,w in ((.03,.816,2.24),(.831,.179,2.113),(11.93,.219,1.958),(12.232,.167,2.029),
                      (19.826,.237,2.107),(21.135,.197,1.902)):
            box(s,"liais",(0,.601,z+h/2),(w,3.016,h),bevel=.035)
        for k in range(4):
            l=len(s["v"])
            for side in SIDES:
                shaft(s,"chalk",side*.558,-.59,21.284,24.193,.103)
                fleuron(s,"liais",side*.684,-.664,24.05,.168,2.617,5)
                beam(s,"liais",(side*.69,-.63,24.03),(0,-.63,25.82),.149,.172)
            peak(s,"creil",0,-.544,24.06,.682,1.718,.256)
            ogee(s,"trumeau",0,-.613,23.65,.447,.859,.149,.257)
            blossom(s,"tuff",0,-.688,24.667,.291)
            relocate(s,l,0,.379,pi*k/2)
        rect(s,"creil",-.275,.076,21.111,.275,.617,29.588)
        fleuron(s,"tuff",0,.369,29.189,.392,2.879,7)
        for v in SIDES:
            fleuron(s,"liais",v*.852,2.323,20.107,.293,3.39,5)
        gargoyle(s,"tarnish",0,-1.02,12.201)
        proto=finish(s,"apsidal-spur",root,(x1,y1+APSE,0),b)

# Assembly: chevet_fillets
def chevet_fillets(root):
    model=None
    for j in range(16):
        a=pi/2+j*pi/15
        x,y,_=radial(a,17.69,0)
        at=(x,y+APSE,0)
        if model:
            repeat(model,root,at,a)
            continue
        s=skin()
        for k in SIDES:
            o=len(s["v"])
            shaft(s,"liais",.288*k,-.829,11.564,20.128,.127)
            shaft(s,"liais",.13*k,-.837,19.729,22.452,.099)
            beam(s,"liais",(k*.408,-.678,21.33),(0,-.678,23.123),.145,.204)
            beam(s,"liais",(.393*k,-.734,19.392),(1.812*k,-.734,21.788),.146,.207)
        fleuron(s,"liais",0,-.246,22.046,.366,2.94,6)
        rect(s,"lutece",-.307,-.736,12.216,.307,.637,21.668)
        peak(s,"liais",0,-.343,21.486,.372,1.431,.77)
        gargoyle(s,"tarnish",0,-.667,20.528,.823)
        model=finish(s,"chevet-pinnacle",root,at,a)
    s=skin()
    for j in range(5):
        a=pi/2+(j+.5)*pi/5
        l=len(s["v"])
        for row in range(4):
            for k in range(14-row%2):
                x=(k-6.5+(row%2)*.5)*.302
                box(s,"creil" if (k+row)%2 else "gris",(x,-7.411,33.062+row*.208),(.279,.089,.146))
        shaft(s,"liais",-2.211,-7.442,21.984,35.71,.181)
        fleuron(s,"tuff",-2.21,-7.442,35.438,.196,1.63)
        relocate(s,l,0,APSE,a)
    finish(s,"chequer-frieze",root)

# Assembly: chapelles
def chapelles(root):
    def light(w,ray,door=False):
        s=skin()
        r=w*.5
        a=min(2.18,r-(.389 if ray else .542))
        for side in SIDES:
            box(s,"creil",(side*(r+a)*.5,0,6.113),(r-a+.03,1.138,12.226))
            shaft(s,"liais",side*(a+.153),-.593,1.761,7.305,.139)
            shaft(s,"lambourde",side*(a+.128),.621,1.64,7.32,.169)
        for z,d,h in ((.431,1.423,.884),(1.063,1.274,.384),(1.596,1.178,.732),
                      (1.937,1.426,.164),(2.079,1.637,.118)):
            if not door:box(s,"gris" if z<1 else "tuff",(0,0,z),(w,d,h))
        lunette(s,"lutece",0,0,7.021,a,3.163,1.12,11.873,20)
        for q in SIDES:
            ogee(s,"liais",0,.569*q,7.021,a,3.144,.204,.301,21)
            ogee(s,"chalk",0,.709*q,7.021,a+.227,3.358,.096,.147,21)
        rect(s,"ombre",-a,-.288,2.011,a,-.26,7.419)
        lunette(s,"ombre",0,-.272,7.014,a,3.198,.022)
        if door:
            rect(s,"wine",-1.514,-.427,.024,1.514,.264,4.073,.045)
            for t in range(11):
                box(s,"brass",((t-5)*.268,-.463,2.064),(.023,.088,3.967))
            peak(s,"trumeau",0,-.493,4.072,1.676,2.051,.322)
            for t in SIDES:
                shaft(s,"chalk",1.42*t,-.775,.043,4.073,.174)
                beam(s,"liais",(1.71*t,-.778,4.02),(0,-.778,6.776),.269,.312)
            bull(s,"lapis",0,-.414,7.638,1.393,.222)
            rose(s,"liais",0,-.587,7.638,1.354,.184,.295)
            foil(s,"chalk",0,-.659,7.638,1.32,.072,6)
        else:
            for j in range(4):
                x=(j-1.5)*a*.471
                lancets(s,x,-.269,2.149,a*.204,3.646,.856,False)
            for q in SIDES:
                b=a*.472*q
                ogee(s,"tuff",b,-.319,5.763,a*.465,2.027,.105,.402)
                for side in SIDES:
                    x=b+side*a*.177
                    bull(s,"lapis",x,-.435,6.822,a*.173,.042,15)
                    rose(s,"liais",x,-.475,6.822,a*.161,.059,.106,17)
            for d in (-1,1):
                bull(s,"lapis" if d==-1 else "berry",0,-.276+d*.052,8.09,a*.51,.046)
                rose(s,"liais",0,-.291+d*.138,8.09,a*.51,.093,.265)
                foil(s,"tuff",0,-.312+d*.184,8.09,a*.48,.051,6)
        for z,wid,h in ((11.364,1.323,.132),(11.571,1.515,.315),(11.893,1.62,.204),(12.871,1.46,.178)):
            box(s,"liais",(0,0,z),(w,wid,h))
        for k in range(7):
            x=w*((k+.5)/7-.5)
            foil(s,"liais",x,-.574,12.355,w/15.24,.074,4,6)
            box(s,"tuff",(x,-.773,11.474),(.343,.246,.372),tilt=.276)
        # Pierced gable before the balustrade.
        for q in SIDES:
            beam(s,"liais",(q*(a+.312),-.852,7.013),(0,-.852,13.576),.17,.281)
            beam(s,"chalk",(q*(a+.393),-.872,7.016),(0,-.872,13.723),.109,.171)
            for v in range(12):
                u=(v+.529)/12
                x=q*(a+.412)*(1-u)
                z=7.118+6.615*u
                taper(s,"liais",[(x,-.873,z),(x+q*.173,-.912,z+.174),(x+q*.128,-.918,z+.279)],.104,.037,6)
        rose(s,"tuff",0,-.882,11.326,.379,.088,.187,24)
        foil(s,"chalk",0,-.968,11.32,.376,.043,4,7)
        fleuron(s,"liais",0,-.863,13.196,.103,.884,3)
        gargoyle(s,"tarnish",r-.158,-.543,11.87,.726)
        return s
    for grid in (NAOS[2:],CHOEUR):
        proto=None
        for side in SIDES:
            for j,(y0,y1) in enumerate(zip(grid,grid[1:])):
                at=(side*22.766,(y0+y1)/2,0)
                a=side*pi/2
                if side==-1 and y0>0 and j==2:
                    finish(light(y1-y0,False,True),"red-door",root,at,a)
                elif proto:repeat(proto,root,at,a)
                else:proto=finish(light(y1-y0,False), "chapel-window",root,at,a)
    # An elliptical spring follows the larger depth of the axial chapel.
    def point(j):
        a=pi/2+j*pi/15
        u,v,_=radial(a,22.766,0)
        return (u,APSE+v*(EAST-APSE-.861)/22.766)
    for j in range(15):
        x0,y0=point(j)
        x1,y1=point(j+1)
        a=atan2(y1-y0,x1-x0)
        w=hypot(y1-y0,x1-x0)
        at=((x1+x0)/2,(y1+y0)/2,0)
        if not j:
            original=w
            specimen=finish(light(w,True),"ray-chapel",root,at,a)
        else:repeat(specimen,root,at,a,(w/original,1,1))
        s=skin()
        rect(s,"creil",-.35,-.968,.255,.35,4.943,12.227)
        rect(s,"gris",-.527,-1.036,.01,.527,4.98,1.128,.024)
        shaft(s,"tuff",0,-.956,.197,11.314,.198)
        fleuron(s,"liais",0,-.47,12.323,.261,3.63)
        if j%3!=1:
            for q in SIDES:
                beam(s,"liais",(.603*q,-.66,12.284),(0,-.66,13.91),.119,.172)
        finish(s,"radial-septum",root,(x0,y0,0),pi/2+j*pi/15)


# Assembly: ogives
def ogives(root):
    def vault(corners,deep,mid,crest,spring=22.159,end=0):
        s=skin()
        # Each web interpolates a pointed formeret to its own crown.
        # Neighbouring webs share an identical diagonal boundary.
        for i,A in enumerate(corners):
            B=corners[(i+1)%len(corners)]
            across=abs(A[1]-B[1])<.01
            r=hypot(A[0]-B[0],A[1]-B[1])*.5
            top=(crest if across else mid)-spring
            path=span(r,top,16)
            # The terminal formeret opens clear of the whole transept rose.
            if end=="west" and i==0:
                path=[(r*t,(33.121-spring)*(1-abs(t)**3.787)**.443) for t in circle(-1,1,48)]
            elif end and end!="west" and not across and A[0]*end>0 and B[0]*end>0:
                path=[(r*t,(34.396-spring)*(1-abs(t)**2.97)**.45) for t in circle(-1,1,48)]
            def pt(a,x,z):
                f=1-sin(a)
                t=cos(a)
                v=.5+x*.5/r
                return (t*(A[0]*(1-v)+B[0]*v),t*(A[1]*(1-v)+B[1]*v),spring+z*f+(deep-spring)*(1-f))
            rows=[[pt(a,x,z) for x,z in path] for a in circle(0,pi/2,23)[:-1]]
            rows.append([(0,0,deep)])
            loft(s,"lambourde",[row[::-1] for row in rows],closed=False,smooth=True)
            p=[(x,y,z-.086) for x,y,z in rows[0]]
            tube(s,"liais",p,.198 if across else .111,10)
            if across:
                for side in SIDES:
                    tube(s,"creil",[(x,y+side*.17,z-.023) for x,y,z in p],.094,8)
            ang=atan2(A[1],A[0])
            line=[(A[0]*cos(a),A[1]*cos(a),spring+(deep-spring)*sin(a)-.07) for a in circle(0,pi/2,30)]
            tube(s,"gris",line,.148,12)
            tube(s,"gris",[(x,y,z-.148) for x,y,z in line],.134,11)
            for side in SIDES:
                tube(s,"creil",[(x-.155*side*sin(ang),y+.155*side*cos(ang),z-.061) for x,y,z in line],.077,8)
                tube(s,"ombre",[(x-.197*side*sin(ang),y+.197*side*cos(ang),z-.139) for x,y,z in line],.054,8)
        turn(s,"tuff",[(0,deep-.507),(.45,deep-.48),(.624,deep-.312),(.607,deep-.214),(.549,deep+.031)],32)
        ring(s,"brass",.318,deep-.476,.043,28,7)
        for j in range(12):
            a=tau*j/12
            oval(s,"gold",radial(a,.267,deep-.504),(.089,.087,.071),8,4)
            a+=pi/12
            tan=1 if j%2 else -1
            tube(s,"brass",[radial(a,v,deep+w,tan*d) for v,w,d in ((.161,-.522,0),(.572,-.421,.119),
                    (.632,-.302,.019),(.72,-.221,-.074))],.036,7)
        drum(s,"azure",.231,deep-.518,deep-.407,24)
        ring(s,"gold",.213,deep-.518,.036,28,7)
        for j in range(7):
            a=j*tau/7
            oval(s,"gold",radial(a,.116,deep-.52),(.037,.041,.019),7,4)
        return s
    # The westernmost six-part vault straddles the tribune. The
    # last choir bay in the east belongs to the radiating hemicycle.
    s=vault([(-6.191,-5.378),(6.191,-5.378),(6.191,1.524),(6.731,6.842),(-6.731,6.842),(-6.191,1.524)],
             33.078,32.68,33.051,22.159,"west")
    finish(s,"organ-web",root,(0,-56.932,0))
    for grid in (NAOS,CHOEUR):
        l=grid[1]-grid[0]
        r=6.731 if grid[0]<0 else 6.548
        for j in range(1,len(grid),2):
            if j==len(grid)-1:break
            idx=j+(1 if grid[0]<0 else 0)
            at=(0,grid[idx],0)
            if j==1:
                points=[(-r,-l),(r,-l),(r,0),(r,l),(-r,l),(-r,0)]
                piece=finish(vault(points,33.312,32.709,33.155),"six-web",root,at)
            else:repeat(piece,root,at)

    for x in (0,12.777,-12.777,20.014,-20.014):
        R=7.59 if not x else 5.202 if abs(x)<18 else 2.047
        q=[(-R,-7.282),(R,-7.282),(R,7.282),(-R,7.282)]
        if x and abs(x)<18:
            q=[(-R,-7.282),(0,-7.282),(R,-7.282),(R,7.282),(0,7.282),(-R,7.282)]
        s=vault(q,33.302,33.033,33.102,22.159,x if abs(x)>18 else 0)
        if not x:
            for r,z,m in ((1.463,32.973,"liais"),(1.379,32.918,"gold"),(1.278,32.884,"chalk"),
                          (1.166,32.854,"brass"),(1.057,32.831,"lapis")):
                drum(s,m,r,z,z+.22,64)
                ring(s,"gold",r,z+.011,.049,64,8)
            for j in range(4):
                a=(j+.5)*pi/2
                u,v,_=radial(a,1.587,0)
                oval(s,"brass",(u,v,32.977),(.371,.421,.192),15,9,.036)
                oval(s,"gold",(u,v,32.754),(.183,.159,.193),17,11,.015)
                for f in SIDES:
                    for k in range(7):
                        t=k/7
                        taper(s,"gold" if k%2 else "brass",[radial(a,1.47,32.829,.197*f),
                           radial(a,1.509+.286*t,32.88,(.327+.155*t)*f),radial(a,1.396+.182*t,32.883,(.607-.145*t)*f)],.079,.017,8)
            for j in range(24):
                a=tau*j/24
                for d in (.437,.751):
                    xx,yy,_=radial(a,d,0)
                    drum(s,"gold",.045,32.798,32.86,5,(xx,yy,0))
            box(s,"chalk",(0,0,32.776),(.104,1.496,.107))
            box(s,"chalk",(0,.311,32.776),(.675,.107,.107))
        finish(s,"crossing-web",root,(x,0,0))
    ponts=[radial(pi/2+j*pi/5,6.668,0)[:2] for j in range(6)]
    ponts+=[(-6.548,CHOEUR[-2]-APSE),(6.548,CHOEUR[-2]-APSE)]
    finish(vault(ponts,33.291,32.64,33.155),"choir-fan",root,(0,APSE,0))
    s=skin()
    for w,g in ((6.87,NAOS),(6.63,CHOEUR)):
        for f in SIDES:
            for y in (g[0],g[-1]):
                rect(s,"creil",f*w-.405,y-.432,21.764,f*w+.393,y+.439,33.657)
        rect(s,"gris",-w,g[0],33.369,w,g[-1],34.721)
    rect(s,"joint",-22.71,-7.52,34.507,22.71,7.52,34.706)
    rect(s,"joint",-7.38,-63.096,33.352,7.38,-55.308,34.774)
    lo=len(s["v"])
    annulus(s,"gris",.061,7.07,33.369,34.721,40,(pi/2,pi*1.5))
    relocate(s,lo,0,APSE)
    finish(s,"vault-backing",root)

# Assembly: small_webs
def small_webs(root):
    def web(ax,ay,spring,top):
        s=skin()
        edges=[(-ax,-ay),(ax,-ay),(ax,ay),(-ax,ay)]
        for j,(x,y) in enumerate(edges):
            u,v=edges[(j+1)%4]
            rows=[]
            for a in circle(0,pi/2,9)[:-1]:
                row=[]
                for b in circle(0,pi,15):
                    t=.5-.5*cos(b)
                    row.append(((u*t+x*(1-t))*cos(a),(v*t+y*(1-t))*cos(a),
                                 top-(top-spring)*(1-sin(a))*(1-.817*sin(b))))
                rows.append(row[::-1])
            rows.append([(0,0,top)])
            loft(s,"lambourde",rows,closed=False)
            tube(s,"liais",[(x*cos(t),y*cos(t),spring-.019+(top-spring)*sin(t)) for t in circle(0,pi/2,15)],.137,7)
            tube(s,"tuff",rows[0],.091,7)
        drum(s,"creil",.228,top-.229,top-.078,12)
        ring(s,"chalk",.215,top-.209,.039,16,6)
        return s
    for d,lo,hi,z,h in (("inner-aisle",7.04,12.592,8.074,10.601),
                        ("outer-aisle",12.585,17.782,8.074,10.207),
                        ("chapel-vault",17.781,22.418,7.79,10.081),
                        ("tribune-web",7.159,12.879,15.733,20.273)):
        piece=None
        for f in SIDES:
            for grid in (NAOS,CHOEUR):
                for j,(y0,y1) in enumerate(zip(grid,grid[1:])):
                    if y1<-44 and d=="chapel-vault":continue
                    at=((lo+hi)/2*f,(y0+y1)/2,0)
                    if piece:repeat(piece,root,at,0,(1,(y1-y0)/5.32,1))
                    else:piece=finish(web((hi-lo)/2,2.666,z,h),d,root,at)
    s=skin()
    for i in range(15):
        a=pi/2+i*pi/15
        b=a+pi/15
        for j,(l,h) in enumerate(((6.797,12.616),(12.616,17.576),(17.576,23.683))):
            # Fan of triangular ribs tying the three different divisions together.
            u=pi/2+round(i/3)*pi/5 if j==0 else a
            p,q=radial(u,l,8.022),radial(b,h,8.022)
            for target in (radial(a,h,8.022),q):
                tube(s,"tuff",[(p[0]+(target[0]-p[0])*(1-cos(t))/2,
                                 p[1]+(target[1]-p[1])*(1-cos(t))/2,
                                 8.026+sin(t)*2.363) for t in circle(0,pi,18)],.149,8)
            solid(s,"lambourde",[radial(a,l,10.413),radial(b,l,10.413),
                                   radial(b,h,10.413),radial(a,h,10.413)])
    finish(s,"turning-ogives",root,(0,APSE,0))

# Assembly: pignons
def pignons(root):
    def tower(s,x):
        for z,w,h,m in ((0,2.13,1.127,"gris"),(1.113,1.986,10.712,"lutece"),
                         (11.731,1.823,8.119,"creil"),(19.801,1.975,7.724,"liais"),(27.447,1.843,8.72,"creil")):
            box(s,m,(x,.586,z+h/2),(w,3.369,h))
            box(s,m,(x,2.954,z+h/2),(2.421,2.453,h),pi/4)
        for h in (1.459,11.944,19.843,27.391,34.749,35.321,35.716):
            box(s,"tuff",(x,.689,h),(2.128,3.841,.23),bevel=.034)
            box(s,"liais",(x,2.954,h),(2.523,2.539,.224),pi/4,.021)
        for f in SIDES:
            shaft(s,"liais",x+.773*f,-1.09,12.06,19.922,.176)
            shaft(s,"liais",x+.672*f,-1.095,27.315,32.182,.176)
            shaft(s,"liais",x+.852*f,-.952,.87,12.009,.126)
        for z in (13.349,28.298):
            rect(s,"ombre",x-.427,-1.126,z,x+.427,-1.083,z+2.784)
            effigy(s,"chalk",x,-1.222,z,2.79,5,True)
            ogee(s,"liais",x,-1.234,z+2.673,.519,.977,.172,.267)
            for f in SIDES:
                beam(s,"tuff",(x+f*.785,-1.217,z+2.562),(x,-1.217,z+4.189),.134,.182)
            drum(s,"liais",.685,z-.188,z,8,(x,-1.096,0))
        turn(s,"lutece",[(1.17,35.63),(1.15,36.451),(.991,36.715)],8,(x,0,0))
        for j in range(8):
            lo=len(s["v"])
            shaft(s,"liais",-.358,-.867,36.645,39.676,.098)
            shaft(s,"tuff",.027,-.959,35.927,36.495,.08)
            blossom(s,"liais",0,-1.132,36.171,.348)
            ogee(s,"liais",0,-.864,39.711,.317,.666,.139,.239,10)
            cusp(s,"tuff",0,-.99,39.732,.426,1.263,4)
            peak(s,"creil",0,-.839,40.216,.386,.823,.256)
            fleuron(s,"liais",.375,-.811,39.726,.137,1.493,4)
            relocate(s,lo,x,0,pi*j/4)
        turn(s,"lutece",[(.951,40.176),(1.013,40.362),(.994,40.708),(.883,41.132)],8,(x,0,0))
        fleuron(s,"tuff",x,0,40.742,.894,10.088,10,8)
        # Octagonal stair lantern behind the open-work front tabernacle.
        drum(s,"tuff",1.443,34.645,36.156,8,(x,2.954,0))
        for a in circle(0,tau,8)[:-1]:
            lo=len(s["v"])
            shaft(s,"liais",.554,-1.212,35.936,36.872,.132)
            ogee(s,"liais",0,-1.189,36.786,.456,.514,.113,.208,8)
            rect(s,"ombre",-.439,-1.208,36.161,.439,-1.159,36.719)
            relocate(s,lo,x,2.954,a)
        turn(s,"tuff",[(1.436,37.229),(1.371,37.629),(.067,39.811)],8,(x,2.954,0),smooth=False)
        fleuron(s,"liais",x,2.954,39.722,.217,1.416,3)
    for f in SIDES:
        if f>0:
            repeat(copy,root,(f*22.87,0,0),f*pi/2)
            continue
        s=skin()
        # Small rose at the apex of the transept wall.
        peak(s,"creil",0,.493,35.218,7.731,11.901,1.236)
        z=39.87
        r=3.018
        bull(s,"lapis",0,-.153,z,r,.107,72)
        for j in range(4):
            rose(s,"liais",0,-.236-j*.052,z,r-.155+j*.112,.118,.262,65)
        rose(s,"tuff",0,-.311,z,.442,.148,.291,36)
        for j in range(12):
            a=j*pi/6
            lo=len(s["v"])
            rod(s,"liais",(0,-.31,.565),(0,-.31,2.02),.075,9)
            tube(s,"liais",[(.178*sin(u),-.263,1.251+.182*cos(u)) for u in circle(0,tau,16)],.034,6)
            for k in SIDES:
                tube(s,"tuff",[(0,-.31,1.921),(.104*k,-.31,2.262),(.62*k,-.31,2.625)],.066,7)
            foil(s,"tuff",0,-.311,2.476,.379,.061,4,7)
            for q in SIDES:
                tube(s,"liais",[(.548*q+.391*sin(t),-.333,1.966+.32*cos(t)) for t in circle(-1.44,1.44,11)],.047,6)
            for i in range(lo,len(s["v"])):
                u,v,w=s["v"][i]
                s["v"][i]=(u*cos(a)+w*sin(a),v,z+w*cos(a)-u*sin(a))
        for j in SIDES:
            rose(s,"tuff",4.267*j,-.272,37.119,.764,.117,.28,27)
            foil(s,"liais",4.267*j,-.286,37.119,.698,.091,6)
            beam(s,"chalk",(7.211*j,-.204,35.72),(0,-.204,46.69),.299,.323)
            beam(s,"tuff",(7.222*j,.545,35.54),(0,.545,47.19),.591,1.38,up=(0,1,0))
            tower(s,7.632*j)
        cusp(s,"liais",0,-.264,35.463,7.55,11.691,27)
        blossom(s,"liais",0,-.275,44.386,.571)
        effigy(s,"tuff",0,-.031,47.01,2.624,5)
        drum(s,"creil",.443,46.739,47.118,12)
        copy=finish(s,"cross-gable",root,(f*22.87,0,0),f*pi/2)

# Assembly: transept
def transept(root):
    def unit(f):
        s=skin()
        for x in SIDES:
            box(s,"creil",(x*7.714,.284,17.841),(1.412,1.65,35.708))
        # Lintel and balcony with a projecting parapet just below the rose.
        for z,d,h in ((11.718,1.42,1.864),(12.751,1.841,.238),(19.727,1.553,.195),
                      (19.985,1.846,.28),(20.214,1.46,.196),(34.836,1.454,.594),
                      (35.188,1.67,.178),(35.495,1.837,.401)):
            box(s,"liais",(0,.055,z),(14.389,d,h))
        for z in (20.209,35.717):
            for i in range(28):
                x=14.32*((i+.5)/28-.5)
                shaft(s,"liais",x,-.877,z,z+.767,.069)
                ogee(s,"liais",x+.258,-.878,z+.426,.204,.264,.078,.158,5)
            box(s,"tuff",(0,-.878,z+.821),(14.413,.309,.129),bevel=.019)
        for i in range(8):
            x=(i-3.5)*1.751
            for g in SIDES:
                u=x+.401*g
                lancets(s,u,-.049,14.218,.339,3.838,.691,False)
                shaft(s,"liais",x+g*.798,-.231,14.148,18.099,.114)
            ogee(s,"chalk",x,-.285,18.014,.801,1.358,.132,.529,13)
            lunette(s,"creil",x,-.017,18.023,.814,1.371,.861,19.694)
            rose(s,"liais",x,-.286,18.771,.226,.071,.143,17)
            box(s,"ombre",(x,-.031,15.957),(1.794,.026,5.847))
            rect(s,"liais",x-.89,-.644,12.748,x+.89,.787,14.26)
        for i in range(29):
            x=(i-14)*.486
            ogee(s,"tuff",x,-.735,11.648,.191,.416,.072,.165,6)
            shaft(s,"tuff",x-.224,-.738,11.117,11.661,.061)
            for z in (12.316,35.105):
                box(s,"liais",(x,-.821,z),(.309,.41,.307),tilt=.302,bevel=.021)
        # Flanking masses, pointed canopy and accessible bronze door leaves.
        rect(s,"lutece",-7.3,.08,9.047,7.3,1.102,11.443)
        for g in SIDES:
            box(s,"lutece",(g*5.021,.104,5.586),(4.656,1.96,11.232))
            box(s,"gris",(g*4.882,.076,.532),(4.735,2.129,1.088),bevel=.034)
        lunette(s,"lutece",0,.584,5.707,2.679,3.368,1.132,10.882,21)
        for i in range(5):
            r=2.081+.331*i
            y=.792-.378*i
            for t in SIDES:
                rect(s,"creil",t*r-.159,y-.269,.014,t*r+.183,y+.269,5.841)
                shaft(s,"liais",t*r,y-.294,.085,5.771,.126)
                cap(s,"chalk",t*r,y-.328,5.494,.166,.311)
            ogee(s,"tuff",0,y,5.72,r,2.877+.348*i,.342,.514,23)
            ogee(s,"liais",0,y-.312,5.719,r+.105,2.948+.35*i,.136,.166,21)
            if i%2:
                for x,z in span(r+.234,3.054+.35*i,15)[1:-1]:
                    effigy(s,"liais",x,y-.346,z+5.561,.33,i,False,True)
        lunette(s,"gris",0,.867,5.738,2.147,2.953,.542)
        for row,n in enumerate((9,7,3)):
            z=5.814+.783*row
            rect(s,"liais",-n*.218,.331,z,n*.218,.932,z+.107)
            for j in range(n):
                effigy(s,"tuff",.434*(j-(n-1)/2),.398,z+.097,.661+.124*row,j)
        rect(s,"trumeau",-.2,.413,.0,.2,1.384,5.791)
        effigy(s,"chalk",0,.292,2.877,2.417,3)
        for q in SIDES:
            rect(s,"wine" if f>0 else "chene",q*1.076-.888,.822,.046,q*1.076+.888,1.119,5.626,.034)
            for i in range(9):
                x=(.252+i*.205)*q
                box(s,"walnut",(x,.815,2.86),(.019,.03,5.52))
            for z in (1.308,2.936,5.17):
                x=1.874*q
                box(s,"iron",(q*1.112,.782,z),(1.653,.107,.067))
                for v in SIDES:
                    tube(s,"iron",[(x+q*(.351*cos(a)-.608),.774,z+v*(.374+.371*sin(a))) for a in circle(-pi/2,pi*.91,16)],.039,7)
        # The three pointed gables, small trefoil panels and flanking niches.
        for j in range(3):
            x=(j-1)*5.116
            w=3.628 if j==1 else 1.676
            h=10.944 if j==1 else 8.316
            if j==1:
                rows=[]
                for u,v in span(w,4.743,28):
                    rows.append([(u,y,z) for y,z in ((-.936,v+5.657),(-.433,v+5.657),
                        (-.433,max(5.792+h*(1-abs(u)/w),v+5.679)),(-.936,max(5.792+h*(1-abs(u)/w),v+5.679)))])
                loft(s,"trumeau",rows,smooth=False,caps=True)
            else:
                peak(s,"creil",x,-.733,5.685,w,h,.322)
                for i in range(3):
                    v=x+(i-1)*.774
                    shaft(s,"liais",v-.419,-1.036,.526,5.778,.091)
                    ogee(s,"liais",v,-1.073,5.742,.331,.713,.119,.227)
                    cusp(s,"liais",v,-1.145,5.806,.422,2.096,4)
                    for z in (2.464,3.043):
                        ogee(s,"tuff",v,-1.019,z,.287,.537,.131,.196,8)
                    shaft(s,"liais",v,-1.044,.78,2.604,.065)
                fleuron(s,"liais",x,-.908,11.54,.262,1.71)
            cusp(s,"liais",x,-1.047,5.672,w,h,16 if j==1 else 11)
            z=14.78 if j==1 else 11.644
            R=.541 if j==1 else .381
            bull(s,"ombre",x,-.936,z,R,.123)
            rose(s,"chalk",x,-1.012,z,R,.104,.168)
            foil(s,"liais",x,-1.094,z,R*.923,.067,6)
            fleuron(s,"liais",x,-1.04,5.737+h,.124,.918,4)
            if j==1:
                for q in SIDES:
                    for k in range(5):
                        u=q*(.311+.277*k)
                        rose(s,"chalk",u,-1.079,13.87-.228*k,.081+.029*k,.065,.144,15)
        return s
    master=finish(unit(1),"south-transept",root,(22.87,0,0),pi/2)
    repeat(master,root,(-22.87,0,0),-pi/2,1,"north-transept")
    s=skin()
    for q in SIDES:
        rect(s,"chene",q*1.076-.881,.716,.052,q*1.076+.881,.797,5.611,.023)
        for z in (1.33,2.61,4.79):
            beam(s,"gunmetal",(q*1.915,.675,z),(q*.419,.675,z),.11,.089)
            for d in SIDES:rose(s,"gunmetal",q*1.291,.663,z+d*.351,.312,.045,.062,20)
    finish(s,"cloister-gate",root,(-22.87,0,0),-pi/2)

# Assembly: rayonnant
def rayonnant(root):
    # One linked radial unit per principal ray. Polar angle measured
    # from the vertical. North: 16 / 32, South and West: 12 / 24.
    for code,n,r,at,az in (("south",12,6.55,(22.87,0,FLANK),pi/2),
                          ("north",16,6.55,(-22.87,0,FLANK),-pi/2),
                          ("west",12,4.85,(0,-63.72,26.65),0)):
        west=code=="west"
        south=code=="south"
        center=.198 if west else .124
        s=skin()
        bore(s,"lutece",r+.071,r+.536,-.191,.729,120)
        if not west:
            for x in SIDES:
                for y in SIDES:
                    R=r*.835
                    bull(s,"gris",R*x,-.224,R*y,1.16,.16)
                    rose(s,"liais",R*x,-.283,R*y,1.117,.124,.343)
                    foil(s,"chalk",R*x,-.376,R*y,1.108,.088,6)
                    bull(s,"tuff",R*x,-.349,R*y,.327,.142,16)
                    for q,v in ((.666,.97),(.971,.671)):
                        foil(s,"tuff",r*q*x,-.341,r*v*y,.517,.087,3)
        for b in SIDES:
            for y,d,w in ((.24,.16,.085),(.46,.09,.139),(.58,.07,.076)):
                rose(s,"liais",0,y*b,0,r+d-.165,w,.186,120)
            rose(s,"tuff",0,b*.21,0,r*center,.157,.157,56)
        rose(s,"creil",0,.031,0,r*center-.052,.187,.449,56)
        if south:foil(s,"liais",0,-.154,0,r*center,.066,5,11)
        finish(s,code+"-rose",root,at,az)
        s=skin()
        D=tau/n
        def point(d,a,y=0):
            return (d*r*sin(a),y,d*r*cos(a))
        def tracery(pts,g,small=False):
            # Built-up section, two beads project beyond the central web.
            tube(s,"liais",pts,g*1.12,10)
            if not small:
                for side in SIDES:tube(s,"chalk",[(x,y+1.1*g*side,z) for x,y,z in pts],g*.616,7)
        def petal(a,d,start,b,end,t,quatrefoil=False):
            lo=len(s["v"])
            # The tangencies of the little arcs are set out about their own centres.
            q=(end-d)*r
            u=b*r
            steps=18
            pts=[(-start*r,0,t*r),(-u,0,d*r)]+[(u*cos(v),0,d*r+q*sin(v)) for v in circle(pi,0,steps)[1:]]
            pts.append((start*r,0,t*r))
            tracery(pts,.065 if west else .071)
            if quatrefoil:
                for side in SIDES:
                    tube(s,"liais",[(side*u*.56+u*.43*cos(p),-.022,d*r-.087+u*.51*sin(p)) for p in circle(0,pi,9)],.037,6)
            c,beta=cos(a),sin(a)
            for j in range(lo,len(s["v"])):
                x,y,z=s["v"][j]
                s["v"][j]=(c*x+beta*z,y,-beta*x+c*z)
        if west:
            # Two bands of trefoiled cusps between twelve and twenty-four colonnettes.
            for f in (0,.5):
                for h in (.55,.947):
                    if h==.55 and f:continue
                    arc=.5 if h==.55 else .25
                    count=34 if h==.55 else 22
                    pts=[]
                    for t in circle(-1,1,count):
                        dx=(.037 if h==.55 else .022)*abs(sin(pi*(t+1)*1.5))**.68
                        q=h+dx-(.049 if h==.55 else .011)*t*t
                        pts.append(point(q,(f+arc+t*arc)*D))
                    tracery(pts,.097 if h==.55 else .072)
                angle=D*f
                start=.584 if f else .5
                tracery([point(start,angle),point(.929,angle)],.057)
                for d in (start+.038,.903):
                    rod(s,"tuff",point(d-.016,angle),point(d+.016,angle),.102,11)
            tracery([point(.22,0),point(.511,0)],.071)
            for d in (.247,.475):
                rod(s,"liais",point(d-.017,0),point(d+.019,0),.121,11)
            for a in (0,D*.5):
                oval(s,"chalk",point(.169,a,-.042),(.084,.111,.084),9,5)
        elif south:
            # Trace a thirty degree sector in radial coordinates. Cubics
            # follow the inner, middle and outer branches separately.
            # Reflect the half through its bisector, not the next upright.
            def spline(path,width,mirror=False,detail=False):
                def vec(u,v):
                    if mirror:return (r*(v*sin(D)-u*cos(D)),0,r*(u*sin(D)+v*cos(D)))
                    return (r*u,0,r*v)
                pts=[vec(path[0][0],path[0][1])]
                for i in range(1,len(path),3):
                    a,b,c,d=path[i-1:i+3]
                    for j in range(1,10):
                        t=j/9
                        co=[(1-t)**3,3*(1-t)**2*t,3*(1-t)*t*t,t**3]
                        u,v=zip(a,b,c,d)
                        pts.append(vec(sum(g*h for g,h in zip(u,co)),sum(g*h for g,h in zip(v,co))))
                tracery(pts,width,detail)
            tracery([point(.127,0),point(.595,0)],.074)
            for d in (.153,.378,.586):
                rod(s,"tuff",point(d-.008,0),point(d+.008,0),.093,11)
            for f in (False,True):
                # Lower lancet and the upper pair spring from the
                # diamond-shaped pinched tip.
                spline([(0,.314),(.002,.374),(.041,.415),(.108,.405)],.047,f)
                spline([(.018,.318),(.009,.35),(.039,.369),(.052,.363),
                        (.039,.385),(.082,.424),(.108,.405)],.023,f,True)
                spline([(.108,.405),(.118,.453),(.135,.528),(.149,.587)],.055,f)
                spline([(0,.567),(.008,.708),(.134,.718),(.149,.587)],.049,f)
                spline([(.026,.59),(.016,.632),(.05,.661),(.064,.633),
                        (.062,.671),(.114,.661),(.114,.618)],.025,f,True)
                spline([(0,.59),(.013,.726),(.114,.793),(.217,.811)],.063,f)
                spline([(0,.695),(.046,.673),(.092,.738),(.047,.783),
                        (.034,.802),(.011,.81),(0,.809)],.039,f)
                spline([(0,.991),(.004,.881),(.048,.814),(.117,.777)],.056,f)
                spline([(.061,.811),(.097,.784),(.15,.794),(.197,.827),
                        (.224,.85),(.252,.925),(.256,.957)],.048,f)
                # Trefoil infill in the spandrels.
                spline([(.22,.811),(.188,.8),(.151,.765),(.174,.743),
                        (.139,.742),(.141,.652),(.19,.673)],.037,f,True)
                spline([(.118,.78),(.084,.805),(.089,.837),(.133,.836),
                        (.108,.895),(.169,.945),(.213,.912)],.035,f,True)
                spline([(.067,.836),(.026,.858),(.007,.934),(.005,.976)],.036,f,True)
            for f,d,g in ((0,.765,.066),(.5,.73,.073),(.25,.87,.085),(.75,.87,.085)):
                x,y,z=point(d,D*f)
                lobes=4 if f==.5 else 3
                if f!=0:foil(s,"liais",x,-.016,z,r*g,.032,lobes,10)
        else:
            tracery([point(center,0),point(.813,0)],.084)
            petal(.5*D,.356,.056,.069,.431,.296)
            tracery([point(.437,.5*D),point(.824,.5*D)],.067)
            for f in (.25,.75):
                petal(f*D,.722,.066,.068,.817,.683,True)
                petal(f*D,.898,.046,.081,.996,.824,True)
                for j in range(2):
                    x,y,z=point(.79+j*.117,f*D)
                    rose(s,"gunmetal",x,-.009,z,.206,.029,.088,19)
        for j in range(n):
            if not j:obj=finish(s,code+"-spoke",root,at,az)
            else:
                replica=repeat(obj,root,at,az)
                replica.rotation_euler.y=D*j

# Assembly: verre
def verre(root):
    # Graphic grisaille and coloured medallions approximate the rhythm
    # and colour masses of the glazing. No photographic sprites.
    for code,n,r,at,az in (("south",12,6.55,(22.87,0,FLANK),pi/2),
                          ("north",16,6.55,(-22.87,0,FLANK),-pi/2),
                          ("west",12,4.85,(0,-63.72,26.65),0)):
        D=tau/n
        s=skin()
        bull(s,"pelage",0,-.013,0,r+.033,.009,144)
        bull(s,"indigo",0,-.002,0,r+.018,.007,144)
        for i in range(18):
            a=tau*i/18
            bull(s,GLASS[i%8],.549*sin(a),.024,.549*cos(a),.087,.028,8)
        bull(s,"plum",0,.013,0,.416,.058,20)
        rose(s,"or",0,.048,0,.364,.057,.026,24)
        bull(s,"or",0,.091,.192,.137,.052,16)
        peak(s,"opal",0,.073,-.324,.269,.457,.041)
        finish(s,code+"-disc",root,at,az)
        s=skin()
        def pt(q,t,y):
            return (q*r*sin(D*t),y,q*r*cos(D*t))
        for i in range(15):
            l=.129+i*.058
            for j in range(10):
                t1=j/10
                t2=t1+.094
                m=GLASS[(3*i+j*3+(j%2)*2)%8] if (i+j)%9==0 else ("deepblue" if j%3 else "midnight")
                solid(s,m,[pt(d,b,.007) for d,b in ((l,t1),(l+.055,t1),(l+.055,t2),(l,t2))])
            if i%2==0:
                rod(s,"gunmetal",pt(l,0,-.032),pt(l,.5,-.032),.018,5)
                rod(s,"gunmetal",pt(l,.5,-.032),pt(l,1,-.032),.018,5)
        if code=="south":cells=((.283,.5,.464),(.528,.25,.363),(.528,.75,.363),(.759,0,.389),(.759,.5,.389),(.89,.25,.441),(.89,.75,.441))
        elif code=="north":cells=((.285,.5,.372),(.653,.25,.377),(.653,.75,.377),(.854,.25,.394),(.854,.75,.394))
        else:cells=((.313,.5,.349),(.646,.25,.339),(.646,.75,.339),(.854,.25,.366),(.854,.75,.366))
        for j,(q,a,b) in enumerate(cells):
            x,y,z=pt(q,a,0)
            bull(s,"indigo",x,.024,z,b,.027,24)
            rose(s,"or" if j%2 else "berry",x,.035,z,b*.876,b*.107,.026,25)
            for u in range(10):
                v=tau*u/10
                bull(s,GLASS[(u*3+j)%8],x+.719*b*sin(v),.054,z+.719*b*cos(v),.134*b,.024,6)
                if not u:rose(s,"gunmetal",x,-.074,z,b*.944,.024,.056,15)
            bull(s,"or",x,.063,z+.357*b,b*.273,.019,13)
            bull(s,"opal",x,.075,z+.335*b,b*.138,.022,11)
            peak(s,"berry" if j%3 else "aqua",x,.06,z-.567*b,b*.57,b*.931,.039)
            for side in SIDES:
                beam(s,"opal",(x,.066,z+.06),(x+.339*side*b,.073,z-.139*b),b*.084,b*.081)
        for j in range(n):
            if not j:model=finish(s,code+"-vitrail",root,at,az)
            else:
                replica=repeat(model,root,at,az)
                replica.rotation_euler.y=j*D

# Assembly: western_portals
def western_portals(root):
    # Unequal width portals. Independent sequences of receding concentric
    # archivolts meet real jambs, separated from the door tympana.
    for i,(x,ri,ro,z,h,n) in enumerate(PORTALS):
        s=skin()
        for j in range(n):
            r,a,y=portal_radius(i,j)
            R,A,Y=portal_radius(i,j+1)
            m=("creil","lutece","liais")[j%3]
            rows=[]
            sides=22+j*2
            small=span(r,a,sides)
            large=span(R,A,sides)
            for (u,v),(U,V) in zip(small,large):
                rows.append([(u,y,z+v),(u,-61.279,z+v),(U,-61.291,z+V),(U,Y,z+V)])
            loft(s,m,rows,caps=True,smooth=False)
            ogee(s,"tuff",0,Y+.046,z,R-.177,A-.199,.165,.366,23)
            tube(s,"liais",[(px,Y-.12,z+pz) for px,pz in span(R-.107,A-.087,sides)],.066,9)
            tube(s,"gris",[(px,Y-.016,z+pz) for px,pz in span(R-.236,A-.201,sides)],.065,7)
            for f in SIDES:
                pts=[(r,y),(R,Y),(R,-61.256),(r,-61.256)]
                prism(s,"lutece",[(f*u,v) for u,v in pts[::f]],0,z+.006)
                rect(s,"creil",f*R-.13,Y-.086,.01,f*R+.13,y+.465,z)
                for l,t,b,w in ((.521,.985,.258,.771),(1.112,.282,.211,.683),(2.248,.181,.236,.701),
                              (2.42,.142,.164,.671),(z-.116,.241,.11,.512)):
                    box(s,"tuff",(f*(r+R)*.5,(Y+y)*.5,l),(w,1.047,t),-.662*f,.019)
                shaft(s,"liais",f*(R-.063),Y-.077,.136,z-.263,.142,14)
                cap(s,"chalk",f*(R-.063),Y-.093,z-.537,.239,.395,12)
            # Separate footings and archivolt plinths are kept on a common plane.
        lunette(s,"creil",0,-64.27,z,ro,h,5.757,ROYAL,38)
        for f in SIDES:
            a0,a1=(PIERS[i]+.562-x,-ro) if f<0 else (ro,PIERS[i+1]-.628-x)
            if a1>a0:
                rect(s,"lutece",a0,-66.814,0,a1,-61.353,ROYAL)
            rect(s,"lambourde",f*ri-.206,-62.613,-.034,f*ri+.206,-61.166,z+.132)
        if not i:
            for q in SIDES:
                beam(s,"liais",(5.134*q,-67.193,8.216),(0,-67.193,14.873),.212,.178)
                beam(s,"tuff",(5.191*q,-67.218,8.163),(0,-67.218,14.677),.087,.225)
        finish(s,("virgin-portal","judgement-portal","anne-portal")[i],root,(x,0,0))
    s=skin()
    for i,x in enumerate(PIERS):
        w=1.941 if i in (0,3) else 1.904
        L=-61.662
        rect(s,"lutece",x-w/2,WEST,0,x+w/2,L,5.797,.012)
        rect(s,"lutece",x-w/2,WEST+.277,5.76,x+w/2,L,9.114)
        rect(s,"creil",x-w/2,WEST,8.988,x+w/2,L,ROYAL+.16)
        for z,b,h in ((.041,.031,.235),(1.231,.027,.149),(5.646,.119,.174),(8.813,.092,.211),(9.222,.056,.134)):
            box(s,"liais",(x,WEST+.047,z),(w+b,.445,h),bevel=.026)
        for j in SIDES:
            shaft(s,"liais",x+.788*j,WEST+.03,5.536,8.52,.135)
            cap(s,"tuff",x+.793*j,WEST+.018,8.279,.197,.279)
        rect(s,"ombre",x-.593,WEST+.182,5.749,x+.593,WEST+.292,8.494)
        effigy(s,"chalk",x,WEST-.102,5.824,2.673,i,False)
        for j in range(3):
            u=x+(j-1)*.511
            ogee(s,"liais",u,WEST-.215,8.441,.223,.362,.091,.429,8)
            peak(s,"tuff",u,WEST-.189,8.888,.323,.479,.245)
        for j in range(4):
            shaft(s,"liais",x+(j-1.5)*.524,WEST-.221,8.547,8.993,.083)
    for f in SIDES:
        x=f*21.0935
        box(s,"creil",(x,-63.391,7.928),(1.313,7.369,15.948))
        box(s,"creil",(x,-62.847,18.931),(1.306,6.266,6.392))
    rect(s,"creil",20.097,-66.588,0,20.561,-61.611,15.817)
    finish(s,"west-abutments",root)

# Assembly: archivolt
def archivolt(root):
    # Alternating voussoirs, small standing figures tangent to the arch
    # and a floral cap between them. Reuse the little carvings.
    models=[]
    saints={}
    for i,(x,ri,ro,z,h,n) in enumerate(PORTALS):
        s=skin()
        for j in range(n):
            r,H,y=portal_radius(i,j+.54)
            nside=6+j
            path=span(r,H,nside*2)
            for k in range(0,len(path)-2,2):
                x0,z0=path[k]
                x1,z1=path[k+2]
                yaw=atan2(x1-x0,z1-z0)
                if yaw>pi*.5:yaw-=pi
                l=hypot(x1-x0,z1-z0)
                at=(x+x0 if yaw>=0 else x+x1,y-.565,z+z0 if yaw>=0 else z+z1)
                if len(models)<6:
                    ma=skin()
                    pose=len(models)
                    effigy(ma,"tuff",0,0,0,.801,pose,pose%3==0,True)
                    for f in SIDES:
                        tube(ma,"liais",[(0,0,.745),(.181*f,-.026,.806),(.112*f,-.096,.931),(.016*f,-.026,.962)],.063,6)
                    box(ma,"creil",(0,.021,.01),(.367,.276,.09))
                    for f in SIDES:
                        taper(ma,"liais",[(.046*f,.076,.503),(.186*f,.064,.592),(.208*f,.071,.773)],.052,.015,7)
                        tube(ma,"tuff",[(j*.018*f,-.083,.206+j*.043) for j in range(6)],.018,6)
                    oval(ma,"tuff",(0,-.091,.703),(.047,.038,.072),7,5)
                    for u in (-1,0,1):
                        tube(ma,"liais",[(.081*u,-.051,.04),(.062*u,-.088,.293),(.058*u,-.058,.414)],.017,5)
                    model=finish(ma,"archivolt-angel",root,at)
                    models.append(model)
                else:model=repeat(models[(i+j+k)%6],root,at)
                model.rotation_euler.y=yaw
                model.scale=(1.37,1.42,l*.965)
                # Thin projecting joint at each carved voussoir.
                a,b=path[k+1]
                t=atan2(x1-x0,z1-z0)
                beam(s,"gris",(a-.293*cos(t),y-.108,b+z+.293*sin(t)),(a+.293*cos(t),y-.145,b+z-.293*sin(t)),.027,.091)
            for f in SIDES:
                q=f*(r-.157)
                # Jamb figures, draped bodies turn towards the central entrance.
                if j<n-1 or i==1:
                    lo=len(s["v"])
                    H=z-2.984
                    key=(i+j+f)%6+6*(not (j%3))
                    at0=(q+x,y-.158,2.51)
                    if key in saints:
                        repeat(saints[key],root,at0,-.901*f,H/3)
                    else:
                        pocket=skin()
                        effigy(pocket,"tuff",0,0,0,3,i+j+f,key>=6)
                        saints[key]=finish(pocket,"west-saint",root,at0,-.901*f)
                        saints[key].scale=(H/3,H/3,H/3)
                    drum(s,"liais",.354,2.367,2.511,9)
                    drum(s,"liais",.393,z-.525,z-.419,8)
                    for u in range(7):
                        a=tau*u/7
                        xx,yy,_=radial(a,.307,0)
                        shaft(s,"liais",xx,yy,z-.423,z-.091,.05)
                        fleuron(s,"tuff",xx,yy,z-.196,.042,.299,2,3)
                    relocate(s,lo,q,y-.158,-.901*f)
                lo=len(s["v"])
                for l in (1.522,2.033):
                    bull(s,"gris",0,0,l,.23,.083,14)
                    foil(s,"tuff",0,-.061,l,.236,.035,4,6)
                relocate(s,lo,q,y-.254,-.901*f)
        finish(s,"jamb-saints",root,(x,0,0))

# Assembly: tympana
def tympana(root):
    carved={}
    for i,(x,ri,ro,h,H,n) in enumerate(PORTALS):
        s=skin()
        rise=H-4.632
        lunette(s,"gris",0,-62.082,h,ri+.153,rise+.183,1.511,0,25)
        for j,count in enumerate((10 if i else 8,11,5 if i else 4)):
            z=h+rise*(.036,.305,.574)[j]
            w=ri*(1,.943,.731)[j]
            box(s,"liais",(0,-62.971,z),(2*w,.539,.093),bevel=.019)
            for k in range(count):
                u=2*w*((k+.5)/count-.5)
                height=rise*(.269 if j<2 else (.368+.051*cos(u*1.89)))
                if j==2 and abs(u)<.24:height*=1.156
                tag=(k+j)%7+7*(j==2 and k in (1,2))
                at=(u+x,-63.116,z+.046)
                if tag in carved:
                    repeat(carved[tag],root,at,0,height)
                else:
                    f=skin()
                    effigy(f,"tuff",0,0,0,1,k+j,tag>=7)
                    carved[tag]=finish(f,"tympanum-figure",root,at)
                    carved[tag].scale=(height,height,height)
                if j==2:
                    bull(s,"liais",u,-62.901,z+.064+height*.852,height*.15,.052,24)
            if not i and j==1:
                oval(s,"tuff",(0,-63.112,z+.366),(.969,.167,.129),22,7)
                box(s,"creil",(0,-63.114,z+.204),(2.264,.332,.287))
                for k in range(7):rose(s,"liais",(k-3)*.284,-63.311,z+.239,.076,.03,.076,9)
        box(s,"creil",(0,-62.777,h+.01),(ri*2,.664,.157),bevel=.031)
        finish(s,"tympanum",root,(x,0,0))

# Assembly: doors
def doors(root):
    for i,(x,r,ro,h,H,n) in enumerate(PORTALS):
        s=skin()
        # Keep both side portals open. The central ironwork is visible from the parvis.
        for side in SIDES:
            w=r-.177
            lo=len(s["v"])
            first_poly=len(s["f"])
            rect(s,"chene",-.054,-.062,.014,w,.146,h-.027,.026)
            for k in range(13):
                u=(k+.454)*w/13
                box(s,"walnut" if k%5==0 else "chene",(u,-.085,h*.501),(w/13-.014,.091,h-.108))
            for z in (.204,h*.33,h*.69,h-.274):
                box(s,"iron",(w*.51,.166,z),(w*.91,.099,.142))
            for j in range(5):
                z=(j+.52)*h/5
                box(s,"iron",(w*.456,-.16,z),(w*.921,.106,.091))
                for v in range(11):
                    u=w*(v+.239)/12
                    oval(s,"patina",(u,-.227,z),(.03,.019,.031),7,4)
                for v in SIDES:
                    for q in (0,1):
                        u=(.262+.417*q)*w
                        R=.226
                        line=[(u+R*(1-.46*t)*cos(t*2.6*pi-pi/2),
                              -.217,z+v*R*(1+(1-.46*t)*sin(t*2.6*pi-pi/2))) for t in circle(0,1,23)]
                        tube(s,"iron",line,.033,7)
                        oval(s,"patina",line[-1],(.051,.046,.049),8,5)
                    for q in range(4):
                        u=w*(q*.166+.177)
                        beam(s,"iron",(u,-.205,z),(u+.377,-.207,z+v*.387),.042,.053)
            rose(s,"iron",w-.198,-.24,1.441,.111,.036,.041,21)
            if i==1:
                # Hinge at the outer post.
                if side>0:
                    for j in range(lo,len(s["v"])):
                        u,v,t=s["v"][j]
                        s["v"][j]=(w-u,v,t)
                    for j in range(first_poly,len(s["f"])):s["f"][j]=s["f"][j][::-1]
                    relocate(s,lo,.192,-62.26)
                else:relocate(s,lo,-r,-62.26)
            else:relocate(s,lo,side*(r-.059),-62.29,pi*.477 if side<0 else pi*.523)
        rect(s,"creil",-.184,-62.588,0,.184,-61.53,h)
        rect(s,"liais",-.316,-62.958,.067,.316,-62.116,2.308,.027)
        for j in (-1,0,1):
            shaft(s,"liais",.257*j,-62.935,.214,2.375,.059)
            ogee(s,"tuff",.223*j,-62.965,1.597,.086,.272,.046,.091,7)
        drum(s,"tuff",.458,2.282,2.46,8,(0,-62.731,0))
        effigy(s,"tuff",0,-62.791,2.458,h-2.874,i+2,i!=1)
        for a in circle(0,tau,8)[:-1]:
            u,v,_=radial(a,.412,0)
            shaft(s,"liais",u,-62.819+v,h-.415,h-.104,.055)
        drum(s,"liais",.532,h-.213,h-.083,8,(0,-62.821,0))
        for k in SIDES:shaft(s,"liais",k*(r+.009),-62.891,.082,h,.136,16)
        finish(s,"west-doors",root,(x,0,0))

# Assembly: rois
def rois(root):
    s=skin()
    # The 28 kings are carried on a projecting balcony that steps out over
    # the four main buttresses. The base of the balustrade is a separate cornice.
    rect(s,"creil",-20.892,-64.418,15.677,20.278,-60.511,20.648)
    rect(s,"ombre",-20.311,-66.107,16.014,19.806,-63.421,20.527)
    for z,h,y in ((15.831,.208,67.424),(16.102,.217,67.712),(20.145,.201,67.489),
                  (20.351,.263,67.799),(20.559,.171,67.931),(21.711,.142,67.71)):
        rect(s,"tuff",-20.783,-y,z-h/2,20.33,-66.067,z+h/2,.028)
    rect(s,"liais",-20.552,-66.661,20.491,20.211,-61.053,20.751)
    for i in range(76):
        x=(i-37.5)*.537-.241
        shaft(s,"liais",x-.266,-67.461,20.477,21.338,.091)
        ogee(s,"liais",x,-67.486,21.338,.201,.246,.083,.278,7)
        for z in (15.618,20.077):
            rect(s,"tuff",x-.164,-67.632,z-.11,x+.164,-67.23,z+.112,.019)
    for x in PIERS:
        rect(s,"liais",x-1.11,-67.899,15.667,x+1.117,-65.673,16.102,.03)
        rect(s,"creil",x-1.01,-67.529,15.499,x+.978,-66.012,15.711)
        for i in range(3):
            for j in range(3):
                u=x+(i-1)*.59
                k="tuff" if j%2 else "marne"
                box(s,k,(u,-67.481,15.163+j*.155),(.487,.211,.132))
    finish(s,"kings-terrace",root)
    models=[]
    base=-20.276
    for i in range(28):
        pitch=1.437
        x=base+pitch*(i+.5)
        y=-67.095 if min(abs(x-u) for u in PIERS)<1.651 else -66.579
        s=skin()
        if i<7:
            effigy(s,"tuff" if i%3 else "liais",0,0,.037,3.437,i,True)
            ring(s,"liais",.274,3.323,.043,24,6,(.065*(-1 if i%2 else 1),-.081,0))
            for j in range(8):
                a=j*pi/4+.16
                u=.065*(-1 if i%2 else 1)+.261*sin(a)
                v=-.081-.261*cos(a)
                oval(s,"creil",(u,v,3.339),(.054,.059,.061),9,5)
                for d in SIDES:
                    tube(s,"liais",[(u,v,3.358),(u+.064*d,v,3.392),(u+.084*d,v,3.476)],.027,6)
            drum(s,"liais",.593,0,.121,10)
            model=finish(s,"judean-king",root,(x,y,16.213),.122*sin(i))
            models.append(model)
        else:repeat(models[(i*4+i//7)%7],root,(x,y,16.213),.124*cos(i),(.989,1,1-.029*cos(i*.8)))
    s=skin()
    for i in range(29):
        x=base+pitch*i
        y=-67.347 if min(abs(x-u) for u in PIERS)<1.81 else -66.969
        shaft(s,"liais",x,y,16.089,19.657,.131,16)
        cap(s,"tuff",x,y,19.218,.262,.396,13)
        for z in (16.152,16.324,19.526,19.676):
            box(s,"chalk",(x,y,z),(.513,.545,.129),bevel=.022)
        for j in range(7):
            t=tau*j/7
            oval(s,"tuff",(x+.194*cos(t),y+.194*sin(t),19.423),(.086,.076,.142),7,5)
        if i<28:
            u=x+.716
            box(s,"liais",(u,y+.136,19.889),(1.36,.926,.29))
            for j in range(3):
                b=u+(j-1)*.375
                ogee(s,"chalk",b,y-.277,19.617,.159,.207,.066,.197,6)
                shaft(s,"tuff",b-.184,y-.326,19.628,19.924,.056)
    finish(s,"canopies",root)

# Assembly: west_windows
def west_windows(root):
    s=skin()
    # The narrow gallery at the feet of the Virgin spans all three bays.
    # The rose is recessed behind multiple orders of shallow mouldings.
    rect(s,"liais",-7.03,-66.032,20.66,7.03,-61.877,21.271)
    rect(s,"lutece",-6.76,-65.431,32.023,6.76,-62.338,34.774)
    for side in SIDES:
        rect(s,"lutece",side*6.136-.756,-65.513,20.626,side*6.136+.765,-62.48,34.813)
    lo=len(s["v"])
    bore(s,"lutece",6.033,6.319,-1.61,.872)
    relocate(s,lo,0,-63.72)
    for j in range(lo,len(s["v"])):
        x,y,z=s["v"][j]
        s["v"][j]=(x,y,z+26.65)
    for j in range(7):
        r=4.923+.181*j
        y=-63.96-.246*j
        rose(s,("tuff","liais","gris")[j%3],0,y,26.65,r,.184,.761,108)
        if j%2==0:
            tube(s,"chalk",[(r*cos(a),y-.376,26.65+r*sin(a)) for a in circle(0,tau,120)],.074,8)
        if j in (3,6):
            for a in circle(0,pi,59):
                oval(s,"tuff",((r+.102)*cos(a),y-.429,26.65+(r+.102)*sin(a)),(.086,.071,.094),7,5)
    for f in SIDES:
        foil(s,"liais",f*4.806,-65.654,32.771,1.064,.159,3)
        for i in range(3):
            a=tau*i/3
            bull(s,"ombre",f*4.806+.647*cos(a),-65.502,32.771+.647*sin(a),.427,.131,16)
    for j in (-1,0,1):
        x=j*.877
        drum(s,"liais",.428,20.585,21.717,12,(x,-66.884,0))
        effigy(s,"chalk",x,-66.873,21.668,3.452 if j==0 else 2.705,j+2,j==0)
        if not j:effigy(s,"tuff",x+.29,-67.164,23.447,1.169,2)
    # The inside reveal clears the end of the west vault. The face
    # changes from a deep square spandrel to a round window seat.
    lines=[]
    for a in circle(0,tau,160):
        u,v=sin(a),cos(a)
        r=min(6.29/max(.001,abs(u)),5.798/max(.001,abs(v)))
        lines.append([(u*q,y,26.65+v*q) for q,y in ((4.929,-63.566),(5.031,-62.942),
               (5.13,-62.669),(r,-62.398),(r,-63.212),(5.654,-63.58))])
    loft(s,"creil",lines,smooth=False)
    for r,y in ((4.896,-63.262),(4.977,-62.907),(5.087,-62.676),(5.205,-62.64)):
        rose(s,"liais",0,y,26.65,r,.119,.209,108)
    finish(s,"virgin-gallery",root)

    for side,(x,w) in zip(SIDES,TOWERS):
        s=skin()
        R=w/2-.19
        rect(s,"creil",-R,-65.533,20.648,R,-61.293,21.741)
        W=5.088 if side<0 else 4.81
        lunette(s,"lutece",0,-63.407,26.17,W,6.813,4.461,LID-.056,32)
        for q in SIDES:
            u=q*(2.061 if side<0 else 1.988)
            a=1.059 if side<0 else .991
            xedge=u+q*(a+(W-abs(u)-a)*.5)
            box(s,"lutece",(xedge,-63.419,25.297),(W-abs(u)-a+.02,2.718,8.834))
            for m in range(29):
                z=21.74+.388*m
                p=q*(W+.682)
                box(s,"mortar",(p,-65.443,z),(1.16,.038,.023))
            for f in SIDES:
                x0=u+f*(a+.567)
                box(s,"creil",(x0,-63.233,23.781),(1.11,3.83,5.136))
                for j in range(4):
                    y=-63.773-.414*j
                    r=a+.248*j
                    shaft(s,"liais",u+f*(r+.137),y,21.54,26.429,.145,13)
                    cap(s,"chalk",u+f*(r+.137),y,26.114,.182,.297)
                    if f==1:ogee(s,"tuff" if j%2 else "liais",u,y,26.402,r,1.584+.276*j,.29,.526,19)
            box(s,"creil",(q*(W+.624),-63.073,27.569),(1.277,4.714,14.012))
            rect(s,"lutece",u-2.297,-64.808,28.966,u+2.267,-61.366,33.316)
            lunette(s,"creil",u,-63.525,26.237,a,1.691,3.197,29.181)
            lancets(s,u,-63.226,21.484,a,4.727,1.693,True)
            for j in range(7):
                box(s,"gunmetal",(u+(j-3)*.275,-63.536,24.146),(.034,.043,5.212))
            for z in circle(21.716,26.29,14):
                box(s,"gunmetal",(u,-63.531,z),(2.09,.057,.034))
            v=q*3.899
            for a in circle(0,tau,3)[:-1]:
                bull(s,"ombre",v+.566*sin(a),-65.688,32.408+.566*cos(a),.461,.031,14)
            foil(s,"tuff",v,-65.766,32.408,1.129,.131,3)
        effigy(s,"chalk",0,-66.311,20.764,2.824,side*3)
        rect(s,"creil",-.449,-65.246,20.689,.449,-61.433,29.835)
        for j in range(2):
            ogee(s,"liais",0,-65.423-j*.129,26.097,W+.156*j,6.719+.2*j,.183,.436,27)
        for k in range(61):
            a,b=span(W+.096,6.837,30)[k]
            oval(s,"gris",(a,-65.804,b+26.164),(.127,.132,.133),7,4)
        bull(s,"ombre",0,-65.301,29.87,1.651,.237,40)
        for j in range(3):
            rose(s,"tuff",0,-65.499+j*.165,29.87,1.204+.142*j,.179,.241,34)
        foil(s,"liais",0,-65.523,29.87,1.314,.087,8,9)
        for j in range(8):
            a=tau*j/8
            rod(s,"liais",(.231*cos(a),-65.581,29.87+.231*sin(a)),(1.041*cos(a),-65.581,29.87+1.041*sin(a)),.056,7)
        rose(s,"tuff",0,-65.561,29.87,.152,.123,.176,24)
        finish(s,"west-bifora",root,(x,0,0))

# Assembly: tower_bases
def tower_bases(root):
    for side,(x,w) in zip(SIDES,TOWERS):
        s=skin()
        outer=abs(x)+w*.5
        rect(s,"creil",side*(w*.5-1.260)-1.42,-50.138,.052,side*(w*.5-1.260)+1.42,-49.824,10.412)
        # Lateral returns at the recessed transition before the first chapel.
        p=len(s["v"])
        rect(s,"creil",-2.681,-.491,-.013,2.681,.447,10.656)
        rect(s,"gris",-2.722,-.643,.006,2.721,.641,1.31)
        lancets(s,0,-.536,2.059,1.516,4.285,2.471,False)
        ogee(s,"liais",0,-.68,6.337,1.671,2.696,.251,.346)
        for f in SIDES:shaft(s,"tuff",f*1.798,-.638,1.271,6.322,.152)
        relocate(s,p,side*(17.858-abs(x)),-47.429,side*pi/2)
        # Thick shells below the belfry, open to the paired nave aisles.
        rect(s,"creil",-w*.5,-63.012,10.861,w*.5,-50.167,12.749)
        rect(s,"creil",-w*.5,-63.012,20.141,w*.5,-49.853,21.306)
        rect(s,"lutece",-w*.5,-61.672,33.82,w*.5,-50.201,35.149)
        for k in SIDES:
            u=k*w*.405
            rect(s,"creil",u-1.073,-61.421,0,u+1.073,-59.831,34.333)
            shaft(s,"liais",u,-59.896,.023,10.516,.524,16)
        for y in (-60.969,-56.091):
            drum(s,"lambourde",.669,0,10.863,24,(.137,y,0))
            cap(s,"tuff",.137,y,7.636,1.034,.669)
            for q in SIDES:
                rect(s,"lambourde",q*(w*.5-.377)-.529,y-.57,0,q*(w*.5-.377)+.527,y+.567,11.724)
                ogee(s,"liais",q*w*.242,y,8.038,w*.19,2.48,.576,1.123,18)
        rect(s,"creil",-w*.5,-61.176,12.463,w*.5,-60.147,20.682)
        rect(s,"lutece",-w*.5,-50.831,12.516,w*.5,-49.831,20.208)
        # Each side has a separate octagonal winding-stair projection.
        lo=len(s["v"])
        D=7.37
        rect(s,"creil",-D,-.598,.01,D,1.255,21.437)
        rect(s,"lutece",-D,-.517,21.393,D,.965,34.858)
        for f in SIDES:
            u=f*(D-1.946)
            rect(s,"creil",u-.832,-2.317,.029,u+.838,.528,19.342)
            rect(s,"liais",u-.769,-2.061,19.04,u+.781,.57,25.164)
            rect(s,"creil",u-.689,-1.787,25.133,u+.683,.531,34.821)
            for j in (1.323,19.261,25.059,29.271,34.716):
                box(s,"liais",(u,-1.469,j),(1.845,1.853 if j<20 else 1.194,.248),bevel=.041)
            peak(s,"liais",u,-1.883,23.029,.949,1.591,1.294)
            fleuron(s,"tuff",u,-1.979,24.526,.121,.71,3)
            u=3.161*f
            lancets(s,u,-.68,13.331,1.38,7.81,2.021,True)
            ogee(s,"liais",u,-.711,21.098,1.499,2.114,.297,.324)
            # Secondary gabled buttresses flanking the winding stair.
            rect(s,"creil",u-.765,-2.073,0,u+.765,-.386,21.186)
            for z0,b,d in ((1.314,.253,2.013),(14.619,.126,1.866),(20.978,.218,1.917)):
                box(s,"liais",(u,-1.389,z0),(d,1.595,b),bevel=.032)
            peak(s,"liais",u,-1.688,21.067,.927,1.399,1.078)
            for q in SIDES:
                beam(s,"zinc",(u+.899*q,-2.21,21.102),(u,-2.21,22.504),.13,.048)
            fleuron(s,"gunmetal",u,-1.988,22.341,.133,.628,4)
            shaft(s,"tuff",u-.546*f,-2.107,.094,20.821,.143,10)
            for l in range(41):
                box(s,"mortar",(u,-2.081,1.432+.471*l),(1.497,.031,.021))
            rose(s,"tuff",u,-.679,28.491,.426,.137,.192,22)
            bull(s,"lapis",u,-.589,28.491,.457,.117,21)
            foil(s,"liais",u,-.786,28.491,.42,.059,4,8)
        turn(s,"creil",[(2.164,.014),(2.102,1.3),(1.934,1.409),(1.886,22.616),(1.743,22.841),
                        (1.735,29.396),(1.878,29.676)],8,(0,-.945,0),smooth=False)
        for z,r in ((1.277,2.09),(22.937,1.981),(29.45,1.879)):
            drum(s,"liais",r,z,z+.168,8,(0,-.945,0))
        for j in range(5):
            a=(j-2)*pi/4
            lo2=len(s["v"])
            for i in range(4):
                z=2.96+i*6.509+j*.806
                rect(s,"night",-.106,-1.824,z,.106,-1.676,z+1.226)
            relocate(s,lo2,0,-.945,a+pi/8)
        turn(s,"lead3",[(1.926,29.569),(.068,33.586)],8,(0,-.945,0),smooth=False)
        for j in range(8):
            a=tau*j/8
            rod(s,"zinc",(1.921*sin(a),-.945-1.921*cos(a),29.602),(0,-.945,33.675),.047,6)
        fleuron(s,"gunmetal",0,-.945,33.364,.133,.845,4)
        relocate(s,lo,side*w*.47,-57.952,side*pi/2)
        # The eastern faces have paired upper lights, also seen from the roof.
        lo=len(s["v"])
        rect(s,"creil",-w/2,-.42,20.843,w/2,.724,34.886)
        for u in (-3.293,-1.201,1.201,3.293):
            lancets(s,u,-.426,22.219,.871,5.292,1.603,True)
            ogee(s,"creil",u,-.471,27.514,.916,1.661,.147,.405)
        relocate(s,lo,0,-50.042,pi)
        finish(s,"tower-foot",root,(x,0,0))

    s=skin()
    for j,x in enumerate(PIERS):
        rect(s,"creil",x-.999,-67.11,20.638,x+1.017,-62.17,25.073)
        rect(s,"lutece",x-.944,-66.78,25.069,x+.927,-62.674,29.432)
        rect(s,"creil",x-.865,-66.696,29.266,x+.849,-62.28,LID)
        for z,w,d in ((20.671,2.54,1.713),(25.017,2.137,1.358),(29.351,1.968,1.18),(34.694,2.039,1.133)):
            box(s,"liais",(x,-66.374,z),(w,d,.237),bevel=.022)
        peak(s,"tuff",x,-66.884,25.103,1.024,1.54,.729)
        fleuron(s,"liais",x,-67.115,26.429,.102,.767,4)
    # Narthex trusses and the organ screen.
    rect(s,"lambourde",-7.05,-62.286,10.602,7.054,-55.497,12.692)
    rect(s,"creil",-7.085,-62.265,12.698,7.098,-61.314,20.861)
    for q in SIDES:
        x=6.915*q
        rect(s,"creil",x-.748,-62.19,.047,x+.747,-55.28,34.621)
        shaft(s,"liais",x-.46*q,-55.891,.017,22.227,.553,16)
    for j in range(3):
        tube(s,"tuff",[((5.964+.176*j)*sin(t),-57.71-.119*j,6.341+(3.948+.141*j)*cos(t))
                for t in circle(-pi/2,pi/2,46)],.151,10)
    loft(s,"lambourde",[[(6.042*sin(t),y,z) for y,z in ((-57.793,6.374+3.956*cos(t)),
                (-58.721,6.374+3.956*cos(t)),(-58.721,10.678),(-57.793,10.678))]
                for t in circle(-pi/2,pi/2,47)],caps=True,smooth=False)
    for i in range(18):
        u=(i-8.5)*.71
        box(s,"walnut",(u,-56.076,10.414),(.369,1.231,.437),tilt=-.146)
    # Inner portal of the tribune, with rib under the gallery.
    lunette(s,"lutece",0,-56.238,3.742,5.88,6.286,.433,10.717,28)
    for j in range(3):
        ogee(s,("chalk","creil","lambourde")[j],0,-55.978-.094*j,3.702,5.739+j*.153,6.238+j*.139,.147,.271,27)
    for f in SIDES:
        shaft(s,"creil",f*5.895,-56.134,.036,3.822,.301,15)
        x=1.421*f
        for i in range(5):
            o=x+(i-2)*.458
            lancets(s,o,-60.912,3.824,.169,.988,.371,True)
        for j in range(2):
            u=x+f*(j-.5)*1.427
            rect(s,"chene",u-.238,-60.912,.039,u+.236,-60.714,3.857)
            for z in (1.146,2.88):box(s,"walnut",(u,-60.658,z),(.341,.118,1.592),bevel=.024)
        for i in range(4):
            for k,x in enumerate((.36,2.602,2.991)):
                rect(s,"walnut",f*x-.068,-60.97,1.311*i,f*x+.068,-60.626,1.311*i+1.284,.013)
            box(s,"chene",(1.564*f,-60.831,1.25*i+.055),(2.933,.421,.068),bevel=.01)
        for z,v,w,d in ((3.693,.111,3.295,.517),(3.824,.066,3.317,.56),(5.229,.131,3.437,.629),(5.331,.083,3.512,.716)):
            box(s,"chene",(1.683*f,-60.811,z),(w,d,v),bevel=.025)
        for u in (.526,1.32,2.225,2.814):
            oval(s,"fire",(u*f,-60.485,5.358),(.038,.032,.044),8,6)
        shaft(s,"chene",f*2.61,-60.861,.007,5.358,.119)
        rect(s,"chene",1.459*f-1.351,-61.143,.011,1.459*f+1.351,-60.911,3.749)
        for u in (.739,2.019):
            for z in (.883,2.611):
                box(s,"walnut",(u*f,-60.888,z),(1.13,.171,1.47),bevel=.027)
                box(s,"chene",(u*f,-60.781,z),(.952,.083,1.242),bevel=.023)
        shaft(s,"walnut",f*3.103,-60.861,.026,5.33,.233,12)
        shaft(s,"walnut",f*.178,-60.808,.026,5.31,.174,12)
    drum(s,"walnut",.269,5.334,5.47,12,(0,-60.643,0))
    effigy(s,"chene",0,-60.638,5.438,1.177,2)
    ring(s,"brass",.207,6.515,.024,18,6,(0,-60.643,0))
    # Mouldings at the crossing of the tribune and the nave.
    for j in range(4):
        ogee(s,"lutece" if j%2 else "chalk",0,-50.089+j*.118,22.137,
             6.378+j*.107,10.562+j*.119,.147,.215,26)
    for f in SIDES:
        for k in range(4):
            shaft(s,"tuff",f*(6.246+.136*k),-50.171+k*.121,8.18,22.181,.137)
            cap(s,"liais",f*(6.246+.136*k),-50.171+k*.121,21.957,.214,.354,12)
    finish(s,"narthex",root)

# Assembly: grande_galerie
def grande_galerie(root):
    def pointed():
        s=skin()
        d=1.461
        for y in (.137,-.117):
            shaft(s,"liais",-d/2,y,34.923,40.816,.109,13)
            cap(s,"chalk",-d/2,y,40.541,.163,.256)
            shaft(s,"tuff",0,y,40.891,41.339,.087)
        for u in (-d/4,d/4):
            ogee(s,"liais",u,0,40.489,.323,.781,.123,.276,11)
            ogee(s,"chalk",u,-.159,40.473,.275,.637,.056,.079,9)
            for q in SIDES:
                tube(s,"tuff",[(u+q*.31,-.137,40.582),(u+q*.209,-.124,40.669),
                    (u+q*.226,-.13,40.771)],.051,7)
        ogee(s,"tuff",0,0,40.517,.668,1.861,.137,.413)
        ogee(s,"liais",0,-.194,40.52,.764,1.98,.069,.147)
        foil(s,"tuff",0,-.034,41.622,.467,.084,4,10)
        foil(s,"tuff",d/2,-.014,42.103,.312,.069,3,8)
        for z,r in ((35.016,.253),(35.188,.189),(40.533,.178)):
            box(s,"tuff",(-d/2,0,z),(r*2,.68,.156),bevel=.017)
        cap(s,"tuff",-d/2,0,40.368,.247,.268)
        for j in range(7):
            a=tau*j/7
            oval(s,"liais",(-d/2+.208*sin(a),-.185*cos(a),40.54),(.066,.071,.104),7,4)
        effigy(s,"liais",-.731,-.242,43.045,.467,2,False,True)
        return s
    pattern=None
    for i,(w,x,y,ang,n) in enumerate(((40.421,-.296,-66.047,0,28),
                              (15.714,-20.093,-58.194,-pi/2,11),
                              (15.714,19.609,-58.194,pi/2,11),
                              (13.704,-13.112,-50.097,pi,10),(13.308,12.802,-50.097,pi,10))):
        s=skin()
        for j in range(n):
            u=w*((j+.5)/n-.5)
            at=(x+u*cos(ang),y+u*sin(ang),0)
            sx=w/n/1.461
            if not pattern:
                pattern=finish(pointed(),"gallery-tracery",root,at,ang)
                pattern.scale=(sx,1,1)
            else:repeat(pattern,root,at,ang,(sx,1,1))
            for b in (-1,1):
                v=u+b*.308
                box(s,"creil",(v,-.288,42.961),(.356,.384,.284),tilt=.275)
            blossom(s,"liais",u,-.019,44.598,.36)
            blossom(s,"liais",u+.659,-.019,44.598,.36)
        for z,h,d in ((34.776,.133,1.242),(34.961,.254,1.091),(35.175,.177,1.317),
                      (42.581,.198,.912),(42.826,.243,.789),(43.233,.456,1.017),
                      (43.692,.538,1.25),(44.064,.208,1.566),(44.906,.188,.671)):
            box(s,"liais" if h<.231 else "creil",(0,.122,z),(w,d,h))
        box(s,"lead",(0,.961,44.144),(w,1.898,.121))
        for z in (45.119,45.859):
            box(s,"iron",(0,.488,z),(w,.027,.041))
        for j in range(n+1):
            rod(s,"iron",(w*(j/n-.5),.481,44.097),(w*(j/n-.5),.481,45.859),.021,6)
        finish(s,"open-gallery",root,(x,y,0),ang)
    s=skin()
    for i,x in enumerate(PIERS):
        for y in (-66.217,-50.501):
            p=len(s["v"])
            rect(s,"creil",-.977,-.186,34.48,.98,2.466,44.207)
            for t in (-1,0,1):
                u=.733*t
                shaft(s,"liais",u,-.274,35.182,40.886,.21,13)
                cap(s,"chalk",u,-.268,40.515,.276,.364)
                ogee(s,"liais",u,-.294,40.846,.312,.473,.134,.332)
            for j in range(3):ogee(s,"tuff",0,-.384,41.399,.327+.141*j,.552+.217*j,.11,.16)
            for z,w in ((34.986,2.62),(35.238,2.293),(43.072,2.431),(43.44,2.693),(44.061,2.828)):
                box(s,"liais",(0,.234,z),(w,2.298,.238),bevel=.019)
            gargoyle(s,"gris",0,-.947,43.434,.837)
            relocate(s,p,x,y,pi if y>-55 else 0)
    for x,w in TOWERS:
        rect(s,"liais",x-w*.538,-65.991,34.851,x+w*.538,-50.18,35.175)
        rect(s,"creil",x-w*.538,-65.983,43.495,x+w*.538,-49.926,44.271)
        for j in range(4):
            q=len(s["v"])
            R=w*.5-1.63
            rect(s,"lutece",-R,-.23,35.16,R,.82,43.554)
            for t in (-1,1):
                u=t*2.206
                for f in SIDES:
                    v=u+f*.526
                    lancets(s,v,-.272,36.076,.377,3.86,.696,True)
                ogee(s,"liais",u,-.236,39.967,1.002,1.261,.142,.612)
                foil(s,"liais",u,-.451,40.579,.288,.055)
            a=j*pi/2
            relocate(s,q,x+R*sin(a),-58.119-R*cos(a),a)
    finish(s,"gallery-backs",root)

# Assembly: beffroi
def beffroi(root):
    # Thick nested orders around two deep sound openings on all four faces.
    def screen():
        s=skin()
        z=58.662
        for sign in SIDES:
            x=sign*2.11
            for i in range(5):
                r=1.236+.201*i
                h=1.576+.506*i
                y=.981-.337*i
                m=("ombre","gris","creil","liais","tuff")[i]
                ogee(s,m,x,y,z,r,h,.218,.608,22)
                if i:
                    tube(s,"liais",[(x+u,y-.319,z+v) for u,v in span(r+.04,h+.038,20)],.072,8)
                for g in SIDES:
                    u=x+g*(r+.094)
                    if abs(u)<.093 and sign>0:continue
                    box(s,m,(u,y,51.491),(.267,.548,14.275))
                    shaft(s,"liais",u,y-.217,44.198,z,.113,12)
                    cap(s,"chalk",u,y-.24,z-.248,.181,.291,11)
                    drum(s,"tuff",.177,58.171,58.262,12,(u,y-.242,0))
                    drum(s,"tuff",.165,57.948,58.075,12,(u,y-.242,0))
                if i in (2,4):
                    for j,(u,v) in enumerate(span(r+.155,h+.221,14)):
                        oval(s,"tuff",(x+u,y-.318,z+v),(.105,.171,.142),7,4)
            lunette(s,"lutece",x,.257,z,2.104,3.907,1.437,65.193,22)
            for i in range(15):
                u,v=span(2.106,3.981,7)[i]
                oval(s,"liais",(x+u,-.629,z+v),(.114,.124,.159),8,4)
                taper(s,"tuff",[(x+u,-.598,z+v),(x+u-.062,-.739,z+v+.196),(x+u-.014,-.709,z+v+.344)],.082,.044,6)
        # Heavy outer cheeks with crocheted edges.
        for f in SIDES:
            box(s,"creil",(f*5.01,.36,54.624),(1.714,2.079,20.769))
            for x in (4.383,5.803):
                shaft(s,"tuff",x*f,-.652,44.224,59.757,.191,14)
                for j in range(27):
                    z=44.727+j*.544
                    oval(s,"liais",(x*f,-.835,z),(.132,.139,.099),7,4)
                    taper(s,"tuff",[(x*f,-.923,z),(x*f,-.978,z+.122),(x*f,-.911,z+.183)],.064,.041,6)
            peak(s,"creil",5.064*f,-.341,59.264,.984,2.187,1.264)
            cusp(s,"liais",5.064*f,-.879,59.457,.948,2.08,6)
            for j in range(2):
                ogee(s,"tuff",5.064*f,-.819,59.493,.419+.184*j,.685+j*.256,.126,.313,11)
            cap(s,"tuff",5.401*f,-.438,59.128,.334,.517)
            shaft(s,"liais",5.031*f,-.672,44.279,59.527,.328,8)
            gargoyle(s,"gris",4.912*f,-.676,61.894,.748)
        for z,d,h in ((64.542,1.419,.13),(64.896,1.644,.356),(65.678,1.607,1.297),
                      (66.493,2.067,.394),(66.828,2.329,.262),(67.137,2.22,.455),(67.635,1.863,.572)):
            box(s,"liais" if h<.5 else "creil",(0,.145,z),(12.254,d,h))
        for j in range(18):
            x=11.733*((j+.5)/18-.5)
            box(s,"tuff",(x,-.76,65.846),(.338,.53,.825),bevel=.031,tilt=.251)
            oval(s,"liais",(x,-.972,65.431),(.113,.154,.181),7,5)
            for f in SIDES:
                taper(s,"liais",[(x,-.816,65.652),(x+.161*f,-1.126,65.852),
                    (x+.147*f,-1.059,66.022)],.092,.046,6)
        for j in range(15):
            x=11.718*((j+.5)/15-.5)
            foil(s,"liais",x,-.444,68.359,.416,.079,4,7)
        box(s,"tuff",(0,-.427,67.917),(12.02,.57,.139),bevel=.029)
        box(s,"tuff",(0,-.427,68.887),(12.02,.57,.226),bevel=.028)
        for f in SIDES:gargoyle(s,"gris",f*2.974,-.913,67.65,.869)
        return s

    def louvres():
        s=skin()
        for f in SIDES:
            x=f*2.113
            for side in SIDES:
                box(s,"iron",(x+1.198*side,1.342,51.547),(.112,.383,15.305))
            for j in range(7):
                z=45.342+j*2.004
                angle=.394
                for i in range(6):
                    box(s,"gunmetal",(x+(i-2.5)*.419,1.64,z),(.429,.149,2.084),tilt=-angle)
                    box(s,"spire2",(x+(i-2.5)*.419,1.666,z-.134),(.038,.119,1.345),tilt=-angle)
                for i in range(16):
                    u=x+(i-7.5)*.161
                    peak(s,"gunmetal",u,2.065,z-.831,.085,-.292,.114)
                box(s,"spire",(x,2.042,z-.817),(2.464,.194,.13))
            for j in range(13):
                u=x+(j-6)*.194
                rod(s,"iron",(u,.634,44.116),(u,.634,45.456),.023,6)
            rod(s,"iron",(x-1.303,.634,45.346),(x+1.303,.634,45.346),.041,7)
        return s

    aperture=None
    for i,(x,w) in enumerate(TOWERS):
        full=(14.91,13.69)[i]
        A=(full-1.36)/2
        plinth=skin()
        box(plinth,"creil",(0,0,44.014),(full,13.76,.448),bevel=.023)
        finish(plinth,"north-seat" if not i else "south-seat",root,(x,(REAR+BELL)/2,0))
        B=(REAR-BELL)/2
        y=(BELL+REAR)/2
        s=skin()
        for j in range(4):
            a=pi*j/2
            r=A if j%2 else B
            l=B if j%2 else A
            u,v,_=radial(a,r,0)
            at=(x+u,y+v,0)
            sx=l/5.74
            if aperture:
                repeat(aperture,root,at,a,(sx,1,1))
                repeat(slats,root,at,a,(sx,1,1))
            else:
                aperture=finish(screen(),"belfry-face",root,at,a)
                slats=finish(louvres(),"sound-shutters",root,at,a)
                slats.scale=(sx,1,1)
                aperture.scale=(sx,1,1)
            box(s,"iron",(u*.911,v*.911,69.723),(l*2,.029,.036),a)
            for k in range(13):
                rod(s,"iron",radial(a,r*.911,68.055,l*(k/6-1)),radial(a,r*.911,69.724,l*(k/6-1)),.017,5)
        for q in SIDES:
            for f in SIDES:
                u,v=q*A,f*B
                box(s,"creil",(u,v,52.108),(1.015,1.061,15.802))
                shaft(s,"liais",u+.365*q,v+.365*f,44.033,60.277,.239,13)
                fleuron(s,"tuff",u+.41*q,v+.41*f,59.791,.385,3.414,7)
                box(s,"creil",(u,v,64.441),(1.039,1.029,4.254))
                box(s,"liais",(u,v,68.397),(1.176,1.153,1.171))
        rect(s,"lead3",-A,-B,66.758,A,B,68.127)
        turn(s,"lead",[(5.288,68.105),(.129,70.331)],8,smooth=False)
        for j in range(8):
            a=tau*j/8
            rod(s,"solder",radial(a,5.288,68.142),(0,0,70.331),.057)
        rod(s,"iron",(0,0,70.21),(0,0,72.42),.025,7)
        u,v=A*(-1 if i==0 else 1),-B+.738
        drum(s,"creil",.733,68.107,69.411,8,(u,v,0))
        turn(s,"liais",[(.837,69.389),(.022,70.797)],8,(u,v,0),smooth=False)
        fleuron(s,"gris",u,v,70.609,.108,.65,3)
        finish(s,"north-belfry" if i==0 else "south-belfry",root,(x,y,0))

# Assembly: cloches
def cloches(root):
    # Reference planes at the sommier and the enrayure supérieure.
    # The interior bracing and elevations of the yokes are interpretive.
    timber=skin()
    w0,w1=9.75,7.75
    H=24.2
    for j in range(6):
        z=(H-.371)*j/5+.19
        w=w0-j*(w0-w1)/5
        for f in SIDES:
            v=f*(w-.364)/2
            box(timber,"chene",(v,0,z),(.364,w,.372),bevel=.011)
            box(timber,"walnut",(0,v,z),(w-.258,.378,.364),bevel=.015)
            box(timber,"walnut",(0,v*.42,z),(w-.619,.238,.297))
            if j in (1,3,5):
                for i in range(18):
                    u=(i-8.5)*(w-.421)/18
                    box(timber,"chene",(u,v*.726,z-.181),((w-.532)/18,abs(v*.504),.111))
            for q in SIDES:
                u=v*q
                for p in (-1,0,1):
                    box(timber,"iron",(u*.937,v*.989,z+.083*p),(.331,.438,.053))
                if j==5:continue
                z2=z+(H-.373)/5
                ux=u-.187*q*f
                vx=v-.187*f
                beam(timber,"walnut",(u,v,z),(ux,vx,z2),.353,.365)
                beam(timber,"chene",(u,v,z+.23),(0,vx,z2-.231),.211,.159)
                beam(timber,"chene",(u,v,z+.24),(ux,0,z2-.231),.211,.171)
                beam(timber,"chene",(0,v,z+.27),(ux,vx,z2-.211),.165,.149)
                beam(timber,"chene",(u,0,z+.27),(ux,vx,z2-.211),.165,.149)
    for j in range(len(timber["v"])):
        x,y,z=timber["v"][j]
        timber["v"][j]=(x,y,max(0,min(z,H)))
    box(timber,"iron",(0,0,H-.019),(w1-.211,w1-.211,.038))
    for i,(x,w) in enumerate(TOWERS):
        if not i:model=finish(timber,"oak-belfry",root,(x,-58.19,42.495))
        else:repeat(model,root,(x,-58.19,42.495))

    s=skin()
    p=[(.997,.035),(1,.057),(.998,.079),(.949,.128),(.904,.169),(.82,.297),
       (.768,.429),(.699,.614),(.637,.829),(.59,1.116),(.57,1.247),(.57,1.397),
       (.562,1.468),(.516,1.496),(.484,1.546),(.394,1.577),(.332,1.611),(.088,1.652),(0,1.652)]
    turn(s,"bell-alloy",p,69)
    turn(s,"apostle",[(0,1.502),(.322,1.482),(.435,1.421),(.47,1.322),(.473,1.107),
            (.521,.847),(.611,.496),(.70,.258),(.807,.097),(.841,0),(.949,0),(.997,.035)],69)
    for r,z in ((.953,.114),(.923,.146),(.804,.351),(.592,1.113),(.571,1.214),
                (.575,1.372),(.561,1.461)):
        ring(s,"patina",r,z,.0145,64,7)
    for j in range(24):
        a=tau*j/24
        oval(s,"brass",radial(a,.57,1.306),(.032,.026,.038),7,4)
    rod(s,"iron",(0,0,1.55),(0,0,-.286),.039,16)
    oval(s,"iron",(0,0,.097),(.152,.152,.213),23,13)
    for g in SIDES:
        tube(s,"bell-alloy",[(g*.19,-.171,1.582),(g*.198,-.167,1.847),(g*.183,.147,1.847),(g*.18,.148,1.604)],.062,9)
    box(s,"chene",(0,0,1.954),(2.414,.47,.431),bevel=.035)
    rod(s,"iron",(-1.48,0,1.983),(1.48,0,1.983),.11,16)
    for u in (-1,-.66,.66,1):box(s,"iron",(u,0,1.93),(.076,.491,.553))
    for i,d in enumerate((2.62,2.065,1.828,1.725,1.536,1.393,1.267,1.207,1.097,.997)):
        x=(12.74 if i<2 else -12.99)+(-1.994 if not i%2 else 1.994)
        y=-58.19+(0 if i<2 else -1.09 if (i-2)%4<2 else 1.124)
        z=(52.173 if i<2 or i>=6 else 47.412)-d*.991
        if not i:
            proto=finish(s,"cast-bell",root,(x,y,z))
            proto.scale=(d/2,d/2,d/2)
        else:repeat(proto,root,(x,y,z),0,d/2)
        bearer=skin()
        for f in SIDES:
            xx=f*(1.153*d/2+.133)
            box(bearer,"chene",(xx,0,1.39),(.259,.361,2.786))
            box(bearer,"iron",(xx,0,2.764),(.33,.472,.176))
            beam(bearer,"walnut",(xx,-.24,2.773),(xx,-1.66,.191),.213,.212)
        for g in ((-.579,.58) if i==0 else (0,-1.6)):
            box(bearer,"walnut",(0,g,.02),(4.056,.314,.236))
        for g in (0,-1.6):
            for side in SIDES:
                beam(bearer,"chene",(side*1.86,g,.016),(side*1.86,g,-1.96),.238,.261)
                beam(bearer,"walnut",(side*1.86,g,-1.91),(side*1.013,g,.01),.192)
        for side in SIDES:
            box(bearer,"walnut",(1.611*side,-.5,.002),(.211,2.456,.179))
            box(bearer,"walnut",(1.835*side,-.745,-1.911),(.301,6.043,.277))
        finish(bearer,"yoke-frame",root,(x,y,z+d*.991-2.808))

# Assembly: foret
def foret(root):
    # Oak trusses. Each bay has four intermediate rafter pairs between
    # the two principals. The cross-bracing is diagrammatic, not a survey
    # of each irregular joint, repair, mortise or carpenter's mark.
    def truss(big):
        s=skin()
        a=7.342
        w=.277 if big else .143
        for f in SIDES:
            beam(s,"new-oak",(a*f,0,35.019),(0,0,45.727),w,w+.052)
            beam(s,"new-oak",(6.571*f,0,35.324),(5.379*f,0,37.829),.163,.166)
            beam(s,"walnut",(6.21*f,0,35.074),(6.21*f,0,36.645),.132)
            beam(s,"new-oak",(3.944*f,0,39.871),(1.16*f,0,43.877),.114,.161)
            if big:
                beam(s,"new-oak",(4.187*f,0,34.987),(4.187*f,0,39.486),.192,.208)
                beam(s,"new-oak",(.489*f,0,37.571),(4.353*f,0,38.928),.19,.215)
                for v in (3.21,5.234,6.21):
                    rod(s,"chene",(v*f,-.198,35.052),(v*f,.185,35.052),.042,8)
                beam(s,"new-oak",(3.776*f,0,35.064),(.103*f,0,38.517),.15,.19)
        for z,u in ((35.109,7.248),(39.404,4.466),(41.709,2.827),(43.527,1.464)):
            if not big and z<36:
                for f in SIDES:box(s,"new-oak",(f*6.228,0,z),(2.11,w,w))
            else:box(s,"new-oak",(0,0,z),(u*2,w,w+.032))
        if big:
            box(s,"new-oak",(0,0,40.322),(.296,.336,10.793))
            for z in (35.23,39.412,43.564):
                box(s,"iron",(0,0,z),(.323,.344,.127))
                rod(s,"iron",(0,-.188,z),(0,.184,z),.047)
        return s

    models={}
    for az,l,h,n in ((0,-52.031,-7.61,10),(0,7.61,APSE,6),(pi/2,-22.314,-7.761,4),(pi/2,7.761,22.314,4)):
        pitch=(h-l)/n
        s=skin()
        for j in range(n*5+1):
            y=l+pitch*j/5
            big=not j%5
            at=(-y*sin(az),y*cos(az),0)
            if big in models:repeat(models[big],root,at,az)
            else:models[big]=finish(truss(big),"principal" if big else "chevron",root,at,az)
        for f in SIDES:
            for r,z in ((7.13,34.846),(4.181,35.378),(4.181,39.231),(2.797,41.555),(1.516,43.261)):
                box(s,"new-oak",(f*r,(h+l)*.5,z),(.221,h-l+.248,.183))
            for j in range(n):
                y=l+j*pitch
                beam(s,"new-oak",(f*4.172,y,35.431),(f*4.172,y+pitch,39.185),.153)
                beam(s,"new-oak",(f*4.023,y,39.161),(f*4.023,y+pitch,35.498),.149)
        finish(s,"oak-lacing",root,origin,az)
    s=skin()
    for j in range(8):
        a=j*pi/4
        x,y,_=radial(a,3.26,0)
        box(s,"new-oak",(x,y,37.705),(.434,.421,6.132),a)
        beam(s,"new-oak",(x,y,40.478),radial(a,2.649,46.126),.289,.29)
        for f in SIDES:
            beam(s,"new-oak",radial(a,2.754,44.733),radial(a,6.813,35.241,1.6*f),.312,.331)
    for r,z in ((6.377,35.038),(3.237,35.83),(3.285,40.069),(2.688,44.413)):
        for j in range(8):
            beam(s,"new-oak",radial(j*pi/4,r,z),radial((j+1)*pi/4,r,z),.396,.414)
    for f in SIDES:
        for q in SIDES:
            beam(s,"walnut",(f*7.328,q*7.342,35.008),(0,0,45.588),.323,.332)
        box(s,"walnut",(f*2.666,0,34.978),(.478,14.834,.452))
        box(s,"walnut",(0,f*2.61,35.36),(14.818,.464,.413))
    for a in circle(pi/2,pi*1.5,25):
        x,y,z=radial(a,7.397,34.899)
        beam(s,"new-oak",(x,y+APSE,z),(0,APSE,45.711),.169,.169)
    finish(s,"tabouret",root)

# Assembly: couverture
def couverture(root):
    # Butt-jointed sheets on a boarded deck. Standing seams are real
    # rounded rolls with a flatter lap running across each course.
    E=35.043
    P=7.928
    stream=[1216]
    for az,l,h,quantity in ((0,-52.316,APSE,137),(pi/2,-22.663,22.66,72)):
        s=skin()
        pitch=(h-l)/quantity
        for f in SIDES:
            for j in range(quantity):
                y=l+j*pitch
                for k in range(7):
                    r0=P*k/7
                    r1=P*(k+1)/7
                    def on(r,v,t=0):
                        return (f*r,v,RIDGE-(RIDGE-E)*(r/P)+t)
                    def row(t):
                        return [on(r,v,t) for r,v in ((r0,y),(r1,y),(r1,y+pitch),(r0,y+pitch))][::f]
                    c=("lead","lead","lead2","lead","lead","lead3","lead2")[int(sample(stream)*7)]
                    loft(s,c,[row(-.106),row(0)],smooth=False,caps=True)
                    beam(s,"solder",on(r1,y,.008),on(r1,y+pitch,.008),.035,.052)
                rod(s,"lead2",on(0,y,.012),on(P,y,.012),.044,7)
                if abs(y)>8.6 and j%8==1:
                    pos=5.723 if j%24==1 else 5.411
                    x,yy,z=on(pos,y)
                    o=len(s["v"])
                    peak(s,"gunmetal",0,0,z-.123,.316,.373,.328)
                    for v in SIDES:
                        beam(s,"lead3",(.387*v,-.251,z-.091),(0,-.251,z+.312),.099,.087)
                        beam(s,"lead2",(.323*v,-.073,z-.056),(.176*v,.612,z+.491),.308,.059)
                    relocate(s,o,x,yy,f*pi/2)
            box(s,"lead3",(f*7.839,(h+l)/2,34.849),(.353,h-l,.409))
        for a,b in ((l,-2.786),(2.786,h)):
            rod(s,"zinc",(0,a,RIDGE),(0,b,RIDGE),.114,10)
            box(s,"spire2",(0,(a+b)/2,RIDGE+.373),(.081,b-a,.068))
            box(s,"gunmetal",(0,(a+b)/2,RIDGE+.644),(.049,b-a,.044))
        finish(s,"standing-seams",root,origin,az)
    s=skin()
    for f in SIDES:
        for q in SIDES:
            beam(s,"lead3",(f*1.319,q*1.319,RIDGE-1.7),(f*7.9,q*7.9,E+.156),.429,.114)
    for j in range(5):
        a=pi/2+pi*j/5
        A=radial(a,P,E)
        B=radial(a+pi/5,P,E)
        def p(u,v,t):
            return (((1-u)*A[0]+u*B[0])*v,APSE+((1-u)*A[1]+u*B[1])*v,RIDGE+(E-RIDGE)*v+t)
        for i in range(9):
            u=i/9
            rod(s,"lead2",p(u,0,.018),p(u,1,.018),.043,7)
            for k in range(7):
                m=("lead","lead","lead3","lead2")[(j+i+k*2)%4]
                loft(s,m,[[p(x,y,t) for x,y in ((u,k/7),(u,(k+1)/7),(u+1/9,(k+1)/7),
                     (u+1/9,k/7))] for t in (-.127,0)],caps=True,smooth=False)
                beam(s,"lead2",p(u,(k+1)/7,.023),p(u+1/9,(k+1)/7,.023),.056)
    peak(s,"creil",0,-52.154,34.689,P,RIDGE-34.88,.352)
    for f in SIDES:
        beam(s,"liais",(f*7.835,-52.281,34.816),(0,-52.281,RIDGE+.023),.385,.391)
    for y in (-52.281,APSE):
        rod(s,"gunmetal",(0,y,RIDGE-.773),(0,y,RIDGE+2.926),.059)
        rod(s,"gunmetal",(-.667,y,RIDGE+2.221),(.667,y,RIDGE+2.221),.046)
        turn(s,"lead",[(.29,0),(.35,.19),(.23,.411),(.069,.932)],8,(0,y,RIDGE))
    finish(s,"apse-cap",root)
    crest=None
    for az,l,h,count in ((0,-52.23,-2.758,49),(0,2.758,APSE,31),(pi/2,-22.46,-2.75,20),(pi/2,2.75,22.46,20)):
        pitch=(h-l)/count
        for j in range(count):
            y=l+(j+.5)*pitch
            at=(-sin(az)*y,cos(az)*y,RIDGE)
            if crest:
                repeat(crest,root,at,az+pi/2,(pitch,1,1))
                continue
            s=skin()
            for f in SIDES:
                tube(s,"spire",[(.496*f,0,.116),(.38*f,0,.527),(.132*f,0,.662),(0,0,.791)],.048,6)
                rose(s,"spire",f*.247,0,.367,.119,.053,.097,15)
                rod(s,"spire",(f*.137,0,.207),(-f*.337,0,.546),.033,6)
            fleuron(s,"gunmetal",0,0,.391,.079,.761,3,4)
            crest=finish(s,"cresting",root,at,az+pi/2)

# Assembly: horloges
def horloges(root):
    # Four secondary dials. Hands frozen, without a reconstruction of
    # the destroyed clockwork, weights or a claim of mechanical operation.
    s=skin()
    y=-7.432
    z=37.091
    for u in SIDES:
        beam(s,"lead3",(u*2.118,y,35.036),(u*.793,y,37.784),.271,.221)
        fleuron(s,"gunmetal",u*1.52,y-.011,35.22,.164,2.732,4,5)
        box(s,"night",(u*.989,y+.041,35.848),(.911,.131,1.091))
        for i in range(5):
            box(s,"gunmetal",(u*(.75+i*.144),y-.074,35.811),(.029,.047,.992))
        shaft(s,"spire2",u*.732,y-.097,35.124,37.571,.069)
        ogee(s,"lead3",u*.363,y-.097,35.916,.276,.352,.076,.201)
        ogee(s,"zinc",u*.997,y-.071,35.664,.407,.533,.08,.221)
        r=1.056*u
        beam(s,"lead2",(r,y-.209,z+.36),(0,y-.209,z+2.035),.174,.164)
        beam(s,"gunmetal",(.995*r,y-.308,z+.268),(0,y-.308,z+1.986),.096,.048)
        beam(s,"zinc",(u*2.354,y-.319,35.992),(0,y-.319,35.992),.051,.059)
        loft(s,"lead3",[[(v,t,h) for v,h in ((r,z+.323),(0,z+2.064),(0,z+2.152),(r,z+.416))][::u]
                    for t in (y-.256,y+3.159)],caps=True,smooth=False)
        for j in (1,2,3,4):
            t=y+j*.61-.071
            rod(s,"zinc",(r,t,z+.416),(0,t,z+2.15),.023,6)
    peak(s,"spire",0,y+.12,35.059,2.097,3.555,.203)
    rect(s,"zinc",-.66,y-.047,35.042,.66,y+.185,36.376)
    for f in SIDES:
        box(s,"lead2",(f*1.158,y-.114,35.422),(.741,.143,.162))
        peak(s,"lead",f*.368,y-.13,36.196,.253,.274,.11)
        beam(s,"zinc",(.749*f,y-.261,37.667),(.107*f,y-.261,38.807),.118)
        box(s,"spire2",(.754*f,y-.298,37.108),(.094,.116,1.478),bevel=.019)
    rect(s,"spire",-.88,y-.037,35.059,.88,y+2.058,z+.587)
    peak(s,"spire2",0,y+1.421,z+.274,1.011,1.764,3.11)
    ogee(s,"lead",0,y-.213,z+.715,.682,1.013,.085,.152)
    foil(s,"zinc",0,y-.255,z+.789,.41,.058,3)
    box(s,"iron",(0,y-.171,z),(1.647,.261,1.412),bevel=.027)
    box(s,"liais",(0,y-.314,z),(1.422,.038,1.295),bevel=.014)
    bull(s,"creme",0,y-.339,z,.642,.031,72)
    rose(s,"apostle",0,y-.352,z,.626,.021,.03,70)
    rose(s,"brass",0,y-.365,z,.564,.009,.026,64)
    rose(s,"tarnish",0,y-.367,z,.406,.006,.022,64)
    for j in range(60):
        a=j*tau/60
        r=.569 if j%5 else .545
        beam(s,"iron",(sin(a)*r,y-.372,z+r*cos(a)),(sin(a)*.615,y-.372,z+.615*cos(a)),.009 if j%5 else .015)
    for j,t in enumerate(("XII","I","II","III","IIII","V","VI","VII","VIII","IX","X","XI")):
        a=j*pi/6
        def cart(u,v):
            return (u*cos(a)+v*sin(a),y-.379,z+v*cos(a)-u*sin(a))
        n=len(t)
        for i,c in enumerate(t):
            u=(i-(n-1)/2)*.061
            if c=="I":
                beam(s,"iron",cart(u,.423),cart(u,.552),.016,.008)
                for h in (.425,.55):beam(s,"iron",cart(u-.018,h),cart(u+.018,h),.009)
            else:
                for q in SIDES:beam(s,"iron",cart(u+q*.027,.555),cart(u-(.026 if c=="X" else 0)*q,.423),.013)
    for j,(t,r) in enumerate(((pi/2,.572),(.653,.421))):
        dx,dz=r*sin(t),r*cos(t)
        beam(s,"black",(-dx*.237,y-.414-.049*j,z-dz*.237),(dx,y-.414-.049*j,z+dz),.042,.028)
        rose(s,"iron",dx*.661,y-.418-.045*j,z+dz*.661,.039,.026,.024,16)
    bull(s,"gold",0,y-.482,z,.046,.048,20)
    for i,(x,y,z) in enumerate(s["v"]):
        s["v"][i]=(x,y,z+1.006*max(0,min(1,(z-35.486)/.739)))
    model=finish(s,"cadrans",root,(15.23,0,0))
    repeat(model,root,(-15.23,0,0))
    for f in SIDES:repeat(model,root,(15.23*f,0,0),pi)

# Assembly: fleche
def fleche(root):
    # The 7 m square around the octagon is the lower shaft's timber
    # envelope. The two open stages have distinct window tracery.
    s=skin()
    for r,R,z,h in ((3.541,3.512,40.68,8.833),(3.51,3.633,49.04,.319),
          (3.624,3.881,49.331,.15),(3.87,3.76,49.461,.147),(3.73,3.752,49.548,.112),
          (3.33,3.619,55.132,.219),(3.594,3.617,55.295,.124),
          (3.57,3.014,55.387,.296),(2.69,2.884,59.82,.268),(3.1,2.36,60.01,.621)):
        turn(s,"spire2" if h<.2 else "spire",[(r/cos(pi/8),z),(R/cos(pi/8),z+h)],8,smooth=False)
    for z,r in ((49.59,3.75),(55.34,3.568),(60.026,2.91)):
        drum(s,"gunmetal",r/cos(pi/8),z-.126,z+.042,8)
    finish(fleche_skin(s),"fleche-cornices",root)
    s=skin()
    for i in range(8):
        a=pi*(i+.5)/4
        p0=radial(a,3.568,35.796)
        p1=radial(a,3.568,55.47)
        mid=radial(a,3.568,40.28)
        beam(s,"walnut",p0,mid,.312,.294)
        beam(s,"walnut",mid,radial(a,3.568,49.641),.312,.294)
        beam(s,"gunmetal",radial(a,3.568,49.58),p1,.251,.246)
        for k in range(4):
            z=35.817+4.897*k
            b=a+pi/4
            if k==3:break
            for f in (0,1):
                beam(s,"new-oak",radial(a,3.55,z+4.839*f),radial(b,3.55,z+4.839*(1-f)),.213,.199)
            beam(s,"new-oak",radial(a,3.551,z),radial(b,3.551,z),.247)
        beam(s,"gunmetal",p1,radial(a,2.823,60.176),.199,.193)
        beam(s,"chene",radial(a,2.49,60.176),radial(a,.123,89.811),.132)
    box(s,"walnut",(0,0,62.418),(.232,.238,53.731))
    finish(fleche_skin(s),"fut",root,origin,-pi/8)
    s=skin()
    y=-3.546
    d=3.54*sin(pi/8)/cos(pi/8)
    for i in range(-1,3):
        for j in range(8):
            u=(i-.5+(j%2)*.5)*d
            z=43.148+j*.79
            def row(v):
                return [(max(-d,min(d,u+t*d)),v,min(49.17,z+b)) for t,b in ((0,-.781),(-.492,0),(0,.781),(.492,0))]
            if -d-.1<u<d+.1:
                loft(s,("spire","spire2","gunmetal","spire2")[(2*j+i*3)%4],[row(y-.046),row(y+.011)],caps=True,smooth=False)
    for f in SIDES:
        shaft(s,"spire",f*d,y,42.833,49.473,.121)
        shaft(s,"gunmetal",f*1.393,y-.053,49.568,53.152,.186,12)
        for t in (-.156,.158):
            lamprey(s,"spire2",f*(1.337+t),y-.166,49.673,3.365,.077)
            ogee(s,"spire",f*.541,y+t*.67,52.113,.482,.937,.078,.15)
        for v in (49.682,50.279,53.012,55.003):
            drum(s,"lead3",.197,v,v+.062,9,(f*1.343,y-.125,0))
        for i in range(7):
            a=i/7
            v=53.02+1.973*a
            u=1.278*sqrt(1-a*a)
            oval(s,"spire2",(u*f,y-.145,v),(.092,.133,.115),8,5)
        for j in range(2):
            v=52.244+j*.237
            beam(s,"spire",(f*1.45,y+.015,v),(.964*f,y+.014,v+.569),.341,.152)
    rose(s,"spire2",0,y-.083,48.229,.567,.087,.112,30)
    foil(s,"spire",0,y-.142,48.229,.591,.066)
    for x in (-1.477,0,1.474):
        shaft(s,"spire2",x,y-.005,49.626,52.274,.082)
    for z,f,q in ((49.627,1.553,3.708),(55.422,1.437,3.46)):
        for k in range(-4,5):
            u=k*f/4
            box(s,"spire2",(u,-q,z+.34),(.083,.115,.694),bevel=.02)
            if k<4:
                ogee(s,"gunmetal",u+f/8,-q,z+.377,f/8-.057,.191,.079,.142,6)
        for h,w in ((.036,.122),(.611,.109),(.709,.096)):
            box(s,"gunmetal" if h<.1 else "spire2",(0,-q,z+h),(f*2+.089,.173,w),bevel=.013)
    ogee(s,"spire2",0,y-.019,52.879,1.223,2.004,.141,.218,16)
    ogee(s,"gunmetal",0,y+.091,52.917,1.121,1.862,.102,.13,16)
    foil(s,"spire",0,y-.064,53.787,.823,.084,4,14)
    for f in SIDES:
        tube(s,"gunmetal",[(1.039*f,y,52.261),(.982*f,y,53.188),(.334*f,y,54.399),(0,y,54.673)],.067,7)
        shaft(s,"gunmetal",1.108*f,-2.841,55.593,58.853,.226)
        lamprey(s,"spire2",.928*f,-2.984,55.63,2.923,.101)
        beam(s,"spire",(1.256*f,-2.967,55.417),(1.113*f,-2.823,59.976),.258,.249)
        # Satellite turrets stand clear of the upper stage.
        x=1.376*f
        shaft(s,"spire",x,-3.286,55.388,58.772,.077)
        ogee(s,"spire2",x,-3.155,58.05,.102,.378,.051,.201,6)
        beam(s,"spire",(1.122*f,-2.83,57.225),(1.386*f,-3.304,58.089),.127)
    ogee(s,"spire2",0,-2.907,58.198,.964,1.597,.182,.292)
    ogee(s,"gunmetal",0,-2.936,58.232,.802,1.328,.093,.23)
    foil(s,"spire2",0,-2.994,59.029,.551,.066,3)
    for f in SIDES:
        rod(s,"spire",(.743*f,-2.95,58.071),(.497*f,-2.95,59.062),.087)
    peak(s,"spire2",0,-2.691,59.87,1.17,2.722,.406)
    peak(s,"gunmetal",0,-2.946,59.901,.889,2.236,.188)
    cusp(s,"spire2",0,-3.046,59.649,1.031,2.913,6)
    bull(s,"night",0,-3.034,60.456,.319,.064,18)
    rose(s,"spire2",0,-3.081,60.456,.273,.071,.089,21)
    foil(s,"spire",0,-3.129,60.456,.281,.032,3)
    for f in SIDES:
        for h,w,d in ((49.369,1.267,3.683),(55.311,1.131,3.52)):
            beam(s,"zinc",(f*w,-d+.101,h+.207),(f*w,-d-.52,h-.187),.089)
            beam(s,"gunmetal",(f*(w+.121),-d+.023,h+.149),(f*(w+.06),-d-.521,h-.176),.064)
            oval(s,"spire2",(f*w,-d-.516,h-.18),(.069,.114,.081),8,5)
        for j in range(6):
            x=f*(.102+j*.174)
            for i in range(4):
                t=.25+i*.095
                rod(s,"gunmetal",(x+t*.185,y-.043,48.306-t),(x-.11+t*.19,y-.043,48.451-t),.013,6)
        for j in range(12):
            t=j*pi/12
            oval(s,"zinc",(.837*sin(t)*f,y-.145,53.787+.837*cos(t)),(.051,.071,.047),7,5)
    for x,y,z,r,h in ((1.442,-3.481,58.303,.245,6.443),(1.155,-2.794,59.691,.301,8.011)):
        fleuron(s,"spire",x,y,z,r,h,11,4)
        for j in range(4):
            a=j*pi/2
            u=x+sin(a)*r*.774
            v=y+cos(a)*r*.774
            shaft(s,"spire2",u,v,z-.244,z+1.262,.081)
            fleuron(s,"spire2",u,v,z+1.122,.087,1.266,3)
        rod(s,"gunmetal",(x,y,z+h-.234),(x,y,z+h+.397),.026,7)
        for i in range(3):
            z1=z+h-.394*(i+1)
            ring(s,"spire2",.038,z1,.029,12,5,(x,y,0))
    obj=finish(fleche_skin(s),"openwork",root,origin,-pi/8)
    for i in range(1,8):repeat(obj,root,origin,(i-.5)*pi/4)

# Assembly: aiguille
def aiguille(root):
    # The octagonal needle tapers to an open basket. The 112 crochets
    # occupy 14 levels along each of the eight arrises.
    def radius(t):return 2.193*(1-t)+.221*t-.217*t*(1-t)
    def z(t):return 60.016+(89.95-60.016)*t
    def edge(i,t):return radial((i-.5)*pi/4,radius(t),z(t))
    def p(u,t,offset=0):
        a,b,c=edge(0,t)
        x,y,v=edge(1,t)
        return (a+(x-a)*u,b-offset,c)
    s=skin()
    for j in range(15):
        t=j/15
        w=(j+.5)/15
        t2=(j+1)/15
        A=p(.5,t)
        B=p(1,w)
        C=p(.5,t2)
        D=p(0,w)
        loft(s,("spire","spire2")[j%2],[[p(0,t),A,p(1,t)],[D,p(.5,w),B],
            [p(0,t2),C,p(1,t2)]],closed=False,smooth=False)
        for f in (0,1):
            rod(s,"zinc",p(.5,t,.016),p(f,w,.016),.022,6)
            rod(s,"zinc",p(.5,t2,.016),p(f,w,.016),.022,6)
        if j<13:
            oval(s,"gunmetal",p(.5,t+.006,.015),(.046,.032,.086),7,5)
    for j in range(15):
        rod(s,"spire2",edge(0,j/15),edge(0,(j+1)/15),.082-.043*j/15,10)
    face=finish(s,"fleche-point",root,origin,-pi/8)
    for j in range(1,8):repeat(face,root,origin,(j-.5)*pi/4)
    s=skin()
    taper(s,"gunmetal",[(0,0,-.078),(0,-.187,.189),(0,-.493,.317),(0,-.633,.25),(0,-.701,.129)],.085,.063,9)
    oval(s,"spire",(0,-.711,.12),(.113,.094,.127),11,6,.17)
    for f in SIDES:
        tube(s,"spire2",[(0,-.235,.146),(.117*f,-.289,.286),(.14*f,-.42,.441),(.062*f,-.48,.484)],
                [.078,.069,.087,.028],8)
        taper(s,"spire",[(0,-.636,.18),(.112*f,-.674,.202),(.161*f,-.723,.113)],.067,.015,8)
    turn(s,"spire2",[(.086,-.182),(.1,-.121),(.107,-.063),(.157,.071),(.116,.166),(.099,.248)],9)
    model=None
    for j in range(14):
        t=.1329+j*.0582
        scale=1.049-.296*j/14
        for i in range(8):
            a=(i-1)*pi/4
            at=radial(a,radius(t),z(t))
            if model:repeat(model,root,at,a,scale)
            else:
                model=finish(s,"crochet",root,at,a)
                model.scale=(scale,scale,scale)
    s=skin()
    drum(s,"iron",.052,SUMMIT-12,SUMMIT,24)
    turn(s,"spire",[(.289,89.293),(.341,89.358),(.302,89.519),(.216,89.561),(.198,89.77),
            (.419,90.113),(.514,90.394),(.422,90.612)],32)
    for r,h,m in ((.376,90.1,"gunmetal"),(.532,90.261,"brass"),(.528,90.444,"electrum"),
              (.428,90.571,"brass"),(.162,90.741,"patina"),(.102,92.327,"gunmetal"),(.094,93.328,"brass"),
              (.069,95.491,"gunmetal")):
        ring(s,m,r,h,r*.122,42,9)
    for j in range(16):
        a=j*tau/16
        tube(s,"gunmetal",[radial(a,d,h) for d,h in ((.196,89.657),(.268,89.934),(.488,90.089),(.546,90.427))],.034,8)
        tube(s,"gold",[radial(a+b,d,h) for b,d,h in ((-.203,.498,90.453),(0,.548,90.739),(.203,.49,90.453))],.034,8)
        oval(s,"electrum",radial(a,.553,90.734),(.033,.033,.076),10,5)
    for f in SIDES:
        beam(s,"iron",(0,0,94.456),(f*1.011,0,94.456),.069,.096)
        oval(s,"brass",(f*.931,0,94.456),(.043,.092,.144),12,8)
        shaft(s,"apostle",f*1.028,0,94.253,94.697,.041)
        for b in SIDES:
            tube(s,"brass",[(f*.061,0,94.456+b*.639),(f*.109,0,94.456+b*.361),
                (f*.349,0,94.456+b*.114),(f*.579,0,94.456+b*.054)],.018,7)
            rod(s,"gunmetal",(f*.067,0,94.456+b*.073),(f*.38,0,94.456+b*.382),.017,7)
            oval(s,"gold",(f*.37,0,94.456+b*.371),(.037,.025,.057),9,5)
        tube(s,"iron",[(f*.041,0,92.079),(f*.11,0,92.448),(f*.213,0,92.739),(f*.137,0,92.881)],.026,8)
    for z0 in (90.928,91.778,92.394,93.474,94.451,95.595):
        oval(s,"apostle",(0,0,z0),(.102,.102,.144),14,9)
        ring(s,"brass",.104,z0,.021,19,6)
    finish(s,"iron-cross",root)
    s=skin()
    # A gilded silhouette inspired by the raised phoenix wings of 2023.
    drum(s,"gold",.066,-.034,.13,22)
    oval(s,"electrum",(-.018,0,.298),(.303,.107,.176),28,15)
    tube(s,"gold",[(-.127,0,.231),(-.24,0,.31),(-.298,0,.518),(-.378,0,.578)],
           [.114,.139,.071,.047],17)
    oval(s,"gold",(-.338,0,.588),(.074,.061,.067),21,12)
    for i in range(4):
        u=-.39+.029*i
        oval(s,"gold",(u,0,.652),(.017,.023,.051-.008*i),11,7)
    taper(s,"brass",[(-.395,0,.586),(-.487,0,.575)],.034,.001,11)
    for f in SIDES:
        oval(s,"black",(-.373,.053*f,.591),(.009,.007,.011),10,7)
        for i in range(8):
            u=.064*i
            taper(s,"gold" if i%2 else "electrum",[(-.125,.11*f,.261+i*.016),(.154,.13*f,.265+.037*i),
                  (.294+.08*cos(.5*i),.124*f,.293+.041*i),(.616-u,.074*f,.322+.0821*i)],.051,.009,10)
        for i in range(5):
            tube(s,"gold",[(.102,.062*f,.279),(.399,.084*f,.244+.016*i),(.484,.079*f,.228+.022*i),(.581,.051*f,.172+.028*i)],.019,8)
    finish(s,"coq",root,(0,0,SUMMIT),.116)

# Assembly: bestiaire
def bestiaire(root):
    # Eight owls under the pinnacles and eight winged guardians.
    s=skin()
    for i in range(2):
        x,y,z=(1.454,-3.433,58.984) if i else (1.416,-3.45,55.001)
        y-=.22
        if i:
            oval(s,"spire",(x,y,z+.268),(.159,.188,.306),14,9)
            oval(s,"spire2",(x,y-.034,z+.546),(.193,.164,.157),14,8)
            for f in SIDES:
                taper(s,"gunmetal",[(x+.073*f,y,z+.583),(x+.159*f,y+.035,z+.786)],.078,.018,7)
                rose(s,"spire",x+.079*f,y-.191,z+.554,.044,.017,.049,16)
                bull(s,"iron",x+.079*f,y-.189,z+.551,.036,.069,11)
                taper(s,"spire",[(x+.071*f,y-.031,z+.382),(x+.134*f,y+.104,z+.031)],.099,.018,11)
                for j in range(4):
                    rod(s,"gunmetal",(x+.137*f,y+.121-.041*j,z+.299),(x+.144*f,y+.178-.04*j,z+.103),.021,6)
            taper(s,"gunmetal",[(x,y-.167,z+.544),(x,y-.25,z+.448)],.045,.004,8)
        else:
            beam(s,"spire",(x,y+.124,z),(x,y-.696,z+.084),.217,.187)
            tube(s,"spire2",[(x,y+.123,z-.214),(x,y-.511,z+.123),(x,y-.613,z+.346)],[.157,.131,.114],10)
            oval(s,"gunmetal",(x,y-.66,z+.344),(.143,.146,.14),12,7)
            taper(s,"spire",[(x,y-.726,z+.349),(x,y-.899,z+.311),(x,y-.861,z+.223)],.084,.023,8)
            for f in SIDES:
                oval(s,"gold",(x+.062*f,y-.786,z+.382),(.014,.016,.014),7,5)
                taper(s,"spire",[(x+.065*f,y-.641,z+.429),(x+.096*f,y-.524,z+.607)],.046,.004,8)
                for j in range(5):
                    taper(s,"spire",[(x+.054*f,y-.386,z+.084),(x+.177*f,y-.201,z+.266),
                          (x+.33*f,y+.073,z+.312+.063*j)],.076,.011,8)
                rod(s,"spire",(x+.105*f,y-.332,z+.011),(x+.119*f,y-.583,z-.053),.051)
        box(s,"gunmetal",(x,y+.117,z-.039),(.388,.645,.128),bevel=.025)
    model=finish(fleche_skin(s),"fleche-grotesques",root,origin,-pi/8)
    for i in range(1,8):repeat(model,root,origin,(i-.5)*pi/4)

# Assembly: apotres
def apotres(root):
    # Four stepped diagonal stair-like plinths, three apostles on each,
    # a different winged symbol at each low end. Thomas looks inward.
    stands=((10.61,37.692),(8.546,39.843),(6.54,42.027),(4.563,44.218))
    s=skin()
    for j,(r,z) in enumerate(stands):
        for h,w,b in ((.231,.95,.26),(.095,1.04,.114),(.038,.927,.076)):
            box(s,"spire2",(0,-r,z-h),(w,1.221,b),bevel=.019)
        shaft(s,"spire",0,-r,z-.028,z+1.124,.205,12)
        for h,rim in ((.108,.254),(.769,.243),(.843,.279),(.929,.322)):
            drum(s,"spire2",rim,z+h-.058,z+h+.061,12,(0,-r,0))
        drum(s,"spire",.403,z+.987,z+1.137,12,(0,-r,0))
        box(s,"spire",(0,-r+.125,z-1.57),(.371,.371,2.821))
        if j<3:
            r0,z0=stands[j+1]
            for f in SIDES:
                beam(s,"spire",(.23*f,-r-.207,z-.229),(.23*f,-r0+.159,z-.204),.157,.226)
                beam(s,"spire2",(.221*f,-r-.477,z-.29),(.221*f,-r0,z-2.362),.181,.198)
                beam(s,"spire2",(.183*f,-r+.166,z-.191),(.183*f,-r0-.103,z0-.223),.152,.122)
        for q in SIDES:
            box(s,"gunmetal",(q*.159,-r+.077,z-.433),(.097,.451,.121))
    model=finish(s,"statue-shelves",root,origin,pi/4)
    for i in range(4):
        a=pi/4+i*pi/2
        if i:repeat(model,root,origin,a)
        s=skin()
        for j,(r,z) in enumerate(stands[1:]):
            lo=len(s["v"])
            pose=3*i+j+1
            effigy(s,"apostle",0,0,0,3.442,pose)
            if i==1 and j==2:
                beam(s,"patina",(-.341,-.401,1.782),(.376,-.414,2.118),.049)
                beam(s,"patina",(.376,-.414,2.118),(.238,-.42,2.451),.047)
                angle=pi
            else:
                angle=(-.161+.275*sin(i*2.4+j))*(1 if i%2 else -1)
                if pose%3==0:
                    rod(s,"patina",(.334,-.296,.289),(.368,-.507,3.113),.031,9)
                    rod(s,"patina",(.161,-.484,2.887),(.571,-.484,2.887),.027,9)
            relocate(s,lo,0,-r,angle)
            for k in range(lo,len(s["v"])):
                x,y,v=s["v"][k]
                s["v"][k]=(x,y,z+1.119+v)
        finish(s,"disciples",root,origin,a)
        s=skin()
        if i==0:
            effigy(s,"apostle",0,0,0,1.751,4)
        elif i==1:
            oval(s,"apostle",(0,0,.384),(.216,.278,.381),16,9)
            taper(s,"patina",[(0,.112,.277),(0,.521,.128)],.214,.087,11)
            tube(s,"apostle",[(0,-.043,.59),(0,-.136,.821),(0,-.242,.876)],[.179,.135,.143],12)
            taper(s,"brass",[(0,-.311,.889),(0,-.552,.86),(0,-.529,.767)],.074,.011,8)
        else:
            oval(s,"apostle",(0,.037,.482),(.323,.539,.337),16,9)
            oval(s,"patina",(0,-.328,.692),(.256,.222,.263),14,9)
            oval(s,"apostle",(0,-.503,.633),(.223,.193,.137),14,7)
            for f in SIDES:
                for g in SIDES:
                    taper(s,"apostle",[(f*.171,g*.268,.332),(f*.185,g*.362,.001)],.096,.067,8)
                if i==2:tube(s,"apostle",[(f*.178,-.312,.732),(f*.392,-.266,.943),(f*.439,-.322,1.165)],[.094,.07,.011],9)
                else:
                    for j in range(6):
                        tube(s,"patina",[(f*.131,-.39,.951-.082*j),(f*.277,-.227,.971-.081*j),
                             (f*.247,-.109,.911-.078*j)],.072,7)
        for f in SIDES:
            for j in range(8):
                u=.563+j*.106
                v=1.323+.112*j if i==1 else 1.114+.077*j
                taper(s,"patina" if j%3==0 else "apostle",[(f*.148,.052,.552),(f*.441,.139,.574+j*.056),
                      (f*u*.7,.127,v*.741),(f*u,.256,v)],.134,.013,10)
            if i==1:
                rod(s,"apostle",(f*.083,-.09,.293),(f*.11,-.132,.013),.061)
        r,z=stands[0]
        finish(s,"tetramorph",root,radial(a,r,z+1.139),a)

# Assembly: sacristie
def sacristie(root):
    # The four annex ranges are laid out independently around the small
    # courtyard. Heights except the great sacristy's vault are estimates.
    def annexe(pitch,high):
        s=skin()
        a=(pitch-1.57)/2
        sill,impost,eave=(4.832,6.641,13.557) if high else (2.365,4.062,8.269)
        r=a-.153
        w=a*.288
        h=1.121*a
        rect(s,"gris",-pitch/2,-.458,-.01,pitch/2,.531,sill)
        for q in SIDES:
            rect(s,"creil",q*(pitch/2+a)*.5-.527,-.39,sill,q*(pitch/2+a)*.5+.5,.476,eave)
            shaft(s,"liais",q*(a+.106),-.491,sill-.073,impost,.109)
        rect(s,"night",-a,-.227,sill,a,.261,impost)
        lunette(s,"night",0,-.058,impost,a,h,.341)
        lunette(s,"creil",0,.029,impost,a,h,.821,eave,18)
        for j in (-1,0,1):
            u=j*r*.685
            y=-.336
            rect(s,"wine",u-w,y-.009,sill,u+w,y+.098,impost)
            lunette(s,"wine",u,y,impost,w,w*1.093,.091)
            for t in range(6):
                box(s,"iron",(u,y-.068,sill+(t+.5)*(impost-sill)/6),(w*2,.061,.028))
            box(s,"iron",(u,y-.089,(sill+impost)/2),(.022,.042,impost-sill))
            for f in SIDES:
                shaft(s,"tuff",u+f*(w+.037),y-.119,sill,impost,.058)
                tube(s,"gunmetal",[(u+w*.807*f*cos(t),y-.081,sill+.238+v*(impost-sill-.438)+
                        .211*sin(t)) for v in (0,.336,.667,1) for t in (0,1.01,2.12,pi)],.009,5)
            ogee(s,"liais",u,y-.086,impost,w,w*1.273,.095,.157)
            foil(s,"tuff",u,y-.141,impost-.041,w-.033,.041,3)
        v=impost+.541*r
        bull(s,"wine",0,-.299,v,.502*r,.072,28)
        rose(s,"liais",0,-.412,v,.486*r,.088,.177,32)
        foil(s,"liais",0,-.493,v,.473*r,.054,6)
        for g in SIDES:
            rose(s,"tuff",g*.672*r,-.448,impost+.449*r,.187*r,.092,.185,21)
        for i in range(3):
            ogee(s,"tuff" if i==1 else "creil",0,-.401-i*.077,impost,a+.116*i,h+i*.15,.114,.253,18)
        for z,w,b in ((.387,.791,1.17),(1.88,.212,1.126),(sill-.141,.208,1.27),(eave-.489,.152,1.076),(eave-.173,.205,1.302)):
            box(s,"gris" if z<.4 else "liais",(0,-.061,z),(pitch,b,w),bevel=.031)
        if high:
            for f in SIDES:
                u=f*.369
                rect(s,"gunmetal",u-.251,-.489,.824,u+.232,-.457,1.823)
                for j in range(4):
                    box(s,"soot",(u+(j-1.5)*.123,-.512,1.317),(.041,.042,1.031))
                rect(s,"lapis",u-.412,-.476,9.822,u+.426,-.435,11.948)
                for j in range(4):
                    box(s,"iron",(u,-.484,10.057+j*.458),(.843,.047,.045))
                for g in SIDES:
                    beam(s,"iron",(u-g*.34,-.532,9.923),(u+.34*g,-.532,10.866),.04)
                    beam(s,"iron",(u-g*.34,-.532,10.866),(u+.34*g,-.532,11.748),.04)
                    shaft(s,"wine",u+.343*g,-.507,9.793,11.745,.037,8)
                box(s,"wine",(u,-.51,9.941),(.719,.058,.13))
                box(s,"tuff",(u,-.554,11.825),(.887,.308,.179),bevel=.015)
                for j in range(8):
                    box(s,"tuff",(u-.374+j*.106,-.645,11.979),(.091,.188,.133),tilt=.39,bevel=.015)
                ogee(s,"liais",u,-.435,11.541,.378,.224,.082,.202)
                for g in SIDES:shaft(s,"liais",u+.416*g,-.53,9.816,11.648,.065)
            rect(s,"liais",-pitch/2,-.639,9.732,pitch/2,.026,9.884,.027)
            for z0,d in ((2.039,1.827),(2.123,1.785),(2.181,1.714)):
                box(s,"liais",(0,-.592,z0),(d,.237,.087),bevel=.016)
            box(s,"creil",(0,-.565,1.897),(1.677,.236,.301))
            for f in SIDES:
                shaft(s,"tuff",f*1.714,-.542,4.777,6.569,.091)
                for j in range(8):
                    box(s,"liais",(f*1.652,-.668,4.839+.208*j),(.107,.152,.156),tilt=.279,bevel=.018)
                for u in (.487,1.418):
                    shaft(s,"creil",f*u,-.594,4.826,6.596,.048)
                box(s,"liais",(f*.798,-.562,1.381),(.11,.253,1.239),bevel=.011)
            for i in range(21):
                u=(i-10)*.235
                box(s,"creil" if i%3 else "tuff",(u,-.639,eave-.322),(.192,.201,.159),tilt=.297,bevel=.016)
            for z0,w0 in ((13.012,.121),(13.194,.065),(13.626,.106),(13.687,.052)):
                box(s,"liais",(0,-.429,z0),(pitch,.652,w0))
        else:
            peak(s,"tuff",0,-.561,impost+2.203,a-.218,eave-impost-1.421,.212)
            peak(s,"gris",0,-.732,impost+2.219,a-.423,eave-impost-1.477,.114)
            ogee(s,"chalk",0,-.812,impost,a+.213,h+.197,.146,.228,18)
            cusp(s,"tuff",0,-.836,impost+.628,a+.36,eave-impost+.252)
            rose(s,"chalk",0,-.861,impost+2.944,.253,.121,.155,24)
            blossom(s,"tuff",0,-.942,impost+2.944,.266)
        for j in range(11):
            x=(j-5)*pitch/11
            box(s,"tarnish",(x,-.562,eave-.342),(.296,.251,.247),bevel=.035)
            if j%2==1:
                ogee(s,"tuff",x,-.438,eave+.285,pitch/11-.082,.236,.097,.199,7)
                shaft(s,"chalk",x-pitch/11,-.451,eave-.021,eave+.301,.069)
        box(s,"liais",(0,-.444,eave+.602),(pitch,.246,.122),bevel=.022)
        x=-pitch/2
        for z,w,b,t in ((1.041,1.044,1.412,2.16),((2.1+eave)*.5,.79,1.19,eave-2.051),
                      (sill-.122,.978,1.56,.271),(impost+1.918,.997,1.437,.361),(eave-.421,.854,1.25,.4)):
            box(s,"gris" if z<2 else "creil",(x,-.333,z),(w,b,t),bevel=.027)
        gargoyle(s,"tarnish",x,-.681,eave-.249,.799)
        if high:
            peak(s,"liais",x,-.956,11.46,.542,.753,.203)
            blossom(s,"creil",x,-1.073,11.773,.206)
            fleuron(s,"liais",x,-.324,eave-.136,.413,1.556)
        else:
            shaft(s,"liais",x,-.714,2.117,6.479,.146)
            fleuron(s,"tuff",x,-.375,eave-.197,.419,1.946,6)
        return s
    models={}
    for x0,y0,x1,y1,h,n in ((28.013,6.441,43.322,13.693,False,3),
                (37.16,16.545,43.963,21.537,True,1),(34.318,30.054,43.963,36.598,True,2)):
        s=skin()
        w,d=x1-x0,y1-y0
        cx=(x1+x0)*.5
        cy=(y1+y0)*.5
        eave=13.548 if h else 8.261
        rect(s,"lutece",x0+.11,y0+.083,0,x1-.131,y1-.11,eave-.171)
        for i,(x,y,count,l) in enumerate(((cx,y0,n,w),(x1,cy,1,d),(cx,y1,n,w),(x0,cy,1,d))):
            if h and y0<22 and i in (2,3):continue
            if h and y0>29 and i==0:continue
            a=i*pi/2
            for j in range(count):
                u=l*((j+.5)/count-.5)
                at=(x+u*cos(a),y+u*sin(a),0)
                sc=(l/(count*5.11),1,1)
                if h in models:repeat(models[h],root,at,a,sc)
                else:
                    models[h]=finish(annexe(5.11,h),"sacristy-high" if h else "sacristy-west",root,at,a)
                    models[h].scale=sc
        rect(s,"lead3",x0-.06,y0-.052,eave-.219,x1+.093,y1+.056,eave-.045)
        for j in range(11):
            v=y0+d*(.029+.092*j)
            rod(s,"zinc",(x0,v,eave-.039),(x1,v,eave-.039),.039)
        finish(s,"annex-decks",root)
    s=skin()
    for x,y,h in ((43.137,6.482,8.039),(28.144,6.52,8.066),(43.194,13.483,8.046),(43.674,36.418,13.362)):
        shaft(s,"liais",x,y,1.072,h+.974,.642,8)
        drum(s,"creil",.721,h+.736,h+1.203,8,(x,y,0))
        fleuron(s,"tuff",x,y,h+1.104,.668,3.726,7)
        for j in range(4):
            a=j*pi/2
            u=x+.596*sin(a)
            v=y-.596*cos(a)
            fleuron(s,"liais",u,v,h+.686,.169,1.923,5)
    x,y=42.843,15.414
    turn(s,"lutece",[(1.284,.009),(1.122,.992),(1.044,10.528),(.989,12.561),(1.108,12.727)],10,(x,y,0),smooth=False)
    turn(s,"lead",[(1.156,12.719),(.126,15.844)],10,(x,y,0),smooth=False)
    for j in range(7):
        a=.59*j+.209
        l=len(s["v"])
        lancets(s,0,-1.061,1.689+j*1.328,.128,.671,.208,True)
        relocate(s,l,x,y,a)
    fleuron(s,"zinc",x,y,15.717,.169,.841,4)
    finish(s,"annex-turret",root)

# Assembly: tresor
def tresor(root):
    # The three tall windows belong only to the south bay. No inventory
    # of reliquaries or recreation of works of art inside the treasury.
    s=skin()
    width=7.075
    for f in SIDES:
        rect(s,"creil",f*3.056-.699,-.528,0,f*3.056+.699,.512,14.246)
        shaft(s,"liais",f*2.357,-.567,4.532,8.536,.104)
        shaft(s,"liais",f*2.38,.59,4.559,8.524,.101)
    rect(s,"gris",-3.799,-.518,0,3.798,.519,4.683)
    for z,b,h in ((.244,1.361,.538),(1.866,1.194,.162),(4.33,1.151,.337),(4.602,1.271,.19),
                 (13.642,1.281,.215),(14.04,1.173,.258),(14.341,1.282,.159)):
        box(s,"liais",(0,0,z),(width,b,h),bevel=.027)
    o=len(s["v"])
    for j in (-1,0,1):
        x=1.487*j
        rect(s,"night",x-.754,-.103,4.661,x+.751,.096,8.337)
        lunette(s,"night",x,-.049,8.331,.774,.94,.119)
        for f in SIDES:
            shaft(s,"tuff",x+.732*f,-.301,4.568,8.441,.072)
            shaft(s,"liais",x+.737*f,.127,4.568,8.349,.099)
        for k in range(11):
            z=4.795+k*.326
            for i in range(7):
                u=x+(i-3)*.195
                box(s,"wine" if (i+k)%5 else "apostle",(u,-.173,z),(.183,.049,.316))
                box(s,"berry" if (i+k)%5 else "azure",(u,.133,z),(.184,.04,.316))
                if i%2==1 and k%2==0:
                    bull(s,"or",u,.159,z,.043,.044,8)
        ogee(s,"tuff",x,-.241,8.272,.689,.854,.093,.319)
        foil(s,"tuff",x,-.288,8.534,.533,.046,3)
    rect(s,"lapis",-2.262,.027,4.652,2.262,.062,8.314)
    lunette(s,"lapis",0,.043,8.297,2.264,3.797,.035)
    for x in SIDES:
        rose(s,"chalk",1.431*x,-.199,9.336,.429,.089,.296,30)
        bull(s,"lapis",1.431*x,-.027,9.336,.432,.099,30)
        bull(s,"berry",1.431*x,.154,9.336,.432,.059,30)
    v=10.151
    for k,b in enumerate((-.25,.241)):
        rose(s,"liais",0,b,v,1.21,.135,.243,51)
        foil(s,"tuff",0,b,v,1.189,.096,6,17)
        ogee(s,"liais",0,.563 if k else -.553,8.202,2.253,3.779,.176,.218,23)
    bull(s,"wine",0,0,v,1.221,.088)
    bull(s,"azure",0,.069,v,1.221,.034)
    rose(s,"or",0,.143,v,1.029,.06,.138,36)
    for j in range(6):
        a=j*tau/6
        bull(s,"berry",.785*sin(a),.102,v+.785*cos(a),.261,.041,21)
    lunette(s,"creil",0,0,8.203,2.261,3.784,1.056,14.316,21)
    ogee(s,"chalk",0,-.712,8.244,2.482,4.066,.105,.208,21)
    # The main glazing is narrower than the stone surround.
    for i in range(o,len(s["v"])):
        x,y,z=s["v"][i]
        s["v"][i]=(x*.863,y,z+max(0,min(.748,(z-4.531)*.207,(14.301-z)*.491)))
    for f in SIDES:
        rect(s,"liais",f*2.149-.236,-.413,4.54,f*2.149+.236,.421,14.316)
        shaft(s,"tuff",f*2.143,-.502,4.526,9.167,.109)
        beam(s,"tuff",(f*2.89,-.636,10.048),(0,-.636,15.743),.234,.333)
        beam(s,"chalk",(f*2.651,-.7,10.056),(0,-.7,15.269),.187,.167)
        shaft(s,"liais",2.688*f,-.714,4.637,10.057,.149)
        fleuron(s,"liais",2.72*f,-.719,9.903,.257,2.863,5)
        for b in SIDES:
            x=1.117*f+.326*b
            box(s,"iron",(x,-.549,1.032),(.531,.149,.931))
            for k in (-1,0,1):
                box(s,"apostle",(x+.149*k,-.662,1.032),(.033,.132,.907))
    peak(s,"liais",0,-.518,12.282,1.682,3.439,.355)
    cusp(s,"tuff",0,-.858,9.812,2.95,6.103,14)
    bull(s,"ombre",0,-.717,13.345,.518,.089)
    rose(s,"chalk",0,-.845,13.345,.408,.167,.273)
    foil(s,"liais",0,-.81,13.345,.402,.073,6)
    for j in range(15):
        x=(j-7)*.452
        box(s,"tarnish",(x,-.613,13.867),(.342,.243,.262),bevel=.033)
    # Niche to the left of the lancets, seen from the garden.
    for f in SIDES:
        u=f*2.913
        rect(s,"ombre",u-.295,-.582,5.241,u+.301,-.521,10.244)
        drum(s,"tuff",.402,5.189,5.434,8,(u,-.807,0))
        drum(s,"liais",.471,5.362,5.546,8,(u,-.849,0))
        effigy(s,"lambourde",u,-.807,5.511,2.981,4 if f<0 else 7)
        for q in SIDES:
            shaft(s,"liais",u+q*.411,-.931,5.202,9.281,.067)
            shaft(s,"liais",u+q*.214,-1.029,4.549,5.212,.053)
            ogee(s,"liais",u+q*.214,-1.018,5.038,.148,.218,.057,.107,7)
            beam(s,"liais",(u+q*.551,-.967,9.077),(u,-.967,11.719),.139,.155)
        blossom(s,"liais",u,-.974,10.122,.217)
        ogee(s,"creil",u,-1.066,8.746,.374,.641,.125,.246,13)
        rose(s,"chalk",u,-1.062,9.995,.264,.096,.182,23)
        fleuron(s,"liais",u,-.83,11.414,.149,1.019,6)
    bay=finish(s,"treasury-light",root,(47.473,21.531,0))
    repeat(bay,root,(47.473,30.057,0),pi)
    repeat(bay,root,(51.012,25.794,0),pi/2,(8.526/width,1,1))
    s=skin()
    # A pair of complete quadripartite vaults with a 12 m high crown
    # above the hall's own floor, 1.90 m above the local church datum.
    rect(s,"gris",37.148,21.531,-.039,51.037,30.057,1.886)
    rect(s,"marbre",37.116,21.689,1.883,50.751,29.953,1.9)
    for f in SIDES:
        y=25.794+f*4.237
        rect(s,"liais",36.941,y-.421,.013,43.99,y+.416,14.231)
        for x in (37.683,43.97,50.42):
            shaft(s,"creil",x,25.794+f*3.714,1.893,8.584,.293)
            cap(s,"tuff",x,25.794+f*3.699,8.014,.509,.658,14)
    rect(s,"creil",36.811,21.419,6.32,37.611,30.132,14.29)
    for f in SIDES:
        y=25.794+2.796*f
        rect(s,"creil",36.811,y-1.492,.01,37.611,y+1.492,6.616)
    for cx in (40.791,47.201):
        corners=((-3.211,-3.692),(3.211,-3.692),(3.211,3.692),(-3.211,3.692))
        for i,(u,v) in enumerate(corners):
            x,y=corners[(i+1)%4]
            rows=[]
            for t in circle(0,pi/2,14)[:-1]:
                row=[]
                for b in circle(0,pi,24):
                    f=.5-.5*cos(b)
                    row.append((cx+cos(t)*(u*(1-f)+x*f),25.794+cos(t)*(v*(1-f)+y*f),
                            13.9-(1-sin(t))*5.462*(1-.809*sin(b))))
                rows.append(row[::-1])
            rows.append([(cx,25.794,13.9)])
            loft(s,"liais",rows,closed=False)
            tube(s,"tuff",[row[-1] for row in rows],.135,9)
            tube(s,"creil",rows[0],.098,7)
        drum(s,"brass",.243,13.624,13.881,16,(cx,25.794,0))
    finish(s,"treasury-hall",root)
    s=skin()
    for p in ((43.998,21.494),(43.998,30.06),(51.078,21.494),(51.078,30.062)):
        x,y=p
        a=atan2(x-47.48,25.795-y)
        k=len(s["v"])
        for h,w,d,z in ((.899,1.726,1.914,1.929),(3.188,1.429,1.627,2.721),(4.47,1.648,1.797,.286),
                        (7.824,1.309,1.469,6.717),(11.223,1.439,1.662,.28),(12.326,1.177,1.402,2.32),(13.627,1.431,1.684,.369)):
            box(s,"creil",(0,-.092,h),(w,d,z),bevel=.057)
        rect(s,"tarnish",-.419,-.948,5.759,.427,-.812,9.411)
        effigy(s,"chalk",0,-1.216,6.226,2.618,int(x+y))
        for f in SIDES:
            shaft(s,"tuff",f*.457,-1.171,6.009,9.086,.092)
            fleuron(s,"liais",f*.457,-1.171,8.962,.181,1.548,5)
        ogee(s,"tuff",0,-1.189,8.916,.413,.719,.141,.235)
        peak(s,"tuff",0,-1.01,9.466,.501,1.432,.651)
        drum(s,"liais",.633,5.984,6.244,10,(0,-1.062,0))
        fleuron(s,"tuff",0,0,13.596,.623,4.261,8,5)
        gargoyle(s,"ombre",0,-.719,13.455,.89)
        relocate(s,k,x,y,a)
    rect(s,"lead3",37.051,21.439,14.11,51.168,30.144,14.428)
    for f in SIDES:
        def a(t,b):return (44.07+t*(7.142-4.44*b),25.793+f*4.418*(1-b),14.36+5.588*b)
        def c(t,b):return (44.07+f*(7.142-4.44*b),25.793+t*4.418*(1-b),14.36+5.588*b)
        def face(u,v,end):
            return c(u,v) if end else a(u,v)
        for end in (True,False):
            n=17 if end else 25
            for i in range(n):
                t=2*i/n-1
                rod(s,"solder",face(t,0,end),face(t,1,end),.049,7)
                loft(s,"lead2" if i%3==1 else "lead",[[face(u,v,end)
                    for u in (t,t+2/n)][::f if end else -f] for v in (0,1)],closed=False,smooth=False)
            for i in range(6):
                rod(s,"lead3",face(-1,i/6,end),face(1,i/6,end),.031,6)
        for t in SIDES:rod(s,"lead3",a(t,0),a(t,1),.086,10)
    rod(s,"zinc",(41.313,25.793,19.949),(46.842,25.793,19.949),.103,10)
    for j in range(11):
        x=41.434+.524*j
        fleuron(s,"gunmetal",x,25.793,19.913,.099,.921,4)
        if j<10:rose(s,"spire",x+.261,25.793,20.164,.201,.047,.088,14)
    finish(s,"treasury-roof",root)

# Assembly: cloitre
def cloitre(root):
    corners=[(25.538,16.546),(34.34,16.546),(34.34,23.66),(25.538,23.66)]
    s=skin()
    rect(s,"gris",23.114,13.678,-.048,37.516,27.674,.636)
    rect(s,"marne",25.152,16.322,.623,34.502,24.042,.701)
    x,y=29.896,20.076
    for r,h in ((2.114,.737),(1.486,.829),(1.053,.972),(.823,1.387)):
        box(s,"creil",(x,y,h-.133),(2*r,2*r,.269),bevel=.043)
    drum(s,"gris",.77,1.315,1.537,16,(x,y,0),.037)
    drum(s,"lapis",.616,1.501,1.55,32,(x,y,0))
    ring(s,"liais",.701,1.554,.105,24,9,(x,y,0))
    for f in SIDES:
        box(s,"gunmetal",(x+.639*f,y,2.448),(.043,.068,1.816))
    ogee(s,"gunmetal",x,y,3.302,.612,.673,.056,.082)
    shaft(s,"iron",x,y,3.747,4.179,.036)
    finish(s,"cloister-well",root)
    p=None
    for j,(u,v) in enumerate(corners):
        x,y=corners[(j+1)%4]
        a=atan2(y-v,x-u)
        d=hypot(x-u,y-v)
        n=3 if j%2 else 4
        w=d/n
        b=(2.861,2.939,4.119,2.644)[j]
        s=skin()
        rect(s,"liais",-2.354,-b,.556,d+2.651,.099,.844)
        rect(s,"gris",-2.51,-b,6.74,d+2.673,.146,7.102)
        rect(s,"lead3",-2.447,-b,7.095+j*.003,d+2.411,.026,7.217+j*.004)
        for k in range(18):
            f=(d+4.62)*(k+.67)/18-2.269
            beam(s,"lead2",(f,-b,7.227),(f,0,7.227),.056)
        for i in range(n):
            x=(i+.5)*w
            r=w/2-.226
            shaft(s,"liais",x-w/2,0,.695,4.391,.207,12)
            lunette(s,"creil",x,0,4.417,r,1.537,.477,6.876)
            for f in SIDES:
                ogee(s,"tuff",x,.226*f,4.404,r,1.623,.157,.183)
                lamprey(s,"liais",x+.964*f,-.091,.726,3.586,.099)
                box(s,"liais",(x+w*.5*f,0,5.537),(.411,.48,2.607))
                ogee(s,"chalk",x+.419*f,.249,4.28,.324,.614,.108,.191)
                box(s,"creil",(x+w*.5*f,.096,6.713),(.619,.68,.49),bevel=.048)
                tube(s,"lutece",[(x+f*.997*cos(t),-.106-b*.8*(1-cos(t)),4.272+sin(t)*2.118)
                        for t in circle(0,pi,16)],.126,8)
            shaft(s,"liais",x,.111,.813,4.391,.083)
            rose(s,"liais",x,.15,5.219,.377,.119,.256)
            foil(s,"tuff",x,.18,5.219,.366,.044,4)
            for k in range(4):
                t=(i+k/4)*w
                shaft(s,"liais",t,0,7.169,7.671,.069)
                ogee(s,"chalk",t+w/8,0,7.498,w/8-.072,.284,.09,.186,8)
        box(s,"tuff",(d/2,0,7.867),(d,.229,.148),bevel=.021)
        box(s,"creil",(d/2,0,7.179),(d,.607,.287),bevel=.016)
        if j==2 or j==0:
            for l in range(n+2):
                x=l*w+.146
                if l<2 and j==2:continue
                if l>4 and not j:continue
                rect(s,"creil",x-w-.019,-b,.744,x,-b+.368,6.883)
                lancets(s,x-w/2,-b-.086,1.844,.598,2.489,1.309,True)
            rect(s,"liais",-2.267,-b-.021,.373,d+2.23,-b+.181,1.825)
        finish(s,"cloister",root,(u,v,0),a)
    for x,y,h,v in ((24.06,14.104,5.78,7.366),(27.151,13.771,4.174,7.179),
                    (25.378,27.338,4.469,7.282),(31.195,27.463,6.917,10.877)):
        s=skin()
        a=pi if y>20 else 0
        rect(s,"liais",-h/2,-.226,.021,h/2,.296,v)
        for f in SIDES:
            lancets(s,f*h*.211,-.353,2.309,h*.133,v*.433,h*.167,True)
            shaft(s,"creil",f*h*.462,-.259,.121,v+.159,.231)
        rect(s,"lead3",-h/2,-.454,v-.13,h/2,1.063,v+.153)
        if v>9:
            rect(s,"liais",-h/2,-3.192,.051,h/2,.056,v-.198)
            rect(s,"lead",-h/2,-3.197,v-.263,h/2,-.18,v+.035)
        finish(s,"passage",root,(x,y,0),a)
    s=skin()
    rect(s,"creil",34.261,26.845,.051,37.213,30.223,7.039)
    rect(s,"lead",34.253,26.792,6.993,37.246,30.326,7.189)
    for j in range(6):
        box(s,"marne",(36.911-.458*j,25.793,1.804-.186*j),(.457,2.61,.192))
    for j in range(3):
        rect(s,"marne",23.122,13.519,.73+j*.116,24.209-j*.272,16.301,.874+j*.116)
    finish(s,"cloister-steps",root)

# Assembly: dallage
def dallage(root):
    def diamond(s,k,x,y,h,d,z):
        # One black diamond over the neighbouring white flags.
        prism(s,k,[(x-d,y),(x,y-d),(x+d,y),(x,y+d)],z-h,z)
    section=skin()
    for j in range(7):
        for i in range(15):
            x=(i-7)*.876
            y=(j+.5)*.876
            diamond(section,"portor",x,y,.012,.434,.003)
            diamond(section,"marbre",x+.438,y+.438,.012,.435,.003)
    for x in SIDES:
        box(section,"black",(x*6.599,3.483,-.007),(.122,6.131,.023))
        for g in range(8):
            u=(g+.5)*.764
            box(section,"granito",(x*6.924,u,-.008),(.459,.758,.019))
    for i in range(10):
        at=(0,-62.58+i*6.132,0)
        if not i:p=finish(section,"lozenges",root,at)
        else:repeat(p,root,at)
    s=skin()
    rect(s,"granito",-7.21,-62.613,-.025,7.21,APSE,-.005)
    for f in SIDES:
        rect(s,"flags",f*14.89-7.684,-61.904,-.024,f*14.89+7.684,APSE,-.003)
        for x in (7.55,8.424,11.39,13.739,16.74,18.799,21.563):
            box(s,"portor",(x*f,-14.327,-.0001),(.109,96.262,.009))
        for j in range(82):
            v=(j+.38)*1.16-61.591
            box(s,"granito",(14.656*f,v,-.003),(14.901,.045,.011))
            for x in (9.77,15.111):
                diamond(s,"black",x*f,v+.458,.012,.153,.005)
    for i in range(16):
        a=pi/2+i*pi/15
        u,v,z=radial(a,22.51,.002)
        beam(s,"granito",(0,APSE,.002),(u,APSE+v,z),.041,.009)
    for r in (7.743,10.353,11.384,13.739,16.743,18.801,21.527):
        lo=len(s["v"])
        annulus(s,"portor",r-.056,r+.056,-.021,.003,75,(pi/2,pi*1.5))
        relocate(s,lo,0,APSE)
    rect(s,"marbre",-6.372,-1.354,-.012,6.394,7.842,.005)
    for f in SIDES:
        for j in range(8,15):
            for g in range(6):
                diamond(s,"portor",(j+.5)*.819*f,(g+.5)*.817-6.849,.01,.404,.008)
    finish(s,"aisle-paving",root)
    s=skin()
    # Liturgical platform. Three stepped levels with separate central
    # and lateral landings. The division of the 127 stones is indicative.
    def pavement(x0,x1,y0,y1,z):
        rect(s,"creme",x0,y0,z-.069,x1,y1,z-.006,.006)
        n=max(1,int((x1-x0)/.814))
        d=(x1-x0)/n
        m=max(1,int((y1-y0)/.799))
        for j in range(m):
            for k in range(n):
                x=x0+(k+.5)*d
                y=y0+(j+.5)*(y1-y0)/m
                r=min(d,(y1-y0)/m)/2-.002
                diamond(s,"portor",x,y,.009,r,z)
    y=-1.395
    rect(s,"marbre",-12.499,y,.01,12.499,y+6.986,.222)
    rect(s,"marbre",-6.063,y+1.51,.206,6.063,y+8,.473)
    rect(s,"marbre",-2.032,y+4.175,.47,2.032,y+8,.71)
    pavement(-12.452,12.452,y+.706,y+1.557,.281)
    for f in SIDES:
        pavement(9.101*f-3.331,9.101*f+3.331,y+1.541,y+6.961,.279)
        pavement(3.869*f-1.573,3.869*f+1.573,y+2.312,y+7.966,.532)
    pavement(-5.426,5.426,y+2.316,y+4.253,.533)
    pavement(-1.972,1.972,y+4.846,y+7.966,.771)
    for j,(r,t,z,n) in enumerate(((12.5,y,.01,25),(6.067,y+1.549,.269,13),(2.273,y+4.217,.515,6))):
        for k in range(n):
            box(s,"creme",(-r+(k+.5)*2*r/n,t+.169,z+.066),(2*r/n-.002,.338,.138),bevel=.006)
            box(s,"marbre",(-r+(k+.5)*2*r/n,t+.519,z+.193),(2*r/n-.002,.377,.137),bevel=.007)
        if j>0:
            l=y+(6.993 if j==1 else 8)-t-.697
            for f in SIDES:
                u=(6 if j==1 else 4)
                for layer in (0,1):
                    count=u-(1 if f==1 and j==2 and layer else 0)
                    for i in range(count):
                        box(s,"marbre" if layer else "creme",
                               (f*(r-.162-.31*layer),t+.699+l*(i+.5)/count,z+.066+.127*layer),
                               (.349,l/count-.003,.138),bevel=.006)
    finish(s,"plateau",root)
    s=skin()
    rect(s,"gris",-6.611,6.596,.009,6.611,34.229,.694)
    lo=len(s["v"])
    annulus(s,"gris",.031,6.511,.009,.694,45,(pi/2,1.5*pi))
    relocate(s,lo,0,APSE)
    for j in range(34):
        for i in range(14):
            x=(i-6.5)*.815
            k=7.056+j*.816
            diamond(s,"portor",x,k,.022,.403,.714)
            diamond(s,"marbre",x+.409,k+.41,.022,.405,.714)
    for f in SIDES:
        for x in (2.061,3.476):
            box(s,"rouge",(f*x,20.426,.714),(.107,26.661,.012))
    rect(s,"marbre",-6.012,6.555,.483,6.016,7.061,.687)
    finish(s,"sanctuary",root)

# Assembly: bardet
def bardet(root):
    # Patinated bronze table. The 1.85 metre span, metre height and
    # 1.15 metre depth are the design envelope. The curve is an estimate.
    s=skin()
    rows=[]
    for r,z in ((.262,0),(.33,.031),(.382,.088),(.501,.176),(.608,.291),(.711,.437),
                (.831,.636),(.94,.871),(.993,.969),(1,.99),(.999,1)):
        rows.append([(.925*r*cos(t),.575*r*sin(t),z) for t in circle(0,tau,80)[:-1]])
    loft(s,"liturgical-bronze",rows,smooth=True,caps=True)
    finish(s,"altar",root,(0,4.396,.77))
    s=skin()
    box(s,"electrum",(0,4.301,1.778),(.104,.082,.009),bevel=.003)
    box(s,"gold",(0,4.301,1.872),(.014,.012,.192))
    box(s,"gold",(0,4.301,1.921),(.112,.01,.016))
    for f in SIDES:
        for k in range(3):
            x=f*(1.251+.143*k)
            y=3.746-.064*k
            h=1.921-.144*k
            z=.763
            drum(s,"patina",.133,z,z+.023,26,(x,y,0),.009)
            rod(s,"patina",(x,y,z),(x,y,h),.019,12)
            turn(s,"brass",[(.019,h-.044),(.048,h),(.083,h+.034),(.064,h+.074)],18,(x,y,0))
            drum(s,"creme",.037,h+.071,h+.276,17,(x,y,0))
            oval(s,"fire",(x,y,h+.303),(.016,.013,.045),9,6)
    # Ambo and cathedra vary in section, depth and angle.
    for f in SIDES:
        x=f*2.744
        y=2.071
        box(s,"liturgical-bronze",(x,y,.583),(.671,.536,.09),bevel=.04)
        if f<0:
            for j in (-1,1):
                rod(s,"apostle",(x+.214*j,y,.597),(x+.214*j,y,1.588),.026)
            tube(s,"iron",[(x-.097,y,.575),(x-.097,y,1.56),(x-.09,y+.099,1.797),(x+.124,y+.2,1.834)],.012,9)
            box(s,"liturgical-bronze",(x,y,1.641),(.694,.393,.035),bevel=.014,tilt=-.415)
            box(s,"creme",(x,y,1.683),(.55,.342,.042),tilt=-.415)
        else:
            for k in SIDES:
                u=x+.236*k
                for j in SIDES:beam(s,"apostle",(u,y+.199*j,.595),(x+.212*k,y+.151*j,1.003),.052,.063)
                box(s,"liturgical-bronze",(u,y,1.106),(.034,.416,.227),bevel=.015)
            loft(s,"liturgical-bronze",[[(x+d*b,y1+y0,t) for b,y0 in ((-1,0),(1,0),(1,.051),(-1,.051))]
                       for d,y1,t in ((.237,2.241,.968),(.212,2.372,1.19),(.28,2.399,1.957))],
                    smooth=False,caps=True)
            box(s,"liturgical-bronze",(x,2.064,1.004),(.49,.496,.064),bevel=.019)
    finish(s,"liturgical-set",root)
    s=skin()
    turn(s,"liturgical-bronze",[(.36,.003),(.41,.046),(.42,.089),(.368,.199),(.241,.657),(.288,.726),
                        (.474,.801),(.563,.89),(.57,.953),(.528,.974),(.48,.933),(.364,.874),(.251,.83),(.04,.82)],42)
    drum(s,"lapis",.382,.867,.882,38)
    finish(s,"font",root,(0,-51.525,0))

# Assembly: sieges
def sieges(root):
    # Repeat rows of individual chairs in Blender. Placement is a possible
    # seating layout including the inner aisles, not a particular service.
    for n,m,X,Y,key in ((9,46,3.157,-48.879,"cathedral-chairs"),
               (5,43,9.882,-48.446,"aisle-chairs"),(11,11,0,13.691,"cross-chairs"),
               (7,8,2.191,-49.734,"short-chairs")):
        s=skin()
        for i in range(n):
            x=(i-(n-1)/2)*.499
            for f in SIDES:
                u=x+f*.192
                for b in SIDES:
                    a=x+f*.202
                    y=.192*b
                    rod(s,"blonde",(a,y,.004),(u,y*.846,.439),.023,9)
                    drum(s,"black",.022,.001,.017,7,(a,y,0))
                beam(s,"blonde",(u,-.175,.399),(u,.173,.399),.031,.068)
                tube(s,"blonde",[(u,-.157,.415),(x+.201*f,-.201,.615),
                            (x+.211*f,-.224,.768),(x+.176*f,-.235,.787)],.023,10)
            box(s,"blonde",(x,0,.443),(.446,.424,.041),bevel=.018)
            box(s,"blonde",(x,-.158,.407),(.349,.029,.059))
            box(s,"blonde",(x,.165,.408),(.349,.027,.052))
            tube(s,"blonde",[(x+.177*t,-.235-.02*(1-t*t),.791+.008*(1-t*t))
                       for t in circle(-1,1,7)],.026,11)
            for k in (-2,-1,0,1,2):
                u=x+.062*k
                rod(s,"blonde",(u,-.177,.461),(u,-.253+.004*k*k,.795),.012,8)
        p=None
        for f in SIDES:
            for j in range(m):
                # Retain clear walking space under the pulpit and beside its stairs.
                if n==9 and f>0 and 37<=j<=43:continue
                if n==7 and f<0 and j>0:continue
                if n==7:
                    at=(f*X,Y if not j else -16.845+(j-1)*.819,.003)
                    a=0
                elif n==11:
                    at=(f*(Y+.74*j),0,.006)
                    a=f*pi/2
                else:
                    v=Y+.819*j+.577*(j//12 if n==9 else j//11)
                    at=(f*X,v,.003)
                    a=0
                if p:repeat(p,root,at,a)
                else:p=finish(s,key,root,at,a)

# Assembly: stalles
def stalles(root):
    # Two ranks on either side. Twenty high, nineteen low on each side.
    # Relief subjects and filigree are stylised.
    for j,n in enumerate((20,19)):
        s=skin()
        x=0
        for side in SIDES:
            u=.359*side
            box(s,"chene",(u,-.067,.373),(.062,.559,.746),bevel=.022)
            shaft(s,"walnut",u,-.323,.144,.718,.043,10)
            bulb=[(u,-.051,.882),(u,-.433,.816),(u,-.406,.757),(u,-.327,.696),(u,-.253,.613)]
            tube(s,"walnut",bulb,[.066,.076,.069,.07,.084],9)
            oval(s,"brass",(u,-.441,.821),(.034,.048,.037),9,5)
        box(s,"walnut",(x,-.045,.473),(.709,.572,.085),bevel=.036)
        box(s,"chene",(x,.216,.63),(.759,.148,1.226),bevel=.031)
        box(s,"walnut",(x,.103,.946),(.693,.161,.468),bevel=.044)
        rose(s,"chene",x,.012,.902,.144,.041,.072,18)
        blossom(s,"brass",0,-.029,.904,.152,5)
        box(s,"walnut",(0,.159,1.265),(.771,.302,.119),bevel=.031)
        for k in range(3):
            box(s,"walnut",((k-1)*.22,-.087,.082),(.107,.363,.153),bevel=.028)
        for f in SIDES:
            for k in range(n):
                at=((5.497-j*.997)*f,17.209+(k-(n-1)/2)*.741,1.063 if not j else .831)
                a=-f*pi/2
                if k==0 and f==-1:copy=finish(s,"choir-stall",root,at,a)
                else:repeat(copy,root,at,a)
    s=skin()
    for f in SIDES:
        for z,w,d in ((.881,1.914,5.563),(.764,2.944,5.167)):
            box(s,"chene",(f*d,17.026,z),(w,15.46,(z-.703)*2))
        box(s,"chene",(6.16*f,17.037,3.496),(.635,15.882,5.706))
        for z,h,d in ((1.881,.092,.723),(2.378,.211,.89),(5.731,.106,.761),(6.084,.549,1.006),(6.428,.091,1.176)):
            box(s,"walnut",(6.056*f,17.061,z),(d,16.087,h),bevel=.044)
    finish(s,"choir-paneling",root)
    s=skin()
    box(s,"walnut",(0,0,4.096),(1.467,.165,3.656),bevel=.056)
    for f in SIDES:
        shaft(s,"chene",f*.682,-.111,2.222,5.939,.074,10)
        shaft(s,"brass",f*.61,-.135,2.282,5.844,.026,9)
        for j in range(9):
            v=j*.368+2.494
            oval(s,"chene",(.661*f,-.194,v),(.114,.093,.156),8,5)
            tube(s,"walnut",[(.647*f,-.271,v+.104),(.516*f,-.229,v+.189),(.576*f,-.184,v+.24)],.041,6)
        for z in (2.524,5.518):
            blossom(s,"chene",.414*f,-.145,z,.195,5)
    for m,r,w in (("chene",.49,.058),("brass",.442,.022),("walnut",.401,.037)):
        lo=len(s["v"])
        rose(s,m,0,-.151,0,r,w,.14,36)
        for k in range(lo,len(s["v"])):
            x,y,v=s["v"][k]
            s["v"][k]=(x,y,4.044+v*2.336)
    effigy(s,"walnut",0,-.185,3.153,1.781,2,False,False)
    for i in range(4):
        u=(i-1.5)*.361
        fleuron(s,"chene",u,-.163,6.32,.102,.375,3,4)
        blossom(s,"walnut",u,-.104,6.559,.156,4)
    p=None
    for f in SIDES:
        for k in range(10):
            at=(f*5.799,17.091+(k-4.5)*1.511,0)
            if p:repeat(p,root,at,-f*pi/2)
            else:p=finish(s,"oval-panel",root,at,-f*pi/2)
        s=skin()
        for r,z,h in ((.688,.69,.517),(.577,1.14,.619),(.544,1.772,.158),(.711,5.528,.277),(.719,5.808,.219)):
            drum(s,"walnut",r,z,z+h,20,bevel=.045)
        for q in SIDES:
            shaft(s,"chene",q*.472,-.214,1.877,5.633,.134,13)
            shaft(s,"brass",q*.369,-.226,1.901,5.581,.051,9)
        ogee(s,"walnut",0,-.269,4.558,.501,.845,.158,.29)
        effigy(s,"walnut",0,-.164,1.869,2.949,4,False)
        turn(s,"chene",[(.814,5.961),(.947,6.267),(.858,6.401),(.553,6.563),(.323,6.97),(.258,7.246)],16)
        for j in range(12):
            a=j*pi/6
            tube(s,"walnut",[radial(a,r,z) for r,z in ((.212,7.318),(.416,6.982),(.612,6.761),(.911,6.612),(.942,6.317))],.059,7)
            oval(s,"brass",radial(a,.879,6.411),(.077,.069,.106),9,6)
        fleuron(s,"chene",0,0,7.148,.214,.932,4)
        finish(s,"choir-canopy",root,(f*5.692,8.939,0),-f*pi/2)

# Assembly: cloture
def cloture(root):
    # The outer face of the choir enclosure is polychrome. The two
    # registers and relief sizes approximate the current arrangement.
    s=skin()
    for x,d in ((0,.801),):
        for v,w,m in ((.278,.491,"marne"),(.616,.167,"tuff"),(2.647,.148,"tuff"),(2.781,.119,"brass"),
                  (4.207,.125,"gris"),(4.382,.16,"tuff")):
            box(s,m,(0,-.042,v),(d,.567,w))
        box(s,"wine",(0,.017,1.636),(.806,.334,2.133))
        box(s,"ombre",(0,.059,3.463),(.812,.229,1.335))
        shaft(s,"gris",x-.394,-.21,.558,2.175,.066,8)
        shaft(s,"tuff",x-.288,-.212,.588,2.153,.059,9)
        ogee(s,"gris",0,-.204,2.114,.301,.431,.087,.143,10)
        for v in SIDES:
            tube(s,"tuff",[(v*.327,-.285,2.115),(v*.165,-.285,2.139),(v*.197,-.285,2.336),(0,-.285,2.53)],.032,6)
        peak(s,"rouge",0,-.177,1.792,.131,.104,.069)
        box(s,"rouge",(0,-.173,1.877),(.263,.067,.213),tilt=pi)
        box(s,"brass",(0,-.207,1.798),(.027,.023,.321))
        box(s,"brass",(0,-.207,1.796),(.259,.023,.024))
        for u in (-.192,.192):
            ogee(s,"creil",u,-.261,3.961,.149,.214,.061,.136,8)
            peak(s,"liais",u,-.309,4.056,.226,.321,.117)
            fleuron(s,"patina",u,-.224,4.385,.066,.229,2)
    model=None
    figures={}
    for f in SIDES:
        for i in range(22):
            y=8.943+i*.804
            a=f*pi/2
            if not model:model=finish(s,"enclosure",root,(f*7.732,y,0),a)
            else:repeat(model,root,(f*7.732,y,0),a)
            k=(i+(3 if f>0 else 1))%5
            if k not in figures:
                v=skin()
                for j in range(2):
                    t=k*2+j
                    m=("mineral-green","rouge","tempera","liais","creil")[t%5]
                    z=.962+.057*cos(k*3+j)
                    u=(j-.5)*.368
                    l=len(v["v"])
                    effigy(v,m,0,-.063,0,z,t,t%3==1)
                    oval(v,"lutece",(0,-.107,z*.887),(.071,.07,.078),13,9)
                    oval(v,"chene",(0,-.071,z*.921),(.074,.063,.066),12,6)
                    oval(v,"lambourde",(0,-.18,z*.88),(.012,.019,.019),7,5)
                    for f1 in SIDES:
                        oval(v,"chene",(f1*.027,-.169,z*.908),(.014,.009,.005),8,4)
                    if t%2:oval(v,"gris",(0,-.129,z*.838),(.051,.058,.053),10,7)
                    relocate(v,l,u,0,.238*sin(t+.87))
                    if t%3==1:rose(v,"brass",(j-.5)*.369,-.046,z*.919,.096,.027,.022,21)
                    if t%3==2:
                        rod(v,"brass",((j-.5)*.369+.151,-.181,.021),((j-.5)*.369+.119,-.186,.91),.014,6)
                figures[k]=finish(v,"enclosure-relief",root,(f*7.888,y,2.827),a)
            else:repeat(figures[k],root,(f*7.888,y,2.827),a)
    s=skin()
    for f in SIDES:
        box(s,"chene",(7.232*f,17.347,2.011),(.652,17.709,3.989))
        box(s,"lutece",(7.371*f,17.258,.283),(.883,17.872,.566))
        for j in range(8):
            y=8.584+j*2.537
            box(s,"gris",(7.533*f,y,3.488),(.792,.146,1.637))
            shaft(s,"liais",7.909*f,y,2.707,4.276,.084)
            fleuron(s,"tuff",7.8*f,y,4.312,.111,.671,4)
        for j in range(26):
            y=26.461+j*.261
            rod(s,"iron",(7.006*f,y,.013),(7.006*f,y,3.681),.026,8)
            turn(s,"brass",[(.071,3.519),(.068,3.57),(.006,3.796)],8,(7.006*f,y,0))
        for z in (.521,.78,3.161,3.481):
            rod(s,"iron",(7.006*f,26.032,z),(7.006*f,33.673,z),.052,9)
    for k in range(84):
        a=pi/2+k*pi/83
        x,y,z=radial(a,6.846,0)
        rod(s,"iron",(x,y+APSE,0),(x,y+APSE,3.728),.024,7)
        turn(s,"brass",[(.067,3.518),(.081,3.671),(.004,3.878)],7,(x,y+APSE,0))
    for z in (.773,.941,3.173,3.548):ring(s,"iron",6.846,z,.057,68,7,(0,APSE,0),(pi/2,1.5*pi))
    finish(s,"choir-grilles",root)
    # Smaller north choir organ.
    s=skin()
    rect(s,"chene",-3.126,-.683,5.847,3.126,.724,7.383,.067)
    for j in range(5):
        c=(j-2)*1.171
        h=10.759+1.712*cos(j*pi/2)
        rect(s,"walnut",c-.578,.194,6.595,c+.578,.806,h+.277)
        for i in range(6):
            x=c+(i-2.5)*.176
            t=h+.037*(i-3)**2
            turn(s,"pewter",[(.017,7.102),(.078,7.463),(.079,t),(.01,t)],11,(x,-.761,0))
            ring(s,"brass",.077,7.541,.012,10,6,(x,-.761,0))
        for f in SIDES:shaft(s,"walnut",c+.508*f,-.781,7.216,h+.274,.077,9)
        box(s,"chene",(c,-.243,h+.283),(1.354,1.615,.242),bevel=.056)
        fleuron(s,"walnut",c,-.915,h+.339,.166,.612,3)
    finish(s,"choir-organ",root,(-6.033,16.889,0),pi/2)

# Assembly: sanctuaire
def sanctuaire(root):
    # High altar, footpace, the two kneeling royal figures and the Pietà.
    # This is a relief-scale suggestion of the group, not an artwork scan.
    s=skin()
    for j in range(4):
        v=.712+j*.164
        rect(s,"marbre",-4.689+j*.382,28.992+j*.342,v,4.689-j*.382,34.636,v+.171,.026)
        box(s,"black",(0,29.182+j*.342,v+.132),(9.219-j*.776,.226,.028))
    for w,z,h,k in ((4.949,1.378,.123,"portor"),(4.528,1.496,.177,"marbre"),(4.334,1.671,.841,"rouge"),
               (4.527,2.431,.49,"marbre"),(4.834,2.924,.178,"portor"),(5.139,3.093,.118,"marbre")):
        box(s,k,(0,31.899,z+h/2),(w,1.847,h),bevel=.031)
    for j in range(11):
        x=(j-5)*.327
        effigy(s,"brass",x,30.882,1.744,.886,j,False,True)
        ogee(s,"gold",x,30.912,2.548,.136,.179,.036,.069,6)
    for f in SIDES:
        for j in range(3):
            x=f*(1.343+j*.317)
            shaft(s,"brass",x,31.413,3.158,4.159,.067,14)
            drum(s,"creme",.064,4.127,4.579,16,(x,31.413,0))
            oval(s,"fire",(x,31.413,4.647),(.038,.046,.119),9,6)
        x=f*4.14
        box(s,"rouge",(x,33.116,1.214),(1.778,1.914,.973),bevel=.112)
        box(s,"marbre",(x,33.116,1.784),(1.934,2.043,.186),bevel=.043)
        o=len(s["v"])
        effigy(s,"marbre",0,0,0,2.921,4 if f<0 else 7,True)
        for j in range(o,len(s["v"])):
            u,v,z=s["v"][j]
            t=z/2.921
            s["v"][j]=(u,v-.257*t*t,z*.76)
        relocate(s,o,x,33.1,-f*.93)
        for j in range(o,len(s["v"])):
            u,v,z=s["v"][j]
            s["v"][j]=(u,v,z+1.839)
        oval(s,"marbre",(x,32.828,2.044),(.61,.74,.187),18,11,.123)
    for w,z,d,h,k in ((4.002,.717,1.747,1.332,"portor"),(3.673,2.013,1.686,.694,"marbre"),
           (3.126,2.617,1.429,.963,"rouge"),(3.191,3.483,1.696,.245,"marbre")):
        box(s,k,(0,35.117,z+h/2),(w,d,h),bevel=.064)
    box(s,"gold",(0,36.141,5.533),(.254,.213,6.146),bevel=.023)
    box(s,"gold",(0,36.143,7.239),(3.171,.216,.232),bevel=.025)
    for f in SIDES:
        shaft(s,"gold",f*1.522,36.126,7.057,7.432,.134,12)
    effigy(s,"marbre",0,35.004,3.718,2.444,6)
    for f in SIDES:
        tube(s,"marbre",[(.117*f,34.821,5.481),(.588*f,34.636,5.371),(1.061*f,34.704,5.67)],
                [.167,.188,.083],11)
        oval(s,"marbre",(f*1.084,34.696,5.712),(.088,.069,.177),11,7)
    oval(s,"marbre",(0,34.437,4.023),(1.42,.338,.401),23,12,.121)
    oval(s,"marbre",(-1.117,34.202,4.442),(.225,.22,.258),15,11)
    for f in SIDES:
        tube(s,"marbre",[(-.928,34.389,4.416),(-.721,34.162,4.106+f*.13),
             (.076,34.012,4.018+f*.076),(.662,34.071,4.259+f*.043),(1.337,33.917,3.776+f*.072)],.143,10)
    finish(s,"high-altar",root)
    # Eastern chapel: gilded concentric circles inside a dedicated frame.
    s=skin()
    rect(s,"chene",-1.425,-.11,.011,1.425,.332,3.655,.064)
    bull(s,"midnight",0,.341,2.129,.629,.242,55)
    for j in range(12):
        rose(s,"gold",0,.422,2.129,.671+j*.061,.042,.099,59)
    box(s,"liturgical-bronze",(0,.481,1.852),(.113,.206,3.41))
    box(s,"liturgical-bronze",(0,.486,2.132),(2.71,.189,.141))
    rose(s,"brass",0,.607,2.129,.297,.071,.091)
    finish(s,"chapel-reliquary",root,(0,56.558,.006),pi)

# Assembly: dais
def dais(root):
    s=skin()
    for f in SIDES:
        # Interior canopy across the rear face of the transept portals.
        lo=len(s["v"])
        for i in range(3):
            u=(i-1)*4.133
            z=6.793 if i==1 else 6.163
            r=2.171 if i==1 else 1.644
            for q in SIDES:
                shaft(s,"creil",u+r*q,-.203,.077,z,.136,12)
                shaft(s,"tuff",u+(r+.14)*q,-.216,.176,z+.416,.092)
                fleuron(s,"liais",u+(r+.121)*q,-.155,z+.147,.188,3.336,7)
            peak(s,"creil",u,-.529,z+.414,r,3.72,.62)
            cusp(s,"tuff",u,-.799,z+.127,r+.221,4.18,11)
            ogee(s,"lambourde",u,-.903,z-.421,r-.213,2.307,.166,.208,17)
            lunette(s,"lutece",u,-.817,z-.43,r-.26,2.331,.087)
            rose(s,"tuff",u,-.923,z+2.326,.487,.109,.166,32)
            bull(s,"ombre",u,-.868,z+2.326,.461,.068,26)
            foil(s,"lambourde",u,-1.031,z+2.326,.457,.064,6)
            if i!=1:
                for j in range(2):
                    x=u+(j-.5)*1.562
                    ogee(s,"liais",x,-.938,z-.79,.707,1.31,.112,.222,12)
                    shaft(s,"tuff",x-.727,-.819,.28,z-.76,.114)
                    shaft(s,"creil",x+.727,-.819,.28,z-.76,.096)
                    rose(s,"creil",x,-.941,z+.917,.241,.093,.172,20)
            else:
                effigy(s,"liais",0,-.943,z-.262,1.737,5)
                drum(s,"creil",.373,z-.416,z-.226,8,(0,-.961,0))
        for x in (-5.79,-2.338,2.338,5.79):fleuron(s,"tuff",x,-.441,8.622,.329,3.541,5)
        relocate(s,lo,f*21.938,0,-f*pi/2)
    finish(s,"transept-dais",root)
    s=skin()
    x,y=6.535,6.253
    drum(s,"gris",.726,.016,1.422,10,(x,y,0),.037)
    shaft(s,"tuff",x,y,1.376,2.327,.473,12)
    drum(s,"liais",.647,2.225,2.371,12,(x,y,0))
    effigy(s,"lambourde",x,y,2.33,2.091,3,True)
    effigy(s,"chalk",x-.301,y-.206,3.543,.678,2)
    rose(s,"brass",x,y+.183,4.282,.281,.039,.061)
    for i in range(8):
        a=(i+.5)*pi/4
        b,c,z=radial(a,.741,0)
        shaft(s,"creil",x+b,y+c,.113,1.132,.064)
        fleuron(s,"liais",x+b,y+c,1.125,.069,.29,3)
    finish(s,"madonna",root)
    s=skin()
    # Low chapel fittings use a single representative reredos. Originals
    # differ significantly from chapel to chapel.
    rect(s,"rouge",-1.046,-.887,.044,1.046,-.232,.913,.052)
    box(s,"marbre",(0,-.56,.961),(2.358,.942,.178),bevel=.026)
    box(s,"portor",(0,-.494,.124),(2.191,.831,.214))
    for j in range(3):
        u=(j-1)*.626
        box(s,"marbre",(u,-.887,.54),(.479,.077,.592),bevel=.066)
        rose(s,"brass",u,-.964,.566,.193,.023,.093,15)
        foil(s,"gold",u,-1.011,.552,.162,.026,4)
    shaft(s,"brass",0,-.336,.994,1.937,.041,8)
    beam(s,"brass",(-.279,-.339,1.712),(.279,-.339,1.712),.059)
    for f in SIDES:
        shaft(s,"brass",f*.917,-.526,1.036,1.412,.047)
        drum(s,"creme",.051,1.421,1.697,9,(f*.917,-.526,0))
        oval(s,"fire",(f*.917,-.526,1.731),(.03,.032,.05),7,5)
        for j in range(4):
            u=f*(1.253+j*.202)
            drum(s,"rouge",.086,.031,.374+j*.029,11,(u,-.436,0),.019)
            oval(s,"fire",(u,-.436,.403+j*.029),(.026,.026,.046),8,6)
    proto=None
    for i in range(15):
        if i==7:continue
        a=pi/2+(i+.5)*pi/15
        x,y,z=radial(a,21.427,.003)
        at=(x,APSE+y*1.085,z)
        if not proto:proto=finish(s,"chapel-altar",root,at,pi+a)
        else:repeat(proto,root,at,pi+a)
    for f in SIDES:
        for i in range(6):repeat(proto,root,(f*21.401,NAOS[2]+(i+.5)*5.321,0),-f*pi/2)

# Assembly: orgue
def orgue(root):
    # West gallery: the five round towers, four flats and their case
    # model the prospect only. Pipework inside the organ is omitted.
    def pipe(s,x,y,z,h,r,a):
        turn(s,"pewter",[(.077*r,0),(.18*r,.023*h),(.769*r,.112*h),(.972*r,.129*h),
               (r,.151*h),(r,.993*h),(r,h),(.922*r,h),(.921*r,h-.083)],15,(x,y,z))
        turn(s,"night",[(.889*r,h-.093),(.023*r,h-.094)],15,(x,y,z))
        lo=len(s["v"])
        rect(s,"gunmetal",-r*.48,-r*1.012,z+.133*h,r*.48,-r*.894,z+.164*h)
        box(s,"pewter",(0,-r,z+.165*h),(r,.039,.027*h),tilt=-.08)
        box(s,"pewter",(0,-r,z+.126*h),(r,.034,.014*h),tilt=.073)
        relocate(s,lo,x,y,a)
        ring(s,"electrum",r,h-.079,.011,14,5,(x,y,z))
        ring(s,"pewter",r,.155*h+z,.012,14,5,(x,y,0))
    s=skin()
    for h,w,d,v,m in ((10.627,13.204,.517,.412,"walnut"),(10.962,13.388,.856,.208,"chene"),
           (11.195,13.118,.729,.287,"walnut"),(12.331,13.441,1.1,.266,"chene"),
           (12.704,13.748,1.29,.317,"walnut"),(13.666,13.404,.753,.104,"chene")):
        box(s,m,(0,-55.109,h),(w,d,v),bevel=.041)
    for i in range(39):
        x=(i-19)*.337
        box(s,"chene",(x,-54.971,11.811),(.343,.311,1.022))
        shaft(s,"chene",x,-54.885,12.773,13.669,.054)
        for f in SIDES:
            beam(s,"walnut",(x-.147,-54.891,13.147+f*.277),(x+.147,-54.891,13.147-f*.277),.044)
        if i%2==0:
            box(s,"walnut",(x,-54.713,11.774),(.51,.102,.819),bevel=.062)
            oval(s,"brass",(x,-54.656,11.812),(.137,.093,.193),9,6)
    for j in range(4):
        tube(s,"walnut",[(6.558*sin(t),-54.93-.109*j,9.18+1.587*cos(t)-j*.119)
                  for t in circle(-pi/2,pi/2,46)],.126,9)
    rect(s,"chene",-5.764,-60.946,12.407,5.764,-57.839,15.327)
    rect(s,"walnut",-5.809,-59.865,15.348,5.809,-58.824,17.664)
    for h,d in ((13.792,.17),(14.227,.139),(14.838,.123),(15.267,.214),(15.481,.155)):
        box(s,"walnut",(0,-57.686,h),(11.691,.562,d),bevel=.026)
        box(s,"brass",(0,-57.386,h-.037),(11.482,.042,.034))
    for j in range(18):
        u=(j-8.5)*.616
        blossom(s,"brass",u,-57.345,14.543,.207,5)
    finish(s,"organ-loft",root)
    for j,(x,h,r) in enumerate(((-5.275,25.804,.844),(-2.315,23.015,.709),(0,21.086,.641),
                              (2.315,23.015,.709),(5.275,25.804,.844))):
        s=skin()
        for w,z0,z1 in ((1.024,15.182,15.436),(1.09,15.417,15.581),(1.002,h,h+.297),
                        (1.131,h+.211,h+.36),(1.164,h+.36,h+.471)):
            drum(s,"walnut",r*w,z0,z1,27,bevel=.027)
            ring(s,"brass",r*w,z0+.051,.026,28,6)
        turn(s,"chene",[(0,13.439),(r*.481,13.605),(r*.607,13.895),(r*.611,14.201),
                       (r*.849,14.539),(r*.951,15.024),(r*.967,15.198)],25)
        turn(s,"chene",[(1.025*r,h+.422),(.768*r,h+.769),(.073*r,h+.942),(0,h+1.071)],21)
        for k in range(12):
            a=k*tau/12
            v,w,_=radial(a,.615*r,0)
            tube(s,"brass",[(v*.71,w*.71,13.736),(v*1.053,w*1.053,14.16),
                (v*1.49,w*1.49,14.683),(v*1.66,w*1.66,15.104)],.04,7)
            oval(s,"electrum",(v*1.52,w*1.52,14.766),(.083,.081,.17),9,5)
            shaft(s,"walnut",v*1.63,w*1.63,h-.672,h+.091,.066)
        rect(s,"black",-r,-.867,15.334,r,0,h+.031)
        for i in range(5):
            a=(i-2)*.492
            dx,dy,_=radial(a,r*.754,0)
            pipe(s,dx,-dy,15.393,h-15.386-.048*abs(i-2),.182*r,pi-a)
        for q in SIDES:
            shaft(s,"chene",q*.94*r,.248,15.422,h+.137,.102)
            shaft(s,"brass",q*1.036*r,.251,15.568,h-.148,.028)
        for f in SIDES:
            for i in range(7):
                a=pi+f*.151*(i+.64)
                u,v,_=radial(a,r*1.094,0)
                z=14.518+.19*i/7
                oval(s,"walnut",(u,v,z),(.096,.143,.292),11,7,.344*f)
                barrel=radial(a,r*.949,h+.067)
                tube(s,"brass",[barrel,radial(a,r*1.146,h-.154),radial(a-.218*f,r*1.106,h-.448)],.043,8)
            tube(s,"brass",[(q*r*f,r*(1.189-.37*q),14.397+.632*q) for q in circle(.07,.939,9)],.057,7)
        oval(s,"walnut",(0,r*.834,14.812),(.331,.164,.421),15,9)
        oval(s,"chene",(0,r*.984,14.925),(.196,.15,.237),16,10)
        for x0 in SIDES:
            oval(s,"brass",(x0*.07,r*1.126,14.96),(.021,.017,.019),8,5)
        for z0 in (14.185,14.272):
            a=.584 if z0<14.25 else .631
            ring(s,"brass",a*r,z0,.026,28,6)
        finish(s,"organ-tower",root,(x,-57.214,0))
    for i,(x1,x2,h) in enumerate(((-4.524,-2.896,20.967),(-1.731,-.571,18.934),
                            (.571,1.731,18.934),(2.896,4.524,20.967))):
        s=skin()
        rect(s,"chene",x1,-59.262,15.341,x2,-58.371,h-.121)
        for k in range(8):
            t=(k+.5)/8
            x=x1+t*(x2-x1)
            z=h+.421*(2*t-1)**2
            pipe(s,x,-57.866,15.491,z-15.441,.0588*(x2-x1),pi)
            shaft(s,"walnut",x,-57.862,z-.184,z+.238,.063)
            oval(s,"brass",(x,-57.776,z-.064),(.045,.045,.067),8,5)
        tube(s,"walnut",[(x1+t*(x2-x1),-57.853,h+.216+.414*(2*t-1)**2) for t in circle(0,1,15)],.087,9)
        finish(s,"organ-flat",root)

# Assembly: lustres
def lustres(root):
    s=skin()
    # Wrought brackets with two circles of taper candles.
    tube(s,"iron",[(0,.993,1.846),(0,.798,2.226),(0,.331,2.305),(0,0,2.101)],.053,8)
    rod(s,"iron",(0,0,2.156),(0,0,.021),.033,9)
    turn(s,"brass",[(.041,-.191),(.163,-.059),(.118,.062),(.243,.139),(.187,.243),
        (.121,.298),(.081,.501),(.134,.551),(.083,.634),(.056,.762)],15)
    for n,r,z in ((10,.567,.463),(6,.363,.908)):
        ring(s,"electrum",r,z,.022,33,6)
        for j in range(n):
            a=j*tau/n
            x,y,_=radial(a,r,0)
            tube(s,"brass",[radial(a,r*u,z+v) for u,v in ((.137,-.204),(.474,-.217),(.757,-.309),
                (1.061,-.174),(1,0))],.032,7)
            turn(s,"brass",[(.063,z-.059),(.046,z-.011),(.106,z+.052),(.086,z+.091)],10,(x,y,0))
            drum(s,"creme",.041,z+.071,z+.373,9,(x,y,0))
            oval(s,"fire",(x,y,z+.422),(.036,.036,.074),8,5)
            if n==10 and not j%2:
                rod(s,"brass",radial(a,r,z-.166),(0,0,1.62),.012,6)
                oval(s,"electrum",(x,y,z-.222),(.065,.065,.093),8,5)
    copy=None
    for f in SIDES:
        for y in NAOS[:-1]:
            if f>0 and y==NAOS[-2]:continue
            at=(f*5.689,y,4.467)
            if not copy:copy=finish(s,"lustre",root,at,-f*pi/2)
            else:repeat(copy,root,at,-f*pi/2)
        for y in CHOEUR[1:]:
            repeat(copy,root,(f*5.445,y,6.753),-f*pi/2,.836)
    # The south pulpit is raised off the paving. Gold borders run
    # around eight panels and the tester above the intervening shaft.
    s=skin()
    turn(s,"walnut",[(.777,.009),(.812,.298),(.42,.713),(.311,1.663),(.569,2.301),
          (1.23,2.924),(1.264,3.161),(1.194,3.369)],8,smooth=False)
    turn(s,"chene",[(1.121,3.202),(1.212,4.407),(1.283,4.513)],8,smooth=False)
    for j in range(8):
        a=j*pi/4
        l=len(s["v"])
        shaft(s,"walnut",-.453,-1.102,3.248,4.511,.064)
        ogee(s,"brass",0,-1.166,3.952,.298,.471,.054,.049,8)
        effigy(s,"walnut",0,-1.155,3.311,.883,j,False,False)
        fleuron(s,"walnut",-.448,-1.114,7.038,.162,1.241,4)
        relocate(s,l,0,0,a)
    turn(s,"walnut",[(.116,6.779),(1.476,6.831),(1.526,7.01),(1.238,7.25),(.688,7.667),(.074,7.716)],8,smooth=False)
    shaft(s,"chene",1.011,0,4.331,6.879,.197)
    fleuron(s,"chene",0,0,7.463,.539,2.179,6)
    for j in range(14):
        z=3.264-j*.231
        box(s,"walnut",(.015,-1.122-j*.215,z),(.947,.262,.203),bevel=.022)
        shaft(s,"walnut",-.429,-1.113-j*.215,z+.081,z+1.016,.041)
    beam(s,"walnut",(-.429,-1.112,4.277),(-.429,-3.923,1.267),.111)
    beam(s,"chene",(0,-1.13,3.13),(0,-4.109,.092),.817,.238)
    finish(s,"pulpit",root,(4.833,NAOS[-2],0))

# Assembly: pierres
def pierres(root):
    masonry_surface("Paris limestone",{"creil":.35,"lutece":.331,"liais":.218,"gris":.282,"lambourde":.258,
                 "trumeau":.19,"marne":.313,"flags":.152},"lime",8.513,512,1624)
    masonry_surface("Carved limestone",{"chalk":.155,"tuff":.214,"mortar":.345,"ombre":.201},"ashlar",2.581,384,1920)
    masonry_surface("Rolled lead",{"lead":.14,"lead2":.146,"lead3":.151,"spire":.141,"spire2":.12,
                 "zinc":.177,"apostle":.166},"ashlar",3.449,288,1631)
    masonry_surface("French oak",{"blonde":.153,"walnut":.18,"new-oak":.249,"chene":.217},"timber",1.437,384,2024)
    masonry_surface("Bookmatched stone",{"rouge":.071,"marbre":.108,"portor":.093,"granito":.13},"polished",2.696,288,1844)

# Assembly: finish_layers
def finish_layers(root):
    root.location.z=GRADE
    for o in workshop["scene"].objects:
        p=o.get("part")
        if p in ("standing-seams","apse-cap","cresting","cadrans"):
            o["display_layer"]="lead"
        elif p in ("principal","chevron","oak-lacing","tabouret","fut"):
            o["display_layer"]="timber"
        elif p in ("fleche-cornices","openwork","fleche-grotesques","fleche-point","crochet","coq","iron-cross","tetramorph","disciples","statue-shelves"):
            o["display_layer"]="needle"
        elif p=="vault-backing":o["display_layer"]="backing"
        elif p in ("six-web","organ-web","crossing-web","choir-fan"):
            o["display_layer"]="webs"
        elif p in ("transept-dais","choir-stall","choir-canopy","choir-paneling","oval-panel","enclosure","enclosure-relief","choir-grilles","choir-organ","high-altar","pulpit","lustre","chapel-altar","chapel-reliquary","madonna"):
            o["display_layer"]="fittings"
        elif p in ("cathedral-chairs","cross-chairs","aisle-chairs","short-chairs","liturgical-set","altar","font"):
            o["display_layer"]="seats"
        elif p in ("belfry-face","sound-shutters","north-belfry","south-belfry"):
            o["display_layer"]="towers"
