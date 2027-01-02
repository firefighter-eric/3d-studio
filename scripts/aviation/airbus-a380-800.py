"""Airbus A380-800, A6-EOE at the 2023 livery change. External study in metres.
Longitudinal stations increase from nose to tail. MRW / forward CG ground attitude.
Reference drawings and limitations are listed in airbus-a380-800.json.
"""
from math import pi, tau, sin, cos, sqrt, radians, atan2
from mathutils import Vector

LENGTH = 70.50  # end of the centre body, short of the swept stabilisers
MID = 72.73*.5
BODY_ROWS = [(0,.05,16),(.05,.67,25),(.67,1.48,29),(1.48,3.99,208),
             (3.99,7.6,48),(7.6,14.5,57),(14.5,45,61),(45,54.5,58),
             (54.5,59,44),(59,64.5,37),(64.5,68.3,38),(68.3,70.5,36)]
GLASS_END = 4.0
PRESSURE_JOINTS = [(4.76,.003,"Score"),(7.1,.003,"Edge"),(13.931,.004,"Edge"),
                   (18.39,.003,"Score"),(29.114,.003,"Score"),(42.732,.003,"Score"),
                   (48.85,.003,"Edge"),(55.12,.004,"Score"),(58.04,.005,"Score"),
                   (66.58,.004,"Score"),(68.47,.008,"Seam")]
MAIN_DOORS = [(6.32,5.10),(16.50,5.12),(32.68,5.15),(44.74,5.18),(53.63,5.20)]
UPPER_DOORS = [(20.94,7.87),(40.3,7.91),(49.19,7.94)]

# sRGB paint, metallicity, roughness, optional clear coat and emission.
PAINT = {
    "Porcelain": ("f4f5f6",.11,.247,.44), "Radome": ("eff0f1",.075,.269,.39),
    "Fairing": ("e9ecef",.105,.291,.365), "Pylon": ("e5e8eb",.13,.315,.33),
    "Belly": ("e1e6ec",.12,.31,.28), "Flap": ("d7dce2",.3,.33,.18),
    "Seam": ("697580",.31,.46), "Score": ("a0a7af",.25,.36),
    "Edge": ("bcc2c9",.52,.32), "Gasket": ("23272c",.06,.57),
    "Silver": ("c9cfd5",.815,.234), "Titanium": ("9ca2a8",.87,.28),
    "Steel": ("696e76",.79,.29), "Chrome": ("f7f7f7",.97,.125),
    "Rivet": ("8d949c",.7,.42), "Dark": ("181d24",.19,.51),
    "Ink": ("22232b",.11,.315), "Carmine": ("cd1224",.095,.256,.37),
    "Wine": ("a6202c",.1,.315), "Red": ("d70b24",.093,.26,.37), "Ruby": ("b30721",.1,.29,.34),
    "Claret": ("85051b",.13,.31,.3), "Scarlet": ("ee1d30",.11,.3,.3),
    "Gold": ("c69b5e",.58,.279,.34), "DarkGold": ("815936",.55,.294,.28),
    "Saffron": ("dfb572",.48,.315,.31), "Pearl": ("f8fbfa",.17,.251,.44),
    "Aqua": ("008447",.14,.26,.37), "Jade": ("00623c",.16,.29,.33),
    "Leaf": ("10a565",.16,.29,.34), "Graphite": ("151820",.155,.26,.32),
    "Slate": ("383e47",.19,.3,.33), "CarbonBlack": ("0b0d16",.17,.29,.35),
    "Cloud": ("c3cbd1",.19,.295,.38),
    "Window": ("162636",.33,.142,.58), "Sheer": ("495968",.24,.18,.4),
    "Shade": ("a9b2b9",.19,.22,.43), "Mullion": ("e2e3df",.62,.29), "Cockpit": ("263447",.18,.084,.67),
    "Heat": ("453b3f",.39,.12,.58), "Silk": ("45443f",.17,.325),
    "Rubber": ("26252a",.018,.7), "Tread": ("313034",.024,.73),
    "Letter": ("39393b",.091,.59), "Grease": ("15161a",.067,.68),
    "Brake": ("544e45",.52,.49), "Hub": ("cbc8be",.41,.38),
    "Seat": ("737580",.057,.575), "Cabin": ("2b3440",.16,.53), "Lamp": ("ffefce",.15,.19,.34,1.05),
    "NavRed": ("fc181c",.19,.18,.26,.72), "NavGreen": ("13d6a1",.19,.15,.29,.63),
    "Carbon": ("343941",.49,.26), "Spinner": ("252936",.36,.28,.22),
    "Hot": ("766960",.83,.285), "Trail": ("514b4c",.83,.38),
    "Liner": ("4c545f",.54,.47), "Silence": ("242630",.2,.545),
    "Amber": ("c0883d",.64,.41), "Mouth": ("101319",.083,.62),
}

# Assembly helpers
# Airliner tools

def stations():
    # s, half width, keel, crown, rise of the centre above the beam.
    # The keel is the cylindrical shell, excluding the ventral fillet.
    return [
        (0,.002,4.738,4.742,0),(.004,.078,4.666,4.832,0),(.02,.182,4.577,4.953,0),
        (.05,.289,4.488,5.081,0),(.10,.415,4.385,5.228,.008),
        (.2,.602,4.247,5.454,.017),(.3,.745,4.125,5.621,.038),
        (.5,.981,3.94,5.893,.087),(.75,1.194,3.755,6.166,.111),
        (1,1.37,3.615,6.388,.144),(1.25,1.52,3.493,6.57,.17),
        (1.5,1.65,3.387,6.736,.216),(1.73,1.754,3.304,6.889,.254),
        (2,1.871,3.216,7.119,.316),(2.25,1.973,3.144,7.346,.38),
        (2.5,2.068,3.079,7.572,.426),(2.75,2.155,3.018,7.798,.472),
        (3,2.238,2.967,8.017,.514),(3.5,2.386,2.877,8.412,.55),
        (4,2.519,2.802,8.75,.539),(4.5,2.637,2.735,9.042,.494),
        (5,2.748,2.679,9.283,.434),(5.5,2.84,2.626,9.491,.366),
        (6,2.913,2.583,9.674,.303),(7,3.06,2.506,9.961,.225),
        (8,3.19,2.442,10.171,.151),(9,3.297,2.396,10.334,.11),
        (10,3.39,2.364,10.47,.084),(12,3.519,2.339,10.675,.074),
        (14,3.564,2.338,10.742,.072),(15.55,3.57,2.34,10.751,.073),
        (45,3.57,2.402,10.814,.074),(47,3.57,2.44,10.818,.072),
        (48,3.57,2.548,10.82,.062),(49,3.57,2.708,10.824,.055),
        (50,3.564,2.885,10.827,.041),(51,3.536,3.062,10.83,.023),
        (52,3.476,3.241,10.797,.004),(53,3.38,3.422,10.748,-.033),
        (54,3.268,3.607,10.681,-.064),(55,3.131,3.795,10.597,-.074),
        (56,2.956,3.992,10.502,-.063),(57,2.748,4.196,10.397,-.051),
        (58,2.518,4.41,10.292,-.04),(59,2.306,4.623,10.188,-.026),
        (60,2.13,4.842,10.078,-.002),(61,1.987,5.065,9.971,.021),
        (62,1.864,5.292,9.865,.077),(63,1.735,5.527,9.762,.11),
        (64,1.608,5.783,9.659,.13),(65,1.477,6.053,9.557,.127),
        (66,1.342,6.331,9.45,.111),(67,1.171,6.624,9.348,.08),
        (68,.893,6.922,9.238,.017),(68.5,.777,7.072,9.19,-.012),
        (68.89,.694,7.189,9.15,-.024),(69.32,.608,7.318,9.098,-.045),
        (69.8,.54,7.462,9.05,-.056),(70.5,.475,7.675,8.979,-.048),
    ]


def fus(s):
    if "sections" not in workshop:
        workshop["sections"] = stations()
        workshop["samples"] = {}
    cache = workshop["samples"]
    if s not in cache:
        cache[s] = profile(workshop["sections"],s)
    return cache[s]


def nose_join(t):
    return 1.38+.262*sin(t)+.141*cos(t)**2


def body_panel(s,t):
    return "Radome" if s<nose_join(t) else "Porcelain"

def pane_position(x,z):
    lo,hi = 1.56,5.3
    for i in range(21):
        s = (lo+hi)*.5
        if cabin(1,s,z)[0] < x:
            lo = s
        else:
            hi = s
    return (s,math.degrees(theta_at(s,z)))


def glass_paths():
    # Convert curved corners laid out in front elevation to the tangential
    # coordinates of the pressure shell, while keeping a slender central post.
    shapes = [
        [(.064,6.867),(.198,6.868),(.712,6.91),(.883,6.922),
         (.931,6.925),(.93,6.981),(.915,7.035),
         (.888,7.137),(.841,7.309),(.809,7.405),
         (.791,7.46),(.76,7.481),(.691,7.474),
         (.526,7.457),(.225,7.417),(.111,7.403),
         (.057,7.396),(.042,7.375),(.042,7.316),
         (.042,7.153),(.042,7.074),(.044,6.94),
         (.044,6.89),(.048,6.867),(.064,6.867)],
        [(1.05,6.928),(1.19,6.87),(1.442,6.764),(1.62,6.703),
         (1.688,6.68),(1.718,6.712),(1.661,6.811),
         (1.57,6.968),(1.365,7.314),(1.275,7.423),
         (1.209,7.503),(1.185,7.511),(1.117,7.506),
         (1.04,7.5),(.963,7.49),(.92,7.486),
         (.872,7.482),(.86,7.433),(.887,7.336),
         (.911,7.254),(.958,7.098),(.989,7.008),
         (1.001,6.973),(1.019,6.94),(1.05,6.928)],
        [(1.774,6.735),(1.823,6.739),(1.886,6.769),(1.924,6.793),
         (1.971,6.821),(1.952,6.86),(1.918,6.919),
         (1.824,7.081),(1.72,7.254),(1.621,7.38),
         (1.57,7.445),(1.52,7.489),(1.448,7.496),
         (1.412,7.5),(1.368,7.507),(1.327,7.503),
         (1.288,7.499),(1.295,7.476),(1.337,7.415),
         (1.422,7.293),(1.645,6.96),(1.73,6.79),
         (1.748,6.754),(1.761,6.735),(1.774,6.735)],
    ]
    return [[pane_position(x,z) for x,z in bezier(p,9)[:-1]] for p in shapes]


