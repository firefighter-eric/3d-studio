"""Vehicle Assembly Building, Kennedy Space Center, Artemis era.
+X east (rollout), -Y south (low bay). Elevations are in metres.
The 2024 transport photograph establishes the banner and the sliding leaf.
"""
ft=.3048
W=259*ft
L=358*ft
FW=221*ft
J=-L+274*ft
Y=(L+J)/2
H=525*ft
LOW=210*ft
HEAD=456*ft
TRACK=114*ft
OPEN=72*ft
SPAN=150*ft
C=100*ft
THROAT=21.01

def palette():
    finishes.update({
        "white-al":("f1f1ed",.129,.486),"linen":("e7e8e6",.116,.493),
        "joint":("b9b8b2",.22,.573),"smoke":("605f6a",.11,.55),
        "shadow-pan":("828187",.12,.527),"weathered":("9d9b9c",.22,.547),
        "mid-metal":("929294",.165,.57),"outer-rib":("ddddd9",.22,.405),
        "track":("4c4b52",.425,.416),"inside":("181c23",.218,.66),
        "rail":("c3c3bb",.46,.39),"lightsteel":("f0eee9",.42,.41),
        "darkmetal":("37373b",.54,.48),"rollers":("676d6f",.45,.37),
        "steelwork":("40464a",.376,.492),"walkway":("bea458",.303,.448),
        "hazard":("e7ae39",.288,.526),"signal-red":("b54127",.221,.396),
        "lane":("d8b451",.096,.763),"lead":("92979b",.219,.57),
        "air":("545a5a",.347,.41),"blacktop":("5b5958",.024,.924),
        "stripes":("9d2635",.07,.46),"union":("172746",.11,.54),
        "roundel":("073762",.053,.49),"swoosh":("ac2033",.118,.427),
        "orbit":("fffefa",.078,.411),"blue":("175a85",.07,.451),
        "ink":("1c2c42",.055,.5),"canvas":("f1f1ef",.057,.594),
    })
    for i,c in enumerate(["88948b","859187","89958f","8b958f","878f8a"]):
        paint("translucent"+str(i),c,.223,.493,light=.022)
    for i,c in enumerate(["97969a","9c9a9e","9c9a9d","999798","969598"]):
        finishes["fold"+str(i)]=(c,.16,.47)
    for i,c in enumerate(["636467","6d6d6d","7e8081","5f6166","6e7073"]):
        finishes["bitumen"+str(i)]=(c,.039,.865)
    paint("low-voltage","ffdfaf",.036,.38,light=2.13)
    paint("beacon","de3d23",.27,.31,light=.611)

# Planar motifs use their own shallow layers. The insulated aluminium below
# remains editable. No photographic decal, bitmap or font is required.
def emblem(s,key,path,dist):
    if sum(x*v-y*u for (x,y),(u,v) in zip(path,path[1:]+path[:1]))<0:path=path[::-1]
    solid(s,key,[(x,-dist,y) for x,y in path])

def stroke(s,key,path,w,dist):
    if isinstance(w,(float,int)):w=[w]*len(path)
    rows=[]
    for i,(x,y) in enumerate(path):
        a,b=path[max(0,i-1)]
        c,d=path[min(len(path)-1,i+1)]
        q=atan2(d-b,c-a)+pi/2
        u=cos(q)*w[i]/2
        v=sin(q)*w[i]/2
        rows.append([(x+u,-dist,y+v),(x-u,-dist,y-v)])
    loft(s,key,rows,closed=False,smooth=False)

def logo_disc(s,key,x,z,w,h,dist,n=36):
    emblem(s,key,[(x+w*cos(a),z+h*sin(a)) for a in circle(0,tau,n)[:-1]],dist)

def mark_star(s,x,z,r,dist):
    pts=[]
    for i in range(10):
        a=pi*.5+i*pi/5
        rho=r if i%2==0 else r*.382
        pts.append((x+rho*cos(a),z+rho*sin(a)))
    emblem(s,"orbit",pts,dist)

def flag(parent):
    s=skin()
    w,h=110*ft,209*ft
    field=h*.403
    for i in range(13):
        x=(i-6)*w/13
        rect(s,"stripes" if i%2==0 else "orbit",x-w/26,-.088,-h/2,x+w/26,-.046,h/2)
    rect(s,"union",-w/2,-.111,h/2-field,-w/2+w*7/13,-.089,h/2)
    for i in range(11):
        for j in range(5-i%2):
            x=-w/2+(j+.5+.5*(i%2))*w*7/65
            mark_star(s,x,h/2-(i+1)*field/12,3*ft/sin(2*pi/5),.145)
    finish(s,"south-flag",parent,(-55.36,J,121.684),stars=50,width=w,height=h)

