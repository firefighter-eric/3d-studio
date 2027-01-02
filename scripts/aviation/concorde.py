"""British Airways Concorde 102, G-BOAG, final service livery.

Ground envelope in metres from the nose probe. The retractable visor
runs inside the nose fairing, ahead of the fixed flight deck windows.
"""
from math import pi, tau, sin, cos, atan2, sqrt, radians
from mathutils import Vector

MID = 31.05
HINGE = (0,6.646-MID,3.683)
CUT = .542
BROW_CORNER = 27
PAINT = {
    "Pearl": ("f7f7f5",.104,.241,.45), "Porcelain2": ("eceded",.143,.255,.42),
    "White": ("fffdfb",.138,.249,.46), "Sky": ("bccce2",.42,.288,.4),
    "Speed": ("c20c27",.128,.216,.495), "Flag": ("bd0b22",.151,.227,.463),
    "Cranberry": ("851027",.209,.277,.39), "Navy": ("112457",.245,.224,.451),
    "Titles": ("1a2a4c",.175,.221,.487), "Redline": ("eb3644",.139,.226,.43),
    "Glass": ("273342",.315,.136,.55), "Tint": ("1d3641",.305,.107,.62),
    "Inside": ("25303b",.026,.58), "Visor": ("273046",.392,.148,.6),
    "Bellows": ("353539",.207,.412), "Lead": ("737477",.652,.357),
    "Signal": ("cd3143",.136,.291,.32), "Wine": ("932332",.121,.253,.213),
    "Slate": ("657999",.099,.275,.381),
    "Porcelain": ("f4f5f6",.11,.247,.44), "Radome": ("eff0f1",.075,.269,.39),
    "Fairing": ("e9ecef",.105,.291,.365), "Pylon": ("e5e8eb",.13,.315,.33),
    "Belly": ("e1e6ec",.12,.31,.28), "Flap": ("d7dce2",.3,.33,.18),
    "Seam": ("697580",.31,.46), "Score": ("a0a7af",.25,.36),
    "Edge": ("aeb4ba",.52,.32), "Gasket": ("23272c",.06,.57),
    "Silver": ("c9cfd5",.815,.234), "Titanium": ("9ca2a8",.87,.28),
    "Steel": ("696e76",.79,.29), "Chrome": ("f7f7f7",.97,.125),
    "Rivet": ("8d949c",.7,.42), "Dark": ("181d24",.19,.51),
    "Saffron": ("dfb572",.48,.315,.31), "Ink": ("262934",.095,.308),
    "Cloud": ("c3cbd1",.19,.295,.38),
    "Window": ("162636",.33,.142,.58), "Sheer": ("495968",.24,.18,.4),
    "Shade": ("a9b2b9",.19,.22,.43), "Mullion": ("778188",.7,.26), "Cockpit": ("263447",.18,.084,.67),
    "Heat": ("343d46",.39,.114,.58), "Silk": ("45443f",.17,.325),
    "Rubber": ("26252a",.018,.7), "Tread": ("313034",.024,.73),
    "Letter": ("39393b",.091,.59), "Grease": ("15161a",.067,.68),
    "Brake": ("544e45",.52,.49), "Hub": ("cbc8be",.41,.38),
    "Seat": ("737580",.057,.575), "Cabin": ("2b3440",.16,.53), "Lamp": ("ffefce",.15,.19,.34,1.05),
    "NavRed": ("fc181c",.19,.18,.26,.72), "NavGreen": ("13d6a1",.19,.15,.29,.63),
    "Carbon": ("343941",.49,.26), "Spinner": ("171921",.36,.28,.22),
    "Hot": ("766960",.83,.285), "Trail": ("514b4c",.83,.38),
    "Liner": ("4c545f",.54,.47), "Silence": ("242630",.2,.545),
    "Enamel": ("7187a8",.42,.323,.27), "Nylon": ("29292e",.046,.648),
    "Bezel": ("534c45",.457,.294,.27), "Mask": ("242633",.079,.318),
    "Console": ("988e84",.272,.316,.074), "Upholstery": ("44404a",.01,.798),
    "Bronze": ("847265",.257,.288,.18), "Panel": ("817e7a",.364,.302,.17),
    "Toggle": ("d3bc98",.447,.331,.28), "Dial": ("202125",.187,.218,.23),
    "Badge": ("ebdfbb",.043,.379,.21,.457), "Manila": ("fff1cd",.253,.334,.13),
    "Indicator": ("ffad40",.051,.213,.31,.35), "Vermilion": ("b62020",.124,.267),
    "IndicatorGreen": ("52dba5",.11,.255,.33,.365), "Blue": ("4782b5",.15,.318,.17,.31),
    "Horizon": ("714738",.08,.404,.164,.075), "ShadeBlue": ("7291a6",.111,.329,.22,.51),
    "Primer": ("879574",.308,.54), "Leadplate": ("c7cac6",.542,.399),
    "Amber": ("c0883d",.64,.41), "Mouth": ("101319",.083,.62),
}

# Assembly helpers
# Airliner tools

def stations():
    # Station, half beam, keel, crown and vertical offset of max beam.
    # The Concorde pressure shell is taller than wide. Its waterline
    # pitches downwards aft on the ground. The tail is lofted separately
    # from the fin so it retains the long run out behind the rudder.
    return [(.432,.024,4.347,4.394,.0),(.692,.091,4.287,4.449,.0),
            (1.215,.229,4.172,4.575,.017),(1.8,.351,4.069,4.714,.022),
            (2.562,.517,3.977,4.888,.029),(3.427,.681,3.89,5.091,.041),
            (4.104,.803,3.839,5.224,.038),(4.71,.889,3.807,5.347,.039),
            (5.548,.998,3.769,5.571,.046),(6.245,1.074,3.739,5.842,.053),
            (6.758,1.128,3.72,6.027,.056),(7.242,1.168,3.703,6.221,.052),
            (7.879,1.216,3.68,6.381,.031),(8.809,1.278,3.65,6.538,.027),
            (10.433,1.351,3.602,6.736,.012),(12.367,1.406,3.567,6.845,.004),
            (14.09,1.431,3.562,6.88,0),(16.48,1.44,3.541,6.861,0),
            (22,1.44,3.485,6.805,0),(31.2,1.44,3.392,6.712,0),
            (39.12,1.44,3.312,6.632,0),(44.33,1.431,3.28,6.579,0),
            (46.291,1.413,3.296,6.552,-.03),(48.11,1.376,3.367,6.499,-.082),
            (50.241,1.294,3.523,6.422,-.164),(52.65,1.129,3.824,6.308,-.214),
            (54.913,.926,4.149,6.162,-.219),(56.489,.765,4.414,6.057,-.198),
            (58.171,.569,4.739,5.935,-.141),(59.67,.377,5.054,5.842,-.071),
            (60.781,.228,5.287,5.753,-.039),(61.793,.09,5.503,5.678,-.007),
            (62.05,.039,5.559,5.636,0),(62.086,.025,5.575,5.622,0),
            (62.1,.002,5.597,5.601,0)]


def fus(s):
    if "stations" not in workshop:
        workshop["stations"] = stations()
        workshop["sections"] = {}
    table = workshop["sections"]
    if s not in table:
        table[s] = profile(workshop["stations"],s)
    return table[s]


def divide(t):
    # Nonplanar joint behind the droop nose. It intersects the lateral
    # chine further forward than the roof line.
    f = (t+pi/2)/(CUT+pi/2)
    if f>=1:
        return 7.307+.086*sin((t-CUT)/(pi*.5-CUT)*pi*.5)
    return 6.334+.973*f**2.552


def sill_angles():
    return spacing(-pi*.5,CUT,88)


def brow_angles():
    # Share the upper half-ring between the fixed windshield and the hull.
    return spacing(CUT,pi*.5,70)


def barrel(d,u,t):
    s = divide(t)+.011
    return skin(d,s+(9.693-s)*u,t)


def forward_rim(d,t):
    # Carry the 19 mm cheek setback into the leading ring. It tapers
    # to zero at the roof corner and four stations below the sill.
    sweep = brow_angles()[BROW_CORNER]-CUT if t>=CUT else (pi*.5+CUT)*4/88
    return barrel(d,.008*max(0,1-abs(t-CUT)/sweep),t)


def mouth(d,u,offset=0):
    # A shallow trough beneath the outer visor glazing. The raised
    # centreline of the brow disappears into the fairing as it slides.
    a = .006+u*(7.307-4.327-.006)
    s = 4.327+a
    t = CUT+(pi/2-CUT)*(1-u)**2.47
    return skin(d,s,t,offset)


def closed_nose(d,u,t):
    # Nose goes from probe shoulder to the sliding edge. Upper vertices
    # run into the U-shaped cutout above station 4.33.
    if t<=CUT:
        return skin(d,.432+u*(divide(t)-.432),t)
    v = 1-((t-CUT)/(pi*.5-CUT))**(1/2.47)
    s = 4.333+(7.307-4.333)*v
    return skin(d,.432+u*(s-.432),t)


def screen_point(d,h,v,raise_by=0):
    # h is lateral progress towards a rail. Glass is broken at two
    # longitudinal mullions on either side of the plane of symmetry.
    def level(d,u,h):
        x,y,z = mouth(d,u)
        centre = 5.266+u*1.01
        bevel = max(0,centre-z+.025)
        return x*(.896-.18*(1-u)**5)*h,y,centre-(.058*h+.942*h**(5+2*u*u))*bevel
    u = .108+.855*v
    nodes = (0,.35,.709,1.)
    for j,k in enumerate(nodes[1:]):
        if h<k or k==1:
            a = Vector(level(d,u,nodes[j]))
            p = a.lerp(Vector(level(d,u,k)),(h-nodes[j])/(k-nodes[j]))
            return p+Vector((d*h**3*raise_by,-.35*raise_by,raise_by))


def pane_grid(b,d,key,a,c,lo,hi,r,n,m,pad=0):
    rows = []
    for v in spacing(lo,hi,n):
        x1,x2 = a+pad/(.25+v*.813),c-pad/(.25+v*.813)
        rows.append([screen_point(d,h,v,r) for h in spacing(x1,x2,m)])
    surface(b,key,rows,False,d>0)


def nose_member():
    return [o for o in scene.objects if o.get("part")=="nose-jack"][0]


def located(parent,part,b,origin):
    b[0][:] = [Vector(p)-Vector(origin) for p in b[0]]
    return finish(parent,part,b)


def fixed_screen(d,u,v,off=0):
    # Two break lines under the windscreen. Outboard edges sweep back
    # to join the two fixed cockpit lights.
    x = (.916-.242*v)*u
    s = (6.604+.605*u)*(1-v)+(7.302+.033*u)*v
    z = (5.386-.036*u)*(1-v)+(6.055-.088*u)*v
    return Vector((d*(x+off*.635*u),s-MID-off*.745,z+off*.614))


def screen_rail(d,t,f):
    c = min(1,max(0,(t-.04)/.463))
    x,y,z = Vector(skin(d,divide(t),t,-.036-(.169-.123*c)*max(0,f)))
    # Fixed tongue under the moving lip. Inset on its whole arc.
    r = f*.264
    a = y-HINGE[1]
    h = z-HINGE[2]
    return Vector((x,HINGE[1]+a*cos(r)-h*sin(r),HINGE[2]+a*sin(r)+h*cos(r)-.248*max(0,f)*max(0,sin(t)/sin(CUT))))


def guide_lip(b,d):
    # The hull has 88 spans below the cheek and the guide lining has 108.
    # Join both curves vertex for vertex with a narrow return between them.
    rim = [forward_rim(d,t) for t in sill_angles()]
    lip = []
    for t in spacing(-pi*.5,CUT,108):
        rail = screen_rail(d,t,0)
        lip.append([rail.lerp(Vector(forward_rim(d,t)),.5),rail])
    start = len(b[0])
    b[0].extend(rim)
    surface(b,"Bellows",lip,False,d<0)
    i = j = 0
    m,n = len(rim)-1,len(lip)-1
    while i<m or j<n:
        a,c = start+i,start+len(rim)+2*j
        if (2*i+1)*n <= (2*j+1)*m:
            face = (a,a+1,c)
            i += 1
        else:
            face = (a,c+2,c)
            j += 1
        b[1].append(face[::-1] if d<0 else face)
        b[2].append("Bellows")


def side_quarter(b,d,key,lo,hi,off,end):
    path = []
    for a in spacing(0,pi,32):
        v = lo*.6+(hi-lo*.6)*(1-cos(a))/2
        arc = min(v,1-v)
        tip = .042*(1-sqrt(max(0,1-min(1,(1-arc/.123))**2))) if arc<.123 else 0
        if end:
            left,right = 8.014+.122*v,8.604-.237*v
        else:
            left,right = 7.392+.238*v,7.923+.116*v
        line = []
        for u in spacing(lo,hi,21):
            s = left+(right-left)*u+tip*(1-2*u)
            line.append(cabin(d,s,5.47+.07*(s-7.5)+.403*v,off))
        path.append(line)
    surface(b,key,path,False,d>0)


def lifting_stations(k):
    if k=="fin":
        # Height, dorsal fillet and trailing edge in body stations.
        return [(5.57,42.802,58.013,0,0,.634,0,.014),
                (6.448,43.336,57.849,0,0,.631,0,.014),
                (6.601,43.916,57.819,0,0,.604,0,.014),
                (6.88,45.337,57.77,0,0,.561,0,.013),
                (7.416,47.311,57.669,0,0,.498,0,.012),
                (7.872,48.415,57.579,0,0,.452,0,.012),
                (8.384,49.617,57.479,0,0,.409,0,.012),
                (9.069,50.611,57.352,0,0,.363,0,.011),
                (10.194,52.154,57.141,0,0,.284,0,.011),
                (11.3,53.703,56.942,0,0,.212,0,.01),
                (11.382,53.888,56.919,0,0,.208,0,.01),
                (11.4,53.998,56.89,0,0,.19,0,.009)]
    # Ogival planform. Twist, droop and camber are independent for
    # each station, including the slight upturn at each position light.
    return [(.856,16.798,48.509,4.752,3.81,.862,-.241,.015),
            (1.401,17.775,48.459,4.59,3.823,.845,-.232,.015),
            (1.725,19.414,48.443,4.529,3.854,.741,-.209,.015),
            (2.381,22.113,48.41,4.407,3.884,.709,-.169,.015),
            (3.511,26.013,48.337,4.172,3.905,.683,-.094,.015),
            (4.481,29.035,48.169,4.049,3.866,.629,-.072,.015),
            (5.494,31.877,48.085,3.946,3.791,.539,-.034,.015),
            (6.461,34.151,48.061,3.83,3.725,.511,.018,.015),
            (7.527,36.127,47.975,3.708,3.622,.472,.058,.015),
            (8.471,37.706,47.897,3.586,3.523,.431,.074,.015),
            (9.47,39.202,47.79,3.432,3.401,.36,.081,.013),
            (10.272,40.508,47.71,3.295,3.261,.318,.066,.013),
            (11.282,42.121,47.549,3.128,3.113,.239,.049,.011),
            (11.927,43.406,47.39,3.016,2.995,.171,.038,.011),
            (12.306,44.41,47.234,2.948,2.913,.132,.019,.009),
            (12.572,45.321,47.101,2.886,2.86,.103,.017,.008),
            (12.719,46.104,47.003,2.877,2.856,.079,.018,.007),
            (12.765,46.573,46.951,2.894,2.87,.061,.012,.006),
            (12.78,46.731,46.898,2.895,2.877,.045,.005,.005)]


def hinge_station(k,x,row):
    a,b = row[:2]
    s = 55.67-.043*(x-6.19) if k=="fin" else 45.714
    return list(row)+[(s-a)/(b-a)]


def silk_stations():
    # Folds of the Chatham Dockyard flag, measured forward from the
    # trailing edge of Alpha Golf. Each curve has its own rise and fall.
    return [
        ("Flag",[(0,6.207,7.045),(.725,6.422,7.008),(1.402,6.631,6.997),
        (1.796,6.744,7.121),(2.311,6.702,7.407),(2.744,6.664,7.74),
        (3.123,6.789,7.983),(3.813,7.277,8.159),(4.305,7.566,8.219),
        (4.839,7.753,8.317),(5.608,7.806,8.503),(6.113,7.871,8.696),(6.173,7.878,8.636),
        (6.837,7.977,7.989)]),
        ("Navy",[(0,7.714,8.251),(.76,7.637,8.302),(1.462,7.572,8.433),
        (1.754,7.6,8.534),(1.932,7.611,8.568),(2.021,7.818,8.587),(2.491,8.005,8.619),
        (2.884,8.114,8.593),(3.475,8.176,8.531),(4.43,8.405,8.427)]),
        ("Flag",[(0,8.636,9.788),(.816,8.714,9.776),(1.886,8.867,9.705),
        (2.914,8.898,9.701),(4.247,8.868,9.776),(4.568,8.852,9.795),(4.641,8.851,9.719),
        (5.451,8.856,8.865)])]


def silk_cut(path,f,g,c):
    clipped = []
    for i,(s,z) in enumerate(path):
        a,h = path[i-1]
        v = f*s+g*z+c
        t = f*a+g*h+c
        if (v>0)!=(t>0):
            u = t/(t-v)
            clipped.append((a+(s-a)*u,h+(z-h)*u))
        if v>0:
            clipped.append((s,z))
    return clipped


def silk_strip(b,d,key,path,piece,off=.0032):
    # Split on the true hinge line and at both ends of each rudder.
    # The white tips above and below the two moving panels are fixed.
    f = 1 if piece else -1
    path = silk_cut(path,f,f*.043,-f*(55.67+.043*6.19)-.01)
    if not path:
        return
    if piece==1:
        path = silk_cut(path,0,1,-6.544)
        path = silk_cut(path,0,-1,8.911)
    if piece==2:
        path = silk_cut(path,0,1,-8.962)
    if piece==3:
        path = silk_cut(path,0,-1,6.506)
    if len(path)>2:
        verts = []
        for s,z in path:
            x,y,h = foil("fin",d,z,chord("fin",z,s),1)
            verts.append((x+d*off,y,h))
        polygon(b,key,verts,d>0)


def stream(u,z):
    return section("fin",z)[1]-.012-u*1.041,z


def inlet_shape(s):
    # Chines on the common twin engine box roll into the metal
    # continuation below the aft edge of the wing.
    return profile([(35.226,4.081,6.798,2.217,3.661,.024,.018),
                    (37.214,4.081,6.801,2.217,3.648,.033,.025),
                    (38.605,4.046,6.816,2.129,3.633,.091,.031),
                    (40.559,3.788,6.844,2.083,3.647,.234,.049),
                    (41.997,3.655,6.858,2.079,3.65,.261,.056),
                    (43.159,3.585,6.872,2.073,3.677,.286,.068),
                    (45.081,3.574,6.88,2.086,3.718,.333,.116),
                    (46.842,3.559,6.88,2.109,3.734,.373,.166)],s)


def mouth_lip(d,index,side,v,along=0):
    # Upper lip projects forward. Divider and cheeks end in
    # fine dark strips with a short almost vertical fence at the keel.
    x = (4.105,5.439,6.779)[index]
    t = .018 if index==1 else .026
    z = 2.206+v*1.408
    s = 35.298+(1-v)*1.817+.087*max(0,1-v*6)
    s -= .087*(index==1)*(1-v)
    return (d*(x+side*t),s-MID+along,z)


def throat(d,i,s):
    x1,x2,z1,z2,r,k = inlet_shape(s)
    a = x1+.049 if i==0 else (x2+x1)/2+.02
    c = x2-.049 if i==1 else (x2+x1)/2-.02
    return a,c,z1+.037,z2-.158


def ramp_point(d,i,u,v,rise):
    # u is horizontal, v increases towards the top of the lettering.
    s = 35.505+2.363*(1-v)
    a,c,lo,hi = throat(d,i,s)
    x = a+.013+(c-a-.026)*u
    z = 3.504-.42*(1-v)-rise
    return d*x,s-MID,z


def ramp_type(b,d,i,word,cx,z,w,h,weight):
    font = typecase()
    for n,ch in enumerate(word):
        if ch==" ":
            continue
        for line in font[ch].split():
            path = []
            for j in range(0,len(line),2):
                u = cx+(n+.133+int(line[j],16)*.089-len(word)*.5)*w
                v = z+h*(1-int(line[j+1],16)*.1)
                path.append(ramp_point(d,i,.5+d*(u-.5),v,.003))
            stroke(b,"Flag",path,weight,6)


def exhaust_axes():
    return [(d,i,d*(4.408+1.632*i),2.914-.018*i) for d in (-1,1) for i in (0,1)]


