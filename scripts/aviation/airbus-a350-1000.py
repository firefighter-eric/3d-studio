"""Airbus A350-1041, MSN 065, F-WLXV. Composite demonstrator at Farnborough.

Dimensions in metres. The deck line rises slightly in the forward CG,
maximum ramp weight pose. Positive X points to port.
"""
from math import pi, tau, sin, cos, atan2, sqrt, radians
from mathutils import Vector

MID = 73.78/2
LENGTH = 72.25
GLASS_END = 4.19
BODY_ROWS = [(0,.02,16),(.02,.2,32),(.2,1.5,64),(1.5,4.2,282),(4.2,8.2,74),
             (8.2,12.7,56),(12.7,51.3,129),(51.3,60,74),(60,67,70),
             (67,71,59),(71,72.25,32)]
PRESSURE_JOINTS = [(4.33,.0036,"Score"),(7.82,.0034,"Score"),(13.64,.004,"Edge"),
                   (20.37,.0035,"Edge"),(26.08,.0045,"Score"),(35.86,.004,"Edge"),
                   (43.55,.0036,"Score"),(51.82,.0039,"Edge"),(55.68,.0043,"Score"),
                   (58.33,.0042,"Edge"),(60.68,.0042,"Score"),(65.75,.0037,"Score"),
                   (67.83,.0042,"Score"),(70.66,.006,"Seam")]

PAINT = {
    "HeatShield": ("292a38",.7,.326), "Core": ("142032",.752,.295),
    "OldGold": ("d4aa63",.539,.262,.38), "Onyx": ("1c2029",.243,.276),
    "Visor": ("12171f",.15,.213,.5), "MaskEdge": ("33373e",.47,.262,.44),
    "Lining": ("d9e6ec",.43,.29,.38), "White": ("fcfcfa",.137,.244,.41), "Graphite": ("222934",.172,.255,.39),
    "Twill": ("49505b",.27,.273,.38), "Fibre": ("343b46",.32,.268,.38),
    "Tow": ("636b76",.25,.27,.37), "Tape": ("b1bac5",.33,.26,.39),
    "Titles": ("111d31",.18,.242,.398), "Haze": ("a8b0ba",.35,.278,.417),
    "LetterBlue": ("252e40",.173,.257,.42),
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
    "Amber": ("c0883d",.64,.41), "Mouth": ("101319",.083,.62),
}

# Assembly helpers
# Airliner tools

def stations():
    # Station, half-beam, keel, crown, drop of maximum beam. The
    # radome, brow and tailcone have independent curvature tables.
    return [(0,.001,3.959,3.961,0),(.002,.038,3.919,4.005,.001),
            (.015,.107,3.849,4.078,.003),(.045,.173,3.77,4.163,.009),
            (.09,.245,3.712,4.231,.017),(.25,.433,3.54,4.401,.046),
            (.45,.601,3.392,4.591,.081),(.63,.738,3.275,4.778,.127),
            (.82,.875,3.17,4.96,.169),(.98,.969,3.1,5.103,.212),
            (1.25,1.105,3.009,5.353,.247),(1.54,1.226,2.906,5.629,.282),
            (1.79,1.324,2.826,5.864,.31),(2,1.405,2.767,6.061,.326),
            (2.25,1.49,2.71,6.292,.343),(2.6,1.606,2.64,6.62,.363),
            (2.83,1.68,2.605,6.833,.371),(3.19,1.783,2.558,7.08,.376),
            (3.61,1.91,2.511,7.33,.374),(4,2.021,2.48,7.509,.369),
            (4.63,2.187,2.438,7.751,.334),(5.25,2.319,2.414,7.913,.306),
            (6.4,2.556,2.4,8.158,.242),(7,2.651,2.393,8.241,.206),
            (8,2.788,2.389,8.328,.165),(9,2.887,2.39,8.403,.107),
            (10,2.951,2.393,8.463,.066),(11.5,2.969,2.401,8.487,.052),
            (14,2.97,2.412,8.5,.049),(21,2.97,2.446,8.532,.049),
            (28,2.97,2.481,8.565,.049),(36,2.97,2.516,8.6,.049),
            (43,2.97,2.548,8.631,.049),(51.63,2.97,2.59,8.673,.049),
            (52.71,2.97,2.631,8.677,.036),(54.85,2.959,2.821,8.678,.018),
            (56,2.94,2.976,8.666,-.017),(57.4,2.9,3.239,8.624,-.071),
            (58.5,2.839,3.473,8.57,-.108),(59.5,2.746,3.693,8.528,-.143),
            (60.5,2.593,3.915,8.479,-.176),(61.8,2.335,4.213,8.419,-.208),
            (63,2.067,4.496,8.356,-.208),(64,1.829,4.754,8.281,-.193),
            (65,1.589,5.015,8.214,-.132),(66,1.356,5.269,8.131,-.084),
            (67,1.178,5.506,8.059,-.046),(68,1.062,5.778,7.994,-.013),
            (69,.973,6.01,7.932,.008),(70,.853,6.264,7.86,.014),
            (70.66,.755,6.424,7.808,.01),(71.27,.628,6.56,7.698,.006),
            (72.25,.374,6.7,7.448,0)]


def fus(s):
    if "sections" not in workshop:
        workshop["sections"] = stations()
        workshop["samples"] = {}
    cache = workshop["samples"]
    if s not in cache:
        cache[s] = profile(workshop["sections"],s)
    return cache[s]


def nose_join(t):
    return 1.354-.327*sin(t)+.043*cos(t)**2


def body_panel(s,t):
    if s>=70.66:
        return "Titanium"
    return "Radome" if s<nose_join(t) else "Porcelain"


def section_point(x,z):
    a,b = 1.361,4.45
    for i in range(24):
        mid = .5*(a+b)
        if cabin(1,mid,z)[0]<x:
            a = mid
        else:
            b = mid
    return mid,math.degrees(theta_at(mid,z))

def glass_paths():
    # Forward pair and DV windows measured in the nose elevation,
    # eyebrow windows in profile. Parameterise all six on the native loft.
    a = [(.079,5.91),(.08,5.842),(.125,5.831),(.202,5.829),
         (.339,5.824),(.639,5.845),(.796,5.857),
         (.872,5.864),(.917,5.884),(.902,5.965),
         (.893,6.076),(.871,6.301),(.855,6.397),
         (.846,6.454),(.816,6.479),(.741,6.473),
         (.54,6.461),(.314,6.433),(.162,6.403),
         (.097,6.39),(.083,6.36),(.079,6.289),
         (.075,6.202),(.074,5.993),(.079,5.91)]
    b = [(.994,5.941),(1.002,5.879),(1.04,5.862),(1.097,5.852),
         (1.201,5.834),(1.326,5.812),(1.417,5.8),
         (1.493,5.79),(1.509,5.825),(1.488,5.882),
         (1.415,6.042),(1.272,6.283),(1.187,6.399),
         (1.16,6.445),(1.087,6.46),(1.014,6.466),
         (.971,6.466),(.949,6.448),(.96,6.394),
         (.967,6.273),(.981,6.082),(.994,5.941)]
    c = [(3.348,5.879),(3.35,5.814),(3.392,5.774),(3.475,5.782),
         (3.653,5.784),(3.916,5.843),(4.006,5.956),
         (4.072,6.037),(4.015,6.158),(3.934,6.236),
         (3.822,6.355),(3.58,6.405),(3.439,6.41),
         (3.391,6.41),(3.355,6.39),(3.352,6.334),
         (3.347,6.218),(3.344,6.001),(3.348,5.879)]
    paths = [[section_point(x,z) for x,z in bezier(p,14)[:-1]] for p in (a,b)]
    paths.append([(s,math.degrees(theta_at(s,z))) for s,z in bezier(c,14)[:-1]])
    return paths


def lifting_stations(k):
    # Ground shape. The break in the leading edge is at the engine pylon.
    # Separate rising wingtip sections extend beyond 29.49 m.
    if k=="wing":
        return [
            (2.663,25.31,40.405,4.396,3.384,1.356,.137,.022,0),
            (3.092,25.854,39.789,4.516,3.457,1.291,.136,.022,0),
            (3.5,26.53,39.721,4.572,3.547,1.243,.131,.022,0),
            (4.12,27.16,39.735,4.66,3.722,1.134,.125,.022,0),
            (5.3,28.081,39.771,4.79,3.995,.987,.121,.021,0),
            (6.88,29.291,39.823,4.975,4.321,.821,.118,.021,0),
            (7.85,30.031,39.857,5.081,4.519,.761,.115,.02,0),
            (8.49,30.524,39.872,5.156,4.641,.714,.113,.02,0),
            (9.86,31.562,40.006,5.309,4.867,.636,.1,.019,0),
            (10.5,32.047,40.144,5.377,4.96,.607,.089,.018,0),
            (11.47,32.726,40.399,5.474,5.104,.551,.086,.018,0),
            (12.32,33.322,40.687,5.559,5.243,.484,.08,.018,0),
            (13.42,34.086,41.094,5.662,5.413,.442,.078,.018,0),
            (14.51,34.85,41.514,5.766,5.55,.398,.072,.018,0),
            (16.13,35.983,42.151,5.924,5.753,.352,.066,.017,0),
            (17.02,36.602,42.499,6.007,5.859,.326,.061,.016,0),
            (18.54,37.665,43.096,6.137,6.018,.291,.053,.016,0),
            (20.1,38.756,43.701,6.274,6.184,.267,.047,.015,0),
            (22,40.081,44.5,6.431,6.37,.241,.041,.015,0),
            (24,41.484,45.339,6.592,6.565,.221,.03,.013,0),
            (25.79,42.736,46.099,6.737,6.726,.201,.024,.013,0),
            (27.6,44.003,46.86,6.874,6.872,.181,.021,.012,0),
            (28.8,44.837,47.365,6.964,6.967,.168,.018,.011,0),
            (29.49,45.31,47.651,7.018,7.026,.159,.016,.011,0)]
    if k=="tail":
        return [
            (.75,64.398,70.639,6.539,6.323,.497,.015,.013,0),
            (1.7,65.162,70.974,6.652,6.492,.4,.013,.012,0),
            (2.55,65.822,71.28,6.757,6.678,.305,.011,.011,0),
            (3.13,66.279,71.513,6.838,6.79,.25,.009,.011,0),
            (4.5,67.357,72.011,7.02,7.005,.187,.008,.01,0),
            (6,68.534,72.556,7.225,7.197,.152,.007,.01,0),
            (8,70.106,73.273,7.501,7.485,.109,.005,.009,0),
            (8.59,70.645,73.493,7.591,7.587,.096,.004,.009,0),
            (9.021,71.363,73.649,7.664,7.66,.08,.003,.008,0),
            (9.227,71.879,73.719,7.699,7.691,.064,.002,.008,0),
            (9.351,72.398,73.765,7.724,7.719,.048,.001,.007,0),
            (9.395,72.906,73.78,7.743,7.74,.021,0,.006,0)]
    return [
        (7.37,57.752,68.899,0,0,.746,0,.034,0),
        (8.017,59.627,69.288,0,0,.697,0,.032,0),
        (8.281,60.37,69.412,0,0,.643,0,.03,0),
        (8.427,60.766,69.488,0,0,.618,0,.029,0),
        (8.606,61.535,69.568,0,0,.597,0,.027,0),
        (8.814,62.208,69.667,0,0,.573,0,.026,0),
        (9.384,62.851,69.935,0,0,.544,0,.023,0),
        (10.366,63.782,70.404,0,0,.507,0,.022,0),
        (12.36,65.704,71.327,0,0,.436,0,.02,0),
        (14.36,67.694,72.262,0,0,.375,0,.018,0),
        (15.86,69.186,72.969,0,0,.333,0,.016,0),
        (16.864,70.179,73.437,0,0,.291,0,.014,0),
        (17.08,70.453,73.519,0,0,.262,0,.012,0),
        (17.179,70.785,73.55,0,0,.206,0,.011,0),
        (17.26,71.752,73.557,0,0,.088,0,.009,0)]


