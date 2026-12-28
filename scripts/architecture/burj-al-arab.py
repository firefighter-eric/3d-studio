"""Jumeirah Burj Al Arab, before the refurbishment. Construction in metres.

The original island deck is the local z=0 datum for all hotel assemblies.
The sea datum sits 5.5 m lower and is the bottom of the complete GLB.
Looking from shore along +Y, the two guest wings diverge towards -Y.
"""
from math import tan

finishes.update({
    "granule":("8d8274",.029,.796),"white":("ecebe3",.249,.302),"pearl":("e1e3df",.321,.284),
    "enamel":("f1f0e9",.221,.331),"tile":("e9e9e3",.263,.361),
    "jewel":("71899b",.696,.179),"silver":("bdc6cc",.69,.248),
    "cleat":("586b7b",.592,.345),"rod":("a6acaf",.529,.278),
    "screen":("202c37",.504,.443),"silk":("efece2",.018,.526),
    "skin":("f6f2e6",.026,.531),"tape":("d9d6c9",.063,.658),
    "linen":("e1dcc9",.206,.52),"foil":("fcfbf2",.12,.471),
    "cobalt":("233f64",.582,.152),"teal":("32617a",.604,.159),
    "cool":("344b65",.628,.172),"fern":("57838f",.617,.171),
    "pane":("284157",.553,.148),"ribbon":("374755",.53,.225),
    "deep":("14293d",.627,.177),"rivet":("9aa4ab",.623,.362),
    "rubber":("262b33",.104,.581),"satin":("dcddd6",.615,.258),
    "stone":("dfcfb6",.074,.56),"reef":("cbbba1",.063,.707),
    "buff":("d9c9b1",.085,.747),"chalk":("ebe2ca",.044,.637),
    "pad":("275547",.051,.691),"paint":("f6f4de",.135,.458),
    "amber":("f4c94e",.221,.354),"red":("bd3523",.17,.289),
    "lane":("b78671",.089,.644),"reddish":("a2685d",.073,.59),
    "walk":("d3ae91",.064,.54),"curb":("eadabc",.068,.576),
    "dark":("3e382e",.167,.419),"mint":("508479",.45,.19),
    "brass":("c29b57",.727,.224),"gold":("e7c171",.66,.223),
    "waterline":("a1d6d8",.318,.149),"waterjet":("8bc3c1",.233,.132),
    "lagoon":("0b8c9d",.313,.096),"blue":("0e7c92",.314,.119),
    "aquamarine":("32a8b5",.344,.102),"sand":("ecd9b7",.019,.782),
    "linen2":("ebe5d8",.019,.755),"cushion":("e2dac7",.011,.776),
    "deck":("b59275",.082,.5),"ipe":("886047",.092,.446),
    "canopy":("f4eddf",.134,.483),"slate":("41474c",.46,.381)
})
for j,key in enumerate(("1d4267","305779","234b69","2c506c","2d536d","355d73","3a6683")):
    finishes["azure"+str(j)]=(key,.682,.139+.004*j)

DECK=5.5
TOP=321.
MAST=60.
SKY=190.
HELI=212.-DECK
PAD_R=13.5
PAD_Y=-73.51
GLASS=14.
TENSILE=182.
SECTION=7.
ROOF=196.
STAYS=(59.,122.,185.)
OVERHANG=27.
def v(x=0,y=0,z=0):return Vector((x,y,z))
def axis(a,r=1,z=0):return v(r*cos(a),r*sin(a),z)
def mid(a,b,t):return a+(b-a)*t
def up(z):return v(z=z)
def unit(x):return min(1.,max(0.,x))
def deck(label,root):return node(label,root,(0,0,DECK))
def line(s,key,a,b,r=.032,n=8):rod(s,key,a,b,r,n)
def run(s,key,points,w,h=None):
    for p,q in zip(points,points[1:]):beam(s,key,p,q,w,h)
def strip(s,key,p,q,z,h,w):
    beam(s,key,p+up(z+h/2),q+up(z+h/2),w,h)
def orient(pts):
    area=sum(p.x*q.y-q.x*p.y for p,q in zip(pts,pts[1:]+pts[:1]))
    return pts if area>0 else pts[::-1]
def slab(s,key,pts,z,h):
    poly=orient(pts)
    loft(s,key,[[p+up(a) for p in poly] for a in (z,z+h)],smooth=False,caps=True)
def wall(s,key,p,q,t,r,normal,w):
    # Four points in elevation, bottom left, bottom right, top right, top left.
    pts=[p,q,t,r]
    if (q-p).cross(r-p).dot(normal)<0:pts=pts[::-1]
    loft(s,key,[pts,[c+normal*w for c in pts]],smooth=False,caps=True)
def step(z,K):
    # Cubic Hermite interpolation of plan offsets, tangents in m per m.
    if z<=K[0][0]:return K[0][1]
    for (x,a,u),(y,b,w) in zip(K,K[1:]):
        if z<=y:
            t=(z-x)/(y-x)
            return mid(a,b,t*t*(3.-2.*t))+(y-x)*t*(1.-t)*(u*(1.-t)-w*t)
    return K[-1][1]

def sail_size(z):
    x=step(z,[(0,23.68,.038),(14,24.1,.034),(59,25.,0),
              (122,22.98,-.077),(182,14.53,-.194),(196,12.12,-.186)])
    d=step(z,[(0,83.06,.263),(14,86.5,.2),(59,92.25,.048),
              (122,87.96,-.197),(182,67.85,-.461),(196,61.2,-.5)])
    return x,d
def front(z,side=1,f=0):
    x,d=sail_size(z)
    return v(side*(x+f*15.),-d+f*6.42,z)
def backbone(z,side=1):
    # Forward heel of the inclined rear leg.
    return v(side*(16.88-(z-59)*.031),-21.11+(z-59)*.046,z)
def bow(z,side=1):
    d=step(z,[(0,76.,.222),(59,82.9,.009),(122,78.,-.177),
              (185,59.3,-.448),(223,38.2,-.711),(273,1.35,-.906)])
    return v(side*(5.58+d*.561),-d,z)
def head(z,side=1):
    return v(side*(8.382-.0063*z),-11.97,z)
def axis_leg(z,side=1):
    bottom=backbone(z,side)
    p=step(z,[(0.,8.771,-.121),(34.,5.464,-.038),(179.,4.462,-.008),
              (230.,4.775,.008),(273.,5.311,0)])
    return v(p*side,step(z,[(0,4.1,.105),(41,7.623,0),(191,6.226,-.006),
                            (239,3.671,-.078),(273,.87,-.056)]),z),bottom
def facing(a,b):
    u=(b-a).normalized()
    return v(-u.y,u.x,0.)
def edge(a,b,side):
    return side*facing(a,b).normalized()
def cover(s,key,p,q,r,t,n):
    pts=[p,q,r,t]
    if (q-p).cross(t-p).dot(n)<0:pts=pts[::-1]
    solid(s,key,pts)
def profile(center,t,n,w,d,bevel):
    pts=[]
    for i in range(4):
        a=pi*.5*i
        for k in circle(a,a+pi*.5,4):
            pts.append(center+t*((w/2-bevel)*(1 if i in (0,3) else -1)+bevel*cos(k))
                            +n*((d/2-bevel)*(1 if i in (0,1) else -1)+bevel*sin(k)))
    return pts
def sail(z,t,outer=1,billowing=True):
    # Circular section through one horizontal truss. The membrane
    # pulls back between arches. Reverse curvature at the edges gives
    # the bays visible saddle surfaces from low sun angles.
    half,base=sail_size(z)
    depth=half*.384
    radius=(half*half+depth*depth)/(2*depth)
    a=asin(half/radius)*t
    height=0.
    if billowing:
        f=((z-GLASS)/14.)%1.
        height=1.385*sin(pi*f)**1.074*(1-t*t)**.647
    gap=.50*(1-outer)
    return v(radius*sin(a),-base-depth+radius*(1-cos(a))+height+gap,z)

def bolt_axis(s,p,n,r=.086,h=.108):
    line(s,"rivet",p-n*.036,p+n*.016,r*1.259,14)
    line(s,"silver",p,p+n*h,r,6)
def collar(s,p,d,r,w=.112):
    line(s,"silver",p-d*w,p+d*w,r,18)
    line(s,"pearl",p-d*w*.78,p+d*w*.78,r*1.051,18)

def bez(a,b,c,d,t):
    return a*(1-t)**3+3*b*t*(1-t)**2+3*c*t*t*(1-t)+d*t**3
def outline():
    right=[]
    for xy in (((0,-133.4),(31.,-133.4),(54,-125),(72.,-108.5)),
               ((72.,-108.5),(83.,-97.),(86.,-84.),(78.2,-67.)),
               ((78.2,-67.),(67.,-44.),(38.,11.),(24.5,33.)),
               ((24.5,33.),(17.,45.),(11.,46.),(0,46.))):
        a,b,c,d=[v(x,y) for x,y in xy]
        right.extend(bez(a,b,c,d,j/48) for j in range(48))
    return right+[v(0,46.)]+[v(-p.x,p.y) for p in right[:0:-1]]

def circle_pts(r,n,dy=0,dx=0):
    return [v(dx,dy)+axis(j*tau/n,r) for j in range(n)]
def shift_border(P,d):
    return [p-facing(P[i-1],P[(i+1)%len(P)])*d for i,p in enumerate(P)]
def station(P,n,offset=0.):
    points=P+[P[0]]
    ds=[(q-p).length for p,q in zip(points,points[1:])]
    length=sum(ds)
    result=[]
    j=0
    a=0.
    for i in range(n):
        dist=length*(i+offset)/n
        while j<len(ds)-1 and dist>a+ds[j]:
            a+=ds[j]
            j+=1
        result.append(mid(points[j],points[j+1],(dist-a)/ds[j]))
    return result
def edging(s,key,P,w,z,h):
    for a,b in zip(P,P[1:]+P[:1]):strip(s,key,a,b,z,h,w)
def band_path(s,key,P,Q,z,h):
    # Quad strips avoid triangular caps spanning a concave annular path.
    for i,(p,q) in enumerate(zip(P,P[1:])):
        slab(s,key,[p,q,Q[i+1],Q[i]],z,h)


# Marine deck. Defined in polar coordinates at the curved seaward end.
# The area calculation uses the design waterline, before inserting spas.
RADIUS=120.
OVERFLOW=80.
SPAN=OVERFLOW/RADIUS
INNER=sqrt(RADIUS*RADIUS-2.*824./SPAN)
BREADTH=52.
WATER_WIDTH=612./BREADTH
END_X=59.0
END_ANGLE=asin(END_X/RADIUS)
END_Y=27.+RADIUS*cos(END_ANGLE)
PATIO=.306
BEACH=1.116
SUNDECK=2.18
def fan(a,r=RADIUS,z=0.):return v(r*sin(a),27.+r*cos(a),z)
def width(y):return 27.5+(END_X-27.5)*(y-47)/(END_Y-47)
def ripple(x,y):
    return .011*sin(2.31*x+6.32*y)+.007*sin(13*x-3.04*y)+.003*sin(17*x+16*y)