def stars_and_orbits(parent):
    s=skin()
    # The diameter and the sweep of the vector are fitted separately to the
    # rectified facade. The published 12,300 square feet refers to the logo.
    r=17.033
    logo_disc(s,"roundel",0,0,r,r,.093,180)
    stream=[1958]
    for i in range(68):
        a=sample(stream,0,tau)
        b=sample(stream,.468,.939)*r
        x,z=b*cos(a),b*sin(a)
        if abs(z)<2.634:continue
        radius=sample(stream,.062,.16)
        logo_disc(s,"orbit",x,z,radius,radius,.122,10)
    for x,z in [(-6.5,-11.8),(-10,-8.6),(6.9,12.7),(1.57,11.45),(8.8,-9.2),(12.22,-6.82),(-5.55,8.54)]:
        logo_disc(s,"orbit",x,z,.213,.213,.132,14)
        for q in [0,pi/2]:
            u,v=.721*cos(q),.721*sin(q)
            stroke(s,"orbit",[(x-u,z-v),(x,z),(x+u,z+v)],[.009,.217,.009],.136)
    arc=[]
    for a in circle(-.41,5.26,113):
        x,z=11.937*cos(a),5.488*sin(a)
        arc.append((.603*x+.798*z,-.798*x+.603*z))
    stroke(s,"orbit",arc,[.079+.157*(j/113)**2 for j in range(len(arc))],.143)
    # Two tapered vermilion trails meet above and to the right of the disk.
    for n in (0,1):
        path=[]
        widths=[]
        for t in circle(0,1,86):
            u=1-t
            a,b,c,d=[(-18.7,-5.87),(-3.4,3.738),(11.13,.606),(22.94,16.77)] if not n else [
                       (-13.92,-15.16),(-4.73,-2.05),(15.821,3.49),(22.94,16.77)]
            path.append(tuple(u*u*u*a[k]+3*u*u*t*b[k]+3*u*t*t*c[k]+t*t*t*d[k] for k in range(2)))
            widths.append(.036+sin(pi*t)**1.104*((.65+2.24*t) if not n else (.81+.481*t)))
        stroke(s,"swoosh",path,widths,.161+n*.006)
    def glyph(x,path):
        emblem(s,"orbit",[(x+u*2.945,v*3.33) for u,v in path],.201)
    glyph(-10.422,[(-1,-1),(-.31,-1),(-.484,-.812),(-.484,.4),(.412,-.997),
                    (.866,-.997),(.866,.81),(1.034,1),(.355,1),(.551,.81),(.551,-.188),
                    (-.206,1),(-.992,1),(-.823,.81),(-.823,-.812)])
    for x in [-3.36,10.47]:
        glyph(x,[(-1.128,-1),(-.424,-1),(-.540,-.846),(-.063,.513),(.419,-.809),(.29,-1),
                 (1.13,-1),(.942,-.762),(.284,1),(-.373,1),(-.236,.824),(-.936,-.812)])
        glyph(x,[(-.61,-.52),(.622,-.52),(.51,-.228),(-.514,-.228)])
    glyph(3.48,[(.854,.891),(.854,.333),(.414,.605),(.087,.681),(-.36,.558),(-.34,.319),
                (.643,-.036),(.937,-.329),(.876,-.751),(.455,-1.003),(-.227,-1.021),
                (-.84,-.833),(-.854,-.218),(-.421,-.563),(-.025,-.644),(.362,-.506),
                (.269,-.282),(-.57,.016),(-.868,.274),(-.873,.661),(-.601,.942),(.158,1.031)])
    stroke(s,"swoosh",[(x,-1.7+(.687*x)) for x in [-6.1,-2.4,2.26,7.02]],[.52,.931,1.02,.832],.244)
    stroke(s,"orbit",arc[62:98],.157,.252)
    finish(s,"south-insignia",parent,(55.296,J,120.305))

def artemis_banner(parent):
    s=skin()
    rect(s,"canvas",-8.494,-.272,-9.46,8.494,.069,9.46)
    stroke(s,"ink",[(-4.205,-1.98),(-.117,6.26),(4.229,-1.98)],[.504,1.21,.864],.321)
    for j in range(11):
        a=-.67+.133*j
        p=(.502+2.552*cos(a),3.91+2.552*sin(a))
        q=(.502+2.552*cos(a+.137),3.91+2.552*sin(a+.137))
        emblem(s,"rail",[(1.08,3.91),p,q],.302)
    arc1=[(-5.795+11.59*t,-3.391+1.407*(1-(2*t-1)**2)) for t in circle(0,1,50)]
    stroke(s,"blue",arc1,[.043+1.207*sin(pi*i/50) for i in range(51)],.352)
    swoop=[(-5.761+10.347*t,-2.619+6.74*t**.439) for t in circle(0,1,44)]
    stroke(s,"swoosh",swoop,[.081+1.691*sin(pi*i/44)*(1-i/44) for i in range(45)],.369)
    stroke(s,"swoosh",[(1.496,2.408),(3.238,3.341),(4.637,4.841),(3.552,5.686)],[.525,.429,.248,.041],.382)
    paths=[
        [[(-.64,0),(0,1.529),(.625,0)],[(-.425,.572),(.37,.572)]],
        [[(-.51,0),(-.51,1.51),(.243,1.51),(.481,1.178),(.342,.861),(-.496,.786)],[(0,.773),(.561,0)]],
        [[(-.58,1.52),(.591,1.52)],[(0,1.52),(0,0)]],
        [[(.474,1.521),(-.501,1.521),(-.501,0),(.48,0)],[(-.48,.752),(.286,.752)]],
        [[(-.57,0),(-.523,1.52),(0,.72),(.563,1.52),(.563,0)]],
        [[(0,0),(0,1.52)]],
        [[(.551,1.436),(-.291,1.436),(-.514,1.28),(-.372,.902),(.423,.622),(.525,.223),(.339,.047),(-.53,.049)]]]
    for j,glyph in enumerate(paths):
        for line in glyph:stroke(s,"ink",[(x+1.556*(j-3),y-6.142) for x,y in line],.219,.358)
    return finish(s,"artemis-transfer-banner",parent,(0,-L,37.73))

def panel(s,key,a,b,z,t,y=0,pitch=1*ft,gauge=.021):
    """Formed aluminium, corrugations running continuously between flashings."""
    if b-a<.03 or t-z<.01:return
    rect(s,key,a,y,z,b,y+.146,t)
    n=max(1,round((b-a)/pitch))
    step=(b-a)/n
    for i in range(n):
        x=a+(i+.5)*step
        rib=[(x+u*step,y+v*gauge) for u,v in [(-.19,.002),(-.124,-.905),(.1,-1),(.179,.002)]]
        loft(s,key,[[(u,v,h) for u,v in rib] for h in (z+.003,t-.003)],closed=False,smooth=False)
    for k in range(1,ceil((t-z)/5.546)):
        h=z+k*5.546
        if h+.036<t:
            rect(s,key,a,y-gauge-.029,h,b,y+.039,h+.034)

