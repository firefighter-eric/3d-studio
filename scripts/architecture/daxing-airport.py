"""Beijing Daxing (PKX), opening configuration. All coordinates in metres.
The radial drawing frame is east/north/up. Place each group facing the
viewer from the north forecourt. The terminal and its fixed and moving
passenger bridges are measured separately. Sources accompany this study.
"""
from mathutils.geometry import delaunay_2d_cdt
UP=Vector((0,0,1))
PHI=pi/3
S3=sqrt(3)
TIP=638.0
# The horizontal end rounds are tangent to both edges. The diagonal
# pier crowns must reach 572 m east and west, 358 m north of the origin.
CR=(996-572*S3)/((S3-1)*(S3/2-.5))
CW=2*(572-TIP*S3/2+CR*(S3-1)/2)
RT=656.193
RW=66.91
RR=27.642
APEX=50
HEIGHTS=(.145,5.731,10.564,15.394,20.243,25.252)
SOURCE=[194321]

def point(x,y,z=0):return Vector((x,y,z))
def plane(p):return point(p.x,p.y)
def lev(p,z):return point(p.x,p.y,z)
def vec(i):return point(sin(i*PHI),cos(i*PHI))
def right(p):return point(p.y,-p.x)
def along(i,s,t=0,z=0):return vec(i)*s+right(vec(i))*t+UP*z
def slide(p,q,u):return p+(q-p)*u
def sat(u):return max(0,min(1,u))
def blend(u):
    u=sat(u)
    return u*u*(3-2*u)
def bell(x,w):return exp(-(x/w)**2)
def capangle(p):return atan2(p.x,p.y)
def at_angle(a,r,z=0):return point(r*sin(a),r*cos(a),z)
def azimuth(d):return atan2(d.y,d.x)
def dist(a,b):return (a-b).length
def span(a,b,c,d,n=24):
    line=[]
    for t in circle(0,1,n):
        u=1-t
        line.append(a*(u*u*u)+b*(3*u*u*t)+c*(3*u*t*t)+d*(t*t*t))
    return line

def pair(g,name,s):
    obj=finish(s,name,g)
    repeat(obj,g,scale=(-1,1,1))
    return obj

def group(parent,name):return node(name,parent,az=pi)
def mirror(line):return [point(-p.x,p.y,p.z) for p in reversed(line)]

# A pier returns tangentially into a valley, with a second family of
# curves between the two northern piers and landside check-in facade.
def branch(i,sign,metal=True):
    tip,w,r=(RT,RW,RR) if metal else (TIP,CW,CR)
    a=205.38 if metal else 188.3
    flag=i==1 and sign<0
    line=[]
    if flag and metal:
        line=span(point(0,236.513),point(69.754,236.513),point(122.38,253.811),
                  point(189.481,262.623),42)
        line.extend(span(line[-1],point(248.54,270.37),point(329.628,271.306),
                         point(393.742,294.498),37)[1:])
        line.extend(span(line[-1],point(447.438,313.891),point(482.753,347.494),
                         along(i,tip-r,-w),34)[1:])
    else:
        def pos(s,d):return along(i,s,sign*d)
        if flag:
            line=span(point(0,205.287),point(67,205.287),point(128.79,218.769),point(177.848,232.115),32)
            line.extend(span(line[-1],point(219.338,243.991),point(221.959,190.399),pos(307,26.735),30)[1:])
            line.extend(span(line[-1],pos(324,24.8),pos(345,23.498),pos(370,23.498),12)[1:])
        else:
            p=pos(a*S3/2,a/2)
            core=28.469 if metal else 23.498
            line=span(p,pos(a*S3/2+31.29,a/2-31.29*S3),
                      pos(264.47,core+(5.53 if metal else 0)),pos(387 if metal else 370,core),52)
        d=28.469 if metal else 23.498
        line.extend(span(line[-1],pos(543.26 if metal else 529.54,d),pos(tip-r-(54.18 if metal else 53.31),w),pos(tip-r,w),52)[1:])
    for t in circle(0,pi/2,24)[1:]:
        line.append(along(i,tip-r+r*sin(t),sign*(w-r+r*cos(t))))
    return line

def pier_outline(i,metal):
    l=branch(i,-1,metal)
    r=branch(i,1,metal)
    return l+[slide(l[-1],r[-1],f) for f in circle(0,1,16)[1:-1]]+r[::-1]

def side_line(metal):
    return pier_outline(1,metal)+pier_outline(2,metal)[1:]+pier_outline(3,metal)[1:(-len(branch(3,1,metal))-7)]

def aperture(i,s):
    # Half widths of the six radial roof lights and the flared openings
    # above the five open-air courtyards at the ends of the airside piers.
    if i==0:
        return 5.08+7.67*blend((s-171)/64)
    return 5.086+1.806*blend((s-97)/315)+19.151*blend((s-401)/271)

def bubble(i,which=0):
    if which==1:return point(125.37,144.66),.73,29.656,14.711
    if which==2:return point(309.192,250.156),1.931,18.275,12.392
    return along(i+.5,100.47),i*PHI+PHI/2,19.88,14.378

def ovalpt(form,a,scale=1):
    p,rot,r,w=form
    d=at_angle(rot,1)
    return p+d*(r*cos(a)*scale)+right(d)*(w*sin(a)*scale)

def roof_z(p):
    x,y=abs(p.x),p.y
    angle=atan2(x,y)
    r=hypot(x,y)
    a=round(angle/PHI)*PHI
    t=x*cos(a)-y*sin(a)
    # Crest above the central skylight, secondary crests at both
    # departures canopies, and a drooping lip around each ovoid.
    z=22.917+21.581*bell(r,197.239)+2.106*bell(r-268,98)
    z+=12.263*bell(x-131,95)*bell(y-220,99)+3.361*bell(x-225,112)*bell(y-218,75)
    z+=2.627*bell(x,232)*bell(y-238,73)
    z+=1.814*bell(t,26.142)*blend((r-55)/188)
    z+=1.684*bell(r-618,67)
    z-=.395*(1-bell(t,32))*blend((r-280)/191)
    if r<385:
        loc=abs(r*sin((angle%PHI)-PHI/2))
        k=(r-100.47)/35.137
        z-=5.283*exp(-k*k-(loc/30.243)**2)
        z-=6.786*bell(x-125.37,36)*bell(y-144.66,36)
    return z

def crownpt(p,dh=0):return lev(p,roof_z(p)+dh)
def cavity(p):
    r=hypot(p.x,p.y)
    return 2.11+4.837*bell(r,271.65)+.454*bell(p.y-217,85)
def ceiling(p,dh=0):return crownpt(p,dh-cavity(p))

def palette():
    finishes.update({
        "shell":("b36939",.387,.337),"shell-2":("b66c3d",.383,.344),
        "shell-3":("b16a3c",.4,.329),"shell-4":("b76a3a",.379,.323),
        "seam":("7e4b32",.471,.359),"gold":("ba794a",.543,.28),
        "rolled":("b86a3f",.396,.329),"top-hat":("ebbc8c",.414,.244),
        "platinum":("efe8dc",.281,.309),"ivory":("f7f4ed",.198,.348),
        "offwhite":("ece9e2",.278,.309),"panel":("dbd6cc",.228,.421),
        "charcoal":("343035",.281,.392),"frit":("23394a",.613,.209),
        "cap":("1a3043",.587,.163),"seal":("25282d",.433,.301),
        "navy":("393d47",.467,.326),"rim":("343231",.426,.289),
        "foil":("768894",.557,.217),"outer":("536671",.564,.198),
        "glass":("49616e",.587,.151),"grey":("8a9090",.539,.235),
        "seating":("76685e",.09,.623),"seatback":("5d605e",.087,.491),
        "tile":("92918d",.421,.167),"pebble":("b5b4af",.164,.478),
        "strip":("e9e5de",.331,.234),"stone":("c6bebb",.092,.551),
        "wall":("bfbbb3",.19,.462),"shadow":("433f40",.363,.384),
        "inset":("55483c",.318,.355),"walnut":("926440",.181,.39),
        "ochre":("c68e58",.334,.426),"cafe":("be8760",.173,.362),
        "window":("44454a",.533,.191),"base":("8f8c86",.271,.449),
        "ink":("212632",.162,.295),"screen":("274770",.331,.224),
        "orange":("e5a12e",.152,.351),"rose":("ae4936",.117,.384),
        "sunset":("ab5638",.154,.521),"indigo":("163754",.247,.343),
        "olive":("8c996d",.024,.708),"emerald":("576f45",.018,.755),
        "sand":("d8c692",.017,.677),"pond":("4d7d85",.562,.147),
        "road":("5b5b5b",.072,.81),"kerb":("9b9c96",.073,.761),
        "mark":("ece9ce",.015,.715),"rubber":("353437",.092,.532),
        "apron":("bbb5aa",.071,.731),"sill":("a39f96",.109,.536),
        "metal":("aaa8a4",.638,.243),"dull":("7d7e7c",.462,.339),
        "aluminium":("bdbfc1",.529,.269),"bridge":("dcdad8",.42,.32),
        "riser":("828080",.26,.416),"red":("aa3426",.195,.308),
    })
    paint("sky","243e59",.478,.256,.792)
    paint("blue","224163",.502,.268,.603)
    paint("clear","96adb0",.49,.144,.281)
    paint("rail","abb5b5",.566,.183,.326)
    paint("bronze","9f6b48",.288,.245,.676)
    paint("cool","d3ebff",.23,.213,light=1.252)
    paint("warm","ffd3a1",.132,.284,light=2.736)
    paint("veil","e1e5ee",.041,.592,.948,.976)
    paint("ivory","f8f7f3",.113,.323,light=.294)
    paint("platinum","f0efee",.192,.344,light=.212)
    paint("offwhite","efebe3",.163,.291,light=.302)
    paint("cafe","bf7741",.126,.376,light=.659)
    paint("ochre","e29764",.181,.329,light=.579)
    paint("strip","ece1d3",.121,.367,light=.362)
    paint("tile","8b8987",.286,.161,light=.068)
    paint("alabaster","fcf2e6",.084,.41,light=.332)
    paint("honey","f2c9a2",.153,.306,light=.414)
    paint("lights","ffe5bb",.273,.37,light=.763)
# A six-fold glazed hub is cut into the metal rather than applied to it.
# The low point lies between adjacent axes at radius 40. Wing axes have
# long rooflights. Each of the five outer light strips ends in a garden.
def light_edge(i,sign):
    end=236.513 if i==0 else RT
    line=span(along(i+sign*.5,40),along(i,41.278,sign*8.487),
              along(i,65.631,sign*5.034),along(i,94,sign*5.086),20)
    for s in circle(94,end,154 if i else 42)[1:]:
        line.append(along(i,s,sign*aperture(i,s)))
    return line

def sector_lines(index):
    # The only short side is the cut over the curb at the north entrance.
    spokes=[light_edge(index,1),light_edge(index+1,-1)]
    outer=branch(index+1,-1)
    if index:
        outer=branch(index,1)[::-1]+outer[1:]
    else:
        while outer[1].x<aperture(0,236.513):
            outer=outer[1:]
        p,q=outer[0],outer[1]
        outer[0]=slide(p,q,(aperture(0,236.513)-p.x)/(q.x-p.x))
        spokes[0][-1]=outer[0]
    if index:
        outer=[slide(spokes[0][-1],outer[0],j/7) for j in range(7)]+outer
    last=outer[-1]
    outer.extend([slide(last,spokes[1][-1],j/7) for j in range(1,8)])
    return outer,spokes

def project_ring(i,which):
    return [ovalpt(bubble(i,which),tau*j/76) for j in range(76)]

def area(loop):
    return .5*sum(loop[j-1].x*p.y-loop[j-1].y*p.x for j,p in enumerate(loop))

