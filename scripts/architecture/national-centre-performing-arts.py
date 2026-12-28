"""Beijing NCPA. X is west, -Y is north, metres.
G is the waterline. The north entrance and water gallery are a limited section.
The twists and subdivisions of the envelope are a photographic reconstruction.
"""

G=7.4
A,B,H=106.1,71.82,46.68
NORTH,SOUTH=-151.82,101.82
EDGE=120.5
PI2=pi/2
# Latitude at a course line, calibrated to the north and end-on perspectives.
def angle(i):
    k=i/20
    return k*(1.23009-.33718*k-.08317*k*k+0.0831385*k**3)+.02134*k*k*(1.85-k)**3

# Measured glass/titanium boundary, not a wedge cut through a sphere.
CURTAIN=[0.6006,0.598,0.591,0.5807,0.566,0.547,0.5254,0.501,0.478,0.4558,0.433,0.411,0.3893,0.369,0.35,0.332,0.3155,0.3009,0.2878,0.2758,0.264,0.254,0.2442,0.2351,0.2278,0.22129,0.21623,0.2123,0.21155,0.21362,0.21987,0.23187,0.25249,0.28619,0.34824,0.47384,0.71244,0.9464]
LIGHTS=[29,29,29,29,29,29,29,29,29,29,27,25,25,25,23,21,19,17,15,13,13,11,11,9,9,7,7,5,5,5,5,5,3,3,2,1,1]
LEAVES=[157,157,158,158,160,161,162,163,163,163,163,166,164,162,160,158,154,151,147,143,139,135,130,125,119,114,107,100,93,84,75,65,54,42,28,15,4]
assert sum(LEAVES)*4+2==18398 and (sum(LIGHTS)+11)*2==1226
SLIT=.0329
def dome(a,t,r=0):
    ct,st=cos(t),sin(t)
    ca,sa=cos(a),sin(a)
    normal=Vector((sa*ct/A,-ca*ct/B,st/H)).normalized()
    return Vector((A*ct*sa*(1-.01717*st*st-.00295*sin(2*a)**2),
                   -B*ct*ca*(1+.00814*st*st+.00271*sin(2*a)**2),G+H*st))+normal*r

def point(a,i,r=0):
    return dome(a,angle(i),r)

def edge(i):
    k=min(36,int(i))
    return CURTAIN[k]+(CURTAIN[k+1]-CURTAIN[k])*(i-k)

def four(s,name,g,**kw):
    o=finish(s,name,g,**kw)
    for flip in [(-1,1,1),(-1,-1,1),(1,-1,1)]:
        copy=repeat(o,g,scale=flip)
        for k,v in kw.items():copy[k]=v
    return o

def pair(s,name,g,**kw):
    o=finish(s,name,g,**kw)
    copy=repeat(o,g,az=pi)
    for k,v in kw.items():copy[k]=v
    return o

def bilinear(ps,u,v):
    a,b,c,d=ps
    return a.lerp(b,u).lerp(d.lerp(c,u),v)

finishes.update({
    'rib':('cad1d4',.56,.287),'gusset':('879396',.73,.29),
    'shadow-joint':('20282e',.2,.434),'gutter':('4b525b',.55,.54),
    'glass-stop':('768795',.694,.218),'glass-rail':('9bafb7',.546,.162),
    'larch':('9b5c35',.073,.525),'larch-dim':('874926',.097,.558),
    'larch-lit':('ac7242',.062,.557),'walnut':('613b2a',.03,.548),
    'frost':('ced3dc',.23,.288),'opal':('f9f0e2',.053,.294),
    'museum':('352722',.15,.35),'bronze':('a56f32',.72,.285),
    'gold':('d39347',.69,.25),'flame':('843d2f',.22,.515),
    'patina':('602e26',.21,.52),'short-glass':('314550',.65,.181),
    'dark':('161719',.15,.68),'canal':('467578',.555,.126),
    'polished':('817e78',.18,.267),'cool-stone':('989895',.06,.63),
    'green-grey':('566262',.15,.601),'stone-line':('3b4244',.17,.537),
    'lamp-cap':('c0bfb2',.82,.19),'granite-dark':('5c5657',.107,.573),
    'ink':('303236',.17,.52),'banner':('253949',.2,.356)
})
for i,c in enumerate(['cdccca','d1cfcc','c9c9c8','cdcccb','cecdca']):
    finishes['titan'+str(i)]=(c,.585+.015*i,.332+.007*i)
for i,c in enumerate(['bbb6ad','b3b1ab','b7b4b0','b2b1ad','b5b3ae']):
    finishes['ash'+str(i)]=(c,.046,.59+.013*i)

AX,BY=A+2.42,B+2.42
# The lake width is estimated, with the corner radius constrained by 35,500 m²
# outside the elliptical footprint. The two submerged paths cut across its bed.
CORNER=sqrt((2*EDGE*(SOUTH-NORTH)-pi*AX*BY-35500)/(4-pi))
def shore(add=0):
    pts=[]
    r=CORNER+add
    for j,(x,y) in enumerate(((EDGE-CORNER,NORTH+CORNER),(EDGE-CORNER,SOUTH-CORNER),
                               (CORNER-EDGE,SOUTH-CORNER),(CORNER-EDGE,NORTH+CORNER))):
        for a in circle(j*PI2,(j+1)*PI2,96):
            pts.append((x+r*sin(a),y-r*cos(a)))
    return pts

def ellipse(a,b,z,n=336):
    return [(a*sin(t),-b*cos(t),z) for t in circle(0,tau,n)[:-1]]

def margin(s,key,profile):
    loft(s,key,[[(x,y,z) for x,y in shore(d)] for d,z in profile],
         True,False)

