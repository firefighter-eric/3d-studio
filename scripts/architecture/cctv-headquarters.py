"""CCTV Headquarters. Z is height above the main plaza. Metres.

The two directions here are the plan axes of the principal building,
not the cardinal directions. At a given height a tower remains rectangular.
All ten faces and the sloping roof share the same edge functions.
"""

from math import tan, atan2

finishes.update({
    "recess":("24323e",.61,.48), "spine":("34414e",.59,.56),
    "reveal":("485461",.58,.455), "fin":("b7c0c4",.56,.327),
    "metal":("9cabaf",.53,.374),"oxide-grey":("747e84",.51,.4),
    "gasket":("28343b",.16,.68),"glint":("dce2dc",.62,.26),
    "dark-shadow":("141e29",.28,.48),"intake":("3b4b58",.65,.495),
    "soffit":("56636a",.41,.42),"skylight":("40505c",.68,.172),
    "port":("263e51",.74,.119),"chrome":("a5b0b4",.82,.215),
    "rails":("64717a",.65,.38), "gloss":("9ab8bd",.61,.17),
    "concrete":("a5a19c",.066,.781), "shale":("797873",.021,.746),
    "basalt":("626361",.04,.807), "flashing":("8c9294",.53,.481),
    "kidney":("596246",.09,.795), "new-turf":("536242",.014,.823),
    "chalk":("d9dad3",.021,.69), "honey":("dec583",.14,.543),
    "service":("be4532",.29,.52), "enamel":("d5d5cc",.41,.335),
    "apron":("72777c",.36,.49), "green-net":("386364",.11,.67),
    "portal":("435f69",.61,.255), "lobby":("b29e83",.13,.48),
})
for j,c in enumerate(["879dab","849aa9","879dac","869cac","849ca8","869ba9",
                      "8196a5","8197a6","7e95a3","7f95a4","8197a5","8499a6"]):
    finishes["frit"+str(j)]=(c,.634+.006*(j%3),.212+.008*(j%4))
for j,c in enumerate(["9e9d96","aaa6a1","b4afa7","bfbcb2","aaa7a5","b8b6af"]):
    finishes["stone"+str(j)]=(c,.026,.698)
for j,c in enumerate(["4a5340","4a5833","575b3c","516243","5c6641","586039"]):
    finishes["sedge"+str(j)]=(c,.014,.872)

# 162.2 m is the steel connection. The lower face of the suspended
# ceiling is lower. The 67.165/75.165 m nominal projections constrain
# both towers, here idealised as 60 x 40 and 40 x 52 m in plan.
LEAN=tan(pi/30)
JOINT=162.2
S=JOINT*LEAN+127.165*.5
DECK=160.86
WINDOWS=[(9.7,3.85,2.952),(16.55,9.74,2.853),(3.865,29.99,2.854)]
BASE=46.58
GRAD=(232.4-194)/(4*S-2*LEAN*(232.4+194))
RIDGE=194+2*GRAD*(S-194*LEAN)

def v(x,y,z=0):return Vector((x,y,z))
def span(z):return S-z*LEAN
def roof(x,y):return RIDGE-GRAD*(x+y)
def at(side,u,z,depth=0):
    r=span(z)
    if side==0:return v(u-r,-r-depth,z)
    if side==1:return v(r+depth,r-u,z)
    if side==2:return v(-r-depth,u-r,z)
    if side==3:return v(r-u,r+depth,z)
    if side==4:return v(u-r,40-r+depth,z)
    if side==5:return v(r-40-depth,r-u,z)
    if side==6:return v(60-r+depth,u-r,z)
    if side==7:return v(r-u,r-52-depth,z)
    if side==8:return v(r-u[0],u[1]-r,z-depth)
    return v(u[0],u[1],roof(u[0],u[1])+depth)

# Half-space polygon clip in wall coordinates. The exterior mullions and
# folded return sheets stop at each groove, including short terminal slots.
def trim(poly,line):
    if not poly:return []
    a,b,c=line
    out=[]
    x,y=poly[-1]
    d=x*a+y*b+c
    for u,w in poly:
        e=u*a+w*b+c
        if d*e<0:
            t=d/(d-e)
            out.append((x+(u-x)*t,y+(w-y)*t))
        if e>=0:out.append((u,w))
        x,y,d=u,w,e
    return out

def contour(poly,domain):
    for line in domain:
        poly=trim(poly,line)
        if len(poly)<3:return []
    return poly

def channel(x,y,u,w,width):
    dx,dy=u-x,w-y
    r=sqrt(dx*dx+dy*dy)
    a,b=dx/r,dy/r
    cross=y*a-x*b
    return (min(x,u)-width,max(x,u)+width,min(y,w)-width,max(y,w)+width,
            [(b,-a,cross+width/2),(-b,a,-cross+width/2),
             (a,b,.19-a*x-b*y),(-a,-b,.19+a*u+b*w)])

def recess(polys,planes):
    result=[]
    for poly in polys:
        if not contour(poly,planes):
            result.append(poly)
            continue
        for a,b,c in planes:
            other=trim(poly,(-a,-b,-c))
            if len(other)>2:result.append(other)
            poly=trim(poly,(a,b,c))
            if len(poly)<3:break
    return result

def inset(poly):
    # Bisectors in the unitised face. Limit mitres near the ends of cuts.
    n=len(poly)
    normals=[]
    for i,(x,y) in enumerate(poly):
        a,b=poly[(i+1)%n]
        r=max(.0001,sqrt((a-x)**2+(b-y)**2))
        normals.append(((y-b)/r,(a-x)/r))
    result=[]
    for j,(a,b) in enumerate(normals):
        c,d=normals[j-1]
        f=max(.25,1+a*c+b*d)
        result.append(((a+c)/f,(b+d)/f))
    return result