def triangulate(loops,cloud):
    source=[]
    paths=[]
    for loop in loops:
        start=len(source)
        source.extend([p.xy for p in loop])
        path=list(range(start,len(source)))
        if area(loop)<0:path.reverse()
        paths.append(path)
    vertices,_,faces,_,_,membership=delaunay_2d_cdt(source+[p.xy for p in cloud],[],paths,1,.001)
    triangles=[f for f,owners in zip(faces,membership) if owners==[0]]
    expected=abs(area(loops[0]))-sum(abs(area(hole)) for hole in loops[1:])
    xy=[point(p.x,p.y) for p in vertices]
    found=sum(area([xy[j] for j in f]) for f in triangles)
    if abs(found-expected)>expected*.0004:
        raise RuntimeError("Check projected surface and penetrations")
    return xy,triangles,found

def sample_path(line,steps):
    lengths=[0]
    for p,q in zip(line,line[1:]):lengths.append(lengths[-1]+dist(p,q))
    n=len(lengths)
    j=0
    out=[]
    for f in circle(0,lengths[-1],steps):
        while j<n-2 and lengths[j+1]<f:j+=1
        out.append(slide(line[j],line[j+1],(f-lengths[j])/(lengths[j+1]-lengths[j])))
    return out

def walk_len(line):return sum(dist(p,q) for p,q in zip(line,line[1:]))

def cheeks(s,key,line,depth,width,up=UP):
    data=[]
    for j,p in enumerate(line):
        t=(line[min(len(line)-1,j+1)]-line[max(0,j-1)]).normalized()
        b=t.cross(up).normalized()*width*.5
        d=up*depth
        data.append([p-b,p+b,p+b-d,p-b-d])
    loft(s,key,data,caps=True,smooth=False)

def close_loop(line):return line+[line[0]]
def facade_at(x):
    line=branch(1,-1,False)
    for p,q in zip(line,line[1:]):
        if q.x>x:
            return slide(p,q,(x-p.x)/(q.x-p.x))
    raise RuntimeError('Check tangent at road deck')


ENDFACE=94+(RT-94)*round((537-94)/(RT-94)*154)/154
def garden_w(s):return 9.213+(s-543)*.0934
def garden_z(i):return HEIGHTS[2 if i==3 else 1]
def garden_cut(i):
    return [along(i,s,t*garden_w(s)) for s,t in [(543,-1),(543,1),(623,1),(623,-1)]]

def segment_at(i,sign,x):
    side=branch(1 if i in (1,5) else 2,sign if i<4 else -sign,False)
    axis=vec(1 if i in (1,5) else 2)
    for p,q in zip(side,side[1:]):
        a,b=p.dot(axis),q.dot(axis)
        if a<=x<b:
            v=slide(p,q,(x-a)/(b-a))
            return along(i,x,sign*abs(v.dot(right(axis))))
    raise RuntimeError('Connection outside pier')

def glass_rail(s,line,z,h=1.138):
    for k,(a,b) in enumerate(zip(line,line[1:])):
        solid(s,"rail",[lev(a,z+.085),lev(b,z+.085),lev(b,z+h-.048),lev(a,z+h-.048)])
        beam(s,"aluminium",lev(a,z+.04),lev(b,z+.04),.134,.094)
        beam(s,"metal",lev(a,z+h),lev(b,z+h),.088,.082)
        rod(s,"aluminium",lev(a,z),lev(a,z+h),.036,7)
    rod(s,"aluminium",lev(line[-1],z),lev(line[-1],z+h),.036,7)

def digits(s,value,center,tangent,normal,height,colour):
    # Numerals cut from rectangular strokes. Used on glazed entrances
    # and on the airside stand-identity panel of each passenger bridge.
    patterns=["abcdef","bc","abged","abgcd","fgbc","afgcd","afgecd","abc","abcdefg","abcdfg"]
    seq=str(value)
    u=tangent.normalized()
    v=normal.normalized()
    for idx,sym in enumerate(seq):
        p=center+height*.744*(idx-(len(seq)-1)*.5)*u
        pts=[p+height*(x*u+y*UP) for x,y in [(-.26,.5),(.26,.5),(.26,0),(.26,-.5),(-.26,-.5),(-.26,0)]]
        for a,b,k in [(0,1,'a'),(1,2,'b'),(2,3,'c'),(3,4,'d'),(4,5,'e'),(5,0,'f'),(5,2,'g')]:
            if k in patterns[int(sym)]:
                beam(s,colour,pts[a],pts[b],.099*height,.036*height,up=v)

# Plan hypothesis for allocation to individual gates. Separately count
# public boarding positions, bridge assemblies and telescopic bridge heads.
def gate_layout():
    gates=[]
    lone=0
    for i in range(1,6):
        short=i in [1,5]
        out=[]
        for side in [1,-1]:
            if short:
                side_run=6 if ((i==1)==(side==1)) else 1
                xs=circle(316,587,5) if side_run==6 else [598]
            else:
                xs=circle(243.52,583.42,7)
            for x in xs:
                p=segment_at(i,side,x)
                tilt=.073*side*cos((x-240)/331*pi)
                d=at_angle(PHI*i+side*pi/2+tilt,1)
                out.append((p,d))
        for t in ([-31.33,0,31.33] if short or i==3 else [-46.852,-16.069,16.069,46.852]):
            if abs(t)>34:
                phi=.816 if t>0 else -.816
                p=along(i,TIP-CR*(1-cos(phi)),(1 if t>0 else -1)*(CW-CR)+CR*sin(phi))
            else:
                phi=t*.0143
                p=along(i,TIP,t)
            out.append((p,at_angle(i*PHI+phi,1)))
        doubles=[0,2,3,4] if short else [1,3,5,9,12] if i==3 else [0,2,4,11,13,15]
        for j,(p,d) in enumerate(out):
            if j in doubles:count=[1,2] if j%2 else [2,1]
            elif i in (2,4) and j in (3,12):count=[3]
            else:
                count=[1 if lone*19%50<19 else 2]
                lone+=1
            gates.append((i,p,d,count))
    if [len(gates),sum(len(g[3]) for g in gates),sum(sum(g[3]) for g in gates)]!=[79,104,168]:
        raise RuntimeError('Check gates, bridges and heads')
    return gates


# Assembly: envelope
def roof_mesh(i):
    outer,limits=sector_lines(i)
    loops=[limits[0][:-1]+outer+limits[1][-2:0:-1]]
    for j in range(3 if not i else 1):
        loops.append(project_ring(i,j))
    cloud=[]
    for r in range(37,313,3):
        n=ceil(r*.383)
        for k in range(n):
            cloud.append(along(i+(k+.29+.42*(r%2))/n,r))
    for d in range(297,657,4):
        for t in range(7,77,3):
            for wing,side in [(i,1),(i+1,-1)]:
                if wing:cloud.append(along(wing,d+(t%2)*1.605,t*side))
    if i==0:
        for x in range(176,451,4):
            for y in range(149,311,4):
                if x*x+y*y>310*310:cloud.append(point(x,y))
    return triangulate(loops,cloud)

def streams(i,p):
    aim=vec(i+.5)
    x=p.dot(aim)
    y=p.dot(right(aim))
    # The twin fields sweep off the hub and follow the finger axes.
    u=x*.5-sqrt(y*y+25**2)*(S3*.5)
    u+=min(1,abs(y)/140)*4.768*bell(x-287,81)
    w=hypot((x-102)*.806,y)
    peak=atan2(y,(x-102)*.947)
    return u,w,peak
def trim_pair(s,k,a,b,width,depth,top=True):
    if (a-b).length<.009:return
    normal=right(b-a).normalized()
    d=1 if top else -1
    # A low standing seam, set into the same triangle as the sheet.
    p=a-normal*width*.5-UP*.006*d
    q=p+normal*width
    r=a+UP*depth*d
    path=b-a
    loft(s,k,[[p,q,r],[p+path,q+path,r+path]],smooth=False)

def cuts(tri,field,step):
    # March level sets through the triangulation. Joints meet right at
    # the trimmed skylight boundaries, where the roof light channels start.
    a,b,c=sorted([(field[t],t) for t in tri])
    if c[0]-a[0]<.00001:return []
    out=[]
    for m in range(floor(a[0]/step)+1,floor(c[0]/step)+1):
        f=step*m
        h,k=(a,b) if f<=b[0] else (b,c)
        if k[0]-h[0]<.00001:continue
        out.append((m,(a[1],c[1],(f-a[0])/(c[0]-a[0])),(h[1],k[1],(f-h[0])/(k[0]-h[0]))))
    return out

def between(coords,key):return slide(coords[key[0]],coords[key[1]],key[2])

def envelope(root):
    palette()
    g=group(root,"double-curved-copper-roof")
    total=0
    for i,name in enumerate(["check-in","east","international"]):
        verts,tris,area_xy=roof_mesh(i)
        total+=2*area_xy
        base,soff,seam,rib,slot,ribs=[skin() for j in range(6)]
        upper=[crownpt(p) for p in verts]
        lower=[ceiling(p) for p in verts]
        base["v"].extend(upper)
        soff["v"].extend(lower)
        fields=[streams(i,p) for p in verts]
        atlas=[[e[j] for e in fields] for j in range(3)]
        n=0
        for tri in tris:
            f=fields[tri[0]]
            key=["shell","shell-2","shell","shell-3","shell-4","shell-3"][floor(f[0]/5.26)%6]
            face(base,key,tri,True)
            face(soff,"ivory" if floor(f[0]/8.1)%3 else "offwhite",tri[::-1],True)
            for j,a,b in cuts(tri,atlas[0],1.069):
                x,y=between(upper,a),between(upper,b)
                heavy=j%12==2
                trim_pair(seam,"seam" if heavy else "gold",x,y,.219 if heavy else .063,.171 if heavy else .068)
                if j%3==0:
                    width=.293 if j%12==0 else .054
                    trim_pair(slot,"charcoal" if j%12==0 else "metal",between(lower,a),between(lower,b),width,.064,False)
                n+=1
            for j,a,b in cuts(tri,atlas[1],15.51):
                trim_pair(rib,"seam",between(upper,a),between(upper,b),.151,.112)
                trim_pair(ribs,"panel",between(lower,a),between(lower,b),.139,.123,False)
            # Expansion joints radiate from the ovoid roof penetrations.
            if f[1]<132 and max(atlas[2][j] for j in tri)-min(atlas[2][j] for j in tri)<pi:
                for j,a,b in cuts(tri,atlas[2],tau/32):
                    trim_pair(rib,"seam",between(upper,a),between(upper,b),.128,.148)
                    trim_pair(ribs,"charcoal",between(lower,a),between(lower,b),.206,.116,False)
        for m,code in [(base,"roof"),(soff,"soffit"),(seam,"standing-seams"),
                       (slot,"recessed-channels"),(rib,"movement-joints"),(ribs,"ceiling-dividers")]:
            pair(g,name+"-"+code,m)
    g["metal_projection_m2"]=total

# Assembly: clerestory
# Coordinates of the luminous tracery are local to each 60-degree sector.
def hub_z(p):
    r=p.length
    u=sat(r/40)
    return roof_z(p)-.144+5.384*(1-u*u)**1.6

def hub_pt(i,s,t,dz=0):
    p=along(i,s,t)
    return lev(p,hub_z(p)+dz)