# Assembly: titanium
def titanium(root):
    g=node('folded-envelope',root,display_layer='titanium')
    sheets=skin()
    troughs=skin()
    timber=skin()
    beads=skin()
    paint('diffuser','f8ebd5',.13,.254,1,.58)
    def light(a,j):
        p=point(a,j)
        z=(point(a,j,1)-p).normalized()
        x=(point(a+.001,j)-p).normalized()
        y=z.cross(x).normalized()
        w=min(1.,(37.8-j)*.33,max(.13,(H+G-p.z)/.135))
        rays=[(x*cos(u)+y*sin(u))*w for u in circle(0,tau,14)[:-1]]
        def spun(key,rz):
            loft(beads,key,[[p+t*w*z+r*b for b in rays] if r else [p+t*w*z] for r,t in rz])
        spun('shadow-joint',[(.061,-.06),(.059,.047),(.041,.052)])
        spun('lamp-cap',[(.019,.032),(.021,.072),(.065,.068),(.072,.08),(.072,.087)])
        spun('diffuser',[(.069,.086),(.063,.097),(.044,.113),(.023,.121),(0,.122)])
    for j,n in enumerate(LEAVES):
        high=PI2-(SLIT if j<11 else 0)
        # Closely fitted titanium leaves share a standing seam and marker lamp.
        def u(k,i):
            f=k/n
            return edge(i)+(high-edge(i))*(f-.086*f*(1-f))
        def pan(k,i,r):
            return point(u(k,i),i,r)
        m=max(8,n//2)
        def quilt(s,key,x,y,r,a=0,b=n,steps=m,inside=False):
            cols=circle(a,b,steps)
            if inside:cols=cols[::-1]
            loft(s,key,[[pan(k,i,r) for k in cols] for i in circle(x,y,4)],False)
        quilt(troughs,'shadow-joint',j,j+1,-.068)
        quilt(troughs,'gutter',j+.008,j+.018,-.031)
        quilt(troughs,'steel',j+.011,j+.015,-.023)
        quilt(troughs,'walnut',j,j+1,-1.89,inside=True)
        # The back of the metal cladding is timber-lined towards the foyer.
        boards=max(4,int(n*.59))
        for i in range(boards):
            tint=(17*i+3*j+i*j)%8
            key='larch-dim' if tint<2 else 'larch-lit' if tint==2 else 'larch'
            quilt(timber,key,j+.005,j+.995,-1.93,n*i/boards,n*(i+.982)/boards,2,True)
        for k in range(n):
            t=j+.5
            wide=k%2==0
            if wide and k>0:light(u(k,t),t)
            start=k+(.036 if wide else .003)
            end=k+1-(.036 if (k+1)%2==0 else .003)
            key='titan'+str((j*3+(k//2)*2+(k//19)*7+j*(k//11))%5)
            # Fold down along the lock seams. Separate normals keep the flat
            # face bright. The middle strip follows the skin over five chords.
            cols=[(start,-.052),(start,-.006),(start+.015,-.001),
                  (end-.015,-.001),(end,-.006),(end,-.052)]
            for lo,hi in ((0,2),(2,3),(3,5)):
                loft(sheets,key,[[pan(v,i,r) for v,r in cols[lo:hi+1]]
                                 for i in circle(j+.017,j+.983,5)],False)
            for i,d in ((j+.017,1),(j+.983,-1)):
                left,right=[start,end][::d]
                solid(sheets,key,[pan(left,i,-.054),pan(right,i,-.054),
                                  pan(right,i,-.005),pan(left,i,-.005)])
    four(sheets,'folded-titanium',g,leaves=sum(LEAVES))
    four(beads,'mushroom-lights',g)
    four(troughs,'drainage-channels',g)
    four(timber,'veneer-ceiling',g)
    cap=skin()
    path=[(point(a,37).x,point(a,37).y) for a in circle(-PI2,PI2,72)]
    prism(cap,'titan2',path,G+H-.044,G+H)
    pair(cap,'crown-sheet',g,leaves=1)

# Assembly: glazing
def glazing(root):
    g=node('curtain-wall',root,display_layer='glazing')
    glass,stiles,fixings=skin(),skin(),skin()
    paint('low-iron','558cb5',.561,.106,.62)
    paint('clear-plinth','48687d',.49,.119,.41)
    def bay(i,j,n,side=False):
        def route(k,t):
            if side:return PI2+SLIT*(2*k-1)
            # Whole panes end under the curved metal covers at either side.
            extent=edge(t)
            if k==0:return -extent
            if k==n:return extent
            b=min(36,int(t))
            q0=n if b==0 else (LIGHTS[b-1]+LIGHTS[b])/2
            q1=(LIGHTS[b]+LIGHTS[min(36,b+1)])/2
            den=max(n-1.39,q0+(q1-q0)*(t-b))
            def line(c):
                if c==0:return -extent
                if c==n:return extent
                return extent*(2*c-n)/den
            low=int(k)
            return line(low)+(line(low+1)-line(low))*(k-low)
        def pp(u,v,r=0):
            return point(route(i+u,j+v),j+v,r)
        tapering=max(.13,min(1.,(37-j)*.21))
        key='low-iron' if j else 'clear-plinth'
        # One stepped sheet between the outer caps, with a secondary rail
        # behind the transom. Keep the glass a single transparent surface.
        loft(glass,key,[[pp(x,y,-.102) for x in circle(0,1,4)] for y in circle(0,1,4)],False)
        for k in range(3):
            a,b=k/3,(k+1)/3
            beam(stiles,'shadow-joint',pp(0,a,-.108),pp(0,b,-.108),.087*tapering,.056*tapering)
            beam(stiles,'steel',pp(0,a,-.069),pp(0,b,-.069),.064*tapering,.036*tapering)
            beam(stiles,'rib',pp(0,a,-.247),pp(0,b,-.247),.122*tapering,.184*tapering)
            beam(stiles,'gutter',pp(a,0,-.097),pp(b,0,-.097),.112*tapering,.086*tapering)
            beam(stiles,'steel',pp(a,0,-.047),pp(b,0,-.047),.052*tapering,.039*tapering)
            beam(stiles,'rib',pp(a,0,-.228),pp(b,0,-.228),.137*tapering,.15*tapering)
            rod(stiles,'rib',pp(a,0,-1.64),pp(b,0,-1.64),.046*tapering)
        if j>=32:return
        for frac in (.161,.839):
            rod(fixings,'gusset',pp(0,frac,-.3),pp(0,frac,-.351),.079,14)
            rod(fixings,'steel',pp(0,frac,-.344),pp(0,frac,-.504),.021,10)
            rod(fixings,'rib',pp(0,frac,-.5),pp(0,.5,-1.088),.031,12)
            rod(fixings,'gusset',pp(0,frac,-.463),pp(0,frac,-.511),.053,12)
        rod(fixings,'steel',pp(0,0,-1.11),pp(0,1,-1.11),.018,10)
        rod(fixings,'rib',pp(0,.5,-1.15),pp(0,.5,-1.067),.078,16)
        rod(fixings,'rib',pp(0,.5,-1.11),pp(0,0,-1.64),.023,10)
    for j,n in enumerate(LIGHTS):
        for i in range(n):bay(i,j,n)
    for j in range(11):bay(0,j,1,True)
    pair(glass,'glazed-bays',g,sheets=sum(LIGHTS)+11)
    pair(stiles,'pressure-caps',g)
    pair(fixings,'stainless-spiders',g)
    lead=skin()
    for j in range(37):
        c=min(1.,(37-j)*.18,.55 if j>32 else 1.)
        a,b=j+.008,j+.992
        for r,w,key in ((-.193,.209,'gutter'),(-.121,.163,'anodised'),(-.115,.113,'rim')):
            tube(lead,key,[point(edge(t),t,r) for t in circle(a,b,10)],w*c,16)
        for i in range(3):
            rod(lead,'steel',point(edge(j+i/3),j+i/3,-.205),
                point(edge(j+(i+1)/3),j+(i+1)/3,-.205),.087*c,12)
        if j<11:
            tube(lead,'glass-stop',[point(PI2-SLIT,t,-.123) for t in circle(j,j+1,8)],.104,16)
        # Close the gap between the timber soffit and the external pressings.
        loft(lead,'larch-dim',[[point(edge(t),t,d) for d in (-1.937,-.17)]
                              for t in circle(j,j+1,6)],False)
    four(lead,'parting-ribs',g)

# Assembly: steel_frame
def steel_frame(root):
    g=node('primary-trusses',root,display_layer='steel')
    a,b,links,ringwork=skin(),skin(),skin(),skin()
    rod(ringwork,'rib',(-19,-3.72,G+44.12),(19,-3.72,G+44.12),.5588,36)
    tube(ringwork,'rib',[(19+3.72*sin(t),-3.72*cos(t),G+44.12)
         for t in circle(0,pi,64)],.5588,36)
    for i in range(1,12):
        x=19*(i-.5)/11
        box(ringwork,'rib',(x,0,G+44.12),(.06,7.42,.734))
    for y in [-3,-1.5]:
        rod(ringwork,'rib',(-19,y,G+44.12),(19,y,G+44.12),.097,14)
    rod(ringwork,'rib',(0,0,G+44.12),(22.6,0,G+44.12),.097,14)
    pair(ringwork,'oval-crown-beam',g)
    def arc(j,r):
        if j<=10:
            u=(j-5)/5
            theta=.532*u
            head=Vector((18.95*u,-3.72,G+44.12))
        else:
            u=(j-10)/64
            theta=.532+(pi-1.064)*u
            head=Vector((19+3.72*sin(u*pi),-3.72*cos(u*pi),G+44.12))
        path=[point(theta,k,r) for k in circle(0,25,50)]
        join=point(theta,29.0,r)
        top=head+Vector((0,0,1.1+r))
        last=path[-1]
        for u in circle(0,1,14)[1:]:
            path.append(last.lerp(join,u).lerp(join.lerp(top,u),u))
        return path
    # 46 short-axis plate ribs, 102 built-up I sections.
    for j in range(74):
        short=j<=10 or 11<=j<=16 or j>=68
        s=a if short else b
        d=arc(j,-1.19)
        f=arc(j,-.63)
        h=arc(j,-1.74)
        near=arc(j+1 if j<73 else 74,-1.19)
        for i in range(len(d)-1):
            n=(near[i]-d[i]).normalized()
            beam(s,'rib',d[i],d[i+1],1.102,.06 if short else .027,n)
            if not short:
                beam(s,'gusset',f[i],f[i+1],.047,.289,n)
                beam(s,'rib',h[i],h[i+1],.037,.207,n)
            if i%4==0:
                rod(links,'rib',d[i],near[i],.081,12)
                rod(links,'gusset',d[i],d[i].lerp(near[i],.087),.128,12)
                if (i//4+j)%3==0 and i<49:rod(links,'rib',d[i],near[i+4],.053,10)
        p=d[0]
        drum(links,'gusset',.297,-.09,.195,20,p,.012)
    pair(a,'plate-ribs',g,ribs=23)
    pair(b,'flanged-ribs',g,ribs=51)
    pair(links,'lateral-braces',g)

# Assembly: pool
def pool(root):
    g=node('north-pool',root)
    t=node('water-garden',g,display_layer='lake')
    p=node('shore-side',g,display_layer='embankment')
    # Separate translucent roof lanes keep the entrance visible through water.
    paint('gallery-water','59999a',.47,.086,.51)
    finishes['lake-water']=('709591',.647,.079)
    surface,deck,paths=skin(),skin(),skin()
    def ripple(x,y):
        return .0019*sin(2.52*x+4.445*y+.47*sin(3*x))+.0013*sin(1.39*x-3.45*y+.21*sin(5*y))
    # Ring mesh parameterised by X, with shorter rows towards each rounded side.
    for sign in [-1,1]:
        def limits(x):
            cr=max(0,abs(x)-(EDGE-CORNER))
            v=CORNER-sqrt(max(0,CORNER**2-cr**2))
            m=(BY*sqrt(max(0,1-(x/AX)**2)) if abs(x)<AX else 0)
            return (NORTH+v,-m) if sign<0 else (SOUTH-v,m)
        for l,r,center in ((-EDGE,-AX,False),(-AX,-12,False),(-12,12,True),
                           (12,AX,False),(AX,EDGE,False)):
            m=ceil((r-l)*2.1)
            xx=circle(l,r,m)
            if l==-AX or r==AX:
                xx=[AX*sin(t) for t in circle(asin(l/AX),asin(r/AX),m)]
            elif r==EDGE or l==-EDGE:
                offset=(EDGE-CORNER)*(1 if l>0 else -1)
                xx=[offset+CORNER*sin(t) for t in circle(asin(max(-1,(l-offset)/CORNER)),
                     asin(min(1,(r-offset)/CORNER)),m)]
            if sign>0:xx=xx[::-1]
            cs=[(x,*limits(x)) for x in xx]
            rows=[]
            for f in circle(0,1,135):
                row=[]
                for x,a,b in cs:
                    y=a+(b-a)*f
                    row.append((x,y,G+ripple(x,y)))
                rows.append(row)
            loft(paths if center else surface,'gallery-water' if center else 'lake-water',rows,False)
            if not center:
                loft(deck,'canal',[[(x,y,G-.405) for x,y,_ in row] for row in [rows[0],rows[-1]]],False,False)
                loft(deck,'green-grey',[[(x,y,G-d) for x,y,_ in rows[0][::-1]]
                     for d in (.53,.405)],False,False)
    finish(surface,'rippling-pool',t)
    finish(paths,'glass-lanes',t)
    finish(deck,'lake-bed',t)
    s=skin()
    margin(s,'green-grey',[(0,G+.095),(0,G-.6),(4.87,G-.6),(4.87,G+.088),(0,G+.095)])
    for a,b,c,d,k in ((0,.501,.199,.19,'cool-stone'),(.513,.703,.188,.175,'drain'),
                      (.715,1.133,.186,.18,'flashing'),(1.14,4.88,.176,.148,'ash2')):
        margin(s,k,[(a,G+.061),(b,G+.061),(b,G+d),(a,G+c),(a,G+.061)])
    for k in range(6):
        a=.513+k*.032
        margin(s,'steel',[(a,G+.189),(a+.012,G+.19)])
    finish(s,'granite-rim',p)
    # Catenary chain at the water's edge. A narrow slot separates the curb
    # from the outside paving, with joints coincident with the post bases.
    posts,guard,join=skin(),skin(),skin()
    turn(posts,'chrome',[(.094,0),(.094,.013),(.06,.03),(.027,.039),(.018,.486),
                         (.035,.50),(.034,.528),(.025,.55),(0,.557)],24)
    for k in range(6):
        u=k*tau/6
        drum(posts,'gasket',.006,.008,.019,6,(.076*cos(u),.076*sin(u),0))
    line=shore(.976)
    positions=[]
    for i,(x,y) in enumerate(line):
        if i%97%6:continue
        v=Vector((x,y,G+.186))
        if positions:
            prev=positions[-1]
            if (prev-v).length>5:
                for f in circle(0,1,round((v-prev).length/4.5))[1:-1]:positions.append(prev.lerp(v,f))
        positions.append(v)
    a,b=positions[-1],positions[0]
    for f in circle(0,1,round((b-a).length/4.5))[1:-1]:positions.append(a.lerp(b,f))
    orig=None
    for i,v in enumerate(positions):
        w=positions[i-1]
        if abs(v.x)<33 and v.y<NORTH+.12:continue
        if orig is None:orig=finish(posts,'pool-stanchion',p,v)
        else:repeat(orig,p,v)
        if abs(w.x)<33 and w.y<NORTH+.12:continue
        tube(guard,'steel',[w.lerp(v,f)+Vector((0,0,.499-.63*f*(1-f))) for f in circle(0,1,20)],.0082,6)
        n=(v-w).normalized()
        vec=Vector((n.y,-n.x,0))
        for f in circle(0,1,3)[:-1]:
            pt=w.lerp(v,f)
            beam(join,'stone-line',pt+vec*.18,pt+vec*3.89-Vector((0,0,.029)),.009,.006)
    finish(guard,'sagging-chain',p)
    finish(join,'stone-joints',p)

# Assembly: moat
def moat(root):
    p=node('perimeter-walk',root,display_layer='embankment')
    s=skin()
    sill=skin()
    loft(sill,'steel',[ellipse(A+w,B+w,G+h,704) for w,h in
             [(-.348,-.111),(0,-.111),(0,.037),(-.348,.037),(-.348,-.111)]],True,False)
    finish(sill,'elliptical-sill',p)
    # Retaining wall and narrow paved inspection channel around the envelope.
    for a,b,c,d in ((-.42,2.58,G-3.62,G-3.47),(.0,.08,G-3.48,G-.181),
                    (2.27,2.42,G-3.48,G-.069),(2.19,2.48,G-.102,G+.037),
                    (-.12,.101,G-.202,G-.039)):
        for side in [0,pi]:
            opening=asin(12.28/A)
            arc=circle(side+opening,side+pi-opening,288)
            loft(s,'granite-dark' if a<0 else 'ash1',
                 [[((A+x)*sin(t),-(B+x)*cos(t),z) for t in arc]
                  for x,z in [(a,c),(b,c),(b,d),(a,d),(a,c)]],False,False)
    for i in range(3):
        tube(s,'steel',ellipse(A+.06,B+.06,G-.105+.037*i,600)+[(0,-B-.06,G-.105+.037*i)],.017,8)
    for j in range(440):
        u=j*tau/440
        if abs(sin(u))<.115:continue
        beam(s,'drain',((A+.08)*sin(u),-(B+.08)*cos(u),G-3.46),
             ((A+2.28)*sin(u),-(B+2.28)*cos(u),G-3.46),.019)
    finish(s,'inspection-moat',p)

# Assembly: gallery
def gallery(root):
    g=node('submerged-passage',root,display_layer='passage')
    top=node('overhead-glass',g,display_layer='skylight')
    slab,roof,frame,rail=skin(),skin(),skin(),skin()
    paint('lagoon','60aaab',.19,.163,.358,.268)
    paint('glow','fff3cd',.17,.31,1,2.64)
    paint('frosted','ffefc8',.125,.29,.77,1.08)
    finishes['ceiling-beam']=('c5ccce',.37,.389)
    def unit(x1,y1,x2,y2,z,w=.055):
        beam(frame,'ceiling-beam',(x1,y1,z),(x2,y2,z),w,.057)
    for lo,hi,name,n in [(NORTH,-B,'north-gallery',22),(B,SOUTH,'south-gallery',9)]:
        slab=skin()
        half=(hi+lo)/2
        pitch=(hi-lo)/n
        box(slab,'stone-line',(0,half,.095),(24,hi-lo,.19))
        for i in range(12):
            x=(i-5.5)*2
            for j in range(n*2):
                y=lo+pitch*(j+.5)/2
                box(slab,'polished' if i not in (3,8) else 'ash3',(x,y,.206),
                    (1.994,pitch/2-.006,.035))
        finish(slab,name,g)
        for k in range(n+1):
            y=lo+k*pitch
            box(frame,'glass-rail',(0,y,G-.346),(24.36,.165,.375))
            box(frame,'ceiling-beam',(0,y,G-.691),(24.62,.203,.389),bevel=.013)
            box(frame,'anodised',(0,y,G-.89),(24.48,.31,.044),bevel=.005)
            for i in range(11):
                x=2*(i-5)
                dist=abs(x)
                z=G-1.85+.05*dist
                rod(frame,'steel',(x,y,G-.883),(x,y,z),.044,12)
                rod(frame,'chrome',(x,y,z+.135),(x,y,z-.055),.066,12)
                drum(frame,'gasket',.07,z-.067,z-.051,12,(x,y,0))
                if i<10:
                    rod(frame,'chrome',(x,y,z),(x+2,y,G-1.85+.05*abs(x+2)),.012,8)
                if k<n and (i%2==0):
                    rod(frame,'steel',(x,y,z),(x,y+pitch,G-.887),.019,8)
                    rod(frame,'steel',(x,y,G-.887),(x,y+pitch,z),.019,8)
        for k in range(n):
            y=lo+k*pitch
            for i in range(21):
                x=1.2*(i-10)
                box(frame,'steel',(x,y+.5*pitch,G-.547),(.16,pitch,.222))
                box(frame,'ceiling-beam',(x,y+.5*pitch,G-.646),(.21,pitch,.043))
                if i==20:continue
                for j in range(2):
                    y0=y+j*pitch/2
                    solid(roof,'lagoon',[(x,y0,G-.405),(x+1.2,y0,G-.405),
                          (x+1.2,y0+pitch/2,G-.405),(x,y0+pitch/2,G-.405)])
                unit(x,y+.5*pitch,x+1.2,y+.5*pitch,G-.464)
            for i in range(13):
                x=(i-6)*2
                box(frame,'brass-trim',(x,y+pitch/2,G-.31),(.092,pitch,.215))
        for sign in [-1,1]:
            for i in range((n+1)//2):
                y=lo+pitch*(i*2+1)
                x=sign*5.98
                drum(rail,'polished',.223,.2,.414,32,(x,y,0),.027)
                drum(rail,'chrome',.175,.398,G-.803,32,(x,y,0),.024)
                drum(rail,'frosted',.181,1.15,G-1.168,32,(x,y,0),.018)
                for z in [.445,.5,.553,1.151,G-1.174,G-.905]:
                    ring(rail,'steel',.185,z,.012,36,6,(x,y,0))
                for angle1 in circle(0,tau,8)[:-1]:
                    xx=x+.182*sin(angle1)
                    yy=y+.182*cos(angle1)
                    rod(rail,'chrome',(xx,yy,1.093),(xx,yy,G-1.13),.012,6)
                drum(rail,'opal',.281,G-1.03,G-.89,32,(x,y,0),.019)
            wall=skin()
            x=sign*12
            for j in range(n):
                y=lo+pitch*(j+.5)
                for h in range(7):
                    mat=['ash4','cool-stone','ash1','ash2'][(j+3*h)%4]
                    box(wall,mat,(x+sign*.102,y,.571+h*.994),(.205,pitch-.01,.981))
                if j%6==2:
                    box(wall,'gasket',(x-sign*.043,y,2.11),(.089,pitch*.967,3.79))
                    box(wall,'short-glass',(x-sign*.098,y,2.06),(.022,pitch*.907,3.69))
                    for dy in [0,pitch*.43,-pitch*.43]:
                        box(wall,'steel',(x-sign*.121,y+dy,2.06),(.089,.059,3.71))
                    box(wall,'glow',(x-sign*.152,y,4.022),(.138,pitch*.939,.042))
                    continue
                for t in range(27):
                    stream=[(j+13)*31+t*1009]
                    z=sample(stream,.741,5.038)
                    yy=y+pitch*sample(stream,-.44,.44)
                    r=sample(stream,.014,.104)*(.6+.4*sin(z*1.4)**2)
                    rod(wall,'green-grey',(x,yy,z),(x-sign*.018,yy,z),r,14)
                    rod(wall,'stone-line',(x-sign*.018,yy,z),(x-sign*.022,yy,z),r*.81,14)
            box(wall,'zinc',(x,half,.319),(.085,hi-lo,.151))
            finish(wall,'bubble-wall',g)
    finish(frame,'tension-canopy',top)
    finish(roof,'lagoon-roof',top)
    finish(rail,'lanterns',g)
    # Bronze doors sit below the starts of the two glass curtains.
    screen=skin()
    for y in [-B,B,NORTH+.143,SOUTH-.22]:
        box(screen,'bronze',(0,y,5.121),(24,.581,2.62))
        for i in range(10):
            x=(i-4.5)*2.4
            for sign in [-1,1]:
                box(screen,'short-glass',(x+sign*.573,y,1.966),(1.115,.073,3.513))
                for u in [.038,1.179]:
                    box(screen,'gold',(x+sign*u,y,2.015),(.066,.182,3.609),bevel=.01)
                for z in [.35,3.653]:
                    box(screen,'bronze',(x+sign*.572,y,z),(1.184,.14,.211))
                for v in [-.144,.144]:
                    rod(screen,'brass',(x+sign*.172,y+v,.973),(x+sign*.172,y+v,1.971),.022,12)
                    for z in [1.059,1.884]:
                        rod(screen,'brass',(x+sign*.172,y,z),(x+sign*.172,y+v,z),.021,8)
            for i1 in range(12):
                box(screen,'gold',(x-1.12+.2*i1,y-.311,5.134),(.099,.047,2.37))
        for k in range(4):
            box(screen,'glow',(0,y+(.61+k*1.176)*(1 if y<0 else -1),5.94),(23,.067,.078))
    finish(screen,'bronze-portals',g)

# Assembly: foyer
def foyer(root):
    g=node('foyer-and-auditoria',root,display_layer='halls')
    stone,hand,deck,drums=skin(),skin(),skin(),skin()
    paint('brass-veil','ba7f42',.624,.195,.746,.111)
    paint('hall-light','ffe3ac',.17,.26,1,1.937)
    paint('transparent-guard','9dbdc3',.43,.137,.396)
    finishes['olive-stone']=('916044',.14,.264)
    finishes['olive-light']=('a1785a',.15,.28)
    finishes['cloud']=('968a80',.163,.255)
    finishes['cloud-warm']=('9f9287',.13,.242)
    def well(a,z,off=0):
        return ((43.1+off)*sin(a),-53.7-(9.34+off)*cos(a),z)
    def lip(s,key,pr):
        loft(s,key,[[well(a,z,r) for a in circle(0,tau,384)[:-1]] for r,z in pr],True,False)
    # Exterior +Y and -Y galleries flank the central drums. Floor tiles are
    # set out between the oval balustrade and the elliptical outer edge.
    loft(stone,'green-grey',[ellipse(A-.19,B-.17,0),ellipse(A-.19,B-.17,.174)],True,False,True)
    for j in range(19):
        lip(stone,['olive-light','olive-stone'][j%2],[(j*.464-9.34,.214),(j*.464-8.89,.214)])
    lip(stone,'olive-light',[(0,.215),(1.27,.215)])
    lip(stone,'polished',[(0,G+.021),(0,G-.4)])
    # The large opening is off centre. Rays from the well intersect the
    # ellipsoid in plan. Preserve an inner ring at ground to collar the ramps.
    def boundary(a,z):
        x,y,h=well(a,z)
        y+=53.7
        l=(x/A)**2+(y/B)**2
        r=-53.7*y/B**2
        t=(-r+sqrt(r*r-l*((53.7/B)**2-1)))/l
        return (x*t,-53.7+y*t,z)
    def row(a,k):
        t=k/16
        v=Vector(well(a,G+.031))
        return v.lerp(Vector(boundary(a,G+.031)),t)
    for k in range(16):
        loft(deck,'cloud-warm' if k in (0,5,6,14) else 'cloud',
             [[row(a,v) for a in circle(0,tau,768)[:-1]] for v in [k+1,k]],True,False)
    for k in [0,1,3,8,12,16]:
        tube(deck,'brass-trim',[row(a,k)+Vector((0,0,.002)) for a in circle(0,tau,768)],.019,6)
    for i in range(156):
        a=tau*i/156
        o=Vector((0,0,.002))
        beam(deck,'stone-line',row(a,.0)+o,row(a,16)+o,.008)
        if abs(cos(a))<.11:continue
        rod(hand,'chrome',well(a,G+.033),well(a,G+1.151),.022)
    for a,b in [(-1.45,1.45),(pi-1.45,pi+1.45)]:
        for h,r in [(1.139,.053),(.994,.021),(.146,.041)]:
            tube(hand,'steel',[well(t,G+h) for t in circle(a,b,200)],r,12)
        loft(hand,'transparent-guard',[[well(t,G+h) for t in circle(a,b,200)]
             for h in (.145,1.113)],False)
    for i in range(9):
        h=G-.183-.317*i
        for a,b in [(-.84,.84),(pi-1.01,pi+1.01)]:
            tube(hand,'opal',[well(t,h,-.055) for t in circle(a,b,192)],.145,12)
            tube(hand,'hall-light',[well(t,h+.103,-.155) for t in circle(a,b,192)],.039,8)
    for i in [-1,1]:
        for j in range(2):
            y=-54.69+j*1.965
            def slope(t,dy=0,dz=0):return (i*(30.24+t*12.86),y+dy,.22+t*7.21+dz)
            beam(hand,'gasket',slope(.061,0,-.32),slope(1,0,-.32),1.673,.55)
            for q in range(43):
                o=Vector(slope((q+.5)/43))
                box(hand,'steel',o,(.298,1.317,.171))
                box(hand,'brass',o+Vector((-.132*i,0,.088)),(.021,1.317,.008))
                for d in range(8):
                    box(hand,'gasket',o+Vector((d*.032-.113,0,.089)),(.011,1.304,.005))
            for dy in [-.768,.768]:
                beam(hand,'steel',slope(0,dy),slope(1,dy),.174,.292)
                rod(hand,'carbon',slope(0,dy,1.03),slope(1,dy,1.03),.041,12)
                beam(hand,'transparent-guard',slope(0,dy,.584),slope(1,dy,.584),.028,.741)
    finish(stone,'olive-lower-floor',g)
    finish(deck,'marble-foyer',g)
    finish(hand,'oval-balustrade',g)
    # Bronze mesh of the opera house and the two smaller halls. Only volumes
    # seen from the public foyers, with balcony decks and layers of light.
    for dx,dy,w,d,h,key in [(0,3,34,39,30.96,'brass-veil'),(-62,6,21,29,19,'rib'),
                            (62,6,21,29,17.8,'walnut')]:
        def line(q,z):
            return [(Vector(p)+Vector((dx,dy,G))) for p in ellipse(w+q,d+q,z,216)]
        def wrap(s,k,shape):
            loft(s,k,[line(q,z) for q,z in shape],True,True)
        wrap(drums,'museum',[(-2.49,.01),(-2.49,h-.307)])
        wrap(drums,'gold' if dx==0 else 'anodised',[(0,.026),(0,1.187)])
        wrap(drums,key,[(0,.039),(0,h-.18)])
        count=6 if not dx else 4
        for j in range(count):
            z=j*h/count
            wrap(drums,'zinc',[(.05,z+.029),(.099,z+.081),(.099,z+.25),(0,z+.267)])
            wrap(drums,'bronze' if not dx else 'steel',[(.033,z+.526),(.033,z+.582)])
            wrap(drums,'polished',[(-2.55,z+.38),(0,z+.38),(0,z+.456),(-2.55,z+.456)])
            wrap(drums,'hall-light',[(-.66,z+.068),(-.66,z+.151)])
            for i in range(42):
                a=tau*i/42
                box(drums,'hall-light',(dx+(w-1.12)*sin(a),dy-(d-1.12)*cos(a),G+z+.067),(2.601,.096,.082),a)
        for i in range(216):
            a=tau*i/216
            x=dx+w*sin(a)
            y=dy-d*cos(a)
            box(drums,'bronze' if not dx else 'gutter',(x,y,G+h/2),
                (.094 if i%3==0 else .025,.151,h),a)
            for q in range(1,4):
                v=a+q*tau/864
                if not dx:rod(drums,'brass-trim',(w*sin(v),dy-d*cos(v),G+.236),(w*sin(v),dy-d*cos(v),G+h),.009,5)
        loft(drums,'museum',[line(.18,h-.412),line(.23,h)],True,False,True)
        if not dx:
            loft(drums,'zinc',[line(-6.5,h),line(-6.5,h+3.07)],True,False,True)
            for sign in [-1,1]:
                for j in range(6):
                    x=sign*(2.21+4.25*j)
                    y=dy-d*sqrt(1-(x/w)**2)
                    a=asin(x/w)*1.033
                    box(drums,'granite-dark',(x,y,G+2.048),(4.267,.401,4.06),a,bevel=.036)
                    box(drums,'hall-light',(x+.248*sin(a),y-.248*cos(a),G+3.56),(2.61,.103,.052),a)
    finish(drums,'auditorium-volumes',g)
    furniture=skin()
    pots=[]
    for i in [-1,1]:
        for k in range(4):
            x=i*(10+8.2*k)
            y=-66.1+.189*abs(x)
            for z in [(G+.043,.52),(G+.178,.638)]:
                drum(furniture,'granite-dark',z[1],z[0],z[0]+.191,32,(x,y,0),.021)
            pots.append((x,y,G+.317,2.76-.214*(k%3),k*.86,True))
        for k in range(9):
            for l in range(4):
                x=i*(46.5+k*.716)
                y=-26.65-1.09*l
                for u in [-.191,.191]:
                    for v in [-.194,.194]:
                        rod(furniture,'steel',(x+u,y+v,G+.032),(x+u*.93,y+v*.95,G+.451),.018,8)
                box(furniture,'short-glass',(x,y,G+.476),(.463,.474,.072),bevel=.026)
                box(furniture,'short-glass',(x,y-.217,G+.738),(.484,.068,.462),bevel=.026,tilt=.07)
    finish(furniture,'foyer-seating',g)
    grove(g,pots,2)

# Assembly: forecourt
def forecourt(root):
    base=node('lake-section',root,display_layer='embankment')
    s=skin()
    prism(s,'stone-line',shore(4.87),0,.107)
    def cut(key,profile):
        loft(s,key,[[(12.95,NORTH-d,z)]+[(x,y,z) for x,y in shore(d)]+[(-12.95,NORTH-d,z)]
                    for d,z in profile],False,False)
    cut('granite-dark',[(4.82,.024),(4.87,.113),(4.87,G-.587),(4.77,G-.58)])
    cut('ink',[(4.878,.261),(4.878,.467)])
    finish(s,'waterline-section',base)
    g=node('north-door',root,display_layer='entrance')
    y=NORTH-19.4
    f=skin()
    # Partial cut through the descending hall. Keep the walk from the
    # surface to the submerged gallery and close the sides of the section.
    rect(f,'granite-dark',-30,y-12.2,0,30,NORTH,.194)
    for sign in [-1,1]:
        box(f,'ash2',(sign*21.5,NORTH-8.84,3.78),(17,17.68,7.53))
        box(f,'flame',(sign*26.35,NORTH-8.82,G+2.177),(1.42,17.65,4.016),bevel=.018)
        box(f,'patina',(sign*13,NORTH-9,3.127),(.181,18,5.97))
        box(f,'ash3',(sign*20,NORTH-.239,4.085),(17,.28,6.628))
    box(f,'patina',(0,NORTH-.61,G+1.936),(52,1.187,4.287))
    rect(f,'granite-dark',-30,y-12.2,.194,30,y+1.2,G+.179)
    for j in range(12):
        for i in range(30):
            box(f,'ash'+str((i*j+3*i+7*j)%5),(-29+2*i,y-11.65+1.1*j,G+.193),
                (1.988,1.087,.044))
    for k in range(9):
        box(f,'brass',(0,y-6.86-k*.469,G+.22),(59.94,.155,.009))
    for k in range(3):
        box(f,'brass',(0,y-4.26-k*.469,G+.22),(59.94,.152,.009))
    box(f,'patina',(0,y+9.3,G+5.031),(59.95,20,.184))
    box(f,'zinc',(0,y+9.28,G+5.136),(59.92,20,.057))
    for k in range(81):
        x=(k-40)*.732
        box(f,'flashing',(x,y+9.28,G+5.18),(.036,19.76,.03))
    # Deep red head beam with board joints and a projecting gold inscription.
    box(f,'patina',(0,y-.44,G+4.311),(60,.519,1.991))
    for k in range(120):
        box(f,'flame',(-29.75+.5*k,y-.706,G+4.326),(.497,.142,1.962),bevel=.004)
    box(f,'brass-trim',(0,y-.729,G+3.313),(60,.168,.046))
    box(f,'ash1',(0,y-.651,G+5.361),(60,.297,.108))
    finish(f,'gate-and-paving',g)
    leaf=skin()
    paint('vestibule','425451',.429,.218,.784)
    for sign in [-1,1]:
        box(leaf,'vestibule',(sign*.569,0,1.74),(1.068,.079,3.04))
        for x in [.022,1.08]:
            box(leaf,'gasket',(x*sign,0,1.76),(.049,.169,3.08))
        for z in [.34,2.757,3.27]:
            box(leaf,'steel',(sign*.545,0,z),(1.087,.129,.062))
        for z in [1.03,1.82]:
            rod(leaf,'chrome',(sign*.133,0,z),(sign*.133,-.143,z),.021,10)
        rod(leaf,'steel',(sign*.133,-.143,.934),(sign*.133,-.143,1.926),.028,12)
    box(leaf,'gasket',(0,0,3.363),(2.193,.174,.188))
    original=finish(leaf,'vestibule-doors',g,(-24.2,y+.393,G))
    for k in range(-10,12):repeat(original,g,(2.2*k,y+.393,G))
    stairs=skin()
    for j in range(44):
        z=.2235+(G-.008)*(44-j)/44
        v=y+1.42+.348*j
        box(stairs,'cool-stone',(0,v,z-.114),(25.88,.348,.228))
        box(stairs,'gasket',(0,v+.159,z+.001),(25.85,.017,.006))
    box(stairs,'polished',(0,NORTH-1.31,.21),(26,2.62,.027))
    for x in [-12.05,-7.823,-5.726,-.96,.96,5.726,7.823,12.05]:
        def slope(t,dz=0):return (x,y+1.42+15.312*t,G+.215-(G-.008)*t+dz)
        beam(stairs,'steel',slope(0),slope(1),.141,.277)
        beam(stairs,'transparent-guard',slope(0,.589),slope(1,.589),.046,.829)
        rod(stairs,'gasket',slope(0,1.095),slope(1,1.095),.057,16)
        for i in range(12):
            rod(stairs,'chrome',slope(i/11),slope(i/11,1.102),.022,10)
    for x in [-9.8,9.8,-3.4,3.4]:
        for j in range(7):
            box(stairs,'hall-light',(x,NORTH-2-2.35*j,G+4.763),(1.91,.158,.123),bevel=.028)
    for j in range(13):
        box(stairs,'hall-light',(0,NORTH-1.22-j*1.14,G+4.846),(21.6,.075,.094))
    finish(stairs,'descending-stair',g)
    garden=skin()
    entries=[]
    for sign in [-1,1]:
        for x in [7.84,19.97]:
            for dy in [-4.65,-9.79]:
                xp,yp=x*sign,y+dy
                box(garden,'granite-dark',(xp,yp,G+.608),(2.203,3.762,.81),bevel=.167)
                box(garden,'ink',(xp,yp,G+.97),(2.278,3.838,.15),bevel=.072)
                box(garden,'green-grey',(xp,yp,G+1.046),(1.941,3.47,.021))
                turn(garden,'steel',[(.129,.72),(.129,1.17),(.071,1.47),(.061,4.312),(.15,4.37)],24,(xp,yp,G))
                oval(garden,'opal',(xp,yp,G+4.651),(.381,.381,.381),32,20)
                ring(garden,'steel',.382,G+4.651,.029,40,8,(xp,yp,0))
                for d in [-1,1]:
                    entries.append((xp+.214*d,yp+d,G+1.049,2.383+x*.038,sign*x*d*.212,False))
    finish(garden,'globe-lamps',g)
    # Compact deciduous trees with folded leaves. Linked varieties share
    # a topology while alternating azimuth and height across the forecourt.
    specimens={}
    for i,(x,y,z,h,az,_) in enumerate(entries):
        variant=i%3
        if variant not in specimens:
            plant=skin()
            rng=[403+variant*271]
            def branch(p,a,L,dz):
                return p+Vector((L*sin(a),-L*cos(a),dz))
            for j in range(5):
                a=2.4*j+variant
                lean=sample(rng,.054,.115)
                top=sample(rng,.731,.946)
                axis=[branch(Vector((0,0,t)),a+.42*t,lean*(.33+.71*t),0)
                      for t in circle(0,top,10)]
                taper(plant,'bark',axis,.0081,.0011,8)
                for q in range(8):
                    ang=2.4*q+j*.914
                    base=axis[3+q]
                    span=sample(rng,.049,.099)*(.71+.41*sin(q*pi/8))
                    end=branch(base,ang,span,sample(rng,.085,.195))
                    taper(plant,'cedar',[base,branch(base,ang,span*.57,.059),end],.0031,.0008,6)
                    for k in range(6):
                        theta=ang+2.4*k
                        p=base.lerp(end,sample(rng,.29,1))
                        b=branch(p,theta,sample(rng,.021,.057),sample(rng,.037,.091))
                        taper(plant,'bark',[p,b],.00134,.00049,5)
                        for w in range(12):
                            f=w/12
                            start=p.lerp(b,f)
                            u=theta+w*2.4
                            direction=Vector((cos(u),sin(u),sample(rng,-.58,.68)))
                            off=Vector((-sin(u),cos(u),.188))
                            length=sample(rng,.022,.046)
                            mid=start+direction*(length*.437)
                            tip=start+direction*length-Vector((0,0,length*.211))
                            key='foliage'+str(int(sample(rng,0,5.999)))
                            for d in [-1,1]:
                                wing=mid+off*(length*.2*d)+Vector((0,0,length*.076))
                                solid(plant,key,[start,mid,wing][::d])
                                solid(plant,key,[mid,tip,wing][::d])
            tree=finish(plant,'planter-tree',g,(x,y,z),az)
            tree.scale=(h,h,h)
            specimens[variant]=tree
        else:repeat(specimens[variant],g,(x,y,z),az,h)
    y=NORTH-19.4
    # Original spline lettering for the five characters at the north gate.
    strokes=[
      ['1119','1181 89 19','3363','3565','4347','2777','5666'],
      ['4142','1322 82 83','3464','5425','4556 58 49','5637 17','4526','6647 28','7365 88'],
      ['1463 84','5153 45 37 19','5477 89'],
      ['2126 19','2161 63 23','2565','4347','3739','3767 69 39','7376','9198 89 79'],
      ['1119','1131 24 36 26','4243','4292 93','6172','5484','4696','6667 58 49','7678 89 98']
    ]
    mark=skin()
    for j,lines in enumerate(strokes):
        for l in lines:
            coords=[int(c) for c in l if c!=' ']
            pts=[]
            for i in range(0,len(coords),2):
                x=2.191*(j-2)+.112*(coords[i]-5)+.009*(5-coords[i+1])
                z=G+4.328+.127*(5-coords[i+1])
                pts.append((x,y-.89,z))
            path=curve(pts,6)
            tube(mark,'brass',path,[.039+.029*sin(pi*i/(len(path)-1)) for i in range(len(path))],10)
            for b in [path[0],path[-1]]:oval(mark,'gold',b,(.041,.041,.041),8,6)
    finish(mark,'theatre-sign',g)

# Assembly: finishings
def finishings(root):
    masonry_surface('LakeGranite',{'ash0':.32,'ash1':.38,'ash2':.39,'ash3':.374,
        'ash4':.361,'polished':.109,'granite-dark':.347,'cool-stone':.314,
        'cloud':.392,'cloud-warm':.329,'olive-stone':.211,'olive-light':.219},'lime',4.71,512,157)
