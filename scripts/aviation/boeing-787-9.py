"""Boeing 787-9 ZB001. Boeing house colours on test aircraft N789EX.
Exterior in metres. Origin at the ground under mid-length. Positive X is
port, and longitudinal stations start at the point of the nose.
"""
from math import pi, tau, sin, cos, atan2, sqrt, radians
from mathutils import Vector

MID = 62.81/2
LENGTH = 61.994
GLASS_END = 3.63
BODY_ROWS = [(0,.015,13),(.015,.124,28),(.124,1.422,73),(1.422,3.636,203),
             (3.636,8.207,73),(8.207,13.75,55),(13.75,45.67,101),
             (45.67,51.28,60),(51.28,57.55,72),(57.55,60.406,39),(60.406,61.994,28)]
PRESSURE_JOINTS = [(4.162,.0034,"Score"),(7.543,.0045,"Edge"),(13.234,.0037,"Edge"),
                   (19.504,.0035,"Score"),(26.078,.0032,"Score"),(35.925,.0037,"Score"),
                   (43.865,.0039,"Edge"),(49.944,.0033,"Score"),(54.55,.004,"Score"),
                   (58.03,.004,"Seam"),(60.406,.0064,"Seam")]

PAINT = {
    "OceanPlate": ("123569",.083,.29,.377), "Midnight": ("081d46",.173,.256,.54), "Marine": ("123c76",.109,.227,.46),
    "Azul": ("1155a6",.129,.231,.48), "Ocean": ("0f3774",.141,.222,.51), "River": ("1068ac",.109,.249,.45),
    "Ice": ("21aae1",.135,.21,.464), "Snow": ("feffff",.15,.242,.333),
    "Lining": ("d9e6ef",.428,.294,.368), "Charcoal": ("404655",.482,.264,.198),
    "Signal": ("cd3143",.136,.291,.32), "Wine": ("932332",.121,.253,.213),
    "Pearl": ("f8fbfa",.17,.251,.44), "PearlBlue": ("7acdff",.21,.27,.45),
    "Ultramarine": ("137cc6",.127,.252,.372), "Brilliant": ("1a9cdd",.148,.242,.381),
    "Blaze": ("1593cf",.13,.246,.434), "Sky": ("1aa1e1",.134,.248,.419),
    "Aquatic": ("1680c6",.12,.251,.433), "Swell": ("1c94d1",.152,.24,.389),
    "Azure": ("0793e0",.104,.262,.42), "Slate": ("657999",.099,.275,.381),
    "Vapour": ("bcc9d2",.165,.27,.392), "InkBlue": ("0e1c4d",.109,.278,.33),
    "Porcelain": ("f4f5f6",.11,.247,.44), "Radome": ("eff0f1",.075,.269,.39),
    "Fairing": ("e9ecef",.105,.291,.365), "Pylon": ("e5e8eb",.13,.315,.33),
    "Belly": ("e1e6ec",.12,.31,.28), "Flap": ("d7dce2",.3,.33,.18),
    "Seam": ("697580",.31,.46), "Score": ("a0a7af",.25,.36),
    "Edge": ("bcc2c9",.52,.32), "Gasket": ("23272c",.06,.57),
    "Silver": ("c9cfd5",.815,.234), "Titanium": ("9ca2a8",.87,.28),
    "Steel": ("696e76",.79,.29), "Chrome": ("f7f7f7",.97,.125),
    "Rivet": ("8d949c",.7,.42), "Dark": ("181d24",.19,.51),
    "Saffron": ("dfb572",.48,.315,.31), "Ink": ("262934",.095,.308),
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
    # Beam, keel, crown and centre-line offset at each reference section.
    # The ground line in the preliminary drawing falls away towards the
    # tail. This table includes attitude and the final manual dimensions.
    return [(0,.001,3.398,3.402,0),(.002,.044,3.363,3.441,0),
            (.012,.109,3.31,3.509,.002),(.05,.225,3.218,3.621,.007),
            (.1,.318,3.14,3.732,.014),(.22,.467,3.013,3.922,.036),
            (.4,.628,2.876,4.153,.068),(.63,.794,2.743,4.402,.109),
            (.88,.947,2.63,4.645,.147),(1.12,1.08,2.539,4.86,.181),
            (1.48,1.259,2.43,5.168,.213),(1.86,1.427,2.336,5.493,.267),
            (2.21,1.565,2.264,5.791,.34),(2.48,1.662,2.215,6.02,.371),
            (2.7,1.74,2.178,6.178,.391),(3.15,1.885,2.113,6.441,.383),
            (3.6,2.016,2.057,6.645,.364),(4.25,2.187,1.99,6.891,.321),
            (5.1,2.387,1.924,7.144,.26),(6,2.564,1.871,7.353,.187),
            (7.15,2.734,1.833,7.547,.11),(8.2,2.831,1.824,7.668,.047),
            (9.6,2.877,1.839,7.77,.024),(11,2.884,1.859,7.814,.018),
            (13.43,2.885,1.892,7.849,.018),(16,2.885,1.927,7.884,.018),
            (18,2.885,1.955,7.909,.018),(29,2.885,2.094,8.048,.018),
            (41,2.885,2.244,8.2,.018),(43,2.885,2.266,8.222,.018),
            (45.54,2.884,2.294,8.25,.019),(46.7,2.851,2.375,8.252,.012),
            (48,2.733,2.584,8.228,-.016),(49.35,2.571,2.814,8.185,-.066),
            (50.4,2.432,3.004,8.143,-.107),(51.8,2.233,3.276,8.064,-.172),
            (53.4,1.902,3.607,7.923,-.199),(54.86,1.559,3.942,7.756,-.132),
            (56.1,1.347,4.252,7.587,-.041),(57.2,1.277,4.54,7.412,-.009),
            (58.63,1.014,4.947,7.152,.018),(59.84,.743,5.311,6.964,.015),
            (60.93,.487,5.653,6.706,.002),(61.4,.373,5.805,6.593,.002),
            (61.994,.23,5.997,6.456,.0)]


def fus(s):
    if "sections" not in workshop:
        workshop["sections"] = stations()
        workshop["samples"] = {}
    cache = workshop["samples"]
    if s not in cache:
        cache[s] = profile(workshop["sections"],s)
    return cache[s]


def nose_join(t):
    return 1.204-.119*sin(t)+.027*cos(t)**2


def section_point(x,z):
    a,b = 1.327,3.84
    for i in range(24):
        mid = .5*(a+b)
        if cabin(1,mid,z)[0]<x:
            a = mid
        else:
            b = mid
    return mid,math.degrees(theta_at(mid,z))


def glass_paths():
    # Four large screens with a rounded brow. The diamond-shaped outer
    # panes narrow towards the rear and tuck into the shell.
    a = [(.117,5.151),(.229,5.136),(.672,5.16),(.786,5.178),
         (.864,5.188),(.898,5.214),(.899,5.281),
         (.897,5.41),(.872,5.657),(.854,5.751),
         (.845,5.797),(.812,5.821),(.745,5.813),
         (.593,5.8),(.32,5.756),(.178,5.727),
         (.087,5.707),(.076,5.692),(.076,5.611),
         (.075,5.504),(.074,5.314),(.076,5.222),
         (.078,5.173),(.08,5.156),(.117,5.151)]
    b = [(.966,5.725),(.959,5.583),(.984,5.261),(1.054,5.211),
         (1.114,5.167),(1.339,5.145),(1.473,5.121),
         (1.517,5.113),(1.547,5.125),(1.564,5.166),
         (1.59,5.208),(1.628,5.266),(1.61,5.314),
         (1.582,5.392),(1.429,5.614),(1.364,5.706),
         (1.322,5.765),(1.278,5.778),(1.218,5.788),
         (1.16,5.801),(1.096,5.809),(1.03,5.812),
         (.984,5.814),(.967,5.779),(.966,5.725)]
    return [[section_point(x,z) for x,z in bezier(p,11)[:-1]] for p in (a,b)]


def edge_height(s):
    if "waterline" not in workshop:
        workshop["waterline"] = [
            (0,3.4),(.11,3.438),(.83,3.599),(2.739,3.95),(5.265,4.403),
            (7.867,4.725),(10.93,5.018),(14.13,5.213),(17.55,5.239),
            (20.31,5.141),(24.23,4.916),(28.925,4.584),(32.828,4.434),
            (36.122,4.472),(40.483,4.862),(44.816,5.335),(49.421,5.742),
            (53.432,6.131),(56.794,6.513),(59.748,6.659),(61.992,6.357)]
    return profile(workshop["waterline"],s)[0]


def blue_glaze(obj,key,low,high):
    # Tinted lower surfaces transition continuously from deep navy into
    # the blue of the swept cheatline. Colour is stored on the mesh.
    b = obj.data
    a,bright = pigment(low).diffuse_color[:3],pigment(high).diffuse_color[:3]
    colours = []
    for pt in b.vertices:
        x,y,z = pt.co
        if key=="Vapour":
            t = max(0,1-((y+MID-35.88)/10.72)**2)*max(0,min(.926,(7.207-z)*.643))
        elif key=="Azure":
            t = max(0,1-((y+MID-35.31)/13.725)**2)**1.35*max(0,min(.876,(z-3.05)*.49))
        else:
            t = body_fade(x,y,z)
        t = max(0,min(1,t))
        colours.extend([a[i]+(bright[i]-a[i])*t for i in range(3)]+[1.0])
    v = b.color_attributes.new(name="Coat",type="FLOAT_COLOR",domain="POINT")
    v.data.foreach_set("color",colours)
    m = pigment(key)
    nt = m.node_tree
    vertex = nt.nodes.new(type="ShaderNodeVertexColor")
    vertex.layer_name = "Coat"
    nt.links.new(vertex.outputs["Color"],nt.nodes.get("Principled BSDF").inputs["Base Color"])
    b.update()


def body_fade(x,y,z):
    s = y+MID
    d = edge_height(s)-z
    return (.23+.69*(1-max(0,min(1,d/2.806))))**1.925


def lifting_stations(k):
    # Leading and trailing stations, their vertical datums, half depth,
    # mean camber and edge thickness. Ground shape, raked tip unfolded.
    if k=="wing":
        return [
            (2.474,20.87,35.29,4.427,3.676,1.397,.215,.018,0),
            (3.37,22.154,33.726,4.528,3.818,1.235,.167,.018,0),
            (3.72,22.464,33.743,4.551,3.883,1.183,.172,.018,0),
            (4.85,23.248,33.8,4.638,4.125,1.04,.158,.018,0),
            (6.76,24.562,33.895,4.82,4.496,.862,.143,.018,0),
            (8.5,25.76,33.981,4.966,4.737,.763,.128,.018,0),
            (9.8,26.655,34.088,5.098,4.796,.683,.125,.017,0),
            (10.96,27.453,34.308,5.207,4.917,.605,.118,.017,0),
            (11.8,28.031,34.52,5.304,5.025,.577,.108,.017,0),
            (14.02,29.558,35.349,5.563,5.367,.49,.088,.017,0),
            (16.85,31.511,36.534,5.897,5.738,.423,.061,.016,0),
            (19.36,33.243,37.584,6.194,6.086,.348,.052,.016,0),
            (21.674,34.857,38.564,6.491,6.398,.299,.039,.016,0),
            (23.23,35.946,39.25,6.677,6.597,.272,.032,.015,0),
            (25.1,37.254,40.075,6.898,6.847,.223,.028,.014,0),
            (26.46,38.21,40.676,7.07,7.034,.194,.024,.013,0),
            (27.4,38.972,41.127,7.19,7.17,.176,.021,.012,0),
            (28.27,39.917,41.634,7.297,7.29,.138,.017,.011,0),
            (29,40.896,42.214,7.414,7.415,.11,.012,.01,0),
            (29.61,41.902,42.843,7.567,7.573,.085,.01,.009,0),
            (29.94,42.552,43.23,7.694,7.689,.068,.008,.009,0),
            (30,42.75,43.341,7.723,7.713,.067,.007,.008,0),
            (30.04,42.985,43.346,7.732,7.729,.053,.005,.008,0),
            (30.06,43.209,43.344,7.735,7.735,.031,.003,.008,0)]
    if k=="tail":
        return [
            (.83,53.407,59.602,5.587,5.749,.728,.011,.013,0),
            (2.01,54.419,59.787,5.702,5.887,.593,.009,.013,0),
            (3.94,56.116,60.49,5.995,6.165,.459,.009,.012,0),
            (5.91,57.789,61.213,6.336,6.488,.332,.008,.012,0),
            (7.84,59.424,61.921,6.677,6.831,.266,.007,.011,0),
            (8.833,60.264,62.308,6.854,7.013,.227,.006,.011,0),
            (9.185,60.565,62.462,6.923,7.082,.207,.006,.01,0),
            (9.422,60.795,62.57,6.971,7.134,.176,.006,.01,0),
            (9.631,61.111,62.669,7.04,7.182,.147,.005,.01,0),
            (9.849,62.006,62.775,7.177,7.231,.09,.003,.008,0),
            (9.88,62.356,62.79,7.205,7.242,.067,.002,.008,0),
            (9.905,62.697,62.81,7.234,7.249,.026,.001,.007,0)]
    return [
        (6.87,48.302,57.973,0,0,.859,0,.028,0),
        (7.9,49.367,58.375,0,0,.849,0,.027,0),
        (8.12,49.675,58.463,0,0,.834,0,.026,0),
        (8.4,50.379,58.571,0,0,.793,0,.026,0),
        (8.7,51.089,58.686,0,0,.736,0,.025,0),
        (9.1,51.707,58.839,0,0,.698,0,.025,0),
        (10.3,53.033,59.3,0,0,.637,0,.021,0),
        (11.95,54.65,59.933,0,0,.56,0,.018,0),
        (13.91,56.571,60.685,0,0,.462,0,.015,0),
        (14.82,57.462,61.04,0,0,.409,0,.014,0),
        (15.83,58.455,61.452,0,0,.355,0,.013,0),
        (16.511,59.232,61.749,0,0,.311,0,.012,0),
        (16.77,59.884,61.869,0,0,.274,0,.012,0),
        (16.974,61.37,61.967,0,0,.185,0,.01,0),
        (17.02,61.795,61.991,0,0,.091,0,.009,0)]


def hinge_station(k,x,record):
    a,b = record[:2]
    if k=="tail":
        h = 56.979+.525*x
    elif k=="fin":
        h = 51.232+.581*x
    elif x<9.827:
        h = 31.343+.083*x
    elif x<12:
        h = 31.697+.181*(x-9)
    elif x<21.65:
        h = 33.139+.479*(x-12)
    else:
        h = 37.601+.532*(x-21.65)
    return [*record[:-1],max(.315,min(.966,(h-a)/(b-a)))]


def cowl_point(u,t,off=0):
    # Local axis origin aft of the upper lip by 103 mm. The cowl descends
    # into the fan duct before the flow separates at the chevrons.
    if "cowl" not in workshop:
        workshop["cowl"] = [
            (0,1.581,1.612,-.103,-.021),(.007,1.606,1.642,-.103,-.021),
            (.034,1.641,1.667,-.102,-.02),(.098,1.689,1.72,-.101,-.018),
            (.26,1.754,1.788,-.094,-.015),(.51,1.797,1.843,-.086,-.012),
            (.943,1.851,1.882,-.065,-.008),(1.413,1.885,1.914,-.037,-.005),
            (1.937,1.905,1.933,-.002,-.001),(2.316,1.901,1.934,0,.002),
            (2.838,1.87,1.898,.008,.009),(3.402,1.805,1.836,.012,.013),
            (4.15,1.711,1.737,.018,.014),(4.987,1.598,1.613,.021,.016),
            (5.327,1.544,1.566,.025,.017),(5.64,1.477,1.514,.029,.019)]
        workshop["cowls"] = {}
    if u not in workshop["cowls"]:
        workshop["cowls"][u] = profile(workshop["cowl"],u)
    w,h,rake,centre = workshop["cowls"][u]
    return ((w+off)*cos(t),u+rake*sin(t),centre+(h+off)*sin(t))


def nacelle():
    # The final chevron transition uses a curved trough between each
    # pair of petals. The inner bore, outer skins and end lips share a loop.
    b = blank()
    n = 320
    circle = ring_angles(n)
    rows,names = [],[]
    for u,r,rake,m in [(5.01,1.468,.019,"Steel"),(4.67,1.459,.013,"Steel"),
                        (4.255,1.449,0,"Liner"),(3.81,1.434,0,"Silence"),
                        (3.13,1.432,0,"Steel"),(2.734,1.431,0,"Liner"),
                        (2.116,1.435,0,"Steel"),(1.526,1.439,0,"Silence"),
                        (1.47,1.432,0,"Steel"),(1.22,1.424,0,"Liner"),
                        (.89,1.419,-.044,"Silence"),(.648,1.414,-.066,"Liner"),
                        (.496,1.415,-.088,"Steel"),(.481,1.415,-.088,"Silver"),
                        (.33,1.428,-.096,"Silver"),(.21,1.452,-.099,"Silver"),
                        (.096,1.497,-.103,"Silver"),(.041,1.537,-.103,"Silver"),
                        (.009,1.573,-.103,"Silver")]:
        rows.append([(x*r,u+rake*z,z*r-.021*max(0,1-u)) for x,z in circle])
        names.append(m)
    grid = spacing(0,.072,9)[:-1]+spacing(.072,.566,17)[:-1]+spacing(.566,5.01,67)
    for u in grid:
        rows.append([cowl_point(u,j*tau/n) for j in range(n)])
        names.append("Silver" if u<.548 else "Porcelain")
    # Extend the bypass cowl into the scalloped trailing edge.
    for t in spacing(0,1,13)[1:]:
        row = []
        for i in range(n):
            a = tau*i/n
            tooth = 1-abs(sin(10*a))**1.538
            u = 5.01+(.342+.298*tooth)*t
            row.append(cowl_point(u,a,-.048*t*t*tooth))
        rows.append(row)
        names.append("Porcelain" if t<1 else "Titanium")
    for scale,m in ((1,"Trail"),(.812,"Hot"),(.402,"Steel"),(.069,"Steel")):
        row = []
        for i,(c,z) in enumerate(circle):
            tooth = 1-abs(sin(10*tau*i/n))**1.538
            x,y,h = cowl_point(5.01+(.342+.298*tooth)*scale,tau*i/n,-.048*scale*scale*tooth-.024)
            x0 = c*1.468
            y0 = 5.01+.019*z
            h0 = z*1.468
            row.append((x0+scale*(x-x0),y0+scale*(y-y0),h0+scale*(h-h0)))
        rows.append(row)
        names.append(m)
    surface(b,"Porcelain",rows+[rows[0]])
    for j,material in enumerate(names):
        b[2][j*n:(j+1)*n] = [material]*n
    return b


def trent_core():
    b = blank()
    rear_duct(b,[(2.489,.476),(2.655,.623),(3.013,.861),(3.881,1.047),
                 (4.333,1.053),(4.624,1.031),(5.604,.871),(5.681,.854),
                 (6.127,.715),(6.183,.697),(6.191,.663),(6.125,.656),
                 (5.894,.675),(5.571,.716),(5.192,.756),(5.034,.641)],
              ["Dark","Silence","Liner","Liner","Carbon","Trail","Hot",
               "Titanium","Amber","Steel","Trail","Hot","Trail","Dark","Mouth"],156)
    turn(b,"Dark",[(2.411,.001),(2.417,.587),(2.467,.617)],104,True)
    # Exposed tail plug tapers below the aft pylon and terminates in
    # a small rolled orifice.
    rear_duct(b,[(4.9,.12),(5.13,.459),(5.819,.531),(6.09,.522),(6.184,.485),
                 (6.514,.386),(7.072,.222),(7.544,.086),(7.642,.05),
                 (7.661,.039),(7.656,.028),(7.544,.028),(7.507,.006)],
              ["Mouth","Dark","Trail","Hot","Trail","Hot","Trail",
               "Steel","Titanium","Hot","Mouth","Mouth"],144)
    for y,r in ((4.629,1.034),(5.602,.872),(6.127,.715),(6.186,.487),(7.073,.223)):
        turn(b,"Rivet",[(y-.008,r),(y,r+.005),(y+.006,r-.002)],112)
    # Shallow reinforcement corrugations around the turbine exhaust.
    for x,z in ring_angles(48):
        p = Vector((x*.78,5.932,z*.78))
        q = Vector((x*.72,6.102,z*.72))
        ram(b,"Steel",p,q,.008,.007,8)
    return b


def chevron_panels(d):
    b = blank()
    # Longitudinal panel rails, latch seams and split fan cowl.
    for u,r,key in ((.559,.008,"Steel"),(.585,.005,"Edge"),(1.062,.005,"Edge"),
                    (2.989,.008,"Seam"),(3.034,.005,"Score"),(4.921,.004,"Score")):
        stroke(b,key,[cowl_point(u,t,.002) for t in spacing(0,tau,168)[:-1]],r,8,True)
    for a in (1.218,1.946,4.617,4.805):
        stroke(b,"Score",[cowl_point(u,a,.003) for u in spacing(.59,5.33,59)],.007,8)
    for j in range(8):
        y = .876+j*.303
        q = Vector(cowl_point(y,-pi*.5,.009))
        for x in (-.093,.093):
            oval(b,"Steel",q+Vector((x,0,-.003)),(.036,.071,.009),16,8)
        stroke(b,"Titanium",[q+Vector((x,0,-.006)) for x in (-.102,.102)],.022,9)
    for side in (1,-1):
        # Access covers and the polished strip closing the bottom of the inlet.
        for x,t,w,h in [(1.089,-.789,.196,.255),(2.717,-.541,.16,.281),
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
                   for y in spacing(1.029,1.23-.014*i,7)],.0045,6)
    # Inner strake, overhanging the upper inboard lip.
    rows = []
    for y in spacing(1.341,3.142,38):
        t = (y-1.341)/1.801
        p = cowl_point(y,pi-.359 if d>0 else .359,-.019)
        w = .013+.307*max(0,sin(pi*t))**.645
        rows.append([(p[0]-d*w*(1+c)*.52,p[1]+.31*w*c,p[2]+.039*z+.07*w*c)
                     for c,z in ring_angles(20)])
    surface(b,"Fairing",rows,flip=d>0,caps=True)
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
    # Forward fillet, air-conditioning bay and main wheel doors, then
    # a shallow reflex to the keel ahead of the aft cargo opening.
    if "blister" not in workshop:
        workshop["blister"] = [(18.531,.172,2.143,2.631,1.01),
            (19.2,1.062,2.007,2.986,1.186),(19.858,1.89,1.942,3.268,1.201),
            (20.974,2.468,1.886,3.383,1.302),(22.153,2.853,1.854,3.447,1.33),
            (23.961,3.072,1.867,3.517,1.482),(26.883,3.146,1.905,3.566,1.809),
            (29.786,3.178,1.939,3.654,1.909),(32.323,3.165,1.971,3.622,1.859),
            (34.16,2.961,2.01,3.513,1.651),(35.997,2.514,2.129,3.416,1.458),
            (36.983,2.104,2.253,3.338,1.329),(37.899,1.474,2.497,3.149,1.243),
            (38.332,.918,2.692,3.051,1.2),(38.531,.41,2.836,2.991,1.144)]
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