def unit(s,side,poly,key):
    pts=[]
    for i,p in enumerate(poly):
        q=poly[i-1]
        if (p[0]-q[0])**2+(p[1]-q[1])**2>.000009:pts.append(p)
    n=len(pts)
    if n<3:return
    area=sum(p[0]*pts[(i+1)%n][1]-p[1]*pts[(i+1)%n][0] for i,p in enumerate(pts))*.5
    if area<.003:return
    inward=inset(pts)
    w=min(1,area/(.125*sum(sqrt((p[0]-pts[i-1][0])**2+
              (p[1]-pts[i-1][1])**2) for i,p in enumerate(pts))))
    reverse=side in (1,2,4,7)
    old=None
    for delta,depth,material_key in [(.006,-.352,"recess"),(.006,-.013,"reveal"),
                     (.012,.004,"fin"),(.025,.004,"metal"),(.029,-.018,"glint"),
                     (.036,-.022,"gasket")]:
        if key=="dark-shadow" and material_key=="gasket":depth=-.127
        start=len(s["v"])
        for (x,y),(a,b) in zip(pts,inward):
            u=x+w*delta*a
            z=y+w*delta*b
            if side==8:p=at(8,(u,z),DECK,depth)
            elif side==9:p=at(9,(u,z),0,depth)
            else:p=at(side,u,z,depth)
            s["v"].append(tuple(p))
        ring1=list(range(start,start+n))
        if reverse:ring1.reverse()
        if old:
            for j in range(n):
                face(s,material_key,(old[j-1],old[j],ring1[j],ring1[j-1]))
        old=ring1
    face(s,key,old)

# The locations below are in metres on the developed faces, not pixels.
# Crossing point density changes at the tower bases and where the deck
# springs from each leg. Long and short diagonal runs are independent.
def ribs(side):
    data=[]
    def stroke(*chain):
        for p,q in zip(chain,chain[1:]):
            if p!=q:data.append(channel(*p,*q,.759 if side<8 else .711))
    def grid(x,y,dx,dy,cols,rows,parity=0):
        for j in range(rows):
            for i in range(cols):
                a,b=x+i*dx,y+j*dy
                if (i+j+parity)%2:stroke((a,b),(a+dx,b+dy))
                else:stroke((a,b+dy),(a+dx,b))
    if side==0:
        grid(0,.8,15,17.2,4,9)
        grid(0,.8,7.5,8.6,2,8)
        grid(45,.8,7.5,8.6,2,6)
        grid(15,.8,7.5,8.6,4,3)
        for line in [
            [(0,233),(5.8,222.2),(30,195),(60.6,162)],
            [(0,188),(29.8,221),(37.4,228)],
            [(0,155.6),(52.8,212.6),(58.8,224.4)],
            [(0,188),(30,155.6)],
            [(15,155.6),(64.8,212.4),(58.8,224.4)],
            [(22.6,147),(72.8,204.4)],
            [(30,138.8),(81,195.6)],
            [(37.5,130.6),(76.4,179)],
            [(37.5,155.6),(83.4,212.6),(75.4,222.2)],
            [(45,138.8),(59.8,155.6)],
            [(37.5,170.6),(65.4,204.6),(77,191.8)],
            [(37.5,155.6),(52.6,138.8),(60,147)],
            [(45,138.8),(52.6,130.6),(60,138.8)],
            [(37.5,170.6),(60,147)],
            [(37.5,187.8),(69,160.8),(84.6,179),(98.4,204.4),(115.6,213.8)],
            [(29.8,221),(88,161)],
            [(30,187.8),(60,155.6)],
            [(30,170.6),(60,138.8)],
            [(52.6,212.6),(100.8,161),(110.4,179)],
            [(52.8,203.8),(76.4,179)],
            [(64.8,212.4),(114,161),(123.6,179.2)],
            [(83.4,212.6),(98.4,204.4)],
            [(93.2,195.8),(128,161)]]:
            stroke(*line)
    elif side==1:
        grid(0,5.7,15,19.4,3,8)
        grid(45,5.7,7,19.4,1,8,1)
        grid(30,5.7,7.5,9.7,3,7,1)
        grid(0,5.7,7.5,9.7,4,3)
        grid(39,63.9,6.5,9.7,2,3,1)
        for line in [
            [(0,188),(7.6,195),(37.6,162.6),(45,155.4)],
            [(0,171.6),(15,187.8),(23,197.8),(61.6,161.4)],
            [(0,155),(38,195.6),(45.4,202.4),(75.8,172.2),(88.8,161.6),(92.8,171.6)],
            [(0,170.8),(30.4,155.2),(44.8,171.4),(51.8,179.6),(72.8,207),(81.6,196.2),(84.8,209.8)],
            [(0,188),(7.8,179),(15,171.2)],
            [(37.2,170.6),(45.8,162.4),(49,158.6),(52.6,161.2),(63.8,175),(81.6,196.2),(97.2,179.2),(102.2,187.6)],
            [(45,196),(51.6,203.4)],
            [(45,196),(52.2,187.8),(63.4,179.2),(70.4,171.2)],
            [(44.8,179.2),(58.4,191.8)],
            [(38,195.8),(70,161.2),(84.8,179.2),(94,196.4),(110.8,209),(116,215.8)],
            [(45,187.4),(59,205),(75.8,187.6),(84.8,179.2),(92.6,171.2),(97.2,179.2)],
            [(52.2,203.2),(63.8,192.2),(67,196.2)],
            [(67,196.2),(71.4,192),(74.2,195)],
            [(37.4,170.8),(41.2,167),(45.2,171.2)],
            [(84.8,209.8),(128,161.2)],
            [(113.8,161.2),(123.8,179.6)],
            [(37.6,162.4),(76,203.2)],
            [(30,155),(45,141),(52.4,148.4)],
            [(45,146),(52.6,155)],
            [(37.4,162.4),(48.8,151.2)],
            [(49,158.6),(69.4,179.2)],
            [(45,179.2),(48.8,183.6)],
            [(53,161),(66.8,176),(77.6,187.4)]]:
            stroke(*line)
    elif side in (2,3):
        # Short tower returns over the long upper studio walls.
        grid(0,0,10,13.52,4,16,1)
        grid(0,0,6.68,8.98,6,6)
        grid(20,40.56,5,6.76,4,5,1)
        grid(40,0,15,16.756,9,3)
        grid(40,0,7.5,8.378,4,5,1)
        grid(130,0,7.5,8.378,4,4)
        if side==2:
            stroke((0,216.32),(20,199.8),(40,173.3))
            stroke((0,175.76),(40,229))
            stroke((30,202.8),(40,187.4))
        else:
            grid(9.95,121.68,5,6.76,6,7,1)
    elif side in (4,5):
        n=4
        dx=15 if side==4 else 13
        grid(0,BASE,dx,16.34,n,8,side%2)
        grid(0,BASE,dx/2,8.17,n*2,3,1)
        grid(dx*2,BASE,dx/2,8.17,4,6,1)
        grid(0,BASE+16.34*8,dx,16.34,n,4,side%2)
        grid(dx*4,160.96,11.94,13.16,3,5)
        grid(dx*2,144.62,dx/2,8.17,4,6)
        grid(dx*4,160.96,5.97,6.58,4,5,1)
        stroke((dx*2.5,160.96),(dx*3.5,177.3),(dx*4.5,193.64))
        stroke((dx*2,210),(dx*3,193.64),(dx*4,177.3))
        stroke((62,212),(72,200),(84.5,192),(89,186))
    elif side in (6,7):
        grid(0,BASE,10,14.286,4,8,1)
        grid(0,BASE,5,7.143,8,5)
        grid(20,117.99,5,7.143,4,6,1)
        grid(0,0,10,11.645,11,4,1)
        grid(0,0,5,5.8225,8,8)
        grid(80,0,7,11.645,4,4)
    elif side==8:
        # Lower faces follow the two legs of the actual L in plan.
        grid(0,0,13.45,13.45,6,3,1)
        grid(0,40.35,13.45,11.39,3,3,1)
        grid(40.35,0,9,10,3,4,1)
        stroke((23,0),(40,18),(60,38))
        stroke((20,40),(40,20),(57,0))
        stroke((0,19),(20,40),(39,59))
        stroke((0,60),(19,41),(40,20))
        stroke((0,69),(17,49),(29,40))
    else:
        grid(-62,-63,14.8,14.85,9,9)
        grid(-15,-63,7.4,7.425,6,5,1)
    return data