def cornice(s,points,w,z,h,key="chalk"):
    for p,q in zip(points,points[1:]):strip(s,key,p,q,z,h,w)
def blue_glass(s,points,h,base,light=False):
    for a,b in zip(points,points[1:]):
        strip(s,"glazed",a,b,base,h,.027)
        strip(s,"white",a,b,base,.162,.127)
        strip(s,"satin",a,b,base+h,.054,.061)
        line(s,"silver",a+up(base),a+up(base+h),.037,6)
        if light:
            box(s,"led",a+up(base+.125),(.069,.074,.1))
    p=points[-1]
    line(s,"silver",p+up(base),p+up(base+h),.037,6)
def stair_flight(s,lo,hi,n,start,end,d,depth):
    # Riser levels are generated from the actual adjacent deck elevations.
    for i in range(n):
        p=mid(start,end,(i+.5)/n)
        z=mid(lo,hi,(i+1)/n)
        beam(s,"chalk",p-d*depth/2+up((lo+z)/2),p+d*depth/2+up((lo+z)/2),
             (end-start).length/n+.012,z-lo)

# Assembly: skeleton
def skeleton(root):
    parent=deck("steelwork",root)
    s=skin()
    seams=skin()
    # Main curved outriggers. Each beam bends in an inclined vertical
    # plane. The cross-section turns normal to that path all the way up.
    for side in (-1,1):
        def section_at(z):
            p=bow(z,side)
            w=(bow(z+.08,side)-bow(z-.08,side)).normalized()
            side_axis=v(.87217,.48930*side,0)
            thick=w.cross(side_axis).normalized()
            across=thick.cross(w).normalized()
            breadth=step(z,[(0,5.115,0),(127,5.141,-.002),(222,4.345,-.011),(273,3.436,-.011)])
            depth=step(z,[(0,6.644,0),(95,6.3,-.003),(217,5.711,-.006),(273,5.31,-.008)])
            return profile(p,across,thick,breadth,depth,.197)
        rows=[section_at(z) for z in circle(.303,271.495,390)]
        loft(s,"white",rows,caps=True,smooth=False)
        for j in range(99):
            z=1.698+j*2.73
            shape=section_at(z)
            tube(seams,"rivet" if j%3==0 else "pearl",shape+[shape[0]],.022,5)
        for j in (0,5,10,15):
            path=[mid(a[j-1],a[j],.5) for a in rows]
            tube(seams,"pearl",path,.024,5)
        p=bow(.532,side)-up(.532)
        for h,r,b,mat in ((.776,5.226,.19,"buff"),(1.336,4.5,.64,"tile"),
                          (1.594,4.184,1.326,"rivet")):
            drum(s,mat,r,b,h,64,p,.092)
        for a in range(32):
            c=p+axis(a*pi/16,4.056,1.256)
            drum(seams,"cleat",.092,.021,.383,8,c)
            drum(seams,"rod",.067,.327,.496,8,c)
        # Tapered rear buttresses. Both legs nearly meet around the open
        # lattice of the mast. A tapered gap remains above the restaurant.
        def brace_at(z):
            a,b=axis_leg(z,side)
            t=unit((z-189)/84)
            b=mid(b,v(side*6.76,-3.665,z),t**1.473)
            x=(b-a).normalized()
            n=facing(a,b)
            w=3.254+.331*cos(z*.017)
            return profile(mid(a,b,.5),x,n,(b-a).length,w,.137)
        fork=[brace_at(z) for z in circle(.129,272.778,280)]
        loft(s,"enamel",fork,smooth=False,caps=True)
        for j in range(126):
            z=.386+2.164*j
            shape=brace_at(z)
            tube(seams,"pearl" if j%5 else "silver",shape+[shape[0]],.018,5)
        for i in (4,14):
            for j in range(1,9):
                path=[mid(sh[i],sh[i+1],j/9) for sh in fork[:246]]
                tube(seams,"pearl",path,.019,5)
        # The white triangular haunch makes a continuous transition
        # between the back strut and the arc, leaving the centre open.
        p,q=axis_leg(247,side)
        a=v(side*5.762,-1.15,269.664)
        beam(s,"white",a,mid(p,q,.27),4.33,5.268,up=(side,.5,0))
        for z in (30.311,36.384):
            a,b=axis_leg(z,side)
            d=edge(a,b,side)
            p=mid(a,b,.24)+d*1.97
            line(seams,"rivet",p-d*.837,p+d*.151,1.167,44)
            line(seams,"cleat",p+d*.097,p+d*.201,.949,36)
            x=(b-a).normalized()
            for k in range(-5,6):
                r=.161*k
                l=sqrt(.97**2-r*r)
                line(seams,"silver",p+up(r)-x*l+d*.218,p+up(r)+x*l+d*.218,.029,6)
    finish(s,"swept-legs",parent)
    finish(seams,"metal-tiles",parent)

# Assembly: trusses
def trusses(root):
    parent=deck("lateral-support",root)
    beams=skin()
    rail=skin()
    for side in (-1,1):
        for i,z in enumerate(STAYS):
            a=backbone(z,side)
            b=bow(z,side)
            n=edge(a,b,side)
            t=(b-a).normalized()
            # The colour change under each tier is a recessed soffit.
            beam(beams,"tile",a-t*.95,b+t*.537,3.872,3.583)
            for k in (-1,1):
                beam(beams,"pearl",a+up(1.451*k),b+up(1.451*k),3.963,.417)
                beam(rail,"silver",a+n*1.945+up(k*1.556),b+n*1.945+up(k*1.556),.098,.076)
            for j in range(34):
                r=mid(a,b,j/34)
                beam(rail,"silver",r+1.942*n-up(1.73),r+1.942*n+up(1.73),.032,.066,up=n)
            # White circular covers and maintenance rail above the tie.
            count=7 if i<2 else 5
            for j in range(count):
                c=mid(a,b,(j+1)/(count+1))+up(1.661)
                line(rail,"silver",c-n*.522,c+n*.774,1.562,32)
                line(rail,"white",c+n*.734,c+.873*n,1.465,32)
                line(rail,"pearl",c+n*.851,c+.933*n,1.311,32)
                for k in range(12):
                    th=k*pi/6
                    p=c+t*(1.399*cos(th))+up(1.399*sin(th))
                    line(rail,"rivet",p+n*.864,p+n*.93,.055,7)
                for k in (-1,1):
                    q=c+t*.81*k
                    beam(rail,"rod",q-up(.232)-.754*n,q+up(.768)-.484*n,.082,.082)
            for j in range(41):
                p=mid(a,b,j/40)-n*1.37+up(1.658)
                line(rail,"rivet",p,p+up(1.229),.029)
            for h in (2.286,2.879):
                line(rail,"silver",a-n*1.37+up(h),b-n*1.37+up(h),.037)
            bottom=(12.64,63.03,126.91)[i]
            p=backbone(bottom,side)
            q=bow(z-2.064,side)
            d=(q-p).normalized()
            # Triangular tubular truss between welded end shoes.
            # 85 m between the end plates for the longest member.
            cut=max(.535,((q-p).length-85.)/2)
            r0=p+d*cut
            r1=q-d*cut
            t0=(r1-r0).normalized()
            u=t0.cross(n).normalized()
            w=u.cross(t0).normalized()
            if w.dot(n)<0:w=-w
            cross=[u*2.06-w*.73,-u*2.06-w*.73,w*1.727]
            s=skin()
            pitch=9 if i!=2 else 8
            def point(k,t):
                return mid(r0,r1,t)+cross[k]*(.151+.849*min(1,t*6,(1-t)*6))
            for k in range(3):
                for j in range(pitch):
                    v0=j/pitch
                    v1=(j+1)/pitch
                    P=point(k,v0)
                    Q=point(k,v1)
                    A=point((k+1)%3,v0)
                    B=point((k+1)%3,v1)
                    line(s,"white",P,Q,.287,20)
                    line(s,"pearl",P,A,.124,12)
                    if j%2:line(s,"white",P,B,.18,12)
                    else:line(s,"white",A,Q,.18,12)
                    if j==pitch-1:line(s,"pearl",Q,B,.124,10)
                    oval(s,"white",P,(.33,.33,.33),12,8)
                    for h in (.08,.099):
                        cen=mid(P,Q,h)
                        line(s,"pearl",cen-t0*.056,cen+t0*.056,.321,12)
                for c,r,h in ((p,r0,0),(q,r1,1)):
                    line(s,"white",c,point(k,h),.292,18)
            for c,r in ((p,r0),(q,r1)):
                line(s,"white",c-d*.091,r+d*.12,.754,24)
                line(s,"rod",r-d*.093,r+d*.105,.826,24)
                for j in range(16):
                    angle=j*pi/8
                    m=r+(u*cos(angle)+w*sin(angle))*.742
                    line(s,"silver",m-d*.145,m+d*.172,.049,7)
            finish(s,"tubular-diagonal",parent)
    finish(beams,"lateral-ties",parent)
    finish(rail,"inspection-rail",parent)