def star_bars(s,i):
    def segment(path,width,depth,rise=.122):
        line=[]
        for v in path:
            a=hub_pt(i,v.x,v.y,rise)
            # Fair the frame on the same slight camber as the glazed strip.
            line.append(a+UP*blend((v.x-39)/47)*.433*max(0,1-(v.y/aperture(i,v.x))**2))
        cheeks(s,"platinum",line,depth,width)
        cheeks(s,"ivory",[v-UP*(depth-.066) for v in line],.113,width+.124)
    def curve_bar(xy,w,h,rise=.122):
        line=[point(*a) for a in xy]
        segment(span(*line,16),w,h,rise)
    segment([point(10.62,x) for x in circle(-10.62/S3,10.62/S3,16)],1.226,3.615)
    curve_bar([(10.62,0),(22,0),(34.77,0),(41.733,0)],2.016,3.53)
    curve_bar([(41.73,0),(52.13,0),(76.6,0),(94,0)],.647,1.854)
    for sign in [-1,1]:
        def f(a,b):return (a,sign*b)
        # Work outwards from the six sides of the apex hexagon.
        curve_bar([f(10.62,6.125),f(24.44,6.193),f(32.996,6.773),f(37.491,8.902)],1.991,3.512)
        curve_bar([f(37.491,8.902),f(43.916,6.323),f(44.577,4.845),f(51.183,3.784)],1.777,3.054)
        curve_bar([f(51.183,3.784),f(64.731,2.292),f(75.19,1.646),f(94,1.702)],.649,1.936)
        curve_bar([f(94,1.702),f(98.77,1.711),f(105.16,.731),f(107.46,0)],.398,.933)
        curve_bar([f(51.183,3.784),f(48.41,1.82),f(46.82,.233),f(41.733,0)],1.167,2.268)
        curve_bar([f(37.491,8.902),f(34.935,12.703),f(32.065,15.431),f(29.451,17.004)],1.792,3.044)
        curve_bar([f(34.682,20.024),f(24.842,14.064),f(20.697,7.933),f(20.691,0)],1.986,3.131)
        curve_bar([f(42.35,12.061),f(34.816,8.601),f(30.776,5.776),f(30.75,0)],1.984,3.253)
    for r in (50.543,63.801,75.42,85.23):
        w=aperture(i,r)+max(0,73-r)*.124
        curve_bar([(r+1.427,-w),(r-.782,-w/3),(r-.782,w/3),(r+1.427,w)],.915,2.22)

def decklight(p,ratio):
    r=p.length
    return lev(p,hub_z(p)+blend((r-39)/47)*(1-ratio**2)*(.453+.53*blend((r-435)/141)))

def corridor(i,s,m,b):
    edge=light_edge(i,1)
    if i==0:
        edge[-1]=sector_lines(0)[1][0][-1]
    end=round((537-94)/(RT-94)*154)+20
    if i:edge=edge[:end+1]
    lim=[(x*S3,x) for x in circle(0,20,16)]
    lim.extend([(p.dot(vec(i)),p.dot(right(vec(i)))) for p in edge[1:]])
    rows=[]
    for j,(x,t) in enumerate(lim):
        n=10
        row=[decklight(along(i,x,y*t),y) for y in circle(-1,1,n)]
        if j==0:
            rows.append([row[0]])
            continue
        prev=rows[-1]
        material_key="sky" if j<36 or j%5 else "blue"
        loft(s,material_key,[prev,row],closed=False)
        # Rebate and flush joints. Group pairs of panels with deeper transoms.
        if j>3:
            cap=j%3==0 and j>39
            cheeks(m,"foil" if not cap else "platinum",[p+.041*UP for p in row],
                .133 if not cap else .845,.085 if not cap else .387)
        rows.append(row)
    for j in range(1,10):
        line=[r[j] for r in rows[2:]]
        if j%2==1:line=line[:46]
        cheeks(m,"outer",[p+.022*UP for p in line],.155,.082)
    cheeks(m,"platinum",[row[5]+UP*.084 for row in rows[36:]],.73,.256)
    # Side returns from the skylight bite down to the suspended ceiling.
    for sign in [-1,1]:
        line=[along(i,x,t*sign) for x,t in lim[16:]]
        a=[crownpt(p,.023) for p in line]
        c=[ceiling(p) for p in line]
        loft(b,"panel",[a,c],closed=False)
        cheeks(b,"seam",a,.363,.821)
        cheeks(b,"ivory",[p+.436*UP for p in c],.572,.726)
        cheeks(b,"metal",[p+.683*UP for p in c],.231,.462)
        for k,p in enumerate(line):
            if k%2:continue
            beam(b,"offwhite",a[k],c[k],.123,.198,up=vec(i))
    last=rows[-1]
    cheeks(m,"ivory",last,cavity(last[0]),.541)
    star_bars(b,i)

def domelight(i,which,panes,support,liners):
    form=bubble(i,which)
    center,angle,r,w=form
    d=at_angle(angle,1)
    o=right(d)
    perim=project_ring(i,which)
    # Boundary-conforming triangulated glass, with a nearly equilateral grid.
    seed=[]
    for y in range(-12,13):
        for x in range(-17,18):
            a,b=1.864*(x+.5*(y%2)),1.864*y*S3/2
            if (a/(r-1.073))**2+(b/(w-1.073))**2<1:
                seed.append(center+d*a+o*b)
    pts,tris,proj=triangulate([perim],seed)
    height=[6.074,6.435,2.704][which]
    def lens_pt(p):
        v=p-center
        t=(d.dot(v)/r)**2+(o.dot(v)/w)**2
        return crownpt(p,-.189+height*max(0,1-t)**.864)
    glass=[lens_pt(p) for p in pts]
    used=set()
    for t in tris:
        a,b,c=t
        solid(panes,"blue" if which<2 else "frit",[glass[k] for k in t])
        for j,k in [(a,b),(b,c),(c,a)]:
            e=tuple(sorted((j,k)))
            if e in used:continue
            used.add(e)
            p,q=glass[j],glass[k]
            beam(support,"frit",p-.014*UP,q-.014*UP,.073,.093)
            beam(support,"platinum",p-.196*UP,q-.196*UP,.107,.291)
    a=[lens_pt(p) for p in perim]
    b=[ceiling(p,-.169) for p in perim]
    loft(liners,"offwhite",[b,a])
    cheeks(liners,"seam",close_loop([p+.28*UP for p in a]),.696,.694)
    cheeks(liners,"platinum",close_loop([p+.19*UP for p in b]),.252,1.068)
    for j in range(76):
        beam(liners,"metal",a[j],b[j],.049,.098,up=d)
        if j%4==1:beam(liners,"seal",a[j],a[j-4],.176,.38)
    if which==2:
        solid(liners,"wall",b)

def clerestory(root):
    palette()
    g=group(root,"daylight")
    s,m,b=skin(),skin(),skin()
    for i in range(6):corridor(i,s,m,b)
    # Raised circular roof access cap over the six-way glazing joint.
    drum(b,"platinum",.779,49.189,49.961,48,bevel=.037)
    drum(b,"foil",.594,49.932,APEX,40,bevel=.029)
    finish(s,"radial-glazing",g)
    finish(m,"tapered-skylight-transoms",g)
    finish(b,"sixfold-tracery",g)
    s,m,b=skin(),skin(),skin()
    for i,j in [(0,0),(1,0),(2,0),(0,1),(0,2)]:
        domelight(i,j,s,m,b)
    pair(g,"oculus-panels",s)
    pair(g,"trihedral-glazing-bars",m)
    pair(g,"curved-reveals",b)
    diffusing_canopy(g)


# The white diffusing membrane under the central glazed roof returns down
# the six spines. Read its seams separately from the exterior weathering.
def diffusing_canopy(root):
    drape,rail=skin(),skin()
    for i in range(6):
        axis=vec(i)
        end=light_edge(i,1)
        stations=[(s,s/S3) for s in circle(9.87,20*S3,15)[:-1]]
        stations.extend([(p.dot(axis),p.dot(right(axis))) for p in end])
        if i:stations=stations[:16+round((537-94)/(RT-94)*154)+20]
        strips=[]
        for k,(s,t) in enumerate(stations):
            row=[]
            for j,h in enumerate(circle(-1,1,14)):
                p=along(i,s,h*t)
                curving=(1-h*h)*blend((s-34.641)/10)*1.146
                raise_z=3.314*max(0,1-p.length/43)+curving
                row.append(ceiling(p,.209+raise_z))
            strips.append(row)
            if k%4==0 or not k:
                cheeks(rail,"outer",row,.078,.104)
        for a,b in zip(strips,strips[1:]):
            loft(drape,"veil",[b,a],closed=False)
        for j in range(1,14,2):
            run=[p[j] for p in strips]
            cheeks(rail,"metal",run,.068,.031)
        for j in (0,14):
            run=[p[j] for p in strips[15:]]
            cheeks(rail,"rim",run,.275,.309)
        line=close_loop([along(i+a,9.87*2/S3) for a in [-.5,.5]])[:2]
        cheeks(rail,"ivory",[ceiling(p,2.974) for p in line],.682,.589)
    finish(drape,"suspended-light-membranes",root)
    finish(rail,"diffuser-grid",root)

# Assembly: eaves
def rim_section(m,line,airside):
    rows=[[] for j in range(11)]
    for j,p in enumerate(line):
        t=(line[min(j+1,len(line)-1)]-line[max(j-1,0)]).normalized()
        d=-right(t)
        c=cavity(p)
        z=crownpt(p)
        w=1.075 if airside else .489
        for row,(x,h) in zip(rows,[(0,0),(.184,-.093),(.516,-.317),(.896,-.661),
                (1,-.821),(1,-1.019),(.945,-1.175),(.825,-1.29),(.47,-c+.356),(.222,-c+.079),(0,-c)]):
            row.append(z+d*(x*w)+UP*h)
    for j,key in enumerate(["gold","rolled","rolled","seam","metal","shadow","outer",
                            "platinum","ivory","offwhite"]):
        loft(m,key,[rows[j],rows[j+1]],closed=False)
    cheeks(m,"gold",[p+.066*UP for p in rows[0]],.253,.196)
    cheeks(m,"aluminium",[p+.044*UP for p in rows[5]],.103,.157)
    for j,p in enumerate(line):
        if j%2==0:pipe(m,"metal",[row[j] for row in rows[7:]],.024,4)

def eaves(root):
    palette()
    g=group(root,"lips-and-eave-liners")
    m=skin()
    for i in range(3):
        outer,spokes=sector_lines(i)
        rim_section(m,outer,True)
        for j,seq in enumerate(spokes):
            if not i+j:continue
            line=seq[round((537-94)/(RT-94)*154)+20:]
            rim_section(m,line if j==0 else line[::-1],False)
    pair(g,"rolled-eaves",m)

# Assembly: superstructure
def level_slab(s,loops,z,thickness,topkey="tile",sidekey="wall"):
    verts,tris,area_xy=triangulate(loops,[])
    for h,material_key,inc in ((z,topkey,1),(z-thickness,"panel",-1)):
        offset=len(s["v"])
        s["v"].extend([lev(p,h) for p in verts])
        for tri in tris:face(s,material_key,[t+offset for t in tri[::inc]])
    for loop in loops:
        path=loop if area(loop)<0 else loop[::-1]
        loft(s,sidekey,[[lev(p,h) for p in path] for h in (z,z-thickness)])
    return area_xy