def swept_paths():
    # Block strokes of the factory wordmark, before the common lean.
    # Each row is (height, left edge, right edge) in the drawing frame.
    return {
        "B": [[(0,0,.347),(1,0,.347)],
              [(0,.346,.866),(.027,.346,.944),(.089,.346,.997),(.207,.346,1.009)],
              [(.208,.679,1.009),(.353,.679,1.009),(.452,.641,.977),(.5,.637,.87)],
              [(.405,.346,.846),(.503,.346,.886),(.592,.346,.838)],
              [(.5,.644,.87),(.547,.679,.979),(.633,.679,1.009),(.792,.679,1.009)],
              [(.791,.346,1.009),(.909,.346,.997),(.981,.346,.929),(1,.346,.858)]],
        "O": [[(0,.135,.862),(.016,.079,.927),(.046,.041,.967),(.09,.013,.989),(.165,0,1),(.217,0,1)],
              [(.217,0,.332),(.243,0,.308),(.76,0,.308),(.787,0,.332)],
              [(.217,.671,1),(.243,.692,1),(.76,.692,1),(.787,.671,1)],
              [(.787,0,1),(.838,0,1),(.911,.013,.989),(.954,.041,.967),(.986,.079,.927),(1,.135,.862)]],
        "E": [[(0,0,.324),(1,0,.324)],[(0,.324,.938),(.231,.324,.938)],
              [(.398,.324,.789),(.611,.324,.789)],[(.781,.324,.938),(1,.324,.938)]],
        "I": [[(0,0,.341),(1,0,.341)]],
        "N": [[(0,0,.317),(1,0,.317)],[(0,.683,1),(1,.683,1)],
              [(0,.633,.814),(1,.193,.366)]],
        "G": [[(0,.14,.841),(.026,.079,.949),(.094,.013,.993),(.206,0,1)],
              [(.205,0,.342),(.251,0,.318),(.743,0,.318),(.793,0,.351)],
              [(.205,.649,1),(.245,.679,1),(.451,.679,1)],
              [(.386,.451,1),(.551,.451,1)],
              [(.793,0,1),(.934,.018,.987),(.981,.073,.921),(1,.166,.832)],
              [(.671,.681,1),(.756,.681,1),(.794,.637,1)]],
        "7": [[(.738,.001,.854),(.771,.001,.884),(.831,.001,.99),(1,.001,1)],
              [(0,.141,.534),(.164,.166,.562),(.313,.22,.624),(.445,.293,.721),
               (.641,.455,.855),(.736,.531,.92),(.823,.57,.976)]],
        "8": [[(0,.144,.856),(.021,.069,.931),(.083,.016,.984),(.21,0,1)],
              [(.209,0,.396),(.245,0,.37),(.356,0,.37),(.394,.018,.401),(.5,.13,.449)],
              [(.209,.604,1),(.245,.63,1),(.356,.63,1),(.394,.599,.982),(.5,.551,.87)],
              [(.397,.167,.833),(.485,.123,.877),(.599,.169,.831)],
              [(.484,.14,.45),(.607,.018,.401),(.638,0,.371),(.767,0,.371),(.791,0,.399)],
              [(.484,.55,.86),(.607,.599,.982),(.638,.629,1),(.767,.629,1),(.791,.601,1)],
              [(.79,0,1),(.917,.016,.984),(.973,.071,.929),(1,.145,.855)]],
        "9": [[(0,.163,.827),(.034,.056,.962),(.116,.005,.997),(.257,0,1)],
              [(.256,.634,1),(.307,.669,1),(.787,.669,1)],
              [(.38,.22,.69),(.408,.086,.69),(.504,0,.69),(.611,0,.69)],
              [(.609,0,.383),(.637,0,.333),(.753,0,.333),(.803,0,.362)],
              [(.787,0,1),(.9,.014,.986),(.976,.073,.924),(1,.147,.838)]],
        "-": [[(.342,0,.557),(.591,0,.557)]]
    }