def rect2(x,y,r,h):
    return [(x,y),(r,y),(r,h),(x,h)]
def border(side,x,z,d=0):
    if side==8:return at(8,(x,z),DECK,d)
    if side==9:return at(9,(x,z),0,d)
    return at(side,x,z,d)
def patch(s,poly,side,lines,band):
    a=min(p[0] for p in poly)
    b=max(p[0] for p in poly)
    clipped=[poly]
    for x,u,y,w,planes in lines:
        if x<b and u>a:
            clipped=recess(clipped,planes)
            if not clipped:break
    for part in clipped:
        if side==8:
            # Tangential end cut beneath the annular metal flange. Each
            # cassette has a single return, without radial panel seams.
            for cx,cy,r in WINDOWS:
                a=sum(x for x,y in part)/len(part)-cx
                b=sum(y for x,y in part)/len(part)-cy
                distance=sqrt(a*a+b*b)
                if distance<r+2.9:
                    part=trim(part,(a,b,-a*cx-b*cy-(r-.394)*distance))
                    if len(part)<3:break
            if len(part)<3:continue
            shade="soffit"
        elif side==9:
            shade="skylight"
        else:
            shade=band
        unit(s,side,part,shade)

def domain(side):
    # The outer and inner returns are cut at the podium and deck, then
    # trimmed against the same sloping crown plane as the top sheet.
    tall=side%2==0
    wide=60 if tall else 52
    if side>=8:
        if side==8:
            a=2*span(DECK)
            return [(0,40,a-60,[]),(40,a-52,40,[])]
        h=LEAN*GRAD
        k=span(RIDGE)
        return [(-62,62,62,[(1+h,h,k),(h,h-1,k),(-1+h,h,k),(h,1+h,k),
                            (1-h,-h,40-k)]),
                (-62,62,62,[(1+h,h,k),(h,h-1,k),(-1+h,h,k),(h,1+h,k),
                            (-1+h,h,k-40),(-h,-1-h,40-k)])]
    p=at(side,0,0)
    q=at(side,1,0)
    r=at(side,0,1)
    cut=(roof(q.x,q.y)-roof(p.x,p.y),roof(r.x,r.y)-roof(p.x,p.y)-1,roof(p.x,p.y))
    def maxline(offset):return (-1,-2*LEAN,2*S-offset)
    if side<2:return [(0,DECK,wide,[]),(DECK,235,130,[maxline(0),cut])]
    if side<4:return [(0,BASE,164,[maxline(0)]),(BASE,235,40,[cut])]
    if side<6:return [(BASE,DECK,wide,[]),(DECK,235,90,[maxline(40),cut])]
    return [(0,BASE,114,[maxline(52 if tall else 60)]),(BASE,DECK,40,[])]

def portals(side):
    if side==2:return [(65.985,92.014,0,8.92)]
    if side==3:return [(84.02,102.01,0,5.99)]
    if side==6:return [(8.006,25.994,0,5.99)]
    if side==7:return [(12.003,28.001,0,5.99)]
    return []

def vents(side):
    return {
       0:[(6,18,211.23,214.22),(0,60,104.61,108.31)],
       1:[(8,22,155.52,160.16),(0,52,30.58,34.86)],
       2:[(2,36,104.61,108.31),(6,24,207.1,210.63)],
       3:[(4,38,30.58,34.86),(4,24,153.43,157.99)],
       4:[(2,48,104.61,108.31)],5:[(0,12,188.28,191.3)],
       6:[(0,40,104.61,108.31)],7:[(0,40,30.58,34.86)]
    }.get(side,[])

def grille(s,side,poly):
    start=min(p[1] for p in poly)
    end=max(p[1] for p in poly)
    for i in range(int((end-start)/.156)+1):
        y=start+i*.156
        a=trim(trim(poly,(0,1,-y)),(0,-1,y+.108))
        if len(a)<3:continue
        if side in (1,2,4,7):a.reverse()
        solid(s,"intake" if i%3 else "reveal",
              [at(side,x,t,-.065-(t-y)*.33) for x,t in a])
        lip=trim(a,(0,-1,y+.019))
        if len(lip)>2:
            solid(s,"oxide-grey",[at(side,x,t,-.052-(t-y)*.56) for x,t in lip])