def jet_pipe():
    b = blank()
    # Aft end of each hot section. Visible structure through the
    # nozzle is an external visual estimate, not a section drawing.
    # Match the 96 stations of the inner jet-pipe skin. Cover the
    # annular gap at the guide-vane seat when viewed from the rear.
    turn(b,"Liner",[(-1.042,.531),(-1.022,.522),(-1.021,.072),
                    (-1.034,.072),(-1.034,.522),(-1.047,.531),(-1.042,.531)])
    turn(b,"Trail",[(.085,.639),(-.554,.557),(-.806,.546),(-1.042,.531)])
    turn(b,"Hot",[(.173,.666),(.092,.642),(.078,.632),(-.029,.621)])
    for y,r in ((-.944,.532),(-.578,.552),(-.13,.6),(.048,.626)):
        turn(b,"Steel",[(y+.014,r+.005),(y+.008,r-.008),(y,r-.012),(y-.009,r-.008),(y-.012,r+.005)])
    # Reheat spray bars, flame stabiliser, outer manifold and guide vanes.
    turn(b,"Steel",[(-1.054,.184),(-.704,.172),(-.664,.166),(-.636,.136),(-.623,.081)])
    turn(b,"Lead",[(-.704,.171),(-.689,.173),(-.68,.173),(-.673,.159)])
    turn(b,"Titanium",[(-.644,.129),(-.618,.117),(-.593,.069),(-.588,.013)],80,True)
    turn(b,"Carbon",[(-.468,.417),(-.427,.412),(-.42,.394),(-.436,.383),(-.468,.385)])
    turn(b,"Steel",[(-.473,.404),(-.457,.389),(-.481,.383),(-.539,.4),(-.524,.409)])
    turn(b,"Lead",[(-.468,.417),(-.544,.401),(-.573,.417),(-.583,.409)])
    turn(b,"Rivet",[(-.47,.401),(-.463,.424),(-.443,.426),(-.43,.405)])
    for i in range(56):
        t = tau*i/56
        rows = []
        for u in spacing(0,1,6):
            r = .159+.392*u
            row = []
            for v in spacing(0,1,6):
                a = t-.079*u+.083*v
                row.append((r*cos(a),-.995+.127*v,r*sin(a)))
            rows.append(row)
        surface(b,"Steel",rows,False,True)
        stroke(b,"Lead",[r[-1] for r in rows],.0045,5)
    for i in range(18):
        t = tau*i/18
        p,q = cos(t),sin(t)
        stroke(b,"Lead",[(r*p,y,r*q) for r,y in ((.177,-.704),(.243,-.678),(.387,-.557),(.415,-.502))],.009,12)
        ram(b,"Steel",(.399*p,-.536,.399*q),(.58*p,-.328,.58*q),.013,.015,12)
        if i%3==0:
            ram(b,"Steel",(.154*p,-.763,.154*q),(.57*p,-.751,.57*q),.033,.041,14)
            ram(b,"Steel",(.409*p,-.471,.409*q),(.359*p,-.438,.359*q),.014,.016,12)
        oval(b,"Lead",(.137*p,-.646,.137*q),(.011,.014,.011),10,6)
    for i in range(32):
        a = tau*i/32
        rows = []
        for t in spacing(a+.002,a+tau/32-.002,5):
            rows.append([(r*cos(t),y,r*sin(t)) for r,y in ((.668,.052),(.651,.115),(.649,.233),
                                                  (.641,.246),(.624,.243),(.615,.229),(.603,.022))])
        surface(b,("Hot","Steel","Trail","Hot")[i%4],rows,False,True)
        oval(b,"Lead",(.618*cos(a+.053),.082,.618*sin(a+.053)),(.012,.014,.012),11,6)
    return b


def scoop(t,v,h,off):
    arc = (1.098+.189*(1-v))*t
    r = .727+.048*v-.038*v*v-.013*h+off
    y = .358+.159*t*t+v*(1.517-.47*t*t)
    return (r*sin(arc),y,h*r*cos(arc))


def duct_wall(d,s,z,off=.003):
    a,c,h,t,r,k = inlet_shape(s)
    return (d*(c+off),s-MID,z)


def invert(d,x,s,off=.003):
    a,c,lo,hi,r,k = inlet_shape(s)
    return (d*x,s-MID,lo-off)


def lower_gear(b,width,r):
    w = width*.5
    # Perforated heat shield, twenty-two through bolts, blue rim,
    # six spokes and woven grille across the brake cooling fan.
    rim(b,"Enamel",[(w*u,r*t) for u,t in ((-.92,.867),(-.919,1.082),(-.864,1.119),
          (.753,1.112),(.792,1.119),(.846,1.09),(.854,.99),(.875,.95),(.843,.904))],120)
    rim(b,"Hub",[(w*u,r*t) for u,t in ((.799,.944),(.849,.93),(.853,.9),(.745,.852),
         (.667,.735),(.561,.634),(.513,.56),(.488,.489),(.516,.452),(.669,.433),
         (.699,.414),(.655,.401),(.321,.401))],120)
    rim(b,"Silver",[(w*u,r*t) for u,t in ((.635,.452),(.714,.453),(.75,.417),(.693,.411))],120)
    rim(b,"Silence",[(w*u,r*t) for u,t in ((.615,.415),(.354,.414),(.291,.403),(.291,.01))],96)
    rim(b,"Silver",[(w*u,r*t) for u,t in ((.615,.131),(.709,.144),(.735,.131),(.744,.01))],68)
    rim(b,"Carbon",[(w*u,r*t) for u,t in ((-1.392,.066),(-1.346,.689),(-1.182,.825),(-.789,.917))])
    for j in range(7):
        x = -1.225+j*.058
        rim(b,"Brake",[(w*(x+u),r*t) for u,t in ((0,.742),(.009,.858),(.026,.884),(.04,.788))])
    for i in range(22):
        t = i*tau/22
        x,y = r*.838*sin(t),r*.838*cos(t)
        for p,q,k,mat,n in ((.643,.783,.061,"Steel",24),(.774,.855,.047,"Titanium",6),
                           (.851,.881,.038,"Silver",12),(.878,.892,.024,"Lead",16)):
            stroke(b,mat,[(w*p,x,y),(w*q,x,y)],r*k,n)
    for j in range(12):
        a = j*tau/12+.04
        pt = [(w*.387,t*sin(u),t*cos(u)) for u,t in ((a,r*.058),(a+.275,r*.422),
               (a+.65,r*.422),(a+.297,r*.187))]
        polygon(b,"Lead",pt,True)
        if j%2==0:
            stroke(b,"Hub",[(w*.633,r*t*sin(a),r*t*cos(a)) for t in (.121,.427)],.012,9)
        stroke(b,"Silver",[(w*f,.107*r*sin(a),.107*r*cos(a)) for f in (.704,.749)],.004,7)
    for j in range(-11,12):
        q = j*r*.0358
        span = sqrt((r*.412)**2-q*q)
        stroke(b,"Hub",[(w*.689,-span,q),(w*.689,span,q)],.0014,6)
        stroke(b,"Hub",[(w*.698,q,-span),(w*.698,q,span)],.0014,6)
    for i in (1,2,3,16,17):
        t = i*tau/22
        stroke(b,"Hub",[(w*.861,r*u*sin(t),r*u*cos(t)) for u in (.948,1.055)],.0043,6)


def strut_column(b,x,s,z,bands):
    for (h,r,key),(v,q,k) in zip(bands,bands[1:]):
        ram(b,key,(x,s-MID,z+h),(x,s-MID,z+v),r,q,44)


def bronze_joint(b,pos,width,r,mat="Steel"):
    x,y,z = pos
    for u,v,a,key in ((-1.04,1.04,1,mat),(-1.121,-.95,.821,"Silver"),
                      (.95,1.121,.821,"Silver"),(-1.182,-1.034,.505,"Steel"),
                      (1.034,1.182,.505,"Steel")):
        stroke(b,key,[(x+u*width,y,z),(x+v*width,y,z)],a*r,22)


def flex(b,key,path,r,n=9):
    stroke(b,key,bezier(path,14),r,n)


def wing_at(d,x,s,f,off=0):
    return foil("wing",d,x,chord("wing",x,s),f,off*f)


def root_flow(d,s,f,t):
    # The outer wing skin has little thickness. Blend its underside
    # into the fuselage keel and fair its upper root into the sidewall.
    start = max(0,min(1,(s-17.79)/4.461))
    end = max(0,min(1,(45.207-s)/1.776))
    a = 1.354+.662*start*end
    s0 = wing_at(d,a,s,f)
    if f>0:
        h = s0[2]+.004+.215*start*end
        p = cabin(d,s,h,-.006)
        x = abs(p[0])+(a-abs(p[0]))*t
        z = wing_at(d,x,s,f)[2]
        return d*x,s-MID,z+(h-z)*(1-t)**2.377-.004*t
    h = fus(s)[1]
    p = cabin(d,s,h+.034+.185*(1-start*end),-.0035)
    x = abs(p[0])+(a-abs(p[0]))*t
    return d*x,s-MID,p[2]+(s0[2]-p[2])*t**.87+.16*sin(pi*t)*start*end+.004*t


def crest_font():
    # Hand-drawn outlines. Pair the two edges of each stroke so the
    # bowls remain open after wrapping them onto the fuselage.
    def bar(a,b,c,d,e,f,g,h):
        return [(a,b),(c,d)],[(e,f),(g,h)]
    def stem(s,w=.164,h=1):
        return bar(s,.0,s+w,.0,s,h,s+w,h)
    def bowl(z,h,w,r=0):
        outer = [(.096,z+h),(.331,z+h),(.68*w,z+h),(.789*w,z+h*.924),
                 (.897*w,z+h*.891),(w,z+h*.711),(w,z+h*.512),
                 (w,z+h*.175),(.893*w,z+.006),(.492*w,z),(.389*w,z),(.204,z),(.139,z)]
        inner = [(.153,z+h-.071),(.302,z+h-.071),(.58*w,z+h-.066),(.68*w,z+h*.769),
                 (.81*w,z+h*.669),(w-.171,z+h*.61),(w-.171,z+h*.478),
                 (w-.171,z+h*.18),(.595*w,z+.072),(.456*w,z+.068),(.41*w,z+.068),
                 (.207,z+.068),(.164+r,z+.068)]
        return bezier(outer,11),bezier(inner,11)
    def base(x1,x2,z,h):
        return bar(x1,z,x2,z,x1,z+h,x2,z+h)
    def slant(x1,x2,x3,x4,z=.0,h=1):
        return bar(x1,z,x2,z,x3,h,x4,h)
    crown = [base(0,.205,.975,.025),base(0,.205,0,.022)]
    upper = [stem(.024)]+crown
    snap = [(.443,.477),(.523,.361),(.681,.09),(.801,.028),
            (.83,.001),(.792,-.023),(.682,.0),(.542,.032),(.47,.221),(.311,.449)]
    s_outer = [(.56,.843),(.337,1.021),(.162,.923),(.166,.795),(.179,.601),(.64,.538),(.64,.273),
               (.64,.041),(.314,-.111),(.021,.068)]
    s_inner = [(.56,.956),(.356,1.084),(.003,1.005),(.014,.751),(.023,.495),(.51,.423),(.482,.204),
               (.482,.095),(.24,-.017),(.021,.215)]
    return {
        "I": (.213,upper),
        "B": (.703,[stem(.019),bowl(.451,.549,.625),bowl(0,.526,.691)]),
        "R": (.738,[stem(.024),bowl(.437,.563,.666,.062),
                   (bezier(snap[:4],21),bezier(snap[6:][::-1],21))]),
        "T": (.824,[stem(.337),base(.012,.836,.909,.091)]),
        "S": (.65,[(bezier(s_outer,21),bezier(s_inner,21))]),
        "H": (.817,[stem(.024),stem(.626),base(.168,.653,.475,.093)]),
        "A": (.896,[slant(0,.088,.393,.457),slant(.708,.893,.337,.514),
                   base(.227,.593,.318,.084)]),
        "W": (1.228,[slant(.323,.434,.006,.185),slant(.34,.422,.596,.668),
                   slant(.814,.905,.52,.699),slant(.826,.917,1.139,1.225)]),
        "Y": (.859,[stem(.354,.165,.456),slant(.348,.529,0,.201,.392),
                   slant(.44,.505,.775,.863,.438)]),
        " ": (.235,[]),
    }


def crest_stroke(b,d,origin,pitch,left,right):
    pairs = []
    for j,((a,h),(u,v)) in enumerate(zip(left,right)):
        if j:
            steps = 11 if len(left)==2 else 2
            for t in spacing(0,1,steps)[1:]:
                pairs.append(((w+t*(a-w),m+t*(h-m)),(k+t*(u-k),n+t*(v-n))))
        else:
            pairs.append(((a,h),(u,v)))
        w,m,k,n = a,h,u,v
    rows = []
    for (a,h),(u,v) in pairs:
        row = []
        for f in spacing(0,1,5):
            s = d*(origin+pitch*(a+f*(u-a)))
            z = 5.039+.438*(h+f*(v-h))-.0138*(s-14.436)
            row.append(cabin(d,s,z,.0041))
        rows.append(row)
    # Letter strokes are defined in both directions around the bowls.
    for row,nxt in zip(rows,rows[1:]):
        v = Vector(row[0])
        reverse = (Vector(nxt[0])-v).cross(Vector(row[-1])-v).x*d<0
        surface(b,"Titles",[row,nxt],False,reverse)


def speed_path():
    # Stations from the fold behind and above the cockpit. The
    # highlight turns almost white where the ribbon curls back.
    return [(10.368,5.638,5.664),(10.394,5.551,5.736),
            (10.467,5.439,5.786),(10.623,5.314,5.812),
            (10.784,5.206,5.711),(10.974,5.113,5.581),
            (11.254,5.138,5.399),(11.817,5.184,5.19)]


def body_plate(b,d,key,s,z,w,h,r,off):
    contour = rounded(s,z,w,h,r,r,8,7)
    ring = [cabin(d,u,v,off) for u,v in contour]
    fan_cap(b,key,ring,d<0)


def passenger_entry(b,d,s,z,width,h,style):
    # Opal frames, pressure seal and recessed door handles. Keep
    # the red part of the ribbon visible through the upper field.
    r = min(.178,width*.226)
    edge = []
    for t,off in ((.031,-.002),(.026,.006),(.024,.0095),(.018,.011),
                  (.009,.012),(.006,.011),(.003,.01),(-.002,.009),
                  (-.005,.011),(-.009,.012),(-.012,.011),(-.016,.008)):
        edge.append([cabin(d,x,y,off) for x,y in
                    rounded(s,z,width+2*t,h+2*t,r+t,r+t,13,28)])
    slot = ("body",d)
    surface(b,"Porcelain2",edge[:5],flip=d>0)
    surface(b,"Edge",edge[4:7],flip=d>0)
    surface(b,"Gasket",edge[6:9],flip=d>0)
    surface(b,"White",edge[8:],flip=d>0)
    top = z+h*.5
    base = z-h*.5
    if style=="cargo":
        f = d*s
        k = top-.242
        stroke(b,"Score",[cabin(d,v,base-.041,.004) for v in spacing(s-width*.463,s+width*.463,25)],.0038,6)
        for xx in (s-.252,s+.252):
            body_plate(b,d,"Fairing",xx,k,.053,.057,.023,.0065)
            stroke(b,"Score",[cabin(d,xx+.032*cos(a),k+.032*sin(a),.005) for a in spacing(0,tau,27)[:-1]],.0019,6,True)
        legend(b,"Titles",slot,"TO OPEN",f-.046,k-.115,.092,.013,.196,0,.006)
    else:
        k = top-.309
        f = d*s-.181
        stroke(b,"Score",[cabin(d,v,top-.183,.007) for v in spacing(s-width*.459,s+width*.459,37)],.0026,6)
        legend(b,"Wine",slot,"EXIT",d*s-.038,top-.137,.076,.02,.159,0,.008)
        body_plate(b,d,"Lead",s+d*width*.361,k-.225,.037,.039,.014,.008)
        body_plate(b,d,"Steel",s+d*width*.361,k-.222,.015,.023,.007,.009)
    body_plate(b,d,"Seam",d*f,k,.157,.042,.016,.009)
    body_plate(b,d,"Fairing",d*f,k,.139,.033,.015,.011)
    stroke(b,"Silver",[cabin(d,d*u,k,.014) for u in spacing(f-.057,f+.043,10)],.009,10)
    brush(b,"Wine",slot,[(f+.101*cos(t),k+.101*sin(t)) for t in spacing(3.192,1.639,30)],.011,.0067)
    brush(b,"Wine",slot,[(f-.027,k+.112),(f+.008,k+.1),(f-.027,k+.088)],.009,.0069)
    for j,w in enumerate((.138,.193,.105,.146)):
        brush(b,"Seam",slot,[(f-.069,k-.133-j*.015),(f-.069+w,k-.133-j*.015)],.0038,.0062)


def fascia(x,y,z):
    # Local drafting grid for the flight deck, looking forwards from
    # the centre aisle. 1 unit = 1.75 mm. The panel leans away at the top.
    return ((590-x)*.00175,7.342-MID+(y-114)*.00017+z*.00175,5.346-(y-114)*.00175)


def blanking(b,key,x,y,w,h,z,depth,r=2.3):
    r = min(r,w*.388,h*.388)
    lip = min(1.21,r*.41,depth*.384)
    outline = []
    for offset,u in ((0,z-depth),(0,z-lip),(.232*lip,z-lip*.4),(lip,z)):
        p = rounded(x,y,w-2*offset,h-2*offset,r-offset,r-offset,4)
        outline.append([fascia(a,c,u) for a,c in p])
    surface(b,key,outline,caps=True)


def dial_ring(b,key,x,y,profile0,n=40,cap=False):
    rows = [[fascia(x+r*c,y+r*s,z) for c,s in ring_angles(n)] for z,r in profile0]
    surface(b,key,rows,caps=cap)


def dial_letter(b,key,text,x,y,w,h,z):
    ink = blank()
    legend(ink,key,("plate",1,0),text,0,0,w*.00175,h*.00175,.141,0,.0)
    b0 = len(b[0])
    b[0].extend([fascia(x-w/2+(a+MID)/.00175,y+h*.5-t/.00175,z) for _,a,t in ink[0]])
    b[1].extend([tuple(b0+i for i in row) for row in ink[1]])
    b[2].extend(ink[2])


def dial_face(b,key,coords,z):
    polygon(b,key,[fascia(x,y,z) for x,y in coords],True)


def swivel(b,x,y,z,r,rot):
    dial_ring(b,"Bezel",x,y,[(z-.53,r),(z+1.1,r),(z+2.7,r*.893),(z+7,r*.855)],22,True)
    dial_ring(b,"Panel",x,y,[(z+6.37,r*.91),(z+7.21,r*.89),(z+8,r*.762)],20,True)
    for j in range(11):
        a = j*tau/11
        for t in (a,a+.151):
            p = fascia(x+r*.909*cos(t),y+r*.909*sin(t),z+2.16)
            q = fascia(x+r*.874*cos(t),y+r*.874*sin(t),z+6.73)
            stroke(b,"Silver",[p,q],.00031,5)
    p = fascia(x,y,z+8.1)
    q = fascia(x+r*.717*cos(rot),y+r*.717*sin(rot),z+8.1)
    stroke(b,"Manila",[p,q],.001,6)


def light_window(b,key,x,y,w,h,z):
    blanking(b,"Bezel",x,y,w,h,z+2.04,2.63,.97)
    blanking(b,key,x,y,w*.856,h*.848,z+2.54,.973,.66)


def clamp_head(b,x,y,z):
    dial_ring(b,"Steel",x,y,[(z-.94,1.386),(z+.375,1.33),(z+1,1.03)],10,True)
    dial_face(b,"Gasket",[(x-.861,y-.511),(x-.647,y-.733),(x+.861,y+.511),(x+.647,y+.733)],z+1.14)