def glass_envelope(g):
    facade,fins,framing,podium,back=[skin() for j in range(5)]
    line=side_line(False)
    # Control points on curved corners stay on the concrete outline. On
    # longer straight runs an additional split sets the glass panel pitch.
    dense=[line[0]]
    for a,b in zip(line,line[1:]):
        n=max(1,round(dist(a,b)/1.872))
        dense.extend([slide(a,b,j/n) for j in range(1,n+1)])
    h0,h1,h2,h3=HEIGHTS[:4]
    for j,(a,b) in enumerate(zip(dense,dense[1:])):
        d=(b-a).normalized()
        out=-right(d)
        p,q=ceiling(a,.189),ceiling(b,.189)
        if p.length>637:
            axis=round(capangle(a)/PHI)
            for top in (p,q):
                u=top.dot(right(vec(axis)))/aperture(axis,TIP)
                if abs(u)<=1 and top.dot(vec(axis))>637.9:
                    top.z=18.291+1.233*(1-u*u)+2.36*u**8
        front=(b.y>142 and b.x<214)
        mid=h3 if front else h2
        material_key="clear" if front else ("sky" if j%7 in [2,5] else "blue")
        sill0=lev(a,mid+.186)
        sill1=lev(b,mid+.186)
        solid(facade,material_key,[sill0,p,q,sill1])
        for h,hh in [(h0,h1),(h1,h2)]+([(h2,h3)] if front else []):
            mat=("clear" if h>h0 else "blue") if front else ("glass" if h>h0 else ("dull" if j%16>8 else "sill"))
            solid(podium,mat,[lev(a,h),lev(a,hh),lev(b,hh),lev(b,h)])
            beam(podium,"aluminium" if h==h0 else "metal",lev(a,h+.187),lev(b,h+.187),.229,.39)
            beam(podium,"charcoal",lev(a,hh-.476),lev(b,hh-.476),.173,.823)
            beam(podium,"aluminium",lev(a,hh-.292)+out*.099,lev(b,hh-.292)+out*.099,.121,.271)
            if h>h0:
                beam(framing,"metal",lev(a,h+2.14),lev(b,h+2.14),.095,.079)
        beam(framing,"metal",lev(a,h0),sill0,.119,.225,up=d)
        beam(framing,"metal",sill0,p,.213,.084,up=d)
        beam(framing,"aluminium",sill0+out*.118,p+out*.118,.039,.068,up=d)
        beam(framing,"outer",p,q,.29,.384)
        n=9 if front else 5
        for k in range(1,n):
            t=k/n
            u=slide(sill0,p,t)
            v=slide(sill1,q,t)
            beam(framing,"metal",u,v,.189,.067)
            if front and k%2:
                beam(framing,"aluminium",u-out*.28,v-out*.28,.342,.114)
        if j%4==0:
            h=.669 if front else .39
            beam(fins,"aluminium",sill0-out*h,p-out*h,.364,h,up=out)
            for k in range(1,n):
                u=slide(sill0,p,k/n)
                beam(fins,"metal",u-out*(1.41*h),u,.098,.096)
                if front:
                    rod(fins,"metal",u-out*1.42*h,slide(sill0,p,(k+1)/n)-out*.073,.036,7)
        if j%8==0:
            off=out*1.722
            drum(back,"wall",.583,0,mid,14,at=a-off)
            if not front:
                rod(back,"panel",lev(a-off,mid),lev(a-off,p.z-.362) if p.length>636 else ceiling(a-off,.576),.399,12)
        if not front and p.length>263:
            if j%5 in (2,3):
                solid(podium,"shadow",[lev(a,h0+.046)+out*.082,lev(a,h1-1.194)+out*.082,
                    lev(b,h1-1.194)+out*.082,lev(b,h0+.046)+out*.082])
            if j%16==0:
                box(podium,"red",a+out*.32+UP*.529,(.296,.316,.997),azimuth(d))
                box(podium,"mark",a+out*.324+UP*.786,(.312,.321,.128),azimuth(d))
    for m,name in [(facade,"curtain-wall"),(framing,"mullions-and-transoms"),(fins,"glass-wall-backs"),
                   (podium,"apron-elevations"),(back,"perimeter-columns")]:pair(g,name,m)

def superstructure(root):
    palette()
    g=group(root,"terminal-structure")
    p=side_line(False)
    loop=p[:-1]+mirror(p)[:-1]
    h0,h1,h2,h3=HEIGHTS[:4]
    decks=skin()
    ground=level_slab(decks,[loop],h0,h0,"pebble","kerb")
    level_slab(decks,[loop],h1,.633)
    wells=[garden_cut(i) for i in (1,2,4,5)]
    level_slab(decks,[loop]+wells,h2,.658)
    # Main structural envelope measured at the vertical edge of the slabs.
    width=max(t.x for t in loop)-min(t.x for t in loop)
    depth=max(t.y for t in loop)-min(t.y for t in loop)
    if abs(width-1144)+abs(depth-996)>.002:raise RuntimeError("Plan datum")
    finish(decks,"concrete-piers",g,ground_area_m2=ground,width_m=width,depth_m=depth)
    glass_envelope(g)
    hall,rails,beams,tiles=skin(),skin(),skin(),skin()
    # The fourth floor is set back from the lower departure lounges.
    side=[facade_at(x) for x in circle(0,197,48)]
    side.extend([point(205,202),point(205,119),point(157,105),point(88,86)])
    side.extend(span(side[-1],point(57,71),point(38,52),point(37,22),12)[1:])
    side.extend([point(36,-73),point(18,-83),point(0,-83)])
    loop=side[:-1]+mirror(side)[:-1]
    # Opening over the lower check-in and central crossing.
    voids=[]
    for x,y,rx,ry in [(0,124,34.8,29),(0,184,45,14),(0,-12,27.2,23),
                      (75,188,24,16),(-75,188,24,16),(149,201,24,15),(-149,201,24,15)]:
        voids.append([point(x+rx*cos(t),y+ry*sin(t)) for t in circle(0,tau,40)[:-1]])
    level_slab(hall,[loop]+voids,h3,.829)
    for v in voids:glass_rail(rails,close_loop(v),h3)
    for seq in (side[50:],mirror(side[50:])):
        glass_rail(rails,sample_path(seq,184),h3)
    for j in range(-8,9):
        for k in [5,7,8]:
            p=point(j*22.78,k*22.26)
            if min(dist(p,q) for v in voids for q in v)<6 or k>=8 or (abs(j)<3) or (abs(j)==8 and k==5):continue
            drum(beams,"wall",.693,h2,h3-.636,16,p)
    # Low-contrast tile joints on the main concourse.
    for k in range(-64,65):
        x=k*1.541
        w=sqrt(max(0,103**2-x*x))
        for p,q in [((x,-w),(x,w)),((-w,x),(w,x))]:
            beam(tiles,"base",point(*p,h2+.002),point(*q,h2+.002),.011,.008)
    for k in range(1,6):
        d=vec(k)
        for j in [-1,1]:
            off=right(d)*9.017*j
            beam(tiles,"ink",d*130+off+UP*(h2+.008),d*529+off+UP*(h2+.008),.717,.023)
            beam(tiles,"metal",d*130+off*.946+UP*(h2+.01),d*529+off*.946+UP*(h2+.01),.171,.027)
    for m,name in [(hall,"landside-upper-departures"),(rails,"balcony-guards"),
                   (beams,"deck-supports"),(tiles,"concourse-paving")]:finish(m,name,g)

# Assembly: capitals
def capital(i,num,s,sides,liner,paths):
    """An open C, built from the warm concave face and fluted white back."""
    form=bubble(i,num)
    p,angle,r,w=form
    z=HEIGHTS[3 if num or not i else 2]
    d=at_angle(angle,1)
    t=right(d)
    factor=1.161 if num else 1
    def column(a,f,back=False):
        # Hold the root slim for the first storey. The top tangent
        # rolls out under the reveal, continuous with the soffit.
        far=ovalpt(form,a,1.048 if back else .988)
        near=p+d*(4.782+factor*3.023*(cos(a*1.296)-1))+t*(factor*5.558*sin(a*1.296))
        if back:near+=d*(1.874*cos(a))+t*(1.799*sin(a))
        lo=lev(near,z-.079)
        end=ceiling(far,-.114)
        a1=slide(lo,lev(near,end.z),.767)
        a2=slide(end,lev(near,end.z),.809)
        h=1-f
        return lo*h**3+a1*(3*h*h*f)+a2*(3*h*f*f)+end*f**3
    arc=circle(-1.133,1.133,46)
    fractions=circle(0,1,24)
    front=[[column(a,f) for a in arc] for f in fractions]
    rear=[[column(a,f,True) for a in arc] for f in fractions]
    for k in range(24):
        key="cafe" if k<8 else "ochre" if k<14 else "honey" if k<19 else "alabaster"
        loft(s,key,front[k:k+2],closed=False)
    loft(sides,"ivory",[r[::-1] for r in rear],closed=False)
    for iend in [0,-1]:
        rr=[[line[iend],behind[iend]] for line,behind in zip(front,rear)]
        loft(liner,"platinum",rr,closed=False)
        for k in range(2,len(rr)-1):
            beam(liner,"panel",*rr[k],.025,.022)
        pipe(liner,"ivory",[a[0] for a in rr],.196,8)
        pipe(liner,"ivory",[a[1] for a in rr],.173,8)
    for j in range(0,len(arc),2):
        pipe(liner,"walnut",[row[j] for row in front],.034,6)
        pipe(liner,"charcoal",[row[j] for row in rear],.053,5)
        if j%6==2:
            pipe(liner,"warm",[row[j] for row in front[:2]],.043,6)
    for j in [1,4,7,10,13,16,19,22]:
        pipe(liner,"oak",front[j],.019,5)
    loft(sides,"metal",[front[0],rear[0]],closed=False)
    # Fluted soffit wraps around the lightwell. Every third branch
    # carries a broader recessed light trough.
    for j in range(84):
        a=tau*j/84
        end=33.5+8.594*sin(2*a)**2
        if num:end=14
        lines=[]
        for f in circle(0,1,19):
            off=at_angle(angle+a+.126*f*sin(2*a),f*end)
            q=ovalpt(form,a,1.014)+off
            local=q.dot(right(d))
            if abs(local)>(q.dot(d)*.546-6) and not num:break
            lines.append(ceiling(q,-.074))
        if len(lines)<2:continue
        if j%4:
            cheeks(paths,"outer",lines,.078,.064)
        else:
            cheeks(paths,"charcoal",lines,.139,.704)
            for k in range(2,len(lines)-1,3):
                p0=lines[k]-UP*.158
                p1=slide(lines[k],lines[k+1],.68)-UP*.158
                beam(paths,"lights",p0,p1,.194,.092)

def capitals(root):
    palette()
    g=group(root,"eight-open-c-columns")
    for i,j in [(0,0),(1,0),(2,0),(0,1)]:
        a,b,c,d=skin(),skin(),skin(),skin()
        capital(i,j,a,b,c,d)
        k=str(i+1 if not j else 4)
        pair(g,"c-support-warm-face-"+k,a)
        pair(g,"c-support-back-"+k,b)
        pair(g,"soffit-returns-"+k,c)
        pair(g,"fanned-soffit-ribs-"+k,d)

# Assembly: checkin
def make_checkin():
    s=skin()
    rect(s,"walnut",-1.741,-26.76,.017,1.741,26.76,.526)
    rect(s,"rim",-1.603,-26.606,.526,1.603,26.606,.614)
    box(s,"platinum",(0,0,4.423),(7.182,52.583,.273),bevel=.054)
    for end in [-1,1]:
        drum(s,"platinum",2.95,.001,3.953,56,(0,end*26.157,0))
        drum(s,"offwhite",3.536,3.468,4.355,52,(0,end*26.157,0),.268)
        drum(s,"aluminium",3.454,4.347,4.536,56,(0,end*26.157,0),.086)
        for h in [3.63,3.813]:
            box(s,"metal" if h<3.7 else "ivory",(end*2.96,0,h),(1.276,52.534,.341),bevel=.077)
        box(s,"panel",(end*2.339,0,2.916),(.308,47.861,.902))
        box(s,"warm",(end*2.65,0,3.432),(.226,50.375,.108))
        for m in range(16):
            y=(m-7.5)*2.941
            def counter(k,x,o,z,w,l,h,bevel=0):
                box(s,k,(end*x,y+o,z),(w,l,h),bevel=bevel)
            counter("seal",3.012,-.474,.102,.877,1.621,.204)
            counter("walnut",3.064,-.474,.575,.865,1.539,.824)
            counter("ivory",3.106,-.474,.973,1.044,1.589,.398,.078)
            counter("tile",3.224,-.474,1.18,.916,1.637,.049)
            counter("charcoal",2.941,-.72,1.292,.068,.071,.264)
            counter("screen",2.931,-.72,1.517,.102,.464,.337)
            counter("metal",2.387,.964,.186,2.338,.997,.37)
            counter("rim",2.387,.964,.375,2.287,.893,.037)
            counter("aluminium",2.43,.486,.434,2.427,.041,.143)
            counter("aluminium",2.43,1.419,.434,2.427,.037,.143)
            counter("ink",3.218,-.568,2.938,.198,1.225,.836)
            counter("screen" if m%7 else "indigo",3.326,-.568,2.938,.033,1.182,.788)
            counter("cool",3.347,-.896,3.202,.021,.368,.041)
            for j in range(4):
                counter("aluminium",3.347,-.87,3.057-j*.129,.014,.411,.023)
    return s