def sheet(root,side,lo=-100,hi=260):
    g=node(["tower-one-face","tower-two-face","one-return","two-return",
            "high-inner","low-inner","first-shaft","second-shaft","belly","pitched-roof"][side],root)
    cuts=ribs(side)
    vent=vents(side)
    entrances=portals(side)
    seed=[66251+side]
    s=skin()
    backing=skin()
    frames=skin()
    for z0,z1,width,lines in domain(side):
        bottom=max(z0,lo,.104) if side<8 else max(z0,lo)
        top=min(z1,hi)
        if bottom>=top:continue
        left=-62 if side==9 else 0
        plane=contour(rect2(left,bottom,width,top),lines)
        if not plane:continue
        cover=[border(side,x,y,-.334) for x,y in plane]
        if side in (1,2,4,7):cover.reverse()
        solid(backing,"recess",cover)
        for i,p in enumerate(plane):
            q=plane[i-1]
            if side>=8 or abs(p[1]-q[1])>.05:
                a,b=border(side,*p,-.001),border(side,*q,-.001)
                c,d=border(side,*p,-.345),border(side,*q,-.345)
                if (a-b).length>.04:
                    solid(backing,"reveal",[a,b,d,c] if side in (1,2,4,7) else [b,a,c,d])
                    beam(backing,"oxide-grey",a,b,.067,.048)
        if side==9:step=2
        elif side==8:step=2
        else:step=(z1-z0)/round((z1-z0)/2.883)
        levels=[bottom,top]
        for i in range(1,1+int((z1-z0)/step)):
            y=z0+i*step
            if bottom+.07<y<top-.07:levels.append(y)
        for a,b,c,d in vent+entrances:
            for z in (c,d):
                if bottom+.025<z<top-.025:
                    levels=[q for q in levels if abs(q-z)>.354]+[z]
        levels.sort()
        for low,high in zip(levels,levels[1:]):
            band=[q for q in cuts if q[2]<high and q[3]>low]
            center=(low+high)/2
            for x in range(left,int(width+.99999),2):
                points=contour(rect2(x,low,min(x+2,width),high),lines)
                if not points:continue
                if any(a<=x+1<=b and c<=center<=d for a,b,c,d in entrances):
                    continue
                shade="frit"+str(int(sample(seed,0,6))+(6 if side<8 and (center<9 or int(center/2.89)%3==2) else 0))
                if any(a<=x+1<=b and c<=center<=d for a,b,c,d in vent):
                    cells=[points]
                    for l,r,t,h,clip in band:
                        if l<x+2 and r>x:cells=recess(cells,clip)
                    for cell in cells:
                        grille(frames,side,cell)
                        unit(s,side,cell,"dark-shadow")
                else:patch(s,points,side,band,shade)
    if side<8:key="folded-window-units"
    elif side==8:key="underside-cassettes"
    else:key="sloped-roof-modules"
    finish(s,key,g,face_no=side)
    finish(backing,"graphite-troughs",g)
    if frames["f"]:finish(frames,"air-intakes",g)

# Assembly: outer_high
def outer_high(root):sheet(root,0)

# Assembly: outer_low
def outer_low(root):sheet(root,1)

# Assembly: returns_high
def returns_high(root):sheet(root,2)

# Assembly: returns_low
def returns_low(root):sheet(root,3)

# Assembly: inner_high
def inner_high(root):sheet(root,4)

# Assembly: inner_low
def inner_low(root):sheet(root,5)

# Assembly: left_leg
def left_leg(root):sheet(root,6)

# Assembly: right_leg
def right_leg(root):sheet(root,7)

# Assembly: roof_glass
def roof_glass(root):sheet(root,9)

# Assembly: suspended
def suspended(root):sheet(root,8)

# Assembly: portholes
def portholes(root):
    # Dark circular openings in the gridded underside. The structural glass
    # sits above a stepped, circular liner and radial fixing plates.
    g=node("three-viewing-windows",root)
    for dx,dy,r in WINDOWS:
        s=skin()
        turn(s,"gasket",[(r-.041,.288),(r-.14,.29),(r-.16,.13),
             (r-.227,.11),(r-.22,.032),(r-.398,-.038),(r-.283,-.081),
             (r+.135,-.08),(r+.165,-.029),(r+.147,.066)],112)
        ring(s,"chrome",r-.265,-.046,.014,128,10)
        ring(s,"metal",r+.096,-.081,.022,128,12)
        drum(s,"port",r-.235,-.032,.007,128,bevel=.012)
        for a in circle(0,tau,24)[:-1]:
            x,y=(r-.078)*cos(a),(r-.078)*sin(a)
            drum(s,"chrome",.057,-.108,-.069,14,(x,y,0),.01)
            drum(s,"recess",.023,-.114,-.1,6,(x,y,0))
        for q in [-1,1]:
            beam(s,"rails",(0,q*(r-.12),-.041),(0,0,-.041),.06,.047)
            beam(s,"rails",(-1.48,q*1.963,-.041),(-1.48,0,-.041),.047,.039)
        finish(s,"circular-glass-floor",g,at(8,(dx,dy),DECK))
    # Rainwater run-off lines and inspection hatches on the soffit.
    s=skin()
    for x,y,w in [(42,12,6),(38,28,4),(13,50,6),(8,64,7)]:
        z=DECK-.01
        a=at(8,(x,y),z)
        for sign in [-1,1]:
            box(s,"spine",a+v(0,sign*1.96,0),(w,.034,.044))
            box(s,"spine",a+v(sign*w*.5,0,0),(.034,3.92,.044))
            for k in [-.45,0,.45]:
                box(s,"oxide-grey",a+v(w*k,sign*1.95,-.02),(.13,.189,.047))
    finish(s,"service-hatches",g)