def angled_word(letters,base,z,width,h,lean,curvature=0):
    result = []
    paths = swept_paths()
    guides = [.341 if c=="I" else .557 if c=="-" else .938 if c=="E" else 1.0 for c in letters]
    unit = (width-lean*h)/(sum(guides)+.137*(len(letters)-1))
    offset = base
    for c,space in zip(letters,guides):
        for strip in paths[c]:
            rows = []
            for j,(a,left,right) in enumerate(strip):
                if j:
                    steps = 1+int((a-level)*h/.044)
                    for f in spacing(0,1,steps)[1:]:
                        t = level+(a-level)*f
                        l = start+f*(left-start)
                        r = stop+f*(right-stop)
                        row = []
                        for u in spacing(l,r,11):
                            x = offset+u*unit+t*lean*h
                            row.append((x,z+t*h+curvature*(x-base)))
                        rows.append(row)
                else:
                    rows.append([(offset+u*unit+a*lean*h,z+a*h+curvature*(offset-base+u*unit+a*lean*h))
                                 for u in spacing(left,right,11)])
                level,start,stop = a,left,right
            result.append(rows)
        offset += unit*(space+.137)
    return result


def orbit(b,d,x,z,w):
    slot = ("body",d)
    # Ring, orbital arc and tapered aircraft silhouette.
    brush(b,"Snow",slot,[(x+w*.467*cos(t),z+w*.469*sin(t)) for t in spacing(-.415,tau-.655,83)],.049*w,.009)
    center = bezier([(.458,.626),(.221,.5),(-.651,-.27),(-.409,-.674),
                     (-.339,-.799),(-.051,-.718),(.133,-.586)],48)
    rows = []
    for i,(u,v) in enumerate(center):
        p,q = center[max(0,i-1)],center[min(len(center)-1,i+1)]
        normal = Vector((q[1]-p[1],p[0]-q[0])).normalized()
        f = i/(len(center)-1)
        r = w*(.003+.051*sin(pi*f)**1.3)
        rows.append([cabin(d,d*(x+u*w+a*r*normal.x),z+v*w+a*r*normal.y,.012) for a in (-1,1)])
    surface(b,"Snow",rows,False,True)
    for p,u,v in [((.239,.019),(.619,-.192),(.551,-.282)),
                  ((.609,-.196),(.553,-.278),(1.128,-.307))]:
        rows = []
        for f in spacing(.004,1,16):
            a = [p[j]+f*(u[j]-p[j]) for j in (0,1)]
            t = [p[j]+f*(v[j]-p[j]) for j in (0,1)]
            rows.append([cabin(d,d*(x+w*(a[0]+k*(t[0]-a[0]))),z+w*(a[1]+k*(t[1]-a[1])),.016)
                         for k in spacing(0,1,15)])
        surface(b,"Snow",rows,False,(u[0]-p[0])*(v[1]-p[1])<(u[1]-p[1])*(v[0]-p[0]))


def stripe(s,z,i,upper):
    # Fade each feather to a hairline. Clip both boundaries to the
    # house-colour seam without projecting the strips through windows.
    u = (s-27.5)/22.0
    t = max(0,min(1,u))
    k = z+.196*t*t
    if upper:
        edge = edge_height(s)+.086
        h = .062*(.31+.69*max(0,sin(pi*t)))
        return (max(edge,k-h),max(edge+.0002,k+h))
    h = .063*(1-.049*i)*max(.005,1-max(0,(s-44)/5.7))
    edge = edge_height(s)-.018
    return (min(edge-.0002,k-h),min(edge,k+h))