def hinge_station(k,x,record):
    a,b = record[:2]
    if k=="tail":
        h = 68.344+.491*x
    elif k=="fin":
        h = 61.654+.63*x
    elif x<10.6:
        h = 38.927+.012*x
    elif x<20.1:
        h = 39.041+.426*(x-10.5)
    else:
        h = 42.579+.466*(x-20)
    return [*record[:-1],max(.317,min(.966,(h-a)/(b-a)))]


def shark_station(a):
    if "shark" not in workshop:
        # Arc station, span, height, LE and TE, cant, half depth.
        workshop["shark"] = [
            (0,29.49,7.022,45.31,47.651,0,.159),
            (.17,29.659,7.035,45.432,47.726,6.1,.155),
            (.54,30.027,7.082,45.705,47.893,9.1,.15),
            (.93,30.409,7.163,46.016,48.073,15,.148),
            (1.292,30.756,7.276,46.306,48.226,20.6,.146),
            (1.618,31.051,7.411,46.601,48.403,27.9,.144),
            (1.97,31.35,7.599,46.899,48.628,35.76,.139),
            (2.278,31.589,7.795,47.172,48.881,43.4,.137),
            (2.642,31.833,8.064,47.511,49.169,53.1,.135),
            (3.051,32.074,8.422,47.979,49.538,65.5,.127),
            (3.484,32.26087,8.83,48.552,49.982,76.45,.119),
            (3.824,32.32177,9.165,49.061,50.351,83.6,.105),
            (4.005,32.33,9.347,49.437,50.504,87.1,.087),
            (4.077,32.333,9.414,49.854,50.559,89.2,.055),
            (4.109,32.337,9.45,50.376,50.58,90,.015)]
    return profile(workshop["shark"],a)


def tip_point(d,a,u,f,off=0):
    x,z,s,e,angle,depth = shark_station(a)
    v = radians(angle)
    t = a/4.109
    camber = (1-t)*(.008*(u-.5)+.064*u*(1-u))
    radius = depth*(1.4845*sqrt(u)-.63*u-1.758*u*u+1.4215*u**3-.518*u**4)
    h = ((.011-.007*t)*u**3+radius)*f+camber+off*f
    return d*(x-h*sin(v)),s+(e-s)*u-MID,z+h*cos(v)


def cowl_point(u,t,off=0):
    # XWB-97 inlet highlight, barrel, translating cowl, annular outlet.
    # Shaft datum at 2.70 m. The bottom panel and mast run lower than
    # the axisymmetric part of the fairing.
    if "cowl" not in workshop:
        workshop["cowl"] = [
            (0,1.619,1.622,-.128,-.026),(.009,1.652,1.651,-.128,-.025),
            (.034,1.689,1.688,-.127,-.024),(.088,1.736,1.729,-.121,-.022),
            (.178,1.787,1.782,-.114,-.02),(.338,1.835,1.826,-.104,-.019),
            (.731,1.897,1.875,-.084,-.012),(1.251,1.948,1.917,-.066,-.006),
            (1.683,1.967,1.9329,-.041,-.0049),(1.95,1.97,1.9374,-.018,-.0024),
            (2.159,1.97,1.936,-.003,-.001),(2.482,1.967,1.924,.004,.002),
            (2.956,1.944,1.887,.007,.006),(3.574,1.903,1.83,.01,.008),
            (4.31,1.821,1.738,.013,.007),(5.111,1.71,1.618,.023,.005),
            (5.902,1.577,1.48,.03,.003),(5.956,1.564,1.469,.026,.003)]
        workshop["cowls"] = {}
    if u not in workshop["cowls"]:
        workshop["cowls"][u] = profile(workshop["cowl"],u)
    w,h,rake,centre = workshop["cowls"][u]
    return ((w+off)*cos(t),u+rake*sin(t),centre+(h+off)*sin(t))


def nacelle():
    b = blank()
    n = 288
    rows,names = [],[]
    for u,r,h,rake,m in [(5.929,1.54,1.44,.023,"Trail"),(5.744,1.548,1.45,.023,"Steel"),
                         (5.294,1.571,1.48,.02,"Carbon"),(4.227,1.562,1.51,.015,"Carbon"),
                         (3.042,1.532,1.527,0,"Liner"),(2.684,1.52,1.517,0,"Steel"),
                         (1.909,1.512,1.512,0,"Silence"),(1.618,1.514,1.514,0,"Steel"),
                         (1.451,1.51,1.51,0,"Liner"),(1.232,1.495,1.495,-.041,"Liner"),
                         (.948,1.483,1.483,-.076,"Silence"),(.81,1.48,1.48,-.08,"Liner"),
                         (.417,1.488,1.488,-.109,"Liner"),(.365,1.492,1.492,-.118,"Titanium"),
                         (.328,1.495,1.495,-.121,"Silver"),(.244,1.502,1.502,-.124,"Silver"),
                         (.142,1.523,1.523,-.125,"Silver"),(.068,1.546,1.546,-.126,"Silver"),
                         (.022,1.575,1.575,-.127,"Silver"),(.006,1.596,1.596,-.128,"Silver")]:
        rows.append([(x*r,u+rake*z,z*h-.026*max(0,1-u)) for x,z in ring_angles(n)])
        names.append(m)
    grid = spacing(0,.072,8)[:-1]+spacing(.072,.37,13)[:-1]+spacing(.37,5.89,91)[:-1]+spacing(5.89,5.956,6)
    for u in grid:
        rows.append([cowl_point(u,j*tau/n) for j in range(n)])
        names.append("Silver" if u<.347 else "Steel" if u>5.89 else "Porcelain")
    rows.append([cowl_point(5.956,j*tau/n,-.018) for j in range(n)])
    names.append("Hot")
    surface(b,"Porcelain",rows+[rows[0]])
    for j,m in enumerate(names):
        b[2][j*n:(j+1)*n] = [m]*n
    return b


def exhaust():
    b = blank()
    # Separate fan bypass and hot core. A long dark plug emerges below
    # the thermally discoloured pylon afterbody.
    rear_duct(b,[(2.41,.566),(2.83,.847),(3.41,1.004),(4.294,1.107),
                 (4.824,1.123),(5.163,1.087),(5.453,1.039),(5.839,.991),
                 (6.14,.948),(6.611,.863),(6.667,.844),(6.668,.815),
                 (6.499,.853),(6.144,.888),(5.711,.914),(5.495,.898),
                 (5.22,.581),(5.068,.098)],
              ["Dark","Carbon","Dark","Liner","Trail","Carbon","Hot","Steel",
               "Hot","Titanium","Amber","Trail","Hot","Trail","Mouth","Mouth","Mouth"],160)
    turn(b,"Mouth",[(2.437,.007),(2.451,.61),(2.514,.707)],112,True)
    rear_duct(b,[(5.109,.184),(5.413,.566),(5.927,.65),(6.383,.648),(6.755,.602),
                 (7.261,.453),(7.894,.251),(8.451,.064),(8.497,.041),(8.494,.03),
                 (8.39,.027),(8.241,.003)],
              ["Mouth","Trail","Hot","HeatShield","HeatShield","Core","Core","Steel",
               "Hot","Mouth","Mouth"],152)
    for y,r in ((4.824,1.121),(5.839,.992),(6.14,.949),(6.604,.866),
                (6.762,.604),(7.263,.455),(7.896,.253)):
        turn(b,"Rivet",[(y-.007,r),(y,r+.005),(y+.007,r-.001)],136)
    return b


def rr_badge(b,side):
    y = 2.046
    loz = blank()
    for k,m,h in [(1,"Silver",.004),(.94,"Onyx",.006)]:
        outline = rounded(y,0,.354*k,.557*k,.054,.051,7,6)
        rows = [[(side*h,y+(s-y)*t-MID,z*t) for s,z in outline] for t in spacing(.02,1,10)]
        surface(loz,m,rows,flip=side<0)
        fan_cap(loz,m,rows[0],side<0)
    slot = ("plate",side,0)
    for z,t in [(.187,"ROLLS"),(-.236,"ROYCE")]:
        legend(loz,"White",slot,t,side*y-.139,z,.278,.048,.139,0,.011)
    for j in (0,1):
        u = side*y-.099+.061*j
        z = -.09-.047*j
        legend(loz,"White",slot,"R",u,z,.161,.21,.106,0,.011)
        for w in (0,.21):
            brush(loz,"White",slot,[(u+.002,z+w),(u+.066,z+w)],.012,.011)
    for t in (-.16,.16):
        brush(loz,"Silver",slot,[(side*y-.16,t),(side*y+.16,t)],.008,.009)
    start = len(b[0])
    for h,u,z in loz[0]:
        a = z/1.932
        b[0].append(cowl_point(u+MID,a if side>0 else pi-a,abs(h)))
    for face,m in zip(loz[1],loz[2]):
        b[1].append(tuple(start+i for i in face))
        b[2].append(m)


def trent_panels(d):
    b = blank()
    # Longitudinal panel rails, latch seams and split fan cowl.
    for u,r,key in ((.371,.007,"Steel"),(.393,.004,"Edge"),(1.567,.005,"Edge"),
                    (3.661,.007,"Seam"),(3.703,.005,"Score"),(5.884,.005,"Score")):
        stroke(b,key,[cowl_point(u,t,.002) for t in spacing(0,tau,168)[:-1]],r,8,True)
    for a in (1.218,1.946,4.617,4.805):
        runs = [(.405,4.14),(5.592,5.861)] if a==4.617 else [(.405,5.861)]
        for start,stop in runs:
            stroke(b,"Score",[cowl_point(u,a,.003) for u in spacing(start,stop,59)],.007,8)
    for j in range(8):
        y = 1.743+j*.247
        q = Vector(cowl_point(y,-pi*.5,-.026))
        for x in (-.093,.093):
            oval(b,"Steel",q+Vector((x,0,-.003)),(.036,.071,.009),16,8)
        stroke(b,"Titanium",[q+Vector((x,0,-.006)) for x in (-.102,.102)],.022,9)
    for side in (1,-1):
        # Access covers and the polished strip closing the bottom of the inlet.
        for x,t,w,h in [(1.946,-.789,.196,.255),(2.717,-.541,.16,.281),
                        (2.156,.257,.151,.108),(4.262,.093,.181,.183),(4.773,-.694,.144,.105)]:
            p = rounded(x,t,w,h/1.89,.037,.021,5,5)
            outline = [cowl_point(y,a if side>0 else pi-a,.006) for y,a in p]
            stroke(b,"Seam",outline,.0048,8,True)
            for u,k in ((.317,.33),(-.317,-.33)):
                angle = t+k*h/1.89
                oval(b,"Steel",cowl_point(x+w*u,angle if side>0 else pi-angle,.009),(.005,.008,.008),9,5)
        for i in range(3):
            t = -.443-i*.011
            stroke(b,"Wine" if i==0 else "Seam",[cowl_point(y,t if side>0 else pi-t,.006)
                   for y in spacing(1.739,1.992-.014*i,7)],.0045,6)
        rr_badge(b,side)
        for y in (1.671,1.814,1.956,2.098):
            t = -.61* pi
            p = cowl_point(y,t if side>0 else pi-t,.004)
            oval(b,"Gasket",p,(.013,.05,.015),12,7)
        # Two small vortex generators on the upper fan cowl.
        ribs = []
        for y in spacing(2.348,3.473,31):
            t = (y-2.348)/1.125
            p = cowl_point(y,pi-.873 if side<0 else .873,-.012)
            w = .009+.244*sin(pi*t)**.521
            ribs.append([(p[0]+side*(w*(c+1)*.52-.043*z),p[1]+w*c*.411,
                          p[2]+.024*z+w*(c+1)*.47) for c,z in ring_angles(16)])
        surface(b,"Fairing",ribs,flip=side<0,caps=True)
    # Lower service grille, inspection port and inlet slot. Follow the
    # shrinking thrust reverser radius on both axes of each recess.
    for j,(y,t,w,h) in enumerate([(4.866,-1.654,1.307,.435),(3.218,-1.953,.205,.287),
                                   (2.578,-1.711,.491,.099)]):
        rad = 1.675 if j==0 else 1.939
        def vent(u,v,off):
            return cowl_point(y+u,t+v/rad,off)
        bevel = min(.043,h*.479)
        rings = []
        for size,off in [(1.08,.002),(1.023,.013),(.985,.014),(.95,.005),(.81,.004),
                         (.55,.004),(.3,.004),(.05,.004)]:
            rings.append([vent(u*size,v*size,off) for u,v in rounded(0,0,w,h,bevel,bevel,6,9)])
        surface(b,"Titanium",rings[:3],flip=True)
        surface(b,"Gasket",rings[2:4],flip=True)
        surface(b,"Mouth",rings[3:],flip=True)
        fan_cap(b,"Mouth",rings[-1])
        if j==0:
            # Shallow casing along the outboard side of the grille.
            ribs = []
            for u in spacing(-.673,.806,28):
                f = max(.003,sin(pi*(u+.673)/1.479))**.543
                ribs.append([vent(u,.303+.097*f*q,.066*f*p) for p,q in ring_angles(24)])
            surface(b,"Fairing",ribs,caps=True)
            for y0 in spacing(-.586,.586,35):
                strips = [[vent(y0+dy,z,off) for z in spacing(-.196,.196,14)]
                          for dy,off in [(-.004,.006),(.005,.018),(.009,.014),(.009,.006)]]
                surface(b,"Steel",strips,False)
            for z in (-.211,.211):
                for u in spacing(-.587,.587,10):
                    oval(b,"Silver",vent(u,z,.016),(.006,.008,.007),10,5)
    # Drain mast beneath the thrust reverser.
    ram(b,"Titanium",(.326,3.381,-1.719),(.331,3.485,-2.054),.039,.032)
    oval(b,"Steel",(.331,3.49,-2.049),(.036,.073,.041))
    for t in spacing(-1.857,-1.228,31):
        u = .518
        stroke(b,"Titanium",[cowl_point(u,t,.003),cowl_point(1.536,t,.003)],.003,6)
    return b