# Assembly: high_roof
def high_roof(root):
    g=node("roof-landing-platform",root)
    x,y=-35.47,-36.22
    s=skin()
    for a in circle(0,tau,8)[:-1]:
        p=v(x+5.07*cos(a),y+5.07*sin(a))
        p.z=roof(p.x,p.y)
        q=v(x+5.07*cos(a+pi/4),y+5.07*sin(a+pi/4),232.518)
        drum(s,"oxide-grey",.541,-.38,.127,24,p)
        rod(s,"rails",p,v(p.x,p.y,232.627),.162,18)
        rod(s,"rails",p,q,.079,12)
        rod(s,"rails",p,v(x+11.84*cos(a),y+11.84*sin(a),233.39),.133,12)
        box(s,"flashing",p+v(0,0,.19),(.662,.662,.105),a,.022)
        rod(s,"metal",v(p.x,p.y,232.52),q,.149,18)
        for h in [0,.143]:
            for b in circle(0,1,4)[:-1]:
                t=a+b*pi/4
                u=v(cos(t),sin(t))
                beam(s,"oxide-grey",v(x,y,232.715+h)+1.65*u,
                     v(x,y,233.351+h)+13.229*u,.127 if h else .165,.181)
    for i in range(8):
        r=4.85+i*1.17
        ring(s,"spine",r,232.732+r*.052,.056,128,8,(x,y,0))
    finish(s,"helipad-stanchions",g)
    s=skin()
    drum(s,"rails",13.5,233.438,233.657,160,bevel=.039)
    drum(s,"apron",13.388,233.644,233.686,160,bevel=.009)
    for r,width,col in [(9.624,.306,"chalk"),(12.894,.18,"honey"),(12.65,.045,"chalk")]:
        annulus(s,col,r-width,r,233.685,233.692,192)
    for j in range(-28,29):
        dy=j*.448
        box(s,"rails",(0,dy,233.688),(2*sqrt(12.58**2-dy**2),.008,.006))
    for sign in [-1,1]:
        box(s,"chalk",(2.05*sign,0,233.699),(.53,5.942,.009))
    box(s,"chalk",(0,0,233.699),(3.588,.58,.009))
    for i in range(80):
        a=tau*i/80
        pt=v(13.25*cos(a),13.25*sin(a),0)
        box(s,"flashing",pt+v(0,0,233.675),(.36,.105,.061),a,.014)
        if i%5==0:
            drum(s,"chrome",.112,233.688,233.872,24,pt,.023)
            drum(s,"service",.084,233.87,234,24,pt,.03)
    for r in [13.064,13.415]:
        ring(s,"metal",r,233.475,.024,160)
    finish(s,"circular-deck",g,(x,y,0))
    s=skin()
    # Triangulated escape gallery meets the inclined glazing.
    for j in range(25):
        m=x+12.66+j*.254
        floor=233.667-.203*j
        box(s,"oxide-grey",(m,y,floor-.053),(.279,1.21,.107),bevel=.018)
        for b in (-1,1):
            if j%3==0:rod(s,"rails",(m,y+b*.578,floor),(m,y+b*.578,min(233.951,floor+1.117)),.036)
    for b in (-1,1):
        for k in (.49,1.102):
            pts=[(x+12.66+j*.254,y+b*.578,min(233.937,233.667-.203*j+k)) for j in (0,2,4,6,12,24)]
            if k==.49:pts=pts[2:]
            pipe(s,"chrome",pts,.034)
        beam(s,"rails",(x+12.66,y+b*.506,233.487),(x+18.79,y+b*.506,228.665),.122,.246)
    a=x+19.46
    base=roof(a,y)-.37
    rect(s,"metal",a-1.057,y-1.35,base,a+1.057,y+1.35,228.641,.094)
    box(s,"intake",(a,y,228.678),(2.327,2.887,.236),bevel=.051)
    finish(s,"service-stair",g)
    s=skin()
    # Long safety runs follow all six edges of the inclined plane.
    rp=[]
    for ax,ay,bx,by in [(-1,-1,0,0),(1,-1,0,0),(1,1,0,0),
                         (1,1,-40,0),(1,-1,-40,40),(-1,-1,0,40)]:
        z=(RIDGE-GRAD*((ax+ay)*S+bx+by))/(1-GRAD*(ax+ay)*LEAN)
        rp.append(v(ax*span(z)+bx,ay*span(z)+by,z))
    for j,p in enumerate(rp):
        q=rp[j-1]
        t=(p-q).normalized()
        offset=v(-t.y,t.x,0)*.315
        for h in [.041,.117]:
            beam(s,"metal",p+offset+v(0,0,h),q+offset+v(0,0,h),.095,.072)
        n=round((p-q).length/3.7)
        for a in range(n):
            c=p.lerp(q,(a+.5)/n)+offset
            height=.74 if c.z<231 else .453
            rod(s,"intake",c-v(0,0,.076),c+v(0,0,height),.034,10)
            for mult in [1,.545]:
                rod(s,"rails",p.lerp(q,a/n)+offset+v(0,0,height*mult),
                    p.lerp(q,(a+1)/n)+offset+v(0,0,height*mult),.013,8)
            if a%5==1:
                drum(s,"service",.048,height-.068,height+.04,12,c,.012)
    finish(s,"crown-coping",g)

# Assembly: podium
def podium(root):
    g=node("studio-roofs",root)
    r=span(BASE)
    a=60-r
    b=r-52
    perimeter=[(-r,40-r),(a,40-r),(a,b),(r-40,b),(r-40,r),(-r,r)]
    s=skin()
    prism(s,"flashing",perimeter,BASE-.25,BASE+.022)
    # Galvanised upstands, parapets, fixings and two inset gutters.
    for j,q in enumerate(perimeter):
        p=v(*perimeter[j-1],BASE)
        d=v(*q,BASE)
        t=(d-p).normalized()
        n=v(-t.y,t.x)
        if j not in (1,4):
            beam(s,"rails",p+.116*n+v(0,0,.301),d+.116*n+v(0,0,.301),.242,.629)
            beam(s,"metal",p+.116*n+v(0,0,.63),d+.116*n+v(0,0,.63),.274,.082)
            for h in (.821,1.025):
                rod(s,"chrome",p+n*.14+v(0,0,h),d+n*.14+v(0,0,h),.024)
            for u in circle(0,1,round((p-d).length/1.7)):
                rod(s,"rails",p.lerp(d,u)+n*.14+v(0,0,.6),p.lerp(d,u)+n*.14+v(0,0,1.061),.028,8)
        for offset in (.7,.91):
            beam(s,"intake",p+n*offset+v(0,0,.025),d+n*offset+v(0,0,.025),.086,.012)
    for i in range(1,55):
        x=-r+2.02*i
        y0=40-r if x<a else b
        box(s,"oxide-grey",(x,(y0+r)/2,BASE+.028),(.024,r-y0,.023))
    for i in range(1,20):
        y=40-r+5.47*i
        x1=a if y<b else r-40
        box(s,"metal",((x1-r)/2,y,BASE+.029),(x1+r,.038,.039))
    finish(s,"l-shaped-cap",g)
    s=skin()
    for x,y,w,d,h in [(-48.5,13,38.2,62,3.81),(-28.5,49,45,21,4.19),
                        (16.15,51,25.41,21,4.47),(-62,45,11,17,3.41)]:
        box(s,"reveal",(x,y,BASE+h/2),(w,d,h),bevel=.129)
        box(s,"soffit",(x,y,BASE+h+.052),(w+.59,d+.59,.19),bevel=.073)
        for sign in (-1,1):
            for j in range(int(h/.155)-1):
                box(s,"rails",(x,y+sign*d*.5,BASE+.21+j*.155),(w-.078,.18,.069),tilt=sign*.231)
                box(s,"rails",(x+sign*w*.5,y,BASE+.21+j*.155),(.17,d-.07,.073))
            for j in range(int(w/2)):
                box(s,"intake",(x-w*.5+1.129+2*j,y+sign*d*.5,BASE+h*.5),(.05,.237,h))
            for j in range(int(d/2)):
                box(s,"intake",(x+sign*w*.5,y-d*.5+1.129+2*j,BASE+h*.5),(.239,.059,h))
        for sign in (-1,1):
            for k in range(3):
                py=y+sign*(d*.5-1.682-.563*k)
                rod(s,"oxide-grey",(x-w*.43,py,BASE+h+.451),(x+w*.43,py,BASE+h+.451),.183,12)
                for t in circle(-.43,.43,7):
                    ring(s,"metal",.208,0,.038,24,8,(x+w*t,py,BASE+h+.239))
                    box(s,"metal",(x+w*t,py,BASE+h+.204),(.091,.497,.204))
    finish(s,"broadcast-plant",g)
    # Linked motors with concentric wire guards and variable chord blades.
    s=skin()
    drum(s,"spine",1.488,0,.381,60,bevel=.055)
    drum(s,"dark-shadow",1.408,.38,.397,64)
    drum(s,"metal",.281,.389,.64,32,bevel=.075)
    for a in circle(0,tau,9)[:-1]:
        loft(s,"oxide-grey",[[v(u*cos(t),u*sin(t),h) for t,h in
              [(a+twist-width,.413),(a+twist+width,.53)]]
              for u,twist,width in [(.19,0,.16),(.78,.083,.198),(1.367,.369,.106)]],closed=False)
    for j in range(13):
        ring(s,"rails",.303+.091*j,.658,.013,56,6)
    for a in circle(0,pi,5)[:-1]:
        pt=v(1.454*cos(a),1.454*sin(a))
        rod(s,"metal",v(0,0,.682)-pt,v(0,0,.682)+pt,.022,8)
        for sign in (-1,1):
            rod(s,"chrome",pt*sign+v(0,0,.369),pt*sign+v(0,0,.692),.029,8)
    model=None
    for x,y,nx,ny,h in [(-61,-9,5,9,3.81),(-42,46,7,2,4.19),(9,49,4,2,4.47)]:
        for i in range(nx):
            for j in range(ny):
                pos=(x+4.59*i,y+5*j,BASE+h+.139)
                if model is None:model=finish(s,"fan-grille",g,pos)
                else:repeat(model,g,pos,(i+j)*.696)

