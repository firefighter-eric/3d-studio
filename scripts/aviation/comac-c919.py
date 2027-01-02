"""China Eastern B-919A. Metres, measured aft from the nose at station 0.
External reconstruction. The station tables are loft controls, not a CAD import.
See comac-c919.json for reference views and dimensional checks.
"""
from math import pi, tau, sin, cos, sqrt, radians, atan2
from mathutils import Vector

LENGTH = 38.9
MID = LENGTH*.5
ENGINE = 6.126
AXLE = 5.28 + 13.4685
BODY_ROWS = [(0,.04,10),(.04,.42,18),(.42,.95,21),(.95,3.16,183),
             (3.16,6.5,49),(6.5,24.5,29),(24.5,30.5,45),(30.5,35,62),
             (35,37.4,41),(37.4,38.9,38)]
GLASS_END = 3.2
PRESSURE_JOINTS = [(4.188,.0025,"Edge"),(6.037,.0023,"Edge"),(11.22,.002,"Edge"),
                   (21.881,.002,"Edge"),(29.78,.002,"Edge"),(32.64,.002,"Edge"),
                   (36.06,.0036,"Score"),(38.081,.006,"Seam")]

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
    "Vermilion": ("eb1d29",.095,.255,.33), "Wine": ("a6202c",.1,.315),
    "Indigo": ("272b62",.08,.255,.37), "Sapphire": ("292f70",.11,.225,.39),
    "Window": ("162636",.33,.142,.58), "Sheer": ("495968",.24,.18,.4),
    "Shade": ("a9b2b9",.19,.22,.43), "Mullion": ("e2e3df",.62,.29), "Cockpit": ("263447",.18,.084,.67),
    "Heat": ("453b3f",.39,.12,.58), "Silk": ("45443f",.17,.325),
    "Rubber": ("26252a",.018,.7), "Tread": ("313034",.024,.73),
    "Letter": ("39393b",.091,.59), "Grease": ("15161a",.067,.68),
    "Brake": ("544e45",.52,.49), "Hub": ("cbc8be",.41,.38),
    "Cabin": ("2b3440",.16,.53), "Lamp": ("ffefce",.15,.19,.34,1.05),
    "NavRed": ("fc181c",.19,.18,.26,.72), "NavGreen": ("13d6a1",.19,.15,.29,.63),
    "Carbon": ("343941",.49,.26), "Spinner": ("252936",.36,.28,.22),
    "Hot": ("766960",.83,.285), "Trail": ("514b4c",.83,.38),
    "Liner": ("4c545f",.54,.47), "Silence": ("242630",.2,.545),
    "Amber": ("c0883d",.64,.41), "Mouth": ("101319",.083,.62),
}

# Assembly helpers
# Airliner tools

def stations():
    # distance, half breadth, keel, crown, section asymmetry
    return [
        (0,.002,3.037,3.041,0),(.004,.064,2.972,3.106,0),(.02,.142,2.898,3.19,0),
        (.05,.22,2.823,3.276,0),(.10,.314,2.742,3.372,0),(.20,.455,2.634,3.512,0),
        (.4,.663,2.492,3.728,.006),(.6,.823,2.393,3.916,.012),
        (.8,.958,2.315,4.093,.016),(1,1.076,2.252,4.265,.025),
        (1.2,1.18,2.197,4.435,.089),(1.4,1.274,2.151,4.606,.164),
        (1.6,1.36,2.11,4.777,.224),(1.8,1.437,2.073,4.946,.264),
        (2,1.509,2.04,5.101,.271),(2.4,1.632,1.984,5.342,.252),
        (2.8,1.737,1.938,5.517,.23),(3.3,1.84,1.893,5.677,.18),
        (3.6,1.886,1.872,5.748,.15),(4,1.928,1.851,5.821,.106),
        (4.5,1.957,1.83,5.884,.049),(5,1.971,1.815,5.925,-.012),
        (5.5,1.978,1.804,5.949,-.051),(6.25,1.98,1.797,5.963,-.088),
        (24.7,1.98,1.797,5.963,-.088),(26,1.98,1.827,5.963,-.088),
        (27,1.98,1.896,5.963,-.081),(28,1.977,2.007,5.962,-.07),
        (29,1.939,2.157,5.956,-.056),(30,1.858,2.338,5.942,-.044),
        (31,1.736,2.542,5.919,-.024),(32,1.571,2.762,5.869,-.04),
        (33,1.367,2.994,5.809,-.031),(34,1.14,3.243,5.75,-.051),
        (34.5,1.035,3.376,5.721,-.06),(35,.952,3.515,5.689,-.056),
        (35.5,.899,3.658,5.652,-.042),(36,.863,3.806,5.609,-.036),
        (36.5,.817,3.958,5.556,-.034),(37,.741,4.113,5.494,-.025),
        (37.5,.64,4.269,5.422,-.014),(38,.511,4.427,5.341,-.011),
        (38.5,.359,4.587,5.248,-.004),(38.90,.225,4.715,5.165,0),
    ]


def fus(s):
    if "sections" not in workshop:
        workshop["sections"] = stations()
        workshop["samples"] = {}
    cache = workshop["samples"]
    if s not in cache:
        cache[s] = profile(workshop["sections"],s)
    return cache[s]


def glass_paths():
    # (fuselage station, circumferential angle) measured on three projections.
    # Forward four panels share a single shallow wrap. The centre mullion
    # and the tip of each side panel must stay separate in front elevation.
    front = bezier([
        (1.018,75.8),(1.03,68.7),(1.30,54.9),(1.40,51.5),
        (1.49,48.3),(1.585,48.7),(1.667,50.6),
        (1.77,53.5),(1.93,58.1),(1.988,60.4),
        (2.013,61.5),(1.988,63.5),(1.948,65.25),
        (1.87,68.6),(1.765,74.4),(1.663,79.9),
        (1.568,85),(1.52,87.3),(1.415,87.22),
        (1.338,87.1),(1.249,87),(1.185,86.83),
        (1.098,86.7),(1.007,83.75),(1.018,75.8),
    ],10)[:-1]
    side = bezier([
        (1.803,39.3),(1.873,35.45),(2.2,26.85),(2.362,24.2),
        (2.50,21.7),(2.57,22),(2.66,22.25),
        (2.767,22.5),(2.925,22),(3.002,22),
        (3.095,22),(3.05,26.6),(3.0,29.6),
        (2.956,33.7),(2.925,37.9),(2.863,40.9),
        (2.808,43.9),(2.706,45.9),(2.53,48.9),
        (2.381,51.53),(2.277,54.55),(2.174,55.65),
        (2.126,56.32),(2.091,55.98),(2.055,55.6),
        (1.981,54.7),(1.854,51),(1.806,48.8),
        (1.744,45.2),(1.736,42.64),(1.803,39.3),
    ],9)[:-1]
    return front,side

def nose_join(t):
    return .966-.165*max(0,sin(t+.21))**1.45