def scissor(b,p,q,a,size):
    # A pair of sprung torque links with machined bushings at the ends
    # and a small hydraulic tube following the outside.
    u = Vector((1,0,0))
    for n,m in enumerate((p,q,a)):
        r = size*(.73 if n==1 else 1)
        ram(b,"Steel",m-r*u*1.37,m+r*u*1.37,r*.681,r*.681,20)
        for d in (1,-1):
            ram(b,"Silver",m+r*u*d*1.34,m+r*u*d*1.446,r*.414,r*.414,14)
    for d in (1,-1):
        ram(b,"Hub",p+size*u*d,q+.64*size*u*d,.422*size,.342*size,18)
        ram(b,"Titanium",q+.57*size*u*d,a+.72*size*u*d,.29*size,.361*size,18)
    stroke(b,"Gasket",[a+size*u*1.022,q+size*u*1.032,p+size*u*1.03],size*.064,9)


def oleo(b,x,y,levels,scale):
    for p,q in zip(levels,levels[1:]):
        ram(b,p[2],(x,y,p[0]),(x,y,q[0]+.006),p[1]*scale,q[1]*scale,40)
    for h,r,m in levels[1:-1]:
        w = r*.124
        ram(b,"Steel" if m=="Chrome" else "Hub",(x,y,h-w),(x,y,h+w),scale*r*1.126,scale*r*1.126,26)


def blister(s,t,d,h=0):
    # Superellipse across the nearly flat keel. The belly titles and the
    # closed landing-gear bays are lifted onto this same coordinate system.
    if "blister" not in workshop:
        workshop["blister"] = [(23.317,.153,2.508,2.639,1.031),
            (23.735,1.073,2.367,2.94,1.177),(24.209,1.813,2.287,3.218,1.26),
            (25.41,2.611,2.161,3.294,1.399),(26.735,2.913,2.101,3.359,1.488),
            (28.682,3.087,2.044,3.402,1.641),(30.94,3.15,1.993,3.41,1.803),
            (33.234,3.161,1.961,3.436,1.881),(34.623,3.172,1.96,3.489,1.944),
            (36.265,3.202,1.976,3.531,2.008),(38.394,3.196,2.013,3.566,1.989),
            (40.157,3.143,2.084,3.596,1.907),(41.703,2.959,2.166,3.607,1.744),
            (43.437,2.635,2.338,3.646,1.536),(44.514,2.391,2.476,3.701,1.403),
            (45.306,1.814,2.572,3.761,1.29),(46.274,.903,2.701,3.705,1.182),
            (46.813,.27,2.866,3.575,1.031)]
        workshop["packs"] = {}
    cache = workshop["packs"]
    if s not in cache:
        cache[s] = profile(workshop["blister"],s)
    w,z,a,q = cache[s]
    x = sin(t)
    c = max(-1,min(1,cos(t)))
    fac = math.copysign((1-abs(x)**(2*q))**(.5/q),c)
    return (d*(w+h)*x,s-MID,a-fac*(a-z+h))


def panel_x(b,d,m,coords,r,closed=True):
    path = []
    for s,x in coords:
        blister(s,0,d)
        t = math.asin(x/workshop["packs"][s][0])
        path.append(blister(s,t,d,.004))
    stroke(b,m,path,r,7,closed)


def font():
    # Separate Airbus and XWB marks. Each strip follows its left and
    # right boundaries in normalised cap height.
    return {
        "A": (1.194,[[(0,0,.292),(1,.51,.705)],[(0,.909,1.194),(1,.492,.688)],
                    [(.151,.216,.719),(.354,.31,.589)]]),
        "I": (.243,[[(0,0,.243),(1,0,.243)]]),
        "R": (.966,[[(0,0,.246),(1,0,.246)],
                    [(.783,.236,.706),(.831,.236,.905),(.924,.236,.842),(.98,.236,.741),(1,.236,.624)],
                    [(.413,.594,.76),(.499,.682,.887),(.59,.715,.929),
                     (.699,.702,.923),(.797,.614,.902),(.859,.603,.867)],
                    [(0,.688,.966),(.551,.314,.72)]]),
        "B": (1,[[(0,0,.248),(1,0,.248)],
                 [(0,.23,.692),(.02,.23,.803),(.061,.23,.883),(.14,.23,.948),(.207,.23,.974)],
                 [(.206,.671,.973),(.243,.735,.988),(.293,.75,.996),(.363,.724,.985),
                  (.443,.631,.939),(.504,.621,.862)],
                 [(.413,.23,.699),(.496,.23,.873),(.602,.23,.713)],
                 [(.478,.656,.818),(.556,.659,.891),(.624,.699,.944),
                  (.721,.708,.96),(.784,.686,.955),(.824,.567,.933)],
                 [(.794,.23,.941),(.866,.23,.906),(.936,.23,.833),(.984,.23,.734),(1,.23,.645)]]),
        "U": (.966,[[(0,.343,.629),(.024,.23,.74),(.068,.151,.815),(.143,.072,.894),(.207,.041,.926)],
                    [(.205,.041,.421),(.243,.029,.317),(.32,.007,.269),(.398,0,.251),(1,0,.251)],
                    [(.205,.539,.926),(.243,.653,.938),(.32,.697,.959),(.398,.715,.966),(1,.715,.966)]]),
        "S": (.904,[[(0,.242,.551),(.036,.116,.698),(.097,.029,.798),(.186,.064,.882),(.233,.082,.898)],
                    [(.176,.596,.879),(.225,.629,.897),(.298,.625,.903),(.351,.51,.896),
                     (.435,.359,.857),(.522,.213,.746),(.593,.061,.552)],
                    [(.436,.21,.509),(.508,.087,.633),(.576,.039,.491),(.67,.021,.298),
                     (.731,.023,.262),(.774,.037,.331),(.823,.053,.518)],
                    [(.761,.032,.882),(.887,.097,.853),(.965,.204,.68),(1,.345,.53)]]),
        "3": (.957,[[(0,.333,.601),(.031,.18,.736),(.089,.064,.864),(.156,.018,.918),(.231,.153,.942)],
                    [(.188,.522,.933),(.228,.655,.951),(.311,.686,.954),(.378,.605,.932),
                     (.436,.452,.885),(.518,.36,.766)],
                    [(.402,.237,.71),(.47,.226,.814),(.583,.229,.743)],
                    [(.49,.482,.79),(.574,.595,.888),(.682,.665,.928),(.75,.631,.924),
                     (.814,.511,.898)],
                    [(.737,.153,.925),(.841,.012,.871),(.915,.104,.795),(.975,.224,.681),(1,.369,.554)]]),
        "5": (.973,[[(0,.314,.569),(.027,.193,.719),(.069,.076,.809),(.123,.01,.894),(.231,.141,.959)],
                    [(.165,.478,.932),(.216,.656,.952),(.312,.702,.972),(.382,.667,.966),
                     (.466,.559,.923),(.551,.454,.847)],
                    [(.403,.269,.664),(.46,.119,.862),(.545,.086,.858),(.614,.084,.763),(.66,.112,.593)],
                    [(.414,.049,.312),(.564,.06,.298),(.989,.141,.368)],
                    [(.776,.147,.942),(1,.145,.942)]]),
        "1": (.523,[[(0,.271,.523),(.997,.253,.523)],[(.687,.05,.297),(.913,0,.293),(1,.286,.518)]]),
        "-": (.609,[[(.368,0,.609),(.614,0,.609)]]),
        "0": (1.053,[]),
    }


def airbus_title(text,width,height):
    # Return surface strips in order, avoiding intersections and punched
    # faces inside the three large circular counters.
    table = font()
    weight = sum(table[c][0] for c in text)+.081*(len(text)-1)
    sx = width/weight
    strips = []
    offset = 0
    for c in text:
        advance,lines = table[c]
        if c=="0":
            rows = []
            n = max(64,int(height*69))
            for t in spacing(0,tau,n):
                rows.append([(offset+sx*.5*advance*(1+r*cos(t)),height*.5*(1+r*sin(t)))
                            for r in spacing(.536,1,max(6,int(height*6)))])
            strips.append(rows)
        for seq in lines:
            grid = []
            for j,(h,l,r) in enumerate(seq):
                if not j:
                    grid.append([(offset+u*sx,h*height) for u in spacing(l,r,16)])
                else:
                    t,a,b = seq[j-1]
                    count = int((h-t)*height/.052)+1
                    for f in spacing(0,1,count)[1:]:
                        grid.append([(offset+u*sx,(t+(h-t)*f)*height)
                                     for u in spacing(a+f*(l-a),b+f*(r-b),16)])
            strips.append(grid)
        offset += sx*(advance+.081)
    return strips


def stamp_limits(pt):
    s,z = pt
    a,b,_,_,_,_,_,u = section("fin",z)
    hinge = a+(b-a)*u
    return (z-7.42,s-a-.052,b-s-.008,hinge-s-.014,s-hinge-.015,
            8.514-z,z-8.514,16.946-z,z-16.946,z-8.571,16.891-z,17.257-z)


def clip_cell(corners,boundaries,limits):
    # Split each small paint cell along the actual assembly cuts. This
    # keeps the colours aligned when the rudder is deflected.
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
                piece.append((k,stamp_limits(k)))
            if g[edge]>=0:
                piece.append((q,g))
        cell = piece
        if len(cell)<3:
            return []
    return [p for p,v in cell]


def ink_cell(b,cache,d,poly,mat,depth):
    indices = []
    for s,z in poly:
        key = (d,s,z,depth)
        if key not in cache:
            p = foil("fin",d,z,chord("fin",z,s),1,depth)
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


