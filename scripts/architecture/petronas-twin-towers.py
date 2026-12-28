"""Kuala Lumpur. The origin is between the cores, -Y faces the entry pool.

Modelling dimensions in metres. The two interlocking squares and eight
lobes are solved in plane. Every change of section gets its own curtain
wall cassettes. The repeating bays share mesh data in the editable scene.
"""

from math import tan

finishes.update({
    "linen":("e0e1dc",.619,.284),"frost":("eeefeb",.621,.245),
    "satin":("c5ced0",.618,.311),"rivet":("758289",.629,.251),
    "graphite":("383f47",.55,.302),"black":("18212b",.39,.412),
    "azure":("4f707e",.621,.149),"reflector":("6a878e",.721,.162),
    "slate":("344e59",.713,.172),"malachite":("324847",.47,.207),
    "lobby":("243736",.626,.17),"arch":("e5e2d9",.553,.283),
    "band":("849296",.632,.38),
    "ink":("283139",.418,.372),"cable":("4e575b",.638,.332),
    "glasswall":("8aa3a4",.547,.169),"tint":("658a8b",.318,.181),
    "deep":("185451",.392,.139),"aqua":("44808b",.376,.125),
    "bead":("aac9cb",.326,.141),"sandstone":("d4cacc",.233,.453),
    "plaza":("c1bfbb",.099,.564),"quartz":("e3dcd1",.15,.527),
    "stripe":("787672",.194,.498),"basalt":("383936",.211,.46),
    "cream":("ede6d5",.083,.571),"granule":("a9a8a1",.084,.527),
    "honey":("b59762",.457,.326),
    "brake":("ac2d20",.223,.195),
    "sign":("d7cba7",.591,.279),"biscuit":("dbcbb3",.15,.476),"screen":("29333b",.556,.322),
    "skylight":("648d91",.67,.189),"serve":("9ea5a8",.324,.411)
})
for i,c in enumerate(("46636b","506970","47656a","517579","55747a","496b6e","567676")):
    finishes["green"+str(i)]=(c,.623,.159+i*.004)

TOP=451.9
C=52.62
MAST_FOOT=TOP-73.5
SPHERE=414.44
BUSTLE=40.77
BR=11.68
GROUND=.216
R0=29.48
BRIDGE=58.44
BW=5.29
BH=9.45
LEVEL41=170.
LEVEL29=122.
# Height bands at setbacks, digitised from the elevation and multiple views.
RISE=[GROUND,6.22,12.6,18.7,24.6,29.32]+circle(34.,LEVEL41,34)+[LEVEL41+4.2]
RISE+=circle(178.4,249.6,18)+circle(249.6,304.4,13)[1:]
RISE+=circle(304.4,341.4,9)[1:]+[349.,355.94,362.25,367.6,373.18,MAST_FOOT]
SIZES=(R0,26.38,22.62,17.886,13.78)
HEIGHTS=(249.6,304.4,341.4,362.25,MAST_FOOT)
Q=pi/4
def v(x=0,y=0,z=0):return Vector((x,y,z))
def mid(a,b,t):return a+(b-a)*t
def axis(a,r=1,z=0):return v(r*cos(a),r*sin(a),z)
def rot(a,p):return axis(a,p.x,p.z)+axis(a+pi*.5,p.y)
def strip(s,key,pts,w,h=None):
    for p,q in zip(pts,pts[1:]):beam(s,key,p,q,w,h)
def line(s,key,a,b,r=.029,n=8):rod(s,key,a,b,r,n)
def path(s,key,pts,r,n=8):
    if len(pts)>1:tube(s,key,pts,r,n)
def frame(a,b):
    x=(b-a).normalized()
    y=v(-x.y,x.x)
    return x,y
def plate(s,key,poly,z,h):
    loft(s,key,[[p+v(z=d) for p in poly] for d in (z,z+h)],smooth=False,caps=True)
def block(s,key,a,b,z,h,w):
    beam(s,key,a+v(z=z+h/2),b+v(z=z+h/2),w,h)
def rise(j):
    if j<60:return 0
    if j<73:return 1
    if j<82:return 2
    if j<85:return 3
    return 4

def flower(R,center=0,nf=5,nc=9):
    # Square diagonals meet on the axis. The reveal begins where the
    # square face meets a circular segment concentric with the re-entrant
    # angle. In one sector the arc runs from -45 to +90 degrees.
    c=axis(pi/8,R/cos(pi/8)/sqrt(2))
    radius=.15872*R
    p=axis(0,R)
    q=axis(Q,R)
    arc=[c+axis(a,radius) for a in circle(-Q,2*Q,nc)]
    cut=[mid(p,arc[0],i/nf) for i in range(nf)]
    cut+=arc+[mid(arc[-1],q,i/nf) for i in range(1,nf+1)]
    return [rot(center,u) for u in cut]

def perimeter(R,nf=5,nc=9):
    return [p for j in range(8) for p in flower(R,j*Q,nf,nc)[:-1]]

