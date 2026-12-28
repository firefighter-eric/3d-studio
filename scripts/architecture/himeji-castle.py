"""White Heron • Tenshu-kaku, Himeji. Original reconstruction in metres.

The Bizen-maru surface is z=0. The two great columns define centre X and
the ridge is parallel to X. The western basement, the Ha and Ro galleries
and the Inui tower occupy separate local grids. See the JSON for primary
dimensions, visual references and the boundary of the cut-away.
"""

finishes.update({
    "shiro":("f6f5f3",.01,.71),"shikkui":("f3f2f0",.009,.72),
    "sill":("f8f7f5",.02,.61),"purlin":("efece9",.01,.68),
    "sumi":("c4beb1",.03,.68),"mortar":("bdb9ae",.02,.79),
    "fukurin":("988e80",.12,.51),"kuro":("282629",.24,.46),
    "iron":("403436",.39,.55),"sasa":("3a322d",.06,.67),
    "yaki":("544639",.04,.72),"nuri":("712c24",.23,.36),
    "kin":("bc9753",.59,.34),"void":("131215",.02,.84),
    "gun":("634e46",.06,.73),"mune":("454958",.1,.48),
    "tomo":("353b46",.14,.48),"rice":("e0d6c1",.03,.76),
    "bizen":("bcab96",.006,.88),"jari":("92897a",.016,.83),
    "bed":("574d46",.021,.83),"crush":("786f5d",.01,.8),
    "ibushi":("696d76",.17,.41),"kawara":("575e6b",.14,.4),
    "blade":("424550",.16,.38),"maru":("858585",.19,.43),
})
ROCK=("9e8f7e","988577","b5a685","948e81","ac9072","928476","ae9b7c",
      "726e69","a69276","726559","847b70","c5b69b","b2a089")
for idx,c in enumerate(ROCK):
    finishes["granodiorite"+str(idx)]=(c,.016,.84)

# x, y, local rotation, wall width, depth, first plaster, roof ridge.
BIG=(0,0,0,25.8,20.,14.85,46.35)
WEST=(-25.79,-1.952,.023,8.65,7.62,13.01,26.491)
INUI=(-30.19,15.64,.121,9.84,9.74,13.74,28.733)
EAST=(6.10,24.93,.039,6.78,5.91,13.86,27.01)
KEEPS=(BIG,WEST,INUI,EAST)
# Centre line endpoints of the four enclosed links, width, plaster,
# lower eave, upper eave and crest. Last one spans the fifth water gate.
LINKS=(
    ((6.86,9.81),(6.85,22.26),5.96,13.86,17.5,20.33,23.03),
    ((-26.06,22.61),(2.66,24.76),5.9,13.76,17.45,20.28,23.12),
    ((-26.96,1.33),(-27.62,11.4),5.87,12.81,16.56,19.53,22.46),
    ((-21.88,-3.99),(-14.50,-3.99),4.06,11.57,14.32,17.02,19.65))

def place(x,y,az,u,v,z):
    return (x+u*cos(az)-v*sin(az),y+v*cos(az)+u*sin(az),z)

def route(i):
    (x,y),(u,v),d,lo,a,b,c=LINKS[i]
    return ((x+u)/2,(y+v)/2,atan2(v-y,u-x),hypot(v-y,u-x),d,lo,a,b,c)

def block(s,k,x,y,z,a,b,h,e=0):
    box(s,k,(x,y,z),(a,b,h),bevel=e)

def run(s,k,path,w,h):
    for a,b in zip(path,path[1:]): beam(s,k,a,b,w,h)

def off(path,dy,dz):
    return [(x,y+dy,z+dz) for x,y,z in path]

def tilecap(s,x,y,z,r=.094):
    rod(s,"tomo",(x,y-.088,z),(x,y+.032,z),r,12)
    rod(s,"ibushi",(x,y-.095,z),(x,y-.089,z),r*.79,10)
    rod(s,"mune",(x,y-.103,z),(x,y-.094,z),r*.55,8)

def kara(x,width,bump):
    # Karahafu, tangent to the eave and almost flat at its middle.
    t=min(1,abs(x)/width)
    return bump*(1-t**4)**2/(1+42*t**6)