def checkin(root):
    palette()
    g=group(root,"check-in-concourse")
    island=None
    q=skin()
    z=HEIGHTS[3]
    for sign in [-1,1]:
        for j in range(4):
            x=sign*(73.38+36.207*j)
            y=125.381+6.691*j
            at=point(x,y,z)
            if island is None:
                island=finish(make_checkin(),"check-in-island",g,at)
            else:repeat(island,g,at)
            for side in (-1,1):
                for k in range(3):
                    line=[at+point(side*(7.113+k*1.712),u,0) for u in circle(-19.17,19.17,14)]
                    for p in line:
                        drum(q,"metal",.197,.01,.062,10,p)
                        rod(q,"metal",p,p+UP*.973,.033,7)
                    for k1,(a,b) in enumerate(zip(line,line[1:])):
                        if k1!=6:beam(q,"ink",a+UP*.898,b+UP*.898,.023,.058)
            for f in [-1,1]:
                for k in range(6):
                    p=at+point(f*(5.728 if j<3 else 5.067),17.863+k*1.352,0)
                    box(q,"offwhite",p+.495*UP,(.784,.626,.971),bevel=.092)
                    box(q,"charcoal",p+1.156*UP,(.316,.622,.491),bevel=.049)
                    box(q,"screen",p+point(f*.168,0,1.173),(.024,.553,.311))
            box(q,"ink",at+point(0,28.978,2.102),(2.27,.515,1.173),bevel=.105)
            box(q,"orange",at+point(-.698,29.249,2.102),(.583,.024,.939))
    finish(q,"ticket-kiosks-and-stanchions",g)

# Assembly: atrium
def retail_pod():
    s=skin()
    # Capsule plan with curved storefront panels and chamfered crowns.
    path=[]
    for sign in [1,-1]:
        path.extend([point(sign*(8.446+6.029*cos(a)),sign*6.029*sin(a)) for a in circle(-pi/2,pi/2,24)])
        path.extend([point(sign*8.446*(1-u*2),sign*6.029) for u in circle(0,1,10)[1:-1]])
    def course(z,k=1):return [lev(p*k,z) for p in path]
    loft(s,"clear",[course(.027),course(3.18)])
    loft(s,"walnut",[course(.01,.861),course(3.18,.861)])
    for i,v in enumerate(path):
        rod(s,"metal",v,v+UP*3.211,.037,7)
        if i%3==0:
            box(s,"warm",v*.899+UP*2.588,(.219,.163,.397))
            box(s,"brass-trim",v*.936+UP*.992,(.86,.86,1.98))
    loft(s,"rim",[course(2.936,1.009),course(3.423,1.011)])
    loft(s,"offwhite",[course(3.42,1.011),course(3.586,1.038),course(3.803,1.038),course(4.075,.982)])
    loft(s,"panel",[course(4.075,.982),course(4.164,.934)],caps=True)
    pipe(s,"warm",close_loop(course(3.589,1.039)),.037,6)
    return s

def arch_span(g):
    frame,deck,cables=skin(),skin(),skin()
    z=HEIGHTS[3]
    # White split arches dip through the balcony edge to the third floor.
    def archpt(u,sign):
        return point(6.141*sign*(1-.793*sin(pi*u)),(u-.5)*78.78,
                    HEIGHTS[2]+16.796*(1-(2*u-1)**2))
    rect(deck,"ivory",-5.15,-32.91,z-.888,5.15,32.91,z-.144,.1)
    rect(deck,"tile",-5.164,-32.93,z-.146,5.164,32.93,z)
    for sign in [-1,1]:
        line=[archpt(u,sign) for u in circle(0,1,76)]
        cheeks(frame,"platinum",line,1.03,1.327)
        cheeks(frame,"panel",[p-.913*UP for p in line],.443,1.124)
        glass_rail(deck,[point(4.964*sign,t) for t in circle(-32.51,32.51,38)],z)
        for k in range(6):
            t=(k-2.5)*8.306
            p=point(5.17*sign,t,z-.483)
            for q in [-2.837,2.837]:
                a=archpt(.5+(t+q)/78.78,sign)
                rod(cables,"metal",a-.751*UP,p,.041,8)
                rod(cables,"aluminium",p,slide(p,a,.082),.102,8)
        for h in [1.1,2.4]:
            beam(deck,"lights",point(h*sign,-32.43,z-.921),point(h*sign,32.43,z-.921),.09,.078)
    finish(frame,"white-arches",g)
    finish(deck,"pedestrian-crossing",g)
    finish(cables,"twin-hangers",g)

def escalator():
    s=skin()
    rise=HEIGHTS[3]-HEIGHTS[2]
    beam(s,"metal",point(0,0,-.457),point(0,10,rise-.457),3.84,1.071)
    for x in [-1.806,0,1.806]:
        p=point(x,0)
        q=point(x,10,rise)
        solid(s,"rail",[p-.26*UP,q-.26*UP,q+UP*.978,p+UP*.978])
        beam(s,"seal",p+UP,q+UP,.123,.094)
        for a in (p,q):
            beam(s,"metal",a,a+UP,.143,.127,up=vec(0))
    for j in range(29):
        box(s,"riser",(0,(j+.5)*10/29,rise*(j+.5)/29),(3.562,.345,.182))
        box(s,"orange",(0,j*10/29,rise*(j+1)/29),(3.512,.039,.014))
    return s

def atrium(root):
    palette()
    g=group(root,"central-galleria")
    supports,shell,back=skin(),skin(),skin()
    low,z=HEIGHTS[2:4]
    for j in range(6):
        for side in [-1,1]:
            a=(j+.5+side*.155)*PHI
            p=at_angle(a,160)
            # Twelve mast heads sit above support pods around the clear span.
            front=p.y>74
            h=z if front else low+8.932
            if not front:
                drum(shell,"warm-glass",10.09,low,h-.331,48,p)
                for o in range(42):
                    t=p+at_angle(o*tau/42,10.132)
                    rod(back,"anodised",t+UP*low,t+UP*h,.074,7)
                for k in [low+3.192,low+4.232,h]:
                    drum(shell,"ivory",10.692,k-.473,k,48,p,.083)
                ring(back,"warm",10.692,h-.183,.061,48,6,p)
            else:
                drum(shell,"cladding",2.228,low,z,26,p)
            end=ceiling(p).z
            turn(supports,"offwhite",[(1.53,h),(1.424,h+.21),(1.329,h+.604),
                 (1.32,end-2.819),(1.538,end-1.773),(2.514,end-1.04),(4.231,end-.49),(5.109,end+.111)],36,p)
            ring(back,"lights",1.398,h+.593,.083,36,6,p)
    finish(supports,"twelve-mast-heads",g)
    finish(shell,"service-pods",g)
    finish(back,"service-pod-fins",g)
    shops=retail_pod()
    unit=None
    for j in range(13):
        a=(.306+j*.1155)*pi
        p=at_angle(a,78.479,low)
        if abs(p.y)<36 or p.y>42 or abs(abs(p.x)-66.3)<12:continue
        if unit is None:unit=finish(shops,"retail-pod",g,p,-a)
        else:repeat(unit,g,p,-a)
    for j in range(1,6):
        for t in [-1,1]:
            p=along(j,119,24.89*t,low)
            if p.y>72:continue
            repeat(unit,g,p,pi/2-PHI*j)
    for side in [-1,1]:
        group_arch=node("arched-walkway",g,(side*66.312,0,0))
        arch_span(group_arch)
        path=skin()
        for sign in [-1,1]:
            start,stop=(32.907,81.94) if sign>0 else (-63.58,-32.907)
            rect(path,"ivory",-5.148,start,z-.871,5.148,stop,z-.002)
            for x in [-4.964,4.964]:
                glass_rail(path,[point(x,y) for y in circle(start,stop,24)],z)
        finish(path,"skybridge-approach",group_arch)
        stairs=escalator()
        finish(stairs,"paired-escalator",g,(side*66.312,-73.58,low))
        landing=skin()
        rect(landing,"tile",-2.827,-74.102,low,2.827,-73.581,low+.028)
        for v in (-55,-43,47,64):
            drum(landing,"platinum",.756,low,z-.477,16,(0,v,0))
        finish(landing,"arcade-supports",group_arch)
    # Suspended flag and rectangular rig orient the central hall.
    flag=skin()
    mid=point(0,-47.346,26.942)
    for x in [-3.729,3.729]:
        p=mid+point(x,0,0)
        rod(flag,"metal",p,lev(p,hub_attachment(p)),.022,6)
    beam(flag,"charcoal",mid+point(-3.921,0),mid+point(3.921,0),.107,.124)
    box(flag,"red",mid-UP*2.513,(7.5,.036,5.0))
    for x,y,r in [(-2.5,1.25,.75),(-1.25,2,.25),(-.75,1.5,.25),
                     (-.75,.75,.25),(-1.25,.25,.25)]:
        for sign in [-1,1]:
            pts=[]
            c=mid+point(-x,.026*sign,y-2.5)
            for j in range(10):
                v=(atan2(2.5+x,1.25-y) if r<.5 else 0)+sign*j*pi/5
                pts.append(c+point(sin(v),0,cos(v))*r*(1 if j%2==0 else .382))
            solid(flag,"orange",pts)
    finish(flag,"hall-orientation",g)

def hub_attachment(p):return roof_z(p)-1.203

# Assembly: road
def kerb(x,y,z):
    xx=min(168,abs(x))
    v=facade_at(xx).y+.267*max(0,abs(x)-168)
    return point(x,v+y+.00356*max(0,abs(x)-180)**2,z)

def entrance(g,p,n,d,z):
    shell,screen,awning=skin(),skin(),skin()
    # The local Y axis points out toward the taxi ranks.
    at=lev(p,z)
    for m in [-1,1]:
        for j in range(4):
            x=m*9.672-4.5+j*3
            for y in [.198,4.637]:
                rect(shell,"clear",x-1.494,y-.06,.115,x+1.494,y+.06,3.614)
                for v in [-1.481,0,1.481]:
                    box(shell,"metal",(x+v,y,1.789),(.093,.218,3.57))
                box(shell,"aluminium",(x,y,3.081),(2.996,.297,.28))
                box(shell,"orange",(x,y+.097,1.21),(2.918,.062,.101))
                for t in [-1,1]:
                    beam(shell,"metal",point(x+t*.11,y+.182,.988),point(x+t*.11,y+.182,1.527),.036,.041,up=(0,1,0))
        box(shell,"clear",(m*15.855,2.47,1.788),(.16,4.371,3.575))
        box(shell,"seal",(m*10.,4.589,3.44),(10.84,.372,.557))
        box(shell,"warm",(m*10.,4.781,3.39),(8.016,.015,.071))
        for q in [-1,1]:
            x=m*9.541+q*5.96
            rod(shell,"metal",point(x,1.92),point(x,6.97,4.808),.139,9)
            rod(shell,"aluminium",point(x,1.92),point(x,.47,4.104),.177,9)
    # Overlapping canopies, inclined steel ribs and thin eave.
    lines=[]
    for j in range(35):
        x=18.873*(j/17-1)
        end=11.76-3.551*(abs(x)/18.873)**3
        line=[point(x,y,4.107+.109*y-.0033*y*y+.091*cos(x*.228)) for y in circle(-.56,end,9)]
        lines.append(line)
        cheeks(awning,"aluminium",line,.222,.098)
    for j,(a,b) in enumerate(zip(lines,lines[1:])):
        loft(awning,"rail" if j%4 else "panel",[a,b],closed=False)
    for k in (3,7,9):
        cheeks(awning,"platinum",[ln[k] for ln in lines],.269,.203)
    # Signal panel and a legible large entrance number.
    box(screen,"ink",(0,3.821,2.157),(7.438,1.645,4.314),bevel=.194)
    box(screen,"screen",(0,4.661,2.65),(6.836,.099,2.47))
    for j in range(10):
        for k in [0,1]:
            w=1.911+.261*cos(.851*j+2*k)
            box(screen,"cool" if j else "orange",(-3.19+w/2+k*3.351,4.72,3.574-j*.218),(w,.026,.047))
            box(screen,"orange",(k*3.293-.518,4.72,3.574-j*.218),(.368,.026,.069))
    box(screen,"ink",(2.818,6.337,3.459),(2.315,.269,1.295),bevel=.038)
    digits(screen,n,point(2.818,6.495,3.452),point(-1,0),point(0,1),.858,"orange")
    for x in [1.89,3.75]:
        rod(screen,"seal",point(x,6.337,4.015),point(x,6.337,4.856),.039,7)
    for m,tag in [(screen,"roadside-flight-displays"),(awning,"glass-awnings"),(shell,"sliding-doors")]:
        if n>6 and m is awning:continue
        o=finish(m,tag,g,at,azimuth(d))
        if n>6:o.scale.z=.845