def lifting_stations(k):
    if k=="tail":
        return [
            (.69,33.36,36.89,4.76,4.735,.325,-.008,.011,.707),
            (1.6,33.91,37.05,4.813,4.78,.306,-.006,.011,.739),
            (3,34.79,37.37,4.954,4.878,.26,-.005,.011,.708),
            (5,36.057,37.83,5.108,5.031,.179,-.004,.008,.701),
            (6.08,36.75,38.08,5.2,5.12,.121,0,.007,.675),
            (6.24,36.88,38.117,5.203,5.141,.106,0,.007,.68),
            (6.3,37.097,38.129,5.203,5.162,.073,0,.006,.7),
        ]
    if k=="fin":
        return [
            (5.51,30.05,36.68,0,0,.565,0,.016,.725),
            (5.92,30.70,36.79,0,0,.607,0,.016,.703),
            (6.05,31.053,36.82,0,0,.594,0,.016,.677),
            (6.45,31.616,36.92,0,0,.565,0,.014,.665),
            (7.10,32.22,37.08,0,0,.515,0,.013,.661),
            (9.00,33.837,37.555,0,0,.366,0,.009,.678),
            (11.39,35.86,38.15,0,0,.212,0,.008,.706),
            (11.65,36.125,38.215,0,0,.196,0,.008,.674),
            (11.85,36.558,38.264,0,0,.169,0,.007,.602),
            (11.925,36.812,38.282,0,0,.159,0,.007,.577),
            (11.95,37.28,38.29,0,0,.119,0,.007,.488),
        ]
    return [
        # x, LE, TE, LE height, TE height, section depth, camber, lip, split
        (1.65,13.53,19.82,2.96,2.54,1.08,.119,.014,.759),
        (2.2,13.8,19.822,2.986,2.566,1.014,.12,.014,.763),
        (3,14.23,19.822,3.053,2.693,.955,.107,.013,.756),
        (4,14.75,19.822,3.139,2.814,.854,.103,.013,.761),
        (5,15.27,19.856,3.212,2.95,.76,.093,.013,.745),
        (6.2,15.892,19.975,3.293,3.123,.642,.083,.012,.727),
        (6.75,16.178,20.061,3.332,3.201,.594,.077,.012,.72),
        (7.5,16.567,20.21,3.399,3.301,.522,.068,.012,.705),
        (9,17.345,20.616,3.539,3.488,.427,.048,.011,.689),
        (10,17.864,20.915,3.641,3.592,.363,.042,.01,.682),
        (12,18.901,21.527,3.868,3.838,.305,.031,.01,.66),
        (13.48,19.669,21.979,4.036,4.042,.27,.023,.01,.648),
        (13.59,19.725,22.012,4.05,4.054,.266,.022,.01,.762),
        (14,19.939,22.139,4.091,4.107,.252,.021,.009,.761),
        (15.5,20.717,22.598,4.282,4.32,.206,.012,.009,.75),
        (16.5,21.236,22.904,4.412,4.425,.19,.009,.008,.748),
        (16.7,21.35,22.97,4.445,4.454,.183,.009,.008,.747),
        (17,21.58,23.088,4.57,4.546,.162,.007,.008,.745),
        (17.4,22.111,23.307,4.81,4.772,.13,.006,.007,.746),
        (17.7,22.747,23.536,5.139,5.079,.092,.004,.006,.764),
        (17.85,23.184,23.699,5.366,5.313,.054,.003,.004,.769),
        (17.9,23.4,23.717,5.4,5.365,.027,.002,.003,.77),
    ]


def inlet_table():
    # Station, outer half width, vertical radius, centre, top rake and
    # shoulder fullness of the nacelle. The inlet itself remains circular.
    return [
        (12.061,1.101,1.088,1.911,-.069,.0),
        (12.085,1.152,1.133,1.908,-.069,.004),
        (12.124,1.191,1.157,1.91,-.067,.008),
        (12.20,1.227,1.178,1.915,-.065,.016),
        (12.4,1.261,1.196,1.926,-.052,.024),
        (12.8,1.322,1.222,1.933,-.029,.051),
        (13.5,1.354,1.236,1.92,0,.063),
        (14,1.34,1.231,1.902,0,.081),
        (14.48,1.30,1.212,1.882,0,.068),
        (15,1.226,1.173,1.868,0,.048),
        (15.44,1.145,1.108,1.864,.02,.022),
        (15.706,1.09,1.052,1.862,.026,0),
    ]


def inlet(d,s,t,off=0):
    if "intake" not in workshop:
        workshop["intake"] = inlet_table()
    r,h,z,slant,shoulder = profile(workshop["intake"],s)
    c,v = cos(t),sin(t)
    x = ENGINE + .016*(s-15.99)
    return (d*(x+(r+off)*c*(1+shoulder*v*v)),s-MID+slant*v,z+(h+off)*v*(1+shoulder*c*c))


def cowl(d,engine):
    b = blank()
    # Rounded leading lip through the inlet to a deep annular bypass.
    rows = []
    mats = []
    for s,r,z,slant,coating in [
        (15.706,1.064,1.862,.026,"Steel"),(15.647,1.011,1.862,.026,"Liner"),
        (15.059,.964,1.869,.006,"Liner"),(14.082,.981,1.89,0,"Silence"),
        (13.681,.996,1.908,0,"Silence"),(13.463,.989,1.909,0,"Silence"),(13.334,.985,1.909,0,"Gasket"),
        (13.277,.985,1.909,0,"Silence"),(12.804,.99,1.911,-.022,"Liner"),
        (12.51,.983,1.912,-.038,"Steel"),(12.38,.982,1.912,-.048,"Titanium"),
        (12.20,.99,1.912,-.066,"Titanium"),(12.124,1.01,1.912,-.067,"Silver"),
        (12.08,1.04,1.912,-.069,"Silver"),(12.061,1.067,1.912,-.069,"Silver"),
    ]:
        rows.append([(d*(ENGINE+.016*(s-15.99)+r*c),s-MID+v*slant,z+r*v) for c,v in ring_angles(160)])
        mats.append(coating)
    for s in [12.061,12.067,12.076,12.085,12.105,12.124,12.16,12.2,12.241,12.294]+spacing(12.33,15.706,67):
        rows.append([inlet(d,s,i*tau/160) for i in range(160)])
        mats.append("Silver" if s<12.33 else "Porcelain" if s<15.635 else "Edge")
    rows.append(rows[0])
    surface(b,"Porcelain",rows,flip=d<0)
    for i,finish_key in enumerate(mats):
        b[2][160*i:160*i+160] = [finish_key]*160
    finish(engine,"nacelle",b)


def body_panel(mid,t):
    if mid>38.099:
        return "Titanium" if mid<38.202 else "Steel"
    return "Radome" if mid<nose_join(t) else "Porcelain"


def hinge_station(k,x,record):
    # Straight cut lines put the rotational axes on the actual hinge line.
    a,b = record[:2]
    if k=="fin":
        h = 35.047+.457*(x-6.25)
    elif k=="tail":
        h = 35.96+.372*(x-1.6)
    elif x<6.8:
        h = 19.184
    elif x<13.53:
        h = 18.812+.361*(x-7.1)
    else:
        h = 21.473+.358*(x-13.65)
    return [*record[:-1],max(.21,min(.956,(h-a)/(b-a)))]


def eastern_glyphs():
    # Traditional characters, read from nose towards tail on both sides.
    return {
        "中":"141bdbd414 807f",
        "國":"111eeee111 35c5 373a7a7737 3c7b 9397abbccd 9bbac8 b3c4",
        "東":"14e4 363bcbc636 38c8 808f 7b4d1e 8bbdee",
        "方":"7082 13e3 546a4c1e 56c6bdaE8E",
        "航":"4151 212a1e 2151656e4e 3346 384a 0766 90b2 73e3 7666 8C7e 8c86c6cddeeeec",
        "空":"7082 1513e3e5 64754618 a4a6b7d7e6 39c9 897d 1ded",
        "全":"1770e7 46b6 3acA 868d 1ded",
        "首":"3163 c193 13d3 8375 354dcdC535 38c8 3bcB",
        "球":"1151 1656 1151 313c 1d5c 64e4 b1c2 a0ae8e 7678 e6c8 6b9a a7baceee",
        "架":"40523216 12727556 9196d6d191 18e8 777e 687a4c1e 88acde",
    }


def eastern_name(b,slot,name,x,z,cell,height,linewidth,depth):
    data = eastern_glyphs()
    for j,char in enumerate(name):
        for line in data[char].split():
            path = []
            for k in range(0,len(line),2):
                px = int(line[k],16)/15
                pz = 1-int(line[k+1],16)/15
                path.append((x+cell*(j+.067+.87*px+.063*(pz-.5)),z+height*pz))
            tone = "Ink" if slot[0] in ("under","over") else "Carmine" if cell>.3 else "Wine"
            brush(b,tone,slot,path,linewidth,depth)


def c919_sign(b,slot,x,z,w,h,style,thick,depth):
    a = .251*w
    r = min(h*.149,a*.212)
    for offset in (0,.298,.738):
        x0 = x+w*offset
        points = rounded(x0+a*.5,z+h*.5,a,h,r,r,9,6)
        if offset==0:
            path = points[8:56]
        else:
            path = [(x0+a,z+.452*h),(x0+r,z+.452*h)]
            path += bezier([(x0+r,z+.452*h),(x0,z+.452*h),(x0,z+.452*h),(x0,z+.452*h+r)],8)[1:]
            path += list(reversed(points[:25])) + list(reversed(points[45:]))
            path += [(x0,z)]
        brush(b,style,slot,path,thick,depth)
    brush(b,style,slot,[(x+w*.642,z),(x+w*.642,z+h)],thick,depth)