def lifting_stations(k):
    # span station, leading and trailing edges, their elevations,
    # thickness, camber, closing radius, control cut (set below).
    # The wing is in the loaded attitude. The outer panels droop relative
    # to the general-arrangement outline drawn at lighter ramp weight.
    if k=="wing":
        return [
            (2.59,17.67,36.93,4.24,3.22,2.365,.23,.026,0),
            (3.53,19.21,36.93,4.33,3.31,2.21,.211,.024,0),
            (4.17,19.71,37.08,4.39,3.38,2.087,.183,.022,0),
            (6.21,21.389,37.62,4.58,3.62,1.795,.155,.021,0),
            (9.82,24.37,38.59,4.971,4.454,1.382,.124,.021,0),
            (11.28,25.575,38.98,5.149,4.663,1.186,.122,.019,0),
            (14.2,27.98,40.18,5.482,5.025,1.021,.111,.018,0),
            (16,29.36,40.91,5.643,5.273,.922,.107,.017,0),
            (19.5,31.936,42.34,5.811,5.537,.791,.096,.015,0),
            (23.7,35.03,44.05,6.056,5.783,.683,.086,.014,0),
            (26.07,36.772,45.021,6.135,5.94,.6,.08,.014,0),
            (29.31,39.157,46.394,6.207,6.07,.508,.074,.013,0),
            (33.1,41.941,48.033,6.274,6.245,.449,.058,.012,0),
            (37.2,44.953,49.811,6.323,6.403,.361,.046,.011,0),
            (38.42,45.85,50.34,6.353,6.46,.301,.034,.011,0),
            (38.78,46.18,50.496,6.388,6.48,.286,.032,.011,0),
            (39.172,46.663,50.667,6.423,6.50,.260,.029,.01,0),
            (39.418,47.127,50.776,6.455,6.514,.237,.025,.009,0),
            (39.59,47.61,50.849,6.484,6.52,.209,.021,.009,0),
            (39.734,48.37,50.917,6.507,6.531,.161,.018,.008,0),
            (39.827,49.16,50.968,6.532,6.535,.108,.011,.007,0),
        ]
    if k=="tail":
        return [
            (.95,58.37,67.81,7.391,7.596,1.09,.038,.024,0),
            (2.5,59.515,68.37,7.566,7.694,.939,.033,.021,0),
            (5,61.43,69.282,7.887,7.991,.749,.028,.02,0),
            (8,63.717,70.363,8.264,8.347,.552,.023,.017,0),
            (12,66.77,71.803,8.774,8.823,.393,.015,.014,0),
            (13.69,68.062,72.414,9,9.019,.305,.012,.012,0),
            (14.468,69.194,72.61,9.073,9.11,.214,.01,.011,0),
            (14.94,71.022,72.713,9.108,9.125,.124,.008,.01,0),
            (15.185,72.47,72.73,9.124,9.127,.039,.002,.007,0),
        ]
    return [
        (9.28,52.54,66.0,0,0,1.196,0,.035,0),
        (10.45,53.94,66.455,0,0,1.179,0,.032,0),
        (10.81,54.876,66.61,0,0,1.138,0,.031,0),
        (11.27,55.638,66.825,0,0,1.062,0,.029,0),
        (12.15,56.484,67.227,0,0,.986,0,.028,0),
        (16.35,60.534,69.142,0,0,.768,0,.025,0),
        (19.56,63.632,70.60,0,0,.619,0,.02,0),
        (21.92,65.91,71.698,0,0,.512,0,.017,0),
        (23.46,67.395,72.393,0,0,.443,0,.016,0),
        (23.847,67.801,72.571,0,0,.402,0,.015,0),
        (24.024,68.118,72.649,0,0,.372,0,.014,0),
        (24.104,68.466,72.689,0,0,.323,0,.013,0),
        (24.156,68.847,72.71,0,0,.242,0,.011,0),
        (24.17,69.243,72.682,0,0,.152,0,.009,0),
    ]


def hinge_station(k,x,record):
    a,b = record[:2]
    if k=="tail":
        h = 64.578+.482*x
    elif k=="fin":
        h = 63.11+.636*(x-10.78)
    elif x<11.29:
        h = 34.275+.268*x
    elif x<25.711:
        h = 37.21+.391*(x-11.29)
    else:
        h = 42.99+.506*(x-25.711)
    return [*record[:-1],max(.3,min(.966,(h-a)/(b-a)))]


def engine_centres():
    # x, forward-most station and nominal axis height in the selected
    # attitude. The spinner sits behind the rolled aluminium intake lip.
    return [(14.80,22.23,3.00758),(25.70,29.94,3.85758)]


def case_point(s,t,off=0):
    if "case" not in workshop:
        workshop["case"] = [
            (.165,1.581,1.606,-.165,-.028),(.176,1.628,1.65,-.165,-.026),
            (.213,1.681,1.71,-.161,-.025),(.321,1.732,1.778,-.146,-.024),
            (.60,1.776,1.825,-.117,-.021),(1.04,1.816,1.878,-.069,-.019),
            (1.5,1.86,1.918,0,-.012),(2.29,1.895,1.947,0,-.002),
            (2.68,1.9,1.95,0,0),(3.24,1.894,1.948,0,.009),
            (3.68,1.875,1.913,0,.015),(4.18,1.843,1.854,.008,.018),
            (5.01,1.74,1.731,.019,.021),(5.82,1.611,1.589,.024,.027),
            (6.20,1.533,1.506,.031,.03)]
        workshop["radii"] = {}
    if s not in workshop["radii"]:
        workshop["radii"][s] = profile(workshop["case"],s)
    r,h,rake,z = workshop["radii"][s]
    return ((r+off)*cos(t),s+rake*sin(t),z+(h+off)*sin(t))


def gp_nacelle():
    # Going forward along the bypass duct, over the lip into the flared
    # external fan cowl and back to the nozzle. All dimensions in metres.
    rings = [(6.2,1.505,.031,.03,"Titanium"),(6.173,1.473,.031,.029,"Steel"),
             (5.911,1.452,.024,.022,"Liner"),(5.378,1.433,.023,.018,"Liner"),
             (4.335,1.434,.018,.011,"Silence"),(3.5,1.466,0,0,"Silence"),
             (2.95,1.48,0,.001,"Silence"),(2.086,1.482,0,0,"Steel"),
             (1.54,1.486,0,0,"Silence"),(1.50,1.486,0,0,"Steel"),
             (1.48,1.486,0,0,"Liner"),(.95,1.471,-.045,-.009,"Liner"),
             (.64,1.469,-.112,-.016,"Steel"),(.592,1.469,-.118,-.016,"Titanium"),
             (.41,1.476,-.137,-.019,"Silver"),(.287,1.491,-.15,-.022,"Silver"),
             (.211,1.508,-.161,-.026,"Silver"),(.175,1.544,-.165,-.028,"Silver")]
    names = []
    rows = []
    for s,r,rake,z,mat in rings:
        names.append(mat)
        rows.append([(r*c,s+rake*v,z+r*v) for c,v in ring_angles(180)])
    for s in [.165,.166,.169,.176,.19,.213,.264,.304,.338,.358]+spacing(.38,6.20,81):
        names.append("Silver" if s<.38 else "Porcelain" if s<6.104 else "Titanium")
        rows.append([case_point(s,i*tau/180) for i in range(180)])
    skin0 = blank()
    surface(skin0,"Porcelain",rows+[rows[0]])
    for i,mat in enumerate(names):
        skin0[2][180*i:180*i+180] = [mat]*180
    return skin0


def gp_core():
    b = blank()
    rear_duct(b,[(2.51,.36),(2.74,.648),(3.163,.94),(4.15,1.082),(5.372,1.156),
                 (5.572,1.136),(6.17,1.005),(6.32,.958),(6.446,.913),(6.517,.877),
                 (6.54,.835),(6.551,.818),(6.976,.736),(7.104,.7),(7.119,.67),
                 (6.996,.635),(6.225,.609),(6.207,.477)],
              ["Gasket","Steel","Liner","Silence","Steel","Dark","Hot","Hot","Trail",
               "Titanium","Steel","Titanium","Chrome","Silver","Trail","Gasket","Mouth"])
    rear_duct(b,[(6.204,.468),(6.472,.527),(6.882,.48),(7.114,.406),
                 (7.891,.171),(8.226,.074),(8.277,.057),(8.31,.021),(8.309,.002)],
              ["Steel","Trail","Hot","Trail","Hot","Steel","Titanium","Mouth"])
    for s,r in ((6.372,.947),(6.914,.758),(7.094,.707),(7.198,.388),(8.051,.134)):
        turn(b,"Steel",[(s-.018,r-.011),(s-.011,r+.003),(s+.006,r+.004),(s+.011,r-.011)])
    for i in range(32):
        th = tau*(i+.5)/32
        stroke(b,"Rivet",[(cos(th)*r,s,sin(th)*r) for s,r in
                          [(6.53,.84),(6.65,.809),(6.831,.776),(6.972,.745)]],.005,8)
        for s,r in ((6.609,.815),(6.964,.746)):
            oval(b,"Chrome",(cos(th)*r,s,r*sin(th)),(.009,.008,.009),9,5)
    return b


def gp_panels(inner):
    b = blank()
    # The inner pair has a reverser sleeve and three inspection latches
    # on each side. The outboard bypass cowls have a simpler aft fairing.
    joints = [(.38,.006,"Steel"),(1.5,.01,"Seam"),(1.535,.004,"Edge"),
              (3.68,.01,"Seam"),(3.726,.004,"Score"),(6.12,.005,"Steel")]
    if inner:
        joints.extend([(5.53,.009,"Seam"),(5.579,.005,"Score")])
    for s,r,mat in joints:
        stroke(b,mat,[case_point(s,t,.003) for t in spacing(0,tau,176)[:-1]],r,8,True)
    for t in (1.33,1.81,4.537,4.888):
        stroke(b,"Score",[case_point(s,t,.002) for s in spacing(.38,6.112,64)],.006,9)
    for a in (0,pi):
        hatches = [(3.196,-.04,.452,.218),(1.872,-.631,.28,.117)]
        if inner:
            hatches.extend([(4.765,t,.262,.158) for t in (-.78,0,.78)])
        else:
            hatches.extend([(5.486,.548,.196,.107)])
        for s,t,w,h in hatches:
            t += a
            edge = rounded(s,t,w,h,.058,.029,7,4)
            stroke(b,"Seam",[case_point(y,z,.005) for y,z in edge],.008,9,True)
            if s>4.0:
                rows = [[case_point(s+f*(y-s),t+f*(z-t),.004) for y,z in edge]
                        for f in (.01,.36,.61,.912)]
                surface(b,"Titanium" if not inner else "Gasket",rows)
                stroke(b,"Silver",[case_point(s+.01,t+v,.007) for v in spacing(-.042,.042,6)],.026,16)
            for sign in (-1,1):
                p = case_point(s+w*.318*sign,t+h*.399,.01)
                oval(b,"Rivet",p,(.009,.009,.009),8,5)
        # Inlet danger line, swept arrow, red zone and individual placard rules.
        for sg in (1,-1):
            t = a+sg*.613
            stroke(b,"Carmine",[case_point(1.716,k,.004) for k in spacing(t-.151,t+.123,18)],.0075)
            stroke(b,"Wine",[case_point(k,t,.004) for k in (1.59,1.713,1.821)],.013)
            for e in (-1,1):
                stroke(b,"Carmine",[case_point(1.6,t+e*.023,.005),case_point(1.664,t,.005)],.009)
            for j in range(6):
                u = t+(.041+j*.012)*sg
                stroke(b,"Wine" if j==0 else "Score",[case_point(s,u,.005) for s in
                       (1.753,1.893 if j%3!=1 else 1.868)],.0056,7)
    for s in (.431,1.455,3.618):
        for i in range(70):
            oval(b,"Rivet",case_point(s,i*tau/70,.004),(.006,.006,.006),7,4)
    for t in (4.625,4.8):
        for s in (1.804,2.21,2.717,3.416,4.32,4.71,5.14):
            outline = rounded(s,t,.181,.066,.033,.018,5,2)
            stroke(b,"Seam",[case_point(y,z,.002) for y,z in outline],.005,7,True)
            stroke(b,"Titanium",[case_point(s+q,t,.003) for q in (-.065,0,.065)],.012,10)
    return b


def gp_pylon(x,s,z):
    # Fair the forward pylon into the upper cowl. The aft end is
    # suspended under the wing and passes into a longer trailing shoe.
    b = blank()
    u = section("wing",x)[0]-s
    h = section("wing",x)[2]-z
    inner = x<20
    table = [(1.85,.0,1.881,.04,.05),(1.977,.0,1.965,.267,.106),
             (2.33,.0,1.996,.383,.183),(2.91,.0,1.988,.393,.271),
             (3.765,.0,1.872,.385,.436),(4.84,.0,1.741,.36,.57),
             (5.478,.0,1.681,.351,.648),(6.12,.0,1.651,.348,.724)]
    if not inner:
        table[-2] = (5.478,.0,1.663,.35,.55)
        table[-1] = (6.12,.0,1.585,.334,.59)
    table += [(u+.86,.0,.67*h,.333,.368*h),(u+1.50,.0,.63*h,.32,.338*h),
              (u+2.27,.0,.674*h,.283,.279*h),(u+3.18,.0,.706*h,.243,.192*h),
              (u+4.03,.0,.732*h,.182,.137*h),(u+4.74,.0,.757*h,.04,.047*h)]
    for i,row in enumerate(table):
        k,y,cz,w,h = row
        table[i] = (k+MID,y,cz,w,h)
    pod(b,"Pylon",table,56,67)
    for k in (2.674,3.745,4.667,5.838,u+2.36,u+3.875):
        y,c,w,t = profile(table,k+MID)
        stroke(b,"Score",[(w*a,k,c+t*v) for a,v in ring_angles(67)],.006,7,True)
    for f in (1,-1):
        run = []
        for k in spacing(1.99,u+4.223,72):
            y,c,w,t = profile(table,k+MID)
            run.append((f*w*.971,k,c+t*.26))
        stroke(b,"Seam",run,.006)
    return b