def road(root):
    palette()
    g=group(root,"two-departure-decks")
    decks,lanes,posts,guards=skin(),skin(),skin(),skin()
    for r,z in enumerate([HEIGHTS[3],HEIGHTS[2]]):
        for a,b,k,h in [(-.551,33.246,"sill",-.169),(0,12.775,"paving",0),
                        (12.775,32.468,"road",-.156),(32.321,33.312,"kerb",.06)]:
            paths=[]
            for x in circle(-260,260,140):
                paths.append([kerb(x,y,z+t) for y,t in ((a,-.862),(b,-.862),(b,h),(a,h))])
            loft(decks,k,paths,caps=True,smooth=False)
        for y,h in [(31.965,-.141),(13.112,-.141),(11.906,.007)]:
            cheeks(lanes,"orange" if y<12 else "mark",[kerb(x,y,z+h) for x in circle(-260,260,162)],.02,.204)
        for j in range(4):
            y=16.727+3.852*j
            for x in range(-257,257,9):
                a,b=kerb(x,y,z-.143),kerb(x+4.63,y,z-.143)
                beam(lanes,"mark",a,b,.162,.017)
        for x in range(-245,246,19):
            for y in [14.945,22.49,30.067]:
                p=kerb(x,y,z-.133)
                d=(kerb(x+1,y,z)-kerb(x-1,y,z)).normalized()
                v=right(d)
                beam(lanes,"mark",p-d*1.69,p+d*1.35,.212,.026)
                for side in [-1,1]:beam(lanes,"mark",p+d*1.523,p+d*.128+v*.653*side,.286,.022)
        for x in range(-234,235,2):
            p=kerb(x,12.021,z)
            drum(guards,"metal",.126,.009,.836,10,p)
            drum(guards,"orange",.134,.606,.74,10,p)
        line=[kerb(x,32.914,z) for x in circle(-260,260,172)]
        glass_rail(guards,line,z)
        for h in [.491,1.319]:
            pipe(guards,"anodised",[p+UP*h for p in line],.119,8)
        if not r:
            for i,x in enumerate(range(-252,253,28)):
                p=kerb(x,32.652,z)
                rod(posts,"metal",p,p+UP*7.762,.099,9)
                a=p+UP*7.421
                b=p+UP*8.161-point(0,3.916)
                rod(posts,"metal",a,b,.117,7)
                box(posts,"seal",b,(.459,1.023,.192))
                box(posts,"cool",b-UP*.115,(.362,.963,.063))
        for j,x in enumerate([-169,-99,-34,34,99,169]):
            p=kerb(x,0,z)
            d=(kerb(x+1,0,z)-kerb(x-1,0,z)).normalized()
            entrance(g,p,j+1+6*r,d,z)
    for x in range(-252,253,18):
        for y in [8.856,29.925]:
            p=kerb(x,y,0)
            for h,z in [(0,HEIGHTS[2]),(HEIGHTS[2],HEIGHTS[3])]:
                turn(posts,"wall",[(.923,h),(.747,h+.28),(.713,z-1.794),(1.173,z-1.284),(1.622,z-.713)],18,p)
    for m,name in [(decks,"dropoff"),(lanes,"lane-arrows"),(posts,"viaduct-piers"),(guards,"kerb-rails")]:finish(m,name,g)

# Assembly: wintergardens
def return_light(s,m,line):
    skins=[]
    for lower,higher in line:
        h=higher.z-lower.z
        points=[lower+UP*(h*u)+plane(higher-lower)*u**5.414 for u in circle(0,1,9)]
        skins.append(points)
        cheeks(m,"aluminium",points,.164,.084,up=point(1.231,.827,0))
    for a,b in zip(skins,skins[1:]):
        loft(s,"blue",[a,b],closed=False)
    for j in range(1,10):
        path=[p[j] for p in skins]
        big=j in [3,9]
        cheeks(m,"metal" if big else "seal",path,.392 if big else .069,.305 if big else .094)

def wintergardens(root):
    palette()
    g=group(root,"five-open-sky-courts")
    slab,ledges,wall,m=skin(),skin(),skin(),skin()
    for i in range(1,6):
        z=garden_z(i)
        n=38
        # End closures follow the flared longitudinal edges. The far
        # cross-passage is capped below the two overhanging eaves.
        for sign in [-1,1]:
            def corner(x):return along(i,x,sign*aperture(i,x))
            line=[]
            for x in circle(543,623,n):
                k=ENDFACE+(x-543)/80*(622.743-ENDFACE)
                a=along(i,x,sign*garden_w(x),z)
                b=ceiling(corner(k))
                line.append((a,b))
            return_light(wall,m,line)
            for k in range(n):
                a,b=line[k][0],line[k+1][0]
                beam(ledges,"kerb",a+.362*UP,b+.362*UP,.194,.723)
                if k%4==0:
                    p=slide(a,b,.572)
                    rod(ledges,"metal",p,p+UP*3.673,.112,8)
            for x in [553,585,613]:
                p=along(i,x,sign*(garden_w(x)-.146),z)
                def patch(u,v):return p+vec(i)*u+UP*v
                for u in [-2,-1,0,1,2]:
                    beam(m,"aluminium",patch(u,0),patch(u,3.2),.144,.128,up=vec(i))
                for v in [.049,1.112,2.833,3.17]:
                    beam(m,"aluminium",patch(-2,v),patch(2,v),.149,.071)
                solid(wall,"clear",[patch(-2,.043),patch(2,.043),patch(2,3.165),patch(-2,3.165)])
        line=[]
        for u in circle(-1,1,12):
            x=ENDFACE
            a=along(i,543,u*garden_w(543),z)
            b=along(i,x,u*aperture(i,x))
            line.append((a,ceiling(b)))
        return_light(wall,m,line)
        # Rolled outer crown at the remote end.
        cap=[]
        for u in circle(-1,1,22):
            rows=[]
            for f in circle(0,1,15):
                a=along(i,623,u*garden_w(623),z)
                x=622.743+f*5.198
                b=along(i,x,u*aperture(i,x))
                c=ceiling(b)
                target=18.43+1.233*(1-u*u)+2.36*u**8
                h=z+.12+(target-z)*(1-(1-f)**2)
                rows.append(slide(lev(a,h),lev(b,h),f*f))
            cap.append(rows)
            cheeks(m,"aluminium",rows,.297,.129,up=vec(i))
        for p,q in zip(cap,cap[1:]):loft(wall,"blue",[p,q],closed=False)
        for k in (2,4,6,8,10,12,14):cheeks(m,"outer",[r[k] for r in cap],.113,.188)
        terrace=[]
        for u in circle(-1,1,22):
            row=cap[round((u+1)*11)]
            p=row[-1]
            q=along(i,TIP,u*aperture(i,TIP),p.z-.259)
            terrace.append([p,q])
        for p,q in zip(terrace,terrace[1:]):
            loft(slab,"sill",[p,q],closed=False)
        for k in [-1,1]:
            edge=[a[k] for a in terrace]
            cheeks(ledges,"metal",edge,.633,.196)
        p,q=terrace[0][-1],terrace[-1][-1]
        # Mask the end of the nominal perimeter curtain under the fork.
        line=[v[-1] for v in terrace]
        loft(slab,"aluminium",[[lev(p,16.371) for p in line],line],closed=False)
        for end in [cap[0],cap[-1]]:
            v=1 if end is cap[-1] else -1
            edge=[along(i,k,v*aperture(i,k)) for k in circle(622.743,627.941,15)]
            loft(slab,"rolled",[end,[ceiling(w) for w in edge]],closed=False)
            capend=terrace[-1 if v>0 else 0]
            loft(slab,"rolled",[capend,[ceiling(plane(w)) for w in capend]],closed=False)
        # Distinct floor materials for each garden.
        key=["panel","tarmac","tile","pebble","sand","paving"][i]
        footprint=garden_cut(i)
        solid(slab,key,[lev(p,z+.022) for p in footprint])
        for x in circle(543,623,53):
            t=garden_w(x)
            beam(ledges,"grey",along(i,x,t,z+.024),along(i,x,-t,z+.024),.018,.011)
    for layer,key in [(slab,"courtyard-paving"),(ledges,"roofed-garden-passage"),(wall,"garden-glass"),
                      (m,"faceted-end-returns")]:finish(layer,key,g)

# Assembly: landscapes
def flowerbed(s,x,y,w,d,bloom=False):
    rect(s,"wall",x-w/2,y-d/2,0,x+w/2,y+d/2,.389,.053)
    rect(s,"understory",x-w/2+.099,y-d/2+.095,.357,x+w/2-.096,y+d/2-.106,.416)
    count=round(w*d*2.68)
    for k in range(count):
        p=point(x+sample(SOURCE,-.47,.47)*w,y+sample(SOURCE,-.47,.47)*d,.391)
        h=sample(SOURCE,.301,.754)
        if bloom:
            rod(s,"foliage3",p,p+h*UP,.015,4)
            a=sample(SOURCE,0,pi)
            oval(s,"orange",p+h*UP,(.111,.09,.082),7,4)
            for j in range(6):
                q=p+h*UP+at_angle(a+j*PHI,.115,.012)
                solid(s,"orange" if j%2 else "sand",[p+h*UP,q+at_angle(a+j*PHI-.96,.074,.067),q+at_angle(a+j*PHI,.102,.068),q+at_angle(a+j*PHI+.96,.077,.044)])
            for j in range(3):
                q=p+at_angle(a+j*2.42,.259,h*.289)
                solid(s,"foliage4",[p,q+UP*.337,q+UP*.074])
        else:
            oval(s,"foliage"+str(1+(k*7)%4),p+UP*h*.72,(.497,.49,h*.85),9,6)