def stamp(bank,d,grid,mat,depth):
    bins,caches,boundaries = bank
    for j,row in enumerate(grid):
        for p in row:
            if p not in boundaries:
                boundaries[p] = stamp_limits(p)
        if not j:
            continue
        prev = grid[j-1]
        for k in range(len(row)-1):
            corners = (prev[k],row[k],row[k+1],prev[k+1])
            heights = [p[1] for p in corners]
            lo,hi = min(heights),max(heights)
            parts = []
            if lo<8.514:
                parts.append((0,(0,1,2,5)))
            if lo<16.946 and hi>8.514:
                parts.append((0,(6,7,1,3)))
                parts.append((1,(9,10,2,4)))
            if hi>16.946:
                parts.append((0,(8,1,2,11)))
            for target,cut in parts:
                cell = clip_cell(corners,boundaries,cut)
                if cell:
                    ink_cell(bins[target],caches[target],d,cell,mat,depth)


def fix_colours(root,bank,label):
    axis = [obj for obj in scene.objects if obj.get("part")=="rudder-axis"][0]
    for index,v in enumerate(bank[0]):
        if not v[1]:
            continue
        if index==1:
            attach(axis,"rudder-"+label,v)
        else:
            finish(root,"fin-"+label,v)


def twill(d,bank,u,v,w,h,m,depth):
    # The 45-degree matrix is split against the leading edge and
    # the rudder cut before mapping it over the changing section.
    rows = []
    a,b = .7193398,.6946584
    for t in spacing(v,v+h,1+int(h/.098)):
        row = [(61.732+a*r+b*t,8.334+b*r-a*t) for r in spacing(u,u+w,1+int(w/.098))]
        rows.append(row)
    stamp(bank,d,rows,m,depth)


def tape_position(d,k,t,f,opposing,depth):
    # A diagonal sweep converges as the circular section diminishes.
    # The last rows share a ring with the APU fairing. Both sides
    # rendezvous along the top and bottom of the aircraft.
    u = k+f
    w = 1.523
    h = 3.018-.117*min(9.85,u)
    s = 55.881+w*u+(1-sin(t))*h
    if opposing:
        s = 56.771+w*u+(.081+sin(t))*(2.285-.075*min(9.85,u))
    s = min(71.449,s)
    return skin(d,s,t,depth)


def stripe_piece(b,d,i,a,h,start,end,key,reverse,depth):
    rows = []
    count = 2+int((end-start)*61)
    for t in spacing(start,end,count):
        rows.append([tape_position(d,i,t,u,reverse,depth) for u in spacing(a,a+h,16)])
    # Clip at the metallic ring. Exclude the collapsed triangles where
    # the edge meets the smaller circumference of the final cone.
    for j,row in enumerate(rows):
        base = len(b[0])
        b[0].extend(row)
        if j:
            for n in range(len(row)-1):
                p = base+n
                q = p-len(row)
                for tri in ((p,q,q+1),(q+1,p+1,p)):
                    o,u,v = [Vector(b[0][z]) for z in tri]
                    if (u-o).cross(v-o).length_squared>1e-12:
                        b[1].append(tri[::-1] if d<0 else tri)
                        b[2].append(key)


# Assembly: nose
def nose(root):
    shell = link(root,"fuselage-and-masked-flight-deck")
    paths = glass_paths()
    body_shell(shell,paths)
    canopy(shell,paths)


# Assembly: mask
def mask(root):
    shell = link(root,"eyebrow")
    paths = glass_paths()
    screen = blank()
    # Rounded black mask with a dipped brow and continuous centre bridge.
    outer = [(1.652,89.8,90),(1.68,83.48,90),(1.77,75.26,90),(1.92,66.13,90),
             (2.12,57.9,90),(2.34,51,90),(2.442,48.13,90),
             (2.52,44.68,83.95),(2.63,41.56,76.11),(2.79,37.76,67.52),
             (2.95,34.61,61.26),(3.07,32.86,57.48),(3.25,30.61,53.34),
             (3.5,28.24,48.26),(3.72,26.67,43.67),(3.893,26.45,39.79),
             (4,26.91,37.09),(4.09,28.18,34.23),(4.124,29.62,32.46),
             (4.135,30.98,31.13)]
    for d in (1,-1):
        base = len(screen[0])
        arc = []
        count = 84
        centres = spacing(1.652,4.135,312)
        for j,s in enumerate(centres):
            t,up = profile(outer,s)
            for a in spacing(t,up,count):
                screen[0].append(skin(d,s,radians(a),.0021))
            arc.append(screen[0][-count-1])
            if not j:
                continue
            mid = .5*(s+centres[j-1])
            cuts = []
            for path in paths:
                cut = band_cut(path,mid)
                if len(cut)==2:
                    cuts.append(cut)
            t,up = profile(outer,mid)
            for i in range(count):
                a = radians(t+(up-t)*(i+.5)/count)
                if not any(u<=a<=v for u,v in cuts):
                    p = base+(j-1)*(count+1)+i
                    q = p+count+1
                    screen[1].append((p,q,q+1,p+1) if d>0 else (p,p+1,q+1,q))
                    screen[2].append("Visor")
        for s in reversed(centres):
            t,up = profile(outer,s)
            if up<90:
                arc.append(skin(d,s,radians(up),.0021))
        stroke(screen,"MaskEdge",arc,.0047,8,False)
    finish(shell,"continuous-black-visor",screen)

# Assembly: window_belt
def window_belt(root):
    # 22 / 24 / 23 panes on the flight-test airframe, including the ones
    # embedded in the large 1000 logotype.
    group = link(root,"flight-test-window-belt")
    for d in (1,-1):
        for a,b,n in ((8.377,21.736,22),(24.91,40.156,24),(43.937,57.962,23)):
            for i,s in enumerate(spacing(a,b,n-1)):
                z = 6.137+(s-6.82)*.0045
                state = "Window" if i%13!=8 else "Sheer"
                glass = blank()
                rows = []
                shape = [(.176,.274,-.005),(.175,.273,.003),(.173,.269,.009),
                         (.169,.262,.012),(.164,.257,.014),(.158,.248,.012),
                         (.153,.239,.01),(.15,.233,.008),(.147,.228,.007)]
                for x,h,depth in shape:
                    path = rounded(s,z,x*2,h*2,x*.96,h*.71,10,4)
                    rows.append([cabin(d,t,k,depth) for t,k in path])
                surface(glass,"Edge",rows[:3],flip=d>0)
                surface(glass,"White",rows[2:5],flip=d>0)
                surface(glass,"Gasket",rows[4:9],flip=d>0)
                for f in (.86,.68,.52,.3,.11):
                    path = rounded(s,z,.294*f,.456*f,.141*f,.162*f,10,4)
                    rows.append([cabin(d,t,k,.007+.006*(1-f*f)) for t,k in path])
                surface(glass,state,rows[8:],flip=d>0)
                fan_cap(glass,state,rows[-1],d<0)
                finish(group,"cabin-pane",glass)

# Assembly: doors
def doors(root):
    for d in (1,-1):
        for i,(s,z) in enumerate(((6.82,5.05),(23.3,5.12),(42.38,5.21),(59.53,5.29))):
            b = blank()
            height = 2.11 if i==2 else 2.16
            for inset,m,r in ((.053,"Mullion",.009),(.012,"Score",.013),(0,"Seam",.008)):
                outline = rounded(s,z+height/2,1.26+inset,height+inset,.167,.176,10,11)
                seam_line(b,d,m,outline,r,.012)
            for h,w in ((z+.032,.434),(z+.054,.4),(z+height-.046,.41)):
                seam_line(b,d,"Lining",[(s+u,h) for u in spacing(-w,w,16)],.0085,.017,False,10)
            # Inspection window, flush paddle and placard.
            hole = s+.387
            for sh,material,depth in [(1,"Mullion",.011),(.87,"Steel",.017),(.73,"Cockpit",.023)]:
                p = rounded(hole,z+1.137,.169*sh,.225*sh,.074*sh,.097*sh,9,3)
                bin_panel(b,d,material,p,depth)
            for adj in (0,.018):
                outline = rounded(s-.087,z+1.068,.365+adj,.099+adj,.036,.037,5,6)
                seam_line(b,d,"Seam",outline,.0045,.016)
            for w,m,h in ((.309,"Dark",.02),(.266,"Steel",.023),(.209,"Mullion",.027)):
                bin_panel(b,d,m,rounded(s-.112,z+1.061,w,.057,.023,.021,6,3),h)
            for h in (.56,1.348):
                bin_panel(b,d,"Seam",rounded(s-.622,z+h,.042,.062,.01,.016,4,2),.015)
            p = [(s+.064+.144*cos(t),z+1.101+.119*sin(t)) for t in spacing(.109,1.843,25)]
            seam_line(b,d,"Signal",p,.005,.03,False)
            seam_line(b,d,"Signal",[(s+.024,z+1.239),p[-1],(s+.042,z+1.197)],.006,.03,False)
            label = str(1+i)+("L" if d==1 else "R")
            legend(b,"Seam",("body",d),label,d*s-.072,z+1.83,.129,.071,.153,.062,.017)
            for h in (0,.018,.036):
                seam_line(b,d,"Seam",[(s-.259,z+.847+h),(s-.052,z+.847+h)],.0037,.02,False,6)
            finish(root,"entry-door",b)
    for d,s,z,w,h in [(-1,11.68,3.08,2.91,1.76),(-1,54.28,3.32,2.85,1.75),
                      (-1,56.89,3.32,.95,.76)]:
        b = blank()
        for r,k,m in [(.013,.008,"Seam"),(.006,.025,"Score"),(.004,.042,"Lining")]:
            outline = rounded(s,z+h*.5,w+k,h+k,.117,.097,10,21)
            seam_line(b,d,m,outline,r,.009)
        for m in spacing(s-w*.41,s+w*.41,8 if w>1 else 3):
            for offset in (.087,h-.072):
                seam_line(b,d,"Score",rounded(m,z+offset,.152,.066,.012,.011,5,3),.006,.01)
                oval(b,"Steel",cabin(d,m,z+offset,.013),(.007,.029,.008),10,7)
        panel = rounded(s,z+.485*h,.313,.125,.036,.044,7,3)
        seam_line(b,d,"Seam",panel,.006,.013)
        bin_panel(b,d,"Steel",rounded(s,z+.493*h,.224,.03,.012,.013),.023)
        for i in range(3):
            seam_line(b,d,"Lining",[(s-.107,z+.395*h+i*.024),(s+.066+i*.034,z+.395*h+i*.024)],.0036,.017,False)
        finish(root,"hold-door",b)