def nose_code(titles, d):
    # The taper at station 3.2 exposes the back of a floating decal in
    # the windscreen view. Set the paint close to the skin and return
    # the outlines just inside it. Leave the lettering faces smooth.
    mark = blank()
    c919_sign(mark, ("body",d), 3.199 if d==1 else -4.274, 3.158,
              1.074, .271, "Ink", .042, .00056)
    vertices, faces, _, _ = mark
    out, panels, keys, flat = titles
    start, count = len(out), len(vertices)
    out.extend(vertices)
    out.extend((x-d*.0016,y,z) for x,y,z in vertices)
    boundary = {}
    for face in faces:
        panels.append(tuple(start+i for i in face))
        panels.append(tuple(start+count+i for i in reversed(face)))
        keys.extend(("Ink","Ink"))
        for j,b in enumerate(face):
            a = face[j-1]
            if (b,a) in boundary:
                boundary.pop((b,a))
            else:
                boundary[(a,b)] = True
    for a,b in boundary:
        flat.append(len(panels))
        panels.append((start+b,start+a,start+a+count,start+b+count))
        keys.append("Ink")


def swallow():
    # A stack of horizontal paint strips. Both colours split at the
    # rudder gap, so the right-hand crescents follow the rudder.
    vermilion = [
        (0,.421,.455),(.008,.393,.673),(.023,.371,.932),(.037,.355,.864),
        (.103,.31,.709),(.181,.266,.582),(.301,.204,.437),
        (.39,.156,.367),(.412,.13,.353),(.417,.104,.351),(.418,0,.35),
        (.49,.034,.324),(.602,.083,.314),(.697,.133,.33),(.806,.204,.388),
        (.895,.283,.471),(.946,.363,.539),(.982,.442,.592),(1,.607,.625),
    ]
    indigo = [
        (.366,.864,.992),(.381,.7,.98),(.398,.615,.948),(.424,.508,.805),
        (.469,.419,.66),(.514,.36,.565),(.562,.329,.518),(.607,.32,.495),
        (.648,.331,.494),(.687,.368,.533),(.725,.423,.591),(.777,.55,.684),(.831,.764,.79),
    ]
    return [(vermilion,"Vermilion"),(indigo,"Sapphire")]


def fairing_section(d,section,y,t,offset=.0):
    center,lower,upper,width,fullness = profile(section,y)
    u,v = cos(t),sin(t)
    # Round the corners while retaining the broad, nearly flat heat shield.
    k = (1.-2.*fullness*u*u*v*v)**(-.25)
    return (d*center+(width+offset)*u*k,y-MID,
            (lower+upper)*.5+((upper-lower)*.5+offset)*v*k)


def fairing_shell(b,mat,d,stations,segments):
    rows = []
    for i,r in enumerate(stations[1:]):
        for s in spacing(stations[i][0],r[0],segments)[:-1]:
            rows.append([fairing_section(d,stations,s,tau*j/96) for j in range(96)])
    rows.append([fairing_section(d,stations,stations[-1][0],tau*j/96) for j in range(96)])
    surface(b,mat,rows,caps=True)


def pylon_mark(d,sections,face,y,t,off=.001):
    return fairing_section(d,sections,y,t if face>0 else pi-t,off)


def aft_pylon(d,engine):
    # The white fairing steps up just behind the nacelle. Read the
    # lower edge separately from the wing fillet, especially where the
    # bare-metal sleeve and plug remain visible below the fairing.
    sections = [
        (12.93,6.060,3.106,3.152,.029,.03),
        (13.114,6.064,3.091,3.255,.209,.10),
        (13.503,6.081,3.003,3.345,.276,.31),
        (14.002,6.091,2.978,3.350,.288,.43),
        (14.600,6.102,2.928,3.353,.290,.64),
        (15.280,6.118,2.896,3.355,.287,.78),
        (15.601,6.122,2.871,3.348,.282,.81),
        (15.726,6.124,2.849,3.343,.279,.89),
        (15.817,6.125,2.818,3.340,.273,.92),
        (16.125,6.130,2.687,3.289,.256,.92),
        (16.244,6.133,2.660,3.264,.247,.94),
        (16.279,6.135,2.622,3.260,.243,.94),
        (16.313,6.137,2.601,3.261,.243,.94),
        (16.540,6.145,2.594,3.296,.229,.96),
        (16.737,6.152,2.617,3.325,.213,.95),
        (17.181,6.169,2.713,3.358,.191,.91),
        (17.591,6.180,2.817,3.381,.163,.86),
        (17.839,6.187,2.892,3.356,.139,.76),
        (18.086,6.190,2.989,3.275,.117,.53),
        (18.266,6.190,3.047,3.167,.061,.29),
        (18.332,6.190,3.069,3.120,.019,.03),
    ]
    cover = blank()
    fairing_shell(cover,"Pylon",d,sections,7)
    # Dark inner shroud between the cold stream duct and the core.
    # Its underside stays clear of the outlet and central cone.
    web = [
        (13.76,6.097,2.395,3.02,.064,.52),
        (13.98,6.101,2.544,3.05,.112,.61),
        (14.13,6.102,2.578,3.06,.127,.66),
        (14.54,6.111,2.626,3.04,.161,.70),
        (14.96,6.118,2.696,3.01,.167,.82),
        (15.34,6.120,2.692,2.99,.169,.84),
        (15.55,6.122,2.625,2.98,.179,.83),
        (15.70,6.123,2.592,2.96,.181,.88),
        (15.78,6.124,2.592,2.93,.180,.87),
        (15.96,6.127,2.555,2.88,.171,.86),
        (16.14,6.131,2.520,2.79,.165,.85),
        (16.24,6.133,2.522,2.73,.156,.91),
        (16.36,6.138,2.536,2.701,.148,.91),
        (16.78,6.153,2.564,2.70,.133,.86),
        (17.11,6.166,2.623,2.752,.114,.79),
        (17.23,6.170,2.672,2.824,.106,.63),
        (17.29,6.172,2.748,2.852,.091,.39),
    ]
    fairing_shell(cover,"Steel",d,web,7)
    for face in (-1,1):
        # Trace the joints on the same curved section as the skin.
        for t,a,b in ((.38,13.206,17.729),(-.606,15.31,17.771)):
            stroke(cover,"Score",[pylon_mark(d,sections,face,s,t) for s in spacing(a,b,128)],.0033)
        for s,slope in ((14.216,.018),(15.178,.074),(16.401,.124),(17.215,.031)):
            stroke(cover,"Score",[pylon_mark(d,sections,face,s-slope*sin(t),t) for t in spacing(-1.569,1.569,80)],.0033)
        for s in (15.25,15.812,16.454,17.104,17.283):
            for t in (-.474,-.251,-.003,.231):
                oval(cover,"Rivet",pylon_mark(d,sections,face,s,t,.0013),(.0021,.0054,.0054),12,6)
        path = rounded(17.573,-.117,.103,.192,.016,.033,7,4)
        stroke(cover,"Steel",[pylon_mark(d,sections,face,y,t,.0018) for y,t in path],.003,7,True)
        rows = [[pylon_mark(d,sections,face,17.573+f*(s-17.573),-.117+f*(t+.117),.002) for s,t in path]
                for f in (.008,.32,.71,.99)]
        surface(cover,"Liner",rows,flip=face<0)
    finish(engine,"pylon",cover)

# Assembly: cabin_shell
def cabin_shell(root):
    hull = link(root,"pressure-vessel")
    paths = glass_paths()
    body_shell(hull,paths)
    canopy(hull,paths)
    for d in (1,-1):
        positions = [6.583+.53*i for i in range(15)]+[17.346+.53*i for i in range(23)]
        cabin_window(d,hull,[(s,4.489,"Shade" if d==1 and j in (1,3,5,11,26) else
                              "Sheer" if j%7 in (1,5) else "Window") for j,s in enumerate(positions)])