def junction(s):
    if "belly" not in workshop:
        # Wing-body fairing. Full, gently flattened floor around the paired
        # body bogies. The fairing contracts back into the upward belly.
        workshop["belly"] = [
            (15.39,2.81,3.615,4.363,.78),(15.728,3.312,3.419,4.734,.79),
            (16.29,3.568,3.213,4.864,.77),(17.24,3.716,2.811,4.973,.76),
            (18.45,3.867,2.409,5.042,.721),(19.58,4.039,2.286,5.078,.672),
            (21.33,4.308,2.134,5.121,.606),(24.24,4.578,1.87,5.08,.574),
            (27.62,4.76,1.71,4.863,.532),(30.51,4.751,1.663,4.667,.511),
            (33.8,4.536,1.66,4.407,.506),(36.48,4.417,1.682,4.18,.506),
            (39.026,4.313,1.789,4.024,.527),(42.05,4.142,2.008,3.921,.61),
            (44.7,3.948,2.27,3.846,.7),(45.884,3.796,2.412,3.791,.781),
            (46.857,3.485,2.785,3.693,.842),(47.22,2.712,3.274,3.581,.877)]
        workshop["ventral"] = {}
    if s not in workshop["ventral"]:
        workshop["ventral"][s] = profile(workshop["belly"],s)
    return workshop["ventral"][s]


def fair(s,t,off=0):
    w,b,h,q = junction(s)
    x,z = cos(t),sin(t)
    u = abs(x)**q*(1 if x>=0 else -1)
    v = abs(z)**q*(1 if z>=0 else -1)
    # Crown fillet taper at the side of the fuselage
    v = v*(1-.278*abs(u)**3) if z>=0 else v
    return ((w+off)*u,s-MID,(b+h)*.5+((h-b)*.5+off)*v)


def underside(x,s,off=0):
    w,b,h,q = junction(s)
    t = -math.acos(max(-1,min(1,abs(x/w)**(1/q))))
    k,y,z = fair(s,t,off)
    return (k if x>=0 else -k,y,z)


def fence_panel(z):
    if "fence" not in workshop:
        workshop["fence"] = [
            (5.27,50.695,51.105,.018),(5.36,50.619,51.105,.032),
            (5.65,50.336,51.096,.037),(5.93,50.014,51.081,.04),
            (6.138,49.676,51.07,.043),(6.265,49.402,51.054,.044),
            (6.368,49.128,51.042,.045),(6.433,48.889,51.019,.046),
            (6.493,48.836,51.004,.048),(6.556,48.866,51.004,.047),
            (6.608,49.011,51.011,.046),(6.821,49.628,51.278,.042),
            (7.11,50.428,51.637,.041),(7.482,51.378,52.064,.026),
            (7.535,51.55,52.069,.018),(7.55,51.823,51.996,.008)]
    return profile(workshop["fence"],z)


def fence_point(d,s,z,f,off=0):
    a,b,r = fence_panel(z)
    u = min(1,max(0,(s-a)/(b-a)))
    w = .28+.72*sin(pi*u)**.47
    return (d*(39.809+f*(r*w+off)),s-MID,z)


def flap_pod(b,k,d,x,side):
    # Beavertail shoes just below the flap tracks. The struts and
    # afterbodies swing with the flap on the moving side of the seam.
    te = section("wing",x)[1]
    u = section("wing",x)[-1]
    y = foil("wing",d,x,u,-1)[1]+MID
    z = foil("wing",d,x,u,-1)[2]
    w = [1,.96,.883,.774,.711][k]
    if not side:
        t = [(y-2.81*w,d*x,z+.241*w,.031,.012),(y-2.43*w,d*x,z+.099,.224*w,.196*w),
             (y-1.411*w,d*x,z-.076,.371*w,.357*w),(y-.417*w,d*x,z-.201,.394*w,.401*w),
             (y-.048,d*x,z-.238,.382*w,.388*w)]
    else:
        t = [(y+.048,d*x,z-.243,.382*w,.381*w),(y+.719*w,d*x,z-.317,.389*w,.354*w),
             (te-.139*w,d*x,z-.386,.352*w,.321*w),(te+.439*w,d*x,z-.434,.282*w,.272*w),
             (te+1.155*w,d*x,z-.512,.147*w,.151*w),(te+1.539*w,d*x,z-.547,.018,.022)]
    pod(b,"Belly" if side else "Fairing",t,48,38)
    for s in (t[1][0],t[-2][0]):
        a,h,r,v = profile(t,s)
        stroke(b,"Score",[(a+r*u,s-MID,h+v*q) for u,q in ring_angles(48)],.006,7,True)
    # The two sides of the separation joint follow the swept flap hinge.
    for i,(xp,yp,h) in enumerate(b[0]):
        hcut = section("wing",abs(xp))[-1]
        b[0][i] = (xp,yp+foil("wing",d,abs(xp),hcut,-1)[1]-(y-MID),h)


def exit_detail(b,d,s,z,upper,index):
    # The escutcheon and the peephole sit on top of the livery. Circumferential
    # relief is maintained at the much steeper upper-deck window band.
    rise = 2.11 if upper else 2.13
    sills = (.535,.53)[upper]
    h = 1.07 if upper else 1.132
    for adj,r,mat,off in ((.062,.009,"Edge",.007),(.023,.015,"Silver",.009),(0,.014,"Gasket",.012)):
        outline = rounded(s,z+rise/2,2*sills+adj,rise+adj,.129,.149,10,14)
        seam_line(b,d,mat,outline,r,off)
    pen = s+.241
    # Small glazed inspection window, a cast bezel and a dark seal.
    ring = []
    for dx,dz,off in [(.093,.152,.002),(.091,.15,.018),(.082,.138,.021),
                      (.074,.127,.021),(.067,.12,.019),(.066,.118,.014),(.049,.079,.022),(.031,.048,.025)]:
        ring.append([cabin(d,pen+dx*u,z+h+.084+dz*v,off) for u,v in ring_angles(36)])
    for j,mat in enumerate(("Score","Edge","Silver","Seam","Gasket","Window","Window")):
        surface(b,mat,ring[j:j+2],flip=d>0)
    fan_cap(b,"Sheer",ring[-1],d<0)
    for ah in (-.001,.026):
        seam_line(b,d,"Titanium" if ah else "Score",rounded(s-.027,z+h,.368-ah,.144-ah,.044,.047,7,4),
                  .004,.021)
    for a,m in ((.296,"Dark"),(.252,"Steel"),(.219,"Fairing")):
        path = rounded(s-.012,z+h-.013,a,.049,.021,.021,5,3)
        bin_panel(b,d,m,path,.025+(.296-a)*.07)
    # Opening instructions, sill plate, lanyard and upper guide marks.
    for u,amount in ((s-.242,.256),(s+.081,.137)):
        for n in range(4):
            seam_line(b,d,"Wine" if n==0 else "Score",[(u,z+h-.132-n*.021),
                      (u+amount*(1 if n<3 else .69),z+h-.132-n*.021)],.005,.018,False,6)
    seam_line(b,d,"Carmine",[(s-.029+.123*u,z+h+.016+.145*v) for u,v in
              [(cos(t),sin(t)) for t in spacing(.069,2.02,23)]],.0065,.025,False)
    seam_line(b,d,"Carmine",[(s-.1,z+h+.126),(s-.071,z+h+.108),(s-.058,z+h+.151)],.007,.025,False)
    seam_line(b,d,"Seam",[(s-a*.404,z+.018) for a in spacing(-1,1,15)],.013,.02,False)
    seam_line(b,d,"Seam",[(s-a*.394,z+.041) for a in spacing(-1,1,15)],.007,.017,False)
    for a in (-.355,-.187,.147,.316):
        for v in (.029,rise-.035):
            oval(b,"Rivet",cabin(d,s+a,z+v,.024),(.009,.009,.009),8,5)
    if index!=4:
        for v in (.449,1.622):
            path = rounded(s-.539,z+v,.062,.091,.013,.013,5,2)
            bin_panel(b,d,"Edge",path,.026)
            seam_line(b,d,"Titanium",path,.0045,.026)
    label = ("U" if upper else "M")+str(index+1)+("L" if d==1 else "R")
    legend(b,"Seam",("body",d),label,d*s-.053,z+rise-.299,.104,.054,.141,.015,.021)
    if not upper and index==0:
        bin_panel(b,d,"Carmine",rounded(pen,z+1.464,.242,.14,.044,.042,6),.023)
        legend(b,"Porcelain",("body",d),"EXIT",d*pen-.099,z+1.431,.185,.066,.174,.01,.028)


def ink_at(stamp,w,h,lift):
    # Project the hand-drawn, paired curves onto the fuselage, the
    # belly fairing or a fan case. Coordinates run left to right.
    name,d,x,z,sw,sh,depth = stamp
    s,v,t = x+sw*w,z+sh*h,depth+lift
    if name=="title":
        return cabin(d,d*s,v+.00208*(d*s-7),t)
    if name=="belly-title":
        return underside(v,s,t)
    if name=="wingtip":
        return fence_point(d,d*s,v,1,t)
    if name=="cowl":
        pos = case_point(d*s,math.asin(max(-.97,min(.97,v/1.916))),t)
        return (d*pos[0],pos[1],pos[2])
    raise ValueError(name)


def ink(b,stamp,mat,path_a,path_b,n=13,nv=6,lift=0):
    left = bezier(path_a,n)
    right = bezier(path_b,n)
    # Trace both sides of a stroke. Resolve the winding in two dimensions
    # before forming a ruled surface in the curved paint layer.
    rows = []
    for (a,b0),(c,d) in zip(left,right):
        rows.append([ink_at(stamp,a+(c-a)*i/nv,b0+(d-b0)*i/nv,lift) for i in range(nv+1)])
    score = 0
    for i in range(len(left)-1):
        u,v = left[i]
        x,z = left[i+1]
        score += (x-u)*(right[i][1]-v)-(z-v)*(right[i][0]-u)
    surface(b,mat,rows,False,score<0)


def nib(b,stamp,mat,x,y,w,h):
    # Single lozenge, slightly rising toward the left.
    ink(b,stamp,mat,[(x-w,y+.05*h),(x-.66*w,y+.38*h),(x-w*.36,y+.76*h),(x-.086*w,y+h)],
        [(x+.086*w,y-h),(x+.41*w,y-.68*h),(x+.7*w,y-.327*h),(x+w,y-.041*h)],6,5)