def pan(s,A,B,Z,runout,rise,corner=.42,hip=1,wave=1,h=0,
        rafter=True,bracket=2,hip_end=False,heron=True):
    """One trapezoidal tiled field running in local +Y, starting at -B.
    Half width A, sloping hip setback hip per horizontal metre. Individual
    crown rolls, lime beds, lap edges, china ends, fasciae and exposed tails.
    The curved kara rises out of the same surface, rather than a second cap.
    """
    def lift(x,v=0):
        t=min(1,v/runout)
        return Z+rise*(.682*t+.318*t*t)+corner*max(0,1-(A-abs(x))/5.3)**2.78+kara(x,wave,h)*(1-t)**1.14
    def pt(x,v=0,u=0):
        return (x,v-B,lift(x,v)+u)
    n=max(8,round(A/.123))
    steps=max(4,ceil(runout/.238))
    # Closed southern fascia and soffit. Keep normals crisp at each return.
    for u,k,rev in ((0,"ibushi",1),(-.184,"sill",-1)):
        rows=[]
        for v in circle(0,runout,steps):
            a=A-hip*v
            rows.append([pt(x,v,u) for x in circle(-a,a,n)[::rev]])
        loft(s,k,rows,closed=False)
    for j in range(n):
        x=(2*j+1-n)*A/n
        l=runout if not hip else min(runout,(A-abs(x))/hip)
        m=max(1,ceil(l/.23))
        spine=[pt(x,v,.025) for v in circle(0,l,m)]
        # Raised plaster haunches under each graphite half-round.
        if heron:
            loft(s,"shikkui",[[ (u-.095,v,t-.017),(u-.061,v,t+.031),
                                 (u+.061,v,t+.031),(u+.095,v,t-.017)] for u,v,t in spine],False)
        key=("kawara","ibushi","kawara","mune","ibushi","kawara")[j%6]
        tube(s,key,off(spine,0,.034),.064,8)
        tilecap(s,x,-B,lift(x)+.052,.088)
        for i in range(1,m):
            u,v,t=spine[i]
            # Lap lip projects in front of the next tile.
            rod(s,key,(x,v-.037,t+.026),(x,v+.027,t+.057),.074,8)
        if rafter and abs(x)<A-.18:
            top=lift(x)-.188
            back=min(l+.086,3.42 if hip else 2.41)
            high=lift(x,min(back,runout))-.27
            beam(s,"purlin",(x,.013-B,top-.075),(x,back-B,high),.114,.145)
            if bracket and j%bracket==0 and abs(x)<A-2.88:
                low=lift(x)-.453
                a=min(1.18,back*.64)
                beam(s,"shikkui",(x,.57-B,low-.026),(x,back-B,low+.18),.181,.195)
                block(s,"sill",x,.712-B,low,.226,.26,.267)
                beam(s,"purlin",(x,a-B,low-.079),(x,back-B,low-.583),.151,.178)
    for v in circle(0,runout,steps)[1:-1]:
        a=A-hip*v
        path=[pt(x,v,.006) for x in circle(-a,a,n//3)]
        tube(s,"kawara",path,.016,6)
    path=[pt(x) for x in circle(-A,A,n)]
    for k,v,u,w,b in [("sill",.056,-.066,.13,.171),
                       ("purlin",.134,-.188,.19,.113),
                       ("shikkui",.003,-.134,.066,.069),
                       ("sill",.62,-.342,.184,.173)]:
        if not rafter and v>.4: continue
        run(s,k,off(path,v,u),w,b)
    if hip and hip_end:
        for d in (-1,1):
            edge=[pt(d*(A-hip*v),v,.177) for v in circle(0,runout,steps)]
            tube(s,"tomo",off(edge,0,-.094),.163,10)
            tube(s,"mune",edge,.141,12)
            tube(s,"tomo",off(edge,0,.127),.085,10)
            run(s,"shikkui",off(edge,0,-.551),.26,.245)
            x,y,z=edge[0]
            tilecap(s,x,y,z,.143)
            taper(s,"tomo",[(x,y,z),(x,y-.043,z+.216),(x,y-.128,z+.426)],.118,.028,10)

def crest(s,L,top,depth=.36):
    """Cut clay ridge bedding; the upper line passes through z=top."""
    for v,k,w,h in ((-.33,"mune",1,.23),(-.25,"ibushi",1.09,.061),
                     (-.158,"tomo",.99,.165),(-.125,"blade",1.02,.056)):
        block(s,k,0,0,top+v,2*L,w*depth,h,.012)
    n=max(5,round(2*L/.235))
    for i in range(n):
        x=-L+i*2*L/n
        rod(s,"blade",(x,0,top-.086),(x+2*L/n,0,top-.086),.086,12)
        rod(s,"tomo",(x,0,top-.086),(x+.03,0,top-.086),.092,10)
        if i%2:
            block(s,"sill",x,0,top-.204,.082,depth+.015,.071)
            block(s,"ibushi",x,0,top-.313,.067,depth+.018,.063)

def slice_roof(parent,name,lx,ly,top,r0,dh,corn=.37,waves=(),br=3):
    for i in range(4):
        a,b=(lx,ly) if not i%2 else (ly,lx)
        q,w=waves[i] if waves else (1.,0)
        s=skin()
        pan(s,a,b,top,r0,dh,corn,wave=q,h=w,bracket=br,hip_end=(i%2==0))
        finish(s,name+"-SENW"[i+1],parent,origin,i*pi/2)

def hipgable(parent,name,L,B,Z,r,t,H,c=.32,wave=1,h=0):
    # Irimoya end. Half-hip, two upper steep fields, then built-up ridge.
    slice_roof(parent,name,L,B,Z,r,t,c,((wave,h),(1,0))*2)
    s=skin()
    pan(s,L-r+.05,B-r+.04,Z+t-.035,B-r+.04,H-.327-Z-t,c*.52,
        hip=0,rafter=False)
    pair=finish(s,name+"-upper-slope",parent)
    repeat(pair,parent,az=pi)
    s=skin()
    crest(s,L-r+.1,H)
    finish(s,name+"-tiled-ridge",parent)


def light(s,x,y,z,w,h,n=0,style="white"):
    # The reveal sits proud of the backing and behind the projecting heads.
    # x is the mid-point. z is the sill. -Y faces the viewer.
    dark=style in ("kuro","gate","wood")
    m="yaki" if dark else "shiro"
    b=min(.11,w*.138)
    block(s,"void",x,y-.021,z+h/2,w,.051,h)
    for j in (-1,1):
        block(s,m,x+j*(w/2+.018),y-.058,z+h/2,b,.166,h+.072,.007)
        block(s,"sumi" if not dark else "sasa",x+j*(w/2-.029),y-.044,z+h/2,.022,.107,h)
    block(s,m,x,y-.04,z+h+.051,w+.138,.146,.123,.009)
    block(s,"sill" if not dark else "sasa",x,y-.07,z-.051,w+.155,.221,.114,.012)
    step=w/(n+1)
    for j in range(n):
        xx=x-w*.5+(j+1)*step
        block(s,"iron" if style=="lattice" else m,xx,y-.09,z+h/2,.043 if style=="lattice" else min(step*.48,.131),.117,h+.012,.006)
    if style=="lattice":
        block(s,"sumi",x,y-.044,z+h/2,w-.03,.02,h-.03)
    if style=="white" and n>3:
        block(s,"shikkui",x,y-.108,z+h/2,.164,.176,h+.053)
    if dark or style=="lattice":
        for i in range(1,4):
            block(s,"iron",x,y-.078,z+h*i/4,w,.086,.039)
    if style=="shutter":
        for j in (-1,1):
            block(s,"shikkui",x+j*w*.389,y-.137,z+h/2,w*.222,.155,h,.01)
            block(s,"sill",x+j*w*.298,y-.22,z+h/2,.039,.028,h)
            for a in (.12,.874):
                block(s,"iron",x+j*w*.477,y-.235,z+a*h,w*.071,.034,.033)

def sama(s,x,y,z,d=.226,opened=False):
    block(s,"sumi",x,y-.031,z,d+.064,.088,d+.06)
    block(s,"void" if opened else "shikkui",x,y-.071,z+.005,d,.051,d)
    block(s,"shiro",x,y-.068,z+.51*d,d+.054,.093,.021)

def sho_body(s,x,y,a,b,z,H):
    block(s,"shiro",x,y,(z+H)/2,a,b,H-z,.043)
    block(s,"shikkui",x,y,z+.082,a+.048,b+.048,.169,.009)


# Assembly: main_eaves
def main_eaves(root):
    # Keep a separate, deeper return on the west side over the stair bay.
    tier=node("daitenshu-lower-roofs",root,(-.96,0,0))
    slice_roof(tier,"first-tier",16.36,13.29,18.52,3.58,1.49,.43,
               ((1,0),(6.17,1.25),(1,0),(1,0)),3)
    slice_roof(root,"second-tier",14.98,13.14,22.71,5.48,2.67,.44,
               ((7.43,1.54),(1,0),(1,0),(1,0)),3)
    slice_roof(root,"third-tier",13.26,10.49,28.03,4.84,2.69,.45)
    slice_roof(root,"fourth-tier",11.44,8.78,33.43,5.19,2.87,.43,
               ((1,0),(4.83,1.22),(1,0),(4.83,1.22)))
    hipgable(root,"fifth-tier",8.74,6.83,40.23,2.44,1.45,46.35,.54,4.11,1.12)

# Assembly: subsidiary_roofs
def subsidiary_roofs(root):
    for i,(keep,lx,ly,a,b,rise,sx,sy,z,hip,dh) in enumerate((
        (WEST,6.2,5.68,16.708,19.341,2.54,4.78,4.11,23.96,1.57,.662),
        (INUI,6.62,6.63,17.022,19.694,2.51,4.84,4.77,25.38,1.597,.854),
        (EAST,5.03,4.56,17.26,20.06,2.71,4.67,4.18,23.96,1.65,.78))):
        x,y,az,w,d,lo,top=keep
        tower=node(("Nishi","Inui","Higashi")[i]+"-roofs",root,(x,y,0),az)
        wave=((1,0),(1,0),(1,0),(3.94,.86)) if i==1 else ()
        slice_roof(tower,"sho-ichi",lx,ly,a,1.96,.92,.319,wave)
        slice_roof(tower,"sho-ni",lx-.16,ly-.12,b,3.24,rise,.39,
                   ((4.09,1.11),(1,0),(1,0),(1,0)) if i==0 else ((1,0),(1,0),(4.27,1.11),(1,0)) if i==1 else ())
        peak=node("orthogonal-upper-frame",tower,origin,pi/2 if i==1 else 0)
        hipgable(peak,"sho-san",sx,sy,z,hip,dh,top,.31)
    for i,key in enumerate(("I","Ro","Ha","Ni")):
        x,y,az,w,d,lo,a,b,c=route(i)
        # Ni and I present pitched fields toward their landings.
        t=node("watari-"+key,root,(x,y,0),az)
        for j in range(2):
            s=skin()
            wave=3.43 if i==1 and j else 1.
            h=.95 if wave>1 else 0.
            pan(s,w/2+.29,d/2+1.48,a,1.76,.889,0,0,bracket=3)
            pan(s,w/2+.28,d/2+1.72,b,d/2+1.72,c-b-.316,0,0,wave,h,bracket=3)
            finish(s,key+"-gawara",t,origin,pi*j)
        s=skin()
        crest(s,w/2+.203,c,.291)
        finish(s,key+"-crest",t)

# Assembly: gables
def gables(root):
    def hafu(parent,label,x,y,az,w,z,H,depth,grille=3,fill=True,adapt=False):
        t=node(label,parent,(x,y,0),az)
        s=skin()
        rise=H-z
        if not adapt:
            # Two tiled flanks die into the upper wall of the next tier.
            pan(s,depth/2,w,z,w,rise-.255,0,0,rafter=False,heron=True)
            p=finish(s,"barge-slope",t,(0,depth/2,0),pi/2)
            repeat(p,t,(0,depth/2,0),-pi/2)
            s=skin()
            crest(s,depth/2,H,.255)
            finish(s,"chidori-ridge",t,(0,depth/2,0),pi/2)
            s=skin()
        def arc(u):
            a=1-abs(u)/w
            return z+(rise-.255)*(.73*a+.27*a*a)
        e=min(.36,rise*.109)
        y0=min(.8,depth*.58)
        if fill:
            end=depth-.04
            steps=26
            for i in range(-steps,steps):
                a,b=i*w/steps,(i+1)*w/steps
                loft(s,"shiro",[
                    [(u,y0,z-.1),(u,end,z-.1),(u,end,arc(u)+.032),(u,y0,arc(u)+.032)]
                    for u in (a,b)],smooth=False,caps=True)
            for j in (-1,1):
                block(s,"sill",j*w*.63,y0,z+rise*.097,w*.092,.063,.11)
            if grille:
                step=min(.324,w*.068)
                height=min(.977,rise*.166)
                sill=z+rise*(.324 if label=="inui-chidori" else .221)
                for m in (-1,1):
                    for l in range(grille):
                        u=m*(l+1)*step
                        block(s,"void",u,y0-.019,sill,step*.62,.045,height)
                        block(s,"purlin",u-.012,y0-.052,sill,step*.14,.092,height+.02)
                block(s,"sill",0,y0-.045,sill-height/2-.066,
                      (grille+1)*step*2+.09,.093,.121,.017)
        # Plastered gable boards and small suspended, pierced gegyo.
        for sign in (-1,1):
            path=[(sign*u,0,arc(u)) for u in circle(0,w,32)]
            for dy,dz,k,u,b in ((.085,-e*.45,"sill",.185,e),
                                (.085,-e*1.17,"shikkui",.166,e*.65),
                                (-.028,-e*1.12,"shiro",.06,e*.283),
                                (.069,-.017,"mune",.21,.088)):
                run(s,k,off(path,dy,dz),u,b)
            tube(s,"tomo",off(path,-.03,.077),.071,10)
            for u in circle(0,w,ceil(w/.232))[1:]:
                tilecap(s,u*sign,.035,arc(u)+.023,.092)
        if fill:
            zh=H-.28-e*1.13
            for sign in (-1,1):
                for j in range(3):
                    cord=[]
                    for a in circle(-.2,pi*2.25,24):
                        r=e*(.66-a*.061)
                        cord.append((sign*e*(1.29-j*.37)+r*cos(a)*sign,.061+j*.16,zh-e*(1.54-j*.41)+r*sin(a)))
                    tube(s,"shiro",cord,.044,8)
                beam(s,"sill",(sign*.24,.03,zh),(sign*e*1.93,.04,zh-e*1.07),e*.45,e*.51)
            oval(s,"sill",(0,.05,zh-e*.74),(e*.933,.114,e*1.48),20,8)
            for i in range(6):
                p=i*pi/3
                oval(s,"shiro",(e*.42*cos(p),-.052,zh-e*.89+e*.42*sin(p)),(.07,.047,.073),12,6)
            rod(s,"mortar",(0,-.108,zh-e*.88),(0,.011,zh-e*.88),.053)
            block(s,"shiro",0,.12,zh-e*1.55,e*.4,.117,e*1.21,.022)
        finish(s,"gegyo-and-hafu",t)
    for i in (0,2):
        d=i-1
        for x in (-6.64,6.64):
            hafu(root,"twin-chidori",x,10.53*d,i*pi/2,5.13,28.44,31.85,4.98,3)
        hafu(root,"small-chidori",0,8.81*d,i*pi/2,4.54,33.78,36.75,4.65,0 if i==0 else 3)
    for d in (-1,1):
        hafu(root,"large-chidori",d*14.58,0,d*pi/2,10.36,23.51,31.84,6.21,6)
        hafu(root,"irimoya-gable",d*6.35,0,d*pi/2,4.44,41.69,46.288,1.11,3,True,True)
    hafu(root,"west-stair-bay",-17.31,-6.06,-pi/2,5.24,18.87,22.05,4.85,4)
    for i,(x,y,a,w,d,lo,top) in enumerate(KEEPS[1:]):
        t=node("sho-hafu",root,(x,y,0),a)
        for j in (-1,1):
            hw=(2.57,3.213,2.565)[i]
            p=node("gable-datum",t,origin,pi/2 if i==1 else 0)
            hafu(p,"sho-gable",j*(3.25,3.245,3.05)[i],0,j*pi/2,hw,top-(1.87,2.51,2.27)[i],
                 top-.05,.91,0,True,True)
            if i==1:
                hafu(t,"inui-chidori",j*5.879,0,j*pi/2,5.62,20.064,23.529,3.37,3)
            if i==0:
                hafu(t,"nishi-chidori",j*6.04,0,j*pi/2,4.86,19.73,22.71,3.31,3)
            if i==2 and j<0:
                hafu(t,"higashi-chidori",j*4.89,0,j*pi/2,3.85,20.42,22.89,2.54,0)
                hafu(t,"north-chidori",0,4.49,pi,4.166,20.47,22.89,2.7,3)

# Assembly: plaster
def plaster(root):
    s=skin()
    # Dimensions refer to the structural grid. The west staircase is outside
    # that grid. East is a 0.68 m taper between its two end columns.
    def lower(z,h,first):
        x=-14.89 if first else -13.06
        profile=[(x,-10.1),(12.58,-10.1),(13.26,10.1),(-13.06,10.1),
                 (-13.06,1.94),(x,1.94)] if first else [
                 (x,-10.1),(12.58,-10.1),(13.26,10.1),(-13.06,10.1)]
        prism(s,"shiro" if first else "shikkui",profile,z,h)
    lower(14.85,19.38,True)
    lower(19.13,23.31,False)
    sho_body(s,0,0,21.98,15.98,23.61,29.04)
    sho_body(s,0,0,17.98,11.98,29.38,34.47)
    sho_body(s,0,0,12.98,9.18,34.67,41.33)
    # Window banks under the large flowing bargeboards face south and east.
    block(s,"shiro",0,-10.31,21.39,9.935,.576,3.94,.024)
    block(s,"shiro",13.13,0,16.83,.872,8.16,3.967,.024)
    # The exposed undercroft to the inner court.
    block(s,"shikkui",-1.44,3.18,12.74,23.18,13.54,4.48)
    finish(s,"daitenshu-plastered-storeys",root)
    for d in range(4):
        s=skin()
        if d%2==0:
            south=d==0
            for x in ([-10.55,-6.84,-3.02,.81,4.61,8.36] if south else [-10,-6,-2,2,6,10]):
                light(s,x,-10.1,15.98,1.71,1.347,6)
                sama(s,x-1.43,-10.1,16.126)
                sama(s,x,-10.1,15.445,.21)
            if south:
                light(s,0,-10.598,19.84,9.54,2.712,30)
                block(s,"shiro",0,-10.769,21.211,9.73,.14,.169,.007)
                for x in [-10.56,-6.71,6.62,10.56]:
                    light(s,x,-10.1,19.95,1.717,1.39,6)
                for x in (-1.52,-.57,.57,1.52):
                    light(s,x,-10.49,22.88,.69,.553,2)
                for x in (-8.5,8.3):
                    for j in (-1,1): light(s,x+j*.47,-10.1,17.88,.7,.302,0)
            else:
                for x in [-10,-6,-2,2,6,10]:
                    light(s,x,-10.1,19.99,1.68,1.39,5)
                    sama(s,x+1.43,-10.1,20.32)
                for x in (-2.81,.22,3.16,6.09,9.04):
                    light(s,x,-9.945,11.72,2.66,1.41,10,"kuro")
            for x in (-8.82,-4.77,4.77,8.82):
                light(s,x,-7.99,25.13,1.72,1.28,6,"shutter" if abs(x)<5 else "white")
                sama(s,x-1.42,-7.99,25.47)
            light(s,0,-7.99,26.58,1.53,.702,5)
            for a in (-1,1):
                light(s,a*2.81,-5.99,30.75,1.705,1.2,6)
                for j in (0,1): light(s,-1+a*.55,-5.99,32.281+.234*j,.611,.144,0)
                for x in (1.32,4.2,6.6): sama(s,a*x,-5.99,30.47)
            for x in (-4.46,-2.69,-.92,.85,2.62):
                light(s,x+.5,-4.59,36.99,.738,1.448,0)
            block(s,"kuro",-.17,-4.69,36.946,8.6,.18,.067)
            block(s,"sill",0,-4.61,38.48,12.97,.105,.111)
            for x in (-5.63,-3.05,0,3.03,5.56):
                block(s,"shikkui",x,-4.61,39.07,.144,.112,1.18)
        else:
            east=d==1
            for x in (-7.82,-3.92,0,3.92,7.82):
                if east and abs(x)<4.2: continue
                if not east and x>1.15: continue
                light(s,x,-12.92 if east else -13.06,15.99,1.68,1.44,6)
            for x in (-7.82,-3.92,0,3.92,7.82):
                light(s,x,-12.92 if east else -13.06,20.05,1.678,1.282,6)
                sama(s,x-1.46,-12.92 if east else -13.06,20.18)
            if east:
                light(s,0,-13.565,16.21,7.94,1.764,29)
                for x in (-2.37,0,2.37):
                    sama(s,x,-13.565,15.46,.224,True)
            else:
                light(s,6.87,-14.89,16,1.66,1.3,6)
                for x in (-6.99,-4.64,-2.29):
                    light(s,x,-13.03,11.62,2.05,1.66,7,"wood")
            for x in (-5.33,5.33): light(s,x,-10.99,26.12,1.45,1.05,4)
            for x in (-3.93,-1.475,1.475,3.93): light(s,x,-8.99,30.7,1.311,1.261,5)
            light(s,0,-8.99,33.13,1.78,.932,5)
            for j in range(3): light(s,(j-1)*1.694,-6.49,37,.807,1.412,0)
            block(s,"kuro",0,-6.59,36.96,4.61,.175,.078)
            block(s,"sill",0,-6.53,38.5,9.15,.097,.079)
        # Rotate the complete east bank about the centre of the storey.
        if d==1:
            for i,(x,y,z) in enumerate(s["v"]):
                if z<22.62 and -13.32<y< -12.6:
                    s["v"][i]=(x,y-.68*x/20.2,z)
        finish(s,"keep-windows-"+str(d),root,origin,d*pi/2)

# Assembly: small_towers
def small_towers(root):
    def katomado(s,x,y,z,w,h,lattice):
        # Cusped fire-window head. A thin ochre bead follows the lacquer.
        p=[(.48,0),(.432,.61),(.48,.635),(.48,.691),(.41,.757),
           (.353,.759),(.32,.818),(.21,.85),(.09,.91),(0,1)]
        points=[(-a,b) for a,b in p]+list(reversed(p[:-1]))
        q=[(x+w*a,y-.04,z+h*b) for a,b in points]
        solid(s,"void",q[::-1])
        if not lattice:
            block(s,"sasa",x,y-.066,z+.416*h,.715*w,.041,h*.783)
            block(s,"void",x,y-.091,z+.417*h,.617*w,.021,h*.721)
        for u in range(-3,4) if lattice else ():
            j=u*.118
            ht=.824-.25*abs(j)
            block(s,"sumi",x+j*w,y-.068,z+h*ht*.5,.059,.097,h*ht)
        tube(s,"kuro",off(q,-.062,0),.078,8)
        tube(s,"kin",off(q,-.139,0),.024,8)
        block(s,"kuro",x,y-.121,z-.02,w+.152,.193,.126,.015)
        block(s,"kin",x,y-.213,z+.029,w+.169,.032,.044)
        for a,b in p[1:-1:2]:
            for j in (-1,1):
                oval(s,"kin",(x+j*w*a,y-.181,z+h*b),(.043,.025,.045),10,6)
    for i,(x,y,az,w,d,lo,top) in enumerate(KEEPS[1:]):
        t=node(("west-keep","northwest-keep","east-keep")[i],root,(x,y,0),az)
        bw,bd,first,second,z3,z4,high=(
            (5.98,4.78,16.708,19.341,20.045,21.392,24.565),
            (5.89,5.86,17.022,19.694,20.35,23.247,26.092),
            (5.81,5.31,17.26,20.06,20.52,21.57,24.43))[i]
        s=skin()
        sho_body(s,0,0,w,d,lo,(20.144,20.485,20.985)[i])
        sho_body(s,0,0,bw,bd,z3,high)
        finish(s,"plaster-return",t)
        for j in range(4):
            s=skin()
            v=.5*(w if j%2 else d)
            a=.5*(d if j%2 else w)
            n=.5*(bw if j%2 else bd)
            interior=(i==1 and j==1 or i==0 and j==1 or i==2 and j==3)
            outside_grid=not interior and j!=3
            for p in (-1,1):
                u=p*a*(.44 if i==1 and j==3 else .271)
                light(s,u,-v,lo+.95,.796,1.071,3,"lattice" if outside_grid else "wood")
                sama(s,u+p*.952,-v,lo+1.14)
                u=p*a*.457 if not interior else p*.721
                light(s,u,-v,first+.77,.926,1.076,3,"wood" if interior else "white")
                if (j==0 and i!=2) or (j==3 and i==1):
                    katomado(s,p*1.286,-n,z4,.932,1.133 if i==0 else 1.267,i==0)
                elif i==2 or j==1 or j==3:
                    light(s,p*.83,-n,z4+.16,1.2,.942,5 if not interior else 1,"kuro")
                else:
                    sama(s,p*1.06,-n,z4+.31,.267)
                if i!=2 and j==3:
                    sama(s,p*(a-.26),-v,first+.923)
            if i==0 and j==0:
                light(s,0,-v,17.502,1.01,.986,4)
                light(s,0,-v,19.86,1.36,.43,5)
                light(s,0,-n,22.918,.684,.336,0)
            finish(s,"sho-windows",t,origin,j*pi/2)

# Assembly: shachihoko
def shachihoko(root):
    # One 1.90 m east shachi. The mouth and rising tail turn toward the
    # opposite finial. Coursed scales are staggered around the curved body.
    s=skin()
    ways=[(.28,.09,.19,.11),(.10,.23,.294,.267),(-.053,.38,.29,.34),
          (-.189,.63,.285,.34),(-.257,.918,.24,.314),(-.229,1.169,.183,.244),
          (-.119,1.30,.142,.195),(-.021,1.408,.096,.124)]
    body=curve(ways,6)
    def sample_scale(j,a,r):
        x,z,B,A=body[j]
        return (x+r*A*sin(a),-r*B*cos(a),z)
    loft(s,"mune",[[sample_scale(j,tau*i/34,1) for i in range(34)]
                   for j in range(len(body))],caps=True)
    for j in range(3,len(body)-3,3):
        for i in range(19):
            mid=(i+.5*(j%2))*tau/19
            rows=[]
            for a in circle(-.173,.173,9):
                dz=.012-.068*(a/.173)**2
                rows.append([(u,v,w+dz+t) for k,t in ((.984,.016),(1.035,0),(1.016,-.016))
                             for u,v,w in (sample_scale(j,mid+a,k),)])
            loft(s,"blade",rows,caps=True)
    # Broad, split fan. The six parallel ribs turn up as the tail flares.
    top=[(-.205,1.24),(-.09,1.455),(.16,1.621),(.414,1.717),(.638,1.879)]
    tip=[(-.104,1.118),(.074,1.257),(.301,1.292),(.517,1.202),(.561,1.016)]
    rays=[]
    for i in range(9):
        f=i/8
        p=curve([(u*(1-f)+x*f+(.143*sin(f*pi*1.82) if j==4 else 0),
                  v*(1-f)+z*f+(.114*sin(f*pi*1.92) if j==4 else 0))
                 for j,((u,v),(x,z)) in enumerate(zip(top,tip))],7)
        rays.append(p)
        taper(s,"mune" if i%2 else "blade",[(x,0,z) for x,z in p],.062,.017,10)
    for d in (-1,1):
        loft(s,"mune",[[(x,d*(.051-.04*j/(len(p)-1)),z)
             for j,(x,z) in enumerate(p)] for p in rays[::d]],False)
        for i in (range(1,12) if d<0 else ()):
            x,y,z=sample_scale(i*3+2,pi/2,1)
            taper(s,"blade",[(x-.062,0,z-.035),(x,0,z+.01),(x+.061,0,z+.094)],.061,.007,8)
        for sx,sz,r in ((-.127,.696,1.1),(-.272,1.19,.859),(.07,.205,.796)):
            depth=.276 if sz<.85 else .2
            path=[]
            for j in range(5):
                f=j/4
                points=[(.005,.02),(-.025,.074-.134*f),(-.16,.128-.221*f),
                        (-.327,.175-.239*f),(-.48+.109*sin(f*3.78),.417-.491*f)]
                row=[(sx+u*r,d*(depth+.062+.114*abs(u)),sz+v*r) for u,v in curve(points,4)]
                taper(s,"mune" if j%2 else "blade",row,.048,.012)
                path.append(row)
            loft(s,"mune",path[::d],False)
            oval(s,"kawara",(sx,d*depth,sz),(.113,.116,.128),18,10)
        # Raised whiskers, cheek spirals, nostril and hooded eyes.
        for x,y,z,a,b in ((.141,.265,.315,.111,.094),(.067,.286,.551,.083,.133),
                          (.194,.229,.148,.136,.078),(.472,.163,.204,.063,.053)):
            p=[(x+a*cos(t),d*y,z+b*sin(t)) for t in circle(0,tau,28)]
            tube(s,"ibushi",p,.029,8)
            oval(s,"tomo",(x,y*d,z),(a,.046,b),20,11)
        oval(s,"kuro",(.08,.339*d,.541),(.056,.019,.079))
        tube(s,"blade",curve([(-.10,.232*d,.504),(.064,.308*d,.565),(.174,.229*d,.422),(.24,.199*d,.311)]),.04,8)
        oval(s,"maru",(.148,.31*d,.318),(.055,.025,.05),18,9)
        oval(s,"kuro",(.165,.333*d,.318),(.024,.012,.026),16,8)
        for j in range(3):
            taper(s,"blade",[(.157+j*.116,.14*d,.259),
                (.125+j*.132,.156*d,.322),(.069+j*.124,.139*d,.422)],.065,.008)
        for j in range(6):
            x=.181+.061*j
            taper(s,"ibushi",[(x,.14*d,.142),(x+.021,.122*d,.046+.013*j)],.033,.006)
        tube(s,"kawara",curve([(.17,.209*d,.23),(.32,.202*d,.17),(.57,.168*d,.208),
             (.616,.078*d,.31),(.571,.037*d,.36)],6),.052,9)
    oval(s,"blade",(.286,0,.23),(.319,.177,.082),32,13)
    oval(s,"kuro",(.291,0,.151),(.263,.144,.064),32,13)
    oval(s,"mune",(.26,0,.087),(.314,.185,.061),32,13)
    oval(s,"mune",(.552,0,.294),(.089,.116,.127),21,9)
    block(s,"tomo",.016,0,.043,.871,.448,.082,.02)
    # Normalize the sculpted clay (including the curved tip) to 1.90 m.
    z0=min(pt[2] for pt in s["v"])
    height=max(pt[2] for pt in s["v"])-z0
    s["v"]=[(u,v,1.9*(h-z0)/height) for u,v,h in s["v"]]
    a=finish(s,"east-shachi",root,(6.31,0,46.162),pi)
    repeat(a,root,(-6.31,0,46.162),name="west-shachi")
    for d in (-1,1):
        repeat(a,root,(d*14.31,0,31.877),pi*(d>0),.727,"great-chidori-shachi")
        if d<0: repeat(a,root,(-16.86,-6.06,21.936),0,.457,"west-stair-shachi")
        for i,(x,y,az,w,b,lo,top) in enumerate(KEEPS[1:]):
            a0=az+(pi/2 if i==1 else 0)
            repeat(a,root,place(x,y,a0,d*(3.13,3.245,3.01)[i],0,top-.084),
                   pi*(d>0)+a0,.459,"sho-shachi")
    # Ridge end blocks, fan-shaped folds and three-cloud tomoe crest.
    s=skin()
    block(s,"tomo",0,0,0,.474,.391,.293,.06)
    oval(s,"blade",(0,-.111,.163),(.235,.143,.224))
    oval(s,"mune",(0,-.199,.217),(.186,.13,.201))
    for i in range(3):
        a=i*tau/3
        taper(s,"kawara",[(.084*cos(a+t),-.302,.208+.084*sin(a+t))
                       for t in circle(0,pi*.7,10)],.053,.008,8)
    for d in (-1,1):
        tube(s,"blade",curve([(0,-.061,.246),(.165*d,-.145,.201),
                               (.245*d,-.158,.043),(.32*d,-.217,.016)],4),.074,8)
        tube(s,"mune",[(d*.035,-.017,.22),(.104*d,-.016,.416),(.035*d,-.02,.589)],.039)
    badge=finish(s,"onigawara",root,(0,-8.75,36.74),0)
    for i in (0,1,2,3):
        a=i*pi/2
        marks=[(0,8.73,36.74),(0,6.82,41.28),(-6.64,10.45,31.85),(6.64,10.45,31.85),
               (-5.46,6.81,40.52),(5.46,6.81,40.52)] if not i%2 else [
               (0,8.73,34.51),(0,14.49,31.78),(0,6.35,46.031)]
        if i==0: marks=marks[1:]+[(0,13.12,24.25),(-12.01,13.06,22.93),(12.01,13.06,22.93)]
        if i==1: marks.append((0,15.32,19.801))
        for u,v,z in marks:
            if i%2:
                v=11.43 if v==8.73 else v
            repeat(badge,root,place(0,0,a,u,-v,z),a)
    for i,(x,y,az,w,b,lo,top) in enumerate(KEEPS[1:]):
        if i==2:
            repeat(badge,root,place(x,y,az,0,4.46,22.86),az+pi,.69)
        for j in (-1,1):
            if i==2 and j==1: continue
            repeat(badge,root,place(x,y,az,j*(6.04,5.86,4.88)[i],0,(22.711,23.529,22.895)[i]),
                   az+pi/2*j,.75)

# Assembly: oriels
def oriels(root):
    s=skin()
    for k,(x,y,z,d) in enumerate(((0,-12.99,22.71,1.54),(0,-6.67,40.23,1.12))):
        w=(7.43,4.11)[k]
        for i in range(2):
            if i and k==0: continue
            s=skin()
            for j in range(-22,22):
                a=j*w/22
                b=(j+1)*w/22
                loft(s,"shikkui",[[(u,y+.857,z-.31),(u,y+2.66,z-.31),
                     (u,y+2.66,z+kara(u,w,d)*.312+.34),
                     (u,y+.857,z+kara(u,w,d)*.66+.11)] for u in (a,b)],smooth=False,caps=True)
            block(s,"shiro",0,y+1.57,z-.184,w*1.243,1.57,.371,.047)
            for sign in (() if k else (-1,1)):
                light(s,sign*(1.43 if k==0 else .69),y+.857,z+.041,
                      1.23 if not k else .65,.434 if not k else .257,4 if not k else 2)
            finish(s,"karahafu-infill",root,origin,i*pi)

# Assembly: corner_drops
def corner_drops(root):
    # Hakamagoshi stone drops sit outboard of the plaster shell, below
    # the corner rafters. Every mouth has a black recess on its underside.
    def drop(parent,x,y,a,w,z,h,d):
        s=skin()
        rows=[]
        for v,q in ((z,d),(z+h,d*.24)):
            rows.append([(-w/2,-q,v),(w/2,-q,v),(w/2,.232,v),(-w/2,.232,v)])
        loft(s,"shiro",rows,smooth=False,caps=True)
        block(s,"void",0,-d*.515,z-.012,w-.32,d*.616,.034)
        block(s,"shikkui",0,-d+.041,z-.039,w+.052,.102,.163,.017)
        for u in (-1,1):
            block(s,"sill",u*(w/2-.079),-d/2,z-.059,.165,d,.129)
            block(s,"shiro",u*(w/2-.056),-d+.051,z-.036,.139,.151,.211,.017)
        finish(s,"ishiotoshi",parent,(x,y,0),a)
    for d in (-1,1):
        drop(root,(-13.21 if d<0 else 10.948),-10.067,0,3.208,15.98,2.65,.843)
    drop(root,13.201,8.76,pi/2,2.698,15.95,2.848,.826)
    drop(root,12.735,-8.76,pi/2,2.698,15.96,2.848,.83)
    drop(root,11.61,10.07,pi,3.132,15.96,2.685,.814)
    drop(root,-14.83,-8.56,-pi/2,2.975,15.98,2.827,.872)
    for i,(x,y,a,w,d,z,top) in enumerate(KEEPS[1:]):
        turner=node("projecting-bays",root,(x,y,0),a)
        b=2.14
        for j in (-1,1):
            if i!=2:
                drop(turner,j*(w-b)*.5,-d*.5+.047,0,b,z+1.26,2.491,.726)
                drop(turner,-w*.5+.017,j*(d-b)*.5,-pi/2,b,z+1.26,2.491,.694)
            if i==2 and j>0:
                drop(turner,w*.5-.042,(d-b)*.5,pi/2,b,z+1.174,2.47,.644)
                drop(turner,(w-b)*.5,d*.5-.017,pi,b,z+1.174,2.47,.644)
    x,y,a,w,d,z,one,two,H=route(1)
    t=node("Ro-north-bay",root,place(x,y,a,0,d/2,0),a+pi)
    s=skin()
    block(s,"shikkui",0,-.324,17.618,6.98,.684,4.75)
    block(s,"void",0,-.369,15.233,6.18,.269,.027)
    for u in range(-3,4):
        light(s,u*.943,-.666,18.288,.693,1.165,2,"wood")
    pan(s,4.41,2.16,17.451,2.133,1.127,.124,.476)
    finish(s,"Ro-window",t)
    # Lightning rod and unobtrusive, patinated ridge conductors.
    s=skin()
    for d in (-1,1):
        rod(s,"flashing",(d*6.14,.14,46.263),(d*6.14,.14,48.011),.018)
        for k in (-1,1):
            tube(s,"zinc",curve([(d*6.14,k*.14,46.43),(d*5.88,k*4.33,42.028),
                 (d*8.41,k*6.53,40.923),(d*8.03,k*7.02,37.901),
                 (d*7.761,k*6.01,34.492)],5),.012,6)
    finish(s,"ridge-leads",root)

# Assembly: connections
def connections(root):
    for i,name in enumerate(("I","Ro","Ha","Ni")):
        x,y,a,w,d,lo,one,two,ridge=route(i)
        t=node(name+"-watariyagura",root,(x,y,0),a)
        s=skin()
        sho_body(s,0,0,w+.147,d,lo,two+.621)
        block(s,"shikkui",0,0,lo+.083,w+.06,d+.07,.211)
        count=(7,14,5,4)[i]
        finish(s,name+"-plaster",t)
        for j in range(2):
            outside=(j==1 if i in (1,2) else j==0)
            s=skin()
            for m in range(count):
                u=w*((m+.5)/count-.5)
                if outside:
                    if i!=3 or m!=2:
                        light(s,u,-d/2,lo+.834,.834,1.097,3,"lattice")
                    if i!=3 or m!=1:
                        light(s,u,-d/2,one+.71,.76,.96,3,"lattice" if i==3 else "white")
                    if m!=count-1:
                        sama(s,u+.87,-d/2,lo+1.033)
                        sama(s,u+.87,-d/2,one+.798,.225,m%4==1)
                else:
                    for z in (lo+.79,one+.78):
                        light(s,u,-d/2,z,w/count-.189,.994,2,"wood")
                    block(s,"sasa",u,-d/2-.108,one+.333,w/count,.117,.61)
                    for p in range(7):
                        block(s,"yaki",u-w*(p-3)/(count*7),-d/2-.166,one+.32,.193,.047,.567)
            finish(s,name+"-grilles",t,origin,pi*j)
    # Kitchen and lower entry annex at the foot of Ro, visible from inside.
    t=node("dai-dokoro",root,(-16.43,14.97,0),.023)
    s=skin()
    sho_body(s,0,0,5.83,9.98,9.126,13.236)
    for j in range(-12,12):
        loft(s,"shiro",[
            [(u,-4.99,13.134),(u,4.99,13.134),(u,4.99,14.986-abs(u)*.595),(u,-4.99,14.986-abs(u)*.595)]
            for u in (.241*j,.241*(j+1))],smooth=False,caps=True)
    block(s,"purlin",0,-5.039,13.054,6.19,.241,.197)
    for j in (-1,1):
        beam(s,"shiro",(j*3.742,-5.642,12.866),(0,-5.642,14.989),.169,.183)
    light(s,0,-4.99,13.482,1.207,.563,7,"lattice")
    block(s,"sasa",0,-5.011,10.34,1.06,.076,2.51)
    for i in range(-3,4):
        block(s,"yaki",i*.146,-5.064,10.382,.123,.055,2.447)
    finish(s,"dai-dokoro-return",t)
    for j in (0,1,2,3):
        s=skin()
        for u in (-1,1):
            light(s,u*1.381,-(2.915 if j%2 else 4.99),10.49,1.608,1.059,7,"wood")
        finish(s,"dai-dokoro-light",t,origin,j*pi/2)
    s=skin()
    pan(s,5.67,3.836,13.02,3.836,2.184,.02,0)
    p=finish(s,"kitchen-gawara",t,origin,pi/2)
    repeat(p,t,origin,-pi/2)
    s=skin()
    crest(s,5.612,15.47,.27)
    finish(s,"kitchen-ridge",t,origin,pi/2)

# Assembly: ishigaki
def ishigaki(root):
    # A local Voronoi network for each face follows the parabolic batter.
    # Meter-wide alternating quoin chains independently key its corners.
    stream=[12872]
    def rnd(a=0,b=1): return sample(stream,a,b)
    def clip(poly,x,y,u,v,c):
        result=[]
        px,py=poly[-1]
        d=u*(px-x)+v*(py-y)-c
        for a,b in poly:
            q=u*(a-x)+v*(b-y)-c
            if (q>0)!=(d>0):
                f=d/(d-q)
                result.append((px+f*(a-px),py+f*(b-py)))
            if q<=0: result.append((a,b))
            px,py,d=a,b,q
        return result
    def breakstone(s,poly,p,key,r=.065):
        # Counterclockwise tangent frame. Front, fracture rim and weathered
        # centre are all independent geometry, not a photographic print.
        cx=sum(a for a,b in poly)/len(poly)
        cy=sum(b for a,b in poly)/len(poly)
        trimmed=[]
        for j,(x,y) in enumerate(poly):
            for q in (j-1,(j+1)%len(poly)):
                u,v=poly[q]
                f=rnd(.012,.152)
                trimmed.append((x+f*(u-x),y+f*(v-y)))
        h=rnd(.034,.047)
        rows=[]
        for d,k in ((-.109,1.014),(.006,.967),(h,.865),(h+r,.646)):
            row=[]
            for a,b in trimmed:
                q=k*rnd(.992,1.)
                v=d+(.013 if k>.95 else .034)*rnd(-1,1)
                row.append(p(cx+q*(a-cx),cy+q*(b-cy),v))
            rows.append(row)
        rows.append([p(cx,cy,h+r+rnd(.003,r))])
        loft(s,key,rows,smooth=False)
        solid(s,"bed",rows[0][::-1])
    def rock(edge=False):
        i=int(rnd(0,len(ROCK)-.01))
        return "granodiorite"+str((2,11,6,3,4)[i%5] if edge else i)
    def facet(s,A,B,C,D,z0,z1,res,end,start):
        x,y=A
        u,v=B
        w=hypot(v-y,u-x)
        h=z1-z0
        def p(t,b,r):
            f=t/w
            a=max(0.,1.-b/h)**1.435
            xl=x+(C[0]-x)*a
            xr=u+(D[0]-u)*a
            yl=y+(C[1]-y)*a
            yr=v+(D[1]-v)*a
            return (xl+f*(xr-xl)+r*(v-y)/w,yl+f*(yr-yl)-r*(u-x)/w,z0+b)
        first=min(1.14,w*.165) if start else 0
        last=w-min(1.14,w*.165) if end else w
        if first or last<w:
            n=max(2,round(h/.776))
            for i in range(n):
                a=h*i/n
                b=h*(i+1)/n
                for j in (0,1):
                    t=0 if j==0 else last
                    e=first if j==0 else w
                    if e-t<.06: continue
                    if (i+j)%2:
                        breakstone(s,[(t,a),(e,a),(e,b),(t,b)],p,rock(True),.049)
                    else:
                        mid=t+(e-t)*(.654 if j else .367)
                        for l,r in ((t,mid),(mid,e)):
                            breakstone(s,[(l,a),(r,a),(r,b),(l,b)],p,rock(True),.044)
        n=max(2,round((last-first)/res))
        m=max(2,round(h/(res*.881)))
        pts={}
        for i in range(n):
            for j in range(m):
                pts[i,j]=(first+(i+rnd(.054,.946))*(last-first)/n,(j+rnd(.059,.941))*h/m)
        for (i,j),(a,b) in pts.items():
            poly=[(first,0),(last,0),(last,h),(first,h)]
            for k in range(max(i-3,0),min(i+4,n)):
                for l in range(max(j-3,0),min(j+4,m)):
                    if k==i and l==j: continue
                    dx,dy=pts[k,l]
                    g=dx-a
                    f=(dy-b)*1.186
                    poly=clip(poly,a,b,g,f,.5*(g*g+f*(dy-b)))
            if len(poly)>=3:
                stone=rock()
                if z0+b<4.96+rnd(-1.4,1.4) and rnd()>.215:
                    stone="granodiorite"+str((7,8,9,10)[(i+j*3)%4])
                breakstone(s,poly,p,stone,rnd(.039,.084))
    def fill(name,top,base,z0,z1,selected,res=.845):
        s=skin()
        n=len(base)
        rows=[]
        for t in circle(0,1,16):
            k=(1-t)**1.435
            rows.append([(x+k*(u-x),y+k*(v-y),z0+t*(z1-z0))
                         for (x,y),(u,v) in zip(top,base)])
        loft(s,"bed",rows,smooth=False,caps=True)
        for i in selected:
            j=(i+1)%n
            facet(s,top[i],top[j],base[i],base[j],z0,z1,res,
                  j in selected,(i-1)%n in selected)
        finish(s,name,root)
    fill("bizen-great-batter",
         [(-14.93,-10.14),(12.63,-10.14),(13.31,10.14),(-13.1,10.14),(-13.1,1.99),(-14.93,1.99)],
         [(-18.69,-14.46),(16.979,-14.46),(17.19,12.68),(-15.75,12.68),(-15.73,2.43),(-17.91,2.35)],
         0,14.85,(0,1,2,3,4,5),.718)
    for i,(x,y,az,w,b,z,H) in enumerate(KEEPS[1:]):
        skirt=(2.544,2.817,2.47)[i]
        def bounds(h):
            return [place(x,y,az,u*(w*.5+h),v*(b*.5+h),0)[:2]
                     for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
        fill(("nishi-stone","inui-stone","higashi-stone")[i],bounds(.045),bounds(skirt),
             (3.85,4.36,4.386)[i],z,(0,1,2,3),.758)
    for i in range(3):
        x,y,az,w,d,z,first,two,ridge=route(i)
        def shape(h):
            return [place(x,y,az,u*(w/2+.187+h*.407),v*(d/2+h),0)[:2]
                    for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
        fill("link-batter-"+str(i),shape(.066),shape(2.62),z-(8.4,9.2,8.5)[i],z,(0,2,3) if i==1 else (0,2),.752)
    fill("inner-court",
         [(-25.27,-.719),(7,-.431),(7,24.7),(-27,20.76)],
         [(-27.6,-1.04),(8,-1.2),(8,26.4),(-29,23.5)],3.66,9.114,(0,3))
    # Exterior truncation below the I, Ro and Ha links. The approach before
    # the fifth water gate is stepped up from a separate, projecting battery.
    fill("north-terrace",
         [(-39.289,-8.91),(-24.62,-9.32),(-21.265,-4.875),(-9.908,-1.975),
          (19.95,4.62),(20.73,34.1),(-40.91,29.58)],
         [(-40.5,-10.66),(-24.136,-10.84),(-20.534,-6.768),(-9.596,-3.776),
          (21.443,3.15),(22.233,35.59),(-42.429,31.06)],0,5.477,range(7),.815)
    fill("water-gate-forecourt",
         [(-30.732,-15.528),(-14.33,-15.528),(-15.33,-.61),(-29.42,-1.21)],
         [(-32.795,-17.884),(-12.713,-17.884),(-12.64,1.31),(-31.586,.275)],
         0,7.425,range(4),.835)
    fill("upper-track",
         [(-25.42,-5.7),(-20.348,-5.7),(-20.32,-1.48),(-25.42,-1.7)],
         [(-26.21,-6.72),(-19.964,-6.83),(-19.7,-.732),(-26.2,-.684)],
         7.22,9.12,(0,1),.808)


# Assembly: gate
def gate(root):
    # Double-leaf iron-bound doors, heavy mortised lintel, a pair of
    # red-brown side posts and a short ascent to the upper sill.
    t=node("Mizu-no-go-mon",root,(-18.161,-5.921,7.425))
    s=skin()
    for j in (-1,1):
        block(s,"yaki",j*2.421,2.1,2.16,1.824,4.284,4.288,.038)
        block(s,"iron",j*1.885,-.062,1.689,.684,.524,3.378,.046)
        block(s,"sasa",j*1.742,-.232,3.148,1.108,.473,.316,.029)
        for k in range(3):
            block(s,"sasa",j*(2.35+k*.391),-.106,1.596,.393,.231,3.175,.012)
        for u in range(6):
            for v in range(28):
                rod(s,"iron",(j*(1.595+u*.107),-.337,.08+.104*v),
                             (j*(1.595+u*.107),-.321,.08+.104*v),.018,8)
        block(s,"bed",j*1.83,-.076,.116,.72,.861,.232,.017)
        block(s,"sasa",j*1.351,1.563,1.694,.15,2.73,3.252,.024)
        for i in range(12):
            block(s,"yaki",j*1.273,.266+.22*i,1.7,.046,.212,3.135,.012)
        for i in range(5):
            block(s,"iron",j*1.218,1.564,.401+.641*i,.099,2.711,.143,.017)
    for h in (3.29,3.63,3.985):
        block(s,"sasa",0,-.027,h,6.789,.683,.354,.017)
    block(s,"iron",0,-.352,3.537,6.809,.082,.474,.01)
    block(s,"kuro",0,2.13,3.272,3.12,4.096,.292)
    for i in range(-4,5):
        block(s,"yaki",i*.733,-.117,3.996,.269,.847,.292,.017)
        block(s,"iron",i*.733,-.563,3.996,.235,.074,.239,.013)
        for j in range(3):
            for k in range(3):
                rod(s,"kuro",(i*.733+(j-1)*.076,-.618,3.993+.073*(k-1)),
                             (i*.733+(j-1)*.076,-.593,3.993+.073*(k-1)),.015,7)
    # Rise 1.689 m to the core court beyond the covered gate.
    for i in range(11):
        block(s,"jari",0,2.116+i*.315,.0779*(i+1),2.97,.362,.15582*(i+1),.017)
        block(s,"granite",0,2.096+i*.315,.15582*(i+1)-.017,2.964,.368,.053,.012)
    for j in range(4):
        for i in range(11):
            block(s,"jari",(j-1.5)*.73,-8.13+i*.833,.031,.725,.821,.07,.018)
    for j in range(8):
        block(s,"bark",-.744,-8.328+j*1.426,.487,.114,.115,1.01,.012)
    beam(s,"yaki",(-.744,-8.613,1.024),(-.744,1.894,1.024),.134,.147)
    beam(s,"bark",(-.744,1.894,1.024),(-.744,5.293,2.725),.123,.136)
    finish(s,"iron-clad-gate",t)
    s=skin()
    prism(s,"bizen",[(-44,-18),(-35,-27.7),(15.55,-27.7),(24.4,-19.73),
        (24.4,34.42),(21.1,37.59),(-39.34,33.14),(-44,27.924)],-.287,0.)
    prism(s,"rice",[(-30.693,-15.421),(-14.381,-15.421),(-15.68,-.773),(-29.407,-1.35)],7.346,7.429)
    prism(s,"bizen",[(-39.17,-8.79),(-24.69,-9.18),(-21.44,-4.72),(-9.95,-1.76),
          (19.86,4.75),(20.54,33.97),(-40.74,29.45)],5.454,5.492)
    prism(s,"rice",[(-25.21,-.666),(6.92,-.407),(6.88,24.548),(-26.88,20.578)],9.11,9.139)
    finish(s,"castle-grounds",root)


# Assembly: mudwalls
def mudwalls(root):
    # The south battery has exactly six embrasures. The return, garden
    # and cut-off edges use selected stretches of plastered tsuiji only.
    def wall(a,b,z,H=2.45,main=False,corner=False):
        x,y=a
        u,v=b
        w=hypot(x-u,y-v)
        t=node("earthen-parapet",root,((x+u)/2,(y+v)/2,z),atan2(v-y,u-x))
        s=skin()
        marks=[.101,.228,.362,.568,.744,.898] if main else [(j+.5)/round(w/2.37) for j in range(round(w/2.37))]
        start=-w/2
        for j,f in enumerate(marks):
            # Leave the slit under the eave fully open, or close it with
            # the real deep-set shutter. Splayed interior faces have depth.
            a=(f-.5)*w
            l=.159 if main else .145
            h=.385 if j%2==0 and main else .261
            q=H*(.333 if j%2==0 else .405)
            rect(s,"shiro",start,-.243,-.043,a-l,.243,H)
            rect(s,"shiro",a-l,-.243,-.043,a+l,.243,q-h/2)
            rect(s,"shiro",a-l,-.243,q+h/2,a+l,.243,H)
            block(s,"sill",a,-.225,q-h/2,.351,.076,.041)
            if not main or j!=4:
                block(s,"shikkui",a,-.093,q,l*2,.113,h)
            elif main:
                block(s,"sasa",a,.168,q,2*l,.119,h)
            start=a+l
        rect(s,"shiro",start,-.243,-.043,w/2,.243,H)
        block(s,"shikkui",0,0,H-.115,w+.077,.578,.199,.029)
        block(s,"sill",0,0,.053,w+.031,.54,.134,.012)
        finish(s,"mizu-south-six" if main else "parapet",t)
        s=skin()
        for i in range(2):
            s=skin()
            pan(s,w/2+.537,.86,H-.103,.86,.48,.09,.66 if corner else 0,bracket=0,hip_end=corner)
            finish(s,"wall-tiles",t,origin,pi*i)
            if corner:
                s=skin()
                pan(s,.86,w/2+.537,H-.103,.86,.48,.09,1,rafter=False)
                finish(s,"wall-hip",t,origin,pi*i+pi/2)
        s=skin()
        crest(s,w/2+.075,H+.579,.238)
        finish(s,"parapet-ridge",t)
    wall((-30.513,-15.181),(-14.526,-15.181),7.43,2.145,True,True)
    wall((-14.8,-15.297),(-15.271,-9.914),7.43,2.145)
    wall((-30.016,-9.556),(-30.513,-15.203),7.43,2.145)
    wall((-38.727,-8.25),(-35.195,-8.268),5.49,2.08,corner=True)
    wall((-39.126,5.284),(-38.79,-8.25),5.49,2.08)
    wall((-39.884,28.408),(-39.675,20.26),5.49,1.995,corner=True)
    wall((-28.551,29.625),(-40.07,28.693),5.49,1.995)
    wall((20.007,31.805),(19.303,4.73),5.49,2.63,corner=True)
    wall((19.433,4.89),(16.13,4.39),5.49,2.63)
    # Southwest access stairs. Each flight joins two actual walkable levels.
    s=skin()
    for i in range(13):
        h=(i+1)*(7.43-5.492)/13
        block(s,"jari",-33.812+i*.318,-8.119,5.492+h/2,.332,1.836,h,.018)
        block(s,"sill",-33.812+i*.318,-8.119,5.492+h-.034,.359,1.891,.073,.013)
    finish(s,"gate-stairs",root)
    # The low boundary rails at Bizen-maru and the west viewing path.
    s=skin()
    for p,q,z in (((-12.019,-15.294),(17.336,-15.294),.012),
                  ((17.336,-15.294),(17.964,1.917),.012),
                  ((-38.48,5.552),(-39.176,20.397),5.496),
                  ((-28.36,29.475),(19.858,32.963),5.498)):
        x,y=p
        u,v=q
        n=ceil(hypot(u-x,v-y)/1.85)
        for i in range(n+1):
            a=x+(u-x)*i/n
            b=y+(v-y)*i/n
            drum(s,"bark",.045,z,z+.68,12,(a,b,0),.009)
            if i==n: continue
            for h in (.226,.588):
                rod(s,"cedar",(a,b,z+h),(a+(u-x)/n,b+(v-y)/n,z+h),.027,9)
                ring(s,"sasa",.046,z+h,.012,12,6,(a,b,0))
    finish(s,"bizen-rails",root)

# Assembly: turf
def turf(root):
    # Discontinuous turf on both sides of the actual Bizen viewing strip.
    # Ragged tufts and patches stop before the cut edge and the walk.
    stream=[289]
    s=skin()
    def lawn(A,B,Y,D):
        n=ceil((B-A)/.42)
        for j in range(5):
            for i in range(n):
                x=A+(i+.5)*(B-A)/n
                y=Y+D*j/5
                if j==0 and sample(stream)<.25: continue
                if j==4 and sample(stream)<.15: continue
                pts=[]
                t=y+.1*sin(x*4)+.27*sin(x)
                for k in range(9):
                    u=k*tau/9
                    r=sample(stream,.42,.793)
                    pts.append((x+r*cos(u),t+r*sin(u),sample(stream,.004,.031)))
                solid(s,"turf" if sample(stream)<.73 else "understory",pts)
                for m in range(16):
                    u=x+sample(stream,-.408,.43)
                    v=t+sample(stream,-.346,.491)
                    h=sample(stream,.038,.124)
                    for k in range(4):
                        a=sample(stream,0,tau)
                        dx,dy=.034*cos(a),.034*sin(a)
                        solid(s,"foliage"+str(1+(m+k)%4),[(u-dx,v-dy,.016),(u+dx,v+dy,.016),
                             (u+dx*1.6-dy,v+dy+dx,.036+h)])
    lawn(-11.37,16.86,-16.171,2.087)
    lawn(-17.26,11.874,-26.171,3.415)
    lawn(-31.8,-23.6,-25.551,3.82)
    finish(s,"Bizen-short-grass",root)
    # Fragment of the tree line. Each branch has its own jointed silhouette
    # and terminal sprays with folded blades facing the sky. Linked clumps
    # preserve the thin leaves and branch-level silhouettes at VR distances.
    def matsu(j):
        s=skin()
        points=[(0,0,0),(.028,.003,.175),(.04,.091,.356),(-.07,.084,.531),
                (-.082,.06,.712),(-.145,-.073,.833),(-.153,-.082,.925)]
        tube(s,"bark",curve(points,4),[.035*(1-i/26)**.743 for i in range(25)],11)
        for i in range(13):
            a=(i+.3*j)*2.395
            x,y,z=points[2+i//3]
            w=(1.34-z)*sample(stream,.236,.439)
            dx,dy=w*cos(a),w*sin(a)
            end=(x+dx,y+dy,z+.091)
            p=curve([(x,y,z),(x+.286*dx,y+.375*dy,z+.109),
                     (x+.688*dx,y+.688*dy,z+.059),end],5)
            taper(s,"bark",p,.016,.005,8)
            for k in range(6):
                a2=-a+2.399*k
                b=p[6+k*9//5]
                u=b[0]+.087*cos(a2)
                v=b[1]+.089*sin(a2)
                h=b[2]+sample(stream,.032,.085)
                taper(s,"cedar",[b,(u,v,h)],.006,.002,5)
                for n in range(5):
                    a3=a2+2.42*n
                    r=.046*sqrt(n/4)
                    px=u+r*cos(a3)
                    py=v+r*sin(a3)
                    pz=h+sample(stream,-.007,.037)
                    taper(s,"bark",[(u,v,h-.023),(px,py,pz)],.002,.001,5)
                    oval(s,"needle0",(px,py,pz),(.063,.058,.035),7,4,.002)
                    for m in range(62):
                        f=sample(stream,-.76,1.)
                        a4=m*2.399
                        e=.071*sqrt(1-f*f)
                        s1=sin(a4)
                        c1=cos(a4)
                        x0=px+e*c1
                        y0=py+e*s1
                        z0=pz+f*.041
                        r0=sample(stream,.012,.027)
                        tip=(x0+r0*c1,y0+r0*s1,z0+r0*(1+f*.63))
                        mid=(x0+.009*c1,y0+.009*s1,z0+.006)
                        tint=min(4,max(0,int(1.98+f*2.7+sample(stream,-1.38,1.27))))
                        key="needle"+str(tint)
                        for sign in (-1,1):
                            edge=(mid[0]+.009*s1*sign,mid[1]-.009*c1*sign,mid[2]+.004)
                            solid(s,key,[(x0,y0,z0),edge,tip][::sign])
        return s
    for i,k in enumerate(("202d22","2f3b25","3b512d","5c6b37","7a894d")):
        finishes["needle"+str(i)]=(k,0,.852)
    cache=[]
    for i,(x,y,z,h,t) in enumerate((
        (-37.48,-14.16,.005,6.81,.61),(-38.939,-13.141,.005,4.62,1.413),
        (-36.351,-17.039,0,4.87,.1),(-34.568,-18.971,0,2.619,.61),
        (-34.317,29.31,5.462,4.039,.96),(22.13,27.11,0,7.98,1.928),
        (20.182,-9.653,0,4.539,.082),(21.313,-6.878,0,7.786,2.52),
        (22.02,-2.624,0,5.161,2.657),(-39.124,16.21,5.488,3.44,2.567))):
        if i<2:
            mesh=finish(matsu(i),"matsu",root,(x,y,z),t)
            mesh.scale=(h,h,h)
            cache.append(mesh)
        else: repeat(cache[i%2],root,(x,y,z),t,h)

# Assembly: details
def details(root):
    # Projecting white pendant boards below the curved gables. They are
    # deliberately separate from the ridge tiles so they cast shadows.
    def pendant():
        s=skin()
        for sign in (-1,1):
            path=[(0,0,.06),(.26*sign,0,.049),(.58*sign,.01,.027),
                  (.91*sign,.046,-.143),(1.073*sign,.133,-.142),
                  (1.114*sign,.17,-.065)]
            tube(s,"shiro",curve(path,7),.047,8)
            for j in range(4):
                path=[]
                for a in circle(-.32,1.9*pi,26):
                    u=.138-a*.017
                    path.append((sign*(.318+.181*j+u*cos(a)),.01,-.162+u*sin(a)-.038*j))
                tube(s,"shiro",path,.03,8)
        oval(s,"shiro",(0,0,-.091),(.282,.104,.269))
        for k in range(6):
            x,z=cos(tau*k/6),sin(tau*k/6)
            oval(s,"sill",(.136*x,-.094,.136*z-.069),(.087,.035,.08),12,7)
            oval(s,"shiro",(.136*x,-.119,.136*z-.069),(.069,.023,.063),11,7)
        tube(s,"purlin",[(.071*cos(a),-.123,.071*sin(a)-.074) for a in circle(0,tau,16)],.018,6)
        oval(s,"sumi",(0,-.134,-.074),(.048,.037,.048))
        taper(s,"shiro",[(0,0,-.209),(0,0,-.468)],.146,.024)
        return s
    p=finish(pendant(),"kara-gegyo",root,(0,-12.901,23.841))
    for d in (0,1):
        az=d*pi
        repeat(p,root,radial(az,6.69,40.958),az,.652)
        az=pi*(d+.5)
        repeat(p,root,radial(az,11.34,34.243),az,.833)
        repeat(p,root,radial(az,14.48,30.613),az,1.189)
    repeat(p,root,(-25.62,-7.409,20.083),.023,.744)
    repeat(p,root,(-36.656,14.862,17.498),.121-pi/2,.672)
    # Double chain of lime ribs and round caps returning at each gable.
    s=skin()
    for i in (-1,1):
        for j in (-1,1):
            for x,y,z,w in ((6.572,10.51,31.85,5.13),(0,8.8,36.75,4.54)):
                if not x and i<0: continue
                for k in range(-9,10):
                    u=x*i+k*.203
                    v=y*j
                    sign=k*.203/w
                    a=abs(sign)
                    h=z-.226-(3.154 if x else 2.71)*(1.27*a-.27*a*a)
                    # Fine white fillet immediately behind each verge tile.
                    rod(s,"shiro",(u,v-.11*j,h-.123),(u,v-.014*j,h-.042),.031,8)
    finish(s,"hafu-fillet",root)

# Assembly: surfaces
def surfaces(root):
    # Physical thickness of the removable Bizen-maru ground section.
    root.location.z=.287
    masonry_surface("Ishigaki",{**{"granodiorite"+str(i):.524 for i in range(len(ROCK))},
       "bed":.47,"crush":.38,"jari":.37,"bizen":.212,"rice":.225},"rock",2.087,448,153)
    masonry_surface("Lime and tile",{"sill":.073,
        "mune":.171,"ibushi":.133,"blade":.213,"kawara":.114},"ashlar",2.486,320,71)
    masonry_surface("Cedar",{"sasa":.136,"yaki":.157,"cedar":.126},"timber",1.228,256,159)