# Assembly: flight_deck
def flight_deck(root):
    instruments = link(root,"flight-deck")
    for key in ("Cockpit","Heat"):
        mat = materials[key]
        shader = mat.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Alpha"].default_value = .60 if key=="Cockpit" else .71
        mat.surface_render_method = "BLENDED"
        mat.use_backface_culling = False
    b = blank()
    # Shaded instrument coaming, brows and centre stand behind the glass.
    for z,x0,x1 in ((4.10,.69,1.21),(4.045,.72,1.25)):
        rows = []
        for s in (1.11,1.23,1.45,1.7,1.87,1.90):
            w = x0+(s-1.11)/.79*(x1-x0)
            rows.append([(u*w,s-MID,z-.104*u*u-.04*(s-1.48)**2) for u in [j/12 for j in range(-12,13)]])
        surface(b,"Cabin",rows,False,z>4.06)
    for d in (-1,1):
        x = d*.53
        oval(b,"Dark",(x,1.65-MID,4.102),(.5,.33,.088),36,18)
        for y in (1.73,1.78,1.83):
            stroke(b,"Steel",[(x+d*t,y-MID,4.19-.08*t*t) for t in (-.12,0,.12)],.008)
        stroke(b,"Cabin",[(x,2.38-MID,3.36),(x,2.51-MID,4.19)],.12,12)
        oval(b,"Silk",(x,2.67-MID,4.033),(.322,.12,.422),36,20)
        oval(b,"Cabin",(x,2.69-MID,4.5),(.23,.091,.147),32,18)
        for side in (1,-1):
            stroke(b,"Gasket",[(x+side*.217,2.595-MID,4.265),
                               (x+side*.151,2.555-MID,4.023),
                               (x+side*.164,2.54-MID,3.81)],.029)
        stroke(b,"Gasket",[(d*.711,2.026-MID,4.777),(d*.832,1.764-MID,4.336)],.024,16)
    oval(b,"Cabin",(0,2.255-MID,3.73),(.248,.82,.285))
    oval(b,"Gasket",(0,3.47-MID,3.86),(1.692,.065,1.533),60,32)
    finish(instruments,"instrument-cowl",b)

# Assembly: flying_surfaces
def flying_surfaces(root):
    centre = link(root,"wing-box")
    colours = ("Fairing","Silver","Flap")
    for d in (1,-1):
        w = link(centre,"port-wing" if d>0 else "starboard-wing")
        for x0,x1 in [(1.65,2.36),(6.75,6.84),(13.48,13.59),(16.48,16.56)]:
            wing_piece(w,"wing-rib","wing",d,spacing(x0,x1,5),"plain",colours)
        for x0,x1,part,div in [(2.36,6.75,"inboard-flap",40),(6.84,13.48,"outboard-flap",76),
                                (13.59,16.48,"aileron",35)]:
            wing_piece(w,"wing","wing",d,spacing(x0,x1,div),"fixed",colours)
            motion = ("aileron",14,(0,.021,0)) if part=="aileron" else ("flap",-19*d,(0,.283,-.09))
            hinge = wing_piece(w,part,"wing",d,spacing(x0+.022,x1-.025,div),"control",
                       ("Flap","Silver","Flap"),motion)
        tip = spacing(16.56,17.4,26)[:-1]+spacing(17.4,17.8,33)[:-1]+spacing(17.8,17.9,23)
        wing_piece(w,"winglet","wing",d,tip,"plain",("Porcelain","Silver","Porcelain"))
        # Main slat divisions and wing walks follow the actual chord.
        panels = blank()
        for a,b in [(2.23,5.52),(6.72,9.2),(9.2,11.84),(11.84,14.11),(14.11,16.48)]:
            for sign in (1,-1):
                lead = [(x,chord("wing",x,13.337+.511*x)) for x in spacing(a,b,36)]
                panel_stroke(panels,"Seam","wing",d,lead,.0055,sign)
                panel_stroke(panels,"Edge","wing",d,[(x,t-.018) for x,t in lead],.006,sign)
                for x,s in (lead[0],lead[-1]):
                    panel_stroke(panels,"Seam","wing",d,[(x,u*u*s) for u in spacing(0,1,14)],.005,sign)
                for j in range(2):
                    panel_stroke(panels,"Edge","wing",d,[(x,t+.015+j*.047) for x,t in lead],.003,sign)
        for x in (2.38,4.5,6.73,8.38,10.1,11.75,13.49,14.15,16.48,16.54):
            u = chord("wing",x,13.337+.511*x)
            for f in (1,-1):
                panel_stroke(panels,"Score","wing",d,[(x,s) for s in spacing(u,section("wing",x)[-1]-.015,22)],.004,f)
        for a,b in ((2.39,6.7),(6.89,13.46)):
            for f in (1,-1):
                for k in (0,.04):
                    cs = [(x,section("wing",x)[-1]-.161-k) for x in spacing(a,b,60)]
                    panel_stroke(panels,"Score","wing",d,cs,.0035,f)
            for x in spacing(a+.19,b-.2,6 if b<7 else 12):
                u = section("wing",x)[-1]-.081
                cs = [(x+.089*c,u+.133*s/(section("wing",x)[1]-section("wing",x)[0])) for c,s in ring_angles(24)]
                panel_stroke(panels,"Score","wing",d,cs,.0036,-1,True)
        for x in (2.48,2.87):
            verts = [(x,t) for t in spacing(.085,.723,36)]
            panel_stroke(panels,"Seam","wing",d,verts,.008)
        finish(w,"wing-panels",panels)
        lamps = blank()
        px = foil("wing",d,16.219,.015,.3)
        oval(lamps,"Gasket",px,(.169,.087,.05))
        oval(lamps,"NavRed" if d>0 else "NavGreen",(px[0],px[1]-.053,px[2]+.011),(.116,.052,.04))
        oval(lamps,"Lamp",(px[0]+d*.081,px[1]-.079,px[2]+.011),(.024,.024,.026))
        wicks = blank()
        for x in (14.13,15.79,16.32,16.63,16.73):
            p = Vector(foil("wing",d,x,1))
            stroke(wicks if x<16.48 else lamps,"Gasket",[p,p+Vector((0,.144,.012))],.005,9)
        attach(hinge,"aileron-dischargers",wicks)
        finish(w,"navigation-light",lamps)


# Assembly: tail_surfaces
def tail_surfaces(root):
    group = link(root,"empennage")
    paint = ("Porcelain","Edge","Porcelain")
    # Symmetric fin in aft/up sections, on its own canted hinge.
    wing_piece(group,"fin","fin",1,spacing(5.51,5.965,18),"plain",paint)
    wing_piece(group,"fin","fin",1,spacing(5.965,11.845,82),"fixed",paint)
    wing_piece(group,"fin-cap","fin",1,spacing(11.845,11.95,16),"plain",paint)
    wing_piece(group,"rudder","fin",1,spacing(6.016,11.814,84),"control",paint,("rudder",16,(0,.057,-.002)))
    for d in (1,-1):
        colours = ("Fairing","Silver","Flap")
        wing_piece(group,"stabilizer","tail",d,spacing(.69,1.18,9),"plain",colours)
        wing_piece(group,"stabilizer","tail",d,spacing(1.18,6.10,61),"fixed",colours)
        hinge = wing_piece(group,"elevator","tail",d,spacing(1.201,6.072,61),"control",colours,("elevator",12*d,(0,.027,0)))
        wing_piece(group,"tail-cap","tail",d,spacing(6.10,6.3,15),"plain",colours)
        lines = blank()
        for z in (6.52,7.41,8.615,10.05,11.49):
            panel_stroke(lines,"Edge","fin",d,[(z,u) for u in spacing(.009,section("fin",z)[-1]-.004,30)],.0025)
        for u in (.071,.081):
            panel_stroke(lines,"Score","fin",d,[(z,u) for z in spacing(6.105,11.83,72)],.003)
        for sign in (1,-1):
            panel_stroke(lines,"Score","tail",d,[(x,.105) for x in spacing(1.1,6.29,54)],.004,sign)
            for x in (1.42,3.015,4.43,6.06):
                panel_stroke(lines,"Score","tail",d,[(x,u) for u in spacing(.115,section("tail",x)[-1]-.016,30)],.0036,sign)
        wicks = blank()
        for x in (5.63,5.91,6.15):
            p = Vector(foil("tail",d,x,1))
            stroke(wicks if x<6.10 else lines,"Dark",[p,p+Vector((0,.145,.009))],.0054)
        attach(hinge,"elevator-dischargers",wicks)
        finish(group,"tail-panels",lines)
    light = blank()
    oval(light,"Lamp",(0,38.22-MID,11.89),(.041,.053,.041))
    finish(group,"aft-light",light)