def silk(g):
    s=skin()
    for side in [-1,1]:
        for j in range(4):
            x=side*(6.713+j*1.527)
            y=-26+j*19.314
            flowerbed(s,x,y,3.233,13.258)
            for k in range(26):
                p=point(x+sample(SOURCE,-1.36,1.36),y+sample(SOURCE,-6.2,6.2),.416)
                h=sample(SOURCE,3.542,8.162)
                o=p+UP*h+point(sample(SOURCE,-.705,.611),sample(SOURCE,-.635,.623))
                rod(s,"foliage2",p,o,.047,6)
                for n in range(13):
                    a=n*2.415+k
                    start=slide(p,o,.455+.041*n)
                    q=start+at_angle(a,sample(SOURCE,.36,.857),.41)
                    rod(s,"foliage4",start,q,.016,4)
                    for v in range(5):
                        c=slide(start,q,.589+v*.103)
                        t=a+v*1.748
                        solid(s,"foliage"+str(2+(v+j)%3),
                              [c,c+at_angle(t,.207,.058),c+at_angle(t+.342,.514,-.256),c+at_angle(t+.39,.147)])
    for j,key in enumerate(["ink","paving","wall"]):
        w=3.26 if j!=1 else 1.973
        rows=[]
        for k in range(106):
            y=-31.37+k*.647
            x=1.286*sin(y*.423)
            h=.053+.083*j
            row=[point(x+t*w,y,h if j!=2 else .17) for t in [-1,1]]
            if j<2:rows.append(row)
            else:
                for p in row:drum(s,"platinum",.074,.082,.154,8,p)
        if j<2:loft(s,key,rows,closed=False)
    for i in range(7):
        pipe(s,"chrome",[point(3.47*sin(t)+.233*i,14.641+8.593*cos(t),
                 .084+3.105*sin(t/2)+.29*i) for t in circle(0,tau,86)],.093,8)
    finish(s,"silk-ribbons-and-bamboo",g)

def tea(g):
    s=skin()
    for x in [-6.5,-3.31,5.67,9.421]:
        for y in [-26,-17,-8,1,10,19,28,37]:
            if abs(x)>9 and y<1:continue
            if abs(x)<4 and abs(y-10)<9:continue
            flowerbed(s,x,y,1.948,7.128)
            for j in range(5):
                oval(s,"foliage2",(x,y+(j-2)*1.241,.92),(.699,.608,.739),18,11)
    # Polished abstract tea tree over a mirror pool.
    rect(s,"seal",-4.711,4,.085,3.266,15,.355,.039)
    rect(s,"pond",-4.579,4.095,.33,3.127,14.873,.364)
    for j in range(12):
        a=tau*j/12
        path=[point(-.92,9.63)+at_angle(a+h*1.714,.213+.451*abs(cos(h*1.11)),h) for h in circle(.297,4,27)]
        p=path[-1]
        for k in range(1,6):
            path.append(p+at_angle(a,k*.562,.68*sqrt(k)-.112*k))
        taper(s,"chrome",path,.095,.031,8)
        for k in range(24):
            q=path[-(k%5+1)]
            oval(s,"anodised",q+at_angle(k*2.4,.401,.047),(.172,.178,.072),6,3)
    finish(s,"tea-terraces",g)

def fields(g):
    s=skin()
    for j in range(7):
        side=(-1)**j
        y=-30.58+10.755*j
        flowerbed(s,side*5.209,y,5.767+j*.495,7.927,True)
        rect(s,"walnut",side*5.309-2.14,y+4.133,.028,side*5.309+2.14,y+4.94,.476,.079)
        rect(s,"ochre",side*5.309-2.19,y+4.027,.439,side*5.309+2.19,y+5.013,.571,.046)
        if j%2:
            drum(s,"stone",.989,.162,.874,20,(6.037,y,0),.073)
            drum(s,"base",.121,.841,.937,12,(6.037,y,0))
    for x in [-5,5]:
        y=31.98
        rect(s,"pond",x-2.813,y-3.714,.109,x+2.815,y+3.714,.159)
        for i in range(54):
            p=point(x+sample(SOURCE,-2.6,2.6),y+sample(SOURCE,-3.3,3.3),.139)
            rod(s,"clear",p,p+UP*sample(SOURCE,1.149,3.887),.04,5)
    finish(s,"yellow-fields-and-water",g)
    grove(g,[(side*garden_w(580+y)*.771,y,.067,7.08+cos(y),y,True)
              for side in [-1,1] for y in range(-26,41,9)],3)

def porcelain(g):
    s=skin()
    for j in range(5):
        y=-29+j*15.36
        flowerbed(s,-8.318-.32*j,y,2.1,8.815)
        flowerbed(s,7.271+.42*j,y,2.159,7.386)
        for x in (-4.378,4.378):
            z=.227
            drum(s,"stone",1.187,.04,z,28,(x,y,0),.066)
            profile=[(.7,0),(.7,.17),(.625,.27),(.69,.763),(1.04,1.631),
                     (1.074,1.983),(1.04,2.12),(.66,2.486),(.426,2.619),(.36,2.872),
                     (.411,3.007),(.522,3.077),(.52,3.154),(.46,3.154),(.317,2.851)]
            mult=.762+.184*sin(y)+.038*j
            turn(s,"platinum",[(r*mult,h*mult) for r,h in profile],48,(x,y,z))
            for r,h in [(.714,.142),(.678,.684),(1.079,2),(.369,2.885)]:
                ring(s,"indigo",r*mult,z+h*mult,.033,48,6,(x,y,0))
            for k in range(16):
                path=[]
                for t in circle(0,tau,14):
                    h=1.341+.482*sin(t)
                    radius=1.086-max(0,1.754-h)*.397
                    a=k*tau/16+.109*cos(t)+.023*sin(t*2)
                    path.append(point(x,y,z)+at_angle(a,radius*mult,h*mult))
                pipe(s,"indigo" if j%2 else "rose",path,.036,5)
    for side in [-1,1]:
        x=8.24*side
        for y in [1.947,12.897]:
            for k in [-1,1]:drum(s,"walnut",.173,.034,3.833,10,(x+k*1.721,y,0))
        rect(s,"rail",x-2.391,.91,3.856,x+2.391,13.861,3.97)
        for k in range(39):box(s,"walnut",(x,1.207+.319*k,3.805),(4.595,.122,.11))
    finish(s,"painted-vessels",g)
    grove(g,[(f*6.186,j,.061,5.16,j*1.26,False) for j in [-21,-7,19,37] for f in [-1,1]],3)

def court_house(s,p,w,d):
    # Red posts, painted tie beams and a raised grey tile roof with
    # each tapering half-round cover tile modelled along its own fall.
    box(s,"stone",p+UP*.111,(2*w+.674,2*d+.38,.221))
    for sign in [-1,1]:
        for x in [-w,-w/3,w/3,w]:
            q=p+point(x,d*sign)
            drum(s,"pebble",.292,.214,.49,16,q,.049)
            drum(s,"rose",.153,.438,3.191,14,q)
            for i in range(3):
                box(s,"indigo" if not i%2 else "emerald",q+UP*(2.782+i*.172),
                    (.359+i*.216,.433+i*.188,.163))
        for j,key in enumerate(["red","emerald","gold","indigo","red"]):
            box(s,key,p+point(0,d*sign,2.683+j*.113),(2*w+.361,.368,.117))
        def eave(x,u):
            return p+point(x,u*sign*(d+.877),3.236+1.722*(1-u)**1.736+.347*u*(abs(x)/(w+.694))**4)
        lines=[[eave(x,u) for x in circle(-w-.731,w+.731,35)] for u in circle(0,1,15)]
        loft(s,"zinc",lines,closed=False)
        for h in circle(-w-.72,w+.72,round((2*w+1.44)/.203)):
            pipe(s,"sill",[eave(h,u)+.037*UP for u in circle(0,1,10)],.071,6)
        pipe(s,"rose",[q-UP*.045 for q in lines[-1]],.089,7)
        box(s,"red",p+point(w*sign,0,2.842),(.233,2*d+.68,.325))
    beam(s,"rim",p+point(-w-.961,0,5.052),p+point(w+.961,0,5.052),.328,.392)
    for side in [-1,1]:
        q=p+point(side*(w+.821),0,5.203)
        pipe(s,"grey",[q,q+UP*.336,q+point(side*.261,0,.57)],.149,8)

def china(g):
    s,a=skin(),skin()
    for x,y,w,d in [(-5.031,-26.913,3.022,3.721),(-7.772,-8.519,2.737,6.017),
                   (8.032,-2.99,2.971,3.673),(-9.53,14.57,3.404,4.853),
                   (11.417,22.23,2.644,4.164),(0,37.259,8.601,3.547)]:
        court_house(s,point(x,y),w,d)
    rows=[]
    for k in range(70):
        y=-22+k*.74
        mid=1.064*sin(y*.255)
        w=3.146+1.248*sin(y*.423)+.268*sin(y*.899)
        rows.append([point(mid+j*w,y,.156) for j in [-1,1]])
        for x in [mid-w,mid+w]:
            oval(a,"base" if k%3==0 else "stone",point(x,y,.289),
                 (sample(SOURCE,.42,.961),.63,sample(SOURCE,.254,.86)),14,8,.119)
    loft(s,"pond",rows,closed=False)
    for k in range(91):
        p=point(sample(SOURCE,-1.733,1.733),sample(SOURCE,-17.772,26.829),.175)
        oval(a,"emerald",p,(.193,.265,.026),8,4,.236)
        if k%4==0:oval(a,"rose",p+UP*.13,(.103,.101,.099),7,3)
    path=[point(x,12.532,.471+.855*cos(pi*x/13.197)) for x in circle(-6.535,6.535,26)]
    cheeks(a,"paving",path,.339,2.521)
    for sign in [-1,1]:
        offset=point(0,1.15*sign)
        for p in path[::2]:drum(a,"platinum",.099,0,.954,10,p+offset)
        for h in [.524,.889]:pipe(a,"platinum",[p+offset+UP*h for p in path],.097,8)
    finish(s,"courtyard-pavilions",g)
    a["smooth"]=[True]*len(a["smooth"])
    finish(a,"lotus-and-arch-bridge",g)
    grove(g,[(x,y,.052,h,x*y,False) for x,y,h in [(-6,-18,5),(6,-16,6),(6,6,4.3),
              (7,17,6),(-6,22,7),(-5,26,4),(8,31,5.2),(-11,29,6.33)]],4)

def landscapes(root):
    palette()
    g=group(root,"pier-gardens")
    for i,label in enumerate(["D-tea","C-porcelain","E-china","B-fields","A-silk"],1):
        base=along(i,580,0,garden_z(i)+.033)
        item=node(label,g,base,-i*PHI)
        if i==1:tea(item)
        if i==2:porcelain(item)
        if i==3:china(item)
        if i==4:fields(item)
        if i==5:silk(item)

# Assembly: bridges
def bridge_setout(p,d,count):
    # One or two fixed lead-ins. The outer heads fan clear of each
    # other. Their parking angle is independent of the local wall normal.
    result=[]
    for index,n in enumerate(count):
        side=int(index*2-1) if len(count)>1 else 0
        bearing=capangle(d)
        loc=p+23.416*d+side*9.102*right(d)
        direction=at_angle(bearing+.091*side,1)
        heads=[]
        for j in range(n):
            lane=j-(n-1)*.5
            angle=bearing+side*.104+lane*.243+(.093 if not lane and n<2 else 0)
            hd=at_angle(angle,1)
            start=loc+right(direction)*lane*4.675
            stop=start+hd*23.144
            heads.append((start,hd,stop))
        result.append((loc,direction,heads))
    return result