def lightsheet(s,a,b,z,t,y=0,clear=False):
    rect(s,"air",a,y+.033,z,b,y+.228,t)
    nx=max(1,round((b-a)/.918))
    nz=max(1,round((t-z)/3.774))
    for j in range(nz):
        for i in range(nx):
            w=(b-a)/nx
            x=a+i*w
            h=(t-z)/nz
            key="vision" if clear else "translucent"+str((i//3+j*7+i//5)%5)
            rect(s,key,x+.014,y,z+j*h+.019,x+w-.014,y+.064,z+(j+1)*h-.019)
    for i in range(nx+1):
        x=a+i*(b-a)/nx
        box(s,"lightsteel",(x,y,(z+t)/2),(.026,.074,t-z))
    for i in range(nz+1):
        box(s,"rail",((a+b)/2,y-.011,z+i*(t-z)/nz),(b-a,.115,.047))
    for x in (a,b):
        box(s,"white-al",(x,y,(z+t)/2),(.258,.227,t-z))

def vent(s,x,y,z,w=2.638,h=1.357):
    box(s,"white-al",(x,y-.096,z),(w+.15,.303,h+.15))
    box(s,"air",(x,y-.231,z),(w,.135,h))
    for k in range(ceil(h/.138)):
        u=z+((k+.5)/ceil(h/.138)-.5)*h
        box(s,"lead",(x,y-.327,u),(w-.063,.167,.053),0,0,.578)
    for j in range(1,ceil(w/.723)):
        box(s,"rail",(x+w*(j/ceil(w/.723)-.5),y-.377,z),(.039,.088,h))

def safety(s,a,b,paint="rail",h=1.087):
    p,q=Vector(a),Vector(b)
    up=Vector((0,0,h))
    for z in (.04,.56,1):
        if z==.04:
            beam(s,paint,p+up*z,q+up*z,.033,.089)
        else:rod(s,paint,p+up*z,q+up*z,.025,8)
    for v in circle(0,1,ceil((q-p).length/1.733)):
        u=p.lerp(q,v)
        box(s,"darkmetal",u+up*.043,(.18,.17,.083))
        rod(s,paint,u,u+up,.027,8)

def access(s,x,y=0,w=2.135,z=0):
    box(s,"track",(x,y-.051,z+1.24),(w+.309,.265,2.48))
    for d in [-1,1]:
        box(s,"shadow-pan",(x+w*d/4,y-.218,z+1.164),(w/2-.023,.139,2.283))
        box(s,"vision",(x+w*d/4,y-.304,z+1.634),(w/2-.295,.046,.604))
        rod(s,"anodised",(x+.146*d,y-.373,z+.874),(x+.146*d,y-.373,z+1.187),.027,8)
        t=x+d*(.466+w/2)
        drum(s,"hazard",.063,z+.01,z+1.04,12,(t,y-.94,0),.01)
        drum(s,"gasket",.068,z+.87,z+.961,12,(t,y-.94,0))
        box(s,"lightsteel",(x+d*w/2,y-.364,z+2.507),(.156,.788,.14))
    box(s,"white-al",(x,y-.731,z+2.693),(w+.895,1.628,.136))
    box(s,"low-voltage",(x,y-.77,z+2.593),(.64,.135,.073))
    box(s,"blue",(x+.632+w/2,y-.102,z+1.742),(.81,.123,.741))
    for j in range(3):box(s,"orbit",(x+.632+w/2,y-.164,z+1.893-j*.093),(.524,.038,.049))

def frame(s,a,b,z,t,y,thick,mat="track"):
    for x in [a,b]:
        box(s,mat,(x,y,(z+t)/2),(thick,thick,t-z+thick))
    for u in [z,t]:
        box(s,mat,((a+b)/2,y,u),(b-a-thick,thick,thick))

def leaf(parent,number):
    s=skin()
    w=SPAN/4
    rect(s,"track",-w/2,.621,.003,w/2,1.032,TRACK-.016)
    panel(s,"weathered" if number%2 else "mid-metal",-w*.5+.13,w*.5-.13,.127,TRACK-.114,.324,.2133,.03)
    for x in [-w*.5+.117,w*.5-.117]:
        box(s,"rail",(x,.288,TRACK*.5),(.224,.278,TRACK-.041))
        box(s,"lightsteel",(x,.144,TRACK*.5),(.072,.079,TRACK-.036))
        for j in range(27):
            box(s,"track",(x,.114,.663+1.274*j),(.116,.058,.091))
    for z in [.129,TRACK-.145,TRACK-1.136]:
        box(s,"lead",(0,.243,z),(w,.355,.176))
    if number in (1,2):
        for i in range(4):
            for j in range(4):
                vent(s,(i-1.5)*2.478,.284,5.09+j*1.986,2.115,1.689)
        for i in range(5):
            box(s,"outer-rib",((i-2)*2.485,.087,7.795),(.197,.191,8.682))
    for x in (-4.17,4.17):
        box(s,"darkmetal",(x,.124,.657),(.864,.478,1.056))
        box(s,"rail",(x,-.062,.717),(.649,.266,.762))
        rod(s,"rollers",(x,-.287,.578),(x,.086,.578),.217,18)
    return finish(s,"sliding-panel-"+str(number+1),parent,((number-1.5)*w,0,0),leafWidth=w)

def overhead(parent,index):
    s=skin()
    h=(HEAD-TRACK)/7
    half=OPEN/2
    rect(s,"rollers",-half,.2,.039,half,.852,h-.046)
    panel(s,"fold"+str(index%5),-half+.006,half-.006,.165,h-.193,.041,.232,.022)
    for a in [-1,1]:
        box(s,"rail",((half-.092)*a,-.041,h*.5),(.164,.325,h))
    # Hinged overlapping head seals and tension members on the reverse.
    for z,key,v in [(.12,"darkmetal",.352),(.343,"track",.205),(h-.086,"rail",.122)]:
        box(s,key,(0,.061,z),(OPEN,.406,v))
    for j in range(6):
        x=(j-2.5)*OPEN/6
        box(s,"track",(x,.221,.348),(.762,.732,.573))
        for d in [-1,1]:
            rod(s,"steel",(x+d*.216,-.186,.37),
                (x+d*.216,-.219,.37),.043,9)
        beam(s,"steelwork",(x-1.79,.874,.227),(x+1.79,.874,h-.274),.094,.175)
    return finish(s,"lift-panel-"+str(index+1),parent,(0,-3.738-index*.079,TRACK+index*h),liftHeight=h)

def bay(parent,which):
    root=node("high-bay-"+str(which),parent,(-C if which in (1,4) else C,0,0),opening=HEAD)
    s=skin()
    for i in range(4):leaf(root,i)
    for i in range(7):overhead(root,i)
    inner=OPEN/2
    width=14.637
    panel(s,"mid-metal",-width,width,HEAD,H,-5.814,.289,.022)
    for d in (-1,1):
        v=d*width
        t=d*inner
        a,b=sorted((v,t))
        panel(s,"mid-metal",a,b,TRACK,HEAD,-5.814,.287,.019)
        rect(s,"smoke",v-.126,-5.817,TRACK,v+.126,.21,H)
        rect(s,"shadow-pan",t-.142,-5.827,TRACK,t+.142,.52,HEAD)
        box(s,"lightsteel",(v,-5.84,(TRACK+H)/2),(.134,.123,H-TRACK))
        box(s,"lightsteel",(t,-5.84,(TRACK+HEAD)/2),(.19,.183,HEAD-TRACK))
        for j in range(3):
            x=t+d*.19
            box(s,"track",(x,-4.27-.507*j,(TRACK+HEAD)/2),(.42,.206,HEAD-TRACK-.3))
        for j in range(39):
            z=TRACK+1.368+2.645*j
            box(s,"rail",(t+.12*d,-4.795,z),(.387,1.782,.126))
        x=(width+inner)*.5*d
        for j in range(10):
            z=TRACK+j*11.455+3.572
            box(s,"track",(x,-5.841,z),(.671,.086,.545))
            box(s,"weathered",(x,-5.905,z),(.592,.058,.481))
        # Covered trolley galleries project past both inner and outer jambs.
        box(s,"rollers",(d*20.092,-2.897,TRACK+1.785),(18.19,5.841,3.526))
        for k in range(12):
            x=d*(11.727+k*1.52)
            box(s,"lead",(x,-5.834,TRACK+1.79),(1.484,.124,2.873))
        box(s,"outer-rib",(d*20.107,-5.873,TRACK+3.542),(18.266,.21,.151))
        box(s,"rail",(d*20.107,-5.867,TRACK+.093),(18.213,.181,.146))
        for i in range(11):
            x=d*(12.066+i*1.602)
            beam(s,"steelwork",(x,-.522,TRACK-.166),(x,-5.636,TRACK-.166),.184,.288)
    rect(s,"smoke",-width,-5.821,H-.687,width,.416,H)
    rect(s,"rail",-inner,-5.812,HEAD-.127,inner,.211,HEAD+.122)
    for j in range(3):
        box(s,"track",(0,-.157-j*.347,.026),(SPAN+3,.097,.052))
        box(s,"rail",(0,-.172-j*.347,.058),(SPAN+3,.032,.028))
    for j in range(7):
        x=-inner+(j+.5)*OPEN/7
        for z in [HEAD+3.682,H-4.961]:
            box(s,"outer-rib",(x,-5.84,z),(.037,.077,.089))
    finish(s,"lift-guides-and-head-house",root)

def vent_stack(s,x,y,z):
    drum(s,"rail",.337,z,z+.479,24,(x,y,0),.046)
    drum(s,"rollers",.285,z+.47,z+.661,24,(x,y,0))
    drum(s,"white-al",.481,z+.62,z+.857,24,(x,y,0),.066)

def deck(s,a,b,c,d,z):
    """Roofing rolls with parapet metal, expansion joints and drain sumps."""
    rect(s,"blacktop",a,c,z-.284,b,d,z-.148)
    nw=max(1,round((b-a)/2.79))
    nh=max(1,round((d-c)/7.36))
    u=(b-a)/nw
    v=(d-c)/nh
    stream=[427]
    for i in range(nw):
        for j in range(nh):
            x,y=a+i*u,c+j*v
            rect(s,"bitumen"+str(int(sample(stream,0,5))),x+.009,y+.006,z-.162,x+u-.009,y+v-.006,z-.074)
            if z<LOW+1:
                # Partial replacement rolls on the exposed sections.
                for k in range(4):
                    if sample(stream)>.31:continue
                    lx=x+sample(stream,.032,u*.392)
                    ly=y+k*v/4+.037
                    tint="joint" if sample(stream)>.51 else "bitumen2"
                    rect(s,tint,lx,ly,z-.086,x+u-.036,ly+v*.21,z-.067)
            if j%3==1 and i%5==2:
                box(s,"blacktop",(x+.392*u,y+.392*v,z-.071),(u*.664,.719,.029))
        if i%7==0:
            rect(s,"lead",a+u*i-.055,c+.2,z-.131,a+u*i+.055,d-.2,z-.029)
    for y in [c,d]:
        rect(s,"rail",a-.056,y-.082,z-.281,b+.056,y+.082,z+.022)
        for j in range(floor((b-a)/14.752)):
            x=a+3.274+j*14.752
            box(s,"air",(x,y+.866*(1 if y==c else -1),z-.061),(.637,.465,.034))
    for x in [a,b]:
        rect(s,"rail",x-.082,c,z-.281,x+.082,d,z+.022)

def roller(s,x,y,w,h):
    rect(s,"inside",x-w/2-.125,y-.089,0,x+w/2+.125,y+.122,h+.093)
    rect(s,"rollers",x-w/2,y-.173,.088,x+w/2,y-.082,h-.014)
    for k in range(1,round(h/.159)):
        box(s,"weathered",(x,y-.18,k*.159),(w,.037,.038))
    for d in [-1,1]:
        box(s,"rail",(x+d*(w/2+.084),y-.18,h/2),(.206,.344,h))
        t=x+(w/2+.513)*d
        drum(s,"hazard",.091,.002,1.324,14,(t,y-.519,0),.037)
        drum(s,"gasket",.094,.926,1.053,14,(t,y-.519,0))
        box(s,"track",(x+w/2*d,y-.207,h+.22),(.47,.329,.461))
        box(s,"low-voltage",(x+w/2*d,y-.385,h+.22),(.35,.072,.279))
    box(s,"rail",(x,y-.157,h+.096),(w+.211,.362,.142))

def rollout(parent,d):
    east=d>0
    p=node("east-rollout" if east else "west-rollout",parent,(W*d,Y,0),pi/2*d)
    s=skin()
    for i in ((1,3) if east else (2,4)):
        bay(p,i)
    for z,t,u in [(0,TRACK,SPAN/2),(TRACK,H,14.63)]:
        for a,b in [(-FW,-C-u),(-C+u,C-u),(C+u,FW)]:
            panel(s,"white-al",a,b,z,t)
            if z==0:
                rect(s,"precast",a,-.06,.01,b,.48,.384)
    for i in [-1,1]:
        vent(s,i*(C+20.41),0,40.34,3.93,1.72)
        vent(s,i*9.73,0,40.34,3.93,1.72)
        for j in range(2):
            x=C*i+(1-j*2)*(SPAN/2+.26)
            box(s,"track",(x,-.09,TRACK/2),(.516,.311,TRACK))
            box(s,"rail",(x,-.29,TRACK/2),(.435,.112,TRACK))
            for z in [.716,1.098,1.48,1.862]:
                box(s,"hazard",(x,-.358,z),(.417,.067,.171))
    vent(s,-50.89*d,0,48.624,3.89,1.78)
    for k in range(3):
        vent(s,-14.49*d,0,95.272+k*11.522,1.685,1.531)
    for x in [1.77*d,56.404*d,63.287*d]:
        access(s,x)
        vent(s,x,0,6.337,1.936,1.169)
    for i in [-1,1]:
        for j in range(2):
            x=i*(FW-2.465-j*.347)
            rod(s,"outer-rib",(x,-.132,.12),(x,-.132,H-.361),.096,8)
            for z in range(2,159,5):
                box(s,"rail",(x,-.117,z),(.23,.308,.096))
    finish(s,"rollout-jambs-and-personnel-doors",p)

def outer_shell(root):
    s=skin()
    rect(s,"inside",-W+1.37,J+.143,.011,W-1.37,L-.292,H-.21)
    for d in [-1,1]:
        rollout(root,d)
        a,b=sorted((W*d,32.389*d))
        panel(s,"white-al",a,b,0,H,J)
        a,b=sorted((32.389*d,THROAT*d))
        panel(s,"smoke",a,b,0,H,J)
        a,b=sorted((THROAT*d,14.161*d))
        panel(s,"linen",a,b,LOW,138.283,J)
        for x in [70.012,75.302]:access(s,d*x,J)
        frame(s,68.29*d-2.821,68.29*d+2.821,7.73,12.43,J-.179,.327,"rail")
        lightsheet(s,d*68.29-2.775,d*68.29+2.775,7.96,12.304,J-.304,True)
        box(s,"joint",(68.29*d,J-.692,7.537),(6.344,1.417,.43))
    panel(s,"smoke",-THROAT,THROAT,138.283,H,J)
    panel(s,"linen",-14.161,14.161,126.74,138.283,J)
    lightsheet(s,-14.161,14.161,LOW,126.74,J+.034)
    flag(root)
    stars_and_orbits(root)
    finish(s,"translucent-south-curtain",root)
    rear=node("north",root,(0,L,0),pi)
    s=skin()
    for d in [-1,1]:
        a,b=sorted((d*32.389,d*W))
        panel(s,"white-al",a,b,0,H)
        for x in [40.197,63.436]:
            access(s,x*d)
            vent(s,x*d,0,11.914,4.07,2.533)
        a,b=sorted((d*14.021,d*32.389))
        panel(s,"smoke",a,b,0,H)
        for j in range(5):
            vent(s,17.51*d,0,25.12+23.23*j,2.916,1.793)
        a,b=sorted((d*30*ft,d*14.021))
        lightsheet(s,a,b,.203,21.124,-2.785)
        box(s,"smoke",(d*14.021,-1.391,10.622),(.266,2.799,21.244))
    panel(s,"linen",-14.021,14.021,21.124,47.361)
    lightsheet(s,-14.021,14.021,47.361,47.361+136*ft)
    panel(s,"linen",-14.021,14.021,47.361+136*ft,H)
    for i in range(4):
        x=(i-2)*15*ft
        panel(s,"mid-metal",x,x+15*ft,.026,60*ft,-2.751)
        box(s,"rail",(x,-2.846,30*ft),(.192,.281,60*ft))
    panel(s,"shadow-pan",-30*ft,30*ft,60*ft,21.124,-2.785)
    deck(s,-14.06,14.06,-2.862,.01,21.248)
    finish(s,"north-transfer-gate",rear)

def transfer(root):
    p=node("low-bay",root,(0,-L,0))
    s=skin()
    T=J+L
    # The transfer aisle is open to grade. Omit the load in the photo.
    a=8.485
    b=14.431
    t=28.092
    rect(s,"inside",-THROAT+.109,.14,t,THROAT-.109,T,LOW-.254)
    for d in [-1,1]:
        u,v=sorted((a*d,THROAT*d))
        rect(s,"inside",u,.156,.009,v,T,t)
        u,v=sorted((b*d,THROAT*d))
        panel(s,"white-al",u,v,0,LOW)
        u,v=sorted((a*d,b*d))
        lightsheet(s,u,v,.14,t)
    panel(s,"linen",-b,b,58.863,LOW)
    lightsheet(s,-b,b,t,58.863)
    box(s,"inside",(11.327,-.113,2.102),(3.87,.217,4.204))
    access(s,11.327,-.218,2.874)
    box(s,"ink",(17.772,-.228,6.806),(6.144,.54,3.934))
    for j in range(6):
        box(s,"lead",(17.71,-.461,2.629-j*.192),(2.821-j*.248,.92,.121))
    for j in range(3):
        box(s,"rail",(-10.525-j*8.516,-.393,28.367),(.146,1.85,1.03))
    box(s,"smoke",(-11.899,-.871,28.303),(40.786,2.149,1.146))
    for i in range(5):
        box(s,"shadow-pan",(-11.899,-1.943,27.872+.201*i),(40.749,.099,.076))
    box(s,"linen",(-11.899,-.898,28.925),(40.87,2.372,.155))
    for i in range(8):
        box(s,"track",(-29.021+5.065*i,-.724,27.711),(.547,.769,.159))
        box(s,"low-voltage",(-29.021+5.065*i,-.819,27.616),(.469,.453,.048))
    for d in [-1,1]:
        a1=THROAT
        b1=32.389
        u,v=sorted((a1*d,b1*d))
        rect(s,"smoke",u+.04,.112,.001,v-.04,T,36.637)
        panel(s,"smoke",u,v,0,36.741)
        deck(s,u,v,0,T,36.883)
        # Equipment housing, longitudinal light strips, service walkway.
        for x in [a1*d+.972*d,b1*d-1.439*d]:
            for y in [5.36,28.29,68.9]:vent_stack(s,x,y,36.777)
        rect(s,"shadow-pan",u+.619,34.707,36.767,v-.433,40.141,38.394)
        deck(s,u+.592,v-.415,34.671,40.188,38.493)
        u,v=sorted((b1*d,FW*d))
        rect(s,"linen",u+.064,.062,.006,v-.064,T,16.114)
        panel(s,"white-al",u,v,0,16.271)
        deck(s,u,v,0,T,16.437)
        vent(s,34.974*d,0,13.056,1.793,2.764)
        access(s,d*47.194,0,1.971)
        roller(s,d*34.642,0,3.041,3.911)
        roller(s,d*57.204,0,4.921 if d>0 else 8.498,3.001 if d>0 else 5.048)
        u,v=sorted((32.392*d,49.174*d))
        rect(s,"joint",u,11.7,16.376,v,54.276,21.938)
        panel(s,"shadow-pan",u,v,16.342,21.977,11.671)
        deck(s,u,v,11.656,54.367,22.059)
        for j in range(7):
            vent_stack(s,u+2.883+11.842*(j%2),13.42+j*6.164,21.975)
        vent(s,d*41.979,11.671,19.669,1.856,2.107)
        wall=node("low-east" if d==1 else "low-west",p,az=d*pi/2)
        wallskin=skin()
        left,right=sorted((0,d*T))
        panel(wallskin,"linen",left,right,0,16.383,-FW)
        panel(wallskin,"smoke",left,right,16.42,36.734,-32.389)
        panel(wallskin,"white-al",left,right,36.807,LOW,-THROAT)
        panel(wallskin,"weathered",*sorted((d*11.7,d*54.276)),16.391,21.955,-49.202)
        access(wallskin,d*49.979,-FW)
        access(wallskin,d*69.628,-FW)
        for j in [1.102,17.74,35.514,61.38,T-1.434]:
            for z0,z1,x in [(0,16.296,FW),(36.88,42.676,THROAT)]:
                rod(wallskin,"joint",(d*j,-x-.187,z0),(d*j,-x-.187,z1),.118,10)
        for j in range(9):
            box(wallskin,"rail",((j+1)*d*T/10,-THROAT-.123,42.651),(.453,.309,.337))
        rod(wallskin,"rail",(left+.21,-THROAT-.075,42.651),(right-.21,-THROAT-.075,42.651),.042,9)
        finish(wallskin,"stepped-service-walls",wall)
    deck(s,-THROAT,THROAT,0,T,LOW)
    finish(s,"receiving-platforms",p)
    s=skin()
    panel(s,"smoke",-25.486,-8.479,.063,27.931,-1.176,.218)
    for j in range(6):
        for k in range(4):
            vent(s,-23.977+j*2.818,-1.175,3.636+1.459*k,2.677,1.368)
    for j in range(7):
        box(s,"shadow-pan",(-25.36+2.806*j,-1.359,13.839),(.176,.251,27.667))
    for j in range(6):
        box(s,"darkmetal",(-23.967+j*2.811,-1.278,.442),(.488,.557,.839))
        rod(s,"rollers",(-23.967+j*2.811,-1.492,.396),(-23.967+j*2.811,-1.593,.396),.271,22)
    for j in range(2):
        box(s,"track",(-8.335,-.769-j*.451,.025),(34.754,.108,.05))
    finish(s,"part-open-transfer-door",p)
    s=skin()
    rect(s,"tarmac",-a,.218,.007,a,T,.081)
    for d in [-1,1]:
        x=d*(a-.321)
        rect(s,"lane",x-1.262*d-.056,.181,.081,x-1.262*d+.056,T,.094)
        for j in range(10):
            y=2.001+7.977*j
            for v in [x-.271,x+.271]:
                box(s,"steelwork",(v,y,t/2),(.098,.836,t))
            box(s,"steelwork",(x,y,t/2),(.485,.128,t))
            box(s,"hazard",(x,y,1.051),(.764,.929,1.956))
            for k in range(4):
                z=.294+k*6.93
                beam(s,"track",(x,y,z),(x,y+7.977,z+6.93),.131,.249)
                beam(s,"steelwork",(x,y+7.977,z),(x,y,z+6.93),.122,.231)
                box(s,"rollers",(x,y,z),(.195,.989,.544))
                box(s,"steelwork",(x,y+3.979,z),(.176,7.977,.194))
            box(s,"track",(x-.864*d,y,24.285),(.589,.864,.36))
            box(s,"low-voltage",(x-.864*d,y,24.086),(.549,.734,.066))
            box(s,"track",(x-d*.933,y+3.979,13.667),(2.336,7.977,.245))
            beam(s,"track",(x,y,11.116),(x-1.933*d,y,13.643),.193,.231)
            safety(s,(x-2.041*d,y,13.769),(x-2.041*d,y+7.978,13.769),"hazard")
        for j in range(9):
            u=x-1.155*d
            drum(s,"hazard",.113,.09,1.294,12,(u,2.713+j*7.978,0))
            drum(s,"gasket",.116,.899,1.073,12,(u,2.713+j*7.978,0))
    finish(s,"transfer-aisle-trusses",p)
    artemis_banner(root)

def beacon(s,x,y,z):
    drum(s,"darkmetal",.133,z,z+.442,12,(x,y,0))
    drum(s,"beacon",.116,z+.439,z+.714,12,(x,y,0),.051)
    ring(s,"rail",.129,z+.635,.009,14,6,(x,y,0))


def roof_service(s):
    # Safety rails and a small access gantry over the south door. Slatted
    # flooring, knock-out panels and a return ladder are visible from grade.
    for x,y,z in [(15.224,-L+.422,LOW),(-16.946,J-2.78,LOW),(-42.941,L-1.98,H)]:
        rect(s,"steelwork",x-2.861,y-.57,z+.169,x+2.861,y+1.486,z+.407)
        for j in range(33):
            box(s,"rail",(x-2.758+j*.172,y+.463,z+.463),(.119,2.047,.116))
        for i in [-1,1]:
            safety(s,(x+i*2.678,y-.411,z+.504),(x+i*2.678,y+1.313,z+.504))
            for v in [-.328,1.276]:
                box(s,"steelwork",(x+i*2.736,y+v,z+.065),(.193,.184,.309))
        safety(s,(x-2.649,y+1.313,z+.504),(x+2.649,y+1.313,z+.504))
        safety(s,(x-2.649,y-.411,z+.504),(x+1.566,y-.411,z+.504))
        if y< -L+1:
            for d in [-1,1]:
                u=x+2.12+d*.345
                rod(s,"lead",(u,-L-.415,z-3.223),(u,-L-.415,z+1.389),.041,10)
                for k in range(4):
                    rod(s,"rail",(u,-L-.415,z-2.89+k*.871),(u,-L+.01,z-2.89+k*.871),.027,8)
            for k in range(13):
                rod(s,"steelwork",(x+1.772,-L-.415,z-3.091+k*.277),(x+2.476,-L-.415,z-3.091+k*.277),.023,8)
    # A small observation balcony on the north elevation. Its framing
    # and level are approximate, based on the historic exterior.
    z=138.569
    rect(s,"rollers",-15.13,L-.213,z-.559,15.13,L+2.571,z)
    safety(s,(-14.987,L+2.435,z),(14.987,L+2.435,z))
    for d in [-1,1]:
        safety(s,(d*14.987,L+.161,z),(d*14.987,L+2.435,z))
        box(s,"lead",(12.431*d,L+.087,z+1.355),(2.486,.431,2.712))
        box(s,"vision",(12.431*d,L+.292,z+1.631),(1.514,.072,1.127))
    for j in range(10):
        x=(j-4.5)*3.231
        beam(s,"steelwork",(x,L,z-3.431),(x,L+2.377,z-.572),.245,.22)
        box(s,"darkmetal",(x,L+.087,z-3.159),(.42,.311,1.146))
    for d in [-1,1]:
        # Run-off streaks below the upper roof drains and lighting posts.
        for j in range(4):
            x=(12.142+j*1.611)*d
            u=-L-.032
            w=.091+abs(sin(12.372*j+x))*.192
            solid(s,"joint",[(x-w,u,LOW-.017),(x+w*.51,u,LOW-2.073+.641*sin(x)),(x+w,u,LOW-.054)])
            box(s,"rollers",(x,u-.013,LOW-.151),(.551,.317,.285))
        for j in range(5):
            x=d*(38.125+j*5.773)
            y=-L-.087
            rod(s,"outer-rib",(x,y,.249),(x,y,5.701),.067,9)
            box(s,"joint",(x,y,5.436),(.327,.401,.471))
            box(s,"rail",(x,y-.292,5.521),(.631,.477,.172),0,.038,.167)
            box(s,"low-voltage",(x,y-.424,5.429),(.472,.27,.078))
            box(s,"lead",(x,y,1.311),(.681,.533,1.089))
            for j2 in range(3):
                rod(s,"rail",(x+.141*j2,y,1.207),(x+.141*j2,y,.04),.035,8)

def aerials(root):
    s=skin()
    deck(s,-W,W,J,L,H)
    roof_service(s)
    # Equipment plinths and access buildings behind the south parapet.
    for x,y,w,d,h in [(-18.987,J+8.104,6.562,7.232,2.611),(16.152,J+9.648,6.16,7.34,3.064),
                       (31.481,L-14.213,10.416,6.821,3.296),(-11.901,L-4.803,6.603,5.812,2.932),
                       (58.336,39.281,11.638,7.567,2.481),(-58.336,39.281,11.638,7.567,2.481)]:
        rect(s,"linen",x-w/2,y-d/2,H-.143,x+w/2,y+d/2,H+h-.23)
        panel(s,"linen",x-w/2,x+w/2,H-.043,H+h,y-d/2-.051)
        vent(s,x-w*.235,y-d*.5-.121,H+1.435,1.628,.987)
        access(s,x+w*.232,y-d*.5-.083,1.342,H-.08)
        deck(s,x-w/2,x+w/2,y-d/2,y+d/2,H+h+.166)
        for k in [-1,1]:vent_stack(s,x+w*.3*k,y,H+h+.094)
    for d in [-1,1]:
        for n in [J+1.891,L-1.891]:
            x=(W-2.264)*d
            rect(s,"rollers",x-1.978,n-1.371,H-.087,x+1.978,n+1.371,H+.721)
            safety(s,(x-1.783,n-1.118,H+.684),(x+1.783,n-1.118,H+.684))
            safety(s,(x-1.783,n+1.118,H+.684),(x+1.783,n+1.118,H+.684))
            beacon(s,x,n,H+.711)
            rod(s,"steelwork",(x,n+.371,H+.44),(x,n+.371,H+3.679),.038,8)
        for k in (-1,1):
            n=Y+k*C
            x=(W+2.69)*d
            deck(s,x-2.709,x+2.709,n-14.57,n+14.57,H)
            safety(s,(x+2.28*d,n-14.141,H),(x+2.28*d,n+14.141,H))
            for j in range(9):
                xx=x-2.257*d
                y=n+(j-4)*3.032
                box(s,"lead",(xx,y,H+.227),(1.103,2.779,.548))
                box(s,"rail",(xx,y,H+.537),(1.177,2.849,.082))
                for h in [-1,1]:
                    box(s,"weathered",(xx-.53*d,y+h*.669,H+.242),(.172,.677,.327))
            beacon(s,x+1.974*d,n,H-.041)
            for j in range(12):vent_stack(s,62.731*d,n-11.96+2.15*j,H-.082)
        for x in [18.984,61.412]:
            for k in [0,1]:
                rod(s,"lead",((x+.464*k)*d,J+.104,H+.158),((x+.464*k)*d,L-.125,H+.158),.105,10)
            for j in range(33):
                box(s,"rollers",((x+.233)*d,J+1.07+4.135*j,H+.005),(.94,.177,.168))
    # Long, narrow monitoring deck above the meatball. Single antennae on
    # the two roofs are approximated from the skylines of the two photographs.
    rect(s,"steelwork",30.329,J+.717,H+2.22,52.176,J+4.98,H+2.696)
    for j in range(7):
        x=30.679+3.489*j
        for y in [J+.901,J+4.848]:
            box(s,"track",(x,y,H+1.275),(.184,.19,2.748))
            if j<6:
                for z in [0,2.381]:
                    beam(s,"steelwork",(x,y,H+z),(x+3.489,y,H+2.381-z),.131)
        vent_stack(s,x,J+3.549,H+2.686)
        if j in [0,3,6]:
            rod(s,"steelwork",(x,J+2.11,H+2.561),(x,J+2.11,H+5.106),.112,12)
            box(s,"rollers",(x,J+2.12,H+4.498),(.652,.54,.644))
            for k in range(6):
                u=x+(k-2.5)*.387
                rod(s,"rail",(u,J+1.871,H+4.782),(u,J+2.591,H+4.782),.024,8)
    for y in [J+1,J+4.83]:safety(s,(30.404,y,H+2.641),(51.997,y,H+2.641))
    for x,y,z,h in [(-59.248,J+1.394,H,6.052),(-29.815,J+4.196,H,7.841),(9.91,J+7.921,H,11.74),
                    (19.21,J+14.722,H,9.601),(66.239,J+3.198,H,5.288),(-18.83,L-8,H,8.932),
                    (62.92,L-3,H,6.071),(-45.21,73.324,H,9.351),(15.025,-L+1.449,LOW,5.472),
                    (-17.42,J-2.537,LOW,4.081)]:
        box(s,"lead",(x,y,z+.301),(1.931,1.507,.766))
        for i in range(3):
            a=i*tau/3
            def foot(theta,level):
                r=.462-.211*level/8
                return (x+r*cos(theta),y+r*sin(theta),z+.329+level*h*.079)
            rod(s,"rail",foot(a,0),foot(a,8),.054)
            for k in range(8):
                rod(s,"steelwork",foot(a,k),foot(a+tau/3,k+1),.022,7)
                rod(s,"lead",foot(a,k+1),foot(a+tau/3,k+1),.027,7)
            rod(s,"rail",foot(a,7),(x+cos(a)*h*.44,y+sin(a)*h*.44,z-.039),.009,6)
        rod(s,"steelwork",(x,y,z+.237),(x,y,z+h),.062,8)
        beacon(s,x,y,z+h*.625)
    finish(s,"roofs-and-lightning-masts",root)

def build(root):
    palette()
    root["year"]=2024
    root["highBayRoof"]=H
    root["lowBayRoof"]=LOW
    root["highBayWidth"]=W*2
    root["nominalLength"]=L*2
    root["liftHeight"]=HEAD
    outer_shell(root)
    transfer(root)
    aerials(root)