# Assembly: turbofans
def turbofans(root):
    for d in (1,-1):
        engine = link(root,"leap-1c")
        cowl(d,engine)
        xc = d*(ENGINE-.044)
        fan_set(engine,(xc,13.24-MID,1.909),18,77*.0254*.5,1.16,shroud=.014)
        inner = blank()
        rear_duct(inner,[(13.736,.181),(13.768,.367),(13.844,.456),(14.03,.674),
                         (14.52,.727),(14.986,.821),(15.284,.809),(15.42,.78),
                         (15.706,.712),(15.768,.712),(15.83,.697),(16.17,.622),
                         (16.177,.608),(16.173,.584),(16.12,.57),(15.674,.624)],
                  ["Dark","Steel","Silence","Liner","Liner","Steel","Hot",
                   "Titanium","Hot","Steel","Hot","Silver","Chrome","Steel","Trail"])
        rear_duct(inner,[(15.71,.626),(15.71,.461),(15.895,.444),(16.125,.36),
                         (16.23,.31),(16.425,.249),(16.719,.174),(16.788,.144),(16.815,.111),
                         (16.808,.093),(16.61,.078),(16.609,.002)],
                  ["Mouth","Hot","Gasket","Trail","Trail","Hot","Trail","Steel","Steel","Mouth","Mouth"])
        for s,r in ((15.754,.713),(16.109,.636),(16.202,.341),(16.45,.247)):
            turn(inner,"Rivet",[(s-.009,r-.009),(s-.006,r+.004),(s+.006,r+.004),(s+.009,r-.007)])
        for j in range(32):
            a = j*tau/32
            stroke(inner,"Steel",[(r*cos(a),s,r*sin(a)) for s,r in
                                  [(15.525,.617),(15.75,.719),(15.87,.696),(16.081,.65)]],.0038,7)
            for y,r in ((15.83,.701),(16.05,.657)):
                oval(inner,"Silver",(r*cos(a),y,r*sin(a)),(.005,.006,.006),8,5)
        finish(engine,"core-exhaust",inner,(d*ENGINE,-MID,1.863))
        b = blank()
        for s,mat,rad in ((12.33,"Seam",.005),(12.77,"Edge",.004),(13.074,"Score",.006),
                          (14.201,"Seam",.006),(14.25,"Edge",.0035),(15.637,"Silver",.006)):
            stroke(b,mat,[inlet(d,s,t,.002) for t in spacing(0,tau,168)[:-1]],rad,8,True)
        for a in (1.297,1.853,4.408,5.019):
            stroke(b,"Score",[inlet(d,s,a,.002) for s in spacing(12.332,15.636,68)],.004)
        for s,t,w,h in [(12.59,-.607,.37,.136),(13.58,.033,.279,.258),(14.73,.716,.238,.193),
                          (15.021,-.723,.225,.159),(13.57,3.14,.283,.264),(14.879,3.76,.225,.151)]:
            rims = rounded(s,t,w,h,.056,.046,7,4)
            stroke(b,"Seam",[inlet(d,x,z,.003) for x,z in rims],.005,7,True)
            for f in (1,-1):
                stroke(b,"Rivet",[inlet(d,s+f*w*.283,t+h*.436,.004),inlet(d,s+f*w*.283,t+h*.436,.01)],.009,8)
            if s in (12.59,13.58):
                q = [[inlet(d,s+u*(x-s),t+u*(z-t),.006) for x,z in rims] for u in (.003,.21,.38,.61,.79,.96)]
                surface(b,"Steel" if s==13.58 else "Gasket",q,flip=d<0)
        for a in (0,pi):
            stroke(b,"Wine",[inlet(d,13.322,t+a,.003) for t in spacing(-.33,.197,34)],.009)
            for i in range(8):
                h = (.168 if i==2 else .202)-.023*i
                stroke(b,"Wine" if i<2 else "Seam",[inlet(d,s,a-.157-.017*i,.004) for s in spacing(13.365,13.365+h*.69,7)],.0036,5)
            stroke(b,"Wine",[inlet(d,s,a+.047,.005) for s in (13.19,13.26,13.33,13.392)],.013)
            for v in (-1,1):
                stroke(b,"Carmine",[inlet(d,13.197,a+.047+v*.036,.004),inlet(d,13.26,a+.047,.004)],.011)
        for s in (12.351,13.048,14.233):
            for j in range(56):
                p = inlet(d,s,j*tau/56,.004)
                oval(b,"Rivet",p,(.0061,.0061,.0061),8,4)
        finish(engine,"cowl-latches",b)
        aft_pylon(d,engine)

# Assembly: landing_gear
def landing_gear(root):
    # ACAP §07-02. Wheel centres of a dual truck are 927.1 mm apart.
    for d in (1,-1):
        group = link(root,"main-gear")
        x,y = d*3.81,AXLE-MID
        spec = (.4318,.5842,.254,.506,10,4)
        for side in (-1,1):
            wheel(group,(x+side*.46355,y,.506),side,True,spec)
        b = blank()
        stroke(b,"Steel",[(x-.481,y,.506),(x+.481,y,.506)],.136,40)
        ram(b,"Hub",(x,y,.405),(x,y,1.065),.158,.136,32)
        ram(b,"Chrome",(x,y,.985),(x-d*.044,y+.067,1.636),.104,.104,40)
        ram(b,"Fairing",(x-d*.017,y+.038,1.293),(x-d*.086,y+.071,2.824),.149,.207,36)
        for h,rr in [(.697,.164),(.951,.175),(1.286,.164),(1.336,.185),
                     (1.776,.196),(2.248,.215),(2.389,.233)]:
            offset = max(0,(h-.98)/1.49)
            ram(b,"Titanium" if h==1.286 else "Hub",(x-d*.081*offset,y+.11*offset,h-.032),
                (x-d*.081*offset,y+.11*offset,h+.032),rr,rr,32)
        for a in (-1,1):
            px = x+.071*a
            for p,q,r in [((px,y+.134,.748),(x+.052*a,y+.376,1.188),.044),
                          ((x+.052*a,y+.376,1.188),(px,y+.171,1.501),.058)]:
                ram(b,"Hub",p,q,r,r*.75,12)
            cable = bezier([(px,y-.115,2.447),(px+.128*a,y-.25,1.963),
                            (px+.089*a,y-.018,1.522),(px+.039*a,y-.137,1.292),
                            (px+.129*a,y-.31,1.064),(px+.021*a,y-.369,.633),
                            (x+.238*a,y-.169,.492)],18)
            stroke(b,"Dark",cable,.013,9)
            for z,cy in ((.738,.149),(1.182,.373),(1.48,.188)):
                stroke(b,"Steel",[(x-.128,y+cy,z),(x+.128,y+cy,z)],.032,16)
        for a in (-1,1):
            ram(b,"Hub",(x-d*.075,y-.003,1.53),(x-d*1.078,y-.419+.511*a,2.833),.07,.127)
            ram(b,"Steel",(x-d*.07,y-.172+.177*a,2.833),(x-d*.037,y+.17*a,1.628),.068,.038)
        pts = [(AXLE-1.12,2.887),(AXLE+.144,2.832),(AXLE+.395,1.235),
               (AXLE-.366,1.208),(AXLE-.464,1.598),(AXLE-.514,1.627),
               (AXLE-1.041,1.682)]
        side_panel(b,"Fairing",x+d*.464,pts,.036)
        side_panel(b,"Rivet",x+d*.421,[(u+.041,v+.035) for u,v in pts],.046)
        for z,r in ((1.45,.03),(1.93,.04),(2.312,.05)):
            ram(b,"Hub",(x,y+.1,z),(x+d*.412,y-.093,z),r,r*1.6)
        finish(group,"main-oleo",b)
    nose = link(root,"nose-gear")
    spec = (.22352,.381,.1905,.328,8,4)
    y = 5.28-MID
    b = blank()
    for d in (-1,1):
        x = d*.25
        wheel(nose,(x,y,.328),d,False,spec,axle=.084)
        side_panel(b,"Porcelain",d*.336,[(4.444,1.85),(5.43,1.839),(5.471,1.412),
                                           (4.51,1.396)],.034)
        side_panel(b,"Wine",d*.354,[(5.289,1.829),(5.31,1.832),(5.347,1.419),
                                   (5.327,1.419)],.004)
        for s in (4.676,5.137):
            ram(b,"Hub",(d*.06,y+.071,1.713),(d*.324,s-MID,1.544),.021,.021,12)
        stroke(b,"Steel",[(d*.063,y+.015,.548),(d*.093,y+.27,.747),
                          (d*.073,y+.1,.979)],.032,16)
        path = bezier([(d*.088,y+.123,1.474),(d*.105,y+.333,1.22),
                       (d*.119,y+.132,.988),(d*.122,y+.22,.878),
                       (d*.126,y+.317,.642),(d*.084,y+.196,.435),(d*.139,y+.088,.333)],20)
        stroke(b,"Gasket",path,.0095,8)
        ram(b,"Hub",(d*.058,y+.04,1.112),(d*.166,y+.612,1.873),.048,.089,16)
        ram(b,"Steel",(d*.115,y+.112,.972),(d*.063,y-.136,1.261),.032,.048,12)
        for n in range(12):
            t = math.tau*n/12
            oval(b,"Titanium",(d*.133,y-.025+.078*cos(t),1.098+.083*sin(t)),(.008,.007,.007),8,4)
        for s in (4.573,4.758,4.972,5.178):
            stroke(b,"Rivet",[(d*.353,s-MID,1.802),(d*.357,s-MID,1.802)],.0082,8)
        for i in range(2):
            z = 1.202-.111*i
            ram(b,"Hub",(.036*d,y-.057,z),(.129*d,y-.16,z),.063,.053)
            ram(b,"Dark",(.129*d,y-.16,z),(.129*d,y-.216,z),.051,.052)
            oval(b,"Lamp",(.129*d,y-.212,z),(.042,.012,.042),16,8)
    ram(b,"Hub",(-.211,y,.328),(.211,y,.328),.084,.084,32)
    ram(b,"Chrome",(0,y,.367),(0,y,.863),.058,.058,28)
    ram(b,"Porcelain",(0,y,.735),(0,y+.067,1.872),.08,.119,32)
    for h,rr in ((.53,.083),(.76,.086),(.953,.112),(1.011,.116),
                 (1.125,.134),(1.343,.131),(1.721,.14)):
        z = max(0,h-.73)*.065+y
        ram(b,"Hub",(0,z,h-.03),(0,z,h+.03),rr,rr,24)
    stroke(b,"Titanium",[(-.169,y+.274,.747),(.169,y+.274,.747)],.022,16)
    finish(nose,"nose-oleo",b)