# Assembly: wings
def wings(root):
    span = [(3.572,10.379,"inboard-flap"),(10.574,14.351,"outboard-flap"),
            (14.499,19.578,"outboard-flap"),(20.112,24.002,"inboard-aileron"),
            (24.081,28.725,"outboard-aileron")]
    for d in (-1,1):
        wing = link(root,"port-mainplane" if d==1 else "starboard-mainplane")
        coat = ("Fairing","Silver","Belly")
        for x0,x1 in [(2.663,span[0][0])]+[(span[i][1],span[i+1][0]) for i in range(4)]:
            wing_piece(wing,"inner-rib","wing",d,spacing(x0,x1,8),"plain",coat)
        for j,(a,b,part) in enumerate(span):
            wing_piece(wing,"wing","wing",d,spacing(a,b,45),"fixed",coat)
            motion = ("aileron",16,(0,.058,0)) if j in (3,4) else ("flap",-18*d,(0,.259,-.088))
            ctrl = wing_piece(wing,part,"wing",d,spacing(a+.039,b-.039,37),"control",
                              ("Flap","Silver","Flap"),motion)
            g = blank()
            for x in spacing(a+.083,b-.083,6):
                o = section("wing",x)[-1]
                for f in (-1,1):
                    panel_stroke(g,"Score","wing",d,[(x,t) for t in spacing(o+.008,.996,19)],.0043,f)
            if part=="outboard-aileron":
                for x in spacing(a+.147,b-.141,8):
                    p = Vector(foil("wing",d,x,1))
                    stroke(g,"Titanium",[p,p+Vector((0,.047,-.002))],.009)
                    stroke(g,"Gasket",[p,p+Vector((d*.06,.201,-.008))],.0047)
            if j in (0,1,2):
                # Each flap carries its own canoe. The fillet begins behind
                # the hinge so the boat tail follows the translating edge.
                x = [7.86,12.75,17.02][j]
                a0,y = section("wing",x)[:2]
                h = section("wing",x)[-1]
                start = a0+(y-a0)*h+.137
                w = .218 if j==0 else .231
                table = []
                for t,r,k in [(0,.291,-.011),(.022,.527,-.019),(.072,.732,-.03),
                              (.16,.898,-.04),(.275,.986,-.054),(.46,1,-.079),
                              (.685,.934,-.118),(.807,.719,-.087),(.92,.416,-.034),
                              (.991,.088,.012),(1,.02,.012)]:
                    end = (40.612 if j==0 else 41.563 if j==1 else 43.392)
                    s = start+(end-start)*t
                    u = (s-a0)/(y-a0)
                    z = foil("wing",d,x,min(.972,u),-1)[2]+k
                    table.append((s,d*x,z,w*r,w*r*1.167))
                pod(g,"Belly",table,46,68)
                for u in (.294,.621):
                    s = start+(end-start)*u
                    v,z,r,k = profile(table,s)
                    stroke(g,"Score",[(v+r*a,s-MID,z+k*w) for a,w in ring_angles(42)],.0045,7,True)
            attach(ctrl,"control-edges",g)
        wing_piece(wing,"tip-rib","wing",d,spacing(28.725,29.49,19),"plain",coat)

# Assembly: tailplanes
def tailplanes(root):
    fin = link(root,"stabiliser")
    colour = ("Twill","Silver","Twill")
    wing_piece(fin,"fin-root","fin",1,spacing(7.37,8.514,41),"plain",colour)
    wing_piece(fin,"fin","fin",1,spacing(8.514,16.946,86),"fixed",colour)
    wing_piece(fin,"fin-tip","fin",1,spacing(16.946,17.26,37),"plain",colour)
    group = wing_piece(fin,"rudder","fin",1,spacing(8.568,16.894,52),"control",colour,
                       ("rudder",13,(0,.083,0)))
    trim = blank()
    for z in spacing(10.17,16.314,7):
        p = Vector(foil("fin",1,z,1))
        stroke(trim,"Gasket",[p,p+Vector((0,.168,.031))],.0045)
    attach(group,"wick",trim)
    for d in (-1,1):
        h = link(root,"tail-plane")
        coat = ("Porcelain","Silver","Fairing")
        wing_piece(h,"tail-root","tail",d,spacing(.75,2.134,16),"plain",coat)
        wing_piece(h,"tail","tail",d,spacing(2.134,8.51,77),"fixed",coat)
        elev = wing_piece(h,"elevator","tail",d,spacing(2.191,8.458,52),"control",coat,
                          ("elevator",15*d,(0,.078,0)))
        wing_piece(h,"tail-tip","tail",d,spacing(8.51,9.395,59),"plain",coat)
        trim = blank()
        for x in spacing(5.3,8.36,6):
            p = Vector(foil("tail",d,x,1))
            stroke(trim,"Gasket",[p,p+Vector((.071*d,.169,.003))],.005)
        attach(elev,"wick",trim)
        trim = blank()
        for f in (1,-1):
            for u in (.127,.398):
                panel_stroke(trim,"Score","tail",d,[(x,u) for x in spacing(2.1,9.22,83)],.0045,f)
            for x in (2.246,3.712,5.467,7.294,8.33):
                t = section("tail",x)[-1]
                panel_stroke(trim,"Edge","tail",d,[(x,u) for u in spacing(.006,t-.009,42)],.004,f)
        finish(h,"tail-skins",trim)

# Assembly: sharklets
def sharklets(root):
    for d in (-1,1):
        blade = blank()
        c = [.5-.5*cos(pi*i/79) for i in range(80)]
        for f in (1,-1):
            rows = []
            for a in spacing(0,4.109,110):
                rows.append([tip_point(d,a,u,f) for u in c])
            surface(blade,"Porcelain" if f==1 else "Titles",rows,False,d*f<0)
            fan_cap(blade,"Edge",rows[-1],d*f<0)
        for u0,key in ((0,"Silver"),(1,"Edge")):
            rows = []
            for a in spacing(0,4.109,110):
                if u0==0:
                    rows.append([tip_point(d,a,u,-1,.002) for u in c[10:0:-1]]+
                                [tip_point(d,a,u,1,.002) for u in c[:11]])
                else:
                    rows.append([tip_point(d,a,u0,f) for f in (1,-1)])
            surface(blade,key,rows,False,d<0)
        finish(root,"blended-winglet",blade)

# Assembly: propulsion
def propulsion(root):
    for d in (1,-1):
        x = 10.5*d
        engine = link(root,"trent-xwb-97",None,(x,25.908-MID,2.7))
        if d>0:
            shell = finish(engine,"nacelle",nacelle()).data
            core = finish(engine,"core-exhaust",exhaust()).data
        else:
            link(engine,"nacelle",shell)
            link(engine,"core-exhaust",core)
        finish(engine,"fan-cowl",trent_panels(d))
        centre = fan_set(engine,(0,1.734,0),22,1.4986,1.18,136+6*d,shroud=.021)
        if d>0:
            for obj in centre.children:
                if obj.get("part")=="spinner":
                    for i,m in enumerate(obj.data.materials):
                        if m==pigment("Porcelain"):
                            obj.data.materials[i] = pigment("OldGold")
        mount = blank()
        # Lift only the lower pylon contour over the hot section. Keep
        # the upper attachment heights and follow the same panel curves.
        rows = [(27.187,x,4.563,.02,.018),(27.481,x,4.598,.128,.091),
                (27.8,x,4.621,.346,.157),(28.362,x,4.664,.409,.216),
                (29.686,x,4.67,.426,.287),(31.154,x,4.611,.421,.438),
                (31.952,x,4.453,.396,.683),(32.315,x,4.375,.358,.713),
                (32.906,x,4.276,.316,.687),(33.846,x,4.126,.281,.697),
                (34.867,x,4.117,.234,.619),(35.902,x,4.295,.189,.493),
                (36.943,x,4.428,.151,.317),(37.621,x,4.529,.112,.196),
                (37.973,x,4.66,.019,.067)]
        pod(mount,"Pylon",rows,72,122)
        for sign in (1,-1):
            line = []
            for y in spacing(28.186,37.634,86):
                a,z,w,h = profile(rows,y)
                line.append((x+sign*(w*.938+.003),y-MID,z-.349*h))
            stroke(mount,"Seam",line,.005,8)
            for y in (29.164,31.087,32.64,34.837,36.318):
                a,z,w,h = profile(rows,y)
                stroke(mount,"Score",[(x+sign*(w+.002)*cos(t),y-MID,z+(h+.002)*sin(t))
                       for t in spacing(-.326,1.407,33)],.005,7)
        # The steel shoe lands on the nozzle casing, outside the bore.
        heat = [(31.706,x,3.902,.139,.094),(31.817,x,3.902,.337,.248),
                (32.724,x,3.839,.281,.316),(33.648,x,3.613,.243,.321),
                (34.439,x,3.543,.179,.251),(35.211,x,3.657,.139,.174),
                (36.061,x,3.866,.095,.148),(36.7,x,4.079,.043,.048)]
        pod(mount,"Steel",heat,54,74)
        finish(root,"engine-pylon",mount)

# Assembly: main_undercarriage
def main_undercarriage(root):
    # The -1000 has three pairs per bogie. The wider centre axle is
    # visible from below, notably against the numbers on the belly.
    for d in (1,-1):
        x,y,h = d*5.367,37.114-MID,.565
        g = link(root,"three-axle-truck")
        b = blank()
        ram(b,"Hub",(x,y-1.496,h),(x,y+1.49,h),.195,.192,42)
        ram(b,"Steel",(x,y-1.548,h+.079),(x,y+1.548,h+.079),.12,.115,28)
        for shift in (-1.4,0,1.4):
            yy = y+shift
            w = .737 if shift==0 else .6985
            ram(b,"Titanium",(x-w,yy,h),(x+w,yy,h),.157,.158,36)
            for side in (1,-1):
                wheel(g,(x+side*w,yy,h),side,True,(.508,.635,.2794,h,12,4))
                ram(b,"Hub",(x+.12*side,yy,h),(x+.446*side,yy,h),.153,.215,30)
                for j in range(5):
                    u = x+side*(w-.483+.036*j)
                    ram(b,"Brake",(u,yy,h),(u+side*.025,yy,h),.212,.216,40)
                for m in (1,-1):
                    path = [(x+side*.175,y+m*.139,h+.292),
                            (x+side*.225,yy+m*.177,h+.229),
                            (x+side*.328,yy+m*.198,h+.161),
                            (x+side*(w-.304),yy+m*.194,h+.109)]
                    stroke(b,"Grease",path,.014,12)
                    oval(b,"Steel",path[-1],(.026,.031,.033),14,6)
                ram(b,"Titanium",(x+side*.124,yy-.154,h+.146),
                    (x+side*.207,yy+.122,h+.166),.037,.041,16)
        for side in (-1,1):
            wheel_arm = Vector((x+d*.062,y+side*1.395,h+.139))
            a = Vector((x+d*.09,y+side*.572,1.327))
            p = Vector((x,y+side*.154,1.419))
            ram(b,"Steel",wheel_arm,a,.044,.052,16)
            ram(b,"Hub",a,p,.064,.072,18)
            ram(b,"Titanium",a-Vector((.19,0,0)),a+Vector((.19,0,0)),.063,.063)
        oleo(b,x,y,[(.612,.212,"Hub"),(.891,.183,"Chrome"),(1.411,.167,"Hub"),
             (1.469,.177,"Hub"),(1.617,.205,"Hub"),(2.123,.192,"Hub"),
             (2.464,.199,"Hub"),(3.12,.167,"Hub"),(3.773,.185,"Hub"),
             (4.823,.209,"Hub")],1)
        scissor(b,Vector((x,y-.124,.864)),Vector((x,y-.684,1.326)),
                Vector((x,y-.15,1.737)),.126)
        for p in (.071,.168):
            a = Vector((x+d*p,y-.12,1.615))
            q = Vector((x+d*p,y-.941,.849))
            m = a.lerp(q,.441)
            ram(b,"Chrome",q,m,.032,.031,16)
            ram(b,"Hub",a,m,.056,.053,18)
        for side in (1,-1):
            o = Vector((x-side*.121,y+side*.182,1.803))
            a = Vector((x-d*.756,y+.728*side,2.393))
            k = Vector((x-d*1.94,y+1.21*side,3.49))
            ram(b,"Hub",o,a,.088,.101,26)
            ram(b,"Hub",a,k,.129,.118,24)
            for pt in (o,a,k):
                ram(b,"Titanium",pt+Vector((0,-.142,0)),pt+Vector((0,.142,0)),.089,.089,17)
            ram(b,"Chrome",(x-d*.248,y+side*.178,3.297),a,.038,.033,16)
            for j in range(3):
                t = d*(.151-.027*j)
                v = side*(.175+.028*j)
                path = [(x+t,y+v,3.74),(x+t,y+v,2.242),(x+t,y+v*1.46,1.921),
                        (x+t,y+v*1.714,1.407),(x+t,y+v*1.529,1.251),(x+t,y+v,1.069),
                        (x+.221*d,y+v,.812)]
                stroke(b,"Grease" if j!=1 else "Rivet",path,.011,9)
        # Lower door follows the oleo. The inboard bay doors are closed.
        door = [(36.293,2.819),(36.304,3.738),(37.711,4.063),
                (38.424,3.834),(38.437,2.415),(37.93,2.189),
                (37.686,1.954),(36.568,1.812),(36.396,1.836)]
        side_panel(b,"Belly",x+d*.394,door,.059)
        stroke(b,"Score",[(x+d*.421,u-MID,z) for u,z in door],.009,10,True)
        for h in (2.089,2.703,3.507):
            ram(b,"Hub",(x,y,h),(x+d*.39,y,h),.053,.056,22)
        for t in (36.481,36.84,37.2,37.56,37.92):
            stroke(b,"Steel",[(x+d*.359,t-MID,z) for z in (2.263,3.424)],.017,10)
        panel = [(36.197,3.349),(36.24,4.844),(37.204,4.932),(37.406,3.727)]
        side_panel(b,"Fairing",x+d*.449,panel,.049)
        finish(g,"main-truck",b)