def fixed_gallery(branching):
    """Gate hall and first fixed gallery. Z at the aircraft apron."""
    s=skin()
    ho=HEIGHTS[1]
    rect(s,"seal",-4.69,-3,ho-.856,4.69,5.371,ho)
    rect(s,"bridge",-4.718,-2.981,ho+4.178,4.718,5.423,ho+4.77,.111)
    rect(s,"clear",-4.597,-2.979,ho,4.597,5.22,ho+4.167)
    for t in [-1,1]:
        for y in [.54,4.53]:
            x=3.367*t
            drum(s,"sill",.504,0,ho-.771,16,(x,y,0))
            drum(s,"metal",.622,0,.171,16,(x,y,0))
        for y in [.16,1.819,3.478,5.137]:
            box(s,"metal",(4.637*t,y,ho+2.111),(.125,.094,4.241))
    for f in range(branching):
        offset=1-f*2 if branching>1 else 0
        p=point(offset*2.326,3.922,ho)
        q=point(offset*9.102,23.416,ho)
        u=(q-p).normalized()
        r=right(u)
        for z,w,h,k in [(-.32,4.051,.644,"sill"),(.024,3.976,.073,"charcoal"),
                        (.49,3.871,.766,"aluminium"),(3.42,4.128,.216,"bridge"),(3.099,3.961,.457,"bridge")]:
            beam(s,k,p+UP*z,q+UP*z,w,h)
        for side in [-1,1]:
            off=side*r*1.862
            path=[slide(p,q,t)+off for t in circle(0,1,12)]
            for a,b in zip(path,path[1:]):
                solid(s,"blue",[a,a+UP*3.16,b+UP*3.16,b])
                beam(s,"aluminium",a,a+UP*3.14,.093,.103,up=r)
                if int(a.y)%2==0:
                    beam(s,"metal",a+UP*.636,b+UP*3.034,.082,.111)
            for z in [1.141,2.312,3.573]:
                beam(s,"metal",p+off+UP*z,q+off+UP*z,.083,.105)
            drum(s,"wall",.438,-ho,-.562,14,slide(p,q,.504)+off*.734)
        for j in range(17):
            a=p+u*(j+1)*(q-p).length/18+UP*3.551
            beam(s,"metal",a-r*2.017,a+r*2.017,.059,.048)
    return s

def turntable(heads):
    s=skin()
    ho=HEIGHTS[1]
    w=(heads-1)*2.3375
    if heads>1:
        rect(s,"bridge",-w-.526,-1.892,ho-.773,w+.526,1.797,ho+.223)
        rect(s,"metal",-w,-1.785,ho+.182,w,1.81,ho+3.723)
        rect(s,"bridge",-w,-1.686,ho+3.586,w,1.752,ho+3.869)
    for k in range(heads):
        p=point(k*4.675-w,0)
        drum(s,"sill",.834,.094,ho-.723,18,p)
        for rad,lo,hi,key in [(1.128,0,.36,"wall"),(.893,1.231,1.482,"orange"),
                 (1.927,ho-.754,ho-.161,"riser"),(1.969,ho-.161,ho+.36,"bridge"),
                 (1.931,ho+.371,ho+3.455,"outer"),(2.058,ho+3.455,ho+3.873,"bridge")]:
            drum(s,key,rad,lo,hi,24,p)
        for j in range(22):
            q=p+at_angle(j*tau/22,1.961)
            beam(s,"aluminium",q+UP*(ho+.331),q+UP*(ho+3.543),.116,.126)
    return s

def passenger_head():
    s=skin()
    # The sliding chambers enlarge along the travel axis. Model all
    # three sleeves, rail stops, glazing and both support beams.
    for j in range(3):
        y0=1.035+j*6.172
        y1=y0+7.428
        h=HEIGHTS[1]-.088-j*.121
        w=1.254+.138*j
        rect(s,"sill",-w,y0,h-.364,w,y1,h+.051)
        rect(s,"bridge",-w-.043,y0,h+.039,w+.043,y1,h+.688)
        rect(s,"bridge",-w,y0,h+2.931+j*.23,w,y1,h+3.314+j*.222)
        for sign in [-1,1]:
            x=w*sign
            base=h+.657
            top=h+2.973+j*.233
            solid(s,"blue",[point(x,y0,base),point(x,y1,base),point(x,y1,top),point(x,y0,top)])
            for y in circle(y0,y1,6):
                box(s,"aluminium",(x,y,(base+top)/2),(.082,.101,top-base+.124))
            for z in [base+.096,base+.746,top-.076]:
                box(s,"metal",(x,y0+3.721,z),(.071,7.432,.076))
            for y in [y0+.13,y1-.16]:
                box(s,"sill",(x,y,h+1.536+j*.126),(.177,.196,3.75+j*.214))
            box(s,"riser",(x*.874,y0+3.719,h-.423),(.256,7.416,.217))
    for sign in [-1,1]:
        # Wheel yoke, drive shaft, screw jack and paired tyres.
        x=sign*1.139
        rod(s,"riser",(x,16.581,.546),(x,16.581,3.19),.291,12)
        rod(s,"metal",(x,16.581,2.653),(x,16.581,5.111),.193,12)
        for yy in [16.027,17.162]:
            rod(s,"rubber",(x-.324,yy,.471),(x+.324,yy,.471),.471,14)
            rod(s,"metal",(x-.356,yy,.471),(x+.356,yy,.471),.256,12)
        box(s,"orange",(x,16.581,2.719),(.622,.613,.281))
        for k in [1.376,2.831,4.811]:
            box(s,"riser",(x,16.581,k),(.722,.652,.188))
        beam(s,"riser",point(x,16.581,3.781),point(x,18.682,5.048),.241,.291)
        box(s,"bridge",(1.623*sign,20.435,6.751),(.213,2.421,3.672))
    rect(s,"riser",-1.363,16.259,.569,1.374,16.923,1.246)
    rect(s,"aluminium",-1.504,16.285,4.709,1.516,16.844,5.01)
    # Rotating cab with an accordion seal where it meets the fuselage.
    drum(s,"metal",1.813,4.865,5.421,28,(0,21.133,0))
    drum(s,"outer",1.769,5.406,8.718,28,(0,21.133,0))
    drum(s,"bridge",1.886,8.641,9.026,28,(0,21.133,0))
    rect(s,"seal",-1.478,21.871,5.131,1.493,23.047,8.695)
    rect(s,"rubber",-1.443,23.02,5.287,1.459,23.298,8.609,.091)
    for j in range(7):
        rect(s,"rim",-1.57,22.042+j*.154,5.236,1.56,22.117+j*.154,8.759)
    rect(s,"bridge",-1.66,22.292,5.019,1.667,23.152,5.361)
    rect(s,"dull",-.965,18.339,9.118,.993,19.727,9.726)
    for j in range(8):box(s,"seal",(0,18.492+j*.141,9.737),(1.687,.048,.024))
    # Maintenance stair, platform and handrail outside the head tunnel.
    rect(s,"metal",1.45,18.747,5.036,2.852,21.326,5.24)
    for j in range(24):
        box(s,"sill",(2.25,12.307+j*.271,.21747*(j+1)),(1.026,.274,.093))
    for x in [1.792,2.714]:
        for y,z in [(12.21,.085),(14.411,1.868),(16.62,3.654),(18.827,5.17),(21.31,5.17)]:
            rod(s,"metal",(x,y,z),(x,y,z+1.035),.038,6)
        for z in [.057,.636,1.102]:
            pipe(s,"orange" if z>1 else "riser",[(x,12.209,z),(x,18.835,5.173+z),(x,21.32,5.173+z)],.048,6)
    return s

def bridges(root):
    palette()
    g=group(root,"passenger-boarding-bridges")
    numbers=skin()
    gates=gate_layout()
    bodies,tables={},{}
    heads=None
    tips=[]
    n=0
    for k,(i,p,d,count) in enumerate(gates):
        w=len(count)
        lead=node("boarding-gate",g,p,-capangle(d),arm_count=w,pier=i)
        if w not in bodies:
            bodies[w]=finish(fixed_gallery(w),"fixed-lead-in",lead)
        else:repeat(bodies[w],lead)
        for loc,direction,arms in bridge_setout(p,d,count):
            n+=1
            nhead=len(arms)
            if nhead not in tables:
                tables[nhead]=finish(turntable(nhead),"bridge-rotunda",g,loc,-capangle(direction))
            else:repeat(tables[nhead],g,loc,-capangle(direction))
            panel=loc+UP*10.926
            box(numbers,"ink",panel,(3.582,.362,1.911),-capangle(direction),.058)
            digits(numbers,n,panel+direction*.209,-right(direction),direction,1.178,"orange")
            for u in [-1,1]:
                q=panel+right(direction)*u*1.114
                beam(numbers,"metal",q-1.522*UP,q-.841*UP,.117,.132,up=direction)
            for start,hd,tip in arms:
                if heads is None:
                    heads=finish(passenger_head(),"telescopic-head",g,start,-capangle(hd))
                else:repeat(heads,g,start,-capangle(hd))
                tips.append(tip)
    g["gates"]=len(gates)
    g["bridges"]=n
    g["heads"]=len(tips)
    g["minimum_tip_separation"]=min(dist(p,q) for j,p in enumerate(tips) for q in tips[:j])
    if g["minimum_tip_separation"]<10:raise RuntimeError("Check bridge parking configuration")
    finish(numbers,"stand-signs",g)

# Assembly: waiting
def lounge_bench():
    s=skin()
    for sign in [-1,1]:
        for j in range(5):
            x=(j-2)*.606
            box(s,"seatback",(x,sign*.333,.431),(.547,.485,.106),bevel=.043)
            box(s,"seating",(x,sign*.097,.679),(.563,.112,.525),bevel=.029,tilt=.143*sign)
        for j in range(6):
            x=(j-2.5)*.606
            pipe(s,"metal",[point(x,sign*.21,.388),point(x,sign*.169,.603),
                 point(x,sign*.237,.656),point(x,sign*.479,.656)],.027,5)
        box(s,"seal",(0,sign*.326,.332),(3.046,.162,.124))
        for x in [-1.057,1.057]:
            beam(s,"grey",point(x,sign*.482,.046),point(x,sign*.264,.348),.084,.139)
            box(s,"aluminium",(x,sign*.454,.041),(.163,.211,.072))
    return s

def waiting(root):
    palette()
    g=group(root,"lounges")
    bench=None
    kiosks,signs=skin(),skin()
    for i in range(1,6):
        axis=vec(i)
        t=right(axis)
        start=314 if i in (1,5) else 254
        z=HEIGHTS[2]
        for x in range(start,510,38):
            for side in [-1,1]:
                for j in range(4):
                    center=along(i,x+j*2.288,side*15.035,z)
                    if bench is None:
                        bench=finish(lounge_bench(),"paired-seat-bank",g,center,-PHI*i)
                    else:repeat(bench,g,center,-PHI*i)
            base=along(i,x+15,0,z)
            box(kiosks,"walnut",base+1.641*UP,(6.076,14.283,3.268),-PHI*i,.166)
            box(kiosks,"offwhite",base+3.456*UP,(7.153,15.226,.628),-PHI*i,.212)
            for side in [-1,1]:
                for j in range(7):
                    center=base+axis*(j-3)*1.738+t*side*3.082
                    box(kiosks,"window",center+UP*1.529,(.13,1.582,2.711),-PHI*i)
                    box(kiosks,"lights",center+UP*2.976,(.166,1.609,.051),-PHI*i)
                    box(kiosks,"aluminium",center+UP*.469,(.185,1.609,.073),-PHI*i)
            for side in [-1,1]:
                q=base+axis*7.173*side+UP*3.134
                box(kiosks,"ink",q,(4.147,.18,1.168),-PHI*i)
                box(kiosks,"orange",q+axis*side*.121,(2.806,.039,.214),-PHI*i)
    for i,(wing,p,d,count) in enumerate(gate_layout()):
        a=right(d)
        for z in HEIGHTS[1:3]:
            # Inward-facing signal board and luminous gate number.
            c=p-d*2.569+UP*z
            ang=-capangle(d)
            box(signs,"seal",c+UP*3.461,(4.783,.331,1.137),ang)
            box(signs,"orange",c-d*.176-a*1.68+UP*3.46,(1.01,.097,.704),ang)
            digits(signs,i+1,c-d*.194+UP*3.464,a,-d,.788,"warm")
            for side in (-1,1):
                v=c+a*1.866*side
                rod(signs,"metal",v,v+UP*3.322,.072,7)
                box(signs,"walnut",v-d*.617+UP*.533,(1.377,.824,1.067),ang)
                box(signs,"platinum",v-d*.617+UP*1.037,(1.412,.931,.163),ang)
    finish(kiosks,"airside-retail",g)
    finish(signs,"gate-identifiers",g)