# Assembly: wing_fairings
def wing_fairings(root):
    group = link(root,"wing-body-junction")
    # Station, keel, seal at the fuselage, outside half width, standing
    # shoulder above the gear bay.
    loft = [
        (11.048,2.198,2.264,.951,.04),(11.174,2.01,2.483,1.318,.04),
        (11.428,1.87,2.658,1.584,.047),(12,1.727,2.957,1.85,.052),
        (12.741,1.591,3.237,2.006,.075),(13.4,1.537,3.362,2.139,.104),
        (14.65,1.487,3.483,2.233,.133),(15.66,1.477,3.512,2.345,.178),
        (16.82,1.48,3.491,2.333,.159),(18.31,1.501,3.328,2.25,.13),
        (19.323,1.539,3.183,2.19,.118),(20.12,1.594,3.171,2.146,.09),
        (20.994,1.718,3.252,2.08,.05),(21.578,1.849,3.112,1.951,.04),
        (22.001,1.963,2.989,1.815,.038),(22.386,2.144,2.81,1.645,.037),
        (22.59,2.34,2.604,1.554,.03),(22.638,2.451,2.51,1.45,.025),
    ]
    for d in (1,-1):
        hull = blank()
        rows = []
        edge = []
        for s in spacing(11.048,22.638,122):
            z,top,w,lip = profile(loft,s)
            u = abs(cabin(d,s,top)[0])
            h = top-z
            points = [(0,z),(.57*w,z),(.777*w,z+.022*h),(.854*w,z+.214*h),
                      (.955*w,z+.385*h),(w,z+.519*h),(w,z+.672*h),
                      (w,z+.874*h),(u+lip,top-.066*h),(u+.002,top),
                      (u-.042,top+.027*h),(u-.117,top+.035*h),(u-.186,top+.039*h)]
            rows.append([(d*x,s-MID,v) for x,v in bezier(points,19)])
            edge.append((d*(u+.007),s-MID,top))
        surface(hull,"Fairing",rows,False,d<0)
        stroke(hull,"Score",edge,.0072,8)
        for i in (21,53,67,88,93,99):
            stroke(hull,"Edge",rows[i][3:-10],.004)
        # Vent pair just below the rear cargo sill.
        for s in (20.717,21.11):
            q = rows[round((s-11.048)*122/11.59)][28]
            oval(hull,"Seam",q,(.041,.125,.105),25,11)
        finish(group,"belly-canoe",hull)
        # Three track fairings follow the undersurface and taper aft of
        # the flap. The exposed support rails continue into the fixed wing.
        for x,drift,y0,y1,w,h in [(5.04,.061,17.207,20.578,.191,.309),
                                  (8.431,.073,18.035,21.227,.184,.248),
                                  (12.069,.056,19.485,22.183,.162,.194)]:
            z = foil("wing",1,x,.708,-1)[2]
            r = blank()
            keys = [(0,.03,.009,.06),(.112,.642,.449,.027),(.484,1,.965,-.039),
                    (.743,.93,.82,-.027),(.852,.747,.642,-.004),
                    (.99,.124,.122,.034),(1,.015,.016,.036)]
            points = [(y0+t*(y1-y0),d*(x+(t-.5)*drift),z+dz,w*v,h*u) for t,v,u,dz in keys]
            axes = [o for o in scene.objects if o.get("part")=="flap-axis" and o.location.x*d>0]
            joint = next(o for o in axes if (abs(o.location.x)<4)==(x<6.8))
            aft = blank()
            for moving in (False,True):
                rows = []
                for v in spacing(0,1,42):
                    ring = []
                    for c,t in ring_angles(44):
                        u = x+w*c
                        split = 19.184 if x<6.8 else 18.812+.361*(u-7.1)
                        y = split+.017+v*(y1-split-.017) if moving else y0+v*(split-.014-y0)
                        cx,cz,a,b = profile(points,y)
                        ring.append((cx+d*a*c,y-MID,cz+b*t))
                    rows.append(ring)
                surface(aft if moving else r,"Pylon",rows,flip=d<0,caps=True)
            for fraction in (.239,.854):
                y = y0+fraction*(y1-y0)
                cx,cz,a,b = profile(points,y)
                stroke(r if fraction<.6 else aft,"Seam",[(cx+(a+.002)*u,y-MID,cz+(b+.002)*v) for u,v in ring_angles(52)],.005,7,True)
            for a in (-1,1):
                split = 19.184 if x<6.8 else 18.812+.361*(x-7.1)
                line = [(d*x+a*.054,y-MID,z+.04) for y in (y0+.057,split-.058)]
                stroke(r,"Titanium",line,.031,10)
            finish(group,"flap-track",r)
            attach(joint,"flap-canoe",aft)
        node = blank()
        sections = [(13.394,d*1.977,2.904,.095,.066),(13.579,d*2.031,2.888,.216,.139),
                    (13.894,d*2.208,2.956,.233,.172),(14.291,d*2.26,3.01,.213,.186),
                    (14.75,d*2.16,3.015,.231,.19)]
        pod(node,"Pylon",sections,44,30)
        oval(node,"Gasket",(d*2.127,13.657-MID,2.937),(.168,.209,.092),32,14)
        for j in range(2):
            p = Vector((d*(2.082+.093*j),13.444+.056*j-MID,2.951))
            v = Vector((d*.434,-.886,.035)).normalized()
            ram(node,"Silver",p,p+v*.02,.046,.047)
            ram(node,"Window",p+v*.017,p+v*.025,.042,.034)
            oval(node,"Lamp",p+v*.027,(.024,.023,.026),16,9)
        finish(group,"landing-light",node)