# Assembly: steering
def steering(root):
    g = link(root,"nose-leg")
    y,h = 4.63-MID,.458
    b = blank()
    oleo(b,0,y,[(.394,.121,"Hub"),(.586,.124,"Chrome"),(1.122,.121,"Hub"),
                (1.263,.162,"Hub"),(1.443,.145,"Hub"),(1.747,.124,"Hub"),
                (1.928,.136,"Hub"),(2.516,.14,"Hub")],1)
    ram(b,"Steel",(-.374,y,h),(.374,y,h),.088,.088,32)
    for d in (1,-1):
        wheel(g,(d*.374,y,h),d,False,(.395,.525,.2032,h,8,4),axle=.088)
        ram(b,"Hub",(0,y,1.245),(d*.396,y,1.245),.079,.067,19)
        ram(b,"Chrome",(d*.392,y,1.245),(d*.193,y+.43,1.362),.032,.037,16)
        ram(b,"Hub",(d*.193,y+.43,1.362),(d*.114,y+.113,1.482),.044,.042,16)
        ram(b,"Hub",(d*.077,y+.416,1.389),(d*.239,y+.416,1.389),.066,.069,18)
        ram(b,"Steel",(d*.134,y,1.511),(d*.173,y+.443,2.101),.054,.061,20)
        ram(b,"Hub",(d*.173,y+.443,2.101),(d*.392,y+1.017,2.695),.08,.082)
        # MSN 065 painted on both sides, red service decal below it.
        cover = [(3.441,1.889),(3.476,2.451),(3.535,2.535),
                 (4.757,2.455),(4.796,2.414),(4.764,1.704),(3.507,1.794)]
        side_panel(b,"Fairing",d*.628,cover,.042)
        stroke(b,"Lining",[(d*.65,k-MID,z) for k,z in cover],.0065,8,True)
        for s in (3.768,4.52):
            ram(b,"Titanium",(d*.126,y,1.762),(d*.608,s-MID,1.91),.032,.036)
            ram(b,"Steel",(d*.554,s-MID,1.921),(d*.607,s-MID,1.921),.046,.047,16)
        side_panel(b,"Signal",d*.65,[(4.144,1.759),(4.147,1.977),(4.777,1.928),(4.761,1.719)],.005)
        legend(b,"White",("plate",d,.659),"A350",4.464*d-.115,1.813,.23,.053,.121,0)
        legend(b,"Titles",("plate",d,.651),"065",4.193*d-.312,2.014,.624,.272,.182,.02)
        for x,z in ((.279,2.135),(.095,1.567)):
            oval(b,"Steel",(d*x,y-.16,z),(.098,.132,.103),24,12)
            oval(b,"Lamp",(d*x,y-.252,z),(.072,.053,.079),24,12)
        ram(b,"Titanium",(0,y,2.14),(d*.287,y-.15,2.146),.044,.047,18)
        for j in range(2):
            a = d*(.091+.024*j)
            line = [(a,y-.123,2.452),(a,y-.216,1.797),(a,y-.153,1.415),
                    (a,y-.216,1.198),(a,y-.201,.927),(a,y-.168,.78),(d*.055,y-.114,h)]
            stroke(b,"Grease" if j==0 else "Steel",line,.009,9)
        for s in (4.827,7.734):
            path = [skin(d,s,-math.acos(q/fus(s)[0]),.005) for q in spacing(0,.635,27)]
            stroke(b,"Seam",path,.007)
        for k in (0,.637):
            stroke(b,"Seam",[skin(d,s,-math.acos(k/fus(s)[0]),.005) for s in spacing(4.827,7.734,38)],.007)
    scissor(b,Vector((0,y+.11,.602)),Vector((0,y+.417,.993)),Vector((0,y+.113,1.304)),.076)
    finish(g,"steering",b)

# Assembly: wing_box
def wing_box(root):
    group = link(root,"centre-section")
    b = blank()
    grid = spacing(23.317,27.84,47)[:-1]+spacing(27.84,41.294,115)[:-1]+spacing(41.294,46.813,56)
    rows = [[blister(s,t,1) for t in spacing(-pi,pi,185)[:-1]] for s in grid]
    surface(b,"Belly",rows,caps=True)
    finish(group,"keel-blister",b)
    for d in (-1,1):
        b = blank()
        shape = [(23.203,2.219,4.085,.051,.106),
                 (23.812,2.442,4.107,.185,.265),(24.383,2.586,4.195,.248,.427),
                 (24.957,2.739,4.237,.386,.638),(25.544,2.841,4.299,.439,.819),
                 (26.217,2.861,4.279,.528,.941),(28.078,2.845,4.197,.689,1.282),
                 (29.745,2.828,4.139,.761,1.384),(31.912,2.843,4.071,.817,1.415),
                 (33.82,2.87,3.937,.778,1.333),(36.21,2.918,3.808,.714,1.054),
                 (38.32,2.958,3.706,.632,.857),(39.82,2.908,3.61,.509,.594),
                 (40.83,2.856,3.557,.45,.451),(42.69,2.722,3.506,.408,.453),
                 (44.83,2.54,3.522,.281,.33),(46.225,2.1,3.695,.089,.094)]
        rows = []
        for s in spacing(23.203,46.225,217):
            x,z,r,h = profile(shape,s)
            rows.append([(d*(x+r*c),s-MID,z+h*v) for c,v in ring_angles(96)])
        surface(b,"Fairing",rows,flip=d<0,caps=True)
        # The root-mounted lights sit in a recessed oval bezel.
        x = 4.089
        # Pair the landing lamps on a curved housing aligned with the
        # swept leading edge. The lamps are just outboard of the fillet.
        centre = Vector((d*x,27.148-MID,4.478))
        for k,r,m in [(0,.26,"Silver"),(-.021,.216,"Gasket")]:
            rings = []
            for a in spacing(-.461,.461,37):
                t = max(.024,1-(a/.462)**2)**.484
                rings.append([(d*(x+a),centre.y+k+.751*a+r*t*v,
                               centre.z+.113*a+.691*r*t*c) for c,v in ring_angles(44)])
            surface(b,m,rings,flip=d<0,caps=True)
        for j in (-1,1):
            p = centre+Vector((d*j*.109,-.206+j*.079,j*.012))
            oval(b,"Chrome",p,(.105,.101,.097),32,14)
            oval(b,"Lamp",p+Vector((d*.011,-.045,0)),(.09,.083,.074),30,12)
        for s in (25.97,27.976,30.067,31.939,33.495,34.421,39.72,41.71,43.853):
            panel_x(b,d,"Score",[(s,x) for x in spacing(0,2.277,41)],.006,False)
        for i in range(4):
            s = 27.339+i*1.772
            for u in (.794,1.573):
                path = rounded(s,u,1.417,.596,.064,.084,8,12)
                panel_x(b,d,"Seam",path,.0065)
                for a in (s-.44,s+.44):
                    for c in (u-.161,u+.161):
                        panel_x(b,d,"Steel",[(a-.041,c),(a+.041,c)],.0045,False)
        door = rounded(37.109,1.578,4.578,2.487,.164,.417,12,39)
        panel_x(b,d,"Dark",door,.0134)
        panel_x(b,d,"Seam",rounded(37.109,1.581,4.627,2.533,.189,.438,12,39),.007)
        for s in spacing(35.041,39.232,7):
            panel_x(b,d,"Seam",[(s,x) for x in spacing(.292,2.567,35)],.004,False)
        for s in (26.681,32.768,40.393):
            for i in range(21):
                y = s+i*.041
                panel_x(b,d,"Dark",[(y,k) for k in spacing(1.831,2.15,12)],.012,False)
                panel_x(b,d,"Seam",[(y+.013,k) for k in spacing(1.831,2.15,12)],.009,False)
        finish(group,"pack-doors",b)

# Assembly: slats
def slats(root):
    for d in (-1,1):
        b = blank()
        marks = [4.77,7.338,9.631,11.174,14.511,17.459,20.088,22.716,25.68,28.884]
        for f in (-1,1):
            for x in marks:
                u = section("wing",x)[-1]
                panel_stroke(b,"Seam","wing",d,[(x,t*t) for t in spacing(.008,.392,34)],.007,f)
                panel_stroke(b,"Score","wing",d,[(x,t) for t in spacing(.154,u-.008,32)],.005,f)
            for t in (.144,.157,.434,.536):
                panel_stroke(b,"Edge" if t in (.434,.144) else "Seam","wing",d,
                             [(x,t) for x in spacing(3.913,28.883,131)],.005,f)
        # On the ground the slats are retracted. The short track covers
        # and captive hinge bolts sit just behind the metal leading edge.
        for inner,outer in zip(marks,marks[1:]):
            if inner==9.631:
                continue
            def cover(xi,y,off):
                a,end = section("wing",xi)[:2]
                return foil("wing",d,xi,y/(end-a),-1,-off)
            for x in (inner+.51,outer-.51):
                path = [cover(x+dx,y,.008) for dx,y in rounded(0,.379,.089,.254,.041,.053,6,5)]
                stroke(b,"Seam",path,.006,7,True)
                for yi in (.31,.462):
                    p = cover(x,yi,.008)
                    oval(b,"Titanium",p,(.031,.037,.013),16,8)
                    oval(b,"Gasket",cover(x,yi,.019),(.022,.023,.007),14,7)
            x = (inner+outer)*.5
            p = cover(x,.387,.013)
            oval(b,"Steel",p,(.068,.076,.02),18,9)
            oval(b,"Dark",cover(x,.387,.022),(.054,.06,.017),18,9)
        # Spoiler hinge caps, service panels and actuator access on the upper skins.
        for a,k in [(3.85,10.341),(10.621,14.22),(14.618,19.543)]:
            def top(x,t):
                h = section("wing",x)[-1]
                r = section("wing",x)
                return h-t/(r[1]-r[0])
            for offset in (.325,.857):
                panel_stroke(b,"Score","wing",d,[(x,top(x,offset)) for x in spacing(a,k,37)])
            for x in spacing(a,k,5):
                panel_stroke(b,"Score","wing",d,[(x,top(x,t)) for t in spacing(.026,.861,17)])
                u = top(x,.836)
                p = Vector(foil("wing",d,x,u,1,.006))
                oval(b,"Titanium",p,(.037,.051,.009),12,6)
        for x in spacing(4.312,26.983,24):
            if 16.9<x<23.5:
                continue
            q = .104/(section("wing",x)[1]-section("wing",x)[0])
            coords = rounded(x,.336,.192,q*1.61,.071,q*.725,4,3)
            panel_stroke(b,"Score","wing",d,coords,.005,-1,True)
            p = Vector(foil("wing",d,x,.336,-1,-.007))
            oval(b,"Edge",p,(.027,.036,.006),13,6)
        for x in (9.37,11.732):
            p = foil("wing",d,x,.296,1,.004)
            oval(b,"Titanium",p,(.021,.063,.017),14,7)
            oval(b,"Saffron",p,(.014,.037,.023),17,9)
        for x in (28.971,29.251):
            p = Vector(foil("wing",d,x,.019))
            oval(b,"Titanium",p,(.159,.112,.074),28,12)
            oval(b,"NavRed" if d>0 else "NavGreen",p+Vector((d*.022,-.037,.003)),(.127,.108,.068),28,12)
            oval(b,"Lamp",p+Vector((d*.008,.057,.043)),(.077,.09,.051))
        for x,end in [(7.86,37.626),(12.75,38.713),(17.02,40.926)]:
            a,c = section("wing",x)[:2]
            h = a+(c-a)*section("wing",x)[-1]
            # Fixed rail fairing upstream of the mobile canoe.
            table = []
            for t,w in [(0,.023),(.04,.501),(.16,.827),(.37,.967),(.62,1),(.77,.907),(.94,.578),(1,.374)]:
                s = end-1.211+(h-end+1.167)*t
                z = foil("wing",d,x,(s-a)/(c-a),-1)[2]
                table.append((s,d*x,z-.047*w,.218*w,.217*w))
            pod(b,"Belly",table,42,47)
        finish(root,"slat-joints",b)