def badge(d):
    # Draw the silver twin initial shield in a local tangent plane, then
    # map it over the double curvature of the inlet cowl.
    b = blank()
    slot = ("plate",d,0)
    for scale,material,h in [(1,"Steel",.005),(.937,"Lining",.008),(.884,"InkBlue",.011),(.828,"InkBlue",.012)]:
        path = rounded(0,0,.349*scale,.615*scale,.047*scale,.056*scale,9,6)
        centre = []
        for f in spacing(.01,1,11):
            centre.append([(d*h,d*u*f-MID,z*f) for u,z in path])
        surface(b,material,centre)
        fan_cap(b,material,centre[0])
    for z in (.176,-.176):
        for i in range(7):
            h = z+.011*i*(1 if z>0 else -1)
            brush(b,"Silver",slot,[(-.141,h),(.141,h)],.013,.0131)
    for sign in (1,-1):
        u = .034*sign
        z = -.031*sign
        shade = "Snow" if sign==-1 else "Cloud"
        paths = [[(-.065,-.113),(-.065,.112)],
                 [(-.086,-.119),(-.046,-.119)],[(-.086,.114),(.004,.114)],
                 bezier([(.004,.114),(.116,.114),(.087,-.004),(-.004,-.006)],21),
                 [(-.004,-.006),(-.06,-.006)],
                 bezier([(.006,-.005),(.061,-.029),(.056,-.067),(.08,-.114)],16)]
        for j,path in enumerate(paths):
            brush(b,shade,slot,[(u+x,z+y) for x,y in path],.023 if not j else .0146,.019+.002*sign)
    legend(b,"InkBlue",slot,"ROLLS",-.126,.185,.252,.041,.135,0,.016)
    legend(b,"InkBlue",slot,"ROYCE",-.126,-.228,.252,.041,.135,0,.016)
    for i,(h,u,z) in enumerate(b[0]):
        s = 1.611+u+MID
        a = math.asin((z+.029)/1.916)
        b[0][i] = cowl_point(s,a if d>0 else pi-a,d*h)
    return b


def wave_start(s):
    return edge_height(s)+.278+.031*max(0,s-49)


def wave_peak(s):
    if "ribbon-crest" not in workshop:
        workshop["ribbon-crest"] = [
            (48.426,5.941),(49.223,6.479),(50.193,7.348),(50.786,7.858),
            (51.072,8.402),(52.339,9.16),(53.416,9.432),
            (54.51,9.267),(55.835,8.289),(57.142,7.432),(58.415,7.013)]
    return profile(workshop["ribbon-crest"],s)[0]


def stamp_limits(pt):
    s,z = pt
    a,b,_,_,_,_,_,u = section("fin",z)
    hinge = a+(b-a)*u
    return (fus(s)[2]-z-.0009,z-6.898,s-a-.027,b-s-.014,hinge-s-.014,
            s-hinge-.015,8.924-z,z-8.924,16.562-z,z-16.562,z-8.974,16.508-z,
            s-48.409,58.351-s,z-wave_start(s),wave_peak(s)-z)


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


def paint_cell(b,cache,d,body,poly,mat,depth):
    indices = []
    for s,z in poly:
        key = (d,body,s,z,depth)
        if key not in cache:
            p = cabin(d,s,z,depth) if body else foil("fin",d,z,chord("fin",z,s),1,depth)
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


def stamp(bank,d,rows,mat,depth,wrap=False):
    bins,caches,boundaries = bank
    for j,row in enumerate(rows):
        for p in row:
            if p not in boundaries:
                boundaries[p] = stamp_limits(p)
        if not j:
            continue
        previous = rows[j-1]
        for k in range(len(row)-1):
            corners = (previous[k],row[k],row[k+1],previous[k+1])
            heights = [p[1] for p in corners]
            lo,hi = min(heights),max(heights)
            parts = []
            if wrap and lo<8.294:
                parts.append((0,(0,12,13,14,15)))
            if hi>6.9:
                if lo<8.924:
                    parts.append((1,(1,6,2,3)))
                if lo<16.562 and hi>8.924:
                    parts.append((1,(7,8,2,4)))
                    parts.append((2,(10,11,3,5)))
                if hi>16.562:
                    parts.append((1,(9,2,3)))
            for target,cut in parts:
                cell = clip_cell(corners,boundaries,cut)
                if cell:
                    paint_cell(bins[target],caches[target],d,not target,cell,mat,depth)


def apply_paint(root,bank,label):
    axis = [obj for obj in scene.objects if obj.get("part")=="rudder-axis"][0]
    for index,v in enumerate(bank[0]):
        if not v[1]:
            continue
        if index==2:
            attach(axis,"rudder-"+label,v)
        else:
            finish(root,("tailcone-" if index==0 else "fin-")+label,v)


def lacework(bank,d):
    # Slanted lozenges repeat up the stabiliser. Draw the half cells at
    # the seam on both surfaces to preserve the pattern on the hinge.
    for i in range(35):
        for j in range(22):
            x = 48.445+.587*i-.261*j
            z = 5.919+.512*j+.027*(i%2)
            if x<48.1 or x>62.4 or z>17.02:
                continue
            rows = []
            for u in spacing(-.993,.993,12):
                r = .129*max(0,1-u*u)**.673
                rows.append([(x+.317*u+.492*v,z-.254*u+v) for v in spacing(-r,r,3)])
            material = "Swell" if (i+3*j)%4 else "Blaze"
            stamp(bank,d,rows,material,.0057,True)


def tail_nine(bank,d):
    # Off-centre bowl and tapering lower descender. Deliberately shift
    # the right-hand numeral aft to suit the reversed fin sweep.
    x0 = 56.954 if d==1 else 57.632
    z0 = 12.339
    rows = []
    for t in spacing(0,tau,171):
        row = []
        for v in spacing(0,1,16):
            x = x0+d*((1.423+1.137*v)*cos(t)+.023*v)
            z = z0+(1.392+.917*v)*sin(t)+v*.057
            row.append((x,z))
        rows.append(row)
    stamp(bank,d,rows,"Lining",.0096)
    a = bezier([(2.573,.262),(2.571,-.761),(2.902,-3.421),(1.49,-4.174),
                (.381,-4.807),(-1.337,-4.599),(-2.397,-3.314)],58)
    b = bezier([(1.425,.134),(1.48,-.804),(1.408,-2.634),(.628,-3.157),
                (-.127,-3.771),(-1.331,-3.528),(-2.397,-3.314)],58)
    rows = []
    for p,q in zip(a,b):
        rows.append([(x0+d*(p[0]+t*(q[0]-p[0])),z0+p[1]+t*(q[1]-p[1])) for t in spacing(0,1,23)])
    stamp(bank,d,rows,"Lining",.0098)
    # Broad white numerals cross the stationary fin, with a blue shadow.
    for m,dx,dy,h in [("Marine",.043,-.054,.014),("Snow",0,0,.018)]:
        for strip in angled_word("787",d*55.476-2.729+dx,8.054+dy,5.458,1.149,.73):
            stamp(bank,d,[[(d*x,z) for x,z in row] for row in strip],m,h)


# Assembly: airframe
def airframe(root):
    shell = link(root,"section-41")
    paths = glass_paths()
    # Each row is split at the curve of the two-colour boundary. This
    # gives a clean seam even very close to the nose, without a decal.
    stations_list = []
    for a,b,n in BODY_ROWS:
        stations_list += spacing(a,b,n)[:-1]
    stations_list.append(LENGTH)
    hull = blank()
    rim = blank()
    for d in (1,-1):
        base = len(hull[0])
        for j,s in enumerate(stations_list):
            h = edge_height(s)
            t = theta_at(s,h)
            u = theta_at(s,h+max(.00008,min(.061,.038*sqrt(s))))
            angles = spacing(-pi/2,t,89)[:-1]+spacing(t,u,3)[:-1]+spacing(u,pi/2,99)
            hull[0].extend(skin(d,s,k) for k in angles)
            if not j:
                continue
            mid = .5*(s+stations_list[j-1])
            holes = []
            if mid<GLASS_END:
                for path in paths:
                    cut = band_cut(path,mid)
                    if len(cut)==2:
                        holes.append(cut)
            w = len(angles)
            idx = base+(j-1)*w
            for i in range(w-1):
                k = (angles[i]+angles[i+1])*.5
                if holes and any(a<=k<=b for a,b in holes):
                    continue
                p = idx+i
                hull[1].append((p,p+w,p+w+1,p+1) if d==1 else (p,p+1,p+w+1,p+w))
                key = "Ocean" if i<89 else "Lining" if i<92 else "Radome" if mid<nose_join(k) else "Porcelain"
                hull[2].append("Titanium" if mid>60.406 else key)
    obj = finish(shell,"fuselage",hull)
    blue_glaze(obj,"Ocean","Midnight","Azul")
    canopy(shell,paths)
    for s,rad,style in PRESSURE_JOINTS:
        ring = [skin(1,s,t,.001) for t in spacing(0,tau,261)[:-1]]
        stroke(rim,style,ring,rad,8,True)
    path = [skin(1,nose_join(t),t,.002) for t in spacing(0,tau,272)[:-1]]
    stroke(rim,"Seam",path,.0048,9,True)
    finish(shell,"assembly-joins",rim)

# Assembly: window_belt
def window_belt(root):
    # Tall Dreamliner window units use a 24-inch frame pitch. The
    # forward-most unit was covered in red during the flight test campaign.
    group = link(root,"passenger-deck")
    for d in (1,-1):
        for s0,n in ((8.259,15),(19.858,24),(36.926,4),(39.333,10),(46.09,4)):
            for i in range(n):
                s = s0+(.646 if s0>46 else .6096)*i
                z = 5.563+(s-8.259)*.01262
                state = "Window" if (i+int(s0))%11 else "Sheer"
                if i==0 and s0<9:
                    state = "Signal"
                if s0>46 and i==3:
                    state = "Shade"
                b = blank()
                rows = []
                shape = [(.155,.251,-.004),(.152,.249,.003),(.151,.247,.008),
                         (.143,.243,.013),(.137,.236,.015),(.132,.229,.013),
                         (.128,.224,.009),(.126,.218,.007),(.125,.217,.008)]
                for x,h,depth in shape:
                    path = rounded(s,z,x*2,h*2,x*.89,h*.55,10,4)
                    rows.append([cabin(d,a,w,depth) for a,w in path])
                surface(b,"Edge",rows[:4],flip=d>0)
                surface(b,"Mullion",rows[3:5],flip=d>0)
                surface(b,"Gasket",rows[4:9],flip=d>0)
                for f in (.86,.7,.52,.27,.09):
                    path = rounded(s,z,.25*f,.434*f,.112*f,.119*f,10,4)
                    rows.append([cabin(d,a,w,.008+.006*(1-f*f)) for a,w in path])
                surface(b,state,rows[8:],flip=d>0)
                fan_cap(b,state,rows[-1],d<0)
                finish(group,"cabin-pane",b)