def dial_marks(b,x,y,r,z,start,end,count,major,needle,coloured):
    for i in range(count+1):
        angle = start+(end-start)*i/count
        q,h = cos(angle),sin(angle)
        long = i%major==0
        w = .027 if long else .013
        reach = .723 if long else .821
        path = [(x+r*(q*l-s*h),y+r*(h*l+s*q)) for s,l in
                ((-w,reach),(-w,.917),(w,.917),(w,reach))]
        dial_face(b,"Indicator" if coloured and i>count*.84 else "Badge",path,z+.082)
        if long and i<count and r>24:
            dial_letter(b,"Badge",str(int(i/major)%10),x+r*.624*q,y+r*.624*h,.129*r,.16*r,z+.127)
    # Instrument pointer and brass pin. Dial readings are decorative.
    a = start+(end-start)*needle
    q,h = cos(a),sin(a)
    pts = [(x+r*(q*l-s*h),y+r*(h*l+s*q)) for s,l in
           ((-.04,-.21),(-.04,.38),(0,.818),(.04,.38),(.04,-.21))]
    dial_face(b,"Manila",pts,z+.934)
    dial_ring(b,"Bezel",x,y,[(z,r*.108),(z+1.27,r*.098)],16,True)
    dial_ring(b,"Rivet",x,y,[(z+1.24,r*.05),(z+1.54,r*.045)],13,True)


def gauge(b,x,y,r,z,needle,style="round"):
    dial_ring(b,"Bezel",x,y,[(z-.7,r*1.092),(z+.669,r*1.089),(z+1.264,r*1.056)],41,True)
    dial_ring(b,"Titanium",x,y,[(z+1.09,r*1.055),(z+2.165,r*1.043),
               (z+2.532,r),(z+2.352,r*.964),(z+1.623,r*.96)],52)
    z0 = z+1.811
    dial_ring(b,"Dial",x,y,[(z+1.194,r*.985),(z0,r*.985)],48,True)
    if style=="attitude":
        for shift,key in ((0,"Horizon"),(pi,"Blue")):
            path = [(x+r*.916*cos(t),y+r*.916*sin(t)) for t in spacing(shift,shift+pi,31)]
            dial_face(b,key,path,z0+.113)
        for n in range(-4,5):
            length = 1.306 if n==0 else .46 if n%2==0 else .26
            strip = [(x+length*q*r,y+r*(n*.121+h)) for q,h in
                     ((-.5,-.008),(.5,-.008),(.5,.008),(-.5,.008))]
            dial_face(b,"Badge",strip,z0+.276)
        pts = [(x+r*u,y+r*y0) for u,y0 in
               ((-.67,-.026),(-.1,-.026),(0,.047),(.1,-.026),(.67,-.026),
                (.67,.018),(.117,.018),(0,.109),(-.117,.018),(-.67,.018))]
        for i in (0,1,2,3):
            dial_face(b,"Indicator",[pts[j] for j in (i,i+1,8-i,9-i)],z0+.443)
        for j in range(13):
            a = pi*(1+j/12)
            run = [(x+r*q*cos(a+t),y+r*q*sin(a+t)) for t,q in
                   ((-.016,.801),(-.016,.933),(.016,.933),(.016,.801))]
            dial_face(b,"Badge",run,z0+.522)
        return
    small = style=="engine"
    if small:
        dial_marks(b,x,y,r,z0,.687*pi,2.324*pi,30,5,needle,True)
        blanking(b,"Mask",x,y+.182*r,1.146*r,.28*r,z0+.368,.732,.67)
    else:
        dial_marks(b,x,y,r,z0,.571*pi,2.429*pi,50,5,needle,False)
    for sign in (-1,1):
        line = [(x+r*f,y+r*q) for f,q in
                ((.204*sign,-.289),(.324*sign,-.289),(.324*sign,-.235),(.204*sign,-.235))]
        if sign<0:
            line.reverse()
        dial_face(b,"IndicatorGreen",line,z0+.229)


def moulding(b,key,x,s,z,w,l,h,r):
    # Chamfered enclosures in aircraft coordinates for cabin fittings.
    r = min(r,w*.429,h*.429,l*.32)
    rows = []
    for y,f in ((-l*.5,.851),(-l*.5+r*.153,.487),(-l*.5+r*.47,.106),(-l*.5+r,0),
                (l*.5-r,0),(l*.5-r*.47,.106),(l*.5-r*.153,.487),(l*.5,.851)):
        a = r*f
        face = rounded(x,z,w-2*a,h-2*a,r-a,r-a,5)
        rows.append([(u,s-MID+y,v) for u,v in face])
    surface(b,key,rows,caps=True)


def desk_dial(b,x,s,z,r):
    for v,w,radius,m,n in ((0,.013,r,"Mask",31),(.006,.019,r*.842,"Panel",20),
                          (.014,.023,r*.864,"Console",14),(.022,.026,r*.817,"Toggle",23)):
        ram(b,m,(x,s-MID,z+v),(x,s-MID,z+w),radius,radius*.972,n)
    stroke(b,"Manila",[(x,s-MID,z+.026),(x+.713*r,s-.145*r-MID,z+.026)],.00153,7)


# Assembly: fuselage
def fuselage(root):
    b = blank()
    angles = sill_angles()[:-1]+brow_angles()
    tail = spacing(9.693,15.44,68)[1:]+spacing(15.44,42.6,88)[1:]
    tail += spacing(42.6,61.697,160)[1:]+spacing(61.697,62.1,36)[1:]
    for d in (1,-1):
        rows = [[forward_rim(d,t) for t in angles]]
        rows.extend([barrel(d,u,t) for t in angles] for u in spacing(0,1,55)[1:])
        rows.extend([skin(d,s,t) for t in angles] for s in tail)
        surface(b,"Pearl",rows,False,d<0)
        fan_cap(b,"Titanium",rows[-1],d>0)
    finish(root,"fuselage",b)


# Assembly: fairing
def fairing(root):
    group = pivot(root,"nose-jack",HINGE,"nose",(1,0,0),12.5)
    group["sequence"] = [0.0,0.0,.295,0.0,.512,.4,.606,.4,.916,1.0,1.0,1.0]
    b = blank()
    angles = spacing(-pi*.5,CUT,97)[:-1]+[CUT+(pi*.5-CUT)*u**2.47 for u in spacing(0,1,84)]
    for d in (1,-1):
        rows = [[closed_nose(d,u,t) for t in angles] for u in spacing(0,1,112)]
        surface(b,"Radome",rows,False,d<0)
        rim = [[skin(d,p[1]+MID,t,-.003) for p,t in zip(row,angles)]
               for row in rows[57:]]
        surface(b,"Bellows",rim,False,d>0)
        # Thin lip also shades the visor guides under the glazing.
        lip = [[mouth(d,u,r) for u in spacing(0,1,106)] for r in (.0,-.003,-.009,-.018)]
        surface(b,"Gasket",lip,False,d>0)
        # Transverse stiffener at the base of the sliding bay. It stops
        # well short of the glazing, even in the fully stowed position.
        rib = []
        for t in spacing(-1.567,-.132,46):
            x,y,z = skin(d,5.923,t,-.002)
            rib.append([(x*u,y,z) for u in spacing(0,1,26)])
        surface(b,"Liner",rib,False,d>0)
        surface(b,"Bellows",[[(x,y+.019,z) for x,y,z in row] for row in rib],False,d<0)
        ram(b,"Liner",rib[-1][0],(x*.978,y,z),.024,.023,18)
    attach(group,"droop-nose",b)
    pitot = blank()
    table = [(0,0,4.37,.004,.004),(.013,0,4.37,.008,.008),
             (.251,0,4.37,.011,.011),(.37,0,4.37,.013,.013),
             (.438,0,4.37,.024,.024),(.496,0,4.37,.034,.035)]
    pod(pitot,"Titanium",table,44,52)
    attach(group,"air-data-probe",pitot)

# Assembly: outer_screen
def outer_screen(root):
    front = Vector((0,4.362-MID,5.23))
    slide = pivot(nose_member(),"visor-guides",front-Vector(HINGE),"visor",(1,0,0),-3.745,(0,-.817,-.474))
    slide["sequence"] = [0.,0.,.263,1.,1.,1.]
    surround = blank()
    for d in (-1,1):
        # A stiffened shell slides beneath the nose. Close both ends
        # and the outboard edge, leaving the centre seam shared.
        front_skin = [[screen_point(d,h,v) for h in spacing(0,1,67)]
                      for v in spacing(0,1,112)]
        under = [[screen_point(d,h,v,-.006) for h in spacing(0,1,67)]
                 for v in spacing(0,1,112)]
        surface(surround,"Pearl",front_skin,False,d>0)
        surface(surround,"Liner",under,False,d<0)
        for j in (0,-1):
            surface(surround,"Mullion",[front_skin[j],under[j]],False,(d>0)==(j<0))
        surface(surround,"Mullion",[[r[-1] for r in g] for g in [front_skin,under]],False,d<0)
        metal = blank()
        for a in (.0,.35,.709,.976):
            t = 0.11 if a==0 else .202 if a<.7 else .409 if a<.91 else .672
            stroke(metal,"White",[screen_point(d,a,v,.007) for v in spacing(t,.99,49)],.008,8)
        for a,c,lo,hi in [(.0,.35,.234,.934),(.35,.709,.27,.931),(.709,.998,.47,.907)]:
            b = blank()
            # Each seal widens towards the forward end in plan.
            for pad,r,key in [(0,.003,"Mullion"),(.003,.005,"Gasket"),(.009,.007,"Visor")]:
                pane_grid(b,d,key,a,c,lo+pad*.876,hi-pad,r,55,15,.016+pad)
            located(slide,"visor-pane",b,front)
        for i in range(32):
            p = screen_point(d,.978,.406+.58*i/31,.008)
            oval(metal,"Titanium",p,(.003,.009,.006),10,6)
        located(slide,"visor-strips",metal,front)
    located(slide,"visor-fairing",surround,front)

# Assembly: flightdeck
def flightdeck(root):
    for d in (-1,1):
        # Curved white brow and outer cheeks close the gap beneath the
        # retracted visor. The central pillar remains fixed in all poses.
        deck = blank()
        rows = [[fixed_screen(d,u,v) for u in spacing(0,1,30)] for v in spacing(0,1,36)]
        surface(deck,"Pearl",rows,False,d>0)
        # Both strips seat on the first barrel ring, meeting on a common
        # line through the outer corner of the windshield at 0.939 rad.
        brow = brow_angles()
        across = spacing(0,1,17)
        roof = []
        for i,h in enumerate(reversed(brow[BROW_CORNER:])):
            p = fixed_screen(d,i/(len(brow)-1-BROW_CORNER),1)
            q = Vector(forward_rim(d,h))
            roof.append([p.lerp(q,f) for f in across])
        surface(deck,"Pearl",roof,False,d<0)
        cheek = []
        for i,h in enumerate(brow[:BROW_CORNER+1]):
            p = fixed_screen(d,1,i/BROW_CORNER)
            q = Vector(forward_rim(d,h))
            cheek.append([p.lerp(q,f) for f in across])
        surface(deck,"Porcelain",cheek,False,d>0)
        finish(root,"windshield-frame",deck)
        wing = blank()
        for m,f,e in [("Steel",.012,.002),("Gasket",.019,.004),("Tint",.029,.0065)]:
            rows = []
            for v in spacing(.021+f,.982-f,32):
                line = []
                for u in spacing(.029+f,.979-f,39):
                    line.append(fixed_screen(d,u,v,e))
                rows.append(line)
            surface(wing,m,rows,False,d>0)
        # Rear quarter and the rhomboid opening immediately forward.
        for end in (0,1):
            for k,h,t in [("Steel",.007,.003),("Gasket",.031,.005),("Glass",.062,.008)]:
                side_quarter(wing,d,k,h,1-h,t,end)
        finish(root,"windshield",wing)
    b = blank()
    for d in (-1,1):
        # A stiff sealed bulkhead behind the visor, white telescoping
        # sleeve below the two fixed front panes.
        path = spacing(-pi/2,CUT,111)
        arc = spacing(-.115,1,71)
        surface(b,"Porcelain",[[screen_rail(d,t,f) for t in path]
                               for f in arc],False,d>0)
        for f in (.05,.28,.56,.871):
            stroke(b,"Score",[screen_rail(d,t,f) for t in path[14:]],.004,7)
        q = fixed_screen(d,1,0)
        last = [Vector(forward_rim(d,CUT)),screen_rail(d,CUT,0),screen_rail(d,CUT,1)]
        for i in range(2):
            polygon(b,"Porcelain",[q,last[i],last[i+1]],d<0)
        ledge = []
        for u in spacing(0,1,47):
            p = fixed_screen(d,u,0)
            k = Vector((.907*d*u,6.83+.002*u-MID,5.265-.099*u*u))
            h = Vector((.754*d*u,6.984-MID,4.371-.154*u*u))
            ledge.append([p,k,h])
        surface(b,"Cabin",ledge,False,d<0)
        stroke(b,"Silver",[fixed_screen(d,u,0) for u in spacing(0,1,31)],.009,10)
    finish(root,"nose-socket",b)

# Assembly: fairing_details
def fairing_details(root):
    group = nose_member()
    sills = blank()
    for d in (1,-1):
        # Edges of the aperture are skinned on both faces, with a
        # recessed narrow rail that remains visible below the visor.
        line = []
        for u in spacing(.003,.814,131):
            x,y,z = mouth(d,u)
            t = CUT+(pi/2-CUT)*(1-u)**2.47
            line.append([skin(d,y+MID,t-h,-r) for r,h in [
                (.004,.007),(.008,.012),(.014,.022),(.014,.028),
                (.008,.047),(.009,.084),(.007,.119),(.005,.172)]])
        surface(sills,"Liner",line,False,d>0)
        stroke(sills,"Lead",[row[2] for row in line],.0036,9)
        stroke(sills,"Silver",[row[4] for row in line],.0046,9)
    attach(group,"aperture-rails",sills)
    b = blank()
    for d in (-1,1):
        # Lightning diverters and the small radome static pressure ports.
        for a in (.125,-.643,-1.299):
            stroke(b,"Cloud",[skin(d,s,a,.001) for s in spacing(.628,3.42,67)],.00195,7)
        for s,k in [(3.528,-.056),(6.147,.193),(6.21,.2)]:
            p = Vector(skin(d,s,k,.002))
            oval(b,"Gasket",p,(.006,.047 if s<4 else .021,.022 if s<4 else .016),20,9)
            oval(b,"Steel",p+Vector((.006*d,0,0)),(.004,.012,.012),15,8)
        line = [skin(d,3.415+.076*sin(t),t,.002) for t in spacing(-pi/2,pi/2,134)]
        stroke(b,"Score",line,.0034,7)
        for i in range(37):
            t = -1.512+3.034*i/36
            p = skin(d,3.441+.076*sin(t),t,.003)
            oval(b,"Edge",p,(.004,.006,.005),8,5)
        for s,k in ((5.67,-.655),(5.941,-.584)):
            ring = [skin(d,s+.123*cos(t),k+.052*sin(t),.0018) for t in spacing(0,2*pi,38)[:-1]]
            stroke(b,"Edge",ring,.0025,7,True)
        for a in (.18,.34):
            line = [skin(d,s,a-.247,.003) for s in spacing(4.517,5.793,57)]
            stroke(b,"Porcelain",line,.0038,8)
    attach(group,"radome-access",b)
    casing = blank()
    for d in (-1,1):
        # A two-sided sliding guide behind the cheek fairing.
        # Lining of the fixed hull returning from the annular track
        # towards the flight-deck pressure wall. Seen through the gap
        # between the movable visor and nose at steep viewing angles.
        interior = []
        for w in spacing(0,1,44):
            row = []
            for t in spacing(-pi/2,CUT,108):
                s = divide(t)
                row.append(skin(d,s+(7.496-s)*w,t,-.036))
            interior.append(row)
        surface(casing,"Inside",interior,False,d>0)
        guide_lip(casing,d)
        # Inward return just under the white exterior of the track.
        bands = []
        for f in spacing(.0,1,65):
            row = []
            for t in spacing(-pi/2,CUT,81):
                p = screen_rail(d,t,f)
                row.append(p-Vector((.011*d*cos(t)*f,0,.011*sin(t)*f)))
            bands.append(row)
        surface(casing,"Bellows",bands,False,d<0)
        q = fixed_screen(d,1,0)
        last = [Vector(forward_rim(d,CUT)),screen_rail(d,CUT,0),screen_rail(d,CUT,1)]
        for i in range(2):
            polygon(casing,"Gasket",[q,last[i],last[i+1]],d>0)
        row = [q,Vector((.907*d,6.832-MID,5.166)),Vector((.754*d,6.984-MID,4.217))]
        inside = []
        for i,t in enumerate((CUT,.29,-.382)):
            inside.append([row[i].lerp(screen_rail(d,t,.941),f) for f in spacing(0,1,17)])
        surface(casing,"Bellows",inside,False,d>0)
        # Side of the fixed visor pocket. The fairing rotates past this
        # scuff strip at the lower detent, exposing its sector-shaped wall.
        arc = []
        for f in spacing(.0,1,41):
            low = screen_rail(d,CUT,f)
            high = low+Vector((-.006*d*f,.008*f,.017+.29*f))
            arc.append([low.lerp(high,t) for t in spacing(0,1,17)])
        surface(casing,"Porcelain",arc,False,d>0)
        inside = [[p-Vector((.012*d,0,.003)) for p in row] for row in arc]
        surface(casing,"Inside",inside,False,d<0)
        surface(casing,"Gasket",[[a[-1],c[-1]] for a,c in zip(arc,inside)],False,d>0)
        stroke(casing,"Titanium",[row[-2] for row in arc],.0034,9)
        # The edge curls forward inside the moving lip. The lower
        # end tapers into the sleeve without obstructing the guides.
        wings = []
        for u in spacing(0,1,34):
            row = []
            for t in spacing(-.162,CUT,58):
                p = screen_rail(d,t,1)
                k = (t+.162)/(CUT+.162)
                end = Vector((.942*d,6.194+.045*k-MID,p.z-.052-.274*k**2))
                row.append(p.lerp(end,u))
            a = row[-1]
            h = arc[-1][-1].lerp(end,u)
            h.z = arc[-1][-1].z-.605*u**3.52
            row.extend([a.lerp(h,f) for f in spacing(0,1,17)[1:]])
            for i,p in enumerate(row):
                v = max(0,min(1,(p.z-4.988)/.432))
                taper = .116*v**1.29*max(0,min(1,(6.775-(p.y+MID))/.604))
                row[i] = p-Vector((d*taper,0,0))
            wings.append(row)
        surface(casing,"Porcelain",wings,False,d>0)
        inners = [[p-Vector((.012*d,0,.003)) for p in row] for row in wings]
        surface(casing,"Inside",inners,False,d<0)
        surface(casing,"Gasket",[[a[-1],c[-1]] for a,c in zip(wings,inners)],False,d>0)
        surface(casing,"Liner",[wings[-1],inners[-1]],False,d>0)
    finish(root,"guide-backing",casing)

# Assembly: chines
def chines(root):
    for d in (-1,1):
        c = blank()
        # Slim nose strake just below the rear cockpit light.
        rows = []
        for t in spacing(0,1,81):
            s = 7.489+2.237*t
            z = 4.764-.064*t-.035*sin(t*pi)
            width = .008+.279*(sin(pi*t)**.773)*(.57+.78*t)
            rise = .003+.036*(sin(pi*t)**.536)
            x,y,_ = cabin(d,s,z,-.016)
            rows.append([(x+d*width*(a+1)/2,y+.021*a,z+rise*b-.038*(a+1)*width)
                         for a,b in ring_angles(36)])
        surface(c,"Porcelain",rows,True,d<0,True)
        for k in (.032,.968):
            pts = []
            for j in spacing(k,.5,18):
                p = 7.49+2.236*j
                pts.append(cabin(d,p,4.76-.064*j-.038*sin(pi*j)-.038*sin(pi*j)**.536,.003))
            stroke(c,"Edge",pts,.0039,7)
        # Roll the recess and glass back to the cheek, keeping the lens
        # seated in its gasket when sighting down the side of the nose.
        surround = None
        for scale,depth,mat in [(1,-.004,"Steel"),(1,.003,"Steel"),(.893,.009,"Liner"),(.738,.014,"Lamp")]:
            line = rounded(7.351,4.23,.274*scale,.191*scale,.083*scale,.081*scale,8,6)
            rim = [cabin(d,y,h,depth) for y,h in line]
            if surround:
                surface(c,mat,[surround,rim],flip=d>0)
            if depth>0:
                bin_panel(c,d,mat,line,depth)
            surround = rim
        for s,z in ((7.144,4.078),(8.21,4.292),(10.122,4.144)):
            seam_line(c,d,"Score",rounded(s,z,.136,.097,.037,.027,7,3),.0025,.003)
        for s,z,w,h in [(11.39,4.303,.123,.128),(12.51,4.214,.367,.204),(13.43,4.211,.572,.211)]:
            for scale,depth,mat in [(1,.004,"Score"),(.832,.008,"Steel"),(.71,.01,"Mouth")]:
                p = rounded(s,z,w*scale,h*scale,w*.41*scale,h*.44*scale,9,3)
                bin_panel(c,d,mat,p,depth)
            if w>.2:
                for j in (-1,0,1):
                    seam_line(c,d,"Dark",[(s+w*f,z+j*h*.157) for f in spacing(-.304,.304,6)],.006,.015,False)
        finish(root,"cheek-strake",c)