def roman(b,p,m):
    # E. Draw the serifs with taper instead of rectangular joins.
    ink(b,p,m,[(1,76),(3,72),(3,6),(2,4)],[(16,76),(15,54),(14,8),(15,3)],31,11)
    ink(b,p,m,[(1,75.93),(39,76),(42,80),(42,62)],
        [(11,68),(33,68),(39,70),(41.87,61.89)],17,6)
    ink(b,p,m,[(13,51),(27,52),(31,51),(32,41)],
        [(13,44),(22,43),(30,46),(31.91,40.9)],14,5)
    ink(b,p,m,[(2,5),(3,0),(5,.48),(13,.48),(37,.48),(42,-3),(44,13)],
        [(14,8),(15,8),(16,8.3),(19,8.3),(32,8.3),(41,6),(43.89,13.1)],14,7)
    # m and i, with a tapered entry and three separate return strokes.
    for x in (47,72,98,118):
        ink(b,p,m,[(x-3,61),(x+1,58),(x,54),(x,47),
                     (x,24),(x-1,6),(x+4,1)],
            [(x+8,61),(x+13,59),(x+12,54),(x+12,47),
             (x+12,22),(x+10.1,6),(x+17,1)],17,9)
    for a in (58,83.6):
        ink(b,p,m,[(a,46.6),(a+3,65),(a+26,68),(a+26,50)],
            [(a-.24,40),(a+1,54),(a+13.92,56),(a+13.92,47)],20,10,.00015)
    ink(b,p,m,[(117.1,70),(117.1,78.6),(130.6,81.1),(130.7,73.1)],
        [(117.2,69.48),(117.8,61.2),(130.4,63.2),(130.69,72.7)],15,9)
    # r, including the flat end of the flag.
    ink(b,p,m,[(139,61),(145,57),(136,6),(145,1)],
        [(151,61),(158,54),(149,6),(158,1)],26,9)
    ink(b,p,m,[(152,47),(155,59),(171,69),(173.8,56.7)],
        [(152.2,40),(154,52),(167,56),(173.8,47.4)],19,8)
    # a. The hairline on the bowl follows the lower window row.
    ink(b,p,m,[(177,56),(188,65),(206,66),(206,50),
                 (206,28),(204,8),(211,1)],
        [(177,47),(187,60),(194.6,56),(194,48),
         (194,25),(191,3),(198,1)],21,10)
    ink(b,p,m,[(194.9,45),(191,36),(171,35),(170,18),
                 (169,2),(185,-7),(195,9)],
        [(194.7,40),(190,33),(181.2,31),(181.7,18),
         (182,8),(190,7),(195,15)],18,8,.00015)
    # t. The diagonal cut rises to the ascender.
    ink(b,p,m,[(213,53),(215,53),(218,53),(220,53),
                 (220,23),(217,7),(224,1)],
        [(231,74),(231,66),(231,57),(231,51),
         (231,29),(230,4),(238,1)],21,10)
    ink(b,p,m,[(226,61),(232,61),(239,62),(244,61)],
        [(227,53.6),(232,53.7),(238,54.7),(241,51.3)],13,6,.00015)
    # e. Continuous outer loop to the upturned foot.
    ink(b,p,m,[(255,20),(277,32),(283,40),(282.5,49),
                 (281,69),(245,67),(243,33),
                 (241,4),(263,-9),(280,5)],
        [(255,25),(268,34),(271,41),(271.1,47.6),
         (271,61),(255,58),(255,33),
         (254,10),(264,3),(280,14)],21,11)
    # s. Flared terminals and varying stroke weight.
    ink(b,p,m,[(318.2,56),(306,68),(286.1,61.8),(286.1,45),
                 (286,29),(307,24),(307.2,15),
                 (307.4,5),(294,4),(285.9,15)],
        [(318,46),(313,55),(298,56),(298,47),
         (298,40),(319.2,34),(319.6,18),
         (320,-.3),(298,-6),(286,4.1)],22,10)


def calligraphy(b,p,m):
    # Curved counters, tapered joins and three detached points, drawn
    # on a 100 by 110 grid. The same motif repeats on all four fan cases.
    ink(b,p,m,[(53,58),(58,62),(60,64),(60,71),(60,89),(59,95),(62,99),
                 (65,102),(72,107),(76,110)],
        [(54,58),(61,63),(68,68),(68,73),(68,82),(67,97),(68,100),
         (69,104),(74,108),(76.2,109.55)],11,5)
    ink(b,p,m,[(20,77),(7,86),(18,97),(33,93),(49,90),(55,80),(51,68)],
        [(20.4,76.6),(18,93),(22,93),(29,89),(41,80),(48,75),(50.8,67.5)],14,6)
    ink(b,p,m,[(14,69),(16,65),(25,68),(32,67.9),(45,68),(50,67),(51,71)],
        [(14,65),(14,60),(24,60),(31,60),(40,60),(43,56),(51.15,68)],11,6)
    ink(b,p,m,[(18,66),(24,70),(34,80),(43,86)],[(19,65),(25,69),(37,79),(44,85)],13,3)
    nib(b,p,m,48,102,6.2,7.3)
    ink(b,p,m,[(46.3,96),(46,93),(45,91),(44.1,88)],[(47.6,96),(47.2,93),(46,89),(44.9,87.9)],9,3)
    ink(b,p,m,[(4,81),(12,81),(2,56),(15,54),(21,53),(28,53),(42,53),(57,53),(76,52),(82,52)],
        [(4.3,80.7),(9,79),(1,52),(14,47),(18,45),(27,45),(43,45),(54,45),(65,45),(68,44)],14,7)
    ink(b,p,m,[(54,11),(59,15),(60,16),(60,24),(60,39),(59,51),(61,55),
                 (63,60),(72,64),(76,68)],
        [(54.4,10.6),(60,14),(68,19),(68,24),(68,32),(67,53),(68,57),
         (69,62),(72,64),(76.4,67.8)],12,6,.00016)
    ink(b,p,m,[(81,55),(92,65),(105,60),(95,51),(85,41),(81,44),(81,55)],
        [(84,54),(90,56),(95,54),(94,51),(91,48),(86,52),(84,54)],16,5)
    ink(b,p,m,[(81.1,54),(84,54),(84,53),(86,51)],[(74,48),(80,51),(81,52),(84,54)],7,4)
    ink(b,p,m,[(76,42),(76,39),(77,34),(81,32),(86,29),(81,23),(79,21),
                 (72,8),(56,7),(43,8)],
        [(76.3,42.3),(80,39),(82,39),(83,35),(84,32),(84,21),(83,17),
         (82,3),(68,-1),(52,1)],14,7)
    ink(b,p,m,[(0,53),(6,51),(-2,35),(6,27),(12,20),(17,18),(26,18),
                 (40,18),(53,16),(51,26)],
        [(.1,52.5),(2,50),(-1,36),(3,25),(7,15),(15,10),(26,10),
         (35,10),(51.7,8),(51.6,25)],16,6)
    ink(b,p,m,[(45,39),(45,28),(49,32),(51,22)],[(45.3,39.1),(51,35),(52,35),(51.7,22.1)],9,5)
    for x in (17,31.5):
        nib(b,p,m,x,33,6.26,6.65)


def flag_curve(red,u):
    if red:
        # The streamer starts below the main deck. Its two edges arrive
        # at different heights on the fillet under the fin.
        low = [(46.82,4.223),(50.602,4.462),(53.509,5.938),(57.014,8.197)]
        high = [(46.82,4.239),(51.711,5.982),(59.358,15.525),(64.22,18.565)]
    elif u<.5:
        low = [(57.014,8.197),(59.587,9.928),(60.378,9.1),(61.423,9.955)]
        high = [(64.22,18.565),(66.367,20.054),(66.947,19.847),(68.247,20.634)]
        u *= 2
    else:
        low = [(61.423,9.955),(64.037,13.955),(67.377,12.028),(68.154,13.727)]
        high = [(68.247,20.634),(70.052,23.517),(71.168,23.113),(72.813,24.019)]
        u = (u-.5)*2
    w = ((1-u)**3,3*(1-u)**2*u,3*(1-u)*u*u,u**3)
    return [tuple(sum(w[j]*p[j][k] for j in range(4)) for k in range(2)) for p in (low,high)]


def flag_boundaries(pt):
    s,z = pt
    # Positive half spaces: fuselage, fin leading edge, trailing edge,
    # static rudder cut, moving rudder cut. Cache shared drawing points.
    roof = fus(s)[2]
    a,b,c,h,t,v,r,u = section("fin",z)
    cut = a+(b-a)*u
    return (roof-z-.0007,z-9.28,s-a-.016,b-s-.014,cut-s-.009,
            s-cut-.012,10.841-z,z-10.841,23.826-z,z-23.826,
            z-10.898,16.684-z,z-16.725,23.80-z)