# Assembly: fuselage_fittings
def fuselage_fittings(root):
    group = link(root,"systems")
    b = blank()
    # The axis of each wiper follows the windscreen curve.
    for d in (1,-1):
        path = [skin(d,s,radians(t),.031) for s,t in
                [(1.107,63.8),(.988,72.6),(1.048,80.9),(1.196,82.8),(1.377,83.26)]]
        stroke(b,"Steel",path,.0155,9)
        stroke(b,"Ink",[skin(d,s,radians(83.1),.038) for s in spacing(1.064,1.589,20)],.015,9)
        oval(b,"Dark",path[0],(.037,.036,.034))
        for s,z,j in [(2.111,3.958,.052),(2.405,3.663,.043),(2.478,3.384,.044)]:
            q = Vector(cabin(d,s,z,.002))
            normal = Vector((d,-.26,.051)).normalized()
            ram(b,"Seam",q-normal*.028,q+normal*.019,j+.013,j+.013)
            ram(b,"Ink",q+normal*.014,q+normal*.03,j,j*.89)
            tip = q+normal*.109+Vector((0,-.099,0))
            ram(b,"Titanium",q+normal*.025,tip,.018,.0105,16)
            ram(b,"Silver",tip,tip+Vector((d*.008,-.097,.007)),.009,.004,16)
            for g in range(3):
                seam_line(b,d,"Wine",[(s+.11,z+.014-g*.024),(s+.241-.027*g,z+.014-g*.024)],.0037,.006,False,5)
        for s,z,r in [(2.78,3.97,.123),(2.65,3.08,.055),(6.32,3.354,.028),(7.06,2.35,.099)]:
            ring = [(s+r*c,z+r*v) for c,v in ring_angles(44)]
            seam_line(b,d,"Score",ring,.005)
            for c,v in ring_angles(8):
                oval(b,"Rivet",cabin(d,s+r*.864*c,z+r*.864*v,.005),(.005,.005,.005),8,5)
        for t in (-1.06,-.22,.714):
            stroke(b,"Edge",[skin(d,s,t,.003) for s in spacing(.208,nose_join(t)-.03,26)],.0054)
        for station in (8.09,9.02,9.79,24.732,26.049,27.988):
            oval(b,"Steel",cabin(d,station,3.617,.002),(.009,.025,.027),16,8)
        for x1,z1 in [(7.208,2.365),(9.069,3.517),(20.51,3.71),(28.8,3.58)]:
            seam_line(b,d,"Score",rounded(x1,z1,.221,.139,.028,.032),.0035)
    for s,length,h,up in [(10.492,.308,.326,1),(24.17,.306,.327,1),(28.346,.18,.148,1),
                          (9.45,.326,.17,-1),(22.512,.291,.324,-1),(30.59,.193,.195,-1)]:
        p = skin(1,s,up*pi/2)
        oval(b,"Fairing",p,(.106,.239,.059))
        rows = []
        for u in spacing(0,1,21):
            r = .04-.028*u
            rows.append([(r*c,p[1]+.264*u+length*(.5-.31*u)*v,p[2]+up*h*u) for c,v in ring_angles(26)])
        surface(b,"Porcelain",rows,flip=up>0,caps=True)
    for s,sense,mat in ((16.695,1,"NavRed"),(15.946,-1,"NavRed"),(4.6,1,"Pylon"),(7.61,1,"Porcelain")):
        z = fus(s)[2] if sense==1 else 1.48
        oval(b,"Edge",(0,s-MID,z),(.098,.155,.042))
        oval(b,mat,(0,s-MID,z+sense*.024),(.061,.101,.052))
    for x in (-.255,.255):
        stroke(b,"Edge",[(x,s-MID,fus(s)[2]-.015) for s in spacing(13.91,15.532,19)],.023)
    oval(b,"Fairing",(0,14.771-MID,5.968),(.457,.881,.072),48,16)
    finish(group,"sensors",b)
    ex = blank()
    rear_duct(ex,[(38.824,.199),(38.898,.223),(38.898,.189),(38.832,.186),
                  (38.42,.17),(38.43,.001)],["Steel","Edge","Hot","Dark","Mouth"],96)
    finish(group,"apu-exhaust",ex,(0,-MID,4.94))

# Assembly: door_furniture
def door_furniture(root):
    group = link(root,"exits")
    for d in (1,-1):
        for i,(s,z,w,h) in enumerate([(5.041,4.441,.904,1.922),(15.357,4.321,.542,1.092),
                                      (16.495,4.321,.542,1.092),(30.954,4.413,.926,1.872)]):
            b = blank()
            over = i in (1,2)
            r = .057 if over else .095
            # Irises, rain gutters and the darker paint just inside the cut.
            for extra,rr,tone,depth in [(.042,.004,"Score",.005),(.021,.004,"Ink",.007),
                                        (.001,.012 if over else .017,"Indigo",.009),
                                        (-.028,.0038,"Seam",.004)]:
                outline = rounded(s,z,w+extra,h+extra,r,r,8,30)
                seam_line(b,d,tone,outline,rr,depth,True,8)
            cs = [(s+a*w*.442,z+h*.5+.047-.008*a*a) for a in spacing(-1,1,13)]
            seam_line(b,d,"Edge",cs,.012,.013,False)
            seam_line(b,d,"Seam",cs,.004,.018,False)
            if not over:
                parts = [(-.557,-.006),(-.48,.035),(-.412,-.042),(.425,-.042),
                         (.481,.034),(.558,.005),(.543,-.093),(.48,-.121),
                         (-.478,-.121),(-.546,-.093)]
                line = [(s+x,z-h*.5+y) for x,y in parts]
                # A flush protective strip just under the boarding sill.
                for j in range(5):
                    u = s-.546+j*.218
                    bin_panel(b,d,"Steel",rounded(u+.109,z-h*.5-.052,.219,.104,.006,.006,4,6),.011)
                seam_line(b,d,"Dark",line,.009,.014)
            window_s = s if over else s+.221
            centre = 4.468 if over else 4.537
            for extra,mat,depth in [(.029,"Edge",.008),(.016,"Gasket",.012),(0,"Window",.016)]:
                width = (.19 if over else .118)+extra
                bin_panel(b,d,mat,rounded(window_s,centre,width,.259+extra,width*.41,.055,7,6),depth)
            seam_line(b,d,"Seam",rounded(s-.061,z-.103,.061,.191,.02,.018,7,5),.004,.006)
            seam_line(b,d,"Steel",[(s-.061,z-.141),(s-.061,z-.048)],.011,.011,False)
            if not over:
                for j in range(6):
                    cy = z+.099-j*.026
                    seam_line(b,d,"Wine" if j<2 else "Seam",[(s-.317,cy),(s-.215-.031*(j%2),cy)],.0037,.005,False,5)
                legend(b,"Wine",("body",d),"EXIT",d*s-.067,z+.374,.134,.041,.139)
                brush(b,"Wine",("body",d),[(s*d+.068,z-.089),(s*d+.068,z+.125)],.009,.006)
                for u in (-1,1):
                    brush(b,"Wine",("body",d),[(s*d+.068+u*.025,z+.093),(s*d+.068,z+.125)],.009,.006)
            bin_panel(b,d,"Wine",rounded(s+.114,z-.156,.067,.038,.006,.007),.008)
            finish(group,"overwing-exit" if over else "cabin-door",b)
        b = blank()
        path = rounded(3.02,5.31,.548,.269,.101,.043,10,8)
        seam_line(b,d,"Indigo",path,.018,.012)
        seam_line(b,d,"Steel",[(2.984,5.25),(3.056,5.25)],.011,.013,False)
        for j in range(3):
            seam_line(b,d,"Wine" if not j else "Seam",[(2.969,5.403-j*.029),(3.078,5.403-j*.029)],.004,.011,False)
        for x0 in (11.976,26.016):
            for u in (-1,1):
                for v in (-1,1):
                    x = x0+.246*u
                    z = 4.48+.526*v
                    seam_line(b,d,"Wine",[(x-.043*u,z),(x,z),(x,z-.061*v)],.009,.005,False,7)
        finish(group,"crew-hatch",b)
    for s,z in [(9.37,2.123),(22.78,2.221)]:
        b = blank()
        seam_line(b,-1,"Score",rounded(s,z+.755,1.85,1.51,.124,.103,10,25),.006,.004)
        for dz,mat in ((0,"Score"),(.021,"Porcelain")):
            seam_line(b,-1,mat,[(x,z+1.488+dz) for x in spacing(s-.767,s+.767,35)],.019,.018,False,9)
        for i in range(11):
            x = s-.73+.146*i
            seam_line(b,-1,"Steel",[(x,z+.026),(x+.071,z+.026)],.007,.011,False)
            if not i%5:
                seam_line(b,-1,"Seam",rounded(x,z+.418,.142,.199,.034,.031),.006)
        for i in range(2):
            for j in range(6):
                x = s+.647-.139*i
                v = z+.689+.014*j
                seam_line(b,-1,"Seam",[(x,v),(x+.099,v)],.003,.005,False)
        finish(group,"cargo-door",b)