# Assembly: doors
def doors(root):
    for d in (1,-1):
        for i,(s,z) in enumerate(((6.30,4.41),(18.36,4.577),(35.43,4.794),(49.66,4.955))):
            b = blank()
            for inset,m,r in ((.053,"Mullion",.009),(.012,"Score",.013),(0,"Seam",.008)):
                outline = rounded(s,z+.94,1.067+inset,1.88+inset,.118,.119,10,11)
                seam_line(b,d,m,outline,r,.012)
            for h,w in ((z+.032,.434),(z+.054,.4),(z+1.844,.41)):
                seam_line(b,d,"Lining",[(s+u,h) for u in spacing(-w,w,16)],.0085,.017,False,10)
            # Inspection window, flush paddle and placard.
            hole = s-.217
            for sh,material,depth in [(1,"Mullion",.011),(.87,"Steel",.017),(.73,"Cockpit",.023)]:
                p = rounded(hole,z+1.207,.169*sh,.225*sh,.074*sh,.097*sh,9,3)
                bin_panel(b,d,material,p,depth)
            for adj in (0,.018):
                outline = rounded(s+.069,z+.965,.365+adj,.099+adj,.036,.037,5,6)
                seam_line(b,d,"Seam",outline,.0045,.016)
            for w,m,h in ((.309,"Dark",.02),(.266,"Steel",.023),(.209,"Mullion",.027)):
                bin_panel(b,d,m,rounded(s+.048,z+.95,w,.057,.023,.021,6,3),h)
            for h in (.56,1.348):
                bin_panel(b,d,"Seam",rounded(s-.531,z+h,.042,.062,.01,.016,4,2),.015)
            p = [(s+.064+.144*cos(t),z+.983+.119*sin(t)) for t in spacing(.109,1.843,25)]
            seam_line(b,d,"Signal",p,.005,.03,False)
            seam_line(b,d,"Signal",[(s+.024,z+1.121),p[-1],(s+.042,z+1.079)],.006,.03,False)
            label = str(1+i)+("L" if d==1 else "R")
            legend(b,"Seam",("body",d),label,d*s-.072,z+1.661,.129,.071,.153,.062,.017)
            for h in (0,.018,.036):
                seam_line(b,d,"Seam",[(s-.259,z+.847+h),(s-.052,z+.847+h)],.0037,.02,False,6)
            finish(root,"entry-door",b)
    for d,s,z,w,h in [(-1,11,2.52,2.694,1.705),(-1,43.31,2.914,2.692,1.703),
                      (1,47.75,2.766,1.02,1.56)]:
        b = blank()
        for r,k,m in [(.013,.008,"Midnight"),(.006,.025,"Marine"),(.004,.042,"Lining")]:
            outline = rounded(s,z+h*.5,w+k,h+k,.117,.097,10,21)
            seam_line(b,d,m,outline,r,.009)
        for m in spacing(s-w*.41,s+w*.41,8 if d==-1 else 3):
            for offset in (.087,h-.072):
                seam_line(b,d,"Marine",rounded(m,z+offset,.152,.066,.012,.011,5,3),.006,.01)
                oval(b,"Steel",cabin(d,m,z+offset,.013),(.007,.029,.008),10,7)
        panel = rounded(s,z+.846,.313,.125,.036,.044,7,3)
        seam_line(b,d,"Midnight",panel,.006,.013)
        bin_panel(b,d,"Steel",rounded(s,z+.857,.224,.03,.012,.013),.023)
        for i in range(3):
            seam_line(b,d,"Lining",[(s-.107,z+.711+i*.024),(s+.066+i*.034,z+.711+i*.024)],.0036,.017,False)
        finish(root,"hold-door",b)

# Assembly: wings
def wings(root):
    span = [(3.803,9.743,"inboard-flap"),(9.895,11.87,"flaperon"),
            (12.038,16.743,"outboard-flap"),(16.81,21.531,"outboard-flap"),
            (21.75,26.698,"outboard-aileron")]
    for d in (-1,1):
        wing = link(root,"port-mainplane" if d==1 else "starboard-mainplane")
        coat = ("Fairing","Silver","Belly")
        for x0,x1 in [(2.474,span[0][0])]+[(span[i][1],span[i+1][0]) for i in range(4)]:
            wing_piece(wing,"inner-rib","wing",d,spacing(x0,x1,8),"plain",coat)
        for j,(a,b,part) in enumerate(span):
            wing_piece(wing,"wing","wing",d,spacing(a,b,45),"fixed",coat)
            motion = ("aileron",16,(0,.058,0)) if j in (1,4) else ("flap",-18*d,(0,.259,-.088))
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
            if j in (0,2,3):
                # Each flap carries its own canoe. The fillet begins behind
                # the hinge so the boat tail follows the translating edge.
                x = [8.78,0,14.649,18.878][j]
                a0,y = section("wing",x)[:2]
                h = section("wing",x)[-1]
                start = a0+(y-a0)*h+.137
                w = .242 if j==0 else .294
                table = []
                for t,r,k in [(0,.291,-.011),(.022,.527,-.019),(.072,.732,-.03),
                              (.16,.898,-.04),(.275,.986,-.054),(.46,1,-.079),
                              (.685,.934,-.118),(.807,.719,-.087),(.92,.416,-.034),
                              (.991,.088,.012),(1,.02,.012)]:
                    end = (34.787 if j==0 else 36.68 if j==2 else 38.453)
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
        tip = spacing(26.698,29.61,43)[:-1]+spacing(29.61,29.94,23)[:-1]+spacing(29.94,30.06,24)
        wing_piece(wing,"raked-tip","wing",d,tip,"plain",("Porcelain","Silver","Porcelain"))


# Assembly: tailplanes
def tailplanes(root):
    fin = link(root,"stabiliser")
    colour = ("Brilliant","Silver","Brilliant")
    wing_piece(fin,"fin-root","fin",1,spacing(6.87,8.924,41),"plain",colour)
    wing_piece(fin,"fin","fin",1,spacing(8.924,16.562,86),"fixed",colour)
    wing_piece(fin,"fin-tip","fin",1,spacing(16.562,17.02,37),"plain",colour)
    group = wing_piece(fin,"rudder","fin",1,spacing(8.971,16.511,52),"control",colour,
                       ("rudder",13,(0,.083,0)))
    trim = blank()
    for z in spacing(10.17,16.314,7):
        p = Vector(foil("fin",1,z,1))
        stroke(trim,"Gasket",[p,p+Vector((0,.168,.031))],.0045)
    attach(group,"wick",trim)
    for d in (-1,1):
        h = link(root,"tail-plane")
        coat = ("Porcelain","Silver","Fairing")
        wing_piece(h,"tail-root","tail",d,spacing(.83,1.928,16),"plain",coat)
        wing_piece(h,"tail","tail",d,spacing(1.928,9.488,77),"fixed",coat)
        elev = wing_piece(h,"elevator","tail",d,spacing(1.98,9.441,52),"control",coat,
                          ("elevator",15*d,(0,.078,0)))
        wing_piece(h,"tail-tip","tail",d,spacing(9.488,9.905,59),"plain",coat)
        trim = blank()
        for x in spacing(6.14,9.292,6):
            p = Vector(foil("tail",d,x,1))
            stroke(trim,"Gasket",[p,p+Vector((.071*d,.169,.003))],.005)
        attach(elev,"wick",trim)
        trim = blank()
        for f in (1,-1):
            for u in (.127,.398):
                panel_stroke(trim,"Score","tail",d,[(x,u) for x in spacing(1.911,9.66,83)],.0045,f)
            for x in (2.037,3.763,5.548,7.651,9.509):
                t = section("tail",x)[-1]
                panel_stroke(trim,"Edge","tail",d,[(x,u) for u in spacing(.006,t-.009,42)],.004,f)
        finish(h,"tail-skins",trim)

# Assembly: propulsion
def propulsion(root):
    for d in (1,-1):
        engine = link(root,"trent-1000",None,(d*9.91,20.903-MID,2.704))
        if d>0:
            shell = finish(engine,"nacelle",nacelle()).data
            core = finish(engine,"core-exhaust",trent_core()).data
        else:
            link(engine,"nacelle",shell)
            link(engine,"core-exhaust",core)
        finish(engine,"fan-cowl",chevron_panels(d))
        fan_set(engine,(0,1.685,0),20,112*.0254*.5,1.1,148+6*d,shroud=.018)
        mount = blank()
        # Inlet fillet, fanned pylon, hot section fairing and boat tail.
        x = d*9.91
        rows = [(22.806,x,4.555,.058,.039),(22.984,x,4.588,.229,.104),
                (23.436,x,4.607,.383,.272),(24.088,x,4.59,.433,.361),
                (25.403,x,4.481,.489,.523),(26.018,x,4.426,.477,.649),
                (26.51,x,4.213,.424,.79),(27.027,x,4.153,.361,.728),
                (27.918,x,4.114,.306,.755),(28.649,x,4.133,.248,.816),
                (29.146,x,4.142,.206,.732),(29.771,x,4.136,.156,.601),
                (30.614,x,4.23,.125,.412),(31.402,x,4.44,.048,.118),
                (31.813,x,4.55,.016,.022)]
        pod(mount,"Pylon",rows,68,98)
        for sign in (1,-1):
            line = []
            for y in spacing(23.997,30.11,52):
                a,z,w,h = profile(rows,y)
                line.append((x+sign*(w*.936+.003),y-MID,z-.351*h))
            stroke(mount,"Seam",line,.005,8)
        heat = [(26.273,x,3.732,.076,.082),(26.437,x,3.81,.346,.415),
                (26.974,x,3.759,.316,.446),(27.606,x,3.672,.246,.409),
                (28.363,x,3.61,.208,.48),(29.081,x,3.725,.17,.534),
                (29.57,x,3.743,.138,.486),(30.422,x,4.045,.113,.323),
                (31.141,x,4.315,.062,.231),(31.442,x,4.43,.011,.023)]
        pod(mount,"Steel",heat,50,71)
        finish(root,"engine-pylon",mount)