def clip_flag(corners,boundaries,limits):
    # Split each small paint cell along the actual assembly cuts. This
    # keeps the flag aligned when both parts of the rudder are deflected.
    cell = [(p,boundaries[p]) for p in corners]
    for edge in limits:
        vals = [v[edge] for pt,v in cell]
        if max(vals)<=0:
            return []
        if min(vals)>=0:
            continue
        piece = []
        for i,(q,g) in enumerate(cell):
            p,f = cell[i-1]
            if f[edge]*g[edge]<0:
                t = f[edge]/(f[edge]-g[edge])
                k = (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
                piece.append((k,flag_boundaries(k)))
            if g[edge]>=0:
                piece.append((q,g))
        cell = piece
        if len(cell)<3:
            return []
    return [p for p,v in cell]


def flag_patch(b,cache,d,body,poly,mat):
    indices = []
    for s,z in poly:
        key = (d,body,s,z)
        if key not in cache:
            p = cabin(d,s,z,.0052) if body else foil("fin",d,z,chord("fin",z,s),1,.0042)
            cache[key] = len(b[0])
            b[0].append(p)
        idx = cache[key]
        if idx not in indices:
            indices.append(idx)
    if len(indices)<3:
        return
    a = Vector(b[0][indices[0]])
    for j in range(2,len(indices)):
        v,w = (Vector(b[0][indices[k]])-a for k in (j-1,j))
        f = v.cross(w)
        if abs(f.x)<.00000025:
            continue
        tri = (indices[0],indices[j-1],indices[j])
        b[1].append(tri if f.x*d>0 else tri[::-1])
        b[2].append(mat)


def flag_ribbons(bins,caches,red,index):
    shades = [("Graphite","Slate","CarbonBlack"),("Pearl","Cloud","Fairing"),("Aqua","Leaf","Jade")]
    if red:
        shades = [("Red","Scarlet","Claret")]
    base,shine,shade = shades[index]
    n = 16 if red else 11
    previous = []
    # Offset the dark and luminous threads at the central fold of the flag.
    boundaries = {}
    for j,u in enumerate(spacing(0,1,165 if red else 124)):
        left,right = flag_curve(red,u)
        weave = max(.002,(sin(pi*u) if red else abs(sin(tau*u)))**.772)
        row = []
        materials_row = []
        for k in range(n):
            mid = k+.497
            relief = (.153 if red else .192)*weave
            for q,material in [(k,base),(mid-relief,shine),(mid,shade),(mid+relief,base)]:
                t = (index+q/n)/len(shades)
                row.append(tuple(left[h]+(right[h]-left[h])*t for h in (0,1)))
                materials_row.append(material)
        t = (index+1)/len(shades)
        row.append(tuple(left[h]+(right[h]-left[h])*t for h in (0,1)))
        for p in row:
            boundaries[p] = flag_boundaries(p)
        if j:
            for k,mat in enumerate(materials_row):
                poly = [previous[k],row[k],row[k+1],previous[k+1]]
                z = [v for s,v in poly]
                lo,hi = min(z),max(z)
                parts = []
                if lo<10.83:
                    parts.append((0,(0,)))
                if hi>9.28:
                    if lo<10.841:
                        parts.append((1,(1,6,2,3)))
                    if hi>10.841 and lo<23.826:
                        parts.append((1,(7,8,2,4)))
                    if hi>23.826:
                        parts.append((1,(9,2,3)))
                    if hi>10.898 and lo<16.684:
                        parts.append((2,(10,11,5,3)))
                    if hi>16.725 and lo<23.8:
                        parts.append((3,(12,13,5,3)))
                for bin_number,edges in parts:
                    clipped = clip_flag(poly,boundaries,edges)
                    if len(clipped)>2:
                        cells = crown_bands(clipped) if bin_number==0 else fillet_bands(clipped)
                        for d in (1,-1):
                            for cell in cells:
                                flag_patch(bins[bin_number],caches[bin_number],d,bin_number==0,cell,mat)
        previous = row
        boundaries = {p:boundaries[p] for p in row}


def crown_bands(poly):
    # Near the top of the rear barrel the same change of profile height
    # spans a much larger arc. Cut the artwork into finer strips here so
    # no chord can fall below the metal near the root of the stabiliser.
    band = [(p,fus(p[0])[2]-p[1]) for p in poly]
    low = min(t for p,t in band)
    high = max(t for p,t in band)
    if low>1.86:
        return [poly]
    pieces = []
    for i in range(1,31):
        h = .0007+3.14*(1-cos(i*.04))
        if h<=low:
            continue
        if h>=high:
            break
        top,bottom = [],[]
        for j,(p,t) in enumerate(band):
            q,k = band[j-1]
            if (t-h)*(k-h)<0:
                s = p[0]+(q[0]-p[0])*(h-t)/(k-t)
                r = (s,fus(s)[2]-h)
                top.append((r,h))
                bottom.append((r,h))
            if t<=h:
                top.append((p,t))
            if t>=h:
                bottom.append((p,t))
        if len(top)>2:
            pieces.append([p for p,t in top])
        band = bottom
    if len(band)>2:
        pieces.append([p for p,t in band])
    return pieces


def fillet_bands(poly):
    # In the tight S-curve at the foot of the fin a long diagonal
    # between successive paint courses can cut into the fairing.
    low = min(p[1] for p in poly)
    high = max(p[1] for p in poly)
    if low>11.3 or high<10.1:
        return [poly]
    pieces = []
    for i in range(32):
        z = 10.1+.04*i
        if z<=low:
            continue
        if z>=high:
            break
        top,bottom = [],[]
        for j,p in enumerate(poly):
            q = poly[j-1]
            if (p[1]-z)*(q[1]-z)<0:
                r = (p[0]+(q[0]-p[0])*(z-p[1])/(q[1]-p[1]),z)
                top.append(r)
                bottom.append(r)
            if p[1]>=z:
                top.append(p)
            if p[1]<=z:
                bottom.append(p)
        if len(bottom)>2:
            pieces.append(bottom)
        poly = top
    if len(poly)>2:
        pieces.append(poly)
    return pieces


def arabic_name(b,p):
    # Emirates' horizontal Arabic signature is separate from the more
    # tightly stacked version on the nacelles. The points above teh and
    # hamza below alef are separate strokes.
    m = "Gold"
    for x,h,y in [(0,13.8,4.3),(19.3,21,4.3),(31.4,21,3.9),
                  (65.1,21,3.9),(70.2,21,3.9),(75.6,21,3.9)]:
        ink(b,p,m,[(x,y),(x+.55,y+.61),(x+.61,y+1),(x+.6,y+2),
                   (x+.57,y+3),(x+.6,h-3),(x+.6,h-2.3),(x+.6,h-1),(x+1.56,h),(x+2.6,h)],
            [(x+3.4,y),(x+3.55,y+.7),(x+3.55,y+1.2),(x+3.55,y+2),
             (x+3.55,y+3),(x+3.57,h-3),(x+3.57,h-1.9),(x+3.57,h-1),(x+4,h-.3),(x+4.81,h)],9,5)
    ink(b,p,m,[(1.2,4.3),(3,4.3),(12,4.3),(14,4.3),(17,4.3),(18.02,5.27),(18.02,7.55),
               (18.02,9.3),(17.72,12.7),(19.1,13.8)],
        [(1.2,6.62),(3,6.62),(11.8,6.62),(13.8,6.62),(14.7,6.62),(14.98,6.84),(14.98,7.88),
         (14.98,11.1),(14.41,13.86),(17.31,13.87)],11,4,.00026)
    for x in (8.63,12.0):
        nib(b,p,m,x,17.12,1.51,1.68)
    ink(b,p,m,[(21.53,2.92),(24,2.28),(25.47,2.66),(25.47,4.55),
               (25.47,6.89),(25.46,9.54),(25.46,11.51),(25.46,13.1),(26.36,13.8),(27.86,13.8)],
        [(21.53,2.88),(22.18,.4),(28.57,-.11),(28.57,4.12),
         (28.57,7.52),(28.55,10.38),(28.55,11.57),(28.55,12.6),(28.96,13.58),(29.82,13.78)],14,5)
    ink(b,p,m,[(31.39,6.83),(31.39,4.8),(32.57,3.9),(34.16,3.9),
               (38.3,3.9),(46.23,3.9),(48.59,3.9),(50.83,3.9),(51.05,4.7),(51.33,6.27)],
        [(34.97,6.79),(34.97,6.34),(35.16,6.09),(35.81,6.09),
         (39,6.09),(45.07,6.09),(47.23,6.09),(48.22,6.09),(48.4,6.61),(48.4,7.39)],10,6,.00035)
    ink(b,p,m,[(48.34,7.51),(48.34,10.75),(49.3,13.8),(53.04,13.8),
               (56.29,13.8),(57.99,12.17),(57.99,8.31),(57.99,4.91),(56.08,3.86),(53.26,3.86),
               (50.92,3.86),(48.21,4.07),(48.34,7.51)],
        [(51.4,7.58),(51.4,10.16),(51.56,12.62),(53.11,12.62),
         (54.87,12.62),(54.9,10.97),(54.9,8.37),(54.9,6.01),(54.57,5.11),(53.11,5.11),
         (51.84,5.11),(51.4,5.81),(51.4,7.58)],14,5)
    ink(b,p,m,[(59.38,3.9),(64,3.9),(70.1,3.9),(70.9,3.9),(73.63,3.9),(73.76,5.2),(73.76,6.7)],
        [(59.69,6.16),(63,6.16),(68.13,6.16),(69.7,6.16),(70.57,6.16),(70.69,6.28),(70.69,6.79)],
        12,6,.00023)
    ink(b,p,m,[(61.09,.84),(60.65,2.78),(61,3.07),(64.48,3.07)],
        [(62.94,.84),(62.57,1.95),(63.07,2.01),(64.3,2.01)],9,3)
    ink(b,p,m,[(60,0),(61,0),(63,0),(64.27,0)],[(60.25,1.09),(61,1.09),(63,1.09),(64.5,1.09)],7,3,.00023)


# Assembly: barrel
def barrel(root):
    h = link(root,"pressure-vessel")
    paths = glass_paths()
    body_shell(h,paths)
    canopy(h,paths)


# Assembly: decks
def decks(root):
    floor = link(root,"double-deck")
    # Alternating real frame pitch along the pressurised section, with
    # interruptions for the eight pairs of exits, galleys and stairs.
    for d in (1,-1):
        for level,rows in enumerate((
                [(7.86,.635,12),(18.12,.635,11),(25.22,.656,8),
                 (34.13,.635,15),(46.29,.635,10)],
                [(13.07,.635,11),(22.56,.635,12),(30.34,.635,14),
                 (41.93,.635,10),(50.82,.635,1)])):
            slots = []
            v = -1
            for start,pitch,n in rows:
                for j in range(n):
                    s = start+j*pitch
                    z = (9.011 if level else 6.245)+.00208*s
                    v += 1
                    skip = (() if d==1 else (8,9)) if level else (11,)
                    if v in skip:
                        continue
                    shade = "Shade" if v%19==5 else "Sheer" if v%7 in (3,6) else "Window"
                    slots.append((s,z,shade))
            cabin_window(d,floor,slots)

# Assembly: swept_wings
def swept_wings(root):
    centre = link(root,"wing-box")
    slots = [(4.603,11.251,"inner-flap"),(11.332,18.312,"centre-flap"),
             (18.376,25.635,"outer-flap"),(25.784,29.73,"inner-aileron"),
             (29.808,33.721,"centre-aileron"),(33.804,37.69,"outer-aileron")]
    for d in (-1,1):
        w = link(centre,"port-wing" if d==1 else "starboard-wing")
        skin_mat = ("Fairing","Silver","Flap")
        for x0,x1 in [(2.59,slots[0][0])]+[(slots[i][1],slots[i+1][0]) for i in range(5)]:
            wing_piece(w,"wing-rib","wing",d,spacing(x0,x1,12),"plain",skin_mat)
        for j,(a,b,name) in enumerate(slots):
            wing_piece(w,"wing","wing",d,spacing(a,b,40),"fixed",skin_mat)
            # Each trimmer pivots about its own swept hinge. The three
            # outboard panels have progressively less travel toward the tip.
            motion = ("flap",-17*d,(0,.312,-.115)) if j<3 else ("aileron",17-j,(0,.045,0))
            group = wing_piece(w,name,"wing",d,spacing(a+.042,b-.042,34),"control",
                               ("Belly","Silver","Flap"),motion)
            detail = blank()
            for x in spacing(a+.175,b-.175,4):
                h = section("wing",x)[-1]
                panel_stroke(detail,"Score","wing",d,[(x,s) for s in spacing(h+.007,.997,14)],.005,1)
            if j>=3:
                for x in spacing(a+.37,b-.37,5):
                    p = Vector(foil("wing",d,x,1))
                    stroke(detail,"Steel",[p,p+Vector((0,.064,0))],.011,9)
                    stroke(detail,"Gasket",[p,p+Vector((0,.212,.01))],.005,8)
            attach(group,"trailing-bonds",detail)
            for k,x in enumerate((7.01,10.798,13.787,17.643,22.063)):
                if a<x<b:
                    shoe = blank()
                    flap_pod(shoe,k,d,x,False)
                    finish(w,"flap-track",shoe)
                    canoe = blank()
                    flap_pod(canoe,k,d,x,True)
                    attach(group,"aft-canoe",canoe)
        tip = spacing(37.69,38.42,11)[:-1]+spacing(38.42,39.827,45)
        wing_piece(w,"wing-tip","wing",d,tip,"plain",("Porcelain","Silver","Porcelain"))


# Assembly: empennage
def empennage(root):
    for d in (1,-1):
        w = link(root,"horizontal-stabiliser")
        colour = ("Porcelain","Silver","Belly")
        wing_piece(w,"tail-root","tail",d,spacing(.95,2.014,14),"plain",colour)
        for a,b in ((2.014,7.513),(7.568,13.53)):
            wing_piece(w,"tail-plane","tail",d,spacing(a,b,43),"fixed",colour)
            group = wing_piece(w,"elevator","tail",d,spacing(a+.047,b-.047,31),"control",
                               colour,("elevator",d*12,(0,.088,0)))
            bnd = blank()
            for u in (.31,.58,.797,.94):
                x = a+u*(b-a)
                p = Vector(foil("tail",d,x,1))
                stroke(bnd,"Gasket",[p,p+Vector((0,.204,.004))],.006,9)
            attach(group,"tail-wick",bnd)
        for a,b,n in ((7.513,7.568,3),(13.53,15.185,43)):
            wing_piece(w,"tail-end","tail",d,spacing(a,b,n),"plain",colour)
        bnd = blank()
        for f in (1,-1):
            for t in (.13,.142,.58):
                panel_stroke(bnd,"Score","tail",d,[(x,t) for x in spacing(1.76,13.86,64)],.006,f)
            for x in (2.18,3.99,5.96,7.55,9.928,11.56,13.64,14.39):
                panel_stroke(bnd,"Edge","tail",d,[(x,t) for t in spacing(.001,.627,26)],.005,f)
        finish(w,"tail-panels",bnd)
    fin = link(root,"vertical-stabiliser")
    coat = ("Porcelain","Fairing","Porcelain")
    wing_piece(fin,"spine","fin",1,spacing(9.28,10.841,29),"plain",coat)
    wing_piece(fin,"fin","fin",1,spacing(10.841,23.826,115),"fixed",coat)
    wing_piece(fin,"fin-cap","fin",1,spacing(23.826,24.17,34),"plain",coat)
    for a,b in ((10.897,16.685),(16.724,23.801)):
        group = wing_piece(fin,"rudder","fin",1,spacing(a,b,48),"control",
                           coat,("rudder",11,(0,.105,0)))
        bond = blank()
        for z in spacing(a+.315,b-.35,5):
            p = Vector(foil("fin",1,z,1))
            stroke(bond,"Steel",[p,p+Vector((0,.042,.011))],.012,9)
            stroke(bond,"Gasket",[p,p+Vector((0,.124,.029))],.005,9)
        attach(group,"rudder-wick",bond)

# Assembly: powerplant
def powerplant(root):
    cover = None
    core = None
    for i,(x,s,z) in enumerate(engine_centres()):
        latches = None
        mount = None
        for d in (1,-1):
            e = link(root,"gp7200",None,(d*x,s-MID,z))
            if cover is None:
                cover = finish(e,"nacelle",gp_nacelle()).data
                core = finish(e,"core-exhaust",gp_core()).data
            else:
                link(e,"nacelle",cover)
                link(e,"core-exhaust",core)
            if latches is None:
                latches = finish(e,"reverser" if i==0 else "fan-case",gp_panels(i==0)).data
                mount = finish(e,"pylon",gp_pylon(x,s,z)).data
            else:
                link(e,"reverser" if i==0 else "fan-case",latches)
                link(e,"pylon",mount)
            fan_set(e,(0,1.76,0),24,116*.0254/2,.945,124+11*i+3*d,shroud=.020)

# Assembly: belly
def belly(root):
    b = blank()
    row = spacing(15.39,18.45,25)[:-1]+spacing(18.45,42.05,97)[:-1]+spacing(42.05,47.22,46)
    surface(b,"Fairing",[[fair(s,t) for t in spacing(0,tau,168)[:-1]] for s in row],caps=True)
    finish(root,"wing-body-fairing",b)
    edges = blank()
    for s in (18.416,21.369,26.772,30.053,33.63,36.516,39.11,42.72,44.885):
        stroke(edges,"Score",[fair(s,t,.002) for t in spacing(0,tau,176)[:-1]],.006,8,True)
    for d in (-1,1):
        for v in (.42,.656):
            t = -pi*.5+d*v
            stroke(edges,"Score",[fair(s,t,.003) for s in row],.006)
        for x,y,w,h in [(2.632,36.93,2.306,5.497),(2.634,40.716,1.5,.897),
                        (2.488,27.733,1.291,1.026),(1.923,32.088,1.052,.634)]:
            path = rounded(x,y,w,h,.193,.158,7,17)
            stroke(edges,"Seam", [underside(d*a,u,.008) for a,u in path],.012,8,True)
            if y<36:
                for i in range(0,len(path),6):
                    a,u = path[i]
                    oval(edges,"Rivet",underside(d*(a+.041),u+.031,.01),(.011,.011,.011),8,4)
        for s in (20.61,44.915):
            for i in range(8):
                t = -pi*.5+d*(1.01+i*.0295)
                stroke(edges,"Steel",[fair(u,t,.002) for u in spacing(s,s+.453,9)],.011)
    finish(root,"fairing-doors",edges)


# Assembly: undercarriage
def undercarriage(root):
    # ACAP 7-2-0. Axle centres in the body bogies are 1.70 m apart.
    # Wing trucks have two axles, fuselage trucks three. The central
    # wheel pair has 1.55 m track and the outer pairs 1.53 m.
    for d in (1,-1):
        for body in (True,False):
            g = link(root,"body-bogie" if body else "wing-bogie")
            truck = blank()
            x = d*(2.632 if body else 6.228)
            y = (36.851 if body else 33.575)-MID
            h = .603
            axles = [(-1.70,.765),(0,.775),(1.70,.765)] if body else [(-.85,.675),(.85,.675)]
            stop = axles[-1][0]
            # Tapered forging with a centre trunnion and separate brake mounts.
            ram(truck,"Hub",(x,y-stop-.14,h),(x,y+stop+.14,h),.199,.183,32)
            for t in (-.126,.126):
                ram(truck,"Titanium",(x+t,y-stop,h+.068),(x+t,y+stop,h+.068),.07,.07,22)
            for a,w in axles:
                ram(truck,"Steel",(x-w,y+a,h),(x+w,y+a,h),.159,.159,36)
                for f in (-1,1):
                    wheel(g,(x+f*w,y+a,h),f,True,(.530,.70,.2921,h,12,4))
                    ram(truck,"Hub",(x+f*.14,y+a,h),(x+f*(w-.35),y+a,h),.228,.184,28)
                    for r in (-1,1):
                        p = [(x+f*.14,y+.18*r,h+.352),(x+f*.235,y+a+.18*r,h+.224),
                             (x+f*(w-.372),y+a+.16*r,h+.185)]
                        stroke(truck,"Grease",p,.015,9)
                        oval(truck,"Titanium",p[-1],(.045,.046,.043),12,7)
            top = 2.355 if body else 3.912
            ram(truck,"Chrome",(x,y,.66),(x,y,top-.576),.157,.174,36)
            ram(truck,"Hub",(x,y,top-.987),(x,y,top+.08),.234,.258,36)
            for z,r in [(.737,.193),(.91,.176),(top-.977,.263),(top-.879,.251),(top-.393,.279)]:
                ram(truck,"Steel",(x,y,z-.026),(x,y,z+.026),r,r,28)
            for f in (-1,1):
                # Drag links, scissors, pivot pins, actuator tubes and lines.
                u = x+.117*f
                A,B,C = (u,y+.121,.923),(u,y+.518,1.284),(u,y+.156,top-.728)
                ram(truck,"Titanium",A,B,.055,.048)
                ram(truck,"Fairing",B,C,.055,.062)
                for j,k,z in (A,B,C):
                    ram(truck,"Steel",(j-.056,k,z),(j+.056,k,z),.074,.074)
                tube = [(x+.176*f,y-.166,.672),(x+.186*f,y-.284,1.032),
                        (x+.226*f,y-.153,top-.785),(x+.22*f,y-.185,top)]
                stroke(truck,"Grease",tube,.023,12)
                stroke(truck,"Steel",[(a+.047*f,k+.039,z) for a,k,z in tube],.013,12)
                dest = (x-d*(.922 if body else 1.173),y+f*(.98 if body else 1.605),top+.133)
                mid = (x-d*.533,y+f*.728,top-.433)
                ram(truck,"Hub",(x,y,top-.872),mid,.092,.103,24)
                ram(truck,"Steel",mid,dest,.084,.103,24)
                oval(truck,"Hub",mid,(.134,.126,.137),18,9)
            if not body:
                f = d
                coords = [(32.566,3.59),(32.863,2.536),(33.295,1.92),(33.783,1.886),
                          (34.023,2.128),(34.393,2.582),(34.623,3.539)]
                side_panel(truck,"Fairing",x+f*.429,coords,.049)
                for z in (2.293,2.763,3.112):
                    ram(truck,"Titanium",(x,y,z),(x+f*.427,y,z),.037,.047,17)
            finish(g,"truck-and-strut",truck)

# Assembly: nose_leg
def nose_leg(root):
    group = link(root,"nose-gear")
    b = blank()
    y = 4.97-MID
    h = .532
    ram(b,"Steel",(-.528,y,h),(.528,y,h),.13,.13,36)
    ram(b,"Hub",(0,y,.408),(0,y,.872),.175,.162,28)
    ram(b,"Chrome",(0,y,.756),(0,y,1.938),.13,.13,44)
    ram(b,"Hub",(0,y,1.465),(0,y,2.964),.18,.211,36)
    for z,r in ((.805,.184),(1.45,.189),(1.542,.201),(1.922,.223),(2.286,.227),(2.592,.237)):
        ram(b,"Steel",(0,y,z-.03),(0,y,z+.027),r,r,28)
    for d in (1,-1):
        wheel(group,(.525*d,y,h),d,False,(.455,.635,.2794,h,10,4),axle=.13)
        x = .085*d
        for p,q in [((x,y+.091,.704),(x,y+.502,1.22)),((x,y+.502,1.22),(x,y+.145,1.647))]:
            ram(b,"Hub",p,q,.055,.051)
            ram(b,"Steel",(q[0]-.051,q[1],q[2]),(q[0]+.051,q[1],q[2]),.065,.065)
        for z,k in ((1.652,.345),(1.732,.324),(2.125,.403)):
            ram(b,"Hub",(0,y,z),(d*k,y,z+.084),.054,.056)
        ram(b,"Steel",(.117*d,y+.084,1.844),(.363*d,y+.647,2.171),.084,.076)
        ram(b,"Hub",(.363*d,y+.647,2.171),(.693*d,y+1.15,3.161),.079,.108)
        ram(b,"Titanium",(.19*d,y-.143,1.64),(.449*d,y+.43,2.038),.064,.063)
        stroke(b,"Grease",[(d*x0,y+u,z) for x0,u,z in
                           [(.383,-.03,.556),(.217,-.097,.798),(.202,-.209,1.35),
                            (.171,-.102,1.509),(.198,-.163,2.235),(.256,-.239,2.869)]],.021,11)
        panel = [(4.255,2.016),(4.341,1.919),(5.076,1.919),
                 (5.392,2.245),(5.592,2.92),(4.144,3.065)]
        side_panel(b,"Porcelain",d*.737,panel,.055)
        stroke(b,"Score",[(d*.767,u-MID,z) for u,z in panel],.006,9,True)
        legend(b,"Ink",("plate",d,.77),"OE",4.715*d-.231,2.088,.47,.257,.163,0)
        oval(b,"Steel",(.232*d,y-.185,1.834),(.125,.132,.112))
        oval(b,"Lamp",(.232*d,y-.257,1.834),(.102,.082,.094))
        pts = []
        for s in spacing(5.392,7.627,37):
            r = fus(s)[0]
            pts.append(skin(d,s,-math.acos(.746/r),.002))
        stroke(b,"Score",pts,.01)
        stroke(b,"Seam",[skin(d,7.627,-math.acos(q/fus(7.627)[0]),.004)
                         for q in spacing(0,.746,13)],.008)
    finish(group,"nose-oleo",b)

# Assembly: wingtips
def wingtips(root):
    for d in (-1,1):
        b = blank()
        grid = spacing(5.27,6.262,18)[:-1]+spacing(6.262,6.65,28)[:-1]+spacing(6.65,7.55,37)
        L = []
        for z in grid:
            a,b1,q = fence_panel(z)
            ring = [fence_point(d,s,z,1) for s in spacing(a,b1,26)]
            ring += [fence_point(d,s,z,-1) for s in spacing(b1,a,26)]
            L.append(ring)
        surface(b,"Red",L,flip=d>0,caps=True)
        for i in range(len(L)-1):
            for k in range(27,53):
                b[2][54*i+k] = "Porcelain"
        for i in (5.485,5.951):
            p = Vector(fence_point(d,fence_panel(i)[1],i,1))
            stroke(b,"Gasket",[p,p+Vector((0,.267,0))],.006,9)
        finish(root,"winglet",b)
        lamps = blank()
        for z in (6.571,):
            pt = fence_point(d,49.87,z,1,.008)
            oval(lamps,"Titanium",pt,(.01,.118,.058),30,14)
            oval(lamps,"Lamp",(d*39.868,pt[1]-.004,z),(.007,.084,.028),32,16)
        p = foil("wing",d,38.812,.007,.392)
        oval(lamps,"Gasket",p,(.19,.098,.084),31,14)
        oval(lamps,"NavRed" if d==1 else "NavGreen",(p[0],p[1]-.059,p[2]+.018),(.147,.074,.052))
        oval(lamps,"Lamp",(p[0]-d*.102,p[1]-.091,p[2]+.026),(.036,.054,.034))
        finish(root,"tip-lights",lamps)

# Assembly: passenger_doors
def passenger_doors(root):
    for d in (1,-1):
        for upper,doors in enumerate((MAIN_DOORS,UPPER_DOORS)):
            for i,(s,z) in enumerate(doors):
                b = blank()
                exit_detail(b,d,s,z,upper,i)
                finish(root,"upper-exit" if upper else "main-exit",b)
        b = blank()
        for s,z in ((12.59,8.25),(39.27,7.821),(50.162,7.692),(5.93,3.217),(54.14,8.063)):
            seam_line(b,d,"Score",rounded(s,z,.526,.291,.049,.041,6,6),.006,.007)
        finish(root,"side-access",b)


# Assembly: cargo_doors
def cargo_doors(root):
    for s,z,w,h in [(11.73,3.05,3.11,1.75),(48.07,3.11,2.79,1.75),(51.09,3.24,1.13,.99)]:
        b = blank()
        for r,adj,m in ((.012,0,"Seam"),(.008,.065,"Score")):
            p = rounded(s,z+h*.5,w+adj,h+adj,.138,.14,9,18)
            seam_line(b,-1,m,p,r,.008)
        for y in spacing(s-w*.36,s+w*.36,6 if w>2 else 2):
            for height in ((z+.08,z+h-.016) if w>2 else (z+.07,)):
                u = rounded(y,height,.146,.05,.017,.019,4)
                seam_line(b,-1,"Seam",u,.006,.011)
                bin_panel(b,-1,"Silver",u,.008)
        for f in (1,-1):
            x = s+w*.331*f
            seam_line(b,-1,"Score",rounded(x,z+h*.22,.245,.221,.038,.04,6,5),.005,.007)
            for sign in (1,-1):
                oval(b,"Steel",cabin(-1,x+sign*.071,z+h*.224,.014),(.02,.014,.018),12,6)
        for i in range(3):
            seam_line(b,-1,"Wine" if i==0 else "Score",[(s+u,z+h*.666-.021*i) for u in (-.12,0,.125)],.005,.009,False)
        finish(root,"hold-door",b)

# Assembly: titles
def titles(root):
    for d in (1,-1):
        b = blank()
        x = 9.937 if d==1 else -29.57
        roman(b,("title",d,x,5.481,.06142,.0456,.0038),"Gold")
        finish(root,"emirates-gilt",b)
    b = blank()
    # The rounded red panel follows the ventral contour; its white
    # lettering reads nose to tail from below.
    rows = []
    for s in spacing(19.928,33.204,151):
        r = .768
        k = min(s-19.928,33.204-s)
        w = 2.123 if k>=r else 2.123-r+sqrt(max(0,r*r-(r-k)**2))
        rows.append([underside(x,s,.006) for x in spacing(-w,w,55)])
    surface(b,"Red",rows,False)
    roman(b,("belly-title",1,20.573,-1.473,.03753,.039,.014),"Pearl")
    finish(root,"ventral-title",b)

# Assembly: mastheads
def mastheads(root):
    for d in (1,-1):
        b = blank()
        calligraphy(b,("wingtip",d,50.358*d-.415,6.002,.00834,.00878,.0048),"Pearl")
        finish(root,"fence-insignia",b)
    for x,s,z in engine_centres():
        for d in (1,-1):
            b = blank()
            for face in (1,-1):
                calligraphy(b,("cowl",face,3.044*face-.704,-.933,.0142,.0163,.0047),"Gold")
            finish(root,"gold-roundel",b,(x*d,s-MID,z))

# Assembly: national_colours
def national_colours(root):
    bins = [blank() for i in range(4)]
    caches = [{} for i in range(4)]
    flag_ribbons(bins,caches,True,0)
    for band in (0,1,2):
        flag_ribbons(bins,caches,False,band)
    finish(root,"aft-pennant",bins[0])
    finish(root,"fin-colours",bins[1])
    hinges = [o for o in scene.objects if o.get("part")=="rudder-axis"]
    for axis in hinges:
        attach(axis,"rudder-colours",bins[2 if axis.location.z<15 else 3])
    letters = blank()
    for d in (1,-1):
        legend(letters,"Ink",("body",d),"A6-EOE",d*56.89-.852,5.38,1.704,.282,.151,.088,.0076)
    finish(root,"registration",letters)

# Assembly: signatures
def signatures(root):
    for d in (1,-1):
        b = blank()
        anchor = 30.77 if d==1 else -37.39
        arabic_name(b,("title",d,anchor,7.331,.0838,.065,.0044))
        finish(root,"arabic-script",b)
        plaque = blank()
        legend(plaque,"Ink",("body",d),"AIRBUS A380-800",d*3.26-.658,6.106,1.317,.078,.16,.137,.0064)
        finish(root,"type-mark",plaque)
        band = blank()
        for i,material in enumerate(("Graphite","Pearl","Aqua")):
            rows = []
            for z in spacing(6.762+i*.17,7.213+i*.155,33):
                u = (z-6.762-i*.17)/(.451-i*.015)
                a,b,r = fence_panel(z)
                t = 1-u
                left = a+(b-a)*(.061+.754*t*t)
                right = b-.013
                rows.append([fence_point(d,s,z,-1,.0043+i*.00061) for s in spacing(left,right,20)])
            surface(band,material,rows,False,flip=d<0)
        rows = []
        for z in spacing(6.482,7.173,48):
            a,b,r = fence_panel(z)
            t = (z-6.482)/.691
            left = a+.024+(b-a)*(.276*max(0,1-1.7*t))
            right = left + (b-left)*(.601*(1-t)**.814+.002)
            rows.append([fence_point(d,s,z,-1,.0053) for s in spacing(left,right,20)])
        surface(band,"Red",rows,False,flip=d<0)
        finish(root,"inner-flag",band)

# Assembly: flight_deck
def flight_deck(root):
    group = link(root,"flight-deck")
    for key in ("Cockpit","Heat"):
        mat = materials[key]
        shader = mat.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Alpha"].default_value = .528 if key=="Cockpit" else .642
        mat.surface_render_method = "BLENDED"
        mat.use_backface_culling = False
    brow = blank()
    # Wrap the anti-glare shelf past the centreline first officers' displays.
    for ul in (-1,1):
        rows = []
        for s,w,z in [(1.76,.386,6.676),(1.962,.905,6.818),(2.096,1.028,6.858),
                      (2.42,1.301,6.905),(2.642,1.38,6.906),(2.673,1.44,6.884)]:
            rows.append([(w*u,s-MID,z-.202*u*u+.063*ul) for u in spacing(-1,1,58)])
        surface(brow,"Cabin",rows,False,ul==1)
        stroke(brow,"Dark",rows[-1],.023,12)
    shelf = [(u*1.367,2.635-MID,6.963-.197*u*u) for u in spacing(-1,1,63)]
    stroke(brow,"Dark",shelf,.039,18)
    oval(brow,"Cabin",(0,2.445-MID,6.8),(.62,.288,.241),48,24)
    oval(brow,"Gasket",(0,3.32-MID,6.284),(.323,1.327,.444),47,20)
    for i in (-.13,-.051,.051,.13):
        a = Vector((i,2.938-MID,6.687))
        b = a+Vector((0,-.076,.099))
        ram(brow,"Silver",a,b,.016,.02,12)
        ram(brow,"Silk",b-Vector((.027,0,0)),b+Vector((.027,0,0)),.03,.03,20)
    oval(brow,"Cabin",(0,3.576-MID,7.677),(.365,.785,.192),47,28)
    for side in (1,-1):
        t = side*.737
        for j in range(4):
            x = t+side*(j-1.5)*.119
            ram(brow,"Steel",Vector((x,2.51-MID,6.947)),Vector((x,2.55-MID,6.968)),.048,.034,12)
        r = Vector((side*1.277,3.437-MID,6.36))
        oval(brow,"Cabin",r,(.19,.402,.335),32,18)
        stroke(brow,"Gasket",[r,r+Vector((0,-.115,.255)),r+Vector((.01,-.152,.453))],.031,14)
        oval(brow,"Wine",r+Vector((0,-.197,.426)),(.019,.016,.019),12,9)
        # Paired adjustable seats, split head restraints, shoulder harnesses.
        oval(brow,"Seat",(t,3.526-MID,6.362),(.349,.404,.175),44,24)
        oval(brow,"Seat",(t,3.918-MID,6.815),(.357,.139,.524),44,28)
        for k in (1,-1):
            grip = Vector((t+.276*k,3.593-MID,6.636))
            oval(brow,"Cabin",grip,(.06,.25,.056),24,12)
            x = t+k*.119
            ram(brow,"Steel",Vector((x,3.92-MID,7.11)),Vector((x,3.93-MID,7.371)),.018,.018)
            belt = [(t+k*h,y-MID,z) for h,y,z in ((.157,3.914,7.298),(.184,3.806,7.195),
                     (.236,3.774,6.989),(.216,3.765,6.773),(.095,3.732,6.544))]
            stroke(brow,"Cabin",belt,.026,12)
        oval(brow,"Silk",(t,3.911-MID,7.363),(.227,.113,.144),40,22)
        # Tint is confined to the six panes. Opaque internal frames line
        # the apertures, so a grazing view does not look into an empty hull.
        for path in glass_paths():
            rows = [[skin(side,s,radians(a),depth) for s,a in path] for depth in (-.042,-.013,.008)]
            surface(brow,"Gasket",rows,True,side<0)
            stroke(brow,"Cabin",rows[0],.017,10,True)
    oval(brow,"Cabin",(0,4.716-MID,6.141),(2.35,.092,2.482),62,36)
    oval(brow,"Dark",(0,3.905-MID,5.899),(2,1.705,.076),62,16)
    for i,(x,y,z) in enumerate(brow[0]):
        s = y+MID
        r,base,roof,drop = fus(s)
        z = max(base+.019,min(roof-.019,z))
        clearance = cabin(1,s,z)[0]-.011
        brow[0][i] = (min(clearance,max(-clearance,x)),y,z)
    finish(group,"bridge",brow)


# Assembly: forebody
def forebody(root):
    group = link(root,"sensors")
    for d in (1,-1):
        b = blank()
        # The parked blade sits against the lower edge of the curved
        # windshield. A shaped pantograph connects it to the pivot.
        arc = []
        for x in spacing(.139,.875,24):
            z = 6.912+.093*x*x
            s,t = pane_position(x,z)
            arc.append(Vector(skin(d,s,radians(t),.032)))
        stroke(b,"Gasket",arc,.013,10)
        stroke(b,"Dark",[a+Vector((0,-.006,.011)) for a in arc],.009,8)
        path = [Vector(skin(d,s,radians(t),.037)) for s,t in [(2.075,61.4),(2.054,62.7),(2.011,66.1)]]
        path += [arc[16]+Vector((0,-.025,.011)),arc[11]+Vector((0,-.016,.012))]
        stroke(b,"Dark",path,.015,12)
        stroke(b,"Steel",[p+Vector((d*.005,-.002,.012)) for p in path[:-1]],.0054,8)
        for n,p in enumerate((path[0],path[2],path[-1])):
            r = .036 if n==0 else .018
            oval(b,"Gasket",p,(r,r,r),19,9)
            oval(b,"Rivet",p+Vector((0,-r*.76,.011)),(r*.45,r*.32,r*.4),14,8)
        finish(group,"wipers",b)
        b = blank()
        for s,z,r in [(3.994,6.445,.035),(4.021,5.747,.038),(4.066,5.331,.037),(2.87,5.59,.042)]:
            q = Vector(cabin(d,s,z,.002))
            normal = Vector(cabin(d,s+.01,z))-Vector(cabin(d,s-.01,z))
            tangent = Vector(cabin(d,s,z+.01))-Vector(cabin(d,s,z-.01))
            n = normal.cross(tangent).normalized()*d
            u = q+n*.031
            ram(b,"Edge",q-n*.011,u,r+.044,r+.042)
            ram(b,"Steel",q+n*.029,u+n*.009,r+.006,r)
            for f,v in ring_angles(6):
                a = Vector(cabin(d,s+f*.064,z+v*.063,.014))
                oval(b,"Rivet",a,(.004,.004,.004),9,5)
            if s>3.7:
                t = u+n*.126+Vector((0,-.091,-.012))
                ram(b,"Titanium",u,t,.022,.015,16)
                ram(b,"Silver",t,t+Vector((0,-.113,0)),.013,.0095,16)
                ram(b,"Ink",t+Vector((0,-.113,0)),t+Vector((0,-.115,0)),.007,.007)
            else:
                ram(b,"Gasket",u,u+n*.013,.029,.031)
        for j in (-1.218,-.541,.397,1.157):
            stroke(b,"Edge",[skin(d,s,j,.002) for s in spacing(.147,nose_join(j)-.019,29)],.0046,10)
        for x,z in ((3.146,5.342),(5.819,4.09),(4.106,4.614)):
            seam_line(b,d,"Edge",rounded(x,z,.321,.192,.038,.04,5,6),.004,.002)
        finish(group,"static-ports",b)

# Assembly: high_lift
def high_lift(root):
    # Two inboard droop noses, six slats, the eight spoiler outlines and
    # the walk limit. Distances are from the leading edge at each station.
    for d in (1,-1):
        b = blank()
        zones = [(7.07,10.155,1.287),(10.18,14.067,1.251),
                 (15.271,18.158,1.169),(18.181,21.194,1.128),(21.21,24.522,.994),
                 (26.431,30.322,.976),(30.358,34.23,.864),(34.254,38.15,.772)]
        for a,c,u in zones:
            for face in (1,-1):
                guide = []
                for x in spacing(a,c,43):
                    pos,end = section("wing",x)[:2]
                    h = u*(1-.069*(x-a)/(c-a))/(end-pos)
                    if face<0:
                        h *= .76
                    guide.append((x,h))
                panel_stroke(b,"Seam","wing",d,guide,.008,face)
                panel_stroke(b,"Edge","wing",d,[(x,h-.0031) for x,h in guide],.0055,face)
                for x,h in (guide[0],guide[-1]):
                    pos,end = section("wing",x)[:2]
                    path = [(x+.518*t*(end-pos),h-t) for t in spacing(0,h,31)]
                    panel_stroke(b,"Seam","wing",d,path,.006,face)
            for f in (.14,.733):
                x = a+(c-a)*f
                start,end = section("wing",x)[:2]
                h = .58/(end-start)
                p = foil("wing",d,x,h,-1)
                oval(b,"Titanium",p,(.075,.268,.035),20,10)
        finish(root,"high-lift",b)
        b = blank()
        strips = [4.768,6.996,9.046,11.21,13.43,15.872,18.286,22.42,25.53]
        for i in range(len(strips)-1):
            a,c = strips[i]+.058,strips[i+1]-.063
            rows = []
            for x in spacing(a,c,25):
                start,end,z,w,r,h,y,t = section("wing",x)
                u = t-(1.709-.039*(x-4.7))/(end-start)
                rows.append([(x,s) for s in spacing(u,t-.0038,17)])
            outline = rows[0]+[k[-1] for k in rows[1:-1]]+rows[-1][::-1]+[k[0] for k in rows[1:-1][::-1]]
            panel_stroke(b,"Seam","wing",d,outline,.0085,1,True)
            panel_stroke(b,"Score","wing",d,[k[0] for k in rows],.014,1,False,.004)
            for ix in (4,11,19):
                panel_stroke(b,"Steel","wing",d,[(x,t+.004) for x,t in [k[0] for k in rows[ix-1:ix+2]]],.013)
            for j in (1,5,23):
                panel_stroke(b,"Edge","wing",d,rows[j],.004)
        for x in (4.81,7.027,10.161,11.251,13.078,14.58,15.228,18.22,20.36,21.174,
                  24.256,25.579,27.23,29.763,30.354,31.96,33.777,34.25,37.661,38.139):
            h = min(section("wing",x)[-1]-.139,.596)
            for face in (1,-1):
                panel_stroke(b,"Edge","wing",d,[(x,t) for t in spacing(.135,h,34)],.0049,face)
        finish(root,"spoiler-panels",b)
        b = blank()
        for x0,x1 in ((4.609,11.248),(11.391,25.624),(25.789,37.67)):
            for f in (1,-1):
                for t in (.216,.472):
                    panel_stroke(b,"Edge","wing",d,[(x,t) for x in spacing(x0,x1,86)],.004,f)
                for x in spacing(x0+.567,x1-.558,9):
                    le,te = section("wing",x)[:2]
                    h = te-le
                    path = rounded(x,.35,.582,.51/h,.21,.206/h,8,4)
                    panel_stroke(b,"Edge" if f>0 else "Score","wing",d,path,.0049,f,True)
        for x0,x1 in ((5.105,12.526),(12.534,24.157),(24.169,32.18)):
            coords = [(u,.224) for u in spacing(x0,x1,78)]
            panel_stroke(b,"Seam","wing",d,coords,.008)
        for s in (0,.528):
            coords = [(x,.238+s*.718) for x in spacing(5.1,31.98,149)]
            panel_stroke(b,"Score","wing",d,coords,.004)
        finish(root,"walk-lines",b)

# Assembly: apu
def apu(root):
    b = blank()
    ring = ring_angles(160)
    grid = [[skin(1,LENGTH,math.atan2(y,x)) for x,y in ring]]
    for dy,w,h,z in [(.023,.475,.651,8.327),(.045,.463,.641,8.33),
                     (.052,.438,.62,8.334),(.081,.42,.577,8.36),(.193,.403,.514,8.4),
                     (.373,.37,.415,8.477),(.386,.364,.408,8.48),(.38,.342,.383,8.48),
                     (.351,.335,.373,8.487),(.21,.341,.364,8.475),(-.853,.357,.372,8.412),
                     (-.87,.006,.006,8.412)]:
        grid.append([(x*w,LENGTH+dy-MID,z+y*h) for x,y in ring])
    tones = ["Porcelain","Edge","Seam","Steel","Titanium","Hot","Steel","Silver","Trail",
             "Liner","Dark","Mouth"]
    surface(b,"Steel",grid)
    for i,m in enumerate(tones):
        b[2][160*i:160*i+160] = [m]*160
    polygon(b,"Mouth",grid[-1],True)
    for x,y in ring_angles(36):
        oval(b,"Rivet",(x*.428,LENGTH+.069-MID,8.35+y*.602),(.009,.009,.009),10,5)
    for d in (1,-1):
        for r,m,off in [(.238,"Seam",.006),(.216,"Steel",.011),(.198,"Mouth",.015)]:
            path = [(69.813+r*c,8.51+r*v) for c,v in ring_angles(48)]
            seam_line(b,d,m,path,.009,off)
            bin_panel(b,d,m,path,off)
        seam_line(b,d,"Seam",rounded(67.641,7.358,1.529,.619,.097,.104,6,29),.007)
    finish(root,"apu-exhaust",b)


# Assembly: spine
def spine(root):
    b = blank()
    # Low drag satellite fairing and the small navigation and communications
    # antennas along the centreline. The feet nest into the curved crown.
    pc = fus(44.52)[2]
    table = [(33.11,0,pc-.024,.029,.014),(33.295,0,pc-.018,.377,.131),
             (33.612,0,pc-.043,.602,.248),(34.046,0,pc-.058,.749,.331),
             (34.602,0,pc-.059,.802,.343),(35.021,0,pc-.045,.765,.303),
             (35.53,0,pc-.039,.691,.229),(36.103,0,pc-.041,.397,.147),
             (36.473,0,pc-.043,.041,.048)]
    pod(b,"Fairing",[(s+10.032,x,z,r,h) for s,x,z,r,h in table],82,51)
    for y,rx,ry,h in ((15.353,.079,.246,.334),
                       (31.037,.061,.163,.353),(52.757,.074,.214,.304),
                       (13.553,.069,.152,-.284),(17.651,.083,.199,-.268),(51.929,.077,.163,-.31)):
        sign = 1 if h>0 else -1
        z = fus(y)[2] if sign==1 else fus(y)[1]
        oval(b,"Pylon",(0,y-MID,z),(.096,ry*1.38,.047),32,12)
        rows = []
        for t in spacing(0,1,23):
            g = sin(pi*.5*t)
            r = (1-.552*t)*rx*.6
            c = ry*(1-.582*t)
            rows.append([(x*r,(y-MID)+g*.21+v*c,z+t*h) for x,v in ring_angles(35)])
        surface(b,"Porcelain",rows,flip=sign==1,caps=True)
    for y in (11.362,13.284,18.551,19.397,39.533):
        z = fus(y)[2]
        oval(b,"Pylon",(0,y-MID,z),(.142,.311,.049),32,12)
    for y,sign in ((23.126,1),(32.235,-1)):
        z = fus(y)[2] if sign==1 else junction(y)[1]
        base = Vector((0,y-MID,z))
        for r,h,off,m in [(.151,.056,.013,"Titanium"),(.098,.04,.052,"Gasket"),(.074,.064,.063,"NavRed")]:
            oval(b,m,base+Vector((0,0,off*sign)),(r,r*1.41,h),36,16)
    finish(root,"comms-and-beacons",b)


# Assembly: landing_lights
def landing_lights(root):
    for d in (1,-1):
        b = blank()
        for x in (5.034,5.252):
            pc = foil("wing",d,x,.0008)
            p = Vector(pc)
            v = Vector((.603*d,-.788,-.127)).normalized()
            oval(b,"Fairing",p,(.159,.171,.134),30,19)
            for m,r,h in (("Gasket",.114,.108),("Chrome",.106,.139),("Window",.083,.163)):
                ram(b,m,p,p+v*h,r,r,40)
            oval(b,"Lamp",p+v*.154,(.066,.059,.062),28,14)
        finish(root,"landing-light",b)
        b = blank()
        for s,t in ((18.321,-.336),(42.24,-.412)):
            w = (.442 if s<25 else .336)
            phi = t if d==1 else -pi-t
            rows = []
            for x in spacing(0,1,31):
                rows.append([fair(s+x*.824,phi+d*u,.006) for u in spacing(-w*(x+.141)*.294,w*(x+.141)*.294,15)])
            surface(b,"Steel",rows,False,d<0)
            path = [p[0] for p in rows]+rows[-1][1:]+[p[-1] for p in rows[:-1][::-1]]+rows[0][-2:0:-1]
            stroke(b,"Seam",path,.009,9,True)
            for x in (22,25,28,30):
                stroke(b,"Gasket",rows[x],.016,9)
        finish(root,"ram-intakes",b)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Keep the Emirates gold lettering metallic and the flag colours under one clear layer.
    # Use a fine acoustic liner inside the GP7200 and a softer sheen on both decks of windows.
    apply_finishes(root, [
        layer("Porcelain Pearl", "paint", .053, .304, .315, coat=(.599,.129), pitch=3.882),
        layer("Gold", "paint", .674, .347, .243, coat=(.417,.154), pitch=1.419),
        layer("Red Scarlet Claret Graphite Slate CarbonBlack Cloud Aqua Leaf Jade", "paint", .106, .328, .265, coat=(.509,.144), pitch=2.465),
        layer("Shade", "glass", .205, .219, coat=(.443,.119)),
        layer("Liner", "liner", .487, .617, .679, pitch=.173),
        layer("Silence", "liner", .206, .748, .646, pitch=.153),
        layer("Carbon", "alloy", .66, .435, .329, pitch=.526),
        layer("Radome", "paint", .034, .389, .293, coat=(.371,.204), pitch=1.977),
        layer("Fairing Pylon", "paint", .088, .388, .298, coat=(.422,.164)),
        layer("Belly Flap", "paint", .173, .424, .313, coat=(.327,.186), pitch=3.09),
        layer("Seam Score", "trim", .233, .469),
        layer("Edge", "alloy", .575, .424, .335),
        layer("Gasket Dark Mouth", "trim", .044, .689),
        layer("Cockpit", "glass", .357, .076, coat=(.729,.047)),
        layer("Heat", "glass", .479, .109, coat=(.682,.069)),
        layer("Window", "glass", .376, .119, coat=(.633,.075)),
        layer("Sheer", "glass", .286, .158, coat=(.482,.09)),
        layer("Steel Rivet Amber", "alloy", .804, .446, .392),
        layer("Mullion", "alloy", .713, .38, .317),
        layer("Silver", "alloy", .926, .29, .367, pitch=.94),
        layer("Titanium", "alloy", .884, .372, .407, pitch=.587),
        layer("Chrome", "chrome", .976, .119),
        layer("Spinner", "paint", .219, .341, .257, coat=(.376,.155), pitch=.735),
        layer("Hot", "temper", .821, .454, .538, pitch=1.226),
        layer("Trail", "temper", .772, .552, .592, pitch=.916),
        layer("Rubber", "rubber", .016, .816, .644, colour="292b2e"),
        layer("Tread", "rubber", .009, .858, .802, colour="363737"),
        layer("Letter Grease", "trim", .04, .652),
        layer("Hub", "paint", .314, .481, .327, coat=(.258,.198)),
        layer("Brake", "alloy", .618, .658, .512),
        layer("Cabin", "trim", .089, .676),
        layer("Seat Silk", "weave", .036, .843, .481),
    ])