# Assembly: flight_deck
def flight_deck(root):
    group = link(root,"flight-deck")
    for key in ("Cockpit","Heat"):
        mat = materials[key]
        shader = mat.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Alpha"].default_value = .527 if key=="Cockpit" else .619
        mat.surface_render_method = "BLENDED"
        mat.use_backface_culling = False
    b = blank()
    # Swept instrument shield. This aircraft has side sticks and two
    # thrust levers. Only the parts in view through the panes are built.
    rows = []
    for s,w,z in [(1.559,.196,5.552),(1.841,.678,5.716),(2.106,.951,5.785),
                  (2.376,1.204,5.797),(2.717,1.396,5.781),(2.895,1.369,5.722),
                  (2.893,1.297,5.298),(2.778,1.235,5.147)]:
        rows.append([(w*u,s-MID,z-.177*u*u) for u in spacing(-1,1,59)])
    surface(b,"Cabin",rows,False,True)
    stroke(b,"Silk",rows[4],.029,14)
    stroke(b,"Dark",rows[5],.041,15)
    oval(b,"Gasket",(0,3.359-MID,5.121),(.323,1.042,.298),48,26)
    oval(b,"Cabin",(0,3.827-MID,6.632),(.342,.918,.155),46,21)
    for d in (1,-1):
        i = .064*d
        ram(b,"Steel",(i,3.14-MID,5.411),(i,3.12-MID,5.608),.02,.014)
        ram(b,"Gasket",(i-.055,3.12-MID,5.608),(i+.055,3.12-MID,5.608),.033,.033,24)
        t = d*.746
        oval(b,"Cabin",(d*1.197,3.482-MID,5.173),(.224,.425,.297),36,18)
        arm = Vector((d*1.179,3.348-MID,5.461))
        q = arm+Vector((.023*d,-.034,.163))
        ram(b,"Gasket",arm,q,.029,.04,22)
        oval(b,"Ink",q,(.049,.043,.05),20,12)
        oval(b,"Signal",q+Vector((-.014*d,-.02,.043)),(.013,.014,.012),16,9)
        for f in (1,-1):
            p = (t+f*.175,2.791-MID,5.732)
            oval(b,"Dark",p,(.091,.116,.052),22,11)
            x = t+.128*f
            ram(b,"Steel",(x,3.82-MID,5.851),(x,3.856-MID,6.158),.018,.014)
            arc = [(t+f*q,s-MID,z) for q,s,z in ((.132,3.798,6.082),(.161,3.706,5.949),
                   (.194,3.609,5.739),(.167,3.589,5.576),(.07,3.552,5.339))]
            stroke(b,"Silk",arc,.032,14)
            oval(b,"Cabin",(t+.273*f,3.516-MID,5.511),(.059,.25,.052))
        oval(b,"Seat",(t,3.43-MID,5.141),(.332,.414,.168),42,24)
        oval(b,"Seat",(t,3.775-MID,5.588),(.333,.146,.531),44,27)
        oval(b,"Silk",(t,3.826-MID,6.154),(.253,.144,.186),42,21)
        for path in glass_paths():
            rows = [[skin(d,s,radians(a),depth) for s,a in path] for depth in (-.042,-.012,.009)]
            surface(b,"Gasket",rows,True,d<0)
            stroke(b,"Cabin",rows[0],.017,10,True)
    # Dark pressure shell liner halts the view beyond the flight deck.
    oval(b,"Cabin",(0,4.454-MID,5.044),(2.189,.144,2.473),56,37)
    oval(b,"Dark",(0,3.468-MID,4.747),(1.688,1.264,.052),57,19)
    for i,(x,y,z) in enumerate(b[0]):
        s = y+MID
        r,base,roof,drop = fus(s)
        z = max(base+.019,min(roof-.019,z))
        a = cabin(1,s,z)[0]-.011
        f = abs(x)/max(.001,a)
        x = x if f<=.84 else math.copysign(a*(.84+.16*(1-1/(1+(f-.84)/.16))),x)
        b[0][i] = (x,y,z)
    finish(group,"coaming-and-seats",b)

# Assembly: wipers
def wipers(root):
    b = blank()
    # The two blades park along the centre post, with dog-legged arms
    # returning to separate spindles below the lower seal.
    for d in (1,-1):
        blade = []
        for z in spacing(5.781,6.368,37):
            s,t = section_point(.033,z)
            blade.append(Vector(skin(d,s,radians(t),.035)))
        stroke(b,"Gasket",blade,.013,11)
        stroke(b,"Steel",[p+Vector((0,-.006,.009)) for p in blade],.008,9)
        arc = []
        for x,z in ((.047,5.704),(.075,5.744),(.059,5.79),(.048,5.85),(.05,5.942),(.033,6.043)):
            s,t = section_point(x,z)
            arc.append(Vector(skin(d,s,radians(t),.053 if z>5.78 else .03)))
        stroke(b,"Dark",arc,.013,12)
        stroke(b,"Steel",[p+Vector((.011*d,-.009,.003)) for p in arc[2:]],.006,9)
        for i in (0,4,5):
            r = .029 if not i else .016
            oval(b,"Ink",arc[i],(r,r,r),16,9)
        # Radome diverter strips terminate before the composite join.
        for angle in (-1.2,-.447,.334,1.158):
            path = [skin(d,s,angle,.002) for s in spacing(.097,nose_join(angle)-.068,32)]
            stroke(b,"Lining" if angle>.3 else "Score",path,.0045,8)
        for i,(s,z) in enumerate(((2.124,4.73),(2.068,4.434),(2.004,3.92),(1.945,3.624))):
            p = Vector(cabin(d,s,z,.007))
            axis = Vector((d,-.326,.385*(z-3.97))).normalized()
            ram(b,"Rivet",p-axis*.026,p+axis*.012,.068,.064,28)
            ram(b,"Gasket",p+axis*.009,p+axis*.019,.043,.043,24)
            if i in (0,3):
                ram(b,"Steel",p+axis*.019,p+axis*.051,.041,.034,24)
                ram(b,"Dark",p+axis*.05,p+axis*.055,.025,.025,20)
            else:
                q = p+axis*.128-Vector((0,.057,.008))
                ram(b,"Steel",p,q,.029,.019,18)
                ram(b,"Silver",q,q+Vector((0,-.132,0)),.018,.012,16)
                oval(b,"Dark",q+Vector((0,-.132,0)),(.008,.006,.008),12,6)
            for a in spacing(0,tau,7)[:-1]:
                oval(b,"Dark",p+axis*.014+Vector((0,.054*cos(a),.054*sin(a))),(.004,.004,.004),8,4)
        poly = rounded(2.968,5.179,.411,.352,.081,.079,7,9)
        for i in range(1,len(poly),2):
            seam_line(b,d,"Signal",poly[i-1:i+1],.004,.008,False)
        bin_panel(b,d,"Rivet",rounded(2.968,5.179,.185,.18,.09,.088,10,4),.004)
        legend(b,"Titles",("body",d),"AIRBUS",3.815*d-.354,4.85,.723,.136,.227,.006,.009)
        s = 3.815-.485*d
        icon = [(s+.083*cos(t),4.92+.083*sin(t)) for t in spacing(0,tau,38)[:-1]]
        seam_line(b,d,"Titles",icon,.014,.009)
        for i in range(3):
            p = [(s+.078*d*cos(t),4.92+.077*sin(t)+i*.024) for t in spacing(3.175,6.033,22)]
            seam_line(b,d,"Titles",p,.008,.009,False)
    # Three small instruments along the curved brow below the windshield.
    for k in (-1,0,1):
        a = pi/2-.271*k
        p = Vector(skin(1,1.266+.026*abs(k),a,.009))
        axis = Vector((.27*k,-.649,.739)).normalized()
        ram(b,"Edge",p-axis*.024,p+axis*.008,.067,.063,24)
        ram(b,"Titanium",p+axis*.008,p+axis*.026,.037,.025,22)
        q = p+axis*.085
        ram(b,"Steel",p+axis*.022,q,.017,.011,16)
        ram(b,"Gasket",q,q+axis*.026,.012,.008,14)
    finish(root,"wiper-arms",b)

# Assembly: apu
def apu(root):
    b = blank()
    # Titanium tail ring and nested outlet under the rudder.
    # The rolled forward edge meets the oval tail skin all the way
    # around, including the lower and upper meridians.
    rear_duct(b,[(70.628,.654),(70.636,.709),(70.653,.732),
                 (71.223,.623),(71.805,.498),(72.256,.377),
                 (72.275,.367),(72.281,.347),(72.259,.335),(72.222,.331),
                 (72.06,.329),(71.953,.312),(71.927,.265),(71.735,.244),
                 (71.516,.242),(71.511,.003)],
              ["Titanium","Titanium","Titanium","Titanium","Hot","Steel","Titanium","Edge",
               "Steel","Hot","Trail","Steel","Mouth","Trail","Mouth"],136)
    for i,(x,s,z) in enumerate(b[0]):
        b[0][i] = (x,s-MID,z+7.074+.038*(72.25-s))
    for a in spacing(0,tau,34)[:-1]:
        x,z = .465*cos(a),.465*sin(a)
        oval(b,"Rivet",(x,71.943-MID,z+7.086),(.011,.013,.009),12,6)
    finish(root,"apu-outlet",b)
    for d in (-1,1):
        b = blank()
        p = Vector(cabin(d,70.43,6.976,.006))
        oval(b,"Titanium",p,(.047,.132,.068),22,12)
        oval(b,"Lamp",p+Vector((d*.028,.025,.012)),(.045,.099,.045),21,12)
        p = [(0,1.485,6.623),(.371,1.522,6.649),(1.007,1.58,6.673),
             (2.716,1.581,6.686),(4.059,1.377,6.633),(5.218,1.032,6.539)]
        table = [(64.329+t,d*x,z,r,h) for (t,x,z),(r,h) in zip(p,
                 ((.067,.086),(.273,.349),(.283,.389),(.265,.329),(.217,.237),(.072,.086)))]
        pod(b,"Fairing",table,48,66)
        finish(root,"stabilizer-cuff",b)
    rail = blank()
    ram(rail,"Silver",(0,71.431-MID,17.205),(0,73.771-MID,17.214),.032,.024)
    ram(rail,"Titanium",(0,71.347-MID,17.166),(0,72.237-MID,17.201),.045,.042)
    finish(root,"fin-probe",rail)

# Assembly: beacons
def beacons(root):
    b = blank()
    for s,f in [(10.416,1),(19.529,1),(39.891,1),(48.487,1),
                (11.643,-1),(17.389,-1),(47.866,-1),(51.354,-1)]:
        z = fus(s)[2 if f==1 else 1]
        k = .853 if f<0 else 1
        oval(b,"Steel",(0,s-MID,z),(.082,.232,.028))
        rows = []
        for t in spacing(0,1,18):
            y = s-MID+.233*t
            h = z+f*(.403*t-.006)*k
            w = .025-.017*t
            c = .186-.125*t
            rows.append([(x*w,y+a*c,h) for x,a in ring_angles(25)])
        surface(b,"Porcelain" if f==1 else "Fairing",rows,flip=f>0,caps=True)
    for s,h,f in ((27.816,fus(27.816)[2],1),(32.851,1.968,-1)):
        oval(b,"Silver",(0,s-MID,h),(.134,.167,.045))
        oval(b,"NavRed",(0,s-MID,h+f*.033),(.103,.122,.061))
    for s in (7.859,12.638,20.068,42.159):
        oval(b,"Lining",(0,s-MID,fus(s)[2]),(.103,.186,.032))
    for s,w,l,h in [(9.59,.338,.516,.084),(44.496,.509,.834,.134),
                    (52.46,.724,1.117,.287)]:
        z = fus(s)[2]
        oval(b,"Fairing",(0,s-MID,z-.008),(w,l,h),68,27)
    finish(root,"aerials",b)