# Assembly: windows
def windows(root):
    # G-BOAG in 2003. Eighteen lights ahead of the mid-cabin pair
    # of doors, then 26. The spacing opens up aft of the wing break.
    group = link(root,"pressure-lights")
    for d in (-1,1):
        slots = [16.284+.544*i for i in range(18)]
        slots.extend([29.439+.552*i+.051*max(0,i-17) for i in range(26)])
        b = blank()
        for i,s in enumerate(slots):
            z = 5.852-.0138*(s-14.436)
            band = []
            for f,r in ((1.29,-.002),(1.265,.003),(1.239,.005),(1.191,.0065),
                        (1.135,.007),(1.091,.006),(1.027,.0045),(1,.004),
                        (.859,.005),(.617,.006),(.341,.0068),(.117,.007)):
                path = rounded(s,z,.103*f,.156*f,.051*f,.055*f,10,5)
                band.append([cabin(d,u,h,r) for u,h in path])
            surface(b,"Score",band[:3],flip=d>0)
            surface(b,"Pearl",band[2:6],flip=d>0)
            surface(b,"Gasket",band[5:8],flip=d>0)
            mat = "Sheer" if i in (4,17,32) else "Window"
            surface(b,mat,band[7:],flip=d>0)
            fan_cap(b,mat,band[-1],d<0)
            if i in (17,43):
                finish(group,"cabin-window-band",b)
                b = blank()

# Assembly: delta
def delta(root):
    for d in (-1,1):
        tip = spacing(12.326,12.732,39)[:-1]+spacing(12.732,12.78,25)
        run = [(1.259,1.414,12),(1.414,3.438,42),(3.438,6.929,61),
               (6.929,9.46,47),(9.46,12.326,65)]
        for index,(x,a,n) in enumerate(run):
            cut = "fixed" if index in (1,3,4) else "full"
            wing_piece(root,"ogival-wing","wing",d,spacing(x,a,n),cut,
                       ("Pearl","Porcelain2","Porcelain"))
        wing_piece(root,"position-tip","wing",d,tip,"full",
                   ("Pearl","White","Porcelain"))


# Assembly: controls
def controls(root):
    for d in (-1,1):
        # Six elevons. The inboard pair act together in pitch and
        # the two pairs beyond the Olympus ducts also provide roll.
        for a,b,t,key in ((1.441,3.415,-8.83,"elevator"),
                          (6.954,9.439,-7.19+2*d,"aileron"),
                          (9.48,12.298,-4.24+3*d,"aileron")):
            wing_piece(root,"elevon","wing",d,spacing(a,b,44),"control",
                       ("Porcelain","Titanium","Porcelain2"),
                       (key,d*t,(0,.032,0)))


# Assembly: tail
def tail(root):
    for a,b,n,kind in ((5.903,6.511,26,"full"),(6.511,11.261,103,"fixed"),
                       (11.261,11.4,22,"full")):
        wing_piece(root,"stabiliser","fin",1,spacing(a,b,n),kind,
                   ("Pearl","Porcelain2","Pearl"))
    for a,b,t in ((6.538,8.917,8.2),(8.956,11.237,8.57)):
        wing_piece(root,"split-rudder","fin",1,spacing(a,b,45),"control",
                   ("Pearl","Porcelain2","Pearl"),("rudder",t,(0,.023,0)))

# Assembly: chatham
def chatham(root):
    moving = [o for o in scene.objects if o.get("motion")=="rudder"]
    if moving[0].location.z>moving[1].location.z:
        moving.reverse()
    fin = blank()
    for piece in (0,1,2,3):
        b = blank() if piece in (1,2) else fin
        for key,table in silk_stations():
            strips = []
            for u in spacing(0,table[-1][0],142):
                a,h = profile(table,u)
                strips.append([stream(u,z) for z in spacing(a,h,11)])
            for i,line in enumerate(strips[1:]):
                last = strips[i]
                for j in range(1,len(line)):
                    path = [last[j-1],line[j-1],line[j],last[j]]
                    for d in (-1,1):
                        silk_strip(b,d,key,path,piece)
            if piece>0:
                # Fading chequers on the ends of the ribbons.
                for j in range(28):
                    u = .019+.034*j
                    r = .0131*(1-u)
                    a,h = profile(table,u)
                    for i in range(int((h-a-.038)/.034)):
                        z = a+.02+i*.034+.017*(j%2)
                        path = [stream(u-r,z),stream(u,z-r),stream(u+r,z),stream(u,z+r)]
                        for d in (-1,1):
                            silk_strip(b,d,"Porcelain",path,piece,.0047)
        if piece in (1,2):
            attach(moving[piece-1],"flag-on-rudder",b)
    finish(root,"flag-on-fin",fin)

# Assembly: fin_attachments
def fin_attachments(root):
    b = blank()
    control = blank()
    parent = next(o for o in scene.objects if o.get("motion")=="rudder" and o.location.z>8.93)
    for d in (-1,1):
        # Rudder actuator fairings in the red ribbon. Discontinuous
        # at the break so the trailing tips can turn with the rudder.
        for l,r,v in ((52.385,55.481,b),(55.612,56.998,control)):
            rows = []
            for s in spacing(l,r,59):
                h = 9.189+.017*(s-53.68)
                f = sin((s-52.379)*pi/4.626)**.77
                row = []
                for a in spacing(-pi/2,pi/2,28):
                    z = h+.12*f*sin(a)
                    u = chord("fin",z,s)
                    row.append(foil("fin",d,z,u,1,-.004+.13*f*cos(a)))
                rows.append(row)
            surface(v,"Flag",rows,False,d<0)
            polygon(v,"Cranberry",rows[0],d<0)
            polygon(v,"Cranberry",rows[-1],d>0)
        rows = []
        for s in spacing(54.095,55.277,30):
            row = []
            f = sin((s-54.077)/1.249*pi)**.695
            for a in spacing(-pi/2,pi/2,25):
                z = 10.983-.163*(s-54.23)+.075*f*sin(a)
                row.append(foil("fin",d,z,chord("fin",z,s),1,-.002+.106*f*cos(a)))
            rows.append(row)
        surface(b,"Fairing",rows,False,d<0)
        polygon(b,"Titanium",rows[0],d<0)
        polygon(b,"Lead",rows[-1],d>0)
        legend(b,"Titles",("body",d),"G-BOAG",d*52.537-.869,4.536,1.738,.247,.155,.0,.0044)
        for s in (48.121,54.9,57.447,60.677):
            stroke(b,"Score",[skin(d,s,t,.001) for t in spacing(-pi*.5,pi*.5,138)],.0035,6)
        for s in (48.224,52.14):
            run = []
            for z in spacing(6.5 if s<50 else 6.37,7.072 if s<50 else 9.922,61):
                run.append(foil("fin",d,z,chord("fin",z,s),1,.0016))
            stroke(b,"Score",run,.0033,8)
        oval(b,"Steel",(d*.063,61.847-MID,5.596),(.039,.124,.063),38,18)
        oval(b,"NavRed",(d*.076,61.897-MID,5.6),(.035,.069,.048),38,19)
        oval(b,"Lamp",(d*.011,62.066-MID,5.6),(.017,.03,.021),33,16)
    attach(parent,"rudder-fairing",control)
    finish(root,"fin-trim",b)

# Assembly: intakes
def intakes(root):
    for d in (-1,1):
        trunk = blank()
        for start,end,key,n in ((37.208,39.631,"Porcelain",32),(39.631,43.117,"Porcelain2",44),
                                  (43.117,43.889,"Lead",14),(43.889,46.838,"Trail",47)):
            rows = []
            for s in spacing(start,end,n):
                a,c,h,z,r,k = inlet_shape(s)
                ring = []
                for x,v in rounded((a+c)*.5,(h+z)*.5,c-a,z-h,r,r,16,10):
                    if v>z-r:
                        v = z+(v-z)*k/r
                    ring.append((d*x,s-MID,v))
                rows.append(ring)
            surface(trunk,key,rows,flip=d<0)
            stroke(trunk,"Seam",rows[-1],.007,8,True)
        for j in (0,1,2):
            rows = []
            for v in spacing(0,1,50):
                lo,hi = mouth_lip(d,j,-1,v),mouth_lip(d,j,1,v)
                y = 37.448-MID
                rows.append([(lo[0],y,lo[2]),lo,hi,(hi[0],y,hi[2])])
            # The mouths share a solid centre splitter. Wind each lip
            # towards the air path and close its return inside the duct.
            for k in (0,1,2,3):
                surface(trunk,"Edge" if k==1 else "Porcelain",
                        [[r[k],r[(k+1)%4]] for r in rows],False,d>0)
            polygon(trunk,"Steel",rows[0],d>0)
            polygon(trunk,"Steel",rows[-1],d<0)
            for face in (-1,1):
                if (j==0 and face<0) or (j==2 and face>0):
                    continue
                edge = [[mouth_lip(d,j,face*1.046,v,a) for a in (0,.065)]
                        for v in spacing(0,.976,36)]
                surface(trunk,"Gasket",edge,False,d*face>0)
                stroke(trunk,"Titanium",[r[0] for r in edge],.008,8)
        for i in (0,1):
            a0,c0,lo0,hi0 = throat(d,i,37.232)
            rows = []
            for s in spacing(37.208,40.976,48):
                a,c,h,z = throat(d,i,s)
                radius = max(.023,inlet_shape(s)[4]-.026)
                ring = rounded((a+c)*.5,(h+z)*.5,c-a,z-h,radius,radius,11,6)
                rows.append([(d*x,s-MID,t) for x,t in ring])
            surface(trunk,"Liner",rows,flip=d>0)
            polygon(trunk,"Mouth",rows[-1],d<0)
            surface(trunk,"Steel",[rows[0],[(x*.9999,y+.022,z-.012) for x,y,z in rows[0]]],flip=d<0)
            surface(trunk,"Porcelain",[
                [(d*u,37.208-MID,v) for u in spacing(a0-.032,c0+.026,32)]
                for v in (lo0-.049,lo0+.008)],False,d>0)
            cap = [[(d*u,s-MID,h) for u in spacing(a0-.01,c0+.01,22)]
                   for s,h in ((35.253,3.611),(35.29,3.51),(35.364,3.487),
                               (35.495,3.487),(35.506,3.602),(37.533,3.66))]
            # The top return is visible at the parting line beneath the
            # wing. Roll it down to the same forward lip on both intakes.
            for s,h in ((37.533,3.671),(35.496,3.631),(35.278,3.623),(35.256,3.619)):
                cap.append([(d*u,s-MID,h) for u in spacing(a0-.01,c0+.01,22)])
            surface(trunk,"Gasket",cap+[cap[0]],False,d<0)
            for j in (0,-1):
                polygon(trunk,"Gasket",[row[j] for row in cap],(j==0)==(d>0))
            stroke(trunk,"Titanium",cap[1],.0085,9)
        finish(root,"intake",trunk)


# Assembly: ramps
def ramps(root):
    for d in (-1,1):
        for i in (0,1):
            b = blank()
            path = [[ramp_point(d,i,u,v,0) for u in spacing(0,1,32)] for v in spacing(0,1,60)]
            surface(b,"Fairing",path,False,d>0)
            for v in (0,.744,.857,.951):
                stroke(b,"Score",[ramp_point(d,i,u,v,0) for u in spacing(0,1,54)],.0045,7)
            for u in (.016,.977):
                stroke(b,"Score",[ramp_point(d,i,u,v,0) for v in spacing(0,.934,36)],.0041,7)
            for u in (.229,.771):
                c = [ramp_point(d,i,u+.043*cos(t),.121+.021*sin(t),0)
                     for t in spacing(0,tau,42)[:-1]]
                stroke(b,"Rivet",c,.0037,6,True)
            for v in (.751,.847):
                for k in range(35):
                    p = ramp_point(d,i,.024+k*.028,v,0)
                    oval(b,"Rivet",p,(.006,.006,.0045),10,4)
            ramp_type(b,d,i,"DANGER",.5,.605,.096,.08,.0147)
            ramp_type(b,d,i,"DO NOT USE FOR",.5,.469,.045,.041,.006)
            ramp_type(b,d,i,"ACCESS WHEN",.5,.394,.045,.041,.006)
            ramp_type(b,d,i,"HYDRAULIC POWER IS ON",.5,.319,.042,.04,.0056)
            finish(root,"intake-ramp",b)