# Assembly: main_undercarriage
def main_undercarriage(root):
    for d in (1,-1):
        x,y,h = d*4.90,31.24-MID,.614
        g = link(root,"main-leg")
        b = blank()
        # Four braked wheels per truck on two axles 1.51 m apart.
        ram(b,"Hub",(x,y-.808,h),(x,y+.808,h),.188,.182,36)
        ram(b,"Steel",(x,y-.909,h+.058),(x,y+.911,h+.058),.119,.121,24)
        for sign in (1,-1):
            yy = y+sign*.755
            ram(b,"Steel",(x-.76,yy,h),(x+.76,yy,h),.135,.145,36)
            for side in (1,-1):
                wheel(g,(x+side*.76,yy,h),side,True,(.5334,.6858,.2921,h,12,4))
                ram(b,"Titanium",(x+.141*side,yy,h),(x+.54*side,yy,h),.18,.225,28)
                for j in range(5):
                    u = x+side*(.263+.039*j)
                    ram(b,"Brake",(u,yy,h),(u+side*.027,yy,h),.234,.232,36)
                for m in (1,-1):
                    path = [(x+side*.169,y+m*.162,h+.311),(x+side*.222,yy+m*.184,h+.22),
                            (x+side*.435,yy+m*.171,h+.144)]
                    stroke(b,"Grease",path,.017,10)
                    oval(b,"Steel",path[-1],(.035,.038,.036),12,7)
        oleo(b,x,y,[(.603,.213,"Hub"),(.923,.186,"Chrome"),(1.419,.173,"Hub"),
             (1.542,.181,"Hub"),(1.862,.19,"Hub"),(2.452,.164,"Hub"),
             (2.838,.152,"Hub"),(3.217,.177,"Hub"),(4.483,.21,"Hub")],1)
        for i in range(2):
            a,b0 = y+.12+i*.021,y+.577+i*.037
            ram(b,"Steel",(x-.14,a,1.212),(x-.14,b0,1.464),.054,.047,16)
        # Compression links and two generously radiused bundles of brake hoses.
        scissor(b,Vector((x,y+.113,1.002)),Vector((x,y+.529,1.414)),
                Vector((x,y+.117,1.78)),.115)
        for side in (1,-1):
            o = Vector((x-side*.121,y+side*.182,1.803))
            a = Vector((x-d*.756,y+.728*side,2.393))
            k = Vector((x-d*1.639,y+1.21*side,3.406))
            ram(b,"Hub",o,a,.088,.101,26)
            ram(b,"Hub",a,k,.129,.118,24)
            for pt in (o,a,k):
                ram(b,"Titanium",pt+Vector((0,-.142,0)),pt+Vector((0,.142,0)),.089,.089,17)
            ram(b,"Chrome",(x-d*.248,y+side*.178,3.005),a,.038,.033,16)
            for j in range(3):
                t = d*(.151-.027*j)
                v = side*(.175+.028*j)
                path = [(x+t,y+v,3.924),(x+t,y+v,2.242),(x+t,y+v*1.46,1.921),
                        (x+t,y+v*1.714,1.407),(x+t,y+v*1.529,1.251),(x+t,y+v,1.069),
                        (x+.221*d,y+v,.812)]
                stroke(b,"Grease" if j!=1 else "Rivet",path,.011,9)
        door = [(29.751,3.152),(29.786,3.281),(30.546,3.453),(31.493,3.482),
                (31.955,2.495),(32.251,2.444),(32.369,2.192),(30.795,1.677),
                (30.629,1.761)]
        side_panel(b,"Belly",x+d*.389,door,.068)
        stroke(b,"Silver",[(x+d*.422,u-MID,z) for u,z in door],.011,10,True)
        for h in (1.953,2.702,3.102):
            ram(b,"Steel",(x,y,h),(x+d*.382,y,h),.042,.052,18)
        # Independent upper sliding shroud.
        panel = [(30.429,3.954),(31.09,3.954),(31.117,3.053),(30.441,3.019)]
        side_panel(b,"Fairing",x+d*.424,panel,.046)
        finish(g,"main-truck",b)


# Assembly: steering
def steering(root):
    g = link(root,"nose-leg")
    y,h = 5.41-MID,.442
    b = blank()
    oleo(b,0,y,[(.382,.127,"Hub"),(.552,.121,"Chrome"),(1.116,.126,"Hub"),
                (1.26,.138,"Hub"),(1.461,.134,"Hub"),(1.702,.131,"Hub"),(2.124,.15,"Hub")],1)
    ram(b,"Steel",(-.36,y,h),(.36,y,h),.09,.09,28)
    for d in (1,-1):
        wheel(g,(d*.36,y,h),d,False,(.4064,.508,.2032,h,10,4),axle=.09)
        ram(b,"Hub",(0,y,1.115),(d*.442,y,1.115),.059,.054,19)
        ram(b,"Chrome",(d*.392,y,1.115),(d*.154,y+.422,1.286),.032,.037,16)
        ram(b,"Hub",(d*.154,y+.422,1.286),(d*.12,y+.117,1.419),.041,.039,16)
        ram(b,"Hub",(d*.09,y+.434,1.28),(d*.183,y+.434,1.28),.064,.064,16)
        ram(b,"Hub",(d*.116,y,1.54),(d*.602,y+.716,2.308),.048,.069,18)
        cover = [(4.319,1.48),(4.336,1.971),(4.404,2.107),
                 (5.527,2.006),(5.568,1.96),(5.508,1.381)]
        side_panel(b,"Marine",d*.592,cover,.046)
        stroke(b,"Lining",[(d*.614,k-MID,z) for k,z in cover],.0065,8,True)
        for s in (4.568,5.154):
            ram(b,"Titanium",(d*.115,y,1.376),(d*.58,s-MID,1.607),.024,.036)
            ram(b,"Steel",(d*.524,s-MID,1.609),(d*.579,s-MID,1.609),.046,.047,16)
        side_panel(b,"OceanPlate",d*.615,[(4.34,1.526),(4.361,1.91),(5.193,1.851),(5.183,1.468)],.006)
        legend(b,"Porcelain",("plate",d,.621),"001",4.789*d-.256,1.563,.512,.201,.135,0)
        oval(b,"Hub",(d*.258,y-.051,1.264),(.107,.115,.117))
        oval(b,"Lamp",(d*.258,y-.13,1.266),(.087,.055,.099))
        for j in range(2):
            a = d*(.092+.024*j)
            path = [(a,y-.121,1.918),(a,y-.217,1.444),(a,y-.172,1.241),
                    (a,y-.257,.963),(a,y-.153,.785),(d*.054,y-.123,.451)]
            stroke(b,"Grease" if j==0 else "Steel",path,.008,8)
        for s in (5.596,8.37):
            path = [skin(d,s,-math.acos(q/fus(s)[0]),.006) for q in spacing(0,.606,21)]
            stroke(b,"Seam",path,.008)
        stroke(b,"Seam",[skin(d,s,-math.acos(.606/fus(s)[0]),.006)
                         for s in spacing(5.596,8.37,33)],.008)
    scissor(b,Vector((0,y+.088,.662)),Vector((0,y+.442,1.193)),Vector((0,y+.124,1.406)),.076)
    finish(g,"steering",b)

# Assembly: wing_box
def wing_box(root):
    group = link(root,"centre-section")
    b = blank()
    surfaces = [spacing(18.531,21.97,36),spacing(21.97,35.98,116),spacing(35.98,38.531,37)]
    grid = surfaces[0][:-1]+surfaces[1][:-1]+surfaces[2]
    rows = [[blister(s,t,1) for t in spacing(-pi,pi,145)[:-1]] for s in grid]
    surface(b,"Midnight",rows,caps=True)
    finish(group,"keel-blister",b)
    for d in (-1,1):
        b = blank()
        # Landing lights embedded along the blended leading edge.
        shape = [(20.011,2.398,4.131,.201,.217),
                 (20.412,2.636,4.144,.254,.406),(21.288,2.793,4.254,.312,.589),
                 (22.528,2.871,4.211,.498,.844),(23.816,2.83,4.231,.59,.999),
                 (25.061,2.784,4.128,.711,1.221),(27.816,2.767,4.154,.768,1.149),
                 (29.608,2.704,4.043,.732,1.063),(31.604,2.89,3.978,.642,.911),
                 (33.199,2.923,3.775,.588,.518),(34.665,2.881,3.757,.445,.412),
                 (35.987,2.711,3.689,.335,.46),(37.297,2.397,3.584,.246,.334),
                 (37.821,2.242,3.537,.067,.093)]
        rows = []
        for s in spacing(20.011,37.821,163):
            x,z,r,h = profile(shape,s)
            theta = math.asin(max(-.995,min(.996,(edge_height(s)-z-.133)/h)))
            angles = (spacing(-pi*.5,theta,46)[:-1]+spacing(theta,pi*.5,32)[:-1]
                      +spacing(pi*.5,pi*1.5,21)[:-1])
            rows.append([(d*(x+r*cos(t)),s-MID,z+h*sin(t)) for t in angles])
        surface(b,"Marine",rows,flip=d<0,caps=True)
        for j in range(len(rows)-1):
            base = len(rows[j])*j
            b[2][base+46:base+78] = ["Fairing"]*32
        x = 3.184*d
        oval(b,"Steel",(x,21.807-MID,4.439),(.193,.252,.169))
        oval(b,"Dark",(x,21.774-MID,4.438),(.188,.249,.146))
        oval(b,"Lamp",(x,21.742-MID,4.437),(.18,.236,.109))
        for s in (21.87,23.36,24.77,27.477,28.786,32.94,34.949,35.874):
            panel_x(b,d,"Marine",[(s,x) for x in spacing(0,2.311,53)],.007,False)
        for i in range(4):
            s = 22.726+i*1.537
            for u in (.653,1.353):
                path = rounded(s,u,1.181,.52,.064,.084,8,12)
                panel_x(b,d,"Marine",path,.0065)
                for a in (s-.44,s+.44):
                    for c in (u-.161,u+.161):
                        panel_x(b,d,"Steel",[(a-.041,c),(a+.041,c)],.0045,False)
        door = rounded(31.198,1.522,3.24,2.553,.164,.417,12,39)
        panel_x(b,d,"Dark",door,.0134)
        panel_x(b,d,"Marine",rounded(31.198,1.531,3.29,2.61,.189,.438,12,39),.007)
        for s in spacing(29.806,32.617,5):
            panel_x(b,d,"Marine",[(s,x) for x in spacing(.292,2.567,35)],.004,False)
        for s in (23.32,27.856,34.666):
            for i in range(16):
                y = s+i*.041
                panel_x(b,d,"Dark",[(y,k) for k in spacing(1.831,2.15,12)],.012,False)
                panel_x(b,d,"Marine",[(y+.013,k) for k in spacing(1.831,2.15,12)],.009,False)
        finish(group,"pack-doors",b)