# Assembly: titles
def titles(root):
    side = blank()
    for d in (1,-1):
        # The type designation sits to the right of AIRBUS on the port
        # side, to the left on starboard. Both read upright.
        for label,w,h,station,base,mat in (
            ("AIRBUS",6.61,1.147,8.39,4.637,"Twill"),("A350-1000",6.964,.793,15.109,4.981,"Titles"),
            ("1000",12.991,3.24,44.131,4.533,"Titles")):
            start = station if d==1 else station+w
            for grid in airbus_title(label,w,h):
                rows = [[cabin(d,start+u*d,base+z+(start+u*d-8)*.00445,.0041) for u,z in row] for row in grid]
                surface(side,mat,rows,False,d>0)
        legend(side,"Titles",("body",d),"F-WLXV",57.966*d-.736,5.36,1.472,.247,.169,.096)
        for j in range(3):
            seam_line(side,d,"Seam",[(57.446,5.294-j*.027),(58.184,5.294-j*.027)],.004,.006,False)
    finish(root,"airbus-and-flight-test-titles",side)
    belly = blank()
    # Paint directly on the lower fairing in its own tangent plane.
    for grid in airbus_title("A350-1000",18.276,1.948):
        rows = []
        for row in grid:
            stripe = []
            for u,v in row:
                s = 26.345+u
                blister(s,0,1)
                x = v-.974
                stripe.append(blister(s,math.asin(x/workshop["packs"][s][0]),1,.0031))
            rows.append(stripe)
        surface(belly,"Titles",rows,False,True)
    finish(root,"belly-titles",belly)

# Assembly: checked_fin
def checked_fin(root):
    bank = ([blank(),blank()],[{},{}],{})
    # Half a repeat of the weave is displaced at each crossover.
    for d in (-1,1):
        for i in range(-4,16):
            for j in range(-3,9):
                a = 1.06*i
                b = 1.06*j
                z = 8.334+.695*a-.719*b
                s = 61.732+.719*a+.695*b
                if z<5.21 or z>19.71 or s<56.9 or s>73.6:
                    continue
                if (i+j)%4==0:
                    twill(d,bank,a+.041,b+.024,.857,2.013,"Titles",.0049)
                    twill(d,bank,a+.041,b+2.039,.857,.107,"Fibre",.0049)
                if (i+j)%4==2:
                    twill(d,bank,a-.02,b+.045,1.966,.857,"Tow",.0057)
                twill(d,bank,a+.907,b+.89,.135,.144,"Tape",.0051)
    fix_colours(root,bank,"twill")


# Assembly: checked_titles
def checked_titles(root):
    bank = ([blank(),blank()],[{},{}],{})
    mark = airbus_title("A350",9.098,1.934)
    for d in (1,-1):
        for grid in mark:
            rows = []
            for row in grid:
                q = []
                for u,t in row:
                    x = d*(u-4.549)
                    y = t-.968
                    q.append((68.395+.707107*(x-y),12.893+.707107*(x+y)))
                rows.append(q)
            stamp(bank,d,rows,"White",.0112)
    fix_colours(root,bank,"titles")

# Assembly: composite_pattern
def composite_pattern(root):
    for d in (1,-1):
        b = blank()
        for j in range(11):
            # A short diagonal leads into two interwoven bands. Each
            # bottom edge is mapped to the exact keel curvature.
            start = [-.119,-.491,-.873,-pi/2][min(j,3)]
            stripe_piece(b,d,j,0,.752,start,pi*.5,"Titles",False,.0043)
            if j>=3:
                stripe_piece(b,d,j,.753,.247,start,pi*.5,"Fibre",False,.0047)
            for a,t in [(0,.601),(.753,-.426)]:
                if start<t:
                    stripe_piece(b,d,j,a,.239,t,t+.12,"Tape",False,.0053)
        for j in range(10):
            t = .922 if j<2 else 1.023
            stripe_piece(b,d,j,.112,.709,.074,t,"Tow",True,.0065)
            if j>=3:
                stripe_piece(b,d,j,.148,.688,-pi*.5,-.29,"Twill",False,.0055)
        # Last door has a wide white surround over the carbon artwork.
        for w,mat,t in ((.075,"White",.013),(.05,"White",.015),(.023,"White",.014)):
            path = rounded(59.53,6.37,1.31+w,2.208+w,.179,.214,9,19)
            seam_line(b,d,mat,path,t,.011)
        finish(root,"wrapped-carbon",b)

# Assembly: xwb
def xwb(root):
    b = blank()
    # The XWB signature is a hollow, double-height X and a pair
    # of compressed initials sharing an outlined bowled terminal.
    for d in (1,-1):
        path = [(0,0),(.926,0),(1.664,.506),(2.359,0),(3.274,0),
                (1.995,.706),(3.257,1.456),(2.321,1.456),(1.64,.986),
                (.886,1.456),(.122,1.456),(1.221,.706),(0,0)]
        centre = 17.772*d
        base = 3.417
        stem = centre-2.429
        brush(b,"Titles",("body",d),[(stem+u,base+z) for u,z in path],.046,.008)
        line = [(2.938,1.165),(4.458,1.165),(4.593,1.151),(4.711,1.097),
                (4.78,1.026),(4.851,.934),(4.886,.855),(4.905,.718),
                (4.894,.617),(4.867,.53),(4.822,.437),(4.719,.358),
                (4.59,.315),(4.463,.295),(2.899,.295)]
        brush(b,"Twill",("body",d),[(stem+u,base+z) for u,z in line],.044,.009)
        glyph = [(2.826,.928),(3.015,.513),(3.234,.937),(3.46,.514),(3.63,.933)]
        brush(b,"Graphite",("body",d),[(stem+u,base+z) for u,z in glyph],.111,.007)
        for grid in airbus_title("B",.756,.504):
            rows = [[cabin(d,d*(stem+3.755+u),base+.471+v,.007) for u,v in row] for row in grid]
            surface(b,"Graphite",rows,False,True)
    finish(root,"xwb-title",b)
    wing = blank()
    # In plan the port serial runs from the root towards the tip. Project
    # both edges of the strokes onto the lower skin at the local sweep.
    def serial(u,v):
        x = 17.684+.819*u+.573*v
        s = 39.25+.573*u-.819*v
        return foil("wing",1,x,chord("wing",x,s),-1,-.013)

    def strip(a,b):
        low,l,r = a
        h,left,right = b
        rows = []
        for t in spacing(0,1,1+int((h-low)/.052)):
            v = low+t*(h-low)
            row = [serial(u,v) for u in spacing(l+(left-l)*t,r+(right-r)*t,6)]
            rows.append(row)
        surface(wing,"Titles",rows,False,True)

    # F, hyphen, W, L, X, V. The inner and outer strokes have different
    # slopes, and meet at flat terminals rather than pointed mitres.
    strip((.016,-.036,.093),(.887,-.036,.093))
    strip((.753,.093,.518),(.887,.093,.518))
    strip((.388,.093,.381),(.521,.093,.381))
    strip((.388,.707,1.25),(.521,.707,1.25))
    strip((.026,1.531,1.664),(.898,1.464,1.597))
    strip((.026,1.843,1.976),(.898,1.91,2.043))
    strip((.026,1.664,1.673),(.411,1.635,1.753))
    strip((.026,1.834,1.843),(.411,1.753,1.872))
    strip((.411,1.635,1.872),(.725,1.695,1.812))
    strip((.036,2.212,2.347),(.907,2.212,2.347))
    strip((.036,2.347,2.763),(.168,2.347,2.763))
    strip((.041,2.977,3.122),(.331,3.114,3.258))
    strip((.041,3.393,3.538),(.331,3.258,3.401))
    strip((.331,3.114,3.401),(.479,3.181,3.334))
    strip((.479,3.181,3.334),(.619,3.114,3.401))
    strip((.619,3.114,3.258),(.912,2.977,3.122))
    strip((.619,3.258,3.401),(.912,3.393,3.538))
    strip((.047,3.929,4.082),(.333,3.855,4.156))
    strip((.333,3.855,4.005),(.92,3.711,3.861))
    strip((.333,4.005,4.156),(.92,4.15,4.3))
    for d in (1,-1):
        for x,s,r in [(22.151,41.936,.051),(22.887,42.423,.075)]:
            def panel(a,b,dep):
                return foil("wing",d,a,chord("wing",a,b),-1,-dep)
            for scale,mat,dep in [(1.41,"Rivet",.009),(1,"Ink",.011)]:
                p = [panel(x+r*scale*h,s+r*scale*k,dep) for h,k in ring_angles(32)]
                polygon(wing,mat,p,d>0)
    finish(root,"underwing-call-sign",wing)
    mark = blank()
    for d in (1,-1):
        for grid in airbus_title("A350",1.047,.239):
            rows = []
            for row in grid:
                tmp = []
                for u,v in row:
                    arc = 2.159+1.056*(v-.119)+.785*d*(u-.523)
                    x,z,s,e,angle,depth = shark_station(arc)
                    f = .456+(.744*d*(u-.523)-1.186*(v-.119))/(e-s)
                    tmp.append(tip_point(d,arc,f,-1,.004))
                rows.append(tmp)
            surface(mark,"White",rows,False,d>0)
    finish(root,"sharklet-logos",mark)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # The carbon pattern is a painted graphic on F-WLXV. Avoid exposed weave at that scale.
    # Reserve the sharpest reflection for the windscreen, not the dark surround.
    apply_finishes(root, [
        layer("Porcelain White", "paint", .046, .311, .289, coat=(.582,.137), pitch=3.426),
        layer("Twill Fibre Tow Tape Graphite", "paint", .23, .341, .269, coat=(.535,.152), pitch=3.426),
        layer("Titles Onyx", "paint", .123, .306, .241, coat=(.523,.145)),
        layer("Visor", "paint", .108, .261, .199, coat=(.596,.13), pitch=1.04),
        layer("MaskEdge Lining", "paint", .358, .337, .283, coat=(.497,.158)),
        layer("OldGold", "paint", .612, .319, .247, coat=(.414,.169)),
        layer("Liner", "liner", .49, .609, .659, pitch=.163),
        layer("Silence", "liner", .205, .738, .709, pitch=.159),
        layer("Carbon", "alloy", .685, .438, .32, pitch=.592),
        layer("HeatShield Core", "temper", .718, .518, .551, pitch=1.205),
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
        layer("Silver", "alloy", .926, .29, .367, pitch=1.094),
        layer("Titanium", "alloy", .884, .372, .407, pitch=.587),
        layer("Chrome", "chrome", .976, .119),
        layer("Spinner", "paint", .219, .341, .257, coat=(.376,.155), pitch=.735),
        layer("Hot", "temper", .813, .476, .538, pitch=1.226),
        layer("Trail", "temper", .772, .552, .592, pitch=.916),
        layer("Rubber", "rubber", .016, .816, .644, colour="292b2e"),
        layer("Tread", "rubber", .009, .858, .802, colour="363737"),
        layer("Letter Grease", "trim", .04, .652),
        layer("Hub", "paint", .314, .481, .327, coat=(.258,.198)),
        layer("Brake", "alloy", .618, .658, .512),
        layer("Cabin", "trim", .089, .676),
        layer("Seat Silk", "weave", .036, .843, .481),
    ])