# Assembly: china_eastern
def china_eastern(root):
    group = link(root,"china-eastern")
    for d in (1,-1):
        titles = blank()
        slot = ("body",d)
        name = "中國東方航空" if d==1 else "空航方東國中"
        eastern_name(titles,slot,name,7.472 if d==1 else -11.822,5.054,.725,.399,.048,.006)
        legend(titles,"Indigo",slot,"CHINA EASTERN",11.98 if d==1 else -17.476,5.083,5.496,.351,.198,.03)
        legend(titles,"Ink",slot,"B-919A",26.44 if d==1 else -29.063,4.982,2.623,.262,.121,.0)
        legend(titles,"Ink",slot,"COMAC",31.567 if d==1 else -33.89,4.922,1.146,.163,.167)
        c919_sign(titles,slot,32.978 if d==1 else -32.574,4.919,.863,.153,"Ink",.022,.007)
        nose_code(titles,d)
        legend(titles,"Ink",("plate",d,.355),"19A",4.668 if d==1 else -5.137,1.541,.452,.141,.131,0,.003)
        for x,z,s in [(4.055,4.536,.263),(5.83,5.292,.122)]:
            x *= d
            ring = [(x+s*cos(t),z+s*sin(t)) for t in spacing(radians(196),radians(394),51)]
            brush(titles,"Indigo",slot,ring,.0091,.006)
            for j,offset in enumerate((.21,0,-.21)):
                line = []
                for v in spacing(-1,1,47):
                    t = .67*v
                    u = .29*sin(pi*v)+offset
                    line.append((x+s*(.967*t-.253*u),z+s*(.967*u+.253*t)))
                brush(titles,"Indigo",slot,line,.014 if s>.2 else .007,.007)
            letters = typecase()
            for j,ch in enumerate("SKYTEAM"):
                angle = radians(178-j*17.05)
                for c in letters[ch].split():
                    arc = []
                    for i in range(0,len(c),2):
                        phase = angle+.145*(.5-int(c[i],16)/8)
                        r = .991-.151*int(c[i+1],16)/10
                        arc.append((x+s*r*cos(phase),z+s*r*sin(phase)))
                    brush(titles,"Indigo",slot,arc,.021*s,.008)
        finish(group,"airline-titles",titles)
        stamp = blank()
        sx = 6.815*d
        for k in (0,.051):
            path = rounded(sx,3.803,.528-k,.552-k,.064,.061,10,6)
            brush(stamp,"Wine",slot,path+[path[0]],.018 if k else .029,.007)
        for word,z in (("首全",3.827),("架球",3.593)):
            eastern_name(stamp,slot,word,sx-.208,z,.208,.18,.015,.008)
        for word,n,w,h in [("THE",3.984,.336,.072),("WORLD'S",3.866,.543,.064),
                            ("FIRST",3.718,.528,.083),("C919",3.55,.533,.096)]:
            x0 = sx+.417 if d==1 else sx-.417-w
            legend(stamp,"Wine",slot,word,x0,n,w,h,.138,.01)
        brush(stamp,"Wine",slot,[(sx+d*.353,3.54),(sx+d*.353,4.073)],.012)
        finish(group,"first-delivery-seal",stamp)
    for d in (1,-1):
        # Underwing titles and registration lie between the slats and the
        # flap pivot so that paint stays on the correct moving part.
        b = blank()
        if d>0:
            legend(b,"Ink",("under",d),"B-919A",-14.712,20.103,5.114,.691,.111,0)
        else:
            eastern_name(b,("under",d),"中國東方航空",9.507,20.121,.856,.654,.082,.007)
            legend(b,"Ink",("over",d),"B-919A",-14.622,20.142,5.114,.626,.127,0)
        finish(group,"wing-identity",b)


# Assembly: rudder_mark
def rudder_mark(root):
    hinge = next(obj for obj in scene.objects if obj.get("part")=="rudder-axis")
    fixed, moving, winglets = blank(),blank(),blank()
    for d in (-1,1):
        for shape,colour in swallow():
            for behind in (True,False):
                strips = [[]]
                for t in spacing(shape[0][0],shape[-1][0],144):
                    g,h = profile(shape,t)
                    z = 9.575-3.001*t
                    y0 = 33.635+3.654*g
                    y1 = 33.635+3.654*h
                    a,b = section("fin",z)[:2]
                    axis = a+section("fin",z)[-1]*(b-a)
                    if behind:
                        y0 = max(y0,axis+.009)
                        y1 = min(y1,b-.015)
                    else:
                        y1 = min(y1,axis-.009)
                    y0 = max(a+.016,y0)
                    if y1>y0:
                        strips[-1].append([foil("fin",d,z,chord("fin",z,y),1,.005) for y in spacing(y0,y1,18)])
                    elif strips[-1]:
                        strips.append([])
                for rows in strips:
                    if len(rows)<2:
                        continue
                    if behind:
                        surface(moving,colour,offset_path(rows,hinge.location),False,d<0)
                    else:
                        surface(fixed,colour,rows,False,d<0)
            for face in (1,-1):
                rows = []
                for t in spacing(shape[0][0],shape[-1][0],48):
                    g,h = profile(shape,t)
                    x = 17.74-t*.493
                    start = 22.641+.338*(1-t)
                    end = 23.263+.219*(1-t)
                    a,b = section("wing",x)[:2]
                    y0 = max(a+.021,start+(end-start)*g)
                    y1 = min(b-.025,start+(end-start)*h)
                    if y1>y0:
                        rows.append([foil("wing",d,x,chord("wing",x,y),face,face*.004) for y in spacing(y0,y1,8)])
                if rows:
                    surface(winglets,colour,rows,False,d*face>0)
    finish(root,"swallow",fixed)
    finish(hinge,"swallow-rudder",moving)
    finish(root,"winglet-titles",winglets)


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # B-919A. The radome has a softer, warmer return than the top-coated barrel.
    # Leave the bronze side panes and the blue front windscreen transparent.
    apply_finishes(root, [
        layer("Porcelain", "paint", .025, .264, .33, coat=(.62,.116), colour="e8ebef"),
        layer("Radome", "paint", .012, .393, .23, coat=(.24,.223), colour="e2e1dc"),
        layer("Fairing", "paint", .046, .343, .31, coat=(.37,.17), colour="d5dce2"),
        layer("Flap", "satin", .18, .432, .22, colour="bac4cd"),
        layer("Pylon", "paint", .095, .368, .39, coat=(.28,.19), colour="cfd5d9"),
        layer("Carmine Vermilion Indigo Sapphire Wine Ink", "paint", .018, .286, .25, coat=(.49,.132)),
        layer("Cockpit", "glass", .29, .075, coat=(.74,.048), colour="192d3a"),
        layer("Heat", "glass", .31, .097, coat=(.69,.067), colour="49342a"),
        layer("Window", "glass", .28, .107, coat=(.67,.074), colour="102233"),
        layer("Shade Sheer", "glass", .145, .168, coat=(.4,.13)),
        layer("Silver", "alloy", .96, .246, .36, colour="c5cbd2"),
        layer("Titanium", "alloy", .92, .355, .51, colour="99999b"),
        layer("Steel Rivet", "alloy", .87, .451, .48),
        layer("Chrome", "chrome", .985, .103),
        layer("Hot", "temper", .90, .398, .57, colour="a99a8d"),
        layer("Trail", "temper", .76, .561, .68, colour="706969"),
        layer("Carbon", "weave", .14, .435, .18, colour="353c44", pitch=.108),
        layer("Spinner", "paint", .11, .285, .19, coat=(.31,.12)),
        layer("Silence", "liner", .18, .745, .69),
        layer("Liner", "satin", .42, .594, .49, pitch=.84),
        layer("Hub", "satin", .23, .462, .32, colour="c9c6b9", pitch=.42),
        layer("Brake", "alloy", .63, .626, .66),
        layer("Rubber", "rubber", 0., .842, .67, colour="2d2c2c"),
        layer("Tread", "rubber", 0., .728, .76, colour="393737"),
        layer("Gasket Grease", "trim", .01, .74),
    ])