# Assembly: slats
def slats(root):
    for d in (-1,1):
        b = blank()
        marks = [3.716,6.462,9.129,10.692,13.714,16.748,19.417,22.104,24.388,26.694]
        for f in (-1,1):
            for x in marks:
                u = section("wing",x)[-1]
                panel_stroke(b,"Seam","wing",d,[(x,t*t) for t in spacing(.008,.392,34)],.007,f)
                panel_stroke(b,"Score","wing",d,[(x,t) for t in spacing(.154,u-.008,32)],.005,f)
            for t in (.144,.157,.434,.536):
                panel_stroke(b,"Edge" if t in (.434,.144) else "Seam","wing",d,
                             [(x,t) for x in spacing(3.627,26.699,131)],.005,f)
        # Spoiler hinge caps, service panels and actuator access on the upper skins.
        for a,k in [(4.28,9.642),(9.942,11.781),(12.119,16.631),(16.94,21.424)]:
            def top(x,t):
                h = section("wing",x)[-1]
                r = section("wing",x)
                return h-t/(r[1]-r[0])
            for offset in (.317,.754):
                panel_stroke(b,"Score","wing",d,[(x,top(x,offset)) for x in spacing(a,k,37)])
            for x in spacing(a,k,5):
                panel_stroke(b,"Score","wing",d,[(x,top(x,t)) for t in spacing(.027,.762,17)])
                u = top(x,.737)
                p = Vector(foil("wing",d,x,u,1,.006))
                oval(b,"Titanium",p,(.037,.051,.009),12,6)
        for x in spacing(4.169,24.925,20):
            q = .104/(section("wing",x)[1]-section("wing",x)[0])
            coords = rounded(x,.336,.192,q*1.61,.071,q*.725,4,3)
            panel_stroke(b,"Score","wing",d,coords,.005,-1,True)
            p = Vector(foil("wing",d,x,.336,-1,-.007))
            oval(b,"Edge",p,(.027,.036,.006),13,6)
        for x in (11.231,12.001):
            p = foil("wing",d,x,.296,1,.004)
            oval(b,"Titanium",p,(.021,.063,.017),14,7)
            oval(b,"Saffron",p,(.014,.037,.023),17,9)
        # Position lamps are in the raked edge ahead of the last aileron.
        for x in (26.823,27.041):
            p = Vector(foil("wing",d,x,.014))
            oval(b,"Steel",p,(.133,.123,.076))
            oval(b,"NavRed" if d>0 else "NavGreen",p+Vector((.019*d,-.049,.002)),(.113,.129,.061))
            oval(b,"Lamp",p+Vector((.013*d,.064,.062)),(.065,.092,.037))
        finish(root,"slat-joints",b)

# Assembly: flight_deck
def flight_deck(root):
    group = link(root,"flight-deck")
    for key in ("Cockpit","Heat"):
        mat = materials[key]
        shader = mat.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Alpha"].default_value = .569 if key=="Cockpit" else .635
        mat.surface_render_method = "BLENDED"
        mat.use_backface_culling = False
    b = blank()
    # Raised coaming, console, glare shield and overhead panel.
    rows = []
    for s,w,z in [(1.583,.341,5.009),(1.848,.763,5.103),(2.023,1.033,5.12),
                  (2.223,1.206,5.132),(2.491,1.302,5.112),(2.573,1.264,5.08),
                  (2.599,1.249,4.776),(2.125,1.168,4.582)]:
        rows.append([(w*u,s-MID,z-.159*u*u) for u in spacing(-1,1,57)])
    surface(b,"Cabin",rows,False,True)
    stroke(b,"Silk",rows[4],.024,14)
    stroke(b,"Dark",rows[5],.039,15)
    oval(b,"Gasket",(0,3.152-MID,4.523),(.286,1.15,.325),45,22)
    oval(b,"Cabin",(0,3.596-MID,6.087),(.316,.878,.164),45,22)
    for i in (-.115,-.051,.051,.115):
        ram(b,"Steel",(i,2.868-MID,4.81),(i,2.788-MID,4.967),.018,.014)
        ram(b,"Gasket",(i-.029,2.79-MID,4.958),(i+.029,2.79-MID,4.958),.026,.029,16)
    for d in (1,-1):
        t = d*.692
        yoke = Vector((t,2.827-MID,4.984))
        ram(b,"Gasket",(t,2.661-MID,4.101),yoke,.064,.041,19)
        ram(b,"Dark",(t-.11,2.819-MID,4.986),(t+.11,2.819-MID,4.986),.042,.037,17)
        for f in (1,-1):
            p = yoke+Vector((.106*f,0,0))
            stroke(b,"Dark",[p,p+Vector((.067*f,0,.037)),p+Vector((.088*f,.006,.175)),
                           p+Vector((.072*f,.007,.194))],.022,16)
            oval(b,"Wine",p+Vector((.065*f,-.009,.176)),(.008,.01,.017),12,8)
            p = (t+f*.145,2.465-MID,5.084)
            oval(b,"Dark",p,(.067,.085,.029),18,10)
            x = t+.129*f
            ram(b,"Steel",(x,3.598-MID,5.209),(x,3.612-MID,5.549),.018,.014)
            arc = [(t+f*q,s-MID,z) for q,s,z in ((.134,3.567,5.436),(.149,3.492,5.323),
                   (.196,3.424,5.101),(.174,3.409,4.947),(.061,3.393,4.781))]
            stroke(b,"Cabin",arc,.026,12)
            oval(b,"Cabin",(t+.287*f,3.348-MID,4.847),(.058,.241,.048))
        oval(b,"Seat",(t,3.241-MID,4.545),(.327,.431,.167),41,22)
        oval(b,"Seat",(t,3.581-MID,4.951),(.34,.144,.489),42,27)
        oval(b,"Silk",(t,3.6-MID,5.493),(.246,.129,.181),39,21)
        for path in glass_paths():
            rows = [[skin(d,s,radians(a),depth) for s,a in path] for depth in (-.042,-.012,.009)]
            surface(b,"Gasket",rows,True,d<0)
            stroke(b,"Cabin",rows[0],.017,10,True)
    # Dark pressure shell liner halts the view beyond the flight deck.
    oval(b,"Cabin",(0,4.121-MID,4.396),(1.987,.126,2.257),56,37)
    oval(b,"Dark",(0,3.162-MID,4.032),(1.688,1.264,.052),57,19)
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
        for z in spacing(5.103,5.69,37):
            s,t = section_point(.033,z)
            blade.append(Vector(skin(d,s,radians(t),.035)))
        stroke(b,"Gasket",blade,.013,11)
        stroke(b,"Steel",[p+Vector((0,-.006,.009)) for p in blade],.008,9)
        arc = []
        for x,z in ((.204,4.945),(.146,4.965),(.061,5.019),(.041,5.057),(.043,5.143),(.033,5.312)):
            s,t = section_point(x,z)
            arc.append(Vector(skin(d,s,radians(t),.053 if z>5.01 else .03)))
        stroke(b,"Dark",arc,.013,12)
        stroke(b,"Steel",[p+Vector((.011*d,-.009,.003)) for p in arc[2:]],.006,9)
        for i in (0,4,5):
            r = .029 if not i else .016
            oval(b,"Ink",arc[i],(r,r,r),16,9)
        # Radome diverter strips terminate before the composite join.
        for angle in (-1.2,-.447,.334,1.158):
            path = [skin(d,s,angle,.002) for s in spacing(.097,nose_join(angle)-.068,32)]
            stroke(b,"Lining" if angle>.3 else "Marine",path,.0045,8)
        for s,z in ((2.397,3.83),(3.781,4.213),(4.453,3.387)):
            p = Vector(cabin(d,s,z,.012))
            oval(b,"Rivet",p,(.034,.073,.056))
            q = p+Vector((d*.098,-.082,-.037))
            ram(b,"Steel",p,q,.026,.017,15)
            ram(b,"Silver",q,q+Vector((0,-.112,0)),.017,.011,14)
            oval(b,"Dark",q+Vector((0,-.112,0)),(.008,.006,.008),10,6)
    finish(root,"wiper-arms",b)