# Assembly: satellite
def satellite(root):
    g=node("studio-dishes",root)
    def shell(r):
        s=skin()
        def h(x):return .219*x*x/r
        # A double skin with rolled lip, back ribs and a recessed hub.
        turn(s,"enamel",[(x,h(x)-.064) for x in circle(.15,r,18)]+
             [(r+.052,h(r)-.044),(r+.05,h(r)-.009),(r,h(r))]+
             [(x,h(x)) for x in circle(r,.15,18)[1:]],80)
        ring(s,"metal",r+.016,h(r)-.034,.044,96,8)
        drum(s,"spine",.271,-.435,.019,32,bevel=.03)
        drum(s,"chalk",.419,.014,.063,32,bevel=.012)
        for a in circle(0,tau,20)[:-1]:
            pipe(s,"oxide-grey",[(x*cos(a),x*sin(a),h(x)-.101) for x in circle(.227,r,10)],.044,8)
        for x in (r*.479,r*.871):
            ring(s,"rails",x,h(x)-.128,.052,72,10)
        # Support arms terminate at a separate receiver, not a filled cone.
        focus=r/.876
        for a in circle(0,tau,3)[:-1]:
            l=.862*r
            rod(s,"rails",(l*sin(a),-l*cos(a),h(l)),(.17*sin(a),-.17*cos(a),focus),.039,10)
            rod(s,"metal",(.539*sin(a),-.539*cos(a),-.185),(.81*r*sin(a),-.81*r*cos(a),h(.81*r)-.09),.061,8)
        turn(s,"spine",[(.328,focus-.23),(.129,focus-.063),(.147,focus+.161),
             (.231,focus+.192)],32)
        drum(s,"recess",.219,focus+.186,focus+.279,24,bevel=.027)
        drum(s,"seal",.217,focus-.233,focus-.221,24)
        for a in circle(0,tau,8)[:-1]:
            drum(s,"chrome",.039,-.06,.077,10,(.329*cos(a),.329*sin(a),0))
        # Parametric station mark follows the curvature of the reflector.
        for j in range(4):
            x=(j-1.5)*r*.247
            y=r*.448
            if j<2:
                path=[(.098*cos(t),.101*sin(t)) for t in circle(.673,tau-.627,20)]
            elif j==2:path=[(-.104,.092),(.101,.092),(0,.092),(0,-.101)]
            else:path=[(-.104,.099),(-.01,-.102),(.111,.098)]
            pts=[v(x+r*a,y+r*b,h(sqrt((x+r*a)**2+(y+r*b)**2))+.016) for a,b in path]
            for p,q in zip(pts,pts[1:]):
                if (q-p).length>.002:beam(s,"reveal",p,q,r*.041,.028)
        return s
    dishes=[(-21,-29,.75,1.08,0),(-21,-18,1,1.04,-.32),(-21,-7,.86,.967,.166),
        (-21,4,1,.895,-.077),(-21,15,1,.968,.437),(-21,27,.74,1.06,.039),
        (-9,29,1,.77,.064),(4,29,.7,1.098,.881),(16,29,1,1.06,.515),(29,29,1,.934,1.108),
        (-65,59,.85,.74,.527),(-47,67,1,.957,.666),(-37,67,.86,.96,.462),
        (4,67,1,.918,-.428),(27,68,.78,.819,.41)]
    s=skin()
    stock={}
    for j,(x,y,k,t,a) in enumerate(dishes):
        z=BASE+4.098+k*.786
        r=3.738 if k==1 else 2.665
        foot=v(x,y,BASE)
        end=v(x,y,z)
        box(s,"concrete",foot+v(0,0,.298),(2.69,2.69,.573),bevel=.048)
        drum(s,"rails",.664,.574,.826,32,foot,bevel=.034)
        drum(s,"metal",.249,.732,z-BASE,24,foot)
        drum(s,"intake",.481,-.778,-.337,32,end,.049)
        for w in circle(0,tau,4)[:-1]:
            rod(s,"chrome",foot+v(1.61*cos(w),1.61*sin(w)),end-v(0,0,1),.076,10)
        if r not in stock:
            dish=finish(shell(r),"parabolic-reflector",g,end)
            stock[r]=dish
        else:dish=repeat(stock[r],g,end)
        dish.rotation_euler=(t,0,a)
    finish(s,"dish-stanchions",g)