# Assembly: pipes
def pipes(root):
    core = jet_pipe()
    seed = None
    for d,i,x,z in exhaust_axes():
        origin = (x,46.838-MID,z)
        if not seed:
            seed = finish(root,"olympus-exit",core,origin)
        else:
            link(root,"olympus-exit",seed.data,origin)
        b = blank()
        left = (3.559,5.225)[i]
        right = (5.225,6.88)[i]
        ring = []
        # Match the perimeter, including the bottom corner radius,
        # then turn each opening separately into the jet pipe.
        for j,(vx,vy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            r = .373 if vy<0 else .166
            if (i==0 and vx>0) or (i==1 and vx<0):
                r = .002
            for a in spacing(pi*.5*j,pi*.5*(j+1),24):
                u = (right if vx>0 else left)-r*vx+r*cos(a)
                w = (3.734 if vy>0 else 2.109)-r*vy+r*sin(a)
                ring.append((u-abs(x),w-z))
            for t in spacing(.047,.96,13):
                if vx==vy:
                    rr = (.002 if (i==0)==(vx<0) else r)
                    u = (right-r if vx>0 else left+r)*(1-t)+(left+rr if vx>0 else right-rr)*t
                    w = 3.734 if vy>0 else 2.109
                else:
                    rr = (.002 if r<.01 else .373 if vy>0 else .166)
                    w = (3.734-r if vy>0 else 2.109+r)*(1-t)+(2.109+rr if vy>0 else 3.734-rr)*t
                    u = left if vx<0 else right
                ring.append((u-abs(x),w-z))
        warp = []
        for f in spacing(0,1,18):
            row = []
            for a,c in ring:
                r = sqrt(a*a+c*c)
                alpha = 1-f+f*.644/r
                row.append((d*alpha*a,.142*sin(pi*f*.69),alpha*c))
            warp.append(row)
        surface(b,"Trail",warp,flip=d<0)
        for side in (-1,1):
            rows = []
            for t in spacing(-.8,.8,60):
                a = side*(.803-.033*t*t)
                h = .6*t
                row = []
                for f in spacing(0,1,34):
                    row.append((a-.009*f*side,.055+(1.532-.502*t*t)*f,h*(1-.363*f)))
                rows.append(row)
            surface(b,"Hot",rows,False,side>0)
            surface(b,"Trail",[[(a-side*.014,y,h) for a,y,h in row] for row in rows],False,side<0)
            stroke(b,"Lead",[r[-1] for r in rows],.012,8)
            for r in (rows[0],rows[-1]):
                stroke(b,"Trail",r,.011,10)
        finish(root,"primary-nozzle",b,origin)


# Assembly: buckets
def buckets(root):
    # Separate upper and lower buckets, set for a partial change
    # of nozzle area only. Full reverse is not part of the demonstration.
    seeds = {}
    for d,i,x,z in exhaust_axes():
        for h in (-1,1):
            arm = pivot(root,"clamshell-axis",(x,46.838-MID,z),"nozzle",(1,0,0),-9*h)
            if h in seeds:
                link(arm,"secondary-nozzle",seeds[h])
                continue
            b = blank()
            rows = []
            for t in spacing(-1,1,86):
                span = [(u,.022) for u in spacing(0,.988,42)]
                span += [(.996,.021),(1,.017),(1,.012),(.998,.006),(.992,.002)]
                span.extend([(u,0) for u in spacing(.977,0,36)])
                rows.append([scoop(t,v,h,r) for v,r in span])
            surface(b,"Trail",rows,flip=h<0,caps=True)
            for j in range(86):
                for k in range(85):
                    if 42<=k<47:
                        b[2][j*85+k] = "Lead"
                    if 47<=k<84:
                        b[2][j*85+k] = "Carbon"
            for u in (.089,.184,.912):
                stroke(b,"Steel",[scoop(t,u,h,.022) for t in spacing(-1,1,90)],.005,6)
            for t in spacing(-.945,.945,22):
                stroke(b,"Carbon",[scoop(t,u,h,-.001) for u in spacing(.142,.941,28)],.0085,8)
                for v in (.085,.941):
                    oval(b,"Rivet",scoop(t,v,h,.022),(.012,.012,.012),12,6)
            for t in (-.904,.904):
                stroke(b,"Lead",[scoop(t,u,h,.024) for u in spacing(.021,.97,40)],.011,8)
            seeds[h] = finish(arm,"secondary-nozzle",b).data

# Assembly: fairing_panels
def fairing_panels(root):
    # Vents, hinges, heat-stained access plates and fasteners
    # on the outer and lower faces of the nacelles.
    b = blank()
    for d in (-1,1):
        for s,h,w,t in ((38.994,2.697,1.024,.459),(41.327,3.184,.452,.301),
                       (42.13,2.712,.733,.396),(44.676,2.744,.456,.329)):
            outline = rounded(s,h,w,t,.036,.032,9,6)
            stroke(b,"Steel",[duct_wall(d,u,z,.002) for u,z in outline],.0065,7,True)
        for w,z,rise,mat in ((.919,.366,.003,"Steel"),(.864,.311,.0048,"Ink")):
            rows = [[duct_wall(d,s,h,rise) for h in spacing(2.689-z/2,2.689+z/2,6)]
                    for s in spacing(38.994-w/2,38.994+w/2,33)]
            surface(b,mat,rows,False,d<0)
        for p in range(6):
            z = 2.558+p*.052
            rows = [[duct_wall(d,u,z+v,r) for v,r in ((0,.006),(.024,.016),(.044,.007))]
                    for u in spacing(38.586,39.396,30)]
            surface(b,"Steel",rows,False,d<0)
        for u in (38.467,39.519):
            for h in spacing(2.498,2.891,8):
                oval(b,"Rivet",duct_wall(d,u,h),(.005,.011,.011),11,6)
        for x in (4.78,6.124):
            for s,w,h in ((38.217,1.122,1.425),(39.946,1.111,1.332),
                          (41.858,1.147,1.384),(43.317,1.197,1.192),(45.295,1.335,2.034)):
                shape = rounded(x,s,w,h,.056,.049,10,10)
                stroke(b,"Seam",[invert(d,q,r,.001) for q,r in shape],.005,6,True)
                for xx in (x-w*.46,x+w*.46):
                    for v in spacing(s-h*.439,s+h*.439,9):
                        oval(b,"Lead",invert(d,xx,v),(.009,.009,.0047),9,5)
                if s>41:
                    continue
                rows = [[invert(d,t,v) for t in spacing(x-.448,x+.448,19)]
                        for v in spacing(s-.327,s+.327,30)]
                surface(b,"Liner",rows,False,d<0)
                for v in spacing(s-.312,s+.307,13):
                    rows = [[invert(d,t,m+v,r) for m,r in ((-.021,.005),(0,.019),(.016,.014))]
                             for t in spacing(x-.431,x+.431,20)]
                    surface(b,"Titanium",rows,False,d>0)
        for s in (39.914,41.443,42.815,44.123,45.551,46.432):
            a,c,lo,hi,r,k = inlet_shape(s)
            stroke(b,"Lead",[duct_wall(d,s,h,0) for h in spacing(lo+r,hi-k,26)],.006,7)
            path = [invert(d,x,s,.001) for x in spacing(a+r,c-r,48)]
            stroke(b,"Lead",path,.005,7)
        for x in (3.552,6.876):
            side = -1 if x<4 else 1
            rows = []
            for u in spacing(0,1,49):
                s = 44.77+3.309*u
                z = foil("wing",d,x,chord("wing",x,s),1)[2]
                f = sin(pi*u*.842)**1.514
                rows.append([(d*(x+side*t*f),s-MID,z+h*f-.011) for t,h in ((-.016,0),(.027,.201),(.048,.216),(.053,.2),(.012,0))])
            surface(b,"Titanium",rows[1:],False,d*side>0)
            polygon(b,"Titanium",rows[-1],d*side<0)
    finish(root,"nacelle-hardware",b)

# Assembly: wheels
def wheels(root):
    # Reference wheelbase 18.19 m, main track 7.72 m. Wheel centres
    # measure the midpoints of the bogies, not the outside of the tires.
    for style,width,r,bore,h,grooves in (
            ("main-wheel",.40005,.5969,.2794,.541,4),
            ("nose-wheel",.27305,.3937,.1778,.357,4),
            ("tail-skid",.116,.166,.087,.166,2)):
        b = blank()
        tyre(b,width,r,bore,h,grooves)
        if style=="main-wheel":
            lower_gear(b,width,bore)
            points = [(3.86*d+e*.338,37.392+q*.818,h,e)
                      for d in (-1,1) for q in (-1,1) for e in (-1,1)]
        else:
            casting(b,width,bore,11 if style=="nose-wheel" else 8,False)
            if style=="nose-wheel":
                points = [(e*.213,19.202,h,e) for e in (-1,1)]
            else:
                points = [(e*.115,56.493,3.827,e) for e in (-1,1)]
        seed = None
        for x,s,z,d in points:
            if not seed:
                o = finish(root,style,b,(x,s-MID,z))
                seed = o.data
            else:
                o = link(root,style,seed,(x,s-MID,z))
            if d<0:
                o.rotation_euler[2] = pi

# Assembly: forward_truck
def forward_truck(root):
    b = blank()
    s = 19.202
    y = s-MID
    bronze_joint(b,(0,y,.357),.244,.092)
    strut_column(b,0,s,0,[(.322,.093,"Hub"),(.474,.113,"Steel"),(.716,.114,"Hub"),
                (.77,.129,"Silver"),(.786,.128,"Chrome"),(.942,.117,"Steel"),
                (.986,.149,"Titanium"),(1.112,.165,"Hub"),(1.147,.135,"Silver"),
                (1.181,.14,"Titanium"),(1.339,.141,"Hub"),(1.433,.126,"Titanium"),
                (1.895,.119,"Steel"),(1.972,.143,"Silver"),(2.112,.129,"Hub"),
                (2.432,.116,"Titanium"),(3.198,.099,"Hub"),(3.568,.115,"Hub")])
    for z,r,mat in ((.47,.122,"Silver"),(.741,.133,"Steel"),(.816,.124,"Saffron"),
                   (.887,.122,"Saffron"),(.925,.13,"Lead"),(1.102,.176,"Silver"),
                   (1.259,.151,"Saffron"),(1.337,.145,"Lead"),(1.504,.136,"Hub"),
                   (1.626,.135,"Hub"),(1.718,.138,"Hub"),(1.858,.129,"Silver"),
                   (2.374,.124,"Lead"),(2.548,.128,"Titanium"),
                   (2.896,.122,"Steel"),(3.246,.119,"Lead")):
        ram(b,mat,(0,y,z-.014),(0,y,z+.014),r,r,38)
    bronze_joint(b,(0,y+.012,1.232),.378,.077,"Hub")
    bronze_joint(b,(0,y+.009,2.037),.188,.122,"Titanium")
    for d in (-1,1):
        # Paired links with scissors, counter-rotating steering rams
        # and thin spray guards around the exposed nose wheels.
        ram(b,"Hub",(.129*d,y-.029,2.021),(.412*d,y-.53,3.584),.063,.076,26)
        ram(b,"Steel",(.171*d,y-.079,2.273),(.209*d,y-.169,2.413),.071,.069,25)
        ram(b,"Lead",(.146*d,y+.026,1.204),(.123*d,y+.321,1.233),.041,.038,18)
        stroke(b,"Silver",[(.366*d,y-.014,1.237),(.44*d,y-.014,1.237)],.045,6)
        for z in (1.336,1.728,2.158):
            oval(b,"Lead",(.111*d,y+.032,z),(.028,.045,.026),20,10)
        for l,key in ((0,"Ink"),(.026,"Silver"),(.052,"Lead")):
            path = [((.116+l)*d,y+.015,.483),((.156+l)*d,y+.126,.728),
                    ((.063+l)*d,y+.233,.749),((.113+l)*d,y+.15,1.03),
                    ((.147+l)*d,y+.14,1.197),((.097+l)*d,y+.149,1.795),
                    ((.099+l)*d,y+.193,2.045)]
            flex(b,key,path,.008)
        side_panel(b,"Flap",d*.381,[(s-.23,.697),(s-.153,.716),(s+.339,.165),
                                    (s+.33,.052),(s-.063,.062),(s-.083,.43)],.03)
        bronze_joint(b,(.381*d,y,.357),.032,.042)
        stroke(b,"Hub",[(.389*d,y-.051,.087),(.389*d,y+.334,.09)],.018,13)
        stroke(b,"Lead",[(.389*d,y-.051,.064),(.389*d,y+.334,.067)],.0095,9)
        for zz in (.113,.16):
            for yy in (.058,.27):
                stroke(b,"Steel",[(.386*d,y+yy,zz),(.408*d,y+yy,zz)],.013,6)
        flex(b,"Titanium",[(.376*d,y-.195,.678),(.385*d,y-.292,.873),
             (.142*d,y-.286,.865),(.121*d,y-.218,.709)],.022)
        ram(b,"Silver",(.127*d,y-.216,.726),(.068*d,y-.021,.646),.039,.027)
        path = [(s-.641,3.548),(s-.411,3.061),(s+.022,3.078),(s-.109,3.567)]
        side_panel(b,"Fairing",.523*d,path,.037)
        legend(b,"Titles",("plate",d,.544),"AG",d*(s-.267)-.125,3.16,.249,.177,.19,0,.004)
        stroke(b,"Edge",[(.541*d,u-MID,z) for u,z in path],.007,8,True)
    for zz,yy in ((.497,.039),(.766,.493),(1.117,.132)):
        bronze_joint(b,(0,y+yy,zz),.123,.045,"Steel")
    for d in (-1,1):
        for (hh,u),(zz,v) in (((.497,.039),(.766,.493)),((.766,.493),(1.117,.132))):
            ram(b,"Silver",(.072*d,y+u,hh),(.072*d,y+v,zz),.039,.052)
    bronze_joint(b,(0,y+.211,1.622),.127,.09)
    ram(b,"Chrome",(0,y+.212,1.625),(0,y+.655,2.508),.062,.07)
    ram(b,"Silver",(0,y+.429,2.042),(0,y+1.149,3.576),.11,.086,33)
    ram(b,"Steel",(0,y+.462,2.123),(0,y+.539,2.28),.119,.11)
    flex(b,"Carbon",[(.046,y+.133,1.383),(.241,y+.586,1.804),(.129,y+.378,2.17),(.103,y+1.139,3.55)],.009)
    finish(root,"nose-strut",b)

# Assembly: main_trucks
def main_trucks(root):
    for d in (-1,1):
        b = blank()
        x,y = d*3.86,37.392-MID
        bronze_joint(b,(x,y,.681),.157,.209,"Hub")
        # Bogie beams and wheel hubs, stationary shock absorber,
        # tie bars, torque links, hydraulic hoses and drag braces.
        for e in (-1,1):
            end = y+e*.818
            bronze_joint(b,(x,end,.541),.254,.131)
            ram(b,"Hub",(x,y,.651),(x,end,.541),.214,.131,33)
            ram(b,"Steel",(x,y+e*.11,.814),(x,y+e*.608,.881),.051,.04,20)
            ram(b,"Chrome",(x,y+e*.508,.872),(x,end,.814),.037,.031)
            ram(b,"Hub",(x,end,.814),(x,end,.541),.038,.093,23)
            for q in (-1,1):
                u = x+.114*q
                bronze_joint(b,(u,y+e*.16,.972),.042,.062,"Silver")
                bronze_joint(b,(u,y+e*.608,1.029),.048,.061,"Hub")
                ram(b,"Hub",(u,y+e*.16,.972),(u,y+e*.608,1.029),.045,.049)
                ram(b,"Silver",(u,y+e*.608,1.029),(u,end,.56),.041,.061)
                flex(b,"Carbon",[(u,y+e*.107,1.189),(u+.041*q,y+e*.332,1.169),
                                (u+.013*q,end,.946),(x+.103*q,end,.653)],.012,10)
        strut_column(b,x,37.392,0,[(.714,.138,"Hub"),(.851,.155,"Silver"),(1.013,.15,"Titanium"),
                 (1.121,.14,"Chrome"),(1.365,.14,"Silver"),(1.406,.176,"Steel"),
                 (1.484,.169,"Titanium"),(1.759,.171,"Silver"),(1.792,.189,"Hub"),
                 (1.998,.189,"Titanium"),(2.111,.157,"Silver"),(2.343,.15,"Titanium"),
                 (2.423,.166,"Steel"),(2.577,.156,"Titanium"),(2.937,.143,"Hub"),
                 (3.374,.131,"Silver"),(3.689,.174,"Steel")])
        for i,z in enumerate((.883,.926,.991,1.101,1.392,1.537,1.731,1.827,2.032,2.147,
                              2.314,2.539,2.793,3.056,3.301,3.508)):
            r = .168 if z<1.132 else .197 if z<2.1 else .173 if z<3.121 else .17
            ram(b,"Hub" if i%4 else "Steel",(x,y,z-.018),(x,y,z+.018),r,r,37)
        for v in (-1,1):
            start = (x,y+.148*v,2.45-.422*v)
            end = (d*1.674,y+(1.42 if v>0 else .056),3.837)
            bronze_joint(b,start,.144,.083)
            ram(b,"Silver",start,end,.048,.054,32)
            m = Vector(start).lerp(Vector(end),.43)
            ram(b,"Chrome",start,m,.052,.056,36)
            ram(b,"Chrome",m,Vector(end).lerp(m,.43),.057,.062)
            ram(b,"Silver",Vector(m).lerp(start,.03),Vector(m).lerp(end,.031),.064,.066)
            for r in (0,.729,.973):
                p = Vector(start).lerp(Vector(end),r)
                q = Vector(start).lerp(Vector(end),r+.017)
                ram(b,"Lead",p,q,.077,.078)
        for q in (-1,1):
            bronze_joint(b,(x,y+.214*q,2.316),.096,.075)
            ram(b,"Leadplate",(x,y+.198*q,2.317),(d*3.777,y+(.784 if q>0 else -.141),3.785),.051,.098,24)
            for f in range(3):
                k = f*.024
                path = [(x+d*.074,y+q*(.101+k),1.006),(x+d*(.186-.02*f),y+q*(.06+k),1.355),
                        (x+d*.152,y+q*(.151+k),1.7),(x+d*.12,y+q*(.157+k),2.08),
                        (x+d*.101,y+q*(.147+k),2.51),(x+d*.199,y+q*(.106+k),2.811),
                        (x+d*.093,y+q*(.147+k),3.621)]
                flex(b,("Carbon","Lead","Silver")[f],path,.01,10)
            for zz in (1.691,2.11,2.866):
                ram(b,"Steel",(x+d*.12,y+q*.142,zz),(x+d*.12,y+q*.215,zz),.028,.028,14)
        # Side shield below the wing and the olive inner liner seen
        # from the engine face. It stops just clear of the wheels.
        shield = [(36.245,3.626),(37.331,3.648),(37.613,2.208),
                  (37.527,1.58),(36.424,1.709)]
        side_panel(b,"Pylon",d*4.099,shield,.031)
        side_panel(b,"Primer",d*4.081,[(36.29,3.58),(37.28,3.59),(37.561,2.216),
                                     (37.49,1.641),(36.463,1.746)],.009)
        for s in (36.467,36.913,37.289):
            ram(b,"Titanium",(4.072*d,s-MID,1.743),(4.072*d,s-MID,3.622),.016,.021)
        finish(root,"main-strut",b)

# Assembly: aft_gear
def aft_gear(root):
    b = blank()
    y = 56.493-MID
    bronze_joint(b,(0,y,3.827),.113,.051,"Steel")
    ram(b,"Silver",(0,y-.012,3.829),(0,y-.413,4.435),.033,.065,24)
    for t,k,r in ((.21,"Steel",.044),(.268,"Titanium",.05),
                  (.428,"Lead",.056),(.715,"Amber",.067),(.82,"Gasket",.062)):
        ram(b,k,(0,y-.398*t,3.828+.606*t),(0,y-.398*(t+.063),3.828+.606*(t+.063)),r,r,26)
    rows = []
    for s in spacing(55.274,57.013,45):
        rows.append([skin(1,s,t,.006) for t in spacing(-pi/2-.265,-pi/2+.265,24)])
    surface(b,"Gasket",rows,False)
    for d in (-1,1):
        side_panel(b,"Silver",d*.038,[(56.491,3.794),(55.33,4.166),
                       (55.29,4.294),(55.369,4.287),(56.548,3.86)],.054)
        for f in (.202,.425,.648):
            h = 3.839+.407*f
            s = 56.494-1.183*f
            stroke(b,"Edge",[(d*.056,s-MID,h),(d*.067,s-MID,h)],.031,20)
            stroke(b,"Gasket",[(d*.065,s-MID,h),(d*.068,s-MID,h)],.025,20)
        ram(b,"Hub",(.052*d,y-.395,3.963),(.023*d,y-.294,4.281),.026,.025)
        ram(b,"Titanium",(.052*d,y-.395,3.963),(.046*d,y-.364,4.056),.035,.036)
        side_panel(b,"Porcelain",d*.223,[(56.371,4.376),(56.971,4.493),
                         (56.977,4.29),(56.379,4.179)],.016)
        for s in (56.412,56.447,56.921,56.948):
            for v in (0,.056):
                oval(b,"Lead",(.232*d,s-MID,4.229+(s-56.4)*.185+v),(.003,.006,.006),9,5)
    layers = []
    for s in spacing(55.303,56.237,30):
        h = 4.168-.369*(s-55.303)
        layers.append([(x,s-MID,h+u) for x,u in ((-.224,.005),(-.214,-.025),(-.146,-.043),
                       (0,-.051),(.146,-.043),(.214,-.025),(.224,.005),(.209,.013),(-.209,.013))])
    surface(b,"Porcelain",layers,caps=True)
    finish(root,"skid-links",b)

# Assembly: roots
def roots(root):
    b = blank()
    for d in (-1,1):
        for f in (-1,1):
            rows = [[root_flow(d,s,f,t) for t in spacing(.0,1,51)]
                    for s in spacing(17.794,45.207,223)]
            surface(b,"Porcelain" if f<0 else "Pearl",rows,False,d*f>0)
            if f<0:
                lower = rows
            else:
                # End ribs join the fillets at the two fuselage stations.
                for i in (0,-1):
                    surface(b,"Porcelain",[lower[i],rows[i]],False,(d>0)==(i==0))
        # Exposed well margins, dark seals and reinforcing strips
        # between the lower wing and the protruding main gears.
        grid = [[wing_at(d,x,s,-1,.015) for s in spacing(35.993,38.751,46)]
                for x in spacing(1.976,4.022,35)]
        surface(b,"Silence",grid,False,d>0)
        for row in (grid[0],grid[-1],[r[0] for r in grid],[r[-1] for r in grid]):
            stroke(b,"Lead",row,.031,11)
        for x in (2.113,2.582,3.054,3.749):
            stroke(b,"Steel",[wing_at(d,x,s,-1,.046) for s in spacing(36.009,38.735,58)],.026,9)
        for s in (36.162,36.658,37.121,38.471,38.621):
            stroke(b,"Hub",[wing_at(d,x,s,-1,.051) for x in spacing(2.03,3.993,27)],.016,10)
        for s in (18.847,19.887):
            stroke(b,"Steel",[skin(d,s,t,.009) for t in spacing(-pi/2,-1.154,41)],.016,10)
        shell = [[skin(d,s,t,.007) for t in spacing(-pi/2,-1.145,30)] for s in spacing(18.793,20.466,43)]
        surface(b,"Gasket",shell,False,d<0)
        for x in (.222,.487):
            stroke(b,"Titanium",[skin(d,s,-pi/2+x*.798,.018) for s in spacing(18.802,20.46,30)],.024,10)
        for s in (17.224,18.383,20.615):
            p = skin(d,s,-1.226,.011)
            oval(b,"Steel",p,(.082,.082,.034),30,14)
            oval(b,"Lamp",Vector(p)+Vector((d*.008,0,-.017)),(.067,.067,.026),30,14)
    finish(root,"wing-fillets",b)

# Assembly: colours
def colours(root):
    b = blank()
    body = blank()
    text = "BRITISH AIRWAYS"
    font = crest_font()
    pitch = 5.237/(sum(font[c][0] for c in text)+.087*(len(text)-1))
    for d in (-1,1):
        origin = d*16.889-5.237*.5
        for char in text:
            width,paths = font[char]
            for l,r in paths:
                crest_stroke(body,d,origin,pitch,l,r)
            origin += pitch*(width+.087)
        upper = [(10.363,5.65,5.668),(10.389,5.669,5.774),(10.48,5.738,5.872),
                 (10.567,5.776,5.923),(10.932,5.823,6.021),(11.433,5.838,6.077),
                 (12.45,5.814,6.08),(13.361,5.817,6.033),(14.27,5.875,5.996),
                 (15.03,5.947,5.956)]
        blue = [[cabin(d,s,z,.0047) for z in spacing(*profile(speed_path(),s),20)]
                for s in spacing(10.368,11.817,100)]
        surface(b,"Navy",blue,False,d<0)
        red = [[cabin(d,s,z,.0062) for z in spacing(*profile(upper,s),19)]
               for s in spacing(10.363,15.028,154)]
        surface(b,"Speed",red,False,d<0)
    finish(root,"british-airways",body)
    flag = finish(root,"speedmarque",b)
    values = []
    paint = materials['Speed']
    nt = paint.node_tree
    layer = nt.nodes.new(type='ShaderNodeVertexColor')
    layer.layer_name = 'Fold'
    nt.links.new(layer.outputs['Color'],nt.nodes.get('Principled BSDF').inputs['Base Color'])
    red_points = set()
    for poly in flag.data.polygons:
        if flag.data.materials[poly.material_index]==paint:
            red_points.update(poly.vertices)
    for vert in flag.data.vertices:
        if vert.index not in red_points:
            values.extend((1.,1.,1.,1.))
            continue
        s = vert.co.y+MID
        z = vert.co.z
        hl = math.exp(-((s-11.316+(z-5.94)*1.39)/.46)**2)
        fade = math.exp(-((s-10.702)/.31)**2)
        values.extend((.568+.29*hl-.259*fade,.005+.251*hl,.017+.21*hl,1.))
    tint = flag.data.color_attributes.new(name="Fold",type="BYTE_COLOR",domain="POINT")
    tint.data.foreach_set("color",values)
    flag.data.update()

# Assembly: entrances
def entrances(root):
    for d in (-1,1):
        b = blank()
        if d>0:
            passenger_entry(b,d,12.537,5.283,.766,1.669,"front")
            passenger_entry(b,d,27.282,5.285,.882,1.252,"overwing")
            passenger_entry(b,d,45.676,5.029,.718,1.308,"rear")
        else:
            passenger_entry(b,d,12.538,5.281,.753,1.321,"service")
            passenger_entry(b,d,27.339,5.256,.878,1.248,"overwing")
            passenger_entry(b,d,45.787,4.95,.752,1.317,"rear")
            passenger_entry(b,d,49.816,5.324,.761,1.515,"cargo")
        for s in (7.427,10.165,12.081,13.083,15.216,17.548,21.984,26.584,28.119,33.813,
                  38.667,43.972,46.651,51.11,55.911):
            stroke(b,"Cloud",[skin(d,s,t,.0007) for t in spacing(-pi*.5,pi*.5,107)],.00235,6)
        for s in (12.058,12.975):
            body_plate(b,d,"Steel",s,4.469,.016,.07,.006,.005)
        for s,z,w,h in ((14.702,4.411,.161,.091),(19.163,5.924,.123,.051),
                        (40.083,6.016,.184,.092),(45.225,5.291,.153,.084),
                        (46.031,5.716,.178,.093),(53.344,4.118,.167,.111)):
            stroke(b,"Score",[cabin(d,u,t,.0022) for u,t in rounded(s,z,w,h,.016,.016,6,5)],.0024,6,True)
        finish(root,"entries",b)

# Assembly: antennae
def antennae(root):
    b = blank()
    # The white blade behind the flight deck is visible against the
    # sweep of the terminal roof in the side views. Two smaller blades
    # project into the slipstream below the nose and centre section.
    for s,d,z,sign,width,height,drift in (
            (17.225,0,6.839,1,.718,.341,.406),
            (14.944,.228,3.586,-1,.403,.145,.326),
            (26.348,.174,3.488,-1,.332,.211,.274)):
        rows = []
        for t in spacing(-.067,1,26):
            f = min(1,sqrt(max(.005,1-max(0,(t-.919)/.081)**2)))
            chord = width*(1-.567*t)*f
            centre = s+drift*t-MID
            rows.append([(d+.037*a*f*(.861-.104*c),centre+chord*c*.5,z+sign*height*t)
                         for a,c in ring_angles(44)])
        surface(b,"Fairing",rows,flip=sign>0,caps=True)
        oval(b,"White",(d,s-MID,z),(.072,width*.537,.047),36,15)
        for q in (-1,1):
            for n in (1,2,3):
                oval(b,"Rivet",(d+.041*q,s-MID+width*(.154*n-.309),z+.037*sign),
                     (.005,.005,.003),10,5)
    # Low profile dorsal panel and twin rear posts.
    for x in (-.143,.143):
        for s in (26.004,28.363):
            h = fus(s)[2]
            ram(b,"Steel",(x,s-MID,h-.056),(x,s-MID,h+.094),.025,.021)
            ram(b,"Rivet",(x,s-MID,h+.074),(x,s-MID,h+.122),.033,.019)
    for x in (-.091,.091):
        pod(b,"Fairing",[(25.841,x,6.74,.022,.018),(25.93,x,6.813,.101,.053),
                  (26.123,x,6.841,.124,.065),(28.231,x,6.815,.127,.068),
                  (28.448,x,6.791,.083,.039),(28.524,x,6.714,.021,.017)],39,82)
    for x in (-.043,.043):
        for s in (58.092,58.215):
            h = fus(s)[2]
            ram(b,"Steel",(x,s-MID,h-.023),(x,s-.007-MID,h+.107),.014,.011)
            ram(b,"Gasket",(x,s-.007-MID,h+.082),(x,s-.008-MID,h+.125),.019,.016)
    for s in (24.64,25.12,43.281,44.07,46.882):
        for d in (-1,1):
            p = Vector(skin(d,s,-1.366,.004))
            oval(b,"Rivet",p,(.086,.103,.018),26,12)
            oval(b,"Gasket",p+Vector((d*.004,0,-.012)),(.072,.081,.014),26,12)
    for s in (16.823,21.968,26.912,43.444,46.008,50.14,52.891):
        for d in (-1,1):
            p = skin(d,s,-1.445,.007)
            oval(b,"Edge",p,(.091,.104,.012),30,13)
            for shift in (-.074,0,.073):
                oval(b,"Steel",Vector(p)+Vector((.031*d,shift,-.012)),(.007,.007,.002),11,6)
    finish(root,"aerials",b)

# Assembly: trim
def trim(root):
    b = blank()
    # Registration on the lower port panel, read from the front.
    glyph = blank()
    legend(glyph,"Titles",("plate",1,0),"G-BOAG",7.074,0,3.242,.531,.172,0,.0046)
    glyph[0][:] = [wing_at(1,x+MID,41.687-z,-1,h) for h,x,z in glyph[0]]
    finish(root,"underwing-registration",glyph)
    for d in (-1,1):
        lens = "NavRed" if d>0 else "NavGreen"
        # The inner strip below the leading edge is interrupted
        # at each panel joint. It darkens the nose of the wing in
        # low, rearward views through the intake.
        for a,c in ((1.842,2.609),(2.638,3.45),(3.474,4.281),
                    (4.302,5.352),(5.38,6.421),(6.443,7.494)):
            rows = []
            for x in spacing(a,c,39):
                s = section("wing",x)[0]
                rows.append([wing_at(d,x,s+h,-1,.0041) for h in spacing(.089,.351,16)])
            surface(b,"Gasket",rows,False,d>0)
            stroke(b,"Lead",[row[-1] for row in rows],.0051,7)
        # Inner landing light and the narrow spanwise fence.
        s = 19.534
        x = 1.718
        p = Vector(wing_at(d,x,s,0))
        oval(b,"Steel",p,(.094,.103,.083),40,24)
        oval(b,"Gasket",p+Vector((.01*d,-.061,0)),(.079,.061,.069),40,21)
        oval(b,"NavRed",p+Vector((.01*d,-.089,0)),(.057,.036,.056),38,19)
        pod(b,"White",[(18.597,1.522*d,4.547,.031,.031),(18.816,1.528*d,4.548,.081,.093),
           (19.281,1.543*d,4.528,.094,.111),(19.492,d*1.587,4.508,.097,.106),
           (19.811,d*1.608,4.49,.053,.076),(20.226,d*1.632,4.458,.017,.021)],40,36)
        # The outboard position light sits between two stainless lips.
        for p,q,key in ((12.616,12.678,"Titanium"),(12.678,12.745,"Ink"),
                        (12.745,12.772,lens)):
            for side in (-1,1):
                rows = [[foil("wing",d,x,u,side,.0021*side) for u in spacing(.006,.964,50)]
                        for x in spacing(p,q,17)]
                surface(b,key,rows,False,d*side<0)
        for x in (12.152,12.204):
            s = section("wing",x)[0]
            h = wing_at(d,x,s+.175,0)[2]
            oval(b,"Edge",(d*x,s+.154-MID,h-.041),(.036,.124,.018),28,11)
        # Tapering metallic fairings visible below the control drives.
        for x,s in ((2.927,42.017),(7.603,42.013),(10.624,42.788)):
            tip = 45.638
            for mat,off,lift,radius in (("Pylon",-.005,0,.146),("Edge",.005,.011,.101)):
                rows = []
                for p in spacing(s,tip,69):
                    t = (p-s)/(tip-s)
                    r = radius*(.021+sin(pi*t*.763)**.55)
                    row = []
                    for a in spacing(-pi/2,pi/2,27):
                        u = x+r*(.773+.217*t)*sin(a)
                        row.append(wing_at(d,u,p,-1,off+lift+(r+.004)*cos(a)))
                    rows.append(row)
                surface(b,mat,rows,False,d<0)
                polygon(b,"Steel",rows[-1],d>0)
                polygon(b,"Lead",rows[0],d<0)
    finish(root,"wing-trim",b)

# Assembly: panels
def panels(root):
    # Access and expansion joints follow the camber on both sides.
    # Stop each fixed line before the 11 mm gap at the hinge.
    for d in (-1,1):
        b = blank()
        for f in (-1,1):
            for i,x in enumerate((2.365,2.975,3.421,4.263,4.873,5.439,6.342,
                                  6.801,7.576,8.377,9.461,10.123,10.882,11.598,12.291)):
                start = section("wing",x)[0]
                end = 45.58 if f>0 or x>6.86 or x<3.45 else 35.222
                if end-start<.23:
                    continue
                key = "Cloud" if i%3 else "Edge"
                stroke(b,key,[wing_at(d,x,s,f,.0015) for s in spacing(start+.06,end,73)],.0033,6)
                if i in (3,4,5,6,9,10) and f>0:
                    for v in (.198,.521,.775):
                        s = start+.104+v*(end-start-.33)
                        line = rounded(x+.208,s,.215,.384,.066,.065,6,5)
                        stroke(b,"Edge",[wing_at(d,a,p,f,.002) for a,p in line],.003,6,True)
                        for a,p in line[::5]:
                            oval(b,"Score",wing_at(d,a,p,f,.0029),(.005,.005,.0035),9,5)
            for a,c,q in ((1.86,7.422,.4),(2.602,7.471,1.705),(7.45,12.284,.221),
                          (7.451,12.247,1.098),(7.475,11.594,1.645)):
                pts = []
                for x in spacing(a,c,149):
                    s = section("wing",x)[0]+q
                    if (s>45.52 or (s>35.19 and 4.097<x<6.809 and f<0)):
                        break
                    pts.append(wing_at(d,x,s,f,.0012))
                stroke(b,"Edge",pts,.0032,6)
            for s,x in ((26.332,3.46),(31.617,5.138),(35.201,6.873),
                        (37.199,7.843),(39.647,9.445),(42.807,11.51),(45.476,12.507)):
                for start,end in [(1.966,3.479),(3.484,6.833),(6.838,x)]:
                    u = min(end,x)
                    if u-start<.1 or (start<6.8 and s>35.222 and f<0):
                        continue
                    pts = [wing_at(d,a,s,f,.0017) for a in spacing(start,u,63)]
                    stroke(b,"Cloud" if s<45 else "Edge",pts,.0037,7)
        for x in (2.479,3.176,7.496,8.573,9.079,10.624,11.398):
            for f in (-1,1):
                path = rounded(x,45.373,.154,.292,.041,.034,7,6)
                stroke(b,"Score",[wing_at(d,u,s,f,.0023) for u,s in path],.003,6,True)
                for u,s in path[::6]:
                    oval(b,"Titanium",wing_at(d,u,s,f,.0031),(.005,.005,.003),8,5)
        finish(root,"inspection-panels",b)


# Assembly: trailing
def trailing(root):
    # Mark the inner strip on the elevons independently of the wing
    # to carry the striping and panel lines through the entire motion.
    for arm in list(scene.objects):
        if arm.get("motion") not in ("elevator","aileron"):
            continue
        d = 1 if arm.location.x>0 else -1
        x = abs(arm.location.x)
        a,c = (1.467,3.388) if x<4 else (7.005,9.398) if x<9.46 else (9.53,12.237)
        b = blank()
        for f in (-1,1):
            for s in (45.777,46.472,46.88):
                pts = [wing_at(d,u,s,f,.0022) for u in spacing(a,c,64)]
                stroke(b,"Cloud",pts,.0029,7)
            for u in spacing(a+.077,c-.081,4):
                end = section("wing",u)[1]-.026
                stroke(b,"Edge",[wing_at(d,u,s,f,.0021) for s in spacing(45.753,end,42)],.0037,6)
            if x<4 and f<0 and d==1:
                for u in (1.927,3.009):
                    rows = [[wing_at(d,q,s,f,.0033) for q in (u-.014,u+.014)]
                            for s in spacing(45.759,48.407,45)]
                    surface(b,"Signal",rows,False)
        attach(arm,"elevon-markings",b)

# Assembly: seals
def seals(root):
    slide = next(o for o in scene.objects if o.get("motion")=="visor")
    front = Vector(HINGE)+slide.location
    bridge = blank()
    lip = blank()
    wipers = blank()
    for d in (-1,1):
        # White ring across the rear edge of the visor. The six
        # windows sit ahead of it in the retracted position.
        path = []
        for h in spacing(0,1,89):
            path.append([screen_point(d,h,u,r) for u,r in
                         ((.966,.002),(.967,.009),(.99,.011),(.998,.009),(1,.002),(1,-.022))])
        surface(lip,"White",path,False,d<0)
        stroke(lip,"Porcelain",[screen_point(d,h,.959,.006) for h in spacing(0,.717,71)],.0076,10)
        # Cover over the guide at the foot of the movable screen.
        rows = []
        for t in spacing(.002,1,39):
            p = Vector(mouth(d,t*.108,-.003))
            row = []
            for h in spacing(0,1,26):
                q = screen_point(d,h,0,-.001)
                width = q.x*t**1.672
                z = p.z-.017+(q.z-p.z+.017)*t*t
                row.append((width,p.y,z))
            rows.append(row)
        surface(bridge,"Radome",rows,False,d>0)
        # Windshield wipers in their parked position along the sill,
        # heater seams and bolts on the centre post.
        for i in range(11):
            p = fixed_screen(d,.019,.077+.081*i,.003)
            oval(wipers,"Rivet",p,(.004,.004,.005),9,5)
        for u in (.179,.306,.842):
            stroke(wipers,"Heat",[fixed_screen(d,u,t,.007) for t in spacing(.072,.914,21)],.0009,5)
        line = [fixed_screen(d,k,.089+.031*k,.018) for k in spacing(.122,.884,26)]
        stroke(wipers,"Gasket",line,.0123,10)
        stroke(wipers,"Lead",[p+Vector((0,-.011,.008)) for p in line[2:24]],.0064,7)
        start = fixed_screen(d,.941,.052,.015)
        oval(wipers,"Steel",start,(.024,.018,.026),19,10)
        ram(wipers,"Carbon",start,fixed_screen(d,.46,.115,.043),.012,.009,13)
        ram(wipers,"Titanium",fixed_screen(d,.56,.129,.042),line[12],.008,.007,12)
    located(slide,"lower-visor-rail",bridge,front)
    located(slide,"visor-edging",lip,front)
    finish(root,"wipers",wipers)

# Assembly: instruments
def instruments(root):
    # Five rows of four engine dials, surrounded by the duplicated
    # pilot instruments. Faces and notches are three-dimensional
    # and stay sharp under a close camera. No systems simulation.
    b = blank()
    blanking(b,"Mask",590,395,1076,324,-3,85,35)
    blanking(b,"Console",590,399,1065,311,1,7,31)
    blanking(b,"Bronze",581,542,214,102,-1,17,9)
    blanking(b,"Panel",582,429,206,300,3,7,5)
    for x in (104,189,277,398,472,691,780,892,982,1071):
        for y in (264,477,512):
            clamp_head(b,x,y,1)
    finish(root,"instrument-panel",b)
    for i in range(4):
        b = blank()
        x = 506.2+49.7*i
        blanking(b,"Bezel",x,324,47,11,5,2.8,1.7)
        for j,mat in enumerate(("Bronze","IndicatorGreen","Indicator","Panel")):
            light_window(b,mat,x+(j-1.5)*10.8,324,10.6,7.9,5)
        for row,name in enumerate(("N1","EGT","N2","FUEL","OIL")):
            y = 352+49.1*row
            blanking(b,"Console",x,y,49.22,48.52,5,2.77,2.2)
            gauge(b,x,y,20.5,5,(.136,.173,.095,.151,.118)[row]+.004*i,"engine")
            dial_letter(b,"Badge",name,x,y+4.2,len(name)*4.5,3.7,7.44)
            for q in (-1,1):
                for u in (-1,1):
                    clamp_head(b,x+21.5*q,y+20.91*u,4.992)
        finish(root,"four-engine-stack",b)
    b = blank()
    gauge(b,508,296,16.8,3,.21)
    for j in range(4):
        light_window(b,("Indicator","Dial","Bezel","IndicatorGreen")[j],550,285+8*j,19,7.2,4)
    for j in range(2):
        swivel(b,575+32*j,296,3,9,.76+2.711*j)
    blanking(b,"Bezel",647,299,33,18,5,3,2)
    dial_letter(b,"Badge","G-BOAG",647,299,27,6,5.51)
    finish(root,"instrument-trim",b)


# Assembly: navigation
def navigation(root):
    for d in (-1,1):
        b = blank()
        # Recessed square bezels and the two blue artificial horizons.
        x = 590+d*358
        for y in (340,452):
            blanking(b,"Bronze",x,y,104,104,4,3.83,8)
            blanking(b,"Bezel",x,y,91,91,6,2.73,5)
            for q in (-1,1):
                for u in (-1,1):
                    clamp_head(b,x+q*47,y+u*47,4)
            if y==340:
                gauge(b,x,y,40,6,.172,"attitude")
                for q in (-1,1):
                    light_window(b,"Indicator",x+q*36,y-42,22,8,5)
                for h in (1,2):
                    stroke(b,"Bezel",[fascia(x+42,h0,7+h) for h0 in spacing(y-31,y+30,8)],.0018,9)
            else:
                gauge(b,x,y,41.7,6,.679)
                dial_letter(b,"Badge","HDG",x,y-8,17,5,8.15)
            for q in (-1,1):
                swivel(b,x+q*39,y+39,6,4.1,1.345)
        for side in (-1,1):
            a = x+side*93
            for j,(y,t) in enumerate(((326,.24),(407,.47),(485,.916))):
                blanking(b,"Panel",a,y,72,76,3.32,3.47,4)
                gauge(b,a,y,29.4,3.32,(t+(.21 if side==d else 0))%1)
                for q in (-28,28):
                    for u in (-31,31):
                        clamp_head(b,a+q,y+u,3.4)
                words = ("KNOTS","MACH","ALT") if side==d else ("HEIGHT","RPM","CLIMB")
                dial_letter(b,"Badge",words[j],a,y+8.3,19,4.9,5.64)
        for j in range(2):
            for i in range(7):
                u = x-96+15.75*i+109*j
                if 48<u<1118:
                    light_window(b,("Bezel","Vermilion","Vermilion","Panel","Mask",
                                "Bezel","Indicator")[i],u,272,14,22,1)
        finish(root,"flight-instruments",b)
    b = blank()
    for px,py,w,h in [(415,409,69,248),(723,425,63,281),(778,426,57,234)]:
        blanking(b,"Panel",px,py,w,h,3,3.57,5)
        for q in (-1,1):
            for u in (-1,1):
                clamp_head(b,px+q*(w*.5-6),py+u*(h*.5-6),3)
    gauge(b,416,324,25,3.14,.297,"attitude")
    blanking(b,"Mask",417,396,44,46,5,2.61,6)
    for t in range(4):
        light_window(b,"Bezel",414,442+t*19,37,17,3)
        dial_letter(b,"Manila",("0323","1257","1760","1295")[t],414,442+t*19,25,7.1,6)
    blanking(b,"Mask",722,317,50,52,6,3.47,2)
    stroke(b,"Toggle",[fascia(725,331,6),fascia(725,291,22)],.0051,12)
    oval(b,"Manila",fascia(725,290,24),(.011,.014,.011),16,9)
    for j in range(10):
        p = 366+j*15
        light_window(b,"Rivet" if j>6 else "Dial",724,p,19,13.1,3)
        for q in (-1,1):
            light_window(b,"Manila",724+q*5,p,6,1.2,5)
    for j in range(5):
        for q in range(4):
            light_window(b,("Indicator","Vermilion","Mask","Toggle","Rivet")[j],
                         761.3+11*q,354+15*j,10,12,3)
    for u in (762,777,792):
        for i in range(4):
            swivel(b,u,448+i*16,3,4.3,i-.52)
    finish(root,"standby-instruments",b)

# Assembly: glareshield
def glareshield(root):
    b = blank()
    # Centre brow below the two fixed windscreens. The row of mode
    # buttons, the two radio heads and the two small red buttons at
    # the ends follow the surviving panel of G-BOAG.
    blanking(b,"Bronze",590,198,1015,118,8.7,97,21)
    blanking(b,"Bezel",590,181,552,126,21,55,14)
    blanking(b,"Console",590,181,394,110,28,18,4)
    blanking(b,"Mask",590,132,375,8,31,6,1.7)
    blanking(b,"Bronze",590,200,382,51,31,6,2.7)
    blanking(b,"Dial",590,234,346,13,25,13,2.1)
    blanking(b,"Manila",590,234,346,1.1,25.47,1.18,.321)
    for d in (-1,1):
        x = 590+d*230
        blanking(b,"Panel",x,198,76,55,28,11,5)
        light_window(b,"Dial",x,186,43,15,28)
        dial_letter(b,"Badge","110.90",x,186,34,7.8,30.9)
        for q in (-1,1):
            swivel(b,x+q*14,207,28,9.13,1.04-d*q)

            blanking(b,"Bronze",x+d*126,183+q*22.1,162,44,11,7,4)
            for t in range(5):
                u = x+d*(61+t*31)
                line = [fascia(u,161.4+q*22,12),fascia(u+d*(t-2)*5,204.7+q*22,19)]
                stroke(b,"Console",line,.00215,7)
            for h in (161.4,204.7):
                stroke(b,"Console",[fascia(x+d*u,h+q*22,14) for u in (46,207)],.0024,8)
            for sign in (-1,1):
                clamp_head(b,x+q*32,197+sign*21,28)
        swivel(b,x-d*28,155,21,10.91,-.36)
        light_window(b,"Wine",x+50*d,195,25.6,19.6,16.1)
        dial_letter(b,"Badge","AUTO",x+50*d,193,13.7,3.6,19.15)
        dial_letter(b,"Badge","LAND",x+50*d,198,13.7,3.6,19.15)
        blanking(b,"Bezel",x+d*159,226,195,16,9,13,5)
        blanking(b,"Mask",x+d*143,226,132,7,10.3,4,3)
        for i in range(16):
            u = x+d*(82+8*i)
            stroke(b,"Panel",[fascia(u,223,10.6),fascia(u+d*2,229,10.6)],.00163,7)
        for a in (95,145):
            swivel(b,x+d*a,238,8,5.56,-.843)
    finish(root,"upper-brow",b)
    b = blank()
    for x in (420,439,506,602,622,722):
        blanking(b,"Gasket",x,202,16.04,38,32,3.555)
        light_window(b,"Toggle",x,218,15.91,9,33.3)
    for x,y,title in ((469,198,"SPEED SELECT"),(753,198,"ALTITUDE SELECT"),(537,208,"HDG 1"),
                      (575,208,"CRS 1"),(649,208,"HDG 2"),(688,208,"CRS 2")):
        swivel(b,x,y,31,10.31 if x in (469,753) else 6.576,-.674+x*.06)
        dial_letter(b,"Manila",title,x,220,len(title)*3.19,3.71,31.4)
    for j,text in enumerate(("145","367","292","361")):
        x = (536,575,649,687)[j]
        light_window(b,"Dial",x,194,26.668,10.922,31)
        dial_letter(b,"Badge",text,x,194,19.159,6.99,33.92)
    for x,t0,t1 in ((418,"MACH/HOLD",""),(439,"IAS/HOLD","IAS/ACQ"),(502,"INS","BACK/BEAM"),
                    (527,"TRK/HDG","VOR/LOC"),(556,"HDG/HOLD","AUTOLAND"),(582,"TURB","TEST"),
                    (608,"PITCH/HOLD","LAND"),(636,"MACH/HOLD","GLIDE"),(661,"MAX/CLIMB","MAX/CRUISE"),
                    (687,"IAS/HOLD","VERT/SPEED"),(712,"ALT/HOLD","ALT/ACQ")):
        for y,label in ((153,t0),(168,t1)):
            if label:
                light_window(b,"Manila" if y<160 else "Toggle",x,y,19.977,13,28)
                words = label.split("/")
                for i,title in enumerate(words):
                    v = y if len(words)==1 else y+4.6*(i-.5)
                    dial_letter(b,"Dial",title,x,v,len(title)*min(3,15.91/len(title)),3.121,30.967)
    dial_letter(b,"Badge","AUTOTHROTTLE",469,159,35,3.414,28.64)
    for q in (0,1):
        light_window(b,"IndicatorGreen",589+q*18,181,16,4.18,31)
    finish(root,"autopilot-fascia",b)

# Assembly: control_column
def control_column(root):
    for d in (-1,1):
        b = blank()
        x = d*.606
        top = (x,8.06-MID,4.775)
        ram(b,"Mask",(x,7.805-MID,4.15),top,.048,.029,30)
        ram(b,"Ink",(x,7.998-MID,4.624),top,.046,.035)
        ram(b,"Gasket",(x,7.988-MID,4.779),(x,8.116-MID,4.779),.039,.056)
        ram(b,"Liner",(x,8.101-MID,4.779),(x,8.123-MID,4.779),.036,.039)
        for j in (-1,1):
            arc = [(x+.018*j,8.067-MID,4.79),(x+.048*j,8.067-MID,4.81),
                    (x+.081*j,8.055-MID,4.841),(x+.11*j,8.052-MID,4.87),
                    (x+.135*j,8.049-MID,4.895),(x+.176*j,8.053-MID,4.932),
                    (x+.19*j,8.079-MID,4.935)]
            flex(b,"Mask",arc,.0192,15)
            p = Vector(arc[-1])
            q = Vector((x+.309*j,8.102-MID,4.836))
            moulding(b,"Mask",x+.196*j,8.081,4.947,.058,.068,.055,.013)
            moulding(b,"Carbon",x+.206*j,8.082,4.974,.032,.038,.019,.006)
            ram(b,"Mask",p,q,.019,.0165,24)
            ram(b,"Bezel",q,q.lerp(p,.039),.026,.022,32)
            for i in range(7):
                a = .114+i*.112
                r = .0193-.0015*a
                ram(b,"Gasket",p.lerp(q,a),p.lerp(q,a+.027),r,r,18)
            ram(b,"Carbon",p.lerp(q,.084),p.lerp(q,.135),.023,.022,22)
            oval(b,"Vermilion",(x+.184*j,8.114-MID,4.957),(.007,.005,.007),17,7)
            for u in (.049,.096):
                stroke(b,"Bronze",[(x+j*(u+.01),8.079-MID,4.778+u),
                                 (x+j*(u+.021),8.073-MID,4.783+u)],.0036,10)
            # Pair of treaded footrests under the panel.
            arm = (x+j*.125,7.617-MID,4.242)
            ram(b,"Steel",(x+j*.063,7.448-MID,4.166),arm,.018,.019)
            moulding(b,"Lead",x+j*.125,7.641,4.264,.124,.089,.158,.014)
            for i in range(8):
                z = 4.21+i*.016
                stroke(b,"Gasket",[(x+j*.125-.052,7.687-MID,z),(x+j*.125+.052,7.687-MID,z)],.003,7)
        finish(root,"control-yoke",b)

# Assembly: pedestal
def pedestal(root):
    # Quadrant between the two pilots. Lever count and stagger are
    # visible above the twin rows of switches and the trim wheels.
    b = blank()
    moulding(b,"Bezel",0,8.38,4.298,.452,2.079,.396,.043)
    moulding(b,"Console",0,8.34,4.489,.445,1.853,.055,.016)
    for x in (-.21,.21):
        ram(b,"Silver",(x,7.537-MID,4.517),(x,9.24-MID,4.517),.005,.005)
    for i in range(6):
        s = 7.562+.305*i
        moulding(b,"Panel" if i%2 else "Lead",0,s,4.523,.408,.297,.013,.004)
        for x in (-.19,.19):
            for q in (-1,1):
                oval(b,"Rivet",(x,s-MID+.127*q,4.529),(.004,.004,.003),9,6)
    for x in (-.164,.16):
        for n in range(5):
            s = 7.632+.082*n
            desk_dial(b,x,s,4.527,.019 if n!=3 else .028)
        for n in range(9):
            s = 8.076+.029*n
            for q in (-1,1):
                k = "Mask" if n>3 else "Toggle"
                moulding(b,k,x+.017*q,s,4.535,.027,.022,.017,.003)
        p = (x,8.441-MID,4.536)
        ram(b,"Gasket",p,(x,8.441-MID,4.589),.036,.039,39)
        ram(b,"Panel",(x,8.441-MID,4.579),(x,8.441-MID,4.591),.039,.035,41)
        for n in range(21):
            a = tau*n/21
            u = x+cos(a)*.037
            s = 8.441+sin(a)*.037
            ram(b,"Steel",(u,s-MID,4.542),(u,s-MID,4.578),.003,.0028,9)
    for n in range(3):
        for j in range(6):
            x = (j-2.5)*.064
            s = 7.566+n*.089
            moulding(b,"Toggle" if j>1 else "Bezel",x,s,4.54,.049,.067,.02,.005)
            moulding(b,"Vermilion" if n==0 and j==2 else "Manila",x,s-.019,4.551,.038,.017,.006,.002)
    moulding(b,"Mask",0,8.171,4.552,.246,.419,.061,.018)
    for i in range(4):
        x = (1.5-i)*.048
        moulding(b,"Bezel",x,8.169,4.586,.037,.361,.015,.005)
        moulding(b,"Gasket",x,8.178,4.594,.012,.349,.006,.003)
        side_panel(b,"Console",x,[(8.114,4.572),(8.143,4.578),(8.092,4.788),
                   (8.076,4.799),(8.041,4.777)],.022)
        p = (x,8.073-MID,4.783)
        for edge in (-1,1):
            ram(b,"Edge",p,(x+.024*edge,p[1],p[2]),.031,.027,32)
            ram(b,"Panel",(x+.016*edge,p[1],p[2]),(x+.022*edge,p[1],p[2]),.031,.029,36)
            for sign in (-1,1):
                x0 = x+.011*edge
                stroke(b,"Silver",[(x0,8.137-MID+.015*sign,4.602),
                                   (x0,8.082-MID+.015*sign,4.773)],.0021,9)
        for u in (-1,0,1):
            for f in (-1,1):
                stroke(b,"Rivet",[(x+.006*u,p[1]+.03*f*cos(a),p[2]+.03*sin(a))
                       for a in spacing(-1.45,1.45,15)],.00094,5)
        moulding(b,"Toggle",x,8.29,4.609,.042,.024,.034,.005)
    for j in range(8):
        x = .052*(3.51-j)
        for i in range(3):
            u = 8.637+.095*i
            desk_dial(b,x,u,4.529,.0163 if i==0 else .009)
            # Red, black and white switch caps on the aft console.
            key = "Wine" if i==2 and j==1 else "Manila" if j in (1,2,6) else "Mask"
            moulding(b,key,x,u+.041,4.537,.026,.018,.024,.0027)
            moulding(b,"Cloud",x,u+.062,4.531,.021,.004,.002,.0009)
    finish(root,"throttle-quadrant",b)

# Assembly: seats
def seats(root):
    b = blank()
    moulding(b,"Upholstery",0,8.854,4.081,1.625,2.917,.073,.028)
    for d in (-1,1):
        rows = [[skin(d,s,t,-.041) for t in spacing(-.915,pi*.5,46)]
                for s in spacing(7.409,10.418,57)]
        surface(b,"Mask",rows,False,d>0)
        for x in (.478,.781):
            ram(b,"Steel",(d*x,7.985-MID,4.123),(d*x,9.187-MID,4.123),.017,.017)
        # Interior faces of the front glazing and side light.
        rows = [[fixed_screen(d,u,v,-.016) for u in spacing(.016,.991,31)] for v in spacing(0,1,29)]
        surface(b,"ShadeBlue",rows,False,d<0)
        for line in (rows[0],rows[-1],[r[0] for r in rows],[r[-1] for r in rows]):
            stroke(b,"Mask",line,.016,9)
        for end in (0,1):
            q = blank()
            side_quarter(q,d,"ShadeBlue",.081,.94,-.056,end)
            n = len(b[0])
            b[0].extend(q[0])
            b[1].extend([tuple(i+n for i in reversed(face)) for face in q[1]])
            b[2].extend(q[2])
    finish(root,"cockpit-liner",b)
    for d in (-1,1):
        b = blank()
        x = d*.608
        moulding(b,"Mask",x,8.692,4.304,.433,.462,.336,.035)
        moulding(b,"Ink",x,8.629,4.461,.523,.53,.059,.017)
        moulding(b,"Upholstery",x,8.607,4.51,.531,.529,.131,.047)
        for j in (-1,1):
            moulding(b,"Seat",x+.215*j,8.597,4.569,.081,.442,.073,.023)
        moulding(b,"Ink",x,8.868,4.856,.488,.122,.798,.04)
        moulding(b,"Upholstery",x,8.799,4.874,.487,.131,.732,.053)
        moulding(b,"Mask",x,8.871,5.216,.396,.154,.233,.043)
        moulding(b,"Upholstery",x,8.787,5.223,.324,.082,.188,.031)
        moulding(b,"Ink",x,8.933,5.072,.401,.08,.309,.024)
        for j in (-1,1):
            u = x+.273*j
            stroke(b,"Lead",[(u,8.572-MID,4.473),(u,8.693-MID,4.702)],.018,10)
            moulding(b,"Mask",u,8.663,4.705,.073,.376,.128,.024)
            moulding(b,"Upholstery",u,8.663,4.768,.075,.383,.096,.032)
            for v in (4.699,5.062):
                stroke(b,"Steel",[(x+.156*j,8.969-MID,v),(x+.156*j,8.978-MID,v)],.006,9)
            # Lap belts curve down onto the seat, then turn outwards.
            line = []
            for t in spacing(0,1,57):
                y = 8.726-.292*t**3
                z = 4.576+.502*(1-t)**3
                line.append([(x+j*(.13-.076*t+a),y-MID,z) for a in (-.028,.028)])
            surface(b,"Seat",line,False,j<0)
            moulding(b,"Silver",x+j*.074,8.533,4.574,.077,.062,.023,.007)
        finish(root,"pilot-seat",b)

# Assembly: cockpit_fittings
def cockpit_fittings(root):
    # The coaming, knee panels and the framing inside the corner lights
    # are visible on both sides of the instrument pack.
    b = blank()
    moulding(b,"Inside",0,7.271,4.634,1.762,.062,.892,.026)
    moulding(b,"Mask",0,7.362,4.231,1.69,.078,.241,.017)
    moulding(b,"Inside",0,7.245,5.29,1.84,.218,.076,.018)
    for d in (-1,1):
        p = fixed_screen(d,1,0,-.042)
        q = fixed_screen(d,1,1,-.041)
        # The forward raked glazing and the oval pressure hull meet
        # at different angles. Close the whole return, including header
        # and sill, on the inner face of the fixed windscreen.
        rim = [(u,1,.5*pi-(.5*pi-.929)*u/.991) for u in spacing(0,.991,38)]
        rim += [(.991,v,.302+(.929-.302)*v) for v in spacing(1,0,42)[1:]]
        hood = []
        for u,v,t in rim:
            a = fixed_screen(d,u,v,-.016)
            c = Vector(skin(d,7.475,t,-.036))
            hood.append([a.lerp(c,f) for f in spacing(0,1,11)])
        surface(b,"Cabin",hood,False,d>0)
        # Follow the bottom edge back to the glare shield and seal
        # the centre post against the glass from the observer's side.
        starts = [fixed_screen(d,u,0,-.016) for u in spacing(0,.991,47)]
        # A two-sided pressure bulkhead closes the space between the
        # instrument panel and the fixed nose behind its hinge.
        stops = []
        for t in spacing(-1.484,.302,65):
            q = Vector(skin(d,7.475,t,-.036))
            stops.append([Vector((q.x*u,q.y-.29*(1-u**14),q.z)) for u in spacing(0,1,47)])
        surface(b,"Inside",stops,False,d<0)
        inside = [[(p.x,p.y+.004,p.z) for p in row] for row in stops]
        surface(b,"Mask",inside,False,d>0)
        ends = stops[-1]
        surface(b,"Mask",[[a.lerp(c,f) for f in spacing(0,1,16)]
                          for a,c in zip(starts,ends)],False,d<0)
        stroke(b,"Mask",[fixed_screen(d,.009,u,-.026) for u in spacing(0,1,24)],.019,12)
        stroke(b,"Gasket",[row[3] for row in hood],.0084,9)
        for i in (6,16,28,41,52,64,73):
            a = hood[i][3]
            bushing = (Vector((0,8.047-MID,5.29))-a).normalized()
            ram(b,"Titanium",a,a+bushing*.011,.009,.007,16)
            ram(b,"Mask",a+bushing*.009,a+bushing*.013,.004,.003,6)
        stroke(b,"Ink",[p,q],.023,12)
        stroke(b,"Gasket",[p,(.994*d,7.496-MID,5.314)],.021,10)
        along = [(x*d,s-MID,z) for x,s,z in ((.862,7.156,5.291),(.974,7.446,5.227),
                 (1.068,7.973,5.217),(1.119,8.743,5.258))]
        flex(b,"Gasket",along,.033,20)
        moulding(b,"Cabin",.996*d,7.414,4.896,.186,.156,.731,.024)
        moulding(b,"Bezel",.982*d,7.487,4.923,.082,.026,.508,.009)
        for row in range(8):
            u = 4.714+row*.057
            k = "Mask" if row<4 else "Toggle"
            moulding(b,k,.984*d,7.505,u,.049,.019,.036,.006)
            moulding(b,"Panel",.984*d,7.505,u+.025,.031,.013,.005,.001)
            if row>=3:
                ram(b,"Silver",(.984*d,7.512-MID,u),(.984*d,7.549-MID,u+.016),.005,.0029,13)
        # Two footwells, lower hinge lines and adjustable stops.
        moulding(b,"Mask",.59*d,7.419,4.353,.518,.013,.341,.005)
        moulding(b,"Gasket",.587*d,7.57,4.537,.566,.382,.047,.015)
        for i in range(2):
            x = d*(.419+.347*i)
            ram(b,"Panel",(x,7.378-MID,4.208),(x,7.701-MID,4.128),.014,.012)
            for j in range(5):
                u = 7.572-.026*j
                stroke(b,"Lead",[(x-.071,u-MID,4.514),(x+.071,u-MID,4.514)],.0034,7)
        # Trim panels alongside the armrests.
        # The pressure shell contracts below the sill. Keep the inboard
        # face of the console straight and taper only the outboard face.
        first = len(b[0])
        moulding(b,"Bezel",1.015*d,8.09,4.471,.211,1.258,.269,.019)
        for i in range(first,len(b[0])):
            x,y,z = b[0][i]
            f = max(0,min(1,(4.604-z)/.268))
            b[0][i] = (d*(.9095+(abs(x)-.9095)*(1-.496*f)),y,z)
        moulding(b,"Panel",1.014*d,8.09,4.605,.194,1.22,.023,.008)
        for j in range(4):
            u = 7.645+.289*j
            moulding(b,"Console" if j%2 else "Cabin",1.014*d,u,4.621,.171,.275,.018,.004)
            for a in (-1,1):
                x = d*(1.014+.041*a)
                desk_dial(b,x,u-.069,4.629,.021)
                for k in range(3):
                    moulding(b,"Mask" if k else "Toggle",x,u+.038*k,4.639,.043,.024,.026,.003)
        for u in (7.935,8.224):
            stroke(b,"Edge",[(.968*d,u-MID,4.652),(1.066*d,u-MID,4.652)],.0027,8)
    finish(root,"deck-fittings",b)


# Assembly: crew
def crew(root):
    for d in (-1,1):
        b = blank()
        x = .608*d
        # Padded headset on the right-hand seat and belt hardware.
        for side in (-1,1):
            a = x+.171*side
            moulding(b,"Cabin",a,8.939,4.899,.058,.063,.656,.014)
            for h in (4.742,4.78,4.998,5.065):
                ram(b,"Steel",(a,8.956-MID,h),(a,8.979-MID,h),.008,.007,14)
            moulding(b,"Silver",a,8.973,4.9,.069,.029,.093,.009)
            moulding(b,"Seat",a,8.99,4.9,.041,.014,.067,.004)
            ram(b,"Bezel",(a,8.94-MID,4.708),(a,9.01-MID,4.708),.025,.035,28)
        moulding(b,"Wine",x,8.979,5.034,.214,.013,.159,.004)
        for i in range(7):
            w = .173 if i not in (0,3,6) else .124
            moulding(b,"Manila",x,8.987,5.095-i*.0167,w,.002,.0039,.0008)
        moulding(b,"Upholstery",x,8.953,4.726,.241,.071,.264,.029)
        stroke(b,"Gasket",[(x-.115,8.989-MID,4.856),(x+.115,8.989-MID,4.856)],.007,9)
        if d<0:
            # The headset is stowed on the inboard corner.
            f = x+.203
            path = [(f+.094*cos(t),8.899-MID+.101*cos(t),5.213+.155*sin(t))
                    for t in spacing(-.217,pi+.217,61)]
            for tx in (-.009,.009):
                stroke(b,"Mask",[(x0+tx,y0,z0) for x0,y0,z0 in path],.007,11)
            p = Vector(path[0])
            q = Vector(path[-1])
            for k in (-1,1):
                h = p if k==1 else q
                oval(b,"Gasket",h,(.048,.047,.079),28,21)
                oval(b,"Inside",h+Vector((.021*k,.021*k,0)),(.041,.043,.059),31,17)
            flex(b,"Gasket",[p,p+Vector((.046,.084,-.177)),p+Vector((-.057,.159,-.26)),
                             p+Vector((-.057,.193,-.488))],.0042,12)
        finish(root,"pilot-harness",b)

# Assembly: trunnion
def trunnion(root):
    # Straight-ahead steering, static. The folded faces of the strut,
    # working clearances, fasteners and small lines are estimated from
    # gear photographs, including other airframes of the same series.
    b = blank()
    s = 19.202
    y = s-MID

    def stand(x,dy,z):
        return Vector((x,y+dy,z))

    def cap(p,q,r):
        direction = Vector(q).normalized()
        ram(b,"Titanium",p-direction*.009,p+direction*.005,r,r*.994,22)
        ram(b,"Steel",p+direction*.004,p+direction*.009,r*.715,r*.694,6)
        ram(b,"Chrome",p+direction*.008,p+direction*.012,r*.436,r*.371,17)
        ram(b,"Grease",p+direction*.011,p+direction*.014,r*.211,r*.199,13)

    # The steering body, the exposed end of the polished ram and its
    # retaining collars are concentric with the cross-arm.
    for z,r,h,key in [(.881,.127,.081,"Silver"),(.985,.142,.042,"Silver"),
                      (1.64,.128,.559,"Edge"),(2.655,.118,.957,"Edge"),
                      (1.158,.158,.023,"Hub"),(1.184,.161,.01,"Steel"),
                      (1.237,.158,.102,"Hub"),(1.301,.165,.024,"Edge"),
                      (1.32,.147,.014,"Lead"),(1.379,.149,.029,"Silver")]:
        ram(b,key,stand(0,0,z-h*.5),stand(0,0,z+h*.5),r,r,44)
    for j,(u,v) in enumerate(ring_angles(20)):
        p = stand(.151*u,.151*v,1.313)
        ram(b,"Titanium",p,p+Vector((0,0,.007)),.0082,.0082,12)
        ram(b,"Steel",p+Vector((0,0,.006)),p+Vector((0,0,.016)),.0067,.0063,6)
        if j%2:
            cap(stand(.156*u,.156*v,1.222),(u,v,0),.0103)
    for d in (-1,1):
        axis = Vector((d,0,0))
        for x,w,r,mat in [(.136,.069,.084,"Lead"),(.195,.145,.082,"Silver"),
                          (.216,.029,.085,"Steel"),(.226,.012,.086,"Titanium"),
                          (.33,.054,.074,"Hub"),(.367,.021,.08,"Steel"),
                          (.399,.012,.067,"Chrome"),(.412,.017,.048,"Silver")]:
            ram(b,mat,stand(x*d,.012,1.232),stand((x+w)*d,.012,1.232),r,r,31)
        cap(stand(.443*d,.012,1.232),axis,.028)
        for u,v in ring_angles(8):
            cap(stand(.39*d,.012+.059*u,1.232+.059*v),axis,.0086)
        for zz,r in [(1.514,.043),(1.711,.047)]:
            p = stand(d*.137,.151,zz)
            # Join the forged eyes to broad ribs cast into the column.
            # Each rib wraps forward round the cylindrical sleeve, then
            # flares to the full width and height of the rear bush.
            section0 = []
            for dz,g in [(-1,.815),(-.92,.907),(-.72,.975),(-.61,1),
                         (.61,1),(.72,.975),(.92,.907),(1,.815)]:
                row = []
                for t in spacing(0,1,31):
                    a = pi*.5*min(1,t*1.58)
                    off = max(0,(t-.6)*2.5)
                    x = .148*g*sin(a)-.031*off**2
                    u = -.145*g*cos(a)+.168*off
                    row.append(stand(d*x,u,zz+(.014+.057*t**4)*dz))
                section0.append(row)
            surface(b,"Hub",section0,False,flip=d>0)
            for k,edge in enumerate((section0[0],section0[-1])):
                rows = [[pt,stand(pt.x*.363,(pt.y-y)*.438,pt.z)] for pt in edge]
                surface(b,"Silver",rows,False,flip=(d>0)==(k==0))
            contour = [(s+.006,zz-.019),(s+.064,zz-.031),(s+.138,zz-.065),
                       (s+.182,zz-.028),(s+.182,zz+.028),(s+.138,zz+.065),
                       (s+.064,zz+.031),(s+.006,zz+.019)]
            side_panel(b,"Hub",d*.06,contour,.118)
            ram(b,"Hub",p-axis*.116,p+axis*.004,.068,.067,32)
            ram(b,"Titanium",p-axis*.009,p+axis*.016,r*1.25,r*1.19,31)
            ram(b,"Grease",p+axis*.014,p+axis*.018,r*.82,r*.82,28)
            ram(b,"Lead",p+axis*.017,p+axis*.02,r*.491,r*.49,24)
            for a,c in ring_angles(6):
                k = p+Vector((0,.047*a,.047*c))
                ram(b,"Steel",k+axis*.007,k+axis*.021,.0058,.0056,6)
        # The two inclined arms have a recessed web between substantial
        # flanges. Brace bushes seat against the central trunnion.
        a = stand(.129*d,-.029,2.021)
        k = stand(.412*d,-.53,3.584)
        tangent = (k-a).normalized()
        web = tangent.cross(axis).normalized()
        brace = tangent.cross(web).normalized()
        for t1,t2,overflow in ((.047,.281,.004),(.281,.544,.006),
                               (.544,.784,.005),(.784,.945,.002)):
            rowset = []
            for dy,f in [(-.024,.36),(-.016,.77),(0,1),(.015,.77),(.023,.36)]:
                seq = rounded((t1+t2)*.5,0,(t2-t1)-.02-dy*.115,.129*f,.013,.018*f,5,4)
                rowset.append([a.lerp(k,t)+web*q+brace*(.065+dy-overflow) for t,q in seq])
            surface(b,"Edge",rowset,flip=True)
            fan_cap(b,"Edge",rowset[0],True)
            fan_cap(b,"Edge",rowset[-1])
        for offset in (-.077,.077):
            ram(b,"Edge",a+web*offset,k+web*offset,.026,.031,19)
        for span in (.047,.281,.544,.784,.945):
            p = a.lerp(k,span)
            ram(b,"Hub",p-web*.081,p+web*.081,.027,.028,17)
            cap(p+web*.104,web,.012)
        for t in (.193,.42,.614,.836):
            p = a.lerp(k,t)
            ram(b,"Silver",p-tangent*.01,p+tangent*.009,.069,.069,31)
        cap(stand(.223*d,.009,2.037),axis,.047)
        cap(stand(.165*d,.211,1.622),axis,.046)
        # Narrow braided fluid lines return from the two steering
        # actuators to the couplings on the side of the upper leg.
        for j in range(2):
            x = (.114+j*.026)*d
            path = [stand(.234*d,.075,1.237),stand(.25*d,.174,1.237),
                    stand(x,.225+j*.031,1.207),stand(x,.194+j*.024,1.367),
                    stand(x,.174+j*.021,1.438),stand(x,.167+j*.016,1.654),
                    stand(x,.166+j*.016,1.728),stand(x,.16,1.797),
                    stand(x,.132,1.868),stand(.069*d,.094,1.912)]
            flex(b,"Silver" if j else "Lead",path,.0066,10)
            for p in (path[0],path[3],path[6]):
                ram(b,"Steel",p-Vector((0,0,.013)),p+Vector((0,0,.011)),.013,.014,8)
                ram(b,"Bronze",p-Vector((0,0,.004)),p+Vector((0,0,.004)),.015,.015,13)
        flex(b,"Bellows",[stand(.087*d,.174,1.104),stand(.171*d,.384,1.08),
            stand(.115*d,.373,.833),stand(.077*d,.225,.931)],.009,9)
        for z,dy,r in ((.497,.039,.028),(.766,.493,.029),(1.117,.132,.027)):
            cap(stand(.145*d,dy,z),axis,r)
    # Retaining straps along the aft face of the oleo and upper tie.
    for h in (2.42,2.75,3.074,3.352):
        p = stand(0,.202+(h-1.625)*.495,h)
        ram(b,"Lead",p+Vector((0,-.005,-.014)),p+Vector((0,.005,.014)),.107,.107,34)
        for d in (-1,1):
            cap(p+Vector((d*.103,0,0)),(d,0,0),.014)
    # Exposed tie-rod and its channel-section carrier.
    link0 = stand(0,.523,2.233)
    link1 = stand(0,1.148,3.549)
    line = (link1-link0).normalized()
    face = Vector((0,line.z,-line.y))
    for d in (-1,1):
        lateral = Vector((.075*d,0,0))
        a = link0+face*.19+lateral
        h = link1+face*.19+lateral
        ram(b,"Hub",a,h,.018,.019,16)
        for t in spacing(0,1,9):
            q = a.lerp(h,t)
            ram(b,"Titanium",q-line*.01,q+face*.032+line*.005,.012,.011,6)
            ram(b,"Lead",q+face*.018,q-face*.125,.013,.018,10)
        for t in (.013,.522,.911):
            q = a.lerp(h,t)
            cap(q+Vector((d*.017,0,0)),(d,0,0),.013)
    axis = Vector((1,0,0))
    for t in (.015,.525,.917):
        p = link0.lerp(link1,t)
        q = p+face*.186
        ram(b,"Hub",q-axis*.084,q+axis*.084,.022,.022,16)
        ram(b,"Hub",q,p+face*.065,.031,.038,16)
        ram(b,"Rivet",q+face*.013,q+face*.031,.012,.011,6)
    # Twin hydraulic lines with service loops at the steering joint.
    for j in range(2):
        side = .044*j
        points = [stand(-.287-side,.049,1.24),stand(-.392,.213,1.167),
                  stand(-.172,.29,1.135),stand(-.165,.216,1.29+side),
                  stand(-.189,.171,1.437),stand(.011,.257,1.324+side),
                  stand(.123,.219,1.352+side),stand(.215,.186,1.385+side),
                  stand(.322,.133,1.346),stand(.271+side,.067,1.246)]
        flex(b,"Titanium" if j==0 else "Silver",points,.007,10)
        for p in (points[0],points[-1]):
            ram(b,"Steel",p-face*.013,p+face*.019,.017,.012,6)
    for index,zz in enumerate((1.863,2.036,2.124,2.197,2.25)):
        q = stand(0,.212+(zz-1.625)*.501,zz)
        t = Vector((0,.448,.894))
        rad = .077 if index<2 else .12
        ram(b,"Hub",q-t*.015,q+t*.015,rad,rad,38)
        ram(b,"Steel",q-t*.004,q+t*.004,rad+.002,rad+.002,37)
    # Raised inspection plate with etched bands and four corner fixings.
    for f,mat,off in [(1,"Rivet",.16),(.943,"Bronze",.1616)]:
        strips = []
        for z in spacing(-.052*f,.052*f,13):
            strips.append([stand(off*sin(a),-off*cos(a),1.234+z) for a in spacing(-.512*f,.512*f,23)])
        surface(b,mat,strips,False,True)
    for a in (-.443,.443):
        for z in (1.192,1.276):
            cap(stand(.162*sin(a),-.162*cos(a),z),(sin(a),-cos(a),0),.0045)
    for z,l in [(1.249,.295),(1.228,.207),(1.209,.268)]:
        stroke(b,"Rivet",[stand(.164*sin(t),-.164*cos(t),z) for t in spacing(-.303,l,11)],.0016,6)
    finish(root,"nose-steering-gear",b)

# Assembly: brake_lines
def brake_lines(root):
    # Servicing detail on the inboard faces of both four-wheel trucks.
    for d in (-1,1):
        b = blank()
        x,y = d*3.86,37.392-MID
        axis = Vector((-d,0,0))
        def pos(u,v,h):
            return Vector((x-d*u,y+v,h))

        def bush(p,r):
            for offset,rad,key,n in ((-.009,1,"Silver",24),(.005,.673,"Lead",6),(.013,.473,"Steel",14)):
                ram(b,key,p+axis*offset,p+axis*(offset+.013),rad*r,rad*r,n)

        # A rounded shroud between the pairs of wheels. Its removable
        # cover is visible from the outside of each truck.
        rows = []
        for z,w,l,r in ((.321,.143,.133,.059),(.34,.255,.208,.09),
                        (.388,.391,.292,.133),(.46,.481,.353,.15),
                        (.55,.511,.376,.151),(.685,.516,.381,.134),
                        (.741,.52,.39,.114),(.784,.527,.391,.105),
                        (.811,.546,.395,.097),(.971,.552,.395,.091),
                        (1.012,.545,.391,.091),(1.042,.508,.361,.091),
                        (1.056,.446,.327,.086),(1.067,.372,.311,.077)):
            rows.append([(u,v,z) for u,v in rounded(x,y,w,l,r,r,12)])
        surface(b,"Hub",rows,flip=True,caps=True)
        moulding(b,"Leadplate",x+d*.268,37.392,.811,.031,.236,.424,.012)
        moulding(b,"Pylon",x+d*.281,37.392,.811,.019,.209,.402,.007)
        for dz in (-.169,-.045,.053,.169):
            for dv in (-.088,.088):
                p = pos(-.288,dv,.811+dz)
                ram(b,"Titanium",p+axis*.003,p-axis*.006,.006,.005,7)
        for v in (-1,1):
            p = pos(-.211,.189*v,.982)
            q = pos(-.136,.594*v,1.048)
            ram(b,"Hub",p,q,.043,.034,22)
            bronze_joint(b,p,.067,.054,"Hub")
            bronze_joint(b,q,.056,.061,"Hub")
            bronze_joint(b,pos(-.272,.189*v,.982),.018,.036,"Lead")
            ram(b,"Silver",p-axis*.021,pos(-.172,.248*v,.943),.022,.011,12)
            ram(b,"Titanium",pos(.141,.139*v,.985),pos(.212,.139*v,.985),.032,.031,15)
            bush(pos(.211,.139*v,.985),.027)
        for v in (.012,.145):
            ram(b,"Silver",pos(.231,v,.85),pos(.165,v,.747),.019,.029,19)
            ram(b,"Titanium",pos(.22,v,.914),pos(.121,v,1.008),.022,.027,17)
            bush(pos(.248,v,.9),.019)
        for a,h,r in [(1.177,.228,.131),(1.447,.289,.171),(1.786,.161,.18),
                      (2.105,.294,.166),(2.446,.38,.15),(2.889,.243,.154)]:
            ram(b,"Leadplate",pos(0,0,a),pos(0,0,a+h),r,r,43)
        for zz,r in [(1.115,.162),(1.389,.189),(1.702,.183),(1.895,.197),
                     (2.269,.173),(2.553,.165),(2.958,.163),(3.166,.147)]:
            ram(b,"Steel",pos(0,0,zz-.011),pos(0,0,zz+.011),r,r,38)
            for e in (-1,1):
                bush(pos(.849*r,e*r*.436,zz),.012)
        for z0,z1,r in [(1.082,1.131,.164),(1.388,1.764,.184),(1.833,2.041,.191),
                         (2.041,2.44,.169),(2.442,2.531,.178),(2.577,3.473,.162)]:
            ram(b,"Leadplate",pos(0,0,z0),pos(0,0,z1),r,r+.007,51)
        # Polished tubes entering a pair of fittings on a bracket.
        for v in (.012,.145):
            for start,end,r,key in [(.859,1.158,.021,"Titanium"),(1.15,1.83,.013,"Silver"),
                                    (1.082,1.125,.027,"Lead"),(1.489,1.51,.021,"Steel"),
                                    (1.658,1.676,.018,"Steel"),(1.785,1.829,.019,"Titanium")]:
                ram(b,key,pos(.213,v,start),pos(.213,v,end),r,r,19)
            for z in (1.102,1.49):
                ram(b,"Titanium",pos(.095,.07,z),pos(.211,v,z),.026,.021,16)
                bush(pos(.231,v,z),.012)
        for j in range(2):
            u,v = .204+.02*j,-.083-j*.046
            p = [pos(.089,v,2.25),pos(u,v,2.16),pos(u,v,1.77),
                 pos(u,v,1.59),pos(u,v,1.538),pos(.167,v,1.501),pos(.088,v,1.503)]
            flex(b,"Chrome" if j else "Bellows",p,.0088)
            for z in (1.503,2.25):
                ram(b,"Titanium",pos(.081,v,z),pos(.164,v,z),.021,.018,14)
                ram(b,"Silver",pos(.146,v,z),pos(.173,v,z),.017,.015,6)
            for z in (1.81,1.565,1.676):
                ram(b,"Lead",pos(u,v,z-.014),pos(u,v,z+.014),.014,.013,8)
        flex(b,"Steel",[pos(.209,.012,1.811),pos(.217,.01,2.003),
                        pos(.271,-.118,2.002),pos(.169,-.095,1.932)],.011)
        # The pale gauge housing with its dark vertical slot.
        moulding(b,"Edge",x-d*.214,37.517,1.664,.104,.126,.373,.016)
        contour = rounded(37.516,1.678,.04,.177,.017,.018,6)
        side_panel(b,"Inside",x-d*.267,contour,.004)
        side_panel(b,"Primer",x-d*.27,rounded(37.516,1.676,.011,.086,.004,.006,4),.004)
        for yy,zz in ((.085,1.821),(.174,1.821),(.085,1.501),(.174,1.501)):
            bush(pos(.267,yy,zz),.009)
        # Grease points and hollow pins at the top and bottom stays.
        for v in (-1,1):
            z = 2.45-v*.422
            p = pos(.186,.148*v,z)
            ram(b,"Titanium",p-axis*.121,p,.064,.057,24)
            bush(p,.047)
            for j in (-1,1):
                q = pos(.127,-.08*v,z+j*.084)
                ram(b,"Hub",q,p-axis*.051,.016,.029,15)
            for zz in (1.23,1.464,2.342):
                ram(b,"Steel",pos(.114,.123*v,zz),pos(.157,.181*v,zz),.019,.016,13)
                bush(pos(.161,.178*v,zz),.012)
            # Articulated-looking lugs on the fore and aft ends of the bogie.
            p = pos(.121,.596*v,1.027)
            q = pos(.121,.161*v,1.109)
            ram(b,"Leadplate",p,q,.035,.041,19)
            ram(b,"Hub",p,p+axis*.061,.04,.036,21)
            bush(p+axis*.062,.031)
            bush(q+axis*.027,.026)
            flex(b,"Bellows",[p+axis*.024,pos(.198,.631*v,1.143),pos(.167,.271*v,1.295),
                               pos(.091,.232*v,1.297),pos(.085,.201*v,1.297),
                               pos(.111,.176*v,1.216),pos(.111,.117*v,1.128)],.008)
        # Skin fasteners on the door return, a recessed channel and latch.
        for z in spacing(1.781,3.537,35):
            s0 = 36.47-.089*(z-1.781)
            for u in (s0,s0+.021):
                bush(pos(-.213,u-37.392,z),.0041)
        for s0 in (36.447,37.284):
            ram(b,"Primer",pos(-.19,s0-37.392,1.785),pos(-.19,s0-37.392,3.548),.021,.023,15)
        for zz in (1.819,2.321,2.437,2.963,3.08):
            p = pos(-.178,-.499,zz)
            q = pos(.041,-.151,2.387 if zz<2.92 else 2.933)
            if zz<2:
                q = pos(-.194,-.699,1.719)
                ram(b,"Primer",q-axis*.054,q+axis*.016,.032,.028,15)
                bush(q+axis*.012,.017)
            ram(b,"Titanium",p,q,.009,.012,11)
            ram(b,"Primer",p-axis*.054,p+axis*.016,.035,.023,14)
            bush(p+axis*.013,.016)
        finish(root,"inboard-fittings",b)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Treat the retractable visor and fixed screens as independent layers.
    # Keep dial markings, lights, and flag colours legible at inspection distance.
    apply_finishes(root, [
        layer("Pearl White Porcelain", "paint", .051, .286, .264, coat=(.621,.129), pitch=3.146),
        layer("Porcelain2 Radome", "paint", .06, .337, .281, coat=(.51,.157), pitch=2.063),
        layer("Speed Navy Cranberry Flag Titles", "paint", .126, .28, .247, coat=(.586,.134), pitch=2.844),
        layer("Fairing Flap Pylon Cloud", "paint", .133, .37, .315, coat=(.38,.172)),
        layer("Edge Leadplate Lead", "alloy", .668, .447, .363),
        layer("Seam Score", "trim", .198, .473),
        layer("Bellows", "rubber", .051, .647, .493),
        layer("Gasket Mouth Dark Inside Mask", "trim", .042, .706),
        layer("Mullion Steel Rivet Amber", "alloy", .813, .418, .395),
        layer("Visor", "glass", .452, .107, coat=(.669,.072)),
        layer("Glass", "glass", .352, .09, coat=(.711,.05)),
        layer("Tint Heat", "glass", .377, .112, coat=(.652,.069)),
        layer("Window Sheer", "glass", .327, .133, coat=(.578,.077)),
        layer("Silver", "alloy", .92, .316, .367),
        layer("Titanium", "alloy", .881, .386, .411),
        layer("Liner Carbon", "satin", .423, .619, .329),
        layer("Silence", "liner", .232, .742, .556),
        layer("Hot", "temper", .829, .491, .564, pitch=.98),
        layer("Trail", "temper", .752, .574, .651, pitch=.771),
        layer("Rubber", "rubber", .011, .822, .698, colour="292b2d"),
        layer("Tread", "rubber", .016, .858, .835, colour="373838"),
        layer("Grease Letter", "trim", .059, .644),
        layer("Enamel Hub", "paint", .359, .455, .329, coat=(.301,.194)),
        layer("Brake", "alloy", .632, .677, .481),
        layer("Chrome", "chrome", .977, .117),
        layer("Primer Cabin", "satin", .091, .731, .349),
        layer("Console Panel", "paint", .186, .55, .281, coat=(.091,.218), pitch=.416),
        layer("Bezel Bronze Toggle", "alloy", .57, .463, .361, pitch=.247),
        layer("Dial", "trim", .153, .326, coat=(.174,.207)),
        layer("Upholstery Seat", "weave", .015, .88, .619, pitch=.069),
    ])