def cassette(s,p,q,h,index,style,cuts=(0.,0.)):
    # One sealed glazing unit with a stainless back pan and three
    # separate levels of projecting metalwork on bolted outriggers.
    x,n=frame(p,q)
    out=-n
    seam=.014
    p0=p+x*seam
    q0=q-x*seam
    v0=h*.238
    z1=h*.90
    k=(7*index+style*31+index//5)%13
    key="green"+str((index*19+style*4)%7 if k<4 else (style+index//5)%3)
    block(s,key,p,q,v0-.032,z1-v0+.067,.127)
    block(s,"linen" if k%4 else "satin",p0,q0,.041,v0-.055,.179)
    block(s,"satin",p0,q0,z1,h-z1-.037,.179)
    block(s,"black",p,q,-.022,.089,.15)
    block(s,"graphite",p,q,v0-.037,.09,.207)
    block(s,"band",p,q,z1-.04,.068,.19)
    beam(s,"rivet",p+out*.066,p+out*.066+v(z=h),.051,.081,up=x)
    beam(s,"black",p+out*.028,p+out*.028+v(z=h),.063,.035,up=x)
    # Horizontal baffles round the corners on a mitre. The narrow gap
    # between skin and outer fascia is open and catches light from below.
    for fraction,d,w,th,key in ((.205,.271,.119,.142,"satin"),
                                (.84,.36,.198,.203,"linen"),
                                (.935,.539,.177,.112,"frost")):
        z=h*fraction
        a=p0+out*d-x*(cuts[0]*d+.009)
        b=q0+out*d+x*(cuts[1]*d+.009)
        block(s,key,a,b,z-th*.5,th,w)
        block(s,"graphite",a,b,z-th*.5-.042,.053,w+.01)
        if fraction>.90:
            block(s,"satin",p+out*.34,q+out*.34,z-.092,.054,.471)
            block(s,"rivet",p+out*.196,q+out*.196,z-.233,.081,.25)
        elif fraction<.3:
            block(s,"graphite",p+out*.13,q+out*.13,z-.033,.063,.23)
    if index%2==0:
        a=p+out*.037+v(z=h*.862)
        b=p+out*.587+v(z=h*.919)
        beam(s,"cable",a,b,.067,.095)
        line(s,"linen",a-v(z=.267),b,.031,6)
        line(s,"chrome",b-x*.084,b+x*.084,.064,7)

def smoothcorner(s,p,a,h,r=.227):
    # Hollow shadow gap has a steel return, captured in the outside joint.
    drum(s,"rivet",r,-.012,h,12,p)
    for z,d in ((.1,.124),(.814,.081),(.935,.136)):
        drum(s,"linen",r+.047,h*z-d/2,h*z+d/2,12,p)
    beam(s,"frost",p+axis(a,r),p+axis(a,r,h),.062,.086,up=axis(a))

def make_bay(s,R,style,omit,mode):
    h=4.
    n=5 if R>20 else 4
    m=9 if R>19 else 7
    points=flower(R,0,n,m)
    j0=omit if mode==1 else 0
    end=len(points)-1-(omit if mode==2 else 0)
    for j in range(j0,end):
        p,q=points[j],points[j+1]
        b=tan(1.5*Q/m)
        c=b if n<j<n+m else 1. if not j else 0.
        d=b if n<j+1<n+m else 1. if j==len(points)-2 else 0.
        cassette(s,p,q,h,j,style,(c,d))
    for j,angle in ((n,-Q),(n+m,2*Q)):
        if j0<=j<=end:
            smoothcorner(s,points[j],angle,h,.14)
    if j0==0:
        # Angle cappings take the shade around the pointed corners.
        p=points[0]
        beam(s,"linen",p,p+v(z=h),.105,.096,up=(1,0,0))
        for z,d,dh in ((.204,.264,.108),(.837,.358,.152),(.936,.534,.088)):
            a=p+v(d*sqrt(2),0,z*h)
            box(s,"frost",a,(.146,.121,dh),pi/4)
            beam(s,"rivet",p+v(z=z*h),a,.114,.063)

def insert(folder,key,label,parent,loc,angle,scale,data):
    if key in folder:
        return repeat(folder[key],parent,loc,angle,scale)
    obj=finish(data,label,parent,loc,angle)
    obj.scale=scale
    folder[key]=obj
    return obj

# Assembly: towers
def towers(root):
    paint("tint","75989a",.27,.145,.56)
    module={}
    for side in (-1,1):
        parent=node("tower-left" if side==-1 else "tower-right",root,(side*C,0,0))
        s=skin()
        beams=skin()
        inside=0 if side==-1 else 4
        for i,(a,b) in enumerate(zip(RISE,RISE[1:])):
            step=rise(i)
            R=SIZES[step]
            factor=(1.,1.,(b-a)/4)
            for j in range(8):
                # Cut the wall at each enclosed link. The bridge's inner
                # corners disappear into a recessed moving jamb.
                mode=0
                count=0
                if i<45 and j in (5,6):
                    mode=1 if j==6 else 2
                    count=8
                elif 39<=i<=42 and j in (inside,(inside-1)%8):
                    mode=1 if j==inside else 2
                    count=3
                elif 27<=i<=28 and j in (inside,(inside-1)%8):
                    mode=1 if j==inside else 2
                    count=2
                style=(i//4+j%3)%3 if not mode and step==0 else 0
                name="star-bay" if not mode else "annex-jamb" if count==8 else "crossing-jamb"
                key=(step,mode,count,style)
                if i>=3:
                    bay=None
                    if key not in module:
                        bay=skin()
                        make_bay(bay,R,style,count,mode)
                    insert(module,key,name,parent,v(z=a),j*Q,factor,bay)
                elif i==0:
                    # Triple-height lobby glass. The core follows the
                    # eight points up to the first row of projecting shades.
                    points=flower(R,j*Q)
                    if mode==1:points=points[count:]
                    if mode==2:points=points[:-count]
                    for k,(p,q) in enumerate(zip(points,points[1:])):
                        x,n=frame(p,q)
                        for level in range(3):
                            lo,hi=RISE[level],RISE[level+1]
                            block(s,"lobby" if k%3 else "slate",p,q,lo,hi-lo,.15)
                            block(s,"satin",p,q,hi-.318,.364,.319)
                            block(s,"rivet",p,q,hi-1.036,.139,.245)
                        beam(s,"linen",p,p+v(z=RISE[3]),.18,.153,up=x)
                        if k%4==1:
                            drum(s,"satin",.35,GROUND,RISE[3],12,p+n*.372)
            # Setback sills and railings follow the exact perimeter at the
            # bottom of each narrower band of floors.
            if b not in HEIGHTS and i!=2:continue
            P=perimeter(R)
            plate(s,"graphite",P,b-.43,.391)
            plate(s,"satin",P,b-.036,.115)
            if i==2:continue
            for k,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
                block(beams,"satin",p,q,b-.637,.722,.553)
                block(beams,"chrome",p,q,b-.151,.267,.796)
                if k%2==0:
                    a0=p*.991+v(z=b)
                    beam(beams,"graphite",a0,a0+v(z=1.193),.094,.082,up=p)
                    box(beams,"satin",a0+v(z=.153),(.247,.24,.292),atan2(p.y,p.x))
                for dz in (.58,1.111):
                    block(beams,"chrome",p*.991,q*.991,b+dz,.058,.069)
        # Recessed inner skin closes the narrow gaps behind the removable
        # cassettes and the bridge flex joint. Do not insert a solid core.
        for i,R in enumerate(SIZES):
            lo=GROUND if not i else HEIGHTS[i-1]
            hi=HEIGHTS[i]
            P=perimeter(R*.949)
            if not i:
                # Pull back the cut-outs at the two connector faces.
                P=[v(max(-25.712,p.x) if side>0 else min(25.712,p.x),max(-22.825,p.y)) for p in P]
            loft(s,"ink",[[p+v(z=h) for p in P] for h in (lo,hi)],smooth=False,caps=True)
        finish(s,"stepped-floorplate",parent)
        finish(beams,"setback-rail",parent)

# Assembly: wings
def wings(root):
    module={}
    for side in (-1,1):
        parent=node("bustle",root,(C*side,-BUSTLE,0))
        s=skin()
        g=skin()
        radius=BR
        corners=50
        # Narrow glazed links to the two circular office wings. The
        # horizontal bands continue across the joining facade.
        for i in range(45):
            a=RISE[i]
            b=RISE[i+1]
            style=i%3
            if i>=3:
                floor=None
                if style not in module:
                    floor=skin()
                    for j in range(corners):
                        t=-pi/2+tau*j/corners
                        u=t+tau/corners
                        midaz=(t+u)*.5
                        if sin(midaz)>.749:continue
                        cassette(floor,axis(t,radius),axis(u,radius),4,j,style,
                                 (tan(pi/corners),tan(pi/corners)))
                    for k in (-1,1):
                        d=k*8.6345
                        for j in range(8):
                            p=v(d,7.218+1.014*j)
                            q=v(d,7.218+1.014*(j+1))
                            if k<0:p,q=q,p
                            cassette(floor,p,q,4,j,style)
                        smoothcorner(floor,v(d,7.609),0 if k>0 else pi,4)
                insert(module,style,"round-bay",parent,v(z=a),0,(1,1,(b-a)/4),floor)
            if i<3:
                for j in range(46):
                    t=pi/2+tau*j/46
                    u=t+tau/46
                    p=axis(t,radius-.819)
                    q=axis(u,radius-.819)
                    block(s,"lobby",p,q,a,b-a,.182)
                    block(s,"rivet",p,q,b-.473,.482,.35)
                    beam(s,"satin",p+v(z=a),p+v(z=b),.159,.179,up=p)
        drum(s,"black",radius-.96,GROUND,RISE[45],64)
        rect(s,"graphite",-8.564,6.6,GROUND,8.564,18.24,RISE[45]-.041)
        for j in range(12):
            hot=-pi/2+pi/12+j*tau/12
            p=axis(hot,radius+.312)
            for n in range(11):
                a,b=mid(GROUND,RISE[3],n/11),mid(GROUND,RISE[3],(n+1)/11)
                drum(s,"satin",.678,a,b-.012,20,p,.018)
            drum(s,"rivet",.728,GROUND,GROUND+.321,20,p,.046)
            drum(s,"linen",.775,RISE[3]-.461,RISE[3],20,p,.054)
            for u in (-.068,.068):
                q=axis(hot+u,radius+4.417,7.034)
                line(s,"chrome",p+v(z=13.36),q,.069)
        for h,w,key in ((6.766,radius+4.95,"satin"),(7.039,radius+4.878,"frost"),
                        (7.168,radius+4.786,"graphite"),(7.245,radius+4.979,"frost")):
            drum(s,key,w,h-.198,h,72,bevel=.031)
        for j in range(48):
            a=j*tau/48
            beam(s,"rivet",axis(a,radius-.66,6.598),
                 axis(a,radius+4.76,6.598),.089,.244)
        ring(s,"frost",radius+5.01,7.115,.098,90,8)
        for k in (-1,1):
            box(s,"granite",(k*2.57,-radius+.774,2.599),(1.172,1.376,4.861),0,.128)
        for j in range(56):
            a=-pi/2+j*tau/56
            t=a+tau/56
            for z,h,key in ((8.271,.125,"satin"),(9.067,.477,"linen"),
                             (10.336,.143,"rivet"),(13.51,.274,"satin"),
                             (14.675,.361,"satin"),(15.343,.148,"chrome"),
                             (17.668,.162,"satin")):
                block(s,key,axis(a,radius-.541),axis(t,radius-.541),z,h,.321)
            if j%2==0:
                p=axis(a,radius-.543)
                line(s,"satin",p+v(z=6.764),p+v(z=18.336),.058)
        for j in range(8):
            t=-pi/2+(j-3.5)*pi/4
            a=axis(t,radius-.832)
            for h in (1.59,3.17,4.83,8.341,13.594,15.219,16.86):
                line(s,"satin",a+axis(t+pi/2,-1.68,h),a+axis(t+pi/2,1.68,h),.053)
            for u in (-1.47,1.47):
                b=a+axis(t+pi/2,u)
                beam(s,"linen",b,b+v(z=6.417),.162,.191,up=a)
                p=b+axis(t,.183,1.036)
                line(s,"chrome",p,p+v(z=1.06),.053)
        for i in range(4):
            hot=i*pi/2
            p=axis(hot,radius-1.381)
            drum(s,"screen",1.823,GROUND,4.682,36,p)
            for j in range(14):
                a=j*tau/14
                u=p+axis(a,1.838)
                q=p+axis(a+tau/14,1.838)
                block(s,"malachite",u,q,GROUND,3.91,.106)
                beam(s,"satin",u,u+v(z=4.327),.087,.105,up=u-p)
            for z in (.308,4.089,4.542):ring(s,"chrome",1.891,z,.084,36,6,p)
        finish(s,"bustle-portico",parent)
        z0=RISE[45]
        cap=z0+12.17
        drum(g,"ink",radius-.293,z0,cap,80)
        for j in range(13):
            z=z0+.367+.938*j
            drum(g,"satin",radius+.014,z-.197,z+.193,76,bevel=.033)
            ring(g,"chrome",radius+.093,z+.21,.042,73,5)
        for j in range(42):
            a=j*tau/42
            beam(g,"band",axis(a,radius-.152,z0),axis(a,radius-.152,cap),.146,.111,up=axis(a))
        for z,r,key in ((z0-.209,radius+.8,"linen"),(cap,radius+2.064,"satin"),
                        (cap+.337,radius+2.14,"chrome"),(cap+.59,radius+2.21,"frost")):
            drum(g,key,r,z-.21,z+.133,84,bevel=.046)
        for j in range(54):
            a=tau*j/54
            beam(g,"rivet",axis(a,radius-.334,cap-.45),axis(a,radius+2.13,cap-.179),.18,.18)
        drum(g,"graphite",radius+1.923,cap+.612,cap+.769,88)
        drum(g,"satin",radius* .641,cap+.721,cap+1.176,64)
        for j in range(5):
            a=tau*j/5
            p=axis(a,4.061,cap+1.17)
            drum(g,"reveal",1.511,-.061,.15,28,p)
            for n in range(5):
                ring(g,"rivet",.21+.243*n,.163,.033,25,6,p)
        finish(g,"bustle-crown",parent)

# Assembly: skybridge
def skybridge(root):
    # The two-storey passage runs from the bearing lines, through a
    # movement collar, to the tower at each end. Model the steel crosshead
    # below the envelope; its height is excluded from the 9.45 m box.
    z=LEVEL41-1.114
    z1=z+BH
    t=BRIDGE/2
    d=BW/2
    envelope=skin()
    frame=skin()
    for sign in (-1,1):
        box(envelope,"satin",(t/2*sign,0,z+.554),(t,BW,1.108))
        box(envelope,"linen",(t/2*sign,0,z1-.12),(t,BW,.24))
        for i in range(28):
            x=(i+.5)*t/28*sign
            for y in (-1.679,0,1.679):
                box(frame,"satin" if i%3 else "linen",(x,y,z-.029),(t/28-.013,1.663,.081))
                box(frame,"band",(x,y,z1+.026),(t/28-.024,1.645,.057))
        for k in (-1,1):
            y=k*d
            x=sign*t/2
            for h,w,b,c in ((z+.144,.239,.219,"chrome"),(z+1.02,.281,.176,"rivet"),
                            (z+4.76,.374,.252,"frost"),(z+5.01,.259,.145,"satin"),
                            (z1-.886,.482,.163,"linen"),(z1-.193,.448,.271,"frost")):
                box(frame,c,(x,y,h),(t,w,b))
            for j in range(18):
                u=mid(1.56,t,j/18)*sign
                e=mid(1.56,t,(j+1)/18)*sign
                for l,h in ((z+1.092,z+4.702),(z+4.802,z1-.204)):
                    key="azure" if (j+l)%4<2 else "slate"
                    box(envelope,key,((u+e)/2,y-.071*k,(h+l)/2),(abs(u-e)-.044,.142,h-l))
                    box(frame,"rivet",(u,y,(h+l)/2),(.081,.174,h-l+.012))
                    for dz in (.938,2.995):
                        box(frame,"band",((u+e)/2,y,l+dz),(abs(u-e),.16,.052))
                    if j%3==0:
                        box(frame,"satin",(u+.061*sign,y+.079*k,(h+l)/2),(.077,.243,h-l))
                        box(frame,"graphite",(u,y+.224*k,z+.601),(.128,.219,.946))
                beam(frame,"linen",v(u,y,z1),v(u,y+k*.551,z1-.193),.092,.097)
            for j in (-1,1):
                box(frame,"frost",(1.581*j,y+k*.176,z+BH*.5),(.191,.698,BH+.441))
                box(frame,"black",(1.831*j,y+k*.06,z+BH*.5),(.123,.51,BH-.092))
        # Stainless sliding interfaces on each end and maintenance hoist.
        x=sign*25.88
        box(frame,"graphite",(x,0,z+BH*.507),(.532,6.2,BH+.733),bevel=.044)
        for j in range(5):
            box(frame,"band",(x+sign*(j*.093-.2),0,z+BH*.517),(.044,6.372,BH+.628))
        for k in (-1,1):
            y=k*1.976
            box(frame,"satin",(sign*22.54,y,z-.471),(4.586,.201,.256))
            for j in range(7):
                q=v(sign*(20.45+j*.594),y,z-.402)
                line(frame,"cable",q,q+v(z=.381),.043)
                line(frame,"chrome",q-v(y=.253),q+v(y=.253),.134,9)
        box(frame,"band",(21.65*sign,0,z-.841),(1.286,4.189,.113))
        for k in (-1,1):
            railx=21.65*sign+.608*k
            for y in circle(-2.065,2.065,7):
                line(frame,"chrome",v(railx,y,z-.843),v(railx,y,z-.19),.035)
            line(frame,"chrome",v(railx,-2.1,z-.203),v(railx,2.1,z-.203),.042)
        box(frame,"satin",(0,sign*3.176,z+4.71),(3.069,.42,9.841),bevel=.087)
        for h in (z+1.08,z+4.934):
            box(frame,"azure",(0,sign*3.411,h+1.883),(2.862,.132,3.566),bevel=.062)
            for j in (-1,1):
                box(frame,"rivet",(0,sign*3.497,h+1.805+j*1.338),(2.742,.122,.096))
        for y in (-1,1):
            box(frame,"ink",(sign*26.711,y*3.162,z+4.67),(2.72,.111,10.101))
            for u in (-2.456,-1.591,-.726):
                box(frame,"rivet",(sign*26.897,y*2.972,z+u),(2.559,.334,.271))
        # Flat stainless infill seen behind the moving joint. At floors
        # 40 and 43 the curtain wall steps back above and below the bridge.
        for base,top,half,clad in ((RISE[39],RISE[43],3.209,"satin"),
                                   (RISE[27],RISE[29],2.14,"graphite")):
            x=(C-R0+half)*sign
            for j in range(6):
                y=half*(j-2.5)/3
                box(frame,clad,(x,y,(base+top)/2),(.14,half/3-.015,top-base))
                box(frame,"band",(x-.107*sign,y-half/6,(base+top)/2),(.097,.032,top-base))
            for h in (base+.082,base+.418,top-.521,top-.081):
                box(frame,"linen",(x-.093*sign,0,h),(.318,2*half+.195,.124))
            for h in (base,top):
                for side in (-1,1):
                    plate(frame,"satin",[v((C-R0)*sign),v(x),v(x,side*half)],h-.046,.108)
            if base>150:
                for side in (-1,1):
                    box(frame,"chrome",(x-.43*sign,side*3.128,z+4.682),(.876,.161,9.982))
        for k in (-1,1):
            for i in range(46):
                y=k*(d+.135)
                u=sign*(1.889+.51*i)
                box(frame,"cable",(u,y,z+2.148),(.031,.134,2.318))
            for h in (z+2.614,z+2.992,z+3.364,z+3.766,z1-1.168):
                box(frame,"satin",(sign*13.733,k*(d+.167),h),(23.84,.127,.054))
    finish(envelope,"double-deck",root)
    finish(frame,"expansion-seals",root)
    # Central transverse box girder.
    s=skin()
    outline=[(-1.638,z+.31),(-1.638,z-1.812),(0,z-2.917),(1.638,z-1.812),(1.638,z+.31)]
    loft(s,"linen",[[v(u,d,h) for u,h in outline] for d in (3.622,-3.622)],smooth=False,caps=True)
    for sign in (-1,1):
        y=sign*3.638
        line(s,"rivet",v(-1.55,y,z+.132),v(1.55,y,z+.132),.098)
        for k in range(5):
            x=k*.586-1.171
            line(s,"chrome",v(x,y,z-.274),v(x,y+sign*.086,z-.274),.049,6)
    finish(s,"crosshead",root)

# Assembly: bearings
def bearings(root):
    # A pair of 1.10 m tubes diverges from an articulated seat at
    # floor 29 of each tower. Both outboard legs land on the transverse
    # girder, not on the glazed bridge facade.
    s=skin()
    for side in (-1,1):
        x=23.975*side
        a=v(x,0,LEVEL29)
        box(s,"graphite",a+v(.84*side,0,-1.126),(3.52,4.276,5.608),bevel=.074)
        box(s,"satin",a+v(.079*side,0,-.33),(3.611,3.718,3.578),bevel=.082)
        for k in (-1,1):
            box(s,"linen",a+v(.133*side,k*1.981,-.988),(4.211,.219,5.881),bevel=.071)
        drum(s,"black",1.141,1.39,1.734,36,a)
        drum(s,"satin",1.062,1.672,1.895,36,a,.044)
        center=a+v(z=2.541)
        oval(s,"chrome",center,(.972,.972,.942),32,18)
        for k in range(18):
            p=a+axis(k*tau/18,1.013,1.6)
            drum(s,"rivet",.077,0,.378,8,p)
        p=center+v(-.249*side,0,.588)
        box(s,"satin",p,(2.152,2.751,.341),bevel=.078)
        for sign in (-1,1):
            start=p+v(0,sign*.623,.061)
            end=v(.698*side,3.003*sign,166.757)
            u=(end-start).normalized()
            line(s,"linen",start,end,.55,32)
            for j,g in enumerate((0,.219,.417,.615,.813,1.)):
                c=mid(start,end,g)
                line(s,"band",c-u*.133,c+u*.133,.65 if j in (0,5) else .618,24)
                for v0 in (-.098,.098):line(s,"chrome",c+u*(v0-.018),c+u*(v0+.018),.664,24)
                helper=u.cross(v(0,1)).normalized()
                across=u.cross(helper)
                for k in range(14):
                    w=k*tau/14
                    q=c+(cos(w)*helper+sin(w)*across)*.601
                    line(s,"rivet",q-u*.154,q+u*.154,.031,6)
            for dz in (-.4,.418):
                q=start+v(.632*side,dz*sign)
                line(s,"chrome",q-v(z=.456),q+v(z=.226),.078)
    finish(s,"spherical-bearings",root)

# Assembly: pinnacles
def pinnacles(root):
    s=skin()
    seam=skin()
    # Stepped stainless roofs follow the same eight cusps and eight
    # lobes, with separately fabricated weathering and inspection lights.
    def course(r,z,t,h,clad,slot=False):
        p=perimeter(r,4,9)
        q=perimeter(t,4,9)
        for j in range(len(p)):
            k=(j+1)%len(p)
            quad=[p[j]+v(z=z),p[k]+v(z=z),q[k]+v(z=h),q[j]+v(z=h)]
            solid(s,clad if j%17 not in (3,4,10,13) else "satin",quad)
            if slot or not j%2:
                u=p[j].normalized()
                a=quad[0]+u*.026
                b=quad[3]+u*.026
                beam(seam,"rivet",a,b,.035,.052,up=u)
                if j%17 in (0,4,13):
                    line(seam,"frost",a,b,.097,8)
        return q
    levels=[(12.88,MAST_FOOT,12.61,388.72),(8.98,391.46,8.602,395.323),
            (6.047,397.522,5.774,400.752),(3.919,402.631,3.552,405.623)]
    for i,(r,z,t,h) in enumerate(levels):
        course(r,z,t,h,"linen",True)
        course(t,h,levels[i+1][0] if i<3 else 1.958,levels[i+1][1] if i<3 else 407.31,"frost")
        for dz in circle(.094,.876,4 if not i else 2):
            a=mid(z,h,dz)
            R=mid(r,t,dz)
            pts=perimeter(R,4,9)
            strip(seam,"band",[p+v(z=a) for p in pts+[pts[0]]],.059,.044)
        for z0,R in ((z+.176,r),(h-.393,t),(h+.125,t)):
            pts=perimeter(R,4,9)
            for j,p in enumerate(pts):
                q=pts[(j+1)%len(pts)]
                block(seam,"band",p,q,z0-.081,.198,.338)
                block(seam,"chrome",p,q,z0+.112,.093,.452)
        for index in (0,1,2):
            rz=h-1.085-.668*index
            if rz<z+.342:continue
            rr=mid(r,t,(rz-z)/(h-z))+.081
            pts=perimeter(rr,4,9)
            for j,p in enumerate(pts):
                q=pts[(j+1)%len(pts)]
                block(seam,"screen",p,q,rz-.198,.394,.207)
                for db in (-.189,-.052,.105):
                    block(seam,"rivet",p,q,rz+db,.058,.259)
            if i>0:break
        for j in range(16):
            a=j*pi/8
            R=(t*.933 if j%2 else t)
            p=axis(a,R,h+.134)
            u=p+axis(a,.118,.949 if i==0 else .6)
            line(seam,"band",p,u,.106)
            line(seam,"rivet",u-axis(a+pi/2,.346),u+axis(a+pi/2,.346),.113)
            for sign in (-1,1):
                w=u+axis(a+pi/2,.247*sign)
                box(seam,"ink",w,(.283,.246,.288),a,bevel=.033)
                box(seam,"led",w+v(z=.144),(.21,.174,.038),a)
            if not j%2:
                line(seam,"graphite",axis(a,r,z+.216),axis(a,t,h-.18),.159)
    drum(s,"satin",1.964,406.785,408.115,16)
    drum(s,"frost",1.813,408.094,411.91,16)
    for j in range(8):
        a=j*Q
        box(s,"band",axis(a,1.837,409.126),(.35,.748,3.961),a,.056)
        line(s,"rivet",axis(a,2.078,407.24),axis(a,2.078,411.241),.071)
    finish(s,"stepped-cap",root,(-C,0,0))
    finish(seam,"roof-ribs",root,(-C,0,0))
    s=skin()
    # The ring ball is not a smooth sphere. Each of the fourteen
    # round-section tracks is a distinct torus around the mast.
    drum(s,"graphite",1.607,SPHERE-4.1,SPHERE+2.87,48)
    for j in range(14):
        dz=(j-6.5)*.431
        r=sqrt(3.261**2-dz**2)
        ring(s,"linen",r,SPHERE+dz,.2012,84,10)
        ring(s,"rivet",r-.192,SPHERE+dz,.106,80,7)
        for k in range(16):
            a=k*pi/8
            line(s,"band",axis(a,1.564,SPHERE+dz),axis(a,r-.083,SPHERE+dz),.052,6)
    for j in range(8):
        a=j*0.25*pi
        tube(s,"rivet",[axis(a,sqrt(3.00**2-dz**2),SPHERE+dz) for dz in circle(-2.682,2.682,20)],.074,8)
    finish(s,"fourteen-rings",root,(-C,0,0))
    s=skin()
    bottom=SPHERE+2.642
    last=TOP-1.382
    for j in range(12):
        a=mid(bottom,last,j/12)
        b=mid(bottom,last,(j+1)/12)
        r=mid(1.411,.241,j/12)
        t=mid(1.411,.241,(j+1)/12)
        turn(s,"satin" if j%4==0 else "linen",[(r,a),(t,b)],32)
        ring(s,"rivet",r,a,.032,40,6)
        for k in range(8):
            q=k*.25*pi
            line(s,"chrome",axis(q,r,a),axis(q,t,b),.026,5)
            if j<2 and k%2==0:
                box(s,"cable",axis(q,r-.018,a+.42),(.096,.227,.489),q,.024)
    drum(s,"chrome",.281,last-.138,last+.514,24,bevel=.031)
    drum(s,"rivet",.656,TOP-1.038,TOP-.718,40,bevel=.036)
    ring(s,"frost",.703,TOP-.727,.075,54,8)
    oval(s,"brake",v(z=TOP-.397),(.343,.343,.356),24,12)
    drum(s,"linen",.137,TOP-.468,TOP,16,bevel=.02)
    for j in range(6):
        q=j*pi/3
        line(s,"chrome",axis(q,.664,TOP-.782),axis(q,.664,TOP-.251),.037)
        line(s,"linen",axis(q,.664,TOP-.274),axis(q+pi/3,.664,TOP-.274),.039)
    finish(s,"spire",root,(-C,0,0))
    for obj in list(root.children):
        if obj["part"] in ("stepped-cap","roof-ribs","fourteen-rings","spire"):
            repeat(obj,root,(C,0,0))

# Assembly: concert
def concert(root):
    s=skin()
    lights=skin()
    # Forecourt entrance to the concert hall. The outer drum and the glass
    # wall below it have different radii. Leave the four columns exposed.
    cy=22.74
    def bend(x,r,z):return v(x,cy-sqrt(r*r-x*x),z)
    def wrap(key,r,z,h,w,n=32,L=22.663):
        for j in range(n):
            p,q=bend(L*(j*2/n-1),r,z),bend(L*((j+1)*2/n-1),r,z)
            block(s,key,p,q,0,h,w)
    def ledge(key,r,z,h):
        p=[bend(x,r,0) for x in circle(-22.66,22.66,37)]
        plate(s,key,p+[v(22.66,-7),v(-22.66,-7)],z,h)
    rect(s,"black",-23.972,-18.,GROUND,23.972,29.66,33.27)
    ledge("band",51.117,32.673,.693)
    ledge("satin",53.241,18.813,.612)
    ledge("graphite",47.68,5.262,.641)
    ledge("satin",53.107,24.859,.196)
    ledge("frost",51.141,29.367,.224)
    for k in range(5):
        wrap("satin",48.032,5.368+.087*k,.043,.096)
    paint("atrium-glass","517378",.49,.167,.514)
    for j in range(25):
        a,b=mid(-22.656,22.656,j/25),mid(-22.656,22.656,(j+1)/25)
        for r,h,z in ((46.127,5.694,18.93),(49.801,24.667,30.645)):
            p,q=bend(a,r,0),bend(b,r,0)
            block(s,"atrium-glass" if h<18 else "reflector",p,q,h,z-h,.109)
            if h<18:
                a0,b0=bend(a,r-1.54,0),bend(b,r-1.54,0)
                block(s,"lobby" if j%3 else "screen",a0,b0,h,z-h,.084)
                for h0 in (8.15,10.938,13.24,15.947,17.644):
                    block(s,"band",a0,b0,h0,.161,.483)
                    if j%2==0 or h0>17:
                        drum(lights,"sign",.064,-.427,.055,8,a0+v(0,-.303,h0))
                        drum(lights,"led",.055,-.463,-.422,8,a0+v(0,-.303,h0))
                if j%4==1:
                    drum(s,"arch",.449,GROUND,18.718,26,a0)
            for z0 in (h+.587,z-.851):
                block(s,"frost",p,q,z0,.083,.121)
            x,n=frame(p,q)
            beam(s,"rivet",p+v(z=h),p+v(z=z),.117,.134,up=x)
            for i in range(1,4):
                block(s,"cable",p,q,mid(h,z,i/4),.088,.195)
            if j%3==0:
                beam(s,"band",p-n*.173+v(z=h),p-n*.173+v(z=z),.328,.164,up=x)
    for a in (-19.87,-7.02,7.02,19.87):
        p=bend(a,50.24,0)
        for j in range(12):
            lo,hi=mid(GROUND,18.861,j/12),mid(GROUND,18.861,(j+1)/12)
            drum(s,"satin" if j!=1 else "linen",.826,lo,hi-.018,32,p,.023)
        drum(s,"band",.986,GROUND,.789,36,p,.048)
        drum(s,"rivet",.918,18.076,18.714,36,p,.039)
        for k in (-1,1):
            u=p+v(.447*k,0,17.443)
            q=bend(a+.593*k,53.985,18.703)
            line(s,"chrome",u,q,.144,12)
            line(s,"band",q,q+v(0,.062,.52),.178,10)
    for z,h,r,key in ((5.443,.402,47.855,"linen"),(8.152,.431,47.944,"satin"),
                      (18.672,.355,51.904,"frost"),(18.996,.562,51.677,"reveal"),
                      (19.608,4.604,51.663,"linen"),(24.196,.376,51.88,"chrome"),
                      (24.632,.494,51.632,"satin"),(29.467,.624,51.026,"arch"),
                      (30.084,3.173,51.136,"satin"),(33.243,.327,51.248,"frost")):
        wrap(key,r+(1.4 if 18<z<29 else 0),z,h,.351)
    for z in (20.414,22.876,23.219,30.632,32.62):
        wrap("rivet",53.322 if z<25 else 51.386,z,.083,.063)
    wrap("tint",47.855,5.824,2.37,.137)
    for j in range(33):
        x=mid(-22.646,22.646,j/32)
        p=bend(x,47.961,0)
        line(s,"rivet",p+v(z=5.575),p+v(z=8.529),.047)
        for a,b,r in ((19.302,24.462,53.27),(30.258,33.181,51.332)):
            p=bend(x,r,0)
            line(s,"rivet",p+v(z=a),p+v(z=b),.017,5)
        if j%2==0:
            p=bend(x,48.681,18.876)
            drum(lights,"rivet",.116,-.758,0,12,p)
            drum(lights,"led",.105,-.81,-.748,12,p)
            p=bend(x,52.048,18.865)
            drum(lights,"rivet",.111,-.655,0,12,p)
            drum(lights,"led",.096,-.722,-.652,12,p)
        for j0 in range(4):
            a0=46.481+1.51*j0
            line(s,"rivet",bend(x,a0,18.773),bend(x,a0+1.57,18.773),.077)
        if j!=32:
            u=mid(-22.646,22.646,(j+1)/32)
            for j0 in range(5):
                a0=46.481+1.51*j0
                line(s,"rivet",bend(x,a0,18.739),bend(u,a0,18.739),.035)
    for side in (-1,1):
        x=25.711*side
        box(s,"cable",(x,-4,17.028),(6.786,41.107,33.741),bevel=.163)
        for j in range(13):
            z=1.656+2.545*j
            for k in range(13):
                y=-21.161+2.803*k
                box(s,"band",(x-side*3.397,y,z),(.133,2.741,2.471))
                if not k:
                    box(s,"rivet",(x,-24.594,z),(6.682,.103,2.481))
        for k in range(4):
            u=x-2.476+1.653*k
            box(s,"malachite",(u,-24.771,2.884),(1.628,.158,5.332))
            box(s,"satin",(u,-24.847,3.6),(1.652,.11,.138))
            box(s,"rivet",(u-.816,-24.878,2.916),(.113,.181,5.334))
            for m in (-1,1):
                line(s,"chrome",v(u+.565*m,-24.987,.897),v(u+.565*m,-24.987,2.196),.045)
        for k in range(2):
            p=v(x+2.76*(-1+2*k),-24.818)
            drum(s,"satin",.351,GROUND,6.472,16,p)
            drum(s,"cable",.386,GROUND,.618,16,p)
        for k in range(4):
            q=v(x,-24.735,6.283+.119*k)
            box(s,"band",q,(6.651,.728,.087))
    finish(s,"philharmonic-rotunda",root)
    s=skin()
    for i in range(24):
        x=-19.55+1.7*i
        y=-20.84
        box(s,"malachite",(x,y,3.128),(1.67,.149,5.901))
        box(s,"rivet",(x-.833,y-.068,3.149),(.096,.137,5.842))
        box(s,"satin",(x,y-.196,4.109),(1.706,.461,.199))
        box(lights,"honey",(x,y-.429,4.21),(1.58,.077,.052))
        for side in (-1,1):
            p=v(x+.667*side,y-.253,1.226)
            line(s,"chrome",p,p+v(z=.792),.039)
            for dz in (.056,.736):line(s,"satin",p+v(z=dz),p+v(0,.148,dz),.034)
        if i in (0,4,8,16,20):
            drum(s,"satin",.511,GROUND,5.512,24,(x-.833,y-1.184,0))
        if 9<=i<=14:continue
        box(s,"serve",(x,y-.387,2.865),(1.686,.266,5.173))
        if i%5==0:
            box(s,"graphite",(x,y-.613,1.846),(.876,.263,1.534))
            box(s,"honey",(x,y-.747,2.54),(.82,.046,.061))
            box(s,"malachite",(x,y-.752,1.693),(.826,.052,1.188))
    # Bevelled pale metal portal and narrow glass fins above the doors.
    for sign in (-1,1):
        x=sign*5.606
        for i in range(4):
            box(s,"linen",(x+sign*i*.186,-21.752+i*.137,2.75),(.179,2.178,5.224))
        for dx in (.42,.994,1.931):
            line(s,"chrome",v(sign*dx,-21.262,.294),v(sign*dx,-21.262,3.341),.057)
    box(s,"satin",(0,-22.419,3.86),(11.411,1.119,.736),bevel=.032)
    box(s,"honey",(0,-22.99,3.866),(10.676,.065,.539))
    for i in range(8):
        drum(lights,"led",.11,3.438,3.507,10,v(-4.311+i*1.242,-22.609,0))
    finish(s,"concert-doors",root)
    finish(lights,"pendants",root)

# Assembly: podium
def podium(root):
    s=skin()
    # Two recessed bays link the rotunda to the lower office floors.
    # A projecting canopy gives the concert entrance a continuous soffit.
    for sign in (-1,1):
        L=[v(sign*x,y) for x,y in ((21.57,-22.587),(27.838,-22.587),
            (33.846,-25.961),(43.268,-32.145),(47.525,-25.601),
            (39.933,-15.567),(27.271,-8.1),(21.57,-11.662))]
        plate(s,"graphite",L,GROUND,18.181)
        plate(s,"satin",L,18.385,.388)
        plate(s,"cable",L,6.211,.946)
        for i,(a,b) in enumerate(zip(L,L[1:])):
            t,n=frame(a,b)
            out=-sign*n
            if i>=4:break
            for j in range(5):
                p,q=mid(a,b,j/5),mid(a,b,(j+1)/5)
                w=out*.12
                block(s,"malachite",p,q,GROUND,6.315,.147)
                beam(s,"linen",p+w,p+w+v(z=6.37),.125,.118,up=n)
                for k in range(6):
                    lo=7.177+k*1.861
                    block(s,"linen" if k<2 else "arch",p+w,q+w,lo,1.832,.227)
                block(s,"screen",p+w+.143*out,q+w+.143*out,10.111,1.477,.099)
                for h in circle(10.258,11.592,8):
                    block(s,"band",p+out*.325,q+out*.325,h,.043,.124)
                line(s,"band",p+out*.475+v(z=5.97),q+out*.475+v(z=5.97),.076)
                if j%2==0:
                    u=p+out*1.444
                    drum(s,"satin",.434,GROUND,6.513,20,u)
                    ring(s,"rivet",.428,.411,.055,24,6,u)
                    line(s,"chrome",u+v(z=6.677),u+out*.974+v(z=6.287),.142,10)
                plate(s,"satin",[p,q,q+out*3.759,p+out*3.759],6.368,.288)
                plate(s,"skylight",[p+.48*out,q+.48*out,q+out*3.609,p+out*3.609],6.641,.152)
                block(s,"chrome",p+out*3.74,q+out*3.74,6.21,.627,.166)
                beam(s,"frost",p+v(z=6.832),p+out*3.753+v(z=6.832),.082,.127)
        for i in range(5):
            x=sign*(23.41+i*2.551)
            y=-20.217
            box(s,"satin",(x,y,19.988),(2.53,4.11,2.46))
            for j in range(12):
                box(s,"graphite",(x,y-2.103,19.849+.104*j),(2.411,.116,.061))
    finish(s,"foyer-link",root)
    s=skin()
    # Only the connection with Suria is included. Terminate the section
    # below the first roof light, not at the park elevation of the mall.
    rect(s,"biscuit",-27.05,12.198,GROUND,27.05,43.651,32.228)
    for side in (-1,1):
        x=side*30.064
        box(s,"arch",(x,30.208,16.019),(8.579,26.842,31.499))
        box(s,"biscuit",(x,38.278,26.833),(11.271,10.713,9.716))
        for j in range(17):
            y=16.229+1.611*j
            box(s,"serve",(side*34.382,y,18.013),(.146,1.582,27.849))
            for k in range(5):
                box(s,"stripe",(side*34.497,y,5.094+5.916*k),(.175,1.613,.136))
                box(s,"skylight",(side*34.489,y,6.303+5.916*k),(.157,1.559,1.53))
        for j in range(8):
            x=side*(11.441+3.226*j)
            for k in range(5):
                z=1.716+k*5.766
                box(s,"biscuit",(x,43.68,z+1.482),(3.189,.251,4.156))
                box(s,"slate",(x,43.723,z+4.321),(3.224,.193,1.469))
                for v0 in (-1,0,1):
                    box(s,"honey",(x+v0*1.151,43.871,z+4.286),(.123,.159,1.462))
                box(s,"frost",(x,43.961,z+3.712),(3.214,.536,.14))
            box(s,"arch",(x,43.964,30.122),(3.201,.838,4.384))
            box(s,"linen",(x,43.941,32.821),(3.225,1.266,1.054))
            drum(s,"serve",.408,GROUND,5.698,24,v(x,44.034))
        for x in (9.991,34.441):
            box(s,"sandstone",(side*x,43.887,16.088),(1.489,1.483,31.621),bevel=.062)
        box(s,"rivet",(side*25.734,28.64,32.274),(19.734,30.054,1.114))
        for j in range(11):
            y=16.446+2.531*j
            for k in range(7):
                x=side*(16.274+2.682*k)
                box(s,"plaza",(x,y,32.902),(2.669,2.521,.179))
        for j in range(4):
            a,b=side*(19.2+3.387*j),side*(22.561+3.387*j)
            for k in range(6):
                y=32.115+1.267*k
                box(s,"skylight",((a+b)/2,y,33.356),(3.328,1.231,.726))
                box(s,"arch",((a+b)/2,y+.597,33.748),(3.374,.081,.116))
            box(s,"honey",(a,35.213,33.76),(.125,7.65,.116))
        for x in (16.227,35.482):
            box(s,"satin",(side*x,29.694,33.477),(.372,28.772,1.106))
    for j in range(12):
        x=-8.745+1.59*j
        for i in range(6):
            z=2.967+5.108*i
            box(s,"skylight" if i else "lobby",(x,43.945,z),(1.566,.445,5.109))
            box(s,"honey",(x,44.237,z+2.426),(1.597,.454,.183))
            box(s,"satin",(x,44.132,z-.209),(1.59,.217,.073))
        box(s,"satin",(x-.797,44.204,15.829),(.16,.449,31.611))
    for z in (5.31,30.92,32.84):
        box(s,"arch",(0,44.13,z),(19.317,1.841,.577))
    rect(s,"serve",-23.711,-16.939,33.25,23.711,43.719,33.542)
    for i in range(19):
        box(s,"granule",(-22.219+2.489*i,10.514,33.578),(2.474,54.721,.146))
    for side in (-1,1):
        box(s,"arch",(side*22.747,-3.381,34.121),(.56,29.992,1.491))
        for k in range(2):
            for x in (7.244,14.539):
                y=-10.416+8.46*k
                p=v(x*side,y,33.579)
                box(s,"cable",p+v(z=.691),(6.49,7.466,1.332))
                box(s,"arch",p+v(z=1.449),(6.624,7.637,.279))
                for j in range(17):
                    box(s,"serve",p+v(0,-3.754,.216+.064*j),(6.473,.106,.039))
                for j in (-1,1):
                    q=p+v(0,j*1.636,1.568)
                    drum(s,"screen",1.494,0,.19,21,q)
                    for h in (.218,.417,.634,.897,1.167,1.467):
                        ring(s,"band",h,.267,.033,24,6,q)
                    for m in range(5):
                        line(s,"rivet",q+v(z=.27),q+axis(m*.4*pi,1.507,.27),.028,6)
    finish(s,"suria-section",root)
    s=skin()
    # Follow the octagonal stepped profile of the central roof lantern.
    cen=v(0,26.114,33.563)
    for j in range(16):
        a=(j-.5)*pi/8
        b=a+pi/8
        for k in range(6):
            def point(t,u):
                return cen+axis(mid(a,b,u),16.095-14.374*t,9.196*(1-(1-t)**1.519))
            t0,t1=k/6,(k+1)/6
            p,q,r,u=point(t0,0),point(t0,1),point(t1,1),point(t1,0)
            solid(s,"skylight" if (j+k)%3 else "reflector",[p,q,r,u])
            beam(s,"arch",p,u,.235,.309)
            beam(s,"linen",p,q,.24,.255)
            for k0 in range(1,5):
                line(s,"band",mid(p,q,k0/5),mid(u,r,k0/5),.052)
            for k0 in range(1,4):
                line(s,"ink",mid(p,u,k0/4),mid(q,r,k0/4),.029,6)
    drum(s,"rivet",1.935,9.017,9.296,16,cen)
    drum(s,"linen",1.668,9.249,9.623,16,cen)
    finish(s,"roof-light",root)

# Assembly: plaza
def plaza(root):
    s=skin()
    # A local site section, ending at the Suria edge and the forecourt.
    rect(s,"stripe",-98,-99,0,98,49,.154)
    rect(s,"paving",-97.95,-98.95,.139,97.95,48.95,.191)
    for j in range(49):
        x=-96+4*j
        for n in range(37):
            y=-97+4*n
            key="plaza" if (j+3*n)%17 else "granule"
            if n<3 or j in (1,2,46,47):key="stripe"
            if (j-24)%4==0 and n%5==0:key="sandstone"
            box(s,key,(x,y,.201),(3.986,3.986,.03))
    for x in (-26.,-19.25,-7.77,7.77,19.25,26.):
        for sign in (-1,1):
            box(s,"stripe",(x+sign*.37,-59.18,.217),(.082,57,.012))
        box(s,"quartz",(x,-59.18,.218),(.457,57,.014))
    for sign in (-1,1):
        for y in (-83.98,-73.13,-62.42,-51.796,-41.262,-30.753):
            x=21.397*sign
            for j in range(16):
                a=j*pi/8
                p=v(x,y)
                plate(s,"stripe" if j%2 else "cream",[p,p+axis(a,2.02),
                      p+axis(a+pi/16,2.93),p+axis(a+pi/8,2.02)],.211,.026)
            drum(s,"granite",.58,.221,.25,24,v(x,y))
    for x in circle(-18,18,14):
        for y in (-90.394,-87.419):
            if abs(x)<1.3:continue
            p=v(x+(1 if y< -89 else -.4),y)
            drum(s,"graphite",.186,.19,.326,20,p,.026)
            drum(s,"satin",.142,.246,1.331,16,p,.053)
            for h in (.47,.89,1.116):ring(s,"cable",.142,h,.021,20,6,p)
    finish(s,"forecourt",root)
    s=skin()
    water=skin()
    for x,w,h in ((-3.615,4.636,.539),(3.615,4.636,.539),(0,2.156,.581)):
        box(s,"basalt",(x,-57.447,.399),(w,39.168,.393),bevel=.091)
        for k in (-1,1):
            a=x+k*(w/2-.112)
            box(s,"granite",(a,-57.447,.536),(.224,39.125,.276),bevel=.026)
            for j in range(20):
                y=-76.03+j*1.956
                box(s,"stripe",(a,y,.683),(.271,1.938,.043),bevel=.014)
        for u in (-76.88,-38.023):
            box(s,"granite",(x,u,.529),(w,.296,.279),bevel=.036)
        rows=[]
        for y in circle(-76.763,-38.156,212):
            row=[]
            for a in circle(x-w/2+.223,x+w/2-.222,22):
                r=sqrt((a-x)**2+((y+74.77+1.313)%2.626-1.313)**2)
                z=.621+.013*cos(13.72*r)+.008*sin(10*y-4.27*a)+.007*sin(7.61*y+2.17*a)
                row.append(v(a,y,z))
            rows.append(row)
        loft(water,"aqua" if x else "deep",rows,closed=False)
    # Jets are fixed geometry. A ballistic arc meets the middle trough.
    paint("spray","b7d2d4",.15,.17,.57)
    paint("mist","b2c2bd",.19,.145,.38)
    for i in range(19):
        y=-75.891+2.048*i
        p=v(0,y,.63)
        drum(s,"rivet",.129,.546,.736,12,(0,y,0))
        for m in range(6):
            h=(.557 if i%3==0 else .386)+.081*sin(i+2*m)
            a=2.41*m+i*.337
            taper(water,"spray",[p+axis(a,.214*u,h*4*u*(1-u)) for u in circle(0,1,15)],.017,.008,6)
            for j in range(9):
                u=(10+j)*.051
                q=p+axis(a+.167*sin(j+m),.228*u,h*4*u*(1-u)+.042*cos(3*j+i))
                oval(water,"mist",q,(.013,.013,.024),6,4)
        for side in (-1,1):
            x=side*5.486
            drum(s,"rivet",.124,.598,.843,12,(x,y,0))
            line(s,"satin",v(x,y,.75),v(x-side*.143,y,1.002),.06)
            pts=[v(mid(x-side*.12,side*.258,u),y,.93-.317*u+.642*4*u*(1-u)) for u in circle(0,1,31)]
            taper(water,"spray",pts,.018,.011,6)
            for j in range(11):
                p=mid(pts[17+j],pts[18+j],.496)
                oval(water,"glasswall",p+v(.012,sin(j)*.063,-.071),(.015,.018,.026),6,3)
    for x in (-3.615,3.615):
        for i in range(80):
            y=-76.423+i*.483
            for j in range(8):
                u=x+(j-3.5)*.51
                box(s,"skylight" if j%2 else "deep",(u,y,.552),(.498,.471,.057))
            line(s,"glasswall",v(x-2.045,y,.616),v(x+2.045,y,.616),.005,4)
        for j in range(9):
            a=x+(j-4)*.51
            line(s,"glasswall",v(a,-76.671,.618),v(a,-38.182,.618),.006,4)
    finish(s,"rill",root)
    finish(water,"fountains",root)
    # Linked sculpted fronds. The practice of leaving the trunks bare
    # preserves the view across the plaza to the entry doors.
    palms={}
    for side in (-1,1):
        for i,(x,y) in enumerate(((24.72,-37.333),(25.91,-49.724),(26.206,-62.511),
                 (25.403,-75.129),(36.57,-57.479),(47.918,-61.237),(60.854,-59.53),
                 (69.016,-53.78),(76.55,-43.133),(81.841,-32.378),(86.44,-20.683))):
            key=i%3
            p=v(x*side,y,GROUND)
            bed=skin()
            drum(bed,"stripe",1.816,-.034,.105,21,bevel=.039)
            drum(bed,"understory",1.661,.062,.158,22)
            for j in range(22):
                a=j*2.412
                u=axis(a,1.14,.19)
                oval(bed,"foliage"+str((i+j)%5),u,(.454,.442,.251),6,4,.15)
            finish(bed,"palm-well",root,p)
            scale=1.047+.122*cos(i*1.271)
            if key in palms:repeat(palms[key],root,p,2.397*i+side,scale)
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
                obj=finish(pl,"palms",root,p,2.397*i+side)
                obj.scale=(scale,scale,scale)
                palms[key]=obj
    grove(root,[(side*x,y,.204,7.41+1.77*sin(y),x*1.175,False)
                for side in (-1,1) for x,y in ((91,-64),(77,-70),(56,-75),(39,-85),
                (90,-1),(91,12),(89,28),(82,37),(72,41),(58,42),(44,42))])