# Assembly: entrances
def entrances(root):
    # Four visible, recessed bays. Beyond the doors the interior is masked.
    g=node("entry-bays",root)
    paint("laminate","78a4b5",.25,.143,.4)
    paint("canopy-pane","7295a5",.33,.175,.657)
    paint("strip","ffe8ba",.03,.39,1,1.45)
    for k,phi in [(2,-pi/2),(3,pi),(6,pi/2),(7,0)]:
        a,b,lo,h=portals(k)[0]
        radius=(b-a)*.5
        s=skin()
        c=at(k,(a+b)/2,0)
        box(s,"gasket",(0,.289,h*.5),(b-a-.008,.053,h))
        box(s,"portal",(0,.231,h*.5),(b-a-.022,.043,h-.052))
        box(s,"flashing",(0,-.27,3.461),(b-a,.887,.263),bevel=.035)
        count=round((b-a)/2)
        for j in range(count):
            x=radius*(2*(j+.5)/count-1)
            for z0,z1 in [(3.586,5.984)]+([(5.984,h-.013)] if h>6 else []):
                box(s,"gloss",(x,-.827,(z0+z1)/2),(2*radius/count-.043,.075,z1-z0-.035))
                box(s,"metal",(x,-.89,z1),(.03+2*radius/count,.187,.054))
            for sign in (-1,1):
                xx=x+sign*(radius/count-.01)
                box(s,"chrome",(xx,-.881,(h+3.46)*.5),(.043,.227,h-3.46))
        for sign in (-1,1):
            for j in range(3):
                x=sign*(radius-.797-j*1.553)
                box(s,"skylight",(x,.137,1.774),(1.521,.032,3.217))
                box(s,"chrome",(x+sign*.769,.019,1.78),(.057,.163,3.26))
                for t in [.371,1.043,2.88]:
                    box(s,"glint",(x,-.087,t),(1.511,.03,.038))
                for t in range(5):
                    box(s,"metal",(x+.28*(t-2),-.093,1.183),(.142,.012,.056))
            box(s,"oxide-grey",(sign*(radius-.114),-.153,h*.5),(.319,.516,h),bevel=.032)
        w=radius-4.689
        n=round(w/1.234)
        for j in range(n):
            x=(2*j-n+1)*w/n
            half=w/n
            for m in range(9):
                y=.194-m*.102
                box(s,"oxide-grey",(x,y,3.193),(half*1.962,.075,.137))
            for sign in (-1,1):
                box(s,"chrome",(x+sign*(half-.053),-.261,1.759),(.103,1.079,3.246),bevel=.017)
                for h1 in (1.03,1.236,2.89):
                    box(s,"oxide-grey",(x+sign*(half-.05),-.257,h1),(.116,1.138,.042))
                q=x+half*sign*.45
                width=.848*half
                box(s,"laminate",(q,-.746,1.627),(width,.026,2.948))
                box(s,"chrome",(q,-.739,.26),(width,.053,.202),bevel=.01)
                box(s,"chrome",(q,-.736,3.032),(width,.07,.114),bevel=.008)
                box(s,"gasket",(x+sign*.045,-.741,1.678),(.022,.034,2.623))
                handle=x+sign*.227
                rod(s,"chrome",(handle,-.849,.743),(handle,-.849,1.781),.019)
                for hh in (.804,1.719):
                    rod(s,"metal",(handle,-.748,hh),(handle,-.858,hh),.019)
                for m in range(6):
                    box(s,"chalk",(q+.133*(m-2.5),-.768,1.243),(.081,.006,.039))
                for z in (.343,2.879):
                    box(s,"chrome",(x+sign*(half-.126),-.778,z),(.088,.083,.173),bevel=.011)
            box(s,"dark-shadow",(x,-.771,3.292),(.196,.093,.081),bevel=.02)
            box(s,"honey",(x,-.819,3.29),(.055,.005,.016))
            box(s,"strip",(x,-.312,3.108),(half*1.418,.046,.022))
            for step in range(7):
                box(s,"chrome",(x,-.91-step*.062,.153),(half*1.97,.025,.014))
        box(s,"oxide-grey",(0,-.606,3.581),(2*radius,.742,.121),bevel=.019)
        box(s,"metal",(0,-.216,h-.027),(2*radius,1.516,.08),bevel=.016)
        for sign in (-1,1):
            box(s,"rails",(sign*radius,-.411,(h+3.46)*.5),(.129,1.17,h-3.46),bevel=.012)
        finish(s,"double-door-bay",g,c,phi)
        s=skin()
        for j in range(count+1):
            x=radius*(2*j/count-1)
            for z in [3.541,3.847]:
                beam(s,"chrome",(x,.077,z),(x,-3.927,z+.143),.075,.037)
            beam(s,"rails",(x,.077,3.694),(x,-3.927,3.837),.032,.271)
            if j<count:
                xx=x+radius/count
                for m in range(2):
                    box(s,"canopy-pane",(xx,-.956-1.941*m,3.923+.071*m),
                        (2*radius/count-.032,1.921,.047),tilt=-.0356)
                    box(s,"glint",(xx,-1.913-1.941*m,3.957+.071*m),(2*radius/count,.038,.066))
                box(s,"strip",(xx,-2.32,3.574),(2*radius/count-.336,.049,.024))
            if j%2==0:
                rod(s,"rails",(x,-.017,5.856),(x,-3.48,3.891),.033,14)
                rod(s,"chrome",(x,-3.218,4.034),(x,-3.489,3.879),.064,16)
                box(s,"metal",(x,-.053,5.856),(.217,.225,.313),bevel=.029)
                box(s,"metal",(x,-3.48,3.951),(.181,.213,.191),bevel=.021)
        box(s,"oxide-grey",(0,-3.911,3.874),(2*radius+.177,.177,.354),bevel=.027)
        for sign in (-1,1):
            for t in range(4):
                xx=sign*(w+1.231+t*.926)
                drum(s,"rails",.113,.137,1.051,20,(xx,-4.134,0),.028)
                ring(s,"glint",.115,.888,.012,20,6,(xx,-4.134,0))
                drum(s,"metal",.168,.136,.193,20,(xx,-4.134,0),.018)
        finish(s,"suspended-canopy",g,c,phi)