# Assembly: apu
def apu(root):
    pod_end = blank()
    # Outlet viewed from astern. A rolled outer lip returns into a
    # tapered liner with a smaller flame tube and a dark blind end.
    rows = []
    ring = ring_angles(108)
    for s,r,z in [(61.972,.237,6.226),(61.997,.23,6.227),(62.001,.22,6.227),
                  (61.996,.212,6.227),(61.938,.21,6.228),(61.601,.216,6.227),
                  (61.558,.179,6.227),(61.532,.13,6.221),(61.323,.131,6.219)]:
        rows.append([(r*x,s-MID,z+r*y) for x,y in ring])
    surface(pod_end,"Hot",rows[:4])
    surface(pod_end,"Trail",rows[3:7])
    surface(pod_end,"Mouth",rows[6:])
    fan_cap(pod_end,"Mouth",rows[-1],True)
    for d in (-1,1):
        p = Vector(cabin(d,59.984,6.175,.018))
        oval(pod_end,"Steel",p,(.051,.164,.079))
        oval(pod_end,"Lamp",p+Vector((d*.012,.022,.007)),(.064,.119,.059))
        for j in range(4):
            x = 59.747+.161*j
            oval(pod_end,"Rivet",cabin(d,x,6.64,.003),(.012,.012,.013),10,6)
        # Upper intake beside the vertical stabiliser.
        poly = rounded(58.642,1.18,.711,.569,.091,.11,10,7)
        paths = []
        for scale,depth in [(.005,.012),(.21,.012),(.61,.009),(.8,.008),(.91,.016),(1,.019),(1.04,-.007)]:
            paths.append([skin(d,58.642+scale*(x-58.642),1.18+scale*(a-1.18),depth) for x,a in poly])
        surface(pod_end,"Gasket",paths[:4],flip=d<0)
        surface(pod_end,"Steel",paths[3:],flip=d<0)
        fan_cap(pod_end,"Gasket",paths[0],d<0)
        for x in spacing(58.453,58.855,7):
            stroke(pod_end,"Liner",[skin(d,x,t,.021) for t in spacing(.971,1.391,12)],.018,9)
        # White cuff around the stabiliser root.
        p = [(.0,1.174,5.603),(.588,1.257,5.757),(1.297,1.317,5.877),
             (2.583,1.309,5.899),(3.385,1.247,5.947),(4.613,1.114,5.912)]
        table = [(54.167+t,d*x,z,r,k) for (t,x,z),(r,k) in zip(p,
                 ((.067,.086),(.309,.405),(.358,.505),(.356,.484),(.291,.292),(.079,.102)))]
        pod(pod_end,"Porcelain",table,50,57)
    finish(root,"apu-outlet",pod_end)

# Assembly: beacons
def beacons(root):
    b = blank()
    for s,f in [(11.336,1),(17.238,1),(40.881,1),(47.186,1),
                (10.305,-1),(14.797,-1),(41.686,-1),(46.442,-1)]:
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
        surface(b,"Porcelain" if f==1 else "Marine",rows,flip=f>0,caps=True)
    for s,h,f in ((26.898,fus(26.898)[2],1),(28.447,1.921,-1)):
        oval(b,"Silver",(0,s-MID,h),(.134,.167,.045))
        oval(b,"NavRed",(0,s-MID,h+f*.033),(.103,.122,.061))
    for s in (7.791,8.362,39.114,44.632):
        oval(b,"Lining",(0,s-MID,fus(s)[2]),(.103,.186,.032))
    finish(root,"aerials",b)

# Assembly: identity
def identity(root):
    for d in (1,-1):
        b = blank()
        # The original delivery paint changed between flight test and
        # Farnborough. The registration used white characters in July 2014.
        x = 8.537 if d==1 else -13.97
        orbit(b,d,x,3.82,1.23)
        for label,x,z,w,h,l,c in [("BOEING",x+1.124,3.692,5.644,.621,.692,.011*d),
                                   ("787-9",d*4.399-.673,3.512,1.346,.203,.516,.082*d)]:
            for strip in angled_word(label,x,z,w,h,l,c):
                rows = [[cabin(d,d*a,k,.0094) for a,k in row] for row in strip]
                surface(b,"Snow",rows,False,True)
        for x,z,r in ((7.524,2.949,.093),(11.051,3.411,.059),(12.201,3.114,.063),
                      (13.34,3.092,.087),(13.361,2.749,.055),(15.329,2.822,.071)):
            shape = [(x+r*cos(t),z+r*sin(t)) for t in spacing(0,tau,27)[:-1]]
            seam_line(b,d,"Lining",shape,.006,.009)
        for x,z in ((3.436,3.412),(13.549,3.107),(14.238,3.161),(46.44,3.605)):
            for i in range(4):
                seam_line(b,d,"Score",[(x,z+i*.023),(x+.106+.04*(i%2),z+i*.023)],.006,.007,False)
        # A softened slope on the aft logotype and a pair of intersecting
        # crescents dividing DREAM from LINER.
        x = d*45.726
        legend(b,"Pearl",("body",d),"DREAM",x-2.384,4.337,2.356,.296,.089,.071,.011)
        legend(b,"Pearl",("body",d),"LINER",x+.354,4.337,2.03,.296,.085,.073,.011)
        for sign,start,end in [(1,-1.747,1.747),(-1,-1.87,-1.287)]:
            rows = []
            for u,t in enumerate(spacing(start,end,55)):
                h = .477 if sign==1 else .488
                w = .001+.043*max(0,sin(pi*(t-start)/(end-start)))**.631
                row = []
                for k in (1,-1):
                    s = x-.116+(h*.731+w*k)*cos(t)
                    z = 4.479+(h+w*k)*sin(t)
                    row.append(cabin(d,d*s,z,.014))
                rows.append(row)
            surface(b,"Pearl",rows,False)
        legend(b,"Pearl",("body",d),"N789EX",51.493*d-.812,4.416,1.624,.301,.161,.119,.013)
        # Flight-test operator marks above the two forward window groups.
        for i in range(26):
            s = 7.748+i*.352+(4.886 if i>19 else 0)
            z = 6.221+.013*(s-8.268)
            colour = ("River","Marine","Azul","Charcoal","Wine","Rivet")[i%6]
            rows = []
            for t in spacing(.001,1,8):
                u = s-.084+t*.094
                rows.append([cabin(d,u+a*.136*(1.001-t),z+t*.161,.0066) for a in (0,1)])
            surface(b,colour,rows,False,flip=d>0)
            seam_line(b,d,"Silver",[(s-.072,z-.033),(s+.048,z-.033)],.008,.005,False)
        finish(root,"house-titles",b)

# Assembly: feathering
def feathering(root):
    for d in (1,-1):
        for upper in (True,False):
            b = blank()
            for i in range(10):
                s0 = 25.321+(.512 if upper else .293)*i
                s1 = (48.873 if upper else 50.014)-.448*i
                z = 4.089+.254*i if upper else 5.306-.215*i
                rows = []
                for s in spacing(s0,s1,236):
                    low,h = stripe(s,z,i,upper)
                    row = []
                    f = (s-s0)/(s1-s0)
                    k = max(.01,min(1,7.45*f,8.731*(1-f)))
                    for t in (-1,0,1):
                        x = (low+h)*.5+t*(h-low)*.5*k
                        row.append(cabin(d,s,x,.0034))
                    rows.append(row)
                surface(b,"Vapour" if upper else "Azure",rows,False,flip=d<0)
            obj = finish(root,"upper-fade" if upper else "sea-fade",b)
            if upper:
                blue_glaze(obj,"Vapour","Pearl","Cloud")
            else:
                blue_glaze(obj,"Azure","Midnight","Ice")
        finish(root,"engine-plate",badge(d),(d*9.91,20.903-MID,2.704))

# Assembly: wave
def wave(root):
    bank = ([blank() for _ in range(3)],[{} for _ in range(3)],{})
    for d in (1,-1):
        rows = []
        for s in spacing(48.413,58.359,157):
            a = wave_start(s)
            h = min(fus(s)[2]-.001,wave_peak(s))
            rows.append([(s,z) for z in spacing(a,max(a+.0001,h),46)])
        for j in range(len(rows)-1):
            for k in range(len(rows[j])-1):
                cell = [rows[j][k],rows[j+1][k],rows[j+1][k+1],rows[j][k+1]]
                if min(wave_peak(s)-wave_start(s) for s,z in cell)>.003:
                    paint_cell(bank[0][0],bank[1][0],d,True,cell,"Brilliant",.0034)
        b = blank()
        rows = []
        for s in spacing(48.403,59.18,167):
            h = edge_height(s)
            k = min(wave_start(s),fus(s)[2]-.013)
            t = min(1,(s-48.403)/.714,(59.18-s)/1.682)
            rows.append([cabin(d,s,z,.006) for z in spacing(h+.022,h+.023+(k-h)*t,11)])
        surface(b,"Pearl",rows,False,flip=d<0)
        finish(root,"tail-ribbon",b)
    apply_paint(root,bank,"wave")


# Assembly: scale_pattern
def scale_pattern(root):
    bank = ([blank() for _ in range(3)],[{} for _ in range(3)],{})
    for d in (1,-1):
        lacework(bank,d)
    apply_paint(root,bank,"lozenges")


# Assembly: fin_branding
def fin_branding(root):
    bank = ([blank() for _ in range(3)],[{} for _ in range(3)],{})
    for d in (1,-1):
        tail_nine(bank,d)
    apply_paint(root,bank,"numeral")


# Assembly: surface_materials
# Surface tools

def surface_materials(root):
    # Carry the Boeing demonstrator shades under a high gloss clear layer.
    # Preserve the separate metal leading edges on the twenty swept blades.
    apply_finishes(root, [
        layer("Porcelain Snow Pearl", "paint", .048, .302, .272, coat=(.618,.133), pitch=3.16),
        layer("Ocean Midnight Marine OceanPlate InkBlue", "paint", .122, .277, .255, coat=(.644,.122), pitch=3.16),
        layer("Azul River Brilliant Blaze Swell Azure", "paint", .091, .296, .264, coat=(.611,.129), pitch=3.16),
        layer("Vapour Cloud Lining", "paint", .149, .332, .278, coat=(.493,.152), pitch=3.16),
        layer("Charcoal", "satin", .463, .492, .281),
        layer("Shade", "glass", .172, .225, coat=(.389,.115)),
        layer("Liner", "liner", .432, .647, .664, pitch=.169),
        layer("Silence", "liner", .187, .719, .636, pitch=.164),
        layer("Carbon", "alloy", .703, .431, .327, pitch=.524),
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
        layer("Silver", "alloy", .926, .29, .367, pitch=.932),
        layer("Titanium", "alloy", .884, .372, .407, pitch=.587),
        layer("Chrome", "chrome", .976, .119),
        layer("Spinner", "paint", .219, .341, .257, coat=(.376,.155), pitch=.735),
        layer("Hot", "temper", .806, .485, .538, pitch=1.011),
        layer("Trail", "temper", .772, .552, .592, pitch=.916),
        layer("Rubber", "rubber", .016, .816, .644, colour="292b2e"),
        layer("Tread", "rubber", .009, .858, .802, colour="363737"),
        layer("Letter Grease", "trim", .04, .652),
        layer("Hub", "paint", .314, .481, .327, coat=(.258,.198)),
        layer("Brake", "alloy", .618, .658, .512),
        layer("Cabin", "trim", .089, .676),
        layer("Seat Silk", "weave", .036, .843, .481),
    ])