# Assembly: wings
def wings(root):
    parent=deck("guest-wings",root)
    shell=skin()
    trim=skin()
    # The two outer walls form the arms of a V. Each seven-metre
    # duplex is glazed between broad white bands. Front corner windows
    # turn in plan and taper towards the top level.
    for side in (-1,1):
        jamb=skin()
        for i in range(28):
            unit_wall=skin()
            z0=SECTION*i
            z1=z0+SECTION
            for facekey in (0,1):
                def get(z,t):
                    if facekey==0:return mid(head(z,side),front(z,side,1.),t)
                    return front(z,side,1-t)
                normal=edge(get(z0,0),get(z0,1),side)
                count=24 if not facekey else 6
                for j in range(count):
                    u=j/count
                    e=(j+1)/count
                    k=(j*21+i//4+facekey*3+i%2)%17
                    key="azure"+str((k+facekey+i//8)%7 if k<5 else (facekey*4+2*(i//8)+side)%7)
                    # Glazing, the recessed intermediate floor and a
                    # separate row of gaskets behind all four edges.
                    for a,b in ((z0+.566,z0+3.486),(z0+3.511,z1-.607)):
                        p,q,r,t=get(a,u),get(a,e),get(b,e),get(b,u)
                        wall(unit_wall,key,p,q,r,t,normal,.107)
                    for a,finish_key,panel_h in ((z0,"pearl" if j%8 else "tile",.602),
                                    (z1-.621,"white",.625)):
                        p,q,r,t=get(a,u),get(a,e),get(a+panel_h,e),get(a+panel_h,u)
                        wall(unit_wall,finish_key,p,q,r,t,normal,.254)
                        beam(unit_wall,"silver",p+normal*.264,t+normal*.264,.026,.028,up=normal)
                    for z,h,key,d in ((z0+.599,.121,"silver",.166),
                                      (z0+3.502,.094,"cobalt",.079),
                                      (z1-.613,.158,"screen",.16)):
                        beam(unit_wall,key,get(z,u)+d*normal,get(z,e)+d*normal,.146,h)
                    beam(unit_wall,"gasket",get(z0+.579,u)+normal*.103,
                         get(z1-.61,u)+normal*.103,.059,.089,up=normal)
                    if j%4==0:
                        beam(unit_wall,"jewel",get(z0+.592,u)+normal*.136,
                             get(z1-.61,u)+normal*.136,.061,.062,up=normal)
                    if k in (3,8) and i not in (0,27) and not facekey:
                        z=z0+4.889
                        p=get(z,u)+normal*.149
                        q=get(z,e)+normal*.149
                        beam(unit_wall,"cool",p,q,.051,.088)
                for t in (0,1):
                    a,b=get(z0,t),get(z1,t)
                    beam(jamb,"pearl",a,b,.426,.482,up=normal)
                    beam(jamb,"silver",a+normal*.241,b+normal*.241,.182,.109,up=normal)
                if i==0:
                    a,b=get(0,0),get(0,1)
                    for j in range(19 if not facekey else 4):
                        f=mid(a,b,(j+.5)/(19 if not facekey else 4))+normal*.147
                        drum(trim,"pearl",.156,.19,6.88,16,f)
            finish(unit_wall,"duplex-front",parent)
            def plan(z):
                a=front(z,side)
                return orient([head(z,side),front(z,side,1.),a,
                    mid(a,v(7*side,-14,z),.833),v(4*side,-16,z)])
            # Tapered floor edges and visible atrium-side galleries.
            loft(shell,"tile",[plan(z1-.42),plan(z1-.047)],caps=True,smooth=False)
            a0,a1=front(z0,side),front(z1,side)
            b0,b1=mid(a0,v(7*side,-14,z0),.833),mid(a1,v(7*side,-14,z1),.833)
            n=edge(a0,b0,side)
            for j in range(8):
                t,e=j/8,(j+1)/8
                p,q,r,t0=mid(a0,b0,t),mid(a0,b0,e),mid(a1,b1,e),mid(a1,b1,t)
                wall(shell,"deep" if j%2==0 else "pane",p,q,r,t0,n,.126)
                beam(trim,"linen",p,t0,.234,.223,up=n)
                beam(trim,"white",p+n*.296,q+n*.296,.771,.732)
                for z in (.898,1.227):beam(trim,"brass",p+n*.45+up(z),q+n*.45+up(z),.044,.048)
        finish(jamb,"wing-corners",parent)
    finish(shell,"atrium-side",parent)
    finish(trim,"gallery-rails",parent)

# Assembly: membrane
def membrane(root):
    parent=deck("fabric",root)
    paint("sewn","f7f6ed",.047,.482,.959)
    paint("veil","eeeae0",.029,.496,.959)
    hems=skin()
    for j in range(12):
        z0=GLASS+14*j
        z1=z0+14
        s=skin()
        stations=circle(-1,1,160)
        for outside in (0,1):
            rows=[]
            for z in circle(z0,z1,48):
                rows.append([sail(z,t,outside) for t in stations])
            if not outside:rows=[list(reversed(row)) for row in rows]
            loft(s,("veil" if j%3==1 else "sewn") if outside else "linen",rows,closed=False)
        # Cut-and-weld lines run between truss stations. The seam tape is
        # a strip on the fabric, with a second bead under the clamped hems.
        for i in range(1,22):
            a=2*i/22-1
            rows=[]
            for z in circle(z0,z1,21):
                p=sail(z,a)
                t=(sail(z,a+.002)-sail(z,a-.002)).normalized()
                u=v(t.y,-t.x)*.012
                rows.append([p+u-t*.022,p+u+t*.022])
            loft(hems,"tape",rows,closed=False)
        for h in (.193,13.804):
            tube(hems,"tape",[sail(z0+h,t) for t in circle(-1,1,74)],.042,6)
        for sign in (-1,1):
            pts=[sail(z,sign) for z in circle(z0,z1,31)]
            for k in range(30):
                beam(hems,"white",pts[k],pts[k+1],.288,.287,up=(1,0,0))
            for k in range(10):
                z=z0+.73+1.4*k
                p=sail(z,sign)
                box(hems,"silver",p,(.427,.411,.759),.371*sign,.027)
                for dz in (-.273,.273):
                    bolt_axis(hems,p+v(0,-.198,dz),v(0,-1),.047)
        finish(s,"ptfe-bay",parent)
    finish(hems,"fabric-hem",parent)
    s=skin()
    # Twelve bays suspended from thirteen truss lines. Suspenders pass
    # through the individual frames. Both skins have separate edge tracks.
    for i in range(13):
        z=GLASS+i*14.
        f=skin()
        def rib(t,j):
            p0=sail(z,t,1,False)
            w=1-t*t
            return p0+v(0,(.158,.684,1.637+2.38*w)[j],(.493,-.49,0)[j])
        for k in range(3):
            pts=[rib(t,k) for t in circle(-1,1,96)]
            tube(f,"tile",pts,.216 if k==2 else .143,12)
            if k<2:
                u=up((1-k*2)*.172)
                tube(f,"silver",[p+u for p in pts],.066,8)
        for k in range(18):
            a,b=k/9-1,(k+1)/9-1
            for j in (0,1):
                line(f,"pearl",rib(a,j),rib(a,2),.088)
                line(f,"pearl",rib(a,j),rib(b,2),.083)
                line(f,"rod",rib(a,j),rib(b,1-j),.052)
            line(f,"white",rib(a,0),rib(a,1),.096)
        for j in range(78):
            t=(j+.5)/39.-1
            p=sail(z,t)
            strip(f,"white",sail(z,j/39.-1),sail(z,(j+1)/39.-1),-.112,.224,.189)
            if j%2==0:
                box(f,"silver",p+v(y=-.144),(.246,.131,.289),asin(t*.64))
                bolt_axis(f,p+v(y=-.214),v(0,-1),.044)
        for sign in (-1,1):
            p=sail(z,sign)
            box(f,"satin",p+v(0,.932,0),(.613,2.664,1.723),sign*.401,.113)
            line(f,"silver",p+v(-.657,.753),p+v(.657,.753),.384,23)
            for q in (0,.371,.742):
                bolt_axis(f,p+v(sign*.222,-.227,q-.399),v(0,-1))
        finish(f,"arched-truss",parent)
        if i==12:break
        for j in range(8):
            a=j/4-1
            b=a+.25
            for a0,a1 in ((a,b),(b,a),(a,a)):
                line(s,"rod",rib(a0,2),sail(z+14.,a1,1,False)+v(0,1.637+2.38*(1-a1*a1)),.026)
    # Permanent cross bracing behind the tensioned screen.
    for z in (0.,59.,122.,185.):
        a=front(z,-1)+v(2.,2.)
        b=front(z,1)+v(-2.,2.)
        beam(s,"pearl",a,b,1.178,1.037)
    for h,k in zip((.1,59.,122.),STAYS):
        for side in (-1,1):
            p=front(h,side)+v(-2.*side,2.)
            q=front(k,-side)+v(2.*side,2.)
            beam(s,"white",p,q,.848,1.042)
            u=(q-p).normalized()
            for t in (.012,.498,.989):collar(s,mid(p,q,t),u,.754,.356)
    finish(s,"tension-frames",parent)

# Assembly: back
def back(root):
    parent=deck("core",root)
    s=skin()
    r=skin()
    # A glazed scenic lift shaft is framed by the two inclined legs on
    # the sea elevation. The vertical glazing ends beneath the restaurant.
    rect(s,"deep",-6.784,-14.11,.244,6.784,2.06,ROOF)
    for j in range(28):
        z=j*SECTION
        for side in (-1,1):
            n=v(side)
            u0=axis_leg(z,side)[0]
            u1=axis_leg(z+SECTION,side)[0]
            a0,b0=head(z,side),head(z+SECTION,side)
            cover(s,"deep",a0,b0,u1,u0,n)
            for k in range(7):
                p=mid(a0,u0,k/7)
                q=mid(b0,u1,k/7)
                beam(s,"cobalt",p,q,.219,.238,up=(side,0,0))
            beam(s,"ribbon",a0,u0,.432,.358)
            beam(s,"cobalt",a0+up(3.47),u0+up(3.47),.267,.164)
    for i in range(28):
        a=i*pi/28
        b=(i+1)*pi/28
        def pt(t):return v(6.415*cos(t),.14+9.893*sin(t))
        p,q=pt(a),pt(b)
        for j in range(27):
            z=j*7
            strip(s,"deep" if i%7 else "cobalt",p,q,z,7,.118)
            strip(s,"ribbon",p,q,z+.013,.109,.156)
            if j<5:strip(s,"cool",p,q,z+3.391,.231,.193)
        line(r,"jewel",p,p+up(189.),.054)
        if i%6==2:
            line(r,"screen",p,p+up(189.),.133)
            line(r,"silver",p+v(y=.097),p+v(y=.097,z=189.),.044)
    finish(s,"scenic-lifts",parent)
    finish(r,"vertical-fins",parent)
    s=skin()
    # A slanted end to the thin rectangular mast. The lowest part
    # enters the open trussed section between the concrete upstands.
    joints=skin()
    for j in range(10):
        a,b=j/10,(j+1)/10
        rows=[]
        for u in (a,b):
            length=mid(5.3,3.5,u)
            pts=profile(v(),v(1),v(0,1),2.5,length,.168)
            rows.append([p+up(TOP-MAST+u*(MAST-7.14*(p.y+length/2)/length)) for p in pts])
        loft(s,"tile" if j%4 else "white",rows,caps=True,smooth=False)
        if j: tube(joints,"silver",rows[0]+[rows[0][0]],.023,6)
    finish(s,"mast",parent)
    finish(joints,"mast-trim",parent)
    s=skin()
    for i in range(6):
        bottom=196.+i*11.
        top=bottom+11
        w=3.64-i*.347
        for side in (-1,1):
            p=v(side*w,0,bottom)
            q=v(side*(w-.347),0,top)
            line(s,"white",p,q,.316,16)
            line(s,"pearl",p,v(-q.x,0,q.z),.24,14)
            beam(s,"white",p-v(2.7*side),p+v(4.14*side),.941,.935)
            line(s,"silver",p-v(0,1.7),q-v(0,1.7),.132)
            for j in range(11):
                line(s,"white",mid(p,q,j/11)-v(0,.411),mid(p,q,j/11)-v(0,1.84),.089)
        drum(s,"pearl",4.38-.236*i,bottom-.32,bottom+.312,56,bevel=.108)
        if i>1:
            for k in range(24):
                p=axis(k*pi/12,3.967-.213*i,bottom)
                line(s,"silver",p,p+up(1.382),.041)
            for h in (.781,1.341):ring(s,"silver",3.967-.213*i,bottom+h,.043,52,6)
    for h in (223.092,234.193,245.191,256.036,265.762):
        beam(s,"white",v(-7.413,0,h),v(7.413,0,h),2.03,1.666)
        for k in range(13):
            x=-5.544+k*.924
            box(s,"silver",(x,-1.002,h),(.079,.049,1.628))
        for side in (-1,1):
            line(s,"pearl",v(6.433*side,-1.146,h),v(6.433*side,-1.146,h+1.963),.231)
    drum(s,"pearl",1.323,197,261,24)
    finish(s,"mast-lattice",parent)

# Assembly: restaurant
def restaurant(root):
    parent=deck("skyview",root)
    s=skin()
    # The gallery projects from the core in both directions. A
    # suspended dark strip runs between tapered white leading edges.
    length=OVERHANG+2.082
    height=SKY+1.623
    def lens(x,t,scale=1.):
        return v(x,scale*9.82*cos(t),height+scale*4.568*sin(t))
    def section_at(x,t):
        # Ease the flatter roof and belly into the elliptical end trim.
        u=unit((abs(x)-length+5.96)/4.995)
        edge=lens(x,t)
        r=v(x,9.742*(1 if cos(t)>0 else -1)*abs(cos(t))**.367,
            height+4.468*(1 if sin(t)>0 else -1)*abs(sin(t))**.491)
        return mid(r,edge,u*u*(3-2*u))
    frame=skin()
    for j in range(52):
        x=mid(-length+1.059,length-1.059,j/52)
        y=mid(-length+1.059,length-1.059,(j+1)/52)
        steps=circle(.304,pi-.304,36)
        for sign in (1,-1):
            rows=[[section_at(u,sign*t) for t in steps] for u in (x,y)]
            if sign<0:rows.reverse()
            loft(s,"white" if j%4 else "tile",rows,closed=False)
            if j%2==0:tube(frame,"pearl",rows[0],.022,6)
            for t in (.304,pi-.304):
                P,Q=section_at(x,sign*t),section_at(y,sign*t)
                line(frame,"silver",P,Q,.119,16)
                line(frame,"pearl",P+up(.087*sign),Q+up(.087*sign),.135,12)
        for t in (.304,pi-.304):
            p,q=section_at(x,-t),section_at(y,-t)
            r,b=section_at(y,t),section_at(x,t)
            n=v(0,1 if t<1 else -1)
            wall(s,"deep" if j%5 else "pane",p-n*.23,q-n*.23,r-n*.23,b-n*.23,n,.087)
            beam(frame,"cool",p-n*.087,b-n*.087,.055,.126,up=n)
            for sign in (-1,1):
                P,Q=(p,q) if sign<0 else (b,r)
                beam(frame,"satin",P-n*.24,Q-n*.24,.55,.149)
    for side in (-1,1):
        x=side*length
        rows=[[lens(x+dx*side,t,q) for t in circle(0,tau,144)[:-1]]
              for dx,q in ((-1.26,1.),(-.194,1.014),(.091,1.013),(.287,.986),(.32,.818),(-.431,.801))]
        if side<0:rows=[list(reversed(row)) for row in rows]
        loft(s,"white",rows,smooth=True)
        cap=[lens(x-.392*side,t,.819) for t in circle(0,tau,144)[:-1]]
        solid(s,"deep",cap if side==1 else cap[::-1])
        for j in range(-7,8):
            y=j*1.017
            d=3.675*sqrt(1-(y/7.997)**2)
            line(frame,"pane",v(x-.337*side,y,height-d),v(x-.337*side,y,height+d),.042)
        for dz in (-1,1):
            for j in range(31):
                a=j*pi/31*dz
                p=lens(x+.321*side,a,.979)
                q=lens(x+.321*side,a,.813)
                line(frame,"pearl",p,q,.014)
            line(frame,"cool",v(x-.315*side,-7.671,height+dz*.656),
                 v(x-.315*side,7.671,height+dz*.656),.028)
    finish(s,"sky-lounge",parent)
    finish(frame,"restaurant-trim",parent)

# Assembly: helipad
def helipad(root):
    parent=deck("upper-platform",root)
    s=skin()
    trim=skin()
    # Three horizontal bands of glazing step into the arched soffit over
    # the last tension bay. The two diverging arms carry the platform.
    for side in (-1,1):
        a=front(TENSILE,side)
        b=front(ROOF,side)
        p=mid(a,b,.57)
        q=v(0,PAD_Y,HELI-7.347)
        line(s,"white",a+v(.342*side,.586),q,.937,32)
        line(s,"white",p,q+v(1.916*side,.154,1.694),.44,24)
        line(s,"pearl",b,q+v(2.535*side,.073,.1),.673,24)
        for t in (.048,.946):collar(trim,mid(a,q,t),(q-a).normalized(),1.012,.145)
        for j in range(11):
            t0=j/11
            t1=(j+1)/11
            def glazing(z,t):
                p=front(z,side)
                return v(p.x*t,p.y+2.851*t*(1-t),z)
            for i in range(3):
                z=mid(TENSILE,ROOF,i/3)
                h=mid(TENSILE,ROOF,(i+1)/3)
                P,Q=glazing(z,t0),glazing(z,t1)
                R,U=glazing(h,t1),glazing(h,t0)
                wall(s,"deep" if j%3 else "pane",P,Q,R,U,v(0,-1),.171)
                beam(trim,"cool",P,U,.132,.217)
                beam(trim,"jewel",Q,P,.146,.127)
    for r in range(20):
        a=sail(TENSILE,-1+.1*r)
        b=sail(TENSILE,-1+.1*(r+1))
        p=front(TENSILE,-1)+v(0,2.01)
        q=front(TENSILE,1)+v(0,2.01)
        slab(s,"tile",[a,b,mid(p,q,(r+1)/20),mid(p,q,r/20)],-.132,.756)
    # Service deck between the arms and the restaurant spine.
    A,B=front(ROOF,-1,1),front(ROOF,1,1)
    P=[A,front(ROOF,-1),front(ROOF,1),B,head(ROOF,1),v(6,-8,196),v(-6,-8,196),head(ROOF,-1)]
    slab(s,"tile",P,-.501,1.147)
    for a,b in zip(P,P[1:]+P[:1]):
        strip(s,"white",a,b,.367,.891,.419)
        strip(trim,"silver",a,b,1.271,.134,.472)
        for t in circle(0,1,17):
            p=mid(a,b,t)+up(1.179)
            line(trim,"rod",p,p+up(.564),.035)
        strip(trim,"silver",a,b,1.669,.056,.077)
    for side in (-1,1):
        for i in range(8):
            a=v(side*3.192,-21.58-4.611*i,ROOF+.723)
            box(s,"pearl",a,(5.826,4.57,.199))
            for j in range(4):
                box(trim,"tile",a+v(side*1.46,-1.69+1.133*j,.106),(1.856,1.114,.039))
            for j in range(3):
                p=a+v(side*(4.566+1.185*j))
                box(trim,"zinc",p,(1.151,4.24,1.146))
                for k in range(12):
                    box(trim,"silver",p+v(0,-1.942+.336*k,.666),(1.074,.162,.092))
    # The access ramp rises from the mechanical roof.
    beam(s,"tile",v(0,-30,197.6),v(0,-63,205.3),5.494,2.214)
    for j in range(3):
        a=v((j-1)*1.368,-31.6,199.217)
        b=v((j-1)*1.368,-62.17,206.317)
        beam(s,"reddish" if j==1 else "pearl",a,b,1.373,.23)
    for side in (-1,1):
        a=v(side*2.187,-31.6,199.214)
        b=v(side*2.187,-60.05,205.957)
        for u in circle(0,1,27):
            p=mid(a,b,u)
            line(trim,"silver",p-up(.297),p+up(1.098),.056)
        for h in (.158,.676,1.061):line(trim,"silver",a+up(h),b+up(h),.056)
    finish(s,"flight-access",parent)
    finish(trim,"roof-equipment",parent)
    s=skin()
    base=v(0,PAD_Y,HELI)
    rows=[(.26,-11.787),(1.316,-10.181),(3.646,-5.198),
          (4.668,-3.735),(6.011,-2.725),(10.61,-1.205),(13.3,-.831)]
    turn(s,"white",rows,128,base)
    for j in range(3):
        r,z=rows[j+1]
        ring(s,"silver",r+.017,z,.034,96,6,base)
    for i in range(44):
        a=tau*i/44
        for (r0,z0),(r1,z1) in zip(rows,rows[1:]):
            line(s,"silver",base+axis(a,r0,z0),base+axis(a,r1,z1),.018,5)
    drum(s,"silver",PAD_R-.056,-.988,-.235,152,base,.076)
    drum(s,"white",PAD_R,-.535,-.084,160,base,.053)
    finish(s,"landing-cone",parent)
    s=skin()
    drum(s,"pad",PAD_R,-.163,0,192,base)
    finish(s,"landing-surface",parent)
    s=skin()
    for r,b,key in ((12.29,.218,"paint"),(7.474,.947,"amber")):
        for j in range(208):
            a,b0=j*tau/208,(j+1)*tau/208
            solid(s,key,[base+axis(t,z,.016) for z,t in ((r-b,a),(r,a),(r,b0),(r-b,b0))])
    for side in (-1,1):
        box(s,"paint",base+v(1.436*side,0,.018),(.873,4.412,.024))
    box(s,"paint",base+up(.018),(2.031,.726,.024))
    # Load limit marking on the approach side. These remain solid
    # rectangles in the mesh. No font files are needed at run time.
    def stroke(x,y,w,h):
        box(s,"paint",base+v(x,y-10.718,.013),(w,h,.019))
    for r in ((-1.814,.789,1.01,.181),(-1.391,.063,.204,1.52),(-.924,-.63,.233,.241),
              (-.121,.789,.989,.181),(-.517,.427,.201,.71),(-.12,.08,.98,.181),
              (.274,-.27,.208,.711),(-.108,-.651,.962,.18),(1.113,.05,.196,1.521),
              (1.281,-.665,.543,.171),(1.287,.323,.71,.149)):
        stroke(*r)
    for j in range(12):
        p=base+axis(j*pi/6+.142,9.824)
        drum(s,"silver",.108,.008,.036,16,p)
        drum(s,"rubber",.063,.032,.044,12,p)
    finish(s,"landing-paint",parent)
    s=skin()
    # Dropped safety net extends outside the usable landing circle.
    for r,z in ((13.52,-.448),(14.91,-.561),(14.94,.033)):
        ring(s,"white",r,z,.086,176,8,base)
    for k in range(15):
        ring(s,"rod",13.57+.092*k,-.406-.006*k,.009,172,4,base)
    for j in range(630):
        a=tau*j/630
        p=base+axis(a,13.516,-.413)
        q=base+axis(a,14.95,-.514)
        line(s,"rod",p,q,.008,4)
        if j%15==0:
            beam(s,"white",p-up(.297),q,.092,.121)
            line(s,"pearl",q,q+up(.589),.048)
        if j%21==0:
            q=base+axis(a,13.197,.069)
            box(s,"amber",q,(.284,.181,.157),a,.027)
            drum(s,"led",.081,.067,.134,12,q,.021)
    finish(s,"safety-net",parent)

# Assembly: coast
def coast(root):
    s=skin()
    P=outline()
    Q=shift_border(P,12.19)
    loft(s,"granite",[Q,[p+up(DECK-.056) for p in P]],caps=True)
    slab(s,"stone",P,DECK-.083,.083)
    edging(s,"buff",P,.423,DECK-.051,.162)
    edging(s,"chalk",shift_border(P,-1.664),.194,DECK-.014,.071)
    finish(s,"island",root)
    # Sloping shore protection. Interlocking open hexagons, each with
    # a through-hole and backing lip. Stagger the rings by half a pitch.
    for j in range(10):
        s=skin()
        z=(j+.5)/10.
        A=shift_border(P,(1-z)*12.19)
        L=sum((p-q).length for p,q in zip(A,A[1:]+A[:1]))
        n=int(L/1.542)
        points=station(A,n,.5*(j%2))
        for i,p in enumerate(points):
            if p.y<-130 and abs(p.x)<6.111:continue
            t=(points[(i+1)%n]-points[i-1]).normalized()
            u=facing(v(),t)
            w=(u*12.19+up(DECK)).normalized()
            normal=t.cross(w)
            center=p+up(z*DECK)+normal*.103
            def polygon(r,h,hexagonal=False):
                ring_pts=[]
                for k in range(18):
                    a=pi/6+tau*k/18
                    if hexagonal:
                        start=pi/6+(k//3)*pi/3
                        A=mid(axis(start),axis(start+pi/3),(k%3)/3.)
                    else:A=axis(a)
                    q=center+(t*A.x+w*A.y)*r+normal*h
                    ring_pts.append(v(q.x,q.y,max(0.,q.z)))
                return ring_pts
            shape=[polygon(.871,-.193,True),polygon(.887,.159,True),polygon(.851,.253,True),
                   polygon(.603,.254),polygon(.493,.115),polygon(.486,-.203)]
            key=("reef","buff","stone","buff","stone")[(i*3+13*j)%5]
            for k in range(5):
                loft(s,key if k<4 else "granule",shape[k:k+2],smooth=k>=3)
        finish(s,"hollow-armour",root)
    s=skin()
    curb=shift_border(P,-.518)
    for i,p in enumerate(curb):
        if (p.y>26. and abs(p.x)<32.) or (p.y<-119. and abs(p.x)<7.71):continue
        q=curb[(i+1)%len(curb)]
        p=p+up(DECK)
        q=q+up(DECK)
        if (q-p).length>.663 or i%2==0:
            line(s,"white",p,p+up(1.062),.048)
        for h in (.342,.691,1.054):
            line(s,"white",p+up(h),q+up(h),.047)
    finish(s,"sea-rail",root)
    # Only the island end of the curved causeway is included.
    s=skin()
    light=skin()
    def point(t,x=0,z=0):
        return v(x+4.639*t*t,-129.994-49.996*t,DECK-.891*t*t+z)
    for j in range(40):
        a=j/40
        b=(j+1)/40
        def road(key,x,w,z,h):
            A,B=point(a,x,z),point(b,x,z)
            beam(s,key,A-v(0,-.009),B+v(0,-.009),w,h)
        road("buff",0,11.735,-.998,1.597)
        road("lane",0,10.144,-.138,.337)
        road("stone",0,.145,.041,.032)
        if j in (6,20,33):
            p=point(a)
            for d in (-1,1):
                u=p+v(d*2.671)
                drum(s,"granite",1.047,0,u.z-1.697,28,(u.x,u.y,0),.051)
                drum(s,"buff",1.264,u.z-2.341,u.z-1.395,28,(u.x,u.y,0),.06)
        for side in (-1,1):
            road("chalk",side*4.439,.145,.052,.023)
            road("white",side*5.622,1.183,.073,.355)
            road("white",side*5.917,.265,-.229,.989)
            road("stone",side*5.959,.202,.711,.81)
            for h in (.39,.677,1.112):
                line(s,"white",point(a,side*6.056,h),point(b,side*6.056,h),.066)
            p=point(a,side*5.187)
            if j%2==0:
                beam(light,"brass",p,p+up(.589),.193,.193)
                box(light,"led",p+up(.654),(.158,.156,.173))
            if j%10==0 and j>0:
                p=point(a,side*5.576)
                taper(light,"white",[p,p+up(4.145),p+v(-side*.399,0,5.533)],.171,.088,12)
                line(light,"white",p+up(3.684),p+v(side*1.46,0,4.324),.105)
                oval(light,"white",p+v(-side*.648,0,5.426),(.49,.277,.216),14,7)
                oval(light,"led",p+v(-side*.642,0,5.291),(.351,.17,.079),14,6)
    finish(s,"arrival-bridge",root)
    finish(light,"causeway-lights",root)

# Assembly: porte
def porte(root):
    base=deck("atrium-entrance",root)
    paint("glazed","537488",.451,.127,.42)
    paint("spray","c5dada",.138,.161,.588)
    s=skin()
    # The glazed entry wall ends at the first arch. At grade it draws
    # back below the curved nose of the canopy, leaving room for cars.
    def point(z,t):
        q=sail(z,t,1,False)
        return q+v(0,4.31*(1-t*t)*(1-z/GLASS),0)
    P=[point(0,t) for t in circle(-1,1,54)]+[front(0,1,1),v(10.,.411),
        v(6.2,10.252),v(-6.2,10.252),v(-10.,.411),front(0,-1,1)]
    slab(s,"chalk",P,-.164,.292)
    for i in range(36):
        a=i/18.-1
        b=(i+1)/18.-1
        n=-facing(point(0,a),point(0,b))
        for k in range(4):
            z=k*3.5
            z1=z+3.5
            p,q,r,t=point(z,a),point(z,b),point(z1,b),point(z1,a)
            wall(s,"teal" if (i%12 in (3,5,6,8) and k==0) else "pane",p,q,r,t,n,.077)
            strip(s,"brass" if k==1 else "rivet",p,q,-.067,.151,.25)
            beam(s,"gold" if k==0 else "silver",p,t,.121,.196,up=n)
            if k==0 and (i in (6,7,16,17,18,19,28,29)):
                p0=mid(p,q,.28 if i%2 else .72)+n*.151
                line(s,"brass",p0+up(.81),p0+up(2.156),.049,10)
                for z0 in (.889,2.044):
                    line(s,"gold",p0+up(z0),p0+up(z0)-n*.111,.047,10)
        if i%6==2:
            p=point(0,a)+n*.822
            drum(s,"brass",.274,.114,8.962,22,p,.031)
            for h in (.306,.688,7.83,8.24):
                ring(s,"gold",.301,h,.061,22,7,p)
    # A shallow swept canopy. The rolled leading edge runs across both
    # wing ends. Downlights, panel seams and a glazed high band below.
    def hood(t,u):
        p=point(8.441,t)
        q=v(24.601*sin(t*pi*.5),-85.18-16.49*cos(t*pi*.5),9.864+1.466*cos(t*pi*.5))
        return mid(p,q,u)+v(0,3.11*(1-u),.322*sin(u*pi))
    for i in range(80):
        t=i/40.-1
        e=(i+1)/40.-1
        for j in range(7):
            a,b=j/7,(j+1)/7
            p,q,r,u=hood(t,a),hood(e,a),hood(e,b),hood(t,b)
            loft(s,"enamel" if i%15 else "tile",[[u,r,q,p],[c+up(.397) for c in (u,r,q,p)]],
                 caps=True,smooth=False)
            if i%4==0 and j==5:
                oval(s,"led",mid(p,r,.5)-up(.074),(.141,.141,.078),10,4)
            if i%3==0:
                line(s,"pearl",p,u,.028)
        p,q=hood(t,1),hood(e,1)
        for z,r,k in ((.113,.248,"white"),(.254,.205,"enamel"),(-.093,.066,"brass")):
            line(s,k,p+up(z),q+up(z),r,12)
    for side in (-1,1):
        p=v(side*20.149,-92.329)
        drum(s,"brass",.409,.124,8.412,34,p,.063)
        for z in (.22,.351,.632,6.82,7.222):
            drum(s,"gold",.47,z,z+.095,26,p,.026)
        taper(s,"gold",[p+up(7.296),hood(.587*side,.748)],.443,.264,18)
        for t in (.488,.776):
            line(s,"pearl",p+up(6.937),hood(side*t,.893),.196,16)
    finish(s,"porte-cochere",base)
    # Shaded veranda wraps the glazed lifts towards the sea.
    s=skin()
    for i in range(40):
        a=i*pi/40
        b=(i+1)*pi/40
        def end(t,f=1):return v(21.042*f*cos(t),-8.2+25.314*f*sin(t))
        p,q=end(a),end(b)
        slab(s,"pearl",[v(0,-8.2),p,q],6.886,.687)
        strip(s,"white",p,q,6.88,.801,.386)
        strip(s,"brass",p,q,6.844,.126,.393)
        for h in (7.61,8.71):
            strip(s,"rivet",p,q,h,.059,.07)
        strip(s,"glazed",p,q,7.61,1.096,.036)
        line(s,"silver",p+up(7.602),p+up(8.74),.064,8)
        if i%3==0:
            line(s,"pearl",end(a,.896),p+up(6.984),.228,15)
            line(s,"white",end(a,.896),end(a,.754)+up(7.11),.189,12)
        a0,b0=end(a,.828),end(b,.828)
        strip(s,"deep",a0,b0,.111,6.79,.184)
        strip(s,"teal",a0,b0,3.776,2.603,.205)
        line(s,"silver",a0,a0+up(7.023),.129,9)
    finish(s,"promenade",base)

# Assembly: circle_drive
def circle_drive(root):
    base=deck("drive",root)
    s=skin()
    at=v(0,-111.)
    drum(s,"reddish",17.261,.001,.037,180,at)
    for j in range(25):
        a=6.633+j*.422
        b=a+.412
        turn(s,"lane" if j%3 else "reddish",[(b,.04),(a,.04)],224,at)
        for k in range(96):
            u=(k+.5*(j%2))*pi/48
            line(s,"walk",at+axis(u,a,.04),at+axis(u,b,.04),.005,4)
    for r in (7.113,7.153,16.814,16.949,17.112):
        ring(s,"walk",r,.043,.028,180,5,at)
    box(s,"lane",(0.,-128.829,.023),(10.262,5.016,.024))
    for side in (-1,1):
        def loop(t):
            return v(side*(9.61+45.329*sin(pi*t)), -112.377-9.558*cos(t*pi)-6.21*sin(pi*2*t))
        points=[loop(t) for t in circle(0,1,90)]
        for i,(a,b) in enumerate(zip(points,points[1:])):
            strip(s,"lane",a,b,.006,.023,5.59)
            if i<4 or i>85:continue
            for d in (-1,1):
                u=edge(a,b,d)
                strip(s,"curb",a+u*2.87,b+u*2.87,.012,.146,.22)
    finish(s,"paved-drive",base)
    s=skin()
    surf=skin()
    for r,h,tint in ((7.003,.147,"buff"),(6.68,.221,"stone"),(6.371,.435,"slate"),(6.026,.478,"deep")):
        drum(s,tint,r,.051,h,148,at,.041)
    ring(s,"chalk",6.357,.47,.097,180,7,at)
    turn(s,"slate",[(4.3,.433),(4.1,.631),(3.07,2.753),(2.311,3.452),
         (1.618,3.746),(.87,3.937),(0.,4.018)],132,at)
    for j in range(22):
        t=j/22.
        ring(s,"jewel" if j%4 else "silver",4.165-1.28*t,.583+2.29*t,.05,96,6,at)
    for j in range(62):
        a=j*tau/62
        u=at+axis(a,5.844,.512)
        drum(s,"silver",.093,-.071,.059,9,u)
        u=at+axis(a,5.844,.555)
        h=.331+.282*(j%3==0)
        pts=[u+axis(a,-2.496*t,1.411*t+4*h*t*(1-t)) for t in circle(0,1,25)]
        taper(surf,"spray",pts,.033,.019,6)
        for k in range(6):
            p=pts[13+2*k]+axis(a+pi*.44,.083*sin(j+k*4),-.146*sin(k*1.2))
            oval(surf,"waterline",p,(.018,.016,.028),6,4)
    for i in range(16):
        r=6.025-2.035*i/16
        r1=r-2.036/16
        def wave(a,x):return at+axis(a,x,.501+.019*sin(62.*a+4.31*x)+.011*cos(19.391*x-8*a))
        loft(surf,"water",[ [wave(a,r0) for a in circle(0,tau,298)[:-1]] for r0 in (r,r1)])
    for j in range(36):
        a=j*tau/36
        pts=[at+axis(a,.551+.706*t,3.974-.071*t+4.*(1.015+.385*cos(3*a))*t*(1-t)) for t in circle(0,1,19)]
        taper(surf,"spray",pts,.043,.026,6)
    finish(s,"fountain-cone",base)
    finish(surf,"forecourt-jets",base)

# Assembly: marine
def marine(root):
    s=skin()
    P=[v(-27.5,47),v(27.5,47)]+[fan(a) for a in circle(END_ANGLE,-END_ANGLE,120)]
    slab(s,"granite",P,-3.637,3.723)
    edging(s,"pearl",P,.235,-3.58,3.676)
    edging(s,"chalk",P,.366,-.515,.708)
    for z in (-3.32,-1.473,.086):
        edging(s,"silver",P,.291,z,.117)
    for side in (-1,1):
        pts=[v(side*width(y),y) for y in circle(47.,END_Y,71)]
        for p in pts:
            line(s,"pearl",p-up(3.513),p+up(.053),.128,9)
        blue_glass(s,pts,1.212,PATIO,True)
    for y,count in ((50.,6),(62.,6),(74.,8),(86.,8),(98.,10),(110.,10),(122.,12),(132.,10),(141.,4)):
        radius=width(y)-2.47
        if y>130:radius=sqrt(RADIUS**2-(y-27.)**2)-5.663
        for i in range(count):
            p=v(mid(-radius,radius,i/(count-1)),y)
            drum(s,"granite",.837,-DECK,-3.061,18,p,.018)
            drum(s,"slate",.899,-4.477,-3.593,18,p)
            drum(s,"silver",.952,-4.185,-3.437,18,p)
    # The hull meets the island via a separate low-level neck.
    slab(s,"pearl",[v(-24.13,25.19),v(24.13,25.19),v(27.5,47.089),v(-27.5,47.089)],-3.593,.014+3.692)
    parent=deck("terrace",root)
    finish(s,"steel-terrace",parent)
    s=skin()
    slab(s,"deck",P,.085,PATIO-.085)
    slab(s,"deck",[v(-23.911,22.09),v(23.911,22.09),v(27.5,47.51),v(-27.5,47.51)],.109,.193)
    for side in (-1,1):
        blue_glass(s,[v(side*(24.11+3.46*t),25.+22*t) for t in circle(0,1,12)],1.15,.224)
    for j in range(473):
        y=23.41+.223*j
        w=width(y)-.23 if y>47. else 23.88+3.34*(y-23.39)/23.61
        if y>END_Y:w=sqrt(RADIUS**2-(y-27.)**2)-.361
        strip(s,"ipe",v(-w,y),v(w,y),.291 if y<47. else .298,.015,.013)
    # Tiers between the cabanas. Side stairs leave the central axis open.
    slab(s,"sand",[v(-31.961,107.),v(31.961,107.)]+[fan(a,INNER+.14) for a in circle(.362,-.362,116)],
         PATIO,BEACH-PATIO)
    tier=[v(-30.762,75.771),v(30.762,75.771),v(32.675,109.161),v(-32.675,109.161)]
    slab(s,"stone",tier,PATIO,SUNDECK-PATIO)
    edging(s,"buff",tier,.201,BEACH,SUNDECK-BEACH+.019)
    for side in (-1,1):
        for y,x in ((81.,31.15),(93.,31.855),(104.,32.49)):
            stair_flight(s,PATIO,SUNDECK,11,v(side*(x+2.779),y),v(side*(x-.11),y),v(0,1),4.9)
        stair_flight(s,PATIO,SUNDECK,9,v(side*24.,74.15),v(side*24.,75.791),v(1,0),8.63)
        stair_flight(s,PATIO,BEACH,5,v(side*35.746,118.),v(side*33.998,118.),v(0,1),6.8)
        stair_flight(s,BEACH,SUNDECK,6,v(side*28.239,111.284),v(side*28.239,109.166),v(1,0),8.08)
        for k in range(48):
            y=76.23+.692*k
            for x in (26.349,29.586):
                strip(s,"buff",v(x*side,y),v((x+2.975)*side,y),SUNDECK-.009,.016,.021)
    for x in (-1,1):
        strip(s,"buff",v(x*3.888,10.1),v(x*3.888,76.261),.121,.294,.723)
        strip(s,"brass",v(x*3.399,10.),v(x*3.399,76.19),.316,.133,.105)
    for y,length,z in ((10.,13.,.011),(22.,50.196,.316)):
        box(s,"stone",(0.,y+length/2,z+.024),(6.897,length,.212))
        for j in range(int(length*2.)):
            strip(s,"buff",v(-3.34,y+j*.5),v(3.34,y+j*.5),z+.124,.014,.029)
    stair_flight(s,.445,SUNDECK,11,v(0.,72.175),v(0.,75.824),v(1),32.05)
    stair_flight(s,BEACH,SUNDECK,6,v(0.,111.373),v(0.,109.152),v(1),5.223)
    stair_flight(s,.149,.452,2,v(0.,21.376),v(0.,22.037),v(1),7.134)
    finish(s,"stepped-beach",parent)
    # Two separate long edges, with the cladding returned under the lip.
    s=skin()
    for r,z in ((RADIUS+.113,-.381),(RADIUS+.128,-.224),(RADIUS+.121,.073)):
        pts=[fan(a,r) for a in circle(-END_ANGLE,END_ANGLE,201)]
        cornice(s,pts,.191,z,.142,"white")
    for side in (-1,1):
        blue_glass(s,[fan(a*side,119.798) for a in circle(SPAN/2,END_ANGLE,20)],1.103,PATIO)
    for i in range(140):
        a=SPAN*(i/140-.5)
        b=SPAN*((i+1)/140-.5)
        strip(s,"aquamarine",fan(a),fan(b),PATIO,BEACH-PATIO+.024,.219)
        strip(s,"waterline",fan(a,120.12),fan(b,120.12),BEACH-.114,.168,.055)
        strip(s,"teal",fan(a,INNER),fan(b,INNER),.844,.461,.158)
        for k in range(5):
            r=INNER-.223*k-.13
            strip(s,"blue",fan(a,r),fan(b,r),BEACH+.008,.041-k*.005,.228)
        for k in range(4):
            strip(s,"white",fan(a,INNER-1.11-.351*k),fan(b,INNER-1.11-.351*k),
                  BEACH+.011,.037+k*.013,.324)
        if i%8==3:
            oval(s,"led",fan(a,INNER,1.316),(.104,.111,.047),9,5)
    for side in (-1,1):
        a=side*SPAN/2
        beam(s,"teal",fan(a,INNER,.672),fan(a,RADIUS,.672),.263,1.127)
        stair_flight(s,PATIO,BEACH,5,fan(a+side*.018,113.),fan(a,113.),v(sin(a),cos(a)),7.517)
        for phi in (a+side*.0106,a+side*.05,a+side*.096):
            path=[fan(phi,r) for r in circle(109.52,119.86,9)]
            if abs(phi)>abs(a)+.05:blue_glass(s,path,1.089,PATIO)
    finish(s,"infinity-edge",parent)
    s=skin()
    rows=[]
    for r in circle(INNER,120.,52):
        row=[]
        for a in circle(SPAN/2,-SPAN/2,320):
            p=fan(a,r)
            row.append(p+up(BEACH+.089+ripple(p.x,p.y)))
        rows.append(row)
    loft(s,"lagoon",rows[::-1],closed=False)
    finish(s,"saltwater",parent)
    whirl=None
    for x in range(2):
        for y in range(2):
            p=fan(-SPAN/2+.0197+.0361*x,111.567+y*4.54,1.191)
            if whirl is None:
                whirl=skin()
                box(whirl,"chalk",(0,0,-.112),(4.081,4.311,.756),bevel=.158)
                box(whirl,"teal",(0,0,.214),(3.837,4.015,.151),bevel=.056)
                box(whirl,"aquamarine",(0,0,.275),(3.591,3.821,.124),bevel=.075)
                for i in range(43):
                    a=i*2.401
                    c=axis(a,.613+(i%7)*.151,.344)
                    oval(whirl,"waterline",c,(.045,.055,.018),8,4)
                for i in (-1,1):
                    pts=[v(i*.582,-1.391,.319),v(i*.582,-1.391,1.021),v(i*.582,-1.621,1.217),
                         v(i*.582,-1.961,1.219),v(i*.582,-2.105,1.053),v(i*.582,-2.105,.188)]
                    tube(whirl,"satin",pts,.034,9)
                whirl=finish(whirl,"whirlpool",parent,p,.306)
            else:repeat(whirl,parent,p,.306)

# Assembly: pools
def pools(root):
    parent=deck("freshwater-deck",root)
    s=skin()
    y0=88.218
    y1=y0+WATER_WIDTH
    yc=(y0+y1)*.5
    P=[v(x,y) for x,y in ((-26,y0),(26,y0),(26,y1),(-26,y1))]
    rows=[]
    for y in circle(y0,y1,64):
        rows.append([v(x,y,SUNDECK+.136+ripple(x,y)) for x in circle(-26.,26.,276)])
    loft(s,"aquamarine",rows,closed=False)
    finish(s,"freshwater",parent)
    s=skin()
    edging(s,"waterline",P,.324,SUNDECK,.153)
    edging(s,"chalk",shift_border(P,.229),.273,SUNDECK,.235)
    for y,d in ((y0,-1),(y1,1)):
        for j in range(104):
            p=v(-25.75+.5*j,y+d*.399,SUNDECK)
            box(s,"buff",p+up(.112),(.493,.244,.221))
            if j%10==2:
                for k in (-1,1):
                    a=p+v(k*.304)
                    tube(s,"chrome",[a+v(0,d*.402,.118),a+v(0,d*.383,.822),
                        a+v(0,d*.237,1.044),a+v(0,d*-.192,1.063),
                        a+v(0,d*-.727,.763),a+v(0,-.79*d,.073)],.035,9)
    finish(s,"wet-edge",parent)
    # Sculpted swim-up bar. An arched footbridge rides on its centre pier.
    s=skin()
    c=v(0,yc,SUNDECK)
    turn(s,"white",[(2.111,.053),(2.148,.332),(2.731,.519),(2.83,.745),
                    (2.812,.923),(2.616,1.003),(1.387,1.047),(.725,1.31),(.777,1.378),(1.312,1.591)],92,c)
    ring(s,"brass",2.814,.808,.042,84,7,c)
    for k in range(20):
        a=k*tau/20
        if abs(cos(a))<.42:continue
        p=c+axis(a,3.48)
        drum(s,"pearl",.121,.058,.456,10,p)
        drum(s,"chalk",.296,.375,.553,22,p,.054)
    def level(y):
        return SUNDECK+.146+1.912*(.5+.5*cos(pi*unit((abs(y-yc)-3.048)/6.557)))
    for i in range(88):
        a=yc-9.605+i*19.21/88
        b=a+19.21/88
        p=v(0,a,level(a))
        q=v(0,b,level(b))
        beam(s,"white",p-up(.306),q-up(.306),3.029,.621)
        strip(s,"stone" if i%4 else "buff",p,q,0,.078,2.841)
        for d in (-1,1):
            u=v(d*1.482)
            strip(s,"glazed",p+u,q+u,.033,1.092,.028)
            line(s,"waterline",p+u+up(1.082),q+u+up(1.082),.019)
            if i%15==0:
                line(s,"silver",p+u,p+u+up(1.091),.015)
            strip(s,"waterline",p+u,q+u,-.137,.066,.119)
    finish(s,"bridge-bar",parent)

# Assembly: cabanas
def cabanas(root):
    parent=deck("cabana-row",root)
    cab=None
    # Step the cabins down both flaring sides. Each frame contains
    # a skylight, open louvres, raised plinth, curtains and cushions.
    for side in (-1,1):
        for k in range(16):
            y=78.168+3.427*k
            a=-side*(pi/2+atan2(31.5,END_Y-47.))
            p=v(side*(width(y)-3.065),y,PATIO)
            if cab is None:
                s=skin()
                box(s,"ipe",(0,0,.117),(3.566,4.604,.239),bevel=.024)
                box(s,"teal",(0,2.112,1.676),(3.41,.159,2.913))
                for d in (-1,1):
                    x=d*1.715
                    box(s,"linen2",(x,.172,1.634),(.149,4.221,2.974),bevel=.043)
                    for j in range(7):
                        u=x-d*(.027+j*.073)
                        box(s,"canopy",(u,-1.964+.037*(j%2),1.63),(.084,.126,2.973),bevel=.029)
                    for j in range(10):
                        box(s,"deck",(x,-.662+.265*j,1.632),(.179,.087,2.915),bevel=.017)
                    box(s,"white",(d*1.247,0,3.153),(1.084,4.695,.245),bevel=.041)
                    box(s,"white",(0,d*1.521,3.153),(1.441,1.67,.245),bevel=.028)
                    box(s,"cushion",(d*1.291,-.471,.538),(.591,2.244,.508),bevel=.147)
                    for j in range(2):
                        box(s,"linen2",(d*1.278,-1.032+1.107*j,.845),(.622,1.059,.168),bevel=.067)
                        box(s,"cobalt",(d*1.399,-1.034+1.107*j,1.055),(.263,.481,.462),bevel=.088,tilt=.317)
                box(s,"jewel",(0,0,3.087),(1.471,1.391,.166),bevel=.044)
                box(s,"gold",(0,0,2.933),(.643,.634,.168),bevel=.068)
                for j in range(5):
                    box(s,"white",(-.738+.369*j,0,3.209),(.047,1.427,.069))
                for i in range(3):
                    box(s,"brass",(-.942+i*.942,-2.24,3.035),(.126,.251,.069))
                box(s,"ipe",(0,1.376,.563),(2.865,.894,.71),bevel=.104)
                box(s,"cushion",(0,1.213,.954),(2.811,.744,.15),bevel=.045)
                drum(s,"gold",.25,.238,.664,13)
                drum(s,"buff",.458,.633,.765,23,bevel=.036)
                cab=finish(s,"cabana",parent,p,a)
            else:repeat(cab,parent,p,a)
    # Linked sun beds. The cushion and the timber and fabric frame rotate
    # about the backrest hinge. Several angle variants share their geometry.
    beds={}
    sofa=None
    s=skin()
    for side in (-1,1):
        for step_i in range(8):
            for j in range(25):
                if step_i<4:
                    p=v(side*(3.126+j*1.009),(79.126,83.462,102.478,106.54)[step_i],SUNDECK+.012)
                    a=pi if step_i<2 else 0.
                else:
                    r=(90.363,94.447,98.593,102.942)[step_i-4]
                    t=side*(.041+.01127*j)
                    p=fan(t,r,BEACH+.013)
                    a=pi-t
                key=(j//3+step_i)%3
                if key in beds:repeat(beds[key],parent,p,a)
                else:
                    u=skin()
                    phi=.295+.225*key
                    for k in (-1,1):
                        for d in (-1,1):
                            box(u,"ipe",(k*.329,d*.691,.209),(.047,.069,.391))
                        box(u,"ipe",(k*.329,0,.36),(.069,1.956,.083),bevel=.018)
                    for k in range(6):box(u,"deck",(0,-.856+k*.241,.398),(.682,.149,.084))
                    q=v(0,.214,.411)
                    box(u,"cushion",(0,-.373,.486),(.711,1.183,.147),bevel=.061)
                    for z,w,h,color,off in ((.013,.752,.066,"ipe",.368),(.104,.731,.129,"linen2",.362),
                                          (.195,.226,.133,"canopy",.582)):
                        box(u,color,q+v(0,off*cos(phi)-z*sin(phi),z*cos(phi)+off*sin(phi)),
                            (.711,w,h),bevel=.041,tilt=phi)
                    beds[key]=finish(u,"lounger",parent,p,a)
                if j%4==1:
                    if step_i==0 or step_i==5:
                        pp=p+v(0,1.617)
                        line(s,"brass",pp,pp+up(2.471),.047,8)
                        turn(s,"canopy",[(1.514,2.088),(1.514,2.191),(.098,2.659),(0,2.704)],12,pp)
                        for k in range(12):
                            line(s,"deck",pp+up(2.647),pp+axis(k*pi/6,1.524,2.192),.021,5)
                    if step_i==7:
                        pp=fan(t,105.433,BEACH+.013)
                        if sofa is None:
                            f=skin()
                            drum(f,"ipe",1.036,.016,.264,29,bevel=.068)
                            drum(f,"cushion",1.043,.241,.471,32,bevel=.087)
                            turn(f,"deck",[(1.051,.256),(1.094,.84),(.929,.856),(.924,.405)],24,arc=(-1.831,1.831))
                            for k in (-1,1):
                                box(f,"canopy",(k*.331,-.583,.663),(.573,.316,.317),bevel=.069,tilt=.344)
                            sofa=finish(f,"daybed",parent,pp,-t)
                        else:repeat(sofa,parent,pp,-t)
    finish(s,"parasols",parent)

# Assembly: veranda
def veranda(root):
    parent=deck("restaurant-terrace",root)
    # Open dining pavilions with perforated roof and tree-like columns.
    for side in (-1,1):
        s=skin()
        t=v(side*.925,.38)
        w=v(-.38*side,.925)
        center=v(18.942*side,54.464,.307)
        def loc(x,y=0,z=0):return center+t*x+w*y+up(z)
        def roof(x,y):
            return loc(x,y,6.592-.014*(y+.483)**2-.0081*x*x+.073*x)
        for j in range(-4,5):
            y=j*2.539
            length=13.58-5.237*(j/4)**2
            for k in range(11):
                a=(k/5.5-1)*length
                b=a+length/5.5
                for r,h in ((y-1.219,.641),(y+.578,.64)):
                    P=[roof(a,r),roof(b,r),roof(b,r+h),roof(a,r+h)]
                    slab(s,"canopy",P,-.099,.198)
                if (j+k)%4:
                    x=(a+b)*.5-.989
                    slab(s,"enamel",[roof(x,y-.583),roof(x+1.99,y-.583),roof(x+1.99,y+.586),roof(x,y+.586)],-.093,.182)
                else:
                    slab(s,"glazed",[roof(a,y-.583),roof(b,y-.583),roof(b,y+.586),roof(a,y+.586)],-.163,.091)
                for u in (y-1.127,y+1.147):
                    line(s,"tile",roof(a,u)-up(.145),roof(b,u)-up(.145),.071)
                beam(s,"white",roof(a,y-1.298),roof(a,y+1.298),.224,.311)
            for d in (-1,1):
                line(s,"white",roof(d*length,y-1.254),roof(d*length,y+1.277),.133)
        for x in (-8,-.01,8):
            for j in (-2,0,2):
                y=2.562*j
                p=loc(x,y)
                line(s,"white",p,p+up(3.88),.106,10)
                for d in (-1,1):
                    for e in (-1,1):
                        line(s,"enamel",p+up(3.431),roof(x+d*2.347,y+e*2.69),.089)
        box(s,"cobalt",loc(-1.04,.11,1.91),(9.64,5.484,3.821),az=.391*side)
        for i in range(11):
            x=-5.589+i*.925
            box(s,"gold",loc(x,2.916,2.),(.049,.124,3.879),az=.391*side)
        box(s,"chalk",loc(-1.04,.11,3.976),(10.24,5.814,.317),az=.391*side,bevel=.066)
        for j in range(-3,4):
            for k in range(-2,3):
                if abs(j)<=1 and abs(k)<=1:continue
                if abs(j)==3 and abs(k)==2:continue
                x=j*3.337
                y=k*3.66
                p=loc(x,y)
                drum(s,"ipe",.106,.011,.696,9,p)
                drum(s,"chalk",.696,.646,.748,18,p,.019)
                for d in range(4):
                    a=.88+d*pi/2
                    q=p+axis(a,1.003)
                    drum(s,"deck",.157,.017,.387,8,q)
                    drum(s,"cushion",.322,.365,.474,10,q)
                    box(s,"ipe",q+axis(a,.267,.651),(.068,.491,.496),az=a,bevel=.027)
                oval(s,"led",p+up(.896),(.108,.108,.176),10,5)
        finish(s,"pergola",parent)
    s=skin()
    for side in (-1,1):
        for y in (27.6,32.14,36.68,41.22,70.432):
            for x in (7.11,12.09,17.07,22.05):
                p=v(side*x,y,.31)
                if y>69 and x>18:continue
                box(s,"ipe",p+up(.572),(1.389,1.111,1.121),bevel=.049)
                box(s,"buff",p+up(1.087),(1.455,1.183,.146),bevel=.033)
                for j in range(9):
                    q=p+axis(2.376*j,.447,1.177)
                    oval(s,"foliage"+str(j%5),q,(.348,.271,.368+.134*cos(y+j)),7,4,.07)
                for k in (-1,1):
                    box(s,"deck",p+v(k*1.142,.181,.25),(.631,1.571,.42),bevel=.061)
                    box(s,"linen2",p+v(k*1.142,.18,.489),(.617,1.571,.162),bevel=.071)
        for i in range(23):
            x=side*(2.71+i*1.168)
            y=108.609
            p=v(x,y,SUNDECK)
            box(s,"chalk",p+up(.34),(1.19,.864,.73),bevel=.022)
            for j in range(4):
                q=p+v((j-1.5)*.304,.056*cos(x*j),.772)
                oval(s,"foliage"+str((i+2*j)%5),q,(.269,.379,.351+.107*sin(i)),9,5,.131)
    # Two low reflecting pools by the glazed sea-side door.
    for side in (-1,1):
        P=[v(side*(13.229+8.741*cos(a)),17.491+4.099*sin(a)) for a in circle(0,tau,64)[:-1]]
        edging(s,"white",P,.227,.039,.311)
        slab(s,"deep",P,.023,.191)
        for j in range(5):
            p=v(side*(7.291+j*3.031),17.491,.213)
            drum(s,"chrome",.146,.012,.131,12,p)
            for k in range(5):
                pts=[p+axis(k*1.257,.489*t,.014+(5.131+.938*sin(j))*t*(1-t)) for t in circle(0,1,16)]
                taper(s,"spray",pts,.038,.017,6)
    finish(s,"garden-furniture",parent)

# Assembly: grove_path
def grove_path(root):
    parent=deck("gardens",root)
    s=skin()
    beds=[]
    for side in (-1,1):
        def bed(x,y,w,d,a,h=.12):
            c=v(side*x,y)
            u=axis(side*a)
            P=[c+u*w*cos(t)+facing(v(),u)*d*sin(t) for t in circle(0,tau,58)[:-1]]
            slab(s,"turf",P,.021,h)
            edging(s,"curb",P,.176,.003,h+.041)
            beds.append((c,u,w,d,h))
        bed(32.263,-112.32,15.256,6.591,.01)
        bed(33.333,-91.757,16.955,4.378,.075)
        bed(44.45,-42.76,31.13,11.495,-1.071)
        bed(28.755,-5.988,16.08,6.083,-1.011)
        bed(64.1,-86.239,14.733,9.641,-1.274)
        bed(67.031,-68.916,12.773,4.713,-1.035)
        bed(16.464,-127.871,6.479,1.587,.087)
        bed(34.603,-125.507,8.141,1.644,.227)
        bed(60.27,-106.619,8.345,2.647,.744)
        bed(24.472,9.67,4.854,1.931,.914)
    for c,u,w,d,h in beds:
        for i in range(int(1.4*w*d)):
            a=2.403*i
            f=sqrt((i+.5)/int(1.4*w*d))*.929
            p=c+(w-.238)*f*cos(a)*u+(d-.26)*f*sin(a)*facing(v(),u)
            p=p+up(h+.165)
            shape=.197+.538*(.5+.5*sin(i*16.27))
            oval(s,"foliage"+str((i*17+int(abs(p.x)))%5),p,(.818,.685,shape),7,4,.134)
    for side in (-1,1):
        for x,y in ((12.3,-130),(24.5,-128.58),(41.4,-124.51),(55.,-117.13),
                    (67.749,-100.),(75.113,-87.),(70.747,-66.),(60.,-48.),
                    (51.2,-34.),(31.3,4.112),(9.11,-95.76),(16.2,-97.61)):
            p=v(side*x,y)
            drum(s,"brass",.126,.041,2.94,12,p,.018)
            drum(s,"gold",.23,.071,.524,14,p,.067)
            oval(s,"led",p+up(3.19),(.361,.361,.424),14,7)
            ring(s,"brass",.363,3.193,.023,21,5,p)
    finish(s,"planted-island",parent)
    palms={}
    for side in (-1,1):
        plots=[(x,y,.141,h) for x,y,h in ((20.8,-112.,.967),(26.,-108.9,.826),(30.,-112.1,1.067),
            (35.2,-114.76,.959),(42.6,-112.,.886),(29.,-116.,.718),(21.8,-91.4,.959),(31.,-93.41,.954),
            (39.3,-92.,.713),(48.,-91.,.883),(65.,-82.9,.934),(65.4,-94.42,.846),(57.63,-64.36,.769),
            (53.,-55.,1.033),(46.,-44.182,.823),(40.71,-33.9,.741),(35.123,-24.79,1.02),
            (31.,-10.4,.876),(25.,-1.48,.818),(24.4,9.76,.719))]
        plots.extend((x,86.118,SUNDECK,.776+.108*sin(x)) for x in (4.131,9.173,14.156,19.47,24.319))
        plots.extend((x,108.59,SUNDECK+.612,.723+.068*cos(x)) for x in (4.21,10.47,16.376,22.321,28.411))
        plots.extend((x,67.64,PATIO,.837+.091*cos(x)) for x in (5.81,10.63,15.188,19.47))
        plots.extend((x,24.197,PATIO,.997+.136*cos(x)) for x in (6.896,13.441,19.182))
        plots.extend((2.086,y,BEACH,.639+.055*sin(y)) for y in (115.172,120.018,124.523,129.416))
        for i,(x,y,z,k0) in enumerate(plots):
            key=i%3
            p=v(x*side,y,z)
            r=.626 if z>1. else 1.242
            h=.474 if z>.2 else .033
            b=skin()
            drum(b,"chalk" if z>.2 else "buff",r,-.062,h,22,bevel=.032)
            drum(b,"understory",r*.97,h-.019,h+.054,22)
            for j in range(16):
                u=axis(j*2.419,r*.622,h+.126)
                oval(b,"foliage"+str((j+i)%5),u,(r*.388,r*.323,.24),7,4,.106)
            finish(b,"palm-well",parent,p)
            scale=k0
            p=p+up(h)
            if key in palms:repeat(palms[key],parent,p,2.397*i+side,scale)
            else:
                pl=skin()
                top=v(-.438+.227*key,.338,11.11)
                taper(pl,"bark",[v(),v(.016,.021,2.3),v(-.15,.151,7.),top],.217,.127,12)
                for j in range(27):
                    drum(pl,"cedar",.224-j*.0031,-.023,.024,11,top*(j/27))
                for j in range(16):
                    a=2.39*j+.338*key
                    h=.75+1.819*j/16
                    w=3.184+.498*sin(j*.693)
                    def rib(u):return top+axis(a,w*u,h*(1.6*u-u*u)-(2.22-1.818*j/16)*u*u)
                    taper(pl,"foliage2",[rib(u) for u in circle(0,1,11)],.077,.012,6)
                    for k in range(19):
                        u=.08+.0448*k
                        p0=rib(u)
                        for d in (-1,1):
                            a0=a+d*1.4
                            end=rib(u+.153)+axis(a0,.476*sin(u*pi),-.841*sin(u*pi))
                            m=mid(p0,end,.44)+v(z=.353)
                            section=axis(a,.121,.03)
                            col="foliage"+str((j//3+k//11+key)%5)
                            solid(pl,col,[p0,m+section,end,m])
                            solid(pl,col,[p0,m,end,m-section])
                obj=finish(pl,"palms",parent,p,2.397*i+side)
                obj.scale=(scale,scale,scale)
                palms[key]=obj
    grove(parent,[(side*x,y,.171,h,y*2.62,False) for side in (-1,1)
          for x,y,h in ((19.,-127.7,4.4),(32.,-125.4,3.956),(58.,-108.773,4.182),
             (24.11,-113.,5.42),(32.12,-112.33,6.881),(43.,-110.75,5.733),
             (49.313,-52.73,6.46),(42.2,-35.9,6.015),(29.,-9.412,5.81),(65.1,-89.173,5.41))])

# Assembly: beach_path
def beach_path(root):
    parent=deck("seaside-garden",root)
    s=skin()
    for side in (-1,1):
        # Service path and low planters in front of the two wings.
        for i in range(11):
            y=93.136+3.354*i
            a=-side*(pi/2+atan2(31.5,END_Y-47.))
            n=axis(a-pi*.5)
            t=axis(a)
            p=v(side*(width(y)-7.179),y,PATIO)
            for k in (-1,1):
                q=p+t*(k*.953)
                box(s,"ipe",q+up(.231),(.716,1.842,.442),a,.036)
                box(s,"cushion",q+up(.482),(.73,1.775,.175),a,.064)
                box(s,"linen2",q-n*.583+up(.724),(.731,.537,.292),a,.071,-.45)
                box(s,"canopy",q+n*.412+up(.594),(.733,.363,.048),a,.01)
            drum(s,"buff",.341,.016,.577,16,p,.061)
            drum(s,"stone",.388,.546,.61,18,p,.021)
            if y<104.3:continue
            q=p+n*2.096
            box(s,"chalk",q+up(.385),(1.154,1.136,.785),a,.043)
            for j in range(11):
                u=q+axis(2.398*j,.394,.863)
                oval(s,"foliage"+str((j+3*i)%5),u,(.241,.218,.346),8,4,.126)
            top=q+up(2.323)
            taper(s,"bark",[q+up(.76),top],.126,.092,10)
            for k in range(13):
                az=k*2.405
                h=.677+cos(k*2.04)*.328
                r=.817+.476*sin(k*1.719)
                rows=[]
                for u in circle(0,1,10):
                    c=top+axis(az,r*u,h*(1-(1-u)**2)-.943*u*u)
                    b=axis(az+pi/2,.161*sin(u*pi)+.005)
                    rows.append([c-b,c+up(.042),c+b])
                loft(s,"foliage"+str(k%5),rows,closed=False)
    finish(s,"cabana-path",parent)