# Assembly: plaza
def plaza(root):
    g=node("entrance-terraces",root)
    # A local paved cut around the two towers. The sunken passage is
    # represented at its roof line only. Omit the rest of the media park.
    s=skin()
    box(s,"basalt",(0,0,.062),(176,176,.124))
    stream=[3772]
    for i in range(-44,44):
        x=i*2+1
        for j in range(-44,44):
            y=j*2+1
            if x< -21 and abs(x)<79 and abs(y)<79:continue
            if y>29 and abs(x)<79 and y<79:continue
            if 38<x<48 and -82<y<14:continue
            box(s,"stone"+str(int(sample(stream,1,5))),(x,y,.135),(1.991,1.991,.024))
    finish(s,"granite-plaza",g)
    s=skin()
    for d in [-1,1]:
        for j in range(-43,44):
            a=j*2
            box(s,"concrete",(87.883*d,a,.223),(.209,1.987,.211),bevel=.018)
            box(s,"concrete",(a,87.883*d,.223),(1.991,.209,.211),bevel=.018)
    for y in range(-82,14,2):
        for i in range(5):
            box(s,"port",(39+i*2,y+1,.146),(1.949,1.944,.044))
            box(s,"rails",(39+i*2,y+.013,.173),(2,.069,.062))
            box(s,"metal",(40+i*2,y+1,.177),(.06,2,.055))
        for x in (37.89,48.11):
            box(s,"basalt",(x,y+1,.235),(.276,1.989,.181),bevel=.016)
            box(s,"oxide-grey",(x,y+1,.357),(.134,1.995,.089))
    for x in (37.89,48.11):
        rod(s,"chrome",(x,-82,1.283),(x,14,1.283),.036,14)
        for j in range(64):
            y=-82+j*1.5
            box(s,"laminate",(x,y+.74,.821),(.029,1.475,.898))
            box(s,"chrome",(x,y,.804),(.064,.075,.967))
            for h in [.473,1.14]:
                box(s,"oxide-grey",(x,y,h),(.091,.169,.064))
    for y in [-82,14]:
        box(s,"intake",(43,y,.211),(10.232,.404,.169))
        for j in range(6):
            x=37.89+10.22*j/6
            box(s,"laminate",(x+.851,y,.821),(1.669,.029,.898))
            box(s,"chrome",(x,y,.793),(.069,.078,1.047))
        rod(s,"chrome",(37.88,y,1.285),(48.12,y,1.285),.04,12)
    finish(s,"passage-glazing",g)
    # Islands and paths on the plinth line up with the visible aerial runs.
    patterns=[
        [(-10,15),(-3,-2),(13,16)],[(17,16),(6,4),(33,10),(34,16)],
        [(4,1),(-1,-6),(18,-29),(33,6)],[(19,-32),(32,-41),(34,-38),(34,2)],
        [(-10,10),(-11,-35),(-5,-29),(-4,-8)],
        [(-1,-11),(-3,-33),(14,-30)],[(1,-36),(16,-34),(31,-45),(13,-60)],
        [(-9,-39),(-4,-35),(9,-64),(-7,-71)],
        [(-8,-76),(11,-69),(17,-83),(-10,-82)],
        [(14,-65),(34,-47),(34,-83),(21,-83)],
        [(53,8),(54,-13),(67,5),(61,12)],
        [(69,3),(55,-18),(77,-24),(76,3)],
        [(54,-23),(67,-25),(52,-44)],
        [(71,-25),(77,-26),(78,-64),(61,-39)],
        [(52,-49),(59,-42),(73,-66),(54,-56)],
        [(52,-60),(77,-71),(78,-83),(54,-82)]
    ]
    s=skin()
    entries=[]
    for idx,ps in enumerate(patterns):
        n=len(ps)
        if sum(p[0]*ps[(i+1)%n][1]-p[1]*ps[(i+1)%n][0] for i,p in enumerate(ps))<0:ps.reverse()
        prism(s,"sedge"+str(idx%6),ps,.148,.245)
        for j,a in enumerate(ps):
            beam(s,"concrete",v(*a,.229),v(*ps[j-1],.229),.203,.171)
        for i in range(14):
            b=sample(stream,.156,.825)
            u=sample(stream,.095,.819)
            a=v(*ps[0]).lerp(v(*ps[1]),b).lerp(v(*ps[2]),u)
            r=sample(stream,.417,.92)
            oval(s,"sedge"+str(int(sample(stream,0,6))),(a.x,a.y,.295),(r,r,r*.226),8,4,.086)
        if idx in [0,4,6,7,10,11,13,14,15]:
            for j in range(3):
                p=v(*ps[0]).lerp(v(*ps[1]),.16+.307*j).lerp(v(*ps[2]),.217)
                entries.append((p.x,p.y,.245,sample(stream,1.437,2.655),sample(stream,0,tau),False))
    for j in range(33):
        for x in [-14.3,35.79,50.09]:
            y=13.61-2.942*j
            if x<0 and -78<y<-48:continue
            box(s,"basalt",(x,y,.315),(.897,.897,.387),bevel=.024)
            oval(s,"sedge"+str(j%6),(x,y,.631),(.449,.447,.289),10,6,.1)
        for x in (80.85,):
            box(s,"soffit",(x,y,.185),(.581,2.919,.104),bevel=.024)
            for i in range(5):
                box(s,"gasket",(x+.111*(i-2),y,.244),(.026,2.807,.014))
    finish(s,"angular-planting",g)
    grove(g,entries,3)
    t=skin()
    for k,phi in [(2,-pi/2),(3,pi),(6,pi/2),(7,0)]:
        a,b,lo,h=portals(k)[0]
        step=(b-a)/34
        for j in range(34):
            u=a+step*(j+.5)
            for sign in (-1,1):
                x=at(k,u,.151,1.578+sign*.114)
                box(t,"metal",x,(step-.011,.117,.014),phi)
                for i in range(7):
                    p=at(k,u+(i-3)*step/7,.163,1.578+sign*.114)
                    box(t,"reveal",p,(.011,.105,.013),phi)
    finish(t,"threshold-drains",g)

# Assembly: grain
def grain(root):
    masonry_surface("PlazaGranite",{"stone"+str(i):.431 for i in range(1,5)},"lime",4.46,384,109)
